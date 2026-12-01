# ipv6-network-lab

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | Planeado |
| Fase | Después |
| Esfuerzo | M |
| Stack | IPv6 · Redes · Python |
| Qué demuestra | IPv6 · Redes |
| Depende de | ninguno |

Un proyecto de redes sobre IPv6: topologías simuladas, plan de direccionamiento y una herramienta en Python que valida la segmentación.

<img src="../../assets/es/arch/ipv6-network-lab.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Topologías simuladas con configuraciones documentadas
- Plan de direccionamiento jerárquico
- SLAAC, DHCPv6 y listas de control de acceso
- Planificador en Python que valida y exporta subredes

## Hitos

- [ ] Plan de direccionamiento jerárquico
- [ ] Topología con configuraciones documentadas
- [ ] Escenarios de SLAAC, DHCPv6 y ACL
- [ ] Planificador de subredes en Python con pruebas
- [ ] Notas de diagnóstico

## Riesgos

- Límites del simulador: anotar dónde difiere de equipos reales
- Exceso de documentación: mantener las configuraciones copiables

## Decisiones abiertas

- Plataforma de simulación
- Formatos de salida del planificador

## Criterios de terminado

- Diagramas de topología y configuraciones completas en el repositorio
- Planificador cubierto por pruebas unitarias
- Notas de diagnóstico para fallas comunes

[Volver al portafolio](../../README.es.md)
