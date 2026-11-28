# WiFi Tunja Smart Predictor

English · [Español](README.es.md)

Repository: [OAlexProgramerO/wifi-tunja-smart-predictor](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

| | |
| --- | --- |
| Status | V8.12.0, in active development |
| Stack | Python 3.11+ · scikit-learn · FastAPI · Streamlit · SQLite · Docker Compose |
| Quality | pytest · Ruff · Black · GitHub Actions |

<img src="../../assets/en/stats/wifi-tunja-smart-predictor.svg" alt="WiFi Tunja Smart Predictor key facts" width="100%">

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

## How it works

<img src="../../assets/en/diagrams/wifi-pipeline.svg" alt="WiFi Tunja Smart Predictor pipeline" width="100%">

```text
api/                             FastAPI routes and schemas
assistant_api/                   deterministic assistant service
app/                             Streamlit dashboard
src/wifi_tunja_smart_predictor/  reusable package shared by API and dashboard
scripts/                         generate, prepare, train, evaluate, verify
docs/                            architecture, methodology, API guides
```

## Engineering highlights

**No data leakage.** The row timestamp is the prediction time. Historical features refer to earlier hours, and the targets are never model inputs. Evaluation is chronological, imputers, encoders and scalers learn from the training period only, and test metrics never select a model.

**One codebase, several front doors.** The API and the dashboard call the same inference functions in a reusable package, and scripts only orchestrate.

**Honest about uncertainty.** Probabilities are model scores, not calibrated confidence. Drift monitoring reports statistical shift without claiming it is model degradation. Missing fields are shown as unavailable instead of being inferred.

**Governed experiments.** Completed experiments can be compared when they are compatible, evaluated against named policy versions, and recorded as immutable runs. Each new evaluation writes a privacy-safe audit event with a SHA-256 digest.

**Offline-verifiable evidence.** Audit exports come with a manifest, and a command-line verifier checks structure, filters, record count and digest without starting the app or touching the network. A valid digest detects accidental changes; it is not proof of authenticity, and the documentation says so.

**Reproducible deployment.** One `docker compose up` generates the synthetic dataset, trains and evaluates both models in managed volumes, and starts the API, the assistant and the dashboard with health checks.

**Privacy-safe operations.** Request lifecycle logs correlate through `X-Request-ID` without recording chat messages or request bodies.

## How it grew

<img src="../../assets/en/diagrams/wifi-evolution.svg" alt="WiFi Tunja Smart Predictor evolution" width="100%">

## Scope

The official MinTIC data is descriptive and municipal in granularity. It does not provide neighborhood coverage, live availability, traffic or saturation. Authentication, production rate limiting and a penetration-tested deployment are not provided.
