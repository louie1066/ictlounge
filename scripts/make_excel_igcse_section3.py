"""Builds content/excel-igcse/section-3.json (Excel for IGCSE ICT, Section 3 Rounding and Counting). Run: python3 scripts/make_excel_igcse_section3.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes3.py. Practice files: scripts/make_excel_igcse_practice.py.

All data and tasks are original (no booklet text or files). The engine (js/excel-course.js) gained INT in this section (rounds down: INT(-8.9) is -9).
ROUND with a negative number of digits, COUNT, COUNTA and COUNTIF (quoted text and comparisons, a cell reference, & joins, * and ?) already worked.
Key word cards and Remember lines were approved by Mark on 22 Dec 2026.
Facts checked on Microsoft support pages (22 Dec 2026): INT rounds down (INT(8.9) is 8, INT(-8.9) is -9); ROUND(number, num_digits): more than 0 is decimal places,
0 is the nearest integer, less than 0 rounds to the left of the decimal point (ROUND(2.15,1) is 2.2, ROUND(2.149,1) is 2.1, ROUND(-1.475,2) is -1.48);
COUNT counts numbers and dates and not empty cells, logical values, text or errors in a range; COUNTA counts every cell that holds anything, including errors and
empty text (""), and not empty cells; COUNTIF(range, criteria): the range can be a named range, the criteria can be a number, an expression, a cell reference or text,
and * and ? are wildcards; INT and ROUND are in the Math and trigonometry list, COUNT, COUNTA, COUNTBLANK and COUNTIF are under Formulas > More Functions > Statistical.
Not claimed: whether COUNTIF capitals matter (not checked), ROUNDUP and ROUNDDOWN (not in the plan)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val, refs  # noqa: E402
from make_excel_section3 import fn  # noqa: E402
from make_excel_section4 import HANDLE_BOX  # noqa: E402
from make_excel_igcse_section1 import balance  # noqa: E402
from make_excel_igcse_section2 import img, named, uses, widen, XC  # noqa: E402


def absref(cell, ref):
    """The cell's formula uses this cell with both $ signs (and never without them)."""
    return chk("absolute_ref", cell, f"{cell} locks {ref} with $ signs", f"{cell} should lock {ref} with $ signs, as in $A$2. It has {{got}}.", ref=ref)


# Key word cards, as Mark approved them (22 Dec 2026)
T = {
    "Integer": ("A whole number with no decimal part, such as 7, 0 or -3.", "7", None),
    "INT": ("Rounds a number down to the nearest whole number.", "=INT(8.9) shows 8", "INT"),
    "ROUND": ("Rounds a number to the number of decimal places you choose.", "=ROUND(2.149,1) shows 2.1", "ROUND"),
    "Digits": ("The second part of ROUND. It says how many decimal places to keep.", "=ROUND(B3,2)", "2"),
    "Displayed value": ("What you see in the cell. A number format can hide decimals while the real value stays the same.", "2.1 shown, 2.149 stored", None),
    "Place value": ("The value of a digit because of where it sits: ones, tens, hundreds.", "In 4567, the 5 is 500", "500"),
    "Negative digits": ("A minus number in ROUND. It rounds to the left of the decimal point.", "=ROUND(4567,-2) shows 4600", "-2"),
    "COUNT": ("Counts the cells that hold numbers.", "=COUNT(B2:B9)", "COUNT"),
    "COUNTA": ("Counts the cells that are not empty.", "=COUNTA(A2:A9)", "COUNTA"),
    "Text": ("Letters, words or symbols in a cell, such as a name. COUNT does not count it.", "Maths", None),
    "Blank cell": ("A cell with nothing in it, not even a space.", None, None),
    "Criteria": ("The test COUNTIF uses to decide which cells to count.", '"Fiction"', None),
    "Comparison operator": ("A symbol that compares: > more, < less, >= more or equal, <= less or equal, <> not equal.", '">=10"', ">="),
    "& (join)": ("Joins a comparison to a cell's value, so the criteria can come from a cell.", '">="&E1', "&"),
    "Locked range": ("A range with $ signs. It does not move when you copy the formula.", "$B$2:$B$9", None),
    "Criteria cell": ("A cell that holds the thing to count. Change the cell and the answer changes.", "E2", None),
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
    1: ["INT gives the whole number at or below the number: INT(8.9) is 8.",
        "INT never rounds up. INT(8.9) is 8, not 9.",
        "With a negative number, INT goes to the smaller whole number: INT(-8.9) is -9.",
        "INT always goes down. ROUND(8.9,0) goes to the nearest whole number, which is 9."],
    2: ["=ROUND(number, digits): the number first, then how many decimal places to keep.",
        "A 5 or more rounds up: ROUND(2.15,1) is 2.2. A 4 or less stays: ROUND(2.149,1) is 2.1.",
        "ROUND changes the real value. The Decrease Decimal button only changes how it looks.",
        "To round an answer, put the calculation inside ROUND: =ROUND(AVERAGE(B2:B6),1)."],
    3: ["Digits -1 is the nearest 10, -2 the nearest 100, and -3 the nearest 1000.",
        "ROUND(4567,-1) is 4570, ROUND(4567,-2) is 4600 and ROUND(4567,-3) is 5000.",
        "Positive digits: decimal places. Zero: a whole number. Negative: tens, hundreds, thousands.",
        "Exactly halfway goes up: ROUND(250,-2) is 300."],
    4: ["COUNT counts numbers and dates. COUNTA counts every cell that is not blank.",
        "Text is counted by COUNTA but not by COUNT.",
        "To count only text, use =COUNTA(A2:A9)-COUNT(A2:A9) or =COUNTIF(A2:A9,\"*\"). The first works when the range holds only numbers and text.",
        "A cell holding a space is not blank, so COUNTA counts it."],
    5: ["=COUNTIF(range, criteria): where to look, then what to count.",
        "Text goes in quotes: =COUNTIF(C2:C9,\"Fiction\"). A cell reference needs no quotes: =COUNTIF(C2:C9,E1).",
        "A comparison goes in quotes: \">=10\" or \"<5\". Without the quotes, Excel shows an error.",
        "To compare with the value in a cell, join it on with &: =COUNTIF(B2:B9,\">=\"&E1)."],
    6: ["A named range works in COUNTIF like it does in SUM: =COUNTIF(Sold,\">=10\").",
        "If you copy a COUNTIF down, lock the range with $: $B$2:$B$9. A name does the same job.",
        "Leave the criteria cell without $ so it changes row by row: =COUNTIF($B$2:$B$9,E2).",
        "A name is easier to read and cannot slip when you copy."],
    7: ["Sports Day uses names, COUNT, COUNTA, COUNTIF, ROUND and INT."],
}

# "In Excel" and "Exam tip" boxes
INT_BOX = {"path": "Formulas > Math & Trig > INT",
           "note": "Or type <strong>=INT(</strong> in the cell. Excel shows <strong>number</strong> under the cell: the number to round down."}
ROUND_BOX = {"path": "Formulas > Math & Trig > ROUND",
             "note": "Or type <strong>=ROUND(</strong> in the cell. Excel shows <strong>number</strong> and <strong>num_digits</strong> under the cell. Num_digits is the <strong>Digits</strong> in this lesson."}
COUNT_BOX = {"path": "Formulas > More Functions > Statistical",
             "note": "<strong>COUNT</strong>, <strong>COUNTA</strong>, <strong>COUNTBLANK</strong> and <strong>COUNTIF</strong> are in this list. You can also type the function name in the cell."}
