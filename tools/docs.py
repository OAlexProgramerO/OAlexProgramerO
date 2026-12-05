import json
from pathlib import Path
from urllib.parse import quote

from graphics import *
import mermaid_blocks

ROOT = Path(__file__).resolve().parent.parent

LBL = {
    "en": {
        "complete": "Completed", "building": "In development - active project", "planned": "Planned",
        "legend_proven": "Proven in a public repository", "legend_building": "In development", "legend_planned": "Planned",
        "featured": "Featured / Completed projects", "featured_sub": "Completed systems, documented end to end",
        "dev": "Currently developing", "dev_sub": "Sentinel SOC is the current active project",
        "road": "Roadmap", "road_sub": "One macro project per technology in the stack",
        "stack": "Stack map", "stack_sub": "What is proven, in progress and planned",
        "case": "Case study", "repo": "Repository", "brief": "Project brief",
        "other": "Español", "other_file": "README.es.md", "lang_line": "English · <a href=\"README.es.md\">Español</a>",
        "alt_banner": "Banner", "scope": "Planned scope", "proves": "What it proves", "done": "Definition of done",
        "status": "Status", "stack_l": "Stack", "back": "Back to the portfolio", "index": "Roadmap",
        "idx_intro": "Every project here exists to turn one more technology of the stack into something demonstrable. A project moves from this folder to projects/ when its repository is public and its case study is written.",
        "col_project": "Project", "col_stack": "Stack", "col_proves": "Proves", "col_status": "Status",
        "note": "This brief describes planned work. Scope can change as the project is built.",
        "readme_title": "Portfolio",
        "playbook": "How I build", "playbook_sub": "the engineering habits behind every project",
        "live": "Live stats", "live_sub": "generated daily from my public repositories",
        "universe": "Tech universe", "universe_sub": "every technology, orbiting by status",
        "t_motion": "projects in motion", "t_planned": "planned", "divider": "$ git log --graph --oneline",
    },
    "es": {
        "complete": "Completado", "building": "En desarrollo - proyecto activo", "planned": "Planeado",
        "legend_proven": "Demostrado en un repositorio público", "legend_building": "En desarrollo", "legend_planned": "Planeado",
        "featured": "Proyectos destacados / completados", "featured_sub": "Sistemas completados y documentados de punta a punta",
        "dev": "En desarrollo actual", "dev_sub": "Sentinel SOC es el proyecto activo actual",
        "road": "Hoja de ruta", "road_sub": "Un macroproyecto por cada tecnología del stack",
        "stack": "Mapa del stack", "stack_sub": "Qué está demostrado, en curso y planeado",
        "case": "Caso de estudio", "repo": "Repositorio", "brief": "Ficha del proyecto",
        "other": "English", "other_file": "README.md", "lang_line": "<a href=\"README.md\">English</a> · Español",
        "alt_banner": "Banner", "scope": "Alcance planeado", "proves": "Qué demuestra", "done": "Criterios de terminado",
        "status": "Estado", "stack_l": "Stack", "back": "Volver al portafolio", "index": "Hoja de ruta",
        "idx_intro": "Cada proyecto de esta carpeta existe para convertir una tecnología más del stack en algo demostrable. Un proyecto pasa de aquí a projects/ cuando su repositorio es público y su caso de estudio está escrito.",
        "col_project": "Proyecto", "col_stack": "Stack", "col_proves": "Demuestra", "col_status": "Estado",
        "note": "Esta ficha describe trabajo planeado. El alcance puede cambiar mientras se construye el proyecto.",
        "readme_title": "Portafolio",
        "playbook": "Cómo construyo", "playbook_sub": "los hábitos de ingeniería detrás de cada proyecto",
        "live": "Estadísticas en vivo", "live_sub": "generadas a diario desde mis repositorios públicos",
        "universe": "Universo tecnológico", "universe_sub": "cada tecnología, en órbita según su estado",
        "t_motion": "proyectos en marcha", "t_planned": "planeados", "divider": "$ git log --graph --oneline",
    },
}


def sfx(lang):
    return "" if lang == "en" else ".es"


def img(path, alt, width="100%"):
    return '<img src="%s" alt="%s" width="%s">' % (path, alt.replace("&", "&amp;").replace('"', "&quot;"), width)


def shield(path, color="a855f7", extra=""):
    return "https://img.shields.io/%s%slabelColor=1c0b3d&style=flat-square%s" % (path, "&" if "?" in path else "?", ("&color=" + color if color else "") + extra)


