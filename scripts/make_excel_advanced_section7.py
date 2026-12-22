"""Builds content/excel-advanced/section-7.json (Excel Advanced, Section 7 Summarising Data). Run: python3 scripts/make_excel_advanced_section7.py
Diagrams: scripts/make_excel_advanced_diagrams.py 7 7b. Notes: scripts/make_excel_advanced_notes7.py. Practice files: scripts/make_excel_advanced_practice.py 7. Test the tasks with: node scripts/test_excel_tasks.js excel-advanced
Lessons 1 to 3: SUBTOTAL, subtotals and groups. Lessons 4 to 8: pivot tables, pivot charts (js/excel-pivot.js) and the exam task.

Syllabus: Cambridge International AS & A Level IT (9626), 8.1 (SUBTOTAL), 8.3 (subtotals, groups, pivot tables and pivot charts) and 17. All data and tasks are original. The key word cards (T)
and Remember sentences (REM) are as Mark approved them on 22 Dec 2026 (claude/excel-advanced-section7-proposal.md): do not reword them.
Microsoft support pages: SUBTOTAL always leaves out rows that a filter hides, 101 to 111 also leave out rows hidden by hand, and other subtotals in the range are
ignored; the Subtotal box works on an ordinary range, not on an Excel table; grand totals come from the detail rows; an outline has up to eight levels.
A pivot table's average grand total uses every record; to swap the axis and legend of a pivot chart, pivot the row and column labels; a refresh of an ordinary
range does not reach new rows under it, but an Excel table grows by itself; a pivot chart cannot be a scatter, stock or bubble chart. Checked 22 Dec 2026."""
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
    "Pivot table": ("A table that summarises a long list without any formulas.", "Insert > PivotTable", None),
    "Source data": ("The list that a pivot table gets its numbers from.", "Table/Range: A1:C8", "A1:C8"),
    "PivotTable Fields": ("The list of your column headings. Tick or drag them to build the table.", "\u2611 Drink  \u2611 Sold", None),
    "Values area": ("The place for the numbers to add up, count or average.", "Values: Sum of Sold", "Sum of Sold"),
    "Rows area": ("Each different value in this field gets its own row.", "Rows: Type", "Type"),
    "Columns area": ("Each different value in this field gets its own column.", "Columns: Day", "Day"),
    "Pivot": ("To swap or move the fields to see the data in a new way.", "Rows \u2194 Columns", None),
    "Filters area": ("A field here gives one filter for the whole pivot table.", "Filters: Year", "Year"),
    "Value Field Settings": ("The box where you change Sum to Count, Average, Max or Min.", "Average of Metres", "Average"),
    "Refresh": ("Updates the pivot table after the source data changes.", "PivotTable Analyze > Refresh", None),
    "Pivot chart": ("A chart that is linked to a pivot table.", "PivotTable Analyze > PivotChart", None),
    "Axis (Categories)": ("The field along the bottom of the chart. It is the Rows field.", "Rows: Team", "Team"),
    "Legend (Series)": ("The field that gives each colour. It is the Columns field.", "Columns: Month", "Month"),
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
       "Do not include the total row when you select the rows to group.",
       "Every column needs a heading, and the list must have no empty rows or columns.",
       "Text fields go to Rows and number fields go to Values when you tick them.",
       "A pivot table does not change your source data.",
       "You cannot type over the totals in a pivot table. Change the source data instead.",
       "Put the field with the most different values in Rows, so the table is not too wide.",
       "Two fields in Rows make groups inside groups. The top field is the outer group.",
       "To take a field out, untick it. Your data stays safe.",
       "If you see Count when you want Sum, look for text in the number column.",
       "The grand total of an average uses all the records. It is not the average of the averages.",
       "If the numbers look old, choose Refresh. Newer versions of Excel can refresh by themselves.",
       "New rows under the list are not included until you change the data source.",
       "Filter the pivot chart and the pivot table changes too. It also works the other way.",
       "To swap the axis and the legend, swap the Rows and Columns fields.",
       "A pivot chart cannot be a scatter, stock or bubble chart."]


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

PIVOT_BOX = {"path": "Insert > PivotTable", "win": "Alt, N, V, T", "note": "Choose <strong>New Worksheet</strong> to put the pivot table on its own sheet. The <strong>PivotTable Fields</strong> list opens on the right when you click the pivot table."}
HEAD_BOX = {"exam": True, "title": "Exam tip: look at the list first", "note": "Check the headings, and look for empty rows, before you click PivotTable. Then check that the <strong>Table/Range</strong> covers the whole list."}
GONE_BOX = {"mouse": "Double-click a total. Excel opens a new sheet with the rows behind it.", "note": "This is a quick way to check where a number comes from. Your list does not change."}
WIDE_BOX = {"mouse": "Drag a field from one box to another at the bottom of the PivotTable Fields list.", "note": "To see each number as a part of the whole, right-click a total and choose <strong>Show Values As > % of Grand Total</strong>."}
DATE_BOX = {"mouse": "Right-click a date in the pivot table and choose <strong>Group</strong>. Then choose Months, Quarters or Years.", "note": "This turns a long list of dates into a few groups."}
SLICE_BOX = {"path": "PivotTable Analyze > Filter > Insert Slicer", "note": "A <strong>slicer</strong> is a box with one button for each item. It does the same job as a filter, and everyone can see what is chosen."}
VALUE_BOX = {"mouse": "Right-click a number in the pivot table and choose <strong>Value Field Settings</strong>.", "note": "Click <strong>Number Format</strong> in this box to choose the decimal places or a currency. The format stays when you move the fields."}
FRESH_BOX = {"path": "PivotTable Analyze > Data > Refresh", "win": "Alt + F5", "note": "Some versions have an <strong>Auto Refresh</strong> button here. When it is on, you do not need to press Refresh. If your list is an <strong>Excel table</strong> (Ctrl + T), new rows are included when you refresh."}
CHART_BOX = {"path": "PivotTable Analyze > Tools > PivotChart", "note": "Click a cell in the pivot table first. Choose the type of chart, then click <strong>OK</strong>."}
EXAM_CHART = {"exam": True, "title": "Exam tip: finish the chart", "note": "A chart needs a clear title. If it has axes, add a title to each axis too, unless the task says something else."}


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


