"""Draws the Section 10 (Testing, Debugging and Exam-style Problems) SVG diagrams for Python Course 2 into images/python-course-2/.

Run:  python3 scripts/make_python2_diagrams_s10.py
Uses the shared helpers and look of scripts/make_python2_diagrams.py. Every diagram gets a <title>; the lesson JSON carries the alt text.
"""
from make_python2_diagrams import (AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE, arrow, box, chip, code_panel, cross,
                                   lines2, save, text, tick)

G, R, A = "#15803d", "#b91c1c", "#b45309"
RB, GB, AB = "#ef4444", "#22c55e", "#f59e0b"   # stripe colours behind code lines


def err_syntax():
    b = [text(320, 38, "Syntax error: nothing runs", 28, bold=True)]
    b += code_panel(30, 66, 330, 180, ["print(\"Start\")", "if 5 > 3", "    print(\"Yes\")", "print(\"End\")"], size=22, bands={1: RB})
    b += [text(392, 140, "no colon", 22, anchor="start", bold=True, fill=R), arrow("M388 132H366", color=R)]
    b += [box(30, 270, 580, 60, RED), text(320, 308, "SyntaxError on line 2", 25, bold=True, mono=True)]
    b += [box(30, 346, 580, 56, GREY), text(320, 382, "Python checks every line first: Start never shows", 20, bold=True)]
    save("err-syntax.svg", "The program print Start, if 5 > 3, print Yes, print End. Line 2 has no colon at the end. Python checks every line before it runs anything, finds the missing colon and shows a SyntaxError on line 2. Nothing is shown, not even Start", b, h=420)


def err_runtime():
    b = [text(320, 38, "Runtime error: it crashes part way", 28, bold=True)]
    rows = [("print(\"Start\")", "Start", True), ("nums = [4, 8, 2]", "list made", True), ("print(nums[3])", "IndexError", False), ("print(\"End\")", "never runs", None)]
    for k, (code, res, ok) in enumerate(rows):
        y = 70 + k * 74
        col = GREEN if ok else RED if ok is False else GREY
        b.append(box(30, y, 300, 56, col))
        b.append(text(46, y + 36, code, 21, anchor="start", mono=True))
        b.append(arrow(f"M334 {y + 28}H384"))
        b.append(text(396, y + 36, res, 22, anchor="start", bold=ok is False, fill=G if ok else R if ok is False else "#64748b"))
        if ok:
            b.append(tick(600, y + 28, 12))
        elif ok is False:
            b.append(cross(600, y + 28, 11))
    b += [box(30, 372, 580, 40, AMBER), text(320, 399, "nums has indexes 0, 1 and 2 only", 21, bold=True)]
    save("err-runtime.svg", "The program runs line by line. Line 1 shows Start. Line 2 makes the list 4, 8, 2 with indexes 0 to 2. Line 3 asks for index 3, which does not exist, so the program crashes with an IndexError. Line 4 never runs", b, h=420)


def err_logic():
    b = [text(320, 38, "Logic error: runs, but the answer is wrong", 26, bold=True)]
    b += [box(30, 64, 280, 60, GREY), text(170, 103, "a + b / 2", 26, mono=True, bold=True)]
    b += [text(170, 156, "Python divides first:", 21), text(170, 190, "8 / 2 = 4.0", 23, mono=True), text(170, 224, "6 + 4.0 = 10.0", 23, mono=True)]
    b += [box(330, 64, 280, 60, GREEN), text(470, 103, "(a + b) / 2", 26, mono=True, bold=True)]
    b += [text(470, 156, "Brackets add first:", 21), text(470, 190, "6 + 8 = 14", 23, mono=True), text(470, 224, "14 / 2 = 7.0", 23, mono=True)]
    b += [box(30, 250, 280, 64, RED), text(170, 290, "shows 10.0", 24, bold=True, fill=R), cross(282, 282, 10)]
    b += [box(330, 250, 280, 64, GREEN), text(470, 290, "shows 7.0", 24, bold=True, fill=G), tick(582, 282, 12)]
    b += [box(30, 340, 580, 64, AMBER), text(320, 380, "No error message: only checking the answer finds it", 20, bold=True)]
    save("err-logic.svg", "The program works out a + b / 2 with a = 6 and b = 8. Python divides first: 8 / 2 is 4.0, then 6 + 4.0 is 10.0. The answer should be 7.0. There is no error message, so only checking the answer shows the bug", b, h=430)


