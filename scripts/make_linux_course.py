"""Writes the three Linux courses (content/linux-course, -2 and -3): each course.json, and every section from its own script
make_linux_course_s1.py to _s14.py. Sections keep the numbers 1 to 14 across the three courses.
Run this after a change of words, then make_linux_diagrams.py (it adds the section pictures to each course.json), then
node scripts/test_linux_course.js, then generate.py. Never edit the JSON."""
import importlib
import json
import sys

from linux_course_lib import FOLDERS, folder, write

SECTIONS = [
    ("Meet the Terminal", "Type your first commands, read the prompt, ask for help and fix mistakes."),
    ("Find Your Way Around", "See where you are, list folders and move between them."),
    ("Make and Read Files", "Make folders and files, read them, and write in them with nano."),
    ("Copy, Move and Delete", "Put files in order, delete with care, and pass the Basic challenge."),
    ("Many Files at Once", "Work on many files with one line, and find a lost one."),
    ("Search and Connect", "Find words in files, save results and join commands with the pipe."),
    ("Work on Text", "Cut, sort, count and change the lines of a file."),
    ("Permissions and Users", "Read and change who may do what, and use sudo with care."),
    ("Archives and Disk Space", "Pack files, find what fills the disk, and make a backup you have tested."),
    ("Programs and Services", "See what is running, stop what is stuck, and read a service's log."),
    ("Software and Networks", "Install programs, test a connection, and work on another computer."),
    ("Make the Shell Yours", "Use variables, short names of your own and the order Bash reads a line."),
    ("Shell Scripts", "Write scripts that take input, decide, repeat and check for mistakes."),
    ("Automate, Challenge and Final Project", "Let jobs run by themselves, then build the station manager."),
]
TRADEMARK = ("Linux is a registered trademark of Linus Torvalds. Ubuntu is a registered trademark of Canonical Ltd. "
             "This course is not made or endorsed by either of them.")
DEVICE = "Best with a keyboard, on a computer or tablet. It works on a phone too."


def how(story):
    return [
        "<strong>Learn:</strong> each lesson explains one idea. Click <strong>Try it</strong> to run the examples yourself.",
        "<strong>Type:</strong> each task gives you a practice computer with its own files. <strong>Submit</strong> checks your work and tells you what to fix.",
        story,
        "<strong>Safe:</strong> the practice computer lives only on this page. It copies the most useful parts of Ubuntu, a popular version of Linux, not everything.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task. For more room, open the task in the <a href=\"../tools/linux-terminal.html\">Linux Terminal</a>.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Start again</strong> gives you a fresh practice computer.",
        "<strong>Certificate:</strong> finish the last section of this course to claim it.",
    ]


COURSES = {
    "linux-course": {
        "title": "Linux Basic: Your First Commands",
        "page_title": "Linux Basic: Free Linux Commands Course for Beginners",
        "intro": "Learn to use Linux by typing commands. You practise in a safe terminal on the page, so it works on any device and cannot harm your own computer. You start with your first command and finish by putting a whole set of folders in order.",
        "description": "A free Linux commands course for beginners. Practise in your browser: type commands, move around folders, and make, read, copy and delete files safely.",
        "level": "Beginner",
        "teaches": "The Linux command line (Bash on Ubuntu): commands, options and help, folders and paths, and making, reading, editing, copying, moving and deleting files",
        "before": "You do not need to know anything first, and you do not need Linux. If you can type, you can start. For ages 12 and up, and for adults.",
        "device_note": DEVICE,
        "how": how("<strong>One story:</strong> you are Robin, the new helper at Puffin Point, a made-up wildlife station. You learn your way around its computer and tidy it."),
        "trademark": TRADEMARK,
        "next_course": {"href": "../linux-course-2/index.html", "label": "Next: Linux Intermediate"},
        "sections": [],
    },
    "linux-course-2": {
        "title": "Linux Intermediate: Search, Connect and Protect",
        "page_title": "Linux Intermediate: Free Course on grep, Pipes and chmod",
        "intro": "Work faster with Linux. Handle many files with one line, search and sort their words, join commands together, and decide who may open what. You practise everything in a safe terminal on the page.",
        "description": "Free intermediate Linux course: wildcards, find, grep, pipes, sed and awk, permissions, users, sudo and tar backups, practised in your browser.",
        "level": "Intermediate",
        "teaches": "The Linux command line (Bash on Ubuntu): wildcards and find, grep, redirection and pipes, cut, sort, uniq, tr, sed and awk, permissions, users and groups, sudo, archives, disk space and backups",
        "before": "Do <a href=\"../linux-course/index.html\">Linux Basic</a> first, or be able to move between folders and copy, move and delete files by typing. For ages 12 and up, and for adults.",
        "device_note": DEVICE,
        "how": how("<strong>One story:</strong> you are still Robin, the computer helper at Puffin Point, a made-up wildlife station. Now you find things fast and keep them safe."),
        "trademark": TRADEMARK,
        "next_course": {"href": "../linux-course-3/index.html", "label": "Next: Linux Advanced"},
        "sections": [],
    },
    "linux-course-3": {
        "title": "Linux Advanced: Run It, Script It, Automate It",
        "page_title": "Linux Advanced: Free Bash Scripting and Admin Course",
        "intro": "Look after a whole Linux computer. Control programs and services, install software, work on another computer, and write Bash scripts that do whole jobs. You finish by building a station manager in a safe terminal on the page.",
        "description": "Free advanced Linux course: processes, systemd services, apt, ssh, networks, Bash scripts and cron jobs, with a final project, all in your browser.",
        "level": "Advanced",
        "teaches": "Linux administration and Bash scripting (Ubuntu): processes, signals, systemd services and logs, apt, network tests, curl, ssh and rsync, variables, .bashrc, scripts with if, case, loops, functions and exit status, and cron",
        "before": "Do <a href=\"../linux-course-2/index.html\">Linux Intermediate</a> first, or be confident with pipes, permissions and sudo. For ages 12 and up, and for adults.",
        "device_note": DEVICE,
        "how": how("<strong>One story:</strong> you are still Robin, the computer helper at Puffin Point, a made-up wildlife station. Now you keep its services running and build the tools for its daily jobs."),
        "trademark": TRADEMARK,
        "next_course": {"href": "../python-course/index.html", "label": "Next: Python Basic"},
        "sections": [],
    },
}

if __name__ == "__main__":
    only = [int(n) for n in sys.argv[1:]]   # make_linux_course.py 3 5: writes only these sections again (course.json always)
    for slug, course in COURSES.items():
        for n in FOLDERS[slug]:
            title, summary = SECTIONS[n - 1]
            if not only or n in only:
                write(n, importlib.import_module(f"make_linux_course_s{n}").L)
            course["sections"].append({"number": n, "title": title, "summary": summary, **({"file": f"section-{n}.json"} if (folder(n) / f"section-{n}.json").exists() else {})})
        path = folder(FOLDERS[slug][0]) / "course.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():   # keeps the section pictures that make_linux_diagrams.py added
            pictures = {s["number"]: s["picture"] for s in json.loads(path.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
            for s in course["sections"]:
                if s["number"] in pictures:
                    s["picture"] = pictures[s["number"]]
        path.write_text(json.dumps(course, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
