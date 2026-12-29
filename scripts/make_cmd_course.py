"""Writes the three Command Prompt courses (content/cmd-course, -2 and -3): each course.json, and every section from its own script
make_cmd_course_s1.py to _s9.py. Sections keep the numbers 1 to 9 across the three courses.
Run this after a change of words, then make_cmd_diagrams.py (it adds the section pictures to each course.json), then
node scripts/test_cmd_course.js, then generate.py. Never edit the JSON."""
import importlib
import json

from cmd_course_lib import FOLDERS, folder, write

SECTIONS = [
    ("Meet the Command Prompt", "Type your first commands, read the prompt, ask for help and fix mistakes."),
    ("Find Your Way Around", "Read a path, list folders, move between them and find a lost file."),
    ("Make and Read Files", "Make folders and text files, add to them and read them in the window."),
    ("Copy, Move, Rename, Delete", "Put files in order, and learn the habits that stop you deleting the wrong thing."),
    ("Many Files at Once", "Work on hundreds of files with one line, see hidden files and make a real backup."),
    ("Search, Sort and Join", "Find words in files, sort lines and join commands with the pipe."),
    ("PC and Network Check-up", "See what the PC is doing, close a stuck program and find out why the internet does not work."),
    ("Batch Files", "Put commands in a file. Use variables, questions and IF to make the file think."),
    ("Loops, Menus and the Final Project", "Repeat jobs, build a menu and write your own station manager."),
]
TRADEMARK = "Microsoft and Windows are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft."
DEVICE = "Best with a keyboard, on a computer or tablet. It works on a phone too."


def how(story):
    return [
        "<strong>Learn:</strong> each lesson explains one idea. Click <strong>Try it</strong> to run the examples yourself.",
        "<strong>Type:</strong> each task gives you a practice PC with its own files. <strong>Submit</strong> checks your work and tells you what to fix.",
        story,
        "<strong>Safe:</strong> the practice PC lives only on this page. It copies the most useful parts of the real Command Prompt, not everything.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Start again</strong> gives you a fresh practice PC.",
        "<strong>Certificate:</strong> finish the last section of this course to claim it.",
    ]


COURSES = {
    "cmd-course": {
        "title": "Command Prompt Basic: Take Control of Your PC",
        "page_title": "Command Prompt Basic: Free Windows CMD Course",
        "intro": "Learn to work with Windows by typing commands. You practise in a safe Command Prompt on the page, so it works on any device and cannot harm your own computer. You start with your first command and finish by tidying a whole set of folders.",
        "description": "A free Command Prompt course for beginners. Practise CMD in your browser: type commands, find your way around and manage folders and files safely.",
        "level": "Beginner",
        "teaches": "The Windows Command Prompt (cmd): commands and help, folders and paths, and making, reading, copying, moving, renaming and deleting files",
        "before": "You do not need to know anything first, and you do not need Windows. If you can type, you can start. For ages 12 and up, and for adults.",
        "device_note": DEVICE,
        "how": how("<strong>One story:</strong> you are the new helper at Comet FM, a made-up school radio station. You learn your way around its PC and tidy it."),
        "trademark": TRADEMARK,
        "next_course": {"href": "../cmd-course-2/index.html", "label": "Next: Command Prompt Intermediate"},
        "sections": [],
    },
    "cmd-course-2": {
        "title": "Command Prompt Intermediate: Find and Fix",
        "page_title": "Command Prompt Intermediate: Free CMD Course",
        "intro": "Work faster with the Command Prompt. Handle many files with one line, search and sort their words, and check what a PC and its network are doing, all on a safe practice PC on the page.",
        "description": "Free intermediate Command Prompt course: wildcards, robocopy backups, find and findstr, pipes, tasklist, ipconfig and ping, practised in your browser.",
        "level": "Intermediate",
        "teaches": "The Windows Command Prompt (cmd): wildcards, hidden files, backups with robocopy, find and findstr, sorting, pipes and redirection, tasklist, taskkill, ipconfig and ping",
        "before": "Do <a href=\"../cmd-course/index.html\">Command Prompt Basic</a> first, or be able to move between folders and copy, move and delete files by typing. For ages 12 and up, and for adults.",
        "device_note": DEVICE,
        "how": how("<strong>One story:</strong> you are still the computer helper at Comet FM, a made-up school radio station. Now you find files fast and solve its PC problems."),
        "trademark": TRADEMARK,
        "next_course": {"href": "../cmd-course-3/index.html", "label": "Next: Command Prompt Advanced"},
        "sections": [],
    },
    "cmd-course-3": {
        "title": "Command Prompt Advanced: Batch Files",
        "page_title": "Command Prompt Advanced: Free Batch File Course",
        "intro": "Write batch files that do whole jobs for you. Use variables, questions, IF, loops and menus, and finish by building your own station manager on a safe practice PC on the page.",
        "description": "Free batch file course: write Windows .bat files with variables, questions, IF, FOR loops and menus, and practise them safely in your browser.",
        "level": "Advanced",
        "teaches": "Windows batch files: echo, variables, set /p and set /a, IF, FOR, goto and labels, choice, menus, logs and a final project",
        "before": "Do <a href=\"../cmd-course-2/index.html\">Command Prompt Intermediate</a> first, or be confident with folders, files, wildcards and redirection. For ages 12 and up, and for adults.",
        "device_note": DEVICE,
        "how": how("<strong>One story:</strong> you are still the computer helper at Comet FM, a made-up school radio station. Now you build the tools that run its daily jobs."),
        "trademark": TRADEMARK,
        "next_course": {"href": "../python-course/index.html", "label": "Next: Python Basic"},
        "sections": [],
    },
}

if __name__ == "__main__":
    for slug, course in COURSES.items():
        for n in FOLDERS[slug]:
            title, summary = SECTIONS[n - 1]
            write(n, importlib.import_module(f"make_cmd_course_s{n}").L)
            course["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
        path = folder(FOLDERS[slug][0]) / "course.json"
        if path.exists():   # keeps the section pictures that make_cmd_diagrams.py added
            pictures = {s["number"]: s["picture"] for s in json.loads(path.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
            for s in course["sections"]:
                if s["number"] in pictures:
                    s["picture"] = pictures[s["number"]]
        path.write_text(json.dumps(course, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
