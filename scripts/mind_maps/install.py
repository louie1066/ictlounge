#!/usr/bin/env python3
"""Put finished maps on the site:  python3 scripts/mind_maps/install.py OUT_FOLDER     (needs: pip install pymupdf)

Copies the 10 clean PDFs made by build.py to files/mind-maps, adds the logo (stamp_mind_maps.py), joins them into the
combined PDF with one bookmark for each unit, then makes the thumbnails (make_mind_maps.py)."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
MAPS = ROOT / "files" / "mind-maps"
KEY = "computelounge-header-logo"


def join():
    whole, toc = pymupdf.open(), []
    for n in range(1, 11):
        with pymupdf.open(MAPS / f"unit-{n}-mind-map.pdf") as unit:
            toc.append([1, f"Unit {n:02}", len(whole) + 1])
            whole.insert_pdf(unit)
    whole.set_toc(toc)
    whole.set_metadata({"title": "IGCSE ICT 0417 Mind Maps: Units 1 to 10", "keywords": KEY})
    whole.save(MAPS / "all-units-mind-maps.pdf", garbage=4, deflate=True)


def main():
    src = Path(sys.argv[1])
    for n in range(1, 11):
        shutil.copyfile(src / f"Unit {n:02} Mind Map.pdf", MAPS / f"unit-{n}-mind-map.pdf")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "stamp_mind_maps.py")], check=True)
    join()
    with tempfile.TemporaryDirectory() as tmp:
        for pdf in MAPS.glob("*.pdf"):
            shutil.copyfile(pdf, Path(tmp) / pdf.name)
        subprocess.run([sys.executable, str(ROOT / "scripts" / "make_mind_maps.py"), tmp], check=True)


if __name__ == "__main__":
    main()
