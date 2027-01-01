[← Back to profile](../README.md)

# WiFi Tunja Smart Predictor

**Stable · V10.0.0**

Machine learning that estimates WiFi demand by place and hour, served through an API and a dashboard. All data is synthetic.

[View the repository →](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

## The problem

Estimate whether demand will be high in the next hour, and how many connections to expect, without using information from the future.

## Architecture

<img src="../assets/en/cases/wifi-tunja-smart-predictor-architecture.svg" alt="WiFi Tunja Smart Predictor architecture" width="100%">

## Key decisions

| Decision | Why |
| --- | --- |
| Chronological split | A random split would leak future behaviour into training |
| Targets never used as inputs | Prevents data leakage |
| Five classifiers and two regressors | The model is chosen by evidence, not by preference |
| Request schemas reject extra fields | Keeps the prediction contract strict |

## Security

- No personal identifiers or precise user location are requested
- Assistant queries use fixed allowlists and never run arbitrary code or SQL

## Quality

Automated tests, CI, dependency auditing, diagnostics report and structured logs.

## Release history

<img src="../assets/en/cases/wifi-tunja-smart-predictor-history.svg" alt="WiFi Tunja Smart Predictor release history" width="100%">

Git tags show the package version (1.0.0) that the V10.0.0 milestone publishes.

## Known limits

- Every observation and outcome is synthetic, so metrics say nothing about real networks
- No durable audit retention or centralized log aggregation
