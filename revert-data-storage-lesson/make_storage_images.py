"""Storage lesson pictures: crop each picture straight from the rendered slide (rule 4).
A clean copy of the deck is rendered first, with the slide title, the small 'eos' text and the slide number
removed, so a picture that overlaps the title (for example the fire on slide 16) is not cut."""
import subprocess, sys
from pathlib import Path
from pptx import Presentation
from PIL import Image
SKILL = "/root/.claude/skills/synced/90207cae-3da7-4048-ba1d-dc46ef6c9bd2_d1983133-ea2e-4f51-81ee-f2cfc97f40a5/pptx"
SRC = Path(sys.argv[1]); WORK = Path(sys.argv[2]); OUT = Path(sys.argv[3])
WORK.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
p = Presentation(str(SRC))
from pptx.dml.color import RGBColor
for s in p.slides:
    s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor(255, 255, 255)  # white, like the other lesson pictures
    for sh in list(s.shapes):
        t = sh.text_frame.text.strip() if sh.has_text_frame else ""
        if t == "eos" or sh.name.startswith("Slide Number") or sh.name == "TextBox 6":
            sh._element.getparent().remove(sh._element)
clean = WORK / "clean.pptx"; p.save(str(clean))
subprocess.run(["python3", f"{SKILL}/scripts/office/soffice.py", "--headless", "--convert-to", "pdf", "--outdir", str(WORK), str(clean)], check=True, capture_output=True)
subprocess.run(["pdftoppm", "-jpeg", "-r", "220", str(WORK / "clean.pdf"), str(WORK / "c")], check=True)
# name -> (slide, x0, y0, x1, y1) as fractions of the slide
CROPS = {
 "storage-s03-1": (3, .085, .380, .895, .915),
 "storage-s06-1": (6, .160, .335, .365, .555),
 "storage-s06-2": (6, .720, .290, .900, .545),
 "storage-s06-3": (6, .710, .545, .880, .755),
 "storage-s06-4": (6, .710, .765, .925, .985),
 "storage-s07-1": (7, .035, .195, .455, .758),
 "storage-s07-2": (7, .505, .195, .990, .758),
 "storage-s08-1": (8, .598, .225, .995, .683),
 "storage-s09-1": (9, .028, .170, .975, .985),
 "storage-s10-1": (10, .570, .220, .972, .655),
 "storage-s12-1": (12, .595, .128, .980, .472),
 "storage-s12-2": (12, .552, .600, .980, .856),
 "storage-s13-1": (13, .485, .148, .992, .805),
 "storage-s16-1": (16, .030, .185, .440, .843),
 "storage-s16-2": (16, .488, .122, .990, .843),
}
for name, (n, x0, y0, x1, y1) in CROPS.items():
    f = sorted(WORK.glob("c-*.jpg"))[n - 1]
    im = Image.open(f); W, H = im.size
    c = im.convert("RGB").crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    # the slide background is a faint blue-grey (243,246,251): scale each channel so it becomes white
    r, g, b = c.split()
    c = Image.merge("RGB", (r.point(lambda v: min(255, round(v * 255 / 243))), g.point(lambda v: min(255, round(v * 255 / 246))), b.point(lambda v: min(255, round(v * 255 / 251)))))
    c.save(OUT / f"{name}.jpg", quality=90)
    print(name, c.size)
