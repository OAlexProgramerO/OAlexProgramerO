# WiFi Tunja Smart Predictor

English · [Español](README.es.md)

Repository: [OAlexProgramerO/wifi-tunja-smart-predictor](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

| | |
| --- | --- |
| Status | **COMPLETED** - V10.0.0 stable portfolio release |
| Stack | Python 3.11+ · scikit-learn · FastAPI · Streamlit · SQLite · Docker Compose |
| Quality | pytest · Ruff · Black · GitHub Actions |

<img src="../../assets/en/stats/wifi-tunja-smart-predictor.svg" alt="WiFi Tunja Smart Predictor key facts" width="100%">

> [!IMPORTANT]
> All demand, weather, events, coordinates and network metrics in the models are synthetic. Metrics describe synthetic targets and do not establish predictive performance for real public WiFi demand in Tunja.

## The problem

How can an hourly WiFi demand classification system be structured as maintainable software? The project covers the whole path: generate data, validate and prepare it, train and evaluate candidate models, then serve the selected pipeline through an API and a dashboard.

## What it does

- Predicts `demand_level` (LOW or HIGH) with a classifier, and `connections_next_hour` with a separate regressor that returns an interval calibrated by split conformal prediction.
- Maps a synthetic location and time to historical context through a scenario builder, so a user can ask what the demand will be in a zone at a given hour.
- Answers questions in English and Spanish through a deterministic, tool-grounded assistant that needs no LLM credential.
- Plans capacity: what-if scenarios, deterministic budget allocation and bounded sensitivity runs.
- Adds descriptive analytics from an official MinTIC fixed-internet dataset, kept strictly separate from the synthetic models.
- Treats model work as governed experiments: orchestration, pairwise comparison, acceptance gates, reusable policies and an audit trail.

<img src="../../assets/en/diagrams/wifi-pipeline.svg" alt="WiFi Tunja Smart Predictor pipeline" width="100%">

## Anatomy

<img src="../../assets/en/anatomy/wifi-tunja-smart-predictor.svg" alt="WiFi Tunja Smart Predictor anatomy" width="100%">

```text
api/                             FastAPI routes and schemas
assistant_api/                   deterministic assistant service
app/                             Streamlit dashboard
src/wifi_tunja_smart_predictor/  reusable package shared by API and dashboard
scripts/                         generate, prepare, train, evaluate, verify
docs/                            architecture, methodology, API guides
```

## Deep dives

### Data and leakage prevention

The row timestamp is the prediction time. Historical connection features refer to earlier hours and network snapshots summarize the preceding period. `demand_level` and `connections_next_hour` are never model inputs and are not used by inference preprocessing. Evaluation is chronological, imputers, encoders and scalers learn from the training period only, and test metrics never select a model.

<img src="../../assets/en/diagrams/wifi-leakage.svg" alt="Leakage guard" width="100%">

### Model selection

Five classification candidates and two regression candidates are compared on the same chronological split. The classifier is selected by validation F1 for the HIGH class and the regressor by validation MAE. The regression interval is calibrated from validation residuals with split conformal prediction. Probabilities are model scores, not calibrated confidence.

<img src="../../assets/en/diagrams/wifi-models.svg" alt="Model selection" width="100%">

The metrics behind those choices are standard:

$$
F_1 = \frac{2 \cdot \text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}}
\qquad
\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} \left| y_i - \hat{y}_i \right|
$$

And split conformal prediction widens the point estimate by an empirical quantile of the validation residuals:

$$
\hat{C}(x) = \left[ \hat{y}(x) - q,\; \hat{y}(x) + q \right],
\qquad
q = \operatorname{Quantile}_{\lceil (n+1)(1-\alpha) \rceil / n} \left( \left| y_i - \hat{y}_i \right| \right)
$$

### Scenario prediction

A user picks a synthetic zone and time. The scenario builder resolves synthetic access points, adds historical analog context, builds prediction-time features and returns the class, the score, a connections estimate and an interval. A scenario can be saved as an experiment with provenance and fingerprints.

<img src="../../assets/en/diagrams/wifi-scenario.svg" alt="Scenario prediction" width="100%">

<details>
<summary>The same flow as a Mermaid sequence</summary>

```mermaid
sequenceDiagram
    autonumber
    actor User as User
    participant UI as Streamlit
    participant API as FastAPI
    participant SC as Scenario builder
    participant ML as Models
    User->>UI: zone, date and time, capacity
    UI->>API: POST /scenario/predict
    API->>SC: resolve synthetic access points and historical analogs
    SC-->>API: prediction-time features
    API->>ML: classifier and regressor
    ML-->>API: class, score, estimate and interval
    API-->>UI: response
    UI-->>User: result and optional saved experiment
```

</details>

### The assistant

A deterministic assistant answers in English and Spanish, insensitive to case and punctuation. Intent routing sends a question to the scenario service, to historical analysis or to dashboard context, and the reply is built from the tool result, so no language model or credential is involved. Request lifecycle logs correlate through `X-Request-ID` without recording chat messages.

<img src="../../assets/en/diagrams/wifi-assistant.svg" alt="Assistant" width="100%">

### Official connectivity data

An optional MinTIC fixed-internet dataset is refreshed on demand, validated and kept as a local snapshot with provenance in its own volume, so it stays available when the source is down. The Real Connectivity page offers provider shares and HHI, period comparison, data quality and coverage, exports and refresh history. These are descriptive subscription records, not WiFi traffic, congestion or saturation.

<img src="../../assets/en/diagrams/wifi-official.svg" alt="Official data flow" width="100%">

Provider concentration uses the Herfindahl-Hirschman index over the reported shares of the selected period:

$$
\mathrm{HHI} = \sum_{i=1}^{k} s_i^{2}
$$

where $s_i$ is the share of provider $i$ among the reported subscriptions.

### Experiment governance

Completed experiments can be compared when they are compatible, checked against acceptance gates, evaluated against named policy versions and stored as immutable runs. Each new evaluation writes a privacy-safe audit event with a SHA-256 digest, exports come with a manifest, and an offline command-line verifier checks structure, filters, record count and digest without starting the app or touching the network. A valid digest detects accidental changes; it is not proof of authenticity, and the documentation says so.

<img src="../../assets/en/diagrams/wifi-governance.svg" alt="Governance chain" width="100%">

<details>
<summary>The same chain as a Mermaid flowchart</summary>

```mermaid
flowchart LR
    E[Experiment run] --> C[Pairwise comparison]
    C --> G{Acceptance gates}
    G --> P[Named policy version]
    P --> PR[Immutable policy run]
    PR --> A[Audit event with SHA-256]
    A --> X[JSON or CSV export and manifest]
    X --> V[Offline verifier]
    V --> H[(Verification history)]
    H --> S[Summary and consistency check]
```

</details>

### Reproducible deployment

One `docker compose up` generates the synthetic dataset, trains and evaluates both models in managed volumes, and starts the API, the assistant and the dashboard with health checks. A smoke test can be run from the dashboard container.

<img src="../../assets/en/diagrams/wifi-compose.svg" alt="Compose services" width="100%">

## How it grew

<img src="../../assets/en/diagrams/wifi-evolution.svg" alt="Evolution" width="100%">

## Scope

The official MinTIC data is descriptive and municipal in granularity. It does not provide neighborhood coverage, live availability, traffic or saturation. Authentication, production rate limiting and a penetration-tested deployment are not provided.