def error_message():
    b = [text(320, 38, "Read the error message", 28, bold=True)]
    b += code_panel(20, 62, 600, 92, ["Error on line 3: TypeError:", "can't join text and a number"], size=22)
    parts = [(40, 150, "Error on line 3", "where to look", BLUE), (230, 160, "TypeError", "the kind of error", AMBER), (420, 190, "the rest", "what went wrong", GREEN)]
    for x, w, a, sub, col in parts:
        b.append(box(x, 196, w, 110, col))
        b += [text(x + w / 2, 236, a, 20 if x != 40 else 18, bold=True, mono=a == "TypeError"), *lines2(x + w / 2, 272, sub.split(" ", 1)[0], sub.split(" ", 1)[1], 19)]
    b += [arrow("M115 158V192"), arrow("M290 158V192"), arrow("M500 158V192")]
    b += [box(20, 326, 600, 56, GREY), text(320, 362, "Go to the line, then think about the kind of error", 21, bold=True)]
    save("debug-error-message.svg", "An error message cut into its parts: Error on line 3 tells you where to look, TypeError tells you the kind of error, and the rest says what went wrong: Python cannot join text and a number with +", b, h=400)


def debug_print():
    b = [text(320, 36, "A debug print shows what is happening", 26, bold=True)]
    b += code_panel(20, 58, 380, 160, ["total = 0", "for n in [2, 4, 6]:", "    total = n", "    print(\"debug:\", n, total)"], size=19, bands={2: RB, 3: AB})
    b += [text(416, 84, "Output", 22, anchor="start", bold=True)]
    b += code_panel(416, 96, 204, 122, ["debug: 2 2", "debug: 4 4", "debug: 6 6"], size=21)
    b += [box(20, 240, 600, 76, AMBER), *lines2(320, 270, "total is always the same as n,", "so total = n replaces it each time", 21, bold=True)]
    b += [box(20, 334, 600, 70, GREEN), text(320, 362, "Fix: total = total + n", 23, bold=True, mono=True), text(320, 392, "then remove the debug print", 20)]
    save("debug-print.svg", "A loop with a debug print inside it. Each time round it shows debug: 2 2, debug: 4 4 and debug: 6 6. The total always matches n, which shows that total = n replaces the total. It should be total = total + n", b, h=430)


def debug_cycle():
    b = [text(320, 36, "Fix one bug at a time", 28, bold=True)]
    pts = [(320, 100, "1 Run", "the program", BLUE), (520, 220, "2 Read", "the message", AMBER), (320, 340, "3 Fix", "one bug", GREEN), (120, 220, "4 Run again", "and check", PURPLE)]
    for cx, cy, a, sub, col in pts:
        b.append(box(cx - 90, cy - 44, 180, 88, col))
        b += lines2(cx, cy - 6, a, sub, 21)
        b[-2] = text(cx, cy - 10, a, 22, bold=True)
    b += [arrow("M412 112Q500 130 516 172"), arrow("M516 268Q500 320 414 336"), arrow("M228 336Q140 320 124 268"), arrow("M124 172Q140 120 226 106")]
    b += [text(320, 228, "until the", 20), text(320, 254, "output is right", 20, bold=True)]
    save("debug-cycle.svg", "The debugging cycle: run the program, read the error message or the output, fix one bug, then run it again. Go round until the output is right", b, h=420)


