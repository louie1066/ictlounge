"""Builds content/powerpoint-course/notes-7.json (PowerPoint Basic, Section 7 notes). Run: python3 scripts/make_powerpoint_notes7.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them. The surveys and prices are made up."""
import json

from make_powerpoint_notes2 import task
from make_powerpoint_section1 import PC, deck, img, slide
from make_powerpoint_section2 import only
from make_powerpoint_section7 import CHART, CHARTALT, CUT, EDIT, HEADER, INSERT, KIND, LABELS, REM, ROWS, SIZE, T, TABS, TYPING, chart, table


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


C = []
C.append({
    "id": "words-table-or-chart", "lesson": "words-table-or-chart", "title": "Words, table or chart?",
    "intro": "<p>Look at your facts before you choose.</p><ul><li><strong>One or two facts:</strong> a short line in big letters.</li><li><strong>Exact facts about many things:</strong> a table.</li><li><strong>Numbers that people should compare:</strong> a chart.</li></ul>",
    "terms": terms("Table", "Chart"),
    "steps": ["Count your facts. Are there only one or two? Use words.", "Do people need to look up exact facts, such as a time or a room? Use a table.", "Should people see which number is the biggest? Use a chart.", "Show each fact only once. You do not need a table and a chart of the same numbers on one slide."],
    "powerpoint": TYPING, "images": [img("words-table-or-chart"), img("same-numbers-table-and-chart")],
    "example": {"title": "The same numbers, two ways", "intro": "<p>Slide 1 has a table and slide 2 has a chart. On which slide do you find the exact number for Sunday faster? On which one do you see the best day faster?</p>",
                "deck": deck(only("Ice cream sold (table)", pics=[table(("Day", "Ice creams"), ("Friday", "31"), ("Saturday", "58"), ("Sunday", "47"), ts=24, al="lr", x=7, w=20)]), only("Ice cream sold (chart)", pics=[chart(("", "Ice creams"), ("Friday", "31"), ("Saturday", "58"), ("Sunday", "47"), title="Ice creams sold in three days", leg=False)]), tools=["show"]),
                "explain": ["In the table you read 47 at once.", "In the chart you see at once that Saturday was the best day.", "So first ask: what should my audience do with these numbers?"]},
    "mistakes": [{"wrong": "A table for one fact", "why": "The grid makes the slide busy, and the fact is small.", "right": "Type the fact in big letters"}, {"wrong": "A long sentence with six numbers", "why": "Nobody can remember or compare them.", "right": "Put the numbers in a table or a chart"}],
    "practice": [
        task("Easy", "One fact", "<p>This table has only one fact. Delete the table and type <strong>The show starts at 7 pm</strong> in the box.</p>", deck(slide("School show", pics=[table(("What", "Time"), ("The show starts at", "7 pm"), box="body")]), tools=["rows"]),
             [slide("School show", "The show starts at 7 pm")], "<p>One fact needs only a few words.</p>"),
        task("Medium", "Find the right cell", "<p>Fill in the empty cells: yoga is at <strong>5 pm</strong> in room <strong>3</strong>, and judo is at <strong>6 pm</strong> in room <strong>1</strong>.</p>", deck(only("Sport this evening", pics=[table(("Class", "Time", "Room"), ("Yoga", "", ""), ("Judo", "", ""), ts=24)]), tools=["cells"]),
             [only("Sport this evening", pics=[table(("Class", "Time", "Room"), ("Yoga", "5 pm", "3"), ("Judo", "6 pm", "1"), ts=24)])], "<p>Look at the row and at the column. Each fact has one right place.</p>")],
    "remember": REM[1]})
