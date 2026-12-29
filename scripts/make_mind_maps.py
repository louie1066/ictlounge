#!/usr/bin/env python3
"""Put the IGCSE ICT mind maps on the site:  python3 scripts/make_mind_maps.py <folder with the PDFs>

1. Matches each PDF to its unit by the number in its file name ("Unit 01 Mind Map (A3).pdf") and by the unit named on its first page.
2. Stops, changing nothing, if a unit is missing, given twice or unclear, or if the PDF of all the maps is missing.
3. Copies the PDFs to files/mind-maps/ (unit-1-mind-map.pdf ... and all-units-mind-maps.pdf).
4. Makes one thumbnail for each unit from page 1: images/mind-maps/unit-1-mind-map.webp, all 640 x 453, never stretched.
generate.py adds a link only for a unit that has both files. Needs pdftotext, pdftoppm (poppler) and Pillow."""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
UNITS = range(1, 11)
SIZE = (640, 453)   # A3 and A4 landscape have the same shape


def first_page(pdf):
    return subprocess.run(["pdftotext", "-l", "1", str(pdf), "-"], capture_output=True, text=True, check=True).stdout


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    found, everything, problems = {}, [], []
    for pdf in sorted(Path(sys.argv[1]).rglob("*.pdf")):
        if "__MACOSX" in pdf.parts:
            continue
        number = re.search(r"unit[ _-]*0*(\d+)\b", pdf.stem.replace("_", " "), re.I)
        if re.search(r"\ball\b", pdf.stem.replace("_", " "), re.I):
            everything.append(pdf)
        elif number:
            n = int(number.group(1))
            found.setdefault(n, []).append(pdf)
            named = {int(x) for x in re.findall(r"\bunit\s+0*(\d+)\b", first_page(pdf), re.I)}
            if n not in named:
                problems.append(f"{pdf.name}: page 1 names unit {sorted(named) or 'nothing'}, not unit {n}")
        else:
            problems.append(f"{pdf.name}: no unit number in the name")
    problems += [f"Unit {n}: missing" for n in UNITS if n not in found]
    problems += [f"Unit {n}: not a theory unit" for n in found if n not in UNITS]
    problems += [f"Unit {n}: {len(files)} files" for n, files in found.items() if len(files) > 1]
    if len(everything) != 1:
        problems.append(f"PDF of all the mind maps: {len(everything)} files, expected 1")
    if problems:
        sys.exit("Nothing changed.\n  " + "\n  ".join(problems))
    pdf_dir, image_dir = ROOT / "files" / "mind-maps", ROOT / "images" / "mind-maps"
    pdf_dir.mkdir(parents=True, exist_ok=True)
    image_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(everything[0], pdf_dir / "all-units-mind-maps.pdf")
    for n in UNITS:
        source = found[n][0]
        shutil.copyfile(source, pdf_dir / f"unit-{n}-mind-map.pdf")
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-singlefile", "-scale-to", "1920", "-png", str(source), f"{tmp}/p"], check=True)
            page = Image.open(f"{tmp}/p.png").convert("RGB")
        page.thumbnail(SIZE, Image.LANCZOS)
        thumb = Image.new("RGB", SIZE, "white")   # a page of another shape gets white edges instead of being stretched
        thumb.paste(page, ((SIZE[0] - page.width) // 2, (SIZE[1] - page.height) // 2))
        out = image_dir / f"unit-{n}-mind-map.webp"
        thumb.save(out, quality=80, method=6)
        print(f"Unit {n}: {source.name} -> {out.name} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
