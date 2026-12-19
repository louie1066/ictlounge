"""Writes content/python-course-2/section-10.json: Python Course 2, Section 10 "Testing, Debugging and Exam-style Problems".

Run:  python3 scripts/make_python2_section10.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams_s10.py.
Some learn examples break on purpose (a syntax error, a runtime error): ERRORS below lists them, so the checks expect the error.
Exam style: Cambridge pseudocode beside the Python where it helps, line-and-correction answers, trace tables with input values.
Rules: correct quiz answer first (generate.py shuffles), True before False, code and pseudocode lines of 30 characters or fewer,
no fill gap next to a square bracket.
"""
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-10.json"
MAX = 30
AR = "\u2190"   # pseudocode arrow


def img(name, alt, h):
    return {"src": f"python-course-2/{name}.svg", "alt": alt, "width": 640, "height": h}


def has(text):
    return {"type": "output_has", "text": text, "label": f"Shows {text}", "fail": f"The program should show {text}."}


def lacks(text):
    return {"type": "output_lacks", "text": text, "label": f"Does not show {text}", "fail": f"The program should not show {text} here."}


def code_has(pattern, label, fail, n=1):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n > 1:
        c["min"] = n
    return c


def code_lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def tf(ask, true, explain):
    return {"type": "quiz", "ask": "True or False: " + ask, "options": ["True", "False"], "answer": 0 if true else 1, "explain": explain}


def quiz(ask, options, explain, code=None, pseudo=None, lines=False):
    s = {"type": "quiz", "ask": ask}
    if code:
        s["code"] = code
    if lines:
        s["lines"] = True
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"options": options, "answer": 0, "explain": explain})
    return s


def predict(code, options, explain, pseudo=None):
    s = {"type": "quiz", "predict": True, "ask": "Predict what this program shows. Choose your answer, then run it to check.", "code": code}
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"options": options, "answer": 0, "explain": explain})
    return s


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def trace(ask, code, columns, rows, explain, given=1, pseudo=None, html=None, inputs=None, lines=False):
    s = {"type": "trace", "ask": ask}
    if html:
        s["html"] = html
    s["code"] = code
    if lines:
        s["lines"] = True
    if pseudo:
        s["pseudo"] = pseudo
    if inputs:
        s["inputs"] = inputs   # for the checks only: the input values the trace uses (the page shows them in "html")
    s.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    return s


def task(title, html, starter, hint, solution, checks=None, tests=None, inputs=None, image=None, project=False):
    s = {"type": "code", "title": title, "html": html}
    if project:
        s["project"] = True
    if image:
        s["image"] = image
    s["starter"] = starter
    s["hint"] = hint
    if inputs is not None:
        s["inputs"] = inputs
    if checks is not None:
        s["checks"] = checks
    if tests is not None:
        s["tests"] = tests
    s["solution"] = solution
    return s


def learn(title, html, code=None, after=None, cheat=None, image=None, terms=None, remember=None, pseudo=None, lines=False):
    s = {"type": "learn", "title": title, "html": html}
    if terms:
        s["terms"] = terms
    if remember:
        s["remember"] = remember
    if code:
        s["code"] = code
    if lines:
        s["lines"] = True   # line numbers beside the code: the text names lines
    if pseudo:
        s["pseudo"] = pseudo
    if after:
        s["after"] = after
    if cheat:
        s["cheat"] = cheat
    if image:
        s["image"] = image
    return s


def term(word, say, eg=None, mark=None):
    t = {"word": word, "say": say}
    if eg:
        t["eg"] = eg
    if mark:
        t["mark"] = mark
    return t


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def cheat(code, say):
    return {"code": code, "say": say}


def pre(lines):
    return "<pre>" + "\n".join(lines).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") + "</pre>"


def test(name, kind, inputs, checks):
    return {"name": name, "kind": kind, "inputs": inputs, "checks": checks}


T = "<!--term-->"

# ---------------------------------------------------------------- Lesson 1
SYNTAX = ["print(\"Start\")", "if 5 > 3", "    print(\"Yes\")", "print(\"End\")"]
RUNTIME = ["print(\"Start\")", "nums = [4, 8, 2]", "print(nums[3])", "print(\"End\")"]
LOGIC = ["a = 6", "b = 8", "avg = a + b / 2", "print(avg)"]

