"""Builds content/excel-course/section-5.json (Excel Basic, Section 5 Making It Look Good). Run: python3 scripts/make_excel_section5.py
Diagrams: scripts/make_excel_diagrams.py (section_5). Notes: scripts/make_excel_notes5.py. Practice files: scripts/make_excel_practice.py (section_5).

Key word cards and Remember boxes were approved by Mark on 20 Dec 2026. Every Excel path and shortcut was checked against Microsoft's
support pages (20 Dec 2026): Keyboard shortcuts in Excel (Ctrl + B, Ctrl + I, Ctrl + 1 Format Cells, Ctrl + Shift + $ Currency with two
decimal places, Ctrl + Shift + % Percentage with no decimal places, Ctrl + Shift + # date with day, month and year, Ctrl + ; today's date,
Ctrl + Shift + & outline border, Ctrl + Shift + _ remove it), the Excel for Mac shortcut card (Command + B, Command + I, Command + 1,
Control + Shift + $ / % / #, Control + ; today's date, Control + Option + Return a new line in a cell), Format text in cells (Home tab,
Font group, Alignment group, Wrap Text), Wrap text in a cell (Home > Alignment > Wrap Text; Alt + Enter for a new line), Available
number formats in Excel (Number group; Percentage multiplies by 100; Increase and Decrease Decimal), Format numbers as percentages.
Sheets with "ribbon": true show the mini ribbon (js/excel-course.js). On a phone, a range is selected by typing it in the Name Box."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section2 import val  # noqa: E402
from make_excel_section3 import fn  # noqa: E402


def fmt(cell, is_, label, fail):
    """Every cell in cell (B2 or A1:D1) must have the formats in is_ (see checkFormat in js/excel-course.js)."""
    return {"type": "format", "cell": cell, "label": label, "fail": fail, "is": is_}


# Key word cards: (what it means, example, part of the example to highlight)
T = {
    "Bold": ("Makes text thicker so it stands out.", "Ctrl + B", None),
    "Italic": ("Slants the text.", "Ctrl + I", None),
    "Font size": ("How big the letters are.", "11 is normal, 16 is a title", None),
    "Font colour": ("The colour of the letters, not the cell.", "red text", None),
    "Select first": ("Excel formats only the cells you have selected.", "click B2, then press Ctrl + B", None),
    "Fill colour": ("The colour behind what is in a cell.", "yellow behind a total", None),
    "Border": ("A line drawn round or between cells.", "a box round the table", None),
    "Gridlines": ("The pale lines you see on screen. They do not print.", "they are not borders", None),
    "Format Cells": ("A box with every format choice in one place.", "Ctrl + 1", None),
    "Alignment": ("Where the contents sit in the cell: left, centre or right.", "centre a heading", None),
    "Wrap text": ("Long text goes on to a second line inside the cell.", "\u201cTotal cost for the term\u201d on two lines", None),
    "New line in a cell": ("Starts a new line in the same cell.", "Alt + Enter", None),
    "Merge and Centre": ("Joins cells into one and centres what is in it.", "a title over four columns", None),
    "Number format": ("Changes how a number looks, not its value.", "0.5 shown as 50%", "50%"),
    "Currency": ("Adds a money sign and usually two decimal places.", "Ctrl + Shift + $ shows 4.5 as $4.50", "$4.50"),
    "Percentage": ("Shows a number times 100 with a % sign.", "Ctrl + Shift + % shows 0.15 as 15%", "15%"),
    "Decimal places": ("How many digits come after the decimal point.", "3.14159 shown with 2 is 3.14", "3.14"),
    "Increase and Decrease Decimal": ("Buttons that show one more or one fewer decimal place.", "3.1 becomes 3.10", "3.10"),
    "Date": ("A day, month and year that Excel keeps as a number, so it can add and subtract dates.", "25/12/2026", None),
    "Date format": ("How a date is shown.", "25 Dec 2026 or 25/12/2026", None),
    "Short date and long date": ("Two ready-made date styles in the Number Format box.", "25/12/2026 and 25 December 2026", None),
    "Today's date": ("Types today's date in a cell.", "Ctrl + ;", None),
    "Header row": ("The top row with the column names.", "bold, with a fill colour", None),
    "Contrast": ("A big difference between text and its background, so it is easy to read.", "dark text on a light fill", None),
    "Consistent": ("The same kind of cell always looks the same.", "every money column uses Currency", None),
    "White space": ("Space round things, so a table does not look crowded.", "wide columns", None),
    "Invoice": ("A bill that lists what was sold, the prices and the total to pay.", "5 pens at $2.00 = $10.00", None),
    "Subtotal": ("The total before tax is added.", "$23.00 before 10% tax", None),
}


def term(word):
    say, eg, mark = T[word]
    t = {"word": word, "say": say}
    if eg:
        t["eg"] = eg
        if mark:
            t["mark"] = mark
    return t


REM = {
    1: ["Select the cells first, then choose the format.", "Bold and italic switch on and off. Use them for headings and important cells, not everything.",
        "Formatting changes how a cell looks, not what is in it."],
    2: ["Fill colour is behind the cell, and font colour is the text.", "Gridlines do not print, so add borders if you want lines on paper.",
        "Use one or two colours, not a rainbow."],
    3: ["Text lines up on the left and numbers on the right until you change it.", "Wrap text keeps long words inside the cell, and a wider column is often better.",
        "Merge cells only for titles, not for cells with numbers in a table."],
    4: ["A number format changes what you see, not the number Excel stores.", "Type 15% or use the Percentage format on 0.15: both mean fifteen per cent.",
        "Rounded numbers on screen do not change totals: a formula still uses the exact number."],
    5: ["Excel stores a date as a number, so a date minus a date gives the days between.", "The order of day and month depends on your computer's region settings.",
        "If a date turns into a number, change the cell's format to a date format."],
    6: ["Make the header row stand out and keep the same format down each column.", "Dark text on a light fill is easy to read, and light text on a light fill is not.",
        "Use two or three colours at most, and add a border or colour for a reason."],
    7: ["\u201cInvoice\u201d uses bold headings, a fill colour, Currency, a Percentage tax rate and Wrap text on a long item name."],
}

# "In Excel" boxes (Microsoft 365 Excel for Windows; Mac where it is different)
BOLD_BOX = {"path": "Home > Font > Bold", "win": "Ctrl + B (Ctrl + I for italic)", "mac": "Command + B (Command + I for italic)",
            "note": "Select the cells first. Press the shortcut again to switch bold off."}
FONT_BOX = {"path": "Home > Font > Font Size (and Font Color)",
            "note": "Click the arrow next to the size box and pick a size, or type one and press <kbd>Enter</kbd>. "
                    "Click the arrow next to the red <strong>A</strong> to pick a font colour."}
FILL_BOX = {"path": "Home > Font > Fill Color", "win": "Alt, then H, then H (one key after another)",
            "note": "Click the arrow next to the paint pot to see all the colours. <strong>No Fill</strong> takes the colour away."}
BORDER_BOX = {"path": "Home > Font > Borders", "win": "Ctrl + Shift + & (outside borders), Ctrl + Shift + _ (no border)",
              "mac": "Command + Option + 0 (outside borders), Command + Option + - (no border)",
              "note": "Click the arrow next to the Borders button for <strong>All Borders</strong>, <strong>Outside Borders</strong>, "
                      "<strong>Bottom Border</strong> and <strong>No Border</strong>. <kbd>Ctrl</kbd> + <kbd>1</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>1</kbd>) "
                      "opens the <strong>Format Cells</strong> box, with every border and colour choice."}
ALIGN_BOX = {"path": "Home > Alignment > Align Left, Center or Align Right", "win": "Alt, then H, then A, then C (centre)",
             "note": "Excel's buttons use the American spelling <strong>Center</strong>."}
WRAP_BOX = {"path": "Home > Alignment > Wrap Text, and Home > Alignment > Merge & Center", "win": "Alt + Enter starts a new line while you type in a cell",
            "mac": "Control + Option + Return starts a new line",
            "note": "Wrap Text makes the row taller so all the words show. To merge, select the cells first, such as A1:D1, then click "
                    "<strong>Merge &amp; Center</strong>. Click it again to unmerge. Excel keeps only the top-left cell's value when it merges."}
NUMBER_BOX = {"path": "Home > Number > Number Format box (the box that says General)", "win": "Ctrl + Shift + $ (Currency), Ctrl + Shift + % (Percentage)",
              "mac": "Control + Shift + $ (Currency), Control + Shift + % (Percentage)",
              "note": "Excel uses the money sign of your computer's region, such as $, \u00a3 or \u20ac. On this page it is $. "
                      "The <strong>%</strong> button next to the box is <strong>Percent Style</strong>."}
DEC_BOX = {"path": "Home > Number > Increase Decimal or Decrease Decimal",
           "note": "The two buttons have a small .0 and .00 with an arrow. Each click shows one more or one fewer decimal place. The number itself does not change."}
DATE_BOX = {"path": "Home > Number > Number Format box > Short Date (or Long Date)", "win": "Ctrl + Shift + # (date format)", "mac": "Control + Shift + # (date format)",
            "note": "Type a date with slashes, such as 25/12/2026, and Excel turns it into a date by itself. With USA region settings, Excel expects the month first: 12/25/2026."}
TODAY_BOX = {"win": "Ctrl + ;", "mac": "Control + ;",
             "note": "Ctrl + ; types today's date as a fixed date. It will not change tomorrow."}

HOW_SELECT = ("<p>On this page, use the buttons above the sheet. To select several cells, drag across them or hold <kbd>Shift</kbd> and press the arrow keys. "
              "On a phone or tablet, type a range such as <strong>A1:C1</strong> in the Name Box (the box above column A) and press <kbd>Enter</kbd>.</p>")


def sheet(cells, cols, rows, fmt_=None, open_=(), target=(), widths=None, lock_all=False):
    s = {"cells": cells, "cols": cols, "rows": rows, "ribbon": True}
    if fmt_:
        s["fmt"] = fmt_
    if open_:
        s["open"] = list(open_)
    if target:
        s["target"] = list(target)
    if widths:
        s["widths"] = widths
    if lock_all:
        s["lock_all"] = True
    return s


def each(cells, f):
    """The same formats for several cells: each(["A1", "B1"], {"b": True})."""
    return {k: dict(f) for k in cells}


def rng(a, b):
    """["A1", "B1", ...] for a box such as rng("A1", "C2")."""
    c1, r1, c2, r2 = ord(a[0]), int(a[1:]), ord(b[0]), int(b[1:])
    return [f"{chr(c)}{r}" for r in range(r1, r2 + 1) for c in range(c1, c2 + 1)]


def lessons():
    out = []

    # ---------- Lesson 1: Bold, italic, font size and colour ----------
    club = {"A1": "Name", "B1": "Club", "C1": "Fee", "A2": "Ana", "B2": "Chess", "C2": "5", "A3": "Ben", "B3": "Art", "C3": "8",
            "A4": "Cai", "B4": "Music", "C4": "6", "A5": "Dee", "B5": "Chess", "C5": "5"}
    fees = {"A1": "Club fees", "A2": "Name", "B2": "Club", "C2": "Fee", "A3": "Ana", "B3": "Chess", "C3": "5", "A4": "Ben", "B4": "Art", "C4": "8",
            "A5": "Cai", "B5": "Music", "C5": "6"}
    out.append({
        "id": "bold-italic-font-size-and-colour", "title": "Bold, Italic, Font Size and Colour",
        "summary": "Make headings stand out with bold, italic, a bigger font size and a font colour, and learn to select the cells first.",
        "steps": [
            {"type": "learn", "title": "The Home tab",
             "html": "<p>A table is easier to read when the headings stand out. Excel's <strong>Home</strong> tab has buttons that change how cells look. "
                     "This is called <strong>formatting</strong>. It changes how a cell looks, not what is in it.</p>"
                     "<p>The buttons are in groups: <strong>Font</strong> (letters and colours), <strong>Alignment</strong> (where things sit in a cell) "
                     "and <strong>Number</strong> (how numbers look). This page has a small copy of these groups above the sheet.</p>"
                     "<p>Always pick the cells first, then the button.</p><!--term-->"
                     + HOW_SELECT +
                     "<p>Try it: select <strong>A1</strong> to <strong>C1</strong>, then click <strong>B</strong> (or press <kbd>Ctrl</kbd> + <kbd>B</kbd>).</p>",
             "terms": [term("Select first")],
             "image": img("home-tab-groups", "The Home tab of the Excel ribbon with three groups labelled: Font, with Bold, Italic, font size, font colour, fill colour and borders; Alignment, with left, centre, right, Wrap Text and Merge and Center; and Number, with the Number Format box, Percent Style and the decimal buttons"),
             "sheet": sheet(club, 3, 5, target=["A1", "B1", "C1"]),
             "after": "<p>Row 1 is now bold, so the headings stand out. Click B1: the formula bar still shows <strong>Club</strong>. The words did not change, only their look.</p>",
             "excel": BOLD_BOX,
             "cheat": [{"code": "Ctrl + B", "say": "Bold on or off for the selected cells"}]},
            {"type": "quiz", "ask": "You make C2 bold. C2 held the number 5. What does C2 hold now?",
             "options": ["5, shown in bold", "B5", "Nothing", "The word Bold"],
             "answer": 0, "explain": "Formatting changes how a cell looks, not what is in it. C2 still holds 5. It is just shown in bold."},
            {"type": "learn", "title": "Italic, size and colour",
             "html": "<p>The Font group has more buttons:</p>"
                     "<ul><li><strong>B</strong> is <strong>bold</strong> and <strong>I</strong> is <strong>italic</strong>. Click once to switch on, again to switch off.</li>"
                     "<li>The <strong>font size</strong> box makes letters bigger or smaller. Normal is 11. A title might be 16.</li>"
                     "<li>The <strong>font colour</strong> changes the colour of the letters.</li></ul><!--term--><!--term--><!--term--><!--term-->"
                     "<p>Try it: click <strong>A1</strong>, pick size <strong>16</strong>, then pick the font colour <strong>Dark blue</strong>.</p>",
             "terms": [term("Bold"), term("Italic"), term("Font size"), term("Font colour")],
             "image": img("font-group", "Four ways to change text. Bold makes the word Total thicker. Italic slants the word Note. Font size 16 makes the title bigger than size 11. Font colour Dark blue changes the colour of the letters but not the cell"),
             "sheet": sheet(fees, 3, 5, fmt_=each(["A2", "B2", "C2"], {"b": True}), target=["A1"], widths={"A": 100}),
             "after": "<p>The title is bigger and blue. The row gets taller by itself to fit the bigger letters, as in Excel.</p>",
             "excel": FONT_BOX,
             "cheat": [{"code": "Ctrl + I", "say": "Italic on or off"}],
             "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "A1 says Total and is not bold. You click A1 and press Ctrl + B two times. How does A1 look?",
             "options": ["Not bold", "Bold", "Bold and italic", "Twice as bold"],
             "answer": 0, "explain": "The first Ctrl + B switches bold on. The second switches it off again, so A1 is not bold."},
            {"type": "fill", "ask": "Complete the sentences about the Font group.",
             "code": ["Ctrl + [[B]] makes the selected cells bold.", "Ctrl + [[I]] makes them italic."],
             "extra": ["U", "T"],
             "explain": "Ctrl + B is bold and Ctrl + I is italic. On a Mac, use Command instead of Ctrl."},
            {"type": "code", "title": "Find the mistake: everything is bold",
             "html": "<p>Someone made the whole table bold. Now the headings do not stand out, because everything looks the same.</p>"
                     "<p>Keep row 1 bold, and switch bold off for <strong>A2</strong> to <strong>C5</strong>.</p>",
             "sheet": sheet(club, 3, 5, fmt_=each(rng("A1", "C5"), {"b": True}), target=rng("A2", "C5")),
             "hint": "Select A2 to C5 (on a phone, type A2:C5 in the Name Box and press Enter). Then click B or press Ctrl + B to switch bold off.",
             "checks": [fmt("A2:C5", {"bold": False}, "A2 to C5 are not bold", "A2 to C5 should not be bold. Now {got}."),
                        fmt("A1:C1", {"bold": True}, "A1 to C1 are still bold", "Keep the headings in row 1 bold. Now {got}.")],
             "solution": ["Format A2:C5: Not bold"]},
            {"type": "code", "title": "Your turn: a title and headings",
             "html": "<p>Make this table easy to read:</p>"
                     "<ul><li><strong>A1</strong>, the title: bold, size <strong>16</strong> and the font colour <strong>Dark blue</strong>.</li>"
                     "<li><strong>A2</strong> to <strong>C2</strong>, the headings: bold.</li></ul>",
             "sheet": sheet(fees, 3, 5, target=["A1", "A2", "B2", "C2"], widths={"A": 100}),
             "hint": "Click A1, then click B, pick 16 in the size box and pick Dark blue as the font colour. Then select A2 to C2 and click B.",
             "checks": [fmt("A1", {"bold": True}, "A1 is bold", "A1 should be bold. Now {got}."),
                        fmt("A1", {"size": 16}, "A1 is size 16", "A1 should be size 16. Now {got}."),
                        fmt("A1", {"font_colour": "Dark blue"}, "A1 has the font colour Dark blue", "A1 should have the font colour Dark blue. Now {got}."),
                        fmt("A2:C2", {"bold": True}, "A2 to C2 are bold", "The headings A2 to C2 should be bold. Now {got}.")],
             "solution": ["Format A1: Bold, Size 16, Font colour Dark blue", "Format A2:C2: Bold"]},
        ]})

    # ---------- Lesson 2: Fill colour and borders ----------
    scores = {"A1": "Team", "B1": "Won", "C1": "Lost", "A2": "Red", "B2": "4", "C2": "1", "A3": "Blue", "B3": "3", "C3": "2",
              "A4": "Green", "B4": "2", "C4": "3", "A5": "Gold", "B5": "1", "C5": "4"}
    head = each(["A1", "B1", "C1"], {"b": True})
    rainbow = {**head, "A2": {"bg": "#FF0000"}, "B2": {"bg": "#FF0000"}, "C2": {"bg": "#FF0000"}, "A3": {"bg": "#FFFF00"}, "B3": {"bg": "#FFFF00"}, "C3": {"bg": "#FFFF00"},
               "A4": {"bg": "#00B050"}, "B4": {"bg": "#00B050"}, "C4": {"bg": "#00B050"}, "A5": {"bg": "#7030A0"}, "B5": {"bg": "#0070C0"}, "C5": {"bg": "#0070C0"}}
    out.append({
        "id": "fill-colour-and-borders", "title": "Fill Colour and Borders",
        "summary": "Colour the background of cells with a fill colour, and draw border lines that show when you print.",
        "steps": [
            {"type": "learn", "title": "Colour behind the cell",
             "html": "<p>A <strong>fill colour</strong> colours the background of a cell. The font colour from the last lesson colours the letters. "
                     "They are two different buttons.</p><!--term-->"
                     "<p>A light fill on the header row helps people find the column names.</p>"
                     "<p>Try it: select <strong>A1</strong> to <strong>C1</strong> and pick the fill colour <strong>Light blue</strong>.</p>",
             "terms": [term("Fill colour")],
             "image": img("fill-and-font-colour", "Two cells side by side. In the first, the font colour is red: the letters are red and the cell is white. In the second, the fill colour is light yellow: the cell is yellow behind black letters"),
             "sheet": sheet(scores, 3, 5, fmt_=head, target=["A1", "B1", "C1"]),
             "after": "<p>The header row now has a light blue background, and the text is still dark and easy to read.</p>",
             "excel": FILL_BOX,
             "cheat": [{"code": "Fill colour", "say": "The colour behind the selected cells"}]},
            {"type": "quiz", "ask": "You want the words in B2 to be red, with a white cell behind them. Which button do you use?",
             "options": ["Font colour", "Fill colour", "Borders", "Bold"],
             "answer": 0, "explain": "The font colour changes the letters. The fill colour would colour the whole cell behind them."},
            {"type": "learn", "title": "Lines that print",
             "html": "<p>The pale lines between cells on screen are <strong>gridlines</strong>. They help you see the cells, but they do not print.</p>"
                     "<p>A <strong>border</strong> is a line you add yourself. Borders show on screen and on paper.</p><!--term--><!--term--><!--term-->"
                     "<ul><li><strong>All borders</strong>: a line round every cell you selected.</li>"
                     "<li><strong>Outside borders</strong>: one box round the outside of the selection.</li>"
                     "<li><strong>Bottom border</strong>: a line under the selection, such as under a header row.</li></ul>"
                     "<p>Try it: select <strong>A1</strong> to <strong>C5</strong> and pick <strong>All borders</strong> in the Borders box.</p>",
             "terms": [term("Border"), term("Gridlines"), term("Format Cells")],
             "image": img("borders-and-gridlines", "The same table twice. On screen it has pale grey gridlines. When printed, the gridlines are gone, but black borders added round the table still show"),
             "sheet": sheet(scores, 3, 5, fmt_=head),
             "after": "<p>Every cell now has a dark line round it. These lines would print. Try <strong>No border</strong>, then <strong>Outside borders</strong> to see the difference.</p>",
             "excel": BORDER_BOX,
             "cheat": [{"code": "Ctrl + Shift + &", "say": "Outside borders round the selected cells"}, {"code": "Ctrl + 1", "say": "Open the Format Cells box"}],
             "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "A table has no borders, only the normal gridlines. You print it. What lines are on the paper?",
             "options": ["No lines", "Pale grey lines between all cells", "A box round the table", "Lines under the headings"],
             "answer": 0, "explain": "Gridlines do not print. Without borders, the paper shows the words and numbers with no lines."},
            {"type": "fill", "ask": "Complete the sentences about borders.",
             "code": ["Gridlines do not [[print]], but borders do.", "Ctrl + [[1]] opens the Format Cells box."],
             "extra": ["save", "F"],
             "explain": "Gridlines are only on screen. Add borders for lines on paper. Ctrl + 1 opens Format Cells (Command + 1 on a Mac)."},
            {"type": "code", "title": "Find the mistake: a rainbow table",
             "html": "<p>Someone gave every row a bright colour. It is hard to read, and the colours do not mean anything.</p>"
                     "<p>Take the fill colour off <strong>A2</strong> to <strong>C5</strong> (pick <strong>No fill</strong>). "
                     "Then give the header row, <strong>A1</strong> to <strong>C1</strong>, one light fill colour of your choice.</p>",
             "sheet": sheet(scores, 3, 5, fmt_=rainbow, target=rng("A1", "C5")),
             "hint": "Select A2 to C5 and pick No fill in the fill colour box. Then select A1 to C1 and pick a light colour such as Light green.",
             "checks": [fmt("A2:C5", {"fill": "none"}, "A2 to C5 have no fill colour", "A2 to C5 should have no fill colour. Now {got}."),
                        fmt("A1:C1", {"fill": "any"}, "A1 to C1 have a fill colour", "Give the header row A1 to C1 a fill colour. Now {got}.")],
             "solution": ["Format A2:C5: No fill", "Format A1:C1: Fill colour Light green"]},
            {"type": "code", "title": "Your turn: lines and a header colour",
             "html": "<p>Get this table ready to print:</p>"
                     "<ul><li>Put <strong>all borders</strong> on <strong>A1</strong> to <strong>C5</strong>.</li>"
                     "<li>Give the header row, <strong>A1</strong> to <strong>C1</strong>, the fill colour <strong>Light yellow</strong>.</li></ul>",
             "sheet": sheet(scores, 3, 5, fmt_=head, target=rng("A1", "C5")),
             "hint": "Select A1 to C5 and pick All borders in the Borders box. Then select A1 to C1 and pick Light yellow as the fill colour.",
             "checks": [fmt("A1:C5", {"border": "all"}, "A1 to C5 have all borders", "Every cell from A1 to C5 should have a line on all four sides. Now {got}."),
                        fmt("A1:C1", {"fill": "Light yellow"}, "A1 to C1 have the fill colour Light yellow", "A1 to C1 should have the fill colour Light yellow. Now {got}.")],
             "solution": ["Format A1:C5: All borders", "Format A1:C1: Fill colour Light yellow"]},
        ]})

    # ---------- Lesson 3: Alignment, wrap text, merge and centre ----------
    marks = {"A1": "Name", "B1": "Maths", "C1": "Art", "A2": "Ana", "B2": "72", "C2": "65", "A3": "Ben", "B3": "58", "C3": "81",
             "A4": "Cai", "B4": "90", "C4": "77"}
    trip = {"A1": "School trip costs", "A2": "Day", "B2": "Total cost for the trip", "A3": "Mon", "B3": "120", "A4": "Tue", "B4": "95", "A5": "Wed", "B5": "140"}
    homework = {"A1": "Name", "B1": "Hours spent on homework", "C1": "Hours spent on sport", "A2": "Ana", "B2": "5", "C2": "3",
                "A3": "Ben", "B3": "4", "C3": "6", "A4": "Cai", "B4": "6", "C4": "2"}
    shop = {"A1": "Snack shop sales", "A2": "Item", "B2": "Mon", "C2": "Tue", "D2": "Wed", "A3": "Crisps", "B3": "12", "C3": "9", "D3": "15",
            "A4": "Apples", "B4": "8", "C4": "11", "D4": "6"}
    out.append({
        "id": "alignment-wrap-text-and-merge", "title": "Alignment, Wrap Text, Merge and Centre",
        "summary": "Line up headings with their numbers, keep long text inside a cell with Wrap text, and centre a title over a table with Merge and Centre.",
        "steps": [
            {"type": "learn", "title": "Left, centre and right",
             "html": "<p>You saw in Section 1 that text lines up on the left of a cell and numbers line up on the right. "
                     "So a heading can sit far from the numbers under it.</p>"
                     "<p><strong>Alignment</strong> moves the contents of a cell to the left, centre or right.</p><!--term-->"
                     "<p>Try it: select <strong>B1</strong> to <strong>C1</strong> and click the <strong>Align right</strong> button, so each heading sits over its numbers. "
                     "Then try <strong>Centre</strong>.</p>",
             "terms": [term("Alignment")],
             "image": img("cell-alignment", "Three cells showing the word Maths aligned left, centred and aligned right. Under them, a column of numbers lines up on the right, so the heading aligned right sits over the numbers"),
             "sheet": sheet(marks, 3, 4, fmt_=each(["A1", "B1", "C1"], {"b": True}), target=["B1", "C1"]),
             "after": "<p>The headings now line up with the marks under them. Click a heading again: its button is pressed in the ribbon.</p>",
             "excel": ALIGN_BOX},
            {"type": "quiz", "ask": "You type the word Maths in an empty cell and press Enter. Where does it sit?",
             "options": ["On the left of the cell", "In the centre of the cell", "On the right of the cell", "At the top of the cell"],
             "answer": 0, "explain": "Text lines up on the left until you change the alignment. Numbers line up on the right."},
            {"type": "learn", "title": "Long text and titles",
             "html": "<p>When text is longer than its cell, Excel lets it spill over an empty cell next to it, or cuts it off if that cell is full.</p>"
                     "<ul><li><strong>Wrap text</strong> keeps the text inside its cell, on two or more lines. The row gets taller.</li>"
                     "<li>A <strong>new line in a cell</strong> breaks the line exactly where you want, while you type.</li>"
                     "<li><strong>Merge and Centre</strong> joins several cells into one big cell and centres the text. It is used for a title over a table.</li></ul>"
                     "<!--term--><!--term--><!--term-->"
                     "<p>Try it: click <strong>B2</strong> and click <strong>Wrap text</strong>. Then select <strong>A1</strong> to <strong>B1</strong> and click <strong>Merge &amp; Centre</strong>.</p>"
                     "<p>This page cannot start a new line inside a cell. Use <kbd>Alt</kbd> + <kbd>Enter</kbd> for that in Excel.</p>",
             "terms": [term("Wrap text"), term("New line in a cell"), term("Merge and Centre")],
             "image": img("wrap-and-merge", "Top: the heading Total cost for the trip is cut off in its cell; with Wrap Text it shows on two lines and the row is taller. Bottom: four cells A1 to D1 are merged into one, and the title Snack shop sales is centred over the table"),
             "sheet": sheet(trip, 2, 5, fmt_={"A1": {"b": True}, "A2": {"b": True}, "B2": {"b": True}}, widths={"A": 90, "B": 110}),
             "after": "<p>The heading now shows on two lines, and the title sits in the middle of one wide cell. Click the merged cell: the Name Box says <strong>A1</strong>.</p>",
             "excel": WRAP_BOX,
             "cheat": [{"code": "Alt + Enter", "say": "Start a new line inside a cell (in Excel)"}],
             "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "A1 to D1 are merged and centred, with the title in it. You click the merged cell. What does the Name Box show?",
             "options": ["A1", "D1", "A1:D1", "B1"],
             "answer": 0, "explain": "A merged cell takes the name of its top-left cell, so the Name Box shows A1."},
            {"type": "fill", "ask": "Complete the sentences about long text.",
             "code": ["Use Merge and Centre only for [[titles]].", "In Excel, Alt + [[Enter]] starts a new line in a cell."],
             "extra": ["numbers", "Tab"],
             "explain": "Merge cells only for titles. Merged cells in a table make sorting and copying harder. Alt + Enter starts a new line in a cell."},
            {"type": "code", "title": "Find the mistake: a title that is too short",
             "html": "<p>The table goes from column A to column D, but the title is merged over only <strong>A1</strong> and <strong>B1</strong>, "
                     "so it is not in the middle of the table.</p>"
                     "<p>Select <strong>A1</strong> to <strong>D1</strong> and click <strong>Merge &amp; Centre</strong>.</p>",
             "sheet": sheet(shop, 4, 4, fmt_={"A1": {"b": True, "mg": "A1:B1", "al": "center"}, **each(["A2", "B2", "C2", "D2"], {"b": True})}, target=["A1", "B1", "C1", "D1"]),
             "hint": "Select A1 to D1 (on a phone, type A1:D1 in the Name Box and press Enter), then click Merge & Centre once.",
             "checks": [fmt("A1:D1", {"merge": True}, "A1 to D1 are one merged cell", "A1 to D1 should be merged into one cell. Now {got}."),
                        fmt("A1", {"align": "center"}, "The title is centred", "The title in A1 should be centred. Now {got}.")],
             "solution": ["Format A1:D1: Merge and Centre"]},
            {"type": "code", "title": "Your turn: long headings",
             "html": "<p>The headings in <strong>B1</strong> and <strong>C1</strong> are too long for their cells.</p>"
                     "<ul><li>Turn on <strong>Wrap text</strong> for <strong>B1</strong> and <strong>C1</strong>.</li>"
                     "<li><strong>Centre</strong> them as well.</li></ul>",
             "sheet": sheet(homework, 3, 4, fmt_=each(["A1", "B1", "C1"], {"b": True}), target=["B1", "C1"]),
             "hint": "Select B1 to C1, then click Wrap text and then Centre.",
             "checks": [fmt("B1:C1", {"wrap": True}, "B1 and C1 have Wrap text on", "B1 and C1 should have Wrap text on. Now {got}."),
                        fmt("B1:C1", {"align": "center"}, "B1 and C1 are centred", "B1 and C1 should be centred. Now {got}.")],
             "solution": ["Format B1:C1: Wrap text, Centre"]},
        ]})

    # ---------- Lesson 4: Number formats ----------
    looks = {"A1": "Typed", "B1": "Money", "C1": "Per cent", "A2": "0.15", "B2": "4.5", "C2": "0.15", "A3": "1250", "B3": "1250", "C3": "0.075"}
    pies = {"A1": "Pizza", "B1": "Cost", "C1": "Each (3)", "A2": "Cheese", "B2": "10", "C2": "=B2/3", "A3": "Veggie", "B3": "11", "C3": "=B3/3",
            "A4": "Spicy", "B4": "12.5", "C4": "=B4/3"}
    prices = {"A1": "Item", "B1": "Price", "A2": "Pen", "B2": "1.5", "A3": "Book", "B3": "7.99", "A4": "Bag", "B4": "24", "A5": "Cap", "B5": "12.5"}
    deals = {"A1": "Item", "B1": "Price", "C1": "Discount", "A2": "Pen", "B2": "1.5", "C2": "0.125", "A3": "Book", "B3": "7.99", "C3": "0.05",
             "A4": "Bag", "B4": "24", "C4": "0.2", "A5": "Cap", "B5": "12.5", "C5": "0.075"}
    out.append({
        "id": "number-formats", "title": "Number Formats",
        "summary": "Show numbers as money, percentages and with the right number of decimal places, without changing the numbers themselves.",
        "steps": [
            {"type": "learn", "title": "Same number, different look",
             "html": "<p>A <strong>number format</strong> changes how a number looks, not the number itself. Excel stores 0.15, but it can show it as 15%.</p><!--term-->"
                     "<ul><li><strong>Currency</strong> adds a money sign, commas in big numbers and two decimal places: 4.5 shows as <strong>$4.50</strong>.</li>"
                     "<li><strong>Percentage</strong> shows the number times 100 with a % sign: 0.15 shows as <strong>15%</strong>.</li></ul><!--term--><!--term-->"
                     "<p>Try it: select <strong>B2</strong> to <strong>B3</strong> and pick <strong>Currency</strong> in the Number box. "
                     "Then select <strong>C2</strong> to <strong>C3</strong> and click <strong>%</strong>. Click a cell and read the formula bar.</p>",
             "terms": [term("Number format"), term("Currency"), term("Percentage")],
             "image": img("number-formats-look", "One number, three looks. The cell holds 0.15. With the General format it shows 0.15, with the Percentage format it shows 15%, and the formula bar still shows 0.15. Below, 4.5 with the Currency format shows $4.50"),
             "sheet": sheet(looks, 3, 3, fmt_=each(["A1", "B1", "C1"], {"b": True}), widths={"B": 100, "C": 90}),
             "after": "<p>B2 shows <strong>$4.50</strong> and C2 shows <strong>15%</strong>, but the formula bar still shows 4.5 and 0.15. "
                      "C3 shows 8%: with no decimal places, 7.5% is rounded to 8% on screen.</p>",
             "excel": NUMBER_BOX,
             "cheat": [{"code": "Ctrl + Shift + $", "say": "Currency format with two decimal places"}, {"code": "Ctrl + Shift + %", "say": "Percentage format"}]},
            {"type": "quiz", "ask": "C2 holds 0.15 and has the Percentage format. What does C2 show?",
             "options": ["15%", "0.15%", "1.5%", "$0.15"],
             "answer": 0, "explain": "The Percentage format shows the number times 100 with a % sign: 0.15 \u00d7 100 = 15, so it shows 15%."},
            {"type": "learn", "title": "Decimal places",
             "html": "<p><strong>Decimal places</strong> are the digits after the decimal point. A pizza that costs 10 shared by 3 people is 3.333333333 each. "
                     "Nobody needs that many digits.</p><!--term-->"
                     "<p>The <strong>Increase Decimal</strong> and <strong>Decrease Decimal</strong> buttons show one more or one fewer decimal place each time you click.</p><!--term-->"
                     "<p>Try it: select <strong>C2</strong> to <strong>C4</strong> and click the <strong>.0 \u2212</strong> button until each shows two decimal places. "
                     "Then try Currency on them.</p>",
             "terms": [term("Decimal places"), term("Increase and Decrease Decimal")],
             "image": img("decimal-places", "The number 3.333333333 in a cell. Decrease Decimal shows it as 3.33, then 3.3, then 3. Increase Decimal adds the places back. The formula bar shows the same number every time"),
             "sheet": sheet(pies, 3, 4, fmt_=each(["A1", "B1", "C1"], {"b": True}), widths={"C": 110}),
             "after": "<p>C2 now shows <strong>3.33</strong>. Add up C2 to C4 in Excel and you get the exact total, 11.17 to two places, "
                      "because the formula uses the full numbers, not what you see.</p>",
             "excel": DEC_BOX,
             "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B2 and B3 both hold 2.4. Both are shown with no decimal places, so each shows 2. B4 holds =B2+B3. With the General format, what does B4 show?",
             "options": ["4.8", "4", "5", "2"],
             "answer": 0, "explain": "The formula adds the real numbers, 2.4 + 2.4 = 4.8. The format only changed what B2 and B3 show, not what they hold."},
            {"type": "fill", "ask": "Complete the sentences about number formats.",
             "code": ["A number format changes how a number [[looks]].", "It does not change the number's [[value]]."],
             "extra": ["sounds", "colour"],
             "explain": "A number format changes how a number looks, not its value. Formulas always use the real number."},
            {"type": "code", "title": "Find the mistake: prices as percentages",
             "html": "<p>Someone picked the wrong format, so the pen shows <strong>150%</strong> instead of a price.</p>"
                     "<p>Change <strong>B2</strong> to <strong>B5</strong> to the <strong>Currency</strong> format. The pen should show <strong>$1.50</strong>.</p>",
             "sheet": sheet(prices, 2, 5, fmt_={**each(["A1", "B1"], {"b": True}), **each(["B2", "B3", "B4", "B5"], {"nf": "percent"})}, target=["B2", "B3", "B4", "B5"], widths={"B": 100}),
             "hint": "Select B2 to B5 and pick Currency in the Number box (or press Ctrl + Shift + $).",
             "checks": [fmt("B2:B5", {"number": "currency"}, "B2 to B5 have the Currency format", "B2 to B5 should have the Currency format. Now {got}."),
                        fmt("B2:B5", {"decimals": 2}, "B2 to B5 show 2 decimal places", "Prices should show 2 decimal places, like $1.50. Now {got}.")],
             "solution": ["Format B2:B5: Currency"]},
            {"type": "code", "title": "Your turn: prices and discounts",
             "html": "<p>Format the sale price list:</p>"
                     "<ul><li><strong>B2</strong> to <strong>B5</strong>: the <strong>Currency</strong> format.</li>"
                     "<li><strong>C2</strong> to <strong>C5</strong>: the <strong>Percentage</strong> format with <strong>1</strong> decimal place.</li></ul>"
                     "<p>You should see <strong>$7.99</strong> for the book and <strong>12.5%</strong> off the pen.</p>",
             "sheet": sheet(deals, 3, 5, fmt_=each(["A1", "B1", "C1"], {"b": True}), target=rng("B2", "C5"), widths={"B": 100, "C": 100}),
             "hint": "Select B2 to B5 and pick Currency. Select C2 to C5, click %, then click the .0 + button once.",
             "checks": [fmt("B2:B5", {"number": "currency"}, "B2 to B5 have the Currency format", "B2 to B5 should have the Currency format. Now {got}."),
                        fmt("C2:C5", {"number": "percent"}, "C2 to C5 have the Percentage format", "C2 to C5 should have the Percentage format. Now {got}."),
                        fmt("C2:C5", {"decimals": 1}, "C2 to C5 show 1 decimal place", "C2 to C5 should show 1 decimal place, like 12.5%. Now {got}.")],
             "solution": ["Format B2:B5: Currency", "Format C2:C5: Percentage, 1 decimal place"]},
        ]})

    # ---------- Lesson 5: Dates in cells ----------
    days = {"A1": "Event", "B1": "Date", "A2": "Sports day", "B2": "15/06/2027", "A3": "School trip", "B3": "02/07/2027", "A4": "Last day", "B4": "16/07/2027"}
    gap = {"A1": "Start", "B1": "25/12/2026", "A2": "End", "B2": "01/01/2027", "A3": "Days", "B3": "=B2-B1"}
    lost = {"A1": "Book", "B1": "Due back", "A2": "Atlas", "B2": "46400", "A3": "Novel", "B3": "46410", "A4": "Comic", "B4": "46385"}
    count = {"A1": "Today", "B1": "20/12/2026", "A2": "Holiday", "A3": "Days to go"}
    out.append({
        "id": "dates-in-cells", "title": "Dates in Cells",
        "summary": "Type dates that Excel understands, choose a short or long date format, and work out the days between two dates.",
        "steps": [
            {"type": "learn", "title": "A date is a number",
             "html": "<p>When you type a <strong>date</strong> such as <strong>25/12/2026</strong>, Excel turns it into a number: the count of days since the start of 1900. "
                     "25 December 2026 is day <strong>46381</strong>. The cell shows the date because Excel also gives it a <strong>date format</strong>.</p><!--term--><!--term-->"
                     "<p>Because a date is a number, a date lines up on the right, like other numbers.</p>"
                     "<p>Try it: click <strong>B5</strong> and type <strong>25/12/2026</strong>. Then pick <strong>General</strong> in the Number box to see the number behind it.</p>",
             "terms": [term("Date"), term("Date format")],
             "image": img("dates-are-numbers", "The date 25/12/2026 in a cell. With the General format the same cell shows 46381, the number of days since the start of 1900. Below, 01/01/2027 minus 25/12/2026 equals 7 days"),
             "sheet": sheet(days, 2, 5, fmt_=each(["A1", "B1"], {"b": True}), widths={"A": 110, "B": 110}),
             "after": "<p>With the General format, the date shows as <strong>46381</strong>. Pick <strong>Short date</strong> again to get the date back. "
                      "The number never changed, only its look.</p>",
             "excel": DATE_BOX,
             "cheat": [{"code": "Ctrl + Shift + #", "say": "Date format (day, month and year)"}]},
            {"type": "quiz", "ask": "How does Excel store the date 25/12/2026?",
             "options": ["As a number of days", "As three separate numbers", "As text", "As a time"],
             "answer": 0, "explain": "Excel stores a date as a number: the count of days since the start of 1900. That is why it can add and subtract dates."},
            {"type": "learn", "title": "Short date, long date and today",
             "html": "<p>The Number box has two ready-made date styles:</p>"
                     "<ul><li><strong>Short date</strong>, such as 25/12/2026.</li><li><strong>Long date</strong>, such as 25 December 2026.</li></ul><!--term-->"
                     "<p>In Excel, <kbd>Ctrl</kbd> + <kbd>;</kbd> types <strong>today's date</strong>. And because dates are numbers, one date minus another gives the days between them.</p><!--term-->"
                     "<p>Try it: click <strong>B3</strong> and read its formula. Then select <strong>B1</strong> to <strong>B2</strong> and pick <strong>Long date</strong>.</p>",
             "terms": [term("Short date and long date"), term("Today's date")],
             "sheet": sheet(gap, 2, 3, fmt_=each(["A1", "A2", "A3"], {"b": True}), widths={"B": 160}),
             "after": "<p>B3 holds <strong>=B2-B1</strong> and shows <strong>7</strong>: there are 7 days from Christmas Day to New Year's Day. "
                      "In Excel, if an answer like this shows as a date, change its format to General.</p>",
             "excel": TODAY_BOX,
             "cheat": [{"code": "Ctrl + ;", "say": "Type today's date"}, {"code": "=B2-B1", "say": "The days between two dates"}],
             "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "B1 holds 10/03/2027 and B2 holds 24/03/2027. B3 holds =B2-B1 and has the General format. What does B3 show?",
             "options": ["14", "24", "-14", "10/03/2027"],
             "answer": 0, "explain": "A date minus a date gives the days between them: 24 March is 14 days after 10 March."},
            {"type": "fill", "ask": "Complete the sentences about dates.",
             "code": ["In Excel, Ctrl + [[;]] types today's date.", "A date minus a date gives the number of [[days]] between them."],
             "extra": [":", "weeks"],
             "explain": "Ctrl + ; types today's date (Control + ; on a Mac). Dates are numbers of days, so subtracting them gives days."},
            {"type": "code", "title": "Find the mistake: dates shown as numbers",
             "html": "<p>The library list shows numbers like <strong>46400</strong> instead of dates. The numbers are right, but the cells have the General format.</p>"
                     "<p>Give <strong>B2</strong> to <strong>B4</strong> the <strong>Short date</strong> format. The atlas should show <strong>13/01/2027</strong>.</p>",
             "sheet": sheet(lost, 2, 4, fmt_=each(["A1", "B1"], {"b": True}), target=["B2", "B3", "B4"], widths={"B": 110}),
             "hint": "Select B2 to B4 and pick Short date in the Number box (or press Ctrl + Shift + #).",
             "checks": [fmt("B2:B4", {"number": "date"}, "B2 to B4 have a date format", "B2 to B4 should have a date format, such as Short date. Now {got}.")],
             "solution": ["Format B2:B4: Short date"]},
            {"type": "code", "title": "Your turn: days to the holiday",
             "html": "<p>Today is in <strong>B1</strong>. The holiday starts on 27 December 2026.</p>"
                     "<ul><li>In <strong>B2</strong>, type the holiday date, day first: <strong>27/12/2026</strong>.</li>"
                     "<li>In <strong>B3</strong>, work out how many days to go: the holiday minus today.</li></ul>"
                     "<p>You should see <strong>7</strong> in B3.</p>",
             "sheet": sheet(count, 2, 3, fmt_=each(["A1", "A2", "A3"], {"b": True}), target=["B2", "B3"], widths={"A": 100, "B": 110}),
             "hint": "Type 27/12/2026 in B2. In B3, type =B2-B1.",
             "checks": [val("B2", 46383, fail="B2 should hold the date 27/12/2026, typed day first. It shows {got}.", label="B2 holds 27/12/2026"),
                        fmt("B2", {"number": "date"}, "B2 shows a date", "B2 should show a date. Type it with slashes, day first: 27/12/2026. Now {got}."),
                        val("B3", 7, formula=True, fail="B3 should show 7, the holiday minus today. It shows {got}."),
                        {"type": "uses_refs", "cell": "B3", "min": 2, "label": "B3 uses B2 and B1", "fail": "B3 should use cell references such as B2 and B1, not typed numbers. It has {got}."}],
             "solution": ["B2: 27/12/2026", "B3: =B2-B1"]},
        ]})

    # ---------- Lesson 6: Readable tables ----------
    plain = {"A1": "Month", "B1": "Income", "C1": "Spent", "D1": "Saved", "A2": "Jan", "B2": "120", "C2": "85", "D2": "=B2-C2",
             "A3": "Feb", "B3": "120", "C3": "110", "D3": "=B3-C3", "A4": "Mar", "B4": "150", "C4": "90", "D4": "=B4-C4"}
    good = {**each(["A1", "B1", "C1", "D1"], {"b": True, "bg": "#DDEBF7", "bd": "b"}), **each(rng("B2", "D4"), {"nf": "currency"})}
    out.append({
        "id": "readable-tables", "title": "Readable Tables",
        "summary": "Put it all together: a clear header row, good contrast, the same format down each column and only a few colours.",
        "steps": [
            {"type": "learn", "title": "Make it easy to read",
             "html": "<p>Formatting is not about making a sheet pretty. It is about making it quick to read. Two simple rules help most:</p>"
                     "<ul><li>Make the <strong>header row</strong> stand out, with bold and a light fill colour.</li>"
                     "<li>Keep good <strong>contrast</strong>: dark text on a light background, or light text on a dark background.</li></ul><!--term--><!--term-->"
                     "<p>Try it: select <strong>A1</strong> to <strong>D1</strong>, make it bold and give it a light fill. Then add a bottom border under it.</p>",
             "terms": [term("Header row"), term("Contrast")],
             "image": img("readable-table", "The same table twice. Before: no formatting, plain numbers. After: a bold header row with a light blue fill and a line under it, and every money column in the Currency format, so it is much quicker to read"),
             "sheet": sheet(plain, 4, 4, widths={"B": 90, "C": 90, "D": 90})},
            {"type": "quiz", "ask": "Which colours are easiest to read?",
             "options": ["Black text on a light yellow fill", "Yellow text on a white fill", "Light grey text on a light blue fill", "Dark blue text on a black fill"],
             "answer": 0, "explain": "Black on light yellow has strong contrast. The other pairs are both light or both dark, so the text is hard to see."},
            {"type": "learn", "title": "Keep it consistent",
             "html": "<p>A table is easier to read when it is <strong>consistent</strong>: every cell of the same kind looks the same. "
                     "If one money column uses Currency, they all should.</p><!--term-->"
                     "<p>Leave some <strong>white space</strong> too: make columns wide enough, and do not fill every cell with colour.</p><!--term-->"
                     "<p>This sheet has a clear header and Currency in every money column. Click around and look at the formats in the ribbon.</p>",
             "terms": [term("Consistent"), term("White space")],
             "sheet": sheet(plain, 4, 4, fmt_=good, widths={"B": 90, "C": 90, "D": 90}),
             "after": "<p>Only one colour is used, and only for the header. Everything else is plain, so the header stands out.</p>",
             "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result",
             "ask": "A table uses the Currency format in the Income column and the General format in the Spent column. What is the problem?",
             "options": ["The table is not consistent", "The totals will be wrong", "The table will not print", "Excel will show an error"],
             "answer": 0, "explain": "The numbers are still right, but the two money columns look different. Use the same format down every money column."},
            {"type": "fill", "ask": "Complete the sentences about readable tables.",
             "code": ["Make the [[header]] row stand out.", "Use the same [[format]] down each column."],
             "extra": ["bottom", "colour"],
             "explain": "A clear header row and the same format down each column make a table quick to read."},
            {"type": "code", "title": "Find the mistake: white on light yellow",
             "html": "<p>The header row has <strong>white</strong> text on a <strong>light yellow</strong> fill. The contrast is so low that the headings are hard to read.</p>"
                     "<p>Keep the white text and change the fill of <strong>A1</strong> to <strong>D1</strong> to <strong>Dark blue</strong>.</p>",
             "sheet": sheet(plain, 4, 4, fmt_={**each(["A1", "B1", "C1", "D1"], {"b": True, "bg": "#FFF2CC", "fc": "#FFFFFF"})}, target=["A1", "B1", "C1", "D1"],
                            widths={"B": 90, "C": 90, "D": 90}),
             "hint": "Select A1 to D1 and pick Dark blue in the fill colour box.",
             "checks": [fmt("A1:D1", {"fill": "Dark blue"}, "A1 to D1 have the fill colour Dark blue", "A1 to D1 should have the fill colour Dark blue. Now {got}."),
                        fmt("A1:D1", {"font_colour": "White"}, "A1 to D1 still have white text", "Keep the white text in A1 to D1. Now {got}.")],
             "solution": ["Format A1:D1: Fill colour Dark blue"]},
            {"type": "code", "title": "Your turn: a tidy money table",
             "html": "<p>Make this table easy to read:</p>"
                     "<ul><li>The header row, <strong>A1</strong> to <strong>D1</strong>: bold, with a fill colour of your choice.</li>"
                     "<li>The money, <strong>B2</strong> to <strong>D4</strong>: the <strong>Currency</strong> format, all the same.</li>"
                     "<li><strong>All borders</strong> on <strong>A1</strong> to <strong>D4</strong>.</li></ul>",
             "sheet": sheet(plain, 4, 4, target=rng("A1", "D4"), widths={"B": 90, "C": 90, "D": 90}),
             "hint": "Select A1 to D1, click B and pick a light fill. Select B2 to D4 and pick Currency. Select A1 to D4 and pick All borders.",
             "checks": [fmt("A1:D1", {"bold": True}, "A1 to D1 are bold", "The header row A1 to D1 should be bold. Now {got}."),
                        fmt("A1:D1", {"fill": "any"}, "A1 to D1 have a fill colour", "Give the header row A1 to D1 a fill colour. Now {got}."),
                        fmt("B2:D4", {"number": "currency"}, "B2 to D4 have the Currency format", "Every money cell, B2 to D4, should have the Currency format. Now {got}."),
                        fmt("A1:D4", {"border": "all"}, "A1 to D4 have all borders", "Every cell from A1 to D4 should have a line on all four sides. Now {got}.")],
             "solution": ["Format A1:D1: Bold, Fill colour Light blue", "Format B2:D4: Currency", "Format A1:D4: All borders"]},
        ]})

    # ---------- Lesson 7: Quiz and project ----------
    inv = {"A1": "Invoice", "A2": "Item", "B2": "Price", "C2": "Qty", "D2": "Total",
           "A3": "Paintbrushes, set of 10", "B3": "4.5", "C3": "2", "D3": "=B3*C3", "A4": "Glue", "B4": "1.25", "C4": "4", "D4": "=B4*C4",
           "A5": "Card", "B5": "0.6", "C5": "10", "D5": "=B5*C5", "A6": "Scissors", "B6": "3", "C6": "1", "D6": "=B6*C6",
           "A7": "Subtotal", "A8": "Tax rate", "B8": "0.1", "A9": "Total to pay"}
    # totals 9, 5, 6, 3; subtotal 23; tax 2.3; total 25.3 ($25.30)
    out.append({
        "id": "section-5-quiz-and-project", "title": "Quiz and Project: Invoice",
        "summary": "Check what you learned in Section 5, then format an invoice with headings, colours, money and a percentage tax rate, first here and then in Excel.",
        "steps": [
            {"type": "learn", "title": "Section 5 in a nutshell",
             "html": "<ul><li>Select the cells first, then choose a format. Formatting changes how a cell looks, not what is in it.</li>"
                     "<li><strong>Font</strong>: bold (Ctrl + B), italic (Ctrl + I), font size, font colour, fill colour and borders. Gridlines do not print, borders do.</li>"
                     "<li><strong>Alignment</strong>: left, centre or right, Wrap text for long text, and Merge and Centre for titles.</li>"
                     "<li><strong>Number</strong>: Currency, Percentage, decimal places and dates. The value stays the same.</li>"
                     "<li>Readable tables have a clear header row, good contrast, the same format down each column and only a few colours.</li></ul>"
                     "<p>The project is an <strong>invoice</strong>. It works out a <strong>subtotal</strong> and adds tax.</p><!--term--><!--term-->",
             "terms": [term("Invoice"), term("Subtotal")],
             "image": img("invoice-layout", "A finished invoice: the title Invoice merged and centred over four columns, a bold header row with a light fill, prices and totals in the Currency format, a long item name wrapped on two lines, a tax rate of 10%, and the total to pay, $25.30")},
            {"type": "quiz", "ask": "You make B2 bold and give it the Currency format. B2 held 4.5. What does B2 hold now?",
             "options": ["4.5", "$4.50", "4.50", "Bold $4.50"],
             "answer": 0, "explain": "Formats change how a cell looks, not what it holds. B2 still holds 4.5. It shows $4.50 in bold."},
            {"type": "quiz", "ask": "Which button colours the background of a cell?",
             "options": ["Fill colour", "Font colour", "Borders", "Wrap text"],
             "answer": 0, "explain": "The fill colour colours the background. The font colour colours the letters."},
            {"type": "quiz", "ask": "Which shortcut gives the selected cells the Currency format in Excel for Windows?",
             "options": ["Ctrl + Shift + $", "Ctrl + Shift + %", "Ctrl + B", "Ctrl + ;"],
             "answer": 0, "explain": "Ctrl + Shift + $ is Currency. Ctrl + Shift + % is Percentage, Ctrl + B is bold and Ctrl + ; types today's date."},
            {"type": "quiz", "ask": "What does 0.2 show with the Percentage format and no decimal places?",
             "options": ["20%", "0.2%", "2%", "200%"],
             "answer": 0, "explain": "Percentage shows the number times 100 with a % sign: 0.2 \u00d7 100 = 20, so 20%."},
            {"type": "quiz", "ask": "A title should sit in the middle of a table that is four columns wide. What should you use?",
             "options": ["Merge and Centre over the four cells", "Wrap Text in each of the four cells", "Centre alignment in the first cell only", "A wider first column with a bigger font"],
             "answer": 0, "explain": "Merge and Centre joins the four cells into one and centres the title over the table."},
            {"type": "quiz", "ask": "B1 holds 01/09/2027 and B2 holds 08/09/2027. What does =B2-B1 give?",
             "options": ["7", "8", "6", "09/09/2027"],
             "answer": 0, "explain": "Dates are numbers of days, so the later date minus the earlier one gives the days between them: 7."},
            {"type": "quiz", "ask": "Which of these will not show on paper when you print?",
             "options": ["Gridlines", "Borders", "Fill colours", "Bold text"],
             "answer": 0, "explain": "Gridlines are only on screen. Borders, fill colours and bold text all print."},
            {"type": "quiz", "ask": "Showing fewer decimal places changes the number that formulas use.",
             "options": ["True", "False"], "answer": 1,
             "explain": "False. Decimal places only change what you see. Formulas still use the full number."},
            {"type": "fill", "ask": "Complete the sentences about formatting.",
             "code": ["Select the cells [[first]], then choose the format.", "[[Borders]] print, but gridlines do not."],
             "extra": ["last", "Fills"],
             "explain": "Always select the cells first. Borders print and gridlines do not."},
            {"type": "fill", "ask": "Complete the sentences about number formats.",
             "code": ["The [[Currency]] format adds a money sign.", "The Percentage format shows 0.5 as [[50%]]."],
             "extra": ["General", "5%"],
             "explain": "Currency adds a money sign and two decimal places. Percentage shows 0.5 as 50%."},
            {"type": "code", "project": True, "title": "Project: Invoice",
             "html": "<p>A craft club sends this <strong>invoice</strong> to a school. Finish the formulas, then format it so it is clear and ready to send.</p>"
                     "<p><strong>Formulas</strong> (the totals in D3 to D6 are done):</p>"
                     "<ul><li><strong>D7</strong>, the subtotal: add up D3 to D6 with SUM.</li>"
                     "<li><strong>D8</strong>, the tax: the subtotal times the tax rate in B8.</li>"
                     "<li><strong>D9</strong>, the total to pay: the subtotal plus the tax.</li></ul>"
                     "<p><strong>Formats</strong>:</p>"
                     "<ul><li><strong>A1</strong>: bold, size 14 or bigger, merged and centred over <strong>A1</strong> to <strong>D1</strong>.</li>"
                     "<li><strong>A2</strong> to <strong>D2</strong>: bold, with a fill colour.</li>"
                     "<li><strong>A3</strong>: Wrap text, so the long item name fits.</li>"
                     "<li><strong>B3</strong> to <strong>B6</strong> and <strong>D3</strong> to <strong>D9</strong>: the Currency format.</li>"
                     "<li><strong>B8</strong>: the Percentage format.</li>"
                     "<li><strong>All borders</strong> on <strong>A2</strong> to <strong>D6</strong>.</li></ul>"
                     "<p>You should see a subtotal of <strong>$23.00</strong>, tax of <strong>$2.30</strong> and <strong>$25.30</strong> to pay.</p>",
             "sheet": sheet(inv, 4, 9, open_=["B8"], target=["D7", "D8", "D9"], widths={"A": 130, "B": 80, "C": 56, "D": 90}),
             "hint": "D7 is =SUM(D3:D6), D8 is =D7*B8 and D9 is =D7+D8. Then select each group of cells and use the ribbon: on a phone, type the range, such as A1:D1, in the Name Box.",
             "checks": [fn("D7", "SUM"), val("D7", 23, formula=True, label="D7 shows 23"),
                        val("D8", 2.3, formula=True, fail="D8 should show 2.3, the subtotal times the tax rate. It shows {got}.", label="D8 shows 2.3"),
                        val("D9", 25.3, formula=True, fail="D9 should show 25.3, the subtotal plus the tax. It shows {got}.", label="D9 shows 25.3"),
                        fmt("A1:D1", {"merge": True}, "A1 to D1 are merged", "Merge and centre A1 to D1. Now {got}."),
                        fmt("A1", {"bold": True, "size": {"min": 14}}, "A1 is bold and size 14 or bigger", "The title in A1 should be bold and size 14 or bigger. Now {got}."),
                        fmt("A2:D2", {"bold": True, "fill": "any"}, "A2 to D2 are bold with a fill colour", "The header row A2 to D2 should be bold with a fill colour. Now {got}."),
                        fmt("A3", {"wrap": True}, "A3 has Wrap text on", "Turn on Wrap text for A3. Now {got}."),
                        fmt("B3:B6", {"number": "currency"}, "B3 to B6 have the Currency format", "The prices B3 to B6 should have the Currency format. Now {got}."),
                        fmt("D3:D9", {"number": "currency"}, "D3 to D9 have the Currency format", "The totals D3 to D9 should have the Currency format. Now {got}."),
                        fmt("B8", {"number": "percent"}, "B8 has the Percentage format", "The tax rate in B8 should have the Percentage format, so it shows 10%. Now {got}."),
                        fmt("A2:D6", {"border": "all"}, "A2 to D6 have all borders", "Every cell from A2 to D6 should have a line on all four sides. Now {got}."),
                        val("B8", 0.1, fail="Keep the tax rate in B8 as 0.1 (10%). It shows {got}.", label="B8 is still 10%")],
             "solution": ["D7: =SUM(D3:D6)", "D8: =D7*B8", "D9: =D7+D8",
                          "Format A1:D1: Merge and Centre", "Format A1: Bold, Size 14", "Format A2:D2: Bold, Fill colour Light green",
                          "Format A3: Wrap text", "Format B3:B6: Currency", "Format D3:D9: Currency", "Format B8: Percentage", "Format A2:D6: All borders"]},
            {"type": "learn", "title": "Now try it in Excel", "practice": True,
             "html": "<p>Open Excel and format the same invoice in the real program.</p>"
                     "<ol><li>Download the practice file and open it in Excel. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                     "<li>Type the formulas in <strong>D7</strong>, <strong>D8</strong> and <strong>D9</strong>.</li>"
                     "<li>Select <strong>A1</strong> to <strong>D1</strong> and click <strong>Home &gt; Merge &amp; Center</strong>. Make the title bold and pick size 14 in the Font Size box.</li>"
                     "<li>Select <strong>A2</strong> to <strong>D2</strong>. Press <kbd>Ctrl</kbd> + <kbd>B</kbd> and pick a light colour from the <strong>Fill Color</strong> button.</li>"
                     "<li>Click <strong>A3</strong> and click <strong>Wrap Text</strong>.</li>"
                     "<li>Select <strong>B3</strong> to <strong>B6</strong>, hold <kbd>Ctrl</kbd> and select <strong>D3</strong> to <strong>D9</strong> as well. "
                     "Press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>$</kbd> for Currency. Your money sign may be different.</li>"
                     "<li>Click <strong>B8</strong> and click <strong>%</strong> (Percent Style).</li>"
                     "<li>Select <strong>A2</strong> to <strong>D6</strong> and pick <strong>All Borders</strong> from the Borders button.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>P</kbd> to see the print preview: the borders show, the gridlines do not. Press <kbd>Esc</kbd> to go back.</li>"
                     "<li>Save your work with <kbd>Ctrl</kbd> + <kbd>S</kbd> (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>).</li></ol>"
                     "<p>Then open the model answer to compare.</p>",
             "excel": {"path": "Home > Font, Home > Alignment and Home > Number", "win": "Ctrl + 1 opens Format Cells", "mac": "Command + 1 opens Format Cells"},
             "remember": REM[7]},
        ]})
    return out


def main():
    data = {"lessons": lessons()}
    import sys
    sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
    from make_excel_section1 import balance_first
    balance_first(data["lessons"], 5)
    XC.mkdir(parents=True, exist_ok=True)
    (XC / "section-5.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-5.json", sum(len(l["steps"]) for l in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
