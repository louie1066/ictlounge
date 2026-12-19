"""Writes content/python-course-2/notes-10.json: the Section 10 notes page of Python Course 2 (Testing, Debugging and Exam-style Problems).
Edit this script and run it again (python3 scripts/make_python2_notes10.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 30 characters or fewer, so they fit a 390px phone screen.
"inputs" on a trace is only used here: the checks type those values for the program's input() calls (the page does not use it).
The script writes the JSON only when:
- every code and pseudocode line is 30 characters or fewer,
- every trace matches a real Python run (with its typed input values), and the test plan table matches a run of the buggy and the right program,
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
OUT = ROOT / "content" / "python-course-2" / "notes-10.json"
SECTION = json.loads((ROOT / "content" / "python-course-2" / "section-10.json").read_text(encoding="utf-8"))
AR = "\u2190"   # pseudocode arrow
MAX = 30        # longest code or pseudocode line
TURN = "# Write the Python here"

# Diagram alt texts come from the Section 10 lessons, so the notes and the lessons never disagree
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
    """A key word card of a Section 10 lesson, reused on this page."""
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
TESTPLANS = []   # (concept id, buggy code, right code, test data, trace) - the Expected and Actual columns are checked by running both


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




# Key word cards that earlier notes pages already have are reused with the same wording
EARLIER = {}
for nf in ("notes-2.json", "notes-3.json", "notes-5.json", "section-6.json"):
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


def pseudo_of(lid, k):
    for les in SECTION["lessons"]:
        if les["id"] == lid:
            return les["steps"][k]["pseudo"]
    raise KeyError(lid)


concepts = []

REM = {}
for les in SECTION["lessons"]:
    for st in les["steps"]:
        if st.get("remember"):
            REM[les["id"]] = st["remember"]

# 1. Three kinds of error --------------------------------------------------------------------
C = "three-kinds-of-error"
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Three kinds of error",
    "intro": "<p>A <strong>bug</strong> is any mistake that stops a program working as it should. "
             "There are three kinds, and the exam asks you to name them. Each one behaves in its own way.</p>",
    "terms": [
        old("Bug"),
        old("Syntax error"),
        old("Runtime error"),
        old("Logic error"),
        earlier("notes-5.json", "IndexError"),
        term("Missing colon", "The : that must end an if, for or while line. Without it Python gives a syntax error.", eg="for n in names:", mark=":"),
        term("Brackets", "Brackets make the sum inside them happen first.", eg="(a + b) / 2", mark="(a + b)"),
    ],
    "steps": [
        "A <strong>syntax error</strong> breaks the rules of Python, such as a missing colon. Python checks every line before it starts, so nothing runs, not even the first <code>print</code>.",
        "A <strong>runtime error</strong> happens while the program runs. The lines before it work, then the program crashes and the lines after it never run.",
        "<code>nums = [4, 8, 2]</code> has indexes 0, 1 and 2. Asking for <code>nums[3]</code> gives an <code>IndexError</code>.",
        "A <strong>logic error</strong> is the sneaky one. The program runs to the end with no error message, but the answer is wrong.",
        "In <code>a + b / 2</code> Python divides first, so 6 and 8 give 10.0, not 7.0. Put <code>(a + b)</code> in brackets.",
        "Only a test shows a logic error. Work out the right answer by hand first, then compare.",
        "To name the kind of error: no output at all is a syntax error, a crash part way is a runtime error, a wrong answer is a logic error.",
    ],
    "images": [
        img("err-syntax.svg", "A syntax error stops the program before it starts."),
        img("err-runtime.svg", "A runtime error crashes the program part way."),
        img("err-logic.svg", "A logic error runs but gives the wrong answer."),
    ],
    "example": {
        "title": "fix the logic error",
        "intro": "<p>Click <strong>Try it</strong>. Then delete the brackets and run it again. There is no error message, but the answer changes.</p>",
        "code": ["a = 6", "b = 8", "avg = (a + b) / 2", "print(avg)"],
        "pseudo": ["A " + AR + " 6", "B " + AR + " 8", "Avg " + AR + " (A + B) / 2", "OUTPUT Avg"],
        "explain": [
            "The program shows <code>7.0</code>, the right average of 6 and 8.",
            "Without the brackets it shows <code>10.0</code>. Python divides 8 by 2 first. That is a logic error.",
            "Pseudocode uses brackets in the same way.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "for n in names",
         "why": "A for line must end in a colon. This is a syntax error, so nothing runs.",
         "right": "for n in names:"},
        {"wrong": "print(nums[3])",
         "why": "A list of 3 items has indexes 0, 1 and 2. Index 3 gives an IndexError.",
         "right": "print(nums[2])"},
        {"wrong": "avg = a + b / 2",
         "why": "Python divides first, so the answer is wrong. This is a logic error.",
         "right": "avg = (a + b) / 2"},
    ],
    "practice": [
        task("Easy", "Fix the syntax error",
             "<p>This program has a syntax error. Fix it so it shows <code>2</code>, <code>4</code> and <code>6</code>.</p>",
             ["for n in [1, 2, 3]", "    print(n * 2)", ""],
             ["for n in [1, 2, 3]:", "    print(n * 2)"],
             explain="<p>The <code>for</code> line needs a colon. Python reports the problem before it shows anything.</p>"),
        task("Medium", "Fix the runtime error",
             "<p>The program should show the first and the last item. It crashes with an <code>IndexError</code>. Fix it so it shows <code>4</code> then <code>2</code>.</p>",
             ["nums = [4, 8, 2]", "print(nums[0])", "print(nums[3])", ""],
             ["nums = [4, 8, 2]", "print(nums[0])", "print(nums[2])"],
             explain="<p>The last item of 3 is at index 2. The first <code>print</code> works before the crash.</p>"),
        task("Challenge", "Fix the logic error",
             "<p>The average of 6, 9 and 9 should be <code>8.0</code>, but the program shows a different number with no error message. Fix it so it shows <code>Average: 8.0</code>.</p>",
             ["m1 = 6", "m2 = 9", "m3 = 9", "avg = m1 + m2 + m3 / 3", 'print("Average:", avg)', ""],
             ["m1 = 6", "m2 = 9", "m3 = 9", "avg = (m1 + m2 + m3) / 3", 'print("Average:", avg)'],
             explain="<p>Hand check: 6 + 9 + 9 = 24, and 24 / 3 = 8. Without brackets only <code>m3</code> is divided.</p>"),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Trace the program. The first row is done for you. Write the value of each variable when it is set, then the output.",
    ["a = 6", "b = 8", "avg = a + b / 2", "print(avg)"],
    ["a", "b", "avg", "OUTPUT"],
    [["6", "", "", ""], ["", "8", "", ""], ["", "", "10.0", ""], ["", "", "", "10.0"]],
    "Python divides 8 by 2 first, so avg is 6 + 4.0 = 10.0. The program shows no error message, but the right answer is 7.0. Brackets fix it."))
runs(C, "example", cp["example"]["code"], [], {}, "7.0")
runs(C, "example no brackets", ["a = 6", "b = 8", "avg = a + b / 2", "print(avg)"], [], {}, "10.0")
runs(C, "syntax", cp["practice"][0]["solution"], [], {}, "2\n4\n6")
runs(C, "runtime", cp["practice"][1]["solution"], [], {}, "4\n2")
runs(C, "logic", cp["practice"][2]["solution"], [], {}, "Average: 8.0")

# 2. Debugging step by step ------------------------------------------------------------------
C = "debugging-step-by-step"
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Debugging step by step",
    "intro": "<p><strong>Debugging</strong> is finding and fixing the bugs in a program. "
             "Do it in a calm order: read the message, look at the line, fix one thing, run again.</p>",
    "terms": [
        old("Debugging"),
        old("Error message"),
        old("Debug print"),
        term("NameError", "The error you get when you use a name Python does not know, often a misspelt variable.", eg="print(scor)", mark="scor"),
        earlier("notes-2.json", "TypeError"),
        term("Typo", "A mistake in typing, such as a misspelt name.", eg="scor", mark="scor"),
        term("Line number", "The number in the error message that says which line Python was reading.", eg="line 3", mark="3"),
    ],
    "steps": [
        "Start with the <strong>error message</strong>. It gives the kind of error, the line number and a short note on what went wrong.",
        "A <code>NameError</code> means Python does not know a name. Check the spelling: it is often a typo, such as <code>scor</code> for <code>score</code>.",
        "A <code>TypeError</code> on <code>\"Cost: \" + cost</code> means text and a number were joined. Use a comma: <code>print(\"Cost:\", cost)</code>.",
        "The real mistake can be on the line above. A missing <code>]</code> on line 1 is only noticed when Python reads line 2.",
        "A logic error gives no message. Add a <strong>debug print</strong> inside the loop to watch the values change.",
        "Fix <strong>one</strong> bug, then run the program again. Fixing several at once hides which change worked.",
        "When the program is right, remove the debug prints. They were only for finding the bug.",
    ],
    "images": [
        img("debug-error-message.svg", "Read the kind of error and the line number."),
        img("debug-print.svg", "A debug print shows the values inside a loop."),
        img("debug-cycle.svg", "Run, read, fix one bug, run again."),
    ],
    "example": {
        "title": "watch the total",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>total + n</code> to just <code>n</code> and watch the debug lines.</p>",
        "code": ["total = 0", "for n in [2, 4, 6]:", "    total = total + n", '    print("debug:", n, total)', 'print("Total:", total)'],
        "pseudo": ["Total " + AR + " 0", "FOR I " + AR + " 1 TO 3", "  Total " + AR + " Total + Nums[I]", '  OUTPUT "debug: ", Total', "NEXT I",
                   'OUTPUT "Total: ", Total'],
        "explain": [
            "The debug lines show <code>debug: 2 2</code>, <code>debug: 4 6</code> and <code>debug: 6 12</code>, then <code>Total: 12</code>.",
            "With the bug, the total always equals <code>n</code>, so the program shows <code>Total: 6</code>. The debug lines make that easy to see.",
            "Remove the debug print once the bug is fixed.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": 'print("Cost: " + cost)',
         "why": "cost is a number. + cannot join text and a number, so this gives a TypeError.",
         "right": 'print("Cost:", cost)'},
        {"wrong": "print(scor)",
         "why": "A typo. Python has no name scor, so it gives a NameError.",
         "right": "print(score)"},
    ],
    "practice": [
        task("Easy", "Fix the NameError",
             "<p>Read the error message, then fix the program so it shows <code>Score: 10</code>.</p>",
             ["score = 0", "for p in [3, 5, 2]:", "    score = score + p", 'print("Score:", scor)', ""],
             ["score = 0", "for p in [3, 5, 2]:", "    score = score + p", 'print("Score:", score)'],
             explain="<p>The error names <code>scor</code> and the line. The fix is the spelling.</p>"),
        task("Medium", "Fix the TypeError",
             "<p>Fix the program so it shows <code>Cost: 12</code>.</p>",
             ["price = 4", "cost = price * 3", 'print("Cost: " + cost)', ""],
             ["price = 4", "cost = price * 3", 'print("Cost:", cost)'],
             explain="<p>A comma lets <code>print</code> show text and a number together.</p>"),
        task("Challenge", "Find it with a debug print",
             "<p>The program should count the numbers over 5. It should show <code>Over: 2</code> but shows a different number. "
             "Add a debug print inside the loop to see which numbers are counted, then fix the bug and remove the debug print.</p>",
             ["nums = [3, 8, 5, 10]", "over = 0", "for n in nums:", "    if n >= 5:", "        over = over + 1", 'print("Over:", over)', ""],
             ["nums = [3, 8, 5, 10]", "over = 0", "for n in nums:", "    if n > 5:", "        over = over + 1", 'print("Over:", over)'],
             explain="<p>The debug print shows that 5 is counted. 5 is not over 5, so the test is <code>&gt;</code>, not <code>&gt;=</code>.</p>"),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "This program should show the highest score, 9. Trace it to find the bug. The first row is done for you.",
    ["best = 0", "for s in [4, 9, 2]:", "    if s < best:", "        best = s", "print(best)"],
    ["s", "best", "OUTPUT"],
    [["", "0", ""], ["4", "", ""], ["9", "", ""], ["2", "", ""], ["", "", "0"]],
    "No score is less than 0, so best never changes and the program shows 0. The bug is the test: it should be s > best."))
runs(C, "example", cp["example"]["code"], [], {}, "debug: 2 2\ndebug: 4 6\ndebug: 6 12", "Total: 12")
runs(C, "example bug", ["total = 0", "for n in [2, 4, 6]:", "    total = n", 'print("Total:", total)'], [], {}, "Total: 6")
runs(C, "nameerror", cp["practice"][0]["solution"], [], {}, "Score: 10")
runs(C, "typeerror", cp["practice"][1]["solution"], [], {}, "Cost: 12")
runs(C, "debug print", cp["practice"][2]["solution"], [], {}, "Over: 2")

# 3. Tracing whole algorithms ----------------------------------------------------------------
C = "tracing-whole-algorithms"
TOTAL_CODE = ["total = 0", "count = 0", "n = int(input())", "while n != -1:", "    total = total + n", "    count = count + 1",
              "    n = int(input())", "print(total)", "print(count)"]
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Tracing whole algorithms",
    "intro": "<p>Exam questions often give an algorithm in pseudocode and a list of <strong>input values</strong>. "
             "You complete a trace table to show what it does, then say what it is for.</p>",
    "terms": [
        old("Purpose"),
        earlier("section-6.json", "Trace table"),
        term("Input values", "The numbers or words an exam question says are typed in, used in order.", eg="5, 3, 8, -1", mark="-1"),
        term("Rogue value", "A special value, such as -1, that ends a loop. It is not a real piece of data.", eg="while n != -1:", mark="-1"),
        term("Palindrome", "A word that reads the same backwards.", eg='"level"', mark="level"),
    ],
    "steps": [
        "Make one column for each variable, and one for <code>OUTPUT</code>.",
        "Take the input values in order, one for each <code>INPUT</code>. Cross each one off when you use it.",
        "Start a new row each time a value changes. Write every <code>OUTPUT</code>. Leave a box empty when nothing changes there.",
        "The <strong>rogue value</strong> ends the loop. It is read, but it is not added or counted.",
        "Then state the <strong>purpose</strong>. Say what the algorithm is for, not how it works: \"counts the numbers over 5\".",
        "A good purpose starts with a verb, such as counts, finds, totals or checks.",
        "In the exam there is no computer, so check your trace by working through it once more with the input values.",
    ],
    "images": [
        img("exam-trace-method.svg", "How to complete an exam trace table."),
        img("exam-purpose.svg", "Say what it is for, not how it works."),
    ],
    "example": {
        "title": "total until -1",
        "intro": "<p>Click <strong>Try it</strong>. Type <code>4</code>, press Enter, type <code>6</code>, press Enter, then type <code>-1</code>.</p>",
        "code": TOTAL_CODE,
        "pseudo": pseudo_of(C, 0),
        "explain": [
            "The program shows <code>10</code> then <code>2</code>.",
            "-1 is read but not added: it only ends the loop.",
            "Its purpose is to total the numbers typed and count how many there were.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "while n == -1:",
         "why": "This loop would only run when n is -1. The loop must run until -1 is read.",
         "right": "while n != -1:"},
        {"wrong": "Purpose: loops through nums",
         "why": "This says how it works. A purpose says what the algorithm is for.",
         "right": "Purpose: counts numbers over 5"},
    ],
    "practice": [
        task("Easy", "Count until -1",
             "<p>Ask <code>Number: </code> until the user types <code>-1</code>, then show how many numbers were typed. "
             "Test it: <code>5</code>, <code>8</code>, <code>-1</code> shows <code>Count: 2</code>.</p>",
             [TURN, ""],
             ["count = 0", 'n = int(input("Number: "))', "while n != -1:", "    count = count + 1", '    n = int(input("Number: "))',
              'print("Count:", count)'],
             solution_pseudo=["Count " + AR + " 0", "INPUT Num", "WHILE Num <> -1 DO", "  Count " + AR + " Count + 1", "  INPUT Num", "ENDWHILE",
                              'OUTPUT "Count: ", Count'],
             explain="<p>The first input is read before the loop, and the next one at the end of the loop. -1 is never counted.</p>"),
        task("Medium", "Average until -1",
             "<p>Read numbers until <code>-1</code>, then show the average. Test it: <code>4</code>, <code>6</code>, <code>8</code>, <code>-1</code> shows <code>Average: 6.0</code>.</p>",
             [TURN, ""],
             ["total = 0", "count = 0", 'n = int(input("Number: "))', "while n != -1:", "    total = total + n", "    count = count + 1",
              '    n = int(input("Number: "))', "avg = total / count", 'print("Average:", avg)'],
             explain="<p>Hand check: 4 + 6 + 8 = 18, and 18 / 3 = 6. If the first number is -1, count is 0 and the divide crashes (Section 9).</p>"),
        task("Challenge", "Palindrome check",
             "<p>Ask <code>Word: </code> and show <code>True</code> if it reads the same backwards, or <code>False</code> if not. "
             "Test it: <code>level</code> shows <code>True</code> and <code>lemon</code> shows <code>False</code>.</p>",
             [TURN, ""],
             ['w = input("Word: ")', "n = len(w)", "same = True", "for i in range(n // 2):", "    if w[i] != w[n - 1 - i]:", "        same = False",
              "print(same)"],
             explain="<p>Compare the first letter with the last, the second with the one before the last, and so on. One mismatch makes <code>same</code> False.</p>"),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "Complete the trace table for the input values 7, 2, 6, -1. The first row is done for you.",
    TOTAL_CODE,
    ["n", "total", "count", "OUTPUT"],
    [["", "0", "0", ""], ["7", "7", "1", ""], ["2", "9", "2", ""], ["6", "15", "3", ""], ["-1", "", "", ""], ["", "", "", "15"], ["", "", "", "3"]],
    "Each value is added and counted until -1 is read. -1 stops the loop, so it is not added. The algorithm shows 15, then 3.",
    pseudo=pseudo_of(C, 0), inputs=["7", "2", "6", "-1"]))
cp["trace"].append(trace(
    C, "This algorithm checks a word. Trace it for the word level. The first row is done for you.",
    ['w = "level"', "n = len(w)", "same = True", "for i in range(n // 2):", "    if w[i] != w[n - 1 - i]:", "        same = False", "print(same)"],
    ["i", "same", "OUTPUT"],
    [["", "True", ""], ["0", "", ""], ["1", "", ""], ["", "", "True"]],
    "n // 2 is 2, so i is 0 then 1. l matches l and e matches e, so same stays True. The purpose: it checks if a word reads the same backwards."))
runs(C, "example", TOTAL_CODE, ["4", "6", "-1"], {}, "10\n2")
runs(C, "count", cp["practice"][0]["solution"], ["5", "8", "-1"], {}, "Count: 2")
runs(C, "average", cp["practice"][1]["solution"], ["4", "6", "8", "-1"], {}, "Average: 6.0")
runs(C, "palindrome level", cp["practice"][2]["solution"], ["level"], {}, "True")
runs(C, "palindrome lemon", cp["practice"][2]["solution"], ["lemon"], {}, "False")

# 4. Find and fix the errors -----------------------------------------------------------------
C = "find-and-fix-the-errors"
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Find and fix the errors",
    "intro": "<p>An exam question gives you an algorithm that <em>should</em> do one job but has an error. "
             "You find the line and write the <strong>correction</strong>. Most errors hide in a few places.</p>",
    "terms": [
        old("Off-by-one error"),
        term("Correction", "The whole line, rewritten correctly.", eg="Line 1: total = 0", mark="total = 0"),
        term("Stop value", "The number range stops before. It is never reached.", eg="range(1, 4)", mark="4"),
        term("Wrong comparison", "A test with the wrong symbol, such as > where >= is needed.", eg="if m > 50:", mark=">"),
    ],
    "steps": [
        "Read what the algorithm <em>should</em> do. Then read it line by line and ask whether each line does its part.",
        "Answer in two parts: the <strong>line number</strong> that is wrong, then the whole <strong>correction</strong> for that line.",
        "Check the start value. A total that starts at 1 instead of 0 is always one too big.",
        "Check the loop. <code>range(1, 3)</code> starts at index 1, so the first item is missed. The stop value is never reached.",
        "Check each comparison. If 50 should pass, <code>m &gt; 50</code> is wrong and <code>m &gt;= 50</code> is right.",
        "Pseudocode arrays often count from 1 and Python counts from 0, so read the loop limits with care.",
        "After the correction, trace the algorithm again with a small example to make sure the answer is right.",
    ],
    "images": [
        img("fix-answer-format.svg", "Give the line, the error and the correction."),
        img("fix-off-by-one.svg", "range(1, 3) misses the first item."),
    ],
    "example": {
        "title": "every name",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>range(3)</code> to <code>range(1, 3)</code> and see which name is lost.</p>",
        "code": ['names = ["Ali", "Bo", "Cat"]', "for i in range(3):", "    print(names[i])"],
        "pseudo": ["FOR I " + AR + " 1 TO 3", "  OUTPUT Names[I]", "NEXT I"],
        "explain": [
            "The program shows <code>Ali</code>, <code>Bo</code> and <code>Cat</code>: indexes 0, 1 and 2.",
            "With <code>range(1, 3)</code> it shows only <code>Bo</code> and <code>Cat</code>. Ali is at index 0 and is missed.",
            "The pseudocode loop runs from 1 to 3 because its array starts at 1.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "total = 1",
         "why": "The total starts one too big. Correction: start at 0.",
         "right": "total = 0"},
        {"wrong": "for i in range(1, 3):",
         "why": "The first item, index 0, is missed in a list of 3.",
         "right": "for i in range(3):"},
        {"wrong": "if m > 50:",
         "why": "50 should pass, but 50 is not more than 50.",
         "right": "if m >= 50:"},
    ],
    "practice": [
        task("Easy", "Fix the start value",
             "<p>The program should show <code>Total: 15</code>. Find the error and write the correction.</p>",
             ["total = 1", "for n in [4, 5, 6]:", "    total = total + n", 'print("Total:", total)', ""],
             ["total = 0", "for n in [4, 5, 6]:", "    total = total + n", 'print("Total:", total)'],
             explain="<p>Line 1 is wrong: the total must start at 0. Correction: <code>total = 0</code>.</p>"),
        task("Medium", "Fix the off-by-one",
             "<p>The program should show all three days. Fix it so it shows <code>Mon</code>, <code>Tue</code> and <code>Wed</code>.</p>",
             ['days = ["Mon", "Tue", "Wed"]', "for i in range(1, 3):", "    print(days[i])", ""],
             ['days = ["Mon", "Tue", "Wed"]', "for i in range(3):", "    print(days[i])"],
             explain="<p>Line 2 is wrong: <code>range(1, 3)</code> skips index 0. Correction: <code>for i in range(3):</code>.</p>"),
        task("Challenge", "Two errors in the lowest",
             "<p>The program should show <code>Lowest: 4</code>. It has two errors: one on line 3 and one on line 4. Fix both.</p>",
             ["scores = [9, 6, 8, 4]", "low = scores[0]", "for i in range(1, 3):", "    if scores[i] > low:", "        low = scores[i]",
              'print("Lowest:", low)', ""],
             ["scores = [9, 6, 8, 4]", "low = scores[0]", "for i in range(1, 4):", "    if scores[i] < low:", "        low = scores[i]",
              'print("Lowest:", low)'],
             explain="<p>Line 3: the stop value 3 misses the last score, so use <code>range(1, 4)</code>. Line 4: for the lowest the test is <code>&lt;</code>.</p>"),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "This loop should add up all three numbers. Trace it to find the error. The first row is done for you.",
    ["nums = [4, 6, 5]", "t = 0", "i = 0", "while i < 2:", "    t = t + nums[i]", "    i = i + 1", "print(t)"],
    ["t", "i", "OUTPUT"],
    [["0", "0", ""], ["4", "1", ""], ["10", "2", ""], ["", "", "10"]],
    "When i is 2 the test i < 2 is False, so nums[2] is never added. The program shows 10, not 15. The error is on line 4. Correction: while i < 3:"))
runs(C, "example", cp["example"]["code"], [], {}, "Ali\nBo\nCat")
runs(C, "start", cp["practice"][0]["solution"], [], {}, "Total: 15")
runs(C, "days", cp["practice"][1]["solution"], [], {}, "Mon\nTue\nWed")
runs(C, "lowest", cp["practice"][2]["solution"], [], {}, "Lowest: 4")

# 5. Amend an algorithm ----------------------------------------------------------------------
C = "amend-an-algorithm"
AMEND = ["temps = [14, 22, 19, 25]", "total = 0", "hot = 0", "for t in temps:", "    total = total + t", "    if t > 20:",
         "        hot = hot + 1", 'print("Total:", total)', 'print("Hot days:", hot)']
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Amend an algorithm",
    "intro": "<p>To <strong>amend</strong> an algorithm is to change it so it does something new, and still does everything it did before. "
             "The exam may ask you to add a counter, a check or a new result.</p>",
    "terms": [
        old("Amend"),
        term("Retest", "Running the old tests again after a change, to check nothing broke.", eg="Total: 80", mark="80"),
        term("Indentation", "The spaces at the start of a line. They decide which lines sit inside an if or a loop.", eg="    total = total + t", mark="    "),
    ],
    "steps": [
        "Work out what is new. To count the hot days you need three new things: a counter, a test, and a result.",
        "Start the counter <strong>before</strong> the loop: <code>hot = 0</code>. Put it inside the loop and it resets every time round.",
        "Put the test and <code>hot = hot + 1</code> <strong>inside</strong> the loop, so every temperature is checked.",
        "Keep the old lines where they were. Do not move <code>total = total + t</code> inside the <code>if</code>, or only hot days are added.",
        "Add the new result after the loop: <code>print(\"Hot days:\", hot)</code>.",
        "Another amendment adds validation: a <code>while</code> loop that asks again until the answer is allowed.",
        "<strong>Retest</strong>: run the old tests again. The total must still be right.",
    ],
    "images": [
        img("amend-new-lines.svg", "New lines added, old lines kept."),
    ],
    "example": {
        "title": "count the hot days",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>20</code> to <code>15</code> and predict the hot days before you run it.</p>",
        "code": AMEND,
        "pseudo": pseudo_of(C, 0),
        "explain": [
            "The program shows <code>Total: 80</code> and <code>Hot days: 2</code>: 22 and 25 are over 20.",
            "With 15 it shows 3 hot days. The total is still 80, so the old feature still works.",
            "The new lines are <code>hot = 0</code>, the <code>if</code> with its counter, and the last <code>print</code>.",
        ],
    },
    "mistakes": [
        {"wrong": "        total = total + t",
         "why": "Inside the if, only hot days are added. The old feature is broken.",
         "right": "    total = total + t"},
        {"wrong": "    hot = 0",
         "why": "Inside the loop, the counter goes back to 0 every time round.",
         "right": "hot = 0"},
    ],
    "practice": [
        task("Easy", "Count the cold days",
             "<p>Amend the program so it also counts the days under 10. It should show <code>Total: 70</code> and <code>Cold days: 1</code>.</p>",
             ["temps = [14, 22, 9, 25]", "total = 0", "for t in temps:", "    total = total + t", 'print("Total:", total)', ""],
             ["temps = [14, 22, 9, 25]", "total = 0", "cold = 0", "for t in temps:", "    total = total + t", "    if t < 10:", "        cold = cold + 1",
              'print("Total:", total)', 'print("Cold days:", cold)'],
             explain="<p>Three new things: <code>cold = 0</code> before the loop, the test inside it, and the new <code>print</code>. The old lines stay.</p>"),
        task("Medium", "Add validation",
             "<p>The program saves any age. Amend it so it asks again until the age is from 5 to 17. Test it: <code>30</code> then <code>12</code> shows <code>Try again</code> then <code>Age saved: 12</code>.</p>",
             ['age = int(input("Age: "))', 'print("Age saved:", age)', ""],
             ['age = int(input("Age: "))', "while age < 5 or age > 17:", '    print("Try again")', '    age = int(input("Age: "))',
              'print("Age saved:", age)'],
             solution_pseudo=["INPUT Age", "WHILE Age < 5 OR Age > 17 DO", '  OUTPUT "Try again"', "  INPUT Age", "ENDWHILE", 'OUTPUT "Age saved: ", Age'],
             explain="<p>The <code>while</code> loop sits between the input and the save. The old <code>print</code> is unchanged.</p>"),
        task("Challenge", "Find the lowest too",
             "<p>Amend the program so it also shows the lowest temperature. It should show <code>Total: 80</code> and <code>Lowest: 14</code>.</p>",
             ["temps = [14, 22, 19, 25]", "total = 0", "for t in temps:", "    total = total + t", 'print("Total:", total)', ""],
             ["temps = [14, 22, 19, 25]", "total = 0", "low = temps[0]", "for t in temps:", "    total = total + t", "    if t < low:", "        low = t",
              'print("Total:", total)', 'print("Lowest:", low)'],
             explain="<p>Start <code>low</code> at the first temperature, not at 0. Then retest: the total is still 80.</p>"),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"] = [trace(
    C, "Trace the amended program. The first row is done for you.",
    ["temps = [12, 26, 19]", "total = 0", "hot = 0", "for t in temps:", "    total = total + t", "    if t > 20:", "        hot = hot + 1",
     "print(total)", "print(hot)"],
    ["t", "total", "hot", "OUTPUT"],
    [["", "0", "0", ""], ["12", "12", "", ""], ["26", "38", "1", ""], ["19", "57", "", ""], ["", "", "", "57"], ["", "", "", "1"]],
    "The total grows every time round. hot only goes up for 26, which is over 20. The program shows 57, then 1.")]
runs(C, "example", AMEND, [], {}, "Total: 80", "Hot days: 2")
runs(C, "example 15", [l.replace("t > 20", "t > 15") for l in AMEND], [], {}, "Total: 80", "Hot days: 3")
runs(C, "cold", cp["practice"][0]["solution"], [], {}, "Total: 70", "Cold days: 1")
runs(C, "age", cp["practice"][1]["solution"], ["30", "12"], {}, "Try again", "Age saved: 12")
runs(C, "lowest", cp["practice"][2]["solution"], [], {}, "Total: 80", "Lowest: 14")

# 6. Plan your test data ---------------------------------------------------------------------
C = "plan-your-test-data"
CHECK_OK = ['m = int(input("Mark: "))', "if m >= 0 and m <= 100:", '    print("Accepted")', "else:", '    print("Rejected")']
CHECK_BUG = ['m = int(input("Mark: "))', "if m > 0 and m <= 100:", '    print("Accepted")', "else:", '    print("Rejected")']
PLAN_DATA = ["55", "0", "100", "-1", "101"]
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Plan your test data",
    "intro": "<p>Before you test a program, write a <strong>test plan</strong>: a table of the tests you will run, "
             "with the result you expect. Then run each test and compare the actual result.</p>",
    "terms": [
        old("Test plan"),
        old("Expected result"),
        old("Actual result"),
        earlier("notes-3.json", "Normal data"),
        earlier("notes-3.json", "Abnormal data"),
        earlier("notes-3.json", "Extreme data"),
        earlier("notes-3.json", "Boundary data"),
        term("Test row", "One row of the test plan: the data, its kind, and the expected and actual results.", eg="101 | boundary | Rejected", mark="101"),
        term("Mismatch", "The actual result is not the expected result, so there is a bug.", eg="Accepted, not Rejected", mark="not"),
    ],
    "steps": [
        "A test plan has four columns: <code>Data</code>, <code>Kind</code>, <code>Expected</code> and <code>Actual</code>.",
        "For marks from 0 to 100, choose one of each kind: normal <code>55</code>, abnormal <code>-20</code> or <code>abc</code>, extreme <code>0</code> and <code>100</code>, boundary <code>-1</code> and <code>101</code>.",
        "Work out each <strong>expected result</strong> from the rules, <strong>before</strong> you run anything. Never copy it from what the program shows.",
        "Run each test and write the <strong>actual result</strong> in the last column.",
        "If a row has a <strong>mismatch</strong>, there is a bug. The kind of data tells you where to look.",
        "Here 0 is rejected. It is extreme data, so the comparison <code>m &gt; 0</code> should be <code>m &gt;= 0</code>.",
        "Fix the bug, then run the whole test plan again.",
    ],
    "images": [
        img("testplan-mark-plan.svg", "A test plan before the tests are run."),
        img("testplan-actual.svg", "A mismatch is marked where actual is not expected."),
    ],
    "example": {
        "title": "check a mark",
        "intro": "<p>Click <strong>Try it</strong> five times. Type <code>55</code>, <code>0</code>, <code>100</code>, <code>-1</code> and <code>101</code>, and compare each result with the plan.</p>",
        "code": CHECK_OK,
        "pseudo": pseudo_of(C, 0),
        "explain": [
            "<code>55</code>, <code>0</code> and <code>100</code> show <code>Accepted</code>. <code>-1</code> and <code>101</code> show <code>Rejected</code>.",
            "Every actual result matches its expected result, so this version passes the test plan.",
        ],
    },
    "trace": [],
    "mistakes": [
        {"wrong": "if m > 0 and m <= 100:",
         "why": "0 is extreme data and should be accepted. This test rejects it.",
         "right": "if m >= 0 and m <= 100:"},
        {"wrong": "if m >= 0 and m < 100:",
         "why": "100 is extreme data and should be accepted. This test rejects it.",
         "right": "if m >= 0 and m <= 100:"},
    ],
    "practice": [
        task("Easy", "Write the checker",
             "<p>Ask <code>Mark: </code>. Show <code>Accepted</code> for a mark from 0 to 100, or <code>Rejected</code> if not. Test it with <code>55</code> and <code>101</code>.</p>",
             [TURN, ""],
             CHECK_OK,
             solution_pseudo=pseudo_of(C, 0),
             explain="<p>Both limits are in the test, joined by <code>and</code>. 0 and 100 are accepted.</p>"),
        task("Medium", "Find the bug with a test",
             "<p>A bus pass is for ages 13 to 18. Test it with <code>13</code>. It should show <code>Pass</code> but shows a different message. Fix the bug.</p>",
             ['age = int(input("Age: "))', "if age > 13 and age <= 18:", '    print("Pass")', "else:", '    print("No pass")', ""],
             ['age = int(input("Age: "))', "if age >= 13 and age <= 18:", '    print("Pass")', "else:", '    print("No pass")'],
             explain="<p>13 is the lowest age that is accepted, so the test must be <code>&gt;=</code>.</p>"),
        task("Challenge", "Pass the test plan",
             "<p>A password must have 8 to 12 characters. Ask <code>Password: </code> and show <code>OK</code> or <code>Bad length</code>. "
             "Test it with 7, 8, 12 and 13 characters. The expected results are <code>Bad length</code>, <code>OK</code>, <code>OK</code> and <code>Bad length</code>.</p>",
             [TURN, ""],
             ['p = input("Password: ")', "n = len(p)", "if n >= 8 and n <= 12:", '    print("OK")', "else:", '    print("Bad length")'],
             explain="<p>8 and 12 are extreme data and must be accepted. 7 and 13 are boundary data and must be rejected.</p>"),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"].append(trace(
    C, "This program should accept marks from 0 to 100, but it has a bug. The five tests, in order, are 55, 0, 100, -1 and 101. "
       "Write the expected result, then the actual result of the program. The first row is done for you.",
    CHECK_BUG,
    ["Expected", "Actual"],
    [["Accepted", "Accepted"], ["Accepted", "Rejected"], ["Accepted", "Accepted"], ["Rejected", "Rejected"], ["Rejected", "Rejected"]],
    "The expected results come from the rules: 0 to 100 is accepted. The actual result for 0 is Rejected, a mismatch. The bug is m > 0, which should be m >= 0.",
    note="Fill in every box with Accepted or Rejected."))
TESTPLANS.append((C, CHECK_BUG, CHECK_OK, PLAN_DATA, cp["trace"][0]))
runs(C, "example 55", CHECK_OK, ["55"], {}, "Accepted")
runs(C, "example 101", CHECK_OK, ["101"], {}, "Rejected")
runs(C, "example 0", CHECK_OK, ["0"], {}, "Accepted")
runs(C, "example 100", CHECK_OK, ["100"], {}, "Accepted")
runs(C, "example -1", CHECK_OK, ["-1"], {}, "Rejected")
runs(C, "bug 0", CHECK_BUG, ["0"], {}, "Rejected")
runs(C, "checker", cp["practice"][0]["solution"], ["55"], {}, "Accepted")
runs(C, "checker 101", cp["practice"][0]["solution"], ["101"], {}, "Rejected")
runs(C, "bus", cp["practice"][1]["solution"], ["13"], {}, "Pass")
runs(C, "bus 12", cp["practice"][1]["solution"], ["12"], {}, "No pass")
for ch, want in (("1234567", "Bad length"), ("12345678", "OK"), ("123456789012", "OK"), ("1234567890123", "Bad length")):
    runs(C, f"password {len(ch)}", cp["practice"][2]["solution"], [ch], {}, want)

# 7. The sponsored walk tracker --------------------------------------------------------------
C = "testing-quiz-and-project"
WALK = ["names = []", "kms = []", 'name = input("Name: ")', 'while name != "end":', '    k = int(input("Km: "))',
        "    while k < 0 or k > 50:", '        print("Invalid")', '        k = int(input("Km: "))', "    names.append(name)", "    kms.append(k)",
        '    name = input("Name: ")', "n = len(names)", 'print("Walkers:", n)', "total = 0", "top = 0", "over = 0", "for i in range(n):",
        "    total = total + kms[i]", "    if kms[i] > kms[top]:", "        top = i", "    if kms[i] > 20:", "        over = over + 1", "if n == 0:",
        '    print("No walkers")', "else:", '    print("Total km:", total)', '    print("Money:", total * 2)', "    nm = names[top]",
        "    best = kms[top]", '    print("Top:", nm, best)', '    print("Over 20 km:", over)']
concepts.append({
    "id": C,
    "lesson": C,
    "title": "The sponsored walk tracker",
    "intro": "<p>The biggest programming question in the exam gives you a <strong>scenario</strong>: a short story about a real problem and a list of "
             "<strong>requirements</strong>. The project practises it: plan first, build one stage at a time, then test.</p>",
    "terms": [
        term("Scenario", "A short story about a real problem that a program must solve.", eg="A school holds a sponsored walk.", mark="sponsored walk"),
        term("Requirement", "One thing the program must do.", eg="Total km", mark="Total"),
    ],
    "steps": [
        "Read the scenario twice. List every <strong>requirement</strong>: each one is worth marks.",
        "For the walk: input names and distances until <code>end</code>, validate 0 to 50 km, store in parallel arrays, show the total, the money at 2 per km, the top walker and how many walked over 20 km.",
        "Plan before you type: which arrays, which loops, which results.",
        "Build one stage at a time: input and validate first, then store, then the totals. Test after each stage.",
        "<code>names</code> and <code>kms</code> are parallel arrays. The same index belongs to the same walker.",
        "The top walker is found like the highest: keep <code>top</code>, the index of the highest so far, and show <code>names[top]</code>.",
        "Test with normal, abnormal, extreme and boundary distances, and with no walkers at all.",
    ],
    "images": [
        img("walk-project-plan.svg", "The plan for the sponsored walk tracker."),
    ],
    "example": {
        "title": "the walk tracker",
        "intro": "<p>Click <strong>Try it</strong>. Type <code>Ana</code>, <code>12</code>, <code>Raj</code>, <code>60</code> (it is rejected), <code>25</code>, then <code>end</code>.</p>",
        "code": WALK,
        "explain": [
            "The report shows <code>Walkers: 2</code>, <code>Total km: 37</code>, <code>Money: 74</code>, <code>Top: Raj 25</code> and <code>Over 20 km: 1</code>.",
            "60 km is not allowed, so it shows <code>Invalid</code> and asks again.",
            "If you type <code>end</code> straight away, it shows <code>No walkers</code> and does not crash.",
        ],
    },
    "mistakes": [
        {"wrong": "for i in range(1, n):",
         "why": "Index 0 is the first walker. This loop misses them.",
         "right": "for i in range(n):"},
        {"wrong": "if kms[i] >= 20:",
         "why": "Over 20 km means more than 20, so exactly 20 does not count.",
         "right": "if kms[i] > 20:"},
    ],
    "practice": [
        task("Easy", "Valid distance",
             "<p>Ask <code>Km: </code>. If it is not from 0 to 50, show <code>Invalid</code> and ask again. Then show the saved distance. Test it: <code>60</code> then <code>12</code> shows <code>Invalid</code> then <code>Saved: 12</code>.</p>",
             [TURN, ""],
             ['k = int(input("Km: "))', "while k < 0 or k > 50:", '    print("Invalid")', '    k = int(input("Km: "))', 'print("Saved:", k)'],
             explain="<p>The same validation loop as the project. It asks again until the distance is allowed.</p>"),
        task("Medium", "Total and money",
             "<p>Ask <code>Km: </code> three times and add them up. The money is 2 per km. Test it: <code>12</code>, <code>0</code>, <code>25</code> shows <code>Total km: 37</code> and <code>Money: 74</code>.</p>",
             [TURN, ""],
             ["total = 0", "for i in range(3):", '    k = int(input("Km: "))', "    total = total + k", 'print("Total km:", total)', 'print("Money:", total * 2)'],
             explain="<p>Hand check: 12 + 0 + 25 = 37, and 37 x 2 = 74.</p>"),
        task("Challenge", "Top walker and over 20",
             "<p>Using the lists, show the top walker and how many walked over 20 km. It should show <code>Top: Raj 30</code> and <code>Over 20 km: 2</code>.</p>",
             ['names = ["Ana", "Raj", "Lee"]', "kms = [12, 30, 25]", TURN, ""],
             ['names = ["Ana", "Raj", "Lee"]', "kms = [12, 30, 25]", "top = 0", "over = 0", "for i in range(3):", "    if kms[i] > kms[top]:", "        top = i",
              "    if kms[i] > 20:", "        over = over + 1", "nm = names[top]", "best = kms[top]", 'print("Top:", nm, best)', 'print("Over 20 km:", over)'],
             explain="<p>Raj at index 1 has the most. 30 and 25 are over 20. Lee is index 2 and is checked too, because the loop starts at 0.</p>"),
    ],
    "remember": REM[C],
})
cp = concepts[-1]
cp["trace"] = [trace(
    C, "Trace the walk algorithm. The first row is done for you. Write the values that change each time round the loop.",
    ["km = [8, 30, 30]", "total = 0", "best = 0", "for i in range(3):", "    total = total + km[i]", "    if km[i] > km[best]:", "        best = i",
     "print(total)", "print(best)"],
    ["i", "total", "best", "OUTPUT"],
    [["", "0", "0", ""], ["0", "8", "", ""], ["1", "38", "1", ""], ["2", "68", "", ""], ["", "", "", "68"], ["", "", "", "1"]],
    "At i = 1, 30 is more than 8, so best becomes 1. At i = 2, 30 is not more than 30, so best stays 1. The program shows 68, then 1.")]
runs(C, "example", WALK, ["Ana", "12", "Raj", "60", "25", "end"], {}, "Invalid", "Walkers: 2", "Total km: 37", "Money: 74", "Top: Raj 25", "Over 20 km: 1")
runs(C, "example none", WALK, ["end"], {}, "Walkers: 0", "No walkers")
runs(C, "valid", cp["practice"][0]["solution"], ["60", "12"], {}, "Invalid\nSaved: 12")
runs(C, "money", cp["practice"][1]["solution"], ["12", "0", "25"], {}, "Total km: 37", "Money: 74")
runs(C, "top", cp["practice"][2]["solution"], [], {}, "Top: Raj 30", "Over 20 km: 2")

notes = {
    "title": "Section 10 Notes: Testing, Debugging and Exam-style Problems",
    "summary": "Detailed notes for Section 10 of Python for Real Projects: the three kinds of error, debugging step by step, tracing whole algorithms, "
               "finding and fixing errors, amending an algorithm, planning test data and a sponsored walk tracker, with Python beside Cambridge "
               "pseudocode, trace tables to fill in and practice tasks.",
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


def check_testplan(cid, bad_code, good_code, data, tr):
    """Expected comes from the right program, Actual from the buggy one; both must match the table."""
    want = [[run(good_code, [d], {}).strip(), run(bad_code, [d], {}).strip()] for d in data]
    return [] if want == tr["rows"] else [f"Test plan mismatch in {cid}: table {tr['rows']}, Python {want}"]


for cid, tr, inputs in TRACES:
    problems += check_trace(cid, tr, inputs)
for cid, bad, good, data, tr in TESTPLANS:
    problems += check_testplan(cid, bad, good, data, tr)
for cid, label, code, inputs, files, want in RUNS:
    try:
        got = run(code, inputs, files)
    except Exception as e:   # noqa: BLE001 - report any crash as a problem
        problems.append(f"Run crashed in {cid}, {label}: {e!r}")
        continue
    problems += [f"Run in {cid}, {label}: output lacks {w!r}; got {got!r}" for w in want if w not in got]

if problems:
    print("\n".join(problems))
    sys.exit("notes-10.json not written")
OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts, {len(TRACES) + len(FILETRACES)} traces, {len(RUNS)} runs, "
      f"{sum(len(c.get('terms', [])) for c in concepts)} key word cards)")
