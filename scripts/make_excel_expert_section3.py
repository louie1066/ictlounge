"""Builds content/excel-expert/section-3.json (Excel Expert, Section 3 Dynamic Arrays). Run: python3 scripts/make_excel_expert_section3.py
Diagrams: scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert. Engine: js/excel-arrays.js.
Lessons 1 to 3 were PR 3a, lessons 4 to 7 PR 3b. Notes page: make_excel_expert_notes3.py. Practice files: make_excel_expert_practice.py 3.

All data is original (a made-up tool hire shop). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 23 Dec 2026
(claude/excel-expert-section3-proposal.md): do not reword them. Cards that share a word (Array is in lessons 1 and 2) have a number after | in T.
Checked on 23 Dec 2026. Microsoft support: only the first cell of a spill can be edited; a blue border shows around it, and a dashed one for #SPILL!; no spilling
inside a table; A2# is the whole spill range and grows with it; FILTER's include is as high or as wide as the array; #CALC! when nothing passes; * is and,
+ is or; a filter shows new results after Reapply. icaew.com: AND gives one result for a whole range, and each test needs brackets.
Lessons 4 to 7: Microsoft's SORT, SORTBY, UNIQUE and RANDARRAY pages (parts and defaults; by_array has the same size; SORTBY copes with new columns; exactly_once);
fm-magazine.com: SEQUENCE goes across, then down, and SORTBY with RANDARRAY gives a random order; tech.yahoo.com: random numbers change at each calculation, and Paste Values keeps them."""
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
    "SORT": ("Puts a list in order in new cells.", "=SORT(A2:C9,3)", "SORT"),
    "Sort index": ("The number of the column to sort by.", "3 = third column", None),
    "Sort order": ("1 is smallest first or A to Z. -1 is the opposite.", "=SORT(A2:C9,3,-1)", "-1"),
    "SORTBY": ("Sorts one list by the values in another list.", "=SORTBY(A2:A9,D2:D9,-1)", "SORTBY"),
    "UNIQUE": ("Lists each different value once.", "=UNIQUE(B2:B9)", "UNIQUE"),
    "Exactly once": ("Shows only the values that appear one time.", "=UNIQUE(B2:B9,,TRUE)", "TRUE"),
    "Nested functions": ("One function inside another.", "=SORT(UNIQUE(B2:B9))", "UNIQUE(B2:B9)"),
    "SEQUENCE": ("Makes a list of numbers that follow a rule.", "=SEQUENCE(5)", "SEQUENCE"),
    "Rows and columns": ("The size of the block to fill.", "=SEQUENCE(3,4)", "3,4"),
    "Start and step": ("The first number, and how much to add each time.", "=SEQUENCE(5,1,10,10)", "10,10"),
    "RANDARRAY": ("Fills cells with random numbers.", "=RANDARRAY(5,1,1,6,TRUE)", "RANDARRAY"),
    "Whole number": ("TRUE gives whole numbers. FALSE gives decimals.", "TRUE", None),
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
       "Do not use AND or OR here. They give one answer for the whole list, not one for each row.",
       "SORT does not change the original list.",
       "SORT uses a column number. SORTBY uses the column itself, so it still works if you add a column.",
       "Use -1 for largest first.",
       "In SORTBY, both lists must be the same length.",
       "UNIQUE keeps the order of the list. Put SORT around it for A to Z.",
       "\"Drill\" and \"Drill \" with an extra space are two different values. Clean the data first.",
       "\"Exactly once\" leaves out every value that is repeated.",
       "If you leave out columns, start or step, Excel uses 1.",
       "SEQUENCE fills across each row first, then goes down.",
       "Random numbers change every time Excel calculates.",
       "To keep random numbers, copy them and paste them as values.",
       "Without TRUE at the end, RANDARRAY gives decimals.",
       "Use table names in your formulas, and the answers grow when you add a row."]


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
SORT_BOX = {"path": "Formulas > Lookup & Reference > SORT", "note": "Data > Sort moves the rows of the list itself. SORT makes a second list and leaves the first one alone."}
SORTBY_BOX = {"path": "Formulas > Lookup & Reference > SORTBY", "note": "You can sort by two lists: <strong>=SORTBY(A2:D9,B2:B9,1,D2:D9,-1)</strong> sorts by tool from A to Z, and then by price, highest first."}
UNIQUE_BOX = {"path": "Formulas > Lookup & Reference > UNIQUE", "note": "Data > Remove Duplicates deletes rows for good. UNIQUE leaves your list as it is."}
NEST_BOX = {"mouse": "Click inside the formula bar. Excel gives each pair of brackets its own colour, so you can see where each function ends.", "note": "Count the brackets: every ( needs one )."}
CASE_BOX = {"note": "UNIQUE treats <strong>Drill</strong> and <strong>drill</strong> as the same value. Only extra spaces and different spelling make a new value.", "path": "Formulas > Text > TRIM"}
SEQ_BOX = {"path": "Formulas > Math & Trig > SEQUENCE", "note": "It works with dates too. <strong>=SEQUENCE(5,1,A1,7)</strong> gives a date every week from the date in A1. Format the cells as dates."}
RAND_BOX = {"path": "Formulas > Math & Trig > RANDARRAY", "note": "Press <strong>F9</strong> to calculate now. On some laptops, press Fn + F9."}
KEEP_BOX = {"path": "Home > Paste > Values", "win": "Ctrl + C, then Ctrl + Shift + V", "mac": "Command + C, then Command + Shift + V", "note": "Copy <strong>all</strong> the cells of the spill and paste in the same place."}
DRAW_BOX = {"mouse": "In place of the 6, use <strong>COUNTA(A2:A7)</strong>. Then Excel counts the names for you.", "note": "Before you show the result to anyone, paste it as values. If you do not, the order changes again."}
BEYOND = "<p><span class=\"xl-beyond\">Beyond the exam</span> {}</p>"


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


def each_once(cells, names, label):
    return fix(chk("each_once", cells, label, "{got}.", is_=names))


def random_(cells, lo, hi, label, typed=False):
    return chk("random", cells, label, "{got}.", lo=lo, hi=hi, whole=True) | ({"typed": True} if typed else {})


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
    return out + lessons_b()


# ---------- The project: Lakeside Campsite Bookings (also used by the practice files) ----------
BOOK_HEAD = ["Booking", "Name", "Pitch", "Nights", "Rate", "Paid"]
RATE = {"Tent": 18, "Caravan": 25, "Cabin": 60}
CAMP = [["501", "Ortiz", "Tent", "3", "18", "Yes"], ["502", "Lund", "Cabin", "2", "60", "No"], ["503", "Khan", "Caravan", "4", "25", "Yes"], ["504", "Mbeki", "Tent", "2", "18", "No"],
        ["505", "Rossi", "Cabin", "5", "60", "Yes"], ["506", "Tanaka", "Tent", "6", "18", "No"], ["507", "Novak", "Caravan", "3", "25", "No"], ["508", "Silva", "Cabin", "3", "60", "No"],
        ["509", "Evans", "Tent", "4", "18", "Yes"], ["510", "Farah", "Caravan", "7", "25", "Yes"]]
