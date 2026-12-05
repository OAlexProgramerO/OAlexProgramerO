# Arquitectura de este repositorio

[English](ARCHITECTURE.md) · Español

<img src="../assets/es/diagrams/portfolio-system.svg" alt="Cómo funciona este repositorio" width="100%">

## Una sola fuente de verdad

Todo lo que muestra el perfil sale de `portfolio.json`. `tools/build.py` lo lee y escribe los dos README, cada gráfico y las fichas del roadmap. Nada de lo generado se edita a mano.

| Clave | Qué controla |
| --- | --- |
| `projects` | tarjetas, datos clave, anatomía, fichas, tablero del roadmap, bocetos de arquitectura |
| `stack` | el mapa del stack, el ticker, el tablero de cobertura y los colores de la órbita |
| `evidence` | la matriz de habilidad por proyecto |
| `radar` | los ejes del radar de cobertura |
| `orbit` | qué tecnologías van en cada anillo |
| `playbook` | las seis tarjetas de Cómo construyo |
| `dependencies` | las flechas del tablero del roadmap |
| `terms` | nombres en español de las tecnologías |
| `rotating`, `focus`, `footer`, `pitch` | textos del banner, la terminal y el pie |

Una entrada de proyecto lleva `section`, `status`, `phase`, `effort`, `scene`, `chips`, `tagline`, `summary`, `proves`, `scope`, `milestones`, `risks`, `decisions`, `done`, `arch` y, en los destacados, `stats`, `anatomy` y `readme_diagrams`.

## Generado y escrito a mano

| Ruta | Origen |
| --- | --- |
| `README.md`, `README.es.md` | generados |
| `assets/en/`, `assets/es/`, `assets/ticker.svg` | generados |
| `roadmap/` | generado |
| `assets/generated/` | lo crea el workflow `profile-data`; el build solo escribe marcadores cuando falta un archivo |
| `projects/` | casos de estudio escritos a mano; el build nunca los toca |
| `docs/` | escritos a mano |

## Dónde se dibuja cada gráfico

| Archivo | Dibuja |
| --- | --- |
| `tools/hud.py` | banner, terminal, encabezados, divisor de git, tarjetas de playbook, órbita, estadísticas, pie |
| `tools/graphics.py` | tarjetas de proyecto, datos clave, mapa del stack |
| `tools/scenes.py` | las pequeñas ilustraciones animadas de las tarjetas |
| `tools/overview.py` | matriz de evidencia, cobertura, radar, anatomía, tablero del roadmap, ticker, bocetos, este diagrama |
| `tools/deep_pqrs.py`, `tools/deep_wifi.py` | los diagramas a fondo de los dos proyectos destacados |
| `tools/flowkit.py` | el kit de diagramas: nodos ajustados a su texto y flechas ruteadas |
| `tools/diagrams.py` | diagramas de arquitectura, pipeline y líneas de tiempo |

## Cómo se comportan los gráficos

- Cada gráfico es un SVG autocontenido con su propio panel oscuro, así que se lee igual en modo claro y oscuro.
- El movimiento es solo CSS. El estado estático está completo, así que un visor que bloquee la animación sigue mostrando la imagen entera, y `prefers-reduced-motion` apaga el movimiento.
- Nada se carga desde otro sitio: ni fuentes, ni imágenes, ni scripts remotos.

## Estructura

```text
portfolio.json        los datos
tools/                el generador y el script de estadísticas
assets/               gráficos generados y tus capturas
projects/             casos de estudio
roadmap/              fichas generadas
docs/                 guías
.github/workflows/    quality.yml, codeql.yml y profile-data.yml
```

## Lenguajes y herramientas

| Capa | Lenguaje | Archivos |
| --- | --- | --- |
| Generador | Python | `tools/*.py` |
| Obtención de datos y verificaciones | Node.js | `tools/icons.mjs`, `tools/fonts.mjs`, `tools/activity.mjs`, `tools/check.mjs`, `tools/mermaid-check.mjs` |
| Automatización | Bash, PowerShell | `.githooks/pre-push`, `tools/publish.sh`, `tools/publish.ps1`, `tools/create_roadmap_issues.sh` |
| Pipelines | YAML | `.github/workflows/`, `.github/dependabot.yml`, `.github/ISSUE_TEMPLATE/` |
| Contenido | JSON, Markdown, Mermaid, LaTeX | `portfolio.json`, READMEs, casos de estudio |

Node obtiene los iconos, la fuente y la actividad reciente y escribe JSON que Python lee, así que construir el perfil solo necesita Python.
