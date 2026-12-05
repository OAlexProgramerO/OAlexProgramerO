import math
import iconkit
from svgkit import C, svg, t, chips, chip_w, dot_bg, glow, STATUS_COLOR
from flowkit import Flow, tr

SHORT = {"pqrs-flow": "PQRS Flow", "wifi-tunja-smart-predictor": "WiFi Tunja", "sentinel-soc": "sentinel-soc", "retail-pulse": "retail-pulse"}


def tname(s, lang, d):
    return d.get("terms", {}).get(s, s) if lang == "es" else s


def evidence_matrix(d, lang, L):
    cols = ["pqrs-flow", "wifi-tunja-smart-predictor", "sentinel-soc", "retail-pulse"]
    xs = [530, 650, 770, 890]
    rows = d["evidence"]
    h = 150 + len(rows) * 38 + 24
    css = ""
    b = ""
    lx = 30
    for key, label in (("proven", L["ev_proven"]), ("partial", L["ev_partial"]), ("building", L["ev_building"]), ("next", L["ev_next"])):
        if key == "proven":
            b += '<circle cx="%d" cy="32" r="10" fill="%s" fill-opacity=".18" stroke="%s" stroke-width="2"/><path d="M%d 32 l4 5 l8 -10" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>' % (lx + 10, C["sky"], C["sky"], lx + 4, C["sky"])
        elif key == "partial":
            b += '<circle cx="%d" cy="32" r="10" fill="none" stroke="%s" stroke-width="2"/><path d="M%d 22 a10 10 0 0 0 0 20 z" fill="%s"/>' % (lx + 10, C["sky"], lx + 10, C["sky"])
        elif key == "building":
            b += '<circle class="p" cx="%d" cy="32" r="8" fill="%s"/>' % (lx + 10, C["amber"])
        else:
            b += '<rect x="%d" y="22" width="30" height="20" rx="10" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="4 4"/>' % (lx, C["violet"])
        w = 30 if key == "next" else 20
        b += t(lx + w + 10, 38, label, 16, C["muted"], 600)
        lx += w + 10 + int(len(label) * 8.6) + 34
    b += '<line x1="30" y1="70" x2="1170" y2="70" stroke="%s"/>' % C["line"]
    b += t(30, 118, L["ev_skill"], 15, C["teal"], 700, mono=True, extra='letter-spacing="2"')
    for i, pid in enumerate(cols):
        p = next(p for p in d["projects"] if p["id"] == pid)
        col = STATUS_COLOR[p["status"]]
        b += '<circle cx="%d" cy="96" r="5" fill="%s"/>' % (xs[i] - 40 + 0, col) if False else ""
        b += t(xs[i], 112, SHORT[pid], 15, C["text"], 700, "middle")
        b += '<rect x="%d" y="122" width="60" height="4" rx="2" fill="%s"/>' % (xs[i] - 30, col)
    b += t(1085, 112, L["ev_nextcol"], 15, C["violet"], 700, "middle")
    b += '<rect x="1025" y="122" width="60" height="4" rx="2" fill="%s" transform="translate(30,0)"/>' % C["violet"]
    for r, row in enumerate(rows):
        y = 144 + r * 38
        if r % 2 == 0:
            b += '<rect x="20" y="%d" width="1160" height="38" rx="10" fill="#ffffff" fill-opacity=".035"/>' % y
        b += '<g class="tr" style="animation-delay:%.2fs">' % (r * 0.05)
        b += t(34, y + 25, row["label"][lang], 17, C["text"], 500)
        for i, pid in enumerate(cols):
            st = row["cells"].get(pid)
            cx, cy = xs[i], y + 19
            if st == "proven":
                b += '<circle cx="%d" cy="%d" r="11" fill="%s" fill-opacity=".18" stroke="%s" stroke-width="2"/><path d="M%d %d l4 5 l8 -10" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>' % (cx, cy, C["sky"], C["sky"], cx - 6, cy, C["sky"])
            elif st == "partial":
                b += '<circle cx="%d" cy="%d" r="11" fill="none" stroke="%s" stroke-width="2"/><path d="M%d %d a11 11 0 0 0 0 22 z" fill="%s"/>' % (cx, cy, C["sky"], cx, cy - 11, C["sky"])
            elif st == "building":
                b += '<circle class="p" cx="%d" cy="%d" r="8" fill="%s"/>' % (cx, cy, C["amber"])
            else:
                b += '<circle cx="%d" cy="%d" r="2.5" fill="%s"/>' % (cx, cy, C["dim"])
        nxt = row.get("next")
        if nxt:
            wd = int(len(nxt) * 7.9 + 24)
            b += '<rect x="%d" y="%d" width="%d" height="26" rx="13" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="4 4"/>' % (1085 - wd / 2, y + 6, wd, C["violet"])
            b += t(1085, y + 24, nxt, 13, C["violet"], 600, "middle", True)
        b += "</g>"
    return svg(1200, h, b, L["evidence"], css=css)


