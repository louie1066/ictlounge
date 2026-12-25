"""Builds content/word-igcse/section-5.json (Word for IGCSE ICT, Section 5 Tables the Exam Way). Run: python3 scripts/make_word_igcse_section5.py
Word commands used here, for Microsoft 365: Insert > Object (arrow) > Text from File (All Files), Insert > Table > Convert Text to Table (Separate text at: Commas), Table Layout > Sort (Header row, Sort by,
Then by), Insert Above/Below/Left/Right, Delete, Split Cells, Table Design > Borders > Borders and Shading, Table Layout > Height, Cell Size, Alignment, Text Direction, AutoFit > AutoFit Window."""
from make_word_igcse_section1 import FOLDERS, TIP_NAME
from make_word_igcse_section2 import LCS, LCT
from make_word_igcse_section3 import LCB2
from word_igcse_lib import *

T = {
    ".csv file": "A text file with table data. Commas stand between the cells.",
    "Text from File": "Puts the text of another file into your document.",
    "Convert Text to Table": "Makes a table from lines of text with commas or tabs.",
    "Separator": "The sign between two pieces of data, such as a comma.",
    "Row data": "All the facts in one row. They belong together.",
    "Then by": "The second sort. It is used when two rows are equal.",
    "Line weight": "How thick a line is, in points.",
    "Gridlines": "Light lines that show hidden borders. They do not print.",
    "Row height": "How tall a row is, in centimeters.",
    "Vertical alignment": "Where the text is in a cell: top, center or bottom.",
    "Text direction": "Turns the text of a cell so that it reads up or down.",
    "AutoFit Window": "Makes the table exactly as wide as the text around it.",
}
REM = {
    1: ["Insert the file as text, then convert the text to a table.", "Check the number of columns before you click OK."],
    2: ["Click in the table and use Sort. Never cut and paste one column.", "Tick Header row, so that the top row stays at the top."],
    3: ["Click in the right cell first, then insert, delete or split.", "Read your new text again. It must match the task letter by letter."],
    4: ["Set the outside and the inside lines, and apply them to the whole table.", "Hidden lines are not printed, so check them in Print Preview."],
    5: ["Select the cells first, then change the height or the alignment.", "Vertical is up and down. Horizontal is left and right."],
    6: ["A table must not be wider than its column.", "Look for words that are cut in two after you make a table narrow."],
    7: ["Select the whole table before you apply the table style.", "Set the space below a table as Before on the next paragraph."],
}
term = cards(T)
LCB3 = ("LC-Table", "f:calibri s:10", "ls:1 sa:0")
CSVW = {"path": "Insert > Object (arrow) > Text from File", "note": "Choose <strong>All Files</strong> to see a .csv file. If a box asks about the file type, click <strong>OK</strong>. Then select the lines and click <strong>Insert</strong> &gt; <strong>Table</strong> &gt; <strong>Convert Text to Table</strong>. You can also open the file in Excel, copy the cells and paste them in Word."}
SORTT = {"path": "Table Layout > Sort", "note": "At the bottom of the box, choose <strong>Header row</strong>."}
ROWW = {"path": "Table Layout > Insert Above, Below, Left or Right", "mouse": "Right-click a cell, then click Insert, Delete Cells or Split Cells", "note": "<strong>Split Cells</strong> asks for the number of columns and rows."}
BORDW = {"path": "Table Design > Borders (arrow) > Borders and Shading", "note": "For two weights, click <strong>Custom</strong>: click the outside lines in the preview with one width, and the inside lines with the other. See hidden lines with <strong>Table Layout</strong> &gt; <strong>View Gridlines</strong>."}
CELLW = {"path": "Table Layout > Height, Alignment and Text Direction", "note": "The <strong>Alignment</strong> group has nine buttons, one for each place in the cell. Each click on <strong>Text Direction</strong> turns the text by 90 degrees."}
FITW = {"path": "Table Layout > AutoFit > AutoFit Window", "note": "In columns, <strong>AutoFit Window</strong> uses the width of the text column."}
STYLEW = {"path": "Home > Styles (small arrow)", "note": "Select the whole table with the small square at its top left corner. In Word, <strong>Table Design</strong> has table styles too. A task with a style name means a style in the <strong>Styles</strong> list."}
TIP_DATA = tip("do not change the data", "Do not correct or shorten anything in the file, unless the task says so. A changed number is a mistake.")
TIP_ROWS = tip("rows that belong together", "Examiners look at one row before and after the sort. If its data is mixed, the marks for the table are gone.")
TIP_LINES = tip("match the picture", "Tasks often show the finished table. Look at each line: is it thick, thin or missing? Is a row shaded?")
TIP_WRAP = tip("no split words", "After you make a table fit, look at each cell. If a long word breaks in two, make that column a little wider.")
TIP_SPACE = tip("the space below", "A task may say: make sure there is a 12 pt space after the table. That is the setting <strong>Before</strong> on the next paragraph, not an empty line.")
TICKETS = [["Ticket", "Price", "Places"], ["Day ticket", "6.50", "80"], ["Night tour", "12.00", "20"], ["Family ticket", "15.00", "40"], ["School group", "45.00", "30"]]
CLOCKS = [["Clock", "Room", "Year"], ["Dragon clock", "Tower", "1788"], ["Cuckoo clock", "Cafe", "1902"], ["Sundial", "Garden", "950"], ["Water clock", "Garden", "1130"], ["Moon clock", "Tower", "1650"]]
HOURS = [["Day", "Opens", "Closes"], ["Monday", "10:00", "17:00"], ["Friday", "12:00", "21:00"], ["Sunday", "11:00", "16:00"]]
W3 = [5.3, 5.3, 5.3]


def csv(rows):
    return [",".join(r) for r in rows]


def by(rows, col, num=False, down=False, then=None):
    key = lambda r: (float(r[col]) if num else r[col].lower(), r[then].lower() if then is not None else "")   # noqa: E731
    return [rows[0], *sorted(rows[1:], key=key, reverse=down)]