L1 = {
    "id": "three-kinds-of-error",
    "title": "Three Kinds of Error",
    "summary": "Every bug is a syntax error, a runtime error or a logic error. Learn what each one looks like and when it shows up.",
    "steps": [
        learn("When a program goes wrong",
              f"<p>Every programmer makes mistakes. A mistake that stops a program working as it should is called a <strong>bug</strong>.{T}</p>"
              f"<p>There are three kinds of bug. The first is a <strong>syntax error</strong>: a line breaks the rules of Python, such as a missing colon.{T} "
              "Python checks every line before it starts, so nothing runs at all.</p>",
              code=SYNTAX, lines=True,
              after=ul("Run it. Python shows a <code>SyntaxError</code> on line 2.", "<code>Start</code> is never shown, even though line 1 is fine.",
                       "Add the missing <code>:</code> after <code>if 5 &gt; 3</code> and run it again."),
              cheat=[cheat("SyntaxError", "A rule of Python is broken. Nothing runs until it is fixed.")],
              image=img("err-syntax", "The program print Start, if 5 > 3, print Yes, print End. Line 2 has no colon at the end. Python checks every line before it runs anything, finds the missing colon and shows a SyntaxError on line 2. Nothing is shown, not even Start", 420),
              terms=[term("Bug", "A mistake in a program that stops it working as it should.", eg="total = total - n", mark="-"),
                     term("Syntax error", "A mistake in the rules of the language, so the program will not run at all.", eg="if 5 > 3", mark="3")]),
        learn("Runtime errors",
              f"<p>A <strong>runtime error</strong> happens while the program is running.{T} The lines before it work, then the program crashes.</p>"
              "<p>Here the list has three items, at indexes 0, 1 and 2. Line 3 asks for index 3, which is not there.</p>",
              code=RUNTIME, lines=True,
              after=ul("The program shows <code>Start</code>, then stops with an <code>IndexError</code> on line 3.", "<code>End</code> is never shown.",
                       "Dividing by zero is another runtime error: <code>ZeroDivisionError</code>."),
              cheat=[cheat("IndexError", "The program asked for an index that is not in the list."),
                     cheat("ZeroDivisionError", "The program tried to divide by zero.")],
              image=img("err-runtime", "The program runs line by line. Line 1 shows Start. Line 2 makes the list 4, 8, 2 with indexes 0 to 2. Line 3 asks for index 3, which does not exist, so the program crashes with an IndexError. Line 4 never runs", 420),
              terms=[term("Runtime error", "The program starts, then crashes while it is running.", eg="print(nums[3])", mark="3")]),
        learn("Logic errors",
              f"<p>A <strong>logic error</strong> is the sneaky one.{T} The program runs to the end with no error message, but the answer is wrong.</p>"
              "<p>This program should show the average of 6 and 8, which is 7.0.</p>",
              code=LOGIC, lines=True,
              after=ul("The program shows <code>10.0</code>, not <code>7.0</code>.", "Python divides first, so it works out 8 / 2 = 4.0 and then adds 6.",
                       "Fix it with brackets: <code>avg = (a + b) / 2</code>."),
              cheat=[cheat("avg = (a + b) / 2", "Brackets make the adding happen before the dividing.")],
              image=img("err-logic", "The program works out a + b / 2 with a = 6 and b = 8. Python divides first: 8 / 2 is 4.0, then 6 + 4.0 is 10.0. The answer should be 7.0. There is no error message, so only checking the answer shows the bug", 430),
              terms=[term("Logic error", "The program runs but gives the wrong answer.", eg="a + b / 2", mark="/")],
              remember=["A syntax error stops the program before it starts. A runtime error crashes it part way. A logic error runs but gives the wrong answer.",
                        "Logic errors are the hardest to find, because there is no error message."]),
        quiz("A program runs to the end and shows 10.0. The right answer is 7.0. What kind of error is this?",
             ["A logic error", "A syntax error", "A runtime error", "No error"],
             "The program ran to the end with no error message, but the answer is wrong. That is a logic error."),
        predict(["total = 0", "for x in [3, 4, 5]:", "    total = x", "print(total)"],
                ["5", "12", "3", "0"],
                "Line 3 replaces total each time round, so it ends as the last value, 5. It should be total = total + x. This is a logic error: no message, wrong answer."),
        tf("A program with a logic error shows an error message.", False,
           "A logic error gives no message. The program runs, but the answer is wrong, so you only find it by checking the output."),
        fill("This program had a logic error. Complete the fix so it shows the average 7.0.",
             ["a = 6", "b = 8", "total = [[a]] + b", "avg = [[total]] / 2", "print(avg)"],
             ["b", "avg", "2"],
             "Work out the total first, then divide the total by 2. Now the adding happens before the dividing."),
        task("Spot the bug: the loop will not start",
             "<p>This program should say hello to each name, then show <code>Done</code>. Python will not run it at all. Find the bug and fix it.</p>",
             ["names = [\"Ana\", \"Ben\", \"Cy\"]", "for n in names", "    print(\"Hi\", n)", "print(\"Done\")"],
             "Nothing runs, so it is a syntax error. Look at the end of the for line.",
             ["names = [\"Ana\", \"Ben\", \"Cy\"]", "for n in names:", "    print(\"Hi\", n)", "print(\"Done\")"],
             checks=[has("Hi Ana"), has("Hi Cy"), has("Done")]),
        task("Your turn: fix all three",
             "<p>This program has three bugs: one syntax error, one logic error and one runtime error. Fix all three so it shows:</p>"
             + ul("<code>Total: 36</code>", "<code>Average: 12.0</code>", "<code>Last: 9</code>"),
             ["marks = [12, 15, 9]", "total = 0", "for m in marks", "    total = total + m", "avg = total / 4", "print(\"Total:\", total)",
              "print(\"Average:\", avg)", "print(\"Last:\", marks[3])"],
             "Fix the syntax error first so it runs. How many marks are there? Which index is the last one?",
             ["marks = [12, 15, 9]", "total = 0", "for m in marks:", "    total = total + m", "avg = total / len(marks)", "print(\"Total:\", total)",
              "print(\"Average:\", avg)", "print(\"Last:\", marks[2])"],
             checks=[has("Total: 36"), has("Average: 12.0"), has("Last: 9"), lacks("Average: 9.0")]),
    ]}

