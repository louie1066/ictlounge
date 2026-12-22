"""Builds content/word-course/section-7.json (Word Basic, Section 7 Tables). Run: python3 scripts/make_word_section7.py
Diagrams: scripts/make_word_diagrams.py. Notes: scripts/make_word_notes7.py. Practice files: scripts/make_word_practice.py 7.

Checked on 22 Dec 2026 against Microsoft support: Insert a table (Insert > Table), Keyboard shortcuts in Word (Tab, Shift + Tab, and Tab at the end of the last
row for a new row), Add or delete table rows and columns (Table Layout > Insert Above, Below, Left, Right; Delete > Delete Columns, Delete Rows, Delete Table;
Select > Select Column, Select Row), Delete a table (Backspace for the whole table; deleting the contents keeps the rows), Add or remove shading in a table
(Table Design > Shading > No Color), Resize a table, column, or row (Table Column Width; AutoFit > AutoFit Contents), Merge or split cells (Table Layout > Merge
Cells, Split Cells), Repeat table header on subsequent pages, Make your Word documents accessible (Table Design > Header Row; merged cells and screen readers).
The nine buttons in Table Layout > Alignment: Microsoft Q&A. Widths of the planets at the equator: NASA planetary fact sheets."""
import json

from make_word_section1 import NO_BLANK, WC, chk, doc, img
from make_word_section5 import styled

# Key word cards and Remember boxes, as Mark approved them (22 Dec 2026)
T = {
    "Table": "Facts set out in rows and columns, so that they are easy to find.",
    "Row": "A line of boxes that goes across a table.",
    "Column": "A line of boxes that goes down a table.",
    "Cell": "One box in a table.",
    "Table grid": "The small squares under Insert &gt; Table. Point at them to choose how many columns and rows you want.",
    "Tab key": "The key that moves the cursor to the next cell.",
    "Table Layout tab": "A tab of tools for rows, columns and cells. It shows only when the cursor is in a table.",
    "Insert Below": "Adds an empty row under the row you are in.",
    "Header row": "The top row of a table. It says what is in each column.",
    "Table Design tab": "A tab of tools that change how a table looks.",
    "Border": "A line around a cell or a table.",
    "Shading": "A colour that fills the background of a cell.",
    "Column width": "How wide a column is.",
    "AutoFit Contents": "Makes each column wide enough for the words in it.",
    "Cell alignment": "Where the text sits in a cell, such as on the left or in the center.",
    "Merge Cells": "Joins two or more cells to make one bigger cell.",
    "Split Cells": "Divides one cell into smaller cells.",
}
REM = {
    1: ["Use a table when each thing has the same kinds of facts, such as a day, a time and a place."],
    2: ["Press Tab to go to the next cell and Shift + Tab to go back.", "Press Tab in the last cell to add a new row."],
    3: ["Click in the table first, then use the Table Layout tab.", "The Delete key empties the cells you select. It does not take the row away."],
    4: ["Give every table a header row.", "Use dark text on light shading, or white text on dark shading."],
    5: ["Make a column wide enough for its longest word.", "Put words on the left and line up numbers on the right."],
    6: ["Merge cells only when you really need to. Merged cells can confuse a screen reader.", "Put the title above the table, not in a merged row."],
}


def term(word):
    return {"word": word, "say": T[word]}


def table(*rows, w=None, head=True, bold=False, shade="", bd="tlbr", right=(), spans=None):
    """A table as the paragraphs of a page: "c" on each cell is its place (readCell in js/word-course.js). rows: lists of words. w: column widths in cm. head: Header Row
    is on. bold and shade: the look of the top row. right: columns (from 1) with their text on the right, below the top row. spans: {(row, column): (rows, columns)},
    counted from 1; the cells they cover are left out of the page."""
    n, spans, out = len(rows[0]), spans or {}, []
    w = w or [round(16 / n, 1)] * n
    gone = {(r + a, c + b) for (r, c), (rs, cs) in spans.items() for a in range(rs) for b in range(cs)} - set(spans)
    for r, row in enumerate(rows, 1):
        for c, t in enumerate(row, 1):
            if (r, c) in gone:
                continue
            rs, cs = spans.get((r, c), (1, 1))
            p = {"t": t, "f": ("al:right " if c in right and r > 1 else "") + "ls:1 sa:0", "c": f"{r - 1},{c - 1},{rs},{cs};{shade if shade and r == 1 else 'none'};{bd}" + (f";{int(head)};{','.join(f'{x:g}' for x in w)}" if r == c == 1 else "")}
            if bold and r == 1 and t:
                p["look"] = "b"
            out.append(p)
    return out


def TB(label, fail, **is_):   # the table on the page is as in is_ (WORD_TABLE_KEYS in generate.py)
    return chk("table", label, f"Your table {{got}}. {fail}", is_=is_)


def cells(*rows, label="The right words are in the right cells", fail="Click that cell and correct it."):
    return TB(label, fail, cells=[list(r) for r in rows])


def lines(*rows):   # the rows of a table in a solution
    return ["| " + " | ".join(r) + " |" for r in rows]


