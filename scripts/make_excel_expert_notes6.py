"""Builds content/excel-expert/notes-6.json (Excel Expert, Section 6 notes). Run: python3 scripts/make_excel_expert_notes6.py  (after make_excel_expert_section6.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_expert_section6.py, and the lesson pictures. Its data (a made-up flower shop) is
different from the lessons'. Each practice solution is worked out by the page engine (needs node), and the results in "shows" must come out: they are worked out
in Python from the maths of a loan."""
import json
import subprocess
import sys
from math import ceil
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_expert_section6 import (XC, T, REM, PMT_BOX, NPER_BOX, TEXT_BOX, ZERO_BOX, SCEN_BOX, DT_BOX, BEYOND, SC, DT, PAY_F, INT_F, NEVER_F, OK_F, NPER_F, LABELS, WP,  # noqa: E402
                                        pay, months, save, m2, grid, at, list_sheet, loan_sheet, row_lines, plan, left, scen, line, dtable, rows_of)
from make_excel_advanced_section2 import table, filled, down  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LESSONS = {les["id"]: les for les in json.loads((XC / "section-6.json").read_text(encoding="utf-8"))["lessons"]}
JS = """const R=process.argv[1]+'/';for(const [n,f] of [['ExcelEntry','entry'],['ExcelTables','tables'],['ExcelTeam','team'],['ExcelArrays','arrays'],['ExcelFunctions','functions'],['ExcelAudit','audit'],['ExcelWhatIf','whatif'],['ExcelAdvanced','advanced']])globalThis[n]=require(R+'excel-'+f+'.js');const A=globalThis.ExcelAdvanced,X=require(R+'excel-course.js');
const i=JSON.parse(require('fs').readFileSync(0,'utf8')),d=A.solve(i.sheet,i.lines),s=d.sheets[0],h=X.makeSheet(s.cells,d.names),v={};
for(const k in s.cells)v[k]=X.fmtValue(h.value(k),s.fmts[k],s.cells[k]);
console.log(JSON.stringify({cells:s.cells,vals:v,wi:{scen:s.wi.scen.map(x=>({n:x.n,by:x.by.join(','),v:x.v})),sum:s.wi.sum}}))"""


def solve(sh, lines, shows=None):
    """The starter after its solution lines. shows: {"D2": "36"}, as the cells look on the page."""
    run = subprocess.run(["node", "-e", JS, str(ROOT / "js")], input=json.dumps({"sheet": sh, "lines": lines}), capture_output=True, text=True)
    if run.returncode:
        raise SystemExit(run.stderr)
    got = json.loads(run.stdout)
    for key, want in (shows or {}).items():
        assert got["vals"].get(key) == want, (key, got["vals"].get(key), want)
    return {k: v for k, v in sh.items() if k not in ("open", "target", "state")} | {"cells": got["cells"]} | ({"state": {"wi": got["wi"]}} if got["wi"]["scen"] else {})


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    solve(example[2], [], example[4])   # the results that the text talks about
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


P = "=PMT(B2/12,B3*12,-B1)"
COLD, BIKE = pay(6000, .05, 24), pay(4500, .06, 36)   # a cold room and a delivery bike
FLOWER = ["9000", "1000", "7%", "4", "120", "15", "1300"]   # a delivery car for the shop, and one month
FL = LABELS | {3: "Car", 11: "Flower orders", 12: "Price"}
GOOD, SLOW = scen("Spring", "B11:B12", 160, 16), scen("Winter", "B11:B12", 90, 14)
SHOP = [["Oak", "8%", "130"], ["Elm", "7%", "180"], ["Ash", "50%", "140"]]
LIM = {"G1": "Limits", "G2": "Loan", "H2": "3600", "G3": "Most a month", "H3": "150", "G4": "Most months", "H4": "36"}
OAK, ELM = ceil(months(3600, .08, 130)), ceil(months(3600, .07, 180))
assert months(3600, .5, 140) is None and OAK <= 36 and ELM <= 36
AXES = {"D2": "=B8", "E2": "2", "F2": "3", "G2": "4", "D3": "6%", "D4": "7%", "D5": "8%"}
INNER = [f"{c}{r}" for r in (3, 4, 5) for c in "EFG"]
VASE = rows_of(800, .09, 4)
SHORT = rows_of(1500, .12, 5)

