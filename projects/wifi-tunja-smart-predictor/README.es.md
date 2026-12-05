# WiFi Tunja Smart Predictor

[English](README.md) · Español

Repositorio: [OAlexProgramerO/wifi-tunja-smart-predictor](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

| | |
| --- | --- |
| Estado | **COMPLETADO** - V10.0.0, versión estable de portafolio |
| Stack | Python 3.11+ · scikit-learn · FastAPI · Streamlit · SQLite · Docker Compose |
| Calidad | pytest · Ruff · Black · GitHub Actions |

<img src="../../assets/es/stats/wifi-tunja-smart-predictor.svg" alt="Datos clave de WiFi Tunja Smart Predictor" width="100%">

> [!IMPORTANT]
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

<img src="../../assets/es/diagrams/wifi-pipeline.svg" alt="WiFi Tunja Smart Predictor pipeline" width="100%">

## Anatomía

<img src="../../assets/es/anatomy/wifi-tunja-smart-predictor.svg" alt="Anatomía de WiFi Tunja Smart Predictor" width="100%">

```text
api/                             rutas y esquemas de FastAPI
assistant_api/                   servicio de asistente determinista
app/                             dashboard de Streamlit
src/wifi_tunja_smart_predictor/  paquete reutilizable compartido por API y dashboard
scripts/                         generar, preparar, entrenar, evaluar, verificar
docs/                            arquitectura, metodología, guías de la API
```

## Análisis a fondo

### Datos y prevención de fuga

La marca de tiempo de la fila es el momento de la predicción. Las features históricas de conexión se refieren a horas anteriores y los snapshots de red resumen el periodo previo. `demand_level` y `connections_next_hour` nunca son entradas del modelo ni se usan en el preprocesamiento de inferencia. La evaluación es cronológica, imputadores, codificadores y escaladores aprenden solo del periodo de entrenamiento y las métricas de prueba nunca seleccionan un modelo.

<img src="../../assets/es/diagrams/wifi-leakage.svg" alt="Leakage guard" width="100%">

### Selección de modelos

Cinco candidatos de clasificación y dos de regresión se comparan en la misma partición cronológica. El clasificador se elige por F1 de validación para la clase HIGH y el regresor por MAE de validación. El intervalo de regresión se calibra con los residuos de validación mediante predicción conforme dividida. Las probabilidades son puntajes del modelo, no confianza calibrada.

<img src="../../assets/es/diagrams/wifi-models.svg" alt="Model selection" width="100%">

Las métricas detrás de esas decisiones son estándar:

$$
F_1 = \frac{2 \cdot \text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}}
\qquad
\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} \left| y_i - \hat{y}_i \right|
$$

Y la predicción conforme dividida ensancha la estimación puntual con un cuantil empírico de los residuos de validación:

$$
\hat{C}(x) = \left[ \hat{y}(x) - q,\; \hat{y}(x) + q \right],
\qquad
q = \operatorname{Quantile}_{\lceil (n+1)(1-\alpha) \rceil / n} \left( \left| y_i - \hat{y}_i \right| \right)
$$

### Predicción de escenarios

Una persona elige una zona y una hora sintéticas. El constructor de escenarios resuelve puntos de acceso sintéticos, añade contexto de análogos históricos, construye features con semántica de tiempo de predicción y devuelve la clase, el puntaje, una estimación de conexiones y un intervalo. Un escenario se puede guardar como experimento con procedencia y huellas.

<img src="../../assets/es/diagrams/wifi-scenario.svg" alt="Scenario prediction" width="100%">

<details>
<summary>El mismo flujo como secuencia de Mermaid</summary>

