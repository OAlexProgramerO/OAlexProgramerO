# Workflow

English · [Español](WORKFLOW.es.md)

This repository is a portfolio hub. Everything visual is generated from one file, `portfolio.json`, so the cards, the stack map, the roadmap pages and the two READMEs never drift apart.

## Daily loop

```bash
python tools/build.py
git add .
git commit -m "feat(portfolio): describe the change"
git push
```

`tools/build.py` needs only Python 3.9 or newer and no packages. It rewrites `README.md`, `README.es.md`, `roadmap/` and `assets/en` and `assets/es`. It never touches `projects/`, where the written case studies live.

## Add a project

1. Add an entry to `projects` in `portfolio.json` with a unique `id`, a `name`, a `section` (`featured`, `development` or `roadmap`), a `status` (`complete`, `building` or `planned`), a `scene` and its `chips`.
2. Write `tagline` and `summary` in English and Spanish.
3. For `development` and `roadmap` entries add `proves`, `scope` and `done`; the build turns them into a brief under `roadmap/`.
4. For `featured` entries add `stats` (four values with labels) and set `case_study` to `true`.
5. Run `python tools/build.py` and review the generated files.

Available scenes: `tickets`, `wifi`, `radar`, `retail`, `console`, `vault`, `warehouse`, `terminal`, `network`, `cloud`, `chain`, `shield`. New ones go in `tools/scenes.py`. The six cards in `How I build` come from `playbook` in `portfolio.json` and the rings of the tech universe from `orbit`.

## Promote a project

When a repository becomes public and its case study is written:

1. Copy `projects/_template/` to `projects/<id>/` and fill both languages.
2. In `portfolio.json` set `section` to `featured`, add `repo`, `stats` and `case_study: true`.
3. Move the matching technologies in the `stack` list from `planned` or `building` to `proven`.
4. Delete the old `roadmap/<id>/` folder, run the build and commit.

## Screenshots

Save images in `assets/screenshots/<project-id>/` with lowercase, hyphenated names such as `dashboard-overview.png`. Reference them from the case study only after the file exists:

```markdown
![Dashboard overview](../../assets/screenshots/pqrs-flow/dashboard-overview.png)
```

Prefer PNG for interface captures, keep each file under 500 KB and crop out anything personal.

## Commits

Conventional Commits, one change per commit:

| Prefix | Use |
| --- | --- |
| `feat` | a new project, section or visual |
| `fix` | a wrong fact, link or broken image |
| `docs` | text only |
| `chore` | tooling and configuration |

## Live data

`assets/generated/` holds files refreshed by the `profile-data` workflow: the stats cards and the contribution snake. Placeholders ship in the repository so no image is ever broken before the first run.

1. Push the repository to GitHub.
2. Open Actions, choose `profile-data` and press Run workflow once.
3. If it cannot push, enable Read and write permissions under Settings, Actions, General, Workflow permissions.

After that it refreshes every day on its own. `python tools/github_stats.py <user>` renders the stats locally. The build never overwrites files in `assets/generated/` once they exist.

See [TOOLS.md](TOOLS.md) for the tools that were evaluated.

## Checks

See [ARCHITECTURE.md](ARCHITECTURE.md) for how the generator is organized and [PUBLISH.md](PUBLISH.md) for the commands to put it online.

## Checks before a push

```bash
node tools/check.mjs
npm run lint:md
```

The `quality` workflow runs the same checks in CI, rebuilds everything and fails if the committed files differ from the generated ones. Enable the local hook once with `git config core.hooksPath .githooks`.