def _counts(d):
    items = [it for cat in d["stack"] for it in cat["items"]]
    return {s: sum(1 for it in items if it["status"] == s) for s in ("proven", "building", "planned")}, len(items)


def coverage(d, lang, L):
    counts, total = _counts(d)
    cols = {"proven": C["sky"], "building": C["amber"], "planned": C["violet"]}
    cx, cy, r = 160, 180, 84
    circ = 2 * math.pi * r
    css = ""
    b = t(32, 48, "// " + L["cov_title"], 15, C["teal"], 700, mono=True, extra='letter-spacing="3"')
    b += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="28"/>' % (cx, cy, r, C["panel"])
    off = 0.0
    for i, s in enumerate(("proven", "building", "planned")):
        ln = circ * counts[s] / float(total)
        css += "@keyframes dn%d{from{stroke-dasharray:0 %.1f}to{stroke-dasharray:%.1f %.1f}}" % (i, circ, max(ln - 3, 0), circ)
        b += '<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="28" stroke-dasharray="%.1f %.1f" stroke-dashoffset="%.1f" transform="rotate(-90 %d %d)" style="animation:dn%d 2.2s ease-out both;animation-delay:%.1fs"/>' % (cx, cy, r, cols[s], max(ln - 3, 0), circ, -off, cx, cy, i, i * 0.5)
        off += ln
    b += t(cx, cy + 6, str(total), 40, C["text"], 800, "middle", True)
    b += t(cx, cy + 32, L["cov_techs"], 15, C["muted"], 600, "middle")
    y = 120
    for s in ("proven", "building", "planned"):
        b += '<circle cx="320" cy="%d" r="7" fill="%s"/>' % (y, cols[s])
        b += t(340, y + 6, L["cov_" + s], 16, C["text"], 600)
        b += t(340, y + 30, "%d  ·  %d%%" % (counts[s], round(100.0 * counts[s] / total)), 15, C["muted"], 400, mono=True)
        y += 62
    b += '<line x1="32" y1="318" x2="568" y2="318" stroke="%s"/>' % C["line"]
    b += t(32, 350, "// " + L["cov_bycat"], 15, C["teal"], 700, mono=True, extra='letter-spacing="3"')
    y = 378
    for cat in d["stack"]:
        its = cat["items"]
        n = len(its)
        b += t(32, y + 18, cat["name"][lang], 16, C["text"], 600)
        x = 250
        bw = 318.0
        b += '<g class="sx" style="animation:sx 2.4s ease-out both">'
        for s in ("proven", "building", "planned"):
            k = sum(1 for it in its if it["status"] == s)
            if not k:
                continue
            w = bw * k / n
            b += '<rect x="%.1f" y="%d" width="%.1f" height="22" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y + 2, max(w - 2, 1), cols[s], C["bg0"])
            x += w
        b += "</g>"
        b += t(568, y + 40, "%d / %d" % (sum(1 for it in its if it["status"] == "proven"), n), 13, C["muted"], 400, "end", True)
        y += 54
    return svg(600, y + 10, b, L["cov_title"], css=css)