```mermaid
sequenceDiagram
    autonumber
    actor User as Usuario
    participant UI as Streamlit
    participant API as FastAPI
    participant SC as Constructor de escenarios
    participant ML as Modelos
    User->>UI: zona, fecha y hora, capacidad
    UI->>API: POST /scenario/predict
    API->>SC: resolver puntos de acceso sintéticos y análogos históricos
    SC-->>API: features con semántica de tiempo de predicción
    API->>ML: clasificador y regresor
    ML-->>API: clase, puntaje, estimación e intervalo
    API-->>UI: respuesta
    UI-->>User: resultado y experimento guardado opcional
```

</details>

### El asistente

Un asistente determinista responde en español e inglés, sin distinguir mayúsculas ni puntuación. El ruteo de intención envía la pregunta al servicio de escenarios, al análisis histórico o al contexto del dashboard, y la respuesta se construye con el resultado de la herramienta, así que no interviene ningún modelo de lenguaje ni credencial. Los registros del ciclo de solicitudes se correlacionan con `X-Request-ID` sin guardar los mensajes del chat.

<img src="../../assets/es/diagrams/wifi-assistant.svg" alt="Assistant" width="100%">

### Datos oficiales de conectividad

Un dataset opcional de internet fijo de MinTIC se actualiza a demanda, se valida y se guarda como snapshot local con procedencia en su propio volumen, así que sigue disponible cuando la fuente cae. La página Real Connectivity ofrece cuotas de proveedores y HHI, comparación de periodos, calidad y cobertura de datos, exportes e historial de actualizaciones. Son registros descriptivos de suscripciones, no tráfico WiFi, congestión ni saturación.

<img src="../../assets/es/diagrams/wifi-official.svg" alt="Official data flow" width="100%">

La concentración de proveedores usa el índice Herfindahl-Hirschman sobre las cuotas reportadas del periodo seleccionado:

$$
\mathrm{HHI} = \sum_{i=1}^{k} s_i^{2}
$$

donde $s_i$ es la cuota del proveedor $i$ entre las suscripciones reportadas.

### Gobernanza de experimentos

Los experimentos completados se pueden comparar cuando son compatibles, revisar contra compuertas de aceptación, evaluar contra versiones de políticas con nombre y guardar como ejecuciones inmutables. Cada evaluación nueva escribe un evento de auditoría seguro para la privacidad con un resumen SHA-256, los exportes traen un manifiesto y un verificador por línea de comandos sin conexión revisa estructura, filtros, conteo de registros y resumen sin iniciar la app ni usar la red. Un resumen válido detecta cambios accidentales; no prueba autenticidad, y la documentación lo dice.

<img src="../../assets/es/diagrams/wifi-governance.svg" alt="Governance chain" width="100%">

<details>
<summary>La misma cadena como diagrama de flujo de Mermaid</summary>

```mermaid
flowchart LR
    E[Ejecución de experimento] --> C[Comparación por pares]
    C --> G{Compuertas de aceptación}
    G --> P[Versión de política]
    P --> PR[Ejecución de política inmutable]
    PR --> A[Evento de auditoría con SHA-256]
    A --> X[Exporte JSON o CSV y manifiesto]
    X --> V[Verificador sin conexión]
    V --> H[(Historial de verificación)]
    H --> S[Resumen y chequeo de consistencia]
```

</details>

### Despliegue reproducible

Un solo `docker compose up` genera el dataset sintético, entrena y evalúa ambos modelos en volúmenes gestionados e inicia la API, el asistente y el dashboard con chequeos de salud. Se puede ejecutar una prueba de humo desde el contenedor del dashboard.

<img src="../../assets/es/diagrams/wifi-compose.svg" alt="Compose services" width="100%">

## Cómo creció

<img src="../../assets/es/diagrams/wifi-evolution.svg" alt="Evolution" width="100%">

## Alcance

Los datos oficiales de MinTIC son descriptivos y de granularidad municipal. No aportan cobertura por barrio, disponibilidad en vivo, tráfico ni saturación. No se incluyen autenticación, límites de tasa de producción ni un despliegue sometido a pruebas de penetración.