def nav_badge(label, anchor, color):
    text = quote(label.replace("-", "--").replace("_", "__").replace(" ", "_"), safe="_")
    return '<a href="#%s"><img src="https://img.shields.io/badge/-%s-%s?labelColor=1c0b3d&amp;style=flat-square" alt="%s"></a>' % (anchor, text, color, label)


def top_badges(d):
    o, r = d["handle"], d["repo_name"]
    items = [
        ("quality", shield("github/actions/workflow/status/%s/%s/quality.yml?branch=main&label=quality&logo=githubactions&logoColor=white" % (o, r)), "https://github.com/%s/%s/actions/workflows/quality.yml" % (o, r)),
        ("profile-data", shield("github/actions/workflow/status/%s/%s/profile-data.yml?branch=main&label=profile-data&logo=githubactions&logoColor=white" % (o, r), "22d3ee"), "https://github.com/%s/%s/actions/workflows/profile-data.yml" % (o, r)),
        ("codeql", shield("github/actions/workflow/status/%s/%s/codeql.yml?branch=main&label=codeql&logo=github&logoColor=white" % (o, r), "e879f9"), "https://github.com/%s/%s/security/code-scanning" % (o, r)),
        ("last commit", shield("github/last-commit/%s/%s?label=last%%20commit" % (o, r), "a855f7"), "https://github.com/%s/%s/commits/main" % (o, r)),
    ]
    return " ".join('<a href="%s"><img src="%s" alt="%s"></a>' % (h, s.replace("&", "&amp;"), a) for a, s, h in items)


def repo_badges(url):
    parts = url.rstrip("/").split("/")
    o, r = parts[-2], parts[-1]
    items = [
        ("last commit", shield("github/last-commit/%s/%s?label=last%%20commit" % (o, r), "22d3ee")),
        ("top language", shield("github/languages/top/%s/%s" % (o, r), "a855f7")),
        ("repo size", shield("github/repo-size/%s/%s" % (o, r), "e879f9")),
        ("license", shield("github/license/%s/%s" % (o, r), "fbbf24")),
        ("stars", shield("github/stars/%s/%s" % (o, r), "22d3ee")),
    ]
    return " ".join('<img src="%s" alt="%s">' % (s.replace("&", "&amp;"), a) for a, s in items)


def activity_table(lang, owner):
    path = ROOT / "assets" / "generated" / "activity.json"
    if not path.exists():
        return ""
    items = json.loads(path.read_text(encoding="utf-8")).get("items", [])
    if not items:
        return ""
    tr_ = {
        "en": {"hdr": ("Date", "Repository", "Activity"), "push": "pushed %d commit(s)", "create": "created %s %s", "pr": "pull request %s: %s", "issue": "issue %s: %s", "release": "published release %s"},
        "es": {"hdr": ("Fecha", "Repositorio", "Actividad"), "push": "subió %d commit(s)", "create": "creó %s %s", "pr": "pull request %s: %s", "issue": "issue %s: %s", "release": "publicó el release %s"},
    }[lang]
    acts = {"es": {"opened": "abierto", "closed": "cerrado", "merged": "fusionado", "reopened": "reabierto"}, "en": {}}[lang]
    rows = ["| %s | %s | %s |" % tr_["hdr"], "| --- | --- | --- |"]
    for it in items:
        k = it["kind"]
        if k == "push":
            text = tr_["push"] % it["count"]
        elif k == "create":
            text = tr_["create"] % (it.get("ref_type", ""), it.get("ref", ""))
        elif k in ("pr", "issue"):
            text = tr_[k] % (acts.get(it["action"], it["action"]), it["title"])
        else:
            text = tr_["release"] % it["title"]
        text = text.replace("|", "/").strip()
        rows.append("| %s | [%s](https://github.com/%s/%s) | %s |" % (it["date"], it["repo"], owner, it["repo"], text))
    return "\n".join(rows) + "\n"


