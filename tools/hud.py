import math
import random
from xml.sax.saxutils import escape
import fontkit
import iconkit
from svgkit import C, svg, t, wrap_text, chips, chip_w, pill, dot_bg, corners, glow, seq_keyframes, STATUS_COLOR

TOKENS = ["{", "}", "</>", "01", "10", "=>", ";", "if", "0", "1", "&&", "[]", "fn", "git", "::", "++"]


def grid_floor(w, hy, h, cx, prefix, n=8, opacity=0.5, step=95):
    css = ""
    b = ""
    for i in range(-16, 17):
        b += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-opacity="%.2f" stroke-width="1.4"/>' % (cx + i * 13, hy, cx + i * step, h, C["teal"], opacity * 0.7)
    ys = [hy + (h - hy) * ((k / float(n)) ** 2) for k in range(n + 2)]
    for k in range(n + 1):
        dy = ys[k + 1] - ys[k]
        css += "@keyframes %sg%d{0%%{transform:translateY(0);opacity:.08}100%%{transform:translateY(%.1fpx);opacity:%.2f}}" % (prefix, k, dy, opacity)
        b += '<line x1="0" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1.6" style="animation:%sg%d 3.4s linear infinite"/>' % (ys[k], w, ys[k], C["teal"], prefix, k)
    b += '<line x1="0" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2" stroke-opacity=".9"/>' % (hy, w, hy, C["violet"])
    b += '<rect x="0" y="%d" width="%d" height="16" fill="url(#hz)"/>' % (hy, w)
    return b, css


HORIZON_DEFS = '<linearGradient id="hz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s" stop-opacity=".35"/><stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient>' % (C["violet"], C["violet"])
SUN_DEFS = (
    '<linearGradient id="sung" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbcfe8"/><stop offset=".45" stop-color="#e879f9"/><stop offset="1" stop-color="#7c3aed"/></linearGradient>'
)


def sun(cx, hy, r):
    b = '<circle cx="%d" cy="%d" r="%d" fill="url(#sunglow)"/>' % (cx, hy, r * 2.4)
    x0, y0, bw, bh = cx - r - 4, hy - r - 4, 2 * r + 8, r + 4
    b += '<clipPath id="sunclip"><rect x="%d" y="%d" width="%d" height="%d"/></clipPath>' % (x0, y0, bw, bh)
    b += '<mask id="sunmask" maskUnits="userSpaceOnUse" x="%d" y="%d" width="%d" height="%d"><rect x="%d" y="%d" width="%d" height="%d" fill="#fff"/>' % (x0, y0, bw, bh, x0, y0, bw, bh)
    for j in range(5):
        b += '<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="#000"/>' % (x0, hy - 12 - j * 15, bw, 9 - j * 1.4)
    b += "</mask>"
    b += '<g clip-path="url(#sunclip)"><circle cx="%d" cy="%d" r="%d" fill="url(#sung)" mask="url(#sunmask)"/></g>' % (cx, hy, r)
    return b


def stars(rng, count, w, ymax):
    out = ""
    for i in range(count):
        x, y = rng.randint(10, w - 10), rng.randint(10, ymax)
        r = rng.choice((0.8, 1.1, 1.5, 1.9))
        out += '<circle class="p" cx="%d" cy="%d" r="%.1f" fill="#e9d5ff" style="animation-duration:%.1fs;animation-delay:-%.1fs"/>' % (x, y, r, rng.uniform(2.2, 5.5), rng.uniform(0, 4))
    return out


def rain(rng, xs, h):
    out = ""
    for x in xs:
        d = rng.uniform(9, 16)
        chars = "".join('<tspan x="%d" dy="19">%s</tspan>' % (x, escape(rng.choice(TOKENS))) for _ in range(13))
        out += '<g style="animation:rain %.1fs linear infinite;animation-delay:-%.1fs;opacity:%.2f"><text x="%d" y="-260" font-size="15" fill="%s" class="m">%s</text></g>' % (d, rng.uniform(0, d), rng.uniform(0.10, 0.22), x, C["teal"], chars)
    return out


RAIN_CSS = "@keyframes rain{from{transform:translateY(0)}to{transform:translateY(720px)}}"
GLITCH_CSS = (
    "@keyframes gl1{0%,88%,100%{transform:translate(0,0);opacity:0}90%{transform:translate(-6px,1px);opacity:.85}92%{transform:translate(5px,-2px);opacity:.85}94%{transform:translate(-3px,0);opacity:.7}96%{opacity:0}}"
    "@keyframes gl2{0%,88%,100%{transform:translate(0,0);opacity:0}90%{transform:translate(6px,-1px);opacity:.85}92%{transform:translate(-5px,2px);opacity:.85}94%{transform:translate(3px,0);opacity:.7}96%{opacity:0}}"
    ".g1{animation:gl1 7s infinite}.g2{animation:gl2 7s infinite}"
)


