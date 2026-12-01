# ipv6-network-lab

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Phase | Later |
| Effort | M |
| Stack | IPv6 · Networking · Python |
| What it proves | IPv6 · Networking |
| Depends on | none |

A networking project built on IPv6: simulated topologies, an addressing plan and a Python tool that validates subnetting.

<img src="../../assets/en/arch/ipv6-network-lab.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Simulated topologies with documented configurations
- Hierarchical addressing plan
- SLAAC, DHCPv6 and access control lists
- Python planner that validates and exports subnets

## Milestones

- [ ] Hierarchical addressing plan
- [ ] Topology with documented configurations
- [ ] SLAAC, DHCPv6 and ACL scenarios
- [ ] Python subnet planner with tests
- [ ] Troubleshooting notes

## Risks

- Simulator limits: note where behavior differs from real devices
- Over-documenting: keep configurations copy-pasteable

## Open decisions

- Simulation platform
- Planner output formats

## Definition of done

- Topology diagrams and full configurations in the repository
- Planner covered by unit tests
- Troubleshooting notes for common failures

[Back to the portfolio](../../README.md)
