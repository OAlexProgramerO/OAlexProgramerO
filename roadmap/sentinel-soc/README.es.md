# sentinel-soc

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | En desarrollo |
| Fase | Ahora |
| Esfuerzo | L |
| Stack | Java 25 · Spring Boot · PostgreSQL · Docker |
| Qué demuestra | Java · Spring Boot · Seguridad defensiva |
| Depende de | ninguno |

Base inicial de un backend de operaciones de seguridad: API REST versionada con registro de activos y auditoría. La ingesta de eventos, las reglas, las alertas y los incidentes aún no están implementados.

<img src="../../assets/es/arch/sentinel-soc.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- API de ingesta de eventos con validación
- Reglas de detección que generan alertas con severidad
- Flujo de triaje de alertas con auditoría
- Arquitectura por capas, pruebas automáticas y CI

## Hitos

- [ ] API de ingesta con validación y pruebas
- [ ] Motor de reglas que genera alertas con severidad
- [ ] Flujo de triaje con auditoría
- [ ] Docker Compose y CI
- [ ] README bilingüe y caso de estudio

## Riesgos

- Alcance creciente: limitar la primera versión a un tipo de evento
- Ruido de alertas: ajustar reglas con datos de ejemplo realistas

## Decisiones abiertas

- Persistencia: base relacional y herramienta de migraciones
- Autenticación: cómo inician sesión los analistas

## Criterios de terminado

- Repositorio público con README bilingüe
- Pruebas y CI en verde en cada push
- Docker Compose para ejecutarlo en un comando

[Volver al portafolio](../../README.es.md)
