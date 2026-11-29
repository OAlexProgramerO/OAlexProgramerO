# Tools

English · [Español](TOOLS.es.md)

What was evaluated to make the profile look better, what is used here and what is left as an option. Everything the page needs to display lives in this repository, so a third-party outage cannot break an image.

| Tool | What it does | Decision |
| --- | --- | --- |
| Hand-built animated SVG (`tools/`) | Banner, cards, diagrams, terminal, orbit and footer, generated from `portfolio.json` | Used. Static by default, animated by CSS, respects reduced-motion |
| `tools/github_stats.py` | Counts public repositories, stars, commits and languages through the GitHub API and renders them in the same theme | Used. Runs daily in GitHub Actions and commits the result |
| [Platane/snk](https://github.com/Platane/snk) | Turns the contribution graph into an animated snake; `svg-only` is the fast variant and the palette is configurable | Used in the `profile-data` workflow with a purple palette |
| [lowlighter/metrics](https://github.com/lowlighter/metrics) | Action with 30+ plugins such as isometric commit calendar, languages and coding habits, rendered to SVG | Option. Needs a personal access token stored as a secret |
| [Commit Invaders](https://github.com/marketplace/actions/commit-invaders) | Space Invaders animation drawn from the contribution graph, pure CSS | Option. Same pattern as the snake |
| github-readme-stats public instance | Stats cards served from a shared Vercel deployment | Not used. Its own documentation says the public instance is best effort and can hit rate limits, and recommends self-hosting or generating the cards with GitHub Actions |
| HyperWeave | Python generator of SVG badges, banners and stats cards | Option to watch. It is new, so review it before depending on it |

## Findings that shaped the design

- **Animation in READMEs.** GitHub serves README images through a proxy inside an `<img>` tag. Several sources report that CSS animation and SMIL run there and JavaScript does not. One source claims CSS inside the SVG is stripped. Because the snake generator relies on CSS animation, this repository does too, and every graphic is drawn fully visible in its static state, so the worst case is a still image. Check the live profile once after the first push.
- **Light and dark mode.** GitHub does not tell an image which theme is active. Every graphic here carries its own dark panel, so it reads the same in both themes.
- **Reliability.** Generated files are committed to the repository and refreshed on a schedule, so the profile never depends on a live external service.

## Ideas not applied yet

- Screenshots of each project in `assets/screenshots/`, shown inside the case studies.
- A short screen recording converted to an optimized GIF or WebM for a project that benefits from motion.
- `lowlighter/metrics` for the isometric calendar, once a token is available.
