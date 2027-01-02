"""Case study pages: animated architecture, release history and decisions."""
import json
from datetime import date
from pathlib import Path

from versions import version
from svgkit import C, svg, t

CSS = """
.in{animation:in .9s cubic-bezier(.22,1,.36,1) both}
.dr{stroke-dasharray:100;animation:dr 3.5s cubic-bezier(.45,0,.25,1) both}
.hl{animation:hl 4s ease-in-out infinite}
@keyframes in{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
@keyframes dr{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@keyframes hl{0%,100%{stroke-opacity:.35}50%{stroke-opacity:1}}
"""

RELEASES = json.loads((Path(__file__).parent / "releases.json").read_text())

CASES = {
    "pqrs-flow": {
        "name": "PQRS Flow", "color": C["sky"], "status": "Complete · " + version("pqrs-flow"),
        "pitch": "A portal where people file requests and track them, with a protected panel for staff.",
        "problem": "Requests scattered across email, paper forms and social media get lost, answered late or never answered.",
        "flow": [["Browser", "HTML, CSS, vanilla JS"], ["Express API", "routes and middleware"], ["Controllers", "HTTP and validation"], ["Services", "business rules"], ["Repositories", "SQL"], ["SQLite", "WAL, migrations"]],
        "decisions": [("No frontend framework or ORM", "Shows DOM, SQL and REST fundamentals directly"), ("SQLite with versioned migrations", "Zero configuration and a single portable file"), ("One validation module", "Browser and server apply the same rules"), ("Controller, Service, Repository", "Each layer can be tested on its own")],
        "security": ["`scrypt` password hashes and server-side sessions that store only the token hash", "`HttpOnly`, `SameSite=Strict` cookie, CSRF protection and rate limits", "TOTP multi-factor authentication with recovery codes", "A wrong email and an unknown case number look the same on lookup"],
        "quality": "Node test runner, Playwright browser smoke tests, axe accessibility checks, CI on Node 22 and 24.",
        "limits": ["Both staff roles can see and change every request", "Password recovery needs an administrator with server terminal access"],
    },
    "wifi-tunja-smart-predictor": {
        "name": "WiFi Tunja Smart Predictor", "color": C["violet"], "status": "Stable · " + version("wifi-tunja-smart-predictor"),
        "pitch": "Machine learning that estimates WiFi demand by place and hour, served through an API and a dashboard. All data is synthetic.",
        "problem": "Estimate whether demand will be high in the next hour, and how many connections to expect, without using information from the future.",
        "flow": [["Synthetic data", "generator"], ["Preparation", "past-only features"], ["Training", "chronological split"], ["Selection", "validation F1 and MAE"], ["FastAPI", "strict schemas"], ["Dashboard", "Streamlit"]],
        "decisions": [("Chronological split", "A random split would leak future behaviour into training"), ("Targets never used as inputs", "Prevents data leakage"), ("Five classifiers and two regressors", "The model is chosen by evidence, not by preference"), ("Request schemas reject extra fields", "Keeps the prediction contract strict")],
        "security": ["No personal identifiers or precise user location are requested", "Assistant queries use fixed allowlists and never run arbitrary code or SQL"],
        "quality": "Automated tests, CI, dependency auditing, diagnostics report and structured logs.",
        "limits": ["Every observation and outcome is synthetic, so metrics say nothing about real networks", "No durable audit retention or centralized log aggregation"],
    },
    "sentinel-soc": {
        "name": "Sentinel SOC", "color": C["amber"], "status": "In development · " + version("sentinel-soc"),
        "pitch": "The foundation of a defensive security operations backend: an asset registry with a tamper-resistant audit trail.",
        "problem": "Before a SOC can detect anything, it needs to know which assets exist and who changed them.",
        "flow": [["API client", "HTTP"], ["Spring Security", "deny by default"], ["Controllers", "DTO validation"], ["Services", "one transaction"], ["Repositories", "JDBC"], ["PostgreSQL", "Flyway schema"]],
        "decisions": [("Modular monolith", "One process and one database while the domain is small"), ("Change and audit row in one transaction", "A change cannot be saved without its record"), ("Identity provided by an upstream adapter", "The core stays independent of any provider"), ("RFC 9457 Problem Details", "Predictable errors that do not leak internals")],
        "security": ["Deny by default, with admin, analyst and auditor roles", "The runtime database role cannot update, delete or truncate audit rows, verified by integration tests"],
        "quality": "Integration tests against PostgreSQL, request correlation tests and CI workflows.",
        "limits": ["No identity provider or sign-in flow is configured", "Event ingestion, detection rules, alerts and incidents are not implemented"],
    },
}


