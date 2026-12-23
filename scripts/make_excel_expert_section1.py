"""Builds content/excel-expert/section-1.json (Excel Expert, Section 1 Tables and Fast Data Entry). Run: python3 scripts/make_excel_expert_section1.py
Diagrams: scripts/make_excel_expert_diagrams.py. Test the tasks with: node scripts/test_excel_tasks.js excel-expert
Lessons 1 and 2 are in lessons(), lessons 3 to 7 in more_lessons(). Notes: make_excel_expert_notes1.py. Practice files: make_excel_expert_practice.py.

All data is original (a made-up pottery studio, swimming club, choir, honey farm, bike ride and candle workshop). The key word cards (T) and Remember sentences (REM) are as Mark approved them on 23 Dec 2026
(claude/excel-expert-section1-proposal.md): do not reword them. Sheet options, solution lines and checks for tables: see the top of js/excel-tables.js.
Microsoft support pages (checked 23 Dec 2026): typing under the last row makes a table grow; names in structured references adjust when rows are added; a
table or column that gets a new name changes in every formula; the Total Row uses SUBTOTAL; one formula fills a calculated column; Convert to Range keeps
the colours and changes structured references to absolute ones; Ctrl + T or Ctrl + L makes a table (Mac: Command + T or Control + T).
Tab in the last cell above a Total Row adds a row: icaew.com and Microsoft's community forum.
Lessons 3 to 6: the step is added (Linear) or multiplied (Growth) each time; Flash Fill gives static text (Microsoft's Excel blog); up to four format sections in the
order positive, negative, zero, text; a higher rule wins a conflict, a new rule goes to the top, and pasting cells makes a new rule for the pasted cells.
Sheet options, solution lines and checks for these lessons: see the top of js/excel-entry.js."""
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
    "Number series": ("Numbers that follow a rule.", "5, 10, 15, 20", None),
    "Step value": ("How much the series changes each time.", "5", None),
    "Stop value": ("The number where the series must stop.", "100", None),
    "Linear": ("Adds the step value each time.", "2, 4, 6, 8", None),
    "Growth": ("Multiplies by the step value each time.", "2, 4, 8, 16", None),
    "Flash Fill": ("Fills a column by copying the pattern in your example.", "Ctrl + E", None),
    "Example cell": ("The first answer, which you type yourself to show the pattern.", "Ana from Ana Reyes", None),
    "Preview": ("The grey answers that Excel suggests before you press Enter.", "Ben, Cara, Dev", None),
    "Format code": ("Symbols that tell Excel how to show a number.", "#,##0.00", None),
    "0 (zero)": ("Always shows a digit, even if it is only a 0.", "000 shows 7 as 007", "000"),
    "# (hash)": ("Shows a digit only if the number needs one.", "#,##0 shows 1500 as 1,500", "#,##0"),
    "Section": ("One part of a format code. A semicolon (;) splits the parts.", '0;-0;"None"', None),
    "Rules Manager": ("The box that lists all your colour rules. You can edit, delete or move them there.", "Conditional Formatting > Manage Rules", None),
    "Rule order": ("The order of the rules in the list. The top rule comes first.", "Move Up, Move Down", None),
    "Applies to": ("The cells that a rule checks.", "=$E$2:$E$7", None),
    "Stop If True": ("If this rule is true for a cell, Excel does not check the rules below it.", "tick box", None),
}
REM = [None,
       "Click one cell in your list and press Ctrl + T to make a table.",
       "Give the table a clear name with no spaces, such as Orders.",
       "Type in the row just under the table, and the table grows to include it.",
       "The Total Row leaves out rows that a filter hides.",
       "Orders[Total] means the whole Total column. [@Total] means only this row.",
       "If a heading has a space, use two pairs of brackets after @, as in [@[Unit price]].",
       "When the table grows, formulas that use its names include the new rows.",
       "If you rename the table or a heading, Excel updates the formulas for you.",
       "Type the first number, then choose Home > Fill > Series.",
       "Linear adds the step. Growth multiplies by it.",
       "Use a negative step to count down.",
       "Type one or two examples next to the data, then press Ctrl + E.",
       "Check every row. Flash Fill can guess the pattern wrongly.",
       "Flash Fill types values, not formulas. They do not change when the data changes.",
       "A number format changes how a number looks, not its value.",
       "The order is positive; negative; zero; text.",
       "Put words inside quotation marks, as in 0 \"kg\".",
       "Use zeros to show leading zeros, so 000 shows 7 as 007.",
       "If two rules want to change the same thing, the higher rule wins.",
       "Put the strictest rule at the top: over 100 goes above over 50.",
       "Check Applies to after you copy or move cells.",
       "Delete rules that you no longer need."]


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
SERIES_BOX = {"path": "Home > Editing > Fill > Series", "note": "When only one cell is selected, Excel chooses <strong>Rows</strong>, which goes across the sheet. Click <strong>Columns</strong> to go down."}
DATE_BOX = {"path": "Home > Editing > Fill > Series > Date", "note": "<strong>Weekday</strong> leaves out Saturday and Sunday. <strong>Month</strong> keeps the same day of the month."}
FLASH_BOX = {"path": "Data > Data Tools > Flash Fill", "win": "Ctrl + E", "mac": "Control + E", "note": "The examples must be in a column right beside the data."}
PREVIEW_BOX = {"mouse": "Type the second answer slowly and watch the cells under it.", "note": "No preview? Look in <strong>File > Options > Advanced > Automatically Flash Fill</strong>. Ctrl + E still works."}
CODE_BOX = {"path": "Home > Number > Number Format list > More Number Formats > Custom", "win": "Ctrl + 1", "mac": "Command + 1", "note": "Choose <strong>Custom</strong> at the bottom of the list, then type the code in the <strong>Type</strong> box. The sample shows the result before you click OK."}
RULES_BOX = {"path": "Home > Conditional Formatting > Manage Rules", "note": "Is a rule missing from the list? Change <strong>Show formatting rules for</strong> to <strong>This Worksheet</strong>."}
APPLY_BOX = {"path": "Home > Conditional Formatting > Manage Rules > Applies to", "note": "When you paste cells that have a rule, Excel makes a new rule for the pasted cells. After a lot of copying, the list can be long and messy."}
STOP_BOX = {"path": "Home > Conditional Formatting > New Rule > Use a formula to determine which cells to format", "note": "If you do not choose a format, the box says <strong>No Format Set</strong>. Such a rule changes nothing by itself."}
PART_BOX = {"mouse": "While you type a formula, click a heading or a Total Row cell. Excel writes the #Headers or #Totals part for you.", "note": "In Excel, <strong>#Data</strong> means only the data rows. You need it less often, because Orders[Total] already means the data."}


