# PQRS Flow

[English](README.md) · Español

Repositorio: [OAlexProgramerO/pqrs-flow](https://github.com/OAlexProgramerO/pqrs-flow)

| | |
| --- | --- |
| Estado | v1.0.0, implementación local final |
| Stack | JavaScript · Node.js 22 · Express · SQLite (better-sqlite3) · Docker |
| Calidad | node:test · ESLint · Prettier · Playwright · axe-core · GitHub Actions en Node 22 y 24 |

<img src="../../assets/es/stats/pqrs-flow.svg" alt="Datos clave de PQRS Flow" width="100%">

## El problema

Muchas organizaciones siguen gestionando sugerencias, quejas y solicitudes por correos dispersos, formularios en papel o mensajes en redes sociales. Las solicitudes se pierden, las respuestas llegan tarde y las personas se quedan sin respuesta. PQRS significa Peticiones, Quejas, Reclamos y Sugerencias.

## Qué hace

PQRS Flow le da a una organización un solo lugar para recibir y resolver esas solicitudes, con dos lados que comparten una base de datos.

**Para la ciudadanía**
- Un formulario responsivo devuelve un número de caso único como `PQRS-2026-000001`.
- Una página de seguimiento solo pide el número de caso y el correo original, sin cuenta.
- El seguimiento muestra una línea de tiempo, un historial público de actividad y la respuesta oficial cuando el personal la publica.
- Los adjuntos se pueden listar, subir y descargar tras verificar el correo del solicitante.

**Para el personal**
- Un panel protegido en `/admin/` con búsqueda, filtros por estado, tipo y fecha, orden y una página de detalle por solicitud.
- Un flujo de estados, Radicada → En proceso → Respondida → Cerrada, donde cerrada es final y dos personas no pueden cambiar la misma solicitud a la vez.
- Respuestas, notas internas, asignación, plazos en días hábiles con calendario de festivos configurable, reportes y exportación CSV filtrada.
- Las personas administradoras gestionan cuentas y roles, revisan eventos de seguridad y ven la salud de la bandeja de correo.

<img src="../../assets/es/diagrams/pqrs-lifecycle.svg" alt="Ciclo de vida de una solicitud en PQRS Flow" width="100%">

## Arquitectura

El backend está organizado en rutas, controladores, servicios y repositorios. Los servicios contienen las reglas de negocio y los repositorios el SQL. Los repositorios del personal están separados del público, así que una ruta pública nunca puede alcanzar una consulta de auditoría por error.

<img src="../../assets/es/diagrams/pqrs-architecture.svg" alt="Arquitectura de PQRS Flow" width="100%">

```text
backend/         API REST y capa de base de datos
frontend/        interfaz pública (radicar y consultar)
frontend-admin/  panel del personal servido en /admin tras un login
shared/          código usado por navegador y servidor
docs/            requisitos, arquitectura, referencia de API, operación
```

### Decisiones que vale la pena conocer

| Decisión | Elección | Razón |
| --- | --- | --- |
| Frontend | JavaScript puro con módulos ES, servido como archivos estáticos | Fundamentos sólidos, un comando lo ejecuta todo, sin paso de compilación |
| Base de datos | SQLite con better-sqlite3 en modo WAL | Cero configuración y portabilidad en un solo archivo |
| Migraciones | Archivos SQL numerados, aplicados en orden, uno por transacción | Una migración publicada nunca se edita; se agrega otra |
| Autenticación | crypto nativo de Node, con scrypt | Ninguna librería de autenticación que auditar |
| Compresión | Un middleware de menos de 200 líneas | Sin dependencia extra, cubierto con pruebas de HTTP real |
| Pruebas | Ejecutor de pruebas nativo de Node | Sin dependencias extra |

## Aspectos de ingeniería

**Privacidad por diseño.** Una consulta selecciona solo el número de caso, tipo, estado y fechas. Un correo incorrecto y un caso inexistente siguen el mismo camino y devuelven el mismo `404`. El número de caso se quita de la barra de direcciones después de leerlo, el correo nunca va en una URL y `Referrer-Policy: no-referrer` evita que los enlaces lo filtren.

**Números de caso atómicos.** El contador anual se incrementa en la misma transacción que inserta la solicitud, así que un insert fallido nunca consume un número.

**Sesiones que resisten una filtración de la base.** La cookie guarda un token aleatorio de 32 bytes y la base solo guarda su hash SHA-256. Las sesiones tienen un fin absoluto y uno por inactividad, y iniciar sesión rota la sesión en una transacción. El token CSRF es un HMAC del token de sesión, así que no se guarda nada extra.

**Un cambio de estado nunca queda a medias.** Una transacción `BEGIN IMMEDIATE` lee la solicitud, valida la transición permitida, actualiza la fila y escribe el registro de auditoría. Los triggers rechazan cualquier `UPDATE` o `DELETE` sobre la tabla de auditoría.

**Guardas en orden fijo.** Verificación de mismo origen, inicio y cierre de sesión, y verificación de sesión y CSRF para todo método que cambia datos. Una ruta nueva que modifica datos queda protegida sin que nadie recuerde añadir el control.

**Adjuntos seguros.** Las cargas se validan por extensión, tipo MIME y firma de archivo, se guardan con identificadores opacos fuera de la raíz pública y se sirven solo por endpoints ligados a la solicitud.

**Plazos que no reescriben la historia.** Cada solicitud guarda la versión de la regla, la fecha de vencimiento y los festivos del momento en que se radicó. Cambiar la configuración después afecta solo a las solicitudes nuevas.

**Correo sin perder solicitudes.** Las notificaciones se encolan de forma transaccional en una bandeja con un worker de sondeo, tokens de reclamo y reintentos con espera exponencial acotada. La entrega es al-menos-una-vez, no exactamente-una-vez, y los problemas de correo nunca deciden si una solicitud se guarda.

**Operación.** Copias de seguridad coordinadas de SQLite y adjuntos con validación de checksums, un comando de restauración que verifica la integridad primero y una imagen Docker sin root con volúmenes persistentes.

## Cómo creció

El proyecto siguió Versionado Semántico adaptado a fases de aprendizaje, de `0.0.1` a `1.0.0`, una capacidad por versión.

<img src="../../assets/es/diagrams/pqrs-versions.svg" alt="Historial de versiones de PQRS Flow" width="100%">

## Límites conocidos

Ambos roles del personal ven todas las solicitudes y los contadores de límite viven en memoria, así que corre como un solo proceso. No hay restablecimiento de contraseña por autoservicio ni políticas de retención para los datos de auditoría. Que las pruebas automáticas pasen no hace al sistema apto para producción.
