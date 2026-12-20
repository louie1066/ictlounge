"""Builds content/excel-course/notes-5.json (Excel Basic, Section 5 notes). Run: python3 scripts/make_excel_notes5.py
Reuses the approved key word cards (T), Remember boxes (REM) and "In Excel" boxes from make_excel_section5.py.
Every practice sheet has the mini ribbon ("ribbon": true). A solution with formats is shown as a locked sheet (generate.py, pc_sheet_solution)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import XC, img  # noqa: E402
from make_excel_section5 import (T, REM, BOLD_BOX, FILL_BOX, BORDER_BOX, ALIGN_BOX, WRAP_BOX, NUMBER_BOX, DEC_BOX, DATE_BOX,  # noqa: E402
                                 each, rng)

IMG = {
    "home": img("home-tab-groups", "The Home tab of the Excel ribbon with three groups labelled: Font, with Bold, Italic, font size, font colour, fill colour and borders; Alignment, with left, centre, right, Wrap Text and Merge and Center; and Number, with the Number Format box, Percent Style and the decimal buttons"),
    "font": img("font-group", "Four ways to change text. Bold makes the word Total thicker. Italic slants the word Note. Font size 16 makes the title bigger than size 11. Font colour Dark blue changes the colour of the letters but not the cell"),
    "fill": img("fill-and-font-colour", "Two cells side by side. In the first, the font colour is red: the letters are red and the cell is white. In the second, the fill colour is light yellow: the cell is yellow behind black letters"),
    "borders": img("borders-and-gridlines", "The same table twice. On screen it has pale grey gridlines. When printed, the gridlines are gone, but black borders added round the table still show"),
    "align": img("cell-alignment", "Three cells showing the word Maths aligned left, centred and aligned right. Under them, a column of numbers lines up on the right, so the heading aligned right sits over the numbers"),
    "wrap": img("wrap-and-merge", "Top: the heading Total cost for the trip is cut off in its cell; with Wrap Text it shows on two lines and the row is taller. Bottom: four cells A1 to D1 are merged into one, and the title Snack shop sales is centred over the table"),
    "numbers": img("number-formats-look", "One number, three looks. The cell holds 0.15. With the General format it shows 0.15, with the Percentage format it shows 15%, and the formula bar still shows 0.15. Below, 4.5 with the Currency format shows $4.50"),
    "decimals": img("decimal-places", "The number 3.333333333 in a cell. Decrease Decimal shows it as 3.33, then 3.3, then 3. Increase Decimal adds the places back. The formula bar shows the same number every time"),
    "dates": img("dates-are-numbers", "The date 25/12/2026 in a cell. With the General format the same cell shows 46381, the number of days since the start of 1900. Below, 01/01/2027 minus 25/12/2026 equals 7 days"),
    "readable": img("readable-table", "The same table twice. Before: no formatting, plain numbers. After: a bold header row with a light blue fill and a line under it, and every money column in the Currency format, so it is much quicker to read"),
}


def terms(*words):
    return [{"term": w, "say": T[w][0]} for w in words]


def sheet(cells, cols=3, rows=4, fmt=None, **kw):
    s = {"cells": cells, "cols": cols, "rows": rows, "ribbon": True}
    if fmt:
        s["fmt"] = fmt
    s.update(kw)
    return s


def done(cells, cols, rows, fmt, **kw):
    """A solution: the same cells with the formats the task asks for."""
    s = {"cells": cells, "cols": cols, "rows": rows, "fmt": fmt}
    s.update(kw)
    return s


H3 = each(["A1", "B1", "C1"], {"b": True})
PETS = {"A1": "Pet", "B1": "Owner", "C1": "Age", "A2": "Dog", "B2": "Sam", "C2": "4", "A3": "Cat", "B3": "Lea", "C3": "2", "A4": "Fish", "B4": "Tom", "C4": "1"}
GAMES = {"A1": "Games night", "A2": "Game", "B2": "Players", "C2": "Time", "A3": "Chess", "B3": "2", "C3": "30", "A4": "Cards", "B4": "4", "C4": "20"}
RUN = {"A1": "Runner", "B1": "Laps", "C1": "Time", "A2": "Ana", "B2": "8", "C2": "12", "A3": "Ben", "B3": "6", "C3": "10", "A4": "Cai", "B4": "9", "C4": "14"}
BUDGET = {"A1": "Item", "B1": "Cost", "A2": "Food", "B2": "45", "A3": "Bus", "B3": "12.5", "A4": "Phone", "B4": "10"}
SALE = {"A1": "Item", "B1": "Price", "C1": "Off", "A2": "Shirt", "B2": "15", "C2": "0.1", "A3": "Shoes", "B3": "40", "C3": "0.25", "A4": "Hat", "B4": "8.5", "C4": "0.05"}

CONCEPTS = [
    {"id": "fonts", "lesson": "bold-italic-font-size-and-colour", "title": "Bold, italic, font size and colour",
     "intro": "<p>Formatting changes how a cell looks, not what is in it. The <strong>Font</strong> group on the Home tab changes the letters: "
              "<strong>bold</strong>, <strong>italic</strong>, the <strong>font size</strong> and the <strong>font colour</strong>.</p>"
              "<p>Always select the cells first, then click the button.</p>",
     "terms": terms("Select first", "Bold", "Italic", "Font size", "Font colour"),
     "steps": ["Select the cells, such as the header row A1 to C1.", "Click B for bold (Ctrl + B) or I for italic (Ctrl + I).",
               "Pick a size in the Font Size box: 11 is normal, 14 to 16 suits a title.", "Pick a colour from the font colour arrow (the A with a coloured line).",
               "Click a cell and read the formula bar: the contents have not changed."],
     "images": [IMG["home"], IMG["font"]],
     "example": {"excel": BOLD_BOX, "title": "Headings that stand out",
                 "intro": "<p>Select A1 to C1 and make them bold. Then make A1 italic and see the I button light up when you click A1.</p>",
                 "sheet": sheet(PETS),
                 "explain": ["Bold headings make the columns easy to find.", "Bold and italic switch on and off with each click.", "The words in the cells are still the same."]},
     "mistakes": [{"wrong": "Clicking Bold before selecting the cells", "why": "Excel formats only what is selected, so the wrong cell changes.", "right": "Select the cells first, then click Bold"},
                  {"wrong": "Making the whole table bold", "why": "If everything is bold, nothing stands out.", "right": "Make only the header row bold"},
                  {"wrong": "Using a big font size for every cell", "why": "The columns get too narrow for the bigger text.", "right": "Keep 11 for data and use a bigger size only for a title"}],
     "practice": [
         {"level": "Easy", "title": "Bold headings", "task": "<p>Make <strong>A1</strong> to <strong>C1</strong> bold.</p>",
          "starter": sheet(PETS), "solution": done(PETS, 3, 4, H3), "explain": "<p>Select A1 to C1 and press Ctrl + B.</p>"},
         {"level": "Medium", "title": "A title", "task": "<p>Make the title in <strong>A1</strong> bold, size <strong>16</strong>, with the font colour <strong>Dark blue</strong>. Make <strong>A2</strong> to <strong>C2</strong> bold.</p>",
          "starter": sheet(GAMES, widths={"A": 110}),
          "solution": done(GAMES, 3, 4, {"A1": {"b": True, "sz": 16, "fc": "#1F3864"}, **each(["A2", "B2", "C2"], {"b": True})}, widths={"A": 110}),
          "explain": "<p>The title is the most important text, so it gets the biggest size. The row gets taller by itself.</p>"},
         {"level": "Challenge", "title": "A note in italics", "task": "<p>Make the headings bold. Then type <strong>Times in minutes</strong> in <strong>A6</strong> and make it italic with the font colour <strong>Blue</strong>.</p>",
          "starter": sheet(RUN, 3, 6),
          "solution": done({**RUN, "A6": "Times in minutes"}, 3, 6, {**H3, "A6": {"i": True, "fc": "#0070C0"}}),
          "explain": "<p>Italic is good for a short note that explains the table, because it looks different from the data.</p>"},
     ],
     "remember": REM[1]},
    {"id": "fill-and-borders", "lesson": "fill-colour-and-borders", "title": "Fill colour and borders",
     "intro": "<p>A <strong>fill colour</strong> colours the background of a cell. A <strong>border</strong> is a line round or between cells. "
              "The pale <strong>gridlines</strong> you see on screen do not print, so add borders if you want lines on paper.</p>",
     "terms": terms("Fill colour", "Border", "Gridlines", "Format Cells"),
     "steps": ["Select the cells.", "Click the arrow next to the paint pot (Fill Color) and pick a light colour.",
               "Click the arrow next to the Borders button and pick All Borders, Outside Borders or Bottom Border.",
               "For every border and colour choice in one place, press Ctrl + 1 to open Format Cells."],
     "images": [IMG["fill"], IMG["borders"]],
     "example": {"excel": BORDER_BOX, "title": "Borders three ways",
                 "intro": "<p>Select A1 to C4 and try All borders, then No border, then Outside borders. Then put a Bottom border under A1 to C1.</p>",
                 "sheet": sheet(RUN, fmt=H3),
                 "explain": ["All borders draws a line round every cell.", "Outside borders draws one box round the selection.", "A bottom border under the headings separates them from the data."]},
     "mistakes": [{"wrong": "Expecting the gridlines to print", "why": "Gridlines are only on screen.", "right": "Add borders to the cells you want lines round"},
                  {"wrong": "A different bright colour on every row", "why": "Too many colours are hard to read and mean nothing.", "right": "Use one light fill, for the header row"},
                  {"wrong": "Picking the font colour when you wanted the fill", "why": "The letters change colour instead of the cell.", "right": "Use the paint pot for the cell, the A for the letters"}],
     "practice": [
         {"level": "Easy", "title": "A header colour", "task": "<p>Give <strong>A1</strong> to <strong>C1</strong> the fill colour <strong>Light green</strong>.</p>",
          "starter": sheet(PETS, fmt=H3), "solution": done(PETS, 3, 4, each(["A1", "B1", "C1"], {"b": True, "bg": "#E2EFDA"})),
          "explain": "<p>A light fill keeps the dark text easy to read.</p>"},
         {"level": "Medium", "title": "Lines to print", "task": "<p>Put <strong>all borders</strong> on <strong>A1</strong> to <strong>C4</strong>.</p>",
          "starter": sheet(RUN, fmt=H3), "solution": done(RUN, 3, 4, {**{k: {"bd": "tblr"} for k in rng("A1", "C4")}, **{k: {"b": True, "bd": "tblr"} for k in ["A1", "B1", "C1"]}}),
          "explain": "<p>Every cell now has a line on all four sides, on screen and on paper.</p>"},
         {"level": "Challenge", "title": "A box and a line", "task": "<p>Put <strong>outside borders</strong> round <strong>A1</strong> to <strong>C4</strong>, and a <strong>bottom border</strong> under <strong>A1</strong> to <strong>C1</strong>.</p>",
          "starter": sheet(PETS, fmt=H3),
          "solution": done(PETS, 3, 4, {"A1": {"b": True, "bd": "tbl"}, "B1": {"b": True, "bd": "tb"}, "C1": {"b": True, "bd": "tbr"}, "A2": {"bd": "l"}, "C2": {"bd": "r"},
                                        "A3": {"bd": "l"}, "C3": {"bd": "r"}, "A4": {"bd": "bl"}, "B4": {"bd": "b"}, "C4": {"bd": "br"}}),
          "explain": "<p>Select A1 to C4 for Outside borders, then select A1 to C1 for Bottom border. The order does not matter.</p>"},
     ],
     "remember": REM[2]},
    {"id": "alignment-wrap-merge", "lesson": "alignment-wrap-text-and-merge", "title": "Alignment, wrap text, merge and centre",
     "intro": "<p>Text sits on the left of a cell and numbers on the right. <strong>Alignment</strong> moves them left, centre or right. "
              "<strong>Wrap text</strong> keeps long text inside its cell on more than one line. <strong>Merge and Centre</strong> joins cells into one, for a title over a table.</p>",
     "terms": terms("Alignment", "Wrap text", "New line in a cell", "Merge and Centre"),
     "steps": ["Select the cells.", "Click Align Left, Center or Align Right in the Alignment group.",
               "For a long heading, click Wrap Text: the row gets taller.", "For a title, select the cells it should cover, such as A1 to D1, and click Merge & Center.",
               "In Excel, Alt + Enter starts a new line exactly where you want while you type."],
     "images": [IMG["align"], IMG["wrap"]],
     "example": {"excel": WRAP_BOX, "title": "A title over the table",
                 "intro": "<p>Select A1 to C1 and click Merge &amp; Centre. Then click B2 and turn on Wrap text.</p>",
                 "sheet": sheet({"A1": "Football club", "A2": "Name", "B2": "Goals scored this season", "C2": "Games", "A3": "Ana", "B3": "12", "C3": "20"}, 3, 3),
                 "explain": ["The merged cell is called A1, the name of its top-left cell.", "Wrap text shows the long heading on two lines.", "Click Merge & Centre again to unmerge."]},
     "mistakes": [{"wrong": "Merging cells inside a table of numbers", "why": "Merged cells make sorting, filtering and copying harder.", "right": "Merge only a title above the table"},
                  {"wrong": "Selecting only one cell before Merge & Centre", "why": "There is nothing to join with.", "right": "Select every cell the title should cover, such as A1:D1"},
                  {"wrong": "Making a column very wide for one long heading", "why": "The whole column gets wide, and the table spreads out.", "right": "Turn on Wrap text for the heading"}],
     "practice": [
         {"level": "Easy", "title": "Centre the headings", "task": "<p>Centre <strong>B1</strong> and <strong>C1</strong>.</p>",
          "starter": sheet(RUN, fmt=H3), "solution": done(RUN, 3, 4, {"A1": {"b": True}, "B1": {"b": True, "al": "center"}, "C1": {"b": True, "al": "center"}}),
          "explain": "<p>Centred headings sit over the middle of their columns.</p>"},
         {"level": "Medium", "title": "Merge a title", "task": "<p>Merge and centre the title over <strong>A1</strong> to <strong>C1</strong>.</p>",
          "starter": sheet(GAMES, fmt=each(["A2", "B2", "C2"], {"b": True})),
          "solution": done(GAMES, 3, 4, {"A1": {"mg": "A1:C1", "al": "center"}, **each(["A2", "B2", "C2"], {"b": True})}),
          "explain": "<p>Select A1 to C1, then click Merge &amp; Centre once.</p>"},
         {"level": "Challenge", "title": "Long headings", "task": "<p>Turn on Wrap text for <strong>B1</strong> and <strong>C1</strong>, centre them, and make them bold.</p>",
          "starter": sheet({"A1": "Name", "B1": "Books read this year", "C1": "Favourite book", "A2": "Ana", "B2": "14", "C2": "Holes", "A3": "Ben", "B3": "9", "C3": "Wonder"}, 3, 3),
          "solution": done({"A1": "Name", "B1": "Books read this year", "C1": "Favourite book", "A2": "Ana", "B2": "14", "C2": "Holes", "A3": "Ben", "B3": "9", "C3": "Wonder"}, 3, 3,
                           {"B1": {"b": True, "wr": True, "al": "center"}, "C1": {"b": True, "wr": True, "al": "center"}}),
          "explain": "<p>Select B1 to C1 once and click all three buttons: Bold, Wrap text and Centre.</p>"},
     ],
     "remember": REM[3]},
    {"id": "number-formats", "lesson": "number-formats", "title": "Number formats",
     "intro": "<p>A <strong>number format</strong> changes how a number looks, not the number itself. <strong>Currency</strong> adds a money sign and two decimal places. "
              "<strong>Percentage</strong> shows the number times 100 with a % sign. <strong>Increase Decimal</strong> and <strong>Decrease Decimal</strong> change how many decimal places show.</p>"
              "<p>Formulas always use the full number, whatever it shows.</p>",
     "terms": terms("Number format", "Currency", "Percentage", "Decimal places", "Increase and Decrease Decimal"),
     "steps": ["Select the numbers.", "Pick a format in the Number Format box (it says General at first): Currency, Percentage, Number and others.",
               "Or press Ctrl + Shift + $ for Currency, or Ctrl + Shift + % for Percentage.",
               "Click Increase Decimal or Decrease Decimal to show more or fewer decimal places.",
               "Click a cell and read the formula bar: the number has not changed."],
     "images": [IMG["numbers"], IMG["decimals"]],
     "example": {"excel": NUMBER_BOX, "title": "Money and percentages",
                 "intro": "<p>Select B2 to B4 and pick Currency. Select C2 to C4 and click %. Click C3 and read the formula bar.</p>",
                 "sheet": sheet(SALE, widths={"B": 90}),
                 "explain": ["B4 shows $8.50: Currency adds the money sign and the second decimal place.", "C3 shows 25% but still holds 0.25.", "A formula such as =B3*C3 uses 0.25, so it gives 10."]},
     "mistakes": [{"wrong": "Typing $ signs and % signs by hand into text", "why": "Text such as \u201c$8.50 each\u201d is not a number, so formulas cannot use it.", "right": "Type the number and use a number format"},
                  {"wrong": "Thinking fewer decimal places changes the total", "why": "The cells still hold the full numbers.", "right": "Use ROUND in a formula if you really need a rounded value"},
                  {"wrong": "Typing 25, then giving it the Percentage format", "why": "25 times 100 shows as 2500%.", "right": "Type 0.25, or type 25% with the % sign"}],
     "practice": [
         {"level": "Easy", "title": "Money", "task": "<p>Give <strong>B2</strong> to <strong>B4</strong> the <strong>Currency</strong> format.</p>",
          "starter": sheet(BUDGET, 2, 4, fmt=each(["A1", "B1"], {"b": True}), widths={"B": 90}),
          "solution": done(BUDGET, 2, 4, {**each(["A1", "B1"], {"b": True}), **each(["B2", "B3", "B4"], {"nf": "currency"})}, widths={"B": 90}),
          "explain": "<p>Bus shows $12.50 and phone shows $10.00.</p>"},
         {"level": "Medium", "title": "Per cent off", "task": "<p>Give <strong>C2</strong> to <strong>C4</strong> the <strong>Percentage</strong> format, and <strong>B2</strong> to <strong>B4</strong> the <strong>Currency</strong> format.</p>",
          "starter": sheet(SALE, fmt=H3, widths={"B": 90}),
          "solution": done(SALE, 3, 4, {**H3, **each(["B2", "B3", "B4"], {"nf": "currency"}), **each(["C2", "C3", "C4"], {"nf": "percent"})}, widths={"B": 90}),
          "explain": "<p>The shirt is 10% off, the shoes 25% and the hat 5%.</p>"},
         {"level": "Challenge", "title": "Fair shares", "task": "<p>Four friends share each bill. <strong>C2</strong> to <strong>C4</strong> divide by 4. "
                                                                  "Show them as <strong>Currency</strong>, then use Decrease Decimal so they show no decimal places.</p>",
          "starter": sheet({"A1": "Bill", "B1": "Cost", "C1": "Each", "A2": "Pizza", "B2": "23", "C2": "=B2/4", "A3": "Cinema", "B3": "38", "C3": "=B3/4", "A4": "Bowling", "B4": "29", "C4": "=B4/4"}, fmt=H3),
          "solution": done({"A1": "Bill", "B1": "Cost", "C1": "Each", "A2": "Pizza", "B2": "23", "C2": "=B2/4", "A3": "Cinema", "B3": "38", "C3": "=B3/4", "A4": "Bowling", "B4": "29", "C4": "=B4/4"},
                           3, 4, {**H3, **each(["C2", "C3", "C4"], {"nf": "currency", "dp": 0})}),
          "explain": "<p>Pizza shows $6, but each person really owes 5.75. Showing no decimal places is fine for a rough plan, not for a bill.</p>"},
     ],
     "remember": REM[4]},
    {"id": "dates", "lesson": "dates-in-cells", "title": "Dates in cells",
     "intro": "<p>Excel stores a <strong>date</strong> as a number: the count of days since the start of 1900. A <strong>date format</strong> shows that number as a date. "
              "Because dates are numbers, one date minus another gives the days between them.</p>"
              "<p>Whether you type the day or the month first depends on your computer's region settings. This page reads the day first: 25/12/2026.</p>",
     "terms": terms("Date", "Date format", "Short date and long date", "Today's date"),
     "steps": ["Type a date with slashes, such as 25/12/2026. Excel gives it a date format by itself.",
               "To change its look, pick Short Date or Long Date in the Number Format box.", "Press Ctrl + ; to type today's date.",
               "To find the days between two dates, subtract them: =B2-B1.", "If a date shows as a number such as 46381, give the cell a date format."],
     "images": [IMG["dates"]],
     "example": {"excel": DATE_BOX, "title": "Days until",
                 "intro": "<p>B3 works out the days between B1 and B2. Change B2 to another date and watch B3 change.</p>",
                 "sheet": sheet({"A1": "From", "B1": "01/09/2027", "A2": "To", "B2": "20/09/2027", "A3": "Days", "B3": "=B2-B1"}, 2, 3, fmt=each(["A1", "A2", "A3"], {"b": True}), widths={"B": 110}),
                 "explain": ["B3 shows 19: there are 19 days from 1 September to 20 September.", "Pick Long date for B1 to see 1 September 2027.", "The number of days does not change when the look of the dates changes."]},
     "mistakes": [{"wrong": "Typing the month first, such as 12/25/2026, with UK settings", "why": "There is no month 25, so Excel keeps it as text and cannot do sums with it.", "right": "Type the date in the order your region uses, or as 25 Dec 2026"},
                  {"wrong": "Leaving a date in the General format", "why": "It shows as a number such as 46381.", "right": "Give the cell a date format"},
                  {"wrong": "Using Ctrl + ; for a date that should change every day", "why": "It types today's date as a fixed date.", "right": "In Excel, the TODAY function gives a date that updates"}],
     "practice": [
         {"level": "Easy", "title": "Show the dates", "task": "<p>Give <strong>B2</strong> to <strong>B3</strong> the <strong>Short date</strong> format.</p>",
          "starter": sheet({"A1": "Event", "B1": "Date", "A2": "Concert", "B2": "46450", "A3": "Match", "B3": "46470"}, 2, 3, fmt=each(["A1", "B1"], {"b": True}), widths={"B": 110}),
          "solution": done({"A1": "Event", "B1": "Date", "A2": "Concert", "B2": "46450", "A3": "Match", "B3": "46470"}, 2, 3,
                           {**each(["A1", "B1"], {"b": True}), **each(["B2", "B3"], {"nf": "shortdate"})}, widths={"B": 110}),
          "explain": "<p>The concert is on 04/03/2027 and the match on 24/03/2027.</p>"},
         {"level": "Medium", "title": "Long dates", "task": "<p>Give <strong>B2</strong> to <strong>B3</strong> the <strong>Long date</strong> format, and make column B wider if you need to.</p>",
          "starter": sheet({"A1": "Event", "B1": "Date", "A2": "Fair", "B2": "05/06/2027", "A3": "Picnic", "B3": "19/06/2027"}, 2, 3, fmt=each(["A1", "B1"], {"b": True}), widths={"B": 110}),
          "solution": done({"A1": "Event", "B1": "Date", "A2": "Fair", "B2": "05/06/2027", "A3": "Picnic", "B3": "19/06/2027"}, 2, 3,
                           {**each(["A1", "B1"], {"b": True}), **each(["B2", "B3"], {"nf": "longdate"})}, widths={"B": 170}),
          "explain": "<p>The fair shows 5 June 2027. A long date needs a wider column.</p>"},
         {"level": "Challenge", "title": "How many days?", "task": "<p>In <strong>B3</strong>, work out how many days there are from the start to the end. You should see <strong>45</strong>.</p>",
          "starter": sheet({"A1": "Start", "B1": "01/03/2027", "A2": "End", "B2": "15/04/2027", "A3": "Days"}, 2, 3, fmt=each(["A1", "A2", "A3"], {"b": True}), widths={"B": 110}),
          "solution": done({"A1": "Start", "B1": "01/03/2027", "A2": "End", "B2": "15/04/2027", "A3": "Days", "B3": "=B2-B1"}, 2, 3, each(["A1", "A2", "A3"], {"b": True}), widths={"B": 110}),
          "explain": "<p>B3 is =B2-B1: 30 days to the end of March, plus 15 in April, makes 45.</p>"},
     ],
     "remember": REM[5]},
    {"id": "readable-tables", "lesson": "readable-tables", "title": "Readable tables",
     "intro": "<p>Good formatting makes a sheet quick to read. Make the <strong>header row</strong> stand out, keep good <strong>contrast</strong>, "
              "stay <strong>consistent</strong> down each column and leave some <strong>white space</strong>.</p>",
     "terms": terms("Header row", "Contrast", "Consistent", "White space"),
     "steps": ["Make the header row bold, with one light fill colour.", "Put a bottom border under the header row, or borders round the table.",
               "Give every money column the Currency format, and every per cent column the Percentage format.", "Make the columns wide enough, so nothing is cut off.",
               "Check the contrast: dark text on light fills."],
     "images": [IMG["readable"]],
     "example": {"title": "Tidy it up",
                 "intro": "<p>Format this table: a bold header with a light fill and a bottom border, and Currency for B2 to C4.</p>",
                 "sheet": sheet({"A1": "Week", "B1": "Earned", "C1": "Spent", "A2": "1", "B2": "20", "C2": "12.5", "A3": "2", "B3": "25", "C3": "18", "A4": "3", "B4": "20", "C4": "9.75"}, widths={"B": 90, "C": 90}),
                 "explain": ["The header row now stands out from the data.", "Both money columns look the same.", "One light colour is enough."]},
     "mistakes": [{"wrong": "Light text on a light fill", "why": "Low contrast makes the text hard to read.", "right": "Dark text on a light fill, or white text on a dark fill"},
                  {"wrong": "Different formats in the same column", "why": "The reader cannot compare the values quickly.", "right": "Use one format down the whole column"},
                  {"wrong": "Colouring cells just to look nice", "why": "Colour then means nothing, and the important cells do not stand out.", "right": "Use colour for a reason, such as the header row"}],
     "practice": [
         {"level": "Easy", "title": "A clear header", "task": "<p>Make <strong>A1</strong> to <strong>C1</strong> bold with the fill colour <strong>Light blue</strong>.</p>",
          "starter": sheet(SALE), "solution": done(SALE, 3, 4, each(["A1", "B1", "C1"], {"b": True, "bg": "#DDEBF7"})),
          "explain": "<p>Dark text on light blue has good contrast.</p>"},
         {"level": "Medium", "title": "Better contrast", "task": "<p>The header has yellow text on a white cell. Change the font colour of <strong>A1</strong> to <strong>C1</strong> to <strong>Black</strong>.</p>",
          "starter": sheet(RUN, fmt=each(["A1", "B1", "C1"], {"b": True, "fc": "#FFFF00"})),
          "solution": done(RUN, 3, 4, each(["A1", "B1", "C1"], {"b": True, "fc": "#000000"})),
          "explain": "<p>Yellow on white is almost impossible to read. Black on white has the strongest contrast.</p>"},
         {"level": "Challenge", "title": "The full tidy-up", "task": "<p>Make the header bold with a light fill, give <strong>B2</strong> to <strong>C4</strong> the Currency format, and put all borders on <strong>A1</strong> to <strong>C4</strong>.</p>",
          "starter": sheet({"A1": "Week", "B1": "Earned", "C1": "Spent", "A2": "1", "B2": "20", "C2": "12.5", "A3": "2", "B3": "25", "C3": "18", "A4": "3", "B4": "20", "C4": "9.75"}, widths={"B": 90, "C": 90}),
          "solution": done({"A1": "Week", "B1": "Earned", "C1": "Spent", "A2": "1", "B2": "20", "C2": "12.5", "A3": "2", "B3": "25", "C3": "18", "A4": "3", "B4": "20", "C4": "9.75"}, 3, 4,
                           {**{k: {"bd": "tblr"} for k in ["A2", "A3", "A4"]}, **{k: {"bd": "tblr", "nf": "currency"} for k in rng("B2", "C4")},
                            **{k: {"b": True, "bg": "#E2EFDA", "bd": "tblr"} for k in ["A1", "B1", "C1"]}}, widths={"B": 90, "C": 90}),
          "explain": "<p>This is the same tidy-up you will do for the invoice project.</p>"},
     ],
     "remember": REM[6]},
]


def main():
    data = {"title": "Section 5 Notes: Making It Look Good",
            "summary": "Detailed notes for Excel Basic Section 5: bold, italic, font size and colour, fill colours and borders, alignment, wrap text, merge and centre, number formats, dates and readable tables, with diagrams, examples to try and practice tasks.",
            "concepts": CONCEPTS}
    (XC / "notes-5.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "notes-5.json", sum(len(c.get("practice", [])) for c in CONCEPTS), "practice tasks")


if __name__ == "__main__":
    main()
