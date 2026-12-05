# retail-pulse

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | En desarrollo - proyecto activo |
| Fase | Ahora |
| Esfuerzo | M |
| Stack | PHP 8 · Laravel |
| Qué demuestra | PHP · Laravel · MySQL |
| Depende de | ninguno |

Aplicación de operación de retail construida con PHP 8 y Laravel.

<img src="../../assets/es/arch/retail-pulse.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Módulos de productos, inventario y ventas
- Dashboard con tendencias diarias y semanales
- Roles y permisos
- Esquema relacional con migraciones y seeders
- Pruebas automáticas y CI

## Hitos

- [ ] Esquema, migraciones y seeders
- [ ] Módulos de productos, inventario y ventas
- [ ] Dashboard con tendencias diarias y semanales
- [ ] Roles y permisos
- [ ] Pruebas de funcionalidad y CI

## Riesgos

- Realismo de datos: generar datos de ejemplo creíbles
- Exceso de construcción: entregar el flujo de ventas antes de los reportes

## Decisiones abiertas

- Frontend: vistas Blade o una API con cliente aparte
- Reportes: vistas SQL o consultas en la aplicación

## Criterios de terminado

- Repositorio público con README bilingüe
- Pruebas de funcionalidad del flujo de ventas
- Datos de ejemplo para explorar el dashboard de inmediato

[Volver al portafolio](../../README.es.md)
