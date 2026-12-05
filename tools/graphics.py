from xml.sax.saxutils import escape
import fontkit
import iconkit
from svgkit import C, STATUS_COLOR, svg, t, wrap_text, chips, chip_w, pill, dot_bg, glow
from scenes import SCENES

TERMS = {}


def tr(s, lang):
    return TERMS.get(s, s) if lang == "es" else s


def banner(lang, d):
    rot = d["rotating"][lang]
    n = len(rot)
    dur = 4 * n
    css = ""
    texts = ""
    for i, phrase in enumerate(rot):
        s = i * 100.0 / n
        e = s + 100.0 / n
        pts = [(0, 0, 8)]
        if s > 0:
            pts.append((s, 0, 8))
        pts += [(s + 3, 1, 0), (e - 3, 1, 0), (e, 0, -8)]
        if e < 100:
            pts.append((100, 0, -8))
        frames = "".join("%.1f%%{opacity:%d;transform:translateY(%dpx)}" % (p, o, y) for p, o, y in pts)
        css += "@keyframes rt%d{%s}" % (i, frames)
        texts += t(270, 289, phrase, 21, C["teal"], 700, extra='style="animation:rt%d %ds infinite;opacity:%d"' % (i, dur, 1 if i == 0 else 0))
    css += "@keyframes shim{to{stroke-dashoffset:-1200}}.shim{stroke-dasharray:160 1040;animation:shim 6s linear infinite}"
    css += "@keyframes bar{from{transform:scaleX(.15)}to{transform:scaleX(1)}}.bar{transform-box:fill-box;transform-origin:0 50%;animation:bar 3.6s ease-in-out infinite alternate}"
    b = '<rect width="1200" height="360" rx="22" fill="url(#bg)"/><rect width="1200" height="360" rx="22" fill="url(#dots)"/>'
    b += '<circle cx="960" cy="170" r="260" fill="url(#gl)"/>'
    b += '<g stroke="%s" stroke-width="1.6" fill="none" stroke-opacity=".5">' % C["teal"]
    for pth in ("M760 70 L860 150 L980 96 L1070 190 L1010 300 L860 150", "M980 96 L1110 52", "M1010 300 L880 320", "M1070 190 L1150 230"):
        b += '<path class="fl" d="%s"/>' % pth
    b += "</g>"
    for (x, y, r, dl) in ((760, 70, 7, 0), (860, 150, 10, 0.6), (980, 96, 7, 1.2), (1070, 190, 9, 1.8), (1010, 300, 7, 0.9), (1110, 52, 5, 2.2), (880, 320, 5, 1.5), (1150, 230, 5, 2.6)):
        b += '<circle class="p" cx="%d" cy="%d" r="%d" fill="%s" stroke="%s" stroke-width="2" style="animation-delay:%.1fs"/>' % (x, y, r, C["bg0"], C["teal"], dl)
    b += '<rect x="806" y="78" width="300" height="196" rx="14" fill="#060314" stroke="%s" stroke-width="2"/>' % C["step"]
    b += '<path d="M806 94 a14 14 0 0 1 14 -14 h272 a14 14 0 0 1 14 14 v14 h-300 z" fill="%s"/>' % C["panel2"]
    for i, col in enumerate((C["rose"], C["amber"], C["green"])):
        b += '<circle cx="%d" cy="94" r="5" fill="%s"/>' % (826 + i * 16, col)
    rows = ((0, 70, C["violet"], 120), (24, 0, C["teal"], 170), (24, 40, C["sky"], 90), (48, 0, C["amber"], 60), (24, 70, C["muted"], 140), (0, 0, C["teal"], 100))
    for i, (ind, off, col, w) in enumerate(rows):
        y = 134 + i * 22
        b += '<rect class="bar" x="%d" y="%d" width="%d" height="9" rx="4.5" fill="%s" fill-opacity=".85" style="animation-delay:%.1fs"/>' % (826 + ind, y, w, col, i * 0.35)
    b += '<rect class="bl" x="826" y="%d" width="9" height="16" fill="%s"/>' % (134 + 6 * 22 - 4, C["teal"])
    for (label, x, y, cls, col) in (("Python", 790, 58, "f", C["sky"]), ("Java", 1128, 84, "f f2", C["amber"]), ("SQL", 1150, 258, "f f3", C["green"]), ("ML", 770, 262, "f f2", C["violet"]), ("Sec", 958, 306, "f", C["rose"])):
        w = chip_w(label, 15, 30)
        b += '<g transform="translate(%d,%d)"><g class="%s"><rect x="%d" y="-17" width="%d" height="34" rx="17" fill="%s" stroke="%s" stroke-width="2"/>%s</g></g>' % (
            x, y, cls, -w // 2, w, C["card0"], col, t(0, 5, label, 15, col, 700, "middle", True)
        )
    b += '<rect x="64" y="78" width="64" height="6" rx="3" fill="url(#ac)"/>'
    b += t(64, 154, d["handle"], 62, C["text"], 700)
    b += t(64, 200, d["headline"], 30, C["teal"], 600)
    b += t(64, 238, d["tagline"], 20, C["muted"])
    b += t(64, 289, d["building"][lang], 21, C["muted"])
    b += texts
    b += t(64, 327, d["motto"], 18, C["dim"])
    b += '<line x1="64" y1="346" x2="1136" y2="346" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % C["line"]
    b += '<line class="shim" x1="64" y1="346" x2="1136" y2="346" stroke="url(#ac)" stroke-width="3" stroke-linecap="round"/>'
    return svg(1200, 360, b, "%s banner" % d["handle"], defs=glow("gl", C["teal"], 0.16), css=css)