# "In Word" boxes (Microsoft 365 Word for Windows; Mac where it is different)
INSERT = {"path": "Insert > Table", "note": "Point at the squares and click. For a bigger table, click <strong>Insert Table</strong> under the squares and type the numbers. On our page, a new table can have up to 6 columns and 8 rows."}
TABS = {"win": "Tab (next cell), Shift + Tab (the cell before)", "note": "To put a tab space inside a cell, press <kbd>Ctrl</kbd> + <kbd>Tab</kbd>."}
CELLS = {"mouse": "Click in any cell to see the tabs Table Design and Table Layout", "note": "To select a whole table, click the small box with four arrows at its top left corner."}
ROWS = {"path": "Table Layout > Insert Above, Insert Below, Insert Left or Insert Right", "note": "You can also move the pointer to the edge of the table, between two rows or two columns, and click the small plus sign."}
DELETE = {"path": "Table Layout > Delete", "note": "Choose <strong>Delete Columns</strong>, <strong>Delete Rows</strong> or <strong>Delete Table</strong>. You can also select the whole table and press <kbd>Backspace</kbd>."}
HEAD = {"path": "Table Design > Header Row", "note": "In a new table, Header Row usually has a tick already. A long table can go on to a second page. To show the top row there too, click in it and choose <strong>Table Layout</strong> &gt; <strong>Repeat Header Rows</strong>."}
LOOK = {"path": "Table Design > Shading, or Borders", "note": "Click the small arrow beside each button. <strong>No Color</strong> takes the shading away, and <strong>No Border</strong> takes the lines away. Word also has ready-made looks called <strong>Table Styles</strong>."}
WIDTH = {"path": "Table Layout > AutoFit > AutoFit Contents", "mouse": "Drag the line between two columns", "note": "For an exact width, use the <strong>Width</strong> box on the same tab."}
ALIGN = {"path": "Home > Align Right", "win": "Ctrl + R", "mac": "Command + R", "note": "<strong>Table Layout</strong> has nine small alignment buttons too. They can also move text to the top, middle or bottom of a tall cell."}
MERGE = {"path": "Table Layout > Merge Cells", "mouse": "Right-click the selected cells, then click Merge Cells", "note": "If you cannot see Merge Cells, check that you selected more than one cell."}
SPLIT = {"path": "Table Layout > Split Cells", "note": "Word asks how many columns and rows you want. It can split any cell. On our page, Split Cells only takes a merged cell apart again."}