CONCEPTS = [
    concept("pmt-loan-payments", "PMT: Loan Payments",
            "<p>PMT answers the question \"How much do I pay each month?\". Use it when every payment is the same.</p>",
            ["PMT", "Rate", "Number of payments", "Present value", "Interest"],
            ["Put the loan, the yearly rate and the years in their own cells.", "Divide the yearly rate by 12.", "Multiply the years by 12.", "Put a minus before the loan, so that the payment is positive.", "For the interest, take all the payments and subtract the loan."],
            PMT_BOX,
            ("A cold room for flowers", f"<p>A flower shop borrows <strong>6,000</strong> at 5% for 2 years. Click <strong>B4</strong> and <strong>B5</strong> and read the formulas.</p>",
             list_sheet([("Loan", "6000"), ("Yearly rate", "5%"), ("Years", "2"), ("Monthly payment", P), ("Total interest", "=B4*B3*12-B1")], ["B4", "B5"], "B4:B5"),
             [f"The payment is {m2(COLD)} a month.", f"The interest is 24 payments minus the loan: {m2(COLD * 24 - 6000)}."], {"B4": m2(COLD), "B5": m2(COLD * 24 - 6000)}),
            [("=PMT(B2,B3*12,-B1)", "The rate is yearly, but the payments are monthly.", "=PMT(B2/12,B3*12,-B1)"), ("=PMT(B2/12,B3*12,B1)", "The answer is negative, because Excel sees money that you pay.", "=PMT(B2/12,B3*12,-B1)")],
            [task("Easy", "A delivery bike", "<p>The shop borrows <strong>4,500</strong> at 6% for 3 years. In <strong>B4</strong>, work out the monthly payment as a positive number.</p>",
                  list_sheet([("Loan", "4500"), ("Yearly rate", "6%"), ("Years", "3"), ("Monthly payment", "")], ["B4"], "B4"), ["B4: " + P], f"<p>There are 36 payments of {m2(BIKE)}.</p>", {"B4": m2(BIKE)}),
             task("Medium", "Two years or three?", "<p>The bike loan can take 2 years or 3 years. Work out the payment in <strong>B4 and C4</strong> and the interest in <strong>B5 and C5</strong>.</p>",
                  grid({"A1": "Loan", "B1": "4500", "C1": "4500", "A2": "Yearly rate", "B2": "6%", "C2": "6%", "A3": "Years", "B3": "2", "C3": "3", "A4": "Monthly payment", "A5": "Total interest"}, 3, 7, {"A": 142, "B": 82, "C": 82}, "B4:C5", target=["B4", "C4", "B5", "C5"], bold=[]),
                  ["B4: " + P, "C4: =PMT(C2/12,C3*12,-C1)", "B5: =B4*B3*12-B1", "C5: =C4*C3*12-C1"], "<p>With 3 years, the shop pays less each month, but the interest is higher.</p>",
                  {"B4": m2(pay(4500, .06, 24)), "C4": m2(BIKE), "B5": m2(pay(4500, .06, 24) * 24 - 4500), "C5": m2(BIKE * 36 - 4500)})], (1, 2, 3, 4)),
    concept("nper-how-long-will-it-take", "NPER: How Long Will It Take?",
            "<p>NPER answers the question \"How many payments do I need?\". It works for a loan and for savings.</p>",
            ["NPER", "Money out", "ROUNDUP", "Future value"],
            ["Divide the yearly rate by 12.", "Type the monthly payment with a minus sign.", "For a loan, type the loan as the third part.", "For savings, type 0 as the third part and the goal as the fourth part.", "Round the answer up to a whole number."],
            NPER_BOX,
            ("Pay back the cold room", "<p>The flower shop can pay <strong>200</strong> a month for the loan of 6,000. Look at <strong>B4</strong> and <strong>B5</strong>.</p>",
             list_sheet([("Loan", "6000"), ("Yearly rate", "5%"), ("A month", "200"), ("Months", "=NPER(B2/12,-B3,B1)"), ("Payments", "=ROUNDUP(B4,0)")], ["B4", "B5"], "B4"),
             [f"NPER gives {months(6000, .05, 200):.2f} months.", "The shop needs 33 payments. The last one is smaller."], {"B4": f"{months(6000, .05, 200):.2f}", "B5": "33"}),
            [("=NPER(B2/12,B3,B1)", "The payment and the loan have the same sign, so the answer is wrong.", "=NPER(B2/12,-B3,B1)"), ("You read 32.1 as 32 payments.", "After 32 payments, there is still some money to pay.", "Use ROUNDUP: 33 payments.")],
            [task("Easy", "Save for new shelves", "<p>The shelves cost <strong>2,000</strong>. The shop saves <strong>150</strong> a month at 2% a year and starts with nothing. In <strong>B4</strong>, show the months as a whole number.</p>",
                  list_sheet([("Goal", "2000"), ("Yearly rate", "2%"), ("Save a month", "150"), ("Months", "")], ["B4"]), ["B4: =ROUNDUP(NPER(B2/12,-B3,0,B1),0)"], f"<p>NPER gives {save(2000, .02, 150):.2f}, so the shop needs 14 months.</p>", {"B4": "14"}),
             task("Medium", "How many years?", "<p>The shop saves <strong>300</strong> a month at 4% a year for a new shop window. It costs <strong>5,000</strong>. Show the months in <strong>B4</strong> as a whole number, and the years in <strong>B5</strong>.</p>",
                  list_sheet([("Goal", "5000"), ("Yearly rate", "4%"), ("Save a month", "300"), ("Months", ""), ("Years", "")], ["B4", "B5"], "B5"), ["B4: =ROUNDUP(NPER(B2/12,-B3,0,B1),0)", "B5: =B4/12"], f"<p>NPER gives {save(5000, .04, 300):.2f}, so 17 months. That is about 1.42 years.</p>", {"B4": "17", "B5": "1.42"})], (5, 6, 7, 8)),
    concept("forecast-with-if-and-nper", "Forecast with IF, AND and NPER",
            "<p>A forecast tells you before you sign: is this plan OK for us? Put the limits in cells and let Excel answer Yes or No.</p>",
            ["Forecast", "Limit", "Never paid off"],
            ["Put each limit in its own cell.", "Compare the payment with the first month's interest. If it is too small, show Never.", "If not, work out the months with NPER and ROUNDUP.", "Use AND to test the payment and the months.", "Put AND inside IF to show Yes or No."],
            TEXT_BOX,
            ("Three offers for 3,600", "<p>The flower shop looks at three loans. Click <strong>D4</strong> and <strong>E4</strong> and read the formulas.</p>",
             grid(table(["Offer", "Rate", "A month", "Months", "OK?"], SHOP) | LIM | filled("D", NEVER_F, 2, 4) | filled("E", OK_F, 2, 4), 8, 6, WP | {"A": 58}, target=["D4", "E4"]),
             [f"Oak takes {OAK} months and costs 130 a month, so it is OK.", "Elm is fast, but 180 is more than the limit of 150.", "Ash never ends: the first month's interest is 150, and the payment is only 140."], {"D2": str(OAK), "D3": str(ELM), "D4": "Never", "E2": "Yes", "E3": "No", "E4": "No"}),
            [("=IF(OR(C2<=$H$3,D2<=$H$4),\"Yes\",\"No\")", "OR says Yes when only one test is true.", "=IF(AND(C2<=$H$3,D2<=$H$4),\"Yes\",\"No\")"), ("You type 150 and 36 in every formula.", "A new limit means that you must change every formula.", "Put the limits in cells and lock them: $H$3, $H$4.")],
            [task("Easy", "Yes or No?", "<p>The months are ready. In <strong>E2</strong>, show <strong>Yes</strong> if the offer fits both limits, or <strong>No</strong>. Fill it down to E3.</p>",
                  grid(table(["Offer", "Rate", "A month", "Months", "OK?"], SHOP[:2]) | LIM | filled("D", NPER_F, 2, 3), 8, 5, WP | {"A": 58}, target=at("E", 2, 3)), down("E", OK_F, 2, 3), "<p>Oak passes both tests. Elm costs too much each month.</p>", {"E2": "Yes", "E3": "No"}),
             task("Challenge", "Never", "<p>One offer never ends, so D4 shows #NUM!. Change <strong>D2</strong> so that it shows <strong>Never</strong> when the payment does not cover the interest. Fill it down to D4.</p>",
                  grid(table(["Offer", "Rate", "A month", "Months"], SHOP) | {"G2": "Loan", "H2": "3600"} | filled("D", NPER_F, 2, 4), 8, 6, WP | {"A": 58}, target=["D2"], open=at("D", 2, 4)), down("D", NEVER_F, 2, 4), "<p>The first month's interest is $H$2*B2/12. For Ash, this is 150.</p>", {"D2": str(OAK), "D3": str(ELM), "D4": "Never"})], (9, 10, 11, 12)),
    concept("a-loan-table", "A Loan Table",
            "<p>A loan table shows what happens after every payment. You can see how the interest falls.</p>",
            ["Loan table", "Interest part", "Loan repaid", "End balance"],
            ["Work out the payment with PMT.", "Start the first row with the loan.", "Interest: the start times the yearly rate, divided by 12.", "Loan repaid: the payment minus the interest.", "End: the start minus the loan repaid. The next row starts with this number."],
            ZERO_BOX,
            ("Vases for the shop", "<p>The flower shop borrows <strong>800</strong> for vases and pays it back in 4 months. Compare <strong>C2</strong> with <strong>C5</strong>.</p>",
             loan_sheet(800, "9%", 4, 4, ["C2", "C5"]), [f"The interest falls from {m2(VASE[0][1])} to {m2(VASE[-1][1])}.", "The last end balance is 0.00, so the table is right."], {"C2": m2(VASE[0][1]), "C5": m2(VASE[-1][1]), "E5": "0.00"}),
            [("=B2*H2/12", "When you fill it down, H2 becomes H3.", "=B2*$H$2/12"), ("=B2-$H$3 for the end balance", "The whole payment does not repay the loan. One part is interest.", "=B2-D2")],
            [task("Easy", "One row", "<p>Finish the first month: type the formulas in <strong>C2, D2 and E2</strong>.</p>",
                  loan_sheet(800, "9%", 4, 0, ["C2", "D2", "E2"]), row_lines(2, 2), f"<p>The payment is {m2(sum(VASE[0][1:3]))}. The interest is {m2(VASE[0][1])}, and the rest repays the loan.</p>", {"C2": m2(VASE[0][1]), "D2": m2(VASE[0][2]), "E2": m2(VASE[0][3])}),
             task("Medium", "The whole table", "<p>A loan of <strong>1,500</strong> takes 5 months. Build the table in <strong>B2 to E6</strong>. In <strong>C7</strong>, add up the interest.</p>",
                  loan_sheet(1500, "12%", 5, 0, [f"{c}{r}" for r in range(2, 7) for c in "BCDE" if (c, r) != ("B", 2)] + ["C7"], {"A7": "Total"}), row_lines(2, 6) + ["C7: =SUM(C2:C6)"], "<p>The last end balance is 0.00. The total is all the interest that the shop pays.</p>", {"C2": "15.00", "E6": "0.00", "C7": m2(sum(r[1] for r in SHORT))})], (13, 14, 15)),
    concept("scenario-manager", "Scenario Manager",
            "<p>A scenario is a set of input values with a name. You can save many sets and show them one at a time.</p>",
            ["Scenario Manager", "Changing cells", "Show", "Scenario summary"],
            ["Give names to the input cells and to the result.", "Click Scenario Manager and Add. Save the starting numbers first.", "Add the other scenarios, with a name and values for each one.", "Select a scenario and click Show to see it in the sheet.", "Click Summary to compare them all."],
            SCEN_BOX,
            ("Spring and winter", "<p>The flower shop has two scenarios. Look at the summary under the sheet.</p>",
             plan("Flower shop", FL, FLOWER, SC, target=["B14"], open=["B11", "B12"], state={"wi": {"scen": [scen("Normal", "B11:B12", 120, 15), GOOD, SLOW], "sum": ["B14"]}}),
             [f"In spring, {m2(left(FLOWER, 160, 16))} is left.", f"In winter, the shop loses money: {m2(left(FLOWER, 90, 14))}."], {"B14": m2(left(FLOWER))}),
            [("You show a scenario, but you did not save the starting numbers.", "The starting numbers are gone.", "Save them as the first scenario."), ("You use an old summary after you change the costs.", "The summary holds typed numbers.", "Make a new summary.")],
            [task("Easy", "A slow winter", "<p>Save the numbers in the sheet as <strong>Normal</strong>. Then add <strong>Winter</strong> with 90 orders at 14 and show it. The changing cells are <strong>B11:B12</strong>.</p>",
                  plan("Flower shop", FL, FLOWER, SC, target=["B11", "B12"], open=["B11", "B12"]), [line(scen("Normal", "B11:B12", 120, 15)), line(SLOW), "Show scenario Winter"], "<p>In winter, B14 is negative. The shop needs some savings from the spring.</p>", {"B11": "90", "B14": m2(left(FLOWER, 90, 14))}),
             task("Medium", "A summary with names", "<p>Name <strong>B11</strong> <strong>Orders</strong> and <strong>B14</strong> <strong>Money_left</strong>. Then make a scenario summary of <strong>B14</strong>.</p>",
                  plan("Flower shop", FL, FLOWER, SC, names=True, target=["B11", "B14"], open=["B11", "B12"], state={"wi": {"scen": [GOOD, SLOW]}}), ["Name B11 as Orders", "Name B14 as Money_left", "Scenario summary of B14"], "<p>The summary shows the names in place of $B$11 and $B$14.</p>", {"B14": m2(left(FLOWER))})], (16, 17, 18, 19)),
    concept("data-tables", "Data Tables",
            BEYOND.format("A Data Table tries a whole list of values in one formula. You see all the answers together."),
            ["Data Table", "Column input cell", "Row input cell", "Corner cell"],
            ["Type the values down the left side, and along the top if you have two inputs.", "Put the formula in the corner. With one input in a column, put it one cell above the answers.", "Select the whole table, with the formula and the empty cells.", "Click Data Table and type the input cells.", "Check one answer that you know already."],
            DT_BOX,
            ("The delivery car", "<p>The shop borrows 8,000 for a car. The Data Table shows the payment for three rates and three loan lengths. Click <strong>F4</strong> and read the formula bar.</p>",
             plan("Flower shop", FL, FLOWER, DT, AXES | dtable("E3:G5", "B7", "B6"), "D2", "E3:G5", cols=7, target=["F4"]),
             [f"For 7% and 4 years, the answer is {m2(pay(8000, .07, 48))}, the same as in B8.", f"For 7% and 3 years, it is {m2(pay(8000, .07, 36))}."], {"G4": m2(pay(8000, .07, 48)), "F4": m2(pay(8000, .07, 36)), "B8": m2(pay(8000, .07, 48))}),
            [("You type the years in the column input cell, but they are along the top.", "Excel puts the years in the rate cell, and the answers are far too big.", "Values along the top go to the row input cell."), ("You select only the empty cells.", "Excel does not see the formula and the values.", "Select the whole table, with the corner.")],
            [task("Easy", "Three prices", "<p>What is left at a price of 14, 15 or 16? In <strong>E2</strong>, type <strong>=B14</strong>. Then make a Data Table in <strong>D2 to E5</strong>. The price is in B12.</p>",
                  plan("Flower shop", FL, FLOWER, DT, {"D3": "14", "D4": "15", "D5": "16"}, "E2:E5", cols=7, target=["E2", *at("E", 3, 5)]), ["E2: =B14", "Data Table D2:E5: column input B12"], "<p>The prices are in a column, so you need only the column input cell.</p>", {f"E{r}": m2(left(FLOWER, price=p)) for r, p in ((3, 14), (4, 15), (5, 16))}),
             task("Medium", "Orders and prices", "<p>The orders are down the side, and the prices are along the top. Show the money left. Type the formula in <strong>D2</strong> and make the Data Table in <strong>D2 to G5</strong>.</p>",
                  plan("Flower shop", FL, FLOWER, DT, {"E2": "14", "F2": "15", "G2": "16", "D3": "90", "D4": "120", "D5": "160"}, "D2", "E3:G5", cols=7, target=["D2", *INNER]), ["D2: =B14", "Data Table D2:G5: row input B12, column input B11"], "<p>The prices go to B12 and the orders go to B11. The answer for 120 orders at 15 is the same as in B14.</p>",
                  {f"{c}{r}": m2(left(FLOWER, o, p)) for r, o in ((3, 90), (4, 120), (5, 160)) for c, p in zip("EFG", (14, 15, 16))} | {"B14": m2(left(FLOWER))})], (20, 21, 22)),
]


def main():
    used = [(t["term"], t["say"]) for c in CONCEPTS for t in c["terms"]]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(r for c in CONCEPTS for r in c["remember"]) == sorted(REM[1:23]), "every approved card and Remember sentence is used once (23 is in the project)"
    out = {"title": "Section 6 Notes: Money and Forecasts",
           "summary": "Notes for Excel Expert Section 6: PMT, NPER, forecasts with IF and AND, loan tables, Scenario Manager and Data Tables.",
           "concepts": CONCEPTS}
    (XC / "notes-6.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-6.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