# ---------------------------------------------------------------- Lesson 2
L2 = {
    "id": "debugging-step-by-step",
    "title": "Debugging Step by Step",
    "summary": "Read an error message, find the real line, use a debug print to watch values, and fix one bug at a time.",
    "steps": [
        learn("Read the error message",
              f"<p>Finding and fixing bugs is called <strong>debugging</strong>.{T} Start with the <strong>error message</strong>.{T} It tells you two things: the kind of error and the line Python was on.</p>",
              code=["price = 4", "cost = price * 3", "print(\"Cost: \" + cost)"], lines=True,
              after=ul("Run it. The message names a <code>TypeError</code> on line 3.", "<code>\"Cost: \"</code> is text and <code>cost</code> is a number. <code>+</code> cannot join them.",
                       "Fix it with a comma: <code>print(\"Cost:\", cost)</code>."),
              cheat=[cheat("Error on line 3: TypeError", "Read the line number and the kind of error first."),
                     cheat("TypeError", "Two values of the wrong types were used together, such as text + a number.")],
              image=img("debug-error-message", "An error message cut into its parts: Error on line 3 tells you where to look, TypeError tells you the kind of error, and the rest says what went wrong: Python cannot join text and a number with +", 400),
              terms=[term("Debugging", "Finding and fixing the bugs in a program.", eg="find, fix, run again", mark="fix"),
                     term("Error message", "Python's note that names the error and the line it found it on.", eg="NameError ... line 4", mark="line 4")]),
        quiz("Python says: NameError: name 'totl' is not defined on line 5. What is the most likely bug?",
             ["The variable total is spelt totl on line 5", "Line 5 divides by zero", "Line 5 is missing a colon", "The list has no item at index 5"],
             "A NameError means Python does not know that name. A spelling mistake in a variable name is the usual cause."),
        learn("The real mistake can be on the line above",
              "<p>Sometimes Python only notices a problem on the next line. Here the list on line 1 has no closing <code>]</code>. Python keeps reading, reaches line 2 and gives up there.</p>",
              code=["nums = [3, 7, 1", "print(len(nums))"], lines=True,
              after=ul("Python itself reports a <code>SyntaxError</code> on line 2.", "The help box points you back to line 1, where the <code>]</code> is missing.",
                       "If a line looks fine, check the line above it for a missing bracket or quote."),
              cheat=[cheat("nums = [3, 7, 1]", "Every opening bracket needs a closing one.")]),
        learn("Watch the values with a debug print",
              f"<p>A logic error has no message, so you need to see what the program is doing. Add a <strong>debug print</strong> inside the loop.{T} It shows the values each time round.</p>"
              "<p>This program should add up 2, 4 and 6 to make 12.</p>",
              code=["total = 0", "for n in [2, 4, 6]:", "    total = n", "    print(\"debug:\", n, total)", "print(\"Total:\", total)"], lines=True,
              after=ul("The debug lines show <code>total</code> is always the same as <code>n</code>.", "So line 3 replaces the total instead of adding to it. It should be <code>total = total + n</code>.",
                       "Take the debug print out once the bug is fixed."),
              cheat=[cheat("print(\"debug:\", n, total)", "Show the values while you hunt for a bug. Remove it after.")],
              image=img("debug-print", "A loop with a debug print inside it. Each time round it shows debug: 2 2, debug: 4 4 and debug: 6 6. The total always matches n, which shows that total = n replaces the total. It should be total = total + n", 430),
              terms=[term("Debug print", "An extra print that shows a value while you hunt for a bug. Remove it after.", eg="print(\"debug:\", total)", mark="debug:")],
              remember=["Read the error message: it names the error and the line.", "The real mistake is often on the line above.", "Fix one bug, then run again."]),
        predict(["x = 10", "for i in range(3):", "    x = x - 3", "    print(\"debug:\", x)"],
                ["debug: 7, then debug: 4, then debug: 1", "debug: 10, then debug: 7, then debug: 4", "debug: 1", "debug: 7"],
                "The debug print is inside the loop, so it shows x every time round, after 3 is taken away: 7, then 4, then 1."),
        trace("This program should find the highest score, 9. Trace it to find the bug. Leave a box empty when nothing changes there.",
              ["best = 0", "for s in [7, 3, 9, 5]:", "    if s < best:", "        best = s", "print(best)"],
              ["s", "best", "OUTPUT"],
              [["", "0", ""], ["7", None, None], ["3", None, None], ["9", None, None], ["5", None, None], [None, None, "0"]],
              "No score is less than 0, so best never changes and the program shows 0. The trace shows the bug: the test should be s > best."),
        learn("Fix one bug at a time",
              "<p>A program can have more than one bug. Do not try to fix them all at once. Change one thing, run the program again and check what happened.</p>",
              after=ul("Run the program and read what happens.", "Find one bug and fix it.", "Run again. Is that bug gone? Has a new one appeared?",
                       "Repeat until the output is right."),
              image=img("debug-cycle", "The debugging cycle: run the program, read the error message or the output, fix one bug, then run it again. Go round until the output is right", 420)),
        fill("Add a debug print inside the loop, so it shows the total each time.",
             ["total = 0", "for n in [5, 1, 4]:", "    total = total + n", "    [[print]](\"debug:\", [[total]])"],
             ["input", "str", "len"],
             "print shows a value. Putting it inside the loop shows the total after each number is added: 5, 6, 10."),
        task("Spot the bug: the score that is not defined",
             "<p>This program should show <code>Score: 10</code>. It stops with an error. Read the error message, then fix the bug.</p>",
             ["score = 0", "for p in [3, 5, 2]:", "    score = score + p", "print(\"Score:\", scor)"],
             "The message is a NameError. Which name does Python not know?",
             ["score = 0", "for p in [3, 5, 2]:", "    score = score + p", "print(\"Score:\", score)"],
             checks=[has("Score: 10")]),
        task("Your turn: find it with a debug print",
             "<p>This program should count the words with <strong>more than 3 letters</strong> and show <code>Long: 2</code>. It shows the wrong number but no error.</p>"
             + ul("Add a debug print in the loop to see each word and its length.", "Find the bug and fix it.", "Remove the debug print before you submit."),
             ["words = [\"cat\", \"house\",", "         \"dog\", \"tree\"]", "long = 0", "for w in words:", "    if len(w) >= 3:", "        long = long + 1",
              "print(\"Long:\", long)"],
             "Print each word and len(w). Which words should not be counted? Look at the >= sign.",
             ["words = [\"cat\", \"house\",", "         \"dog\", \"tree\"]", "long = 0", "for w in words:", "    if len(w) > 3:", "        long = long + 1",
              "print(\"Long:\", long)"],
             checks=[has("Long: 2"), lacks("Long: 4"), lacks("debug")]),
    ]}

# ---------------------------------------------------------------- Lesson 3
SUM_PY = ["total = 0", "count = 0", "n = int(input())", "while n != -1:", "    total = total + n", "    count = count + 1", "    n = int(input())",
          "print(total)", "print(count)"]
SUM_PS = ["Total " + AR + " 0", "Count " + AR + " 0", "INPUT Num", "WHILE Num <> -1 DO", "  Total " + AR + " Total + Num", "  Count " + AR + " Count + 1",
          "  INPUT Num", "ENDWHILE", "OUTPUT Total", "OUTPUT Count"]