def readme(d, lang):
    L = LBL[lang]
    a = "assets/%s/" % lang
    out = []
    center = lambda name, alt: '<p align="center">%s</p>\n' % img(a + name, alt)
    anchor = lambda name: '<a id="%s"></a>' % name
    out.append('<p align="center">\n  %s\n</p>\n' % img(a + "banner.svg", "%s - %s" % (d["handle"], d["headline"])))
    out.append('<p align="center">\n  %s\n</p>\n' % L["lang_line"])
    out.append('<p align="center">\n  %s\n</p>\n' % top_badges(d))
    navs = [(L["nav_featured"], "featured", "a855f7"), (L["playbook"], "playbook", "22d3ee"), (L["evidence"], "evidence", "e879f9"), (L["live"], "live", "34d399"), (L["road"], "roadmap", "fbbf24"), (L["universe"], "universe", "a855f7"), (L["tw_header"], "tools", "22d3ee")]
    out.append('<p align="center">\n  %s\n</p>\n' % " ".join(nav_badge(*n) for n in navs))
    out.append('<p align="center">\n  <sub>%s</sub>\n</p>\n' % d["pitch"][lang])
    out.append("> [!TIP]\n> %s\n" % L["tip"])
    out.append(center("terminal.svg", "terminal"))
    out.append('<p align="center">%s</p>\n' % img("assets/ticker.svg", "stack ticker"))
    out.append(anchor("featured") + "\n")
    out.append(center("header-featured.svg", L["featured"]))
    for p in [p for p in d["projects"] if p["section"] == "featured"]:
        link = p["repo"] or ""
        out.append('<a href="%s">\n  %s\n</a>\n' % (link, img(a + "cards/%s.svg" % p["id"], "%s - %s" % (p["name"], p["tagline"][lang]))))
        if p.get("stats"):
            out.append(img(a + "stats/%s.svg" % p["id"], "%s key facts" % p["name"]) + "\n")
        if p["repo"]:
            out.append('<p align="center">%s</p>\n' % repo_badges(p["repo"]))
        out.append(p["summary"][lang] + "\n")
        inner = [img(a + "anatomy/%s.svg" % p["id"], "%s anatomy" % p["name"])]
        for dg in p.get("readme_diagrams", []):
            inner.append(img(a + "diagrams/%s.svg" % dg, dg))
        out.append("<details>\n<summary><b>%s</b> · %s</summary>\n<br>\n\n%s\n\n</details>\n" % (L["inside"], L["inside_hint"], "\n<br>\n".join(inner)))
        links = []
        if p["case_study"]:
            links.append("[%s](projects/%s/README%s.md)" % (L["case"], p["id"], sfx(lang)))
        if p["repo"]:
            links.append("[%s](%s)" % (L["repo"], p["repo"]))
        out.append(" · ".join(links) + "\n")
        out.append("<br>\n")
    out.append(center("divider.svg", L["divider"]))
    out.append(anchor("playbook") + "\n")
    out.append(center("header-playbook.svg", L["playbook"]))
    out.append(grid_files(["cards/play-%s.svg" % t_["id"] for t_ in d["playbook"]], [t_["title"][lang] for t_ in d["playbook"]], a))
    out.append(anchor("evidence") + "\n")
    out.append(center("header-evidence.svg", L["evidence"]))
    out.append(center("evidence.svg", L["evidence"]))
    out.append(grid_files(["radar.svg", "coverage.svg"], [L["radar_title"], L["cov_title"]], a))
    out.append(anchor("live") + "\n")
    out.append(center("header-live.svg", L["live"]))
    out.append(center("../generated/%s/stats.svg" % lang, L["live"]))
    out.append(center("../generated/contrib-3d.svg", "3D contribution calendar"))
    out.append(center("../generated/snake.svg", "contribution snake"))
    act = activity_table(lang, d["handle"])
    if act:
        out.append("<details>\n<summary><b>%s</b></summary>\n<br>\n\n%s\n</details>\n" % (L["activity"], act))
    out.append(center("header-dev.svg", L["dev"]))
    dev = [p for p in d["projects"] if p["section"] == "development"]
    sentinel = next((p for p in dev if p["id"] == "sentinel-soc"), None)
    if sentinel:
        if lang == "en":
            active_title = "CURRENT ACTIVE PROJECT - Sentinel SOC V0.0.1"
        else:
            active_title = "PROYECTO ACTIVO ACTUAL - Sentinel SOC V0.0.1"
        out.append('<p align="center"><b>%s</b><br><sub>%s</sub></p>\n' % (active_title, sentinel["summary"][lang]))
        if sentinel.get("repo"):
            out.append('<p align="center"><b><a href="%s">%s</a></b></p>\n' % (sentinel["repo"], L["repo"]))
    out.append(grid(dev, lang, a))
    out.append(anchor("roadmap") + "\n")
    out.append(center("header-roadmap.svg", L["road"]))
    out.append(center("board.svg", L["road"]))
    road = [p for p in d["projects"] if p["section"] == "roadmap"]
    out.append(grid(road, lang, a))
    out.append("<details>\n<summary><b>%s</b> · %s</summary>\n<br>\n\n%s\n</details>\n" % (L["analytics"], L["analytics_hint"], mermaid_blocks.analytics(d, lang)))
    out.append("[%s](roadmap/README%s.md)\n" % (L["index"], sfx(lang)))
    out.append(anchor("universe") + "\n")
    out.append(center("header-universe.svg", L["universe"]))
    out.append(center("orbit.svg", L["universe"]))
    out.append(center("header-stack.svg", L["stack"]))
    out.append(center("stack-map.svg", L["stack"]))
    out.append(anchor("tools") + "\n")
    out.append(center("header-tools.svg", L["tw_header"]))
    out.append(center("toolwall.svg", L["tw_title"]))
    out.append(center("footer.svg", d["footer"][lang]))
    out.append("<sub>%s: [ARCHITECTURE](docs/ARCHITECTURE%s.md) · [WORKFLOW](docs/WORKFLOW%s.md) · [PUBLISH](docs/PUBLISH%s.md) · [TOOLS](docs/TOOLS%s.md) · [CREDITS](docs/CREDITS%s.md)</sub>\n" % ((L["under"],) + (sfx(lang),) * 5))
    return "\n".join(out)