COUNTIF_BOX = {"path": "Formulas > More Functions > Statistical > COUNTIF",
               "note": "Or type <strong>=COUNTIF(</strong> in the cell. Excel shows the two parts under the cell: <strong>range</strong> and <strong>criteria</strong>."}
EXAM_ROUND = {"exam": True, "title": "Exam tip: use ROUND when the question says round",
              "note": "If a question asks you to round, use the <strong>ROUND</strong> function. Making a column narrower, or pressing <strong>Decrease Decimal</strong>, only changes how the number looks. "
                      "The real value stays the same. Show the ROUND function in the formula bar."}
EXAM_QUOTES = {"exam": True, "title": "Exam tip: check every quote mark",
               "note": "A missing quote mark is a common slip. Check that every <strong>\"Red\"</strong> and <strong>\"&gt;=4.5\"</strong> has a quote mark at <strong>both</strong> ends. "
                       "A cell reference such as B22 never has quote marks."}
EXAM_TASK = {"exam": True, "title": "Exam tip: check each answer makes sense",
             "note": "Name the cells <strong>before</strong> you use the names. A count can never be bigger than the number of rows in the table. "
                     "If an answer looks odd, look at the formula bar: the range may be too short, or a quote mark may be missing."}

PENCILS = {"A1": "Pencils", "B1": "100", "A2": "In a pack", "B2": "12", "A3": "Full packs"}
FRUIT = {"A1": "Kilos", "B1": "1.2", "A2": "Price per kilo", "B2": "2.49", "A3": "Cost", "B3": "=B1*B2", "A4": "To pay"}
MARKS = {"A1": "Test", "B1": "Mark", "A2": "T1", "B2": "6", "A3": "T2", "B3": "7", "A4": "T3", "B4": "7", "A5": "T4", "B5": "9"}
SCORES = {"A1": "Name", "B1": "Score", "A2": "Ali", "B2": "8", "A3": "Bea", "B3": "Absent", "A4": "Cy", "B4": "6", "A5": "Dee",
          "A6": "Eli", "B6": "9", "A7": "Fay", "B7": "Absent", "A8": "Gus", "B8": "7"}
BOOKS = {"A1": "Title", "B1": "Genre", "C1": "Pages",
         "A2": "Sea Storm", "B2": "Fiction", "C2": "210", "A3": "Lost Map", "B3": "Fiction", "C3": "150", "A4": "Moon Base", "B4": "Fiction", "C4": "320",
         "A5": "Big Cat", "B5": "Fact", "C5": "90", "A6": "Red Fox", "B6": "Fact", "C6": "60", "A7": "Old Ship", "B7": "Fact", "C7": "180",
         "A8": "Star Gate", "B8": "Fiction", "C8": "275", "A9": "Deep Sea", "B9": "Fiction", "C9": "120"}
DRINKS = {"A1": "Drink", "A2": "Tea", "A3": "Juice", "A4": "Tea", "A5": "Milk", "A6": "Juice", "A7": "Tea", "A8": "Juice", "A9": "Tea"}
SPORTS = {"A1": "Sports Day: Long Jump", "A3": "Name", "B3": "House", "C3": "Distance (m)",
          "A4": "Ali", "B4": "Red", "C4": "4.62", "A5": "Bea", "B5": "Blue", "C5": "5.18", "A6": "Cy", "B6": "Red", "C6": "3.95", "A7": "Dee", "B7": "Green", "C7": "4.87",
          "A8": "Eli", "B8": "Blue", "C8": "Absent", "A9": "Fay", "B9": "Green", "C9": "5.41", "A10": "Gus", "B10": "Red", "A11": "Hal", "B11": "Blue", "C11": "4.09",
          "A13": "Jumps measured", "A14": "Names entered", "A15": "Cells with text", "A16": "Red house entries", "A17": "Jumps of 4.5 m or more",
          "A18": "Longest jump (1 place)", "A19": "Average jump (2 places)", "A20": "Ali's jump, whole metres", "A22": "House to count", "B22": "Blue", "A23": "Entries from that house"}