NEW_CAMP = ["511", "Moreau", "Cabin", "1", "60", "No"]
COST_F, PITCH_F, INCOME_F = "=Bookings[Nights]*Bookings[Rate]", "=SORT(UNIQUE(Bookings[Pitch]))", "=SUMIFS(H2#,Bookings[Pitch],J2#)"
UNPAID_F, CABIN_F = '=FILTER(Bookings[Name],Bookings[Paid]="No","None")', '=FILTER(Bookings[Name],(Bookings[Pitch]="Cabin")*(Bookings[Paid]="No"),"None")'
TOP_F, OWED_F, DRAW_F = "=SORTBY(Bookings[Name],H2#,-1)", '=SUMIFS(H2#,Bookings[Paid],"No")', "=SORTBY(Bookings[Name],RANDARRAY(11))"


def camp_cost(rows):
    return [int(r[3]) * int(r[4]) for r in rows]


def camp_income(rows):
    return {p: sum(c for r, c in zip(rows, camp_cost(rows)) if r[2] == p) for p in sorted(RATE)}


def owing(rows, pitch=None):
    """The names that have not paid, and how much they owe together."""
    hit = [(r[1], c) for r, c in zip(rows, camp_cost(rows)) if r[5] == "No" and pitch in (None, r[2])]
    return [n for n, _ in hit], sum(c for _, c in hit)


ALL_CAMP = [*CAMP, NEW_CAMP]
TOP = [n for _, n in sorted(((-c, r[1]) for r, c in zip(CAMP, camp_cost(CAMP))))]
assert all(int(r[4]) == RATE[r[2]] for r in ALL_CAMP) and sum(camp_cost(CAMP)) == 1220 and sum(camp_cost(ALL_CAMP)) == 1280
assert camp_income(CAMP) == {"Cabin": 600, "Caravan": 350, "Tent": 270} and camp_income(ALL_CAMP)["Cabin"] == 660
assert owing(CAMP) == (["Lund", "Mbeki", "Tanaka", "Novak", "Silva"], 519) and owing(CAMP, "Cabin") == (["Lund", "Silva"], 300)
assert (len(owing(ALL_CAMP)[0]), owing(ALL_CAMP)[1]) == (6, 579) and (len(owing(ALL_CAMP, "Cabin")[0]), owing(ALL_CAMP, "Cabin")[1]) == (3, 360)
assert TOP == ["Rossi", "Silva", "Farah", "Lund", "Tanaka", "Khan", "Novak", "Evans", "Ortiz", "Mbeki"]


def one(items):
    return [[v] for v in items]


def camp(extra, cols, target, rows=CAMP, **kw):
    """The Bookings table with more cells beside it."""
    w = {"A": 100, "B": 78, "C": 84, "D": 80, "E": 66, "F": 66, "G": 20, "H": 58, "I": 20, "J": 90, "K": 76, "L": 90, "M": 90}
    last = len(rows) + 1
    return arr(table(BOOK_HEAD, rows) | extra, cols, 14, w, **({"adv": ["tables", "arrays"], "tables": {"Bookings": {"box": f"A1:F{last}"}}, "filter": {"box": f"A1:F{last}"}, "sort": True,
                                                              "bold": [k for k in extra if not extra[k].startswith("=") and k[1:] == "1"], "target": target} | kw))


