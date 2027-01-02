"""The animated entrance from the README to the interactive site."""
from svgkit import C, svg, t
from versions import version

URL = "https://oalexprogramero.github.io/OAlexProgramerO/"
CSS = """
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-out infinite}
.btn{animation:btn 2.4s ease-in-out infinite}
@keyframes pulse{from{transform:scale(.7);opacity:.9}to{transform:scale(1.5);opacity:0}}
@keyframes btn{50%{filter:drop-shadow(0 0 16px #22d3ee)}}
"""
PLANETS = [("PQRS Flow", "pqrs-flow", C["sky"], 120, 11), ("WiFi Predictor", "wifi-tunja-smart-predictor", C["violet"], 175, 17), ("Sentinel SOC", "sentinel-soc", C["amber"], 230, 23)]


def portal():
    cx, cy = 870, 230
    b = ""
    for i in range(90):
        b += '<circle class="pulse" style="animation-delay:-%.1fs" cx="%d" cy="%d" r="1.6" fill="#fff"/>' % ((i * 7) % 24 / 10, (i * 137) % 1180 + 10, (i * 89) % 440 + 10)
    for r in (34, 50):
        b += '<circle class="pulse" cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="2"/>' % (cx, cy, r, C["violet"])
    b += '<circle cx="%d" cy="%d" r="30" fill="#a855f7"/>' % (cx, cy)
    for i, (name, slug, color, rx, seconds) in enumerate(PLANETS):
        ry = rx * 0.48
        orbit = "M%d %d a%d %d 0 1 1 %d 0 a%d %d 0 1 1 -%d 0" % (cx - rx, cy, rx, ry, 2 * rx, rx, ry, 2 * rx)
        b += '<path d="%s" fill="none" stroke="%s" stroke-opacity=".35" stroke-width="1.5"/>' % (orbit, color)
        b += '<g><circle r="16" fill="%s"/><ellipse rx="27" ry="8" fill="none" stroke="%s" stroke-width="2" transform="rotate(-18)"/>' % (color, color)
        b += t(0, 38, name, 17, C["text"], 700, "middle")
        b += '<animateMotion dur="%ds" begin="-%ds" repeatCount="indefinite" path="%s"/></g>' % (seconds, i * 7, orbit)
        b += '<circle cx="64" cy="%d" r="6" fill="%s"/>' % (248 + i * 34, color)
        b += t(82, 254 + i * 34, "%s  %s" % (name, version(slug)), 19, C["text"], 600, mono=True)
    b += t(56, 100, "Mission Control", 58, C["text"], 800, disp=True)
    b += t(58, 148, "Explore my systems in 3D and try the WiFi model", 22, C["muted"])
    b += '<g class="btn"><rect x="56" y="362" width="400" height="60" rx="30" fill="#0c0722" stroke="%s" stroke-width="3"/>%s</g>' % (C["sky"], t(256, 400, "ENTER MISSION CONTROL  →", 22, C["sky"], 800, "middle"))
    return svg(1200, 460, b, "Enter Mission Control: interactive 3D portfolio", css=CSS)


def build(write):
    write("assets/en/epic/portal.svg", portal())


def section():
    return '<p align="center"><a href="%s"><img src="assets/en/epic/portal.svg" alt="Enter Mission Control, the interactive 3D portfolio" width="100%%"></a></p>\n\n' % URL
