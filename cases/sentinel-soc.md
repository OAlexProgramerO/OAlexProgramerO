[← Back to profile](../README.md)

# Sentinel SOC

**In development · v0.5.13**

The foundation of a defensive security operations backend: an asset registry with a tamper-resistant audit trail.

[View the repository →](https://github.com/OAlexProgramerO/sentinel-soc)

## The problem

Before a SOC can detect anything, it needs to know which assets exist and who changed them.

## Architecture

<img src="../assets/en/cases/sentinel-soc-architecture.svg" alt="Sentinel SOC architecture" width="100%">

## Key decisions

| Decision | Why |
| --- | --- |
| Modular monolith | One process and one database while the domain is small |
| Change and audit row in one transaction | A change cannot be saved without its record |
| Identity provided by an upstream adapter | The core stays independent of any provider |
| RFC 9457 Problem Details | Predictable errors that do not leak internals |

## Security

- Deny by default, with admin, analyst and auditor roles
- The runtime database role cannot update, delete or truncate audit rows, verified by integration tests

## Quality

Integration tests against PostgreSQL, request correlation tests and CI workflows.

## Release history

<img src="../assets/en/cases/sentinel-soc-history.svg" alt="Sentinel SOC release history" width="100%">

## Known limits

- No identity provider or sign-in flow is configured
- Event ingestion, detection rules, alerts and incidents are not implemented
