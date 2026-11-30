"""Trim the empty margin off the older diagrams (cars, bikes, cooking, phones and so on).

Run from the project folder:  python3 scripts/autocrop_old.py
For each SVG a guide uses (not the -v2 ones, which scripts/autocrop.py handles), it renders the picture on white,
finds the box around everything drawn, and shrinks the viewBox to that box plus a margin. Only the viewBox
changes, nothing is redrawn, and a picture is left alone if it would shrink by less than 10%.
Safe to run twice: a trimmed picture has no margin left to trim."""
import csv
import io
import re
import subprocess
from pathlib import Path
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
PAD, MIN_SAVING, MIN_ASPECT, MAX_ASPECT = 14, 0.10, 1.33, 2.3

used = set()
with (ROOT / "guides.csv").open(encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        for name in [row["image"]] + row["step_images"].split("|"):
            name = name.strip()
            if name.endswith(".svg") and "-v2" not in name:
                used.add(name)

changed = 0
for name in sorted(used):
    path = ROOT / "images" / name
    text = path.read_text(encoding="utf-8")
    m = re.search(r'viewBox="([\d.\-]+) ([\d.\-]+) ([\d.]+) ([\d.]+)"', text)
    if not m:
        continue
    vx, vy, vw, vh = map(float, m.groups())
    png = subprocess.run(["rsvg-convert", "-z", "2", "-b", "white", str(path)], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGB")
    scale = im.width / vw
    diff = ImageChops.difference(im, Image.new("RGB", im.size, "white")).convert("L").point(lambda v: 255 if v > 25 else 0)
    bb = diff.getbbox()
    if not bb:
        continue
    x0, y0 = max(vx, vx + bb[0] / scale - PAD), max(vy, vy + bb[1] / scale - PAD)
    x1, y1 = min(vx + vw, vx + bb[2] / scale + PAD), min(vy + vh, vy + bb[3] / scale + PAD)
    cw, ch = x1 - x0, y1 - y0
    if cw / ch > MAX_ASPECT:
        extra = cw / MAX_ASPECT - ch
        y0, y1 = max(vy, y0 - extra / 2), min(vy + vh, y1 + extra / 2)
    if cw / ch < MIN_ASPECT:
        extra = ch * MIN_ASPECT - cw
        x0, x1 = max(vx, x0 - extra / 2), min(vx + vw, x1 + extra / 2)
    cw, ch = x1 - x0, y1 - y0
    if 1 - (cw * ch) / (vw * vh) < MIN_SAVING:
        continue
    new = f'viewBox="{x0:.0f} {y0:.0f} {cw:.0f} {ch:.0f}"'
    text = text.replace(m.group(0), new, 1)
    # If the picture sets its own width and height, keep the same proportions.
    text = re.sub(r'(<svg[^>]*?) width="[\d.]+" height="[\d.]+"', rf'\1 width="{cw:.0f}" height="{ch:.0f}"', text, count=1)
    path.write_text(text, encoding="utf-8")
    changed += 1
print(f"Trimmed {changed} of {len(used)} pictures.")
