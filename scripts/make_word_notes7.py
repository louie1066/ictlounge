"""Builds content/word-course/notes-7.json (Word Basic, Section 7 notes). Run: python3 scripts/make_word_notes7.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section5 import styled
from make_word_section7 import ALIGN, CELLS, DELETE, HEAD, INSERT, LOOK, MERGE, REM, ROWS, SPLIT, T, TABS, WIDTH, table


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution), "explain": explain}


C = []
JOBS = [("Job", "Who", "Day"), ("Water the plants", "Ivo", "Monday"), ("Feed the fish", "Sana", "Friday")]
C.append({
    "id": "when-a-table-helps", "lesson": "when-a-table-helps", "title": "When a table helps",
    "intro": "<p>Use a table when several things have the <strong>same kinds of facts</strong>. Each thing gets a row, and each kind of fact gets a column.</p><p>Do not use a table for a story or a letter. For steps or rules, use a list.</p>",
    "terms": terms("Table", "Row", "Column", "Cell"),
    "steps": ["Ask: does each thing have the same kinds of facts?", "Give each thing its own <strong>row</strong>.", "Give each kind of fact its own <strong>column</strong>.", "To read a table, find the row and go across to the right column."],
    "word": CELLS, "images": [img("when-a-table-helps"), img("parts-of-a-table")],
    "example": {"title": "Who does what?", "intro": "<p>Find out who feeds the fish. Then change the day to <strong>Thursday</strong>.</p>", "doc": doc(*table(*JOBS), ""),
                "explain": ["Look down the first column to <strong>Feed the fish</strong>.", "Go across to the column <strong>Who</strong>. It is Sana.", "Click in the cell <strong>Friday</strong> and type over it."]},
    "mistakes": [{"wrong": "Using rows of spaces to make columns", "why": "The columns move as soon as you change a word or the font.", "right": "Use a table"},
                 {"wrong": "Putting two facts in one cell", "why": "Nobody can compare \u201c3 kg, blue\u201d with \u201cred, 2 kg\u201d.", "right": "Make a column for the weight and a column for the colour"}],
    "practice": [
        task("Easy", "One missing fact", "<p>Sana has a new job: she waters the plants on <strong>Tuesday</strong>. Fill in the empty cells.</p>", doc(*table(JOBS[0], ("Water the plants", "", ""), JOBS[2]), ""), [*table(JOBS[0], ("Water the plants", "Sana", "Tuesday"), JOBS[2]), ""],
             "<p>Find the row Water the plants. Type Sana under Who and Tuesday under Day.</p>"),
        task("Medium", "From sentences to a table", "<p>Put these facts in the table: The small tent sleeps 2 people and weighs 3 kg. The big tent sleeps 6 people and weighs 9 kg.</p>", doc(*table(("Tent", "People", "Weight"), ("Small", "", ""), ("Big", "", "")), ""),
             [*table(("Tent", "People", "Weight"), ("Small", "2", "3 kg"), ("Big", "6", "9 kg")), ""], "<p>Each tent has a row. The number of people goes under People, and the weight goes under Weight.</p>")],
    "remember": REM[1]})
C.append({
    "id": "insert-a-table", "lesson": "insert-a-table", "title": "Insert a table and move with Tab",
    "intro": "<p>A new table goes where the cursor is. Word asks for the number of <strong>columns first</strong>, then the number of rows.</p><p>It does not matter if you choose too few rows. <kbd>Tab</kbd> in the last cell makes a new one.</p>",
    "terms": terms("Table grid", "Tab key"),
    "steps": ["Click the empty line where you want the table.", "Click <strong>Insert</strong> &gt; <strong>Table</strong>.", "Point at the squares until you see the right size, such as <strong>3x4 Table</strong>. Then click.", "Type in the first cell and press <kbd>Tab</kbd>.", "In the last cell, press <kbd>Tab</kbd> for a new row."],
    "word": {**INSERT, "win": TABS["win"]}, "images": [img("insert-a-table-grid"), img("tab-between-cells")],
    "example": {"title": "A small table for two films", "intro": "<p>Make a table with 2 columns and 3 rows on the empty line.</p>", "doc": doc(styled("Film Night", "h1"), "", "Bring your own popcorn.", tools=["table"]),
                "explain": ["Click the empty line. Click <strong>Table</strong> and choose <strong>2x3</strong>.", "Type <strong>Film</strong>, press <kbd>Tab</kbd> and type <strong>Time</strong>.", "Fill in two films. Then press <kbd>Tab</kbd> in the last cell to make room for one more."]},
    "mistakes": [{"wrong": "Pressing Enter to go to the next cell", "why": "Enter starts a new line inside the same cell, and the row gets taller.", "right": "Press Tab"},
                 {"wrong": "Mixing up columns and rows", "why": "2x5 Table is a tall table: 2 columns and 5 rows.", "right": "Read the size as columns, then rows"}],
    "practice": [
        task("Easy", "One more row", "<p>Add a row for <strong>Rosa</strong>. Her birthday is on <strong>12 August</strong>.</p>", doc(*table(("Name", "Birthday"), ("Ivo", "3 May")), "", tools=["table"]), [*table(("Name", "Birthday"), ("Ivo", "3 May"), ("Rosa", "12 August")), ""],
             "<p>Click after 3 May, in the last cell. Press Tab, type Rosa, press Tab and type 12 August.</p>"),
        task("Medium", "A table of drinks", "<p>Insert a table with 2 columns and 3 rows on the empty line. Type <strong>Drink</strong> and <strong>Price</strong> in the top row. Add tea for 1.20 and milk for 0.90.</p>", doc(styled("Drinks", "h1"), "", "Please bring your own cup.", tools=["table"]),
             [styled("Drinks", "h1"), *table(("Drink", "Price"), ("Tea", "1.20"), ("Milk", "0.90")), "Please bring your own cup."], "<p>Click the empty line, click Table and choose 2x3. Type each word and press Tab after it.</p>")],
    "remember": REM[2]})
BAND = [("Name", "Plays"), ("Tomas", "Drums"), ("Mia", "Guitar"), ("Idris", "Piano")]
C.append({
    "id": "add-and-delete-rows-and-columns", "lesson": "add-and-delete-rows-and-columns", "title": "Add and delete rows and columns",
    "intro": "<p>The <strong>Table Layout</strong> tab changes the size of a table. All its tools start from the cell with the cursor, so click in the right row or column first.</p>",
    "terms": terms("Table Layout tab", "Insert Below"),
    "steps": ["Click in the row or column beside the place for the new one.", "On the <strong>Table Layout</strong> tab, click <strong>Insert Above</strong>, <strong>Insert Below</strong>, <strong>Insert Left</strong> or <strong>Insert Right</strong>.", "To take a row away, click in it. Then click <strong>Delete</strong> &gt; <strong>Delete Rows</strong>.", "To empty cells, select them and press the <kbd>Delete</kbd> key."],
    "word": {**ROWS, "note": ROWS["note"] + " The <strong>Delete</strong> button is on the same tab. " + DELETE["note"]}, "images": [img("insert-rows-and-columns"), img("delete-key-or-delete-rows")],
    "example": {"title": "The school band", "intro": "<p>Rosa has joined the band, and Mia has left.</p>", "doc": doc(*table(*BAND), "", tools=["rows"]),
                "explain": ["Click <strong>Idris</strong> and click <strong>Insert Below</strong>. Type <strong>Rosa</strong>, press <kbd>Tab</kbd> and type <strong>Violin</strong>.", "Click <strong>Mia</strong>. Click <strong>Delete</strong> &gt; <strong>Delete Rows</strong>.", "Click <strong>Plays</strong> and click <strong>Insert Right</strong>. Now there is room for a phone number."]},
    "mistakes": [{"wrong": "Pressing the Delete key to remove a row", "why": "The words go, but an empty row stays in the table.", "right": "Table Layout > Delete > Delete Rows"},
                 {"wrong": "Leaving empty rows to make space", "why": "The reader thinks that something is missing. A screen reader reads the empty cells too.", "right": "Delete the empty rows"}],
    "practice": [
        task("Easy", "Take one away", "<p><strong>Tomas</strong> has left the band. Delete his row.</p>", doc(*table(*BAND), "", tools=["rows"]), [*table(BAND[0], BAND[2], BAND[3]), ""], "<p>Click Tomas. Click Delete, then Delete Rows.</p>"),
        task("Medium", "In the right place", "<p>Add <strong>Lena</strong>, who plays the <strong>flute</strong>, between Tomas and Mia.</p>", doc(*table(*BAND), "", tools=["rows"]), [*table(BAND[0], BAND[1], ("Lena", "Flute"), BAND[2], BAND[3]), ""],
             "<p>Click Tomas and click Insert Below, or click Mia and click Insert Above. Then type Lena, press Tab and type Flute.</p>")],
    "remember": REM[3]})
WALK = [("Walk", "Length (km)", "Time"), ("Lake", "4", "1 hour"), ("Forest", "9", "3 hours")]
C.append({
    "id": "header-row-borders-and-shading", "lesson": "header-row-borders-and-shading", "title": "Header row, borders and shading",
    "intro": "<p>The top row should say what is in each column. Do three things with it:</p><ul><li>Switch on <strong>Header Row</strong>, for Word and for screen readers.</li><li>Make it <strong>bold</strong>.</li><li>Give it <strong>shading</strong> with good contrast.</li></ul>",
    "terms": terms("Header row", "Table Design tab", "Border", "Shading"),
    "steps": ["Click in the table. On the <strong>Table Design</strong> tab, tick <strong>Header Row</strong>.", "Select the top row and make it bold.", "Click <strong>Shading</strong> and choose a light colour.", "To change the lines, select the table and click <strong>Borders</strong>."],
    "word": {**LOOK, "path": HEAD["path"], "note": HEAD["note"] + " <strong>Shading</strong> and <strong>Borders</strong> are on the Table Design tab too."}, "images": [img("a-header-row"), img("shading-and-contrast")],
    "example": {"title": "A top row that stands out", "intro": "<p>Make the top row of this table easy to see.</p>", "doc": doc(*table(*WALK, head=False), "", tools=["design", "biu", "colour"]),
                "explain": ["Click in the table and click <strong>Header Row</strong>.", "Click <strong>Select</strong> &gt; <strong>Select Row</strong>, then click <strong>B</strong>.", "Click <strong>Shading</strong> and choose <strong>Light Yellow</strong>. Then try <strong>Dark Blue</strong>: Word shows normal text in white on it."]},
    "mistakes": [{"wrong": "Black text on strong blue shading", "why": "The contrast is weak, so many people cannot read it.", "right": "Choose light shading, or make the text white"},
                 {"wrong": "Units in every cell, such as 4 km, 9 km", "why": "It is a lot to read, and the numbers do not line up.", "right": "Put the unit in the header row: Length (km)"}],
    "practice": [
        task("Easy", "Too dark", "<p>The top row is hard to read. Change its shading to <strong>Light Green</strong>.</p>", doc(*table(*WALK, bold=True, shade="blue"), "", tools=["design"]), [*table(*WALK, bold=True, shade="lightgreen"), ""], "<p>Select the top row. Click Shading, then Light Green.</p>"),
        task("Medium", "Lines for a list of walks", "<p>This table has no lines, and its top row is plain. Give it <strong>All Borders</strong>. Make the top row bold, with <strong>Light Blue</strong> shading.</p>", doc(*table(*WALK, bd=""), "", tools=["design", "biu"]), [*table(*WALK, bold=True, shade="lightblue"), ""],
             "<p>Click Select, then Select Table. Click Borders, then All Borders. Next, select only the top row. Click B, then Shading and Light Blue.</p>")],
    "remember": REM[4]})
RIVERS = [("Mountain", "Height (m)"), ("Hill Top", "640"), ("Grey Peak", "2,310"), ("Old Man", "1,075")]
C.append({
    "id": "column-width-and-alignment", "lesson": "column-width-and-alignment", "title": "Column width and text alignment",
    "intro": "<p>Two small changes make a table much easier to read: columns that <strong>fit their words</strong>, and numbers that <strong>line up on the right</strong>.</p>",
    "terms": terms("Column width", "AutoFit Contents", "Cell alignment"),
    "steps": ["Click in the table.", "Click <strong>AutoFit</strong> &gt; <strong>AutoFit Contents</strong>. You can also drag the line between two columns.", "Select the cells with numbers.", "Click <strong>Align Right</strong>, or press <kbd>Ctrl</kbd> + <kbd>R</kbd>."],
    "word": {**WIDTH, "win": ALIGN["win"] + ", for numbers"}, "images": [img("make-a-column-wider"), img("words-left-numbers-right")],
    "example": {"title": "Which one is the highest?", "intro": "<p>Make this table easy to compare. (These mountains are not real.)</p>", "doc": doc(*table(*RIVERS, w=[1.8, 9], bold=True), "", tools=["width", "align"]),
                "explain": ["Click in the table and click <strong>AutoFit Contents</strong>.", "Drag from <strong>640</strong> down to <strong>1,075</strong>.", "Click <strong>Align Right</strong>. The longest number is now easy to find."]},
    "mistakes": [{"wrong": "Making the text smaller so that it fits", "why": "Small text is hard to read, and it does not match the rest of the page.", "right": "Make the column wider"},
                 {"wrong": "Moving numbers with the space bar", "why": "They never line up exactly.", "right": "Select them and click Align Right"}],
    "practice": [
        task("Easy", "A wider column", "<p>Make the first column <strong>4 cm</strong> wide.</p>", doc(*table(*RIVERS, w=[1.8, 5], bold=True), "", tools=["width"]), [*table(*RIVERS, w=[4, 5], bold=True), ""], "<p>Click Mountain, type 4 in the Width box and press Enter.</p>"),
        task("Medium", "Line them up", "<p>Move the three numbers to the <strong>right</strong>. Leave the top row on the left.</p>", doc(*table(*RIVERS, w=[4, 4], bold=True), "", tools=["align", "width"]), [*table(*RIVERS, w=[4, 4], bold=True, right=(2,)), ""], "<p>Drag from 640 to 1,075. Then click Align Right.</p>")],
    "remember": REM[5]})
HALL = [("Time", "Saturday", "Sunday"), ("10:00", "Judo", "Dance"), ("12:00", "Closed", ""), ("14:00", "Chess", "Judo")]
one = table(*HALL, spans={(3, 2): (1, 2)})
one[7]["f"] = "al:center ls:1 sa:0"
C.append({
    "id": "merge-and-split-cells", "lesson": "merge-and-split-cells", "title": "Merge cells, and when not to",
    "intro": "<p><strong>Merge Cells</strong> makes one big cell. It is useful when one thing is the same for a whole row, such as lunch on every day.</p><p>But merged cells can confuse a screen reader, and they make a table harder to change. So merge only when you really need to.</p>",
    "terms": terms("Merge Cells", "Split Cells"),
    "steps": ["Select two or more cells that are next to each other.", "On the <strong>Table Layout</strong> tab, click <strong>Merge Cells</strong>.", "To go back, click in the big cell and click <strong>Split Cells</strong>. In Word, type how many columns and rows you want.", "Put the title of the table on a line above it."],
    "word": {**MERGE, "note": MERGE["note"] + " " + SPLIT["note"]}, "images": [img("merge-and-split-cells"), img("title-above-the-table")],
    "example": {"title": "The hall is closed", "intro": "<p>The hall is closed at 12:00 on both days.</p>", "doc": doc(*table(*HALL), "", tools=["merge", "align"]),
                "explain": ["Drag from <strong>Closed</strong> to the empty cell beside it.", "Click <strong>Merge Cells</strong>, then <strong>Center</strong>.", "Without a merged cell, you could type <strong>Closed</strong> two times. That is a good choice too, and it is easier for a screen reader."]},
    "mistakes": [{"wrong": "A title in a merged top row", "why": "Then the top row does not say what is in each column.", "right": "Put the title above the table"},
                 {"wrong": "Merging cells that have different facts", "why": "The reader cannot tell which fact belongs to which row.", "right": "One fact in each cell"}],
    "practice": [
        task("Easy", "One word for two days", "<p>Merge the cell <strong>Closed</strong> with the empty cell beside it, and put the word in the centre.</p>", doc(*table(*HALL), "", tools=["merge", "align"]), [*one, ""], "<p>Drag from Closed to the empty cell. Click Merge Cells, then Center.</p>"),
        task("Medium", "No merged cells", "<p>Make this table easy for a screen reader. Split the merged cell, and type <strong>Closed</strong> under Sunday too.</p>", doc(*table(*HALL, spans={(3, 2): (1, 2)}), "", tools=["merge", "align"]), [*table(*HALL[:2], ("12:00", "Closed", "Closed"), HALL[3]), ""],
             "<p>Click Closed and click Split Cells. Then click the empty cell under Sunday and type Closed.</p>")],
    "remember": REM[6]})

(WC / "notes-7.json").write_text(json.dumps({
    "title": "Section 7 Notes: Tables",
    "summary": "Detailed notes for Word Basic Section 7: decide when a table helps, insert one, move with Tab, add and delete rows and columns, set a header row, borders, shading, widths and alignment, and merge cells, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-7.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
