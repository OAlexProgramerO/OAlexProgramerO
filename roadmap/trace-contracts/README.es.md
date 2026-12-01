# trace-contracts

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | Planeado |
| Fase | Después |
| Esfuerzo | M |
| Stack | Solidity · Hardhat · Contratos inteligentes |
| Qué demuestra | Contratos inteligentes |
| Depende de | ninguno |

Un proyecto de blockchain: contratos inteligentes que anclan hashes de registros para que los cambios sean detectables.

<img src="../../assets/es/arch/trace-contracts.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Contratos en Solidity que anclan y verifican hashes
- Pruebas unitarias del comportamiento del contrato
- Scripts de despliegue en cadena local
- Notas de revisión de gas y seguridad
- Interfaz mínima para leer registros anclados

## Hitos

- [ ] Diseño del contrato y modelo de amenazas
- [ ] Contratos en Solidity con pruebas unitarias
- [ ] Scripts de despliegue en cadena local
- [ ] Notas de revisión de gas y seguridad
- [ ] Interfaz mínima de lectura

## Riesgos

- Inmutabilidad: diseñar para los errores antes de desplegar
- Seguridad: usar una lista de revisión independiente

## Decisiones abiertas

- Anclar un hash o lotes
- Detalles del framework de pruebas

## Criterios de terminado

- Todas las rutas del contrato cubiertas por pruebas
- Despliegue reproducible en una cadena local
- Modelo de amenazas documentado

[Volver al portafolio](../../README.es.md)
