"""Builds content/excel-course/section-2.json (Excel Basic, Section 2 Your First Formulas). Run: python3 scripts/make_excel_section2.py
Diagrams: scripts/make_excel_diagrams.py. Notes: scripts/make_excel_notes2.py. Practice files: scripts/make_excel_practice.py.

Key word cards and Remember boxes were approved by Mark on 20 Dec 2026 (with: ^ taught only in lesson 4, no BIDMAS, three causes of a
formula shown as text, #NAME? left to Section 3). Every Excel path and shortcut was checked against Microsoft's support pages (20 Dec 2026):
Create a simple formula in Excel, Calculation operators and precedence in Excel, How to correct a #DIV/0! error, How to correct a #VALUE! error,
Detect formula errors in Excel, Change formula recalculation, iteration, or precision in Excel, Display or hide formulas."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img, chk, text, fix, SHOWF, EDIT  # noqa: E402


def val(cell, n, formula=False, label=None, fail=None):
    """The cell's result must be n. With formula=True the cell must also hold a formula (start with =)."""
    c = chk("value", cell, label or f"{cell} shows {n}", fail or f"{cell} should show {n}. It shows {{got}}.", is_=n)
    if formula:
        c["formula"] = True
    return fix(c)


def refs(cell, n, label=None, allow=None):
    c = chk("uses_refs", cell, label or f"{cell} uses cell references, not typed numbers",
            f"{cell} should use cell references such as B2, not typed numbers. It has {{got}}.", min=n)
    if allow:
        c["allow"] = allow   # numbers that may still be typed, such as the 2 in (B1+B2)/2
    return c


