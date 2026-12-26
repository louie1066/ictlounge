"""Writes content/python-course-2/notes-11.json: the Section 11 notes page of Python Course 2 (Final Project: the House Cup).
Edit this script and run it again (python3 scripts/make_python2_notes11.py); do not hand-edit the JSON.
The parts of the program (LOAD, FIND, SAVE ...) come from scripts/make_python2_section11.py, so the notes and the lessons show the same code.
Key word cards are those of the lessons, or cards that earlier sections already have.
The script writes the JSON only when every line fits (30 characters), every trace matches a real Python run, and every example and
practice solution runs with real files and shows (or saves) what its task text promises (RUNS)."""
import builtins
import contextlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import make_python2_section11 as P   # the parts of the program

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "content" / "python-course-2" / "notes-11.json"
SECTION = json.loads((ROOT / "content" / "python-course-2" / "section-11.json").read_text(encoding="utf-8"))
AR = "\u2190"   # pseudocode arrow
MAX = 30        # longest code or pseudocode line
TURN = "# Write the Python here"

# Diagram alt texts come from the Section 11 lessons, so the notes and the lessons never disagree
ALT = {}
HEIGHT = {}
LESSON_TERMS = {}
for les in SECTION["lessons"]:
    for st in les["steps"]:
        im = st.get("image")
        if im:
            ALT[im["src"].split("/")[-1]] = im["alt"]
            HEIGHT[im["src"].split("/")[-1]] = im.get("height", 450)
        for t in st.get("terms", []):
            LESSON_TERMS[t["word"]] = t


def img(src, caption):
    return {"src": f"python-course-2/{src}", "alt": ALT[src], "width": 640, "height": HEIGHT[src], "caption": caption}


def term(word, say, eg=None, mark=None):
    out = {"term": word, "say": say}
    if eg:
        out["eg"] = eg
    if mark:
        out["mark"] = mark
    return out


def old(word):
    """A key word card of a Section 11 lesson, reused on this page."""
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


TRACES = []   # (concept id, trace, typed inputs) checked against a real run

def trace(cid, ask, code, columns, rows, explain, given=1, pseudo=None, vfiles=None, inputs=None, note=None):
    out = {"ask": ask, "code": code}
    if pseudo:
        out["pseudo"] = pseudo
    if vfiles:
        out["vfiles"] = vfiles
    out.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    if note:
        out["note"] = note
    if not note:   # a test plan table is checked by check_testplan, not by following variables
        TRACES.append((cid, out, inputs or []))
    return out


RUNS = []   # (concept id, label, code lines, inputs, starting files, texts the output and files must hold)


def runs(cid, label, code, inputs, files, *want):
    RUNS.append((cid, label, code, inputs, files or {}, want))




# Key word cards that earlier notes pages already have are reused with the same wording
EARLIER = {}
for nf in ("section-1.json", "section-3.json", "section-4.json", "section-5.json", "section-6.json", "section-8.json", "section-10.json", "notes-8.json"):
    def _walk(o, nf=nf):
        if isinstance(o, dict):
            w = o.get("term") or o.get("word")
            if w and "say" in o:
                EARLIER.setdefault((nf, w), o)
            for v in o.values():
                _walk(v)
        elif isinstance(o, list):
            for v in o:
                _walk(v)
    _walk(json.loads((ROOT / "content" / "python-course-2" / nf).read_text(encoding="utf-8")))


def earlier(nf, word):
    t = EARLIER[(nf, word)]
    return term(word, t["say"], t.get("eg"), t.get("mark"))


concepts = []

REM = {}
for les in SECTION["lessons"]:
    for st in les["steps"]:
        if st.get("remember"):
            REM[les["id"]] = st["remember"]

D2 = {"results.txt": ["Ana,Red,8", "Ben,Blue,6", "Cy,Green,9"]}
LISTS = ["names = [\"Ana\", \"Ben\", \"Cy\"]", "teams = [\"Red\", \"Blue\", \"Red\"]", "pts = [8, 6, 9]"]
HOUSES = P.TOP[1:3]


def add(cid, title, intro, terms, steps, images, example, traces, mistakes, practice):
    concepts.append({"id": cid, "lesson": cid, "title": title, "intro": intro, "terms": terms, "steps": steps, "images": images, "example": example,
                     "trace": traces, "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": practice, "remember": REM[cid]})


