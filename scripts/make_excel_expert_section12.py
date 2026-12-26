"""Builds content/excel-expert/section-12.json (Excel Expert, Section 12 Bonus: Power Pivot and Python). Run: python3 scripts/make_excel_expert_section12.py
Diagrams: section_12() in scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert, and the Python code with scripts/test_excel_python_code.py

All data is original (Juniper Soap Works in lessons 1 to 5, Thistledown Ferries in the project, both made up). The key word cards (T) and Remember sentences (REM) are as Mark approved them on
26 Dec 2026 (claude/excel-expert-section12-proposal.md): do not reword them. A Data Model cannot run here, so join(), by() and the other small functions below do the same sums in Python, and every
number in the text comes from them. The learner works in real Excel and types results into the page.
Checked on Microsoft pages (26 Dec 2026): the relationship box and its rules, the measure box, CALCULATE and its filters, xl(), Insert Python, output types, #SPILL!, the order of Python cells, the plans.
The Python code uses reset_index(), so that the names stay beside the numbers in every version."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import balance, sheet  # noqa: E402
from make_excel_expert_section9 import q, word  # noqa: E402
from make_excel_expert_section11 import BEYOND, by_hand, img, rows, task, total  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Data Model": ("A place inside the workbook where Excel keeps tables that work together.", "Orders, Products and Shops"),
    "Power Pivot": ("The Excel tool for working with the Data Model.", "Power Pivot > Manage"),
    "Fact table": ("The long list of things that happened.", "Orders"),
    "Lookup table": ("A short list that describes each item once.", "Products"),
    "Add to Data Model": ("Puts a table from your sheet into the Data Model.", "Power Pivot > Add to Data Model"),
    "Relationship": ("A link between two tables through a matching column.", "Orders and Products"),
    "Primary column": ("The column with a different value in every row.", "ProductID in Products"),
    "Foreign column": ("The matching column in the long list. The same value can be there many times.", "ProductID in Orders"),
    "One-to-many": ("One row in the lookup table matches many rows in the fact table.", "One soap, many orders"),
    "Diagram View": ("Shows each table as a box, with lines between them.", "Power Pivot > Manage > Diagram View"),
    "Measure": ("A named formula that a pivot table works out for each of its cells.", "Total Sales"),
    "DAX": ("The formula language of the Data Model.", "SUM(Orders[Packs])"),
    "RELATED": ("Brings a value from the linked lookup table.", "RELATED(Products[Price])"),
    "DISTINCTCOUNT": ("Counts each different value once.", "DISTINCTCOUNT(Orders[Customer])"),
    "DIVIDE": ("Divides two numbers and shows an empty cell if you divide by zero.", "DIVIDE([Total Sales], [Customers])"),
    "Manage Measures": ("The box where you change or delete your measures.", "Power Pivot > Measures"),
    "Filter context": ("The filters that work on one cell of a pivot table.", "Row: Lavender, Slicer: May"),
    "CALCULATE": ("Works out a measure again with different filters.", "CALCULATE([Total Sales], ...)"),
    "Filter argument": ("The part of CALCULATE that says which rows to use.", "Products[Kind]=\"Gift\""),
    "ALL": ("Ignores the filters on a table or a column.", "ALL(Products)"),
    "Python in Excel": ("Lets you write Python code in a cell.", "Formulas > Insert Python"),
    "xl()": ("Reads cells or a table from Excel into Python.", "xl(\"Orders[#All]\", headers=True)"),
    "DataFrame": ("A table inside Python, with rows and columns.", "df"),
    "groupby": ("Puts rows with the same value together, so that you can add them up.", "df.groupby(\"Shop\")"),
    "Python object": ("A result that stays in Python. The cell shows a small card.", "DataFrame"),
    "Excel value": ("A result that goes into normal cells.", "42"),
    "Run": ("Starts the code in the cell.", "Ctrl+Enter"),
}
REM = [None,
       "The Data Model lets one pivot table use many tables.",
       "Give every table a clear name before you add it to the Data Model.",
       "Keep each fact in one place. A price belongs in the product list, not in every order.",
       "The matching column in the lookup table must have a different value in every row.",
       "The two matching columns must have the same data type.",
       "If every row of the pivot table shows the same total, a relationship is missing.",
       "A (blank) row means that a value in the long list is not in the lookup table.",
       "A measure changes with the rows, columns and filters of the pivot table.",
       "Use a calculated column for one answer in each row. Use a measure for totals.",
       "In DAX, write the table name first and the column in square brackets.",
       "The grand total of a measure is not always the sum of the rows above it.",
       "In a pivot table from the Data Model, make a measure, not a calculated field.",
       "CALCULATE changes the filters first. Then it works out the measure.",
       "A filter in CALCULATE replaces the pivot table's filter on the same column.",
       "To find a share of the total, divide by the same measure with ALL.",
       "Text in a DAX filter needs double quotation marks.",
       "Press Enter for a new line of code. Press Ctrl+Enter to run it.",
       "Python in Excel needs the internet, because the code runs in Microsoft's cloud.",
       "At work, ask before you use private data with an online tool.",
       "Capital letters matter in Python. \"Shop\" and \"shop\" are different.",
       "Choose Excel Value if you want to use the result in a chart or a formula.",
       "Keep the cells next to and under a Python result empty, or you see #SPILL!.",
       "Make the relationships first. Then make the measures.",
       "Start with small measures and use them to build bigger ones.",
       "Check one number by hand before you trust the pivot table.",
       "After you add new rows, click Data > Refresh All."]
assert (len(T), len(REM) - 1) == (27, 26)

# ---------- Data: Juniper Soap Works (lessons) ----------
ORDER_HEAD, PRODUCT_HEAD, SHOP_HEAD = ["Order", "Month", "Customer", "ProductID", "Shop", "Packs"], ["ProductID", "Product", "Kind", "Price"], ["Shop", "Manager"]
ORDERS = [(1001, "May", "Ada", "P1", "Market", 4), (1002, "May", "Ben", "P3", "Online", 2), (1003, "May", "Ada", "P2", "Station", 3), (1004, "May", "Cleo", "P1", "Online", 4),
          (1005, "May", "Dev", "P4", "Market", 1), (1006, "May", "Ben", "P5", "Station", 4), (1007, "June", "Cleo", "P2", "Market", 6), (1008, "June", "Eli", "P1", "Station", 2),
          (1009, "June", "Ada", "P3", "Market", 3), (1010, "June", "Dev", "P5", "Online", 6), (1011, "June", "Cleo", "P4", "Station", 1), (1012, "June", "Eli", "P2", "Online", 1)]
PRODUCTS = [("P1", "Lavender", "Everyday", 4), ("P2", "Oatmeal", "Everyday", 3), ("P3", "Rose Box", "Gift", 12), ("P4", "Citrus Box", "Gift", 10)]
MINT = ("P5", "Mint", "Everyday", 5)   # not in the list at first: lesson 2
SHOPS = [("Market", "Ines"), ("Station", "Omar"), ("Online", "Ines")]

# ---------- Data: Thistledown Ferries (project, approved) ----------
BOOK_HEAD, LINE_HEAD, FARE_HEAD = ["Booking", "Club", "LineID", "FareID", "Seats"], ["LineID", "Line", "Coast"], ["FareID", "Fare", "Price"]
BOOKINGS = [(501, "Hill Walkers", "L1", "F1", 6), (502, "Shell Choir", "L1", "F3", 5), (503, "Bird Club", "L1", "F1", 4), (504, "Hill Walkers", "L1", "F2", 2), (505, "Bird Club", "L2", "F1", 7),
            (506, "Chess Club", "L2", "F2", 8), (507, "Shell Choir", "L2", "F1", 3), (508, "Hill Walkers", "L2", "F3", 5), (509, "Chess Club", "L3", "F1", 5), (510, "Bird Club", "L3", "F2", 8),
            (511, "Paint Group", "L3", "F3", 5), (512, "Paint Group", "L3", "F1", 2), (513, "Hill Walkers", "L4", "F1", 6), (514, "Paint Group", "L4", "F2", 4), (515, "Paint Group", "L4", "F3", 5)]
NEW_BOOKINGS = [(516, "Drum Circle", "L4", "F1", 15), (517, "Chess Club", "L3", "F2", 6), (518, "Drum Circle", "L1", "F3", 15)]
LINES, OTTER = [("L1", "Gull Line", "North"), ("L2", "Seal Line", "North"), ("L3", "Heron Line", "South")], ("L4", "Otter Line", "South")
FARES = [("F1", "Adult", 10), ("F2", "Child", 5), ("F3", "Senior", 8)]


# ---------- What the Data Model does, in Python ----------
def join(facts, *lookups):
    """Follow the relationships. A lookup is (rows, matching column). No match gives (blank), as in a pivot table."""
    out = []
    for f in facts:
        f = dict(f)
        for look, on in lookups:
            find = {r[on]: r for r in look}
            assert len(find) == len(look), "the primary column must have different values"
            f |= find.get(f[on]) or {k: "(blank)" for k in look[0] if k != on}
        out.append(f)
    return out


def by(data, col, fn):
    return {v: fn([r for r in data if r[col] == v]) for v in dict.fromkeys(r[col] for r in data)}


different = lambda data, col: len({r[col] for r in data})
only = lambda data, col, v: [r for r in data if r[col] == v]
cost = lambda data, new, n: [r | {new: r[n] * r["Price"]} for r in data]


def whole(x):
    assert abs(x - round(x)) < 1e-9, x
    return round(x)


O_ROWS, ALL_PRODUCTS = rows(ORDER_HEAD, ORDERS), rows(PRODUCT_HEAD, PRODUCTS + [MINT])
SHOP_ROWS = rows(SHOP_HEAD, SHOPS)
SALES0 = join(O_ROWS, (rows(PRODUCT_HEAD, PRODUCTS), "ProductID"), (SHOP_ROWS, "Shop"))
SALES = cost(join(O_ROWS, (ALL_PRODUCTS, "ProductID"), (SHOP_ROWS, "Shop")), "Paid", "Packs")
packs, paid_ = (lambda d: total(d, "Packs")), (lambda d: total(d, "Paid"))
PACKS, PAID = packs(SALES), paid_(SALES)
PACKS_BY, PAID_BY = by(SALES0, "Product", packs), by(SALES, "Product", paid_)
SHOP_PACKS, SHOP_PAID, SHOP_PEOPLE = by(SALES, "Shop", packs), by(SALES, "Shop", paid_), by(SALES, "Shop", lambda d: different(d, "Customer"))
PEOPLE, GIFT = different(SALES, "Customer"), paid_(only(SALES, "Kind", "Gift"))
GIFT_BY = by(SALES, "Shop", lambda d: paid_(only(d, "Kind", "Gift")))
SHARE = {k: whole(100 * v / PAID) for k, v in PAID_BY.items()}
assert (PACKS, PAID, PEOPLE, GIFT) == (37, 200, 5, 80) and PACKS_BY["(blank)"] == 10 and len(set(SHOP_PACKS.values())) == 3 and sum(SHOP_PEOPLE.values()) > PEOPLE, (PACKS, PAID, PEOPLE, GIFT, SHOP_PACKS)

B_ROWS, B_ROWS2, F_ROWS, L_ROWS = rows(BOOK_HEAD, BOOKINGS), rows(BOOK_HEAD, BOOKINGS + NEW_BOOKINGS), rows(FARE_HEAD, FARES), rows(LINE_HEAD, LINES + [OTTER])
TRIPS0 = join(B_ROWS, (rows(LINE_HEAD, LINES), "LineID"), (F_ROWS, "FareID"))
TRIPS, TRIPS2 = (cost(join(b, (L_ROWS, "LineID"), (F_ROWS, "FareID")), "Cost", "Seats") for b in (B_ROWS, B_ROWS2))
seats, takings, clubs = (lambda d: total(d, "Seats")), (lambda d: total(d, "Cost")), (lambda d: different(d, "Club"))
adult = lambda d: takings(only(d, "Fare", "Adult"))


def results(data):
    """The pivot table of the project: one row for each line, and the grand total."""
    each = by(sorted(data, key=lambda r: r["Line"]), "Line", lambda d: [seats(d), takings(d), clubs(d), takings(d) / clubs(d), adult(d), takings(d) / takings(data)])
    return each | {"Grand Total": [seats(data), takings(data), clubs(data), takings(data) / clubs(data), adult(data), 1]}


P1, P2 = results(TRIPS), results(TRIPS2)
assert by(TRIPS0, "Line", seats) == {"Gull Line": 17, "Seal Line": 23, "Heron Line": 20, "(blank)": 15} and by(TRIPS, "Coast", seats)["South"] == 35
assert P1["Grand Total"] == [75, 600, 5, 120, 330, 1] and P1["Seal Line"] == [23, 180, 4, 45, 100, .3] and (P1["Otter Line"][3], P1["Otter Line"][5]) == (60, .2) and P2["Grand Total"][:4] == [111, 900, 6, 150], "as in the approved project"
CLUB_SEATS = by(TRIPS2, "Club", seats)
assert CLUB_SEATS["Drum Circle"] == 30 and sum(v[2] for k, v in P1.items() if k != "Grand Total") == 12

# ---------- The code, for the lessons and for the .txt files ----------
DAX = [("Calculated column Paid, in the table Orders", "=[Packs]*RELATED(Products[Price])"), ("Measure Total Sales", "=SUM(Orders[Paid])"), ("Measure Customers", "=DISTINCTCOUNT(Orders[Customer])"),
       ("Measure Sales per Customer", "=DIVIDE([Total Sales],[Customers])"), ("Measure Gift Sales", "=CALCULATE([Total Sales],Products[Kind]=\"Gift\")"), ("Measure Product Share", "=DIVIDE([Total Sales],CALCULATE([Total Sales],ALL(Products)))")]
DAX2 = [("Calculated column Cost, in the table Bookings", "=[Seats]*RELATED(Fares[Price])"), ("Measure Takings", "=SUM(Bookings[Cost])"), ("Measure Clubs", "=DISTINCTCOUNT(Bookings[Club])"),
        ("Measure Takings per Club", "=DIVIDE([Takings],[Clubs])"), ("Measure Adult Takings", "=CALCULATE([Takings],Fares[Fare]=\"Adult\")"), ("Measure Line Share", "=DIVIDE([Takings],CALCULATE([Takings],ALL(Lines)))")]
READ, SUM_, GROUP = ['df = xl("Orders[#All]", headers=True)', "df"], ['df["Packs"].sum()'], ['shops = df.groupby("Shop")', 'packs = shops["Packs"].sum()', "packs.reset_index()"]
CHART = ['shops = df.groupby("Shop")', 'packs = shops["Packs"].sum()', "packs.plot.bar()"]
PY = [("Cell A1", READ), ("Cell A3", SUM_), ("Cell A5", GROUP), ("Cell D1, a chart", CHART)]
PY2 = [("Cell A1", ['df = xl("Bookings[#All]", headers=True)', "df"]), ("Cell A3", ['df["Seats"].sum()']), ("Cell A5", ['clubs = df.groupby("Club")', 'seats = clubs["Seats"].sum()', "seats.reset_index()"])]


# ---------- Helpers ----------
def term(w):
    return {"word": w, "say": T[w][0], "eg": T[w][1]}


def rem(*n):
    return [REM[k] for k in n]


def pre(*lines):
    esc = lambda t: t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f"<pre class=\"pc-code pc-code--wrap\"><code>{chr(10).join(map(esc, lines))}</code></pre>"


dax = lambda k: DAX[k][1]
NEED = "<p><strong>What you need:</strong> Excel for Windows. {} No Excel here? Read the lesson, do the quizzes and choose <strong>Skip this task</strong> in the help under each Excel task.</p>"
NEED_PY = "<p><strong>What you need:</strong> Microsoft 365 with Python in Excel, and the internet. No Python in your Excel? Read the lesson, do the quizzes and choose <strong>Skip this task</strong> in the help under the Excel task.</p>"
FILE = "Use your file <strong>JuniperSoap.xlsx</strong>."
ADD_BOX = {"path": "Power Pivot > Add to Data Model", "mouse": "Click one cell in the table first.", "note": "No <strong>Power Pivot</strong> tab? Click <strong>File &gt; Options &gt; Add-ins</strong>. Beside <strong>Manage</strong>, choose <strong>COM Add-ins</strong> and click <strong>Go</strong>. Tick <strong>Microsoft Power Pivot for Excel</strong> and click <strong>OK</strong>."}
PIVOT_BOX = {"path": "Insert > PivotTable > From Data Model", "mouse": "Click the arrow under <strong>PivotTable</strong> to see this choice."}
REL_BOX = {"path": "Data > Relationships > New", "mouse": "To correct a relationship, click it in the list and choose <strong>Edit</strong>."}
DIAGRAM_BOX = {"path": "Power Pivot > Manage > Diagram View", "mouse": "<strong>Diagram View</strong> is on the <strong>Home</strong> tab of the Power Pivot window. Click <strong>Data View</strong> to go back."}
COLUMN_BOX = {"path": "Power Pivot > Manage", "mouse": "Click the tab with the name of the table at the bottom of the window. The empty column on the right has the heading <strong>Add Column</strong>."}
MEASURE_BOX = {"path": "Power Pivot > Measures > New Measure", "mouse": "Click <strong>Check Formula</strong> before you click <strong>OK</strong>. Excel tells you if something is wrong."}
REFRESH_BOX = {"path": "Data > Refresh All", "win": "Ctrl + Alt + F5"}
PY_BOX = {"path": "Formulas > Insert Python", "win": "Ctrl + Enter (runs the code)", "mouse": "Or type <strong>=PY(</strong> in an empty cell."}
OUT_BOX = {"path": "Formulas > Insert Python", "mouse": "The output menu is a small button on the left of the formula bar. Choose <strong>Excel Value</strong>. Or right-click the cell and look for the output there."}
NO_PERCENT = "Type the number only, without the % sign."


def choose(title, html, head, items, choices, hint, fails, wide=(190, 112)):
    """A task with a drop-down list. items: (text, answer). fails: answer -> what to say about it."""
    n, L = len(items) + 1, [f"B{k}" for k in range(2, len(items) + 2)]
    return {"type": "code", "title": title, "html": html, "sheet": sheet({"A1": head[0], "B1": head[1]} | {f"A{k}": t for k, (t, _) in enumerate(items, 2)}, 2, n, widths=dict(zip("AB", wide)), bold=["A1", "B1"], target=L,
            fmt={f"A{k}": {"wr": True} for k in range(2, n + 1)}, dv=[{"range": f"B2:B{n}", "type": "list", "source": choices}]), "hint": hint,
            "checks": [word(c, a, f"{c} has the right answer", f"{c} has {{got}}. {fails[a]}") for c, (_, a) in zip(L, items)], "solution": [f"{c}: {a}" for c, (_, a) in zip(L, items)]}


def lesson1():
    return {
        "id": "the-data-model", "title": "The Data Model", "summary": "Put three tables in one Data Model and make a pivot table that can see all of them. You need Excel for Windows for the tasks.",
        "steps": [
            {"type": "learn", "title": "One pivot table, three tables",
             "html": BEYOND.format("Power Pivot is not in the exam, but many people use it at work.") + "<p><strong>Juniper Soap Works</strong> sells soap in three shops. The orders are in one table, the products in another, and the shops in a third.</p><p>A normal pivot table can use only one list. Then you must copy every price and every manager into the orders first. There is a better way.</p><!--term--><!--term-->",
             "terms": [term("Data Model"), term("Power Pivot")], "image": img("three-tables-one-pivot", "The tables Orders, Products and Shops go into a box called Data Model. One pivot table comes out of it"),
             "after": "<p>The Data Model is part of your workbook. You do not see it on a sheet.</p>", "remember": rem(1)},
            {"type": "learn", "title": "Two kinds of tables", "html": "<p>The tables have different jobs.</p><!--term--><!--term-->", "terms": [term("Fact table"), term("Lookup table")], "image": img("fact-table-or-lookup-table", "Orders is a long fact table with a new row for each sale. Products is a short lookup table with one row for each soap"),
             "after": "<p>If the price of Lavender changes, you correct one cell in Products. You do not look for it in all the orders.</p>", "remember": rem(3)},
            q("A library has three tables: Books, Members and Loans. Which one is the fact table?", ["Loans", "Books", "Members", "All three"], "Loans is the long list of things that happened. Books and Members describe each item once."),
            choose("Your turn: fact or lookup?", "<p>Which kind of table is it? Choose from the list in column B.</p>", ("Table", "Kind"), [("Every ticket sold this year", "Fact"), ("The five ticket prices", "Lookup"), ("Names of all the staff", "Lookup"), ("Hours worked, day by day", "Fact")],
                   "Fact, Lookup", "Does the list get a new row each time something happens? Then it is a fact table.", {"Fact": "This list grows each time something happens.", "Lookup": "This list describes each item once."}),
            {"type": "learn", "title": "Get the lesson files", "practice": 2, "html": NEED.format("We used the names of the buttons in Microsoft 365.") + "<ul><li><strong>Windows:</strong> Microsoft 365, or Excel 2016 and later.</li><li><strong>Mac and the web:</strong> you cannot make a Data Model there.</li><li><strong>Lesson 5</strong> is about Python. It also works on a Mac and on the web, but only with some Microsoft 365 plans.</li></ul><p>Download <strong>JuniperSoap.xlsx</strong>. You use it in lessons 1 to 5. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</p>"},
            {"type": "learn", "title": "Add the tables", "html": "<!--term--><p>The three lists are Excel tables already. Their names are <strong>Orders</strong>, <strong>Products</strong> and <strong>Shops</strong>.</p><ol><li>Go to the sheet <strong>Orders</strong> and click one cell in the table.</li><li>Click <strong>Power Pivot > Add to Data Model</strong>. The Power Pivot window opens.</li><li>Close this window. Your work is safe.</li><li>Do the same with <strong>Products</strong> and <strong>Shops</strong>.</li></ol>",
             "terms": [term("Add to Data Model")], "excel": ADD_BOX, "after": "<p>To see the tables again, click <strong>Power Pivot > Manage</strong>. Each table has its own tab at the bottom of the window.</p>", "cheat": [{"code": "Power Pivot > Add to Data Model", "say": "Put a table in the Data Model"}, {"code": "Power Pivot > Manage", "say": "Open the Power Pivot window"}], "remember": rem(2)},
            {"type": "learn", "title": "Make the pivot table", "html": "<ol><li>In Excel, click <strong>Insert > PivotTable > From Data Model</strong>. Choose <strong>New Worksheet</strong> and click <strong>OK</strong>.</li><li>Look at <strong>PivotTable Fields</strong>. You see three tables. Click the small arrow beside a name to see its columns.</li><li>From <strong>Products</strong>, put <strong>Product</strong> in <strong>Rows</strong>.</li><li>From <strong>Orders</strong>, put <strong>Packs</strong> in <strong>Values</strong>.</li></ol>",
             "excel": PIVOT_BOX, "after": "<p>Excel may show a yellow message about relationships. Do not click its buttons yet. Look at the numbers first.</p>", "cheat": [{"code": "Insert > PivotTable > From Data Model", "say": "Make a pivot table from all the tables"}]},
            task("In Excel: look at the numbers", "<p>Read the pivot table. What is the <strong>Grand Total</strong>? What number is beside <strong>Lavender</strong>?</p>", [("Grand Total of Packs", PACKS, "Packs must be in Values, and it must say Sum of Packs."), ("Packs of Lavender", PACKS, "Type the number that you see, even if it looks wrong.")], "The two numbers may surprise you. The next step says why."),
            q(f"Every soap shows {PACKS} packs. What is the reason?", ["Excel does not know how the tables belong together", "Every soap sold the same", "The table Orders is empty", "The pivot table is too small"], "Orders has only a ProductID. Excel cannot connect it to the names in Products yet. You do that in the next lesson."),
            {"type": "fill", "ask": "Complete the sentences.", "code": ["Tables that work together are in the Data [[Model]].", "A list of sales is a [[fact]] table.", "A price list is a [[lookup]] table.", "You add tables on the tab Power [[Pivot]]."], "extra": ["chart", "Query"], "explain": "The fact table says what happened. The lookup tables describe it."},
        ]}


def lesson2():
    shown = [("P3", 2, None), ("P1", 4, None), ("P3", 3, None)]
    names = {p[0]: p[1] for p in PRODUCTS}
    ines = packs(only(SALES0, "Manager", "Ines"))
    return {
        "id": "relationships", "title": "Relationships", "summary": "Link the orders to the products and the shops, so that every number goes to the right row. Then find an order with an unknown product. You need Excel for Windows for the tasks.",
        "steps": [
            {"type": "learn", "title": "The tables must meet", "html": BEYOND.format(FILE) + NEED.format("The three tables must be in the Data Model (lesson 1).") + "<p>Orders and Products both have the column <strong>ProductID</strong>. This is where they meet.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Relationship"), term("Primary column"), term("Foreign column")], "image": img("a-line-between-two-tables", "The table Orders and the table Products. A line goes from ProductID in Orders to ProductID in Products"),
             "after": "<p>Do you know Access? There, the same two columns are called <strong>primary key</strong> and <strong>foreign key</strong>.</p>", "remember": rem(4, 5)},
            by_hand("You are the Data Model", "<p>Columns E and F hold the products. Follow the relationship yourself: type the name of each product in <strong>column C</strong>.</p>", ["ID", "Packs", "Product", None, "ID", "Product"], [(*r, None, *p) for r, p in zip(shown + [(None, None, None)], [(p[0], p[1]) for p in PRODUCTS])],
                    [(names[r[0]],) for r in shown], "Find the same ID in column E, and take the name beside it.", 2, (34, 56, 84, 8, 34, 84)),
            {"type": "learn", "title": "One soap, many orders", "html": "<!--term--><p>P1 is in Products once. It is in Orders three times, because people bought Lavender three times. That is right.</p>", "terms": [term("One-to-many")], "image": img("one-soap-many-orders", "One row, P1 Lavender, in Products. Three lines go from it to three orders of P1"),
             "after": "<p>Two rows with P1 in Products are a problem. Excel does not know which one it must use, so it does not make the relationship.</p>"},
            q("Which column can be the primary column?", ["The number on a passport, in a list of people", "The town, in a list of customers", "The colour, in a list of cars", "The day of the week, in a list of sales"], "Every person has a different passport number. Towns, colours and days come many times."),
            {"type": "learn", "title": "Make two relationships", "html": "<ol><li>Click <strong>Data > Relationships</strong> and then <strong>New</strong>.</li><li><strong>Table:</strong> Orders. <strong>Column (Foreign):</strong> ProductID.</li><li><strong>Related Table:</strong> Products. <strong>Related Column (Primary):</strong> ProductID. Click <strong>OK</strong>.</li><li>Click <strong>New</strong> again. Link <strong>Shop</strong> in Orders to <strong>Shop</strong> in Shops.</li><li>Click <strong>Close</strong>.</li></ol>",
             "excel": REL_BOX, "after": "<p>Is a table in the list twice? Choose the one that starts with <strong>Data Model Table</strong>.</p>", "cheat": [{"code": "Data > Relationships > New", "say": "Link two tables"}]},
            {"type": "learn", "title": "See the lines", "html": "<!--term--><p>You can drag the boxes, so that you see the lines better. Now look at your pivot table again: the numbers are different.</p>", "terms": [term("Diagram View")], "image": img("diagram-view-three-tables", "Diagram View with Orders in the middle. One line goes to Products and one line goes to Shops"), "excel": DIAGRAM_BOX,
             "cheat": [{"code": "Power Pivot > Manage > Diagram View", "say": "See the tables and the lines"}], "remember": rem(6)},
            task("In Excel: check the packs", "<p>How many packs of <strong>Lavender</strong> do you see now?</p><p>Then take <strong>Product</strong> out of Rows and put <strong>Manager</strong> from the table <strong>Shops</strong> there. How many packs did the shops of <strong>Ines</strong> sell?</p>",
                 [("Packs of Lavender", PACKS_BY["Lavender"], f"Do you still see {PACKS}? Then the relationship with Products is missing."), ("Packs for Ines", ines, f"Do you see {PACKS}? Then link Shop in Orders to Shop in Shops.")], "Ines has two shops: Market and Online."),
            {"type": "learn", "title": "Who is (blank)?", "html": f"<p>Put <strong>Product</strong> in Rows again and take <strong>Manager</strong> out. The pivot table has a row with the name <strong>(blank)</strong>: {PACKS_BY['(blank)']} packs of an unknown soap.</p><p>Find it like this:</p><ol><li>Open the table <strong>Orders</strong> in PivotTable Fields.</li><li>Put its <strong>ProductID</strong> in <strong>Rows</strong>, under Product.</li><li>Read the ID under <strong>(blank)</strong>.</li></ol>",
             "image": img("why-is-there-a-blank-row", "Orders has the ID P5. The table Products stops at P4. In the pivot table, the packs of P5 are beside (blank)"), "after": "<p>A (blank) row is useful. It tells you that something is missing.</p>", "remember": rem(7)},
            task("In Excel: find the missing soap", f"<p>Which ProductID is under <strong>(blank)</strong>?</p><p>Now add this soap under the last row on the sheet <strong>Products</strong>: <strong>{', '.join(map(str, MINT))}</strong>. Click <strong>Data > Refresh All</strong>. How many packs does <strong>{MINT[1]}</strong> have?</p>",
                 [("The missing ProductID", MINT[0], "Use ProductID from the table Orders, not from Products."), (f"Packs of {MINT[1]}", PACKS_BY["(blank)"], "Is the new row part of the table? Did you refresh?")], "Now you can take ProductID out of Rows again.", excel=REFRESH_BOX),
            q("In Products, P2 is there twice by mistake. What happens when you link Orders to Products?", ["Excel cannot make the relationship", "Excel uses the first P2", "Excel deletes one P2", "All the packs are counted twice"], "The primary column must have a different value in every row. Take out the second P2 first."),
            {"type": "fill", "ask": "Put the right words in the gaps.", "code": ["Table: [[Orders]]", "Column (Foreign): ProductID", "Related Table: [[Products]]", "Related Column ([[Primary]]): ProductID"], "extra": ["Shops", "Packs"], "explain": "The long list comes first. The list with one row for each item comes second."},
        ]}


def lesson3():
    kinds = {r["ProductID"]: r for r in ALL_PRODUCTS}
    some = O_ROWS[:4]
    who = [(r["Order"], r["Customer"]) for r in O_ROWS[:5]]
    n_who = len({w for _, w in who})
    return {
        "id": "your-first-measures", "title": "Your First Measures", "summary": "Bring prices into the orders, and write formulas that work in every cell of a pivot table. You need Excel for Windows for the tasks.",
        "steps": [
            {"type": "learn", "title": "What did each order cost?", "html": BEYOND.format(FILE) + NEED.format("You need the two relationships from lesson 2.") + "<p>The packs are in Orders. The price is in Products. The relationship connects them, so one short formula can bring the price.</p><!--term-->",
             "terms": [term("RELATED")], "image": img("related-brings-the-price", "RELATED follows the line from an order of P3 to Products and brings back the price 12. Then 2 packs times 12 is 24"),
             "after": "<p>RELATED does the same job as XLOOKUP. It is shorter, because the relationship already says where to look.</p>"},
            by_hand("You are RELATED", "<p>Columns E and F hold the prices. Find the price of each product and type packs * price in <strong>column C</strong>.</p>", ["ID", "Packs", "Paid", None, "ID", "Price"], [(r["ProductID"], r["Packs"], None, None, p[0], p[3]) for r, p in zip(some, PRODUCTS)],
                    [(r["Packs"] * kinds[r["ProductID"]]["Price"],) for r in some], "Find the ID in column E. Then multiply the packs by the price.", 2, (48, 60, 62, 10, 48, 60)),
            {"type": "learn", "title": "Add a calculated column", "html": f"<p>You know calculated columns from Excel tables. In Power Pivot they work in the same way: one formula fills every row.</p><ol><li>Click <strong>Power Pivot > Manage</strong> and open the tab <strong>Orders</strong>.</li><li>Click the first empty cell under <strong>Add Column</strong>.</li><li>Type this formula and press <kbd>Enter</kbd>:</li></ol>{pre(dax(0))}<ol start=\"4\"><li>Right-click the heading of the new column and choose <strong>Rename Column</strong>. Type <strong>Paid</strong>.</li><li>Close the window.</li></ol>",
             "excel": COLUMN_BOX, "cheat": [{"code": dax(0), "say": "Packs times the price from the other table"}], "remember": rem(10)},
            {"type": "learn", "title": "A formula for the whole pivot table", "html": f"<!--term--><!--term--><p>This measure adds up the column Paid:</p>{pre(dax(1))}<p>You write it once. In the row Lavender, it adds only the orders of Lavender. In the Grand Total, it adds all of them.</p>", "terms": [term("Measure"), term("DAX")],
             "image": img("one-measure-many-cells", f"The measure Total Sales in a pivot table. The row Lavender shows {PAID_BY['Lavender']}, the row Rose Box shows {PAID_BY['Rose Box']}, and the Grand Total shows {PAID}"), "remember": rem(8, 9)},
            choose("Your turn: column or measure?", "<p>Which one do you need? Choose from the list in column B.</p>", ("You want", "Your choice"), [("The price of every order", "Column"), ("Total sales of each shop", "Measure"), ("Number of customers", "Measure"), ("\"Big\" or \"Small\" beside each order", "Column")],
                   "Column, Measure", "One answer in each row of the table is a column. One answer for many rows is a measure.", {"Column": "You want one answer in each row of the table.", "Measure": "You want one answer for many rows together."}),
            {"type": "learn", "title": "Make the measure", "html": f"<ol><li>In Excel, click <strong>Power Pivot > Measures > New Measure</strong>.</li><li><strong>Table name:</strong> Orders. <strong>Measure name:</strong> Total Sales.</li><li>In <strong>Formula</strong>, type <code>{dax(1)}</code>. The box already has an <strong>=</strong>. Write only one.</li><li>Click <strong>Check Formula</strong>, and then <strong>OK</strong>.</li><li>In the pivot table, take out <strong>Packs</strong>. Put <strong>Total Sales</strong> in <strong>Values</strong>.</li></ol><!--term-->",
             "terms": [term("Manage Measures")], "excel": MEASURE_BOX, "after": "<p>In PivotTable Fields, a measure has the letters <strong>fx</strong> beside its name.</p>", "cheat": [{"code": dax(1), "say": "A measure that adds up a column"}, {"code": "Power Pivot > Measures > New Measure", "say": "Write a new measure"}], "remember": rem(12)},
            task("In Excel: check Total Sales", "<p><strong>Product</strong> must be in Rows. What is the Grand Total of <strong>Total Sales</strong>? What does <strong>Rose Box</strong> show?</p>", [("Grand Total", PAID, "Is Mint in the table Products, with the price 5? Does the column Paid multiply the packs by the price?"), ("Rose Box", PAID_BY["Rose Box"], "Rose Box costs 12, and people bought 5 packs.")], "Check one by hand: how many packs of Rose Box are in Orders?"),
            {"type": "learn", "title": "Count each customer once", "html": f"<p>Ada bought soap three times. She is still one customer.</p><!--term-->{pre(dax(2))}", "terms": [term("DISTINCTCOUNT")], "image": img("count-each-customer-once", "Five orders from Ada, Ben, Ada, Cleo and Dev. COUNT says 5 orders. DISTINCTCOUNT says 4 customers"),
             "after": "<p>Ada bought at Market and at Station. She counts as one customer in both rows, but only once in the Grand Total.</p>", "cheat": [{"code": dax(2), "say": "Count each customer once"}], "remember": rem(11)},
            by_hand("You are DISTINCTCOUNT", "<p>How many <strong>different</strong> customers are in this list? Type the number in <strong>C2</strong>.</p>", ["Order", "Customer", "Different"], [(o, w) for o, w in who], [(n_who,)], "Count every name only once.", 2, (70, 100, 100)),
            {"type": "learn", "title": "Build a measure from measures", "html": f"<p>A measure can use other measures. You write their names in square brackets.</p><!--term-->{pre(dax(3))}<p>Make two new measures in the table Orders:</p><ol><li><strong>Customers:</strong> <code>{dax(2)}</code></li><li><strong>Sales per Customer:</strong> <code>{dax(3)}</code></li></ol><p>Put both in <strong>Values</strong>. Take <strong>Product</strong> out of Rows, and put <strong>Shop</strong> from the table <strong>Shops</strong> there.</p>",
             "terms": [term("DIVIDE")], "after": "<p>With <code>/</code>, a shop without customers would show an error. DIVIDE shows an empty cell.</p>", "cheat": [{"code": dax(3), "say": "Divide two measures"}]},
            task("In Excel: customers and shops", "<p>Look at the <strong>Grand Total</strong> first. Then add up the customers of the three shops yourself.</p>", [("Customers, Grand Total", PEOPLE, "The five names are Ada, Ben, Cleo, Dev and Eli. If you see 12, you counted the orders."), ("The three shops added up", sum(SHOP_PEOPLE.values()), "Add the numbers of Market, Online and Station."), ("Sales per Customer, Grand Total", whole(PAID / PEOPLE), f"{PAID} divided by {PEOPLE}.")], "Read the numbers in the column Customers."),
            q(f"The shops show {', '.join(map(str, sorted(SHOP_PEOPLE.values())))} customers, but the Grand Total is {PEOPLE}. Why?", ["Some people buy in more than one shop", "The pivot table is broken", "One shop is hidden", "A relationship is missing"], "The Grand Total looks at all the orders again and counts each person once."),
        ]}


def lesson4():
    some = [("Everyday", 16), ("Gift", 24), ("Everyday", 9), ("Gift", 10)]
    g, a = sum(p for k, p in some if k == "Gift"), sum(p for _, p in some)
    return {
        "id": "calculate", "title": "CALCULATE", "summary": "Tell a measure which rows it must use. Then work out a share of the total. You need Excel for Windows for the tasks.",
        "steps": [
            {"type": "learn", "title": "Which rows does this cell use?", "html": BEYOND.format(FILE) + NEED.format("You need the measure Total Sales from lesson 3.") + "<p>Every cell of a pivot table has its own filters. The row, the column and the slicers decide which orders it uses.</p><!--term-->",
             "terms": [term("Filter context")], "image": img("the-filters-of-one-cell", "A pivot table with products in the rows and the slicer set to May. An arrow goes to the cell Lavender. It uses only the orders with Lavender and May"), "after": "<p>The Grand Total has no filter from the rows. That is why it uses all the products.</p>"},
            q("Shops are in the rows and months are in the columns. Which orders does the cell Market, June use?", ["The orders of Market in June", "All the orders of Market", "All the orders in June", "All the orders"], "The row and the column work together."),
            {"type": "learn", "title": "Change the filters", "html": f"<p>How much did the gift boxes sell? You could filter the pivot table. Or you make a measure that always looks at the gifts:</p>{pre(dax(4))}<!--term--><!--term-->", "terms": [term("CALCULATE"), term("Filter argument")],
             "image": img("the-parts-of-calculate", "CALCULATE in two parts. The first part, Total Sales, says what to work out. The second part, Kind is Gift, says which rows to use"), "after": "<p>Read it like this: work out Total Sales, but only for products of the kind Gift.</p>", "cheat": [{"code": dax(4), "say": "The same measure, only for gifts"}], "remember": rem(13, 16)},
            by_hand("You are CALCULATE", "<p>Work out two totals from the list in columns A and B. Type them in <strong>column E</strong>: all the sales, and only the gifts.</p>", ["Kind", "Paid", None, "Measure", "Result"], [(k, p, None, m) for (k, p), m in zip(some, ("All", "Gift", None, None))], [(a,), (g,)], "For Gift, use only the rows where column A says Gift.", 4, (84, 52, 10, 78, 70)),
            {"type": "learn", "title": "Do it in Excel", "html": f"<ol><li>Click <strong>Power Pivot > Measures > New Measure</strong>.</li><li><strong>Table name:</strong> Orders. <strong>Measure name:</strong> Gift Sales.</li><li>Formula: <code>{dax(4)}</code></li><li>Click <strong>Check Formula</strong> and <strong>OK</strong>.</li><li>Put <strong>Shop</strong> from the table Shops in Rows. Put <strong>Total Sales</strong> and <strong>Gift Sales</strong> in Values.</li></ol>", "excel": MEASURE_BOX},
            task("In Excel: gifts in each shop", "<p>What is the Grand Total of <strong>Gift Sales</strong>? What does <strong>Market</strong> show?</p>", [("Gift Sales, Grand Total", GIFT, f"Do you see {PAID}? Then the filter is missing. Do you see nothing? Check the word Gift."), ("Gift Sales, Market", GIFT_BY["Market"], "Shop must be in Rows. Market sold 1 Citrus Box and 3 Rose Boxes.")], "Rose Box costs 12 and Citrus Box costs 10."),
            {"type": "learn", "title": "A surprise in the rows", "html": "<p>Take <strong>Shop</strong> out of Rows and put <strong>Kind</strong> from Products there. Look at <strong>Gift Sales</strong>: the row <strong>Everyday</strong> shows the sales of the gifts too.</p><p>The row says <strong>Everyday</strong>. CALCULATE says <strong>Gift</strong>. Both are filters on the column Kind, and CALCULATE wins.</p>",
             "image": img("calculate-replaces-the-filter", f"A pivot table with Everyday and Gift in the rows. Total Sales shows {PAID - GIFT} and {GIFT}. Gift Sales shows {GIFT} in both rows"), "remember": rem(14)},
            q("Products are in the rows. Slicer on Month: May. What does Gift Sales use for the month?", ["Only May, because CALCULATE does not change Month", "All the months", "Only June", "No month, so the cell is empty"], "CALCULATE replaces only the filter on Kind. The slicer on Month still works."),
            {"type": "learn", "title": "A share of the total", "html": f"<p>What share of the sales comes from each soap? You need the sales of one soap and the sales of <strong>all</strong> soaps in the same cell.</p><!--term-->{pre(dax(5))}<ol><li>Make this measure in the table Orders. Name: <strong>Product Share</strong>.</li><li>In the box, under <strong>Category</strong>, choose <strong>Number</strong>. Then choose <strong>Percentage</strong> as the format.</li><li>Put <strong>Product</strong> in Rows and <strong>Product Share</strong> in Values.</li></ol>",
             "terms": [term("ALL")], "image": img("a-share-of-the-total", f"Mint sold {PAID_BY['Mint']}. All the products sold {PAID}. {PAID_BY['Mint']} divided by {PAID} is {SHARE['Mint']} percent"), "cheat": [{"code": "ALL(Products)", "say": "Forget every filter on Products"}, {"code": dax(5), "say": "The share of the total"}], "remember": rem(15)},
            task("In Excel: the share of each soap", f"<p>Read the measure <strong>Product Share</strong>. {NO_PERCENT}</p>", [("Rose Box, in percent", SHARE["Rose Box"], "Do you see 100%? Then ALL is missing. Do you see 0.3? Choose the format Percentage."), ("Mint, in percent", SHARE["Mint"], f"Mint sold {PAID_BY['Mint']}. The total is {PAID}.")], "Divide the sales of the soap by the total."),
            {"type": "fill", "ask": "Complete the measure: the sales of Online only.", "code": ["=[[CALCULATE]](", "  [Total [[Sales]]],", "  Shops[Shop]=[[\"Online\"]]", ")"], "extra": ["ALL", "Online"], "explain": "First the measure, then the filter. The text is in double quotation marks."},
        ]}


def lesson5():
    small = [("Market", 4), ("Online", 2), ("Market", 6), ("Online", 6)]
    return {
        "id": "a-taste-of-python-in-excel", "title": "A Taste of Python in Excel", "summary": "Read a table with Python, add it up and draw a chart, all in the cells of your sheet. You need Microsoft 365 with Python in Excel for the task.",
        "steps": [
            {"type": "learn", "title": "Python lives in a cell", "html": BEYOND.format(FILE) + NEED_PY + "<!--term--><ul><li><strong>Business and Enterprise plans:</strong> on Windows, on a Mac and on the web.</li><li><strong>Family and Personal plans:</strong> as a preview, on Windows and on the web. On a Mac, only for testers (Microsoft 365 Insider).</li><li><strong>Education plans:</strong> as a preview on Windows, only for testers.</li><li><strong>Phones and tablets:</strong> you can look at the workbook, but the code does not run.</li></ul>",
             "terms": [term("Python in Excel")], "image": img("python-runs-in-the-cloud", "A cell with Python code. The code and the table go to a cloud, and the result comes back to the sheet"), "after": "<p>We checked these plans in December 2026. They can change. You do not install Python on your computer.</p>", "remember": rem(18, 19)},
            {"type": "learn", "title": "Read the table", "html": f"<ol><li>Make a new sheet <strong>after</strong> all the other sheets. Call it <strong>Code</strong>.</li><li>Click <strong>A1</strong> and then <strong>Formulas > Insert Python</strong>. The cell turns green.</li><li>Type these two lines:</li></ol>{pre(*READ)}<ol start=\"4\"><li>Press <kbd>Ctrl</kbd> + <kbd>Enter</kbd>.</li></ol><!--term--><!--term--><!--term-->",
             "terms": [term("xl()"), term("DataFrame"), term("Run")], "excel": PY_BOX, "after": "<p><strong>#All</strong> means the headings and the data. <strong>headers=True</strong> says that the first row is the headings.</p>", "cheat": [{"code": READ[0], "say": "Read the table Orders into df"}], "remember": rem(17)},
            q("What does headers=True tell Python?", ["The first row has the names of the columns", "The table has no names", "Every cell is text", "The table is true"], "Without it, Python can take the headings for data."),
            {"type": "learn", "title": "Object or value?", "html": "<p>A1 now shows a small card with the word <strong>DataFrame</strong>. Click the card to look inside.</p><!--term--><!--term-->", "terms": [term("Python object"), term("Excel value")], "image": img("python-object-or-excel-value", "On the left, one cell with a card and the word DataFrame. On the right, the same result as an Excel value: shops and packs in normal cells"), "excel": OUT_BOX,
             "after": "<p>Leave A1 as an object. The next cells only need the name <strong>df</strong>.</p>", "remember": rem(21)},
            {"type": "learn", "title": "Add up the packs", "html": f"<p>Put this in <strong>A3</strong>. It adds up one column:</p>{pre(*SUM_)}<p>Now the packs of each shop. Put this in <strong>A5</strong>:</p>{pre(*GROUP)}<!--term--><p>The last line keeps the names of the shops beside the numbers. Choose <strong>Excel Value</strong> for A3 and A5.</p>", "terms": [term("groupby")],
             "after": "<p>Excel runs the Python cells row by row, from top to bottom. So the cell that makes <strong>df</strong> must come first.</p>", "cheat": [{"code": SUM_[0], "say": "Add up one column"}, {"code": GROUP[0], "say": "Put the rows of each shop together"}], "remember": rem(20, 22)},
            by_hand("You are Python", "<p>Do <strong>groupby</strong> yourself. Add up the packs of each shop and type the totals in <strong>column E</strong>.</p>", ["Shop", "Packs", None, "Shop", "Packs"], [(s, p, None, n) for (s, p), n in zip(small, ("Market", "Online", None, None))], [(10,), (8,)], "Find all the rows with the same shop, and add their packs.", 4, (76, 60, 10, 76, 76)),
            task("In Excel: packs with Python", "<p>What does <strong>A3</strong> show? In the list from <strong>A5</strong>, how many packs does <strong>Station</strong> have?</p>", [("Result in A3", PACKS, "Look at the code: the column is Packs, with a capital P."), ("Packs of Station", SHOP_PACKS["Station"], "Look in the list under A5. Choose Excel Value to see the numbers.")], "The total is the same as in your first pivot table."),
            q("The code df[\"packs\"].sum() gives an error. What is wrong?", ["The column is Packs, with a capital letter", "sum must have a capital letter", "Python cannot add numbers", "The table has too many rows"], "To Python, packs and Packs are two different names."),
            {"type": "learn", "title": "Try it: a chart from code", "html": f"<p>Python can draw too. Put this in <strong>D1</strong>:</p>{pre(*CHART)}<p>Choose <strong>Excel Value</strong>. The chart appears in the cell. Make the row higher and the column wider to see it better.</p>",
             "after": "<p>There is no check for this step. Change <strong>Packs</strong> or <strong>Shop</strong> to another column and see what happens.</p><p>Do you want more Python? Our <a href=\"../python-course/index.html\">Python Basic</a> course starts from zero.</p>"},
            {"type": "fill", "ask": "Complete the code: the packs for each month.", "code": ["m = df.[[groupby]](\"[[Month]]\")", "p = m[\"Packs\"].[[sum]]()", "p.reset_index()"], "extra": ["month", "add"], "explain": "The heading in the table is Month, with a capital M."},
        ]}


STORY = "<p><strong>Thistledown Ferries</strong> takes clubs to small islands. The bookings, the lines and the fares are in three separate tables. Join them and find out which line earns the most.</p>"


def project():
    t, seal, otter = P1["Grand Total"], P1["Seal Line"], P1["Otter Line"]
    return {
        "id": "thistledown-ferries", "title": "Quiz and Project: Thistledown Ferries", "summary": "Check the whole section with a quiz, then build a Data Model with measures for a ferry company in real Excel.",
        "steps": [
            {"type": "learn", "title": "Section 12 in a nutshell", "html": BEYOND.format("The Data Model connects your tables, and measures do the sums.") + "<ul><li>A <strong>relationship</strong> links the long fact table to a short lookup table.</li><li><strong>RELATED</strong> brings a value from the lookup table.</li><li>A <strong>measure</strong> works in every cell of the pivot table.</li><li><strong>CALCULATE</strong> changes the filters, and <strong>ALL</strong> ignores them.</li><li><strong>Python</strong> can read and add up the tables on your sheets.</li></ul>", "remember": rem(23, 24, 25, 26)},
            q("You make a pivot table from two tables. Every row shows the same total. What do you do?", ["Make a relationship", "Refresh the pivot table", "Sort the rows", "Make a calculated field"], "Without a relationship, Excel cannot send the numbers to the right rows."),
            q("A club books three trips. How often does DISTINCTCOUNT count this club in the Grand Total?", ["Once", "Three times", "Never", "Six times"], "DISTINCTCOUNT counts each different value once."),
            q("Which measure shows the sales in Rome only?", ["=CALCULATE([Sales],City[Name]=\"Rome\")", "=CALCULATE([Sales],City[Name]=Rome)", "=SUM(\"Rome\")", "=ALL(Rome)"], "First the measure, then the filter. Text needs double quotation marks."),
            q("In DIVIDE([Sales],CALCULATE([Sales],ALL(Products))), what does ALL do?", ["It ignores the filters on Products", "It adds all the columns", "It shows all the sheets", "It counts the products"], "So the second number is the total of all products in every row."),
            {"type": "learn", "title": "Project files", "practice": True, "html": STORY + NEED.format("Part 9 uses Python. You can finish the project without it.") + "<p>The workbook has the sheets <strong>Bookings</strong>, <strong>Lines</strong>, <strong>Fares</strong> and <strong>New bookings</strong>. The first three have a table with the same name as the sheet. Look at the code and the model answer only when you finish.</p>"},
            task("Project, part 1: join the tables", "<p>Add the tables <strong>Bookings</strong>, <strong>Lines</strong> and <strong>Fares</strong> to the Data Model. Then make two relationships:</p><ul><li><strong>LineID</strong> in Bookings to <strong>LineID</strong> in Lines</li><li><strong>FareID</strong> in Bookings to <strong>FareID</strong> in Fares</li></ul><p>Make a pivot table from the Data Model, with <strong>Line</strong> in Rows and <strong>Seats</strong> in Values.</p>",
                 [("Seats of Seal Line", seal[0], f"Do you see {t[0]} in every row? Then the relationship with Lines is missing."), ("Seats, Grand Total", t[0], "Seats must be in Values as a sum.")], "Bookings is the fact table. Take Line from the table Lines.", excel=REL_BOX),
            task("Project, part 2: a line is missing", "<p>The pivot table has a row <strong>(blank)</strong>. How many seats does it have? Which <strong>LineID</strong> is it?</p>", [("Seats of (blank)", by(TRIPS0, "Line", seats)["(blank)"], "Read the number beside (blank)."), ("The missing LineID", "L4", "Put LineID from the table Bookings under Line in Rows.")], "Use LineID from Bookings, as in lesson 2. Take it out again when you finish."),
            task("Project, part 3: add the line", f"<p>On the sheet <strong>Lines</strong>, add this row under the last line: <strong>{', '.join(OTTER)}</strong>. Click <strong>Data > Refresh All</strong>.</p><p>Now take <strong>Line</strong> out of Rows and put <strong>Coast</strong> there.</p>", [("Seats of South", by(TRIPS, "Coast", seats)["South"], "Do you see 20? Then Otter Line is not in the Data Model yet. Refresh all.")], "There must be no (blank) row now.", excel=REFRESH_BOX),
            task("Project, part 4: the takings", "<p>In Power Pivot, add a calculated column to <strong>Bookings</strong>: the seats times the price from <strong>Fares</strong>. Name: <strong>Cost</strong>.</p><p>Then make the measure <strong>Takings</strong>: the sum of Cost. Put <strong>Line</strong> in Rows and <strong>Takings</strong> in Values.</p>", [("Takings, Grand Total", t[1], f"If you see {sum(r['Price'] for r in TRIPS)}, you added the prices without the seats."), ("Takings of Seal Line", seal[1], "Did you multiply the seats by RELATED(Fares[Price])?")], "The column uses RELATED, and the measure uses SUM.", excel=COLUMN_BOX),
            task("Project, part 5: how many clubs?", "<p>Make two measures and put them in Values:</p><ul><li><strong>Clubs:</strong> count each club once.</li><li><strong>Takings per Club:</strong> divide Takings by Clubs.</li></ul>", [("Clubs, Grand Total", t[2], f"If you see {len(BOOKINGS)}, you counted the bookings. If you typed 12, you added up the rows."), ("Takings per Club, Grand Total", whole(t[3]), f"{t[1]} divided by {t[2]}. If you see {whole(t[1] / len(BOOKINGS))}, you divided by the bookings."), ("Takings per Club, Otter Line", whole(otter[3]), "Two clubs used this line.")], "Use DISTINCTCOUNT and DIVIDE.", excel=MEASURE_BOX),
            task("Project, part 6: only the adults", "<p>Make the measure <strong>Adult Takings</strong>. It works out Takings only for the fare <strong>Adult</strong>.</p>", [("Adult Takings, Grand Total", t[4], f"Do you see {t[1]}? Then the filter is missing."), ("Adult Takings, Seal Line", seal[4], "10 seats at 10 each.")], "Use CALCULATE with the column Fare in the table Fares. Adult needs double quotation marks."),
            task("Project, part 7: the share of each line", f"<p>Make the measure <strong>Line Share</strong>: the takings of one line divided by the takings of <strong>all</strong> lines. Show it as a percentage. {NO_PERCENT}</p>", [("Seal Line, in percent", whole(seal[5] * 100), "Is every line 100%? Then ALL(Lines) is missing."), ("Otter Line, in percent", whole(otter[5] * 100), f"{otter[1]} divided by {t[1]}.")], "Use DIVIDE, CALCULATE and ALL(Lines)."),
            task("Project, part 8: new bookings", "<p>Copy the three bookings from the sheet <strong>New bookings</strong>, without the headings. Paste them right under the table on the sheet <strong>Bookings</strong>. Click <strong>Data > Refresh All</strong>.</p><p>All your measures work again. Read the Grand Total.</p>",
                 [("Seats", P2["Grand Total"][0], f"Do you still see {t[0]}? Refresh all."), ("Takings", P2["Grand Total"][1], f"Do you still see {t[1]}? Refresh all."), ("Clubs", P2["Grand Total"][2], "There is one new club: Drum Circle."), ("Takings per Club", whole(P2["Grand Total"][3]), "900 divided by 6.")], "Did you paste the rows only once? The table must grow to 18 bookings.", excel=REFRESH_BOX),
            task("Project, part 9 (optional): Python", "<p>Make a new sheet after all the others. Read the table <strong>Bookings</strong> with <strong>xl()</strong>. Add up all the seats, and then the seats of each club.</p><p>No Python in your Excel? Choose <strong>Skip this task</strong> in the help. Your project is finished.</p>", [("All the seats", seats(TRIPS2), "Do part 8 first. The column is Seats, with a capital S."), ("Seats of Drum Circle", CLUB_SEATS["Drum Circle"], "Use groupby(\"Club\") and choose Excel Value.")], "Use the code of lesson 5. Change Orders to Bookings, Shop to Club and Packs to Seats.", excel=PY_BOX),
        ]}


def main():
    data = {"lessons": [lesson1(), lesson2(), lesson3(), lesson4(), lesson5(), project()]}
    balance(data["lessons"])
    steps = [(les["id"], st) for les in data["lessons"] for st in les["steps"]]
    used = [(t["word"], t["say"]) for _, st in steps for t in st.get("terms", [])]
    said = [r for _, st in steps for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(REM[1:]) - set(said), len(used), len(said))
    for name, st in steps:
        assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (name, st.get("title"))
        assert not (st["type"] != "learn" and st.get("remember")), "a Remember box only shows on a learn step"
    (XC / "section-12.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-12.json", len(steps), "steps", sum(s["type"] == "code" for _, s in steps), "tasks", len(T), "cards", len(REM) - 1, "remember", SHOP_PACKS, SHOP_PAID, SHOP_PEOPLE, SHARE)


if __name__ == "__main__":
    main()
