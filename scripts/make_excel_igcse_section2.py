"""Builds content/excel-igcse/section-2.json (Excel for IGCSE ICT, Section 2 Named Cells and Ranges). Run: python3 scripts/make_excel_igcse_section2.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes2.py. Practice files: scripts/make_excel_igcse_practice.py.

All data and tasks are original (no booklet text or files). The engine (js/excel-course.js) has the sheet option "names": true (Name Box names cells, Formulas > Define Name,
Name Manager) and "named": {"Rate": "B1"} for names that exist at the start. Solution lines: "Name B2:B6 as Sold", "Delete name Sold".
Checks: named_range (name, refers) and uses_name (cell, name); the generator wants a "cell" on every sheet check, so named_range carries A1.
Menu paths checked on Microsoft support pages (22 Dec 2026): Define and use names in formulas (a name starts with a letter, an underscore or a backslash; no spaces;
255 characters; capitals are not told apart; C, c, R and r are not allowed; a name cannot look like a cell reference; the Name Box makes workbook-level names; the arrow
lists the names; Formulas > Defined Names > Define Name; Formulas > Defined Names > Name Manager (create, edit, delete); Create from Selection is Ctrl + Shift + F3).
Not claimed: Ctrl + F3 for the Name Manager (not checked). The backslash first character is left out of the lessons on purpose (approved 22 Dec 2026)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, text as _text, fix  # noqa: E402
from make_excel_section2 import val, refs  # noqa: E402
from make_excel_section3 import fn  # noqa: E402
from make_excel_igcse_section1 import balance  # noqa: E402,F401  (same quiz-slot pattern)

XC = Path(__file__).resolve().parent.parent / "content" / "excel-igcse"


def img(name, alt, w=640, h=480):
    return {"src": f"excel-igcse/{name}.svg", "alt": alt, "width": w, "height": h}


def text(cell, word):
    return fix(_text(cell, word))


def named(name, refers):
    """The name exists and refers to exactly these cells (B1, or B2:B9)."""
    return chk("named_range", "A1", f"{name} names {refers}",
               f"The name {name} should refer to {refers}. {{got}}.", name=name, refers=refers)


def uses(cell, name):
    return chk("uses_name", cell, f"{cell} uses the name {name}",
               f"{cell} should use the name {name} in its formula, not a cell reference. It has {{got}}.", name=name)


# Key word cards, as Mark approved them (22 Dec 2026)
T = {
    "Name": ("A word you give to a cell or range, so a formula can use it instead of the cell reference.", "Rate", None),
    "Valid name": ("A name Excel accepts: it starts with a letter or underscore and has no spaces.", "Tax_rate", None),
    "Name Box": ("The box at the left of the formula bar. It shows the selected cell, and you can type a name in it.", "B1", "B1"),
    "Define Name": ("The Formulas button that opens a box where you type a name and check which cells it refers to.", None, None),
    "Name Manager": ("A list of every name and its cells. You delete a name here.", None, None),
    "Refers to": ("The cells a name stands for.", "=Sheet1!$B$1", None),
    "Range": ("A block of cells next to each other, written with a colon.", "B2:B9", "B2:B9"),
    "Named range": ("A group of cells with one name.", "Sold for B2:B9", "Sold"),
    "Name in a formula": ("Type the name where the cell reference would go.", "=Rate*B3", "Rate"),
    "#NAME?": ("An error meaning Excel does not know a word in the formula, such as a misspelt or deleted name.", None, None),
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
    1: ["A formula can use a name instead of the cell reference.",
        "A name starts with a letter or underscore, has no spaces, and cannot look like a cell (B3).",
        "Capitals do not matter: Rate and RATE are the same name.",
        "A good name says what is inside: Tax_rate, not x."],
    2: ["Select the cell, click the Name Box, type the name, press Enter.",
        "Formulas > Define Name does the same job and shows what the name refers to.",
        "Typing a name that exists goes to those cells.",
        "To change or delete a name, use the Name Manager."],
    3: ["Select the whole range first, then type the name.",
        "Leave out headings and totals.",
        "Use a range name inside a function, such as =SUM(Sold).",
        "The arrow beside the Name Box lists the names. Pick one to select its cells."],
    4: ["Type the name where the cell reference would go: =Rate*B3, =SUM(Sold).",
        "A name always points at the same cells, like $B$1, so copying the formula does not change it.",
        "#NAME? means check the spelling, or whether the name was deleted.",
        "A name moves with its cells when you insert or delete rows. If its cells are deleted it shows #REF!."],
    5: ["The Book Fair uses a named cell, a named range, names in formulas and exact typing."],
}

# "In Excel" and "Exam tip" boxes
NAMEBOX_BOX = {"win": "Enter", "mac": "Return",
               "note": "Select the cell or cells <strong>first</strong>, click the Name Box (left of the formula bar), type the name and press Enter. A name made in the Name Box works in the whole workbook. "
                       "If the name is not allowed, Excel shows a message and does not make it."}
DEFINE_BOX = {"path": "Formulas > Defined Names > Define Name",
              "note": "The <strong>New Name</strong> box has a <strong>Name</strong> box and a <strong>Refers to</strong> box. Check the cells in Refers to, such as <strong>=Sheet1!$B$1</strong>, then click <strong>OK</strong>. "
                      "The $ signs mean the name always points at the same cells."}
MANAGER_BOX = {"path": "Formulas > Defined Names > Name Manager",
               "note": "The Name Manager lists every name with the cells it refers to. You can add, change or delete names here. "
                       "You <strong>cannot</strong> delete or change a name from the Name Box, only from the Name Manager."}
LIST_BOX = {"mouse": "click the arrow at the right end of the Name Box.",
            "note": "The list shows every name in the workbook. Click a name to select its cells."}
CREATE_BOX = {"path": "Formulas > Defined Names > Create from Selection",
              "win": "Ctrl + Shift + F3",
              "note": "Select the headings and the cells under them first. This makes names from the headings. It is a handy shortcut in Excel, but <strong>the practice sheets on this page do not have it</strong>, "
                      "so name your cells with the Name Box or Define Name here."}
USE_BOX = {"path": "Formulas > Defined Names > Use in Formula, then click the name",
           "win": "F3",
           "note": "Typing the name is quicker. Excel may also show a list of names as you type, so you can pick one. Spelling matters, so check what you typed."}
EXAM_NAME = {"exam": True, "title": "Exam tip: use the exact name",
             "note": "Use the name the question gives you, spelt exactly the same. Capitals do not matter, but spelling does: <strong>Price</strong> and <strong>Prise</strong> are different names. "
                     "Also check the cells: a range name that misses a row, or includes a heading, can give a wrong total without any error message."}
EXAM_TASK = {"exam": True, "title": "Exam tip: do the steps in order",
             "note": "Name the cells <strong>before</strong> you type the formulas that use the names. Then look at each formula bar to check it shows the name, not a cell reference."}

BOOK = {"A1": "Price per book", "B1": "4", "A3": "Day", "B3": "Books sold", "C3": "Income",
        "A4": "Mon", "B4": "18", "A5": "Tue", "B5": "25", "A6": "Wed", "B6": "12", "A7": "Thu", "B7": "30", "A8": "Fri", "B8": "21",
        "A10": "Total sold", "A11": "Most sold", "A12": "Average sold"}


def lessons():
    out = []
    tax = {"A1": "Tax rate", "B1": "0.2", "A3": "Item", "B3": "Price", "C3": "Tax",
           "A4": "Pens", "B4": "50", "C4": "=B4*Rate", "A5": "Ruler", "B5": "80", "C5": "=B5*Rate", "A6": "Bag", "B6": "30", "C6": "=B6*Rate"}

    # ---------- Lesson 1: Why name a cell ----------
    out.append({
        "id": "why-name-a-cell", "title": "Why Name a Cell?",
        "summary": "Give a cell a name such as Rate, so a formula says what it means instead of showing a cell reference.",
        "steps": [
            {"type": "learn", "title": "A word instead of B1",
             "html": "<p>A formula such as <strong>=B4*B1</strong> works, but you have to look at B1 to find out what it is. A <strong>name</strong> fixes that. You give the cell a word, such as <strong>Rate</strong>, and the formula becomes <strong>=B4*Rate</strong>.</p><!--term-->"
                     "<p>Click <strong>B1</strong> below. The <strong>Name Box</strong> shows <strong>Rate</strong> instead of B1, because that cell already has the name.</p>",
             "terms": [term("Name")],
             "image": img("why-name-a-cell", "Two versions of the same tax formula. =B4*B1 needs you to look at B1 to find out what it is. =B4*Rate says what the cell holds, because B1 has been given the name Rate"),
             "sheet": {"cells": tax, "cols": 4, "rows": 7, "names": True, "named": {"Rate": "B1"}, "bold": ["A3", "B3", "C3"], "open": ["B1"], "target": ["C4", "C5", "C6"]},
             "after": "<p>Look at C4 with <strong>Show formulas</strong>. It says <strong>=B4*Rate</strong>, which is easy to read: price times rate. Change the rate in B1 and all the tax amounts change.</p>",
             "cheat": [{"code": "=B4*Rate", "say": "A formula that uses the name Rate"}],
             "remember": REM[1][:1]},
            {"type": "quiz", "ask": "What is the main benefit of giving a cell a name?",
             "options": ["The formula is easier to read, because the name says what the cell holds", "The cell is locked so nobody can change it", "The formula works out the answer faster", "The cell is coloured so it stands out"],
             "answer": 0, "explain": "A name makes a formula easier to read and to check. It does not lock the cell, change the speed or add any colour."},
            {"type": "learn", "title": "What counts as a valid name?",
             "html": "<p>Excel has rules for names. A <strong>valid name</strong> is one that Excel accepts.</p><!--term-->"
                     "<ul><li>It starts with a <strong>letter</strong> or an <strong>underscore</strong> (_).</li>"
                     "<li>It has <strong>no spaces</strong>. Use an underscore or a full stop instead: <strong>Tax_rate</strong>.</li>"
                     "<li>It <strong>cannot look like a cell</strong>, such as B3 or Tax2. The letters R and C on their own are not allowed either.</li>"
                     "<li>Capitals do not matter: <strong>Rate</strong> and <strong>RATE</strong> are the same name.</li></ul>"
                     "<p>Try it: click <strong>B1</strong>, click the Name Box, and type <strong>Tax rate</strong> with a space. Press <kbd>Enter</kbd> and read the message. Then try <strong>Tax_rate</strong>.</p>",
             "terms": [term("Valid name")],
             "image": img("valid-names", "A table of names. Tax_rate and Pocket_money are valid. Tax rate is not valid because it has a space, 3Rate is not valid because it starts with a number, and B3 is not valid because it looks like a cell"),
             "sheet": {"cells": {"A1": "Tax rate", "B1": "0.2"}, "cols": 3, "rows": 3, "names": True, "bold": ["A1"], "open": [], "target": ["B1"]},
             "after": "<p>Excel tells you when a name is not allowed and does not make it. Choose a name that says what the cell holds: <strong>Tax_rate</strong> is much better than <strong>x</strong>.</p>",
             "remember": REM[1][1:]},
            {"type": "quiz", "ask": "Which of these is a valid name for a cell?",
             "options": ["Tax_rate", "Tax rate", "3Rate", "B3"],
             "answer": 0, "explain": "Tax_rate starts with a letter and has no spaces. Tax rate has a space, 3Rate starts with a number, and B3 looks like a cell reference."},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B1 has the name Rate and holds 0.2. B4 holds 50. What does the formula =B4*Rate show?",
             "sheet": {"cells": {"A1": "Tax rate", "B1": "0.2", "A4": "Price", "B4": "50"}, "cols": 3, "rows": 5, "names": True, "named": {"Rate": "B1"}, "lock_all": True},
             "options": ["10", "50", "0.2", "#NAME?"],
             "answer": 0, "explain": "The name Rate stands for B1, which holds 0.2. So the formula is 50 \u00d7 0.2, which is 10."},
            {"type": "fill", "ask": "Complete the sentences about names.",
             "code": ["A [[name]] is a word that stands for a cell.", "It has no [[spaces]]", "and cannot look like a cell such as [[B3]]."],
             "extra": ["colour", "formula"],
             "explain": "A name is a word that stands for a cell. It has no spaces, and it cannot look like a cell reference such as B3."},
            {"type": "code", "title": "Your turn: use the name",
             "html": "<p>The cell <strong>B1</strong> already has the name <strong>Rate</strong> (0.1). The tax formulas in <strong>C4</strong> and <strong>C5</strong> use a typed number instead.</p>"
                     "<p>Retype both formulas so they use the name <strong>Rate</strong>.</p>",
             "sheet": {"cells": {"A1": "Tax rate", "B1": "0.1", "A3": "Item", "B3": "Price", "C3": "Tax", "A4": "Pens", "B4": "50", "C4": "=B4*0.1", "A5": "Ruler", "B5": "80", "C5": "=B5*0.1"},
                       "cols": 4, "rows": 6, "names": True, "named": {"Rate": "B1"}, "bold": ["A3", "B3", "C3"], "open": ["C4", "C5"], "target": ["C4", "C5"]},
             "hint": "In C4 type =B4*Rate and press Enter. In C5 type =B5*Rate.",
             "checks": [val("C4", 5, formula=True), uses("C4", "Rate"), val("C5", 8, formula=True), uses("C5", "Rate")],
             "solution": ["C4: =B4*Rate", "C5: =B5*Rate"]},
        ]})

    # ---------- Lesson 2: Naming a cell ----------
    book1 = {"A1": "Price per book", "B1": "4", "A3": "Day", "B3": "Books sold", "C3": "Income", "A4": "Mon", "B4": "18"}
    out.append({
        "id": "naming-a-cell", "title": "Naming a Cell",
        "summary": "Name a cell with the Name Box or Define Name, jump to it by name, and change or delete a name with the Name Manager.",
        "steps": [
            {"type": "learn", "title": "The Name Box",
             "html": "<p>The <strong>Name Box</strong> sits at the left of the formula bar. Until now it has only shown the cell you picked, such as B1. You can also <strong>type a name in it</strong>.</p><!--term-->"
                     "<p>To name a cell: click the cell, click the Name Box, type the name, and press <kbd>Enter</kbd>.</p>"
                     "<p>Try it: click <strong>B1</strong> (the price of one book). Name it <strong>Price</strong>. Then click another cell and click B1 again. The Name Box now shows <strong>Price</strong>.</p>",
             "terms": [term("Name Box")],
             "image": img("name-box-steps", "Three steps: click the cell B1, click the Name Box and type Price, then press Enter. Afterwards the Name Box shows Price whenever B1 is selected"),
             "excel": NAMEBOX_BOX,
             "sheet": {"cells": book1, "cols": 4, "rows": 6, "names": True, "bold": ["A3", "B3", "C3"], "open": [], "target": ["B1"]},
             "after": "<p>A name made in the Name Box works across the whole workbook. If you type a name that Excel does not allow, you get a message, and the name is not made.</p>",
             "cheat": [{"code": "Name Box", "say": "Left of the formula bar: type a name, press Enter"}],
             "remember": REM[2][:1]},
            {"type": "quiz", "ask": "You want to give B1 the name Price. What do you do first?",
             "options": ["Click B1, then type the name in the Name Box", "Type Price in B1", "Type =Price in B1", "Delete B1"],
             "answer": 0, "explain": "Select the cell first, then type the name in the Name Box and press Enter. Typing Price in B1 would only put the word in the cell."},
            {"type": "learn", "title": "Define Name",
             "html": "<p>The second way is the <strong>Define Name</strong> button on the <strong>Formulas</strong> tab.</p><!--term-->"
                     "<p>It opens a box with a <strong>Name</strong> and a <strong>Refers to</strong> line. <strong>Refers to</strong> shows the cells the name stands for, such as <strong>=Sheet1!$B$1</strong>.</p><!--term-->"
                     "<p>Try it: click <strong>B1</strong>, click <strong>Define Name</strong>, type <strong>Price</strong> and click <strong>OK</strong>. Then type <strong>Price</strong> in the Name Box and press <kbd>Enter</kbd>. The Name Box takes you to B1.</p>",
             "terms": [term("Define Name"), term("Refers to")],
             "image": img("define-name-box", "The Define Name box with Name set to Price and Refers to set to =Sheet1!$B$1. The Refers to line shows the cell the name stands for"),
             "excel": DEFINE_BOX,
             "sheet": {"cells": book1, "cols": 4, "rows": 6, "names": True, "bold": ["A3", "B3", "C3"], "open": [], "target": ["B1"]},
             "after": "<p>Typing a name that exists, in the Name Box, <strong>selects its cells</strong>. That is a quick way to find a cell in a big sheet.</p>",
             "remember": REM[2][1:3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B1 has the name Price. You click C6, then type Price in the Name Box and press Enter. What happens?",
             "options": ["B1 is selected", "C6 is renamed Price", "Excel shows an error", "The word Price is typed in C6"],
             "answer": 0, "explain": "A name that already exists takes you to its cells. Excel does not make a second Price, and it does not type anything in a cell."},
            {"type": "learn", "title": "The Name Manager",
             "html": "<p>The <strong>Name Manager</strong> is a list of every name in the workbook and the cells it refers to.</p><!--term-->"
                     "<p>It is the place to <strong>change</strong> or <strong>delete</strong> a name. The Name Box cannot do that: typing a name in the Name Box only makes it or goes to it.</p>"
                     "<p>Try it: name a cell, click <strong>Name Manager</strong>, select the name and click <strong>Delete</strong>.</p>",
             "terms": [term("Name Manager")],
             "image": img("name-manager-list", "The Name Manager with two names. Price refers to =Sheet1!$B$1 and Sold refers to =Sheet1!$B$4:$B$8. Buttons beside the list say New, Edit and Delete"),
             "excel": MANAGER_BOX,
             "sheet": {"cells": book1, "cols": 4, "rows": 6, "names": True, "named": {"Price": "B1"}, "bold": ["A3", "B3", "C3"], "open": [], "target": ["B1"]},
             "after": "<p>Be careful with deleting. A formula that uses a deleted name shows <strong>#NAME?</strong>. You will meet that error in Lesson 4.</p>",
             "cheat": [{"code": "Formulas > Name Manager", "say": "Change or delete names"}],
             "remember": REM[2][3:]},
            {"type": "fill", "ask": "Complete the sentences about naming a cell.",
             "code": ["Click the cell, then type the name in the [[Name Box]].", "Press [[Enter]] to make the name.", "To delete a name, use the [[Name Manager]]."],
             "extra": ["Fill handle", "Escape"],
             "explain": "Select the cell, type the name in the Name Box and press Enter. A name is changed or deleted in the Name Manager."},
            {"type": "code", "title": "Your turn: name a cell",
             "html": "<p>The VAT rate is in <strong>B1</strong>. Give that cell the name <strong>Rate</strong>.</p>",
             "sheet": {"cells": {"A1": "VAT rate", "B1": "0.15", "A3": "Price", "B3": "40"}, "cols": 3, "rows": 4, "names": True, "bold": ["A1"], "open": [], "target": ["B1"]},
             "hint": "Click B1, click the Name Box, type Rate and press Enter. Or use Formulas > Define Name.",
             "checks": [named("Rate", "B1")],
             "solution": ["Name B1 as Rate"]},
            {"type": "code", "title": "Find the mistake: the wrong cell",
             "html": "<p>The name <strong>Rate</strong> should stand for the rate in <strong>B1</strong>, but it was given to <strong>B3</strong> (the price).</p>"
                     "<p>Delete the name <strong>Rate</strong> in the Name Manager, then name <strong>B1</strong> as <strong>Rate</strong>.</p>",
             "sheet": {"cells": {"A1": "Discount rate", "B1": "0.1", "A3": "Price", "B3": "40"}, "cols": 3, "rows": 4, "names": True, "named": {"Rate": "B3"}, "bold": ["A1"], "open": [], "target": ["B1"]},
             "hint": "Click Name Manager, select Rate and click Delete. Then click B1 and type Rate in the Name Box.",
             "checks": [named("Rate", "B1")],
             "solution": ["Delete name Rate", "Name B1 as Rate"]},
        ]})

    # ---------- Lesson 3: Naming a range ----------
    sold = {"A1": "Day", "B1": "Sold", "A2": "Mon", "B2": "6", "A3": "Tue", "B3": "9", "A4": "Wed", "B4": "4", "A5": "Thu", "B5": "7", "A6": "Fri", "B6": "5", "A8": "Total"}
    out.append({
        "id": "naming-a-range", "title": "Naming a Range",
        "summary": "Give a whole block of cells one name, and use it inside a function such as SUM.",
        "steps": [
            {"type": "learn", "title": "A name for many cells",
             "html": "<p>A <strong>range</strong> is a block of cells next to each other. You write it with a colon: <strong>B2:B6</strong> means B2, B3, B4, B5 and B6.</p><!--term-->"
                     "<p>A <strong>named range</strong> is a group of cells with one name. So <strong>Sold</strong> can stand for B2:B6, and <strong>=SUM(Sold)</strong> adds up all five cells.</p><!--term-->",
             "terms": [term("Range"), term("Named range")],
             "image": img("named-range", "A column of five numbers from B2 to B6 with a bracket around them labelled Sold. The formula =SUM(Sold) is the same as =SUM(B2:B6) and gives 31"),
             "after": "<p>Naming a range is the same as naming a cell, with one extra step: <strong>select the whole range first</strong>. Then type the name in the Name Box.</p>"},
            {"type": "quiz", "ask": "How many cells are in the range B2:B6?",
             "options": ["5", "4", "6", "2"],
             "answer": 0, "explain": "B2, B3, B4, B5 and B6 make five cells. The colon means \u201cfrom B2 to B6\u201d, and both ends count."},
            {"type": "learn", "title": "Select, then name",
             "html": "<p>Try it. Drag from <strong>B2</strong> down to <strong>B6</strong> to select the five sales. Click the Name Box, type <strong>Sold</strong> and press <kbd>Enter</kbd>.</p>"
                     "<p>Then click <strong>B8</strong> and type <strong>=SUM(Sold)</strong>. The answer is <strong>31</strong>.</p>"
                     "<p>Leave out the heading (B1) and any total. A name should cover only the numbers you want to work with.</p>",
             "sheet": {"cells": sold, "cols": 3, "rows": 9, "names": True, "bold": ["A1", "B1", "A8"], "open": ["B8"], "target": ["B2", "B3", "B4", "B5", "B6", "B8"]},
             "after": "<p>Excel keeps the name tied to those cells. If you change a number in the range, the total changes too.</p>",
             "cheat": [{"code": "=SUM(Sold)", "say": "Add up every cell in the range called Sold"}],
             "remember": REM[3][:3]},
            {"type": "quiz", "title": "Choose the range",
             "ask": "A table has headings in row 1, daily sales in B2 to B6 and a total in B8. Which cells should the name Sold cover?",
             "sheet": {"cells": sold | {"B8": "=SUM(B2:B6)"}, "cols": 3, "rows": 9, "bold": ["A1", "B1", "A8", "B8"], "lock_all": True},
             "options": ["B2:B6", "B1:B6", "B2:B8", "B1:B8"],
             "answer": 0, "explain": "Name only the sales. B1 is a heading, and B8 is the total, which would make the total count itself."},
            {"type": "learn", "title": "Find a name again",
             "html": "<p>Names can pile up in a big workbook. The <strong>arrow</strong> at the right end of the Name Box lists them. Click a name and Excel selects its cells.</p>"
                     "<p>Try it: name <strong>B2:B6</strong> as <strong>Sold</strong>, click away, then use the arrow to find it again.</p>",
             "excel": LIST_BOX,
             "sheet": {"cells": sold, "cols": 3, "rows": 9, "names": True, "bold": ["A1", "B1", "A8"], "open": [], "target": ["B2"]},
            
             "cheat": [{"code": "Name Box arrow", "say": "Lists every name"}],
             "remember": REM[3][3:]},
            {"type": "learn", "title": "Create from Selection (a note)",
             "html": "<p>Excel can also name cells from their headings. If you select a heading and the cells under it, Excel names the cells after the heading.</p>",
             "excel": CREATE_BOX},
            {"type": "quiz", "title": "Predict the result",
             "ask": "Sold is the range B2:B6. B2 to B6 hold 6, 9, 4, 7 and 5. What does =SUM(Sold) show?",
             "sheet": {"cells": sold, "cols": 3, "rows": 9, "names": True, "named": {"Sold": "B2:B6"}, "bold": ["A1", "B1", "A8"], "lock_all": True},
             "options": ["31", "5", "9", "#NAME?"],
             "answer": 0, "explain": "6 + 9 + 4 + 7 + 5 is 31. The name Sold stands for all five cells, so SUM adds them all."},
            {"type": "fill", "ask": "Complete the sentences about ranges.",
             "code": ["B2:B6 is a [[range]] of five cells.", "Select the range [[first]],", "then type the name in the [[Name Box]]."],
             "extra": ["column", "last"],
             "explain": "B2:B6 is a range. Select the whole range first, then type the name in the Name Box and press Enter."},
            {"type": "code", "title": "Your turn: name a range",
             "html": "<p>The marks are in <strong>B2</strong> to <strong>B6</strong>. Do two things:</p>"
                     "<ol><li>Name the range <strong>B2:B6</strong> as <strong>Marks</strong>.</li><li>In <strong>B8</strong> type a formula with the function <strong>AVERAGE</strong> that uses the name.</li></ol>",
             "sheet": {"cells": {"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "6", "A3": "T2", "B3": "9", "A4": "T3", "B4": "4", "A5": "T4", "B5": "7", "A6": "T5", "B6": "4", "A8": "Average"},
                       "cols": 3, "rows": 9, "names": True, "bold": ["A1", "B1", "A8"], "target": ["B2", "B8"]},
             "hint": "Drag from B2 to B6, then type Marks in the Name Box. Click B8 and type =AVERAGE(Marks).",
             "checks": [named("Marks", "B2:B6"), val("B8", 6, formula=True), fn("B8", "AVERAGE"), uses("B8", "Marks")],
             "solution": ["Name B2:B6 as Marks", "B8: =AVERAGE(Marks)"]},
            {"type": "code", "title": "Find the mistake: a row left out",
             "html": "<p>The name <strong>Sold</strong> should cover all five sales (<strong>B2:B6</strong>), but it stops at <strong>B5</strong>. The total in <strong>B8</strong> is too small.</p>"
                     "<p>Delete the name, then name <strong>B2:B6</strong> as <strong>Sold</strong>. The total should show <strong>31</strong>.</p>",
             "sheet": {"cells": sold | {"B8": "=SUM(Sold)"}, "cols": 3, "rows": 9, "names": True, "named": {"Sold": "B2:B5"}, "bold": ["A1", "B1", "A8", "B8"], "target": ["B2"]},
             "hint": "Open the Name Manager, select Sold and click Delete. Then drag from B2 to B6 and type Sold in the Name Box.",
             "checks": [named("Sold", "B2:B6"), val("B8", 31, formula=True)],
             "solution": ["Delete name Sold", "Name B2:B6 as Sold"]},
        ]})

    # ---------- Lesson 4: Using names in formulas ----------
    disc = {"A1": "Discount", "B1": "0.1", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Pens", "B4": "40", "A5": "Ruler", "B5": "25", "A6": "Bag", "B6": "60"}
    out.append({
        "id": "using-names-in-formulas", "title": "Using Names in Formulas",
        "summary": "Type a name in a formula, see what #NAME? and #REF! mean, and learn how names move when you insert or delete rows.",
        "steps": [
            {"type": "learn", "title": "Type the name where the reference goes",
             "html": "<p>To use a name in a formula, <strong>type the name where the cell reference would go</strong>.</p><!--term-->"
                     "<p>The sale price is the price times what is left after the discount. Click <strong>C4</strong> below and type <strong>=B4*(1-Discount)</strong>. Then do the same in C5 and C6, changing only the price cell.</p>"
                     "<p>A name always points at the same cells, just like <strong>$B$1</strong>. So you can copy a formula that uses a name down a column, and the name will not move.</p>",
             "terms": [term("Name in a formula")],
             "excel": USE_BOX,
             "sheet": {"cells": disc, "cols": 4, "rows": 7, "names": True, "named": {"Discount": "B1"}, "bold": ["A3", "B3", "C3"], "open": ["C4", "C5", "C6"], "target": ["C4", "C5", "C6"]},
             "after": "<p>Check the answers: 36, 22.5 and 54. Change the discount in B1 and every sale price changes.</p>",
             "cheat": [{"code": "=B4*(1-Discount)", "say": "Price after a discount held in a named cell"}, {"code": "=SUM(Sold)", "say": "Add a named range"}],
             "remember": REM[4][:2]},
            {"type": "quiz", "ask": "A cell called Rate holds the tax rate. Which formula uses it correctly in C4?",
             "options": ["=B4*Rate", "=B4*\"Rate\"", "=B4*Rate()", "=B4 Rate"],
             "answer": 0, "explain": "Type the name where the reference would go. Quote marks turn it into text, brackets make it a function call, and a space needs an operator."},
            {"type": "learn", "title": "What #NAME? means",
             "html": "<p>If Excel does not know a word in your formula, it shows <strong>#NAME?</strong>.</p><!--term-->"
                     "<p>Look at <strong>C5</strong> below. The formula says <strong>=B5*Rte</strong>, but the name is <strong>Rate</strong>. Excel cannot find <strong>Rte</strong>.</p>"
                     "<p>The two usual causes are a <strong>misspelt name</strong> and a name that was <strong>deleted</strong>. Check the spelling first, then look in the Name Manager.</p>",
             "terms": [term("#NAME?")],
             "image": img("name-errors", "Two errors. =B5*Rte shows #NAME? because the name is spelt Rate. =B4*Rate shows #REF! after the cells that Rate stood for were deleted"),
             "sheet": {"cells": {"A1": "Tax rate", "B1": "0.2", "A3": "Item", "B3": "Price", "C3": "Tax", "A4": "Pens", "B4": "50", "C4": "=B4*Rate", "A5": "Ruler", "B5": "80", "C5": "=B5*Rte"},
                       "cols": 4, "rows": 6, "names": True, "named": {"Rate": "B1"}, "bold": ["A3", "B3", "C3"], "open": ["C5"], "target": ["C5"]},
             "after": "<p>Fix it by retyping the formula with the correct spelling.</p>",
             "remember": REM[4][2:3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "The name Tax is deleted in the Name Manager. A cell still holds =B4*Tax. What does that cell show?",
             "options": ["#NAME?", "0", "#REF!", "The old answer"],
             "answer": 0, "explain": "The formula uses a word that Excel no longer knows, so it shows #NAME?. The cell does not keep the old answer."},
            {"type": "learn", "title": "Names move with their cells",
             "html": "<p>A name follows its cells. Try it below: click a cell in row 3 and click <strong>Insert Row</strong>. Then open the <strong>Name Manager</strong>.</p>"
                     "<p><strong>Sold</strong> was B2:B6. After you insert a row inside it, the name grows to <strong>B2:B7</strong>, so the new row is included. Names also move down when you insert a row above them.</p>"
                     "<p>If you delete the cells a name stands for, the name has nothing left to point at, and formulas that use it show <strong>#REF!</strong>. Use <strong>Undo</strong> to bring them back.</p>",
             "sheet": {"cells": sold | {"B8": "=SUM(Sold)"}, "cols": 3, "rows": 10, "names": True, "named": {"Sold": "B2:B6"}, "insdel": True, "bold": ["A1", "B1", "A8", "B8"], "open": []},
             "after": "<p>You do not have to fix names yourself after inserting or deleting rows. Excel does it.</p>",
             "remember": REM[4][3:]},
            {"type": "quiz", "ask": "Sold is B2:B6. You insert a new row above row 4. What does Sold refer to afterwards?",
             "options": ["B2:B7", "B2:B6", "B3:B7", "B2:B5"],
             "answer": 0, "explain": "The new row is inside the range, so the range grows by one row, to B2:B7. A new row in the middle of a range becomes part of it."},
            {"type": "fill", "ask": "Complete the sentences about names in formulas.",
             "code": ["Type the [[name]] where the cell reference would go.", "A misspelt name gives [[#NAME?]].", "A name always points at the [[same]] cells."],
             "extra": ["#REF!", "next"],
             "explain": "Type the name where the cell reference would go. A name Excel does not know gives #NAME?. A name always points at the same cells."},
            {"type": "code", "title": "Find the mistake: #NAME?",
             "html": "<p>The name <strong>Rate</strong> is on <strong>B1</strong>. Two formulas in column C show <strong>#NAME?</strong> because the name was misspelt.</p>"
                     "<p>Retype the formulas in <strong>C4</strong> and <strong>C5</strong> with the correct name.</p>",
             "sheet": {"cells": {"A1": "Tax rate", "B1": "0.2", "A3": "Item", "B3": "Price", "C3": "Tax", "A4": "Pens", "B4": "50", "C4": "=B4*Rte", "A5": "Ruler", "B5": "80", "C5": "=B5*Rat"},
                       "cols": 4, "rows": 6, "names": True, "named": {"Rate": "B1"}, "bold": ["A3", "B3", "C3"], "open": ["C4", "C5"], "target": ["C4", "C5"]},
             "hint": "In C4 type =B4*Rate. In C5 type =B5*Rate.",
             "checks": [val("C4", 10, formula=True), uses("C4", "Rate"), val("C5", 16, formula=True), uses("C5", "Rate")],
             "solution": ["C4: =B4*Rate", "C5: =B5*Rate"]},
            {"type": "code", "title": "Your turn: name it and use it",
             "html": "<p>The discount is in <strong>B1</strong>. Do two things:</p>"
                     "<ol><li>Name <strong>B1</strong> as <strong>Discount</strong>.</li><li>In <strong>C4</strong> and <strong>C5</strong> type a formula for the sale price: the price times (1 \u2212 Discount). Use the name.</li></ol>",
             "sheet": {"cells": {"A1": "Discount", "B1": "0.1", "A3": "Item", "B3": "Price", "C3": "Sale", "A4": "Pens", "B4": "40", "A5": "Ruler", "B5": "25"},
                       "cols": 4, "rows": 6, "names": True, "bold": ["A3", "B3", "C3"], "target": ["B1", "C4", "C5"]},
             "hint": "Click B1, type Discount in the Name Box and press Enter. Then in C4 type =B4*(1-Discount) and in C5 type =B5*(1-Discount).",
             "checks": [named("Discount", "B1"), val("C4", 36, formula=True), uses("C4", "Discount"), val("C5", 22.5, formula=True), uses("C5", "Discount")],
             "solution": ["Name B1 as Discount", "C4: =B4*(1-Discount)", "C5: =B5*(1-Discount)"]},
        ]})

    # ---------- Lesson 5: Quiz and exam task ----------
    out.append({
        "id": "section-2-quiz-and-exam-task", "title": "Quiz and Exam Task: The Book Fair",
        "summary": "Check what you know about names, then try an exam-style task that uses a named cell, a named range and names in formulas.",
        "steps": [
            {"type": "quiz", "ask": "Which of these is a valid name?",
             "options": ["Book_price", "Book price", "2Books", "C1"],
             "answer": 0, "explain": "Book_price starts with a letter and has no space. Book price has a space, 2Books starts with a number, and C1 looks like a cell."},
            {"type": "quiz", "ask": "Where do you type a name to give the selected cells that name?",
             "options": ["The Name Box", "The Name Manager's delete button", "The status bar", "The sheet tab"],
             "answer": 0, "explain": "Select the cells, click the Name Box, type the name and press Enter. The Name Manager is where you change or delete names."},
            {"type": "quiz", "ask": "Sold is the range B4:B8. Which formula adds up all of its cells?",
             "options": ["=SUM(Sold)", "=SUM(\"Sold\")", "=Sold+SUM", "=SUM B4:B8"],
             "answer": 0, "explain": "Type the name inside the function where the range would go: =SUM(Sold)."},
            {"type": "quiz", "ask": "A formula shows #NAME?. What should you check first?",
             "options": ["The spelling of the name in the formula", "Whether the sheet is saved", "The width of the column", "The colour of the cell"],
             "answer": 0, "explain": "#NAME? means Excel does not know a word in the formula. A misspelt or deleted name is the usual cause."},
            {"type": "quiz", "ask": "True or false: the Name Box can delete a name.",
             "options": ["False", "True"],
             "answer": 0, "explain": "The Name Box can only make a name or go to one. To change or delete a name, use the Name Manager."},
            {"type": "quiz", "ask": "Rate and RATE are typed in two formulas. How does Excel treat them?",
             "options": ["As the same name", "As two different names", "As an error", "As text"],
             "answer": 0, "explain": "Capitals do not matter in names. Spelling does."},
            {"type": "learn", "title": "Read the task first",
             "html": "<p>A school book fair sold books on five days. The price of one book is in <strong>B1</strong>, and the books sold each day are in <strong>B4</strong> to <strong>B8</strong>.</p>"
                     "<p>Do these steps <strong>in order</strong>:</p>"
                     "<ol><li>Name cell <strong>B1</strong> as <strong>Price</strong>.</li>"
                     "<li>Name the range <strong>B4:B8</strong> as <strong>Sold</strong>.</li>"
                     "<li>In <strong>C4</strong> to <strong>C8</strong> type formulas for the income: the price times the books sold. Use the name <strong>Price</strong>.</li>"
                     "<li>In <strong>B10</strong> use <strong>SUM</strong> with the name <strong>Sold</strong>.</li>"
                     "<li>In <strong>B11</strong> use <strong>MAX</strong> with the name <strong>Sold</strong>.</li>"
                     "<li>In <strong>B12</strong> use <strong>AVERAGE</strong> with the name <strong>Sold</strong>.</li></ol>"
                     "<p>Read each line twice before you start. The next step is the sheet.</p>",
             "excel": EXAM_NAME},
            {"type": "code", "title": "Exam task: The Book Fair",
             "html": "<p>Do the six steps above. When you click Submit, the checks look at the names, the formulas and the answers.</p>",
             "sheet": {"cells": BOOK, "cols": 4, "rows": 13, "names": True, "bold": ["A1", "A3", "B3", "C3", "A10", "A11", "A12"],
                       "target": ["B1", "B4", "C4", "C5", "C6", "C7", "C8", "B10", "B11", "B12"]},
             "excel": EXAM_TASK,
             "hint": "Click B1 and type Price in the Name Box. Drag from B4 to B8 and type Sold. Then C4 is =Price*B4, and B10 is =SUM(Sold).",
             "checks": [named("Price", "B1"), named("Sold", "B4:B8"),
                        val("C4", 72, formula=True), val("C5", 100, formula=True), val("C6", 48, formula=True), val("C7", 120, formula=True), val("C8", 84, formula=True),
                        uses("C4", "Price"), uses("C8", "Price"),
                        val("B10", 106, formula=True, label="The total in B10 shows 106"), fn("B10", "SUM"), uses("B10", "Sold"),
                        val("B11", 30, formula=True, label="The most sold in B11 shows 30"), fn("B11", "MAX"), uses("B11", "Sold"),
                        val("B12", 21.2, formula=True, label="The average in B12 shows 21.2"), fn("B12", "AVERAGE"), uses("B12", "Sold")],
             "solution": ["Name B1 as Price", "Name B4:B8 as Sold", "C4: =Price*B4", "C5: =Price*B5", "C6: =Price*B6", "C7: =Price*B7", "C8: =Price*B8",
                          "B10: =SUM(Sold)", "B11: =MAX(Sold)", "B12: =AVERAGE(Sold)"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and try the exam task in the real program.</p>"
                     "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Name the cells with the Name Box, then check them in <strong>Formulas > Name Manager</strong>.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save when you finish (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>The practice file has the data and the six steps beside it. Then open the model answer to compare.</p>",
             "remember": REM[5]},
        ]})
    return out


def widen(lessons_):
    """Gives a column a width when its text is longer than the default column fits (about 7 letters), so no label is cut off."""
    for les in lessons_:
        for st in les["steps"]:
            sh = st.get("sheet")
            if not sh or "widths" in sh:
                continue
            need = {}
            for k, v in sh["cells"].items():
                v = str(v)
                col = "".join(ch for ch in k if ch.isalpha())
                if not v.startswith("=") and not v.replace(".", "").isdigit() and len(v) > 7:
                    need[col] = max(need.get(col, 0), min(180, 11 * len(v) + 14))
            if need:
                sh["widths"] = need


def main():
    data = {"lessons": lessons()}
    widen(data["lessons"])
    balance(data["lessons"])
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-2.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-2.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