T = {
    "Formula": ("A sum you type in a cell. It always starts with =.", "=2+3", None),
    "Result": ("The answer a formula shows in its cell.", None, None),
    "Operator": ("A sign that tells Excel what to do with numbers, such as + - * /.", "* means multiply", "*"),
    "Brackets": ("Signs ( ) that make Excel work out the part inside first. Microsoft calls them parentheses.", "=(2+3)*4", "(2+3)"),
    "Order of operations": ("The order Excel follows: brackets, then ^, then * and /, then + and -.", None, None),
    "Input": ("A number you type that formulas use.", None, None),
    "Recalculate": ("Excel works out the formulas again when you change a number.", None, None),
    "Error value": ("A message starting with # that shows when a formula cannot give an answer.", "#DIV/0!", None),
    "#DIV/0!": ("The formula divides by zero or by an empty cell.", "=10/0", None),
    "#VALUE!": ("The formula does maths with text, such as the word apples.", "=A1*2 when A1 says apples", None),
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
    1: ["Every formula starts with =.", "The cell shows the result. The formula bar shows the formula."],
    2: ["Use + to add, - to take away, * to multiply and / to divide.", "Excel uses * and /, not \u00d7 and \u00f7."],
    3: ["Use cell references in formulas, not typed numbers.", "Then the answer changes when a number changes."],
    4: ["Excel works out brackets first, then ^, then * and /, then + and -.", "Signs on the same level go from left to right.", "Put brackets round the part you want first."],
    5: ["Change an input and Excel recalculates the formulas by itself.", "Try \u201cwhat if\u201d: change a number and watch the answers."],
    6: ["A # message means Excel found a problem.", "#DIV/0! means dividing by zero or an empty cell. #VALUE! means maths with text.",
        "If a cell shows the formula itself, check that it starts with = and has no space before it."],
    7: ["\u201cParty budget\u201d uses the formulas, references and brackets from this section."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
TYPE_FORMULA = {"win": "Enter", "mac": "Return",
                "note": "Click a cell, type <strong>=</strong> and your sum, then press <kbd>Enter</kbd>. The cell shows the result. Click the cell again to see the formula in the formula bar."}
POINT = {"mouse": "type <strong>=</strong>, click a cell instead of typing its reference, type a sign, click the next cell, then press <kbd>Enter</kbd>.",
         "note": "You can also type the reference, such as <strong>B2</strong>. Both ways give the same formula."}
RECALC = {"path": "Formulas > Calculation > Calculation Options > Automatic",
          "note": "Automatic is the normal setting, so Excel recalculates every formula as soon as a number it uses changes."}
FIXIT = {"win": "F2 (or double-click the cell)", "mac": "Control + U (or double-click the cell)",
         "note": "Click a cell to see its formula in the formula bar. Press <kbd>F2</kbd> to edit it, change what is wrong, then press <kbd>Enter</kbd>."}


def lessons():
    out = []

    # ---------- Lesson 1: Every formula starts with = ----------
    out.append({
        "id": "every-formula-starts-with-equals", "title": "Every Formula Starts With =",
        "summary": "Learn that every formula starts with =, type your first formulas, and see the cell show the result while the formula bar shows the formula.",
        "steps": [
            {"type": "learn", "title": "The equals sign starts a formula",
             "html": "<p>A cell can hold text, a number or a <strong>formula</strong>. A formula is a sum that Excel works out for you.</p><!--term-->"
                     "<p>To tell Excel that you are typing a formula, start with the equals sign <strong>=</strong>. Type <strong>=2+3</strong> and press <kbd>Enter</kbd>.</p>"
                     "<p>The cell does not show your sum. It shows the answer, <strong>5</strong>. The answer is called the <strong>result</strong>.</p><!--term-->",
             "terms": [term("Formula"), term("Result")],
             "image": img("formula-and-result", "A cell showing the result 5 with the formula bar above it showing =2+3, and an arrow from the formula bar to the cell labelled Excel works it out"),
             "excel": TYPE_FORMULA,
             "after": "<p>Try it yourself: click <strong>A1</strong>, type <strong>=6+4</strong> and press <kbd>Enter</kbd>.</p>",
             "sheet": {"cells": {}, "cols": 3, "rows": 3, "target": ["A1"]}},
            {"type": "quiz", "ask": "What must every formula start with?",
             "options": ["The equals sign =", "A plus sign +", "An open bracket (", "A number"],
             "answer": 0, "explain": "Every formula starts with =. That tells Excel to work out a sum instead of just showing what you typed."},
            {"type": "learn", "title": "The cell shows the result",
             "html": "<p>Here are three formulas. Click each cell and compare the cell with the formula bar.</p>"
                     "<p>The <strong>cell</strong> shows the result, such as 5. The <strong>formula bar</strong> shows what you typed, such as =2+3. Click <strong>Show formulas</strong> to see every formula at once.</p>",
             "sheet": {"cells": {"A1": "=2+3", "A2": "=10-4", "A3": "=3+3+3"}, "cols": 3, "rows": 4, "lock_all": True},
             "after": "<p>If you leave out the <strong>=</strong>, Excel thinks you typed ordinary text. A cell with <strong>2+3</strong> in it shows 2+3, not 5.</p>",
             "cheat": [{"code": "=2+3", "say": "A formula: it starts with ="}, {"code": "Enter", "say": "Finish the formula and show the result"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, A1 holds =4+6 and A2 holds 4+6 with no equals sign. What does A2 show?",
             "sheet": {"cells": {"A1": "=4+6", "A2": "4+6"}, "cols": 2, "rows": 3, "target": ["A2"]},
             "options": ["4+6", "10", "#VALUE!", "An empty cell"],
             "answer": 0, "explain": "Without the = at the start, Excel treats 4+6 as plain text, so it shows exactly what you typed and does no sum."},
            {"type": "fill", "ask": "Complete the sentences about formulas.",
             "code": ["Every formula starts with the", "[[=]] sign.", "The cell shows the [[result]]."],
             "extra": ["+", "word"],
             "explain": "A formula starts with =. The cell shows the result, and the formula bar shows the formula."},
            {"type": "code", "title": "Find the mistake: no equals sign",
             "html": "<p>A2 should show <strong>10</strong>, but it shows 4+6. The equals sign is missing.</p><p>Type the sum again as a formula, then click <strong>Submit</strong>.</p>",
             "sheet": {"cells": {"A1": "Two sums", "A2": "4+6", "A3": "=3*3"}, "cols": 2, "rows": 4, "bold": ["A1"], "open": ["A2"], "target": ["A2"]},
             "hint": "Click A2, type =4+6 and press Enter.",
             "checks": [val("A2", 10, formula=True, label="A2 holds a formula and shows 10", fail="A2 should hold a formula that shows 10. It shows {got}.")],
             "solution": ["A2: =4+6"]},
            {"type": "code", "title": "Your turn: type two formulas",
             "html": "<p>Type two formulas:</p><ul><li>In <strong>A1</strong>, add 8 and 9.</li><li>In <strong>A2</strong>, take 5 away from 20.</li></ul>"
                     "<p>Start each one with <strong>=</strong> and press <kbd>Enter</kbd>.</p>",
             "sheet": {"cells": {"B1": "8 + 9", "B2": "20 - 5"}, "cols": 3, "rows": 3, "open": ["A1", "A2"], "target": ["A1", "A2"]},
             "hint": "Type =8+9 in A1 and =20-5 in A2.",
             "checks": [val("A1", 17, formula=True, label="A1 holds a formula and shows 17", fail="A1 should hold a formula that shows 17. It shows {got}."),
                        val("A2", 15, formula=True, label="A2 holds a formula and shows 15", fail="A2 should hold a formula that shows 15. It shows {got}.")],
             "solution": ["A1: =8+9", "A2: =20-5"]},
        ]})

    # ---------- Lesson 2: + - * / ----------
    out.append({
        "id": "add-subtract-multiply-divide", "title": "Add, Subtract, Multiply and Divide",
        "summary": "Use the four signs + - * and / to add, take away, multiply and divide in a formula.",
        "steps": [
            {"type": "learn", "title": "Four signs for four jobs",
             "html": "<p>A sign such as + tells Excel what to do with the numbers on each side of it. It is called an <strong>operator</strong>.</p><!--term-->"
                     "<p>Excel uses these four operators for everyday maths:</p>"
                     "<ul><li><strong>+</strong> adds</li><li><strong>-</strong> takes away (subtracts)</li><li><strong>*</strong> multiplies. It is called an asterisk.</li><li><strong>/</strong> divides. It is called a forward slash.</li></ul>"
                     "<p>Excel does not use \u00d7 or \u00f7. Type <strong>*</strong> and <strong>/</strong> instead.</p>",
             "terms": [term("Operator")],
             "image": img("four-operators", "Four boxes, one for each sign. The plus sign adds and =8+2 shows 10. The minus sign takes away and =8-2 shows 6. The asterisk multiplies and =8*2 shows 16. The forward slash divides and =8/2 shows 4"),
             "sheet": {"cells": {"A1": "Add", "B1": "=8+2", "A2": "Subtract", "B2": "=8-2", "A3": "Multiply", "B3": "=8*2", "A4": "Divide", "B4": "=8/2"},
                       "cols": 3, "rows": 5, "bold": ["A1", "A2", "A3", "A4"], "lock_all": True, "widths": {"A": 90}},
             "after": "<p>Click each cell in column B to see its formula. Every formula starts with <strong>=</strong>.</p>",
             "cheat": [{"code": "+", "say": "Add"}, {"code": "-", "say": "Take away"}, {"code": "*", "say": "Multiply (the asterisk)"}, {"code": "/", "say": "Divide (the forward slash)"}]},
            {"type": "quiz", "ask": "Which sign multiplies in an Excel formula?",
             "options": ["The asterisk *", "The letter x", "The multiplication sign \u00d7", "The sign \u00f7"],
             "answer": 0, "explain": "Excel multiplies with the asterisk *. The letter x and the sign \u00d7 are not understood in a formula."},
            {"type": "learn", "title": "Use more than one sign",
             "html": "<p>A formula can use more than one sign. Excel works it out when you press <kbd>Enter</kbd>.</p>"
                     "<ul><li><strong>=10+5-3</strong> shows 12</li><li><strong>=3*4</strong> shows 12</li><li><strong>=12/4</strong> shows 3</li></ul>"
                     "<p>Try it: type <strong>=6*7</strong> in <strong>A1</strong> and <strong>=20/4</strong> in <strong>A2</strong>.</p>",
             "sheet": {"cells": {}, "cols": 3, "rows": 3, "target": ["A1", "A2"]},
             "after": "<p>Excel is like a calculator in every cell. The difference is that you can see what you typed, and you can change it.</p>",
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, what does B3 show?",
             "sheet": {"cells": {"A1": "Packs", "B1": "4", "A2": "Pens in a pack", "B2": "6", "A3": "Total pens", "B3": "=4*6"}, "cols": 3, "rows": 3, "bold": ["A1", "A2", "A3"], "target": ["B3"], "widths": {"A": 110}},
             "options": ["24", "10", "2", "20"],
             "answer": 0, "explain": "The * sign multiplies, so =4*6 shows 24. There are 4 packs of 6 pens."},
            {"type": "fill", "ask": "Complete the sentences about the signs.",
             "code": ["Use [[*]] to multiply.", "Use [[/]] to divide."],
             "extra": ["x", "\u00f7"],
             "explain": "Excel multiplies with * and divides with /."},
            {"type": "code", "title": "Find the mistake: the wrong sign",
             "html": "<p>Both sums use the wrong sign.</p><ul><li>4 boxes of 6 sweets should make <strong>24</strong> sweets, but B2 adds.</li><li>20 sweets shared between 4 friends should give <strong>5</strong> each, but B3 takes away.</li></ul><p>Fix both formulas.</p>",
             "sheet": {"cells": {"A1": "Sweets", "A2": "4 boxes of 6", "B2": "=4+6", "A3": "20 shared by 4", "B3": "=20-4"}, "cols": 3, "rows": 4, "bold": ["A1"],
                       "open": ["B2", "B3"], "target": ["B2", "B3"], "widths": {"A": 140}},
             "hint": "Use * to multiply in B2 and / to divide in B3.",
             "checks": [val("B2", 24, formula=True, label="B2 shows 24"), val("B3", 5, formula=True, label="B3 shows 5")],
             "solution": ["B2: =4*6", "B3: =20/4"]},
            {"type": "code", "title": "Your turn: three sums",
             "html": "<p>Type a formula in column B for each job:</p><ul><li><strong>B1</strong>: 5 packs of 6 stickers.</li><li><strong>B2</strong>: 30 stickers shared between 5 friends.</li><li><strong>B3</strong>: 30 stickers and 12 more.</li></ul>",
             "sheet": {"cells": {"A1": "5 packs of 6", "A2": "30 shared by 5", "A3": "30 and 12 more"}, "cols": 3, "rows": 4, "open": ["B1", "B2", "B3"], "target": ["B1", "B2", "B3"], "widths": {"A": 140}},
             "hint": "B1 is =5*6, B2 is =30/5 and B3 is =30+12.",
             "checks": [val("B1", 30, formula=True, label="B1 shows 30"), val("B2", 6, formula=True, label="B2 shows 6"), val("B3", 42, formula=True, label="B3 shows 42")],
             "solution": ["B1: =5*6", "B2: =30/5", "B3: =30+12"]},
        ]})

    # ---------- Lesson 3: cell references ----------
    out.append({
        "id": "use-cell-references", "title": "Use Cell References, Not Typed Numbers",
        "summary": "Build formulas from cell references such as B2 so that the answer changes when a number changes.",
        "steps": [
            {"type": "learn", "title": "Point at the cell",
             "html": "<p>You could type <strong>=3+4</strong> to add a bus fare and a lunch price. But then the sum is stuck. If the fare changes, you must edit the formula.</p>"
                     "<p>A better way is to point at the cells. If the fare is in <strong>B2</strong> and the lunch is in <strong>B3</strong>, type <strong>=B2+B3</strong>. Excel uses whatever is in those cells at the moment.</p>"
                     "<p>Try it: change the bus fare in B2 and watch the total.</p>",
             "image": img("typed-vs-reference", "Two formulas side by side. =3+4 uses typed numbers, so when the bus fare changes from 3 to 5 the answer stays 7. =B2+B3 uses cell references, so the answer changes to 9"),
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Bus", "B2": "3", "A3": "Lunch", "B3": "4", "A4": "Total", "B4": "=B2+B3"},
                       "cols": 3, "rows": 5, "bold": ["A1", "B1", "A4", "B4"], "open": ["B2", "B3"], "target": ["B4"]},
             "after": "<p>The total changed by itself. The formula =B2+B3 never needed to be edited.</p>"},
            {"type": "quiz", "ask": "Why is =B2+B3 better than =3+4?",
             "options": ["The answer changes when B2 or B3 changes", "The answer stays the same if B2 or B3 changes", "It is quicker to type than a sum with numbers", "Excel cannot add numbers typed into a formula"],
             "answer": 0, "explain": "=B2+B3 uses whatever is in the cells, so the answer is always up to date. =3+4 always shows 7."},
            {"type": "learn", "title": "Click to build a formula",
             "html": "<p>You do not have to type a reference. While you are typing a formula, you can <strong>click</strong> a cell and Excel adds its reference for you.</p>"
                     "<ol><li>Click <strong>B4</strong> and type <strong>=</strong>.</li><li>Click <strong>B2</strong>. Type <strong>+</strong>.</li><li>Click <strong>B3</strong> and press <kbd>Enter</kbd>.</li></ol>"
                     "<p>On a phone, you can just type the references.</p>",
             "excel": POINT,
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Bus", "B2": "3", "A3": "Lunch", "B3": "4", "A4": "Total"},
                       "cols": 3, "rows": 5, "bold": ["A1", "B1", "A4"], "open": ["B4"], "target": ["B4"]},
             "after": "<p>The formula is the same as if you had typed =B2+B3. Clicking is quick, and it stops you typing the wrong reference.</p>",
             "cheat": [{"code": "=B2+B3", "say": "Add the numbers in B2 and B3"}, {"code": "=B2*B3", "say": "Multiply the numbers in B2 and B3"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B4 multiplies B2 and B3. If you change B3 from 6 to 10, what will B4 show?",
             "sheet": {"cells": {"A1": "Item", "B1": "Number", "A2": "Boxes", "B2": "4", "A3": "Pens in a box", "B3": "6", "A4": "Total pens", "B4": "=B2*B3"}, "cols": 3, "rows": 4, "bold": ["A1", "B1", "A4"], "target": ["B4"], "widths": {"A": 110}},
             "options": ["40", "24", "10", "60"],
             "answer": 0, "explain": "B4 is =B2*B3. With B2 as 4 and B3 as 10, it shows 4 \u00d7 10 = 40, with no need to retype the formula."},
            {"type": "fill", "ask": "Complete the sentences about cell references.",
             "code": ["A formula can use cell [[references]].", "Then the answer changes when a", "[[number]] in those cells changes."],
             "extra": ["brackets", "colour"],
             "explain": "A formula with cell references always uses what is in those cells right now."},
            {"type": "code", "title": "Find the mistake: typed numbers",
             "html": "<p>The bus fare is now <strong>5</strong>, so the total should be <strong>9</strong>. But the total in B4 uses typed numbers, so it will not update.</p>"
                     "<p>Change B2 to <strong>5</strong>. Then rewrite B4 so that it uses cell references.</p>",
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Bus", "B2": "3", "A3": "Lunch", "B3": "4", "A4": "Total", "B4": "=3+4"},
                       "cols": 3, "rows": 5, "bold": ["A1", "B1", "A4", "B4"], "open": ["B2", "B4"], "target": ["B2", "B4"]},
             "hint": "Type 5 in B2. Then click B4 and type =B2+B3.",
             "checks": [val("B2", 5), refs("B4", 2), val("B4", 9, formula=True, label="B4 shows 9")],
             "solution": ["B2: 5", "B4: =B2+B3"]},
            {"type": "code", "title": "Your turn: the ticket total",
             "html": "<p>Tickets cost <strong>6</strong> each and you need <strong>4</strong> tickets. In <strong>B3</strong>, multiply the price by the number of tickets. Use cell references, not typed numbers.</p>",
             "sheet": {"cells": {"A1": "Ticket price", "B1": "6", "A2": "Tickets", "B2": "4", "A3": "Total"}, "cols": 3, "rows": 4, "bold": ["A1", "A2", "A3"], "open": ["B3"], "target": ["B3"], "widths": {"A": 100}},
             "hint": "Click B3, type =B1*B2 and press Enter.",
             "checks": [refs("B3", 2), val("B3", 24, formula=True, label="B3 shows 24")],
             "solution": ["B3: =B1*B2"]},
        ]})

    # ---------- Lesson 4: order of operations ----------
    out.append({
        "id": "order-of-operations-and-brackets", "title": "Order of Operations and Brackets",
        "summary": "Find out which part of a formula Excel works out first, and use brackets to change the order.",
        "steps": [
            {"type": "learn", "title": "Excel works in a set order",
             "html": "<p>What does <strong>=2+3*4</strong> show? You might think 20, because 2 + 3 is 5 and 5 \u00d7 4 is 20. But Excel shows <strong>14</strong>.</p>"
                     "<p>Excel follows the <strong>order of operations</strong>. It does multiplying before adding, the same as in maths lessons.</p><!--term-->"
                     "<ol><li><strong>Brackets</strong> come first.</li><li>Then <strong>powers</strong>. The sign <strong>^</strong> is a power: =2^3 means 2 \u00d7 2 \u00d7 2, which is 8.</li>"
                     "<li>Then <strong>*</strong> and <strong>/</strong>.</li><li>Last, <strong>+</strong> and <strong>-</strong>.</li></ol>"
                     "<p>When two signs are on the same level, Excel goes from left to right.</p>",
             "terms": [term("Order of operations")],
             "image": img("order-of-operations", "Four numbered steps showing the order Excel works in: 1 brackets, 2 powers with the ^ sign, 3 multiply and divide with * and /, 4 add and subtract with + and -. Signs on the same step go left to right"),
             "sheet": {"cells": {"A1": "=2+3*4", "A2": "=2^3", "A3": "=10-4-3"}, "cols": 3, "rows": 4, "lock_all": True},
             "after": "<p>Click each cell to see its formula. =10-4-3 goes left to right: 10 - 4 is 6, then 6 - 3 is 3.</p>"},
            {"type": "quiz", "ask": "In =10-2*3, which part does Excel work out first?",
             "options": ["2*3", "10-2", "Both at the same time", "The minus sign"],
             "answer": 0, "explain": "Multiplying comes before taking away, so Excel works out 2*3 = 6 first. Then 10 - 6 = 4."},
            {"type": "learn", "title": "Brackets change the order",
             "html": "<p>What if you do want to add first? Put <strong>brackets</strong> round the part you want first.</p><!--term-->"
                     "<ul><li><strong>=2+3*4</strong> shows 14</li><li><strong>=(2+3)*4</strong> shows 20</li></ul>"
                     "<p>Every bracket that opens <strong>(</strong> needs a bracket that closes <strong>)</strong>. If one is missing, Excel will not let you finish the formula.</p>"
                     "<p>Try it: type <strong>=(8+4)/2</strong> in <strong>A1</strong>. It should show 6.</p>",
             "terms": [term("Brackets")],
             "sheet": {"cells": {}, "cols": 3, "rows": 3, "target": ["A1"]},
             "cheat": [{"code": "( )", "say": "Brackets: work out the part inside first"}, {"code": "^", "say": "Power: =2^3 shows 8"}],
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, what does A1 show?",
             "sheet": {"cells": {"A1": "=(4+2)*5"}, "cols": 2, "rows": 2, "target": ["A1"]},
             "options": ["30", "14", "26", "10"],
             "answer": 0, "explain": "The brackets come first: 4 + 2 = 6. Then 6 * 5 = 30."},
            {"type": "fill", "ask": "Complete the sentences about the order.",
             "code": ["Excel works out [[brackets]] first.", "Then powers, then [[*]] and /.", "[[+]] and - come last."],
             "extra": ["power", "="],
             "explain": "The order is brackets, powers, then * and /, then + and -."},
            {"type": "code", "title": "Find the mistake: the average",
             "html": "<p>B3 should show the average of two test scores: add them, then divide by 2. The scores are 8 and 6, so the average is <strong>7</strong>.</p>"
                     "<p>B3 shows 11 because the division is done first. Add brackets to fix the formula.</p>",
             "sheet": {"cells": {"A1": "Test 1", "B1": "8", "A2": "Test 2", "B2": "6", "A3": "Average", "B3": "=B1+B2/2"}, "cols": 3, "rows": 4, "bold": ["A3", "B3"], "open": ["B3"], "target": ["B3"]},
             "hint": "Put brackets round B1+B2: =(B1+B2)/2",
             "checks": [refs("B3", 2, allow=[2]), val("B3", 7, formula=True, label="B3 shows 7")],
             "solution": ["B3: =(B1+B2)/2"]},
            {"type": "code", "title": "Your turn: the cinema trip",
             "html": "<p>Two friends each buy a cinema ticket and a drink. In <strong>B4</strong>, work out what they spend in total: add the ticket and the drink, then multiply by the number of friends.</p>"
                     "<p>Use cell references and brackets.</p>",
             "sheet": {"cells": {"A1": "Ticket", "B1": "9", "A2": "Drink", "B2": "3", "A3": "Friends", "B3": "2", "A4": "Total"}, "cols": 3, "rows": 5, "bold": ["A4"], "open": ["B4"], "target": ["B4"]},
             "hint": "Click B4, type =(B1+B2)*B3 and press Enter.",
             "checks": [refs("B4", 3), val("B4", 24, formula=True, label="B4 shows 24")],
             "solution": ["B4: =(B1+B2)*B3"]},
        ]})

    # ---------- Lesson 5: What if? ----------
    bike = {"A1": "Saved each week", "B1": "6", "A2": "Weeks", "B2": "10", "A3": "Total saved", "B3": "=B1*B2", "A4": "Bike price", "B4": "200", "A5": "Still needed", "B5": "=B4-B3"}
    out.append({
        "id": "what-if", "title": "What If? Change a Number",
        "summary": "Type your numbers once, use formulas for the answers, then change a number to see what happens.",
        "steps": [
            {"type": "learn", "title": "Inputs and answers",
             "html": "<p>A good spreadsheet keeps its numbers apart from its sums. The numbers you type are called <strong>inputs</strong>.</p><!--term-->"
                     "<p>Formulas use the inputs to work out the answers. When you change an input, Excel <strong>recalculates</strong>: it works out every formula that uses that number again.</p><!--term-->"
                     "<p>In this sheet you are saving for a bike. Change the 6 in <strong>B1</strong> to <strong>8</strong> and watch <strong>B3</strong> and <strong>B5</strong>.</p>",
             "terms": [term("Input"), term("Recalculate")],
             "image": img("inputs-and-answers", "Three boxes in a row joined by arrows: inputs you type (saved each week and weeks), formulas that work out the answers, and results (total saved and still needed). A note says change an input and the results change"),
             "excel": RECALC,
             "sheet": {"cells": bike, "cols": 3, "rows": 6, "bold": ["A3", "B3", "A5", "B5"], "open": ["B1", "B2", "B4"], "target": ["B3", "B5"], "widths": {"A": 140}}},
            {"type": "quiz", "ask": "You change a number that a formula uses. What does Excel do?",
             "options": ["Works out the formula again by itself", "Keeps the old answer until you type the formula again", "Shows an error message", "Removes the formula"],
             "answer": 0, "explain": "Excel recalculates the formula as soon as you change a number it uses, so the answer is always up to date."},
            {"type": "learn", "title": "Ask \u201cwhat if?\u201d",
             "html": "<p>Asking \u201cwhat if?\u201d is one of the best things a spreadsheet can do. You change an input and look at the answers.</p>"
                     "<ul><li>What if you save <strong>10</strong> a week? Change B1.</li><li>What if you wait <strong>20</strong> weeks? Change B2.</li></ul>"
                     "<p>Watch <strong>B5</strong>, the money you still need. When it shows 0 or less, you can buy the bike.</p>",
             "sheet": {"cells": bike, "cols": 3, "rows": 6, "bold": ["A3", "B3", "A5", "B5"], "open": ["B1", "B2", "B4"], "target": ["B1", "B2"], "widths": {"A": 140}},
             "after": "<p>You typed each number only once. The formulas did all of the work every time.</p>",
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B1 changes from 6 to 8. What will B5 show?",
             "sheet": {"cells": bike, "cols": 3, "rows": 6, "bold": ["A3", "B3", "A5", "B5"], "target": ["B5"], "widths": {"A": 140}},
             "options": ["120", "160", "80", "200"],
             "answer": 0, "explain": "With 8 a week for 10 weeks, B3 becomes 80. Then B5 is 200 - 80 = 120."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Numbers you type are [[inputs]].", "When one changes, Excel", "[[recalculates]] the formulas."],
             "extra": ["errors", "brackets"],
             "explain": "Numbers you type are inputs. When an input changes, Excel recalculates the formulas that use it."},
            {"type": "code", "title": "Find the mistake: a typed total",
             "html": "<p>Someone typed the total saved, <strong>60</strong>, instead of using a formula. It is stuck at 60 even though you save <strong>8</strong> a week for <strong>10</strong> weeks.</p>"
                     "<p>Replace B3 with a formula that multiplies B1 and B2. It should show <strong>80</strong>.</p>",
             "sheet": {"cells": {"A1": "Saved each week", "B1": "8", "A2": "Weeks", "B2": "10", "A3": "Total saved", "B3": "60"}, "cols": 3, "rows": 4, "bold": ["A3", "B3"], "open": ["B3"], "target": ["B3"], "widths": {"A": 140}},
             "hint": "Click B3, type =B1*B2 and press Enter.",
             "checks": [refs("B3", 2), val("B3", 80, formula=True, label="B3 holds a formula and shows 80", fail="B3 should be a formula that shows 80. It shows {got}.")],
             "solution": ["B3: =B1*B2"]},
            {"type": "code", "title": "Your turn: what if?",
             "html": "<p>You still save for <strong>10</strong> weeks. How much must you save each week to have exactly <strong>200</strong> for the bike?</p>"
                     "<p>Change <strong>B1</strong> until <strong>B5</strong> shows <strong>0</strong>.</p>",
             "sheet": {"cells": bike, "cols": 3, "rows": 6, "bold": ["A3", "B3", "A5", "B5"], "open": ["B1"], "target": ["B1"], "widths": {"A": 140}},
             "hint": "200 \u00f7 10 = 20, so try 20 in B1.",
             "checks": [val("B1", 20), val("B5", 0, label="B5 shows 0")],
             "solution": ["B1: 20"]},
        ]})

    # ---------- Lesson 6: common errors ----------
    out.append({
        "id": "common-errors", "title": "Common Errors",
        "summary": "Read error messages such as #DIV/0! and #VALUE!, and fix a formula that shows as text.",
        "steps": [
            {"type": "learn", "title": "Error messages start with #",
             "html": "<p>Sometimes a formula cannot give an answer. Instead of a number, the cell shows an <strong>error value</strong>. It starts with <strong>#</strong>.</p><!--term-->"
                     "<p>Two errors are easy to meet when you first use formulas.</p>"
                     "<p><strong>#DIV/0!</strong> appears when a formula divides by zero, or by an empty cell. Nothing can be shared out between 0 friends.</p><!--term-->"
                     "<p><strong>#VALUE!</strong> appears when a formula does maths with text. You cannot multiply the word apples by 2.</p><!--term-->",
             "terms": [term("Error value"), term("#DIV/0!"), term("#VALUE!")],
             "image": img("error-values", "Two cells that show errors. The first holds =10/0 and shows #DIV/0! because it divides by zero. The second holds =A1*2 where A1 says apples, and shows #VALUE! because it does maths with text"),
             "sheet": {"cells": {"A1": "Sweets", "B1": "20", "A2": "Friends", "B2": "0", "A3": "Each gets", "B3": "=B1/B2", "A4": "Name", "B4": "apples", "A5": "Double", "B5": "=B4*2"},
                       "cols": 3, "rows": 6, "lock_all": True, "widths": {"A": 90}},
             "after": "<p>Click B3 and B5 and look at their formulas. An error does not break your sheet. It is Excel telling you where to look.</p>"},
            {"type": "quiz", "ask": "A cell shows #DIV/0!. What went wrong?",
             "options": ["The formula divided by zero or an empty cell", "The column is too narrow", "The formula has too many brackets", "The cell is protected"],
             "answer": 0, "explain": "#DIV/0! means a formula divided by zero or by an empty cell. A column that is too narrow shows ### instead."},
            {"type": "learn", "title": "A formula that shows as text",
             "html": "<p>Sometimes a cell shows the formula itself, such as <strong>=B1+B2</strong>, instead of the result. Excel is treating it as text.</p>"
                     "<p>Check these three things:</p>"
                     "<ul><li>The formula must start with <strong>=</strong>. Without it, Excel shows what you typed.</li>"
                     "<li>There must be no <strong>space</strong> before the =.</li>"
                     "<li><strong>Show formulas</strong> must be off. It shows the formula in every cell on purpose.</li></ul>"
                     "<p>Try it: B3 has a space before its equals sign. Click it, press <kbd>F2</kbd>, and delete the space.</p>",
             "excel": FIXIT,
             "sheet": {"cells": {"A1": "Girls", "B1": "12", "A2": "Boys", "B2": "9", "A3": "Everyone", "B3": " =B1+B2"}, "cols": 3, "rows": 4, "bold": ["A3"], "open": ["B3"], "target": ["B3"]},
             "after": "<p>You met Show formulas in Section 1. If every cell shows a formula, press the Show formulas button again.</p>",
             "cheat": [{"code": "#DIV/0!", "say": "A formula divided by zero or an empty cell"}, {"code": "#VALUE!", "say": "A formula did maths with text"}],
             "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, what will A3 show?",
             "sheet": {"cells": {"A1": "10", "A2": "0", "A3": "=A1/A2"}, "cols": 2, "rows": 3, "target": ["A3"]},
             "options": ["#DIV/0!", "Zero", "10", "#VALUE!"],
             "answer": 0, "explain": "A3 divides A1 by A2, and A2 is 0. Dividing by zero gives #DIV/0!."},
            {"type": "fill", "ask": "Complete the sentences about errors.",
             "code": ["[[#DIV/0!]] means dividing by zero.", "#VALUE! means maths with [[text]]."],
             "extra": ["numbers", "brackets"],
             "explain": "#DIV/0! means a formula divided by zero. #VALUE! means a formula did maths with text."},
            {"type": "code", "title": "Find the mistake: #DIV/0!",
             "html": "<p>B3 shows <strong>#DIV/0!</strong>. The number of friends in B2 was left at 0.</p><p>There are <strong>4</strong> friends. Fix the sheet so each friend gets <strong>5</strong> sweets.</p>",
             "sheet": {"cells": {"A1": "Sweets", "B1": "20", "A2": "Friends", "B2": "0", "A3": "Each gets", "B3": "=B1/B2"}, "cols": 3, "rows": 4, "bold": ["A3", "B3"], "open": ["B2"], "target": ["B2"], "widths": {"A": 90}},
             "hint": "Type 4 in B2. The formula in B3 is already right.",
             "checks": [val("B2", 4), val("B3", 5, formula=True, label="B3 shows 5")],
             "solution": ["B2: 4"]},
            {"type": "code", "title": "Find the mistake: a formula shown as text",
             "html": "<p>B3 shows the formula instead of <strong>21</strong>. There is a space before the equals sign.</p><p>Type the formula again, with no space.</p>",
             "sheet": {"cells": {"A1": "Girls", "B1": "12", "A2": "Boys", "B2": "9", "A3": "Everyone", "B3": " =B1+B2"}, "cols": 3, "rows": 4, "bold": ["A3"], "open": ["B3"], "target": ["B3"]},
             "hint": "Click B3, type =B1+B2 and press Enter.",
             "checks": [val("B3", 21, formula=True, label="B3 holds a formula and shows 21", fail="B3 should hold a formula that shows 21. It shows {got}.")],
             "solution": ["B3: =B1+B2"]},
            {"type": "code", "title": "Your turn: fix #VALUE!",
             "html": "<p>B3 shows <strong>#VALUE!</strong>. Look at what is in B1: it is a word, not a number.</p><p>Fix B1 so that 6 packs of 10 pens give <strong>60</strong> pens.</p>",
             "sheet": {"cells": {"A1": "Packs", "B1": "six", "A2": "Pens in a pack", "B2": "10", "A3": "Total pens", "B3": "=B1*B2"}, "cols": 3, "rows": 4, "bold": ["A3", "B3"], "open": ["B1"], "target": ["B1"], "widths": {"A": 110}},
             "hint": "Type the number 6 in B1.",
             "checks": [val("B1", 6), val("B3", 60, formula=True, label="B3 shows 60")],
             "solution": ["B1: 6"]},
        ]})

    # ---------- Lesson 7: Quiz and project ----------
    party = {"A1": "Guests", "B1": "10", "A2": "Food each", "B2": "4", "A3": "Drinks each", "B3": "2", "A4": "Cake and balloons", "B4": "15", "A5": "Budget", "B5": "100",
             "A6": "Food and drinks", "A7": "Total cost", "A8": "Money left"}
    out.append({
        "id": "section-2-quiz-and-project", "title": "Quiz and Project: Party Budget",
        "summary": "Check what you learned in Section 2, then build a party budget with formulas, first here on the page and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 2 in a nutshell",
             "html": "<ul><li>Every <strong>formula</strong> starts with <strong>=</strong>. The cell shows the <strong>result</strong>.</li>"
                     "<li>The signs are <strong>+</strong>, <strong>-</strong>, <strong>*</strong> and <strong>/</strong>.</li>"
                     "<li>Use <strong>cell references</strong> such as B2, so the answer changes when a number changes.</li>"
                     "<li>Excel does <strong>brackets</strong> first, then <strong>^</strong>, then <strong>*</strong> and <strong>/</strong>, then <strong>+</strong> and <strong>-</strong>.</li>"
                     "<li>Change an <strong>input</strong> and Excel <strong>recalculates</strong>.</li>"
                     "<li><strong>#DIV/0!</strong> means dividing by zero. <strong>#VALUE!</strong> means maths with text.</li></ul>"
                     "<p>Answer the questions below, then build the project.</p>"},
            {"type": "quiz", "ask": "Which of these is a formula?",
             "options": ["=A1+B1", "A1+B1", "A1 plus B1", "A1B1"],
             "answer": 0, "explain": "A formula starts with =. The others have no equals sign, so Excel treats them as text."},
            {"type": "quiz", "ask": "Excel uses \u00d7 to multiply and \u00f7 to divide.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. Excel uses * to multiply and / to divide. It does not understand \u00d7 or \u00f7 in a formula."},
            {"type": "quiz", "ask": "What does =10-2*3 show?",
             "options": ["4", "18", "16", "2"],
             "answer": 0, "explain": "Multiplying comes first: 2*3 = 6. Then 10 - 6 = 4."},
            {"type": "quiz", "ask": "You want Excel to add B1 and B2 first, then multiply by B3. Which formula does that?",
             "options": ["=(B1+B2)*B3", "=B1+B2*B3", "=B1*B2*B3", "=B1+(B2*B3)"],
             "answer": 0, "explain": "Brackets make Excel add B1 and B2 first. Without them, Excel would multiply B2 and B3 first."},
            {"type": "quiz", "ask": "B4 holds =B1*B2. You change the number in B1. What happens to B4?",
             "options": ["Excel works it out again with the new number", "It keeps the old answer until you type it again", "It shows an error because B1 has been changed", "Excel swaps the formula for the new number"],
             "answer": 0, "explain": "B4 uses a cell reference to B1, so Excel recalculates it as soon as B1 changes."},
            {"type": "quiz", "ask": "Which formula would show #DIV/0!?",
             "options": ["=A1/0", "=A1*0", "=A1-0", "=A1+1"],
             "answer": 0, "explain": "Only dividing by zero gives #DIV/0!. The other three formulas work out fine."},
            {"type": "quiz", "ask": "A formula shows #VALUE!. What is the most likely cause?",
             "options": ["It does maths with a cell that holds text", "It divides by zero", "The column is not wide enough", "It begins with ="],
             "answer": 0, "explain": "#VALUE! means the formula tried to do maths with text, such as the word six."},
            {"type": "quiz", "ask": "A cell shows =B1+B2 instead of a number. What is a possible reason?",
             "options": ["There is a space before the =", "The numbers are too large", "The formula has brackets", "The cell is in bold"],
             "answer": 0, "explain": "A space before the = makes Excel treat the cell as text. Delete the space and press Enter."},
            {"type": "fill", "ask": "Complete the sentences about formulas.",
             "code": ["A formula starts with [[=]].", "Excel works out [[brackets]] first."],
             "extra": ["+", "errors"],
             "explain": "Every formula starts with =, and Excel works out the part in brackets first."},
            {"type": "fill", "ask": "Complete the sentences about references.",
             "code": ["Use cell [[references]] in a formula.", "Then the answer [[changes]] when a number changes."],
             "extra": ["colours", "stays"],
             "explain": "A formula with cell references changes its answer when the numbers in those cells change."},
            {"type": "code", "project": True, "title": "Project: Party budget",
             "html": "<p>You are planning a party. The inputs are typed in for you. Type three formulas, using cell references:</p>"
                     "<ul><li><strong>B6</strong>, food and drinks: add the food and the drinks for one guest, then multiply by the number of guests.</li>"
                     "<li><strong>B7</strong>, total cost: food and drinks plus the cake and balloons.</li>"
                     "<li><strong>B8</strong>, money left: the budget take away the total cost.</li></ul>"
                     "<p>B6 should show <strong>60</strong>, B7 <strong>75</strong> and B8 <strong>25</strong>.</p>"
                     "<p>Then ask \u201cwhat if?\u201d: change the guests in B1 to <strong>12</strong>. The money left should become <strong>13</strong>. Then put it back to 10 before you submit.</p>",
             "sheet": {"cells": party, "cols": 3, "rows": 9, "bold": ["A6", "A7", "A8"], "open": ["B6", "B7", "B8", "B1"], "target": ["B6", "B7", "B8"], "widths": {"A": 130}},
             "hint": "B6 is =(B2+B3)*B1. B7 is =B6+B4. B8 is =B5-B7. Remember the brackets in B6.",
             "checks": [val("B1", 10, fail="Put the guests in B1 back to 10 before you submit. It has {got}."),
                        refs("B6", 3), val("B6", 60, formula=True, label="B6 shows 60"),
                        refs("B7", 2), val("B7", 75, formula=True, label="B7 shows 75"),
                        refs("B8", 2), val("B8", 25, formula=True, label="B8 shows 25")],
             "solution": ["B6: =(B2+B3)*B1", "B7: =B6+B4", "B8: =B5-B7"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and build the same party budget in the real program.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click <strong>B6</strong>, type <strong>=(B2+B3)*B1</strong> and press <kbd>Enter</kbd>.</li>"
                     "<li>Do the same for B7 and B8. Try clicking the cells instead of typing the references.</li>"
                     "<li>Ask \u201cwhat if?\u201d: change the guests in B1 and watch the money left.</li>"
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
    balance_first(data["lessons"], 2)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-2.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-2.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