def exam_trace_method():
    b = [text(320, 36, "Completing an exam trace table", 27, bold=True)]
    steps = ["1  One column for each variable + OUTPUT", "2  Take the input values in order", "3  New row when a value changes", "4  Write every OUTPUT"]
    for k, s in enumerate(steps):
        b.append(box(20, 58 + k * 62, 400, 50, [BLUE, AMBER, GREEN, PURPLE][k]))
        b.append(text(34, 90 + k * 62, s, 18, anchor="start", bold=True))
    b += [text(530, 80, "Input values", 21, bold=True)]
    for k, v in enumerate(["4", "6", "-1"]):
        y = 104 + k * 58
        b += chip(480, y, 100, 44, v, WHITE, size=24, mono=True)
        b.append(f'<path d="M488 {y + 22}H572" stroke="{R}" stroke-width="3"/>')
    b += [text(530, 298, "used in order", 19)]
    hdr = ["n", "total", "count", "OUTPUT"]
    rows = [["", "0", "0", ""], ["4", "4", "1", ""], ["6", "10", "2", ""], ["-1", "", "", ""], ["", "", "", "10"], ["", "", "", "2"]]
    x0, w, h = 20, [90, 110, 110, 130], 26
    y = 318
    xs = [x0]
    for ww in w:
        xs.append(xs[-1] + ww)
    for c, name in enumerate(hdr):
        b.append(f'<rect x="{xs[c]}" y="{y}" width="{w[c]}" height="{h}" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>')
        b.append(text(xs[c] + w[c] / 2, y + 19, name, 17, bold=True, mono=True))
    for r, row in enumerate(rows):
        yy = y + h * (r + 1)
        for c, v in enumerate(row):
            b.append(f'<rect x="{xs[c]}" y="{yy}" width="{w[c]}" height="{h}" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>')
            b.append(text(xs[c] + w[c] / 2, yy + 19, v, 17, mono=True))
    b += [box(480, 330, 140, 96, GREY), *lines2(550, 370, "-1 stops", "the loop", 19, bold=True)]
    save("exam-trace-method.svg", "How to complete an exam trace table: 1 make one column for each variable and one for OUTPUT, 2 take the input values in order, one for each INPUT, 3 start a new row when a value changes, 4 write every OUTPUT. The input values 4, 6, -1 are crossed off as they are used", b, h=510)


def exam_purpose():
    b = [text(320, 36, "What is the purpose of this algorithm?", 26, bold=True)]
    b += [box(20, 62, 600, 140, RED), text(40, 96, "Weak: says HOW", 22, anchor="start", bold=True, fill=R), cross(586, 88, 11)]
    b += [text(40, 132, "It loops through the list, checks", 21, anchor="start"), text(40, 162, "each number and adds 1 to c.", 21, anchor="start")]
    b += [box(20, 222, 600, 120, GREEN), text(40, 256, "Good: says WHAT", 22, anchor="start", bold=True, fill=G), tick(586, 248, 12)]
    b += [text(40, 296, "It counts how many numbers", 22, anchor="start", bold=True), text(40, 326, "are more than 5.", 22, anchor="start", bold=True)]
    b += [box(20, 360, 600, 44, GREY), text(320, 389, "One short sentence about what it is for", 20, bold=True)]
    save("exam-purpose.svg", "Two answers to What is the purpose of this algorithm? The weak answer describes each step: it loops through the list, checks each number and adds 1 to c. The good answer says what it is for: it counts how many numbers are more than 5", b, h=420)


def fix_answer_format():
    b = [text(320, 36, "Find the error, write the correction", 27, bold=True)]
    cols = [("Line", 90), ("Error", 250), ("Correction", 220)]
    x, y = 40, 70
    for name, w in cols:
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="46" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>')
        b.append(text(x + w / 2, y + 31, name, 22, bold=True))
        x += w
    x = 40
    for (name, w), v in zip(cols, ["1", "total = 1", "total = 0"]):
        b.append(f'<rect x="{x}" y="116" width="{w}" height="58" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>')
        b.append(text(x + w / 2, 153, v, 23, mono=True, bold=True, fill=R if name == "Error" else G if name == "Correction" else INK))
        x += w
    b += [box(40, 200, 560, 70, AMBER), *lines2(320, 228, "Say which line, then write the", "whole line as it should be", 21, bold=True)]
    b += [text(320, 320, "total = 1 adds an extra 1, so 4 + 5 + 6 shows 16", 19), text(320, 350, "With total = 0 it shows 15", 19, bold=True)]
    save("fix-answer-format.svg", "A good answer to a find-the-error question. A table with three columns: Line, Error and Correction. The row reads: line 1, total = 1 starts the total at 1, correction total = 0", b, h=380)


