import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagrams
import docs
import graphics

ROOT = Path(__file__).resolve().parent.parent


def write(path, content):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")


def main():
    data = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"))
    graphics.TERMS.update(data.get("terms", {}))
    for lang in ("en", "es"):
        L = docs.LBL[lang]
        a = "assets/%s/" % lang
        write(a + "banner.svg", graphics.banner(lang, data))
        write(a + "header-featured.svg", graphics.header(L["featured"], L["featured_sub"], graphics.C["teal"]))
        write(a + "header-dev.svg", graphics.header(L["dev"], L["dev_sub"], graphics.C["amber"]))
        write(a + "header-roadmap.svg", graphics.header(L["road"], L["road_sub"], graphics.C["violet"]))
        write(a + "header-stack.svg", graphics.header(L["stack"], L["stack_sub"], graphics.C["sky"]))
        write(a + "wave.svg", graphics.wave(lang, data))
        write(a + "stack-map.svg", graphics.stack_map(data, lang, L)[0])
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
    print("build complete")


if __name__ == "__main__":
    main()
