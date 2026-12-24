"""Builds content/excel-expert/section-6.json (Excel Expert, Section 6 Money and Forecasts). Run: python3 scripts/make_excel_expert_section6.py
Diagrams: scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: PMT, NPER and ROUNDUP in js/excel-functions.js.
Scenario Manager and Data Tables: js/excel-whatif.js.

All data is original (Muddy Paws, a made-up mobile dog grooming van, and Red Door Recording Studio). The key word cards (T) and Remember sentences (REM) are as Mark approved them on
24 Dec 2026 (claude/excel-expert-section6-proposal.md): do not reword them. Every number is worked out below from the maths of a loan, not copied from the engine.
Checked on 24 Dec 2026. Microsoft support: PMT (parts, no taxes or fees, the same units, total = payment * number) and NPER (parts). Other sites (datacamp.com,
Microsoft community): money that you pay is negative, and #NUM! when the payment does not cover the interest.
Lessons 5 and 6: Microsoft support, scenarios (Show changes the values in the sheet, 32 cells, the report does not recalculate, Merge) and Data Tables (two inputs at most);
exceldemy.com and dummies.com: "Can't change part of a data table". Excel for the web has no What-If Analysis (Microsoft community)."""
import json
import sys
from math import ceil, log
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import sheet, balance  # noqa: E402
from make_excel_advanced_section2 import fn, table, down, filled  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "PMT": ("Works out the payment for a loan when every payment is the same.", "=PMT(6%/12,5*12,-18000)", "PMT"),
    "Interest": ("The extra money you pay for borrowing.", "Borrow 18,000, pay back 20,879", None),
    "Rate": ("The interest for one payment period. For monthly payments, divide the yearly rate by 12.", "6%/12", None),
    "Number of payments": ("How many times you pay. For monthly payments, multiply the years by 12.", "5*12", None),
    "Present value": ("The amount you borrow today. Excel calls it pv.", "18000", None),
    "NPER": ("Works out how many payments you need.", "=NPER(6%/12,-450,18000)", "NPER"),
    "Future value": ("The amount you want at the end. Excel calls it fv. For a loan it is 0.", "=NPER(3%/12,-250,0,4000)", "4000"),
    "Money out": ("Money you pay or save. Type it with a minus sign.", "-450", None),
    "ROUNDUP": ("Rounds a number up. Use 0 to get a whole number.", "=ROUNDUP(44.7,0) gives 45", "ROUNDUP"),
    "Forecast": ("A careful guess about the future, made with numbers.", "Paid off in 45 months", None),
    "Limit": ("The most you can accept. Keep it in its own cell.", "Most a month: 520", None),
    "Never paid off": ("The payment does not cover the interest, so the loan never ends. NPER gives #NUM!.", "510 a month, but the interest is 600", None),
    "Loan table": ("A list of every payment. It shows what you still owe after each one.", "Month, Start, Interest, Loan repaid, End", None),
    "Interest part": ("The part of a payment that pays for borrowing.", "=B2*$H$2/12", None),
    "Loan repaid": ("The part of a payment that makes the loan smaller.", "=$H$3-C2", None),
    "End balance": ("What you still owe after the payment. It starts the next row.", "=B2-D2", None),
    "Scenario Manager": ("Saves sets of input values and puts them in the sheet for you.", "Data > What-If Analysis > Scenario Manager", None),
    "Changing cells": ("The input cells that a scenario fills in.", "B11:B12", None),
    "Show": ("Puts the chosen scenario's values in the sheet.", "Quiet month > Show", None),
    "Scenario summary": ("A report on a new sheet that compares all the scenarios.", "Summary > Result cells: B14", None),
    "Data Table": ("Tries many values in one formula and shows all the answers.", "Data > What-If Analysis > Data Table", None),
    "Column input cell": ("The input that the values down the left side replace.", "Rates down the side: B6", None),
    "Row input cell": ("The input that the values along the top replace.", "Years along the top: B7", None),
    "Corner cell": ("The top left cell of a table with two inputs. It holds the formula.", "=B8", None),
}
REM = [None,
       "Rate and number of payments must match: both monthly or both yearly.",
       "PMT gives a negative number, because you pay the money. Put a minus before the loan to get a positive answer.",
       "Total interest = payment * number of payments - loan.",
       "PMT does not include fees or taxes.",
       "In NPER, the payment and the loan need opposite signs.",
       "NPER gives payments, not years. Divide by 12 to change months to years.",
       "You cannot make part of a payment. Round the answer up.",
       "For savings, the present value is 0 if you start with nothing.",
       "AND gives TRUE only when every test is true.",
       "Check first that the payment is bigger than the first month's interest. If it is not, the loan never ends.",
       "Put the limits in cells, so you can change them without changing the formula.",
       "A forecast is only right if the rate and the payments stay the same.",
       "Each month starts with the end balance of the month before.",
       "At first, more of each payment is interest. Later, more of it repays the loan.",
       "The last end balance must be 0. If it is not, look for a mistake.",
       "Save your starting numbers as a scenario first. Show replaces the numbers in the sheet.",
       "A scenario can change up to 32 cells.",
       "The summary does not update. Make a new one after you change a number.",
       "Name the cells first. The summary then shows names, not cell references.",
       "The input cells must be on the same sheet as the Data Table.",
       "A Data Table can change one or two inputs. For more, use Scenario Manager.",
       "You cannot change one answer inside a Data Table. Delete all the answers together.",
       "Compare the monthly payment and the total interest. A longer loan costs less each month, but more in the end."]


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt, w=640, h=480):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": w, "height": h}


# ---------- "In Excel" boxes ----------
PMT_BOX = {"path": "Formulas > Financial > PMT", "note": "Excel can show the answer in red with a currency sign, such as $ or £. The number is the same."}
MINUS_BOX = {"mouse": "You may also see <strong>=-PMT(B2/12,B3*12,B1)</strong>, with the minus at the start. The answer is the same.", "note": "In this course, the minus always goes before the loan."}
YEAR_BOX = {"mouse": "Twelve monthly payments cost a little less than one yearly payment, because you start to pay the loan back sooner."}
TYPE_BOX = {"mouse": "PMT and NPER can have one more part at the end, called type. Leave it out when you pay at the <strong>end</strong> of each month. Type <strong>1</strong> when you pay at the <strong>start</strong>."}
NPER_BOX = {"path": "Formulas > Financial > NPER", "note": "NPER is short for <strong>number of periods</strong>. A period is the time between two payments."}
UP_BOX = {"path": "Formulas > Math & Trig > ROUNDUP", "note": "ROUND can go up or down: =ROUND(44.2,0) gives 44. ROUNDUP always goes up: =ROUNDUP(44.2,0) gives 45."}
SAVE_BOX = {"mouse": "Did you start with some money? Put it in place of the 0, with a minus sign. For 500: <strong>=NPER(B2/12,-B3,-500,B1)</strong>.", "note": "You pay the 500 into the savings account too, so it is money out."}
AND_BOX = {"path": "Formulas > Logical > AND", "note": "New to AND? See <a href=\"../excel-igcse/and-inside-if.html\">AND inside IF</a> in Excel Intermediate."}
TEXT_BOX = {"mouse": "In a comparison, Excel counts every word as bigger than every number. So \"Never\" is not less than or equal to 48, and the last column shows No."}
F4_BOX = {"win": "F4 adds the $ signs", "mac": "Command + T", "note": "Click the cell reference in the formula first, such as H2. Then press the keys."}
PART_BOX = {"path": "Formulas > Financial > IPMT and PPMT", "note": "Excel has a function for each part of one payment. IPMT gives the interest part, and PPMT gives the loan repaid. A loan table shows both for every month."}
ZERO_BOX = {"mouse": "Sometimes the last cell shows <strong>-0.00</strong> or a strange number such as <strong>1.1E-13</strong>. That is 0 with a tiny calculation error, not a mistake.", "note": "A real bank rounds every payment to whole cents, so its last payment can be a few cents different."}
MADE_UP = "<p><strong>Good to know:</strong> the rates and prices in these lessons are made up. They show how the formulas work. This is not advice about money.</p>"


# ---------- The maths ----------
def pay(loan, rate, months):
    r = rate / 12
    return loan * r / (1 - (1 + r) ** -months)


def months(loan, rate, a_month):
    """How many payments clear the loan, or None if it never ends."""
    r = rate / 12
    return None if a_month <= loan * r else -log(1 - loan * r / a_month) / log(1 + r)


def save(goal, rate, a_month):
    r = rate / 12
    return log(1 + goal * r / a_month) / log(1 + r)


def rows_of(loan, rate, n):
    """(start, interest, loan repaid, end) for each month."""
    p, out = pay(loan, rate, n), []
    for _ in range(n):
        i = loan * rate / 12
        out.append((loan, i, p - i, loan - p + i))
        loan -= p - i
    return out


def m2(x):
    return f"{abs(x) if abs(x) < 0.005 else x:,.2f}"


# ---------- Sheets and checks ----------
def grid(cells, cols, rows, widths, *money, **kw):
    """money: the cells that show two decimal places, such as "B1" or "C2:E7"."""
    fmt = {}
    for m in money:
        a, _, z = m.partition(":")
        z = z or a
        for c in range(ord(a[0]), ord(z[0]) + 1):
            for r in range(int(a[1:]), int(z[1:]) + 1):
                fmt[f"{chr(c)}{r}"] = {"nf": "number", "dp": 2, "sep": True}
    return sheet(cells, cols, rows, widths=widths, fmt=fmt, **({"adv": ["f4"], "bold": [k for k in cells if k[1:] == "1" and not cells[k].startswith("=")], "fill": True} | kw))


def list_sheet(pairs, target, *money, **kw):
    """Labels in column A and values in column B."""
    cells = {}
    for r, (a, b) in enumerate(pairs, 1):
        cells[f"A{r}"] = a
        if b:
            cells[f"B{r}"] = b
    return grid(cells, 3, len(pairs) + 2, {"A": 142, "B": 92, "C": 60}, *money, **({"bold": [], "fill": False, "target": target} | kw))


def looks(cells, rows, label):
    return fix(chk("shown", cells, label, "{got}.", is_=rows))


def shows(cells, rows, label):
    return fix(chk("values", cells, label, "{got}.", is_=[[v] for v in rows]))


def one(cell, x, label):
    return looks(cell, [[m2(x)]], label)


def at(letter, a, b):
    return [f"{letter}{r}" for r in range(a, b + 1)]


# ---------- Data (all made up): Muddy Paws ----------
VAN = pay(18000, .06, 60)
VAN3 = pay(18000, .06, 36)
assert (m2(VAN), m2(VAN * 60), m2(VAN * 60 - 18000), m2(VAN3), m2(VAN3 * 36 - 18000)) == ("347.99", "20,879.43", "2,879.43", "547.59", "1,713.42"), (VAN3, VAN3 * 36)
YEARLY = 18000 * .06 / (1 - 1.06 ** -5)
MIXED = 18000 * .06 / (1 - 1.06 ** -60)
assert (m2(YEARLY), m2(MIXED)) == ("4,273.14", "1,113.76"), (YEARLY, MIXED)
assert round(months(18000, .06, 450), 2) == 44.74 and round(save(4000, .03, 250), 2) == 15.71 and round(save(4000, .03, 400), 2) == 9.89
PLANS = [["A", "6%", "400"], ["B", "6%", "440"], ["C", "5%", "480"]]
PLAN4 = PLANS + [["D", "30%", "440"]]