def fix_off_by_one():
    b = [text(320, 36, "Off-by-one: the loop misses an item", 27, bold=True)]
    names = ["Ali", "Bo", "Cat"]
    for row, (label, seen, col) in enumerate([("range(1, 3)", [False, True, True], RED), ("range(3)", [True, True, True], GREEN)]):
        y = 70 + row * 150
        b.append(text(30, y + 30, label, 23, anchor="start", mono=True, bold=True, fill=R if row == 0 else G))
        for k, nm in enumerate(names):
            x = 230 + k * 120
            b += chip(x, y, 100, 56, nm, col if seen[k] else GREY, size=23, bold=seen[k])
            b.append(text(x + 50, y + 84, str(k), 20, fill="#64748b", mono=True))
            if not seen[k]:
                b.append(cross(x + 92, y + 6, 10))
        b.append(text(30, y + 70, "Ali missed" if row == 0 else "every item", 19, anchor="start", fill=R if row == 0 else G, bold=True))
    b += [box(20, 356, 600, 50, AMBER), text(320, 389, "Pseudocode often counts from 1. Python counts from 0.", 19, bold=True)]
    save("fix-off-by-one.svg", "The list Ali, Bo, Cat with indexes 0, 1 and 2. range(1, 3) visits only indexes 1 and 2, so Ali is missed. range(3) visits 0, 1 and 2, every item. Pseudocode arrays often count from 1, Python counts from 0", b, h=420)


def amend_new_lines():
    b = [text(320, 36, "Amend: add new lines, keep the old ones", 26, bold=True)]
    lines = ["temps = [14, 22, 19, 25]", "total = 0", "hot = 0", "for t in temps:", "    total = total + t", "    if t > 20:", "        hot = hot + 1",
             "print(\"Total:\", total)", "print(\"Hot days:\", hot)"]
    new = {2, 5, 6, 8}
    b += code_panel(20, 58, 400, 330, lines, size=20, bands={k: GB for k in new})
    b += [box(440, 80, 180, 110, GREEN), *lines2(530, 124, "green: new", "lines", 21, bold=True)]
    b += [box(440, 210, 180, 110, GREY), *lines2(530, 254, "the rest:", "not changed", 21, bold=True)]
    b += [box(20, 400, 600, 48, AMBER), text(320, 432, "Test the total again as well as the new count", 20, bold=True)]
    save("amend-new-lines.svg", "An amended program. The old lines, which add up the temperatures, are grey and unchanged. The new lines are green: hot = 0 before the loop, the if t > 20 test and hot = hot + 1 inside the loop, and print Hot days at the end", b, h=460)


def plan_table(title_text, rows, name, alt, h, actual=True):
    b = [text(320, 36, title_text, 26, bold=True)]
    cols = [("Data", 110), ("Kind", 150), ("Expected", 165), ("Actual", 165)]
    x, y = 25, 62
    for nm, w in cols:
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="44" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>')
        b.append(text(x + w / 2, y + 29, nm, 21, bold=True))
        x += w
    for r, row in enumerate(rows):
        x, yy = 25, 106 + r * 50
        bad = actual and row[3] and row[2] != row[3]
        for c, (nm, w) in enumerate(cols):
            fill = "#fee2e2" if bad else "#ffffff"
            b.append(f'<rect x="{x}" y="{yy}" width="{w}" height="50" fill="{fill}" stroke="{LINE}" stroke-width="2"/>')
            b.append(text(x + w / 2, yy + 33, row[c], 20, mono=c == 0, bold=bad and c == 3, fill=R if bad and c == 3 else INK))
            x += w
    return b


