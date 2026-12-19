"""Writes content/python-course-2/notes-6.json: the Section 6 notes page of Python Course 2 (Linear Search, Bubble Sort and Trace Tables).
Edit this script and run it again (python3 scripts/make_python2_notes6.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 30 characters or fewer, so they fit a 390px phone screen (store len() in n, and j = i + 1, to keep lines short).
"trace" entries are trace tables to fill in (engine item F): rows give the right value of every cell, "" = leave empty, None = blank with no box,
the first "given" rows are printed. Every trace is checked against a real Python run at the end of this script (the same method as
claude/python-course-2-trace-check.py), and the JSON is only written when all of them match."""
import contextlib
import io
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "notes-6.json"
AR = "\u2190"   # pseudocode arrow
MAX = 30        # longest code or pseudocode line


def img(src, alt, caption=None, height=460):
    out = {"src": f"python-course-2/{src}", "alt": alt, "width": 640, "height": height}
    if caption:
        out["caption"] = caption
    return out


def term(word, say, eg=None, mark=None):
    out = {"term": word, "say": say}
    if eg:
        out["eg"] = eg
    if mark:
        out["mark"] = mark
    return out


def task(level, title, text, starter, solution, pseudo=None, solution_pseudo=None, explain=None):
    out = {"level": level, "title": title, "task": text, "starter": starter, "solution": solution}
    if pseudo:
        out["pseudo"] = pseudo
    if solution_pseudo:
        out["solution_pseudo"] = solution_pseudo
    if explain:
        out["explain"] = explain
    return out


def trace(ask, code, columns, rows, explain, given=1, pseudo=None):
    out = {"ask": ask, "code": code}
    if pseudo:
        out["pseudo"] = pseudo
    out.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    return out


def table(columns, rows):
    """A finished trace table as HTML, for worked examples and solutions."""
    head = "".join(f'<th scope="col">{c}</th>' for c in columns)
    body = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="lesson-table pc-trace-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def swap3(a, b, ind):
    return [f"{ind}temp = {a}", f"{ind}{a} = {b}", f"{ind}{b} = temp"]


TURN = "# Write the Python here"
L = [  # the key word cards of the Section 6 lessons, reused on this page
    term("Linear search", "A search that checks each element in order, from the first, until it finds the value or reaches the end.", eg="if items[i] == want:", mark="=="),
    term("Flag", "A True or False variable that records whether something has happened.", eg="found = False", mark="found"),
    term("Dry run", "Working through a program by hand, one line at a time, without a computer.", eg="total = total + n", mark="total + n"),
    term("Trace table", "A table that records the value of each variable, and the output, during a dry run.", eg="n | total | OUTPUT", mark="OUTPUT"),
    term("Swap", "Two values change places.", eg="a, b = b, a", mark="b, a"),
    term("Temporary variable", "A variable that holds a value for a short time, so it is not lost during a swap.", eg="temp = a", mark="temp"),
    term("Pass", "One trip through the list, comparing each pair of neighbours.", eg="for i in range(len(t) - 1):", mark="len(t) - 1"),
    term("Bubble sort", "A sort that swaps neighbours in the wrong order, pass after pass, until a pass makes no swaps.", eg="while swapped:", mark="swapped"),
    term("Ascending", "In order from smallest to largest (or A to Z).", eg="[56, 73, 81]", mark="56"),
    term("Descending", "In order from largest to smallest (or Z to A).", eg="[81, 73, 56]", mark="81"),
]
T = {t["term"]: t for t in L}

concepts = []

# 1. Linear search ---------------------------------------------------------------------------
concepts.append({
    "id": "linear-search",
    "lesson": "linear-search",
    "title": "Linear search",
    "intro": "<p>A <strong>linear search</strong> looks for a value by checking each element in turn, starting with the first. "
             "It works on any list, sorted or not.</p>",
    "terms": [
        T["Linear search"],
        term("in", "Checks if a value is somewhere in a list. It gives True or False.", eg='"bag" in box', mark="in"),
        term("index()", "Gives the position of the first match in a list. Python only: it gives an error if the value is not there.",
             eg='box.index("bag")', mark="index"),
    ],
    "steps": [
        'Store the list, and the value you want: <code>want = "bag"</code>.',
        "Loop over every index with <code>for i in range(len(box)):</code>.",
        "Compare each element with the value: <code>if box[i] == want:</code>.",
        "When they match, show the index or a message.",
        "A <code>for</code> loop checks every element, so it finds every match, not just the first.",
        "Pseudocode compares with one <code>=</code>. Python compares with <code>==</code>.",
        "Python's <code>in</code> and <code>index()</code> search for you, but exam answers usually need the loop.",
    ],
    "images": [
        img("search-linear-walk.svg", "A list of five items: hat, glove, scarf, bag and cap, with indexes 0 to 4. A linear search for scarf starts at index 0 "
            "and checks each item in turn. Hat and glove do not match. Scarf, the third item checked, matches, so the search finds it at index 2. "
            "Bag and cap are never checked", "Check each item in turn, from the start."),
    ],
    "example": {
        "title": "the lost property box",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>want</code> to <code>\"coat\"</code> and run it again.</p>",
        "code": ['box = ["hat", "scarf", "bag"]', 'want = "bag"', "for i in range(len(box)):", "    if box[i] == want:", '        print("Found at", i)',
                 "print(want in box)"],
        "pseudo": ["// Box holds hat, scarf, bag", f'Want {AR} "bag"', f"FOR I {AR} 1 TO 3", "  IF Box[I] = Want", "    THEN", '      OUTPUT "Found at ", I',
                   "  ENDIF", "NEXT I"],
        "explain": [
            "The program shows <code>Found at 2</code>, because Python counts from 0.",
            "The pseudocode would output <code>Found at 3</code>, because its array starts at 1.",
            "<code>want in box</code> shows <code>True</code>. With <code>\"coat\"</code> nothing is found and it shows <code>False</code>.",
        ],
    },
    "mistakes": [
        {"wrong": "if box[i] = want:",
         "why": "One = stores a value. To compare two values, Python needs ==.",
         "right": "if box[i] == want:"},
        {"wrong": "if box == want:",
         "why": "This compares the whole list with one word, so it is always False. Compare one element at a time.",
         "right": "if box[i] == want:"},
    ],
    "practice": [
        task("Easy", "Find the colour",
             "<p>Turn this pseudocode into Python with a list and a <code>for</code> loop. It should output <code>Found it</code>.</p>",
             [TURN, ""],
             ['cols = ["red", "blue", "tan"]', 'want = "tan"', "for i in range(len(cols)):", "    if cols[i] == want:", '        print("Found it")'],
             pseudo=["// Cols holds red, blue, tan", f'Want {AR} "tan"', f"FOR I {AR} 1 TO 3", "  IF Cols[I] = Want", "    THEN", '      OUTPUT "Found it"',
                     "  ENDIF", "NEXT I"]),
        task("Medium", "Count the matches",
             "<p>A list holds dice rolls: <code>[3, 6, 1, 6, 6, 2]</code>. Ask for a number and output how many times it was rolled. "
             "Test it: 6 gives <code>Count: 3</code> and 4 gives <code>Count: 0</code>.</p>",
             ["rolls = [3, 6, 1, 6, 6, 2]", ""],
             ["rolls = [3, 6, 1, 6, 6, 2]", 'want = int(input("Number: "))', "count = 0", "for r in rolls:", "    if r == want:", "        count = count + 1",
              'print("Count:", count)'],
             solution_pseudo=["INPUT Want", f"Count {AR} 0", f"FOR I {AR} 1 TO 6", "  IF Rolls[I] = Want", "    THEN", f"      Count {AR} Count + 1", "  ENDIF",
                              "NEXT I", 'OUTPUT "Count: ", Count'],
             explain="<p>A search that counts is a linear search plus a counter. It must check every element, so a <code>for</code> loop is right here.</p>"),
        task("Challenge", "Every seat",
             "<p>The list <code>seats</code> holds who sits in each seat: Amy, Ben, Amy, Cal. Ask for a name and output every seat number they sit in. "
             "Seat 1 is the first one. Test it: Amy gives <code>Seat 1</code> and <code>Seat 3</code>.</p>",
             ['seats = ["Amy", "Ben",', '         "Amy", "Cal"]', ""],
             ['seats = ["Amy", "Ben",', '         "Amy", "Cal"]', 'name = input("Name: ")', "for i in range(len(seats)):", "    if seats[i] == name:",
              '        print("Seat", i + 1)'],
             explain="<p>People count seats from 1 but Python counts from 0, so the seat number is <code>i + 1</code>.</p>"),
    ],
    "remember": [
        "A linear search checks every element, one at a time, from the start.",
        "Compare the element with the value you want.",
        "The list does not need to be sorted.",
    ],
})

