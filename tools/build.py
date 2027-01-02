import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagrams
import docs
import graphics
import hud
import overview
import tracker
import epic
import iso
import cases
import portal
import site_data
import detail
import deep_pqrs
import deep_wifi

ROOT = Path(__file__).resolve().parent.parent


def write(path, content):
    if str(path).endswith(".md"):
        content = re.sub(r"\n{3,}", "\n\n", content).rstrip() + "\n"
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def write_once(path, content):
    if not (ROOT / path).exists():
        write(path, content)


def main():
    data = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"))
    graphics.TERMS.update(data.get("terms", {}))
    epic.build(write)
    cases.build(write)
    portal.build(write)
    site_data.build(write)
    detail.build(write, json.loads((Path(__file__).resolve().parent.parent / "portfolio.json").read_text())["projects"])
    write("assets/en/epic/system-map-mobile.svg", iso.system_map_mobile())
    write("assets/en/epic/system-map.svg", iso.system_map())
    write("assets/en/repo-tracker.svg", tracker.repo_tracker())
    for lang in ("en", "es"):
        L = docs.LBL[lang]
        a = "assets/%s/" % lang
        write(a + "banner.svg", hud.banner(lang, data))
        write(a + "terminal.svg", hud.terminal(data, lang, L))
        write(a + "divider.svg", hud.git_graph(lang, L["divider"]))
        write(a + "footer.svg", hud.footer(data, lang))
        write(a + "orbit.svg", hud.orbit(data, lang, L))
        for key, lk, color in (("featured", "featured", "teal"), ("playbook", "playbook", "sky"), ("live", "live", "green"), ("dev", "dev", "amber"), ("roadmap", "road", "violet"), ("universe", "universe", "teal"), ("stack", "stack", "sky")):
            write(a + "header-%s.svg" % key, hud.header(L[lk], L[lk + "_sub"], graphics.C[color]))
        write(a + "stack-map.svg", graphics.stack_map(data, lang, L)[0])
        write(a + "header-evidence.svg", hud.header(L["evidence"], L["evidence_sub"], graphics.C["sky"]))
        write(a + "evidence.svg", overview.evidence_matrix(data, lang, L))
        write(a + "toolwall.svg", overview.tools_wall(data, lang, L))
        write(a + "header-tools.svg", hud.header(L["tw_header"], L["tw_sub"], graphics.C["teal"]))
        write(a + "coverage.svg", overview.coverage(data, lang, L))
        write(a + "radar.svg", overview.radar(data, lang, L))
        write(a + "board.svg", overview.roadmap_board(data, lang, L))
        write(a + "diagrams/portfolio-system.svg", overview.system_diagram(lang, L))
        for mod in (deep_pqrs, deep_wifi):
            for key, fn in mod.ALL.items():
                write(a + "diagrams/%s.svg" % key, fn(lang))
        for i, topic in enumerate(data["playbook"]):
            write(a + "cards/play-%s.svg" % topic["id"], hud.playbook_card(topic, i, lang))
        for p in data["projects"]:
            card = graphics.card_big if p["section"] == "featured" else graphics.card_small
            write(a + "cards/%s.svg" % p["id"], card(p, lang, L))
            if p.get("stats"):
                write(a + "stats/%s.svg" % p["id"], graphics.stats_strip(p, lang))
            if p.get("anatomy"):
                write(a + "anatomy/%s.svg" % p["id"], overview.anatomy(p, lang, L))
            if p.get("arch"):
                write(a + "arch/%s.svg" % p["id"], overview.arch_sketch(p, lang, L))
            if p["section"] != "featured":
                write("roadmap/%s/README%s.md" % (p["id"], docs.sfx(lang)), docs.brief(p, lang, data))
        write("README%s.md" % docs.sfx(lang), docs.readme(data, lang))
        write("roadmap/README%s.md" % docs.sfx(lang), docs.roadmap_index(data, lang))
        write(a + "diagrams/pqrs-architecture.svg", diagrams.pqrs_architecture(lang))
        write(a + "diagrams/pqrs-lifecycle.svg", diagrams.pqrs_lanes(lang))
        write(a + "diagrams/pqrs-versions.svg", diagrams.pqrs_versions(lang))
        write(a + "diagrams/wifi-pipeline.svg", diagrams.wifi_pipeline(lang))
        write(a + "diagrams/wifi-evolution.svg", diagrams.wifi_evolution(lang))
        write_once("assets/generated/%s/stats.svg" % lang, hud.stats_svg(lang, None))
    write_once("assets/generated/snake.svg", hud.snake_placeholder())
    write_once("assets/generated/contrib-3d.svg", hud.contrib3d_placeholder())
    write_once("assets/generated/activity.json", '{\n  "updated": "",\n  "items": []\n}\n')
    write("tools/create_roadmap_issues.sh", docs.issues_script(data))
    write("assets/ticker.svg", overview.ticker(data))
    for kind in ("profile", "pqrs-flow", "wifi-tunja-smart-predictor"):
        write("assets/social/%s.svg" % kind, hud.social(kind, data))
    print("build complete")


if __name__ == "__main__":
    main()
