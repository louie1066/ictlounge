"""Builds content/excel-expert/section-3.json (Excel Expert, Section 3 Dynamic Arrays). Run: python3 scripts/make_excel_expert_section3.py
Diagrams: scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: js/excel-arrays.js.
Lessons 1 to 3 are here (PR 3a). Lessons 4 to 7, the notes page and the practice files come next (PR 3b).

All data is original (a made-up tool hire shop). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 23 Dec 2026
(claude/excel-expert-section3-proposal.md): do not reword them. Cards that share a word (Array is in lessons 1 and 2) have a number after | in T.
Checked on 23 Dec 2026. Microsoft support: only the first cell of a spill can be edited; a blue border shows around it, and a dashed one for #SPILL!; no spilling
inside a table; A2# is the whole spill range and grows with it; FILTER's include is as high or as wide as the array; #CALC! when nothing passes; * is and,
+ is or; a filter shows new results after Reapply. icaew.com: AND gives one result for a whole range, and each test needs brackets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import sheet, balance  # noqa: E402
from make_excel_advanced_section2 import fn, table  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Array": ("A block of values that Excel works on together.", "B2:B6", None),
    "Dynamic array formula": ("One formula that can give many answers.", "=B2:B6*C2:C6", None),
    "Spill": ("The answers fill the empty cells next to the formula.", "Type in D2, fills D2:D6", None),
    "Spill range": ("All the cells that the answers fill.", "D2:D6", None),
    "# (spill sign)": ("Means the whole spill range, whatever its size.", "=SUM(D2#)", "#"),
    "#SPILL!": ("The error you see when something is in the way.", "Clear the cell in the way", None),
    "FILTER": ("Shows only the rows that pass a test.", '=FILTER(A2:C9,C2:C9="Out")', "FILTER"),
    "Array|2": ("The first part: the cells you want to show.", '=FILTER(A2:C9,C2:C9="Out")', "A2:C9"),
    "Include": ("The second part: the test for each row.", '=FILTER(A2:C9,C2:C9="Out")', 'C2:C9="Out"'),
    "If empty": ("The third part: what to show when no row passes.", '"None"', None),
    "#CALC!": ("The error you see when no row passes and If empty is missing.", 'Add "None"', None),
    "* (and)": ("Both tests must be true.", '(B2:B9="Drill")*(C2:C9="Out")', "*"),
    "+ (or)": ("One test or both must be true.", '(B2:B9="Drill")+(B2:B9="Saw")', "+"),
    "1 and 0": ("Excel counts TRUE as 1 and FALSE as 0.", "1*0 = 0, so the row is hidden", None),
    "Test in brackets": ("Each test needs its own pair of brackets.", "(D2:D9>20)", None),
}
REM = [None,
       "Type the formula in one cell only. Excel fills the rest.",
       "To change the answers, edit the first cell. You cannot edit the others.",
       "If you see #SPILL!, clear or move what is in the way.",
       "A formula cannot spill inside an Excel table. Put it outside the table.",
       "The test must have the same number of rows as the data.",
       "Put text in quotation marks, as in \"Out\". Do not put them around numbers.",
       "Always add If empty, so you never see #CALC!.",
       "FILTER updates when the data changes. The filter buttons do not until you reapply them.",
       "Use * for \"and\". Use + for \"or\".",
       "Put each test in its own brackets.",
       "Do not use AND or OR here. They give one answer for the whole list, not one for each row."]


def term(word):
    say, eg, mark = T[word]
    return {"word": word.split("|")[0], "say": say, "eg": eg} | ({"mark": mark} if mark else {})


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt, w=640, h=480):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": w, "height": h}


# ---------- "In Excel" boxes ----------
NEED = "<p><strong>What you need:</strong> Microsoft 365, Excel 2021, Excel 2024 or Excel for the web. Older versions, such as Excel 2019, cannot do this.</p>"
ENTER_BOX = {"mouse": "Type =, drag down the first column, type *, then drag down the second column.", "note": "Just press <strong>Enter</strong>. Do you see curly brackets { } around a formula in an old file? That is the old way, with Ctrl + Shift + Enter."}
SPILL_BOX = {"mouse": "Click any of the answers to see a blue line around the spill range.", "note": "In the other cells, the formula bar shows the formula in <strong>grey</strong>, because you cannot change it there."}
WAY_BOX = {"mouse": "Click the warning sign beside #SPILL!, then <strong>Select Obstructing Cells</strong>. Excel takes you to the cell in the way.", "note": "Merged cells are in the way too. Unmerge them first."}
HASH_BOX = {"mouse": "While you type a formula, drag across all the answers. Excel writes D2# for you.", "note": "D2# works only when D2 holds the formula that spills."}
TABLE_BOX = {"path": "Table Design > Tools > Convert to Range", "note": "Use this only if the formula must be inside the list. It is usually better to keep the table and put the formula beside it."}
FILTER_BOX = {"path": "Formulas > Lookup & Reference > FILTER", "note": "FILTER copies the values, not the colours or number formats. Format the result cells yourself."}
REAPPLY_BOX = {"path": "Data > Sort & Filter > Reapply", "win": "Ctrl + Alt + L", "note": "This is for the filter buttons. FILTER does not need it."}
EMPTY_BOX = {"path": "Formulas > Lookup & Reference > FILTER", "note": "To show an empty cell, use two quotation marks with nothing between them: <strong>\"\"</strong>."}
CELL_BOX = {"path": "Data > Data Tools > Data Validation", "note": "This puts a drop-down list in F1. Then people choose a tool and the list changes."}
TEST_BOX = {"mouse": "In the formula bar, select one test and press <kbd>F9</kbd> to see its TRUE and FALSE values. Press <kbd>Esc</kbd> to go back.", "note": "Do not press Enter after F9, or Excel keeps the values and loses the test."}
MIX_BOX = {"mouse": "You can use + and * together: ((B2:B9=\"Drill\") + (B2:B9=\"Saw\")) * (C2:C9=\"Out\").", "note": "This finds the drills and saws that are out. Put the <strong>or</strong> part in an extra pair of brackets, because Excel multiplies before it adds."}


# ---------- Sheets and checks ----------
def arr(cells, cols, rows, widths, **kw):
    heads = [k for k in cells if k[1:] == "1" and k[0] in "ABCDEFGH" and not cells[k].startswith("=")]
    return sheet(cells, cols, rows, widths=widths, **({"adv": ["arrays"], "bold": heads} | kw))


def spills(cells, label=None):
    a, b = cells.split(":")
    return chk("spills", cells, label or f"One formula in {a} fills {a} to {b}", "{got}.")


def hashes(cell, *refs):
    return chk("uses_spill", cell, f"{cell} uses {' and '.join(refs)}", "{got}.", refs=list(refs))


def if_empty(cell):
    return chk("if_empty", cell, "FILTER has an If empty part, such as None", "{got}. Add ,\"None\" before the last bracket.")


def shows(cells, rows, label):
    return fix(chk("values", cells, label, "{got}.", is_=rows))


def num(v):
    return int(v) if v.isdigit() else v


def rows_of(data, test, *cols):
    return [[num(r[c]) for c in cols] for r in data if test(r)]


HIRE = [["Drill", "3", "12"], ["Saw", "2", "15"], ["Ladder", "5", "8"], ["Sander", "1", "10"], ["Mixer", "4", "20"]]
COST = [int(d) * int(p) for _, d, p in HIRE]   # 36, 30, 40, 10, 80
assert COST == [36, 30, 40, 10, 80] and sum(COST) == 196
W1 = {"A": 74, "B": 56, "C": 56, "D": 78, "E": 70, "F": 70}
KIT = [["T01", "Drill", "Out", "12"], ["T02", "Saw", "In", "15"], ["T03", "Drill", "In", "12"], ["T04", "Ladder", "Out", "8"],
       ["T05", "Mixer", "Out", "25"], ["T06", "Saw", "Out", "15"], ["T07", "Drill", "Out", "22"], ["T08", "Sander", "In", "10"]]
KH = ["Code", "Tool", "Where", "Price"]
WK = {"A": 56, "B": 70, "C": 64, "D": 56, "E": 60, "F": 72, "G": 66, "H": 60}


def lessons():
    out = []

    # ---------- Lesson 1: One Formula, Many Cells ----------
    price = [["Drill", "40"], ["Saw", "60"], ["Ladder", "90"], ["Sander", "50"], ["Mixer", "200"], ["Jack", "30"]]
    tax = [48, 72, 108, 60, 240, 36]
    assert [int(p) * 12 // 10 for _, p in price] == tax
    late = [["Ben", "2", "5"], ["Chloe", "1", "8"], ["Dev", "4", "5"], ["Ela", "3", "10"], ["Finn", "2", "8"]]
    lcost = [int(a) * int(b) for _, a, b in late]
    grid = [("Drill", 12), ("Saw", 15), ("Mixer", 20)]
    out.append({
        "id": "one-formula-many-cells", "title": "One Formula, Many Cells",
        "summary": "Write one formula that fills a whole column, use all of its answers with the # sign, and fix the #SPILL! error.",
        "steps": [
            {"type": "learn", "title": "One formula for the whole list",
             "html": NEED + "<p>A tool hire shop wants the cost of each hire: days multiplied by the price for a day. You know how to write =B2*C2 and fill it down. There is a shorter way.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>D2</strong> and type <strong>=</strong></li><li>Drag from <strong>B2</strong> to <strong>B6</strong>. Type <strong>*</strong>, then drag from <strong>C2</strong> to <strong>C6</strong>.</li><li>Press <kbd>Enter</kbd>. Do not fill it down.</li></ol>",
             "terms": [term("Array"), term("Dynamic array formula")],
             "image": img("one-formula-many-cells", "The formula =B2:B6*C2:C6 is typed in D2 only. An arrow shows that it fills all five cells from D2 to D6 with 36, 30, 40, 10 and 80"),
             "sheet": arr(table(["Tool", "Days", "Price", "Cost"], HIRE), 5, 8, W1, target=["D2"]),
             "excel": ENTER_BOX,
             "after": "<p>You typed <strong>one</strong> formula and got <strong>five</strong> answers. Excel multiplied B2 by C2, B3 by C3 and so on. There are no $ signs and nothing to copy.</p>",
             "cheat": [{"code": "=B2:B6*C2:C6", "say": "Multiplies the two columns, row by row"}],
             "remember": rem(1)},
            {"type": "learn", "title": "The answers spill",
             "html": "<p>Where is the formula? Only in D2.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>D4</strong>. Look at the blue line, and at the grey formula in the formula bar.</li><li>Change the days in <strong>B3</strong> to <strong>6</strong>. Look at D3.</li><li>Click <strong>D2</strong>. Change the formula to <strong>=B2:B6*C2:C6+5</strong> to add a cleaning fee of 5 to every hire. Look at the whole column.</li></ol>",
             "terms": [term("Spill"), term("Spill range")],
             "image": img("the-spill-range", "D2 holds the formula. D3 to D6 only show its answers. A blue line goes around D2 to D6, with the words: edit here beside D2"),
             "sheet": arr(table(["Tool", "Days", "Price", "Cost"], HIRE) | {"D2": "=B2:B6*C2:C6"}, 5, 8, W1, open=["B3", "D2"], target=["B3", "D2"]),
             "excel": SPILL_BOX,
             "after": "<p>One change in D2 changed every answer, so no row can be forgotten. Saw now shows <strong>95</strong>: 6 × 15, plus 5.</p>",
             "remember": rem(2)},
            {"type": "quiz", "ask": "=B2:B20*C2:C20 is in D2, and the answers are in D2:D20. You want to change the formula. Which cell do you edit?",
             "options": ["D2 only", "D20 only", "All the cells from D2 to D20", "Any cell in the blue line"], "answer": 0, "explain": "The formula is only in the first cell. The other cells just show its answers."},
            {"type": "learn", "title": "Something is in the way",
             "html": "<p>A spill needs empty cells. Here, somebody typed a word in the Cost column.</p><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=B2:B6*C2:C6</strong> and press <kbd>Enter</kbd>.</li><li>Click <strong>D2</strong> and look at the line with dashes. It shows the cells that the formula needs. The message under the sheet tells you what is in the way.</li><li>Click <strong>D5</strong> and press <kbd>Delete</kbd>. (On a phone, empty the formula bar and press Enter.)</li></ol>",
             "terms": [term("#SPILL!")],
             "image": img("something-in-the-way", "Before and after. The word ask is in D5, so D2 shows #SPILL!. When D5 is empty, the answers fill D2 to D6"),
             "sheet": arr(table(["Tool", "Days", "Price", "Cost"], HIRE) | {"D5": "ask"}, 5, 8, W1, open=["D5"], target=["D2", "D5"]),
             "excel": WAY_BOX,
             "after": "<p>As soon as D5 is empty, all the answers come back. Excel never writes over your data: it shows an error instead.</p>",
             "remember": rem(3)},
            {"type": "learn", "title": "Use all the answers: #",
             "html": "<p>Now the shop wants the total. You could type =SUM(D2:D6), but a spill can change its size. The # sign always means all of it.</p><!--term-->"
                     "<ol><li>In <strong>F2</strong>, type <strong>=SUM(D2#)</strong> and press <kbd>Enter</kbd>.</li><li>In <strong>F3</strong>, type <strong>=MAX(</strong>, then drag from D2 to D6. Excel writes D2# for you. Press <kbd>Enter</kbd>.</li><li>Click <strong>D2</strong> and change both 6s to <strong>4</strong>. Look at F2 and F3.</li></ol>",
             "terms": [term("# (spill sign)")],
             "image": img("the-spill-sign", "The formula =SUM(D2#) in parts. D2 is the cell with the formula and # means all of its answers. An arrow goes to a blue line around D2 to D6"),
             "sheet": arr(table(["Tool", "Days", "Price", "Cost"], HIRE) | {"D2": "=B2:B6*C2:C6", "E2": "Total", "E3": "Biggest"}, 6, 8, W1, open=["D2"], target=["F2", "F3"], bold=["A1", "B1", "C1", "D1", "E2", "E3"]),
             "excel": HASH_BOX,
             "after": f"<p>With five rows, the total was <strong>{sum(COST)}</strong> and the biggest was <strong>{max(COST)}</strong>. With three rows, they are <strong>{sum(COST[:3])}</strong> and <strong>{max(COST[:3])}</strong>. You did not change F2 or F3.</p>",
             "cheat": [{"code": "=SUM(D2#)", "say": "Adds up all the answers that spill from D2"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "A2, A3 and A4 hold 5, 10 and 20. C2 holds =A2:A4*2. What does =SUM(C2#) show?",
             "options": ["70", "35", "10", "#REF!"], "answer": 0, "explain": "The answers are 10, 20 and 40. C2# means all three, so the total is 70."},
            {"type": "learn", "title": "Beside a table, not in it",
             "html": "<p>This list is an Excel table called <strong>Hire</strong>. Try the formula in both places.</p>"
                     "<ol><li>In <strong>D2</strong>, inside the table, type <strong>=B2:B6*C2:C6</strong>. Press <kbd>Enter</kbd> and read the message under the sheet.</li><li>In <strong>F2</strong>, outside the table, type <strong>=Hire[Days]*Hire[Price]</strong>.</li><li>Add a new row to the table: <strong>Jack</strong>, <strong>2</strong>, <strong>9</strong> in row 7. Look at F7.</li></ol>",
             "image": img("beside-a-table", "Two places for a spilling formula. Inside the table it shows #SPILL!. Beside the table it works, and it grows when the table gets a new row"),
             "sheet": arr(table(["Tool", "Days", "Price", "Paid"], HIRE) | {"F1": "Cost"}, 6, 9, {"A": 80, "B": 78, "C": 80, "D": 78, "E": 24, "F": 64}, adv=["tables", "arrays"], tables={"Hire": {"box": "A1:D6"}}, filter={"box": "A1:D6"}, sort=True, bold=["F1"], target=["D2", "F2"]),
             "excel": TABLE_BOX,
             "after": "<p>Column D shows <strong>#SPILL!</strong>, but F2 works, and F7 filled itself with <strong>18</strong>. A table for the data and a spilling formula beside it are a good team.</p>",
             "cheat": [{"code": "=Hire[Days]*Hire[Price]", "say": "The same, with table names, so it grows with the table"}],
             "remember": rem(4)},
            {"type": "fill", "ask": "D2 holds =B2:B9*C2:C9. Fill in the gaps.",
             "code": ["The answers fill the cells D2 to [[D9]].", "Add them all up: =SUM([[D2#]])", "A word in D5 gives the error [[#SPILL!]]", "To change the formula, edit cell [[D2]]."], "extra": ["C9", "#REF!"],
             "explain": "The formula is in D2, and D2# means everything that it fills."},
            {"type": "code", "title": "Your turn: prices with tax",
             "html": "<p>The shop also sells old tools. Work out the prices with 20% tax.</p><ol><li>In <strong>C2</strong>, write <strong>one</strong> formula that multiplies all the prices by <strong>1.2</strong>. It must fill C2 to C7.</li><li>In <strong>E2</strong>, add up all the answers. Use the <strong>#</strong> sign.</li></ol>",
             "sheet": arr(table(["Tool", "Price", "With tax"], price) | {"E1": "Total"}, 5, 9, {"A": 78, "B": 64, "C": 86, "D": 30, "E": 70}, target=["C2", "E2"]),
             "hint": "The formula in C2 starts with =B2:B7. The one in E2 starts with =SUM(C2.",
             "checks": [spills("C2:C7"), shows("C2:C7", [[n] for n in tax], "Every price has 20% tax"), hashes("E2", "C2#"), val("E2", sum(tax), True)],
             "solution": ["C2: =B2:B7*1.2", "E2: =SUM(C2#)"]},
            {"type": "code", "title": "Your turn: down and across",
             "html": "<p>A spill can go in two directions. The prices go <strong>down</strong> in column B. The numbers of days go <strong>across</strong> in row 1.</p><p>In <strong>C2</strong>, multiply the prices by the days with one formula. It must fill the whole block, C2 to E4.</p>",
             "sheet": arr({"A1": "Tool", "B1": "Price", "C1": "1", "D1": "3", "E1": "7"} | {f"A{r}": t for r, (t, _) in enumerate(grid, 2)} | {f"B{r}": str(p) for r, (_, p) in enumerate(grid, 2)}, 5, 7, {"A": 70, "B": 64, "C": 60, "D": 60, "E": 60}, target=["C2"]),
             "hint": "Drag down the three prices, type *, then drag across the three numbers of days.",
             "checks": [spills("C2:E4"), shows("C2:E4", [[p * d for d in (1, 3, 7)] for _, p in grid], "Every tool has the right price for 1, 3 and 7 days")],
             "solution": ["C2: =B2:B4*C1:E1"]},
            {"type": "code", "title": "Find the mistake: late fees",
             "html": "<p>People pay a fee for each day that a tool is late. The formula in <strong>D2</strong> has two problems. Fix them, so that every person has a fee.</p>",
             "sheet": arr(table(["Name", "Days", "Fee", "To pay"], late) | {"D2": "=B2:B6*C2:C5", "D4": "?"}, 5, 8, W1, open=["D2", "D4"], target=["D2", "D4"]),
             "hint": "First clear the cell in the way. Then look at the two ranges in D2: do they have the same number of rows?",
             "checks": [spills("D2:D6"), shows("D2:D6", [[n] for n in lcost], "Every person has the right fee")],
             "solution": ["D4:", "D2: =B2:B6*C2:C6"]},
        ]})

    # ---------- Lesson 2: FILTER ----------
    is_out = rows_of(KIT, lambda r: r[2] == "Out", 0, 1, 2)
    book = [["Ana", "Drill", "Fri"], ["Ben", "Saw", "Sat"], ["Chloe", "Mixer", "Sat"], ["Dev", "Drill", "Sun"], ["Ela", "Ladder", "Sat"], ["Finn", "Saw", "Fri"], ["Gia", "Jack", "Sat"]]
    fixes = [["Drill", "Late", "12"], ["Saw", "Done", "20"], ["Mixer", "Late", "45"], ["Ladder", "Done", "8"], ["Jack", "Late", "15"], ["Sander", "Done", "18"]]
    W3 = {"A": 62, "B": 74, "C": 64, "D": 24, "E": 66, "F": 74, "G": 66}
    out.append({
        "id": "filter-function", "title": "FILTER",
        "summary": "Pull out only the rows that you need with one formula. The result changes by itself when the data changes.",
        "steps": [
            {"type": "learn", "title": "Show only some of the rows",
             "html": "<p>Some of the shop's tools are <strong>Out</strong> with a customer, and some are <strong>In</strong> the shop. You want a list of the tools that are out.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>E2</strong>, type <strong>=FILTER(</strong> and drag from <strong>A2</strong> to <strong>C9</strong>.</li><li>Type a comma, then drag from <strong>C2</strong> to <strong>C9</strong>.</li><li>Type <strong>=\"Out\")</strong> and press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("FILTER"), term("Array|2"), term("Include")],
             "image": img("filter-takes-some-rows", "A list of eight tools. The five rows that say Out are yellow. Arrows go to a new list with only those five rows"),
             "sheet": arr(table(KH[:3], [r[:3] for r in KIT]) | {"E1": "Code", "F1": "Tool", "G1": "Where"}, 7, 11, W3, target=["E2"]),
             "excel": FILTER_BOX,
             "after": f"<p>{['', '', '', '', '', 'Five'][len(is_out)]} rows passed the test. The answer has three columns, because you asked for A to C. The original list did not change.</p>",
             "cheat": [{"code": "=FILTER(A2:C9,C2:C9=\"Out\")", "say": "Shows the rows of A2:C9 where column C is Out"}],
             "remember": rem(5, 6)},
            {"type": "quiz", "ask": "The names are in A2:A30 and the ages are in B2:B30. Which formula lists the names of people aged 18 or over?",
             "options": ["=FILTER(A2:A30,B2:B30>=18)", "=FILTER(A2:A30,B2:B30>=\"18\")", "=FILTER(B2:B30,A2:A30>=18)", "=FILTER(A2:A30,B2:B10>=18)"], "answer": 0, "explain": "First the cells to show, then the test. Both have 29 rows, and there are no quotation marks around a number."},
            {"type": "learn", "title": "It keeps up with the data",
             "html": "<p>Customers bring tools back all day. Watch the list.</p>"
                     "<ol><li>Change <strong>C2</strong> to <strong>In</strong>. The drill leaves the list.</li><li>Change <strong>C3</strong> to <strong>Out</strong>. The saw joins it.</li><li>In <strong>E2</strong>, change the word <strong>Out</strong> to <strong>In</strong>. Now you have the tools in the shop.</li></ol>",
             "image": img("filter-keeps-up", "Two ways to filter. The FILTER function updates at once when a tool comes back. The filter buttons still show the old rows until you click Reapply"),
             "sheet": arr(table(KH[:3], [r[:3] for r in KIT]) | {"E1": "Code", "F1": "Tool", "G1": "Where", "E2": '=FILTER(A2:C9,C2:C9="Out")'}, 7, 11, W3, open=["C2", "C3", "E2"], target=["C2", "C3", "E2"]),
             "excel": REAPPLY_BOX,
             "after": "<p>The list got shorter and longer by itself. This is why FILTER is good for a report that you use every day.</p>",
             "remember": rem(8)},
            {"type": "learn", "title": "When no row passes",
             "html": "<p>The test can look at a cell, so you do not have to change the formula. But what if there is nothing to show?</p><!--term--><!--term-->"
                     "<ol><li>In <strong>F1</strong>, change Drill to <strong>Saw</strong>. Look at the list.</li><li>Change F1 to <strong>Axe</strong>. The shop has no axe, so you see an error.</li><li>Click <strong>E3</strong>. Add <strong>,\"None\"</strong> before the last bracket and press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("If empty"), term("#CALC!")],
             "image": img("filter-if-empty", "Two formulas that look for an axe. Without the third part, FILTER shows #CALC!. With None as the third part, it shows None"),
             "sheet": arr(table(KH[:3], [r[:3] for r in KIT]) | {"E1": "Tool:", "F1": "Drill", "E3": "=FILTER(A2:C9,B2:B9=F1)"}, 7, 11, W3, open=["F1", "E3"], target=["F1", "E3"], bold=["A1", "B1", "C1", "E1"]),
             "excel": CELL_BOX,
             "after": "<p>Now the formula is <strong>=FILTER(A2:C9,B2:B9=F1,\"None\")</strong>. A clear word is much better than an error, above all when other people read your sheet.</p>",
             "cheat": [{"code": "=FILTER(A2:C9,B2:B9=F1,\"None\")", "say": "Uses the word in F1, and shows None if nothing passes"}],
             "remember": rem(7)},
            {"type": "learn", "title": "Numbers, and other functions",
             "html": "<p>A test can use <strong>&gt;</strong>, <strong>&lt;</strong>, <strong>&gt;=</strong>, <strong>&lt;=</strong> and <strong>&lt;&gt;</strong> too. And you can put FILTER inside another function.</p>"
                     "<ol><li>In <strong>F2</strong>, type <strong>=FILTER(B2:B9,D2:D9&gt;=15,\"None\")</strong>. It lists the tools that cost 15 or more.</li><li>In <strong>G2</strong>, type <strong>=SUM(FILTER(D2:D9,C2:C9=\"Out\",0))</strong>. It adds up the prices of the tools that are out.</li></ol>",
             "sheet": arr(table(KH, KIT) | {"F1": "15 or more", "G1": "Out, total"}, 7, 10, {"A": 56, "B": 70, "C": 64, "D": 56, "E": 20, "F": 92, "G": 90}, target=["F2", "G2"]),
             "excel": EMPTY_BOX,
             "after": f"<p>F2 lists {len(rows_of(KIT, lambda r: int(r[3]) >= 15, 1))} tools, and G2 shows <strong>{sum(int(r[3]) for r in KIT if r[2] == 'Out')}</strong>. In G2 the list never goes on the sheet: SUM adds it up and shows one answer. For numbers, use <strong>0</strong> as If empty.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "A2:A5 holds Red, Blue, Red, Green, and B2:B5 holds 4, 7, 9, 2. What does =FILTER(B2:B5,A2:A5=\"Red\",\"None\") show?",
             "options": ["4 and 9", "Red and Red", "13", "None"], "answer": 0, "explain": "The array is column B, so you see numbers. Rows 1 and 3 of the list are Red: 4 and 9."},
            {"type": "fill", "ask": "Show the tools in A2:B9 that are in the shop. Column B holds In or Out. Show the word None if there are none.",
             "code": ["=FILTER([[A2:B9]],[[B2:B9]]=[[\"In\"]],[[\"None\"]])"], "extra": ["A2:A9", "In", "B2:B8"],
             "explain": "Array, include, if empty. Text needs quotation marks."},
            {"type": "code", "title": "Your turn: ready for Saturday",
             "html": "<p>Some bookings start on Saturday.</p><p>In <strong>E2</strong>, list the <strong>names and tools</strong> (columns A and B) of all the bookings for <strong>Sat</strong>. If there are none, show <strong>None</strong>.</p>",
             "sheet": arr(table(["Name", "Tool", "Day"], book) | {"E1": "Name", "F1": "Tool"}, 6, 10, W3, target=["E2"], open=[f"C{r}" for r in range(2, 9)]),
             "hint": "Show A2:B8. Test C2:C8. Put Sat and None in quotation marks.",
             "checks": [fn("E2", "FILTER"), spills("E2:F5"), shows("E2:F5", rows_of(book, lambda r: r[2] == "Sat", 0, 1), "The list has the four bookings for Saturday"),
                        if_empty("E2")],
             "solution": ['E2: =FILTER(A2:B8,C2:C8="Sat","None")']},
            {"type": "code", "title": "Your turn: search for a tool",
             "html": "<p>Make a small search box.</p><ol><li>In <strong>E3</strong>, list the code, tool and place (columns A to C) of every tool with the name in <strong>F1</strong>. Use F1 in the formula, not the word. If there are none, show <strong>None</strong>.</li><li>Then change <strong>F1</strong> to <strong>Drill</strong>.</li></ol>",
             "sheet": arr(table(KH[:3], [r[:3] for r in KIT]) | {"E1": "Tool:", "F1": "Saw"}, 7, 10, W3, open=["F1"], target=["F1", "E3"], bold=["A1", "B1", "C1", "E1"]),
             "hint": "The test is B2:B9=F1. A cell needs no quotation marks.",
             "checks": [fn("E3", "FILTER"), fix(chk("uses_ref", "E3", "The formula uses F1", "Use F1 in the test. E3 holds {got}.", refs=["F1"])), fix(chk("text", "F1", "F1 says Drill", "F1 should say Drill. It has {got}.", is_="Drill")),
                        shows("E3:G5", rows_of(KIT, lambda r: r[1] == "Drill", 0, 1, 2), "The list shows the three drills"), if_empty("E3")],
             "solution": ['E3: =FILTER(A2:C9,B2:B9=F1,"None")', "F1: Drill"]},
            {"type": "code", "title": "Find the mistake: late repairs",
             "html": "<p><strong>E2</strong> should list the tools with a <strong>Late</strong> repair and the cost of each one (columns A to C). It shows an error. There are two mistakes in the formula. Fix them.</p>",
             "sheet": arr(table(["Tool", "Repair", "Cost"], fixes) | {"E2": "=FILTER(A2:C7,B2:B5=Late)", "E1": "Late"}, 7, 9, W3, open=["E2"], target=["E2"]),
             "hint": "Late is a word, so it needs something around it. Then count the rows: A2:C7 has six, but how many has the test?",
             "checks": [fn("E2", "FILTER"), spills("E2:G4"), shows("E2:G4", rows_of(fixes, lambda r: r[1] == "Late", 0, 1, 2), "The list shows the three late repairs")],
             "solution": ['E2: =FILTER(A2:C7,B2:B7="Late")']},
        ]})

    # ---------- Lesson 3: FILTER with Two Conditions ----------
    W4 = {"A": 54, "B": 68, "C": 62, "D": 54, "E": 22, "F": 60, "G": 70, "H": 64, "I": 54}
    full = table(KH, KIT)
    h4 = {"F1": "Code", "G1": "Tool", "H1": "Where", "I1": "Price"}
    big = [["Ana", "Drill", "3", "Yes"], ["Ben", "Mixer", "8", "No"], ["Chloe", "Saw", "1", "No"], ["Dev", "Mixer", "2", "Yes"], ["Ela", "Drill", "9", "No"], ["Finn", "Ladder", "7", "Yes"], ["Gia", "Saw", "6", "No"]]
    week = [["Ana", "Mon", "12"], ["Ben", "Sat", "30"], ["Chloe", "Tue", "18"], ["Dev", "Sun", "24"], ["Ela", "Sat", "15"], ["Finn", "Wed", "36"]]
    out.append({
        "id": "filter-with-two-conditions", "title": "FILTER with Two Conditions",
        "summary": "Use * for and, use + for or, and find out why the AND and OR functions do not work inside FILTER.",
        "steps": [
            {"type": "learn", "title": "Both tests must pass: *",
             "html": "<p>Which <strong>drills</strong> are <strong>out</strong>? Now there are two tests. First, see what Excel does with them.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>In <strong>F2</strong>, type <strong>=(B2:B9=\"Drill\")*(C2:C9=\"Out\")</strong> and press <kbd>Enter</kbd>. Look at the 1s and 0s beside the list.</li><li>In <strong>G2</strong>, type <strong>=FILTER(A2:A9,(B2:B9=\"Drill\")*(C2:C9=\"Out\"),\"None\")</strong>.</li></ol>",
             "terms": [term("* (and)"), term("1 and 0"), term("Test in brackets")],
             "image": img("and-with-ones-and-zeros", "Three tools and two tests. A drill that is out gives 1 times 1, which is 1, so it shows. A drill that is in gives 1 times 0, and a saw that is out gives 0 times 1. Both are 0, so they are hidden"),
             "sheet": arr(full | {"F1": "Both?", "G1": "Drills out"}, 7, 10, W4 | {"G": 90}, target=["F2", "G2"]),
             "excel": TEST_BOX,
             "after": "<p>Only rows 2 and 8 have a <strong>1</strong>, so FILTER shows <strong>T01</strong> and <strong>T07</strong>. If one test is false, you multiply by 0, and the answer is 0.</p>",
             "cheat": [{"code": "(B2:B9=\"Drill\")*(C2:C9=\"Out\")", "say": "And: both tests must be true"}],
             "remember": rem(10)},
            {"type": "quiz", "ask": "Column B holds the day and column C holds the price. Which formula lists the names for Saturday that cost more than 20?",
             "options": ["=FILTER(A2:A9,(B2:B9=\"Sat\")*(C2:C9>20))", "=FILTER(A2:A9,(B2:B9=\"Sat\")+(C2:C9>20))", "=FILTER(A2:A9,B2:B9=\"Sat\"*C2:C9>20)", "=FILTER(A2:A9,(B2:B9=\"Sat\"),(C2:C9>20))"], "answer": 0, "explain": "Both tests must be true, so use *. Each test has its own brackets. After a second comma, Excel expects If empty, not a test."},
            {"type": "learn", "title": "One test is enough: +",
             "html": "<p>A customer needs a <strong>drill or a saw</strong>. A tool cannot be both, so * would find nothing. Use + instead.</p><!--term-->"
                     "<ol><li>In <strong>F2</strong>, type <strong>=FILTER(A2:D9,(B2:B9=\"Drill\")+(B2:B9=\"Saw\"),\"None\")</strong>.</li><li>Click <strong>F2</strong> again and change the <strong>+</strong> to <strong>*</strong>. Now you see None. Change it back.</li></ol>",
             "terms": [term("+ (or)")],
             "image": img("or-adds-the-tests", "Two circles, Drill and Saw. With plus, everything in the two circles shows: one test is enough. Any answer that is not 0 counts as true"),
             "sheet": arr(full | h4, 9, 10, W4, target=["F2"]),
             "excel": MIX_BOX,
             "after": f"<p>With +, you get <strong>{len(rows_of(KIT, lambda r: r[1] in ('Drill', 'Saw'), 0))} tools</strong>. Can both tests be true at the same time, as in \"a drill <strong>or</strong> out\"? Then 1 + 1 = 2. That is fine: FILTER shows every row that is not 0.</p>",
             "cheat": [{"code": "(B2:B9=\"Drill\")+(B2:B9=\"Saw\")", "say": "Or: one test or both must be true"}],
             "remember": rem(9)},
            {"type": "learn", "title": "Why not AND?",
             "html": "<p>You know the AND function from IF. It looks right here, but it does not work.</p>"
                     "<ol><li>Look at <strong>F2</strong>. It holds <strong>=FILTER(A2:D9,AND(B2:B9=\"Drill\",C2:C9=\"Out\"),\"None\")</strong>.</li><li>In <strong>F4</strong>, type <strong>=AND(B2:B9=\"Drill\",C2:C9=\"Out\")</strong>. How many answers do you get?</li><li>Fix <strong>F2</strong>: use <strong>*</strong> and brackets. First delete F4, or it will be in the way.</li></ol>",
             "image": img("and-gives-one-answer", "AND looks at all eight rows and gives one answer, FALSE. The star gives eight answers, one for each row, so FILTER can use them"),
             "sheet": arr(full | h4 | {"F2": '=FILTER(A2:D9,AND(B2:B9="Drill",C2:C9="Out"),"None")'}, 9, 10, W4 | {"F": 78}, open=["F2"], target=["F2", "F4"]),
             "after": "<p>AND asked: is <strong>every</strong> row a drill, and is <strong>every</strong> row out? The answer is one FALSE. But FILTER needs eight answers, one for each row. OR has the same problem.</p>",
             "remember": rem(11)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2:A5 holds Ana, Ben, Cy, Di. B2:B5 holds 5, 12, 18, 30. What does =FILTER(A2:A5,(B2:B5>10)*(B2:B5<20)) show?",
             "options": ["Ben and Cy", "Ben, Cy and Di", "Ana and Di", "All four names"], "answer": 0, "explain": "The number must be more than 10 and less than 20. Only 12 and 18 pass both tests."},
            {"type": "fill", "ask": "Show the tools that are out and cost less than 20. Then show the tools that are out or cost less than 20.",
             "code": ["And: =FILTER(A2:A9,(C2:C9=\"Out\")[[*]](D2:D9<20))", "Or: =FILTER(A2:A9,(C2:C9=\"Out\")[[+]](D2:D9<20))", "In Excel, TRUE counts as [[1]] and FALSE counts as [[0]]."], "extra": ["&", "2"],
             "explain": "Multiply for and. Add for or."},
            {"type": "code", "title": "Your turn: long hires, not paid",
             "html": "<p>The shop wants to phone some customers.</p><p>In <strong>F2</strong>, list the <strong>names</strong> of the people who hire for <strong>more than 5 days</strong> and have <strong>not paid</strong> (No). If there are none, show <strong>None</strong>.</p>",
             "sheet": arr(table(["Name", "Tool", "Days", "Paid"], big) | {"F1": "Phone"}, 6, 10, {"A": 66, "B": 72, "C": 56, "D": 56, "E": 24, "F": 80}, target=["F2"]),
             "hint": "Two tests: (C2:C8>5) and (D2:D8=\"No\"). Both must be true.",
             "checks": [fn("F2", "FILTER"), spills("F2:F4"), shows("F2:F4", rows_of(big, lambda r: int(r[2]) > 5 and r[3] == "No", 0), "The list shows Ben, Ela and Gia"),
                        if_empty("F2")],
             "solution": ['F2: =FILTER(A2:A8,(C2:C8>5)*(D2:D8="No"),"None")']},
            {"type": "code", "title": "Your turn: weekend hires",
             "html": "<ol><li>In <strong>E2</strong>, list the names, days and prices (columns A to C) of the hires on <strong>Sat or Sun</strong>. If there are none, show <strong>None</strong>.</li><li>In <strong>E8</strong>, add up the prices of the weekend hires with <strong>one</strong> formula: put a FILTER inside SUM.</li></ol>",
             "sheet": arr(table(["Name", "Day", "Price"], week) | {"E1": "Weekend", "E7": "Total"}, 7, 9, {"A": 68, "B": 56, "C": 60, "D": 24, "E": 82, "F": 56, "G": 60}, target=["E2", "E8"], bold=["A1", "B1", "C1", "E1", "E7"]),
             "hint": "A day is Sat or Sun, so add the two tests. In E8, FILTER only the prices, C2:C7, with the same tests.",
             "checks": [spills("E2:G4"), shows("E2:G4", rows_of(week, lambda r: r[1] in ("Sat", "Sun"), 0, 1, 2), "The list shows Ben, Dev and Ela"), fn("E8", "FILTER"), val("E8", 69, True)],
             "solution": ['E2: =FILTER(A2:C7,(B2:B7="Sat")+(B2:B7="Sun"),"None")', 'E8: =SUM(FILTER(C2:C7,(B2:B7="Sat")+(B2:B7="Sun"),0))']},
            {"type": "code", "title": "Find the mistake: cheap tools in the shop",
             "html": "<p><strong>F2</strong> should list the code and the tool (columns A and B) of the tools that are <strong>In</strong> and cost <strong>less than 15</strong>. Now it shows an error. Fix the formula.</p>",
             "sheet": arr(full | {"F1": "Code", "G1": "Tool", "F2": '=FILTER(A2:B9,OR(C2:C9="In",D2:D9<15),"None")'}, 7, 10, W4 | {"F": 78}, open=["F2"], target=["F2"]),
             "hint": "Take out OR. Both tests must be true, so which sign do you need between them? Give each test its own brackets.",
             "checks": [fn("F2", "FILTER"), spills("F2:G3"), shows("F2:G3", rows_of(KIT, lambda r: r[2] == "In" and int(r[3]) < 15, 0, 1), "The list shows the drill T03 and the sander T08")],
             "solution": ['F2: =FILTER(A2:B9,(C2:C9="In")*(D2:D9<15),"None")']},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [(t["word"], t["say"]) for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted((k.split("|")[0], v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-3.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-3.json", sum(len(x["steps"]) for x in data["lessons"]), "steps", sum(s["type"] == "code" for x in data["lessons"] for s in x["steps"]), "tasks")


if __name__ == "__main__":
    main()
