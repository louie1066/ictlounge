"""Put the faded ComputeLounge logo in the top right corner of every mind map PDF.

Run from the repo root after new maps are imported:  python3 scripts/stamp_mind_maps.py   (needs: pip install pymupdf)
Each page is shrunk by a few per cent to make a clear strip for the logo, so nothing is covered.
The maps stay vectors with searchable text. A stamped PDF is marked and skipped next time.
Then run scripts/make_mind_maps.py again if the thumbnails need the logo.
"""
import pathlib
import xml.etree.ElementTree as ET

import pymupdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAPS = ROOT / "files" / "mind-maps"
LOGO = ROOT / "images" / "brand" / "computelounge-logo-faded-light.svg"
MARK = "computelounge-logo"
OPACITY = 0.45   # a little stronger than on the web pages, so it still shows when printed
VIEW = (30, 30, 410, 200)   # the logo file's viewBox


def draw_logo(page, box):
    """Redraw the logo's squares and polygons inside box."""
    scale = box.width / VIEW[2]
    point = lambda x, y: pymupdf.Point(box.x0 + (x - VIEW[0]) * scale, box.y0 + (y - VIEW[1]) * scale)
    shape = page.new_shape()
    for el in ET.parse(LOGO).iter():
        tag, a = el.tag.split("}")[-1], el.attrib
        if tag == "rect":
            x, y, w, h = (float(a[k]) for k in ("x", "y", "width", "height"))
            shape.draw_rect(pymupdf.Rect(point(x, y), point(x + w, y + h)))
        elif tag == "polygon":
            n = [float(v) for v in a["points"].replace(",", " ").split()]
            shape.draw_polyline([point(x, y) for x, y in zip(n[::2], n[1::2])] + [point(n[0], n[1])])
        else:
            continue
        shape.finish(fill=tuple(int(a["fill"][i:i + 2], 16) / 255 for i in (1, 3, 5)), color=None,
                     fill_opacity=OPACITY, closePath=True)
    shape.commit()


def stamp(src):
    out = pymupdf.open()
    for n, old in enumerate(src):
        w, h = old.rect.width, old.rect.height
        big = w > 1000                                      # A3, otherwise A4
        logo_w, logo_h, top = (62, 30.2, 8) if big else (46, 22.4, 6)
        margin = 22.9 if big else 17.6                      # white space already above the map
        strip = top + logo_h + 3 - margin                   # extra room the logo needs
        k = (h - strip) / h
        page = out.new_page(width=w, height=h)
        page.show_pdf_page(pymupdf.Rect((w - w * k) / 2, strip, (w + w * k) / 2, h), src, n)
        draw_logo(page, pymupdf.Rect(w - margin - logo_w, top, w - margin, top + logo_h))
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
