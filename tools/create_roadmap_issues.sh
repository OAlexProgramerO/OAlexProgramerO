#!/usr/bin/env bash
set -euo pipefail
REPO="${1:-OAlexProgramerO/OAlexProgramerO}"

gh label create "roadmap" --color a855f7 --description "Roadmap project" --force -R "$REPO"
gh label create "status:building" --color fbbf24 --description "In development" --force -R "$REPO"
gh label create "status:planned" --color e879f9 --description "Planned" --force -R "$REPO"
gh label create "phase:now" --color 22d3ee --description "Now" --force -R "$REPO"
gh label create "phase:next" --color fbbf24 --description "Next" --force -R "$REPO"
gh label create "phase:later" --color e879f9 --description "Later" --force -R "$REPO"
gh label create "effort:S" --color 34d399 --description "Small effort" --force -R "$REPO"
gh label create "effort:M" --color fbbf24 --description "Medium effort" --force -R "$REPO"
gh label create "effort:L" --color fb7185 --description "Large effort" --force -R "$REPO"

create_issue() {
  local id="$1" labels="$2" body="$3" found
  found=$(gh issue list -R "$REPO" --state all --search "$id in:title" --json number --jq length)
  if [ "${found:-0}" != "0" ]; then
    echo "skip $id: an issue already exists"
    return
  fi
  gh issue create -R "$REPO" --title "$id" --label "$labels" --body "$body"
}

BODY=$(cat <<'BODY_EOF'
CURRENT ACTIVE PROJECT - Sentinel SOC V0.0.1 is a defensive Security Operations Center backend currently in Phase 0 planning and architecture. Its objective is to implement authorized event ingestion, normalization, explainable rule-based detection, alert triage, incident investigation and auditable evidence in Java 21 and Spring Boot. No application feature is implemented yet; the repository currently contains the charter, requirements, proposed architecture, ADRs, threat model and verification baseline.

Stack: Java 21, Spring Boot
Depends on: none

**Milestones**

- [ ] Ingestion API with validation and tests
- [ ] Rule engine that raises alerts with severity
- [ ] Triage workflow with an audit trail
- [ ] Docker Compose and CI
- [ ] Bilingual README and case study

**Risks**

- Scope creep: keep the first release to one event type
- Alert noise: tune rules with realistic sample data

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/sentinel-soc/README.md
BODY_EOF
)
create_issue "sentinel-soc" "roadmap,status:building,phase:now,effort:L" "$BODY"

BODY=$(cat <<'BODY_EOF'
Retail operations application built with PHP 8 and Laravel.

Stack: PHP 8, Laravel
Depends on: none

**Milestones**

- [ ] Schema, migrations and seeders
- [ ] Products, inventory and sales modules
- [ ] Dashboard with daily and weekly trends
- [ ] Roles and permissions
- [ ] Feature tests and CI

**Risks**

- Data realism: generate believable seed data
- Over-building: ship the sales flow before reports

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/retail-pulse/README.md
BODY_EOF
)
create_issue "retail-pulse" "roadmap,status:building,phase:now,effort:M" "$BODY"

BODY=$(cat <<'BODY_EOF'
The frontend counterpart of sentinel-soc: designed first in Figma, then built as an Angular application.

Stack: Angular, TypeScript, Figma
Depends on: sentinel-soc

**Milestones**

- [ ] Figma flows and component library
- [ ] Angular shell, routing and auth guard
- [ ] Alert list and detail views
- [ ] Component tests and accessibility checks
- [ ] CI with lint, tests and build

**Risks**

- Waiting on the API: mock it from an OpenAPI contract
- Design drift: keep design tokens in code

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/sentinel-console/README.md
BODY_EOF
)
create_issue "sentinel-console" "roadmap,status:planned,phase:next,effort:M" "$BODY"

BODY=$(cat <<'BODY_EOF'
A NoSQL project that models event telemetry as documents and answers analytical questions with aggregation pipelines.

Stack: MongoDB, Python, Docker
Depends on: sentinel-soc

**Milestones**

- [ ] Document schema and validation rules
- [ ] Loader with realistic synthetic events
- [ ] Aggregation pipelines for metrics and rankings
- [ ] Index strategy backed by explain plans
- [ ] Write-up comparing it with a relational design

**Risks**

- Unbounded documents: model growth up front
- Cargo-cult NoSQL: justify each choice against SQL

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/telemetry-vault/README.md
BODY_EOF
)
create_issue "telemetry-vault" "roadmap,status:planned,phase:later,effort:M" "$BODY"

