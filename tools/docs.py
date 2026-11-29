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
    out.append(center("header-featured.svg", L["featured"]))
    for p in [p for p in d["projects"] if p["section"] == "featured"]:
        link = p["repo"] or ""
        out.append('<a href="%s">\n  %s\n</a>\n' % (link, img(a + "cards/%s.svg" % p["id"], "%s - %s" % (p["name"], p["tagline"][lang]))))
        if p.get("stats"):
            out.append(img(a + "stats/%s.svg" % p["id"], "%s key facts" % p["name"]) + "\n")
        out.append(p["summary"][lang] + "\n")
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
    out.append(center("header-live.svg", L["live"]))
    out.append(center("../generated/%s/stats.svg" % lang, L["live"]))
    out.append(center("../generated/snake.svg", "contribution snake"))
    out.append(center("header-dev.svg", L["dev"]))
    dev = [p for p in d["projects"] if p["section"] == "development"]
    out.append(grid(dev, lang, a))
    out.append(center("header-roadmap.svg", L["road"]))
    road = [p for p in d["projects"] if p["section"] == "roadmap"]
    out.append(grid(road, lang, a))
    out.append("[%s](roadmap/README%s.md)\n" % (L["index"], sfx(lang)))
    out.append(center("header-universe.svg", L["universe"]))
    out.append(center("orbit.svg", L["universe"]))
    out.append(center("header-stack.svg", L["stack"]))
    out.append(center("stack-map.svg", L["stack"]))
    out.append(center("footer.svg", d["footer"][lang]))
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


def brief(p, lang):
    L = LBL[lang]
    s = sfx(lang)
    other = "README.md" if lang == "es" else "README.es.md"
    other_name = "English" if lang == "es" else "Español"
    first = "[English](README.md) · Español" if lang == "es" else "English · [Español](README.es.md)"
    badge = L[p["status"]]
    lines = ["# %s" % p["name"], "", first, "", "> %s" % L["note"], "", "| | |", "| --- | --- |",
             "| %s | %s |" % (L["status"], badge), "| %s | %s |" % (L["stack_l"], " · ".join(tr(c, lang) for c in p["chips"])),
             "| %s | %s |" % (L["proves"], " · ".join(tr(c, lang) for c in p["proves"])), "", p["summary"][lang], "", "## %s" % L["scope"], ""]
    lines += ["- %s" % x for x in p["scope"][lang]]
    lines += ["", "## %s" % L["done"], ""]
    lines += ["- %s" % x for x in p["done"][lang]]
    lines += ["", "[%s](../../README%s.md)" % (L["back"], s), ""]
    return "\n".join(lines)


def roadmap_index(d, lang):
    L = LBL[lang]
    s = sfx(lang)
    first = "[English](README.md) · Español" if lang == "es" else "English · [Español](README.es.md)"
    lines = ["# %s" % L["index"], "", first, "", L["idx_intro"], "",
             "| %s | %s | %s | %s |" % (L["col_project"], L["col_stack"], L["col_proves"], L["col_status"]), "| --- | --- | --- | --- |"]
    for p in d["projects"]:
        if p["section"] == "featured":
            continue
        lines.append("| [%s](%s/README%s.md) | %s | %s | %s |" % (p["name"], p["id"], s, " · ".join(tr(c, lang) for c in p["chips"]), " · ".join(tr(c, lang) for c in p["proves"]), L[p["status"]]))
    lines += ["", "[%s](../README%s.md)" % (L["back"], s), ""]
    return "\n".join(lines)
