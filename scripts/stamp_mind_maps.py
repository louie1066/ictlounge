"""Put the ComputeLounge header logo, faded as a watermark, in the top right corner of every mind map PDF.

Run from the repo root after new maps are imported:  python3 scripts/stamp_mind_maps.py   (needs: pip install pymupdf)
Each page is shrunk by a few per cent to make a clear strip for the logo, so nothing is covered.
The maps stay vectors with searchable text. A stamped PDF is marked and skipped next time.
Then run scripts/make_mind_maps.py again if the thumbnails need the logo.
"""
import pathlib
import re

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAPS = ROOT / "files" / "mind-maps"
LOGO = ROOT / "images" / "brand" / "computelounge-logo-header-v6.svg"   # the desktop header logo
MARK = "computelounge-header-logo"
STRENGTH = 0.45   # 1 is full colour; lower is a fainter watermark
INK = {"#ffffff": "#435a6e", "#e0f2fe": "#435a6e"}   # the header's white lettering would not show on paper


def watermark_logo():
    """The header logo as a faded vector PDF page, trimmed to the drawing."""
    def fade(match):
        colour = INK.get(match.group(1).lower(), match.group(1))
        rgb = (int(colour[i:i + 2], 16) for i in (1, 3, 5))
        return 'fill="#%02x%02x%02x"' % tuple(round(255 - (255 - c) * STRENGTH) for c in rgb)

    svg = re.sub(r'fill="(#[0-9a-fA-F]{6})"', fade, LOGO.read_text(encoding="utf-8"))
    with pymupdf.open(stream=svg.encode(), filetype="svg") as drawing:
        logo = pymupdf.open("pdf", drawing.convert_to_pdf())
    used = pymupdf.Rect()
    for item in logo[0].get_drawings():
        used |= item["rect"]
    logo[0].set_cropbox(used)
    return logo


def stamp(src):
    out = pymupdf.open()
    logo = watermark_logo()
    aspect = logo[0].rect.width / logo[0].rect.height
    for n, old in enumerate(src):
        w, h = old.rect.width, old.rect.height
        big = w > 1000                                      # A3, otherwise A4
        logo_h, top = (27, 8) if big else (20, 6)
        logo_w = logo_h * aspect
        margin = 22.9 if big else 17.6                      # white space already above the map
        strip = top + logo_h + 3 - margin                   # extra room the logo needs
        k = (h - strip) / h
        page = out.new_page(width=w, height=h)
        page.show_pdf_page(pymupdf.Rect((w - w * k) / 2, strip, (w + w * k) / 2, h), src, n)
        page.show_pdf_page(pymupdf.Rect(w - margin - logo_w, top, w - margin, top + logo_h), logo, 0)
    out.set_toc(src.get_toc())
    out.set_metadata({**src.metadata, "keywords": MARK})
    return out


files = [MAPS / f"unit-{n}-mind-map.pdf" for n in range(1, 11)] + [MAPS / "all-units-mind-maps.pdf"]
for path in files:
    with pymupdf.open(path) as src:
        if src.metadata.get("keywords") == MARK:
            print("already has the logo:", path.name)
            continue
        out = stamp(src)
    out.save(path, garbage=4, deflate=True)
    print("logo added:", path.name)
