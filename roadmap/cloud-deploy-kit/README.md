# cloud-deploy-kit

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Phase | Next |
| Effort | L |
| Stack | AWS · Docker · GitHub Actions · Linux |
| What it proves | AWS · Linux · Docker · GitHub Actions |
| Depends on | pqrs-flow |

A cloud project that takes a finished application to AWS with automated pipelines, keeping the single-instance SQLite design in mind.

<img src="../../assets/en/arch/cloud-deploy-kit.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Container deployment of PQRS Flow on AWS
- Infrastructure described as code
- CI/CD pipeline with build, test and deploy gates
- Backups copied to object storage
- Health checks and basic monitoring

## Milestones

- [ ] Containerized PQRS Flow reachable on AWS
- [ ] Infrastructure described as code
- [ ] Pipeline with build, test and deploy gates
- [ ] Backups copied to object storage
- [ ] Rollback tested and costs documented

## Risks

- SQLite means a single instance: no horizontal scaling
- Cost surprises: set budgets and alarms first

## Open decisions

- Compute service
- Secrets management

## Definition of done

- One command or one merge deploys the stack
- Rollback procedure tested and documented
- Cost estimate documented

[Back to the portfolio](../../README.md)
