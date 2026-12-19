"""Writes content/python-course-2/section-6.json: Python Course 2, Section 6 "Linear Search, Bubble Sort and Trace Tables".

Run:  python3 scripts/make_python2_section6.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams.py (search_sort_diagrams).
Rules: correct quiz answer first (generate.py shuffles), True before False, code and pseudocode lines of 34 characters or fewer.
Trace tables (engine F): every "trace_table" is checked against a real run of its code before the JSON is written (check_trace):
each variable column must list the values the variable really takes, in order, and OUTPUT must match what the code prints.
"""
import contextlib
import io
import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-6.json"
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


def call(fn, args, expect, label, fail):
    return {"type": "call", "fn": fn, "args": args, "expect": expect, "label": label, "fail": fail}


def tf(ask, true, explain):
    return {"type": "quiz", "ask": "True or False: " + ask, "options": ["True", "False"], "answer": 0 if true else 1, "explain": explain}


def quiz(ask, options, explain, code=None):
    s = {"type": "quiz", "ask": ask}
    if code:
        s["code"] = code
    s.update({"options": options, "answer": 0, "explain": explain})
    return s


def predict(code, options, explain, pseudo=None):
    s = {"type": "quiz", "predict": True, "ask": "Predict what this program shows. Choose your answer, then run it to check.", "code": code}
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"options": options, "answer": 0, "explain": explain})
    return s


def fill(ask, code, extra, explain, pseudo=None):
    s = {"type": "fill", "ask": ask, "code": code}
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"extra": extra, "explain": explain})
    return s


def trace(title, ask, code, columns, rows, lines, explain, pseudo=None, html=None, remember=None):
    s = {"type": "trace", "title": title}
    if html:
        s["html"] = html
    s.update({"ask": ask, "code": code})
    if pseudo:
        s["pseudo"] = pseudo
    s["trace_table"] = {"columns": columns, "rows": rows, "lines": lines}
    s["explain"] = explain
    if remember:
        s["remember"] = remember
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


LOCKERS = "lockers = [12, 7, 31, 25, 18]"

