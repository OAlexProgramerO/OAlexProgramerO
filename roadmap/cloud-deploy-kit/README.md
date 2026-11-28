# cloud-deploy-kit

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Stack | AWS · Docker · GitHub Actions · Linux |
| What it proves | AWS · Linux · Docker · GitHub Actions |

A cloud project that takes a finished application to AWS with automated pipelines, keeping the single-instance SQLite design in mind.

## Planned scope

- Container deployment of PQRS Flow on AWS
- Infrastructure described as code
- CI/CD pipeline with build, test and deploy gates
- Backups copied to object storage
- Health checks and basic monitoring

## Definition of done

- One command or one merge deploys the stack
- Rollback procedure tested and documented
- Cost estimate documented

[Back to the portfolio](../../README.md)
