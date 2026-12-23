"""Builds content/excel-expert/section-1.json (Excel Expert, Section 1 Tables and Fast Data Entry). Run: python3 scripts/make_excel_expert_section1.py
Diagrams: scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert
Built so far: lessons 1 and 2 (PR 1a). Lessons 3 to 7, the notes page and the practice files come in PR 1b.

All data is original (a made-up pottery studio). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 23 Dec 2026
(claude/excel-expert-section1-proposal.md): do not reword them. Sheet options, solution lines and checks for tables: see the top of js/excel-tables.js.
Microsoft support pages (checked 23 Dec 2026): typing under the last row makes a table grow; names in structured references adjust when rows are added; a
table or column that gets a new name changes in every formula; the Total Row uses SUBTOTAL; one formula fills a calculated column; Convert to Range keeps
the colours and changes structured references to absolute ones; Ctrl + T or Ctrl + L makes a table (Mac: Command + T or Control + T).
Tab in the last cell above a Total Row adds a row: icaew.com and Microsoft's community forum."""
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
    "Excel table": ("A list that Excel treats as one block, with its own name and filter buttons.", "Insert > Table", None),
    "Table name": ("The name that formulas use for the table.", "Orders", None),
    "Banded rows": ("Rows with light and dark shading in turn, so they are easier to read.", "light, dark, light, dark", None),
    "Calculated column": ("A table column where one formula fills every row.", "Type it once in D2", "once"),
    "Total Row": ("An extra row at the bottom that can add up, count or average a column.", "Table Design > Total Row", None),
    "Convert to Range": ("Turns a table back into ordinary cells.", "Table Design > Convert to Range", None),
    "Structured reference": ("A reference that uses table and column names instead of cells such as D2:D6.", "Orders[Total]", None),
    "Column specifier": ("The column heading in square brackets.", "Orders[Total]", "[Total]"),
    "@ (this row)": ("Takes only the value on the same row as the formula.", "[@Price]", "@"),
    "Item specifier": ("Picks one part of the table, such as the headings or the Total Row.", "Orders[#Totals]", "#Totals"),
}
REM = [None,
       "Click one cell in your list and press Ctrl + T to make a table.",
       "Give the table a clear name with no spaces, such as Orders.",
       "Type in the row just under the table, and the table grows to include it.",
       "The Total Row leaves out rows that a filter hides.",
       "Orders[Total] means the whole Total column. [@Total] means only this row.",
       "If a heading has a space, use two pairs of brackets after @, as in [@[Unit price]].",
       "When the table grows, formulas that use its names include the new rows.",
       "If you rename the table or a heading, Excel updates the formulas for you."]


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


def rem(*n):
    return [REM[k] for k in n]


def img(name, alt, w=640, h=480):
    return {"src": f"excel-expert/{name}.svg", "alt": alt, "width": w, "height": h}


BEYOND = "<p><span class=\"xl-beyond\">Beyond the exam</span> This lesson is not in the list of MO-211 exam topics, but people use it at work every day.</p>"

# ---------- "In Excel" boxes ----------
MAKE_BOX = {"path": "Insert > Tables > Table", "win": "Ctrl + T", "mac": "Command + T", "note": "On this page, use the <strong>Table</strong> button, because your browser opens a new tab when you press Ctrl + T. To change the colours, go to <strong>Table Design > Table Styles</strong>."}
GROW_BOX = {"mouse": "Type in the row under the table, or drag the small corner mark at the bottom right of the table.", "note": "Did the table not grow? Look for the <strong>AutoCorrect Options</strong> button beside the cell. You can also use <strong>Table Design > Resize Table</strong>."}
TOTAL_BOX = {"path": "Table Design > Table Style Options > Total Row", "win": "Ctrl + Shift + T", "note": "Click a cell in the Total Row and use the arrow beside it to choose Sum, Average, Count and more. To add a row while the Total Row is on, click the last cell above it and press <strong>Tab</strong>."}
RANGE_BOX = {"path": "Table Design > Tools > Convert to Range", "note": "Excel cannot add subtotals (Data > Subtotal) to a table. Convert the table to a range first."}
NAME_BOX = {"path": "Table Design > Properties > Table Name", "note": "When you type <strong>=SUM(Or</strong>, Excel suggests the table name. Press <strong>Tab</strong> to accept it, then type <strong>[</strong> to see the list of columns."}
CLICK_BOX = {"mouse": "Type =, then click a cell in the same row. Excel writes the column name for you.", "note": "A name with a sign in it, such as [Price ($)], needs an extra pair of brackets too. Clicking the cells is the easy way to get them right."}
FOLLOW_BOX = {"path": "Formulas > Defined Names > Name Manager", "note": "Every table is in this list, with its name and its cells."}
PART_BOX = {"mouse": "While you type a formula, click a heading or a Total Row cell. Excel writes the #Headers or #Totals part for you.", "note": "In Excel, <strong>#Data</strong> means only the data rows. You need it less often, because Orders[Total] already means the data."}