BODY=$(cat <<'BODY_EOF'
A data analytics project: a dimensional model, a Python ETL and SQL analytics, ported across three relational engines.

Stack: PostgreSQL, SQL Server, MySQL, Python
Depends on: wifi-tunja-smart-predictor

**Milestones**

- [ ] Dimensional model and data dictionary
- [ ] Python ETL with data quality checks
- [ ] Analytical SQL with window functions
- [ ] Ports to SQL Server and MySQL
- [ ] Dashboards and write-up

**Risks**

- Engine differences: keep a compatibility table
- Data volume: document dataset size and limits

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/data-warehouse-lab/README.md
BODY_EOF
)
create_issue "data-warehouse-lab" "roadmap,status:planned,phase:next,effort:L" "$BODY"

BODY=$(cat <<'BODY_EOF'
An offensive-security portfolio piece: a private lab and written methodology. Everything runs only on systems that belong to the lab.

Stack: Linux, Python, Ethical hacking
Depends on: none

**Milestones**

- [ ] Isolated lab network documented
- [ ] Five vulnerable targets deployed in the lab
- [ ] Repeatable methodology template
- [ ] Five complete write-ups with remediation
- [ ] Scope and authorization statement

**Risks**

- Scope: only systems that belong to the lab
- Publishing: never include live credentials or third-party data

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/offsec-lab/README.md
BODY_EOF
)
create_issue "offsec-lab" "roadmap,status:planned,phase:later,effort:L" "$BODY"

BODY=$(cat <<'BODY_EOF'
A networking project built on IPv6: simulated topologies, an addressing plan and a Python tool that validates subnetting.

Stack: IPv6, Networking, Python
Depends on: none

**Milestones**

- [ ] Hierarchical addressing plan
- [ ] Topology with documented configurations
- [ ] SLAAC, DHCPv6 and ACL scenarios
- [ ] Python subnet planner with tests
- [ ] Troubleshooting notes

**Risks**

- Simulator limits: note where behavior differs from real devices
- Over-documenting: keep configurations copy-pasteable

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/ipv6-network-lab/README.md
BODY_EOF
)
create_issue "ipv6-network-lab" "roadmap,status:planned,phase:later,effort:M" "$BODY"

BODY=$(cat <<'BODY_EOF'
A cloud project that takes a finished application to AWS with automated pipelines, keeping the single-instance SQLite design in mind.

Stack: AWS, Docker, GitHub Actions, Linux
Depends on: pqrs-flow

**Milestones**

- [ ] Containerized PQRS Flow reachable on AWS
- [ ] Infrastructure described as code
- [ ] Pipeline with build, test and deploy gates
- [ ] Backups copied to object storage
- [ ] Rollback tested and costs documented

**Risks**

- SQLite means a single instance: no horizontal scaling
- Cost surprises: set budgets and alarms first

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/cloud-deploy-kit/README.md
BODY_EOF
)
create_issue "cloud-deploy-kit" "roadmap,status:planned,phase:next,effort:L" "$BODY"

BODY=$(cat <<'BODY_EOF'
A defensive-security tool that audits a Linux host and produces a readable report with remediation steps.

Stack: Linux, Bash, Python
Depends on: none

**Milestones**

- [ ] Check framework that is read-only by default
- [ ] Checks for SSH, users, permissions, services and firewall
- [ ] Markdown and JSON reports
- [ ] Tests that run in containers
- [ ] Sample report and rationale docs

**Risks**

- Breaking hosts: change nothing without an explicit flag
- Distribution differences: test on two distributions

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/linux-hardening-kit/README.md
BODY_EOF
)
create_issue "linux-hardening-kit" "roadmap,status:planned,phase:later,effort:M" "$BODY"

BODY=$(cat <<'BODY_EOF'
A blockchain project: smart contracts that anchor record hashes so changes become detectable.

Stack: Solidity, Hardhat, Smart contracts
Depends on: none

**Milestones**

- [ ] Contract design and threat model
- [ ] Solidity contracts with unit tests
- [ ] Local chain deployment scripts
- [ ] Gas and security review notes
- [ ] Minimal reader interface

**Risks**

- Immutability: design for mistakes before deploying
- Security: use an independent review checklist

Brief: https://github.com/OAlexProgramerO/OAlexProgramerO/blob/main/roadmap/trace-contracts/README.md
BODY_EOF
)
create_issue "trace-contracts" "roadmap,status:planned,phase:later,effort:M" "$BODY"
