"""Builds content/excel-course/section-1.json (Excel Basic, Section 1 Meet the Spreadsheet). Run: python3 scripts/make_excel_section1.py
Diagrams: scripts/make_excel_diagrams.py. Notes: scripts/make_excel_notes1.py. Practice files: scripts/make_excel_practice.py.

Excel Basic tasks: "sheet" holds the starting cells ({"A1": "Item"}); cells in it are locked unless listed in "open".
"solution" lists the cells to type, like "B3: 3". Every Excel path and shortcut was checked against Microsoft's support pages
(20 Dec 2026): Keyboard shortcuts in Excel, Display or hide formulas, Show and print formulas in Excel for Mac,
Change the column width and row height, Excel specifications and limits."""
import json
from pathlib import Path

XC = Path(__file__).resolve().parent.parent / "content" / "excel-course"


def img(name, alt, w=640, h=480):
    return {"src": f"excel-course/{name}.svg", "alt": alt, "width": w, "height": h}


def chk(kind, cell, label, fail, **kw):
    c = {"type": kind, "cell": cell, "label": label, "fail": fail}
    c.update(kw)
    return c


def text(cell, word, fail=None):
    return chk("text", cell, f"{cell} says {word}" if word else f"{cell} is empty",
               fail or (f"{cell} should say {word}. It has {{got}}." if word else f"{cell} should be empty. It has {{got}}."), is_=word)


def value(cell, n, fail=None, label=None):
    return chk("value", cell, label or f"{cell} shows {n}", fail or f"{cell} should show {n}. It shows {{got}}.", is_=n)


def fix(c):
    """Python cannot use "is" as a keyword argument, so the helpers above write is_."""
    if "is_" in c:
        c["is"] = c.pop("is_")
    return c


# Key word cards and Remember boxes, as Mark approved them (20 Dec 2026)
T = {
    "Spreadsheet": "A grid of cells that does sums and other maths for you.",
    "Cell": "One box in the grid, named by its column and row, like B3.",
    "Row": "A line of cells across the grid, numbered 1, 2, 3.",
    "Column": "A line of cells down the grid, lettered A, B, C.",
    "Cell reference": "A cell's name made from its column letter and row number, like B3.",
    "Name Box": "The box at the top left that shows the selected cell's reference.",
    "Formula bar": "The long bar above the grid that shows what is in the selected cell.",
    "Ribbon": "The strip of tabs and buttons across the top of Excel (Home, Insert, Formulas and so on).",
    "Sheet tab": "The tab at the bottom that names a sheet, such as Sheet1.",
    "Workbook": "The whole Excel file, which can hold many sheets.",
}
EG = {"Cell reference": ("B3", "B"), "Cell": ("B3", None)}


def term(word):
    t = {"word": word, "say": T[word]}
    if word in EG:
        t["eg"], mark = EG[word]
        if mark:
            t["mark"] = mark
    return t