def grid_files(files, alts, a):
    rows = ["<table>"]
    for i in range(0, len(files), 2):
        rows.append("  <tr>")
        for f, alt in zip(files[i:i + 2], alts[i:i + 2]):
            rows.append('    <td width="50%%">%s</td>' % img(a + f, alt))
        rows.append("  </tr>")
    rows.append("</table>\n")
    return "\n".join(rows)


def grid(projects, lang, a):
    rows = ['<table>']
    for i in range(0, len(projects), 2):
        rows.append("  <tr>")
        for p in projects[i:i + 2]:
            href = "roadmap/%s/README%s.md" % (p["id"], sfx(lang))
            rows.append('    <td width="50%%">\n      <a href="%s">%s</a>\n    </td>' % (href, img(a + "cards/%s.svg" % p["id"], "%s - %s" % (p["name"], p["tagline"][lang]))))
        if len(projects[i:i + 2]) == 1:
            rows.append('    <td width="50%"></td>')
        rows.append("  </tr>")
    rows.append("</table>\n")
    return "\n".join(rows)


def brief(p, lang, d):
    L = LBL[lang]
    s = sfx(lang)
    first = "[English](README.md) · Español" if lang == "es" else "English · [Español](README.es.md)"
    deps = [a for a, b in d["dependencies"] if b == p["id"]]
    deps += [b for a, b in d["dependencies"] if a == p["id"] and False]
    note = L["active_note"] if p["id"] == "sentinel-soc" and p["status"] == "building" else L["note"]
    lines = ["# %s" % p["name"], "", first, "", "> %s" % note, "", "| | |", "| --- | --- |",
             "| %s | %s |" % (L["status"], ("%s - " % p["version"] if p.get("version") else "") + L[p["status"]]),
             "| %s | %s |" % (L["phase"], L["ph_names"][p.get("phase", "later")]),
             "| %s | %s |" % (L["effort"], p.get("effort", "")),
             "| %s | %s |" % (L["stack_l"], " · ".join(tr(c, lang) for c in p["chips"]))]
    if p.get("repo"):
        lines.append("| %s | [%s](%s) |" % (L["repo"], p["repo"].rstrip("/").split("/")[-1], p["repo"]))
    lines += ["| %s | %s |" % (L["proves"], " · ".join(tr(c, lang) for c in p["proves"])),
              "| %s | %s |" % (L["depends"], ", ".join(deps) if deps else L["none"]), "", p["summary"][lang], ""]
    if p.get("arch"):
        lines += ['<img src="../../assets/%s/arch/%s.svg" alt="%s" width="100%%">' % (lang, p["id"], L["sketch"]), ""]
    lines += ["## %s" % L["scope"], ""] + ["- %s" % x for x in p["scope"][lang]]
    if p.get("milestones"):
        lines += ["", "## %s" % L["milestones"], ""] + ["- [ ] %s" % x for x in p["milestones"][lang]]
    if p.get("risks"):
        lines += ["", "## %s" % L["risks"], ""] + ["- %s" % x for x in p["risks"][lang]]
    if p.get("decisions"):
        lines += ["", "## %s" % L["decisions"], ""] + ["- %s" % x for x in p["decisions"][lang]]
    lines += ["", "## %s" % L["done"], ""] + ["- %s" % x for x in p["done"][lang]]
    lines += ["", "[%s](../../README%s.md)" % (L["back"], s), ""]
    return "\n".join(lines)


