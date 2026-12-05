#!/usr/bin/env python3
"""Crops the syllabus extract picture of each IGCSE ICT practical unit from the Cambridge 0417 syllabus PDF.

Usage: python3 scripts/make_syllabus_extracts.py syllabus.pdf   (needs pdftoppm and pdftotext from poppler)
Each extract is one or more page slices, full page width (931 px), stacked into
images/units/<unit>-syllabus-extract.png. Slice limits (in points) come from the section headings in the PDF text layer.
"""
import re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "images" / "units"
DPI = 931 / 595.276 * 72           # 931 px wide, like the theory unit extracts
SCALE = DPI / 72
TOP = 80                            # a page's first heading band starts just below the running header
# unit -> list of (page, start, end); start/end are a section heading text ("11 File") or None for the page top/bottom
UNITS = {
    "file-management": [(25, None, None)],
    "images": [(26, "12 Images", "13 Layout")],
    "layout": [(26, "13 Layout", None), (27, None, "14 Styles")],
    "styles": [(27, "14 Styles", None)],
    "proofing": [(28, None, None)],
    "graphs-and-charts": [(29, None, "17 Document")],
    "document-production": [(29, "17 Document", None)],
    "data-manipulation": [(30, None, None), (31, None, "19 Presentations")],
    "presentations": [(31, "19 Presentations", None), (32, None, "20 Spreadsheets")],
    "data-analysis": [(32, "20 Spreadsheets", None), (33, None, "21 Website")],
    "website-authoring": [(33, "21 Website", None), (34, None, None), (35, None, None), (36, None, None)],
}


def words(pdf, page):
    xml = subprocess.run(["pdftotext", "-bbox", "-f", str(page), "-l", str(page), pdf, "-"], capture_output=True, text=True, check=True).stdout
    return [(float(y0), float(y1), x0 and float(x0), t) for x0, y0, _, y1, t in
            re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', xml)]


def heading_y(ws, text):
    first, second = text.split(" ", 1)
    for i, (y0, _, x0, t) in enumerate(ws):
        if t == first and x0 < 70 and i + 1 < len(ws) and ws[i + 1][3] == second and abs(ws[i + 1][0] - y0) < 2:
            return y0
    raise SystemExit(f"heading {text!r} not found")


def main(pdf):
    tmp = Path(tempfile.mkdtemp())
    pages = {}
    for unit, slices in UNITS.items():
        parts = []
        for page, start, end in slices:
            ws = words(pdf, page)
            body_end = max(y1 for y0, y1, _, _ in ws if y0 < 800) + 10     # above the footer line
            y_start = heading_y(ws, start) - 8 if start else TOP
            y_end = heading_y(ws, end) - 14 if end else body_end
            if page not in pages:
                base = tmp / f"p{page}"
                subprocess.run(["pdftoppm", "-r", f"{DPI:.3f}", "-png", "-singlefile", "-f", str(page), "-l", str(page), pdf, str(base)], check=True)
                pages[page] = Image.open(f"{base}.png").convert("RGB")
            img = pages[page]
            parts.append(img.crop((0, round(y_start * SCALE), 931, round(y_end * SCALE))))
        sheet = Image.new("RGB", (931, sum(p.height for p in parts)), "white")
        y = 0
        for p in parts:
            sheet.paste(p, (0, y)); y += p.height
        sheet.save(OUT / f"{unit}-syllabus-extract.png", optimize=True)
        print(unit, sheet.size)


if __name__ == "__main__":
    main(sys.argv[1])
