"""Writes content/python-course-2/notes-7.json: the Section 7 notes page of Python Course 2 (2D Arrays).
Edit this script and run it again (python3 scripts/make_python2_notes7.py); do not hand-edit the JSON.
Code and pseudocode lines stay at 30 characters or fewer, so they fit a 390px phone screen (use x = g[r][c] to keep lines short).
"trace" entries are trace tables to fill in (engine item F): rows give the right value of every cell, "" = leave empty, None = blank with no box,
the first "given" rows are printed. The script writes the JSON only when:
- every code and pseudocode line is 30 characters or fewer,
- every trace (and every finished table made with checked_table) matches a real Python run (as claude/python-course-2-trace-check.py),
- every example and practice solution runs and shows what its task text promises (RUNS, with the test inputs)."""
import builtins
import contextlib
import io
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "content" / "python-course-2" / "notes-7.json"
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


STATIC = []   # finished tables shown in examples and solutions, checked against a real run like the traces


def checked_table(cid, code, columns, rows):
    """A finished trace table as HTML. The table is also checked against a real run of code."""
    STATIC.append((cid, {"code": code, "columns": columns, "rows": rows}))
    head = "".join(f'<th scope="col">{c}</th>' for c in columns)
    body = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="lesson-table pc-trace-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def grid(name, rows):
    """A 2D array written one row per line, like the lessons: grid("g", ["[1, 2]", "[3, 4]"])."""
    return [f"{name} = ["] + [f"    {r}," for r in rows[:-1]] + [f"    {rows[-1]}", "]"]


TURN = "# Write the Python here"
L = [  # the key word cards of the Section 7 lessons, reused on this page
    term("2D array", "A list that holds other lists, set out in rows and columns.", eg="grid = [[1, 2], [3, 4]]", mark="[[1, 2], [3, 4]]"),
    term("Row", "One line of cells going across.", eg="grid[1]", mark="[1]"),
    term("Column", "One line of cells going down.", eg="grid[0][2], grid[1][2]", mark="[2]"),
    term("Row index", "The first number. It picks the row.", eg="grid[2][0]", mark="[2]"),
    term("Column index", "The second number. It picks the cell in that row.", eg="grid[2][0]", mark="[0]"),
    term("Outer loop", "The loop on the outside. It runs once for each row.", eg="for r in range(rows):", mark="r"),
    term("Inner loop", "The loop inside. It runs through every column for each row.", eg="for c in range(cols):", mark="c"),
    term("Row total", "Everything in one row added up.", eg="total = total + grid[r][c]", mark="grid[r][c]"),
    term("Column total", "Everything in one column added up. You swap the loops for this.", eg="total = total + row[c]", mark="row[c]"),
    term("Diagonal", "A line from corner to corner.", eg="board[0][0], board[1][1], board[2][2]", mark="[1][1]"),
]
T = {t["term"]: t for t in L}

SEATS = grid("seats", ['["Ava", "Ben", "Cal"]', '["Dev", "Eli", "Fay"]', '["Gus", "Hal", "Ivy"]'])
RUNS = []   # (concept id, label, code lines, inputs, texts the output must hold)


def runs(cid, label, code, inputs, *want):
    RUNS.append((cid, label, code, inputs, want))


concepts = []

# 1. Rows and columns ------------------------------------------------------------------------
C = "rows-and-columns"
SNACKS = grid("snacks", ['["crisps", "nuts"]', '["apple", "juice"]'])
CORNERS = grid("g", ["[2, 9, 4]", "[7, 5, 3]", "[6, 1, 8]"])
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Rows and columns",
    "intro": "<p>A <strong>2D array</strong> stores values in a grid, like desks in a classroom. In Python it is a list of lists: "
             "one small list for each row, all inside one big list.</p>",
    "terms": [
        T["2D array"], T["Row"], T["Column"], T["Row index"], T["Column index"],
        term("Cell", "One box in a grid. You find it with its row and its column.", eg="grid[1][2]", mark="[1][2]"),
        term("ARRAY[1:3, 1:3]", "Pseudocode for a grid with rows 1 to 3 and columns 1 to 3. Both start at 1.",
             eg="ARRAY[1:3, 1:3] OF STRING", mark="1:3, 1:3"),
    ],
    "steps": [
        'Write each row as a list: <code>["Ava", "Ben", "Cal"]</code>.',
        "Put all the rows inside one big list. That is a 2D array.",
        "Write each row on its own line, so the code looks like the grid.",
        "To read one cell, give the row index first, then the column index: <code>seats[1][2]</code>.",
        "With only one index you get a whole row: <code>seats[0]</code>.",
        "Python counts rows and columns from 0, so the top left cell is <code>seats[0][0]</code>.",
        "Pseudocode counts from 1 and uses one pair of brackets with a comma: <code>Seats[1, 1]</code>.",
    ],
    "images": [
        img("grid-rows-columns.svg", "The seating plan drawn as a grid of 3 rows and 3 columns: Ava, Ben, Cal in row 0; Dev, Eli, Fay in row 1; Gus, Hal, Ivy "
            "in row 2. Row 1 is shaded across the grid. Column 2 is shaded down the grid. Fay is where they cross: seats[1][2]",
            "A row goes across. A column goes down.", height=470),
        img("grid-lookup.svg", "Finding seats[2][0] in two steps. Step 1: the row index 2 goes down to the bottom row, Gus, Hal, Ivy. Step 2: the column "
            "index 0 goes along that row to the first cell, Gus", "Go down to the row, then along to the cell.", height=450),
        img("grid-index-0-1.svg", "The same 3 by 3 grid numbered two ways. Python numbers the rows and columns 0, 1, 2, and the top left cell is "
            "seats[0][0]. Pseudocode numbers them 1, 2, 3, and the same cell is Seats[1, 1]", "Python starts at 0. Pseudocode starts at 1."),
    ],
    "example": {
        "title": "the seating plan",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>seats[1][2]</code> to <code>seats[2][0]</code> and run it again.</p>",
        "code": SEATS + ["print(seats[1][2])", "print(seats[0])"],
        "pseudo": ["DECLARE Seats :", "  ARRAY[1:3, 1:3] OF STRING", "OUTPUT Seats[2, 3]"],
        "explain": [
            "<code>seats[1][2]</code> is row 1, column 2, so the program shows <code>Fay</code>.",
            "<code>seats[0]</code> has one index, so it shows the whole first row: <code>['Ava', 'Ben', 'Cal']</code>.",
            "In pseudocode the same cell is <code>Seats[2, 3]</code>, because it counts from 1.",
        ],
    },
    "mistakes": [
        {"wrong": "print(seats[3][0])",
         "why": "There are 3 rows, numbered 0, 1 and 2. There is no row 3, so Python gives an IndexError.",
         "right": "print(seats[2][0])"},
        {"wrong": "print(seats[1, 2])",
         "why": "The comma is pseudocode. Python needs two pairs of square brackets.",
         "right": "print(seats[1][2])"},
    ],
    "practice": [
        task("Easy", "Pick a snack",
             "<p>A snack machine has crisps and nuts in row 1, and apple and juice in row 2. "
             "Turn this pseudocode into Python. It should output <code>juice</code>.</p>",
             [TURN, ""],
             SNACKS + ["print(snacks[1][1])"],
             pseudo=["// Snacks is ARRAY[1:2, 1:2]", "OUTPUT Snacks[2, 2]"],
             explain="<p>Pseudocode row 2, column 2 is Python row 1, column 1. Take 1 away from each.</p>"),
        task("Medium", "Add the corners",
             "<p>Add up the four corner cells of the grid. It should output <code>Corners: 20</code>.</p>",
             CORNERS + [""],
             CORNERS + ["top = g[0][0] + g[0][2]", "low = g[2][0] + g[2][2]", 'print("Corners:", top + low)'],
             solution_pseudo=[f"Top {AR} G[1, 1] + G[1, 3]", f"Low {AR} G[3, 1] + G[3, 3]", 'OUTPUT "Corners: ", Top + Low'],
             explain="<p>The corners are row 0 and row 2, column 0 and column 2: 2 + 4 + 6 + 8 = 20. "
                     "Two helper variables keep the lines short.</p>"),
        task("Challenge", "Who sits there?",
             "<p>Ask for a row and a seat, both counting from 1, and output who sits there. "
             "Test it: row 3, seat 2 gives <code>Hal</code>. Row 1, seat 1 gives <code>Ava</code>.</p>",
             SEATS + [""],
             SEATS + ['r = int(input("Row: "))', 'c = int(input("Seat: "))', "print(seats[r - 1][c - 1])"],
             explain="<p>People count from 1 but Python counts from 0, so take 1 away from both numbers.</p>"),
    ],
    "remember": [
        "A 2D array is a list of lists.",
        "Write the row first, then the column.",
        "Python starts at 0, but pseudocode often starts at 1.",
    ],
})
runs(C, "example", concepts[-1]["example"]["code"], [], "Fay", "['Ava', 'Ben', 'Cal']")
runs(C, "Pick a snack", concepts[-1]["practice"][0]["solution"], [], "juice")
runs(C, "Add the corners", concepts[-1]["practice"][1]["solution"], [], "Corners: 20")
runs(C, "Who sits there? 3 2", concepts[-1]["practice"][2]["solution"], ["3", "2"], "Hal")
runs(C, "Who sits there? 1 1", concepts[-1]["practice"][2]["solution"], ["1", "1"], "Ava")

