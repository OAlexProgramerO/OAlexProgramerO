# WiFi Tunja Smart Predictor

English · [Español](README.es.md)

Repository: [OAlexProgramerO/wifi-tunja-smart-predictor](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

| | |
| --- | --- |
| Status | V8.12.0, in active development |
| Stack | Python · scikit-learn · FastAPI · Streamlit · SQLite · Docker Compose |
| Quality | pytest · Ruff · Black · GitHub Actions |

## Problem

How can an hourly WiFi demand classification system be structured as maintainable software? The project covers the whole path: generate data, validate and prepare it, train and evaluate candidate models, then serve the selected pipeline through an API and a dashboard.

## Solution

- Deterministic synthetic dataset: about 60,000 rows, 30 access points and 12 zones covering 2024 and 2025.
- Chronological train, validation and test periods, with preprocessing fitted on the training period only.
- Five classification candidates and two regression candidates, with a regression interval calibrated by split conformal prediction.
- FastAPI service with typed contracts for prediction and scenario simulation.
- Streamlit dashboard with scenario prediction, experiment history, model performance and geospatial views.
- Deterministic, tool-grounded assistant API in English and Spanish that needs no LLM credential.
- Optional descriptive analytics from an official MinTIC fixed-internet dataset, kept separate from the synthetic models.

## Highlights

- Leakage prevention: targets and future information are never model inputs.
- Capacity planning and scenario workbench with deterministic allocation, sensitivity and robustness runs.
- Experiment orchestration, pairwise comparison, metric acceptance gates and reusable versioned evaluation policies.
- Privacy-safe audit events with local digests, filtered JSON and CSV exports, and an offline verifier with verification history.
- One-command Docker Compose deployment with persistent volumes.

## Architecture

```text
Synthetic CSV → validation and deduplication → temporal split
                                    ↓
                       scikit-learn Pipeline (fit on train)
                         ↙                         ↘
                  FastAPI API                Streamlit dashboard
```

```text
api/                             FastAPI routes and schemas
assistant_api/                   deterministic assistant service
app/                             Streamlit dashboard
src/wifi_tunja_smart_predictor/  reusable package
scripts/                         generate, prepare, train, evaluate, verify
docs/                            architecture, methodology, API guides
```

## Scope

All demand, weather, events, coordinates and network metrics are simulated. Metrics describe synthetic targets only and do not establish predictive performance for real public WiFi demand. The official MinTIC data is descriptive and municipal in granularity.
