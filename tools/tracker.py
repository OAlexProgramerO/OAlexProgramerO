import graphics
from versions import version
from svgkit import C, svg, t

ROWS = [
    ("PQRS Flow", version("pqrs-flow"), "Complete", "sky", "Citizen request portal, public tracking and staff panel",
     [("Public portal", 1), ("Case tracking", 1), ("Admin panel", 1), ("Email delivery", 1), ("Backups", 1)]),
    ("WiFi Tunja Smart Predictor", version("wifi-tunja-smart-predictor"), "Stable release", "sky", "WiFi demand forecasting on synthetic data, API and dashboard",
     [("Data pipeline", 1), ("ML models", 1), ("FastAPI", 1), ("Dashboard", 1), ("Governance", 1)]),
    ("sentinel-soc", version("sentinel-soc"), "In development", "amber", "Defensive SOC backend: asset registry with an audit trail",
     [("Asset registry", 1), ("Audit trail", 1), ("Event ingestion", 0), ("Detection rules", 0), ("Alerts and cases", 0)]),
    ("retail-pulse", "", "No public repo yet", "violet", "Retail operations and sales insights on PHP 8 and Laravel",
     [("Products", 0), ("Inventory", 0), ("Sales", 0), ("Dashboard", 0), ("Roles", 0)]),
]

CSS = """
.in{animation:in .9s cubic-bezier(.22,1,.36,1) both}
.sh{animation:sh 4.8s cubic-bezier(.45,0,.55,1) infinite}
.nx{stroke-dasharray:6 8;animation:nx 1.6s linear infinite}
@keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:translateY(0)}}
@keyframes sh{0%{transform:translateX(-160px)}70%,100%{transform:translateX(1180px)}}
@keyframes nx{to{stroke-dashoffset:-28}}
"""


def repo_tracker():
    w, row = 1200, 158
    h = row * len(ROWS) + 8
    body, defs = "", '<linearGradient id="shine"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
    for i, (name, version, status, key, offer, parts) in enumerate(ROWS):
        y, color = 8 + i * row, C[key]
        g = '<rect x="2" y="%d" width="1196" height="142" rx="18" fill="url(#cg)" stroke="%s" stroke-width="2"/>' % (y, C["line"])
        g += t(34, y + 44, name, 28, C["text"], 800)
        g += t(34, y + 74, offer, 18, C["muted"])
        g += t(1166, y + 44, (version + "  " if version else "") + status, 20, color, 700, "end")
        done = ""
        for j, (label, ok) in enumerate(parts):
            x = 34 + j * 228
            if ok:
                g += '<rect x="%d" y="%d" width="216" height="10" rx="5" fill="%s"/>' % (x, y + 94, color)
                done += '<rect x="%d" y="%d" width="216" height="10" rx="5"/>' % (x, y + 94)
            else:
                g += '<rect class="nx" x="%d" y="%d" width="216" height="10" rx="5" fill="none" stroke="%s" stroke-width="1.5"/>' % (x, y + 94, color)
            g += t(x, y + 126, label, 16, C["text"] if ok else C["muted"], 600 if ok else 400)
        if done:
            defs += '<clipPath id="done%d">%s</clipPath>' % (i, done)
            g += '<g clip-path="url(#done%d)"><rect class="sh" style="animation-delay:%.1fs" x="0" y="%d" width="150" height="10" fill="url(#shine)"/></g>' % (i, i * .5, y + 94)
        body += '<g class="in" style="animation-delay:%.2fs">%s</g>' % (i * .14, g)
    return svg(w, h, body, "Repository progress: completed and pending modules", defs=defs, css=CSS)


def section():
    link = "[%s](https://github.com/OAlexProgramerO/%s)"
    rows = [
        (link % ("PQRS Flow", "pqrs-flow"), "Submit, track and manage citizen requests; roles, MFA, audit trail", "Complete, " + version("pqrs-flow")),
        (link % ("WiFi Tunja Smart Predictor", "wifi-tunja-smart-predictor"), "ML pipeline, FastAPI service, Streamlit dashboard, bilingual assistant", "Stable, " + version("wifi-tunja-smart-predictor")),
        (link % ("sentinel-soc", "sentinel-soc"), "Versioned REST API, asset registry and audit trail on PostgreSQL", "In development, " + version("sentinel-soc")),
        ("retail-pulse", "Planned retail operations app (PHP 8, Laravel)", "No public repository yet"),
    ]
    table = "| Repository | What it offers | Status |\n| --- | --- | --- |\n" + "".join("| %s | %s | %s |\n" % r for r in rows)
    return '<p align="center"><img src="assets/en/repo-tracker.svg" alt="Repository progress" width="100%">\n</p>\n\n' + table + "\n<sub>Versions sync automatically from Git tags every 3 hours.</sub>\n"
