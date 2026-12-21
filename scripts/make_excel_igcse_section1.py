"""Builds content/excel-igcse/section-1.json (Excel for IGCSE ICT, Section 1 Spreadsheet Models). Run: python3 scripts/make_excel_igcse_section1.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes1.py. Practice files: scripts/make_excel_igcse_practice.py.

Same engine and rules as Excel Basic (see scripts/make_excel_section1.py). All data and tasks are original: they follow the style of the IGCSE ICT
spreadsheet exam (exact cell references, "Save as...", exam tip box) and use no text or files from any booklet.
New sheet options (js/excel-course.js): "insdel": true (Insert and Delete Row and Column buttons, solution lines "Insert row 3", "Delete column C") and
"csv": "NAME.CSV" (a CSV file just opened; solution line "Save as xlsx"; check file_type "xlsx").
Menu paths and shortcuts checked on Microsoft support pages (22 Dec 2026): Keyboard shortcuts in Excel (Ctrl + Shift + Plus opens Insert, Ctrl + Minus opens
Delete), Insert or delete rows and columns in Excel (Home > Insert > Insert Sheet Rows; a row goes in above, a column to the left; Control-click on a Mac),
Import or export text (.txt or .csv) files and Save a workbook to text format (CSV keeps no formatting; opening a .csv leaves it a .csv until you Save As)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, text as _text, fix  # noqa: E402
from make_excel_section2 import val, refs  # noqa: E402
from make_excel_section3 import fn  # noqa: E402
from make_excel_section4 import absref, F4_BOX  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-igcse"


def img(name, alt, w=640, h=480):
    return {"src": f"excel-igcse/{name}.svg", "alt": alt, "width": w, "height": h}


def text(cell, word):
    """The cell holds exactly this text (or is empty, with word "")."""
    return fix(_text(cell, word))


def filetype(label="The file is saved as .xlsx", fail="Click Save As .xlsx. The file is still a CSV file, so it cannot keep formulas."):
    return fix(chk("file_type", "A1", label, fail, is_="xlsx"))


# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Spreadsheet model": ("A spreadsheet set up with formulas, so changing one number updates the results.", None, None),
    "What-if analysis": ("Changing an input to see how the results change.", "What if the price goes up by 50 cents?", None),
    "Variable": ("A value in the model that you can change, such as a price or a number sold.", "Price in B1", "B1"),
    "Formula": ("A sum you type in a cell. It always starts with =.", "=B1+B2", None),
    "Operator": ("A sign that tells Excel what to do with numbers: + - * / ^", None, None),
    "Power (^)": ("Multiplies a number by itself that many times.", "=2^3 is 8", "=2^3"),
    "BIDMAS": ("The order of work: Brackets, Indices (powers), Division and Multiplication, Addition and Subtraction.", None, None),
    "Absolute reference": ("A cell reference with $ signs, so it does not change when you copy the formula.", "$B$1", "$B$1"),
    "Function": ("A ready-made calculation with a name, such as SUM.", "=SUM(B1:B3)", "SUM"),
    "Insert": ("Adds blank cells, a row or a column. The cells next to it move over to make space.", None, None),
    "Delete": ("Removes cells, a row or a column. The cells next to it move in to fill the gap.", None, None),
    "Data entry error": ("A mistake made when typing data in, such as a wrong digit, a wrong spelling or a missed row.", None, None),
    "Proofread": ("Read your work and compare it with the original, cell by cell, to find mistakes.", None, None),
    "CSV file": ("A plain text file with commas between the cells. It holds values only.", "Pens,5,0.8", None),
    ".xlsx file": ("An Excel workbook. It keeps formulas, formatting and several sheets.", None, None),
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
    1: ["A model uses formulas, so the results update when you change a number.", "What-if analysis means changing one input and watching the results."],
    2: ["A formula starts with = and uses cell references, not typed numbers.",
        "Brackets first, then powers, then \u00d7 and \u00f7, then + and \u2212. The same level goes left to right.",
        "Lock a value that never changes with $ (or F4), so it stays put when you copy.",
        "A function is a named calculation, such as SUM, that you can use inside a formula."],
    3: ["Insert puts a new row above, or a new column to the left of, the one you picked.",
        "Delete removes the cells themselves. The Delete key only clears what is inside.",
        "Formulas follow their cells. If you delete a cell a formula needs, it shows #REF!."],
    4: ["In an exam, type the data exactly as given: same spelling, same numbers, same cells.", "Add no extra formatting unless the question asks."],
    5: ["A CSV file has no formulas and no formatting.", "Open the CSV, then Save As .xlsx before you add formulas."],
    6: ["\u201cThe fun run\u201d uses a model, formulas, insert, a CSV file and exact typing from this section."],
}

# "In Excel" and "Exam tip" boxes
INSERT_BOX = {"path": "Home > Cells > Insert > Insert Sheet Rows (or Insert Sheet Columns)", "win": "Ctrl + Shift + +",
              "mouse": "right-click the row number (or column letter), then click <strong>Insert</strong>. On a Mac, hold <kbd>Control</kbd> and click it.",
              "note": "Select the whole row first, by clicking its number. The new row goes <strong>above</strong> it. A new column goes to the <strong>left</strong>. "
                      "If you select just one cell, the shortcut opens a box that asks what to insert."}
DELETE_BOX = {"path": "Home > Cells > Delete > Delete Sheet Rows (or Delete Sheet Columns)", "win": "Ctrl + -",
              "mouse": "right-click the row number (or column letter), then click <strong>Delete</strong>. On a Mac, hold <kbd>Control</kbd> and click it.",
              "note": "Do not mix this up with the <kbd>Delete</kbd> key, which only clears what is inside the cells."}
CSV_OPEN_BOX = {"path": "File > Open > Browse, then choose the .csv file",
                "note": "Excel opens a CSV file straight away, with each comma starting a new cell. The title bar still shows the name ending in <strong>.csv</strong>, so it is still a CSV file."}
SAVEAS_BOX = {"path": "File > Save As > Browse, then choose Excel Workbook (*.xlsx) in the Save as type box",
              "note": "Give the file the name the question asks for. Save as .xlsx <strong>before</strong> you add formulas or formatting, because a CSV file cannot keep them."}
EXAM_ACCURACY = {"exam": True, "title": "Exam tip: copy the data exactly",
                 "note": "Marks are given for data that matches the question paper. Type each name and number exactly as given, in the cells the question names. "
                         "Do not add colours, borders or bold unless a question asks. When you finish, <strong>proofread</strong>: tick off every cell against the paper."}
EXAM_FILE = {"exam": True, "title": "Exam tip: save often, in the right file type",
             "note": "Save as .xlsx straight after opening a CSV file. Use the file name the question gives, and press <kbd>Ctrl</kbd> + <kbd>S</kbd> now and then (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>)."}
EXAM_TASK = {"exam": True, "title": "Exam tip: do the steps in order",
             "note": "Exam tasks give each step a cell reference. After you insert a row, cells below it move down, so check the new cell references before you type formulas."}


def lessons():
    out = []

    # ---------- Lesson 1: What a spreadsheet model is ----------
    disco = {"A1": "Ticket price", "B1": "4", "A2": "Tickets sold", "B2": "30", "A3": "Income", "B3": "=B1*B2"}
    out.append({
        "id": "what-a-spreadsheet-model-is", "title": "What a Spreadsheet Model Is",
        "summary": "See how a spreadsheet model uses formulas, so you can change a number and watch every result update.",
        "steps": [
            {"type": "learn", "title": "A spreadsheet that works things out",
             "html": "<p>In Excel Basic you typed formulas into cells. Now you put them to work. A <strong>spreadsheet model</strong> is a spreadsheet set up with formulas that copy a real situation, such as a school disco, a shop or a phone plan.</p><!--term-->"
                     "<p>A model has three parts. You type the <strong>inputs</strong> (numbers such as a price). The <strong>formulas</strong> work with them. The <strong>results</strong> (such as the money you make) show in other cells.</p>",
             "terms": [term("Spreadsheet model")],
             "image": img("model-what-if", "A model drawn as three boxes: inputs (a price of 4 and 30 sold), a formula (price times sold), and a result (an income of 120). Below, a what-if: changing the price to 5 makes the income 150"),
             "after": "<p>People use models to plan before they spend any money. A club can test ticket prices on a computer first, which is much cheaper than getting the price wrong at the real event.</p>"},
            {"type": "quiz", "ask": "What makes a spreadsheet a model?",
             "options": ["Formulas work out the results from numbers you can change", "It uses a lot of colours and borders", "It has more than one hundred rows of data", "It was made on a school computer"],
             "answer": 0, "explain": "A model has formulas that work out the results from inputs. Change an input and the results update. Colours, size and where it was made do not matter."},
            {"type": "learn", "title": "Ask \u201cwhat if?\u201d",
             "html": "<p>This model works out the income from a school disco. The two numbers you can change are the <strong>variables</strong>: the ticket price in <strong>B1</strong> and the tickets sold in <strong>B2</strong>.</p><!--term-->"
                     "<p>Changing a variable to see what happens is called <strong>what-if analysis</strong>.</p><!--term-->"
                     "<p>Try it: change the price in B1 to <strong>5</strong> and press <kbd>Enter</kbd>. Then try a price of 6 and a different number of tickets.</p>",
             "terms": [term("Variable"), term("What-if analysis")],
             "sheet": {"cells": disco, "cols": 3, "rows": 4, "bold": ["A1", "B1", "A3", "B3"], "open": ["B1", "B2"], "target": ["B3"]},
             "after": "<p>You never typed the income. Cell B3 holds the formula <strong>=B1*B2</strong>, so the answer changes by itself. Use <strong>Show formulas</strong> to look at it.</p>",
             "cheat": [{"code": "=B1*B2", "say": "A model formula: price times tickets sold"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this model, B3 multiplies B1 and B2. If you change B1 to 5 and leave B2 at 30, what will B3 show?",
             "sheet": {"cells": disco, "cols": 3, "rows": 4, "bold": ["A1", "B1", "A3", "B3"], "target": ["B3"]},
             "options": ["150", "120", "35", "It stays at 120 until you type it again"],
             "answer": 0, "explain": "5 \u00d7 30 = 150. The formula works out the income again as soon as B1 changes."},
            {"type": "fill", "ask": "Complete the sentences about models.",
             "code": ["A [[model]] uses formulas.", "When you change a [[variable]],", "the results [[update]]."],
             "extra": ["title", "total"],
             "explain": "A model uses formulas. When you change a variable, such as a price, the results update by themselves."},
            {"type": "code", "title": "Find the mistake: a typed result",
             "html": "<p>Someone typed the income <strong>120</strong> into <strong>B3</strong> instead of using a formula. It will not change when the price changes.</p>"
                     "<p>Type the formula <strong>=B1*B2</strong> in B3.</p>",
             "sheet": {"cells": disco | {"B3": "120"}, "cols": 3, "rows": 4, "bold": ["A1", "B1", "A3", "B3"], "open": ["B3"], "target": ["B3"]},
             "hint": "Click B3, type =B1*B2 and press Enter. Click the cells instead of typing the references if you like.",
             "checks": [val("B3", 120, formula=True, label="B3 shows 120 and is a formula", fail="B3 should hold a formula that shows 120. It has {got}."), refs("B3", 2)],
             "solution": ["B3: =B1*B2"]},
            {"type": "code", "title": "Your turn: ask what if",
             "html": "<p>The disco costs <strong>90</strong> to run (the cost is in B4), and B5 works out the profit. At a price of 3 the club makes a loss of 0.</p>"
                     "<p>Change the ticket price in <strong>B1</strong> so that the profit in <strong>B5</strong> shows <strong>110</strong>.</p>",
             "sheet": {"cells": {"A1": "Ticket price", "B1": "3", "A2": "Tickets sold", "B2": "50", "A3": "Income", "B3": "=B1*B2", "A4": "Costs", "B4": "90", "A5": "Profit", "B5": "=B3-B4"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A3", "B3", "A5", "B5"], "open": ["B1"], "target": ["B1"]},
             "hint": "Profit is income minus costs. You need an income of 200, which is 4 for each of the 50 tickets.",
             "checks": [val("B1", 4), val("B5", 110, label="B5 shows 110")],
             "solution": ["B1: 4"]},
        ]})

    # ---------- Lesson 2: Quick recap ----------
    out.append({
        "id": "quick-recap-formulas", "title": "Quick Recap: Formulas You Need",
        "summary": "A quick recap of formulas, brackets and powers, locking a value with $, and the difference between a formula and a function.",
        "steps": [
            {"type": "learn", "title": "Formulas and operators",
             "html": "<p>This lesson recaps what you need for the rest of the course. You can finish it in a few minutes. If a part feels new, the Excel Basic course covers it step by step (look for the links on the course start page).</p>"
                     "<p>A <strong>formula</strong> starts with <strong>=</strong>. It uses cell references such as B1, not typed numbers, so it keeps working when a number changes.</p><!--term-->"
                     "<p>The signs between the references are <strong>operators</strong>: <strong>+</strong> add, <strong>-</strong> subtract, <strong>*</strong> multiply, <strong>/</strong> divide and <strong>^</strong> power.</p><!--term-->",
             "terms": [term("Formula"), term("Operator")],
             "sheet": {"cells": {"A1": "Pens", "B1": "2", "A2": "Ruler", "B2": "3", "A3": "Total", "B3": "=B1+B2"}, "cols": 3, "rows": 4, "bold": ["A3", "B3"], "open": ["B1", "B2"], "target": ["B3"]},
             "after": "<p>Change B1 or B2 and watch B3. It is a tiny model.</p>",
             "cheat": [{"code": "=B1+B2", "say": "Add two cells"}, {"code": "*  /  ^", "say": "Multiply, divide, power"}]},
            {"type": "quiz", "ask": "Which of these is a formula that adds the numbers in B2 and B3?",
             "options": ["=B2+B3", "B2+B3", "=B2B3", "+B2 and B3"],
             "answer": 0, "explain": "A formula starts with =. Then come the cell references with the + operator between them."},
            {"type": "learn", "title": "Brackets and powers: BIDMAS",
             "html": "<p>The <strong>power</strong> operator <strong>^</strong> multiplies a number by itself. So <strong>=2^3</strong> is 2 \u00d7 2 \u00d7 2, which is 8.</p><!--term-->"
                     "<p>When a formula has more than one operator, Excel follows <strong>BIDMAS</strong>.</p><!--term-->"
                     "<p>Brackets first, then powers, then multiply and divide, then add and subtract. When two operators are on the same level, Excel works from left to right.</p>",
             "terms": [term("Power (^)"), term("BIDMAS")],
             "image": img("order-of-operations-bidmas", "The order Excel works in: brackets first, then powers, then multiply and divide, then add and subtract, working left to right at the same level. The example =2+3*2^2 gives 14"),
             "sheet": {"cells": {"A1": "No brackets", "B1": "=2+3*4", "A2": "With brackets", "B2": "=(2+3)*4", "A3": "A power", "B3": "=2^3"}, "cols": 3, "rows": 4, "bold": ["B1", "B2", "B3"], "lock_all": True},
             "after": "<p>Use <strong>Show formulas</strong> to compare. Brackets change the answer from 14 to 20.</p>",
             "cheat": [{"code": "( )", "say": "Brackets are worked out first"}, {"code": "^", "say": "Power: 2^3 is 8"}],
             "remember": REM[2][:2]},
            {"type": "quiz", "title": "Predict the result", "ask": "What does the formula =2+3*2^2 give?",
             "options": ["14", "20", "64", "10"],
             "answer": 0, "explain": "Powers first: 2^2 is 4. Then multiply: 3 \u00d7 4 is 12. Then add: 2 + 12 is 14."},
            {"type": "learn", "title": "Lock a value with $",
             "html": "<p>A model often has one number that every row uses, such as a rate. Put it in its own cell. When you copy the formula down, a normal reference such as B1 moves down too, and the answers go wrong.</p>"
                     "<p>An <strong>absolute reference</strong> has $ signs, such as <strong>$B$1</strong>. It stays on B1 wherever you copy the formula.</p><!--term-->",
             "terms": [term("Absolute reference")],
             "image": img("lock-the-rate", "A small sheet with a rate of 0.8 in B1 and three prices. The sale formulas in column C are =B4*$B$1, =B5*$B$1 and =B6*$B$1, so the rate cell stays the same when the formula is copied down"),
             "excel": F4_BOX,
             "after": "<p>The sale price is the price times the rate. Look at the formulas with <strong>Show formulas</strong>: every one ends with $B$1.</p>",
             "sheet": {"cells": {"A1": "Rate", "B1": "0.8", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Pens", "B4": "20", "C4": "=B4*$B$1", "A5": "Ruler", "B5": "30", "C5": "=B5*$B$1", "A6": "Bag", "B6": "50", "C6": "=B6*$B$1"},
                       "cols": 4, "rows": 7, "bold": ["A3", "B3", "C3"], "open": ["B1"], "target": ["C4", "C5", "C6"]},
             "cheat": [{"code": "$B$1", "say": "Always B1, even when copied"}, {"code": "F4", "say": "Adds the $ signs (Mac: Command + T)"}],
             "remember": REM[2][2:3]},
            {"type": "quiz", "ask": "Column B has prices from B4 down. B1 holds a rate. Which formula in C4 can be copied down and still use the rate in B1?",
             "options": ["=B4*$B$1", "=B4*B1", "=B$4*B1", "=$B4*B1"],
             "answer": 0, "explain": "$B$1 has a $ before the column and before the row, so it stays on B1. In the other formulas B1 moves down when the formula is copied."},
            {"type": "learn", "title": "Formula or function?",
             "html": "<p>A <strong>function</strong> is a ready-made calculation with a name, such as <strong>SUM</strong>. You write the name, then the cells in brackets.</p><!--term-->"
                     "<p>All of these add up B1, B2 and B3. Only the second one uses a function:</p>"
                     "<ul><li><strong>=B1+B2+B3</strong> is a formula with operators.</li><li><strong>=SUM(B1:B3)</strong> is a formula that uses the function SUM.</li></ul>"
                     "<p>In an exam, read the question. If it says <em>use a function</em>, a formula with only + signs will not earn the mark.</p>",
             "terms": [term("Function")],
             "sheet": {"cells": {"A1": "Pens", "B1": "2", "A2": "Ruler", "B2": "3", "A3": "Bag", "B3": "5", "A4": "Plus signs", "B4": "=B1+B2+B3", "A5": "A function", "B5": "=SUM(B1:B3)"},
                       "cols": 3, "rows": 6, "bold": ["A4", "B4", "A5", "B5"], "open": ["B1", "B2", "B3"], "target": ["B4", "B5"]},
             "cheat": [{"code": "=SUM(B1:B3)", "say": "A function: adds the range B1 to B3"}],
             "remember": REM[2][3:]},
            {"type": "quiz", "ask": "Which of these uses a function?",
             "options": ["=SUM(B1:B3)", "=B1+B2+B3", "=B1*2", "=(B1+B2)^2"],
             "answer": 0, "explain": "SUM is a function: it has a name and cells in brackets. The others only use operators and cell references."},
            {"type": "fill", "ask": "Complete the sentences about the order of work.",
             "code": ["In =2+3*4 Excel multiplies [[3*4]] first,", "so the answer is [[14]]."],
             "extra": ["2+3", "20"],
             "explain": "Multiply comes before add. 3 \u00d7 4 is 12, and 2 + 12 is 14. Brackets, as in =(2+3)*4, would give 20."},
            {"type": "code", "title": "Find the mistake: the rate moved",
             "html": "<p>Sale prices should be the price times the rate in <strong>B1</strong> (0.8). The formulas were copied down without $ signs, so they use the wrong cells.</p>"
                     "<p>Retype the formulas in <strong>C4</strong>, <strong>C5</strong> and <strong>C6</strong> with <strong>$B$1</strong>.</p>",
             "sheet": {"cells": {"A1": "Rate", "B1": "0.8", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Pens", "B4": "20", "C4": "=B4*B1", "A5": "Ruler", "B5": "30", "C5": "=B5*B2", "A6": "Bag", "B6": "50", "C6": "=B6*B3"},
                       "cols": 4, "rows": 7, "bold": ["A3", "B3", "C3"], "open": ["C4", "C5", "C6"], "target": ["C4", "C5", "C6"]},
             "hint": "In C4 type =B4*$B$1. Do the same in C5 and C6, changing only the first reference. Press F4 after B1 to add the $ signs.",
             "checks": [val("C4", 16), val("C5", 24), val("C6", 40), absref("C4", "B1"), absref("C5", "B1"), absref("C6", "B1")],
             "solution": ["C4: =B4*$B$1", "C5: =B5*$B$1", "C6: =B6*$B$1"]},
            {"type": "code", "title": "Your turn: a room",
             "html": "<p>A room is <strong>4</strong> m wide (B1) and <strong>3</strong> m high (B2). Type two formulas:</p>"
                     "<ul><li><strong>B3</strong>: the area, which is width \u00d7 height.</li><li><strong>B4</strong>: the perimeter, which is (width + height) \u00d7 2. Use brackets.</li></ul>",
             "sheet": {"cells": {"A1": "Width", "B1": "4", "A2": "Height", "B2": "3", "A3": "Area", "A4": "Perimeter"}, "cols": 3, "rows": 5, "bold": ["A3", "A4"], "target": ["B3", "B4"]},
             "hint": "B3 is =B1*B2. B4 is =(B1+B2)*2, with brackets so the addition is done first.",
             "checks": [val("B3", 12, formula=True), refs("B3", 2), val("B4", 14, formula=True), refs("B4", 2, allow=[2])],
             "solution": ["B3: =B1*B2", "B4: =(B1+B2)*2"]},
        ]})

    # ---------- Lesson 3: Insert and delete ----------
    stock = {"A1": "Item", "B1": "Qty", "A2": "Pens", "B2": "5", "A3": "Ruler", "B3": "2", "A4": "Paper", "B4": "4", "A5": "Total", "B5": "=SUM(B2:B4)"}
    out.append({
        "id": "insert-and-delete", "title": "Insert and Delete Cells, Rows and Columns",
        "summary": "Add a row or column to a table, remove one you do not need, and see how formulas follow their cells.",
        "steps": [
            {"type": "learn", "title": "Insert and delete",
             "html": "<p>Sometimes a table needs a row you forgot, or a column you do not need. You do not have to retype it. Excel can make space for you.</p>"
                     "<p><strong>Insert</strong> adds blank cells, a row or a column. The cells next to it move over to make space.</p><!--term-->"
                     "<p><strong>Delete</strong> removes cells, a row or a column. The cells next to it move in to fill the gap.</p><!--term-->",
             "terms": [term("Insert"), term("Delete")],
             "image": img("insert-a-row", "A list with Pens, Ruler and Paper and a total of =SUM(B2:B4) in B5. After inserting a row above row 3 there is a blank row 3, Ruler and Paper move down, and the total moves to B6 with the formula =SUM(B2:B5)"),
             "excel": INSERT_BOX},
            {"type": "quiz", "ask": "You pick a cell in row 3 and click Insert Row. Where does the new blank row go?",
             "options": ["Above row 3", "Below row 3", "At the bottom of the sheet", "At the top of the sheet"],
             "answer": 0, "explain": "A new row is inserted above the row you picked, and a new column to the left of the column you picked. The rows below move down."},
            {"type": "learn", "title": "Try it: insert a row",
             "html": "<p>Click a cell in row 3 (the Ruler row). Then click <strong>Insert Row</strong> in the <strong>Cells</strong> group. Watch the total in B5.</p>"
                     "<p>The total moves down to B6, and its formula changes by itself to include the new row. If you do not like what happened, click <strong>Undo</strong>.</p>",
             "sheet": {"cells": stock, "cols": 4, "rows": 8, "insdel": True, "bold": ["A1", "B1", "A5", "B5"]},
             "after": "<p>Formulas follow their cells. You do not have to fix them yourself. Try <strong>Delete Row</strong> on a row too, and use <strong>Show formulas</strong> to see what changed.</p>",
             "cheat": [{"code": "Ctrl + Shift + +", "say": "Insert (select the whole row first)"}, {"code": "Ctrl + -", "say": "Delete the selected cells"}],
             "remember": REM[3][:1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "The total in B5 is =SUM(B2:B4). You insert a new row above row 3. What does the total formula say afterwards?",
             "options": ["=SUM(B2:B5) in cell B6", "=SUM(B2:B4) in cell B5", "=SUM(B3:B5) in cell B6", "=SUM(B2:B6) in cell B7"],
             "answer": 0, "explain": "The total moves down to B6. The range grows to include the new row, so it is =SUM(B2:B5)."},
            {"type": "learn", "title": "Delete is not the Delete key",
             "html": "<p>Be careful: <strong>Delete</strong> on the ribbon and the <kbd>Delete</kbd> key do different jobs.</p>"
                     "<ul><li>The <kbd>Delete</kbd> key <strong>clears</strong> what is inside the cells. The empty cells stay where they are.</li>"
                     "<li><strong>Delete Row</strong> or <strong>Delete Column</strong> removes the cells themselves, and the rest of the table moves up or left.</li></ul>"
                     "<p>If a formula needs a cell you delete, it cannot find it any more, and shows the error <strong>#REF!</strong>.</p>",
             "image": img("delete-a-column", "A table with columns Name, T1, Note and T2. After deleting the Note column, T2 moves left into column C and the gap closes. A note says the Delete key only clears what is inside the cells"),
             "excel": DELETE_BOX,
             "remember": REM[3][1:]},
            {"type": "fill", "ask": "Complete the sentences about insert and delete.",
             "code": ["Insert puts a new row [[above]] the one you picked.", "The Delete key only [[clears]] what is inside,", "but Delete Row removes the [[cells]] themselves."],
             "extra": ["below", "copies"],
             "explain": "A new row goes above the row you picked. The Delete key clears the contents. Delete Row removes the cells, and the cells below move up."},
            {"type": "code", "title": "Find the mistake: a missing row",
             "html": "<p>The stock list left out the <strong>Rubber</strong>, quantity <strong>1</strong>. It belongs between Pens and Ruler.</p>"
                     "<p>Insert a new row above row 3, then type <strong>Rubber</strong> in <strong>A3</strong> and <strong>1</strong> in <strong>B3</strong>. The total will then show 12.</p>",
             "sheet": {"cells": stock, "cols": 4, "rows": 8, "insdel": True, "bold": ["A1", "B1", "A5", "B5"], "target": ["A3", "B3"]},
             "hint": "Click a cell in row 3, then click Insert Row. The Ruler row moves down. Type Rubber in A3 and 1 in B3.",
             "checks": [text("A3", "Rubber"), val("B3", 1), text("A4", "Ruler"), text("A6", "Total"), val("B6", 12, formula=True, label="The total in B6 shows 12")],
             "solution": ["Insert row 3", "A3: Rubber", "B3: 1"]},
            {"type": "code", "title": "Your turn: delete a column",
             "html": "<p>Column C (<strong>Notes</strong>) is not needed in this marks table. Delete the whole column.</p>"
                     "<p>The Total moves left, and its formula changes by itself. It should still show <strong>16</strong>.</p>",
             "sheet": {"cells": {"A1": "Name", "B1": "Test 1", "C1": "Notes", "D1": "Test 2", "E1": "Total", "A2": "Ali", "B2": "7", "C2": "late", "D2": "9", "E2": "=B2+D2"},
                       "cols": 6, "rows": 4, "insdel": True, "bold": ["A1", "B1", "C1", "D1", "E1"], "target": ["C1"]},
             "hint": "Click a cell in column C, then click Delete Column. Do not use the Delete key: that only clears the cells.",
             "checks": [text("C1", "Test 2"), text("D1", "Total"), val("D2", 16, formula=True, label="The total in D2 shows 16"), text("E1", "")],
             "solution": ["Delete column C"]},
            {"type": "code", "title": "Find the mistake: #REF!",
             "html": "<p>Someone deleted the <strong>Ruler</strong> row, and the total in <strong>B3</strong> now shows <strong>#REF!</strong>. The formula lost the cell it needed.</p>"
                     "<p>Type the formula again in B3 so that it adds <strong>B1</strong> and <strong>B2</strong>. It should show <strong>7</strong>.</p>",
             "sheet": {"cells": {"A1": "Pens", "B1": "5", "A2": "Paper", "B2": "2", "A3": "Total", "B3": "=B1+#REF!"}, "cols": 3, "rows": 4, "bold": ["A3", "B3"], "open": ["B3"], "target": ["B3"]},
             "hint": "Click B3 and type =B1+B2, or =SUM(B1:B2). Then press Enter.",
             "checks": [val("B3", 7, formula=True), refs("B3", 2)],
             "solution": ["B3: =B1+B2"]},
        ]})

    # ---------- Lesson 4: Accuracy of data entry ----------
    out.append({
        "id": "accuracy-of-data-entry", "title": "Accuracy of Data Entry",
        "summary": "Learn why exact typing matters in an exam, how to spot data entry errors, and how to proofread your sheet.",
        "steps": [
            {"type": "learn", "title": "Exact data, exact marks",
             "html": "<p>A model is only as good as its data. If you type a number wrongly, every formula that uses it gives a wrong answer, and nothing warns you.</p>"
                     "<p>A <strong>data entry error</strong> is a mistake made when typing data in. The usual ones are a wrong digit, a letter missed or added, two digits swapped, and a row left out.</p><!--term-->"
                     "<p>To catch them, <strong>proofread</strong>: read your work and compare it with the original, one cell at a time.</p><!--term-->",
             "terms": [term("Data entry error"), term("Proofread")],
             "image": img("check-every-cell", "The data from a question paper beside the data a student typed. Sally was typed as Sallly and 15 was typed as 51, both marked in red as mistakes to find by proofreading cell by cell"),
             "excel": EXAM_ACCURACY,
             "remember": REM[4]},
            {"type": "quiz", "ask": "An exam question gives the name Mei Ling. What should you type in the cell?",
             "options": ["Mei Ling, exactly as written", "mei ling, in small letters", "MEI LING, in capitals to look neat", "Mei Lin, because it is shorter"],
             "answer": 0, "explain": "Type data exactly as it is given: the same spelling, capitals and spaces. Changing it costs marks, and a different spelling may stop a search or a formula from finding it."},
            {"type": "learn", "title": "Which mistakes are easy to miss?",
             "html": "<p>Some errors are easy to see. Others hide:</p>"
                     "<ul><li><strong>Swapped digits:</strong> 15 typed as 51.</li><li><strong>Extra or missing letters:</strong> Sally typed as Sallly.</li>"
                     "<li><strong>A trailing space:</strong> a space after a name looks the same, but Excel sees a different word.</li>"
                     "<li><strong>Text instead of a number:</strong> a number with a unit, such as 12 kg, is text, so formulas cannot add it.</li></ul>"
                     "<p>Do not add formatting you were not asked for. Extra colours or bold do not earn marks, and they waste time.</p>"},
            {"type": "quiz", "title": "Predict the result",
             "ask": "The question paper says: Sally 12, Omar 9, Mei Ling 15, Tomas 7. A student typed the sheet below. How many cells do not match the paper?",
             "sheet": {"cells": {"A1": "Name", "B1": "Score", "A2": "Sallly", "B2": "12", "A3": "Omar", "B3": "9", "A4": "Mei Ling", "B4": "51", "A5": "Tomas", "B5": "7"}, "cols": 3, "rows": 6, "bold": ["A1", "B1"], "lock_all": True},
             "options": ["2", "1", "0", "3"],
             "answer": 0, "explain": "Sallly has an extra l, and 51 should be 15. Those are two cells. Every other cell matches the paper."},
            {"type": "fill", "ask": "Complete the sentences about accuracy.",
             "code": ["Type the data [[exactly]] as it is given.", "Then [[proofread]] every cell", "against the original."],
             "extra": ["quickly", "twice"],
             "explain": "Type the data exactly as given, then proofread: compare every cell with the original."},
            {"type": "code", "title": "Find the mistake: typing errors",
             "html": "<p>The paper says: <strong>Sally 12</strong>, <strong>Omar 9</strong>, <strong>Mei Ling 15</strong>, <strong>Tomas 7</strong>. This sheet has two typing mistakes.</p>"
                     "<p>Find them and correct them.</p>",
             "sheet": {"cells": {"A1": "Name", "B1": "Score", "A2": "Sallly", "B2": "12", "A3": "Omar", "B3": "9", "A4": "Mei Ling", "B4": "51", "A5": "Tomas", "B5": "7"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1"], "open": ["A2", "B4"], "target": ["A2", "B4"]},
             "hint": "Compare each cell with the paper. Sally has one l too many. The score for Mei Ling has its digits the wrong way round.",
             "checks": [text("A2", "Sally"), val("B4", 15), text("A4", "Mei Ling")],
             "solution": ["A2: Sally", "B4: 15"]},
            {"type": "code", "title": "Your turn: type the data exactly",
             "html": "<p>Type this table into the sheet, starting in <strong>A1</strong>. Copy every name and number exactly.</p>"
                     "<table class=\"lesson-table\"><thead><tr><th>Product</th><th>Stock</th><th>Price</th></tr></thead><tbody>"
                     "<tr><td>Oat bar</td><td>40</td><td>0.85</td></tr><tr><td>Sparkling water</td><td>24</td><td>1.2</td></tr><tr><td>Fruit cup</td><td>18</td><td>1.75</td></tr></tbody></table>"
                     "<p>Then proofread each cell against the table before you click Submit.</p>",
             "sheet": {"cells": {}, "cols": 4, "rows": 5, "target": ["A1", "B1", "C1", "A2", "B2", "C2", "A3", "B3", "C3", "A4", "B4", "C4"]},
             "hint": "Use Tab to move right and Enter to go down. The product names are text. The stock and price are plain numbers, with no money sign.",
             "checks": [text("A1", "Product"), text("B1", "Stock"), text("C1", "Price"),
                        text("A2", "Oat bar"), val("B2", 40), val("C2", 0.85), text("A3", "Sparkling water"), val("B3", 24), val("C3", 1.2),
                        text("A4", "Fruit cup"), val("B4", 18), val("C4", 1.75)],
             "solution": ["A1: Product", "B1: Stock", "C1: Price", "A2: Oat bar", "B2: 40", "C2: 0.85", "A3: Sparkling water", "B3: 24", "C3: 1.2", "A4: Fruit cup", "B4: 18", "C4: 1.75"]},
        ]})

    # ---------- Lesson 5: CSV and xlsx ----------
    out.append({
        "id": "open-a-csv-file-and-save-as-xlsx", "title": "Open a CSV File and Save as .xlsx",
        "summary": "Find out what a CSV file is, open one in Excel, and save it as an Excel workbook before you work on it.",
        "steps": [
            {"type": "learn", "title": "Two kinds of file",
             "html": "<p>Exam tasks often give you data as a <strong>CSV file</strong>. It is a plain text file with a comma between the cells. You can read it in any text editor.</p><!--term-->"
                     "<p>An Excel workbook is a <strong>.xlsx file</strong>. It can keep formulas, formatting and several sheets.</p><!--term-->",
             "terms": [term("CSV file"), term(".xlsx file")],
             "image": img("csv-vs-xlsx", "A CSV file shown as plain text lines with commas, and an arrow labelled Save As .xlsx to an Excel workbook that keeps formulas, colours, column widths and many sheets"),
             "after": "<p>A CSV file holds <strong>values only</strong>. There is nowhere in it to store a formula, a colour or a column width. That is why you save it as an Excel workbook first.</p>"
                      "<p>Many programs can save data as CSV, so it is a common way to move data between them.</p>",
             "remember": REM[5]},
            {"type": "quiz", "ask": "What does a CSV file keep?",
             "options": ["Only the values in the cells", "Values and formulas", "Values and colours", "Values and several sheets"],
             "answer": 0, "explain": "A CSV file is plain text with commas between the cells. It cannot store formulas, formatting or more than one sheet."},
            {"type": "learn", "title": "Open a CSV file",
             "html": "<p>This sheet shows a CSV file just after Excel opened it. Look at the <strong>file name bar</strong> above the grid: it says <strong>TICKETS.CSV</strong>.</p>"
                     "<p>Each comma in the file started a new cell. Type in a cell, then look at the file name bar again. It will remind you that the file is still a CSV.</p>",
             "excel": CSV_OPEN_BOX,
             "sheet": {"cells": {"A1": "Event", "B1": "Price", "C1": "Sold", "A2": "Quiz night", "B2": "3", "C2": "40", "A3": "Film club", "B3": "2", "C3": "25"}, "cols": 4, "rows": 5, "csv": "TICKETS.CSV", "bold": []},
             "cheat": [{"code": ".csv", "say": "Plain text, values only"}, {"code": ".xlsx", "say": "An Excel workbook"}]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "You open STOCK.CSV, add a formula and colour the heading. Then you save it in the CSV format. What does the saved CSV file contain?",
             "options": ["Values only: no formatting, and the formula's result in place of the formula", "The formula and the colour", "The colour but not the formula", "The formula but not the colour"],
             "answer": 0, "explain": "A CSV file keeps values only. Formatting is lost, and a formula is saved as its result. Save as .xlsx first if you want to keep your work."},
            {"type": "learn", "title": "Save As .xlsx",
             "html": "<p>As soon as you open a CSV file for an exam task, save it as a workbook. Use <strong>Save As</strong>, choose <strong>Excel Workbook (*.xlsx)</strong> and type the file name the question gives.</p>"
                     "<p>Try it: click <strong>Save As .xlsx</strong> above the grid. The file name changes to .xlsx, and the sheet can now keep formulas.</p>",
             "excel": SAVEAS_BOX,
             "sheet": {"cells": {"A1": "Event", "B1": "Price", "C1": "Sold", "A2": "Quiz night", "B2": "3", "C2": "40", "A3": "Film club", "B3": "2", "C3": "25"}, "cols": 4, "rows": 5, "csv": "TICKETS.CSV", "bold": []},
             "after": "<p>A new workbook keeps the same data. Now you can add formulas, colours and more sheets without losing them.</p>"},
            {"type": "fill", "ask": "Complete the sentences about file types.",
             "code": ["A CSV file has no [[formulas]]", "and no [[formatting]].", "Save it as [[.xlsx]] before you start."],
             "extra": [".pdf", "pictures"],
             "explain": "A CSV file holds values only. Save it as an .xlsx workbook first, so your formulas and formatting are kept."},
            {"type": "code", "title": "Your turn: open, save, then add formulas",
             "html": "<p>This is <strong>PHONES.CSV</strong>, just opened. Do these in order:</p>"
                     "<ol><li>Click <strong>Save As .xlsx</strong>.</li><li>In <strong>D2</strong>, <strong>D3</strong> and <strong>D4</strong> type a formula for the income (price \u00d7 sold).</li></ol>",
             "sheet": {"cells": {"A1": "Item", "B1": "Price", "C1": "Sold", "D1": "Income", "A2": "Case", "B2": "5", "C2": "12", "A3": "Cable", "B3": "3", "C3": "20", "A4": "Charger", "B4": "8", "C4": "7"},
                       "cols": 5, "rows": 5, "csv": "PHONES.CSV", "bold": ["A1", "B1", "C1", "D1"], "target": ["D2", "D3", "D4"]},
             "excel": EXAM_FILE,
             "hint": "Click Save As .xlsx first. Then click D2 and type =B2*C2. Do the same in D3 and D4.",
             "checks": [filetype(), val("D2", 60, formula=True), val("D3", 60, formula=True), val("D4", 56, formula=True), refs("D2", 2)],
             "solution": ["Save as xlsx", "D2: =B2*C2", "D3: =B3*C3", "D4: =B4*C4"]},
        ]})

    # ---------- Lesson 6: Quiz and exam task ----------
    out.append({
        "id": "section-1-quiz-and-exam-task", "title": "Quiz and Exam Task: The Fun Run",
        "summary": "Check what you know about models, formulas, insert and delete, accuracy and CSV files, then try an exam-style task.",
        "steps": [
            {"type": "quiz", "ask": "In a model, B1 holds a price and B3 holds =B1*B2. What happens when you change the price?",
             "options": ["B3 is worked out again by itself", "B3 stays the same until you retype it", "B2 changes to match", "Excel asks you to delete B3"],
             "answer": 0, "explain": "A model uses formulas. When an input changes, every formula that uses it is worked out again."},
            {"type": "quiz", "ask": "What does the formula =(4+2)*3^2 give?",
             "options": ["54", "36", "22", "81"],
             "answer": 0, "explain": "Brackets first: 4 + 2 is 6. Then the power: 3^2 is 9. Then multiply: 6 \u00d7 9 is 54."},
            {"type": "quiz", "ask": "True or false: the Delete key and Delete Row on the ribbon do the same job.",
             "options": ["False", "True"],
             "answer": 0, "explain": "The Delete key only clears what is inside the cells. Delete Row removes the whole row, and the rows below move up."},
            {"type": "quiz", "ask": "You delete a cell that a formula uses. What does the formula show?",
             "options": ["#REF!", "#DIV/0!", "0", "A blank cell"],
             "answer": 0, "explain": "The formula can no longer find the cell it needs, so it shows the error #REF!."},
            {"type": "quiz", "ask": "An exam question says to enter a name as Tomas. You type Tomas with a space after it. What can go wrong?",
             "options": ["Excel sees a different word, so a search or a check may fail", "Nothing, because Excel ignores spaces", "Excel turns the cell into a number", "The cell is deleted"],
             "answer": 0, "explain": "A space at the end looks the same, but Excel treats Tomas and Tomas with a space as different words. Type data exactly as given."},
            {"type": "quiz", "ask": "Why should you save a CSV file as .xlsx before adding formulas?",
             "options": ["A CSV file cannot store formulas or formatting", "A CSV file is too big to edit", "A CSV file cannot be opened in Excel", "A CSV file has no cells"],
             "answer": 0, "explain": "A CSV file keeps values only. If you keep it as CSV, your formulas and formatting are lost when you save."},
            {"type": "learn", "title": "Read the task first",
             "html": "<p>Your class held a sponsored fun run. The file <strong>FUNRUN.CSV</strong> is open below. Each runner has a pledge for every kilometre run.</p>"
                     "<p>Do these steps <strong>in order</strong>:</p>"
                     "<ol><li>Save the file as <strong>FUNRUN.xlsx</strong>.</li>"
                     "<li>Insert a new row above row 3. In <strong>A3</strong> to <strong>C3</strong> enter <strong>Gus</strong>, <strong>6</strong> and <strong>2</strong>.</li>"
                     "<li>In <strong>D2</strong> to <strong>D5</strong> type formulas for the money raised (km \u00d7 pledge per km).</li>"
                     "<li>In <strong>D7</strong> use the function SUM to add up the money raised in D2 to D5.</li></ol>"
                     "<p>Read each line twice before you start. The next step is the sheet.</p>",
             "excel": EXAM_TASK},
            {"type": "code", "title": "Exam task: The Fun Run",
             "html": "<p>Do the four steps above. When you click Submit, the checks look at the cells and the file type.</p>",
             "sheet": {"cells": {"A1": "Runner", "B1": "Km run", "C1": "Pledge per km", "D1": "Raised", "A2": "Dara", "B2": "5", "C2": "2", "A3": "Eli", "B3": "8", "C3": "1.5", "A4": "Fay", "B4": "10", "C4": "1", "A6": "Total raised"},
                       "cols": 5, "rows": 9, "csv": "FUNRUN.CSV", "insdel": True, "bold": ["A1", "B1", "C1", "D1", "A6"], "target": ["A3", "B3", "C3", "D2", "D3", "D4", "D5", "D7"]},
             "hint": "Save As .xlsx first. Click a cell in row 3 and click Insert Row. Then type Gus, 6 and 2. After the insert, the total row has moved down to row 7. Remember the D column formulas: =B2*C2, =B3*C3 and so on.",
             "checks": [filetype(),
                        text("A3", "Gus"), val("B3", 6), val("C3", 2), text("A4", "Eli"), text("A7", "Total raised"),
                        val("D2", 10, formula=True), val("D3", 12, formula=True), val("D4", 12, formula=True), val("D5", 10, formula=True), refs("D3", 2),
                        val("D7", 44, formula=True, label="The total in D7 shows 44"), fn("D7", "SUM")],
             "solution": ["Save as xlsx", "Insert row 3", "A3: Gus", "B3: 6", "C3: 2", "D2: =B2*C2", "D3: =B3*C3", "D4: =B4*C4", "D5: =B5*C5", "D7: =SUM(D2:D5)"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and try the exam task in the real program.</p>"
                     "<ol><li>Download <a href=\"../files/excel-igcse/section-1-funrun.csv\" download>FUNRUN.CSV</a> and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Do the four steps. Save as <strong>FUNRUN.xlsx</strong> first.</li><li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save when you finish (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>The practice file below has the same data as an Excel workbook with the steps beside it. Then open the model answer to compare.</p>",
             "remember": REM[6]},
        ]})
    return out


# Where the right answer sits in each four-option quiz (0 = A). A varied order with no run of three; True or false quizzes keep their own letter.
POS = [1, 3, 0, 2, 3, 1, 2, 0, 0, 2, 1, 3, 2, 0, 3, 1]


def balance(lessons_):
    """Gives every four-option quiz a "pos" from POS, so the right answers are spread over A to D (checked with scripts/quiz_slots.py)."""
    k = 0
    for les in lessons_:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-1.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-1.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
