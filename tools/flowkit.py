import textwrap
from xml.sax.saxutils import escape
from svgkit import C, svg, t, glow


class Node:
    def __init__(self, id_, x, y, w, title, sub=None, color=None, h=None, dashed=False, tsize=18, fill=None, tag=None):
        self.id = id_
        self.x, self.y, self.w = x, y, w
        self.title = title
        self.color = color or C["teal"]
        self.dashed = dashed
        self.tsize = tsize
        self.fill = fill or C["panel"]
        self.tag = tag
        chars = max(10, int((w - 28) / 7.6))
        self.lines = textwrap.wrap(sub, chars) if sub else []
        n = len(self.lines)
        base = 58 if n == 0 else 56 + 19 * (n - 1) + 22
        if tag:
            base += 6
        self.h = h or base
        self.sub = sub

    @property
    def cx(self):
        return self.x + self.w / 2.0

    @property
    def cy(self):
        return self.y + self.h / 2.0

    @property
    def bottom(self):
        return self.y + self.h

    @property
    def right(self):
        return self.x + self.w

    def anchor(self, side, frac=0.5):
        if side == "r":
            return (self.right, self.y + self.h * frac)
        if side == "l":
            return (self.x, self.y + self.h * frac)
        if side == "t":
            return (self.x + self.w * frac, self.y)
        return (self.x + self.w * frac, self.bottom)

    def draw(self):
        dash = ' stroke-dasharray="6 6"' if self.dashed else ""
        b = '<rect x="%.1f" y="%.1f" width="%d" height="%.1f" rx="14" fill="%s" stroke="%s" stroke-width="2"%s/>' % (self.x, self.y, self.w, self.h, self.fill, self.color, dash)
        ty = self.y + 31 + (6 if self.tag else 0)
        if self.tag:
            b += t(self.x + 16, self.y + 22, self.tag, 12, self.color, 700, mono=True, extra='letter-spacing="2"')
        b += t(self.x + self.w / 2.0, ty, self.title, self.tsize, C["text"], 700, "middle")
        for i, ln in enumerate(self.lines):
            b += t(self.x + self.w / 2.0, ty + 24 + i * 19, ln, 15, C["muted"], 400, "middle")
        return b


class Flow:
    def __init__(self, w, h, title):
        self.w, self.h, self.title = w, h, title
        self.nodes = {}
        self.bg = []
        self.edges = []
        self.labels = []
        self.fg = []
        self.css = ""
        self.defs = ""

    def group(self, x, y, w, h, label, color=None):
        color = color or C["step"]
        self.bg.append('<rect x="%d" y="%d" width="%d" height="%d" rx="18" fill="#ffffff" fill-opacity=".02" stroke="%s" stroke-width="1.6" stroke-dasharray="3 7" stroke-opacity=".8"/>' % (x, y, w, h, color))
        self.bg.append(t(x + 18, y + 24, label, 13, color, 700, mono=True, extra='letter-spacing="3"'))

    def node(self, id_, x, y, w, title, sub=None, **kw):
        n = Node(id_, x, y, w, title, sub, **kw)
        self.nodes[id_] = n
        return n

    def text(self, x, y, s, size=15, fill=None, weight=400, anchor="start", mono=False, wrap=None, line=None):
        if wrap:
            lines = textwrap.wrap(s, wrap)
            step = line or int(size * 1.45)
            for i, ln in enumerate(lines):
                self.fg.append(t(x, y + i * step, ln, size, fill or C["muted"], weight, anchor, mono))
            return len(lines)
        self.fg.append(t(x, y, s, size, fill or C["muted"], weight, anchor, mono))
        return 1

    def pill(self, x, y, label, color, size=14):
        w = int(len(label) * size * 0.6 + 30)
        self.fg.append('<rect x="%d" y="%d" width="%d" height="30" rx="15" fill="%s" fill-opacity=".12" stroke="%s" stroke-width="1.6"/>' % (x, y, w, color, color))
        self.fg.append(t(x + w / 2.0, y + 20, label, size, color, 700, "middle"))
        return w

    def link(self, a, b, label=None, color=None, dashed=False, sides=None, flow=True, pts=None, lab=None, both=False, fa=0.5, fb=0.5):
        na, nb = self.nodes[a], self.nodes[b]
        color = color or C["teal"]
        if pts is None:
            if sides is None:
                dx, dy = nb.cx - na.cx, nb.cy - na.cy
                if abs(dx) * 0.55 >= abs(dy):
                    sides = ("r", "l") if dx > 0 else ("l", "r")
                else:
                    sides = ("b", "t") if dy > 0 else ("t", "b")
            p1 = na.anchor(sides[0], fa)
            p2 = nb.anchor(sides[1], fb)
            sa, sb = sides
            if sa in "rl" and sb in "rl":
                if abs(p1[1] - p2[1]) < 3:
                    pts = [p1, p2]
                else:
                    xm = (p1[0] + p2[0]) / 2.0
                    pts = [p1, (xm, p1[1]), (xm, p2[1]), p2]
            elif sa in "tb" and sb in "tb":
                if abs(p1[0] - p2[0]) < 3:
                    pts = [p1, p2]
                else:
                    ym = (p1[1] + p2[1]) / 2.0
                    pts = [p1, (p1[0], ym), (p2[0], ym), p2]
            elif sa in "rl":
                pts = [p1, (p2[0], p1[1]), p2]
            else:
                pts = [p1, (p1[0], p2[1]), p2]
        d = "M" + " L".join("%.1f %.1f" % p for p in pts)
        cls = ' class="fl"' if flow else ""
        dash = "" if flow else ' stroke-dasharray="5 6"'
        ms = ' marker-start="url(#arr)"' if both else ""
        self.edges.append('<path d="%s" stroke="%s" stroke-width="2.2" fill="none" marker-end="url(#arr)"%s%s%s/>' % (d, color, ms, cls, dash))
        if label:
            if lab is None:
                mid = len(pts) // 2
                p, q = pts[mid - 1], pts[mid]
                lab = ((p[0] + q[0]) / 2.0, (p[1] + q[1]) / 2.0)
            w = int(len(label) * 7.4 + 16)
            self.labels.append('<rect x="%.1f" y="%.1f" width="%d" height="22" rx="11" fill="%s" fill-opacity=".92" stroke="%s" stroke-opacity=".6"/>' % (lab[0] - w / 2.0, lab[1] - 11, w, C["bg0"], color))
            self.labels.append(t(lab[0], lab[1] + 5, label, 13, color, 600, "middle", True))

    def render(self):
        body = "".join(self.bg) + "".join(self.edges) + "".join(n.draw() for n in self.nodes.values()) + "".join(self.labels) + "".join(self.fg)
        return svg(self.w, self.h, body, self.title, defs=self.defs, css=self.css)


def tr(lang, en, es):
    return en if lang == "en" else es