def testplan_mark():
    rows = [["55", "normal", "Accepted", ""], ["-20", "abnormal", "Rejected", ""], ["0", "extreme", "Accepted", ""], ["100", "extreme", "Accepted", ""],
            ["-1", "boundary", "Rejected", ""], ["101", "boundary", "Rejected", ""]]
    b = plan_table("Test plan: marks from 0 to 100", rows, None, None, 0, actual=False)
    b += [box(25, 420, 590, 52, GREEN), text(320, 453, "Fill in Expected first. Actual comes after the run.", 20, bold=True)]
    save("testplan-mark-plan.svg", "A test plan for a program that accepts marks from 0 to 100. Columns Data, Kind, Expected and Actual. 55 normal, Accepted. -20 abnormal, Rejected. 0 and 100 extreme, Accepted. -1 and 101 boundary, Rejected. The Actual column is empty until the tests are run", b, h=490)


def testplan_actual():
    rows = [["55", "normal", "Accepted", "Accepted"], ["-20", "abnormal", "Rejected", "Rejected"], ["0", "extreme", "Accepted", "Rejected"],
            ["101", "boundary", "Rejected", "Rejected"]]
    b = plan_table("Expected and actual results", rows, None, None, 0)
    b += [box(25, 324, 590, 100, RED), *lines2(320, 362, "0: expected Accepted, actual Rejected", "They do not match, so there is a bug", 21, bold=True)]
    save("testplan-actual.svg", "A test plan for marks from 0 to 100 with columns Data, Kind, Expected and Actual. 55 normal, expected Accepted, actual Accepted. -20 abnormal, expected Rejected, actual Rejected. 0 extreme, expected Accepted, actual Rejected, marked in red because they do not match. 101 boundary, expected Rejected, actual Rejected", b, h=460)


def walk_plan():
    b = [text(320, 36, "Sponsored walk tracker: the plan", 27, bold=True)]
    jobs = [("1 Input", "names until end", BLUE), ("2 Validate", "km from 0 to 50", AMBER), ("3 Store", "names and kms lists", GREEN),
            ("4 Work out", "total, top, over 20", PURPLE), ("5 Report", "show the results", GREY)]
    for k, (a, sub, col) in enumerate(jobs):
        y = 60 + k * 64
        b.append(box(20, y, 330, 52, col))
        b.append(text(34, y + 34, a, 21, anchor="start", bold=True))
        b.append(text(160, y + 34, sub, 17, anchor="start"))
    b += code_panel(370, 60, 250, 180, ["Walkers: 3", "Total km: 61", "Money: 122", "Top: Ana 30", "Over 20 km: 2"], size=20)
    b += [text(495, 270, "the report", 20, bold=True)]
    b += [box(20, 390, 600, 150, WHITE), text(320, 424, "Test plan", 23, bold=True)]
    tests = [("normal", "Ana 30, Ben 6, Cy 25"), ("abnormal", "-5 and 90: Invalid"), ("extreme", "0 and 50: accepted"), ("boundary", "-1 and 51: Invalid")]
    for k, (kind, s) in enumerate(tests):
        y = 456 + (k // 2) * 40
        x = 40 + (k % 2) * 290
        b.append(text(x, y, kind + ":", 18, anchor="start", bold=True))
        b.append(text(x + 100, y, s, 17, anchor="start"))
    save("walk-project-plan.svg", "The plan for the sponsored walk tracker. Read the scenario, then list the jobs: input each name and distance until end, validate the distance from 0 to 50 km, store names and kms in parallel arrays, find the total, the money at 2 per km, the top walker and how many walked over 20 km, then show the report. Test with normal, abnormal, extreme and boundary data", b, h=560)


if __name__ == "__main__":
    fns = (err_syntax, err_runtime, err_logic, error_message, debug_print, debug_cycle, exam_trace_method, exam_purpose, fix_answer_format,
           fix_off_by_one, amend_new_lines, testplan_mark, testplan_actual, walk_plan)
    for fn in fns:
        fn()
    print("wrote", len(fns), "Section 10 diagrams")
