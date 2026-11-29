# Herramientas

[English](TOOLS.md) · Español

Qué se evaluó para mejorar el diseño del perfil, qué se usa aquí y qué queda como opción. Todo lo que la página necesita para verse está dentro de este repositorio, así que una caída de un tercero no puede romper una imagen.

| Herramienta | Qué hace | Decisión |
| --- | --- | --- |
| SVG animado hecho a mano (`tools/`) | Banner, tarjetas, diagramas, terminal, órbita y pie, generados desde `portfolio.json` | Usada. Estática por defecto, animada con CSS, respeta reduced-motion |
| `tools/github_stats.py` | Cuenta repositorios públicos, estrellas, commits y lenguajes con la API de GitHub y los dibuja con el mismo tema | Usada. Corre a diario en GitHub Actions y guarda el resultado |
| [Platane/snk](https://github.com/Platane/snk) | Convierte el gráfico de contribuciones en una serpiente animada; `svg-only` es la variante rápida y la paleta es configurable | Usada en el workflow `profile-data` con paleta morada |
| [lowlighter/metrics](https://github.com/lowlighter/metrics) | Action con más de 30 plugins como calendario isométrico de commits, lenguajes y hábitos, renderizado a SVG | Opción. Requiere un token de acceso personal guardado como secreto |
| [Commit Invaders](https://github.com/marketplace/actions/commit-invaders) | Animación de Space Invaders dibujada con el gráfico de contribuciones, solo CSS | Opción. Mismo patrón que la serpiente |
| Instancia pública de github-readme-stats | Tarjetas de estadísticas servidas desde un despliegue compartido en Vercel | No usada. Su propia documentación dice que la instancia pública es de mejor esfuerzo y puede alcanzar límites de uso, y recomienda autoalojar o generar las tarjetas con GitHub Actions |
| HyperWeave | Generador en Python de insignias, banners y tarjetas SVG | Opción a seguir. Es nuevo, así que conviene revisarlo antes de depender de él |

## Hallazgos que moldearon el diseño

- **Animación en README.** GitHub sirve las imágenes del README mediante un proxy dentro de una etiqueta `<img>`. Varias fuentes indican que la animación CSS y SMIL funcionan ahí y JavaScript no. Una fuente afirma que el CSS dentro del SVG se elimina. Como el generador de la serpiente depende de animación CSS, este repositorio también, y cada gráfico se dibuja completamente visible en su estado estático, así que el peor caso es una imagen quieta. Revisa el perfil real una vez después del primer push.
- **Modo claro y oscuro.** GitHub no le dice a una imagen qué tema está activo. Cada gráfico aquí lleva su propio panel oscuro, así que se lee igual en ambos temas.
- **Fiabilidad.** Los archivos generados se guardan en el repositorio y se refrescan con un horario, así que el perfil nunca depende de un servicio externo en vivo.

## Ideas aún sin aplicar

- Capturas de cada proyecto en `assets/screenshots/`, mostradas dentro de los casos de estudio.
- Una grabación de pantalla corta convertida a GIF o WebM optimizado para un proyecto que se beneficie del movimiento.
- `lowlighter/metrics` para el calendario isométrico, cuando haya un token disponible.
