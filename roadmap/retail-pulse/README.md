# retail-pulse

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | In development - active project |
| Phase | Now |
| Effort | M |
| Stack | PHP 8 · Laravel |
| What it proves | PHP · Laravel · MySQL |
| Depends on | none |

Retail operations application built with PHP 8 and Laravel.

<img src="../../assets/en/arch/retail-pulse.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Products, inventory and sales modules
- Dashboard with daily and weekly trends
- Roles and permissions
- Relational schema with migrations and seeders
- Automated tests and CI

## Milestones

- [ ] Schema, migrations and seeders
- [ ] Products, inventory and sales modules
- [ ] Dashboard with daily and weekly trends
- [ ] Roles and permissions
- [ ] Feature tests and CI

## Risks

- Data realism: generate believable seed data
- Over-building: ship the sales flow before reports

## Open decisions

- Frontend: Blade views or an API with a separate client
- Reporting: SQL views or application queries

## Definition of done

- Public repository with a bilingual README
- Feature tests covering the sales flow
- Seed data to explore the dashboard immediately

[Back to the portfolio](../../README.md)
