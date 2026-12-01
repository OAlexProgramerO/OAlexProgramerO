# data-warehouse-lab

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | Planeado |
| Fase | Siguiente |
| Esfuerzo | L |
| Stack | PostgreSQL · SQL Server · MySQL · Python |
| Qué demuestra | PostgreSQL · SQL Server · MySQL · Analítica de datos |
| Depende de | wifi-tunja-smart-predictor |

Un proyecto de analítica de datos: modelo dimensional, ETL en Python y analítica SQL, portado a tres motores relacionales.

<img src="../../assets/es/arch/data-warehouse-lab.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Modelo dimensional con tablas de hechos y dimensiones
- ETL en Python con controles de calidad de datos
- Vistas SQL, funciones de ventana y rankings
- El mismo modelo portado a SQL Server y MySQL
- Dashboards sobre la bodega

## Hitos

- [ ] Modelo dimensional y diccionario de datos
- [ ] ETL en Python con controles de calidad
- [ ] SQL analítico con funciones de ventana
- [ ] Portes a SQL Server y MySQL
- [ ] Dashboards e informe

## Riesgos

- Diferencias entre motores: mantener una tabla de compatibilidad
- Volumen de datos: documentar tamaño y límites del dataset

## Decisiones abiertas

- Estrategia para dimensiones de cambio lento
- Herramienta para los dashboards

## Criterios de terminado

- Diagrama del modelo y diccionario de datos
- Carga reproducible desde archivos crudos
- Diferencias entre motores documentadas

[Volver al portafolio](../../README.es.md)