C.append({
    "id": "insert-a-table", "lesson": "insert-a-table", "title": "Insert a table",
    "intro": "<p>A table has <strong>rows</strong> that go across and <strong>columns</strong> that go down. Each box is a <strong>cell</strong>.</p><p>Count the columns and rows before you start. Do not forget one row for the headings.</p>",
    "terms": terms("Row", "Column", "Cell", "Table grid"),
    "steps": ["Click <strong>Insert</strong>, then <strong>Table</strong>.", "Point at the squares until the size is right, and click.", "Type the first heading and press <kbd>Tab</kbd>.", "Go on until every cell has its words. <kbd>Shift</kbd> + <kbd>Tab</kbd> goes back.", "Do you need one more row? Press <kbd>Tab</kbd> in the last cell."],
    "powerpoint": {**INSERT, "note": INSERT["note"] + " " + TABS["note"]}, "images": [img("rows-columns-and-cells"), img("table-grid-on-a-slide"), img("tab-makes-a-new-row")],
    "example": {"title": "A table that grows", "intro": "<p>Click the last cell, <strong>Blue</strong>, and press <kbd>Tab</kbd>. Type one more team and its colour.</p>",
                "deck": deck(only("Sports day teams", pics=[table(("Team", "Colour"), ("Foxes", "Red"), ("Eagles", "Blue"), ts=24)]), tools=["cells"]),
                "explain": ["Tab goes to the next cell.", "After the last cell there is no next one, so Tab makes a new row.", "The new row has the same look as the others."]},
    "mistakes": [{"wrong": "Columns made with the space bar", "why": "The words do not line up, and they move when you change something.", "right": "Insert a table"}, {"wrong": "Pressing Enter to go to the next cell", "why": "Enter starts a new line in the same cell.", "right": "Press Tab"}],
    "practice": [
        task("Easy", "One more guest", "<p>Add a row at the bottom: <strong>Leo</strong> brings <strong>Lemonade</strong>.</p>", deck(only("Class picnic", pics=[table(("Name", "Brings"), ("Aya", "Bread"), ("Tom", "Cheese"), ts=24)]), tools=["cells"]),
             [only("Class picnic", pics=[table(("Name", "Brings"), ("Aya", "Bread"), ("Tom", "Cheese"), ("Leo", "Lemonade"), ts=24)])], "<p>Tab in the last cell makes the new row.</p>"),
        task("Medium", "The dogs of our street", "<p>Insert a table with <strong>2 columns</strong> and <strong>3 rows</strong>. Top row: Dog, Age. Then: Bruno, 4 and Mimi, 9.</p>", deck(slide("The dogs of our street"), tools=["table", "rows"]),
             [{**slide("The dogs of our street", pics=[table(("Dog", "Age"), ("Bruno", "4"), ("Mimi", "9"), box="body")])}], "<p>Two dogs and one row for the headings make three rows.</p>")],
    "remember": REM[2]})
C.append({
    "id": "make-a-table-easy-to-read", "lesson": "make-a-table-easy-to-read", "title": "Make a table easy to read",
    "intro": "<p>People at the back of the room must be able to read every word. So keep the table small and the words big.</p><p>A <strong>header row</strong> says what is in each column. It also helps people who use a screen reader.</p>",
    "terms": terms("Header row", "Table Design tab", "Table Layout tab", "Table style"),
    "steps": ["Check that <strong>Header Row</strong> is on.", "Delete rows and columns that your audience does not need.", "Make the words 18 pt or bigger.", "Put words on the left and numbers on the right.", "Choose a table style that goes with your slides."],
    "powerpoint": {**HEADER, "note": HEADER["note"] + " " + ROWS["note"] + " " + SIZE["note"].split(" To align")[0]}, "images": [img("header-row-on-a-slide"), img("small-table-big-words"), img("words-left-numbers-right")],
    "example": {"title": "Try the styles", "intro": "<p>Click in the table. Try each of the <strong>Table Styles</strong>, and turn <strong>Header Row</strong> off and on again.</p>",
                "deck": deck(only("Boats to hire", skin="th:harbour", pics=[table(("Boat", "People", "One hour"), ("Rowing boat", "4", "$9"), ("Canoe", "2", "$7"), ("Motor boat", "6", "$25"), ts=24, al="lrr")]), tools=["tstyle", "rows", "tsize"]),
                "explain": ["Every style uses the colours of the theme.", "Without a header row, the headings look like a normal row.", "The numbers stay on the right in every style."]},
    "mistakes": [{"wrong": "A table with ten rows of tiny words", "why": "Nobody can read it from the back.", "right": "Show the most important rows, or use two slides"}, {"wrong": "Prices on the left of their column", "why": "$2 and $14 start in the same place, so they are hard to compare.", "right": "Use Align Right"}],
    "practice": [
        task("Easy", "Switch it on", "<p>Turn <strong>Header Row</strong> on and make the words <strong>24 pt</strong>.</p>", deck(only("Lost and found", pics=[table(("Thing", "Found in"), ("Umbrella", "Library"), ("Red scarf", "Bus 4"), hr=False, ts=14)]), tools=["tstyle", "tsize"]),
             [only("Lost and found", pics=[table(("Thing", "Found in"), ("Umbrella", "Library"), ("Red scarf", "Bus 4"), ts=24)])], "<p>Two clicks, and the table is easy to read.</p>"),
        task("Medium", "Too many columns", "<p>Nobody needs the column <strong>Code</strong>. Delete it. Then align the prices on the <strong>right</strong>.</p>", deck(only("At the garden shop", pics=[table(("Plant", "Code", "Price"), ("Rose", "R-204", "$12"), ("Mint", "M-011", "$3"), ts=24)]), tools=["rows", "talign"]),
             [only("At the garden shop", pics=[table(("Plant", "Price"), ("Rose", "$12"), ("Mint", "$3"), ts=24, al="lr")])], "<p>Click a cell in the column first. Every table tool starts from there.</p>")],
    "remember": REM[3]})
