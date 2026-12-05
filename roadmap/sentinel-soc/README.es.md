# Sentinel SOC

[English](README.md) · Español

> Este es el proyecto activo actual. V0.0.1 contiene la línea base de planificación y arquitectura de la fase 0; la implementación de la aplicación aún no ha comenzado.

| | |
| --- | --- |
| Estado | V0.0.1 - En desarrollo - proyecto activo |
| Fase | Ahora |
| Esfuerzo | L |
| Stack | Java 21 · Spring Boot |
| Repositorio | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) |
| Qué demuestra | Java · Spring Boot · Seguridad defensiva |
| Depende de | ninguno |

PROYECTO ACTIVO ACTUAL - Sentinel SOC V0.0.1 es un backend defensivo de Centro de Operaciones de Seguridad que actualmente se encuentra en la fase 0 de planificación y arquitectura. Su objetivo es implementar ingesta autorizada de eventos, normalización, detección explicable basada en reglas, clasificación de alertas, investigación de incidentes y evidencia auditable en Java 21 y Spring Boot. Aún no hay funcionalidades de aplicación implementadas; el repositorio contiene el charter, requisitos, arquitectura propuesta, ADR, modelo de amenazas y línea base de verificación.

<img src="../../assets/es/arch/sentinel-soc.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Ingesta y validación de eventos autorizados
- Normalización para detección explicable con reglas versionadas
- Severidad de alertas, triaje y flujos opcionales de incidentes
- Evidencia de auditoría con controles de seguridad verificables
- Monolito modular ejecutable localmente; PostgreSQL sigue siendo candidato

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

- Línea base bilingüe de la fase 0 V0.0.1 documentada
- Charter, alcance, requisitos y registro de verificación publicados
- Arquitectura propuesta, modelo de amenazas y decisiones abiertas registrados

[Volver al portafolio](../../README.es.md)