def ups(rows, loan):
    out = []
    for r in rows:
        m = months(loan, float(r[1][:-1]) / 100, float(r[2]))
        out.append("Never" if m is None else ceil(m))
    return out


def fits(rows, loan, most, longest):
    return ["Yes" if m != "Never" and float(r[2]) <= most and m <= longest else "No" for r, m in zip(rows, ups(rows, loan))]


assert ups(PLAN4, 18000) == [52, 46, 41, "Never"] and fits(PLAN4, 18000, 450, 48) == ["No", "Yes", "No", "No"], ups(PLAN4, 18000)
assert fits(PLANS, 18000, 450, 54) == ["Yes", "Yes", "No"] and fits(PLANS, 16000, 450, 48) == ["Yes", "Yes", "No"]
PH = ["Plan", "Rate", "A month"]
WP = {"A": 50, "B": 54, "C": 82, "D": 74, "E": 50, "F": 18, "G": 118, "H": 68}
LIMITS = {"G2": "Loan", "H2": "18000", "G3": "Most a month", "H3": "450", "G4": "Most months", "H4": "48"}
NPER_F = "=ROUNDUP(NPER(B{r}/12,-C{r},$H$2),0)"
NEVER_F = '=IF(C{r}<=$H$2*B{r}/12,"Never",ROUNDUP(NPER(B{r}/12,-C{r},$H$2),0))'
OK_F = '=IF(AND(C{r}<=$H$3,D{r}<=$H$4),"Yes","No")'

LH = ["Month", "Start", "Interest", "Loan repaid", "End"]
WL = {"A": 66, "B": 80, "C": 78, "D": 106, "E": 80, "F": 18, "G": 86, "H": 76}
BATH = rows_of(1200, .09, 6)
assert [m2(x) for x in BATH[0]] == ["1,200.00", "9.00", "196.28", "1,003.72"] and m2(BATH[-1][3]) == "0.00" and m2(sum(r[1] for r in BATH)) == "31.70", BATH


def loan_sheet(loan, rate, n, done, target, extra=None, **kw):
    """A loan table with n months in rows 2 to n + 1. done: how many rows are finished."""
    c = {f"{'ABCDE'[k]}1": h for k, h in enumerate(LH)} | {f"A{r}": str(r - 1) for r in range(2, n + 2)}
    c |= {"G1": "Loan", "H1": str(loan), "G2": "Yearly rate", "H2": rate, "G3": "A month", "H3": "=PMT(H2/12,H4,-H1)", "G4": "Months", "H4": str(n), "B2": "=H1"}
    for r in range(2, done + 2):
        c |= table_row(r)
    c |= extra or {}
    kw.setdefault("bold", [f"{x}1" for x in "ABCDE"])
    return grid(c, 8, n + (3 if n < 10 else 2), WL, f"B2:E{n + 2}", "H3", target=target, **kw)


def table_row(r):
    return {f"B{r}": "=H1" if r == 2 else f"=E{r - 1}", f"C{r}": f"=B{r}*$H$2/12", f"D{r}": f"=$H$3-C{r}", f"E{r}": f"=B{r}-D{r}"}


def row_lines(a, b):
    return [f"{k}: {v}" for r in range(a, b + 1) for k, v in table_row(r).items() if k != "B2"]


