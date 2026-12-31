# sentinel-soc

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | In development |
| Phase | Now |
| Effort | L |
| Stack | Java 25 · Spring Boot · PostgreSQL · Docker |
| What it proves | Java · Spring Boot · Defensive security |
| Depends on | none |

An early foundation of a security operations backend: a versioned REST API with an asset registry and its audit trail. Event ingestion, detection rules, alerts and incidents are not implemented yet.

<img src="../../assets/en/arch/sentinel-soc.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Event ingestion API with validation
- Detection rules that raise alerts with severity
- Alert triage workflow with an audit trail
- Layered architecture, automated tests and CI

## Milestones

- [ ] Ingestion API with validation and tests
- [ ] Rule engine that raises alerts with severity
- [ ] Triage workflow with an audit trail
- [ ] Docker Compose and CI
- [ ] Bilingual README and case study

## Risks

- Scope creep: keep the first release to one event type
- Alert noise: tune rules with realistic sample data

## Open decisions

- Persistence: relational database and migration tool
- Authentication: how analysts sign in

## Definition of done

- Public repository with a bilingual README
- Tests and CI passing on every push
- Docker Compose to run it in one command

[Back to the portfolio](../../README.md)
