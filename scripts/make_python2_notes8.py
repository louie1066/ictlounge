"""Writes content/python-course-2/notes-8.json: the Section 8 notes page of Python Course 2 (File Handling).
Edit this script and run it again (python3 scripts/make_python2_notes8.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 30 characters or fewer, so they fit a 390px phone screen.
"vfiles" on an example, task or trace gives the virtual files it starts with, {"pets.txt": [lines]} (an empty {} = a write-only task).
The script writes the JSON only when:
- every code and pseudocode line is 30 characters or fewer,
- every trace matches a real Python run, with real files in a temporary folder (a file trace is checked after each write),
- every example and practice solution runs with real files and shows (or saves) what its task text promises (RUNS)."""
import builtins
import contextlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "python-course-2" / "notes-8.json"
SECTION = json.loads((ROOT / "content" / "python-course-2" / "section-8.json").read_text(encoding="utf-8"))
AR = "\u2190"   # pseudocode arrow
MAX = 30        # longest code or pseudocode line
TURN = "# Write the Python here"

# Diagram alt texts come from the Section 8 lessons, so the notes and the lessons never disagree
ALT = {}
LESSON_TERMS = {}
for les in SECTION["lessons"]:
    for st in les["steps"]:
        im = st.get("image")
        if im:
            ALT[im["src"].split("/")[-1]] = im["alt"]
        for t in st.get("terms", []):
            LESSON_TERMS[t["word"]] = t


def img(src, caption, height=450):
    return {"src": f"python-course-2/{src}", "alt": ALT[src], "width": 640, "height": height, "caption": caption}


def term(word, say, eg=None, mark=None):
    out = {"term": word, "say": say}
    if eg:
        out["eg"] = eg
    if mark:
        out["mark"] = mark
    return out


def old(word):
    """A key word card of a Section 8 lesson, reused on this page."""
    t = LESSON_TERMS[word]
    return term(t["word"], t["say"], t.get("eg"), t.get("mark"))


def task(level, title, text, starter, solution, pseudo=None, solution_pseudo=None, explain=None, vfiles=None):
    out = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution}
    if pseudo:
        out["pseudo"] = pseudo
    if solution_pseudo:
        out["solution_pseudo"] = solution_pseudo
    if explain:
        out["explain"] = explain
    if vfiles is not None:
        out["vfiles"] = vfiles
    return out


TRACES = []   # (concept id, trace, kind) checked against a real run


def trace(cid, ask, code, columns, rows, explain, given=1, pseudo=None, vfiles=None):
    out = {"ask": ask, "code": code}
    if pseudo:
        out["pseudo"] = pseudo
    if vfiles:
        out["vfiles"] = vfiles
    out.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    TRACES.append((cid, out))
    return out


FILETRACES = []   # a table of "what the file holds" after each write


def file_trace(cid, ask, code, rows, explain, vfiles=None):
    out = {"ask": ask, "code": code, "columns": ["n", "FILE holds"], "rows": rows, "given": 1, "explain": explain}
    if vfiles:
        out["vfiles"] = vfiles
    FILETRACES.append((cid, out))
    return out


RUNS = []   # (concept id, label, code lines, inputs, starting files, texts the output and files must hold)


def runs(cid, label, code, inputs, files, *want):
    RUNS.append((cid, label, code, inputs, files or {}, want))


concepts = []

