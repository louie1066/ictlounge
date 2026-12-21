"""Builds content/excel-course/notes-9.json (Excel Basic, Section 9 notes: Final Project, Monthly Budget). Run: python3 scripts/make_excel_notes9.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section9.py. All numbers are made up.
Each practice task keeps the solution lines it was made from in OPS, and the build checks that the engine (js/excel-course.js) turns the
starter into exactly the solution's cells (see check_with_engine). Saving and printing has no practice sheet: its practice is a short
question task about the steps, so the practice there is formulas and formats only on the budget concepts."""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section6 import table, bold_head  # noqa: E402
from make_excel_section8 import lines, col, fill_col  # noqa: E402
from make_excel_section9 import (T, REM, SUM_BOX, NUMBER_BOX, PIE_BOX, SAVE_BOX, PAGE_BOX, PREVIEW_BOX, CF_BOX0, INPUTS, TOT, LEFT, PCT, WARN,  # noqa: E402
                                 WB, sheet as lesson_sheet)
from make_excel_section8 import IF_BOX  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
IMG = {
    "plan": img("budget-plan", "A plan in three boxes joined by arrows. Inputs: allowance 60, job 90, food 45, phone 15, fun 30. Calculations: total income, total spending and left over. Outputs: the totals, the percentages and the warning"),
    "sketch": img("budget-sketch", "A paper sketch of a monthly budget table with three columns, Item, Amount and % of income, and a row for each item and each total"),
    "formulas": img("budget-formulas", "The monthly budget with its formulas beside the answers: B4 =SUM(B2:B3) gives 150, B8 =SUM(B5:B7) gives 90, B9 =B4-B8 gives 60 and C5 =B5/$B$4 gives 30%"),
    "lock": img("budget-lock", "Two ways to fill down the percentage column. Wrong: =B5/B4 in C5 becomes =B6/B5 and =B7/B6 below it, with wrong answers. Right: =B5/$B$4 keeps $B$4 locked on every row"),
    "formats": img("budget-formats", "The budget before and after formatting. Before: plain numbers such as 60 and 0.3. After: money with a dollar sign, percentages such as 30%, bold totals and a green heading row"),
    "over": img("budget-over-budget", "The IF warning in B10. With Fun at 30, spending of 90 is not more than income of 150, so it says On budget. With Fun at 100, spending is more than income, so it says Over budget"),
    "pie": img("budget-pie", "A pie chart titled Where my money goes, made from A5:B7. Food is half of the pie, Fun is a third and Phone is the rest. The total spending row is left out, because its slice would be as big as all the rest"),
    "types": img("file-types", "The same budget saved two ways. As .xlsx it keeps the bold headings, the money formats and the pie chart. As CSV it is plain text with the values separated by commas, and no formats or chart"),
    "layout": img("page-layout-tab", "The Page Layout tab of the ribbon. The Page Setup group has Margins, Orientation, Size, Print Area and Print Titles. Scale to Fit has Width, Height and Scale. A portrait page and a landscape page are drawn below"),
    "preview": img("print-preview", "The print preview in Excel: the budget table with the pie chart on page 1 of 1, and the Print settings on the left, including Orientation and Fit Sheet on One Page"),
}
OPS = {}


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def task(level, title, text, cells, cols, rows, ops, explain, widths=None, target=(), fmt_=None, ribbon=False, fill=False):
    OPS[title] = "\n".join(ops)
    starter = lesson_sheet(cells, cols, rows, target=target, widths=widths, fill=fill, fmt_=fmt_, ribbon=ribbon)
    typed = dict(cells)
    for line in ops:
        m = re.match(r"^([A-Z]{1,3}\d+): (.*)$", line)
        if m:
            typed[m.group(1)] = m.group(2)
    sol = {"cells": typed, "cols": cols, "rows": rows, "fmt": fmt_ if fmt_ is not None else bold_head(cols)}
    if widths:
        sol["widths"] = widths
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": sol, "explain": explain}


