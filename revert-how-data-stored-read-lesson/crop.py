"""Access lesson pictures: crop straight from the clean render (rule 4). Boxes are in slide inches (slide 13.333 x 7.5)."""
from pathlib import Path
from PIL import Image
OUT = Path("/home/claude/ictlounge/content/lessons/images"); OUT.mkdir(exist_ok=True, parents=True)
fs = sorted(Path("/home/claude/work/s2/r").glob("c-*.jpg"))
# name: (slide, x0, y0, x1, y1) in inches
C = {
 "access-s03-1": (3, 7.74, 1.35, 12.94, 7.18),
 "access-s04-1": (4, 8.70, 1.74, 13.15, 4.95),
 "access-s05-1": (5, 8.70, 1.58, 13.20, 5.10),
 "access-s06-1": (6, 7.00, 1.66, 13.03, 5.03),
 "access-s07-1": (7, 7.44, 1.65, 13.11, 5.45),
 "access-s08-1": (8, 7.64, 1.69, 13.11, 5.24),
 "access-s09-1": (9, 0.30, 1.75, 6.30, 7.30),
 "access-s09-2": (9, 7.14, 1.79, 12.97, 6.18),
 "access-s10-1": (10, 8.66, 1.36, 13.02, 4.93),
 "access-s11-1": (11, 7.09, 1.67, 12.94, 5.25),
 "access-s12-1": (12, 6.77, 1.65, 13.03, 5.38),
 "access-s13-1": (13, 7.44, 1.66, 13.11, 5.46),
 "access-s14-1": (14, 0.15, 1.95, 4.67, 5.08),
 "access-s14-2": (14, 4.71, 1.99, 8.81, 4.92),
 "access-s14-3": (14, 9.15, 1.81, 12.98, 5.08),
}
for name, (n, x0, y0, x1, y1) in C.items():
    im = Image.open(fs[n - 1]).convert("RGB"); W, H = im.size
    c = im.crop((int(x0 / 13.3333 * W), int(y0 / 7.5 * H), int(x1 / 13.3333 * W), int(y1 / 7.5 * H)))
    r, g, b = c.split()
    c = Image.merge("RGB", (r.point(lambda v: min(255, round(v * 255 / 243))), g.point(lambda v: min(255, round(v * 255 / 246))), b.point(lambda v: min(255, round(v * 255 / 251)))))
    c.save(OUT / f"{name}.jpg", quality=90); print(name, c.size)