# 1. Why use files ---------------------------------------------------------------------------
C = "why-use-files"
PETS = {"pets.txt": ["cat", "dog", "fish"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Why use files?",
    "intro": "<p>A program forgets everything when it stops. A <strong>file</strong> keeps data in storage, so the next run can load it again. "
             "Every file job has three steps: open, use, close.</p>",
    "terms": [
        old("File"),
        old("Text file"),
        term("Storage", "The place where files are kept. It keeps them when the power is off, unlike a variable.", eg="best.txt", mark=".txt"),
        old("open()"),
        term("File variable", "The name, such as f, that stands for the open file. You use it to read, write and close.", eg="f = open(\"pets.txt\", \"r\")", mark="f"),
        old("Mode"),
        old("close()"),
        old("OPENFILE"),
    ],
    "steps": [
        "Variables live in the computer's memory. When the program ends, they are gone.",
        "A file lives in storage, so it is still there the next time the program runs.",
        "<strong>Open</strong> the file: <code>f = open(\"pets.txt\", \"r\")</code>. The <code>\"r\"</code> means read.",
        "<strong>Use</strong> it. <code>f.read()</code> gives everything in the file as one string.",
        "<strong>Close</strong> it when you have finished: <code>f.close()</code>.",
        "The file name must be complete, with the <code>.txt</code>, and in quotes.",
        "In pseudocode: <code>OPENFILE \"pets.txt\" FOR READ</code>, then <code>READFILE</code>, then <code>CLOSEFILE</code>.",
    ],
    "images": [
        img("file-keeps-data.svg", "Variables disappear. A file stays.", 450),
        img("file-open-close.svg", "Open, use, close.", 460),
        img("file-pseudo-python.svg", "Pseudocode beside Python.", 450),
    ],
    "example": {
        "title": "show the pets",
        "intro": "<p>Click <strong>Try it</strong>. Look at the Files panel: it holds <code>pets.txt</code>. Then change the file name and run it again.</p>",
        "code": ['f = open("pets.txt", "r")', "text = f.read()", "f.close()", "print(text)"],
        "pseudo": ['OPENFILE "pets.txt" FOR READ', 'READFILE "pets.txt", Text', 'CLOSEFILE "pets.txt"', "OUTPUT Text"],
        "vfiles": PETS,
        "explain": [
            "The program shows <code>cat</code>, <code>dog</code> and <code>fish</code>, one on each line.",
            "<code>read()</code> gets every line at once. <code>READFILE</code> gets one line, so pseudocode often uses a loop (see part 2).",
            "Change the name to <code>\"pet.txt\"</code> and the program stops with an error, because no file has that name.",
        ],
    },
    "mistakes": [
        {"wrong": 'f = open("pets", "r")',
         "why": "The name must be complete. There is no file called pets, only pets.txt.",
         "right": 'f = open("pets.txt", "r")'},
        {"wrong": "f.close",
         "why": "Without brackets the close never happens. The brackets are what run it.",
         "right": "f.close()"},
    ],
    "practice": [
        task("Easy", "Show the motto",
             "<p>The file <code>motto.txt</code> holds the school motto. Open it, read it, close it and show it. "
             "It should show <code>Try, try again</code>.</p>",
             [TURN, ""],
             ['f = open("motto.txt", "r")', "text = f.read()", "f.close()", "print(text)"],
             pseudo=['OPENFILE "motto.txt" FOR READ', 'READFILE "motto.txt", Text', 'CLOSEFILE "motto.txt"', "OUTPUT Text"],
             explain="<p>The same three steps every time: open, use, close.</p>",
             vfiles={"motto.txt": ["Try, try again"]}),
        task("Medium", "Two files",
             "<p>Show <code>Colours:</code> and everything in <code>colours.txt</code>. Then show <code>Shapes:</code> and "
             "everything in <code>shapes.txt</code>.</p>",
             [TURN, ""],
             ['print("Colours:")', 'f = open("colours.txt", "r")', "print(f.read())", "f.close()",
              'print("Shapes:")', 'g = open("shapes.txt", "r")', "print(g.read())", "g.close()"],
             explain="<p>Each file needs its own variable name, or you close one before you open the next. Here they are <code>f</code> and <code>g</code>.</p>",
             vfiles={"colours.txt": ["red", "blue"], "shapes.txt": ["circle", "square"]}),
        task("Challenge", "Which file?",
             "<p>Ask <code>File: </code> and show everything in the file with that name. "
             "Test it: <code>pets.txt</code> shows <code>cat</code>, <code>dog</code> and <code>fish</code>. "
             "<code>menu.txt</code> shows <code>Pizza</code> and <code>Pasta</code>.</p>",
             [TURN, ""],
             ['name = input("File: ")', 'f = open(name, "r")', "text = f.read()", "f.close()", "print(text)"],
             solution_pseudo=["INPUT Name", 'OPENFILE Name FOR READ', "READFILE Name, Text", "CLOSEFILE Name", "OUTPUT Text"],
             explain="<p>The file name can be a variable. Type the whole name, such as <code>pets.txt</code>.</p>",
             vfiles={"pets.txt": ["cat", "dog", "fish"], "menu.txt": ["Pizza", "Pasta"]}),
    ],
    "remember": [
        "A file keeps data after the program ends.",
        "Open a file, use it, then close it.",
        "<code>\"r\"</code> opens a file to read it.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], PETS, "cat\ndog\nfish")
runs(C, "Show the motto", cp["practice"][0]["solution"], [], cp["practice"][0]["vfiles"], "Try, try again")
runs(C, "Two files", cp["practice"][1]["solution"], [], cp["practice"][1]["vfiles"], "Colours:\nred\nblue", "Shapes:\ncircle\nsquare")
runs(C, "Which file? pets", cp["practice"][2]["solution"], ["pets.txt"], cp["practice"][2]["vfiles"], "cat\ndog\nfish")
runs(C, "Which file? menu", cp["practice"][2]["solution"], ["menu.txt"], cp["practice"][2]["vfiles"], "Pizza\nPasta")

# 2. Reading line by line --------------------------------------------------------------------
C = "reading-line-by-line"
NAMES = {"names.txt": ["Ana", "Raj", "Lee"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Reading a file line by line",
    "intro": "<p>A text file is a list of lines. You can read one line at a time, or loop through all of them. "
             "Each line has a hidden new line at the end, so you clean it with <code>strip()</code> first.</p>",
    "terms": [
        old("readline()"),
        old("Newline"),
        old("strip()"),
        term("for line in f", "A loop that gives you the next line of the file each time, until there are no more.", eg="for line in f:", mark="line"),
        term("Empty string", "A string with nothing in it, written \"\". readline() gives it after the last line.", eg="line == \"\"", mark="\"\""),
    ],
    "steps": [
        "<code>f.readline()</code> reads the next line each time you call it.",
        "Each line ends with a hidden <code>\\n</code>. <code>print</code> adds its own, so you see blank lines.",
        "<code>line.strip()</code> removes the <code>\\n</code>. <code>\"Raj\\n\" == \"Raj\"</code> is False, but after <code>strip()</code> it is True.",
        "So always strip a line before you compare it.",
        "<code>for line in f:</code> gives you every line, one at a time. You do not need to count them.",
        "After the last line, <code>readline()</code> gives an empty string, <code>\"\"</code>. That is how a program knows it is the end.",
        "In pseudocode the loop is <code>WHILE NOT EOF(\"names.txt\")</code>. <code>EOF</code> means end of file.",
    ],
    "images": [
        img("file-newline.svg", "Every line ends with a hidden \\n.", 450),
        img("file-strip.svg", "strip() cleans the line.", 440),
        img("file-readline.svg", "readline() reads the next line each time.", 450),
    ],
    "example": {
        "title": "greet everyone",
        "intro": "<p>Click <strong>Try it</strong>. Then remove <code>.strip()</code> and run it again to see the blank lines.</p>",
        "code": ['f = open("names.txt", "r")', "for line in f:", "    name = line.strip()", '    print("Hi", name)', "f.close()"],
        "pseudo": ['OPENFILE "names.txt" FOR READ', 'WHILE NOT EOF("names.txt")', '  READFILE "names.txt", Name',
                   '  OUTPUT "Hi ", Name', "ENDWHILE", 'CLOSEFILE "names.txt"'],
        "vfiles": NAMES,
        "explain": [
            "The program shows <code>Hi Ana</code>, <code>Hi Raj</code> and <code>Hi Lee</code>.",
            "<code>for line in f</code> does the job of <code>WHILE NOT EOF</code> and <code>READFILE</code> together.",
            "In pseudocode the file reads the name without the hidden new line, so there is no strip.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": 'if line == "Raj":',
         "why": "line is Raj followed by a hidden \\n, so it never equals Raj.",
         "right": 'if line.strip() == "Raj":'},
        {"wrong": "print(line)",
         "why": "The line already ends with \\n and print adds another, so a blank line shows after each line.",
         "right": "print(line.strip())"},
    ],
    "practice": [
        task("Easy", "Say hello to the guests",
             "<p>Show <code>Hello, </code> and the name for every line of <code>guests.txt</code>. "
             "It should show <code>Hello, Mia</code>, <code>Hello, Sam</code> and <code>Hello, Zed</code>.</p>",
             [TURN, ""],
             ['f = open("guests.txt", "r")', "for line in f:", "    name = line.strip()", '    print("Hello,", name)', "f.close()"],
             pseudo=['OPENFILE "guests.txt" FOR READ', 'WHILE NOT EOF("guests.txt")', '  READFILE "guests.txt", Name',
                     '  OUTPUT "Hello, ", Name', "ENDWHILE", 'CLOSEFILE "guests.txt"'],
             explain="<p>Strip each line before you use it. <code>print</code> puts a space between <code>Hello,</code> and the name for you.</p>",
             vfiles={"guests.txt": ["Mia", "Sam", "Zed"]}),
        task("Medium", "Is the name in the club?",
             "<p>Ask <code>Name: </code> and search <code>club.txt</code> for it. Show <code>Found</code> or <code>Not found</code>. "
             "Test it: <code>Raj</code> is found. <code>Zoe</code> is not found.</p>",
             [TURN, ""],
             ['name = input("Name: ")', "found = False", 'f = open("club.txt", "r")', "for line in f:",
              "    if line.strip() == name:", "        found = True", "f.close()", "if found:", '    print("Found")', "else:", '    print("Not found")'],
             solution_pseudo=["INPUT Name", f"Found {AR} FALSE", 'OPENFILE "club.txt" FOR READ', 'WHILE NOT EOF("club.txt")',
                              '  READFILE "club.txt", Line', "  IF Line = Name", f"    THEN Found {AR} TRUE", "  ENDIF", "ENDWHILE",
                              'CLOSEFILE "club.txt"'],
             explain="<p>This is a linear search with a flag. Strip the line before you compare it, or no name ever matches.</p>",
             vfiles={"club.txt": ["Ana", "Raj", "Lee"]}),
        task("Challenge", "The highest score",
             "<p><code>scores.txt</code> holds one score on each line. Find the highest and show <code>Highest: </code> and the score. "
             "It should show <code>Highest: 20</code>.</p>",
             [TURN, ""],
             ['f = open("scores.txt", "r")', "high = 0", "for line in f:", "    n = int(line.strip())", "    if n > high:", "        high = n",
              "f.close()", 'print("Highest:", high)'],
             solution_pseudo=['OPENFILE "scores.txt" FOR READ', f"High {AR} 0", 'WHILE NOT EOF("scores.txt")', '  READFILE "scores.txt", N',
                              "  IF N > High", f"    THEN High {AR} N", "  ENDIF", "ENDWHILE", 'CLOSEFILE "scores.txt"', 'OUTPUT "Highest: ", High'],
             explain="<p>Start <code>high</code> at 0, then change it whenever a line is bigger. Turn each line into a number with <code>int()</code>.</p>",
             vfiles={"scores.txt": ["12", "7", "20", "5"]}),
    ],
    "remember": [
        "Each line ends with a hidden <code>\\n</code>.",
        "Use <code>strip()</code> before you compare or convert a line.",
        "<code>for line in f:</code> reads every line.",
    ],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the value of n and total each time round the loop.",
    ["total = 0", 'f = open("points.txt", "r")', "for line in f:", "    n = int(line.strip())", "    total = total + n", "f.close()", "print(total)"],
    ["n", "total", "OUTPUT"],
    [["", "0", ""], ["4", "4", ""], ["9", "13", ""], ["2", "15", ""], ["", "", "15"]],
    "total starts at 0. Each line is turned into a number n and added to the total: 0 + 4 = 4, then 4 + 9 = 13, then 13 + 2 = 15. The program shows 15.",
    pseudo=[f"Total {AR} 0", 'OPENFILE "points.txt" FOR READ', 'WHILE NOT EOF("points.txt")', '  READFILE "points.txt", N', f"  Total {AR} Total + N",
            "ENDWHILE", 'CLOSEFILE "points.txt"', "OUTPUT Total"],
    vfiles={"points.txt": ["4", "9", "2"]}))
runs(C, "example", cp["example"]["code"], [], NAMES, "Hi Ana\nHi Raj\nHi Lee")
runs(C, "guests", cp["practice"][0]["solution"], [], cp["practice"][0]["vfiles"], "Hello, Mia\nHello, Sam\nHello, Zed")
runs(C, "club Raj", cp["practice"][1]["solution"], ["Raj"], cp["practice"][1]["vfiles"], "Found")
runs(C, "club Zoe", cp["practice"][1]["solution"], ["Zoe"], cp["practice"][1]["vfiles"], "Not found")
runs(C, "highest", cp["practice"][2]["solution"], [], cp["practice"][2]["vfiles"], "Highest: 20")

# 3. Writing to a file -----------------------------------------------------------------------
C = "writing-to-a-file"
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Writing to a file",
    "intro": "<p>To save data, open a file with <code>\"w\"</code> and write to it. You choose what goes in each line, "
             "and you add the new line yourself.</p>",
    "terms": [
        old("Write mode"),
        term("write()", "Puts one string into the open file. It does not start a new line by itself.", eg="f.write(\"Swim\\n\")", mark="write"),
        old("Overwrite"),
        term("TypeError", "The error Python gives when a value is the wrong type, such as write() getting a number.", eg="f.write(25)", mark="25"),
        old("READFILE / WRITEFILE"),
    ],
    "steps": [
        "Open the file with <code>\"w\"</code>: <code>f = open(\"todo.txt\", \"w\")</code>. If the file does not exist, Python makes it.",
        "<code>f.write(\"Swim\\n\")</code> puts one line in the file.",
        "<code>\"w\"</code> <strong>wipes the file first</strong>. Anything that was in it is gone.",
        "<code>write()</code> only takes a string. For a number, use <code>str()</code>: <code>f.write(str(25) + \"\\n\")</code>.",
        "Add <code>\"\\n\"</code> yourself. Without it the lines run together, such as <code>251830</code>.",
        "Close the file when you have finished, so everything is saved.",
        "In pseudocode, <code>WRITEFILE</code> adds the new line by itself.",
    ],
    "images": [
        img("file-modes.svg", "Choose the mode when you open the file.", 450),
        img("file-write-wipes.svg", "\"w\" wipes the file first.", 430),
        img("file-write-line.svg", "Numbers need str(), and every line needs \\n.", 440),
    ],
    "example": {
        "title": "save the lap times",
        "intro": "<p>Click <strong>Try it</strong> and look at the Files panel: the program makes <code>laps.txt</code>. Run it twice. The file is wiped each time, so it never grows.</p>",
        "code": ["times = [12, 15, 9]", 'f = open("laps.txt", "w")', "for t in times:", '    f.write(str(t) + "\\n")', "f.close()"],
        "pseudo": ["// T is ARRAY[1:3]", 'OPENFILE "laps.txt" FOR WRITE', "FOR I " + AR + " 1 TO 3", '  WRITEFILE "laps.txt", T[I]',
                   "NEXT I", 'CLOSEFILE "laps.txt"'],
        "vfiles": {},
        "explain": [
            "<code>laps.txt</code> holds <code>12</code>, <code>15</code> and <code>9</code>, one on each line.",
            "<code>str(t)</code> turns each number into text, and <code>\"\\n\"</code> ends the line.",
            "Pseudocode <code>WRITEFILE</code> ends the line for you. In Python you add <code>\"\\n\"</code>.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "f.write(25)",
         "why": "write() needs a string. A number gives a TypeError.",
         "right": 'f.write(str(25) + "\\n")'},
        {"wrong": "f.write(name)",
         "why": "With no new line, the names join together in one line, such as AnaRajLee.",
         "right": 'f.write(name + "\\n")'},
    ],
    "practice": [
        task("Easy", "Save a greeting",
             "<p>Ask <code>Name: </code> and save <code>Hello, </code> and the name on one line in <code>hello.txt</code>. "
             "Test it: <code>Zoe</code> saves <code>Hello, Zoe</code>.</p>",
             [TURN, ""],
             ['name = input("Name: ")', 'f = open("hello.txt", "w")', 'line = "Hello, " + name', 'f.write(line + "\\n")', "f.close()"],
             solution_pseudo=["INPUT Name", f'Line {AR} "Hello, " + Name', 'OPENFILE "hello.txt" FOR WRITE', 'WRITEFILE "hello.txt", Line', 'CLOSEFILE "hello.txt"'],
             explain="<p>Join the text with <code>+</code>, then add the <code>\"\\n\"</code>. Look in the Files panel to check.</p>",
             vfiles={}),
        task("Medium", "Save the squares",
             "<p>Save the squares of 1 to 5 in <code>sq.txt</code>, one on each line. "
             "The file should hold <code>1</code>, <code>4</code>, <code>9</code>, <code>16</code> and <code>25</code>.</p>",
             [TURN, ""],
             ['f = open("sq.txt", "w")', "for n in range(1, 6):", "    sq = n * n", '    f.write(str(sq) + "\\n")', "f.close()"],
             solution_pseudo=['OPENFILE "sq.txt" FOR WRITE', "FOR N " + AR + " 1 TO 5", '  WRITEFILE "sq.txt", N * N', "NEXT N",
                              'CLOSEFILE "sq.txt"'],
             explain="<p><code>range(1, 6)</code> gives 1 to 5. Each square is a number, so use <code>str()</code> before you write it.</p>",
             vfiles={}),
        task("Challenge", "Save the passes",
             "<p>The list holds exam marks. Save only the marks that are 50 or more in <code>pass.txt</code>, one on each line. "
             "The file should hold <code>72</code>, <code>90</code> and <code>61</code>.</p>",
             ["marks = [45, 72, 38, 90, 61]", TURN, ""],
             ["marks = [45, 72, 38, 90, 61]", 'f = open("pass.txt", "w")', "for m in marks:", "    if m >= 50:", '        f.write(str(m) + "\\n")', "f.close()"],
             explain="<p>An <code>if</code> inside the loop picks the marks to save. The file is opened once, before the loop.</p>",
             vfiles={}),
    ],
    "remember": [
        "<code>\"w\"</code> wipes the file first.",
        "<code>write()</code> only takes strings: use <code>str()</code> for numbers.",
        "Add <code>\"\\n\"</code> yourself to end each line.",
    ],
})
cp = concepts[-1]
cp["trace"].append(file_trace(
    C, "Trace the program. The first row is done for you. Write the lines the file holds after each write, with commas between them.",
    ['names = ["Ana", "Raj", "Lee"]', 'f = open("class.txt", "w")', "for n in names:", '    f.write(n + "\\n")', "f.close()"],
    [["", "empty"], ["Ana", "Ana"], ["Raj", "Ana, Raj"], ["Lee", "Ana, Raj, Lee"]],
    "The file starts empty because \"w\" wipes it. Every write adds one line at the end, so after three passes the file holds Ana, Raj and Lee."))
runs(C, "example", cp["example"]["code"], [], {}, "[laps.txt]12\n15\n9\n")
runs(C, "greeting", cp["practice"][0]["solution"], ["Zoe"], {}, "[hello.txt]Hello, Zoe\n")
runs(C, "squares", cp["practice"][1]["solution"], [], {}, "[sq.txt]1\n4\n9\n16\n25\n")
runs(C, "passes", cp["practice"][2]["solution"], [], {}, "[pass.txt]72\n90\n61\n")

# 4. Adding to a file ------------------------------------------------------------------------
C = "adding-to-a-file"
VISIT = {"book.txt": ["Ana", "Raj"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Adding to a file",
    "intro": "<p>Sometimes you want to keep what is already in a file and add more. Open it with <code>\"a\"</code>, "
             "which means append, and every new line goes at the end.</p>",
    "terms": [
        old("Append mode"),
        term("Log file", "A file that keeps growing, with a new line added each time something happens.", eg="open(\"log.txt\", \"a\")", mark="\"a\""),
    ],
    "steps": [
        "Open with <code>\"a\"</code>: <code>f = open(\"book.txt\", \"a\")</code>.",
        "Every <code>write()</code> adds its line after the old lines. The old lines stay.",
        "If the file does not exist yet, <code>\"a\"</code> makes it, just like <code>\"w\"</code>.",
        "Run the program again and another line is added. A file that grows like this is a log file.",
        "Choose <code>\"w\"</code> to start again, or <code>\"a\"</code> to keep and add.",
        "Pseudocode only has <code>FOR READ</code> and <code>FOR WRITE</code> here, so <code>\"a\"</code> is a Python extra.",
    ],
    "images": [
        img("file-append.svg", "The old lines stay, and the new line goes last.", 420),
    ],
    "example": {
        "title": "the visitor book",
        "intro": "<p>Click <strong>Try it</strong>. Run it twice with two different names. Then change <code>\"a\"</code> to <code>\"w\"</code> and run it again.</p>",
        "code": ['name = input("Name: ")', 'f = open("book.txt", "a")', 'f.write(name + "\\n")', "f.close()", 'print("Welcome,", name)'],
        "pseudo": ["INPUT Name", '// "a" is a Python extra:', "// adds the line at the end", 'WRITEFILE "book.txt", Name', 'OUTPUT "Welcome, ", Name'],
        "vfiles": VISIT,
        "explain": [
            "Every run adds one name to the end of <code>book.txt</code>. Ana and Raj stay.",
            "With <code>\"w\"</code> the file would hold only the newest name.",
        ],
    },
    "mistakes": [
        {"wrong": 'f = open("log.txt", "w")',
         "why": "\"w\" wipes the log every time, so only the newest line is left. A log needs append.",
         "right": 'f = open("log.txt", "a")'},
        {"wrong": "f.write(name)",
         "why": "With no new line, each name joins the last one, such as AnaRajLee.",
         "right": 'f.write(name + "\\n")'},
    ],
    "practice": [
        task("Easy", "Add a pet",
             "<p><code>pets.txt</code> holds <code>cat</code> and <code>dog</code>. Add <code>fish</code> at the end. "
             "The file should then hold <code>cat</code>, <code>dog</code> and <code>fish</code>.</p>",
             [TURN, ""],
             ['f = open("pets.txt", "a")', 'f.write("fish\\n")', "f.close()"],
             solution_pseudo=['OPENFILE "pets.txt" FOR WRITE', 'WRITEFILE "pets.txt", "fish"', 'CLOSEFILE "pets.txt"'],
             explain="<p>The mode <code>\"a\"</code> keeps cat and dog. In pseudocode, remember that <code>\"a\"</code> is a Python extra: the pseudocode here shows only the new line being written.</p>",
             vfiles={"pets.txt": ["cat", "dog"]}),
        task("Medium", "Count the visitors",
             "<p>Ask <code>Name: </code>, add the name to <code>book.txt</code>, then read the whole file and show "
             "<code>Visitors: </code> and how many names it holds. Test it: <code>Lee</code> gives <code>Visitors: 3</code>.</p>",
             [TURN, ""],
             ['name = input("Name: ")', 'f = open("book.txt", "a")', 'f.write(name + "\\n")', "f.close()", "count = 0",
              'f = open("book.txt", "r")', "for line in f:", "    count = count + 1", "f.close()", 'print("Visitors:", count)'],
             explain="<p>Close the file after adding, then open it again with <code>\"r\"</code> to count the lines.</p>",
             vfiles=VISIT),
        task("Challenge", "Only new names",
             "<p>Ask <code>Name: </code>. If the name is already in <code>book.txt</code>, show <code>Already here</code>. "
             "If not, add it and show <code>Added</code>. Test it: <code>Raj</code> is already here. <code>Zoe</code> is added.</p>",
             [TURN, ""],
             ['name = input("Name: ")', "here = False", 'f = open("book.txt", "r")', "for line in f:", "    if line.strip() == name:",
              "        here = True", "f.close()", "if here:", '    print("Already here")', "else:", '    f = open("book.txt", "a")',
              '    f.write(name + "\\n")', "    f.close()", '    print("Added")'],
             explain="<p>First read the file to search it, then open it again with <code>\"a\"</code> only if the name is new.</p>",
             vfiles=VISIT),
    ],
    "remember": [
        "<code>\"a\"</code> adds to the end and keeps the old lines.",
        "<code>\"w\"</code> starts the file again.",
        "Each run of an append program adds more lines.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], ["Lee"], VISIT, "[book.txt]Ana\nRaj\nLee\n", "Welcome, Lee")
runs(C, "add a pet", cp["practice"][0]["solution"], [], cp["practice"][0]["vfiles"], "[pets.txt]cat\ndog\nfish\n")
runs(C, "count visitors", cp["practice"][1]["solution"], ["Lee"], VISIT, "Visitors: 3")
runs(C, "only new Raj", cp["practice"][2]["solution"], ["Raj"], VISIT, "Already here", "[book.txt]Ana\nRaj\n")
runs(C, "only new Zoe", cp["practice"][2]["solution"], ["Zoe"], VISIT, "Added", "[book.txt]Ana\nRaj\nZoe\n")

# 5. Files and arrays ------------------------------------------------------------------------
C = "files-and-arrays"
TEMPS = {"temps.txt": ["18", "21", "19", "24"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Files and arrays",
    "intro": "<p>A file is a good place to keep a list for later. You <strong>load</strong> the file into a list, work on the list "
             "with the standard methods, then <strong>save</strong> it back.</p>",
    "terms": [
        term("Load", "Read a file into a list, so the program can work on it.", eg="temps.append(t)", mark="append"),
        term("Save", "Write a list back to a file, one element on each line.", eg="f.write(n + \"\\n\")", mark="write"),
    ],
    "steps": [
        "<strong>Load:</strong> start with an empty list, <code>temps = []</code>.",
        "Loop through the file. Strip each line, turn it into a number with <code>int()</code> and <code>append</code> it.",
        "Close the file. Now <code>temps</code> is an ordinary list.",
        "Use the standard methods on the list: total, average, highest, lowest and search.",
        "<strong>Save:</strong> open the file with <code>\"w\"</code>, loop through the list and write each element with <code>\"\\n\"</code>.",
        "Numbers need <code>str()</code> when you write them, and <code>int()</code> when you read them.",
        "The plan is always the same: load, change the list, save.",
    ],
    "images": [
        img("file-to-list.svg", "Each line becomes one element of the list.", 440),
        img("list-to-file.svg", "Each element becomes one line of the file.", 430),
    ],
    "example": {
        "title": "the highest temperature",
        "intro": "<p>Click <strong>Try it</strong>. Then change a number in <code>temps.txt</code> in the Files panel and run it again.</p>",
        "code": ["temps = []", 'f = open("temps.txt", "r")', "for line in f:", "    t = int(line.strip())", "    temps.append(t)", "f.close()",
                 "high = temps[0]", "for t in temps:", "    if t > high:", "        high = t", 'print("Highest:", high)'],
        "pseudo": ["Count " + AR + " 0", 'OPENFILE "temps.txt" FOR READ', 'WHILE NOT EOF("temps.txt")', '  READFILE "temps.txt", T',
                   "  Count " + AR + " Count + 1", "  Temps[Count] " + AR + " T", "ENDWHILE", 'CLOSEFILE "temps.txt"',
                   "High " + AR + " Temps[1]", "FOR I " + AR + " 2 TO Count", "  IF Temps[I] > High",
                   "    THEN High " + AR + " Temps[I]", "  ENDIF", "NEXT I", 'OUTPUT "Highest: ", High'],
        "vfiles": TEMPS,
        "explain": [
            "The first loop loads the file. The second loop finds the highest, as in Section 5.",
            "The program shows <code>Highest: 24</code>.",
            "Pseudocode reads straight into a number. Python reads text, so it needs <code>int()</code>.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "t = line",
         "why": "line is text with a hidden \\n. The list would hold text, not numbers, so the highest is wrong.",
         "right": "t = int(line.strip())"},
        {"wrong": "f.write(n)",
         "why": "The list holds numbers, and write() needs a string. It also has no new line.",
         "right": 'f.write(str(n) + "\\n")'},
    ],
    "practice": [
        task("Easy", "Count the marks",
             "<p>Load <code>marks.txt</code> into a list and show <code>Marks: </code> and how many marks there are. It should show <code>Marks: 5</code>.</p>",
             [TURN, ""],
             ["marks = []", 'f = open("marks.txt", "r")', "for line in f:", "    m = int(line.strip())", "    marks.append(m)", "f.close()",
              'print("Marks:", len(marks))'],
             explain="<p>Load into a list first, then <code>len()</code> counts the elements.</p>",
             vfiles={"marks.txt": ["45", "72", "38", "90", "61"]}),
        task("Medium", "The average",
             "<p>Load <code>temps.txt</code> into a list. Add the numbers up and show <code>Average: </code> and the average. It should show <code>Average: 20.5</code>.</p>",
             [TURN, ""],
             ["temps = []", 'f = open("temps.txt", "r")', "for line in f:", "    t = int(line.strip())", "    temps.append(t)", "f.close()", "total = 0",
              "for t in temps:", "    total = total + t", "avg = total / len(temps)", 'print("Average:", avg)'],
             explain="<p>The total is 82 and there are 4 temperatures, so the average is 82 / 4 = 20.5.</p>",
             vfiles=TEMPS),
        task("Challenge", "Save the list backwards",
             "<p>Load <code>nums.txt</code> into a list. Then save the numbers in <code>back.txt</code> in the opposite order, one on each line. "
             "The file should hold <code>9</code>, <code>6</code> and <code>3</code>.</p>",
             [TURN, ""],
             ["nums = []", 'f = open("nums.txt", "r")', "for line in f:", "    n = int(line.strip())", "    nums.append(n)", "f.close()",
              'f = open("back.txt", "w")', "i = len(nums) - 1", "while i >= 0:", "    v = nums[i]", '    f.write(str(v) + "\\n")', "    i = i - 1", "f.close()"],
             explain="<p>The loop starts at the last index, <code>len(nums) - 1</code>, and counts down to 0. The file is opened once, before the loop.</p>",
             vfiles={"nums.txt": ["3", "6", "9"]}),
    ],
    "remember": [
        "Read the lines into a list, work on the list, then write it back.",
        "Strip and convert each line as you read it.",
        "Write each element with <code>\"\\n\"</code>.",
    ],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the value of t and total each time round the loop.",
    ["temps = []", "total = 0", 'f = open("temps.txt", "r")', "for line in f:", "    t = int(line.strip())", "    temps.append(t)",
     "    total = total + t", "f.close()", "print(total / len(temps))"],
    ["t", "total", "OUTPUT"],
    [["", "0", ""], ["18", "18", ""], ["21", "39", ""], ["19", "58", ""], ["24", "82", ""], ["", "", "20.5"]],
    "Each line is loaded into the list and added to total: 18, 39, 58, then 82. The list holds 4 temperatures, so the program shows 82 / 4 = 20.5.",
    vfiles=TEMPS))
runs(C, "example", cp["example"]["code"], [], TEMPS, "Highest: 24")
runs(C, "marks", cp["practice"][0]["solution"], [], cp["practice"][0]["vfiles"], "Marks: 5")
runs(C, "average", cp["practice"][1]["solution"], [], TEMPS, "Average: 20.5")
runs(C, "backwards", cp["practice"][2]["solution"], [], cp["practice"][2]["vfiles"], "[back.txt]9\n6\n3\n")

# 6. Safer file code -------------------------------------------------------------------------
C = "safer-file-code"
SAVE = {"save.txt": ["4"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Safer file code",
    "intro": "<p>Two things go wrong with files: you forget to close one, or the file is not there. "
             "<code>with</code> closes the file for you, and <code>try</code> and <code>except</code> stop a missing file from crashing the program.</p>",
    "terms": [
        old("with"),
        old("FileNotFoundError"),
        term("try / except", "try runs code that might go wrong. If it does, except runs instead of the program crashing.", eg="except FileNotFoundError:", mark="except"),
        term("Exception", "An error that happens while the program runs. Python can catch it with except.", eg="FileNotFoundError", mark="Error"),
    ],
    "steps": [
        "<code>with open(\"zoo.txt\", \"r\") as f:</code> opens the file for the indented lines under it.",
        "When the indented lines end, the file closes by itself. You do not need <code>close()</code>.",
        "Use the file only inside the indented lines.",
        "If a program opens a file to read that is not there, it crashes with a <code>FileNotFoundError</code>.",
        "Put the risky code under <code>try:</code>, and the plan B under <code>except FileNotFoundError:</code>.",
        "Keep the file name in a constant, such as <code>FILE = \"save.txt\"</code>, so the lines stay short.",
        "Pseudocode has no <code>with</code> or <code>try</code>. It just opens, uses and closes.",
    ],
    "images": [
        img("file-with.svg", "The file is open only inside the with block.", 430),
        img("file-not-found.svg", "except runs when the file is missing.", 440),
    ],
    "example": {
        "title": "load the saved level",
        "intro": "<p>Click <strong>Try it</strong>. It shows <code>Level 4</code>. Then change <code>FILE</code> to <code>\"none.txt\"</code> and run it again.</p>",
        "code": ['FILE = "save.txt"', "try:", '    with open(FILE, "r") as f:', "        txt = f.readline()", "        level = int(txt)",
                 "except FileNotFoundError:", "    level = 1", 'print("Level", level)'],
        "pseudo": ['OPENFILE "save.txt" FOR READ', 'READFILE "save.txt", Level', 'CLOSEFILE "save.txt"', 'OUTPUT "Level ", Level'],
        "vfiles": SAVE,
        "explain": [
            "<code>save.txt</code> exists, so the program shows <code>Level 4</code>.",
            "With <code>\"none.txt\"</code> the file is missing, so <code>except</code> runs. The program shows <code>Level 1</code> and does not crash.",
            "The pseudocode shows only the normal path, because it has no try and except.",
        ],
    },
    "mistakes": [
        {"wrong": "print(f.readline())",
         "why": "If this line is not indented under with, the file is already closed, so the program stops with an error.",
         "right": "    print(f.readline())"},
        {"wrong": "except FileNotFound:",
         "why": "The error name must be exact. Python does not know a name that is spelled differently.",
         "right": "except FileNotFoundError:"},
    ],
    "practice": [
        task("Easy", "Show the animals",
             "<p>Keep the file name in <code>FILE</code>. Use <code>with</code> to open <code>zoo.txt</code> and show every line, without blank lines. "
             "It should show <code>lion</code>, <code>tiger</code> and <code>bear</code>.</p>",
             [TURN, ""],
             ['FILE = "zoo.txt"', 'with open(FILE, "r") as f:', "    for line in f:", "        print(line.strip())"],
             solution_pseudo=['OPENFILE "zoo.txt" FOR READ', 'WHILE NOT EOF("zoo.txt")', '  READFILE "zoo.txt", Animal',
                              "  OUTPUT Animal", "ENDWHILE", 'CLOSEFILE "zoo.txt"'],
             explain="<p>There is no <code>close()</code>. The file closes when the indented lines end.</p>",
             vfiles={"zoo.txt": ["lion", "tiger", "bear"]}),
        task("Medium", "No such file",
             "<p>Ask <code>File: </code> and show the first line of that file. If the file is missing, show <code>No such file</code>. "
             "Test it: <code>note.txt</code> shows <code>Meet at 3</code>. <code>none.txt</code> shows <code>No such file</code>.</p>",
             [TURN, ""],
             ['name = input("File: ")', "try:", '    with open(name, "r") as f:', "        first = f.readline()", "        print(first.strip())",
              "except FileNotFoundError:", '    print("No such file")'],
             explain="<p>If the file is missing, Python jumps straight from <code>open</code> to <code>except</code>.</p>",
             vfiles={"note.txt": ["Meet at 3"]}),
        task("Challenge", "Keep the best score",
             "<p><code>best.txt</code> holds the best score so far. Load it (use 0 if the file is missing). Ask <code>Score: </code>. "
             "If the score is higher, save it in <code>best.txt</code> and show <code>New best!</code>. If not, show <code>Best: </code> and the best score. "
             "Test it: with a best of 50, <code>70</code> is a new best. <code>30</code> shows <code>Best: 50</code>.</p>",
             [TURN, ""],
             ['FILE = "best.txt"', "try:", '    with open(FILE, "r") as f:', "        txt = f.readline()", "        best = int(txt)",
              "except FileNotFoundError:", "    best = 0", 'score = int(input("Score: "))', "if score > best:",
              '    with open(FILE, "w") as f:', '        s = str(score) + "\\n"', "        f.write(s)", '    print("New best!")', "else:",
              '    print("Best:", best)'],
             explain="<p>Load first, compare, and save only when the new score is higher. A <code>\"w\"</code> block replaces the old best.</p>",
             vfiles={"best.txt": ["50"]}),
    ],
    "remember": [
        "<code>with open(...) as f:</code> closes the file for you.",
        "Use the file only in the indented lines.",
        "Catch FileNotFoundError when a file might be missing.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], SAVE, "Level 4")
runs(C, "example missing", [l.replace("save.txt", "none.txt") for l in cp["example"]["code"]], [], SAVE, "Level 1")
runs(C, "animals", cp["practice"][0]["solution"], [], cp["practice"][0]["vfiles"], "lion\ntiger\nbear\n")
runs(C, "no such file note", cp["practice"][1]["solution"], ["note.txt"], cp["practice"][1]["vfiles"], "Meet at 3")
runs(C, "no such file none", cp["practice"][1]["solution"], ["none.txt"], cp["practice"][1]["vfiles"], "No such file")
runs(C, "best 70", cp["practice"][2]["solution"], ["70"], cp["practice"][2]["vfiles"], "New best!", "[best.txt]70\n")
runs(C, "best 30", cp["practice"][2]["solution"], ["30"], cp["practice"][2]["vfiles"], "Best: 50", "[best.txt]50\n")
runs(C, "best missing", cp["practice"][2]["solution"], ["30"], {}, "New best!", "[best.txt]30\n")

# 7. Records and the high score file ---------------------------------------------------------
C = "files-quiz-and-project"
SCORES = {"scores.txt": ["Ana,30", "Raj,25"]}
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Records and the high score file",
    "intro": "<p>Real files hold <strong>records</strong>: all the data about one thing on one line, such as a name and a score. "
             "You split each line into fields, load them into lists, change the lists and save them again.</p>",
    "terms": [
        old("Record"),
        term("Field", "One piece of a record, such as the name or the score.", eg="Ana,30", mark="30"),
        term("Parallel lists", "Two lists where the same index in each list belongs to the same record.", eg="names[0], pts[0]", mark="[0]"),
    ],
    "steps": [
        "Each line of the file is one record, such as <code>Ana,30</code>. The comma separates the fields.",
        "<code>p = rec.split(\",\")</code> cuts the line (<code>rec</code> is the stripped line) into a list of fields: <code>p[0]</code> is the name and <code>p[1]</code> is the score.",
        "<code>p[1]</code> is text. Use <code>int(p[1])</code> before you add or compare it.",
        "Load the fields into two parallel lists, <code>names</code> and <code>pts</code>, so index 0 of each belongs to the same record.",
        "Change the lists: add a new score, sort them with the bubble sort, keep the top 5.",
        "Save: for each index, write <code>names[i]</code>, a comma and <code>str(pts[i])</code>, then <code>\"\\n\"</code>. Open with <code>\"w\"</code>.",
        "Plan the four parts first: load, add, sort, save. Build and test them one at a time.",
    ],
    "images": [
        img("file-record-split.svg", "split(\",\") cuts a record into its fields.", 430),
        img("highscore-plan.svg", "The four parts of the high score program.", 450),
    ],
    "example": {
        "title": "load the records",
        "intro": "<p>Click <strong>Try it</strong>. Then add a line, such as <code>Lee,40</code>, to <code>scores.txt</code> in the Files panel and run it again.</p>",
        "code": ["names = []", "pts = []", 'f = open("scores.txt", "r")', "for line in f:", '    rec = line.strip()', '    p = rec.split(",")',
                 "    names.append(p[0])", "    pts.append(int(p[1]))", "f.close()", "print(names)", "print(pts)"],
        "pseudo": ["Count " + AR + " 0", 'OPENFILE "scores.txt" FOR READ', 'WHILE NOT EOF("scores.txt")', '  READFILE "scores.txt", Line',
                   "  Count " + AR + " Count + 1", "  // Split Line at the comma", "  Names[Count] " + AR + " Field1", "  Pts[Count] " + AR + " Field2",
                   "ENDWHILE", 'CLOSEFILE "scores.txt"'],
        "vfiles": SCORES,
        "explain": [
            "The program shows <code>['Ana', 'Raj']</code> and <code>[30, 25]</code>.",
            "<code>names[0]</code> and <code>pts[0]</code> are the first record. <code>names[1]</code> and <code>pts[1]</code> are the second.",
            "Pseudocode has no <code>split</code>, so this uses <code>Field1</code> and <code>Field2</code> for the parts of the line.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "score = p[1]",
         "why": "p[1] is text. Adding text joins it, so 30 and 25 would make 3025, not 55.",
         "right": "score = int(p[1])"},
        {"wrong": 'rec = n + "," + s',
         "why": "s is a number, and + cannot join text to a number. It gives a TypeError.",
         "right": 'rec = n + "," + str(s)'},
    ],
    "practice": [
        task("Easy", "Split a record",
             "<p>The record <code>Kai,80</code> is in a variable. Split it and show <code>Kai scored 80</code>.</p>",
             ['rec = "Kai,80"', TURN, ""],
             ['rec = "Kai,80"', 'p = rec.split(",")', 'print(p[0], "scored", p[1])'],
             explain="<p><code>p[0]</code> is the name and <code>p[1]</code> is the score. You only show the score, so it can stay as text.</p>"),
        task("Medium", "Who is top?",
             "<p>Load <code>scores.txt</code>. Find the highest score and show <code>Top: </code>, the name and the score. It should show <code>Top: Lee 40</code>.</p>",
             [TURN, ""],
             ["top = 0", 'who = ""', 'f = open("scores.txt", "r")', "for line in f:", '    rec = line.strip()', '    p = rec.split(",")', "    pts = int(p[1])",
              "    if pts > top:", "        top = pts", "        who = p[0]", "f.close()", 'print("Top:", who, top)'],
             explain="<p>Each time a score beats the top, save the score and the name from the same record.</p>",
             vfiles={"scores.txt": ["Ana,30", "Raj,25", "Lee,40"]}),
        task("Challenge", "Save the records",
             "<p>Two parallel lists hold names and scores. Save them in <code>table.txt</code> as records, one on each line, "
             "such as <code>Ana,30</code>. The file should hold <code>Ana,30</code>, <code>Raj,25</code> and <code>Lee,40</code>.</p>",
             ['names = ["Ana", "Raj", "Lee"]', "pts = [30, 25, 40]", TURN, ""],
             ['names = ["Ana", "Raj", "Lee"]', "pts = [30, 25, 40]", 'f = open("table.txt", "w")', "for i in range(len(names)):",
              "    s = str(pts[i])", '    rec = names[i] + "," + s', '    f.write(rec + "\\n")', "f.close()"],
             explain="<p>The same index <code>i</code> picks the name and the score of one record. <code>str()</code> turns the score into text.</p>",
             vfiles={}),
    ],
    "remember": [
        "One line is one record. Use <code>split(\",\")</code> to get its fields.",
        "Load the file into lists, change the lists, then save.",
        "Plan the parts, then build and test one at a time.",
    ],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the value of p[1] and total each time round the loop.",
    ["total = 0", 'f = open("scores.txt", "r")', "for line in f:", '    rec = line.strip()', '    p = rec.split(",")', "    pts = int(p[1])", "    total = total + pts",
     "f.close()", "print(total)"],
    ["p[1]", "total", "OUTPUT"],
    [["", "0", ""], ["30", "30", ""], ["25", "55", ""], ["40", "95", ""], ["", "", "95"]],
    "Each line is split at the comma. p[1] is the score, which is turned into a number and added: 0 + 30 = 30, 30 + 25 = 55, 55 + 40 = 95.",
    vfiles={"scores.txt": ["Ana,30", "Raj,25", "Lee,40"]}))
runs(C, "example", cp["example"]["code"], [], SCORES, "['Ana', 'Raj']", "[30, 25]")
runs(C, "split a record", cp["practice"][0]["solution"], [], {}, "Kai scored 80")
runs(C, "who is top", cp["practice"][1]["solution"], [], cp["practice"][1]["vfiles"], "Top: Lee 40")
runs(C, "save the records", cp["practice"][2]["solution"], [], {}, "[table.txt]Ana,30\nRaj,25\nLee,40\n")

notes = {
    "title": "Section 8 Notes: File Handling",
    "summary": "Detailed notes for Section 8 of Python for Real Projects: why programs use files, opening and closing, reading line by line, writing and "
               "adding to a file, files and arrays, with and try / except, records and the high score file, with Python beside Cambridge pseudocode, "
               "trace tables to fill in and practice tasks.",
    "concepts": concepts,
}


# ---- checks ----------------------------------------------------------------------------------
def lines_of(c):
    ex = c.get("example", {})
    yield from ex.get("code", []) + ex.get("pseudo", [])
    for t in c.get("practice", []):
        yield from t["starter"] + t["solution"] + t.get("pseudo", []) + t.get("solution_pseudo", [])
    for m in c.get("mistakes", []):
        yield from [m["wrong"], m["right"]]
    for tr in c.get("trace", []):
        yield from tr["code"] + tr.get("pseudo", [])


problems = [f"Too long ({len(l)}) in {c['id']}: {l}" for c in concepts for l in lines_of(c) if len(l) > MAX]
for c in concepts:
    for t in c["terms"]:
        if t.get("mark") and t["mark"] not in (t.get("eg") or ""):
            problems.append(f"Key word card {t['term']} in {c['id']}: mark {t['mark']!r} is not in its example")
    for t in c["practice"]:
        if t["starter"][-1] != "":
            problems.append(f"Starter of {t['title']} in {c['id']} should end with an empty line")


class Sandbox:
    """A temporary folder with real files; programs run inside it with typed inputs."""

    def __init__(self, files):
        self.files = files

    def __enter__(self):
        self.old_cwd = os.getcwd()
        self.dir = tempfile.TemporaryDirectory()
        os.chdir(self.dir.name)
        for name, lines in self.files.items():
            Path(name).write_text("".join(l + "\n" for l in lines), encoding="utf-8")
        return self

    def dump(self):
        return "".join(f"[{p.name}]{p.read_text(encoding='utf-8')}" for p in sorted(Path(".").iterdir()) if p.is_file())

    def __exit__(self, *exc):
        os.chdir(self.old_cwd)
        self.dir.cleanup()


def run(code, inputs, files):
    """Run code with typed inputs and real files; return what it prints plus the files after the run as [name]text."""
    feed = iter(inputs)
    buf = io.StringIO()
    old_input = builtins.input
    builtins.input = lambda prompt="": next(feed)
    try:
        with Sandbox(files) as sb, contextlib.redirect_stdout(buf):
            exec(compile("\n".join(code), "<run>", "exec"), {})
            after = sb.dump()
    finally:
        builtins.input = old_input
    return buf.getvalue() + "\n" + after


def check_trace(cid, tr):
    """Run the trace's code under sys.settrace with its real files and compare every column with the table."""
    cols = tr["columns"]
    hist = {c: [] for c in cols if c != "OUTPUT"}

    def val(names, c):
        m = re.fullmatch(r"(\w+)((?:\[\d+\])+)", c)
        if m:
            if m.group(1) not in names:
                return None
            v = names[m.group(1)]
            for k in re.findall(r"\d+", m.group(2)):
                v = v[int(k)]
            return v
        return names.get(c)

    def note(names):
        for c in hist:
            v = val(names, c)
            if v is not None and (not hist[c] or hist[c][-1] != v):
                hist[c].append(v)

    def tracer(frame, event, arg):
        if frame.f_code.co_filename == "<trace>":
            note(frame.f_locals)
        return tracer

    buf, g = io.StringIO(), {}
    with Sandbox(tr.get("vfiles", {})):
        sys.settrace(tracer)
        with contextlib.redirect_stdout(buf):
            exec(compile("\n".join(tr["code"]), "<trace>", "exec"), g)
        sys.settrace(None)
    note(g)
    want = {c: [str(v) for v in h] for c, h in hist.items()}
    want["OUTPUT"] = [l.strip() for l in buf.getvalue().splitlines()]
    bad = []
    for k, c in enumerate(cols):
        got = [r[k] for r in tr["rows"] if r[k]]
        if got != want[c]:
            bad.append(f"Trace mismatch in {cid}, column {c}: table {got}, Python {want[c]}")
    return bad


def check_file_trace(cid, tr):
    """Run the code with a real file, take a snapshot of the file after open and after every write, and compare with the table."""
    snaps = []
    real_open = builtins.open

    class Spy:
        def __init__(self, f, name):
            self.f, self.name = f, name

        def snap(self):
            self.f.flush()
            with real_open(self.name, encoding="utf-8") as r:
                snaps.append(", ".join(l.strip() for l in r.read().splitlines()) or "empty")

        def write(self, s):
            self.f.write(s)
            self.snap()

        def close(self):
            self.f.close()

        def __getattr__(self, k):
            return getattr(self.f, k)

    def spy_open(name, mode="r", *a, **k):
        f = real_open(name, mode, *a, **k)
        if "w" not in mode and "a" not in mode:
            return f
        s = Spy(f, name)
        if "w" in mode:
            s.snap()
        return s

    with Sandbox(tr.get("vfiles", {})):
        builtins.open = spy_open
        try:
            exec(compile("\n".join(tr["code"]), "<ft>", "exec"), {})
        finally:
            builtins.open = real_open
    got = [r[1] for r in tr["rows"]]
    return [] if got == snaps else [f"File trace mismatch in {cid}: table {got}, Python {snaps}"]


for cid, tr in TRACES:
    problems += check_trace(cid, tr)
for cid, tr in FILETRACES:
    problems += check_file_trace(cid, tr)
for cid, label, code, inputs, files, want in RUNS:
    try:
        got = run(code, inputs, files)
    except Exception as e:   # noqa: BLE001 - report any crash as a problem
        problems.append(f"Run crashed in {cid}, {label}: {e!r}")
        continue
    problems += [f"Run in {cid}, {label}: output lacks {w!r}; got {got!r}" for w in want if w not in got]

if problems:
    print("\n".join(problems))
    sys.exit("notes-8.json not written")
OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts, {len(TRACES) + len(FILETRACES)} traces, {len(RUNS)} runs, "
      f"{sum(len(c.get('terms', [])) for c in concepts)} key word cards)")
