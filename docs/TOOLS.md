# Tools

English · [Español](TOOLS.es.md)

Everything found for GitHub profiles, with the decision taken for each. The rule: whatever the page needs to display is generated and committed in this repository, so a third-party outage cannot break it. The only live external pieces are the badges.

## Integrated

| Tool | Runtime | What it does here |
| --- | --- | --- |
| Animated SVG generator (`tools/*.py`) | Python | banner, cards, diagrams, terminal, orbit, ticker, stack map, social previews |
| [Simple Icons](https://simpleicons.org) (`tools/icons.mjs`) | Node, npm | real brand icons drawn inside chips, ticker, orbit and tools wall |
| [Orbitron](https://fontsource.org/fonts/orbitron) (`tools/fonts.mjs`, `tools/measure_font.py`) | Node, Python | display font embedded in each graphic as a data URI, with measured widths for layout |
| [Platane/snk](https://github.com/Platane/snk) | GitHub Action | contribution snake in the theme palette |
| [github-profile-3d-contrib](https://github.com/yoshi389111/github-profile-3d-contrib) | GitHub Action | 3D contribution calendar |
| `tools/github_stats.py` | Python | repositories, stars, commits and languages from the API |
| `tools/activity.mjs` | Node | recent public activity as JSON, rendered into the README |
| Mermaid | GitHub Markdown | pie, xychart, quadrant, mindmap, timeline, sequence, state, ER and flowchart blocks |
| GitHub Markdown | GitHub | alerts, LaTeX math, collapsible blocks, anchors, task lists, tables |
| [shields.io](https://shields.io) | external service | live workflow status, last commit, top language, size, license and stars |
| `tools/check.mjs` | Node | repository rules: relative links, SVG sanity, no comments, no personal data patterns, data integrity |
| markdownlint-cli2 | npm | Markdown lint |
| `tools/mermaid-check.mjs` | Node | validates every Mermaid block with Mermaid's own parser |
| lychee | GitHub Action | link checker, advisory |
| CodeQL | GitHub Action | scans Python, JavaScript and workflow files |
| Dependabot | GitHub | keeps actions and packages updated |
| `.githooks/pre-push` | Bash | rebuilds and checks before every push |
| `tools/publish.sh`, `tools/publish.ps1` | Bash, PowerShell | one command from folder to published profile |
| `tools/create_roadmap_issues.sh` | Bash, gh CLI | turns the roadmap into labeled GitHub issues |
| Issue form | YAML | proposes a new roadmap item |

## Optional

| Tool | Why it is not enabled |
| --- | --- |
| [lowlighter/metrics](https://github.com/lowlighter/metrics) | needs a personal access token stored as a secret; 30+ plugins such as the isometric calendar and languages |
| [github-profile-summary-cards](https://github.com/vn7n24fzkq/github-profile-summary-cards) | an Action that writes SVG cards; some cards may need a personal access token |
| [Commit Invaders](https://github.com/marketplace/actions/commit-invaders) | Space Invaders animation from the contribution graph, same pattern as the snake |
| GitHub Projects board | a web board for the roadmap issues; commands are in [PUBLISH.md](PUBLISH.md) |
| HyperWeave | a new generator of SVG badges and cards; review it before depending on it |
| GitHub Pages site | a live site is a separate project; the data in `portfolio.json` is ready for it |

## Not used

| Tool | Reason |
| --- | --- |
| github-readme-stats public instance | its own documentation says the public instance is best effort and can hit rate limits; replaced by `tools/github_stats.py` |
| Visitor counters | a third-party tracking pixel on every view |
| Spotify, weather, location and wearable widgets | personal data |
| Typing and banner image services | external dependencies; the same effects are drawn locally |
| WakaTime cards | require an account and publish coding-time data |

## Findings that shaped the design

- **Animation.** GitHub serves README images through a proxy inside an `<img>` tag. Several sources report that CSS animation and SMIL run there and JavaScript does not, and one source claims CSS inside the SVG is stripped. Because the snake generator relies on CSS animation, this repository does too, and every graphic is complete in its static state. Check the live profile once after the first push.
- **Fonts.** A font loaded from another site is blocked inside an SVG image, but a font embedded as a data URI works. Each graphic that uses the display font carries its own copy, and falls back to Segoe UI or Arial if a viewer refuses it.
- **Light and dark mode.** GitHub does not tell an image which theme is active, so every graphic carries its own dark panel.
- **Mermaid.** GitHub renders Mermaid, GeoJSON, TopoJSON and ASCII STL fences, and the diagram follows the viewer's theme.
- **Reliability.** Generated files are committed and refreshed on a schedule, so the profile never depends on a live external service.
