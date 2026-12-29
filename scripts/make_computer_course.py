"""Writes content/computer-course: course.json, and every section from its own script make_computer_course_s1.py to _s11.py
(Computer Essentials Basic, /computer-course/). A section whose script is not there yet is left out.
Run this after a change of words, then WIN_OUT=content/computer-course node scripts/test_win_course.js, then generate.py. Never edit the JSON."""
import importlib
import importlib.util
import json

from computer_course_lib import OUT, write

SECTIONS = [
    ("What Is a Computer?", "The main parts of a computer, what each one does, and the difference between hardware and software."),
    ("Set Up and Switch On", "How to place a PC safely, connect the cables, switch it on and sign in for the first time."),
    ("Mouse, Touchpad and Keyboard", "How to point, click, drag and scroll, and how to type with the keyboard."),
    ("Your Desktop", "The parts of the desktop: icons, the taskbar, the Start menu and the clock."),
    ("Files and Folders", "How files and folders keep your work in order, and how to save, find and move them."),
    ("Get Online", "How to connect to the internet, open web pages, search, judge what you read and send email."),
    ("Apps", "What an app is, how to open and close one, and how to add or remove apps."),
    ("Stay Safe", "How to guard your passwords, spot scams and fake support calls, and keep your PC protected."),
    ("Everyday Life Online", "How to fill in forms, shop and pay safely, make video calls, and be kind and fair online."),
    ("Print, Scan and Create", "How to print and scan a page, write a short letter and make the screen easier to use."),
    ("Look After Your PC", "How to clean your PC, tidy and back up your files, install updates and recycle an old PC."),
]
COURSE = {
    "title": "Computer Essentials: Start from Zero",
    "page_title": "Computer course for complete beginners: free",
    "intro": "Learn to use a computer from the very start. You practise on a safe pretend PC on the page, so you can click anything without harming your own computer. You start with what a computer is and finish by looking after one.",
    "description": "A free computer course for complete beginners on Windows PCs. Learn the parts, the mouse, files, the internet and staying safe.",
    "level": "Beginner",
    "lang": "win",
    "teaches": "What a computer is, setting up and switching on, the mouse, touchpad and keyboard, the desktop, files and folders, getting online, apps, staying safe, everyday life online, printing and scanning, and looking after your PC",
    "before": "No experience needed. For ages 12 and up, and for adults of any age who have never used a computer.",
    "device_note": "Best on a computer or tablet with a bigger screen. It works on a phone too.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea and then lets you try it.",
        "<strong>Practise with safe activities:</strong> you work on a pretend PC that lives only on this page. It cannot see or change your own computer. <strong>Submit</strong> checks your work and tells you what to do next.",
        "<strong>One story:</strong> you help Tess, who has bought her first PC for Green Lane Community Garden, a made-up garden, with her friend Ivan.",
        "<strong>Your own PC:</strong> your own PC may look a little different from the pictures. Names and colours change with the make and the updates.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Start again</strong> gives you a fresh practice PC.",
    ],
    "trademark": "Microsoft and Windows are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.",
    "next_course": {"href": "../windows-course/index.html", "label": "Next: Windows 11"},
    "sections": [],
}

if __name__ == "__main__":
    for n, (title, summary) in enumerate(SECTIONS, 1):
        if importlib.util.find_spec(f"make_computer_course_s{n}") is None:
            continue
        write(n, importlib.import_module(f"make_computer_course_s{n}").L)
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
    old = OUT / "course.json"
    if old.exists():   # keeps the section pictures that a diagram script added
        pictures = {s["number"]: s["picture"] for s in json.loads(old.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
        for s in COURSE["sections"]:
            if s["number"] in pictures:
                s["picture"] = pictures[s["number"]]
    OUT.mkdir(parents=True, exist_ok=True)
    old.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
