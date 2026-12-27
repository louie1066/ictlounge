"""Writes content/cmd-course: course.json, and every section from its own script make_cmd_course_s1.py to _s9.py (Command Prompt, /cmd-course/).
Run this after a change of words, then make_cmd_diagrams.py (it adds the section pictures to course.json), then
node scripts/test_cmd_course.js, then generate.py. Never edit the JSON."""
import importlib
import json

from cmd_course_lib import OUT, write

SECTIONS = [
    ("Meet the Command Prompt", "Basic. Type your first commands, read the prompt, ask for help and fix mistakes."),
    ("Find Your Way Around", "Basic. Read a path, list folders, move between them and find a lost file."),
    ("Make and Read Files", "Basic. Make folders and text files, add to them and read them in the window."),
    ("Copy, Move, Rename, Delete", "Basic. Put files in order, and learn the habits that stop you deleting the wrong thing."),
    ("Many Files at Once", "Intermediate. Work on hundreds of files with one line, see hidden files and make a real backup."),
    ("Search, Sort and Join", "Intermediate. Find words in files, sort lines and join commands with the pipe."),
    ("PC and Network Check-up", "Intermediate. See what the PC is doing, close a stuck program and find out why the internet does not work."),
    ("Batch Files", "Advanced. Put commands in a file. Use variables, questions and IF to make the file think."),
    ("Loops, Menus and the Final Project", "Advanced. Repeat jobs, build a menu and write your own station manager."),
]
COURSE = {
    "title": "Command Prompt: Take Control of Your PC",
    "page_title": "Learn Command Prompt: Free Windows CMD Course",
    "intro": "Learn to work with Windows by typing commands. You practise in a safe Command Prompt on the page, so it works on any device and cannot harm your own computer. You start with your first command and finish with batch files that do whole jobs for you.",
    "description": "A free Command Prompt course for beginners. Practise CMD safely in your browser: folders, files, backups, search, network checks and your own batch files.",
    "level": "Beginner",
    "teaches": "The Windows Command Prompt (cmd): folders and paths, making, copying, moving and deleting files, wildcards, backups with robocopy, find and findstr, pipes and redirection, tasklist, ipconfig and ping, and batch files with variables, IF, FOR and menus",
    "before": "You do not need to know anything first, and you do not need Windows. If you can type, you can start. For ages 12 and up, and for adults.",
    "device_note": "Best with a keyboard, on a computer or tablet. It works on a phone too.",
    "how": [
        "<strong>Three levels in one course:</strong> Sections 1 to 4 are Basic, 5 to 7 are Intermediate, and 8 and 9 are Advanced. You can stop after any level.",
        "<strong>Learn:</strong> each lesson explains one idea. Click <strong>Try it</strong> to run the examples yourself.",
        "<strong>Type:</strong> each task gives you a practice PC with its own files. <strong>Submit</strong> checks your work and tells you what to fix.",
        "<strong>One story:</strong> you are the new helper at Comet FM, a made-up school radio station. You tidy its PC, find its problems and build its tools.",
        "<strong>Safe:</strong> the practice PC lives only on this page. It copies the most useful parts of the real Command Prompt, not everything.",
        "<strong>Stuck?</strong> Open the hint, or ask for more help under the task.",
        "<strong>Save:</strong> your progress is kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). <strong>Start again</strong> gives you a fresh practice PC.",
    ],
    "trademark": "Microsoft and Windows are trademarks of the Microsoft group of companies. This course is not made or endorsed by Microsoft.",
    "next_course": {"href": "../python-course/index.html", "label": "Next: Python Basic"},
    "sections": [],
}

if __name__ == "__main__":
    for n, (title, summary) in enumerate(SECTIONS, 1):
        write(n, importlib.import_module(f"make_cmd_course_s{n}").L)
        COURSE["sections"].append({"number": n, "title": title, "summary": summary, "file": f"section-{n}.json"})
    old = OUT / "course.json"
    if old.exists():   # keeps the section pictures that make_cmd_diagrams.py added
        pictures = {s["number"]: s["picture"] for s in json.loads(old.read_text(encoding="utf-8"))["sections"] if s.get("picture")}
        for s in COURSE["sections"]:
            if s["number"] in pictures:
                s["picture"] = pictures[s["number"]]
    old.write_text(json.dumps(COURSE, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
