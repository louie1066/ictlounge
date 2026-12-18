"""Builds content/html-course-2/notes-5.json (Section 5 notes; key word cards and alt text come from make_html2_section5.py).
Run: python3 scripts/make_html2_notes5.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section5 import T, ALT, C2, L, page, BORD, table, tr   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name):
    return {"src": f"html-course-2/{name}.svg", "alt": ALT[{"html2-table-use": "use", "html2-table-parts": "parts", "html2-table-span": "span", "html2-table-collapse": "collapse",
                                                           "html2-table-stripes": "stripes", "html2-table-align": "align"}[name]]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


TXT = ["table {", "  border-collapse: collapse;", "}", "th, td {", "  border: 1px solid black;", "  padding: 8px;", "}"]

concepts = [
 {"id": "table-tags", "lesson": "table-tags", "title": "Table tags",
  "intro": "<p>A <strong>table</strong> shows data in rows and columns. You build it in three layers. The <code>&lt;table&gt;</code> tag holds the whole table. Each <code>&lt;tr&gt;</code> tag is one <strong>row</strong>. Inside a row, <code>&lt;th&gt;</code> makes a <strong>heading cell</strong>, which is bold and centred, and <code>&lt;td&gt;</code> makes a <strong>data cell</strong>. A <code>&lt;caption&gt;</code> gives the table a title. Use a table for data, never to arrange a whole page.</p>",
  "terms": terms("Table", "Row", "Heading cell", "Data cell", "caption"),
  "steps": ["Decide what the rows and columns are. A timetable has a row for each time and a column for each day.",
            "Write <code>&lt;table&gt;</code> and, straight after it, a <code>&lt;caption&gt;</code> with the title.",
            "Write the first row with <code>&lt;tr&gt;</code>. Put a <code>&lt;th&gt;</code> cell inside it for each column heading.",
            "Write one <code>&lt;tr&gt;</code> for each data row. Put a <code>&lt;td&gt;</code> cell inside it for each piece of data.",
            "Close every tag, and close the table with <code>&lt;/table&gt;</code>.",
            "Add a rule with <code>border: 1px solid black;</code> on <code>table, th, td</code> so you can see the cells. Press Run."],
  "images": [im("html2-table-parts"), im("html2-table-use")],
  "example": {"title": "a class list", "intro": "<p>Click <strong>Try it</strong>. Then add a row for a new pupil and press Run.</p>",
              "code": page(BORD, table(tr("Name", "Year", tag="th"), tr("Ann", "8"), tr("Raj", "8"), caption="Class list"), "Class list"),
              "explain": ["The caption is the title of the table.", "The first row has two heading cells, so the words are bold and centred.", "Each other row has two data cells."]},
  "mistakes": [
    {"wrong": "<table>\n  <td>Mon</td>\n  <td>Maths</td>\n</table>", "why": "Cells must be inside a row. There is no tr tag.", "right": "<table>\n  <tr>\n    <td>Mon</td>\n    <td>Maths</td>\n  </tr>\n</table>"},
    {"wrong": "<tr><td>Day</td><td>Lesson</td></tr>", "why": "These cells are headings, so use th. The browser then makes them bold and tells a screen reader they are headings.", "right": "<tr><th>Day</th><th>Lesson</th></tr>"},
    {"wrong": "<table>\n  <tr>...</tr>\n  <caption>My week</caption>\n</table>", "why": "The caption must come straight after the opening table tag, before the rows.", "right": "<table>\n  <caption>My week</caption>\n  <tr>...</tr>\n</table>"}],
  "practice": [
    {"level": "Easy", "title": "A two-row table", "task": "<p>Make a table with a heading row (<code>Pet</code> and <code>Age</code>) and one data row (<code>Dog</code> and <code>3</code>).</p>",
     "starter": page(BORD, ["<h1>Pets</h1>"], "Pets"),
     "solution": page(BORD, ["<h1>Pets</h1>"] + table(tr("Pet", "Age", tag="th"), tr("Dog", "3")), "Pets"),
     "explain": pts("One tr for each row.", "th for the headings and td for the data.")},
    {"level": "Medium", "title": "Add a title and a row", "task": "<p>Give the table a caption <code>Planets</code> and add a row for <code>Mars</code> with <code>4</code>.</p>",
     "starter": page(BORD, table(tr("Planet", "Number from the Sun", tag="th"), tr("Earth", "3"))), 
     "solution": page(BORD, table(tr("Planet", "Number from the Sun", tag="th"), tr("Earth", "3"), tr("Mars", "4"), caption="Planets")),
     "explain": pts("The caption goes straight after the opening table tag.", "A new row is a new tr with two td cells.")},
    {"level": "Challenge", "title": "Headings down the side", "task": "<p>Make a table where the first cell of each row is a heading: <code>Maths</code> and <code>Art</code>, each followed by a data cell with a mark (<code>9</code> and <code>7</code>).</p>",
     "starter": page(BORD, ["<h1>Marks</h1>"], "Marks"),
     "solution": page(BORD, ["<h1>Marks</h1>"] + table(["  <tr>", "    <th>Maths</th>", "    <td>9</td>", "  </tr>"], ["  <tr>", "    <th>Art</th>", "    <td>7</td>", "  </tr>"]), "Marks"),
     "explain": pts("A th can start a row as well as a column.", "The browser makes the headings bold.")}]},
 {"id": "joining-cells", "lesson": "joining-cells", "title": "Joining cells",
  "intro": "<p>A cell can stretch over several columns or rows. <strong>colspan</strong> joins cells across, and <strong>rowspan</strong> joins cells down. The number says how many columns or rows the cell covers. A joined cell takes the place of the cells it covers, so you leave those cells out. If you leave them in, the table grows wider than you meant.</p>",
  "terms": terms("colspan", "rowspan"),
  "steps": ["Draw the table on paper first, with every row and column.",
            "Decide which cell should cover more than one square of the grid.",
            "Add <code>colspan=\"2\"</code> to join it across two columns, or <code>rowspan=\"2\"</code> to join it down two rows.",
            "Delete the cells that the joined cell now covers.",
            "Count each row. Every row must add up to the same number of columns, counting a joined cell as the number it covers.",
            "Press Run and check that no row sticks out."],
  "images": [im("html2-table-span")],
  "example": {"title": "a timetable with a trip", "intro": "<p>Click <strong>Try it</strong>. Then change <code>colspan=\"2\"</code> to <code>colspan=\"3\"</code> and see the row stick out.</p>",
              "code": page(BORD, table(tr("Day", "Lesson 1", "Lesson 2", tag="th"), tr("Mon", "Maths", "Art"), tr("Tue", ("Trip to the museum", "colspan=\"2\""))), "Trip"),
              "explain": ["The Tue row has 2 cells but fills 3 columns.", "The Trip cell counts as 2 columns.", "With colspan 3 the row has 4 columns, so it is too wide."]},
  "mistakes": [
    {"wrong": "<td colspan=\"2\">Trip</td>\n<td>Extra</td>   <!-- in a 3-column table -->", "why": "The row now covers 2 + 1 + the time cell = 4 columns, one too many.", "right": "<td colspan=\"2\">Trip</td>   <!-- no extra cell -->"},
    {"wrong": "<td colspan=2px>", "why": "The value is a plain number. Do not add px.", "right": "<td colspan=\"2\">"},
    {"wrong": "<td colspn=\"2\">", "why": "The attribute is spelled colspan. A wrong name is ignored.", "right": "<td colspan=\"2\">"}],
  "practice": [
    {"level": "Easy", "title": "A wide title cell", "task": "<p>Make the cell <code>Scores</code> stretch across both columns.</p>",
     "starter": page(BORD, table(tr("Scores", tag="th"), tr("Ann", "12"))),
     "solution": page(BORD, table(tr(("Scores", "colspan=\"2\""), tag="th"), tr("Ann", "12"))),
     "explain": pts("The heading is a single cell that counts as 2 columns.")},
    {"level": "Medium", "title": "A tall morning cell", "task": "<p>Make <code>Morning</code> cover the first two rows.</p>",
     "starter": page(BORD, table(tr("Morning", "Maths"), tr("Art"), tr("Afternoon", "Science"))),
     "solution": page(BORD, table(tr(("Morning", "rowspan=\"2\""), "Maths"), tr("Art"), tr("Afternoon", "Science"))),
     "explain": pts("The Art row already has one cell, so it fits under Maths.")},
    {"level": "Challenge", "title": "Fix the wide row", "task": "<p>The Trip cell covers two columns, but the row is too wide. Remove the cell you do not need.</p>",
     "starter": page(BORD, table(tr("Day", "Lesson 1", "Lesson 2", tag="th"), tr("Fri", ("Trip", "colspan=\"2\""), "Spare"))),
     "solution": page(BORD, table(tr("Day", "Lesson 1", "Lesson 2", tag="th"), tr("Fri", ("Trip", "colspan=\"2\"")))),
     "explain": pts("Day + 2 columns = 3 columns, so no Spare cell is needed.")}]},
 {"id": "table-sizes", "lesson": "table-sizes", "title": "Table and column widths",
  "intro": "<p>A table is only as wide as its words unless you set a <strong>width</strong> in CSS. A percentage follows the window, and a pixel width does not. Add <code>max-width</code> so the table can shrink on a phone. There is no tag for a column, so set the width on <strong>one cell</strong> in the column, usually a heading cell. The whole column follows, and the other columns share the space that is left.</p>",
  "terms": terms("Table width"),
  "steps": ["Decide how wide the table should be: the whole page (<code>100%</code>) or a share of it.",
            "Write <code>table { width: 100%; }</code>.",
            "Add <code>max-width: 600px;</code> if the table should not get too wide on a big screen.",
            "Give one heading cell a class, such as <code>class=\"name\"</code>.",
            "Write <code>.name { width: 30%; }</code>. The other columns share the rest.",
            "Press Run, then press the Phone button above the preview to see the table on a small screen."],
  "images": [],
  "example": {"title": "a results table", "intro": "<p>Click <strong>Try it</strong>. Press the Phone button above the preview, then the Desktop button.</p>",
              "code": page(BORD + ["table {", "  width: 100%;", "  max-width: 500px;", "}", ".name {", "  width: 60%;", "}"], table(["  <tr>", "    <th class=\"name\">Name</th>", "    <th>Score</th>", "  </tr>"], tr("Ann", "12"), tr("Raj", "15")), "Results"),
              "explain": ["The table is 100% wide, but never wider than 500 pixels.", "The Name column is 60% of the table. The Score column gets the rest.", "Only the heading cell has the class. The cells under it follow."]},
  "mistakes": [
    {"wrong": "table { width: 80; }", "why": "A width needs a unit, such as % or px.", "right": "table { width: 80%; }"},
    {"wrong": "table { width: 900px; }", "why": "A fixed width is too wide for a phone, so the page scrolls sideways.", "right": "table { width: 100%; max-width: 900px; }"},
    {"wrong": "column { width: 30%; }", "why": "There is no column tag in a table. Put a class on one cell.", "right": ".name { width: 30%; }"}],
  "practice": [
    {"level": "Easy", "title": "Fill the line", "task": "<p>Make the table as wide as the page.</p>",
     "starter": page(BORD + ["table {", "}"], table(tr("Item", "Price", tag="th"), tr("Pen", "$1.50"))),
     "solution": page(BORD + ["table {", "  width: 100%;", "}"], table(tr("Item", "Price", tag="th"), tr("Pen", "$1.50"))),
     "explain": pts("100% is all of the space around the table.")},
    {"level": "Medium", "title": "A narrow first column", "task": "<p>Give the <code>.num</code> heading cell a width of 15%.</p>",
     "starter": page(BORD + ["table {", "  width: 100%;", "}"], table(["  <tr>", "    <th class=\"num\">No.</th>", "    <th>Name</th>", "  </tr>"], tr("1", "Ann"), tr("2", "Raj"))),
     "solution": page(BORD + ["table {", "  width: 100%;", "}", ".num {", "  width: 15%;", "}"], table(["  <tr>", "    <th class=\"num\">No.</th>", "    <th>Name</th>", "  </tr>"], tr("1", "Ann"), tr("2", "Raj"))),
     "explain": pts("The cells under No. follow its width.")},
    {"level": "Challenge", "title": "A table that fits a phone", "task": "<p>Make the table 100% wide, never wider than 450 pixels, and centred.</p>",
     "starter": page(BORD + ["table {", "}"], table(tr("Item", "Price", tag="th"), tr("Pen", "$1.50"))),
     "solution": page(BORD + ["table {", "  width: 100%;", "  max-width: 450px;", "  margin: 0 auto;", "}"], table(tr("Item", "Price", tag="th"), tr("Pen", "$1.50"))),
     "explain": pts("max-width stops it growing.", "Auto margins centre it.")}]},
 {"id": "styling-tables", "lesson": "styling-tables", "title": "Styling a table",
  "intro": "<p>Every cell draws its own border, so a table shows double lines with gaps. Write <strong>border-collapse: collapse;</strong> on the table to join the lines. Cells are squashed by default, so add <strong>padding</strong> to <code>th</code> and <code>td</code>. A background colour on <code>th</code> makes the heading row stand out. For <strong>striped rows</strong>, use <code>tr:nth-child(even)</code> and give those rows a light colour. The count starts at 1 and includes the heading row.</p>",
  "terms": terms("border-collapse", "Striped rows"),
  "steps": ["Write one rule for <code>table, th, td</code> with a border.",
            "Write <code>table { border-collapse: collapse; }</code> to join the lines.",
            "Write <code>th, td { padding: 8px; }</code> to give the words room.",
            "Write <code>th { background-color: lightblue; }</code> for the heading row.",
            "Write <code>tr:nth-child(even) { background-color: #f1f5f9; }</code> for the stripes.",
            "Press Run. Check that the stripes colour whole rows, and that the colours are pale enough to read the words."],
  "images": [im("html2-table-collapse"), im("html2-table-stripes")],
  "example": {"title": "a league table", "intro": "<p>Click <strong>Try it</strong>. Then change <code>even</code> to <code>odd</code> and press Run.</p>",
              "code": page(["table, th, td {", "  border: 1px solid navy;", "}", "table {", "  border-collapse: collapse;", "}", "th, td {", "  padding: 8px;", "}", "th {", "  background-color: lightblue;", "}", "tr:nth-child(even) {", "  background-color: #f1f5f9;", "}"],
                           table(tr("Team", "Points", tag="th"), tr("Reds", "12"), tr("Blues", "9"), tr("Greens", "7"), tr("Golds", "4")), "League"),
              "explain": ["Row 1 is the heading row, so the first stripe is row 2.", "The lines are single because of border-collapse.", "With odd, the heading row and rows 3 and 5 get the colour instead."]},
  "mistakes": [
    {"wrong": "td { border-collapse: collapse; }", "why": "border-collapse belongs to the table, not to a cell.", "right": "table { border-collapse: collapse; }"},
    {"wrong": "tr nth-child(even) { ... }", "why": "The colon is missing. Without it, the selector means something else and no row is picked.", "right": "tr:nth-child(even) { ... }"},
    {"wrong": "tr:nth-child(even) { background-color: navy; }", "why": "A dark stripe makes the black words hard to read. Choose a pale colour.", "right": "tr:nth-child(even) { background-color: #f1f5f9; }"}],
  "practice": [
    {"level": "Easy", "title": "Single lines", "task": "<p>The table has double lines. Make them single.</p>",
     "starter": page(["table, th, td {", "  border: 2px solid green;", "}"], table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths"))),
     "solution": page(["table, th, td {", "  border: 2px solid green;", "}", "table {", "  border-collapse: collapse;", "}"], table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths"))),
     "explain": pts("One rule on the table joins all the lines.")},
    {"level": "Medium", "title": "Room and a colour", "task": "<p>Give the cells 10 pixels of padding and the heading cells a light yellow background.</p>",
     "starter": page(TXT[:3] + ["th, td {", "  border: 1px solid black;", "}"], table(tr("Item", "Price", tag="th"), tr("Pen", "$1.50"))),
     "solution": page(TXT[:3] + ["th, td {", "  border: 1px solid black;", "  padding: 10px;", "}", "th {", "  background-color: lightyellow;", "}"], table(tr("Item", "Price", tag="th"), tr("Pen", "$1.50"))),
     "explain": pts("Padding goes on th and td.", "The colour goes on th only.")},
    {"level": "Challenge", "title": "Stripe every other row", "task": "<p>Give the odd data rows (rows 3 and 5) a light grey background. Remember that the heading row is row 1.</p>",
     "starter": page(TXT, table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15"), tr("Mia", "9"), tr("Leo", "14"))),
     "solution": page(TXT + ["tr:nth-child(odd) {", "  background-color: lightgrey;", "}"], table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15"), tr("Mia", "9"), tr("Leo", "14"))),
     "explain": pts("Odd rows are 1, 3 and 5.", "This also colours the heading row, which is row 1.")}]},
 {"id": "lining-up-text", "lesson": "lining-up-text", "title": "Lining up text in cells",
  "intro": "<p>Use <strong>text-align</strong> to move words left, centre or right inside a cell. A data cell starts on the left, and a heading cell starts in the centre. Line numbers up on the <strong>right</strong>, so the units, tens and hundreds sit under each other. Use <strong>vertical-align</strong> to move words to the top, middle or bottom of a cell. You only see a change when the cell is taller than its words. The default is middle.</p>",
  "terms": terms("text-align", "vertical-align"),
  "steps": ["Decide which cells need to move. Numbers go on the right.",
            "Give those cells a class, such as <code>class=\"price\"</code>.",
            "Write <code>.price { text-align: right; }</code>.",
            "If a cell is taller than its words, decide where the words should sit.",
            "Write <code>vertical-align: top;</code> (or <code>bottom</code>) in the rule for the cell.",
            "Press Run. Use <code>center</code>, with American spelling, for the middle."],
  "images": [im("html2-table-align")],
  "example": {"title": "a price list", "intro": "<p>Click <strong>Try it</strong>. Then change <code>right</code> to <code>center</code> and press Run.</p>",
              "code": page(["table {", "  border-collapse: collapse;", "  width: 280px;", "}", "th, td {", "  border: 1px solid black;", "  padding: 8px;", "}", ".price {", "  text-align: right;", "}"],
                           table(["  <tr>", "    <th>Item</th>", "    <th class=\"price\">Price</th>", "  </tr>"], ["  <tr>", "    <td>Pen</td>", "    <td class=\"price\">$1.50</td>", "  </tr>"], ["  <tr>", "    <td>Book</td>", "    <td class=\"price\">$12.00</td>", "  </tr>"]), "Prices"),
              "explain": ["The prices sit against the right edge, so the dollars line up.", "The heading Price is on the right too, so it stays above its numbers.", "With center the numbers no longer line up."]},
  "mistakes": [
    {"wrong": "text-align: centre;", "why": "CSS uses the American spelling. A wrong value is ignored.", "right": "text-align: center;"},
    {"wrong": "vertical-align: center;", "why": "The value for the middle of a cell is middle, not center.", "right": "vertical-align: middle;"},
    {"wrong": "td { vertical-align: bottom; }   /* on short cells */", "why": "A cell that is only as tall as its words shows no change. Make the cell taller, or put a taller cell in the same row.", "right": "td { height: 80px; vertical-align: bottom; }"}],
  "practice": [
    {"level": "Easy", "title": "Centre the headings", "task": "<p>The heading cells are already centred. Centre the data cells too.</p>",
     "starter": page(TXT, table(tr("Name", "Score", tag="th"), tr("Ann", "12"))),
     "solution": page(TXT + ["td {", "  text-align: center;", "}"], table(tr("Name", "Score", tag="th"), tr("Ann", "12"))),
     "explain": pts("td cells start on the left, so a rule is needed.")},
    {"level": "Medium", "title": "Numbers on the right", "task": "<p>Put the numbers in the second column against the right edge of their cells.</p>",
     "starter": page(TXT, table(tr("Item", "Amount", tag="th"), tr("Pens", "120"), tr("Books", "8"))),
     "solution": page(TXT + ["td:last-child {", "  text-align: right;", "}"], table(tr("Item", "Amount", tag="th"), tr("Pens", "120"), tr("Books", "8"))),
     "explain": pts("td:last-child picks the last cell in each row.", "Now the units line up.")},
    {"level": "Challenge", "title": "Words at the bottom", "task": "<p>Make the cells 90 pixels tall, and put the words at the bottom left of each cell.</p>",
     "starter": page(TXT, table(tr("Mon", "Tue"))),
     "solution": page(TXT + ["td {", "  height: 90px;", "  vertical-align: bottom;", "}"], table(tr("Mon", "Tue"))),
     "explain": pts("Left is already the default.", "The height gives the words room to move.")}]},
]
notes = {"title": "Section 5 Notes: Tables",
         "summary": "Detailed notes for Section 5 of HTML and CSS Advanced: table, tr, th, td and caption, joining cells with colspan and rowspan, table and column widths, styling with border-collapse, padding and striped rows, and lining up text, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-5.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-5.json", "a").write("\n")
print("concepts", len(concepts))
