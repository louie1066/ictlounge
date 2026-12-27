"""Writes content/windows-course: course.json, and every section from its own script make_win_course_s1.py to _s10.py
(Windows 11, /windows-course/). A section whose script is not there yet is left out.
Run this after a change of words, then node scripts/test_win_course.js, then generate.py. Never edit the JSON."""
import importlib
import importlib.util
import json

from win_course_lib import OUT, write

SECTIONS = [
    ("Meet the Desktop", "Basic. Sign in, find your way round the desktop, open apps and turn the PC off properly."),
    ("Windows and Text", "Basic. Move and size windows, type in Notepad, copy, paste and save your work."),
    ("Files and Folders", "Basic. Make folders, name files, move and copy them and get deleted files back."),
    ("Everyday Settings", "Basic. Join Wi-Fi, set the sound and screen, and choose your own look."),
    ("Find and Organise", "Intermediate. Search for anything, sort long lists, use tabs, zip files, USB sticks and OneDrive."),
    ("Work Faster", "Intermediate. Snap windows, use more desktops, keyboard shortcuts, clipboard history and screenshots."),
    ("Apps and Devices", "Intermediate. Add and remove apps, print, and connect Bluetooth devices and a second screen."),
    ("Make Windows Fit You", "Intermediate. Change Start and the taskbar, and make the PC easier to see, hear and control."),
    ("Safe and Private", "Advanced. PINs, accounts, updates, scam messages, virus scans and app permissions."),
    ("Fix It Yourself", "Advanced. Stop frozen apps, free up space, fix the internet, back up and get files back."),
]
COURSE = {
    "title": "Windows 11: Know Your PC",
    "page_title": "Windows 11 course for beginners: free and safe",
    "intro": "Learn to use Windows 11 by doing it. You practise on a safe pretend PC on the page, so you can click anything without harming your own computer. You start by signing in and finish by fixing problems yourself.",
    "description": "A free Windows 11 course for beginners. Practise on a safe pretend desktop in your browser: apps, files, settings, shortcuts, safety and simple fixes.",
    "level": "Beginner",
    "lang": "win",
    "teaches": "Using Windows 11: the desktop, taskbar and Start menu, windows and Notepad, files and folders in File Explorer, Settings, searching, zip files and OneDrive, Snap and keyboard shortcuts, screenshots, apps and devices, accessibility, accounts, updates, online safety, backup and troubleshooting",
    "before": "You do not need to know anything first, and you do not need Windows. If you can click or tap, you can start. For ages 12 and up, and for anyone who wants to learn.",
    "device_note": "Best on a computer or tablet with a bigger screen. It works on a phone too.",
    "how": [
        "<strong>Three levels in one course:</strong> Sections 1 to 4 are Basic, 5 to 8 are Intermediate, and 9 and 10 are Advanced. You can stop after any level.",
        "<strong>Learn:</strong> each lesson explains one idea and then lets you try it.",
        "<strong>Practise:</strong> you work on a safe pretend desktop that lives only on this page. It cannot see or change your own computer. <strong>Submit</strong> checks your work and tells you what to do next.",
        "<strong>One story:</strong> you are Riley, the new helper at Moonlight Cinema, a made-up small cinema. You help Noor, the manager, and Omar, who runs the snack bar.",
        "<strong>Your own PC:</strong> Windows changes a little with updates. This course follows the Windows 11 2026 Update (version 26H2). Your screen may look a little different.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Start again</strong> gives you a fresh practice PC.",
    ],
    "trademark": "Microsoft and Windows are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.",
    "next_course": {"href": "../cmd-course/index.html", "label": "Next: Command Prompt"},   # generate.py takes the button away while that course is hidden
    "sections": [],
}

if __name__ == "__main__":
    for n, (title, summary) in enumerate(SECTIONS, 1):
        if importlib.util.find_spec(f"make_win_course_s{n}") is None:
            continue
        write(n, importlib.import_module(f"make_win_course_s{n}").L)
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
    old = OUT / "course.json"
    if old.exists():   # keeps the section pictures that a diagram script added
        pictures = {s["number"]: s["picture"] for s in json.loads(old.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
        for s in COURSE["sections"]:
            if s["number"] in pictures:
                s["picture"] = pictures[s["number"]]
    OUT.mkdir(parents=True, exist_ok=True)
    old.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