# 2. Found or not found ----------------------------------------------------------------------
concepts.append({
    "id": "found-or-not-found",
    "lesson": "found-or-not-found",
    "title": "Found or not found",
    "intro": "<p>A search must say something when the value is not there. A <strong>flag</strong> remembers whether a match was found. "
             "A <code>while</code> loop can stop as soon as it finds one.</p>",
    "terms": [
        T["Flag"],
        term("NOT", "Turns True into False and False into True. Python writes it as not.", eg="while not found:", mark="not"),
        term("Position", "The index where the search found the item. Start it at -1, which means not found yet.", eg="pos = -1", mark="-1"),
    ],
    "steps": [
        "Before the loop, set the flag: <code>found = False</code>.",
        "When an element matches, set <code>found = True</code> and keep its index in <code>pos</code>.",
        "After the loop, <code>if found:</code> shows one message and <code>else:</code> shows the other.",
        "To stop early, store the length first (<code>n = len(names)</code>), then loop <code>while i &lt; n and not found:</code>.",
        "Add 1 to <code>i</code> each time round, or the loop never ends.",
        "Start <code>pos</code> at -1. It can never be a real index, so -1 means not found.",
        "With parallel arrays, the same <code>pos</code> gives the matching item in the other list.",
    ],
    "images": [
        img("search-found-flag.svg", "Before the loop, found = False. When the search finds a match, it sets found = True. After the loop, if found is True the program "
            "says Locker in use; otherwise it says Free locker. A flag is True or False, like a light switch", "A flag is a True or False switch."),
        img("search-stop-early.svg", "Searching for 8 in the list 6, 2, 8, 2, 5, 9. A for loop checks all 6 items. A while loop with the condition i < n and not found, "
            "where n is the length of the list, stops after 3 checks, as soon as it finds the 8 at index 2. The last three items are not checked",
            "A while loop can stop as soon as it finds the value.", height=470),
        img("search-parallel.svg", "Two parallel arrays: names holds Ivy, Max and Noor, and lockers holds 14, 9 and 27, with indexes 0 to 2. Searching names for Max "
            "gives pos = 1. The same index in lockers gives 9. If there is no match, pos stays -1, which means not found",
            "Find the index in one list, then use it in the other.", height=450),
    ],
    "example": {
        "title": "find a locker",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>want</code> to <code>\"Zara\"</code> and run it again.</p>",
        "code": ['names = ["Ivy", "Max", "Noor"]', "lockers = [14, 9, 27]", 'want = "Max"', "n = len(names)", "found = False", "pos = -1", "i = 0",
                 "while i < n and not found:", "    if names[i] == want:", "        found = True", "        pos = i", "    i = i + 1", "if found:",
                 '    num = lockers[pos]', '    print("Locker", num)', "else:", '    print("Not found")'],
        "pseudo": [f"Found {AR} FALSE", f"Pos {AR} -1", f"I {AR} 1", "WHILE I <= 3 AND NOT Found DO", "  IF Names[I] = Want", "    THEN",
                   f"      Found {AR} TRUE", f"      Pos {AR} I", "  ENDIF", f"  I {AR} I + 1", "ENDWHILE", "IF Found", "  THEN", "    OUTPUT Lockers[Pos]",
                   "  ELSE", '    OUTPUT "Not found"', "ENDIF"],
        "explain": [
            "The program shows <code>Locker 9</code>. Max is at index 1, and <code>lockers[1]</code> is 9.",
            "The loop stops after 2 checks. Noor is never checked.",
            "With <code>\"Zara\"</code>, <code>found</code> stays False and the program shows <code>Not found</code>.",
        ],
    },
    "trace": [
        trace("Trace this search for 8. The first row is done for you.",
              ["nums = [6, 2, 8, 5]", "n = len(nums)", "found = False", "i = 0", "while i < n and not found:", "    if nums[i] == 8:", "        found = True",
               "    i = i + 1", "print(i)"],
              ["i", "found", "OUTPUT"],
              [["0", "False", ""], ["1", "", ""], ["2", "", ""], ["", "True", ""], ["3", "", ""], ["", "", "3"]],
              "i goes 0, 1, 2. At index 2 the 8 is found, so found becomes True. i still goes up to 3, then the loop test is False and the program prints 3."),
    ],
    "mistakes": [
        {"wrong": "while i < n and found:",
         "why": "found starts as False, so this loop never runs at all.",
         "right": "while i < n and not found:"},
        {"wrong": "pos = 0",
         "why": "0 is a real index (the first element), so you cannot tell found at 0 from not found.",
         "right": "pos = -1"},
    ],
    "practice": [
        task("Easy", "Any 15s?",
             "<p>Turn this pseudocode into Python with a flag. It should output <code>No</code>.</p>",
             [TURN, ""],
             ["ages = [12, 14, 13]", "found = False", "for a in ages:", "    if a == 15:", "        found = True", "if found:", '    print("Yes")', "else:",
              '    print("No")'],
             pseudo=["// Ages holds 12, 14, 13", f"Found {AR} FALSE", f"FOR I {AR} 1 TO 3", "  IF Ages[I] = 15", "    THEN", f"      Found {AR} TRUE", "  ENDIF",
                     "NEXT I", "IF Found", "  THEN", '    OUTPUT "Yes"', "  ELSE", '    OUTPUT "No"', "ENDIF"]),
        task("Medium", "Stop early",
             "<p>Ask for a book title. Search <code>books</code> with a <code>while</code> loop that stops when the book is found. Output <code>On shelf</code> or "
             "<code>Not here</code>, then how many books were checked. Test it: Holes gives <code>On shelf</code> and <code>Checks: 2</code>; Dune gives "
             "<code>Not here</code> and <code>Checks: 3</code>.</p>",
             ['books = ["Wonder", "Holes",', '         "Matilda"]', ""],
             ['books = ["Wonder", "Holes",', '         "Matilda"]', 'want = input("Book: ")', "n = len(books)", "found = False", "i = 0",
              "while i < n and not found:", "    if books[i] == want:", "        found = True", "    i = i + 1", "if found:", '    print("On shelf")', "else:",
              '    print("Not here")', 'print("Checks:", i)'],
             solution_pseudo=["INPUT Want", f"Found {AR} FALSE", f"I {AR} 0", "WHILE I < 3 AND NOT Found DO", f"  I {AR} I + 1", "  IF Books[I] = Want", "    THEN",
                              f"      Found {AR} TRUE", "  ENDIF", "ENDWHILE", "IF Found", "  THEN", '    OUTPUT "On shelf"', "  ELSE", '    OUTPUT "Not here"',
                              "ENDIF", 'OUTPUT "Checks: ", I'],
             explain="<p><code>i</code> goes up once for each book checked, so after the loop it is the number of checks.</p>"),
        task("Challenge", "Price check",
             "<p>A shop keeps parallel arrays: <code>items</code> (pen, ruler, glue) and <code>price</code> (0.5, 1.2, 0.8). Ask for an item and output its price, "
             "or <code>Not sold here</code>. Use <code>pos = -1</code>. Test it: ruler gives <code>Price: 1.2</code> and tape gives <code>Not sold here</code>.</p>",
             ['items = ["pen", "ruler",', '         "glue"]', "price = [0.5, 1.2, 0.8]", ""],
             ['items = ["pen", "ruler",', '         "glue"]', "price = [0.5, 1.2, 0.8]", 'want = input("Item: ")', "pos = -1", "for i in range(len(items)):",
              "    if items[i] == want:", "        pos = i", "if pos == -1:", '    print("Not sold here")', "else:", '    cost = price[pos]', '    print("Price:", cost)'],
             explain="<p>If no item matches, <code>pos</code> is still -1 after the loop. Otherwise it is the index, and <code>price[pos]</code> is that item's price.</p>"),
    ],
    "remember": [
        "Set <code>found = False</code> before the loop.",
        "Stop when the item is found or the list ends.",
        "Keep the index so you know where it was found.",
    ],
})

