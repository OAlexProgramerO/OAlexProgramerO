# linux-hardening-kit

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | Planeado |
| Fase | Después |
| Esfuerzo | M |
| Stack | Linux · Bash · Python |
| Qué demuestra | Linux · Seguridad defensiva |
| Depende de | ninguno |

Una herramienta de seguridad defensiva que audita un servidor Linux y produce un informe legible con pasos de remediación.

<img src="../../assets/es/arch/linux-hardening-kit.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Chequeos de SSH, usuarios, permisos, servicios y firewall
- Generación de informes en Markdown y JSON
- Sugerencias de remediación por cada chequeo fallido
- Pruebas que corren dentro de contenedores

## Hitos

- [ ] Framework de chequeos de solo lectura por defecto
- [ ] Chequeos de SSH, usuarios, permisos, servicios y firewall
- [ ] Informes en Markdown y JSON
- [ ] Pruebas que corren en contenedores
- [ ] Informe de ejemplo y documentación de justificaciones

## Riesgos

- Romper servidores: no cambiar nada sin una bandera explícita
- Diferencias entre distribuciones: probar en dos

## Decisiones abiertas

- Lenguaje de implementación
- Línea base a seguir

## Criterios de terminado

- Solo lectura por defecto, cambios solo con una bandera explícita
- Chequeos documentados con su justificación
- Informe de ejemplo incluido

[Volver al portafolio](../../README.es.md)
