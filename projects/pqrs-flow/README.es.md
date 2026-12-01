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

## Anatomía

<img src="../../assets/es/anatomy/pqrs-flow.svg" alt="Anatomía de PQRS Flow" width="100%">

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

| Decisión | Elección | Razón |
| --- | --- | --- |
| Frontend | JavaScript puro con módulos ES, servido como archivos estáticos | Fundamentos sólidos, un comando lo ejecuta todo, sin paso de compilación |
| Base de datos | SQLite con better-sqlite3 en modo WAL | Cero configuración y portabilidad en un solo archivo |
| Migraciones | Archivos SQL numerados, aplicados en orden, uno por transacción | Una migración publicada nunca se edita; se agrega otra |
| Autenticación | crypto nativo de Node, con scrypt | Ninguna librería de autenticación que auditar |
| Compresión | Un middleware de menos de 200 líneas | Sin dependencia extra, cubierto con pruebas de HTTP real |
| Pruebas | Ejecutor de pruebas nativo de Node | Sin dependencias extra |

## Análisis a fondo

### Modelo de datos

El modelo es conceptual: las solicitudes al centro, una auditoría de solo escritura a su alrededor y, al otro lado, las cuentas del personal con sesiones, MFA y eventos de seguridad. Las reglas de plazo y los festivos son configuración que se copia a cada solicitud al radicarla, así que cambiar el calendario nunca reescribe la historia. El contador anual de casos se incrementa en la misma transacción que inserta la solicitud, así que un insert fallido nunca consume un número.

<img src="../../assets/es/diagrams/pqrs-data-model.svg" alt="Modelo de datos conceptual de PQRS Flow" width="100%">

### Qué puede y qué no puede ver el público

Una consulta selecciona solo el número de caso, tipo, estado y fechas, más la respuesta oficial publicada. Un correo incorrecto y un caso inexistente siguen el mismo camino y devuelven el mismo `404`, y los intentos tienen límite por número de caso. El número de caso se quita de la barra de direcciones después de leerlo, el correo nunca va en una URL y `Referrer-Policy: no-referrer` evita que los enlaces filtren cualquiera de los dos valores.

<img src="../../assets/es/diagrams/pqrs-privacy.svg" alt="Modelo de privacidad de la consulta pública" width="100%">

### Autenticación y sesiones

La cookie guarda un token aleatorio y la base solo guarda su hash SHA-256, así que una base filtrada no se puede reutilizar como sesiones. Iniciar sesión rota la sesión en una transacción. El token CSRF es un HMAC del token de sesión, así que no se guarda nada extra. Las guardas corren en orden fijo, verificación de mismo origen, inicio y cierre de sesión, y verificación de sesión y CSRF para todo método que cambia datos, así que una ruta nueva que escribe datos queda protegida sin que nadie recuerde añadir el control.

<img src="../../assets/es/diagrams/pqrs-auth-flow.svg" alt="Flujo de autenticación y sesión" width="100%">

### Flujo de estados y plazos

Cada cambio de estado es una transacción `BEGIN IMMEDIATE` que lee la solicitud, valida la transición, escribe el nuevo estado y la fila de auditoría, y confirma. Los triggers rechazan cualquier `UPDATE` o `DELETE` sobre la tabla de auditoría. Los plazos se calculan en UTC con la fecha de radicación como día cero, omitiendo fines de semana y festivos configurados; la alerta de cinco días hábiles es un aviso operativo, no una regla legal.

<img src="../../assets/es/diagrams/pqrs-status.svg" alt="Flujo de estados, transacción y plazos" width="100%">

### Correo sin perder solicitudes

Las notificaciones se encolan de forma transaccional y las envía un worker que reclama filas con tokens de cerco y reintenta las fallas transitorias con espera exponencial acotada. La entrega es al-menos-una-vez, no exactamente-una-vez: una caída justo después de que SMTP acepta un mensaje puede reenviarlo. Los problemas de correo nunca deciden si una solicitud o una respuesta se guarda.

<img src="../../assets/es/diagrams/pqrs-outbox.svg" alt="Bandeja de correo transaccional" width="100%">

### Adjuntos seguros

Las cargas se validan por extensión, tipo MIME y firma de archivo, se guardan con identificadores opacos en `data/attachments/` fuera de la raíz pública y se sirven solo por endpoints ligados a la solicitud. Listar, subir y descargar en el lado público exige verificar el correo del solicitante, y la ciudadanía solo alcanza archivos marcados como públicos de su propia solicitud.

### Compuertas de calidad

Un hook de pre-push ejecuta las mismas comprobaciones que CI. Lint, formato, suites unitarias, de integración, API, autenticación y auditoría, un reporte de cobertura, pruebas de humo en un navegador real y revisiones automáticas de accesibilidad corren en CI, que prueba en Node 22 y 24. Las pruebas de señales de cierre corren en Linux en CI y se omiten en Windows.

<img src="../../assets/es/diagrams/pqrs-quality.svg" alt="Compuertas de calidad" width="100%">

### Despliegue, respaldo y restauración

La imagen Docker corre sin root, incluye solo dependencias de producción, escucha en loopback por defecto y guarda la base y los adjuntos en dos volúmenes con nombre. Los respaldos son coordinados: se detiene la aplicación, se copian la base y los adjuntos con un manifiesto SHA-256 y una restauración valida checksums e integridad de SQLite antes de reemplazar nada. Una instancia por volumen SQLite es un límite de diseño, no un descuido.

<img src="../../assets/es/diagrams/pqrs-deployment.svg" alt="Despliegue, respaldo y restauración" width="100%">

## Cómo creció

El proyecto siguió Versionado Semántico adaptado a fases de aprendizaje, de `0.0.1` a `1.0.0`, una capacidad por versión.

<img src="../../assets/es/diagrams/pqrs-versions.svg" alt="Historial de versiones de PQRS Flow" width="100%">

## Límites conocidos

Ambos roles del personal ven todas las solicitudes y los contadores de límite viven en memoria, así que corre como un solo proceso. No hay restablecimiento de contraseña por autoservicio ni políticas de retención para los datos de auditoría. Que las pruebas automáticas pasen no hace al sistema apto para producción.