# ---------- Sheets and checks ----------
W4 = {"A": 76, "B": 74, "C": 76, "D": 76}   # wide enough for each heading and its filter arrow; four columns fit on a phone


def list_(cells, cols=5, rows=10, widths=None, **kw):
    """An ordinary list, with the buttons for tables."""
    return sheet(cells, cols, rows, adv=["tables"], widths=widths or W4, **({"bold": [f"{c}1" for c in "ABCDEFG" if f"{c}1" in cells], "sort": True} | kw))


def tabled(cells, box, name="Orders", total=False, **kw):
    """A sheet that starts with a table. box: its headings and data, such as A1:D6."""
    return list_(cells, tables={name: {"box": box, "total": total}}, filter={"box": box}, **({"bold": []} | kw))


def is_table(label, **kw):
    return fix(chk("table", "A1", label, "{got}.", **kw))


def uses(cells, *refs, label=None):
    return chk("uses_table", cells, label or f"{cells.replace(':', ' to ')} uses {' and '.join(refs)}", "{got}.", refs=list(refs))


def filled(cells, rows, label):
    return fix(chk("values", cells, label, "{got}.", is_=rows, formula=True))


STOCK = [["Mug", "4", "12"], ["Bowl", "2", "15"], ["Vase", "1", "30"], ["Plate", "6", "10"], ["Teapot", "1", "45"]]
PAID = [int(q) * int(p) for _, q, p in STOCK]          # 48, 30, 30, 60, 45 = 213