# ---------- Sheets and checks ----------
W4 = {"A": 76, "B": 74, "C": 76, "D": 76}   # wide enough for each heading and its filter arrow; four columns fit on a phone


def list_(cells, cols=5, rows=10, widths=None, **kw):
    """An ordinary list, with the buttons for tables."""
    return sheet(cells, cols, rows, widths=widths or W4, **({"adv": ["tables"], "bold": [f"{c}1" for c in "ABCDEFG" if f"{c}1" in cells], "sort": True} | kw))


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


GREEN, YELLOW, RED = "Green Fill with Dark Green Text", "Yellow Fill with Dark Yellow Text", "Light Red Fill with Dark Red Text"


def looks(cells, rows, label):
    """How the numbers look. They must still be numbers."""
    return fix(chk("shown", cells, label, "{got}.", is_=[[x] for x in rows]))


def coloured(cells, colours, label, **kw):
    return fix(chk("coloured", cells, label, "{got}.", is_=colours, **kw))


def rules(label, *want):
    return fix(chk("rules", "A1", label, "{got}.", is_=[{"range": a, "op": o, "v": v, "style": st} for a, o, v, st in want]))


def cf(cells, *rs):
    """Starting rules, top rule first: (op, value, colour)."""
    return [{"range": cells, "op": o, "v": v, "style": st} for o, v, st in rs]


JOBS = [["101", "Nina Costa", "Nina", "Small candles", "40", "1.50"], ["102", "Omar Haddad", "Omar", "Tealights", "500", "0.08"], ["103", "Priya Nair", "Priya", "Gift tags", "120", "0.25"],
        ["104", "Luca Moretti", "Luca", "Gift boxes", "3", "25.00"], ["105", "Grace Owens", "Grace", "Tall candles", "60", "2.25"]]
NEW_JOB = ["106", "Theo Lind", "Theo", "Tealights", "800", "0.08"]
JOB_HEAD = ["Job", "Customer", "First name", "Item", "Quantity", "Price each"]
JOB_W = {"A": 76, "B": 116, "C": 124, "D": 112, "E": 108, "F": 124, "G": 84}
JOB_FX = "=[@Quantity]*[@[Price each]]"
TOTALS = [60, 40, 30, 75, 135, 64]


def jobs(rows, first=True, total=False):
    """The candle workshop list. first: with the first names; total: with the Total column."""
    out = table(JOB_HEAD + (["Total"] if total else []), [[a, b, c if first else "", *rest] + ([JOB_FX] if total else []) for a, b, c, *rest in rows])
    return out


def price(rows):
    return {f"F{r}": {"nf": "number", "dp": 2} for r in range(2, len(rows) + 2)}


