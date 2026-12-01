# sentinel-console

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Phase | Next |
| Effort | M |
| Stack | Angular · TypeScript · Figma |
| What it proves | Angular · Figma |
| Depends on | sentinel-soc |

The frontend counterpart of sentinel-soc: designed first in Figma, then built as an Angular application.

<img src="../../assets/en/arch/sentinel-console.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Figma design system and screen flows
- Angular application with authenticated routes
- Alert views consuming the sentinel-soc API
- Component tests and accessibility checks

## Milestones

- [ ] Figma flows and component library
- [ ] Angular shell, routing and auth guard
- [ ] Alert list and detail views
- [ ] Component tests and accessibility checks
- [ ] CI with lint, tests and build

## Risks

- Waiting on the API: mock it from an OpenAPI contract
- Design drift: keep design tokens in code

## Open decisions

- State management approach
- Charting library

## Definition of done

- Design file linked from the case study
- End-to-end flow working against a real API
- CI running lint, tests and build

[Back to the portfolio](../../README.md)