def roadmap_index(d, lang):
    L = LBL[lang]
    s = sfx(lang)
    first = "[English](README.md) · Español" if lang == "es" else "English · [Español](README.es.md)"
    lines = ["# %s" % L["index"], "", first, "", L["idx_intro"], "",
             '<p align="center"><img src="../assets/%s/board.svg" alt="%s" width="100%%"></p>' % (lang, L["index"]), "",
             "| %s | %s | %s | %s | %s |" % (L["col_project"], L["phase"], L["col_stack"], L["col_proves"], L["effort"]), "| --- | --- | --- | --- | --- |"]
    for p in d["projects"]:
        if p["section"] == "featured":
            continue
        lines.append("| [%s](%s/README%s.md) | %s | %s | %s | %s |" % (p["name"], p["id"], s, L["ph_names"][p.get("phase", "later")], " · ".join(tr(c, lang) for c in p["chips"]), " · ".join(tr(c, lang) for c in p["proves"]), p.get("effort", "")))
    lines += ["", "[%s](../README%s.md)" % (L["back"], s), ""]
    return "\n".join(lines)


LBL["en"].update({
    "evidence": "Evidence map", "evidence_sub": "which skill is proven, where, and what comes next",
    "ev_proven": "Proven", "ev_partial": "Partial", "ev_building": "In development", "ev_next": "Planned next",
    "ev_skill": "SKILL", "ev_nextcol": "NEXT PROJECT",
    "cov_title": "COVERAGE", "cov_techs": "technologies", "cov_bycat": "BY CATEGORY",
    "radar_title": "COVERAGE RADAR", "radar_proven": "Proven in public repositories", "radar_build": "Plus in development", "radar_target": "Roadmap complete (100%)",
    "ph_now": "Now", "ph_now_sub": "shipping and finishing", "ph_next": "Next", "ph_next_sub": "designed and queued", "ph_later": "Later", "ph_later_sub": "planned",
    "ph_note": "Arrows show planned dependencies between projects. S, M and L are rough effort sizes.",
    "sketch": "PLANNED ARCHITECTURE SKETCH", "inside": "Inside the system", "inside_hint": "anatomy, architecture and flows",
    "milestones": "Milestones", "risks": "Risks", "decisions": "Open decisions", "effort": "Effort", "phase": "Phase", "depends": "Depends on",
    "deep": "Deep dives", "more_in_case": "More diagrams and decisions in the case study", "under": "Under the hood", "none": "none",
    "ph_names": {"now": "Now", "next": "Next", "later": "Later"},
    "cov_proven": "Proven", "cov_building": "In development", "cov_planned": "Planned",
    "tw_title": "BUILT WITH", "tw_header": "Under the hood", "tw_sub": "the tools that generate, check and ship this profile",
    "nav_featured": "Featured", "activity": "Recent public activity", "analytics": "Roadmap analytics", "analytics_hint": "native Mermaid charts that follow your GitHub theme",
    "tip": "Every graphic is generated from one JSON file. Open the collapsible blocks to see each system from the inside.",
    "active_note": "This is the current active project. V0.0.1 contains the Phase 0 planning and architecture baseline; application implementation has not started.",
})
LBL["es"].update({
    "evidence": "Mapa de evidencia", "evidence_sub": "qué habilidad está demostrada, dónde y qué sigue",
    "ev_proven": "Demostrada", "ev_partial": "Parcial", "ev_building": "En desarrollo", "ev_next": "Planeada a continuación",
    "ev_skill": "HABILIDAD", "ev_nextcol": "PRÓXIMO PROYECTO",
    "cov_title": "COBERTURA", "cov_techs": "tecnologías", "cov_bycat": "POR CATEGORÍA",
    "radar_title": "RADAR DE COBERTURA", "radar_proven": "Demostrado en repositorios públicos", "radar_build": "Más lo que está en desarrollo", "radar_target": "Roadmap completo (100%)",
    "ph_now": "Ahora", "ph_now_sub": "entregando y terminando", "ph_next": "Siguiente", "ph_next_sub": "diseñado y en cola", "ph_later": "Después", "ph_later_sub": "planeado",
    "ph_note": "Las flechas muestran dependencias planeadas entre proyectos. S, M y L son tamaños de esfuerzo aproximados.",
    "sketch": "BOCETO DE ARQUITECTURA PLANEADA", "inside": "Por dentro del sistema", "inside_hint": "anatomía, arquitectura y flujos",
    "milestones": "Hitos", "risks": "Riesgos", "decisions": "Decisiones abiertas", "effort": "Esfuerzo", "phase": "Fase", "depends": "Depende de",
    "deep": "Análisis a fondo", "more_in_case": "Más diagramas y decisiones en el caso de estudio", "under": "Bajo el capó", "none": "ninguno",
    "ph_names": {"now": "Ahora", "next": "Siguiente", "later": "Después"},
    "cov_proven": "Demostrado", "cov_building": "En desarrollo", "cov_planned": "Planeado",
    "tw_title": "CONSTRUIDO CON", "tw_header": "Bajo el capó", "tw_sub": "las herramientas que generan, verifican y publican este perfil",
    "nav_featured": "Destacados", "activity": "Actividad pública reciente", "analytics": "Analítica del roadmap", "analytics_hint": "gráficos nativos de Mermaid que siguen tu tema de GitHub",
    "tip": "Cada gráfico se genera desde un único archivo JSON. Abre los bloques desplegables para ver cada sistema por dentro.",
    "active_note": "Este es el proyecto activo actual. V0.0.1 contiene la línea base de planificación y arquitectura de la fase 0; la implementación de la aplicación aún no ha comenzado.",
})


