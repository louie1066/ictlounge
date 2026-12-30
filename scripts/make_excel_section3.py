"""Builds content/excel-course/section-3.json (Excel Basic, Section 3 Functions). Run: python3 scripts/make_excel_section3.py
Diagrams: scripts/make_excel_diagrams.py. Notes: scripts/make_excel_notes3.py. Practice files: scripts/make_excel_practice.py.

Key word cards and Remember boxes were approved by Mark on 20 Dec 2026. Every Excel path and shortcut was checked against Microsoft's
support pages (20 Dec 2026): Use AutoSum to sum numbers in Excel, Keyboard shortcuts in Excel (Alt + = on Windows, Shift + Command + T on a Mac),
Learn more about SUM (the AutoSum arrow lists Average, Count Numbers, Max, Min), Calculate the smallest or largest number in a range,
Use Formula AutoComplete (Tab or double-click), AVERAGE function (empty cells and text are ignored, zeros are counted),
COUNT function, COUNTA function, Ways to count cells in a range of data (Formulas > More Functions > Statistical),
How to correct a #NAME? error (the top cause is a typo in the function name)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img, chk  # noqa: E402
from make_excel_section2 import val, refs  # noqa: E402


def fn(cell, name, label=None):
    """The cell's formula must use the function NAME (the check ignores text in quotes)."""
    return chk("uses_function", cell, label or f"{cell} uses {name}", f"{cell} should use the {name} function, such as ={name}(B2:B5). It has {{got}}.", name=name)


# Key word cards: (what it means, example, part of the example to highlight)
T = {
    "Function": ("A ready-made formula with a name, such as SUM.", "=SUM(B2:B5)", "SUM"),
    "Argument": ("The part inside the brackets that the function works on.", "B2:B5 in =SUM(B2:B5)", "B2:B5"),
    "SUM": ("Adds up the numbers in the cells you give it.", "=SUM(B2:B5)", None),
    "AutoSum": ("A button that types SUM for you.", "Alt + =", None),
    "#NAME?": ("Excel does not know the name you typed, often because of a spelling mistake.", "=SUMM(B2:B5)", "SUMM"),
    "Range": ("A group of cells next to each other, written first cell, colon, last cell.", "B2:B8", None),
    "Average": ("The total divided by how many numbers there are.", "=AVERAGE(B2:B5)", None),
    "Minimum": ("The smallest number in a group.", "=MIN(B2:B8)", None),
    "Maximum": ("The biggest number in a group.", "=MAX(B2:B8)", None),
    "COUNT": ("Counts the cells that hold numbers.", "=COUNT(B2:B8)", None),
    "COUNTA": ("Counts the cells that are not empty.", "=COUNTA(A2:A8)", None),
}


def term(word):
    say, eg, mark = T[word]
    t = {"word": word, "say": say}
    if eg:
        t["eg"] = eg
        if mark:
            t["mark"] = mark
    return t


