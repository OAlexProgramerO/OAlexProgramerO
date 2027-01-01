<p align="center">
  <img src="assets/en/banner.svg" alt="OAlexProgramerO - Data Analyst &amp; Software Developer" width="100%">
</p>

<p align="center">
  <a href="https://github.com/OAlexProgramerO/OAlexProgramerO/actions/workflows/quality.yml"><img src="https://img.shields.io/github/actions/workflow/status/OAlexProgramerO/OAlexProgramerO/quality.yml?branch=main&amp;label=quality&amp;logo=githubactions&amp;logoColor=white&amp;labelColor=1c0b3d&amp;style=flat-square&amp;color=a855f7" alt="quality"></a> <a href="https://github.com/OAlexProgramerO/OAlexProgramerO/actions/workflows/profile-data.yml"><img src="https://img.shields.io/github/actions/workflow/status/OAlexProgramerO/OAlexProgramerO/profile-data.yml?branch=main&amp;label=profile-data&amp;logo=githubactions&amp;logoColor=white&amp;labelColor=1c0b3d&amp;style=flat-square&amp;color=22d3ee" alt="profile-data"></a> <a href="https://github.com/OAlexProgramerO/OAlexProgramerO/security/code-scanning"><img src="https://img.shields.io/github/actions/workflow/status/OAlexProgramerO/OAlexProgramerO/codeql.yml?branch=main&amp;label=codeql&amp;logo=github&amp;logoColor=white&amp;labelColor=1c0b3d&amp;style=flat-square&amp;color=e879f9" alt="codeql"></a> <a href="https://github.com/OAlexProgramerO/OAlexProgramerO/commits/main"><img src="https://img.shields.io/github/last-commit/OAlexProgramerO/OAlexProgramerO?label=last%20commit&amp;labelColor=1c0b3d&amp;style=flat-square&amp;color=a855f7" alt="last commit"></a>
</p>

<p align="center">
  <a href="#featured"><img src="https://img.shields.io/badge/-Featured-a855f7?labelColor=1c0b3d&amp;style=flat-square" alt="Featured"></a> <a href="#playbook"><img src="https://img.shields.io/badge/-How_I_build-22d3ee?labelColor=1c0b3d&amp;style=flat-square" alt="How I build"></a> <a href="#evidence"><img src="https://img.shields.io/badge/-Evidence_map-e879f9?labelColor=1c0b3d&amp;style=flat-square" alt="Evidence map"></a> <a href="#live"><img src="https://img.shields.io/badge/-Live_stats-34d399?labelColor=1c0b3d&amp;style=flat-square" alt="Live stats"></a> <a href="#roadmap"><img src="https://img.shields.io/badge/-Roadmap-fbbf24?labelColor=1c0b3d&amp;style=flat-square" alt="Roadmap"></a> <a href="#universe"><img src="https://img.shields.io/badge/-Tech_universe-a855f7?labelColor=1c0b3d&amp;style=flat-square" alt="Tech universe"></a> <a href="#tools"><img src="https://img.shields.io/badge/-Under_the_hood-22d3ee?labelColor=1c0b3d&amp;style=flat-square" alt="Under the hood"></a>
</p>

<p align="center">
  <sub>I build complete systems: database, API, interface, tests and deployment. This portfolio grows one macro project per technology in my stack.</sub>
</p>

> [!TIP]
> Every graphic is generated from one JSON file. Open the collapsible blocks to see each system from the inside.

<p align="center"><img src="assets/en/terminal.svg" alt="terminal" width="100%"></p>

<p align="center"><img src="assets/ticker.svg" alt="stack ticker" width="100%"></p>

<p align="center"><picture><source media="(max-width: 600px)" srcset="assets/en/epic/system-map-mobile.svg"><img src="assets/en/epic/system-map.svg" alt="System map: PQRS Flow complete, WiFi Predictor stable, Sentinel SOC in development" width="100%"></picture></p>

