# Architecture of this repository

English · [Español](ARCHITECTURE.es.md)

<img src="../assets/en/diagrams/portfolio-system.svg" alt="How this repository works" width="100%">

## One source of truth

Everything the profile shows comes from `portfolio.json`. `tools/build.py` reads it and writes the two READMEs, every graphic and the roadmap briefs. Nothing in the generated files is edited by hand.

| Key | What it drives |
| --- | --- |
| `projects` | cards, key facts, anatomy, briefs, roadmap board, architecture sketches |
| `stack` | the stack map, the tech ticker, the coverage dashboard and the orbit colors |
| `evidence` | the skill by project matrix |
| `radar` | the axes of the coverage radar |
| `orbit` | which technologies sit on each ring |
| `playbook` | the six How I build cards |
| `dependencies` | the arrows on the roadmap board |
| `terms` | Spanish names for technologies |
| `rotating`, `focus`, `footer`, `pitch` | banner, terminal and footer text |

A project entry carries `section`, `status`, `phase`, `effort`, `scene`, `chips`, `tagline`, `summary`, `proves`, `scope`, `milestones`, `risks`, `decisions`, `done`, `arch`, and for featured projects `stats`, `anatomy` and `readme_diagrams`.

## Generated and hand-written

| Path | Origin |
| --- | --- |
| `README.md`, `README.es.md` | generated |
| `assets/en/`, `assets/es/`, `assets/ticker.svg` | generated |
| `roadmap/` | generated |
| `assets/generated/` | created by the `profile-data` workflow; the build only writes placeholders when a file is missing |
| `projects/` | hand-written case studies; the build never touches them |
| `docs/` | hand-written |

## Where each graphic is drawn

| File | Draws |
| --- | --- |
| `tools/hud.py` | banner, terminal, headers, git divider, playbook cards, orbit, stats, footer |
| `tools/graphics.py` | project cards, key facts, stack map |
| `tools/scenes.py` | the small animated illustrations used in cards |
| `tools/overview.py` | evidence matrix, coverage, radar, anatomy, roadmap board, ticker, sketches, this diagram |
| `tools/deep_pqrs.py`, `tools/deep_wifi.py` | the deep-dive diagrams of the two featured projects |
| `tools/flowkit.py` | the small diagram kit: nodes sized to their text and routed arrows |
| `tools/diagrams.py` | architecture, pipeline and timeline diagrams |

## How the graphics behave

- Every graphic is a self-contained SVG with its own dark panel, so it reads the same in light and dark mode.
- Motion is CSS only. The static state is complete, so a viewer that blocks animation still shows the full picture, and `prefers-reduced-motion` turns the motion off.
- Nothing loads from another site: no remote fonts, images or scripts.

## Layout

```text
portfolio.json        the data
tools/                the generator and the stats script
assets/               generated graphics and your screenshots
projects/             case studies
roadmap/              generated briefs
docs/                 guides
.github/workflows/    quality.yml, codeql.yml and profile-data.yml
```

## Languages and tools

| Layer | Language | Files |
| --- | --- | --- |
| Generator | Python | `tools/*.py` |
| Data fetching and checks | Node.js | `tools/icons.mjs`, `tools/fonts.mjs`, `tools/activity.mjs`, `tools/check.mjs`, `tools/mermaid-check.mjs` |
| Automation | Bash, PowerShell | `.githooks/pre-push`, `tools/publish.sh`, `tools/publish.ps1`, `tools/create_roadmap_issues.sh` |
| Pipelines | YAML | `.github/workflows/`, `.github/dependabot.yml`, `.github/ISSUE_TEMPLATE/` |
| Content | JSON, Markdown, Mermaid, LaTeX | `portfolio.json`, READMEs, case studies |

Node fetches the icons, the font and the recent activity and writes JSON that Python reads, so building the profile needs only Python.
