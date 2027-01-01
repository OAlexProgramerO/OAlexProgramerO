import re
import textwrap
from xml.sax.saxutils import escape

import fontkit
import iconkit

SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "SFMono-Regular,Consolas,'Liberation Mono',monospace"

C = {
    "bg0": "#07030f",
    "bg1": "#1c0b3d",
    "card0": "#0e0824",
    "card1": "#1a0c3b",
    "line": "#3b1f78",
    "teal": "#a855f7",
    "sky": "#22d3ee",
    "amber": "#fbbf24",
    "violet": "#e879f9",
    "rose": "#fb7185",
    "green": "#34d399",
    "text": "#f5f3ff",
    "muted": "#a5a0c8",
    "dim": "#6d6891",
    "panel": "#150a33",
    "panel2": "#2a1260",
    "step": "#5b34a8",
}

STATUS_COLOR = {"complete": C["sky"], "building": C["amber"], "planned": C["violet"]}

BASE_CSS = """
text{font-family:SANS_}
.m{font-family:MONO_}
.f{animation:f1 5s ease-in-out infinite alternate}
.f2{animation-duration:6.5s;animation-delay:-2s}
.f3{animation-duration:7.5s;animation-delay:-4s}
.p{transform-box:fill-box;transform-origin:center;animation:pl 2.6s ease-in-out infinite}
.fl{stroke-dasharray:7 9;animation:fw 1.4s linear infinite}
.bl{animation:bk 1.4s ease-in-out infinite}
.sw{transform-box:fill-box;transform-origin:center;animation:sp 5s linear infinite}
.gr{transform-box:fill-box;transform-origin:50% 100%;animation:gw 3.4s ease-in-out infinite alternate}
.dr{animation:dw 6s ease-in-out infinite}
.sx{transform-box:fill-box;transform-origin:0 50%;animation:sx 4s ease-in-out infinite alternate}
.tr{animation:tr 1.1s cubic-bezier(.22,1,.36,1) both}
@keyframes f1{from{transform:translateY(-5px)}to{transform:translateY(5px)}}
@keyframes pl{0%,100%{opacity:.25;transform:scale(.85)}50%{opacity:1;transform:scale(1.1)}}
@keyframes fw{to{stroke-dashoffset:-16}}
@keyframes bk{0%,100%{opacity:1}50%{opacity:.15}}
@keyframes sp{to{transform:rotate(360deg)}}
@keyframes gw{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
@keyframes dw{0%{stroke-dasharray:1;stroke-dashoffset:1}55%,100%{stroke-dasharray:1;stroke-dashoffset:0}}
@keyframes sx{from{transform:scaleX(.3)}to{transform:scaleX(1)}}
@keyframes tr{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""".replace("SANS_", SANS).replace("MONO_", MONO)

STD_DEFS = (
    '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%(bg0)s"/><stop offset="1" stop-color="%(bg1)s"/></linearGradient>'
    '<linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="%(card0)s"/><stop offset="1" stop-color="%(card1)s"/></linearGradient>'
    '<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%(teal)s"/><stop offset="1" stop-color="%(sky)s"/></linearGradient>'
    '<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%(teal)s" stop-opacity=".35"/><stop offset="1" stop-color="%(teal)s" stop-opacity="0"/></linearGradient>'
    '<linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="%(teal)s" stop-opacity=".0"/><stop offset="1" stop-color="%(teal)s" stop-opacity=".55"/></linearGradient>'
    '<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="%(teal)s" fill-opacity=".13"/></pattern>'
    '<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#ffffff" fill-opacity=".04"/></pattern>'
    '<filter id="blur8" x="-20%%" y="-40%%" width="140%%" height="180%%"><feGaussianBlur stdDeviation="9"/></filter>'
    '<filter id="blur3" x="-20%%" y="-40%%" width="140%%" height="180%%"><feGaussianBlur stdDeviation="3"/></filter>'
    '<marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9 Z" fill="%(teal)s"/></marker>'
) % C


def glow(id_, color, opacity=0.35):
    return (
        '<radialGradient id="%s"><stop offset="0" stop-color="%s" stop-opacity="%s"/>'
        '<stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'
    ) % (id_, color, opacity, color)


def svg(w, h, body, title, defs="", css=""):
    body = '<rect width="%d" height="%d" rx="20" fill="url(#bg)"/>' % (w, h) + body
    body += ('<rect class="beam" x="2" y="2" width="%d" height="%d" rx="18" fill="none" stroke="#a78bfa" stroke-width="2.5" '
             'stroke-linecap="round" pathLength="100"/>') % (w - 4, h - 4)
    css = ("text{animation:tx 1.1s ease both}text:nth-of-type(3n+2){animation-delay:.25s}text:nth-of-type(3n){animation-delay:.5s}"
           ".beam{stroke-dasharray:9 91;animation:beam 7s linear infinite}.disp{animation:gl 3.6s ease-in-out infinite}"
           ".lg{transform-box:fill-box;transform-origin:center;animation:lg 3s ease-in-out infinite}"
           "@keyframes tx{from{opacity:0}}@keyframes beam{to{stroke-dashoffset:-100}}"
           "@keyframes gl{50%{filter:drop-shadow(0 0 7px #a78bfa)}}"
           "@keyframes lg{50%{transform:scale(1.18);filter:drop-shadow(0 0 5px #fff)}}"
           "@media (prefers-reduced-motion:reduce){*{animation:none!important}.beam{display:none}}") + css
    if 'class="disp"' in body:
        css = fontkit.FACE_CSS + css
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-label="%s">'
        "<title>%s</title><defs>%s%s<style>%s%s</style></defs>%s</svg>\n"
        % (w, h, escape(title, {'"': "&quot;"}), escape(title), STD_DEFS, defs, BASE_CSS, css, body)
    )


