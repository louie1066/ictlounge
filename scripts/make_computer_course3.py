"""Writes content/computer-course-3: course.json, and every section from its own script make_computer_course3_s1.py to _s7.py
(Computer Essentials Advanced, /computer-course-3/). A section whose script is not there yet is left out.
Run this after a change of words, then WIN_OUT=content/computer-course-3 node scripts/test_win_course.js, then generate.py. Never edit the JSON."""
import importlib
import importlib.util
import json

from computer_course3_lib import OUT, write

SECTIONS = [
    ("System Tools", "How to read the Event Viewer, check services, change partitions and find your way in UEFI and the registry."),
    ("Repair by Command", "How to open a command window as administrator, check a drive, repair Windows and update your apps."),
    ("Lock It Down", "How to set up safer accounts, encrypt a drive, check the firewall, set permissions and get remote help safely."),
    ("Virtual Machines and a Clean Install", "How to run a PC inside your PC, test things safely and install Windows again from the start."),
    ("Portable Systems on USB", "How a PC starts, and how to make USB sticks that install Windows, repair a PC or run Linux."),
    ("Re-encode Video", "How video files work, and how to make them smaller, shorter or playable on other devices with FFmpeg."),
    ("Automate and Final Project", "How to write a backup script, run it on a schedule and bring everything together in one plan."),
]
COURSE = {
    "title": "Computer Essentials: Power User",
    "page_title": "Advanced computer course: Windows power user, free",
    "intro": "Use the tools that repair shops use. You practise on the page, so a mistake cannot harm your own computer. Tess now looks after all the PCs at the garden, and Ivan wants to learn too.",
    "description": "Free advanced computer course: Windows system tools, repair commands, encryption, virtual machines, bootable USB sticks, FFmpeg and automatic backups.",
    "level": "Advanced",
    "lang": "win",
    "teaches": "Event Viewer, services, partitions, UEFI and the registry, chkdsk, DISM, sfc and winget, accounts, encryption, firewall and permissions, virtual machines, clean installs, bootable USB sticks, re-encoding video with FFmpeg, backup scripts and Task Scheduler",
    "before": "Do <a href=\"../computer-course-2/index.html\">Computer Essentials Intermediate</a> first. The <a href=\"../cmd-course/index.html\">Command Prompt Basic course</a> also helps. For ages 12 and up, and for adults of any age.",
    "device_note": "Best on a computer or tablet with a bigger screen. It works on a phone too.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea and then lets you try it.",
        "<strong>Practise with safe activities:</strong> you work on a pretend PC that lives only on this page. It cannot see or change your own computer. <strong>Submit</strong> checks your work and tells you what to do next.",
        "<strong>Be careful on a real PC:</strong> some of these tools can erase files. Read the red warnings, back up first and ask an adult if the PC is not yours.",
        "<strong>One story:</strong> Tess looks after the PCs at Green Lane Community Garden, a made-up garden. Ivan helps her.",
        "<strong>Your own PC:</strong> names and buttons can change with updates, and Windows 11 Home does not have every tool.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Start again</strong> gives you a fresh practice PC.",
    ],
    "trademark": "Microsoft and Windows are trademarks of the Microsoft group of companies. Linux is a registered trademark of Linus Torvalds. This course is not made or endorsed by any company it names.",
    "next_course": {"href": "../cmd-course/index.html", "label": "Next: Command Prompt Basic"},
    "sections": [],
}

if __name__ == "__main__":
    for n, (title, summary) in enumerate(SECTIONS, 1):
        if importlib.util.find_spec(f"make_computer_course3_s{n}") is None:
            continue
        write(n, importlib.import_module(f"make_computer_course3_s{n}").L)
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
    old = OUT / "course.json"
    if old.exists():   # keeps the section pictures that a diagram script added
        pictures = {s["number"]: s["picture"] for s in json.loads(old.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
        for s in COURSE["sections"]:
            if s["number"] in pictures:
                s["picture"] = pictures[s["number"]]
    OUT.mkdir(parents=True, exist_ok=True)
    old.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