def pivot(cells, cols, rows, widths, state=None, adv=(), **kw):
    """A list with the PivotTable buttons. state: the pivot table it starts with (see js/excel-pivot.js)."""
    return data(cells, cols, rows, ["pivot", *adv], widths, **({"state": {"pivot": state}} if state else {}), **kw)


def pc(what, label, **kw):
    """A pivot check (js/excel-pivot.js): what is fields, values, shows, cell, source, format, fresh or chart."""
    return fix({"type": f"pivot_{what}", "cell": "A1", "label": label, "fail": "{got}."} | kw)


def fields(label, **areas):
    return pc("fields", label, is_=areas)


def pcell(at, val, n, label):
    return pc("cell", label, at=at, val=val, is_=n)


# The exam task: made-up bookings for a holiday camp
PRICE = {"Art": 60, "Coding": 80, "Drama": 65, "Sport": 55}
CAMP_ROWS = [("Week 1", "Sport", "Junior", 2), ("Week 1", "Art", "Infant", 1), ("Week 1", "Coding", "Senior", 1), ("Week 1", "Drama", "Junior", 3), ("Week 1", "Art", "Junior", 2), ("Week 1", "Sport", "Senior", 1),
             ("Week 1", "Coding", "Junior", 2), ("Week 1", "Drama", "Infant", 1), ("Week 2", "Art", "Junior", 3), ("Week 2", "Sport", "Infant", 2), ("Week 2", "Coding", "Junior", 1), ("Week 2", "Drama", "Senior", 2),
             ("Week 2", "Sport", "Junior", 4), ("Week 2", "Art", "Senior", 1), ("Week 2", "Coding", "Senior", 2), ("Week 2", "Drama", "Junior", 1), ("Week 3", "Coding", "Junior", 3), ("Week 3", "Art", "Infant", 2),
             ("Week 3", "Sport", "Junior", 1), ("Week 3", "Drama", "Junior", 2), ("Week 3", "Sport", "Senior", 3), ("Week 3", "Art", "Junior", 1), ("Week 3", "Coding", "Infant", 1), ("Week 3", "Drama", "Senior", 1)]
CAMP_HEAD = ["Booking", "Week", "Camp", "Age", "Children", "Fee"]
CAMP = [[f"HC{101 + k}", w, c, a, str(n), str(n * PRICE[c])] for k, (w, c, a, n) in enumerate(CAMP_ROWS)]
CAMPS, NC = sorted(PRICE), len(CAMP) + 1
CAMP_W = {"A": 84, "B": 104, "C": 104, "D": 72, "E": 80, "F": 64}
CAMP_TITLE = "Junior fees by camp and week"


def camp(col, **only):
    """The numbers in column col (4 Children, 5 Fee) for the bookings that match, such as camp(5, camp="Art")."""
    at = {"week": 1, "camp": 2, "age": 3}
    return [int(r[col]) for r in CAMP if all(r[at[k]] == v for k, v in only.items())]


