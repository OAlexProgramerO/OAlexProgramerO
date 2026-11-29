import math
from svgkit import C, t, seq_keyframes


def _arc(cx, cy, r, a0=-135, a1=-45):
    x1 = cx + r * math.cos(math.radians(a0))
    y1 = cy + r * math.sin(math.radians(a0))
    x2 = cx + r * math.cos(math.radians(a1))
    y2 = cy + r * math.sin(math.radians(a1))
    return "M%.1f %.1f A%d %d 0 0 1 %.1f %.1f" % (x1, y1, r, r, x2, y2)


def tickets():
    css = ""
    for k in range(4):
        s = 6 + k * 21
        css += "@keyframes st%d{0%%,%d%%{fill:%s;stroke:%s}%d%%,90%%{fill:%s;stroke:%s}96%%,100%%{fill:%s;stroke:%s}}" % (
            k, s, C["panel"], C["step"], s + 4, C["teal"], C["teal"], C["panel"], C["step"]
        )
    css += "@keyframes prog{0%,6%{transform:scaleX(0)}70%,90%{transform:scaleX(1)}96%,100%{transform:scaleX(0)}}"
    css += ".stp{animation:st0 9s ease-in-out infinite}.pg{transform-box:fill-box;transform-origin:0 50%;animation:prog 9s ease-in-out infinite}"
    for k in range(4):
        css += ".s%d{animation-name:st%d}" % (k, k)
    b = '<g transform="translate(0,6)"><g class="f">'
    b += '<rect x="30" y="30" width="270" height="160" rx="16" fill="%s" stroke="%s" stroke-opacity=".55" stroke-width="2"/>' % (C["panel"], C["teal"])
    b += '<path d="M30 46 a16 16 0 0 1 16 -16 h238 a16 16 0 0 1 16 16 v22 h-270 z" fill="%s"/>' % C["panel2"]
    b += t(48, 56, "PQRS-2026-000001", 17, C["teal"], 700, mono=True)
    b += '<rect x="48" y="86" width="150" height="9" rx="4.5" fill="#3b1f78"/><rect x="48" y="104" width="210" height="9" rx="4.5" fill="#3b1f78"/>'
    b += '<rect x="48" y="122" width="120" height="9" rx="4.5" fill="#3b1f78"/>'
    b += '<line x1="62" y1="162" x2="268" y2="162" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % C["step"]
    b += '<line class="pg" x1="62" y1="162" x2="268" y2="162" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % C["teal"]
    for k in range(4):
        b += '<circle class="stp s%d" cx="%d" cy="162" r="11" fill="%s" stroke="%s" stroke-width="3" style="animation-duration:9s;animation-iteration-count:infinite"/>' % (
            k, 62 + k * 68.67, C["panel"], C["step"]
        )
    b += "</g></g>"
    b += '<g transform="translate(290,40)"><g class="f f2"><circle r="24" fill="%s" stroke="%s" stroke-width="2.5"/>' % (C["card0"], C["sky"])
    b += '<rect x="-9" y="-3" width="18" height="14" rx="3" fill="%s"/><path d="M-5 -3 v-5 a5 5 0 0 1 10 0 v5" fill="none" stroke="%s" stroke-width="2.5"/></g></g>' % (C["sky"], C["sky"])
    b += '<g transform="translate(46,212)"><g class="f f3"><circle r="11" fill="none" stroke="%s" stroke-width="3"/><line x1="8" y1="8" x2="18" y2="18" stroke="%s" stroke-width="3" stroke-linecap="round"/></g></g>' % (C["amber"], C["amber"])
    return b, css, ""


