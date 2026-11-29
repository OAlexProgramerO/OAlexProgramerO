import re
import sys
from pathlib import Path


def main():
    p = Path(sys.argv[1])
    if not p.exists():
        return
    s = p.read_text(encoding="utf-8")
    if 'id="snake-bg"' in s:
        return
    m = re.search(r"<svg[^>]*>", s)
    if not m:
        return
    vb = re.search(r'viewBox="([^"]+)"', m.group(0))
    x, y, w, h = (vb.group(1).replace(",", " ").split() + ["0", "0", "100%", "100%"])[:4] if vb else ("0", "0", "100%", "100%")
    rect = '<rect id="snake-bg" x="%s" y="%s" width="%s" height="%s" rx="16" fill="#07030f"/>' % (x, y, w, h)
    p.write_text(s[: m.end()] + rect + s[m.end():], encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
