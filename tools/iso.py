"""Isometric system map: each tower is a repository, each slab a real layer."""
import random

from versions import version
from svgkit import C, svg, t

W, H = 1200, 660
BW, BD, BH, GAP = 156, 78, 40, 12

TOWERS = [
    (160, "PQRS Flow", version("pqrs-flow") + " · complete", C["sky"], [("Database", 1), ("Business rules", 1), ("Web portal", 1), ("Admin panel", 1), ("Email and backups", 1)]),
    (525, "WiFi Predictor", version("wifi-tunja-smart-predictor") + " · stable", C["violet"], [("Synthetic data", 1), ("Data pipeline", 1), ("ML models", 1), ("FastAPI", 1), ("Dashboard", 1), ("Governance", 1)]),
    (890, "Sentinel SOC", version("sentinel-soc") + " · building", C["amber"], [("PostgreSQL", 1), ("Asset registry", 1), ("Audit trail", 1), ("Event ingestion", 0), ("Detection rules", 0), ("Alerts and cases", 0)]),
]

CSS = """
.drop{animation:drop 1s cubic-bezier(.2,1.3,.4,1) both}
.hover{animation:hover 6s ease-in-out infinite}
.ghost{stroke-dasharray:7 7;animation:ghost 1.4s linear infinite}
.tw{animation:tw 3s ease-in-out infinite}
.scan{animation:scan 7s cubic-bezier(.45,0,.55,1) infinite}
@keyframes drop{from{opacity:0;transform:translateY(-90px)}to{opacity:1;transform:translateY(0)}}
@keyframes hover{50%{transform:translateY(-7px)}}
@keyframes ghost{to{stroke-dashoffset:-28}}
@keyframes tw{0%,100%{opacity:.2}50%{opacity:.9}}
@keyframes scan{0%{transform:translateY(0);opacity:0}15%,85%{opacity:.8}100%{transform:translateY(-330px);opacity:0}}
"""


def pts(*p):
    return " ".join("%.1f,%.1f" % q for q in p)


def slab(x, y, color, solid):
    """Isometric box whose top face is centred on (x, y)."""
    top = pts((x, y - BD / 2), (x + BW / 2, y), (x, y + BD / 2), (x - BW / 2, y))
    left = pts((x - BW / 2, y), (x, y + BD / 2), (x, y + BD / 2 + BH), (x - BW / 2, y + BH))
    right = pts((x + BW / 2, y), (x, y + BD / 2), (x, y + BD / 2 + BH), (x + BW / 2, y + BH))
    if not solid:
        return "".join('<polygon class="ghost" points="%s" fill="#0c0722" fill-opacity=".5" stroke="%s" stroke-width="1.5"/>' % (p, color) for p in (left, right, top))
    out = ""
    for p, shade in ((left, ".45"), (right, ".25"), (top, ".9")):
        out += '<polygon points="%s" fill="#0c0722"/><polygon points="%s" fill="%s" fill-opacity="%s" stroke="%s" stroke-width="1.2"/>' % (p, p, color, shade, color)
    return out


def system_map():
    rng = random.Random(11)
    b = ""
    for _ in range(70):
        b += '<circle class="tw" style="animation-delay:-%.1fs" cx="%d" cy="%d" r="%.1f" fill="#fff"/>' % (rng.random() * 3, rng.randint(10, 1190), rng.randint(10, 420), rng.choice((1, 1.4, 2)))
    for k in range(-8, 17):
        b += '<path d="M%d 400 l520 260 M%d 400 l-520 260" stroke="%s" stroke-opacity=".22" fill="none"/>' % (k * 120, k * 120, C["violet"])
    b += t(600, 52, "Three systems, layer by layer", 34, C["text"], 800, "middle", disp=True)
    b += t(600, 84, "solid = built   ·   wireframe = planned", 17, C["muted"], 400, "middle", mono=True)
    base = 462
    for i, (x, name, status, color, layers) in enumerate(TOWERS):
        b += '<ellipse cx="%d" cy="%d" rx="120" ry="44" fill="%s" fill-opacity=".14"/>' % (x, base + 62, color)
        g = ""
        for j, (label, solid) in enumerate(layers):
            y = base - j * (BH + GAP)
            side = 1
            edge = x + side * BW / 2
            lab = slab(x, y, color, solid)
            lab += '<path d="M%d %d h%d" stroke="%s" stroke-opacity=".6"/>' % (edge, y + 18, side * 20, color)
            lab += t(edge + side * 26, y + 23, label, 18, C["text"] if solid else C["muted"], 600, "start" if side == 1 else "end")
            g += '<g class="drop" style="animation-delay:%.2fs">%s</g>' % (i * .35 + j * .18, lab)
        b += '<g class="hover" style="animation-delay:-%.1fs">%s</g>' % (i * 1.7, g)
        b += '<g class="scan" style="animation-delay:-%.1fs"><path d="M%d %d l65 32 l65 -32" fill="none" stroke="#fff" stroke-width="2"/></g>' % (i * 2.3, x - 65, base + 30)
        b += t(x, 618, name, 24, C["text"], 800, "middle", disp=True)
        b += t(x, 644, status, 15, color, 700, "middle", mono=True)
    return svg(W, H, b, "Isometric map of three systems and their built and planned layers", css=CSS)


def system_map_mobile():
    """Same towers stacked vertically so labels stay readable on phones."""
    b = t(260, 40, "Layer by layer", 30, C["text"], 800, "middle", disp=True)
    b += t(260, 68, "solid = built · wireframe = planned", 15, C["muted"], 400, "middle", mono=True)
    for i, (_, name, status, color, layers) in enumerate(TOWERS):
        base = 410 + i * 420
        b += t(260, base - 292, name, 26, C["text"], 800, "middle", disp=True)
        b += t(260, base - 266, status, 16, color, 700, "middle", mono=True)
        g = ""
        for j, (label, solid) in enumerate(layers):
            y = base - j * (BH + GAP)
            lab = slab(160, y, color, solid) + t(245, y + 23, label, 22, C["text"] if solid else C["muted"], 600)
            g += '<g class="drop" style="animation-delay:%.2fs">%s</g>' % (j * .18, lab)
        b += '<g class="hover" style="animation-delay:-%.1fs">%s</g>' % (i * 1.7, g)
    return svg(520, 1320, b, "Layers of three systems, built and planned", css=CSS)