def radar(d, lang, L):
    status = {it["name"]: it["status"] for cat in d["stack"] for it in cat["items"]}
    axes = d["radar"]
    n = len(axes)
    cx, cy, R = 312, 300, 150
    css = "@keyframes rg{from{transform:scale(.04);opacity:.2}to{transform:scale(1);opacity:1}}.pg{transform-box:view-box;transform-origin:%dpx %dpx;animation:rg 2.6s ease-out both}" % (cx, cy)
    b = t(32, 48, "// " + L["radar_title"], 15, C["teal"], 700, mono=True, extra='letter-spacing="3"')

    def pt(k, frac):
        a = math.radians(-90 + k * 360.0 / n)
        return cx + R * frac * math.cos(a), cy + R * frac * math.sin(a)

    for frac in (0.25, 0.5, 0.75, 1.0):
        pts = " ".join("%.1f,%.1f" % pt(k, frac) for k in range(n))
        b += '<polygon points="%s" fill="none" stroke="%s" stroke-width="1.4"%s/>' % (pts, C["step"], ' stroke-dasharray="4 5"' if frac < 1 else "")
    for k in range(n):
        x, y = pt(k, 1.0)
        b += '<line x1="%d" y1="%d" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.2"/>' % (cx, cy, x, y, C["step"])
    prov, both_ = [], []
    for ax in axes:
        its = [i for i in ax["items"] if i in status]
        tot = float(len(its)) or 1.0
        p = sum(1 for i in its if status[i] == "proven") / tot
        bl = sum(1 for i in its if status[i] in ("proven", "building")) / tot
        prov.append(max(p, 0.03))
        both_.append(max(bl, 0.03))
    pa = " ".join("%.1f,%.1f" % pt(k, prov[k]) for k in range(n))
    pb = " ".join("%.1f,%.1f" % pt(k, both_[k]) for k in range(n))
    b += '<g class="pg"><polygon points="%s" fill="%s" fill-opacity=".12" stroke="%s" stroke-width="2.5" stroke-dasharray="6 5"/>' % (pb, C["amber"], C["amber"])
    b += '<polygon points="%s" fill="%s" fill-opacity=".3" stroke="%s" stroke-width="3"/>' % (pa, C["sky"], C["sky"])
    for k in range(n):
        x, y = pt(k, prov[k])
        b += '<circle cx="%.1f" cy="%.1f" r="5" fill="%s"/>' % (x, y, C["sky"])
    b += "</g>"
    for k, ax in enumerate(axes):
        x, y = pt(k, 1.0)
        a = math.radians(-90 + k * 360.0 / n)
        lx, ly = cx + (R + 24) * math.cos(a), cy + (R + 24) * math.sin(a)
        anchor = "middle" if abs(math.cos(a)) < 0.3 else ("start" if math.cos(a) > 0 else "end")
        b += t(lx, ly + 5, ax["axis"][lang], 16, C["text"], 600, anchor)
    ly = 560
    for lab, col, dash in ((L["radar_proven"], C["sky"], False), (L["radar_build"], C["amber"], True), (L["radar_target"], C["step"], False)):
        b += '<line x1="32" y1="%d" x2="62" y2="%d" stroke="%s" stroke-width="3"%s/>' % (ly, ly, col, ' stroke-dasharray="6 5"' if dash else "")
        b += t(74, ly + 5, lab, 15, C["muted"], 600)
        ly += 26
    return svg(600, 650, b, L["radar_title"], css=css)


def anatomy(p, lang, L):
    b = ""
    y = 22
    color = STATUS_COLOR[p["status"]]
    css = ""
    palette = (C["sky"], C["teal"], C["violet"], C["rose"], C["green"], C["amber"])
    for i, layer in enumerate(p["anatomy"]):
        col = palette[i % len(palette)]
        ch, rows = chips([tname(x, lang, {"terms": {}}) for x in layer["items"]], 270, y + 16, 1166, 14, row_h=42, fill="#1d1042", stroke=col, color="#f5f3ff")
        h = 32 + rows * 42 + (0 if rows else 0)
        b += '<g class="tr" style="animation-delay:%.2fs"><rect x="24" y="%d" width="1152" height="%d" rx="14" fill="%s" stroke="%s" stroke-opacity=".6" stroke-width="1.6"/>' % (i * 0.12, y, h, C["card0"], col)
        b += '<rect x="24" y="%d" width="8" height="%d" rx="4" fill="%s"/>' % (y, h, col)
        b += t(52, y + h / 2.0 + 6, layer["layer"][lang], 19, C["text"], 700)
        b += ch + "</g>"
        y += h + 12
    return svg(1200, y + 6, b, "%s anatomy" % p["name"], css=css)


