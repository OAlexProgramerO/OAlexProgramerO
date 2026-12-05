import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
_fp = HERE / "font_data.json"
_mp = HERE / "font_metrics.json"
FONT = json.loads(_fp.read_text(encoding="utf-8")) if _fp.exists() else None
ADV = json.loads(_mp.read_text(encoding="utf-8"))["advance"] if _mp.exists() else {}

STACK = "'Orbitron','Segoe UI','Arial Black','Helvetica Neue',Arial,sans-serif"

if FONT:
    FACE_CSS = (
        "@font-face{font-family:'Orbitron';font-weight:800;font-style:normal;src:url(data:font/woff2;base64,%s) format('woff2')}"
        ".disp{font-family:%s}" % (FONT["woff2"], STACK)
    )
else:
    FACE_CSS = ".disp{font-family:%s}" % STACK


def width(text, size):
    if not ADV:
        return len(text) * size * 0.72
    return sum(ADV.get(c, 0.72) for c in text) * size


def fit(text, size, max_w, min_size=14):
    while size > min_size and width(text, size) > max_w:
        size -= 1
    return size