def header(title, sub, color, d=None):
    xe = 56 + int(len(title) * 19.5) + 28
    b = '<rect x="26" y="16" width="8" height="46" rx="4" fill="%s"/>' % color
    b += t(52, 46, title, 36, C["text"], 700)
    b += t(52, 72, sub, 18, C["muted"])
    b += '<path class="fl" d="M%d 33 L1166 33" stroke="%s" stroke-width="2.2" stroke-opacity=".6" fill="none"/>' % (xe, color)
    b += '<circle class="p" cx="1176" cy="33" r="6" fill="%s"/>' % color
    return svg(1200, 88, b, title)


def card_big(p, lang, L):
    color = STATUS_COLOR[p["status"]]
    w, h = 1200, 300
    b = dot_bg(w, h, color=color)
    b += '<circle cx="960" cy="160" r="230" fill="url(#cglow)"/>'
    b += '<rect x="1" y="1" width="10" height="%d" rx="5" fill="%s"/>' % (h - 2, color)
    label = (p["version"] + " · " if p.get("version") else "") + L[p["status"]]
    pl, _ = pill(56, 34, label, color)
    b += pl
    ts = fontkit.fit(p["name"], 44, 700)
    b += t(56, 124, p["name"], ts, C["text"], 800, disp=True)
    wr, nl = wrap_text(56, 164, p["tagline"][lang], 60, 22, C["muted"])
    b += wr
    cy = 164 + (nl - 1) * 31 + 36
    ch, rows = chips([tr(c, lang) for c in p["chips"]], 56, cy, 720, 14)
    b += ch
    body, css, defs = SCENES[p["scene"]]()
    b += '<g transform="translate(796,46) scale(1.0)">%s</g>' % body
    return svg(w, h, b, "%s - %s" % (p["name"], p["tagline"][lang]), defs=glow("cglow", color, 0.22) + defs, css=css)


def card_small(p, lang, L):
    color = STATUS_COLOR[p["status"]]
    w, h = 600, 300
    b = dot_bg(w, h, color=color)
    b += '<circle cx="480" cy="110" r="150" fill="url(#cglow)"/>'
    b += '<rect x="1" y="1" width="8" height="%d" rx="4" fill="%s"/>' % (h - 2, color)
    label = (p["version"] + " · " if p.get("version") else "") + L[p["status"]]
    pl, _ = pill(32, 28, label, color, 13)
    b += pl
    ts = fontkit.fit(p["name"], 28, 316)
    b += t(32, 112, p["name"], ts, C["text"], 800, disp=True)
    wr, nl = wrap_text(32, 148, p["tagline"][lang], 30, 18, C["muted"], line=25)
    b += wr
    cy = max(226, 148 + (nl - 1) * 25 + 30)
    ch, rows = chips([tr(c, lang) for c in p["chips"]], 32, cy, 570, 13, row_h=40)
    b += ch
    body, css, defs = SCENES[p["scene"]]()
    b += '<g transform="translate(368,26) scale(0.64)">%s</g>' % body
    return svg(w, h, b, "%s - %s" % (p["name"], p["tagline"][lang]), defs=glow("cglow", color, 0.2) + defs, css=css)


