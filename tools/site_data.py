"""Data for the interactive site, derived from the same sources as the README."""
import json
from pathlib import Path

from cases import CASES
from versions import version

ROOT = Path(__file__).resolve().parent.parent
PLANNED_LAYERS = {"sentinel-soc": ["Event ingestion", "Detection rules", "Alerts and cases"]}


def build(write):
    releases = json.loads((ROOT / "tools/releases.json").read_text())
    portfolio = json.loads((ROOT / "portfolio.json").read_text(encoding="utf-8"))
    chips = {p["id"]: p["chips"] for p in portfolio["projects"]}
    projects = [{
        "id": slug, "name": c["name"].replace("Tunja Smart ", ""), "version": version(slug), "status": c["status"].split(" · ")[0],
        "color": c["color"], "pitch": c["pitch"], "problem": c["problem"], "chips": chips[slug],
        "flow": c["flow"], "planned": PLANNED_LAYERS.get(slug, []), "decisions": c["decisions"],
        "security": [s.replace("`", "") for s in c["security"]], "quality": c["quality"], "limits": c["limits"],
        "commits": releases[slug]["commits"], "tags": releases[slug]["tags"],
    } for slug, c in CASES.items()]
    upcoming = [{"name": p["name"], "tagline": p["tagline"]["en"]} for p in portfolio["projects"] if p["status"] == "planned" or p["id"] == "retail-pulse"]
    write("site/src/data.json", json.dumps({"projects": projects, "upcoming": upcoming}, indent=1, ensure_ascii=False) + "\n")
