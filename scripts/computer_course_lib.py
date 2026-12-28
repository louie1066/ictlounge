"""Shared helpers for the Computer Basics course (/computer-course/). The same helpers as win_course_lib.py (the Windows 11 course), with
its own output folder (content/computer-course), its own picture folder, the garden world on every practice PC that has no lab or world,
and two callout helpers: wrong() for "Something went wrong?" boxes and warn() for safety warnings.
Each make_computer_course_sN.py writes one content/computer-course/section-N.json, as the Windows course does.

A section script:  from computer_course_lib import *   then  L = [lesson(...), ...]  and  if __name__ == "__main__": write(N, L)
Change the words in those scripts and run them again (or run make_computer_course.py for all of them). Never edit the JSON."""
import json
import os
import pathlib
import re

from win_course_lib import *   # noqa: F401,F403  (term, cheat, learn, quiz, fill, task, check, steps, bullets, table, lesson, ROOT, POS)

OUT = pathlib.Path(os.environ.get("WIN_OUT", ROOT / "content" / "computer-course"))


def pic(name, alt, w=640, h=480, folder="computer-course"):
    """A picture in images/computer-course/ (its own drawings only). The alt text is for screen readers and search.
    The size comes from the drawing itself once it is there (run make_computer_diagrams.py before make_computer_course.py)."""
    drawn = ROOT / "images" / folder / name
    box = re.search(r'viewBox="0 0 (\d+) (\d+)"', drawn.read_text(encoding="utf-8")) if name.endswith(".svg") and drawn.exists() else None
    if box:
        w, h = int(box[1]), int(box[2])
    return {"src": f"{folder}/{name}", "alt": alt, "width": w, "height": h}


def wrong(*items, title="Something went wrong?"):
    """A 'Something went wrong?' box: each item is a problem the learner may meet, then what to do. Uses the callout-blue style."""
    return ('<aside class="callout callout-blue"><p><strong>' + title + '</strong></p><ul>'
            + "".join(f"<li>{i}</li>" for i in items) + "</ul></aside>")


def warn(text):
    """A safety warning box, shown BEFORE the step it is about. Uses the callout-red style."""
    return f'<aside class="callout callout-red"><p><strong>Warning:</strong> {text}</p></aside>'


def write(number, lessons, out=None):
    """As win_course_lib.write, but into content/computer-course. A practice PC ("win" on a step) with no "lab" and no "world" starts in the garden world."""
    for one in lessons:
        for step in one["steps"]:
            w = step.get("win")
            if isinstance(w, dict) and "lab" not in w and "world" not in w:
                w["world"] = "garden"
    n = number          # the same places every time, however the script is run
    for one in lessons:
        for step in one["steps"]:
            if step["type"] == "quiz" and len(step["options"]) == 4:
                step["pos"] = POS[n % 4]
                n += 1
    out = out or OUT
    out.mkdir(parents=True, exist_ok=True)
    (out / f"section-{number}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    kinds = [s["type"] for one in lessons for s in one["steps"]]
    print(f"section-{number}.json: {len(lessons)} lessons, {len(kinds)} steps, {kinds.count('code')} tasks, {kinds.count('quiz')} quizzes")