# 1. Plan -------------------------------------------------------------------------------------
C = "plan-the-house-cup"
MENU_EX = ["def add():", "    print(\"Add: to do\")", "", "choice = \"\"", "while choice != \"3\":", "    print(\"1 Add  3 Quit\")", "    choice = input(\"Choice: \")", "    if choice == \"1\":", "        add()",
           "    elif choice != \"3\":", "        print(\"Invalid\")", "print(\"Goodbye\")"]
S1 = ["def save():", "    print(\"Save: to do\")", "", "save()"]
S2 = ["choice = \"\"", "while choice != \"2\":", "    print(\"1 Hi  2 Quit\")", "    choice = input(\"Choice: \")", "    if choice == \"1\":", "        print(\"Hi\")", "print(\"Bye\")"]
S3 = ["def cats():", "    print(\"Cats: to do\")", "", "def dogs():", "    print(\"Dogs: to do\")", "", "choice = \"\"", "while choice != \"3\":", "    print(\"1 Cats  2 Dogs\")", "    print(\"3 Quit\")", "    choice = input(\"Choice: \")",
      "    if choice == \"1\":", "        cats()", "    elif choice == \"2\":", "        dogs()", "    elif choice != \"3\":", "        print(\"Invalid\")", "print(\"Bye\")"]
add(C, "Plan the House Cup",
    "<p>A big program starts with a plan. Write down what it must do, split it into jobs, and build a menu that runs before the jobs are ready.</p>",
    [old("Success criteria"), old("Stub"), old("Main program"), earlier("section-1.json", "Decomposition"), earlier("section-1.json", "Structure diagram"), earlier("section-4.json", "Menu")],
    ["Read the scenario and write your <strong>success criteria</strong>. Each one must be something you can test, such as \"shows the winning house\".",
     "Split the program into small jobs. Each job becomes one procedure: <code>load()</code>, <code>add()</code>, <code>find()</code>, <code>totals()</code>, <code>show()</code> and <code>save()</code>.",
     "Choose how to store the data. The House Cup uses three parallel lists: <code>names</code>, <code>teams</code> and <code>pts</code>.",
     "Write each procedure as a <strong>stub</strong> first. It only shows a message, such as <code>Add: to do</code>.",
     "Write the <strong>main program</strong>: a loop that shows the menu, asks for a choice and calls one procedure.",
     "Test the menu now. Then replace one stub at a time with real code. The program works the whole time."],
    [img("cup-criteria.svg", "From the scenario to the success criteria."), img("cup-structure.svg", "The jobs of the House Cup and its data."), img("cup-stubs.svg", "Every procedure starts as a stub."), img("cup-main-flow.svg", "The main program is a menu loop.")],
    {"title": "a menu with one stub", "intro": "<p>Click <strong>Try it</strong>. Type <code>1</code>, then <code>7</code>, then <code>3</code>.</p>", "code": MENU_EX,
     "pseudo": ["REPEAT", "  OUTPUT \"1 Add  3 Quit\"", "  INPUT Choice", "  IF Choice = \"1\"", "    THEN", "      CALL Add()", "  ENDIF", "UNTIL Choice = \"3\"", "OUTPUT \"Goodbye\""],
     "explain": ["<code>1</code> calls the stub, so it shows <code>Add: to do</code>.", "<code>7</code> is not in the menu, so it shows <code>Invalid</code> and the menu comes back.", "<code>3</code> ends the loop and shows <code>Goodbye</code>."]},
    [trace(C, "Trace the menu loop. The user types 1, then 2. The first row is done for you.", ["choice = \"0\"", S2[1], "    choice = input()"] + S2[4:], ["choice", "OUTPUT"], [["0", ""], ["1", ""], ["", "Hi"], ["2", ""], ["", "Bye"]],
           "The loop runs twice. When choice is 2, the condition is False at the next check, so the loop ends.", inputs=["1", "2"])],
    [("if choice == 1:", "input() always gives text. The text \"1\" is not equal to the number 1.", "if choice == \"1\":"),
     ("while choice == \"6\":", "This repeats only while the choice is 6. The menu must repeat until it is 6.", "while choice != \"6\":")],
    [task("Easy", "Write a stub", "<p>Write a stub called <code>save()</code> that shows <code>Save: to do</code>. Then call it.</p>", [TURN, ""], S1, explain="<p>The stub is a real procedure, so the call works. You can write the real code later.</p>"),
     task("Medium", "A small menu loop", "<p>Show <code>1 Hi  2 Quit</code> and ask <code>Choice: </code> until the user types <code>2</code>. When the user types <code>1</code>, show <code>Hi</code>. At the end show <code>Bye</code>.</p>", [TURN, ""], S2,
          explain="<p><code>choice</code> starts as an empty string, so the loop runs the first time.</p>"),
     task("Challenge", "A menu with two stubs", "<p>Plan a pet program. Write the stubs <code>cats()</code> and <code>dogs()</code>, which show <code>Cats: to do</code> and <code>Dogs: to do</code>. The menu is 1 Cats, 2 Dogs and 3 Quit. "
          "Any other choice shows <code>Invalid</code>. At the end show <code>Bye</code>.</p>", [TURN, ""], S3, explain="<p>Each new job needs one stub, one line in the menu and one <code>elif</code>.</p>")])