TRIP = table(["Item", "Cost ($)"], [["Bus", 12], ["Lunch", 9], ["Ticket", 18]])
CLUB = table(["Item", "Amount"], [["Fees", 40], ["Cake sale", 25], ["Prizes", 30], ["Snacks", 10]])
SAVE = {"A1": "Item", "B1": "Amount", "A2": "Birthday money", "B2": "80", "A3": "Walking dogs", "B3": "45", "A4": "Total saved", "A5": "Bike", "B5": "120", "A6": "Left to find"}
PETS = {"A1": "Item", "B1": "Cost", "C1": "% of costs", "A2": "Food", "B2": "30", "A3": "Toys", "B3": "10", "A4": "Vet", "B4": "20", "A5": "Total", "B5": "=SUM(B2:B4)"}
W2 = {"A": 100, "B": 80}
W3 = {"A": 100, "B": 80, "C": 92}

CONCEPTS = [
    {"id": "plan-the-sheet", "lesson": "plan-the-sheet", "title": "Plan the sheet",
     "intro": "<p>A <strong>budget</strong> compares <strong>income</strong>, the money that comes in, with <strong>spending</strong>, the money that goes out. "
              "Before you type, plan the sheet: the <strong>inputs</strong> you type, the <strong>calculations</strong> that work things out and the "
              "<strong>outputs</strong> you want to read.</p>",
     "terms": terms("Budget", "Income", "Spending", "Calculation", "Output"),
     "steps": ["Sketch the table on paper: one column for the item and one for the amount.",
               "List the inputs: the numbers you type, such as 60 and 90.",
               "List the calculations: total income, total spending and left over.",
               "Put a label in column A for every row, then type each number once."],
     "images": [IMG["sketch"], IMG["plan"]],
     "example": {"excel": SUM_BOX, "title": "Sam's inputs",
                 "intro": "<p>Change an amount in column B. The totals are empty for now, because they are the next job.</p>",
                 "sheet": lesson_sheet(INPUTS, 3, 10, open_=["B2", "B3", "B5", "B6", "B7"], widths=WB),
                 "explain": ["The numbers in B2, B3, B5, B6 and B7 are the inputs.", "The rows Total income, Total spending and Left over are outputs, ready for formulas.", "Every row has a label in column A."]},
     "mistakes": [{"wrong": "Typing the total as a number, such as 150", "why": "It will not change when an input changes.", "right": "Use a formula such as =SUM(B2:B3)"},
                  {"wrong": "Typing the same number in two places", "why": "You may change one and forget the other.", "right": "Type it once and let formulas use it"},
                  {"wrong": "Rows with no label", "why": "You cannot tell what a number means.", "right": "Put a label in column A for every row"}],
     "practice": [
         task("Easy", "Trip costs", "<p>In <strong>A5</strong> type the label <strong>Total</strong>, and in <strong>B5</strong> add up the three costs with SUM.</p>",
              TRIP, 2, 5, ["A5: Total", "B5: =SUM(B2:B4)"], "<p>=SUM(B2:B4) adds 12, 9 and 18: 39. The label in A5 says what the number is.</p>", widths=W2, target=["A5", "B5"]),
         task("Medium", "Club money", "<p>In <strong>A6</strong> type <strong>Total</strong>, and in <strong>B6</strong> add up the four amounts.</p>",
              CLUB, 2, 6, ["A6: Total", "B6: =SUM(B2:B5)"], "<p>=SUM(B2:B5) adds 40, 25, 30 and 10: 105.</p>", widths=W2, target=["A6", "B6"]),
         task("Challenge", "Saving for a bike", "<p>In <strong>B4</strong>, add up the money saved. In <strong>B6</strong>, work out how much is <strong>left to find</strong> for the bike: the price in B5 minus the money saved.</p>",
              SAVE, 2, 6, ["B4: =SUM(B2:B3)", "B6: =B5-B4"], "<p>=SUM(B2:B3) gives 125. =B5-B4 gives 120-125, which is -5: Sam already has enough.</p>", widths={"A": 112, "B": 80}, target=["B4", "B6"]),
     ],
     "remember": REM[1]},
    {"id": "build-the-budget", "lesson": "build-the-budget", "title": "Build the budget",
     "intro": "<p>Use <strong>SUM</strong> for the totals and subtract to find what is <strong>left over</strong>. A <strong>percentage of income</strong> divides one cost by the total income. "
              "Lock the total with <strong>$B$4</strong> so the formula still points at it when you fill down.</p>",
     "terms": terms("Left over", "Percentage of income"),
     "steps": ["In B4 type =SUM(B2:B3) for the total income. In B8 type =SUM(B5:B7) for the total spending.",
               "In B9 type =B4-B8 for what is left over.",
               "In C5 type =B5/$B$4, then fill it down to C7.",
               "Check one total by adding by hand."],
     "images": [IMG["formulas"], IMG["lock"]],
     "example": {"excel": NUMBER_BOX, "title": "Totals and percentages",
                 "intro": "<p>Change Fun in B7 and watch the totals, the left over and the percentages.</p>",
                 "sheet": lesson_sheet({**INPUTS, **TOT, **LEFT, **PCT}, 3, 9, open_=["B2", "B3", "B5", "B6", "B7"], widths=WB),
                 "explain": ["B4 and B8 add up their ranges.", "B9 subtracts: income minus spending.", "C5:C7 all divide by $B$4, the locked total income."]},
     "mistakes": [{"wrong": "=B5/B4 filled down", "why": "B4 moves down to B5 and B6, so the answers are wrong.", "right": "=B5/$B$4"},
                  {"wrong": "=SUM(B4:B7) for the spending", "why": "It includes the total income in B4.", "right": "=SUM(B5:B7)"},
                  {"wrong": "=B8-B4 for left over", "why": "It is spending minus income, so the sign is backwards.", "right": "=B4-B8"}],
     "practice": [
         task("Easy", "Left over", "<p>In <strong>B4</strong> subtract the spending (B3) from the income (B2) to find what is left over.</p>",
              {"A1": "Item", "B1": "Amount", "A2": "Income", "B2": "50", "A3": "Spending", "B3": "35", "A4": "Left over"}, 2, 4, ["B4: =B2-B3"],
              "<p>=B2-B3 gives 15: income minus spending.</p>", widths=W2, target=["B4"]),
         task("Medium", "Share of costs", "<p>In <strong>C2</strong>, work out Food as a share of the total in B5. Use a <strong>$</strong> so it can be filled down, then fill it to <strong>C4</strong>.</p>",
              PETS, 3, 5, lines(fill_col("C", 2, 4, "=B{r}/$B$5")), "<p>=B2/$B$5 gives 0.5, which is 50% once it has the Percentage format. The filled formulas give 17% and 33%, and $B$5 stays locked.</p>",
              widths=W3, target=col("C", 2, 4), fill=True),
         task("Challenge", "Pocket money plan", "<p>In <strong>B4</strong> add up the two incomes. In <strong>B8</strong> add up the three costs. In <strong>B9</strong> work out what is left over.</p>",
              {"A1": "Item", "B1": "Amount", "A2": "Allowance", "B2": "20", "A3": "Chores", "B3": "15", "A4": "Total income", "A5": "Games", "B5": "12", "A6": "Snacks", "B6": "8",
               "A7": "Bus", "B7": "6", "A8": "Total spending", "A9": "Left over"}, 2, 9, ["B4: =SUM(B2:B3)", "B8: =SUM(B5:B7)", "B9: =B4-B8"],
              "<p>Income is 35, spending is 26 and left over is 9.</p>", widths={"A": 112, "B": 80}, target=["B4", "B8", "B9"]),
     ],
     "remember": REM[2]},
    {"id": "make-it-clear", "lesson": "make-it-clear", "title": "Make it clear",
     "intro": "<p>Formats, a warning and a chart make a budget easy to read. Use <strong>Currency</strong> for money and <strong>Percentage</strong> for shares. "
              "An <strong>IF</strong> formula can show a <strong>warning message</strong> when you are <strong>over budget</strong>, and a rule can turn a negative left over red.</p>",
     "terms": terms("Over budget", "Warning message"),
     "steps": ["Select B2:B9 and click Currency. Select C5:C7 and click Percentage. Make the headings and totals bold.",
               "In B10 type =IF(B8>B4,\"Over budget\",\"On budget\").",
               "Select B9. Click Home > Conditional Formatting > Highlight Cells Rules > Less Than, type 0 and click OK.",
               "Select the items and amounts, A5:B7, without the totals. Click Insert > Charts > Pie and give it a title."],
     "images": [IMG["formats"], IMG["over"], IMG["pie"]],
     "example": {"excel": IF_BOX, "title": "Over or on budget",
                 "intro": "<p>Change Fun in B7 to 100 and watch B10. Then change it back to 30.</p>",
                 "sheet": lesson_sheet({**INPUTS, **TOT, **LEFT, **WARN}, 2, 10, open_=["B5", "B6", "B7"], widths={"A": 112, "B": 90}),
                 "explain": ["B8>B4 asks: is spending more than income?", "TRUE shows Over budget. FALSE shows On budget.", "With Fun at 100, spending is 160, which is more than 150."]},
     "mistakes": [{"wrong": "Charting the totals as well as the items", "why": "The total spending slice is as big as all the others together.", "right": "Chart A5:B7 only"},
                  {"wrong": "=IF(B8>B4,Over budget,On budget)", "why": "Words without quotes look like names, so Excel shows #NAME?.", "right": "=IF(B8>B4,\"Over budget\",\"On budget\")"},
                  {"wrong": "A chart with no title", "why": "The reader has to guess what it shows.", "right": "Click the title and type your own, such as Where my money goes"}],
     "practice": [
         task("Easy", "Warning", "<p>In <strong>B4</strong>, show <strong>Over budget</strong> when the cost in B3 is more than the money in B2, and <strong>On budget</strong> when it is not.</p>",
              {"A1": "Item", "B1": "Amount", "A2": "Money", "B2": "40", "A3": "Cost", "B3": "55", "A4": "Check"}, 2, 4, ['B4: =IF(B3>B2,"Over budget","On budget")'],
              "<p>55 is more than 40, so B4 says Over budget.</p>", widths=W2, target=["B4"]),
         task("Medium", "Warning words", "<p>In <strong>B4</strong>, show <strong>Too high</strong> when the spending in B3 is more than the income in B2, and <strong>Fine</strong> when it is not.</p>",
              {"A1": "Item", "B1": "Amount", "A2": "Income", "B2": "90", "A3": "Spending", "B3": "60", "A4": "Check"}, 2, 4, ['B4: =IF(B3>B2,"Too high","Fine")'],
              "<p>60 is not more than 90, so B4 says Fine.</p>", widths=W2, target=["B4"]),
         task("Challenge", "Can I buy it?", "<p>In <strong>B4</strong>, show <strong>Yes</strong> when the savings in B2 are <strong>equal to or more than</strong> the price in B3, and <strong>Not yet</strong> when they are not.</p>",
              {"A1": "Item", "B1": "Amount", "A2": "Savings", "B2": "75", "A3": "Price", "B3": "75", "A4": "Buy?"}, 2, 4, ['B4: =IF(B2>=B3,"Yes","Not yet")'],
              "<p>75 is equal to 75, so &gt;= gives TRUE and B4 says Yes. A plain &gt; would say Not yet.</p>", widths=W2, target=["B4"]),
     ],
     "remember": REM[3]},
    {"id": "saving-and-printing", "lesson": "saving-and-printing", "title": "Saving and printing",
     "intro": "<p>A <strong>.xlsx</strong> file keeps formulas, formats and charts. A <strong>CSV</strong> file keeps only the values of one sheet. Use <strong>Save As</strong> to pick another file type. "
              "<strong>Page setup</strong> controls how the sheet fits on paper, and <strong>print preview</strong> shows the page before you print.</p>",
     "terms": terms(".xlsx and CSV", "Save As", "Page setup", "Orientation", "Print area", "Print preview"),
     "steps": ["Press Ctrl + S to save your work. Use File > Save As to save a copy or pick another file type.",
               "Click Page Layout > Orientation to pick Portrait or Landscape. Use Print Area > Set Print Area to print only some cells.",
               "If the sheet is too wide, click Page Layout and set Width to 1 page in Scale to Fit.",
               "Press Ctrl + P (Command + P on a Mac) to see the print preview before you print."],
     "images": [IMG["types"], IMG["layout"], IMG["preview"]],
     "example": {"excel": SAVE_BOX, "title": "What a CSV keeps",
                 "intro": "<p>This sheet has formulas and formats in Excel. In a CSV copy, only the values would be left.</p>",
                 "sheet": lesson_sheet({**INPUTS, **TOT, **LEFT}, 2, 9, widths={"A": 112, "B": 90}),
                 "explain": ["As .xlsx, B4 keeps its formula =SUM(B2:B3).", "As CSV, the line for Total income is just Total income,150.", "Colours, bold and charts are lost in a CSV file."]},
     "mistakes": [{"wrong": "Saving the final budget only as CSV", "why": "The formulas, formats and chart are lost.", "right": "Keep an .xlsx copy"},
                  {"wrong": "Printing without looking at the preview", "why": "Columns may spill onto a second page.", "right": "Press Ctrl + P and check first"},
                  {"wrong": "Expecting the print preview to show colours", "why": "It is black and white unless your printer prints in colour.", "right": "Judge the layout, not the colours"}],
     "remember": REM[4]},
]