def wifi():
    cx, cy = 170, 104
    b = '<g class="f">'
    b += '<rect x="%d" y="%d" width="76" height="28" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (cx - 38, cy, C["panel2"], C["teal"])
    b += '<circle cx="%d" cy="%d" r="3.5" fill="%s" class="bl"/><circle cx="%d" cy="%d" r="3.5" fill="%s"/>' % (cx - 18, cy + 14, C["green"], cx - 4, cy + 14, C["teal"])
    b += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (cx - 22, cy, cx - 28, cy - 16, C["teal"])
    b += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (cx + 22, cy, cx + 28, cy - 16, C["teal"])
    b += "</g>"
    for i, r in enumerate((30, 52, 74)):
        b += '<path class="p" d="%s" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" style="animation-delay:%.1fs"/>' % (_arc(cx, cy - 4, r), C["sky"], i * 0.45)
    for (x, y, d) in ((40, 110, 0), (300, 100, 0.6), (60, 150, 1.2), (290, 148, 1.8)):
        b += '<circle class="p" cx="%d" cy="%d" r="5" fill="%s" style="animation-delay:%.1fs"/>' % (x, y, C["green"], d)
    b += '<line x1="30" y1="214" x2="330" y2="214" stroke="%s" stroke-width="2"/>' % C["step"]
    b += '<line x1="30" y1="170" x2="330" y2="170" stroke="%s" stroke-width="1.5" stroke-dasharray="6 6"/>' % C["amber"]
    b += t(32, 162, "HIGH", 13, C["amber"], 700, mono=True)
    curve = "M30 204 C60 200 80 184 108 190 S150 160 180 172 S228 134 258 160 S300 168 330 150"
    b += '<path d="%s L330 214 L30 214 Z" fill="url(#area)"/>' % curve
    b += '<path class="dr" pathLength="1" d="%s" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>' % (curve, C["teal"])
    return b, "", ""


def radar():
    cx, cy = 180, 118
    b = ""
    for r in (100, 68, 36):
        b += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.5"/>' % (cx, cy, r, C["step"])
    b += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/><line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (cx - 100, cy, cx + 100, cy, C["step"], cx, cy - 100, cx, cy + 100, C["step"])
    ex = cx + 100 * math.cos(math.radians(-45))
    ey = cy + 100 * math.sin(math.radians(-45))
    b += '<g class="sw"><circle cx="%d" cy="%d" r="100" fill="none" stroke="none"/><path d="M%d %d L%d %d A100 100 0 0 0 %.1f %.1f Z" fill="url(#sweep)"/></g>' % (cx, cy, cx, cy, cx + 100, cy, ex, ey)
    b += '<path d="M%d %d L%d %d V%d C%d %d %d %d %d %d C%d %d %d %d %d %d V%d Z" fill="%s" stroke="%s" stroke-width="2.5"/>' % (
        cx, cy - 16, cx + 15, cy - 10, cy + 4, cx + 15, cy + 14, cx + 8, cy + 20, cx, cy + 24, cx - 8, cy + 20, cx - 15, cy + 14, cx - 15, cy + 4, cy - 10, C["card0"], C["teal"]
    )
    b += '<path d="M%d %d l5 6 l9 -11" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>' % (cx - 7, cy + 2, C["teal"])
    for (x, y, d, col) in ((246, 76, 0, C["rose"]), (118, 150, 1.1, C["amber"]), (228, 168, 2.1, C["rose"]), (140, 70, 3.0, C["amber"])):
        b += '<circle class="p" cx="%d" cy="%d" r="6" fill="%s" style="animation-delay:%.1fs"/>' % (x, y, col, d)
    return b, "", ""


def retail():
    base = 206
    heights = (60, 92, 74, 118, 98, 148)
    b = ""
    b += '<line x1="40" y1="%d" x2="330" y2="%d" stroke="%s" stroke-width="2"/>' % (base, base, C["step"])
    pts = []
    for i, h in enumerate(heights):
        x = 52 + i * 46
        col = C["amber"] if i == len(heights) - 1 else C["teal"]
        b += '<rect class="gr" x="%d" y="%d" width="28" height="%d" rx="5" fill="%s" fill-opacity=".85" style="animation-delay:%.1fs"/>' % (x, base - h, h, col, i * 0.25)
        pts.append((x + 14, base - h - 14))
    path = "M" + " L".join("%d %d" % p for p in pts)
    b += '<path class="dr" pathLength="1" d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (path, C["sky"])
    for p in pts:
        b += '<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (p[0], p[1], C["sky"])
    b += '<g transform="translate(70,50)"><g class="f"><path d="M-22 -8 h44 l-5 36 h-34 z" fill="%s" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/><path d="M-10 -8 v-6 a10 10 0 0 1 20 0 v6" fill="none" stroke="%s" stroke-width="2.5"/></g></g>' % (C["panel2"], C["teal"], C["teal"])
    b += '<g transform="translate(300,48)"><g class="f f2"><circle r="20" fill="%s" stroke="%s" stroke-width="2.5"/>%s</g></g>' % (C["card0"], C["amber"], t(0, 7, "$", 22, C["amber"], 700, "middle", True))
    return b, "", ""