runs(C, "example", MENU_EX, ["1", "7", "3"], {}, "Add: to do", "Invalid", "Goodbye")
runs(C, "easy", S1, [], {}, "Save: to do")
runs(C, "medium", S2, ["1", "2"], {}, "Hi\n1 Hi  2 Quit\nBye")
runs(C, "challenge", S3, ["1", "2", "9", "3"], {}, "Cats: to do", "Dogs: to do", "Invalid", "Bye")

# 2. Load and show ----------------------------------------------------------------------------
C = "load-and-show-the-results"
LOADS = P.program(P.TOP, P.LOAD, P.NO_RESULTS, ["load()", "show()"])
S1 = ["rec = \"Zoe,Red,5\"", "p = rec.split(\",\")", "print(\"Name:\", p[0])", "print(\"Points:\", int(p[2]))"]
S2 = ["n = 0", "f = open(\"results.txt\", \"r\")", "for line in f:", "    n = n + 1", "f.close()", "print(\"Students:\", n)"]
S3 = ["f = open(\"results.txt\", \"r\")", "for line in f:", "    rec = line.strip()", "    p = rec.split(\",\")", "    if int(p[2]) > 7:", "        print(p[0], p[1])", "f.close()"]
add(C, "Load and show the results",
    "<p>The results stay in a text file when the program is closed. At the start, the program reads the file into three parallel lists and works with the lists.</p>",
    [old("Data file"), earlier("section-8.json", "Record"), earlier("notes-8.json", "Field"), earlier("section-5.json", "Parallel arrays"), earlier("section-8.json", "strip()")],
    ["Each line of <code>results.txt</code> is one record with three fields: name, house and points.",
     "<code>strip()</code> removes the newline at the end of the line. <code>split(\",\")</code> cuts the line at its commas.",
     "<code>p[0]</code> goes to <code>names</code>, <code>p[1]</code> to <code>teams</code> and <code>p[2]</code> to <code>pts</code>.",
     "Everything in a text file is text. Use <code>int(p[2])</code>, so that you can add and compare the points.",
     "Load the file once. After that, all the jobs use the lists.",
     "To show the results, use one loop and the same index in all three lists. Show a message when there are no results."],
    [img("cup-file-lists.svg", "One line of the file goes into three lists.")],
    {"title": "load and show", "intro": "<p>Click <strong>Try it</strong>, then <strong>Run</strong>. The Files panel shows the file.</p>", "code": LOADS, "vfiles": P.FILES,
     "explain": ["It shows five lines. The first is <code>Ana Red 8</code>.", "<code>FILE</code> is a constant. To use another file, you change one line.", "If the file is empty, the program shows <code>No results</code>."]},
    [trace(C, "Trace the program. It counts the points of two records. The first row is done for you.", ["total = 0", "for r in [\"Cy,9\", \"Dee,4\"]:", "    p = r.split(\",\")", "    total = total + int(p[1])", "print(total)"],
           ["r", "total", "OUTPUT"], [["", "0", ""], ["Cy,9", "9", ""], ["Dee,4", "13", ""], ["", "", "13"]], "p[1] is the text after the comma. int() makes it a number, so it can be added.")],
    [("pts.append(p[2])", "p[2] is text. Later, total + p[2] stops the program with a TypeError.", "pts.append(int(p[2]))"),
     ("teams.append(p[2])", "Counting starts at 0, so the second field is p[1].", "teams.append(p[1])")],
    [task("Easy", "Split one record", "<p>Split the record and show <code>Name: Zoe</code> and <code>Points: 5</code>.</p>", ["rec = \"Zoe,Red,5\"", TURN, ""], S1, explain="<p>The name is field 0 and the points are field 2.</p>"),
     task("Medium", "Count the students", "<p>Read <code>results.txt</code> and show how many students are in it, such as <code>Students: 3</code>.</p>", [TURN, ""], S2, explain="<p>There is one line for each student, so you count the lines.</p>", vfiles=D2),
     task("Challenge", "Only the high scores", "<p>Read <code>results.txt</code>. Show the name and the house of every student with <strong>more than 7</strong> points, such as <code>Ana Red</code>.</p>", [TURN, ""], S3,
          explain="<p>The points must be a number before you compare them with 7.</p>", vfiles=D2)])