def t(x, y, s, size=16, fill=None, weight=400, anchor="start", mono=False, extra="", disp=False):
    fill = fill or C["text"]
    classes = []
    if mono:
        classes.append("m")
    if disp:
        classes.append("disp")
    m = re.search(r'class="([^"]*)"', extra)
    if m:
        classes.append(m.group(1))
        extra = extra.replace(m.group(0), "")
    cls = ' class="%s"' % " ".join(classes) if classes else ""
    return '<text x="%s" y="%s" font-size="%s" font-weight="%s" fill="%s" text-anchor="%s"%s %s>%s</text>' % (
        x, y, size, weight, fill, anchor, cls, extra, escape(s)
    )


def wrap_text(x, y, s, width, size=20, fill=None, line=None, **kw):
    line = line or int(size * 1.4)
    lines = textwrap.wrap(s, width)
    out = [t(x, y + i * line, ln, size, fill, **kw) for i, ln in enumerate(lines)]
    return "".join(out), len(lines)


def chip_w(label, size=14, pad=28):
    return int(len(label) * size * 0.6 + pad)


def chips(items, x, y, max_x, size=14, row_h=40, fill=None, stroke=None, color=None):
    fill = fill or "#1d1042"
    stroke = stroke or "#5b34a8"
    color = color or "#e9d5ff"
    out = []
    cx = x
    cy = y
    rows = 1
    for label in items:
        ic = iconkit.has(label)
        w = chip_w(label, size) + (22 if ic else 0)
        if cx + w > max_x and cx > x:
            cx = x
            cy += row_h
            rows += 1
        out.append('<rect x="%d" y="%d" width="%d" height="32" rx="16" fill="%s" stroke="%s"/>' % (cx, cy, w, fill, stroke))
        if ic:
            out.append(iconkit.icon(label, cx + 12, cy + 8, 16))
            out.append(t(cx + 12 + 22 + (w - 34 - 22) / 2.0 - 0, cy + 21, label, size, color, anchor="middle", mono=True))
        else:
            out.append(t(cx + w / 2, cy + 21, label, size, color, anchor="middle", mono=True))
        cx += w + 10
    return "".join(out), rows


def pill(x, y, label, color, size=14):
    w = int(len(label) * size * 0.62 + 44)
    out = (
        '<rect x="%d" y="%d" width="%d" height="32" rx="16" fill="%s" fill-opacity=".1" stroke="%s" stroke-width="1.5"/>'
        '<circle class="p" cx="%d" cy="%d" r="5" fill="%s"/>' % (x, y, w, color, color, x + 18, y + 16, color)
    )
    out += t(x + 32, y + 21, label, size, color, 700)
    return out, w


def seq_keyframes(name, start, end=92, hold_from=None):
    a = start
    b = min(start + 4, end)
    return "@keyframes %s{0%%,%d%%{opacity:0}%d%%,%d%%{opacity:1}%d%%,100%%{opacity:0}}" % (name, a, b, end, min(end + 5, 99))


def dot_bg(w, h, rx=18, stroke="line", color=None):
    color = color or C["teal"]
    b = (
        '<rect x="1" y="1" width="%d" height="%d" rx="%d" fill="url(#cg)" stroke="%s" stroke-width="2"/>'
        '<rect x="1" y="1" width="%d" height="%d" rx="%d" fill="url(#dots)"/>'
        '<rect x="1" y="1" width="%d" height="%d" rx="%d" fill="url(#scan)"/>' % (w - 2, h - 2, rx, C[stroke], w - 2, h - 2, rx, w - 2, h - 2, rx)
    )
    b += corners(w, h, color, 14, 26)
    return b


def corners(w, h, color, inset=14, ln=28):
    i, l = inset, ln
    d = (
        "M%d %d V%d H%d M%d %d V%d H%d M%d %d V%d H%d M%d %d V%d H%d"
        % (i, i + l, i, i + l, w - i, i + l, i, w - i - l, i, h - i - l, h - i, i + l, w - i, h - i - l, h - i, w - i - l)
    )
    return '<path d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linecap="round" stroke-opacity=".9"/>' % (d, color)


def box(x, y, w, h, fill=None, stroke=None, rx=12, sw=1.5, extra=""):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s" %s/>' % (
        x, y, w, h, rx, fill or C["panel"], stroke or C["step"], sw, extra
    )


def arrow(x1, y1, x2, y2, color=None, flow=True):
    color = color or C["teal"]
    cls = ' class="fl"' if flow else ""
    return '<path d="M%s %s L%s %s" stroke="%s" stroke-width="2.2" fill="none" marker-end="url(#arr)"%s/>' % (x1, y1, x2, y2, color, cls)
