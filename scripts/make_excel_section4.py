"""Builds content/excel-course/section-4.json (Excel Basic, Section 4 Copying Formulas). Run: python3 scripts/make_excel_section4.py
Diagrams: scripts/make_excel_diagrams.py. Notes: scripts/make_excel_notes4.py. Practice files: scripts/make_excel_practice.py.

Key word cards and Remember boxes were approved by Mark on 20 Dec 2026. Every Excel path and shortcut was checked against Microsoft's
support pages (20 Dec 2026): Keyboard shortcuts in Excel (Ctrl + C, Ctrl + V, Ctrl + D; F4 cycles absolute and relative references),
Fill a formula down into adjacent cells (drag the fill handle; Home > Fill > Down, Right, Up or Left; Ctrl + D and Ctrl + R),
Copy a formula by dragging the fill handle in Excel for Mac (the pointer turns into a plus sign; Ctrl + D and Ctrl + R on a Mac too),
Switch between relative and absolute references (F4 on Windows, Command + T on a Mac), Move or copy a formula in Excel
(Home > Clipboard > Copy and Paste; relative references change when a formula is copied).
Sheets with "fill": true show Copy, Paste, Fill down and Fill right buttons (js/excel-course.js), so every task works on a phone."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img, chk  # noqa: E402
from make_excel_section2 import val, refs  # noqa: E402
from make_excel_section3 import fn  # noqa: E402


def absref(cell, ref):
    """The cell's formula must use ref with both $ signs, such as $E$2."""
    a = "$" + ref[0] + "$" + ref[1:]
    return chk("absolute_ref", cell, f"{cell} uses {a}", f"{cell} should use {a}, with both $ signs, so the reference stays the same when it is copied. It has {{got}}.", ref=ref)


def formula_of(cell, want):
    """For fail messages that show the formula: the check passes on the value, the message names the formula to aim for."""
    return f"{cell} should show the answer for its own row, like {want}. It shows {{got}}."