L3 = {
    "id": "tracing-whole-algorithms",
    "title": "Tracing Whole Algorithms",
    "summary": "Trace a whole algorithm with input values, like an exam question, then say what the algorithm is for.",
    "steps": [
        learn("Trace like the exam",
              "<p>Exam questions often give you an algorithm in pseudocode and a list of input values. You complete a trace table to show what it does.</p>"
              "<p>This algorithm reads numbers until it reads <code>-1</code>. The input values are <code>4</code>, <code>6</code> and <code>-1</code>.</p>",
              code=SUM_PY, pseudo=SUM_PS,
              after=ul("Try it and type 4, 6 and -1. It shows <code>10</code> and <code>2</code>.", "Use the input values in order. Each <code>INPUT</code> takes the next one.",
                       "<code>-1</code> stops the loop, so it is never added. A value like this is called a rogue value."),
              cheat=[cheat("while n != -1:", "Keep going until the rogue value -1 is read.")],
              image=img("exam-trace-method", "How to complete an exam trace table: 1 make one column for each variable and one for OUTPUT, 2 take the input values in order, one for each INPUT, 3 start a new row when a value changes, 4 write every OUTPUT. The input values 4, 6, -1 are crossed off as they are used", 510)),
        trace("Complete the trace table for the input values 5, 3, 8, -1. Leave a box empty when nothing changes there.",
              SUM_PY, ["n", "total", "count", "OUTPUT"],
              [["", "0", "0", ""], ["5", "5", "1", None], ["3", "8", "2", None], ["8", "16", "3", None], ["-1", None, None, None], [None, None, None, "16"],
               [None, None, None, "3"]],
              "Each value is added and counted until -1 is read. -1 stops the loop, so it is not added. The algorithm shows 16, then 3.",
              pseudo=SUM_PS, html="<p>Input values: <code>5</code>, <code>3</code>, <code>8</code>, <code>-1</code></p>", inputs=["5", "3", "8", "-1"]),
        learn("State the purpose",
              f"<p>Another exam question asks for the <strong>purpose</strong> of an algorithm.{T} Say <em>what</em> it does, not <em>how</em> it does it.</p>",
              code=["nums = [4, 9, 2, 7]", "c = 0", "for n in nums:", "    if n > 5:", "        c = c + 1", "print(c)"],
              after=ul("The program shows <code>2</code>.", "A weak answer says how: it loops through the list and adds 1 to c.",
                       "A good answer says what: it counts how many numbers are more than 5."),
              cheat=[cheat("Purpose: counts numbers over 5", "Say what the algorithm is for, in one sentence.")],
              image=img("exam-purpose", "Two answers to What is the purpose of this algorithm? The weak answer describes each step: it loops through the list, checks each number and adds 1 to c. The good answer says what it is for: it counts how many numbers are more than 5", 420),
              terms=[term("Purpose", "What an algorithm is for, said in one short sentence.", eg="counts the numbers over 5", mark="counts")],
              remember=["Use a new row each time a value changes, and write every OUTPUT.", "To state the purpose, say what the algorithm does, not how."]),
        quiz("What is the purpose of this algorithm?",
             ["It finds and shows the largest number", "It adds up all the numbers", "It counts the numbers bigger than m", "It shows the last number in the list"],
             "m starts at 0 and takes any number that is bigger than it. At the end m holds the largest number, 8.",
             code=["m = 0", "for n in [3, 8, 5]:", "    if n > m:", "        m = n", "print(m)"]),
        trace("This algorithm checks a word. Trace it. Leave a box empty when nothing changes there.",
              ["w = \"hello\"", "n = len(w)", "same = True", "for i in range(n // 2):", "    if w[i] != w[n - 1 - i]:", "        same = False", "print(same)"],
              ["i", "same", "OUTPUT"],
              [["", "True", ""], ["0", "False", None], ["1", None, None], [None, None, "False"]],
              "n // 2 is 2, so i is 0 then 1. At i = 0, h is not the same as o, so same becomes False. At i = 1, e is not l, but same is already False. The purpose: it checks if a word reads the same backwards."),
        predict(["x = 1", "while x < 20:", "    x = x * 3", "print(x)"],
                ["27", "9", "20", "81"],
                "x goes 3, 9, 27. When x is 27 the test x < 20 is False, so the loop stops and 27 is shown."),
        tf("In a trace table you start a new row each time a value changes.", True,
           "A new row each time a value changes keeps the table in the same order as the program."),
        fill("Complete the algorithm so it shows the largest number.",
             ["big = 0", "for n in [6, 2, 9]:", "    if n > [[big]]:", "        big = [[n]]", "print(big)"],
             ["i", "2", "total"],
             "Each number is compared with the biggest so far. If it is bigger, it becomes the new biggest."),
        task("Spot the bug: the lowest that is too low",
             "<p>The purpose of this program is to show the lowest temperature. It should show <code>Lowest: 7</code>, but it shows 0. Find the bug and fix it.</p>",
             ["temps = [12, 7, 15, 9]", "low = 0", "for t in temps:", "    if t < low:", "        low = t", "print(\"Lowest:\", low)"],
             "Trace it. Is any temperature less than the starting value of low?",
             ["temps = [12, 7, 15, 9]", "low = temps[0]", "for t in temps:", "    if t < low:", "        low = t", "print(\"Lowest:\", low)"],
             checks=[has("Lowest: 7"), lacks("Lowest: 0")]),
        task("Your turn: pseudocode to Python",
             "<p>Write this algorithm in Python. It reads four marks and shows their average.</p>"
             + pre(["Total " + AR + " 0", "FOR I " + AR + " 1 TO 4", "  INPUT Mark", "  Total " + AR + " Total + Mark", "NEXT I", "OUTPUT Total / 4"])
             + "<p>Submit types <code>10</code>, <code>20</code>, <code>30</code> and <code>40</code>, so it should show <code>25.0</code>.</p>",
             ["total = 0", ""],
             "FOR I from 1 TO 4 runs 4 times: use for i in range(4). Turn each INPUT into int(input()).",
             ["total = 0", "for i in range(4):", "    mark = int(input())", "    total = total + mark", "print(total / 4)"],
             inputs=["10", "20", "30", "40"],
             checks=[has("25.0"), code_has(r"\bfor\b", "Uses a for loop", "FOR ... NEXT is a for loop in Python."),
                     code_has(r"input\(", "Reads the marks", "Read each mark with input()."), code_lacks(r"\b25\b", "Works out the answer", "Work out the average; do not type 25.")]),
    ]}