def roadmap_board(d, lang, L):
    phases = (("now", L["ph_now"], L["ph_now_sub"], C["sky"]), ("next", L["ph_next"], L["ph_next_sub"], C["amber"]), ("later", L["ph_later"], L["ph_later_sub"], C["violet"]))
    cw, gap, x0 = 340, 60, 30
    pos = {}
    b = ""
    maxn = 0
    for ci, (key, title, sub, col) in enumerate(phases):
        x = x0 + ci * (cw + gap)
        projs = [p for p in d["projects"] if p.get("phase") == key]
        maxn = max(maxn, len(projs))
        b += '<rect x="%d" y="24" width="%d" height="6" rx="3" fill="%s"/>' % (x, cw, col)
        b += t(x, 64, title, 26, C["text"], 800)
        b += t(x + cw, 64, sub, 14, C["muted"], 600, "end", True)
        for k, p in enumerate(projs):
            y = 118 + k * 114
            pos[p["id"]] = (x, y)
            sc = STATUS_COLOR[p["status"]]
            b += '<g class="tr" style="animation-delay:%.2fs"><rect x="%d" y="%d" width="%d" height="98" rx="14" fill="%s" stroke="%s" stroke-width="2"%s/>' % ((ci * 3 + k) * 0.08, x, y, cw, C["panel"], sc, ' stroke-dasharray="6 5"' if p["status"] == "planned" else "")
            b += '<circle %s cx="%d" cy="%d" r="6" fill="%s"/>' % ('class="p"' if p["status"] == "building" else "", x + 22, y + 28, sc)
            b += t(x + 38, y + 34, p["name"], 19, C["text"], 700, mono=True)
            eff = p.get("effort", "")
            if eff:
                b += '<rect x="%d" y="%d" width="40" height="24" rx="12" fill="none" stroke="%s" stroke-width="1.6"/>' % (x + cw - 56, y + 14, sc)
                b += t(x + cw - 36, y + 31, eff, 14, sc, 700, "middle", True)
            lab = " · ".join(tname(c, lang, d) for c in p["chips"])
            if len(lab) > 40:
                lab = lab[:37] + "..."
            b += t(x + 22, y + 64, lab, 14, C["muted"], 400, mono=True)
            lab2 = (p["version"] + "  " if p.get("version") else "") + L[p["status"]]
            b += t(x + 22, y + 86, lab2, 13, sc, 600) + "</g>"
    ch = 118 + maxn * 114 + 40
    for i, (a, bb) in enumerate(d["dependencies"]):
        if a not in pos or bb not in pos:
            continue
        x1, y1 = pos[a][0] + cw, pos[a][1] + 49
        x2, y2 = pos[bb][0], pos[bb][1] + 49
        g1 = x1 + 18 + i * 7
        if x2 - x1 > cw + gap + 10:
            g2 = x2 - 18 - (i % 3) * 7
            chan = 96
            path = "M%d %d L%d %d L%d %d L%d %d L%d %d L%d %d" % (x1, y1, g1, y1, g1, chan, g2, chan, g2, y2, x2, y2)
        else:
            path = "M%d %d L%d %d L%d %d L%d %d" % (x1, y1, g1, y1, g1, y2, x2, y2)
        b += '<path class="fl" d="%s" stroke="%s" stroke-width="2.2" fill="none" marker-end="url(#arr)" stroke-opacity=".9"/>' % (path, C["teal"])
    b += t(600, ch - 6, L["ph_note"], 15, C["muted"], 600, "middle")
    return svg(1200, ch + 10, b, L["road"])