def typed_css(name, start, typing, end, n):
    return (
        "@keyframes %s{0%%{opacity:0;clip-path:inset(0 100%% 0 0)}%.1f%%{opacity:1;clip-path:inset(0 100%% 0 0);animation-timing-function:steps(%d,end)}"
        "%.1f%%{opacity:1;clip-path:inset(0 0 0 0)}%.1f%%{opacity:1;clip-path:inset(0 0 0 0)}%.1f%%{opacity:0;clip-path:inset(0 0 0 0)}100%%{opacity:0}}"
        % (name, start, max(n, 1), start + typing, end - 2, end)
    )


def banner(lang, d):
    rng = random.Random(7)
    w, h, hy = 1200, 440, 336
    css = RAIN_CSS + GLITCH_CSS
    css += "@keyframes spin{to{transform:rotate(360deg)}}.ring{transform-box:view-box;transform-origin:900px 250px;animation:spin 70s linear infinite}.cnt{transform-box:fill-box;transform-origin:center;animation:spin 70s linear infinite reverse}"
    css += "@keyframes shim{to{stroke-dashoffset:-1300}}.shim{stroke-dasharray:180 1120;animation:shim 6s linear infinite}"
    gfl, gcss = grid_floor(w, hy, h, 900, "b", 8, 0.5, 105)
    css += gcss
    b = '<rect width="%d" height="%d" rx="22" fill="url(#bg)"/>' % (w, h)
    b += stars(rng, 46, w, hy - 40)
    b += rain(rng, [rng.randint(560, 1170) for _ in range(12)] + [rng.randint(20, 120) for _ in range(3)], h)
    b += sun(900, hy, 118)
    b += gfl
    b += '<rect width="%d" height="%d" rx="22" fill="url(#scan)"/>' % (w, h)
    phrases = d["rotating"][lang]
    ring = '<g class="ring"><circle cx="900" cy="250" r="168" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="3 9" stroke-opacity=".7"/>' % C["violet"]
    labels = (("Python", C["sky"]), ("Java", C["amber"]), ("SQL", C["green"]), ("ML", C["violet"]), ("JS", C["amber"]), ("Sec", C["rose"]))
    for i, (label, col) in enumerate(labels):
        a = math.radians(i * 60 - 90)
        x, y = 900 + 168 * math.cos(a), 250 + 168 * math.sin(a)
        wd = chip_w(label, 15, 30)
        ring += '<g transform="translate(%.1f,%.1f)"><g class="cnt"><rect x="%d" y="-17" width="%d" height="34" rx="17" fill="%s" stroke="%s" stroke-width="2"/>%s</g></g>' % (
            x, y, -wd // 2, wd, C["card0"], col, t(0, 5, label, 15, col, 700, "middle", True)
        )
    ring += "</g>"
    b += ring
    b += t(64, 92, "~/portfolio $ whoami", 18, C["muted"], mono=True)
    b += '<rect class="bl" x="288" y="77" width="11" height="19" fill="%s"/>' % C["sky"]
    title = d["handle"]
    b += t(64, 176, title, 62, C["teal"], 800, extra='filter="url(#blur8)" opacity=".8"', disp=True)
    b += t(64, 176, title, 62, C["text"], 800, disp=True)
    b += t(64, 176, title, 62, C["sky"], 800, extra='class="g1" opacity="0"', disp=True)
    b += t(64, 176, title, 62, C["violet"], 800, extra='class="g2" opacity="0"', disp=True)
    b += t(64, 226, d["headline"], 30, "url(#ac)", 700)
    b += t(64, 266, d["tagline"], 20, C["muted"])
    lead = d["building"][lang]
    px = 64 + int(len(lead) * 11.6) + 20
    b += t(64, 314, lead, 21, C["muted"])
    n = len(phrases)
    slot = 100.0 / n
    for i, ph in enumerate(phrases):
        s = i * slot + 1
        css += typed_css("ty%d" % i, s, slot * 0.38, (i + 1) * slot - 1, len(ph) + 1)
        b += t(px, 314, ph + "_", 21, C["sky"], 700, extra='style="animation:ty%d %ds infinite;opacity:%d"' % (i, 5 * n, 1 if i == 0 else 0))
    b += corners(w, h, C["teal"], 16, 36)
    b += '<line x1="64" y1="%d" x2="1136" y2="%d" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (h - 24, h - 24, C["line"])
    b += '<line class="shim" x1="64" y1="%d" x2="1136" y2="%d" stroke="url(#ac)" stroke-width="3" stroke-linecap="round"/>' % (h - 24, h - 24)
    defs = glow("sunglow", C["violet"], 0.45) + SUN_DEFS + HORIZON_DEFS
    return svg(w, h, b, "%s - %s" % (d["handle"], d["headline"]), defs=defs, css=css)