def console():
    b = '<g class="f"><rect x="30" y="26" width="300" height="190" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (C["panel"], C["step"])
    b += '<path d="M30 42 a14 14 0 0 1 14 -14 h272 a14 14 0 0 1 14 14 v16 h-300 z" fill="%s"/>' % C["panel2"]
    for i, col in enumerate((C["rose"], C["amber"], C["green"])):
        b += '<circle cx="%d" cy="42" r="5" fill="%s"/>' % (50 + i * 16, col)
    b += '<rect x="42" y="72" width="62" height="130" rx="8" fill="#0b0620"/>'
    for i in range(4):
        b += '<rect x="52" y="%d" width="42" height="8" rx="4" fill="%s"/>' % (88 + i * 22, C["step"])
    cards = ((116, 72), (212, 72), (116, 140), (212, 140))
    for i, (x, y) in enumerate(cards):
        b += '<rect x="%d" y="%d" width="90" height="58" rx="8" fill="#0b0620" stroke="%s"/>' % (x, y, C["step"])
        b += '<rect class="gr" x="%d" y="%d" width="10" height="26" rx="3" fill="%s" style="animation-delay:%.1fs"/>' % (x + 12, y + 20, C["sky"], i * 0.3)
        b += '<rect class="gr" x="%d" y="%d" width="10" height="34" rx="3" fill="%s" style="animation-delay:%.1fs"/>' % (x + 30, y + 12, C["teal"], i * 0.3 + 0.2)
        b += '<rect class="gr" x="%d" y="%d" width="10" height="20" rx="3" fill="%s" style="animation-delay:%.1fs"/>' % (x + 48, y + 26, C["violet"], i * 0.3 + 0.4)
    b += "</g>"
    b += '<g class="p" style="animation-duration:4s"><rect x="206" y="66" width="102" height="70" rx="10" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="5 4"/></g>' % C["violet"]
    for (x, y) in ((206, 66), (308, 66), (206, 136), (308, 136)):
        b += '<rect x="%d" y="%d" width="8" height="8" fill="%s"/>' % (x - 4, y - 4, C["violet"])
    return b, "", ""


def vault():
    b = ""
    for i in range(3):
        y = 40 + i * 62
        b += '<g transform="translate(34,%d)"><g class="f" style="animation-delay:%.1fs"><rect width="86" height="48" rx="10" fill="%s" stroke="%s" stroke-width="2"/>%s</g></g>' % (
            y, -i * 1.3, C["panel"], C["green"], t(43, 32, "{ }", 22, C["green"], 700, "middle", True)
        )
        b += '<path class="fl" d="M124 %d C170 %d 200 %d 232 %d" stroke="%s" stroke-width="2.2" fill="none"/>' % (y + 24, y + 24, 118, 118, C["green"])
    b += '<g class="f f2"><path d="M236 70 v100 a52 18 0 0 0 104 0 v-100" fill="%s" stroke="%s" stroke-width="2.5"/><ellipse cx="288" cy="70" rx="52" ry="18" fill="%s" stroke="%s" stroke-width="2.5"/>' % (C["panel2"], C["green"], "#3a1a7a", C["green"])
    b += '<path d="M236 104 a52 18 0 0 0 104 0 M236 138 a52 18 0 0 0 104 0" fill="none" stroke="%s" stroke-width="2" stroke-opacity=".7"/>' % C["green"]
    b += '<path class="dr" pathLength="1" d="M252 124 l14 -10 l12 6 l14 -16 l14 8" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>' % C["teal"]
    return b, "", ""


