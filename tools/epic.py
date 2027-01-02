from versions import version
from svgkit import C, svg, t

CSS = """
.au{animation:au 11s ease-in-out infinite alternate}
.bm{stroke-dasharray:14 86;animation:bm 5s linear infinite}
.fy{animation:fy 5s ease-in-out infinite}
.br{transform-box:fill-box;transform-origin:50% 100%;animation:br 3.2s cubic-bezier(.45,0,.55,1) infinite alternate}
.rd{transform-box:view-box;transform-origin:200px 150px;animation:rd 4s linear infinite}
.pg{animation:pg 3s ease-in-out infinite}
@keyframes au{from{transform:translate(-40px,-10px)}to{transform:translate(50px,30px)}}
@keyframes bm{to{stroke-dashoffset:-100}}
@keyframes fy{50%{transform:translateY(-8px)}}
@keyframes br{from{transform:scaleY(.45)}to{transform:scaleY(1)}}
@keyframes rd{to{transform:rotate(360deg)}}
@keyframes pg{0%,100%{opacity:.35}50%{opacity:1}}
"""

GLOW = '<filter id="soft" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="34"/></filter>'


def flow_gradient(a, b):
    return ('<linearGradient id="flow" gradientUnits="userSpaceOnUse" x1="0" x2="400" spreadMethod="reflect">'
            '<stop offset="0" stop-color="%s"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="%s"/>'
            '<animate attributeName="x1" values="0;800" dur="6s" repeatCount="indefinite"/>'
            '<animate attributeName="x2" values="400;1200" dur="6s" repeatCount="indefinite"/></linearGradient>') % (a, b)


def art_tickets(c):
    g = ""
    for i, (label, col) in enumerate((("Request received", C["sky"]), ("Assigned to staff", C["violet"]), ("Answered", C["green"]))):
        y = 78 + i * 56
        g += '<g class="fy" style="animation-delay:%.1fs"><rect x="%d" y="%d" width="270" height="44" rx="10" fill="#0c0722" stroke="%s"/>' % (i * .6, 46 + i * 20, y, col)
        g += '<circle class="pg" style="animation-delay:%.1fs" cx="%d" cy="%d" r="7" fill="%s"/>' % (i * .7, 68 + i * 20, y + 22, col)
        g += t(86 + i * 20, y + 28, label, 17, C["text"], 600) + "</g>"
    return g


def art_bars(c):
    g = ""
    for i, h in enumerate((60, 92, 74, 128, 104, 150, 118, 162)):
        g += '<rect class="br" style="animation-delay:-%.2fs" x="%d" y="%d" width="28" height="%d" rx="6" fill="%s" fill-opacity=".85"/>' % (i * .45, 48 + i * 39, 230 - h, h, c)
    line = "M62 176 L101 150 L140 162 L179 112 L218 132 L257 94 L296 110 L335 72"
    g += '<path d="%s" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>' % line
    g += '<circle r="7" fill="#fff"><animateMotion dur="4s" repeatCount="indefinite" path="%s"/></circle>' % line
    return g


def art_radar(c):
    g = "".join('<circle cx="200" cy="150" r="%d" fill="none" stroke="%s" stroke-opacity=".4"/>' % (r, c) for r in (30, 56, 82))
    g += '<g class="rd"><path d="M200 150 L200 68 A82 82 0 0 1 271 109 Z" fill="%s" fill-opacity=".3"/></g>' % c
    for i, (x, y) in enumerate(((236, 112), (160, 176), (182, 92), (250, 180))):
        g += '<circle class="pg" style="animation-delay:%.1fs" cx="%d" cy="%d" r="6" fill="%s"/>' % (i * .8, x, y, c)
    return g


CARDS = [
    ("pqrs-flow", "PQRS Flow", version("pqrs-flow") + " · Complete", C["sky"], C["violet"], art_tickets, ("Citizen requests, tracking,", "roles, MFA and audit trail")),
    ("wifi-tunja-smart-predictor", "WiFi Predictor", version("wifi-tunja-smart-predictor") + " · Stable", C["violet"], C["sky"], art_bars, ("Demand forecasting with", "FastAPI and a dashboard")),
    ("sentinel-soc", "Sentinel SOC", version("sentinel-soc") + " · Building", C["amber"], C["rose"], art_radar, ("Asset registry and audit", "trail for a defensive SOC")),
]


def card(name, status, a, b, art, lines):
    body = '<circle class="au" cx="110" cy="80" r="110" fill="%s" fill-opacity=".32" filter="url(#soft)"/>' % a
    body += '<circle class="au" style="animation-delay:-6s" cx="310" cy="330" r="100" fill="%s" fill-opacity=".25" filter="url(#soft)"/>' % b
    body += art(a)
    body += t(200, 302, name, 36, "url(#flow)", 800, "middle", disp=True)
    body += t(200, 336, status, 19, a, 700, "middle", mono=True)
    for i, line in enumerate(lines):
        body += t(200, 374 + i * 27, line, 20, C["muted"], 400, "middle")
    body += t(200, 440, "Open repository →", 18, C["text"], 700, "middle", extra='class="pg"')
    rect = '<rect x="3" y="3" width="394" height="464" rx="20" fill="none" stroke="%s" pathLength="100" '
    body += (rect % C["line"]) + 'stroke-width="2"/>' + (rect % a) + 'class="bm" stroke-width="4" stroke-linecap="round"/>'
    return svg(400, 470, body, "%s, %s" % (name, status), defs=GLOW + flow_gradient(a, b), css=CSS)


def pipeline():
    steps = ("Problem", "Data model", "API", "Interface", "Tests", "Deploy")
    body = ""
    path = "M110 90 H1090"
    body += '<path class="fl" d="%s" stroke="%s" stroke-width="3" fill="none"/>' % (path, C["violet"])
    for k in range(4):
        body += '<circle r="7" fill="#fff"><animateMotion dur="6s" begin="-%.1fs" repeatCount="indefinite" path="%s"/></circle>' % (k * 1.5, path)
    for i, label in enumerate(steps):
        x = 110 + i * 196
        body += '<circle cx="%d" cy="90" r="34" fill="#0c0722" stroke="%s" stroke-width="3"/>' % (x, C["sky"])
        body += '<circle class="pg" style="animation-delay:%.1fs" cx="%d" cy="90" r="14" fill="%s"/>' % (i * .4, x, C["sky"])
        body += t(x, 162, label, 22, C["text"], 700, "middle")
    body += t(600, 36, "How I build a system, end to end", 24, C["muted"], 600, "middle")
    return svg(1200, 188, body, "Build pipeline from problem to deployment", css=CSS)


def build(write):
    for slug, *rest in CARDS:
        write("assets/en/epic/%s.svg" % slug, card(*rest))
    write("assets/en/epic/pipeline.svg", pipeline())


def section():
    cells = "".join('<a href="https://github.com/OAlexProgramerO/%s"><img src="assets/en/epic/%s.svg" alt="%s: %s. %s %s" width="32%%"></a>\n' % (s, s, n, st, l[0], l[1])
                    for s, n, st, _, _, _, l in CARDS)
    return '<p align="center"><picture><source media="(max-width: 600px)" srcset="assets/en/epic/system-map-mobile.svg"><img src="assets/en/epic/system-map.svg" alt="System map: PQRS Flow complete, WiFi Predictor stable, Sentinel SOC in development" width="100%%"></picture></p>\n\n<p align="center">\n%s</p>\n\n<p align="center"><img src="assets/en/epic/pipeline.svg" alt="Build pipeline: problem, data model, API, interface, tests, deploy" width="100%%"></p>\n\n' % cells