# 3. Trace tables ----------------------------------------------------------------------------
concepts.append({
    "id": "trace-tables",
    "lesson": "trace-tables",
    "title": "Trace tables",
    "intro": "<p>A <strong>dry run</strong> means working through code by hand, with no computer. You record each value in a <strong>trace table</strong>. "
             "Exam questions often ask you to complete one.</p>",
    "terms": [
        T["Dry run"], T["Trace table"],
        term("Iteration", "One time round a loop.", eg="for n in nums:", mark="for"),
        term("OUTPUT column", "The trace table column for anything the program prints.", eg="print(total)", mark="print"),
    ],
    "steps": [
        "Make one column for each variable, and an OUTPUT column.",
        "Read the code one line at a time, from the top.",
        "When a variable gets a new value, write it in its column on a new row.",
        "Only write a value when it changes. Leave the other boxes empty.",
        "Check the loop test on every iteration. When it is False, the loop stops.",
        "When the program prints, write what it prints in the OUTPUT column.",
        "Last, run the code and check your OUTPUT column against what it shows.",
    ],
    "images": [
        img("trace-table-parts.svg", "A program that adds 4, 7 and 2 to a total beside its trace table. The table has a column for n, a column for total and an OUTPUT "
            "column. The rows read: total 0; n 4, total 4; n 7, total 11; n 2, total 13; output 13. One column for each variable, an OUTPUT column for what is "
            "printed, and a new row each time a value changes", "One column per variable, plus OUTPUT."),
        img("trace-only-changes.svg", "A loop that starts with x = 10 and takes 3 away while x is more than 4, printing x each time. Its trace table has the rows: "
            "x 10; x 7, output 7; x 4, output 4. Then 4 > 4 is False, so the loop stops. An empty box means nothing changed in that column; do not copy the "
            "old value down", "Write a value only when it changes.", height=450),
    ],
    "example": {
        "title": "a running total",
        "intro": "<p>Here is a short program and its finished trace table. Click <strong>Try it</strong> and check the output matches the table.</p>"
                 + table(["n", "total", "OUTPUT"], [["", "0", ""], ["4", "4", ""], ["7", "11", ""], ["2", "13", ""], ["", "", "13"]]),
        "code": ["nums = [4, 7, 2]", "total = 0", "for n in nums:", "    total = total + n", "print(total)"],
        "pseudo": [f"Total {AR} 0", f"FOR I {AR} 1 TO 3", f"  Total {AR} Total + Nums[I]", "NEXT I", "OUTPUT Total"],
        "explain": [
            "The loop has 3 iterations, one for each number.",
            "<code>total</code> goes 0, 4, 11, 13.",
            "<code>print</code> is after the loop, so 13 is the only output.",
        ],
    },
    "trace": [
        trace("Trace this loop. Leave a box empty when nothing changes there.",
              ["x = 1", "while x < 20:", "    x = x * 3", "    print(x)"],
              ["x", "OUTPUT"],
              [["1", ""], ["3", ""], ["", "3"], ["9", ""], ["", "9"], ["27", ""], ["", "27"]],
              "x goes 1, 3, 9, 27, and each new value is printed. Then 27 < 20 is False, so the loop stops."),
    ],
    "mistakes": [
        {"wrong": "x: 10, 10, 7, 7, 4",
         "why": "Only write a value when it changes. An empty box means nothing changed.",
         "right": "x: 10, 7, 4"},
        {"wrong": "OUTPUT: 4, 11, 13",
         "why": "print(total) is after the loop, so it runs once, at the end.",
         "right": "OUTPUT: 13"},
    ],
    "practice": [
        task("Easy", "Count down by 4",
             "<p>Dry run this program on paper with a trace table (columns <code>x</code> and <code>OUTPUT</code>). "
             "Then open it in the Python Editor to check your OUTPUT column.</p>",
             ["x = 12", "while x > 3:", "    x = x - 4", "    print(x)"],
             ["x = 12", "while x > 3:", "    x = x - 4", "    print(x)"],
             solution_pseudo=[f"X {AR} 12", "WHILE X > 3 DO", f"  X {AR} X - 4", "  OUTPUT X", "ENDWHILE"],
             explain="<p>The trace table:</p>" + table(["x", "OUTPUT"], [["12", ""], ["8", ""], ["", "8"], ["4", ""], ["", "4"], ["0", ""], ["", "0"]])
                     + "<p>4 &gt; 3 is True, so the loop runs once more and x becomes 0. Then 0 &gt; 3 is False.</p>"),
        task("Medium", "Code from a trace",
             "<p>Write a program that makes this trace table. It starts <code>total</code> at 1 and doubles it in a <code>for</code> loop.</p>"
             + table(["i", "total", "OUTPUT"], [["", "1", ""], ["0", "2", ""], ["1", "4", ""], ["2", "8", ""], ["3", "16", ""], ["", "", "16"]]),
             [TURN, ""],
             ["total = 1", "for i in range(4):", "    total = total * 2", "print(total)"],
             solution_pseudo=[f"Total {AR} 1", f"FOR I {AR} 0 TO 3", f"  Total {AR} Total * 2", "NEXT I", "OUTPUT Total"],
             explain="<p><code>i</code> goes 0 to 3, so the loop runs 4 times. There is only one output, so <code>print</code> is after the loop.</p>"),
        task("Challenge", "Trace to find the bug",
             "<p>This program should print 24, the total of the list, but it prints 10. Trace it with columns <code>n</code> and <code>total</code> "
             "to see why, then fix it.</p>",
             ["nums = [6, 8, 10]", "for n in nums:", "    total = 0", "    total = total + n", "print(total)"],
             ["nums = [6, 8, 10]", "total = 0", "for n in nums:", "    total = total + n", "print(total)"],
             explain="<p>The trace shows <code>total</code> going 0, 6, 0, 8, 0, 10. It is set back to 0 on every iteration. "
                     "Move <code>total = 0</code> above the loop.</p>"),
    ],
    "remember": [
        "Add a new row each time a value changes.",
        "Only write a value when it changes.",
        "Put printed values in the OUTPUT column.",
    ],
})

