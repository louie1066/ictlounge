"""Writes content/computer-course-2: course.json, and every section from its own script make_computer_course2_s1.py to _s8.py
(Computer Essentials Intermediate, /computer-course-2/). A section whose script is not there yet is left out.
Run this after a change of words, then WIN_OUT=content/computer-course-2 node scripts/test_win_course.js, then generate.py. Never edit the JSON."""
import importlib
import importlib.util
import json

from computer_course2_lib import OUT, write

SECTIONS = [
    ("Know Your PC", "How to find your PC's specs, what the processor, memory and storage do, and what will run on it."),
    ("Upgrade Safely", "How to decide on an upgrade, find parts that fit, add memory and change to an SSD without harm."),
    ("File Care", "How to sort, name, search, compress and back up your files so that nothing important gets lost."),
    ("A Faster PC", "How to find out what slows a PC down, free up space and help it start and run faster."),
    ("Hardware Care", "How to keep a PC cool and clean, look after the battery and spot parts that are wearing out."),
    ("Home Network and Privacy", "How a home network works, how to secure your Wi-Fi and how to control what you share."),
    ("Beat Malware", "How harmful programs get in, the signs to look for, and how to remove them and stay protected."),
    ("Find and Fix", "How to track down a fault step by step, fix common problems and know when to get help."),
]
COURSE = {
    "title": "Computer Essentials: Look After Your PC",
    "page_title": "Intermediate computer course: look after your PC, free",
    "intro": "Find out what is inside your PC, upgrade it safely, back up your files, make it faster and fix common faults. You practise on the page, so a mistake cannot harm your own computer. You help Tess, whose garden PC is getting slow, and Ivan, who has an older one.",
    "description": "Free intermediate computer course: PC specs and upgrades, backups, a faster PC, Wi-Fi security, removing malware and fixing faults, with practice on the page.",
    "level": "Intermediate",
    "lang": "win",
    "teaches": "Finding your PC's specs, what the processor, memory and storage do, checking whether software will run, deciding on an upgrade, finding parts that fit, working safely, adding memory, changing to an SSD, naming and backing up files, getting files back, speeding up Windows, hardware care, home Wi-Fi security, sharing, malware removal, drivers, Safe Mode and recovery tools",
    "before": "Do <a href=\"../computer-course/index.html\">Computer Essentials Basic</a> first, or be able to use the mouse, open apps and find your files. For ages 12 and up, and for adults of any age.",
    "device_note": "Best on a computer or tablet with a bigger screen. It works on a phone too.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea and then lets you try it.",
        "<strong>Practise with safe activities:</strong> you work on a pretend PC that lives only on this page. It cannot see or change your own computer. <strong>Submit</strong> checks your work and tells you what to do next.",
        "<strong>One story:</strong> Tess's PC at Green Lane Community Garden, a made-up garden, is a year old and getting slow. Ivan has an older PC and asks for help.",
        "<strong>Your own PC:</strong> your own PC may look a little different from the pictures. Names and colours change with the make and the updates.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Start again</strong> gives you a fresh practice PC.",
    ],
    "trademark": "Microsoft and Windows are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.",
    "next_course": {"href": "../computer-course-3/index.html", "label": "Next: Computer Essentials Advanced"},
    "sections": [],
}

if __name__ == "__main__":
    for n, (title, summary) in enumerate(SECTIONS, 1):
        if importlib.util.find_spec(f"make_computer_course2_s{n}") is None:
            continue
        write(n, importlib.import_module(f"make_computer_course2_s{n}").L)
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
    old = OUT / "course.json"
    if old.exists():   # keeps the section pictures that a diagram script added
        pictures = {s["number"]: s["picture"] for s in json.loads(old.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
        for s in COURSE["sections"]:
            if s["number"] in pictures:
                s["picture"] = pictures[s["number"]]
    OUT.mkdir(parents=True, exist_ok=True)
    old.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
