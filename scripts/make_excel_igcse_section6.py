"""Builds content/excel-igcse/section-6.json (Excel for IGCSE ICT, Section 6 Lookups). Run: python3 scripts/make_excel_igcse_section6.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes6.py. Practice files: scripts/make_excel_igcse_practice.py.

All data and tasks are original (no booklet or past paper data): the Camp Shop tables (lessons 1-7) and the Camp Kit Hire exam task (lesson 8).
The engine (js/excel-course.js) gained VLOOKUP, HLOOKUP, XLOOKUP and a second sheet or file ("other") in this section.
Key word cards and Remember lines were approved by Mark on 22 Dec 2026.
Formula results are checked in LibreOffice (XLOOKUP is not in that version, so it is checked against the same VLOOKUP)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section2 import chk  # noqa: E402
from make_excel_igcse_section1 import balance  # noqa: E402
from make_excel_igcse_section2 import img, widen, XC  # noqa: E402
from make_excel_igcse_section5 import vals, quiz, fill, code, col  # noqa: E402

T = {
    "Lookup table": ("A table a formula searches to find an answer.", "D1:F5", None),
    "Lookup value": ("The thing you search for.", "A2", None),
    "VLOOKUP": ("Searches down the first column of a table, then reads across.", "=VLOOKUP(A2,D2:F5,3,FALSE)", "VLOOKUP"),
    "Index number": ("Which column (or row) of the table holds the answer. The first one is 1.", "=VLOOKUP(A2,D2:F5,3,FALSE)", "3"),
    "Exact match (FALSE)": ("The last part of the formula. Excel must find the same value, not a near one.", "=VLOOKUP(A2,D2:F5,3,FALSE)", "FALSE"),
    "HLOOKUP": ("Searches across the top row of a table, then reads down.", "=HLOOKUP(A2,$B$7:$D$9,2,FALSE)", "HLOOKUP"),
    "XLOOKUP": ("A newer lookup. You give it the cells to search and the cells to answer from.", "=XLOOKUP(A2,$D$2:$D$5,$F$2:$F$5)", "XLOOKUP"),
    "#N/A": ("The error a lookup shows when it cannot find the value.", "#N/A", None),
}


def term(word):
    say, eg, mark = T[word]
    t = {"word": word, "say": say, "eg": eg}
    if mark:
        t["mark"] = mark
    return t


REM = ["The value you search for must be in the first column (VLOOKUP) or the top row (HLOOKUP).",
       "VLOOKUP searches down; HLOOKUP searches across.",
       "End with FALSE for an exact match.",
       "Lock the lookup table with $ before you fill down.",
       "If row 1 holds headings, item 1 is in row 2, so use the item number + 1.",
       "Test that a cell is not empty before you look it up: IF(A2<>\"\", lookup, \"\").",
       "IF can choose which column a lookup takes its answer from.",
       "#N/A means not found: check the spelling and the table range."]


def rem(*which):
    """Remember lines by number (1 to 8). The boxes are raw HTML."""
    return [REM[n - 1].replace("<", "&lt;").replace(">", "&gt;") for n in which]


VBOX = {"path": "Formulas > Lookup & Reference > VLOOKUP",
        "note": "Or type <strong>=VLOOKUP(</strong> in the cell. Excel shows <strong>lookup_value</strong>, <strong>table_array</strong>, <strong>col_index_num</strong> and <strong>range_lookup</strong> under the cell."}
HBOX = {"path": "Formulas > Lookup & Reference > HLOOKUP",
        "note": "It has the same four parts as VLOOKUP. The third part is a <strong>row</strong> number (<strong>row_index_num</strong>)."}
XBOX = {"path": "Formulas > Lookup & Reference > XLOOKUP",
        "note": "XLOOKUP is in Microsoft 365, and in Excel 2021 and later. Older versions show <strong>#NAME?</strong>."}
LOCK_BOX = {"title": "In Excel: add the $ signs", "win": "F4", "mac": "Command + T",
            "note": "Click in the table range in the formula first. You can also type each <strong>$</strong>."}
OTHER_BOX = {"title": "In Excel: use another file", "mouse": "Open both files. Type the formula up to the table part, go to the other file and drag across the table.",
             "note": "Excel writes the file name and the <strong>$</strong> signs for you. If the table is on another sheet of the same file, click its tab and drag, then add the <strong>$</strong> signs yourself."}
EXAM_COPY = {"exam": True, "title": "Exam tip: count the columns", "note": "Count from the first column of the <strong>table</strong>, not from column A of the sheet."}
EXAM_FALSE = {"exam": True, "title": "Exam tip: FALSE and $", "note": "Check two things in every lookup: <strong>FALSE</strong> at the end, and <strong>$</strong> signs on the table range."}
EXAM_WHICH = {"exam": True, "title": "Exam tip: V or H?", "note": "Look at where the search words are. In a <strong>column</strong>, use <strong>VLOOKUP</strong>. In a <strong>row</strong> along the top, use <strong>HLOOKUP</strong>."}
EXAM_BLANK = {"exam": True, "title": "Exam tip: blank rows", "note": "If the table you fill in has empty rows, put the <strong>IF</strong> in the first formula, then fill it down every row."}
EXAM_PLUS = {"exam": True, "title": "Exam tip: explain the +1", "note": "If a question asks why the formula has <strong>+1</strong>, say that the first row of the table holds the headings."}
EXAM_TASK = {"exam": True, "title": "Exam tip: check the empty rows", "note": "Fill each formula down all six rows. A row with no code should show nothing, not <strong>#N/A</strong> or <strong>#VALUE!</strong>."}

# The camp shop table. The codes are in A to Z order, so a lookup without FALSE gives a near match (lesson 2).
SHOP = [("BLK", "Blanket", "15"), ("MUG", "Mug", "4"), ("ROP", "Rope", "6"), ("TOR", "Torch", "8")]


def put(rows, at_col, at_row):
    """Rows of text as cells, from a top-left cell."""
    out = {}
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            if v != "":
                out[f"{chr(ord(at_col) + c)}{at_row + r}"] = v
    return out


def cells(letter, first, last):
    return [f"{letter}{r}" for r in range(first, last + 1)]


def down(letter, formula, first, last):
    """Solution lines for a formula filled down ({r} is the row number)."""
    return [f"{letter}{r}: {formula.format(r=r)}" for r in range(first, last + 1)]


def fn(cell, name):
    eg = {"VLOOKUP": "=VLOOKUP(value,table,column,FALSE)", "HLOOKUP": "=HLOOKUP(value,table,row,FALSE)", "XLOOKUP": "=XLOOKUP(value,search cells,answer cells)", "IF": "=IF(test,yes,no)", "SUM": "=SUM(F5:F10)"}[name]
    return chk("uses_function", cell, f"{cell} uses {name}", f"{cell} should use {name}, such as {eg}. It has {{got}}.", name=name)


def shop(orders, head, extra, cols=6, rows=6, at="D", **kw):
    """Order codes in column A, the shop table on the right."""
    top = {"A1": "Code"} | head | put([("Code", "Item", "Price")] + SHOP, at, 1)
    sh = {"cells": top | {f"A{r}": v for r, v in enumerate(orders, 2) if v} | extra, "cols": cols, "rows": rows,
          "bold": ["A1", *head, *(f"{chr(ord(at) + k)}1" for k in range(3))], "open": [], "target": []}
    sh.update(kw)
    return sh


FILL_NOTE = " Then fill it down: select from the first cell to the last and use <strong>Fill down</strong>."
KIT = [("Code", "Item", "Price")] + SHOP
OTHER = {"name": "Prices", "tab": "Orders", "cells": put(KIT, "A", 1), "cols": 3, "rows": 5, "bold": ["A1", "B1", "C1"]}
ORDERS = [("Code", "Qty", "Day", "Price"), ("ROP", "2", "Mon"), ("BLK", "1", "Tue"), ("TOR", "3", "Tue"), ("MUG", "4", "Wed")]


def orders(extra, open_=(), other=OTHER, **kw):
    sh = {"cells": put(ORDERS, "A", 1) | extra, "cols": 5, "rows": 6, "bold": ["A1", "B1", "C1", "D1"], "open": list(open_), "target": list(open_), "other": other}
    sh.update(kw)
    return sh


ACT = [("Activity", "Kayak", "Climb", "Archery"), ("Price", "12", "15", "9"), ("Leader", "Sam", "Ivy", "Raj")]


def across(names, extra, open_=(), head=("Activity", "Price"), **kw):
    sh = {"cells": put([head], "A", 1) | {f"A{r}": v for r, v in enumerate(names, 2)} | put(ACT, "A", 7) | extra, "cols": 4, "rows": 9,
          "bold": ["A1", "B1", "A7", "B7", "C7", "D7", "A8", "A9"], "open": list(open_), "target": list(open_)}
    sh.update(kw)
    return sh


CAMPS = [("Lake", "Hill", "Beach"), ("Kayak", "Climb", "Surf"), ("Swim", "Hike", "Swim"), ("Fish", "Cave", "Kites"), ("Sail", "", "Shells"), ("Raft", "", "")]


def camps(where, extra, open_=(), **kw):
    sh = {"cells": {"A1": "Camp", "B1": where, "A3": "No.", "B3": "Activity"} | {f"A{r}": str(r - 3) for r in range(4, 9)} | put(CAMPS, "D", 1) | extra,
          "cols": 6, "rows": 8, "bold": ["A1", "A3", "B3", "D1", "E1", "F1"], "open": list(open_), "target": [c for c in open_ if c != "B1"]}
    sh.update(kw)
    return sh


V1 = "=VLOOKUP(A2,D2:F5,3,FALSE)"
TWO = [("Code", "Camper", "Staff"), ("BLK", "15", "10"), ("MUG", "4", "2"), ("ROP", "6", "5"), ("TOR", "8", "6")]


def two_price(rows, extra, open_=(), **kw):
    sh = {"cells": put([("Code", "Who", "Price")] + rows, "A", 1) | put(TWO, "E", 1) | extra, "cols": 7, "rows": 6,
          "bold": ["A1", "B1", "C1", "E1", "F1", "G1"], "open": list(open_), "target": list(open_)}
    sh.update(kw)
    return sh


def lessons():
    out = []

    # 1. The table and the first VLOOKUP
    out.append({"id": "vlookup-find-a-row", "title": "VLOOKUP: Find a Row",
                "summary": "See what a lookup table is, then use VLOOKUP to find a code in it and bring back the answer.",
                "steps": [
                    {"type": "learn", "title": "A table to search",
                     "html": "<p>A camp shop gives each item a short <strong>code</strong>. The item names and prices are in one table.</p>"
                             "<p>A <strong>lookup table</strong> is a table that a formula searches.</p><!--term-->"
                             "<p>The <strong>lookup value</strong> is what you search for. Here it is the code in A2.</p><!--term-->"
                             "<p>You do this yourself with a menu: find the dish, then read across to the price. Excel does the same.</p>",
                     "terms": [term("Lookup table"), term("Lookup value")],
                     "image": img("lookup-table-parts", "A lookup table with the columns Code, Item and Price. The code MUG is found going down the first column, then the formula reads across to column 3 and brings back the price 4"),
                     "sheet": shop(["MUG"], {}, {}, lock_all=True),
                     "after": "<p>Find MUG in column D, then read across. The item is Mug and the price is 4.</p>",
                     "cheat": [{"code": "D1:F5", "say": "A lookup table: codes in its first column, answers beside them"}]},
                    {"type": "learn", "title": "Let VLOOKUP do it",
                     "html": "<p><strong>VLOOKUP</strong> searches <strong>down</strong> the first column. The V stands for vertical, which means up and down.</p><!--term-->"
                             "<p>It has four parts: what to find, where to look, which column has the answer, and <strong>FALSE</strong>. The next lesson explains FALSE.</p>"
                             "<p>The third part is the <strong>index number</strong>.</p><!--term-->"
                             "<p>Try it: change <strong>A2</strong> from MUG to <strong>TOR</strong>. Watch <strong>B2</strong>.</p>",
                     "terms": [term("VLOOKUP"), term("Index number")],
                     "excel": VBOX,
                     "sheet": shop(["MUG"], {"B1": "Price"}, {"B2": V1}, open=["A2"], target=["B2"]),
                     "after": "<p>Price is the <strong>third</strong> column of the table D2:F5, so the index number is 3.</p>",
                     "cheat": [{"code": V1, "say": "Find A2 in column D, bring back column 3 of the table"}],
                     "remember": rem(1)},
                    quiz("The table is D2:F5, with Code, Item and Price. A2 holds ROP. What does =VLOOKUP(A2,D2:F5,2,FALSE) show?", ["Rope", "6", "ROP", "2"],
                         "The index number is 2, and the second column of the table is Item.", title="Predict the result"),
                    fill("Complete the sentences about VLOOKUP.", ["VLOOKUP searches [[down]] the first column.", "The value you search for is the [[lookup value]].", "The column with the answer is the [[index number]]."],
                         ["across", "total"], "VLOOKUP goes down the first column to find the row, then across to the column you number."),
                    code("Your turn: name and price",
                         "<p>A customer wants the item with the code <strong>BLK</strong>.</p><ol><li>In <strong>B2</strong>, use VLOOKUP to show the <strong>item</strong>.</li><li>In <strong>C2</strong>, use VLOOKUP to show the <strong>price</strong>.</li></ol><p>The table is E2:G5.</p>",
                         shop(["BLK"], {"B1": "Item", "C1": "Price"}, {}, cols=7, at="E", open=["B2", "C2"], target=["B2", "C2"]),
                         "Both formulas start =VLOOKUP(A2,E2:G5, and end ,FALSE). Item is column 2 of the table and Price is column 3.",
                         vals("B", ["Blanket"]) + vals("C", [15]) + [fn("B2", "VLOOKUP"), fn("C2", "VLOOKUP")],
                         ["B2: =VLOOKUP(A2,E2:G5,2,FALSE)", "C2: =VLOOKUP(A2,E2:G5,3,FALSE)"], excel=EXAM_COPY),
                    code("Find the mistake: the wrong column",
                         "<p><strong>B2</strong> should show the <strong>price</strong> of a torch, 8. It shows the item name.</p><p>Retype the formula in B2.</p>",
                         shop(["TOR"], {"B1": "Price"}, {"B2": "=VLOOKUP(A2,D2:F5,2,FALSE)"}, open=["B2"], target=["B2"]),
                         "Price is the third column of the table, so the index number is 3.", vals("B", [8]) + [fn("B2", "VLOOKUP")], [f"B2: {V1}"]),
                ]})

    # 2. FALSE and $
    lock = "=VLOOKUP(A{r},$D$2:$F$5,3,FALSE)"
    list5 = ["TOR", "BLK", "MUG", "BLK", "ROP"]
    out.append({"id": "exact-match-and-locking-the-table", "title": "Exact Match and Locking the Table",
                "summary": "End a lookup with FALSE for an exact match, and lock the table with $ so the formula can be filled down.",
                "steps": [
                    {"type": "learn", "title": "Why FALSE?",
                     "html": "<p>The shop does not sell anything with the code <strong>PEG</strong>. Both formulas below search for it.</p>"
                             "<p>B2 leaves out the last part. Excel then takes a <strong>near</strong> match, so it shows the price of a mug. That is wrong, and nothing warns you.</p>"
                             "<p>B3 ends with FALSE. That asks for an <strong>exact match</strong>.</p><!--term-->"
                             "<p>Try it: change <strong>A3</strong> to <strong>ROP</strong>, a code that is in the table.</p>",
                     "terms": [term("Exact match (FALSE)")],
                     "image": img("exact-match-false", "Looking up the code PEG, which is not in the table. Without FALSE the formula gives 4, the price of a mug, which is wrong. With FALSE it gives the error N/A, which tells you the code is not there"),
                     "sheet": shop(["PEG", "PEG"], {"B1": "Price"}, {"B2": "=VLOOKUP(A2,D2:F5,3)", "B3": "=VLOOKUP(A3,D2:F5,3,FALSE)"}, open=["A3"], target=["B2", "B3"]),
                     "after": "<p><strong>#N/A</strong> looks worse than 4, but it is honest: PEG is not in the table.</p>",
                     "cheat": [{"code": "FALSE", "say": "The last part of a lookup: exact match only"}],
                     "remember": rem(3)},
                    quiz("PEG is not in the table. What does =VLOOKUP(\"PEG\",D2:F5,3,FALSE) show?", ["#N/A", "0", "FALSE", "The nearest price"],
                         "With FALSE, a value that is not in the table gives #N/A.", title="Predict the result"),
                    {"type": "learn", "title": "Lock the table before you fill",
                     "html": "<p>When you fill a formula down, its references move down too. The code must move: A2, A3, A4. The table must <strong>stay</strong>.</p>"
                             "<p>Put <strong>$</strong> signs in the table range: <strong>$D$2:$F$5</strong>.</p>"
                             "<p>Try it: click <strong>B2</strong>, then <strong>B6</strong>. Look at the formula bar. Only the code changes.</p>",
                     "excel": LOCK_BOX,
                     "sheet": shop(list5, {"B1": "Price"}, col("B", lock, 2, 6), lock_all=True),
                     "after": "<p>B6 still searches $D$2:$F$5, so it finds ROP.</p>",
                     "cheat": [{"code": lock.format(r=2), "say": "Ready to fill down: the table is locked"}],
                     "remember": rem(4)},
                    fill("Complete the formula so it is ready to fill down.", ["=VLOOKUP(A2,[[$D$2:$F$5]],[[3]],[[FALSE]])"], ["D2:F5", "TRUE"],
                         "The table has $ signs, Price is column 3, and FALSE gives an exact match."),
                    code("Your turn: price list",
                         "<p>Show the <strong>item</strong> for each code. Type the formula in <strong>B2</strong>, with the table locked." + FILL_NOTE + "</p>",
                         shop(list5, {"B1": "Item"}, {}, open=cells("B", 2, 6), target=cells("B", 2, 6), fill=True),
                         "B2 is =VLOOKUP(A2,$D$2:$F$5,2,FALSE). Then fill down to B6.",
                         vals("B", ["Torch", "Blanket", "Mug", "Blanket", "Rope"]) + [fn("B2", "VLOOKUP")],
                         down("B", "=VLOOKUP(A{r},$D$2:$F$5,2,FALSE)", 2, 6), excel=EXAM_FALSE),
                    code("Find the mistake: the table moved",
                         "<p>This formula was filled down without <strong>$</strong> signs. <strong>B3</strong> to <strong>B6</strong> show #N/A.</p><p>Fix <strong>B2</strong>, then fill it down to row 6.</p>",
                         shop(list5, {"B1": "Price"}, {f"B{r}": f"=VLOOKUP(A{r},D{r}:F{r + 3},3,FALSE)" for r in range(2, 7)}, open=cells("B", 2, 6), target=cells("B", 2, 6), fill=True),
                         "The table range is $D$2:$F$5.", vals("B", [8, 15, 4, 15, 6]) + [fn("B2", "VLOOKUP")], down("B", lock, 2, 6)),
                ]})

    # 3. HLOOKUP
    h = "=HLOOKUP(A{r},$B$7:$D$9,2,FALSE)"
    names = ["Climb", "Archery", "Kayak", "Climb"]
    out.append({"id": "hlookup-search-across", "title": "HLOOKUP: Search Across",
                "summary": "Use HLOOKUP when the values you search for are along the top row of the table.",
                "steps": [
                    {"type": "learn", "title": "A table on its side",
                     "html": "<p>This table has the activities <strong>along the top</strong>. Each activity has its own column.</p>"
                             "<p><strong>HLOOKUP</strong> searches <strong>across</strong> the top row. The H stands for horizontal, which means side to side.</p><!--term-->"
                             "<p>The index number now counts <strong>rows</strong> down the table. Row 1 is the top row, so Price is row 2.</p>"
                             "<p>Try it: change <strong>A2</strong> from Climb to <strong>Kayak</strong>.</p>",
                     "terms": [term("HLOOKUP")],
                     "image": img("hlookup-across", "A table with Kayak, Climb and Archery along the top row. HLOOKUP goes across the top row to find Climb, then down to row 2 of the table and brings back the price 15"),
                     "excel": HBOX,
                     "sheet": across(["Climb"], {"B2": h.format(r=2)}, ["A2"]),
                     "after": "<p>The table range is $B$7:$D$9. It starts with the row that holds the activity names.</p>",
                     "cheat": [{"code": h.format(r=2), "say": "Find A2 along the top row, bring back row 2 of the table"}],
                     "remember": rem(2)},
                    quiz("Row 7 holds Kayak, Climb, Archery. Row 8 holds prices and row 9 holds leaders. A2 holds Archery. What does =HLOOKUP(A2,$B$7:$D$9,3,FALSE) show?", ["Raj", "9", "Archery", "Ivy"],
                         "Row 3 of the table is the leaders row. Raj leads Archery.", title="Predict the result", sheet=across(["Archery"], {}, head=("Activity", "Leader"))),
                    fill("Complete the sentences.", ["[[HLOOKUP]] searches across the top row.", "[[VLOOKUP]] searches down the first column.", "In HLOOKUP, the index number counts [[rows]]."],
                         ["columns", "SUM"], "H is for horizontal (across). V is for vertical (down)."),
                    code("Your turn: who is the leader?",
                         "<p>Show the <strong>leader</strong> of each activity. Type the formula in <strong>B2</strong>, with the table locked." + FILL_NOTE + "</p>",
                         across(names, {}, cells("B", 2, 5), head=("Activity", "Leader"), fill=True),
                         "The leaders are in row 3 of the table: =HLOOKUP(A2,$B$7:$D$9,3,FALSE).",
                         vals("B", ["Ivy", "Raj", "Sam", "Ivy"]) + [fn("B2", "HLOOKUP")], down("B", "=HLOOKUP(A{r},$B$7:$D$9,3,FALSE)", 2, 5), excel=EXAM_WHICH),
                    code("Find the mistake: the wrong lookup",
                         "<p><strong>B2</strong> should show the price of Climb, 15. It shows #N/A.</p><p>Look at where the activity names are, then retype the formula in B2.</p>",
                         across(["Climb"], {"B2": "=VLOOKUP(A2,$B$7:$D$9,2,FALSE)"}, ["B2"]),
                         "The names are along the top row, so use HLOOKUP.", vals("B", [15]) + [fn("B2", "HLOOKUP")], [f"B2: {h.format(r=2)}"]),
                ]})

    # 4. IF with a lookup
    gap = ["ROP", "", "MUG", "TOR", ""]
    b4 = '=IF(A{r}<>"",VLOOKUP(A{r},$D$2:$F$5,3,FALSE),"")'
    e4 = '=IF(A{r}="","",VLOOKUP(A{r},$D$2:$F$5,{c},FALSE))'
    c4 = '=VLOOKUP(A{r},$E$2:$G$5,IF(B{r}="Staff",3,2),FALSE)'
    who = [("TOR", "Staff"), ("BLK", "Camper"), ("ROP", "Staff"), ("BLK", "Staff"), ("MUG", "Camper")]
    out.append({"id": "if-with-a-lookup", "title": "IF with a Lookup",
                "summary": "Use IF to skip empty rows before a lookup, and to choose which column the answer comes from.",
                "steps": [
                    {"type": "learn", "title": "Skip the empty rows",
                     "html": "<p>An order form often has empty rows. A lookup on an empty cell shows <strong>#N/A</strong>, and it spoils any total.</p>"
                             "<p>Ask first: is there a code? <strong>A2&lt;&gt;\"\"</strong> means \"A2 is not empty\".</p>"
                             "<p>If it is true, do the lookup. If not, show nothing.</p>"
                             "<p>Try it: type <strong>BLK</strong> in <strong>A3</strong>, which is empty now.</p>",
                     "image": img("if-before-lookup", "A flow diagram. Is A2 not empty? Yes does the lookup and shows the price. No shows nothing, so there is no N/A error in empty rows"),
                     "sheet": shop(gap, {"B1": "Price"}, col("B", b4, 2, 6), open=["A3"], target=["A3"]),
                     "after": "<p>Rows 3 and 6 show nothing until they have a code.</p>",
                     "cheat": [{"code": b4.format(r=2), "say": "Look up only if A2 is not empty"}],
                     "remember": rem(6)},
                    quiz('A2 is empty. What does =IF(A2<>"",VLOOKUP(A2,$D$2:$F$5,3,FALSE),"") show?', ["Nothing", "#N/A", "0", "FALSE"],
                         "The test is false, so IF shows \"\", which is nothing. The lookup is never done.", title="Predict the result"),
                    {"type": "learn", "title": "Test for empty first",
                     "html": "<p>You can also ask the question the other way round: is the cell <strong>empty</strong>?</p>"
                             "<ol><li><strong>If A2 is empty</strong> (A2=\"\"), show nothing (\"\").</li><li><strong>If not</strong>, do the VLOOKUP.</li></ol>"
                             "<p>The answer for an empty cell comes first, and the lookup goes last.</p>"
                             "<p>Try it: type <strong>MUG</strong> in <strong>A3</strong>, which is empty now.</p>",
                     "image": img("if-empty-then-lookup", "A flow diagram. Is A2 empty? Yes shows nothing. No does the VLOOKUP and shows the price"),
                     "sheet": shop(gap, {"B1": "Price"}, col("B", e4.replace("{c}", "3"), 2, 6), open=["A3"], target=["A3"]),
                     "after": "<p>Both ways give the same result. Only the order changes: with <strong>=\"\"</strong> the lookup is last, with <strong>&lt;&gt;\"\"</strong> the lookup is in the middle.</p>",
                     "cheat": [{"code": e4.format(r=2, c=3), "say": "If A2 is empty show nothing, else look it up"}]},
                    {"type": "learn", "title": "Let IF choose the column",
                     "html": "<p>Now the shop has two prices: one for campers and one for staff.</p>"
                             "<p>The index number can be an <strong>IF</strong>. For Staff it gives 3, for everyone else it gives 2.</p>"
                             "<p>Try it: change <strong>B2</strong> from Staff to <strong>Camper</strong>.</p>",
                     "image": img("if-chooses-column", "The IF inside a VLOOKUP asks if B2 is Staff. Yes gives column 3, the staff price of 6. No gives column 2, the camper price of 8"),
                     "sheet": two_price(who[:3], col("C", c4, 2, 4), ["B2"]),
                     "after": "<p>This longer formula gives the same answer: <strong>=IF(B2=\"Staff\",</strong> one VLOOKUP with column 3<strong>,</strong> another with column 2<strong>)</strong>.</p>",
                     "cheat": [{"code": c4.format(r=2), "say": "Column 3 for Staff, column 2 for the rest"}],
                     "remember": rem(7)},
                    fill("Complete the formula: show nothing when A2 is empty.", ["=IF(A2[[<>]]\"\",[[VLOOKUP]](A2,$D$2:$F$5,3,FALSE),[[\"\"]])"], ["=", "0"],
                         "<> means not equal. Two quote marks with nothing between them show nothing."),
                    code("Your turn: an order form",
                         "<p>Show the <strong>item</strong> for each code. If the code cell is empty, show nothing. If not, use VLOOKUP. Type the formula in <strong>B2</strong>." + FILL_NOTE + "</p>",
                         shop(["MUG", "BLK", "", "TOR", ""], {"B1": "Item"}, {}, open=cells("B", 2, 6), target=cells("B", 2, 6), fill=True),
                         'B2 is =IF(A2="","",VLOOKUP(A2,$D$2:$F$5,2,FALSE)). The version that starts =IF(A2<>"", is right too.',
                         vals("B", ["Mug", "Blanket", "", "Torch", ""]) + [fn("B2", "IF"), fn("B2", "VLOOKUP")],
                         down("B", e4.replace("{c}", "2"), 2, 6), excel=EXAM_BLANK),
                    code("Your turn: camper or staff",
                         "<p>Show the right <strong>price</strong> for each person. Camper prices are in column 2 of the table and Staff prices are in column 3. Type the formula in <strong>C2</strong>." + FILL_NOTE + "</p>",
                         two_price(who, {}, cells("C", 2, 6), fill=True),
                         'C2 is =VLOOKUP(A2,$E$2:$G$5,IF(B2="Staff",3,2),FALSE).',
                         vals("C", [6, 15, 5, 10, 4]) + [fn("C2", "IF"), fn("C2", "VLOOKUP")], down("C", c4, 2, 6)),
                    code("Find the mistake: errors in empty rows",
                         "<p>The total in <strong>B7</strong> shows #N/A, because <strong>B3</strong> looks up an empty cell.</p><p>Retype the formula in <strong>B3</strong> so an empty row shows nothing.</p>",
                         shop(["ROP", "", "MUG"], {"B1": "Price"}, {"B2": lock.format(r=2), "B3": lock.format(r=3), "B4": lock.format(r=4), "A7": "Total", "B7": "=SUM(B2:B4)"}, rows=7, open=["B3"], target=["B3"]),
                         'Use =IF(A3="","", the lookup) or =IF(A3<>"", the lookup, "").', vals("B", [""], 3) + [fn("B3", "IF"), fn("B3", "VLOOKUP")] + vals("B", [10], 7), [f"B3: {b4.format(r=3)}"]),
                ]})

    # 5. HLOOKUP with + 1
    p1 = "=HLOOKUP($B$1,$D$1:$F$6,A{r}+1,FALSE)"
    p2 = '=IF(HLOOKUP($B$1,$D$1:$F$6,A{r}+1,FALSE)=0,"",HLOOKUP($B$1,$D$1:$F$6,A{r}+1,FALSE))'
    out.append({"id": "lookup-a-list-with-plus-one", "title": "Look Up a List with + 1",
                "summary": "Use an item number + 1 as the row number, so one HLOOKUP formula can bring back a whole list.",
                "steps": [
                    {"type": "learn", "title": "Why + 1?",
                     "html": "<p>Each camp has a list of activities under its name. You want the whole list for the camp in <strong>B1</strong>.</p>"
                             "<p>The numbers 1 to 5 are in column A, so they can choose the row. But row 1 of the table holds the <strong>headings</strong>. Activity 1 is in row 2, activity 2 is in row 3, and so on.</p>"
                             "<p>So the row number is <strong>A4+1</strong>.</p>"
                             "<p>Try it: change <strong>B1</strong> from Lake to <strong>Beach</strong>. The whole list changes.</p>",
                     "image": img("hlookup-plus-one", "A table with the heading Lake in row 1 and the activities Kayak, Swim and Fish in rows 2, 3 and 4. Item 1 is in row 2, item 2 is in row 3 and item 3 is in row 4, so the row number is the item number plus 1"),
                     "sheet": camps("Lake", col("B", p1, 4, 8), ["B1"]),
                     "after": "<p>Beach has only four activities, so the last cell shows <strong>0</strong>. The next step fixes that.</p>"
                              "<p>B1 has <strong>$</strong> signs too, because every row looks up the same camp.</p>",
                     "cheat": [{"code": p1.format(r=4), "say": "Item number + 1 skips the heading row"}],
                     "remember": rem(5)},
                    quiz("Row 1 of the table holds headings. A6 holds 3. Which row of the table does A6+1 read?", ["Row 4, which holds item 3", "Row 3, which holds item 2", "Row 6, which holds item 5", "Row 1, which holds the headings"],
                         "3 + 1 is 4. Item 3 is in row 4, because the headings take row 1.", title="Predict the result"),
                    {"type": "learn", "title": "Hide the zeros",
                     "html": "<p>When a lookup finds an <strong>empty</strong> cell, it shows <strong>0</strong>. Hill has only three activities, so two rows would show 0.</p>"
                             "<p>Use IF: if the lookup equals 0, show nothing. If not, do the lookup again and show it.</p>"
                             "<p>Try it: change <strong>B1</strong> from Hill to <strong>Lake</strong>.</p>",
                     "sheet": camps("Hill", col("B", p2, 4, 8), ["B1"]),
                     "after": "<p>The lookup is in the formula twice: once in the test, and once as the answer.</p>",
                     "cheat": [{"code": p2.format(r=4), "say": "Show nothing when the lookup finds an empty cell"}]},
                    fill("Complete the sentences.", ["The headings are in row [[1]] of the table.", "Item 1 is in row [[2]], so add [[1]] to the item number.", "A lookup that finds an empty cell shows [[0]]."],
                         ["5", "#N/A"], "The heading row pushes every item down by one row."),
                    code("Your turn: the Lake list",
                         "<p>Show the five activities for the camp in <strong>B1</strong>. Use <strong>HLOOKUP</strong>, with the number in column A + 1 as the row. Type the formula in <strong>B4</strong>, lock <strong>B1</strong> and the table, then fill down to row 8.</p>",
                         camps("Lake", {}, cells("B", 4, 8), fill=True),
                         "B4 is =HLOOKUP($B$1,$D$1:$F$6,A4+1,FALSE).", vals("B", ["Kayak", "Swim", "Fish", "Sail", "Raft"], 4) + [fn("B4", "HLOOKUP")], down("B", p1, 4, 8), excel=EXAM_PLUS),
                    code("Your turn: no zeros",
                         "<p>The camp is now <strong>Hill</strong>, which has three activities. Show them, and show <strong>nothing</strong> in the other two rows. Type the formula in <strong>B4</strong>, then fill down to row 8.</p>",
                         camps("Hill", {}, cells("B", 4, 8), fill=True),
                         'Start =IF(HLOOKUP($B$1,$D$1:$F$6,A4+1,FALSE)=0,"", then type the same HLOOKUP again and close the IF bracket.',
                         vals("B", ["Climb", "Hike", "Cave", "", ""], 4) + [fn("B4", "IF"), fn("B4", "HLOOKUP")], down("B", p2, 4, 8)),
                    code("Find the mistake: the heading is in the list",
                         "<p>The list should start with <strong>Kayak</strong>. It starts with Lake, the heading.</p><p>Fix <strong>B4</strong>, then fill it down to row 8.</p>",
                         camps("Lake", col("B", "=HLOOKUP($B$1,$D$1:$F$6,A{r},FALSE)", 4, 8), cells("B", 4, 8), fill=True),
                         "Change A4 to A4+1 in the formula.", vals("B", ["Kayak", "Swim", "Fish", "Sail", "Raft"], 4) + [fn("B4", "HLOOKUP")], down("B", p1, 4, 8)),
                ]})

    # 6. Another sheet or file
    s6 = "=VLOOKUP(A{r},Prices!$A$2:$C$5,3,FALSE)"
    f6 = "=VLOOKUP(A{r},prices.csv!$A$2:$C$5,{c},FALSE)"
    csv = OTHER | {"name": "prices.csv", "tab": "orders.xlsx"}
    out.append({"id": "lookup-from-another-sheet-or-file", "title": "Look Up from Another Sheet or File",
                "summary": "Use a lookup table that is on another sheet, or in another file such as a CSV file.",
                "steps": [
                    {"type": "learn", "title": "Another sheet",
                     "html": "<p>The price table is often kept away from the orders. Here it is on a second sheet called <strong>Prices</strong>. Use the tabs under the grid to look at both.</p>"
                             "<p>In the formula, write the sheet name and an exclamation mark before the range: <strong>Prices!$A$2:$C$5</strong>.</p>"
                             "<p>Try it: click <strong>D2</strong> to read the formula, then change <strong>A2</strong> to <strong>TOR</strong>.</p>",
                     "image": img("lookup-another-sheet", "Two sheets, Orders and Prices. The formula on the Orders sheet searches the table Prices!$A$2:$C$5 on the other sheet and brings the price 6 back"),
                     "sheet": orders(col("D", s6, 2, 5), ["A2"]),
                     "after": "<p>Everything else is the same: the index number, <strong>FALSE</strong> and the <strong>$</strong> signs.</p>",
                     "cheat": [{"code": s6.format(r=2), "say": "Search a table on the Prices sheet"}],
                     "remember": rem(4)},
                    {"type": "learn", "title": "Another file",
                     "html": "<p>In an exam task the table is often in a separate <strong>CSV file</strong>. Open both files in Excel. The formula then starts with the file name: <strong>prices.csv!$A$2:$C$5</strong>.</p>"
                             "<p>You do not have to type it. Type <strong>=VLOOKUP(A2,</strong> then go to the other file and drag across the table.</p>",
                     "excel": OTHER_BOX,
                     "sheet": orders(col("D", f6.replace("{c}", "3"), 2, 5), lock_all=True, other=csv),
                     "after": "<p>Sometimes you may see square brackets, such as <strong>[prices.csv]prices!$A$2:$C$5</strong>. That is the file name, then the sheet name. If the other file is closed, Excel also shows its folder.</p>",
                     "cheat": [{"code": f6.format(r=2, c=3), "say": "Search a table in the file prices.csv"}]},
                    quiz("Which part of =VLOOKUP(A2,Prices!$A$2:$C$5,3,FALSE) tells Excel to use another sheet?", ["Prices!", "$A$2:$C$5", "A2", "FALSE"],
                         "The sheet name and the ! come before the range."),
                    fill("Complete the formula. The table is on the sheet called Prices.", ["=VLOOKUP(A2,[[Prices!]][[$A$2:$C$5]],3,FALSE)"], ["Prices:", "Orders!"],
                         "The sheet name comes first, then !, then the locked range."),
                    code("Your turn: prices from the other sheet",
                         "<p>Show the <strong>price</strong> for each code in <strong>D2</strong> to <strong>D5</strong>. The table is on the <strong>Prices</strong> sheet, in A2:C5.</p><p>Type the formula in D2 with the table locked, then fill down.</p>",
                         orders({}, cells("D", 2, 5), fill=True),
                         "D2 is =VLOOKUP(A2,Prices!$A$2:$C$5,3,FALSE).", vals("D", [6, 15, 8, 4]) + [fn("D2", "VLOOKUP")], down("D", s6, 2, 5), excel=EXAM_FALSE),
                    code("Your turn: items from a CSV file",
                         "<p>The table is now in the file <strong>prices.csv</strong>, in A2:C5. Show the <strong>item</strong> for each code in <strong>D2</strong> to <strong>D5</strong>.</p><p>Type <strong>=VLOOKUP(A2,</strong> in D2, open the prices.csv tab and drag across A2 to C5. Finish the formula, then fill down.</p>",
                         orders({"D1": "Item"}, cells("D", 2, 5), other=csv, fill=True),
                         "D2 is =VLOOKUP(A2,prices.csv!$A$2:$C$5,2,FALSE).", vals("D", ["Rope", "Blanket", "Torch", "Mug"]) + [fn("D2", "VLOOKUP")], down("D", f6.replace("{c}", "2"), 2, 5)),
                    code("Find the mistake: the sheet name is missing",
                         "<p><strong>D2</strong> should show the price, 6. It shows <strong>Mon</strong>, because it searches this sheet, not the Prices sheet.</p><p>Retype the formula in D2.</p>",
                         orders({"D2": "=VLOOKUP(A2,$A$2:$C$5,3,FALSE)"}, ["D2"]),
                         "Put Prices! before the range.", vals("D", [6]) + [fn("D2", "VLOOKUP")], [f"D2: {s6.format(r=2)}"]),
                ]})

    # 7. XLOOKUP and #N/A
    x = "=XLOOKUP(A{r},$D$2:$D$5,$F$2:$F$5)"
    xn = '=XLOOKUP(A{r},$D$2:$D$5,$E$2:$E$5,"Not found")'
    out.append({"id": "xlookup-and-not-found", "title": "XLOOKUP and #N/A",
                "summary": "Try XLOOKUP, the newer lookup function, and fix a lookup that shows #N/A.",
                "steps": [
                    {"type": "learn", "title": "The newer lookup",
                     "html": "<p><strong>XLOOKUP</strong> does the job of VLOOKUP and HLOOKUP. You do not count columns.</p><!--term-->"
                             "<p>You give it three things: what to find, the cells to search, and the cells with the answers. It looks for an exact match unless you tell it not to, so there is no FALSE.</p>"
                             "<p>Try it: change <strong>A2</strong> from ROP to <strong>BLK</strong>.</p>",
                     "terms": [term("XLOOKUP")],
                     "image": img("xlookup-parts", "The three parts of XLOOKUP: what to find (A2), the cells to search (D2 to D5) and the cells with the answers (F2 to F5). An extra fourth part says what to show if nothing is found"),
                     "excel": XBOX,
                     "sheet": shop(["ROP"], {"B1": "Price"}, {"B2": x.format(r=2)}, open=["A2"], target=["B2"]),
                     "after": "<p>There is also an older function called <strong>LOOKUP</strong>. It needs a sorted table, so use one of the other three.</p>",
                     "cheat": [{"code": x.format(r=2), "say": "Search column D, answer from column F"}]},
                    {"type": "learn", "title": "Not found",
                     "html": "<p>When a lookup cannot find the value, it shows <strong>#N/A</strong>, short for \"not available\".</p><!--term-->"
                             "<p>In this sheet, A3 has a spelling mistake: <strong>MGU</strong>. VLOOKUP shows the error. XLOOKUP can show your own message, from its fourth part.</p>"
                             "<p>Try it: fix the code in <strong>A3</strong>. Type <strong>MUG</strong>.</p>",
                     "terms": [term("#N/A")],
                     "sheet": shop(["TOR", "MGU"], {"B1": "Price", "C1": "Item"}, {"B2": "=VLOOKUP(A2,$E$2:$G$5,3,FALSE)", "B3": "=VLOOKUP(A3,$E$2:$G$5,3,FALSE)", "C2": '=XLOOKUP(A2,$E$2:$E$5,$F$2:$F$5,"Not found")', "C3": '=XLOOKUP(A3,$E$2:$E$5,$F$2:$F$5,"Not found")'},
                                   cols=7, at="E", open=["A3"], target=["A3"]),
                     "after": "<p>Look for a spelling mistake, an extra space, or a table range that misses a row.</p>",
                     "cheat": [{"code": '=XLOOKUP(A2,$D$2:$D$5,$E$2:$E$5,"Not found")', "say": "Show your own message instead of #N/A"}],
                     "remember": rem(8)},
                    quiz('D2:D5 holds BLK, MUG, ROP and TOR. A2 holds PEG. What does =XLOOKUP(A2,$D$2:$D$5,$F$2:$F$5,"Sold out") show?', ["Sold out", "#N/A", "0", "PEG"],
                         "PEG is not in the list, so XLOOKUP shows the text in its fourth part.", title="Predict the result"),
                    fill("Complete the sentences.", ["[[#N/A]] means the value was not found.", "XLOOKUP needs the cells to [[search]] and the cells with the [[answers]]."],
                         ["#NAME?", "headings"], "XLOOKUP(what to find, cells to search, cells with the answers)."),
                    code("Your turn: your own message",
                         "<p>Show the <strong>item</strong> for each code with <strong>XLOOKUP</strong>. A code that is not in the table should show <strong>Not found</strong>. Type the formula in <strong>B2</strong>, with both ranges locked." + FILL_NOTE + "</p>",
                         shop(["MUG", "PEG", "TOR", "BLK", "CUP"], {"B1": "Item"}, {}, open=cells("B", 2, 6), target=cells("B", 2, 6), fill=True),
                         'B2 is =XLOOKUP(A2,$D$2:$D$5,$E$2:$E$5,"Not found").',
                         vals("B", ["Mug", "Not found", "Torch", "Blanket", "Not found"]) + [fn("B2", "XLOOKUP")], down("B", xn, 2, 6)),
                    code("Find the mistake: two causes of #N/A",
                         "<p><strong>B3</strong> and <strong>B4</strong> show #N/A.</p><ol><li>The code in <strong>A3</strong> is spelt wrong. It should be the code for a <strong>blanket</strong>.</li><li>The table range misses the last row. Fix the formula in <strong>B2</strong> and fill it down to row 4.</li></ol>",
                         shop(["MUG", "BKL", "TOR"], {"B1": "Price"}, col("B", "=VLOOKUP(A{r},$D$2:$F$4,3,FALSE)", 2, 4), open=["A3"] + cells("B", 2, 4), target=["A3"] + cells("B", 2, 4), fill=True),
                         "A3 should be BLK, and the table range should be $D$2:$F$5.", vals("B", [4, 15, 8]) + [fn("B2", "VLOOKUP")], ["A3: BLK"] + down("B", lock, 2, 4)),
                ]})

    # 8. Quiz and exam task
    targets = [f"{c}{r}" for c in "BDF" for r in range(5, 11)] + ["F11"]
    keep = {"B": (5, 6, 7, 10), "D": (5, 6, 8, 10), "F": (5, 7, 8)}
    checks = []
    for letter, answers in ANSWERS.items():
        checks += [c for c in vals(letter, answers, 5) if int(c["cell"][1:]) in keep[letter]]
    checks += vals("F", [TOTAL], 11) + [fn("B5", "VLOOKUP"), fn("D5", "VLOOKUP"), fn("F11", "SUM")]
    out.append({"id": "section-6-quiz-and-exam-task", "title": "Quiz and Exam Task: Camp Kit Hire",
                "summary": "Check what you know about lookups, then try two exam-style tasks: a hire bill and a packing list.",
                "steps": [
                    quiz("The names you search for are down the left side of a table. Which function fits?", ["VLOOKUP", "HLOOKUP", "SUMIF", "COUNTIF"], "VLOOKUP searches down the first column."),
                    quiz("Which formula can be filled down safely?", ["=VLOOKUP(A2,$D$2:$F$5,2,FALSE)", "=VLOOKUP(A2,D2:F5,2,FALSE)", "=VLOOKUP($A$2,$D$2:$F$5,2,FALSE)", "=VLOOKUP($A$2,D2:F5,2,FALSE)"],
                         "The table is locked and the code in A2 can move to A3, A4 and so on."),
                    quiz("A VLOOKUP leaves out the last part, FALSE. What can happen?", ["It gives a near match that is wrong", "It always shows #N/A", "It adds the column up", "It searches across the top row"],
                         "Without FALSE, Excel takes an approximate match."),
                    quiz('What is the IF for in =VLOOKUP(A2,$E$2:$G$5,IF(B2="Staff",3,2),FALSE)?', ["To choose the answer column", "To skip the empty rows", "To lock the table range", "To sort the lookup table"],
                         "IF gives the index number: 3 for Staff, 2 for everyone else."),
                    quiz("A lookup shows #N/A. What should you check first?", ["The spelling and the table range", "The width of the column", "The colour of the cell", "The name of the font"],
                         "#N/A means the value was not found in the first column or top row of the table."),
                    {"type": "learn", "title": "Read task 1 first",
                     "html": "<p>A camp hires out kit. The hire form is on the sheet <strong>Hire</strong>, with six rows for items. Some rows are empty. The table is on the sheet <strong>Kit</strong>: code, item, member price and visitor price for one day.</p>"
                             "<p>Write each formula in row 5, then fill it down to row 10. An empty row must show nothing.</p>"
                             "<ol><li><strong>B (Item):</strong> look up the code on the Kit sheet and show the item.</li>"
                             "<li><strong>D (Price):</strong> look up the price for one day: the <strong>member</strong> price if Type is Member, else the <strong>visitor</strong> price.</li>"
                             "<li><strong>F (Cost):</strong> Price times Days.</li>"
                             "<li><strong>F11:</strong> the total cost.</li></ol>",
                     "excel": EXAM_BLANK},
                    code("Exam task 1: the hire bill", "<p>Do the steps above. The table is Kit!A2:D7. Submit checks some rows in each column.</p>",
                         {"cells": put([("Camp Kit Hire",)], "A", 1) | put([HEAD] + HIRE, "A", 4) | {"A11": "Total"}, "cols": 6, "rows": 11, "fill": True,
                          "bold": ["A1", *(f"{c}4" for c in "ABCDEF"), "A11"], "open": targets, "target": targets, "widths": {"A": 130, "B": 124, "C": 84, "D": 74, "E": 64, "F": 74}, "other": KIT2},
                         'B5 is =IF(A5<>"",VLOOKUP(A5,Kit!$A$2:$D$7,2,FALSE),""). D5 is the same with IF(C5="Member",3,4) as the index number. F5 is =IF(A5="","",D5*E5).',
                         checks, [x for k, v in FORMULAS.items() for x in down(k, v, 5, 10)] + ["F11: =SUM(F5:F10)"], excel=EXAM_TASK),
                    code("Exam task 2: the packing list",
                         "<p>Each kind of trip has its own packing list. The headings are in row 1 of the table D1:F6.</p><p>In <strong>B4</strong>, use <strong>HLOOKUP</strong> and the number in column A to show the list for the trip in <strong>B1</strong>. Show nothing when there is no item. Fill down to row 8.</p>",
                         {"cells": pack_cells(), "cols": 6, "rows": 8, "bold": ["A1", "A3", "B3", "D1", "E1", "F1"], "fill": True, "open": cells("B", 4, 8), "target": cells("B", 4, 8)},
                         "Start =IF(HLOOKUP($B$1,$D$1:$F$6,A4+1,FALSE)=0,\"\", then type the same HLOOKUP again.",
                         vals("B", ["Boots", "Map", "Coat", "Rope", ""], 4) + [fn("B4", "HLOOKUP")], down("B", p2, 4, 8), excel=EXAM_PLUS),
                    {"type": "learn", "title": "Now try it in Excel", "practice": True,
                     "html": "<p>Open Excel and try both exam tasks in the real program.</p>"
                             "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                             "<li>Do task 1 on the <strong>Hire</strong> sheet and task 2 on the <strong>Packing</strong> sheet.</li>"
                             "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save when you finish (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                             "<p>The practice file has the data and the steps. Then open the model answer to compare.</p>",
                     "remember": rem(3, 4, 6, 8)},
                ]})
    return out


HEAD = ("Code", "Item", "Type", "Price", "Days", "Cost")
HIRE = [("TNT", "", "Member", "", "3", ""), ("STV", "", "Visitor", "", "2", ""), ("", "", "", "", "", ""), ("LMP", "", "Visitor", "", "4", ""), ("TNT", "", "Visitor", "", "1", ""), ("", "", "", "", "", "")]
KITROWS = [("Code", "Item", "Member", "Visitor"), ("BAG", "Sleeping bag", "3", "5"), ("CHR", "Chair", "1", "2"), ("LMP", "Lamp", "2", "3"), ("MAT", "Mat", "1.5", "2.5"), ("STV", "Stove", "4", "6"), ("TNT", "Tent", "8", "12")]
KIT2 = {"name": "Kit", "tab": "Hire", "cells": put(KITROWS, "A", 1), "cols": 4, "rows": 7, "bold": ["A1", "B1", "C1", "D1"], "widths": {"B": 124}}
FORMULAS = {"B": '=IF(A{r}<>"",VLOOKUP(A{r},Kit!$A$2:$D$7,2,FALSE),"")',
            "D": '=IF(A{r}<>"",VLOOKUP(A{r},Kit!$A$2:$D$7,IF(C{r}="Member",3,4),FALSE),"")',
            "F": '=IF(A{r}="","",D{r}*E{r})'}
ANSWERS = {"B": ["Tent", "Stove", "", "Lamp", "Tent", ""], "D": [8, 6, "", 3, 12, ""], "F": [24, 12, "", 12, 12, ""]}
TOTAL = 60
PACK = [("River", "Hills", "Snow"), ("Towel", "Boots", "Gloves"), ("Hat", "Map", "Scarf"), ("Float", "Coat", "Boots"), ("Sun cream", "Rope", "Flask"), ("Shorts", "", "")]
PACK_FORMULA = '=IF(HLOOKUP($B$1,$D$1:$F$6,A{r}+1,FALSE)=0,"",HLOOKUP($B$1,$D$1:$F$6,A{r}+1,FALSE))'


def pack_cells():
    return {"A1": "Trip", "B1": "Hills", "A3": "No.", "B3": "Pack"} | {f"A{r}": str(r - 3) for r in range(4, 9)} | put(PACK, "D", 1)


def main():
    data = {"lessons": lessons()}
    widen(data["lessons"])
    balance(data["lessons"])
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-6.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-6.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