SEL = "drag from the first cell to the last one, or click <strong>Select</strong>"
WEEK = [("Time", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"), ("8:00", "Breakfast club", "", "Breakfast club", "", ""), ("9:00", "Maths", "English", "Science", "Maths", "History"),
        ("10:00", "Art", "Maths", "English", "Science", "Music"), ("11:00", "English", "Sport", "Maths", "English", "Science")]
LAST = ("12:00", "Lunch", "Lunch", "Lunch", "Lunch", "Lunch")
WEEK_END = [WEEK[0], *WEEK[2:], LAST]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    PETS = [("Pet", "Age", "Food"), ("Rabbit", "3", "Hay"), ("Parrot", "12", "Seeds"), ("Cat", "7", "Fish")]
    BUS = [("Stop", "First bus", "Next bus"), ("Park", "9:10", "9:40"), ("Museum", "9:25", "9:55")]
    out.append({
        "id": "when-a-table-helps", "title": "When a Table Helps",
        "summary": "See what a table is, name its parts, and decide when to use one.",
        "steps": [
            {"type": "learn", "title": "Facts in a grid",
             "html": "<p>Some facts are hard to read in sentences. A <strong>table</strong> puts them in a grid.</p><!--term-->"
                     "<p>Try it: read the sentence, then look at the table. When does the art club meet?</p>",
             "terms": [term("Table")], "image": img("when-a-table-helps"),
             "doc": doc("Chess is on Monday in Room 4, art is on Tuesday in Room 12, and drama is on Friday in the hall.", *table(("Club", "Day", "Room"), ("Chess", "Monday", "4"), ("Art", "Tuesday", "12"), ("Drama", "Friday", "Hall")), ""),
             "after": "<p>Art is on Tuesday. In the table, you go to <strong>Art</strong> and look across. You do not have to read about the other clubs.</p>",
             "word": CELLS, "cheat": [{"code": "Table", "say": "Facts in rows and columns"}]},
            {"type": "quiz", "ask": "Which of these is best in a table?",
             "options": ["The price and size of five tents", "A letter to your aunt", "A story about a storm", "The rules of a club, one by one"],
             "answer": 0, "explain": "Every tent has the same kinds of facts: a price and a size. A letter and a story need paragraphs, and rules need a list."},
            {"type": "learn", "title": "Rows, columns and cells",
             "html": "<p>A table has three parts with their own names.</p><!--term--><!--term--><!--term-->"
                     "<p>Try it: click the cell with the age of the <strong>parrot</strong>. Change <strong>12</strong> to <strong>13</strong>.</p>",
             "terms": [term("Row"), term("Column"), term("Cell")], "image": img("parts-of-a-table"),
             "doc": doc(*table(*PETS), ""),
             "after": "<p>Only one cell changed. The number is in the row <strong>Parrot</strong> and in the column <strong>Age</strong>, so everyone knows what it means.</p>",
             "word": CELLS, "cheat": [{"code": "Row", "say": "Goes across"}, {"code": "Column", "say": "Goes down"}, {"code": "Cell", "say": "One box"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You look in the row Museum and the column First bus. What do you find?",
             "doc": doc(*table(*BUS)), "options": ["9:25", "9:10", "9:55", "9:40"],
             "answer": 0, "explain": "Go to Museum and look across. Stop under First bus. That cell says 9:25."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["A [[row]] goes across.", "A [[column]] goes down.", "One box is a [[cell]]."],
             "extra": ["page", "ribbon"],
             "explain": "You need these three words for nearly every table tool in Word."},
            {"type": "code", "title": "Find the mistake: times lined up with spaces",
             "html": "<p>Somebody used rows of spaces to make columns, and they do not line up. The empty table is the right place for these times.</p>"
                     "<ol><li>Type the facts about <strong>Park</strong> and <strong>Museum</strong> in the table.</li><li>Delete the two lines with spaces.</li></ol>",
             "doc": doc(styled("Bus Times", "h1"), "Park        9:10      9:40", "Museum     9:25       9:55", *table(BUS[0], ("", "", ""), ("", "", "")), "", tools=["select"]),
             "hint": "Click the empty cell under Stop and type Park. Press Tab to go to the next cell. At the end, select the two lines with spaces and press Delete.",
             "checks": [cells(*BUS, fail="Read the line with spaces again, then type the word or time in that cell."),
                        chk("no_space_padding", "The lines with rows of spaces are gone", "{got} line(s) still have rows of spaces. Select them and press Delete."),
                        chk("text", "The heading is still there", "The first line should say Bus Times. It says {got}.", para=1, is_="Bus Times")],
             "solution": ["Bus Times", *lines(*BUS), ""]},
            {"type": "code", "title": "Your turn: three pets",
             "html": "<p>Put these facts in the table:</p><ul><li>Pepper is 2 years old and eats seeds.</li><li>Biscuit is 9 years old and eats meat.</li><li>Olive is 4 years old and eats hay.</li></ul>",
             "doc": doc(styled("Our Pets", "h1"), *table(("Name", "Age", "Food"), ("Pepper", "", ""), ("Biscuit", "", ""), ("Olive", "", "")), ""),
             "hint": "Find the row Pepper and the column Age, and type 2. Press Tab and type seeds. Then do the next row.",
             "checks": [cells(("Name", "Age", "Food"), ("Pepper", "2", "seeds"), ("Biscuit", "9", "meat"), ("Olive", "4", "hay"), label="Each fact is in the right cell", fail="Look at the row and the column of that cell.")],
             "solution": ["Our Pets", *lines(("Name", "Age", "Food"), ("Pepper", "2", "Seeds"), ("Biscuit", "9", "Meat"), ("Olive", "4", "Hay")), ""]},
        ]})

    # ---------- Lesson 2 ----------
    SHOP = [("Item", "How many"), ("Apples", "6"), ("Lemons", "3"), ("Bread", "1")]
    PICNIC = [("Name", "Food", "Drink"), ("Omar", "Rice salad", "Lemonade"), ("Lena", "Fruit", "Water"), ("Jun", "Sandwiches", "Apple juice")]
    out.append({
        "id": "insert-a-table", "title": "Insert a Table and Move With Tab",
        "summary": "Put a new table on the page and fill it in with the keyboard.",
        "steps": [
            {"type": "learn", "title": "Insert a table",
             "html": "<p>To make a table, you say how many columns and rows it has.</p><!--term-->"
                     "<ol><li>Click the empty line under <strong>My Films</strong>.</li><li>Click <strong>Table</strong>.</li><li>Point at the squares until you see <strong>2x3 Table</strong>, then click. On a phone, type the two numbers.</li></ol>",
             "terms": [term("Table grid")], "image": img("insert-a-table-grid"),
             "doc": doc(styled("My Films", "h1"), "", "Ask me about any of them!", tools=["table"]),
             "after": "<p>The table has 2 columns and 3 rows. Word says the columns first. The cursor is in the first cell, ready for you to type.</p>",
             "word": INSERT, "cheat": [{"code": "Insert > Table", "say": "Puts a table at the cursor"}]},
            {"type": "quiz", "ask": "You choose 4x2 Table. What do you get?",
             "options": ["4 columns and 2 rows", "4 rows and 2 columns", "4 tables with 2 cells", "2 tables with 4 cells"],
             "answer": 0, "explain": "The number of columns comes first, then the number of rows."},
            {"type": "learn", "title": "Tab from cell to cell",
             "html": "<p>You do not need the mouse to fill in a table.</p><!--term-->"
                     "<p>Try it: click after <strong>Name</strong> and press <kbd>Tab</kbd>. Type <strong>Birthday</strong>. Go on with <kbd>Tab</kbd> until you are in the last cell. Then press <kbd>Tab</kbd> once more. On a phone, use the Tab button under the page.</p>",
             "terms": [term("Tab key")], "image": img("tab-between-cells"),
             "doc": doc(*table(("Name", ""), ("Ivo", "3 May"), ("Sana", "9 July")), ""),
             "after": "<p>After the last cell, <kbd>Tab</kbd> made a new row. So you can start with a small table and let it grow.</p>",
             "word": TABS, "cheat": [{"code": "Tab", "say": "Next cell. In the last cell: a new row"}, {"code": "Shift + Tab", "say": "The cell before"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is in the cell 1, at the bottom right. You press Tab. What happens?",
             "doc": doc(*table(*SHOP)), "options": ["A new empty row comes at the bottom", "The cursor goes back to Item", "The cursor leaves the table", "A new column comes on the right"],
             "answer": 0, "explain": "It is the last cell of the table. There, Tab makes a new row, and you can go on typing."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Click [[Insert]], then Table.", "2. Point at the [[squares]].", "3. Type, then press [[Tab]]."],
             "extra": ["Enter", "Home"],
             "explain": "Tab moves on. Enter only starts a new line inside the same cell."},
            {"type": "code", "title": "Find the mistake: words in the wrong cells",
             "html": "<p>This shopping table is mixed up. The left column should have only things to buy, and the right column only numbers.</p><p>We need <strong>6 apples</strong>, <strong>3 lemons</strong> and <strong>1 bread</strong>. Correct the table.</p>",
             "doc": doc(styled("Shopping", "h1"), *table(SHOP[0], ("Apples", "6"), ("3", "Lemons"), ("Bread 1", "")), ""),
             "hint": "Press Tab to go to a cell. Its words are selected, so you can type over them at once.",
             "checks": [cells(*SHOP), TB("The table still has 4 rows and 2 columns", "Click Undo, or Reset page.", rows=4, cols=2)],
             "solution": ["Shopping", *lines(*SHOP), ""]},
            {"type": "code", "title": "Your turn: who brings what?",
             "html": "<p>Make a table for a picnic, on the empty line under <strong>Picnic</strong>.</p><ol><li>Insert a table with <strong>3 columns</strong> and <strong>4 rows</strong>.</li><li>Type <strong>Name</strong>, <strong>Food</strong> and <strong>Drink</strong> in the top row.</li>"
                     "<li>Fill in the other rows:<ul><li>Omar: rice salad, lemonade</li><li>Lena: fruit, water</li><li>Jun: sandwiches, apple juice</li></ul></li></ol>",
             "doc": doc(styled("Picnic", "h1"), "", "We meet at the lake at noon.", tools=["table"]),
             "hint": "Click the empty line. Click Table and choose 3x4. Type Name, press Tab, type Food, press Tab, and so on.",
             "checks": [TB("The table has 3 columns and 4 rows", "Undo and try again, or press Tab in the last cell to add a row.", cols=3, rows=4), cells(*PICNIC, label="Every cell has the right words"),
                        TB("The table is under the heading", "Click the empty line under Picnic before you insert it.", after=1)],
             "solution": ["Picnic", *lines(*PICNIC), "We meet at the lake at noon."]},
        ]})

    # ---------- Lesson 3 ----------
    FOOT = [("Team", "Goals"), ("Foxes", "3"), ("Bears", "2"), ("Owls", "1")]
    BOOKS = [("Book", "Pages"), ("Owl Street", "142"), ("The Glass Garden", "210"), ("Night Train North", "188")]
    READ = [("Book", "Pages", "Stars"), ("Owl Street", "142", "4"), ("Night Train North", "188", "5"), ("Seven Small Boats", "96", "3")]
    out.append({
        "id": "add-and-delete-rows-and-columns", "title": "Add and Delete Rows and Columns",
        "summary": "Change the size of a table after you have made it.",
        "steps": [
            {"type": "learn", "title": "Add a row or a column",
             "html": "<p>Click in the table, and Word shows two more tabs. This one has the tools you need now.</p><!--term--><!--term-->"
                     "<p>Try it: click <strong>Tuesday</strong> and click <strong>Insert Below</strong>. Type <strong>Wednesday</strong>. Then try <strong>Insert Right</strong>.</p>",
             "terms": [term("Table Layout tab"), term("Insert Below")], "image": img("insert-rows-and-columns"),
             "doc": doc(*table(("Day", "Job"), ("Monday", "Water the plants"), ("Tuesday", "Wash the car"), ("Thursday", "Clean the fish tank")), "", tools=["rows"]),
             "after": "<p>The new row went under the row with the cursor. The new column went to the right of it. The other columns became narrower to make room.</p>",
             "word": ROWS, "cheat": [{"code": "Insert Above / Below", "say": "Adds a row"}, {"code": "Insert Left / Right", "say": "Adds a column"}]},
            {"type": "quiz", "ask": "Your list goes from A to Z. You need a new row between Ben and Dina. What do you do?",
             "options": ["Click Ben and choose Insert Below", "Click Ben and choose Insert Above", "Click Dina and choose Insert Below", "Press Tab in the last cell"],
             "answer": 0, "explain": "Insert Below puts the row right under Ben, so it is above Dina. Tab in the last cell adds a row only at the bottom."},
            {"type": "learn", "title": "Delete the words, or the row?",
             "html": "<p>The <kbd>Delete</kbd> key and <strong>Delete Rows</strong> do different jobs.</p>"
                     "<ol><li>Click <strong>Owls</strong>. Click <strong>Select</strong>, then <strong>Select Row</strong>.</li><li>Press <kbd>Delete</kbd>. What is left?</li><li>Now click <strong>Delete</strong> on the Table Layout row, then <strong>Delete Rows</strong>.</li></ol>",
             "image": img("delete-key-or-delete-rows"),
             "doc": doc(*table(("Team", "Goals"), ("Foxes", "3"), ("Owls", "1"), ("Bears", "2")), "", tools=["rows"]),
             "after": "<p>First, only the words went, and an empty row stayed. <strong>Delete Rows</strong> took the row away too.</p>",
             "word": DELETE, "cheat": [{"code": "Delete key", "say": "Empties the selected cells"}, {"code": "Table Layout > Delete", "say": "Takes away rows, columns or the table"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select the row Bears and press the Delete key. How many rows does the table have now?",
             "doc": doc(*table(*FOOT)), "options": ["4 rows, and one is empty", "3 rows", "3 rows, and one is empty", "No rows, because the table is gone"],
             "answer": 0, "explain": "The Delete key takes only the words. The row stays, so there are still 4 rows."},
            {"type": "fill", "ask": "Which tool do you need?",
             "code": ["A new row under this one:", "[[Insert Below]]", "Take a whole column away:", "[[Delete Columns]]", "Only empty the cells:", "[[Delete key]]"],
             "extra": ["Insert Left"],
             "explain": "Click in the right row or column first. The tools start from there."},
            {"type": "code", "title": "Find the mistake: an extra team",
             "html": "<p>Two things are wrong with this table of football results: it has an <strong>empty row</strong>, and the <strong>Foxes</strong> are in it twice.</p><p>Delete the two rows that should not be there.</p>",
             "doc": doc(styled("Results", "h1"), *table(FOOT[0], FOOT[1], ("", ""), FOOT[2], ("Foxes", "3"), FOOT[3]), "", tools=["rows"]),
             "hint": "Click in the empty row. Click Delete, then Delete Rows. Do the same with the second row for the Foxes.",
             "checks": [TB("There are no empty rows", "Click in the empty row, then click Delete and Delete Rows.", full=True), TB("The table has 4 rows", "It should have the header row and three teams.", rows=4), cells(*FOOT, label="Each team is there once", fail="Click Undo if you deleted the wrong row.")],
             "solution": ["Results", *lines(*FOOT), "", "[Delete row 3]", "[Delete row 4]"]},
            {"type": "code", "title": "Your turn: a reading log",
             "html": "<p>Bring this reading log up to date.</p><ol><li>Delete the row for <strong>The Glass Garden</strong>.</li><li>Add a row at the end: <strong>Seven Small Boats</strong>, <strong>96</strong> pages.</li>"
                     "<li>Add a column on the right with the heading <strong>Stars</strong>. Give Owl Street <strong>4</strong>, Night Train North <strong>5</strong> and Seven Small Boats <strong>3</strong>.</li></ol>",
             "doc": doc(styled("My Reading Log", "h1"), *table(*BOOKS), "", tools=["rows"]),
             "hint": "Click The Glass Garden, click Delete, then Delete Rows. Click Night Train North and click Insert Below. Then click Pages and click Insert Right.",
             "checks": [TB("The Glass Garden is gone", "Click in that row, then click Delete and Delete Rows.", lacks=["The Glass Garden"]), TB("The table has 4 rows and 3 columns", "Check that there is one new row and one new column, and no empty ones.", rows=4, cols=3), cells(*READ)],
             "solution": ["My Reading Log", *lines(*READ), "", "[Delete row 3]", "[Insert row below row 3]", "[Insert column right of column 2]"]},
        ]})

    # ---------- Lesson 4 ----------
    SNACK = [("Snack", "Price"), ("Soup", "3.00"), ("Toast", "1.50"), ("Fruit", "1.00")]
    POOL = [("Ticket", "Weekday", "Weekend"), ("Child", "2.50", "3.00"), ("Adult", "5.00", "6.00"), ("Family", "12.00", "14.00")]
    out.append({
        "id": "header-row-borders-and-shading", "title": "Header Row, Borders and Shading",
        "summary": "Tell the reader what each column means, and make the table easy to read.",
        "steps": [
            {"type": "learn", "title": "Give the columns names",
             "html": "<p>Without names, the reader has to guess what the numbers mean. The top row gives each column its name.</p><!--term--><!--term-->"
                     "<ol><li>Click in the table. On the <strong>Table Design</strong> row, switch on <strong>Header Row</strong>.</li><li>Select the top row: " + SEL + " &gt; <strong>Select Row</strong>.</li><li>Click <strong>B</strong> for bold.</li></ol>",
             "terms": [term("Header row"), term("Table Design tab")], "image": img("a-header-row"),
             "doc": doc(*table(("Tree", "Height (m)", "Age"), ("Oak", "20", "150"), ("Birch", "15", "60"), head=False), "", tools=["design", "biu"]),
             "after": "<p><strong>Header Row</strong> did not change how this plain table looks. It tells Word which row is the header, and a screen reader can use that. The bold text is for the people who can see the table.</p>",
             "word": HEAD, "cheat": [{"code": "Table Design > Header Row", "say": "Makes the top row the header"}]},
            {"type": "quiz", "ask": "Why does a table need a header row?",
             "options": ["It says what is in each column", "It makes the table wider", "It counts the rows", "It stops other people changing it"],
             "answer": 0, "explain": "Without it, a number such as 20 could mean metres, years or money."},
            {"type": "learn", "title": "Lines and colours",
             "html": "<p>A new table has lines around every cell. You can change them, and you can put a colour behind the words.</p><!--term--><!--term-->"
                     "<ol><li>Select the top row. Click <strong>Shading</strong> and choose <strong>Light Blue</strong>.</li><li>Try <strong>Blue</strong>. Can you still read the words?</li><li>Click <strong>Select</strong> &gt; <strong>Select Table</strong>. Click <strong>Borders</strong> and try <strong>No Border</strong>, then <strong>All Borders</strong>.</li></ol>",
             "terms": [term("Border"), term("Shading")], "image": img("shading-and-contrast"),
             "doc": doc(*table(*SNACK, bold=True), "", tools=["design", "colour"]),
             "after": "<p>Black on <strong>Blue</strong> is hard to read. <strong>Light Blue</strong> is fine. On our page, a table with no borders has dotted lines, so that you can still see the cells. They do not print.</p>",
             "word": LOOK, "cheat": [{"code": "Table Design > Shading", "say": "Colours the background of cells"}, {"code": "Table Design > Borders", "say": "Adds or takes away lines"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "The whole table is selected. You choose Borders, then No Border. What happens to the words?",
             "doc": doc(*table(*SNACK, bold=True, shade="lightblue")), "options": ["They stay in the same places", "They become one paragraph", "They disappear", "They move to a new page"],
             "answer": 0, "explain": "Only the lines go. The words are still in cells, in the same rows and columns."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["The [[header]] row names the", "columns. [[Shading]] is a colour", "behind the words. A [[border]]", "is a line around a cell."],
             "extra": ["highlight", "cursor"],
             "explain": "All three are on the Table Design tab."},
            {"type": "code", "title": "Find the mistake: a top row nobody can read",
             "html": "<p>The top row of this price table has black text on <strong>Blue</strong> shading, and Header Row is switched off.</p><ul><li>Make the top row easy to read: choose light shading, or make the text <strong>White</strong>.</li><li>Switch on <strong>Header Row</strong>.</li></ul>",
             "doc": doc(styled("Snack Bar", "h1"), *table(*SNACK, bold=True, shade="blue", head=False), "", tools=["design", "colour"]),
             "hint": "Select the top row. Click Shading and choose Light Blue. Then click Header Row.",
             "checks": [chk("contrast", "Every word is easy to read", "This word is hard to read: {got}. Choose lighter shading, or white text."), TB("Header Row is on", "Click in the table, then click Header Row.", head=True), cells(*SNACK, label="The words have not changed")],
             "solution": ["Snack Bar", *lines(*SNACK), "", "[Row 1: Light Blue shading]", "[Header Row on]"]},
            {"type": "code", "title": "Your turn: swimming pool prices",
             "html": "<p>This table has no lines, and its top row looks like all the others. Make it easy to read.</p><ol><li>Switch on <strong>Header Row</strong>.</li><li>Make the top row <strong>bold</strong> and give it <strong>shading</strong>. Choose a colour that is easy to read.</li><li>Give the whole table <strong>All Borders</strong>.</li></ol>",
             "doc": doc(styled("Pool Prices", "h1"), *table(*POOL, head=False, bd=""), "", tools=["design", "biu", "colour"]),
             "hint": "Select the top row with Select, then Select Row. Click B, then Shading. Next click Select, then Select Table, then Borders and All Borders.",
             "checks": [TB("Header Row is on", "Click in the table, then click Header Row.", head=True), TB("The top row is bold", "Select the top row, then click B.", head_look={"bold": True}), TB("The top row has shading", "Select the top row, then click Shading.", head_shaded=True),
                        TB("Only the top row has shading", "Select the other rows and choose No Color.", body_shaded=False), chk("contrast", "Every word is easy to read", "This word is hard to read: {got}. Choose lighter shading, or white text."), TB("Every cell has lines around it", "Select the whole table, then click Borders and All Borders.", borders="all")],
             "solution": ["Pool Prices", *lines(*POOL), "", "[Header Row on]", "[Row 1: Bold, Light Green shading]", "[Table: All Borders]"]},
        ]})

    # ---------- Lesson 5 ----------
    SUBJ = [("Subject", "Teacher", "Room"), ("Mathematics", "Ms Silva", "7"), ("Geography", "Mr Okoro", "12"), ("Photography", "Mr Lind", "3")]
    PLANET = [("Planet", "Width (km)"), ("Mercury", "4,879"), ("Earth", "12,756"), ("Mars", "6,792"), ("Jupiter", "142,984")]
    TOWNS = [("Town", "People"), ("Ashby", "950"), ("Lowmere", "12,400"), ("Port Hale", "3,075")]
    out.append({
        "id": "column-width-and-alignment", "title": "Column Width and Text Alignment",
        "summary": "Give every word enough room, and line up numbers so that they are easy to compare.",
        "steps": [
            {"type": "learn", "title": "Wide enough for the words",
             "html": "<p>In a new table, all the columns have the same width. That is often wrong for your words.</p><!--term--><!--term-->"
                     "<p>Try it: click in the first column. Type <strong>5</strong> in the <strong>Width</strong> box and press <kbd>Enter</kbd>. Then click <strong>AutoFit Contents</strong>. With a mouse, you can also drag the line between two columns.</p>",
             "terms": [term("Column width"), term("AutoFit Contents")], "image": img("make-a-column-wider"),
             "doc": doc(*table(*SUBJ, w=[1.6, 7, 7.4], bold=True), "", tools=["width"]),
             "after": "<p>Now every subject is on one line, and the column for the room is small, because it needs only a little space.</p>",
             "word": WIDTH, "cheat": [{"code": "AutoFit Contents", "say": "Makes each column fit its words"}, {"code": "Width", "say": "Sets an exact width in cm"}]},
            {"type": "quiz", "ask": "The word Photography breaks in two in its cell. What is the best way to correct it?",
             "options": ["Make the column wider", "Press Enter in the middle of the word", "Use a very small font size", "Delete some of the letters"],
             "answer": 0, "explain": "The column is too narrow for the word. Drag its line, type a bigger width, or click AutoFit Contents."},
            {"type": "learn", "title": "Words left, numbers right",
             "html": "<p>The align buttons you know from Section 4 work in cells too.</p><!--term-->"
                     "<p>Try it: click <strong>950</strong> and drag down to <strong>3,075</strong>, so that the three numbers are selected. Then click <strong>Align Right</strong>.</p>",
             "terms": [term("Cell alignment")], "image": img("words-left-numbers-right"),
             "doc": doc(*table(*TOWNS, w=[5, 4], bold=True), "", tools=["align", "width"]),
             "after": "<p>Now the ones are under the ones and the tens are under the tens. You can see which number is the biggest without reading them all.</p>",
             "word": ALIGN, "cheat": [{"code": "Ctrl + R", "say": "Moves the text in selected cells to the right"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select the four numbers and click Align Right. What changes?",
             "doc": doc(*table(*PLANET, w=[4, 5], bold=True)), "options": ["The numbers move to the right side of their cells", "The column moves to the right", "The whole table moves to the right", "The numbers get smaller"],
             "answer": 0, "explain": "Alignment moves the text inside each cell. The cells and the table stay where they are."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["Put words on the [[left]].", "Line up numbers on the [[right]].", "[[AutoFit]] Contents makes each", "column fit its words."],
             "extra": ["top", "Merge"],
             "explain": "Numbers on the right are easy to compare, because their ends line up."},
            {"type": "code", "title": "Find the mistake: broken words",
             "html": "<p>The first column is so narrow that the subjects break in two. The last column is much too wide.</p><p>Correct the widths, so that every word fits on one line in its cell. The <strong>Room</strong> column should be <strong>4 cm</strong> wide or less.</p>",
             "doc": doc(styled("Lessons", "h1"), *table(*SUBJ, w=[1.8, 1.7, 12.5], bold=True), "", tools=["width"]),
             "hint": "Click in the table and click AutoFit Contents. You can also click in a column and type a number in the Width box.",
             "checks": [TB("Every word fits in its column", "Make that column wider, or click AutoFit Contents.", fits=True), TB("The Room column is 4 cm wide or less", "Click in that column and type a smaller number in the Width box.", width={"3": [1, 4]}), cells(*SUBJ, label="The words have not changed")],
             "solution": ["Lessons", *lines(*SUBJ), "", "[Table: AutoFit Contents]"]},
            {"type": "code", "title": "Your turn: planet facts",
             "html": "<p>Help the reader to compare these planets.</p><ol><li>Make the first column wide enough for its words.</li><li>Select the four numbers and move them to the <strong>right</strong>.</li><li>Leave the names of the planets on the left.</li></ol>",
             "doc": doc(styled("Planets", "h1"), *table(*PLANET, w=[1.4, 6], bold=True), "The numbers are the widths of the planets at the middle.", tools=["align", "width"]),
             "hint": "Click Mercury and type 3 in the Width box. Then drag from 4,879 to 142,984 and click Align Right.",
             "checks": [TB("Every word fits in its column", "Make that column wider, or click AutoFit Contents.", fits=True), TB("The numbers are on the right", "Select the four numbers, then click Align Right.", align={"2": "right"}), TB("The names are on the left", "Select the names, then click Align Left.", align={"1": "left"}), cells(*PLANET, label="The words have not changed")],
             "solution": ["Planets", *lines(*PLANET), "The numbers are the widths of the planets at the middle.", "[Column 1: 3 cm wide]", *[f"[Cell row {r}, column 2: Align Right]" for r in (2, 3, 4, 5)]]},
        ]})

    # ---------- Lesson 6 ----------
    DAY = [("Time", "Monday", "Tuesday", "Wednesday"), ("10:00", "Painting", "Football", "Cooking"), ("12:00", "Lunch", "", ""), ("13:00", "Swimming", "Music", "Games")]
    PLANTS = [("Plant", "Monday", "Friday"), ("Fern", "Yes", "Yes"), ("Cactus", "No", "Yes"), ("Mint", "Yes", "Yes")]
    out.append({
        "id": "merge-and-split-cells", "title": "Merge Cells, and When Not To",
        "summary": "Join cells for something that is the same across a row, and know when it causes trouble.",
        "steps": [
            {"type": "learn", "title": "One big cell",
             "html": "<p>Lunch is at the same time every day. You can say it once, in one big cell.</p><!--term--><!--term-->"
                     "<ol><li>Click <strong>Lunch</strong> and drag to the end of that row, so that three cells are selected.</li><li>Click <strong>Merge Cells</strong>.</li><li>Now click <strong>Split Cells</strong>.</li></ol><p>On a phone, tap <strong>Lunch</strong>. Then tap <strong>Select</strong> and <strong>Add the cell on the right</strong>, two times.</p>",
             "terms": [term("Merge Cells"), term("Split Cells")], "image": img("merge-and-split-cells"),
             "doc": doc(*table(*DAY), "", tools=["merge", "align"]),
             "after": "<p>Three cells became one, and then three again. The word <strong>Lunch</strong> stayed in the first cell.</p>",
             "word": MERGE, "cheat": [{"code": "Table Layout > Merge Cells", "say": "Makes one cell from the selected cells"}, {"code": "Table Layout > Split Cells", "say": "Makes smaller cells from one cell"}]},
            {"type": "quiz", "ask": "Merge Cells does not work. The cursor is in one cell. What did you forget?",
             "options": ["To select two or more cells", "To save the document", "To switch on Header Row", "To delete the borders"],
             "answer": 0, "explain": "One cell cannot be merged with nothing. Drag across the cells first, so that they are all selected."},
            {"type": "learn", "title": "When not to merge",
             "html": "<p>A merged cell can look good, but it causes trouble:</p><ul><li>A <strong>screen reader</strong> counts the cells. After a merged cell, it can lose its place.</li><li>It is harder to add or delete a column later.</li></ul>"
                     "<p>This table has its title in a merged row. Try it: click at the start of <strong>Club Times</strong> and press <kbd>Enter</kbd>. Type the title on the new line above the table. Then click in the merged row and choose <strong>Delete</strong> &gt; <strong>Delete Rows</strong>.</p>",
             "image": img("title-above-the-table"),
             "doc": doc(*table(("Club Times", ""), ("Club", "Time"), ("Chess", "4:00"), ("Art", "5:30"), spans={(1, 1): (1, 2)}), "", tools=["merge", "rows"]),
             "after": "<p>Now the title is above the table, and the top row is a real header row: <strong>Club</strong> and <strong>Time</strong>.</p>",
             "word": SPLIT, "cheat": [{"code": "Title above the table", "say": "Better than a merged top row"}], "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "You select Lunch and the two empty cells beside it, and click Merge Cells. How many cells does that row have now?",
             "doc": doc(*table(*DAY)), "options": ["2", "1", "3", "4"],
             "answer": 0, "explain": "The row had 4 cells. Three of them became one, and 12:00 still has its own cell. So there are 2."},
            {"type": "quiz", "ask": "The best place for the title of a table is a merged cell in the top row.",
             "options": ["True", "False"], "answer": 1, "explain": "False. Put the title on its own line above the table. Then the top row can be a real header row."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["[[Merge]] Cells joins cells.", "[[Split]] Cells divides a cell.", "Put the title [[above]] the table."],
             "extra": ["Delete", "inside"],
             "explain": "Merge only when it really helps the reader."},
            {"type": "code", "title": "Find the mistake: two plants in one cell",
             "html": "<p>Somebody merged the cells for <strong>Cactus</strong> and <strong>Mint</strong>. Now it is hard to see which row belongs to which plant.</p><ul><li>Split the merged cell.</li><li>Leave <strong>Cactus</strong> in the first cell, and type <strong>Mint</strong> in the cell under it.</li></ul>",
             "doc": doc(styled("Watering Plan", "h1"), *table(PLANTS[0], PLANTS[1], ("Cactus\nMint", "No", "Yes"), ("", "Yes", "Yes"), spans={(3, 1): (2, 1)}, bold=True), "", tools=["merge"]),
             "hint": "Click Cactus and click Split Cells. Delete the word Mint from the first cell. Then click the empty cell below it and type Mint.",
             "checks": [TB("No cells are merged", "Click in that cell, then click Split Cells.", merged=[]), cells(*PLANTS, label="Each plant has its own row")],
             "solution": ["Watering Plan", *lines(*PLANTS), "", "[Split row 3, column 1]"]},
            {"type": "code", "title": "Your turn: a holiday club plan",
             "html": "<p>Lunch is at 12:00 on all three days.</p><ol><li>Merge the three cells for <strong>lunch</strong>, under Monday, Tuesday and Wednesday.</li><li>Put the word <strong>Lunch</strong> in the <strong>centre</strong> of the big cell.</li><li>Do not merge any other cells.</li></ol>",
             "doc": doc(styled("Holiday Club", "h1"), *table(*DAY, bold=True), "Bring a towel on Monday.", tools=["merge", "align"]),
             "hint": "Drag from Lunch to the last cell in that row. Click Merge Cells. The cursor is in the big cell, so click Center.",
             "checks": [TB("Only the three lunch cells are merged", "Merge the cells under Monday, Tuesday and Wednesday in the row 12:00, and no others.", merged=[[3, 2, 1, 3]]), TB("Lunch is still there, and so are the other words", "Click Undo to bring words back.", has=[t for r in DAY for t in r if t]),
                        TB("Lunch is in the centre", "Click Lunch, then click Center.", cell_align=[3, 2, "center"])],
             "solution": ["Holiday Club", *lines(DAY[0], DAY[1], DAY[2][:2], DAY[3]), "Bring a towel on Monday.", "[Merge row 3, columns 2-4]", "[Cell row 3, column 2: Center]"]},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-7-quiz-and-project", "title": "Quiz and Project: Weekly Timetable",
        "summary": "Check what you know about tables, then finish a timetable for a week at school.",
        "steps": [
            {"type": "learn", "title": "Section 7 in a nutshell",
             "html": "<ul><li>A table has <strong>rows</strong>, <strong>columns</strong> and <strong>cells</strong>.</li><li><strong>Insert</strong> &gt; <strong>Table</strong> makes one. <kbd>Tab</kbd> goes to the next cell.</li><li><strong>Table Layout</strong> adds and deletes rows and columns, sets widths and merges cells.</li>"
                     "<li><strong>Table Design</strong> has Header Row, Shading and Borders.</li><li>Words go on the left, numbers on the right.</li><li>Merge only when you really need to, and put the title above the table.</li></ul>"},
            {"type": "quiz", "ask": "You want to show the day, time and room of six clubs. What is the best way?",
             "options": ["A table", "One long paragraph", "A numbered list", "Six headings"],
             "answer": 0, "explain": "Each club has the same kinds of facts: a day, a time and a room. That is a job for a table."},
            {"type": "quiz", "ask": "The Table Layout tab is missing. What do you do?",
             "options": ["Click in the table", "Save the document", "Click the View tab", "Insert a picture"],
             "answer": 0, "explain": "The table tabs show only when the cursor is in a table."},
            {"type": "quiz", "ask": "You are in the last cell of a table and need one more row. What is the quickest way?",
             "options": ["Press Tab", "Press Enter", "Press Shift + Tab", "Insert a new table"],
             "answer": 0, "explain": "In the last cell, Tab makes a new row. Enter only starts a new line in the same cell."},
            {"type": "quiz", "ask": "You select a row and press the Delete key. The words go, but the row stays.",
             "options": ["True", "False"], "answer": 0, "explain": "True. To take the row away too, choose Table Layout, Delete, Delete Rows."},
            {"type": "quiz", "ask": "Which top row is the easiest to read?",
             "options": ["Black text on light blue", "Black text on dark red", "Yellow text on white", "Grey text on light grey"],
             "answer": 0, "explain": "Dark text on light shading has strong contrast. The other three have weak contrast."},
            {"type": "quiz", "ask": "Long words break in two in a narrow column. Which tool makes every column fit its words?",
             "options": ["AutoFit Contents", "Merge Cells", "Header Row", "Insert Right"],
             "answer": 0, "explain": "AutoFit Contents looks at the words in each column and sets the width for you."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["The [[header]] row says what is in", "each column. [[Shading]] makes it", "stand out. [[Tab]] takes you to", "the next cell."],
             "extra": ["Crop", "Enter"],
             "explain": "A clear top row helps everyone, including people who use a screen reader."},
            {"type": "code", "project": True, "title": "Project: Weekly timetable",
             "html": "<p>Amira started a timetable for her school week. Finish it for her.</p>"
                     "<ol><li>The breakfast club has ended. <strong>Delete</strong> the row for <strong>8:00</strong>.</li><li>Add a row at the end for <strong>12:00</strong>. Type <strong>Lunch</strong> under each of the five days. Do not merge the cells.</li><li>Switch on <strong>Header Row</strong>.</li>"
                     "<li>Make the top row <strong>bold</strong> and give it <strong>shading</strong> that is easy to read.</li><li>Make every column wide enough for its words. <strong>AutoFit Contents</strong> can do it for you.</li></ol>",
             "doc": doc(styled("Amira\u2019s Week", "h1"), *table(*WEEK, w=[6, 2, 2, 2, 2, 2], head=False), "I practise the piano every evening.", tools=["biu", "colour", "rows", "width", "design"]),
             "hint": "Click 8:00, click Delete, then Delete Rows. Click the last cell and press Tab for a new row. For the top row, click Time, then Select and Select Row. Use AutoFit Contents last, because bold text is wider.",
             "checks": [TB("The row for 8:00 is gone", "Click in that row, then click Delete and Delete Rows.", lacks=["8:00", "Breakfast club"]), TB("There is a row for 12:00 with Lunch on every day", "Press Tab in the last cell to add a row, then fill it in.", cells=[[True] * 6] * 4 + [list(LAST)]),
                        TB("The table has 5 rows and 6 columns", "There should be a header row and four times.", rows=5, cols=6), TB("The other lessons have not changed", "Click Undo to bring words back.", cells=[list(r) for r in WEEK_END[:4]]), TB("No cells are merged", "Click in the merged cell and undo the merge.", merged=[]),
                        TB("Header Row is on", "Click in the table, then click Header Row.", head=True), TB("The top row is bold", "Select the top row, then click B.", head_look={"bold": True}), TB("The top row has shading", "Select the top row, then click Shading.", head_shaded=True),
                        chk("contrast", "Every word is easy to read", "This word is hard to read: {got}. Choose lighter shading, or white text."), TB("Every word fits in its column", "Click AutoFit Contents, or make that column wider.", fits=True), NO_BLANK],
             "solution": ["Amira\u2019s Week", *lines(*WEEK_END), "I practise the piano every evening.", "[Delete row 2]", "[Insert row below row 4]", "[Header Row on]", "[Row 1: Bold, Light Blue shading]", *[f"[Column {c}: {w} cm wide]" for c, w in enumerate((2, 2.6, 2.6, 3.2, 2.8, 2.6), 1)]]},
            {"type": "learn", "title": "Now try it in Word", "practice": True,
             "html": "<p>Open Word and finish the same timetable in the real program. The practice file starts like the page above.</p>"
                     "<ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Click in the row for 8:00. Click <strong>Table Layout</strong> &gt; <strong>Delete</strong> &gt; <strong>Delete Rows</strong>.</li><li>Click in the last cell and press <kbd>Tab</kbd>. Fill in the row for 12:00.</li>"
                     "<li>On the <strong>Table Design</strong> tab, tick <strong>Header Row</strong>.</li><li>Select the top row. Make it bold and choose <strong>Table Design</strong> &gt; <strong>Shading</strong>.</li><li>Click <strong>Table Layout</strong> &gt; <strong>AutoFit</strong> &gt; <strong>AutoFit Contents</strong>.</li><li>Save the file as <strong>amiras-week</strong>.</li></ol>"
                     "<p>Then open the model answer to compare. Next, make a timetable for your own week, with your own lessons, clubs or jobs.</p>"},
        ]})
    return out


POS = [2, 0, 3, 1, 0, 2, 1, 3, 2, 1, 0, 3, 1, 2, 0, 3, 2, 1]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (WC / "section-7.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for l in data["lessons"] for s in l["steps"]]
    print("wrote section-7.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks,", k, "questions with four options")


if __name__ == "__main__":
    main()
