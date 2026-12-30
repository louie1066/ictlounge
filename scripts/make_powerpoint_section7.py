"""Builds content/powerpoint-course/section-7.json (PowerPoint Basic, Section 7 Tables and Charts). Run: python3 scripts/make_powerpoint_section7.py
Lessons 1 to 3 are about tables, 4 and 5 about charts, and 6 is the quiz and project.
Diagrams: scripts/make_powerpoint_diagrams.py.

Checked on 24 Dec 2026 against Microsoft support: Add a table to a slide (Insert > Table, the squares or Insert Table; slide text cannot be turned into a table), Add or delete table rows and columns
(Table Layout > Rows & Columns: Insert Above, Below, Left, Right, Delete; Tab in the last cell adds a row; Table Design > Header Row; on a Mac there is no Delete Table, so select the table and
press Delete), Change the look of a table (Table Design > Table Styles), Make your PowerPoint presentations accessible (simple tables, a header row, no merged cells, 18 pt or bigger).
Not from a Microsoft page: a new table goes into an empty content box (PowerPoint 2007 Bible, O'Reilly), and a new table has Medium Style 2 - Accent 1, whose colours come from the theme
(python-pptx documentation). Both are in the checks for Mark.
Charts, checked on the same day against Microsoft support: Use charts and graphs in your presentation (Insert > Chart, choose a type, type over the sample data in the worksheet, close it; the buttons at the upper right
of the chart), Change the data in an existing chart (Chart Design > Edit Data), Update the data in an existing chart (Mac: Chart Design > Edit Data in Excel; drag the lower-right corner of the selected data), Change the
format of data labels in a chart (Chart Design > Add Chart Element > Data Labels > More Data Label Options), Insert a pie chart (its title is the heading of the numbers, and its legend shows the categories).
Not from a Microsoft page: the sample data has 4 categories and 3 series, and sample rows and columns are deleted with a right-click (a PowerPoint 2016 course book), the chart button in an empty content box (dummies.com),
a pie shows one series (GCFGlobal). The usual sizes of the words in a new chart are in the checks for Mark."""
import json

