"""Writes the three Clackety courses: content/clackety-course (Basic), -2 (Intermediate) and -3 (Advanced and the final project).
Change the words in clackety_course_s1.py to _s4.py and run this again. Never edit the JSON.
Order: node scripts/make_clackety_projects.js (the projects), this script, node scripts/check_clackety_course.js (every model answer passes and no start does),
generate.py, then scripts/make_clackety_shots.py for new pictures (it needs the built site on localhost:8123), this script again (picture sizes), generate.py."""
import importlib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from clackety_course_lib import ROOT, pic

SECTIONS = [importlib.import_module(f"clackety_course_s{n}").SECTION for n in (1, 2, 3, 4) if (ROOT / "scripts" / f"clackety_course_s{n}.py").exists()]
SUMMARIES = ["Start from zero. Learn every part of Clackety, then build an animated show with Tock, a moth and a hedgehog.",
             "Build Star Post, a rocket game with a score, fuel and a chasing ink blot. Learn variables, decisions, loops with a condition and messages.",
             "Build Moth Rescue, a lantern game with many moths at once. Learn lists, clones, your own blocks, and, or, not, and how to find bugs.",
             "Build Treasure Dive on your own, with everything you know. You get requirements, hints and a finished example."]
PICTURES = [("meadow-finished.webp", "The Meadow Show: Tock on the grass, a purple moth in the sky and a hedgehog"), ("post-finished.webp", "Star Post: a rocket, a gem and a purple ink blot in the night sky"),
            ("rescue-finished.webp", "Moth Rescue: moths fly over the city roofs to a shining gem"), ("dive-finished.webp", "Treasure Dive: Tock on the sea bed with gems and ink blots")]
# Three courses, one for each level (Mark, 29 Dec 2026): folder, sections, title, level, hours, before, the words about it
LEVELS = [
    ("clackety-course", (1,), "Clackety Basic", "Beginner", "PT5H",
     "You do not need to know anything first. For ages 10 and up, and for adults. Work alone or in class.",
     "Block Coding for Beginners: Free Clackety Course",
     "Learn to program by snapping blocks together. You start from zero and make an animated show in Clackety, our free block programming tool.",
     "Free block programming course for beginners aged 10 and up. Learn events, motion and loops and build an animated show online.",
     "Block programming: events, motion, looks, sound and loops", ("../clackety-course-2/index.html", "Next: Clackety Intermediate")),
    ("clackety-course-2", (2,), "Clackety Intermediate", "Intermediate", "PT4H",
     "Finish Clackety Basic first, or know how to use events, motion and loops.",
     "Block Coding Game Course: Clackety Intermediate",
     "Build Star Post, a rocket game with a score and fuel, in Clackety, our free block programming tool.",
     "Free block coding course: build a rocket game online and learn variables, decisions, loops with a condition and messages.",
     "Block programming: variables, conditions, loops with a condition and messages", ("../clackety-course-3/index.html", "Next: Clackety Advanced")),
    ("clackety-course-3", (3, 4), "Clackety Advanced", "Advanced", "PT5H",
     "Finish Clackety Intermediate first, or know how to use variables, decisions and messages.",
     "Advanced Block Coding: Lists, Clones and Custom Blocks",
     "Build Moth Rescue, then make Treasure Dive on your own, in Clackety, our free block programming tool.",
     "Free advanced block coding course: learn lists, clones, custom blocks and debugging, and build two games online.",
     "Block programming: lists, clones, operators, custom blocks with parameters and debugging", None),
]
for folder, numbers, title, level, hours, before, page_title, intro, description, teaches, after in LEVELS:
    mine = [x for x in SECTIONS if x["number"] in numbers]
    course = {
        "title": title, "page_title": page_title, "intro": intro, "description": description,
        "level": level, "workload": hours, "teaches": teaches, "before": before,
        "device_note": "The building tasks need a tablet, laptop or desktop computer. You can read and answer the questions on a phone.",
        "how": [
            "<strong>Learn:</strong> each lesson explains one idea in plain words, with pictures of the real tool.",
            "<strong>Build:</strong> make the project in Clackety, right on the lesson page. Follow the numbered steps. <strong>Submit</strong> checks your work and tells you what to change.",
            "<strong>Check:</strong> answer quick questions and fill in the blanks.",
            "<strong>One project at a time:</strong> it grows from lesson to lesson, and at the end you have a finished program.",
            "<strong>Stuck?</strong> Open the hint, or ask for more help under the tool. It can show you the steps again, or the finished project.",
            "<strong>Save:</strong> your progress and your projects are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). They are kept apart from your own projects in Clackety.",
            "<strong>Make your own:</strong> <a href=\"../clackety/\">Clackety</a> is free to use at any time."],
        "sections": [{"number": n, "title": (lambda t: t[0].upper() + t[1:])(re.sub(r"^(Basic|Intermediate|Advanced): ", "", x["title"])), "summary": SUMMARIES[x["number"] - 1],
                      "picture": (lambda p: {k: p[k] for k in ("src", "width", "height", "alt")})(pic(*PICTURES[x["number"] - 1])), "file": f"section-{n}.json"}
                     for n, x in enumerate(mine, 1)],
    }
    if after:
        course["next_course"] = {"href": after[0], "label": after[1]}
    if folder == "clackety-course":   # the free guide, shown on the last lesson and at the end of the course page
        course["bonus"] = {"href": "../guides/five-silly-programs.html", "title": "Five Seriously Silly Programs",
                           "text": "Ready to build more? Make a giant sneeze, a burping band, a moth hunt, a magic trick and a monster chase. Every step has a picture, and you know nearly all the blocks from this course.",
                           "label": "Start the free guide", "image": "../images/guides/five-silly-programs/the-burping-band-finished.webp"}
    out = ROOT / "content" / folder
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("section-*.json"):
        old.unlink()
    (out / "course.json").write_text(json.dumps(course, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for n, x in enumerate(mine, 1):
        lessons = [{**les, "steps": [{k: v for k, v in st.items() if not k.startswith("_")} for st in les["steps"]]} for les in x["lessons"]]
        (out / f"section-{n}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(sum(len(s["lessons"]) for s in SECTIONS), "lessons,", sum(len(les["steps"]) for s in SECTIONS for les in s["lessons"]), "steps")
