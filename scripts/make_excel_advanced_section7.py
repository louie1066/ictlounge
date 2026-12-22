"""Builds content/excel-advanced/section-7.json (Excel Advanced, Section 7 Summarising Data). Run: python3 scripts/make_excel_advanced_section7.py
Diagrams: scripts/make_excel_advanced_diagrams.py 7. Test the tasks with: node scripts/test_excel_tasks.js excel-advanced
PR 7a (this file so far): lessons 1 to 3 (SUBTOTAL, subtotals, groups). PR 7b adds lessons 4 to 8 (pivot tables, pivot charts, exam task), notes and practice files.

Syllabus: Cambridge International AS & A Level IT (9626), 8.1 (SUBTOTAL) and 8.3 (subtotals and groups). All data and tasks are original. The key word cards (T)
and Remember sentences (REM) are as Mark approved them on 22 Dec 2026 (claude/excel-advanced-section7-proposal.md): do not reword them.
Microsoft support pages: SUBTOTAL always leaves out rows that a filter hides, 101 to 111 also leave out rows hidden by hand, and other subtotals in the range are
ignored; the Subtotal box works on an ordinary range, not on an Excel table; grand totals come from the detail rows; an outline has up to eight levels."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_advanced_section1 import XC, img, sheet, balance  # noqa: E402
from make_excel_advanced_section2 import fn, table  # noqa: E402

T = {
    "SUBTOTAL": ("Works out a total, average or count for the rows that a filter shows.", "=SUBTOTAL(9,C5:C12)", "SUBTOTAL"),
    "Function number": ("The first number in SUBTOTAL. It picks the calculation, such as 9 for SUM.", "=SUBTOTAL(9,C5:C12)", "9"),
    "Hidden row": ("A row that you hide yourself with Hide Rows, not with a filter.", "=SUBTOTAL(109,B5:B9)", "109"),
    "Subtotal": ("The total for one group in a list.", "Books Total", None),
    "Grand total": ("The total for the whole list.", "Grand Total", None),
    "At each change in": ("The column that Excel watches. When its value changes, Excel adds a subtotal.", "At each change in: Stall", "Stall"),
    "Group": ("Rows or columns that you can open and close together.", "Data > Outline > Group", None),
    "Outline": ("The lines and buttons at the edge of the sheet that open and close groups.", "1 2 3 + \u2212", None),
    "Outline level": ("How much detail shows. Level 1 shows the least.", "1: only the grand total", None),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "SUM adds every row. SUBTOTAL leaves out the rows that a filter hides.",
       "9 is SUM, 1 is AVERAGE, 2 is COUNT, 3 is COUNTA, 4 is MAX and 5 is MIN.",
       "Use 109 instead of 9 to leave out rows that you hid yourself too.",
       "SUBTOTAL ignores other SUBTOTAL answers in its range, so nothing is counted twice.",
       "Sort by the group column first, or the same group can get more than one subtotal.",
       "Excel writes the SUBTOTAL formulas for you.",
       "To take the subtotals away, open the Subtotal box again and choose Remove All.",
       "Click 1, 2 or 3 to choose how much detail to show.",
       "Closing a group hides its rows. It does not delete them.",
       "Do not include the total row when you select the rows to group."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
SUM_BOX = {"win": "Alt + =", "mac": "Command + Shift + T", "note": "If a filter is on, <strong>AutoSum</strong> writes a SUBTOTAL formula for you, not SUM."}
HIDE_BOX = {"path": "Home > Format > Hide & Unhide > Hide Rows", "win": "Ctrl + 9", "note": "To bring a row back, select the rows above and below it. Then right-click and choose <strong>Unhide</strong>."}
SUB_BOX = {"path": "Data > Outline > Subtotal", "note": "If the button is grey, your list is an <strong>Excel table</strong>. Choose <strong>Table Design > Convert to Range</strong> first."}
MORE_BOX = {"path": "Data > Outline > Subtotal", "note": "Untick <strong>Replace current subtotals</strong> to keep the first subtotals and add another kind, such as an average. Tick <strong>Page break between groups</strong> to print each group on its own page."}
GROUP_BOX = {"path": "Data > Outline > Group", "win": "Shift + Alt + Right Arrow", "mac": "Command + Shift + K", "note": "If you did not select whole rows, Excel asks: <strong>Rows</strong> or <strong>Columns</strong>? You can group columns in the same way."}
EXAM_SORT = {"exam": True, "title": "Exam tip: sort first", "note": "If the task asks for a total <strong>for each</strong> team, town or type, sort by that column before you open the Subtotal box."}
EXAM_LEVEL = {"exam": True, "title": "Exam tip: show only the totals", "note": "If the task says to show only the subtotals and the grand total, click <strong>2</strong> before you print or take a screenshot."}


# ---------- Sheets ----------
def data(cells, cols, rows, adv, widths=None, head=1, **kw):
    """A sheet with a bold heading row (row head)."""
    return sheet(cells, cols, rows, **({"adv": adv} if adv else {}), widths=widths or {}, **({"bold": [k for k in (f"{c}{head}" for c in "ABCDEFG") if k in cells]} | kw))


def below(top, heads, rows, at=4):
    """The table starts at row at, with the cells of top (the answers) above it."""
    return top | {f"{k[0]}{int(k[1:]) + at - 1}": v for k, v in table(heads, rows).items()}


def subs(heads, rows, by, cols):
    """The cells and groups after Data > Subtotal (Sum), worked out here so that a sheet can start with subtotals. by and cols are column numbers from 0."""
    out, groups, blocks, r = [heads], {}, [], 2
    for row in rows:
        if blocks and blocks[-1][0] == row[by]:
            blocks[-1][1].append(row)
        else:
            blocks.append((row[by], [row]))
    for name, part in blocks:
        a, z = r, r + len(part) - 1
        out += part + [[f"{name} Total" if c == by else f"=SUBTOTAL(9,{'ABCDEFG'[c]}{a}:{'ABCDEFG'[c]}{z})" if c in cols else "" for c in range(len(heads))]]
        groups[f"{a}:{z}"] = 2
        r = z + 2
    out.append(["Grand Total" if c == by else f"=SUBTOTAL(9,{'ABCDEFG'[c]}2:{'ABCDEFG'[c]}{r - 2})" if c in cols else "" for c in range(len(heads))])
    groups[f"2:{r - 1}"] = 1
    cells = {f"{'ABCDEFG'[c]}{n}": v for n, row in enumerate(out, 1) for c, v in enumerate(row) if v}
    totals = [n for n, row in enumerate(out, 1) if n > 1 and str(row[by]).endswith(" Total")]
    return cells, {"groups": groups}, totals


def bold_totals(cells, totals, by="A"):
    return [k for k in ("A1", "B1", "C1", "D1") if k in cells] + [f"{by}{n}" for n in totals]


def groups(is_, label, level=1):
    return fix(chk("groups", "A1", label, "{got}.", is_=is_, level=level))


def shows(rows, label):
    return fix(chk("rows_shown", "A1", label, "{got}.", is_=rows))


def tot(cells, rows, label):
    return fix(chk("values", cells, label, "{got}.", is_=rows))


def lessons():
    out = []

    # ---------- Lesson 1: SUBTOTAL ----------
    swim = [["Goggles", "Blue", "14"], ["Cap", "Red", "9"], ["Towel", "Blue", "6"], ["Fins", "Black", "5"], ["Goggles", "Black", "11"], ["Cap", "Blue", "20"], ["Towel", "Red", "8"], ["Fins", "Blue", "3"]]
    every, blue = sum(int(r[2]) for r in swim), sum(int(r[2]) for r in swim if r[1] == "Blue")
    teams = [["Red", "40"], ["Blue", "35"], ["Green", "50"], ["Gold", "25"], ["Pink", "30"]]
    points = sum(int(r[1]) for r in teams)
    cafe = table(["Item", "Sales"], [["Soup", "120"], ["Pie", "90"], ["Food", "=SUBTOTAL(9,B2:B3)"], ["Tea", "60"], ["Juice", "80"], ["Drinks", "=SUBTOTAL(9,B5:B6)"], ["Total", "=SUM(B2:B7)"]])
    pets = [["Amy", "Dog", "12"], ["Raj", "Cat", "8"], ["Zoe", "Dog", "15"], ["Leo", "Rabbit", "6"], ["Ivy", "Cat", "9"], ["Sam", "Dog", "10"], ["Nia", "Rabbit", "7"], ["Tom", "Dog", "14"]]
    dogs = [int(r[2]) for r in pets if r[1] == "Dog"]
    shops = [["Pier", "320"], ["Mall", "430"], ["Park", "90"], ["Dock", "300"], ["Hill", "150"]]
    openn = [320, 430, 300]
    out.append({
        "id": "the-subtotal-function", "title": "The SUBTOTAL Function",
        "summary": "Add up, count or average only the rows that a filter shows.",
        "steps": [
            {"type": "learn", "title": "Add up only what you can see",
             "html": "<p>This is what a swim shop sold. B1 uses SUM and B2 uses SUBTOTAL. Now they show the same number.</p><!--term--><!--term-->"
                     "<ol><li>Click the filter arrow beside <strong>Colour</strong>.</li><li>Leave a tick only on <strong>Blue</strong>, then click <strong>OK</strong>. Watch B1 and B2.</li></ol>",
             "terms": [term("SUBTOTAL"), term("Function number")],
             "image": img("sum-or-subtotal", "The same filtered list added up in two ways. SUM still adds the hidden rows and gives 40. SUBTOTAL adds only the rows that show and gives 25"),
             "sheet": data(below({"A1": "SUM", "B1": "=SUM(C5:C12)", "A2": "SUBTOTAL", "B2": "=SUBTOTAL(9,C5:C12)"}, ["Item", "Colour", "Sold"], swim), 4, 13, [], {"A": 96, "B": 92, "C": 76}, head=4, sort=True, filter={"box": "A4:C12"}),
             "excel": SUM_BOX,
             "after": f"<p>B1 still shows <strong>{every}</strong>, because SUM adds the hidden rows too. B2 shows <strong>{blue}</strong>, the total for the blue items. The totals are <strong>above</strong> the list, so the filter never hides them.</p>",
             "cheat": [{"code": "=SUBTOTAL(9,C5:C12)", "say": "Add up the rows that show"}, {"code": "=SUBTOTAL(1,C5:C12)", "say": "Average of the rows that show"}, {"code": "=SUBTOTAL(3,A5:A12)", "say": "Count the rows that show (text or numbers)"}],
             "remember": rem(1, 2)},
            {"type": "quiz", "ask": "C5:C12 holds prices. Which formula shows the highest price in the rows that the filter shows?",
             "options": ["=SUBTOTAL(4,C5:C12)", "=MAX(C5:C12)", "=SUBTOTAL(9,C5:C12)", "=SUBTOTAL(5,C5:C12)"], "answer": 0, "explain": "4 is MAX. The MAX function on its own also looks at the rows that the filter hides."},
            {"type": "learn", "title": "Rows that you hide yourself",
             "html": "<p>You can hide a row without a filter. Then the function number matters: B1 uses <strong>9</strong> and B2 uses <strong>109</strong>.</p><!--term-->"
                     "<ol><li>Click <strong>A7</strong> (Green).</li><li>Click <strong>Hide Rows</strong>. Compare B1 and B2.</li><li>Click <strong>Unhide Rows</strong> to bring it back.</li></ol>",
             "terms": [term("Hidden row")],
             "sheet": data(below({"A1": "With 9", "B1": "=SUBTOTAL(9,B5:B9)", "A2": "With 109", "B2": "=SUBTOTAL(109,B5:B9)"}, ["Team", "Points"], teams), 4, 10, ["hide"], {"A": 88, "B": 84}, head=4),
             "excel": HIDE_BOX,
             "after": f"<p>With Green hidden, B1 stays at <strong>{points}</strong> and B2 falls to <strong>{points - 50}</strong>. Add 100 to any function number to get the same change: 101 is AVERAGE, 103 is COUNTA.</p>",
             "cheat": [{"code": "=SUBTOTAL(109,B5:B9)", "say": "Leave out rows that you hid yourself too"}],
             "remember": rem(3)},
            {"type": "quiz", "title": "Predict the result", "ask": "C2:C4 holds 10, 20 and 30. A filter hides row 3. What does =SUBTOTAL(9,C2:C4) show?",
             "options": ["40", "60", "20", "30"], "answer": 0, "explain": "A filter hides the 20. SUBTOTAL leaves out filtered rows with 9 and with 109, so it adds 10 and 30."},
            {"type": "learn", "title": "Nothing is counted twice",
             "html": "<p>B4 and B7 are subtotals. The total in <strong>B8</strong> uses SUM, so it adds every sale and then adds the subtotals again.</p>"
                     "<p>Click <strong>B8</strong> and type <strong>=SUBTOTAL(9,B2:B7)</strong>.</p>",
             "sheet": data(cafe, 3, 9, [], {"A": 84, "B": 84}, bold=["A1", "B1", "A4", "A7", "A8"], open=["B8"], target=["B8"]),
             "after": "<p>The total changes from <strong>700</strong> to <strong>350</strong>. SUBTOTAL adds the four items and jumps over B4 and B7. It can do this only because B4 and B7 use SUBTOTAL too.</p>",
             "remember": rem(4)},
            {"type": "fill", "ask": "A filter is on. Show the average of D5:D20 for the rows that show.",
             "code": ["=[[SUBTOTAL]]([[1]],[[D5:D20]])"], "extra": ["AVERAGE", "9"],
             "explain": "1 is the function number for AVERAGE. AVERAGE on its own would use the hidden rows too."},
            {"type": "code", "title": "Your turn: the pet show",
             "html": "<p>These people entered a pet in a show.</p><ol><li>In <strong>B1</strong>, use SUBTOTAL to add up the fees in C5:C12.</li><li>In <strong>B2</strong>, use SUBTOTAL to count the owners in A5:A12.</li><li>Filter the list to show only the <strong>dogs</strong>.</li></ol>",
             "sheet": data(below({"A1": "Fees", "A2": "Owners"}, ["Owner", "Pet", "Fee"], pets), 4, 13, [], {"A": 84, "B": 84, "C": 64}, head=4, sort=True, target=["B1", "B2"]),
             "hint": "The owners are text, so use the function number for COUNTA. To filter, click a cell in the list and then Filter.",
             "checks": [fn("B1", "SUBTOTAL"), val("B1", sum(dogs), True), fn("B2", "SUBTOTAL"), val("B2", len(dogs), True),
                        chk("filtered", "A4:C12", "The list shows only the dogs", "{got}.", where={"col": "B", "in": ["Dog"]})],
             "solution": ["B1: =SUBTOTAL(9,C5:C12)", "B2: =SUBTOTAL(3,A5:A12)", "Filter A4:C12 by B: Dog"]},
            {"type": "code", "title": "Find the mistake: the closed shops",
             "html": "<p>Two shops closed, so someone hid rows 7 and 9 <strong>by hand</strong>. The answers in <strong>B1</strong> and <strong>B2</strong> still use the closed shops. Change both formulas, so that they use only the rows that show. Do not unhide the rows.</p>",
             "sheet": data(below({"A1": "Total", "B1": "=SUBTOTAL(9,B5:B9)", "A2": "Average", "B2": "=AVERAGE(B5:B9)"}, ["Shop", "Sales"], shops), 3, 10, ["hide"], {"A": 84, "B": 84}, head=4, open=["B1", "B2"], target=["B1", "B2"], state={"hidden": [7, 9]}),
             "hint": "For rows that you hide by hand, add 100 to the function number: 109 for SUM and 101 for AVERAGE.",
             "checks": [fn("B1", "SUBTOTAL"), val("B1", sum(openn), True), fn("B2", "SUBTOTAL"), val("B2", sum(openn) // 3, True), shows([1, 2, 4, 5, 6, 8], "The closed shops are still hidden")],
             "solution": ["B1: =SUBTOTAL(109,B5:B9)", "B2: =SUBTOTAL(101,B5:B9)"]},
        ]})

    # ---------- Lesson 2: Data > Subtotal ----------
    fair = [["Books", "Mon", "35"], ["Books", "Tue", "50"], ["Books", "Wed", "25"], ["Cakes", "Mon", "60"], ["Cakes", "Tue", "45"], ["Toys", "Mon", "20"], ["Toys", "Wed", "30"]]
    mixed = [fair[k] for k in (0, 3, 5, 1, 4, 6, 2)]
    quizt = [["Owls", "Ada", "8"], ["Owls", "Ben", "6"], ["Owls", "Cleo", "7"], ["Foxes", "Drew", "9"], ["Foxes", "Eve", "5"]]
    hire = [["Road", "Sat", "3", "24"], ["City", "Sat", "2", "12"], ["Kids", "Sat", "1", "5"], ["City", "Sun", "4", "24"], ["Road", "Sun", "5", "40"], ["Kids", "Sun", "2", "10"], ["City", "Mon", "1", "6"]]
    hc, _, ht = subs(["Bike", "Day", "Hours", "Paid"], sorted(hire, key=lambda r: r[0]), 0, [2, 3])
    by = {k: [sum(int(r[c]) for r in hire if r[0] == k) for c in (2, 3)] for k in ("City", "Kids", "Road")}
    trees = [["Oak", "North", "4"], ["Oak", "South", "6"], ["Pine", "North", "9"], ["Oak", "East", "2"], ["Pine", "East", "5"]]
    tc, ts, tt = subs(["Tree", "Park", "Planted"], trees, 0, [2])
    out.append({
        "id": "add-subtotals-to-a-list", "title": "Add Subtotals to a List",
        "summary": "Let Excel add a total under every group in a sorted list.",
        "steps": [
            {"type": "learn", "title": "A total for every group",
             "html": "<p>This list shows the money from three stalls at a fair. Excel can add a total under each stall.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>A2</strong>, then <strong>Subtotal</strong>.</li><li>At each change in: <strong>Stall</strong>. Use function: <strong>Sum</strong>. Add subtotal to: <strong>Money</strong>.</li><li>Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Subtotal"), term("Grand total"), term("At each change in")],
             "sheet": data(table(["Stall", "Day", "Money"], fair), 4, 13, ["outline", "subt"], {"A": 104, "B": 60, "C": 72}, sort=True),
             "excel": SUB_BOX,
             "after": "<p>Excel added four rows: <strong>Books Total</strong> (110), <strong>Cakes Total</strong> (105), <strong>Toys Total</strong> (50) and <strong>Grand Total</strong> (265). Click <strong>C5</strong> and look at the formula bar.</p>",
             "cheat": [{"code": "Data > Outline > Subtotal", "say": "Adds a total under each group"}],
             "remember": rem(6)},
            {"type": "learn", "title": "Why are there two Books totals?",
             "html": "<p>This is the same list, but it is not in order.</p>"
                     "<ol><li>Click <strong>A2</strong>, then <strong>Subtotal</strong>. Use the same choices and click <strong>OK</strong>. What a mess!</li><li>Click <strong>Undo</strong>.</li><li>Click <strong>A2</strong> and sort it <strong>A to Z</strong>. Then add the subtotals again.</li></ol>",
             "image": img("sort-before-subtotal", "The same list with subtotals in two ways. Not sorted, Books gets two subtotals, 35 and 50. Sorted first, Books gets one subtotal, 85"),
             "sheet": data(table(["Stall", "Day", "Money"], mixed), 4, 17, ["outline", "subt"], {"A": 104, "B": 60, "C": 72}, sort=True),
             "excel": EXAM_SORT,
             "after": "<p>Excel does not look for all the rows of a stall. It only sees that the name <strong>changes</strong>, and then it adds a total. When the list is sorted, each stall is in one block.</p>",
             "remember": rem(5)},
            {"type": "quiz", "ask": "A list holds Driver, Date and Miles. You want the total miles for each driver. What do you do first?",
             "options": ["Sort by Driver", "Sort by Miles", "Filter by Date", "Add up Miles with SUM"], "answer": 0, "explain": "Driver is the group column. Sort by it, then choose At each change in: Driver."},
            {"type": "learn", "title": "Averages, and back again",
             "html": "<p>Subtotals do not have to be totals.</p>"
                     "<ol><li>Click <strong>A2</strong>, then <strong>Subtotal</strong>.</li><li>At each change in: <strong>Team</strong>. Use function: <strong>Average</strong>. Add subtotal to: <strong>Score</strong>. Click <strong>OK</strong>.</li><li>Open <strong>Subtotal</strong> again and click <strong>Remove All</strong>.</li></ol>",
             "sheet": data(table(["Team", "Player", "Score"], quizt), 4, 11, ["outline", "subt"], {"A": 124, "B": 72, "C": 72}, sort=True),
             "excel": MORE_BOX,
             "after": "<p>Both teams have an average of <strong>7</strong>, and so does the whole list. Excel worked out the Grand Average from all five scores. After <strong>Remove All</strong>, your list is as it was.</p>",
             "remember": rem(7)},
            {"type": "quiz", "title": "Predict the result", "ask": "A sorted list has 5 different towns. You add a subtotal at each change in Town. How many new rows does Excel add?",
             "options": ["6", "5", "1", "10"], "answer": 0, "explain": "There is one subtotal for each town, and then one grand total: 5 + 1 = 6."},
            {"type": "fill", "ask": "Put the steps in order to show the total sales for each city.",
             "code": ["1. [[Sort]] the list by City", "2. Choose Data > Outline > [[Subtotal]]", "3. At each change in: [[City]]", "4. Add subtotal to: [[Sales]]"], "extra": ["Filter", "Total"],
             "explain": "Sort first. The group column goes in At each change in, and the numbers go in Add subtotal to."},
            {"type": "code", "title": "Your turn: the bike hire shop",
             "html": "<p>Show the total <strong>Hours</strong> and the total <strong>Paid</strong> for each kind of <strong>Bike</strong>, with a grand total at the end. The kinds of bike must be in order from A to Z.</p>",
             "sheet": data(table(["Bike", "Day", "Hours", "Paid"], hire), 5, 16, ["outline", "subt"], {"A": 104, "B": 60, "C": 68, "D": 64}, sort=True),
             "hint": "Sort by Bike first. In the Subtotal box, tick both Hours and Paid.",
             "checks": [tot(f"A{ht[k]}:D{ht[k]}", [[f"{b} Total", "", *by[b]]], f"Row {ht[k]} shows the totals for {b}") for k, b in enumerate(by)]
                       + [tot(f"A{ht[3]}:D{ht[3]}", [["Grand Total", "", sum(v[0] for v in by.values()), sum(v[1] for v in by.values())]], f"Row {ht[3]} shows the grand totals"), fn(f"D{ht[3]}", "SUBTOTAL")],
             "solution": ["Sort A2:D8 by A: A to Z", "Subtotal A1:D8 at each change in A: Sum of C, D"]},
            {"type": "code", "title": "Find the mistake: two Oak totals",
             "html": "<p>A town wants the total number of trees of each kind, but <strong>Oak</strong> and <strong>Pine</strong> are both there twice. Take the subtotals away, fix the list and add them again. The trees must be in order from A to Z.</p>",
             "sheet": data(tc, 4, 14, ["outline", "subt"], {"A": 100, "B": 68, "C": 76}, sort=True, bold=bold_totals(tc, tt), state=ts),
             "hint": "Open Subtotal and click Remove All. Sort by Tree. Then add the subtotals again.",
             "checks": [tot("A5:C5", [["Oak Total", "", 12]], "Row 5 shows one total for Oak"), tot("A8:C8", [["Pine Total", "", 14]], "Row 8 shows one total for Pine"), tot("A9:C10", [["Grand Total", "", 26], ["", "", ""]], "Row 9 shows the grand total, and nothing is under it")],
             "solution": ["Remove subtotals A1:C11", "Sort A2:C6 by A: A to Z", "Subtotal A1:C6 at each change in A: Sum of C"]},
        ]})

    # ---------- Lesson 3: groups ----------
    fc, fs, ft = subs(["Stall", "Day", "Money"], fair, 0, [2])
    trip = table(["Item", "Cost"], [["Bus", "120"], ["Train", "80"], ["Travel", "=SUM(B2:B3)"], ["Hotel", "300"], ["Food", "150"], ["Stay", "=SUM(B5:B6)"], ["Total", "=B4+B7"]])
    show = table(["Item", "Cost"], [["Wood", "85"], ["Paint", "40"], ["Lights", "125"], ["Stage", "=SUM(B2:B4)"], ["Hats", "30"], ["Coats", "95"], ["Costumes", "=SUM(B6:B7)"], ["Total", "=B5+B8"]])
    year = table(["Month", "Visits"], [["Jan", "210"], ["Feb", "190"], ["Mar", "240"], ["Spring", "=SUM(B2:B4)"], ["Apr", "260"], ["May", "310"], ["Summer", "=SUM(B6:B7)"], ["Total", "=B5+B8"]])
    out.append({
        "id": "groups-and-outlines", "title": "Groups and Outlines",
        "summary": "Close the details so that only the totals show, and open them again.",
        "steps": [
            {"type": "learn", "title": "Choose how much to show",
             "html": "<p>When you add subtotals, Excel also adds buttons beside the row numbers.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>2</strong> at the top left. Only the totals show.</li><li>Click <strong>1</strong>. Only the grand total shows.</li><li>Click <strong>3</strong> to see every row again.</li></ol>",
             "terms": [term("Outline"), term("Outline level")],
             "image": img("outline-levels", "The same list at three outline levels. Level 1 shows only the grand total, 265. Level 2 also shows the total for each stall. Level 3 shows every row"),
             "sheet": data(fc, 4, 13, ["outline", "subt"], {"A": 104, "B": 60, "C": 72}, sort=True, bold=bold_totals(fc, ft), state=fs),
             "excel": EXAM_LEVEL,
             "after": "<p>The totals never change, because the rows are only hidden. The row numbers jump, so you can see where rows are hidden.</p>",
             "cheat": [{"code": "1  2  3", "say": "Grand total, subtotals, every row"}],
             "remember": rem(8)},
            {"type": "learn", "title": "Make your own groups",
             "html": "<p>You can group rows without the Subtotal box. This list has its own totals.</p><!--term-->"
                     "<ol><li>Select <strong>A2:A3</strong> (Bus and Train) and click <strong>Group</strong>.</li><li>Select <strong>A5:A6</strong> (Hotel and Food) and click <strong>Group</strong>.</li><li>Click a <strong>\u2212</strong> button to close a group. Click <strong>+</strong> to open it.</li></ol>",
             "terms": [term("Group")],
             "sheet": data(trip, 3, 10, ["outline"], {"A": 84, "B": 72}, bold=["A1", "B1", "A4", "A7", "A8"]),
             "excel": GROUP_BOX,
             "after": "<p>The button is beside the <strong>total row</strong>, under the group. That is why the total row must stay out of the group. The total is still <strong>650</strong> when a group is closed.</p>",
             "cheat": [{"code": "Data > Outline > Group", "say": "Open and close the selected rows together"}],
             "remember": rem(9, 10)},
            {"type": "quiz", "ask": "B4 holds =SUM(B2:B3). You close the group with rows 2 and 3. What does B4 show?",
             "options": ["The same total as before", "0", "#REF!", "An empty cell"], "answer": 0, "explain": "The rows are hidden, not deleted. SUM still adds them."},
            {"type": "quiz", "title": "Predict the result", "ask": "A list has 12 rows of data in 3 groups, with subtotals and a grand total. You click 2. How many rows show under the heading?",
             "options": ["4", "3", "12", "1"], "answer": 0, "explain": "Level 2 shows the 3 subtotals and the grand total."},
            {"type": "fill", "ask": "A list has subtotals and a grand total. Match each level button with what it shows.",
             "code": ["Every row: [[3]]", "Only the grand total: [[1]]", "The subtotals and the grand total: [[2]]"], "extra": ["0", "4"],
             "explain": "A higher number shows more detail."},
            {"type": "code", "title": "Your turn: the school play",
             "html": "<p>Make this list shorter for the head teacher.</p><ol><li>Group the three things for the <strong>Stage</strong>.</li><li>Group the two things for the <strong>Costumes</strong>.</li><li>Close both groups, so that only the totals show.</li></ol>",
             "sheet": data(show, 3, 11, ["outline"], {"A": 96, "B": 72}, bold=["A1", "B1", "A5", "A8", "A9"]),
             "hint": "Select A2:A4 and click Group. Do the same for A6:A7. The button 1 closes both groups at once.",
             "checks": [groups(["2:4", "6:7"], "Rows 2 to 4 are one group and rows 6 to 7 are another"), shows([1, 5, 8, 9], "Only the heading and the totals show")],
             "solution": ["Group rows 2:4", "Group rows 6:7", "Show level 1"]},
            {"type": "code", "title": "Find the mistake: the lost totals",
             "html": "<p>Someone grouped the months for each season, but the group closes the season totals too. Change the groups, so that <strong>Spring</strong> and <strong>Summer</strong> stay on the screen. Then close the groups, so that only the totals show.</p>",
             "sheet": data(year, 3, 11, ["outline"], {"A": 88, "B": 76}, bold=["A1", "B1", "A5", "A8", "A9"], state={"groups": {"2:8": 1}}),
             "hint": "The total rows should not be in a group. Click A5, then Ungroup. Do the same for A8.",
             "checks": [groups(["2:4", "6:7"], "The months are in two groups, and the total rows are in none"), shows([1, 5, 8, 9], "Only the heading and the totals show")],
             "solution": ["Ungroup rows 5:5", "Ungroup rows 8:8", "Show level 1"]},
        ]})
    return out


def main():
    data_ = {"lessons": lessons()}
    balance(data_["lessons"])
    used = [t["word"] for les in data_["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data_["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(T) ^ set(used), set(REM[1:]) ^ set(said))
    for les in data_["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-7.json").write_text(json.dumps(data_, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-7.json", sum(len(x["steps"]) for x in data_["lessons"]), "steps")


if __name__ == "__main__":
    main()
