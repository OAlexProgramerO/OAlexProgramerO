import sys
from pathlib import Path

import cairosvg

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "social"


def main():
    for svg in sorted(SRC.glob("*.svg")):
        out = svg.with_suffix(".png")
        cairosvg.svg2png(url=str(svg), write_to=str(out), output_width=1280, output_height=640)
        print("rendered", out.name, out.stat().st_size, "bytes")


if __name__ == "__main__":
    sys.exit(main())