REM = {
    1: ["A spreadsheet is a grid of cells.", "It does sums for you, and the answers change when a number changes."],
    2: ["Columns have letters and rows have numbers.", "B3 means column B, row 3."],
    3: ["The Name Box shows which cell you picked.", "The formula bar shows what is in it."],
    4: ["Text lines up on the left.", "Numbers line up on the right."],
    5: ["Press Enter to save a cell. Press Esc to cancel.", "Double-click a column edge to fit the width."],
    6: ["\u201cMy shopping list\u201d uses the cells, references and typed text from this section."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
ENTER = {"win": "Enter", "mac": "Return",
         "note": "Enter saves what you typed and moves down one cell. <kbd>Tab</kbd> saves it and moves one cell to the right."}
EDIT = {"win": "F2 (or double-click the cell)", "mac": "Control + U (or double-click the cell)",
        "note": "<kbd>Esc</kbd> cancels what you are typing. <kbd>Delete</kbd> clears the selected cell. Undo is <kbd>Ctrl</kbd> + <kbd>Z</kbd> on Windows and <kbd>Command</kbd> + <kbd>Z</kbd> on a Mac."}
WIDTH = {"path": "Home > Cells > Format > AutoFit Column Width",
         "mouse": "drag the line on the right of the column letter, or double-click that line to fit the widest entry.",
         "note": "If a column is too narrow for a number, Excel shows <strong>###</strong> in the cell. Make the column wider to see the number."}
SHOWF = {"path": "Formulas > Formula Auditing > Show Formulas", "win": "Ctrl + `", "mac": "Control + `",
         "note": "The <kbd>`</kbd> key is usually at the top left of the keyboard, under <kbd>Esc</kbd>. Press the same keys again to see the results."}
NAMEBOX = {"title": "In Excel", "mouse": "click in the Name Box, type a cell reference such as <strong>E8</strong>, then press <kbd>Enter</kbd> to jump there.",
           "note": "A new workbook has one sheet, called <strong>Sheet1</strong>. Each sheet has 16,384 columns (A to XFD) and 1,048,576 rows."}


def lessons():
    out = []

    # ---------- Lesson 1: What a spreadsheet is ----------
    shop = {"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A4": "Paper", "B4": "3", "A5": "Total", "B5": "=B2+B3+B4"}
    out.append({
        "id": "what-a-spreadsheet-is", "title": "What a Spreadsheet Is",
        "summary": "Find out what a spreadsheet is, what people use one for, and watch a total change when you change a number.",
        "steps": [
            {"type": "learn", "title": "A grid that does the maths",
             "html": "<p>Think of a table you might draw on paper: a list of things you want to buy, with what each one costs. To find the total, you add up the numbers yourself.</p>"
                     "<p>A <strong>spreadsheet</strong> is a table like that on a computer. It is a grid of boxes. You type words and numbers into the boxes, and the spreadsheet can do the adding up for you.</p><!--term-->"
                     "<p><strong>Microsoft Excel</strong> is the spreadsheet program most people use at school and at work. In this course you practise in a small spreadsheet on the page, then try the same thing in Excel.</p>",
             "terms": [term("Spreadsheet")],
             "image": img("paper-vs-spreadsheet", "A shopping list written on paper with a total worked out by hand, beside the same list in a spreadsheet grid where the total cell works it out by itself"),
             "after": "<p>People use spreadsheets for all sorts of things:</p><ul><li>a shop works out how much money it made each week</li><li>a teacher keeps a list of test marks</li><li>a sports club records the scores of every match</li><li>a family plans how to spend its money each month</li></ul>"},
            {"type": "quiz", "ask": "What is a spreadsheet?",
             "options": ["A grid of cells that can do sums for you", "A program for writing long letters", "A picture you draw with the mouse", "A list of websites you have visited"],
             "answer": 0, "explain": "A spreadsheet is a grid. You type words and numbers into it, and it can work out sums such as totals."},
            {"type": "learn", "title": "Change a number, the total changes",
             "html": "<p>Here is the shopping list in a spreadsheet. The total in <strong>B5</strong> is not a number someone typed. It is worked out from the costs above it.</p>"
                     "<p>Try it: click the cost of the pens (the <strong>2</strong>), type <strong>5</strong> and press <kbd>Enter</kbd>. Watch the total.</p>",
             "sheet": {"cells": shop, "cols": 3, "rows": 6, "bold": ["A1", "B1", "A5", "B5"], "lock_all": False, "open": ["B2", "B3", "B4"], "target": ["B5"]},
             "after": "<p>The total changed by itself. That is the big idea of a spreadsheet: when a number changes, every answer that uses it changes too.</p>"
                      "<p>You will learn how to make totals like this in Section 2. For now, you just need to know a spreadsheet can do it.</p>",
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In this sheet, B5 adds up B2, B3 and B4. If you change B4 from 3 to 10, what will B5 show?",
             "sheet": {"cells": shop, "cols": 3, "rows": 5, "bold": ["A1", "B1", "A5"], "target": ["B5"]},
             "options": ["13", "6", "10", "It stays the same until you type the total again"],
             "answer": 0, "explain": "2 + 1 + 10 = 13. The spreadsheet works the total out again as soon as B4 changes, so you never have to type it yourself."},
            {"type": "fill", "ask": "Complete the sentences about spreadsheets.",
             "code": ["A spreadsheet is a", "[[grid]] of boxes.", "When a number changes,", "the [[total]] changes too."],
             "extra": ["picture", "letter"],
             "explain": "A spreadsheet is a grid. Answers such as totals are worked out again whenever a number changes."},
            {"type": "code", "title": "Find the mistake: a number in the wrong place",
             "html": "<p>The total in B4 should be <strong>5</strong>, but it shows 2. The cost of the ruler, <strong>3</strong>, was typed in the wrong column.</p>"
                     "<p>Type <strong>3</strong> in <strong>B3</strong>, then click <strong>C3</strong> and press <kbd>Delete</kbd> to clear it. Then click <strong>Submit</strong>.</p>",
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "C3": "3", "A4": "Total", "B4": "=B2+B3"},
                       "cols": 3, "rows": 5, "bold": ["A1", "B1", "A4", "B4"], "open": ["C3"], "target": ["B3"]},
             "hint": "Click B3, type 3 and press Enter. Then click C3 and press Delete (on a phone, tap C3 again, clear the text and press Done).",
             "checks": [fix(value("B3", 3)), fix(text("C3", "")), fix(value("B4", 5, label="The total in B4 shows 5"))],
             "solution": ["B3: 3", "C3: "]},
            {"type": "code", "title": "Your turn: add an item",
             "html": "<p>Add glue to the shopping list. The glue costs 4.</p><ul><li>Type <strong>Glue</strong> in <strong>A4</strong>.</li><li>Type <strong>4</strong> in <strong>B4</strong>.</li></ul><p>The total in B5 already adds up B2, B3 and B4, so it should change to <strong>7</strong>.</p>",
             "sheet": {"cells": {"A1": "Item", "B1": "Cost", "A2": "Pens", "B2": "2", "A3": "Ruler", "B3": "1", "A5": "Total", "B5": "=B2+B3+B4"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A5", "B5"], "target": ["A4", "B4"]},
             "hint": "Click A4, type Glue and press Tab. Then type 4 and press Enter.",
             "checks": [fix(text("A4", "Glue")), fix(value("B4", 4)), fix(value("B5", 7, label="The total in B5 shows 7"))],
             "solution": ["A4: Glue", "B4: 4"]},
        ]})

    # ---------- Lesson 2: Cells, rows and columns ----------
    fruit = {"A1": "Fruit", "B1": "Price", "C1": "Stock", "A2": "Apples", "B2": "0.4", "C2": "30", "A3": "Pears", "B3": "0.5", "C3": "12", "A4": "Grapes", "B4": "2", "C4": "8"}
    out.append({
        "id": "cells-rows-and-columns", "title": "Cells, Rows and Columns",
        "summary": "Learn the names for the parts of the grid, and how every cell gets a name like B3 from its column and row.",
        "steps": [
            {"type": "learn", "title": "The parts of the grid",
             "html": "<p>Each box in a spreadsheet is called a <strong>cell</strong>.</p><!--term-->"
                     "<p>The cells are lined up in rows and columns. A <strong>row</strong> goes across, from left to right. Rows are numbered 1, 2, 3 down the left side.</p><!--term-->"
                     "<p>A <strong>column</strong> goes down, from top to bottom. Columns are lettered A, B, C across the top.</p><!--term-->",
             "terms": [term("Cell"), term("Row"), term("Column")],
             "image": img("grid-labelled", "A grid with columns A to E across the top and rows 1 to 5 down the side. Column C is shaded and labelled column, row 2 is shaded and labelled row, and the cell where they meet is labelled C2")},
            {"type": "quiz", "ask": "Which way does a row go?",
             "options": ["Across, from left to right", "Down, from top to bottom", "Corner to corner", "Rows do not have a direction"],
             "answer": 0, "explain": "A row goes across. Rows are numbered 1, 2, 3 down the left side. Columns go down and are lettered A, B, C."},
            {"type": "learn", "title": "Every cell has a name",
             "html": "<p>A cell's name is its <strong>cell reference</strong>. You write the column letter first, then the row number. No space goes in between.</p><!--term-->"
                     "<p>So <strong>B3</strong> is the cell in column B and row 3. <strong>A1</strong> is the cell at the top left of every sheet.</p>"
                     "<p>Try it: click different cells and look at the small box above the grid on the left. It shows the reference of the cell you picked. Type <strong>C4</strong> in that box and press <kbd>Enter</kbd> to jump to C4.</p>",
             "terms": [term("Cell reference")],
             "sheet": {"cells": fruit, "cols": 4, "rows": 6, "bold": ["A1", "B1", "C1"]},
             "after": "<p>Using cell references is how you point at a cell, like saying \u201cthe price of pears is in B3\u201d. Formulas use them too, as you will see in Section 2.</p>",
             "cheat": [{"code": "B3", "say": "The cell in column B, row 3"}, {"code": "A1", "say": "The top-left cell of a sheet"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "In this sheet, which cell holds the word Pears?",
             "sheet": {"cells": fruit, "cols": 3, "rows": 4, "bold": ["A1", "B1", "C1"]},
             "options": ["A3", "3A", "B3", "A2"],
             "answer": 0, "explain": "Pears is in column A and row 3, so its reference is A3. The letter always comes first."},
            {"type": "fill", "ask": "Complete the sentences about the cell C5.",
             "code": ["C5 is in column [[C]]", "and row [[5]]."],
             "extra": ["3", "E"],
             "explain": "In a cell reference the letter is the column and the number is the row, so C5 is column C, row 5."},
            {"type": "code", "title": "Find the mistake: the wrong column",
             "html": "<p>The word <strong>Apples</strong> should be in <strong>A2</strong>, under the heading Fruit. Someone typed it in <strong>C2</strong> by mistake.</p>"
                     "<p>Type <strong>Apples</strong> in A2, then clear C2.</p>",
             "sheet": {"cells": {"A1": "Fruit", "B1": "Price", "C2": "Apples", "B2": "0.4", "A3": "Pears", "B3": "0.5"},
                       "cols": 3, "rows": 4, "bold": ["A1", "B1"], "open": ["C2"], "target": ["A2"]},
             "hint": "Click A2 and type Apples, then press Enter. Click C2 and press Delete.",
             "checks": [fix(text("A2", "Apples")), fix(text("C2", ""))],
             "solution": ["A2: Apples", "C2: "]},
            {"type": "code", "title": "Your turn: fill cells by their names",
             "html": "<p>Type each word into the cell named next to it:</p><ul><li><strong>Red</strong> in <strong>B2</strong></li><li><strong>Blue</strong> in <strong>D1</strong></li><li><strong>Green</strong> in <strong>A4</strong></li></ul><p>Look at the Name Box to check you are in the right cell before you type.</p>",
             "sheet": {"cells": {}, "cols": 4, "rows": 5},
             "hint": "Column letters are across the top and row numbers down the side. B2 is column B, row 2.",
             "checks": [fix(text("B2", "Red")), fix(text("D1", "Blue")), fix(text("A4", "Green"))],
             "solution": ["B2: Red", "D1: Blue", "A4: Green"]},
        ]})

    # ---------- Lesson 3: The Excel window ----------
    marks = {"A1": "Name", "B1": "Test 1", "C1": "Test 2", "D1": "Total", "A2": "Ali", "B2": "7", "C2": "9", "D2": "=B2+C2", "A3": "Bea", "B3": "8", "C3": "6", "D3": "=B3+C3"}
    out.append({
        "id": "the-excel-window", "title": "The Excel Window",
        "summary": "Find your way around Excel: the ribbon, the Name Box, the formula bar and the sheet tabs, and what a workbook is.",
        "steps": [
            {"type": "learn", "title": "Around the Excel window",
             "html": "<p>When you open Excel, the grid fills most of the window. Around it are the tools you use most.</p>"
                     "<p>At the top is the <strong>ribbon</strong>. It has tabs such as Home, Insert and Formulas. Each tab shows a set of buttons.</p><!--term-->"
                     "<p>Under the ribbon, on the left, is the <strong>Name Box</strong>. It shows the reference of the cell you picked, such as B3.</p><!--term-->"
                     "<p>Next to it is the <strong>formula bar</strong>. It shows what is really in the selected cell.</p><!--term-->",
             "terms": [term("Ribbon"), term("Name Box"), term("Formula bar")],
             "image": img("excel-window", "A drawing of the Excel window with labels: the ribbon with tabs across the top, the Name Box showing B3, the formula bar next to it, the grid of cells, and the sheet tab called Sheet1 at the bottom"),
             "excel": NAMEBOX},
            {"type": "quiz", "ask": "You click a cell in Excel. Where can you see its cell reference, such as B3?",
             "options": ["In the Name Box", "On the sheet tab", "On the Home tab of the ribbon", "Nowhere: you have to count the columns"],
             "answer": 0, "explain": "The Name Box, on the left above the grid, always shows the reference of the selected cell."},
            {"type": "learn", "title": "Sheets and workbooks",
             "html": "<p>At the bottom of the window is a <strong>sheet tab</strong>. A new file has one sheet, called Sheet1. You can add more sheets, and click a tab to move between them.</p><!--term-->"
                     "<p>The whole file is called a <strong>workbook</strong>. One workbook can hold many sheets, like a book with many pages. Excel saves a workbook as an <strong>.xlsx</strong> file.</p><!--term-->",
             "terms": [term("Sheet tab"), term("Workbook")]},
            {"type": "learn", "title": "What the formula bar shows",
             "html": "<p>A cell shows a <strong>result</strong>, but the formula bar shows what is really <strong>in</strong> the cell.</p>"
                     "<p>Try it: click <strong>D2</strong>. The cell shows 16, but the formula bar shows <strong>=B2+C2</strong>. That is a formula: it adds B2 and C2. Now click <strong>B2</strong>: it holds just the number 7.</p>"
                     "<p>Click <strong>Show formulas</strong> under the sheet to see every formula at once. Click it again to see the results.</p>",
             "sheet": {"cells": marks, "cols": 4, "rows": 4, "bold": ["A1", "B1", "C1", "D1"], "lock_all": True},
             "excel": SHOWF,
             "cheat": [{"code": "Ctrl + `", "say": "Show formulas or results (Mac: Control + `)"}, {"code": "=B2+C2", "say": "A formula: adds B2 and C2 (Section 2)"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "In this sheet you click D3. What does the formula bar show?",
             "sheet": {"cells": marks, "cols": 4, "rows": 3, "bold": ["A1", "B1", "C1", "D1"], "target": ["D3"]},
             "options": ["=B3+C3", "14", "D3", "Total"],
             "answer": 0, "explain": "The cell D3 shows the result, 14. The formula bar shows what is in the cell, which is the formula =B3+C3."},
            {"type": "fill", "ask": "Complete the sentences about the Excel window.",
             "code": ["The [[Name Box]] shows B3.", "The [[formula bar]] shows", "what is in B3."],
             "extra": ["ribbon", "sheet tab"],
             "explain": "The Name Box shows which cell you picked. The formula bar shows what is in it."},
            {"type": "code", "title": "Find the mistake: swapped headings",
             "html": "<p>The headings are in the wrong cells. <strong>A1</strong> should say <strong>Name</strong> and <strong>B1</strong> should say <strong>Score</strong>, because the names are in column A and the scores in column B.</p>"
                     "<p>Fix both headings.</p>",
             "sheet": {"cells": {"A1": "Score", "B1": "Name", "A2": "Ali", "B2": "7", "A3": "Bea", "B3": "8"},
                       "cols": 3, "rows": 4, "open": ["A1", "B1"], "target": ["A1", "B1"], "bold": ["A1", "B1"]},
             "hint": "Click A1 and type Name. Typing in a cell replaces what was there. Then click B1 and type Score.",
             "checks": [fix(text("A1", "Name")), fix(text("B1", "Score"))],
             "solution": ["A1: Name", "B1: Score"]},
            {"type": "code", "title": "Your turn: jump with the Name Box",
             "html": "<p>Use the Name Box to move around the sheet.</p><ul><li>Click in the Name Box, type <strong>E8</strong> and press <kbd>Enter</kbd>. Type <strong>Done</strong> in E8.</li><li>Then jump to <strong>C6</strong> and type your first name.</li></ul>",
             "sheet": {"cells": {}, "cols": 5, "rows": 8},
             "hint": "The Name Box is the small box above the grid on the left. Type the reference there, not in the cell.",
             "checks": [fix(text("E8", "Done")), fix(chk("text", "C6", "C6 has your first name", "Type your first name in C6. It has {got}.", has=""))],
             "solution": ["E8: Done", "C6: Sam"]},
        ]})

    # ---------- Lesson 4: Typing text and numbers ----------
    pets = {"A1": "Pet", "B1": "Weight", "A2": "Cat", "B2": "4", "A3": "Dog", "B3": "12 kg", "A4": "Rabbit", "B4": "2", "A5": "Total", "B5": "=B2+B3+B4"}
    out.append({
        "id": "typing-text-and-numbers", "title": "Typing Text and Numbers",
        "summary": "Type text and numbers into cells, see how Excel lines them up, and find out why 12 kg cannot be added up.",
        "steps": [
            {"type": "learn", "title": "Text on the left, numbers on the right",
             "html": "<p>To fill a cell, click it, type, then press <kbd>Enter</kbd>. Excel moves down to the next cell, ready for the next entry.</p>"
                     "<p>Watch where Excel puts what you type. <strong>Text</strong>, such as a name, lines up on the <strong>left</strong> of the cell. A <strong>number</strong> lines up on the <strong>right</strong>.</p>"
                     "<p>This is a quick way to check your work. If a number sits on the left, Excel is treating it as text, and it cannot be used in sums.</p>",
             "image": img("text-vs-numbers", "Two columns of cells. In the first, the words Cat, Dog and Rabbit line up on the left. In the second, the numbers 4, 12 and 2 line up on the right, except 12 kg, which lines up on the left because it is text"),
             "excel": ENTER,
             "cheat": [{"code": "Enter", "say": "Save the cell and move down (Mac: Return)"}, {"code": "Tab", "say": "Save the cell and move right"}]},
            {"type": "quiz", "ask": "You type 25 into a cell and press Enter. Where does it line up?",
             "options": ["On the right of the cell", "On the left of the cell", "In the middle of the cell", "At the top of the cell"],
             "answer": 0, "explain": "Numbers line up on the right of a cell. Text lines up on the left."},
            {"type": "learn", "title": "Keep the units out of the cell",
             "html": "<p>In this sheet, B3 holds <strong>12 kg</strong>. Because of the letters, Excel sees it as text, not a number. Look: it lines up on the left.</p>"
                     "<p>The total in B5 cannot add text, so it shows <strong>#VALUE!</strong>. This is an <strong>error code</strong>: Excel's way of saying something is wrong.</p>"
                     "<p>Try it: click B3, type just <strong>12</strong> and press <kbd>Enter</kbd>. The number moves to the right, and the total works.</p>",
             "sheet": {"cells": pets, "cols": 3, "rows": 6, "bold": ["A1", "B1", "A5", "B5"], "open": ["B2", "B3", "B4"], "target": ["B3"]},
             "after": "<p>Put the unit in the heading instead, like <strong>Weight (kg)</strong>. Then every cell under it can hold a plain number.</p>",
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "In this sheet, which cell will line up on the left?",
             "sheet": {"cells": {"A1": "Height", "A2": "150", "A3": "1.5 m", "A4": "162", "A5": "149"}, "cols": 2, "rows": 5, "bold": ["A1"]},
             "options": ["A3", "A2", "A4", "A5"],
             "answer": 0, "explain": "A3 holds 1.5 m. The letter m makes it text, so it lines up on the left. The other heights are plain numbers, so they line up on the right."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Text lines up on the [[left]].", "Numbers line up on the [[right]]."],
             "extra": ["top", "middle"],
             "explain": "Excel lines text up on the left and numbers on the right, so you can see at a glance which is which."},
            {"type": "code", "title": "Find the mistake: the total shows #VALUE!",
             "html": "<p>The total in B5 shows <strong>#VALUE!</strong> because one weight was typed as text. Find it and fix it, so the total shows <strong>18</strong>.</p>",
             "sheet": {"cells": {"A1": "Pet", "B1": "Weight (kg)", "A2": "Cat", "B2": "4", "A3": "Dog", "B3": "12 kg", "A4": "Rabbit", "B4": "2", "A5": "Total", "B5": "=B2+B3+B4"},
                       "cols": 3, "rows": 6, "bold": ["A1", "B1", "A5", "B5"], "open": ["B3"], "widths": {"B": 110}},
             "hint": "Look for the weight that lines up on the left. Type it again as a number only, without kg.",
             "checks": [fix(value("B3", 12, fail="B3 should hold the number 12, with no letters. It has {got}.")), fix(value("B5", 18, label="The total in B5 shows 18"))],
             "solution": ["B3: 12"]},
            {"type": "code", "title": "Your turn: a table of pets",
             "html": "<p>Make a small table of pets and their ages:</p><ul><li>In <strong>A1</strong> type <strong>Pet</strong>, and in <strong>B1</strong> type <strong>Age (years)</strong>.</li>"
                     "<li>In row 2 type <strong>Cat</strong> and <strong>3</strong>.</li><li>In row 3 type <strong>Hamster</strong> and <strong>1</strong>.</li></ul>"
                     "<p>Check the ages line up on the right.</p>",
             "sheet": {"cells": {}, "cols": 3, "rows": 5},
             "hint": "Type a cell, then press Tab to move right or Enter to move down.",
             "checks": [fix(text("A1", "Pet")), fix(text("B1", "Age (years)")), fix(text("A2", "Cat")), fix(value("B2", 3)), fix(text("A3", "Hamster")), fix(value("B3", 1))],
             "solution": ["A1: Pet", "B1: Age (years)", "A2: Cat", "B2: 3", "A3: Hamster", "B3: 1"]},
        ]})

    # ---------- Lesson 5: Editing and deleting ----------
    out.append({
        "id": "editing-and-deleting", "title": "Editing and Deleting",
        "summary": "Change what is in a cell, cancel a mistake, clear a cell and make a column wide enough to read.",
        "steps": [
            {"type": "learn", "title": "Change, cancel and clear",
             "html": "<p>There are three ways to change a cell:</p>"
                     "<ul><li><strong>Type over it.</strong> Click the cell and type. What you type replaces everything that was there.</li>"
                     "<li><strong>Edit it.</strong> To change only part of it, press <kbd>F2</kbd> or double-click the cell. Then use the arrow keys to move inside the text.</li>"
                     "<li><strong>Clear it.</strong> Click the cell and press <kbd>Delete</kbd>.</li></ul>"
                     "<p>Made a mistake while typing? Press <kbd>Esc</kbd> before you press Enter, and the cell goes back to how it was.</p>",
             "excel": EDIT,
             "cheat": [{"code": "F2", "say": "Edit the cell (Mac: Control + U)"}, {"code": "Esc", "say": "Cancel what you are typing"},
                       {"code": "Delete", "say": "Clear the selected cell"}, {"code": "Ctrl + Z", "say": "Undo (Mac: Command + Z)"}]},
            {"type": "quiz", "ask": "You are typing in a cell and change your mind. Which key puts the cell back how it was?",
             "options": ["Esc", "Enter", "Tab", "Delete"],
             "answer": 0, "explain": "Esc cancels what you are typing. Enter and Tab save it. Delete clears the selected cell."},
            {"type": "learn", "title": "Make a column wider",
             "html": "<p>When text is too long for its column, you only see part of it. In Excel, long text spills into the next cell if that cell is empty. If the next cell has something in it, the text is cut off.</p>"
                     "<p>To fix it, make the column wider. Point at the line on the right of the column letter and drag it. Or <strong>double-click</strong> that line, and the column fits its widest entry.</p>"
                     "<p>Try it: in this sheet the names in column A are cut off. Double-click the line between the letters <strong>A</strong> and <strong>B</strong>. On a touch screen, tap that line twice.</p>",
             "image": img("column-width", "The top of a sheet with column letters A and B. A pointer with two arrows sits on the line between A and B, showing where to drag or double-click to make column A wider"),
             "sheet": {"cells": {"A1": "Planet", "B1": "Moons", "A2": "Mercury", "B2": "0", "A3": "Earth", "B3": "1", "A4": "Jupiter (the biggest)", "B4": "95"},
                       "cols": 3, "rows": 5, "bold": ["A1", "B1"], "widths": {"A": 70}},
             "excel": WIDTH,
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B2 holds 7. You click B2, type 9, then press Esc. What does B2 show?",
             "sheet": {"cells": {"A1": "Day", "B1": "Hours", "A2": "Monday", "B2": "7"}, "cols": 2, "rows": 2, "bold": ["A1", "B1"], "target": ["B2"]},
             "options": ["7", "9", "79", "Nothing: the cell is empty"],
             "answer": 0, "explain": "Esc cancels what you typed before it is saved, so B2 still shows 7. Pressing Enter instead would have saved the 9."},
            {"type": "fill", "ask": "Complete the sentences about editing.",
             "code": ["Press [[Enter]] to save a cell.", "Press [[Esc]] to cancel.", "Press [[Delete]] to clear it."],
             "extra": ["Shift", "Home"],
             "explain": "Enter saves what you typed, Esc cancels it, and Delete clears the selected cell."},
            {"type": "code", "title": "Find the mistake: typing errors",
             "html": "<p>This list has two mistakes:</p><ul><li><strong>A3</strong> should say <strong>Bananas</strong>, but it is spelled wrong.</li><li><strong>A5</strong> should be empty, but someone typed <strong>xx</strong> there.</li></ul><p>Fix the spelling and clear A5.</p>",
             "sheet": {"cells": {"A1": "Fruit", "A2": "Apples", "A3": "Banannas", "A4": "Cherries", "A5": "xx"},
                       "cols": 2, "rows": 6, "bold": ["A1"], "open": ["A3", "A5"], "widths": {"A": 110}},
             "hint": "Press F2 on A3 (or double-click it, or tap it twice on a phone) and delete one n. Then click A5 and press Delete.",
             "checks": [fix(text("A3", "Bananas")), fix(text("A5", ""))],
             "solution": ["A3: Bananas", "A5: "]},
            {"type": "code", "title": "Your turn: update a timetable",
             "html": "<p>The club has changed its plans. Update the sheet:</p><ul><li>Change <strong>Swimming</strong> in B3 to <strong>Tennis</strong>.</li><li>Clear <strong>B4</strong>: there is no club on Wednesday now.</li><li>Change the time in <strong>C2</strong> from 4 to <strong>5</strong>.</li></ul>",
             "sheet": {"cells": {"A1": "Day", "B1": "Club", "C1": "Time", "A2": "Monday", "B2": "Chess", "C2": "4", "A3": "Tuesday", "B3": "Swimming", "C3": "3",
                                 "A4": "Wednesday", "B4": "Art", "C4": "4"},
                       "cols": 3, "rows": 5, "bold": ["A1", "B1", "C1"], "open": ["B2", "B3", "B4", "C2", "C3", "C4"], "widths": {"A": 100, "B": 100}},
             "hint": "Click a cell and type to replace what is there. Use Delete to clear a cell.",
             "checks": [fix(text("B3", "Tennis")), fix(text("B4", "")), fix(value("C2", 5))],
             "solution": ["B3: Tennis", "B4: ", "C2: 5"]},
        ]})

    # ---------- Lesson 6: Quiz and project ----------
    out.append({
        "id": "section-1-quiz-and-project", "title": "Quiz and Project: My Shopping List",
        "summary": "Check what you learned in Section 1, then type a shopping list, first here on the page and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 1 in a nutshell",
             "html": "<ul><li>A <strong>spreadsheet</strong> is a grid of cells that can do sums for you.</li>"
                     "<li>Each <strong>cell</strong> has a <strong>reference</strong>: its column letter and row number, like B3.</li>"
                     "<li>The <strong>Name Box</strong> shows which cell you picked. The <strong>formula bar</strong> shows what is in it.</li>"
                     "<li><strong>Text</strong> lines up on the left and <strong>numbers</strong> on the right.</li>"
                     "<li><kbd>Enter</kbd> saves a cell, <kbd>Esc</kbd> cancels and <kbd>Delete</kbd> clears.</li></ul>"
                     "<p>Answer the questions below, then build the project.</p>"},
            {"type": "quiz", "ask": "What is the cell reference of the cell in column D, row 7?",
             "options": ["D7", "7D", "D-7", "Row 7 column D"],
             "answer": 0, "explain": "A cell reference is the column letter followed by the row number, with nothing in between: D7."},
            {"type": "quiz", "ask": "Columns are named with letters, and rows are named with numbers.",
             "options": ["True", "False"], "answer": 0,
             "explain": "True. Columns are lettered A, B, C across the top, and rows are numbered 1, 2, 3 down the side."},
            {"type": "quiz", "ask": "Which part of the Excel window shows what is really in the selected cell, such as a formula?",
             "options": ["The formula bar", "The Name Box", "A sheet tab", "The ribbon"],
             "answer": 0, "explain": "The formula bar shows what is in the cell. The cell itself shows the result."},
            {"type": "quiz", "ask": "A cell holds 30 cm. Why can't Excel add it to other numbers?",
             "options": ["The letters make it text, not a number", "The number is too big", "Excel cannot add centimetres", "It needs a full stop at the end"],
             "answer": 0, "explain": "The letters cm turn it into text, which lines up on the left and cannot be added. Put the unit in the heading instead."},
            {"type": "quiz", "ask": "Which of these is a whole Excel file that can hold many sheets?",
             "options": ["A workbook file", "A sheet tab", "A Name Box", "A table"],
             "answer": 0, "explain": "The file is a workbook. It can hold many sheets, each with its own sheet tab."},
            {"type": "quiz", "ask": "You double-click the line on the right of a column letter. What happens?",
             "options": ["The column gets wide enough for its longest entry", "The column is deleted", "Every cell in the column is cleared", "The column is hidden"],
             "answer": 0, "explain": "Double-clicking the line between two column letters makes the column fit its widest entry."},
            {"type": "fill", "ask": "Complete the sentences about cell references.",
             "code": ["B4 is in column [[B]], row [[4]].", "The [[Name Box]] shows it."],
             "extra": ["formula bar", "row B"],
             "explain": "In B4 the letter is the column and the number is the row. The Name Box shows the reference of the selected cell."},
            {"type": "fill", "ask": "Complete the sentences about typing in a cell.",
             "code": ["[[Tab]] saves and moves right.", "[[Enter]] saves and moves down."],
             "extra": ["Esc", "Delete"],
             "explain": "Tab saves the cell and moves one cell right. Enter saves it and moves one cell down."},
            {"type": "code", "project": True, "title": "Project: My shopping list",
             "html": "<p>Type this shopping list into the sheet:</p>"
                     "<ul><li>Headings: <strong>Item</strong> in A1 and <strong>Price</strong> in B1.</li>"
                     "<li>Items in A2 to A5: <strong>Bread</strong>, <strong>Milk</strong>, <strong>Eggs</strong> and <strong>Apples</strong>.</li>"
                     "<li>Prices in B2 to B5: <strong>1.20</strong>, <strong>0.95</strong>, <strong>2.50</strong> and <strong>1.80</strong>. Type numbers only, with no money sign.</li></ul>"
                     "<p>The total in B6 is already there. When everything is right it shows <strong>6.45</strong>. Then make column A wider if you need to.</p>"
                     "<p>Excel shows 1.20 as 1.2. That is fine: in Section 5 you will learn to show prices with two decimal places.</p>",
             "sheet": {"cells": {"A6": "Total", "B6": "=B2+B3+B4+B5"}, "cols": 3, "rows": 7, "bold": ["A6", "B6"], "target": ["A1", "B1", "A2", "A3", "A4", "A5", "B2", "B3", "B4", "B5"]},
             "hint": "Type each item, then press Tab to move to its price. Press Enter, then click the next cell in column A. If the total is wrong, look for a price on the left: it was typed as text.",
             "checks": [fix(text("A1", "Item")), fix(text("B1", "Price")), fix(text("A2", "Bread")), fix(text("A3", "Milk")), fix(text("A4", "Eggs")), fix(text("A5", "Apples")),
                        fix(value("B6", 6.45, label="The total in B6 shows 6.45", fail="The total in B6 should be 6.45. It shows {got}. Check each price is a plain number."))],
             "solution": ["A1: Item", "B1: Price", "A2: Bread", "B2: 1.20", "A3: Milk", "B3: 0.95", "A4: Eggs", "B4: 2.50", "A5: Apples", "B5: 1.80"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and try the same project in the real program. The practice file has the total ready in B6, just like the sheet above.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Type the headings, items and prices.</li><li>Make column A wider so every item fits.</li>"
                     "<li>Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "remember": REM[6]},
        ]})
    return out


def balance_first(lessons_, section):
    """Spreads the right answer of each lesson's FIRST four-option quiz over A to D (it was A in 39% of lessons).
    Sets "pos" (0 = A, see generate.py) in turn, starting one letter later in each section, and moves on one letter if that would make three
    of the same letter in a row inside the lesson. Run by every make_excel_section*.py main()."""
    import hashlib

    def letter(les, n, st):
        order = sorted(range(len(st["options"])), key=lambda k: hashlib.md5((f'{les["id"]}-{n}' + st["options"][k]).encode()).hexdigest())
        if sorted(st["options"]) == ["False", "True"]:
            order = sorted(range(2), key=lambda k: st["options"][k] != "True")
        if st.get("pos") is not None and len(st["options"]) == 4:
            rest = [k for k in order if k != st["answer"]]
            order = rest[:st["pos"]] + [st["answer"]] + rest[st["pos"]:]
        return order.index(st["answer"])

    before = []   # the right letters of the earlier lessons, so a run of three across two lessons is avoided too
    for i, les in enumerate(lessons_):
        quizzes = [(n, st) for n, st in enumerate(les["steps"], 1) if st["type"] == "quiz"]
        first = next(((n, st) for n, st in quizzes if len(st["options"]) == 4), None)
        if first and first[1].get("pos") is None:
            for shift in range(4):
                first[1]["pos"] = (i + section + shift) % 4
                seq = before[-2:] + [letter(les, n, st) for n, st in quizzes]
                if not any(seq[k] == seq[k + 1] == seq[k + 2] for k in range(len(seq) - 2)):
                    break
        before += [letter(les, n, st) for n, st in quizzes]


def main():
    data = {"lessons": lessons()}
    balance_first(data["lessons"], 1)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-1.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-1.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