def issues_script(d):
    owner, repo = d["handle"], d["repo_name"]
    lines = [
        "#!/usr/bin/env bash",
        "set -euo pipefail",
        'REPO="${1:-%s/%s}"' % (owner, repo),
        "",
    ]
    labels = (
        ("roadmap", "a855f7", "Roadmap project"),
        ("status:building", "fbbf24", "In development"),
        ("status:planned", "e879f9", "Planned"),
        ("phase:now", "22d3ee", "Now"),
        ("phase:next", "fbbf24", "Next"),
        ("phase:later", "e879f9", "Later"),
        ("effort:S", "34d399", "Small effort"),
        ("effort:M", "fbbf24", "Medium effort"),
        ("effort:L", "fb7185", "Large effort"),
    )
    for name, color, desc in labels:
        lines.append('gh label create "%s" --color %s --description "%s" --force -R "$REPO"' % (name, color, desc))
    lines += [
        "",
        "create_issue() {",
        '  local id="$1" labels="$2" body="$3" found',
        '  found=$(gh issue list -R "$REPO" --state all --search "$id in:title" --json number --jq length)',
        '  if [ "${found:-0}" != "0" ]; then',
        '    echo "skip $id: an issue already exists"',
        "    return",
        "  fi",
        '  gh issue create -R "$REPO" --title "$id" --label "$labels" --body "$body"',
        "}",
        "",
    ]
    for p in d["projects"]:
        if p["section"] == "featured":
            continue
        deps = [a for a, b in d["dependencies"] if b == p["id"]]
        body = [p["summary"]["en"], "", "Stack: " + ", ".join(p["chips"]), "Depends on: " + (", ".join(deps) if deps else "none"), "", "**Milestones**", ""]
        body += ["- [ ] " + m for m in p["milestones"]["en"]]
        body += ["", "**Risks**", ""] + ["- " + r for r in p["risks"]["en"]]
        body += ["", "Brief: https://github.com/%s/%s/blob/main/roadmap/%s/README.md" % (owner, repo, p["id"])]
        labs = "roadmap,status:%s,phase:%s,effort:%s" % (p["status"], p.get("phase", "later"), p.get("effort", "M"))
        lines.append("BODY=$(cat <<'BODY_EOF'")
        lines += body
        lines.append("BODY_EOF")
        lines.append(")")
        lines.append('create_issue "%s" "%s" "$BODY"' % (p["id"], labs))
        lines.append("")
    return "\n".join(lines)
