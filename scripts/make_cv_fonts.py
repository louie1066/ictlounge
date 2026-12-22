#!/usr/bin/env python3
"""Makes the small font files used by the CV Maker (js/vendor/cv-fonts/), from open-licence fonts installed on this computer.

Each font is cut down to the Western, Greek and Cyrillic letters and renamed ("CV Clean" and so on), because the SIL Open Font
License does not let a changed copy keep the original name. Kerning and ligatures are left out, so the preview, the PDF and the
picture all measure text the same way. The licence is in js/vendor/cv-fonts/LICENSE.md.

Run from the project folder:  python3 scripts/make_cv_fonts.py   (needs: pip install fonttools)
"""
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent.parent / "js" / "vendor" / "cv-fonts"
SRC = Path("/usr/share/fonts/truetype")
FONTS = {   # file name: (source, new family name, weight)
    "clean-regular": ("crosextra/Carlito-Regular.ttf", "CV Clean", "Regular"),
    "clean-bold": ("crosextra/Carlito-Bold.ttf", "CV Clean", "Bold"),
    "plain-regular": ("liberation/LiberationSans-Regular.ttf", "CV Plain", "Regular"),
    "plain-bold": ("liberation/LiberationSans-Bold.ttf", "CV Plain", "Bold"),
    "serif-regular": ("liberation/LiberationSerif-Regular.ttf", "CV Serif", "Regular"),
    "serif-bold": ("liberation/LiberationSerif-Bold.ttf", "CV Serif", "Bold"),
}
RANGES = [(0x20, 0x7E), (0xA0, 0x24F), (0x2B0, 0x2DD), (0x300, 0x303), (0x309, 0x309), (0x323, 0x323), (0x370, 0x3FF), (0x400, 0x45F),
          (0x490, 0x491), (0x1EA0, 0x1EF9), (0x2010, 0x2026), (0x2030, 0x2030), (0x2032, 0x2033), (0x2039, 0x203A), (0x20AC, 0x20AC),
          (0x2116, 0x2116), (0x2122, 0x2122), (0x2212, 0x2212)]

for name, (src, family, style) in FONTS.items():
    font = TTFont(SRC / src)
    opts = subset.Options(layout_features=[], hinting=False, notdef_outline=True, name_IDs=["*"], drop_tables=["GPOS", "GSUB", "GDEF", "kern", "FFTM", "DSIG"])
    sub = subset.Subsetter(opts)
    sub.populate(unicodes=[c for a, b in RANGES for c in range(a, b + 1)])
    sub.subset(font)
    names = font["name"]
    for rec in list(names.names):   # keep the copyright and licence lines, change the names
        if rec.nameID in (1, 16): rec.string = family
        elif rec.nameID in (2, 17): rec.string = style
        elif rec.nameID == 3: rec.string = f"{family} {style} (Compute Lounge)"
        elif rec.nameID == 4: rec.string = f"{family} {style}"
        elif rec.nameID == 6: rec.string = f"{family.replace(' ', '')}-{style}"
        elif rec.nameID not in (0, 5, 13, 14): names.names.remove(rec)
    font.save(OUT / f"{name}.ttf")
    print(name, (OUT / f"{name}.ttf").stat().st_size, "|", names.getDebugName(0), "|", names.getDebugName(13))