# 4. Swapping and one pass -------------------------------------------------------------------
concepts.append({
    "id": "swapping-and-one-pass",
    "lesson": "swapping-and-one-pass",
    "title": "Swapping and one pass",
    "intro": "<p>To sort a list you need to <strong>swap</strong> two values. A <strong>temporary variable</strong> stops one of them being lost. "
             "Comparing every pair of neighbours once is one <strong>pass</strong>.</p>",
    "terms": [
        T["Swap"], T["Temporary variable"], T["Pass"],
        term("Adjacent", "Next to each other. In a list, x[i] and x[i + 1] are adjacent.", eg="x[i] > x[i + 1]", mark="x[i + 1]"),
        term("a, b = b, a", "Python's one-line swap. It does not need a temporary variable. Pseudocode has no shortcut like this.", eg="a, b = b, a", mark="b, a"),
    ],
    "steps": [
        "Copy the first value into a temporary variable: <code>temp = a</code>.",
        "Put the second value in the first: <code>a = b</code>.",
        "Put the saved value in the second: <code>b = temp</code>. They have swapped.",
        "Without <code>temp</code>, <code>a = b</code> then <code>b = a</code> makes both the same. The first value is lost.",
        "In a list, compare adjacent elements: <code>x[i]</code> and <code>x[i + 1]</code>.",
        "One pass loops <code>for i in range(len(x) - 1):</code>, so <code>i + 1</code> never goes past the end.",
        "After one pass, the largest value has moved to the end.",
    ],
    "images": [
        img("swap-temp.svg", "Swapping a = 12 and b = 9 in three steps. temp = a copies 12 into temp. a = b puts 9 in a. b = temp puts 12 in b. Now a is 9 and b is 12: "
            "they have changed places", "A swap with temp takes three lines.", height=470),
        img("swap-wrong.svg", "Trying to swap a = 12 and b = 9 without a temporary variable. a = b makes a 9. b = a then copies that 9 into b, so both are 9. The 12 was "
            "overwritten before it was copied. The Python shortcut a, b = b, a does swap them", "Without temp, one value is lost."),
        img("bubble-one-pass.svg", "One pass of a bubble sort on the race times 58, 52, 61, 49. At i = 0, 58 and 52 are compared and swapped. At i = 1, 58 and 61 are "
            "already in order. At i = 2, 61 and 49 are swapped. After the pass the list is 52, 58, 49, 61: the largest value has bubbled to the end",
            "After one pass, the largest value is at the end.", height=450),
    ],
    "example": {
        "title": "one pass on race times",
        "intro": "<p>Click <strong>Try it</strong>. Look where the largest time ends up.</p>",
        "code": ["t = [58, 52, 61, 49]", "for i in range(len(t) - 1):", "    if t[i] > t[i + 1]:", *swap3("t[i]", "t[i + 1]", "        "), "print(t)"],
        "pseudo": [f"FOR I {AR} 1 TO 3", "  IF T[I] > T[I + 1]", "    THEN", f"      Temp {AR} T[I]", f"      T[I] {AR} T[I + 1]", f"      T[I + 1] {AR} Temp",
                   "  ENDIF", "NEXT I"],
        "explain": [
            "The program shows <code>[52, 58, 49, 61]</code>.",
            "There are 4 elements, so there are 3 adjacent pairs to compare.",
            "61 moved to the end. The list is not sorted yet: that needs more passes.",
        ],
    },
    "trace": [
        trace("Trace one pass on this list. Fill in i, temp and each element that changes.",
              ["x = [6, 2, 4]", "for i in range(len(x) - 1):", "    if x[i] > x[i + 1]:", *swap3("x[i]", "x[i + 1]", "        ")],
              ["i", "temp", "x[0]", "x[1]", "x[2]"],
              [["", "", "6", "2", "4"], ["0", "6", "", "", ""], ["", "", "2", "", ""], ["", "", "", "6", ""], ["1", "", "", "", ""], ["", "", "", "4", ""],
               ["", "", "", "", "6"]],
              "At i = 0, 6 > 2, so temp holds 6, x[0] becomes 2 and x[1] becomes 6. At i = 1, 6 > 4, so temp is 6 again (no change), "
              "x[1] becomes 4 and x[2] becomes 6. The list is now 2, 4, 6."),
    ],
    "mistakes": [
        {"wrong": "for i in range(len(t)):",
         "why": "On the last i, t[i + 1] is past the end of the list, which gives an IndexError.",
         "right": "for i in range(len(t) - 1):"},
        {"wrong": "a = b then b = a",
         "why": "a = b overwrites a first, so both end up with the same value.",
         "right": "temp = a, a = b, b = temp"},
    ],
    "practice": [
        task("Easy", "Swap two pets",
             "<p>Turn this pseudocode into Python. It should output <code>dog cat</code>.</p>",
             [TURN, ""],
             ['left = "cat"', 'right = "dog"', "temp = left", "left = right", "right = temp", "print(left, right)"],
             pseudo=[f'Left {AR} "cat"', f'Right {AR} "dog"', f"Temp {AR} Left", f"Left {AR} Right", f"Right {AR} Temp", 'OUTPUT Left, " ", Right']),
        task("Medium", "First and last",
             "<p>Swap the first and last elements of <code>[5, 8, 2, 9]</code> with a temporary variable. It should output <code>[9, 8, 2, 5]</code>.</p>",
             ["x = [5, 8, 2, 9]", ""],
             ["x = [5, 8, 2, 9]", "last = len(x) - 1", "temp = x[0]", "x[0] = x[last]", "x[last] = temp", "print(x)"],
             solution_pseudo=[f"Temp {AR} X[1]", f"X[1] {AR} X[4]", f"X[4] {AR} Temp"],
             explain="<p>The last index is the length minus 1. Storing it in <code>last</code> keeps the lines short.</p>"),
        task("Challenge", "Smallest to the end",
             "<p>Do one pass on <code>[4, 7, 1, 9]</code> that moves the smallest value to the end. Count the swaps. "
             "It should output <code>[7, 4, 9, 1]</code> and <code>Swaps: 2</code>.</p>",
             ["x = [4, 7, 1, 9]", ""],
             ["x = [4, 7, 1, 9]", "swaps = 0", "for i in range(len(x) - 1):", "    if x[i] < x[i + 1]:", *swap3("x[i]", "x[i + 1]", "        "),
              "        swaps = swaps + 1", "print(x)", 'print("Swaps:", swaps)'],
             explain="<p>Changing <code>&gt;</code> to <code>&lt;</code> swaps when the left value is smaller, so the smallest value moves right.</p>"),
    ],
    "remember": [
        "A swap needs a temp variable, or Python's <code>a, b = b, a</code>.",
        "Compare neighbours: <code>x[i]</code> and <code>x[i + 1]</code>.",
        "After one pass, the largest value is at the end.",
    ],
})

