"""Draws the diagrams of the three Linux courses (images/linux-course/*.svg, 640 x 480) from linux_art_s1.py to _s14.py, and the
section pictures (480 x 340), which it also puts in each course.json. Run it after make_linux_course.py. Never edit the SVG files:
change those scripts and run this again, then python3 scripts/fix_arrows.py --fix images/linux-course/*.svg
make_linux_diagrams.py 3 draws only Section 3 and leaves course.json alone."""
import importlib
import json
import sys

from linux_art import Small
from linux_course_lib import CONTENT, FOLDERS

if __name__ == "__main__":
    only = [int(n) for n in sys.argv[1:]]
    pictures = {}
    for n in only or range(1, 15):
        art = importlib.import_module(f"linux_art_s{n}")
        art.draw()
        small = Small(art.TITLE)
        art.section(small)
        small.save(art.NAME)
        pictures[n] = {"src": f"linux-course/{art.NAME}", "width": 480, "height": 340, "alt": art.TITLE}
    for slug in () if only else FOLDERS:
        path = CONTENT / slug / "course.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for s in data["sections"]:
            s["picture"] = pictures.get(s["number"], s.get("picture"))
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(pictures)} sections drawn")
