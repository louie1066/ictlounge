"""Builds content/excel-expert/section-11.json (Excel Expert, Section 11 Bonus: Power Query). Run: python3 scripts/make_excel_expert_section11.py
Diagrams: section_11() in scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert

All data is original (Bramble Stitch Yarn Shop in lessons 1 to 6, Velvet Curtain Cinemas in the project, both made up). The key word cards (T) and Remember sentences (REM) are as Mark approved them on
25 Dec 2026 (claude/excel-expert-section11-proposal.md): do not reword them. Power Query cannot run here, so clean(), append() and the other small functions below do the same steps in Python, and every
number in the text comes from them. The learner works in real Excel and types results into the page.
Checked on Microsoft pages (25 Dec 2026): append by heading and null, join kinds, the match message, Attribute and Value, Unpivot Other Columns, capital letters and duplicates, From Folder, plans for the web."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import balance, sheet  # noqa: E402
from make_excel_expert_section9 import lst, num, q, typed, word  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-expert"

T = {
    "Power Query": ("A tool in Excel that gets data, cleans it and remembers every step.", "Data > Get Data"),
    "Query": ("One saved set of steps, with a name.", "Sales"),
    "Source": ("The place that the data comes from.", "A table, a CSV file, a folder"),
    "Power Query Editor": ("The window where you clean the data before it goes to a sheet.", "Data > From Table/Range"),
    "Load": ("Puts the finished data in your workbook.", "Home > Close & Load"),
    "Applied Steps": ("The list of everything you did to the data, in order.", "Source, Changed Type, Trimmed Text"),
    "Data type": ("Tells Power Query what a column holds.", "Text, Whole Number, Date"),
    "Trim": ("Removes the spaces before and after the text.", '"  Red wool " becomes "Red wool"'),
    "Capitalize Each Word": ("Starts every word with a capital letter and makes the other letters small.", "red WOOL becomes Red Wool"),
    "Remove Duplicates": ("Keeps one row for each value in the column that you select.", "One row for each order number"),
    "Append": ("Puts the rows of one list under the rows of another list.", "9 rows + 8 rows = 17 rows"),
    "Append Queries as New": ("Makes a new query with the rows of both lists. The first two queries stay the same.", "North + South = AllSales"),
    "null": ("The word that Power Query shows for an empty cell.", "null"),
    "Connection only": ("The query is ready to use, but its data is not on a sheet.", "Only Create Connection"),
    "Merge": ("Adds columns from another list by matching a column.", "Bring the price from the price list"),
    "Matching column": ("The column that connects two lists.", "Product"),
    "Join kind": ("Chooses which rows stay after a merge.", "Left Outer, Left Anti"),
    "Left Outer": ("Keeps every row of the first list and adds the matches from the second list.", "Every sale, with its price"),
    "Left Anti": ("Keeps only the rows of the first list that have no match.", "Sales with no price"),
    "Expand button": ("Chooses which columns to bring from the second list.", "Two arrows in the column heading"),
    "Custom Column": ("A new column that you make with a formula.", "[Tickets] * [Price]"),
    "Crosstab": ("A table with one group of headings across the top and another group down the side.", "Months across, shops down"),
    "Unpivot": ("Turns columns into rows.", "Jan, Feb and Mar become one Month column"),
    "Attribute": ("The new column that holds the old headings.", "Rename it to Month"),
    "Value": ("The new column that holds the numbers.", "Rename it to Sales"),
    "Unpivot Other Columns": ("Unpivots every column except the ones that you select.", "Select Shop first"),
    "Refresh": ("Runs all the steps again with the newest data.", "Data > Refresh All"),
    "From Folder": ("Reads the files in one folder, so that you can join them into one list.", "Week1.csv, Week2.csv"),
    "Combine Files": ("Joins the files with the same steps for each one.", "Combine & Transform Data"),
    "Sample File": ("The file that shows Power Query what all the files look like.", "First file"),
    "Data Source Settings": ("The box where you tell Excel that a file or folder has moved.", "Change Source"),
}
REM = [None,
       "Power Query does not change your original data. It makes a clean copy.",
       "Use Power Query for a job that you repeat, such as a list that comes every week.",
       "Give every query a clear name. The table on the sheet gets the same name.",
       "Do not type in the table that Power Query makes. The next refresh can remove your changes.",
       "Clean the data in the editor, not on the sheet. Then Excel can repeat your steps.",
       "Ctrl+Z does not work in the editor. Click the X next to a step to remove it.",
       "Capital letters matter in Power Query. \"red wool\" and \"Red Wool\" are different.",
       "Trim and fix the capital letters before you remove duplicates or match lists.",
       "Select the right column before you click Remove Duplicates.",
       "Append adds rows. Merge adds columns.",
       "Append matches columns by their headings, not by their order.",
       "If one heading is different, you get an extra column with null in it.",
       "Clean each list before you append it.",
       "The matching columns must have the same data type.",
       "Read the message at the bottom of the Merge box. It tells you how many rows match.",
       "Use Left Anti to find the rows that have no match.",
       "If a value is in the second list twice, its rows come twice in the result.",
       "Pivot tables, filters and formulas work best with one row for each fact.",
       "Select the columns that must stay, then choose Unpivot Other Columns.",
       "Rename Attribute and Value, so that other people understand the table.",
       "A query does not update when the source changes. Refresh it.",
       "Keep only the files that you want to join in the folder.",
       "Every file must have the same headings.",
       "If somebody renames a heading in the source, the query can stop with an error.",
       "Count the rows before and after each big step.",
       "Build and test the query with a small list first.",
       "After a refresh, check one total by hand."]
assert (len(T), len(REM) - 1) == (31, 27)

# ---------- Data: Bramble Stitch Yarn Shop (lessons). None is an empty row in the table ----------
NORTH_HEAD, SOUTH_HEAD = ["Order", "Product", "Packs"], ["Order", "Packs", "Item"]
NORTH = [("N01", "Red Wool", 3), ("N02", "  blue wool", 2), ("N03", "Cotton", 4), None, ("N04", "RED WOOL", 1), ("N05", "Needles", 2), ("N03", "cotton ", 4), ("N06", "Silk", 2), ("N07", "Blue Wool", 5), ("N05", "needles", 2), ("N08", "Buttons", 6)]
SOUTH = [("S01", 2, "Cotton"), ("S02", 4, "red wool"), ("S03", 1, "Silk "), ("S04", 3, "  Buttons"), ("S02", 4, "Red Wool"), ("S05", 2, "Needles"), ("S06", 5, "COTTON")]
PRICES = [("Red Wool", 6), ("Blue Wool", 6), ("Cotton", 4), ("Needles", 3), ("Buttons", 2)]
SILK = ("Silk", 9)
NORTH_NEW = [("N09", "cotton", 3), ("N10", " Red Wool", 2)]
MONTHS, MONTHLY = ["Jan", "Feb", "Mar"], [("North", 40, 35, 52), ("South", 28, 31, 30), ("Online", 15, 22, 26)]
APRIL = [47, 33, 29]
WEEK_HEAD = ["Day", "Product", "Packs"]
WEEKS = {"Week1": [("Mon", "Red Wool", 3), ("Tue", "Cotton", 2), ("Thu", "Silk", 1), ("Sat", "Buttons", 4)],
         "Week2": [("Mon", "Cotton", 5), ("Wed", "Blue Wool", 2), ("Thu", "Needles", 1), ("Fri", "Red Wool", 2), ("Sat", "Silk", 3)],
         "Week3": [("Tue", "Buttons", 6), ("Wed", "Cotton", 1), ("Fri", "Blue Wool", 4), ("Sat", "Red Wool", 2)]}

# ---------- Data: Velvet Curtain Cinemas (project, approved) ----------
LAKE_HEAD, TOWN_HEAD = ["Booking", "Film", "Day", "Tickets"], ["Booking", "Day", "Film", "Tickets"]
LAKESIDE = [("L101", "Paper Planets", "Thu", 4), ("L102", " silent harbour", "Thu", 2), ("L103", "Robot Picnic", "Fri", 5), None, ("L104", "PAPER PLANETS", "Fri", 3), ("L105", "Seven Umbrellas", "Fri", 2),
            ("L103", "robot picnic ", "Fri", 5), ("L106", "Midnight Bakery", "Sat", 6), ("L107", "Silent Harbour", "Sat", 4), ("L108", "seven umbrellas", "Sat", 3), ("L107", "Silent Harbour", "Sat", 4), ("L109", "Robot Picnic", "Sat", 7)]
OLD_TOWN = [("T201", "Thu", "Robot Picnic", 2), ("T202", "Thu", "Seven Umbrellas ", 5), ("T203", "Fri", "silent harbour", 3), ("T204", "Fri", "Paper Planets", 6), None, ("T202", "Thu", "seven umbrellas", 5),
            ("T205", "Sat", "MIDNIGHT BAKERY", 4), ("T206", "Sat", "Paper Planets", 8), ("T207", "Sat", " Robot Picnic", 3), ("T208", "Sat", "Silent Harbour", 2)]
NEW_BOOKINGS = [("T209", "Sun", "Paper Planets", 5), ("T210", "Sun", " midnight bakery", 2), ("T208", "Sat", "silent harbour", 2), ("T211", "Sun", "Seven Umbrellas", 4)]
FILM_HEAD = ["Film", "Kind", "Price"]
FILMS = [("Paper Planets", "Family", 6), ("Silent Harbour", "Drama", 9), ("Robot Picnic", "Family", 7), ("Seven Umbrellas", "Comedy", 8)]
BAKERY = ("Midnight Bakery", "Comedy", 10)
DAYS, TARGETS, SUNDAY = ["Thu", "Fri", "Sat"], [("Lakeside", 8, 10, 20), ("Old Town", 6, 12, 18)], [12, 10]


# ---------- The steps of Power Query, in Python. A list is a list of dicts: heading -> value ----------
def rows(head, data):
    return [dict(zip(head, r)) if r else dict.fromkeys(head) for r in data]


def clean(data, text, key, trim=True, case=True, unique=True):
    """Remove Blank Rows, Trim and Capitalize Each Word on the text column, Remove Duplicates on the key column."""
    out = [dict(r) for r in data if any(v is not None for v in r.values())]
    for r in out:
        r[text] = r[text].strip() if trim else r[text]
        r[text] = r[text].title() if case else r[text]
    if not unique:
        return out
    first = {}
    for r in out:
        first.setdefault(r[key], r)   # the first row of each value stays, in its place
    return list(first.values())


def append(a, b):
    """Append matches the headings. A heading that is not in both lists gives None (null)."""
    head = list(dict.fromkeys([*a[0], *b[0]]))
    return [{h: r.get(h) for h in head} for r in a + b]


def merge(a, b, on, anti=False):
    """Left Outer (or Left Anti). Capital letters matter, as in Power Query."""
    find = {r[on]: r for r in b}
    return [dict(r) for r in a if r[on] not in find] if anti else [r | {k: find.get(r[on], {}).get(k) for k in b[0] if k != on} for r in a]


def unpivot(data, keep, names):
    return [{keep: r[keep], names[0]: h, names[1]: v} for r in data for h, v in r.items() if h != keep and v is not None]


total = lambda data, col: sum(r[col] for r in data)
paid = lambda data, n, new: [r | {new: r[n] * r["Price"]} for r in data]

south = lambda name="Product": [{"Order": r["Order"], "Packs": r["Packs"], name: r["Item"]} for r in clean(rows(SOUTH_HEAD, SOUTH), "Item", "Order")]
north = lambda extra=(): clean(rows(NORTH_HEAD, NORTH + list(extra)), "Product", "Order")
PRICE_ROWS, ALL_PRICES = rows(["Product", "Price"], PRICES), rows(["Product", "Price"], PRICES + [SILK])
N1, S1, SALES = north(), south(), append(north(), south())
SALES2 = append(north(NORTH_NEW), south())
NO_PRICE = merge(SALES, PRICE_ROWS, "Product", anti=True)
PAID, PAID2 = (paid(merge(x, ALL_PRICES, "Product"), "Packs", "Paid") for x in (SALES, SALES2))
MONTH_ROWS = unpivot(rows(["Shop", *MONTHS], MONTHLY), "Shop", ("Month", "Sales"))
MONTH_ROWS2 = unpivot(rows(["Shop", *MONTHS, "Apr"], [(*r, a) for r, a in zip(MONTHLY, APRIL)]), "Shop", ("Month", "Sales"))
STALL = [r for w in ("Week1", "Week2") for r in rows(WEEK_HEAD, WEEKS[w])]
STALL3 = STALL + rows(WEEK_HEAD, WEEKS["Week3"])
assert (len(N1), len(S1), len(SALES), total(SALES, "Packs")) == (8, 6, 14, 42) and len(append(N1, south("Item"))[0]) == 4 and len(SALES[0]) == 3
assert {r["Product"] for r in NO_PRICE} == {"Silk"} and len(NO_PRICE) == 2 and merge(SALES, ALL_PRICES, "Product", anti=True) == []

lake = clean(rows(LAKE_HEAD, LAKESIDE), "Film", "Booking")
town = lambda extra=(): clean(rows(TOWN_HEAD, OLD_TOWN + list(extra)), "Film", "Booking")
FILM_ROWS = rows(FILM_HEAD, FILMS + [BAKERY])
BOOKINGS, BOOKINGS2 = append(lake, town()), append(lake, town(NEW_BOOKINGS))
MISSING = merge(BOOKINGS, rows(FILM_HEAD, FILMS), "Film", anti=True)
TAKINGS, TAKINGS2 = (paid(merge(x, FILM_ROWS, "Film"), "Tickets", "Takings") for x in (BOOKINGS, BOOKINGS2))
TARGET_ROWS = unpivot(rows(["Cinema", *DAYS], TARGETS), "Cinema", ("Day", "Target"))
TARGET_ROWS2 = unpivot(rows(["Cinema", *DAYS, "Sun"], [(*r, s) for r, s in zip(TARGETS, SUNDAY)]), "Cinema", ("Day", "Target"))
COMEDY = total([r for r in TAKINGS if r["Kind"] == "Comedy"], "Takings")
KEPT = append(clean(rows(LAKE_HEAD, LAKESIDE), "Film", "Booking", unique=False), clean(rows(TOWN_HEAD, OLD_TOWN), "Film", "Booking", unique=False))
assert [len(lake), len(town()), len(BOOKINGS), total(BOOKINGS, "Tickets"), len(MISSING), total(TAKINGS, "Takings"), COMEDY] == [9, 8, 17, 69, 2, 524, 180], "as in the approved project"
assert [len(TARGET_ROWS), total(TARGET_ROWS, "Target"), len(BOOKINGS2), total(BOOKINGS2, "Tickets"), total(TAKINGS2, "Takings"), len(TARGET_ROWS2), total(TARGET_ROWS2, "Target")] == [6, 74, 20, 80, 606, 8, 96]
assert {r["Film"] for r in MISSING} == {"Midnight Bakery"} and (len(KEPT), total(KEPT, "Tickets")) == (20, 83)


# ---------- Helpers ----------
def term(w):
    return {"word": w, "say": T[w][0], "eg": T[w][1]}


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": 640, "height": 480}


def task(title, html, asks, hint, **kw):
    """A task with results from Excel. asks: (question, answer, fail message). A number or a text."""
    cells = [f"B{k}" for k in range(2, len(asks) + 2)]
    return {"type": "code", "title": title, "html": html, "sheet": typed([(a, "") for a, _, _ in asks], wide=164) | {"widths": {"A": 164, "B": 124}}, "hint": hint,
            "checks": [(num if isinstance(v, int) else word)(c, v, f"{c} has the right {'number' if isinstance(v, int) else 'answer'}", f"{c} has {{got}}. {f}") for c, (_, v, f) in zip(cells, asks)],
            "solution": [f"{c}: {v}" for c, (_, v, _) in zip(cells, asks)]} | kw


def by_hand(title, html, head, given, answer, hint, first, widths):
    """A small sheet on the page: the learner does one Power Query step by hand. given: the rows on the left; answer: the rows to type from column `first`."""
    L = "ABCDEF"
    want = {f"{L[first + c]}{r}": v for r, row in enumerate(answer, 2) for c, v in enumerate(row)}
    cells = {f"{L[c]}1": h for c, h in enumerate(head) if h} | {f"{L[c]}{r}": str(v) for r, row in enumerate(given, 2) for c, v in enumerate(row) if v is not None}
    return {"type": "code", "title": title, "html": html, "sheet": sheet(cells, len(head), max(len(given), len(answer)) + 1, widths=dict(zip(L, widths)), bold=[f"{L[c]}1" for c in range(len(head))], target=list(want)), "hint": hint,
            "checks": [(num if isinstance(v, int) else word)(k, v, f"{k} is right", f"{k} has {{got}}. {hint}") for k, v in want.items()], "solution": [f"{k}: {v}" for k, v in want.items()]}


NEED = "<p><strong>What you need:</strong> Excel on a computer. {} No Excel here? Read the lesson, do the quizzes and choose <strong>Skip this task</strong> in the help under each Excel task.</p>"
FILE = "Use your file <strong>BrambleStitch.xlsx</strong>."
BEYOND = "<p><span class=\"xl-beyond\">Beyond the exam</span> {}</p>"
MAC = "<strong>On a Mac</strong> (we have not tested this): {}"
START_BOX = {"path": "Data > From Table/Range", "mouse": "Click one cell in the list first. The button is in the group <strong>Get &amp; Transform Data</strong>.", "note": MAC.format("if you do not have this button, save the workbook, choose <strong>Data &gt; Get Data (Power Query)</strong> and import the list from the saved file.")}
LOAD_BOX = {"path": "Home > Close & Load", "mouse": "Click the top half of the button. The arrow under it has one more choice: <strong>Close &amp; Load To</strong>."}
FORMAT_BOX = {"path": "Transform > Format", "mouse": "Or right-click the column heading and choose <strong>Transform</strong>."}
DUP_BOX = {"path": "Home > Remove Rows", "mouse": "Or right-click the column heading and choose <strong>Remove Duplicates</strong>."}
CONN_BOX = {"path": "Home > Close & Load > Close & Load To", "mouse": "Choose <strong>Only Create Connection</strong> and click <strong>OK</strong>."}
APPEND_BOX = {"path": "Home > Append Queries > Append Queries as New", "mouse": "This is in the Power Query Editor. Click the arrow beside <strong>Append Queries</strong>."}
MERGE_BOX = {"path": "Home > Merge Queries > Merge Queries as New", "mouse": "This is in the Power Query Editor. Click the arrow beside <strong>Merge Queries</strong>."}
CUSTOM_BOX = {"path": "Add Column > Custom Column", "mouse": "Double-click a name under <strong>Available columns</strong> to put it in the formula."}
PIVOT_BOX = {"path": "Transform > Unpivot Columns > Unpivot Other Columns", "mouse": "Or right-click the heading of the column that stays, and choose <strong>Unpivot Other Columns</strong>."}
REFRESH_BOX = {"path": "Data > Refresh All", "win": "Ctrl + Alt + F5", "mouse": "For one query: right-click it in <strong>Queries &amp; Connections</strong> and choose <strong>Refresh</strong>."}
FOLDER_BOX = {"path": "Data > Get Data > From File > From Folder", "note": MAC.format("Microsoft does not list a folder as something that you can import, so read this part and do the quizzes.")}
STATUS = "The number of rows is at the bottom left of the editor."


def lesson1():
    jobs = [("The same list, every week", "Power Query"), ("One name is wrong", "By hand"), ("Join 12 files each month", "Power Query"), ("Add a note for a friend", "By hand")]
    return {
        "id": "what-power-query-does", "title": "What Power Query Does", "summary": "See how Excel can clean a list and remember the steps. Then make your first query and load it.",
        "steps": [
            {"type": "learn", "title": "Clean it once, not every week",
             "html": BEYOND.format("Power Query is not in the exam, but it saves a lot of time at work.") + "<p><strong>Bramble Stitch Yarn Shop</strong> gets a list of sales every week. The names have extra spaces, and some orders are there twice. Someone corrects the list by hand, and next week it starts again.</p><p>Excel can remember how to clean the list.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Power Query"), term("Query"), term("Source")], "image": img("query-makes-a-clean-copy", "Three parts from left to right: a messy list, a query with three steps, and a clean table. The messy list does not change"),
             "after": "<p>In Excel, the buttons are on the <strong>Data</strong> tab, in the group <strong>Get &amp; Transform Data</strong>.</p>", "remember": rem(1, 2)},
            q("You clean a list with Power Query. What happens to the original list?", ["It stays the same", "It is deleted", "It gets the clean names too", "It is locked"], "Power Query reads the source and makes a clean copy. The source does not change."),
            {"type": "code", "title": "Your turn: Power Query or by hand?", "html": "<p>Which jobs are good for Power Query? Choose from the list in column B.</p>",
             "sheet": sheet({"A1": "Job", "B1": "Your choice"} | {f"A{k}": t for k, (t, _) in enumerate(jobs, 2)}, 2, 5, widths={"A": 176, "B": 112}, bold=["A1", "B1"], target=[f"B{k}" for k in range(2, 6)], fmt={f"A{k}": {"wr": True} for k in range(2, 6)}, dv=[{"range": "B2:B5", "type": "list", "source": "Power Query, By hand"}]),
             "hint": "Do you do the job again and again, with the same steps? Then it is good for Power Query.",
             "checks": [word(f"B{k}", a, f"B{k} has the better choice", f"B{k} has {{got}}. {'You repeat this job.' if a == 'Power Query' else 'You do this job only once.'}") for k, (_, a) in enumerate(jobs, 2)], "solution": [f"B{k}: {a}" for k, (_, a) in enumerate(jobs, 2)]},
            {"type": "learn", "title": "Get the lesson files", "practice": 2, "html": NEED.format("We used the names of the buttons in Microsoft 365 for Windows.") + "<ul><li><strong>Windows:</strong> Excel 2016 or later has Power Query.</li><li><strong>Mac:</strong> you need Microsoft 365. Some ways to import data are missing.</li><li><strong>Excel for the web:</strong> everyone with Microsoft 365 can see and refresh queries. To make them, you need a Business or Enterprise plan.</li></ul><p>Download <strong>BrambleStitch.xlsx</strong>. You use it in lessons 1 to 6. You need the .zip file only in lesson 6. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</p>"},
            {"type": "learn", "title": "The editor", "html": "<p>Your steps happen in a window of its own.</p><!--term--><p>Try it with the clean price list:</p><ol><li>Go to the sheet <strong>Price list</strong> and click one cell in the list.</li><li>Click <strong>Data > From Table/Range</strong>. The editor opens.</li><li>On the right, under <strong>Query Settings</strong>, change the name <strong>PriceList</strong> to <strong>Prices</strong> and press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("Power Query Editor")], "image": img("power-query-editor", "The Power Query Editor in parts: the ribbon at the top, the queries on the left, the data in the middle, and the name and the steps on the right"), "excel": START_BOX,
             "after": "<p>While the editor is open, you cannot work on the sheets. If Excel does not react, look for the editor behind it.</p>", "cheat": [{"code": "Data > From Table/Range", "say": "Open a list in the editor"}], "remember": rem(3)},
            {"type": "learn", "title": "Send it back to Excel", "html": "<!--term--><ol><li>In the editor, click <strong>Home > Close & Load</strong>.</li><li>Excel makes a new sheet with a green table.</li><li>On the right, the pane <strong>Queries & Connections</strong> shows your query.</li></ol>", "terms": [term("Load")], "excel": LOAD_BOX,
             "after": "<p>No pane? Click <strong>Data > Queries & Connections</strong>. To open the editor again, double-click the query in the pane.</p>", "cheat": [{"code": "Home > Close & Load", "say": "Close the editor and put the data on a sheet"}], "remember": rem(4)},
            task("In Excel: your first query", "<p>Look at the query <strong>Prices</strong> in the pane. How many rows did it load? Then click a cell in the new table and open the tab <strong>Table Design</strong>. What is the name of the table?</p>",
                 [("Rows loaded", len(PRICES), "The pane shows the number under the name of the query."), ("Name of the new table", "Prices", "Open the editor, give the query the name Prices and load it again.")], "The name of the table is on the left of the Table Design tab."),
            q("A price is wrong in the green table that Power Query made. Where do you correct it?", ["In the source list, and then refresh", "In the green table", "In the name of the query", "In the status bar"], "The green table is only a copy. The next refresh writes over it."),
            {"type": "fill", "ask": "Complete the sentences.", "code": ["Data comes from the [[source]].", "A saved set of steps is a [[query]].", "You clean the data in the [[editor]].", "Close & Load puts it on a [[sheet]]."], "extra": ["macro", "chart"], "explain": "The data goes from the source, through the query, to a sheet."},
        ]}


def lesson2():
    dirty = [("  blue wool",), ("RED WOOL",), ("cotton ",)]
    return {
        "id": "clean-with-saved-steps", "title": "Clean with Saved Steps", "summary": "Take out empty rows, extra spaces and repeated orders. Excel saves every step for next time. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Every click is a step", "html": BEYOND.format(FILE) + NEED.format("") + "<p>The sheet <strong>North list</strong> has the sales of the north shop. It has an empty row, extra spaces, wrong capital letters and repeated orders.</p><!--term-->",
             "terms": [term("Applied Steps")], "image": img("applied-steps-list", "The list Applied Steps with five steps, from Source to Removed Duplicates. The last one has an X beside it"),
             "after": "<p>Click an old step to see how the data looked then. Click the last step to go on.</p>", "remember": rem(5, 6)},
            {"type": "learn", "title": "What is in the column?", "html": "<!--term--><p>The small icon beside each heading shows the type:</p><ul><li><strong>ABC</strong> is text.</li><li><strong>123</strong> is a whole number.</li><li>A small calendar is a date.</li></ul><p>Power Query often chooses the types by itself. Then you see the step <strong>Changed Type</strong>.</p>", "terms": [term("Data type")],
             "after": "<p>Is a type wrong? Click the icon and choose another type.</p>"},
            q("The column Packs has the icon ABC. Why is this a problem?", ["Power Query sees text, so it cannot add up the numbers", "The numbers are too big", "The column has three letters", "The numbers are deleted"], "ABC means text. Click the icon and choose Whole Number."),
            {"type": "learn", "title": "Fix the names", "html": "<p>To Power Query, these are three different products: <strong>Cotton</strong>, <strong>cotton</strong> and <strong>Cotton</strong> with a space after it.</p><!--term--><!--term-->", "terms": [term("Trim"), term("Capitalize Each Word")],
             "image": img("trim-and-capitals", "Three names before and after. Trim takes away the spaces, and Capitalize Each Word fixes the letters: Blue Wool, Red Wool, Cotton"), "excel": FORMAT_BOX, "after": "<p>Be careful with small words: Capitalize Each Word also changes <strong>of</strong> to <strong>Of</strong>.</p>",
             "cheat": [{"code": "Transform > Format > Trim", "say": "Take away spaces at the start and the end"}, {"code": "Transform > Format > Capitalize Each Word", "say": "Fix the capital letters"}], "remember": rem(7)},
            by_hand("You are Power Query", "<p>Column A has three names from the list. Two of them have extra spaces. Do <strong>Trim</strong> and <strong>Capitalize Each Word</strong> yourself: type the clean names in column B.</p>", ["Before", "After"], dirty, [("Blue Wool",), ("Red Wool",), ("Cotton",)], "Start every word with a capital letter and make the other letters small. Do not type extra spaces.", 1, (144, 128)),
            {"type": "learn", "title": "Keep each order once", "html": "<!--term--><p>Look at order <strong>N03</strong>. It is in the list twice: once with <strong>Cotton</strong> and once with <strong>cotton</strong>. If you compare whole rows before you clean, Power Query thinks that they are different.</p>", "terms": [term("Remove Duplicates")], "excel": DUP_BOX,
             "after": "<p>Select <strong>Order</strong>, not <strong>Product</strong>. If you select Product, you keep only one sale of each product.</p>", "cheat": [{"code": "Home > Remove Rows > Remove Duplicates", "say": "Keep one row for each value"}, {"code": "Home > Remove Rows > Remove Blank Rows", "say": "Take out empty rows"}], "remember": rem(8, 9)},
            {"type": "learn", "title": "Do it in Excel", "html": "<ol><li>On the sheet <strong>North list</strong>, click a cell in the list. Click <strong>Data > From Table/Range</strong>.</li><li>Change the name of the query to <strong>North</strong>.</li><li>Click <strong>Home > Remove Rows > Remove Blank Rows</strong>.</li><li>Click the heading <strong>Product</strong>. Click <strong>Transform > Format > Trim</strong>.</li><li>Click <strong>Transform > Format > Capitalize Each Word</strong>.</li><li>Click the heading <strong>Order</strong>. Click <strong>Home > Remove Rows > Remove Duplicates</strong>.</li></ol><p>Look at the number of rows at the bottom left. Then click <strong>Home > Close & Load</strong>.</p>",
             "after": "<p>Look at the sheet <strong>North list</strong> again. It is still messy, and that is right.</p>"},
            task("In Excel: check the north shop", "<p>How many rows does the query <strong>North</strong> have now? Click the letter above the column <strong>Packs</strong> in the new table. What is the <strong>Sum</strong> at the bottom of the Excel window? The bar also shows <strong>Count</strong>. It includes the heading, so it is 1 more than the number of rows.</p>",
                 [("Rows in North", len(N1), "You see 10 or 11? Then a step is missing. Look at Applied Steps."), ("Sum of Packs", total(N1, "Packs"), "Some orders are still there twice, or you selected Product for Remove Duplicates.")], f"The list has {len([r for r in NORTH if r])} rows of data and 1 empty row. Two orders are there twice."),
            q("You made a mistake in the last step. What do you do in the editor?", ["Click the X next to the step", "Press Ctrl+Z", "Close Excel", "Type over the cell"], "Each step has an X. When you click it, the step is gone."),
            {"type": "learn", "title": "Look behind a step", "html": "<p>Every step is one line of code in a language called <strong>M</strong>. You see it in the formula bar of the editor. This line removes the duplicates:</p><p><code>= Table.Distinct(#\"Capitalized Each Word\", {\"Order\"})</code></p><p>It says: take the table from the step before, and keep each <strong>Order</strong> once. You do not have to write M. The buttons do it for you.</p>",
             "after": "<p>No formula bar in the editor? Click <strong>View</strong> and tick <strong>Formula Bar</strong>.</p>"},
            {"type": "fill", "ask": "Put the right words in the gaps.", "code": ["1. Remove Blank [[Rows]]", "2. [[Trim]]: no extra spaces", "3. Capitalize Each [[Word]]", "4. Remove [[Duplicates]] from Order"], "extra": ["Merge", "Sheets"], "explain": "First clean the names, and then remove what is there twice."},
        ]}


def lesson3():
    return {
        "id": "append-lists", "title": "Append Lists", "summary": "Put two lists under each other, even when the columns are in another order. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Two shops, one list", "html": BEYOND.format(FILE) + NEED.format("You need the query <strong>North</strong> from lesson 2.") + "<p>Bramble Stitch also has a shop in the south. The manager wants all the sales in one list.</p><!--term--><!--term-->",
             "terms": [term("Append"), term("Append Queries as New")], "image": img("append-puts-rows-under", "The list North has two rows and the list South has two rows. After Append, one list has all four rows"), "remember": rem(10, 13)},
            {"type": "learn", "title": "The heading decides", "html": "<p>The two lists do not look the same. In the south list, <strong>Packs</strong> comes before the product. That is no problem for Append.</p><p>But there is a second difference. The north list says <strong>Product</strong>, and the south list says <strong>Item</strong>. Append makes two columns, with empty places in both.</p><!--term-->",
             "terms": [term("null")], "image": img("append-other-heading", "North has the heading Product and South has the heading Item. After Append there are two columns, and each has null where the other list has names"), "remember": rem(11, 12)},
            q("List 1 has the headings Name, Town. List 2 has the headings Town, Name. What do you get with Append?", ["Two columns, with everything in the right place", "Four columns", "The names of list 2 under Town", "An error message"], "The headings are the same words, so the order does not matter."),
            q("List 1 has the headings Name, Town. List 2 has the headings Name, City. How many columns do you get?", ["3", "2", "4", "1"], "Name matches. Town and City are different words, so each gets its own column with null in the empty places."),
            {"type": "learn", "title": "A query without a sheet", "html": "<p>You do not need the clean south list on a sheet. You only need it for the next step.</p><!--term--><ol><li>Go to the sheet <strong>South list</strong> and click <strong>Data > From Table/Range</strong>. Name: <strong>South</strong>.</li><li>Clean it as in lesson 2: <strong>Trim</strong> and <strong>Capitalize Each Word</strong> for <strong>Item</strong>, and <strong>Remove Duplicates</strong> for <strong>Order</strong>. There is no empty row here.</li><li>Click the <strong>arrow</strong> under <strong>Close & Load</strong> and choose <strong>Close & Load To</strong>.</li><li>Choose <strong>Only Create Connection</strong> and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Connection only")], "excel": CONN_BOX, "after": "<p>The query is in the pane <strong>Queries & Connections</strong>, and there is no new sheet.</p>"},
            {"type": "learn", "title": "Append in Excel", "html": "<ol><li>Double-click the query <strong>North</strong> in the pane. The editor opens.</li><li>Click <strong>Home > Append Queries > Append Queries as New</strong>.</li><li>The first table is <strong>North</strong>. Choose <strong>South</strong> as the second table and click <strong>OK</strong>.</li><li>Change the name of the new query to <strong>AllSales</strong>.</li></ol><p>Look at the columns. Do you see <strong>null</strong>? Do not close the editor yet.</p>", "excel": APPEND_BOX,
             "cheat": [{"code": "Append Queries as New", "say": "Put two lists under each other in a new query"}]},
            task("In Excel: something is wrong", "<p>How many columns does <strong>AllSales</strong> have now? What is the heading of the column that should not be there?</p>",
                 [("Columns in AllSales", len(append(N1, south("Item"))[0]), "Count the headings in the editor. Do not count the row numbers."), ("Heading that should not be there", "Item", "It is the heading that only the south list has.")], "The number of columns is at the bottom left of the editor."),
            {"type": "learn", "title": "Correct the heading", "html": "<p>Correct the problem where it starts: in the query <strong>South</strong>.</p><ol><li>On the left side of the editor, click <strong>South</strong>. If you do not see the queries, click the small arrow <strong>></strong> on the left.</li><li>Double-click the heading <strong>Item</strong>, type <strong>Product</strong> and press <kbd>Enter</kbd>.</li><li>Click <strong>AllSales</strong> again. The extra column is gone.</li><li>Click <strong>Home > Close & Load</strong>.</li></ol>"},
            task("In Excel: check the full list", "<p>How many rows does <strong>AllSales</strong> have? What is the sum of <strong>Packs</strong> in the new table?</p>",
                 [("Rows in AllSales", len(SALES), f"North has {len(N1)} rows and South has {len(S1)}. Is a repeated order still there?"), ("Sum of Packs", total(SALES, "Packs"), "Check that both queries are clean, and that the headings are the same.")], f"North has {len(N1)} rows. South must have {len(S1)}. Add them."),
            q("You have a list for January and a list for February with the same headings. You want one long list. What do you need?", ["Append", "Merge", "Trim", "Remove Duplicates"], "One list goes under the other, so you add rows. That is Append."),
        ]}


def lesson4():
    small = [("Cotton", 2), ("Silk", 1), ("Buttons", 3)]
    small_p = {"Cotton": 4, "Silk": 9, "Buttons": 2}
    return {
        "id": "merge-lists", "title": "Merge Lists", "summary": "Bring the price from another list, find the sales with no price, and work out what people paid. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Look it up, without a formula", "html": BEYOND.format(FILE) + NEED.format("You need the queries <strong>AllSales</strong> and <strong>Prices</strong>.") + "<p>AllSales says what people bought, and Prices says what it costs. You could use <strong>XLOOKUP</strong>. Power Query can do the same job for a whole list.</p><!--term--><!--term-->",
             "terms": [term("Merge"), term("Matching column")], "image": img("merge-adds-a-column", "The list Sales has Product and Packs. The list Prices has Product and Price. After Merge, Sales has the column Price too"), "remember": rem(14)},
            by_hand("You are Power Query", "<p>Columns E and F hold a price list. Do the merge yourself: type the price of each product in <strong>column C</strong>.</p>", ["Product", "Packs", "Price", "", "Product", "Price"], [(p, n, None, None, pp, small_p[pp]) for (p, n), pp in zip(small, ("Buttons", "Cotton", "Silk"))], [(small_p[p],) for p, _ in small], "Find the same product in column E, and take the price beside it.", 2, (70, 58, 54, 10, 70, 54)),
            {"type": "learn", "title": "What if there is no match?", "html": "<p>A new product may not be in the price list yet. You choose what happens to its row.</p><!--term--><!--term--><!--term--><p>There are more join kinds, but these two are the ones that you need most.</p>", "terms": [term("Join kind"), term("Left Outer"), term("Left Anti")],
             "image": img("left-outer-or-left-anti", "Three sales: Cotton, Silk and Buttons. Silk has no price. Left Outer keeps all three rows, with null for Silk. Left Anti keeps only Silk"), "remember": rem(15, 16)},
            q("Ten sales are in the first list. Two of them have a product that is not in the price list. How many rows do you get with Left Outer?", ["10", "8", "2", "12"], "Left Outer keeps every row of the first list. The two rows without a match get null as the price."),
            {"type": "learn", "title": "First, find the problems", "html": "<ol><li>Double-click <strong>AllSales</strong> in the pane, so that the editor opens.</li><li>Click <strong>Home > Merge Queries > Merge Queries as New</strong>.</li><li><strong>AllSales</strong> is the first table. Click its heading <strong>Product</strong>.</li><li>Choose <strong>Prices</strong> as the second table. Click its heading <strong>Product</strong>.</li><li>In <strong>Join Kind</strong>, choose <strong>Left Anti</strong>. Read the message at the bottom. Click <strong>OK</strong>.</li><li>Change the name of the new query to <strong>NoPrice</strong>.</li></ol>", "excel": MERGE_BOX,
             "after": "<p>The last column says <strong>Table</strong> in every row. You do not need it here.</p>", "cheat": [{"code": "Left Anti", "say": "Show the rows with no match"}, {"code": "Left Outer", "say": "Keep all rows and add the matches"}]},
            task("In Excel: which product has no price?", "<p>Look at the query <strong>NoPrice</strong>.</p>", [("Product with no price", "Silk", "Choose Left Anti, and click the heading Product in both tables."), ("Rows in NoPrice", len(NO_PRICE), "Do you see many products? Then the names are not clean. Look at North and South again.")], "Only one product is missing in the price list, but people bought it more than once."),
            {"type": "learn", "title": "Add the price and look again", "html": f"<ol><li>Click <strong>Home > Close & Load</strong>.</li><li>Go to the sheet <strong>Price list</strong>. Under the last product, type <strong>{SILK[0]}</strong> and the price <strong>{SILK[1]}</strong>. The table grows by itself.</li><li>Click <strong>Data > Refresh All</strong>.</li></ol><p>Look at the query <strong>NoPrice</strong> in the pane. It has 0 rows now: every sale has a price.</p>", "remember": rem(17)},
            q("The price list has Cotton twice by mistake. AllSales has 3 sales of Cotton. How many Cotton rows do you get after a Left Outer merge?", ["6", "3", "1", "4"], "Each sale matches two rows, so it comes twice: 3 * 2 = 6. Remove the duplicates in the price list first."),
            {"type": "learn", "title": "Bring the price", "html": "<!--term--><ol><li>Double-click <strong>AllSales</strong>. Choose <strong>Merge Queries as New</strong> again, with the same two tables and headings.</li><li>This time, choose <strong>Left Outer</strong>. The message must say that all the rows match. Click <strong>OK</strong>.</li><li>Change the name of the query to <strong>SalesPaid</strong>.</li><li>Click the two arrows in the heading <strong>Prices</strong>. Tick only <strong>Price</strong>. Take away the tick from <strong>Use original column name as prefix</strong>. Click <strong>OK</strong>.</li></ol>", "terms": [term("Expand button")],
             "after": "<p>If you keep the prefix, the heading is <strong>Prices.Price</strong>.</p>"},
            {"type": "learn", "title": "Work out a new column", "html": "<!--term--><ol><li>Click <strong>Add Column > Custom Column</strong>.</li><li>Name of the new column: <strong>Paid</strong>.</li><li>Formula: <code>= [Packs] * [Price]</code>. The box already has the first <strong>=</strong>.</li><li>Click <strong>OK</strong>. Click the icon beside <strong>Paid</strong> and choose <strong>Whole Number</strong>.</li><li>Click <strong>Home > Close & Load</strong>.</li></ol>", "terms": [term("Custom Column")], "excel": CUSTOM_BOX, "cheat": [{"code": "= [Packs] * [Price]", "say": "A formula for a Custom Column"}]},
            task("In Excel: what did people pay?", "<p>Go to the table <strong>SalesPaid</strong>. How many rows does it have? What is the sum of <strong>Paid</strong>?</p>", [("Rows in SalesPaid", len(PAID), "Left Outer keeps every sale. If you see 2, you chose Left Anti."), ("Sum of Paid", total(PAID, "Paid"), f"Is Silk in the price list with the price {SILK[1]}? The formula is [Packs] * [Price].")], "The number of rows must be the same as in AllSales."),
        ]}


def lesson5():
    ans = [(r["Shop"], r["Month"], r["Sales"]) for r in unpivot(rows(["Shop", "Jan", "Feb"], [r[:3] for r in MONTHLY[:2]]), "Shop", ("Month", "Sales"))]
    return {
        "id": "unpivot-a-table", "title": "Unpivot a Table", "summary": "Turn a table with months across the top into a list that filters and pivot tables can use. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Good for people, bad for tools", "html": BEYOND.format(FILE) + NEED.format("") + "<p>The sheet <strong>Monthly sales</strong> has the sales of three shops. It is easy to read, but try to make a pivot table from it: Jan, Feb and Mar are three different fields.</p><!--term--><!--term-->",
             "terms": [term("Crosstab"), term("Unpivot")], "image": img("unpivot-turns-columns-into-rows", "A table with North and South down the side and Jan and Feb across the top. After Unpivot, there is a list with four rows: Shop, Month, Sales"), "remember": rem(18)},
            by_hand("You are Power Query", "<p>Columns A to C hold a crosstab. Unpivot it by hand: write one row for each number in columns D, E and F. Do all of North first.</p>", ["Shop", "Jan", "Feb", "Shop", "Month", "Sales"], [r[:3] for r in MONTHLY[:2]], ans, "Each number gets its own row: the shop, the month from the top, and the number.", 3, (54, 40, 40, 54, 62, 56)),
            q("A crosstab has 4 shops down the side and 12 months across the top. Every cell has a number. How many rows do you get after Unpivot?", ["48", "16", "12", "4"], "One row for each number: 4 * 12 = 48."),
            {"type": "learn", "title": "Two new columns", "html": "<p>Power Query makes two new columns and gives them general names.</p><!--term--><!--term-->", "terms": [term("Attribute"), term("Value")], "after": "<p>Double-click a heading to change its name. An empty cell in the crosstab does not get a row.</p>", "remember": rem(20)},
            {"type": "learn", "title": "Think about next month", "html": "<p>In April, somebody adds a column to the table. Will your query see it?</p><!--term--><p>You say what <strong>stays</strong>, not what turns into rows. All new months are then in the group of other columns.</p>", "terms": [term("Unpivot Other Columns")],
             "image": img("unpivot-other-columns", "The column Shop is selected and stays. Jan, Feb, Mar and the new column Apr all turn into rows"), "excel": PIVOT_BOX, "cheat": [{"code": "Transform > Unpivot Columns > Unpivot Other Columns", "say": "Turn all the other columns into rows"}], "remember": rem(19)},
            {"type": "learn", "title": "Do it in Excel", "html": "<ol><li>On the sheet <strong>Monthly sales</strong>, click a cell in the table. Click <strong>Data > From Table/Range</strong>. Name: <strong>MonthRows</strong>.</li><li>Click the heading <strong>Shop</strong>.</li><li>Click <strong>Transform</strong>, then the arrow beside <strong>Unpivot Columns</strong>, then <strong>Unpivot Other Columns</strong>.</li><li>Change <strong>Attribute</strong> to <strong>Month</strong> and <strong>Value</strong> to <strong>Sales</strong>.</li><li>Click <strong>Home > Close & Load</strong>.</li></ol>"},
            task("In Excel: check the new list", "<p>How many rows does <strong>MonthRows</strong> have? What is the sum of <strong>Sales</strong>?</p>", [("Rows in MonthRows", len(MONTH_ROWS), "There are 3 shops and 3 months."), ("Sum of Sales", total(MONTH_ROWS, "Sales"), "Did you select only the column Shop before you unpivoted?")], "Each number in the crosstab gets one row."),
            task("In Excel: April is here", f"<p>Go to the sheet <strong>Monthly sales</strong>. In the first cell to the right of <strong>Mar</strong>, type <strong>Apr</strong>. Under it, type <strong>{APRIL[0]}</strong>, <strong>{APRIL[1]}</strong> and <strong>{APRIL[2]}</strong>.</p><p>Click <strong>Data > Refresh All</strong> and look at <strong>MonthRows</strong> again.</p>", [("Rows in MonthRows", len(MONTH_ROWS2), "Do you still have 9? Click Data > Refresh All. Apr must be part of the table."), ("Sum of Sales", total(MONTH_ROWS2, "Sales"), "Check the three numbers for April.")], "The table grows when you type right beside it. Use the option Unpivot Other Columns."),
            q("You have a crosstab with Year and Town on the left and four seasons across the top. Which columns do you select before you click Unpivot Other Columns?", ["Year and Town", "The four seasons", "Only Year", "All six columns"], "Select what must stay. Hold Ctrl to select two headings."),
            {"type": "fill", "ask": "Complete the sentences.", "code": ["Old headings go to [[Attribute]].", "The numbers go to [[Value]].", "Select the column that [[stays]].", "Then: Unpivot [[Other]] Columns."], "extra": ["null", "Append"], "explain": "Give the two new columns better names, such as Month and Sales."},
        ]}


def lesson6():
    w = lambda name: total(rows(WEEK_HEAD, WEEKS[name]), "Packs")
    return {
        "id": "refresh-with-new-data", "title": "Refresh with New Data", "summary": "Add new sales and let Excel do all the steps again. Then join all the files in a folder. You need Excel for this lesson.",
        "steps": [
            {"type": "learn", "title": "Now you win back your time", "html": BEYOND.format(FILE) + NEED.format("You need the queries from lessons 1 to 4.") + "<p>You made the steps once. When new data comes, Excel does them again.</p><!--term-->", "terms": [term("Refresh")],
             "image": img("refresh-runs-the-steps", "New rows go into the messy list. Refresh runs all the steps again, and the clean table gets the new rows"), "excel": REFRESH_BOX, "cheat": [{"code": "Data > Refresh All", "say": "Run every query in the workbook again"}], "remember": rem(21)},
            task("In Excel: two new orders", "<p>Two orders came in. On the sheet <strong>North list</strong>, type them under the last row. Type them exactly as they are here, with small letters:</p><ul>" + "".join(f"<li>{o} &middot; {p.strip()} &middot; {n}</li>" for o, p, n in NORTH_NEW).replace("Red Wool", "red wool") + "</ul><p>Click <strong>Data > Refresh All</strong>. Look at the table <strong>SalesPaid</strong>.</p>", [("Rows in SalesPaid", len(PAID2), "Do you still have 14? Type the orders right under the table North list, and refresh again."), ("Sum of Paid", total(PAID2, "Paid"), "Check the two orders: cotton 3 and red wool 2.")], "You do not correct the names. The query does it."),
            q("You typed a new sale in the source list. The green table looks the same. Why?", ["You did not refresh yet", "Power Query is broken", "The sheet is protected", "The new sale is too small"], "The query runs again only when you refresh it."),
            {"type": "learn", "title": "When a query stops", "html": "<p>A query remembers the names of the columns. Imagine that a new colleague changes the heading <strong>Packs</strong> to <strong>Number</strong>. The query looks for Packs, and it is not there.</p><ul><li>The easy way: give the column its old name back.</li><li>If the new name must stay: open the editor, look for the step with the yellow message, and correct the name there.</li></ul>", "remember": rem(24)},
            {"type": "learn", "title": "A folder full of files", "html": "<p>Bramble Stitch also has a market stall. Every week, the stall sends one small <strong>.csv</strong> file. You do not have to append them one by one.</p><!--term--><!--term--><!--term-->", "terms": [term("From Folder"), term("Combine Files"), term("Sample File")],
             "image": img("one-list-from-a-folder", "A folder with the files Week1.csv and Week2.csv. An arrow goes to one list with the rows of both files"), "excel": FOLDER_BOX, "remember": rem(22, 23)},
            {"type": "learn", "title": "Do it in Excel", "practice": 2, "html": "<ol><li>Download <strong>BrambleWeeks.zip</strong>. Right-click it and choose <strong>Extract All</strong>. You get two folders: <strong>Weeks</strong> and <strong>Next week</strong>.</li><li>In Excel, click <strong>Data > Get Data > From File > From Folder</strong>. Choose the folder <strong>Weeks</strong> and click <strong>Open</strong>.</li><li>Excel shows two files. Click <strong>Combine</strong>, then <strong>Combine & Transform Data</strong>.</li><li>Keep <strong>First file</strong> as the sample file. Click <strong>OK</strong>.</li><li>In the editor, change the name of the query to <strong>Stall</strong>. Click <strong>Home > Close & Load</strong>.</li></ol>",
             "after": "<p>Excel adds a column with the name of the file, so you know where each row comes from. You also see some helper queries. Do not delete them.</p>", "cheat": [{"code": "Data > Get Data > From File > From Folder", "say": "Join all the files in a folder"}]},
            task("In Excel: two weeks in one list", "<p>How many rows does <strong>Stall</strong> have? What is the sum of <strong>Packs</strong>? The bar also shows <strong>Count</strong>. It includes the heading, so it is 1 more than the number of rows.</p>", [("Rows in Stall", len(STALL), f"Do you see {len(STALL3)}? Then you chose the folder above Weeks, and Excel read week 3 too."), ("Sum of Packs", total(STALL, "Packs"), f"Week 1 has {w('Week1')} packs and week 2 has {w('Week2')}.")], "Week 1 has 4 rows and week 2 has 5."),
            task("In Excel: week 3 comes in", "<p>Move the file <strong>Week3.csv</strong> from the folder <strong>Next week</strong> to the folder <strong>Weeks</strong>. Then click <strong>Data > Refresh All</strong>.</p>", [("Rows in Stall", len(STALL3), "Is Week3.csv in the folder Weeks? Refresh again."), ("Sum of Packs", total(STALL3, "Packs"), "Each file must be in the folder only once.")], "You do not change the query. You only add a file and refresh."),
            {"type": "learn", "title": "The folder moved", "html": "<p>The query remembers the place of the folder. If you move the folder or change its name, the query cannot find it.</p><!--term--><ol><li>Click <strong>Data > Get Data > Data Source Settings</strong>.</li><li>Choose the old place and click <strong>Change Source</strong>.</li><li>Choose the new place, close the box and refresh.</li></ol>", "terms": [term("Data Source Settings")]},
            q("Somebody saves a holiday photo in the folder that your query reads. What is the best thing to do?", ["Move the photo to another folder", "Rename the photo to Week4.csv", "Delete the query", "Refresh two times"], "Power Query tries to read every file. Keep only the files that you want to join."),
        ]}


STORY = "<p><strong>Velvet Curtain</strong> has two cinemas, <strong>Lakeside</strong> and <strong>Old Town</strong>. Every week they send lists of bookings that are not clean. Make queries that clean the lists, join them and work out the takings.</p>"


def project():
    k = len(BOOKINGS)
    return {
        "id": "velvet-curtain-cinemas", "title": "Quiz and Project: Velvet Curtain Cinemas", "summary": "Check the whole section with a quiz, then clean, join and refresh the bookings of two cinemas in real Excel.",
        "steps": [
            {"type": "learn", "title": "Section 11 in a nutshell", "html": BEYOND.format("Power Query remembers how you clean and join data.") + "<ul><li>A <strong>query</strong> reads a <strong>source</strong> and makes a clean copy.</li><li><strong>Append</strong> puts lists under each other. <strong>Merge</strong> brings columns from another list.</li><li><strong>Unpivot Other Columns</strong> turns a crosstab into a list.</li><li><strong>Refresh</strong> runs all the steps again.</li></ul>", "remember": rem(25, 26, 27)},
            q("You want to add the phone number of each customer from a second list. What do you use?", ["Merge", "Append", "Unpivot", "Trim"], "The phone number is a new column. Merge matches the customers and brings it."),
            q("Two lists have 30 and 45 rows. All the headings are the same. How many rows do you have after Append?", ["75", "45", "30", "15"], "The rows go under each other: 30 + 45 = 75."),
            q("Which rows does Left Anti keep?", ["The rows of the first list with no match", "All the rows of the first list", "Only the rows that match", "The rows of the second list"], "Left Anti finds what is missing, such as a sale with no price."),
            q("\"RED WOOL\" and \"Red Wool\" are both in one column. You remove duplicates from this column without any other step. What happens?", ["Both stay", "Only Red Wool stays", "Only RED WOOL stays", "Both are deleted"], "Capital letters matter. Use Capitalize Each Word first."),
            {"type": "learn", "title": "Project files", "practice": True, "html": STORY + NEED.format("The project does not need a folder of files.") + "<p>The workbook has the sheets <strong>Lakeside</strong>, <strong>Old Town</strong>, <strong>Films</strong>, <strong>Targets</strong> and <strong>New bookings</strong>. Look at the code and the model answer only when you finish.</p>"},
            task("Project, part 1: clean Lakeside", "<p>Make a query with the name <strong>LakesideClean</strong> from the list on the sheet <strong>Lakeside</strong>.</p><ol><li>Remove the blank rows.</li><li>In <strong>Film</strong>, take away the extra spaces and fix the capital letters.</li><li>Keep each <strong>Booking</strong> once.</li></ol><p>Load it as a connection only.</p>", [("Rows in LakesideClean", len(lake), "The list has 11 rows of data, and two bookings are there twice.")], STATUS + " Select Booking before you remove duplicates.", excel=CONN_BOX),
            task("Project, part 2: clean Old Town", "<p>Do the same with the sheet <strong>Old Town</strong>. Name: <strong>OldTownClean</strong>. The columns are in another order.</p>", [("Rows in OldTownClean", len(town()), "The list has 9 rows of data, and one booking is there twice.")], "Use the same steps as in part 1. The order of the columns is no problem."),
            task("Project, part 3: one list", "<p>Append the two queries as a <strong>new</strong> query with the name <strong>AllBookings</strong>. Load it to a sheet.</p>", [("Rows in AllBookings", k, f"{len(lake)} + {len(town())} rows. If you have {len(KEPT)}, the repeated bookings are still there."), ("Sum of Tickets", total(BOOKINGS, "Tickets"), f"If you have {total(KEPT, 'Tickets')}, some bookings are counted twice.")], "Home > Append Queries > Append Queries as New."),
            task("Project, part 4: a film with no price", "<p>Make a query <strong>Films</strong> from the sheet <strong>Films</strong>, as a connection only. Then find the film in AllBookings that is not in the list of films. Name of the new query: <strong>NoPrice</strong>.</p>", [("Film with no price", "Midnight Bakery", "Merge as new with Left Anti, and match the column Film."), ("Rows in NoPrice", len(MISSING), "Do you see many films? Then the names are not clean yet.")], "Use Merge Queries as New with Left Anti."),
            task("Project, part 5: bring the prices", f"<p>On the sheet <strong>Films</strong>, add <strong>{BAKERY[0]}</strong>, <strong>{BAKERY[1]}</strong>, <strong>{BAKERY[2]}</strong> under the last film. Click <strong>Data > Refresh All</strong>.</p><p>Now merge AllBookings and Films as a <strong>new</strong> query with <strong>Left Outer</strong>. Read the message at the bottom of the Merge box before you click OK. Then bring <strong>Kind</strong> and <strong>Price</strong>, and call the query <strong>Takings</strong>.</p>", [("Rows of AllBookings that match", k, "Did you add the film and refresh? Are the names clean?")], "Close the editor before you type on the sheet. The message says how many rows match."),
            task("Project, part 6: work out the takings", "<p>In the query <strong>Takings</strong>, add a custom column with the name <strong>Takings</strong>: the tickets times the price. Make it a whole number and load the table to a sheet.</p><p>What is the sum of the new column? Then use the filter arrow of <strong>Kind</strong> and show only <strong>Comedy</strong>. What is the sum now?</p>", [("Sum of Takings", total(TAKINGS, "Takings"), "The formula is [Tickets] * [Price]. Is the price of Midnight Bakery 10?"), ("Only Comedy", COMEDY, "Show only Comedy with the filter arrow. Then click the letter above the column.")], "Click the letter above the column. The sum is at the bottom of the Excel window.", excel=CUSTOM_BOX),
            task("Project, part 7: turn the targets around", "<p>The sheet <strong>Targets</strong> is a crosstab. Make a query <strong>TargetRows</strong> with the columns <strong>Cinema</strong>, <strong>Day</strong> and <strong>Target</strong>, and load it to a sheet.</p>", [("Rows in TargetRows", len(TARGET_ROWS), "There are 2 cinemas and 3 days."), ("Sum of Target", total(TARGET_ROWS, "Target"), "Select only Cinema, then Unpivot Other Columns.")], "Select Cinema and choose Unpivot Other Columns. Then change the two headings."),
            task("Project, part 8: new bookings", "<p>Copy the four bookings from the sheet <strong>New bookings</strong>, without the headings. Paste them right under the list on the sheet <strong>Old Town</strong>. Click <strong>Data > Refresh All</strong>.</p>", [("Rows in Takings", len(TAKINGS2), "One of the four bookings is in the list already, so you get only three new rows."), ("Sum of Tickets", total(BOOKINGS2, "Tickets"), "Did you paste the four rows only once?"), ("Sum of Takings", total(TAKINGS2, "Takings"), "Take away the filter for Comedy first.")], "Did you filter by Comedy in part 6? Show all the rows again before you read the sums.", excel=REFRESH_BOX),
            task("Project, part 9: open on Sunday", f"<p>The cinemas now open on Sunday too. On the sheet <strong>Targets</strong>, type <strong>Sun</strong> beside <strong>Sat</strong>. Type <strong>{SUNDAY[0]}</strong> for Lakeside and <strong>{SUNDAY[1]}</strong> for Old Town. Refresh.</p>", [("Rows in TargetRows", len(TARGET_ROWS2), "Do you still have 6? Use Unpivot Other Columns, and check that Sun is part of the table."), ("Sum of Target", total(TARGET_ROWS2, "Target"), "Check the two numbers for Sunday.")], "You do not change the query. Only the source changes."),
        ]}


def main():
    data = {"lessons": [lesson1(), lesson2(), lesson3(), lesson4(), lesson5(), lesson6(), project()]}
    balance(data["lessons"])
    steps = [(les["id"], st) for les in data["lessons"] for st in les["steps"]]
    used = [(t["word"], t["say"]) for _, st in steps for t in st.get("terms", [])]
    said = [r for _, st in steps for r in st.get("remember", [])]
    assert sorted(used) == sorted((k, v[0]) for k, v in T.items()) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(REM[1:]) - set(said), len(used), len(said))
    for name, st in steps:
        assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (name, st.get("title"))
        assert not (st["type"] != "learn" and st.get("remember")), "a Remember box only shows on a learn step"
    (XC / "section-11.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-11.json", len(steps), "steps", sum(s["type"] == "code" for _, s in steps), "tasks", len(T), "cards", len(REM) - 1, "remember", total(PAID, "Paid"), total(PAID2, "Paid"))


if __name__ == "__main__":
    main()