# ---------------------------------------------------------------- Lesson 4
L4 = {
    "id": "find-and-fix-the-errors",
    "title": "Find and Fix the Errors",
    "summary": "Find the line with the error, write the correction, and spot off-by-one errors at the start and end of loops.",
    "steps": [
        learn("Answer with the line and the correction",
              "<p>An exam question might say: <em>this algorithm should add up the numbers, but it has an error. Find the error and write the correction.</em></p>"
              "<p>Give the line that is wrong, then the whole line as it should be.</p>",
              code=["total = 1", "for n in [4, 5, 6]:", "    total = total + n", "print(\"Total:\", total)"], lines=True,
              after=ul("The program shows <code>Total: 16</code>, but 4 + 5 + 6 is 15.", "Error: line 1, <code>total = 1</code>.", "Correction: <code>total = 0</code>."),
              cheat=[cheat("Error: line 1  Fix: total = 0", "Give the line, then the whole corrected line.")],
              image=img("fix-answer-format", "A good answer to a find-the-error question. A table with three columns: Line, Error and Correction. The row reads: line 1, total = 1 starts the total at 1, correction total = 0", 380)),
        quiz("This program should count the numbers over 5. Which answer gives the error and its correction?",
             ["Line 4: count = count + 1", "Line 1: count = 1", "Line 3: if n < 5:", "Line 5: print(n)"],
             "Line 4 takes 1 away each time it finds a number over 5. A count must go up, so the correction is count = count + 1.",
             code=["count = 0", "for n in [8, 3, 6, 1]:", "    if n > 5:", "        count = count - 1", "print(count)"], lines=True),
        learn("Off-by-one errors",
              f"<p>Many bugs hide at the start or the end of a loop. A loop that goes one step too far, or stops one step too soon, has an <strong>off-by-one error</strong>.{T}</p>",
              code=["names = [\"Ali\", \"Bo\", \"Cat\"]", "for i in range(1, 3):", "    print(names[i])"], lines=True,
              after=ul("The program shows <code>Bo</code> and <code>Cat</code>. <code>Ali</code> is missing.", "Line 2 is the error. Python lists start at index 0, so the loop should be <code>range(0, 3)</code> or <code>range(3)</code>.",
                       "Pseudocode arrays often start at 1, which is why this mistake is so common."),
              cheat=[cheat("for i in range(len(names)):", "Visit every index, from 0 to the last one.")],
              image=img("fix-off-by-one", "The list Ali, Bo, Cat with indexes 0, 1 and 2. range(1, 3) visits only indexes 1 and 2, so Ali is missed. range(3) visits 0, 1 and 2, every item. Pseudocode arrays often count from 1, Python counts from 0", 420),
              terms=[term("Off-by-one error", "A loop or index that goes one step too far or stops one step too soon.", eg="range(1, 3)", mark="1")],
              remember=["Give the line number and the corrected line.", "Check where loops start and stop: off-by-one errors hide there."]),
        trace("This loop should add up all three numbers. Trace it. Leave a box empty when nothing changes there.",
              ["nums = [3, 5, 2]", "t = 0", "i = 0", "while i < 2:", "    t = t + nums[i]", "    i = i + 1", "print(t)"],
              ["t", "i", "OUTPUT"],
              [["0", "0", ""], ["3", "1", None], ["8", "2", None], [None, None, "8"]],
              "When i is 2 the test i < 2 is False, so nums[2] is never added. The program shows 8, not 10. Error on line 4. Correction: while i < 3:", lines=True),
        predict(["n = 0", "while n < 5:", "    n = n + 1", "print(n)"],
                ["5", "4", "6", "0"],
                "n goes up to 4, then the loop adds 1 more to make 5. Now n < 5 is False, so the loop stops and shows 5."),
        tf("range(1, 5) gives the numbers 1, 2, 3, 4 and 5.", False,
           "range stops before the last number, so range(1, 5) gives 1, 2, 3 and 4. Forgetting this causes off-by-one errors."),
        fill("Correct the off-by-one error, so every day is shown.",
             ["days = [\"Mon\", \"Tue\", \"Wed\"]", "for i in range([[0]], [[3]]):", "    print(days[i])"],
             ["1", "2", "4"],
             "The indexes are 0, 1 and 2. range(0, 3) starts at 0 and stops before 3."),
        task("Spot the bugs: two errors",
             "<p>This program should show the highest score, <code>Highest: 9</code>. It has <strong>two</strong> errors. Find both and fix them.</p>",
             ["scores = [9, 6, 4, 8]", "high = scores[1]", "for i in range(1, 4):", "    if scores[i] < high:", "        high = scores[i]", "print(\"Highest:\", high)"],
             "Where should high start? Which sign finds a higher score?",
             ["scores = [9, 6, 4, 8]", "high = scores[0]", "for i in range(1, 4):", "    if scores[i] > high:", "        high = scores[i]", "print(\"Highest:\", high)"],
             checks=[has("Highest: 9"), lacks("Highest: 8"), lacks("Highest: 4")]),
        task("Your turn: the pass average",
             "<p>A pass is a mark of <strong>50 or more</strong>. This program should count the passes and show the average pass mark:</p>"
             + ul("<code>Passes: 3</code>", "<code>Average: 70.0</code>")
             + "<p>It has two errors. Find and fix them.</p>",
             ["marks = [70, 45, 50, 38, 90]", "total = 0", "count = 0", "for m in marks:", "    if m > 50:", "        total = total + m", "    count = count + 1",
              "avg = total / count", "print(\"Passes:\", count)", "print(\"Average:\", avg)"],
             "Is 50 a pass? Look at the indentation: which lines should only run for a pass?",
             ["marks = [70, 45, 50, 38, 90]", "total = 0", "count = 0", "for m in marks:", "    if m >= 50:", "        total = total + m", "        count = count + 1",
              "avg = total / count", "print(\"Passes:\", count)", "print(\"Average:\", avg)"],
             checks=[has("Passes: 3"), has("Average: 70.0"), lacks("Passes: 5")]),
    ]}

# ---------------------------------------------------------------- Lesson 5
HOT_PY = ["temps = [14, 22, 19, 25]", "total = 0", "hot = 0", "for t in temps:", "    total = total + t", "    if t > 20:", "        hot = hot + 1",
          "print(\"Total:\", total)", "print(\"Hot days:\", hot)"]
HOT_PS = ["Total " + AR + " 0", "Hot " + AR + " 0", "FOR I " + AR + " 1 TO 4", "  Total " + AR + " Total + T[I]", "  IF T[I] > 20", "    THEN",
          "      Hot " + AR + " Hot + 1", "  ENDIF", "NEXT I", "OUTPUT Total", "OUTPUT Hot"]

L5 = {
    "id": "amend-an-algorithm",
    "title": "Amend an Algorithm",
    "summary": "Change a working algorithm so it does something new: count, validate or find the lowest, without breaking what it already did.",
    "steps": [
        learn("Change it, do not break it",
              f"<p>To <strong>amend</strong> an algorithm is to change it so it does something new, and still does what it did before.{T}</p>"
              "<p>The old program added up the temperatures. It has been amended to count the hot days too. The new lines are <code>hot = 0</code>, the <code>if</code> and the last <code>print</code>.</p>",
              code=HOT_PY, pseudo=HOT_PS,
              after=ul("The program shows <code>Total: 80</code> and <code>Hot days: 2</code>.", "The old lines are not changed, so the total still works.",
                       "The new counter starts before the loop, next to the total."),
              cheat=[cheat("hot = hot + 1", "A new counter added to an old loop.")],
              image=img("amend-new-lines", "An amended program. The old lines, which add up the temperatures, are grey and unchanged. The new lines are green: hot = 0 before the loop, the if t > 20 test and hot = hot + 1 inside the loop, and print Hot days at the end", 460),
              terms=[term("Amend", "Change an algorithm so it does something new, and keep what it already did.", eg="hot = hot + 1", mark="hot")]),
        quiz("You amend a program so it also counts the hot days. Where should hot = 0 go?",
             ["Before the loop, next to total = 0", "Inside the loop", "After the loop", "Inside the if"],
             "A counter must start once, before the loop. Inside the loop it would go back to 0 every time round."),
        learn("Add validation to an algorithm",
              "<p>Another common amendment is to add validation. The old program saved any age. The amended one keeps asking until the age is from 0 to 120.</p>",
              code=["age = int(input(\"Age: \"))", "while age < 0 or age > 120:", "    print(\"Try again\")", "    age = int(input(\"Age: \"))",
                    "print(\"Age saved:\", age)"],
              pseudo=["INPUT Age", "WHILE Age < 0 OR Age > 120 DO", "  OUTPUT \"Try again\"", "  INPUT Age", "ENDWHILE", "OUTPUT \"Age saved: \", Age"],
              after=ul("Try it with 150, then 15. It says <code>Try again</code>, then <code>Age saved: 15</code>.", "The old first and last lines are still there.",
                       "The new <code>while</code> loop goes between them."),
              cheat=[cheat("while age < 0 or age > 120:", "Keep asking until the value is in range.")],
              remember=["Add new lines, but keep the old ones working.", "Test the old feature again after you change the code."]),
        predict(["t = [14, 22, 9, 25]", "low = t[0]", "for x in t:", "    if x < low:", "        low = x", "print(low)"],
                ["9", "25", "14", "22"],
                "This was a program to find the highest, amended to find the lowest by changing > to <. The lowest value is 9."),
        trace("Trace the amended program. Leave a box empty when nothing changes there.",
              ["temps = [21, 18, 24]", "total = 0", "hot = 0", "for t in temps:", "    total = total + t", "    if t > 20:", "        hot = hot + 1", "print(total)",
               "print(hot)"],
              ["t", "total", "hot", "OUTPUT"],
              [["", "0", "0", ""], ["21", "21", "1", None], ["18", "39", None, None], ["24", "63", "2", None], [None, None, None, "63"], [None, None, None, "2"]],
              "The total grows every time round. hot only goes up for 21 and 24, which are over 20. The program shows 63, then 2."),
        tf("After you amend a program, you only need to test the new feature.", False,
           "A change can break an old feature, so test the old features again as well as the new one."),
        fill("Amend the program so it counts the cold days, under 10.",
             ["cold = 0", "for t in [8, 15, 3]:", "    if t < 10:", "        cold = [[cold]] + [[1]]", "print(cold)"],
             ["t", "10", "0"],
             "cold goes up by 1 each time a temperature under 10 is found. 8 and 3 are under 10, so it shows 2."),
        task("Spot the bug: the amendment broke the total",
             "<p>This program was amended to count the hot days. Now the total is wrong. It should show <code>Total: 80</code> and <code>Hot days: 2</code>. Find the bug and fix it.</p>",
             ["temps = [14, 22, 19, 25]", "total = 0", "hot = 0", "for t in temps:", "    if t > 20:", "        hot = hot + 1", "        total = total + t",
              "print(\"Total:\", total)", "print(\"Hot days:\", hot)"],
             "Which line has moved inside the if? Should the total only add the hot days?",
             HOT_PY,
             checks=[has("Total: 80"), has("Hot days: 2"), lacks("Total: 47")]),
        task("Your turn: amend it to find the highest",
             "<p>This program adds up the temperatures. Amend it so it <strong>also</strong> finds the highest. It should show:</p>"
             + ul("<code>Total: 80</code>", "<code>Highest: 25</code>")
             + "<p>Keep the total working.</p>",
             ["temps = [14, 22, 19, 25]", "total = 0", "for t in temps:", "    total = total + t", "print(\"Total:\", total)"],
             "Add high = temps[0] before the loop. Inside the loop, if t is bigger than high, store it.",
             ["temps = [14, 22, 19, 25]", "total = 0", "high = temps[0]", "for t in temps:", "    total = total + t", "    if t > high:", "        high = t",
              "print(\"Total:\", total)", "print(\"Highest:\", high)"],
             checks=[has("Total: 80"), has("Highest: 25"), code_has(r"\bif\b", "Compares in the loop", "Use an if inside the loop to find the highest."),
                     code_lacks(r"print\([^)]*\b25\b", "Works out the highest", "Find the highest with the program; do not type 25.")]),
    ]}