runs(C, "example", LOADS, [], P.FILES, "Ana Red 8\nBen Blue 6")
runs(C, "example empty", LOADS, [], {"results.txt": []}, "No results")
runs(C, "easy", S1, [], {}, "Name: Zoe\nPoints: 5")
runs(C, "medium", S2, [], D2, "Students: 3")
runs(C, "challenge", S3, [], D2, "Ana Red\nCy Green")

# 3. Add safely -------------------------------------------------------------------------------
C = "add-a-result-safely"
EX = P.program(HOUSES, P.GET_HOUSE, P.GET_POINTS, ["h = get_house()", "p = get_points()", "print(h, p)"])
S1 = ["n = input(\"Name: \")", "while n == \"\":", "    print(\"Invalid\")", "    n = input(\"Name: \")", "print(\"Hello\", n)"]
S2 = ["sizes = [\"S\", \"M\", \"L\"]", "s = input(\"Size: \")", "while s not in sizes:", "    print(\"Invalid\")", "    s = input(\"Size: \")", "print(\"Size\", s)"]
S3 = ["def get_age():", "    while True:", "        a = input(\"Age: \")", "        if a.isdigit():", "            a = int(a)", "            if 11 <= a <= 18:", "                return a", "        print(\"Invalid\")", "", "print(\"Age\", get_age())"]
add(C, "Add a result safely",
    "<p>One wrong value can break the program later. Check each input before you store it, and ask again until it is right.</p>",
    [earlier("section-3.json", "Validation"), earlier("section-3.json", "Presence check"), earlier("section-3.json", "Type check"), earlier("section-3.json", "Range check"), earlier("section-3.json", "Boundary data")],
    ["Write one function for each input. It asks, checks, and only returns a value that is safe.",
     "<strong>Name:</strong> not empty, and no comma. A comma in the name moves the other fields when the file is loaded.",
     "<strong>House:</strong> it must be in the list <code>houses</code>. The test is <code>while h not in houses:</code>.",
     "<strong>Points:</strong> <code>isdigit()</code> checks for a whole number. It is <code>False</code> for <code>ten</code> and for <code>-1</code>. Then check that the number is not more than 10.",
     "<code>add()</code> calls the three functions and appends to all three lists, so the lists always have the same length.",
     "Test with normal data (5), extreme data (0 and 10), boundary data (-1 and 11) and abnormal data (ten)."],
    [img("cup-checks.svg", "Three checks before the data is stored."), img("cup-points-line.svg", "Which points are accepted, and which are refused.")],
    {"title": "check the house and the points", "intro": "<p>Click <strong>Try it</strong>. First type wrong answers, such as <code>Pink</code> and <code>11</code>.</p>", "code": EX,
     "explain": ["Each wrong answer shows <code>Invalid</code> and the program asks again.", "With <code>Red</code> and <code>10</code> it shows <code>Red 10</code>.", "<code>return</code> ends the function, so it also ends the <code>while True</code> loop."]},
    [trace(C, "The user types Pink, then Red. Trace the check. The first row is done for you.", ["two = [\"Red\", \"Blue\"]", "h = input()", "while h not in two:", "    print(\"Invalid\")", "    h = input()", "print(h)"], ["h", "OUTPUT"],
           [["Pink", ""], ["", "Invalid"], ["Red", ""], ["", "Red"]], "Pink is not in the list, so the loop runs once. Red is in the list, so the loop ends.", inputs=["Pink", "Red"])],
    [("p = int(input(\"Points: \"))", "If the user types ten, int() stops the program with a ValueError. Check the text first.", "if p.isdigit():"),
     ("if p < 10:", "This refuses 10, but 10 points are allowed.", "if p <= 10:")],
    [task("Easy", "A name that is not empty", "<p>Ask <code>Name: </code> until the answer is not empty. Show <code>Invalid</code> each time it is empty. Then show <code>Hello</code> and the name.</p>", [TURN, ""], S1, explain="<p>This is a presence check in a loop.</p>"),
     task("Medium", "Choose from a list", "<p>Ask <code>Size: </code> until the answer is S, M or L. Show <code>Invalid</code> for other answers. Then show <code>Size</code> and the answer.</p>", ["sizes = [\"S\", \"M\", \"L\"]", TURN, ""], S2,
          explain="<p><code>not in</code> tests all the sizes with one short condition.</p>"),
     task("Challenge", "An age from 11 to 18", "<p>Write a function <code>get_age()</code> that asks <code>Age: </code> until it gets a whole number from 11 to 18, and returns it as a number. Then show <code>Age</code> and the number.</p>", [TURN, ""], S3,
          explain="<p>First the type check, then the range check. The other way round, a word such as <code>ten</code> would stop the program.</p>")])