def lessons():
    out = []

    # ---------- Lesson 1: PMT ----------
    van = [("Loan", "18000"), ("Yearly rate", "6%"), ("Years", "5")]
    P = "=PMT(B2/12,B3*12,-B1)"
    dry = pay(2400, .08, 24)
    offers = [["North", "7%", "3"], ["South", "6%", "4"], ["East", "8%", "2"]]
    off = [pay(9000, float(r[1][:-1]) / 100, int(r[2]) * 12) for r in offers]
    clip = pay(5000, .09, 36)
    out.append({
        "id": "pmt-loan-payments", "title": "PMT: Loan Payments",
        "summary": "Work out the monthly payment for a loan, and find out what the loan really costs.",
        "steps": [
            {"type": "learn", "title": "How much a month?",
             "html": "<p>Muddy Paws washes dogs in a van. The van costs a lot, so the owner borrows <strong>18,000</strong> from a bank. She pays the same amount every month for 5 years. How much is one payment?</p><!--term--><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>B4</strong>, type <strong>=PMT(B2/12,B3*12,B1)</strong> and press <kbd>Enter</kbd>.</li><li>Look at the sign in front of the answer.</li></ol>" + MADE_UP,
             "terms": [term("PMT"), term("Rate"), term("Number of payments"), term("Present value")],
             "image": img("pmt-three-parts", "The formula =PMT(B2/12,B3*12,B1) in three parts: the rate for one month, the number of monthly payments, and the loan"),
             "sheet": list_sheet(van + [("Monthly payment", "")], ["B4"], "B4"),
             "excel": PMT_BOX,
             "after": "<p>B4 shows <strong>-347.99</strong>. The bank charges 6% for a year, so B2/12 is the rate for one month. Five years have 5 × 12 = 60 months. The next step explains the minus sign.</p>",
             "cheat": [{"code": "=PMT(B2/12,B3*12,-B1)", "say": "The monthly payment for the loan in B1, with the yearly rate in B2 and the years in B3"}]},
            {"type": "learn", "title": "Why is it negative?",
             "html": "<p>Excel thinks about your pocket. The loan comes <strong>in</strong>, so it is positive. The payments go <strong>out</strong>, so they are negative. Most people want to see a positive payment.</p>"
                     "<ol><li>Click <strong>B4</strong>. Put a minus before B1: <strong>=PMT(B2/12,B3*12,-B1)</strong>.</li><li>Now the payment is positive.</li></ol>",
             "image": img("pmt-minus-sign", "With B1 in the formula, the payment is -347.99. With -B1, the payment is 347.99"),
             "sheet": list_sheet(van + [("Monthly payment", "=PMT(B2/12,B3*12,B1)")], ["B4"], "B4", open=["B4"]),
             "excel": MINUS_BOX,
             "after": "<p>B4 shows <strong>347.99</strong>. A positive payment is easier to use in your other formulas.</p>",
             "remember": rem(2)},
            {"type": "quiz", "ask": "You borrow money for 3 years at 9% a year. You pay every month. What are the first two parts of PMT?",
             "options": ["9%/12 and 3*12", "9% and 3*12", "9%/12 and 3", "9%*12 and 3/12"], "answer": 0, "explain": "Both parts must be about months: the rate for one month, and the number of months."},
            {"type": "learn", "title": "Months with months, years with years",
             "html": "<p>The bank lets the owner choose: one payment every month, or one payment every year. Try both. Then try a mix.</p>"
                     "<ol><li>In <strong>B4</strong>, type <strong>=PMT(B2/12,B3*12,-B1)</strong>. Everything is monthly.</li><li>In <strong>B5</strong>, type <strong>=PMT(B2,B3,-B1)</strong>. Everything is yearly.</li><li>In <strong>B6</strong>, type <strong>=PMT(B2,B3*12,-B1)</strong>. The rate is yearly, but the payments are monthly.</li></ol>",
             "image": img("pmt-match-the-time", "Monthly rate with months is right. Yearly rate with years is right. Yearly rate with months is wrong"),
             "sheet": list_sheet(van + [("Monthly payment", ""), ("Yearly payment", ""), ("Mixed up", "")], ["B4", "B5", "B6"], "B4:B6"),
             "excel": YEAR_BOX,
             "after": "<p>B4 shows <strong>347.99</strong> a month and B5 shows <strong>4,273.14</strong> a year. Both are right. B6 shows <strong>1,113.76</strong> a month, which is far too much. Excel does not warn you.</p>",
             "remember": rem(1)},
            {"type": "learn", "title": "What does the loan really cost?",
             "html": "<p>The owner borrows 18,000, but she pays back more. The extra money is the interest.</p><!--term-->"
                     "<ol><li>In <strong>B5</strong>, type <strong>=B4*B3*12</strong>. This is all the money that she pays.</li><li>In <strong>B6</strong>, type <strong>=B5-B1</strong>. This is the interest.</li><li>Change the years in <strong>B3</strong> to <strong>3</strong>. What happens to the payment and to the interest?</li></ol>",
             "terms": [term("Interest")],
             "image": img("pmt-total-interest", "A long bar of 20,879.43 is all the payments. It has two parts: the loan of 18,000 and the interest of 2,879.43"),
             "sheet": list_sheet(van + [("Monthly payment", P), ("Total paid", ""), ("Total interest", "")], ["B5", "B6"], "B4:B6", open=["B3"]),
             "excel": TYPE_BOX,
             "after": "<p>For 5 years, the interest is <strong>2,879.43</strong>. For 3 years, she pays more each month, <strong>547.59</strong>, but the interest is only <strong>1,713.42</strong>.</p>",
             "cheat": [{"code": "=B4*B3*12-B1", "say": "The total interest: all the payments minus the loan"}],
             "remember": rem(3, 4)},
            {"type": "quiz", "title": "Predict the result", "ask": "A loan of 2,000 has 12 payments of 180. How much is the interest?",
             "options": ["160", "2,160", "180", "16"], "answer": 0, "explain": "12 × 180 = 2,160. That is 160 more than the loan."},
            {"type": "fill", "ask": "B1 holds the loan, B2 the yearly rate and B3 the years. Fill in the gaps for a positive monthly payment.",
             "code": ["=PMT([[B2]]/[[12]],", "[[B3]]*12,[[-B1]])"], "extra": ["B1", "60"],
             "explain": "The rate for one month, the number of months, and the loan with a minus before it."},
            {"type": "code", "title": "Your turn: a dog dryer",
             "html": "<p>Muddy Paws borrows <strong>2,400</strong> for a big dryer. The rate is <strong>8%</strong> a year, and the loan is for <strong>2 years</strong> with monthly payments.</p><ol><li>In <strong>B4</strong>, work out the monthly payment as a positive number. Use PMT.</li><li>In <strong>B5</strong>, work out the total interest.</li></ol>",
             "sheet": list_sheet([("Loan", "2400"), ("Yearly rate", "8%"), ("Years", "2"), ("Monthly payment", ""), ("Total interest", "")], ["B4", "B5"], "B4:B5"),
             "hint": "B5 is the payment, times the number of months, minus the loan.",
             "checks": [fn("B4", "PMT"), one("B4", dry, "B4 shows the right monthly payment"), one("B5", dry * 24 - 2400, "B5 shows the right interest")],
             "solution": ["B4: " + P, "B5: =B4*B3*12-B1"]},
            {"type": "code", "title": "Your turn: three banks",
             "html": "<p>The owner wants to borrow <strong>9,000</strong> for a second van. Three banks give her different rates and times. The loan is in <strong>F2</strong>.</p><p>In <strong>D2</strong>, work out the monthly payment as a positive number. Fill it down to D4. Lock the loan with $ signs.</p>",
             "sheet": grid(table(["Bank", "Rate", "Years", "A month"], offers) | {"F1": "Loan", "F2": "9000"}, 6, 6, {"A": 64, "B": 56, "C": 62, "D": 84, "E": 18, "F": 66}, "D2:D4", target=at("D", 2, 4)),
             "hint": "The rate is in B2 and the years are in C2. The loan is -$F$2.",
             "checks": [fn("D2", "PMT"), chk("absolute_ref", "D2", "D2 locks the loan as $F$2", "Lock the loan as $F$2. D2 has {got}.", ref="F2"), looks("D2:D4", [[m2(x)] for x in off], "Every bank shows the right payment")],
             "solution": down("D", "=PMT(B{r}/12,C{r}*12,-$F$2)", 2, 4)},
            {"type": "code", "title": "Find the mistake: a very big payment",
             "html": "<p>A loan of 5,000 for 3 years should not cost more than 1,600 a month! One part of the formula is wrong. Fix <strong>B4</strong>.</p>",
             "sheet": list_sheet([("Loan", "5000"), ("Yearly rate", "9%"), ("Years", "3"), ("Monthly payment", "=PMT(B2/12,B3,-B1)")], ["B4"], "B4", open=["B4"]),
             "hint": "Look at the second part. How many payments are there in 3 years?",
             "checks": [fn("B4", "PMT"), one("B4", clip, f"B4 shows {m2(clip)}")],
             "solution": ["B4: " + P]},
        ]})

    # ---------- Lesson 2: NPER ----------
    N = "=NPER(B2/12,-B3,B1)"
    can = [("Loan", "18000"), ("Yearly rate", "6%"), ("She can pay", "450")]
    rep = months(3200, .09, 150)
    goals = [["Towels", "600", "50"], ["Table", "1500", "90"], ["Website", "2800", "200"]]
    gm = [ceil(save(float(g[1]), .03, float(g[2]))) for g in goals]
    tub = months(4000, .06, 130)
    assert abs(rep - round(rep)) > .05 and abs(tub - round(tub)) > .05
    out.append({
        "id": "nper-how-long-will-it-take", "title": "NPER: How Long Will It Take?",
        "summary": "Work out how many months you need to pay back a loan or to save for something.",
        "steps": [
            {"type": "learn", "title": "How many payments?",
             "html": "<p>PMT answers \"How much?\". NPER answers \"How long?\". The owner of Muddy Paws can pay <strong>450</strong> a month for the van. When is the loan finished?</p><!--term--><!--term-->"
                     "<ol><li>In <strong>B4</strong>, type <strong>=NPER(B2/12,-B3,B1)</strong> and press <kbd>Enter</kbd>.</li><li>Now take out the minus sign and press <kbd>Enter</kbd>. What do you see?</li><li>Put the minus sign back.</li></ol>",
             "terms": [term("NPER"), term("Money out")],
             "image": img("nper-three-parts", "The formula =NPER(B2/12,-B3,B1) in three parts: the rate for one month, the payment with a minus, and the loan"),
             "sheet": list_sheet(can + [("Months", "")], ["B4"], "B4"),
             "excel": NPER_BOX,
             "after": "<p>B4 shows <strong>44.74</strong> months. Without the minus, it shows <strong>-36.56</strong>. A time cannot be negative, so you know that a sign is wrong.</p>",
             "cheat": [{"code": "=NPER(B2/12,-B3,B1)", "say": "The number of monthly payments, with the yearly rate in B2, the payment in B3 and the loan in B1"}],
             "remember": rem(5)},
            {"type": "learn", "title": "Round up",
             "html": "<p>After 44 payments, the owner still owes some money. She needs one more payment, and it is a smaller one. So the answer is 45.</p><!--term-->"
                     "<ol><li>In <strong>B5</strong>, type <strong>=ROUNDUP(B4,0)</strong>.</li><li>In <strong>B6</strong>, type <strong>=B5/12</strong> to change the months to years.</li></ol>",
             "terms": [term("ROUNDUP")],
             "image": img("nper-round-up", "After payment 44 there is still money to pay. Payment 45 is smaller, and then the loan is finished. 44.74 rounds up to 45"),
             "sheet": list_sheet(can + [("Months", N), ("Payments", ""), ("Years", "")], ["B5", "B6"], "B4"),
             "excel": UP_BOX,
             "after": "<p>B5 shows <strong>45</strong> payments. B6 shows <strong>3.75</strong> years, which is 3 years and 9 months.</p>",
             "cheat": [{"code": "=ROUNDUP(NPER(B2/12,-B3,B1),0)", "say": "The number of payments as a whole number"}],
             "remember": rem(6, 7)},
            {"type": "quiz", "ask": "The payment in B3 is 200. Why do we write -B3 in =NPER(B2/12,-B3,B1)?",
             "options": ["You pay this money, so it goes out", "The loan gets smaller", "The rate is for one year", "NPER always rounds down"], "answer": 0, "explain": "The loan comes in and the payments go out, so they need opposite signs."},
            {"type": "learn", "title": "Save for something",
             "html": "<p>Muddy Paws wants a second bath. It costs <strong>4,000</strong>. The owner does not borrow the money. She saves <strong>250</strong> a month, and the bank pays her 3% a year.</p><!--term-->"
                     "<ol><li>In <strong>B4</strong>, type <strong>=ROUNDUP(NPER(B2/12,-B3,0,B1),0)</strong>. The 0 means that she starts with nothing.</li><li>Change <strong>B3</strong> to <strong>400</strong>. How long does it take now?</li></ol>",
             "terms": [term("Future value")],
             "image": img("nper-save-for-a-goal", "Coins grow from 0 to 4,000 in 16 months. The present value is 0 and the future value is 4,000"),
             "sheet": list_sheet([("Goal", "4000"), ("Yearly rate", "3%"), ("Save a month", "250"), ("Months", "")], ["B4"], open=["B3"]),
             "excel": SAVE_BOX,
             "after": "<p>With 250 a month, she needs <strong>16</strong> months. With 400 a month, she needs only <strong>10</strong>.</p>",
             "cheat": [{"code": "=NPER(B2/12,-B3,0,B1)", "say": "How many months to save the goal in B1, starting with 0"}],
             "remember": rem(8)},
            {"type": "learn", "title": "PMT and NPER check each other",
             "html": "<p>The two functions look at the same loan from two sides. So you can use one to test the other.</p>"
                     "<ol><li><strong>B4</strong> holds the monthly payment for 5 years. In <strong>B5</strong>, type <strong>=NPER(B2/12,-B4,B1)</strong>.</li><li>Change the years in <strong>B3</strong> to <strong>4</strong>. What happens in B5?</li></ol>",
             "image": img("pmt-or-nper", "Do you know how long? PMT tells you how much. Do you know how much? NPER tells you how long"),
             "sheet": list_sheet([("Loan", "18000"), ("Yearly rate", "6%"), ("Years", "5"), ("Monthly payment", P), ("Months", "")], ["B5"], "B4:B5", open=["B3"]),
             "after": "<p>B5 shows <strong>60.00</strong>, and then <strong>48.00</strong>. The months are always 12 times the years, so both formulas are right.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "NPER gives 30.2 for a loan. How many payments do you make?",
             "options": ["31", "30", "30.2", "2.5"], "answer": 0, "explain": "After 30 payments, you still owe a little. You need one more payment, so you round up."},
            {"type": "fill", "ask": "B1 holds a savings goal, B2 the yearly rate and B3 the money you save each month. You start with nothing. Fill in the gaps.",
             "code": ["=NPER([[B2/12]],", "[[-B3]],", "[[0]],[[B1]])"], "extra": ["B2", "B3"],
             "explain": "The rate for one month, the money out, nothing at the start, and the goal at the end."},
            {"type": "code", "title": "Your turn: a van repair",
             "html": "<p>The van needs a repair. Muddy Paws borrows <strong>3,200</strong> at <strong>9%</strong> a year and pays back <strong>150</strong> a month.</p><p>In <strong>B4</strong>, work out the number of payments as a <strong>whole number</strong>. Use NPER inside ROUNDUP.</p>",
             "sheet": list_sheet([("Loan", "3200"), ("Yearly rate", "9%"), ("A month", "150"), ("Payments", "")], ["B4"]),
             "hint": "Write the NPER part first: NPER(B2/12,-B3,B1). Then put ROUNDUP( ,0) round it.",
             "checks": [fn("B4", "NPER"), fn("B4", "ROUNDUP"), val("B4", ceil(rep), True)],
             "solution": ["B4: =ROUNDUP(NPER(B2/12,-B3,B1),0)"]},
            {"type": "code", "title": "Your turn: three goals",
             "html": "<p>Muddy Paws saves for three things. Each one has its own price and its own savings plan. The bank pays the rate in <strong>F2</strong>.</p><p>In <strong>D2</strong>, work out how many whole months it takes. Start with nothing. Fill the formula down to D4.</p>",
             "sheet": grid(table(["Goal", "Price", "A month", "Months"], goals) | {"F1": "Rate", "F2": "3%"}, 6, 6, {"A": 74, "B": 60, "C": 82, "D": 76, "E": 18, "F": 56}, target=at("D", 2, 4)),
             "hint": "These are savings: the third part is 0 and the price is the last part. Lock F2 with $ signs.",
             "checks": [fn("D2", "NPER"), shows("D2:D4", gm, "Every goal shows the right number of months")],
             "solution": down("D", "=ROUNDUP(NPER($F$2/12,-C{r},0,B{r}),0)", 2, 4)},
            {"type": "code", "title": "Find the mistake: less than no time",
             "html": "<p>This formula says that the loan takes a <strong>negative</strong> number of months. Fix <strong>B4</strong>.</p>",
             "sheet": list_sheet([("Loan", "4000"), ("Yearly rate", "6%"), ("A month", "130"), ("Payments", "=ROUNDUP(NPER(B2/12,B3,B1),0)")], ["B4"], open=["B4"]),
             "hint": "Which number is money out?",
             "checks": [fn("B4", "NPER"), val("B4", ceil(tub), True)],
             "solution": ["B4: =ROUNDUP(NPER(B2/12,-B3,B1),0)"]},
        ]})

    # ---------- Lesson 3: Forecast with IF, AND and NPER ----------
    deals = [["Swift", "8%", "260"], ["Kite", "7%", "220"], ["Heron", "40%", "240"], ["Finch", "9%", "245"]]
    dl = {"G2": "Loan", "H2": "7500", "G3": "Most a month", "H3": "250", "G4": "Most months", "H4": "36"}
    dm, dok = ups(deals, 7500), fits(deals, 7500, 250, 36)
    assert dm == [33, 39, "Never", 35] and dok == ["No", "No", "No", "Yes"], (dm, dok)
    want = [["Sign", "480", "60"], ["Cage", "900", "70"], ["Mixer", "350", "20"], ["Dryer", "1400", "150"]]
    wm = [ceil(save(float(g[1]), .03, float(g[2]))) for g in want]
    wok = ["Yes" if float(g[1]) <= 1000 and m <= 12 else "No" for g, m in zip(want, wm)]
    assert wok == ["Yes", "No", "No", "No"] and wm == [8, 13, 18, 10], (wm, wok)
    trail = [["K", "6%", "300"], ["L", "6%", "210"], ["M", "8%", "240"]]
    tl = {"G2": "Loan", "H2": "8000", "G3": "Most a month", "H3": "250", "G4": "Most months", "H4": "40"}
    tm, tok = ups(trail, 8000), fits(trail, 8000, 250, 40)
    assert tok == ["No", "No", "Yes"] and tm == [29, 43, 38], (tm, tok)
    ONE_F = '=IF(AND(C{r}<=$H$3,NPER(B{r}/12,-C{r},$H$2)<=$H$4),"Yes","No")'
    out.append({
        "id": "forecast-with-if-and-nper", "title": "Forecast with IF, AND and NPER",
        "summary": "Compare plans, test them against your limits, and find the loan that never ends.",
        "steps": [
            {"type": "learn", "title": "Look into the future",
             "html": "<p>The owner of Muddy Paws has three plans for the van loan. She has limits too: she cannot pay more than 450 a month, and she wants to finish in 48 months. First, work out how long each plan takes.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=ROUNDUP(NPER(B2/12,-C2,$H$2),0)</strong>.</li><li>Fill the formula down to <strong>D4</strong>.</li></ol>",
             "terms": [term("Forecast"), term("Limit")],
             "image": img("forecast-three-plans", "Three bars show how long each plan takes: plan A 52 months, plan B 46 months, plan C 41 months. A line shows the limit of 48 months. Only plan A goes over it"),
             "sheet": grid(table(PH + ["Months"], PLANS) | {"G1": "Limits"} | LIMITS, 8, 6, WP, target=at("D", 2, 4)),
             "excel": F4_BOX,
             "after": "<p>The plans take <strong>52</strong>, <strong>46</strong> and <strong>41</strong> months. This is a forecast: it tells you what will happen if nothing changes.</p>",
             "remember": rem(12)},
            {"type": "learn", "title": "Two tests at once",
             "html": "<p>A good plan must pass <strong>two</strong> tests: the payment is not over the limit, <strong>and</strong> the time is not over the limit.</p>"
                     "<ol><li>In <strong>E2</strong>, type <strong>=IF(AND(C2&lt;=$H$3,D2&lt;=$H$4),\"Yes\",\"No\")</strong> and fill it down to E4.</li><li>Change the most months in <strong>H4</strong> to <strong>54</strong>. Which plan changes?</li></ol>",
             "image": img("forecast-and-two-tests", "Plan A is cheap enough but too long, so No. Plan B passes both tests, so Yes. Plan C is short enough but costs too much, so No"),
             "sheet": grid(table(PH + ["Months", "OK?"], PLANS) | {"G1": "Limits"} | LIMITS | filled("D", NPER_F, 2, 4), 8, 6, WP, target=at("E", 2, 4), open=["H2", "H3", "H4"]),
             "excel": AND_BOX,
             "after": "<p>At first, only plan B says <strong>Yes</strong>. With 54 months, plan A says Yes too. You changed one cell and no formulas.</p>",
             "cheat": [{"code": "=IF(AND(C2<=$H$3,D2<=$H$4),\"Yes\",\"No\")", "say": "Yes only when the payment and the time are both inside the limits"}],
             "remember": rem(9, 11)},
            {"type": "quiz", "ask": "The most a month is 300 and the most months is 24. Which plan gets a Yes from IF with AND?",
             "options": ["290 a month for 24 months", "310 a month for 20 months", "250 a month for 30 months", "320 a month for 26 months"], "answer": 0, "explain": "290 is not more than 300, and 24 is not more than 24. Both tests are true."},
            {"type": "learn", "title": "The loan that never ends",
             "html": "<p>Plan D has a very high rate: <strong>30%</strong>. In the first month, the interest is 18,000 × 30% ÷ 12 = <strong>450</strong>. But the owner pays only 440, so the loan gets <strong>bigger</strong> every month.</p><!--term-->"
                     "<ol><li>Look at <strong>D5</strong>. NPER has no answer.</li><li>In <strong>D2</strong>, type<br><strong>=IF(C2&lt;=$H$2*B2/12,\"Never\",ROUNDUP(NPER(B2/12,-C2,$H$2),0))</strong></li><li>Fill it down to <strong>D5</strong>.</li></ol>",
             "terms": [term("Never paid off")],
             "image": img("nper-never-ends", "The interest is 450, but the payment is 440. The loan grows from 18,000 to 18,010 in the first month, and then it keeps growing"),
             "sheet": grid(table(PH + ["Months", "OK?"], PLAN4) | {"G1": "Limits"} | LIMITS | filled("D", NPER_F, 2, 5) | filled("E", OK_F, 2, 5), 8, 7, WP, target=["D2"], open=at("D", 2, 5)),
             "excel": TEXT_BOX,
             "after": "<p>D5 now shows <strong>Never</strong>, and E5 shows <strong>No</strong> in place of an error. The word helps people more than #NUM!.</p>",
             "cheat": [{"code": "=IF(C2<=$H$2*B2/12,\"Never\",ROUNDUP(NPER(B2/12,-C2,$H$2),0))", "say": "Shows Never when the payment does not cover the interest"}],
             "remember": rem(10)},
            {"type": "learn", "title": "All in one formula",
             "html": "<p>You can put NPER inside AND. Then you do not need the Months column.</p>"
                     "<ol><li>In <strong>D2</strong>, type<br><strong>=IF(AND(C2&lt;=$H$3,NPER(B2/12,-C2,$H$2)&lt;=$H$4),\"Yes\",\"No\")</strong></li><li>Fill it down to <strong>D4</strong>.</li><li>The owner finds a cheaper van. Change the loan in <strong>H2</strong> to <strong>16000</strong>. What is the new forecast?</li></ol>",
             "image": img("forecast-one-formula", "The formula has three layers. NPER gives the months, AND joins the two tests, and IF shows Yes or No"),
             "sheet": grid(table(PH + ["OK?"], PLANS) | {"G1": "Limits"} | LIMITS, 8, 6, WP, target=at("D", 2, 4), open=["H2", "H3", "H4"]),
             "after": "<p>First, only plan B says Yes. With the smaller loan, plan A says <strong>Yes</strong> too. Read a formula like this from the inside: NPER, then AND, then IF.</p>",
             "cheat": [{"code": "=IF(AND(C2<=$H$3,NPER(B2/12,-C2,$H$2)<=$H$4),\"Yes\",\"No\")", "say": "The whole forecast in one cell"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "A loan of 12,000 has a rate of 12% a year. You pay 100 a month. What does NPER show?",
             "options": ["#NUM!", "120", "0", "#DIV/0!"], "answer": 0, "explain": "The first month's interest is 12,000 × 12% ÷ 12 = 120. A payment of 100 does not cover it, so the loan never ends."},
            {"type": "fill", "ask": "C2 holds the payment and D2 the months. The limits are in H3 (a month) and H4 (months). Fill in the gaps.",
             "code": ["=IF([[AND]](C2<=[[$H$3]],", "[[D2]]<=$H$4),", "\"Yes\",[[\"No\"]])"], "extra": ["OR", "H3"],
             "explain": "Both tests must be true, so you need AND. The limits need $ signs, because you fill the formula down."},
            {"type": "code", "title": "Your turn: a loan for a trailer",
             "html": "<p>Four companies offer a loan of <strong>7,500</strong> for a trailer. The limits are in column H.</p><ol><li>In <strong>D2</strong>, show the number of months as a whole number, or <strong>Never</strong> when the payment does not cover the interest. Fill down to D5.</li><li>In <strong>E2</strong>, show <strong>Yes</strong> when the deal fits both limits, or <strong>No</strong>. Fill down to E5.</li></ol>",
             "sheet": grid(table(["Deal", "Rate", "A month", "Months", "OK?"], deals) | {"G1": "Limits"} | dl, 8, 7, WP | {"A": 58}, target=[*at("D", 2, 5), *at("E", 2, 5)]),
             "hint": "The first month's interest is $H$2*B2/12. Compare it with C2.",
             "checks": [fn("D2", "NPER"), shows("D2:D5", dm, "The months are right, and Heron shows Never"), fn("E2", "AND"), shows("E2:E5", dok, "Only Finch fits both limits")],
             "solution": [*down("D", NEVER_F, 2, 5), *down("E", OK_F, 2, 5)]},
            {"type": "code", "title": "Your turn: what can we buy this year?",
             "html": "<p>Muddy Paws saves for four things. A thing is OK when it costs <strong>1,000 or less</strong> and the owner can save the money in <strong>12 months or less</strong>. The bank pays 3% a year.</p><p>In <strong>D2</strong>, show <strong>Yes</strong> or <strong>No</strong> with one formula. Use IF, AND and NPER, and fill it down to D5.</p>",
             "sheet": grid(table(["Item", "Price", "A month", "OK?"], want) | {"G1": "Limits", "G2": "Rate", "H2": "3%", "G3": "Most to spend", "H3": "1000", "G4": "Most months", "H4": "12"}, 8, 7, WP | {"A": 58, "B": 58}, target=at("D", 2, 5)),
             "hint": "For savings, use NPER($H$2/12,-C2,0,B2). Compare it with $H$4.",
             "checks": [fn("D2", "AND"), fn("D2", "NPER"), shows("D2:D5", wok, "Only the sign is OK")],
             "solution": down("D", '=IF(AND(B{r}<=$H$3,NPER($H$2/12,-C{r},0,B{r})<=$H$4),"Yes","No")', 2, 5)},
            {"type": "code", "title": "Find the mistake: too many Yes answers",
             "html": "<p>Every plan says Yes, but plan K costs too much and plan L takes too long. Fix <strong>E2</strong> and fill it down to E4.</p>",
             "sheet": grid(table(PH + ["Months", "OK?"], trail) | {"G1": "Limits"} | tl | filled("D", NPER_F, 2, 4) | filled("E", '=IF(OR(C{r}<=$H$3,D{r}<=$H$4),"Yes","No")', 2, 4), 8, 6, WP, target=["E2"], open=at("E", 2, 4)),
             "hint": "OR says Yes when one test is true. Which word needs both?",
             "checks": [fn("E2", "AND"), shows("E2:E4", tok, "Only plan M says Yes")],
             "solution": down("E", OK_F, 2, 4)},
        ]})

    # ---------- Lesson 4: A Loan Table ----------
    small, year = rows_of(900, .12, 4), rows_of(3000, .08, 12)
    lamp = rows_of(1600, .06, 5)
    money = lambda rs: [[m2(x) for x in r] for r in rs]   # noqa: E731
    out.append({
        "id": "a-loan-table", "title": "A Loan Table",
        "summary": "Build a table that shows every payment, how much of it is interest, and what you still owe.",
        "steps": [
            {"type": "learn", "title": "The first payment",
             "html": "<p>Muddy Paws borrows <strong>1,200</strong> for a new bath and pays it back in 6 months. The payment is always the same, but it has two parts: interest, and money that makes the loan smaller.</p><!--term--><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>C2</strong>, type <strong>=B2*$H$2/12</strong>.</li><li>In <strong>D2</strong>, type <strong>=$H$3-C2</strong>.</li><li>In <strong>E2</strong>, type <strong>=B2-D2</strong>.</li></ol>",
             "terms": [term("Loan table"), term("Interest part"), term("Loan repaid"), term("End balance")],
             "image": img("loan-table-one-payment", "The payment of 205.28 splits into 9.00 interest and 196.28 loan repaid. The loan goes from 1,200.00 to 1,003.72"),
             "sheet": loan_sheet(1200, "9%", 6, 0, ["C2", "D2", "E2"]),
             "excel": F4_BOX,
             "after": "<p>The payment is 205.28. Of this, <strong>9.00</strong> is interest and <strong>196.28</strong> repays the loan. The owner still owes <strong>1,003.72</strong>.</p>",
             "cheat": [{"code": "=B2*$H$2/12", "say": "The interest for one month: what you owe, times the yearly rate, divided by 12"}, {"code": "=$H$3-C2", "say": "The loan repaid: the payment minus the interest"}]},
            {"type": "learn", "title": "The next months",
             "html": "<p>The second month starts where the first month ended. After that, every row works in the same way.</p>"
                     "<ol><li>In <strong>B3</strong>, type <strong>=E2</strong>.</li><li>Select <strong>C2 to E2</strong> and fill them down one row, to row 3.</li><li>Select <strong>B3 to E3</strong> and fill them down to <strong>row 7</strong>.</li></ol>",
             "image": img("loan-table-next-row", "An arrow goes from the end balance of month 1, 1,003.72, to the start of month 2"),
             "sheet": loan_sheet(1200, "9%", 6, 1, ["B3", "C3", "D3", "E3"]),
             "after": "<p>Row 7 ends with <strong>0.00</strong>. $H$2 and $H$3 stay the same in every row, because they have $ signs.</p>",
             "cheat": [{"code": "=E2", "say": "The new start is the end balance of the row above"}],
             "remember": rem(13)},
            {"type": "learn", "title": "Watch the two parts",
             "html": "<p>Here is the finished table. Look down the columns <strong>Interest</strong> and <strong>Loan repaid</strong>.</p>"
                     "<ol><li>Compare <strong>C2</strong> with <strong>C7</strong>, and <strong>D2</strong> with <strong>D7</strong>.</li><li>Change the yearly rate in <strong>H2</strong> to <strong>24%</strong>. How big is the first interest part now?</li></ol>",
             "image": img("loan-table-two-parts", "Six bars of the same height, one for each month. The interest part at the top gets smaller and the loan repaid gets bigger. The size of the interest is drawn bigger than it really is"),
             "sheet": loan_sheet(1200, "9%", 6, 6, ["H2"], open=["H2"]),
             "excel": PART_BOX,
             "after": "<p>The interest falls from 9.00 to 1.53, because the owner owes less each month. With 24%, the first interest part is <strong>24.00</strong>.</p>",
             "remember": rem(14)},
            {"type": "quiz", "ask": "The payment is the same every month. Why does the interest part get smaller?",
             "options": ["You owe less money each month", "The yearly rate goes down", "The payment gets bigger", "The last months are free"], "answer": 0, "explain": "The interest is a part of what you still owe. When you owe less, the interest is less."},
            {"type": "learn", "title": "Check your table",
             "html": "<p>A loan table can test itself. The last end balance must be 0, and the interest must match the PMT answer.</p>"
                     "<ol><li>Look at <strong>E7</strong>. Is it 0?</li><li>In <strong>C8</strong>, type <strong>=SUM(C2:C7)</strong>.</li><li>In <strong>H5</strong>, type <strong>=H3*H4-H1</strong>. This is the interest from lesson 1.</li></ol>",
             "image": img("loan-table-check", "Two checks. The last end balance is 0.00. The sum of the interest column is 31.70, the same as payment times months minus loan"),
             "sheet": (lambda s: s | {"fmt": s["fmt"] | {"H5": {"nf": "number", "dp": 2, "sep": True}}})(loan_sheet(1200, "9%", 6, 6, ["C8", "H5"], {"A8": "Total", "G5": "Interest"}, bold=[*[f"{x}1" for x in "ABCDE"], "A8"])),
             "excel": ZERO_BOX,
             "after": "<p>Both answers are <strong>31.70</strong>, so the table is right.</p>",
             "remember": rem(15)},
            {"type": "quiz", "title": "Predict the result", "ask": "You owe 1,000 at 12% a year, and you pay 100 a month. How much of the first payment repays the loan?",
             "options": ["90", "100", "10", "88"], "answer": 0, "explain": "The interest is 1,000 × 12% ÷ 12 = 10. The rest of the payment, 100 - 10 = 90, repays the loan."},
            {"type": "fill", "ask": "This is row 3 of a loan table. The rate is in H2 and the payment is in H3. Fill in the gaps.",
             "code": ["B3: =[[E2]]", "C3: =B3*[[$H$2]]/12", "D3: =[[$H$3]]-C3", "E3: =B3-[[D3]]"], "extra": ["B2", "C3"],
             "explain": "Start with the last end balance, work out the interest, then the loan repaid, and take it away from the start."},
            {"type": "code", "title": "Your turn: a short loan",
             "html": "<p>Muddy Paws borrows <strong>900</strong> for four months to buy shampoo. The rate and the payment are in column H.</p><p>Build the whole loan table in <strong>B2 to E5</strong>. B2 is already there.</p>",
             "sheet": loan_sheet(900, "12%", 4, 0, [f"{c}{r}" for r in range(2, 6) for c in "BCDE" if (c, r) != ("B", 2)]),
             "hint": "Do row 2 first. Then type =E2 in B3, and fill the rest down. Lock H2 and H3 with $ signs.",
             "checks": [chk("absolute_ref", "C2", "C2 locks the rate as $H$2", "Lock the rate as $H$2. C2 has {got}.", ref="H2"), looks("B2:E5", money(small), "Every row is right, and the last end balance is 0.00")],
             "solution": row_lines(2, 5)},
            {"type": "code", "title": "Your turn: half way",
             "html": "<p>A loan of <strong>3,000</strong> takes 12 months. The first payment is done.</p><ol><li>Finish the loan table down to <strong>row 13</strong>.</li><li>In <strong>H6</strong>, show what Muddy Paws still owes after <strong>6 months</strong>. Use a cell of the table.</li></ol>",
             "sheet": (lambda s: s | {"fmt": s["fmt"] | {"H6": {"nf": "number", "dp": 2, "sep": True}}})(loan_sheet(3000, "8%", 12, 1, ["B3", "C3", "D3", "E3", "H6"], {"G6": "After 6"})),
             "hint": "Fill row 3 first, and then fill it down. The end balance of month 6 is in column E.",
             "checks": [looks("B3:E13", money(year[1:]), "Every row is right, down to 0.00"), one("H6", year[5][3], "H6 shows what is left after 6 months"), chk("value", "H6", "H6 uses a formula", "Use a formula in H6, not a typed number.", formula=True, tol=.01) | {"is": year[5][3]}],
             "solution": [*row_lines(3, 13), "H6: =E7"]},
            {"type": "code", "title": "Find the mistake: the loan does not end",
             "html": "<p>The last end balance should be 0.00, but it is not. Somebody forgot the $ signs in column C. Fix <strong>C2</strong> and fill it down to C6.</p>",
             "sheet": loan_sheet(1600, "6%", 5, 5, ["C2"], {f"C{r}": f"=B{r}*H{r}/12" for r in range(2, 7)}, open=at("C", 2, 6)),
             "hint": "Click C3 and read the formula. Does it still use the rate in H2?",
             "checks": [chk("absolute_ref", "C2", "C2 locks the rate as $H$2", "Lock the rate as $H$2. C2 has {got}.", ref="H2"), looks("C2:E6", [r[1:] for r in money(lamp)], "Every row is right, and the last end balance is 0.00")],
             "solution": down("C", "=B{r}*$H$2/12", 2, 6)},
        ]})
    return out


# ---------- Lessons 5 to 7: Scenario Manager, Data Tables and the project ----------
BEYOND = "<p><span class=\"xl-beyond\">Beyond the exam</span> {}</p>"
WEB = "Excel for the web does not have What-If Analysis. You need Excel for Windows or Mac."
SCEN_BOX = {"path": "Data > What-If Analysis > Scenario Manager", "note": WEB}
MERGE_BOX = {"mouse": "<strong>Merge</strong> copies scenarios from another sheet or workbook. This works best when all the sheets have the same layout."}
SUM_BOX = {"mouse": "Excel puts the summary on a new sheet called <strong>Scenario Summary</strong>. On this page, it opens under the sheet.", "note": "The column <strong>Current Values</strong> shows the numbers that were in the sheet when you made the summary."}
NAMES_BOX = {"path": "Formulas > Define Name", "note": "The Name Box is faster: click the cell, type the name in the box on the left of the formula bar and press Enter."}
DT_BOX = {"path": "Data > What-If Analysis > Data Table", "note": WEB}
CORNER_BOX = {"mouse": "You do not want to see the number in the corner? Give that cell the custom number format <strong>;;;</strong>. The formula still works, but the number is hidden."}
SLOW_BOX = {"mouse": "A big Data Table can make a workbook slow, because Excel works out every answer again. <strong>Calculation Options</strong> has a setting that leaves Data Tables out until you press F9."}
SC, DT = ["f4", "scen"], ["f4", "dtable"]
LABELS = {3: "Van", 4: "Deposit", 5: "Loan", 6: "Yearly rate", 7: "Years", 8: "Monthly payment", 9: "Total interest", 11: "Dogs a month", 12: "Price of a wash", 13: "Running costs", 14: "Money left"}
STUDIO = LABELS | {3: "Equipment", 11: "Sessions a month", 12: "Price"}
PAY_F, INT_F, LEFT_F = "=PMT(B6/12,B7*12,-B5)", "=B8*B7*12-B5", "=B11*B12-B13-B8"
WPLAN = {"A": 142, "B": 92, "C": 18, "D": 62, "E": 86, "F": 86, "G": 86}


def plan(title, labels, numbers, adv, extra=None, *money, cols=2, **kw):
    """The plan sheet. numbers: B3, B4, B6, B7, B11, B12 and B13. Its formulas are in B5, B8, B9 and B14."""
    c = {"A1": title} | {f"A{r}": t for r, t in labels.items()} | dict(zip(("B3", "B4", "B6", "B7", "B11", "B12", "B13"), numbers))
    c |= {"B5": "=B3-B4", "B8": PAY_F, "B9": INT_F, "B14": LEFT_F} | (extra or {})
    kw.setdefault("bold", ["A1"])
    return grid({k: v for k, v in c.items() if v}, cols, 15, {k: v for k, v in WPLAN.items() if ord(k) - 64 <= cols}, "B8:B9", "B14", *money, **({"adv": adv, "fill": False} | kw))


def left(numbers, sessions=None, price=None, rate=None, years=None):
    a, b, r, y, s, p, c = [float(str(x).rstrip("%")) for x in numbers]
    return (sessions or s) * (price or p) - c - pay(a - b, (rate or r) / 100, (years or y) * 12)


def scen(name, by, *v):
    return {"n": name, "by": by, "v": [str(x) for x in v]}


def line(x):
    return f"Scenario {x['n']}: {x['by']} = {', '.join(x['v'])}"


def saved(x):
    return fix(chk("scenario", x["by"], f"{x['n']} is saved with the right numbers", "{got}.", name=x["n"], is_=[float(v) for v in x["v"]]))


def on_show(x):
    return chk("scenario_shown", x["by"], f"The sheet shows {x['n']}", "{got}.", name=x["n"])


def report(cell, label="The summary is ready, and its numbers are up to date"):
    return chk("scenario_summary", cell, label, "{got}.")


def tried(cell, row, col):
    return chk("data_table", cell, f"There is a Data Table in {cell} with the right input cells", "{got}.", row=row, col=col)


def dtable(box, row="", col=""):
    a, b = box.split(":")
    return {f"{chr(c)}{r}": f"=TABLE({row},{col})" for c in range(ord(a[0]), ord(b[0]) + 1) for r in range(int(a[1:]), int(b[1:]) + 1)}


MUDDY = ["20000", "2000", "6%", "5", "60", "30", "900"]
QUIET, NORMAL, BUSY = scen("Quiet month", "B11:B12", 40, 28), scen("Normal month", "B11:B12", 60, 30), scen("Busy month", "B11:B12", 80, 32)
assert [m2(left(MUDDY, float(x["v"][0]), float(x["v"][1]))) for x in (QUIET, NORMAL, BUSY)] == ["-127.99", "552.01", "1,312.01"]


def what_if_lessons():
    out = []
    M = "One month"

    # ---------- Lesson 5: Scenario Manager ----------
    small, big = scen("Small van", "B3,B7", 14000, 4), scen("Big van", "B3,B7", 20000, 5)
    vans = [pay(12000, .06, 48), pay(18000, .06, 60)]
    assert 900 - vans[0] > 900 - vans[1]
    stall = [("Treats sold", "50"), ("Price", "4"), ("Costs", "80"), ("Money left", "=B1*B2-B3")]
    days = [scen("Normal day", "B1:B2", 50, 4), scen("Rainy day", "B1:B2", 20, 3), scen("Sunny day", "B1:B2", 90, 5)]
    slip = scen("Busy month", "B11:B12", 8, 32)
    out.append({
        "id": "scenario-manager", "title": "Scenario Manager",
        "summary": "Save sets of input values, such as a quiet month and a busy month, and compare them in one report.",
        "steps": [
            {"type": "learn", "title": "Save your numbers first",
             "html": "<p>The owner of Muddy Paws has a plan for one month. She washes 60 dogs at 30 each, and <strong>552.01</strong> is left. But what happens in a quiet month? She wants to try other numbers and keep the old ones.</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>B11 and B12</strong>. Click <strong>Scenario Manager</strong>, and then <strong>Add</strong>.</li><li>Type the name <strong>Normal month</strong>. The changing cells are <strong>B11:B12</strong>. Click OK.</li><li>Keep the values 60 and 30, and click OK. Then click Close.</li></ol>",
             "terms": [term("Scenario Manager"), term("Changing cells")],
             "image": img("scenario-three-months", "Three cards: Quiet month with 40 dogs at 28, Normal month with 60 dogs at 30, and Busy month with 80 dogs at 32. All three fill the same two cells, B11 and B12"),
             "sheet": plan(M, LABELS, MUDDY, SC, open=["B11", "B12"], target=["B11", "B12"]),
             "excel": SCEN_BOX,
             "after": "<p>The Scenario Manager has one scenario now. The sheet did not change.</p>",
             "cheat": [{"code": "Data > What-If Analysis > Scenario Manager", "say": "Saves sets of input values and shows them again"}],
             "remember": rem(16)},
            {"type": "learn", "title": "Add a quiet month",
             "html": "<p>In a quiet month, only 40 dogs come, and the owner lowers the price to 28. You do not type these numbers in the sheet. You type them in the scenario.</p><!--term-->"
                     "<ol><li>Open the <strong>Scenario Manager</strong> and click <strong>Add</strong>.</li><li>Type the name <strong>Quiet month</strong> and click OK. Type <strong>40</strong> and <strong>28</strong>, and click OK.</li><li><strong>Quiet month</strong> is selected in the list. Click <strong>Show</strong> and look at <strong>B14</strong>.</li><li>Select <strong>Normal month</strong> and click <strong>Show</strong> to go back.</li></ol>",
             "terms": [term("Show")],
             "image": img("scenario-show", "The Scenario Manager has a list: Normal month and Quiet month. Show puts 40 and 28 in the cells B11 and B12, and B14 changes to -127.99"),
             "sheet": plan(M, LABELS, MUDDY, SC, open=["B11", "B12"], target=["B14"], state={"wi": {"scen": [NORMAL]}}),
             "excel": MERGE_BOX,
             "after": "<p>In a quiet month, B14 shows <strong>-127.99</strong>. The income does not cover the costs. In a normal month, it shows <strong>552.01</strong> again.</p>",
             "remember": rem(17)},
            {"type": "quiz", "ask": "You click Show for a scenario. What happens?",
             "options": ["Its values replace the numbers in the changing cells", "A new sheet opens", "The formulas change", "The old numbers move one column to the right"], "answer": 0, "explain": "Show types the saved values in the changing cells. That is why you save your starting numbers first."},
            {"type": "learn", "title": "Compare them all",
             "html": "<p>Now there are three scenarios. You want to see them next to each other.</p><!--term-->"
                     "<ol><li>Open the <strong>Scenario Manager</strong> and click <strong>Summary</strong>.</li><li>Type <strong>B14</strong> in <strong>Result cells</strong> and click OK. Look under the sheet.</li><li>The costs go up. Change <strong>B13</strong> to <strong>1000</strong>. Does the summary change?</li><li>Make a new summary.</li></ol>",
             "terms": [term("Scenario summary")],
             "image": img("scenario-summary-report", "A scenario summary. The changing cells B11 and B12 and the result B14 are in rows, and each scenario has its own column: -127.99, 552.01 and 1,312.01"),
             "sheet": plan(M, LABELS, MUDDY, SC, open=["B11", "B12", "B13"], target=["B13", "B14"], state={"wi": {"scen": [QUIET, NORMAL, BUSY]}}),
             "excel": SUM_BOX,
             "after": "<p>The first summary shows <strong>-127.99</strong>, <strong>552.01</strong> and <strong>1,312.01</strong>. After the change, B14 shows 452.01, but the first summary still shows the old numbers. The new one is right.</p>",
             "cheat": [{"code": "Scenario Manager > Summary > Result cells: B14", "say": "Compares all the scenarios on a new sheet"}],
             "remember": rem(18)},
            {"type": "learn", "title": "Names are easier to read",
             "html": "<p>A summary with <strong>$B$11</strong> and <strong>$B$14</strong> is hard to read. Give the cells names, and then make the summary.</p>"
                     "<ol><li>Click <strong>B11</strong>. Type <strong>Dogs</strong> in the Name Box and press <kbd>Enter</kbd>.</li><li>Name <strong>B12</strong> <strong>Wash_price</strong>, and name <strong>B14</strong> <strong>Money_left</strong>.</li><li>Open the <strong>Scenario Manager</strong>, click <strong>Summary</strong> and use <strong>B14</strong> as the result cell.</li></ol>",
             "image": img("scenario-names", "Two summaries. The first shows $B$11 and $B$14. The second shows the names Dogs and Money_left, so it is easy to read"),
             "sheet": plan(M, LABELS, MUDDY, SC, names=True, open=["B11", "B12"], target=["B11", "B12", "B14"], state={"wi": {"scen": [QUIET, NORMAL, BUSY]}}),
             "excel": NAMES_BOX,
             "after": "<p>The summary shows <strong>Dogs</strong>, <strong>Wash_price</strong> and <strong>Money_left</strong>. Now other people understand it too.</p>",
             "remember": rem(19)},
            {"type": "quiz", "title": "Predict the result", "ask": "You make a summary. Then you change the running costs in the sheet. What does the summary show?",
             "options": ["The old numbers", "The new numbers", "#REF!", "Nothing, it is deleted"], "answer": 0, "explain": "The summary holds typed numbers, not formulas. Make a new summary after every change."},
            {"type": "fill", "ask": "Put the steps for a new scenario in order.",
             "code": ["1. Click [[Add]] in the Scenario Manager.", "2. Type a name and the [[changing cells]].", "3. Type the [[values]] and click OK.", "4. Click [[Show]] to see them in the sheet."], "extra": ["Merge", "result cells"],
             "explain": "First you make the scenario, and then you show it. Result cells are only for the summary."},
            {"type": "code", "title": "Your turn: a stall at the market",
             "html": "<p>Muddy Paws sells dog treats at a market. Save <strong>three</strong> scenarios. The changing cells are always <strong>B1:B2</strong>.</p><ul><li><strong>Normal day</strong>: 50 treats at 4 (the numbers in the sheet)</li><li><strong>Rainy day</strong>: 20 treats at 3</li><li><strong>Sunny day</strong>: 90 treats at 5</li></ul><p>Then show the <strong>Rainy day</strong>.</p>",
             "sheet": list_sheet(stall, ["B1", "B2"], adv=SC, open=["B1", "B2"]),
             "hint": "Open the Scenario Manager and click Add three times. At the end, select Rainy day in the list and click Show.",
             "checks": [*map(saved, days), on_show(days[1]), val("B4", -20, True)],
             "solution": [*map(line, days), "Show scenario Rainy day"]},
            {"type": "code", "title": "Your turn: two vans",
             "html": "<p>The owner can buy a small van or a big van. The scenarios change the price in <strong>B3</strong> and the years in <strong>B7</strong>.</p><ol><li>Make a scenario summary with <strong>two</strong> result cells: <strong>B8</strong> and <strong>B14</strong>.</li><li>Which van leaves more money each month? Show that scenario in the sheet.</li></ol>",
             "sheet": plan(M, LABELS, MUDDY, SC, open=["B3", "B7"], target=["B8", "B14"], state={"wi": {"scen": [big, small]}}),
             "hint": "Type B8,B14 in the Result cells box. Then compare the last row of the summary.",
             "checks": [report("B8,B14", "The summary shows B8 and B14"), on_show(small)],
             "solution": ["Scenario summary of B8,B14", "Show scenario Small van"]},
            {"type": "code", "title": "Find the mistake: a bad busy month",
             "html": "<p>The summary says that a <strong>busy</strong> month loses a lot of money. That cannot be right.</p><ol><li>One number in the scenario <strong>Busy month</strong> has a zero missing. Click <strong>Edit</strong> and fix it.</li><li>Make a new summary of <strong>B14</strong>.</li></ol>",
             "sheet": plan(M, LABELS, MUDDY, SC, open=["B11", "B12"], target=["B14"], state={"wi": {"scen": [QUIET, NORMAL, slip], "sum": ["B14"]}}),
             "hint": "A busy month has more dogs than a normal month. Can it have only 8?",
             "checks": [saved(BUSY), report("B14")],
             "solution": [line(BUSY), "Scenario summary of B14"]},
        ]})

    # ---------- Lesson 6: Data Tables ----------
    rates, years = [5, 6, 7], [3, 4, 5]
    two = [[pay(18000, r / 100, y * 12) for y in years] for r in rates]
    assert [m2(two[1][k]) for k in range(3)] == ["547.59", "422.73", "347.99"] and m2(pay(15000, .06, 48)) == "352.28", two[1]
    axes = {"D2": "=B8", "E2": "3", "F2": "4", "G2": "5", "D3": "5%", "D4": "6%", "D5": "7%"}
    inner = [f"{c}{r}" for r in (3, 4, 5) for c in "EFG"]
    MB = {"cols": 7}
    prices, dogs = [28, 30, 32, 34], [40, 60, 80]
    out.append({
        "id": "data-tables", "title": "Data Tables",
        "summary": "Try many values in one formula at the same time, with one input or with two inputs.",
        "steps": [
            {"type": "learn", "title": "Four rates, four answers",
             "html": BEYOND.format("This topic is not in the exam list, but it saves a lot of time.") + "<p>The bank has not decided the rate for the van yet. You could type each rate in B6 and write down the payment. A Data Table does this for you.</p><!--term--><!--term-->"
                     "<ol><li>The rates are in <strong>D3 to D6</strong>. In <strong>E2</strong>, type <strong>=B8</strong>. This is the formula to test.</li><li>Select <strong>D2 to E6</strong> and click <strong>Data Table</strong>.</li><li>Leave the row input cell empty. In <strong>Column input cell</strong>, type <strong>B6</strong> and click OK.</li></ol>",
             "terms": [term("Data Table"), term("Column input cell")],
             "image": img("data-table-one-input", "Four rates in a column. Excel puts each one in B6, reads the payment and writes it beside the rate: 339.68, 347.99, 356.42 and 364.98"),
             "sheet": plan(M, LABELS, MUDDY, DT, {"D3": "5%", "D4": "6%", "D5": "7%", "D6": "8%"}, "E2:E6", target=["E2", *at("E", 3, 6)], **MB),
             "excel": DT_BOX,
             "after": "<p>The payments go from <strong>339.68</strong> to <strong>364.98</strong>. E4 shows 347.99, the same as B8. The rate in B6 did not change.</p>",
             "cheat": [{"code": "Data > What-If Analysis > Data Table", "say": "Tries every value of a list in one formula"}],
             "remember": rem(20)},
            {"type": "learn", "title": "Two inputs at the same time",
             "html": "<p>Now the owner wants to try three rates <strong>and</strong> three loan lengths. That is nine answers.</p><!--term--><!--term-->"
                     "<ol><li>In the corner, <strong>D2</strong>, type <strong>=B8</strong>.</li><li>Select <strong>D2 to G5</strong> and click <strong>Data Table</strong>.</li><li>The years are along the top, so the row input cell is <strong>B7</strong>. The rates are down the side, so the column input cell is <strong>B6</strong>. Click OK.</li></ol>",
             "terms": [term("Row input cell"), term("Corner cell")],
             "image": img("data-table-two-inputs", "A table with years along the top and rates down the side. The corner holds =B8. The years go to B7, the row input cell, and the rates go to B6, the column input cell"),
             "sheet": plan(M, LABELS, MUDDY, DT, {k: v for k, v in axes.items() if k != "D2"}, "D2", "E3:G5", target=["D2", *inner], **MB),
             "excel": CORNER_BOX,
             "after": "<p>For 6% and 5 years, the answer is <strong>347.99</strong>, the same as in B8. The smallest payment is <strong>339.68</strong>, for 5% and 5 years.</p>",
             "remember": rem(21)},
            {"type": "quiz", "ask": "In a Data Table, the prices are down the left side and the numbers of dogs are along the top. The price is in B12, and the dogs are in B11. What do you type?",
             "options": ["Row input cell B11, column input cell B12", "Row input cell B12, column input cell B11", "Only column input cell B11", "Only row input cell B12"], "answer": 0, "explain": "The dogs are in the top row, so they go to the row input cell. The prices are in the left column, so they go to the column input cell."},
            {"type": "learn", "title": "The answers belong together",
             "html": "<p>A Data Table is not a list of typed numbers. It always follows the sheet.</p>"
                     "<ol><li>The owner finds a cheaper van. Change <strong>B3</strong> to <strong>17000</strong> and look at the nine answers.</li><li>Click <strong>F4</strong> and try to type a number. Read the message.</li><li>Select <strong>E3 to G5</strong> and press <kbd>Delete</kbd>, or click <strong>Clear Contents</strong>. Now all the answers go.</li></ol>",
             "image": img("data-table-all-together", "You cannot change one answer in a Data Table. When you select all nine answers and press Delete, they all go"),
             "sheet": plan(M, LABELS, MUDDY, DT, axes | dtable("E3:G5", "B7", "B6"), "D2", "E3:G5", open=["B3", *inner], target=["B3", "F4"], **MB),
             "excel": SLOW_BOX,
             "after": "<p>With the cheaper van, F4 went from 422.73 to <strong>352.28</strong>. The formula bar showed <strong>{=TABLE(B7,B6)}</strong>. Excel writes this formula, and you cannot type it.</p>",
             "remember": rem(22)},
            {"type": "quiz", "title": "Predict the result", "ask": "B8 holds the payment for the rate in B6. A Data Table tries 5%, 6% and 7%, with B6 as the column input cell. B6 holds 6%. What is in B6 after that?",
             "options": ["6%", "7%", "5%", "Nothing"], "answer": 0, "explain": "Excel tries the values in the background. The input cell always keeps its own number."},
            {"type": "fill", "ask": "A Data Table is in D2 to G5. The rates are in D3 to D5, and the years are in E2 to G2. The rate is in B6 and the years are in B7.",
             "code": ["Corner cell: [[D2]]", "Row input cell: [[B7]]", "Column input cell: [[B6]]", "The answers: [[E3:G5]]"], "extra": ["D2:G5", "B8"],
             "explain": "The top row goes to the row input cell. The left column goes to the column input cell."},
            {"type": "code", "title": "Your turn: the price of a wash",
             "html": "<p>How much money is left at four different prices? The prices are in <strong>D3 to D6</strong>.</p><ol><li>In <strong>E2</strong>, type a formula that shows the money left.</li><li>Make a Data Table with <strong>one</strong> input. The price of a wash is in <strong>B12</strong>.</li></ol>",
             "sheet": plan(M, LABELS, MUDDY, DT, {f"D{r}": str(p) for r, p in enumerate(prices, 3)}, "E2:E6", target=["E2", *at("E", 3, 6)], **MB),
             "hint": "E2 holds =B14. Select D2 to E6 before you click Data Table. The prices are in a column.",
             "checks": [tried("E3:E6", "", "B12"), looks("E3:E6", [[m2(left(MUDDY, price=p))] for p in prices], "The four answers are right")],
             "solution": ["E2: =B14", "Data Table D2:E6: column input B12"]},
            {"type": "code", "title": "Your turn: dogs and prices",
             "html": "<p>Now change two inputs. The numbers of dogs are down the side, and the prices are along the top. The table must show the <strong>money left</strong>.</p><p>Type the formula in the corner, <strong>D2</strong>. Then make the Data Table in <strong>D2 to G5</strong>.</p>",
             "sheet": plan(M, LABELS, MUDDY, DT, {f"D{r}": str(d) for r, d in enumerate(dogs, 3)} | {"E2": "28", "F2": "30", "G2": "32"}, "D2", "E3:G5", target=["D2", *inner], **MB),
             "hint": "The prices are in the top row, so B12 is the row input cell. The dogs are in the left column, so B11 is the column input cell.",
             "checks": [tried("E3:G5", "B12", "B11"), looks("E3:G5", [[m2(left(MUDDY, d, p)) for p in (28, 30, 32)] for d in dogs], "The nine answers are right")],
             "solution": ["D2: =B14", "Data Table D2:G5: row input B12, column input B11"]},
            {"type": "code", "title": "Find the mistake: payments of 20,000 a month",
             "html": "<p>This Data Table must show the monthly payment, but the answers are far too big. The formula in the corner is right.</p><p>Click an answer and read the formula bar. Which two cells are mixed up? Make the Data Table again.</p>",
             "sheet": plan(M, LABELS, MUDDY, DT, axes | dtable("E3:G5", "B6", "B7"), "D2", "E3:G5", open=inner, target=inner, **MB),
             "hint": "The years are along the top, so they must go to B7. Select D2 to G5 and click Data Table again. You do not need to delete the old answers.",
             "checks": [tried("E3:G5", "B7", "B6"), looks("E3:G5", [[m2(v) for v in r] for r in two], "The nine payments are right")],
             "solution": ["Data Table D2:G5: row input B7, column input B6"]},
        ]})
    return out


# ---------- Red Door Recording Studio (made up) ----------
RED = ["26000", "6000", "7.5%", "4", "45", "40", "1150"]
LENDERS = [["River Bank", "7.5%", "500"], ["Town Credit", "6.9%", "460"], ["Harbour Loans", "9%", "560"], ["Quick Cash", "36%", "510"]]
OFFERS = table(["Lender", "Rate", "A month", "Months", "OK?"], LENDERS) | {"G1": "Limits", "G2": "Loan", "H2": "20000", "G3": "Most a month", "H3": "520", "G4": "Most months", "H4": "48",
                                                                          "A7": "The deposit", "A8": "Goal", "B8": "6000", "A9": "Yearly rate", "B9": "3%", "A10": "Save a month", "B10": "400", "A11": "Months"}
RQ, RN, RB = scen("Quiet month", "B11:B12", 36, 38), scen("Normal month", "B11:B12", 45, 40), scen("Busy month", "B11:B12", 54, 42)
SAVE_F = "=ROUNDUP(NPER(B9/12,-B10,0,B8),0)"
RAXES = {"D2": "=B8", "E2": "3", "F2": "4", "G2": "5", "D3": "6.5%", "D4": "7.5%", "D5": "8.5%"}
RTWO = [[pay(20000, r / 100, y * 12) for y in (3, 4, 5)] for r in (6.5, 7.5, 8.5)]
RPAY, RROWS = pay(20000, .075, 48), rows_of(20000, .075, 48)
# The numbers in the approved proposal
assert ceil(save(6000, .03, 400)) == 15 and ups(LENDERS, 20000) == [47, 51, 42, "Never"] and fits(LENDERS, 20000, 520, 48) == ["Yes", "No", "No", "No"]
assert (m2(RPAY), m2(RPAY * 48 - 20000), m2(RROWS[5][3]), m2(RROWS[-1][3])) == ("483.58", "3,211.75", "17,814.63", "0.00")
assert [m2(left(RED, *map(float, x["v"]))) for x in (RQ, RN, RB)] == ["-265.58", "166.42", "634.42"]
assert [[m2(v) for v in r] for r in RTWO] == [["612.98", "474.30", "391.32"], ["622.12", "483.58", "400.76"], ["631.35", "492.97", "410.33"]]
assert (m2(pay(20000, .09, 48)), m2(pay(20000, .09, 48) * 48 - 20000), m2(left(RED, rate=9))) == ("497.70", "3,889.64", "152.30")


def studio_row(r):
    return {f"E{r}": "=B5" if r == 2 else f"=H{r - 1}", f"F{r}": f"=E{r}*$B$6/12", f"G{r}": f"=$B$8-F{r}", f"H{r}": f"=E{r}-G{r}"}


def project():
    T0 = "River Bank loan"
    WO = {"A": 118, "B": 58, "C": 74, "D": 70, "E": 50, "F": 18, "G": 118, "H": 68}

    def offers(extra, target, **kw):
        return grid(OFFERS | extra, 8, 12, WO, target=target, **({"bold": [*[f"{c}1" for c in "ABCDEG"], "A7"]} | kw))

    def studio(adv, extra=None, *money, **kw):
        return plan(T0, STUDIO, RED, adv, extra, *money, **kw)
    loan_heads = {f"{c}1": h for c, h in zip("DEFGH", LH)} | {f"D{r}": str(r - 1) for r in range(2, 8)} | {"E2": "=B5"}
    inner = [f"{c}{r}" for r in (3, 4, 5) for c in "EFG"]
    months_f = filled("D", NEVER_F, 2, 5)
    loan = studio(["f4"], loan_heads, "E2:H7", cols=8, fill=True, bold=["A1", *[f"{c}1" for c in "DEFGH"]], target=[f"{c}{r}" for r in range(2, 8) for c in "EFGH" if (c, r) != ("E", 2)])
    loan["widths"] = {"A": 142, "B": 92, "C": 18, "D": 66, "E": 88, "F": 78, "G": 106, "H": 88}
    return {
        "id": "red-door-recording-studio", "title": "Quiz and Project: Red Door Recording Studio",
        "summary": "Check the whole section with a quiz, then help two friends to decide if they can open a recording studio.",
        "steps": [
            {"type": "learn", "title": "Section 6 in a nutshell",
             "html": "<ul><li><strong>PMT</strong> tells you how much you pay each month. <strong>NPER</strong> tells you how long it takes.</li><li><strong>IF</strong> with <strong>AND</strong> checks a plan against your limits.</li><li>A <strong>loan table</strong> shows the interest and what you still owe after each payment.</li>"
                     "<li><strong>Scenario Manager</strong> saves sets of input values and compares them.</li><li>A <strong>Data Table</strong> tries many values in one formula.</li></ul>",
             "remember": rem(23)},
            {"type": "quiz", "ask": "B1 holds a loan, B2 the yearly rate and B3 the years. Which formula gives a positive monthly payment?",
             "options": ["=PMT(B2/12,B3*12,-B1)", "=PMT(B2,B3*12,-B1)", "=PMT(B2/12,B3*12,B1)", "=NPER(B2/12,B3*12,-B1)"], "answer": 0, "explain": "The rate and the number of payments must both be monthly, and the minus before the loan makes the answer positive."},
            {"type": "quiz", "ask": "NPER shows #NUM! for a loan. What does this usually mean?",
             "options": ["The payment does not cover the interest", "The loan is finished", "A cell is empty", "The rate is 0%"], "answer": 0, "explain": "The loan grows every month, so it is never paid off."},
            {"type": "quiz", "title": "Predict the result", "ask": "You owe 2,000 at 12% a year, and you pay 120 a month. What is the end balance after the first month?",
             "options": ["1,900", "1,880", "2,020", "1,980"], "answer": 0, "explain": "The interest is 2,000 × 12% ÷ 12 = 20. So 120 - 20 = 100 repays the loan, and 1,900 is left."},
            {"type": "quiz", "ask": "You want to compare a cheap plan, a normal plan and an expensive plan. Each plan changes five cells. Which tool is best?",
             "options": ["Scenario Manager", "A Data Table", "NPER", "Goal Seek"], "answer": 0, "explain": "A Data Table can change only one or two inputs. A scenario can change up to 32 cells."},
            {"type": "quiz", "ask": "You want to see the payment for 6 rates and 5 loan lengths, all at once. Which tool is best?",
             "options": ["A Data Table", "Scenario Manager", "ROUNDUP", "A loan table"], "answer": 0, "explain": "There are two inputs and 30 answers. A Data Table shows them all in one grid."},
            {"type": "quiz", "ask": "Which of these does NOT change by itself when you type a new rate?",
             "options": ["A scenario summary", "A loan table", "The PMT formula", "The total interest"], "answer": 0, "explain": "A summary holds typed numbers. You must make a new one."},
            {"type": "code", "title": "Project, part 1: the deposit",
             "html": "<p><strong>Red Door Recording Studio.</strong> Two friends want to open a small recording studio. Can they afford it? The equipment costs <strong>26,000</strong>. They save a deposit of 6,000 and borrow 20,000.</p><p>First, they save <strong>400</strong> a month at <strong>3%</strong> a year. In <strong>B11</strong>, work out how many months they need for the deposit. Show a <strong>whole number</strong>.</p>",
             "sheet": offers({}, ["B11"]),
             "hint": "They start with nothing, so the present value is 0. The goal in B8 is the future value: ROUNDUP(NPER(B9/12,-B10,0,B8),0).",
             "checks": [fn("B11", "NPER"), fn("B11", "ROUNDUP"), val("B11", 15, True)],
             "solution": ["B11: " + SAVE_F]},
            {"type": "code", "title": "Project, part 2: four offers",
             "html": "<p>Four lenders offer a loan of 20,000. How long does each one take?</p><p>In <strong>D2</strong>, show the months as a whole number. Show <strong>Never</strong> if the payment does not cover the first month's interest. Fill it down to D5.</p>",
             "sheet": offers({"B11": SAVE_F}, at("D", 2, 5)),
             "hint": "The first month's interest is $H$2*B2/12. Compare the payment in C2 with it.",
             "checks": [fn("D2", "NPER"), shows("D2:D5", [47, 51, 42, "Never"], "The months are right, and Quick Cash shows Never")],
             "solution": down("D", NEVER_F, 2, 5)},
            {"type": "code", "title": "Project, part 3: which offer fits?",
             "html": "<p>The friends can pay <strong>520</strong> a month or less, for <strong>48</strong> months or less.</p><p>In <strong>E2</strong>, show <strong>Yes</strong> if the offer fits both limits, or <strong>No</strong>. Fill it down to E5.</p>",
             "sheet": offers({"B11": SAVE_F} | months_f, at("E", 2, 5)),
             "hint": "Use IF with AND. The limits are in H3 and H4, and they need $ signs.",
             "checks": [fn("E2", "AND"), shows("E2:E5", ["Yes", "No", "No", "No"], "Only River Bank fits both limits")],
             "solution": down("E", OK_F, 2, 5)},
            {"type": "code", "title": "Project, part 4: the loan",
             "html": "<p>The friends choose <strong>River Bank</strong>. They want to pay the loan back in exactly <strong>4 years</strong>.</p><ol><li>In <strong>B8</strong>, work out the monthly payment as a positive number.</li><li>In <strong>B9</strong>, work out the total interest.</li></ol>",
             "sheet": studio(["f4"], {"B8": "", "B9": ""}, target=["B8", "B9"]),
             "hint": "The loan is in B5, the yearly rate in B6 and the years in B7.",
             "checks": [fn("B8", "PMT"), one("B8", RPAY, "B8 shows the right monthly payment"), one("B9", RPAY * 48 - 20000, "B9 shows the right interest")],
             "solution": ["B8: " + PAY_F, "B9: " + INT_F]},
            {"type": "code", "title": "Project, part 5: the first six months",
             "html": "<p>What do the friends still owe after half a year? Build the loan table in <strong>E2 to H7</strong>. E2 is already there.</p><p>The rate is in <strong>B6</strong> and the payment is in <strong>B8</strong>.</p>",
             "sheet": loan,
             "hint": "Row 2: =E2*$B$6/12, then =$B$8-F2, then =E2-G2. In E3, type =H2. Then fill down.",
             "checks": [chk("absolute_ref", "F2", "F2 locks the rate as $B$6", "Lock the rate as $B$6. F2 has {got}.", ref="B6"), looks("E2:H7", [[m2(x) for x in r] for r in RROWS[:6]], "Every row is right. After month 6, they owe 17,814.63")],
             "solution": [f"{k}: {v}" for r in range(2, 8) for k, v in studio_row(r).items() if k != "E2"]},
            {"type": "code", "title": "Project, part 6: three kinds of months",
             "html": "<p>Not every month is the same. Save <strong>three</strong> scenarios with the changing cells <strong>B11:B12</strong>.</p><ul><li><strong>Normal month</strong>: 45 sessions at 40 (the numbers in the sheet)</li><li><strong>Quiet month</strong>: 36 sessions at 38</li><li><strong>Busy month</strong>: 54 sessions at 42</li></ul><p>Then make a scenario summary of <strong>B14</strong>.</p>",
             "sheet": studio(SC, open=["B11", "B12"], target=["B11", "B12", "B14"]),
             "hint": "Save the normal month first. After the three scenarios, click Summary and type B14 in the Result cells box.",
             "checks": [*map(saved, (RN, RQ, RB)), report("B14")],
             "solution": [*map(line, (RN, RQ, RB)), "Scenario summary of B14"]},
            {"type": "code", "title": "Project, part 7: rates and years",
             "html": "<p>The bank can still change the rate, and the friends can still change the years. Show the monthly payment for three rates and three loan lengths.</p><p>Type the formula in the corner, <strong>D2</strong>. Then make a Data Table in <strong>D2 to G5</strong>.</p>",
             "sheet": studio(DT, {k: v for k, v in RAXES.items() if k != "D2"}, "D2", "E3:G5", cols=7, target=["D2", *inner]),
             "hint": "The corner holds =B8. The years are along the top (B7), and the rates are down the side (B6).",
             "checks": [tried("E3:G5", "B7", "B6"), looks("E3:G5", [[m2(v) for v in r] for r in RTWO], "The nine payments are right")],
             "solution": ["D2: =B8", "Data Table D2:G5: row input B7, column input B6"]},
            {"type": "code", "title": "Project, part 8: bad news from the bank",
             "html": "<p>The rate goes up to <strong>9%</strong>.</p><ol><li>Change <strong>B6</strong> to 9%. Look at B8, B9 and B14.</li><li>Look at the scenario summary under the sheet. It still shows <strong>166.42</strong> for a normal month, so it is out of date. Make a new summary of <strong>B14</strong>.</li></ol><p>Can the friends still pay the loan in a normal month? And in a quiet month?</p>",
             "sheet": studio(["f4", "scen", "dtable"], RAXES | dtable("E3:G5", "B7", "B6"), "D2", "E3:G5", cols=7, open=["B6", "B11", "B12"], target=["B6", "B14"], state={"wi": {"scen": [RQ, RN, RB], "sum": ["B14"]}}),
             "hint": "Type 9% in B6. Then open the Scenario Manager, click Summary and use B14.",
             "checks": [val("B6", 0.09, label="B6 shows 9%", fail="B6 should show 9%. It shows {got}."), one("B9", pay(20000, .09, 48) * 48 - 20000, "The total interest is 3,889.64"), one("B14", left(RED, rate=9), "In a normal month, 152.30 is left"), report("B14", "The new summary uses the new rate")],
             "solution": ["B6: 9%", "Scenario summary of B14"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do the whole project again in Excel. For the scenarios and the Data Table, you need Excel for <strong>Windows or Mac</strong>, because Excel for the web does not have them.</li>"
                     "<li>Save your file and compare it with the model answer.</li></ol>"},
        ]}



def main():
    data = {"lessons": lessons() + what_if_lessons() + [project()]}
    balance(data["lessons"])
    used = [(t["word"], t["say"]) for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-6.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-6.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks")


if __name__ == "__main__":
    main()
