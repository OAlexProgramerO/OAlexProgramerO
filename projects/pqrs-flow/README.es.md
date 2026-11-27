# PQRS Flow

[English](README.md) · Español

Repositorio: [OAlexProgramerO/pqrs-flow](https://github.com/OAlexProgramerO/pqrs-flow)

| | |
| --- | --- |
| Estado | v1.0.0, implementación local final |
| Stack | JavaScript · Node.js 22 · Express · SQLite (better-sqlite3) · Docker |
| Calidad | node:test · ESLint · Prettier · Playwright · axe-core · GitHub Actions |

## Problema

Muchas organizaciones siguen gestionando sugerencias, quejas y solicitudes por correos dispersos, formularios en papel o mensajes en redes sociales. Las solicitudes se pierden, las respuestas llegan tarde y las personas se quedan sin respuesta.

## Solución

Un único sistema con dos lados:

- **Portal público**: formulario responsivo que devuelve un número de caso único como `PQRS-2026-000001` y una página de seguimiento que solo pide el número de caso y el correo del solicitante.
- **Panel del personal** en `/admin/`: inicio de sesión, búsqueda y filtros, flujo de estados (Radicada → En proceso → Respondida → Cerrada), respuestas, notas internas, asignación, plazos, reportes y exportación CSV.

## Aspectos destacados

- Números de caso generados de forma atómica, con un contador por año.
- Reglas de validación compartidas entre navegador y servidor en un solo módulo.
- Privacidad por diseño: la consulta pública solo expone estado, tipo, fechas y una respuesta oficial publicada; un correo incorrecto y un caso inexistente se ven igual.
- Hashes de contraseña con scrypt, sesiones opacas en el servidor, cookies HttpOnly y SameSite, protección CSRF, MFA TOTP con códigos de recuperación de un solo uso.
- Control de acceso por roles y auditorías de solo escritura para cambios de estado, cuentas y eventos de seguridad.
- Plazos en días hábiles con calendario de festivos administrable, registrados al crear cada solicitud.
- Adjuntos seguros validados por extensión, tipo MIME y firma de archivo, almacenados fuera de la raíz pública.
- Bandeja de correo transaccional con reintentos de espera exponencial acotada.
- Copias de seguridad coordinadas de SQLite y adjuntos con validación de checksums y restauración.
- Imagen Docker reforzada, sin usuario root y con volúmenes persistentes.

## Arquitectura

```text
Rutas → Controladores → Servicios → Repositorios → SQLite
              ↑
         Middlewares: id de solicitud, compresión, límites de intentos,
         verificación de sesión y CSRF, manejo de errores en JSON
```

```text
backend/         API REST y capa de base de datos
frontend/        interfaz pública (radicar y consultar)
frontend-admin/  panel del personal tras un inicio de sesión
shared/          código usado por navegador y servidor
docs/            requisitos, arquitectura, referencia de la API
```

## Límites conocidos

Ambos roles del personal ven todas las solicitudes, los contadores de límite de intentos viven en memoria y no hay recuperación de contraseña por autoservicio. Que las pruebas automáticas pasen no hace al sistema apto para producción.