def architecture(c):
    color, flow = c["color"], c["flow"]
    b = t(600, 40, "How a request travels" if c["name"] != "WiFi Tunja Smart Predictor" else "From data to prediction", 24, C["text"], 800, "middle", disp=True)
    xs = [130, 600, 1070]
    pos = [(xs[0], 120), (xs[1], 120), (xs[2], 120), (xs[2], 270), (xs[1], 270), (xs[0], 270)]
    path = "M130 120 H1070 V270 H130"
    b += '<path d="%s" fill="none" stroke="%s" stroke-opacity=".3" stroke-width="3"/>' % (path, color)
    b += '<path class="dr" pathLength="100" d="%s" fill="none" stroke="%s" stroke-width="3"/>' % (path, color)
    for k in range(3):
        b += '<circle r="7" fill="#fff"><animateMotion dur="6s" begin="%ds" repeatCount="indefinite" path="%s"/></circle>' % (k * 2, path)
    for i, ((x, y), (title, sub)) in enumerate(zip(pos, flow)):
        g = '<rect x="%d" y="%d" width="230" height="84" rx="16" fill="#0c0722"/>' % (x - 115, y - 42)
        g += '<rect class="hl" style="animation-delay:%.1fs" x="%d" y="%d" width="230" height="84" rx="16" fill="none" stroke="%s" stroke-width="2"/>' % (i * .6, x - 115, y - 42, color)
        g += t(x, y - 4, title, 23, C["text"], 800, "middle") + t(x, y + 24, sub, 15, C["muted"], 400, "middle", mono=True)
        b += '<g class="in" style="animation-delay:%.2fs">%s</g>' % (i * .25, g)
    return svg(1200, 340, b, c["name"] + " architecture: " + ", ".join(f[0] for f in flow), css=CSS)


def history(slug, c):
    data, color = RELEASES[slug], c["color"]
    days = [date.fromisoformat(d) for _, d in data["tags"]]
    span = max((days[-1] - days[0]).days, 1)
    n = len(days)
    pts = [(70 + 1060 * (d - days[0]).days / span, 260 - 180 * (i + 1) / n) for i, d in enumerate(days)]
    line = "M%.0f %.0f " % pts[0] + " ".join("L%.0f %.0f" % p for p in pts[1:])
    b = t(70, 44, "%d releases · %d commits" % (n, data["commits"]), 28, C["text"], 800, disp=True)
    for y in (80, 140, 200, 260):
        b += '<path d="M70 %d H1130" stroke="%s" stroke-opacity=".5"/>' % (y, C["line"])
    b += '<path d="%s L1130 260 L70 260 Z" fill="%s" fill-opacity=".12"/>' % (line, color)
    b += '<path class="dr" pathLength="100" d="%s" fill="none" stroke="%s" stroke-width="4" stroke-linejoin="round"/>' % (line, color)
    for i, (x, y) in enumerate(pts):
        b += '<circle class="in" style="animation-delay:%.2fs" cx="%.0f" cy="%.0f" r="4" fill="#fff"/>' % (3.2 * i / n, x, y)
    b += t(70, 292, "%s · %s" % (data["tags"][0][0], days[0].strftime("%b %d, %Y")), 17, C["muted"], mono=True)
    b += t(1130, 292, "%s · %s" % (data["tags"][-1][0], days[-1].strftime("%b %d, %Y")), 17, color, 700, "end", mono=True)
    return svg(1200, 312, b, "%s release history: %d releases" % (c["name"], n), css=CSS)


def page(slug, c):
    img = lambda f, alt: '<img src="../assets/en/cases/%s-%s.svg" alt="%s" width="100%%">' % (slug, f, alt)
    bullets = lambda xs: "\n".join("- " + x for x in xs)
    rows = "\n".join("| %s | %s |" % r for r in c["decisions"])
    note = "\n\nGit tags show the package version (1.0.0) that the V10.0.0 milestone publishes." if slug.startswith("wifi") else ""
    return "\n\n".join([
        "[← Back to profile](../README.md)",
        "# " + c["name"], "**%s**\n\n%s" % (c["status"], c["pitch"]),
        "[View the repository →](https://github.com/OAlexProgramerO/%s)" % slug,
        "## The problem\n\n" + c["problem"], "## Architecture\n\n" + img("architecture", c["name"] + " architecture"),
        "## Key decisions\n\n| Decision | Why |\n| --- | --- |\n" + rows,
        "## Security\n\n" + bullets(c["security"]), "## Quality\n\n" + c["quality"],
        "## Release history\n\n" + img("history", c["name"] + " release history") + note,
        "## Known limits\n\n" + bullets(c["limits"]),
    ]) + "\n"


def build(write):
    for slug, c in CASES.items():
        write("assets/en/cases/%s-architecture.svg" % slug, architecture(c))
        write("assets/en/cases/%s-history.svg" % slug, history(slug, c))
        write("cases/%s.md" % slug, page(slug, c))


def section():
    links = " &nbsp;·&nbsp; ".join('<a href="cases/%s.md"><b>%s</b></a>' % (s, c["name"]) for s, c in CASES.items())
    return '<h3 align="center">Read the case studies</h3>\n<p align="center">%s</p>\n\n' % links