# 5. Bubble sort -----------------------------------------------------------------------------
BUBBLE_M = ["m = [7, 3, 9, 2]", "n = len(m) - 1", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(n):", "        if m[i] > m[i + 1]:",
            *swap3("m[i]", "m[i + 1]", "            "), "            swapped = True", "print(m)"]
concepts.append({
    "id": "bubble-sort",
    "lesson": "bubble-sort",
    "title": "Bubble sort",
    "intro": "<p>A <strong>bubble sort</strong> does pass after pass. When a whole pass makes no swaps, the list is in order and the sort stops.</p>",
    "terms": [
        T["Bubble sort"], T["Ascending"], T["Descending"],
        term("sort()", "Python's built-in way to put a list in order. Exam answers usually need your own bubble sort.", eg="nums.sort()", mark="sort"),
        term("REPEAT … UNTIL", "A pseudocode loop that always runs at least once, and stops when its condition is True.", eg="UNTIL NOT Swapped", mark="UNTIL"),
    ],
    "steps": [
        "Set <code>swapped = True</code>, so the loop starts.",
        "<code>while swapped:</code> keeps doing passes.",
        "At the start of each pass, set <code>swapped = False</code>.",
        "In the pass, swap any adjacent pair in the wrong order, and set <code>swapped = True</code>.",
        "When a pass makes no swaps, <code>swapped</code> stays False and the loop stops.",
        "Use <code>&gt;</code> for ascending order and <code>&lt;</code> for descending order.",
        "Pseudocode often writes the outer loop as <code>REPEAT</code> … <code>UNTIL NOT Swapped</code>.",
    ],
    "images": [
        img("bubble-passes.svg", "A bubble sort on 7, 3, 9, 2. Pass 1 makes 2 swaps and gives 3, 7, 2, 9. Pass 2 makes 1 swap and gives 3, 2, 7, 9. Pass 3 makes 1 swap "
            "and gives 2, 3, 7, 9. Pass 4 makes no swaps, so the sort stops. swapped is set to False at the start of each pass",
            "Passes go on until one makes no swaps.", height=470),
        img("bubble-asc-desc.svg", "Ascending order is smallest first: 56, 73, 81, made by swapping when s[i] > s[i + 1]. Descending order is largest first: 81, 73, 56, "
            "made by swapping when s[i] < s[i + 1]. Only the comparison sign changes", "Only the sign changes.", height=470),
    ],
    "example": {
        "title": "sort the marks",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>&gt;</code> to <code>&lt;</code> and run it again.</p>",
        "code": BUBBLE_M,
        "pseudo": ["REPEAT", f"  Swapped {AR} FALSE", f"  FOR I {AR} 1 TO 3", "    IF M[I] > M[I + 1]", "      THEN", f"        Temp {AR} M[I]",
                   f"        M[I] {AR} M[I + 1]", f"        M[I + 1] {AR} Temp", f"        Swapped {AR} TRUE", "    ENDIF", "  NEXT I", "UNTIL NOT Swapped"],
        "explain": [
            "The program shows <code>[2, 3, 7, 9]</code>, in ascending order.",
            "<code>n = len(m) - 1</code> is the number of pairs. Storing it keeps the <code>for</code> line short.",
            "With <code>&lt;</code> it shows <code>[9, 7, 3, 2]</code>, in descending order.",
        ],
    },
    "trace": [
        trace("Trace the whole bubble sort. Leave a box empty when that value does not change.",
              ["x = [3, 1, 2]", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(2):", "        if x[i] > x[i + 1]:",
               *swap3("x[i]", "x[i + 1]", "            "), "            swapped = True"],
              ["swapped", "i", "x[0]", "x[1]", "x[2]"],
              [["True", "", "3", "1", "2"], ["False", "", "", "", ""], ["", "0", "", "", ""], ["", "", "1", "3", ""], ["True", "", "", "", ""],
               ["", "1", "", "", ""], ["", "", "", "2", "3"], ["False", "", "", "", ""], ["", "0", "", "", ""], ["", "1", "", "", ""]],
              "Pass 1 swaps twice and gives 1, 2, 3. swapped is already True after the first swap, so it is not written again. "
              "Pass 2 makes no swaps, so swapped stays False and the sort stops."),
    ],
    "mistakes": [
        {"wrong": "swapped = False",
         "why": "If swapped is False before while swapped:, the loop never starts, so nothing is sorted.",
         "right": "swapped = True"},
        {"wrong": "if m[i] < m[i + 1]:",
         "why": "< puts the largest first (descending). For smallest first, use >.",
         "right": "if m[i] > m[i + 1]:"},
    ],
    "practice": [
        task("Easy", "A to Z",
             "<p>Turn this pseudocode into Python. Strings compare in A to Z order, so it should output <code>['Ali', 'Max', 'Zoe']</code>.</p>",
             ['s = ["Zoe", "Ali", "Max"]', ""],
             ['s = ["Zoe", "Ali", "Max"]', "swapped = True", "while swapped:", "    swapped = False", "    for i in range(2):", "        if s[i] > s[i + 1]:",
              *swap3("s[i]", "s[i + 1]", "            "), "            swapped = True", "print(s)"],
             pseudo=["REPEAT", f"  Swapped {AR} FALSE", f"  FOR I {AR} 1 TO 2", "    IF S[I] > S[I + 1]", "      THEN", f"        Temp {AR} S[I]",
                     f"        S[I] {AR} S[I + 1]", f"        S[I + 1] {AR} Temp", f"        Swapped {AR} TRUE", "    ENDIF", "  NEXT I", "UNTIL NOT Swapped"],
             explain="<p>Python has no <code>REPEAT</code>. Setting <code>swapped = True</code> first makes <code>while swapped:</code> run at least once, "
                     "just like <code>REPEAT</code>.</p>"),
        task("Medium", "Largest first",
             "<p>Sort <code>[12, 45, 7, 30]</code> into descending order with a bubble sort. It should output <code>[45, 30, 12, 7]</code>.</p>",
             ["x = [12, 45, 7, 30]", ""],
             ["x = [12, 45, 7, 30]", "n = len(x) - 1", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(n):", "        if x[i] < x[i + 1]:",
              *swap3("x[i]", "x[i + 1]", "            "), "            swapped = True", "print(x)"],
             explain="<p>The only change from an ascending sort is <code>&lt;</code> in the <code>if</code>.</p>"),
        task("Challenge", "Count the passes",
             "<p>Sort <code>[4, 3, 2, 1]</code> into ascending order and count the passes, including the last pass with no swaps. "
             "It should output <code>[1, 2, 3, 4]</code> and <code>Passes: 4</code>.</p>",
             ["x = [4, 3, 2, 1]", ""],
             ["x = [4, 3, 2, 1]", "n = len(x) - 1", "passes = 0", "swapped = True", "while swapped:", "    swapped = False", "    passes = passes + 1",
              "    for i in range(n):", "        if x[i] > x[i + 1]:", *swap3("x[i]", "x[i + 1]", "            "), "            swapped = True", "print(x)",
              'print("Passes:", passes)'],
             explain="<p>Add 1 to <code>passes</code> at the start of every pass. A list in reverse order is the worst case: it needs the most passes.</p>"),
    ],
    "remember": [
        "Keep doing passes while swaps happen.",
        "Set <code>swapped = False</code> at the start of each pass.",
        "Use <code>&gt;</code> for ascending and <code>&lt;</code> for descending.",
    ],
})