TWOC = {"margins": [2, 2, 2, 2]}
END6 = lambda gap: [cut(CONT, cols=2, gap=gap, m=(2, 2, 2, 2)), styled("Book your place at the front door before six.", LCB2)]   # noqa: E731
FT = ["fit", "width", "select", "print"]


def page7(cells, after=None):
    return [styled("Tickets and Times", LCT), styled("Buy your ticket at the front door. The ticket machine is a clock too, so please wait until it has finished chiming.", LCB2), *cells, styled("Children under five do not need a ticket. Clocks do not need a ticket.", ("LC-Body", LCB2[1], LCB2[2] + (f" sb:{after}" if after else ""))), styled("Groups", LCS), styled("Write to us two weeks before your visit.", LCB2)]
ST = {"styles": style_defs(LCT, LCB2, LCS, LCB3)}
TB = "st:x-LC-Table ls:1 sa:0"
TT = lambda rows=TICKETS, w=W3, f=TB, look=LCB3[1], **k: table(rows, w, look=look, f=f, **k)   # noqa: E731
S7 = ["styles", "para", "design", "select"]


def lessons():
    out = []
    shop = [["Thing", "Color", "Price"], ["Pocket clock", "gold", "24.50"], ["Clock mug", "blue", "8.75"], ["Paper sundial", "white", "3.20"]]
    out.append(lesson(
        "a-table-from-a-csv-file", "A Table from a .csv File", "Bring data into your document and turn it into a real table.",
        learn("Commas between the cells",
              "<p>In the exam, table data often comes in a file. You do not type it.</p><!--term--><!--term--><!--term-->"
              "<ol><li>Click on the empty line under the title.</li><li>Click <strong>Text from File</strong> and choose <strong>tickets.csv</strong>. The lines are on the page, with commas.</li><li>The lines are selected. Click <strong>Convert Text to Table</strong>.</li><li>Check: <strong>3</strong> columns, separate at <strong>Commas</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term(".csv file"), term("Text from File"), term("Convert Text to Table")], image=img("csv-to-table"),
              doc=doc("Tickets", "", "We are open every day but Tuesday.", tools=["insfile", "totable", "select"], files=[{"name": "tickets.csv", "paras": csv(TICKETS)}]),
              after="<p>In Word, the lines are not selected after you insert them. Select them yourself first.</p>", word=CSVW, cheat=cheat(("Insert > Text from File", "Brings in the text of a file"), ("Convert Text to Table", "Makes a table from text"))),
        quiz("A line of a .csv file is Moon clock,Tower,1650. How many cells does it make?", ["3", "2", "4", "1"], "Two commas divide the line into three cells."),
        learn("Another separator",
              "<p>Not all files use commas. This text has a <kbd>Tab</kbd> between the words. Click <strong>\u00b6</strong> to see them.</p><!--term-->"
              "<ol><li>Click <strong>Select All</strong>.</li><li>Click <strong>Convert Text to Table</strong>. Choose <strong>Tabs</strong> if it is not chosen. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Separator")], doc=doc(*["\t".join(r) for r in HOURS], tools=["totable", "select"]), after="<p>Word looks at the text and guesses the separator. Check it before you click OK.</p>", word=TIP_DATA, remember=REM[1]),
        predict("The text is Tuesday,closed and you choose Tabs as the separator. What do you get?", ["One cell with the comma in it", "Two cells", "An empty table", "Three cells"], "There is no Tab in the line, so all the text stays in one cell."),
        fill("Complete the sentences.", ["In a .csv file, the cells are", "separated by [[commas]].", "To make a table, use Convert", "[[Text]] to Table."], ["dots", "Styles"], "The letters csv stand for comma-separated values."),
        task("Find the mistake: a comma is missing",
             "<p>These lines should make a table with <strong>3 columns</strong> and <strong>4 rows</strong>. In one line, the separator between the last two pieces of data is missing.</p><ol><li>Find the line and type the comma.</li><li>Convert all four lines to a table.</li></ol>",
             (d := doc("Thing,Color,Price", "Pocket clock,gold,24.50", "Clock mug,blue 8.75", "Paper sundial,white,3.20", tools=["totable", "select"])), "Look at the line with the mug. Change the space between blue and 8.75 to a comma.",
             [TAB("The table has 3 columns and 4 rows", "Select the four lines. Convert Text to Table, 3 columns, Commas.", rows=4, cols=3), TAB("Every cell has the right words", "Undo, check the commas and convert again.", cells=shop), LACKS(",", "There are no commas left", "The commas are the separators. Convert the text.")],
             (lambda s: (s.d.__setitem__("paras", table(shop, W3)), s.say("Type a comma in place of the space between blue and 8.75.", "Select All. Convert Text to Table: 3 columns, separate at Commas."))[-1])(Sol(d))),
        task("Your turn: data from a file",
             "<p>Put the data of <strong>clocks.csv</strong> under the line <strong>Our five oldest clocks:</strong> and make it a table. The last sentence stays below the table.</p>",
             (d := doc("Our five oldest clocks:", "", "Please do not touch them. They are older than you.", tools=["insfile", "totable", "select"], files=[{"name": "tickets.csv", "paras": csv(TICKETS)}, {"name": "clocks.csv", "paras": csv(CLOCKS)}])), "Click on the empty line first. There are two files, so read the name.",
             [TAB("The table has 3 columns and 6 rows", "Insert clocks.csv, then convert the text.", rows=6, cols=3), TAB("Every cell has the data of clocks.csv", "Choose the right file and do not change the data.", cells=CLOCKS), TAB("The table is under the first line", "Click on the empty line before you insert the file.", after=1), LACKS(",Tower", "There are no commas between the data", "Convert the text to a table.")],
             (lambda s: (s.d["paras"].__setitem__(slice(1, 2), table(CLOCKS, W3)), s.say("Click on the empty line. Text from File: clocks.csv.", "Select the six new lines. Convert Text to Table: 3 columns, Commas."))[-1])(Sol(d))),
    ))

    out.append(lesson(
        "sort-a-table-and-keep-rows-together", "Sort a Table and Keep Rows Together", "Sort by one or two columns, and keep each row whole.",
        learn("The whole row moves",
              "<p>Each row is about one clock. When you sort, the whole row must move.</p><!--term-->"
              "<ol><li>Click in the table and click <strong>Sort</strong>.</li><li>Leave the tick at <strong>My list has a header row</strong>.</li><li>Sort by <strong>Year</strong>, type <strong>Number</strong>, <strong>Ascending</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Row data")], image=img("sort-whole-rows"), doc=doc(*table(CLOCKS, W3), "", tools=["sort", "select"]), after="<p>The sundial is the oldest. It is still in the garden: its room moved with it.</p>", word=SORTT, cheat=cheat(("Table Layout > Sort", "Sorts the rows of a table"))),
        quiz("Why do you tick Header row?", ["So that the top row stays at the top", "So that the top row is bold", "So that the table gets a new row", "So that only the top row is sorted"], "Without it, the word Year is sorted with the numbers."),
        learn("Two sorts at once",
              "<p>Two clocks are in the tower and two are in the garden. Which one comes first? The second sort decides.</p><!--term-->"
              "<ol><li>Open <strong>Sort</strong>. Sort by <strong>Room</strong>, <strong>Text</strong>, <strong>Ascending</strong>.</li><li>Then by <strong>Clock</strong>, <strong>Text</strong>, <strong>Ascending</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Then by")], doc=doc(*table(CLOCKS, W3), "", tools=["sort", "select"]), after="<p>Cafe, Garden, Tower. In the garden, <strong>Sundial</strong> comes before <strong>Water clock</strong>.</p>", word=TIP_ROWS, remember=REM[2]),
        predict("You sort by Price, Descending. Which ticket is in the first row under the header?", ["The most expensive one", "The cheapest one", "The first one from A to Z", "The newest one"], "Descending goes from the biggest number to the smallest."),
        fill("Complete the sentences.", ["The second sort is called", "[[Then by]].", "For years and prices, choose", "the type [[Number]]."], ["Text", "Header row"], "As text, 1130 comes before 950."),
        task("Find the mistake: the wrong type",
             "<p>This table should start with the <strong>oldest</strong> clock. Somebody sorted the years as <strong>Text</strong>, so 950 is at the bottom.</p><p>Sort it again, the right way.</p>",
             (d := doc(*table([CLOCKS[0], *sorted(CLOCKS[1:], key=lambda r: r[2])], W3), "", tools=["sort", "select"])), "Sort by Year, type Number, Ascending.",
             [TAB("The rows are in order, from the oldest to the newest", "Sort by Year, type Number, Ascending.", cells=by(CLOCKS, 2, True))], Sol(d).table(table(by(CLOCKS, 2, True), W3), "Click in the table. Sort by Year, Number, Ascending, with a header row.")),
        task("Your turn: room, then year",
             "<p>Sort the table by <strong>Room</strong> in <strong>descending</strong> order, then by <strong>Year</strong> in <strong>descending</strong> order. The header row stays at the top.</p>",
             (d := doc(*table(CLOCKS, W3), "", tools=["sort", "select"])), "Room is text. Year is a number. Both are descending.",
             [TAB("The rows are in the right order and every row is whole", "Sort by Room, Text, Descending. Then by Year, Number, Descending.", cells=(x := [CLOCKS[0], CLOCKS[1], CLOCKS[5], CLOCKS[4], CLOCKS[3], CLOCKS[2]]))], Sol(d).table(table(x, W3), "Click in the table. Sort by Room, Text, Descending. Then by Year, Number, Descending.")),
    ))

    tours = [["Tour", "Times"], ["Tower", "10:00"], ["Workshop", "14:00"]]
    tours2 = [["Tour", "Times", ""], ["Tower", "10:00", "11:30"], ["Workshop", "14:00", ""]]
    more = [TICKETS[0], TICKETS[1], TICKETS[2], ["Student", "4.00", "60"], TICKETS[3], TICKETS[4]]
    W2 = [8, 8]
    LAY = ["rows", "splitcells", "select"]
    out.append(lesson(
        "add-delete-and-split-in-the-right-place", "Add, Delete and Split in the Right Place", "Put new rows, columns and cells exactly where the task says.",
        learn("A new row in the middle",
              "<p>A task may say: <em>insert a new row after Night tour</em>. Your cursor decides where it goes.</p>"
              "<ol><li>Click in <strong>Night tour</strong>.</li><li>Click <strong>Insert Below</strong>.</li><li>Type <strong>Student</strong>, press <kbd>Tab</kbd>, type <strong>4.00</strong>, press <kbd>Tab</kbd> and type <strong>60</strong>.</li></ol>",
              image=img("rows-columns-split"), doc=doc(*table(TICKETS, W3), "", tools=LAY), after="<p>The buttons show when your cursor is in the table.</p>", word=ROWW, cheat=cheat(("Insert Below", "A new row under the cursor"))),
        quiz("You select a row and press the Delete key. What happens?", ["The words go, but the row stays", "The row goes", "The whole table goes", "Nothing happens"], "To take away the row, use Table Layout > Delete > Delete Rows."),
        learn("One cell becomes two",
              "<p>The tower tour has two times now. Split its cell, and leave the other cells as they are.</p>"
              "<ol><li>Click in <strong>10:00</strong>.</li><li>Click <strong>Split Cells</strong>. Leave <strong>2</strong> columns and <strong>1</strong> row. Click <strong>OK</strong>.</li><li>Click in the new cell and type <strong>11:30</strong>.</li></ol>",
              doc=doc(*table(tours, W2), "", tools=LAY), after="<p>The other rows did not change.</p>", word=tip("copy the new data exactly", "Look at capitals, full stops and decimal places. If the task says 4.00, do not type 4."), cheat=cheat(("Split Cells", "Makes one cell into more cells")), remember=REM[3]),
        predict("Your cursor is in the second column. You click Insert Left. Where is the new column?", ["Between the first and the second column", "After the second column", "Before the first column", "At the right end of the table"], "Left and right count from the cell with the cursor."),
        fill("Complete the sentences.", ["To take away a row, use", "Delete > Delete [[Rows]].", "To make two cells from one,", "use [[Split Cells]]."], ["Merge Cells", "Words"], "Merge Cells does the opposite."),
        task("Find the mistake: the row is in the wrong place",
             "<p>The row <strong>Student, 4.00, 60</strong> should be directly under <strong>Night tour</strong>. It is at the bottom, and there is an empty row too.</p><p>Fix the table, so that it has six rows in the right order.</p>",
             (d := doc(*table([*TICKETS[:4], ["", "", ""], TICKETS[4], ["Student", "4.00", "60"]], W3), "", tools=LAY)), "Insert a row below Night tour and type the data there. Then delete the last row and the empty row.",
             [TAB("The table has six rows", "Delete the rows that should not be there.", rows=6), TAB("All the rows are in the right place", "Student is under Night tour. There is no empty row.", cells=more)], Sol(d).table(table(more, W3), "Click in Night tour. Insert Below. Type Student, 4.00, 60.", "Click in the last row. Delete Rows.", "Click in the empty row. Delete Rows.")),
        task("Your turn: three changes",
             "<ol><li>Delete the column <strong>Places</strong>.</li><li>Insert a row directly <strong>above</strong> <strong>School group</strong> with the data <strong>Clock keeper</strong> and <strong>0.00</strong>.</li><li>Split the cell <strong>12.00</strong> into <strong>2 columns</strong>, and type <strong>with cocoa</strong> in the new cell.</li></ol>",
             (d := doc(*table(TICKETS, W3), "", tools=LAY)), "Do the three steps in this order. After the split, the other rows have one wide price cell.",
             [TAB("The column Places is gone", "Click in it. Delete Columns.", lacks=["Places", "80"]), TAB("The cells are right, with the new row and the split cell", "Compare each row with the task.", rows=6, cells=[["Ticket", "Price", "Price"], ["Day ticket", "6.50", "6.50"], ["Night tour", "12.00", "with cocoa"], ["Family ticket", "15.00", "15.00"], ["Clock keeper", "0.00", "0.00"], ["School group", "45.00", "45.00"]])],
             Sol(d).table(table([["Ticket", "Price", ""], ["Day ticket", "6.50", ""], ["Night tour", "12.00", "with cocoa"], ["Family ticket", "15.00", ""], ["Clock keeper", "0.00", ""], ["School group", "45.00", ""]], [5.3, 2.6, 2.6], merge=[(r, 1, 1, 2) for r in (0, 1, 3, 4, 5)]),
                          "Click in Places. Delete Columns.", "Click in School group. Insert Above. Type Clock keeper and 0.00.", "Click in 12.00. Split Cells: 2 columns, 1 row. Type with cocoa in the new cell.")),
    ))

    LINE = ["lines", "design", "select"]
    H3 = lambda sh=None, lines=None: table(HOURS, W3, sh=(lambda r, c: sh if sh and r == 0 else "none"), lines=lines)   # noqa: E731
    out.append(lesson(
        "borders-thick-thin-and-hidden", "Borders: Thick, Thin and Hidden", "Make the outside lines thick, the inside lines thin, or hide them.",
        learn("Two weights",
              "<p>Tasks often ask for a thick line around the table and thin lines inside.</p><!--term-->"
              "<ol><li>Click in the table and click <strong>Borders and Shading</strong>.</li><li>Apply to: <strong>Table</strong>. Outside lines: <strong>3 pt</strong>. Inside lines: <strong>0.5 pt</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Line weight")], image=img("borders-of-a-table"), doc=doc(*H3(), "", tools=LINE), after="<p>A thick line keeps the table together. Thin lines divide the cells.</p>", word=BORDW, cheat=cheat(("Borders and Shading", "Weight of the outside and inside lines"))),
        quiz("A task says: all gridlines must be shown when printed. What does it mean?", ["The table needs borders", "The table needs no borders", "The page needs a grid", "Only the outside line is needed"], "Only real borders are printed. The dotted gridlines on the screen are not."),
        learn("Hide the lines",
              "<p>Sometimes a table should not look like a table. Then you hide the lines.</p><!--term-->"
              "<ol><li>Open <strong>Borders and Shading</strong>. Choose <strong>No line</strong> for the outside and the inside.</li><li>Look at the dotted lines. They are only on the screen.</li><li>Now give only the header row a line: click in it, click <strong>Select</strong> &gt; <strong>Select Row</strong>, open the box, choose <strong>Selected cells</strong> and an outside line of <strong>1.5 pt</strong>.</li></ol>",
              terms=[term("Gridlines")], doc=doc(*H3(), "", tools=LINE), after="<p>Text in a table with hidden lines is always lined up. You do not need any tab stops.</p>", word=TIP_LINES, remember=REM[4]),
        predict("A table has no borders. You print the page. What do you see around the words?", ["Nothing", "Dotted lines", "Thin black lines", "A grey box"], "Gridlines are only a help on the screen."),
        fill("Complete the sentences.", ["The thickness of a line is its", "[[weight]].", "It is measured in [[points]]."], ["shading", "pixels"], "A line of 3 pt is about 1 mm thick."),
        task("Find the mistake: thick and thin the wrong way round",
             "<p>The task asked for an outside line of <strong>2.25 pt</strong> and inside lines of <strong>0.5 pt</strong>. Somebody did the opposite.</p>",
             (d := doc(*H3(lines=(0.5, 2.25)), "", tools=LINE)), "Apply to: Table.", [TIS("The outside line is 2.25 pt", "Use Borders and Shading, Apply to: Table.", out=2.25), TIS("The inside lines are 0.5 pt", "Use Borders and Shading, Apply to: Table.", in_=0.5)],
             Sol(d).table(H3(lines=(2.25, 0.5)), "Click in the table. Borders and Shading: Table, Outside 2.25 pt, Inside 0.5 pt.")),
        task("Your turn: a box with a grey header",
             "<ol><li>An outside line of <strong>1.5 pt</strong> around the table.</li><li><strong>No</strong> lines inside.</li><li><strong>Light Grey</strong> shading for the three cells of the <strong>header row</strong> only.</li></ol>",
             (d := doc(*H3(), "", tools=LINE)), "Set the lines first. Then click in the top row, choose Select Row and use Shading.",
             [TIS("The outside line is 1.5 pt", "Use Borders and Shading.", out=1.5), TIS("There are no lines inside", "Inside lines: No line.", in_=0), TAB("The header row is shaded", "Select the top row and use Shading.", head_shaded=True), TAB("The other rows are not shaded", "Choose No Color for them.", body_shaded=False)],
             Sol(d).table(H3("lightgrey", (1.5, 0)), "Click in the table. Borders and Shading: Table, Outside 1.5 pt, Inside No line.", "Click in the top row. Select Row. Shading: Light Grey.")),
    ))

    CELLS = ["cells", "align", "select", "rows"]
    side = [["Week", "Day", "Opens"], ["", "Monday", "10:00"], ["", "Friday", "12:00"]]
    base = "ls:1 sa:0"
    out.append(lesson(
        "row-height-alignment-and-turned-text", "Row Height, Alignment and Turned Text", "Set the height of a row, and put the text where you want it in the cell.",
        learn("Up, middle and down",
              "<p>Horizontal alignment is left, center or right. In a cell, you can also choose the top, the middle or the bottom.</p><!--term--><!--term-->"
              "<ol><li>Click in the top row and click <strong>Row Height</strong>. Type <strong>1.5</strong> for the selected rows. Click <strong>OK</strong>.</li><li>Click <strong>Select</strong> &gt; <strong>Select Row</strong>.</li><li>Click <strong>Vertical Alignment</strong> &gt; <strong>Center</strong>.</li></ol>",
              terms=[term("Row height"), term("Vertical alignment")], image=img("inside-a-cell"), doc=doc(*table(HOURS, W3), "", tools=CELLS), after="<p>A header row with some space is easier to read.</p>", word=CELLW, cheat=cheat(("Table Layout > Height", "Exact height of a row"), ("Vertical Alignment", "Top, center or bottom of a cell"))),
        quiz("The row height is set to at least 1 cm. You type four lines of text in a cell. What happens?", ["The row gets taller", "The text is cut off", "The letters get smaller", "The text goes to the next cell"], "At least means: 1 cm or more. With Exactly, the text would be cut off."),
        learn("Turn the text",
              "<p>A long heading over a narrow column looks better when it reads up.</p><!--term-->"
              "<ol><li>Click in the tall cell <strong>Opening times</strong>.</li><li>Click <strong>Text Direction</strong> &gt; <strong>Rotate all text 270\u00b0</strong>.</li><li>Click <strong>Vertical Alignment</strong> &gt; <strong>Center</strong>.</li></ol>",
              terms=[term("Text direction")], doc=doc(*table([["Opening times", "Monday", "10:00 to 17:00"], ["", "Friday", "12:00 to 21:00"], ["", "Sunday", "11:00 to 16:00"], ["", "Holidays", "closed"]], [2, 6, 6], head=False, merge=[(0, 0, 4, 1)]), "", tools=CELLS), after="<p>Turn only short headings. Nobody wants to read a long text with their head on one side.</p>", word=tip("center means two things", "A task may say: center the text horizontally and vertically. Then you need two settings."), remember=REM[5]),
        predict("A row is 3 cm high. The text is one line, at the bottom. Where is the empty space?", ["Above the text", "Below the text", "To the left of the text", "There is no empty space"], "The text sits at the bottom of the cell, so the space is above it."),
        fill("Complete the sentences.", ["Top, center and bottom are", "[[vertical]] alignment.", "To make text read up, use Text", "[[Direction]]."], ["horizontal", "Height"], "Left, center and right are horizontal alignment."),
        task("Find the mistake: only one kind of center",
             "<p>The task said: <em>the header row is <strong>1.2 cm</strong> high, and its text is centered <strong>horizontally and vertically</strong></em>. Only one of the three things is done.</p>",
             (d := doc(*table(HOURS, W3, f=lambda r, c: base + (" al:center" if r == 0 else "")), "", tools=CELLS)), "Select the top row. Set the height, then Vertical Alignment, Center.",
             [TIS("The header row is 1.2 cm high", "Click in the top row. Row Height, 1.2, Selected rows.", row_height={"1": 1.2}), TIS("The text of the header row is centered vertically", "Select the top row. Vertical Alignment, Center.", valign={"1": "center"}), TAB("The text of the header row is still centered horizontally", "Select the top row and click Center.", cell_align=[1, 2, "center"]), TIS("The other rows did not change", "Set their text back to the top.", valign={"2": "top", "3": "top", "4": "top"})],
             Sol(d).table(table(HOURS, W3, f=lambda r, c: base + (" al:center rh:1.2 va:m" if r == 0 else "")), "Click in the top row. Select Row. Row Height: 1.2, Selected rows.", "Vertical Alignment: Center.")),
        task("Your turn: a week plan",
             "<ol><li>All the rows are at least <strong>1.5 cm</strong> high.</li><li>The cell <strong>Week</strong> reads <strong>up</strong> (rotate 270\u00b0).</li><li>The text of <strong>all</strong> the cells is at the <strong>center</strong> vertically.</li></ol>",
             (d := doc(*table(side, [2, 6, 6], head=False, merge=[(0, 0, 3, 1)]), "", tools=CELLS)), "Row Height has the choice All rows. Use Select Table before you set the vertical alignment.",
             [TIS("All the rows are 1.5 cm high", "Row Height: All rows, 1.5.", row_height={"all": 1.5}), TIS("Week reads up", "Click in Week. Text Direction, Rotate all text 270\u00b0.", direction={"1,1": "up"}), TIS("The other cells read across", "Text Direction, Horizontal.", direction={"1,2": "", "1,3": "", "2": "", "3": ""}), TIS("All the text is centered vertically", "Select Table. Vertical Alignment, Center.", valign={"all": "center"})],
             Sol(d).table(table(side, [2, 6, 6], head=False, merge=[(0, 0, 3, 1)], f=lambda r, c: base + " rh:1.5 va:m" + (" td:up" if (r, c) == (0, 0) else "")), "Row Height: All rows, 1.5.", "Click in Week. Text Direction: Rotate all text 270\u00b0.", "Select Table. Vertical Alignment: Center.")),
    ))

    TXT = ["Night Tours", "The museum is a different place in the dark. The clocks sound louder, the stairs feel longer, and the guide carries the only lamp.", "Each tour ends in the cafe with hot chocolate.", "Tours start when the tower clock strikes eight. Please do not be late, because the clock never is.",
           "The youngest visitor so far was six years old. She was also the bravest. She asked the guide to switch off the lamp, and then she counted all the clocks in the room by listening to them.", "The guide, who has worked here for thirty years, had never done that. He tried it the next night and found one more clock than there is on the list."]
    NIGHT = [["Night", "Guide", "Places"], ["Thursday", "Imani", "20"], ["Friday", "Lucas", "24"], ["Saturday", "Theo", "24"]]

    def page6(w, words=NIGHT, gap=1.2):
        return [styled(TXT[0], LCT), cut(CONT, m=(2, 2, 2, 2)), styled(TXT[1], LCB2), styled(TXT[2], LCB2), *table(words, w), styled(TXT[3], ("LC-Body", LCB2[1], LCB2[2] + " sb:6")), styled(TXT[4], LCB2), styled(TXT[5], LCB2), *END6(gap)]
    # the space above is part of this paragraph only
    CW = 7.9
    out.append(lesson(
        "make-the-table-fit-its-column", "Make the Table Fit Its Column", "Make a wide table as wide as its text column, with no split words.",
        learn("Too wide for the column",
              "<p>This page has two columns. The table is wider than its column, so it covers the other one.</p><!--term-->"
              "<ol><li>Click in the table.</li><li>Click <strong>AutoFit</strong> &gt; <strong>AutoFit Window</strong>.</li><li>Look: the table is now as wide as the text above it.</li></ol>",
              terms=[term("AutoFit Window")], image=img("fit-the-column"), doc=paper(*page6([4.5, 4.5, 3]), page=TWOC, tools=FT, styles=style_defs(LCT, LCB2)), after="<p>In Word, a table that you bring in from a file is often as wide as the page. Check it every time.</p>", word=FITW, cheat=cheat(("AutoFit Window", "The table is as wide as the text"), ("AutoFit Contents", "Columns as wide as their words"))),
        quiz("What is the difference between AutoFit Contents and AutoFit Window?", ["Contents looks at the words, Window at the text column", "Contents is for text, Window is for pictures", "Contents makes the letters smaller", "There is no difference"], "Window fills the whole width. Contents makes a table only as wide as it needs to be."),
        learn("Exact widths",
              "<p>You can type the width of each column. The text column here is 7.9 cm wide.</p>"
              "<ol><li>Click in <strong>Night</strong>. Type <strong>3.4</strong> at <strong>Width</strong> and press <kbd>Enter</kbd>.</li><li>Click in <strong>Guide</strong> and type <strong>2.5</strong>.</li><li>Click in <strong>Places</strong> and type <strong>2</strong>.</li></ol>",
              doc=paper(*page6([4.5, 4.5, 3]), page=TWOC, tools=FT, styles=style_defs(LCT, LCB2)), after="<p>3.4 + 2.5 + 2 = 7.9 cm. It fits exactly.</p>", word=TIP_WRAP, remember=REM[6]),
        predict("The page has three columns of 5 cm each. Your table has two columns of 3 cm. Does it fit?", ["No, it is 1 cm too wide", "Yes, exactly", "Yes, with 1 cm to spare", "No, it is 3 cm too wide"], "3 + 3 = 6 cm, and there is only room for 5 cm."),
        fill("Complete the sentences.", ["To make the table as wide as", "the text, use AutoFit", "[[Window]].", "No [[word]] should break in two."], ["Contents", "page"], "Check long words after every change."),
        task("Find the mistake: over the edge",
             "<p>This table is <strong>9.5 cm</strong> wide, but its column is narrower. Make the table exactly as wide as the text column. The three table columns can have any width, but no word breaks in two.</p>",
             (d := paper(*page6([5, 2.5, 2], gap=2), page=TWOC, tools=FT, styles=style_defs(LCT, LCB2))), "Click in the table and use AutoFit Window.",
             [TIS("The table is as wide as the text column", "Use AutoFit Window.", room="full"), TAB("The data did not change", "Click Reset and try again.", cells=NIGHT)], Sol(d).table(table(NIGHT, [3.94, 1.97, 1.57]), "Click in the table. AutoFit: AutoFit Window.")),
        task("Your turn: widths from the task",
             "<p>Set the widths of the three table columns: <strong>Night 3 cm</strong>, <strong>Guide 2.6 cm</strong>, <strong>Places 1.9 cm</strong>. The table must fit in its column.</p>",
             (d := paper(*page6([5.5, 5.5, 5]), page=TWOC, tools=FT, styles=style_defs(LCT, LCB2))), "Click in a cell of the column, type the width and press Enter. Do this three times.",
             [TAB("Night is 3 cm wide", "Click in Night and type 3 at Width.", width={"1": [2.95, 3.05]}), TAB("Guide is 2.6 cm wide", "Click in Guide and type 2.6 at Width.", width={"2": [2.55, 2.65]}), TAB("Places is 1.9 cm wide", "Click in Places and type 1.9 at Width.", width={"3": [1.85, 1.95]}), TIS("The table fits in its column", "Check the three widths.", room=True)],
             Sol(d).table(table(NIGHT, [3, 2.6, 1.9]), "Click in Night. Width: 3.", "Click in Guide. Width: 2.6.", "Click in Places. Width: 1.9.")),
    ))

    out.append(lesson(
        "table-style-and-space-below", "Table Style and Space Below", "Give the table its style, and set the exact space under it.",
        learn("A style for every cell",
              "<p>House styles are for tables too. The Clock Museum has the style <strong>LC-Table</strong>.</p>"
              "<ol><li>Click in the table. Click <strong>Select</strong> &gt; <strong>Select Table</strong>.</li><li>Click <strong>Styles</strong> and choose <strong>LC-Table</strong>.</li><li>Click in some cells. The name of the style shows in the Styles list.</li></ol>",
              doc=doc(*page7(table(TICKETS, W3)), tools=S7, **ST), after="<p>The letters are smaller now, and every cell has the same style.</p>", word=STYLEW, cheat=cheat(("Select Table, then a style", "Every cell gets the style"))),
        quiz("You click in one cell and choose LC-Table. How many cells get the style?", ["One", "All of them", "One row", "One column"], "Without a selection, only the paragraph with the cursor changes. So select the table first."),
        learn("The space below the table",
              "<p>The text sticks to the table. A table has no setting for the space below it, so use the next paragraph.</p>"
              "<ol><li>Click in the paragraph under the table: <strong>Children under five</strong>.</li><li>Open the <strong>Paragraph box</strong>.</li><li>Type <strong>12</strong> at <strong>Before</strong> and click <strong>OK</strong>.</li></ol>",
              image=img("space-below-a-table"), doc=doc(*page7(TT()), tools=S7, **ST), after="<p>Change only this paragraph. Do not change the style LC-Body, or all the text moves.</p>", word=TIP_SPACE, cheat=cheat(("Before, on the next paragraph", "Space below a table")), remember=REM[7]),
        predict("The style LC-Table has 0 pt after. The next paragraph has 9 pt before. How big is the space below the table?", ["9 pt", "0 pt", "18 pt", "12 pt"], "The table gives nothing, and the paragraph gives 9 pt."),
        fill("Complete the sentences.", ["First select the whole", "[[table]], then choose the style.", "For the space below it, set", "[[Before]] on the next paragraph."], ["After", "row"], "Change only the paragraph under the table."),
        task("Find the mistake: a forgotten row and an empty line",
             "<p>Two things are wrong here:</p><ul><li>One row does not have the style <strong>LC-Table</strong>.</li><li>There is an empty line under the table. There should be <strong>12 pt</strong> of space.</li></ul>",
             (d := doc(*(lambda q: [*q[:17], "", *q[17:]])(page7(TT(f=lambda r, c: TB if r != 3 else base, look=lambda r, c: LCB3[1] if r != 3 else ""))), tools=S7, **ST)), "Look at the size of the letters in each row. Delete the empty line, then set Before on the paragraph under the table.",
             [TIS("Every cell has the style LC-Table", "Select the table and choose LC-Table.", style="LC-Table"), NO_BLANK, TIS("There are 12 pt below the table", "Click in the paragraph under the table. Paragraph box, Before 12.", after=12)],
             (lambda s: (s.d.__setitem__("paras", page7(TT(), 12)), s.say("Select the whole table. Styles: LC-Table.", "Click on the empty line and press Delete.", "Click in Children under five. Paragraph box: Before 12."))[-1])(Sol(d))),
        task("Your turn: style, header and space",
             "<ol><li>Apply the style <strong>LC-Table</strong> to the whole table.</li><li>Shade the header row <strong>Light Blue</strong> and make its text <strong>bold</strong>.</li><li>Set <strong>15 pt</strong> of space below the table.</li></ol>",
             (d := doc(*page7(table(HOURS, W3)), tools=[*S7, "biu"], **ST)), "Apply the style first. Then select the top row for the shading and Bold.",
             [TIS("Every cell has the style LC-Table", "Select the table and choose LC-Table.", style="LC-Table"), TAB("The header row is shaded", "Select the top row and use Shading.", head_shaded=True), TAB("The other rows are not shaded", "Choose No Color for them.", body_shaded=False), TAB("The header row is bold", "Select the top row and click Bold.", head_look={"bold": True}), TIS("There are 15 pt below the table", "Click in the paragraph under the table. Paragraph box, Before 15.", after=15)],
             (lambda s: (s.d.__setitem__("paras", page7(TT(HOURS, look=lambda r, c: ("b " if r == 0 else "") + LCB3[1], sh=lambda r, c: "lightblue" if r == 0 else "none"), 15)), s.say("Select Table. Styles: LC-Table.", "Select the top row. Shading: Light Blue. Click Bold.", "Click in Children under five. Paragraph box: Before 15."))[-1])(Sol(d))),
    ))

    KH, KB, KT = ("KF-Head", "b f:georgia s:24", "al:center ls:1 sa:10"), ("KF-Text", "f:arial s:11", "ls:1.2 sa:6"), ("KF-Table", "f:arial s:10", "ls:1 sa:0")
    KITE = [["Workshop", "Time", "Places"], ["Paper kites", "10:30", "24"], ["Box kites", "13:00", "12"], ["Dragon kites", "11:30", "8"], ["Kite photos", "15:00", "15"]]

    def kite(cells=(), sb=""):
        return [styled("Hill Top Kite Festival", KH), cut(CONT, m=(2.54,) * 4), styled("Once a year, the sky above Hill Top is full of fish, dragons and one flying sofa. Everybody can bring a kite.", KB), styled("If you do not have a kite, you can make one here. These are the workshops:", KB), *(cells or [""]),
                styled("All the workshops are in the big tent. Wind is free, but we cannot promise it.", ("KF-Text", KB[1], KB[2] + sb)), styled("Last year the longest kite was 41 m2 of old curtains. It flew for six minutes and landed on the bakery.", KB), styled("The festival starts at ten and ends when the last kite is down. Bring a warm coat, some string and a friend who can run fast.", KB), cut(CONT, cols=2, gap=1.5, m=(2.54,) * 4), styled("Hill Top is a ten minute walk from the station. Follow the fish.", KB)]
    KP = {}
    out.append(lesson(
        "section-5-quiz-and-exam-task", "Section 5 Quiz and Exam Task", "Check what you know, then finish the notice for a kite festival.",
        learn("What you can do now", "<p>You have finished the first seven lessons. Now you can:</p><ul><li>make a table from a .csv file</li><li>sort a table and keep the rows whole</li><li>add, delete and split in the right place</li><li>set thick, thin and hidden lines</li><li>set the row height, the vertical alignment and the text direction</li><li>make a table fit its column</li><li>give it a style and exact space below</li></ul><p>This lesson has a short quiz and an exam-style task.</p>"),
        quiz("What stands between the cells in a .csv file?", ["Commas", "Full stops", "Lines", "Colors"], "The file is plain text. Word makes the cells."),
        true_false("When you sort a table, only one column moves.", False, "False. The whole row moves, so the data stays together."),
        quiz("You need a new row under Friday. What do you do?", ["Click in Friday, then Insert Below", "Click in Friday, then Insert Above", "Click at the end of the table and press Tab", "Press Enter in Friday"], "Pressing Tab in the last cell adds a row at the bottom only."),
        quiz("Which lines are printed?", ["Borders", "Gridlines", "Both", "Neither"], "Gridlines only help you on the screen."),
        true_false("Vertical alignment can put text in the middle of a tall cell.", True, "True. Choose center in the Vertical Alignment menu."),
        quiz("A table in a page with two columns is too wide. Which button helps?", ["AutoFit Window", "Text Direction", "Sort", "Split Cells"], "It makes the table as wide as the text column."),
        quiz("Where do you set 12 pt below a table?", ["Before, on the next paragraph", "After, on the last cell", "Row Height", "Borders and Shading"], "A table has no setting for the space under it."),
        fill("Complete the sentences.", ["The thickness of a line is its", "[[weight]].", "In a sort, keep the [[header row]]", "at the top."], ["shade", "last row"], "Tick Header row in the Sort box."),
        task("Exam task: Hill Top Kite Festival",
             "<p>Finish this notice for a kite festival.</p><ol><li>Click on the empty line. Insert the file <strong>kites.csv</strong> and make it a table with 3 columns. <em>(1 mark)</em></li><li>Insert a row directly under <strong>Box kites</strong>: <strong>Knots</strong>, <strong>14:00</strong>, <strong>20</strong>. <em>(1 mark)</em></li><li>Sort the table by <strong>Places</strong>, as numbers, in <strong>ascending</strong> order. The header row stays at the top. <em>(1 mark)</em></li>"
             "<li>Give the whole table the style <strong>KF-Table</strong>. <em>(1 mark)</em></li><li>Lines: <strong>2.25 pt</strong> outside and <strong>0.5 pt</strong> inside. Shade the header row <strong>Light Grey</strong>. <em>(2 marks)</em></li><li>The table is exactly as wide as the text column. <em>(1 mark)</em></li><li><strong>12 pt</strong> of space below the table. <em>(1 mark)</em></li><li>Make the <strong>2</strong> in <strong>m2</strong> a superscript. <em>(1 mark)</em></li><li>Replace every <strong>workshop</strong> in small letters with <strong>lesson</strong>. <em>(1 mark)</em></li><li>Save the document as <strong>KITES</strong>, a <strong>Word Document</strong>, in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li></ol>",
             (d := paper(*kite(), page=KP, styles=style_defs(KH, KB, KT), tools=["insfile", "totable", "rows", "sort", "styles", "lines", "design", "fit", "para", "case", "find", "select", "save"], files=[{"name": "kites.csv", "paras": csv(KITE)}], save={"folders": FOLDERS, "name": "Document1"})),
             "Do the steps in this order. Tick Match case for the last replace, so that the heading Workshop in the table stays as it is.",
             [TAB("The table has 3 columns and 6 rows", "Convert the text to a table and add one row.", rows=6, cols=3), TAB("The rows are whole and in the right order", "Sort by Places, Number, Ascending, with a header row.", cells=(ks := by([KITE[0], *KITE[1:3], ["Knots", "14:00", "20"], *KITE[3:]], 2, True))), TIS("Every cell has the style KF-Table", "Select the table and choose the style.", style="KF-Table"), TIS("The lines are 2.25 pt outside and 0.5 pt inside", "Use Borders and Shading.", out=2.25, in_=0.5),
              TAB("Only the header row is shaded", "Select the top row and use Shading.", head_shaded=True, body_shaded=False), TIS("The table is as wide as the text column", "Use AutoFit Window.", room="full"), TIS("There are 12 pt below the table", "Click in the paragraph under the table. Paragraph box, Before 12.", after=12), chk("format", "The 2 in m2 is a superscript", "The 2 is {got}.", words="m2", part="2", is_={"script": "sup"}), HAS("These are the lessons", "The word workshop is replaced in the text", "Use Replace All."), LACKS("workshops", "No workshop in small letters is left", "Use Replace All with Match case."), SAVED("KITES")],
             (lambda s: (s.d.__setitem__("paras", kite(table(ks, [2.4, 2.4, 2.4], look=KT[1], f="st:x-KF-Table " + KT[2], sh=lambda r, c: "lightgrey" if r == 0 else "none", lines=(2.25, 0.5)), " sb:12")), s.say("Click on the empty line. Text from File: kites.csv. Convert Text to Table: 3 columns, Commas.", "Click in Box kites. Insert Below. Type Knots, 14:00, 20.", "Sort by Places, Number, Ascending, with a header row.", "Select Table. Styles: KF-Table.", "Borders and Shading: Table, 2.25 pt and 0.5 pt. Select the top row. Shading: Light Grey.", "AutoFit: AutoFit Window.", "Click in All the workshops. Paragraph box: Before 12."),
                         s.look("m2", "sup", "Select the 2 in m2. Click Superscript.", part="2"), s.replace("workshop", "lesson", "Tick Match case. "), s.save("KITES"))[-1])(Sol(d)), project=True, word=TIP_NAME),
        learn("Now try it in Word", "<p>Do the same task in the real program.</p><ol><li>Download the practice file and the file <strong>kites.csv</strong>. Open the document in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do the ten steps of the exam task above.</li><li>Open <strong>Print Preview</strong> and look at the lines and the width of the table.</li></ol>", practice=True, after="<p>Compare your document with the model answer. Click in the table and look at the Table Layout tab.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(5, lessons())