REM = {
    1: ["A function is a ready-made formula with a name.", "Write it as the name, then brackets with what to work on, like =SUM(B2:B5).", "A function starts with =, like every formula."],
    2: ["SUM adds up the numbers in the cells you give it.", "AutoSum types SUM for you: Home > Editing > AutoSum, or Alt + =.", "#NAME? usually means a spelling mistake in the function name."],
    3: ["A range is a group of cells next to each other: first cell, colon, last cell.", "B2:B8 means B2 down to B8, and B2:E2 runs along a row."],
    4: ["AVERAGE adds the numbers and divides by how many there are.", "It ignores empty cells and text."],
    5: ["MIN finds the smallest number and MAX finds the biggest.", "Give them a range, like =MAX(B2:B8)."],
    6: ["COUNT counts cells that hold numbers. COUNTA counts every cell that is not empty.", "Use COUNT for how many scores and COUNTA for how many names."],
    7: ["\u201cSports day results\u201d uses SUM, AVERAGE, MIN, MAX and COUNT."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
AUTOCOMPLETE = {"mouse": "type <strong>=SU</strong> and look at the list of names that pops up. Use the arrow keys to pick <strong>SUM</strong> and press <kbd>Tab</kbd>, or double-click it. Then type the range and a closing bracket.",
                "note": "Excel suggests the names as you type, which helps you avoid spelling mistakes. A tip appears with the shape of the function."}
AUTOSUM = {"path": "Home > Editing > AutoSum", "win": "Alt + =", "mac": "Shift + Command + T",
           "note": "Click the empty cell under the numbers (or to the right of a row of numbers), use AutoSum, check the moving dotted line, then press <kbd>Enter</kbd>. AutoSum is also on the Formulas tab."}
DRAG = {"mouse": "click the first cell, hold down the mouse button, drag to the last cell, then let go. Or click the first cell, hold <kbd>Shift</kbd> and click the last cell.",
        "note": "While you type a formula such as <strong>=SUM(</strong> you can drag across the cells instead of typing the range. Excel writes the range for you."}
AVG_BOX = {"path": "Home > Editing > AutoSum (the small arrow) > Average",
           "note": "The same arrow also lists Count Numbers, Max and Min. Check the moving dotted line before you press <kbd>Enter</kbd>."}
MINMAX_BOX = {"path": "Home > Editing > AutoSum (the small arrow) > Max (or Min)",
              "note": "Click the cell under the numbers first. Check the moving dotted line, then press <kbd>Enter</kbd>."}
COUNT_BOX = {"path": "Home > Editing > AutoSum (the small arrow) > Count Numbers",
             "note": "That types COUNT. For COUNTA, go to <strong>Formulas</strong> > <strong>More Functions</strong> > <strong>Statistical</strong> > <strong>COUNTA</strong>, or just type it."}

# Sheets reused by lessons
PLAYERS = {"A1": "Player", "B1": "Points", "A2": "Ali", "B2": "12", "A3": "Bea", "B3": "9", "A4": "Cai", "B4": "15", "A5": "Dee", "B5": "7", "A6": "Eli", "B6": "11"}


def lessons():
    out = []

    # ---------- Lesson 1: What a function is ----------
    out.append({
        "id": "what-a-function-is", "title": "What a Function Is",
        "summary": "Find out what a function is, how its name, brackets and argument fit together, and type your first function.",
        "steps": [
            {"type": "learn", "title": "A ready-made formula",
             "html": "<p>In Section 2 you added cells with <strong>+</strong>. That is fine for two or three cells. But what if you need to add up 20 cells? Typing =B2+B3+B4 and on and on would take a long time, and you could easily miss one.</p>"
                     "<p>Excel has <strong>functions</strong> to help. A function is a ready-made formula with a name. The function <strong>SUM</strong> adds up numbers, so you do not need to type every plus sign.</p><!--term-->"
                     "<p>Both formulas below give the same answer. Click each one to see how it is written.</p>",
             "terms": [term("Function")],
             "image": img("long-formula-vs-function", "Two formulas that give the same total. The long way is =B2+B3+B4+B5+B6+B7+B8+B9. With the SUM function it is just =SUM(B2:B9), which is shorter and clearer"),
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Paper", "B4": "3", "A5": "Glue", "B5": "4",
                                 "A6": "Long way", "B6": "=B2+B3+B4+B5", "A7": "With SUM", "B7": "=SUM(B2:B5)"},
                       "cols": 3, "rows": 7, "bold": ["A1", "B1"], "lock_all": True, "widths": {"A": 90}},
             "after": "<p>The answer is 10 both times. With 20 cells, =SUM(B2:B21) is still short, but the long way would fill the whole formula bar.</p>"},
            {"type": "quiz", "ask": "What is a function in Excel?",
             "options": ["A ready-made formula with a name, such as SUM", "A ready-made chart with a title, such as a pie chart", "A group of cells with a name, such as a price list", "A button with a picture that changes the text style"],
             "answer": 0, "explain": "A function is a ready-made formula with a name. SUM, AVERAGE, MIN and MAX are all functions."},
            {"type": "learn", "title": "The parts of a function",
             "html": "<p>Every function is written the same way:</p>"
                     "<ol><li>The <strong>name</strong>, such as SUM.</li><li>An opening bracket <strong>(</strong>.</li>"
                     "<li>The <strong>argument</strong>: the part that says what the function works on, such as B2:B5.</li><li>A closing bracket <strong>)</strong>.</li></ol><!--term-->"
                     "<p>So <strong>=SUM(B2:B5)</strong> means: add up the numbers in B2, B3, B4 and B5. The part B2:B5 is a group of cells. You will learn more about it in lesson 3.</p>"
                     "<p>The formula still starts with <strong>=</strong>, like every formula.</p>",
             "terms": [term("Argument")],
             "image": img("parts-of-a-function", "The function =SUM(B2:B5) split into parts: the equals sign, the name SUM, an opening bracket, the argument B2:B5 that says what it works on, and a closing bracket"),
             "excel": AUTOCOMPLETE,
             "cheat": [{"code": "=SUM(B2:B5)", "say": "Add up the numbers in B2, B3, B4 and B5"}, {"code": "SUM", "say": "A function name, then brackets"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B6 holds =SUM(B2:B5). What does B6 show?",
             "sheet": {"cells": {"A1": "Item", "B1": "Number", "A2": "Red", "B2": "5", "A3": "Blue", "B3": "3", "A4": "Green", "B4": "4", "A5": "Yellow", "B5": "8", "A6": "Total", "B6": "=SUM(B2:B5)"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "target": ["B6"]},
             "options": ["20", "12", "15", "8"],
             "answer": 0, "explain": "SUM adds all four cells: 5 + 3 + 4 + 8 = 20."},
            {"type": "fill", "ask": "Complete the sentences about functions.",
             "code": ["A function has a [[name]], such as SUM.", "What it works on goes in [[brackets]]."],
             "extra": ["colours", "cells"],
             "explain": "A function has a name, such as SUM, and what it works on goes inside brackets."},
            {"type": "code", "title": "Find the mistake: no equals sign",
             "html": "<p>B6 should show the total, <strong>10</strong>, but it shows the words SUM(B2:B5). A function is part of a formula, so it needs the equals sign too.</p><p>Type it again, then click <strong>Submit</strong>.</p>",
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Paper", "B4": "3", "A5": "Glue", "B5": "4", "A6": "Total", "B6": "SUM(B2:B5)"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "open": ["B6"], "target": ["B6"]},
             "hint": "Click B6, type =SUM(B2:B5) and press Enter.",
             "checks": [val("B6", 10, formula=True, label="B6 holds a formula and shows 10", fail="B6 should hold a formula that shows 10. It shows {got}."), fn("B6", "SUM")],
             "solution": ["B6: =SUM(B2:B5)"]},
            {"type": "code", "title": "Your turn: your first function",
             "html": "<p>Pocket money for three weeks is in <strong>B2</strong> to <strong>B4</strong>. In <strong>B5</strong>, add it up with the SUM function.</p>",
             "sheet": {"cells": {"A1": "Pocket money", "A2": "Week 1", "B2": "5", "A3": "Week 2", "B3": "8", "A4": "Week 3", "B4": "7", "A5": "Total"},
                       "cols": 3, "rows": 5, "bold": ["A1", "A5"], "open": ["B5"], "target": ["B5"], "widths": {"A": 100}},
             "hint": "Click B5, type =SUM(B2:B4) and press Enter.",
             "checks": [fn("B5", "SUM"), refs("B5", 1), val("B5", 20, formula=True, label="B5 shows 20")],
             "solution": ["B5: =SUM(B2:B4)"]},
        ]})

    # ---------- Lesson 2: SUM and AutoSum ----------
    cakes = {"A1": "Day", "B1": "Cakes", "A2": "Mon", "B2": "12", "A3": "Tue", "B3": "9", "A4": "Wed", "B4": "15", "A5": "Thu", "B5": "11", "A6": "Total"}
    out.append({
        "id": "sum-and-autosum", "title": "SUM and AutoSum",
        "summary": "Add up a list of numbers with SUM, let the AutoSum button type it for you, and fix a spelling mistake in a function name.",
        "steps": [
            {"type": "learn", "title": "SUM adds up a group",
             "html": "<p>The function <strong>SUM</strong> adds up all the numbers you point it to.</p><!--term-->"
                     "<p>A bake sale sold cakes on four days. The numbers are in <strong>B2</strong> to <strong>B5</strong>. Click <strong>B6</strong> and type <strong>=SUM(B2:B5)</strong> to find the total.</p>",
             "terms": [term("SUM")],
             "image": img("sum-a-range", "A column of cake sales in B2 to B5 is outlined in blue. The formula =SUM(B2:B5) in B6 adds them up: 12 plus 9 plus 15 plus 11 makes 47"),
             "sheet": {"cells": cakes, "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "open": ["B6"], "target": ["B6"]},
             "after": "<p>Click B6 again to see the formula in the formula bar. Change a number, such as the 9, and the total changes by itself.</p>",
             "cheat": [{"code": "=SUM(B2:B5)", "say": "Add up B2, B3, B4 and B5"}]},
            {"type": "quiz", "ask": "What does =SUM(B2:B5) do?",
             "options": ["Adds up the numbers in B2, B3, B4 and B5", "Adds only B2 and B5", "Multiplies B2 by B5", "Counts the cells from B2 to B5"],
             "answer": 0, "explain": "SUM adds up every number in the group of cells B2 to B5."},
            {"type": "learn", "title": "AutoSum types SUM for you",
             "html": "<p>You do not have to type SUM. The <strong>AutoSum</strong> button types it for you.</p><!--term-->"
                     "<ol><li>Click the empty cell under the numbers.</li><li>Click <strong>AutoSum</strong>. Its picture is the Greek letter sigma, <strong>\u03a3</strong>.</li>"
                     "<li>Excel writes the formula and draws a moving dotted line round the cells it will add. Check that it is the right ones.</li><li>Press <kbd>Enter</kbd>.</li></ol>"
                     "<p>This page has no ribbon, so type the formula yourself here. You will use the button in Excel at the end of the section.</p>",
             "terms": [term("AutoSum")],
             "image": img("autosum-steps", "The Home tab of the ribbon with the AutoSum button, then a column of numbers with a dotted line round them and =SUM(B1:B4) in the cell below. Click the cell under the numbers, click AutoSum, check the dotted line and press Enter. The shortcut is Alt plus equals"),
             "excel": AUTOSUM,
             "sheet": {"cells": {"A1": "Day", "B1": "Tickets", "A2": "Mon", "B2": "6", "A3": "Tue", "B3": "4", "A4": "Wed", "B4": "9", "A5": "Thu", "B5": "5", "A6": "Total"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "open": ["B6"], "target": ["B6"]},
             "after": "<p>AutoSum also works along a row. Click the cell to the right of the numbers.</p>",
             "cheat": [{"code": "Alt + =", "say": "AutoSum: type SUM for you (Windows)"}]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B6 holds =SUM(B2:B5) and B4 is empty. What does B6 show?",
             "sheet": {"cells": {"A1": "Item", "B1": "Number", "A2": "Red", "B2": "4", "A3": "Blue", "B3": "6", "A4": "Green", "A5": "Yellow", "B5": "5", "A6": "Total", "B6": "=SUM(B2:B5)"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "target": ["B6"]},
             "options": ["15", "10", "20", "5"],
             "answer": 0, "explain": "SUM adds the numbers and leaves the empty cell out: 4 + 6 + 5 = 15."},
            {"type": "learn", "title": "When Excel does not know the name",
             "html": "<p>Excel only knows the real names of its functions. If you spell the name wrongly, Excel does not know what you mean. It shows <strong>#NAME?</strong>.</p><!--term-->"
                     "<p>The formula below has one letter too many: <strong>SUMM</strong>, not SUM. Click B6 and read it. The fix is to type the name correctly.</p>",
             "terms": [term("#NAME?")],
             "image": img("name-error", "Two formulas side by side. =SUMM(B2:B5) has one M too many, so Excel shows #NAME?. =SUM(B2:B5) has the right name and shows the total, 47"),
             "excel": AUTOCOMPLETE,
             "sheet": {"cells": {**cakes, "B6": "=SUMM(B2:B5)"}, "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "lock_all": True},
             "after": "<p>Like #DIV/0! and #VALUE!, an error is Excel telling you where to look.</p>",
             "cheat": [{"code": "#NAME?", "say": "Excel does not know the name you typed"}],
             "remember": REM[2]},
            {"type": "fill", "ask": "Complete the sentences about SUM.",
             "code": ["[[SUM]] adds up numbers.", "[[AutoSum]] types SUM for you.", "A wrong name shows [[#NAME?]]."],
             "extra": ["#VALUE!", "AVERAGE"],
             "explain": "SUM adds up numbers, AutoSum types SUM for you, and a wrong function name shows #NAME?."},
            {"type": "code", "title": "Find the mistake: #NAME?",
             "html": "<p>B6 shows <strong>#NAME?</strong> instead of the total, <strong>47</strong>. The function name is spelled wrongly.</p><p>Type the formula again with the right name.</p>",
             "sheet": {"cells": {**cakes, "B6": "=SUMM(B2:B5)"}, "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "open": ["B6"], "target": ["B6"]},
             "hint": "Click B6, type =SUM(B2:B5) and press Enter.",
             "checks": [fn("B6", "SUM"), val("B6", 47, formula=True, label="B6 shows 47")],
             "solution": ["B6: =SUM(B2:B5)"]},
            {"type": "code", "title": "Your turn: two totals",
             "html": "<p>The boys and the girls each scored points in three games. In <strong>B5</strong>, add up the boys' points. In <strong>C5</strong>, add up the girls' points. Use SUM.</p>",
             "sheet": {"cells": {"A1": "Game", "B1": "Boys", "C1": "Girls", "A2": "1", "B2": "8", "C2": "9", "A3": "2", "B3": "6", "C3": "5", "A4": "3", "B4": "7", "C4": "8", "A5": "Total"},
                       "cols": 3, "rows": 5, "bold": ["A1", "B1", "C1", "A5"], "open": ["B5", "C5"], "target": ["B5", "C5"], "widths": {"A": 70}},
             "hint": "B5 is =SUM(B2:B4) and C5 is =SUM(C2:C4).",
             "checks": [fn("B5", "SUM"), val("B5", 21, formula=True, label="B5 shows 21"), fn("C5", "SUM"), val("C5", 22, formula=True, label="C5 shows 22")],
             "solution": ["B5: =SUM(B2:B4)", "C5: =SUM(C2:C4)"]},
        ]})

    # ---------- Lesson 3: Ranges ----------
    out.append({
        "id": "ranges", "title": "Ranges Like B2:B8",
        "summary": "Learn to write a range such as B2:B8 or B2:D2, and make sure it covers every number you want.",
        "steps": [
            {"type": "learn", "title": "A group of cells",
             "html": "<p>In =SUM(B2:B5), the part <strong>B2:B5</strong> is a <strong>range</strong>. A range is a group of cells next to each other.</p><!--term-->"
                     "<p>You write it as the first cell, a colon, and the last cell. The colon means \u201cto\u201d. So <strong>B2:B5</strong> means B2 to B5: B2, B3, B4 and B5.</p>"
                     "<p>A range can go down a column or along a row. <strong>B2:D2</strong> is three cells along row 2: B2, C2 and D2.</p>",
             "terms": [term("Range")],
             "image": img("ranges", "Two ranges. B2:B5 is shaded down column B and covers B2, B3, B4 and B5. B2:D2 is shaded along row 2 and covers B2, C2 and D2. A range is written as the first cell, a colon, then the last cell"),
             "excel": DRAG,
             "sheet": {"cells": {"A1": "Day", "B1": "Mon", "C1": "Tue", "D1": "Wed", "E1": "Total", "A2": "Steps", "B2": "6", "C2": "8", "D2": "7", "E2": "=SUM(B2:D2)",
                                 "A3": "Minutes", "B3": "20", "C3": "30", "D3": "25", "E3": "=SUM(B3:D3)"},
                       "cols": 5, "rows": 3, "bold": ["A1", "B1", "C1", "D1", "E1"], "lock_all": True, "widths": {"A": 80, "B": 56, "C": 56, "D": 56, "E": 64}},
             "after": "<p>Click E2 and E3. Each total adds a range along a row.</p>",
             "cheat": [{"code": "B2:B5", "say": "A range: the cells from B2 down to B5"}, {"code": "B2:D2", "say": "A range along a row: B2, C2 and D2"}]},
            {"type": "quiz", "ask": "Which cells does the range B2:B5 include?",
             "options": ["B2, B3, B4 and B5", "B2 and B5 only", "B2, C2, D2 and E2", "Only B5"],
             "answer": 0, "explain": "A range includes the first cell, the last cell and every cell between them. B2:B5 is B2, B3, B4 and B5."},
            {"type": "learn", "title": "Cover every number",
             "html": "<p>A range must cover <strong>all</strong> the numbers you want. If it stops too soon, the answer leaves a number out.</p>"
                     "<p>The costs are in B2 to B5. The first formula stops at B4, so it misses the glue. The second covers the whole list. Try changing the glue in B5 and see which total follows it.</p>",
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Paper", "B4": "3", "A5": "Glue", "B5": "4",
                                 "A6": "Too short", "B6": "=SUM(B2:B4)", "A7": "Whole list", "B7": "=SUM(B2:B5)"},
                       "cols": 3, "rows": 7, "bold": ["A1", "B1"], "open": ["B5"], "target": ["B6", "B7"], "widths": {"A": 90}},
             "after": "<p>To count how many cells a range has, count the rows (or columns) it covers. B2:B8 covers rows 2, 3, 4, 5, 6, 7 and 8. That is 7 cells.</p>",
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "The numbers are in B2 to B5, but B6 holds =SUM(B2:B4). What does B6 show?",
             "sheet": {"cells": {"A1": "Item", "B1": "Number", "A2": "Red", "B2": "4", "A3": "Blue", "B3": "6", "A4": "Green", "B4": "5", "A5": "Yellow", "B5": "3", "A6": "Total", "B6": "=SUM(B2:B4)"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "target": ["B6"]},
             "options": ["15", "18", "3", "12"],
             "answer": 0, "explain": "The range B2:B4 stops before B5, so the 3 is left out: 4 + 6 + 5 = 15. The whole list would give 18."},
            {"type": "fill", "ask": "Complete the sentences about ranges.",
             "code": ["A range joins the first cell and the last cell with a [[colon]].", "B2:B8 is a range of [[7]] cells."],
             "extra": ["comma", "8"],
             "explain": "A range uses a colon between the first and last cell. B2:B8 covers rows 2 to 8, which is 7 cells."},
            {"type": "code", "title": "Find the mistake: the range stops too soon",
             "html": "<p>B6 should show the total of all four days, <strong>27</strong>. But the range leaves out Thursday.</p><p>Fix the range so that it covers every day.</p>",
             "sheet": {"cells": {"A1": "Day", "B1": "Goals", "A2": "Mon", "B2": "5", "A3": "Tue", "B3": "7", "A4": "Wed", "B4": "6", "A5": "Thu", "B5": "9", "A6": "Total", "B6": "=SUM(B2:B4)"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "open": ["B6"], "target": ["B6"]},
             "hint": "Change the range to B2:B5.",
             "checks": [fn("B6", "SUM"), val("B6", 27, formula=True, label="B6 shows 27")],
             "solution": ["B6: =SUM(B2:B5)"]},
            {"type": "code", "title": "Your turn: a range along a row",
             "html": "<p>Each row shows the goals and saves in three matches. In <strong>E2</strong> and <strong>E3</strong>, add up each row. The range goes along the row this time.</p>",
             "sheet": {"cells": {"B1": "M1", "C1": "M2", "D1": "M3", "E1": "Total", "A2": "Goals", "B2": "2", "C2": "0", "D2": "3", "A3": "Saves", "B3": "4", "C3": "5", "D3": "3"},
                       "cols": 5, "rows": 3, "bold": ["B1", "C1", "D1", "E1"], "open": ["E2", "E3"], "target": ["E2", "E3"], "widths": {"A": 64, "B": 52, "C": 52, "D": 52, "E": 60}},
             "hint": "E2 is =SUM(B2:D2) and E3 is =SUM(B3:D3).",
             "checks": [fn("E2", "SUM"), val("E2", 5, formula=True, label="E2 shows 5"), fn("E3", "SUM"), val("E3", 12, formula=True, label="E3 shows 12")],
             "solution": ["E2: =SUM(B2:D2)", "E3: =SUM(B3:D3)"]},
        ]})

    # ---------- Lesson 4: AVERAGE ----------
    scores = {"A1": "Test", "B1": "Score", "A2": "Test 1", "B2": "8", "A3": "Test 2", "B3": "6", "A4": "Test 3", "B4": "9", "A5": "Test 4", "B5": "5"}
    out.append({
        "id": "average", "title": "AVERAGE",
        "summary": "Find the average of a list of numbers with AVERAGE, and see how it treats empty cells.",
        "steps": [
            {"type": "learn", "title": "The typical number",
             "html": "<p>The <strong>average</strong> tells you what is typical in a group of numbers. You add up the numbers and divide by how many there are.</p><!--term-->"
                     "<p>The scores 8, 6, 9 and 5 add up to 28. Then 28 \u00f7 4 = 7. Excel does it all in one go with the function <strong>AVERAGE</strong>.</p>"
                     "<p>Click B6 and B7. They are two ways to get the same answer.</p>",
             "terms": [term("Average")],
             "image": img("average", "Four bars for the scores 8, 6, 9 and 5 with a dashed line across at 7, the average. =AVERAGE(B2:B5) adds the scores to make 28 and divides by 4 to get 7"),
             "sheet": {"cells": {**scores, "A6": "Average", "B6": "=AVERAGE(B2:B5)", "A7": "Long way", "B7": "=SUM(B2:B5)/4"},
                       "cols": 3, "rows": 7, "bold": ["A1", "B1", "A6", "B6"], "lock_all": True, "widths": {"A": 80}},
             "after": "<p>AVERAGE finds how many numbers there are by itself. That is why it is better than typing the 4.</p>",
             "cheat": [{"code": "=AVERAGE(B2:B5)", "say": "The average of B2, B3, B4 and B5"}]},
            {"type": "quiz", "ask": "Which formula finds the average of the numbers in B2 to B5?",
             "options": ["=AVERAGE(B2:B5)", "=SUM(B2:B5)", "=AVERAGE(B2)", "=MIDDLE(B2:B5)"],
             "answer": 0, "explain": "AVERAGE with the range B2:B5 adds the numbers and divides by how many there are. SUM only adds them up."},
            {"type": "learn", "title": "Empty cells are skipped",
             "html": "<p>AVERAGE uses only the cells that hold numbers. It <strong>skips</strong> empty cells and words. It does not treat an empty cell as 0.</p>"
                     "<p>But a typed <strong>0</strong> is a number, so AVERAGE counts it. Compare the two columns. Both lists are the same, except that one has an empty cell and the other has a 0.</p>"
                     "<p>So leave a cell empty if a score is missing. Type 0 only when the score really was 0.</p>"
                     "<p>If there are no numbers at all, there is nothing to divide, so AVERAGE shows <strong>#DIV/0!</strong>.</p>",
             "excel": AVG_BOX,
             "sheet": {"cells": {"A1": "Test", "B1": "Empty", "C1": "Zero", "A2": "Test 1", "B2": "8", "C2": "8", "A3": "Test 2", "B3": "6", "C3": "6", "A4": "Test 3", "C4": "0", "A5": "Test 4", "B5": "10", "C5": "10",
                                 "A6": "Average", "B6": "=AVERAGE(B2:B5)", "C6": "=AVERAGE(C2:C5)"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "C1", "A6", "B6", "C6"], "open": ["B4", "C4"], "target": ["B6", "C6"], "widths": {"A": 80, "B": 80, "C": 80}},
             "after": "<p>Try typing a number in B4 to see the average change.</p>",
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B6 holds =AVERAGE(B2:B5) and B4 is empty. What does B6 show?",
             "sheet": {"cells": {"A1": "Test", "B1": "Score", "A2": "Test 1", "B2": "12", "A3": "Test 2", "B3": "8", "A4": "Test 3", "A5": "Test 4", "B5": "10", "A6": "Average", "B6": "=AVERAGE(B2:B5)"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "target": ["B6"], "widths": {"A": 80}},
             "options": ["10", "7.5", "30", "12"],
             "answer": 0, "explain": "AVERAGE skips the empty cell, so it uses three numbers: 12 + 8 + 10 = 30, and 30 \u00f7 3 = 10. It does not divide by 4."},
            {"type": "fill", "ask": "Complete the sentences about AVERAGE.",
             "code": ["AVERAGE adds the numbers and [[divides]] by how many there are.", "It skips [[empty]] cells."],
             "extra": ["multiplies", "zero"],
             "explain": "AVERAGE adds the numbers and divides by how many there are. It skips empty cells."},
            {"type": "code", "title": "Find the mistake: no brackets",
             "html": "<p>B6 should show the average temperature, <strong>12</strong>. But it shows 39, because the division is done first.</p>"
                     "<p>Replace the formula with the AVERAGE function. It does the adding and dividing for you.</p>",
             "sheet": {"cells": {"A1": "Day", "B1": "Temp", "A2": "Mon", "B2": "12", "A3": "Tue", "B3": "14", "A4": "Wed", "B4": "10", "A5": "Thu", "B5": "12", "A6": "Average", "B6": "=B2+B3+B4+B5/4"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "open": ["B6"], "target": ["B6"]},
             "hint": "Click B6, type =AVERAGE(B2:B5) and press Enter.",
             "checks": [fn("B6", "AVERAGE"), val("B6", 12, formula=True, label="B6 shows 12")],
             "solution": ["B6: =AVERAGE(B2:B5)"]},
            {"type": "code", "title": "Your turn: the average height",
             "html": "<p>Four children measured their heights in centimetres. In <strong>B6</strong>, work out the average height.</p>",
             "sheet": {"cells": {"A1": "Child", "B1": "Height", "A2": "Ali", "B2": "140", "A3": "Bea", "B3": "152", "A4": "Cai", "B4": "148", "A5": "Dee", "B5": "156", "A6": "Average"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A6"], "open": ["B6"], "target": ["B6"]},
             "hint": "Click B6, type =AVERAGE(B2:B5) and press Enter.",
             "checks": [fn("B6", "AVERAGE"), val("B6", 149, formula=True, label="B6 shows 149")],
             "solution": ["B6: =AVERAGE(B2:B5)"]},
        ]})

    # ---------- Lesson 5: MIN and MAX ----------
    out.append({
        "id": "min-and-max", "title": "MIN and MAX",
        "summary": "Find the smallest and the biggest number in a list with MIN and MAX.",
        "steps": [
            {"type": "learn", "title": "The smallest and the biggest",
             "html": "<p>Sometimes you want the smallest number or the biggest one. <strong>MIN</strong> finds the smallest. That is the <strong>minimum</strong>.</p><!--term-->"
                     "<p><strong>MAX</strong> finds the biggest. That is the <strong>maximum</strong>.</p><!--term-->"
                     "<p>The points scored by five players are in B2 to B6. Click B7 and B8 to see the formulas.</p>",
             "terms": [term("Minimum"), term("Maximum")],
             "image": img("min-and-max", "A list of five numbers in B2 to B6: 12, 9, 15, 7 and 11. The biggest, 15, is marked green and =MAX(B2:B6) shows it. The smallest, 7, is marked amber and =MIN(B2:B6) shows it"),
             "excel": MINMAX_BOX,
             "sheet": {"cells": {**PLAYERS, "A7": "Highest", "B7": "=MAX(B2:B6)", "A8": "Lowest", "B8": "=MIN(B2:B6)"},
                       "cols": 3, "rows": 8, "bold": ["A1", "B1", "A7", "B7", "A8", "B8"], "lock_all": True},
             "after": "<p>MAX shows 15 and MIN shows 7. You do not have to look through the list yourself.</p>",
             "cheat": [{"code": "=MAX(B2:B6)", "say": "The biggest number in B2 to B6"}, {"code": "=MIN(B2:B6)", "say": "The smallest number in B2 to B6"}]},
            {"type": "quiz", "ask": "Which function finds the biggest number in B2 to B6?",
             "options": ["MAX", "MIN", "SUM", "COUNT"],
             "answer": 0, "explain": "MAX finds the biggest number. MIN finds the smallest."},
            {"type": "learn", "title": "Pick the right one",
             "html": "<p>Use <strong>MAX</strong> for the highest score, the tallest child or the dearest item. Use <strong>MIN</strong> for the lowest score, the shortest child or the cheapest item.</p>"
                     "<p>Like AVERAGE, MIN and MAX skip empty cells and words.</p>"
                     "<p>Try it: change a price and watch the cheapest and the dearest.</p>",
             "sheet": {"cells": {"A1": "Item", "B1": "Price", "A2": "Pen", "B2": "3", "A3": "Book", "B3": "9", "A4": "Bag", "B4": "15", "A5": "Cap", "B5": "6", "A6": "Cheapest", "B6": "=MIN(B2:B5)", "A7": "Dearest", "B7": "=MAX(B2:B5)"},
                       "cols": 3, "rows": 7, "bold": ["A1", "B1", "A6", "B6", "A7", "B7"], "open": ["B2", "B3", "B4", "B5"], "target": ["B6", "B7"]},
             "after": "<p>If you change the pen to 20, the cheapest becomes the cap and the dearest becomes the pen.</p>",
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B7 holds =MAX(B2:B5). If you change the book price in B3 from 9 to 20, what will B7 show?",
             "sheet": {"cells": {"A1": "Item", "B1": "Price", "A2": "Pen", "B2": "3", "A3": "Book", "B3": "9", "A4": "Bag", "B4": "15", "A5": "Cap", "B5": "6", "A7": "Dearest", "B7": "=MAX(B2:B5)"},
                       "cols": 3, "rows": 7, "bold": ["A1", "B1", "A7"], "target": ["B7"]},
             "options": ["20", "15", "9", "3"],
             "answer": 0, "explain": "With the book at 20, the biggest price is 20, so MAX shows 20."},
            {"type": "fill", "ask": "Complete the sentences about MIN and MAX.",
             "code": ["Use [[MAX]] for the biggest number.", "Use [[MIN]] for the smallest number."],
             "extra": ["SUM", "AVERAGE"],
             "explain": "MAX finds the biggest number and MIN finds the smallest."},
            {"type": "code", "title": "Find the mistake: the wrong function",
             "html": "<p>B7 should show the <strong>lowest</strong> score, <strong>7</strong>. But it shows 15, the highest.</p><p>Change the function.</p>",
             "sheet": {"cells": {**PLAYERS, "A7": "Lowest score", "B7": "=MAX(B2:B6)"}, "cols": 3, "rows": 7, "bold": ["A1", "B1", "A7", "B7"], "open": ["B7"], "target": ["B7"], "widths": {"A": 100}},
             "hint": "Click B7, type =MIN(B2:B6) and press Enter.",
             "checks": [fn("B7", "MIN"), val("B7", 7, formula=True, label="B7 shows 7")],
             "solution": ["B7: =MIN(B2:B6)"]},
            {"type": "code", "title": "Your turn: the fastest and the slowest",
             "html": "<p>Four runners' times in seconds are in B2 to B5. The fastest time is the smallest number. In <strong>B6</strong>, find the fastest time. In <strong>B7</strong>, find the slowest.</p>",
             "sheet": {"cells": {"A1": "Runner", "B1": "Seconds", "A2": "Ali", "B2": "14", "A3": "Bea", "B3": "12", "A4": "Cai", "B4": "15", "A5": "Dee", "B5": "13", "A6": "Fastest", "A7": "Slowest"},
                       "cols": 3, "rows": 7, "bold": ["A1", "B1", "A6", "A7"], "open": ["B6", "B7"], "target": ["B6", "B7"], "widths": {"A": 80}},
             "hint": "Fastest is the smallest time: =MIN(B2:B5). Slowest is =MAX(B2:B5).",
             "checks": [fn("B6", "MIN"), val("B6", 12, formula=True, label="B6 shows 12"), fn("B7", "MAX"), val("B7", 15, formula=True, label="B7 shows 15")],
             "solution": ["B6: =MIN(B2:B5)", "B7: =MAX(B2:B5)"]},
        ]})

    # ---------- Lesson 6: COUNT and COUNTA ----------
    roll = {"A1": "Name", "B1": "Score", "A2": "Ana", "B2": "12", "A3": "Ben", "B3": "absent", "A4": "Cara", "B4": "15", "A5": "Dev"}
    out.append({
        "id": "count-and-counta", "title": "COUNT and COUNTA",
        "summary": "Count how many cells hold numbers with COUNT, and how many are not empty with COUNTA.",
        "steps": [
            {"type": "learn", "title": "How many?",
             "html": "<p>Sometimes you want to know <strong>how many</strong>, not how much. <strong>COUNT</strong> counts the cells that hold numbers.</p><!--term-->"
                     "<p><strong>COUNTA</strong> counts every cell that has something in it: a number, a word, anything. It only skips cells that are empty.</p><!--term-->"
                     "<p>Four pupils were given a score. Ben was away, so his cell says \u201cabsent\u201d. Dev has no score yet. Click B7, B8 and B9 to see what each function counts.</p>",
             "terms": [term("COUNT"), term("COUNTA")],
             "image": img("count-and-counta", "A list of four cells in B2 to B5: the number 12, the word absent, the number 15 and an empty cell. =COUNT(B2:B5) counts only the two numbers and shows 2. =COUNTA(B2:B5) counts every cell that is not empty and shows 3"),
             "excel": COUNT_BOX,
             "sheet": {"cells": {**roll, "A7": "Scores", "B7": "=COUNT(B2:B5)", "A8": "Not empty", "B8": "=COUNTA(B2:B5)", "A9": "Names", "B9": "=COUNTA(A2:A5)"},
                       "cols": 3, "rows": 9, "bold": ["A1", "B1", "A7", "A8", "A9"], "lock_all": True, "widths": {"A": 90}},
             "after": "<p>COUNT shows 2: only 12 and 15 are numbers. COUNTA shows 3 for the scores: 12, absent and 15. For the names it shows 4.</p>",
             "cheat": [{"code": "=COUNT(B2:B5)", "say": "How many cells hold numbers"}, {"code": "=COUNTA(A2:A5)", "say": "How many cells are not empty"}]},
            {"type": "quiz", "ask": "Which function counts the cells that are not empty?",
             "options": ["COUNTA", "COUNT", "SUM", "AVERAGE"],
             "answer": 0, "explain": "COUNTA counts every cell that has something in it. COUNT counts only the cells that hold numbers."},
            {"type": "learn", "title": "Which one to use?",
             "html": "<p>Use <strong>COUNT</strong> to find out how many scores, prices or other numbers you have. Use <strong>COUNTA</strong> to find out how many names or other words.</p>"
                     "<p>Try it: type a number in B3 or B5 and watch the counts go up.</p>",
             "sheet": {"cells": {**roll, "A7": "Scores", "B7": "=COUNT(B2:B5)", "A8": "Not empty", "B8": "=COUNTA(B2:B5)"},
                       "cols": 3, "rows": 8, "bold": ["A1", "B1", "A7", "A8"], "open": ["B3", "B5"], "target": ["B7", "B8"], "widths": {"A": 90}},
             "after": "<p>When you type 10 in B5, both counts go up by one. When you replace the word absent with a number, COUNT goes up but COUNTA stays the same.</p>",
             "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B7 holds =COUNT(B2:B6). B3 says n/a and B5 is empty. What does B7 show?",
             "sheet": {"cells": {"A1": "Item", "B1": "Number", "A2": "Red", "B2": "4", "A3": "Blue", "B3": "n/a", "A4": "Green", "B4": "6", "A5": "Pink", "A6": "Gold", "B6": "8", "A7": "Count", "B7": "=COUNT(B2:B6)"},
                       "cols": 3, "rows": 7, "bold": ["A1", "B1", "A7"], "target": ["B7"]},
             "options": ["3", "5", "4", "2"],
             "answer": 0, "explain": "COUNT counts only the cells that hold numbers: the 4, the 6 and the 8. The word n/a and the empty cell are not counted."},
            {"type": "fill", "ask": "Complete the sentences about counting.",
             "code": ["COUNT counts cells that hold [[numbers]].", "COUNTA counts cells that are not [[empty]]."],
             "extra": ["words", "full"],
             "explain": "COUNT counts the cells that hold numbers. COUNTA counts the cells that are not empty."},
            {"type": "code", "title": "Find the mistake: counting names",
             "html": "<p>B7 should show how many pupils are on the list, <strong>4</strong>. But it shows 0, because the names are words and COUNT only counts numbers.</p><p>Use the function that counts words too.</p>",
             "sheet": {"cells": {"A1": "Name", "A2": "Ana", "A3": "Ben", "A4": "Cara", "A5": "Dev", "A7": "Pupils", "B7": "=COUNT(A2:A5)"},
                       "cols": 3, "rows": 7, "bold": ["A1", "A7"], "open": ["B7"], "target": ["B7"]},
             "hint": "Click B7, type =COUNTA(A2:A5) and press Enter.",
             "checks": [fn("B7", "COUNTA"), val("B7", 4, formula=True, label="B7 shows 4")],
             "solution": ["B7: =COUNTA(A2:A5)"]},
            {"type": "code", "title": "Your turn: scores and names",
             "html": "<p>Five pupils took a quiz. Ben was away (absent) and Eva has no score yet. In <strong>B8</strong>, count how many pupils have a score. In <strong>B9</strong>, count how many names are on the list.</p>",
             "sheet": {"cells": {"A1": "Name", "B1": "Score", "A2": "Ana", "B2": "8", "A3": "Ben", "B3": "absent", "A4": "Cara", "B4": "10", "A5": "Dev", "B5": "9", "A6": "Eva", "A8": "Scores", "A9": "Names"},
                       "cols": 3, "rows": 9, "bold": ["A1", "B1", "A8", "A9"], "open": ["B8", "B9"], "target": ["B8", "B9"]},
             "hint": "B8 is =COUNT(B2:B6). B9 is =COUNTA(A2:A6).",
             "checks": [fn("B8", "COUNT"), val("B8", 3, formula=True, label="B8 shows 3"), fn("B9", "COUNTA"), val("B9", 5, formula=True, label="B9 shows 5")],
             "solution": ["B8: =COUNT(B2:B6)", "B9: =COUNTA(A2:A6)"]},
        ]})

    # ---------- Lesson 7: Quiz and project ----------
    sports = {"A1": "Name", "B1": "Points", "A2": "Ana", "B2": "12", "A3": "Ben", "B3": "9", "A4": "Cara", "B4": "15", "A5": "Dev", "B5": "7", "A6": "Eva", "B6": "12",
              "A7": "Total points", "A8": "Average", "A9": "Highest", "A10": "Lowest", "A11": "Pupils scored"}
    out.append({
        "id": "section-3-quiz-and-project", "title": "Quiz and Project: Sports Day Results",
        "summary": "Check what you learned in Section 3, then work out sports day results with functions, first here on the page and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 3 in a nutshell",
             "html": "<ul><li>A <strong>function</strong> is a ready-made formula with a name, such as <strong>=SUM(B2:B5)</strong>.</li>"
                     "<li>The part in brackets is the <strong>argument</strong>. It is often a <strong>range</strong> such as B2:B5.</li>"
                     "<li><strong>SUM</strong> adds. <strong>AutoSum</strong> types it for you. A wrong name shows <strong>#NAME?</strong>.</li>"
                     "<li><strong>AVERAGE</strong> adds and divides by how many numbers there are. It skips empty cells.</li>"
                     "<li><strong>MIN</strong> finds the smallest number and <strong>MAX</strong> the biggest.</li>"
                     "<li><strong>COUNT</strong> counts numbers. <strong>COUNTA</strong> counts every cell that is not empty.</li></ul>"
                     "<p>Answer the questions below, then build the project.</p>"},
            {"type": "quiz", "ask": "Which formula adds up the numbers in B2 to B8?",
             "options": ["=SUM(B2:B8)", "=SUM B2:B8", "SUM(B2:B8)", "=ADD(B2:B8)"],
             "answer": 0, "explain": "A function needs the equals sign, the right name, and the range inside brackets. SUM adds, and there is no function called ADD."},
            {"type": "quiz", "ask": "Which cells does the range C3:C7 include?",
             "options": ["C3, C4, C5, C6 and C7", "Only C3 and C7", "C3, D3, E3, F3 and G3", "Only C7"],
             "answer": 0, "explain": "A range includes the first cell, the last cell and every cell between them. C3:C7 goes down column C from row 3 to row 7."},
            {"type": "quiz", "ask": "A1, A2 and A3 hold 4, 6 and 8, and A4 is empty. What does =AVERAGE(A1:A4) show?",
             "options": ["6", "4.5", "18", "3"],
             "answer": 0, "explain": "AVERAGE skips the empty cell. It uses three numbers: 4 + 6 + 8 = 18, and 18 \u00f7 3 = 6."},
            {"type": "quiz", "ask": "Which function finds the smallest number in a list?",
             "options": ["MIN", "MAX", "COUNT", "SUM"],
             "answer": 0, "explain": "MIN finds the smallest number. MAX finds the biggest."},
            {"type": "quiz", "ask": "A list holds three numbers and two words. What does COUNT show for the whole list?",
             "options": ["3", "5", "2", "0"],
             "answer": 0, "explain": "COUNT counts only the cells that hold numbers, so it shows 3. COUNTA would show 5."},
            {"type": "quiz", "ask": "A list holds three numbers and two words. What does COUNTA show for the whole list?",
             "options": ["5", "3", "2", "0"],
             "answer": 0, "explain": "COUNTA counts every cell that is not empty: three numbers and two words make 5."},
            {"type": "quiz", "ask": "You type =SUMM(B2:B5) and the cell shows #NAME?. What should you do?",
             "options": ["Correct the spelling of the function name", "Make the column wider", "Type a number in each empty cell", "Put brackets round the range"],
             "answer": 0, "explain": "#NAME? means Excel does not know the name you typed. Spell the function name correctly: SUM."},
            {"type": "quiz", "ask": "AVERAGE treats an empty cell as 0.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. AVERAGE skips empty cells. Only a typed 0 is counted as a number."},
            {"type": "fill", "ask": "Complete the sentences about functions.",
             "code": ["A function starts with [[=]], like every formula.", "The part in brackets is the [[argument]]."],
             "extra": ["name", "result"],
             "explain": "A function starts with =, and the part in brackets is the argument."},
            {"type": "fill", "ask": "Complete the sentences about counting.",
             "code": ["[[COUNT]] counts cells that hold numbers.", "[[COUNTA]] counts cells that are not empty."],
             "extra": ["SUM", "MAX"],
             "explain": "COUNT counts numbers. COUNTA counts every cell that is not empty."},
            {"type": "code", "project": True, "title": "Project: Sports day results",
             "html": "<p>Five pupils scored points on sports day. The points are typed in for you. Type five formulas that use functions and the range <strong>B2:B6</strong>:</p>"
                     "<ul><li><strong>B7</strong>, total points: use SUM.</li><li><strong>B8</strong>, average: use AVERAGE.</li>"
                     "<li><strong>B9</strong>, highest: use MAX.</li><li><strong>B10</strong>, lowest: use MIN.</li><li><strong>B11</strong>, how many pupils scored: use COUNT.</li></ul>"
                     "<p>You should see <strong>55</strong>, <strong>11</strong>, <strong>15</strong>, <strong>7</strong> and <strong>5</strong>.</p>"
                     "<p>Then ask \u201cwhat if?\u201d: change Dev's points in B5 to <strong>17</strong>. The total becomes 65, the average 13, the highest 17 and the lowest 9. Then put it back to 7 before you submit.</p>",
             "sheet": {"cells": sports, "cols": 3, "rows": 11, "bold": ["A1", "B1", "A7", "A8", "A9", "A10", "A11"], "open": ["B5", "B7", "B8", "B9", "B10", "B11"], "target": ["B7", "B8", "B9", "B10", "B11"], "widths": {"A": 110}},
             "hint": "B7 is =SUM(B2:B6), B8 is =AVERAGE(B2:B6), B9 is =MAX(B2:B6), B10 is =MIN(B2:B6) and B11 is =COUNT(B2:B6).",
             "checks": [val("B5", 7, fail="Put Dev's points in B5 back to 7 before you submit. It has {got}."),
                        fn("B7", "SUM"), val("B7", 55, formula=True, label="B7 shows 55"),
                        fn("B8", "AVERAGE"), val("B8", 11, formula=True, label="B8 shows 11"),
                        fn("B9", "MAX"), val("B9", 15, formula=True, label="B9 shows 15"),
                        fn("B10", "MIN"), val("B10", 7, formula=True, label="B10 shows 7"),
                        fn("B11", "COUNT"), val("B11", 5, formula=True, label="B11 shows 5")],
             "solution": ["B7: =SUM(B2:B6)", "B8: =AVERAGE(B2:B6)", "B9: =MAX(B2:B6)", "B10: =MIN(B2:B6)", "B11: =COUNT(B2:B6)"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and work out the same sports day results in the real program.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click <strong>B7</strong> and click <strong>AutoSum</strong> on the Home tab (or press <kbd>Alt</kbd> + <kbd>=</kbd>). Check that the dotted line goes round B2 to B6, then press <kbd>Enter</kbd>.</li>"
                     "<li>Click <strong>B8</strong>, type <strong>=AVERAGE(</strong>, drag across B2 to B6, type <strong>)</strong> and press <kbd>Enter</kbd>.</li>"
                     "<li>Do the same for B9 (<strong>MAX</strong>), B10 (<strong>MIN</strong>) and B11 (<strong>COUNT</strong>). If you use the AutoSum arrow, check the dotted line before you press <kbd>Enter</kbd>.</li>"
                     "<li>Ask \u201cwhat if?\u201d: change Dev's points in B5 and watch all five answers.</li>"
                     "<li>Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "remember": REM[7]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    from make_excel_section1 import balance_first
    balance_first(data["lessons"], 3)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-3.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-3.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
