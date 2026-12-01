# telemetry-vault

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Phase | Later |
| Effort | M |
| Stack | MongoDB · Python · Docker |
| What it proves | NoSQL · MongoDB |
| Depends on | sentinel-soc |

A NoSQL project that models event telemetry as documents and answers analytical questions with aggregation pipelines.

<img src="../../assets/en/arch/telemetry-vault.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Document schema design and validation rules
- Time-series collections and index strategy
- Aggregation pipelines for metrics and rankings
- Python analysis with reproducible notebooks

## Milestones

- [ ] Document schema and validation rules
- [ ] Loader with realistic synthetic events
- [ ] Aggregation pipelines for metrics and rankings
- [ ] Index strategy backed by explain plans
- [ ] Write-up comparing it with a relational design

## Risks

- Unbounded documents: model growth up front
- Cargo-cult NoSQL: justify each choice against SQL

## Open decisions

- Time-series or plain collections
- Embedding versus referencing

## Definition of done

- Schema decisions documented against a relational alternative
- Indexes justified with measured query plans
- Docker Compose with seed data

[Back to the portfolio](../../README.md)
