# Herramientas

[English](TOOLS.md) · Español

Todo lo encontrado para perfiles de GitHub, con la decisión tomada en cada caso. La regla: lo que la página necesita para verse se genera y se guarda en este repositorio, así que la caída de un tercero no puede romperla. Lo único externo y en vivo son las insignias.

## Integradas

| Herramienta | Runtime | Qué hace aquí |
| --- | --- | --- |
| Generador de SVG animado (`tools/*.py`) | Python | banner, tarjetas, diagramas, terminal, órbita, ticker, mapa del stack, vistas sociales |
| [Simple Icons](https://simpleicons.org) (`tools/icons.mjs`) | Node, npm | iconos reales de marcas dentro de chips, ticker, órbita y muro de herramientas |
| [Orbitron](https://fontsource.org/fonts/orbitron) (`tools/fonts.mjs`, `tools/measure_font.py`) | Node, Python | fuente de títulos incrustada en cada gráfico como data URI, con anchos medidos para el diseño |
| [Platane/snk](https://github.com/Platane/snk) | GitHub Action | serpiente de contribuciones con la paleta del tema |
| [github-profile-3d-contrib](https://github.com/yoshi389111/github-profile-3d-contrib) | GitHub Action | calendario 3D de contribuciones |
| `tools/github_stats.py` | Python | repositorios, estrellas, commits y lenguajes desde la API |
| `tools/activity.mjs` | Node | actividad pública reciente como JSON, dibujada en el README |
| Mermaid | Markdown de GitHub | bloques de pie, xychart, quadrant, mindmap, timeline, secuencia, estados, ER y flujo |
| Markdown de GitHub | GitHub | alertas, matemáticas LaTeX, bloques desplegables, anclas, listas de tareas, tablas |
| [shields.io](https://shields.io) | servicio externo | estado de workflows, último commit, lenguaje principal, tamaño, licencia y estrellas en vivo |
| `tools/check.mjs` | Node | reglas del repositorio: enlaces relativos, sanidad de SVG, sin comentarios, sin patrones de datos personales, integridad de datos |
| markdownlint-cli2 | npm | lint de Markdown |
| `tools/mermaid-check.mjs` | Node | valida cada bloque Mermaid con el parser de Mermaid |
| lychee | GitHub Action | revisión de enlaces, informativa |
| CodeQL | GitHub Action | escanea Python, JavaScript y workflows |
| Dependabot | GitHub | mantiene actions y paquetes actualizados |
| `.githooks/pre-push` | Bash | reconstruye y revisa antes de cada push |
| `tools/publish.sh`, `tools/publish.ps1` | Bash, PowerShell | un comando de la carpeta al perfil publicado |
| `tools/create_roadmap_issues.sh` | Bash, gh CLI | convierte el roadmap en issues de GitHub con etiquetas |
| Formulario de issue | YAML | propone un nuevo elemento del roadmap |

## Opcionales

| Herramienta | Por qué no está activada |
| --- | --- |
| [lowlighter/metrics](https://github.com/lowlighter/metrics) | requiere un token de acceso personal guardado como secreto; más de 30 plugins como el calendario isométrico y lenguajes |
| [github-profile-summary-cards](https://github.com/vn7n24fzkq/github-profile-summary-cards) | una Action que escribe tarjetas SVG; algunas tarjetas pueden requerir un token de acceso personal |
| [Commit Invaders](https://github.com/marketplace/actions/commit-invaders) | animación de Space Invaders desde el gráfico de contribuciones, mismo patrón que la serpiente |
| Tablero de GitHub Projects | un tablero web para los issues del roadmap; los comandos están en [PUBLISH.es.md](PUBLISH.es.md) |
| HyperWeave | un generador nuevo de insignias y tarjetas SVG; revísalo antes de depender de él |
| Sitio en GitHub Pages | un sitio en vivo es un proyecto aparte; los datos de `portfolio.json` ya están listos para él |

## No usadas

| Herramienta | Razón |
| --- | --- |
| Instancia pública de github-readme-stats | su propia documentación dice que la instancia pública es de mejor esfuerzo y puede alcanzar límites de uso; se reemplazó por `tools/github_stats.py` |
| Contadores de visitas | un píxel de rastreo de terceros en cada vista |
| Widgets de Spotify, clima, ubicación y wearables | datos personales |
| Servicios de imágenes de escritura y banners | dependencias externas; los mismos efectos se dibujan en local |
| Tarjetas de WakaTime | requieren una cuenta y publican datos de tiempo de programación |

## Hallazgos que moldearon el diseño

- **Animación.** GitHub sirve las imágenes del README mediante un proxy dentro de una etiqueta `<img>`. Varias fuentes indican que la animación CSS y SMIL funcionan ahí y JavaScript no, y una fuente afirma que el CSS dentro del SVG se elimina. Como el generador de la serpiente depende de animación CSS, este repositorio también, y cada gráfico está completo en su estado estático. Revisa el perfil real una vez después del primer push.
- **Fuentes.** Una fuente cargada desde otro sitio se bloquea dentro de una imagen SVG, pero una fuente incrustada como data URI funciona. Cada gráfico que usa la fuente de títulos lleva su propia copia, y recurre a Segoe UI o Arial si un visor la rechaza.
- **Modo claro y oscuro.** GitHub no le dice a una imagen qué tema está activo, así que cada gráfico lleva su propio panel oscuro.
- **Mermaid.** GitHub renderiza bloques Mermaid, GeoJSON, TopoJSON y STL en ASCII, y el diagrama sigue el tema del visor.
- **Fiabilidad.** Los archivos generados se guardan y se refrescan con un horario, así que el perfil nunca depende de un servicio externo en vivo.
