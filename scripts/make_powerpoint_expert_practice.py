"""Makes the practice files and model answers of PowerPoint Expert in files/powerpoint-expert/. Run: python3 scripts/make_powerpoint_expert_practice.py 1
It uses scripts/make_powerpoint_advanced_practice.py: the same way to write slides, plus the features that only this course has. The data come from scripts/dump_powerpoint_expert.js."""
import json
import subprocess
import sys

import make_powerpoint_advanced_practice as P
from pptx.util import Cm, Pt

OUT = P.OUT = P.basic.OUT = P.ROOT / "files" / "powerpoint-expert"
OUT.mkdir(parents=True, exist_ok=True)


def brief_notes(d, data, slides):   # the answers of the forms go in the notes of slide 1, because PowerPoint has no such box
    ad, out = data["ad"], []
    for k, form in ad.get("fm", {}).items():
        v = ad.get("fv", {}).get(k, {})
        out += [form["title"] + ":"] + [f"{f[1]} {v[f[0]] if v.get(f[0]) not in (None, True, '') else 'yes' if v.get(f[0]) is True else '...'}" for f in form["f"]]
    if out:
        tf = slides[0].notes_slide.notes_text_frame
        tf.text = "\n".join(([tf.text] if tf.text else []) + out)


P.DECK.append(brief_notes)


def main(n):
    for k in range(2 if n == 11 else 1):
        data = json.loads(subprocess.run(["node", "scripts/dump_powerpoint_expert.js", str(n), str(k)], capture_output=True, text=True, check=True, cwd=P.ROOT).stdout)
        title, more = data["title"].replace("Project: ", ""), "-2" if k else ""
        P.NOW.clear()
        P.NOW.update(data["start"]["ad"])
        P.build(data["start"], f"{title} (practice)", f"section-{n}-practice{more}.pptx")
        P.build(data["end"], f"{title} (model answer)", f"section-{n}-model-answer{more}.pptx")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
