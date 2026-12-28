"""Writes content/clackety-course (course.json and section-1.json to section-4.json) for Code with Clackety, /clackety-course/.
Change the words in clackety_course_s1.py to _s4.py and run this again. Never edit the JSON.
Order: node scripts/make_clackety_projects.js (the projects), this script, node scripts/check_clackety_course.js (every model answer passes and no start does),
generate.py, then scripts/make_clackety_shots.py for new pictures (it needs the built site on localhost:8123), this script again (picture sizes), generate.py."""
import importlib
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from clackety_course_lib import ROOT, pic

OUT = ROOT / "content" / "clackety-course"
SECTIONS = [importlib.import_module(f"clackety_course_s{n}").SECTION for n in (1, 2, 3, 4) if (ROOT / "scripts" / f"clackety_course_s{n}.py").exists()]
SUMMARIES = ["Start from zero. Learn every part of Clackety, then build an animated show with Tock, a moth and a hedgehog.",
             "Build Star Post, a rocket game with a score, fuel and a chasing ink blot. Learn variables, decisions, loops with a condition and messages.",
             "Build Moth Rescue, a lantern game with many moths at once. Learn lists, clones, your own blocks, and, or, not, and how to find bugs.",
             "Build Treasure Dive on your own, with everything you know. You get requirements, hints and a finished example."]
PICTURES = [("meadow-finished.webp", "The Meadow Show: Tock on the grass, a purple moth in the sky and a hedgehog"), ("post-finished.webp", "Star Post: a rocket, a gem and a purple ink blot in the night sky"),
            ("rescue-finished.webp", "Moth Rescue: moths fly over the city roofs to a shining gem"), ("dive-finished.webp", "Treasure Dive: Tock on the sea bed with gems and ink blots")]
course = {
    "title": "Code with Clackety",
    "page_title": "Block Coding for Beginners: Free Clackety Course",
    "intro": "Learn to program by snapping blocks together. You start from zero, make an animated show, then build three games of your own in Clackety, our free block programming tool.",
    "description": "Free block programming course for ages 10 and up. Learn events, loops, variables, lists and clones, and build an animated show and three games online.",
    "level": "Beginner to advanced",
    "workload": "PT14H",
    "teaches": "Block programming: events, motion, loops, variables, conditions, operators, messages, lists, clones, custom blocks with parameters and debugging",
    "before": "You do not need to know anything first. For ages 10 and up, and for adults. Work alone or in class.",
    "device_note": "The building tasks need a tablet, laptop or desktop computer. You can read and answer the questions on a phone.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in plain words, with pictures of the real tool.",
        "<strong>Build:</strong> make the project in Clackety, right on the lesson page. Follow the numbered steps. <strong>Submit</strong> checks your work and tells you what to change.",
        "<strong>Check:</strong> answer quick questions and fill in the blanks.",
        "<strong>One project for each level:</strong> it grows from lesson to lesson, and at the end you have a finished program.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the tool. It can show you the steps again, or the finished project.",
        "<strong>Save:</strong> your progress and your projects are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). They are kept apart from your own projects in Clackety.",
        "<strong>Make your own:</strong> <a href=\"../clackety/\">Clackety</a> is free to use at any time."],
    "sections": [{"number": s["number"], "title": s["title"], "summary": SUMMARIES[s["number"] - 1],
                  "picture": (lambda p: {k: p[k] for k in ("src", "width", "height", "alt")})(pic(*PICTURES[s["number"] - 1])), "file": f"section-{s['number']}.json"} for s in SECTIONS],
}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "course.json").write_text(json.dumps(course, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
for s in SECTIONS:
    lessons = [{**les, "steps": [{k: v for k, v in st.items() if not k.startswith("_")} for st in les["steps"]]} for les in s["lessons"]]
    (OUT / f"section-{s['number']}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(sum(len(s["lessons"]) for s in SECTIONS), "lessons,", sum(len(les["steps"]) for s in SECTIONS for les in s["lessons"]), "steps")