def header(title, sub, color):
    xe = 88 + int(fontkit.width(title, 34)) + 30
    css = "@keyframes chev{0%,100%{opacity:.25}50%{opacity:1}}.cv{animation:chev 1.6s ease-in-out infinite}"
    b = ""
    defs = ('<linearGradient id="hg" gradientUnits="userSpaceOnUse" x1="0" x2="300" spreadMethod="reflect"><stop offset="0" stop-color="%s"/><stop offset=".5" stop-color="#ffffff"/><stop offset="1" stop-color="%s"/>'
            '<animate attributeName="x1" values="0;600" dur="5s" repeatCount="indefinite"/><animate attributeName="x2" values="300;900" dur="5s" repeatCount="indefinite"/></linearGradient>') % (color, color)
    for i in range(3):
        b += '<path class="cv" d="M%d 30 l9 11 l-9 11" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" style="animation-delay:%.1fs"/>' % (28 + i * 14, color, i * 0.25)
    b += t(88, 52, title, 34, "url(#hg)", 800, disp=True)
    b += t(88, 80, "// " + sub, 17, C["muted"], mono=True)
    b += '<path class="fl" d="M%d 40 H1150" stroke="%s" stroke-width="2.2" stroke-opacity=".7" fill="none"/>' % (xe, color)
    b += '<path d="M%d 40 h-12 l-8 -8 M1150 40 l8 8 h24" stroke="%s" stroke-width="2" fill="none" stroke-opacity=".5"/>' % (xe, color)
    b += '<rect class="p" x="1170" y="35" width="10" height="10" fill="%s"/>' % color
    b += '<circle r="5" fill="#fff"><animateMotion dur="3.5s" repeatCount="indefinite" path="M%d 40 H1150"/></circle>' % xe
    return svg(1200, 96, b, title, defs=defs, css=css)


def hex_pts(cx, cy, r):
    return " ".join("%.1f,%.1f" % (cx + r * math.cos(math.radians(60 * k - 30)), cy + r * math.sin(math.radians(60 * k - 30))) for k in range(6))


def kanban():
    css = "@keyframes mv{0%{opacity:0;transform:translate(0,0)}6%{opacity:1;transform:translate(0,0)}34%,46%{transform:translate(110px,0)}74%,92%{transform:translate(220px,36px)}100%{opacity:0;transform:translate(220px,36px)}}"
    b = ""
    for i, lab in enumerate(("TODO", "DOING", "DONE")):
        x = 18 + i * 110
        b += '<rect x="%d" y="26" width="104" height="190" rx="12" fill="%s" stroke="%s" stroke-width="1.6"/>' % (x, C["panel"], C["step"])
        b += t(x + 52, 48, lab, 13, C["muted"], 700, "middle", True)
    for (x, y) in ((28, 100), (28, 136), (138, 60), (248, 60), (248, 96), (248, 132)):
        b += '<rect x="%d" y="%d" width="84" height="26" rx="7" fill="%s" stroke="%s"/>' % (x, y, C["panel2"], C["step"])
    b += '<g style="animation:mv 9s ease-in-out infinite"><rect x="28" y="60" width="84" height="26" rx="7" fill="%s" fill-opacity=".25" stroke="%s" stroke-width="2.2"/><rect x="38" y="70" width="40" height="6" rx="3" fill="%s"/></g>' % (C["teal"], C["teal"], C["teal"])
    return b, css


def layers():
    css = ""
    b = ""
    names = ("api", "service", "repo", "db")
    cols = (C["sky"], C["teal"], C["violet"], C["amber"])
    for i, nm in enumerate(names):
        y = 28 + i * 52
        css += seq_keyframes("ly%d" % i, 4 + i * 22, 4 + i * 22 + 20)
        b += '<rect x="50" y="%d" width="260" height="42" rx="12" fill="%s" stroke="%s" stroke-width="2"/>' % (y, C["panel"], cols[i])
        b += '<rect x="50" y="%d" width="260" height="42" rx="12" fill="%s" fill-opacity=".3" style="animation:ly%d 8s infinite;opacity:0"/>' % (y, cols[i], i)
        b += t(70, y + 27, nm, 17, C["text"], 700, mono=True)
        if i < 3:
            b += '<path class="fl" d="M180 %d v10" stroke="%s" stroke-width="2.2"/>' % (y + 42, cols[i])
    css += "@keyframes dn{0%{opacity:0;transform:translateY(0)}8%{opacity:1}88%{opacity:1}100%{opacity:0;transform:translateY(172px)}}"
    b += '<circle cx="300" cy="40" r="6" fill="%s" style="animation:dn 8s linear infinite"/>' % C["text"]
    return b, css