# 6. Tracing search and sort -----------------------------------------------------------------
concepts.append({
    "id": "tracing-search-and-sort",
    "lesson": "tracing-search-and-sort",
    "title": "Tracing search and sort",
    "intro": "<p>Exam questions often give you a search or a sort and a half-empty trace table. Work one line at a time and never skip ahead.</p>",
    "steps": [
        "Read the whole program first, and find the loop.",
        "Fill in the first row with the starting values.",
        "On each iteration, check the loop test first, then the <code>if</code>.",
        "Write only the values that change, on a new row.",
        "In a sort trace, write the elements that change after each swap.",
        "In a search trace, stop when <code>found</code> becomes True or the list ends.",
        "Run the program and check your last rows against its output.",
    ],
    "images": [
        img("trace-sort-example.svg", "One pass of a bubble sort on 5, 1, 3 traced in a table with columns i, s[0], s[1] and s[2]. The first row holds 5, 1, 3. "
            "When i is 0, s[0] becomes 1 and s[1] becomes 5. When i is 1, s[1] becomes 3 and s[2] becomes 5. Write the elements that change after each swap. "
            "The result is 1, 3, 5", "A sort trace has a column for each element.", height=470),
    ],
    "example": {
        "title": "a search that stops early",
        "intro": "<p>Here is a search and its finished trace table. Click <strong>Try it</strong> to check the output.</p>"
                 + table(["i", "found", "OUTPUT"], [["0", "False", ""], ["1", "", ""], ["2", "", ""], ["", "True", ""], ["", "", "2"]]),
        "code": ["s = [17, 4, 35, 17]", "n = len(s)", "found = False", "i = 0", "while i < n and not found:", "    if s[i] == 35:", "        found = True",
                 "    else:", "        i = i + 1", "print(i)"],
        "pseudo": [f"Found {AR} FALSE", f"I {AR} 1", "WHILE I <= 4 AND NOT Found DO", "  IF S[I] = 35", "    THEN", f"      Found {AR} TRUE", "    ELSE",
                   f"      I {AR} I + 1", "  ENDIF", "ENDWHILE", "OUTPUT I"],
        "explain": [
            "The program shows <code>2</code>, the index where 35 is.",
            "When 35 is found, the <code>else</code> does not run, so <code>i</code> stays 2.",
            "The pseudocode would output 3, because its array starts at 1. The second 17 is never checked.",
        ],
    },
    "trace": [
        trace("Trace this search that counts the 3s. The first row is done for you.",
              ["v = [3, 8, 3, 5]", "count = 0", "for i in range(len(v)):", "    if v[i] == 3:", "        count = count + 1", "print(count)"],
              ["i", "count", "OUTPUT"],
              [["", "0", ""], ["0", "1", ""], ["1", "", ""], ["2", "2", ""], ["3", "", ""], ["", "", "2"]],
              "There are 3s at index 0 and index 2, so count becomes 1, then 2. A for loop checks every element, so i goes all the way to 3."),
    ],
    "mistakes": [
        {"wrong": "i: 0, 1, 2, 3",
         "why": "In the example, when found becomes True the else does not run, so i stays at 2.",
         "right": "i: 0, 1, 2"},
        {"wrong": "s[0]: 5, 1, 1, 1",
         "why": "Only write an element when it changes, after a swap.",
         "right": "s[0]: 5, 1"},
    ],
    "practice": [
        task("Easy", "Trace a search",
             "<p>Dry run this program on paper with a trace table (columns <code>i</code>, <code>pos</code> and <code>OUTPUT</code>). "
             "Then open it in the Python Editor to check the output.</p>",
             ['names = ["Al", "Mo", "Jo"]', "pos = -1", "for i in range(len(names)):", '    if names[i] == "Mo":', "        pos = i", "print(pos)"],
             ['names = ["Al", "Mo", "Jo"]', "pos = -1", "for i in range(len(names)):", '    if names[i] == "Mo":', "        pos = i", "print(pos)"],
             explain="<p>The trace table:</p>" + table(["i", "pos", "OUTPUT"], [["", "-1", ""], ["0", "", ""], ["1", "1", ""], ["2", "", ""], ["", "", "1"]])),
        task("Medium", "Trace a pass",
             "<p>Dry run one pass on <code>[9, 4, 7]</code> with columns <code>i</code>, <code>x[0]</code>, <code>x[1]</code> and <code>x[2]</code>. "
             "Then run it to check the final list.</p>",
             ["x = [9, 4, 7]", "for i in range(len(x) - 1):", "    if x[i] > x[i + 1]:", *swap3("x[i]", "x[i + 1]", "        "), "print(x)"],
             ["x = [9, 4, 7]", "for i in range(len(x) - 1):", "    if x[i] > x[i + 1]:", *swap3("x[i]", "x[i + 1]", "        "), "print(x)"],
             explain="<p>The trace table:</p>" + table(["i", "x[0]", "x[1]", "x[2]"], [["", "9", "4", "7"], ["0", "4", "9", ""], ["1", "", "7", "9"]])
                     + "<p>The program shows <code>[4, 7, 9]</code>.</p>"),
        task("Challenge", "Print the trace",
             "<p>Write a bubble sort for <code>[8, 5, 6]</code> that prints the list after every swap. Your output should match a trace: "
             "<code>[5, 8, 6]</code>, then <code>[5, 6, 8]</code>.</p>",
             ["x = [8, 5, 6]", ""],
             ["x = [8, 5, 6]", "n = len(x) - 1", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(n):", "        if x[i] > x[i + 1]:",
              *swap3("x[i]", "x[i + 1]", "            "), "            swapped = True", "            print(x)"],
             explain="<p>A <code>print</code> inside the <code>if</code>, after the swap, shows the list each time it changes. "
                     "This is a good way to check a trace table you wrote by hand.</p>"),
    ],
    "remember": [
        "Trace one line at a time and never skip ahead.",
        "In a sort trace, write the list after each swap.",
        "Check the final row against the program's output.",
    ],
})

