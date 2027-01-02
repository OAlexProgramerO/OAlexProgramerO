"""Latest version of each public repository, read from tools/releases.json."""
import json
from pathlib import Path

MILESTONE = {("wifi-tunja-smart-predictor", "v1.0.0"): "V10.0.0"}


def version(slug):
    tags = json.loads((Path(__file__).parent / "releases.json").read_text())[slug]["tags"]
    return MILESTONE.get((slug, tags[-1][0]), tags[-1][0])