def lessons_b():
    out = []
    K3 = [[r[0], r[1], r[3]] for r in KIT]   # code, tool, price
    price = sorted(K3, key=lambda r: int(r[2]))
    kinds = list(dict.fromkeys(r[1] for r in KIT))
    solo = [k for k in kinds if sum(r[1] == k for r in KIT) == 1]
    assert [r[0] for r in price] == ["T04", "T08", "T01", "T03", "T02", "T06", "T07", "T05"] and kinds == ["Drill", "Saw", "Ladder", "Mixer", "Sander"] and solo == ["Ladder", "Mixer", "Sander"]
    WS = {"A": 58, "B": 74, "C": 60, "D": 24, "E": 60, "F": 74, "G": 60}
    H3 = {"E1": "Code", "F1": "Tool", "G1": "Price"}

    # ---------- Lesson 4: SORT and SORTBY ----------
    hires = [["Ana", "Drill", "3"], ["Ben", "Mixer", "8"], ["Chloe", "Saw", "1"], ["Dev", "Ladder", "12"], ["Ela", "Jack", "5"], ["Finn", "Saw", "7"], ["Gia", "Drill", "2"]]
    spend = [["Ana", "4", "36"], ["Ben", "2", "160"], ["Chloe", "6", "15"], ["Dev", "1", "96"], ["Ela", "3", "45"], ["Finn", "5", "105"]]
    rate = [["Jo", "Repairs", "4"], ["Kai", "Desk", "9"], ["Lia", "Repairs", "6"], ["Max", "Van", "3"], ["Nia", "Desk", "8"], ["Oli", "Van", "7"]]
    small = [["Drill", "12"], ["Saw", "15"], ["Ladder", "8"], ["Sander", "10"], ["Mixer", "25"]]
    out.append({
        "id": "sort-and-sortby", "title": "SORT and SORTBY",
        "summary": "Put a list in order with a formula, so that it stays in order when the data changes. Sort one list by another list with SORTBY.",
        "steps": [
            {"type": "learn", "title": "A list in order",
             "html": BEYOND.format("SORT is not in the list of MO-211 exam topics, but SORTBY is. They belong together, so learn both.")
                     + "<p>The shop wants its price list from cheap to expensive. The codes in column A must stay in order, so you cannot move the rows.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>E2</strong>, type <strong>=SORT(</strong> and drag from <strong>A2</strong> to <strong>C9</strong>.</li><li>Type <strong>,3)</strong> because the price is in the third column. Press <kbd>Enter</kbd>.</li><li>Change <strong>C2</strong> to <strong>30</strong>. Look at the new list.</li></ol>",
             "terms": [term("SORT"), term("Sort index")],
             "image": img("sort-makes-a-new-list", "A list in code order on the left. The formula =SORT(A2:C6,3) makes a new list on the right, from the lowest price to the highest. The first list does not change"),
             "sheet": arr(table(["Code", "Tool", "Price"], K3) | H3, 7, 10, WS, open=["C2"], target=["E2"]),
             "excel": SORT_BOX,
             "after": "<p>First the ladder for 8 was at the top. When the drill went up to 30, it moved to the end by itself. If you leave out the sort index, Excel sorts by the first column.</p>",
             "cheat": [{"code": "=SORT(A2:C9,3)", "say": "The list in order of its third column, smallest first"}],
             "remember": rem(12)},
            {"type": "learn", "title": "Largest first",
             "html": "<p>SORT has a third part for the direction.</p><!--term-->"
                     "<ol><li>Click <strong>E2</strong> and change the formula to <strong>=SORT(A2:C9,3,-1)</strong>. The mixer is at the top.</li><li>Now sort by tool from A to Z: change it to <strong>=SORT(A2:C9,2,1)</strong>.</li><li>Try <strong>-1</strong> with the tools too. Now they go from Z to A.</li></ol>",
             "terms": [term("Sort order")],
             "image": img("sort-order-one-or-minus-one", "Two lists with the same prices. With 1 they go up from 8 to 25. With -1 they go down from 25 to 8"),
             "sheet": arr(table(["Code", "Tool", "Price"], K3) | H3 | {"E2": "=SORT(A2:C9,3)"}, 7, 10, WS, open=["E2"], target=["E2"]),
             "after": "<p>For numbers, 1 is smallest first. For text, 1 is A to Z. For dates, 1 is the oldest first.</p>",
             "cheat": [{"code": "=SORT(A2:C9,3,-1)", "say": "The same, with the largest first"}],
             "remember": rem(14)},
            {"type": "quiz", "ask": "A2:D20 holds name, town, age and score. Which formula shows the list with the highest score at the top?",
             "options": ["=SORT(A2:D20,4,-1)", "=SORT(A2:D20,4,1)", "=SORT(A2:D20,-1,4)", "=SORT(D2:D20,4,-1)"], "answer": 0, "explain": "The score is in column 4 of the list, and -1 means largest first. The column number comes before the direction."},
            {"type": "learn", "title": "Sort by another list",
             "html": "<p>For a poster, you want only the <strong>codes</strong>, with the most expensive tool first. The prices must not show. SORT cannot do this, because the price is not in the list that you show. SORTBY can.</p><!--term-->"
                     "<ol><li>In <strong>F2</strong>, type <strong>=SORTBY(</strong> and drag from <strong>A2</strong> to <strong>A9</strong>. This is what you see.</li><li>Type a comma and drag from <strong>D2</strong> to <strong>D9</strong>. This decides the order.</li><li>Type <strong>,-1)</strong> and press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("SORTBY")],
             "image": img("sortby-uses-two-lists", "The formula =SORTBY(A2:A9,D2:D9,-1) in parts: the list to show, the list that decides the order, and -1 for largest first"),
             "sheet": arr(table(KH, KIT) | {"F1": "Poster"}, 6, 10, {"A": 58, "B": 74, "C": 64, "D": 60, "E": 24, "F": 70}, target=["F2"]),
             "excel": SORTBY_BOX,
             "after": "<p>T05 is first, because its price of 25 is the highest. T04 is last with 8. You can also show more columns: <strong>=SORTBY(A2:C9,D2:D9,-1)</strong>.</p>",
             "cheat": [{"code": "=SORTBY(A2:A9,D2:D9,-1)", "say": "Shows column A in the order of column D, largest first"}],
             "remember": rem(15)},
            {"type": "learn", "title": "Somebody adds a column",
             "html": "<p>Both formulas on this sheet sort the tools by price. Which one is safer?</p>"
                     "<ol><li>Click <strong>B1</strong>, then click <strong>Insert Column</strong>. A new empty column comes before the price.</li><li>Look at the two lists. Empty cells show 0 in a spill.</li><li>Click <strong>E2</strong> and then <strong>I2</strong>, and read the formulas.</li></ol>",
             "image": img("a-new-column", "Somebody adds a column before the price. SORT still uses column 2, which is now the wrong column. SORTBY still uses the price column"),
             "sheet": arr(table(["Tool", "Price"], small) | {"D1": "SORT", "D2": "=SORT(A2:B6,2)", "H1": "SORTBY", "H2": "=SORTBY(A2:B6,B2:B6)"}, 11, 8, {"A": 70, "B": 60, "C": 24, "D": 72, "E": 60, "F": 60, "G": 24, "H": 76, "I": 60, "J": 60, "K": 60}, insdel=True, target=["B1"]),
             "after": "<p>SORT still says <strong>2</strong>, but column 2 is the new empty column, so the prices are not in order any more. SORTBY says <strong>C2:C6</strong> now. Excel changed it for you, so that list is still correct.</p>",
             "remember": rem(13)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2:A5 holds Red, Blue, Green, Pink. B2:B5 holds 7, 2, 9, 4. What does =SORTBY(A2:A5,B2:B5) show?",
             "options": ["Blue, Pink, Red, Green", "Green, Red, Pink, Blue", "Blue, Green, Pink, Red", "2, 4, 7, 9"], "answer": 0, "explain": "The numbers decide the order: 2, 4, 7, 9. With no direction, Excel starts with the smallest. You see only the colours."},
            {"type": "fill", "ask": "A2:C9 holds the code, the tool and the price. Fill in the gaps.",
             "code": ["Cheapest first: =SORT(A2:C9,[[3]])", "Most expensive first: =SORT(A2:C9,3,[[-1]])", "Only the codes, cheapest first: =SORTBY([[A2:A9]],[[C2:C9]])"], "extra": ["2", "A2:C9"],
             "explain": "SORT needs the number of the column. SORTBY needs the column itself."},
            {"type": "code", "title": "Your turn: the longest hires",
             "html": "<p>Which customers keep a tool for the longest time?</p><p>In <strong>E2</strong>, show the <strong>whole list</strong> (columns A to C) with the <strong>most days</strong> at the top. Use SORT.</p>",
             "sheet": arr(table(["Name", "Tool", "Days"], hires) | {"E1": "Name", "F1": "Tool", "G1": "Days"}, 7, 10, WS | {"A": 66, "E": 66}, target=["E2"]),
             "hint": "The days are in the third column of A2:C8. Largest first is -1.",
             "checks": [fn("E2", "SORT"), spills("E2:G8"), shows("E2:G8", [[a, b, int(c)] for a, b, c in sorted(hires, key=lambda r: -int(r[2]))], "The longest hire is at the top and the shortest is at the bottom")],
             "solution": ["E2: =SORT(A2:C8,3,-1)"]},
            {"type": "code", "title": "Your turn: the best customers",
             "html": "<p>The shop wants to thank its best customers, but it does not want to show how much they spent.</p><p>In <strong>E2</strong>, list only the <strong>names</strong>. The person who <strong>spent the most</strong> must be first.</p>",
             "sheet": arr(table(["Name", "Visits", "Spent"], spend) | {"E1": "Thank you"}, 5, 9, {"A": 70, "B": 62, "C": 62, "D": 24, "E": 96}, target=["E2"]),
             "hint": "Show A2:A7. Sort by C2:C7, not by the visits.",
             "checks": [fn("E2", "SORTBY"), spills("E2:E7"), shows("E2:E7", one(r[0] for r in sorted(spend, key=lambda r: -int(r[2]))), "The names go from the most money to the least")],
             "solution": ["E2: =SORTBY(A2:A7,C2:C7,-1)"]},
            {"type": "code", "title": "Find the mistake: staff scores",
             "html": "<p><strong>E2</strong> should list the names of the staff with the <strong>highest score first</strong>. It shows an error, and there is a second mistake too. Fix the formula.</p>",
             "sheet": arr(table(["Name", "Team", "Score"], rate) | {"E1": "Best first", "E2": "=SORTBY(A2:A7,C2:C6,1)"}, 5, 9, {"A": 66, "B": 78, "C": 62, "D": 24, "E": 92}, open=["E2"], target=["E2"]),
             "hint": "Count the rows in the two lists. Then look at the last part: does 1 give the highest score first?",
             "checks": [fn("E2", "SORTBY"), spills("E2:E7"), shows("E2:E7", one(r[0] for r in sorted(rate, key=lambda r: -int(r[2]))), "All six names are there, with the highest score first")],
             "solution": ["E2: =SORTBY(A2:A7,C2:C7,-1)"]},
        ]})

    # ---------- Lesson 5: UNIQUE ----------
    messy = [[r[0], "Drill " if r[0] == "T03" else r[1]] for r in KIT]
    paid = [["H1", "Saw", "30"], ["H2", "Drill", "36"], ["H3", "Mixer", "75"], ["H4", "Drill", "24"], ["H5", "Saw", "15"], ["H6", "Ladder", "40"], ["H7", "Drill", "12"], ["H8", "Mixer", "50"]]
    by = {t: sum(int(p) for _, k, p in paid if k == t) for t in sorted({r[1] for r in paid})}
    assert by == {"Drill": 72, "Ladder": 40, "Mixer": 125, "Saw": 45}
    towns = [["Ana", "Westbury"], ["Ben", "Ashton"], ["Chloe", "Milford"], ["Dev", "Ashton"], ["Ela", "Westbury"], ["Finn", "Croft"], ["Gia", "Ashton"], ["Hugo", "Milford"]]
    tset = sorted({t for _, t in towns})
    buyers = [["Mon", "Kim"], ["Mon", "Raj"], ["Tue", "Kim"], ["Wed", "Sol"], ["Thu", "Raj"], ["Thu", "Tess"], ["Fri", "Kim"], ["Sat", "Uma"]]
    once = [n for _, n in buyers if sum(b == n for _, b in buyers) == 1]
    broken = [["Jan", "Drill"], ["Feb", "Saw"], ["Mar", "Drill"], ["Apr", "Mixer"], ["May", "Saw"], ["Jun", "Ladder"], ["Jul", "Drill"]]
    WU = {"A": 58, "B": 78, "C": 24, "D": 84, "E": 70}
    out.append({
        "id": "unique-function", "title": "UNIQUE",
        "summary": "List each different value once, put the list in A to Z order, and build a small report that grows by itself.",
        "steps": [
            {"type": "learn", "title": "Each value once",
             "html": BEYOND.format("This lesson is not in the list of MO-211 exam topics, but people use it at work every day.")
                     + "<p>The shop has eight tools. How many <strong>kinds</strong> of tool are there?</p><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=UNIQUE(B2:B9)</strong> and press <kbd>Enter</kbd>.</li><li>In <strong>E2</strong>, type <strong>=COUNTA(D2#)</strong> to count them.</li><li>Change <strong>B9</strong> to <strong>Jack</strong>, and then to <strong>Saw</strong>. Look at D and E each time.</li></ol>",
             "terms": [term("UNIQUE")],
             "image": img("unique-each-value-once", "A list with Drill three times, Saw two times and three other tools. UNIQUE makes a list of five different tools"),
             "sheet": arr(table(["Code", "Tool"], [r[:2] for r in KIT]) | {"D1": "Kinds", "E1": "Count"}, 5, 10, WU, open=["B9"], target=["D2", "E2"]),
             "excel": UNIQUE_BOX,
             "after": "<p>At first there were <strong>5</strong> kinds. A new tool, Jack, took the place of the sander, so there were still 5. With a second Saw at the bottom, there are only <strong>4</strong>.</p>",
             "cheat": [{"code": "=UNIQUE(B2:B9)", "say": "Lists each different value in B2:B9 once"}]},
            {"type": "learn", "title": "From A to Z",
             "html": "<p>UNIQUE does not sort. Look: Saw comes before Ladder. Put SORT <strong>around</strong> UNIQUE.</p><!--term-->"
                     "<ol><li>Click <strong>D2</strong> and change the formula to <strong>=SORT(UNIQUE(B2:B9))</strong>.</li><li>Check that there are <strong>two</strong> brackets at the end.</li></ol>",
             "terms": [term("Nested functions")],
             "image": img("nested-functions-inside-first", "The formula =SORT(UNIQUE(B2:B9)). Step 1: UNIQUE, on the inside, makes a list. Step 2: SORT, on the outside, puts it in order from A to Z"),
             "sheet": arr(table(["Code", "Tool"], [r[:2] for r in KIT]) | {"D1": "Kinds", "D2": "=UNIQUE(B2:B9)"}, 5, 10, WU, open=["D2"], target=["D2"]),
             "excel": NEST_BOX,
             "after": "<p>Excel works from the <strong>inside</strong> to the <strong>outside</strong>. First UNIQUE makes a list of five tools. Then SORT puts that list in order.</p>",
             "cheat": [{"code": "=SORT(UNIQUE(B2:B9))", "say": "Each different value once, from A to Z"}],
             "remember": rem(16)},
            {"type": "quiz", "ask": "C2:C50 holds the town of each customer. Which formula tells you how many different towns there are?",
             "options": ["=COUNTA(UNIQUE(C2:C50))", "=UNIQUE(COUNTA(C2:C50))", "=COUNTA(SORT(C2:C50))", "=SUM(UNIQUE(C2:C50))"], "answer": 0, "explain": "The inside function works first: UNIQUE makes the list, then COUNTA counts it. SUM adds up numbers, but towns are text."},
            {"type": "learn", "title": "Why is Drill there twice?",
             "html": "<p>Here, UNIQUE shows Drill two times. One of the drills has an extra space at the end that you cannot see.</p>"
                     "<ol><li>In <strong>E2</strong>, type <strong>=LEN(D2#)</strong>. It counts the letters. One Drill has 5 and the other one has 6.</li><li>Click <strong>B4</strong> and type <strong>Drill</strong> again, with no space. Look at column D.</li></ol>",
             "image": img("an-extra-space", "Drill has 5 characters. Drill with an extra space has 6. For UNIQUE, they are two different values"),
             "sheet": arr(table(["Code", "Tool"], messy) | {"D1": "Kinds", "E1": "Letters", "D2": "=UNIQUE(B2:B9)"}, 5, 10, WU, open=["B4"], target=["E2", "B4"]),
             "excel": CASE_BOX,
             "after": "<p>Is the list long? Then let TRIM take out the extra spaces: <strong>=UNIQUE(TRIM(B2:B9))</strong>.</p>",
             "remember": rem(17)},
            {"type": "learn", "title": "Only one of them",
             "html": "<p>Now another question: which tools does the shop have only <strong>one</strong> of? If one of these breaks, there is no spare.</p><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=UNIQUE(B2:B9,,TRUE)</strong>. There are <strong>two</strong> commas.</li><li>Press <kbd>Enter</kbd> and compare the answer with column B.</li></ol>",
             "terms": [term("Exactly once")],
             "image": img("once-or-exactly-once", "Two ways to use UNIQUE on Drill, Drill, Saw and Mixer. The normal way shows Drill, Saw and Mixer. Exactly once shows only Saw and Mixer"),
             "sheet": arr(table(["Code", "Tool"], [r[:2] for r in KIT]) | {"D1": "Only one"}, 5, 10, WU, target=["D2"]),
             "after": "<p>Drill and Saw are not in the list, because the shop has more than one. Between the two commas is the second part, for comparing columns. You do not need it here, so it stays empty.</p>",
             "cheat": [{"code": "=UNIQUE(B2:B9,,TRUE)", "say": "Lists only the values that appear one time"}],
             "remember": rem(18)},
            {"type": "quiz", "title": "Predict the result", "ask": "A2:A7 holds Tea, Milk, Tea, Juice, Milk, Water. What does =UNIQUE(A2:A7,,TRUE) show?",
             "options": ["Juice and Water", "Tea, Milk, Juice and Water", "Tea and Milk", "Juice, Milk, Tea and Water"], "answer": 0, "explain": "Tea and Milk appear two times, so they are left out. Without TRUE, you would see all four drinks."},
            {"type": "learn", "title": "A report that grows by itself",
             "html": "<p>How much money did each kind of tool bring in? Two formulas make the whole report.</p>"
                     "<ol><li>In <strong>E2</strong>, type <strong>=SORT(UNIQUE(B2:B9))</strong>.</li><li>In <strong>F2</strong>, type <strong>=SUMIFS(C2:C9,B2:B9,E2#)</strong>. The # gives one total for every tool in the list.</li><li>Change <strong>B2</strong> to <strong>Jack</strong>. The report gets a new row.</li></ol>",
             "image": img("a-report-with-two-formulas", "A report made by two formulas. SORT and UNIQUE make the list of tools. SUMIFS with E2# gives a total for each one: Drill 72, Ladder 40, Mixer 125, Saw 45"),
             "sheet": arr(table(["Hire", "Tool", "Paid"], paid) | {"E1": "Tool", "F1": "Total"}, 6, 10, {"A": 54, "B": 74, "C": 58, "D": 24, "E": 76, "F": 66}, open=["B2"], target=["E2", "F2"]),
             "after": "<p>At first the mixers brought in the most: <strong>125</strong>. You did not fill anything down, and the new tool got its own total at once.</p>",
             "cheat": [{"code": "=SUMIFS(C2:C9,B2:B9,E2#)", "say": "One total for every value in the spill that starts in E2"}]},
            {"type": "fill", "ask": "Column B holds the names of customers. Fill in the gaps.",
             "code": ["Each name once: =UNIQUE([[B2:B40]])", "Each name once, from A to Z: =[[SORT]](UNIQUE(B2:B40))", "How many different names: =[[COUNTA]](UNIQUE(B2:B40))", "People who came only one time: =UNIQUE(B2:B40[[,,]]TRUE)"], "extra": [",", "SUM"],
             "explain": "UNIQUE is on the inside, so it works first. Exactly once is the third part, so it needs two commas."},
            {"type": "code", "title": "Your turn: where do they live?",
             "html": "<p>The shop wants to send a van to every town where it has a customer.</p><ol><li>In <strong>D2</strong>, list each <strong>town</strong> once, from <strong>A to Z</strong>.</li><li>In <strong>E2</strong>, count the towns in your list. Use the <strong>#</strong> sign.</li></ol>",
             "sheet": arr(table(["Name", "Town"], towns) | {"D1": "Towns", "E1": "Count"}, 5, 10, {"A": 66, "B": 84, "C": 24, "D": 88, "E": 66}, target=["D2", "E2"]),
             "hint": "Put SORT around UNIQUE. To count text, use COUNTA.",
             "checks": [fn("D2", "UNIQUE"), spills(f"D2:D{1 + len(tset)}"), shows(f"D2:D{1 + len(tset)}", one(tset), "Each town is there once, from A to Z"), hashes("E2", "D2#"), val("E2", len(tset), True)],
             "solution": ["D2: =SORT(UNIQUE(B2:B9))", "E2: =COUNTA(D2#)"]},
            {"type": "code", "title": "Your turn: only one visit",
             "html": "<p>The shop wants to write to the people who came only <strong>one time</strong> this week, to ask them to come back.</p><p>In <strong>D2</strong>, list the names that are in column B <strong>exactly once</strong>.</p>",
             "sheet": arr(table(["Day", "Name"], buyers) | {"D1": "Write to"}, 5, 10, WU, target=["D2"]),
             "hint": "Use UNIQUE with TRUE as its third part. Leave the second part empty.",
             "checks": [fn("D2", "UNIQUE"), spills(f"D2:D{1 + len(once)}"), shows(f"D2:D{1 + len(once)}", one(once), "The list shows Sol, Tess and Uma")],
             "solution": ["D2: =UNIQUE(B2:B9,,TRUE)"]},
            {"type": "code", "title": "Find the mistake: broken only once",
             "html": "<p>Each month, the shop writes down one tool that broke. <strong>D2</strong> should list the tools that broke only <strong>one time</strong>. It shows the whole list. Find the small mistake and fix it.</p>",
             "sheet": arr(table(["Month", "Broken"], broken) | {"D1": "One time", "D2": "=UNIQUE(B2:B8,TRUE)"}, 5, 10, WU | {"A": 66}, open=["D2"], target=["D2"]),
             "hint": "TRUE is in the second place now. Which place does it need?",
             "checks": [fn("D2", "UNIQUE"), spills("D2:D3"), shows("D2:D3", [["Mixer"], ["Ladder"]], "The list shows only the mixer and the ladder")],
             "solution": ["D2: =UNIQUE(B2:B8,,TRUE)"]},
        ]})

    # ---------- Lesson 6: SEQUENCE and RANDARRAY ----------
    crew = ["Ana", "Ben", "Chloe", "Dev", "Ela", "Finn"]
    WQ = {"A": 70, "B": 66, "C": 66, "D": 66, "E": 66, "F": 66}
    out.append({
        "id": "sequence-and-randarray", "title": "SEQUENCE and RANDARRAY",
        "summary": "Make number lists of any size with SEQUENCE, fill cells with random numbers, keep them, and put names in a random order.",
        "steps": [
            {"type": "learn", "title": "Numbers from one formula",
             "html": BEYOND.format("SEQUENCE is not in the list of MO-211 exam topics, but RANDARRAY is. They work in the same way, so learn both.")
                     + "<p>The shop needs numbers for its tickets and its shelves.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>A2</strong>, type <strong>=SEQUENCE(5)</strong>. You get five numbers, one under the other.</li><li>In <strong>C2</strong>, type <strong>=SEQUENCE(3,4)</strong>. You get 3 rows and 4 columns.</li><li>Look at the order of the numbers in the block.</li></ol>",
             "terms": [term("SEQUENCE"), term("Rows and columns")],
             "image": img("sequence-across-then-down", "The block of =SEQUENCE(3,4). An arrow goes across the first row, 1 to 4, then to the next row, 5 to 8, and then to 9 to 12"),
             "sheet": arr({"A1": "Tickets", "C1": "Shelves"}, 6, 8, WQ | {"B": 24}, target=["A2", "C2"]),
             "excel": SEQ_BOX,
             "after": "<p>You read a page in the same way: across the line, and then down to the next one.</p>",
             "cheat": [{"code": "=SEQUENCE(3,4)", "say": "The numbers 1 to 12 in 3 rows and 4 columns"}],
             "remember": rem(20)},
            {"type": "learn", "title": "Start and step",
             "html": "<p>The third part is the first number. The fourth part is how much Excel adds each time.</p><!--term-->"
                     "<ol><li>In <strong>A2</strong>, type <strong>=SEQUENCE(5,1,10,10)</strong>. This gives 10, 20, 30, 40 and 50.</li><li>In <strong>C2</strong>, type <strong>=SEQUENCE(5,1,100,-20)</strong> to count down from 100.</li><li>In <strong>E2</strong>, type <strong>=SEQUENCE(4,,0,5)</strong>. The second part is empty, so Excel uses 1 column.</li></ol>",
             "terms": [term("Start and step")],
             "image": img("sequence-four-parts", "The formula =SEQUENCE(5,1,10,10) in four parts: 5 rows, 1 column, start at 10, add 10 each time. The answers are 10, 20, 30, 40 and 50"),
             "sheet": arr({"A1": "Tens", "C1": "Down", "E1": "Fives"}, 6, 8, WQ | {"B": 24, "D": 24}, target=["A2", "C2", "E2"]),
             "after": "<p>A step below 0 makes the numbers go down. With a step of 0.5, you would get 10, 10.5, 11 and so on.</p>",
             "cheat": [{"code": "=SEQUENCE(5,1,10,10)", "say": "5 rows, 1 column, start at 10, add 10 each time"}],
             "remember": rem(19)},
            {"type": "quiz", "ask": "Which formula gives 2, 4, 6, 8, 10 and 12, one under the other?",
             "options": ["=SEQUENCE(6,1,2,2)", "=SEQUENCE(1,6,2,2)", "=SEQUENCE(12,1,2,2)", "=SEQUENCE(6,2)"], "answer": 0, "explain": "There are 6 numbers, so 6 rows and 1 column. Start at 2 and add 2 each time. The first part is how many rows, not the last number."},
            {"type": "learn", "title": "Random numbers",
             "html": "<p>For a game on its open day, the shop needs five throws of a <strong>dice</strong>. RANDARRAY has five parts: rows, columns, smallest number, biggest number, and TRUE for whole numbers.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>B2</strong>, type <strong>=RANDARRAY(5,1,1,6,TRUE)</strong> and press <kbd>Enter</kbd>.</li><li>Change the name in <strong>A2</strong>. Look at column B!</li><li>Click <strong>Calculate Now</strong> or press <kbd>F9</kbd> a few times.</li><li>Click <strong>B2</strong> and take out <strong>,TRUE</strong>. What do the numbers look like now?</li></ol>",
             "terms": [term("RANDARRAY"), term("Whole number")],
             "image": img("randarray-five-parts", "The formula =RANDARRAY(5,1,1,6,TRUE) in five parts: 5 rows, 1 column, smallest 1, biggest 6, and TRUE for whole numbers. Five dice show the results"),
             "sheet": arr({"A1": "Player", "B1": "Dice"} | {f"A{r}": n for r, n in enumerate(crew[:5], 2)}, 4, 8, {"A": 74, "B": 92, "C": 60, "D": 60}, adv=["calc", "arrays"], open=["A2"], target=["B2"]),
             "excel": RAND_BOX,
             "after": "<p>Your numbers are different from everybody else's. A change anywhere on the sheet makes Excel calculate again, and then all the random numbers change.</p>",
             "cheat": [{"code": "=RANDARRAY(5,1,1,6,TRUE)", "say": "Five random whole numbers from 1 to 6"}],
             "remember": rem(21, 23)},
            {"type": "learn", "title": "Keep the numbers",
             "html": "<p>The game is over and you want to keep the results. Turn the formula into plain numbers.</p>"
                     "<ol><li>Select <strong>B2:B6</strong> and copy the cells.</li><li>Leave the same cells selected and click <strong>Paste Values</strong>.</li><li>Click <strong>B2</strong> and look at the formula bar. Then change the name in <strong>A2</strong>. The numbers stay.</li></ol>",
             "image": img("keep-random-numbers", "Before: a formula in B2, and the numbers change all the time. After copy and Paste Values: plain numbers that stay the same"),
             "sheet": arr({"A1": "Player", "B1": "Dice", "B2": "=RANDARRAY(5,1,1,6,TRUE)"} | {f"A{r}": n for r, n in enumerate(crew[:5], 2)}, 4, 8, {"A": 74, "B": 70, "C": 60, "D": 60}, adv=["pvals", "arrays"], fill=True, target=["B2"]),
             "excel": KEEP_BOX,
             "after": "<p>B2 holds a number now, not a formula, so there is nothing left to calculate.</p>",
             "remember": rem(22)},
            {"type": "quiz", "title": "Predict the result", "ask": "What does =SUM(SEQUENCE(4)) show?",
             "options": ["10", "4", "1", "24"], "answer": 0, "explain": "SEQUENCE(4) makes 1, 2, 3 and 4. SUM adds them up: 10."},
            {"type": "learn", "title": "A random order",
             "html": "<p>Six people want to try the new saw. Who goes first? Give each person a secret random number, and sort by it.</p>"
                     "<ol><li>In <strong>C2</strong>, type <strong>=SEQUENCE(6)</strong> for the places.</li><li>In <strong>D2</strong>, type <strong>=SORTBY(A2:A7,RANDARRAY(6))</strong>.</li><li>Click <strong>Calculate Now</strong> to mix the names again.</li></ol>",
             "image": img("random-order-of-names", "Each name gets a random number: Ana 0.71, Ben 0.12, Chloe 0.48. Sorted by these numbers, the order is Ben, Chloe, Ana"),
             "sheet": arr({"A1": "Name", "C1": "Place", "D1": "Turn"} | {f"A{r}": n for r, n in enumerate(crew, 2)}, 4, 9, {"A": 74, "B": 24, "C": 62, "D": 80}, adv=["calc", "arrays"], target=["C2", "D2"]),
             "excel": DRAW_BOX,
             "after": "<p>Every name is there once, and everybody has the same chance. The random numbers never go on the sheet. RANDARRAY(6) needs only the number of rows: there must be one number for each name.</p>",
             "cheat": [{"code": "=SORTBY(A2:A7,RANDARRAY(6))", "say": "Puts the six names in a random order"}]},
            {"type": "fill", "ask": "Fill in the gaps.",
             "code": ["The numbers 1 to 8, one under the other: =SEQUENCE([[8]])", "Start at 50 and add 5 each time, 4 rows: =SEQUENCE(4,1,[[50]],[[5]])", "Ten whole numbers from 1 to 100: =RANDARRAY(10,1,1,[[100]],[[TRUE]])"], "extra": ["FALSE", "1"],
             "explain": "SEQUENCE: rows, columns, start, step. RANDARRAY: rows, columns, smallest, biggest, whole number."},
            {"type": "code", "title": "Your turn: shelf labels",
             "html": "<p>The shop has 6 new shelves. The numbers start at <strong>100</strong> and go up in steps of <strong>5</strong>.</p><p>In <strong>A2</strong>, make the six numbers with one formula.</p>",
             "sheet": arr({"A1": "Shelf"}, 4, 9, {"A": 78, "B": 60, "C": 60, "D": 60}, target=["A2"]),
             "hint": "The order is rows, columns, start, step.",
             "checks": [fn("A2", "SEQUENCE"), spills("A2:A7"), shows("A2:A7", one(range(100, 126, 5)), "The shelves are 100, 105, 110, 115, 120 and 125")],
             "solution": ["A2: =SEQUENCE(6,1,100,5)"]},
            {"type": "code", "title": "Your turn: a test sheet",
             "html": "<p>You want to try a new report, but you have no real data yet. Make some numbers.</p><p>In <strong>B2</strong>, fill <strong>4 rows and 3 columns</strong> with random <strong>whole</strong> numbers from <strong>10 to 50</strong>.</p>",
             "sheet": arr({"A1": "Week", "B1": "Drills", "C1": "Saws", "D1": "Mixers", "A2": "1", "A3": "2", "A4": "3", "A5": "4"}, 5, 8, {"A": 62, "B": 66, "C": 66, "D": 70, "E": 60}, target=["B2"]),
             "hint": "The order is rows, columns, smallest, biggest, TRUE.",
             "checks": [spills("B2:D5"), random_("B2", 10, 50, "B2 gives whole numbers from 10 to 50")],
             "solution": ["B2: =RANDARRAY(4,3,10,50,TRUE)"]},
            {"type": "code", "title": "Your turn: lucky tickets",
             "html": "<p>Every customer gets a lucky number from <strong>1 to 99</strong>. The numbers must not change later.</p><ol><li>In <strong>B2</strong>, make 5 random whole numbers from 1 to 99.</li><li>Turn them into plain values in the <strong>same cells</strong>, B2 to B6.</li></ol>",
             "sheet": arr({"A1": "Name", "B1": "Lucky"} | {f"A{r}": n for r, n in enumerate(crew[:5], 2)}, 4, 8, {"A": 74, "B": 70, "C": 60, "D": 60}, adv=["pvals", "arrays"], fill=True, target=["B2"]),
             "hint": "Use RANDARRAY with 5 rows and 1 column first. Then copy B2:B6 and click Paste Values.",
             "checks": [random_("B2:B6", 1, 99, "B2 to B6 hold whole numbers from 1 to 99, with no formula", typed=True)],
             "solution": ["B2: =RANDARRAY(5,1,1,99,TRUE)", "Paste values B2:B6 to B2"]},
            {"type": "code", "title": "Find the mistake: ticket numbers",
             "html": "<p><strong>A2</strong> should make the ticket numbers <strong>201 to 206</strong>, one <strong>under</strong> the other. The numbers go the wrong way, and they start with the wrong number. Fix the formula.</p>",
             "sheet": arr({"A1": "Ticket", "A2": "=SEQUENCE(1,6,200)"}, 6, 9, {c: 66 for c in "ABCDEF"}, open=["A2"], target=["A2"]),
             "hint": "Which part is the rows, and which part is the columns? Then look at the start.",
             "checks": [fn("A2", "SEQUENCE"), spills("A2:A7"), shows("A2:A7", one(range(201, 207)), "The tickets are 201 to 206, one under the other")],
             "solution": ["A2: =SEQUENCE(6,1,201)"]},
        ]})

    # ---------- Lesson 7: Quiz and project ----------
    cost, inc, after = one(camp_cost(CAMP)), camp_income(CAMP), camp_income(ALL_CAMP)
    names = [r[1] for r in ALL_CAMP]
    out.append({
        "id": "lakeside-campsite-bookings", "title": "Quiz and Project: Lakeside Campsite Bookings",
        "summary": "Check the whole section with a quiz, then build a booking report for a campsite that grows by itself.",
        "steps": [
            {"type": "learn", "title": "Section 3 in a nutshell",
             "html": "<ul><li>One formula can <strong>spill</strong> into many cells. <strong>D2#</strong> means all of its answers.</li><li><strong>FILTER</strong> shows the rows that pass a test. Use <strong>*</strong> for and, <strong>+</strong> for or.</li>"
                     "<li><strong>SORT</strong> and <strong>SORTBY</strong> put a list in order in new cells.</li><li><strong>UNIQUE</strong> lists each value once.</li><li><strong>SEQUENCE</strong> makes number lists, and <strong>RANDARRAY</strong> makes random numbers.</li></ul>",
             "remember": rem(24)},
            {"type": "quiz", "ask": "D2 shows #SPILL!. What do you do first?",
             "options": ["Look for a cell in the way and empty it", "Type the formula again in every row", "Add If empty to the formula", "Press F9 to calculate again"], "answer": 0, "explain": "The answers need empty cells. When the way is free, they come back at once."},
            {"type": "quiz", "ask": "Which formula lists the names (A) of members who are under 18 (B) and have not paid (C)?",
             "options": ["=FILTER(A2:A30,(B2:B30<18)*(C2:C30=\"No\"),\"None\")", "=FILTER(A2:A30,(B2:B30<18)+(C2:C30=\"No\"),\"None\")", "=FILTER(A2:A30,AND(B2:B30<18,C2:C30=\"No\"),\"None\")", "=FILTER(A2:A30,B2:B30<18,C2:C30=\"No\")"], "answer": 0, "explain": "Both tests must be true, so multiply them. AND gives one answer for the whole list."},
            {"type": "quiz", "ask": "You want only the names, in the order of their scores. The scores must not show. Which function do you use?",
             "options": ["SORTBY", "SORT", "UNIQUE", "SEQUENCE"], "answer": 0, "explain": "SORTBY shows one list and uses another list for the order."},
            {"type": "quiz", "title": "Predict the result", "ask": "B2:B6 holds Oak, Elm, Oak, Ash, Elm. What does =SORT(UNIQUE(B2:B6)) show?",
             "options": ["Ash, Elm, Oak", "Oak, Elm, Ash", "Ash", "Ash, Elm, Elm, Oak, Oak"], "answer": 0, "explain": "UNIQUE lists each tree once: Oak, Elm, Ash. Then SORT puts them in order from A to Z."},
            {"type": "quiz", "ask": "What does =SEQUENCE(2,3,5) show in its first row?",
             "options": ["5, 6, 7", "5, 7, 9", "2, 3, 5", "5, 10, 15"], "answer": 0, "explain": "There are 2 rows and 3 columns, and the start is 5. The step is left out, so Excel adds 1."},
            {"type": "quiz", "ask": "You made a prize draw with RANDARRAY. Why do you paste the result as values?",
             "options": ["The order changes at the next calculation", "RANDARRAY can show the same name two times", "Excel deletes random numbers when you save", "Other people cannot read a formula"], "answer": 0, "explain": "Each calculation gives new random numbers, so the winners would change. Values stay the same."},
            {"type": "code", "title": "Project, part 1: the cost of each booking",
             "html": "<p><strong>Lakeside Campsite.</strong> The bookings are in a table called <strong>Bookings</strong>. The rate is the price for one night.</p><ol><li>In <strong>H2</strong>, outside the table, work out the cost of every booking with <strong>one</strong> formula: nights multiplied by the rate. Use the <strong>table names</strong>.</li><li>In <strong>J2</strong>, add up all the costs. Use <strong>H2#</strong>.</li></ol>",
             "sheet": camp({"H1": "Cost", "J1": "Total"}, 10, ["H2", "J2"]),
             "hint": "The first formula starts with =Bookings[Nights]. You can also drag down the column, and Excel writes the name.",
             "checks": [spills("H2:H11"), chk("uses_table", "H2", "H2 uses the table names", "{got}.", refs=["Bookings[Nights]", "Bookings[Rate]"]), shows("H2:H11", cost, "Every booking has the right cost"), hashes("J2", "H2#"), val("J2", 1220, True)],
             "solution": [f"H2: {COST_F}", "J2: =SUM(H2#)"]},
            {"type": "code", "title": "Project, part 2: income from each pitch",
             "html": "<p>A <strong>pitch</strong> is a place at the campsite. There are three types.</p><ol><li>In <strong>J2</strong>, list each type of pitch once, from <strong>A to Z</strong>.</li><li>In <strong>K2</strong>, work out the income of every type with <strong>one</strong> SUMIFS formula. Add up <strong>H2#</strong>, and use <strong>J2#</strong> for the types.</li></ol>",
             "sheet": camp({"H1": "Cost", "H2": COST_F, "J1": "Pitch", "K1": "Income"}, 11, ["J2", "K2"]),
             "hint": "J2: SORT around UNIQUE. K2: =SUMIFS(H2#, the Pitch column of the table, J2#).",
             "checks": [fn("J2", "UNIQUE"), spills("J2:J4"), shows("J2:J4", one(inc), "The three types are in order from A to Z"), fn("K2", "SUMIFS"), hashes("K2", "H2#", "J2#"), spills("K2:K4"), shows("K2:K4", one(inc.values()), "Each type has the right income")],
             "solution": [f"J2: {PITCH_F}", f"K2: {INCOME_F}"]},
            {"type": "code", "title": "Project, part 3: who has not paid?",
             "html": "<p>The office wants to write to the guests who have not paid.</p><ol><li>In <strong>J2</strong>, list the <strong>names</strong> of all the guests with <strong>No</strong> in the Paid column.</li><li>In <strong>K2</strong>, list only the names of the guests with a <strong>Cabin</strong> who have not paid.</li></ol><p>If there are none, show <strong>None</strong>. In J13 and K13, you can see how much they owe.</p>",
             "sheet": camp({"H1": "Cost", "H2": COST_F, "J1": "Not paid", "K1": "Cabins", "J12": "Owed", "K12": "Owed", "J13": OWED_F, "K13": '=SUMIFS(H2#,Bookings[Pitch],"Cabin",Bookings[Paid],"No")'}, 11, ["J2", "K2"]),
             "hint": "Use FILTER with Bookings[Name]. For the cabins, multiply two tests, each in its own brackets.",
             "checks": [spills("J2:J6"), shows("J2:J6", one(owing(CAMP)[0]), "The first list has the five guests who have not paid"), if_empty("J2"), spills("K2:K3"), shows("K2:K3", one(owing(CAMP, "Cabin")[0]), "The second list has the two cabin guests"), if_empty("K2")],
             "solution": [f"J2: {UNPAID_F}", f"K2: {CABIN_F}"]},
            {"type": "code", "title": "Project, part 4: the biggest bookings",
             "html": "<p>In <strong>J2</strong>, list the <strong>names</strong> of all the guests. The guest with the <strong>highest cost</strong> must be first. Do not show the costs again.</p>",
             "sheet": camp({"H1": "Cost", "H2": COST_F, "J1": "By cost"}, 10, ["J2"]),
             "hint": "Show Bookings[Name] and sort it by H2#. Largest first is -1.",
             "checks": [fn("J2", "SORTBY"), spills("J2:J11"), shows("J2:J11", one(TOP), "The names go from Rossi, the highest cost, to Mbeki, the lowest")],
             "solution": [f"J2: {TOP_F}"]},
            {"type": "code", "title": "Project, part 5: a new booking",
             "html": "<p>The phone rings: a new guest! All your formulas are on this sheet. Do not change them.</p><ol><li>Type this booking in <strong>row 12</strong>, under the table: <strong>511</strong>, <strong>Moreau</strong>, <strong>Cabin</strong>, <strong>1</strong>, <strong>60</strong>, <strong>No</strong>.</li><li>Look at every list. Which ones got longer?</li></ol>",
             "sheet": camp({"H1": "Cost", "H2": COST_F, "J1": "Pitch", "K1": "Income", "L1": "Not paid", "M1": "Cabins", "J2": PITCH_F, "K2": INCOME_F, "L2": UNPAID_F, "M2": CABIN_F, "J6": "Total", "K6": "=SUM(H2#)", "J7": "Owed", "K7": OWED_F}, 13, ["A12"]),
             "hint": "Click A12 and type 511. The table grows when you press Enter. Then fill in the other cells of the row.",
             "checks": [chk("table", "A1", "The table Bookings goes down to row 12", "{got}.", name="Bookings", box="A1:F12"), spills("H2:H12"), val("K6", 1280, True, label="The total is 1280"), shows("K2:K4", one(after.values()), "The cabins bring in 660"),
                        shows("L2:L7", one(owing(ALL_CAMP)[0]), "Six guests have not paid"), shows("M2:M4", one(owing(ALL_CAMP, "Cabin")[0]), "Three of them have a cabin")],
             "solution": [f"{c}12: {v}" for c, v in zip("ABCDEF", NEW_CAMP)]},
            {"type": "code", "title": "Project, part 6: the prize draw",
             "html": "<p>The campsite gives a free weekend to one of its 11 guests.</p><ol><li>In <strong>H2</strong>, make the places 1 to 11 with SEQUENCE.</li><li>In <strong>J2</strong>, put all the names in a <strong>random order</strong>. The first name wins.</li></ol>",
             "sheet": camp({"H1": "Place", "J1": "Draw"}, 10, ["H2", "J2"], rows=ALL_CAMP, adv=["tables", "calc", "arrays"]),
             "hint": "Sort Bookings[Name] by 11 random numbers. RANDARRAY needs only the number of rows.",
             "checks": [fn("H2", "SEQUENCE"), spills("H2:H12"), shows("H2:H12", one(range(1, 12)), "The places are 1 to 11"), fn("J2", "SORTBY"), fn("J2", "RANDARRAY"), spills("J2:J12"), each_once("J2:J12", names, "Every guest is in the draw once")],
             "solution": ["H2: =SEQUENCE(11)", f"J2: {DRAW_F}"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do the whole project again in Excel. You need Microsoft 365, Excel 2021, Excel 2024 or Excel for the web.</li>"
                     "<li>Save your file and compare it with the model answer. The prize draw will be different, because it is random.</li></ol>"},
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
