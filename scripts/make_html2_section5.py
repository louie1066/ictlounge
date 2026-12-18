"""Builds content/html-course-2/section-5.json (HTML and CSS Advanced, Section 5 Tables). Run: python3 scripts/make_html2_section5.py
Diagrams come from scripts/make_html2_diagrams.py (section_5). Notes: scripts/make_html2_notes5.py reuses T, ALT, REM, C2, L and page from here.
No Exam corner in this section (Mark, 18 Dec 2026: the courses are for anyone, not only IGCSE students)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402
from make_html2_section3 import cnt, attr, lacks, has, changed, NO_STYLE_ATTR   # noqa: E402,F401
from make_html2_section4 import atleast, atmost   # noqa: E402

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


ALT = {"use": alt_of("html2-table-use"), "parts": alt_of("html2-table-parts"), "span": alt_of("html2-table-span"),
       "collapse": alt_of("html2-table-collapse"), "stripes": alt_of("html2-table-stripes"), "align": alt_of("html2-table-align")}

# A rule that draws a line round every cell, so the learner can see the cells. Tables have no lines of their own.
BORD = ["table, th, td {", "  border: 1px solid black;", "}"]


def tr(*cells, tag="td", ind="  "):
    """One row as lines of HTML. cells are texts, or (text, attributes) pairs."""
    out = [ind + "<tr>"]
    for c in cells:
        t, a = (c, "") if isinstance(c, str) else c
        t_tag = tag
        out.append(f"{ind}  <{t_tag}{(' ' + a) if a else ''}>{t}</{t_tag}>")
    out.append(ind + "</tr>")
    return out


def table(*rows, caption=None, attrs=""):
    lines = [f"<table{(' ' + attrs) if attrs else ''}>"]
    if caption:
        lines.append(f"  <caption>{caption}</caption>")
    for r in rows:
        lines += r
    lines.append("</table>")
    return lines


T = {
    "Table": {"word": "Table", "say": "A grid of rows and columns for data. The table tag holds all of it.", "eg": "<table> ... </table>", "mark": "table"},
    "Row": {"word": "Row (tr)", "say": "One row across the table. It holds the cells of that row.", "eg": "<tr> ... </tr>", "mark": "tr"},
    "Heading cell": {"word": "Heading cell (th)", "say": "A cell that names a row or a column. It is bold and centred.", "eg": "<th>Day</th>", "mark": "th"},
    "Data cell": {"word": "Data cell (td)", "say": "An ordinary cell that holds one piece of data.", "eg": "<td>Maths</td>", "mark": "td"},
    "caption": {"word": "caption", "say": "The title of the whole table. It goes straight after the table tag.", "eg": "<caption>My week</caption>", "mark": "caption"},
    "colspan": {"word": "colspan", "say": "Makes one cell stretch across more than one column.", "eg": "<td colspan=\"2\">", "mark": "colspan=\"2\""},
    "rowspan": {"word": "rowspan", "say": "Makes one cell stretch down more than one row.", "eg": "<td rowspan=\"2\">", "mark": "rowspan=\"2\""},
    "Table width": {"word": "Table width", "say": "How wide the table is. Set it in CSS, in pixels or as a percentage.", "eg": "table { width: 100%; }", "mark": "100%"},
    "border-collapse": {"word": "border-collapse", "say": "Joins the borders of neighbouring cells into one line, with no gaps.", "eg": "border-collapse: collapse;", "mark": "collapse"},
    "Striped rows": {"word": "Striped rows", "say": "A colour on every second row, so the eye can follow a row across.", "eg": "tr:nth-child(even) { ... }", "mark": "even"},
    "text-align": {"word": "text-align", "say": "Lines text up left, centre or right inside a cell.", "eg": "text-align: center;", "mark": "center"},
    "vertical-align": {"word": "vertical-align", "say": "Lines text up at the top, middle or bottom of a cell.", "eg": "vertical-align: top;", "mark": "top"},
}

REM = {
    1: ["Use a table for data that has rows and columns, such as a timetable or a list of scores.",
        "Do not use a table to arrange a whole page. Use <code>div</code> tags and CSS for that."],
    2: ["A table is made of rows. Each <code>&lt;tr&gt;</code> holds cells: <code>&lt;th&gt;</code> for headings and <code>&lt;td&gt;</code> for data.",
        "Cells go inside rows, and rows go inside the table.",
        "<code>&lt;caption&gt;</code> gives the table a title."],
    3: ["<code>colspan</code> joins cells across. <code>rowspan</code> joins cells down.",
        "A joined cell takes the place of other cells, so leave those cells out."],
    4: ["Set the table width in CSS. A percentage follows the window, and a pixel width does not.",
        "Set a width on one cell and the whole column follows."],
    5: ["Cells have their own borders, so write <code>border-collapse: collapse;</code> on the table to get single lines.",
        "Padding on <code>th</code> and <code>td</code> gives the words room.",
        "<code>tr:nth-child(even)</code> colours every second row."],
    6: ["<code>text-align</code> moves words left, centre or right. Line numbers up on the right.",
        "<code>vertical-align</code> moves words to the top, middle or bottom of a tall cell."],
    7: ["A table has a caption, heading cells and data cells in rows. Join cells with <code>colspan</code> and <code>rowspan</code>.",
        "Style it with <code>border-collapse</code>, padding, striped rows and <code>text-align</code>."],
}

lessons = []

# ---------- Lesson 1: When to use a table ----------
lessons.append({"id": "when-to-use-a-table", "title": "Tables: Data in Rows and Columns",
 "summary": "Find out what a table is for, when to use one and when not to, and see a first table in the browser.",
 "steps": [
  {"type": "learn", "title": "What is a table for?",
   "html": "<p>A <strong>table</strong> shows data in <strong>rows</strong> and <strong>columns</strong>. A row goes across and a column goes down. You see tables everywhere: a school timetable, a football league, a list of prices.</p><!--term-->"
           "<p>Use a table when your information is data that belongs in a grid. Do not use a table to arrange a whole page, with a header here and a menu there. Years ago people did that, but it is a bad idea today. Screen readers read a table as data, so a page built from tables is confusing for people who cannot see it. You will arrange pages with <code>div</code> tags and CSS instead.</p>",
   "terms": [T["Table"]],
   "image": img("html2-table-use", ALT["use"]),
   "code": page(BORD, table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths"), tr("Tue", "Art")), "Timetable"),
   "after": "<ul><li>Try it. Press Run and you see a table with 3 rows and 2 columns.</li><li>The first three lines of the style rule draw a line round every cell. A table has no lines of its own, so this rule lets you see the cells.</li><li>Do not worry about the tags yet. You learn them in the next lesson.</li></ul>",
   "cheat": [{"code": "<table>\n  ...\n</table>", "say": "The table tag holds the whole table."}]},
  {"type": "quiz", "ask": "Which of these is the best use of a table?",
   "options": ["A list of test marks for five students", "A menu bar across the top of a page", "A paragraph of text with a picture", "A page with a header and a side menu"], "answer": 0,
   "explain": "Test marks are data with rows (the students) and columns (the marks). A menu, a paragraph and a page layout are not data, so they do not need a table."},
  {"type": "quiz", "ask": "True or false? A table is a good way to arrange the header, the menu and the text of a whole web page.",
   "options": ["True", "False"], "answer": 1,
   "explain": "A table is for data. Screen readers announce a table as data, which confuses people when the table is only used for the look of a page. Use div tags and CSS for page layout."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(BORD, table(tr("Ann", "12", "Red"), tr("Raj", "13", "Blue")), "Predict"),
   "options": ["A table with 2 rows and 3 columns", "A table with 3 rows and 2 columns", "A table with 2 rows and 2 columns", "A list with 6 items"], "answer": 0,
   "explain": "There are two tr tags, so there are 2 rows. Each row has 3 cells, so there are 3 columns.",
   "remember": REM[1]},
 ]})

# ---------- Lesson 2: Table tags ----------
lessons.append({"id": "table-tags", "title": "Table Tags: table, tr, th and td",
 "summary": "Build a table from rows and cells with the table, tr, th and td tags, and give it a title with caption.",
 "steps": [
  {"type": "learn", "title": "Rows and cells",
   "html": "<p>A table is built from <strong>rows</strong>, and each row is built from <strong>cells</strong>. You write it in three layers:</p>"
           "<ol><li>The <code>&lt;table&gt;</code> tag holds the whole table.</li><li>Each <code>&lt;tr&gt;</code> tag is one <strong>row</strong>. The letters stand for table row.</li><li>Each <code>&lt;td&gt;</code> tag is one cell of <strong>data</strong>. The letters stand for table data.</li></ol><!--term--><!--term-->"
           "<p>There is no tag for a column. A column is made by the cells that sit in the same place in each row.</p>",
   "terms": [T["Row"], T["Data cell"]],
   "code": page(BORD, table(tr("Mon", "Maths"), tr("Tue", "Art")), "Rows"),
   "after": "<ul><li>Try it. There are two <code>tr</code> tags, so there are two rows. Each row has two <code>td</code> tags, so there are two columns.</li><li>Add a third row with <code>Wed</code> and <code>Science</code>. Copy a whole <code>&lt;tr&gt; ... &lt;/tr&gt;</code> and change the words.</li><li>Cells always go inside a row, and rows always go inside the table.</li></ul>",
   "cheat": [{"code": "<table>\n  <tr>\n    <td>Mon</td>\n    <td>Maths</td>\n  </tr>\n</table>", "say": "A table, one row and two data cells."}]},
  {"type": "quiz", "ask": "Which tag makes one row of a table?",
   "options": ["<tr>", "<td>", "<th>", "<row>"], "answer": 0,
   "explain": "The tr tag is a table row. The td tag is a data cell inside a row. There is no row tag."},
  {"type": "learn", "title": "Headings and a title",
   "html": "<p>The cells in the first row usually name the columns. For these, use <code>&lt;th&gt;</code> instead of <code>&lt;td&gt;</code>. The letters stand for table <strong>heading</strong>. The browser makes a heading cell bold and puts the words in the centre, so it stands out.</p><!--term-->"
           "<p>A table can also have a title. The <code>&lt;caption&gt;</code> tag gives the whole table a title. It goes straight after the opening <code>&lt;table&gt;</code> tag, before the first row.</p><!--term-->"
           "<p>Look at the picture. It shows every part of a table, with the tags that make it.</p>",
   "terms": [T["Heading cell"], T["caption"]],
   "image": img("html2-table-parts", ALT["parts"]),
   "code": page(BORD, table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths"), tr("Tue", "Art"), caption="My week"), "My week"),
   "after": "<ul><li>Try it. The title is above the table. The two heading cells are bold and centred.</li><li>Change <code>My week</code> to another title and press Run.</li><li>Change one <code>th</code> to a <code>td</code>, both the opening and the closing tag. The cell stops being bold.</li></ul>",
   "cheat": [{"code": "<table>\n  <caption>My week</caption>\n  <tr>\n    <th>Day</th>\n    <th>Lesson</th>\n  </tr>\n</table>", "say": "A caption, then a row of heading cells."}],
   "remember": REM[2]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(BORD, table(["  <tr>", "    <th>Mon</th>", "    <td>Maths</td>", "  </tr>"]), "Predict"),
   "options": ["Mon is bold and centred, and Maths is normal text", "Both words are bold", "Neither word is bold", "Maths is the title of the table"], "answer": 0,
   "explain": "A th cell is a heading cell, so Mon is bold and centred. A td cell is ordinary data. A heading cell can be in the first column as well as in the first row."},
  {"type": "fill", "ask": "Complete the tags so the table has a heading row and a data row.",
   "code": L("<[[table]]>", "  <[[tr]]>", "    <[[th]]>Day</th>", "    <th>Lesson</th>", "  </tr>", "  <tr>", "    <[[td]]>Mon</td>", "    <td>Maths</td>", "  </tr>", "</table>"),
   "extra": ["caption", "row", "cell"],
   "explain": "The table tag holds everything. tr is a row. th is a heading cell and td is a data cell."},
  {"type": "code", "title": "Spot the bug: a missing row tag",
   "html": "<p>The table should have two rows, but the second row has lost its <code>&lt;tr&gt;</code> tags. Put them back so each row has its own <code>tr</code>.</p>",
   "starter": page(BORD, ["<table>", "  <tr>", "    <td>Mon</td>", "    <td>Maths</td>", "  </tr>", "    <td>Tue</td>", "    <td>Art</td>", "</table>"], "Rows"),
   "hint": "Write <tr> before the Tue cell and </tr> after the Art cell.",
   "checks": [has("<tr[\\s>]", "There is a tr tag for each row", "Each row needs its own <code>&lt;tr&gt;</code> and <code>&lt;/tr&gt;</code>. Add them round the Tue and Art cells.", min=2),
              has("</tr>", "Each row is closed with a closing tr tag", "Close each row with <code>&lt;/tr&gt;</code>.", min=2),
              cnt("table tr", "The table has two rows", "The table needs two <code>tr</code> tags.", min=2), VALID],
   "solution": page(BORD, ["<table>", "  <tr>", "    <td>Mon</td>", "    <td>Maths</td>", "  </tr>", "  <tr>", "    <td>Tue</td>", "    <td>Art</td>", "  </tr>", "</table>"], "Rows")},
  {"type": "code", "title": "Your turn: favourite foods",
   "html": "<p>Build a table about foods. It needs:</p><ul><li>A <strong>caption</strong>: <code>Favourite foods</code>.</li><li>A heading row with two <strong>th</strong> cells: <code>Food</code> and <code>Type</code>.</li><li>Two data rows with two <strong>td</strong> cells each, for example Pizza and Dinner.</li></ul>",
   "starter": page(BORD, ["<h1>Food</h1>", ""], "Food"),
   "hint": "Write <table>, then <caption>Favourite foods</caption>, then one <tr> with two <th> cells, then two <tr> rows with two <td> cells each, then </table>.",
   "checks": [cnt("table", "There is a table", "Add a <code>&lt;table&gt;</code> tag.", min=1),
              cnt("table caption", "The table has a caption", "Add a <code>&lt;caption&gt;</code> straight after the opening table tag.", min=1),
              cnt("table tr", "There are 3 rows", "You need 3 rows: one heading row and two data rows.", min=3),
              cnt("tr th", "There are 2 heading cells", "Use <code>&lt;th&gt;</code> for the two headings in the first row.", min=2),
              cnt("tr td", "There are 4 data cells", "Each data row needs 2 <code>&lt;td&gt;</code> cells, so 4 in all.", min=4), VALID],
   "solution": page(BORD, ["<h1>Food</h1>"] + table(tr("Food", "Type", tag="th"), tr("Pizza", "Dinner"), tr("Toast", "Breakfast"), caption="Favourite foods"), "Food")},
 ]})

# ---------- Lesson 3: colspan and rowspan ----------
lessons.append({"id": "joining-cells", "title": "Joining Cells: colspan and rowspan",
 "summary": "Make one cell stretch across columns with colspan or down rows with rowspan, and leave out the cells it replaces.",
 "steps": [
  {"type": "learn", "title": "A cell across columns",
   "html": "<p>Sometimes one cell should be wider than the others, like a <strong>Sports day</strong> cell that covers both lessons of a day. The <strong>colspan</strong> attribute makes a cell stretch across columns. Write the number of columns it covers.</p><!--term-->"
           "<p>The cell takes the place of the other cells it covers. So a row with a <code>colspan=\"2\"</code> cell needs one cell fewer. Look at the picture.</p>",
   "terms": [T["colspan"]],
   "image": img("html2-table-span", ALT["span"]),
   "code": page(BORD, table(tr("Day", "Lesson 1", "Lesson 2", tag="th"), tr("Mon", "Maths", "Art"), tr("Tue", ("Sports day", "colspan=\"2\""))), "Timetable"),
   "after": "<ul><li>Try it. In the last row, Sports day covers the two lesson columns.</li><li>The Tue row has only two cells: Tue, and one cell that counts as two. The row still fills three columns.</li><li>Change <code>colspan=\"2\"</code> to <code>colspan=\"1\"</code> and press Run. The cell is narrow again and the row looks short.</li></ul>",
   "cheat": [{"code": "<td colspan=\"2\">Sports day</td>", "say": "This cell covers two columns."}]},
  {"type": "quiz", "ask": "A table has 3 columns. One row has a cell with <code>colspan=\"2\"</code>. How many cells does that row need in all?",
   "options": ["2 cells", "3 cells", "1 cell", "4 cells"], "answer": 0,
   "explain": "The wide cell counts as 2 columns, and one more cell fills the third column. 2 + 1 = 3 columns, using 2 cells."},
  {"type": "learn", "title": "A cell down rows",
   "html": "<p>The <strong>rowspan</strong> attribute makes a cell stretch <strong>down</strong> over more than one row. It works the same way as colspan, but down instead of across.</p><!--term-->"
           "<p>The cell sits in the first row it covers. The rows underneath it leave that column out, so they have one cell fewer.</p>",
   "terms": [T["rowspan"]],
   "code": page(BORD, table(tr("Time", "Lesson", tag="th"), tr(("Morning", "rowspan=\"2\""), "Maths"), tr("Art"), tr("Afternoon", "Science")), "Rowspan"),
   "after": "<ul><li>Try it. Morning is a tall cell that covers the Maths row and the Art row.</li><li>The Art row has only one cell, because the Morning cell is already in the first column.</li><li>Change <code>rowspan=\"2\"</code> to <code>rowspan=\"3\"</code> and press Run. The Morning cell now reaches the Afternoon row and pushes the cells to the right. That shows why you must count carefully.</li></ul>",
   "cheat": [{"code": "<td rowspan=\"2\">Morning</td>", "say": "This cell covers two rows."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": page(BORD, table(["  <tr>", "    <td rowspan=\"2\">A</td>", "    <td>B</td>", "  </tr>", "  <tr>", "    <td>C</td>", "  </tr>"]), "Predict"),
   "options": ["A is a tall cell on the left, with B above C on the right", "A is a tall cell, with C under A", "A has two columns", "The table has an error and shows nothing"], "answer": 0,
   "explain": "A covers two rows in the first column. The second row has only C, and it sits in the second column, under B."},
  {"type": "fill", "ask": "Complete the tags. Lunch should stretch across 3 columns, and Maths should stretch down 2 rows.",
   "code": L("<td [[colspan]]=\"3\">Lunch</td>", "<td [[rowspan]]=\"2\">Maths</td>"),
   "extra": ["colspam", "rows", "span"],
   "explain": "colspan joins cells across columns. rowspan joins cells down rows. The number says how many."},
  {"type": "code", "title": "Spot the bug: the cell will not stretch",
   "html": "<p>The <strong>Trip</strong> cell should stretch across both lesson columns, but it does not. Look closely at the name of the attribute and fix it.</p>",
   "starter": page(BORD, table(tr("Day", "Lesson 1", "Lesson 2", tag="th"), tr(("Fri", ""), ("Trip", "colspn=\"2\""))), "Trip"),
   "hint": "The attribute is spelled colspan, with an a.",
   "checks": [attr("td", "colspan", "2", "The Trip cell has colspan=\"2\"", "The attribute must be spelled <code>colspan</code> and be set to <code>\"2\"</code>."), VALID],
   "solution": page(BORD, table(tr("Day", "Lesson 1", "Lesson 2", tag="th"), tr("Fri", ("Trip", "colspan=\"2\""))), "Trip")},
  {"type": "code", "title": "Your turn: a lunch row",
   "html": "<p>The last row has a Lunch cell in each day column. Join them into <strong>one</strong> Lunch cell that stretches across both days. Use <code>colspan</code> and take out the cell you do not need.</p>",
   "starter": page(BORD, table(tr("Time", "Mon", "Tue", tag="th"), tr("9:00", "Maths", "Art"), tr("12:00", "Lunch", "Lunch")), "Lunch"),
   "hint": "Delete one Lunch cell and write <td colspan=\"2\">Lunch</td>.",
   "checks": [attr("td", "colspan", "2", "One cell has colspan=\"2\"", "Add <code>colspan=\"2\"</code> to the Lunch cell."),
              cnt("tr:nth-child(3) td", "The lunch row has two cells", "Take out one Lunch cell. The row needs only two cells: the time and the joined Lunch cell.", min=2, max=2), VALID],
   "solution": page(BORD, table(tr("Time", "Mon", "Tue", tag="th"), tr("9:00", "Maths", "Art"), tr("12:00", ("Lunch", "colspan=\"2\""))), "Lunch")},
 ]})

# ---------- Lesson 4: Sizes ----------
lessons.append({"id": "table-sizes", "title": "How Big Is a Table?",
 "summary": "Set the width of a table in pixels or percent, set the width of a column, and keep a table from getting too wide.",
 "steps": [
  {"type": "learn", "title": "The width of a table",
   "html": "<p>A table is only as wide as it needs to be to hold its words. To change that, set the <strong>width</strong> in CSS, just as you did for a box in Section 4.</p><!--term-->"
           "<p>A percentage follows the window, so <code>width: 100%;</code> makes the table fill the whole line. A pixel width stays the same on every screen. You can also use <code>max-width</code> so a table can shrink on a phone.</p>",
   "terms": [T["Table width"]],
   "code": page(BORD + ["table {", "  width: 80%;", "}"], table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths"), tr("Tue", "Art")), "Width"),
   "after": "<ul><li>Try it. The table is 80% as wide as the page, and the cells share the space.</li><li>Change <code>80%</code> to <code>40%</code> and press Run.</li><li>Delete the width lines and press Run. The table shrinks to fit its words.</li></ul>",
   "cheat": [{"code": "table {\n  width: 100%;\n}", "say": "The table fills the whole line."}]},
  {"type": "quiz", "ask": "Which rule makes a table fill the whole width of the page?",
   "options": ["table { width: 100%; }", "table { fill: 100%; }", "table { size: full; }", "table { width: max; }"], "answer": 0,
   "explain": "The width property takes a size. A width of 100% is all of the space around the table."},
  {"type": "learn", "title": "The width of a column",
   "html": "<p>There is no tag for a column, so there is no column width either. Instead, set the width on <strong>one cell</strong>, usually a heading cell. The whole column follows it.</p>"
           "<p>Give that cell a class and write the width in a rule. The other columns share the space that is left.</p>",
   "code": page(BORD + ["table {", "  width: 100%;", "}", ".day {", "  width: 20%;", "}"], table(["  <tr>", "    <th class=\"day\">Day</th>", "    <th>Lesson</th>", "  </tr>"], tr("Mon", "Maths"), tr("Tue", "Art")), "Columns"),
   "after": "<ul><li>Try it. The Day column is only 20% of the table. The Lesson column gets the rest.</li><li>Change <code>20%</code> to <code>70%</code> and press Run. Now the Day column is the wide one.</li><li>Only the heading cell has the class. The cells under it follow.</li></ul>",
   "cheat": [{"code": ".day {\n  width: 20%;\n}", "say": "Set a width on one cell and the whole column follows."}],
   "remember": REM[4]},
  {"type": "quiz", "predict": True, "ask": "Predict how wide the table is on the page. Choose your answer, then run it to check.",
   "code": page(BORD + ["table {", "  width: 50%;", "}"], table(tr("Ann", "12"), tr("Raj", "13")), "Predict"),
   "options": ["Half as wide as the page", "As wide as the page", "Only as wide as the words", "Fifty pixels wide"], "answer": 0,
   "explain": "A percentage width is a share of the space around the table. 50% is half of it."},
  {"type": "fill", "ask": "Complete the rule so the table is as wide as the page, but never wider than 600 pixels.",
   "code": L("table {", "  [[width]]: [[100%]];", "  [[max-width]]: [[600px]];", "}"),
   "extra": ["size", "min-width", "100"],
   "explain": "width sets the size you want. max-width is the widest the table may be, so it can still shrink on a small screen."},
  {"type": "code", "title": "Spot the bug: no unit",
   "html": "<p>The table should be <strong>80%</strong> as wide as the page, but it stays narrow. A size needs a unit. Fix the rule.</p>",
   "starter": page(BORD + ["table {", "  width: 80;", "}"], table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths")), "Width"),
   "hint": "Write the percent sign: 80%.",
   "checks": [rule("table", "width", "80%"), atleast("table", "width", 600, "The table is wide", "The table is still narrow. Write <code>80%</code>, with the percent sign."), VALID],
   "solution": page(BORD + ["table {", "  width: 80%;", "}"], table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths")), "Width")},
  {"type": "code", "title": "Your turn: a centred scoreboard",
   "html": "<p>Make the table <strong>100% wide</strong> but with a <code>max-width</code> of <strong>500px</strong>, and <strong>centre</strong> it with auto margins. Then give the <code>.team</code> heading cell a width of <strong>40%</strong>.</p>",
   "starter": page(BORD + ["table {", "}"], table(["  <tr>", "    <th class=\"team\">Team</th>", "    <th>Points</th>", "  </tr>"], tr("Reds", "12"), tr("Blues", "9")), "Scores"),
   "hint": "In the table rule write width: 100%; max-width: 500px; margin: 0 auto; Then add .team { width: 40%; }",
   "checks": [rule("table", "width", "100%"), rule("table", "max-width", "500px"), rule("table", "margin", contains="auto"),
              rule(".team", "width", "40%"),
              atmost("table", "width", 500, "The table is not wider than 500 pixels", "The table is wider than 500 pixels. Check the <code>max-width</code> rule."), VALID],
   "solution": page(BORD + ["table {", "  width: 100%;", "  max-width: 500px;", "  margin: 0 auto;", "}", ".team {", "  width: 40%;", "}"],
                    table(["  <tr>", "    <th class=\"team\">Team</th>", "    <th>Points</th>", "  </tr>"], tr("Reds", "12"), tr("Blues", "9")), "Scores")},
 ]})

# ---------- Lesson 5: Styling ----------
lessons.append({"id": "styling-tables", "title": "Styling a Table: Borders, Padding and Stripes",
 "summary": "Join the lines between cells with border-collapse, give cells padding and a heading colour, and stripe every second row.",
 "steps": [
  {"type": "learn", "title": "One line, not two",
   "html": "<p>You have drawn lines with <code>border</code> on <code>table</code>, <code>th</code> and <code>td</code>. But every cell draws its <strong>own</strong> border, and the table draws one too. So you see double lines with small gaps between them. Look at the picture.</p>"
           "<p>The <strong>border-collapse</strong> property fixes this. Write <code>border-collapse: collapse;</code> on the <strong>table</strong>, and neighbouring cells share one line.</p><!--term-->",
   "terms": [T["border-collapse"]],
   "image": img("html2-table-collapse", ALT["collapse"]),
   "code": page(["table, th, td {", "  border: 2px solid navy;", "}", "table {", "  border-collapse: collapse;", "}"], table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths"), tr("Tue", "Art")), "Collapse"),
   "after": "<ul><li>Try it. The cells share single lines.</li><li>Delete the <code>border-collapse</code> lines and press Run. Now each cell has its own box with a gap between.</li><li>Write the rule once, on the <code>table</code>. You do not need it on each cell.</li></ul>",
   "cheat": [{"code": "table {\n  border-collapse: collapse;\n}", "say": "Neighbouring cells share one line."}]},
  {"type": "quiz", "ask": "Where do you write <code>border-collapse: collapse;</code>?",
   "options": ["In the rule for the table", "In the rule for every td", "In the rule for the caption", "In the rule for every tr"], "answer": 0,
   "explain": "Border-collapse is a setting for the whole table. Write it once in the table rule."},
  {"type": "learn", "title": "Padding and a heading colour",
   "html": "<p>Cells are squashed by default, and the words touch the lines. Padding fixes that. Write it on <code>th</code> and <code>td</code>, because they are the cells. A heading colour helps too, so you can tell the heading row at a glance.</p>",
   "code": page(["table, th, td {", "  border: 1px solid navy;", "}", "table {", "  border-collapse: collapse;", "}", "th, td {", "  padding: 10px;", "}", "th {", "  background-color: lightblue;", "}"], table(tr("Day", "Lesson", tag="th"), tr("Mon", "Maths"), tr("Tue", "Art")), "Padding"),
   "after": "<ul><li>Try it. The cells have room and the heading row is light blue.</li><li>The rule <code>th, td</code> uses a comma, so it styles both kinds of cell.</li><li>Change <code>10px</code> to <code>2px</code> and press Run. The cells squash again.</li></ul>",
   "cheat": [{"code": "th, td {\n  padding: 10px;\n}", "say": "Padding goes on the cells, not on the table."}]},
  {"type": "learn", "title": "Striped rows",
   "html": "<p>In a long table it is hard to follow one row across. A common trick is to give <strong>every second row</strong> a light colour. These are <strong>striped rows</strong>. You do not need to mark each row. One CSS rule does it.</p><!--term-->"
           "<p>The selector is <code>tr:nth-child(even)</code>. It picks every row whose number is even: row 2, 4, 6 and so on. The count starts at 1 and includes the heading row. Use <code>odd</code> to pick rows 1, 3, 5. Look at the picture.</p>",
   "terms": [T["Striped rows"]],
   "image": img("html2-table-stripes", ALT["stripes"]),
   "code": page(["table, th, td {", "  border: 1px solid navy;", "}", "table {", "  border-collapse: collapse;", "}", "th, td {", "  padding: 8px;", "}", "tr:nth-child(even) {", "  background-color: #e0f2fe;", "}"],
                table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15"), tr("Mia", "9"), tr("Leo", "14")), "Stripes"),
   "after": "<ul><li>Try it. Rows 2 and 4 are blue. Row 1 is the heading row.</li><li>Change <code>even</code> to <code>odd</code> and press Run. Now rows 1, 3 and 5 are blue.</li><li>The colour goes on the <code>tr</code>, so the whole row changes.</li></ul>",
   "cheat": [{"code": "tr:nth-child(even) {\n  background-color: #e0f2fe;\n}", "say": "Every second row gets a colour."}],
   "remember": REM[5]},
  {"type": "quiz", "predict": True, "ask": "Predict which rows are yellow. Choose your answer, then run it to check.",
   "code": page(BORD + ["tr:nth-child(odd) {", "  background-color: yellow;", "}"], table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15")), "Predict"),
   "options": ["Row 1 (the headings) and row 3 (Raj)", "Only row 2 (Ann)", "All three rows", "No rows"], "answer": 0,
   "explain": "Odd means rows 1, 3, 5. The heading row is row 1, and Raj is row 3. Ann is row 2, which is even."},
  {"type": "fill", "ask": "Complete the CSS so the lines are single and every second row is light grey.",
   "code": L("table {", "  [[border-collapse]]: [[collapse]];", "}", "tr:[[nth-child]]([[even]]) {", "  background-color: lightgrey;", "}"),
   "extra": ["border-spacing", "odd", "nth-row"],
   "explain": "border-collapse: collapse joins the lines. nth-child(even) picks the even rows."},
  {"type": "code", "title": "Spot the bug: no stripes",
   "html": "<p>Every second row should be light blue, but no row changes colour. Look closely at the selector and fix it.</p>",
   "starter": page(BORD + ["tr nth-child(even) {", "  background-color: lightblue;", "}"], table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15"), tr("Mia", "9")), "Stripes"),
   "hint": "There must be a colon between tr and nth-child: tr:nth-child(even).",
   "checks": [has("tr:nth-child\\(\\s*(even|2n)\\s*\\)", "The selector is tr:nth-child(even)", "Write the selector as <code>tr:nth-child(even)</code>, with a colon after tr."),
              rule("tr:nth-child(even)", "background-color", label="The even rows have a colour"), VALID],
   "solution": page(BORD + ["tr:nth-child(even) {", "  background-color: lightblue;", "}"], table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15"), tr("Mia", "9")), "Stripes")},
  {"type": "code", "title": "Your turn: a score table",
   "html": "<p>Style the table with CSS. It needs:</p><ul><li><code>border-collapse: collapse;</code> on the table.</li><li>At least <strong>6 pixels of padding</strong> on <code>th</code> and <code>td</code>.</li><li>A <strong>background colour</strong> on the <code>th</code> cells.</li><li><strong>Striped rows</strong> with <code>tr:nth-child(even)</code>.</li></ul>",
   "starter": page(BORD, table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15"), tr("Mia", "9")), "Scores"),
   "hint": "Add table { border-collapse: collapse; } th, td { padding: 8px; } th { background-color: ...; } tr:nth-child(even) { background-color: ...; }",
   "checks": [shows("table", "border-collapse", "collapse", "The borders are joined", "Add <code>border-collapse: collapse;</code> to a rule for <code>table</code>."),
              atleast("td", "padding-top", 6, "The cells have padding", "Add <code>padding: 8px;</code> to a rule for <code>th, td</code>."),
              rule("th", "background-color", label="The heading cells have a colour"),
              has("tr:nth-child\\(\\s*(even|2n)\\s*\\)", "Every second row is picked with nth-child", "Write a rule with the selector <code>tr:nth-child(even)</code>."),
              rule("tr:nth-child(even)", "background-color", label="The stripe rule has a background colour"), VALID],
   "solution": page(BORD + ["table {", "  border-collapse: collapse;", "}", "th, td {", "  padding: 8px;", "}", "th {", "  background-color: lightblue;", "}", "tr:nth-child(even) {", "  background-color: #f1f5f9;", "}"],
                    table(tr("Name", "Score", tag="th"), tr("Ann", "12"), tr("Raj", "15"), tr("Mia", "9")), "Scores")},
 ]})

# ---------- Lesson 6: Lining up ----------
lessons.append({"id": "lining-up-text", "title": "Lining Up Text in Cells",
 "summary": "Move the words in a cell left, centre or right with text-align, and to the top, middle or bottom with vertical-align.",
 "steps": [
  {"type": "learn", "title": "Left, centre or right",
   "html": "<p>Words in a data cell start on the left. Words in a heading cell are in the centre. The <strong>text-align</strong> property changes that. You met it in Section 2, and it works in cells too.</p><!--term-->"
           "<p>A good habit is to line up <strong>numbers on the right</strong>. Then the units, tens and hundreds sit under each other, and it is easy to compare the sizes of the numbers.</p>",
   "terms": [T["text-align"]],
   "code": page(["table {", "  border-collapse: collapse;", "  width: 300px;", "}", "th, td {", "  border: 1px solid black;", "  padding: 8px;", "}", ".price {", "  text-align: right;", "}"],
                table(["  <tr>", "    <th>Item</th>", "    <th class=\"price\">Price</th>", "  </tr>"], ["  <tr>", "    <td>Pen</td>", "    <td class=\"price\">$1.50</td>", "  </tr>"], ["  <tr>", "    <td>Book</td>", "    <td class=\"price\">$12.00</td>", "  </tr>"]), "Prices"),
   "after": "<ul><li>Try it. The prices are lined up against the right edge of their cells.</li><li>Change <code>right</code> to <code>center</code> and press Run. The prices are in the middle, and the numbers no longer line up.</li><li>Change it to <code>left</code>. This is the default for a data cell.</li></ul>",
   "cheat": [{"code": ".price {\n  text-align: right;\n}", "say": "Line numbers up on the right."}]},
  {"type": "quiz", "ask": "Which rule lines the words up against the right edge of a cell?",
   "options": ["text-align: right;", "vertical-align: right;", "float: right;", "align: right;"], "answer": 0,
   "explain": "text-align moves words left or right. vertical-align moves them up or down, and it does not accept right."},
  {"type": "learn", "title": "Top, middle or bottom",
   "html": "<p>If a cell is taller than its words, where do the words sit? The <strong>vertical-align</strong> property decides: <code>top</code>, <code>middle</code> or <code>bottom</code>. The default is <code>middle</code>.</p><!--term-->"
           "<p>You only see a change when the cell is taller than its words. A cell gets taller when another cell in its row has more text, or when it has a <code>height</code>, as in the example. Look at the picture.</p>",
   "terms": [T["vertical-align"]],
   "image": img("html2-table-align", ALT["align"]),
   "code": page(["table {", "  border-collapse: collapse;", "}", "td {", "  border: 1px solid black;", "  width: 100px;", "  height: 90px;", "}", ".top {", "  vertical-align: top;", "}", ".bottom {", "  vertical-align: bottom;", "}"],
                table(["  <tr>", "    <td class=\"top\">Top</td>", "    <td>Middle</td>", "    <td class=\"bottom\">Bottom</td>", "  </tr>"]), "Vertical"),
   "after": "<ul><li>Try it. The first word is at the top of its cell, the second is in the middle, and the third is at the bottom.</li><li>Change <code>height: 90px;</code> to <code>40px</code> and press Run. The words move closer to each other, because the cell is shorter.</li><li>Add <code>text-align: center;</code> to the <code>td</code> rule and press Run. The words are now centred as well.</li></ul>",
   "cheat": [{"code": "td {\n  vertical-align: top;\n}", "say": "Words at the top of a tall cell."}],
   "remember": REM[6]},
  {"type": "quiz", "predict": True, "ask": "Predict where the word sits in the cell. Choose your answer, then run it to check.",
   "code": page(["table {", "  border-collapse: collapse;", "}", "td {", "  border: 1px solid black;", "  width: 200px;", "  height: 100px;", "  text-align: right;", "  vertical-align: bottom;", "}"], table(tr("Hello")), "Predict"),
   "options": ["At the bottom right of the cell", "At the top left of the cell", "In the middle of the cell", "At the top right of the cell"], "answer": 0,
   "explain": "text-align: right puts the word against the right edge, and vertical-align: bottom puts it at the bottom."},
  {"type": "fill", "ask": "Complete the rule so the words are in the middle from left to right, and at the top of the cell.",
   "code": L("td {", "  [[text-align]]: [[center]];", "  [[vertical-align]]: [[top]];", "}"),
   "extra": ["align", "middle", "vertical"],
   "explain": "text-align moves words left, centre or right. vertical-align moves them up or down."},
  {"type": "code", "title": "Spot the bug: the words will not centre",
   "html": "<p>The numbers should be in the middle of their cells, but they stay on the left. The rule has a spelling that CSS does not understand. Fix it.</p>",
   "starter": page(["table {", "  border-collapse: collapse;", "}", "th, td {", "  border: 1px solid black;", "  padding: 8px;", "}", "td {", "  text-align: centre;", "}"], table(tr("Ann", "Raj", tag="th"), tr("12", "15")), "Centre"),
   "hint": "CSS uses the American spelling: center.",
   "checks": [shows("td", "text-align", "center", "The numbers are centred", "The words are still on the left. CSS spells it <code>center</code>, not <code>centre</code>."), VALID],
   "solution": page(["table {", "  border-collapse: collapse;", "}", "th, td {", "  border: 1px solid black;", "  padding: 8px;", "}", "td {", "  text-align: center;", "}"], table(tr("Ann", "Raj", tag="th"), tr("12", "15")), "Centre")},
  {"type": "code", "title": "Your turn: a price list",
   "html": "<p>Line up the table:</p><ul><li>Give the cells with the class <code>price</code> a <strong>text-align</strong> of <code>right</code>.</li><li>Give the cell with the class <code>note</code> a <strong>vertical-align</strong> of <code>top</code>.</li></ul>",
   "starter": page(["table {", "  border-collapse: collapse;", "}", "th, td {", "  border: 1px solid black;", "  padding: 8px;", "}", "td {", "  height: 70px;", "}"],
                   table(tr("Item", "Price", "Note", tag="th"), ["  <tr>", "    <td>Pen</td>", "    <td class=\"price\">$1.50</td>", "    <td class=\"note\">Blue ink</td>", "  </tr>"], ["  <tr>", "    <td>Book</td>", "    <td class=\"price\">$12.00</td>", "    <td>Hardback</td>", "  </tr>"]), "Prices"),
   "hint": "Write .price { text-align: right; } and .note { vertical-align: top; }",
   "checks": [shows(".price", "text-align", "right", "The prices are on the right", "Add a rule <code>.price { text-align: right; }</code>.", ),
              shows(".note", "vertical-align", "top", "The note is at the top of its cell", "Add a rule <code>.note { vertical-align: top; }</code>."), VALID],
   "solution": page(["table {", "  border-collapse: collapse;", "}", "th, td {", "  border: 1px solid black;", "  padding: 8px;", "}", "td {", "  height: 70px;", "}", ".price {", "  text-align: right;", "}", ".note {", "  vertical-align: top;", "}"],
                    table(tr("Item", "Price", "Note", tag="th"), ["  <tr>", "    <td>Pen</td>", "    <td class=\"price\">$1.50</td>", "    <td class=\"note\">Blue ink</td>", "  </tr>"], ["  <tr>", "    <td>Book</td>", "    <td class=\"price\">$12.00</td>", "    <td>Hardback</td>", "  </tr>"]), "Prices")},
 ]})

# ---------- Lesson 7: Quiz and project ----------
STARTER7 = ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Timetable</title>", "    <style>", "      /* Write your rules here */", "    </style>", "  </head>", "  <body>",
            "    <h1>Class 8B</h1>", "    <!-- Build your timetable here -->", "  </body>", "</html>"]
lessons.append({"id": "section-5-quiz-and-project", "title": "Section 5 Quiz and Project",
 "summary": "Check what you know about tables, then build a school timetable.",
 "steps": [
  {"type": "learn", "title": "Section 5 review",
   "html": "<p>Time to check what you have learned in Section 5.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a school timetable.</li></ol><p>Look at the picture to remember the parts of a table.</p>",
   "image": img("html2-table-parts", ALT["parts"]),
   "remember": REM[7]},
  {"type": "quiz", "ask": "Which tag makes a heading cell?",
   "options": ["th", "td", "tr", "caption"], "answer": 0,
   "explain": "th is a heading cell. td is a data cell, tr is a row, and caption is the title of the whole table."},
  {"type": "quiz", "ask": "True or false? The <code>caption</code> tag goes straight after the opening <code>table</code> tag.",
   "options": ["True", "False"], "answer": 0,
   "explain": "The caption is the title of the table, and it comes before the first row."},
  {"type": "quiz", "ask": "A cell has <code>rowspan=\"3\"</code>. What does it do?",
   "options": ["It stretches down over 3 rows", "It stretches across 3 columns", "It makes the row 3 pixels tall", "It makes 3 copies of the cell"], "answer": 0,
   "explain": "rowspan joins cells down rows. colspan joins them across columns."},
  {"type": "quiz", "predict": True, "ask": "Predict what the page shows. Choose your answer, then run it to check.",
   "code": page(BORD, table(tr("A", ("B", "colspan=\"2\"")), tr("C", "D", "E")), "Predict"),
   "options": ["The top row has 2 cells and B is wide, and the bottom row has 3 cells", "Both rows have 3 cells of the same size", "The table has 2 columns", "B is tall and covers two rows"], "answer": 0,
   "explain": "B covers two columns, so the top row needs only two cells to fill 3 columns."},
  {"type": "quiz", "ask": "Which rule gives every second row a background colour?",
   "options": ["tr:nth-child(even) { background-color: lightgrey; }", "tr:every(2) { background-color: lightgrey; }", "tr.second { background-color: lightgrey; }", "table:stripe { background-color: lightgrey; }"], "answer": 0,
   "explain": "tr:nth-child(even) picks rows 2, 4, 6 and so on."},
  {"type": "quiz", "ask": "Why should you not use a table to arrange a whole web page?",
   "options": ["A table is for data, and screen readers read it as data", "Tables cannot have borders", "Tables are slower than pictures", "Tables only work on phones"], "answer": 0,
   "explain": "Use a table for rows and columns of data. For page layout use div tags and CSS."},
  {"type": "fill", "ask": "Complete the CSS so the lines are single, the cells have room, and the numbers are on the right.",
   "code": L("table { [[border-collapse]]: [[collapse]]; }", "th, td { [[padding]]: 8px; }", "td:last-child { [[text-align]]: [[right]]; }"),
   "extra": ["spacing", "margin", "left"],
   "explain": "border-collapse: collapse joins the lines. padding gives the words room. text-align: right lines numbers up on the right."},
  {"type": "fill", "ask": "Complete the tag so the cell covers two columns.",
   "code": L("<td [[colspan]]=\"[[2]]\">Break</td>"),
   "extra": ["rowspan", "colspam", "3"],
   "explain": "colspan joins cells across columns. The number says how many columns the cell covers."},
  {"type": "code", "title": "Project: school timetable", "project": True,
   "html": "<p>Build a <strong>timetable</strong> for your class. Write the table in the body and the CSS in the style block.</p>"
           "<ul><li>A <strong>caption</strong>: <code>My timetable</code>.</li><li>A heading row with <strong>4 th cells</strong>: <code>Time</code>, <code>Mon</code>, <code>Tue</code> and <code>Wed</code>.</li><li>At least <strong>3 more rows</strong>. Make one of them a <strong>Break</strong> row, with a Break cell that covers the three day columns.</li><li>Use <code>rowspan</code> once, for a double lesson.</li></ul>"
           "<p>Then style it:</p><ul><li><code>border-collapse: collapse;</code> and a <strong>border</strong> on every cell.</li><li>At least <strong>6 pixels of padding</strong> in the cells.</li><li>A <strong>background colour</strong> on the heading cells.</li><li><strong>Striped rows</strong> with <code>tr:nth-child(even)</code>.</li><li>Words <strong>centred</strong> in the cells with <code>text-align</code>.</li></ul>",
   "starter": STARTER7,
   "hint": "Write the table with <table>, a caption, a row of 4 <th> cells and 4 more rows. Give the Break cell colspan=\"3\" and one lesson cell rowspan=\"2\". Then write the CSS: table, th, td { border: 1px solid ...; } table { border-collapse: collapse; } th, td { padding: 8px; text-align: center; } th { background-color: ...; } tr:nth-child(even) { background-color: ...; }",
   "checks": [NO_STYLE_ATTR,
              cnt("table caption", "The table has a caption", "Add a <code>&lt;caption&gt;</code> straight after the opening table tag.", min=1),
              cnt("tr th", "There are 4 heading cells", "Use 4 <code>&lt;th&gt;</code> cells in the first row.", min=4),
              cnt("table tr", "There are at least 5 rows", "You need a heading row and at least 4 more rows.", min=5),
              has("colspan\\s*=\\s*[\"']?3", "A cell covers all three day columns", "Add <code>colspan=\"3\"</code> to the Break cell."),
              has("rowspan\\s*=\\s*[\"']?[2-9]", "A cell covers two rows", "Add <code>rowspan=\"2\"</code> to one lesson cell for a double lesson."),
              shows("table", "border-collapse", "collapse", "The borders are joined", "Add <code>border-collapse: collapse;</code> to a rule for <code>table</code>."),
              atleast("td", "border-top-width", 1, "The cells have a border", "Add a border to <code>th, td</code>, such as <code>border: 1px solid black;</code>.", count=3),
              atleast("td", "padding-top", 6, "The cells have padding", "Add <code>padding: 8px;</code> to a rule for <code>th, td</code>."),
              rule("th", "background-color", label="The heading cells have a colour"),
              has("tr:nth-child\\(\\s*(even|2n)\\s*\\)", "Every second row is picked with nth-child", "Write a rule with the selector <code>tr:nth-child(even)</code> and a background colour."),
              shows("td", "text-align", "center", "The words are centred", "Add <code>text-align: center;</code> to a rule for <code>td</code>.", ),
              VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Timetable</title>", "    <style>", "      table, th, td {", "        border: 1px solid navy;", "      }", "      table {", "        border-collapse: collapse;", "      }",
                "      th, td {", "        padding: 8px;", "        text-align: center;", "      }", "      th {", "        background-color: lightblue;", "      }", "      tr:nth-child(even) {", "        background-color: #f1f5f9;", "      }", "    </style>", "  </head>", "  <body>",
                "    <h1>Class 8B</h1>", "    <table>", "      <caption>My timetable</caption>", "      <tr>", "        <th>Time</th>", "        <th>Mon</th>", "        <th>Tue</th>", "        <th>Wed</th>", "      </tr>",
                "      <tr>", "        <td>9:00</td>", "        <td rowspan=\"2\">Science</td>", "        <td>Maths</td>", "        <td>Art</td>", "      </tr>",
                "      <tr>", "        <td>10:00</td>", "        <td>English</td>", "        <td>Music</td>", "      </tr>",
                "      <tr>", "        <td>11:00</td>", "        <td colspan=\"3\">Break</td>", "      </tr>",
                "      <tr>", "        <td>11:30</td>", "        <td>History</td>", "        <td>Sport</td>", "        <td>Maths</td>", "      </tr>", "    </table>", "  </body>", "</html>"]},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]
    l.pop("certificate", None)

if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-5.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-5.json", "a").write("\n")
    print("lessons", len(lessons))
