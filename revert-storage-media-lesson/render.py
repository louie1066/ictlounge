import subprocess
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
SKILL = "/root/.claude/skills/synced/90207cae-3da7-4048-ba1d-dc46ef6c9bd2_d1983133-ea2e-4f51-81ee-f2cfc97f40a5/pptx"
WORK = Path("/home/claude/work/s3/r"); WORK.mkdir(exist_ok=True)
p = Presentation("deck.pptx")
for s in p.slides:
    s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor(255, 255, 255)
    for sh in list(s.shapes):
        t = sh.text_frame.text.strip() if sh.has_text_frame else ""
        if t == "eos" or sh.name.startswith("Slide Number") or sh.name in ("TextBox 6", "TextBox 4"):
            sh._element.getparent().remove(sh._element)
p.save(str(WORK / "clean.pptx"))
subprocess.run(["python3", f"{SKILL}/scripts/office/soffice.py", "--headless", "--convert-to", "pdf", "--outdir", str(WORK), str(WORK / "clean.pptx")], check=True, capture_output=True)
subprocess.run(["pdftoppm", "-jpeg", "-r", "220", str(WORK / "clean.pdf"), str(WORK / "c")], check=True)
