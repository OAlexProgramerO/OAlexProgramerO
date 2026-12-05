# Flujo de trabajo

[English](WORKFLOW.md) · Español

Este repositorio es un centro de portafolio. Todo lo visual se genera desde un solo archivo, `portfolio.json`, así que las tarjetas, el mapa del stack, las páginas de la hoja de ruta y los dos README nunca se desalinean.

## Ciclo diario

```bash
python tools/build.py
git add .
git commit -m "feat(portfolio): describe el cambio"
git push
```

`tools/build.py` solo necesita Python 3.9 o superior y ningún paquete. Reescribe `README.md`, `README.es.md`, `roadmap/` y `assets/en` y `assets/es`. Nunca toca `projects/`, donde viven los casos de estudio escritos a mano.

## Agregar un proyecto

1. Agrega una entrada a `projects` en `portfolio.json` con un `id` único, un `name`, una `section` (`featured`, `development` o `roadmap`), un `status` (`complete`, `building` o `planned`), una `scene` y sus `chips`.
2. Escribe `tagline` y `summary` en inglés y español.
3. Para entradas `development` y `roadmap` agrega `proves`, `scope` y `done`; el build las convierte en una ficha dentro de `roadmap/`.
4. Para entradas `featured` agrega `stats` (cuatro valores con etiquetas) y pon `case_study` en `true`.
5. Ejecuta `python tools/build.py` y revisa los archivos generados.

Escenas disponibles: `tickets`, `wifi`, `radar`, `retail`, `console`, `vault`, `warehouse`, `terminal`, `network`, `cloud`, `chain`, `shield`. Las nuevas van en `tools/scenes.py`. Las seis tarjetas de `Cómo construyo` salen de `playbook` en `portfolio.json` y los anillos del universo tecnológico de `orbit`.

## Promover un proyecto

Cuando un repositorio se vuelve público y su caso de estudio está escrito:

1. Copia `projects/_template/` a `projects/<id>/` y completa ambos idiomas.
2. En `portfolio.json` cambia `section` a `featured` y agrega `repo`, `stats` y `case_study: true`.
3. Mueve las tecnologías correspondientes de la lista `stack` de `planned` o `building` a `proven`.
4. Elimina la carpeta anterior `roadmap/<id>/`, ejecuta el build y haz commit.

## Capturas

Guarda las imágenes en `assets/screenshots/<id-del-proyecto>/` con nombres en minúscula y con guiones, como `dashboard-overview.png`. Referéncialas desde el caso de estudio solo después de que el archivo exista:

```markdown
![Vista general del dashboard](../../assets/screenshots/pqrs-flow/dashboard-overview.png)
```

Prefiere PNG para capturas de interfaz, mantén cada archivo por debajo de 500 KB y recorta cualquier dato personal.

## Commits

Conventional Commits, un cambio por commit:

| Prefijo | Uso |
| --- | --- |
| `feat` | un proyecto, sección o visual nuevo |
| `fix` | un dato, enlace o imagen rota incorrecta |
| `docs` | solo texto |
| `chore` | herramientas y configuración |

## Datos en vivo

`assets/generated/` contiene archivos que refresca el workflow `profile-data`: las tarjetas de estadísticas y la serpiente de contribuciones. El repositorio incluye marcadores de posición, así que ninguna imagen se ve rota antes de la primera ejecución.

1. Sube el repositorio a GitHub.
2. Abre Actions, elige `profile-data` y pulsa Run workflow una vez.
3. Si no puede hacer push, activa los permisos de lectura y escritura en Settings, Actions, General, Workflow permissions.

Después se refresca solo cada día. `python tools/github_stats.py <usuario>` dibuja las estadísticas en local. El build nunca sobrescribe los archivos de `assets/generated/` una vez que existen.

Consulta [TOOLS.es.md](TOOLS.es.md) para ver las herramientas que se evaluaron.

## Verificaciones

Consulta [ARCHITECTURE.es.md](ARCHITECTURE.es.md) para ver cómo está organizado el generador y [PUBLISH.es.md](PUBLISH.es.md) para los comandos que lo ponen en línea.

## Verificaciones antes de un push

```bash
node tools/check.mjs
npm run lint:md
```

El workflow `quality` ejecuta las mismas verificaciones en CI, reconstruye todo y falla si los archivos subidos difieren de los generados. Activa el hook local una vez con `git config core.hooksPath .githooks`.