def lockbeam():
    css = "@keyframes beam{0%{transform:translateY(0);opacity:0}10%{opacity:1}90%{opacity:1}100%{transform:translateY(112px);opacity:0}}"
    b = '<g class="f"><path d="M110 112 v-26 a40 40 0 0 1 80 0 v26" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round"/>' % C["teal"]
    b += '<rect x="86" y="108" width="128" height="106" rx="18" fill="%s" stroke="%s" stroke-width="3"/>' % (C["panel2"], C["teal"])
    b += '<circle cx="150" cy="152" r="13" fill="%s"/><rect x="144" y="156" width="12" height="32" rx="5" fill="%s"/>' % (C["teal"], C["teal"])
    b += '<rect x="90" y="110" width="120" height="3" fill="%s" style="animation:beam 4s ease-in-out infinite"/></g>' % C["sky"]
    for i, (lab, col) in enumerate((("authN", C["green"]), ("csrf", C["green"]), ("audit", C["amber"]))):
        y = 70 + i * 44
        css += seq_keyframes("lk%d" % i, 10 + i * 24, 92)
        b += '<rect x="236" y="%d" width="112" height="32" rx="10" fill="%s" stroke="%s"/>' % (y, C["panel"], C["step"])
        b += t(250, y + 21, lab, 15, C["muted"], 700, mono=True)
        b += '<circle cx="332" cy="%d" r="7" fill="%s" style="animation:lk%d 8s infinite;opacity:0"/>' % (y + 16, col, i)
    return b, css


def pyramid():
    css = ""
    b = ""
    def xl(y):
        return 180 - 150 * (y - 40) / 170.0
    tiers = ((40, 100, "e2e", C["rose"]), (106, 156, "integration", C["amber"]), (162, 210, "unit", C["sky"]))
    for i, (y0, y1, lab, col) in enumerate(tiers):
        pts = "%.1f,%d %.1f,%d %.1f,%d %.1f,%d" % (xl(y0), y0, 360 - xl(y0), y0, 360 - xl(y1), y1, xl(y1), y1)
        if i == 0:
            pts = "180,40 %.1f,%d %.1f,%d" % (360 - xl(y1), y1, xl(y1), y1)
        css += seq_keyframes("pq%d" % i, 8 + (2 - i) * 24, 8 + (2 - i) * 24 + 40)
        b += '<polygon points="%s" fill="%s" stroke="%s" stroke-width="2.2" stroke-linejoin="round"/>' % (pts, C["panel"], col)
        b += '<polygon points="%s" fill="%s" fill-opacity=".35" style="animation:pq%d 8s infinite;opacity:0"/>' % (pts, col, i)
        b += t(180, (y0 + y1) / 2 + (12 if i == 0 else 6), lab, 15, C["text"], 700, "middle", True)
    return b, css


def pipeline():
    css = "@keyframes pk{0%{transform:translateX(0);opacity:0}6%{opacity:1}94%{opacity:1}100%{transform:translateX(312px);opacity:0}}"
    b = '<line x1="36" y1="116" x2="348" y2="116" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % C["step"]
    labels = ("commit", "build", "test", "scan", "ship")
    for i, lab in enumerate(labels):
        x = 36 + i * 78
        css += seq_keyframes("pl%d" % i, 4 + i * 17, 90)
        b += '<circle cx="%d" cy="116" r="19" fill="%s" stroke="%s" stroke-width="3"/>' % (x, C["panel"], C["teal"])
        b += '<circle cx="%d" cy="116" r="11" fill="%s" style="animation:pl%d 7s infinite;opacity:0"/>' % (x, C["green"], i)
        b += t(x, 166, lab, 13, C["muted"], 700, "middle", True)
    b += '<circle cx="36" cy="116" r="7" fill="%s" style="animation:pk 7s linear infinite"/>' % C["text"]
    b += '<rect x="36" y="196" width="312" height="8" rx="4" fill="%s"/><rect class="sx" x="36" y="196" width="312" height="8" rx="4" fill="url(#ac)" style="animation-duration:7s"/>' % C["panel"]
    return b, css


def mlloop():
    css = "@keyframes orb{to{transform:rotate(360deg)}}.orb{transform-box:fill-box;transform-origin:center;animation:orb 9s linear infinite}"
    b = '<circle cx="180" cy="118" r="74" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="5 7"/>' % C["step"]
    b += '<g class="orb"><circle cx="180" cy="118" r="74" fill="none" stroke="none"/><circle cx="254" cy="118" r="8" fill="%s"/></g>' % C["teal"]
    for (x, y, lab, col, anchor) in ((180, 44, "data", C["sky"], "middle"), (254, 122, "train", C["teal"], "start"), (180, 200, "eval", C["amber"], "middle"), (106, 122, "serve", C["violet"], "end")):
        b += '<circle cx="%d" cy="%d" r="9" fill="%s" stroke="%s" stroke-width="2.5"/>' % (x, y, C["panel2"], col)
    b += t(180, 28, "data", 14, C["sky"], 700, "middle", True) + t(268, 150, "train", 14, C["teal"], 700, "start", True)
    b += t(180, 232, "eval", 14, C["amber"], 700, "middle", True) + t(92, 150, "serve", 14, C["violet"], 700, "end", True)
    b += '<path class="dr" pathLength="1" d="M138 130 l18 -14 l14 8 l20 -22 l18 10" fill="none" stroke="%s" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>' % C["teal"]
    return b, css