runs(C, "example", EX, ["Pink", "Red", "11", "10"], {}, "Invalid", "Red 10")
runs(C, "easy", S1, ["", "Mo"], {}, "Invalid\nHello Mo")
runs(C, "medium", S2, ["XL", "M"], {}, "Invalid\nSize M")
runs(C, "challenge", S3, ["ten", "10", "19", "18"], {}, "Invalid\nInvalid\nInvalid\nAge 18")
runs(C, "challenge low", S3, ["11"], {}, "Age 11")

# 4. Find and winner --------------------------------------------------------------------------
C = "find-a-student-find-the-winner"
EX = P.program(HOUSES + ["teams = [\"Red\", \"Blue\", \"Red\"]", "pts = [8, 12, 4]"], P.HOUSE_TOTAL, P.TOTALS, ["totals()"])
S1 = ["names = [\"Ana\", \"Ben\", \"Cy\"]", "who = input(\"Find: \")", "found = False", "for n in names:", "    if n == who:", "        found = True", "if found:", "    print(\"Found\")", "else:", "    print(\"Not found\")"]
S2 = LISTS[1:] + ["t = 0", "for i in range(len(pts)):", "    if teams[i] == \"Red\":", "        t = t + pts[i]", "print(\"Red\", t)"]
S3 = ["players = [\"Al\", \"Bo\", \"Cat\"]", "goals = [3, 5, 5]", "best = 0", "for g in goals:", "    if g > best:", "        best = g", "for i in range(len(goals)):", "    if goals[i] == best:", "        p = players[i]", "        print(\"Top\", p)"]
add(C, "Find a student, find the winner",
    "<p>These jobs use standard methods that you know: linear search, totalling and finding the highest value. The new part is a total for each group, and a fair answer when there is a tie.</p>",
    [old("Group total"), old("Tie"), earlier("section-6.json", "Linear search"), earlier("section-6.json", "Flag"), earlier("section-5.json", "Totalling")],
    ["To <strong>find</strong> a student, look at each name. When it matches, set the flag and show the house and the points at the same index.",
     "After the loop, if the flag is still <code>False</code>, show <code>Not found</code>. Do not put this message inside the loop.",
     "For a <strong>group total</strong>, start at 0, go through all the students, and add the points only when the house matches.",
     "Make the group total a function with the house as a parameter. Then one function works for every house.",
     "To find the <strong>winner</strong>, the first loop finds the best total.",
     "The second loop shows every house that has the best total. In a <strong>tie</strong> it shows more than one."],
    [img("cup-search.svg", "The search looks at each name in turn."), img("cup-group-total.svg", "Only the Red rows are added."), img("cup-tie.svg", "Two loops: find the best total, then show every winner.")],
    {"title": "totals and a tie", "intro": "<p>Click <strong>Try it</strong>, then <strong>Run</strong>. Then change the 12 to a 9 and run it again.</p>", "code": EX,
     "explain": ["Red has 8 + 4 = 12 and Blue has 12, so both show as <code>Winner</code>.", "With 9 instead of 12, only Red wins.", "Green has no students here, so its total is 0."]},
    [trace(C, "Trace the total for Blue. The first row is done for you.", ["teams = [\"Blue\", \"Red\"]", "pts = [6, 8]", "t = 0", "for i in range(2):", "    if teams[i] == \"Blue\":", "        t = t + pts[i]", "print(t)"],
           ["i", "t", "OUTPUT"], [["", "0", ""], ["0", "6", ""], ["1", "", ""], ["", "", "6"]], "At i = 1 the house is Red, so t does not change.")],
    [("else: print(\"Not found\")", "Inside the loop, this shows for every name that does not match. Test the flag after the loop.", "if not found:"),
     ("t = 0  # before all houses", "The total keeps growing. Start again at 0 for each house.", "t = 0  # inside house_total()")],
    [task("Easy", "Is the name there?", "<p>Ask <code>Find: </code> and search the list. Show <code>Found</code> or <code>Not found</code>, one time.</p>", ["names = [\"Ana\", \"Ben\", \"Cy\"]", TURN, ""], S1, explain="<p>The loop sets the flag. The message comes after the loop.</p>"),
     task("Medium", "The total for Red", "<p>Add up the points of the Red students only. Show <code>Red 17</code>.</p>", LISTS[1:] + [TURN, ""], S2, explain="<p>Red has 8 and 9, which makes 17.</p>"),
     task("Challenge", "Top players", "<p>Show every player with the most goals. Here two players have 5, so show <code>Top Bo</code> and <code>Top Cat</code>.</p>", S3[:2] + [TURN, ""], S3, explain="<p>The first loop finds 5. The second loop shows everybody who has 5.</p>")])