def ticker(d):
    items = [(it["name"], it["status"]) for cat in d["stack"] for it in cat["items"]]
    cols = {"proven": C["sky"], "building": C["amber"], "planned": C["violet"]}
    xs = []
    x = 20
    for name, st in items:
        ic = iconkit.has(name)
        w = int(len(name) * 9.6 + 56) + (4 if ic else 0)
        xs.append((x, w, name, st, ic))
        x += w + 10
    total = x
    css = "@keyframes tk{to{transform:translateX(-%dpx)}}.tk{animation:tk %ds linear infinite}" % (total, max(30, total // 55))

    def run(off):
        out = ""
        for (x_, w, name, st, ic) in xs:
            col = cols[st]
            fill = "none" if st == "planned" else C["card0"]
            dash = ' stroke-dasharray="4 4"' if st == "planned" else ""
            mark = iconkit.icon(name, 12, 24, 18) if ic else '<circle cx="20" cy="33" r="5" fill="%s"/>' % col
            out += '<g transform="translate(%d,0)"><rect x="0" y="16" width="%d" height="34" rx="17" fill="%s" stroke="%s" stroke-width="1.8"%s/>%s%s</g>' % (x_ + off, w, fill, col, dash, mark, t(38 if ic else 34, 39, name, 16, C["text"] if st != "planned" else C["muted"], 600))
        return out

    b = '<g class="tk">%s%s</g>' % (run(0), run(total))
    b += '<rect x="0" y="0" width="90" height="66" fill="url(#fadel)"/><rect x="1110" y="0" width="90" height="66" fill="url(#fader)"/>'
    defs = '<linearGradient id="fadel" x1="0" x2="1"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/></linearGradient><linearGradient id="fader" x1="0" x2="1"><stop offset="0" stop-color="%s" stop-opacity="0"/><stop offset="1" stop-color="%s"/></linearGradient>' % (C["bg0"], C["bg0"], C["bg0"], C["bg0"])
    return svg(1200, 66, b, "stack ticker", defs=defs, css=css)


def tools_wall(d, lang, L):
    items = d["toolwall"]
    cols = 6
    tw, th, gx, gy = 176, 168, 14, 16
    rows = (len(items) + cols - 1) // cols
    w = 1200
    h = 78 + rows * (th + gy) + 14
    b = t(32, 46, "// " + L["tw_title"], 15, C["teal"], 700, mono=True, extra='letter-spacing="3"')
    x0 = (w - (cols * tw + (cols - 1) * gx)) / 2.0
    for i, it in enumerate(items):
        r, c = divmod(i, cols)
        x = x0 + c * (tw + gx)
        y = 70 + r * (th + gy)
        slug = it["slug"]
        col = iconkit.color_for(slug) if slug in iconkit.DATA else C["teal"]
        b += '<g class="tr" style="animation-delay:%.2fs"><rect x="%.1f" y="%d" width="%d" height="%d" rx="16" fill="url(#cg)" stroke="%s" stroke-opacity=".55" stroke-width="1.8"/>' % (i * 0.06, x, y, tw, th, col)
        b += '<g class="f" style="animation-delay:-%.1fs">%s</g>' % ((i * 0.7) % 5, iconkit.raw(slug, x + tw / 2.0 - 24, y + 22, 48, col))
        b += t(x + tw / 2.0, y + 98, it["name"], 17, C["text"], 700, "middle")
        from textwrap import wrap
        for j, ln in enumerate(wrap(it["role"][lang], 22)[:2]):
            b += t(x + tw / 2.0, y + 122 + j * 18, ln, 13, C["muted"], 400, "middle")
        b += "</g>"
    return svg(w, h, b, L["tw_title"])


def arch_sketch(p, lang, L):
    cols = p["arch"]
    n = len(cols)
    maxr = max(len(c) for c in cols)
    h = 100 + maxr * 80 + 30
    f = Flow(1200, h, "%s %s" % (p["name"], L["sketch"]))
    f.fg.append(t(40, 46, "// " + L["sketch"], 14, C["teal"], 700, mono=True, extra='letter-spacing="3"'))
    widths = [max(170, int(max(len(l) for l in labels) * 9.6 + 48)) for labels in cols]
    gap = (1120 - sum(widths)) / float(max(n - 1, 1))
    ids = []
    x = 40.0
    for ci, labels in enumerate(cols):
        w = widths[ci]
        total = len(labels) * 56 + (len(labels) - 1) * 24
        y0 = 70 + (maxr * 80 - total) / 2.0
        colid = []
        for ri, lab in enumerate(labels):
            nid = "n%d_%d" % (ci, ri)
            color = C["sky"] if ci == 0 else (C["amber"] if ci == n - 1 else C["teal"])
            f.node(nid, x, y0 + ri * 80, w, lab, None, color=color, h=56, tsize=16)
            colid.append(nid)
        ids.append(colid)
        x += w + gap
    for ci in range(n - 1):
        a_, b_ = ids[ci], ids[ci + 1]
        if len(a_) * len(b_) <= 4:
            pairs = [(x, y) for x in a_ for y in b_]
        else:
            pairs = [(a_[min(i, len(a_) - 1)], b_[min(i, len(b_) - 1)]) for i in range(max(len(a_), len(b_)))]
        for x, y in pairs:
            f.link(x, y, None, C["teal"], flow=True)
    return f.render()


def system_diagram(lang, L):
    f = Flow(1200, 680, tr(lang, "How this repository works", "Cómo funciona este repositorio"))
    f.node("json", 30, 210, 220, "portfolio.json", tr(lang, "the single source of truth", "la única fuente de verdad"), color=C["violet"])
    f.node("build", 300, 210, 240, "tools/build.py", tr(lang, "Python standard library only", "solo la librería estándar de Python"), color=C["teal"])
    f.node("rd", 590, 50, 270, "README.md  +  README.es.md", tr(lang, "profile page in two languages", "página de perfil en dos idiomas"), color=C["sky"], tsize=17)
    f.node("as", 590, 160, 270, "assets/en  +  assets/es", tr(lang, "banner, cards, diagrams, headers", "banner, tarjetas, diagramas, encabezados"), color=C["sky"], tsize=17)
    f.node("rm", 590, 270, 270, "roadmap/", tr(lang, "one brief per project, generated", "una ficha por proyecto, generada"), color=C["sky"], tsize=17)
    f.node("pj", 590, 380, 270, "projects/", tr(lang, "hand-written case studies, never overwritten", "casos de estudio escritos a mano, nunca se sobrescriben"), color=C["amber"], dashed=True, tsize=17)
    f.node("repo", 920, 210, 250, tr(lang, "Repository", "Repositorio"), tr(lang, "pushed from your PC", "subido desde tu PC"), color=C["teal"])
    f.node("pf", 920, 360, 250, tr(lang, "Profile page", "Página de perfil"), tr(lang, "README.md renders on your GitHub profile", "README.md se muestra en tu perfil de GitHub"), color=C["green"])
    f.link("json", "build", None, C["violet"])
    for k in ("rd", "as", "rm"):
        f.link("build", k)
    for k in ("rd", "as", "rm", "pj"):
        f.link(k, "repo", None, C["sky"], sides=("r", "l"))
    f.link("repo", "pf", None, C["green"], sides=("b", "t"))
    f.group(24, 500, 1152, 156, tr(lang, "GITHUB ACTIONS", "GITHUB ACTIONS"), C["amber"])
    f.node("a1", 50, 540, 330, "quality.yml", tr(lang, "rules, rebuild, Markdown lint, Mermaid syntax", "reglas, reconstrucción, lint de Markdown, sintaxis Mermaid"), color=C["amber"], tsize=17)
    f.node("a2", 420, 540, 390, "profile-data.yml", tr(lang, "daily: stats, activity, 3D calendar, snake", "a diario: estadísticas, actividad, calendario 3D, serpiente"), color=C["amber"], tsize=17)
    f.node("a3", 850, 540, 300, tr(lang, "assets/generated", "assets/generated"), tr(lang, "stats, activity, 3D calendar and snake committed back", "estadísticas, actividad, calendario 3D y serpiente se suben de vuelta"), color=C["amber"], tsize=17)
    f.link("a2", "a3", None, C["amber"])
    f.link("a3", "repo", None, C["amber"], dashed=True, pts=[(1150, 575), (1184, 575), (1184, 250), (1170, 250)])
    return f.render()
