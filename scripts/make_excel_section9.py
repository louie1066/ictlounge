"""Builds content/excel-course/section-9.json (Excel Basic, Section 9 Final Project: Monthly Budget). Run: python3 scripts/make_excel_section9.py
Diagrams: scripts/make_excel_diagrams.py (section_9). Notes: scripts/make_excel_notes9.py. Practice files: scripts/make_excel_practice.py (section_9).

Key word cards, Remember boxes, the "Monthly budget" project (two parts), the red Less Than 0 rule, the "What next?" box (Coming soon, no links
yet) and lesson 4 without a simulated Save or Print window were approved by Mark on 21 Dec 2026 ("Approve"). Every Excel path was checked
against Microsoft's support pages (21 Dec 2026): Save a workbook to text format (.txt or .csv) (File > Save As, pick the file type; text formats remove
all formatting and save only the active sheet), Preview worksheet pages before you print (File > Print or Ctrl+P; black and white unless the printer
prints colour), Scale a worksheet (Page Layout > Scale to Fit, Width 1 page), Print a worksheet in landscape or portrait orientation (Page Layout >
Page Setup > Orientation), Set page margins (Page Layout > Margins) and Page Setup (Print area on the Sheet tab; dialog launcher, Alt+P, S, P).
All the numbers in this section are made up. The last lesson prints a certificate (generate.py pc_certificate, js/excel-course.js initCertificate)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section6 import table, bold_head  # noqa: E402
from make_excel_section5 import each  # noqa: E402
from make_excel_section8 import chk, value, uses, refs, cond, lines, col, rule, predict, IF_BOX, CF_BOX  # noqa: E402
from make_excel_section7 import chart_check, ch  # noqa: E402


def fmt(cell, is_, label, fail):
    return {"type": "format", "cell": cell, "label": label, "fail": fail, "is": is_}


def absref(cell, ref, label, fail):
    return chk("absolute_ref", cell, label, fail, ref=ref)


def text_is(cell, s, label=None, fail=None):
    c = chk("text", cell, label or f"{cell} says {s}", fail or f"{cell} should say {s}. It says {{got}}.")
    c["is"] = s
    return c


# Key word cards: (what it means, example, part of the example to highlight). Approved by Mark, 21 Dec 2026.
T = {
    "Budget": ("A plan that compares the money coming in with the money going out.", "income $150, spending $90", None),
    "Income": ("Money that comes in.", "an allowance and a job", None),
    "Spending": ("Money that goes out.", "food, phone, fun", None),
    "Calculation": ("A formula that works something out from the inputs.", "=B2+B3", None),
    "Output": ("The result you want to read, such as a total or a warning.", "Left over: $60", None),
    "Left over": ("Income minus spending.", "=B4-B8", "-"),
    "Percentage of income": ("How big one cost is compared with all the income.", "=B5/$B$4", "$B$4"),
    "Over budget": ("Spending is more than income.", '=IF(B8>B4,"Over budget","On budget")', "IF"),
    "Warning message": ("Words a formula shows when something needs attention.", '"Over budget"', None),
    ".xlsx and CSV": (".xlsx is the normal Excel file and keeps formulas, formats and charts. CSV is plain text with commas between the cells and keeps only the values.", "Food,45", None),
    "Save As": ("Saves a copy with a new name or file type.", "File > Save As", None),
    "Page setup": ("Settings for how a sheet fits on paper.", "Landscape, 1 page wide", None),
    "Orientation": ("Portrait is tall. Landscape is wide.", "Page Layout > Orientation", None),
    "Print area": ("The cells that will be printed.", "A1:C10", None),
    "Print preview": ("A picture of the printed page before you print.", "Ctrl + P", "Ctrl + P"),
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
    1: ["Plan first: inputs go in, calculations work things out, outputs are what you read.",
        "Type each number once. Formulas use it, so changing it updates everything.",
        "Put a label in column A for every row."],
    2: ["Total income =SUM(B2:B3). Total spending =SUM(B5:B7). Left over is income minus spending.",
        "Use $ to lock the total: =B5/$B$4 still points at B4 when you fill down.",
        "Check one total by adding by hand."],
    3: ["Use Currency for money and Percentage for shares. Bold the totals.",
        "An IF warning shows words when spending is too high: =IF(B8&gt;B4,\"Over budget\",\"On budget\").",
        "Chart the items, not the totals. A pie chart shows parts of a whole. Give it a title."],
    4: [".xlsx keeps formulas, formats and charts. CSV keeps only the values of one sheet.",
        "File &gt; Save As lets you pick another file type. Ctrl + S saves the same file.",
        "Before printing, check the preview with Ctrl + P (Command + P on a Mac). Choose Landscape or Fit Sheet on One Page if columns spill over."],
    5: ["\u201cMonthly budget\u201d uses SUM, a $ reference, formats, IF and a chart."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
SUM_BOX = {"path": "Home > Editing > AutoSum", "win": "Alt + =", "mac": "Shift + Command + T",
           "note": "Select the cell under the numbers and use AutoSum. Excel guesses the range: check it before you press <strong>Enter</strong>."}
NUMBER_BOX = {"path": "Home > Number > Number Format box (the box that says General)", "win": "Ctrl + Shift + $ (Currency), Ctrl + Shift + % (Percentage)",
              "mac": "Control + Shift + $ (Currency), Control + Shift + % (Percentage)",
              "note": "Excel uses the money sign of your computer's region, such as $, \u00a3 or \u20ac. On this page it is $."}
PIE_BOX = {"path": "Insert > Charts > Insert Pie or Doughnut Chart > Pie", "win": "Alt + F1 makes a quick chart of the selected data",
           "note": "Select the items and their amounts first, without the totals. Then click the chart title and type your own title."}
SAVE_BOX = {"path": "File > Save As (pick the file type under the file name)", "win": "Ctrl + S saves. F12 opens Save As.",
            "mac": "Command + S saves. Shift + Command + S opens Save As.",
            "note": "Pick <strong>CSV (Comma delimited)</strong> for a CSV file. Excel may warn that some features might be lost. CSV keeps only the active sheet and no formats."}
PAGE_BOX = {"path": "Page Layout > Page Setup > Orientation > Landscape", "win": "Alt + P opens the Page Layout tab. Then follow the key tips on the screen.",
            "note": "<strong>Page Layout &gt; Print Area &gt; Set Print Area</strong> prints only the selected cells. "
                    "<strong>Page Layout &gt; Scale to Fit &gt; Width: 1 page</strong> shrinks a wide sheet to fit the paper."}
PREVIEW_BOX = {"path": "File > Print", "win": "Ctrl + P (or Ctrl + F2)", "mac": "Command + P",
               "note": "The preview is black and white unless your printer prints in colour. Click the arrow at the top left to go back to the sheet."}
CF_BOX0 = {"path": "Home > Conditional Formatting > Highlight Cells Rules > Less Than",
           "note": "Select the cell first. Type 0, pick the light red colours and click <strong>OK</strong>. The cell turns red only when it is below 0."}

HOW_FILL = "<p>Then fill it down: select the cell and the cells under it and click <strong>Fill down</strong> (or press <kbd>Ctrl</kbd> + <kbd>D</kbd>).</p>"
HOW_RANGE = ("<p>To select a range on a phone, type it in the <strong>Name Box</strong>, such as <strong>B2:B9</strong>, and press <kbd>Enter</kbd>.</p>")

# ---- the budget (all numbers made up) ----
INPUTS = {"A1": "Item", "B1": "Amount", "C1": "% of income", "A2": "Allowance", "B2": "60", "A3": "Job", "B3": "90", "A4": "Total income",
          "A5": "Food", "B5": "45", "A6": "Phone", "B6": "15", "A7": "Fun", "B7": "30", "A8": "Total spending", "A9": "Left over", "A10": "Check"}
TOT = {"B4": "=SUM(B2:B3)", "B8": "=SUM(B5:B7)"}
LEFT = {"B9": "=B4-B8"}
PCT = {f"C{r}": f"=B{r}/$B$4" for r in (5, 6, 7)}
WARN = {"B10": '=IF(B8>B4,"Over budget","On budget")'}
FULL = {**INPUTS, **TOT, **LEFT, **PCT, **WARN}
WB = {"A": 112, "B": 80, "C": 92}
BOLDS = {**bold_head(3), "A4": {"b": True}, "A8": {"b": True}, "A9": {"b": True}}
# the same budget with its formats (part 2 of the project, and the model answer)
FORMATTED = {**each(["A1", "B1", "C1"], {"b": True, "fill": "#C6EFCE"}), **each(["A4", "B4", "A8", "B8", "A9", "B9"], {"b": True}),
             **each([f"B{r}" for r in range(2, 10)], {"nf": "currency"}), **each(["C5", "C6", "C7"], {"nf": "percent"})}


def sheet(cells, cols, rows, open_=(), target=(), widths=None, fill=False, cond_=False, cf=None, fmt_=None, ribbon=False, charts=False, chart=None):
    s = {"cells": cells, "cols": cols, "rows": rows, "fmt": fmt_ if fmt_ is not None else bold_head(cols)}
    for flag, on in (("fill", fill), ("cond", cond_), ("ribbon", ribbon), ("charts", charts)):
        if on:
            s[flag] = True
    if cf:
        s["cf"] = cf
    if chart:
        s["chart"] = chart
    if open_:
        s["open"] = list(open_)
    if target:
        s["target"] = list(target)
    if widths:
        s["widths"] = widths
    return s


def lessons():
    out = []

    # ---------- Lesson 1: Plan the sheet ----------
    plan_sheet = {**INPUTS, **TOT, **LEFT}
    out.append({
        "id": "plan-the-sheet", "title": "Plan the Sheet",
        "summary": "Sketch a monthly budget before you type, and sort what goes in the sheet into inputs, calculations and outputs.",
        "steps": [
            {"type": "learn", "title": "What a budget is",
             "html": "<p>A <strong>budget</strong> is a plan that compares the money coming in with the money going out. It helps you see if you have enough.</p><!--term-->"
                     "<p>Money that comes in is <strong>income</strong>, such as an allowance or pay from a job.</p><!--term-->"
                     "<p>Money that goes out is <strong>spending</strong>, such as food, a phone plan or games.</p><!--term-->"
                     "<p>Before you type anything, draw a sketch on paper. Decide what the rows will be and what each column will show. "
                     "In this section you build a budget for a made-up pupil, step by step.</p>",
             "terms": [term("Budget"), term("Income"), term("Spending")],
             "image": img("budget-sketch", "A paper sketch of a monthly budget table with three columns: Item, Amount and % of income. The rows are Allowance, Job, Total income, Food, Phone, Fun, Total spending, Left over and Check. Income rows are marked in green and spending rows in orange"),
             "cheat": [{"code": "Income - Spending", "say": "What is left over each month"}]},
            {"type": "quiz", "ask": "Which of these is spending?",
             "options": ["A phone plan", "An allowance", "Pay from a job", "A birthday gift you receive"],
             "answer": 0, "explain": "Spending is money that goes out, such as a phone plan. An allowance, pay and gifts you receive are income."},
            {"type": "learn", "title": "Inputs, calculations and outputs",
             "html": "<p>Every sheet has three kinds of cells.</p>"
                     "<ul><li><strong>Inputs</strong> are the numbers and labels you type, such as the allowance of 60.</li>"
                     "<li><strong>Calculations</strong> are formulas that work things out from the inputs, such as the total income.</li></ul><!--term-->"
                     "<p>The answers you want to read are the <strong>outputs</strong>, such as <strong>Left over</strong> or a warning.</p><!--term-->"
                     "<p>Type each number only once. Formulas use it, so when an input changes, the totals change too.</p>"
                     "<p>Try it: change the Allowance in <strong>B2</strong> from 60 to <strong>80</strong>. Watch the totals.</p>",
             "terms": [term("Calculation"), term("Output")],
             "image": img("budget-plan", "A plan in three boxes joined by arrows. Inputs: allowance 60, job 90, food 45, phone 15 and fun 30. Calculations: total income =SUM(B2:B3), total spending =SUM(B5:B7) and left over =B4-B8. Outputs: left over $60 and the warning On budget"),
             "sheet": sheet(plan_sheet, 3, 9, open_=["B2", "B3", "B5", "B6", "B7"], target=["B2"], widths=WB, fmt_=BOLDS),
             "after": "<p>Total income went from 150 to 170, and Left over from 60 to 80. You changed one input and the formulas did the rest.</p>",
             "cheat": [{"code": "Input", "say": "A number or label you type"}, {"code": "Calculation", "say": "A formula that uses the inputs"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "The Job pay in B3 changes from 90 to 100. Which cells change?",
             "sheet": predict(plan_sheet, 3, 9),
             "options": ["Total income and Left over", "Only the Job cell", "Total spending and Left over", "Nothing until you save"],
             "answer": 0, "explain": "Total income adds B2:B3, and Left over is B4 minus B8. Total spending only uses B5:B7, so it stays the same."},
            {"type": "fill", "ask": "Complete the sentences about planning.",
             "code": ["A number you type is an [[input]].", "The answer you want to read is an [[output]]."],
             "extra": ["calculation", "label"],
             "explain": "Inputs are typed in. Calculations work from them. Outputs are the results you read."},
            {"type": "code", "title": "Find the mistake: a total typed by hand",
             "html": "<p>Someone typed <strong>140</strong> in B4 for the total income. It was right last month. Now the Job pay is <strong>90</strong>, so the total is out of date.</p>"
                     "<p>Replace the typed number in <strong>B4</strong> with a formula that adds <strong>B2</strong> and <strong>B3</strong>.</p>",
             "sheet": sheet({**INPUTS, "B4": "140"}, 3, 4, open_=["B4"], target=["B4"], widths=WB, fmt_=BOLDS),
             "hint": "Type =SUM(B2:B3) in B4 and press Enter.",
             "checks": [value("B4", 150, "B4 shows 150", "B4 should show 150, from a formula. It shows {got}."), uses("B4", "SUM")],
             "solution": ["B4: =SUM(B2:B3)"]},
            {"type": "code", "title": "Your turn: label the total",
             "html": "<p>The total income needs a label, and a formula that adds the two kinds of income.</p>"
                     "<ul><li>In <strong>A4</strong>, type the label <strong>Total income</strong>.</li>"
                     "<li>In <strong>B4</strong>, add up B2 and B3 with SUM.</li></ul>"
                     "<p>You should see 150.</p>",
             "sheet": sheet({k: v for k, v in INPUTS.items() if k != "A4"}, 3, 4, open_=["A4", "B4"], target=["A4", "B4"], widths=WB, fmt_=bold_head(3)),
             "hint": "Type Total income in A4. Then type =SUM(B2:B3) in B4.",
             "checks": [text_is("A4", "Total income"), value("B4", 150), uses("B4", "SUM")],
             "solution": ["A4: Total income", "B4: =SUM(B2:B3)"]},
        ]})

    # ---------- Lesson 2: Build the budget ----------
    two = {**INPUTS, "B4": "=SUM(B2:B3)"}
    out.append({
        "id": "build-the-budget", "title": "Build the Budget",
        "summary": "Add up the income and the spending, work out what is left over, and use $ to show each cost as a percentage of income.",
        "steps": [
            {"type": "learn", "title": "Total income and total spending",
             "html": "<p>Two SUM formulas give the totals. The income is in <strong>B2:B3</strong> and the spending is in <strong>B5:B7</strong>.</p>"
                     "<p>Try it: in <strong>B4</strong>, type <strong>=SUM(B2:B3)</strong>. In <strong>B8</strong>, type <strong>=SUM(B5:B7)</strong>. You should see 150 and 90.</p>"
                     "<p>Check a total by adding by hand: 45 + 15 + 30 = 90.</p>",
             "image": img("budget-formulas", "The monthly budget with its formulas shown beside each answer: B4 =SUM(B2:B3) gives 150, B8 =SUM(B5:B7) gives 90 and B9 =B4-B8 gives 60. The income cells and the spending cells are outlined in different colours"),
             "sheet": sheet(INPUTS, 3, 9, open_=["B4", "B8"], target=["B4", "B8"], widths=WB, fmt_=BOLDS),
             "after": "<p>SUM only adds the cells you give it. B4 adds the two income cells, and B8 adds the three spending cells.</p>",
             "excel": SUM_BOX,
             "cheat": [{"code": "=SUM(B2:B3)", "say": "Total income"}, {"code": "=SUM(B5:B7)", "say": "Total spending"}]},
            {"type": "quiz", "ask": "Which formula adds up the spending in B5:B7?",
             "options": ["=SUM(B5:B7)", "=SUM(B2:B3)", "=B5+B7", "=SUM(B4:B8)"],
             "answer": 0, "explain": "The spending rows are 5, 6 and 7. SUM(B4:B8) would also add the totals in B4 and B8, so the answer would be wrong."},
            {"type": "learn", "title": "What is left over",
             "html": "<p>What is <strong>left over</strong> is the income minus the spending. In the sheet, that is <strong>=B4-B8</strong>.</p><!--term-->"
                     "<p>It is an output: the number you most want to read. When it is below 0, you spend more than you get.</p>"
                     "<p>Try it: in <strong>B9</strong>, type <strong>=B4-B8</strong>. Then change Fun in <strong>B7</strong> to <strong>100</strong> and watch B9.</p>",
             "terms": [term("Left over")],
             "image": img("budget-left-over", "A balance with Income $150 on one side and Spending $90 on the other. The difference, 60, is labelled Left over, with the formula =B4-B8. A second picture shows Fun at 100: spending of 160 is more than income, and Left over is -10"),
             "sheet": sheet({**INPUTS, **TOT}, 3, 9, open_=["B7", "B9"], target=["B9", "B7"], widths=WB, fmt_=BOLDS),
             "after": "<p>With Fun at 100, the spending is 160 and Left over is -10. A minus sign means you would spend more than you get.</p>",
             "cheat": [{"code": "=B4-B8", "say": "Income minus spending: what is left over"}]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "Fun in B7 changes to 100. What does B9 (=B4-B8) show?",
             "sheet": predict({**INPUTS, **TOT, "B7": "100", "B9": "=B4-B8"}, 3, 9),
             "options": ["-10", "10", "60", "160"],
             "answer": 0, "explain": "The spending is 45 + 15 + 100 = 160. Income minus spending is 150 - 160 = -10."},
            {"type": "learn", "title": "Each cost as a percentage of income",
             "html": "<p>The third column shows how big each cost is compared with the income: the <strong>percentage of income</strong>. "
                     "Food is 45 out of 150, which is 30%.</p><!--term-->"
                     "<p>Every row divides by the <strong>same</strong> cell, the total income in B4. If you fill <strong>=B5/B4</strong> down, B4 moves to B5, then B6, and the answers go wrong. "
                     "Lock it with <strong>$</strong>: <strong>=B5/$B$4</strong>. The $ signs make it an absolute reference, so B4 stays put.</p>"
                     "<p>Try it: in <strong>C5</strong>, type <strong>=B5/$B$4</strong>. Fill it down to <strong>C7</strong>. You should see 0.3, 0.1 and 0.2: formats come in the next lesson.</p>" + HOW_FILL,
             "terms": [term("Percentage of income")],
             "image": img("budget-lock", "Two ways to fill down the percentage column. Wrong: =B5/B4 in C5 becomes =B6/B5 in C6, which divides by the wrong cell. Right: =B5/$B$4 in C5 stays =B6/$B$4 in C6, because $B$4 is locked, and shows 0.1"),
             "sheet": sheet({**INPUTS, **TOT}, 3, 9, open_=["C5", "C6", "C7"], target=col("C", 5, 7), widths=WB, fill=True, fmt_=BOLDS),
             "after": "<p>Each row divides by B4 and not by the row above. The three shares add up to 0.6, which is the 60% of the income that is spent.</p>",
             "cheat": [{"code": "=B5/$B$4", "say": "Share of the total income. The $ locks B4 when you fill down"}],
             "remember": REM[2]},
            {"type": "quiz", "ask": "Why does the formula use $B$4 and not B4?",
             "options": ["So it keeps pointing at the total income when filled down", "So it moves down to the next income cell when filled down", "So the total income is shown as money in every row below", "So the formula is protected and nobody else can change it"],
             "answer": 0, "explain": "The $ signs lock the reference. Without them, B4 would move to B5, B6 and so on as the formula is filled down."},
            {"type": "fill", "ask": "Complete the sentences about the budget.",
             "code": ["The $ signs make a reference [[absolute]].", "Left over is income [[minus]] spending."],
             "extra": ["relative", "plus"],
             "explain": "An absolute reference does not change when you fill down. Left over is income minus spending."},
            {"type": "code", "title": "Find the mistake: the percentages are wrong",
             "html": "<p>The percentages in <strong>C5:C7</strong> look strange: the formula is <strong>=B5/B4</strong> and it moved down the column.</p>"
                     "<p>Change <strong>C5</strong> so that <strong>B4</strong> is locked with <strong>$</strong>, then fill it down to <strong>C7</strong>. You should see 0.3, 0.1 and 0.2.</p>" + HOW_FILL,
             "sheet": sheet({**INPUTS, **TOT, **{f"C{r}": f"=B{r}/B{r - 1}" for r in (5, 6, 7)}}, 3, 9, open_=["C5", "C6", "C7"], target=col("C", 5, 7), widths=WB, fill=True, fmt_=BOLDS),
             "hint": "Type =B5/$B$4 in C5. Then select C5:C7 and click Fill down.",
             "checks": [absref("C5", "B4", "C5 locks B4 with $", "Lock B4 with $ in C5: $B$4. Now {got}."),
                        value("C5", 0.3),
                        value("C6", 0.1), value("C7", 0.2)],
             "solution": [f"C{r}: =B{r}/$B$4" for r in (5, 6, 7)]},
            {"type": "code", "title": "Your turn: left over",
             "html": "<p>The totals are done. Now find out what is left over.</p>"
                     "<ul><li>In <strong>B9</strong>, subtract the total spending from the total income. Use cell references.</li></ul>"
                     "<p>You should see <strong>60</strong>.</p>",
             "sheet": sheet({**INPUTS, **TOT}, 3, 9, open_=["B9"], target=["B9"], widths=WB, fmt_=BOLDS),
             "hint": "Type =B4-B8 in B9 and press Enter.",
             "checks": [value("B9", 60), refs("B9")],
             "solution": ["B9: =B4-B8"]},
        ]})

    # ---------- Lesson 3: Make it clear ----------
    done = {**INPUTS, **TOT, **LEFT, **PCT, **WARN}
    out.append({
        "id": "make-it-clear", "title": "Make It Clear",
        "summary": "Give the budget money and percentage formats, add an IF warning for when spending is too high, colour a minus, and draw a pie chart of the spending.",
        "steps": [
            {"type": "learn", "title": "Formats for money and shares",
             "html": "<p>The numbers are right, but they are hard to read. Formats make them clear, as in Section 5.</p>"
                     "<ul><li>Select <strong>B2:B9</strong> and click <strong>Currency</strong>, so money shows with a $ sign.</li>"
                     "<li>Select <strong>C5:C7</strong> and click <strong>Percent Style</strong>, so 0.3 shows as 30%.</li>"
                     "<li>Make the headings and the totals <strong>bold</strong>.</li></ul>" + HOW_RANGE +
                     "<p>Try it: format <strong>B2:B9</strong> as Currency and <strong>C5:C7</strong> as Percentage.</p>",
             "image": img("budget-formats", "The budget before and after formatting. Before: plain numbers such as 60, 0.3 and 0.1. After: a bold green heading row, bold totals, money as $60.00 and $150.00, and the shares as 30%, 10% and 20%"),
             "sheet": sheet(FULL, 3, 10, open_=[], target=["B2", "C5"], widths=WB, ribbon=True, fmt_=BOLDS),
             "after": "<p>The numbers underneath did not change: C5 still holds 0.3. Only the way it shows changed.</p>",
             "excel": NUMBER_BOX,
             "cheat": [{"code": "Ctrl + Shift + $", "say": "Currency"}, {"code": "Ctrl + Shift + %", "say": "Percentage"}]},
            {"type": "quiz", "ask": "Which format makes 0.3 show as 30%?",
             "options": ["Percentage", "Currency", "Date", "Text"],
             "answer": 0, "explain": "Percentage multiplies the number by 100 and adds a % sign. The cell still holds 0.3."},
            {"type": "learn", "title": "A warning when spending is too high",
             "html": "<p>An <strong>IF</strong> formula can warn you. It compares the total spending with the total income and shows words.</p>"
                     "<p>In <strong>B10</strong> the formula is <strong>=IF(B8&gt;B4,\"Over budget\",\"On budget\")</strong>. When spending is more than income, you are <strong>over budget</strong>.</p><!--term-->"
                     "<p>The words it shows are a <strong>warning message</strong>.</p><!--term-->"
                     "<p>Try it: change Fun in <strong>B7</strong> to <strong>100</strong> and watch B10.</p>",
             "terms": [term("Over budget"), term("Warning message")],
             "image": img("budget-over-budget", "The IF warning in B10. With Fun at 30, spending of 90 is not more than income of 150, so B10 shows On budget. With Fun at 100, spending of 160 is more than 150, so B10 shows Over budget and Left over is -$10.00"),
             "sheet": sheet(done, 3, 10, open_=["B7"], target=["B7"], widths=WB, fmt_=BOLDS),
             "after": "<p>B10 changed to Over budget as soon as the spending went above the income.</p>",
             "excel": IF_BOX,
             "cheat": [{"code": "=IF(B8>B4,\"Over budget\",\"On budget\")", "say": "A warning when spending is more than income"}]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "Total spending is 150 and total income is 150. What does =IF(B8>B4,\"Over budget\",\"On budget\") show?",
             "sheet": predict({"A1": "Total income", "B1": "150", "A2": "Total spending", "B2": "150", "A3": "Check", "B3": '=IF(B2>B1,"Over budget","On budget")'}, 2, 3),
             "options": ["On budget", "Over budget", "TRUE", "0"],
             "answer": 0, "explain": "150 is not more than 150, so the test is FALSE and IF shows the third part: On budget. Spending exactly the income is allowed."},
            {"type": "learn", "title": "Colour a minus red",
             "html": "<p>A colour catches the eye faster than words. Use conditional formatting from Section 8 to turn <strong>Left over</strong> red when it is below 0.</p>"
                     "<p>Try it: select <strong>B9</strong>, click <strong>Less Than</strong>, type <strong>0</strong> and click <strong>OK</strong>. "
                     "Then change Fun in <strong>B7</strong> to <strong>100</strong>.</p>",
             "image": img("budget-over-budget", "The IF warning in B10. With Fun at 30, spending of 90 is not more than income of 150, so B10 shows On budget. With Fun at 100, spending of 160 is more than 150, so B10 shows Over budget and Left over is -$10.00"),
             "sheet": sheet(done, 3, 10, open_=["B7"], target=["B9", "B7"], widths=WB, cond_=True, fmt_=BOLDS),
             "after": "<p>Left over turned red when it went below 0. Change Fun back to 30 and the colour goes away.</p>",
             "excel": CF_BOX0,
             "cheat": [{"code": "Less Than 0", "say": "Colour a cell red when it goes below zero"}]},
            {"type": "learn", "title": "A pie chart of the spending",
             "html": "<p>A <strong>pie chart</strong> shows parts of a whole, so it is a good way to see where the money goes.</p>"
                     "<p>Chart the <strong>items and their amounts</strong>: <strong>A5:B7</strong>. Do not include <strong>Total spending</strong>: it would be a slice as big as all the other slices together.</p>"
                     "<p>Try it: type <strong>A5:B7</strong> in the Name Box, press <kbd>Enter</kbd> and click <strong>Pie</strong>. Then give the chart the title <strong>Where my money goes</strong>.</p>",
             "image": img("budget-pie", "A pie chart titled Where my money goes, made from A5:B7. Food is half of the pie at 45, Fun a third at 30 and Phone a sixth at 15. A note says to leave out the Total spending row, because the total would be as big as all the other slices together"),
             "sheet": sheet(done, 3, 10, target=["A5"], widths=WB, charts=True, fmt_=BOLDS),
             "after": "<p>Food is the biggest slice. Each slice shows how much of the spending goes on one thing.</p>",
             "excel": PIE_BOX,
             "cheat": [{"code": "Insert > Charts > Pie", "say": "A pie chart of the selected items"}],
             "remember": REM[3]},
            {"type": "quiz", "ask": "Why is Total spending left out of the pie chart?",
             "options": ["Its slice would be as big as all the others together", "A pie chart cannot show totals", "Pie charts only show the first three rows", "Totals have no numbers"],
             "answer": 0, "explain": "The total is the sum of the other slices. Adding it would make one huge slice and squash the real items."},
            {"type": "fill", "ask": "Complete the sentences about making it clear.",
             "code": ["Use the [[Currency]] format for money and [[Percentage]] for shares.", "A [[pie]] chart shows parts of a whole."],
             "extra": ["Date", "line"],
             "explain": "Currency adds the money sign. Percentage shows a share, such as 30%. A pie chart shows the parts of a whole."},
            {"type": "code", "title": "Find the mistake: the total is in the pie",
             "html": "<p>This pie chart is drawn from <strong>A5:B8</strong>, so the <strong>Total spending</strong> row is in it. One slice takes half the pie.</p>"
                     "<p>Make the chart a pie of <strong>A5:B7</strong> only.</p>",
             "sheet": sheet(done, 3, 10, target=["A5"], widths=WB, charts=True, fmt_=BOLDS,
                            chart=ch("pie", "A5:B8", "Where my money goes", legend=True)),
             "hint": "Press and hold A5, drag to B7, then tap the Pie button. On a computer, drag from A5 to B7, then click Pie. The Name Box shows only A5. This is correct.",
             "checks": [chart_check("The pie chart is drawn from A5:B7: the items and their amounts", "Make a pie chart of A5:B7. Now {got}.", kind="pie", range="A5:B7")],
             "solution": ["Chart A5:B7: Pie", "Chart title: Where my money goes"]},
            {"type": "code", "title": "Your turn: money and shares",
             "html": "<p>Make the budget easier to read.</p>"
                     "<ul><li>Give <strong>B2:B9</strong> the <strong>Currency</strong> format.</li>"
                     "<li>Give <strong>C5:C7</strong> the <strong>Percentage</strong> format.</li>"
                     "<li>Make <strong>A1:C1</strong> bold.</li></ul>" + HOW_RANGE +
                     "<p>You should see $60.00, $150.00 and 30%, 10% and 20%.</p>",
             "sheet": sheet(done, 3, 10, target=["B2", "C5", "A1"], widths=WB, ribbon=True, fmt_={}),
             "hint": "Type B2:B9 in the Name Box and click Currency. Then C5:C7 and Percent Style. Then A1:C1 and Bold.",
             "checks": [fmt("B2:B9", {"number": "currency"}, "B2 to B9 have the Currency format", "Give B2:B9 the Currency format. Now {got}."),
                        fmt("C5:C7", {"number": "percent"}, "C5 to C7 have the Percentage format", "Give C5:C7 the Percentage format. Now {got}."),
                        fmt("A1:C1", {"bold": True}, "A1 to C1 are bold", "Make A1:C1 bold. Now {got}.")],
             "solution": ["Format B2:B9: Currency", "Format C5:C7: Percentage", "Format A1:C1: Bold"]},
        ]})

    # ---------- Lesson 4: Saving and printing ----------
    out.append({
        "id": "saving-and-printing", "title": "Saving and Printing",
        "summary": "Know when to save a budget as .xlsx or as CSV, set the page up with orientation and a print area, and check the print preview.",
        "steps": [
            {"type": "learn", "title": "File types: .xlsx and CSV",
             "html": "<p>Excel files end in <strong>.xlsx</strong>. This file type keeps everything: formulas, formats, charts and colours. Use it for your own work.</p>"
                     "<p>A <strong>CSV</strong> file is plain text. Each row is a line, and commas sit between the cells. It keeps only the values, and only of the sheet you are on. "
                     "It loses formulas, formats and charts. Use it to share plain data with another program.</p><!--term-->"
                     "<p>To save a copy with another name or file type, use <strong>Save As</strong>.</p><!--term-->",
             "terms": [term(".xlsx and CSV"), term("Save As")],
             "image": img("file-types", "The same budget saved two ways. As .xlsx it keeps the bold headings, the money formats, the formulas and the pie chart. As CSV it is plain text with one line per row: Item,Amount,% of income then Allowance,60 then Job,90, and the formulas, formats and chart are gone"),
             "excel": SAVE_BOX,
             "cheat": [{"code": ".xlsx", "say": "The normal Excel file: keeps everything"}, {"code": "CSV", "say": "Plain text: values only, one sheet"}]},
            {"type": "quiz", "ask": "What does a CSV file keep?",
             "options": ["The values of the sheet you are on", "The formulas and the charts", "The colours and the bold text", "Every sheet in the workbook"],
             "answer": 0, "explain": "A CSV file is plain text. It keeps the values of the active sheet and nothing else."},
            {"type": "quiz", "title": "Predict the result",
             "ask": "This sheet is saved as CSV. What is on the second line of the file?",
             "sheet": predict({"A1": "Item", "B1": "Amount", "A2": "Food", "B2": "45", "A3": "Phone", "B3": "15"}, 2, 3),
             "options": ["Food,45", "Food;45", "Food | 45", "=B2"],
             "answer": 0, "explain": "Each row is one line and commas sit between the cells. The first line is the headings: Item,Amount."},
            {"type": "quiz", "title": "Find the mistake: the friend sees no chart",
             "ask": "Sam saved the budget as CSV and sent it to a friend. The friend sees no pie chart and no colours. What went wrong?",
             "options": ["A CSV file keeps only the values, so Sam should have kept it as .xlsx", "A CSV file hides charts until they are turned on, so the friend should click Enable", "A CSV file keeps charts but not colours, so Sam should have made the chart again", "Email removes colours and charts from any file, so Sam should have printed it"],
             "answer": 0, "explain": "CSV loses formats and charts. Send the .xlsx file when you want them to see the colours and the chart."},
            {"type": "learn", "title": "Page setup",
             "html": "<p><strong>Page setup</strong> decides how the sheet fits on the paper. It is on the <strong>Page Layout</strong> tab.</p><!--term-->"
                     "<p><strong>Orientation</strong> is portrait (tall) or landscape (wide). If the columns do not fit across the page, try landscape.</p><!--term-->"
                     "<p>The <strong>print area</strong> is the part of the sheet that prints. Select the cells and use <strong>Print Area &gt; Set Print Area</strong>, so notes beside the table stay off the paper.</p><!--term-->"
                     "<p>Still too wide? Set <strong>Width</strong> to <strong>1 page</strong> in <strong>Scale to Fit</strong>. Excel shrinks the sheet to fit.</p>",
             "terms": [term("Page setup"), term("Orientation"), term("Print area")],
             "image": img("page-layout-tab", "The Page Layout tab of the ribbon with two groups. Page Setup has Margins, Orientation, Size, Print Area and Print Titles. Scale to Fit has Width, Height and Scale. Orientation shows a tall portrait page and a wide landscape page"),
             "excel": PAGE_BOX,
             "cheat": [{"code": "Page Layout > Orientation", "say": "Portrait (tall) or Landscape (wide)"}, {"code": "Print Area > Set Print Area", "say": "Print only the selected cells"}]},
            {"type": "quiz", "ask": "A table is too wide for the paper. What can you try first?",
             "options": ["Landscape orientation, or Width: 1 page", "A header on each page, or page numbers", "Portrait orientation, or a larger font", "A bigger paper margin on the left and right"],
             "answer": 0, "explain": "Landscape gives a wider page, and Scale to Fit shrinks the sheet to the width of the page. Both keep all your data."},
            {"type": "learn", "title": "Print preview",
             "html": "<p>Always look at the <strong>print preview</strong> before you print. It shows the page as it will look on paper, so you can save paper and ink.</p><!--term-->"
                     "<p>Press <kbd>Ctrl</kbd> + <kbd>P</kbd>. The preview is black and white unless your printer prints in colour. The borders show but the grid lines do not.</p>"
                     "<p>Check these things: the whole table is on one page, nothing is cut off, and the numbers are easy to read.</p>",
             "terms": [term("Print preview")],
             "image": img("print-preview", "The print preview in Excel: a page showing the budget table with the pie chart under it, a note that this is page 1 of 1, and on the left the Print heading with the Orientation list and the scaling list, which says Fit Sheet on One Page"),
             "excel": PREVIEW_BOX,
             "cheat": [{"code": "Ctrl + P", "say": "Print preview (Command + P on a Mac)"}],
             "remember": REM[4]},
            {"type": "fill", "ask": "Complete the sentences about saving and printing.",
             "code": ["File > Save [[As]] lets you pick another file type.", "Ctrl + [[P]] shows the print preview."],
             "extra": ["Copy", "S"],
             "explain": "Save As makes a copy with a new name or file type. Ctrl + P opens the print preview."},
            {"type": "quiz", "ask": "A CSV file keeps the chart you made.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. CSV is plain text, so it keeps the values only. Charts, formulas and formats stay in the .xlsx file."},
            {"type": "code", "title": "Your turn: borders for the printout",
             "html": "<p>Grid lines do not print, but <strong>borders</strong> do. Get the budget ready for paper.</p>"
                     "<ul><li>Give <strong>A1:C10</strong> <strong>All Borders</strong>.</li>"
                     "<li>Make <strong>A1:C1</strong> bold.</li></ul>" + HOW_RANGE,
             "sheet": sheet(done, 3, 10, target=["A1"], widths=WB, ribbon=True, fmt_={}),
             "hint": "Type A1:C10 in the Name Box and choose All Borders. Then A1:C1 and Bold.",
             "checks": [fmt("A1:C10", {"border": "all"}, "A1 to C10 have all borders", "Give every cell from A1 to C10 a border on all four sides. Now {got}."),
                        fmt("A1:C1", {"bold": True}, "A1 to C1 are bold", "Make A1:C1 bold. Now {got}.")],
             "solution": ["Format A1:C10: All borders", "Format A1:C1: Bold"]},
        ]})

    # ---------- Lesson 5: Quiz, project and certificate ----------
    out.append({
        "id": "section-9-quiz-and-project", "title": "Final Quiz and Project: Monthly Budget",
        "summary": "Check what you learned, build the monthly budget in two parts, try it in Excel, and print your certificate.",
        "certificate": True,
        "certificate_text": "and built a monthly budget with formulas, a locked reference, an IF warning and a pie chart.",
        "steps": [
            {"type": "learn", "title": "Section 9 in a nutshell",
             "html": "<ul><li>A <strong>budget</strong> compares <strong>income</strong> (money in) with <strong>spending</strong> (money out). Plan it first: <strong>inputs</strong>, <strong>calculations</strong> and <strong>outputs</strong>.</li>"
                     "<li>Totals use <strong>SUM</strong>. <strong>Left over</strong> is income minus spending. A <strong>$</strong> reference such as <strong>$B$4</strong> stays put when you fill down.</li>"
                     "<li>Make it clear with <strong>Currency</strong> and <strong>Percentage</strong>, an <strong>IF</strong> warning, a red rule and a <strong>pie chart</strong> of the items.</li>"
                     "<li>Save as <strong>.xlsx</strong> to keep everything. <strong>CSV</strong> keeps only the values. Check the <strong>print preview</strong> with Ctrl + P.</li></ul>"
                     "<p>The project is a <strong>monthly budget</strong> for a made-up pupil. You build it in two parts, first here and then in Excel.</p>",
             "image": img("budget-finished", "The finished monthly budget: a green bold heading row, money in Currency, the shares 30%, 10% and 20%, Total income $150.00, Total spending $90.00, Left over $60.00 and On budget. Beside it, the pie chart Where my money goes")},
            {"type": "quiz", "ask": "In a budget, which cell is an output?",
             "options": ["Left over", "Allowance", "Food", "Job"],
             "answer": 0, "explain": "Left over is worked out by a formula and is the answer you want to read. The others are inputs you type."},
            {"type": "quiz", "ask": "What does =B5/$B$4 do when it is filled down?",
             "options": ["The first part changes row by row and $B$4 stays", "The first part stays and $B$4 changes row by row", "Both parts stay on the same cells in every row", "Both parts move down by one cell in each new row"],
             "answer": 0, "explain": "B5 is relative, so it becomes B6, B7 and so on. $B$4 is absolute, so it stays on the total income."},
            {"type": "quiz", "ask": "Total income is 150 and total spending is 160. What does =IF(B8>B4,\"Over budget\",\"On budget\") show?",
             "options": ["Over budget", "On budget", "TRUE", "-10"],
             "answer": 0, "explain": "160 is more than 150, so the test is TRUE and IF shows the second part: Over budget."},
            {"type": "quiz", "ask": "Which formula gives what is left over?",
             "options": ["=B4-B8", "=B8-B4", "=SUM(B4,B8)", "=B4/B8"],
             "answer": 0, "explain": "Left over is the total income minus the total spending: B4 - B8."},
            {"type": "quiz", "ask": "Which rows go in the pie chart?",
             "options": ["The items and their amounts, without the total", "The total row only, without any of the items", "The items and their amounts, with the total too", "The headings and the item names, without amounts"],
             "answer": 0, "explain": "A pie shows parts of a whole. The total is the whole, so it is not a slice."},
            {"type": "quiz", "ask": "Which file type keeps the formulas, formats and charts?",
             "options": [".xlsx", "CSV", "A text file", ".pdf"],
             "answer": 0, "explain": ".xlsx is the normal Excel file and keeps everything. CSV and text files keep only values."},
            {"type": "quiz", "ask": "Where do you find Orientation, Print Area and Scale to Fit?",
             "options": ["Page Layout", "Home", "Insert", "Data"],
             "answer": 0, "explain": "The Page Layout tab holds the page setup commands."},
            {"type": "quiz", "ask": "Which shortcut shows the print preview in Excel for Windows?",
             "options": ["Ctrl + P", "Ctrl + S", "Ctrl + B", "Ctrl + D"],
             "answer": 0, "explain": "Ctrl + P opens File > Print, which shows the preview. Ctrl + S saves and Ctrl + D fills down."},
            {"type": "fill", "ask": "Complete the sentences about the budget.",
             "code": ["A budget compares [[income]] with spending.", "[[CSV]] keeps only the values of one sheet."],
             "extra": ["output", "xlsx"],
             "explain": "A budget compares the money in with the money out. CSV is plain text and keeps only values."},
            {"type": "fill", "ask": "Complete the sentences about printing.",
             "code": ["The [[print area]] is the part of the sheet that prints.", "[[Landscape]] makes the page wide."],
             "extra": ["chart", "Portrait"],
             "explain": "The print area is the cells that will be printed. Landscape is the wide orientation."},
            {"type": "code", "project": True, "title": "Project part 1: Build the budget",
             "html": "<p>Build the monthly budget for a made-up pupil, <strong>Sam</strong>. Sam gets an allowance of $60 and $90 from a job, and spends money on food, a phone plan and fun.</p>"
                     "<ul><li><strong>B4</strong>: the total income, with SUM.</li>"
                     "<li><strong>B8</strong>: the total spending, with SUM.</li>"
                     "<li><strong>B9</strong>: what is left over, the income minus the spending.</li>"
                     "<li><strong>C5:C7</strong>: each cost divided by the total income, with <strong>$B$4</strong> locked. Fill it down.</li>"
                     "<li><strong>B10</strong>: an IF that shows <strong>Over budget</strong> when the spending is more than the income, and <strong>On budget</strong> when it is not.</li></ul>"
                     "<p>You should see 150, 90, 60, 0.3, 0.1, 0.2 and On budget.</p>",
             "sheet": sheet(INPUTS, 3, 10, open_=["B4", "B8", "B9", "B10"] + col("C", 5, 7), target=["B4", "B8", "B9", "B10"] + col("C", 5, 7), widths=WB, fill=True, fmt_=BOLDS),
             "hint": "B4 =SUM(B2:B3), B8 =SUM(B5:B7), B9 =B4-B8. C5 =B5/$B$4, then select C5:C7 and click Fill down. B10 =IF(B8>B4,\"Over budget\",\"On budget\").",
             "checks": [value("B4", 150), uses("B4", "SUM"), value("B8", 90), uses("B8", "SUM"),
                        value("B9", 60, fail="B9 should show 60, the income minus the spending. It shows {got}."), refs("B9"),
                        absref("C5", "B4", "C5 locks the total income with $B$4", "Lock the total income with $ in C5: $B$4. Now {got}."),
                        value("C5", 0.3), value("C7", 0.2, fail="C7 should show 0.2. Did you fill the formula down to C7? It shows {got}."),
                        value("B10", "On budget"), uses("B10", "IF")],
             "solution": lines({**TOT, **LEFT, **PCT, **WARN})},
            {"type": "code", "project": True, "title": "Project part 2: Make it clear",
             "html": "<p>The numbers are done. Now make Sam's budget clear.</p>"
                     "<ul><li><strong>B2:B9</strong>: the <strong>Currency</strong> format. <strong>C5:C7</strong>: the <strong>Percentage</strong> format.</li>"
                     "<li><strong>A1:C1</strong>: bold, with a fill colour.</li>"
                     "<li><strong>A4:B4</strong>, <strong>A8:B8</strong> and <strong>A9:B9</strong>: bold, so the totals stand out.</li>"
                     "<li><strong>B9</strong>: a <strong>Less Than 0</strong> rule with the light red colours.</li>"
                     "<li>A <strong>pie chart</strong> of <strong>A5:B7</strong> (no totals), with the title <strong>Where my money goes</strong>.</li></ul>" + HOW_RANGE +
                     "<p>Then change Fun to 100 in the practice sheet, and watch the warning, the red and the pie.</p>",
             "sheet": sheet(FULL, 3, 10, target=["B2", "C5", "A1", "B9", "A5"], widths=WB, ribbon=True, charts=True, cond_=True, fmt_={}),
             "hint": "Type B2:B9 in the Name Box and click Currency, then C5:C7 and Percent Style. Select A1:C1 for Bold and a fill colour, then the totals. Select B9, click Less Than, type 0, click OK. Select A5:B7, click Pie and give it the title.",
             "checks": [fmt("B2:B9", {"number": "currency"}, "B2 to B9 have the Currency format", "Give B2:B9 the Currency format. Now {got}."),
                        fmt("C5:C7", {"number": "percent"}, "C5 to C7 have the Percentage format", "Give C5:C7 the Percentage format. Now {got}."),
                        fmt("A1:C1", {"bold": True, "fill": "any"}, "A1 to C1 are bold with a fill colour", "Make A1:C1 bold with a fill colour. Now {got}."),
                        fmt("A4:B4", {"bold": True}, "The total income row is bold", "Make A4:B4 bold. Now {got}."),
                        fmt("A8:B8", {"bold": True}, "The total spending row is bold", "Make A8:B8 bold. Now {got}."),
                        fmt("A9:B9", {"bold": True}, "The left over row is bold", "Make A9:B9 bold. Now {got}."),
                        cond("B9", "lt", 0, "B9 has a Less Than 0 rule", "Add a Less Than 0 rule to B9. Now {got}.", style="red"),
                        chart_check("There is a pie chart of A5:B7: the items, without the totals", "Make a pie chart of A5:B7. Now {got}.", kind="pie", range="A5:B7"),
                        chart_check("The chart title says Where my money goes", "Change the chart title to Where my money goes. Now {got}.", title="money"),
                        value("B10", "On budget", "B10 still shows On budget", "B10 should still show On budget. It shows {got}.")],
             "solution": ["Format B2:B9: Currency", "Format C5:C7: Percentage", "Format A1:C1: Bold, Fill colour Light green",
                          "Format A4:B4: Bold", "Format A8:B8: Bold", "Format A9:B9: Bold",
                          "Highlight B9: less than 0 (red)", "Chart A5:B7: Pie", "Chart title: Where my money goes"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and build Sam's budget in the real program.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Type the formulas: <strong>B4</strong> <strong>=SUM(B2:B3)</strong>, <strong>B8</strong> <strong>=SUM(B5:B7)</strong>, <strong>B9</strong> <strong>=B4-B8</strong>. "
                     "In <strong>C5</strong> type <strong>=B5/$B$4</strong> and fill it down to <strong>C7</strong>. In <strong>B10</strong> type <strong>=IF(B8&gt;B4,\"Over budget\",\"On budget\")</strong>.</li>"
                     "<li>Select <strong>B2:B9</strong> and press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>$</kbd>. Select <strong>C5:C7</strong> and press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>%</kbd>. "
                     "Make the headings and the totals bold with <kbd>Ctrl</kbd> + <kbd>B</kbd>, and give <strong>A1:C1</strong> a fill colour.</li>"
                     "<li>Select <strong>B9</strong>. Click <strong>Home &gt; Conditional Formatting &gt; Highlight Cells Rules &gt; Less Than</strong>, type <strong>0</strong> and click <strong>OK</strong>.</li>"
                     "<li>Select <strong>A5:B7</strong>. Click <strong>Insert &gt; Charts &gt; Insert Pie or Doughnut Chart &gt; Pie</strong> and change the title to <strong>Where my money goes</strong>.</li>"
                     "<li>Change <strong>Fun</strong> to <strong>100</strong>: the warning says Over budget, Left over is red and the pie changes. Then change it back to 30.</li>"
                     "<li>Click <strong>Page Layout &gt; Orientation &gt; Landscape</strong>. Press <kbd>Ctrl</kbd> + <kbd>P</kbd> to see the print preview. Press <kbd>Esc</kbd> to go back.</li>"
                     "<li>Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>). Then click <strong>File &gt; Save As</strong>, pick <strong>CSV (Comma delimited)</strong> "
                     "and save a copy with another name. Open that copy in Notepad (or TextEdit): only the values are left.</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "excel": {"path": "Page Layout > Page Setup > Orientation", "win": "Ctrl + P shows the print preview",
                       "note": "Excel may warn that some features might be lost in CSV. That is expected: the CSV copy keeps only the values. Your .xlsx file is not changed."},
             "remember": REM[5]},
            {"type": "learn", "title": "What next?",
             "html": "<p>Well done! You can now plan a sheet, build it with formulas, make it clear and print it. Choose what to learn next:</p>"
                     "<ul><li><a href='../excel-igcse/index.html'><strong>Excel Intermediate (for IGCSE ICT)</strong></a>: exam-style spreadsheets, with rounding, lookups and more.</li>"
                     "<li><a href='../word-course/index.html'><strong>Word Basic</strong></a>: word processing for beginners.</li></ul>"
                     "<p>Meanwhile, you can keep practising: change the numbers in Sam's budget, or plan a budget of your own, such as a school trip or a party.</p>"},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    from make_excel_section1 import balance_first
    balance_first(data["lessons"], 9)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-9.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-9.json", sum(len(les["steps"]) for les in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
