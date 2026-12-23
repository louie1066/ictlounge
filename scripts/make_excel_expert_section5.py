"""Builds content/excel-expert/section-5.json (Excel Expert, Section 5 Find and Fix Errors). Run: python3 scripts/make_excel_expert_section5.py
Diagrams: scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: js/excel-audit.js.
Notes page: make_excel_expert_notes5.py. Practice files: make_excel_expert_practice.py 5.

All data is original (a made-up launderette, and Starlight Costume Hire). The key word cards (T) and Remember sentences (REM) are as Mark approved them on
23 Dec 2026 (claude/excel-expert-section5-proposal.md): do not reword them.
Checked on 23 Dec 2026. Microsoft support: "Display the relationships between formulas and cells" (blue and red arrows, next level, when arrows go away),
"Detect formula errors in Excel" (triangle in the top left corner, the rules, Ignore Error, Evaluate, Step In, one watch for each cell, Watch Window columns),
"Remove or allow a circular reference in Excel" (status bar, 0 or the last value, the warning, iterative calculation: 100 times, off is best). Evaluate Formula is
for Windows only: sumproduct.com and Microsoft community answers. A formula with an empty cell gives a BLUE arrow from that cell; only a cell with an error gives a red one."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix, text  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import sheet, balance  # noqa: E402
from make_excel_advanced_section2 import table, down, filled  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Precedent": ("A cell that a formula uses.", "=B2*C2 uses B2 and C2", None),
    "Dependent": ("A cell with a formula that uses this cell.", "D2 depends on B2", None),
    "Tracer arrow": ("A line that shows which cells feed a formula. Blue is fine, red leads to an error.", "Formulas > Trace Precedents", None),
    "Remove Arrows": ("Clears all the arrows from the sheet.", "Formulas > Remove Arrows", None),
    "Evaluate Formula": ("Works out a formula one step at a time.", "Formulas > Evaluate Formula", None),
    "Underlined part": ("The part that Excel works out next.", "(B2+C2)*D2", "(B2+C2)"),
    "Step In": ("Opens the formula inside the underlined cell. Step Out goes back.", "Step In", None),
    "Restart": ("Starts the steps again from the beginning.", "Restart", None),
    "Green triangle": ("A small mark in the top left corner of a cell. Excel thinks something may be wrong.", "Click the cell, then the warning sign", None),
    "Inconsistent formula": ("A formula that does not match the ones beside it.", "=B3*C3, =B4+C4, =B5*C5", "=B4+C4"),
    "Omits adjacent cells": ("A total that misses a number next to its range.", "=SUM(B2:B8) when B9 has a number", None),
    "Number stored as text": ("Digits that Excel treats as a word.", "Convert to Number", None),
    "Ignore Error": ("Removes the triangle when the cell is right.", "Ignore Error", None),
    "Watch Window": ("A small box that shows chosen cells while you work somewhere else.", "Formulas > Watch Window", None),
    "Watch": ("One line in the box: the sheet, cell, value and formula.", "Orders, D20, 164.50, =SUM(D2:D19)", None),
    "Add Watch": ("Puts the cells you choose in the box.", "Add Watch > Add", None),
    "Delete Watch": ("Takes a line out of the box. The cell does not change.", "Delete Watch", None),
    "Circular reference": ("A formula that uses its own cell.", "=SUM(B2:B10) typed in B10", None),
    "Indirect loop": ("Two or more formulas that need each other.", "A1: =B1 and B1: =A1", None),
    "Status bar": ("The strip at the bottom of the window. It names a cell in the loop.", "Circular References: B10", None),
    "Iterative calculation": ("A setting that lets Excel repeat a loop. It is off unless you turn it on.", "File > Options > Formulas", None),
}
REM = [None,
       "Precedents come before the formula. Dependents come after it.",
       "Click Trace Precedents again to go one level further back.",
       "Arrows disappear when you change the formula. Trace it again to check your work.",
       "Before you delete a cell, use Trace Dependents to see which formulas need it.",
       "Evaluate Formula works on one cell at a time.",
       "It only shows the steps. It does not change your formula.",
       "Watch the order: brackets first, then * and /, then + and -.",
       "Excel for Mac does not have Evaluate Formula. Work out one part of the formula in an empty cell instead.",
       "A green triangle is a warning. The cell can still be right.",
       "No triangle does not mean no mistake. Excel only checks its own rules.",
       "SUM leaves out numbers in cells that are stored as text.",
       "Read the formula before you choose Ignore Error.",
       "Watch the totals that matter most, then change the numbers.",
       "Each cell can have only one watch.",
       "The Watch Window can show cells from different sheets together.",
       "Give important cells a name. The Watch Window shows it.",
       "A total must never include its own cell.",
       "The cell often shows 0, but it can also show an old answer. Do not trust it.",
       "The warning may appear only once. After that, look at the status bar.",
       "Leave iterative calculation off, or Excel will not warn you about loops.",
       "Fix one mistake at a time, and check the totals after each one.",
       "Tools find some mistakes. You must still ask: does this answer make sense?"]


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt, w=640, h=480):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": w, "height": h}


# ---------- "In Excel" boxes ----------
TRACE_BOX = {"path": "Formulas > Formula Auditing > Trace Precedents", "note": "In Excel, you can double-click an arrow to jump to the cell at the other end."}
DEP_BOX = {"path": "Formulas > Formula Auditing > Trace Dependents", "note": "If the formula is on another sheet, you see a black arrow and a small picture of a sheet."}
ERROR_BOX = {"path": "Formulas > Error Checking > Trace Error", "note": "Trace Error draws the arrows back to the first cell with an error in one click."}
EVAL_BOX = {"path": "Formulas > Formula Auditing > Evaluate Formula", "note": "Excel takes one more click to remove a pair of brackets. The answer is the same."}
MAC_BOX = {"mouse": "On a Mac, copy one part of the formula, such as <strong>=B2+B3</strong>, into an empty cell. Look at the answer, and then clear the cell again.", "note": "Trace Precedents, green triangles and the Watch Window do work in Excel for Mac."}
IF_BOX = {"mouse": "In Excel, the part that IF does not need can show <strong>#N/A</strong> in the Evaluate Formula box. This is not a mistake."}
TRI_BOX = {"mouse": "To change many cells at once, select them all first. Start with a cell that has a triangle. Then click the warning sign.", "note": "You can also type the number again."}
CHECK_BOX = {"path": "Formulas > Formula Auditing > Error Checking", "note": "Error Checking goes from one triangle to the next, like a spelling check."}
IGNORE_BOX = {"path": "File > Options > Formulas > Reset Ignored Errors", "note": "This button brings back the triangles that you ignored."}
RULES_BOX = {"path": "File > Options > Formulas > Error checking rules", "note": "On a Mac: Excel > Preferences > Error Checking."}
WATCH_BOX = {"path": "Formulas > Formula Auditing > Watch Window", "note": "In Excel, the box floats over the sheet, and you can drag it to an edge of the window. On our page, it is under the sheet."}
SHEETS_BOX = {"mouse": "In Excel, double-click a line in the Watch Window to go to its cell. On our page, click the name of the cell.", "note": "You can watch cells in another workbook too, but only while that workbook is open."}
NAME_BOX = {"mouse": "In Excel, click a line in the Watch Window first, and then <strong>Delete Watch</strong>. On our page, each line has its own button."}
LOOP_BOX = {"path": "Formulas > Error Checking > Circular References", "note": "This list shows the cells in the loop. Click one to go to it."}
STATUS_BOX = {"mouse": "If the status bar shows only <strong>Circular References</strong>, with no cell, the loop is on another sheet."}
ITER_BOX = {"path": "File > Options > Formulas > Enable iterative calculation", "note": "On a Mac: Excel > Preferences > Calculation. If it is on, Excel repeats a loop up to 100 times."}
BEYOND = "<p><span class=\"xl-beyond\">Beyond the exam</span> {}</p>"


# ---------- Sheets and checks ----------
TR, EV, ER, WA, LO = "trace", "steps", "errors", "watch", "loops"


def grid(cells, cols, rows, widths, *adv, **kw):
    heads = [k for k in cells if k[1:] == "1" and not cells[k].startswith("=")]
    if WA in adv and "other" not in kw and "names" not in kw:
        kw["state"] = {"tab": "Orders"} | kw.get("state", {})   # the Watch Window shows this name
    return sheet(cells, cols, rows, widths=widths, **({"adv": list(adv), "bold": heads} | kw))


def shows(cells, rows, label, **kw):
    return fix(chk("values", cells, label, "{got}.", is_=[[v] for v in rows], **kw))


def traced(cell, way, label, levels=1):
    return chk("traced", cell, label, "{got}.", dir=way, levels=levels)


def clean(cells, label):
    return chk("no_triangle", cells, label, "{got}.")


def watching(cells, label):
    return fix(chk("watching", "A1", label, "{got}.", is_=cells))


NO_LOOP = chk("no_loop", "A1", "There is no circular reference", "The status bar still shows {got}.")


def at(letter, a, b):
    return [f"{letter}{r}" for r in range(a, b + 1)]


# ---------- Data (all made up): a launderette ----------
OH = ["Order", "Kilos", "Price", "Ironing"]
ORD = [["901", "4", "3", "2"], ["902", "6", "3", "0"], ["903", "5", "4", "6"], ["904", "8", "3", "4"], ["905", "3", "4", "0"]]
TOT = [int(k) * int(p) + int(i) for _, k, p, i in ORD]
assert TOT == [14, 18, 26, 28, 12] and sum(TOT) == 98
WO = {"A": 58, "B": 56, "C": 56, "D": 68, "E": 62, "F": 74, "G": 22, "H": 74}
TF, BF = "=B{r}*C{r}+D{r}", "=E{r}+$H$2"
SUMMED = {"E1": "Total", "A7": "All", "E7": "=SUM(E2:E6)"} | filled("E", TF, 2, 6)
BAGS = SUMMED | {"F1": "With bag", "H1": "Bag", "H2": "1", "F7": "=SUM(F2:F6)"} | filled("F", BF, 2, 6)

KG = [4, 4, 2, 4, 6, 3, 2, 5, 4, 3, 2, 6, 3, 4, 2, 3, 2, 3]   # the long list: 18 orders in rows 2 to 19
PR = [2.5 if n % 3 else 3 for n in range(18)]
LONG = [[str(921 + n), str(k), str(p)] for n, (k, p) in enumerate(zip(KG, PR))]
KG_TOTAL = sum(k * p for k, p in zip(KG, PR))
assert KG_TOTAL == 164.5, KG_TOTAL

# Project: Starlight Costume Hire (approved 23 Dec 2026)
HIRE_HEAD = ["Booking", "Costume", "Days", "Per day", "Extras"]
HIRE = [["801", "Astronaut", 3, 24, 0], ["802", "Dragon", 5, 30, 12], ["803", "Pirate", 6, 24, 8], ["804", "Robot", 2, 30, 0],
        ["805", "Wizard", 7, 24, 15], ["806", "Knight", 4, 36, 10], ["807", "Mermaid", 8, 30, 0], ["808", "Vampire", 5, 24, 7]]
COST = [d * p + e for _, _, d, p, e in HIRE]
assert COST == [72, 162, 152, 60, 183, 154, 240, 127] and sum(COST) == 1150 and sum(h[2] for h in HIRE) == 40
RIGHT = table(HIRE_HEAD, [[str(v) for v in h] for h in HIRE]) | {"F1": "Cost", "G1": "Deposit", "H1": "Balance", "A10": "Total", "C10": "=SUM(C2:C9)", "F10": "=SUM(F2:F9)", "G10": "=SUM(G2:G9)", "H10": "=SUM(H2:H9)",
         "J1": "Summary", "J2": "Deposit rate", "K2": "25%", "J3": "Cleaning costs", "K3": "310", "J4": "Partners", "K4": "4", "J6": "Total cost", "K6": "=F10", "J7": "Total days", "K7": "=C10",
         "J8": "Average per day", "K8": "=K6/K7", "J9": "Each partner gets", "K9": "=(K6-K3)/K4"} | filled("F", "=C{r}*D{r}+E{r}", 2, 9) | filled("G", "=F{r}*$K$2", 2, 9) | filled("H", "=F{r}-G{r}", 2, 9)
SLIPS = {"C4": "'6", "F6": "=C6*D6", "F10": "=SUM(F2:F8)", "G5": "20", "H10": "=SUM(H2:H10)", "K8": "=K6/K5", "K9": "=K6-K3/K4"}   # in the order of the project
WH = {"A": 78, "B": 86, "C": 50, "D": 70, "E": 62, "F": 74, "G": 74, "H": 74, "I": 18, "J": 142, "K": 80}
MONEY = {k: {"nf": "number", "dp": 2, "sep": True} for k in [*at("F", 2, 10), *at("G", 2, 10), *at("H", 2, 10), "K6", "K8", "K9"]}


def hire(fixed, target, watch=("F10", "K9"), **kw):
    """The broken workbook after the first mistakes are fixed. fixed: how many."""
    left = dict(list(SLIPS.items())[fixed:])
    return grid(RIGHT | left, 11, 11, WH, TR, EV, ER, WA, LO, open=target, target=target, fmt=MONEY, state={"watch": list(watch), "tab": "Hire"}, bold=[*[f"{c}1" for c in "ABCDEFGHJ"], "A10"], **kw)


def lessons():
    out = []

    # ---------- Lesson 1: Trace Precedents and Dependents ----------
    power = {"A1": "One week", "B1": "Value", "A2": "Electricity", "B2": "84", "A3": "Water", "B3": "36", "A4": "Loads", "A5": "Cost per load", "B5": "=(B2+B3)/B4", "A6": "Profit per load", "B6": "2", "A7": "Price per load", "B7": "=B5+B6"}
    WP = {"A": 124, "B": 74, "C": 40}
    out.append({
        "id": "trace-precedents-and-dependents", "title": "Trace Precedents and Dependents",
        "summary": "Draw arrows that show where a number comes from and which formulas need it, and follow a red arrow back to a problem.",
        "steps": [
            {"type": "learn", "title": "Where does this number come from?",
             "html": "<p>A launderette washes clothes by the kilo. This sheet has a total for each order. You did not make the sheet, so first you want to see how it works.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>E2</strong>. Then click <strong>Trace Precedents</strong>.</li><li>Three arrows show that E2 uses B2, C2 and D2.</li><li>Click <strong>E7</strong> and click <strong>Trace Precedents</strong> two times.</li></ol>",
             "terms": [term("Precedent"), term("Tracer arrow")],
             "image": img("trace-precedents-arrows", "Arrows go from the cells B2, C2 and D2 to the formula in E2. These three cells are the precedents of E2"),
             "sheet": grid(table(OH, ORD) | SUMMED, 5, 8, WO, TR, target=["E2", "E7"]),
             "excel": TRACE_BOX,
             "after": "<p>The first click shows a blue box around E2:E6 and one arrow to E7. The second click shows the cells that E2 to E6 use.</p>",
             "cheat": [{"code": "Formulas > Trace Precedents", "say": "Arrows from the cells that this formula uses"}],
             "remember": rem(2)},
            {"type": "learn", "title": "Who needs this cell?",
             "html": "<p>Each customer can buy a bag. The price of a bag is in <strong>H2</strong>. What happens to the sheet if you delete it?</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>H2</strong>. Then click <strong>Trace Dependents</strong>. Five formulas use this cell.</li><li>Click <strong>Trace Dependents</strong> again. The total in F7 needs it too.</li><li>Click <strong>Remove Arrows</strong>.</li></ol>",
             "terms": [term("Dependent"), term("Remove Arrows")],
             "image": img("precedents-or-dependents", "One cell in the middle, E2. On the left are its precedents B2 and C2. On the right are its dependents F2 and E7"),
             "sheet": grid(table(OH, ORD) | BAGS, 8, 8, WO, TR, target=["H2"], bold=[*[f"{c}1" for c in "ABCDEFH"], "A7"]),
             "excel": DEP_BOX,
             "after": "<p>If you delete H2, all these answers change. Now you know that before it happens.</p>",
             "cheat": [{"code": "Formulas > Trace Dependents", "say": "Arrows to the formulas that use this cell"}],
             "remember": rem(1, 4)},
            {"type": "quiz", "ask": "D5 holds =B5*C5. Which sentence is right?",
             "options": ["B5 is a precedent of D5", "B5 is a dependent of D5", "D5 is a precedent of B5", "D5 has no precedents"], "answer": 0, "explain": "The formula in D5 uses B5, so B5 comes before it. B5 is a precedent."},
            {"type": "learn", "title": "Follow the red arrow",
             "html": "<p>The price in <strong>B7</strong> shows an error. The formula in B7 is right, so the problem must come from another cell.</p>"
                     "<ol><li>Click <strong>B7</strong> and click <strong>Trace Precedents</strong>. A red arrow comes from B5: B5 has an error too.</li><li>Click <strong>Trace Precedents</strong> again. B5 uses B2, B3 and B4. B4 is empty!</li><li>Type <strong>40</strong> in <strong>B4</strong>.</li><li>Now the shop wants more profit. Change B7 to <strong>=B5+B6*2</strong>. What happens to the arrows to B7?</li></ol>",
             "image": img("follow-the-red-arrow", "B7 shows #DIV/0!. A red arrow leads back to B5, which has the same error. B5 divides by B4, and B4 is empty"),
             "sheet": grid(power, 3, 8, WP, TR, open=["B4", "B7"], target=["B4"]),
             "excel": ERROR_BOX,
             "after": "<p>With 40 loads, one load costs 3 and the price is 5. When you change the formula in B7, its arrows go. The other arrows stay.</p>",
             "remember": rem(3)},
            {"type": "quiz", "title": "Predict the arrows", "ask": "C2 holds =A2+B2, and E2 holds =C2*D2. You click E2 and click Trace Precedents one time. Where do the arrows start?",
             "options": ["C2 and D2", "A2 and B2", "A2, B2, C2 and D2", "Only C2"], "answer": 0, "explain": "The first click shows the cells in the formula of E2. A second click shows A2 and B2 too."},
            {"type": "fill", "ask": "Fill in the gaps.",
             "code": ["To see where a number comes from: Trace [[Precedents]]", "To see which formulas need a cell: Trace [[Dependents]]", "An arrow that leads to an error is [[red]]", "To clear the sheet: [[Remove Arrows]]"], "extra": ["blue", "Undo"],
             "explain": "Precedents come before the formula, and dependents come after it."},
            {"type": "code", "title": "Your turn: two levels",
             "html": "<p>The manager asks how the big total in <strong>F7</strong> is made.</p><p>Show the arrows for the <strong>precedents</strong> of F7. Show <strong>two levels</strong>.</p>",
             "sheet": grid(table(OH, ORD) | BAGS, 8, 8, WO, TR, target=["F7"], bold=[*[f"{c}1" for c in "ABCDEFH"], "A7"]),
             "hint": "Click F7. Click Trace Precedents. Click it again.",
             "checks": [traced("F7", "precedents", "F7 has arrows from its precedents, two levels", 2)],
             "solution": ["Trace precedents F7 x2"]},
            {"type": "code", "title": "Your turn: which cell can go?",
             "html": "<p>There are two bag prices, in <strong>H2</strong> and <strong>H3</strong>. One of them is old, and no formula needs it.</p><ol><li>Use <strong>Trace Dependents</strong> on both cells. Leave the arrows on the sheet.</li><li>Delete the price that no formula uses.</li></ol>",
             "sheet": grid(table(OH, ORD) | BAGS | {"H2": "2", "H3": "1"} | filled("F", "=E{r}+$H$3", 2, 6), 8, 8, WO, TR, open=["H2", "H3"], target=["H2", "H3"], bold=[*[f"{c}1" for c in "ABCDEFH"], "A7"]),
             "hint": "Click H2 and click Trace Dependents. Then do the same with H3. Click the cell with no arrows and press Delete.",
             "checks": [traced("H3", "dependents", "The arrows from H3 show"), fix(text("H2", "")), val("H3", 1), val("F7", 103)],
             "solution": ["Trace dependents H3", "H2: "]},
            {"type": "code", "title": "Find the mistake: the wrong cell",
             "html": "<p>One order in column F is wrong. Its formula looks at the wrong cell, but you do not see an error code.</p><ol><li>Click <strong>H2</strong> and click <strong>Trace Dependents</strong>. Which cell in column F has no arrow?</li><li>Fix that formula.</li></ol>",
             "sheet": grid(table(OH, ORD) | BAGS | {"H3": "9", "F4": "=E4+$H$3"}, 8, 8, WO, TR, open=["F4"], target=["H2"], bold=[*[f"{c}1" for c in "ABCDEFH"], "A7"]),
             "hint": "The arrows go to F2, F3, F5 and F6. Compare the formula in F4 with the one in F3.",
             "checks": [val("F4", 27, True), chk("uses_ref", "F4", "F4 uses $H$2", "F4 should use $H$2. It holds {got}.", refs=["$H$2"]), val("F7", 103, True)],
             "solution": ["Trace dependents H2", "F4: =E4+$H$2"]},
        ]})

    # ---------- Lesson 2: Evaluate Formula ----------
    iron = [["911", "3", "2", "4"], ["912", "1", "5", "4"], ["913", "2", "2", "6"]]
    IH = ["Order", "Shirts", "Skirts", "Each", "Total"]
    WI = {"A": 58, "B": 60, "C": 60, "D": 56, "E": 62, "F": 24, "G": 70}
    chain = {"A1": "One day", "B1": "Value", "A2": "Morning", "B2": "6", "A3": "Evening", "B3": "4", "A4": "Loads", "B4": "=B2+B3", "A5": "Price", "B5": "5", "A6": "Costs", "B6": "18", "A7": "Profit", "B7": "=B4*B5-B6"}
    out.append({
        "id": "evaluate-formula", "title": "Evaluate Formula",
        "summary": "Go through a formula one step at a time, see what Excel works out first, and find the step that goes wrong.",
        "steps": [
            {"type": "learn", "title": "One step at a time",
             "html": "<p>The launderette irons clothes too. Every shirt and skirt costs the same. A long formula gives one answer, but you cannot see how Excel gets there. Now you can.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>E2</strong> and click <strong>Evaluate Formula</strong>.</li><li>Look at the underlined part. Click <strong>Evaluate</strong>. A number takes its place.</li><li>Click <strong>Evaluate</strong> until you see the answer.</li></ol>",
             "terms": [term("Evaluate Formula"), term("Underlined part")],
             "image": img("evaluate-step-by-step", "The formula (B2+C2)*D2 in steps. First (3+2)*D2, then 5*D2, then 5*4, and the answer is 20"),
             "sheet": grid(table(IH, iron) | filled("E", "=(B{r}+C{r})*D{r}", 2, 4), 5, 6, WI, EV, target=["E2"]),
             "excel": EVAL_BOX,
             "after": "<p>Excel works out B2+C2 first, because of the brackets. The formula in E2 is still the same.</p>",
             "cheat": [{"code": "Formulas > Evaluate Formula", "say": "Works out a formula one step at a time"}],
             "remember": rem(5, 6)},
            {"type": "learn", "title": "Which part comes first?",
             "html": "<p>Two people wrote a formula for the same order. E2 has brackets, and E3 has no brackets. Only one is right.</p>"
                     "<ol><li>Evaluate <strong>E2</strong>. What is the first sum?</li><li>Close the box and evaluate <strong>E3</strong>. What is the first sum now?</li></ol>",
             "image": img("order-of-calculation", "With brackets, (3+2)*4 gives 5*4, which is 20. Without brackets, 3+2*4 gives 3+8, which is 11"),
             "sheet": grid(table(IH, [iron[0], iron[0]]) | {"E2": "=(B2+C2)*D2", "E3": "=B3+C3*D3"}, 5, 5, WI, EV, target=["E2", "E3"]),
             "excel": {"mouse": "If you are not sure about the order, add brackets. They never hurt, and they help other people to read your formula.", "note": "Powers, such as 3^2, come before * and /."},
             "after": "<p>In E3, Excel multiplies first: 2*4 is 8. Then it adds 3, and the answer is 11. The right answer is 20.</p>",
             "remember": rem(7)},
            {"type": "quiz", "title": "Predict the step", "ask": "B2 is 10, C2 is 6 and D2 is 2. You evaluate =B2-C2/D2. Which sum does Excel do first?",
             "options": ["6/2", "10-6", "10-2", "10/2"], "answer": 0, "explain": "There are no brackets, so / comes before -. Then 10-3 gives 7."},
            {"type": "learn", "title": "Look inside a cell",
             "html": "<p>The formula for the profit in <strong>B7</strong> uses B4. But B4 is a formula too. You can go inside it.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>B7</strong> and click <strong>Evaluate Formula</strong>. B4 is underlined.</li><li>Click <strong>Step In</strong>. You see the formula of B4 on a new line.</li><li>Click <strong>Evaluate</strong> a few times, or click <strong>Step Out</strong> to go back.</li><li>Go on to the end. Then click <strong>Restart</strong>.</li></ol>",
             "terms": [term("Step In"), term("Restart")],
             "image": img("step-in-step-out", "The formula of B7 is B4*B5-B6. Step In opens the formula of B4, which is B2+B3. Step Out goes back with the answer 10"),
             "sheet": grid(chain, 3, 8, WP, EV, target=["B7"]),
             "excel": MAC_BOX,
             "after": "<p>B4 gives 10 loads. Then 10*5-18 gives 32.</p>",
             "remember": rem(8)},
            {"type": "learn", "title": "IF goes only one way",
             "html": "<p>Orders over 5 kilos cost 3 for each kilo. Smaller orders cost 4 for each kilo.</p>"
                     "<ol><li>Evaluate <strong>C2</strong>. Excel checks the test first. It is <strong>TRUE</strong>.</li><li>Then Excel works out only the first answer, B2*3.</li><li>Evaluate <strong>C3</strong>. Which part does Excel use now?</li></ol>",
             "image": img("if-goes-one-way", "IF asks if B2 is more than 5. If TRUE, Excel works out B2*3. If FALSE, it works out B2*4. It never does both"),
             "sheet": grid(table(["Order", "Kilos", "Price"], [["914", "8"], ["915", "3"]]) | filled("C", "=IF(B{r}>5,B{r}*3,B{r}*4)", 2, 3), 4, 5, WI, EV, target=["C2", "C3"]),
             "excel": IF_BOX,
             "after": "<p>C2 shows 24, and C3 shows 12. This is a good way to check a long IF.</p>"},
            {"type": "fill", "ask": "B2 is 20, C2 is 4 and D2 is 3. Fill in the steps of =B2-C2*D2.",
             "code": ["20-[[C2]]*D2", "20-4*[[D2]]", "20-[[12]]", "[[8]]"], "extra": ["16", "48"],
             "explain": "4*3 comes first and gives 12. Then 20-12 gives 8."},
            {"type": "code", "title": "Your turn: go to the end",
             "html": "<p>The total in <strong>E2</strong> is the washing plus the ironing.</p><ol><li>Evaluate <strong>E2</strong> to the end.</li><li>One step has two multiplications done and only the + left. Type the <strong>second</strong> number of that sum in <strong>G2</strong>.</li></ol>",
             "sheet": grid({"A1": "Order", "B1": "Kilos", "C1": "Price", "D1": "Shirts", "E1": "Total", "G1": "Answer", "A2": "916", "B2": "7", "C2": "3", "D2": "6", "E2": "=B2*C2+D2*2"}, 7, 4, WI, EV, target=["E2", "G2"]),
             "hint": "Click Evaluate until the formula shows only two numbers and a +.",
             "checks": [chk("evaluated", "E2", "You went through all the steps of E2", "{got}."), val("G2", 12)],
             "solution": ["Evaluate E2", "G2: 12"]},
            {"type": "code", "title": "Find the mistake: a fair share",
             "html": "<p>Two owners share the profit. The profit is the income minus the costs. Each owner gets half.</p><p>B5 says that each owner gets <strong>460</strong>, but that is nearly all the income. Evaluate <strong>B5</strong>. What does Excel work out first? Fix the formula.</p>",
             "sheet": grid({"A1": "One week", "B1": "Value", "A2": "Income", "B2": "500", "A3": "Costs", "B3": "80", "A4": "Owners", "B4": "2", "A5": "Each owner", "B5": "=B2-B3/B4"}, 3, 6, WP, EV, open=["B5"], target=["B5"]),
             "hint": "Excel divides the costs by 2 first. Put brackets around the part that must come first.",
             "checks": [val("B5", 210, True), chk("uses_refs", "B5", "B5 uses the cells, not typed numbers", "B5 should use B2, B3 and B4. It has {got}.", min=3)],
             "solution": ["Evaluate B5", "B5: =(B2-B3)/B4"]},
            {"type": "code", "title": "Find the mistake: where does #VALUE! start?",
             "html": "<p>Order 919 shows <strong>#VALUE!</strong>. Evaluate <strong>E4</strong>. One of its cells holds a word, not a number.</p><p>Fix that cell. The order has <strong>4</strong> kilos.</p>",
             "sheet": grid(table(OH, [["917", "5", "3", "2"], ["918", "2", "4", "0"], ["919", "four", "3", "6"]]) | {"E1": "Total"} | filled("E", TF, 2, 4), 5, 6, WO, EV, open=["B4"], target=["E4", "B4"]),
             "hint": "In the box, a word has quotation marks: \"four\".",
             "checks": [val("B4", 4), val("E4", 18, True)],
             "solution": ["Evaluate E4", "B4: 4"]},
        ]})

    # ---------- Lesson 3: Error Checking Rules ----------
    kilo = {"A7": "All", "B7": "=SUM(B2:B6)"}
    halfp = SUMMED | {"E4": "=(B4*C4+D4)/2"}
    out.append({
        "id": "error-checking-rules", "title": "Error Checking Rules",
        "summary": "Read the green triangles, fix the four most common problems, and learn what Excel cannot see.",
        "steps": [
            {"type": "learn", "title": "The green triangle",
             "html": "<p>The kilos add up to 26, but <strong>B7</strong> shows 21. Look at <strong>B4</strong>. It has a green triangle.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>B4</strong>. A yellow warning sign shows beside it.</li><li>Click the sign. Excel says <strong>Number Stored as Text</strong>.</li><li>Choose <strong>Convert to Number</strong>. Look at B7.</li></ol>",
             "terms": [term("Green triangle"), term("Number stored as text")],
             "image": img("green-triangle-and-sign", "A cell with 5 and a green triangle in its top left corner. The warning sign opens a menu: Number Stored as Text, Convert to Number, Ignore Error"),
             "sheet": grid(table(["Order", "Kilos"], [o[:2] for o in ORD]) | kilo | {"B4": "'5"}, 4, 8, WO | {"C": 80}, ER, open=["B4"], target=["B4"]),
             "excel": TRI_BOX,
             "after": "<p>B7 shows 26 now. The number also moves to the right side of its cell, where numbers normally are.</p>",
             "cheat": [{"code": "Click the cell, then the warning sign", "say": "Shows what a green triangle means, and a quick fix"}],
             "remember": rem(11)},
            {"type": "learn", "title": "Not like its neighbours",
             "html": "<p>Every total in column E is kilos × price + ironing. One formula is different.</p><!--term-->"
                     "<ol><li>Find the green triangle and click its cell. Click the warning sign.</li><li>Choose <strong>Copy Formula from Above</strong>.</li></ol>",
             "terms": [term("Inconsistent formula")],
             "image": img("inconsistent-formula", "Three formulas in a column. The first and the last are B3*C3+D3 and B5*C5+D5. The one in the middle is B4*C4, so it does not match"),
             "sheet": grid(table(OH, ORD) | SUMMED | {"E4": "=B4*C4"}, 5, 8, WO, ER, open=["E4"], target=at("E", 2, 6)),
             "excel": CHECK_BOX,
             "after": "<p>Order 903 paid 20 before. With the ironing, it pays 26.</p>"},
            {"type": "learn", "title": "A total that is too short",
             "html": "<p>Somebody added order 905 at the end of the list. The total in <strong>E7</strong> did not grow.</p><!--term-->"
                     "<ol><li>Click <strong>E7</strong> and click the warning sign.</li><li>Choose <strong>Update Formula to Include Cells</strong>.</li><li>Read the new formula in the formula bar.</li></ol>",
             "terms": [term("Omits adjacent cells")],
             "image": img("total-misses-a-cell", "The total adds up only the first four numbers. The fifth number is next to the range but outside it"),
             "sheet": grid(table(OH, ORD) | SUMMED | {"E7": "=SUM(E2:E5)"}, 5, 8, WO, ER, open=["E7"], target=["E7"]),
             "excel": {"mouse": "Check the new range before you go on. Excel can also add a number above the range, such as a year in the heading.", "note": "An Excel Table grows by itself, so it does not have this problem. See <a href=\"excel-tables.html\">Excel Tables</a>."},
             "after": "<p>The total changes from 86 to 98.</p>"},
            {"type": "quiz", "ask": "C2 to C9 hold numbers. C10 holds =SUM(C2:C8) and has a green triangle. Why?",
             "options": ["The total leaves out C9", "C10 uses its own cell", "The numbers are stored as text", "SUM needs commas, not a colon"], "answer": 0, "explain": "C9 has a number and is next to the range, but the range stops at C8."},
            {"type": "learn", "title": "Sometimes Excel is wrong",
             "html": "<p>Order 903 is for a children's hospital. The hospital pays <strong>half price</strong>, so its formula must be different.</p><!--term-->"
                     "<ol><li>Click <strong>E4</strong> and read the formula. It is right.</li><li>Click the warning sign and choose <strong>Ignore Error</strong>.</li></ol>",
             "terms": [term("Ignore Error")],
             "image": img("fix-it-or-ignore-it", "A green triangle leads to a question: is the formula right? If yes, choose Ignore Error. If no, fix it"),
             "sheet": grid(table(OH, ORD) | halfp, 5, 8, WO, ER, open=["E4"], target=["E4"]),
             "excel": IGNORE_BOX,
             "after": "<p>The triangle goes. E4 still holds the same formula, and the total is still 85.</p>",
             "remember": rem(9, 12)},
            {"type": "learn", "title": "What Excel does not see",
             "html": "<p>There are two mistakes on this sheet, but there is no green triangle.</p>"
                     "<ol><li>The formula in <strong>E3</strong> uses D3, and D3 is empty. Click <strong>Options</strong>, tick <strong>Formulas referring to empty cells</strong> and click OK. This rule is off at first.</li><li>Now click <strong>E5</strong>. It holds a typed number, not a formula. No rule finds this one.</li></ol>",
             "image": img("what-excel-checks", "Excel checks for text numbers, different neighbours, short totals and error codes. It does not see a typed number over a formula, a wrong price or a wrong cell"),
             "sheet": grid(table(OH, ORD) | SUMMED | {"D3": "", "E5": "30"}, 5, 8, WO, ER, open=["D3", "E5"], target=["E3", "E5"]),
             "excel": RULES_BOX,
             "after": "<p>To find a number that was typed over a formula, click <strong>Show formulas</strong> under the sheet. You can also use Trace Dependents, as in Lesson 1.</p>",
             "remember": rem(10)},
            {"type": "quiz", "ask": "Column A holds member numbers such as 00482. Each one has a green triangle: Number Stored as Text. What is best?",
             "options": ["Ignore Error, because the zeros must stay", "Convert to Number", "Delete the zeros", "Turn off all the rules"], "answer": 0, "explain": "As a number, 00482 becomes 482. Nobody adds up member numbers, so text is right here."},
            {"type": "code", "title": "Your turn: a list from a website",
             "html": "<p>These prices were copied from a website, and they all came in as text. The total shows 0.</p><p>Change <strong>B2 to B6</strong> into numbers.</p>",
             "sheet": grid({"A1": "Wash", "B1": "Price", "A7": "All", "B7": "=SUM(B2:B6)"} | {f"A{r}": n for r, n in enumerate(("Shirts", "Sheets", "Towels", "Jeans", "Coats"), 2)} | {f"B{r}": "'" + v for r, v in enumerate(("2.5", "6", "4", "3.5", "9"), 2)}, 4, 8, WO | {"A": 70, "C": 80}, ER, open=at("B", 2, 6), target=at("B", 2, 6)),
             "hint": "Select B2 to B6 first. Then click the warning sign beside B2 and choose Convert to Number.",
             "checks": [shows("B2:B6", [2.5, 6, 4, 3.5, 9], "B2 to B6 hold numbers"), val("B7", 25, True)],
             "solution": ["Convert B2:B6 to number"]},
            {"type": "code", "title": "Your turn: check the sheet",
             "html": "<p>This sheet has <strong>three</strong> green triangles. Two are mistakes. One is right: order <strong>902</strong> has a gift card for 5, and the total takes it off.</p><ol><li>Fix the two mistakes.</li><li>Choose <strong>Ignore Error</strong> for order 902.</li></ol>",
             "sheet": grid(table(OH, ORD) | SUMMED | {"B5": "'8", "E3": "=B3*C3+D3-5", "E7": "=SUM(E2:E5)"}, 5, 8, WO, ER, open=["B5", "E3", "E7"], target=["B5", "E3", "E7"]),
             "hint": "Click Error Checking to go from one triangle to the next. Read each formula before you choose.",
             "checks": [val("B5", 8), val("E7", 93, True), chk("ignored", "E3", "E3 keeps its formula, and its triangle is ignored", "{got}.")],
             "solution": ["Convert B5 to number", "E7: =SUM(E2:E6)", "Ignore error E3"]},
            {"type": "code", "title": "Find the mistake: no triangle at all",
             "html": "<p>There is no green triangle here, but one total is wrong. Somebody typed a number over a formula.</p><p>Find it and put the formula back. <strong>Show formulas</strong> can help you.</p>",
             "sheet": grid(table(OH, ORD) | SUMMED | {"E3": "81"}, 5, 8, WO, ER, open=at("E", 2, 6), target=at("E", 2, 6)),
             "hint": "Order 902 has 6 kilos at a price of 3. Can the total be 81?",
             "checks": [val("E3", 18, True), shows("E2:E6", TOT, "Every total is a formula with the right answer", formula=True), val("E7", 98, True)],
             "solution": ["E3: =B3*C3+D3"]},
        ]})

    # ---------- Lesson 4: Watch Window ----------
    WL = {"A": 62, "B": 58, "C": 62, "D": 70}
    long = table(["Order", "Kilos", "Price", "Total"], LONG) | filled("D", "=B{r}*C{r}", 2, 19) | {"A20": "All", "D20": "=SUM(D2:D19)"}
    linked = table(["Order", "Kilos", "Wash"], [["901", "4", "Cold"], ["902", "6", "Hot"], ["903", "5", "Hot"], ["904", "8", "Cold"]]) | {"D1": "Total", "A6": "All", "D6": "=SUM(D2:D5)"} | filled("D", '=B{r}*IF(C{r}="Hot",Prices!$B$3,Prices!$B$2)', 2, 5)
    prices = {"name": "Prices", "tab": "Orders", "edit": True, "cells": {"A1": "Wash", "B1": "Price", "A2": "Cold", "B2": "3", "A3": "Hot", "B3": "4"}, "bold": ["A1", "B1"], "open": ["B2", "B3"], "target": ["B2", "B3"], "widths": {"A": 62, "B": 58, "C": 62, "D": 70}}
    two = {"other": prices}
    out.append({
        "id": "watch-window", "title": "Watch Window",
        "summary": "Keep important totals in view while you change numbers in another part of the workbook.",
        "steps": [
            {"type": "learn", "title": "Keep an eye on the total",
             "html": "<p>This list is long. When you change a number at the top, you cannot see the total at the bottom. The Watch Window can show it.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>D20</strong>. You can type D20 in the Name Box.</li><li>Click <strong>Watch Window</strong>. A box opens under the sheet. Click <strong>Add Watch</strong>, then <strong>Add</strong>.</li><li>Go back to the top. Change <strong>B2</strong> to <strong>10</strong>. Look at the box.</li></ol>",
             "terms": [term("Watch Window"), term("Add Watch"), term("Watch")],
             "image": img("watch-window-box", "You change a number at the top of a long sheet. The Watch Window shows the total in D20, far down the same sheet, and its new value"),
             "sheet": grid(long, 4, 20, WL, WA, open=["B2"], target=["B2"], bold=["A1", "B1", "C1", "D1", "A20"]),
             "excel": WATCH_BOX,
             "after": "<p>The total was 164.5. With 10 kilos in B2, it is 182.5.</p>",
             "cheat": [{"code": "Formulas > Watch Window > Add Watch", "say": "Shows a cell all the time, from any part of the workbook"}],
             "remember": rem(13, 14)},
            {"type": "learn", "title": "Watch another sheet",
             "html": "<p>The orders are on one sheet, and the prices are on another. You want to know what a new price does to the total.</p>"
                     "<ol><li>Look at the Watch Window. It shows <strong>D6</strong> on the Orders sheet.</li><li>Click the <strong>Prices</strong> tab. Change the price of a hot wash in <strong>B3</strong> to <strong>5</strong>.</li><li>You are still on Prices, but you can see the new total.</li></ol>",
             "image": img("watch-another-sheet", "You type on the Prices sheet. The Watch Window shows the total on the Orders sheet at the same time"),
             "sheet": grid(linked, 4, 7, WL, WA, state={"watch": ["D6"]}, **two),
             "excel": SHEETS_BOX,
             "after": "<p>The total goes from 80 to 91.</p>",
             "remember": rem(15)},
            {"type": "quiz", "ask": "When does the Watch Window help you most?",
             "options": ["The total is far away from the cells you change", "The sheet has only five cells", "You want to print the sheet", "You want to sort a list"], "answer": 0, "explain": "On a small sheet, you see everything already. The Watch Window is for long sheets and for other sheets."},
            {"type": "learn", "title": "Names, and too many watches",
             "html": "<p>Four cells are in this Watch Window. That is too many, and D3 and D4 do not matter.</p><!--term-->"
                     "<ol><li>Click <strong>Delete Watch</strong> for D3 and for D4.</li><li>Look at the line for D7. It has a name: <strong>Total_kilos</strong>.</li><li>Click <strong>D8</strong>. Type <strong>Big_total</strong> in the Name Box and press <kbd>Enter</kbd>. The name shows in the Watch Window too.</li></ol>",
             "terms": [term("Delete Watch")],
             "image": img("watch-with-a-name", "Two lines in a Watch Window. The first says only D8. The second says Big_total, D8, so you know what it is"),
             "sheet": grid(table(["Order", "Kilos", "Price", "Total"], [o[:3] for o in ORD]) | filled("D", "=B{r}*C{r}", 2, 6) | {"A7": "Kilos", "D7": "=SUM(B2:B6)", "A8": "Money", "D8": "=SUM(D2:D6)"}, 4, 9, WL, WA, names=True, named={"Total_kilos": "D7"}, state={"watch": ["D3", "D4", "D7", "D8"]}, target=["D8"]),
             "excel": NAME_BOX,
             "after": "<p>The cells D3 and D4 did not change. Only their lines are gone.</p>",
             "remember": rem(16)},
            {"type": "fill", "ask": "Put the steps in order.",
             "code": ["1. Click the [[cell]] you want to watch.", "2. Click Formulas > [[Watch Window]].", "3. Click [[Add Watch]], then Add.", "4. Change a number and look at the [[value]]."], "extra": ["Delete Watch", "colour"],
             "explain": "First you choose the cell, and then you add it to the box."},
            {"type": "code", "title": "Your turn: the bag price",
             "html": "<p>The manager wants to sell bags for <strong>2</strong>.</p><ol><li>Add watches for <strong>E7</strong> and <strong>F7</strong>.</li><li>Change the price in <strong>H2</strong> to <strong>2</strong>. Which total changes?</li></ol>",
             "sheet": grid(table(OH, ORD) | BAGS, 8, 8, WO, WA, open=["H2"], target=["E7", "F7", "H2"], bold=[*[f"{c}1" for c in "ABCDEFH"], "A7"]),
             "hint": "Select E7 and F7 together. Then click Watch Window, Add Watch and Add.",
             "checks": [watching(["E7", "F7"], "E7 and F7 are in the Watch Window"), val("H2", 2), val("F7", 108, True)],
             "solution": ["Add watch E7, F7", "H2: 2"]},
            {"type": "code", "title": "Your turn: find the right price",
             "html": "<p>The launderette wants a total of <strong>92</strong>. Only the price of a <strong>cold</strong> wash can change.</p><ol><li>Add a watch for <strong>D6</strong> on the Orders sheet.</li><li>Go to the <strong>Prices</strong> sheet. Try different prices in <strong>B2</strong> until the total is 92.</li></ol>",
             "sheet": grid(linked, 4, 7, WL, WA, target=["D6"], **two),
             "hint": "12 kilos are a cold wash. The total must go up by 12.",
             "checks": [watching(["Orders!D6"], "D6 on the Orders sheet is in the Watch Window"), val("D6", 92, True), val("B2", 4) | {"on": 2, "label": "The price of a cold wash is right", "fail": "The price of a cold wash is {got} now."}],
             "solution": ["Add watch D6", "Go to Prices", "B2: 4"]},
            {"type": "code", "title": "Your turn: clean up",
             "html": "<p>Somebody added every total to the Watch Window. Keep only <strong>E7</strong>, the total that matters. Delete the other watches.</p>",
             "sheet": grid(table(OH, ORD) | SUMMED, 5, 8, WO, WA, state={"watch": ["E2", "E3", "E4", "E7"]}, target=["E7"]),
             "hint": "Each line in the Watch Window has its own Delete Watch button.",
             "checks": [watching(["E7"], "Only E7 is in the Watch Window")],
             "solution": ["Delete watch E2, E3, E4"]},
        ]})

    # ---------- Lesson 5: Circular References ----------
    eight = {"A1": "Order", "B1": "Kilos", "A10": "All"} | {f"A{r}": str(899 + r) for r in range(2, 10)} | {f"B{r}": v for r, v in enumerate(("4", "6", "5", "8", "3", "7", "2", "5"), 2)}
    WK = {"A": 70, "B": 80, "C": 80}
    bonus = {"A1": "One month", "B1": "Value", "A2": "Income", "B2": "2400", "A3": "Costs", "B3": "1400", "A4": "Bonus", "B4": "=B5*10%", "A5": "Profit", "B5": "=B2-B3-B4"}
    out.append({
        "id": "circular-references", "title": "Circular References",
        "summary": "Find out why a formula that uses its own cell cannot work, and find and fix the loop.",
        "steps": [
            {"type": "learn", "title": "A formula that needs its own answer",
             "html": BEYOND.format("This topic is not in the exam list, but it happens to everybody.") + "<p>To add up B2 to B10, Excel must know B10. But B10 is the total, and Excel does not know it yet. It goes round and round.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>B10</strong>, type <strong>=SUM(B2:B10)</strong> and press <kbd>Enter</kbd>. Read the warning and click OK.</li><li>B10 shows 0. Look at the <strong>status bar</strong> under the sheet.</li><li>Change the formula to <strong>=SUM(B2:B9)</strong>.</li></ol>",
             "terms": [term("Circular reference"), term("Status bar")],
             "image": img("total-uses-itself", "The total in B10 adds up B2 to B10, so it needs its own answer. The right range stops at B9"),
             "sheet": grid(eight, 3, 11, WK, LO, target=["B10"]),
             "excel": LOOP_BOX,
             "after": "<p>B10 shows 40 now, and the status bar shows Ready.</p>",
             "cheat": [{"code": "Formulas > Error Checking > Circular References", "say": "Shows the cells in a loop"}],
             "remember": rem(17, 19)},
            {"type": "learn", "title": "Two cells that need each other",
             "html": "<p>The manager gets a bonus: 10% of the profit. But the bonus is a cost, so the profit needs the bonus, and the bonus needs the profit.</p><!--term-->"
                     "<ol><li>Look at B4 and B5. Their answers are not right.</li><li>Click <strong>Circular References</strong> to see the cells in the loop.</li><li>Click <strong>B5</strong> and click <strong>Trace Precedents</strong> two times. The arrows go in a circle.</li><li>Change <strong>B4</strong> to <strong>=(B2-B3)*10%</strong>. Now it needs only the income and the costs.</li></ol>",
             "terms": [term("Indirect loop")],
             "image": img("indirect-loop", "Profit needs Bonus, and Bonus needs Profit. The arrows make a circle"),
             "sheet": grid(bonus, 3, 6, WP, TR, LO, open=["B4", "B5"], target=["B4"]),
             "excel": STATUS_BOX,
             "after": "<p>The bonus is 100, and the profit is 900.</p>",
             "remember": rem(18)},
            {"type": "quiz", "ask": "Which formula makes a circular reference in D8?",
             "options": ["=SUM(D2:D8)", "=SUM(D2:D7)", "=D7+D6", "=SUM(C2:C8)"], "answer": 0, "explain": "The range D2:D8 includes D8, the cell with the formula."},
            {"type": "learn", "title": "Leave this setting off",
             "html": "<p>Some experts want a loop, for example in a finance model. They tell Excel to repeat the loop many times until the answer almost stops changing.</p><!--term-->"
                     "<p>If this setting is on, you do not get a warning. A real mistake can then hide in your workbook. For normal work, leave it off.</p>",
             "terms": [term("Iterative calculation")],
             "image": img("iterative-calculation-off", "With iterative calculation off, Excel warns you about a loop. With it on, there is no warning, and a mistake can hide"),
             "excel": ITER_BOX,
             "remember": rem(20)},
            {"type": "quiz", "ask": "The status bar shows Circular References: C12. Where do you look first?",
             "options": ["At the formula in C12", "At the biggest number", "At row 1", "At the cells with typed numbers"], "answer": 0, "explain": "C12 is one of the cells in the loop. If its formula looks right, trace its precedents."},
            {"type": "fill", "ask": "B2 to B6 hold numbers. Fill in the gaps.",
             "code": ["In B7: =SUM(B2:[[B6]])", "In B8, the average: =[[B7]]/5", "A loop: C1 holds =D1, and D1 holds =[[C1]]"], "extra": ["D1", "B8"],
             "explain": "A formula must never need its own answer. C1 needs D1, and D1 needs C1, so that is a loop."},
            {"type": "code", "title": "Your turn: two short totals",
             "html": "<p>Both totals in row 7 have the same mistake, so they show 0. Fix <strong>B7</strong> and <strong>E7</strong>.</p>",
             "sheet": grid(table(OH, ORD) | SUMMED | {"B7": "=SUM(B2:B7)", "E7": "=SUM(E2:E7)"}, 5, 8, WO, LO, open=["B7", "E7"], target=["B7", "E7"]),
             "hint": "The range must stop one row above the total.",
             "checks": [val("B7", 26, True), val("E7", 98, True), NO_LOOP],
             "solution": ["B7: =SUM(B2:B6)", "E7: =SUM(E2:E6)"]},
            {"type": "code", "title": "Find the mistake: one row is wrong",
             "html": "<p>One order in column E uses its own cell. Find it with the status bar or with <strong>Circular References</strong>, and fix it.</p><p>Every total is kilos × price + ironing.</p>",
             "sheet": grid(table(OH, ORD) | SUMMED | {"E5": "=B5*C5+E5"}, 5, 8, WO, LO, open=at("E", 2, 6), target=at("E", 2, 6)),
             "hint": "The ironing is in column D, not in column E.",
             "checks": [val("E5", 28, True), val("E7", 98, True), NO_LOOP],
             "solution": ["E5: =B5*C5+D5"]},
            {"type": "code", "title": "Find the mistake: a loop through three cells",
             "html": "<p>The price must be the cost plus the profit, and the profit is <strong>half of the cost</strong>. But somebody made the profit half of the <strong>price</strong>, and the cost depends on the price too.</p><ol><li>Fix the cost in <strong>B4</strong>: it is the electricity plus the water.</li><li>Fix the profit in <strong>B5</strong>: it is half of the cost.</li></ol>",
             "sheet": grid({"A1": "One load", "B1": "Value", "A2": "Electricity", "B2": "2.2", "A3": "Water", "B3": "0.8", "A4": "Cost", "B4": "=B6-B5", "A5": "Profit", "B5": "=B6/2", "A6": "Price", "B6": "=B4+B5"}, 3, 7, WP, TR, LO, open=["B4", "B5"], target=["B4", "B5"]),
             "hint": "B4 needs B2 and B3. B5 needs only B4.",
             "checks": [val("B4", 3, True), val("B5", 1.5, True), val("B6", 4.5, True), NO_LOOP],
             "solution": ["B4: =B2+B3", "B5: =B4/2"]},
        ]})

    # ---------- Lesson 6: Quiz and project ----------
    out.append({
        "id": "starlight-costume-hire", "title": "Quiz and Project: Starlight Costume Hire",
        "summary": "Check the whole section with a quiz, then find and fix seven mistakes in a broken workbook.",
        "steps": [
            {"type": "learn", "title": "Section 5 in a nutshell",
             "html": "<ul><li><strong>Trace Precedents</strong> shows where a number comes from. <strong>Trace Dependents</strong> shows which formulas need it.</li><li><strong>Evaluate Formula</strong> goes through one formula step by step.</li><li><strong>Green triangles</strong> show cells that may be wrong. Fix them or ignore them.</li>"
                     "<li>The <strong>Watch Window</strong> keeps important cells in view.</li><li>A <strong>circular reference</strong> is a formula that needs its own answer. The status bar names a cell.</li></ul>",
             "remember": rem(21, 22)},
            {"type": "quiz", "ask": "You want to delete a price, but you do not know if any formula needs it. Which tool do you use?",
             "options": ["Trace Dependents", "Trace Precedents", "Evaluate Formula", "Watch Window"], "answer": 0, "explain": "Dependents are the formulas that use the cell."},
            {"type": "quiz", "ask": "A long formula gives a strange answer, but no error. How can you see which step goes wrong?",
             "options": ["Evaluate Formula", "Remove Arrows", "Ignore Error", "Iterative calculation"], "answer": 0, "explain": "Evaluate Formula works out one part at a time, so you see each result."},
            {"type": "quiz", "title": "Predict the result", "ask": "B2 is 5, B3 is the text '7 and B4 is 3. What does =SUM(B2:B4) show?",
             "options": ["8", "15", "0", "#VALUE!"], "answer": 0, "explain": "SUM leaves out numbers that are stored as text: 5 + 3 = 8."},
            {"type": "quiz", "ask": "Which mistake does NOT get a green triangle?",
             "options": ["A number typed over a formula", "A total that misses the last number", "A number stored as text", "A formula that shows #DIV/0!"], "answer": 0, "explain": "Excel cannot know that a formula was there before. You find it with Show formulas or Trace Dependents."},
            {"type": "quiz", "ask": "F9 holds =SUM(F2:F9). What does Excel do?",
             "options": ["It warns you about a circular reference", "It shows the right total", "It shows #REF!", "It deletes F9"], "answer": 0, "explain": "The range includes F9, so the formula needs its own answer."},
            {"type": "quiz", "ask": "You add D30 to the Watch Window and then click Delete Watch. What happens to D30?",
             "options": ["Nothing, the cell stays the same", "The cell is empty", "The formula becomes a value", "The cell shows #N/A"], "answer": 0, "explain": "A watch is only a line in the box. The cell does not change."},
            {"type": "code", "title": "Project, part 1: get ready",
             "html": "<p><strong>Starlight Costume Hire.</strong> The owner says: \"The numbers look wrong.\" There are <strong>seven</strong> mistakes in this workbook. You will find them one at a time.</p>"
                     "<ol><li>Add watches for the two totals that matter most: <strong>F10</strong> and <strong>K9</strong>.</li><li>The total in <strong>C10</strong> says 34 days, but it should be 40. Look for a green triangle in column C, and fix the cell.</li></ol>",
             "sheet": hire(0, ["C4"], ()),
             "hint": "Click C4, click the warning sign and choose Convert to Number.",
             "checks": [watching(["F10", "K9"], "F10 and K9 are in the Watch Window"), val("C10", 40, label="C10 shows 40 days")],
             "solution": ["Add watch F10, K9", "Convert C4 to number"]},
            {"type": "code", "title": "Project, part 2: one booking is different",
             "html": "<p>The cost is days × price per day + extras. One formula in <strong>column F</strong> does not match the others. Find the green triangle and fix the formula.</p>",
             "sheet": hire(1, ["F6"]),
             "hint": "Look at booking 805. Its formula leaves out the extras in E6.",
             "checks": [val("F6", 183, True), clean("F2:F9", "There is no green triangle in F2 to F9")],
             "solution": ["F6: =C6*D6+E6"]},
            {"type": "code", "title": "Project, part 3: the total cost",
             "html": "<p>The total in <strong>F10</strong> is too low. It misses a booking. Fix it, and look at the Watch Window.</p>",
             "sheet": hire(2, ["F10"]),
             "hint": "Use Update Formula to Include Cells, or type the range F2:F9.",
             "checks": [val("F10", 1150, True)],
             "solution": ["F10: =SUM(F2:F9)"]},
            {"type": "code", "title": "Project, part 4: a hidden mistake",
             "html": "<p>Every deposit uses the rate in <strong>K2</strong>. One deposit is wrong, but it has no green triangle.</p><ol><li>Click <strong>K2</strong> and click <strong>Trace Dependents</strong>. Which cell in column G gets no arrow?</li><li>Put the formula back in that cell.</li></ol>",
             "sheet": hire(3, ["G5"]),
             "hint": "Somebody typed 20 in G5. Copy the pattern from G4: =F4*$K$2.",
             "checks": [val("G5", 15, True), chk("uses_ref", "G5", "G5 uses $K$2", "G5 should use $K$2. It holds {got}.", refs=["$K$2"]), val("G10", 287.5, True)],
             "solution": ["Trace dependents K2", "G5: =F5*$K$2"]},
            {"type": "code", "title": "Project, part 5: round and round",
             "html": "<p>The total balance in <strong>H10</strong> shows 0. Look at the status bar. Then fix the formula.</p>",
             "sheet": hire(4, ["H10"]),
             "hint": "The total must not include its own cell. Compare it with G10.",
             "checks": [val("H10", 862.5, True), NO_LOOP],
             "solution": ["H10: =SUM(H2:H9)"]},
            {"type": "code", "title": "Project, part 6: the average",
             "html": "<p>The average per day in <strong>K8</strong> shows an error. It should be the total cost divided by the total days.</p><p>Use <strong>Trace Precedents</strong>. Which cell does the formula use by mistake? Fix it.</p>",
             "sheet": hire(5, ["K8"]),
             "hint": "One arrow comes from K5, and K5 is empty. The total days are in K7.",
             "checks": [val("K8", 28.75, True)],
             "solution": ["Trace precedents K8", "K8: =K6/K7"]},
            {"type": "code", "title": "Project, part 7: too good to be true",
             "html": "<p>Four partners share the money that is left after the cleaning costs. <strong>K9</strong> says that <strong>each</strong> partner gets 1,072.50. The whole income is only 1,150!</p><p>Evaluate <strong>K9</strong>. Which sum does Excel do first? Then fix the formula.</p>",
             "sheet": hire(6, ["K9"]),
             "hint": "Excel divides the cleaning costs by 4 first. Take the costs away first, and use brackets.",
             "checks": [val("K9", 210, True)],
             "solution": ["Evaluate K9", "K9: =(K6-K3)/K4"]},
            {"type": "code", "title": "Project, part 8: test your work",
             "html": "<p>All seven mistakes are fixed. Now test the workbook with a new number.</p><p>Change the deposit rate in <strong>K2</strong> to <strong>30%</strong>. Every deposit and every balance must change. The total cost must stay the same.</p>",
             "sheet": hire(7, ["K2"]),
             "hint": "Click K2, type 30% and press Enter.",
             "checks": [val("K2", 0.3, label="K2 shows 30%", fail="K2 should show 30%. It shows {got}."), val("G10", 345, True), val("H10", 805, True)],
             "solution": ["K2: 30%"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li><strong>Excel shows a warning about a circular reference. Do not worry:</strong> it is one of the seven mistakes. Click OK.</li><li>The steps are on the <strong>Task</strong> sheet. Find and fix the seven mistakes again in Excel.</li>"
                     "<li>Save your file and compare it with the model answer.</li></ol>"},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [(t["word"], t["say"]) for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-5.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-5.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks")


if __name__ == "__main__":
    main()