def warehouse():
    b = ""
    dims = ((26, 24), (264, 24), (26, 170), (264, 170))
    for i, (x, y) in enumerate(dims):
        cxm, cym = x + 35, y + 22
        b += '<path class="fl" d="M%d %d L180 120" stroke="%s" stroke-width="2.2" fill="none" style="animation-delay:%.1fs"/>' % (cxm, cym, C["sky"], -i * 0.3)
        b += '<rect x="%d" y="%d" width="70" height="44" rx="10" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, C["panel"], C["sky"])
        b += t(cxm, cym + 6, "dim", 15, C["sky"], 700, "middle", True)
    b += '<g class="p" style="animation-duration:3.4s"><rect x="132" y="92" width="96" height="56" rx="12" fill="%s" stroke="%s" stroke-width="2.5"/></g>' % (C["panel2"], C["teal"])
    b += t(180, 126, "fact", 18, C["teal"], 700, "middle", True)
    return b, "", ""


def terminal():
    css = ""
    lines = ("$ nmap -sV lab-net", "22/tcp  open  ssh", "80/tcp  open  http", "report.md written")
    b = '<g class="f"><rect x="24" y="26" width="312" height="190" rx="14" fill="#060314" stroke="%s" stroke-width="2"/>' % C["step"]
    b += '<path d="M24 42 a14 14 0 0 1 14 -14 h284 a14 14 0 0 1 14 14 v14 h-312 z" fill="%s"/>' % C["panel2"]
    for i, col in enumerate((C["rose"], C["amber"], C["green"])):
        b += '<circle cx="%d" cy="42" r="5" fill="%s"/>' % (44 + i * 16, col)
    for i, ln in enumerate(lines):
        css += seq_keyframes("ln%d" % i, 4 + i * 20)
        col = C["teal"] if i == 0 else (C["green"] if i < 3 else C["muted"])
        b += '<g style="animation:ln%d 9s infinite"><text x="42" y="%d" font-size="16" fill="%s" class="m">%s</text></g>' % (i, 88 + i * 30, col, lines[i].replace("&", "&amp;"))
    b += '<rect class="bl" x="42" y="%d" width="10" height="18" fill="%s"/>' % (88 + 4 * 30 - 14, C["teal"])
    b += "</g>"
    b += '<g transform="translate(318,36)"><g class="f f2"><circle r="22" fill="%s" stroke="%s" stroke-width="2.5"/><rect x="-9" y="-2" width="18" height="14" rx="3" fill="%s"/><path d="M-5 -2 v-5 a5 5 0 0 1 10 0 v5" fill="none" stroke="%s" stroke-width="2.5"/></g></g>' % (C["card0"], C["rose"], C["rose"], C["rose"])
    return b, css, ""


def network():
    b = ""
    hosts = ((50, 40), (310, 40), (50, 190), (310, 190), (180, 30))
    for i, (x, y) in enumerate(hosts):
        b += '<path class="fl" d="M%d %d L180 118" stroke="%s" stroke-width="2.2" fill="none" style="animation-delay:%.1fs"/>' % (x, y, C["sky"], -i * 0.25)
    for (x, y) in hosts:
        b += '<g transform="translate(%d,%d)"><g class="f f3"><rect x="-22" y="-14" width="44" height="28" rx="7" fill="%s" stroke="%s" stroke-width="2"/><circle cx="-10" cy="0" r="3" fill="%s"/></g></g>' % (x, y, C["panel"], C["sky"], C["green"])
    b += '<g class="p" style="animation-duration:3.4s"><circle cx="180" cy="118" r="30" fill="%s" stroke="%s" stroke-width="2.5"/></g>' % (C["panel2"], C["teal"])
    b += '<path d="M168 118 h24 M184 110 l8 8 l-8 8 M192 118" stroke="%s" stroke-width="2.5" fill="none" stroke-linecap="round"/>' % C["teal"]
    b += t(180, 172, "2001:db8::/32", 16, C["teal"], 700, "middle", True)
    return b, "", ""