# ---------------------------------------------------------------- Lesson 6
MARK = ["m = int(input(\"Mark: \"))", "if m >= 0 and m <= 100:", "    print(\"Accepted\")", "else:", "    print(\"Rejected\")"]
CHILD = ["age = int(input(\"Age: \"))", "if age >= 5 and age <= 17:", "    print(\"Child ticket\")", "else:", "    print(\"Not a child\")"]


def child_tests():
    yes, no = [has("Child ticket"), lacks("Not a child")], [has("Not a child"), lacks("Child ticket")]
    return [test("Age 10", "normal", ["10"], yes), test("Age 30", "abnormal", ["30"], no), test("Age 5", "extreme", ["5"], yes),
            test("Age 17", "extreme", ["17"], yes), test("Age 4", "boundary", ["4"], no), test("Age 18", "boundary", ["18"], no)]


L6 = {
    "id": "plan-your-test-data",
    "title": "Plan Your Test Data",
    "summary": "Write a test plan with the expected result for each test, run the tests, and compare the actual results.",
    "steps": [
        learn("A test plan",
              f"<p>Before you test a program, write a <strong>test plan</strong>: a table of the tests you will run.{T} Each row has the test data, its kind and the result you expect.</p>"
              "<p>This program accepts a mark from 0 to 100. A good test plan uses each kind of test data from Section 3: normal, abnormal, extreme and boundary.</p>",
              code=MARK,
              pseudo=["INPUT Mark", "IF Mark >= 0 AND Mark <= 100", "  THEN", "    OUTPUT \"Accepted\"", "  ELSE", "    OUTPUT \"Rejected\"", "ENDIF"],
              after=ul("Normal: <code>55</code> should be accepted.", "Abnormal: <code>-20</code> should be rejected.", "Extreme: <code>0</code> and <code>100</code> should be accepted.",
                       "Boundary: <code>-1</code> and <code>101</code> should be rejected."),
              cheat=[cheat("Data | Kind | Expected | Actual", "The columns of a test plan.")],
              image=img("testplan-mark-plan", "A test plan for a program that accepts marks from 0 to 100. Columns Data, Kind, Expected and Actual. 55 normal, Accepted. -20 abnormal, Rejected. 0 and 100 extreme, Accepted. -1 and 101 boundary, Rejected. The Actual column is empty until the tests are run", 490),
              terms=[term("Test plan", "A table of the tests you will run, with the data and the result you expect.", eg="100 | extreme | Accepted", mark="Accepted")]),
        learn("Expected and actual results",
              f"<p>The <strong>expected result</strong> is what the program should do.{T} Work it out <em>before</em> you run the test. The <strong>actual result</strong> is what the program really does.{T}</p>"
              "<p>This version has a bug. Try it with <code>0</code>: the expected result is Accepted.</p>",
              code=["m = int(input(\"Mark: \"))", "if m > 0 and m <= 100:", "    print(\"Accepted\")", "else:", "    print(\"Rejected\")"],
              after=ul("With <code>0</code> the actual result is <code>Rejected</code>.", "Expected and actual do not match, so there is a bug.",
                       "Correction: <code>if m &gt;= 0 and m &lt;= 100:</code>"),
              cheat=[cheat("expected == actual", "The test passes. If they differ, there is a bug.")],
              image=img("testplan-actual", "A test plan for marks from 0 to 100 with columns Data, Kind, Expected and Actual. 55 normal, expected Accepted, actual Accepted. -20 abnormal, expected Rejected, actual Rejected. 0 extreme, expected Accepted, actual Rejected, marked in red because they do not match. 101 boundary, expected Rejected, actual Rejected", 460),
              terms=[term("Expected result", "What the program should do with this test data. You work it out before running.", eg="0 gives Accepted", mark="Accepted"),
                     term("Actual result", "What the program really did. If it is not the expected result, there is a bug.", eg="0 gave Rejected", mark="Rejected")],
              remember=["Work out the expected result before you run the test.", "Use at least one of each kind: normal, abnormal, extreme and boundary."]),
        quiz("A program accepts marks from 0 to 100. Which pair is boundary data just outside the range?",
             ["-1 and 101", "0 and 100", "50 and 60", "-20 and abc"],
             "-1 and 101 are the values just outside the edges. They should be rejected. 0 and 100 are the extreme values."),
        predict(["m = 100", "if m > 0 and m < 100:", "    print(\"Accepted\")", "else:", "    print(\"Rejected\")"],
                ["Rejected", "Accepted", "Accepted, then Rejected", "Nothing"],
                "100 < 100 is False, so the program shows Rejected. The expected result for 100 is Accepted, so this extreme test finds a bug: it should be m <= 100."),
        tf("You work out the expected result after you run the test.", False,
           "Work it out before. If you look at the output first, it is easy to believe a wrong answer is right."),
        quiz("A test plan row says: data 101, boundary, expected Rejected, actual Accepted. What does this tell you?",
             ["There is a bug: the check lets 101 in", "The test passed", "The test data is wrong", "101 is normal data"],
             "The expected and actual results do not match, so the program has a bug. The upper check should reject anything over 100."),
        fill("Complete the function so it gives back True for a mark from 0 to 100.",
             ["def ok(m):", "    if m >= 0 and m <= 100:", "        return [[True]]", "    return [[False]]", "print(ok(101))"],
             ["None", "m", "0"],
             "An accepted mark returns True. Anything else reaches the last line and returns False, so ok(101) shows False."),
        task("Spot the bug: the test plan finds it",
             "<p>Child tickets are for ages <strong>5 to 17</strong>. Submit runs the test plan: normal, abnormal, extreme and boundary ages. One test fails. Find the bug and fix it.</p>",
             ["age = int(input(\"Age: \"))", "if age >= 5 and age < 17:", "    print(\"Child ticket\")", "else:", "    print(\"Not a child\")"],
             "Look at the test that fails. Which age should be accepted but is not?",
             CHILD, tests=child_tests()),
        task("Your turn: pass the test plan",
             "<p>A swimming club takes members aged <strong>8 to 16</strong>. Write a program that asks for an age, then shows <code>Welcome</code> for 8 to 16 and <code>Sorry</code> for any other age.</p>"
             "<p>Submit runs six tests: 12 (normal), 40 (abnormal), 8 and 16 (extreme), 7 and 17 (boundary).</p>",
             ["age = int(input(\"Age: \"))", ""],
             "Use if with and: the age must be at least 8 and at most 16.",
             ["age = int(input(\"Age: \"))", "if age >= 8 and age <= 16:", "    print(\"Welcome\")", "else:", "    print(\"Sorry\")"],
             checks=[code_has(r"\bif\b", "Uses if", "Use if to check the age.")],
             tests=[test("Age 12", "normal", ["12"], [has("Welcome"), lacks("Sorry")]), test("Age 40", "abnormal", ["40"], [has("Sorry"), lacks("Welcome")]),
                    test("Age 8", "extreme", ["8"], [has("Welcome"), lacks("Sorry")]), test("Age 16", "extreme", ["16"], [has("Welcome"), lacks("Sorry")]),
                    test("Age 7", "boundary", ["7"], [has("Sorry"), lacks("Welcome")]), test("Age 17", "boundary", ["17"], [has("Sorry"), lacks("Welcome")])]),
    ]}

