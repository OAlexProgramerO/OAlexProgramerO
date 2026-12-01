# trace-contracts

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Phase | Later |
| Effort | M |
| Stack | Solidity · Hardhat · Smart contracts |
| What it proves | Smart contracts |
| Depends on | none |

A blockchain project: smart contracts that anchor record hashes so changes become detectable.

<img src="../../assets/en/arch/trace-contracts.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Solidity contracts that anchor and verify hashes
- Unit tests for the contract behaviour
- Local chain deployment scripts
- Gas and security review notes
- Minimal interface to read anchored records

## Milestones

- [ ] Contract design and threat model
- [ ] Solidity contracts with unit tests
- [ ] Local chain deployment scripts
- [ ] Gas and security review notes
- [ ] Minimal reader interface

## Risks

- Immutability: design for mistakes before deploying
- Security: use an independent review checklist

## Open decisions

- Anchor one hash or batches
- Test framework details

## Definition of done

- All contract paths covered by tests
- Deployment reproducible on a local chain
- Threat model documented

[Back to the portfolio](../../README.md)