def cloud():
    b = '<g class="f">'
    for (x, y, r) in ((130, 66, 28), (170, 50, 36), (214, 68, 26)):
        b += '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, C["panel2"])
    b += '<rect x="130" y="66" width="84" height="28" fill="%s"/>' % C["panel2"]
    b += '<path d="M104 94 a28 28 0 0 1 26 -28" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % C["sky"]
    b += "</g>"
    for i, x in enumerate((70, 160, 250)):
        b += '<path class="fl" d="M%d 128 L%d 104" stroke="%s" stroke-width="2.2" fill="none" style="animation-delay:%.1fs"/>' % (x + 20, 180 if i == 1 else (x + 40 if i == 2 else x + 20), C["teal"], -i * 0.3)
        b += '<rect x="%d" y="128" width="40" height="48" rx="8" fill="%s" stroke="%s" stroke-width="2"/>' % (x, C["panel"], C["teal"])
        for j in range(3):
            b += '<rect x="%d" y="%d" width="22" height="6" rx="3" fill="%s"/><circle cx="%d" cy="%d" r="2.5" fill="%s" class="p" style="animation-delay:%.1fs"/>' % (x + 7, 138 + j * 12, C["step"], x + 32, 141 + j * 12, C["green"], j * 0.4 + i * 0.2)
    b += '<line x1="60" y1="208" x2="300" y2="208" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % C["step"]
    for i, (x, label) in enumerate(((60, "build"), (180, "test"), (300, "ship"))):
        b += '<circle class="p" cx="%d" cy="208" r="9" fill="%s" style="animation-delay:%.1fs"/>' % (x, C["teal"], i * 0.7)
        b += t(x, 236, label, 14, C["muted"], 600, "middle", True)
    return b, "", ""


def chain():
    css = ""
    b = ""
    xs = (14, 126, 238)
    hashes = ("0x9f3a", "0x41c7", "0xd2e8")
    for i, x in enumerate(xs):
        css += seq_keyframes("bk%d" % i, 6 + i * 30, 6 + i * 30 + 26)
        b += '<g class="f" style="animation-delay:%.1fs"><rect x="%d" y="70" width="108" height="92" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (-i * 1.2, x, C["panel"], C["violet"])
        b += t(x + 54, 102, hashes[i], 17, C["violet"], 700, "middle", True)
        b += '<rect x="%d" y="116" width="68" height="7" rx="3.5" fill="%s"/><rect x="%d" y="132" width="48" height="7" rx="3.5" fill="%s"/>' % (x + 20, C["step"], x + 20, C["step"])
        b += '<rect x="%d" y="70" width="108" height="92" rx="14" fill="%s" fill-opacity=".18" style="animation:bk%d 8s infinite"/></g>' % (x, C["violet"], i)
        if i < 2:
            b += '<path class="fl" d="M%d 116 L%d 116" stroke="%s" stroke-width="3" fill="none"/>' % (x + 108, xs[i + 1], C["violet"])
    b += t(180, 204, "prev_hash → hash", 15, C["muted"], 600, "middle", True)
    return b, css, ""


def shield():
    css = ""
    b = '<g class="f"><path d="M110 26 L190 54 V122 C190 172 154 202 110 222 C66 202 30 172 30 122 V54 Z" fill="%s" stroke="%s" stroke-width="3"/>' % (C["panel"], C["teal"])
    b += '<path d="M110 52 L168 72 V122 C168 158 142 182 110 198 C78 182 52 158 52 122 V72 Z" fill="%s" fill-opacity=".5"/>' % C["panel2"]
    b += '<path class="dr" pathLength="1" d="M80 124 l22 24 l42 -50" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>' % C["teal"]
    for i, (lab, col) in enumerate((("ssh", C["green"]), ("perms", C["green"]), ("fw", C["amber"]), ("svc", C["green"]))):
        y = 58 + i * 38
        css += seq_keyframes("ck%d" % i, 8 + i * 18, 92)
        b += '<rect x="214" y="%d" width="120" height="28" rx="8" fill="%s" stroke="%s"/>' % (y, C["panel"], C["step"])
        b += t(228, y + 19, lab, 15, C["muted"], 600, mono=True)
        b += '<g style="animation:ck%d 8s infinite"><circle cx="318" cy="%d" r="7" fill="%s"/></g>' % (i, y + 14, col)
    return b, css, ""


SCENES = {
    "shield": shield,
    "tickets": tickets,
    "wifi": wifi,
    "radar": radar,
    "retail": retail,
    "console": console,
    "vault": vault,
    "warehouse": warehouse,
    "terminal": terminal,
    "network": network,
    "cloud": cloud,
    "chain": chain,
}
