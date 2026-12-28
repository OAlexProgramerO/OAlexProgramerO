import base64
import io
import json
from pathlib import Path

from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent


def main():
    data = json.loads((HERE / "font_data.json").read_text(encoding="utf-8"))
    font = TTFont(io.BytesIO(base64.b64decode(data["woff"])))
    upem = font["head"].unitsPerEm
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    chars = [chr(c) for c in range(32, 127)] + list("áéíóúñÁÉÍÓÚÑ¿¡üÜ·—–…")
    adv = {}
    for ch in chars:
        glyph = cmap.get(ord(ch))
        if glyph:
            adv[ch] = round(hmtx[glyph][0] / float(upem), 4)
    (HERE / "font_metrics.json").write_text(json.dumps({"family": data["family"], "weight": data["weight"], "advance": adv}, ensure_ascii=False) + "\n", encoding="utf-8")
    print("metrics for", len(adv), "glyphs, upem", upem)


if __name__ == "__main__":
    main()