def more_lessons():
    """Lessons 3 to 7 (PR 1b)."""
    out = []
    W2 = {"A": 104, "B": 104, "C": 104}

    # ---------- Lesson 3: Fill Series ----------
    S = {"adv": ["series"]}
    out.append({
        "id": "fill-series", "title": "Fill Series",
        "summary": "Fill a row or a column with numbers or dates that follow a rule, without typing each one.",
        "steps": [
            {"type": "learn", "title": "Give Excel the rule",
             "html": "<p>A swimming club puts a marker at every 5 metres of a 50-metre pool. You need the numbers 5, 10, 15 and so on, up to 50. Type only the first one.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Click <strong>A2</strong>, then <strong>Fill > Series</strong>.</li><li>Choose <strong>Columns</strong>, so that the numbers go down.</li><li>Type <strong>5</strong> for the step value and <strong>50</strong> for the stop value. Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Number series"), term("Step value"), term("Stop value")],
             "image": img("step-and-stop", "The numbers 5, 10, 15 and 20 in a row, with an arrow marked + 5 between each pair. The first number is the start and the last one is the stop value"),
             "sheet": list_({"A1": "Marker (m)", "A2": "5"}, 3, 12, W2, sort=False, target=["A2"], **S),
             "excel": SERIES_BOX,
             "after": "<p>Excel filled nine cells and stopped at <strong>50</strong>. You did not count the rows or drag anything. For a list of 1,000 numbers, the steps are the same.</p>",
             "cheat": [{"code": "Home > Fill > Series", "say": "Fills cells with numbers or dates that follow a rule"}],
             "remember": rem(9)},
            {"type": "quiz", "title": "Predict the result", "ask": "A series starts at 3. The type is Linear, the step value is 4 and the stop value is 20. What is the last number?",
             "options": ["19", "20", "23", "15"], "answer": 0, "explain": "The numbers are 3, 7, 11, 15 and 19. The next one, 23, is past the stop value, so Excel leaves it out."},
            {"type": "learn", "title": "Add or multiply?",
             "html": "<p>The step can work in two ways. Try both with the same step and see how different the results are.</p><!--term--><!--term-->"
                     "<ol><li>Select <strong>A2:A7</strong> and open <strong>Fill > Series</strong>. Keep <strong>Linear</strong>, type the step <strong>2</strong> and click <strong>OK</strong>.</li>"
                     "<li>Select <strong>B2:B7</strong> and open it again. Choose <strong>Growth</strong>, type the step <strong>2</strong> and click <strong>OK</strong>.</li></ol>",
             "terms": [term("Linear"), term("Growth")],
             "image": img("linear-or-growth", "Two rows of bars that both start at 2. Linear goes 2, 4, 6, 8, 10. Growth goes 2, 4, 8, 16, 32 and gets tall quickly"),
             "sheet": list_({"A1": "Linear", "B1": "Growth", "A2": "2", "B2": "2"}, 3, 8, W2, sort=False, **S),
             "excel": SERIES_BOX,
             "after": "<p>Linear ends at <strong>12</strong>, but Growth ends at <strong>64</strong>. You selected the cells first, so you did not need a stop value: Excel stops at the end of the selection.</p>",
             "remember": rem(10)},
            {"type": "quiz", "ask": "Each week a video gets three times as many views as the week before. Which settings show this?",
             "options": ["Growth, step 3", "Linear, step 3", "Growth, step 1", "Linear, step 0.3"], "answer": 0, "explain": "Three times as many means multiply by 3 each time. That is Growth with a step value of 3."},
            {"type": "learn", "title": "Count down, and fill dates",
             "html": "<p>A series can go down too, and it can use dates.</p>"
                     "<ol><li>Click <strong>A2</strong>. Fill a <strong>Columns</strong> series with the step <strong>-2</strong> and the stop <strong>0</strong>.</li>"
                     "<li>Select <strong>B2:B7</strong>, which starts with a Monday. Open the box again. Excel has chosen <strong>Date</strong> for you.</li><li>Choose the date unit <strong>Weekday</strong>, keep the step <strong>1</strong> and click <strong>OK</strong>.</li></ol>",
             "image": img("series-with-weekdays", "A calendar week from Monday 4 to Monday 11 January 2027. The weekday series uses Monday to Friday, jumps over Saturday and Sunday, and goes on with Monday"),
             "sheet": list_({"A1": "Places left", "B1": "Lesson day", "A2": "10", "B2": "04/01/2027"}, 3, 8, W2 | {"B": 112}, sort=False, **S),
             "excel": DATE_BOX,
             "after": "<p>The places go from 10 down to 0. The dates go from Friday <strong>08/01/2027</strong> to Monday <strong>11/01/2027</strong>, because the pool has no lessons at the weekend.</p>",
             "cheat": [{"code": "Series > Date > Weekday", "say": "Fills dates and leaves out Saturday and Sunday"}],
             "remember": rem(11)},
            {"type": "fill", "ask": "Which settings make each series?",
             "code": ["7, 14, 21, 28: Linear, step [[7]]", "50, 40, 30, 20: Linear, step [[-10]]", "1, 5, 25, 125: Growth, step [[5]]", "80, 40, 20, 10: Growth, step [[0.5]]"], "extra": ["10", "-0.5"],
             "explain": "Linear adds the step, so a negative step counts down. Growth multiplies, so a step of 0.5 halves the number each time."},
            {"type": "code", "title": "Your turn: the swim challenge",
             "html": "<p>Swimmers who go further win more points.</p><ol><li>Fill the <strong>Metres</strong> column down from 50 to <strong>400</strong>, in steps of <strong>50</strong>.</li><li>The points <strong>double</strong> each time. Fill the <strong>Points</strong> column in the same rows.</li></ol>",
             "sheet": list_({"A1": "Metres", "B1": "Points", "A2": "50", "B2": "5"}, 3, 10, W2, sort=False, target=["A2", "B2"], **S),
             "hint": "Metres is Linear and points are Growth. For Points, select B2:B9 first, or use the stop value 640.",
             "checks": [fix(chk("values", "A2:A9", "Metres goes from 50 to 400 in steps of 50", "{got}.", is_=[[50 * n] for n in range(1, 9)])), fix(chk("values", "B2:B9", "The points double in every row", "{got}.", is_=[[5 * 2 ** n] for n in range(8)]))],
             "solution": ["Fill series A2: Columns, Linear, step 50, stop 400", "Fill series B2:B9: Columns, Growth, step 2"]},
            {"type": "code", "title": "Your turn: lanes and fee days",
             "html": "<ol><li>Fill the lane numbers <strong>across</strong> row 1, from 6 in <strong>B1</strong> down to <strong>1</strong> in <strong>G1</strong>.</li><li>The club fee is due on the 15th of every month. Fill <strong>A4:A9</strong> with the next dates.</li></ol>",
             "sheet": list_({"A1": "Lane", "B1": "6", "A3": "Fee day", "A4": "15/01/2027"}, 7, 9, {"A": 108} | {k: 46 for k in "BCDEFG"}, sort=False, bold=["A1", "A3"], target=["B1", "A4"], **S),
             "hint": "Lanes: Series in Rows, with a negative step. Fee days: select A4:A9, choose Date, then Month.",
             "checks": [fix(chk("values", "B1:G1", "The lanes go 6, 5, 4, 3, 2, 1 across row 1", "{got}.", is_=[[6, 5, 4, 3, 2, 1]])),
                        fix(chk("values", "A4:A9", "There is a fee day on the 15th of each month from January to June", "{got}.", show="dd/mm/yyyy", is_=[[n] for n in (46402, 46433, 46461, 46492, 46522, 46553)]))],
             "solution": ["Fill series B1: Rows, Linear, step -1, stop 1", "Fill series A4:A9: Columns, Month, step 1"]},
            {"type": "code", "title": "Find the mistake: the wrong type",
             "html": "<p>These locker numbers should go up by 10 each time: 10, 20, 30 and so on. Someone chose the wrong type in the Series box.</p><p>Fill <strong>A2:A7</strong> again with the right settings.</p>",
             "sheet": list_({"A1": "Locker"} | {f"A{n + 2}": str(10 * 2 ** n) for n in range(6)}, 3, 8, W2, sort=False, target=["A2"], **S),
             "hint": "The numbers double, so someone used Growth with a step of 2. You need Linear with a different step.",
             "checks": [fix(chk("values", "A2:A7", "The lockers go from 10 to 60 in steps of 10", "{got}.", is_=[[10 * n] for n in range(1, 7)]))],
             "solution": ["Fill series A2:A7: Columns, Linear, step 10"]},
        ]})

    # ---------- Lesson 4: Flash Fill ----------
    F = {"adv": ["flash"]}
    WN = {"A": 134, "B": 118, "C": 90}
    choir = ["Ana Reyes", "Ben Okoro", "Cara Holm", "Dev Patel", "Ella Novak"]
    firsts, lasts = [x.split()[0] for x in choir], [x.split()[-1] for x in choir]
    long_ = ["Ana Reyes", "Ben Okoro", "Cara Holm", "Dev Patel", "Ella May Novak"]
    band = [["Ana Reyes", "Reyes"], ["Ivy Rose Moss", "Rose"], ["Ben Okoro", "Okoro"], ["Tom Lee Grant", "Lee"], ["Dev Patel", "Patel"]]
    seats = [["C12-Adult", "C12", "Adult"], ["A7-Child", "A7", "Child"], ["F20-Adult", "F20", "Adult"], ["B3-Student", "B3", "Student"], ["D15-Child", "D15", "Child"]]

    def names(head, people, cols=3, more=None, w=None, **kw):
        return list_(table(["Name", *head], [[x] for x in people]) | (more or {}), cols, len(people) + 3, w or WN, sort=False, **F, **kw)

    out.append({
        "id": "flash-fill", "title": "Flash Fill",
        "summary": "Type one example, and Excel fills the rest of the column by copying your pattern.",
        "steps": [
            {"type": "learn", "title": "Show Excel one example",
             "html": "<p>A choir has a list of full names. You want the first names in their own column. You know how to do this with LEFT and FIND, but there is a faster way.</p><!--term--><!--term-->"
                     "<ol><li>In <strong>B2</strong>, type <strong>Ana</strong> and press <kbd>Enter</kbd>.</li><li>Click the <strong>Flash Fill</strong> button, or press <kbd>Ctrl</kbd> + <kbd>E</kbd>.</li></ol>",
             "terms": [term("Flash Fill"), term("Example cell")],
             "image": img("flash-fill-copies-a-pattern", "Before and after. Ana is typed beside Ana Reyes. After Ctrl + E, the cells under it say Ben, Cara and Dev"),
             "sheet": names(["First name"], choir, target=["B2"]),
             "excel": FLASH_BOX,
             "after": "<p>Excel compared <strong>Ana</strong> with <strong>Ana Reyes</strong> and saw the pattern: take the first word. Then it did the same in every row.</p>",
             "cheat": [{"code": "Ctrl + E", "say": "Flash Fill: fill the column by copying your example"}],
             "remember": rem(12)},
            {"type": "learn", "title": "Watch for the grey preview",
             "html": "<p>Sometimes Excel sees the pattern before you ask. It happens while you type the second example.</p><!--term-->"
                     "<ol><li>In <strong>B2</strong>, type <strong>A. Reyes</strong> and press <kbd>Enter</kbd>.</li><li>In <strong>B3</strong>, type only <strong>B</strong> and stop. Look at the grey answers.</li><li>Press <kbd>Enter</kbd> to accept them.</li></ol>",
             "terms": [term("Preview")],
             "sheet": names(["Short name"], choir, target=["B2", "B3"]),
             "excel": PREVIEW_BOX,
             "after": "<p>One letter was enough. The pattern has three parts: the first letter, a full stop and a space, then the last name. To say no to a preview, keep typing or press <kbd>Esc</kbd>.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "A2 holds Ana Reyes and A3 holds Ben Okoro. You type REYES in B2 and press Ctrl + E. What does B3 show?",
             "options": ["OKORO", "Okoro", "BEN", "REYES"], "answer": 0, "explain": "Your example takes the last name and writes it in capital letters. Flash Fill copies both parts of the pattern."},
            {"type": "learn", "title": "Check every row",
             "html": "<p>Flash Fill is only a guess. This list has one name that is not like the others.</p>"
                     "<ol><li>In <strong>B2</strong>, type <strong>Reyes</strong>, then use <strong>Flash Fill</strong>. Look at row 6.</li><li>Click <strong>Undo</strong>. Now type <strong>Novak</strong> in <strong>B6</strong>, as a second example.</li><li>Use <strong>Flash Fill</strong> again and check every row.</li></ol>",
             "image": img("check-every-row", "One example, Reyes, makes Excel take the second word, so Ella May Novak becomes May. A second example, Novak, shows Excel to take the last word"),
             "sheet": names(["Last name"], long_, target=["B2", "B6"]),
             "excel": FLASH_BOX,
             "after": "<p>From <strong>Reyes</strong> alone, Excel could think \"the second word\" or \"the last word\". Your second example made it clear. Real Excel may guess differently from this page, so always look at the odd rows: long names, short names and empty cells.</p>",
             "remember": rem(13)},
            {"type": "learn", "title": "Values, not formulas",
             "html": "<p>Column B was made with Flash Fill. Column C has a formula. Both show the first name.</p>"
                     "<ol><li>In <strong>A3</strong>, change Ben Okoro to <strong>Bola Okoro</strong>. Look at B3 and C3.</li><li>Click <strong>B3</strong>, then <strong>C3</strong>, and look at the formula bar.</li></ol>",
             "sheet": names(["Flash Fill", "Formula"], choir, more={f"B{r}": x for r, x in enumerate(firsts, 2)} | {f"C{r}": f'=LEFT(A{r},FIND(" ",A{r})-1)' for r in range(2, 7)}, w=WN | {"B": 88, "C": 88}),
             "after": "<p>C3 changed to <strong>Bola</strong>, but B3 still says <strong>Ben</strong>. Use Flash Fill to clean a list once. Use a formula when the data will change.</p>",
             "remember": rem(14)},
            {"type": "quiz", "ask": "Which job is better with a formula than with Flash Fill?",
             "options": ["A report where the names change every week", "Splitting an old list of names, only once", "Adding dots to a list of finished codes", "Making initials for one set of name badges"], "answer": 0, "explain": "Flash Fill types values that never change. When the data changes every week, a formula stays right."},
            {"type": "code", "title": "Your turn: an email address for everyone",
             "html": "<p>Every singer gets an email address like this one: <strong>ana.reyes@choir.example</strong>. It uses only small letters.</p><p>Fill <strong>B2:B6</strong> with the addresses.</p>",
             "sheet": names(["Email"], choir, cols=2, target=["B2"], w={"A": 108, "B": 196}),
             "hint": "Type the whole address for Ana in B2, with a dot between the names. Then press Ctrl + E.",
             "checks": [fix(chk("values", "B2:B6", "Every singer has the right address in small letters", "{got}.", exact=True, is_=[[x.lower().replace(" ", ".") + "@choir.example"] for x in choir]))],
             "solution": ["B2: ana.reyes@choir.example", "Flash fill B2"]},
            {"type": "code", "title": "Your turn: split the ticket codes",
             "html": "<p>Each concert ticket has a code with the seat and the type of ticket. Put the seat in column B and the type in column C.</p>",
             "sheet": list_(table(["Code", "Seat", "Type"], [[x[0]] for x in seats]), 3, 8, {"A": 112, "B": 84, "C": 96}, sort=False, target=["B2", "C2"], **F),
             "hint": "Do one column at a time. Type C12 in B2 and use Flash Fill. Then type Adult in C2 and use it again.",
             "checks": [fix(chk("values", "B2:B6", "Column B has the seats", "{got}.", exact=True, is_=[[x[1]] for x in seats])), fix(chk("values", "C2:C6", "Column C has the types", "{got}.", exact=True, is_=[[x[2]] for x in seats]))],
             "solution": ["B2: C12", "Flash fill B2", "C2: Adult", "Flash fill C2"]},
            {"type": "code", "title": "Find the mistake: two wrong last names",
             "html": "<p>Someone filled column B with Flash Fill and did not check it. The column should show the <strong>last</strong> name of each singer. Find the two wrong cells and correct them.</p>",
             "sheet": list_(table(["Name", "Last name"], band), 3, 8, WN, sort=False, **F),
             "hint": "Look at the people with three names.",
             "checks": [fix(chk("values", "B2:B6", "Every last name is right", "{got}.", exact=True, is_=[[x[0].split()[-1]] for x in band]))],
             "solution": ["B3: Moss", "B5: Grant"]},
        ]})

    # ---------- Lesson 5: Custom Number Formats ----------
    N = {"adv": ["codes"]}
    out.append({
        "id": "custom-number-formats", "title": "Custom Number Formats",
        "summary": "Write your own format code to show units, leading zeros, minus numbers and zeros as you want them.",
        "steps": [
            {"type": "learn", "title": "Digits: 0 and #",
             "html": "<p>A honey farm numbers its jars and weighs its boxes. Jar 7 should look like <strong>007</strong>, and 1500 grams should look like <strong>1,500</strong>. A format code can do both.</p><!--term--><!--term--><!--term-->"
                     "<ol><li>Select <strong>A2:A4</strong> and click <strong>Custom</strong>. In the box, type <strong>000</strong> and click <strong>OK</strong>.</li><li>Select <strong>B2:B4</strong>. Use the code <strong>#,##0</strong>.</li><li>Click <strong>A2</strong> and look at the formula bar.</li></ol>",
             "terms": [term("Format code"), term("0 (zero)"), term("# (hash)")],
             "image": img("zero-or-hash", "The number 7 with two codes. 000 has three digit places, so it shows 007. ### shows only 7. Below, 1500 with the code #,##0 shows 1,500"),
             "sheet": list_(table(["Jar", "Grams"], [["7", "1500"], ["12", "800"], ["105", "12500"]]), 3, 6, W2, sort=False, target=["A2", "A3", "A4", "B2", "B3", "B4"], **N),
             "excel": CODE_BOX,
             "after": "<p>The cell shows <strong>007</strong>, but the formula bar still says <strong>7</strong>. The code only changes the look. In <strong>#,##0</strong>, the comma asks for thousands separators, and the 0 at the end makes sure that a zero still shows.</p>",
             "cheat": [{"code": "000", "say": "At least three digits: 7 looks like 007"}, {"code": "#,##0", "say": "Thousands separators: 1500 looks like 1,500"}],
             "remember": rem(15, 18)},
            {"type": "quiz", "title": "Predict the result", "ask": "A cell holds 42 and has the format code 0000. What do you see in the cell?",
             "options": ["0042", "42", "4200", "42.00"], "answer": 0, "explain": "The code has four zeros, so Excel shows at least four digits. The value is still 42."},
            {"type": "learn", "title": "Add a word or a unit",
             "html": "<p>What happens if you type <strong>5 kg</strong> in a cell? It becomes text, and Excel cannot add it up. Type only 5, and let the format add the unit.</p>"
                     "<ol><li>Select <strong>B2:B5</strong> and click <strong>Custom</strong>.</li><li>Type <strong>0 \"kg\"</strong>, with the quotation marks, and click <strong>OK</strong>.</li></ol>",
             "image": img("same-value-new-look", "A cell shows 5 kg, but the formula bar shows 5. Text typed as 5 kg cannot be added up. The number 5 with a format can"),
             "sheet": list_({"A1": "Box", "B1": "Weight", "A2": "Clover", "B2": "5", "A3": "Heather", "B3": "12", "A4": "Lime", "B4": "8", "A5": "Total", "B5": "=SUM(B2:B4)"}, 3, 7, W2, sort=False, bold=["A1", "B1", "A5", "B5"], target=["B2", "B3", "B4", "B5"], **N),
             "excel": CODE_BOX,
             "after": "<p>Every cell says kg, and the total is <strong>25 kg</strong>. The formula still works, because the cells hold numbers.</p>",
             "cheat": [{"code": '0 "kg"', "say": "Adds a unit, but the cell still holds a number"}],
             "remember": rem(17)},
            {"type": "learn", "title": "One code with several parts",
             "html": "<p>This sheet shows how the number of jars changed in a week. A 0 is easy to miss, so you want the word <strong>None</strong> there.</p><!--term-->"
                     "<ol><li>Select <strong>B2:B6</strong> and click <strong>Custom</strong>.</li><li>Type <strong>0;-0;\"None\"</strong> and click <strong>OK</strong>.</li><li>Change <strong>B3</strong> to <strong>0</strong> and see what it shows.</li></ol>",
             "terms": [term("Section")],
             "image": img("format-code-sections", "A format code with four sections in order: positive, negative, zero and text, with semicolons between them. Examples show 4, -3, None and the word closed"),
             "sheet": list_(table(["Honey", "Change"], [["Clover", "4"], ["Heather", "-3"], ["Lime", "0"], ["Acacia", "6"], ["Thyme", "0"]]), 3, 8, W2, sort=False, open=["B3"], target=[f"B{r}" for r in range(2, 7)], **N),
             "excel": CODE_BOX,
             "after": "<p>The first section is for 4 and 6, the second is for -3, and the third is for 0. We did not write a fourth section, so words look the same as always. With only <strong>one</strong> section, Excel uses it for every number.</p>",
             "cheat": [{"code": '0;-0;"None"', "say": "Positive; negative; zero"}],
             "remember": rem(16)},
            {"type": "quiz", "ask": "The format code is #,##0;(#,##0);\"zero\". How does -2500 look?",
             "options": ["(2,500)", "-2,500", "zero", "(-2,500)"], "answer": 0, "explain": "The second section is for negative numbers. It has brackets and no minus sign, so Excel shows (2,500)."},
            {"type": "fill", "ask": "Which code gives each look?",
             "code": ["8 looks like 008: [[000]]", "8 looks like 8 jars: [[0 \"jars\"]]", "8000 looks like 8,000: [[#,##0]]", "8 looks like 8.00: [[0.00]]"], "extra": ["###", "0 jars"],
             "explain": "### does not add zeros at the front, and 0 jars does not work, because words need quotation marks."},
            {"type": "code", "title": "Your turn: the hive list",
             "html": "<ol><li>In <strong>A2:A5</strong>, show the hive numbers like this: <strong>Hive 03</strong>.</li><li>In <strong>B2:B5</strong>, show the bees like this: <strong>8,500 bees</strong>.</li></ol><p>Do not type in the cells. Use format codes.</p>",
             "sheet": list_(table(["Hive", "Bees"], [["3", "8500"], ["4", "12000"], ["9", "950"], ["11", "20400"]]), 3, 7, {"A": 104, "B": 124, "C": 80}, sort=False, target=[f"{c}{r}" for r in range(2, 6) for c in "AB"], **N),
             "hint": "Put the word Hive and a space in quotation marks, then two zeros: \"Hive \"00. For the bees, start with #,##0.",
             "checks": [looks("A2:A5", ["Hive 03", "Hive 04", "Hive 09", "Hive 11"], "The hives look like Hive 03"), looks("B2:B5", ["8,500 bees", "12,000 bees", "950 bees", "20,400 bees"], "The bees look like 8,500 bees")],
             "solution": ['Format A2:A5: Custom "Hive "00', 'Format B2:B5: Custom #,##0 "bees"']},
            {"type": "code", "title": "Your turn: money in and out",
             "html": "<p>Column B shows the money of a honey stall each day.</p><p>Use <strong>one</strong> format code for <strong>B2:B6</strong>:</p><ul><li>money in looks like <strong>$45.00</strong>;</li><li>money out looks like <strong>-$12.50</strong>;</li><li>zero looks like <strong>Closed</strong>.</li></ul>",
             "sheet": list_(table(["Day", "Money"], [["Mon", "45"], ["Tue", "-12.5"], ["Wed", "0"], ["Thu", "80.25"], ["Fri", "0"]]), 3, 8, W2, sort=False, target=[f"B{r}" for r in range(2, 7)], **N),
             "hint": "You need three sections with a semicolon between them. The second one starts with -$.",
             "checks": [looks("B2:B6", ["$45.00", "-$12.50", "Closed", "$80.25", "Closed"], "Money in, money out and zero all look right")],
             "solution": ['Format B2:B6: Custom $0.00;-$0.00;"Closed"']},
            {"type": "code", "title": "Find the mistake: a total that is too small",
             "html": "<p>There are 6, 10 and 9 jars, but the total says 15. Someone typed the word <strong>jars</strong> in one of the cells.</p><ol><li>Correct that cell.</li><li>Then use a format code, so that all four cells in <strong>B2:B5</strong> look like <strong>6 jars</strong>.</li></ol>",
             "sheet": list_({"A1": "Shelf", "B1": "Honey", "A2": "Top", "B2": "6", "A3": "Middle", "B3": "10 jars", "A4": "Bottom", "B4": "9", "A5": "Total", "B5": "=SUM(B2:B4)"}, 3, 7, W2, sort=False, bold=["A1", "B1", "A5", "B5"], open=["B3"], target=["B3"], **N),
             "hint": "B3 holds text. Type only 10 there. The code is 0 \"jars\".",
             "checks": [val("B3", 10), val("B5", 25, True), looks("B2:B5", ["6 jars", "10 jars", "9 jars", "25 jars"], "All four cells show the word jars")],
             "solution": ["B3: 10", 'Format B2:B5: Custom 0 "jars"']},
        ]})

    # ---------- Lesson 6: Manage Colour Rules ----------
    M = {"cond": True, "adv": ["manage"]}
    riders = [["Asha", "120"], ["Beto", "60"], ["Chen", "35"], ["Dina", "150"], ["Eli", "80"], ["Fay", "20"]]
    raised = list_(table(["Rider", "Raised"], riders), 3, 8, W2, sort=False, cf=cf("B2:B7", ("gt", 50, "yellow"), ("gt", 100, "green")), **M)
    BL = ""
    out.append({
        "id": "manage-colour-rules", "title": "Manage Colour Rules",
        "summary": "See all your conditional formatting rules in one list, put them in the right order and fix them.",
        "steps": [
            {"type": "learn", "title": "Which rule comes first?",
             "html": "<p>Six riders raise money for charity. More than $50 should be yellow, and more than $100 should be green. But nothing is green. Why not?</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Manage Rules</strong>. Look at the order of the two rules.</li><li>Choose the rule for <strong>100</strong>, the second one. Click <strong>Move Up</strong>.</li><li>Click <strong>OK</strong> and look at the sheet.</li></ol>",
             "terms": [term("Rules Manager"), term("Rule order")],
             "image": img("the-top-rule-wins", "The number 120 meets two rules. With over 50 at the top, it is yellow. With over 100 at the top, it is green"),
             "sheet": raised,
             "excel": RULES_BOX,
             "after": "<p>120 is more than 50 <strong>and</strong> more than 100, so both rules want to colour it. The top rule wins. Now 120 and 150 are green, and 60 and 80 are yellow. Excel puts each new rule at the top, so the order depends on which one you made last.</p>",
             "cheat": [{"code": "Conditional Formatting > Manage Rules", "say": "Lists every colour rule, with buttons to edit, delete and move them"}],
             "remember": rem(19, 20)},
            {"type": "quiz", "title": "Predict the result", "ask": "The top rule colours numbers over 10 red. The rule under it colours numbers over 20 green. What colour is 30?",
             "options": ["Red", "Green", "Half red and half green", "No colour"], "answer": 0, "explain": "30 meets both rules. Both change the fill colour, so the higher rule wins."},
            {"type": "learn", "title": "Which cells does it check?",
             "html": "<p>Three new riders joined at the bottom of the list. Hugo raised $140, but his cell has no colour.</p><!--term-->"
                     "<ol><li>Click <strong>Manage Rules</strong> and look at the <strong>Applies to</strong> box.</li><li>Change it to <strong>=$B$2:$B$7</strong>.</li><li>Click <strong>OK</strong>.</li></ol>",
             "terms": [term("Applies to")],
             "image": img("rules-manager-parts", "The Rules Manager box with two rules. Labels show the buttons, the rule, its colours, the Applies to box and the Stop If True tick box"),
             "sheet": list_(table(["Rider", "Raised"], [["Asha", "120"], ["Beto", "60"], ["Chen", "35"], ["Gia", "90"], ["Hugo", "140"], ["Ines", "15"]]), 3, 8, W2, sort=False, cf=cf("B2:B4", ("gt", 100, "green")), **M),
             "excel": APPLY_BOX,
             "after": "<p>The rule checked only B2:B4. Now it checks the whole list, and Hugo is green too. You did not have to make the rule again.</p>",
             "remember": rem(21)},
            {"type": "learn", "title": "Edit and delete",
             "html": "<p>The target has changed. Green now means more than <strong>$130</strong>, and nobody needs the red rule any more.</p>"
                     "<ol><li>Click <strong>Manage Rules</strong>. Choose the red rule and click <strong>Delete Rule</strong>.</li><li>Choose the green rule and click <strong>Edit Rule</strong>. Change 100 to <strong>130</strong>.</li><li>Click <strong>OK</strong>.</li></ol>",
             "sheet": list_(table(["Rider", "Raised"], riders), 3, 8, W2, sort=False, cf=cf("B2:B7", ("lt", 40, "red"), ("gt", 100, "green")), **M),
             "excel": RULES_BOX,
             "after": "<p>Only 150 is green now. Without the red rule, 35 and 20 have no colour. If you delete the wrong rule, click <strong>Undo</strong>.</p>",
             "remember": rem(22)},
            {"type": "learn", "title": "Stop before the next rule",
             "html": "<p>The club colours every promise over $50, so that nobody forgets to collect it. But when the money is paid, the colour should go. The top rule finds the rows with <strong>Yes</strong> and has no format of its own.</p><!--term-->"
                     "<ol><li>Click <strong>Manage Rules</strong>. Tick <strong>Stop If True</strong> for the top rule.</li><li>Click <strong>OK</strong>.</li><li>Change <strong>C6</strong> to <strong>Yes</strong> and look at B6.</li></ol>",
             "terms": [term("Stop If True")],
             "image": img("stop-if-true", "A path with two rules. If the first rule, paid is Yes, is true, Excel stops and adds no colour. If it is not true, Excel checks the second rule, over 50"),
             "sheet": list_(table(["Rider", "Promise", "Paid"], [[a, b, p] for (a, b), p in zip(riders, ("Yes", "No", "No", "Yes", "No", "No"))]), 3, 8, W2, sort=False, open=["C6"],
                            cf=[{"range": "B2:B7", "op": "formula", "v": '=$C2="Yes"', "style": "none"}, {"range": "B2:B7", "op": "gt", "v": 50, "style": "yellow"}], **M | {"adv": ["rules", "manage"]}),
             "excel": STOP_BOX,
             "after": "<p>For Asha and Dina, the top rule is true. Excel stops there and never reaches the yellow rule. When two rules change the fill colour, you do not need this box: the higher rule wins anyway.</p>"},
            {"type": "fill", "ask": "Which part of the Rules Manager do you use?",
             "code": ["A rule misses the last two rows: [[Applies to]]", "Over 50 hides over 100: [[Move Down]]", "The limit is now 80, not 100: [[Edit Rule]]", "Nobody needs this rule: [[Delete Rule]]"], "extra": ["Stop If True", "New Rule"],
             "explain": "If over 50 is above over 100, move over 50 down or move over 100 up. Both give the same order."},
            {"type": "code", "title": "Your turn: three colours in order",
             "html": "<p>These quiz scores need three colours:</p><ul><li>more than <strong>75</strong>: green</li><li>more than <strong>50</strong>: yellow</li><li>more than <strong>25</strong>: red</li></ul><p>The three rules are there, but they are in the wrong order. Correct the order.</p>",
             "sheet": list_(table(["Team", "Score"], [["Owls", "82"], ["Foxes", "55"], ["Bears", "31"], ["Crows", "76"], ["Hares", "20"], ["Otters", "48"]]), 3, 8, W2, sort=False, cf=cf("B2:B7", ("gt", 25, "red"), ("gt", 75, "green"), ("gt", 50, "yellow")), **M),
             "hint": "The strictest rule goes at the top. The rule for 25 is the easiest to meet, so it goes to the bottom.",
             "checks": [rules("The rules are in the order 75, 50, 25", ("B2:B7", "gt", 75, "green"), ("B2:B7", "gt", 50, "yellow"), ("B2:B7", "gt", 25, "red")), coloured("B2:B7", ["green", "yellow", "red", "green", BL, "red"], "Every score has the right colour")],
             "solution": ["Rule 1: move down", "Rule 2: move down"]},
            {"type": "code", "title": "Your turn: tidy an old sheet",
             "html": "<p>This sheet shows how many sandwiches are left. Someone made the rules last year.</p><ol><li>Delete the <strong>green</strong> rule.</li><li>The red rule should colour numbers less than <strong>10</strong>, not less than 5.</li><li>The red rule should check the whole list, <strong>B2:B7</strong>.</li></ol>",
             "sheet": list_(table(["Filling", "Left"], [["Egg", "4"], ["Cheese", "22"], ["Tuna", "8"], ["Salad", "15"], ["Hummus", "9"], ["Jam", "3"]]), 3, 8, W2, sort=False, cf=cf("B2:B7", ("gt", 20, "green")) + cf("B2:B4", ("lt", 5, "red")), **M),
             "hint": "Use Edit Rule for the number and the Applies to box for the cells. Type =$B$2:$B$7.",
             "checks": [rules("There is one rule: less than 10, red, for B2:B7", ("B2:B7", "lt", 10, "red")), coloured("B2:B7", ["red", BL, "red", BL, "red", "red"], "Every number below 10 is red")],
             "solution": ["Rule 1: delete", "Rule 1: less than 10 (red)", "Rule 1: applies to B2:B7"]},
            {"type": "code", "title": "Find the mistake: nothing is red",
             "html": "<p>These are the minutes left on parking tickets. <strong>Less than 30</strong> should be yellow, and <strong>less than 10</strong> should be red. But nothing is red. Find out why and correct it.</p>",
             "sheet": list_(table(["Car", "Minutes"], [["Blue", "25"], ["Black", "6"], ["White", "48"], ["Green", "9"], ["Silver", "14"]]), 3, 7, W2, sort=False, cf=cf("B2:B6", ("lt", 30, "yellow"), ("lt", 10, "red")), **M),
             "hint": "6 is less than 30 and less than 10. Which rule is stricter?",
             "checks": [rules("The rule for less than 10 is at the top", ("B2:B6", "lt", 10, "red"), ("B2:B6", "lt", 30, "yellow")), coloured("B2:B6", ["yellow", "red", BL, "red", "yellow"], "Black and Green are red, and Blue and Silver are yellow")],
             "solution": ["Rule 2: move up"]},
        ]})

    # ---------- Lesson 7: quiz and project ----------
    five, six = JOBS, [*JOBS, NEW_JOB]
    out.append({
        "id": "candle-workshop-jobs", "title": "Quiz and Project: Candle Workshop Jobs",
        "summary": "Check the whole section with a quiz, then build a job list that numbers, totals and colours itself.",
        "steps": [
            {"type": "learn", "title": "Section 1 in a nutshell",
             "html": "<ul><li>A <strong>table</strong> has a name, grows by itself and fills its own formulas.</li><li><strong>Jobs[Total]</strong> is the whole column. <strong>[@Total]</strong> is only this row.</li>"
                     "<li><strong>Fill Series</strong> follows a rule. <strong>Flash Fill</strong> copies an example.</li><li>A <strong>format code</strong> changes the look of a number, not its value.</li><li>In the <strong>Rules Manager</strong>, the top rule comes first.</li></ul>"},
            {"type": "quiz", "ask": "Which formula adds up the whole Hours column of a table called Shifts?",
             "options": ["=SUM(Shifts[Hours])", "=SUM(Shifts[@Hours])", "=SUM([@Hours])", "=Shifts(SUM[Hours])"], "answer": 0, "explain": "The table name comes first, then the column in square brackets. With @, you would get only one row."},
            {"type": "quiz", "ask": "You type a new row just under a table that has a calculated column. What do you need to do about the formula?",
             "options": ["Nothing, because Excel fills it in", "Copy it down from the row above", "Type it again in the new row", "Convert the table to a range first"], "answer": 0, "explain": "The table grows to include the new row, and the calculated column fills in its formula."},
            {"type": "quiz", "ask": "Which settings give the numbers 100, 90, 80, 70?",
             "options": ["Linear, step -10", "Linear, step 10", "Growth, step -10", "Growth, step 0.9"], "answer": 0, "explain": "Each number is 10 less than the one before. That is Linear with a negative step."},
            {"type": "quiz", "ask": "A list of codes changes every day. Why is Flash Fill a bad choice for splitting them?",
             "options": ["Its answers do not change with the data", "It works only with names of people", "It needs a formula in the first cell", "It can fill only ten rows at a time"], "answer": 0, "explain": "Flash Fill types values. When the codes change, the old answers stay."},
            {"type": "quiz", "ask": "A cell holds 0 and has the code 0;-0;\"Sold out\". What do you see?",
             "options": ["Sold out", "0", "-0", "An empty cell"], "answer": 0, "explain": "The third section is for zero, so Excel shows the words in the quotation marks."},
            {"type": "quiz", "ask": "Cells over 200 should be green and cells over 100 should be yellow. Which rule goes at the top?",
             "options": ["Over 200", "Over 100", "The order does not matter", "The one with Stop If True"], "answer": 0, "explain": "Over 200 is stricter. If over 100 were at the top, it would also colour the cells over 200."},
            {"type": "code", "title": "Project, part 1: fill the list",
             "html": "<p><strong>Candle Workshop Jobs.</strong> A small workshop makes candles for shops and parties. This is its list of jobs.</p>"
                     "<ol><li>Fill the job numbers in <strong>A2:A6</strong>. They go from <strong>101</strong> to <strong>105</strong>.</li><li>Fill <strong>C2:C6</strong> with the first names from the Customer column.</li></ol>",
             "sheet": list_({k: v for k, v in jobs(five, first=False).items() if k not in ("A3", "A4", "A5", "A6")}, 6, 8, JOB_W, sort=False, target=["A2", "C2"], fmt=price(five), adv=["series", "flash"]),
             "hint": "Click A2, open Fill > Series and choose Columns, step 1, stop 105. Then type Nina in C2 and use Flash Fill.",
             "checks": [fix(chk("values", "A2:A6", "The job numbers go from 101 to 105", "{got}.", is_=[[n] for n in range(101, 106)])), fix(chk("values", "C2:C6", "Every row has the first name", "{got}.", exact=True, is_=[[x[2]] for x in five]))],
             "solution": ["Fill series A2: Columns, Linear, step 1, stop 105", "C2: Nina", "Flash fill C2"]},
            {"type": "code", "title": "Project, part 2: make it a table",
             "html": "<ol><li>Make the list a table, and name it <strong>Jobs</strong>.</li><li>In <strong>G1</strong>, type the heading <strong>Total</strong>. In <strong>G2</strong>, multiply Quantity by Price each. Use names with <strong>@</strong>.</li>"
                     "<li>In <strong>B9</strong>, add up the whole Total column. Use the name of the table. It should show <strong>340</strong>.</li><li>Add a new job in row 7: <strong>106</strong>, <strong>Theo Lind</strong>, <strong>Theo</strong>, <strong>Tealights</strong>, <strong>800</strong>, <strong>0.08</strong>. Look at B9 again.</li></ol>",
             "sheet": list_(jobs(five) | {"A9": "All jobs"}, 7, 10, JOB_W, fmt=price(five), bold=[f"{c}1" for c in "ABCDEF"] + ["A9"], target=["B9"], sort=True),
             "hint": f"The formula in G2 is {JOB_FX}. Click E2 and F2 while you type, and Excel writes the names. In B9, use SUM with Jobs[Total].",
             "checks": [is_table("The table is called Jobs and covers A1:G7", name="Jobs", box="A1:G7"), uses("G2:G7", "[@Quantity]", "[@[Price each]]"), filled("G2:G7", [[n] for n in TOTALS], "Every job has the right total"),
                        fix(chk("values", "A7:F7", "Row 7 holds the new job", "{got}.", is_=[[106, "Theo Lind", "Theo", "Tealights", 800, 0.08]])), uses("B9", "Jobs[Total]"), val("B9", sum(TOTALS), True)],
             "solution": ["Table A1:F6 as Jobs", "G1: Total", f"G2: {JOB_FX}", "B9: =SUM(Jobs[Total])"] + [f"{c}7: {v}" for c, v in zip("ABCDEF", NEW_JOB)]},
            {"type": "code", "title": "Project, part 3: numbers and colours",
             "html": "<ol><li>Show the job numbers in <strong>A2:A7</strong> like this: <strong>Job 101</strong>. Use a format code.</li>"
                     f"<li>In <strong>G2:G7</strong>, colour totals over <strong>100</strong> green ({GREEN}) and totals over <strong>50</strong> amber ({YELLOW}). Put the rules in the right order.</li></ol>",
             "sheet": tabled(jobs(six, total=True) | {"A9": "All jobs", "B9": "=SUM(Jobs[Total])"}, "A1:G7", name="Jobs", cols=7, rows=10, widths=JOB_W | {"A": 84}, fmt=price(six), bold=["A9"], cond=True, adv=["tables", "codes", "manage"]),
             "hint": "The code is \"Job \"000. For the colours, select G2:G7 and use Greater Than twice. Then look in Manage Rules: over 100 must be at the top.",
             "checks": [looks("A2:A7", [f"Job {n}" for n in range(101, 107)], "The jobs look like Job 101"), coloured("G2:G7", ["yellow", BL, BL, "yellow", "green", "yellow"], "135 is green, and 60, 75 and 64 are amber"),
                        rules("Over 100 is at the top and over 50 is under it", ("G2:G7", "gt", 100, "green"), ("G2:G7", "gt", 50, "yellow"))],
             "solution": ['Format A2:A7: Custom "Job "000', "Highlight G2:G7: greater than 50 (yellow)", "Highlight G2:G7: greater than 100 (green)"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do the whole project again in Excel, on the <strong>Jobs list</strong> sheet.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
        ]})
    return out


def main():
    data = {"lessons": lessons() + more_lessons()}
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
