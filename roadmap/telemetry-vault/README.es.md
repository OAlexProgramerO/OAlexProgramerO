# telemetry-vault

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | Planeado |
| Fase | Después |
| Esfuerzo | M |
| Stack | MongoDB · Python · Docker |
| Qué demuestra | NoSQL · MongoDB |
| Depende de | sentinel-soc |

Un proyecto NoSQL que modela telemetría de eventos como documentos y responde preguntas analíticas con pipelines de agregación.

<img src="../../assets/es/arch/telemetry-vault.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Diseño de esquema documental y reglas de validación
- Colecciones de series de tiempo y estrategia de índices
- Pipelines de agregación para métricas y rankings
- Análisis en Python con notebooks reproducibles

## Hitos

- [ ] Esquema documental y reglas de validación
- [ ] Cargador con eventos sintéticos realistas
- [ ] Pipelines de agregación para métricas y rankings
- [ ] Estrategia de índices respaldada por planes de ejecución
- [ ] Informe comparándolo con un diseño relacional

## Riesgos

- Documentos sin límite: modelar el crecimiento desde el inicio
- NoSQL por moda: justificar cada decisión frente a SQL

## Decisiones abiertas

- Series de tiempo o colecciones normales
- Incrustar frente a referenciar

## Criterios de terminado

- Decisiones de esquema documentadas frente a una alternativa relacional
- Índices justificados con planes de consulta medidos
- Docker Compose con datos de ejemplo

[Volver al portafolio](../../README.es.md)
