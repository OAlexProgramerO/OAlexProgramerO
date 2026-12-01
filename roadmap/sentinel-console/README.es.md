# sentinel-console

[English](README.md) · Español

> Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.

| | |
| --- | --- |
| Estado | Planeado |
| Fase | Siguiente |
| Esfuerzo | M |
| Stack | Angular · TypeScript · Figma |
| Qué demuestra | Angular · Figma |
| Depende de | sentinel-soc |

La contraparte de frontend de sentinel-soc: se diseña primero en Figma y luego se construye como aplicación Angular.

<img src="../../assets/es/arch/sentinel-console.svg" alt="BOCETO DE ARQUITECTURA PLANEADA" width="100%">

## Alcance planeado

- Sistema de diseño y flujos de pantallas en Figma
- Aplicación Angular con rutas autenticadas
- Vistas de alertas que consumen la API de sentinel-soc
- Pruebas de componentes y revisión de accesibilidad

## Hitos

- [ ] Flujos en Figma y librería de componentes
- [ ] Shell de Angular, rutas y guard de autenticación
- [ ] Vistas de lista y detalle de alertas
- [ ] Pruebas de componentes y revisión de accesibilidad
- [ ] CI con lint, pruebas y compilación

## Riesgos

- Esperar a la API: simularla desde un contrato OpenAPI
- Desvío del diseño: mantener los tokens de diseño en el código

## Decisiones abiertas

- Enfoque de manejo de estado
- Librería de gráficos

## Criterios de terminado

- Archivo de diseño enlazado en el caso de estudio
- Flujo de punta a punta contra una API real
- CI ejecutando lint, pruebas y compilación

[Volver al portafolio](../../README.es.md)