C.append({
    "id": "make-a-column-chart", "lesson": "make-a-column-chart", "title": "Make a column chart",
    "intro": "<p>A column chart compares amounts. You type words and numbers in a small grid, and PowerPoint draws the columns.</p><p>A new chart comes with <strong>sample</strong> words and numbers. Type over them, and delete the ones that you do not need.</p>",
    "terms": terms("Column chart", "Chart data", "Category", "Series"),
    "steps": ["Click <strong>Insert</strong>, then <strong>Chart</strong>.", "Choose <strong>Column</strong> and click <strong>OK</strong>.", "Type your categories in the first column of the grid.", "Type the name of your series in the top row, and the numbers under it.", "Delete the sample rows and columns that are left.", "Close the grid and look at your chart."],
    "powerpoint": {**CHART, "note": CHART["note"] + " To delete a sample row or column, right-click its number or letter and choose <strong>Delete</strong>. " + CUT["note"]}, "images": [img("parts-of-a-column-chart"), img("a-chart-and-its-grid"), img("categories-and-series"), img("delete-the-sample-data")],
    "example": {"title": "Two series", "intro": "<p>Click the chart and click <strong>Edit Data</strong>. Change some numbers and watch the columns. Then delete the column <strong>Last year</strong>.</p>",
                "deck": deck(only("Our school shop", pics=[chart(("", "Last year", "This year"), ("Pens", "40", "55"), ("Notebooks", "32", "30"), ("Rulers", "12", "18"), title="Things sold in the school shop")]), tools=["cdata"]),
                "explain": ["Pens, Notebooks and Rulers are the categories.", "Last year and This year are the two series. Each one has its own colour.", "The legend under the chart says which colour is which."]},
    "mistakes": [{"wrong": "Series 2 and Series 3 are still on the chart", "why": "They are sample numbers. They mean nothing.", "right": "Delete these columns in the grid"}, {"wrong": "\u201c12 books\u201d in a cell for a number", "why": "PowerPoint cannot draw a column for words.", "right": "Type only 12, and put Books in the top row"}],
    "practice": [
        task("Easy", "Clean the grid", "<p>Delete the sample row <strong>Category 4</strong> and the sample column <strong>Series 3</strong>.</p>", deck(only("Goals this season", pics=[chart(("", "At home", "Away", "Series 3"), ("Reds", "14", "9", "2"), ("Blues", "11", "12", "2"), ("Greens", "8", "5", "3"), ("Category 4", "4.5", "2.8", "5"), title="Goals at home and away")]), tools=["cdata"]),
             [only("Goals this season", pics=[chart(("", "At home", "Away"), ("Reds", "14", "9"), ("Blues", "11", "12"), ("Greens", "8", "5"), title="Goals at home and away")])], "<p>Two series and three teams are left.</p>"),
        task("Medium", "Steps in one day", "<p>Insert a column chart. The series is <strong>Steps</strong>. The categories are <strong>Ana 7000</strong>, <strong>Ben 4500</strong> and <strong>Kim 9200</strong>. Delete everything else.</p>", deck(slide("Who walked the most?"), tools=["charts"]),
             [slide("Who walked the most?", pics=[chart(("", "Steps"), ("Ana", "7000"), ("Ben", "4500"), ("Kim", "9200"), box="body")])], "<p>With one series, its name is also the title of the chart.</p>")],
    "remember": REM[4]})
