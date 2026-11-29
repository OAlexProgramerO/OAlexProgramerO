import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagrams
import docs
import graphics
import hud

ROOT = Path(__file__).resolve().parent.parent


def write(path, content):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def write_once(path, content):
    if not (ROOT / path).exists():
        write(path, content)


def main():
    data = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"))
    graphics.TERMS.update(data.get("terms", {}))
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
        for i, topic in enumerate(data["playbook"]):
            write(a + "cards/play-%s.svg" % topic["id"], hud.playbook_card(topic, i, lang))
        for p in data["projects"]:
            card = graphics.card_big if p["section"] == "featured" else graphics.card_small
            write(a + "cards/%s.svg" % p["id"], card(p, lang, L))
            if p.get("stats"):
                write(a + "stats/%s.svg" % p["id"], graphics.stats_strip(p, lang))
            if p["section"] != "featured":
                write("roadmap/%s/README%s.md" % (p["id"], docs.sfx(lang)), docs.brief(p, lang))
        write("README%s.md" % docs.sfx(lang), docs.readme(data, lang))
        write("roadmap/README%s.md" % docs.sfx(lang), docs.roadmap_index(data, lang))
        write(a + "diagrams/pqrs-architecture.svg", diagrams.pqrs_architecture(lang))
        write(a + "diagrams/pqrs-lifecycle.svg", diagrams.pqrs_lanes(lang))
        write(a + "diagrams/pqrs-versions.svg", diagrams.pqrs_versions(lang))
        write(a + "diagrams/wifi-pipeline.svg", diagrams.wifi_pipeline(lang))
        write(a + "diagrams/wifi-evolution.svg", diagrams.wifi_evolution(lang))
        write_once("assets/generated/%s/stats.svg" % lang, hud.stats_svg(lang, None))
    write_once("assets/generated/snake.svg", hud.snake_placeholder())
    print("build complete")


if __name__ == "__main__":
    main()