# 2. Reading and changing cells --------------------------------------------------------------
C = "reading-and-changing-cells"
CINEMA = grid("cinema", ['["-", "X", "-"]', '["-", "-", "-"]'])
PARK = grid("park", ["[0, 0, 0, 0, 0]", "[0, 0, 0, 0, 0]", "[0, 0, 0, 0, 0]"])
MAPDOT = grid("m", ['[".", ".", "."]', '[".", ".", "."]'])
BOOK = ['if cinema[r][c] == "-":', '    cinema[r][c] = "X"', '    print("Booked")', "else:", '    print("Taken")', "print(cinema[r])"]
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Reading and changing cells",
    "intro": "<p>You change one cell of a grid the same way as one element of a list, but with two indexes. "
             "<code>len</code> tells you how many rows and columns a grid has.</p>",
    "terms": [
        term("len(grid)", "The number of rows, because the big list holds one list for each row.", eg="rows = len(grid)", mark="len(grid)"),
        term("len(grid[0])", "The number of columns: how many cells are in the first row.", eg="cols = len(grid[0])", mark="grid[0]"),
        term("IndexError", "The error Python gives when an index is past the end of a row or of the grid.", eg="grid[3][0]", mark="[3]"),
    ],
    "steps": [
        'To change a cell, put it on the left of <code>=</code>: <code>cinema[1][2] = "X"</code>.',
        "Only that one cell changes. Every other cell stays the same.",
        "<code>len(cinema)</code> counts the rows.",
        "<code>len(cinema[0])</code> counts the cells in row 0, which is the number of columns. Every row has the same length.",
        "The last row is <code>len(grid) - 1</code>. The last column is <code>len(grid[0]) - 1</code>.",
        "Before you change a cell, read it with <code>if</code> to check it is free.",
        f'In pseudocode, change a cell with an arrow: <code>Cinema[2, 3] {AR} "X"</code>.',
    ],
    "images": [
        img("grid-change.svg", "Before: a cinema of 3 rows and 4 seats, all free, shown as dashes. The line cinema[1][2] = \"X\" changes one cell. After: "
            "row 1, seat 2 holds X and every other seat is still free", "One line changes one cell.", height=470),
        img("grid-len.svg", "A grid of 3 rows and 4 columns. An arrow down the side is labelled len(grid) = 3, the number of rows. An arrow along the top row "
            "is labelled len(grid[0]) = 4, the number of columns", "len counts rows. len of a row counts columns.", height=440),
    ],
    "example": {
        "title": "check before you book",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>c</code> to 1 and <code>r</code> to 0, and run it again.</p>",
        "code": CINEMA + ["r = 1", "c = 0"] + BOOK,
        "pseudo": [f"R {AR} 2", f"C {AR} 1", 'IF Cinema[R, C] = "-"', "  THEN", f'    Cinema[R, C] {AR} "X"', '    OUTPUT "Booked"', "  ELSE",
                   '    OUTPUT "Taken"', "ENDIF"],
        "explain": [
            "Row 1, seat 0 is free, so the program shows <code>Booked</code> and then <code>['X', '-', '-']</code>.",
            "Row 0, seat 1 already holds X, so with those numbers it shows <code>Taken</code>.",
            "In pseudocode <code>R</code> is 2 and <code>C</code> is 1, because it counts from 1.",
        ],
    },
    "mistakes": [
        {"wrong": 'cinema[c][r] = "X"',
         "why": "The row always comes first. With the indexes swapped you change the wrong seat, or get an IndexError.",
         "right": 'cinema[r][c] = "X"'},
        {"wrong": "cols = len(cinema)",
         "why": "len(cinema) counts the rows, not the columns.",
         "right": "cols = len(cinema[0])"},
    ],
    "practice": [
        task("Easy", "Mark the treasure",
             "<p>Turn this pseudocode into Python. Make the grid <code>m</code> first, then show row 2. "
             "It should output <code>['.', '.', 'T']</code>.</p>",
             [TURN, ""],
             MAPDOT + ['m[1][2] = "T"', "print(m[1])"],
             pseudo=["// M is ARRAY[1:2, 1:3]", '// and every cell holds "."', f'M[2, 3] {AR} "T"'],
             explain="<p>Pseudocode row 2, column 3 is Python row 1, column 2. <code>m[1]</code> is the whole second row.</p>"),
        task("Medium", "Count the spaces",
             "<p>A car park has rows of spaces, and 0 means a space is empty. Use <code>len</code> to work out how many spaces there are. "
             "It should output <code>Spaces: 15</code>. Then add a row and run it again: it should show 20.</p>",
             PARK + [""],
             PARK + ["rows = len(park)", "cols = len(park[0])", 'print("Spaces:", rows * cols)'],
             solution_pseudo=[f"Rows {AR} 3", f"Cols {AR} 5", 'OUTPUT "Spaces: ", Rows * Cols'],
             explain="<p>3 rows times 5 columns is 15. With <code>len</code>, the answer changes by itself when the grid changes.</p>"),
        task("Challenge", "Book a seat",
             "<p>Ask for a row and a seat, both counting from 1. If the seat holds <code>-</code>, put <code>X</code> in it and output "
             "<code>Booked</code>. If not, output <code>Taken</code>. Then show that row. "
             "Test it: row 1, seat 2 gives <code>Taken</code>. Row 2, seat 3 gives <code>Booked</code> and <code>['-', '-', 'X']</code>.</p>",
             CINEMA + [""],
             CINEMA + ['r = int(input("Row: ")) - 1', 'c = int(input("Seat: ")) - 1'] + BOOK,
             solution_pseudo=["INPUT R, C", 'IF Cinema[R, C] = "-"', "  THEN", f'    Cinema[R, C] {AR} "X"', '    OUTPUT "Booked"', "  ELSE",
                              '    OUTPUT "Taken"', "ENDIF"],
             explain="<p>Taking 1 away straight after <code>input</code> turns the seat people count into the index Python uses. "
                     "The pseudocode does not need this, because its array starts at 1.</p>"),
    ],
    "remember": [
        "<code>len(grid)</code> gives the number of rows.",
        "<code>len(grid[0])</code> gives the number of columns.",
        "Use an index that is too big and the program crashes.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], "Booked", "['X', '-', '-']")
runs(C, "example 0 1", CINEMA + ["r = 0", "c = 1"] + BOOK, [], "Taken")
runs(C, "Mark the treasure", cp["practice"][0]["solution"], [], "['.', '.', 'T']")
runs(C, "Count the spaces", cp["practice"][1]["solution"], [], "Spaces: 15")
runs(C, "Count the spaces + row", grid("park", ["[0, 0, 0, 0, 0]"] * 4) + cp["practice"][1]["solution"][len(PARK):], [], "Spaces: 20")
runs(C, "Book a seat 1 2", cp["practice"][2]["solution"], ["1", "2"], "Taken")
runs(C, "Book a seat 2 3", cp["practice"][2]["solution"], ["2", "3"], "Booked", "['-', '-', 'X']")

# 3. Looping through a grid ------------------------------------------------------------------
C = "looping-through-a-grid"
G23 = grid("g", ["[1, 2, 3]", "[4, 5, 6]"])
PRINT_GRID = ["rows = len(g)", "cols = len(g[0])", "for r in range(rows):", "    for c in range(cols):", "        x = g[r][c]", '        print(x, end=" ")',
              "    print()"]
EVENS = grid("g", ["[3, 8, 5]", "[2, 7, 4]", "[9, 6, 1]"])
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Looping through a grid",
    "intro": "<p>To visit every cell you need a <strong>nested loop</strong>: one loop inside another. "
             "The outer loop picks a row, and the inner loop goes along it.</p>",
    "terms": [
        T["Outer loop"], T["Inner loop"],
        term("Nested loop", "A loop inside another loop. The inner loop runs all the way through each time the outer loop goes round once.",
             eg="for x in row:", mark="row"),
        term('end=" "', "Ends a print with a space instead of a new line, so the next value goes on the same line.", eg='print(x, end=" ")', mark='end=" "'),
    ],
    "steps": [
        "Store the size first: <code>rows = len(g)</code> and <code>cols = len(g[0])</code>.",
        "The outer loop picks a row: <code>for r in range(rows):</code>.",
        "Indent the inner loop inside it: <code>for c in range(cols):</code>.",
        "Indent again for the code that uses each cell: <code>g[r][c]</code>.",
        "The inner loop goes along the whole row before <code>r</code> changes.",
        'To print a grid, use <code>end=" "</code> in the inner loop, and an empty <code>print()</code> after it.',
        "If you only read the values, <code>for row in g:</code> and <code>for x in row:</code> need no indexes.",
    ],
    "images": [
        img("grid-loop-order.svg", "A grid of 2 rows and 3 columns holding 1 to 6. Numbered arrows show the order the loops visit the cells: along row 0 from "
            "left to right, then back to the start of row 1 and along it. The outer loop picks the row, r = 0 then r = 1. The inner loop goes along it, "
            "c = 0, 1, 2", "Along row 0, then along row 1."),
        img("grid-print-rows.svg", "The code that prints a grid. print(g[r][c], end=\" \") runs inside the inner loop and keeps the values on one line with "
            "spaces. print() lines up with the inner loop, so it runs after each row and starts a new line. The output is 1 2 3, then 4 5 6 on the next line",
            "print() after the inner loop starts a new row."),
    ],
    "example": {
        "title": "print the grid",
        "intro": "<p>Click <strong>Try it</strong>. Then move <code>print()</code> 4 spaces to the right, so it is inside the inner loop, and run it again.</p>",
        "code": G23 + PRINT_GRID,
        "pseudo": [f"FOR R {AR} 1 TO 2", f"  FOR C {AR} 1 TO 3", "    OUTPUT G[R, C]", "  NEXT C", "NEXT R"],
        "explain": [
            "The program shows <code>1 2 3</code> and then <code>4 5 6</code> on the next line.",
            "The inner loop runs 3 times for each of the 2 rows: 6 cells in all.",
            "With <code>print()</code> inside the inner loop, every value goes on its own line.",
        ],
    },
    "trace": [
        trace("Trace the order the loops visit the cells. The first row is done for you.",
              ["g = [[7, 8], [9, 6]]", "for r in range(2):", "    for c in range(2):", "        print(g[r][c])"],
              ["r", "c", "OUTPUT"],
              [["0", "0", ""], ["", "", "7"], ["", "1", ""], ["", "", "8"], ["1", "0", ""], ["", "", "9"], ["", "1", ""], ["", "", "6"]],
              "r stays 0 while c goes 0, 1, so 7 and 8 come out. Then r becomes 1 and c starts again at 0, so 9 and 6 come out.",
              pseudo=[f"FOR R {AR} 1 TO 2", f"  FOR C {AR} 1 TO 2", "    OUTPUT G[R, C]", "  NEXT C", "NEXT R"]),
    ],
    "mistakes": [
        {"wrong": "for c in range(len(g)):",
         "why": "len(g) counts the rows. If there are fewer rows than columns, the last columns are missed.",
         "right": "for c in range(len(g[0])):"},
        {"wrong": "print(x)",
         "why": 'Without end=" " every value goes on its own line, so it does not look like a grid.',
         "right": 'print(x, end=" ")'},
    ],
    "practice": [
        task("Easy", "Times table grid",
             "<p>Turn this pseudocode into Python. Keep each row on one line, so it outputs <code>1 2 3</code>, <code>2 4 6</code> and <code>3 6 9</code>.</p>",
             [TURN, ""],
             ["for r in range(1, 4):", "    for c in range(1, 4):", '        print(r * c, end=" ")', "    print()"],
             pseudo=[f"FOR R {AR} 1 TO 3", f"  FOR C {AR} 1 TO 3", "    OUTPUT R * C", "  NEXT C", "NEXT R"],
             explain="<p><code>range(1, 4)</code> gives 1, 2 and 3, the same as <code>1 TO 3</code> in pseudocode.</p>"),
        task("Medium", "Count the even numbers",
             "<p>Use two loops to count the even numbers in the grid. It should output <code>Even: 4</code>.</p>",
             EVENS + [""],
             EVENS + ["count = 0", "for row in g:", "    for x in row:", "        if x % 2 == 0:", "            count = count + 1", 'print("Even:", count)'],
             solution_pseudo=[f"Count {AR} 0", f"FOR R {AR} 1 TO 3", f"  FOR C {AR} 1 TO 3", "    IF G[R, C] MOD 2 = 0", "      THEN", f"        Count {AR} Count + 1",
                              "    ENDIF", "  NEXT C", "NEXT R", 'OUTPUT "Even: ", Count'],
             explain="<p>A number is even when it divides by 2 with nothing left over: <code>x % 2 == 0</code>. The evens are 8, 2, 4 and 6.</p>"),
        task("Challenge", "Draw a box",
             "<p>Ask for a number of rows and a number of columns. Draw a box of <code>#</code> that size, with a space after each one. "
             "Test it: 2 rows and 4 columns gives <code># # # #</code> on 2 lines.</p>",
             [TURN, ""],
             ['h = int(input("Rows: "))', 'w = int(input("Columns: "))', "for r in range(h):", "    for c in range(w):", '        print("#", end=" ")',
              "    print()"],
             explain="<p>The program never uses <code>r</code> or <code>c</code>. The loops are only there to repeat the right number of times.</p>"),
    ],
    "remember": [
        "The outer loop goes through the rows.",
        "The inner loop goes through the columns.",
        "The inner loop finishes before the outer loop moves on.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], "1 2 3 \n4 5 6")
runs(C, "Times table grid", cp["practice"][0]["solution"], [], "1 2 3 \n2 4 6 \n3 6 9")
runs(C, "Count the even numbers", cp["practice"][1]["solution"], [], "Even: 4")
runs(C, "Draw a box", cp["practice"][2]["solution"], ["2", "4"], "# # # # \n# # # # \n")

# 4. Row and column totals -------------------------------------------------------------------
C = "row-and-column-totals"
STEPS = ['names = ["Zoe", "Raj", "Mia"]'] + grid("steps", ["[4, 6, 5, 7, 3]", "[5, 2, 6, 4, 5]", "[7, 5, 8, 6, 4]"])
ROW_TOTALS = ["for r in range(3):", "    total = 0", "    for x in steps[r]:", "        total = total + x", "    print(names[r], total)"]
SALES = grid("sales", ["[3, 5, 2, 4]", "[6, 1, 7, 2]"])
MARKS = grid("marks", ["[7, 5, 9]", "[6, 8, 4]", "[9, 7, 8]"])
RAIN = ['towns = ["Leeds", "Rome"]'] + grid("rain", ["[12, 30, 8, 5]", "[2, 0, 6, 1]"])
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Row and column totals",
    "intro": "<p>Adding up each row gives a <strong>row total</strong>. Adding up each column gives a <strong>column total</strong>. "
             "The big question is where to set the total back to 0.</p>",
    "terms": [
        T["Row total"], T["Column total"],
        term("Grand total", "Every value in the grid added up. Set it to 0 once, before both loops.", eg="whole = whole + x", mark="whole"),
    ],
    "steps": [
        "For one row, loop along it and add each value: <code>total = total + x</code>.",
        "For every row, put that loop inside an outer loop over the rows.",
        "Set <code>total = 0</code> inside the outer loop, before the inner loop, so each row starts again from 0.",
        "Print the total after the inner loop, lined up with it, so it prints once for each row.",
        "For column totals, swap the loops: the columns go on the outside and the rows inside.",
        "Inside, <code>row[c]</code> takes column <code>c</code> from each row in turn.",
        "For a grand total, set it to 0 once, before both loops.",
    ],
    "images": [
        img("grid-row-totals.svg", "The step counter grid: Zoe 4, 6, 5, 7, 3; Raj 5, 2, 6, 4, 5; Mia 7, 5, 8, 6, 4. An arrow runs along each row to its total "
            "at the end: Zoe 25, Raj 22, Mia 30", "A row total goes along a row.", height=450),
        img("grid-reset-total.svg", "Where total = 0 goes. On the left, inside the outer loop: each row starts at 0, giving Zoe 25, Raj 22, Mia 30. On the right, "
            "before both loops: the total never goes back to 0 and keeps growing, giving Zoe 25, Raj 47, Mia 77", "Reset the total inside the outer loop.",
            height=470),
        img("grid-column-totals.svg", "The same step counter grid with an arrow down each column to a total underneath: Day 1 16, Day 2 13, Day 3 19, Day 4 17, "
            "Day 5 12. For column totals, the column loop is on the outside and the inner loop goes down the rows", "A column total goes down a column.",
            height=450),
    ],
    "example": {
        "title": "steps for each friend",
        "intro": "<p>Three friends wore step counters for 5 days. Each row is one friend, in thousands of steps. Click <strong>Try it</strong>. "
                 "Then move <code>total = 0</code> above the outer loop and run it again.</p>",
        "code": STEPS + ROW_TOTALS,
        "pseudo": [f"FOR R {AR} 1 TO 3", f"  Total {AR} 0", f"  FOR C {AR} 1 TO 5", f"    Total {AR} Total +", "      Steps[R, C]", "  NEXT C",
                   "  OUTPUT Names[R], Total", "NEXT R"],
        "explain": [
            "The program shows <code>Zoe 25</code>, <code>Raj 22</code> and <code>Mia 30</code>.",
            "<code>names</code> is a parallel array, so <code>names[r]</code> goes with row <code>r</code>.",
            "With <code>total = 0</code> above both loops, the totals keep growing: Raj gets 47 and Mia 77.",
        ],
    },
    "trace": [
        trace("Trace these column totals. Watch where total goes back to 0.",
              ["g = [[1, 4], [3, 2]]", "for c in range(2):", "    total = 0", "    for r in range(2):", "        x = g[r][c]", "        total = total + x",
               "    print(total)"],
              ["c", "r", "total", "OUTPUT"],
              [["0", "", "0", ""], ["", "0", "1", ""], ["", "1", "4", ""], ["", "", "", "4"], ["1", "", "0", ""], ["", "0", "4", ""], ["", "1", "6", ""],
               ["", "", "", "6"]],
              "Column 0 holds 1 and 3, so total goes 0, 1, 4 and 4 is printed. Then total goes back to 0. Column 1 holds 4 and 2, so total goes 4, 6 "
              "and 6 is printed.",
              pseudo=[f"FOR C {AR} 1 TO 2", f"  Total {AR} 0", f"  FOR R {AR} 1 TO 2", f"    Total {AR} Total + G[R, C]", "  NEXT R", "  OUTPUT Total",
                      "NEXT C"]),
    ],
    "mistakes": [
        {"wrong": "total = 0 before both loops",
         "why": "The total never goes back to 0, so each row adds on to the one before. Raj gets 47 instead of 22.",
         "right": "total = 0 in the outer loop"},
        {"wrong": "total = total + row[0]",
         "why": "This always adds column 0. For column totals, use the column the outer loop is on.",
         "right": "total = total + row[c]"},
    ],
    "practice": [
        task("Easy", "One row of sales",
             "<p>Turn this pseudocode into Python. It adds up row 2 of the sales grid and should output <code>16</code>.</p>",
             SALES + [""],
             SALES + ["total = 0", "for x in sales[1]:", "    total = total + x", "print(total)"],
             pseudo=[f"Total {AR} 0", f"FOR C {AR} 1 TO 4", f"  Total {AR} Total + Sales[2, C]", "NEXT C", "OUTPUT Total"],
             explain="<p>Pseudocode row 2 is <code>sales[1]</code> in Python. Looping over that one row needs only one loop.</p>"),
        task("Medium", "Totals for each test",
             "<p>Each row holds one student's marks on 3 tests. Output a column total for each test: "
             "<code>Test 1 22</code>, <code>Test 2 20</code> and <code>Test 3 21</code>.</p>",
             MARKS + [""],
             MARKS + ["for c in range(3):", "    total = 0", "    for row in marks:", "        total = total + row[c]", '    t = c + 1', '    print("Test", t, total)'],
             solution_pseudo=[f"FOR C {AR} 1 TO 3", f"  Total {AR} 0", f"  FOR R {AR} 1 TO 3", f"    Total {AR} Total +", "      Marks[R, C]", "  NEXT R",
                              '  OUTPUT "Test ", C, Total', "NEXT C"],
             explain="<p>The test is the column, so the column loop goes on the outside. <code>t = c + 1</code> numbers the tests from 1.</p>"),
        task("Challenge", "The wettest town",
             "<p>Each row holds 4 weeks of rain for one town. Output each town's total, then the town with the most rain. "
             "It should output <code>Leeds 55</code>, <code>Rome 9</code> and <code>Wettest: Leeds</code>.</p>",
             RAIN + [""],
             RAIN + ["best = 0", 'wet = ""', "for r in range(2):", "    total = 0", "    for x in rain[r]:", "        total = total + x",
                     "    print(towns[r], total)", "    if total > best:", "        best = total", "        wet = towns[r]", 'print("Wettest:", wet)'],
             explain="<p>The <code>if</code> goes after the inner loop, once the row total is finished. "
                     "It keeps the biggest total in <code>best</code> and that town's name in <code>wet</code>.</p>"),
    ],
    "remember": [
        "Set the total back to 0 inside the outer loop, before the inner loop.",
        "For column totals, put the column loop on the outside.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], "Zoe 25", "Raj 22", "Mia 30")
runs(C, "One row of sales", cp["practice"][0]["solution"], [], "16")
runs(C, "Totals for each test", cp["practice"][1]["solution"], [], "Test 1 22", "Test 2 20", "Test 3 21")
runs(C, "The wettest town", cp["practice"][2]["solution"], [], "Leeds 55", "Rome 9", "Wettest: Leeds")

# 5. Build and search a grid -----------------------------------------------------------------
C = "build-and-search-a-grid"
MAP = grid("grid", ['["sand", "palm", "rock"]', '["crab", "gold", "sand"]', '["rock", "shell", "palm"]'])
WORDS = grid("box", ['["c", "a", "t"]', '["d", "o", "g"]', '["s", "u", "n"]'])
SEARCH_SHOW = ["if found:", '    print("Row", row + 1)', '    print("Column", col + 1)']
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Build and search a grid",
    "intro": "<p>Loops can build a grid for you, one row at a time. A search in a grid is a linear search with two loops, "
             "and it must save both the row and the column of a match.</p>",
    "terms": [
        term("Empty row", "A new empty list, made inside the outer loop, so every row is its own list.", eg="row = []", mark="[]"),
        term("Saved position", "The row and column copied into other variables at the moment a match is found.", eg="col = c", mark="col"),
    ],
    "steps": [
        "To build a grid, start with an empty list: <code>board = []</code>.",
        "In the outer loop, make a new empty row: <code>row = []</code>.",
        "In the inner loop, add each cell to the row with <code>append</code>.",
        "After the inner loop, append the finished row to the grid.",
        "To search, set <code>found = False</code>, then check every cell with two loops.",
        "When a cell matches, set <code>found = True</code> and save <code>row = r</code> and <code>col = c</code>.",
        "After the loops, <code>r</code> and <code>c</code> hold the last cell visited, not the match, so use <code>row</code> and <code>col</code>.",
    ],
    "images": [
        img("grid-build.svg", "Building a grid row by row. The inner loop appends a dash four times to make one row. The outer loop then appends that row to "
            "board. After three times round the outer loop, board holds 3 rows of 4 dashes", "Build one row, then add it to the grid.", height=470),
        img("grid-search.svg", "Searching the seating plan for Hal. The loops check the cells in order, row by row: Ava, Ben, Cal, Dev, Eli, Fay, Gus, then Hal. "
            "At Hal, found becomes True and the program saves row = 2 and col = 1. People count from 1, so it shows Row 3, Seat 2",
            "Check every cell, row by row.", height=470),
        img("grid-save-position.svg", "A grid holding 4, 7 in row 0 and 5, 2 in row 1. The 7 is found at row 0, column 1, and the program saves row = 0 and "
            "col = 1. The loops keep going to the last cell, so after the loops r = 1 and c = 1, which is the 2, not the 7",
            "Save the position when you find it.", height=450),
    ],
    "example": {
        "title": "find the treasure",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>want</code> to <code>\"boat\"</code> and run it again.</p>",
        "code": MAP + ['want = "gold"', "found = False", "for r in range(3):", "    for c in range(3):", "        if grid[r][c] == want:",
                       "            found = True", "            row = r", "            col = c"] + SEARCH_SHOW + ["else:", '    print("Not on the map")'],
        "pseudo": [f"Found {AR} FALSE", f"FOR R {AR} 1 TO 3", f"  FOR C {AR} 1 TO 3", "    IF Grid[R, C] = Want", "      THEN", f"        Found {AR} TRUE",
                   f"        Row {AR} R", f"        Col {AR} C", "    ENDIF", "  NEXT C", "NEXT R"],
        "explain": [
            "The program shows <code>Row 2</code> and <code>Column 2</code>. Gold is at index [1][1], and people count from 1.",
            "With <code>\"boat\"</code>, <code>found</code> stays False and it shows <code>Not on the map</code>.",
            "The pseudocode does not add 1, because its array already starts at 1.",
        ],
    },
    "trace": [
        trace("This grid holds two 7s. Trace the search to see which position is saved.",
              ["g = [[4, 7], [7, 2]]", "found = False", "for r in range(2):", "    for c in range(2):", "        if g[r][c] == 7:", "            found = True",
               "            row = r", "            col = c", "print(row, col)"],
              ["r", "c", "found", "row", "col", "OUTPUT"],
              [["", "", "False", "", "", ""], ["0", "0", "", "", "", ""], ["", "1", "True", "0", "1", ""], ["1", "0", "", "1", "0", ""],
               ["", "1", "", "", "", ""], ["", "", "", "", "", "1 0"]],
              "The first 7 is at row 0, column 1, so row and col are saved as 0 and 1. The loops keep going and find the second 7 at row 1, column 0, "
              "so row and col change to 1 and 0. found is already True, so it does not change."),
    ],
    "mistakes": [
        {"wrong": "found = False in outer loop",
         "why": "found goes back to False at the start of every row, so a match in an early row is forgotten.",
         "right": "found = False before loops"},
        {"wrong": 'print("Row", r + 1)',
         "why": "After the loops, r is the last row visited, not the row of the match.",
         "right": 'print("Row", row + 1)'},
    ],
    "practice": [
        task("Easy", "A grid of zeros",
             "<p>Turn this pseudocode into Python. Build the grid with <code>append</code>, then show it. "
             "It should output <code>[[0, 0, 0, 0], [0, 0, 0, 0]]</code>.</p>",
             [TURN, ""],
             ["g = []", "for r in range(2):", "    row = []", "    for c in range(4):", "        row.append(0)", "    g.append(row)", "print(g)"],
             pseudo=[f"FOR R {AR} 1 TO 2", f"  FOR C {AR} 1 TO 4", f"    G[R, C] {AR} 0", "  NEXT C", "NEXT R"],
             explain="<p>In pseudocode the array is declared first, so the loops only fill it in. In Python the loops build each row with <code>append</code>.</p>"),
        task("Medium", "Find a letter",
             "<p>Ask for a letter and search the grid <code>box</code> for it. Output its row and column, counting from 1, or <code>Not found</code>. "
             "Test it: o gives <code>Row 2</code> and <code>Column 2</code>. z gives <code>Not found</code>.</p>",
             WORDS + [""],
             WORDS + ['want = input("Letter: ")', "found = False", "for r in range(3):", "    for c in range(3):", "        if box[r][c] == want:",
                      "            found = True", "            row = r", "            col = c"] + SEARCH_SHOW + ["else:", '    print("Not found")'],
             solution_pseudo=["INPUT Want", f"Found {AR} FALSE", f"FOR R {AR} 1 TO 3", f"  FOR C {AR} 1 TO 3", "    IF Box[R, C] = Want", "      THEN",
                              f"        Found {AR} TRUE", f"        Row {AR} R", f"        Col {AR} C", "    ENDIF", "  NEXT C", "NEXT R", "IF Found", "  THEN",
                              '    OUTPUT "Row ", Row', '    OUTPUT "Column ", Col', "  ELSE", '    OUTPUT "Not found"', "ENDIF"],
             explain="<p>Set <code>found = False</code> once, before both loops. Save <code>r</code> and <code>c</code> at the moment of the match.</p>"),
        task("Challenge", "Any size grid",
             "<p>Ask for a number of rows and a number of columns. Build a grid of <code>-</code> that size with <code>append</code>, then show it one row per line. "
             "Test it: 2 rows and 3 columns gives <code>['-', '-', '-']</code> on 2 lines.</p>",
             [TURN, ""],
             ['h = int(input("Rows: "))', 'w = int(input("Columns: "))', "grid = []", "for r in range(h):", "    row = []", "    for c in range(w):",
              '        row.append("-")', "    grid.append(row)", "for row in grid:", "    print(row)"],
             explain="<p><code>row = []</code> is inside the outer loop, so every row is a new list. The last loop shows each row on its own line.</p>"),
    ],
    "remember": [
        "Build a grid one row at a time with <code>append</code>.",
        "Save both the row and the column when you find something.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], "Row 2", "Column 2")
runs(C, "example boat", [l.replace('want = "gold"', 'want = "boat"') for l in cp["example"]["code"]], [], "Not on the map")
runs(C, "A grid of zeros", cp["practice"][0]["solution"], [], "[[0, 0, 0, 0], [0, 0, 0, 0]]")
runs(C, "Find a letter o", cp["practice"][1]["solution"], ["o"], "Row 2", "Column 2")
runs(C, "Find a letter z", cp["practice"][1]["solution"], ["z"], "Not found")
runs(C, "Any size grid", cp["practice"][2]["solution"], ["2", "3"], "['-', '-', '-']\n['-', '-', '-']\n")

# 6. Tracing 2D arrays -----------------------------------------------------------------------
C = "tracing-2d-arrays"
BIG = ["g = [[3, 8], [9, 1]]", "big = g[0][0]", "for r in range(2):", "    for c in range(2):", "        if g[r][c] > big:", "            big = g[r][c]",
       "print(big)"]
SUM_ROWS = ["g = [[5, 3], [2, 4]]", "total = 0", "for row in g:", "    for x in row:", "        total = total + x", "print(total)"]
LOWS = grid("g", ["[12, 7, 15]", "[9, 4, 11]"])
BUG = ["g = [[3, 4], [6, 8], [1, 2]]", "best = 0", "total = 0", "for row in g:", "    for x in row:", "        total = total + x", "    if total > best:",
       "        best = total", "print(best)"]
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Tracing 2D arrays",
    "intro": "<p>Exam questions often give a grid and nested loops, then ask you to complete a trace table. "
             "The trick is to know which loop variable changes, and when.</p>",
    "terms": [
        term("Starting value", "The first value a biggest or smallest variable holds. Use the first cell, not 0.", eg="big = g[0][0]", mark="g[0][0]"),
    ],
    "steps": [
        "Give the outer variable, the inner variable, each total and OUTPUT a column.",
        "Fill in the first row with the starting values.",
        "The inner variable changes on almost every row of the table.",
        "The outer variable only changes when a row of the grid is finished.",
        "Write a value only when it changes. Leave the other boxes empty.",
        "For the biggest or smallest value, start at the first cell: <code>big = g[0][0]</code>.",
        "At the end, run the code and check your OUTPUT column.",
    ],
    "images": [
        img("trace-nested.svg", "A trace table for adding up a 2 by 2 grid holding 2, 4 in row 0 and 1, 3 in row 1. Columns r, c, total and OUTPUT. Rows: total 0; "
            "r 0, c 0, total 2; c 1, total 6; r 1, c 0, total 7; c 1, total 10; output 10. The inner variable c changes on every row; the outer variable r "
            "changes only when a row of the grid ends", "c changes on every row. r changes when a grid row ends.", height=470),
    ],
    "example": {
        "title": "the biggest value",
        "intro": "<p>Here is a program and its finished trace table. Click <strong>Try it</strong> and check the output matches the table.</p>"
                 + checked_table(C, BIG, ["r", "c", "big", "OUTPUT"],
                                 [["", "", "3", ""], ["0", "0", "", ""], ["", "1", "8", ""], ["1", "0", "9", ""], ["", "1", "", ""], ["", "", "", "9"]]),
        "code": BIG,
        "pseudo": [f"Big {AR} G[1, 1]", f"FOR R {AR} 1 TO 2", f"  FOR C {AR} 1 TO 2", "    IF G[R, C] > Big", "      THEN", f"        Big {AR} G[R, C]",
                   "    ENDIF", "  NEXT C", "NEXT R", "OUTPUT Big"],
        "explain": [
            "The program shows <code>9</code>.",
            "<code>big</code> starts as 3, the first cell. Then 8 and 9 are each bigger, so <code>big</code> goes 3, 8, 9.",
            "<code>r</code> changes only twice, but <code>c</code> changes on every row of the table.",
        ],
    },
    "trace": [
        trace("Trace this count of the X marks. The first row is done for you.",
              ['b = [["X", "O"],', '     ["X", "X"]]', "n = 0", "for r in range(2):", "    for c in range(2):", '        if b[r][c] == "X":', "            n = n + 1",
               "print(n)"],
              ["r", "c", "n", "OUTPUT"],
              [["", "", "0", ""], ["0", "0", "1", ""], ["", "1", "", ""], ["1", "0", "2", ""], ["", "1", "3", ""], ["", "", "", "3"]],
              "The X at [0][0] makes n 1. The O at [0][1] does not change n, so that box stays empty. Both cells in row 1 hold X, so n becomes 2, then 3.",
              pseudo=[f"N {AR} 0", f"FOR R {AR} 1 TO 2", f"  FOR C {AR} 1 TO 2", '    IF B[R, C] = "X"', "      THEN", f"        N {AR} N + 1", "    ENDIF",
                      "  NEXT C", "NEXT R", "OUTPUT N"]),
    ],
    "mistakes": [
        {"wrong": "big = 0",
         "why": "If every value is below 0, like winter temperatures, none is bigger than 0, so the answer is wrong.",
         "right": "big = g[0][0]"},
        {"wrong": "r: 0, 0, 1, 1",
         "why": "Only write a value when it changes. r changes once, when row 0 is finished.",
         "right": "r: 0, 1"},
    ],
    "practice": [
        task("Easy", "Trace a grid total",
             "<p>Dry run this program on paper with a trace table (columns <code>x</code>, <code>total</code> and <code>OUTPUT</code>). "
             "Then open it in the Python Editor to check your OUTPUT column.</p>",
             SUM_ROWS, SUM_ROWS,
             solution_pseudo=[f"Total {AR} 0", f"FOR R {AR} 1 TO 2", f"  FOR C {AR} 1 TO 2", f"    Total {AR} Total + G[R, C]", "  NEXT C", "NEXT R",
                              "OUTPUT Total"],
             explain="<p>The trace table:</p>" + checked_table(C, SUM_ROWS, ["x", "total", "OUTPUT"],
                                                               [["", "0", ""], ["5", "5", ""], ["3", "8", ""], ["2", "10", ""], ["4", "14", ""], ["", "", "14"]])),
        task("Medium", "The smallest and where",
             "<p>Find the smallest value in the grid and where it is. Output <code>Smallest: 4</code>, then <code>Row 2</code> and "
             "<code>Column 2</code>, counting from 1.</p>",
             LOWS + [""],
             LOWS + ["low = g[0][0]", "row = 0", "col = 0", "for r in range(2):", "    for c in range(3):", "        if g[r][c] < low:", "            low = g[r][c]",
                     "            row = r", "            col = c", 'print("Smallest:", low)', 'print("Row", row + 1)', 'print("Column", col + 1)'],
             solution_pseudo=[f"Low {AR} G[1, 1]", f"Row {AR} 1", f"Col {AR} 1", f"FOR R {AR} 1 TO 2", f"  FOR C {AR} 1 TO 3", "    IF G[R, C] < Low",
                              "      THEN", f"        Low {AR} G[R, C]", f"        Row {AR} R", f"        Col {AR} C", "    ENDIF", "  NEXT C", "NEXT R"],
             explain="<p>Start <code>row</code> and <code>col</code> at 0 too, in case the first cell is the smallest. Use range loops, so you have "
                     "<code>r</code> and <code>c</code> to save.</p>"),
        task("Challenge", "Trace to find the bug",
             "<p>This program should print the biggest row total, which is 14. It prints 24. Trace it with columns <code>x</code>, <code>total</code> "
             "and <code>best</code> to see why, then fix it.</p>",
             BUG,
             ["g = [[3, 4], [6, 8], [1, 2]]", "best = 0", "for row in g:", "    total = 0", "    for x in row:", "        total = total + x", "    if total > best:",
              "        best = total", "print(best)"],
             explain="<p>The trace shows <code>total</code> going 7, then 21, then 24. It never goes back to 0, so each row adds on to the last one. "
                     "Move <code>total = 0</code> inside the outer loop.</p>"),
    ],
    "remember": [
        "In a trace table, the inner loop's variable changes on every line.",
        "The outer loop's variable only changes when a row ends.",
    ],
})
cp = concepts[-1]
runs(C, "example", cp["example"]["code"], [], "9")
runs(C, "Trace a grid total", cp["practice"][0]["solution"], [], "14")
runs(C, "The smallest and where", cp["practice"][1]["solution"], [], "Smallest: 4", "Row 2", "Column 2")
runs(C, "Trace to find the bug (starter)", cp["practice"][2]["starter"], [], "24")
runs(C, "Trace to find the bug", cp["practice"][2]["solution"], [], "14")

# 7. Putting it together: noughts and crosses ------------------------------------------------
C = "2d-arrays-quiz-and-project"
LINES = ["    for i in range(3):", "        rw = 0", "        cl = 0", "        for j in range(3):", "            if b[i][j] == p:", "                rw = rw + 1",
         "            if b[j][i] == p:", "                cl = cl + 1", "        if rw == 3 or cl == 3:", "            return True"]
WINS = ["def wins(p):", "    b = board"] + LINES + ["    d1 = 0", "    d2 = 0", "    for i in range(3):", "        if b[i][i] == p:", "            d1 = d1 + 1",
                                                 "        if b[i][2 - i] == p:", "            d2 = d2 + 1", "    return d1 == 3 or d2 == 3"]
EX_B = grid("b", ['["O", "X", "-"]', '["-", "X", "O"]', '["-", "X", "-"]'])
X_B = grid("board", ['["X", "O", "-"]', '["O", "X", "-"]', '["-", "O", "X"]'])
FREE_B = grid("board", ['["X", "-", "-"]', '["-", "-", "O"]', '["-", "-", "-"]'])
concepts.append({
    "id": C,
    "lesson": C,
    "title": "Putting it together: noughts and crosses",
    "intro": "<p>The section project is two-player noughts and crosses. The board is a 3 by 3 2D array, and a player wins with 3 in a row: "
             "across, down or corner to corner.</p>",
    "terms": [
        T["Diagonal"],
        term("b[i][2 - i]", "The diagonal from top right to bottom left. As the row goes up, the column goes down.", eg="b[0][2], b[1][1], b[2][0]",
             mark="b[0][2]"),
    ],
    "steps": [
        'The board is a 3 by 3 grid. Every square starts as <code>"-"</code>.',
        "<code>show()</code> prints each row of the board on its own line.",
        'People type rows and columns from 1 to 3, so take 1 away from each before you use them.',
        '<code>valid(r, c)</code> checks the square is on the board and still holds <code>"-"</code>.',
        "<code>wins(p)</code> counts the player's marks on each line: <code>b[i][j]</code> goes along row i, and <code>b[j][i]</code> goes down column i.",
        "For the diagonals, count <code>b[i][i]</code> and <code>b[i][2 - i]</code>. A count of 3 means a win.",
        "The game loop runs <code>while moves &lt; 9 and not won:</code>, and only swaps player after a good move.",
    ],
    "images": [
        img("ttt-win-lines.svg", "Three noughts and crosses boards showing the 8 winning lines. The first board shows the 3 rows, b[i][0] to b[i][2]. The second "
            "shows the 3 columns, b[0][i] to b[2][i]. The third shows the 2 diagonals: b[i][i] from top left to bottom right, and b[i][2 - i] from top right "
            "to bottom left", "8 lines: 3 rows, 3 columns, 2 diagonals.", height=450),
        img("ttt-plan.svg", "A structure diagram for noughts and crosses. The game splits into four parts: show the board (print each row), take a move (ask for a "
            "row and column, check it is on the board and free), check for a win (3 rows, 3 columns, 2 diagonals) and end the game (a win, or a draw after "
            "9 moves). The board is a 3 by 3 2D array", "Plan the parts, then build one at a time.", height=470),
    ],
    "example": {
        "title": "check every row and column",
        "intro": "<p>Click <strong>Try it</strong>. Then change <code>p</code> to <code>\"O\"</code> and run it again.</p>",
        "code": EX_B + ['p = "X"', "won = False"] + [l[4:] for l in LINES[:-1]] + ["        won = True", "print(won)"],
        "pseudo": [f"Won {AR} FALSE", f"FOR I {AR} 1 TO 3", f"  Rw {AR} 0", f"  Cl {AR} 0", f"  FOR J {AR} 1 TO 3", "    IF B[I, J] = P", "      THEN",
                   f"        Rw {AR} Rw + 1", "    ENDIF", "    IF B[J, I] = P", "      THEN", f"        Cl {AR} Cl + 1", "    ENDIF", "  NEXT J",
                   "  IF Rw = 3 OR Cl = 3", "    THEN", f"      Won {AR} TRUE", "  ENDIF", "NEXT I"],
        "explain": [
            "The program shows <code>True</code>: X fills the middle column, so <code>cl</code> reaches 3 when <code>i</code> is 1.",
            "<code>rw</code> counts along row i and <code>cl</code> counts down column i, in the same inner loop.",
            "With <code>\"O\"</code> it shows <code>False</code>. The diagonals need their own check.",
        ],
    },
    "trace": [
        trace("Trace this check of the other diagonal. The first row is done for you.",
              ['b = [["-", "-", "O"],', '     ["X", "O", "-"],', '     ["O", "X", "-"]]', "d = 0", "for i in range(3):", '    if b[i][2 - i] == "O":',
               "        d = d + 1", "print(d == 3)"],
              ["i", "d", "OUTPUT"],
              [["", "0", ""], ["0", "1", ""], ["1", "2", ""], ["2", "3", ""], ["", "", "True"]],
              "When i is 0, 1 and 2, the column 2 - i is 2, 1 and 0. Those cells all hold O, so d goes 1, 2, 3, and d == 3 prints True.",
              pseudo=[f"D {AR} 0", f"FOR I {AR} 1 TO 3", '  IF B[I, 4 - I] = "O"', "    THEN", f"      D {AR} D + 1", "  ENDIF", "NEXT I", "OUTPUT D = 3"]),
    ],
    "mistakes": [
        {"wrong": "b[i][3 - i]",
         "why": "When i is 0 this is column 3, which is off the board. Python columns are 0 to 2. (Pseudocode, counting from 1, does use 4 - I.)",
         "right": "b[i][2 - i]"},
        {"wrong": "r = int(row)",
         "why": "People type 1 to 3, but Python counts rows from 0, so the move lands one square too far.",
         "right": "r = int(row) - 1"},
    ],
    "practice": [
        task("Easy", "Count the Xs",
             "<p>Turn this pseudocode into Python with two loops. It should output <code>3</code>.</p>",
             X_B + [""],
             X_B + ["count = 0", "for row in board:", "    for sq in row:", '        if sq == "X":', "            count = count + 1", "print(count)"],
             pseudo=[f"Count {AR} 0", f"FOR R {AR} 1 TO 3", f"  FOR C {AR} 1 TO 3", '    IF Board[R, C] = "X"', "      THEN", f"        Count {AR} Count + 1",
                     "    ENDIF", "  NEXT C", "NEXT R", "OUTPUT Count"],
             explain="<p>You only read the squares, so <code>for row in board:</code> and <code>for sq in row:</code> are enough.</p>"),
        task("Medium", "Is it free?",
             "<p>Ask for a row and a column, from 1 to 3. Output <code>Off the board</code>, <code>Free</code> or <code>Taken</code>. "
             "Test it: 1 and 1 gives <code>Taken</code>. 2 and 2 gives <code>Free</code>. 4 and 1 gives <code>Off the board</code>.</p>",
             FREE_B + [""],
             FREE_B + ['r = int(input("Row: ")) - 1', 'c = int(input("Col: ")) - 1', "ok = 0 <= r <= 2", "ok = ok and 0 <= c <= 2", "if not ok:",
                       '    print("Off the board")', 'elif board[r][c] == "-":', '    print("Free")', "else:", '    print("Taken")'],
             explain="<p>Check the square is on the board first. If you read <code>board[3][0]</code>, the program crashes with an IndexError.</p>"),
        task("Challenge", "Who has won?",
             "<p>Write a function <code>wins(p)</code> that checks all 8 lines and returns True or False. Ask for a player and output "
             "<code>X wins</code> or <code>No win</code>. Test it: X gives <code>X wins</code>. O gives <code>No win</code>.</p>",
             X_B + [""],
             X_B + WINS + ['p = input("Player: ")', "if wins(p):", '    print(p, "wins")', "else:", '    print("No win")'],
             explain="<p>This is the <code>wins</code> function from the project. <code>return True</code> stops it as soon as a row or column is full, "
                     "and the last line checks both diagonals.</p>"),
    ],
    "remember": [
        "Check all 8 lines: 3 rows, 3 columns and 2 diagonals.",
        "Count the player's marks on a line. 3 means a win.",
        "Build and test one part of the game at a time.",
    ],
})
cp = concepts[-1]
runs(C, "example X", cp["example"]["code"], [], "True")
runs(C, "example O", [l.replace('p = "X"', 'p = "O"') for l in cp["example"]["code"]], [], "False")
runs(C, "Count the Xs", cp["practice"][0]["solution"], [], "3")
runs(C, "Is it free? 1 1", cp["practice"][1]["solution"], ["1", "1"], "Taken")
runs(C, "Is it free? 2 2", cp["practice"][1]["solution"], ["2", "2"], "Free")
runs(C, "Is it free? 4 1", cp["practice"][1]["solution"], ["4", "1"], "Off the board")
runs(C, "Who has won? X", cp["practice"][2]["solution"], ["X"], "X wins")
runs(C, "Who has won? O", cp["practice"][2]["solution"], ["O"], "No win")

notes = {
    "title": "Section 7 Notes: 2D Arrays",
    "summary": "Detailed notes for Section 7 of Python for Real Projects: 2D arrays, rows and columns, reading and changing cells, nested loops, "
               "row and column totals, building and searching a grid, tracing nested loops and noughts and crosses, with Python beside Cambridge pseudocode, "
               "trace tables to fill in and practice tasks.",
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


def run(code, inputs):
    """Run code with typed inputs; return what it prints (input prompts not included)."""
    feed = iter(inputs)
    buf = io.StringIO()
    old = builtins.input
    builtins.input = lambda prompt="": next(feed)
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile("\n".join(code), "<run>", "exec"), {})
    finally:
        builtins.input = old
    return buf.getvalue()


# Trace check: run each trace's code under sys.settrace and compare every column with the table (as claude/python-course-2-trace-check.py)
def check_trace(cid, tr):
    cols, out = tr["columns"], []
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


for c in concepts:
    for tr in c.get("trace", []):
        problems += check_trace(c["id"], tr)
for cid, tr in STATIC:
    problems += check_trace(cid, tr)
for cid, label, code, inputs, want in RUNS:
    try:
        got = run(code, inputs)
    except Exception as e:   # noqa: BLE001 - report any crash as a problem
        problems.append(f"Run crashed in {cid}, {label}: {e!r}")
        continue
    problems += [f"Run in {cid}, {label}: output lacks {w!r}; got {got!r}" for w in want if w not in got]

if problems:
    print("\n".join(problems))
    sys.exit("notes-7.json not written")
OUT.write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {OUT} ({len(concepts)} concepts, {sum(len(c.get('trace', [])) for c in concepts)} traces, {len(STATIC)} finished tables, "
      f"{len(RUNS)} runs, {sum(len(c.get('terms', [])) for c in concepts)} key word cards)")