runs(C, "example", EX, [], {}, "Red 12\nBlue 12\nGreen 0\nWinner Red\nWinner Blue")
runs(C, "example changed", [l.replace("12, 4", "9, 4") for l in EX], [], {}, "Blue 9\nGreen 0\nWinner Red\n")
runs(C, "easy", S1, ["Cy"], {}, "Found")
runs(C, "easy not", S1, ["Zoe"], {}, "Not found")
runs(C, "medium", S2, [], {}, "Red 17")
runs(C, "challenge", S3, [], {}, "Top Bo\nTop Cat")

# 5. Sort and save ----------------------------------------------------------------------------
C = "sort-and-save"
EX = P.program(P.TOP, P.LOAD, P.SWAP, P.SORT, P.SHOW, P.SAVE, ["load()", "show()", "save()"])
S1 = P.SWAP + ["", "pts = [4, 9]", "names = [\"Dee\", \"Cy\"]", "swap(pts, 0)", "swap(names, 0)", "print(names)", "print(pts)"]
S2 = ["names = [\"Ana\", \"Ben\"]", "pts = [8, 6]", "f = open(\"out.txt\", \"w\")", "for i in range(len(pts)):", "    n = names[i]", "    p = pts[i]", "    f.write(f\"{n},{p}\\n\")", "f.close()", "print(\"Saved\")"]
S3 = P.SWAP + ["", "names = [\"Ana\", \"Ben\", \"Cy\"]", "secs = [15, 12, 14]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(2):", "        j = i + 1", "        if secs[i] > secs[j]:", "            swap(secs, i)", "            swap(names, i)",
               "            swapped = True", "for i in range(3):", "    print(names[i], secs[i])"]
add(C, "Sort and save",
    "<p>The table shows the best student first, so the lists must be sorted together. Then the results go back to the file, ready for the next time.</p>",
    [earlier("section-6.json", "Bubble sort"), earlier("section-6.json", "Swap"), earlier("section-6.json", "Descending"), earlier("section-8.json", "Write mode"), earlier("section-8.json", "Overwrite")],
    ["The same index belongs to the same student in all three lists. So when you swap in one list, <strong>swap in all of them</strong>.",
     "<code>swap(a, i)</code> swaps item <code>i</code> of any list with the next item. It uses a temporary variable <code>t</code>.",
     "The bubble sort goes through the list again and again. It stops after a pass with no swaps.",
     "<code>a &lt; b</code> puts the most points first (descending). <code>a &gt; b</code> puts the smallest first (ascending).",
     "To <strong>save</strong>, open the file with <code>\"w\"</code>. This removes the old lines, so write every student.",
     "Write each record in the same form that <code>load()</code> reads: name, comma, house, comma, points, and a new line."],
    [img("cup-swap-three.svg", "The same swap in all three lists."), img("cup-save.svg", "save() writes the lists to the file and load() reads them back.")],
    {"title": "sort, show and save", "intro": "<p>Click <strong>Try it</strong>, then <strong>Run</strong>. Look at the Files panel before and after.</p>", "code": EX, "vfiles": P.FILES,
     "explain": ["The first line of the table is <code>1 Cy 9</code> and the last is <code>5 Dee 4</code>.", "The file is now in the same order as the table.", "<code>show()</code> calls <code>sort_all()</code> first, so the table is always sorted."]},
    [trace(C, "Trace one pass. The first row shows the list at the start.", ["pts = [4, 9, 7]", "for i in range(2):", "    if pts[i] < pts[i + 1]:", "        t = pts[i]", "        pts[i] = pts[i + 1]", "        pts[i + 1] = t", "print(pts[2])"],
           ["i", "pts[0]", "pts[1]", "pts[2]", "OUTPUT"], [["", "4", "9", "7", ""], ["0", "9", "4", "", ""], ["1", "", "7", "4", ""], ["", "", "", "", "4"]], "4 moves to the end, one swap at a time. The list is now 9, 7, 4.")],
    [("swap(pts, i)  # only this", "The points move but the names stay, so the names are next to the wrong points.", "swap(names, i)  # and teams"),
     ("f.write(rec)", "Without a new line, all the records are on one line and load() cannot read them.", "f.write(rec + \"\\n\")")],
    [task("Easy", "Swap in two lists", "<p>Use <code>swap()</code> to put Cy first in <strong>both</strong> lists. The program should show <code>['Cy', 'Dee']</code> and <code>[9, 4]</code>.</p>", S1[:7] + [TURN, "print(names)", "print(pts)", ""], S1, explain="<p>Call the procedure once for each list, with the same index.</p>"),
     task("Medium", "Save two lists", "<p>Write the names and the points to <code>out.txt</code>, one record on each line, such as <code>Ana,8</code>. Then show <code>Saved</code>.</p>", S2[:2] + [TURN, ""], S2, explain="<p>The f-string adds the comma and the new line.</p>", vfiles={}),
     task("Challenge", "The fastest first", "<p>These are race times, so the <strong>smallest</strong> is the best. Sort both lists with a bubble sort. Then show <code>Ben 12</code>, <code>Cy 14</code> and <code>Ana 15</code>.</p>", S3[:7] + [TURN, ""], S3,
          explain="<p>Only the sign changes: <code>&gt;</code> puts the smallest first.</p>")])