def check_with_engine():
    """Applies each practice task's solution lines to its starter with js/excel-course.js: the cells must equal the solution's, differ from
    the starter's, and show no error value."""
    tasks = [{"title": p["title"], "op": OPS[p["title"]], "starter": p["starter"], "solution": p["solution"]} for c in CONCEPTS for p in c.get("practice", [])]
    js = """
const X = require(%s); const tasks = JSON.parse(require("fs").readFileSync(0, "utf8")); let bad = 0;
for (const t of tasks) {
  const cells = X.normSheet(t.starter).cells, sol = X.parseSolution(t.op);
  Object.keys(sol).forEach(k => { cells[k] = sol[k]; });
  const want = X.normSheet(t.solution), sh = X.makeSheet(cells);
  const shown = Object.keys(sol).map(k => k + "=" + X.display(sh.value(k))).join(" ");
  const same = JSON.stringify(cells) === JSON.stringify(want.cells);
  const unchanged = JSON.stringify(X.normSheet(t.starter).cells) === JSON.stringify(want.cells);
  if (!same) { bad++; console.log("DIFFERENT FROM THE ENGINE", t.title); }
  else if (unchanged) { bad++; console.log("STARTER SAME AS SOLUTION", t.title); }
  else if (Object.keys(sol).some(k => /^#/.test(X.display(sh.value(k))))) { bad++; console.log("ERROR VALUE", t.title, shown); }
  else console.log("ok", t.title.padEnd(22), shown);
}
process.exit(bad ? 1 : 0);""" % json.dumps(str(ROOT / "js" / "excel-course.js"))
    res = subprocess.run(["node", "-e", js], input=json.dumps(tasks), text=True, capture_output=True)
    print(res.stdout + res.stderr)
    if res.returncode:
        sys.exit("notes-9: a practice solution does not match the engine")


def main():
    check_with_engine()
    data = {"title": "Section 9 Notes: Final Project, Monthly Budget",
            "summary": "Detailed notes for Excel Basic Section 9: plan a sheet, build a monthly budget with SUM and a $ reference, make it clear with formats, an IF warning, "
                       "a red rule and a pie chart, then save, set up the page and print, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-9.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-9.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
