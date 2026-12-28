"""Draws the pictures of Computer Basics Intermediate (images/computer-course-2/), copies its photos there from content/image-library
and puts the section pictures into content/computer-course-2/course.json (run make_computer_course2.py first).
Each section has a script of its own, computer_diagrams2_s1.py to _s8.py, with LESSON (file: drawing) and section() (the section
picture); this script runs those that are there. Give section numbers to draw only those: make_computer_diagrams2.py 1 2
Photos come from PHOTOS in make_computer_course2_sN.py, as in the Beginner course.
Then: python3 scripts/fix_arrows.py --fix images/computer-course-2/*.svg"""
import importlib
import json
import sys

import ai_art_lib
import make_computer_diagrams as beginner   # the shared photo code; importing it points ai_art_lib at the Beginner folder
from computer_art_lib import *

PICS = ROOT / "images" / "computer-course-2"

if __name__ == "__main__":
    ai_art_lib.OUT = PICS   # Sheet.save writes here
    PICS.mkdir(parents=True, exist_ok=True)
    only = [int(a) for a in sys.argv[1:]]
    entries, count = {}, 0
    for n in range(1, 9):
        if (only and n not in only) or not (ROOT / "scripts" / f"computer_diagrams2_s{n}.py").exists():
            continue
        module = importlib.import_module(f"computer_diagrams2_s{n}")
        for name, draw in module.LESSON.items():
            draw().save(name)
            count += 1
        sheet = module.section()
        sheet.save(f"section-{n}.svg")
        entries[n] = {"src": f"computer-course-2/section-{n}.svg", "width": W, "height": H, "alt": sheet.title}
    beginner.photos("make_computer_course2_s", PICS)
    path = ROOT / "content" / "computer-course-2" / "course.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for section in data["sections"]:
        if section["number"] in entries:
            section["picture"] = entries[section["number"]]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{PICS}: {count} lesson pictures and {len(entries)} section pictures written")
