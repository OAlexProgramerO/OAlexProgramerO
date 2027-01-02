"""Refresh versions and commit counts from the public repositories' Git tags."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

from versions import version

ROOT = Path(__file__).resolve().parent.parent
REPOS = ("pqrs-flow", "wifi-tunja-smart-predictor", "sentinel-soc")


def git(*args):
    return subprocess.check_output(("git",) + args, text=True)


def read(name):
    with tempfile.TemporaryDirectory() as d:
        git("clone", "-q", "--bare", "--filter=blob:none", "https://github.com/OAlexProgramerO/%s.git" % name, d)
        out = git("-C", d, "for-each-ref", "refs/tags", "--sort=v:refname", "--sort=creatordate",
                  "--format=%(refname:short) %(creatordate:short)")
        tags = [line.split() for line in out.splitlines() if re.match(r"v\d+\.\d+\.\d+ ", line)]
        return {"commits": int(git("-C", d, "rev-list", "--count", "HEAD")), "tags": tags}


def main():
    data = {name: read(name) for name in REPOS}  # any failure keeps the previous files
    (ROOT / "tools/releases.json").write_text(json.dumps(data) + "\n")
    path = ROOT / "portfolio.json"
    portfolio = json.loads(path.read_text())
    for p in portfolio["projects"]:
        if p["id"] in data:
            p["version"] = version(p["id"])
    path.write_text(json.dumps(portfolio, indent=2, ensure_ascii=False) + "\n")
    print({name: version(name) for name in REPOS})


if __name__ == "__main__":
    main()
