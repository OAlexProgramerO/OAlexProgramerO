# cloud-deploy-kit

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | Planeado |
| Fase | Siguiente |
| Esfuerzo | L |
| Stack | AWS · Docker · GitHub Actions · Linux |
| Qué demuestra | AWS · Linux · Docker · GitHub Actions |
| Depende de | pqrs-flow |

Un proyecto de nube que lleva una aplicación terminada a AWS con pipelines automatizados, respetando el diseño de una sola instancia con SQLite.

<img src="../../assets/es/arch/cloud-deploy-kit.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Despliegue en contenedor de PQRS Flow en AWS
- Infraestructura descrita como código
- Pipeline de CI/CD con compuertas de compilación, pruebas y despliegue
- Respaldos copiados a almacenamiento de objetos
- Chequeos de salud y monitoreo básico

## Hitos

- [ ] PQRS Flow en contenedor accesible en AWS
- [ ] Infraestructura descrita como código
- [ ] Pipeline con compuertas de compilación, pruebas y despliegue
- [ ] Respaldos copiados a almacenamiento de objetos
- [ ] Reversión probada y costos documentados

## Riesgos

- SQLite implica una sola instancia: sin escalado horizontal
- Sorpresas de costo: definir presupuestos y alarmas primero

## Decisiones abiertas

- Servicio de cómputo
- Manejo de secretos

## Criterios de terminado

- Un comando o un merge despliega todo el stack
- Procedimiento de reversión probado y documentado
- Estimación de costos documentada

[Volver al portafolio](../../README.es.md)