from make_powerpoint_section1 import PC, SHOW, chk, deck, first, img, slide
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
    "Column chart": "Upright bars that compare amounts.",
    "Chart data": "The small grid of cells where you type the words and numbers for a chart.",
    "Category": "The label for each group of bars, such as Monday or Tuesday.",
    "Series": "One set of numbers in a chart. All its bars have the same colour.",
    "Chart title": "The heading that says what the chart shows.",
    "Change Chart Type": "Switches a chart to another kind without starting again.",
    "Pie chart": "A circle cut into slices that show parts of a whole.",
    "Data labels": "Numbers or percentages written on the chart.",
}
REM = {
    1: ["Use a table to show exact facts. Use a chart to compare numbers quickly.", "If you have only one or two facts, use words."],
    2: ["To add a table, choose Insert, then Table.", "Press Tab to go to the next cell. Press Tab in the last cell to add a new row."],
    3: ["Give every table a header row.", "Keep the table small, so that the text can be 18 pt or bigger.", "Put words on the left and line up numbers on the right."],
    4: ["To add a chart, choose Insert, then Chart. Type your own words and numbers in place of the sample ones.", "Delete the sample rows and columns that you do not need."],
    5: ["To change the numbers, click the chart, then choose Chart Design and Edit Data.", "Give every chart a title that says what it shows.", "Use a pie chart only for parts of a whole, with about 6 slices or fewer."],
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

CHART = {"path": "Insert > Chart", "note": "Choose <strong>Column</strong> and click <strong>OK</strong>. The numbers are in a small window of their own. Type over them, then close the window. You can also click the small chart picture in an empty content box. On a Mac, the numbers open in Excel."}
CUT = {"mouse": "right-click the number of the row or the letter of the column, then choose Delete", "note": "A blue line goes around the numbers that are in the chart. You can also drag its bottom right corner until only your own numbers are inside."}
EDIT = {"path": "Chart Design > Edit Data", "note": "Click the chart first, or you do not see this tab. On a Mac, the button is called <strong>Edit Data in Excel</strong>."}
HEADING = {"mouse": "click the title on the chart, select the words and type", "note": "Is there no title? Choose <strong>Chart Design &gt; Add Chart Element &gt; Chart Title</strong>."}
KIND = {"path": "Chart Design > Change Chart Type", "note": "Choose <strong>Pie</strong> on the left and click <strong>OK</strong>. The words and numbers stay the same."}
LABELS = {"path": "Chart Design > Add Chart Element > Data Labels", "note": "The <strong>+</strong> button beside the chart has the same list. For percentages, choose <strong>More Data Label Options</strong> and tick <strong>Percentage</strong>."}
CHARTALT = {"mouse": "right-click the edge of the chart, then click View Alt Text", "note": "Are the words on your chart small? Click the edge of the chart, then choose <strong>Home &gt; Font Size</strong> and 18 or more. On our practice slides they are 18 pt already."}


def term(word):
    return {"word": word, "say": T[word]}


def table(*rows, id=1, x=2.33, y=5.07, w=29.21, **kw):
    """A table on a slide. rows: lists of words. kw: "hr" (Header Row), "st" (a key of PPT_TSTYLES in generate.py), "al" (l, c or r for each column), "ts" (text size), "box", "rh"."""
    return {"table": [list(r) for r in rows], "id": id, "x": x, "y": y, "w": w, **kw}


def B(n, label, fail, **kw):   # the table on slide n is as in kw (PPT_TABLE_KEYS in generate.py)
    return chk("table", label, f"The table {fail}", slide=n, **kw)


def fill(*rows, n=1, id=1, what="Table"):   # the solution line that fills in a table, or the grid of a chart
    return f"[Fill in {what} {id}, slide {n}: " + " / ".join(" | ".join(x or "(empty)" for x in r) for r in rows) + "]"


def chart(*rows, kind="column", id=1, x=2.33, y=5.07, w=29.21, h=12.09, **kw):
    """A chart on a slide. rows: its grid; the first one has "" and the names of the series. kw: "title", "lab" (data labels: "value" or "percent"), "leg" (legend), "alt", "deco", "box"."""
    return {"chart": kind, "id": id, "x": x, "y": y, "w": w, "h": h, "data": [list(r) for r in rows], **kw}


def G(n, label, fail, **kw):   # the chart on slide n is as in kw (PPT_CHART_KEYS in generate.py)
    return {**chk("chart", label, f"The chart {fail}", slide=n), **kw}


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

    # ---------- Lesson 4 ----------
    SAMPLE = [("", "Series 1", "Series 2", "Series 3"), ("Category 1", "4.3", "2.4", "2"), ("Category 2", "2.5", "4.4", "2"), ("Category 3", "3.5", "1.8", "3"), ("Category 4", "4.5", "2.8", "5")]
    TREES = [("", "Trees"), ("Class 5", "14"), ("Class 6", "9"), ("Class 7", "17")]
    STALL = [("", "Cake", "Juice"), ("Monday", "12", "5"), ("Tuesday", "9", "5"), ("Wednesday", "15", "11")]
    BIRDS = [("", "Birds"), ("Robin", "6"), ("Magpie", "3"), ("Sparrow", "11")]
    READ = [("", "Books"), ("March", "9"), ("April", "14"), ("May", "11")]
    out.append({
        "id": "make-a-column-chart", "title": "Make a Column Chart",
        "summary": "Put a chart on a slide, type your own numbers in its grid, and delete the sample ones.",
        "steps": [
            {"type": "learn", "title": "Taller means more",
             "html": "<p>In lesson 1 you saw that a chart shows the biggest number at once. This is the kind of chart that people use most.</p><!--term-->"
                     "<p>Look at the picture. Every column starts at 0. So a column that is twice as tall shows twice as much.</p>",
             "terms": [term("Column chart")], "image": img("parts-of-a-column-chart"),
             "cheat": [{"code": "Column chart", "say": "Compares amounts. Taller means more"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "Class 6 plants 9 more trees tomorrow. Which class has the tallest column then?",
             "deck": deck(only("Trees we planted", pics=[chart(*TREES, title="Trees planted by each class", lab="value", leg=False)])),
             "options": ["Class 6", "Class 5", "Class 7", "All three are the same"],
             "answer": 0, "explain": "9 and 9 make 18. That is more than 17, so the column of Class 6 is the tallest."},
            {"type": "learn", "title": "Put a chart on the slide",
             "html": "<p>A new chart is not empty. It comes with sample words and numbers, and you type your own over them.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Chart</strong>, then <strong>Column</strong>.</li><li>Look at the grid under the slide. Click <strong>Category 1</strong> and type <strong>Robin</strong>.</li><li>Click <strong>4.3</strong> and type <strong>9</strong>. Watch the first column.</li></ol>",
             "terms": [term("Chart data")], "image": img("a-chart-and-its-grid"), "deck": deck(slide("Birds in our garden"), tools=["charts"]),
             "after": "<p>The chart changes while you type. You never draw the columns yourself.</p>",
             "powerpoint": CHART, "cheat": [{"code": "Insert > Chart", "say": "Puts a chart on the slide"}]},
            {"type": "learn", "title": "What goes where in the grid?",
             "html": "<p>The names in the grid become the words on the chart.</p><!--term--><!--term-->"
                     "<p>Try it: this chart has two series, Cake and Juice. On Tuesday they sold <strong>10</strong> juices, not 5. Click the chart and click <strong>Edit Data</strong>. Find the row <strong>Tuesday</strong> and the column <strong>Juice</strong>, and change the number.</p>",
             "terms": [term("Category"), term("Series")], "image": img("categories-and-series"), "deck": deck(only("Our snack stall", pics=[chart(*STALL, title="Snacks sold on three days")]), tools=["cdata"]),
             "after": "<p>Only one column changed. The <strong>legend</strong> under the chart tells people which colour is cake and which is juice.</p>",
             "cheat": [{"code": "First column of the grid", "say": "The categories"}, {"code": "Top row of the grid", "say": "The names of the series"}]},
            {"type": "quiz", "ask": "In the grid, the first column says Monday, Tuesday and Wednesday. The top row says Cake and Juice. How many series does the chart have?",
             "options": ["2", "3", "5", "6"],
             "answer": 0, "explain": "Cake and Juice are the two series. Monday, Tuesday and Wednesday are the categories."},
            {"type": "learn", "title": "Take away the sample numbers",
             "html": "<p>The sample has 4 categories and 3 series. You often need fewer. If you leave them, your audience sees numbers that mean nothing.</p>"
                     "<p>Try it: click the chart and click <strong>Edit Data</strong>.</p><ol><li>Click <strong>Series 3</strong>, then <strong>Delete Column</strong>.</li><li>Do the same with <strong>Series 2</strong>.</li><li>Click <strong>Category 4</strong>, then <strong>Delete Row</strong>.</li></ol>",
             "image": img("delete-the-sample-data"), "deck": deck(only("Birds in our garden", pics=[chart(("", "Birds", "Series 2", "Series 3"), ("Robin", "6", "2.4", "2"), ("Magpie", "3", "4.4", "2"), ("Sparrow", "11", "1.8", "3"), SAMPLE[4])]), tools=["cdata"]),
             "after": "<p>Now everything on the chart is true. With only one series, PowerPoint also uses its name as the title.</p>",
             "powerpoint": CUT, "cheat": [{"code": "Delete Row / Delete Column", "say": "Takes sample numbers out of the chart"}], "remember": REM[4]},
            {"type": "quiz", "ask": "You type your own numbers over Series 1, and you do nothing with Series 2 and Series 3. What does your audience see?",
             "options": ["Extra columns that mean nothing", "Only your own numbers", "An empty slide", "A table"],
             "answer": 0, "explain": "PowerPoint does not know which numbers are yours. Delete the columns that you do not need."},
            {"type": "fill", "ask": "Complete the steps.",
             "code": ["1. Click Insert, then [[Chart]].", "2. Type over the [[sample]] words.", "3. [[Delete]] the extra rows."],
             "extra": ["Table", "Align"],
             "explain": "Type your own words and numbers, and take away the rest. Then only your facts are on the slide."},
            {"type": "code", "title": "Find the mistake: whose numbers are these?",
             "html": "<p>Lena counted how many cups of soup they sold. She typed her own numbers, but she forgot something.</p>"
                     "<ul><li>Find the sample numbers that are still in the grid.</li><li>Delete them. Keep Friday, Saturday and Sunday, with one column of numbers.</li></ul>",
             "deck": deck(only("The soup stall", pics=[chart(("", "Cups of soup", "Series 2", "Series 3"), ("Friday", "24", "2.4", "2"), ("Saturday", "41", "4.4", "2"), ("Sunday", "33", "1.8", "3"), SAMPLE[4])]), tools=["cdata"]),
             "hint": "Click the chart and click Edit Data. Click Series 3 and then Delete Column. Do the same with Series 2. Click Category 4 and then Delete Row.",
             "checks": [G(1, "Only Lena's own words and numbers are in the chart", "{got}.", cells=[("", "Cups of soup"), ("Friday", "24"), ("Saturday", "41"), ("Sunday", "33")])],
             "solution": lines([only("The soup stall")], "[Change Chart 1, slide 1: Delete column D, Delete column C, Delete row 5]")},
            {"type": "code", "title": "Your turn: books we read",
             "html": "<p>A reading club counted its books. Show the numbers in a column chart.</p><ol><li>Insert a <strong>column chart</strong>.</li><li>In the grid, type <strong>Books</strong> in place of Series 1.</li>"
                     "<li>Type these categories and numbers:<ul><li>March: 9</li><li>April: 14</li><li>May: 11</li></ul></li><li>Delete the sample rows and columns that you do not need.</li></ol>",
             "deck": deck(slide("Our reading club"), tools=["charts"]),
             "hint": "Click Chart, then Column. Click Series 1 and type Books. Press Enter to go down, and type 9, 14 and 11. Click Category 1 and type March, and so on. Then delete Series 2, Series 3 and Category 4.",
             "checks": [G(1, "There is a column chart", "{got}. Use Change Chart Type, or delete it and start again.", kind="column"), G(1, "The grid has only Books, March, April and May, with the right numbers", "{got}.", cells=READ),
                        G(1, "The chart is on the slide, below the title", "{got}.", inside=True, clear=True)],
             "solution": lines([slide("Our reading club")], "[Insert Column Chart on slide 1]", fill(*READ, what="Chart"))},
        ]})

    # ---------- Lesson 5 ----------
    PETS5 = [("", "Pets"), ("Dog", "9"), ("Cat", "7"), ("Fish", "4"), ("Rabbit", "5")]
    ROUTE = [("", "Pupils"), ("Walk", "12"), ("Bus", "9"), ("Bicycle", "6"), ("Car", "3")]
    TEMPS = [("", "Degrees"), ("Monday", "14"), ("Tuesday", "19"), ("Wednesday", "11")]
    WATER = [("", "Litres"), ("Shower", "50"), ("Toilet", "30"), ("Kitchen", "20")]
    out.append({
        "id": "change-a-chart", "title": "Change the Numbers, the Title and the Chart Type",
        "summary": "Edit the data of a chart, give it a clear title, turn it into a pie chart and add data labels.",
        "steps": [
            {"type": "learn", "title": "The numbers have changed",
             "html": "<p>You do not need a new chart when a number changes. Open the grid again.</p>"
                     "<p>Try it: two more people got a dog. Click the chart, then click <strong>Edit Data</strong>. Change <strong>9</strong> to <strong>11</strong>. Then click the first empty cell under Rabbit and type <strong>Bird</strong>, with the number <strong>2</strong> beside it.</p>",
             "image": img("edit-data-changes-the-chart"), "deck": deck(only("Pets in our street", pics=[chart(*PETS5, title="Pets in Mill Street", leg=False)]), tools=["cdata"]),
             "after": "<p>The first column is taller now, and there is a new column for the birds. Words that you type right under the grid become a new category.</p>",
             "powerpoint": EDIT, "cheat": [{"code": "Chart Design > Edit Data", "say": "Opens the grid with the numbers"}]},
            {"type": "learn", "title": "Say what the chart shows",
             "html": "<p>A new chart is called <strong>Chart Title</strong>, or it has the name of its series. Neither tells people much.</p><!--term-->"
                     "<p>Try it: click the chart, then click <strong>Chart Title</strong> above the slide. Type <strong>How we come to school</strong> and click <strong>OK</strong>.</p>",
             "terms": [term("Chart title")], "image": img("clear-chart-titles"), "deck": deck(only("Our class", pics=[chart(*ROUTE, title="Chart Title", leg=False)]), tools=["celems"]),
             "after": "<p>Now somebody who missed the start of your talk still understands the numbers.</p>",
             "powerpoint": HEADING, "cheat": [{"code": "Chart title", "say": "Says what the chart shows"}]},
            {"type": "quiz", "ask": "A chart shows how many visitors came to a museum in each month of summer. Which chart title is best?",
             "options": ["Museum visitors in summer", "Chart Title", "Numbers", "Look at this!"],
             "answer": 0, "explain": "It says who was counted and when. The other titles fit any chart, so they do not help."},
            {"type": "learn", "title": "Parts of a whole",
             "html": "<p>Sometimes the question is not “Which is the biggest?” but “How big a part of everything is it?” Then you need another kind of chart.</p><!--term--><!--term-->"
                     "<p>Try it: click the chart, click <strong>Change Chart Type</strong> and choose <strong>Pie</strong>. Do about half of the pupils walk, or fewer?</p>",
             "terms": [term("Pie chart"), term("Change Chart Type")], "image": img("column-chart-or-pie-chart"), "deck": deck(only("Our class", pics=[chart(*ROUTE, title="How we come to school")]), tools=["ctype"]),
             "after": "<p>The slice for Walk is a little less than half of the circle. All the slices together are the whole class. A pie shows only <strong>one series</strong>.</p>",
             "powerpoint": KIND, "cheat": [{"code": "Change Chart Type", "say": "Column to pie, or back again"}, {"code": "Pie chart", "say": "For parts of a whole"}]},
            {"type": "quiz", "ask": "Which of these fits a pie chart?",
             "options": ["What a class of 30 eats for lunch, one answer each", "How tall one plant grows each week over a term of school", "The test scores of five pupils, each one marked out of 30", "The temperature outside at noon on each day of one week"],
             "answer": 0, "explain": "All the answers together make one whole: the class. Heights, separate scores and temperatures do not make one whole."},
            {"type": "learn", "title": "Write the numbers on the chart",
             "html": "<p>Two slices can look nearly the same. Then a number helps.</p><!--term-->"
                     "<p>Try it: click the chart and click <strong>Chart Elements</strong>. Choose <strong>Value</strong>. Then open the list again and choose <strong>Percentage</strong>.</p>",
             "terms": [term("Data labels")], "image": img("data-labels-on-a-pie"), "deck": deck(only("Our class", pics=[chart(*ROUTE, kind="pie", title="How we come to school")]), tools=["celems"]),
             "after": "<p>12 of the 30 pupils walk. That is 40%. PowerPoint works out the percentages for you.</p>",
             "powerpoint": LABELS, "cheat": [{"code": "Data labels", "say": "Values or percentages on the chart"}], "remember": REM[5]},
            {"type": "learn", "title": "A chart for everyone",
             "html": "<p>A person who cannot see the chart needs <strong>alt text</strong>, as with a picture. Say what kind of chart it is and what it tells you. You do not have to read out every number.</p>"
                     "<p>Try it: click the chart and click <strong>Alt Text</strong>. Type <strong>Pie chart: most pupils walk or take the bus</strong> and click <strong>Done</strong>.</p>",
             "image": img("alt-text-for-a-chart"), "deck": deck(only("Our class", pics=[chart(*ROUTE, kind="pie", title="How we come to school", lab="percent")]), tools=["alt", "celems"]),
             "after": "<p>Good alt text gives the message of the chart: walking and the bus are the two biggest slices.</p>",
             "powerpoint": CHARTALT, "cheat": [{"code": "Alt text for a chart", "say": "Its kind and its message"}]},
            {"type": "quiz", "title": "Predict the result", "ask": "This chart has two series. You change it to a pie chart. What do you see?",
             "deck": deck(only("Our snack stall", pics=[chart(*STALL, title="Snacks sold on three days")])),
             "options": ["One pie, with only the numbers for cake", "Two pies beside each other", "One pie with six slices", "An error message"],
             "answer": 0, "explain": "A pie shows only one series, and it takes the first one. For two series, keep the column chart."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["To change a number: [[Edit Data]].", "Parts of a whole: a [[pie]] chart.", "Every chart needs a [[title]]."],
             "extra": ["Themes", "header row"],
             "explain": "Right numbers, the right kind of chart and a clear title: then people understand it in a few seconds."},
            {"type": "code", "title": "Find the mistake: a pie of temperatures",
             "html": "<p>This pie chart shows the temperature on three days. But three temperatures together are not a whole of anything. The title does not help either.</p>"
                     "<ul><li>Change it to a <strong>column chart</strong>.</li><li>Give it the title <strong>Temperature on three days</strong>.</li></ul>",
             "deck": deck(only("Weather in our town", pics=[chart(*TEMPS, kind="pie", title="Chart Title")]), tools=["ctype", "celems"]),
             "hint": "Click the chart. Click Change Chart Type and choose Column. Then click Chart Title, type the new title and click OK.",
             "checks": [G(1, "It is a column chart", "{got}. Use Change Chart Type.", kind="column"), G(1, "The title says Temperature on three days", "{got}.", title=["temperature on three days"])],
             "solution": lines([only("Weather in our town")], "[Change Chart 1, slide 1: Type Column, Title Temperature on three days]")},
            {"type": "code", "title": "Your turn: where does the water go?",
             "html": "<p>A family used 100 litres of water in one day. The chart is not ready yet.</p><ol><li>The number for <strong>Shower</strong> is wrong. It should be <strong>50</strong>.</li><li>These are parts of a whole, so make it a <strong>pie chart</strong>.</li>"
                     "<li>Give it a title that has the word <strong>water</strong> in it.</li><li>Show the <strong>percentages</strong> on the chart.</li><li>Write <strong>alt text</strong> for it, with three words or more.</li></ol>",
             "deck": deck(only("One day at home", pics=[chart(WATER[0], ("Shower", "5"), *WATER[2:])]), tools=["cdata", "ctype", "celems", "alt"]),
             "hint": "Click the chart. Use Edit Data and change 5 to 50. Use Change Chart Type for the pie. Click Chart Title and type, for example, How we use our water. Then open Chart Elements and choose Percentage. Use Alt Text last.",
             "checks": [G(1, "The numbers are 50, 30 and 20", "{got}.", cells=WATER), G(1, "It is a pie chart", "{got}. Use Change Chart Type.", kind="pie"), G(1, "The chart title has the word water in it", "{got}.", title=["water"]),
                        G(1, "The percentages are on the chart", "{got}. Open Chart Elements and choose Percentage.", labels="percent"), G(1, "The chart has alt text", "{got}.", alt=True)],
             "solution": lines([only("One day at home")], "[Type in Chart 1, row 2, column 2, slide 1: 50]", "[Change Chart 1, slide 1: Type Pie, Title How we use our water, Data Labels Percentage]", "[Alt text Chart 1, slide 1: Pie chart: half of the water is for the shower]")},
        ]})

    # ---------- Lesson 6 ----------
    # The survey is made up: 40 students, one answer to each question
    CLUBS6 = [("", "Votes"), ("Art", "8"), ("Chess", "6"), ("Coding", "12"), ("Football", "14")]
    WHEN = [("", "Votes"), ("Lunch time", "10"), ("After school", "24"), ("Saturday", "6")]
    NEW = [("Club", "Day", "Place"), ("Football", "Tuesday", "Sports field"), ("Coding", "Thursday", "Room 8")]
    POST = [first("Club Survey Results", "40 students, one answer to each question"), slide("The two winners"), only("The best time", pics=[chart(*WHEN)]), slide("Our two new clubs")]
    out.append({
        "id": "section-7-quiz-and-project", "title": "Section 7 Quiz and Project",
        "summary": "Check what you know, then show the results of a survey with two charts and a table, here and in PowerPoint.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first five lessons of this section. Now you can:</p><ul><li>choose between words, a table and a chart</li><li>insert a table and fill it in</li><li>give it a header row, and keep it small and easy to read</li>"
                     "<li>make a column chart with your own numbers</li><li>change the numbers, the title and the kind of a chart</li><li>add data labels and alt text</li></ul><p>This lesson has a short quiz and a project. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "You want to show the day, the time and the room of four classes. What do you use?",
             "options": ["A table", "A column chart", "A pie chart", "One long sentence"],
             "answer": 0, "explain": "These are exact facts about many things. There is nothing to add up or compare."},
            {"type": "quiz", "ask": "The cursor is in the last cell of a table. Which key makes a new row?",
             "options": ["Tab", "Enter", "Esc", "F5"],
             "answer": 0, "explain": "Tab goes to the next cell. After the last cell there is no next one, so PowerPoint makes a new row."},
            {"type": "quiz", "ask": "In a table, a column of numbers is easiest to compare when the numbers are on the right.", "options": ["True", "False"], "answer": 0,
             "explain": "True. Then the ones are under the ones, and the tens are under the tens."},
            {"type": "quiz", "ask": "What do you do with the sample rows that you do not need in a new chart?",
             "options": ["Delete them", "Make them white", "Leave them", "Cover them with a shape"],
             "answer": 0, "explain": "Delete them from the grid. Then only your own numbers are in the chart."},
            {"type": "quiz", "ask": "Which button opens the grid with the numbers of a chart?",
             "options": ["Edit Data", "Header Row", "Table Styles", "Align"],
             "answer": 0, "explain": "Click the chart, then choose Chart Design and Edit Data."},
            {"type": "quiz", "ask": "A pie chart is a good choice for the heights of six buildings.", "options": ["True", "False"], "answer": 1,
             "explain": "False. The heights are not parts of a whole. Use a column chart."},
            {"type": "quiz", "ask": "In a survey, 20 of 40 people say Yes. How big is the slice for Yes in the pie chart?",
             "options": ["Half of the circle", "A quarter of the circle", "The whole circle", "Twenty small slices"],
             "answer": 0, "explain": "20 is half of 40, so the slice is half of the circle, or 50%."},
            {"type": "fill", "ask": "Complete the sentences.",
             "code": ["The top row: a [[header row]].", "One set of numbers: a [[series]].", "25% on a pie: [[data label]]."],
             "extra": ["footer", "theme"],
             "explain": "With these words you can find every tool on the Table Design and Chart Design tabs."},
            {"type": "code", "project": True, "title": "Project: Club survey results",
             "html": "<p>A school asked 40 students about new clubs. (The survey is made up.) Show the results.</p>"
                     "<ol><li><strong>Slide 2:</strong> insert a <strong>column chart</strong> with one series, <strong>Votes</strong>: Art 8, Chess 6, Coding 12, Football 14. Give it the title <strong>Which new club do you want?</strong></li>"
                     "<li><strong>Slide 3:</strong> change the chart to a <strong>pie chart</strong>. Give it the title <strong>When should clubs meet?</strong> and show the <strong>percentages</strong>.</li>"
                     "<li>Write <strong>alt text</strong> for both charts.</li>"
                     "<li><strong>Slide 4:</strong> insert a <strong>table</strong> with 3 columns and 3 rows:<ul><li>Top row: Club, Day, Place</li><li>Football: Tuesday, Sports field</li><li>Coding: Thursday, Room 8</li></ul></li>"
                     "<li>Run the slide show from slide 1 to the last slide.</li></ol>",
             "deck": deck(*POST, tools=["charts", "alt", "tables", "show"]),
             "hint": "Slide 2: click Chart, then Column. Type your own words and numbers over the sample ones, and delete Series 2 and Series 3. You need all four rows. Then click Chart Title. Slide 3: click the chart and use Change Chart Type, Chart Title and Chart Elements. Slide 4: click Table and choose 3x3. Do the slide show last.",
             "checks": [G(2, "Slide 2: a column chart with the votes for the four clubs", "on slide 2 {got}.", kind="column", cells=CLUBS6), G(2, "Slide 2: the chart title says Which new club do you want?", "on slide 2 {got}.", title=["which new club do you want"]),
                        G(3, "Slide 3: a pie chart with the votes for the three times", "on slide 3 {got}.", kind="pie", cells=WHEN), G(3, "Slide 3: the chart title says When should clubs meet?", "on slide 3 {got}.", title=["when should clubs meet"]), G(3, "Slide 3: the percentages are on the chart", "on slide 3 {got}. Open Chart Elements and choose Percentage.", labels="percent"),
                        G(2, "Slide 2: the chart has alt text", "on slide 2 {got}.", alt=True), G(3, "Slide 3: the chart has alt text", "on slide 3 {got}.", alt=True),
                        B(4, "Slide 4: a table with the two new clubs", "on slide 4 {got}.", cells=NEW, any=True), B(4, "Slide 4: Header Row is on, and the words are 18 pt or bigger", "on slide 4 {got}.", header=True, min_size=18), SHOW],
             "solution": lines(POST, "[Insert Column Chart on slide 2]", fill(*CLUBS6, n=2, what="Chart"), "[Change Chart 1, slide 2: Title Which new club do you want?]", "[Alt text Chart 1, slide 2: Column chart: Football has the most votes, then Coding]",
                               "[Change Chart 1, slide 3: Type Pie, Title When should clubs meet?, Data Labels Percentage]", "[Alt text Chart 1, slide 3: Pie chart: more than half of the students want clubs after school]",
                               "[Insert Table on slide 4: 3 columns, 3 rows]", fill(*NEW, n=4), "[Run the slide show from slide 1]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same kind of job in the real program. The practice file is a talk about a school recycling week. Its numbers are made up.</p>"
                     "<ol><li>Download the practice file and open it in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li><strong>Slide 2:</strong> this plan is hard to read. Delete the words and make a table with 3 columns and 4 rows: <strong>Day</strong>, <strong>What to bring</strong> and <strong>Where</strong> in the top row.</li>"
                     "<li><strong>Slide 3:</strong> turn <strong>Header Row</strong> on, make the words 20 pt, and align the prices on the right.</li>"
                     "<li><strong>Slide 4:</strong> delete the sample numbers that are still in the chart. Give the chart the title <strong>Bags of paper from each class</strong>.</li>"
                     "<li><strong>Slide 5:</strong> change the chart to a pie chart. Add the title <strong>What was in our bins?</strong>, percentages and alt text.</li>"
                     "<li>Press <kbd>F5</kbd> and look at every slide. Then save the file with a clear name.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Your colours and styles can be different. What matters is that people can read every word, and that every number on the charts is yours.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 1, 3, 0, 2, 3, 1, 0, 2, 3, 0, 1, 2, 0, 3, 1, 2]   # where the right answer goes (0 = A) in each question with four options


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
