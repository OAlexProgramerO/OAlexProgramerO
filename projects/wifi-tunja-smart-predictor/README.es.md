# WiFi Tunja Smart Predictor

[English](README.md) · Español

Repositorio: [OAlexProgramerO/wifi-tunja-smart-predictor](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

| | |
| --- | --- |
| Estado | V8.12.0, en desarrollo activo |
| Stack | Python · scikit-learn · FastAPI · Streamlit · SQLite · Docker Compose |
| Calidad | pytest · Ruff · Black · GitHub Actions |

## Problema

¿Cómo se puede estructurar un sistema de clasificación de demanda horaria de WiFi como software mantenible? El proyecto cubre todo el camino: generar datos, validarlos y prepararlos, entrenar y evaluar modelos candidatos y servir el pipeline seleccionado mediante una API y un dashboard.

## Solución

- Dataset sintético determinista: cerca de 60.000 filas, 30 puntos de acceso y 12 zonas entre 2024 y 2025.
- Periodos cronológicos de entrenamiento, validación y prueba, con el preprocesamiento ajustado solo con el periodo de entrenamiento.
- Cinco candidatos de clasificación y dos de regresión, con intervalo de regresión calibrado por predicción conforme dividida.
- Servicio FastAPI con contratos tipados para predicción y simulación de escenarios.
- Dashboard en Streamlit con predicción de escenarios, historial de experimentos, desempeño de modelos y vistas geoespaciales.
- API de asistente determinista y basada en herramientas, en español e inglés, sin necesidad de credenciales de un LLM.
- Analítica descriptiva opcional con el dataset oficial de internet fijo de MinTIC, separada de los modelos sintéticos.

## Aspectos destacados

- Prevención de fuga de datos: los objetivos y la información futura nunca son entradas del modelo.
- Planeación de capacidad y banco de escenarios con asignación determinista, sensibilidad y robustez.
- Orquestación de experimentos, comparación por pares, compuertas de aceptación de métricas y políticas de evaluación versionadas y reutilizables.
- Eventos de auditoría seguros para la privacidad con resúmenes locales, exportaciones JSON y CSV filtradas y un verificador sin conexión con historial de verificaciones.
- Despliegue con Docker Compose en un solo comando y volúmenes persistentes.

## Arquitectura

```text
CSV sintético → validación y deduplicación → partición temporal
                                    ↓
                       Pipeline de scikit-learn (ajuste en entrenamiento)
                         ↙                         ↘
                  API FastAPI                Dashboard Streamlit
```

```text
api/                             rutas y esquemas de FastAPI
assistant_api/                   servicio de asistente determinista
app/                             dashboard de Streamlit
src/wifi_tunja_smart_predictor/  paquete reutilizable
scripts/                         generar, preparar, entrenar, evaluar, verificar
docs/                            arquitectura, metodología, guías de la API
```

## Alcance

Toda la demanda, el clima, los eventos, las coordenadas y las métricas de red son simulados. Las métricas describen objetivos sintéticos y no establecen desempeño predictivo para la demanda real de WiFi público. Los datos oficiales de MinTIC son descriptivos y de granularidad municipal.