PLAY_SCENES = {"kanban": kanban, "layers": layers, "lockbeam": lockbeam, "pyramid": pyramid, "pipeline": pipeline, "mlloop": mlloop}


def playbook_card(topic, idx, lang):
    colors = (C["sky"], C["teal"], C["rose"], C["amber"], C["green"], C["violet"])
    color = colors[idx % len(colors)]
    w, h = 600, 330
    b = dot_bg(w, h, color=color)
    b += '<circle cx="480" cy="120" r="150" fill="url(#cglow)"/>'
    b += t(32, 44, "%02d // %s" % (idx + 1, topic["tag"][lang]), 14, color, 700, mono=True, extra='letter-spacing="2"')
    ts = fontkit.fit(topic["title"][lang], 28, 310)
    b += t(32, 98, topic["title"][lang], ts, C["text"], 800, disp=True)
    wr, nl = wrap_text(32, 134, topic["text"][lang], 34, 17, C["muted"], line=24)
    b += wr
    cy = max(246, 134 + (nl - 1) * 24 + 30)
    ch, rows = chips(topic["chips"], 32, cy, 570, 13)
    b += ch
    body, scss = PLAY_SCENES[topic["scene"]]()
    b += '<g transform="translate(356,46) scale(0.6)">%s</g>' % body
    return svg(w, h, b, "%s - %s" % (topic["title"][lang], topic["text"][lang]), defs=glow("cglow", color, 0.22), css=scss)


def git_graph(lang, label):
    css = "@keyframes run{to{stroke-dashoffset:-1200}}.run{stroke-dasharray:90 1110;animation:run 5s linear infinite}"
    y0 = 60
    b = '<line x1="40" y1="%d" x2="1130" y2="%d" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (y0, y0, C["step"])
    b += '<line class="run" x1="40" y1="%d" x2="1130" y2="%d" stroke="url(#ac)" stroke-width="4" stroke-linecap="round"/>' % (y0, y0)
    b += '<path d="M240 60 C270 60 280 22 320 22 H440 C480 22 490 60 520 60" fill="none" stroke="%s" stroke-width="3.5"/>' % C["sky"]
    b += '<path d="M660 60 C690 60 700 98 740 98 H860 C900 98 910 60 940 60" fill="none" stroke="%s" stroke-width="3.5"/>' % C["violet"]
    for x in (40, 140, 240, 520, 640, 940, 1040):
        b += '<circle cx="%d" cy="60" r="9" fill="%s" stroke="%s" stroke-width="3.5"/>' % (x, C["bg0"], C["teal"])
    for x in (340, 420):
        b += '<circle cx="%d" cy="22" r="8" fill="%s" stroke="%s" stroke-width="3.5"/>' % (x, C["bg0"], C["sky"])
    for x in (760, 840):
        b += '<circle cx="%d" cy="98" r="8" fill="%s" stroke="%s" stroke-width="3.5"/>' % (x, C["bg0"], C["violet"])
    b += '<circle class="p" cx="1130" cy="60" r="11" fill="%s" stroke="%s" stroke-width="3.5"/>' % (C["teal"], C["text"])
    b += t(380, 12, "feat/api", 13, C["sky"], 700, "middle", True)
    b += t(800, 118, "fix/audit", 13, C["violet"], 700, "middle", True)
    b += t(1130, 92, "HEAD", 13, C["text"], 800, "middle", True)
    b += t(40, 96, label, 13, C["muted"], 600, mono=True)
    return svg(1200, 124, b, label, css=css)


