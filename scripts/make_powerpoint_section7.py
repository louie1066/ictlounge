"""Builds content/powerpoint-course/section-7.json (PowerPoint Basic, Section 7 Tables and Charts). Run: python3 scripts/make_powerpoint_section7.py
PR 7a has lessons 1 to 3 (tables). PR 7b adds lessons 4 to 6 (charts, quiz and project): their cards and Remember sentences are in claude/powerpoint-course-section7-proposal.md in the project.
Diagrams: scripts/make_powerpoint_diagrams.py.

Checked on 24 Dec 2026 against Microsoft support: Add a table to a slide (Insert > Table, the squares or Insert Table; slide text cannot be turned into a table), Add or delete table rows and columns
(Table Layout > Rows & Columns: Insert Above, Below, Left, Right, Delete; Tab in the last cell adds a row; Table Design > Header Row; on a Mac there is no Delete Table, so select the table and
press Delete), Change the look of a table (Table Design > Table Styles), Make your PowerPoint presentations accessible (simple tables, a header row, no merged cells, 18 pt or bigger).
Not from a Microsoft page: a new table goes into an empty content box (PowerPoint 2007 Bible, O'Reilly), and a new table has Medium Style 2 - Accent 1, whose colours come from the theme
(python-pptx documentation). Both are in the checks for Mark."""
import json

from make_powerpoint_section1 import PC, chk, deck, img, slide
from make_powerpoint_section2 import lines, only

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Table": "Facts set out in rows and columns, so that they are easy to find.",
    "Chart": "A picture of numbers. It makes them easy to compare.",
    "Row": "A line of boxes that goes across a table.",
    "Column": "A line of boxes that goes down a table.",
    "Cell": "One box in a table.",
    "Table grid": "The small squares under Insert &gt; Table. Point at them to choose how many columns and rows you want.",
    "Header row": "The top row of a table. It says what is in each column.",
    "Table Design tab": "A tab of tools that change how a table looks.",
    "Table Layout tab": "A tab of tools for rows, columns and cells. It shows only when you are working in a table.",
    "Table style": "A ready-made set of colours and lines for a table.",
}
REM = {
    1: ["Use a table to show exact facts. Use a chart to compare numbers quickly.", "If you have only one or two facts, use words."],
    2: ["To add a table, choose Insert, then Table.", "Press Tab to go to the next cell. Press Tab in the last cell to add a new row."],
    3: ["Give every table a header row.", "Keep the table small, so that the text can be 18 pt or bigger.", "Put words on the left and line up numbers on the right."],
}

# "In PowerPoint" boxes
TYPING = {"mouse": "click a cell, then type", "note": "To move the whole table, drag its <strong>edge</strong>. On our practice slides, you can drag any part of it."}
DELETE = {"path": "Table Layout > Delete > Delete Table", "mac": "click the edge of the table, then press Delete", "note": "The key works on Windows too: click the edge of the table and press <kbd>Delete</kbd>."}
INSERT = {"path": "Insert > Table", "note": "Point at the squares and click. To type the numbers, choose <strong>Insert Table</strong> under the squares. If the slide has an empty content box, the table goes into it."}
TABS = {"win": "Tab (next cell)", "mac": "Tab", "note": "<kbd>Shift</kbd> + <kbd>Tab</kbd> goes back. <kbd>Enter</kbd> does not go to the next cell. It starts a new line in the same cell."}
HEADER = {"path": "Table Design > Header Row", "note": "It is a small tick box on the left of the tab. For a new table it is on already."}
ROWS = {"path": "Table Layout > Insert Below", "mouse": "right-click a cell to find <strong>Insert</strong> and <strong>Delete</strong> there too", "note": "In some versions this tab is called <strong>Layout</strong>. It is on the right, next to <strong>Table Design</strong>."}
STYLES = {"path": "Table Design > Table Styles", "note": "PowerPoint has many styles. Point at one to see it on your table before you click. The arrow at the end of the row shows more."}
SIZE = {"path": "Home > Font Size", "note": "Click the edge of the table first, and the new size goes to all its words. To align a column, choose <strong>Table Layout &gt; Select &gt; Select Column</strong>, then <strong>Align Right</strong>. On our practice slides, one click on <strong>Align Right</strong> does the whole column."}


def term(word):
    return {"word": word, "say": T[word]}