# 7. Putting it together: the leaderboard ----------------------------------------------------
SORT_TP = ["n = len(pts) - 1", "swapped = True", "while swapped:", "    swapped = False", "    for i in range(n):", "        j = i + 1",
           "        if pts[i] < pts[j]:", *swap3("pts[i]", "pts[j]", "            "), *swap3("team[i]", "team[j]", "            "),
           "            swapped = True"]
SHOW_TP = ["for i in range(len(team)):", "    t = team[i]", "    print(i + 1, t, pts[i])"]
concepts.append({
    "id": "search-sort-quiz-and-project",
    "lesson": "search-sort-quiz-and-project",
    "title": "Putting it together: the leaderboard",
    "intro": "<p>The section project sorts a sports league, then searches it. It uses parallel arrays, a bubble sort and a linear search.</p>",
    "steps": [
        "Store the team names and their points as parallel arrays.",
        "Sort with a bubble sort. Use <code>&lt;</code> so the most points come first.",
        "When you swap two points, swap the two team names too.",
        "<code>j = i + 1</code> is the index of the next element. It keeps the lines short.",
        "After the sort, index 0 is first place, so the place is <code>i + 1</code>.",
        "Ask for a team, search the team list, and show <code>Not found</code> if <code>pos</code> is still -1.",
        "Test with normal data, extreme data (the top team) and abnormal data (a team not in the league).",
    ],
    "images": [
        img("leaderboard-plan.svg", "A structure diagram for the sports leaderboard. It splits into three parts: sort (most points first, swapping the team names too), "
            "show (each place, such as 1 Comets 15) and search (ask for a team and show its place). Team and points are parallel arrays. The program uses a "
            "bubble sort, then a linear search", "Sort, show, then search.", height=450),
        img("parallel-swap.svg", "Parallel arrays team (Lions, Comets, Owls, Foxes) and pts (9, 15, 4, 12). For a descending sort, 9 is less than 15, so index 0 and "
            "index 1 are swapped in both lists, giving Comets 15 then Lions 9. If only pts were swapped, Lions would get Comets' points",
            "Swap both lists together.", height=470),
    ],
    "example": {
        "title": "a small league table",
        "intro": "<p>Click <strong>Try it</strong>. Each team keeps its own points after the sort.</p>",
        "code": ['team = ["Owl", "Ant", "Bee"]', "pts = [4, 9, 6]"] + SORT_TP + SHOW_TP,
        "pseudo": ["REPEAT", f"  Swapped {AR} FALSE", f"  FOR I {AR} 1 TO 2", "    IF Pts[I] < Pts[I + 1]", "      THEN", "        // swap 2 Pts",
                   "        // swap 2 Team names", f"        Swapped {AR} TRUE", "    ENDIF", "  NEXT I", "UNTIL NOT Swapped", f"FOR I {AR} 1 TO 3",
                   "  OUTPUT I, Team[I], Pts[I]", "NEXT I"],
        "explain": [
            "The program shows <code>1 Ant 9</code>, <code>2 Bee 6</code> and <code>3 Owl 4</code>.",
            "Every swap of <code>pts</code> is matched by a swap of <code>team</code>, so the lists stay parallel.",
            "Each swap comment in the pseudocode stands for the three swap lines with Temp.",
        ],
    },
    "mistakes": [
        {"wrong": "print(i, t, pts[i])",
         "why": "i starts at 0, so the winner would show as place 0.",
         "right": "print(i + 1, t, pts[i])"},
        {"wrong": "if pts[i] > pts[j]:",
         "why": "> puts the fewest points first. A leaderboard needs the most points first.",
         "right": "if pts[i] < pts[j]:"},
    ],
    "practice": [
        task("Easy", "Show the places",
             "<p>The lists are already sorted. Turn this pseudocode into Python. It should output <code>1 Ant 9</code>, <code>2 Bee 6</code> and <code>3 Owl 4</code>.</p>",
             ['team = ["Ant", "Bee", "Owl"]', "pts = [9, 6, 4]", ""],
             ['team = ["Ant", "Bee", "Owl"]', "pts = [9, 6, 4]", "for i in range(3):", "    t = team[i]", "    print(i + 1, t, pts[i])"],
             pseudo=[f"FOR I {AR} 1 TO 3", "  OUTPUT I, Team[I], Pts[I]", "NEXT I"],
             explain="<p>Pseudocode arrays start at 1, so <code>I</code> is already the place. Python needs <code>i + 1</code>.</p>"),
        task("Medium", "Find the place",
             "<p>The league is sorted. Ask for a team and output its place with a linear search, or <code>Not found</code>. "
             "Test it: Bee gives <code>Place 2</code> and Elk gives <code>Not found</code>.</p>",
             ['team = ["Ant", "Bee", "Owl"]', ""],
             ['team = ["Ant", "Bee", "Owl"]', 'want = input("Team: ")', "pos = -1", "for i in range(len(team)):", "    if team[i] == want:", "        pos = i",
              "if pos == -1:", '    print("Not found")', "else:", '    print("Place", pos + 1)'],
             solution_pseudo=["INPUT Want", f"Pos {AR} -1", f"FOR I {AR} 1 TO 3", "  IF Team[I] = Want", "    THEN", f"      Pos {AR} I", "  ENDIF", "NEXT I",
                              "IF Pos = -1", "  THEN", '    OUTPUT "Not found"', "  ELSE", '    OUTPUT "Place ", Pos', "ENDIF"],
             explain="<p>The list is sorted, so the index plus 1 is the place.</p>"),
        task("Challenge", "A new result",
             "<p>Ask for a new team and its points. Add them to the end of both lists, sort the league again and show every place. "
             "Test it: Elk with 7 points gives <code>1 Ant 9</code>, <code>2 Elk 7</code>, <code>3 Bee 6</code> and <code>4 Owl 4</code>.</p>",
             ['team = ["Ant", "Bee", "Owl"]', "pts = [9, 6, 4]", ""],
             ['team = ["Ant", "Bee", "Owl"]', "pts = [9, 6, 4]", 'nm = input("Team: ")', "team.append(nm)", 'p = int(input("Points: "))', "pts.append(p)"]
             + SORT_TP + SHOW_TP,
             explain="<p>Append to both lists so they stay parallel. The sort then moves the new team up to its place, swapping both lists together.</p>"),
    ],
    "remember": [
        "When sorting parallel arrays, swap both lists together.",
        "Sort first, then the index shows the place.",
        "Plan the parts, then build and test one at a time.",
    ],
})