def lessons():
    out = []

    # ---------- Lesson 1: Excel Tables ----------
    kiln = [["Glaze", "3", "14"], ["Clay", "5", "9"], ["Brush", "4", "6"], ["Sponge", "8", "2"]]
    kcost = [int(a) * int(b) for _, a, b in kiln]
    where = [["Mug", "Shop", "48"], ["Bowl", "Online", "30"], ["Vase", "Shop", "36"], ["Plate", "Online", "60"], ["Teapot", "Shop", "45"], ["Jug", "Online", "54"]]
    shop = [int(r[2]) for r in where if r[1] == "Shop"]
    classes = [["Mon", "Adults", "8"], ["Tue", "Kids", "12"], ["Wed", "Adults", "6"], ["Thu", "Kids", "10"], ["Sat", "Kids", "14"], ["Sun", "Adults", "10"]]
    kids = [int(r[2]) for r in classes if r[1] == "Kids"]
    fire = [["Mug", "4", "12"], ["Bowl", "3", "15"], ["Vase", "2", "30"], ["Plate", "6", "10"]]
    fpaid = [int(q) * int(p) for _, q, p in fire]
    out.append({
        "id": "excel-tables", "title": "Excel Tables",
        "summary": "Turn a list into a table that grows by itself, fills in its own formulas and adds up its own totals.",
        "steps": [
            {"type": "learn", "title": "Turn a list into a table",
             "html": BEYOND + "<p>This is a list of orders at a pottery studio. To you it is one list, but to Excel it is only separate cells. Make it a table, and Excel knows that the rows belong together.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>A2</strong>, then the <strong>Table</strong> button.</li><li>Excel has found the range <strong>A1:C6</strong>. Click <strong>OK</strong>.</li><li>In the <strong>Table Name</strong> box, change Table1 to <strong>Orders</strong> and press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("Excel table"), term("Table name"), term("Banded rows")],
             "image": img("parts-of-an-excel-table", "An Excel Table with its parts named: the blue heading row with filter buttons, banded rows with light and dark shading, and the name Orders in the Table Name box"),
             "sheet": list_(table(["Item", "Sold", "Price"], STOCK)),
             "excel": MAKE_BOX,
             "after": "<p>The headings are blue with filter arrows, and the rows are banded. The table has a name, so formulas can use it. You will do that in the next lesson.</p>",
             "cheat": [{"code": "Insert > Table", "say": "Turns a list into an Excel table (Ctrl + T)"}, {"code": "Table Design > Table Name", "say": "Gives the table a clear name"}],
             "remember": rem(1, 2)},
            {"type": "quiz", "ask": "Which of these can be the name of a table?",
             "options": ["Shop_orders", "Shop orders", "2027orders", "B12"], "answer": 0, "explain": "A table name starts with a letter or an underscore and has no spaces. It cannot look like a cell reference, such as B12."},
            {"type": "learn", "title": "The table grows by itself",
             "html": "<p>Now the studio wants the total for each order, and there is a new order to add.</p><!--term-->"
                     "<ol><li>In <strong>D2</strong>, type <strong>=B2*C2</strong> and press <kbd>Enter</kbd>. Look at the whole column.</li><li>In <strong>A7</strong>, type <strong>Jug</strong>. Look at the colours in row 7.</li><li>Type <strong>3</strong> in B7 and <strong>18</strong> in C7. Look at D7.</li></ol>",
             "terms": [term("Calculated column")],
             "image": img("the-table-grows", "Before and after. Jug is typed in the row under a table. Then the table includes the new row, with the same colours and the formula already filled in"),
             "sheet": tabled(table(["Item", "Sold", "Price", "Total"], STOCK), "A1:D6"),
             "excel": GROW_BOX,
             "after": f"<p>You typed one formula, and Excel filled the column. Row 7 joined the table when you typed Jug, and D7 worked out <strong>54</strong> without your help. Did you click the cells instead of typing B2? Then Excel wrote names such as <strong>[@Sold]</strong>. The next lesson explains them.</p>",
             "remember": rem(3)},
            {"type": "quiz", "title": "Predict the result", "ask": "A table covers A1:D9 and has no Total Row. Column D is a calculated column. You type a new item in A10. What happens?",
             "options": ["Row 10 joins the table, and D10 gets the formula", "Only A10 changes, because row 10 is outside the table", "Excel shows an error, because the table is full", "Row 10 joins the table, but you must copy the formula to D10"], "answer": 0, "explain": "Typing just under a table makes it grow. A calculated column fills in the new row too."},
            {"type": "learn", "title": "Add a Total Row",
             "html": "<p>A table can add up its own columns. This one also shows where each item was sold.</p><!--term-->"
                     "<ol><li>Click <strong>A2</strong>, then <strong>Total Row</strong>. Look at row 8.</li><li>Click <strong>C8</strong>. In the list <strong>Total Row cell</strong>, choose <strong>Average</strong>, then <strong>Sum</strong> again.</li>"
                     "<li>Click the filter arrow beside <strong>Where</strong> and leave a tick only on <strong>Shop</strong>. Click <strong>OK</strong> and look at C8.</li></ol>",
             "terms": [term("Total Row")],
             "image": img("total-row-and-filter", "The same table twice. With every row on show, the Total Row says 273. With a filter that shows only Shop, the Total Row says 129"),
             "sheet": tabled(table(["Item", "Where", "Paid"], where), "A1:C7", cols=4, widths={"A": 80, "B": 86, "C": 80, "D": 60}),
             "excel": TOTAL_BOX,
             "after": f"<p>With every row on show, the total is <strong>{sum(int(r[2]) for r in where)}</strong>. With only the shop rows, it is <strong>{sum(shop)}</strong>. The formula in C8 is <strong>=SUBTOTAL(109,[Paid])</strong>: the same SUBTOTAL that you know from Excel Advanced.</p>",
             "cheat": [{"code": "Table Design > Total Row", "say": "Adds a row with a total, average or count"}],
             "remember": rem(4)},
            {"type": "learn", "title": "Back to ordinary cells",
             "html": "<p>Sometimes you do not want a table any more.</p><!--term-->"
                     "<ol><li>Click <strong>A2</strong>, then <strong>Convert to Range</strong>, then <strong>Yes</strong>.</li><li>Type <strong>Jug</strong> in <strong>A7</strong>. Look at the colours in row 7.</li></ol>",
             "terms": [term("Convert to Range")],
             "image": img("table-or-range", "A list of differences. A table has a name, grows by itself and fills its formulas. A range keeps the colours but does none of these"),
             "sheet": tabled(table(["Item", "Sold", "Price"], STOCK), "A1:C6"),
             "excel": RANGE_BOX,
             "after": "<p>The colours stay, so it still <strong>looks</strong> like a table. But the filter arrows are gone, and row 7 does not join in. To check if a list is a real table, click a cell in it: in Excel, the <strong>Table Design</strong> tab shows only for a real table.</p>"},
            {"type": "fill", "ask": "What does each tool do?",
             "code": ["Make a list into a table: Insert > [[Table]]", "Add up a column at the bottom: [[Total Row]]", "Make the rows easier to read: [[Banded Rows]]", "Go back to ordinary cells: [[Convert to Range]]"], "extra": ["Freeze Panes", "Text to Columns"],
             "explain": "Total Row, Banded Rows and Convert to Range are all on the Table Design tab."},
            {"type": "code", "title": "Your turn: things to buy for the kiln",
             "html": "<p>The studio keeps a list of things to buy.</p><ol><li>Make the list a table, and name it <strong>Kiln</strong>.</li><li>In <strong>D1</strong>, type the heading <strong>Cost</strong>.</li><li>Fill the Cost column with Packs multiplied by Price.</li><li>Add a new row to the table: <strong>Apron</strong>, <strong>2</strong> packs, price <strong>11</strong>.</li></ol>",
             "sheet": list_(table(["Thing", "Packs", "Price"], kiln)),
             "hint": "Click a cell in the list, then Table. A heading typed just beside the table joins the table too. Type the new row just under the last one.",
             "checks": [is_table("The table is called Kiln and covers A1:D6", name="Kiln", box="A1:D6"), fix(chk("text", "D1", "D1 has the heading Cost", "D1 should say Cost. It has {got}.", is_="Cost")),
                        filled("D2:D6", [[n] for n in kcost + [22]], "Every row works out its own cost"), fix(chk("values", "A6:C6", "The new row holds Apron, 2 and 11", "{got}.", is_=[["Apron", 2, 11]]))],
             "solution": ["Table A1:C5 as Kiln", "D1: Cost", "D2: =B2*C2", "A6: Apron", "B6: 2", "C6: 11"]},
            {"type": "code", "title": "Your turn: the kids' classes",
             "html": "<p>This table shows how many people came to each class.</p><ol><li>Turn on the <strong>Total Row</strong>.</li><li>Change the total for People to the <strong>average</strong>.</li><li>Filter the table to show only the <strong>Kids</strong> classes.</li></ol>",
             "sheet": tabled(table(["Day", "Class", "People"], classes), "A1:C7", name="Classes", cols=4, widths={"A": 72, "B": 84, "C": 90, "D": 56}),
             "hint": "Click a cell in the table first. For the average, click C8, then use the Total Row cell list.",
             "checks": [is_table("The Total Row is on", name="Classes", total=True), fn("C8", "SUBTOTAL"), chk("filtered", "A1:C7", "The table shows only the Kids classes", "{got}.", where={"col": "B", "in": ["Kids"]}),
                        val("C8", sum(kids) // len(kids), True, label=f"C8 shows the average for Kids, {sum(kids) // len(kids)}")],
             "solution": ["Total row on", "Total row C: Average", "Filter A1:C7 by B: Kids"]},
            {"type": "code", "title": "Find the mistake: one wrong total",
             "html": "<p>Someone changed the number of vases from 1 to 2, but the total for the vases did not change. Click the cells in column D and look at the formula bar. Then put the right thing in the wrong cell.</p>",
             "sheet": tabled(table(["Item", "Sold", "Price", "Total"], [[*r, str(int(r[2])) if r[0] == "Vase" else f"=B{n}*C{n}"] for n, r in enumerate(fire, 2)]), f"A1:D{len(fire) + 1}"),
             "hint": "One cell in column D holds a typed number, not a formula. It needs the same formula as the other rows.",
             "checks": [filled("D2:D5", [[n] for n in fpaid], "Every total is a formula with the right answer"), is_table("The table is still called Orders", name="Orders", box="A1:D5")],
             "solution": ["D4: =B4*C4"]},
        ]})

    # ---------- Lesson 2: Structured References ----------
    full = [[a, q, p, "=[@Sold]*[@[Unit price]]"] for a, q, p in STOCK]
    head = ["Item", "Sold", "Unit price", "Total"]
    W6 = W4 | {"C": 108, "E": 28, "F": 100, "G": 72}
    WL = W6 | {"A": 86, "B": 102, "C": 68, "D": 90}
    side = {"F1": "All orders", "F2": "Biggest"}
    glazes = [["Blue", "Shop", "40"], ["Green", "School", "25"], ["White", "Shop", "35"], ["Red", "School", "30"], ["Black", "Shop", "15"]]
    gshop = sum(int(r[2]) for r in glazes if r[1] == "Shop")
    lets = [["Ana", "3", "14"], ["Ben", "2", "20"], ["Chloe", "5", "12"], ["Dev", "4", "15"]]
    lpaid = [int(a) * int(b) for _, a, b in lets]
    wheel = [["Mon", "3", "8"], ["Tue", "5", "8"], ["Wed", "2", "10"], ["Thu", "4", "10"], ["Fri", "6", "9"]]
    wpaid = [int(a) * int(b) for _, a, b in wheel]
    out.append({
        "id": "structured-references", "title": "Structured References",
        "summary": "Use table and column names in formulas, so that anyone can read them and new rows are always included.",
        "steps": [
            {"type": "learn", "title": "Names instead of cells",
             "html": BEYOND + "<p>What does <strong>=SUM(D2:D6)</strong> add up? You have to look at column D to find out. With a table, the formula can tell you.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>G1</strong>, type <strong>=SUM(Orders[Total])</strong> and press <kbd>Enter</kbd>.</li><li>In <strong>G2</strong>, type <strong>=MAX(</strong>, then drag from D2 to D6. Excel writes the names for you. Press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("Structured reference"), term("Column specifier")],
             "image": img("structured-reference-parts", "The formula =SUM(Orders[Total]) in parts: Orders is the table name and Total in square brackets is the column. An arrow goes to the Total column of the table"),
             "sheet": tabled(table(head, full) | side, "A1:D6", cols=7, widths=W6, target=["G1", "G2"]),
             "excel": NAME_BOX,
             "after": f"<p>G1 shows <strong>{sum(PAID)}</strong> and G2 shows <strong>{max(PAID)}</strong>. There are no $ signs to worry about, and you can read the formula like a sentence: add up the Total column of Orders.</p>",
             "cheat": [{"code": "=SUM(Orders[Total])", "say": "Add up the Total column of the table Orders"}]},
            {"type": "learn", "title": "Only this row: @",
             "html": "<p>Inside the table, each row needs its <strong>own</strong> number sold and price, not the whole column.</p><!--term-->"
                     "<ol><li>Click <strong>D2</strong> and type <strong>=</strong></li><li>Click <strong>B2</strong>, type <strong>*</strong>, then click <strong>C2</strong>.</li><li>Look at the formula bar, then press <kbd>Enter</kbd>.</li></ol>",
             "terms": [term("@ (this row)")],
             "image": img("this-row-or-the-column", "Two copies of a table. Orders[Total] colours all the cells in the Total column. [@Total] colours only one cell, on the same row as the formula"),
             "sheet": tabled(table(head, STOCK), "A1:D6", widths=W4 | {"C": 108}, target=["D2"]),
             "excel": CLICK_BOX,
             "after": "<p>Excel wrote <strong>=[@Sold]*[@[Unit price]]</strong> and filled the column. The formula is the same in every row, because @ always means \"this row\". <strong>Unit price</strong> has a space, so it has its own brackets.</p>",
             "cheat": [{"code": "[@Sold]", "say": "The Sold on this row"}, {"code": "[@[Unit price]]", "say": "This row, for a heading with a space"}],
             "remember": rem(5, 6)},
            {"type": "quiz", "ask": "A table has the columns Hours and Pay rate. Which formula works out the pay on each row?",
             "options": ["=[@Hours]*[@[Pay rate]]", "=[Hours]*[Pay rate]", "=SUM(Hours*Pay rate)", "=[@Hours*Pay rate]"], "answer": 0, "explain": "Each part needs @ for this row. Pay rate has a space, so it needs an extra pair of brackets."},
            {"type": "learn", "title": "The formulas keep up",
             "html": "<p>G1 and G2 use names. See what happens when the table changes.</p>"
                     "<ol><li>In row 7, type <strong>Jug</strong>, <strong>3</strong> and <strong>18</strong>. Look at G1.</li><li>Change the heading in <strong>C1</strong> to <strong>Price</strong>. Then click <strong>D2</strong> and look at the formula bar.</li><li>In the <strong>Table Name</strong> box, change Orders to <strong>Sales</strong> and press <kbd>Enter</kbd>. Then click <strong>G1</strong>.</li></ol>",
             "image": img("the-names-follow-the-table", "The formula =SUM(Orders[Total]) gives 213. After a new row it gives 267. After the table gets the name Sales, the formula says =SUM(Sales[Total])"),
             "sheet": tabled(table(head, full) | {"F1": "All orders", "G1": "=SUM(Orders[Total])", "F2": "Average", "G2": "=AVERAGE(Orders[Sold])"}, "A1:D6", cols=7, widths=W6),
             "excel": FOLLOW_BOX,
             "after": f"<p>G1 went from <strong>{sum(PAID)}</strong> to <strong>{sum(PAID) + 54}</strong> when the new row joined the table. The new heading and the new table name are in every formula, and you did not edit any of them.</p>",
             "remember": rem(7, 8)},
            {"type": "quiz", "title": "Predict the result", "ask": "G1 holds =SUM(Orders[Total]) and shows 100. You type a new order just under the table, and its total is 20. What does G1 show?",
             "options": ["120", "100", "20", "#REF!"], "answer": 0, "explain": "The new row joins the table, so Orders[Total] now includes it: 100 + 20 = 120."},
            {"type": "learn", "title": "Other parts of the table",
             "html": "<p>A # in the brackets picks a special part of the table: <strong>#Headers</strong>, <strong>#Totals</strong> or <strong>#All</strong>.</p><!--term-->"
                     "<ol><li>In <strong>G1</strong>, type <strong>=</strong>, then click <strong>D7</strong> in the Total Row. Press <kbd>Enter</kbd>.</li><li>In <strong>G2</strong>, type <strong>=COUNTA(Orders[#Headers])</strong> to count the headings.</li></ol>",
             "terms": [term("Item specifier")],
             "image": img("parts-with-a-hash", "A table with three brackets beside it. #Headers is the heading row, #Totals is the Total Row, and #All is everything"),
             "sheet": tabled(table(head, full) | {"A7": "Total", "D7": "=SUBTOTAL(109,[Total])", "F1": "Order total", "F2": "Columns"}, "A1:D6", total=True, cols=7, widths=W6, target=["G1", "G2"]),
             "excel": PART_BOX,
             "after": f"<p>G1 holds <strong>=Orders[[#Totals],[Total]]</strong> and shows <strong>{sum(PAID)}</strong>. It names two things: the part and the column. If the table grows, the Total Row moves down, and G1 still finds it.</p>",
             "cheat": [{"code": "Orders[[#Totals],[Total]]", "say": "The Total column in the Total Row"}, {"code": "Orders[#Headers]", "say": "All the headings"}]},
            {"type": "fill", "ask": "What does each one mean?",
             "code": ["Orders[Total] = [[the whole column]]", "[@Total] = [[this row only]]", "Orders[#Headers] = [[the headings]]", "Orders[#Totals] = [[the Total Row]]"], "extra": ["the whole sheet", "the next row"],
             "explain": "@ means this row. # picks a special part of the table. A heading on its own means all the data in that column."},
            {"type": "code", "title": "Your turn: clay lessons",
             "html": "<p>The table <strong>Lessons</strong> shows how many lessons each person booked.</p><ol><li>Fill the <strong>To pay</strong> column with Lessons booked multiplied by Fee. Use names with <strong>@</strong>.</li><li>In <strong>G1</strong>, add up the whole To pay column.</li><li>In <strong>G2</strong>, find the average of the <strong>Booked</strong> column.</li></ol>".replace("Lessons booked", "<strong>Booked</strong>").replace("multiplied by Fee", "multiplied by <strong>Fee</strong>"),
             "sheet": tabled(table(["Name", "Booked", "Fee", "To pay"], lets) | {"F1": "Total", "F2": "Average"}, "A1:D5", name="Lessons", cols=7, rows=8, widths=WL, target=["D2", "G1", "G2"]),
             "hint": "In D2, type = and click B2 and C2, or type [@Booked]. In G1, the table name comes first: Lessons[To pay].",
             "checks": [uses("D2:D5", "[@Booked]", "[@Fee]"), filled("D2:D5", [[n] for n in lpaid], "Every row shows the right amount to pay"), uses("G1", "Lessons[To pay]"), val("G1", sum(lpaid), True),
                        uses("G2", "Lessons[Booked]"), val("G2", sum(int(r[1]) for r in lets) / len(lets), True)],
             "solution": ["D2: =[@Booked]*[@Fee]", "G1: =SUM(Lessons[To pay])", "G2: =AVERAGE(Lessons[Booked])"]},
            {"type": "code", "title": "Your turn: names inside SUMIFS and XLOOKUP",
             "html": "<p>Names work in every function. The table <strong>Glazes</strong> shows how many pots of glaze were sold, and who bought them.</p><ol><li>In <strong>F1</strong>, use SUMIFS to add up the pots for <strong>Shop</strong>.</li><li>In <strong>F2</strong>, use XLOOKUP to find the pots for the colour <strong>Red</strong>.</li></ol><p>Use names, not cells such as C2:C6.</p>",
             "sheet": tabled(table(["Colour", "Buyer", "Pots"], glazes) | {"E1": "Shop pots", "E2": "Red pots"}, "A1:C6", name="Glazes", cols=6, rows=8, widths={"A": 90, "B": 82, "C": 72, "D": 28, "E": 92, "F": 76}, target=["F1", "F2"]),
             "hint": "SUMIFS starts with the column to add up: Glazes[Pots]. Then comes the column to test, Glazes[Buyer], and the word in quotes.",
             "checks": [fn("F1", "SUMIFS"), uses("F1", "Glazes[Pots]", "Glazes[Buyer]"), val("F1", gshop, True), fn("F2", "XLOOKUP"), uses("F2", "Glazes[Colour]", "Glazes[Pots]"), val("F2", 30, True)],
             "solution": ["F1: =SUMIFS(Glazes[Pots],Glazes[Buyer],\"Shop\")", "F2: =XLOOKUP(\"Red\",Glazes[Colour],Glazes[Pots])"]},
            {"type": "code", "title": "Find the mistake: the potter's wheel",
             "html": "<p>People pay to use the wheel by the hour. The two answers in <strong>G1</strong> and <strong>G2</strong> are wrong.</p><ul><li><strong>G1</strong> should be all the money: the whole Paid column.</li><li><strong>G2</strong> should be the longest time: the biggest number of hours.</li></ul><p>Correct both formulas. Use table names, so that new rows are always included.</p>",
             "sheet": tabled(table(["Day", "Hours", "Rate", "Paid"], [[*r, "=[@Hours]*[@Rate]"] for r in wheel]) | {"F1": "All the money", "G1": "=SUM(Wheel[Rate])", "F2": "Longest time", "G2": "=MAX(B2:B4)"}, "A1:D6", name="Wheel", cols=7, rows=8, widths=W6 | {"B": 90, "C": 76, "F": 116}, target=["G1", "G2"]),
             "hint": "G1 adds up the wrong column. G2 stops at row 4, so it misses two days.",
             "checks": [uses("G1", "Wheel[Paid]"), val("G1", sum(wpaid), True), uses("G2", "Wheel[Hours]"), val("G2", 6, True)],
             "solution": ["G1: =SUM(Wheel[Paid])", "G2: =MAX(Wheel[Hours])"]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [t["word"] for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), ("every approved card and Remember sentence is used once", set(T) ^ set(used), set(REM[1:]) ^ set(said))
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-1.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-1.json", sum(len(x["steps"]) for x in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