runs(C, "example", EX, [], P.FILES, "1 Cy 9", "5 Dee 4", "Saved", "[results.txt]Cy,Green,9\nAna,Red,8\n")
runs(C, "easy", S1, [], {}, "['Cy', 'Dee']\n[9, 4]")
runs(C, "medium", S2, [], {}, "Saved", "[out.txt]Ana,8\nBen,6\n")
runs(C, "challenge", S3, [], {}, "Ben 12\nCy 14\nAna 15")

# 6. Test the whole program -------------------------------------------------------------------
C = "test-the-whole-program"
S1 = ["def double(n):", "    return n * 2", "", "if double(6) == 12:", "    print(\"Pass\")", "else:", "    print(\"Fail\")"]
S2 = LISTS[:1] + ["who = input(\"Find: \")", "found = False", "for n in names:", "    if n == who:", "        found = True", "        print(\"Yes\")", "if not found:", "    print(\"Not found\")"]
TOT0 = ["def totals():", "    b = 0", "    for h in houses:", "        t = house_total(h)", "        print(h, t)", "        if t > b:", "            b = t", "    if b == 0:", "        print(\"No points yet\")",
        "    for h in houses:", "        t = house_total(h)", "        if t == b and t > 0:", "            print(\"Win\", h)"]
BASE = P.program(HOUSES + ["teams = [\"Red\", \"Blue\"]", "pts = [0, 0]"], P.HOUSE_TOTAL)
S3 = BASE + [""] + TOT0 + ["", "totals()"]
add(C, "Test the whole program",
    "<p>Each part works. Now test them together, from start to end. Use your success criteria as the list of things to check.</p>",
    [old("Iterative testing"), old("Final testing"), earlier("section-10.json", "Test plan"), earlier("section-10.json", "Expected result"), earlier("section-10.json", "Actual result"), earlier("section-10.json", "Logic error")],
    ["<strong>Iterative testing:</strong> test each part when you write it, and fix it before you go on.",
     "<strong>Final testing:</strong> test the whole program when all the parts are together.",
     "Write the test plan first: what you do, and what you expect.",
     "Include tests that use several parts, such as add, save, quit, open again and show.",
     "When a test fails, find one bug and fix it. A debug print can help.",
     "Then run <strong>all</strong> the tests again, because a fix can break something else.",
     "At the end, go through the success criteria one by one."],
    [img("cup-testing.svg", "First test the parts, then the whole program.")],
    {"title": "the finished House Cup", "intro": "<p>Click <strong>Try it</strong>. Use the menu: add a student, show the table, then save and look at the Files panel.</p>", "code": P.FULL, "vfiles": P.FILES,
     "explain": ["The order of the parts: the file name and the lists, the procedures and functions, then the main program at the end.", "Choice 3 shows <code>Red 12</code>, <code>Blue 13</code>, <code>Green 9</code> and <code>Winner Blue</code>.", "The program saves only when the user chooses 5."]},
    [trace(C, "This search has a bug. Trace it to see why. The user types Ben.", ["who = input()", "for n in [\"Ana\", \"Ben\"]:", "    if n == who:", "        print(\"Yes\")", "    else:", "        print(\"Not found\")"], ["who", "n", "OUTPUT"],
           [["Ben", "", ""], ["", "Ana", "Not found"], ["", "Ben", "Yes"]], "Ben is in the list, but the program first shows Not found for Ana. The message must come after the loop.", inputs=["Ben"])],
    [("for i in range(len(pts) - 1):", "The loop stops one student early, so the last one is not saved.", "for i in range(len(pts)):"),
     ("print(\"Winner\", win)", "One variable holds only one winner. In a tie the other winner is lost.", "if t == best: print(h)")],
    [task("Easy", "A test that marks itself", "<p>Call <code>double(6)</code> and compare it with the expected result, 12. Show <code>Pass</code> or <code>Fail</code>.</p>", S1[:3] + [TURN, ""], S1, explain="<p>The actual result is 12, so it shows <code>Pass</code>.</p>"),
     task("Medium", "Fix the search", "<p>This search shows <code>Not found</code> for every name that does not match. Fix it, so that it shows <code>Not found</code> only one time, and only when the name is not in the list.</p>",
          LISTS[:1] + ["who = input(\"Find: \")", "for n in names:", "    if n == who:", "        print(\"Yes\")", "    else:", "        print(\"Not found\")", ""], S2, explain="<p>A flag remembers if the name was found. The message moves to the end.</p>"),
     task("Challenge", "No points yet", "<p>In this House Cup nobody has points. The program should show the three totals and then <code>No points yet</code>, not three winners. When there are points, it should show <code>Win</code> and the house. Write <code>totals()</code>.</p>",
          BASE + ["", TURN, "", "totals()", ""], S3, explain="<p>If the best total is 0, no house has won anything.</p>")])