# Key word cards: (what it means, example, part of the example to highlight)
T = {
    "Copy and paste": ("Copy puts the cell on the clipboard, and paste puts it in the cell you pick.", "Ctrl + C, then Ctrl + V", None),
    "Fill handle": ("The small square at the bottom-right corner of the selected cell. Drag it to copy into the cells next to it.", "Drag from D2 down to D6", None),
    "Fill down": ("Copies the top cell into the selected cells below it.", "Ctrl + D", None),
    "Fill right": ("Copies the left cell into the selected cells to its right.", "Ctrl + R", None),
    "Relative reference": ("A reference that moves when you copy the formula, so it stays in the same place compared to the formula.", "=B2*C2 copied down becomes =B3*C3", "=B3*C3"),
    "Absolute reference": ("A reference with $ signs that stays the same when you copy the formula.", "=B2*$E$1", "$E$1"),
    "Dollar sign ($)": ("Locks the column letter or row number that comes after it.", "$E$1", None),
    "F4": ("Adds the $ signs for you while you edit a reference.", "E1 becomes $E$1", "$E$1"),
    "Input cell": ("A cell holding a number that other formulas use, such as a tax rate.", "E1 holds 10%", None),
    "Exchange rate": ("How much of one currency you get for one unit of another.", "1 dollar = 0.8 pounds", None),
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
    1: ["Copy a formula with Ctrl + C and paste it with Ctrl + V.", "Excel changes the references in the pasted formula to match its new place.",
        "Click a copied formula and read the formula bar to check it."],
    2: ["The fill handle is the small square at the bottom-right corner of the selected cell.", "Drag it down or across to copy a formula into the cells next to it.",
        "Ctrl + D fills down and Ctrl + R fills right."],
    3: ["A normal reference like B2 is relative: it changes when you copy the formula.", "Copy it down one row and B2 becomes B3. Copy it right one column and B2 becomes C2.",
        "This is why one formula can work for every row."],
    4: ["A $ locks a reference, so $E$1 stays $E$1 when you copy the formula.", "Press F4 while you edit a reference to add the $ signs (Command + T on a Mac).",
        "Without $, a copied formula can point at an empty cell and give 0 or the wrong answer."],
    5: ["Put a number that many formulas share, like a tax rate, in its own input cell.", "Use $ on that cell's reference so every copied formula uses it.",
        "Change the input cell once and every answer updates."],
    6: ["\u201cPrice list with sales tax\u201d uses the fill handle, relative references and one $ reference."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
COPY_BOX = {"path": "Home > Clipboard > Copy, then Home > Clipboard > Paste", "win": "Ctrl + C, then Ctrl + V", "mac": "Command + C, then Command + V",
            "note": "After you copy, Excel draws a moving dotted line round the cell. Press <kbd>Esc</kbd> when you have finished pasting to make it go away."}
HANDLE_BOX = {"mouse": "click the cell with the formula. Point at the small square at its bottom-right corner until the pointer turns into a thin plus sign (+). Hold the mouse button down, drag over the cells to fill, then let go.",
              "note": "You can also double-click the fill handle. Excel then fills down as far as the table next to it goes."}
FILL_BOX = {"path": "Home > Editing > Fill > Down (or Right)", "win": "Ctrl + D (or Ctrl + R)", "mac": "Control + D (or Control + R)",
            "note": "First select the cell with the formula and the empty cells below it (or to its right). Then use Fill or the shortcut."}
F4_BOX = {"win": "F4", "mac": "Command + T",
          "note": "Click the cell, then click on the reference in the formula bar, such as E2. Press <kbd>F4</kbd> once to make it <strong>$E$2</strong>, then press <kbd>Enter</kbd>. "
                  "Pressing F4 again gives other choices, so stop at $E$2. On some laptops you need to hold <kbd>Fn</kbd> as well. "
                  "On this page, type the $ signs yourself: <kbd>Shift</kbd> + <kbd>4</kbd> on most keyboards."}

# On this page: how to copy and fill (desktop and phone)
HOW_COPY = ("<p>On this page: click the cell, press <kbd>Ctrl</kbd> + <kbd>C</kbd> (or the <strong>Copy</strong> button), click where it goes, "
            "then press <kbd>Ctrl</kbd> + <kbd>V</kbd> (or <strong>Paste</strong>).</p>")
HOW_FILL = ("<p>On this page you can drag the fill handle with a mouse. On a phone or tablet, click the cell and use the <strong>Fill down</strong> "
            "or <strong>Fill right</strong> button: it fills to the end of the table.</p>")


def sheet(cells, cols, rows, bold=(), open_=(), target=(), widths=None, lock_all=False):
    s = {"cells": cells, "cols": cols, "rows": rows, "fill": True}
    if bold:
        s["bold"] = list(bold)
    if open_:
        s["open"] = list(open_)
    if target:
        s["target"] = list(target)
    if widths:
        s["widths"] = widths
    if lock_all:
        s["lock_all"] = True
    return s


def rows_of(col, first, last):
    return [f"{col}{r}" for r in range(first, last + 1)]


# Sheets reused by lessons
SHOP = {"A1": "Item", "B1": "Price", "C1": "Qty", "D1": "Total", "A2": "Pens", "B2": "2", "C2": "5", "A3": "Ruler", "B3": "1", "C3": "3",
        "A4": "Paper", "B4": "3", "C4": "4", "A5": "Glue", "B5": "4", "C5": "2"}   # totals 10, 3, 12, 8
SHOP_HEAD = ["A1", "B1", "C1", "D1"]
TAX = {"A1": "Item", "B1": "Price", "C1": "Tax", "E1": "Tax rate", "E2": "10%", "A2": "Book", "B2": "8", "A3": "Cap", "B3": "12", "A4": "Mug", "B4": "5",
       "A5": "Pen", "B5": "2"}   # tax 0.8, 1.2, 0.5, 0.2
TAX_HEAD = ["A1", "B1", "C1", "E1"]
TAX_W = {"E": 90}


def lessons():
    out = []

    # ---------- Lesson 1: Copy and paste a formula ----------
    sales = {"A1": "Name", "B1": "Sat", "C1": "Sun", "D1": "Total", "A2": "Ana", "B2": "4", "C2": "6", "A3": "Ben", "B3": "3", "C3": "5",
             "A4": "Cai", "B4": "7", "C4": "2", "A5": "Dee", "B5": "5", "C5": "5"}   # 10, 8, 9, 10
    out.append({
        "id": "copy-and-paste-a-formula", "title": "Copy and Paste a Formula",
        "summary": "Copy a formula into the rows below instead of typing it again, and see how Excel changes the cell references for each row.",
        "steps": [
            {"type": "learn", "title": "One formula for every row",
             "html": "<p>A shop list has a price and a quantity (how many) on each row. The total for each row is price times quantity. "
                     "In <strong>D2</strong> the formula is <strong>=B2*C2</strong>.</p>"
                     "<p>You could type a new formula on every row. But it is quicker to <strong>copy</strong> the formula and <strong>paste</strong> it into the rows below.</p><!--term-->"
                     + HOW_COPY +
                     "<p>Try it: copy <strong>D2</strong> and paste it into <strong>D3</strong>. Then click D3 and read the formula bar.</p>",
             "terms": [term("Copy and paste")],
             "image": img("copy-paste-formula", "The formula =B2*C2 in D2 is copied and pasted into D3. In D3 it has changed to =B3*C3, so it works out the total for row 3"),
             "sheet": sheet({**SHOP, "D2": "=B2*C2"}, 4, 5, bold=SHOP_HEAD, target=rows_of("D", 3, 5)),
             "after": "<p>D3 shows <strong>3</strong>, and its formula is <strong>=B3*C3</strong>, not =B2*C2. Excel moved the references down one row, "
                      "because the formula moved down one row. Paste into D4 and D5 too.</p>",
             "excel": COPY_BOX,
             "cheat": [{"code": "Ctrl + C", "say": "Copy the selected cells"}, {"code": "Ctrl + V", "say": "Paste into the selected cell"}]},
            {"type": "quiz", "ask": "D2 holds =B2*C2. You copy D2 and paste it into D3. What formula is in D3?",
             "options": ["=B3*C3", "=B2*C2", "=B3*C2", "=C2*D2"],
             "answer": 0, "explain": "The formula moved down one row, so both references move down one row too: B2 becomes B3 and C2 becomes C3."},
            {"type": "learn", "title": "Check what you pasted",
             "html": "<p>After you paste, always check one of the new formulas:</p>"
                     "<ul><li>Click a pasted cell and read the formula bar. Each row should use its own row number.</li>"
                     "<li>Or click <strong>Show formulas</strong> to see every formula at once.</li></ul>"
                     "<p>In this sheet the formula was pasted into D3 to D5. Click <strong>Show formulas</strong> and look down column D.</p>",
             "sheet": sheet({**SHOP, "D2": "=B2*C2", "D3": "=B3*C3", "D4": "=B4*C4", "D5": "=B5*C5"}, 4, 5, bold=SHOP_HEAD, lock_all=True),
             "after": "<p>The row numbers go 2, 3, 4, 5, the same as the rows the formulas are in. That is what you want.</p>",
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "D2 holds =B2*C2. It is copied and pasted into D4. What does D4 show?",
             "sheet": {"cells": {**SHOP, "D2": "=B2*C2"}, "cols": 4, "rows": 5, "bold": SHOP_HEAD, "target": ["D4"]},
             "options": ["12", "10", "3", "4"],
             "answer": 0, "explain": "In D4 the formula becomes =B4*C4. Paper costs 3 and the quantity is 4, so it shows 3 \u00d7 4 = 12."},
            {"type": "fill", "ask": "Complete the sentences about copy and paste.",
             "code": ["Ctrl + [[C]] copies the selected cell.", "Ctrl + [[V]] pastes it into the cell you pick."],
             "extra": ["X", "P"],
             "explain": "Ctrl + C copies and Ctrl + V pastes. On a Mac you use Command instead of Ctrl."},
            {"type": "code", "title": "Find the mistake: the same row every time",
             "html": "<p>Someone typed <strong>=B2*C2</strong> into every row by hand. So D3, D4 and D5 all show 10, the total for pens.</p>"
                     "<p>Fix D3 to D5 so that each row works out its own total. The easiest way: copy D2 and paste it into D3, D4 and D5.</p>"
                     "<p>You should see <strong>3</strong>, <strong>12</strong> and <strong>8</strong>.</p>",
             "sheet": sheet({**SHOP, "D2": "=B2*C2", "D3": "=B2*C2", "D4": "=B2*C2", "D5": "=B2*C2"}, 4, 5, bold=SHOP_HEAD,
                            open_=rows_of("D", 3, 5), target=rows_of("D", 3, 5)),
             "hint": "Click D2 and copy it. Click D3, paste, then do the same in D4 and D5. Or type =B3*C3 in D3, =B4*C4 in D4 and =B5*C5 in D5.",
             "checks": [val("D3", 3, formula=True, fail=formula_of("D3", "=B3*C3")), val("D4", 12, formula=True, fail=formula_of("D4", "=B4*C4")),
                        val("D5", 8, formula=True, fail=formula_of("D5", "=B5*C5")), refs("D5", 2)],
             "solution": ["D3: =B3*C3", "D4: =B4*C4", "D5: =B5*C5"]},
            {"type": "code", "title": "Your turn: copy a total",
             "html": "<p>Four friends sold cakes on Saturday and Sunday. In <strong>D2</strong>, add up Ana's cakes with a formula that uses cell references. "
                     "Then copy D2 and paste it into <strong>D3</strong>, <strong>D4</strong> and <strong>D5</strong>.</p>"
                     "<p>You should see <strong>10</strong>, <strong>8</strong>, <strong>9</strong> and <strong>10</strong>.</p>",
             "sheet": sheet(sales, 4, 5, bold=["A1", "B1", "C1", "D1"], target=rows_of("D", 2, 5)),
             "hint": "D2 is =B2+C2. Copy it with Ctrl + C, click D3 and paste with Ctrl + V. Do the same for D4 and D5.",
             "checks": [val("D2", 10, formula=True), refs("D2", 2), val("D3", 8, formula=True, fail=formula_of("D3", "=B3+C3")),
                        val("D4", 9, formula=True, fail=formula_of("D4", "=B4+C4")), val("D5", 10, formula=True, fail=formula_of("D5", "=B5+C5"))],
             "solution": ["D2: =B2+C2", "D3: =B3+C3", "D4: =B4+C4", "D5: =B5+C5"]},
        ]})

    # ---------- Lesson 2: The fill handle ----------
    cafe = {"A1": "Drink", "B1": "Price", "C1": "Sold", "D1": "Takings", "A2": "Tea", "B2": "2", "C2": "12", "A3": "Juice", "B3": "3", "C3": "9",
            "A4": "Milk", "B4": "1", "C4": "15", "A5": "Water", "B5": "1", "C5": "20"}   # 24, 27, 15, 20
    months = {"B1": "Jan", "C1": "Feb", "D1": "Mar", "A2": "Books", "B2": "3", "C2": "5", "D2": "2", "A3": "Games", "B3": "4", "C3": "1", "D3": "6", "A4": "Total"}
    games = {"A1": "Game", "B1": "Red", "C1": "Blue", "D1": "Green", "A2": "1", "B2": "5", "C2": "2", "D2": "4", "A3": "2", "B3": "3", "C3": "6", "D3": "4",
             "A4": "3", "B4": "4", "C4": "1", "D4": "5", "A5": "Total"}   # 12, 9, 13
    out.append({
        "id": "the-fill-handle", "title": "The Fill Handle",
        "summary": "Copy a formula down a column or along a row in one go with the fill handle, Fill down and Fill right.",
        "steps": [
            {"type": "learn", "title": "The small square in the corner",
             "html": "<p>Copy and paste works, but with 20 rows it takes a while. The <strong>fill handle</strong> is faster.</p><!--term-->"
                     "<p>When you select a cell, a small square appears at its bottom-right corner. Drag that square down, and Excel copies the cell into every cell you drag over. "
                     "Each copied formula changes its references for its own row, just like paste.</p>"
                     + HOW_FILL +
                     "<p>Try it: click <strong>D2</strong>, then drag its fill handle down to <strong>D5</strong> (or use <strong>Fill down</strong>).</p>",
             "terms": [term("Fill handle")],
             "image": img("fill-handle", "The selected cell D2 has a small green square at its bottom-right corner. The mouse pointer is a plus sign on the square, and it is dragged down to D5. The formula is copied into D3, D4 and D5"),
             "sheet": sheet({**cafe, "D2": "=B2*C2"}, 4, 5, bold=["A1", "B1", "C1", "D1"], target=rows_of("D", 3, 5), widths={"D": 90}),
             "after": "<p>D3 to D5 show <strong>27</strong>, <strong>15</strong> and <strong>20</strong>. Click D5: the formula is <strong>=B5*C5</strong>.</p>",
             "excel": HANDLE_BOX,
             "cheat": [{"code": "Fill handle", "say": "Drag the small square at the corner of a cell to copy it"}]},
            {"type": "quiz", "ask": "Where is the fill handle?",
             "options": ["The small square at the bottom-right corner of the selected cell", "The small arrow at the right-hand side of a column heading cell", "The small box at the left-hand end of the formula bar, above A1", "The small plus button next to the sheet tabs at the bottom edge"],
             "answer": 0, "explain": "The fill handle is the small square at the bottom-right corner of the selected cell. Drag it to copy the cell."},
            {"type": "learn", "title": "Fill down and fill right",
             "html": "<p>You can fill in two main directions:</p>"
                     "<ul><li><strong>Fill down</strong> copies a cell into the cells below it. Use it for a total on every row.</li>"
                     "<li><strong>Fill right</strong> copies a cell into the cells to its right. Use it for a total under every column.</li></ul><!--term--><!--term-->"
                     "<p>In this sheet, <strong>B4</strong> adds up January with =SUM(B2:B3). Click B4, then drag its fill handle right to <strong>D4</strong> (or use <strong>Fill right</strong>).</p>",
             "terms": [term("Fill down"), term("Fill right")],
             "image": img("fill-down-and-right", "Two small sheets. On the left, a formula in D2 is filled down to D5. On the right, the total =SUM(B2:B3) in B4 is filled right to C4 and D4, where it becomes =SUM(C2:C3) and =SUM(D2:D3)"),
             "sheet": sheet({**months, "B4": "=SUM(B2:B3)"}, 4, 4, bold=["B1", "C1", "D1", "A4"], target=["C4", "D4"]),
             "after": "<p>C4 shows <strong>6</strong> and D4 shows <strong>8</strong>. Click D4: the formula is <strong>=SUM(D2:D3)</strong>. Filling right moved the column letters.</p>",
             "excel": FILL_BOX,
             "cheat": [{"code": "Ctrl + D", "say": "Fill down: copy the top cell into the cells below"}, {"code": "Ctrl + R", "say": "Fill right: copy the left cell into the cells to the right"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "D2 holds =B2*C2. You drag its fill handle down to D4. What does D4 show?",
             "sheet": {"cells": {**cafe, "D2": "=B2*C2"}, "cols": 4, "rows": 5, "bold": ["A1", "B1", "C1", "D1"], "target": ["D4"], "widths": {"D": 90}},
             "options": ["15", "24", "27", "16"],
             "answer": 0, "explain": "In D4 the formula becomes =B4*C4. Milk costs 1 and 15 were sold, so it shows 1 \u00d7 15 = 15."},
            {"type": "fill", "ask": "Complete the sentences about filling.",
             "code": ["Drag the fill [[handle]] to copy a formula.", "Ctrl + [[D]] fills down and Ctrl + [[R]] fills right."],
             "extra": ["button", "F"],
             "explain": "You drag the fill handle to copy a formula. Ctrl + D fills down and Ctrl + R fills right."},
            {"type": "code", "title": "Find the mistake: typed answers",
             "html": "<p>Someone worked out the takings for tea and then typed the same answer, <strong>24</strong>, into the rows below. "
                     "Typed answers do not change when the prices or the numbers sold change, and these ones are wrong.</p>"
                     "<p>Fill the formula in <strong>D2</strong> down to <strong>D5</strong>. You should see <strong>27</strong>, <strong>15</strong> and <strong>20</strong>.</p>",
             "sheet": sheet({**cafe, "D2": "=B2*C2", "D3": "24", "D4": "24", "D5": "24"}, 4, 5, bold=["A1", "B1", "C1", "D1"],
                            open_=rows_of("D", 3, 5), target=rows_of("D", 3, 5), widths={"D": 90}),
             "hint": "Click D2 and drag its fill handle down to D5, or use Fill down. You can also select D2 to D5 and press Ctrl + D.",
             "checks": [val("D3", 27, formula=True, fail=formula_of("D3", "=B3*C3")), val("D4", 15, formula=True, fail=formula_of("D4", "=B4*C4")),
                        val("D5", 20, formula=True, fail=formula_of("D5", "=B5*C5")), refs("D3", 2)],
             "solution": ["D3: =B3*C3", "D4: =B4*C4", "D5: =B5*C5"]},
            {"type": "code", "title": "Your turn: fill right",
             "html": "<p>Three teams played three games. In <strong>B5</strong>, add up the Red team's points with SUM. "
                     "Then fill B5 right to <strong>C5</strong> and <strong>D5</strong>.</p>"
                     "<p>You should see <strong>12</strong>, <strong>9</strong> and <strong>13</strong>.</p>",
             "sheet": sheet(games, 4, 5, bold=["A1", "B1", "C1", "D1", "A5"], target=["B5", "C5", "D5"]),
             "hint": "B5 is =SUM(B2:B4). Then drag its fill handle right to D5, or use Fill right.",
             "checks": [fn("B5", "SUM"), val("B5", 12, formula=True), val("C5", 9, formula=True, fail=formula_of("C5", "=SUM(C2:C4)")),
                        fn("D5", "SUM"), val("D5", 13, formula=True, fail=formula_of("D5", "=SUM(D2:D4)"))],
             "solution": ["B5: =SUM(B2:B4)", "C5: =SUM(C2:C4)", "D5: =SUM(D2:D4)"]},
        ]})

    # ---------- Lesson 3: Relative references ----------
    weeks = {"B1": "Week 1", "C1": "Week 2", "A2": "Ana", "B2": "4", "C2": "7", "A3": "Ben", "B3": "6", "C3": "2", "A4": "Cai", "B4": "5", "C4": "8",
             "A5": "Dee", "B5": "3", "C5": "5", "A6": "Total", "B6": "=SUM(B2:B5)"}   # 18, 22
    league = {"A1": "Team", "B1": "Wins", "C1": "Draws", "D1": "Points", "A2": "Lions", "B2": "4", "C2": "1", "A3": "Tigers", "B3": "2", "C3": "3",
              "A4": "Bears", "B4": "3", "C4": "0", "A5": "Wolves", "B5": "1", "C5": "4"}   # 13, 9, 9, 7
    out.append({
        "id": "relative-references", "title": "Relative References",
        "summary": "Find out why a copied formula changes: normal references are relative, so they move with the formula.",
        "steps": [
            {"type": "learn", "title": "References that move",
             "html": "<p>A normal reference such as <strong>B2</strong> is a <strong>relative reference</strong>. Excel does not really remember \u201cB2\u201d. "
                     "It remembers where B2 is compared to the formula: in D2, B2 means \u201ctwo cells to the left, on the same row\u201d.</p><!--term-->"
                     "<p>When you copy the formula down one row, \u201ctwo cells to the left, on the same row\u201d is now B3. So =B2*C2 becomes =B3*C3.</p>"
                     "<p>In this sheet D2 was filled down to D5. Click <strong>Show formulas</strong> and follow the row numbers.</p>",
             "terms": [term("Relative reference")],
             "image": img("relative-references", "The formula =B2*C2 in D2 is filled down. Arrows show it becoming =B3*C3 in D3, =B4*C4 in D4 and =B5*C5 in D5. Each row number goes up by one, the same as the row the formula is in"),
             "sheet": sheet({**SHOP, "D2": "=B2*C2", "D3": "=B3*C3", "D4": "=B4*C4", "D5": "=B5*C5"}, 4, 5, bold=SHOP_HEAD, lock_all=True),
             "after": "<p>This is what makes copying useful: one formula works for every row.</p>",
             "cheat": [{"code": "=B2*C2 \u2192 =B3*C3", "say": "A relative reference moves down one row when the formula moves down one row"}]},
            {"type": "quiz", "ask": "C1 holds =A1+B1. You fill it down to C2. What formula is in C2?",
             "options": ["=A2+B2", "=A1+B1", "=B1+C1", "=A2+B1"],
             "answer": 0, "explain": "The formula moved down one row, so A1 becomes A2 and B1 becomes B2."},
            {"type": "learn", "title": "Copying right changes the letter",
             "html": "<ul><li>Copy a formula <strong>down</strong> and the <strong>row numbers</strong> change: B2 becomes B3.</li>"
                     "<li>Copy it <strong>right</strong> and the <strong>column letters</strong> change: B2 becomes C2.</li></ul>"
                     "<p>In this sheet, <strong>B6</strong> adds up week 1. Fill it right to <strong>C6</strong>, then click C6 and read the formula bar.</p>",
             "sheet": sheet(weeks, 3, 6, bold=["B1", "C1", "A6"], target=["C6"], widths={"B": 90, "C": 90}),
             "after": "<p>C6 holds <strong>=SUM(C2:C5)</strong> and shows 22. Both ends of the range moved one column to the right.</p>",
             "cheat": [{"code": "=SUM(B2:B5) \u2192 =SUM(C2:C5)", "say": "Copied one column right, the letters move one column"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B6 holds =SUM(B2:B5). It is copied into C6. What does C6 show?",
             "sheet": {"cells": weeks, "cols": 3, "rows": 6, "bold": ["B1", "C1", "A6"], "target": ["C6"], "widths": {"B": 90, "C": 90}},
             "options": ["22", "18", "40", "0"],
             "answer": 0, "explain": "In C6 the formula becomes =SUM(C2:C5), so it adds week 2: 7 + 2 + 8 + 5 = 22."},
            {"type": "fill", "ask": "Complete the sentences about relative references.",
             "code": ["A normal reference like B2 is [[relative]].", "Copy it one row down and B2 becomes [[B3]]."],
             "extra": ["absolute", "C2"],
             "explain": "A normal reference is relative. Copied one row down, B2 becomes B3. Copied one column right, it would become C2."},
            {"type": "code", "title": "Find the mistake: one row out",
             "html": "<p>The first formula was typed on the wrong row: D2 holds <strong>=B3*C3</strong>. Then it was filled down, so every row uses the row below it, "
                     "and D5 shows 0 because row 6 is empty.</p>"
                     "<p>Fix <strong>D2</strong> so it uses row 2, then fill it down to D5 again. You should see <strong>10</strong>, <strong>3</strong>, <strong>12</strong> and <strong>8</strong>.</p>",
             "sheet": sheet({**SHOP, "D2": "=B3*C3", "D3": "=B4*C4", "D4": "=B5*C5", "D5": "=B6*C6"}, 4, 6, bold=SHOP_HEAD,
                            open_=rows_of("D", 2, 5), target=rows_of("D", 2, 5)),
             "hint": "Click D2 and type =B2*C2. Then drag the fill handle down to D5, or use Fill down.",
             "checks": [val("D2", 10, formula=True, fail=formula_of("D2", "=B2*C2")), val("D3", 3, formula=True, fail=formula_of("D3", "=B3*C3")),
                        val("D4", 12, formula=True, fail=formula_of("D4", "=B4*C4")), val("D5", 8, formula=True, fail=formula_of("D5", "=B5*C5"))],
             "solution": ["D2: =B2*C2", "D3: =B3*C3", "D4: =B4*C4", "D5: =B5*C5"]},
            {"type": "code", "title": "Your turn: league points",
             "html": "<p>In a football league a win is worth 3 points and a draw is worth 1 point. In <strong>D2</strong>, work out the Lions' points: "
                     "wins times 3, plus draws. Then fill it down to <strong>D5</strong>.</p>"
                     "<p>You should see <strong>13</strong>, <strong>9</strong>, <strong>9</strong> and <strong>7</strong>.</p>",
             "sheet": sheet(league, 4, 5, bold=["A1", "B1", "C1", "D1"], target=rows_of("D", 2, 5), widths={"A": 90}),
             "hint": "D2 is =B2*3+C2. Then fill it down to D5.",
             "checks": [val("D2", 13, formula=True), refs("D2", 2, allow=[3]), val("D3", 9, formula=True, fail=formula_of("D3", "=B3*3+C3")),
                        val("D4", 9, formula=True, fail=formula_of("D4", "=B4*3+C4")), val("D5", 7, formula=True, fail=formula_of("D5", "=B5*3+C5"))],
             "solution": ["D2: =B2*3+C2", "D3: =B3*3+C3", "D4: =B4*3+C4", "D5: =B5*3+C5"]},
        ]})

    # ---------- Lesson 4: Absolute references ----------
    bonus = {"A1": "Player", "B1": "Points", "C1": "Total", "E1": "Bonus", "E2": "5", "A2": "Ana", "B2": "12", "A3": "Ben", "B3": "9", "A4": "Cai", "B4": "15",
             "A5": "Dee", "B5": "7"}   # 17, 14, 20, 12
    out.append({
        "id": "absolute-references", "title": "Absolute References",
        "summary": "See what goes wrong when every row needs the same cell, and fix it with $ signs so the reference stays put.",
        "steps": [
            {"type": "learn", "title": "When copying goes wrong",
             "html": "<p>Sometimes every row must use the <strong>same</strong> cell. Here the tax rate, 10%, is in <strong>E2</strong>. "
                     "The tax on each item is its price times the tax rate, so C2 holds <strong>=B2*E2</strong>.</p>"
                     "<p>C2 was filled down. Click <strong>C3</strong> and read the formula bar.</p>",
             "image": img("copy-without-dollar", "C2 holds =B2*E2 and shows the right tax. When it is filled down, C3 becomes =B3*E3. E3 is empty, so C3 shows 0. The reference to the tax rate moved when it should have stayed on E2"),
             "sheet": sheet({**TAX, "C2": "=B2*E2", "C3": "=B3*E3", "C4": "=B4*E4", "C5": "=B5*E5"}, 5, 5, bold=TAX_HEAD, widths=TAX_W, lock_all=True),
             "after": "<p>C3 holds <strong>=B3*E3</strong>. The price moved to row 3, which is right. But the tax rate moved to E3 too, and E3 is empty. "
                      "An empty cell counts as 0, so the tax shows 0.</p>"},
            {"type": "learn", "title": "Lock it with $",
             "html": "<p>To stop a reference moving, put a <strong>$</strong> sign before its column letter and before its row number: <strong>$E$2</strong>. "
                     "This is an <strong>absolute reference</strong>. It stays the same wherever you copy the formula.</p><!--term--><!--term-->"
                     "<p>Now C2 holds <strong>=B2*$E$2</strong>. When it is filled down, B2 still moves (B3, B4, B5), but $E$2 stays. "
                     "Click C3, C4 and C5 and read each formula.</p>",
             "terms": [term("Absolute reference"), term("Dollar sign ($)")],
             "image": img("absolute-reference", "C2 holds =B2*$E$2. It is filled down to C5. In every row the price reference moves (B3, B4, B5) but $E$2 stays the same, so every row uses the tax rate in E2"),
             "sheet": sheet({**TAX, "C2": "=B2*$E$2", "C3": "=B3*$E$2", "C4": "=B4*$E$2", "C5": "=B5*$E$2"}, 5, 5, bold=TAX_HEAD, widths=TAX_W, lock_all=True),
             "after": "<p>Every row now shows the right tax: 0.8, 1.2, 0.5 and 0.2.</p>",
             "cheat": [{"code": "$E$2", "say": "An absolute reference: it stays E2 when the formula is copied"}]},
            {"type": "learn", "title": "F4 adds the $ signs",
             "html": "<p>In Excel you do not have to type the $ signs. While you type or edit a formula, click on a reference and press <strong>F4</strong>. "
                     "E2 becomes $E$2.</p><!--term-->"
                     "<p>This page has no F4 key, so type the $ signs yourself. Try it: in <strong>C2</strong>, type <strong>=B2*$E$2</strong>, then fill it down to C5.</p>",
             "terms": [term("F4")],
             "image": img("f4-key", "In the formula =B2*E2 the reference E2 is selected. Pressing the F4 key once changes it to $E$2. Pressing F4 again gives other choices, so stop at $E$2"),
             "excel": F4_BOX,
             "sheet": sheet(TAX, 5, 5, bold=TAX_HEAD, widths=TAX_W, target=rows_of("C", 2, 5)),
             "after": "<p>If every row shows a tax and none shows 0, the $ signs are doing their job.</p>",
             "cheat": [{"code": "F4", "say": "Add $ signs to the reference you are editing (Mac: Command + T)"}],
             "remember": REM[4]},
            {"type": "quiz", "ask": "Which reference stays the same when you copy a formula down or across?",
             "options": ["$E$2", "E2", "E3", "#E#2"],
             "answer": 0, "explain": "$E$2 has a $ before the column letter and before the row number, so neither part changes when you copy it."},
            {"type": "quiz", "title": "Predict the result",
             "ask": "C2 holds =B2*$E$2. It is filled down to C5. What does C4 show?",
             "sheet": {"cells": {**TAX, "C2": "=B2*$E$2"}, "cols": 5, "rows": 5, "bold": TAX_HEAD, "target": ["C4"], "widths": TAX_W},
             "options": ["0.5", "0", "5", "#REF!"],
             "answer": 0, "explain": "In C4 the formula becomes =B4*$E$2. The mug costs 5 and the rate is 10%, so it shows 5 \u00d7 0.1 = 0.5."},
            {"type": "fill", "ask": "Complete the sentences about absolute references.",
             "code": ["A reference with $ signs is [[absolute]].", "In Excel, press [[F4]] to add the $ signs."],
             "extra": ["relative", "F2"],
             "explain": "A reference with $ signs, like $E$2, is absolute. F4 adds the $ signs for you in Excel (Command + T on a Mac)."},
            {"type": "code", "title": "Find the mistake: tax of 0",
             "html": "<p>The tax is right for the book, but every other row shows <strong>0</strong>. The formula in C2 was filled down without $ signs, "
                     "so the rows below use E3, E4 and E5, which are empty.</p>"
                     "<p>Change <strong>C2</strong> to use <strong>$E$2</strong>, then fill it down to C5 again. You should see <strong>0.8</strong>, <strong>1.2</strong>, <strong>0.5</strong> and <strong>0.2</strong>.</p>",
             "sheet": sheet({**TAX, "C2": "=B2*E2", "C3": "=B3*E3", "C4": "=B4*E4", "C5": "=B5*E5"}, 5, 5, bold=TAX_HEAD, widths=TAX_W,
                            open_=rows_of("C", 2, 5), target=rows_of("C", 2, 5)),
             "hint": "Click C2 and type =B2*$E$2. Then fill it down to C5.",
             "checks": [absref("C2", "E2"), val("C3", 1.2, formula=True, fail="C3 should show 1.2, the cap's tax. It shows {got}."),
                        val("C4", 0.5, formula=True, fail="C4 should show 0.5, the mug's tax. It shows {got}."),
                        val("C5", 0.2, formula=True, fail="C5 should show 0.2, the pen's tax. It shows {got}."), absref("C5", "E2")],
             "solution": ["C2: =B2*$E$2", "C3: =B3*$E$2", "C4: =B4*$E$2", "C5: =B5*$E$2"]},
            {"type": "code", "title": "Your turn: add a bonus",
             "html": "<p>Every player gets the same bonus, which is in <strong>E2</strong>. In <strong>C2</strong>, add Ana's points and the bonus. "
                     "Use an absolute reference for the bonus, then fill C2 down to <strong>C5</strong>.</p>"
                     "<p>You should see <strong>17</strong>, <strong>14</strong>, <strong>20</strong> and <strong>12</strong>.</p>",
             "sheet": sheet(bonus, 5, 5, bold=["A1", "B1", "C1", "E1"], target=rows_of("C", 2, 5)),
             "hint": "C2 is =B2+$E$2. Then fill it down to C5.",
             "checks": [absref("C2", "E2"), val("C2", 17, formula=True), val("C3", 14, formula=True, fail="C3 should show 14, Ben's points plus the bonus. It shows {got}."),
                        val("C4", 20, formula=True, fail="C4 should show 20, Cai's points plus the bonus. It shows {got}."),
                        val("C5", 12, formula=True, fail="C5 should show 12, Dee's points plus the bonus. It shows {got}.")],
             "solution": ["C2: =B2+$E$2", "C3: =B3+$E$2", "C4: =B4+$E$2", "C5: =B5+$E$2"]},
        ]})

    # ---------- Lesson 5: When to use $ ----------
    money = {"A1": "Item", "B1": "Dollars", "C1": "Pounds", "E1": "Rate", "E2": "0.8", "A2": "Book", "B2": "10", "A3": "Game", "B3": "20",
             "A4": "Snack", "B4": "4", "A5": "Shoes", "B5": "50"}   # x0.8: 8, 16, 3.2, 40; x0.75: 7.5, 15, 3, 37.5
    recipe = {"A1": "Food", "B1": "Each", "C1": "Total", "E1": "People", "E2": "4", "A2": "Pasta", "B2": "100", "A3": "Sauce", "B3": "80",
              "A4": "Cheese", "B4": "20", "A5": "Peas", "B5": "30"}   # 400, 320, 80, 120
    tax_ok = {**TAX, "C2": "=B2*$E$2", "C3": "=B3*$E$2", "C4": "=B4*$E$2", "C5": "=B5*$E$2"}
    out.append({
        "id": "when-to-use-dollar", "title": "When to Use $",
        "summary": "Keep a shared number such as a tax rate or an exchange rate in one input cell, and point every formula at it with $.",
        "steps": [
            {"type": "learn", "title": "One input cell, many formulas",
             "html": "<p>A number that many formulas share, such as a tax rate, should be typed once, in its own cell. That cell is an <strong>input cell</strong>.</p><!--term-->"
                     "<p>Every formula then points at the input cell with $ signs, like <strong>=B2*$E$2</strong>. If the number changes, you change one cell and every answer updates.</p>"
                     "<p>Try it: change the tax rate in <strong>E2</strong> to <strong>20%</strong> and watch column C.</p>",
             "terms": [term("Input cell")],
             "image": img("input-cell", "The tax rate 10% is in E2, the input cell. Arrows go from E2 to the four tax formulas in C2 to C5, which all use $E$2. Change E2 once and all four answers change"),
             "sheet": sheet(tax_ok, 5, 5, bold=TAX_HEAD, widths=TAX_W, open_=["E2"], target=["E2"]),
             "after": "<p>With 20%, the tax doubles: 1.6, 2.4, 1 and 0.4. You did not have to touch a single formula.</p>"},
            {"type": "learn", "title": "Exchange rates",
             "html": "<p>An <strong>exchange rate</strong> says how much of one currency (kind of money) you get for one unit of another. "
                     "Here 1 dollar buys 0.8 pounds, so the price in pounds is the price in dollars times 0.8.</p><!--term-->"
                     "<p>The rate is in the input cell <strong>E2</strong>, and each formula in column C uses <strong>$E$2</strong>. "
                     "Exchange rates change every day, so 0.8 is just an example. Change E2 to <strong>0.75</strong> and watch the pounds update.</p>",
             "terms": [term("Exchange rate")],
             "image": img("exchange-rate", "A book costs 10 dollars. The exchange rate in E2 is 0.8, so the formula =B2*$E$2 shows 8 pounds. Every row uses the same rate in E2"),
             "sheet": sheet({**money, "C2": "=B2*$E$2", "C3": "=B3*$E$2", "C4": "=B4*$E$2", "C5": "=B5*$E$2"}, 5, 5, bold=["A1", "B1", "C1", "E1"],
                            open_=["E2"], target=["E2"], widths={"B": 90, "C": 90}),
             "after": "<p>Use $ for any number that every row shares: a tax rate, an exchange rate, a discount or the number of people.</p>",
             "cheat": [{"code": "=B2*$E$2", "say": "Every copy uses the input cell E2"}],
             "remember": REM[5]},
            {"type": "quiz", "ask": "E2 holds the tax rate and C2 holds =B2*E2. Which reference needs the $ signs before you fill C2 down?",
             "options": ["E2", "B2", "C2", "D2"],
             "answer": 0, "explain": "E2 must stay the same in every row, so it becomes $E$2. B2 must move to B3, B4 and so on, so it stays relative."},
            {"type": "quiz", "ask": "When do you need $ signs in a formula you are going to copy?",
             "options": ["When every copy must use the same cell, such as a tax rate", "When every copy must move down to use the cell in its own row", "When the answer in every copy must be shown as money, such as a price", "When the formula uses a function, such as SUM or AVERAGE"],
             "answer": 0, "explain": "Use $ when every copy of the formula must point at one cell, such as an input cell with a rate in it."},
            {"type": "quiz", "title": "Predict the result",
             "ask": "C3 holds =B3*$E$2. The tax rate in E2 is changed to 20%. What does C3 show now?",
             "sheet": {"cells": {**tax_ok, "E2": "20%"}, "cols": 5, "rows": 5, "bold": TAX_HEAD, "target": ["C3"], "widths": TAX_W},
             "options": ["2.4", "1.2", "12", "0"],
             "answer": 0, "explain": "The cap costs 12 and the new rate is 20%, so C3 shows 12 \u00d7 0.2 = 2.4."},
            {"type": "fill", "ask": "Complete the sentences about input cells.",
             "code": ["Put a shared number in an [[input]] cell.", "Change it [[once]] and every answer updates."],
             "extra": ["output", "twice"],
             "explain": "A shared number goes in an input cell. Change it once and every formula that uses it updates."},
            {"type": "code", "title": "Find the mistake: a typed rate",
             "html": "<p>The exchange rate has changed to <strong>0.75</strong>, and E2 shows the new rate. But the pounds did not change, "
                     "because every formula has the old rate, 0.8, typed into it.</p>"
                     "<p>Change <strong>C2</strong> to use the input cell with $ signs, then fill it down to C5. "
                     "You should see <strong>7.5</strong>, <strong>15</strong>, <strong>3</strong> and <strong>37.5</strong>.</p>",
             "sheet": sheet({**money, "E2": "0.75", "C2": "=B2*0.8", "C3": "=B3*0.8", "C4": "=B4*0.8", "C5": "=B5*0.8"}, 5, 5, bold=["A1", "B1", "C1", "E1"],
                            open_=rows_of("C", 2, 5), target=rows_of("C", 2, 5), widths={"B": 90, "C": 90}),
             "hint": "Click C2 and type =B2*$E$2. Then fill it down to C5.",
             "checks": [refs("C2", 2), absref("C2", "E2"), val("C3", 15, formula=True, fail="C3 should show 15, which is 20 \u00d7 0.75. It shows {got}."),
                        val("C4", 3, formula=True, fail="C4 should show 3, which is 4 \u00d7 0.75. It shows {got}."),
                        val("C5", 37.5, formula=True, fail="C5 should show 37.5, which is 50 \u00d7 0.75. It shows {got}."), absref("C5", "E2")],
             "solution": ["C2: =B2*$E$2", "C3: =B3*$E$2", "C4: =B4*$E$2", "C5: =B5*$E$2"]},
            {"type": "code", "title": "Your turn: cook for more people",
             "html": "<p>Column B shows how many grams of each food one person needs. The number of people is in the input cell <strong>E2</strong>. "
                     "In <strong>C2</strong>, work out the total grams of pasta, then fill it down to <strong>C5</strong>.</p>"
                     "<p>You should see <strong>400</strong>, <strong>320</strong>, <strong>80</strong> and <strong>120</strong>.</p>",
             "sheet": sheet(recipe, 5, 5, bold=["A1", "B1", "C1", "E1"], target=rows_of("C", 2, 5)),
             "hint": "C2 is =B2*$E$2. Then fill it down to C5.",
             "checks": [absref("C2", "E2"), val("C2", 400, formula=True), val("C3", 320, formula=True, fail="C3 should show 320, which is 80 \u00d7 4. It shows {got}."),
                        val("C4", 80, formula=True, fail="C4 should show 80, which is 20 \u00d7 4. It shows {got}."),
                        val("C5", 120, formula=True, fail="C5 should show 120, which is 30 \u00d7 4. It shows {got}.")],
             "solution": ["C2: =B2*$E$2", "C3: =B3*$E$2", "C4: =B4*$E$2", "C5: =B5*$E$2"]},
        ]})

    # ---------- Lesson 6: Quiz and project ----------
    price = {"A1": "Item", "B1": "Price", "C1": "Tax", "D1": "Total", "E1": "Tax rate", "E2": "10%",
             "A2": "Pen", "B2": "2", "A3": "Notebook", "B3": "4", "A4": "Ruler", "B4": "1.5", "A5": "Bag", "B5": "25", "A6": "Calculator", "B6": "12.5", "A7": "Total"}
    # tax 0.2, 0.4, 0.15, 2.5, 1.25 (4.5); totals 2.2, 4.4, 1.65, 27.5, 13.75 (49.5); prices 45. At 20%: tax 9, total 54
    out.append({
        "id": "section-4-quiz-and-project", "title": "Quiz and Project: Price List with Sales Tax",
        "summary": "Check what you learned in Section 4, then build a price list with sales tax by filling formulas, first here on the page and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 4 in a nutshell",
             "html": "<ul><li><strong>Copy and paste</strong> (Ctrl + C, Ctrl + V) or the <strong>fill handle</strong> copies a formula to other cells.</li>"
                     "<li><strong>Fill down</strong> (Ctrl + D) copies into the cells below. <strong>Fill right</strong> (Ctrl + R) copies into the cells to the right.</li>"
                     "<li>Normal references are <strong>relative</strong>: copied down, B2 becomes B3. Copied right, B2 becomes C2.</li>"
                     "<li>An <strong>absolute reference</strong> such as <strong>$E$2</strong> stays the same. In Excel, <strong>F4</strong> adds the $ signs.</li>"
                     "<li>Put a shared number, like a tax rate, in an <strong>input cell</strong> and use $ to point at it.</li></ul>"
                     "<p>Answer the questions below, then build the project.</p>"},
            {"type": "quiz", "ask": "D2 holds =B2*C2. You fill it down to D3. What formula is in D3?",
             "options": ["=B3*C3", "=B2*C2", "=B3*C2", "=C2*D2"],
             "answer": 0, "explain": "Filled down one row, both relative references move down one row: =B3*C3."},
            {"type": "quiz", "ask": "What is the fill handle?",
             "options": ["The small square at the bottom-right corner of the selected cell", "The small arrow at the right-hand side of a column heading cell", "The small box at the left-hand end of the formula bar, above A1", "The thin bar at the top of the window that holds the Save button"],
             "answer": 0, "explain": "The fill handle is the small square at the bottom-right corner of the selected cell. You drag it to copy."},
            {"type": "quiz", "ask": "Which shortcut fills the selected cells down in Excel for Windows?",
             "options": ["Ctrl + D", "Ctrl + R", "Ctrl + F", "Ctrl + V"],
             "answer": 0, "explain": "Ctrl + D fills down. Ctrl + R fills right. Ctrl + V pastes and Ctrl + F finds."},
            {"type": "quiz", "ask": "B5 holds =SUM(B2:B4). You fill it right to C5. What formula is in C5?",
             "options": ["=SUM(C2:C4)", "=SUM(B2:B4)", "=SUM(B3:B5)", "=SUM(C3:C5)"],
             "answer": 0, "explain": "Filled one column right, the column letters move: B becomes C. The row numbers stay the same."},
            {"type": "quiz", "ask": "Which reference stays the same when you fill a formula down?",
             "options": ["$E$2", "E2", "B2", "E3"],
             "answer": 0, "explain": "$E$2 is absolute, so it stays the same. E2, B2 and E3 are relative and move."},
            {"type": "quiz", "ask": "Which key adds $ signs to a reference while you edit a formula in Excel for Windows?",
             "options": ["F4", "F2", "F1", "F9"],
             "answer": 0, "explain": "F4 adds the $ signs. On a Mac, use Command + T."},
            {"type": "quiz", "ask": "A tax column shows the right answer on the first row and 0 on every row below it. What is the most likely mistake?",
             "options": ["The tax rate reference needs $ signs", "The prices are typed as text", "The column is too narrow", "The formula needs brackets"],
             "answer": 0, "explain": "Without $ signs, the copies point at the empty cells below the tax rate, which count as 0. Use $E$2."},
            {"type": "quiz", "ask": "When you copy =B2+C2 one row down, it stays =B2+C2.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. B2 and C2 are relative references, so the copy one row down becomes =B3+C3."},
            {"type": "fill", "ask": "Complete the sentences about copying.",
             "code": ["Drag the fill [[handle]] to copy a formula.", "Or select the cells and press Ctrl + [[D]] to fill down."],
             "extra": ["box", "R"],
             "explain": "You can drag the fill handle, or select the cells and press Ctrl + D to fill down."},
            {"type": "fill", "ask": "Complete the sentences about references.",
             "code": ["A reference like E2 is [[relative]] and moves when you copy it.", "A reference like $E$2 is [[absolute]] and stays the same."],
             "extra": ["fixed", "moving"],
             "explain": "E2 is relative and moves. $E$2 is absolute and stays the same."},
            {"type": "code", "project": True, "title": "Project: Price list with sales tax",
             "html": "<p>A shop needs a price list with <strong>sales tax</strong>: extra money added to each price. The tax rate, 10%, is in the input cell <strong>E2</strong>.</p>"
                     "<ul><li><strong>C2</strong>, the pen's tax: the price times the tax rate. Use <strong>$E$2</strong>. Fill it down to C6.</li>"
                     "<li><strong>D2</strong>, the pen's total: the price plus the tax. Fill it down to D6.</li>"
                     "<li><strong>B7</strong>, the total of all prices: use SUM. Fill it right to C7 and D7.</li></ul>"
                     "<p>You should see tax of <strong>0.2</strong> for the pen and <strong>1.25</strong> for the calculator, and totals of <strong>45</strong>, <strong>4.5</strong> and <strong>49.5</strong> in row 7.</p>"
                     "<p>Then ask \u201cwhat if?\u201d: change E2 to <strong>20%</strong>. The total tax becomes 9 and the grand total 54. Put it back to 10% before you submit.</p>",
             "sheet": sheet(price, 5, 7, bold=["A1", "B1", "C1", "D1", "E1", "A7"],
                            open_=["E2"], target=rows_of("C", 2, 6) + rows_of("D", 2, 6) + ["B7", "C7", "D7"], widths={"A": 100, "E": 90}),
             "hint": "C2 is =B2*$E$2 and D2 is =B2+C2. Fill both down to row 6. B7 is =SUM(B2:B6): fill it right to D7.",
             "checks": [val("E2", 0.1, fail="Put the tax rate in E2 back to 10% before you submit. It shows {got}."),
                        absref("C2", "E2"), val("C2", 0.2, formula=True, label="C2 shows 0.2"),
                        val("C4", 0.15, formula=True, fail="C4 should show 0.15, the ruler's tax. It shows {got}."),
                        val("C6", 1.25, formula=True, fail="C6 should show 1.25, the calculator's tax. It shows {got}."), absref("C6", "E2"),
                        val("D2", 2.2, formula=True, label="D2 shows 2.2"), refs("D2", 2),
                        val("D5", 27.5, formula=True, fail="D5 should show 27.5, the bag's price plus tax. It shows {got}."),
                        val("D6", 13.75, formula=True, fail="D6 should show 13.75, the calculator's price plus tax. It shows {got}."),
                        fn("B7", "SUM"), val("B7", 45, formula=True, label="B7 shows 45"),
                        val("C7", 4.5, formula=True, fail="C7 should show 4.5, the total tax. Fill B7 right. It shows {got}."),
                        val("D7", 49.5, formula=True, fail="D7 should show 49.5, the grand total. Fill B7 right. It shows {got}.")],
             "solution": ["C2: =B2*$E$2", "C3: =B3*$E$2", "C4: =B4*$E$2", "C5: =B5*$E$2", "C6: =B6*$E$2",
                          "D2: =B2+C2", "D3: =B3+C3", "D4: =B4+C4", "D5: =B5+C5", "D6: =B6+C6",
                          "B7: =SUM(B2:B6)", "C7: =SUM(C2:C6)", "D7: =SUM(D2:D6)"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and build the same price list in the real program.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click <strong>C2</strong> and type <strong>=B2*E2</strong>. Before you press Enter, click on E2 in the formula bar and press <kbd>F4</kbd> "
                     "(on a Mac, <kbd>Command</kbd> + <kbd>T</kbd>) to make it <strong>$E$2</strong>. Press <kbd>Enter</kbd>.</li>"
                     "<li>Click C2 again. Point at the fill handle until the pointer is a thin plus sign, then double-click it. Excel fills down to C6.</li>"
                     "<li>Click <strong>D2</strong>, type <strong>=B2+C2</strong>, press <kbd>Enter</kbd>, then double-click its fill handle.</li>"
                     "<li>Click <strong>B7</strong> and use <strong>AutoSum</strong> (<kbd>Alt</kbd> + <kbd>=</kbd>). Then drag its fill handle right to D7.</li>"
                     "<li>Click a few cells and read the formula bar: the price moves, but $E$2 stays the same.</li>"
                     "<li>Ask \u201cwhat if?\u201d: change E2 to 20% and watch every tax and total change.</li>"
                     "<li>Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "remember": REM[6]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    from make_excel_section1 import balance_first
    balance_first(data["lessons"], 4)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-4.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-4.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
