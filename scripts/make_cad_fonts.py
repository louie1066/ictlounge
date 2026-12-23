#!/usr/bin/env python3
"""Makes the letter outlines for the text tool in the 3D Designer: js/vendor/cad-fonts/<name>.json.

Each file holds { "cap": capital letter height, "line": line height, "g": { character: [width, outline] } } in font units.
An outline is a string of whole numbers with the letters M, L, Q, C and Z, as in an SVG path (y goes up).
Sources: Liberation Sans and Serif (installed fonts), and Fredoka, Pacifico, Saira Stencil One and Press Start 2P from npm
(@fontsource/...). All are under the SIL Open Font License 1.1; the files here have neutral names because of reserved font names.

Run:  python3 scripts/make_cad_fonts.py <folder that holds node_modules/@fontsource>     (needs: pip install fonttools brotli)
"""
import json
import sys
from pathlib import Path

from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "js" / "vendor" / "cad-fonts"
NPM = Path(sys.argv[1]) / "node_modules" / "@fontsource"
LIB = Path("/usr/share/fonts/truetype/liberation")
if not LIB.exists():
    LIB = next(Path("/usr/share/fonts/truetype").glob("liberation*"))


def npm(name, weight, subsets=("latin", "latin-ext")):
    return [NPM / name / "files" / f"{name}-{s}-{weight}-normal.woff2" for s in subsets]


FONTS = {
    "sans": [LIB / "LiberationSans-Regular.ttf"],
    "sans-bold": [LIB / "LiberationSans-Bold.ttf"],
    "serif": [LIB / "LiberationSerif-Regular.ttf"],
    "serif-bold": [LIB / "LiberationSerif-Bold.ttf"],
    "rounded": npm("fredoka", 400),
    "rounded-bold": npm("fredoka", 700),
    "script": npm("pacifico", 400),
    "stencil": npm("saira-stencil-one", 400),
    "pixel": npm("press-start-2p", 400),
}
# Basic Latin, Latin-1, Latin Extended-A, Greek and Cyrillic letters, dashes, quotes, currency and a few signs
WANTED = [*range(0x20, 0x7F), *range(0xA1, 0x180), *range(0x384, 0x3CF), *range(0x400, 0x460),
          0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x20AC, 0x20BA, 0x20B9, 0x2122, 0x2190, 0x2191, 0x2192, 0x2193]


class PathPen(BasePen):
    def __init__(self, glyphs):
        super().__init__(glyphs)
        self.out = []

    def add(self, letter, *points):
        self.out.append(letter + " ".join(f"{round(x)} {round(y)}" for x, y in points))

    def _moveTo(self, p): self.add("M", p)
    def _lineTo(self, p): self.add("L", p)
    def _qCurveToOne(self, a, b): self.add("Q", a, b)
    def _curveToOne(self, a, b, c): self.add("C", a, b, c)
    def _closePath(self): self.out.append("Z")
    def _endPath(self): self.out.append("Z")


OUT.mkdir(parents=True, exist_ok=True)
for name, files in FONTS.items():
    glyphs, cap, line = {}, None, None
    for path in files:
        font = TTFont(path)
        cmap, table = font.getBestCmap(), font.getGlyphSet()
        if cap is None:
            box = BoundsPen(table)          # the real height of a capital H
            table[cmap[ord("H")]].draw(box)
            cap = round(box.bounds[3])
            line = font["hhea"].ascent - font["hhea"].descent
        for code in WANTED:
            if code in cmap and chr(code) not in glyphs:
                pen = PathPen(table)
                table[cmap[code]].draw(pen)
                glyphs[chr(code)] = [round(table[cmap[code]].width), "".join(pen.out)]
    text = json.dumps({"cap": cap, "line": line, "g": glyphs}, ensure_ascii=False, separators=(",", ":"))
    (OUT / f"{name}.json").write_text(text, encoding="utf-8")
    print(name, len(glyphs), "characters", len(text) // 1024, "KB", "cap", cap)
