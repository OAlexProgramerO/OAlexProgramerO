# Sentinel SOC

English · [Español](README.es.md)

> This is the current active project. V0.0.1 contains the Phase 0 planning and architecture baseline; application implementation has not started.

| | |
| --- | --- |
| Status | V0.0.1 - In development - active project |
| Phase | Now |
| Effort | L |
| Stack | Java 21 · Spring Boot |
| Repository | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) |
| What it proves | Java · Spring Boot · Defensive security |
| Depends on | none |

CURRENT ACTIVE PROJECT - Sentinel SOC V0.0.1 is a defensive Security Operations Center backend currently in Phase 0 planning and architecture. Its objective is to implement authorized event ingestion, normalization, explainable rule-based detection, alert triage, incident investigation and auditable evidence in Java 21 and Spring Boot. No application feature is implemented yet; the repository currently contains the charter, requirements, proposed architecture, ADRs, threat model and verification baseline.

<img src="../../assets/en/arch/sentinel-soc.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Authorized event ingestion and validation
- Normalization for explainable, versioned detection rules
- Alert severity, triage and optional incident workflows
- Audit evidence with testable security controls
- A locally runnable modular monolith; PostgreSQL remains a candidate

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

- V0.0.1 bilingual Phase 0 baseline documented
- Charter, scope, requirements and verification record published
- Proposed architecture, threat model and open decisions recorded

[Back to the portfolio](../../README.md)
