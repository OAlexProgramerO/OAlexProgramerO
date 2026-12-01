from graphics import *

LBL = {
    "en": {
        "complete": "Complete", "building": "In development", "planned": "Planned",
        "legend_proven": "Proven in a public repository", "legend_building": "In development", "legend_planned": "Planned",
        "featured": "Featured projects", "featured_sub": "Complete systems, documented end to end",
        "dev": "In development", "dev_sub": "Projects being built right now",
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
        "complete": "Completo", "building": "En desarrollo", "planned": "Planeado",
        "legend_proven": "Demostrado en un repositorio público", "legend_building": "En desarrollo", "legend_planned": "Planeado",
        "featured": "Proyectos destacados", "featured_sub": "Sistemas completos, documentados de punta a punta",
        "dev": "En desarrollo", "dev_sub": "Proyectos que se están construyendo ahora",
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


def readme(d, lang):
    L = LBL[lang]
    a = "assets/%s/" % lang
    out = []
    center = lambda name, alt: '<p align="center">%s</p>\n' % img(a + name, alt)
    out.append('<p align="center">\n  %s\n</p>\n' % img(a + "banner.svg", "%s - %s" % (d["handle"], d["headline"])))
    out.append('<p align="center">\n  %s\n</p>\n' % L["lang_line"])
    out.append('<p align="center">\n  <sub>%s</sub>\n</p>\n' % d["pitch"][lang])
    out.append(center("terminal.svg", "terminal"))
    out.append('<p align="center">%s</p>\n' % img("assets/ticker.svg", "stack ticker"))
    out.append(center("header-featured.svg", L["featured"]))
    for p in [p for p in d["projects"] if p["section"] == "featured"]:
        link = p["repo"] or ""
        out.append('<a href="%s">\n  %s\n</a>\n' % (link, img(a + "cards/%s.svg" % p["id"], "%s - %s" % (p["name"], p["tagline"][lang]))))
        if p.get("stats"):
            out.append(img(a + "stats/%s.svg" % p["id"], "%s key facts" % p["name"]) + "\n")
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
    out.append(center("header-playbook.svg", L["playbook"]))
    out.append(grid_files(["cards/play-%s.svg" % t_["id"] for t_ in d["playbook"]], [t_["title"][lang] for t_ in d["playbook"]], a))
    out.append(center("header-evidence.svg", L["evidence"]))
    out.append(center("evidence.svg", L["evidence"]))
    out.append(grid_files(["radar.svg", "coverage.svg"], [L["radar_title"], L["cov_title"]], a))
    out.append(center("header-live.svg", L["live"]))
    out.append(center("../generated/%s/stats.svg" % lang, L["live"]))
    out.append(center("../generated/snake.svg", "contribution snake"))
    out.append(center("header-dev.svg", L["dev"]))
    dev = [p for p in d["projects"] if p["section"] == "development"]
    out.append(grid(dev, lang, a))
    out.append(center("header-roadmap.svg", L["road"]))
    out.append(center("board.svg", L["road"]))
    road = [p for p in d["projects"] if p["section"] == "roadmap"]
    out.append(grid(road, lang, a))
    out.append("[%s](roadmap/README%s.md)\n" % (L["index"], sfx(lang)))
    out.append(center("header-universe.svg", L["universe"]))
    out.append(center("orbit.svg", L["universe"]))
    out.append(center("header-stack.svg", L["stack"]))
    out.append(center("stack-map.svg", L["stack"]))
    out.append(center("footer.svg", d["footer"][lang]))
    out.append("<sub>%s: [ARCHITECTURE](docs/ARCHITECTURE%s.md) · [WORKFLOW](docs/WORKFLOW%s.md) · [PUBLISH](docs/PUBLISH%s.md) · [TOOLS](docs/TOOLS%s.md)</sub>\n" % ((L["under"],) + (sfx(lang),) * 4))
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
    lines = ["# %s" % p["name"], "", first, "", "> %s" % L["note"], "", "| | |", "| --- | --- |",
             "| %s | %s |" % (L["status"], L[p["status"]]),
             "| %s | %s |" % (L["phase"], L["ph_names"][p.get("phase", "later")]),
             "| %s | %s |" % (L["effort"], p.get("effort", "")),
             "| %s | %s |" % (L["stack_l"], " · ".join(tr(c, lang) for c in p["chips"])),
             "| %s | %s |" % (L["proves"], " · ".join(tr(c, lang) for c in p["proves"])),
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
})