def avg(n):
    return sum(n) / len(n)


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

    # ---------- Lesson 4: the first pivot table ----------
    juice = [["Mango", "Small", "12"], ["Berry", "Large", "8"], ["Mango", "Large", "15"], ["Lime", "Small", "6"], ["Berry", "Small", "10"], ["Lime", "Large", "9"], ["Mango", "Small", "7"]]
    parts = [["Lego", "", "4"], ["Chess", "Tom", "3"], ["Lego", "Ana", "6"], ["Cards", "Eli", "2"], ["Chess", "Ana", "5"]]
    steps_ = [["Mon", "Zara", "6200"], ["Mon", "Theo", "4100"], ["Tue", "Zara", "7500"], ["Tue", "Theo", "5300"], ["Wed", "Zara", "3900"], ["Wed", "Theo", "8000"]]
    skate = [["Board", "Red", "3", "90"], ["Helmet", "Black", "5", "100"], ["Pads", "Black", "4", "60"], ["Board", "Blue", "2", "60"], ["Helmet", "Red", "1", "20"], ["Board", "Black", "4", "120"], ["Pads", "Blue", "2", "30"], ["Wheels", "Red", "6", "48"]]
    coach = [["Ravi", "Judo", "2", "30"], ["Mina", "Yoga", "1", "12"], ["Ravi", "Judo", "3", "45"], ["Otto", "Yoga", "2", "24"], ["Mina", "Judo", "2", "30"], ["Otto", "Boxing", "4", "72"], ["Mina", "Boxing", "1", "18"]]
    by_ = lambda rows, k, col: sum(int(r[col]) for r in rows if r[0] == k)
    out.append({
        "id": "your-first-pivot-table", "title": "Your First Pivot Table",
        "summary": "Turn a long list into a short table of totals, without any formulas.",
        "steps": [
            {"type": "learn", "title": "From a list to a table",
             "html": "<p>A juice bar wrote down every sale. How many of each drink did it sell?</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>A2</strong>, then <strong>PivotTable</strong>. Click <strong>OK</strong>.</li><li>Tick <strong>Drink</strong> in the PivotTable Fields list.</li><li>Tick <strong>Sold</strong>.</li></ol>",
             "terms": [term("Pivot table"), term("Source data"), term("PivotTable Fields")],
             "image": img("list-to-pivot-table", "A list of seven sales goes through an arrow and becomes a pivot table. It has one row for each drink: Berry 18, Lime 15 and Mango 34, and a grand total of 67"),
             "sheet": pivot(table(["Drink", "Size", "Sold"], juice), 4, 9, {"A": 84, "B": 76, "C": 68}),
             "excel": PIVOT_BOX,
             "after": "<p>The pivot table has one row for each drink: Berry <strong>18</strong>, Lime <strong>15</strong> and Mango <strong>34</strong>. You did not sort the list or type a formula. Tick <strong>Size</strong> too and see what happens.</p>",
             "cheat": [{"code": "Insert > PivotTable", "say": "Summarise a list without formulas"}],
             "remember": rem(12)},
            {"type": "learn", "title": "Is the list ready?",
             "html": "<p>Excel uses the headings as field names, so every column needs one.</p>"
                     "<ol><li>Click <strong>A2</strong>, then <strong>PivotTable</strong> and <strong>OK</strong>. Read the message.</li><li>Click <strong>Cancel</strong>. Type <strong>Player</strong> in <strong>B1</strong>.</li><li>Try again. Tick <strong>Game</strong> and <strong>Hours</strong>.</li></ol>",
             "sheet": pivot(table(["Game", "", "Hours"], [[g, n or "Ana", h] for g, n, h in parts]), 4, 7, {"A": 76, "B": 76, "C": 72}, target=["B1"]),
             "excel": HEAD_BOX,
             "after": "<p>Now it works. An empty row is a problem too. When you click one cell, Excel looks for the edge of the list, and it stops at an empty row.</p>",
             "remember": rem(11)},
            {"type": "quiz", "ask": "Which list is ready for a pivot table?",
             "options": ["Every column has a heading, and there are no empty rows", "There is an empty row between the months", "Two columns have no heading", "There is an empty column in the middle"], "answer": 0, "explain": "Excel needs a name for every field, and the list must be in one block."},
            {"type": "learn", "title": "Look, but do not type",
             "html": "<p>This pivot table adds up the steps that two friends walked.</p><!--term-->"
                     "<ol><li>Click <strong>Zara</strong>'s total in the pivot table. Look at the message under it.</li><li>On a computer, type <strong>9</strong> on the keyboard. What does the page say?</li><li>Untick <strong>Person</strong> and tick <strong>Day</strong>. Look at the list above. Did it change?</li></ol>",
             "terms": [term("Values area")],
             "sheet": pivot(table(["Day", "Person", "Steps"], steps_), 4, 8, {"A": 64, "B": 80, "C": 72}, {"from": "A1:C7", "rows": ["Person"], "values": ["Sum of Steps"]}),
             "excel": GONE_BOX,
             "after": "<p>The totals come from the list, so Excel does not let you change them. And when you build a new table, the list stays the same.</p>",
             "remember": rem(13, 14)},
            {"type": "quiz", "title": "Predict the result", "ask": "A list has 40 rows and 5 different cities. You tick City and Sales. How many rows does the pivot table have under its headings, with the grand total?",
             "options": ["6", "5", "40", "41"], "answer": 0, "explain": "Each different city gets one row, and then there is the grand total: 5 + 1 = 6."},
            {"type": "fill", "ask": "Put the steps in order to show the total miles for each driver.",
             "code": ["1. Click a cell in the [[list]]", "2. Choose Insert > [[PivotTable]]", "3. Tick [[Driver]]: it goes to Rows", "4. Tick [[Miles]]: it goes to Values"], "extra": ["SUBTOTAL", "chart"],
             "explain": "Driver holds text, so it goes to Rows. Miles holds numbers, so it goes to Values. You do not need to sort first."},
            {"type": "code", "title": "Your turn: the skate shop",
             "html": "<p>Make a pivot table that shows the total <strong>Paid</strong> for each <strong>Item</strong>. Do not use any other fields.</p>",
             "sheet": pivot(table(["Item", "Colour", "Sold", "Paid"], skate), 5, 10, {"A": 80, "B": 76, "C": 60, "D": 64}),
             "hint": "Click a cell in the list, then PivotTable and OK. Tick only Item and Paid.",
             "checks": [fields("Item is in Rows, and nothing is in Columns or Filters", rows=["Item"], cols=[], flt=[]), pc("values", "Values shows the Sum of Paid", is_=["Sum of Paid"]),
                        pcell({"Item": "Board"}, "Sum of Paid", by_(skate, "Board", 3), "The total for Board is right")],
             "solution": ["Pivot table from A1:D9", "Pivot rows: Item", "Pivot values: Sum of Paid"]},
            {"type": "code", "title": "Find the mistake: the wrong question",
             "html": "<p>A sports club asked: <strong>How many hours did each coach work?</strong> This pivot table answers a different question. Change the fields so that it shows the total <strong>Hours</strong> for each <strong>Coach</strong>.</p>",
             "sheet": pivot(table(["Coach", "Class", "Hours", "Pay"], coach), 5, 9, {"A": 72, "B": 76, "C": 68, "D": 60}, {"from": "A1:D8", "rows": ["Class"], "values": ["Sum of Pay"]}),
             "hint": "Untick Class and Pay. Then tick Coach and Hours.",
             "checks": [fields("Coach is the only field in Rows", rows=["Coach"], cols=[], flt=[]), pc("values", "Values shows only the Sum of Hours", is_=["Sum of Hours"]), pcell({"Coach": "Otto"}, "Sum of Hours", by_(coach, "Otto", 2), "The hours for Otto are right")],
             "solution": ["Pivot rows: Coach", "Pivot values: Sum of Hours"]},
        ]})

    # ---------- Lesson 5: rows and columns ----------
    loans = [["Comics", "Mon", "14"], ["Comics", "Tue", "9"], ["Novels", "Mon", "11"], ["Novels", "Tue", "16"], ["Guides", "Mon", "4"], ["Guides", "Tue", "6"], ["Comics", "Wed", "12"], ["Novels", "Wed", "8"]]
    zoo = [["Forest", "Deer", "5"], ["Lake", "Otter", "6"], ["Forest", "Fox", "4"], ["Lake", "Duck", "10"], ["Forest", "Deer", "3"], ["Forest", "Owl", "3"]]
    waste = [["7A", "Paper", "12"], ["7B", "Glass", "9"], ["7A", "Glass", "5"], ["7C", "Paper", "14"], ["7B", "Paper", "8"], ["7C", "Cans", "3"], ["7A", "Cans", "4"], ["7C", "Glass", "6"]]
    bus = [["Ely", "Adult", "9"], ["York", "Adult", "14"], ["Bath", "Child", "6"], ["Ely", "Child", "3"], ["Hove", "Adult", "11"], ["Wells", "Child", "5"], ["Ripon", "Adult", "7"], ["York", "Child", "8"], ["Truro", "Adult", "4"]]
    out.append({
        "id": "pivot-table-rows-and-columns", "title": "Rows and Columns",
        "summary": "Compare two things at once, and turn the table round in seconds.",
        "steps": [
            {"type": "learn", "title": "One field down, one field across",
             "html": "<p>A library counts its loans. The pivot table shows each type of book. Now add the days.</p><!--term--><!--term-->"
                     "<ol><li>Click the arrow beside <strong>Day</strong> in the PivotTable Fields list.</li><li>Choose <strong>Add to Columns</strong>. With a mouse, you can also drag Day to the Columns box.</li></ol>",
             "terms": [term("Rows area"), term("Columns area")],
             "image": img("pivot-table-areas", "The four areas of the PivotTable Fields list beside a pivot table. The Rows field goes down the side, the Columns field goes across the top, the Values are the numbers in the middle and the Filters field is above the table"),
             "sheet": pivot(table(["Type", "Day", "Loans"], loans), 4, 10, {"A": 80, "B": 60, "C": 68}, {"from": "A1:C9", "rows": ["Type"], "values": ["Sum of Loans"]}),
             "excel": WIDE_BOX,
             "after": "<p>Find Novels and go across to Tue: <strong>16</strong>. The cell for Guides on Wed is empty, because the list has no row for it.</p>",
             "cheat": [{"code": "Rows: Type, Columns: Day", "say": "Types go down and days go across"}],
             "remember": rem(15)},
            {"type": "learn", "title": "Turn the table round",
             "html": "<p>This is the same table. Swap the two fields.</p><!--term-->"
                     "<ol><li>In the <strong>Columns</strong> box, click <strong>Day</strong> and choose <strong>Move to Rows</strong>.</li><li>In the <strong>Rows</strong> box, click <strong>Type</strong> and choose <strong>Move to Columns</strong>.</li></ol>",
             "terms": [term("Pivot")],
             "sheet": pivot(table(["Type", "Day", "Loans"], loans), 4, 10, {"A": 80, "B": 60, "C": 68}, {"from": "A1:C9", "rows": ["Type"], "cols": ["Day"], "values": ["Sum of Loans"]}),
             "after": "<p>The days go down now and the types go across. Every number is the same as before, and so is the grand total: <strong>80</strong>. This quick turn is why it is called a <strong>pivot</strong> table.</p>"},
            {"type": "quiz", "ask": "A list has 30 different shops and 4 seasons. Where do you put the fields to get a table that is easy to read?",
             "options": ["Shop in Rows, Season in Columns", "Season in Rows, Shop in Columns", "Both in Values", "Both in Columns"], "answer": 0, "explain": "30 columns do not fit on a screen. 30 rows and 4 columns do."},
            {"type": "learn", "title": "Groups inside groups",
             "html": "<p>A wildlife park counts the meals for its animals.</p>"
                     "<ol><li>Tick <strong>Animal</strong>. It goes under <strong>Zone</strong> in the Rows box.</li><li>In the Rows box, click <strong>Animal</strong> and choose <strong>Move Up</strong>. What a strange table! Click <strong>Undo</strong>.</li><li>Untick <strong>Zone</strong>, then tick it again.</li></ol>",
             "sheet": pivot(table(["Zone", "Animal", "Meals"], zoo), 4, 8, {"A": 76, "B": 76, "C": 68}, {"from": "A1:C7", "rows": ["Zone"], "values": ["Sum of Meals"]}),
             "excel": DATE_BOX,
             "after": "<p>With Zone at the top, each zone has a total in bold, and its animals are under it. The order in the Rows box matters: when you tick Zone again, it goes to the <strong>bottom</strong> of the box.</p>",
             "remember": rem(16, 17)},
            {"type": "quiz", "title": "Predict the result", "ask": "Rows holds Country and then City. What do you see in the pivot table?",
             "options": ["Each country, with its cities under it", "Each city, with its countries under it", "Countries down the side and cities across the top", "Only the countries"], "answer": 0, "explain": "The field at the top of the Rows box is the outer group."},
            {"type": "fill", "ask": "You want one row for each month, one column for each shop, and the total sales in the middle.",
             "code": ["Rows: [[Month]]", "Columns: [[Shop]]", "Values: Sum of [[Sales]]"], "extra": ["Total", "Filters"],
             "explain": "Rows go down, columns go across, and the numbers go in Values."},
            {"type": "code", "title": "Your turn: the recycling week",
             "html": "<p>Three classes collected things to recycle. Make a pivot table with one row for each <strong>Class</strong> and one column for each <strong>Material</strong>. It should show the total <strong>Kilos</strong>.</p>",
             "sheet": pivot(table(["Class", "Material", "Kilos"], waste), 4, 10, {"A": 68, "B": 84, "C": 64}),
             "hint": "Tick Class and Kilos. For Material, click its arrow and choose Add to Columns.",
             "checks": [fields("Class is in Rows and Material is in Columns", rows=["Class"], cols=["Material"], flt=[]), pc("values", "Values shows the Sum of Kilos", is_=["Sum of Kilos"]), pcell({"Class": "7C", "Material": "Paper"}, "Sum of Kilos", 14, "The number for class 7C and Paper is right")],
             "solution": ["Pivot table from A1:C9", "Pivot rows: Class", "Pivot columns: Material", "Pivot values: Sum of Kilos"]},
            {"type": "code", "title": "Find the mistake: too wide",
             "html": "<p>This pivot table of bus tickets is so wide that nobody can read it on a phone. Turn it round, so that the <strong>towns</strong> go down and the <strong>tickets</strong> go across.</p>",
             "sheet": pivot(table(["Town", "Ticket", "Sold"], bus), 4, 11, {"A": 72, "B": 72, "C": 60}, {"from": "A1:C10", "rows": ["Ticket"], "cols": ["Town"], "values": ["Sum of Sold"]}),
             "hint": "Move Town to Rows first. Then move Ticket to Columns.",
             "checks": [fields("Only Town is in Rows and only Ticket is in Columns", rows=["Town"], cols=["Ticket"], flt=[]), pc("values", "Values still shows the Sum of Sold", is_=["Sum of Sold"])],
             "solution": ["Pivot columns: none", "Pivot rows: Town", "Pivot columns: Ticket"]},
        ]})

    # ---------- Lesson 6: filter, calculate, refresh ----------
    votes = [["Zoo", "Year 7", "18"], ["Farm", "Year 7", "9"], ["Museum", "Year 7", "5"], ["Zoo", "Year 8", "7"], ["Farm", "Year 8", "11"], ["Museum", "Year 8", "16"]]
    plane = [["Dart", "Ali", "12"], ["Dart", "Bea", "18"], ["Dart", "Cem", "15"], ["Glider", "Ali", "20"], ["Glider", "Bea", "24"]]
    walk = [["Uma", "Red", "7"], ["Jon", "Blue", "8"], ["Lia", "Red", "9 km"], ["Max", "Blue", "5"], ["Noa", "Red", "6"]]
    plant = [["Fern", "Ivo", "5"], ["Cactus", "Nia", "8"], ["Fern", "Nia", "7"], ["Mint", "Ivo", "4"]]
    chess = [["G1", "Friday", "Easy", "12"], ["G2", "Friday", "Hard", "40"], ["G3", "Monday", "Easy", "30"], ["G4", "Friday", "Easy", "18"], ["G5", "Monday", "Hard", "22"], ["G6", "Friday", "Hard", "31"], ["G7", "Friday", "Easy", "15"], ["G8", "Monday", "Easy", "26"]]
    till = [["Tea", "Mon", "20"], ["Cake", "Mon", "35"], ["Tea", "Tue", "25"], ["Cake", "Tue", "30"], ["Tea", "Wed", "15"], ["Cake", "Wed", "40"], ["Tea", "Thu", "30"], ["Cake", "Thu", "45"]]
    out.append({
        "id": "filter-calculate-and-refresh", "title": "Filter, Calculate and Refresh",
        "summary": "Show one part of the data, change Sum to Average, and keep the numbers up to date.",
        "steps": [
            {"type": "learn", "title": "One filter for the whole table",
             "html": "<p>Two year groups voted for a school trip. The zoo has the most votes. But what does Year 8 want?</p><!--term-->"
                     "<ol><li>Click the arrow beside <strong>Year</strong> and choose <strong>Add to Filters</strong>.</li><li>Click the arrow beside <strong>(All)</strong>, above the pivot table.</li><li>Take away the tick from <strong>Year 7</strong>, then click <strong>OK</strong>.</li></ol>",
             "terms": [term("Filters area")],
             "sheet": pivot(table(["Trip", "Year", "Votes"], votes), 4, 8, {"A": 80, "B": 72, "C": 64}, {"from": "A1:C7", "rows": ["Trip"], "values": ["Sum of Votes"]}),
             "excel": SLICE_BOX,
             "after": "<p>Now the museum wins with <strong>16</strong> votes. The grand total changed from 66 to <strong>34</strong>, because it counts only Year 8.</p>",
             "cheat": [{"code": "Filters: Year", "say": "One filter above the whole pivot table"}]},
            {"type": "learn", "title": "Not only totals",
             "html": "<p>Which paper plane flies further? A total is not fair, because Dart had more flights. Use an average.</p><!--term-->"
                     "<ol><li>In the <strong>Values</strong> box, click <strong>Sum of Metres</strong>.</li><li>Choose <strong>Value Field Settings</strong>.</li><li>Choose <strong>Average</strong>, then click <strong>OK</strong>.</li></ol>",
             "terms": [term("Value Field Settings")],
             "image": img("average-of-all-records", "Five flights: Dart 12, 18 and 15, Glider 20 and 24. The average for Dart is 15 and for Glider 22. All five flights together have an average of 17.8, which is the grand total. The average of 15 and 22 is 18.5, and it is wrong"),
             "sheet": pivot(table(["Plane", "Pilot", "Metres"], plane), 4, 7, {"A": 76, "B": 64, "C": 76}, {"from": "A1:C6", "rows": ["Plane"], "values": ["Sum of Metres"]}),
             "excel": VALUE_BOX,
             "after": "<p>Glider flies further: <strong>22</strong> metres, and Dart flies <strong>15</strong>. The grand total is <strong>17.8</strong>. Excel added all five flights and divided by 5.</p>",
             "remember": rem(19)},
            {"type": "learn", "title": "Why does it say Count?",
             "html": "<p>This pivot table should add up the kilometres, but it says <strong>Count of Km</strong>. One cell in the list is text.</p>"
                     "<ol><li>Find the text in column C. Change it to <strong>9</strong>.</li><li>Click <strong>Refresh</strong>.</li><li>Open <strong>Value Field Settings</strong> and choose <strong>Sum</strong>.</li></ol>",
             "sheet": pivot(table(["Walker", "Team", "Km"], walk), 4, 7, {"A": 76, "B": 68, "C": 64}, {"from": "A1:C6", "rows": ["Team"], "values": ["Count of Km"]}),
             "after": "<p>Red walked <strong>22</strong> km and Blue walked <strong>13</strong> km. The cell with <strong>9 km</strong> looks like a number, but Excel cannot add it up. When a column has text in it, Excel chooses Count.</p>",
             "remember": rem(18)},
            {"type": "quiz", "title": "Predict the result", "ask": "Team A has the scores 10, 10 and 10. Team B has one score: 20. A pivot table shows the average for each team. What is in the grand total?",
             "options": ["12.5", "15", "50", "20"], "answer": 0, "explain": "All four scores add up to 50, and 50 / 4 = 12.5. The average of 10 and 20 is 15, but Excel does not use that."},
            {"type": "learn", "title": "When the list changes",
             "html": "<p>A pivot table keeps a copy of the list. Here you tell it when to look again.</p><!--term-->"
                     "<ol><li>Change <strong>C2</strong> to <strong>15</strong>. The pivot table still shows 12 for Fern. Click <strong>Refresh</strong>.</li><li>Add a new row: <strong>Cactus</strong> in A6, <strong>Ivo</strong> in B6 and <strong>10</strong> in C6. Click <strong>Refresh</strong>. Nothing happens!</li><li>Click <strong>Change Data Source</strong>. Type <strong>A1:C6</strong> and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Refresh")],
             "sheet": pivot(table(["Plant", "Seller", "Sold"], plant), 4, 7, {"A": 76, "B": 68, "C": 60}, {"from": "A1:C5", "rows": ["Plant"], "values": ["Sum of Sold"]}, target=["C2", "A6", "B6", "C6"]),
             "excel": FRESH_BOX,
             "after": "<p>Fern shows <strong>22</strong> after the first Refresh. Cactus changes from 8 to <strong>18</strong> only when the data source goes down to row 6.</p>",
             "cheat": [{"code": "PivotTable Analyze > Refresh", "say": "Read the list again"}, {"code": "Change Data Source", "say": "Include new rows under the list"}],
             "remember": rem(20, 21)},
            {"type": "quiz", "ask": "You typed three new rows under your list and clicked Refresh. They are not in the pivot table. What do you do?",
             "options": ["Change the data source", "Click Refresh again", "Sort the list", "Type the numbers in the pivot table"], "answer": 0, "explain": "The pivot table still reads the old range. The new range must include the three rows."},
            {"type": "fill", "ask": "Match each job with the right tool.",
             "code": ["Show only one country: [[Filters]]", "Show the average, not the total: [[Value Field Settings]]", "A number in the list has changed: [[Refresh]]", "There are new rows under the list: [[Change Data Source]]"], "extra": ["Subtotal"],
             "explain": "Filters choose which records count. Value Field Settings choose the calculation. Refresh and Change Data Source bring in new data."},
            {"type": "code", "title": "Your turn: the chess club",
             "html": "<p>How long is a game on a <strong>Friday</strong>? Make a pivot table that shows the <strong>average</strong> number of <strong>Minutes</strong> for each <strong>Level</strong>. Put <strong>Night</strong> in Filters and show only Friday.</p>",
             "sheet": pivot(table(["Game", "Night", "Level", "Minutes"], chess), 5, 10, {"A": 64, "B": 76, "C": 64, "D": 76}),
             "hint": "Tick Level and Minutes. Add Night to Filters and use the arrow beside (All). Then change Sum to Average in Value Field Settings.",
             "checks": [fields("Level is in Rows and Night is in Filters", rows=["Level"], cols=[], flt=["Night"]), pc("shows", "The filter shows only Friday", field="Night", is_=["Friday"]), pc("values", "Values shows the Average of Minutes", is_=["Average of Minutes"]),
                        pcell({"Level": "Easy"}, "Average of Minutes", 15, "The average for Easy is right")],
             "solution": ["Pivot table from A1:D9", "Pivot rows: Level", "Pivot values: Average of Minutes", "Pivot filters: Night", "Show only Night: Friday"]},
            {"type": "code", "title": "Find the mistake: where is Thursday?",
             "html": "<p>A café added its sales for <strong>Thursday</strong> to the list, but the pivot table does not show them. Make the pivot table use the whole list.</p>",
             "sheet": pivot(table(["Item", "Day", "Sales"], till), 4, 10, {"A": 68, "B": 60, "C": 64}, {"from": "A1:C7", "rows": ["Day"], "cols": ["Item"], "values": ["Sum of Sales"]}),
             "hint": "Refresh is not enough. Click Change Data Source and include row 9.",
             "checks": [pc("source", "The data source is the whole list", is_="A1:C9"), pc("fresh", "The pivot table matches the list"), pcell({}, "Sum of Sales", sum(int(r[2]) for r in till), "The grand total includes Thursday")],
             "solution": ["Pivot source A1:C9"]},
        ]})

    # ---------- Lesson 7: pivot charts ----------
    goals = [["Owls", "May", "6"], ["Foxes", "May", "4"], ["Owls", "Jun", "3"], ["Foxes", "Jun", "8"], ["Hawks", "May", "5"], ["Hawks", "Jun", "2"]]
    gw = {"A": 72, "B": 68, "C": 64}
    beach = [["North", "Bottles", "24"], ["South", "Bottles", "31"], ["North", "Bags", "12"], ["South", "Bags", "9"], ["East", "Bottles", "18"], ["East", "Bags", "20"], ["North", "Bottles", "10"]]
    rain = [["Lima", "Jan", "3"], ["Oslo", "Jan", "54"], ["Lima", "Feb", "2"], ["Oslo", "Feb", "41"], ["Lima", "Mar", "4"], ["Oslo", "Mar", "48"], ["Lima", "Apr", "1"], ["Oslo", "Apr", "45"]]
    rain = [[{"Lima": "Dry Bay", "Oslo": "Wet Hill"}[a], b, c] for a, b, c in rain]
    out.append({
        "id": "pivot-charts", "title": "Pivot Charts",
        "summary": "Draw a pivot table, and change the picture by moving the fields.",
        "steps": [
            {"type": "learn", "title": "A chart that follows the table",
             "html": "<p>The pivot table shows the goals of three teams. Draw it.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>PivotChart</strong>.</li><li>Click <strong>+ Elements</strong>. Change the chart title to <strong>Goals by team</strong>, then click <strong>OK</strong>.</li></ol>",
             "terms": [term("Pivot chart"), term("Axis (Categories)")],
             "sheet": pivot(table(["Team", "Month", "Goals"], goals), 4, 8, gw, {"from": "A1:C7", "rows": ["Team"], "values": ["Sum of Goals"]}),
             "excel": CHART_BOX,
             "after": "<p>Each row of the pivot table is one column in the chart. The grand total is not in the chart, because it would make the other columns look very small.</p>",
             "cheat": [{"code": "PivotTable Analyze > PivotChart", "say": "Draw the pivot table"}]},
            {"type": "learn", "title": "Colours come from Columns",
             "html": "<p>Now compare the two months.</p><!--term-->"
                     "<ol><li>Add <strong>Month</strong> to <strong>Columns</strong>. Each month gets a colour.</li><li>Swap the fields: move <strong>Month</strong> to Rows, then move <strong>Team</strong> to Columns.</li></ol>",
             "terms": [term("Legend (Series)")],
             "image": img("pivot-chart-swap", "The same goals in two pivot charts. With Team in Rows and Month in Columns, the teams are along the axis and the months are the colours. With the fields swapped, the months are along the axis and the teams are the colours"),
             "sheet": pivot(table(["Team", "Month", "Goals"], goals), 4, 8, gw, {"from": "A1:C7", "rows": ["Team"], "values": ["Sum of Goals"], "chart": {"type": "column"}}),
             "excel": EXAM_CHART,
             "after": "<p>The first chart helps you to compare the <strong>months</strong> of one team. The second chart helps you to compare the <strong>teams</strong> in one month. Choose the one that answers your question.</p>",
             "remember": rem(23)},
            {"type": "quiz", "ask": "You want the days along the bottom of a pivot chart and one colour for each shop. Where do the fields go?",
             "options": ["Day in Rows, Shop in Columns", "Shop in Rows, Day in Columns", "Day in Values, Shop in Rows", "Day in Filters, Shop in Columns"], "answer": 0, "explain": "The Rows field is along the axis. The Columns field gives the colours."},
            {"type": "learn", "title": "Filter the picture",
             "html": "<p>A pivot chart has its own filter buttons.</p>"
                     "<ol><li>Click the <strong>Team</strong> button above the chart. Take away the tick from <strong>Hawks</strong> and click <strong>OK</strong>.</li><li>Look at the pivot table. Hawks is not there now.</li><li>Try the types in <strong>Change Chart Type</strong>. Can you make a scatter chart?</li></ol>",
             "sheet": pivot(table(["Team", "Month", "Goals"], goals), 4, 8, gw, {"from": "A1:C7", "rows": ["Team"], "cols": ["Month"], "values": ["Sum of Goals"], "chart": {"type": "column", "title": "Goals by team and month"}}),
             "after": "<p>The chart and the table are two views of the same data, so a filter works on both. In a pie chart, only the first month shows, because a pie can show one series only.</p>",
             "remember": rem(22, 24)},
            {"type": "quiz", "title": "Predict the result", "ask": "A pivot chart shows sales for four cities. In the pivot table, you filter out one city. What happens to the chart?",
             "options": ["It shows three cities", "It still shows four cities", "It disappears", "It turns into a pie chart"], "answer": 0, "explain": "The chart is linked to the pivot table. When one changes, the other changes too."},
            {"type": "fill", "ask": "Where does each part of a pivot chart come from?",
             "code": ["Along the bottom: the [[Rows]] field", "The colours: the [[Columns]] field", "The height of the bars: the [[Values]]"], "extra": ["Filters", "Title"],
             "explain": "Move a field in the list and the chart changes at once."},
            {"type": "code", "title": "Your turn: the beach clean",
             "html": "<p>Volunteers cleaned three beaches.</p><ol><li>Make a pivot table with <strong>Beach</strong> in Rows, <strong>Rubbish</strong> in Columns and the total <strong>Items</strong> in Values.</li><li>Draw a <strong>column</strong> chart of it.</li><li>Give the chart the title <strong>Rubbish on each beach</strong>. Add the axis titles <strong>Beach</strong> and <strong>Items</strong>.</li></ol>",
             "sheet": pivot(table(["Beach", "Rubbish", "Items"], beach), 4, 9, {"A": 72, "B": 80, "C": 64}),
             "hint": "Build the pivot table first, then click PivotChart. The three titles are in + Elements.",
             "checks": [fields("Beach is in Rows and Rubbish is in Columns", rows=["Beach"], cols=["Rubbish"]), pc("values", "Values shows the Sum of Items", is_=["Sum of Items"]),
                        pc("chart", "There is a column chart with the title Rubbish on each beach", kind="column", title="Rubbish on each beach"), pc("chart", "The axis titles are Beach and Items", x="Beach", y="Items")],
             "solution": ["Pivot table from A1:C8", "Pivot rows: Beach", "Pivot columns: Rubbish", "Pivot values: Sum of Items", "Pivot chart: Column", "Pivot chart title: Rubbish on each beach", "Pivot chart horizontal axis title: Beach", "Pivot chart vertical axis title: Items"]},
            {"type": "code", "title": "Find the mistake: the rain chart",
             "html": "<p>This chart should show how the rain changes from <strong>month to month</strong>, with one line for each <strong>Town</strong>. Now the towns are along the bottom. Swap the fields, and change the chart to a <strong>line</strong> chart.</p>",
             "sheet": pivot(table(["Town", "Month", "Rain"], rain), 4, 10, {"A": 80, "B": 68, "C": 60}, {"from": "A1:C9", "rows": ["Town"], "cols": ["Month"], "values": ["Sum of Rain"], "chart": {"type": "column", "title": "Rain in two towns (mm)"}}),
             "hint": "Move Month to Rows, then move Town to Columns. Then use Change Chart Type.",
             "checks": [fields("Only Month is in Rows and only Town is in Columns", rows=["Month"], cols=["Town"], flt=[]), pc("chart", "The pivot chart is a line chart with a title", kind="line", title=True)],
             "solution": ["Pivot columns: none", "Pivot rows: Month", "Pivot columns: Town", "Pivot chart: Line"]},
        ]})

    # ---------- Lesson 8: quiz and exam task ----------
    art, juniors = camp(5, camp="Art"), camp(5, age="Junior")
    best = max(CAMPS, key=lambda c: avg(camp(5, camp=c)))
    top = {"A1": "Fees paid", "A2": "Bookings"}
    ec, _, et = subs(CAMP_HEAD, sorted(CAMP, key=lambda r: r[2]), 2, [5])
    grand = sum(camp(5))
    out.append({
        "id": "summarising-data-exam-task", "title": "Quiz and Exam Task: Holiday Camp Bookings",
        "summary": "Check the whole section with a quiz, then summarise the bookings of a holiday camp in four ways.",
        "steps": [
            {"type": "learn", "title": "Section 7 in a nutshell",
             "html": "<ul><li><strong>SUBTOTAL</strong> works out a total, average or count for the rows that a filter shows.</li><li><strong>Data > Subtotal</strong> adds a total under each group. Sort first.</li><li><strong>Groups</strong> open and close the details. Level 2 shows the subtotals.</li>"
                     "<li>A <strong>pivot table</strong> makes a new, short table. Rows go down, Columns go across, and Values are the numbers.</li><li><strong>Refresh</strong> after the list changes. Change the data source for new rows.</li><li>A <strong>pivot chart</strong> changes when the pivot table changes.</li></ul>".replace("Data > Subtotal", "Data &gt; Subtotal")},
            {"type": "quiz", "ask": "A list is filtered. Which formula counts the names in A5:A40 that show?",
             "options": ["=SUBTOTAL(3,A5:A40)", "=SUBTOTAL(2,A5:A40)", "=COUNTA(A5:A40)", "=SUBTOTAL(9,A5:A40)"], "answer": 0, "explain": "3 is COUNTA, which counts text. 2 counts only numbers, and COUNTA on its own counts the hidden rows too."},
            {"type": "quiz", "ask": "You add subtotals at each change in Region, but North has three subtotals. Why?",
             "options": ["The list is not sorted by Region", "The list has a filter", "The wrong function is chosen", "North has three towns"], "answer": 0, "explain": "Excel adds a subtotal each time the value changes. Sort first, so that all the North rows are together."},
            {"type": "quiz", "ask": "Which job needs a pivot table and not Data > Subtotal?",
             "options": ["Show the types down the side and the months across the top", "Show a total under each group in the list", "Hide the details of each group", "Add a grand total under the list"], "answer": 0, "explain": "Subtotals only go down the list. A pivot table can compare two fields, one down and one across."},
            {"type": "quiz", "ask": "Values shows Count of Price, but you want the total. What do you look for first?",
             "options": ["Text in the Price column", "An empty Rows area", "A filter on Price", "A chart that is in the way"], "answer": 0, "explain": "Excel chooses Count when the column has text in it. Fix the text, refresh, then change Count to Sum."},
            {"type": "quiz", "ask": "How do you put the months along the bottom of a pivot chart?",
             "options": ["Put Month in Rows", "Put Month in Columns", "Put Month in Values", "Put Month in the title"], "answer": 0, "explain": "The Rows field is along the axis. The Columns field gives the colours."},
            {"type": "code", "title": "Exam task, part 1a: one camp",
             "html": "<p><strong>Holiday Camp Bookings.</strong> Each row is one booking. The fees are in dollars.</p>"
                     f"<ol><li>In <strong>B1</strong>, use SUBTOTAL to add up the fees in F5:F{NC + 3}.</li><li>In <strong>B2</strong>, use SUBTOTAL to count the booking numbers in A5:A{NC + 3}. They are text.</li><li>Filter the list to show only the <strong>Art</strong> camp.</li></ol>",
             "sheet": data(below(top, CAMP_HEAD, CAMP), 7, NC + 4, [], CAMP_W, head=4, sort=True, target=["B1", "B2"]),
             "hint": "Use 9 for the total and 3 to count text. Click a cell in the list before you click Filter.",
             "checks": [fn("B1", "SUBTOTAL"), val("B1", sum(art), True), fn("B2", "SUBTOTAL"), val("B2", len(art), True), chk("filtered", f"A4:F{NC + 3}", "The list shows only the Art camp", "{got}.", where={"col": "C", "in": ["Art"]})],
             "solution": [f"B1: =SUBTOTAL(9,F5:F{NC + 3})", f"B2: =SUBTOTAL(3,A5:A{NC + 3})", f"Filter A4:F{NC + 3} by C: Art"]},
            {"type": "code", "title": "Exam task, part 1b: a total for each camp",
             "html": "<ol><li>Sort the list by <strong>Camp</strong>, from A to Z.</li><li>Add subtotals that show the total <strong>Fee</strong> for each <strong>Camp</strong>.</li><li>Show only the subtotals and the grand total: outline <strong>level 2</strong>.</li></ol>",
             "sheet": data(table(CAMP_HEAD, CAMP), 7, NC + 7, ["outline", "subt"], CAMP_W, sort=True),
             "hint": "At each change in: Camp. Add subtotal to: Fee only. Then click 2 at the top left of the sheet.",
             "checks": [tot(f"C{et[k]}:F{et[k]}", [[f"{c} Total", "", "", sum(camp(5, camp=c))]], f"Row {et[k]} shows the total fee for {c}") for k, c in enumerate(CAMPS)]
                       + [tot(f"C{et[4]}:F{et[4]}", [["Grand Total", "", "", grand]], f"Row {et[4]} shows the grand total"), shows([1, *et], "Only the heading, the subtotals and the grand total show")],
             "solution": [f"Sort A2:F{NC} by C: A to Z", f"Subtotal A1:F{NC} at each change in C: Sum of F", "Show level 2"]},
            {"type": "code", "title": "Exam task, part 2a: camps and weeks",
             "html": "<ol><li>Make a pivot table of the whole list. Put <strong>Camp</strong> in Rows and <strong>Week</strong> in Columns, and show the total <strong>Fee</strong>.</li><li>Put <strong>Age</strong> in Filters and show only <strong>Junior</strong>.</li>"
                     f"<li>Make a <strong>column</strong> pivot chart with the title <strong>{CAMP_TITLE}</strong>.</li></ol>",
             "sheet": pivot(table(CAMP_HEAD, CAMP), 7, NC + 1, CAMP_W),
             "hint": "Tick Camp and Fee. Use the arrows beside Week and Age. The filter is beside (All), above the pivot table. The title is in + Elements.",
             "checks": [fields("Camp is in Rows, Week is in Columns and Age is in Filters", rows=["Camp"], cols=["Week"], flt=["Age"]), pc("values", "Values shows the Sum of Fee", is_=["Sum of Fee"]), pc("shows", "The filter shows only Junior", field="Age", is_=["Junior"]),
                        pcell({}, "Sum of Fee", sum(juniors), "The grand total is right"), pc("chart", "There is a column chart with the right title", kind="column", title=CAMP_TITLE)],
             "solution": [f"Pivot table from A1:F{NC}", "Pivot rows: Camp", "Pivot columns: Week", "Pivot values: Sum of Fee", "Pivot filters: Age", "Show only Age: Junior", "Pivot chart: Column", f"Pivot chart title: {CAMP_TITLE}"]},
            {"type": "code", "title": "Exam task, part 2b: the average booking",
             "html": "<ol><li>Make a pivot table that shows the <strong>average Fee</strong> for each <strong>Camp</strong>. Use every booking.</li><li>Show the averages with two decimal places.</li><li>Which camp has the highest average? Type its name in <strong>H2</strong>.</li></ol>",
             "sheet": pivot(table(CAMP_HEAD, CAMP) | {"H1": "Highest"}, 8, NC + 1, CAMP_W | {"G": 40, "H": 80}, target=["H2"], bold=["A1", "B1", "C1", "D1", "E1", "F1", "H1"]),
             "hint": "Click a cell in the list, not in column H. Open Value Field Settings to choose Average and the number format.",
             "checks": [fields("Only Camp is in Rows, and Columns is empty", rows=["Camp"], cols=[]), pc("values", "Values shows the Average of Fee", is_=["Average of Fee"]), pcell({}, "Average of Fee", avg(camp(5)), "The grand total uses every booking"),
                        pc("format", "The averages show two decimal places", is_="number"), fix(chk("text", "H2", "H2 holds the camp with the highest average", "Look for the biggest average in the pivot table.", is_=best))],
             "solution": [f"Pivot table from A1:F{NC}", "Pivot rows: Camp", "Pivot values: Average of Fee", "Pivot number format: 2 decimals", f"H2: {best}"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the <strong>practice file</strong> below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do both parts of the exam task again in Excel.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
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
