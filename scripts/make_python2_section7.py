"""Writes content/python-course-2/section-7.json: Python Course 2, Section 7 "2D Arrays".

Run:  python3 scripts/make_python2_section7.py   (then python3 generate.py)
Edit the lessons here and run it again; do not hand-edit the JSON.
Diagrams come from scripts/make_python2_diagrams.py (grid_diagrams).
"trace" steps (engine item F): rows give the right value of every cell, "" = leave empty, None = shown blank with no box.
Rules: correct quiz answer first (generate.py shuffles), True before False, code and pseudocode lines 30 characters or fewer
(the script warns about longer lines, because code boxes fit about 30 characters at 390px).
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "section-7.json"
AR = "\u2190"   # pseudocode arrow
MAXLEN = 30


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


def tf(ask, true, explain):
    return {"type": "quiz", "ask": "True or False: " + ask, "options": ["True", "False"], "answer": 0 if true else 1, "explain": explain}


def quiz(ask, options, explain):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain}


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


def trace(ask, code, columns, rows, explain, given=1, pseudo=None, html=None):
    s = {"type": "trace", "ask": ask}
    if html:
        s["html"] = html
    s["code"] = code
    if pseudo:
        s["pseudo"] = pseudo
    s.update({"columns": columns, "rows": rows, "given": given, "explain": explain})
    return s


LOOPS = r"for\s+\w+\s+in"
NESTED = code_has(LOOPS, "Uses two loops", "Use one loop inside another: rows outside, columns inside.", 2)

SEATS = ["seats = [", "    [\"Ava\", \"Ben\", \"Cal\"],", "    [\"Dev\", \"Eli\", \"Fay\"],", "    [\"Gus\", \"Hal\", \"Ivy\"]", "]"]

# ---------------------------------------------------------------- Lesson 1
L1 = {
    "id": "rows-and-columns",
    "title": "Rows and Columns",
    "summary": "Store values in a grid with a 2D array, and pick one value with a row index and a column index.",
    "steps": [
        {"type": "learn", "title": "A grid of values",
         "html": "<p>A class has three rows of desks, with three desks in each row. A 1D array can hold one row. To hold the whole room, put each row inside one big list.</p><!--term--><!--term--><!--term--><p>Each row is written on its own line, so the code looks like the room.</p>",
         "terms": [{"word": "2D array", "say": "A list that holds other lists, set out in rows and columns.", "eg": "grid = [[1, 2], [3, 4]]", "mark": "[[1, 2], [3, 4]]"},
                   {"word": "Row", "say": "One line of cells going across.", "eg": "grid[1]", "mark": "[1]"},
                   {"word": "Column", "say": "One line of cells going down.", "eg": "grid[0][2], grid[1][2]", "mark": "[2]"}],
         "code": SEATS + ["print(seats[1][2])"],
         "pseudo": ["DECLARE Seats :", "  ARRAY[1:3, 1:3] OF STRING", "OUTPUT Seats[2, 3]"],
         "after": "<ul><li>The program shows <code>Fay</code>.</li><li><code>seats[1]</code> is the middle row. <code>[2]</code> then picks the last desk in that row.</li><li>The square brackets on the outside hold the whole grid.</li></ul>",
         "cheat": [{"code": "grid = [[1, 2], [3, 4]]", "say": "A 2D array: a list of rows."}],
         "image": img("grid-rows-columns", "The seating plan drawn as a grid of 3 rows and 3 columns: Ava, Ben, Cal in row 0; Dev, Eli, Fay in row 1; Gus, Hal, Ivy in row 2. Row 1 is shaded across the grid. Column 2 is shaded down the grid. Fay is where they cross: seats[1][2]", 470)},
        quiz("Using the seating plan, what does seats[0][1] give?", ["Ben", "Dev", "Ava", "Eli"],
             "[0] picks the first row: Ava, Ben, Cal. [1] picks the second name in that row: Ben."),
        {"type": "learn", "title": "Row first, then column",
         "html": "<p>A 2D array needs two numbers to find one cell. Read them from left to right.</p><!--term--><!--term--><p>With only one number, you get a whole row back.</p>",
         "terms": [{"word": "Row index", "say": "The first number. It picks the row.", "eg": "grid[2][0]", "mark": "[2]"},
                   {"word": "Column index", "say": "The second number. It picks the cell in that row.", "eg": "grid[2][0]", "mark": "[0]"}],
         "code": SEATS + ["print(seats[0])", "print(seats[2][0])"],
         "pseudo": ["OUTPUT Seats[3, 1]"],
         "after": "<ul><li>The first line shows the whole first row: <code>['Ava', 'Ben', 'Cal']</code>.</li><li><code>seats[2][0]</code> goes to row 2, then column 0, so it shows <code>Gus</code>.</li><li>Think: go down to the row, then along to the cell.</li></ul>",
         "cheat": [{"code": "grid[r][c]", "say": "One cell: row index first, then column index."}, {"code": "grid[r]", "say": "One whole row."}],
         "image": img("grid-lookup", "Finding seats[2][0] in two steps. Step 1: the row index 2 goes down to the bottom row, Gus, Hal, Ivy. Step 2: the column index 0 goes along that row to the first cell, Gus", 450)},
        {"type": "learn", "title": "Counting from 0 or from 1",
         "html": "<p>Python starts both indexes at 0. Exam pseudocode usually starts both at 1, and puts them in one pair of brackets with a comma.</p><p>So the top left cell is <code>seats[0][0]</code> in Python and <code>Seats[1, 1]</code> in pseudocode.</p>",
         "remember": ["A 2D array is a list of lists.",
                      "Write the row first, then the column.",
                      "Python starts at 0, but pseudocode often starts at 1."],
         "code": SEATS + ["print(seats[0][0])"],
         "pseudo": ["DECLARE Seats :", "  ARRAY[1:3, 1:3] OF STRING", "OUTPUT Seats[1, 1]"],
         "after": "<ul><li>The program shows <code>Ava</code>.</li><li><code>ARRAY[1:3, 1:3]</code> means rows 1 to 3 and columns 1 to 3.</li><li>In an exam answer, take 1 away from each pseudocode index to get the Python index.</li></ul>",
         "image": img("grid-index-0-1", "The same 3 by 3 grid numbered two ways. Python numbers the rows and columns 0, 1, 2, and the top left cell is seats[0][0]. Pseudocode numbers them 1, 2, 3, and the same cell is Seats[1, 1]", 460)},
        predict(["g = [", "    [3, 8],", "    [5, 1]", "]", "print(g[1][0] + g[0][1])"],
                ["13", "4", "9", "6"],
                "g[1][0] is row 1, column 0: 5. g[0][1] is row 0, column 1: 8. 5 + 8 = 13.",
                pseudo=["OUTPUT G[2, 1] + G[1, 2]"]),
        tf("In seats[1][2], the 1 picks the row.", True,
           "The first index always picks the row. The second picks the cell in that row."),
        fill("Show Eli, who sits in the middle of the room.",
             SEATS + ["print(seats[[1]][[1]])"],
             ["0", "2", "3"],
             "Eli is in the middle row (index 1) and the middle column (index 1), so the answer is seats[1][1]."),
        task("Spot the bug: the row that is not there",
             "<p>This program should show <code>Gus</code>, the first desk in the last row. Instead it crashes with an error. Find the bug and fix it.</p>",
             SEATS + ["print(seats[3][0])"],
             "There are 3 rows. Python counts them 0, 1, 2. What is the index of the last row?",
             SEATS + ["print(seats[2][0])"],
             checks=[has("Gus")]),
        task("Your turn: the kit cupboard",
             "<p>A sports cupboard has 2 shelves with 3 boxes on each.</p><ul><li>Make a 2D array called <code>kit</code>.</li><li>Top shelf: <code>ball</code>, <code>bat</code>, <code>net</code>.</li><li>Bottom shelf: <code>cone</code>, <code>bib</code>, <code>hoop</code>.</li><li>Show the item in the middle box of the bottom shelf.</li></ul><p>Submit looks for <code>bib</code>.</p>",
             ["# Make the kit grid", "", "# Show the middle box of", "# the bottom shelf", ""],
             "Write kit = [ and put each shelf on its own line, like the seating plan. The bottom shelf is row 1. The middle box is column 1.",
             ["kit = [", "    [\"ball\", \"bat\", \"net\"],", "    [\"cone\", \"bib\", \"hoop\"]", "]", "print(kit[1][1])"],
             checks=[has("bib"), code_has(r"\[\s*\[", "Makes a 2D array", "Make kit a list of lists: kit = [[...], [...]]."),
                     code_has(r"kit\[1\]\[1\]", "Uses kit[1][1]", "Show the item with kit[1][1].")]),
    ]}

# ---------------------------------------------------------------- Lesson 2
CINEMA = ["cinema = [", "    [\"-\", \"-\", \"-\", \"-\"],", "    [\"-\", \"-\", \"-\", \"-\"],", "    [\"-\", \"-\", \"-\", \"-\"]", "]"]
SMALL = ["cinema = [", "    [\"-\", \"-\", \"-\"],", "    [\"-\", \"-\", \"-\"]", "]"]
L2 = {
    "id": "reading-and-changing-cells",
    "title": "Reading and Changing Cells",
    "summary": "Change one cell in a grid, count its rows and columns with len, and check a cell before you change it.",
    "steps": [
        {"type": "learn", "title": "Book a seat",
         "html": "<p>A small cinema has 3 rows of 4 seats. Each seat is <code>\"-\"</code> when it is free.</p><p>To book a seat, put <code>\"X\"</code> in that one cell. It works just like changing one element of a 1D array, but with two indexes.</p>",
         "code": CINEMA + ["cinema[1][2] = \"X\"", "print(cinema[0])", "print(cinema[1])", "print(cinema[2])"],
         "pseudo": ["Cinema[2, 3] " + AR + " \"X\""],
         "after": "<ul><li>Only row 1 changes: <code>['-', '-', 'X', '-']</code>.</li><li>The other rows stay free.</li><li>Each <code>print</code> shows one whole row.</li></ul>",
         "cheat": [{"code": "grid[r][c] = \"X\"", "say": "Change one cell."}],
         "image": img("grid-change", "Before: a cinema of 3 rows and 4 seats, all free, shown as dashes. The line cinema[1][2] = \"X\" changes one cell. After: row 1, seat 2 holds X and every other seat is still free", 470)},
        quiz("Which line books the last seat in the first row of the cinema?",
             ["cinema[0][3] = \"X\"", "cinema[3][0] = \"X\"", "cinema[1][4] = \"X\"", "cinema[0][4] = \"X\""],
             "The first row is index 0. It has 4 seats, 0 to 3, so the last seat is column 3."),
        {"type": "learn", "title": "How many rows and columns?",
         "html": "<p><code>len</code> works on a 2D array too.</p><ul><li><code>len(cinema)</code> counts the rows, because the big list holds rows.</li><li><code>len(cinema[0])</code> counts the cells in the first row: the number of columns.</li></ul>",
         "code": CINEMA + ["print(len(cinema))", "print(len(cinema[0]))"],
         "after": "<ul><li>The program shows <code>3</code>, then <code>4</code>.</li><li>Every row has the same length, so row 0 is fine to count the columns.</li></ul>",
         "cheat": [{"code": "len(grid)", "say": "The number of rows."}, {"code": "len(grid[0])", "say": "The number of columns."}],
         "image": img("grid-len", "A grid of 3 rows and 4 columns. An arrow down the side is labelled len(grid) = 3, the number of rows. An arrow along the top row is labelled len(grid[0]) = 4, the number of columns", 440)},
        predict(["g = [", "    [1, 2, 3],", "    [4, 5, 6]", "]", "print(len(g), len(g[0]))"],
                ["2 3", "3 2", "6 6", "2 6"],
                "g holds 2 rows, so len(g) is 2. The first row holds 3 numbers, so len(g[0]) is 3."),
        {"type": "learn", "title": "Check before you book",
         "html": "<p>A seat that is already taken must not be booked again. Read the cell first. Only change it if it is free.</p><p>Here <code>r</code> and <code>c</code> hold the row and column to book.</p>",
         "remember": ["<code>len(grid)</code> gives the number of rows.",
                      "<code>len(grid[0])</code> gives the number of columns.",
                      "Use an index that is too big and the program crashes."],
         "code": ["cinema = [", "    [\"-\", \"X\", \"-\"],", "    [\"-\", \"-\", \"X\"]", "]", "r = 1", "c = 2", "if cinema[r][c] == \"-\":", "    cinema[r][c] = \"X\"", "    print(\"Booked\")", "else:", "    print(\"Taken\")"],
         "pseudo": ["IF Cinema[R, C] = \"-\"", "  THEN", "    Cinema[R, C] " + AR + " \"X\"", "    OUTPUT \"Booked\"", "  ELSE", "    OUTPUT \"Taken\"", "ENDIF"],
         "after": "<ul><li>The program shows <code>Taken</code>, because row 1, seat 2 already holds X.</li><li>Change <code>c</code> to 0 and run it again: it shows <code>Booked</code>.</li></ul>",
         "cheat": [{"code": "if grid[r][c] == \"-\":", "say": "Read a cell before you change it."}]},
        tf("len(grid[0]) gives the number of rows.", False,
           "len(grid[0]) counts the cells in the first row, which is the number of columns. len(grid) gives the rows."),
        fill("Complete the booking check.",
             ["[[if]] cinema[r][c] [[==]] \"-\":", "    cinema[r][c] = \"X\"", "[[else]]:", "    print(\"Taken\")"],
             ["=", "elif", "while"],
             "if reads the cell and compares it with == . else runs when the seat is not free."),
        task("Spot the bug: the swapped indexes",
             "<p>This program should book row 1, seat 2, then show <code>['-', '-', 'X']</code>. Instead it crashes. Find the bug and fix it.</p>",
             SMALL + ["r = 1", "c = 2", "cinema[c][r] = \"X\"", "print(cinema[1])"],
             "Which index should come first: the row or the column? There is no row 2 in this cinema.",
             SMALL + ["r = 1", "c = 2", "cinema[r][c] = \"X\"", "print(cinema[1])"],
             checks=[has("['-', '-', 'X']")]),
        task("Your turn: plant a seed",
             "<p>A garden has 2 rows of 4 beds. Each bed holds the number of seeds planted, starting at 0.</p><ul><li>Put <code>5</code> seeds in the last bed of row 1.</li><li>Show row 1.</li><li>Show <code>Rows: </code> and the number of rows.</li><li>Show <code>Columns: </code> and the number of columns.</li></ul><p>Use <code>len</code> for the rows and columns.</p>",
             ["plot = [", "    [0, 0, 0, 0],", "    [0, 0, 0, 0]", "]", "# Plant 5 seeds, then show", ""],
             "The last bed of row 1 is plot[1][3]. Then print(plot[1]). Use len(plot) and len(plot[0]).",
             ["plot = [", "    [0, 0, 0, 0],", "    [0, 0, 0, 0]", "]", "plot[1][3] = 5", "print(plot[1])", "print(\"Rows:\", len(plot))", "print(\"Columns:\", len(plot[0]))"],
             checks=[has("[0, 0, 0, 5]"), has("Rows 2"), has("Columns 4"),
                     code_has(r"len\(plot\)", "Uses len(plot)", "Count the rows with len(plot)."),
                     code_has(r"len\(plot\[0\]\)", "Uses len(plot[0])", "Count the columns with len(plot[0]).")]),
    ]}

# ---------------------------------------------------------------- Lesson 3
G23 = ["g = [", "    [1, 2, 3],", "    [4, 5, 6]", "]"]
NEST = ["for r in range(len(g)):", "    for c in range(len(g[0])):"]
L3 = {
    "id": "looping-through-a-grid",
    "title": "Looping Through a Grid",
    "summary": "Visit every cell with one loop inside another: the rows on the outside and the columns on the inside.",
    "steps": [
        {"type": "learn", "title": "Visit every cell",
         "html": "<p>To do something to every cell, you need two loops, one inside the other.</p><!--term--><!--term--><p>So the program visits row 0 from left to right, then row 1 from left to right.</p>",
         "terms": [{"word": "Outer loop", "say": "The loop on the outside. It runs once for each row.", "eg": "for r in range(rows):", "mark": "r"},
                   {"word": "Inner loop", "say": "The loop inside. It runs through every column for each row.", "eg": "for c in range(cols):", "mark": "c"}],
         "code": G23 + NEST + ["        print(g[r][c])"],
         "pseudo": ["FOR R " + AR + " 1 TO 2", "  FOR C " + AR + " 1 TO 3", "    OUTPUT G[R, C]", "  NEXT C", "NEXT R"],
         "after": "<ul><li>The program shows 1 to 6, one number on each line.</li><li>The inner loop is indented inside the outer loop.</li><li><code>print</code> is indented again, inside the inner loop.</li></ul>",
         "cheat": [{"code": "for r in range(len(g)):", "say": "Outer loop: once for each row."}, {"code": "for c in range(len(g[0])):", "say": "Inner loop: every column in that row."}],
         "image": img("grid-loop-order", "A grid of 2 rows and 3 columns holding 1 to 6. Numbered arrows show the order the loops visit the cells: along row 0 from left to right, then back to the start of row 1 and along it. The outer loop picks the row, r = 0 then r = 1. The inner loop goes along it, c = 0, 1, 2", 460)},
        {"type": "learn", "title": "Print it as a grid",
         "html": "<p>One number per line does not look like a grid. Two small changes fix it.</p><ul><li><code>end=\" \"</code> puts a space after each value instead of a new line.</li><li>An empty <code>print()</code> after the inner loop starts the next row on a new line.</li></ul>",
         "code": G23 + NEST + ["        print(g[r][c], end=\" \")", "    print()"],
         "after": "<ul><li>The program shows <code>1 2 3</code> on one line and <code>4 5 6</code> on the next.</li><li><code>print()</code> lines up with the inner <code>for</code>, so it runs once for each row.</li></ul>",
         "cheat": [{"code": "print(x, end=\" \")", "say": "Stay on the same line."}, {"code": "print()", "say": "After the inner loop: start a new line."}],
         "image": img("grid-print-rows", "The code that prints a grid. print(g[r][c], end=\" \") runs inside the inner loop and keeps the values on one line with spaces. print() lines up with the inner loop, so it runs after each row and starts a new line. The output is 1 2 3, then 4 5 6 on the next line", 460)},
        quiz("A grid has 3 rows and 4 columns. How many times does the code inside the inner loop run?",
             ["12", "7", "4", "3"],
             "The inner loop runs 4 times for each row, and there are 3 rows: 3 \u00d7 4 = 12."),
        predict(["for r in range(2):", "    for c in range(2):", "        print(r, c)"],
                ["0 0, then 0 1, then 1 0, then 1 1", "0 0, then 1 0, then 0 1, then 1 1", "0 0, then 1 1", "0 1, then 1 0"],
                "r stays 0 while c goes 0, 1. Then r becomes 1 and c goes 0, 1 again. The inner loop finishes before r changes."),
        {"type": "learn", "title": "Loop over the rows themselves",
         "html": "<p>When you only need to read each value, you can loop over the rows and then over the values in each row. There are no indexes to get wrong.</p><p>Use <code>range</code> with <code>r</code> and <code>c</code> when you need the position, for example to change a cell.</p>",
         "remember": ["The outer loop goes through the rows.",
                      "The inner loop goes through the columns.",
                      "The inner loop finishes before the outer loop moves on."],
         "code": G23 + ["for row in g:", "    for x in row:", "        print(x, end=\" \")", "    print()"],
         "after": "<ul><li>The output is the same: <code>1 2 3</code>, then <code>4 5 6</code>.</li><li><code>row</code> is a whole row. <code>x</code> is one value in it.</li></ul>",
         "cheat": [{"code": "for row in g:", "say": "Take each row in turn."}, {"code": "for x in row:", "say": "Take each value in that row."}]},
        tf("The inner loop goes through all its columns before the outer loop moves to the next row.", True,
           "That is why the cells are visited along row 0 first, then along row 1."),
        fill("Complete the loops so every cell is shown.",
             G23 + ["rows = [[len]](g)", "cols = len(g[0])", "for r in range(rows):", "    [[for]] c in range(cols):", "        print(g[r][c])"],
             ["1", "while", "int"],
             "len(g) counts the rows. len(g[0]) counts the columns. The inner loop is another for loop, inside the outer one."),
        task("Spot the bug: the missing column",
             "<p>This program should show <code>1 2 3</code> and then <code>4 5 6</code>. But the 3 and the 6 are missing. Find the bug and fix it.</p>",
             G23 + ["for r in range(len(g)):", "    for c in range(len(g)):", "        x = g[r][c]", "        print(x, end=\" \")", "    print()"],
             "len(g) is the number of rows: 2. How many columns are there, and how do you count them?",
             G23 + NEST + ["        x = g[r][c]", "        print(x, end=\" \")", "    print()"],
             checks=[has("1 2 3"), has("4 5 6")]),
        task("Your turn: count the bookings",
             "<p>Some cinema seats are booked with <code>X</code>. Write a program that:</p><ul><li>uses two loops to visit every seat</li><li>adds 1 to a counter for every <code>X</code></li><li>shows <code>Booked: </code> and the count</li></ul><p>Submit looks for <code>Booked: 4</code>.</p>",
             ["cinema = [", "    [\"X\", \"-\", \"X\", \"-\"],", "    [\"-\", \"-\", \"X\", \"-\"],", "    [\"X\", \"-\", \"-\", \"-\"]", "]", "# Count the X seats", ""],
             "Set booked = 0 before the loops. Inside the inner loop, if the seat == \"X\", add 1. Print after both loops.",
             ["cinema = [", "    [\"X\", \"-\", \"X\", \"-\"],", "    [\"-\", \"-\", \"X\", \"-\"],", "    [\"X\", \"-\", \"-\", \"-\"]", "]", "booked = 0", "for row in cinema:", "    for seat in row:", "        if seat == \"X\":", "            booked = booked + 1", "print(\"Booked:\", booked)"],
             checks=[has("Booked 4"), NESTED]),
    ]}

# ---------------------------------------------------------------- Lesson 4
STEPS = ["names = [\"Zoe\", \"Raj\", \"Mia\"]", "steps = [", "    [4, 6, 5, 7, 3],", "    [5, 2, 6, 4, 5],", "    [7, 5, 8, 6, 4]", "]"]
ROW_TOTALS = ["for r in range(3):", "    total = 0", "    for x in steps[r]:", "        total = total + x", "    print(names[r], total)"]
L4 = {
    "id": "row-and-column-totals",
    "title": "Row and Column Totals",
    "summary": "Add up each row and each column of a grid, and put the total back to 0 in the right place.",
    "steps": [
        {"type": "learn", "title": "Total one row",
         "html": "<p>Three friends wear step counters for 5 days. Each row is one friend. Each column is one day. The numbers are thousands of steps.</p><!--term--><p>The names are in a parallel array, so <code>names[0]</code> goes with <code>steps[0]</code>.</p>",
         "terms": [{"word": "Row total", "say": "Everything in one row added up.", "eg": "total = total + grid[r][c]", "mark": "grid[r][c]"}],
         "code": STEPS + ["total = 0", "for x in steps[0]:", "    total = total + x", "print(names[0], total)"],
         "pseudo": ["Total " + AR + " 0", "FOR C " + AR + " 1 TO 5", "  Total " + AR + " Total +", "    Steps[1, C]", "NEXT C"],
         "after": "<ul><li>The program shows <code>Zoe 25</code>: 4 + 6 + 5 + 7 + 3.</li><li>It uses one loop, because it only adds up one row.</li></ul>",
         "cheat": [{"code": "for x in steps[0]:", "say": "Loop along one row."}],
         "image": img("grid-row-totals", "The step counter grid: Zoe 4, 6, 5, 7, 3; Raj 5, 2, 6, 4, 5; Mia 7, 5, 8, 6, 4. An arrow runs along each row to its total at the end: Zoe 25, Raj 22, Mia 30", 450)},
        {"type": "learn", "title": "A total for every row",
         "html": "<p>Put the row total inside an outer loop to get every friend's total.</p><p>The key line is <code>total = 0</code>. It goes inside the outer loop, before the inner loop, so each friend starts again from 0.</p>",
         "code": STEPS + ROW_TOTALS,
         "after": "<ul><li>The program shows <code>Zoe 25</code>, <code>Raj 22</code> and <code>Mia 30</code>.</li><li>The total is printed after the inner loop, once per row.</li></ul>",
         "cheat": [{"code": "total = 0", "say": "Row totals: reset inside the outer loop."}],
         "image": img("grid-reset-total", "Where total = 0 goes. On the left, inside the outer loop: each row starts at 0, giving Zoe 25, Raj 22, Mia 30. On the right, before both loops: the total never goes back to 0 and keeps growing, giving Zoe 25, Raj 47, Mia 77", 470)},
        quiz("Why is total = 0 inside the outer loop, not before it?",
             ["So each row's total starts again from 0", "Because Python needs it there", "So the inner loop runs faster", "So the last row is skipped"],
             "Each time the outer loop moves to a new row, the total goes back to 0. Otherwise each row would add on to the last one."),
        {"type": "learn", "title": "Column totals",
         "html": "<p>How many steps did all three friends do on each day? That is a column total.</p><!--term--><p>Now the column loop goes on the outside. The inner loop goes down through the rows and takes the same column from each one.</p>",
         "terms": [{"word": "Column total", "say": "Everything in one column added up. You swap the loops for this.", "eg": "total = total + row[c]", "mark": "row[c]"}],
         "remember": ["Set the total back to 0 inside the outer loop, before the inner loop.",
                      "For column totals, put the column loop on the outside."],
         "code": STEPS[1:] + ["for c in range(5):", "    total = 0", "    for row in steps:", "        total = total + row[c]", "    print(\"Day\", c + 1, total)"],
         "pseudo": ["FOR C " + AR + " 1 TO 5", "  Total " + AR + " 0", "  FOR R " + AR + " 1 TO 3", "    Total " + AR + " Total +", "      Steps[R, C]", "  NEXT R", "  OUTPUT Total", "NEXT C"],
         "after": "<ul><li>The program shows <code>Day 1 16</code> up to <code>Day 5 12</code>.</li><li><code>row[c]</code> takes column <code>c</code> from each row in turn.</li><li>Day numbers start at 1 for people, so the program shows <code>c + 1</code>.</li></ul>",
         "cheat": [{"code": "for c in range(5):", "say": "Column totals: columns on the outside."}, {"code": "total = total + row[c]", "say": "Take column c from each row."}],
         "image": img("grid-column-totals", "The same step counter grid with an arrow down each column to a total underneath: Day 1 16, Day 2 13, Day 3 19, Day 4 17, Day 5 12. For column totals, the column loop is on the outside and the inner loop goes down the rows", 450)},
        predict(["g = [[1, 2], [3, 4]]", "for c in range(2):", "    total = 0", "    for row in g:", "        total = total + row[c]", "    print(total)"],
                ["4, then 6", "3, then 7", "10", "1, then 2"],
                "The outer loop is the column. Column 0 holds 1 and 3, so 4. Column 1 holds 2 and 4, so 6."),
        fill("Complete the column totals.",
             ["for c in range(5):", "    total = [[0]]", "    for row in [[steps]]:", "        total = total + [[row]][c]"],
             ["1", "names", "x"],
             "Each column starts at 0. The inner loop takes every row of steps, and row[c] picks this column from it."),
        tf("For column totals, the column loop goes on the outside.", True,
           "The outer loop picks a column. The inner loop goes down every row and adds that column's value."),
        task("Spot the bug: the totals that keep growing",
             "<p>This program should show <code>Zoe 25</code>, <code>Raj 22</code> and <code>Mia 30</code>. But Raj and Mia get far too many steps. Find the bug and fix it.</p>",
             STEPS + ["total = 0", "for r in range(3):", "    for x in steps[r]:", "        total = total + x", "    print(names[r], total)"],
             "Where does the total go back to 0? It needs to happen once for every row.",
             STEPS + ROW_TOTALS,
             checks=[has("Zoe 25"), has("Raj 22"), has("Mia 30")]),
        task("Your turn: quiz marks",
             "<p>Three students did a quiz with 4 questions. Each row holds one student's marks. Write a program that:</p><ul><li>shows each student's name and total, for example <code>Ana 8</code></li><li>adds every mark into a class total</li><li>shows <code>Class: </code> and the class total at the end</li></ul>",
             ["names = [\"Ana\", \"Ben\", \"Cy\"]", "marks = [", "    [2, 1, 3, 2],", "    [3, 3, 2, 1],", "    [1, 2, 2, 3]", "]", "# Row totals, then class total", ""],
             "Set whole = 0 before both loops. Inside the outer loop, set total = 0. Add each mark to both. Print total after the inner loop, and whole at the end.",
             ["names = [\"Ana\", \"Ben\", \"Cy\"]", "marks = [", "    [2, 1, 3, 2],", "    [3, 3, 2, 1],", "    [1, 2, 2, 3]", "]", "whole = 0", "for r in range(3):", "    total = 0", "    for x in marks[r]:", "        total = total + x", "    print(names[r], total)", "    whole = whole + total", "print(\"Class:\", whole)"],
             checks=[has("Ana 8"), has("Ben 9"), has("Cy 8"), has("Class 25"), NESTED]),
    ]}

# ---------------------------------------------------------------- Lesson 5
SEARCH = ["for r in range(3):", "    for c in range(3):", "        if seats[r][c] == who:", "            found = True", "            row = r", "            col = c"]
SAY = ["if found:", "    print(\"Row\", row + 1)", "    print(\"Seat\", col + 1)", "else:", "    print(\"Not here\")"]
ROOM = ["room = [", "    [\"Ava\", \"Ben\", \"Cal\"],", "    [\"Dev\", \"Eli\", \"Fay\"],", "    [\"Gus\", \"Hal\", \"Ivy\"]", "]"]
MAP = ["grid = [", "    [\"sand\", \"palm\", \"rock\"],", "    [\"crab\", \"gold\", \"sand\"],", "    [\"rock\", \"shell\", \"palm\"]", "]"]
L5 = {
    "id": "build-and-search-a-grid",
    "title": "Build and Search a Grid",
    "summary": "Build an empty grid one row at a time, then search it and save the row and column of what you find.",
    "steps": [
        {"type": "learn", "title": "Build a grid with loops",
         "html": "<p>Typing out a big grid takes a long time. Loops can build it for you.</p><ul><li>The inner loop builds one row with <code>append</code>.</li><li>The outer loop adds each finished row to the grid.</li></ul>",
         "code": ["board = []", "for r in range(3):", "    row = []", "    for c in range(4):", "        row.append(\"-\")", "    board.append(row)", "print(board[0])", "print(len(board))"],
         "pseudo": ["FOR R " + AR + " 1 TO 3", "  FOR C " + AR + " 1 TO 4", "    Board[R, C] " + AR + " \"-\"", "  NEXT C", "NEXT R"],
         "after": "<ul><li>The program shows <code>['-', '-', '-', '-']</code>, then <code>3</code>.</li><li><code>row = []</code> is inside the outer loop, so every row is a new list.</li><li>In pseudocode the array is declared first, so the loops just fill in each cell.</li></ul>",
         "cheat": [{"code": "row.append(\"-\")", "say": "Build one row, cell by cell."}, {"code": "board.append(row)", "say": "Add the finished row to the grid."}],
         "image": img("grid-build", "Building a grid row by row. The inner loop appends a dash four times to make one row. The outer loop then appends that row to board. After three times round the outer loop, board holds 3 rows of 4 dashes", 470)},
        quiz("This code builds a grid with for r in range(2) on the outside and for c in range(5) on the inside. How many cells does it make?",
             ["10", "7", "5", "2"],
             "2 rows with 5 cells in each: 2 \u00d7 5 = 10."),
        {"type": "learn", "title": "Search a grid",
         "html": "<p>Where does Hal sit? A search in a grid works like a linear search, but it needs two loops.</p><p>When it finds a match, it sets the flag and saves both the row and the column.</p>",
         "code": SEATS + ["who = \"Hal\"", "found = False"] + SEARCH + SAY,
         "pseudo": ["Found " + AR + " FALSE", "FOR R " + AR + " 1 TO 3", "  FOR C " + AR + " 1 TO 3", "    IF Seats[R, C] = Who", "      THEN", "        Found " + AR + " TRUE", "        Row " + AR + " R", "        Col " + AR + " C", "    ENDIF", "  NEXT C", "NEXT R"],
         "after": "<ul><li>The program shows <code>Row 3</code> and <code>Seat 2</code>.</li><li>Hal is at index [2][1], but people count from 1, so the program adds 1 to each.</li><li>Change <code>who</code> to <code>Zak</code> and it shows <code>Not here</code>.</li></ul>",
         "cheat": [{"code": "row = r", "say": "Save the row of the match."}, {"code": "col = c", "say": "Save the column of the match."}],
         "image": img("grid-search", "Searching the seating plan for Hal. The loops check the cells in order, row by row: Ava, Ben, Cal, Dev, Eli, Fay, Gus, then Hal. At Hal, found becomes True and the program saves row = 2 and col = 1. People count from 1, so it shows Row 3, Seat 2", 470)},
        predict(["g = [[4, 7], [7, 2]]", "for r in range(2):", "    for c in range(2):", "        if g[r][c] == 7:", "            print(r, c)"],
                ["0 1, then 1 0", "0 1", "1 0", "1 0, then 0 1"],
                "The loops go along row 0 first, so they find the 7 at 0 1. Then they go along row 1 and find the 7 at 1 0."),
        {"type": "learn", "title": "Why save the row and column?",
         "html": "<p>After the loops end, <code>r</code> and <code>c</code> hold the last cell visited, not the match. That is why the search copies them into <code>row</code> and <code>col</code> at the moment it finds the value.</p>",
         "remember": ["Build a grid one row at a time with <code>append</code>.",
                      "Save both the row and the column when you find something."],
         "code": ["g = [[4, 7], [5, 2]]", "for r in range(2):", "    for c in range(2):", "        if g[r][c] == 7:", "            row = r", "            col = c", "print(row, col)", "print(r, c)"],
         "after": "<ul><li>The first line shows <code>0 1</code>: where the 7 is.</li><li>The second line shows <code>1 1</code>: the last cell the loops visited.</li></ul>",
         "image": img("grid-save-position", "A grid holding 4, 7 in row 0 and 5, 2 in row 1. The 7 is found at row 0, column 1, and the program saves row = 0 and col = 1. The loops keep going to the last cell, so after the loops r = 1 and c = 1, which is the 2, not the 7", 450)},
        tf("After the loops end, r and c still point at the match.", False,
           "The loops keep going after the match, so r and c end on the last cell. Save the position in other variables when you find it."),
        fill("Complete the code that builds a 2 by 3 grid of zeros.",
             ["grid = []", "for r in range(2):", "    [[row]] = []", "    for c in range([[3]]):", "        row.[[append]](0)", "    grid.append([[row]])"],
             ["2", "add", "grid"],
             "Each row starts as an empty list. The inner loop runs 3 times and appends a 0 each time. Then the finished row is appended to grid."),
        task("Spot the bug: the flag that forgets",
             "<p>Cal is in the room, so this program should show <code>In the room</code>. It shows <code>Not here</code>. Find the bug and fix it.</p>",
             ROOM + ["who = \"Cal\"", "for r in range(3):", "    found = False", "    for c in range(3):", "        if room[r][c] == who:", "            found = True", "if found:", "    print(\"In the room\")", "else:", "    print(\"Not here\")"],
             "Where is found set to False? Trace it: what happens to found when the outer loop moves on to row 1?",
             ROOM + ["who = \"Cal\"", "found = False", "for r in range(3):", "    for c in range(3):", "        if room[r][c] == who:", "            found = True", "if found:", "    print(\"In the room\")", "else:", "    print(\"Not here\")"],
             checks=[has("In the room"), lacks("Not here")]),
        task("Your turn: treasure map",
             "<p>A treasure map is stored as a grid. Write a program that:</p><ul><li>asks <code>Find: </code> and stores the answer</li><li>searches the grid with two loops</li><li>shows <code>Row </code> and <code>Column </code> with the position, counting from 1</li><li>shows <code>Not on the map</code> if it is not there</li></ul><p>Submit runs two tests: <code>gold</code>, and something that is not on the map.</p>",
             MAP + ["# Ask, search, show", ""],
             "Set found = False before the loops. When grid[r][c] == want, save row = r and col = c. After the loops, print row + 1 and col + 1.",
             MAP + ["want = input(\"Find: \")", "found = False", "for r in range(3):", "    for c in range(3):", "        if grid[r][c] == want:", "            found = True", "            row = r", "            col = c", "if found:", "    print(\"Row\", row + 1)", "    print(\"Column\", col + 1)", "else:", "    print(\"Not on the map\")"],
             checks=[NESTED],
             tests=[{"name": "Something on the map", "inputs": ["gold"], "checks": [has("Row 2"), has("Column 2"), lacks("Not on the map")]},
                    {"name": "Something not on the map", "inputs": ["boat"], "checks": [has("Not on the map"), lacks("Row")]}]),
    ]}

# ---------------------------------------------------------------- Lesson 6
TEMPS = ["temps = [", "    [-4, -2, -7],", "    [-5, -3, -6]", "]"]
T1 = ["g = [[2, 4], [1, 3]]", "total = 0", "for r in range(2):", "    for c in range(2):", "        total = total + g[r][c]", "print(total)"]
L6 = {
    "id": "tracing-2d-arrays",
    "title": "Tracing 2D Arrays",
    "summary": "Dry run nested loops on a grid in a trace table, the way exam questions ask.",
    "steps": [
        {"type": "learn", "title": "Trace a nested loop",
         "html": "<p>Exam questions often give a grid and nested loops, then ask for a trace table. Give the outer variable, the inner variable and the total a column each.</p><p>Work slowly. The inner variable changes on every row of the table. The outer one changes only when a row of the grid is finished.</p>",
         "remember": ["In a trace table, the inner loop's variable changes on every line.",
                      "The outer loop's variable only changes when a row ends."],
         "code": T1,
         "pseudo": ["Total " + AR + " 0", "FOR R " + AR + " 1 TO 2", "  FOR C " + AR + " 1 TO 2", "    Total " + AR + " Total +", "      G[R, C]", "  NEXT C", "NEXT R", "OUTPUT Total"],
         "after": "<ul><li>The program shows <code>10</code>: 2 + 4 + 1 + 3.</li><li>In the trace, <code>c</code> goes 0, 1, 0, 1. <code>r</code> goes 0, then 1.</li></ul>",
         "image": img("trace-nested", "A trace table for adding up a 2 by 2 grid holding 2, 4 in row 0 and 1, 3 in row 1. Columns r, c, total and OUTPUT. Rows: total 0; r 0, c 0, total 2; c 1, total 6; r 1, c 0, total 7; c 1, total 10; output 10. The inner variable c changes on every row; the outer variable r changes only when a row of the grid ends", 470)},
        trace("Fill in the trace table for this program. The first row is done for you.",
              T1, ["r", "c", "total", "OUTPUT"],
              [["", "", "0", ""], ["0", "0", "2", None], ["", "1", "6", None], ["1", "0", "7", None], ["", "1", "10", None], [None, None, None, "10"]],
              "r stays 0 while c goes 0, 1, adding 2 then 4. Then r becomes 1 and c starts again at 0, adding 1 then 3. The total ends at 10.",
              html="<p>Type a value in each box. Leave a box empty when nothing changes there.</p>"),
        quiz("In a trace table for nested loops, which variable changes on almost every row?",
             ["The inner loop's variable", "The outer loop's variable", "The name of the grid", "The OUTPUT column"],
             "The inner loop runs all the way through for each row of the grid, so its variable changes every time round."),
        trace("Trace these row totals. Watch where total goes back to 0.",
              ["g = [[5, 1], [2, 6]]", "for r in range(2):", "    total = 0", "    for c in range(2):", "        total = total + g[r][c]", "    print(total)"],
              ["r", "c", "total", "OUTPUT"],
              [["0", "", "0", ""], ["", "0", "5", ""], ["", "1", "6", "6"], ["1", "", "0", ""], ["", "0", "2", ""], ["", "1", "8", "8"]],
              "Row 0: total starts at 0, then 5, then 6, and 6 is printed. Row 1: total goes back to 0, then 2, then 8, and 8 is printed.",
              pseudo=["FOR R " + AR + " 1 TO 2", "  Total " + AR + " 0", "  FOR C " + AR + " 1 TO 2", "    Total " + AR + " Total +", "      G[R, C]", "  NEXT C", "  OUTPUT Total", "NEXT R"]),
        predict(["g = [[3, 1], [2, 5]]", "big = g[0][0]", "for row in g:", "    for x in row:", "        if x > big:", "            big = x", "print(big)"],
                ["5", "3", "1", "2"],
                "big starts as the first value, 3. Only 5 is bigger, so big ends as 5."),
        trace("Trace this count. It only adds 1 for values over 5.",
              ["g = [[7, 2], [6, 9]]", "count = 0", "for r in range(2):", "    for c in range(2):", "        if g[r][c] > 5:", "            count = count + 1", "print(count)"],
              ["r", "c", "count", "OUTPUT"],
              [["", "", "0", ""], ["0", "0", "1", None], ["", "1", "", None], ["1", "0", "2", None], ["", "1", "3", None], [None, None, None, "3"]],
              "7 is over 5, so count is 1. 2 is not, so count does not change. 6 and 9 are both over 5, so count becomes 2, then 3."),
        tf("In a trace table, the outer loop's variable changes on every line.", False,
           "The outer variable only changes when the inner loop has finished a whole row."),
        task("Spot the bug: the warm winter",
             "<p>This program finds the warmest temperature in a grid of winter readings. It should show <code>Warmest: -2</code>, but it shows <code>Warmest: 0</code>. Trace it to find the bug, then fix it.</p>",
             TEMPS + ["warm = 0", "for row in temps:", "    for t in row:", "        if t > warm:", "            warm = t", "print(\"Warmest:\", warm)"],
             "Every reading is below 0. Is any of them bigger than the starting value of warm? Start warm at the first value in the grid instead.",
             TEMPS + ["warm = temps[0][0]", "for row in temps:", "    for t in row:", "        if t > warm:", "            warm = t", "print(\"Warmest:\", warm)"],
             checks=[has("Warmest -2"), lacks("Warmest 0")]),
        task("Your turn: the coldest reading",
             "<p>Use the same winter readings. Write a program that finds the <strong>coldest</strong> temperature and where it is.</p><ul><li>Show <code>Coldest: </code> and the temperature.</li><li>Show <code>Row </code> and <code>Column </code> with its position, counting from 1.</li></ul><p>Trace it on paper first if you like. Submit looks for <code>Coldest: -7</code>, <code>Row 1</code> and <code>Column 3</code>.</p>",
             TEMPS + ["# Find the coldest and where", ""],
             "Start cold = temps[0][0], row = 0 and col = 0. Use range loops so you have r and c. When temps[r][c] < cold, save the value, r and c.",
             TEMPS + ["cold = temps[0][0]", "row = 0", "col = 0", "for r in range(2):", "    for c in range(3):", "        if temps[r][c] < cold:", "            cold = temps[r][c]", "            row = r", "            col = c", "print(\"Coldest:\", cold)", "print(\"Row\", row + 1)", "print(\"Column\", col + 1)"],
             checks=[has("Coldest -7"), has("Row 1"), has("Column 3"), NESTED]),
    ]}

# ---------------------------------------------------------------- Lesson 7
B_ROWS = ["b = [", "    [\"X\", \"O\", \"-\"],", "    [\"X\", \"O\", \"-\"],", "    [\"X\", \"-\", \"O\"]", "]", "won = False", "for i in range(3):", "    n = 0"]
B_END = ["if won:", "    print(\"X wins\")", "else:", "    print(\"No winner\")"]
GAME = [
    "board = [",
    "    [\"-\", \"-\", \"-\"],",
    "    [\"-\", \"-\", \"-\"],",
    "    [\"-\", \"-\", \"-\"]",
    "]",
    "",
    "def show():",
    "    for row in board:",
    "        print(row)",
    "",
    "def valid(r, c):",
    "    if r < 0 or r > 2:",
    "        return False",
    "    if c < 0 or c > 2:",
    "        return False",
    "    return board[r][c] == \"-\"",
    "",
    "def wins(p):",
    "    b = board",
    "    for i in range(3):",
    "        rw = 0",
    "        cl = 0",
    "        for j in range(3):",
    "            if b[i][j] == p:",
    "                rw = rw + 1",
    "            if b[j][i] == p:",
    "                cl = cl + 1",
    "        if rw == 3 or cl == 3:",
    "            return True",
    "    d1 = 0",
    "    d2 = 0",
    "    for i in range(3):",
    "        if b[i][i] == p:",
    "            d1 = d1 + 1",
    "        if b[i][2 - i] == p:",
    "            d2 = d2 + 1",
    "    return d1 == 3 or d2 == 3",
    "",
    "player = \"X\"",
    "moves = 0",
    "won = False",
    "while moves < 9 and not won:",
    "    show()",
    "    print(player, \"to play\")",
    "    row = input(\"Row: \")",
    "    col = input(\"Col: \")",
    "    r = int(row) - 1",
    "    c = int(col) - 1",
    "    if valid(r, c):",
    "        board[r][c] = player",
    "        moves = moves + 1",
    "        won = wins(player)",
    "        if not won:",
    "            if player == \"X\":",
    "                player = \"O\"",
    "            else:",
    "                player = \"X\"",
    "    else:",
    "        print(\"Try again\")",
    "show()",
    "if won:",
    "    print(player, \"wins!\")",
    "else:",
    "    print(\"Draw\")",
]


def moves(*pairs):
    """Row and column inputs, counting from 1: moves((1, 1), (2, 2)) -> ["1", "1", "2", "2"]."""
    return [str(n) for p in pairs for n in p]


L7 = {
    "id": "2d-arrays-quiz-and-project",
    "title": "Section 7 Quiz and Project",
    "summary": "Check what you know about 2D arrays, nested loops and grid totals. Then build two-player noughts and crosses.",
    "steps": [
        {"type": "learn", "title": "Section 7 review",
         "html": "<p>Time to check what you have learned in Section 7.</p><ol><li>Answer three quiz questions.</li><li>Complete a trace table.</li><li>See how to check for a winner.</li><li>Complete a program with gaps and find a bug.</li><li>Build the section project: noughts and crosses.</li></ol><p>If you get stuck, go back to the lesson and read it again.</p>",
         "cheat": [{"code": "grid[r][c]  rows  columns  totals", "say": "The skills from Section 7."}]},
        quiz("A grid has 4 rows and 6 columns. What is len(grid[0])?", ["6", "4", "24", "0"],
             "grid[0] is the first row, and each row holds 6 values, one for each column."),
        tf("grid[2][0] is the first cell in the third row.", True,
           "Row index 2 is the third row, because Python counts from 0. Column index 0 is its first cell."),
        predict(["b = [", "    [\"X\", \"O\", \"X\"],", "    [\"O\", \"X\", \"O\"],", "    [\"-\", \"-\", \"X\"]", "]", "print(b[0][0], b[1][1], b[2][2])"],
                ["X X X", "X O X", "X X -", "X O -"],
                "[0][0], [1][1] and [2][2] run from the top left corner to the bottom right corner. All three hold X."),
        trace("Trace this program. It adds up one line of the grid.",
              ["g = [", "    [1, 2, 3],", "    [4, 5, 6],", "    [7, 8, 9]", "]", "d = 0", "for i in range(3):", "    d = d + g[i][i]", "print(d)"],
              ["i", "d", "OUTPUT"],
              [["", "0", ""], ["0", "1", None], ["1", "6", None], ["2", "15", None], [None, None, "15"]],
              "g[i][i] uses the same number for the row and the column: g[0][0] is 1, g[1][1] is 5, g[2][2] is 9. 1 + 5 + 9 = 15."),
        {"type": "learn", "title": "Lines that win",
         "html": "<p>In noughts and crosses, a player wins with 3 in a row: across, down or corner to corner.</p><!--term--><p>For the first diagonal, the row and column are the same: <code>b[i][i]</code>. For the other one, the column counts down: <code>b[i][2 - i]</code>.</p>",
         "terms": [{"word": "Diagonal", "say": "A line from corner to corner.", "eg": "board[0][0], board[1][1], board[2][2]", "mark": "[1][1]"}],
         "remember": ["Check all 8 lines: 3 rows, 3 columns and 2 diagonals.",
                      "Count the player's marks on a line. 3 means a win.",
                      "Build and test one part of the game at a time."],
         "code": ["b = [", "    [\"X\", \"O\", \"-\"],", "    [\"O\", \"X\", \"-\"],", "    [\"-\", \"O\", \"X\"]", "]", "d = 0", "for i in range(3):", "    if b[i][i] == \"X\":", "        d = d + 1", "if d == 3:", "    print(\"X wins\")"],
         "pseudo": ["D " + AR + " 0", "FOR I " + AR + " 1 TO 3", "  IF B[I, I] = \"X\"", "    THEN", "      D " + AR + " D + 1", "  ENDIF", "NEXT I"],
         "after": "<ul><li>The program shows <code>X wins</code>: X is on all three cells of the diagonal.</li><li>The same counting idea works for rows and columns.</li></ul>",
         "cheat": [{"code": "b[i][i]", "say": "Diagonal from top left to bottom right."}, {"code": "b[i][2 - i]", "say": "Diagonal from top right to bottom left."}],
         "image": img("ttt-win-lines", "Three noughts and crosses boards showing the 8 winning lines. The first board shows the 3 rows, b[i][0] to b[i][2]. The second shows the 3 columns, b[0][i] to b[2][i]. The third shows the 2 diagonals: b[i][i] from top left to bottom right, and b[i][2 - i] from top right to bottom left", 450)},
        fill("Complete the check for the other diagonal, from top right to bottom left.",
             ["d = 0", "for i in range(3):", "    if b[i][2 - i] [[==]] p:", "        d = [[d + 1]]", "if d == [[3]]:", "    print(p, \"wins\")"],
             ["=", "d - 1", "2"],
             "== compares each cell with the player p. d counts the matches, and 3 matches means the whole diagonal belongs to p."),
        task("Spot the bug: the missed winner",
             "<p>X has three in a column, so this program should show <code>X wins</code>. It shows <code>No winner</code>, because it only checks the rows. Add a column check and fix it.</p>",
             B_ROWS + ["    for j in range(3):", "        if b[i][j] == \"X\":", "            n = n + 1", "    if n == 3:", "        won = True"] + B_END,
             "Add a second counter, m = 0, next to n. Inside the inner loop, b[j][i] goes down column i. Then check if n == 3 or m == 3.",
             B_ROWS + ["    m = 0", "    for j in range(3):", "        if b[i][j] == \"X\":", "            n = n + 1", "        if b[j][i] == \"X\":", "            m = m + 1", "    if n == 3 or m == 3:", "        won = True"] + B_END,
             checks=[has("X wins"), lacks("No winner")]),
        task("Project: noughts and crosses",
             "<p>Build a two-player game of noughts and crosses. The board is made for you.</p><ul><li>Write <code>show()</code> to print the board, one row per line, for example <code>['X', '-', 'O']</code>.</li><li>X goes first. Show whose turn it is, for example <code>X to play</code>.</li><li>Ask <code>Row: </code> and <code>Col: </code>, numbers 1 to 3, and take 1 away from each.</li><li>If the square is off the board or taken, show <code>Try again</code> and ask the same player again.</li><li>After each move, check all 8 lines. Show <code>X wins!</code> or <code>O wins!</code></li><li>After 9 moves with no winner, show <code>Draw</code>.</li></ul><p>Submit plays four games: X wins, O wins, a draw, and one with bad moves.</p>",
             ["board = [", "    [\"-\", \"-\", \"-\"],", "    [\"-\", \"-\", \"-\"],", "    [\"-\", \"-\", \"-\"]", "]", "", "# show(): print the board", "# valid(r, c): on the board", "#   and free?", "# wins(p): check 8 lines", "# The game loop", ""],
             "Build one function at a time and test it. valid needs r and c from 0 to 2 and a \"-\" in the square. wins(p) counts p along each row, column and diagonal. The game loop runs while moves < 9 and not won, and only swaps player after a good move.",
             GAME, project=True,
             image=img("ttt-plan", "A structure diagram for noughts and crosses. The game splits into four parts: show the board (print each row), take a move (ask for a row and column, check it is on the board and free), check for a win (3 rows, 3 columns, 2 diagonals) and end the game (a win, or a draw after 9 moves). The board is a 3 by 3 2D array", 470),
             checks=[code_has(r"\[\s*\w+\s*\]\s*\[\s*\w+\s*\]", "Uses board[r][c]", "Read and change the board with two indexes, like board[r][c]."),
                     code_has(r"\[\s*2\s*-\s*\w+\s*\]", "Checks the second diagonal", "Check the diagonal from top right to bottom left, with b[i][2 - i].")],
             tests=[{"name": "X wins along the top row", "kind": "normal", "inputs": moves((1, 1), (2, 1), (1, 2), (2, 2), (1, 3)),
                     "checks": [has("X to play"), has("X wins"), lacks("O wins"), lacks("Draw")]},
                    {"name": "O wins down a column", "kind": "normal", "inputs": moves((1, 1), (1, 3), (2, 2), (2, 3), (3, 2), (3, 3)),
                     "checks": [has("O wins"), lacks("X wins")]},
                    {"name": "All 9 squares, no winner", "kind": "extreme", "inputs": moves((1, 1), (2, 2), (3, 3), (1, 3), (3, 1), (2, 1), (2, 3), (3, 2), (1, 2)),
                     "checks": [has("Draw"), lacks("wins")]},
                    {"name": "A taken square and one off the board", "kind": "abnormal", "inputs": moves((1, 1), (1, 1), (4, 1), (2, 1), (1, 2), (2, 2), (1, 3)),
                     "checks": [has("Try again"), has("X wins")]}]),
    ]}

SECTION = {"lessons": [L1, L2, L3, L4, L5, L6, L7]}


def long_lines():
    """Code and pseudocode lines longer than MAXLEN characters."""
    out = []
    for l in SECTION["lessons"]:
        for k, st in enumerate(l["steps"]):
            for key in ("code", "pseudo", "starter", "solution"):
                for line in st.get(key) or []:
                    if len(line) > MAXLEN:
                        out.append(f"{l['id']}#{k} {key}: {line!r} ({len(line)})")
    return out


if __name__ == "__main__":
    OUT.write_text(json.dumps(SECTION, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(l["steps"]) for l in SECTION["lessons"])
    print("wrote", OUT, "-", len(SECTION["lessons"]), "lessons,", n, "steps")
    for w in long_lines():
        print("LONG", w)
