import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import hud

API = "https://api.github.com"
ROOT = Path(__file__).resolve().parent.parent


def call(path, token, headers=False):
    h = {"Accept": "application/vnd.github+json", "User-Agent": "portfolio-stats"}
    if token:
        h["Authorization"] = "Bearer " + token
    req = urllib.request.Request(API + path, headers=h)
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.loads(resp.read().decode("utf-8"))
        return (body, resp.headers) if headers else body


def commit_count(owner, repo, branch, token):
    body, hdr = call("/repos/%s/%s/commits?per_page=1&sha=%s" % (owner, repo, branch), token, True)
    link = hdr.get("Link", "")
    for part in link.split(","):
        if 'rel="last"' in part:
            m = re.search(r"[?&]page=(\d+)", part)
            if m:
                return int(m.group(1))
    return len(body)


def collect(owner, token):
    repos, page = [], 1
    while True:
        batch = call("/users/%s/repos?per_page=100&type=owner&page=%d" % (owner, page), token)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    repos = [r for r in repos if not r["fork"] and r["name"].lower() != owner.lower()]
    langs = {}
    commits = 0
    for r in repos:
        for name, n in call("/repos/%s/%s/languages" % (owner, r["name"]), token).items():
            langs[name] = langs.get(name, 0) + n
        commits += commit_count(owner, r["name"], r["default_branch"], token)
    total = float(sum(langs.values())) or 1.0
    top = sorted(langs.items(), key=lambda kv: kv[1], reverse=True)[:5]
    return {
        "repos": len(repos),
        "stars": sum(r["stargazers_count"] for r in repos),
        "commits": commits,
        "languages": len(langs),
        "top": [(n, 100.0 * b / total) for n, b in top],
    }


def main():
    owner = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "")
    token = os.environ.get("GITHUB_TOKEN", "")
    if not owner:
        print("owner required")
        return
    try:
        data = collect(owner, token)
    except (urllib.error.URLError, urllib.error.HTTPError, ValueError, KeyError) as exc:
        print("stats not refreshed:", exc)
        return
    for lang in ("en", "es"):
        out = ROOT / "assets" / "generated" / lang / "stats.svg"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(hud.stats_svg(lang, data), encoding="utf-8", newline="\n")
    print("stats refreshed:", json.dumps(data))


if __name__ == "__main__":
    main()