def stats_strip(p, lang):
    color = STATUS_COLOR[p["status"]]
    b = ""
    n = len(p["stats"])
    gap = 24
    tw = int((1200 - 32 - gap * (n - 1)) / n)
    for i, s in enumerate(p["stats"]):
        x = 16 + i * (tw + gap)
        b += '<g class="tr" style="animation-delay:%.2fs"><rect x="%d" y="8" width="%d" height="116" rx="16" fill="url(#cg)" stroke="%s" stroke-width="2"/>' % (i * 0.15, x, tw, C["line"])
        b += '<rect x="%d" y="8" width="%d" height="5" rx="2.5" fill="%s"/>' % (x + 20, 56, color)
        b += t(x + 24, 68, s["value"], 40, color, 700, mono=True)
        b += t(x + 24, 100, s["label"][lang], 17, C["muted"]) + "</g>"
    return svg(1200, 132, b, "%s key facts" % p["name"])


def wave(lang, d):
    css = "@keyframes wv{to{transform:translateX(-1200px)}}.w1{animation:wv 16s linear infinite}.w2{animation:wv 24s linear infinite reverse}.w3{animation:wv 34s linear infinite}"
    def path(y, amp, fill, op):
        segs = "q100 %d 200 0" % -amp + " t200 0" * 11
        return '<path d="M0 %d %s V160 H0 Z" fill="%s" fill-opacity="%s"%%s/>' % (y, segs, fill, op)
    b = ""
    b += path(96, 30, C["sky"], 0.10) % ' class="w2"'
    b += path(110, 26, C["teal"], 0.16) % ' class="w1"'
    b += path(126, 22, C["teal"], 0.28) % ' class="w3"'
    b += t(600, 54, d["footer"][lang], 19, C["muted"], 600, "middle")
    return svg(1200, 160, b, d["footer"][lang], css=css)


def stack_map(d, lang, L):
    items = [it for cat in d["stack"] for it in cat["items"]]
    counts = {s: sum(1 for it in items if it["status"] == s) for s in ("proven", "building", "planned")}
    b = ""
    y = 20
    lx = 40
    for s, color in (("proven", C["sky"]), ("building", C["amber"]), ("planned", C["violet"])):
        label = "%s · %d" % (L["legend_" + s], counts[s])
        b += '<circle cx="%d" cy="%d" r="7" fill="%s"%s/>' % (lx + 7, y + 8, color, ' class="p"' if s == "building" else "")
        b += t(lx + 24, y + 14, label, 17, C["muted"], 600)
        lx += 24 + int(len(label) * 9.4) + 36
    y = 64
    css = ""
    for cat in d["stack"]:
        name = cat["name"][lang]
        cx, cy = 290, y
        parts = []
        for it in cat["items"]:
            label = tr(it["name"], lang)
            ic = iconkit.has(it["name"])
            w = int(len(label) * 8.9 + 56) + (22 if ic else 0)
            if cx + w > 1164 and cx > 290:
                cx = 290
                cy += 48
            col = {"proven": C["sky"], "building": C["amber"], "planned": C["violet"]}[it["status"]]
            if it["status"] == "proven":
                parts.append('<rect x="%d" y="%d" width="%d" height="38" rx="19" fill="#0c2f45" stroke="%s" stroke-width="1.8"/>' % (cx, cy, w, col))
                parts.append('<path d="M%d %d l5 5 l9 -10" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>' % (cx + 14, cy + 20, col))
            elif it["status"] == "building":
                parts.append('<rect x="%d" y="%d" width="%d" height="38" rx="19" fill="%s" fill-opacity=".1" stroke="%s" stroke-width="1.8"/>' % (cx, cy, w, col, col))
                parts.append('<circle class="p" cx="%d" cy="%d" r="5.5" fill="%s"/>' % (cx + 22, cy + 19, col))
            else:
                parts.append('<rect x="%d" y="%d" width="%d" height="38" rx="19" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="5 5" stroke-opacity=".75"/>' % (cx, cy, w, col))
                parts.append('<circle cx="%d" cy="%d" r="5" fill="none" stroke="%s" stroke-width="1.6"/>' % (cx + 22, cy + 19, col))
            if ic:
                parts.append(iconkit.icon(it["name"], cx + 36, cy + 10, 18))
            parts.append(t(cx + 38 + (22 if ic else 0), cy + 25, label, 16, C["text"] if it["status"] != "planned" else C["muted"], 600))
            cx += w + 12
        block_h = cy - y + 38
        b += '<rect x="26" y="%d" width="6" height="%d" rx="3" fill="%s" fill-opacity=".8"/>' % (y, block_h, C["teal"])
        b += t(46, y + 26, name, 19, C["text"], 700)
        b += "".join(parts)
        y = cy + 38 + 30
        b += '<line x1="40" y1="%d" x2="1160" y2="%d" stroke="%s" stroke-opacity=".6"/>' % (y - 15, y - 15, C["line"])
    h = y
    return svg(1200, h, b, L["stack"]), 1200, h