def lessons():
    out = []

    # ---------- Lesson 1: INT ----------
    out.append({
        "id": "int-cutting-off-the-decimals", "title": "INT: Cutting Off the Decimals",
        "summary": "Use INT to round a number down to a whole number, and see how INT is different from ROUND.",
        "steps": [
            {"type": "learn", "title": "Down to a whole number",
             "html": "<p>An <strong>integer</strong> is a whole number, with no decimal part.</p><!--term-->"
                     "<p>The <strong>INT</strong> function takes a number and gives you the whole number at or below it. It simply drops the decimals, and it <strong>always goes down</strong>.</p><!--term-->"
                     "<p>Try it: change <strong>B1</strong> to <strong>3.2</strong>, then to <strong>7.99</strong>. Watch B2.</p>",
             "terms": [term("Integer"), term("INT")],
             "image": img("int-number-line", "Two number lines. 8.9 sits between 8 and 9 and INT moves it left to 8. -8.2 sits between -9 and -8 and INT moves it left to -9, because INT always goes down"),
             "excel": INT_BOX,
             "sheet": {"cells": {"A1": "Number", "B1": "8.9", "A2": "INT", "B2": "=INT(B1)"}, "cols": 3, "rows": 3, "bold": ["A1"], "open": ["B1"], "target": ["B1"]},
             "after": "<p>INT(3.2) is 3, and INT(7.99) is 7. INT does <strong>not</strong> round to the nearest. 7.99 is very close to 8, but INT still gives 7.</p>",
             "cheat": [{"code": "=INT(B1)", "say": "Round B1 down to a whole number"}],
             "remember": REM[1][:2]},
            {"type": "quiz", "ask": "What does =INT(8.9) show?",
             "options": ["8", "9", "8.9", "0.9"],
             "answer": 0, "explain": "INT drops the decimal part and always goes down, so 8.9 becomes 8. It does not round up to 9."},
            {"type": "learn", "title": "INT and ROUND are different",
             "html": "<p>The table shows INT beside <strong>ROUND(number,0)</strong>, which rounds to the <strong>nearest</strong> whole number.</p>"
                     "<p>Look at the last row. <strong>-8.2</strong> is between -9 and -8. INT goes down to <strong>-9</strong>. ROUND goes to the nearest, which is <strong>-8</strong>. "
                     "With a negative number, going down means going <strong>away from zero</strong>.</p>",
             "sheet": {"cells": {"A1": "Number", "B1": "INT", "C1": "ROUND to 0", "A2": "8.9", "B2": "=INT(A2)", "C2": "=ROUND(A2,0)", "A3": "8.2", "B3": "=INT(A3)", "C3": "=ROUND(A3,0)",
                                 "A4": "-8.2", "B4": "=INT(A4)", "C4": "=ROUND(A4,0)"}, "cols": 4, "rows": 5, "bold": ["A1", "B1", "C1"], "lock_all": True},
             "after": "<p>For 8.9, INT gives 8 and ROUND gives 9. For 8.2 they agree. For -8.2 they disagree again.</p>",
             "remember": REM[1][2:]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =INT(-3.2) show?",
             "options": ["-4", "-3", "3", "-3.2"],
             "answer": 0, "explain": "-3.2 is between -4 and -3. INT goes down, which is towards the smaller number, so the answer is -4."},
            {"type": "fill", "ask": "Complete the sentences about INT.",
             "code": ["INT gives the [[whole number]] at or below the number.", "INT(8.9) is [[8]].", "INT(-8.9) is [[-9]]."],
             "extra": ["9", "-8"],
             "explain": "INT always goes down. INT(8.9) is 8, and INT(-8.9) is -9, because -9 is smaller than -8.9."},
            {"type": "code", "title": "Your turn: full packs",
             "html": "<p>A pack holds the number of pencils in <strong>B2</strong>. You have the number of pencils in <strong>B1</strong>.</p>"
                     "<p>In <strong>B3</strong> type a formula with <strong>INT</strong> that shows how many <strong>full</strong> packs you can make. Divide B1 by B2.</p>",
             "sheet": {"cells": PENCILS, "cols": 3, "rows": 4, "open": ["B3"], "target": ["B3"]},
             "hint": "Type =INT(B1/B2) and press Enter. 100 divided by 12 is 8.33, and INT drops the .33.",
             "checks": [val("B3", 8, formula=True), fn("B3", "INT"), refs("B3", 2)],
             "solution": ["B3: =INT(B1/B2)"]},
            {"type": "code", "title": "Find the mistake: the wrong function",
             "html": "<p>115 pencils go into packs of 12. Only <strong>9</strong> packs are full. The formula in <strong>B3</strong> shows <strong>10</strong>, because ROUND went up.</p>"
                     "<p>Retype the formula in B3 so that it uses <strong>INT</strong> and shows 9.</p>",
             "sheet": {"cells": {"A1": "Pencils", "B1": "115", "A2": "In a pack", "B2": "12", "A3": "Full packs", "B3": "=ROUND(B1/B2,0)"}, "cols": 3, "rows": 4, "open": ["B3"], "target": ["B3"]},
             "hint": "Type =INT(B1/B2). A pack that is not full does not count.",
             "checks": [val("B3", 9, formula=True), fn("B3", "INT")],
             "solution": ["B3: =INT(B1/B2)"]},
        ]})

    # ---------- Lesson 2: ROUND ----------
    out.append({
        "id": "round-choosing-the-decimal-places", "title": "ROUND: Choosing the Decimal Places",
        "summary": "Use ROUND to keep the number of decimal places you choose, and learn why ROUND is different from Decrease Decimal.",
        "steps": [
            {"type": "learn", "title": "Keep the decimals you want",
             "html": "<p>The <strong>ROUND</strong> function rounds a number to the number of decimal places you choose.</p><!--term-->"
                     "<p>It has two parts: the number, then the <strong>digits</strong>. The digits say how many decimal places to keep.</p><!--term-->"
                     "<p>Try it: change <strong>B1</strong> to <strong>2.15</strong>, and then to <strong>2.149</strong>. Watch the three answers.</p>",
             "terms": [term("ROUND"), term("Digits")],
             "image": img("round-digits", "ROUND of 2.149 with digits 0 gives 2, with digits 1 gives 2.1 and with digits 2 gives 2.15. The digit after the last one you keep decides: 5 or more rounds up, 4 or less stays"),
             "excel": ROUND_BOX,
             "sheet": {"cells": {"A1": "Number", "B1": "2.149", "A2": "1 place", "B2": "=ROUND(B1,1)", "A3": "2 places", "B3": "=ROUND(B1,2)", "A4": "0 places", "B4": "=ROUND(B1,0)"},
                       "cols": 3, "rows": 5, "bold": ["A1"], "open": ["B1"], "target": ["B1"]},
             "after": "<p>Look at the digit <strong>after</strong> the last one you keep. If it is <strong>5 or more</strong>, round up. If it is 4 or less, the digit stays. "
                      "So ROUND(2.15,1) is 2.2, and ROUND(2.149,1) is 2.1.</p>",
             "cheat": [{"code": "=ROUND(B3,2)", "say": "Round B3 to 2 decimal places"}],
             "remember": REM[2][:2]},
            {"type": "quiz", "ask": "What does =ROUND(2.149,1) show?",
             "options": ["2.1", "2.2", "2.15", "2"],
             "answer": 0, "explain": "Keep one decimal place. The digit after the 1 is 4, which is less than 5, so the 1 stays and the answer is 2.1."},
            {"type": "learn", "title": "Looks or value?",
             "html": "<p>The <strong>Decrease Decimal</strong> button can also show fewer decimals. But it only changes <strong>how a number looks</strong>. "
                     "The number inside the cell does not change.</p><!--term-->"
                     "<p>Look at the picture. Both cells show 2.1. The first still holds <strong>2.149</strong>, so a formula that uses it will use 2.149. "
                     "The second holds <strong>2.1</strong> because ROUND changed the value.</p>"
                     "<p>If a question says to <strong>round</strong>, use ROUND.</p>",
             "terms": [term("Displayed value")],
             "image": img("display-vs-real", "Two cells that both show 2.1. After Decrease Decimal the formula bar still holds 2.149, so a formula that multiplies the cell by 10 gives 21.49. After ROUND the cell holds 2.1, so the same formula gives 21"),
             "excel": EXAM_ROUND,
             "remember": REM[2][2:3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B1 holds 2.149 but Decrease Decimal makes it show 2.1. What does =B1*10 show?",
             "options": ["21.49", "21", "21.0", "20"],
             "answer": 0, "explain": "Decrease Decimal only changes how B1 looks. B1 still holds 2.149, and 2.149 \u00d7 10 is 21.49."},
            {"type": "learn", "title": "Round an answer",
             "html": "<p>You can put a calculation <strong>inside</strong> ROUND. Excel works out the inside first, then rounds the answer.</p>"
                     "<p>The average of the four marks is <strong>7.25</strong>. In <strong>B8</strong> type <strong>=ROUND(AVERAGE(B2:B5),1)</strong> to show it with one decimal place.</p>"
                     "<p>A function inside another function is called a <strong>nested</strong> function.</p>",
             "sheet": {"cells": MARKS | {"A7": "Average", "B7": "=AVERAGE(B2:B5)", "A8": "Rounded"}, "cols": 3, "rows": 9, "bold": ["A1", "B1"], "open": ["B8"], "target": ["B8"]},
             "after": "<p>The answer is <strong>7.3</strong>: the digit after the 2 is 5, so it rounds up.</p>",
             "cheat": [{"code": "=ROUND(AVERAGE(B2:B5),1)", "say": "Average, rounded to 1 decimal place"}],
             "remember": REM[2][3:]},
            {"type": "fill", "ask": "Complete the sentences about ROUND.",
             "code": ["=ROUND(2.149, [[1]]) gives 2.1.", "A [[5]] or more rounds up.", "ROUND changes the [[real]] value."],
             "extra": ["2", "look"],
             "explain": "The digits say how many decimal places to keep. A digit of 5 or more rounds up. ROUND changes the real value, not just how it looks."},
            {"type": "code", "title": "Your turn: the price to pay",
             "html": "<p>The cost in <strong>B3</strong> is <strong>2.988</strong>. A shop cannot take a part of a cent.</p>"
                     "<p>In <strong>B4</strong> type a formula that rounds the cost in B3 to <strong>2 decimal places</strong>.</p>",
             "sheet": {"cells": FRUIT, "cols": 3, "rows": 5, "open": ["B4"], "target": ["B4"]},
             "hint": "Type =ROUND(B3,2) and press Enter.",
             "checks": [val("B4", 2.99, formula=True), fn("B4", "ROUND"), refs("B4", 1, allow=[2])],
             "solution": ["B4: =ROUND(B3,2)"]},
            {"type": "code", "title": "Find the mistake: the wrong digits",
             "html": "<p>The run was <strong>12.46</strong> km. The sum in <strong>B2</strong> should show it to the nearest <strong>whole</strong> kilometre, but it shows <strong>12.5</strong>.</p>"
                     "<p>Retype the formula so that it rounds to 0 decimal places.</p>",
             "sheet": {"cells": {"A1": "Run (km)", "B1": "12.46", "A2": "Whole km", "B2": "=ROUND(B1,1)"}, "cols": 3, "rows": 3, "open": ["B2"], "target": ["B2"]},
             "hint": "Type =ROUND(B1,0). Digits 0 gives a whole number.",
             "checks": [val("B2", 12, formula=True), fn("B2", "ROUND"), refs("B2", 1, allow=[0])],
             "solution": ["B2: =ROUND(B1,0)"]},
        ]})

    # ---------- Lesson 3: ROUND with negative digits ----------
    out.append({
        "id": "round-to-the-nearest-10-100-1000", "title": "ROUND to the Nearest 10, 100 or 1000",
        "summary": "Use a minus number of digits to round to tens, hundreds and thousands.",
        "steps": [
            {"type": "learn", "title": "Rounding to the left",
             "html": "<p>Digits do not have to be positive. A <strong>minus</strong> number rounds to the <strong>left</strong> of the decimal point.</p><!--term-->"
                     "<p>To use it, you need <strong>place value</strong>: each digit has a value from where it sits.</p><!--term-->"
                     "<p>Try it: change <strong>B1</strong> to <strong>4549</strong>, then <strong>4550</strong>. Watch the three answers.</p>",
             "terms": [term("Negative digits"), term("Place value")],
             "image": img("round-negative-digits", "The number 4567 with its digits labelled thousands, hundreds, tens and ones, matching ROUND digits of -3, -2, -1 and 0. ROUND(4567,-1) gives 4570, ROUND(4567,-2) gives 4600 and ROUND(4567,-3) gives 5000"),
             "sheet": {"cells": {"A1": "Crowd", "B1": "4567", "A2": "Nearest 10", "B2": "=ROUND(B1,-1)", "A3": "Nearest 100", "B3": "=ROUND(B1,-2)", "A4": "Nearest 1000", "B4": "=ROUND(B1,-3)"},
                       "cols": 3, "rows": 5, "bold": ["A1"], "open": ["B1"], "target": ["B1"]},
             "after": "<p>Digits <strong>-1</strong> is the nearest 10, <strong>-2</strong> the nearest 100 and <strong>-3</strong> the nearest 1000. "
                      "4549 rounds to 4500 for the nearest 100, but 4550 rounds up to 4600.</p>",
             "cheat": [{"code": "=ROUND(B1,-2)", "say": "Round B1 to the nearest 100"}],
             "remember": REM[3][:2]},
            {"type": "quiz", "ask": "What does =ROUND(4567,-2) show?",
             "options": ["4600", "4500", "4570", "5000"],
             "answer": 0, "explain": "Digits -2 rounds to the nearest 100. 4567 is between 4500 and 4600, and the 67 is more than half way, so it rounds up to 4600."},
            {"type": "learn", "title": "Three kinds of digits",
             "html": "<p>Change <strong>B1</strong> and watch the sheet. The digits go from 2 down to -2.</p>"
                     "<ul><li><strong>Positive</strong> digits keep decimal places.</li><li><strong>Zero</strong> gives a whole number.</li><li><strong>Negative</strong> digits round to the left: tens, hundreds, thousands.</li></ul>",
             "sheet": {"cells": {"A1": "Number", "B1": "1234.567", "A2": "Digits 2", "B2": "=ROUND(B1,2)", "A3": "Digits 1", "B3": "=ROUND(B1,1)", "A4": "Digits 0", "B4": "=ROUND(B1,0)",
                                 "A5": "Digits -1", "B5": "=ROUND(B1,-1)", "A6": "Digits -2", "B6": "=ROUND(B1,-2)"}, "cols": 3, "rows": 7, "bold": ["A1"], "open": ["B1"], "target": ["B1"]},
             "after": "<p>The answers are 1234.57, 1234.6, 1235, 1230 and 1200.</p>",
             "remember": REM[3][2:3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =ROUND(250,-2) show?",
             "options": ["300", "200", "250", "0"],
             "answer": 0, "explain": "250 is exactly half way between 200 and 300. When a number is exactly halfway, ROUND goes up, so the answer is 300.",
             "remember": REM[3][3:]},
            {"type": "fill", "ask": "Complete the sentences about negative digits.",
             "code": ["Digits -1 rounds to the nearest [[10]].", "Digits -2 rounds to the nearest [[100]].", "Digits -3 rounds to the nearest [[1000]]."],
             "extra": ["1", "5"],
             "explain": "Each step more negative moves one place to the left: tens, then hundreds, then thousands."},
            {"type": "code", "title": "Your turn: the newspaper crowd",
             "html": "<p>The crowd at a match was <strong>3862</strong>. A newspaper wants it rounded.</p>"
                     "<p>In <strong>B2</strong> round it to the nearest <strong>100</strong>. In <strong>B3</strong> round it to the nearest <strong>1000</strong>.</p>",
             "sheet": {"cells": {"A1": "Crowd", "B1": "3862", "A2": "Nearest 100", "A3": "Nearest 1000"}, "cols": 3, "rows": 4, "open": ["B2", "B3"], "target": ["B2", "B3"]},
             "hint": "In B2 type =ROUND(B1,-2). In B3 type =ROUND(B1,-3).",
             "checks": [val("B2", 3900, formula=True), fn("B2", "ROUND"), refs("B2", 1, allow=[2]), val("B3", 4000, formula=True), fn("B3", "ROUND"), refs("B3", 1, allow=[3])],
             "solution": ["B2: =ROUND(B1,-2)", "B3: =ROUND(B1,-3)"]},
            {"type": "code", "title": "Find the mistake: the wrong sign",
             "html": "<p>The crowd in <strong>B1</strong> should be rounded to the nearest <strong>100</strong>. The formula in <strong>B2</strong> shows <strong>3862</strong>, which has not changed.</p>"
                     "<p>Retype the formula so that it rounds to the nearest 100.</p>",
             "sheet": {"cells": {"A1": "Crowd", "B1": "3862", "A2": "Nearest 100", "B2": "=ROUND(B1,2)"}, "cols": 3, "rows": 3, "open": ["B2"], "target": ["B2"]},
             "hint": "Digits 2 keeps two decimal places. Use -2 to round to the nearest 100: =ROUND(B1,-2).",
             "checks": [val("B2", 3900, formula=True), fn("B2", "ROUND")],
             "solution": ["B2: =ROUND(B1,-2)"]},
        ]})

    # ---------- Lesson 4: COUNT and COUNTA ----------
    out.append({
        "id": "count-and-counta-numbers-and-text", "title": "COUNT and COUNTA: Numbers and Text",
        "summary": "Count numbers with COUNT, count every filled cell with COUNTA, and count only the text.",
        "steps": [
            {"type": "learn", "title": "COUNT counts numbers",
             "html": "<p>The table shows the scores in a quiz. Some pupils were absent, so their score says <strong>Absent</strong>, and one cell is empty.</p>"
                     "<p><strong>COUNT</strong> counts the cells that hold <strong>numbers</strong>. Click <strong>B10</strong> and type <strong>=COUNT(B2:B8)</strong>.</p><!--term-->",
             "terms": [term("COUNT")],
             "image": img("count-vs-counta", "A column of seven scores. Four are numbers, two say Absent and one is empty. COUNT counts the four numbers, COUNTA counts the four numbers and the two Absent cells, which is six, and neither counts the empty cell"),
             "excel": COUNT_BOX,
             "sheet": {"cells": SCORES | {"A10": "Numbers"}, "cols": 3, "rows": 11, "bold": ["A1", "B1"], "open": ["B10"], "target": ["B10"]},
             "after": "<p>The answer is <strong>4</strong>: the scores 8, 6, 9 and 7. The words and the empty cell are not numbers, so COUNT skips them.</p>",
             "cheat": [{"code": "=COUNT(B2:B8)", "say": "Count the cells that hold numbers"}],
             "remember": REM[4][:1]},
            {"type": "quiz", "ask": "Which cells does COUNT count?",
             "options": ["Only cells that hold numbers", "Every cell that is not blank", "Only cells that hold text", "Only blank cells"],
             "answer": 0, "explain": "COUNT counts numbers (and dates). Text and blank cells are left out. COUNTA is the one that counts every cell that is not blank."},
            {"type": "learn", "title": "COUNTA counts everything filled",
             "html": "<p><strong>COUNTA</strong> counts every cell that is <strong>not empty</strong>. That includes numbers <strong>and text</strong>.</p><!--term-->"
                     "<p><strong>Text</strong> means letters, words or symbols, such as <strong>Absent</strong>.</p><!--term-->"
                     "<p>A <strong>blank cell</strong> has nothing in it, so COUNTA skips it.</p><!--term-->"
                     "<p>Click <strong>B11</strong> and type <strong>=COUNTA(B2:B8)</strong>.</p>",
             "terms": [term("COUNTA"), term("Text"), term("Blank cell")],
             "sheet": {"cells": SCORES | {"A10": "Numbers", "B10": "=COUNT(B2:B8)", "A11": "Not blank"}, "cols": 3, "rows": 12, "bold": ["A1", "B1"], "open": ["B11"], "target": ["B11"]},
             "after": "<p>The answer is <strong>6</strong>: the four scores and the two Absent cells. Only the empty cell B5 is left out.</p>",
             "cheat": [{"code": "=COUNTA(B2:B8)", "say": "Count the cells that are not empty"}],
             "remember": REM[4][1:2] + REM[4][3:]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =COUNTA(B2:B8) show for the sheet below?",
             "sheet": {"cells": SCORES, "cols": 3, "rows": 9, "bold": ["A1", "B1"], "lock_all": True},
             "options": ["6", "4", "7", "2"],
             "answer": 0, "explain": "There are four numbers and two words, so six cells are filled. The empty cell is not counted."},
            {"type": "learn", "title": "Count only the text",
             "html": "<p>There are <strong>two ways</strong> to count only the text.</p>"
                     "<ul><li><strong>COUNTA minus COUNT</strong>: all the filled cells, take away the numbers.</li>"
                     "<li><strong>COUNTIF with a star</strong>: <strong>\"*\"</strong> matches any text.</li></ul>"
                     "<p>Click <strong>B12</strong> and type <strong>=COUNTA(B2:B8)-COUNT(B2:B8)</strong>. Then click <strong>B13</strong> and type <strong>=COUNTIF(B2:B8,\"*\")</strong>.</p>",
             "sheet": {"cells": SCORES | {"A10": "Numbers", "B10": "=COUNT(B2:B8)", "A11": "Not blank", "B11": "=COUNTA(B2:B8)", "A12": "Text cells", "A13": "Text again"},
                       "cols": 3, "rows": 14, "bold": ["A1", "B1"], "open": ["B12", "B13"], "target": ["B12", "B13"]},
             "after": "<p>Both answers are <strong>2</strong>: the two Absent cells. The subtraction works when the range holds only numbers and text. COUNTIF with a star counts the text cells directly.</p>",
             "cheat": [{"code": "=COUNTA(B2:B8)-COUNT(B2:B8)", "say": "Count the text cells"}, {"code": "=COUNTIF(B2:B8,\"*\")", "say": "Count the cells that hold text"}],
             "remember": REM[4][2:3]},
            {"type": "fill", "ask": "Complete the sentences about counting.",
             "code": ["COUNT counts cells that hold [[numbers]].", "COUNTA counts cells that are not [[blank]].", "COUNTA minus COUNT counts the [[text]] cells."],
             "extra": ["colours", "rows"],
             "explain": "COUNT counts numbers, and COUNTA counts every cell that is not blank. Taking COUNT away from COUNTA leaves the text cells."},
            {"type": "code", "title": "Your turn: count the entries",
             "html": "<p>A table shows the hours of sleep each night. Some nights say <strong>n/a</strong>, and one cell is empty.</p>"
                     "<ol><li>In <strong>B10</strong> count the cells that hold <strong>numbers</strong>.</li><li>In <strong>B11</strong> count the cells that are <strong>not blank</strong>.</li>"
                     "<li>In <strong>B12</strong> count the cells that hold <strong>text</strong>.</li></ol>",
             "sheet": {"cells": {"A1": "Day", "B1": "Hours", "A2": "Mon", "B2": "8", "A3": "Tue", "B3": "7", "A4": "Wed", "B4": "n/a", "A5": "Thu", "B5": "9", "A6": "Fri", "B6": "n/a",
                                 "A7": "Sat", "B7": "n/a", "A8": "Sun", "A10": "Numbers", "A11": "Not blank", "A12": "Text cells"},
                       "cols": 3, "rows": 13, "bold": ["A1", "B1"], "open": ["B10", "B11", "B12"], "target": ["B10", "B11", "B12"]},
             "hint": "B10: =COUNT(B2:B8). B11: =COUNTA(B2:B8). B12: =COUNTA(B2:B8)-COUNT(B2:B8).",
             "checks": [val("B10", 3, formula=True), fn("B10", "COUNT"), refs("B10", 1), val("B11", 6, formula=True), fn("B11", "COUNTA"), refs("B11", 1),
                        val("B12", 3, formula=True), refs("B12", 1)],
             "solution": ["B10: =COUNT(B2:B8)", "B11: =COUNTA(B2:B8)", "B12: =COUNTA(B2:B8)-COUNT(B2:B8)"]},
            {"type": "code", "title": "Find the mistake: counting names",
             "html": "<p>The formula in <strong>B8</strong> should count the <strong>names</strong> in A2 to A6. It shows <strong>0</strong>, because names are text.</p>"
                     "<p>Retype the formula with the function that counts text as well as numbers.</p>",
             "sheet": {"cells": {"A1": "Student", "A2": "Ali", "A3": "Bea", "A4": "Cy", "A5": "Dee", "A6": "Eli", "A8": "How many", "B8": "=COUNT(A2:A6)"}, "cols": 3, "rows": 9,
                       "bold": ["A1"], "open": ["B8"], "target": ["B8"]},
             "hint": "Type =COUNTA(A2:A6). COUNT only counts numbers.",
             "checks": [val("B8", 5, formula=True), fn("B8", "COUNTA"), refs("B8", 1)],
             "solution": ["B8: =COUNTA(A2:A6)"]},
        ]})

    # ---------- Lesson 5: COUNTIF ----------
    out.append({
        "id": "countif-counting-what-you-choose", "title": "COUNTIF: Counting What You Choose",
        "summary": "Count the cells that match text, a comparison such as >=200, or a value held in another cell.",
        "steps": [
            {"type": "learn", "title": "COUNTIF has two parts",
             "html": "<p><strong>COUNTIF</strong> counts only the cells that match a test. It has two parts: the <strong>range</strong> to look in, and the <strong>criteria</strong>.</p><!--term-->"
                     "<p>The table lists the books in a class library. Click <strong>B11</strong> and type <strong>=COUNTIF(B2:B9,\"Fiction\")</strong>.</p>",
             "terms": [term("Criteria")],
             "image": img("countif-two-parts", "The formula =COUNTIF(B2:B9,\"Fiction\") split into two parts: the range B2:B9, which is where to look, and the criteria \"Fiction\", which is what to count"),
             "excel": COUNTIF_BOX,
             "sheet": {"cells": BOOKS | {"A11": "Fiction books"}, "cols": 4, "rows": 12, "bold": ["A1", "B1", "C1"], "open": ["B11"], "target": ["B11"]},
             "after": "<p>The answer is <strong>5</strong>. COUNTIF counts the matching cells. It does not add up any numbers.</p>",
             "cheat": [{"code": "=COUNTIF(B2:B9,\"Fiction\")", "say": "How many cells in B2:B9 say Fiction"}],
             "remember": REM[5][:2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =COUNTIF(B2:B9,\"Fiction\") show for the sheet below?",
             "sheet": {"cells": BOOKS, "cols": 4, "rows": 10, "bold": ["A1", "B1", "C1"], "lock_all": True},
             "options": ["5", "3", "8", "2"],
             "answer": 0, "explain": "Five of the eight books say Fiction: Sea Storm, Lost Map, Moon Base, Star Gate and Deep Sea."},
            {"type": "learn", "title": "Counting with a comparison",
             "html": "<p>COUNTIF can count numbers that pass a test, such as 200 or more. For that, use a <strong>comparison operator</strong> inside quote marks.</p><!--term-->"
                     "<p>Click <strong>B12</strong> and type <strong>=COUNTIF(C2:C9,\"&gt;=200\")</strong>. Then click <strong>B13</strong> and type <strong>=COUNTIF(C2:C9,\"&lt;100\")</strong>.</p>",
             "terms": [term("Comparison operator")],
             "image": img("comparison-operators", "Six comparison operators for COUNTIF criteria: greater than, less than, greater than or equal to, less than or equal to, not equal to and equal to, each with an example in quote marks"),
             "excel": EXAM_QUOTES,
             "sheet": {"cells": BOOKS | {"A11": "Fiction books", "B11": "=COUNTIF(B2:B9,\"Fiction\")", "A12": "200 pages or more", "A13": "Under 100 pages"},
                       "cols": 4, "rows": 14, "bold": ["A1", "B1", "C1"], "open": ["B12", "B13"], "target": ["B12", "B13"]},
             "after": "<p>The answers are <strong>3</strong> (210, 320 and 275) and <strong>2</strong> (90 and 60). The whole comparison goes inside the quote marks.</p>",
             "cheat": [{"code": "=COUNTIF(C2:C9,\">=200\")", "say": "How many numbers are 200 or more"}],
             "remember": REM[5][2:3]},
            {"type": "quiz", "ask": "Which formula counts the books with fewer than 150 pages?",
             "options": ["=COUNTIF(C2:C9,\"<150\")", "=COUNTIF(C2:C9,<150)", "=COUNTIF(\"<150\",C2:C9)", "=COUNTIF(C2:C9,\"150<\")"],
             "answer": 0, "explain": "The range comes first, then the criteria. The comparison goes in quote marks, with the operator first: \"<150\"."},
            {"type": "learn", "title": "Use a cell, and join with &",
             "html": "<p>The criteria can come from a <strong>cell</strong>. Then you can change the cell and the answer changes. A cell reference needs no quote marks.</p>"
                     "<p>Click <strong>B16</strong> and type <strong>=COUNTIF(B2:B9,B15)</strong>. B15 says Fact, so it counts the fact books.</p>"
                     "<p>For a comparison, join the operator and the cell with <strong>&amp;</strong>. Click <strong>B18</strong> and type <strong>=COUNTIF(C2:C9,\"&gt;\"&amp;B17)</strong>.</p><!--term-->",
             "terms": [term("& (join)")],
             "sheet": {"cells": BOOKS | {"A11": "Fiction books", "B11": "=COUNTIF(B2:B9,\"Fiction\")", "A12": "200 pages or more", "B12": "=COUNTIF(C2:C9,\">=200\")", "A13": "Under 100 pages", "B13": "=COUNTIF(C2:C9,\"<100\")",
                                       "A15": "Genre to count", "B15": "Fact", "A16": "Books of that genre", "A17": "Pages above", "B17": "150", "A18": "Longer books"},
                       "cols": 4, "rows": 19, "bold": ["A1", "B1", "C1"], "open": ["B15", "B16", "B17", "B18"], "target": ["B16", "B18"]},
             "after": "<p>B16 shows <strong>3</strong> and B18 shows <strong>4</strong> (210, 320, 180 and 275). Change B15 to Fiction, or B17 to 200, and the answers change.</p>",
             "cheat": [{"code": "=COUNTIF(B2:B9,B15)", "say": "Count what the cell B15 says"}, {"code": "=COUNTIF(C2:C9,\">\"&B17)", "say": "Count numbers more than the value in B17"}],
             "remember": REM[5][3:]},
            {"type": "fill", "ask": "Complete the sentences about COUNTIF.",
             "code": ["Text goes in [[quotes]], such as \"Fiction\".", "A cell reference needs [[no]] quote marks.", "Join a comparison and a cell with [[&]]."],
             "extra": ["brackets", "commas"],
             "explain": "Text and comparisons go in quote marks. A cell reference does not. The & sign joins a comparison to the value in a cell."},
            {"type": "code", "title": "Your turn: hotel rooms",
             "html": "<p>A small hotel lists its rooms. Do three things:</p>"
                     "<ol><li>In <strong>B11</strong> count the <strong>Single</strong> rooms.</li><li>In <strong>B12</strong> count the rooms that cost <strong>more than 60</strong>.</li>"
                     "<li>In <strong>B15</strong> count the rooms of the type typed in <strong>B14</strong>. Use the cell, not typed text.</li></ol>",
             "sheet": {"cells": {"A1": "Room", "B1": "Price", "A2": "Single", "B2": "40", "A3": "Double", "B3": "65", "A4": "Single", "B4": "45", "A5": "Family", "B5": "90", "A6": "Double", "B6": "55",
                                 "A7": "Single", "B7": "38", "A8": "Family", "B8": "95", "A9": "Single", "B9": "42", "A11": "Single rooms", "A12": "Over 60", "A14": "Room to count", "B14": "Family", "A15": "Rooms of that type"},
                       "cols": 3, "rows": 16, "bold": ["A1", "B1"], "open": ["B11", "B12", "B15"], "target": ["B11", "B12", "B15"]},
             "hint": "B11: =COUNTIF(A2:A9,\"Single\"). B12: =COUNTIF(B2:B9,\">60\"). B15: =COUNTIF(A2:A9,B14).",
             "checks": [val("B11", 4, formula=True), fn("B11", "COUNTIF"), val("B12", 3, formula=True), fn("B12", "COUNTIF"),
                        val("B15", 2, formula=True), fn("B15", "COUNTIF"), refs("B15", 2)],
             "solution": ["B11: =COUNTIF(A2:A9,\"Single\")", "B12: =COUNTIF(B2:B9,\">60\")", "B15: =COUNTIF(A2:A9,B14)"]},
            {"type": "code", "title": "Find the mistake: the comparison is missing",
             "html": "<p>The formula in <strong>B11</strong> should count the books with <strong>200 pages or more</strong>. It shows <strong>0</strong>, because it only counts books with exactly 200 pages.</p>"
                     "<p>Retype the formula with a comparison.</p>",
             "sheet": {"cells": BOOKS | {"A11": "200 pages or more", "B11": "=COUNTIF(C2:C9,200)"}, "cols": 4, "rows": 12, "bold": ["A1", "B1", "C1"], "open": ["B11"], "target": ["B11"]},
             "hint": "Type =COUNTIF(C2:C9,\">=200\"). The comparison goes in quote marks.",
             "checks": [val("B11", 3, formula=True), fn("B11", "COUNTIF")],
             "solution": ["B11: =COUNTIF(C2:C9,\">=200\")"]},
        ]})

    # ---------- Lesson 6: COUNTIF with names and $ ----------
    clubs = {"A1": "Club", "A2": "Chess", "A3": "Art", "A4": "Chess", "A5": "Drama", "A6": "Art", "A7": "Chess", "A8": "Chess",
             "D1": "Club", "E1": "Members", "D2": "Chess", "D3": "Art", "D4": "Drama"}
    out.append({
        "id": "countif-with-names-and-dollar-signs", "title": "COUNTIF with Names and $ Signs",
        "summary": "Use a named range in COUNTIF, and lock a range with $ signs so you can copy the formula down.",
        "steps": [
            {"type": "learn", "title": "A named range in COUNTIF",
             "html": "<p>A named range works in COUNTIF just like it does in SUM. The cells <strong>A2:A9</strong> already have the name <strong>Drinks</strong>.</p>"
                     "<p>Click <strong>E2</strong> and type <strong>=COUNTIF(Drinks,\"Tea\")</strong>.</p>",
             "sheet": {"cells": DRINKS | {"D1": "Drink", "E1": "Orders", "D2": "Tea"}, "cols": 5, "rows": 10, "names": True, "named": {"Drinks": "A2:A9"}, "bold": ["A1", "D1", "E1"], "open": ["E2"], "target": ["E2"]},
             "after": "<p>The answer is <strong>4</strong>. The name stands in the place of the range <strong>A2:A9</strong>, and it is easier to read.</p>",
             "cheat": [{"code": "=COUNTIF(Drinks,\"Tea\")", "say": "COUNTIF with a named range"}],
             "remember": REM[6][:1]},
            {"type": "quiz", "ask": "The name Drinks stands for A2:A9. Which formula counts the cells that say Juice?",
             "options": ["=COUNTIF(Drinks,\"Juice\")", "=COUNTIF(\"Drinks\",\"Juice\")", "=COUNTIF(Juice,Drinks)", "=COUNT(Drinks,\"Juice\")"],
             "answer": 0, "explain": "The name goes where the range would go, with no quote marks. The word to count goes second, in quote marks."},
            {"type": "learn", "title": "Copy down with $ signs",
             "html": "<p>Here is a list of drinks in D2 to D4. You want to count each one with <strong>one</strong> formula that you copy down.</p>"
                     "<p>Lock the range with <strong>$</strong> signs. A range with $ signs is a <strong>locked range</strong>.</p><!--term-->"
                     "<p>The cell that holds the thing to count, here D2, is the <strong>criteria cell</strong>. Leave it <strong>without</strong> $, so that it moves down to D3, then D4.</p><!--term-->"
                     "<p>Click <strong>E2</strong>, type <strong>=COUNTIF($A$2:$A$9,D2)</strong>, then copy it down to <strong>E4</strong> with the fill handle.</p>",
             "terms": [term("Locked range"), term("Criteria cell")],
             "image": img("countif-lock-range", "Two columns of formulas copied down. Without dollar signs the range slides down from A2:A9 to A3:A10 and A4:A11 and misses cells. With dollar signs the range stays A2:A9 in every row while the criteria cell moves down from D2 to D4"),
             "excel": HANDLE_BOX,
             "sheet": {"cells": DRINKS | {"D1": "Drink", "E1": "Orders", "D2": "Tea", "D3": "Juice", "D4": "Milk"}, "cols": 5, "rows": 10, "fill": True, "bold": ["A1", "D1", "E1"], "open": ["E2", "E3", "E4"], "target": ["E2", "E3", "E4"]},
             "after": "<p>The answers are <strong>4</strong>, <strong>3</strong> and <strong>1</strong>. Click E4 and look at the formula bar: <strong>=COUNTIF($A$2:$A$9,D4)</strong>. The range stayed, and the criteria moved.</p>",
             "cheat": [{"code": "=COUNTIF($A$2:$A$9,D2)", "say": "Locked range, criteria in a cell"}],
             "remember": REM[6][1:3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "E2 holds =COUNTIF(A2:A9,D2) with no $ signs. You copy it down to E3. What does E3 hold?",
             "options": ["=COUNTIF(A3:A10,D3)", "=COUNTIF(A2:A9,D3)", "=COUNTIF($A$2:$A$9,D3)", "=COUNTIF(A2:A9,D2)"],
             "answer": 0, "explain": "Without $ signs, every reference moves down one row when you copy down. The range slides to A3:A10 and the criteria moves to D3."},
            {"type": "learn", "title": "A name instead of $",
             "html": "<p>A name always points at the same cells, so it does the same job as $ signs. <strong>=COUNTIF(Drinks,D2)</strong> can be copied down, and the name does not move.</p>"
                     "<p>A name is also easier to read. Which would you rather read: <strong>$A$2:$A$9</strong> or <strong>Drinks</strong>?</p>",
             "remember": REM[6][3:]},
            {"type": "fill", "ask": "Complete the sentences about copying COUNTIF down.",
             "code": ["Lock the range with [[$]] signs: $A$2:$A$9.", "A [[name]] does the same job as $ signs.", "Leave the criteria cell [[without]] $ signs."],
             "extra": ["quotes", "brackets"],
             "explain": "$ signs and names both stop the range from moving. The criteria cell has no $ signs, so it moves down with each row."},
            {"type": "code", "title": "Your turn: members of each club",
             "html": "<p>The names of the clubs are in <strong>A2:A8</strong>, and that range already has the name <strong>Clubs</strong>.</p>"
                     "<p>In <strong>E2</strong>, <strong>E3</strong> and <strong>E4</strong> count the members of each club in column D. Use the name <strong>Clubs</strong>.</p>",
             "sheet": {"cells": clubs, "cols": 5, "rows": 9, "names": True, "named": {"Clubs": "A2:A8"}, "fill": True, "bold": ["A1", "D1", "E1"], "open": ["E2", "E3", "E4"], "target": ["E2", "E3", "E4"]},
             "hint": "In E2 type =COUNTIF(Clubs,D2). Copy it down to E3 and E4, or type each one.",
             "checks": [val("E2", 4, formula=True), uses("E2", "Clubs"), fn("E2", "COUNTIF"), val("E3", 2, formula=True), uses("E3", "Clubs"), val("E4", 1, formula=True), uses("E4", "Clubs")],
             "solution": ["E2: =COUNTIF(Clubs,D2)", "E3: =COUNTIF(Clubs,D3)", "E4: =COUNTIF(Clubs,D4)"]},
            {"type": "code", "title": "Find the mistake: the range slides",
             "html": "<p>Someone copied a formula down <strong>without $ signs</strong>. The range slides down, so <strong>E3</strong> and <strong>E4</strong> miss some cells.</p>"
                     "<p>The answers should be <strong>1</strong>, <strong>4</strong> and <strong>3</strong>. Retype the formulas with the range locked with $ signs.</p>",
             "sheet": {"cells": DRINKS | {"D1": "Drink", "E1": "Orders", "D2": "Milk", "D3": "Tea", "D4": "Juice", "E2": "=COUNTIF(A2:A9,D2)", "E3": "=COUNTIF(A3:A10,D3)", "E4": "=COUNTIF(A4:A11,D4)"},
                       "cols": 5, "rows": 12, "fill": True, "bold": ["A1", "D1", "E1"], "open": ["E2", "E3", "E4"], "target": ["E2", "E3", "E4"]},
             "hint": "In E2 type =COUNTIF($A$2:$A$9,D2). Copy it down to E4, or type E3 and E4 the same way.",
             "checks": [val("E2", 1, formula=True), val("E3", 4, formula=True), absref("E3", "A2"), absref("E3", "A9"), val("E4", 3, formula=True), absref("E4", "A2"), absref("E4", "A9")],
             "solution": ["E2: =COUNTIF($A$2:$A$9,D2)", "E3: =COUNTIF($A$2:$A$9,D3)", "E4: =COUNTIF($A$2:$A$9,D4)"]},
        ]})

    # ---------- Lesson 7: Quiz and exam task ----------
    out.append({
        "id": "section-3-quiz-and-exam-task", "title": "Quiz and Exam Task: Sports Day",
        "summary": "Check what you know about INT, ROUND, COUNT, COUNTA and COUNTIF, then try an exam-style task about a long jump competition.",
        "steps": [
            {"type": "quiz", "ask": "Which function always rounds a number down to a whole number?",
             "options": ["INT", "ROUND", "COUNTIF", "COUNTA"],
             "answer": 0, "explain": "INT always goes down. ROUND goes to the nearest, and COUNTIF and COUNTA count cells."},
            {"type": "quiz", "ask": "What does =ROUND(3.456,2) show?",
             "options": ["3.46", "3.45", "3.5", "3.4"],
             "answer": 0, "explain": "Keep two decimal places. The next digit is 6, which is 5 or more, so the 5 rounds up to 6. The answer is 3.46."},
            {"type": "quiz", "ask": "Which formula rounds 6483 to the nearest 100?",
             "options": ["=ROUND(6483,-2)", "=ROUND(6483,2)", "=ROUND(6483,100)", "=INT(6483,-2)"],
             "answer": 0, "explain": "Digits -2 rounds to the nearest 100, so the answer is 6500. Digits 2 would keep two decimal places, and INT has only one part."},
            {"type": "quiz", "ask": "A column has 3 numbers, 2 words and 1 empty cell. What does COUNTA show for the column?",
             "options": ["5", "3", "6", "2"],
             "answer": 0, "explain": "COUNTA counts every cell that is not empty: 3 numbers and 2 words make 5. The empty cell is left out."},
            {"type": "quiz", "ask": "Which formula counts the cells in B2:B9 that say Pass?",
             "options": ["=COUNTIF(B2:B9,\"Pass\")", "=COUNTIF(B2:B9,Pass)", "=COUNTIF(\"Pass\",B2:B9)", "=COUNT(B2:B9,\"Pass\")"],
             "answer": 0, "explain": "The range comes first, then the criteria in quote marks. COUNT only counts numbers."},
            {"type": "quiz", "ask": "Which formula counts the numbers in B2:B9 that are 10 or more?",
             "options": ["=COUNTIF(B2:B9,\">=10\")", "=COUNTIF(B2:B9,>=10)", "=COUNTIF(B2:B9,\"=>10\")", "=COUNTIF(B2:B9,\">10\")"],
             "answer": 0, "explain": "The comparison goes in quote marks, with the operator first: \">=10\". Without quotes Excel shows an error. \">10\" would leave out 10 itself."},
            {"type": "learn", "title": "Read the task first",
             "html": "<p>A school held a long jump on Sports Day. The names are in <strong>A4:A11</strong>, the houses in <strong>B4:B11</strong> and the distances in <strong>C4:C11</strong>. "
                     "One pupil was absent, and one distance is empty.</p>"
                     "<p>Do these steps <strong>in order</strong>:</p>"
                     "<ol><li>Name <strong>B4:B11</strong> as <strong>House</strong>, and <strong>C4:C11</strong> as <strong>Jumps</strong>.</li>"
                     "<li>In <strong>B13</strong> count the jumps that were measured (numbers). Use the name <strong>Jumps</strong>.</li>"
                     "<li>In <strong>B14</strong> count the names in A4:A11.</li>"
                     "<li>In <strong>B15</strong> count the cells in <strong>Jumps</strong> that hold text.</li>"
                     "<li>In <strong>B16</strong> count the entries from the <strong>Red</strong> house. In <strong>B17</strong> count the jumps of <strong>4.5</strong> m or more.</li>"
                     "<li>In <strong>B18</strong> show the longest jump, rounded to <strong>1</strong> decimal place. In <strong>B19</strong> show the average jump, rounded to <strong>2</strong> decimal places.</li>"
                     "<li>In <strong>B20</strong> show the whole metres of Ali's jump (C4).</li>"
                     "<li>In <strong>B23</strong> count the entries from the house typed in <strong>B22</strong>. Use the cell B22.</li></ol>"
                     "<p>Read each line twice before you start. The next step is the sheet.</p>",
             "excel": EXAM_QUOTES},
            {"type": "code", "title": "Exam task: Sports Day",
             "html": "<p>Do the steps above. When you click Submit, the checks look at the names, the formulas and the answers.</p>",
             "sheet": {"cells": SPORTS, "cols": 4, "rows": 24, "names": True, "bold": ["A1", "A3", "B3", "C3"],
                       "target": ["B4", "C4", "B13", "B14", "B15", "B16", "B17", "B18", "B19", "B20", "B23"]},
             "excel": EXAM_TASK,
             "hint": "Name B4:B11 as House and C4:C11 as Jumps first. Then B13 is =COUNT(Jumps), B14 is =COUNTA(A4:A11), B16 is =COUNTIF(House,\"Red\") and B18 is =ROUND(MAX(Jumps),1).",
             "checks": [named("House", "B4:B11"), named("Jumps", "C4:C11"),
                        val("B13", 6, formula=True, label="The jumps measured in B13 show 6"), fn("B13", "COUNT"), uses("B13", "Jumps"),
                        val("B14", 8, formula=True, label="The names in B14 show 8"), fn("B14", "COUNTA"),
                        val("B15", 1, formula=True, label="The cells with text in B15 show 1"),
                        val("B16", 3, formula=True, label="The Red house entries in B16 show 3"), fn("B16", "COUNTIF"), uses("B16", "House"),
                        val("B17", 4, formula=True, label="The jumps of 4.5 m or more in B17 show 4"), fn("B17", "COUNTIF"), uses("B17", "Jumps"),
                        val("B18", 5.4, formula=True, label="The longest jump in B18 shows 5.4"), fn("B18", "ROUND"), fn("B18", "MAX"), uses("B18", "Jumps"),
                        val("B19", 4.69, formula=True, label="The average jump in B19 shows 4.69"), fn("B19", "ROUND"), fn("B19", "AVERAGE"), uses("B19", "Jumps"),
                        val("B20", 4, formula=True, label="Ali's whole metres in B20 show 4"), fn("B20", "INT"),
                        val("B23", 3, formula=True, label="The entries from the house in B22 show 3"), fn("B23", "COUNTIF"), refs("B23", 1)],
             "solution": ["Name B4:B11 as House", "Name C4:C11 as Jumps", "B13: =COUNT(Jumps)", "B14: =COUNTA(A4:A11)", "B15: =COUNTA(Jumps)-COUNT(Jumps)",
                          "B16: =COUNTIF(House,\"Red\")", "B17: =COUNTIF(Jumps,\">=4.5\")", "B18: =ROUND(MAX(Jumps),1)", "B19: =ROUND(AVERAGE(Jumps),2)",
                          "B20: =INT(C4)", "B23: =COUNTIF(House,B22)"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and try the exam task in the real program.</p>"
                     "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Name the ranges with the Name Box, then check them in <strong>Formulas > Name Manager</strong>.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save when you finish (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>The practice file has the data and the steps beside it. Then open the model answer to compare.</p>",
             "remember": REM[7]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    widen(data["lessons"])
    balance(data["lessons"])
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-3.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-3.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
