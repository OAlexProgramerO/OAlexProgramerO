"""A detailed, animated explanation for every project in portfolio.json."""
import iconkit
from cases import CASES
from svgkit import C, svg, t

CSS = """
.ch{animation:ch .8s cubic-bezier(.22,1,.36,1) both}
.ring{transform-box:fill-box;transform-origin:center;animation:ring 2.8s ease-out infinite}
@keyframes ch{from{opacity:0;transform:translateX(-24px)}to{opacity:1;transform:translateX(0)}}
@keyframes ring{from{transform:scale(.6);opacity:1}to{transform:scale(1.7);opacity:0}}
"""
LOOK = {"complete": (C["sky"], "COMPLETE"), "building": (C["amber"], "IN DEVELOPMENT"), "planned": (C["violet"], "PLANNED")}


def plate(p, number):
    color, label = LOOK[p["status"]]
    b = '<circle class="ring" cx="62" cy="62" r="30" fill="none" stroke="%s" stroke-width="2"/>' % color
    b += '<circle cx="62" cy="62" r="30" fill="#0c0722" stroke="%s" stroke-width="3"/>' % color
    b += t(62, 70, "%02d" % number, 22, color, 800, "middle", mono=True)
    b += t(118, 60, p["name"], 36, C["text"], 800, disp=True)
    b += t(118, 94, p["tagline"]["en"], 19, C["muted"])
    b += t(1166, 58, " ".join(x for x in (label, p.get("version", "")) if x), 18, color, 700, "end", mono=True)
    slot = 1132 // max(len(p["chips"]), 1)
    for i, name in enumerate(p["chips"]):
        x = 34 + i * slot
        g = '<rect x="%d" y="122" width="%d" height="48" rx="12" fill="#0c0722" stroke="%s" stroke-opacity=".6"/>' % (x, slot - 12, color)
        g += iconkit.icon(name, x + 16, 135, 22) + t(x + 48, 152, name, 18, C["text"], 600)
        b += '<g class="ch" style="animation-delay:%.2fs">%s</g>' % (.3 + i * .15, g)
    return svg(1200, 190, b, "%s: %s" % (p["name"], label.lower()), css=CSS)


def bullets(items):
    return "\n".join("- " + x for x in items)


def text_for(p):
    out = [p["summary"]["en"]]
    c = CASES.get(p["id"])
    if c:
        out += ["**Problem.** " + c["problem"], "**How it works.** " + " → ".join("%s (%s)" % tuple(f) for f in c["flow"]) + ".",
                "**Technical decisions**\n\n" + bullets("%s: %s." % d for d in c["decisions"]),
                "**Security**\n\n" + bullets(c["security"]), "**Quality.** " + c["quality"],
                "**Current limits**\n\n" + bullets(c["limits"]),
                "[Full case study](cases/%s.md) · [Repository](https://github.com/OAlexProgramerO/%s)" % (p["id"], p["id"])]
    else:
        title = "Target scope (not all of it is built)" if p["status"] == "building" else "Planned scope (not built yet)"
        out.append("**%s**\n\n%s" % (title, bullets(p["scope"]["en"])))
        if p.get("proves"):
            out.append("**Skills it is meant to show:** " + ", ".join(p["proves"]) + ".")
        if p.get("repo"):
            out.append("[Repository](%s)" % p["repo"])
    return "\n\n".join(out)


def build(write, projects):
    for n, p in enumerate(projects, 1):
        write("assets/en/detail/%s.svg" % p["id"], plate(p, n))


def section(projects):
    out = ["## Every project, in detail\n"]
    for p in projects:
        label = LOOK[p["status"]][1].lower()
        out.append('<img src="assets/en/detail/%s.svg" alt="%s, %s" width="100%%">\n\n<details>\n<summary><b>Read about %s</b></summary>\n\n%s\n\n</details>\n'
                   % (p["id"], p["name"], label, p["name"], text_for(p)))
    return "\n".join(out) + "\n"