# ---------------------------------------------------------------- Lesson 1
L1 = {
    "id": "linear-search",
    "title": "Linear Search",
    "summary": "Look through a list one item at a time to find out if a value is there. Use a found flag, and stop once it is found.",
    "steps": [
        {"type": "learn", "title": "Look at each item in turn",
         "html": "<p>A school has a list of locker numbers. Is locker 25 on the list? You would start at the first number and look at each one in turn until you find it.</p><!--term--><!--term--><p>The search works on any list, sorted or not.</p>",
         "terms": [{"word": "Linear search", "say": "Checks each item in order until the one you want is found or the list ends.", "eg": "for n in lockers:", "mark": "for n in lockers"},
                   {"word": "Search item", "say": "The value you are looking for.", "eg": "target = 25", "mark": "25"}],
         "code": [LOCKERS, "target = 25", "for n in lockers:", "    if n == target:", "        print(\"Found\", n)"],
         "pseudo": ["FOR I " + AR + " 1 TO 5", "  IF Lockers[I] = Target", "    THEN", "      OUTPUT \"Found\"", "  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>Found 25</code>.</li><li>The loop compares every number with the search item, 25.</li><li>Pseudocode uses one <code>=</code> to compare. Python uses <code>==</code>.</li></ul>",
         "cheat": [{"code": "for n in lockers:\n    if n == target:", "say": "Linear search: compare each item with the search item."}],
         "image": img("search-pointer", "A list of five locker numbers: 12, 7, 31, 25 and 18. The search item is 25. An arrow moves along the list from the left. 12, 7 and 31 do not match and get a cross. 25 matches and gets a tick. 18 is never checked", 430)},
        {"type": "learn", "title": "A found flag",
         "html": "<p>What if the number is not on the list? The program above would show nothing at all. You need to remember whether the item was found.</p><!--term--><p>The flag starts as <code>False</code>. If a match is found it becomes <code>True</code>. After the loop, one <code>if</code> picks the message.</p>",
         "terms": [{"word": "Found flag", "say": "A True/False variable that turns True when the item is found.", "eg": "found = False", "mark": "found"}],
         "code": [LOCKERS, "target = 40", "found = False", "for n in lockers:", "    if n == target:", "        found = True", "if found:", "    print(\"Found\")", "else:", "    print(\"Not found\")"],
         "pseudo": [f"Found {AR} FALSE", "FOR I " + AR + " 1 TO 5", "  IF Lockers[I] = Target", "    THEN", f"      Found {AR} TRUE", "  ENDIF", "NEXT I", "IF Found = TRUE", "  THEN", "    OUTPUT \"Found\"", "  ELSE", "    OUTPUT \"Not found\"", "ENDIF"],
         "after": "<ul><li>40 is not in the list, so the program shows <code>Not found</code>.</li><li>Change <code>target</code> to 31 and it shows <code>Found</code>.</li><li><code>if found:</code> means the same as <code>if found == True:</code>.</li></ul>",
         "cheat": [{"code": "found = False", "say": "Set the found flag before the loop."},
                   {"code": "if found:", "say": "After the loop, choose the message."}],
         "image": img("search-found-flag", "A table follows the found flag during a search for 25. It starts as False before the loop and stays False while 12, 7 and 31 are checked. When 25 matches it becomes True, and it stays True. After the loop the program tests found to choose its message", 470)},
        predict(["pets = [\"cat\", \"dog\", \"hen\"]", "found = False", "for p in pets:", "    if p == \"cow\":", "        found = True", "print(found)"],
                ["False", "True", "cow", "Nothing"],
                "No item is \"cow\", so found is never changed. It is still False when the program prints it."),
        {"type": "learn", "title": "Stop when you find it",
         "html": "<p>A <code>for</code> loop always checks every item, even after a match. In a list of 1000 names that wastes time.</p><p>A <code>while</code> loop can stop as soon as the item is found. It keeps going only while the item is <strong>not found</strong> and there are still items left. Exam answers usually do it this way.</p>",
         "remember": ["Linear search checks items <strong>one by one</strong>.",
                      "Stop as soon as the item is found.",
                      "Set the found flag to <code>False</code> before the loop."],
         "code": [LOCKERS, "target = 31", "found = False", "i = 0", "n = len(lockers)", "while not found and i < n:", "    if lockers[i] == target:", "        found = True", "    i = i + 1", "print(\"Checks:\", i)"],
         "pseudo": [f"Found {AR} FALSE", f"Index {AR} 1", "WHILE Found = FALSE AND", "      Index <= 5 DO", "  IF Lockers[Index] = Target", "    THEN", f"      Found {AR} TRUE", "  ENDIF", f"  Index {AR} Index + 1", "ENDWHILE"],
         "after": "<ul><li>The program shows <code>Checks: 3</code>. It stopped after 12, 7 and 31.</li><li><code>not found</code> is True while the item has not been found.</li><li><code>i &lt; n</code> stops the loop at the end of the list, so it never reads a box that is not there.</li><li>Exam pseudocode splits the WHILE line here only so it fits on a phone.</li></ul>",
         "cheat": [{"code": "while not found and i < n:", "say": "Keep searching until found or the list ends."}],
         "image": img("search-stop-early", "The list 12, 7, 31, 25, 18 searched for 31. The while loop finds 31 at index 2 and stops, so 25 and 18 are skipped. The loop line is while not found and i < n, which keeps going only while both parts are true. A for loop checks all 5 items. This while loop checks only 3", 450)},
        quiz("Why use a while loop for a linear search instead of a for loop?",
             ["It can stop as soon as the item is found", "It is the only loop that can read a list", "It checks the items in a random order", "It sorts the list first"],
             "Both loops can read a list, in order. The while loop can stop early, so it does fewer checks when the item is near the start."),
        tf("A linear search only works if the list is sorted first.", False,
           "A linear search looks at every item in turn, so the order does not matter. Some faster searches need a sorted list, but not this one."),
        fill("Complete the search for the colour red.",
             ["colours = [\"blue\", \"red\", \"tan\"]", "found = [[False]]", "for c in colours:", "    if c [[==]] \"red\":", "        found = [[True]]", "print(found)"],
             ["=", "None", "red"],
             "The flag starts as False. == compares each colour with \"red\". When they match, found becomes True, so the program shows True."),
        task("Spot the bug: the flag that forgets",
             "<p>This program should show <code>Tom is here</code>, because Tom is on the list. But it shows <code>Not here</code>. Run it, then find the bug and fix it.</p>",
             ["names = [\"Ivy\", \"Tom\", \"Raj\",", "         \"Zoe\"]", "found = False", "for n in names:", "    if n == \"Tom\":", "        found = True", "    else:", "        found = False", "if found:", "    print(\"Tom is here\")", "else:", "    print(\"Not here\")"],
             "Dry run it. found becomes True at Tom. What happens to it at Raj and Zoe? Once found is True it must stay True.",
             ["names = [\"Ivy\", \"Tom\", \"Raj\",", "         \"Zoe\"]", "found = False", "for n in names:", "    if n == \"Tom\":", "        found = True", "if found:", "    print(\"Tom is here\")", "else:", "    print(\"Not here\")"],
             checks=[has("Tom is here"), lacks("Not here")]),
        task("Your turn: is the book in?",
             "<p>The library keeps a list of book codes that are on the shelf. Write a program that:</p><ul><li>asks for a code with the prompt <code>Code: </code></li><li>uses a linear search with a found flag</li><li>shows <code>On the shelf</code> if the code is in the list, or <code>Out on loan</code> if it is not</li></ul><p>Submit runs two tests. Read the table to see the codes it types.</p>",
             ["books = [\"B12\", \"C40\", \"A07\",", "         \"D33\"]", "# Ask for a code, then search", ""],
             "Start with code = input(\"Code: \") and found = False. Loop over books and set found to True on a match. After the loop, use if found: and else: for the two messages.",
             ["books = [\"B12\", \"C40\", \"A07\",", "         \"D33\"]", "code = input(\"Code: \")", "found = False", "for b in books:", "    if b == code:", "        found = True", "if found:", "    print(\"On the shelf\")", "else:", "    print(\"Out on loan\")"],
             checks=[code_has(r"found\s*=\s*False", "Sets a found flag to False", "Start with found = False before the loop.")],
             tests=[{"name": "A code on the list", "kind": "normal", "inputs": ["A07"], "checks": [has("On the shelf"), lacks("Out on loan")]},
                    {"name": "A code not on the list", "kind": "normal", "inputs": ["Z99"], "checks": [has("Out on loan"), lacks("On the shelf")]}]),
    ]}

# ---------------------------------------------------------------- Lesson 2
CODES = "codes = [\"K4\", \"M2\", \"P7\", \"R1\"]"
L2 = {
    "id": "search-results",
    "title": "Search Results: Position and Not Found",
    "summary": "Report where an item was found, or a clear message when it is missing. Search parallel arrays and count matches.",
    "steps": [
        {"type": "learn", "title": "Where was it?",
         "html": "<p>Often you need more than yes or no. You need to know <strong>where</strong> the item is, so you can use it.</p><!--term--><!--term--><p>Loop over the indexes with <code>range(len(...))</code>. When there is a match, keep the index.</p>",
         "terms": [{"word": "Position", "say": "Where the item was found: its index (from 0 in Python, from 1 in pseudocode).", "eg": "pos = i", "mark": "pos"},
                   {"word": "Not found", "say": "The message or value, such as -1, given when the item is missing.", "eg": "pos = -1", "mark": "-1"}],
         "code": [CODES, "want = \"P7\"", "pos = -1", "for i in range(len(codes)):", "    if codes[i] == want:", "        pos = i", "if pos == -1:", "    print(\"Not found\")", "else:", "    print(\"Found at\", pos)"],
         "pseudo": [f"Pos {AR} -1", "FOR I " + AR + " 1 TO 4", "  IF Codes[I] = Want", "    THEN", f"      Pos {AR} I", "  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>Found at 2</code>.</li><li><code>pos</code> starts as -1. No list has a box -1 from the start, so -1 can mean \"not found\".</li><li>Search for <code>\"Z9\"</code> and <code>pos</code> stays -1, so it shows <code>Not found</code>.</li></ul>",
         "cheat": [{"code": "pos = -1", "say": "Start with \"not found\" before the loop."},
                   {"code": "for i in range(len(codes)):", "say": "Loop over the indexes so you can keep the position."}],
         "image": img("search-position", "A list of codes K4, M2, P7 and R1 with indexes 0 to 3. Searching for P7 sets pos to 2, so the program shows Found at index 2. Searching for Z9 leaves pos as -1, so it shows Not found. -1 can never be a real index, so it means not found", 420)},
        predict([CODES, "want = \"M2\"", "pos = -1", "for i in range(len(codes)):", "    if codes[i] == want:", "        pos = i", "print(pos)"],
                ["1", "2", "-1", "M2"],
                "M2 is the second code. Python counts from 0, so its index is 1."),
        {"type": "learn", "title": "Decide \"not found\" after the loop",
         "html": "<p>A common mistake is to print <code>Not found</code> inside the loop, every time an item does not match. Then the program says \"not found\" for each other item, even when the search item is there.</p><p>One item not matching does not mean the search item is missing. You only know that once <strong>every</strong> item has been checked, so the message goes <strong>after</strong> the loop.</p>",
         "remember": ["Give the <strong>position</strong> when the item is found.",
                      "Give a clear <strong>\"not found\"</strong> message when it is not.",
                      "Check <code>found</code> or <code>pos</code> after the loop, not inside it."],
         "code": ["pets = [\"cat\", \"dog\", \"hen\"]", "found = False", "for p in pets:", "    if p == \"dog\":", "        found = True", "if found:", "    print(\"Found\")", "else:", "    print(\"Not found\")"],
         "after": "<p>The program shows <code>Found</code> once. The <code>if</code> after the loop is not indented, so it runs once, at the end.</p>",
         "cheat": [{"code": "if pos == -1:\n    print(\"Not found\")", "say": "After the loop: give the not found message."}],
         "image": img("search-not-found-after", "Two outputs for a search for dog in cat, dog, hen. With the message inside the loop, the program shows Not found, Found, Not found, which is wrong. With the message after the loop, it shows Found once, which is right. One item not matching does not mean the item is missing", 430)},
        {"type": "learn", "title": "Search one list, read the other",
         "html": "<p>In Section 5 you met parallel arrays. A search gives you a position. Use that position to read the other list.</p>",
         "code": ["names = [\"Ana\", \"Ben\", \"Cy\"]", "pts = [14, 9, 21]", "who = \"Ben\"", "pos = -1", "for i in range(len(names)):", "    if names[i] == who:", "        pos = i", "if pos == -1:", "    print(who, \"not found\")", "else:", "    print(who, \"has\", pts[pos])"],
         "pseudo": ["IF Pos = -1", "  THEN", "    OUTPUT Who, \" not found\"", "  ELSE", "    OUTPUT Who, \" has \",", "           Pts[Pos]", "ENDIF"],
         "after": "<ul><li>The program shows <code>Ben has 9</code>.</li><li>The search finds Ben at index 1. <code>pts[1]</code> is Ben's score.</li></ul>",
         "cheat": [{"code": "pts[pos]", "say": "Use the found position to read the parallel list."}],
         "image": img("search-parallel", "Two parallel arrays: names holds Ana, Ben and Cy, and pts holds 14, 9 and 21. Step 1: search names for Ben and get pos = 1. Step 2: read pts[1], which is 9. The program shows Ben has 9", 430)},
        {"type": "learn", "title": "Count every match",
         "html": "<p>Sometimes the search item appears more than once. To find out how many times, keep a counter, as in Section 5.</p><p>A count must check <strong>every</strong> item, so a <code>for</code> loop is the right choice here. Do not stop early.</p>",
         "code": ["days = [\"Y\", \"N\", \"Y\", \"Y\", \"N\"]", "count = 0", "for d in days:", "    if d == \"Y\":", "        count = count + 1", "print(\"Present:\", count)"],
         "after": "<ul><li>The program shows <code>Present: 3</code>.</li><li>Each <code>\"Y\"</code> adds 1 to <code>count</code>.</li></ul>",
         "cheat": [{"code": "count = count + 1", "say": "Count every match: check every item."}],
         "image": img("search-count", "A register list Y, N, Y, Y, N. Each Y adds 1 to count, so count goes 1, 1, 2, 3, 3. The program shows Present: 3. A search for one item can stop early, but a count must check every item", 430)},
        quiz("A search loop has finished and pos is still -1. What does that mean?",
             ["The item is not in the list", "The item is the last one", "The item is the first one", "The list is empty"],
             "pos only changes when there is a match. If it is still -1 after the loop, nothing matched, so the item is not in the list."),
        tf("To print \"Not found\" correctly, test the flag after the loop has finished.", True,
           "Only after every item has been checked do you know the item is missing."),
        fill("Complete the program that shows Cy's score.",
             ["names = [\"Ana\", \"Ben\", \"Cy\"]", "pts = [14, 9, 21]", "pos = [[-1]]", "for i in range(len(names)):", "    if names[i] == \"Cy\":", "        pos = [[i]]", "print(pts[[[pos]]])"],
             ["0", "names", "Cy"],
             "pos starts at -1 for not found. A match keeps the index, 2. pts[2] is 21, so the program shows 21."),
        task("Spot the bug: too many messages",
             "<p>This program should show <code>Found</code> once. Instead it shows three lines. Run it, then fix it so the message is decided after the loop.</p>",
             ["pets = [\"cat\", \"dog\", \"hen\"]", "for p in pets:", "    if p == \"dog\":", "        print(\"Found\")", "    else:", "        print(\"Not found\")"],
             "Add found = False before the loop and set it to True on a match. Move the messages after the loop, not indented, and test found there.",
             ["pets = [\"cat\", \"dog\", \"hen\"]", "found = False", "for p in pets:", "    if p == \"dog\":", "        found = True", "if found:", "    print(\"Found\")", "else:", "    print(\"Not found\")"],
             checks=[has("Found"), lacks("Not found")]),
        task("Your turn: a find function",
             "<p>Write a function <code>find(items, x)</code> that returns the index of <code>x</code> in the list <code>items</code>, or <code>-1</code> if it is not there.</p><ul><li>If <code>x</code> is in the list more than once, return the <strong>first</strong> index.</li><li>Tip: <code>return i</code> inside the loop stops the function straight away.</li></ul><p>Submit calls your function with the lists in the table and checks what it returns.</p>",
             ["def find(items, x):", "    # search here", "    return -1", "", "print(find([\"a\", \"b\"], \"b\"))"],
             "Loop with for i in range(len(items)):. If items[i] == x, return i. After the loop (not indented under it), return -1.",
             ["def find(items, x):", "    for i in range(len(items)):", "        if items[i] == x:", "            return i", "    return -1", "", "print(find([\"a\", \"b\"], \"b\"))"],
             tests=[{"name": "Calls to find", "checks": [call("find", [["a", "b", "c"], "c"], 2, "find([\"a\", \"b\", \"c\"], \"c\") returns 2", "\"c\" is at index 2, so the function should return 2."),
                     call("find", [[5, 8, 2], 9], -1, "find([5, 8, 2], 9) returns -1", "9 is not in the list, so the function should return -1."),
                     call("find", [["x", "y", "x"], "x"], 0, "find([\"x\", \"y\", \"x\"], \"x\") returns 0", "\"x\" is first found at index 0. Return as soon as you find it.")]}]),
    ]}

# ---------------------------------------------------------------- Lesson 3
L3 = {
    "id": "trace-tables",
    "title": "Trace Tables",
    "summary": "Dry run a program by hand and record every value in a trace table, just like the exam asks.",
    "steps": [
        {"type": "learn", "title": "Dry run with a trace table",
         "html": "<p>Exam questions often give you some code and ask what it does. You cannot run it, so you work through it by hand.</p><!--term--><!--term-->",
         "terms": [{"word": "Dry run", "say": "Working through code by hand, line by line, without a computer."},
                   {"word": "Trace table", "say": "A table that records each variable's value as the code runs.", "eg": "n | total | OUTPUT", "mark": "total"}],
         "code": ["total = 0", "for n in [4, 6, 5]:", "    total = total + n", "print(total)"],
         "trace_table": {"columns": ["n", "total", "OUTPUT"], "rows": [["", "0", ""], ["4", "4", ""], ["6", "10", ""], ["5", "15", ""], ["", "", "15"]], "lines": [1, 3, 3, 3, 4]},
         "after": "<ul><li>Click <strong>Step through</strong> to watch each row appear as its line of code runs.</li><li>Each time round the loop, <code>n</code> takes the next value and <code>total</code> grows.</li><li>The OUTPUT column shows what <code>print</code> shows: 15.</li></ul>",
         "cheat": [{"code": "n | total | OUTPUT", "say": "A trace table: one column per variable, plus OUTPUT."}],
         "image": img("trace-table-parts", "A program that totals 4, 6 and 5, and its trace table. There is one column per variable, n and total, plus an OUTPUT column for what print shows. Each row is written when values change: total starts at 0, then n is 4 and total 4, n 6 and total 10, n 5 and total 15. The last row shows the output 15. An empty box means no change on that row", 500)},
        {"type": "learn", "title": "How to fill one in",
         "html": "<p>Follow the code one line at a time. Only write a value when it changes. A box left empty means \"no change\".</p>",
         "remember": ["A trace table has <strong>one column per variable plus OUTPUT</strong>.",
                      "Add a new row each time a value changes.",
                      "Write in OUTPUT only when the code prints."],
         "code": ["x = 1", "while x < 20:", "    x = x * 3", "print(x)"],
         "trace_table": {"columns": ["x", "OUTPUT"], "rows": [["1", ""], ["3", ""], ["9", ""], ["27", ""], ["", "27"]], "lines": [1, 3, 3, 3, 4]},
         "after": "<ul><li>When <code>x</code> is 9, the test <code>9 &lt; 20</code> is True, so the loop runs again and <code>x</code> becomes 27.</li><li>Then <code>27 &lt; 20</code> is False, so the loop ends and 27 is printed.</li></ul>",
         "cheat": [{"code": "while x < 20:", "say": "Dry run: at each test, work out True or False."}],
         "image": img("trace-dry-run", "A dry run of a while loop. x starts at 1 and is multiplied by 3 while it is under 20, so the trace table shows x as 1, 3, 9 and 27, then the output 27. The steps: read one line and do what it says; when a variable changes, write its new value; at a loop test, work out True or False; at a print, write it in OUTPUT", 470)},
        trace("Your first trace table",
              "Dry run this program. Type the missing values into the trace table, then click Check.",
              ["count = 0", "for n in [7, 2, 9, 4]:", "    if n > 5:", "        count = count + 1", "print(count)"],
              ["n", "count", "OUTPUT"],
              [["", "0", ""], ["7", "[[1]]", ""], ["2", "", ""], ["9", "[[2]]", ""], ["4", "", ""], ["", "", "[[2]]"]],
              [1, 4, 2, 4, 2, 5],
              "7 and 9 are more than 5, so count goes up to 1, then 2. 2 and 4 are not, so count does not change on their rows. The program prints 2."),
        quiz("What goes in the OUTPUT column of a trace table?",
             ["What the program prints", "The last value of every variable", "The line numbers", "Every value the loop checks"],
             "OUTPUT records only what the program prints (or OUTPUTs in pseudocode), at the moment it prints it."),
        tf("In a trace table, a box is left empty when that value does not change on that row.", True,
           "You only write a value when it changes. An empty box means it keeps the value above it."),
        trace("Trace a while loop",
              "Dry run this program and fill in every empty box.",
              ["n = 3", "total = 0", "while n > 0:", "    total = total + n", "    n = n - 1", "print(total)"],
              ["n", "total", "OUTPUT"],
              [["3", "0", ""], ["[[2]]", "[[3]]", ""], ["[[1]]", "[[5]]", ""], ["[[0]]", "[[6]]", ""], ["", "", "[[6]]"]],
              [2, 5, 5, 5, 6],
              "Each time round, total adds n, then n goes down by 1: total 3, 5, 6 and n 2, 1, 0. When n is 0 the test n > 0 is False, so the loop stops and 6 is printed.",
              pseudo=[f"N {AR} 3", f"Total {AR} 0", "WHILE N > 0 DO", f"  Total {AR} Total + N", f"  N {AR} N - 1", "ENDWHILE", "OUTPUT Total"]),
        predict(["x = 100", "while x > 10:", "    x = x // 2", "print(x)"],
                ["6", "12", "10", "25"],
                "x goes 100, 50, 25, 12, 6. At 12 the test 12 > 10 is still True, so it halves once more to 6. Then 6 > 10 is False and 6 is printed."),
        fill("Complete the program so its trace table shows total as 0, 2, 6 and 12.",
             ["total = 0", "for n in [2, 4, 6]:", "    total = [[total]] [[+]] n", "print(total)"],
             ["n", "*", "-"],
             "Each value is added to the running total: 0 + 2 = 2, 2 + 4 = 6, 6 + 6 = 12."),
        task("Spot the bug: lines in the wrong order",
             "<p>This program should add up 4 + 3 + 2 + 1 and show <code>Total: 10</code>. It shows <code>Total: 6</code>. Dry run it in a trace table to see where it goes wrong, then fix it.</p>",
             ["n = 4", "total = 0", "while n > 0:", "    n = n - 1", "    total = total + n", "print(\"Total:\", total)"],
             "In your trace table, the first value added to total is 3, not 4. Which line should come first inside the loop?",
             ["n = 4", "total = 0", "while n > 0:", "    total = total + n", "    n = n - 1", "print(\"Total:\", total)"],
             checks=[has("Total 10")],
             image=img("trace-find-error", "Two trace tables for a program that should total 4, 3, 2 and 1. What should happen: total goes 4, 7, 9, 10. What the code does: n goes down first, so total goes 3, 5, 6, 6. The first row already differs, which shows the bug: the lines are in the wrong order. Method: use small data, fill in the rows one line at a time, and look for the first row that differs", 460)),
        task("Your turn: halve it",
             "<p>Write a program that starts with <code>x = 100</code>. While <code>x</code> is 5 or more, it should print <code>x</code> and then halve it with <code>//</code>.</p><p>Dry run it first: what numbers will it print? Then run it and compare.</p>",
             ["x = 100", "# while loop here", ""],
             "Use while x >= 5:. Inside, print(x) first, then x = x // 2.",
             ["x = 100", "while x >= 5:", "    print(x)", "    x = x // 2"],
             checks=[has("100"), has("50"), has("25"), has("12"), has("6"), lacks("3"),
                     code_has(r"//", "Halves x with //", "Use x = x // 2 to halve x as a whole number.")]),
    ]}

# ---------------------------------------------------------------- Lesson 4
SWAP_PSEUDO = [f"Temp {AR} Nums[I]", f"Nums[I] {AR} Nums[I + 1]", f"Nums[I + 1] {AR} Temp"]
L4 = {
    "id": "swaps-and-passes",
    "title": "Swaps and One Pass",
    "summary": "Swap two values safely with a temp variable, compare neighbours, and see one pass move the largest value to the end.",
    "steps": [
        {"type": "learn", "title": "Swapping two values",
         "html": "<p>Sorting means putting things in order, and that needs lots of swaps.</p><!--term--><p>Imagine a cup of juice and a cup of milk. To swap them you need a third, empty cup. Code is the same.</p><!--term-->",
         "terms": [{"word": "Swap", "say": "Two items change places.", "eg": "a, b: 5, 9 becomes 9, 5", "mark": "9, 5"},
                   {"word": "Temp variable", "say": "Holds one value safely during a swap.", "eg": "temp = a", "mark": "temp"}],
         "code": ["a = 5", "b = 9", "temp = a", "a = b", "b = temp", "print(a, b)"],
         "pseudo": [f"Temp {AR} A", f"A {AR} B", f"B {AR} Temp"],
         "after": "<ul><li>The program shows <code>9 5</code>.</li><li><code>temp</code> keeps the 5 while <code>a</code> is overwritten.</li><li>Python also has a shortcut, <code>a, b = b, a</code>. Exam answers use the temp variable, so learn that way.</li></ul>",
         "cheat": [{"code": "temp = a\na = b\nb = temp", "say": "Swap two values with a temp variable."}],
         "image": img("swap-cups", "Swapping two variables with a third one. a is 5 and b is 9. temp = a copies 5 into temp. a = b puts 9 into a. b = temp puts 5 into b. Now a is 9 and b is 5. Without temp, a = b wipes out the 5 and both end up as 9", 470)},
        predict(["a = 5", "b = 9", "a = b", "b = a", "print(a, b)"],
                ["9 9", "9 5", "5 9", "5 5"],
                "a = b puts 9 into a, and the 5 is lost. Then b = a copies that 9 back into b. Both are 9. This is why a swap needs a temp variable."),
        {"type": "learn", "title": "Compare two neighbours",
         "html": "<p>A bubble sort looks at two items next to each other. If they are in the wrong order, it swaps them. For smallest first, the wrong order is when the left one is bigger.</p>",
         "code": ["nums = [8, 3]", "if nums[0] > nums[1]:", "    temp = nums[0]", "    nums[0] = nums[1]", "    nums[1] = temp", "print(nums)"],
         "pseudo": ["IF Nums[1] > Nums[2]", "  THEN", f"    Temp {AR} Nums[1]", f"    Nums[1] {AR} Nums[2]", f"    Nums[2] {AR} Temp", "ENDIF"],
         "after": "<ul><li>The program shows <code>[3, 8]</code>.</li><li>8 is bigger than 3, so they swap and the bigger one moves right.</li></ul>",
         "cheat": [{"code": "if nums[0] > nums[1]:", "say": "Wrong order? Then swap the two neighbours."}],
         "image": img("sort-neighbours", "Two neighbouring elements, nums[0] = 8 and nums[1] = 3. The test asks: is nums[0] greater than nums[1]? 8 > 3 is true, so they are swapped. Now the list is 3, 8 and the bigger one has moved to the right", 460)},
        {"type": "learn", "title": "One pass through the list",
         "html": "<p>Now compare every pair of neighbours, from left to right: items 0 and 1, then 1 and 2, then 2 and 3.</p><!--term--><p>A list of 4 items has 3 pairs, so <code>i</code> goes up to <code>len(nums) - 2</code>. That is why the loop uses <code>range(len(nums) - 1)</code>.</p>",
         "terms": [{"word": "Pass", "say": "One trip through the list, comparing each pair.", "eg": "for i in range(len(nums) - 1):", "mark": "len(nums) - 1"}],
         "remember": ["A swap needs a <strong>temp</strong> variable, or one value is lost.",
                      "After one pass, the <strong>largest</strong> item is at the end."],
         "code": ["nums = [5, 1, 4, 2]", "for i in range(len(nums) - 1):", "    if nums[i] > nums[i + 1]:", "        temp = nums[i]", "        nums[i] = nums[i + 1]", "        nums[i + 1] = temp", "print(nums)"],
         "pseudo": ["FOR I " + AR + " 1 TO 3", "  IF Nums[I] > Nums[I + 1]", "    THEN"] + ["      " + l for l in SWAP_PSEUDO] + ["  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>[1, 4, 2, 5]</code>.</li><li>5 is swapped at every step, so it \"bubbles\" all the way to the end.</li><li>The list is not sorted yet: 4 and 2 are still the wrong way round.</li></ul>",
         "cheat": [{"code": "for i in range(len(nums) - 1):", "say": "One pass: compare each pair of neighbours."}],
         "image": img("sort-one-pass", "One pass of a bubble sort on 5, 1, 4, 2. i = 0 compares 5 and 1 and swaps. i = 1 compares 5 and 4 and swaps. i = 2 compares 5 and 2 and swaps. After the pass the list is 1, 4, 2, 5 and the largest value, 5, is in its place at the end. 4 items need 3 comparisons", 480)},
        trace("Trace one pass",
              "Dry run one pass on [6, 2, 5]. Fill in the empty boxes. The nums column shows the whole list after each swap.",
              ["nums = [6, 2, 5]", "for i in range(len(nums) - 1):", "    if nums[i] > nums[i + 1]:", "        temp = nums[i]", "        nums[i] = nums[i + 1]", "        nums[i + 1] = temp", "print(nums)"],
              ["i", "temp", "nums", "OUTPUT"],
              [["", "", "[6, 2, 5]", ""], ["0", "[[6]]", "[[[2, 6, 5]]]", ""], ["[[1]]", "", "[[[2, 5, 6]]]", ""], ["", "", "", "[[[2, 5, 6]]]"]],
              [1, 6, 6, 7],
              "When i is 0, 6 > 2, so temp holds 6 and the list becomes [2, 6, 5]. When i is 1, 6 > 5, so they swap and the list becomes [2, 5, 6]. temp is 6 again, so its box stays empty.",
              pseudo=["FOR I " + AR + " 1 TO 2", "  IF Nums[I] > Nums[I + 1]", "    THEN"] + ["      " + l for l in SWAP_PSEUDO] + ["  ENDIF", "NEXT I"]),
        quiz("After one pass of a bubble sort (smallest first), where is the largest value?",
             ["At the end of the list", "At the start of the list", "In the middle of the list", "It could be anywhere"],
             "The largest value wins every comparison it is in, so it is swapped right at every step until it reaches the end."),
        tf("In exam pseudocode, a swap uses a temporary variable.", True,
           "Temp ← A, A ← B, B ← Temp. Without Temp one of the values would be lost."),
        fill("Complete the swap of nums[0] and nums[1].",
             ["nums = [9, 4]", "if nums[0] > nums[1]:", "    [[temp]] = nums[0]", "    nums[0] = [[nums[1]]]", "    nums[1] = [[temp]]", "print(nums)"],
             ["nums[0]", "9", "swap"],
             "temp keeps 9. nums[0] gets nums[1], which is 4. Then nums[1] gets temp, 9. The program shows [4, 9]."),
        task("Spot the bug: the lost value",
             "<p>This program should swap the two numbers and show <code>[4, 7]</code>. It shows <code>[4, 4]</code>. Find the bug and fix it.</p>",
             ["nums = [7, 4]", "if nums[0] > nums[1]:", "    nums[0] = nums[1]", "    nums[1] = nums[0]", "print(nums)"],
             "The 7 is overwritten before it is saved. Keep it in a temp variable first.",
             ["nums = [7, 4]", "if nums[0] > nums[1]:", "    temp = nums[0]", "    nums[0] = nums[1]", "    nums[1] = temp", "print(nums)"],
             checks=[has("[4, 7]"), lacks("[4, 4]")]),
        task("Your turn: one pass of heights",
             "<p>A PE teacher has the heights of four students, in cm. Write <strong>one pass</strong> of a bubble sort (smallest first) on the list <code>heights</code>, then print the list.</p><p>Dry run it first. After one pass, the tallest should be at the end.</p>",
             ["heights = [150, 142, 161, 138]", "# one pass here", "print(heights)"],
             "Use for i in range(len(heights) - 1):. Compare heights[i] with heights[i + 1] and swap them with a temp variable if the left one is bigger.",
             ["heights = [150, 142, 161, 138]", "for i in range(len(heights) - 1):", "    a = heights[i]", "    b = heights[i + 1]", "    if a > b:", "        temp = heights[i]", "        heights[i] = b", "        heights[i + 1] = temp", "print(heights)"],
             checks=[has("[142, 150, 138, 161]"), code_has(r"temp", "Swaps with a temp variable", "Swap with a temp variable, as in the lesson."),
                     code_lacks(r"sort", "Does not use Python's sort", "Write the pass yourself, without sort() or sorted().")]),
    ]}

# ---------------------------------------------------------------- Lesson 5
BUBBLE = ["nums = [5, 1, 4, 2]", "n = len(nums)", "for p in range(n - 1):", "    for i in range(n - 1):", "        if nums[i] > nums[i + 1]:", "            temp = nums[i]", "            nums[i] = nums[i + 1]", "            nums[i + 1] = temp", "print(nums)"]
FLAG_SORT = ["nums = [2, 1, 3, 4]", "swapped = True", "passes = 0", "while swapped:", "    swapped = False", "    passes = passes + 1", "    for i in range(len(nums) - 1):", "        if nums[i] > nums[i + 1]:", "            temp = nums[i]", "            nums[i] = nums[i + 1]", "            nums[i + 1] = temp", "            swapped = True", "print(nums, passes)"]
FLAG_PSEUDO = ["REPEAT", f"  Swapped {AR} FALSE", "  FOR I " + AR + " 1 TO 3", "    IF Nums[I] > Nums[I + 1]", "      THEN"] + ["        " + l for l in SWAP_PSEUDO] + [f"        Swapped {AR} TRUE", "    ENDIF", "  NEXT I", "UNTIL NOT Swapped"]
L5 = {
    "id": "bubble-sort",
    "title": "Bubble Sort",
    "summary": "Repeat passes until the list is in order. Stop early with a swapped flag, and sort in ascending or descending order.",
    "steps": [
        {"type": "learn", "title": "Pass after pass",
         "html": "<!--term--><p>Each pass puts one more item in its place at the end. So a list of 4 items needs at most 3 passes. Put the pass inside another loop.</p>",
         "terms": [{"word": "Bubble sort", "say": "Sorts a list by comparing neighbours and swapping them if they are in the wrong order.", "eg": "if nums[i] > nums[i + 1]:", "mark": "nums[i] > nums[i + 1]"}],
         "code": BUBBLE,
         "after": "<ul><li>The program shows <code>[1, 2, 4, 5]</code>.</li><li>The outer loop counts the passes. The inner loop is the pass from Lesson 4.</li><li>The swap lines are inside both loops, so they have 12 spaces in front.</li></ul>",
         "cheat": [{"code": "for p in range(n - 1):\n    for i in range(n - 1):", "say": "Bubble sort: a pass inside a loop of passes."}],
         "image": img("sort-all-passes", "A bubble sort of 5, 1, 4, 2 pass by pass. After pass 1 the list is 1, 4, 2, 5 with 5 in place. After pass 2 it is 1, 2, 4, 5 with 4 and 5 in place. After pass 3 every item is in place. Each pass puts one more item in place, so 4 items need at most 3 passes", 480)},
        predict(["fruit = [\"pear\", \"fig\", \"kiwi\"]", "n = len(fruit)", "for p in range(n - 1):", "    for i in range(n - 1):", "        a = fruit[i]", "        b = fruit[i + 1]", "        if a > b:", "            fruit[i] = b", "            fruit[i + 1] = a", "print(fruit)"],
                ["['fig', 'kiwi', 'pear']", "['pear', 'kiwi', 'fig']", "['fig', 'pear', 'kiwi']", "['kiwi', 'fig', 'pear']"],
                "Strings compare in alphabetical order, so > means \"comes later in the alphabet\". The sort puts fig, kiwi, pear in A to Z order. Here a and b keep the two values, so they do the job of temp."),
        {"type": "learn", "title": "Stop early: the swapped flag",
         "html": "<p>If a pass makes no swaps at all, the list must already be in order. There is no point doing more passes.</p><!--term--><p>The pseudocode uses <code>REPEAT ... UNTIL</code>. Python has no REPEAT, so it uses <code>while swapped:</code> with the flag set to <code>True</code> first, so that the first pass always runs.</p>",
         "terms": [{"word": "Swapped flag", "say": "Stays False if a pass makes no swaps, so the sort can stop.", "eg": "swapped = False", "mark": "swapped"}],
         "code": FLAG_SORT,
         "pseudo": FLAG_PSEUDO,
         "after": "<ul><li>The program shows <code>[1, 2, 3, 4] 2</code>.</li><li>Pass 1 swaps 2 and 1. Pass 2 makes no swaps, so <code>swapped</code> stays False and the loop ends.</li><li>Without the flag, the sort would do 3 passes.</li></ul>",
         "cheat": [{"code": "while swapped:\n    swapped = False", "say": "Repeat passes until one makes no swaps."},
                   {"code": "swapped = True", "say": "Inside the swap: remember that something moved."}],
         "image": img("sort-swapped-flag", "The list 2, 1, 3, 4 is sorted with a swapped flag. Pass 1 makes 1 swap, so swapped is True and another pass runs. Pass 2 makes no swaps, so swapped stays False and the loop stops. A pass with no swaps means the list is sorted, so the sort stops after 2 passes, not 3", 460)},
        {"type": "learn", "title": "Ascending and descending",
         "html": "<!--term--><p>The comparison decides the order. <code>&gt;</code> moves big values right, so the list ends smallest first. <code>&lt;</code> moves small values right, so it ends largest first.</p>",
         "terms": [{"word": "Ascending / Descending", "say": "Smallest to largest / largest to smallest.", "eg": "if nums[i] < nums[i + 1]:", "mark": "<"}],
         "remember": ["Bubble sort repeats passes <strong>until a pass makes no swaps</strong>.",
                      "Change <code>&gt;</code> to <code>&lt;</code> for descending order."],
         "code": ["nums = [3, 9, 1, 6]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(len(nums) - 1):", "        if nums[i] < nums[i + 1]:", "            temp = nums[i]", "            nums[i] = nums[i + 1]", "            nums[i + 1] = temp", "            swapped = True", "print(nums)"],
         "after": "<ul><li>The program shows <code>[9, 6, 3, 1]</code>: descending order.</li><li>Only one character changed from the ascending sort.</li></ul>",
         "cheat": [{"code": "if nums[i] < nums[i + 1]:", "say": "Use < for descending order (largest first)."}],
         "image": img("sort-asc-desc", "Two results side by side. With the test nums[i] > nums[i + 1], the list ends in ascending order 1, 3, 6, 9: smallest first. With nums[i] < nums[i + 1], it ends in descending order 9, 6, 3, 1: largest first. Changing > to < turns the sort round", 460)},
        quiz("Which test sorts a list into descending order (largest first)?",
             ["if nums[i] < nums[i + 1]:", "if nums[i] > nums[i + 1]:", "if nums[i] == nums[i + 1]:", "if nums[i] < nums[i - 1]:"],
             "Swap when the left value is smaller, so the small values move to the right and the largest ends up first."),
        tf("A bubble sort can stop as soon as one pass makes no swaps.", True,
           "No swaps means every pair is already in order, so the whole list is sorted."),
        trace("Trace the swapped flag",
              "Dry run this sort of [3, 1, 2]. Fill in the empty boxes.",
              ["nums = [3, 1, 2]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(len(nums) - 1):", "        if nums[i] > nums[i + 1]:", "            t = nums[i]", "            nums[i] = nums[i + 1]", "            nums[i + 1] = t", "            swapped = True", "print(nums)"],
              ["swapped", "i", "nums", "OUTPUT"],
              [["True", "", "[3, 1, 2]", ""], ["False", "", "", ""], ["[[True]]", "0", "[[[1, 3, 2]]]", ""], ["", "[[1]]", "[[[1, 2, 3]]]", ""],
               ["[[False]]", "", "", ""], ["", "0", "", ""], ["", "1", "", ""], ["", "", "", "[[[1, 2, 3]]]"]],
              [2, 4, 10, 9, 4, 5, 5, 11],
              "Pass 1 swaps twice, so swapped becomes True and the list ends as [1, 2, 3]. Pass 2 sets swapped to False and makes no swaps, so it stays False and the while loop stops.",
              pseudo=FLAG_PSEUDO[:2] + ["  FOR I " + AR + " 1 TO 2"] + FLAG_PSEUDO[3:]),
        fill("Complete the bubble sort with a swapped flag.",
             ["nums = [4, 2, 3]", "swapped = [[True]]", "while swapped:", "    swapped = [[False]]", "    for i in range(2):", "        if nums[i] > nums[i + 1]:", "            t = nums[i]", "            nums[i] = nums[i + 1]", "            nums[i + 1] = t", "            swapped = [[True]]", "print(nums)"],
             ["None", "0", "nums"],
             "swapped starts as True so the first pass runs. Each pass sets it to False, and any swap sets it back to True. The program shows [2, 3, 4]."),
        task("Spot the bug: one step too far",
             "<p>This bubble sort should show <code>[1, 2, 5, 8]</code>. It crashes with an <code>IndexError</code>. Find the bug and fix it.</p>",
             ["nums = [8, 2, 5, 1]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(len(nums)):", "        if nums[i] > nums[i + 1]:", "            t = nums[i]", "            nums[i] = nums[i + 1]", "            nums[i + 1] = t", "            swapped = True", "print(nums)"],
             "When i is the last index, nums[i + 1] is past the end of the list. 4 items have only 3 pairs.",
             ["nums = [8, 2, 5, 1]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(len(nums) - 1):", "        if nums[i] > nums[i + 1]:", "            t = nums[i]", "            nums[i] = nums[i + 1]", "            nums[i + 1] = t", "            swapped = True", "print(nums)"],
             checks=[has("[1, 2, 5, 8]")]),
        task("Your turn: high scores first",
             "<p>Sort the list <code>scores</code> into <strong>descending</strong> order (highest first) with a bubble sort and a swapped flag. Then print the list.</p><p>Do not use Python's <code>sort()</code> or <code>sorted()</code>: write the bubble sort yourself.</p>",
             ["scores = [56, 91, 73, 88]", "# bubble sort, highest first", "print(scores)"],
             "Copy the pattern from the lesson: swapped = True, while swapped:, swapped = False, then a pass with for i in range(len(scores) - 1):. Use < so the highest comes first. Tip: n = len(scores) keeps the lines short.",
             ["scores = [56, 91, 73, 88]", "n = len(scores)", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(n - 1):", "        a = scores[i]", "        b = scores[i + 1]", "        if a < b:", "            scores[i] = b", "            scores[i + 1] = a", "            swapped = True", "print(scores)"],
             checks=[has("[91, 88, 73, 56]"), code_has(r"swapped", "Uses a swapped flag", "Use a swapped flag, as in the lesson."),
                     code_lacks(r"sort", "Does not use Python's sort", "Write the bubble sort yourself, without sort() or sorted().")]),
    ]}

# ---------------------------------------------------------------- Lesson 6
IDS = "ids = [40, 17, 52, 8]"
SEARCH_W = [IDS, "want = 52", "found = False", "i = 0", "while not found and i < 4:", "    if ids[i] == want:", "        found = True", "    else:", "        i = i + 1", "print(found, i)"]
SEARCH_W_PSEUDO = [f"Found {AR} FALSE", f"I {AR} 1", "WHILE Found = FALSE AND", "      I <= 4 DO", "  IF Ids[I] = Want", "    THEN", f"      Found {AR} TRUE", "    ELSE", f"      I {AR} I + 1", "  ENDIF", "ENDWHILE"]
L6 = {
    "id": "trace-search-and-sort",
    "title": "Trace Search and Sort",
    "summary": "Dry run a linear search and a bubble sort in trace tables, and use a dry run to find the error in an algorithm.",
    "steps": [
        {"type": "learn", "title": "Trace a linear search",
         "html": "<p>Exam questions often ask you to trace a search. This version leaves <code>i</code> on the position where the item was found, so the program can print it.</p>",
         "code": SEARCH_W,
         "pseudo": SEARCH_W_PSEUDO,
         "trace_table": {"columns": ["i", "found", "OUTPUT"], "rows": [["0", "False", ""], ["1", "", ""], ["2", "", ""], ["", "True", ""], ["", "", "True 2"]], "lines": [4, 9, 9, 7, 10]},
         "after": "<ul><li>Click <strong>Step through</strong> to follow the search.</li><li><code>i</code> only goes up when there is no match, so it stops at 2, where 52 is.</li><li>The program shows <code>True 2</code>.</li></ul>",
         "cheat": [{"code": "else:\n    i = i + 1", "say": "Move on only when there is no match, so i ends on the position."}]},
        trace("Trace a search that fails",
              "The same search, now looking for 9, which is not in the list. Fill in the empty boxes.",
              [IDS, "want = 9", "found = False", "i = 0", "while not found and i < 4:", "    if ids[i] == want:", "        found = True", "    else:", "        i = i + 1", "print(found, i)"],
              ["i", "found", "OUTPUT"],
              [["0", "False", ""], ["[[1]]", "", ""], ["[[2]]", "", ""], ["[[3]]", "", ""], ["[[4]]", "", ""], ["", "", "[[False 4]]"]],
              [4, 9, 9, 9, 9, 10],
              "9 never matches, so i goes up every time: 1, 2, 3, 4. When i is 4 the test i < 4 is False and the loop stops. found is still False, so the program shows False 4.",
              pseudo=SEARCH_W_PSEUDO),
        predict([IDS, "want = 17", "found = False", "i = 0", "while not found and i < 4:", "    if ids[i] == want:", "        found = True", "    else:", "        i = i + 1", "print(found, i)"],
                ["True 1", "True 2", "False 4", "True 17"],
                "17 is the second item. i is 0 for 40, goes up to 1, and then 17 matches. i stays 1, so the program shows True 1."),
        {"type": "learn", "title": "Find the error with a dry run",
         "html": "<p>Exam questions also give you code with a mistake in it. A dry run is the best way to find it:</p><ol><li>Choose <strong>small data</strong> where you know the right answer.</li><li>Fill in the trace table one line at a time.</li><li>Compare each row with what <strong>should</strong> happen. The first row that is different points to the bug.</li></ol>",
         "remember": ["To find an error, <strong>dry run</strong> with small data.",
                      "Compare each row with what should happen.",
                      "The first row that is different points to the bug."],
         "code": ["n = 4", "total = 0", "while n > 0:", "    n = n - 1", "    total = total + n", "print(total)"],
         "trace_table": {"columns": ["n", "total", "OUTPUT"], "rows": [["4", "0", ""], ["3", "3", ""], ["2", "5", ""], ["1", "6", ""], ["0", "6", ""], ["", "", "6"]], "lines": [2, 5, 5, 5, 5, 6]},
         "after": "<ul><li>This code should add 4 + 3 + 2 + 1, which is 10.</li><li>The first row in the loop already adds 3, not 4. <code>n</code> goes down before it is added, so the two lines are in the wrong order.</li></ul>",
         "cheat": [{"code": "dry run + small data", "say": "Find an error: the first wrong row points to the bug."}],
         "image": img("trace-find-error", "Two trace tables for a program that should total 4, 3, 2 and 1. What should happen: total goes 4, 7, 9, 10. What the code does: n goes down first, so total goes 3, 5, 6, 6. The first row already differs, which shows the bug: the lines are in the wrong order. Method: use small data, fill in the rows one line at a time, and look for the first row that differs", 460)},
        trace("Trace a bubble sort",
              "Dry run this bubble sort of [4, 3, 1]. It always does 2 passes. Fill in the empty boxes.",
              ["nums = [4, 3, 1]", "for p in range(2):", "    for i in range(2):", "        a = nums[i]", "        b = nums[i + 1]", "        if a > b:", "            nums[i] = b", "            nums[i + 1] = a", "print(nums)"],
              ["p", "i", "nums", "OUTPUT"],
              [["0", "0", "[[[3, 4, 1]]]", ""], ["", "1", "[[[3, 1, 4]]]", ""], ["1", "0", "[[[1, 3, 4]]]", ""], ["", "[[1]]", "", ""], ["", "", "", "[[[1, 3, 4]]]"]],
              [8, 8, 8, 3, 9],
              "Pass 1 (p is 0): 4 > 3 swaps to [3, 4, 1], then 4 > 1 swaps to [3, 1, 4]. Pass 2 (p is 1): 3 > 1 swaps to [1, 3, 4], then 3 > 4 is False, so no swap. The program shows [1, 3, 4]."),
        quiz("This search should show True, because 7 is in the list. It shows False. Which line is wrong?",
             ["found = False inside the else", "found = False before the loop", "if n == 7:", "print(found)"],
             "Dry run it: found becomes True at 7, then the else sets it back to False at 2. A found flag must never be set back to False inside the loop.",
             code=["nums = [3, 7, 2]", "found = False", "for n in nums:", "    if n == 7:", "        found = True", "    else:", "        found = False", "print(found)"]),
        fill("Complete the search so that i ends on the position of 52.",
             [IDS, "found = False", "i = 0", "while not found and i < 4:", "    if ids[i] == 52:", "        found = [[True]]", "    [[else]]:", "        i = i + 1", "print(i)"],
             ["False", "elif", "52"],
             "found becomes True on a match. i only goes up in the else, so it stays on the match. The program shows 2."),
        task("Spot the bug: past the end",
             "<p>This search looks for 9, which is not in the list. It should show <code>Not found</code>, but it crashes with an <code>IndexError</code>. Dry run it to find out why, then fix it.</p>",
             [IDS, "found = False", "i = 0", "while not found and i <= 4:", "    if ids[i] == 9:", "        found = True", "    i = i + 1", "if found:", "    print(\"Found\")", "else:", "    print(\"Not found\")"],
             "The list has 4 items, with indexes 0 to 3. In your trace table, what is i on the last time round? Python indexes stop at len - 1.",
             [IDS, "found = False", "i = 0", "while not found and i < 4:", "    if ids[i] == 9:", "        found = True", "    i = i + 1", "if found:", "    print(\"Found\")", "else:", "    print(\"Not found\")"],
             checks=[has("Not found")]),
    ]}

# ---------------------------------------------------------------- Lesson 7
SWAP_FN = ["def swap(lst, i):", "    t = lst[i]", "    lst[i] = lst[i + 1]", "    lst[i + 1] = t"]
PROJECT = [
    "players = [\"Asha\", \"Ben\", \"Cleo\",", "           \"Dev\"]", "points = []", "",
    *SWAP_FN, "",
    "for p in players:", "    ask = \"Points for \" + p + \": \"", "    n = int(input(ask))", "    while n < 0 or n > 50:",
    "        print(\"Enter 0 to 50\")", "        n = int(input(ask))", "    points.append(n)", "",
    "size = len(points)", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(size - 1):",
    "        a = points[i]", "        b = points[i + 1]", "        if a < b:", "            swap(points, i)", "            swap(players, i)", "            swapped = True", "",
    "for i in range(len(players)):", "    p = players[i]", "    print(i + 1, p, points[i])", "",
    "who = input(\"Search: \")", "pos = -1", "for i in range(len(players)):", "    if players[i] == who:", "        pos = i",
    "if pos == -1:", "    print(who, \"not found\")", "else:", "    print(who, \"is rank\", pos + 1)"]
PLAN_ALT = "A structure diagram for the sports leaderboard. It splits into four parts: input the points for each player and check they are 0 to 50; sort high to low, swapping both lists; show each rank, name and points; and search for a player to show their rank. Names and points are parallel arrays, so both lists are swapped together"

L7 = {
    "id": "search-sort-quiz-and-project",
    "title": "Section 6 Quiz and Project",
    "summary": "Check what you know about linear search, bubble sort and trace tables. Then build the sports leaderboard.",
    "steps": [
        {"type": "learn", "title": "Section 6 review",
         "html": "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer some quiz questions.</li><li>Fill in a trace table and some gaps.</li><li>See how the leaderboard fits together.</li><li>Find a bug.</li><li>Build the section project: the sports leaderboard.</li></ol><p>If you get stuck, go back to the lesson and read it again.</p>",
         "cheat": [{"code": "search  sort  trace", "say": "Linear search, bubble sort and trace tables."}]},
        quiz("A linear search is looking for an item that is not in a list of 20 items. How many items does it check?",
             ["20", "1", "10", "19"],
             "It has to check every item before it can say \"not found\", so it checks all 20."),
        tf("After the first pass of a bubble sort (smallest first), the smallest value is always at the start.", False,
           "One pass moves the largest value to the end. The smallest value only moves one place left per pass, so it can take several passes to reach the start."),
        predict(["names = [\"Ivy\", \"Max\", \"Leo\"]", "pos = -1", "for i in range(len(names)):", "    if names[i] == \"Leo\":", "        pos = i", "print(pos + 1)"],
                ["3", "2", "-1", "0"],
                "Leo is at index 2. The program adds 1, the way a rank or a pseudocode position counts from 1, so it shows 3."),
        quiz("Why does a bubble sort with a swapped flag start with swapped = True in Python?",
             ["So the while loop runs the first pass", "So the list is sorted already", "So no swaps happen", "So the loop never ends"],
             "while swapped: only runs while swapped is True. Starting with True makes sure the first pass happens. Pseudocode's REPEAT always runs once, so it does not need this."),
        trace("Trace a count and a search",
              "Dry run this program. Fill in the empty boxes.",
              ["temps = [18, 23, 21]", "hot = 0", "big = 0", "for i in range(3):", "    if temps[i] > 20:", "        hot = hot + 1", "        big = i", "print(hot, big)"],
              ["i", "hot", "big", "OUTPUT"],
              [["", "0", "0", ""], ["0", "", "", ""], ["1", "[[1]]", "[[1]]", ""], ["[[2]]", "[[2]]", "[[2]]", ""], ["", "", "", "[[2 2]]"]],
              [3, 4, 7, 7, 8],
              "18 is not over 20, so nothing changes when i is 0. 23 and 21 are, so hot goes to 1 then 2, and big keeps the last index that matched, 2. The program shows 2 2."),
        fill("Complete the program that ranks the scores high to low.",
             ["s = [12, 30, 21]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(2):", "        if s[i] [[<]] s[i + 1]:", "            t = s[i]", "            s[i] = s[i + 1]", "            s[i + 1] = [[t]]", "            swapped = True", "print(s)"],
             [">", "s[i]", "False"],
             "< swaps when the left score is smaller, so the high scores move to the front. s[i + 1] gets the saved value t. The program shows [30, 21, 12]."),
        {"type": "learn", "title": "How the leaderboard fits together",
         "html": "<p>The leaderboard has two parallel arrays: <code>players</code> and <code>points</code>. When the sort swaps two points, it must swap the two names too, or they no longer line up.</p><p>A small procedure, <code>swap(lst, i)</code>, swaps items <code>i</code> and <code>i + 1</code> of any list. Call it once for each list. A procedure can change the list it is given.</p>",
         "remember": ["Plan first: <strong>input, validate, sort, search, output</strong>.",
                      "Swap both parallel arrays together when you sort.",
                      "Test with normal, boundary and abnormal data."],
         "code": SWAP_FN + ["", "names = [\"Bo\", \"Ana\"]", "pts = [12, 30]", "swap(pts, 0)", "swap(names, 0)", "print(names, pts)"],
         "pseudo": ["PROCEDURE Swap(I : INTEGER)", f"  Temp {AR} Pts[I]", f"  Pts[I] {AR} Pts[I + 1]", f"  Pts[I + 1] {AR} Temp", f"  TempN {AR} Names[I]", f"  Names[I] {AR} Names[I + 1]", f"  Names[I + 1] {AR} TempN", "ENDPROCEDURE"],
         "after": "<ul><li>The program shows <code>['Ana', 'Bo'] [30, 12]</code>. Ana is still matched with 30.</li><li>In exam pseudocode the arrays are usually global, so the procedure swaps both of them itself.</li></ul>",
         "cheat": [{"code": "swap(points, i)\nswap(players, i)", "say": "Sorting parallel arrays: swap both lists."}],
         "image": img("leaderboard-plan", PLAN_ALT, 470)},
        task("Spot the bug: names out of step",
             "<p>This program should rank the players by points: <code>Bo 30</code>, then <code>Cal 21</code>, then <code>Ana 12</code>. The points are sorted, but the names in <code>team</code> are not. Fix it so each name stays with its points.</p>",
             ["team = [\"Ana\", \"Bo\", \"Cal\"]", "pts = [12, 30, 21]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(2):", "        if pts[i] < pts[i + 1]:", "            t = pts[i]", "            pts[i] = pts[i + 1]", "            pts[i + 1] = t", "            swapped = True", "for i in range(3):", "    print(team[i], pts[i])"],
             "When two points swap, the two names at the same indexes must swap too. Add a second swap with a temp variable for team.",
             ["team = [\"Ana\", \"Bo\", \"Cal\"]", "pts = [12, 30, 21]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(2):", "        if pts[i] < pts[i + 1]:", "            t = pts[i]", "            pts[i] = pts[i + 1]", "            pts[i + 1] = t", "            t = team[i]", "            team[i] = team[i + 1]", "            team[i + 1] = t", "            swapped = True", "for i in range(3):", "    print(team[i], pts[i])"],
             checks=[has("Bo 30"), has("Cal 21"), has("Ana 12")]),
        task("Project: the sports leaderboard",
             "<p>Build the leaderboard for a four-player game. The <code>players</code> list is in the code.</p><ul><li>For each player, ask for their points with the prompt <code>Points for Asha: </code> (using the player's name) and store them in a list called <code>points</code>.</li><li>If the points are below 0 or above 50, show <code>Enter 0 to 50</code> and ask again.</li><li>Sort <strong>both</strong> lists with a bubble sort, highest points first. Do not use <code>sort()</code> or <code>sorted()</code>.</li><li>Show each rank, name and points, for example <code>1 Cleo 42</code>.</li><li>Ask <code>Search: </code> for a name. Show <code>Dev is rank 3</code>, or <code>Zed not found</code> if the name is not there.</li></ul><p>Submit runs four tests. Read the table to see which kind of test data each one uses.</p><p><strong>Extra challenge:</strong> also show how many points the searched player is behind the leader.</p>",
             ["players = [\"Asha\", \"Ben\", \"Cleo\",", "           \"Dev\"]", "points = []", "# swap procedure", "# Ask for points (0 to 50)", "# Bubble sort, highest first", "# Show the ranks", "# Search for a player", ""],
             "Work in order: write swap(lst, i), then the input loop with its while check, then the bubble sort with a swapped flag (swap both lists), then the ranks loop, then the search with pos = -1.",
             PROJECT, project=True,
             image=img("leaderboard-plan", PLAN_ALT, 470),
             checks=[code_lacks(r"sort\s*\(|sorted\s*\(", "Does not use sort() or sorted()", "Write the bubble sort yourself.")],
             tests=[{"name": "A normal game", "kind": "normal", "inputs": ["30", "18", "42", "25", "Dev"],
                     "checks": [has("1 Cleo 42"), has("2 Asha 30"), has("4 Ben 18"), has("Dev is rank 3")]},
                    {"name": "A name not on the board", "kind": "normal", "inputs": ["30", "18", "42", "25", "Zed"],
                     "checks": [has("1 Cleo 42"), has("Zed not found")]},
                    {"name": "Points on the limits", "kind": "boundary", "inputs": ["50", "0", "49", "1", "Ben"],
                     "checks": [has("1 Asha 50"), has("2 Cleo 49"), has("4 Ben 0"), has("Ben is rank 4"), lacks("Enter 0 to 50")]},
                    {"name": "Points out of range", "kind": "abnormal", "inputs": ["51", "30", "-1", "18", "42", "25", "Asha"],
                     "checks": [has("Enter 0 to 50"), has("2 Asha 30"), has("Asha is rank 2"), lacks("51")]}]),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}


# ---------------------------------------------------------------- checks run before writing
def fmt(v):
    return str(v)


def run_trace(code, columns):
    """Runs code with CPython and records, for each column, the values the variable takes (consecutive repeats dropped), and the printed lines."""
    seen = {c: [] for c in columns if c != "OUTPUT"}

    def snap(frame):
        for c in seen:
            if c in frame.f_locals:
                v = fmt(frame.f_locals[c])
                if not seen[c] or seen[c][-1] != v:
                    seen[c].append(v)

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != "<trace>":
            return None
        if event in ("line", "return"):
            snap(frame)
        return tracer

    buf = io.StringIO()
    sys.settrace(tracer)
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile("\n".join(code), "<trace>", "exec"), {})
    finally:
        sys.settrace(None)
    seen["OUTPUT"] = [l for l in buf.getvalue().split("\n") if l.strip()]
    return seen


def cell_value(cell):
    return cell[2:-2].split("||")[0] if cell.startswith("[[") and cell.endswith("]]") else cell


def is_subsequence(small, big):
    it = iter(big)
    return all(x in it for x in small)


def check_trace(where, code, tt):
    real = run_trace(code, tt["columns"])
    problems = []
    for c, col in enumerate(tt["columns"]):
        table = [cell_value(r[c]) for r in tt["rows"] if cell_value(r[c]) != ""]
        dedup = [v for k, v in enumerate(table) if k == 0 or table[k - 1] != v]
        want = real[col]
        if col == "OUTPUT":
            ok = table == want
        elif want and want[-1].startswith("["):   # a list: the table may skip the half-way states inside a swap
            ok = is_subsequence(dedup, want) and dedup and dedup[-1] == want[-1]
        else:
            ok = dedup == want
        if not ok:
            problems.append(f"{where}: column {col}: table {table} but the real run gives {want}")
    if len(tt.get("lines", [])) not in (0, len(tt["rows"])):
        problems.append(f"{where}: lines has {len(tt['lines'])} numbers for {len(tt['rows'])} rows")
    if any(n > len(code) for n in tt.get("lines", [])):
        problems.append(f"{where}: a line number is past the end of the code")
    return problems


def check_lengths(where, step):
    out = []
    for key in ("code", "pseudo", "starter", "solution"):
        for line in step.get(key, []) or []:
            if isinstance(line, str) and len(line) > 34:
                out.append(f"{where} {key}: {len(line)} chars: {line}")
    return out


if __name__ == "__main__":
    problems, long_lines = [], []
    for lesson in SECTION["lessons"]:
        for n, step in enumerate(lesson["steps"], 1):
            where = f"{lesson['id']} step {n}"
            if step.get("trace_table"):
                problems += check_trace(where, step["code"], step["trace_table"])
            long_lines += check_lengths(where, step)
    for p in long_lines:
        print("LONG", p)
    if problems:
        print("\n".join(problems))
        sys.exit("trace tables do not match the real runs: nothing written")
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(l["steps"]) for l in SECTION["lessons"])
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", n, "steps,",
          sum(1 for l in SECTION["lessons"] for s in l["steps"] if s.get("trace_table")), "trace tables")
