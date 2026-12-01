# data-warehouse-lab

English · [Español](README.es.md)

> This brief describes planned work. Scope can change as the project is built.

| | |
| --- | --- |
| Status | Planned |
| Phase | Next |
| Effort | L |
| Stack | PostgreSQL · SQL Server · MySQL · Python |
| What it proves | PostgreSQL · SQL Server · MySQL · Data analytics |
| Depends on | wifi-tunja-smart-predictor |

A data analytics project: a dimensional model, a Python ETL and SQL analytics, ported across three relational engines.

<img src="../../assets/en/arch/data-warehouse-lab.svg" alt="PLANNED ARCHITECTURE SKETCH" width="100%">

## Planned scope

- Dimensional model with fact and dimension tables
- Python ETL with data quality checks
- SQL views, window functions and rankings
- The same model ported to SQL Server and MySQL
- Dashboards over the warehouse

## Milestones

- [ ] Dimensional model and data dictionary
- [ ] Python ETL with data quality checks
- [ ] Analytical SQL with window functions
- [ ] Ports to SQL Server and MySQL
- [ ] Dashboards and write-up

## Risks

- Engine differences: keep a compatibility table
- Data volume: document dataset size and limits

## Open decisions

- Slowly changing dimension strategy
- Tool for the dashboards

## Definition of done

- Model diagram and data dictionary
- Reproducible load from raw files
- Differences between engines documented

[Back to the portfolio](../../README.md)
