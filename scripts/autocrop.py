"""Crop each new diagram to its drawn content so it fills the page width (no empty margin).

Usage: python3 -I scripts/autocrop.py file.svg [...]
Renders the SVG without its white background, finds the bounding box of everything drawn,
then rewrites viewBox and the background rect to that box plus a small margin.
"""
import re, subprocess, sys, io
from pathlib import Path
from PIL import Image

PAD, SCALE = 10, 2
for fn in sys.argv[1:]:
    p = Path(fn); s = p.read_text(encoding="utf-8")
    m = re.search(r'viewBox="0 0 (\d+) (\d+)"', s)
    if not m or 'id="k-bg"' not in s:
        continue
    w, h = int(m[1]), int(m[2])
    probe = re.sub(r'<rect id="k-bg"[^>]*/>', "", s)
    png = subprocess.run(["rsvg-convert", "-z", str(SCALE), "-"], input=probe.encode(), capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    # ignore the faint blurred shadows: count only reasonably opaque pixels
    a = im.getchannel("A").point(lambda v: 255 if v > 60 else 0)
    bb = a.getbbox()
    if not bb:
        continue
    x0, y0, x1, y1 = [v / SCALE for v in bb]
    x0, y0 = max(0, x0 - PAD), max(0, y0 - PAD)
    x1, y1 = min(w, x1 + PAD), min(h, y1 + PAD)
    # keep a sensible shape: never narrower than 4:3 or wider than 2.3:1
    cw, ch = x1 - x0, y1 - y0
    if cw / ch > 2.3:
        extra = cw / 2.3 - ch; y0 = max(0, y0 - extra / 2); y1 = min(h, y1 + extra / 2)
    if cw / ch < 1.33:
        extra = ch * 1.33 - cw; x0 = max(0, x0 - extra / 2); x1 = min(w, x1 + extra / 2)
    vb = f"{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}"
    s = s.replace(m[0], f'viewBox="{vb}"', 1)
    s = re.sub(r'<rect id="k-bg" width="\d+" height="\d+"', f'<rect id="k-bg" x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}"', s, count=1)
    p.write_text(s, encoding="utf-8")