def orbit(d, lang, L):
    status = {it["name"]: it["status"] for cat in d["stack"] for it in cat["items"]}
    rings = d["orbit"]
    w, h = 1200, 790
    cx, cy = 600, 395
    radii = (150, 245, 340)
    speeds = (70, 95, 120)
    css = "@keyframes spin{to{transform:rotate(360deg)}}"
    b = '<circle cx="%d" cy="%d" r="360" fill="url(#orbglow)"/>' % (cx, cy)
    for r in radii:
        b += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="2 8" stroke-opacity=".8"/>' % (cx, cy, r, C["step"])
    b += '<polygon points="%s" fill="%s" stroke="%s" stroke-width="3" class="p" style="animation-duration:4s"/>' % (hex_pts(cx, cy, 58), C["panel2"], C["teal"])
    b += t(cx, cy + 8, "</>", 26, C["text"], 800, "middle", True)
    colmap = {"proven": C["sky"], "building": C["amber"], "planned": C["violet"]}

    def width_of(name):
        lab = L_term(name, lang, d)
        return int(len(lab) * 8.8 + 34) + (14 if status.get(name) == "building" else 0) + (22 if iconkit.has(name) else 0)

    def place(offs):
        out = []
        for ri, names in enumerate(rings):
            for k, nm in enumerate(names):
                a = math.radians(k * 360.0 / len(names) - 90 + offs[ri])
                out.append((cx + radii[ri] * math.cos(a), cy + radii[ri] * math.sin(a), width_of(nm)))
        return out

    def clash(offs):
        pts = place(offs)
        n = 0
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                if abs(pts[i][0] - pts[j][0]) < (pts[i][2] + pts[j][2]) / 2 + 8 and abs(pts[i][1] - pts[j][1]) < 40:
                    n += 1
        return n

    best = min(((clash((0, o2, o3)), o2, o3) for o2 in range(0, 360, 4) for o3 in range(0, 360, 4)))
    offsets = (0, best[1], best[2])
    for ri, names in enumerate(rings):
        r = radii[ri]
        direction = "" if ri % 2 == 0 else " reverse"
        css += ".r%d{transform-box:view-box;transform-origin:%dpx %dpx;animation:spin %ds linear infinite%s}" % (ri, cx, cy, speeds[ri], direction)
        css += ".c%d{transform-box:fill-box;transform-origin:center;animation:spin %ds linear infinite%s}" % (ri, speeds[ri], " normal" if ri % 2 else " reverse")
        b += '<g class="r%d">' % ri
        n = len(names)
        for k, name in enumerate(names):
            a = math.radians(k * 360.0 / n - 90 + offsets[ri])
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            st = status.get(name, "planned")
            col = colmap[st]
            label = L_term(name, lang, d)
            wd = width_of(name)
            fill = C["card0"] if st != "planned" else "none"
            dash = ' stroke-dasharray="5 4"' if st == "planned" else ""
            b += '<g transform="translate(%.1f,%.1f)"><g class="c%d"><rect x="%d" y="-17" width="%d" height="34" rx="17" fill="%s" stroke="%s" stroke-width="2"%s/>' % (x, y, ri, -wd // 2, wd, fill, col, dash)
            ic = iconkit.has(name)
            if ic:
                b += iconkit.icon(name, -wd / 2.0 + 12, -9, 18)
            if st == "building":
                b += '<circle class="p" cx="%.1f" cy="-12" r="4.5" fill="%s"/>' % (wd / 2.0 - 8, col)
            shift = (11 if ic else 0)
            b += t(shift, 5, label, 15, C["text"] if st != "planned" else C["muted"], 600, "middle") + "</g></g>"
        b += "</g>"
    for i, st_ in enumerate(("proven", "building", "planned")):
        b += '<circle cx="47" cy="%d" r="7" fill="%s"/>' % (36 + i * 30, colmap[st_])
        b += t(64, 42 + i * 30, L["legend_" + st_], 16, C["muted"], 600)
    return svg(w, h, b, L["universe"], defs=glow("orbglow", C["teal"], 0.18), css=css)


def L_term(name, lang, d):
    return d.get("terms", {}).get(name, name) if lang == "es" else name


def terminal(d, lang, L):
    n_dev = sum(1 for p in d["projects"] if p["status"] in ("complete", "building"))
    n_plan = sum(1 for p in d["projects"] if p["status"] == "planned")
    total = n_dev + n_plan
    bar = "#" * n_dev + "." * n_plan
    focus = d["focus"][lang]
    prompts = ("whoami", "cat focus.txt", "ls projects/", "./roadmap --status")
    names = "  ".join(p["id"] for p in d["projects"] if p["section"] != "roadmap")
    outs = (
        "%s  ·  %s" % (d["handle"], d["headline"]),
        focus,
        names,
        "[%s] %d %s  ·  %d %s" % (bar, n_dev, L["t_motion"], n_plan, L["t_planned"]),
    )
    w, h = 1200, 372
    css = ""
    b = '<rect x="10" y="10" width="1180" height="352" rx="18" fill="#060314" stroke="%s" stroke-width="2"/>' % C["step"]
    b += '<path d="M10 28 a18 18 0 0 1 18 -18 h1144 a18 18 0 0 1 18 18 v34 h-1180 z" fill="%s"/>' % C["panel2"]
    for i, col in enumerate((C["rose"], C["amber"], C["green"])):
        b += '<circle cx="%d" cy="36" r="7" fill="%s"/>' % (40 + i * 22, col)
    b += t(600, 42, "zsh  —  ~/portfolio", 15, C["muted"], 600, "middle", True)
    b += '<rect x="10" y="10" width="1180" height="352" rx="18" fill="url(#scan)"/>'
    y = 106
    for k in range(4):
        a = 2 + k * 22
        cmd = "$ " + prompts[k]
        css += typed_css("tp%d" % k, a, 4, 95, len(cmd))
        css += typed_css("to%d" % k, a + 5, 7, 95, min(len(outs[k]), 60))
        b += '<text x="44" y="%d" font-size="21" fill="%s" class="m" style="animation:tp%d 22s infinite;opacity:1">%s</text>' % (y, C["sky"], k, cmd.replace("&", "&amp;"))
        b += '<text x="44" y="%d" font-size="21" fill="%s" class="m" style="animation:to%d 22s infinite;opacity:1">%s</text>' % (y + 34, C["text"], k, ("> " + outs[k]).replace("&", "&amp;"))
        y += 68
    b += '<rect class="bl" x="44" y="%d" width="12" height="21" fill="%s"/>' % (y - 18, C["teal"])
    return svg(w, h, b, "terminal", css=css)


def stats_svg(lang, data):
    labels = {"en": ("public repos", "stars", "commits", "languages", "LIVE STATS", "updated daily by GitHub Actions", "waiting for the first workflow run", "top languages"),
              "es": ("repos públicos", "estrellas", "commits", "lenguajes", "ESTADÍSTICAS EN VIVO", "actualizadas a diario por GitHub Actions", "esperando la primera ejecución del workflow", "lenguajes principales")}[lang]
    w, h = 1200, 330
    live = data is not None
    b = dot_bg(w, h, color=C["teal"])
    b += t(48, 62, "// " + labels[4], 16, C["teal"], 700, mono=True, extra='letter-spacing="3"')
    b += t(48, 88, labels[5] if live else labels[6], 15, C["muted"], mono=True)
    vals = [str(data[k]) for k in ("repos", "stars", "commits", "languages")] if live else ["--"] * 4
    cols = (C["sky"], C["amber"], C["teal"], C["violet"])
    for i in range(4):
        x = 48 + (i % 2) * 262
        y = 112 + (i // 2) * 100
        b += '<g class="tr" style="animation-delay:%.2fs"><rect x="%d" y="%d" width="244" height="86" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (i * 0.12, x, y, C["panel"], cols[i])
        b += t(x + 20, y + 46, vals[i], 38, cols[i], 800, mono=True)
        b += t(x + 20, y + 72, labels[i], 15, C["muted"]) + "</g>"
    b += t(620, 130, labels[7], 15, C["muted"], 700, mono=True, extra='letter-spacing="2"')
    langs = data["top"] if live else [("", 0)] * 5
    palette = (C["teal"], C["sky"], C["violet"], C["amber"], C["green"])
    for i in range(5):
        y = 150 + i * 32
        nm, pc = langs[i] if i < len(langs) else ("", 0)
        if live and not nm:
            continue
        bw = int(480 * pc / 100.0) if live else 140 + (i * 53) % 260
        label = nm if live else "- - -"
        b += t(620, y + 17, label, 16, C["text"] if live else C["dim"], 600, mono=True)
        b += '<rect x="790" y="%d" width="400" height="14" rx="7" fill="%s"/>' % (y + 4, C["panel"])
        cls = "sx" if live else "p"
        b += '<rect class="%s" x="790" y="%d" width="%d" height="14" rx="7" fill="%s" style="animation-delay:%.1fs"/>' % (cls, y + 4, int(bw * 400 / 480), palette[i], i * 0.2)
        if live:
            b += t(1190, y + 17, "%.1f%%" % pc, 14, C["muted"], 600, "end", True)
    return svg(w, h, b, labels[4])


def snake_placeholder():
    css = "@keyframes eat{to{stroke-dashoffset:-1700}}.snk{stroke-dasharray:140 1560;animation:eat 12s linear infinite}"
    rng = random.Random(3)
    b = '<rect width="1200" height="220" rx="16" fill="%s"/>' % C["bg0"]
    shades = ("#2a1357", "#4c1d95", "#7c3aed", "#a855f7", "#e879f9")
    path = []
    for col in range(52):
        x = 24 + col * 22
        for row in range(7):
            y = 22 + row * 24
            s = shades[0] if rng.random() < 0.45 else rng.choice(shades[1:])
            b += '<rect x="%d" y="%d" width="18" height="18" rx="4" fill="%s"/>' % (x, y, s)
        path.append((x + 9, 31 if col % 2 == 0 else 175))
        path.append((x + 9, 175 if col % 2 == 0 else 31))
    d = "M" + " L".join("%d %d" % p for p in path)
    b += '<path class="snk" d="%s" fill="none" stroke="%s" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>' % (d, C["sky"])
    return svg(1200, 220, b, "contribution snake", css=css)


def footer(d, lang):
    w, h, hy = 1200, 310, 218
    css = ""
    gfl, gcss = grid_floor(w, hy, h, 600, "f", 6, 0.45, 90)
    css += gcss + typed_css("fc", 3, 40, 94, 40)
    b = sun(600, hy, 68) + gfl
    b += '<rect width="%d" height="%d" fill="url(#scan)"/>' % (w, h)
    b += t(600, 62, '$ git commit -m "ship it" && git push', 24, C["sky"], 700, "middle", True, extra='style="animation:fc 8s infinite;opacity:1"')
    b += t(600, 100, d["footer"][lang], 18, C["muted"], 600, "middle")
    return svg(w, h, b, d["footer"][lang], defs=glow("sunglow", C["violet"], 0.4) + SUN_DEFS + HORIZON_DEFS, css=css)


def contrib3d_placeholder():
    rng = random.Random(21)
    b = ""
    cols, rows = 20, 7
    shade = ("#4c1d95", "#7c3aed", "#a855f7", "#e879f9")
    for c in range(cols):
        for r in range(rows):
            cx = 600 + (c - r - (cols - rows) / 2.0) * 22
            cy = 96 + (c + r) * 11
            hh = rng.choice((4, 6, 10, 16, 24, 34, 44)) if rng.random() < 0.7 else 4
            col = shade[min(3, hh // 12)]
            top = "%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" % (cx, cy - hh - 11, cx + 22, cy - hh, cx, cy - hh + 11, cx - 22, cy - hh)
            left = "%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" % (cx - 22, cy - hh, cx, cy - hh + 11, cx, cy + 11, cx - 22, cy)
            right = "%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f" % (cx + 22, cy - hh, cx, cy - hh + 11, cx, cy + 11, cx + 22, cy)
            b += '<g class="gr" style="animation-delay:%.2fs;animation-duration:%.1fs"><polygon points="%s" fill="%s"/><polygon points="%s" fill="%s" fill-opacity=".55"/><polygon points="%s" fill="%s" fill-opacity=".8"/></g>' % (
                (c * 0.05) % 2, 3 + (r % 3), top, col, left, col, right, col
            )
    return svg(1200, 420, b, "3D contribution calendar")


def social(kind, d):
    from scenes import SCENES
    rng = random.Random(5)
    w, h, hy = 1280, 640, 470
    proj = {p["id"]: p for p in d["projects"]}
    if kind == "profile":
        title, line1, line2 = d["handle"], d["headline"], d["tagline"]
        tags = ["Python", "JavaScript", "Java", "PHP", "Docker", "GitHub Actions"]
        scene = None
    else:
        p = proj[kind]
        title, line1, line2 = p["name"], p["tagline"]["en"], (p["version"] + "  ·  " if p.get("version") else "") + {"complete": "Complete", "building": "In development", "planned": "Planned"}[p["status"]]
        tags = p["chips"]
        scene = p["scene"]
    gfl, gcss = grid_floor(w, hy, h, 900, "s", 8, 0.5, 110)
    b = '<rect width="%d" height="%d" fill="url(#bg)"/>' % (w, h)
    b += stars(rng, 60, w, hy - 40)
    b += '<circle cx="900" cy="%d" r="300" fill="url(#sunglow)"/>' % hy
    b += sun(900, hy, 130) + gfl
    b += '<rect width="%d" height="%d" fill="url(#scan)"/>' % (w, h)
    if scene:
        body, scss, sdefs = SCENES[scene]()
        b += '<g transform="translate(700,90) scale(1.45)">%s</g>' % body
        gcss += scss
    b += '<rect x="70" y="96" width="72" height="7" rx="3.5" fill="url(#ac)"/>'
    size = fontkit.fit(title, 72, 600, 40)
    b += '<text x="70" y="200" font-size="%d" font-weight="800" fill="%s" font-family="Orbitron, \'Segoe UI\', Arial, sans-serif">%s</text>' % (size, C["text"], escape(title))
    ls = fontkit.fit(line1, 30, 600, 18) if False else 30
    from textwrap import wrap
    y = 262
    for ln in wrap(line1, 34):
        b += t(70, y, ln, ls, "url(#ac)", 700)
        y += 40
    b += t(70, y + 6, line2, 22, C["muted"])
    cx = 70
    cy = y + 50
    ch, _ = chips(tags, cx, cy, 640, 16)
    b += ch
    b += corners(w, h, C["teal"], 20, 44)
    defs = glow("sunglow", C["violet"], 0.4) + SUN_DEFS + HORIZON_DEFS
    return svg(w, h, b, title, defs=defs, css=gcss)