notes = {
    "title": "Section 6 Notes: Linear Search, Bubble Sort and Trace Tables",
    "summary": "Detailed notes for Section 6 of Python for Real Projects: linear search, found flags and stopping early, trace tables and dry runs, "
               "swapping, one pass, bubble sort and the sports leaderboard, with Python beside Cambridge pseudocode, trace tables to fill in and practice tasks.",
    "concepts": concepts,
}


# Line length check: every code and pseudocode line fits a 390px phone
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


# Trace check: run each trace's code under sys.settrace and compare every column with the table (as claude/python-course-2-trace-check.py)
def check_trace(cid, tr):
    cols, out = tr["columns"], []
    hist = {c: [] for c in cols if c != "OUTPUT"}

    def val(names, c):
        m = re.fullmatch(r"(\w+)\[(\d+)\]", c)
        if m:
            return names[m.group(1)][int(m.group(2))] if m.group(1) in names else None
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
    sys.settrace(tracer)
    with contextlib.redirect_stdout(buf):
        exec(compile("\n".join(tr["code"]), "<trace>", "exec"), g)
    sys.settrace(None)
    note(g)
    want = {c: [str(v) for v in h] for c, h in hist.items()}
    want["OUTPUT"] = buf.getvalue().split()
    bad = []
    for k, c in enumerate(cols):
        got = [r[k] for r in tr["rows"] if r[k]]
        ok = all(x in want[c] for x in got) and set(got) == set(want[c]) if c in ("i", "swapped") else got == want[c]
        if not ok:
            bad.append(f"Trace mismatch in {cid}, column {c}: table {got}, Python {want[c]}")
    return bad


for c in concepts:
    for tr in c.get("trace", []):
        problems += check_trace(c["id"], tr)

if problems:
    print("\n".join(problems))
    sys.exit("notes-6.json not written")
OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts, {sum(len(c.get('trace', [])) for c in concepts)} traces, "
      f"{sum(len(c.get('terms', [])) for c in concepts)} key word cards)")
