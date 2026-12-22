"""Builds content/excel-advanced/section-9.json (Excel Advanced, Section 9 What-if Models and Final Paper). Run: python3 scripts/make_excel_advanced_section9.py
Lessons 1 to 4: building a model, scenarios, Goal Seek (js/excel-goalseek.js, "adv": ["goalseek"]) and testing. Lessons 5 to 7 (the two papers, the final quiz and the certificate) come in the next pull request.
Diagrams: scripts/make_excel_advanced_diagrams.py 9. Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), section 9 Modelling (what-if analysis, scenarios, goal seek) and 8.2 Testing a spreadsheet. All data and tasks are original. The key word
cards (T) and Remember sentences (REM) are as Mark approved them on 23 Dec 2026 (claude/excel-advanced-section9-proposal.md): do not reword them.
Microsoft support pages (checked 23 Dec 2026): Data > Forecast > What-If Analysis > Goal Seek; the Set cell holds the formula, the By changing cell must be used by that formula, and there is only one of
them; a scenario is a saved set of values (Scenario Manager, not in Excel for the web)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix, value, text  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, balance, uses, grid  # noqa: E402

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


# ---------- Sheets and checks ----------
def model(cells, target, openc, cols=2, rows=None, w=None, **kw):
    """A small model with labels in column A and numbers in column B. openc: the inputs that the learner may change."""
    rows = rows or max(int("".join(ch for ch in k if ch.isdigit())) for k in cells)
    return sheet(cells, cols, rows, widths={"A": 168, "B": 84} | (w or {}), target=target, open=openc, **({"bold": ["A1"]} | kw))


def goal(set_, to, by):
    return chk("goal_seek", set_, f"Goal Seek is used on {set_}, to {to}, by changing {by}", "{got}.", to=to, by=by)


def v(cell, n, label=None):
    return fix(value(cell, n, label=label))


def word(cell, w):
    return fix(text(cell, w))


def cols_(spec):
    """{"A": ["x", "y"], ...} -> cells from row 1; empty strings are left out."""
    return {f"{c}{r}": x for c, xs in spec.items() for r, x in enumerate(xs, 1) if x != ""}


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
