"""Builds content/excel-advanced/section-9.json (Excel Advanced, Section 9 What-if Models and Final Paper). Run: python3 scripts/make_excel_advanced_section9.py
Lessons 1 to 4: building a model, scenarios, Goal Seek (js/excel-goalseek.js, "adv": ["goalseek"]) and testing. Lessons 5 and 6: the two exam-style papers (their data, tasks and marks are as Mark approved
them, in the same proposal). Lesson 7: the final quiz and the certificate. The data of the papers is at the end of the helpers: scripts/make_excel_advanced_practice.py 9 uses it too.
Diagrams: scripts/make_excel_advanced_diagrams.py 9. Notes: scripts/make_excel_advanced_notes9.py. Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), section 9 Modelling (what-if analysis, scenarios, goal seek) and 8.2 Testing a spreadsheet. All data and tasks are original. The key word
cards (T) and Remember sentences (REM) are as Mark approved them on 23 Dec 2026 (claude/excel-advanced-section9-proposal.md): do not reword them.
Microsoft support pages (checked 23 Dec 2026): Data > Forecast > What-If Analysis > Goal Seek; the Set cell holds the formula, the By changing cell must be used by that formula, and there is only one of
them; a scenario is a saved set of values (Scenario Manager, not in Excel for the web)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix, value, text  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, balance, uses, grid, unlocked, protected  # noqa: E402
from make_excel_advanced_section2 import table, one, fn, down, filled  # noqa: E402
from make_excel_advanced_section6 import data, plain, second, d  # noqa: E402
from make_excel_advanced_section7 import fields, pc, pcell, pivot  # noqa: E402
from make_excel_advanced_section8 import chart, ec  # noqa: E402

T = {
    "Assumption": ("A number that you expect, but cannot be sure of, such as how many people will come.", "40 customers", None),
    "Fixed cost": ("A cost that stays the same, however many you sell.", "Table rent: $25", None),
    "Variable cost": ("A cost that goes up with every one you sell.", "Paint: $0.50 for each face", None),
    "Profit": ("The money left when you take all the costs away from the income.", "120 \u2212 20 \u2212 25 = 75", "75"),
    "Hard-coded number": ("A number typed inside a formula instead of in its own cell.", "=B4*3", "3"),
    "Scenario": ("A set of input values for one possible situation.", "Rainy day: 80 customers", None),
    "Best case": ("The scenario where things go as well as you can expect.", "Sunny: 320 customers", None),
    "Worst case": ("The scenario where things go as badly as you can expect.", "Rainy: 80 customers", None),
    "Scenario picker": ("A drop-down list that puts one scenario's numbers into the model.", "Choose Sunny in B1", None),
    "What-if table": ("A grid that shows the result for many pairs of inputs.", "3 prices \u00d7 3 numbers of guests", None),
    "Goal Seek": ("An Excel tool that finds the input you need to get the result you want.", "Data > What-If Analysis > Goal Seek", "Goal Seek"),
    "Set cell": ("The cell with the result you want to reach. It must hold a formula.", "Set cell: B9", "B9"),
    "To value": ("The result you want, typed as a number.", "To value: 150", "150"),
    "By changing cell": ("The one input that Goal Seek may change.", "By changing cell: B4", "B4"),
    "Break-even point": ("Where income and costs are the same, so the profit is 0.", "$150 in, $150 out", None),
    "Expected result": ("The answer that a test should give. You work it out before the test.", "10 parcels \u00d7 $4 = 40", "40"),
    "Actual result": ("The answer that the model really gives.", "B9 shows 40", "40"),
    "Logic error": ("A formula that works but gives the wrong answer. Excel shows no error message.", "&gt; where you need &gt;=", None),
    "Simplified": ("A model leaves out some parts of real life to keep it easy to use.", "No bad weather in the model", None),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg.replace("&gt;", ">")} | ({"mark": mark} if mark else {})


REM = [None,
       "Give every input its own cell, with a label and a unit.",
       "Do not type an input inside a formula. Use its cell reference.",
       "Write your assumptions next to the model, so that other people can check them.",
       "Profit = income \u2212 fixed costs \u2212 variable costs. A negative profit is a loss.",
       "A scenario changes the inputs. The formulas stay the same.",
       "Try at least three scenarios: the worst case, the most likely case and the best case.",
       "The names in the picker must match the scenario headings, or MATCH gives #N/A.",
       "In a what-if table, lock the column of the left input ($A9) and the row of the top input (B$8).",
       "The Set cell must hold a formula. The By changing cell must hold a typed number.",
       "Goal Seek can change only one input at a time.",
       "Goal Seek replaces the old input. Click Cancel if you want to keep it.",
       "If another input changes later, run Goal Seek again. It does not update by itself.",
       "You cannot sell part of a ticket. To break even, round the answer up.",
       "Work out the expected result yourself before you look at the model.",
       "Change one input at a time, so you know what caused the change.",
       "No error message does not mean that the answer is right.",
       "Test with normal, extreme and abnormal data.",
       "A model gives a forecast, not a fact. It is only as good as its inputs and formulas."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
NOTE_BOX = {"path": "Home > Fill Color", "note": "Give the inputs their own colour, such as pale yellow. Then everyone can see which cells they may change. You can also add an <strong>input message</strong> and protect the other cells (Section 1)."}
EXAM_HARD = {"exam": True, "title": "Exam tip: use the cell", "note": "If the price is in B4, a formula with B4 in it earns the marks. A formula with the number typed in it often does not, even when the answer is right."}
SCEN_BOX = {"path": "Data > Forecast > What-If Analysis > Scenario Manager", "note": "Excel can also save scenarios for you. You give each one a name and its input values, then click <strong>Show</strong>. You do not need this tool here: scenarios in columns are easier to see and to check."}
TABLE_BOX = {"path": "Data > Forecast > What-If Analysis > Data Table", "note": "\u201cScenario picker\u201d and \u201cwhat-if table\u201d are our own simple names. Excel has a tool called <strong>Data Table</strong> that fills a grid like this one, but one formula with mixed references does the same job."}
GOAL_BOX = {"path": "Data > Forecast > What-If Analysis > Goal Seek", "note": "When you click OK, Excel shows the new numbers on the sheet straight away. Click <strong>OK</strong> again to keep them, or <strong>Cancel</strong> to get the old input back. Goal Seek is in Excel for Windows and Mac, but not in Excel for the web."}
NEAR_BOX = {"mouse": "Click the cell that changed and read the exact number in the formula bar.", "note": "Excel stops when it is very close to the target, so you may see an answer such as <strong>27.9998</strong>. Check it, then type the sensible number, such as 28."}
EXAM_GOAL = {"exam": True, "title": "Exam tip: show all three boxes", "note": "If the question asks for evidence of Goal Seek, take the screenshot while the three boxes are filled in, before you click OK."}
EXAM_TEST = {"exam": True, "title": "Exam tip: write the number", "note": "In a test plan, \u201cit works\u201d is not an expected result. Write the exact answer, such as <strong>72</strong>."}

EXAM_TIME = {"exam": True, "title": "Exam tip: use the marks", "note": "This paper gives you a little more than one and a half minutes for each mark. If you are stuck, go to the next task and come back later."}
EXAM_ROWS = {"exam": True, "title": "Exam tip: count the rows", "note": "Write down how many rows you have after each step. If the number is wrong, you know which step to check."}


# ---------- Sheets and checks ----------
def model(cells, target, openc, cols=2, rows=None, w=None, **kw):
    """A small model with labels in column A and numbers in column B. openc: the inputs that the learner may change."""
    rows = rows or max(int("".join(ch for ch in k if ch.isdigit())) for k in cells)
    return sheet(cells, cols, rows, widths={"A": 168, "B": 84} | (w or {}), target=target, open=openc, **({"bold": ["A1"]} | kw))


def goal(set_, to, by):
    return chk("goal_seek", set_, f"Goal Seek is used on {set_}, to {to}, by changing {by}", "{got}.", to=to, by=by)


def hide(c, label):
    """A label for the exam papers that does not give the answer away. The message after a wrong Submit still helps."""
    return c | {"label": label}


def v(cell, n, label=None):
    return fix(value(cell, n, label=label))


def word(cell, w):
    return fix(text(cell, w))


def cols_(spec):
    """{"A": ["x", "y"], ...} -> cells from row 1; empty strings are left out."""
    return {f"{c}{r}": x for c, xs in spec.items() for r, x in enumerate(xs, 1) if x != ""}


# ---------- Paper 1: Riverside Open-air Theatre (all made up) ----------
BOOK_HEAD = ["Booking", "Date", "Seats", "Show", "Zone", "Day", "Price", "Discount", "Cost"]
BOOK = [("PIRATES-F", "02/07/2027", "4"), ("ROBOTS-M", "03/07/2027", "6"), ("PIRATES-B", "04/07/2027", "10"), ("DRAGONS-M", "06/07/2027", "3"), ("ROBOTS-F", "09/07/2027", "2"),
        ("DRAGONS-B", "10/07/2027", "12"), ("PIRATES-M", "10/07/2027", "5"), ("ROBOTS-B", "14/07/2027", "8"), ("DRAGONS-F", "17/07/2027", "4"), ("PIRATES-F", "18/07/2027", "6")]
PRICES = {"A1": "Ticket prices ($)", "A3": "Zone", "B3": "Weekday", "C3": "Weekend", "A4": "F", "B4": "12", "C4": "15", "A5": "M", "B5": "10", "C5": "12", "A6": "B", "B6": "6", "C6": "8"}
BOOK_FX = {"D": '=LEFT(A{r},FIND("-",A{r})-1)', "E": "=RIGHT(A{r},1)", "F": '=IF(WEEKDAY(B{r},2)>5,"Weekend","Weekday")',
           "G": "=INDEX(Prices!$B$4:$C$6,MATCH(E{r},Prices!$A$4:$A$6,0),MATCH(F{r},Prices!$B$3:$C$3,0))", "H": "=IFS(C{r}>=10,20%,C{r}>=6,10%,TRUE,0)", "I": "=C{r}*G{r}*(1-H{r})"}
BOOK_ANS = {"D": [a.split("-")[0] for a, _, _ in BOOK], "E": [a[-1] for a, _, _ in BOOK],
            "F": ["Weekday", "Weekend", "Weekend", "Weekday", "Weekday", "Weekend", "Weekend", "Weekday", "Weekend", "Weekend"],
            "G": [12, 12, 8, 10, 12, 8, 12, 6, 15, 15], "H": [0, 0.1, 0.2, 0, 0, 0.2, 0, 0.1, 0, 0.1], "I": [48, 64.8, 64, 30, 24, 76.8, 60, 43.2, 60, 81]}
BOOK_W = {"A": 112, "B": 92, "C": 62, "D": 94, "E": 54, "F": 86, "G": 56, "H": 88, "I": 60}
BOOK_BOLD = ["A1", *(f"{c}3" for c in "ABCDEFGHI")]
SHOWS, ZONES = ["Pirates", "Robots", "Dragons"], ["F", "M", "B"]
SEATS = [[10, 5, 10], [2, 6, 8], [4, 3, 12]]
SEATS_FX = "=SUMIFS($C$4:$C$13,$D$4:$D$13,$A{r},$E$4:$E$13,{c}$16)"
SUMMARY = {"A15": "Seats for each show", "A16": "Show", "B16": "F", "C16": "M", "D16": "B"} | {f"A{r}": s for r, s in enumerate(SHOWS, 17)} | {"A21": "Total cost ($)", "A22": "Largest weekday booking", "A23": "Weekend, 6 seats or more"}
SUMMARY_FX = {f"{c}{r}": SEATS_FX.format(r=r, c=c) for r in (17, 18, 19) for c in "BCD"} | {"D21": "=SUM(I4:I13)", "D22": '=MAXIFS(C4:C13,F4:F13,"Weekday")', "D23": '=COUNTIFS(F4:F13,"Weekend",C4:C13,">=6")'}
NIGHT = {"A1": "One night", "A3": "Tickets sold", "B3": "180", "A4": "Ticket price ($)", "B4": "11", "A5": "Cost per guest ($)", "B5": "1.5", "A6": "Show licence ($)", "B6": "650", "A7": "Stage hire ($)", "B7": "420", "A8": "Staff", "B8": "8", "A9": "Pay for each ($)", "B9": "45",
         "A11": "Income ($)", "A12": "Variable costs ($)", "A13": "Fixed costs ($)", "A14": "Total costs ($)", "A15": "Profit ($)"}
NIGHT_FX = {"B11": "=B3*B4", "B12": "=B3*B5", "B13": "=B6+B7+B8*B9", "B14": "=B12+B13", "B15": "=B11-B14"}
WHATIF = {"A17": "Rainy night: profit ($)", "A18": "Sunny night: profit ($)"}
PLAN = {"A1": "Tickets sold", "B1": "Type of data", "C1": "Result", "A2": "300", "A3": "301"}


def bookings(done=False):
    """The Bookings sheet, empty in D4:I13 or with task 1 done."""
    cells = {"A1": "Bookings"} | {f"{'ABCDEFGHI'[c]}3": h for c, h in enumerate(BOOK_HEAD)}
    for r, row in enumerate(BOOK, 4):
        cells |= {f"{'ABC'[c]}{r}": x for c, x in enumerate(row)}
    for c, fx in BOOK_FX.items() if done else ():
        cells |= filled(c, fx, 4, 13)
    return cells


# ---------- Paper 2: Fix-It Cafe (all made up) ----------
JOB_HEAD = ["Job", "Date", "Kind", "Item", "Minutes", "Result", "Branch"]
HARBOUR = ["Job;Date;Kind;Item;Minutes;Result;Branch;Notes", "0041;05/06/2027;Kitchen;Toaster;35;Fixed;Harbour;New plug", "0042;05/06/2027;Computer;Laptop;60;Fixed;Harbour;", "0043;12/06/2027;Clothes;Jacket;20;Fixed;Harbour;New zip",
           "0044;12/06/2027;Kitchen;Kettle;25;Not fixed;Harbour;No parts", "0045;12/06/2027;Toys;Robot;30;Fixed;Harbour;", "0046;19/06/2027;Computer;Printer;50;Not fixed;Harbour;Too old", "0047;19/06/2027;Clothes;Jeans;15;Fixed;Harbour;",
           "0048;26/06/2027;Garden;Lamp;40;Fixed;Harbour;New bulb"]
HILL = [("0207", "05/06/2027", "Kitchen, Mixer", "45", "Fixed"), ("0208", "05/06/2027", "Clothes, Dress", "25", "Fixed"), ("0209", "12/06/2027", "Toys, Train", "20", "Fixed"), ("0210", "12/06/2027", "Computer, Tablet", "70", "Fixed"),
        ("0209", "12/06/2027", "Toys, Train", "20", "Fixed"), ("0211", "19/06/2027", "Kitchen, Blender", "35", "Fixed"), ("0212", "19/06/2027", "Toys, Doll", "10", "Fixed"), ("0213", "26/06/2027", "Clothes, Coat", "20", "Not fixed"),
        ("0214", "26/06/2027", "Comp, Laptop", "60", "Fixed")]
HILL_RAW = [[j, dt, kind, "", m, res, "Hill"] for j, dt, kind, m, res in HILL]
HAR_ROWS = [ln.split(";")[:7] for ln in HARBOUR[1:]]
HILL_ROWS = [[j, dt, kind.split(", ")[0].replace("Comp", "Computer") if kind.startswith("Comp,") else kind.split(", ")[0], kind.split(", ")[1], m, res, "Hill"] for j, dt, kind, m, res in dict.fromkeys(HILL)]
JOBS = HAR_ROWS + HILL_ROWS      # the 16 jobs in one list, rows 2 to 17
JOB_W = {"A": 56, "B": 92, "C": 92, "D": 78, "E": 80, "F": 80, "G": 76, "H": 108}
WEIGHTS = table(["Weight (kg)", "Kind"], [["3", "Kitchen"], ["5", "Computer"], ["1", "Clothes"], ["2", "Toys"]])
KG = {"Kitchen": 3, "Computer": 5, "Clothes": 1, "Toys": 2}
WEIGHT_FX = '=IFERROR(INDEX(Weights!$A$2:$A$5,MATCH(C{r},Weights!$B$2:$B$5,0)),"No weight")'
KG_FX, SHARE_FX = '=SUMIFS(H2:H17,F2:F17,"Fixed")', '=COUNTIF(F2:F17,"Fixed")/COUNTA(F2:F17)'
KINDS_HEAD, KINDS = ["Kind", "Jobs", "Average minutes"], [["Clothes", "4", "20"], ["Computer", "4", "60"], ["Garden", "1", "40"], ["Kitchen", "4", "35"], ["Toys", "3", "20"]]
for _k, _n, _m in KINDS:   # the given table must agree with the 16 jobs
    _mins = [int(r[4]) for r in JOBS if r[2] == _k]
    assert (len(_mins), sum(_mins) / len(_mins)) == (int(_n), int(_m)), _k
THIRD = {"A1": "A third cafe", "A3": "Jobs a month", "B3": "64", "A4": "Donation per job ($)", "B4": "4", "A5": "Parts per job ($)", "B5": "1.5", "A6": "Rent ($)", "B6": "180",
         "A9": "Donations ($)", "B9": "=B3*B4", "A10": "Parts ($)", "B10": "=B3*B5", "A11": "Rent ($)", "B11": "=B6", "A12": "Money left ($)", "B12": "=B9-B10-B11",
         "A15": "Money left ($)", "A16": "Jobs", "B16": "4", "C16": "5", "D16": "6", "A17": "60", "A18": "80", "A19": "100", "A21": "Why could it be wrong?"}
THIRD_FX = {f"{c}{r}": f"=$A{r}*({c}$16-$B$5)-$B$6" for r in (17, 18, 19) for c in "BCD"}
THIRD_ANS = [[-30, 30, 90], [20, 100, 180], [70, 170, 270]]
REASONS = ["The number of jobs is a guess", "The rent has its own cell", "The formulas use references", "The table has nine results"]   # the first one is right


def jobs(rows):
    """A list of jobs with headings. The job numbers are text, so they keep their zeros."""
    return table(JOB_HEAD, [["'" + r[0], *r[1:]] for r in rows])


def typed(rows):
    """The rows as the checks want them: job numbers as text, dates as serial numbers, minutes as numbers."""
    return [[r[0], d(r[1]), r[2], r[3], int(r[4]), r[5], r[6]] for r in rows]


def lessons():
    out = []

    # ---------- Lesson 1: building a model ----------
    face = {"A1": "Face painting table", "A3": "Customers", "B3": "40", "A4": "Price for each face ($)", "B4": "3", "A5": "Paint for each face ($)", "B5": "0.5", "A6": "Table rent ($)", "B6": "25"}
    facef = face | {"A8": "Income ($)", "B8": "=B3*B4", "A9": "Variable costs ($)", "B9": "=B3*B5", "A10": "Fixed costs ($)", "B10": "=B6", "A11": "Profit ($)", "B11": "=B8-B9-B10"}
    out.append({
        "id": "building-a-model", "title": "Building a Model",
        "summary": "Turn a plan into a model with clear inputs, two kinds of cost and a profit that updates by itself.",
        "steps": [
            {"type": "learn", "title": "Start with what you know",
             "html": "<p>Lin wants to paint faces at a summer fair. Will she make money? A <strong>model</strong> can tell her before she spends anything.</p><p>First she lists her <strong>inputs</strong>. She knows the rent. But she can only guess how many people will come.</p><!--term-->"
                     "<ol><li>Click <strong>B3</strong>, type <strong>60</strong> and press <kbd>Enter</kbd>.</li><li>Look at column C. It tells you which numbers are sure.</li></ol>",
             "terms": [term("Assumption")],
             "sheet": model(face | {"C3": "A guess", "C4": "I choose", "C5": "Shop price", "C6": "Fair price"}, ["B3"], ["B3"], cols=3, w={"A": 170, "B": 46, "C": 88}),
             "excel": NOTE_BOX,
             "after": "<p>Nothing else changed, because the model has no formulas yet. They come next.</p>",
             "remember": rem(1, 3)},
            {"type": "quiz", "ask": "A caf\u00e9 plans a new menu. Which number is an assumption?",
             "options": ["How many people will buy soup each day", "The rent in the signed contract", "The number of tables in the room", "The price printed on the menu"], "answer": 0,
             "explain": "Nobody can know how many people will buy soup. The caf\u00e9 can only make a sensible guess."},
            {"type": "learn", "title": "Two kinds of cost",
             "html": "<p>Lin pays for the table once. She pays for paint <strong>every time</strong> she paints a face.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Type <strong>80</strong> in <strong>B3</strong>. Which cost changes? Which one stays the same?</li><li>Type <strong>8</strong> in <strong>B3</strong>. What happens to the profit?</li></ol>",
             "terms": [term("Fixed cost"), term("Variable cost"), term("Profit")],
             "image": img("income-costs-profit", "Income of 120 dollars is a long green bar. Under it, the same length is split into variable costs of 20 dollars, fixed costs of 25 dollars and a profit of 75 dollars"),
             "sheet": model(facef, ["B3"], ["B3", "B4", "B5", "B6"], bold=["A1", "A11", "B11"]),
             "after": "<p>With 80 customers, the variable costs double to 40, but the fixed costs stay at 25. With only 8 customers, Lin <strong>loses</strong> 5 dollars, so the profit is <strong>-5</strong>.</p>",
             "cheat": [{"code": "=B3*B5", "say": "Variable costs: number sold \u00d7 cost of each one"}, {"code": "=B8-B9-B10", "say": "Profit: income minus all the costs"}],
             "remember": rem(4)},
            {"type": "quiz", "title": "Predict the result", "ask": "A baker sells 50 pies for $6 each. Each pie costs $2 to make. The oven rent is $80. What is the profit?",
             "options": ["$120", "$200", "$300", "$220"], "answer": 0, "explain": "Income is 50 \u00d7 6 = 300. Variable costs are 50 \u00d7 2 = 100. Fixed costs are 80. 300 \u2212 100 \u2212 80 = 120."},
            {"type": "learn", "title": "Keep the numbers out of the formulas",
             "html": "<p>This model looks right, but it has a hidden problem.</p><!--term--><ol><li>Change the price in <strong>B4</strong> to <strong>5</strong>. The income should go up. Does it?</li><li>Click <strong>B8</strong> and look at the formula bar.</li><li>Change B8 to <strong>=B3*B4</strong>. Now try another price.</li></ol>",
             "terms": [term("Hard-coded number")],
             "sheet": model(facef | {"B8": "=B3*3"}, ["B4", "B8"], ["B3", "B4", "B5", "B6", "B8"], bold=["A1", "A11", "B11"]),
             "excel": EXAM_HARD,
             "after": "<p>The 3 was typed inside the formula, so the new price in B4 did nothing. With <strong>=B3*B4</strong>, the income always uses the price that you see.</p>",
             "remember": rem(2)},
            {"type": "fill", "ask": "B3 holds the number of guests, B4 the price of a ticket, B5 the food for each guest and B6 the hall rent. Complete the formula for the profit.",
             "code": ["=[[B3]]*[[B4]]-B3*[[B5]]-[[B6]]"], "extra": ["B7", "100"],
             "explain": "Income is guests \u00d7 price. Then take away the food for every guest and the rent, which you pay only once."},
            {"type": "code", "title": "Your turn: a dog walking service",
             "html": "<p>Sam walks dogs in the school holidays. Finish the model.</p><ol><li><strong>B8</strong>: income.</li><li><strong>B9</strong>: variable costs.</li><li><strong>B10</strong>: fixed costs.</li><li><strong>B11</strong>: profit.</li></ol><p>Use cell references only. Do not type numbers in the formulas.</p>",
             "sheet": model({"A1": "Dog walking", "A3": "Walks", "B3": "30", "A4": "Price for each walk ($)", "B4": "8", "A5": "Treats for each ($)", "B5": "0.75", "A6": "Leads and bags ($)", "B6": "40", "A8": "Income ($)", "A9": "Variable costs ($)", "A10": "Fixed costs ($)", "A11": "Profit ($)"},
                            ["B8", "B9", "B10", "B11"], [], bold=["A1", "A11"], adv=["f4"]),
             "hint": "Income is walks \u00d7 price. Treats are the variable cost, because every walk needs them. Leads and bags are bought once.",
             "checks": [uses("B8", "B3", "B4"), v("B8", 240), uses("B9", "B3", "B5"), v("B9", 22.5), uses("B10", "B6"), v("B10", 40), uses("B11", "B8", "B9", "B10"), v("B11", 177.5)],
             "solution": ["B8: =B3*B4", "B9: =B3*B5", "B10: =B6", "B11: =B8-B9-B10"]},
            {"type": "code", "title": "Find the mistake: a hidden number",
             "html": "<p>The car wash changed its soap to one that costs <strong>$1.20</strong> for each car, but the profit did not change.</p><ol><li>Find the formula with a hard-coded number and fix it.</li><li>The profit should be <strong>174</strong>.</li></ol>",
             "sheet": model({"A1": "Car wash", "A3": "Cars", "B3": "45", "A4": "Price for each car ($)", "B4": "7", "A5": "Soap for each car ($)", "B5": "1.2", "A6": "Water and hoses ($)", "B6": "87", "A8": "Income ($)", "B8": "=B3*B4", "A9": "Variable costs ($)", "B9": "=B3*0.8", "A10": "Fixed costs ($)", "B10": "=B6", "A11": "Profit ($)", "B11": "=B8-B9-B10"},
                            ["B8", "B9", "B10", "B11"], ["B8", "B9", "B10", "B11"], bold=["A1", "A11", "B11"], adv=["f4"]),
             "hint": "Click each formula and look for a typed number. The soap price is in B5.",
             "checks": [uses("B9", "B3", "B5"), v("B9", 54), uses("B11", "B8", "B9", "B10"), v("B11", 174)],
             "solution": ["B9: =B3*B5"]},
        ]})

    # ---------- Lesson 2: scenarios ----------
    van = cols_({"A": ["Noodle van", "", "Input", "Customers", "Spends ($)", "Food each ($)", "Pitch fee ($)", "Profit ($)"], "B": ["", "", "Rainy", "80", "5", "2", "360", "=B4*(B5-B6)-B7"],
                 "C": ["", "", "Cloudy", "200", "5", "2", "360", "=C4*(C5-C6)-C7"], "D": ["", "", "Sunny", "320", "5", "2", "360", "=D4*(D5-D6)-D7"]})
    vanw = {"A": 118, "B": 62, "C": 66, "D": 60}
    pick = cols_({"A": ["Scenario", "Customers", "Profit ($)", "", "Input", "Customers"], "B": ["Rainy", "=INDEX($B$6:$D$6,MATCH($B$1,$B$5:$D$5,0))", "=B2*(5-2)-360", "", "Rainy", "80"], "C": ["", "", "", "", "Cloudy", "200"], "D": ["", "", "", "", "Sunny", "320"]})
    pick |= {"A7": "Spends ($)", "B7": "5", "C7": "5", "D7": "6", "A8": "Food each ($)", "B8": "2", "A9": "Pitch fee ($)", "B9": "360"}
    pick = {k: x for k, x in pick.items() if k not in ("A3", "B3")} | {"A3": "Spends ($)", "B3": "=INDEX($B$7:$D$7,MATCH($B$1,$B$5:$D$5,0))", "A4": "Profit ($)", "B4": "=B2*(B3-$B$8)-$B$9", "C8": "2", "D8": "2", "C9": "360", "D9": "360"}
    wtab = cols_({"A": ["Quiz night", "Food each ($)", "Hall rent ($)", "", "Profit ($)", "Guests", "40", "60", "80"], "B": ["", "1", "120", "", "", "4", "=$A7*(B$6-$B$2)-$B$3", "=$A8*(B$6-$B$2)-$B$3", "=$A9*(B$6-$B$2)-$B$3"],
                  "C": ["", "", "", "", "", "5", "=$A7*(C$6-$B$2)-$B$3", "=$A8*(C$6-$B$2)-$B$3", "=$A9*(C$6-$B$2)-$B$3"], "D": ["", "", "", "", "", "6", "=$A7*(D$6-$B$2)-$B$3", "=$A8*(D$6-$B$2)-$B$3", "=$A9*(D$6-$B$2)-$B$3"]})
    LIST = lambda src: [{"range": "B1", "type": "list", "source": src}]  # noqa: E731
    out.append({
        "id": "scenarios", "title": "Scenarios",
        "summary": "Compare a bad day, a normal day and a great day, then switch between them with one click.",
        "steps": [
            {"type": "learn", "title": "What if it rains?",
             "html": "<p>A noodle van goes to a festival. The number of customers depends on the weather, so one answer is not enough. The owner makes one column for each kind of day.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Compare the three profits in row 8.</li><li>Change the customers on a rainy day in <strong>B4</strong> to <strong>120</strong>.</li></ol>",
             "terms": [term("Scenario"), term("Worst case"), term("Best case")],
             "image": img("three-scenarios", "Three cards for the noodle van. Rainy, the worst case: 80 customers and a loss of 120 dollars. Cloudy, the most likely case: 200 customers and a profit of 240 dollars. Sunny, the best case: 320 customers and a profit of 600 dollars"),
             "sheet": sheet(van, 4, 8, widths=vanw, bold=["A1", "A3", "B3", "C3", "D3", "A8", "B8", "C8", "D8"], open=["B4", "C4", "D4"], target=["B4"]),
             "excel": SCEN_BOX,
             "after": "<p>With 120 customers on a rainy day, the profit is <strong>0</strong>. The formula in B8 did not change. Only the input did.</p>",
             "remember": rem(5, 6)},
            {"type": "quiz", "ask": "What is different in the best case and the worst case of the same model?",
             "options": ["The input values", "The formulas", "The labels", "The number of sheets"], "answer": 0, "explain": "Each scenario puts other numbers into the same formulas. That is why you can compare the results."},
            {"type": "learn", "title": "Pick a scenario from a list",
             "html": "<p>Now the model shows only one scenario. A list in <strong>B1</strong> decides which one.</p><!--term-->"
                     "<ol><li>Click <strong>B1</strong> and choose <strong>Sunny</strong> from the list.</li><li>Click <strong>B2</strong> and read the formula. MATCH finds the column, and INDEX brings back the number.</li><li>Choose <strong>Cloudy</strong>.</li></ol>",
             "terms": [term("Scenario picker")],
             "image": img("scenario-picker", "The word Sunny is chosen in a drop-down list. In the table under it, the Sunny column is coloured. An arrow takes its number, 320 customers, into the model"),
             "sheet": sheet(pick, 4, 9, widths=vanw, bold=["A1", "B1", "A4", "B4", "A5", "B5", "C5", "D5"], open=["B1"], target=["B1"], dv=LIST("Rainy, Cloudy, Sunny")),
             "after": "<p>On a sunny day people buy a drink too, so each one spends 6. One choice in B1 changes <strong>both</strong> inputs, and the profit is 920.</p>",
             "cheat": [{"code": "=INDEX($B$6:$D$6,MATCH($B$1,$B$5:$D$5,0))", "say": "Take the number from the column of the chosen scenario"}],
             "remember": rem(7)},
            {"type": "quiz", "title": "Predict the result", "ask": "The list has the word Sunny, but someone changed the heading in the table to \u201cHot\u201d. You choose Sunny. What do the formulas show?",
             "options": ["#N/A", "0", "The Rainy numbers", "The last scenario"], "answer": 0, "explain": "MATCH looks for Sunny in the headings and cannot find it. #N/A means \u201cnot available\u201d."},
            {"type": "learn", "title": "Two inputs at the same time",
             "html": "<p>A school plans a quiz night. The price <strong>and</strong> the number of guests can change. One grid shows all nine results.</p><!--term-->"
                     "<ol><li>Click <strong>B7</strong>, then <strong>D9</strong>. Compare the two formulas.</li><li>Change the hall rent in <strong>B3</strong> to <strong>200</strong>. Every cell in the grid changes.</li></ol>",
             "terms": [term("What-if table")],
             "sheet": sheet(wtab, 4, 9, widths={"A": 120, "B": 62, "C": 62, "D": 62}, bold=["A1", "A5", "A6", "B6", "C6", "D6"], open=["B2", "B3", "B6", "C6", "D6", "A7", "A8", "A9"], target=["B3"]),
             "excel": TABLE_BOX,
             "after": "<p>With a rent of 200, a price of 4 needs more than 60 guests, because 60 guests give a loss of 20. The grid shows this at once.</p>",
             "cheat": [{"code": "=$A7*(B$6-$B$2)-$B$3", "say": "One formula for the whole grid"}],
             "remember": rem(8)},
            {"type": "fill", "ask": "The numbers of guests are in A9:A11 and the prices are in B8:D8. The rent is in B2. Complete the formula in B9, so that you can copy it to the whole grid.",
             "code": ["=[[$A9]]*[[B$8]]-[[$B$2]]"], "extra": ["A$9", "$B8", "B2"],
             "explain": "Guests are in column A, so lock the A. Prices are in row 8, so lock the 8. The rent is one cell, so lock both parts."},
            {"type": "code", "title": "Your turn: the kite shop",
             "html": "<p>A kite shop sells more on windy days. Make the scenario picker work.</p><ol><li>In <strong>B2</strong>, show the number of <strong>kites</strong> for the scenario in B1. Use INDEX and MATCH.</li><li>In <strong>B3</strong>, do the same for the <strong>price</strong>.</li><li>In <strong>B4</strong>, work out the income.</li><li>Choose <strong>Windy</strong> in <strong>B1</strong>.</li></ol>",
             "sheet": sheet(cols_({"A": ["Scenario", "Kites", "Price ($)", "Income ($)", "", "Input", "Kites", "Price ($)"], "B": ["Calm", "", "", "", "", "Calm", "15", "12"], "C": ["", "", "", "", "", "Breezy", "40", "14"], "D": ["", "", "", "", "", "Windy", "70", "15"]}), 4, 8,
                            widths={"A": 90, "B": 74, "C": 72, "D": 70}, bold=["A1", "A6", "B6", "C6", "D6"], open=["B1"], target=["B1", "B2", "B3", "B4"], dv=LIST("Calm, Breezy, Windy"), fill=True, adv=["f4"]),
             "hint": "The headings are in $B$6:$D$6. INDEX takes the row with the numbers: $B$7:$D$7 for the kites and $B$8:$D$8 for the price.",
             "checks": [chk("uses_function", "B2", "B2 uses INDEX and MATCH", "B2 should use INDEX with MATCH. It shows {got}.", name="INDEX"), chk("uses_function", "B2", "B2 uses MATCH to find the column", "B2 should use MATCH. It shows {got}.", name="MATCH"),
                        chk("uses_function", "B3", "B3 uses INDEX", "B3 should use INDEX with MATCH. It shows {got}.", name="INDEX"), word("B1", "Windy"), v("B2", 70), v("B3", 15), uses("B4", "B2", "B3"), v("B4", 1050)],
             "solution": ["B2: =INDEX($B$7:$D$7,MATCH($B$1,$B$6:$D$6,0))", "B3: =INDEX($B$8:$D$8,MATCH($B$1,$B$6:$D$6,0))", "B4: =B2*B3", "B1: Windy"]},
            {"type": "code", "title": "Your turn: a what-if table",
             "html": "<p>Mia makes bracelets. Each one costs her <strong>$2</strong>, and the market table costs <strong>$30</strong>. In <strong>B7:D9</strong>, show the profit for every number of bracelets and every price.</p><p>Type one formula in <strong>B7</strong>. Then copy it across and down.</p>",
             "sheet": sheet(cols_({"A": ["Bracelets", "Cost each ($)", "Market table ($)", "", "Profit ($)", "Number sold", "10", "20", "30"], "B": ["", "2", "30", "", "", "5", "", "", ""], "C": ["", "", "", "", "", "6", "", "", ""], "D": ["", "", "", "", "", "8", "", "", ""]}), 4, 9,
                            widths={"A": 120, "B": 62, "C": 62, "D": 62}, bold=["A1", "A5", "A6", "B6", "C6", "D6"], target=[f"{c}{r}" for r in (7, 8, 9) for c in "BCD"], fill=True, adv=["f4"]),
             "hint": "Profit is number sold \u00d7 (price \u2212 cost) \u2212 market table. The number is in column A, and the price is in row 6.",
             "checks": [uses("B7", "$A7", "B$6"), uses("B7", "$B$2", "$B$3"), grid("B7:D9", [[0, 10, 30], [30, 50, 90], [60, 90, 150]])],
             "solution": [f"{c}{r}: =$A{r}*({c}$6-$B$2)-$B$3" for r in (7, 8, 9) for c in "BCD"]},
            {"type": "code", "title": "Find the mistake: #N/A",
             "html": "<p>The picker works for Quiet and Normal, but <strong>Busy</strong> gives <strong>#N/A</strong>. The formulas are right. Find the cell with the mistake and fix it. The visitors should be <strong>300</strong>.</p>",
             "sheet": sheet(cols_({"A": ["Scenario", "Visitors", "", "Input", "Visitors"], "B": ["Busy", "=INDEX($B$5:$D$5,MATCH($B$1,$B$4:$D$4,0))", "", "Quiet", "60"], "C": ["", "", "", "Normal", "150"], "D": ["", "", "", "Buzy", "300"]}), 4, 6,
                            widths={"A": 80, "B": 76, "C": 76, "D": 74}, bold=["A1", "A4", "B4", "C4", "D4"], open=["B1", "B4", "C4", "D4"], target=["B4", "C4", "D4"], dv=LIST("Quiet, Normal, Busy")),
             "hint": "Compare the words in the list with the headings in row 4, letter by letter.",
             "checks": [word("D4", "Busy"), word("B1", "Busy"), v("B2", 300)],
             "solution": ["D4: Busy"]},
        ]})

    # ---------- Lesson 3: Goal Seek ----------
    craft = {"A1": "Clay workshop", "A3": "Places", "B3": "12", "A4": "Price for each place ($)", "B4": "15", "A5": "Clay for each place ($)", "B5": "5", "A6": "Room ($)", "B6": "90", "A8": "Total costs ($)", "B8": "=B3*B5+B6", "A9": "Profit ($)", "B9": "=B3*B4-B8"}
    soap = {"A1": "Handmade soap", "A3": "Bars sold", "B3": "50", "A4": "Price for each bar ($)", "B4": "8", "A5": "Cost of each bar ($)", "B5": "3", "A6": "Market table ($)", "B6": "140", "A8": "Total costs ($)", "B8": "=B3*B5+B6", "A9": "Profit ($)", "B9": "=B3*B4-B8"}
    GSW = {"A": 176}
    out.append({
        "id": "goal-seek", "title": "Goal Seek",
        "summary": "Start with the answer you want, and let Excel find the input that gives it.",
        "steps": [
            {"type": "learn", "title": "Work backwards",
             "html": "<p>A clay workshop has 12 places. At a price of $15, the profit is only $30. Which price gives a profit of <strong>$150</strong>? You could try many prices. Or you can ask Excel.</p><!--term--><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>B9</strong>, the profit. Then click <strong>Goal Seek\u2026</strong> above the sheet.</li><li>Set cell: <strong>B9</strong>. To value: <strong>150</strong>. By changing cell: <strong>B4</strong>.</li><li>Click <strong>OK</strong>. Read the answer, then click <strong>OK</strong> again.</li></ol>",
             "terms": [term("Goal Seek"), term("Set cell"), term("To value"), term("By changing cell")],
             "image": img("goal-seek-three-boxes", "The three boxes of Goal Seek. Set cell, B9: which result? To value, 150: how much do I want? By changing cell, B4: which input may change?"),
             "sheet": model(craft, ["B4"], ["B3", "B4", "B5", "B6"], w=GSW, bold=["A1", "A9", "B9"], adv=["goalseek"]),
             "excel": GOAL_BOX,
             "after": "<p>The price must be <strong>$25</strong>. Check it: 12 \u00d7 25 = 300, and 300 \u2212 150 of costs leaves 150.</p>",
             "cheat": [{"code": "Data > What-If Analysis > Goal Seek", "say": "Find the input for the result you want"}],
             "remember": rem(9, 10)},
            {"type": "quiz", "ask": "B3 holds the number of cakes, B4 the price and B7 the formula for the profit. You want to know how many cakes give a profit of $200. What do you type?",
             "options": ["Set cell B7, To value 200, By changing cell B3", "Set cell B3, To value 200, By changing cell B7", "Set cell B7, To value 200, By changing cell B4", "Set cell B4, To value 200, By changing cell B3"], "answer": 0,
             "explain": "The profit in B7 is the result you want. The number of cakes in B3 is the input that may change."},
            {"type": "learn", "title": "When do you stop losing money?",
             "html": "<p>Ana sells soap at a market. She wants to know the smallest number of bars that covers her costs.</p><!--term-->"
                     "<ol><li>Click <strong>B9</strong> and open <strong>Goal Seek\u2026</strong>.</li><li>To value: <strong>0</strong>. By changing cell: <strong>B3</strong>. Click <strong>OK</strong> twice.</li><li>Now change the market table in <strong>B6</strong> to <strong>150</strong>. The answer is old now, so the profit is not 0.</li><li>Run Goal Seek again. Then change the price in <strong>B4</strong> to <strong>9</strong> and run it one more time.</li></ol>",
             "terms": [term("Break-even point")],
             "image": img("break-even-lines", "Two lines on a chart of soap bars and dollars. The costs start at 140 dollars and rise slowly. The income starts at 0 and rises faster. They cross at 28 bars, the break-even point"),
             "sheet": model(soap, ["B3"], ["B3", "B4", "B5", "B6"], w=GSW, bold=["A1", "A9", "B9"], adv=["goalseek"]),
             "excel": NEAR_BOX,
             "after": "<p>The answers are 28 bars, then 30, then <strong>25</strong>. Goal Seek typed each number in B3. It did not write a formula there, so you must run it again after every change.</p>",
             "remember": rem(11, 12)},
            {"type": "quiz", "title": "Predict the result", "ask": "A show has a break-even point of 61.2 tickets. How many tickets must it sell to cover its costs?",
             "options": ["62", "61", "61.2", "60"], "answer": 0, "explain": "With 61 tickets there is still a small loss. The first whole number that covers all the costs is 62."},
            {"type": "fill", "ask": "A gym wants to know the monthly fee (B4) that leaves $500 after all its costs. The money left is worked out in B10. Fill in the boxes.",
             "code": ["Set cell: [[B10]]", "To value: [[500]]", "By changing cell: [[B4]]"], "extra": ["=B10", "0"],
             "explain": "B10 holds the formula, 500 is the target, and the fee in B4 is the input that may change.", "remember": rem(13)},
            {"type": "code", "title": "Your turn: the swimming club",
             "html": "<p>A swimming club has 50 members. It wants <strong>$250</strong> left each month to save for new goggles. Use <strong>Goal Seek</strong> to find the monthly fee.</p>",
             "sheet": model({"A1": "Swimming club", "A3": "Members", "B3": "50", "A4": "Monthly fee ($)", "B4": "20", "A5": "Pool hire ($)", "B5": "900", "A6": "Coach ($)", "B6": "350", "A8": "Money in ($)", "B8": "=B3*B4", "A9": "Money left ($)", "B9": "=B8-B5-B6"}, ["B4"], ["B4"], bold=["A1", "A9", "B9"], adv=["goalseek"]),
             "excel": EXAM_GOAL,
             "hint": "The result you want is the money left, in B9. The fee is in B4.",
             "checks": [fix(goal("B9", 250, "B4")), v("B4", 30, "B4 holds the fee that you need")],
             "solution": ["Goal Seek: B9 to 250 by changing B4"]},
            {"type": "code", "title": "Your turn: how many badges?",
             "html": "<p>A club bought a badge machine for $75. It sells each badge for $2.50.</p><ol><li>Use <strong>Goal Seek</strong> to find how many badges it must sell to <strong>break even</strong>.</li><li>You cannot sell part of a badge. Type the smallest <strong>whole number</strong> that covers all the costs in <strong>B11</strong>.</li></ol>",
             "sheet": model({"A1": "Badges", "A3": "Badges sold", "B3": "20", "A4": "Price for each badge ($)", "B4": "2.5", "A5": "Metal for each ($)", "B5": "0.9", "A6": "Badge machine ($)", "B6": "75", "A8": "Total costs ($)", "B8": "=B3*B5+B6", "A9": "Profit ($)", "B9": "=B3*B4-B8", "A11": "Badges to sell"}, ["B3", "B11"], ["B3"], w=GSW, bold=["A1", "A9", "B9", "A11"], adv=["goalseek"]),
             "hint": "Break even means a profit of 0. Then round the answer in B3 up, not down.",
             "checks": [fix(goal("B9", 0, "B3")), v("B11", 47, "B11 holds the smallest whole number that covers the costs")],
             "solution": ["Goal Seek: B9 to 0 by changing B3", "B11: 47"]},
            {"type": "code", "title": "Find the mistake: Goal Seek says no",
             "html": "<p>Try Goal Seek on the profit in <strong>B9</strong>. It does not work, because someone typed a number there.</p><ol><li>Put the right <strong>formula</strong> in <strong>B9</strong>: money in minus total costs.</li><li>Use <strong>Goal Seek</strong> to find the price for a profit of <strong>$100</strong>.</li></ol>",
             "sheet": model({"A1": "Photo prints", "A3": "Prints", "B3": "80", "A4": "Price for each print ($)", "B4": "2", "A5": "Paper for each ($)", "B5": "0.5", "A6": "Frame for the stand ($)", "B6": "60", "A8": "Total costs ($)", "B8": "=B3*B5+B6", "A9": "Profit ($)", "B9": "60"}, ["B4", "B9"], ["B4", "B9"], w={"A": 184}, bold=["A1", "A9", "B9"], adv=["goalseek"]),
             "hint": "Money in is B3*B4, and the total costs are in B8. After that, the By changing cell is B4.",
             "checks": [uses("B9", "B3", "B4", "B8"), fix(goal("B9", 100, "B4")), v("B4", 2.5, "B4 holds the price that you need")],
             "solution": ["B9: =B3*B4-B8", "Goal Seek: B9 to 100 by changing B4"]},
        ]})

    # ---------- Lesson 4: testing a model ----------
    parcel = {"A1": "Parcel prices", "A3": "Parcels", "B3": "5", "A4": "Price for each ($)", "B4": "4", "A5": "Discount for 20 or more", "B5": "10%", "A7": "Full price ($)", "B7": "=B3*B4", "A8": "Discount ($)", "B8": "=IF(B3>20,B7*B5,0)", "A9": "To pay ($)", "B9": "=B7-B8"}
    PW = {"A": 180}
    park = {"A1": "Each hour ($)", "B1": "3", "A2": "Limit ($)", "B2": "20", "A5": "Hours", "B5": "Expected", "C5": "Actual", "D5": "Result", "A6": "2", "A7": "7", "A8": "10"}
    bad = {f"C{r}": f"=IF(A{r}*$B$1>25,$B$2,A{r}*$B$1)" for r in (6, 7, 8)}
    PKW = {"A": 104, "B": 82, "C": 62, "D": 60}
    out.append({
        "id": "testing-a-model", "title": "Testing a Model",
        "summary": "Check that a model gives the right answers, find a mistake that Excel cannot see, and know what a model cannot tell you.",
        "steps": [
            {"type": "learn", "title": "Is the answer right?",
             "html": "<p>A shop sends parcels for $4 each. If you send <strong>20 or more</strong>, you get a 10% discount. Before anyone uses the model, the shop tests it.</p><!--term--><!--term-->"
                     "<ol><li>How much should <strong>10</strong> parcels cost? Work it out on paper first.</li><li>Type <strong>10</strong> in <strong>B3</strong>.</li><li>Compare your answer with <strong>B9</strong>.</li></ol>",
             "terms": [term("Expected result"), term("Actual result")],
             "image": img("test-a-model", "The steps of a test. 1: choose the data, 10 parcels. 2: work out the expected result, 40. 3: run the model and read the actual result, 40. 4: compare them. They are the same, so the test passes"),
             "sheet": model(parcel, ["B3"], ["B3"], w=PW, bold=["A1", "A9", "B9"]),
             "excel": EXAM_TEST,
             "after": "<p>10 \u00d7 4 = <strong>40</strong>, and the model shows 40 too. This test passes. But one test is not enough.</p>",
             "remember": rem(14)},
            {"type": "quiz", "ask": "Why do you work out the expected result before you look at the model?",
             "options": ["You will not just agree with the model\u2019s answer", "The model works faster", "Excel needs it for the formula", "It makes the sheet smaller"], "answer": 0, "explain": "If you see the model\u2019s answer first, it is easy to believe it. Your own answer is a fair check."},
            {"type": "learn", "title": "A mistake with no error message",
             "html": "<p>Now test the number where the discount starts.</p><!--term-->"
                     "<ol><li>Work it out: 20 parcels cost 80. Take off 10%, and you pay <strong>72</strong>.</li><li>Type <strong>20</strong> in <strong>B3</strong>. What does B9 show?</li><li>Click <strong>B8</strong>. Change <strong>&gt;</strong> to <strong>&gt;=</strong> and look again.</li></ol>",
             "terms": [term("Logic error")],
             "sheet": model(parcel, ["B3", "B8"], ["B3", "B8"], w=PW, bold=["A1", "A9", "B9"]),
             "after": "<p>The model showed 80, not 72, because <strong>B3&gt;20</strong> means \u201c21 or more\u201d. Excel showed no message, because the formula was allowed. Only the test found it.</p>",
             "remember": rem(16, 17)},
            {"type": "quiz", "ask": "Visitors under 12 pay a child price. Which ages are the best ones to test?",
             "options": ["11 and 12", "5 and 6", "30 and 40", "12 and 60"], "answer": 0, "explain": "The price changes between 11 and 12. Mistakes with &lt; and &lt;= hide exactly there.".replace("&lt;", "<")},
            {"type": "learn", "title": "What a model cannot tell you",
             "html": "<p>Even a model with no mistakes can be wrong about real life.</p><!--term-->"
                     "<ul><li>It uses assumptions, and they can be wrong.</li><li>It leaves things out. The clay workshop model does not know that a higher price may bring fewer people.</li><li>It can get old. Prices change.</li></ul>"
                     "<p>Try it: raise the price in <strong>B4</strong> to <strong>100</strong>. The model says the profit is great. Would 12 people really pay that?</p>",
             "terms": [term("Simplified")],
             "sheet": model(craft, ["B4"], ["B3", "B4"], w=GSW, bold=["A1", "A9", "B9"]),
             "after": "<p>The model shows a profit of <strong>1050</strong>, because the 12 places stay full whatever the price is. In real life, change the number of people too, and ask if it makes sense.</p>",
             "remember": rem(15, 18)},
            {"type": "fill", "ask": "Complete the sentences about testing.",
             "code": ["You work out the [[expected]] result.", "The model gives the [[actual]] result.", "A [[logic]] error shows no message."], "extra": ["syntax", "random"],
             "explain": "Compare the expected and the actual result. If they are different, look for a logic error."},
            {"type": "code", "title": "Your turn: test the car park",
             "html": "<p>A car park costs <strong>$3 an hour</strong>, but you never pay more than the limit of <strong>$20</strong> a day. The model\u2019s answers are in column C.</p><ol><li>In <strong>B6:B8</strong>, type the <strong>expected</strong> result for each number of hours. Work it out yourself.</li><li>In <strong>D6:D8</strong>, use a formula that shows <strong>Pass</strong> if B and C are the same, or <strong>Fail</strong>.</li></ol>",
             "sheet": sheet(park | bad, 4, 8, widths=PKW, bold=["A5", "B5", "C5", "D5"], target=["B6", "B7", "B8", "D6", "D7", "D8"], fill=True, adv=["f4"]),
             "hint": "7 hours \u00d7 3 is 21, but nobody pays more than 20. The formula in D6 starts with =IF(B6=C6,",
             "checks": [v("B6", 6, "B6 holds the right expected result"), v("B7", 20, "B7 holds the right expected result"), v("B8", 20, "B8 holds the right expected result"), chk("uses_function", "D6", "D6 uses IF", "D6 should use IF. It shows {got}.", name="IF"),
                        fix(chk("values", "D6:D8", "D6:D8 holds formulas that show Pass or Fail", "{got}.", is_=[["Pass"], ["Fail"], ["Pass"]], formula=True))],
             "solution": ["B6: 6", "B7: 20", "B8: 20"] + [f'D{r}: =IF(B{r}=C{r},"Pass","Fail")' for r in (6, 7, 8)]},
            {"type": "code", "title": "Find the mistake: fix the logic error",
             "html": "<p>The test with <strong>7 hours</strong> fails. The model must never show more than the limit in <strong>B2</strong>.</p><ol><li>Fix the formula in <strong>C6</strong>.</li><li>Copy it down to <strong>C8</strong>. All three tests should pass.</li></ol>",
             "sheet": sheet(park | bad | {"B6": "6", "B7": "20", "B8": "20"} | {f"D{r}": f'=IF(B{r}=C{r},"Pass","Fail")' for r in (6, 7, 8)}, 4, 8, widths=PKW, bold=["A5", "B5", "C5", "D5"], open=["C6", "C7", "C8"], target=["C6", "C7", "C8"], fill=True, adv=["f4"]),
             "hint": "There is a hard-coded number in the formula. Compare with $B$2, not with 25. MIN works too.",
             "checks": [uses("C6", "$B$1", "$B$2"), grid("C6:C8", [[6], [20], [20]]), fix(chk("values", "D6:D8", "All three tests show Pass", "{got}.", is_=[["Pass"], ["Pass"], ["Pass"]]))],
             "solution": [f"C{r}: =MIN(A{r}*$B$1,$B$2)" for r in (6, 7, 8)]},
        ]})

    # ---------- Lesson 5: paper 1 ----------
    b0, b1 = bookings(), bookings(True)
    prices = {"name": "Prices", "tab": "Bookings", "cells": PRICES, "cols": 4, "rows": 7, "bold": ["A1", "A3", "B3", "C3"], "widths": {"A": 118, "B": 76, "C": 76}}
    percent = {f"H{r}": {"nf": "percent"} for r in range(4, 14)}
    out.append({
        "id": "as-style-paper-riverside-theatre", "title": "AS-style Paper: Riverside Open-air Theatre",
        "summary": "Six exam-style tasks about ticket bookings: text, lookups, a summary, a chart, a model and a safe sheet. 30 marks, about 50 minutes.",
        "steps": [
            {"type": "learn", "title": "Before you start",
             "html": "<p>The Riverside Open-air Theatre has three shows: Pirates, Robots and Dragons. You will work on its bookings, and then plan one night. All the data is made up.</p>"
                     "<ul><li>The paper has <strong>6 tasks</strong> and <strong>30 marks</strong>. Plan about <strong>50 minutes</strong>.</li><li>The marks are in brackets. More marks mean more work.</li>"
                     "<li>Each task starts with the earlier tasks already done, so one mistake does not spoil the rest.</li><li>Try each task without the hint first.</li></ul>",
             "excel": EXAM_TIME},
            {"type": "code", "title": "Task 1: the booking sheet (10 marks)",
             "html": "<p>A booking such as <strong>PIRATES-F</strong> holds the name of the show and the zone. Fill in <strong>D4:I13</strong> with formulas.</p>"
                     "<ol><li><strong>Show:</strong> the text before the dash. (2)</li><li><strong>Zone:</strong> the last letter. (1)</li><li><strong>Day:</strong> <strong>Weekend</strong> for Saturday and Sunday, else <strong>Weekday</strong>. (2)</li>"
                     "<li><strong>Price:</strong> a two-way lookup on the <strong>Prices</strong> sheet. (2)</li><li><strong>Discount:</strong> <strong>20%</strong> for 10 or more seats, <strong>10%</strong> for 6 to 9, else <strong>0</strong>. (2)</li><li><strong>Cost:</strong> the cost after the discount. (1)</li></ol>",
             "sheet": sheet(b0, 9, 13, widths=BOOK_W, bold=BOOK_BOLD, target=[f"{c}{r}" for r in range(4, 14) for c in "DEFGHI"], fill=True, adv=["f4"], fmt=percent, other=prices),
             "hint": "You need LEFT with FIND, RIGHT, IF with WEEKDAY, INDEX with two MATCH functions, and IFS. Write row 4 first. Then select D4:I4 and fill down to row 13.",
             "checks": [grid(f"{c}4:{c}13", one(BOOK_ANS[c]), f"{what} ({m} mark{'s' if m > 1 else ''}): {c}4:{c}13 holds the right formulas") for c, what, m in
                        (("D", "Show", 2), ("E", "Zone", 1), ("F", "Day", 2), ("G", "Price", 2), ("H", "Discount", 2), ("I", "Cost", 1))],
             "solution": [x for c, fx in BOOK_FX.items() for x in down(c, fx, 4, 13)]},
            {"type": "code", "title": "Task 2: the summary (6 marks)",
             "html": "<ol><li>In <strong>B17:D19</strong>, show the number of seats for each show (A17:A19) and zone (B16:D16). Use <strong>one formula with mixed references</strong>, and copy it. (3)</li>"
                     "<li>In <strong>D21</strong>, work out the total cost. (1)</li><li>In <strong>D22</strong>, show the largest weekday booking: the most seats in one booking. (1)</li><li>In <strong>D23</strong>, count the weekend bookings with 6 seats or more. (1)</li></ol>",
             "sheet": sheet(b1 | SUMMARY, 9, 23, widths=BOOK_W | {"A": 196}, bold=BOOK_BOLD + ["A15", "A16", "B16", "C16", "D16"], target=list(SUMMARY_FX), fill=True, adv=["f4"], fmt=percent, other=prices),
             "hint": "SUMIFS adds the seats that match two things. Lock the column of $A17 and the row of B$16, and lock both parts of the big ranges. MAXIFS and COUNTIFS do the last two jobs.",
             "checks": [hide(uses("B17", "$A17", "B$16"), "B17 uses mixed references"), grid("B17:D19", SEATS, "B17:D19 shows the seats for each show and zone"), grid("D21", [[551.8]], "D21 shows the total cost"), grid("D22", [[8]], "D22 shows the largest weekday booking"),
                        grid("D23", [[4]], "D23 counts the weekend bookings with 6 seats or more")],
             "solution": [f"{k}: {x}" for k, x in SUMMARY_FX.items()]},
            {"type": "code", "title": "Task 3: the chart (4 marks)",
             "html": "<p>This is the summary from task 2. Make a <strong>comparative column chart</strong> of the seats for each show, with <strong>one series for each zone</strong>. (1)</p>"
                     "<ol><li>Title: <strong>Seats booked by show and zone</strong>. (1)</li><li>Axis titles: <strong>Show</strong> and <strong>Seats</strong>. Show a legend. (1)</li><li>Scale: <strong>0</strong> to <strong>12</strong>, with an interval of <strong>2</strong>. (1)</li></ol>",
             "sheet": chart(table(["Show", *ZONES], [[s, *map(str, row)] for s, row in zip(SHOWS, SEATS)]), 5, 5, {"A": 84, "B": 56, "C": 56, "D": 56}),
             "hint": "Select A1:D4 and click Column. The legend must show the zones F, M and B. If you see the names of the shows there, click Switch Row/Column.",
             "checks": [ec("It is a column chart with one series for each zone", kind="column", series=ZONES, cats=SHOWS), ec("The title is Seats booked by show and zone", title="Seats booked by show and zone"),
                        ec("The axis titles are Show and Seats, and there is a legend", x="Show", y="Seats", legend=True), ec("The scale goes from 0 to 12 in steps of 2", kind="column", scale={"y": [0, 12, 2]})],
             "solution": ["Insert Column chart: A1:D4", "Switch Row/Column", "Give it the title: Seats booked by show and zone", "Horizontal title: Show", "Vertical title: Seats", "Turn the legend on", "Primary scale: 0 to 12, interval 2"]},
            {"type": "code", "title": "Task 4: the model for one night (3 marks)",
             "html": "<p>The inputs for one night are in <strong>B3:B9</strong>. Use formulas with cell references.</p>"
                     "<ol><li><strong>B11</strong> income, and <strong>B12</strong> variable costs. (1)</li><li><strong>B13</strong> fixed costs: the licence, the stage and the pay for all the staff. (1)</li><li><strong>B14</strong> total costs, and <strong>B15</strong> profit. (1)</li></ol>",
             "sheet": model(NIGHT, list(NIGHT_FX), [], w={"A": 176}, bold=["A1", "A15", "B15"], adv=["f4"]),
             "hint": "The pay for all the staff is B8*B9. Profit is the income minus the total costs.",
             "checks": [hide(uses("B11", "B3", "B4"), "B11 uses the right cells"), v("B11", 1980, "B11 shows the right income"), hide(uses("B12", "B3", "B5"), "B12 uses the right cells"), v("B12", 270, "B12 shows the right variable costs"), hide(uses("B13", "B6", "B7", "B8", "B9"), "B13 uses the right cells"), v("B13", 1430, "B13 shows the right fixed costs"), chk("uses_refs", "B14", "B14 is a formula", "B14 should be a formula with cell references."), v("B14", 1700, "B14 shows the right total costs"),
                        chk("uses_refs", "B15", "B15 is a formula", "B15 should be a formula with cell references."), v("B15", 280, "B15 shows the right profit")],
             "solution": [f"{k}: {x}" for k, x in NIGHT_FX.items()]},
            {"type": "code", "title": "Task 5: what if? (4 marks)",
             "html": "<ol><li><strong>Rainy night:</strong> type <strong>120</strong> tickets in <strong>B3</strong>. Read the profit, and type it in <strong>B17</strong>. (1)</li><li><strong>Sunny night:</strong> type <strong>240</strong> tickets in <strong>B3</strong>. Type the profit in <strong>B18</strong>. (1)</li>"
                     "<li>Go back to <strong>180</strong> tickets. Which ticket price gives a profit of <strong>$640</strong>? Use <strong>Goal Seek</strong>. (2)</li></ol>",
             "sheet": model(NIGHT | NIGHT_FX | WHATIF, ["B3", "B4", "B17", "B18"], ["B3", "B4"], w={"A": 176}, bold=["A1", "A15", "B15"], adv=["goalseek"]),
             "hint": "A loss has a minus sign. For Goal Seek, the result that you want is in B15, and the ticket price is in B4.",
             "checks": [v("B17", -290, "B17 holds the profit for the rainy night"), v("B18", 850, "B18 holds the profit for the sunny night"), v("B3", 180, "B3 is back to 180 tickets"), hide(fix(goal("B15", 640, "B4")), "Goal Seek is used to find the price"), v("B4", 13, "B4 holds the price that you need")],
             "solution": ["B17: -290", "B18: 850", "Goal Seek: B15 to 640 by changing B4"]},
            {"type": "code", "title": "Task 6: make it safe (3 marks)",
             "html": "<p>Other people will use this model. The stage has room for 300 guests.</p>"
                     "<ol><li><strong>B3</strong> takes whole numbers from <strong>0</strong> to <strong>300</strong>. Use the <strong>Stop</strong> style, with an input message and an error message. (1)</li><li>Unlock only <strong>B3:B4</strong> and protect the sheet. (1)</li>"
                     "<li>On the <strong>Test plan</strong> sheet, choose the type of data and the result for <strong>300</strong> and <strong>301</strong> tickets. (1)</li></ol>",
             # three columns, because the page shows only as many columns of the second sheet as the first sheet has
             "sheet": model(NIGHT | NIGHT_FX | {"B4": "13"}, ["B3", "B4"], ["B3", "B4"], cols=3, w={"A": 176, "C": 84}, bold=["A1", "A15", "B15"], valid=True, adv=["input", "protect"],
                            other={"name": "Test plan", "tab": "Night", "cells": PLAN, "cols": 3, "rows": 4, "edit": True, "bold": ["A1", "B1", "C1"], "widths": {"A": 96, "B": 100, "C": 84}, "target": ["B2", "C2", "B3", "C3"],
                                   "dv": [{"range": "B2:B3", "type": "list", "source": "Normal, Extreme, Abnormal"}, {"range": "C2:C3", "type": "list", "source": "Accepted, Rejected"}]}),
             "hint": "Do step 1 before you protect the sheet. Extreme data is at the very edge of what the rule allows. Abnormal data breaks the rule.",
             "checks": [fix(chk("validation", "B3", "B3 allows whole numbers from 0 to 300, with the Stop style and an error message", "Not yet: {got}.", is_={"type": "whole", "op": "between", "a": 0, "b": 300, "style": "stop", "msg": True})), chk("input_message", "B3", "B3 shows an input message", "{got}."),
                        unlocked("B3:B4", "B3 and B4"), protected(), fix(chk("values", "B2:C2", "Test plan: 300 has the right type and result", "{got}.", is_=[["Extreme", "Accepted"]])) | {"on": 2},
                        fix(chk("values", "B3:C3", "Test plan: 301 has the right type and result", "{got}.", is_=[["Abnormal", "Rejected"]])) | {"on": 2}],
             "solution": ["Validate B3: whole number between 0 and 300", "Input message B3: Tickets sold | Type a whole number from 0 to 300.", "Error alert B3 (stop): There is room for 300 guests. Type a whole number from 0 to 300.", "Unlock B3:B4", "Protect sheet",
                          "Go to Test plan", "B2: Extreme", "C2: Accepted", "B3: Abnormal", "C3: Rejected"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the <strong>practice file</strong> below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The whole paper is on the <strong>Task</strong> sheet. Set a timer for <strong>50 minutes</strong>.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>). Then compare with the model answer and count your marks out of 30.</li></ol>"},
        ]})

    # ---------- Lesson 6: paper 2 ----------
    hill = table(JOB_HEAD, [["'" + r[0], *r[1:]] for r in HILL_RAW])
    nh = len(HILL) + 1
    joined = jobs(JOBS) | {"H1": "Weight (kg)", "C19": "Fixed (kg)", "C20": "Share fixed"}
    out.append({
        "id": "a-level-style-paper-fix-it-cafe", "title": "A Level-style Paper: Fix-It Cafe",
        "summary": "Six exam-style tasks about two repair cafes: import, clean and combine data, a pivot table, a combination chart and a model. 30 marks, about 50 minutes.",
        "steps": [
            {"type": "learn", "title": "Before you start",
             "html": "<p>Two repair cafes, <strong>Harbour</strong> and <strong>Hill</strong>, mend things for free or for a small donation. Each cafe keeps its own list of jobs. All the data is made up.</p>"
                     "<ul><li>The paper has <strong>6 tasks</strong> and <strong>30 marks</strong>. Plan about <strong>50 minutes</strong>.</li><li>The marks are in brackets.</li><li>Each task starts with the earlier tasks already done.</li></ul>",
             "excel": EXAM_ROWS},
            {"type": "code", "title": "Task 1: import (4 marks)",
             "html": "<p>The Harbour cafe saved its jobs as <strong>harbour.txt</strong>. The dates have the <strong>day first</strong>. Import the file:</p>"
                     "<ol><li>Choose the right delimiter. (1)</li><li>Keep the zeros in the <strong>Job</strong> numbers. (1)</li><li>Make sure that every <strong>Date</strong> has the right day and month. (1)</li><li>Do not import the <strong>Notes</strong> column. (1)</li></ol>",
             "sheet": data({}, 8, 10, ["import"], JOB_W, bold=[f"{c}1" for c in "ABCDEFGH"], txt={"name": "harbour.txt", "lines": HARBOUR}),
             "hint": "Look at the character between the fields. In the wizard, set column 1 to Text, column 2 to Date: DMY and column 8 to Skip.",
             "checks": [plain("C2:G9", [r[2:] for r in typed(HAR_ROWS)], "Every field is in its own column"), plain("A2:A9", one([r[0] for r in HAR_ROWS]), "The job numbers have their zeros"),
                        plain("B2:B9", one([d(r[1]) for r in HAR_ROWS]), "The dates have the right day and month", "dd/mm/yyyy"), plain("G1:H9", [["Branch", ""]] + [["Harbour", ""]] * 8, "Branch is the last column, and there are no notes")],
             "solution": ["Import: Semicolon, 1 Text, 2 Date DMY, 8 Skip"]},
            {"type": "code", "title": "Task 2: clean and combine (5 marks)",
             "html": "<p>On the <strong>Hill</strong> sheet, column C holds the kind and the item together.</p>"
                     f"<ol><li>Split <strong>C2:C{nh}</strong> into <strong>Kind</strong> (column C) and <strong>Item</strong> (column D), with no extra spaces. (2)</li><li>Change <strong>Comp</strong> to <strong>Computer</strong>. Do not change the other cells. (1)</li><li>One job is in the list twice. Remove the duplicate, so that <strong>8 jobs</strong> are left. (1)</li>"
                     "<li>Copy the 8 rows under the list on the <strong>Harbour</strong> sheet, so that it has <strong>16 jobs</strong>. (1)</li></ol>",
             "sheet": data(hill, 7, 18, ["split", "dups", "replace", "pvals"], {k: x for k, x in JOB_W.items() if k != "H"} | {"C": 150}, fill=True, other=second("Harbour", jobs(HAR_ROWS), 7, 18, "Hill", widths={k: x for k, x in JOB_W.items() if k != "H"})),
             "hint": "Split by Comma and Space, treated as one, with the Destination C2. For Comp, tick Match entire cell contents. Leave the headings out when you copy, and paste into A10 on the Harbour sheet.",
             "checks": [plain("D2:D9", one([r[3] for r in HILL_ROWS]), "Hill sheet: column D holds the items, with no extra spaces"), plain("C2:C9", one([r[2] for r in HILL_ROWS]), "Hill sheet: column C holds the right kinds"),
                        plain("A2:B10", [r[:2] for r in typed(HILL_ROWS)] + [["", ""]], "Hill sheet: 8 jobs are left, and each one is there once", "dd/mm/yyyy"),
                        plain("A2:G17", typed(JOBS), "Harbour sheet: all 16 jobs are in one list", "dd/mm/yyyy") | {"on": 2}],
             "solution": [f"Split C2:C{nh} by Comma and Space, one, to C2", f'Replace "Comp" with "Computer" in C2:C{nh} (whole cell)', f"Remove duplicates A1:G{nh} by all", "Go to Harbour", "Copy Hill!A2:G9 to A10"]},
            {"type": "code", "title": "Task 3: formulas (5 marks)",
             "html": "<p>The cafes want to know how much waste they saved. The <strong>Weights</strong> sheet has a usual weight for each kind.</p>"
                     "<ol><li>In <strong>H2:H17</strong>, show the weight for each kind. If the kind is not on the Weights sheet, show <strong>No weight</strong>. (3)</li><li>In <strong>D19</strong>, use <strong>SUMIFS</strong> to add up the weight of the fixed items. (1)</li><li>In <strong>D20</strong>, work out the share of jobs that were fixed. (1)</li></ol>",
             "sheet": data(joined, 8, 20, ["pvals", "f4"], JOB_W, target=[f"H{r}" for r in range(2, 18)] + ["D19", "D20"], fill=True, fmt={"D20": {"nf": "percent", "dp": 2}},
                           other=second("Weights", WEIGHTS, 3, 6, "Harbour", widths={"A": 92, "B": 84})),
             "hint": "On the Weights sheet the kind is on the right, so VLOOKUP cannot find it. Use INDEX with MATCH, inside IFERROR. For the share, divide the fixed jobs by all the jobs.",
             "checks": [grid("H2:H17", one([KG.get(r[2], "No weight") for r in JOBS]), "H2:H17 shows the weight for each kind, or No weight"), fn("D19", "SUMIFS"), grid("D19", [[33]], "D19 shows the weight of the fixed items"), grid("D20", [[0.8125]], "D20 shows the share of jobs that were fixed")],
             "solution": down("H", WEIGHT_FX, 2, 17) + [f"D19: {KG_FX}", f"D20: {SHARE_FX}"]},
            {"type": "code", "title": "Task 4: pivot table (5 marks)",
             "html": "<ol><li>Make a pivot table of the 16 jobs. Put <strong>Kind</strong> in Rows (1) and <strong>Branch</strong> in Columns (1).</li><li>Show the <strong>Count of Job</strong> in Values. (1)</li><li>Put <strong>Result</strong> in Filters and show only <strong>Fixed</strong>. (1)</li>"
                     "<li>Which branch fixed more? Type its name in <strong>I2</strong>. (1)</li></ol>",
             "sheet": pivot(jobs(JOBS) | {"I1": "Fixed more"}, 9, 17, {k: x for k, x in JOB_W.items() if k != "H"} | {"H": 32, "I": 104}, target=["I2"], bold=[f"{c}1" for c in "ABCDEFGI"]),
             "hint": "Click a cell in the list first, not in column I. The filter is beside (All), above the pivot table. Compare the two grand totals.",
             "checks": [fields("Kind is in Rows, Branch is in Columns and Result is in Filters", rows=["Kind"], cols=["Branch"], flt=["Result"]), pc("values", "Values shows the Count of Job", is_=["Count of Job"]), pc("shows", "The filter shows only Fixed", field="Result", is_=["Fixed"]),
                        fix(chk("text", "I2", "I2 holds the branch that fixed more", "Compare the two grand totals.", is_="Hill"))],
             "solution": ["Pivot table from A1:G17", "Pivot rows: Kind", "Pivot columns: Branch", "Pivot values: Count of Job", "Pivot filters: Result", "Show only Result: Fixed", "I2: Hill"]},
            {"type": "code", "title": "Task 5: combination chart (5 marks)",
             "html": "<p>The table shows all 16 jobs and the average time for each kind. Make a <strong>combination chart</strong>:</p>"
                     "<ol><li><strong>Jobs</strong> as columns, and <strong>Average minutes</strong> as a line on the <strong>secondary axis</strong>. (2)</li><li>Primary axis: <strong>0</strong> to <strong>5</strong>, interval <strong>1</strong>. Secondary axis: <strong>0</strong> to <strong>75</strong>, interval <strong>15</strong>. (1)</li>"
                     "<li>Title: <strong>Jobs and repair time</strong>. (1)</li><li>Axis titles: <strong>Kind</strong>, <strong>Jobs</strong> and <strong>Average minutes</strong>. (1)</li></ol>",
             "sheet": chart(table(KINDS_HEAD, KINDS), 4, 7, {"A": 88, "B": 60, "C": 142}),
             "hint": "Select A1:C6 and click Combo. Tick Secondary Axis for the minutes. Then use Axis Scale and + Elements.",
             "checks": [ec("Jobs is columns on the primary axis", combo={"Jobs": ["column", False]}), ec("Average minutes is a line on the secondary axis", combo={"Average minutes": ["line", True]}), ec("The scales are 0 to 5 in steps of 1, and 0 to 75 in steps of 15", scale={"y": [0, 5, 1], "y2": [0, 75, 15]}),
                        ec("The title is Jobs and repair time", title="Jobs and repair time"), ec("The axis titles are Kind, Jobs and Average minutes", x="Kind", y="Jobs", y2="Average minutes")],
             "solution": ["Insert Combo chart: A1:C6", "Combo: Jobs = Column, Average minutes = Line (secondary axis)", "Primary scale: 0 to 5, interval 1", "Secondary scale: 0 to 75, interval 15", "Give it the title: Jobs and repair time", "Horizontal title: Kind", "Vertical title: Jobs", "Secondary title: Average minutes"]},
            {"type": "code", "title": "Task 6: a model for a third cafe (6 marks)",
             "html": "<p>The team wants to open a third cafe. With 64 jobs a month, it loses $20.</p>"
                     "<ol><li>In <strong>B17:D19</strong>, show the money left for every number of jobs and every donation. Type <strong>one formula with mixed references</strong> in B17, and copy it. (3)</li><li>Use <strong>Goal Seek</strong> to find how many jobs the cafe needs to <strong>break even</strong> at a donation of $4. (2)</li>"
                     "<li>Click <strong>A22</strong> and choose one reason why the forecast could be wrong. (1)</li></ol>",
             "sheet": sheet(THIRD, 4, 22, widths={"A": 236, "B": 58, "C": 58, "D": 58}, bold=["A1", "A12", "B12", "A15", "A16", "B16", "C16", "D16"], open=["B3", "B4"], target=["B3", *THIRD_FX, "A22"], fill=True, adv=["f4", "goalseek"], dv=[{"range": "A22", "type": "list", "source": ", ".join(REASONS)}]),
             "hint": "Money left is jobs \u00d7 (donation \u2212 parts) \u2212 rent. In the table, use $A17 and B$16. For Goal Seek, the result is in B12 and the number of jobs is in B3.",
             "checks": [hide(uses("B17", "$A17", "B$16"), "B17 uses mixed references"), hide(uses("B17", "$B$5", "$B$6"), "B17 uses absolute references for the parts and the rent"), grid("B17:D19", THIRD_ANS), hide(fix(goal("B12", 0, "B3")), "Goal Seek is used to find the number of jobs"), v("B3", 72, "B3 holds the number of jobs that you need"), fix(chk("text", "A22", "A22 holds a reason why the forecast could be wrong", "Look for something that nobody can be sure of.", is_=REASONS[0]))],
             "solution": [f"{k}: {x}" for k, x in THIRD_FX.items()] + ["Goal Seek: B12 to 0 by changing B3", f"A22: {REASONS[0]}"]},
            {"type": "learn", "title": "Try it in Excel", "practice": 2,
             "html": "<ol><li>Download the <strong>practice file</strong> and the <strong>text file</strong> below. Open the practice file. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The whole paper is on the <strong>Task</strong> sheet. Set a timer for <strong>50 minutes</strong>.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>). Then compare with the model answer and count your marks out of 30.</li></ol>"},
        ]})

    # ---------- Lesson 7: final quiz and certificate ----------
    out.append({
        "id": "excel-advanced-final-quiz-and-certificate", "title": "Final Quiz and Certificate",
        "summary": "Answer ten questions about the whole course, then print your certificate.",
        "certificate": True, "certificate_text": "and completed Excel Advanced: text, dates, lookups, clean data, pivot tables, exam charts and what-if models.",
        "steps": [
            {"type": "learn", "title": "The whole course on one screen",
             "html": "<ul><li><strong>Bigger workbooks:</strong> mixed references, several sheets and protection.</li><li><strong>Text:</strong> LEFT, RIGHT, MID, FIND and &amp;.</li><li><strong>Dates and times:</strong> Excel stores them as numbers.</li>"
                     "<li><strong>Decisions and errors:</strong> IFS, MAXIFS, MINIFS and IFERROR.</li><li><strong>Lookups:</strong> INDEX with MATCH works in every direction.</li><li><strong>Cleaning:</strong> import, split, replace and remove duplicates.</li>"
                     "<li><strong>Summaries:</strong> SUBTOTAL, groups and pivot tables.</li><li><strong>Charts:</strong> separate ranges, two axes, scales and labels.</li><li><strong>Models:</strong> scenarios, Goal Seek and tests.</li></ul><p>Now try ten questions, at least one from every section.</p>"},
            {"type": "quiz", "ask": "B2 holds =$A2*B$1. You copy it to D5. What does D5 hold?",
             "options": ["=$A5*D$1", "=$A2*D$1", "=$C5*D$4", "=$A5*B$1"], "answer": 0, "explain": "The A and the 1 are locked. The row of the first part and the column of the second part change."},
            {"type": "quiz", "ask": "A2 holds the code KIT-204. Which formula gives the text before the dash, for a code of any length?",
             "options": ["=LEFT(A2,FIND(\"-\",A2)-1)", "=LEFT(A2,FIND(\"-\",A2))", "=RIGHT(A2,FIND(\"-\",A2)-1)", "=FIND(\"-\",LEFT(A2,3))"], "answer": 0, "explain": "FIND gives the place of the dash, which is 4 here. You want one character less, so take away 1."},
            {"type": "quiz", "ask": "A2 holds a Sunday. What does =WEEKDAY(A2,2) give?",
             "options": ["7", "1", "2", "Sunday"], "answer": 0, "explain": "With 2 as the second part, the week starts on Monday. Monday is 1 and Sunday is 7."},
            {"type": "quiz", "ask": "B2 holds 85. What does =IFS(B2>=50,\"Pass\",B2>=80,\"Star\",TRUE,\"Try again\") show?",
             "options": ["Pass", "Star", "Try again", "#N/A"], "answer": 0, "explain": "IFS stops at the first test that is true, and 85 is more than 50. Put the test for 80 first to get Star."},
            {"type": "quiz", "ask": "The names are in column D and their codes are in column B. You know the name and want the code. Which formula works in every version of Excel?",
             "options": ["INDEX with MATCH", "VLOOKUP with FALSE", "HLOOKUP with FALSE", "SUMIFS with two conditions"], "answer": 0, "explain": "The answer is to the left of the names, so VLOOKUP cannot reach it. INDEX with MATCH does not care which side it is on."},
            {"type": "quiz", "ask": "A text file has the phone number 0665 1234, but in Excel the first zero is gone. What went wrong?",
             "options": ["The column was not imported as Text", "The wrong delimiter was chosen", "The file has two headings", "The column was skipped"], "answer": 0, "explain": "Excel read the number as a number, and numbers do not start with 0. Import it again and choose Text for that column."},
            {"type": "quiz", "ask": "You have 900 sales. You want one row for each city and one column for each month. What is the quickest way?",
             "options": ["A pivot table", "A filter for each city", "900 IF formulas", "A combination chart"], "answer": 0, "explain": "Put City in Rows and Month in Columns. The pivot table works out every total for you."},
            {"type": "quiz", "ask": "A chart shows the number of visitors (up to 8000) and the temperature (up to 30). The temperature line is flat at the bottom. What do you change?",
             "options": ["Put the temperature on the secondary axis", "Make the chart taller", "Take away the legend", "Start the primary axis at 1000"], "answer": 0, "explain": "The two series have different units and very different sizes, so each one needs its own scale."},
            {"type": "quiz", "ask": "B9 holds =B3*B4-B8. You want a profit of 500, and only the price in B4 may change. What do you type in Goal Seek?",
             "options": ["Set cell B9, To value 500, By changing cell B4", "Set cell B4, To value 500, By changing cell B9", "Set cell B9, To value B4, By changing cell 500", "Set cell B8, To value 500, By changing cell B4"], "answer": 0, "explain": "The Set cell holds the formula for the result you want. The By changing cell holds the input."},
            {"type": "quiz", "ask": "A model says that a new shop will make $5000 a month. What is the best thing to do next?",
             "options": ["Check the assumptions and test the formulas", "Open the shop, because the model is a fact", "Type a higher price until the profit is $9000", "Delete the inputs that look too low"], "answer": 0, "explain": "A model gives a forecast. It is only as good as the numbers and the formulas in it."},
            {"type": "fill", "ask": "Match each job with the right tool.",
             "code": ["Find a repeated row: [[Remove Duplicates]]", "Add up only the rows that a filter shows: [[SUBTOTAL]]", "Show a message, not #DIV/0!: [[IFERROR]]", "Find the price for a profit of 200: [[Goal Seek]]"], "extra": ["Freeze Panes", "TRANSPOSE"],
             "explain": "You used all four of these tools in this course."},
            {"type": "learn", "title": "What next?",
             "html": "<p>Well done! You can now work with big, messy data and build a model that other people can trust. Choose what to learn next:</p>"
                     "<ul><li><a href=\"../excel-expert/index.html\"><strong>Excel Expert (for Professionals)</strong></a>: the next Excel course. Learn Excel Tables, expert charts, macros and more tools for work.</li><li><a href=\"../sql-course/index.html\"><strong>SQL Basic</strong></a>: ask questions about data in a database. It is a good next step after lookups and pivot tables.</li></ul>"
                     "<p>Click <strong>Finish lesson</strong> to get your certificate.</p>"},
        ]})
    return out


def main():
    data_ = {"lessons": lessons()}
    balance(data_["lessons"])
    for les in data_["lessons"]:
        for st in les["steps"]:
            for c in st.get("checks", []):
                fix(c)
    used = [t["word"] for les in data_["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data_["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(T) ^ set(used), set(REM[1:]) ^ set(said))
    for les in data_["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-9.json").write_text(json.dumps(data_, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-9.json", sum(len(x["steps"]) for x in data_["lessons"]), "steps")


if __name__ == "__main__":
    main()