# ---------------------------------------------------------------- Lesson 7
WALK = ["names = []", "kms = []", "name = input(\"Name: \")", "while name != \"end\":", "    k = int(input(\"Km: \"))", "    while k < 0 or k > 50:",
        "        print(\"Invalid\")", "        k = int(input(\"Km: \"))", "    names.append(name)", "    kms.append(k)", "    name = input(\"Name: \")",
        "n = len(names)", "print(\"Walkers:\", n)", "total = 0", "top = 0", "over = 0", "for i in range(n):", "    total = total + kms[i]",
        "    if kms[i] > kms[top]:", "        top = i", "    if kms[i] > 20:", "        over = over + 1", "if n == 0:", "    print(\"No walkers\")",
        "else:", "    print(\"Total km:\", total)", "    print(\"Money:\", total * 2)", "    nm = names[top]", "    best = kms[top]",
        "    print(\"Top:\", nm, best)", "    print(\"Over 20 km:\", over)"]

L7 = {
    "id": "testing-quiz-and-project",
    "title": "Section 10 Quiz and Project",
    "summary": "Check what you know about errors, tracing and testing, then solve an exam-style scenario: a sponsored walk tracker.",
    "steps": [
        learn("Exam-style scenario problems",
              "<p>The biggest programming question in the exam gives you a <strong>scenario</strong>: a short story about a real problem, and a list of what the program must do.</p>"
              "<p>Do not start typing straight away. Plan first.</p>",
              after=ul("Read the scenario twice. Make a list of every job the program must do.", "Plan the arrays, the loops and the checks you need.",
                       "Write the code one job at a time.", "Test it with a test plan: normal, abnormal, extreme and boundary data."),
              cheat=[cheat("read, list, plan, code, test", "The order for a scenario problem.")],
              image=img("walk-project-plan", "The plan for the sponsored walk tracker. Read the scenario, then list the jobs: input each name and distance until end, validate the distance from 0 to 50 km, store names and kms in parallel arrays, find the total, the money at 2 per km, the top walker and how many walked over 20 km, then show the report. Test with normal, abnormal, extreme and boundary data", 560),
              remember=["Read the scenario twice and list what the program must do.", "Plan the arrays and loops first, then write the code, then test."]),
        quiz("A program shows Start, then crashes with ZeroDivisionError. What kind of error is this?",
             ["A runtime error", "A syntax error", "A logic error", "A boundary error"],
             "The program started and showed Start, then crashed while running. That is a runtime error."),
        predict(["km = [12, 0, 25]", "c = 0", "for k in km:", "    if k > 10:", "        c = c + 1", "print(\"Over 10:\", c)"],
                ["Over 10: 2", "Over 10: 3", "Over 10: 1", "Over 10: 37"],
                "12 and 25 are more than 10. 0 is not, so c ends at 2."),
        trace("Trace the walk algorithm. Leave a box empty when nothing changes there.",
              ["km = [12, 0, 25]", "total = 0", "best = 0", "for i in range(3):", "    total = total + km[i]", "    if km[i] > km[best]:", "        best = i",
               "print(total)", "print(best)"],
              ["i", "total", "best", "OUTPUT"],
              [["", "0", "0", ""], ["0", "12", None, None], ["1", None, None, None], ["2", "37", "2", None], [None, None, None, "37"], [None, None, None, "2"]],
              "At i = 1 the distance is 0, so the total stays 12 and best stays 0. At i = 2, 25 is more than 12, so best becomes 2. The program shows 37, then 2."),
        tf("Off-by-one errors often happen at the start or the end of a loop.", True,
           "A loop that starts at 1 instead of 0, or stops one step early, misses an item. Check both ends of every loop."),
        quiz("A walk program accepts distances from 0 to 50 km. Which value is extreme data?",
             ["50", "51", "25", "-3"],
             "Extreme data is the largest or smallest value that should be accepted: 0 or 50. 51 is boundary data, 25 is normal and -3 is abnormal."),
        fill("Complete the validation so a distance must be from 0 to 50.",
             ["k = int(input(\"Km: \"))", "while k < 0 [[or]] k > [[50]]:", "    print(\"Invalid\")", "    k = int(input(\"Km: \"))"],
             ["and", "51", "0"],
             "The distance is invalid if it is below 0 or above 50. Only one of these needs to be true, so use or."),
        task("Spot the bug: the money is wrong",
             "<p>Walkers get 2 in sponsor money for every km. This program should show <code>Total km: 37</code> and <code>Money: 74</code>. Find the bug and fix it.</p>",
             ["kms = [12, 0, 25]", "total = 0", "for i in range(1, 3):", "    total = total + kms[i]", "print(\"Total km:\", total)",
              "print(\"Money:\", total * 2)"],
             "Which walker is never added? Check where the loop starts.",
             ["kms = [12, 0, 25]", "total = 0", "for i in range(0, 3):", "    total = total + kms[i]", "print(\"Total km:\", total)",
              "print(\"Money:\", total * 2)"],
             checks=[has("Total km: 37"), has("Money: 74"), lacks("Money: 50")]),
        task("Project: the sponsored walk tracker",
             "<p><strong>Scenario.</strong> A school runs a sponsored walk. Each walker earns 2 in sponsor money for every km they walk. Write a program that:</p>"
             + ul("asks for a walker's name with <code>Name: </code>, then their distance with <code>Km: </code>, and repeats until the name is <code>end</code>",
                  "checks each distance is a whole number from 0 to 50; if not, shows <code>Invalid</code> and asks again",
                  "stores the names and distances in two parallel lists",
                  "shows <code>Walkers: </code> and the number of walkers",
                  "if there are no walkers, shows <code>No walkers</code> and nothing else",
                  "otherwise shows <code>Total km: </code>, <code>Money: </code>, <code>Top: </code> with the name and distance of the walker who went furthest (the first one if two are equal), and <code>Over 20 km: </code> with how many walked more than 20 km")
             + "<p>For example, Ana 30, Ben 6 and Cy 25 give:</p>"
             + "<pre>Walkers: 3\nTotal km: 61\nMoney: 122\nTop: Ana 30\nOver 20 km: 2</pre>"
             + "<p>Submit runs a test plan: normal, abnormal, extreme and boundary data, and a walk with no walkers.</p>",
             ["# Input names and km until end", "# Validate km: 0 to 50", "# Store in parallel lists", "# Total, top, over 20", "# Show the report", ""],
             "Do one job at a time. Use a while loop for the names and an inner while loop for the validation. Then one for loop for the total, the top place and the count. Check if there are no walkers.",
             WALK, project=True,
             image=img("walk-project-plan", "The plan for the sponsored walk tracker. Read the scenario, then list the jobs: input each name and distance until end, validate the distance from 0 to 50 km, store names and kms in parallel arrays, find the total, the money at 2 per km, the top walker and how many walked over 20 km, then show the report. Test with normal, abnormal, extreme and boundary data", 560),
             checks=[code_has(r"\bwhile\b", "Uses while loops", "Use a while loop to keep asking for names, and one to validate the km.", n=2),
                     code_has(r"\.append\(", "Stores the data in lists", "Use append() to add each name and distance to its list.")],
             tests=[test("Three walkers", "normal", ["Ana", "30", "Ben", "6", "Cy", "25", "end"],
                         [has("Walkers: 3"), has("Total km: 61"), has("Money: 122"), has("Top: Ana 30"), has("Over 20 km: 2"), lacks("Invalid")]),
                    test("Bad distances", "abnormal", ["Dev", "-5", "90", "12", "end"],
                         [has("Invalid"), has("Walkers: 1"), has("Total km: 12"), has("Money: 24"), has("Top: Dev 12"), has("Over 20 km: 0")]),
                    test("0 km and 50 km", "extreme", ["Eli", "0", "Fay", "50", "end"],
                         [has("Walkers: 2"), has("Total km: 50"), has("Money: 100"), has("Top: Fay 50"), has("Over 20 km: 1"), lacks("Invalid")]),
                    test("Just outside 0 and 50", "boundary", ["Gus", "51", "20", "Hal", "-1", "21", "end"],
                         [has("Walkers: 2"), has("Total km: 41"), has("Top: Hal 21"), has("Over 20 km: 1"), lacks("Top: Gus")]),
                    test("No walkers", "extreme", ["end"], [has("Walkers: 0"), has("No walkers"), lacks("Total km"), lacks("Top:")])]),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}

# Learn examples that stop with an error on purpose: (lesson id, step index) -> the error the checks expect
ERRORS = {("three-kinds-of-error", 0): "SyntaxError", ("three-kinds-of-error", 1): "IndexError",
          ("debugging-step-by-step", 0): "TypeError", ("debugging-step-by-step", 2): "SyntaxError"}


def all_lines(step):
    for k in ("code", "pseudo", "starter", "solution"):
        yield from step.get(k, [])


if __name__ == "__main__":
    import re
    long = [(l["id"], line) for l in SECTION["lessons"] for st in l["steps"] for line in all_lines(st) if len(line.replace("[[", "").replace("]]", "")) > MAX]
    for lid, line in long:
        print(f"Too long ({len(line.replace('[[', '').replace(']]', ''))}) in {lid}: {line}")
    terms_ok = [(l["id"], st["title"]) for l in SECTION["lessons"] for st in l["steps"] if st["type"] == "learn" and
                (st.get("html", "") + st.get("after", "")).count(T) != len(st.get("terms", []))]
    for lid, title in terms_ok:
        print(f"Key word markers do not match the cards in {lid}: {title}")
    gaps = [(l["id"], line) for l in SECTION["lessons"] for st in l["steps"] if st["type"] == "fill" for line in st["code"]
            if re.search(r"\[\[\[|\]\]\]|[\[\]]\[\[|\]\][\[\]]", line)]
    for lid, line in gaps:
        print(f"Fill gap next to a square bracket in {lid}: {line}")
    tfo = [(l["id"], st["ask"]) for l in SECTION["lessons"] for st in l["steps"] if st["type"] == "quiz" and "True" in st["options"] and st["options"] != ["True", "False"]]
    for lid, ask in tfo:
        print(f"True / False order in {lid}: {ask}")
    if long or terms_ok or gaps or tfo:
        sys.exit("section-10.json not written")
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(l["steps"]) for l in SECTION["lessons"])
    k = sum(len(st.get("terms", [])) for l in SECTION["lessons"] for st in l["steps"])
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", n, "steps,", k, "key word cards")