C.append({
    "id": "change-a-chart", "lesson": "change-a-chart", "title": "Change the numbers, the title and the chart type",
    "intro": "<p>You can change everything about a chart later. The tools are on the <strong>Chart Design</strong> tab, which shows when you click the chart.</p><p>Use a <strong>pie chart</strong> only when all the numbers together make one whole.</p>",
    "terms": terms("Chart title", "Change Chart Type", "Pie chart", "Data labels"),
    "steps": ["Click the chart.", "To change a number, click <strong>Edit Data</strong>.", "To say what the chart shows, click its title and type.", "For parts of a whole, click <strong>Change Chart Type</strong> and choose <strong>Pie</strong>.", "Add <strong>Data Labels</strong> if people need the numbers.", "Write alt text: the kind of chart and its message."],
    "powerpoint": {**EDIT, "note": EDIT["note"] + " " + KIND["path"].replace(" > ", " &gt; ").join(("<strong>", "</strong>")) + " and " + LABELS["path"].replace(" > ", " &gt; ").join(("<strong>", "</strong>")) + " are on the same tab. " + CHARTALT["note"]},
    "images": [img("edit-data-changes-the-chart"), img("clear-chart-titles"), img("column-chart-or-pie-chart"), img("data-labels-on-a-pie"), img("alt-text-for-a-chart")],
    "example": {"title": "One chart, many looks", "intro": "<p>A class of 24 pupils voted for a trip. Change the chart type, switch the data labels on, and write a better title.</p>",
                "deck": deck(only("Our class trip", pics=[chart(("", "Votes"), ("Zoo", "12"), ("Museum", "4"), ("Beach", "8"))]), tools=["cdata", "ctype", "celems", "alt"]),
                "explain": ["Both kinds of chart are fine here, because the votes are parts of one whole.", "The columns show who won. The pie shows that the zoo got half of the votes.", "A title such as Where should we go? helps in both."]},
    "mistakes": [{"wrong": "A pie chart of the heights of five trees", "why": "Five heights are not parts of anything.", "right": "Use a column chart"}, {"wrong": "The title is still Chart Title", "why": "People do not know what they are looking at.", "right": "Say what you counted, and who or where"}],
    "practice": [
        task("Easy", "A better title", "<p>Change the title of the chart to <strong>Rain in our town</strong>.</p>", deck(only("The weather in spring", pics=[chart(("", "mm"), ("March", "48"), ("April", "61"), ("May", "39"), title="Chart Title", leg=False)]), tools=["celems"]),
             [only("The weather in spring", pics=[chart(("", "mm"), ("March", "48"), ("April", "61"), ("May", "39"), title="Rain in our town", leg=False)])], "<p>Now the numbers have a meaning.</p>"),
        task("Medium", "Parts of a day", "<p>Mia has 24 hours in a day. Change <strong>Sleep</strong> to <strong>9</strong>, make the chart a <strong>pie chart</strong> and show the <strong>values</strong>.</p>", deck(only("A day with Mia", pics=[chart(("", "Hours"), ("Sleep", "6"), ("School", "7"), ("Free time", "8"), title="How Mia uses 24 hours")]), tools=["cdata", "ctype", "celems"]),
             [only("A day with Mia", pics=[chart(("", "Hours"), ("Sleep", "9"), ("School", "7"), ("Free time", "8"), kind="pie", lab="value", title="How Mia uses 24 hours")])], "<p>9, 7 and 8 make 24, so together they are the whole day.</p>")],
    "remember": REM[5]})

(PC / "notes-7.json").write_text(json.dumps({
    "title": "Section 7 Notes: Tables and Charts",
    "summary": "Detailed notes for PowerPoint Basic Section 7: words, a table or a chart, inserting a table, header rows and table styles, column charts, editing chart data, chart titles, pie charts and data labels, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-7.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