runs(C, "example", P.FULL, ["3", "1", "Fay", "Green", "3", "5", "6"], P.FILES, "Red 12", "Winner Blue", "Added", "Saved", "Goodbye", "Eli,Blue,7\nFay,Green,3\n")
runs(C, "easy", S1, [], {}, "Pass")
runs(C, "medium", S2, ["Ben"], {}, "Yes\n")
runs(C, "medium not", S2, ["Zoe"], {}, "Not found\n")
runs(C, "challenge", S3, [], {}, "Red 0\nBlue 0\nGreen 0\nNo points yet")
runs(C, "challenge points", [l.replace("[0, 0]", "[5, 3]") for l in S3], [], {}, "Win Red\n")

notes = {
    "title": "Section 11 Notes: Final Project",
    "summary": "Detailed notes for Section 11 of Python for Real Projects: plan the House Cup, load a data file, check every input, search, find group totals and "
               "ties, sort parallel lists, save to a file and test the whole program, with trace tables to fill in and practice tasks.",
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
    for t in c.get("terms", []):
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


def check_trace(cid, tr, inputs=()):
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
    feed, old_input = iter(inputs), builtins.input
    builtins.input = lambda prompt="": next(feed)
    try:
        with Sandbox(tr.get("vfiles", {})):
            sys.settrace(tracer)
            with contextlib.redirect_stdout(buf):
                exec(compile("\n".join(tr["code"]), "<trace>", "exec"), g)
            sys.settrace(None)
    finally:
        sys.settrace(None)
        builtins.input = old_input
    note(g)
    want = {c: [str(v) for v in h] for c, h in hist.items()}
    want["OUTPUT"] = [l.strip() for l in buf.getvalue().splitlines()]
    bad = []
    for k, c in enumerate(cols):
        got = [r[k] for r in tr["rows"] if r[k]]
        if got != want[c]:
            bad.append(f"Trace mismatch in {cid}, column {c}: table {got}, Python {want[c]}")
    return bad


for cid, tr, inputs in TRACES:
    problems += check_trace(cid, tr, inputs)
for cid, label, code, inputs, files, want in RUNS:
    try:
        got = run(code, inputs, files)
    except Exception as e:   # noqa: BLE001 - report any crash as a problem
        problems.append(f"Run crashed in {cid}, {label}: {e!r}")
        continue
    problems += [f"Run in {cid}, {label}: output lacks {w!r}; got {got!r}" for w in want if w not in got]

if problems:
    print("\n".join(problems))
    sys.exit("notes-11.json not written")
OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts, {len(TRACES)} traces, {len(RUNS)} runs, "
      f"{sum(len(c.get('terms', [])) for c in concepts)} key word cards)")