<p align="center">
<a href="https://github.com/OAlexProgramerO/pqrs-flow"><img src="assets/en/epic/pqrs-flow.svg" alt="PQRS Flow: v1.0.0 · Complete. Citizen requests, tracking, roles, MFA and audit trail" width="32%"></a>
<a href="https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor"><img src="assets/en/epic/wifi-tunja-smart-predictor.svg" alt="WiFi Predictor: V10.0.0 · Stable. Demand forecasting with FastAPI and a dashboard" width="32%"></a>
<a href="https://github.com/OAlexProgramerO/sentinel-soc"><img src="assets/en/epic/sentinel-soc.svg" alt="Sentinel SOC: v0.5.13 · Building. Asset registry and audit trail for a defensive SOC" width="32%"></a>
</p>

<p align="center"><img src="assets/en/epic/pipeline.svg" alt="Build pipeline: problem, data model, API, interface, tests, deploy" width="100%"></p>


<p align="center"><img src="assets/en/repo-tracker.svg" alt="Repository progress" width="100%">
</p>

| Repository | What it offers | Status |
| --- | --- | --- |
| [PQRS Flow](https://github.com/OAlexProgramerO/pqrs-flow) | Submit, track and manage citizen requests; roles, MFA, audit trail | Complete, v1.0.0 |
| [WiFi Tunja Smart Predictor](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor) | ML pipeline, FastAPI service, Streamlit dashboard, bilingual assistant | Stable, V10.0.0 |
| [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | Versioned REST API, asset registry and audit trail on PostgreSQL | In development, v0.5.13 |
| retail-pulse | Planned retail operations app (PHP 8, Laravel) | No public repository yet |


<h3 align="center">Read the case studies</h3>
<p align="center"><a href="cases/pqrs-flow.md"><b>PQRS Flow</b></a> &nbsp;·&nbsp; <a href="cases/wifi-tunja-smart-predictor.md"><b>WiFi Tunja Smart Predictor</b></a> &nbsp;·&nbsp; <a href="cases/sentinel-soc.md"><b>Sentinel SOC</b></a></p>


## Every project, in detail

<img src="assets/en/detail/pqrs-flow.svg" alt="PQRS Flow, complete" width="100%">

<details>
<summary><b>Read about PQRS Flow</b></summary>

A complete PQRS platform. Citizens file a request, receive a unique case number and follow it with their email. Staff work from a protected panel with roles, TOTP MFA, business-day deadlines, secure attachments, reports and an append-only audit trail. Vanilla JavaScript frontend with no build step, a layered Express API, SQLite with versioned migrations, Docker and CI.

**Problem.** Requests scattered across email, paper forms and social media get lost, answered late or never answered.

**How it works.** Browser (HTML, CSS, vanilla JS) → Express API (routes and middleware) → Controllers (HTTP and validation) → Services (business rules) → Repositories (SQL) → SQLite (WAL, migrations).

**Technical decisions**

- No frontend framework or ORM: Shows DOM, SQL and REST fundamentals directly.
- SQLite with versioned migrations: Zero configuration and a single portable file.
- One validation module: Browser and server apply the same rules.
- Controller, Service, Repository: Each layer can be tested on its own.

**Security**

- `scrypt` password hashes and server-side sessions that store only the token hash
- `HttpOnly`, `SameSite=Strict` cookie, CSRF protection and rate limits
- TOTP multi-factor authentication with recovery codes
- A wrong email and an unknown case number look the same on lookup

**Quality.** Node test runner, Playwright browser smoke tests, axe accessibility checks, CI on Node 22 and 24.

**Current limits**

- Both staff roles can see and change every request
- Password recovery needs an administrator with server terminal access

[Full case study](cases/pqrs-flow.md) · [Repository](https://github.com/OAlexProgramerO/pqrs-flow)

</details>

<img src="assets/en/detail/wifi-tunja-smart-predictor.svg" alt="WiFi Tunja Smart Predictor, complete" width="100%">

<details>
<summary><b>Read about WiFi Tunja Smart Predictor</b></summary>

An end-to-end machine learning system for hourly public WiFi demand. It generates and validates synthetic data, trains and compares candidate models on a chronological split, and serves the selected pipeline through FastAPI and a Streamlit dashboard, with a deterministic assistant in English and Spanish. It has grown into experiment orchestration, evaluation gates, reusable policies and an offline-verifiable audit trail. All demand data is synthetic.

**Problem.** Estimate whether demand will be high in the next hour, and how many connections to expect, without using information from the future.

**How it works.** Synthetic data (generator) → Preparation (past-only features) → Training (chronological split) → Selection (validation F1 and MAE) → FastAPI (strict schemas) → Dashboard (Streamlit).

**Technical decisions**

- Chronological split: A random split would leak future behaviour into training.
- Targets never used as inputs: Prevents data leakage.
- Five classifiers and two regressors: The model is chosen by evidence, not by preference.
- Request schemas reject extra fields: Keeps the prediction contract strict.

**Security**

- No personal identifiers or precise user location are requested
- Assistant queries use fixed allowlists and never run arbitrary code or SQL

**Quality.** Automated tests, CI, dependency auditing, diagnostics report and structured logs.

**Current limits**

- Every observation and outcome is synthetic, so metrics say nothing about real networks
- No durable audit retention or centralized log aggregation

[Full case study](cases/wifi-tunja-smart-predictor.md) · [Repository](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

</details>

<img src="assets/en/detail/sentinel-soc.svg" alt="sentinel-soc, in development" width="100%">

<details>
<summary><b>Read about sentinel-soc</b></summary>

An early foundation of a security operations backend: a versioned REST API with an asset registry and its audit trail. Event ingestion, detection rules, alerts and incidents are not implemented yet.

**Problem.** Before a SOC can detect anything, it needs to know which assets exist and who changed them.

**How it works.** API client (HTTP) → Spring Security (deny by default) → Controllers (DTO validation) → Services (one transaction) → Repositories (JDBC) → PostgreSQL (Flyway schema).

**Technical decisions**

- Modular monolith: One process and one database while the domain is small.
- Change and audit row in one transaction: A change cannot be saved without its record.
- Identity provided by an upstream adapter: The core stays independent of any provider.
- RFC 9457 Problem Details: Predictable errors that do not leak internals.

**Security**

- Deny by default, with admin, analyst and auditor roles
- The runtime database role cannot update, delete or truncate audit rows, verified by integration tests

**Quality.** Integration tests against PostgreSQL, request correlation tests and CI workflows.

**Current limits**

- No identity provider or sign-in flow is configured
- Event ingestion, detection rules, alerts and incidents are not implemented

[Full case study](cases/sentinel-soc.md) · [Repository](https://github.com/OAlexProgramerO/sentinel-soc)

</details>

<img src="assets/en/detail/retail-pulse.svg" alt="retail-pulse, in development" width="100%">

<details>
<summary><b>Read about retail-pulse</b></summary>

Retail operations application built with PHP 8 and Laravel.

**Target scope (not all of it is built)**

- Products, inventory and sales modules
- Dashboard with daily and weekly trends
- Roles and permissions
- Relational schema with migrations and seeders
- Automated tests and CI

**Skills it is meant to show:** PHP, Laravel, MySQL.

</details>

<img src="assets/en/detail/sentinel-console.svg" alt="sentinel-console, planned" width="100%">

<details>
<summary><b>Read about sentinel-console</b></summary>

The frontend counterpart of sentinel-soc: designed first in Figma, then built as an Angular application.

**Planned scope (not built yet)**

- Figma design system and screen flows
- Angular application with authenticated routes
- Alert views consuming the sentinel-soc API
- Component tests and accessibility checks

**Skills it is meant to show:** Angular, Figma.

</details>

<img src="assets/en/detail/telemetry-vault.svg" alt="telemetry-vault, planned" width="100%">

<details>
<summary><b>Read about telemetry-vault</b></summary>

A NoSQL project that models event telemetry as documents and answers analytical questions with aggregation pipelines.

**Planned scope (not built yet)**

- Document schema design and validation rules
- Time-series collections and index strategy
- Aggregation pipelines for metrics and rankings
- Python analysis with reproducible notebooks

**Skills it is meant to show:** NoSQL, MongoDB.

</details>

<img src="assets/en/detail/data-warehouse-lab.svg" alt="data-warehouse-lab, planned" width="100%">

<details>
<summary><b>Read about data-warehouse-lab</b></summary>

A data analytics project: a dimensional model, a Python ETL and SQL analytics, ported across three relational engines.

**Planned scope (not built yet)**

- Dimensional model with fact and dimension tables
- Python ETL with data quality checks
- SQL views, window functions and rankings
- The same model ported to SQL Server and MySQL
- Dashboards over the warehouse

**Skills it is meant to show:** PostgreSQL, SQL Server, MySQL, Data analytics.

</details>

<img src="assets/en/detail/offsec-lab.svg" alt="offsec-lab, planned" width="100%">

<details>
<summary><b>Read about offsec-lab</b></summary>

An offensive-security portfolio piece: a private lab and written methodology. Everything runs only on systems that belong to the lab.

**Planned scope (not built yet)**

- Isolated lab network on virtual machines
- Deliberately vulnerable applications hosted in the lab
- Repeatable method: reconnaissance, enumeration, exploitation, reporting
- Remediation guidance for every finding
- Small Python helpers for the lab

**Skills it is meant to show:** Ethical hacking, Linux.

</details>

<img src="assets/en/detail/ipv6-network-lab.svg" alt="ipv6-network-lab, planned" width="100%">

<details>
<summary><b>Read about ipv6-network-lab</b></summary>

A networking project built on IPv6: simulated topologies, an addressing plan and a Python tool that validates subnetting.

**Planned scope (not built yet)**

- Simulated topologies with documented configurations
- Hierarchical addressing plan
- SLAAC, DHCPv6 and access control lists
- Python planner that validates and exports subnets

**Skills it is meant to show:** IPv6, Networking.

</details>

<img src="assets/en/detail/cloud-deploy-kit.svg" alt="cloud-deploy-kit, planned" width="100%">

<details>
<summary><b>Read about cloud-deploy-kit</b></summary>

A cloud project that takes a finished application to AWS with automated pipelines, keeping the single-instance SQLite design in mind.

**Planned scope (not built yet)**

- Container deployment of PQRS Flow on AWS
- Infrastructure described as code
- CI/CD pipeline with build, test and deploy gates
- Backups copied to object storage
- Health checks and basic monitoring

**Skills it is meant to show:** AWS, Linux, Docker, GitHub Actions.

</details>

<img src="assets/en/detail/linux-hardening-kit.svg" alt="linux-hardening-kit, planned" width="100%">

<details>
<summary><b>Read about linux-hardening-kit</b></summary>

A defensive-security tool that audits a Linux host and produces a readable report with remediation steps.

**Planned scope (not built yet)**

- Checks for SSH, users, permissions, services and firewall
- Report generation in Markdown and JSON
- Remediation suggestions for each failed check
- Tests that run inside containers

**Skills it is meant to show:** Linux, Defensive security.

</details>

<img src="assets/en/detail/trace-contracts.svg" alt="trace-contracts, planned" width="100%">

<details>
<summary><b>Read about trace-contracts</b></summary>

A blockchain project: smart contracts that anchor record hashes so changes become detectable.

**Planned scope (not built yet)**

- Solidity contracts that anchor and verify hashes
- Unit tests for the contract behaviour
- Local chain deployment scripts
- Gas and security review notes
- Minimal interface to read anchored records

**Skills it is meant to show:** Smart contracts.

</details>


<a id="featured"></a>

<p align="center"><img src="assets/en/header-featured.svg" alt="Featured projects" width="100%"></p>

<a href="https://github.com/OAlexProgramerO/pqrs-flow">
  <img src="assets/en/cards/pqrs-flow.svg" alt="PQRS Flow - Submit, track and manage citizen requests end to end" width="100%">
</a>

<img src="assets/en/stats/pqrs-flow.svg" alt="PQRS Flow key facts" width="100%">

<p align="center"><img src="https://img.shields.io/github/last-commit/OAlexProgramerO/pqrs-flow?label=last%20commit&amp;labelColor=1c0b3d&amp;style=flat-square&amp;color=22d3ee" alt="last commit"> <img src="https://img.shields.io/github/languages/top/OAlexProgramerO/pqrs-flow?labelColor=1c0b3d&amp;style=flat-square&amp;color=a855f7" alt="top language"> <img src="https://img.shields.io/github/repo-size/OAlexProgramerO/pqrs-flow?labelColor=1c0b3d&amp;style=flat-square&amp;color=e879f9" alt="repo size"> <img src="https://img.shields.io/github/license/OAlexProgramerO/pqrs-flow?labelColor=1c0b3d&amp;style=flat-square&amp;color=fbbf24" alt="license"> <img src="https://img.shields.io/github/stars/OAlexProgramerO/pqrs-flow?labelColor=1c0b3d&amp;style=flat-square&amp;color=22d3ee" alt="stars"></p>

A complete PQRS platform. Citizens file a request, receive a unique case number and follow it with their email. Staff work from a protected panel with roles, TOTP MFA, business-day deadlines, secure attachments, reports and an append-only audit trail. Vanilla JavaScript frontend with no build step, a layered Express API, SQLite with versioned migrations, Docker and CI.

<details>
<summary><b>Inside the system</b> · anatomy, architecture and flows</summary>
<br>

<img src="assets/en/anatomy/pqrs-flow.svg" alt="PQRS Flow anatomy" width="100%">
<br>
<img src="assets/en/diagrams/pqrs-lifecycle.svg" alt="pqrs-lifecycle" width="100%">
<br>
<img src="assets/en/diagrams/pqrs-architecture.svg" alt="pqrs-architecture" width="100%">

</details>

[Case study](projects/pqrs-flow/README.md) · [Repository](https://github.com/OAlexProgramerO/pqrs-flow)

<br>

<a href="https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor">
  <img src="assets/en/cards/wifi-tunja-smart-predictor.svg" alt="WiFi Tunja Smart Predictor - End-to-end machine learning on simulated public WiFi demand" width="100%">
</a>

<img src="assets/en/stats/wifi-tunja-smart-predictor.svg" alt="WiFi Tunja Smart Predictor key facts" width="100%">

<p align="center"><img src="https://img.shields.io/github/last-commit/OAlexProgramerO/wifi-tunja-smart-predictor?label=last%20commit&amp;labelColor=1c0b3d&amp;style=flat-square&amp;color=22d3ee" alt="last commit"> <img src="https://img.shields.io/github/languages/top/OAlexProgramerO/wifi-tunja-smart-predictor?labelColor=1c0b3d&amp;style=flat-square&amp;color=a855f7" alt="top language"> <img src="https://img.shields.io/github/repo-size/OAlexProgramerO/wifi-tunja-smart-predictor?labelColor=1c0b3d&amp;style=flat-square&amp;color=e879f9" alt="repo size"> <img src="https://img.shields.io/github/license/OAlexProgramerO/wifi-tunja-smart-predictor?labelColor=1c0b3d&amp;style=flat-square&amp;color=fbbf24" alt="license"> <img src="https://img.shields.io/github/stars/OAlexProgramerO/wifi-tunja-smart-predictor?labelColor=1c0b3d&amp;style=flat-square&amp;color=22d3ee" alt="stars"></p>

An end-to-end machine learning system for hourly public WiFi demand. It generates and validates synthetic data, trains and compares candidate models on a chronological split, and serves the selected pipeline through FastAPI and a Streamlit dashboard, with a deterministic assistant in English and Spanish. It has grown into experiment orchestration, evaluation gates, reusable policies and an offline-verifiable audit trail. All demand data is synthetic.

<details>
<summary><b>Inside the system</b> · anatomy, architecture and flows</summary>
<br>

<img src="assets/en/anatomy/wifi-tunja-smart-predictor.svg" alt="WiFi Tunja Smart Predictor anatomy" width="100%">
<br>
<img src="assets/en/diagrams/wifi-pipeline.svg" alt="wifi-pipeline" width="100%">
<br>
<img src="assets/en/diagrams/wifi-governance.svg" alt="wifi-governance" width="100%">

</details>

[Case study](projects/wifi-tunja-smart-predictor/README.md) · [Repository](https://github.com/OAlexProgramerO/wifi-tunja-smart-predictor)

<br>

<p align="center"><img src="assets/en/divider.svg" alt="$ git log --graph --oneline" width="100%"></p>

<a id="playbook"></a>

<p align="center"><img src="assets/en/header-playbook.svg" alt="How I build" width="100%"></p>

<table>
  <tr>
    <td width="50%"><img src="assets/en/cards/play-plan.svg" alt="Plan and design" width="100%"></td>
    <td width="50%"><img src="assets/en/cards/play-architecture.svg" alt="Architecture" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/en/cards/play-security.svg" alt="Security by design" width="100%"></td>
    <td width="50%"><img src="assets/en/cards/play-testing.svg" alt="Testing" width="100%"></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/en/cards/play-delivery.svg" alt="Delivery" width="100%"></td>
    <td width="50%"><img src="assets/en/cards/play-data.svg" alt="Data and ML" width="100%"></td>
  </tr>
</table>

<a id="evidence"></a>

<p align="center"><img src="assets/en/header-evidence.svg" alt="Evidence map" width="100%"></p>

<p align="center"><img src="assets/en/evidence.svg" alt="Evidence map" width="100%"></p>

<table>
  <tr>
    <td width="50%"><img src="assets/en/radar.svg" alt="COVERAGE RADAR" width="100%"></td>
    <td width="50%"><img src="assets/en/coverage.svg" alt="COVERAGE" width="100%"></td>
  </tr>
</table>

<a id="live"></a>

<p align="center"><img src="assets/en/header-live.svg" alt="Live stats" width="100%"></p>

<p align="center"><img src="assets/en/../generated/en/stats.svg" alt="Live stats" width="100%"></p>

<p align="center"><img src="assets/en/../generated/contrib-3d.svg" alt="3D contribution calendar" width="100%"></p>

<p align="center"><img src="assets/en/../generated/snake.svg" alt="contribution snake" width="100%"></p>

<details>
<summary><b>Recent public activity</b></summary>
<br>

| Date | Repository | Activity |
| --- | --- | --- |
| 2026-12-30 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | pushed 1 commit(s) |
| 2026-12-29 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | pushed 1 commit(s) |
| 2026-12-28 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | pushed 2 commit(s) |
| 2026-12-25 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | pushed 1 commit(s) |
| 2026-12-24 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | pushed 1 commit(s) |
| 2026-12-24 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | published release V0.5.6 - Audit Database Permission Verification |
| 2026-12-22 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | pushed 2 commit(s) |
| 2026-12-23 | [sentinel-soc](https://github.com/OAlexProgramerO/sentinel-soc) | published release V0.5.5 - Runtime OpenAPI Consistency |

</details>

<p align="center"><img src="assets/en/header-dev.svg" alt="In development" width="100%"></p>

<table>
  <tr>
    <td width="50%">
      <a href="roadmap/sentinel-soc/README.md"><img src="assets/en/cards/sentinel-soc.svg" alt="sentinel-soc - Defensive SOC backend on Java 25 and Spring Boot" width="100%"></a>
    </td>
    <td width="50%">
      <a href="roadmap/retail-pulse/README.md"><img src="assets/en/cards/retail-pulse.svg" alt="retail-pulse - Retail operations and sales insights on PHP 8 and Laravel" width="100%"></a>
    </td>
  </tr>
</table>

<a id="roadmap"></a>

<p align="center"><img src="assets/en/header-roadmap.svg" alt="Roadmap" width="100%"></p>

<p align="center"><img src="assets/en/board.svg" alt="Roadmap" width="100%"></p>

<table>
  <tr>
    <td width="50%">
      <a href="roadmap/sentinel-console/README.md"><img src="assets/en/cards/sentinel-console.svg" alt="sentinel-console - Angular operations console for sentinel-soc, designed in Figma" width="100%"></a>
    </td>
    <td width="50%">
      <a href="roadmap/telemetry-vault/README.md"><img src="assets/en/cards/telemetry-vault.svg" alt="telemetry-vault - Document store for event telemetry with aggregation pipelines" width="100%"></a>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <a href="roadmap/data-warehouse-lab/README.md"><img src="assets/en/cards/data-warehouse-lab.svg" alt="data-warehouse-lab - Star-schema warehouse with ETL and SQL analytics" width="100%"></a>
    </td>
    <td width="50%">
      <a href="roadmap/offsec-lab/README.md"><img src="assets/en/cards/offsec-lab.svg" alt="offsec-lab - Isolated ethical-hacking lab with methodical write-ups" width="100%"></a>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <a href="roadmap/ipv6-network-lab/README.md"><img src="assets/en/cards/ipv6-network-lab.svg" alt="ipv6-network-lab - IPv6 addressing and routing lab with an address planner" width="100%"></a>
    </td>
    <td width="50%">
      <a href="roadmap/cloud-deploy-kit/README.md"><img src="assets/en/cards/cloud-deploy-kit.svg" alt="cloud-deploy-kit - Repeatable AWS deployment pipelines for PQRS Flow" width="100%"></a>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <a href="roadmap/linux-hardening-kit/README.md"><img src="assets/en/cards/linux-hardening-kit.svg" alt="linux-hardening-kit - Hardening checks and reports for Linux servers" width="100%"></a>
    </td>
    <td width="50%">
      <a href="roadmap/trace-contracts/README.md"><img src="assets/en/cards/trace-contracts.svg" alt="trace-contracts - Smart contracts for tamper-evident record traceability" width="100%"></a>
    </td>
  </tr>
</table>

<details>
<summary><b>Roadmap analytics</b> · native Mermaid charts that follow your GitHub theme</summary>
<br>

```mermaid
pie showData title Stack coverage
    "Proven" : 13
    "In development" : 6
    "Planned" : 13
```

```mermaid
xychart-beta
    title "Proven technologies against the category total"
    x-axis [Languages, Frameworks, Data, Security, Tooling]
    y-axis "Technologies" 0 --> 8
    bar [3, 4, 2, 1, 3]
    line [6, 7, 7, 5, 7]
```

```mermaid
quadrantChart
    title Effort against new stack evidence
    x-axis Less effort --> More effort
    y-axis Less new evidence --> More new evidence
    quadrant-1 Big bets
    quadrant-2 Quick wins
    quadrant-3 Nice to have
    quadrant-4 Heavy lifts
    sentinel-soc: [0.77, 0.69]
    retail-pulse: [0.50, 0.69]
    sentinel-console: [0.55, 0.48]
    telemetry-vault: [0.46, 0.52]
    data-warehouse-lab: [0.82, 0.90]
    offsec-lab: [0.86, 0.52]
    ipv6-network-lab: [0.46, 0.56]
    cloud-deploy-kit: [0.82, 0.56]
    linux-hardening-kit: [0.55, 0.56]
    trace-contracts: [0.46, 0.29]
```

```mermaid
mindmap
  root((Stack))
    Languages
      Python
      JavaScript
      SQL
      Java
      PHP
      NoSQL
    Frameworks
      Node.js
      Express
      FastAPI
      Streamlit
      Spring Boot
      Laravel
      Angular
    Data
      SQLite
      scikit-learn
      Data analytics
      PostgreSQL
      MySQL
      SQL Server
      MongoDB
    Security and networks
      Application security
      Defensive security
      Ethical hacking
      IPv6
      Networking
    Tooling
      Git
      GitHub Actions
      Docker
      Linux
      AWS
      Figma
      Smart contracts
```

```mermaid
timeline
    title Roadmap by phase
    Now : pqrs-flow : wifi-tunja-smart-predictor : sentinel-soc : retail-pulse
    Next : sentinel-console : data-warehouse-lab : cloud-deploy-kit
    Later : telemetry-vault : offsec-lab : ipv6-network-lab : linux-hardening-kit : trace-contracts
```

</details>

[Roadmap](roadmap/README.md)

<a id="universe"></a>

<p align="center"><img src="assets/en/header-universe.svg" alt="Tech universe" width="100%"></p>

<p align="center"><img src="assets/en/orbit.svg" alt="Tech universe" width="100%"></p>

<p align="center"><img src="assets/en/header-stack.svg" alt="Stack map" width="100%"></p>

<p align="center"><img src="assets/en/stack-map.svg" alt="Stack map" width="100%"></p>

<a id="tools"></a>

<p align="center"><img src="assets/en/header-tools.svg" alt="Under the hood" width="100%"></p>

<p align="center"><img src="assets/en/toolwall.svg" alt="BUILT WITH" width="100%"></p>

<p align="center"><img src="assets/en/footer.svg" alt="Built end to end  ·  one macro project per technology" width="100%"></p>

<sub>Under the hood: [ARCHITECTURE](docs/ARCHITECTURE.md) · [WORKFLOW](docs/WORKFLOW.md) · [PUBLISH](docs/PUBLISH.md) · [TOOLS](docs/TOOLS.md) · [CREDITS](docs/CREDITS.md)</sub>
