# WiFi Tunja Smart Predictor

[English](README.md) · Español

Repositorio: [OAlexProgramerO/wifi-tunja-smart-predictor](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

| | |
| --- | --- |
| Estado | V8.12.0, en desarrollo activo |
| Stack | Python 3.11+ · scikit-learn · FastAPI · Streamlit · SQLite · Docker Compose |
| Calidad | pytest · Ruff · Black · GitHub Actions |

<img src="../../assets/es/stats/wifi-tunja-smart-predictor.svg" alt="Datos clave de WiFi Tunja Smart Predictor" width="100%">

> Toda la demanda, el clima, los eventos, las coordenadas y las métricas de red de los modelos son sintéticos. Las métricas describen objetivos sintéticos y no establecen desempeño predictivo para la demanda real de WiFi público en Tunja.

## El problema

¿Cómo se puede estructurar un sistema de clasificación de demanda horaria de WiFi como software mantenible? El proyecto cubre todo el camino: generar datos, validarlos y prepararlos, entrenar y evaluar modelos candidatos y servir el pipeline seleccionado mediante una API y un dashboard.

## Qué hace

- Predice `demand_level` (LOW o HIGH) con un clasificador y `connections_next_hour` con un regresor aparte que devuelve un intervalo calibrado por predicción conforme dividida.
- Convierte una ubicación y una hora sintéticas en contexto histórico con un constructor de escenarios, para preguntar cuánta demanda habrá en una zona a una hora dada.
- Responde preguntas en español e inglés con un asistente determinista basado en herramientas que no necesita credenciales de un LLM.
- Planea capacidad: escenarios what-if, asignación determinista de presupuesto y ejecuciones de sensibilidad acotadas.
- Suma analítica descriptiva de un dataset oficial de internet fijo de MinTIC, estrictamente separada de los modelos sintéticos.
- Trata el trabajo con modelos como experimentos gobernados: orquestación, comparación por pares, compuertas de aceptación, políticas reutilizables y auditoría.

## Cómo funciona

<img src="../../assets/es/diagrams/wifi-pipeline.svg" alt="Pipeline de WiFi Tunja Smart Predictor" width="100%">

```text
api/                             rutas y esquemas de FastAPI
assistant_api/                   servicio de asistente determinista
app/                             dashboard de Streamlit
src/wifi_tunja_smart_predictor/  paquete reutilizable compartido por API y dashboard
scripts/                         generar, preparar, entrenar, evaluar, verificar
docs/                            arquitectura, metodología, guías de la API
```

## Aspectos de ingeniería

**Sin fuga de datos.** La marca de tiempo de la fila es el momento de la predicción. Las features históricas se refieren a horas anteriores y los objetivos nunca son entradas del modelo. La evaluación es cronológica, imputadores, codificadores y escaladores aprenden solo del periodo de entrenamiento y las métricas de prueba nunca seleccionan un modelo.

**Un código, varias puertas de entrada.** La API y el dashboard llaman las mismas funciones de inferencia de un paquete reutilizable, y los scripts solo orquestan.

**Honesto con la incertidumbre.** Las probabilidades son puntajes del modelo, no confianza calibrada. El monitoreo de deriva reporta cambio estadístico sin afirmar que sea degradación del modelo. Los campos faltantes se muestran como no disponibles en lugar de inferirse.

**Experimentos gobernados.** Los experimentos completados se pueden comparar cuando son compatibles, evaluar contra versiones de políticas con nombre y registrar como ejecuciones inmutables. Cada evaluación nueva escribe un evento de auditoría seguro para la privacidad con un resumen SHA-256.

**Evidencia verificable sin conexión.** Los exportes de auditoría traen un manifiesto y un verificador por línea de comandos revisa estructura, filtros, conteo de registros y resumen sin iniciar la app ni usar la red. Un resumen válido detecta cambios accidentales; no prueba autenticidad, y la documentación lo dice.

**Despliegue reproducible.** Un solo `docker compose up` genera el dataset sintético, entrena y evalúa ambos modelos en volúmenes gestionados e inicia la API, el asistente y el dashboard con chequeos de salud.

**Operación segura para la privacidad.** Los registros del ciclo de solicitudes se correlacionan con `X-Request-ID` sin guardar mensajes del chat ni cuerpos de solicitud.

## Cómo creció

<img src="../../assets/es/diagrams/wifi-evolution.svg" alt="Evolución de WiFi Tunja Smart Predictor" width="100%">

## Alcance

Los datos oficiales de MinTIC son descriptivos y de granularidad municipal. No aportan cobertura por barrio, disponibilidad en vivo, tráfico ni saturación. No se incluyen autenticación, límites de tasa de producción ni un despliegue sometido a pruebas de penetración.
