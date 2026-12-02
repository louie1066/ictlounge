"""Storage media lesson pictures: crop straight from the clean render (rule 4). Boxes are in slide inches (slide 13.333 x 7.5)."""
from pathlib import Path
from PIL import Image
OUT = Path("/home/claude/ictlounge/content/lessons/images"); OUT.mkdir(exist_ok=True, parents=True)
fs = sorted(Path("/home/claude/work/s3/r").glob("c-*.jpg"))
# name: (slide, x0, y0, x1, y1) in inches
C = {
 "media-s03-1": (3, 8.20, 1.45, 13.25, 5.45),
 "media-s04-1": (4, 8.78, 1.55, 13.25, 5.35),
 "media-s06-1": (6, 0.05, 2.65, 4.40, 6.42),
 "media-s06-2": (6, 4.85, 2.65, 7.70, 7.45),
 "media-s06-3": (6, 8.70, 2.65, 13.10, 7.45),
 "media-s08-1": (8, 0.30, 1.85, 6.40, 4.95),
 "media-s08-2": (8, 6.75, 1.85, 13.20, 4.95),
 "media-s10-1": (10, 6.85, 1.60, 13.33, 7.45),
 "media-s12-1": (12, 0.00, 1.70, 4.95, 5.10),
 "media-s12-2": (12, 5.00, 1.75, 8.25, 5.10),
 "media-s12-3": (12, 8.45, 1.80, 13.20, 5.05),
}
for name, (n, x0, y0, x1, y1) in C.items():
    im = Image.open(fs[n - 1]).convert("RGB"); W, H = im.size
    c = im.crop((int(x0 / 13.3333 * W), int(y0 / 7.5 * H), int(x1 / 13.3333 * W), int(y1 / 7.5 * H)))
    r, g, b = c.split()
    c = Image.merge("RGB", (r.point(lambda v: min(255, round(v * 255 / 243))), g.point(lambda v: min(255, round(v * 255 / 246))), b.point(lambda v: min(255, round(v * 255 / 251)))))
    c.save(OUT / f"{name}.jpg", quality=90); print(name, c.size)
