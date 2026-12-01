# linux-hardening-kit

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Phase | Later |
| Effort | M |
| Stack | Linux · Bash · Python |
| What it proves | Linux · Defensive security |
| Depends on | none |

A defensive-security tool that audits a Linux host and produces a readable report with remediation steps.

<img src="../../assets/en/arch/linux-hardening-kit.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Checks for SSH, users, permissions, services and firewall
- Report generation in Markdown and JSON
- Remediation suggestions for each failed check
- Tests that run inside containers

## Milestones

- [ ] Check framework that is read-only by default
- [ ] Checks for SSH, users, permissions, services and firewall
- [ ] Markdown and JSON reports
- [ ] Tests that run in containers
- [ ] Sample report and rationale docs

## Risks

- Breaking hosts: change nothing without an explicit flag
- Distribution differences: test on two distributions

## Open decisions

- Implementation language
- Baseline to follow

## Definition of done

- Read-only by default, changes only with an explicit flag
- Checks documented with their rationale
- Sample report included

[Back to the portfolio](../../README.md)
