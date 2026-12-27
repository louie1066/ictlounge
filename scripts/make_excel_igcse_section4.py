"""Builds content/excel-igcse/section-4.json (Excel for IGCSE ICT, Section 4 Conditional Totals). Run: python3 scripts/make_excel_igcse_section4.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes4.py. Practice files: scripts/make_excel_igcse_practice.py.

All data and tasks are original (no booklet text or files): the Tuck Shop table (lessons 1-4), the Class Trip list (lessons 5-6) and the Plant Sale exam task (lesson 7).
The engine (js/excel-course.js) gained SUMIFS, COUNTIFS, AVERAGEIF, AVERAGEIFS and COUNTBLANK in this section. SUMIF, COUNTIF, ROUND and criteria such as "<>No" already worked.
Key word cards and Remember lines were approved by Mark on 22 Dec 2026.
Facts checked on Microsoft support pages (22 Dec 2026):
- AVERAGEIF(range, criteria, [average_range]): average_range is optional (if left out, range is used) and need not be the same size as range; an empty cell in average_range is ignored;
  if no cell meets the criteria it returns #DIV/0!.
- AVERAGEIFS(average_range, criteria_range1, criteria1, ...): every criteria range must be the same size and shape as average_range; a cell is averaged only if ALL its criteria are true;
  it returns #DIV/0! when no cell meets all the criteria.
- COUNTBLANK(range) counts empty cells and cells whose formula returns "" and does not count cells that hold 0.
- SUMIF(range, criteria, [sum_range]) and SUMIFS(sum_range, criteria_range1, criteria1, ...), COUNTIFS(criteria_range1, criteria1, ...): the sum range comes first only in the "S" versions.
Not claimed from a page: that COUNTIF(range,"<>") counts the cells that are not empty, and that a cell holding a space is not empty (both are checked in LibreOffice by the section test script);
the Formulas > More Functions menu paths are as in Excel for Microsoft 365."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val, refs  # noqa: E402
from make_excel_section3 import fn  # noqa: E402
from make_excel_igcse_section1 import balance  # noqa: E402
from make_excel_igcse_section2 import img, named, uses, widen, XC  # noqa: E402

# Key word cards, as Mark approved them (22 Dec 2026)
T = {
    "SUMIF": ("Adds only the cells that pass a test.", '=SUMIF(B2:B11,"Drink",E2:E11)', "SUMIF"),
    "Range": ("The cells Excel checks against the criteria.", "B2:B11", None),
    "Sum range": ("The cells Excel adds up for the rows that pass. It is the same size as the range.", "E2:E11", None),
    "SUMIFS": ("Adds the cells where every condition is true.", '=SUMIFS(E2:E11,A2:A11,"Mon",B2:B11,"Drink")', "SUMIFS"),
    "Condition": ("One test a row must pass. A range and its criteria make one condition.", None, None),
    "All conditions": ("A row is added only when every test is true.", None, None),
    "COUNTIFS": ("Counts the rows where every condition is true.", '=COUNTIFS(A2:A11,"Mon",B2:B11,"Food")', "COUNTIFS"),
    "Condition pair": ("A range followed by its criteria. COUNTIFS is made of pairs.", None, None),
    "AVERAGEIF": ("Averages only the cells that pass a test.", '=AVERAGEIF(B2:B11,"Drink",D2:D11)', "AVERAGEIF"),
    "AVERAGEIFS": ("Averages the cells where every condition is true.", '=AVERAGEIFS(D2:D11,A2:A11,"Mon",B2:B11,"Drink")', "AVERAGEIFS"),
    "Average range": ("The cells Excel averages for the rows that pass.", "D2:D11", None),
    "#DIV/0!": ("The error for dividing by zero. Here it means no row passed the test, so there is nothing to average.", None, None),
    "<> (not equal to)": ("Means \"anything except\".", '"<>Drink"', "<>"),
    "Not criteria": ("A test that picks every row except one value.", None, None),
    "COUNTBLANK": ("Counts the empty cells in a range.", "=COUNTBLANK(C2:C13)", "COUNTBLANK"),
    "Empty string": ("\"\", text with nothing in it. A cell can look empty and still hold one, for example from a formula.", '""', None),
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
    1: ["=SUMIF(range, criteria, sum_range): where to look, what to match, then what to add.",
        "The range and the sum range can be different columns, but they must be the same size.",
        "Criteria work as in COUNTIF: text in quotes, comparisons in quotes (\">=20\"), or a cell joined with & (\">=\"&H1).",
        "With no sum range, SUMIF adds the cells it tested: =SUMIF(D2:D11,\">=20\")."],
    2: ["=SUMIFS(sum_range, criteria_range1, criteria1, criteria_range2, criteria2): the sum range comes FIRST. This is the opposite of SUMIF.",
        "A row is added only when ALL the conditions are true.",
        "Every criteria range must be the same size as the sum range.",
        "To add a third condition, add another range-and-criteria pair."],
    3: ["=COUNTIFS(range1, criteria1, range2, criteria2): only pairs, and nothing to add up.",
        "A row is counted only when it passes every test.",
        "To count between two numbers, use the same column twice: =COUNTIFS(D2:D11,\">=10\",D2:D11,\"<=20\").",
        "COUNTIF is just COUNTIFS with one pair."],
    4: ["=AVERAGEIF(range, criteria, average_range): the range comes first, like SUMIF.",
        "=AVERAGEIFS(average_range, criteria_range1, criteria1, ...): the average range comes first, like SUMIFS.",
        "If no row passes the test, you get #DIV/0!.",
        "Round the answer with ROUND around the whole formula: =ROUND(AVERAGEIF(B2:B11,\"Drink\",D2:D11),1)."],
    5: ["\"<>Drink\" means everything that is not Drink. It works in SUMIF, COUNTIF and AVERAGEIF.",
        "Keep the quotes: \"<>Drink\". To use a cell, join it with &: \"<>\"&H1.",
        "In COUNTIF, \"<>No\" also counts empty cells, because a blank is not \"No\".",
        "To skip blanks as well, use COUNTIFS with \"<>No\" and \"<>\"."],
    6: ["=COUNTBLANK(range) counts the empty cells.",
        "=COUNTIF(range,\"\") also counts empty cells, and \"<>\" counts the cells that are not empty.",
        "An empty cell is not zero: =COUNTIF(range,0) does not count it.",
        "A cell holding a space is not empty, so COUNTBLANK skips it."],
    7: ["Plant Sale uses names, SUMIF, SUMIFS, COUNTIF, COUNTIFS, AVERAGEIF, AVERAGEIFS, ROUND and COUNTBLANK."],
}

# "In Excel" and "Exam tip" boxes
SUMIF_BOX = {"path": "Formulas > Math & Trig > SUMIF",
             "note": "Or type <strong>=SUMIF(</strong> in the cell. Excel shows <strong>range</strong>, <strong>criteria</strong> and <strong>sum_range</strong> under the cell. "
                     "<strong>SUMIFS</strong> is in the same list."}
COUNTIFS_BOX = {"path": "Formulas > More Functions > Statistical > COUNTIFS",
                "note": "Or type <strong>=COUNTIFS(</strong> in the cell. Excel shows <strong>criteria_range1</strong> and <strong>criteria1</strong>, then asks for the next pair."}
AVERAGE_BOX = {"path": "Formulas > More Functions > Statistical > AVERAGEIF",
               "note": "<strong>AVERAGEIF</strong> and <strong>AVERAGEIFS</strong> are in this list. Or type the name in the cell. Excel shows the parts under the cell, in the order you must type them."}
COUNT_BOX = {"path": "Formulas > More Functions > Statistical",
             "note": "<strong>COUNTBLANK</strong>, <strong>COUNTIF</strong> and <strong>COUNTIFS</strong> are in this list. You can also type the function name in the cell."}
EXAM_ORDER = {"exam": True, "title": "Exam tip: check the order of the parts",
              "note": "SUMIFS and AVERAGEIFS start with the range to add or average. SUMIF and AVERAGEIF put it <strong>last</strong>. COUNTIF and COUNTIFS have nothing to add. "
                      "Read the parts Excel shows under the cell as you type."}
EXAM_AVG = {"exam": True, "title": "Exam tip: AVERAGEIF and AVERAGEIFS can be asked in the exam",
            "note": "Learn both orders. If you see <strong>#DIV/0!</strong>, no row passed the test. Check the spelling of the text in quote marks, such as <strong>\"Drink\"</strong>."}
EXAM_NOT = {"exam": True, "title": "Exam tip: a not test also counts blanks",
            "note": "<strong>\"&lt;&gt;No\"</strong> counts every cell that is not No, including empty cells. If the question says to ignore blank cells, add the test <strong>\"&lt;&gt;\"</strong> as well."}
EXAM_TASK = {"exam": True, "title": "Exam tip: check each answer makes sense",
             "note": "Name the cells <strong>before</strong> you use the names. A total can never be bigger than the total of the whole column. "
                     "If an answer looks odd, look at the formula bar: a range may be the wrong size, or a quote mark may be missing."}

TUCK = {"A1": "Day", "B1": "Type", "C1": "Item", "D1": "Sold", "E1": "Income",
        "A2": "Mon", "B2": "Food", "C2": "Roll", "D2": "12", "E2": "18",
        "A3": "Mon", "B3": "Drink", "C3": "Juice", "D3": "20", "E3": "30",
        "A4": "Mon", "B4": "Food", "C4": "Fruit", "D4": "8", "E4": "10",
        "A5": "Tue", "B5": "Drink", "C5": "Milk", "D5": "15", "E5": "22.5",
        "A6": "Tue", "B6": "Food", "C6": "Roll", "D6": "10", "E6": "15",
        "A7": "Tue", "B7": "Drink", "C7": "Juice", "D7": "25", "E7": "37.5",
        "A8": "Wed", "B8": "Food", "C8": "Fruit", "D8": "14", "E8": "17.5",
        "A9": "Wed", "B9": "Drink", "C9": "Milk", "D9": "9", "E9": "13.5",
        "A10": "Wed", "B10": "Food", "C10": "Roll", "D10": "16", "E10": "24",
        "A11": "Wed", "B11": "Drink", "C11": "Juice", "D11": "22", "E11": "33"}
TRIP = {"A1": "Name", "B1": "Form", "C1": "Paid", "D1": "Amount",
        "A2": "Ali", "B2": "7A", "C2": "Yes", "D2": "20", "A3": "Bea", "B3": "7B", "C3": "No", "D3": "0",
        "A4": "Cy", "B4": "7A", "C4": "Yes", "D4": "20", "A5": "Dee", "B5": "7C",
        "A6": "Eli", "B6": "7B", "C6": "Yes", "D6": "20", "A7": "Fay", "B7": "7A", "C7": "No", "D7": "0",
        "A8": "Gus", "B8": "7C", "C8": "Yes", "D8": "20", "A9": "Hal", "B9": "7B",
        "A10": "Ivy", "B10": "7A", "C10": "Yes", "D10": "20", "A11": "Jon", "B11": "7C", "C11": "No", "D11": "0",
        "A12": "Kai", "B12": "7B", "C12": "Yes", "D12": "20", "A13": "Lia", "B13": "7C", "C13": "Yes", "D13": "20"}
PLANTS = {"A1": "Plant Sale", "A3": "Plant", "B3": "Type", "C3": "Week", "D3": "Sold", "E3": "Income",
          "A4": "Basil", "B4": "Herb", "C4": "1", "D4": "18", "E4": "54", "A5": "Mint", "B5": "Herb", "C5": "1", "D5": "25", "E5": "75",
          "A6": "Rose", "B6": "Flower", "C6": "1", "D6": "6", "E6": "48", "A7": "Tulip", "B7": "Flower", "C7": "2", "D7": "30", "E7": "60",
          "A8": "Lavender", "B8": "Shrub", "C8": "2", "D8": "9", "E8": "72", "A9": "Basil", "B9": "Herb", "C9": "2", "D9": "22", "E9": "66",
          "A10": "Daisy", "B10": "Flower", "C10": "2", "A11": "Rose", "B11": "Flower", "C11": "3", "D11": "11", "E11": "88",
          "A12": "Mint", "B12": "Herb", "C12": "3", "D12": "15", "E12": "45", "A13": "Lavender", "B13": "Shrub", "C13": "3", "D13": "7", "E13": "56",
          "A15": "Answers", "A16": "Herb income", "A17": "Flower income, week 2 or later", "A18": "Plants that are not Herb",
          "A19": "Week 2 rows with 20 or more sold", "A20": "Average sold, Herb", "A21": "Average sold, Herb, weeks 1 and 2 (1 place)",
          "A22": "Empty Sold cells", "A23": "Income of everything not Flower", "A25": "Type to total", "B25": "Shrub", "A26": "Income of that type"}

HEAD5 = ["A1", "B1", "C1", "D1", "E1"]


def tuck(extra, rows, open_=(), target=None, **kw):
    sh = {"cells": TUCK | extra, "cols": 5, "rows": rows, "bold": HEAD5, "open": list(open_), "target": list(target if target is not None else open_)}
    sh.update(kw)
    return sh


def trip(extra, rows, open_=(), target=None, **kw):
    sh = {"cells": TRIP | extra, "cols": 4, "rows": rows, "bold": ["A1", "B1", "C1", "D1"], "open": list(open_), "target": list(target if target is not None else open_)}
    sh.update(kw)
    return sh


def lessons():
    out = []

    # ---------- Lesson 1: SUMIF with a separate sum range ----------
    out.append({
        "id": "sumif-adding-some-rows", "title": "SUMIF: Adding Some Rows",
        "summary": "Use SUMIF to add up only the rows that pass a test, and see why the range and the sum range are different.",
        "steps": [
            {"type": "learn", "title": "Add only the rows you want",
             "html": "<p>The school tuck shop sells food and drinks. The table shows what it sold on three days. How much money did it make from <strong>Drink</strong> only?</p>"
                     "<p>The <strong>SUMIF</strong> function adds only the cells that pass a test.</p><!--term-->"
                     "<p>It looks in a <strong>range</strong> (here the Type column) to find the rows that say Drink.</p><!--term-->"
                     "<p>Then it adds up the <strong>sum range</strong> (here the Income column) for those rows.</p><!--term-->"
                     "<p>Try it: change <strong>B3</strong> from Drink to Food. Watch <strong>B13</strong>.</p>",
             "terms": [term("SUMIF"), term("Range"), term("Sum range")],
             "image": img("sumif-ranges", "The Type column B2:B11 is the range that SUMIF checks for Drink. The Income column E2:E11 is the sum range. Only the income of the five Drink rows is added, which gives 136.5"),
             "excel": SUMIF_BOX,
             "sheet": tuck({"A13": "Drink income", "B13": '=SUMIF(B2:B11,"Drink",E2:E11)'}, 14, ["B3"], widths={"A": 110}),
             "after": "<p>The range (<strong>B2:B11</strong>) and the sum range (<strong>E2:E11</strong>) are two different columns. SUMIF checks one column and adds up the other.</p>",
             "cheat": [{"code": '=SUMIF(B2:B11,"Drink",E2:E11)', "say": "Add the Income of the Drink rows"}],
             "remember": REM[1][:2]},
            {"type": "quiz", "ask": "Which formula adds the Income (column E) of the rows where Type (column B) is Food?",
             "options": ["=SUMIF(B2:B11,\"Food\",E2:E11)", "=SUMIF(E2:E11,\"Food\",B2:B11)", "=SUMIF(B2:B11,Food,E2:E11)", "=SUM(B2:B11,\"Food\",E2:E11)"],
             "answer": 0, "explain": "The range comes first (the Type column), then the criteria in quote marks, then the sum range (the Income column). Without the quote marks Excel shows an error."},
            {"type": "learn", "title": "With and without a sum range",
             "html": "<p>The sum range is the third part, and you can leave it out. Look at the two answers.</p>"
                     "<p><strong>B13</strong> has no sum range, so SUMIF adds the cells it tested: the Sold numbers that are 20 or more (20 + 25 + 22 = <strong>67</strong>).</p>"
                     "<p><strong>B14</strong> has the sum range <strong>E2:E11</strong>. It adds the <strong>Income</strong> of those same three rows (30 + 37.5 + 33 = <strong>100.5</strong>).</p>",
             "sheet": tuck({"A13": "Sold added", "B13": '=SUMIF(D2:D11,">=20")', "A14": "Income added", "B14": '=SUMIF(D2:D11,">=20",E2:E11)'}, 15, widths={"A": 110}, lock_all=True),
             "after": "<p>The range and the sum range must be the same size. Both here have 10 cells.</p>",
             "cheat": [{"code": '=SUMIF(D2:D11,">=20",E2:E11)', "say": "Add the Income of the rows where Sold is 20 or more"}],
             "remember": REM[1][2:]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =SUMIF(D2:D11,\">=20\") show, using the Sold column D?",
             "options": ["67", "3", "100.5", "20"],
             "answer": 0, "explain": "There is no sum range, so SUMIF adds the Sold numbers it tested: 20 + 25 + 22 = 67. The 3 is how many rows passed, which is what COUNTIF would show."},
            {"type": "fill", "ask": "Complete the sentences about SUMIF.",
             "code": ["The [[range]] is where SUMIF looks.", "The [[sum range]] holds the numbers to add up.", "A comparison such as \">=20\" must be in [[quotes]]."],
             "extra": ["average", "brackets"],
             "explain": "SUMIF checks the range, then adds the sum range. A comparison goes inside quote marks."},
            {"type": "code", "title": "Your turn: drinks and Wednesday",
             "html": "<p>In <strong>B13</strong> add up the <strong>Income</strong> of the <strong>Drink</strong> rows.</p>"
                     "<p>In <strong>B14</strong> add up the <strong>Income</strong> of the <strong>Wed</strong> rows (the Day column).</p>",
             "sheet": tuck({"A13": "Drink income", "A14": "Wednesday income"}, 15, ["B13", "B14"], widths={"A": 130}),
             "hint": "In B13 type =SUMIF(B2:B11,\"Drink\",E2:E11). In B14 check the Day column instead: =SUMIF(A2:A11,\"Wed\",E2:E11).",
             "checks": [val("B13", 136.5, formula=True), fn("B13", "SUMIF"), refs("B13", 2), val("B14", 88, formula=True), fn("B14", "SUMIF"), refs("B14", 2)],
             "solution": ["B13: =SUMIF(B2:B11,\"Drink\",E2:E11)", "B14: =SUMIF(A2:A11,\"Wed\",E2:E11)"]},
            {"type": "code", "title": "Find the mistake: the wrong sum range",
             "html": "<p>The formula in <strong>B13</strong> should add the <strong>Income</strong> of the Drink rows, which is <strong>136.5</strong>. It shows 91, because it adds the wrong column.</p>"
                     "<p>Retype the formula in B13 so that it adds the Income.</p>",
             "sheet": tuck({"A13": "Drink income", "B13": '=SUMIF(B2:B11,"Drink",D2:D11)'}, 14, ["B13"], widths={"A": 110}),
             "hint": "The sum range must be the Income column: =SUMIF(B2:B11,\"Drink\",E2:E11).",
             "checks": [val("B13", 136.5, formula=True), fn("B13", "SUMIF")],
             "solution": ["B13: =SUMIF(B2:B11,\"Drink\",E2:E11)"]},
        ]})

    # ---------- Lesson 2: SUMIFS ----------
    out.append({
        "id": "sumifs-two-conditions", "title": "SUMIFS: Two Conditions",
        "summary": "Use SUMIFS to add up only the rows that pass two or more tests, and learn why its parts are in a different order from SUMIF.",
        "steps": [
            {"type": "learn", "title": "Two tests at once",
             "html": "<p>How much did the tuck shop make from <strong>drinks on Wednesday</strong>? A row must pass <strong>two tests</strong>: the Day is Wed <strong>and</strong> the Type is Drink.</p>"
                     "<p>The <strong>SUMIFS</strong> function adds the cells where every condition is true.</p><!--term-->"
                     "<p>Each <strong>condition</strong> is a range with its criteria. Here the two conditions are A2:A11 with \"Wed\", and B2:B11 with \"Drink\".</p><!--term-->"
                     "<p>A row is added only when <strong>all conditions</strong> are true.</p><!--term-->"
                     "<p>Try it: change <strong>B9</strong> from Drink to Food. Watch <strong>B13</strong>.</p>",
             "terms": [term("SUMIFS"), term("Condition"), term("All conditions")],
             "image": img("sumifs-both-true", "Two conditions on the tuck shop table: Day is Wed and Type is Drink. Only the Wednesday Milk and Wednesday Juice rows pass both, so their income of 13.5 and 33 is added to give 46.5"),
             "excel": SUMIF_BOX,
             "sheet": tuck({"A13": "Wed drinks", "B13": '=SUMIFS(E2:E11,A2:A11,"Wed",B2:B11,"Drink")'}, 14, ["B9"], widths={"A": 100}),
             "after": "<p>The first part is the <strong>sum range</strong> (E2:E11). After it come the conditions, each one a range and its criteria.</p>",
             "cheat": [{"code": '=SUMIFS(E2:E11,A2:A11,"Wed",B2:B11,"Drink")', "say": "Add the Income of the Wed rows that are also Drink"}],
             "remember": REM[2][:2]},
            {"type": "quiz", "ask": "Which formula adds the Income of the rows where Day is Mon and Type is Food?",
             "options": ["=SUMIFS(E2:E11,A2:A11,\"Mon\",B2:B11,\"Food\")", "=SUMIFS(A2:A11,\"Mon\",B2:B11,\"Food\",E2:E11)", "=SUMIFS(A2:A11,\"Mon\",E2:E11,B2:B11,\"Food\")", "=SUMIFS(E2:E11,\"Mon\",\"Food\")"],
             "answer": 0, "explain": "In SUMIFS the sum range (Income, column E) comes first. Then each condition is a range followed by its criteria. The option that lists only E2:E11 has no ranges for the criteria."},
            {"type": "learn", "title": "Number tests and a third condition",
             "html": "<p>A condition can be a comparison too. <strong>B13</strong> adds the Income of the Food rows where Sold is 12 or more.</p>"
                     "<p><strong>B14</strong> has a <strong>third condition</strong>: Wed, Food and Sold 12 or more.</p>"
                     "<p>Every criteria range (A2:A11, B2:B11, D2:D11) has 10 cells, the same size as the sum range E2:E11.</p>",
             "sheet": tuck({"A13": "Food, 12+", "B13": '=SUMIFS(E2:E11,B2:B11,"Food",D2:D11,">=12")', "A14": "Wed food, 12+", "B14": '=SUMIFS(E2:E11,A2:A11,"Wed",B2:B11,"Food",D2:D11,">=12")'}, 15, widths={"A": 110}, lock_all=True),
             "after": "<p>B13 adds 18 + 17.5 + 24 = <strong>59.5</strong>. B14 is smaller, 17.5 + 24 = <strong>41.5</strong>, because it has one more test to pass.</p>",
             "cheat": [{"code": '=SUMIFS(E2:E11,B2:B11,"Food",D2:D11,">=12")', "say": "Add the Income of Food rows with Sold 12 or more"}],
             "remember": REM[2][2:]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =SUMIFS(E2:E11,B2:B11,\"Food\",D2:D11,\">=12\") show?",
             "options": ["59.5", "84.5", "18", "136.5"],
             "answer": 0, "explain": "Three Food rows have Sold of 12 or more: Roll on Mon (18), Fruit on Wed (17.5) and Roll on Wed (24). 18 + 17.5 + 24 = 59.5. The 84.5 is the income of all Food rows."},
            {"type": "fill", "ask": "Complete the sentences about SUMIFS.",
             "code": ["In SUMIFS the [[sum range]] comes first.", "A row is added only when [[all]] the conditions are true.", "Every criteria range is the same [[size]] as the sum range."],
             "extra": ["last", "colour"],
             "explain": "SUMIFS starts with the cells to add up. Every condition after it must be true, and each range must be the same size."},
            {"type": "code", "title": "Your turn: Tuesday drinks and big sellers",
             "html": "<p>In <strong>B13</strong> add up the <strong>Income</strong> of the <strong>Tue</strong> rows that are <strong>Drink</strong>.</p>"
                     "<p>In <strong>B14</strong> add up the <strong>Income</strong> of the <strong>Food</strong> rows where <strong>Sold</strong> is <strong>12 or more</strong>.</p>",
             "sheet": tuck({"A13": "Tue drinks", "A14": "Food, 12+"}, 15, ["B13", "B14"], widths={"A": 100}),
             "hint": "B13 is =SUMIFS(E2:E11,A2:A11,\"Tue\",B2:B11,\"Drink\"). B14 is =SUMIFS(E2:E11,B2:B11,\"Food\",D2:D11,\">=12\").",
             "checks": [val("B13", 60, formula=True), fn("B13", "SUMIFS"), refs("B13", 3), val("B14", 59.5, formula=True), fn("B14", "SUMIFS"), refs("B14", 3)],
             "solution": ["B13: =SUMIFS(E2:E11,A2:A11,\"Tue\",B2:B11,\"Drink\")", "B14: =SUMIFS(E2:E11,B2:B11,\"Food\",D2:D11,\">=12\")"]},
            {"type": "code", "title": "Find the mistake: the wrong order",
             "html": "<p>Someone wrote the parts of SUMIFS in the order they use for SUMIF. <strong>B13</strong> shows an error instead of the Tuesday drinks income, <strong>60</strong>.</p>"
                     "<p>Retype the formula in B13 with the <strong>sum range first</strong>.</p>",
             "sheet": tuck({"A13": "Tue drinks", "B13": '=SUMIFS(A2:A11,"Tue",B2:B11,"Drink",E2:E11)'}, 14, ["B13"], widths={"A": 100}),
             "hint": "Start with the Income column: =SUMIFS(E2:E11,A2:A11,\"Tue\",B2:B11,\"Drink\").",
             "checks": [val("B13", 60, formula=True), fn("B13", "SUMIFS")],
             "solution": ["B13: =SUMIFS(E2:E11,A2:A11,\"Tue\",B2:B11,\"Drink\")"]},
        ]})

    # ---------- Lesson 3: COUNTIFS ----------
    out.append({
        "id": "countifs-two-or-more-conditions", "title": "COUNTIFS: Two or More Conditions",
        "summary": "Use COUNTIFS to count the rows that pass two or more tests, including a count between two numbers.",
        "steps": [
            {"type": "learn", "title": "Count rows that pass every test",
             "html": "<p>How many <strong>drink</strong> rows are there on <strong>Wednesday</strong>? Again a row must pass two tests, but this time we <strong>count</strong> the rows instead of adding them up.</p>"
                     "<p>The <strong>COUNTIFS</strong> function counts the rows where every condition is true.</p><!--term-->"
                     "<p>It is made of <strong>condition pairs</strong>: a range, then its criteria. There is no sum range, because nothing is added.</p><!--term-->"
                     "<p>Try it: change <strong>B11</strong> from Drink to Food. Watch <strong>B13</strong>.</p>",
             "terms": [term("COUNTIFS"), term("Condition pair")],
             "image": img("countifs-between", "COUNTIFS with two pairs on the same Sold column counts the numbers between 10 and 15: of the sold numbers 8, 9, 10, 12, 14, 15, 16, 20, 22 and 25 only 10, 12, 14 and 15 are inside the window, so the answer is 4"),
             "excel": COUNTIFS_BOX,
             "sheet": tuck({"A13": "Wed drinks", "B13": '=COUNTIFS(A2:A11,"Wed",B2:B11,"Drink")'}, 14, ["B11"], widths={"A": 100}),
             "after": "<p>Two Wednesday rows are Drink (Milk and Juice), so B13 shows <strong>2</strong>.</p>",
             "cheat": [{"code": '=COUNTIFS(A2:A11,"Wed",B2:B11,"Drink")', "say": "Count the Wed rows that are also Drink"}],
             "remember": REM[3][:2]},
            {"type": "quiz", "ask": "Which formula counts the rows where Day is Mon and Type is Food?",
             "options": ["=COUNTIFS(A2:A11,\"Mon\",B2:B11,\"Food\")", "=COUNTIF(A2:A11,\"Mon\",B2:B11,\"Food\")", "=COUNTIFS(A2:A11,B2:B11,\"Mon\",\"Food\")", "=COUNTIFS(E2:E11,A2:A11,\"Mon\",B2:B11,\"Food\")"],
             "answer": 0, "explain": "COUNTIFS is a list of pairs: a range, then its criteria. COUNTIF has only one pair. There is no sum range, so a column of numbers at the start is wrong."},
            {"type": "learn", "title": "Between two numbers",
             "html": "<p>To count the numbers <strong>between 10 and 15</strong>, use the <strong>same column twice</strong>: once for the lower limit and once for the upper limit.</p>"
                     "<p><strong>B13</strong> counts the Sold numbers that are 10 or more <strong>and</strong> 15 or less: 12, 10, 15 and 14, which is <strong>4</strong>.</p>"
                     "<p><strong>B14</strong> uses COUNTIFS with only one pair. It gives the same answer as COUNTIF: the 5 Drink rows.</p>",
             "sheet": tuck({"A13": "Sold 10 to 15", "B13": '=COUNTIFS(D2:D11,">=10",D2:D11,"<=15")', "A14": "Drink rows", "B14": '=COUNTIFS(B2:B11,"Drink")'}, 15, widths={"A": 110}, lock_all=True),
             "after": "<p>The two signs <strong>&gt;=</strong> and <strong>&lt;=</strong> include 10 and 15 themselves.</p>",
             "cheat": [{"code": '=COUNTIFS(D2:D11,">=10",D2:D11,"<=15")', "say": "Count the numbers from 10 to 15"}],
             "remember": REM[3][2:]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =COUNTIFS(B2:B11,\"Drink\",D2:D11,\"<20\") show?",
             "options": ["2", "5", "3", "0"],
             "answer": 0, "explain": "Five rows are Drink, with Sold of 20, 15, 25, 9 and 22. Only 15 and 9 are less than 20, so the answer is 2."},
            {"type": "fill", "ask": "Complete the sentences about COUNTIFS.",
             "code": ["COUNTIFS is made of [[pairs]] of range and criteria.", "A row is counted only when it passes [[every]] test.", "To count between two numbers, use the [[same]] column twice."],
             "extra": ["different", "sum range"],
             "explain": "Each pair is a range and its criteria. All the tests must be true, and one column can be used twice for a lower and an upper limit."},
            {"type": "code", "title": "Your turn: Tuesday drinks and a middle range",
             "html": "<p>In <strong>B13</strong> count the <strong>Tue</strong> rows that are <strong>Drink</strong>.</p>"
                     "<p>In <strong>B14</strong> count the rows where <strong>Sold</strong> is <strong>between 10 and 15</strong>, including 10 and 15.</p>",
             "sheet": tuck({"A13": "Tue drinks", "A14": "Sold 10 to 15"}, 15, ["B13", "B14"], widths={"A": 110}),
             "hint": "B13 is =COUNTIFS(A2:A11,\"Tue\",B2:B11,\"Drink\"). B14 uses column D twice: =COUNTIFS(D2:D11,\">=10\",D2:D11,\"<=15\").",
             "checks": [val("B13", 2, formula=True), fn("B13", "COUNTIFS"), val("B14", 4, formula=True), fn("B14", "COUNTIFS")],
             "solution": ["B13: =COUNTIFS(A2:A11,\"Tue\",B2:B11,\"Drink\")", "B14: =COUNTIFS(D2:D11,\">=10\",D2:D11,\"<=15\")"]},
            {"type": "code", "title": "Find the mistake: one row cannot be both",
             "html": "<p>The shop wants the number of rows for <strong>Mon or Tue</strong>. The formula in <strong>B13</strong> shows 0, because no row has a Day that is Mon <strong>and</strong> Tue.</p>"
                     "<p>The answer should be <strong>6</strong>. Retype the formula in B13: count the Mon rows with <strong>COUNTIF</strong>, then add the Tue rows.</p>",
             "sheet": tuck({"A13": "Mon or Tue", "B13": '=COUNTIFS(A2:A11,"Mon",A2:A11,"Tue")'}, 14, ["B13"], widths={"A": 100}),
             "hint": "Add two counts: =COUNTIF(A2:A11,\"Mon\")+COUNTIF(A2:A11,\"Tue\").",
             "checks": [val("B13", 6, formula=True), fn("B13", "COUNTIF")],
             "solution": ["B13: =COUNTIF(A2:A11,\"Mon\")+COUNTIF(A2:A11,\"Tue\")"]},
        ]})

    # ---------- Lesson 4: AVERAGEIF and AVERAGEIFS ----------
    out.append({
        "id": "averageif-and-averageifs", "title": "AVERAGEIF and AVERAGEIFS",
        "summary": "Use AVERAGEIF and AVERAGEIFS to find the average of only the rows that pass one or more tests, and learn what #DIV/0! means here.",
        "steps": [
            {"type": "learn", "title": "Average only some rows",
             "html": "<p>What is the average number sold for <strong>Drink</strong> rows? Adding all the Sold numbers together would be wrong, because Food rows are in the column too.</p>"
                     "<p>The <strong>AVERAGEIF</strong> function averages only the cells that pass a test.</p><!--term-->"
                     "<p>It looks in the range (Type), then averages the <strong>average range</strong> (Sold) for the rows that pass.</p><!--term-->"
                     "<p>Try it: change <strong>D3</strong> from 20 to 30. Watch <strong>B13</strong>.</p>",
             "terms": [term("AVERAGEIF"), term("Average range")],
             "image": img("ifs-argument-order", "The order of the parts. SUMIF, then AVERAGEIF: range, criteria, then the cells to add or average last. SUMIFS and AVERAGEIFS: the cells to add or average first, then pairs of range and criteria. COUNTIFS: only pairs"),
             "excel": AVERAGE_BOX,
             "sheet": tuck({"A13": "Drink average", "B13": '=AVERAGEIF(B2:B11,"Drink",D2:D11)'}, 14, ["D3"], widths={"A": 110}),
             "after": "<p>The five Drink rows sold 20, 15, 25, 9 and 22. Their total is 91, and 91 divided by 5 is <strong>18.2</strong>.</p>",
             "cheat": [{"code": '=AVERAGEIF(B2:B11,"Drink",D2:D11)', "say": "Average the Sold numbers of the Drink rows"}],
             "remember": REM[4][:1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =AVERAGEIF(B2:B11,\"Food\",D2:D11) show?",
             "options": ["12", "60", "18.2", "5"],
             "answer": 0, "explain": "The five Food rows sold 12, 8, 10, 14 and 16. Their total is 60 and 60 divided by 5 is 12. The 60 is the total, the 18.2 is the Drink average and 5 is how many rows."},
            {"type": "learn", "title": "AVERAGEIFS: two or more conditions",
             "html": "<p>With <strong>AVERAGEIFS</strong> the row must pass every condition, as in SUMIFS.</p><!--term-->"
                     "<p><strong>B13</strong> averages the Sold numbers of the drinks on Wednesday: (9 + 22) divided by 2 = <strong>15.5</strong>.</p>"
                     "<p><strong>B14</strong> averages the Sold numbers of Food rows where Sold is 10 or more: (12 + 10 + 14 + 16) divided by 4 = <strong>13</strong>.</p>"
                     "<p>The <strong>average range comes first</strong>, like the sum range in SUMIFS.</p>",
             "terms": [term("AVERAGEIFS")],
             "sheet": tuck({"A13": "Wed drinks", "B13": '=AVERAGEIFS(D2:D11,A2:A11,"Wed",B2:B11,"Drink")', "A14": "Food, 10+", "B14": '=AVERAGEIFS(D2:D11,B2:B11,"Food",D2:D11,">=10")'}, 15, widths={"A": 100}, lock_all=True),
             "after": "<p>In AVERAGEIFS every criteria range must be the same size as the average range. All the ranges here have 10 cells.</p>",
             "cheat": [{"code": '=AVERAGEIFS(D2:D11,A2:A11,"Wed",B2:B11,"Drink")', "say": "Average the Sold numbers of Wed rows that are Drink"}],
             "remember": REM[4][1:2]},
            {"type": "quiz", "ask": "Which formula averages the Sold numbers for the rows where Day is Tue and Type is Food?",
             "options": ["=AVERAGEIFS(D2:D11,A2:A11,\"Tue\",B2:B11,\"Food\")", "=AVERAGEIFS(A2:A11,\"Tue\",B2:B11,\"Food\",D2:D11)", "=AVERAGEIF(D2:D11,A2:A11,\"Tue\",B2:B11,\"Food\")", "=AVERAGEIFS(A2:A11,\"Tue\",D2:D11)"],
             "answer": 0, "explain": "AVERAGEIFS starts with the average range (Sold, column D), then each condition as a range and its criteria. AVERAGEIF has only one condition, so it cannot take two pairs."},
            {"type": "learn", "title": "When no row passes: #DIV/0!",
             "html": "<p>What if no row passes the test? <strong>B13</strong> averages the Sold numbers of rows where Type is <strong>Snack</strong>. There are none.</p>"
                     "<p>An average is a total divided by how many rows there are. With no rows, Excel would divide by zero, so it shows <strong>#DIV/0!</strong>.</p><!--term-->"
                     "<p>Try it: change <strong>B2</strong> from Food to Snack. Now one row passes, and B13 shows a number.</p>",
             "terms": [term("#DIV/0!")],
             "sheet": tuck({"A13": "Snack average", "B13": '=AVERAGEIF(B2:B11,"Snack",D2:D11)'}, 14, ["B2"], widths={"A": 110}),
             "after": "<p>The usual cause is a spelling mistake in the text, such as \"Drinks\" instead of \"Drink\". Check the quote marks first.</p>",
             "remember": REM[4][2:]},
            {"type": "fill", "ask": "Complete the sentences about AVERAGEIF and AVERAGEIFS.",
             "code": ["AVERAGEIF puts the [[range]] first.", "AVERAGEIFS puts the [[average range]] first.", "If no row passes the test, Excel shows [[#DIV/0!]]."],
             "extra": ["#NAME?", "#VALUE!"],
             "explain": "AVERAGEIF starts with the range to test and AVERAGEIFS starts with the cells to average. With no matching row there is nothing to divide, so Excel shows #DIV/0!."},
            {"type": "code", "title": "Your turn: three averages",
             "html": "<p>In <strong>B13</strong> find the average <strong>Sold</strong> of the <strong>Food</strong> rows.</p>"
                     "<p>In <strong>B14</strong> find the average <strong>Sold</strong> of the <strong>Drink</strong> rows on <strong>Wed</strong>.</p>"
                     "<p>In <strong>B15</strong> find the average <strong>Income</strong> of the <strong>Food</strong> rows on <strong>Wed</strong>, rounded to <strong>1</strong> decimal place. Put the AVERAGEIFS inside ROUND.</p>",
             "sheet": tuck({"A13": "Food average", "A14": "Wed drinks", "A15": "Wed food income (1 place)"}, 16, ["B13", "B14", "B15"], widths={"A": 170}),
             "hint": "B13 is =AVERAGEIF(B2:B11,\"Food\",D2:D11). B14 is =AVERAGEIFS(D2:D11,A2:A11,\"Wed\",B2:B11,\"Drink\"). B15 is =ROUND(AVERAGEIFS(E2:E11,A2:A11,\"Wed\",B2:B11,\"Food\"),1).",
             "checks": [val("B13", 12, formula=True), fn("B13", "AVERAGEIF"), val("B14", 15.5, formula=True), fn("B14", "AVERAGEIFS"),
                        val("B15", 20.8, formula=True), fn("B15", "ROUND"), fn("B15", "AVERAGEIFS")],
             "solution": ["B13: =AVERAGEIF(B2:B11,\"Food\",D2:D11)", "B14: =AVERAGEIFS(D2:D11,A2:A11,\"Wed\",B2:B11,\"Drink\")", "B15: =ROUND(AVERAGEIFS(E2:E11,A2:A11,\"Wed\",B2:B11,\"Food\"),1)"]},
            {"type": "code", "title": "Find the mistake: a spelling slip",
             "html": "<p>The formula in <strong>B13</strong> should show the average Sold of the Drink rows, <strong>18.2</strong>. It shows <strong>#DIV/0!</strong>.</p>"
                     "<p>Find the slip in the formula and retype it.</p>",
             "sheet": tuck({"A13": "Drink average", "B13": '=AVERAGEIF(B2:B11,"Drinks",D2:D11)'}, 14, ["B13"], widths={"A": 110}),
             "hint": "The Type column says Drink, not Drinks: =AVERAGEIF(B2:B11,\"Drink\",D2:D11).",
             "checks": [val("B13", 18.2, formula=True), fn("B13", "AVERAGEIF")],
             "solution": ["B13: =AVERAGEIF(B2:B11,\"Drink\",D2:D11)"]},
        ]})

    # ---------- Lesson 5: NOT criteria ----------
    out.append({
        "id": "not-criteria-everything-except", "title": "NOT Criteria: Everything Except",
        "summary": "Use \"<>\" to total, count or average every row except one value, and see why a blank is not the same as No.",
        "steps": [
            {"type": "learn", "title": "Everything except one value",
             "html": "<p>A class is paying for a trip. The table shows each pupil's form, whether they paid, and the amount. How much money has come in from pupils <strong>not in form 7A</strong>?</p>"
                     "<p>The sign <strong>&lt;&gt;</strong> means <strong>not equal to</strong>. Put it before the value, inside the quote marks.</p><!--term-->"
                     "<p>A test such as <strong>\"&lt;&gt;7A\"</strong> picks every row <strong>except</strong> the 7A rows. We call it a <strong>not criteria</strong>.</p><!--term-->"
                     "<p>Try it: change <strong>D3</strong> (Bea, form 7B) from 0 to 20. Watch <strong>B14</strong>.</p>",
             "terms": [term("<> (not equal to)"), term("Not criteria")],
             "excel": SUMIF_BOX,
             "sheet": trip({"A15": "Not 7A", "B15": '=SUMIF(B2:B13,"<>7A",D2:D13)'}, 16, ["D3"], widths={"A": 70}),
             "after": "<p>The pupils not in 7A paid 20 each: Eli, Gus, Kai and Lia. That is <strong>80</strong>. The same <strong>&lt;&gt;</strong> test works in SUMIF, COUNTIF and AVERAGEIF.</p>",
             "cheat": [{"code": '=SUMIF(B2:B13,"<>7A",D2:D13)', "say": "Add the Amount of every row that is not 7A"}],
             "remember": REM[5][:2]},
            {"type": "quiz", "ask": "Which formula counts the pupils whose Form is not 7B?",
             "options": ["=COUNTIF(B2:B13,\"<>7B\")", "=COUNTIF(B2:B13,<>7B)", "=COUNTIF(B2:B13,\"!7B\")", "=COUNTIF(B2:B13,\"7B\")"],
             "answer": 0, "explain": "The not sign goes inside the quote marks, before the value: \"<>7B\". Without the quote marks Excel shows an error, and \"7B\" alone would count only the 7B pupils."},
            {"type": "learn", "title": "A blank is not No",
             "html": "<p>Dee and Hal have not answered, so their Paid cell is <strong>empty</strong>. An empty cell is not the word No, so a not test counts it.</p>"
                     "<p><strong>B15</strong> counts the cells that are not No: 7 Yes and 2 empty, which is <strong>9</strong>.</p>"
                     "<p><strong>B16</strong> adds a second test, <strong>\"&lt;&gt;\"</strong>, which means not empty. Now it counts only the 7 Yes answers.</p>",
             "image": img("not-criteria-blank", "Twelve Paid cells: seven Yes, three No and two empty, shown as dashes. COUNTIF with not No counts the seven Yes and the two empty cells, which is nine. COUNTIFS with not No and not empty counts only the seven Yes cells"),
             "sheet": trip({"A15": "Not No", "B15": '=COUNTIF(C2:C13,"<>No")', "A16": "Not No, not empty", "B16": '=COUNTIFS(C2:C13,"<>No",C2:C13,"<>")'}, 17, widths={"A": 120}, lock_all=True),
             "after": "<p>Always ask: should the blank cells be counted? If not, add the test <strong>\"&lt;&gt;\"</strong>.</p>",
             "cheat": [{"code": '=COUNTIFS(C2:C13,"<>No",C2:C13,"<>")', "say": "Count the cells that are not No and not empty"}],
             "remember": REM[5][2:]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "What does =COUNTIF(C2:C13,\"<>Yes\") show for the Paid column, which has 7 Yes, 3 No and 2 empty cells?",
             "options": ["5", "3", "2", "7"],
             "answer": 0, "explain": "Every cell that is not Yes is counted: 3 No and 2 empty cells make 5. The 7 is how many are Yes."},
            {"type": "fill", "ask": "Complete the sentences about not criteria.",
             "code": ["\"<>7B\" means every form [[except]] 7B.", "Write the sign inside [[quotes]], such as \"<>7B\".", "A not test in COUNTIF also counts [[blank]] cells."],
             "extra": ["zero", "text"],
             "explain": "The sign <> means not equal to, and it goes inside the quote marks. An empty cell is not equal to the value, so it is counted."},
            {"type": "code", "title": "Your turn: not 7A",
             "html": "<p>In <strong>B15</strong> add up the <strong>Amount</strong> of the pupils <strong>not in 7A</strong>.</p>"
                     "<p>In <strong>B16</strong> find the <strong>average Amount</strong> of the pupils not in 7A, rounded to <strong>1</strong> decimal place. Empty cells are ignored.</p>"
                     "<p>In <strong>B17</strong> count the pupils <strong>not in 7B</strong>.</p>",
             "sheet": trip({"A15": "Not 7A total", "A16": "Not 7A average", "A17": "Not in 7B"}, 18, ["B15", "B16", "B17"], widths={"A": 120}),
             "hint": "B15 is =SUMIF(B2:B13,\"<>7A\",D2:D13). B16 is =ROUND(AVERAGEIF(B2:B13,\"<>7A\",D2:D13),1). B17 is =COUNTIF(B2:B13,\"<>7B\").",
             "checks": [val("B15", 80, formula=True), fn("B15", "SUMIF"), val("B16", 13.3, formula=True), fn("B16", "AVERAGEIF"), fn("B16", "ROUND"), val("B17", 8, formula=True), fn("B17", "COUNTIF")],
             "solution": ["B15: =SUMIF(B2:B13,\"<>7A\",D2:D13)", "B16: =ROUND(AVERAGEIF(B2:B13,\"<>7A\",D2:D13),1)", "B17: =COUNTIF(B2:B13,\"<>7B\")"]},
            {"type": "code", "title": "Find the mistake: the blanks sneak in",
             "html": "<p>The teacher wants the number of pupils who answered and did <strong>not</strong> say No. <strong>B15</strong> shows 9, but the answer should be <strong>7</strong>, because two empty cells were counted.</p>"
                     "<p>Retype the formula in B15 with <strong>COUNTIFS</strong>, so it ignores the empty cells too.</p>",
             "sheet": trip({"A15": "Not No, answered", "B15": '=COUNTIF(C2:C13,"<>No")'}, 16, ["B15"], widths={"A": 130}),
             "hint": "Use two pairs on the Paid column: =COUNTIFS(C2:C13,\"<>No\",C2:C13,\"<>\").",
             "checks": [val("B15", 7, formula=True), fn("B15", "COUNTIFS")],
             "solution": ["B15: =COUNTIFS(C2:C13,\"<>No\",C2:C13,\"<>\")"]},
        ]})

    # ---------- Lesson 6: Empty cells ----------
    out.append({
        "id": "empty-cells-countblank", "title": "Empty Cells: COUNTBLANK",
        "summary": "Count empty cells with COUNTBLANK and COUNTIF, and see why an empty cell is not the same as zero.",
        "steps": [
            {"type": "learn", "title": "Count the gaps",
             "html": "<p>Two pupils have not answered the Paid question, so their cells are empty. How many gaps are there?</p>"
                     "<p>The <strong>COUNTBLANK</strong> function counts the empty cells in a range.</p><!--term-->"
                     "<p><strong>B15</strong> uses COUNTBLANK. <strong>B16</strong> gets the same answer with COUNTIF and the criteria <strong>\"\"</strong>. <strong>B17</strong> uses <strong>\"&lt;&gt;\"</strong> to count the cells that are <strong>not</strong> empty.</p>"
                     "<p>Try it: type <strong>Yes</strong> in <strong>C5</strong>. Watch the three answers.</p>",
             "terms": [term("COUNTBLANK")],
             "image": img("empty-vs-zero", "A column of five Amount cells: 20, 0, an empty cell, 20 and another empty cell. COUNTBLANK counts the two empty cells and does not count the 0. COUNTIF with 0 counts only the cell that holds 0"),
             "excel": COUNT_BOX,
             "sheet": trip({"A15": "COUNTBLANK", "B15": "=COUNTBLANK(C2:C13)", "A16": "COUNTIF empty", "B16": '=COUNTIF(C2:C13,"")', "A17": "Not empty", "B17": '=COUNTIF(C2:C13,"<>")'}, 18, ["C5"], widths={"A": 110}),
             "after": "<p>Two cells are empty (C5 and C9), so B15 and B16 show <strong>2</strong>. The other 10 cells are not empty, so B17 shows <strong>10</strong>.</p>",
             "cheat": [{"code": "=COUNTBLANK(C2:C13)", "say": "Count the empty cells in C2:C13"}],
             "remember": REM[6][:2]},
            {"type": "quiz", "ask": "Which cells does COUNTBLANK count?",
             "options": ["Cells with nothing in them", "Cells that hold the number 0", "Cells that hold any text", "Cells that hold a number"],
             "answer": 0, "explain": "COUNTBLANK counts the empty cells. A cell that holds 0 is not empty, and cells with text or numbers are not empty either."},
            {"type": "learn", "title": "Empty is not zero",
             "html": "<p>Look at the Amount column. Bea, Fay and Jon paid <strong>0</strong>. Dee and Hal have an <strong>empty</strong> cell, because nothing has been recorded.</p>"
                     "<p><strong>B15</strong> counts the cells that hold <strong>0</strong>: 3. <strong>B16</strong> counts the empty cells: 2. They are different cells.</p>"
                     "<p>Some cells look empty but hold an <strong>empty string</strong>, for example when a formula gives \"\" as its answer. COUNTBLANK counts these too.</p><!--term-->",
             "terms": [term("Empty string")],
             "sheet": trip({"A15": "Hold 0", "B15": "=COUNTIF(D2:D13,0)", "A16": "Empty", "B16": "=COUNTBLANK(D2:D13)"}, 17, widths={"A": 80}, lock_all=True),
             "after": "<p>A cell with a <strong>space</strong> typed in it looks empty, but it is not. COUNTBLANK does not count it.</p>",
             "remember": REM[6][2:]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "In the Amount column, three cells hold 0 and two cells are empty. What does =COUNTIF(D2:D13,0) show?",
             "options": ["3", "5", "2", "0"],
             "answer": 0, "explain": "COUNTIF with 0 counts only the cells that hold the number 0. The two empty cells are not zero, so they are not counted."},
            {"type": "fill", "ask": "Complete the sentences about empty cells.",
             "code": ["=COUNTBLANK(range) counts the [[empty]] cells.", "COUNTIF(range,\"<>\") counts the cells that are [[not]] empty.", "An empty cell is not [[zero]]."],
             "extra": ["text", "one"],
             "explain": "COUNTBLANK counts empty cells. The test \"<>\" means not empty. An empty cell and a cell holding 0 are different."},
            {"type": "code", "title": "Your turn: gaps and zeros",
             "html": "<p>In <strong>B15</strong> count the <strong>empty</strong> cells in the <strong>Paid</strong> column (C2:C13) with COUNTBLANK.</p>"
                     "<p>In <strong>B16</strong> count the cells in the Paid column that are <strong>not empty</strong>.</p>"
                     "<p>In <strong>B17</strong> count the cells in the <strong>Amount</strong> column that hold <strong>0</strong>.</p>",
             "sheet": trip({"A15": "Empty Paid", "A16": "Not empty Paid", "A17": "Amount is 0"}, 18, ["B15", "B16", "B17"], widths={"A": 120}),
             "hint": "B15 is =COUNTBLANK(C2:C13). B16 is =COUNTIF(C2:C13,\"<>\"). B17 is =COUNTIF(D2:D13,0).",
             "checks": [val("B15", 2, formula=True), fn("B15", "COUNTBLANK"), val("B16", 10, formula=True), fn("B16", "COUNTIF"), val("B17", 3, formula=True), fn("B17", "COUNTIF")],
             "solution": ["B15: =COUNTBLANK(C2:C13)", "B16: =COUNTIF(C2:C13,\"<>\")", "B17: =COUNTIF(D2:D13,0)"]},
            {"type": "code", "title": "Find the mistake: the wrong function",
             "html": "<p>The formula in <strong>B15</strong> should count the <strong>empty</strong> cells in the Paid column, which is <strong>2</strong>. It shows 10.</p>"
                     "<p>Retype the formula in B15 with <strong>COUNTBLANK</strong>.</p>",
             "sheet": trip({"A15": "Empty Paid", "B15": "=COUNTA(C2:C13)"}, 16, ["B15"], widths={"A": 110}),
             "hint": "COUNTA counts the cells that are not empty. Use =COUNTBLANK(C2:C13).",
             "checks": [val("B15", 2, formula=True), fn("B15", "COUNTBLANK")],
             "solution": ["B15: =COUNTBLANK(C2:C13)"]},
        ]})

    # ---------- Lesson 7: Quiz and exam task ----------
    out.append({
        "id": "section-4-quiz-and-exam-task", "title": "Quiz and Exam Task: Plant Sale",
        "summary": "Check what you know about SUMIF, SUMIFS, COUNTIFS, AVERAGEIF, AVERAGEIFS, not criteria and empty cells, then try an exam-style task about a plant sale.",
        "steps": [
            {"type": "quiz", "ask": "Which formula adds the Income where Type is Herb, using the names Type and Income?",
             "options": ["=SUMIF(Type,\"Herb\",Income)", "=SUMIF(Income,\"Herb\",Type)", "=SUMIFS(Type,\"Herb\",Income)", "=SUM(Type,\"Herb\",Income)"],
             "answer": 0, "explain": "SUMIF takes the range to test first, then the criteria, then the sum range. SUMIFS would need the Income first, and SUM has no criteria."},
            {"type": "quiz", "ask": "Which part comes first in AVERAGEIFS?",
             "options": ["The cells to average", "The first criteria", "The first range to test", "The number of rows"],
             "answer": 0, "explain": "AVERAGEIFS starts with the average range. Then come the pairs of criteria range and criteria. SUMIFS works the same way."},
            {"type": "quiz", "ask": "A column has 4 numbers and 2 empty cells. What does COUNTBLANK show for the column?",
             "options": ["2", "4", "6", "0"],
             "answer": 0, "explain": "COUNTBLANK counts only the empty cells, so the answer is 2. COUNTA would show 4, because it counts the cells that are not empty."},
            {"type": "quiz", "ask": "What does AVERAGEIF show when no row passes the test?",
             "options": ["#DIV/0!", "0", "#NAME?", "An empty cell"],
             "answer": 0, "explain": "With no matching rows there is nothing to divide by, so Excel shows #DIV/0!. It is not 0."},
            {"type": "quiz", "ask": "Which formula counts the rows where Week is 2 and Sold is 20 or more?",
             "options": ["=COUNTIFS(Week,2,Sold,\">=20\")", "=COUNTIF(Week,2,Sold,\">=20\")", "=COUNTIFS(Week,Sold,2,\">=20\")", "=COUNTIFS(Sold,\">=20\")"],
             "answer": 0, "explain": "COUNTIFS is a list of pairs: a range, then its criteria. Here Week with 2, and Sold with \">=20\". COUNTIF takes only one pair."},
            {"type": "quiz", "ask": "What does =COUNTIF(Paid,\"<>No\") also count?",
             "options": ["Empty cells", "Only the Yes cells", "Nothing extra", "Cells that hold 0"],
             "answer": 0, "explain": "An empty cell is not equal to No, so it passes the test. Add the test \"<>\" in COUNTIFS to leave the empty cells out."},
            {"type": "quiz", "ask": "In =SUMIFS(E2:E11,A2:A11,\"Mon\",B2:B11,\"Food\"), what must be true of A2:A11 and B2:B11?",
             "options": ["They must be the same size as E2:E11", "They must be next to E2:E11", "They must be named", "They must hold only numbers"],
             "answer": 0, "explain": "Every criteria range must be the same size as the sum range. They do not have to be next to it, be named or hold numbers."},
            {"type": "learn", "title": "Read the task first",
             "html": "<p>A school sold plants over three weeks. The plant names are in <strong>A4:A13</strong>, the types in <strong>B4:B13</strong>, the weeks in <strong>C4:C13</strong>, the number sold in <strong>D4:D13</strong> and the income in <strong>E4:E13</strong>. "
                     "One number sold and one income are missing.</p>"
                     "<p>Do these steps <strong>in order</strong>:</p>"
                     "<ol><li>Name <strong>B4:B13</strong> as <strong>Type</strong>, <strong>C4:C13</strong> as <strong>Week</strong>, <strong>D4:D13</strong> as <strong>Sold</strong> and <strong>E4:E13</strong> as <strong>Income</strong>.</li>"
                     "<li>In <strong>B16</strong> add the income of the <strong>Herb</strong> plants.</li>"
                     "<li>In <strong>B17</strong> add the income of the <strong>Flower</strong> plants in <strong>week 2 or later</strong>.</li>"
                     "<li>In <strong>B18</strong> count the plants that are <strong>not Herb</strong>.</li>"
                     "<li>In <strong>B19</strong> count the rows in <strong>week 2</strong> with <strong>20 or more</strong> sold.</li>"
                     "<li>In <strong>B20</strong> find the average number sold of the <strong>Herb</strong> plants.</li>"
                     "<li>In <strong>B21</strong> find the average number sold of the Herb plants in <strong>weeks 1 and 2</strong> (less than week 3), rounded to <strong>1</strong> decimal place.</li>"
                     "<li>In <strong>B22</strong> count the empty cells in <strong>Sold</strong>.</li>"
                     "<li>In <strong>B23</strong> add the income of everything that is <strong>not Flower</strong>.</li>"
                     "<li>In <strong>B26</strong> add the income of the type typed in <strong>B25</strong>. Use the cell B25.</li></ol>"
                     "<p>Read each line twice before you start. The next step is the sheet.</p>",
             "excel": EXAM_ORDER},
            {"type": "code", "title": "Exam task: Plant Sale",
             "html": "<p>Do the steps above. When you click Submit, the checks look at the names, the formulas and the answers.</p>",
             "sheet": {"cells": PLANTS, "cols": 5, "rows": 27, "names": True, "bold": ["A1", "A3", "B3", "C3", "D3", "E3", "A15"],
                       "target": ["B16", "B17", "B18", "B19", "B20", "B21", "B22", "B23", "B26"], "widths": {"A": 150}},
             "excel": EXAM_TASK,
             "hint": "Name the four ranges first. Then B16 is =SUMIF(Type,\"Herb\",Income), B17 is =SUMIFS(Income,Type,\"Flower\",Week,\">=2\") and B21 is =ROUND(AVERAGEIFS(Sold,Type,\"Herb\",Week,\"<3\"),1).",
             "checks": [named("Type", "B4:B13"), named("Week", "C4:C13"), named("Sold", "D4:D13"), named("Income", "E4:E13"),
                        val("B16", 240, formula=True, label="The Herb income in B16 shows 240"), fn("B16", "SUMIF"), uses("B16", "Income"),
                        val("B17", 148, formula=True, label="The Flower income from week 2 in B17 shows 148"), fn("B17", "SUMIFS"), uses("B17", "Income"),
                        val("B18", 6, formula=True, label="The plants that are not Herb in B18 show 6"), fn("B18", "COUNTIF"), uses("B18", "Type"),
                        val("B19", 2, formula=True, label="The week 2 rows with 20 or more sold in B19 show 2"), fn("B19", "COUNTIFS"), uses("B19", "Week"),
                        val("B20", 20, formula=True, label="The average sold of Herb in B20 shows 20"), fn("B20", "AVERAGEIF"), uses("B20", "Sold"),
                        val("B21", 21.7, formula=True, label="The average sold in B21 shows 21.7"), fn("B21", "ROUND"), fn("B21", "AVERAGEIFS"), uses("B21", "Sold"),
                        val("B22", 1, formula=True, label="The empty Sold cells in B22 show 1"), fn("B22", "COUNTBLANK"), uses("B22", "Sold"),
                        val("B23", 368, formula=True, label="The income of everything not Flower in B23 shows 368"), fn("B23", "SUMIF"), uses("B23", "Income"),
                        val("B26", 128, formula=True, label="The income of the type in B25 shows 128"), fn("B26", "SUMIF"), refs("B26", 1)],
             "solution": ["Name B4:B13 as Type", "Name C4:C13 as Week", "Name D4:D13 as Sold", "Name E4:E13 as Income",
                          "B16: =SUMIF(Type,\"Herb\",Income)", "B17: =SUMIFS(Income,Type,\"Flower\",Week,\">=2\")", "B18: =COUNTIF(Type,\"<>Herb\")",
                          "B19: =COUNTIFS(Week,2,Sold,\">=20\")", "B20: =AVERAGEIF(Type,\"Herb\",Sold)", "B21: =ROUND(AVERAGEIFS(Sold,Type,\"Herb\",Week,\"<3\"),1)",
                          "B22: =COUNTBLANK(Sold)", "B23: =SUMIF(Type,\"<>Flower\",Income)", "B26: =SUMIF(Type,B25,Income)"]},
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
    (XC / "section-4.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-4.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