def table(*rows, id=1, x=2.33, y=5.07, w=29.21, **kw):
    """A table on a slide. rows: lists of words. kw: "hr" (Header Row), "st" (a key of PPT_TSTYLES in generate.py), "al" (l, c or r for each column), "ts" (text size), "box", "rh"."""
    return {"table": [list(r) for r in rows], "id": id, "x": x, "y": y, "w": w, **kw}


def B(n, label, fail, **kw):   # the table on slide n is as in kw (PPT_TABLE_KEYS in generate.py)
    return chk("table", label, f"The table {fail}", slide=n, **kw)


def fill(*rows, n=1, id=1):   # the solution line that fills in a table
    return f"[Fill in Table {id}, slide {n}: " + " / ".join(" | ".join(r) for r in rows) + "]"


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    CLUBS = [("Club", "Day", "Room"), ("Chess", "Monday", "4"), ("Art", "Tuesday", "12"), ("Drama", "Friday", "Hall")]
    WALL = slide("Our clubs in words", "Chess is on Monday in Room 4", "Art is on Tuesday in Room 12, and drama is on Friday in the hall")
    ONE = slide("The library", pics=[table(("What", "Time"), ("We open at", "9:00"), box="body")])
    POOL = [("Day", "Opens", "Closes"), ("Monday", "8:00", "20:00"), ("Saturday", "10:00", "18:00"), ("Sunday", "10:00", "16:00")]
    out.append({
        "id": "words-table-or-chart", "title": "Words, Table or Chart?",
        "summary": "Look at your facts, then choose the best way to show them.",
        "steps": [
            {"type": "learn", "title": "Facts that are easy to find",
             "html": "<p>Your audience has only a few seconds for each slide. Long sentences with many facts are slow to read.</p><!--term-->"
                     "<p>Try it: read slide 1. Then click slide 2. Where is the art club? Now the club has a new day: click <strong>Tuesday</strong> and change it to <strong>Thursday</strong>.</p>",
             "terms": [term("Table")], "deck": deck(WALL, only("Our clubs in a table", pics=[table(*CLUBS, ts=24)]), tools=["cells"]),
             "after": "<p>In the table, you go to <strong>Art</strong> and look across. You do not have to read about the other clubs.</p>",
             "powerpoint": TYPING, "cheat": [{"code": "Table", "say": "For exact facts about many things"}]},
            {"type": "quiz", "ask": "Which of these is best in a table?",
             "options": ["The size and price of five tents", "The name of your school", "The story of your holiday", "One photo of a mountain"],
             "answer": 0, "explain": "Every tent has the same kinds of facts: a size and a price. A table puts them in order."},
            {"type": "learn", "title": "Numbers that people compare",
             "html": "<p>Sometimes the exact numbers do not matter so much. You want people to see which one is the biggest.</p><!--term-->"
                     "<p>Look at the picture. The two sides have the same numbers. Which side tells you faster that Tuesday was the busiest day?</p>",
             "terms": [term("Chart")], "image": img("same-numbers-table-and-chart"),
             "after": "<p>With the chart, you do not even read the numbers. The tallest column is the answer. You will make your own charts later in this section.</p>",
             "cheat": [{"code": "Chart", "say": "For numbers that people should compare"}]},
            {"type": "quiz", "title": "Which one is best?", "ask": "A caf\u00e9 sold ice cream in six months. You want people to see at once which month was the best. What do you use?",
             "options": ["A chart", "A table", "A long sentence", "A text box for each month"],
             "answer": 0, "explain": "People should compare six numbers, and the tallest column shows the best month. In a table they must read all six numbers first."},
            {"type": "learn", "title": "One fact needs only words",
             "html": "<p>A table and a chart both need some time to read. For one or two facts, a short line in big letters is better.</p>"
                     "<p>Ask yourself:</p><ul><li>One or two facts? Use <strong>words</strong>.</li><li>Exact facts about many things? Use a <strong>table</strong>.</li><li>Numbers to compare? Use a <strong>chart</strong>.</li></ul>",
             "image": img("words-table-or-chart"),
             "cheat": [{"code": "Words", "say": "For one or two facts"}], "remember": REM[1]},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["One fact: use [[words]].", "Exact facts: use a [[table]].", "Compare numbers: use a [[chart]]."],
             "extra": ["theme", "layout"],
             "explain": "First look at your facts. Then choose how to show them."},
            {"type": "code", "title": "Find the mistake: a table with one fact",
             "html": "<p>This table has only one fact in it. The words are small, and the grid does not help anybody.</p>"
                     "<ul><li>Delete the table.</li><li>Type <strong>We open at 9:00</strong> in the empty box.</li></ul>",
             "deck": deck(ONE, tools=["rows"]),
             "hint": "Click the table. Click Delete, then Delete Table. The empty box comes back. Click it and type We open at 9:00.",
             "checks": [B(1, "The table is gone", "{got}. Click it, then use Delete and Delete Table.", gone=True),
                        chk("text", "The box says We open at 9:00", "The box should say: We open at 9:00. It is {got}.", slide=1, box="body", is_="We open at 9:00")],
             "solution": ["Slide 1", "Title: The library", "- We open at 9:00", "[Delete Table 1 from slide 1]"]},
            {"type": "code", "title": "Your turn: when is the pool open?",
             "html": "<p>Visitors want to know when they can swim. Put these facts in the table:</p><ul><li>Monday: opens at 8:00 and closes at 20:00</li><li>Saturday: opens at 10:00 and closes at 18:00</li><li>Sunday: opens at 10:00 and closes at 16:00</li></ul>",
             "deck": deck(only("Our swimming pool", pics=[table(POOL[0], *[(r[0], "", "") for r in POOL[1:]], ts=24)]), tools=["cells"]),
             "hint": "Find the row Monday and the column Opens. Click that cell and type 8:00. Press Tab to go to the next cell.",
             "checks": [B(1, "Every time is in the right cell", "{got}. Look at the row and the column of that cell.", cells=POOL)],
             "solution": lines([only("Our swimming pool")], fill(*POOL))},
        ]})

    # ---------- Lesson 2 ----------
    PETS = [("Pet", "Age", "Food"), ("Rabbit", "3", "Hay"), ("Parrot", "12", "Seeds"), ("Cat", "7", "Fish")]
    BUS = [("Stop", "First bus", "Next bus"), ("Park", "9:10", "9:40"), ("Museum", "9:25", "9:55")]
    TRIP = [("Time", "What we do"), ("9:00", "The bus leaves"), ("10:30", "Boat ride"), ("12:30", "Lunch by the lake")]
    out.append({
        "id": "insert-a-table", "title": "Insert a Table",
        "summary": "Name the parts of a table, put a new table on a slide, and fill it in with the keyboard.",
        "steps": [
            {"type": "learn", "title": "The parts of a table",
             "html": "<p>You need three words for nearly every table tool.</p><!--term--><!--term--><!--term-->"
                     "<p>Try it: the parrot had a birthday. Find the row <strong>Parrot</strong> and the column <strong>Age</strong>. Change <strong>12</strong> to <strong>13</strong>.</p>",
             "terms": [term("Row"), term("Column"), term("Cell")], "image": img("rows-columns-and-cells"), "deck": deck(only("Our pets", pics=[table(*PETS, ts=24, al="lrl")]), tools=["cells"]),
             "after": "<p>You changed one cell. The other cells stayed the same.</p>",
             "cheat": [{"code": "Row", "say": "Goes across"}, {"code": "Column", "say": "Goes down"}, {"code": "Cell", "say": "One box"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "You look in the row Museum and the column Next bus. What do you find?",
             "deck": deck(only("Bus times", pics=[table(*BUS, ts=24)])), "options": ["9:55", "9:25", "9:40", "9:10"],
             "answer": 0, "explain": "Go to Museum and look across. Stop under Next bus. That cell says 9:55."},
            {"type": "learn", "title": "Put a table on the slide",
             "html": "<p>To make a table, you say how many columns and rows it has.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Table</strong>.</li><li>Point at the squares until you see <strong>2x3 Table</strong>, then click. On a phone, type the two numbers and tap <strong>OK</strong>.</li><li>Type a film in the first cell.</li></ol>",
             "terms": [term("Table grid")], "image": img("table-grid-on-a-slide"), "deck": deck(slide("My favourite films"), tools=["table"]),
             "after": "<p>The table went into the empty box, under the title. The columns come first: 2x3 means 2 columns and 3 rows.</p>",
             "powerpoint": INSERT, "cheat": [{"code": "Insert > Table", "say": "Puts a table on the slide"}]},
            {"type": "quiz", "ask": "You choose 4x2 Table. What do you get?",
             "options": ["4 columns and 2 rows", "4 rows and 2 columns", "4 tables with 2 cells", "2 tables with 4 cells"],
             "answer": 0, "explain": "The number of columns comes first, then the number of rows."},
            {"type": "learn", "title": "Tab from cell to cell",
             "html": "<p>You can fill in a table without the mouse.</p>"
                     "<p>Try it: click <strong>Name</strong> and press <kbd>Tab</kbd>. Type <strong>Snack</strong>. Go on with <kbd>Tab</kbd> until you are in the last cell. Then press <kbd>Tab</kbd> once more. On a phone, use the <strong>Tab</strong> button under the slide.</p>",
             "image": img("tab-makes-a-new-row"), "deck": deck(only("Who brings what?", pics=[table(("Name", ""), ("Ivo", "Apples"), ("Sana", "Nuts"), ts=24)]), tools=["cells"]),
             "after": "<p>After the last cell, <kbd>Tab</kbd> made a new row. So you can start with a small table and let it grow.</p>",
             "powerpoint": TABS, "cheat": [{"code": "Tab", "say": "Next cell. In the last cell: a new row"}, {"code": "Shift + Tab", "say": "The cell before"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The cursor is in the cell Fish. You press Tab. What happens?",
             "deck": deck(only("Our pets", pics=[table(*PETS, ts=24, al="lrl")])), "options": ["A new empty row comes at the bottom", "The cursor goes to the title", "The word Fish is deleted", "A new column comes on the right"],
             "answer": 0, "explain": "Fish is in the last cell of the table. There, Tab makes a new row, and you can go on typing."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Click [[Insert]], then Table.", "2. Point at the [[squares]].", "3. Type, then press [[Tab]]."],
             "extra": ["Enter", "Design"],
             "explain": "Tab goes to the next cell. Enter only starts a new line in the same cell."},
            {"type": "code", "title": "Find the mistake: a table made with spaces",
             "html": "<p>Somebody pressed the space bar many times to make columns. The times do not line up. PowerPoint cannot turn these words into a table, so you must make a new one.</p>"
                     "<ol><li>Delete all the words in the box.</li><li>Insert a table with <strong>3 columns</strong> and <strong>3 rows</strong>.</li><li>Fill it in:<ul><li>Top row: Stop, First bus, Next bus</li><li>Park: 9:10, 9:40</li><li>Museum: 9:25, 9:55</li></ul></li></ol>",
             "deck": deck(slide("Bus times", "Stop      First bus     Next bus", "Park        9:10      9:40", "Museum     9:25       9:55"), tools=["table", "rows"]),
             "hint": "Click the words, press Ctrl + A and then Delete. Then click Table and choose 3x3. Type Stop, press Tab, type First bus, press Tab, and so on.",
             "checks": [chk("lines", "The words with the rows of spaces are gone", "The box still has {got} line(s). Click in it, select all the words and press Delete.", slide=1, box="body", max=0),
                        B(1, "The table has 3 columns and 3 rows", "{got}. You need 3 columns and 3 rows.", cols=3, rows=3), B(1, "Every cell has the right words", "{got}. Read the list again.", cells=BUS)],
             "solution": ["Slide 1", "Title: Bus times", "[Insert Table on slide 1: 3 columns, 3 rows]", fill(*BUS)]},
            {"type": "code", "title": "Your turn: plan for the day",
             "html": "<p>Your class goes to a lake. Make a table with the plan.</p><ol><li>Insert a table with <strong>2 columns</strong> and <strong>4 rows</strong>.</li><li>Type <strong>Time</strong> and <strong>What we do</strong> in the top row.</li>"
                     "<li>Fill in the other rows:<ul><li>9:00: The bus leaves</li><li>10:30: Boat ride</li><li>12:30: Lunch by the lake</li></ul></li></ol>",
             "deck": deck(slide("Our day at the lake"), tools=["table", "rows"]),
             "hint": "Click Table and choose 2x4. Type Time, press Tab, type What we do, press Tab, and so on. One row too many? Click it, then use Delete and Delete Rows.",
             "checks": [B(1, "The table has 2 columns and 4 rows", "{got}. You need 2 columns and 4 rows.", cols=2, rows=4), B(1, "Every cell has the right words", "{got}. Read the plan again.", cells=TRIP),
                        B(1, "The table is on the slide, below the title", "{got}.", inside=True, clear=True)],
             "solution": lines([slide("Our day at the lake")], "[Insert Table on slide 1: 2 columns, 4 rows]", fill(*TRIP))},
        ]})

    # ---------- Lesson 3 ----------
    TRIPS = [("Trip", "Price", "Places"), ("Zoo", "$8", "30"), ("Farm", "$5", "24"), ("Castle", "$12", "18")]
    JOBS = [("Day", "Job"), ("Monday", "Water the plants"), ("Tuesday", "Feed the fish"), ("Thursday", "Clean the board")]
    DRINKS = [("Drink", "Price"), ("Lemonade", "$2"), ("Hot chocolate", "$3"), ("Party jug", "$14")]
    SPORT = [("Class", "Day", "Time", "Notes"), ("Yoga", "Monday", "16:00", ""), ("Dance", "Tuesday", "16:00", ""), ("Boxing", "Friday", "17:00", "")]
    BIKES = [("City bike", "$12"), ("Mountain bike", "$18")]
    out.append({
        "id": "make-a-table-easy-to-read", "title": "Make a Table Easy to Read",
        "summary": "Give a table a header row and a style, keep it small, and line up the numbers.",
        "steps": [
            {"type": "learn", "title": "What is in each column?",
             "html": "<p>A number alone does not say much. Is 30 a price, an age or a room?</p><!--term--><!--term-->"
                     "<p>Try it: click in the table, then click <strong>Header Row</strong>. Look at the top row.</p>",
             "terms": [term("Header row"), term("Table Design tab")], "image": img("header-row-on-a-slide"), "deck": deck(only("Class trips", pics=[table(*TRIPS, al="lrr", hr=False, ts=24)]), tools=["tstyle"]),
             "after": "<p>Now people see at once that the top row is different. <strong>Header Row</strong> also tells a screen reader which words are the headings.</p>",
             "powerpoint": HEADER, "cheat": [{"code": "Table Design > Header Row", "say": "Gives the top row its own look"}]},
            {"type": "quiz", "ask": "What do you type in a header row?",
             "options": ["What is in each column", "The title of the slide", "Your name and the date", "The biggest number"],
             "answer": 0, "explain": "A header row names the columns, such as Trip, Price and Places. The title of the slide goes in the title box."},
            {"type": "learn", "title": "More rows, fewer rows",
             "html": "<p>Plans change, and a table can change with them.</p><!--term-->"
                     "<p>Try it: click <strong>Tuesday</strong> and click <strong>Insert Below</strong>. Type <strong>Wednesday</strong>. Then click <strong>Monday</strong>, click <strong>Delete</strong> and choose <strong>Delete Rows</strong>.</p>",
             "terms": [term("Table Layout tab")], "deck": deck(only("Classroom jobs", pics=[table(*JOBS, ts=24)]), tools=["rows"]),
             "after": "<p>The tools always start from the cell with the cursor. So click in the right row or column first.</p>",
             "powerpoint": ROWS, "cheat": [{"code": "Insert Above / Below", "say": "Adds a row"}, {"code": "Insert Left / Right", "say": "Adds a column"}, {"code": "Delete > Delete Rows", "say": "Takes a row away"}]},
            {"type": "learn", "title": "Colours that match your slides",
             "html": "<p>You do not have to colour every cell yourself.</p><!--term-->"
                     "<p>Try it: click in the table, click <strong>Table Styles</strong> and try each one. Then click <strong>Themes</strong> and choose another theme.</p>",
             "terms": [term("Table style")], "deck": deck(only("Class trips", pics=[table(*TRIPS, al="lrr", ts=24)]), tools=["tstyle", "theme"]),
             "after": "<p>The table has the colours of the theme, so it always fits your slides. In some styles, every second row has another colour. That helps people stay on the same line.</p>",
             "powerpoint": STYLES, "cheat": [{"code": "Table Design > Table Styles", "say": "Colours and lines for the whole table"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "The slide has the theme Harbour. You choose the theme Meadow. What happens to the table?",
             "deck": deck(only("Class trips", skin="th:harbour", pics=[table(*TRIPS, al="lrr", ts=24)])),
             "options": ["It gets the green of the new theme", "It keeps its blue colour", "Its words are deleted", "Its header row disappears"],
             "answer": 0, "explain": "A table style takes its colours from the theme. The words and the rows stay the same."},
            {"type": "learn", "title": "Small table, big words",
             "html": "<p>A big table has tiny words. Nobody at the back can read them. Show only what your audience needs.</p>"
                     "<p>Try it: these words are <strong>12 pt</strong>. Click in the table, click <strong>Font Size</strong> and choose <strong>24</strong>.</p>",
             "image": img("small-table-big-words"), "deck": deck(only("Sport after school", pics=[table(*[r[:3] for r in SPORT], ts=12, rh=0.8)]), tools=["tsize"]),
             "after": "<p>The rows got higher to make room. With 3 columns and 4 rows, there is still a lot of space.</p>",
             "cheat": [{"code": "18 pt or bigger", "say": "For words in a table"}]},
            {"type": "learn", "title": "Words left, numbers right",
             "html": "<p>We write numbers so that the ones are under the ones and the tens are under the tens. Then people compare them easily.</p>"
                     "<p>Try it: click <strong>$2</strong>, then click <strong>Align Right</strong>.</p>",
             "image": img("words-left-numbers-right"), "deck": deck(only("Drinks", pics=[table(*DRINKS, ts=24, x=8, w=18)]), tools=["talign"]),
             "after": "<p>The heading <strong>Price</strong> moved too, so it is above its numbers.</p>",
             "powerpoint": SIZE, "cheat": [{"code": "Align Right", "say": "For a column of numbers"}], "remember": REM[3]},
            {"type": "fill", "ask": "Complete the rules.",
             "code": ["Top row: a [[header row]].", "Words go on the [[left]].", "Numbers go on the [[right]].", "Text: [[18 pt]] or bigger."],
             "extra": ["12 pt", "footer"],
             "explain": "With these four rules, people can read your table from the back of the room."},
            {"type": "code", "title": "Find the mistake: hard to read",
             "html": "<p>This table has three problems. Repair them:</p><ul><li>The words are tiny. Make them <strong>18 pt or bigger</strong>.</li><li>The column <strong>Notes</strong> is empty. Delete it.</li><li>The top row looks like all the others. Turn <strong>Header Row</strong> on.</li></ul>",
             "deck": deck(only("Sport after school", pics=[table(*SPORT, ts=12, rh=0.7, hr=False)]), tools=["rows", "tsize", "tstyle"]),
             "hint": "Click the cell Notes. Click Delete, then Delete Columns. Then click Font Size and choose 20 or 24. Click Header Row last.",
             "checks": [B(1, "The words are 18 pt or bigger", "{got}. Click Font Size.", min_size=18), B(1, "The column Notes is gone, and the other words are still there", "{got}. It should have only the columns Class, Day and Time.", cells=[r[:3] for r in SPORT]),
                        B(1, "Header Row is on", "{got}.", header=True), B(1, "The table fits on the slide", "{got}.", inside=True, clear=True, fits=True)],
             "solution": lines([only("Sport after school")], "[Change Table 1, slide 1: Delete column 4, Text 24 pt, Header Row on]")},
            {"type": "code", "title": "Your turn: prices for a bike shop",
             "html": "<p>People want to know the price of a bike for one day. Make this table ready for them.</p>"
                     "<ol><li>Add a row <strong>above</strong> City bike. Type <strong>Bike</strong> and <strong>Price</strong> in it, and turn <strong>Header Row</strong> on.</li><li>Add a row at the <strong>bottom</strong>: <strong>Child bike</strong>, <strong>$8</strong>.</li><li>Line up the prices on the <strong>right</strong>.</li><li>Make all the words <strong>18 pt or bigger</strong>.</li><li>Choose a table style that you like.</li></ol>",
             "deck": deck(only("Bikes for a day", pics=[table(*BIKES, hr=False, ts=14)]), tools=["rows", "talign", "tsize", "tstyle"]),
             "hint": "Click City bike and click Insert Above. Type Bike, press Tab and type Price. Click Header Row. For the last row, click $18 and press Tab. Then click a price and click Align Right.",
             "checks": [B(1, "The top row says Bike and Price, and Child bike is at the bottom", "{got}. It should have the rows Bike, City bike, Mountain bike and Child bike.", cells=[("Bike", "Price"), *BIKES, ("Child bike", "$8")]),
                        B(1, "Header Row is on", "{got}.", header=True), B(1, "The prices are on the right, and the bikes are on the left", "{got}.", align={"1": "left", "2": "right"}), B(1, "The words are 18 pt or bigger", "{got}. Click Font Size.", min_size=18),
                        B(1, "The table fits on the slide", "{got}.", inside=True, clear=True, fits=True)],
             "solution": lines([only("Bikes for a day")], "[Change Table 1, slide 1: Insert Above row 1]", "[Type in Table 1, row 1, column 1, slide 1: Bike]", "[Type in Table 1, row 1, column 2, slide 1: Price]", "[Change Table 1, slide 1: Header Row on, Insert Below row 3]",
                               "[Type in Table 1, row 4, column 1, slide 1: Child bike]", "[Type in Table 1, row 4, column 2, slide 1: $8]", "[Change Table 1, slide 1: Align column 2 Right, Text 24 pt, Style Light]")},
        ]})
    return out


POS = [1, 3, 0, 2, 1, 3, 0, 2]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-7.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-7.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
