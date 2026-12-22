"""Builds content/excel-igcse/section-8.json (Excel for IGCSE ICT, Section 8 Presenting and Printing, the last section). Run: python3 scripts/make_excel_igcse_section8.py
Diagrams: scripts/make_excel_igcse_diagrams.py. Notes: scripts/make_excel_igcse_notes8.py. Practice files: scripts/make_excel_igcse_practice.py.

All data and tasks are original: an Art Fair stall (lessons 1-6) and Island Ferry ticket sales (lesson 7, the final exam-style paper).
The engine (js/excel-course.js, part 4g) gained page setup, column widths and row heights, hide and unhide, a MOP$ format and Print Preview.
Key word cards and Remember lines were approved by Mark on 22 Dec 2026."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_igcse_section1 import balance, text  # noqa: E402
from make_excel_igcse_section2 import img, widen, XC  # noqa: E402
from make_excel_igcse_section5 import vals, quiz, fill, code  # noqa: E402
from make_excel_igcse_section6 import put  # noqa: E402

T = {
    "Wrap text": ("Shows long text on more lines inside one cell.", "A long heading in A1", None),
    "Merge and centre": ("Joins cells into one and centres the text.", "A title across A1:E1", None),
    "Hide": ("Stops a row or column showing, without deleting it.", "Hide column C", None),
    "Number format": ("Changes how a number looks, not its value.", "MOP$25.00", None),
    "Page orientation": ("Which way round the page is.", "Portrait or Landscape", None),
    "Fit to page": ("Shrinks the printout to a set number of pages.", "1 page wide", None),
    "Gridlines and headings": ("The cell lines, and the column letters and row numbers.", "A, B, C and 1, 2, 3", None),
    "Header and footer": ("Text at the top or bottom of every page.", "Your name and candidate number", None),
    "Print preview": ("Shows the pages before you print.", "Ctrl + P", None),
    "Show formulas": ("Shows the formulas instead of the answers.", "Ctrl + `", None),
    "Print area": ("The only cells set to print.", "A1:D12", None),
}


def term(word):
    say, eg, _ = T[word]
    return {"word": word, "say": say, "eg": eg}


REM = ["##### means the column is too narrow, so make it wider.",
       "Hidden rows and columns do not print, but formulas still use their values.",
       "Merge and centre keeps only the top-left value.",
       "Formatting changes how a number looks; ROUND changes the value.",
       "Use Landscape for a wide sheet.",
       "Put your name, centre number and candidate number in the header or footer.",
       "Show formulas, then widen the columns so every formula can be read in full.",
       "For a formulas printout, turn on gridlines and row and column headings if the question asks.",
       "Check Print preview before you print: nothing should be cut off.",
       "Read the question: it tells you the orientation and the number of pages."]


def rem(*which):
    return [REM[n - 1] for n in which]


def page_check(label, fail="Not yet: {got}.", **is_):
    return {"type": "page", "label": label, "fail": fail, "is": is_}


def layout(label, fail="Not yet: {got}.", **is_):
    return {"type": "layout", "label": label, "fail": fail, "is": is_}


def readable(area, label="Every entry can be read: no ##### and nothing cut off"):
    return {"type": "readable", "cell": area, "label": label, "fail": "Some cells are too narrow: {got}."}


def printed(mode, label, **is_):
    return {"type": "printed", "mode": mode, "label": label, "fail": "Check the printout: {got}.", "is": is_}


def fmt_check(cell, label, **is_):
    return {"type": "format", "cell": cell, "label": label, "fail": "{got}.", "is": is_}


def cf_check(cell, rule, value, style, label):
    return {"type": "cond_format", "cell": cell, "rule": rule, "value": value, "style": style, "label": label, "fail": "Check the rule: {got}."}


WIDTH_BOX = {"path": "Home > Cells > Format > Column Width or Row Height",
             "note": "You can also drag the line at the right of a column letter. Double-click that line to fit the widest entry."}
HIDE_BOX = {"path": "Right-click the column letter or row number > Hide", "note": "To show it again, select the columns (or rows) on both sides, right-click and choose <strong>Unhide</strong>."}
ALIGN_BOX = {"path": "Home > Alignment", "note": "<strong>Wrap Text</strong> and <strong>Merge &amp; Center</strong> are both here. Excel spells Center the American way."}
NUM_BOX = {"path": "Home > Number", "note": "For MOP, open the <strong>Number Format</strong> list, choose <strong>More Number Formats</strong>, then <strong>Currency</strong>, and pick the symbol."}
CF_BOX = {"path": "Home > Styles > Conditional Formatting > Highlight Cells Rules", "note": "Make the first rule, then select the same cells and make the second one."}
PAGE_BOX = {"path": "Page Layout > Page Setup, Scale to Fit and Sheet Options",
            "note": "For a header or footer, use <strong>Insert > Text > Header &amp; Footer</strong>. Under <strong>Sheet Options</strong>, tick <strong>Print</strong> for gridlines and headings."}
PRINT_BOX = {"path": "File > Print", "note": "Press <kbd>Ctrl</kbd> + <kbd>P</kbd> (Mac: <kbd>Command</kbd> + <kbd>P</kbd>). <kbd>Ctrl</kbd> + <kbd>`</kbd> shows formulas. Choose <strong>Print Selection</strong> under Settings to print only the selected cells."}
EXAM_WIDTH = {"exam": True, "title": "Exam tip: everything must be visible", "note": "A marker cannot give marks for text or formulas that are cut off."}
EXAM_FMT = {"exam": True, "title": "Exam tip: only the formats asked for", "note": "Use exactly the symbol and number of decimal places the question gives."}
EXAM_FOOT = {"exam": True, "title": "Exam tip: your details", "note": "A printout with no name and numbers may not be marked. Check where the question wants them."}
EXAM_PRINT = {"exam": True, "title": "Exam tip: two printouts", "note": "You are often asked to print the <strong>values</strong> and then the <strong>formulas</strong>. They may need different orientations."}

# The Art Fair stall (made up)
STALL = [("Item", "Price", "Sold", "Takings"), ("Postcards", "5", "40", "=B2*C2"), ("Bookmarks", "8", "25", "=B3*C3"), ("Badges", "10", "18", "=B4*C4"),
         ("Posters", "45", "6", "=B5*C5"), ("Canvas tote bags", "120", "11", "=B6*C6")]
MOP = {"nf": "currency", "sym": "MOP$"}
BOLD4 = ["A1", "B1", "C1", "D1"]


def stall(extra=None, cols=4, rows=6, fmt=None, **kw):
    sh = {"cells": put(STALL, "A", 1) | (extra or {}), "cols": cols, "rows": rows, "bold": list(BOLD4), "widths": {"A": 150, "B": 100, "C": 84, "D": 120}, "page": True, "open": [], "target": []}
    if fmt:
        sh["fmt"] = fmt
    return sh | kw


def money(cells):
    return {c: dict(MOP) for c in cells}


BD = [f"{c}{r}" for c in "BD" for r in range(2, 7)]


def titled(extra_fmt=None, head=("Item sold at the fair", "Price of one item", "Number sold", "Money taken"), **kw):
    """A title row above a short table, for wrap text and merge."""
    rows = [("Art Fair Stall",), head, ("Postcards", "5", "40", "200"), ("Badges", "10", "18", "180")]
    return {"cells": put(rows, "A", 1), "cols": 4, "rows": 4, "widths": {"A": 100, "B": 90, "C": 80, "D": 80}, "ribbon": True, "fmt": extra_fmt or {}, "open": [], "target": []} | kw


# A wide table for page setup: too wide for a portrait page
WIDE = [("Item", "Stall helper", "Price", "Number sold", "Takings", "Money left over")] + [(a, h, p, n, t, m) for a, h, p, n, t, m in [
    ("Postcards", "Ana", "5", "40", "200", "120"), ("Bookmarks", "Ben", "8", "25", "200", "140"), ("Badges", "Cal", "10", "18", "180", "90"), ("Posters", "Dev", "45", "6", "270", "110")]]


def wide(**kw):
    return {"cells": put(WIDE, "A", 1), "cols": 6, "rows": 5, "bold": ["A1", "B1", "C1", "D1", "E1", "F1"], "widths": {c: 130 for c in "ABCDE"} | {"F": 150}, "page": True, "open": [], "target": []} | kw


def report(extra=None, **kw):
    """The stall with a long IF formula in column E, for the formulas printout."""
    cells = {"E1": "Restock?"} | {f"E{r}": f'=IF(C{r}>=20,"Order more","Enough")' for r in range(2, 7)} | (extra or {})
    return stall(cells, cols=5, **({"bold": BOLD4 + ["E1"], "widths": {"A": 150, "B": 84, "C": 84, "D": 96, "E": 110}} | kw))


FERRY = [("Gull Island", "25", "120"), ("Coral Bay", "40", "45"), ("Pine Rock", "32", "80"), ("Lantern Cove", "55", "30"), ("Shell Point", "18", "150"), ("Heron Isle", "46", "64")]
FERRY_HEAD = ("Route", "Price", "Tickets", "Takings", "Status")


def ferry_cells(done):
    cells = {"A1": "Island Ferry Ticket Sales"} | put([FERRY_HEAD] + FERRY, "A", 3) | {"A10": "Total", "A11": "Average tickets", "A12": "Busy routes"}
    if done:
        for r in range(4, 10):
            cells[f"D{r}"] = f"=B{r}*C{r}"
            cells[f"E{r}"] = f'=IF(C{r}>=60,"Busy","Quiet")'
        cells |= {"C10": "=SUM(C4:C9)", "D10": "=SUM(D4:D9)", "C11": "=ROUND(AVERAGE(C4:C9),0)", "C12": '=COUNTIF(E4:E9,"Busy")'}
    return cells


FERRY_W = {"A": 140, "B": 100, "C": 100, "D": 120, "E": 90}
TARGETS1 = [f"{c}{r}" for c in "DE" for r in range(4, 10)] + ["C10", "D10", "C11", "C12"]


def ferry(done, **kw):
    return {"cells": ferry_cells(done), "cols": 5, "rows": 12, "widths": dict(FERRY_W), "bold": ["A1"], "page": True, "ribbon": True, "open": [], "target": []} | kw


def lessons():
    out = []

    # 1. Rows and columns
    out.append({"id": "rows-and-columns", "title": "Rows and Columns: Size, Hide, Unhide",
                "summary": "Fix ##### by changing the column width, make a row taller, and hide columns without deleting them.",
                "steps": [
                    {"type": "learn", "title": "Why #####?",
                     "html": "<p>A spreadsheet can be correct but hard to read. When a number is too long for its column, Excel shows <strong>#####</strong>.</p>"
                             "<p>The number is still there. Only the column is too narrow.</p>"
                             "<p>Try it:</p><ol><li>Type <strong>D2</strong> in the Name Box and press Enter.</li><li>Click <strong>Column Width</strong> and type <strong>16</strong>.</li></ol>"
                             "<p>You can also double-click the line at the right of the letter <strong>D</strong>.</p>",
                     "image": img("column-too-narrow", "Two columns of the same money values. The narrow column shows hash signs. The wider column shows MOP 1,320.00"),
                     "excel": WIDTH_BOX,
                     "sheet": stall(fmt=money(BD), widths={"A": 150, "B": 100, "C": 84, "D": 70}),
                     "after": "<p>The money shows as soon as the column is wide enough. The values never changed.</p>",
                     "cheat": [{"code": "#####", "say": "The column is too narrow"}, {"code": "Column Width", "say": "Type how wide the column is"}],
                     "remember": rem(1)},
                    quiz("A cell shows #####. What should you do?", ["Make the column wider", "Type the number again", "Delete the cell", "Change the formula to text"],
                         "##### is not a wrong answer. The column is just too narrow to show it.", title="Predict the result"),
                    {"type": "learn", "title": "Hide, do not delete",
                     "html": "<p>Sometimes a column should not be seen or printed. <strong>Hide</strong> it.</p><!--term-->"
                             "<p>Try it: click a cell in column <strong>C</strong> and click <strong>Hide Column</strong>. Look at D2: it still works. Then click <strong>Unhide All</strong>.</p>",
                     "terms": [term("Hide")],
                     "excel": HIDE_BOX,
                     "sheet": stall(),
                     "after": "<p>The column letters jump from B to D, so you can tell a column is hidden. Takings still uses the hidden numbers.</p>",
                     "cheat": [{"code": "Hide Column", "say": "Not shown, not printed, still used"}],
                     "remember": rem(2)},
                    fill("Complete the sentences.", ["##### means the column is too [[narrow]].", "A hidden column is not [[deleted]].", "Formulas still [[use]] values in hidden cells."], ["printed", "short"],
                         "Hiding only changes what you see and print."),
                    code("Your turn: make it readable",
                         "<p>Two columns are too narrow.</p><ol><li>Make column <strong>A</strong> wide enough for the longest item.</li><li>Make column <strong>D</strong> wide enough for the money.</li><li>Make row <strong>1</strong> <strong>30</strong> high.</li></ol>",
                         stall(fmt=money(BD), widths={"A": 84, "B": 100, "C": 84, "D": 70}),
                         "Select a cell in the column, then Column Width. Try 18 for A and 15 for D. For the row, select A1 and use Row Height.",
                         [readable("A1:D6"), layout("Row 1 is at least 30 high", min_height={"1": 30})],
                         ["Column A width 18", "Column D width 15", "Row 1 height 30"], excel=EXAM_WIDTH),
                    code("Your turn: hide the helper columns",
                         "<p>The poster for the stall should show only <strong>Item</strong> and <strong>Takings</strong>. Hide columns <strong>B</strong> and <strong>C</strong>.</p>",
                         stall(), "Type B1:C1 in the Name Box and press Enter. Then click Hide Column.",
                         [layout("Columns B and C are hidden", hidden_cols=["B", "C"]), layout("Columns A and D still show", shown_cols=["A", "D"])], ["Hide column B", "Hide column C"]),
                    code("Find the mistake: a missing row",
                         "<p>The <strong>Badges</strong> row has vanished, but its money is still needed on the printout. Show it again.</p>",
                         stall(setup={"hr": [4]}), "Look at the row numbers: 3 is followed by 5. Click Unhide All.",
                         [layout("Row 4 is showing", shown_rows=[4])], ["Unhide row 4"]),
                ]})

    # 2. Wrap, merge, fonts and fill
    title_fmt = {"A1": {"b": True, "sz": 16}}
    out.append({"id": "wrap-merge-and-fill", "title": "Wrap Text, Merge and Centre, Fonts and Fill",
                "summary": "Put a title across the table, wrap long headings, and use fonts and fill colour to make it clear.",
                "steps": [
                    {"type": "learn", "title": "A title across the table",
                     "html": "<p>A title looks best over the whole table. <strong>Merge and centre</strong> does this.</p><!--term-->"
                             "<p>Try it: type <strong>A1:D1</strong> in the Name Box, press Enter, then click <strong>Merge &amp; Centre</strong>. Make it bold and size 16.</p>",
                     "terms": [term("Merge and centre")],
                     "excel": ALIGN_BOX,
                     "sheet": titled(),
                     "after": "<p>A1 to D1 are now one cell. Its name is still A1.</p>",
                     "cheat": [{"code": "Merge & Centre", "say": "One wide cell with centred text"}],
                     "remember": rem(3)},
                    {"type": "learn", "title": "Long headings",
                     "html": "<p><strong>Wrap text</strong> puts long text on more lines, so the column can stay narrow.</p><!--term-->"
                             "<p>Try it: select <strong>A2:D2</strong> and click <strong>Wrap text</strong>. Then give the headings a <strong>Light blue</strong> fill.</p>",
                     "terms": [term("Wrap text")],
                     "sheet": titled(title_fmt),
                     "after": "<p>The row grows taller so every word fits.</p>",
                     "cheat": [{"code": "Wrap text", "say": "More lines in one cell"}]},
                    quiz("A1 holds Art and B1 holds Fair. You merge and centre A1:B1. What does the merged cell show?", ["Art", "Fair", "Art Fair", "Nothing"],
                         "Only the top-left value is kept. Type the whole title in A1 first.", title="Predict the result"),
                    fill("Complete the sentences.", ["[[Wrap]] text puts long text on more lines.", "[[Merge]] and centre joins cells into one.", "[[Fill]] colour paints the back of a cell."], ["Hide", "Font"],
                         "Font colour changes the letters. Fill colour changes the background."),
                    code("Your turn: finish the headings",
                         "<ol><li>Merge and centre <strong>A1:D1</strong>.</li><li>Make the title <strong>bold</strong>, size <strong>16</strong>.</li><li>Turn on <strong>Wrap text</strong> for <strong>A2:D2</strong>.</li><li>Make <strong>A2:D2</strong> bold with a <strong>Light blue</strong> fill.</li></ol>",
                         titled(target=["A1"]), "Select the cells first, then click the button.",
                         [fmt_check("A1:D1", "A1:D1 is merged and centred", merge=True), fmt_check("A1", "The title is bold, size 16", bold=True, size=16),
                          fmt_check("A2:D2", "The headings wrap, are bold and have a light blue fill", wrap=True, bold=True, fill="Light blue")],
                         ["Format A1:D1: Merge and centre", "Format A1: Bold, Size 16", "Format A2:D2: Wrap text, Bold, Fill colour Light blue"]),
                    code("Find the mistake: a lopsided title",
                         "<p>The title should be centred over the <strong>whole</strong> table, but it only covers two columns. Fix it.</p>",
                         titled({"A1": {"mg": "A1:B1", "al": "center", "b": True}}), "Select A1:D1 and click Merge & Centre.",
                         [fmt_check("A1:D1", "The title is merged across A1:D1", merge=True)], ["Format A1:D1: Merge and centre"]),
                ]})

    # 3. Number formats
    PC = [("Item", "Price", "Takings", "Share"), ("Postcards", "5", "200", "=C2/C4"), ("Posters", "45", "270", "=C3/C4"), ("Total", "", "=SUM(C2:C3)", "")]

    def pc(extra=None, fmt=None, **kw):
        return {"cells": put(PC, "A", 1) | (extra or {}), "cols": 4, "rows": 4, "bold": list(BOLD4), "widths": {"A": 110, "B": 120, "C": 120, "D": 100}, "ribbon": True, "page": True,
                "fmt": fmt or {}, "open": [], "target": []} | kw

    two = {"decimals": 2, "number": "currency", "symbol": "MOP$"}
    out.append({"id": "currency-percent-decimals", "title": "Currency (MOP), Percentages and Decimal Places",
                "summary": "Show money in MOP, show shares as percentages and choose the number of decimal places.",
                "steps": [
                    {"type": "learn", "title": "Same number, new look",
                     "html": "<p>A <strong>number format</strong> changes how a number looks. The value stays the same.</p><!--term-->"
                             "<p>Try it: select <strong>B2:C4</strong>. In the number format list, choose <strong>Currency (MOP$)</strong>.</p>",
                     "terms": [term("Number format")],
                     "excel": NUM_BOX,
                     "sheet": pc(),
                     "after": "<p>Click B2. The formula bar still shows 5.</p>",
                     "cheat": [{"code": "Currency (MOP$)", "say": "Money with the MOP$ symbol"}]},
                    {"type": "learn", "title": "Percentages and places",
                     "html": "<p>D2 works out a share, such as 0.425531... The <strong>%</strong> button shows it as a percentage.</p>"
                             "<p>Try it: select <strong>D2:D3</strong>, click <strong>%</strong>, then <strong>Increase Decimal</strong> once.</p>",
                     "sheet": pc(),
                     "after": "<p>Do not multiply by 100 yourself. The Percentage format does it for you.</p>",
                     "cheat": [{"code": "% then .0+", "say": "Percentage with one decimal place"}],
                     "remember": rem(4)},
                    quiz("A1 holds 2.46 and is formatted to 0 decimal places. What does =A1*10 show with 1 decimal place?", ["24.6", "20.0", "25.0", "2.5"],
                         "A1 only looks like 2. Its value is still 2.46, so the answer is 24.6.", title="Predict the result"),
                    fill("Complete the sentences.", ["A format changes how a number [[looks]].", "0.25 shown as a percentage is [[25%]].", "To change the value itself, use [[ROUND]]."], ["0.25%", "INT"],
                         "Formatting never changes what is stored in the cell."),
                    code("Your turn: money and shares",
                         "<ol><li>Show <strong>B2:C4</strong> as <strong>MOP$</strong> with <strong>2</strong> decimal places.</li><li>Show <strong>D2:D3</strong> as a <strong>percentage</strong> with <strong>1</strong> decimal place.</li></ol>",
                         pc(), "Choose Currency (MOP$) from the list. For D2:D3 click %, then Increase Decimal.",
                         [fmt_check("B2:C4", "B2:C4 are MOP$ with 2 decimal places", number="currency", symbol="MOP$"), fmt_check("D2:D3", "D2:D3 are percentages with 1 decimal place", number="percent", decimals=1), readable("A1:D4")],
                         ["Format B2:C4: Currency MOP$", "Format D2:D3: Percentage, 1 decimal place"], excel=EXAM_FMT),
                    code("Find the mistake: 2000%",
                         "<p>B2 should show a discount of <strong>20%</strong>, but it shows 2000%. Fix the value in <strong>B2</strong>.</p>",
                         {"cells": {"A1": "Item", "B1": "Discount", "A2": "Posters", "B2": "20"}, "cols": 2, "rows": 2, "bold": ["A1", "B1"], "widths": {"B": 110}, "fmt": {"B2": {"nf": "percent"}}, "ribbon": True, "open": ["B2"], "target": ["B2"]},
                         "20 as a percentage means 20 times 100. Type 20% or 0.2.",
                         [{"type": "value", "cell": "B2", "is": 0.2, "label": "B2 holds 20%", "fail": "B2 should be 20%. Its value is {got}."}], ["B2: 0.2"]),
                ]})

    # 4. Two rules
    def stock(cf=None, **kw):
        return {"cells": put([("Item", "Left"), ("Postcards", "6"), ("Bookmarks", "10"), ("Badges", "34"), ("Posters", "3"), ("Tote bags", "30")], "A", 1), "cols": 2, "rows": 6,
                "bold": ["A1", "B1"], "widths": {"A": 120}, "cond": True, "cf": cf or [], "open": [], "target": []} | kw

    low = {"range": "B2:B6", "op": "lt", "v": 10, "style": "red"}
    high = {"range": "B2:B6", "op": "gt", "v": 30, "style": "green"}
    out.append({"id": "two-conditional-formatting-rules", "title": "Two Conditional Formatting Rules",
                "summary": "Use two rules on the same cells so low and high values stand out in different colours.",
                "steps": [
                    {"type": "learn", "title": "Low in red, high in green",
                     "html": "<p><strong>Conditional formatting</strong> colours a cell only when it passes a test. The same cells can have two rules.</p>"
                             "<p>Try it: select <strong>B2:B6</strong>. Make a <strong>Less Than 10</strong> rule in red. Then make a <strong>Greater Than 30</strong> rule in green.</p>",
                     "image": img("two-colour-rules", "A column of stock numbers. 6 and 3 are red because they are less than 10. 34 is green because it is more than 30. 10 and 30 have no colour"),
                     "excel": CF_BOX,
                     "sheet": stock(),
                     "after": "<p>6 and 3 turn red. 34 turns green. 10 and 30 stay plain.</p>",
                     "cheat": [{"code": "Less Than 10 (red)", "say": "10 itself is not coloured"}]},
                    quiz("The rules are less than 10 (red) and greater than 30 (green). What colour is a cell that holds 30?", ["No colour", "Red", "Green", "Both colours"],
                         "30 is not greater than 30 and not less than 10.", title="Predict the result"),
                    fill("Pick the rule for each job.", ["Marks under 40 in red: [[Less Than]] 40", "Sales over 500 in green: [[Greater Than]] 500", "Only the word Sold: [[Equal To]] Sold"], ["Between", "Sort"],
                         "Read whether the number itself should be coloured."),
                    code("Your turn: flag the stock",
                         "<p>For <strong>B2:B6</strong>:</p><ol><li>Values <strong>less than 10</strong> in <strong>red</strong>.</li><li>Values <strong>greater than 30</strong> in <strong>green</strong>.</li></ol>",
                         stock(), "Select B2:B6 before each rule.",
                         [cf_check("B2:B6", "lt", 10, "red", "Less than 10 is red"), cf_check("B2:B6", "gt", 30, "green", "Greater than 30 is green")],
                         ["Highlight B2:B6: less than 10 (red)", "Highlight B2:B6: greater than 30 (green)"]),
                    code("Find the mistake: the colours are wrong",
                         "<p>Low stock should be red. Someone made a <strong>greater than 10</strong> rule instead of <strong>less than 10</strong>.</p><p>Clear the rules and make both rules again.</p>",
                         stock([{"range": "B2:B6", "op": "gt", "v": 10, "style": "red"}]), "Use Clear Rules, then add Less Than 10 (red) and Greater Than 30 (green).",
                         [cf_check("B2:B6", "lt", 10, "red", "Less than 10 is red"), cf_check("B2:B6", "gt", 30, "green", "Greater than 30 is green")],
                         ["Clear rules B2:B6", "Highlight B2:B6: less than 10 (red)", "Highlight B2:B6: greater than 30 (green)"]),
                ]})

    # 5. Page setup
    foot = "Mia Chan, MO123, 4021"
    out.append({"id": "page-setup", "title": "Page Setup: Orientation, Fit, Gridlines and Footer",
                "summary": "Choose portrait or landscape, fit the sheet to a page, print gridlines and headings, and add your details.",
                "steps": [
                    {"type": "learn", "title": "Which way round?",
                     "html": "<p><strong>Page orientation</strong> is portrait (tall) or landscape (wide).</p><!--term-->"
                             "<p>Try it: click <strong>Print Preview</strong> and count the pages. Close it, choose <strong>Landscape</strong>, then preview again.</p>",
                     "terms": [term("Page orientation")],
                     "image": img("portrait-and-landscape", "A wide table on a portrait page is split over two pages. On a landscape page it fits on one"),
                     "excel": PAGE_BOX,
                     "sheet": wide(),
                     "after": "<p>Portrait needs two pages. Landscape needs only one.</p>",
                     "cheat": [{"code": "Orientation: Landscape", "say": "The wide way, for wide sheets"}],
                     "remember": rem(5)},
                    {"type": "learn", "title": "Fit to a set number of pages",
                     "html": "<p><strong>Fit to page</strong> shrinks the printout.</p><!--term-->"
                             "<p>Try it: keep Portrait, set Width to <strong>1 page</strong>, and preview.</p>",
                     "terms": [term("Fit to page")],
                     "sheet": wide(),
                     "after": "<p>Everything is on one page, but the text is smaller.</p>",
                     "cheat": [{"code": "Width: 1 page", "say": "All the columns on one page"}]},
                    {"type": "learn", "title": "Lines, letters and your details",
                     "html": "<p>Excel does not print <strong>gridlines and headings</strong> unless you ask.</p><!--term--><p>A <strong>header or footer</strong> prints on every page.</p><!--term-->"
                             "<p>Try it: turn on <strong>Print Gridlines</strong> and <strong>Print Headings</strong>. Click <strong>Header &amp; Footer</strong>, type your name in the footer, then preview.</p>",
                     "terms": [term("Gridlines and headings"), term("Header and footer")],
                     "image": img("header-and-footer", "A page with a title in the header at the top, a table with gridlines and headings in the middle, and a name and candidate number in the footer at the bottom"),
                     "sheet": wide(setup={"o": "landscape"}),
                     "after": "<p>The footer sits at the bottom of the page, outside the table.</p>",
                     "cheat": [{"code": "Header & Footer", "say": "Text on every page"}],
                     "remember": rem(6, 8)},
                    quiz("A sheet is set to Width: 1 page and Height: Automatic. It has many rows. What happens?", ["The columns fit and the rows can run onto more pages", "Everything is forced onto one page", "Only the first page prints", "The columns are deleted"],
                         "Only the width is limited. The height can use as many pages as it needs.", title="Predict the result"),
                    fill("Complete the sentences.", ["A wide table suits [[Landscape]] orientation.", "Text at the bottom of every page is the [[footer]].", "Column letters and row numbers are the [[headings]]."], ["Portrait", "header"],
                         "The header is at the top and the footer is at the bottom."),
                    code("Your turn: set up the page",
                         f"<p>Set this sheet up for printing:</p><ol><li>Landscape.</li><li>Width: 1 page.</li><li>Footer: <strong>{foot}</strong></li></ol>",
                         wide(), "Use Orientation, Width (Scale to Fit) and Header & Footer.",
                         [page_check("The page is landscape and 1 page wide", orientation="landscape", pages_wide=1), page_check("The footer has the name and both numbers", footer_has=["Mia Chan", "MO123", "4021"])],
                         ["Page orientation: Landscape", "Page fit: 1 page wide", f"Page footer: {foot}"], excel=EXAM_FOOT),
                    code("Find the mistake: the printout has no grid",
                         "<p>The question asks for <strong>gridlines</strong> and <strong>row and column headings</strong>. Both are off. Turn them on.</p>",
                         wide(setup={"o": "landscape"}), "Click Print Gridlines and Print Headings.",
                         [page_check("Gridlines and headings will print", gridlines=True, headings=True)], ["Page gridlines: on", "Page headings: on"]),
                ]})

    # 6. Preview and print
    out.append({"id": "print-preview-and-printing", "title": "Print Preview: Values, Formulas and a Selection",
                "summary": "Check the preview, print the answers and then the formulas, and print only part of a sheet.",
                "steps": [
                    {"type": "learn", "title": "Look before you print",
                     "html": "<p><strong>Print preview</strong> shows the pages before any paper is used.</p><!--term-->"
                             "<p>Try it: click <strong>Print Preview</strong>, check nothing is cut off, then click <strong>Print</strong>. This is a practice print.</p>",
                     "terms": [term("Print preview")],
                     "excel": PRINT_BOX,
                     "sheet": report(),
                     "after": "<p>Nothing is sent to a real printer. The page records what you printed.</p>",
                     "cheat": [{"code": "Ctrl + P", "say": "Print preview"}],
                     "remember": rem(9)},
                    {"type": "learn", "title": "Print the formulas",
                     "html": "<p><strong>Show formulas</strong> puts the formulas in the cells and makes the columns wider.</p><!--term-->"
                             "<p>Try it: click <strong>Show formulas</strong> and preview. If column E is cut off, widen it, then preview again.</p>",
                     "terms": [term("Show formulas")],
                     "image": img("values-and-formulas", "The same small table printed twice. The first printout shows the answers. The second shows the formulas in wider columns"),
                     "sheet": report(),
                     "after": "<p>A long formula needs more room than its answer.</p>",
                     "cheat": [{"code": "Ctrl + `", "say": "Show or hide formulas"}],
                     "remember": rem(7)},
                    {"type": "learn", "title": "Print only part",
                     "html": "<p>A <strong>print area</strong> sets the only cells that print. <strong>Print Selection</strong> does it once.</p><!--term-->"
                             "<p>Try it: type <strong>A1:B6</strong> in the Name Box and press Enter. Open Print Preview and choose <strong>Print Selection</strong>.</p>",
                     "terms": [term("Print area")],
                     "sheet": report(),
                     "after": "<p>Set Print Area keeps the choice. Clear Print Area prints the whole sheet again.</p>",
                     "cheat": [{"code": "Set Print Area", "say": "Always print just these cells"}]},
                    quiz("Column C is hidden. You print the sheet. What is on the paper?", ["Every column except C", "Every column, C too", "Only column C", "A blank page"],
                         "Hidden columns are left out of the printout.", title="Predict the result"),
                    fill("Complete the sentences.", ["Press Ctrl + [[P]] for print preview.", "Show [[formulas]] before you print the formulas.", "A print [[area]] sets the only cells that print."], ["S", "gridlines"],
                         "Ctrl + S saves. Ctrl + P previews and prints."),
                    code("Your turn: two printouts",
                         "<ol><li>Print the <strong>values</strong>.</li><li>Click <strong>Show formulas</strong>.</li><li>Choose <strong>Landscape</strong> and Width: <strong>1 page</strong>.</li><li>Widen column <strong>E</strong> so the formula is complete.</li><li>Print the <strong>formulas</strong> on <strong>one</strong> page.</li></ol>",
                         report(), "Column E needs a width of about 20. Check the preview says Everything fits.",
                         [printed("values", "The values are printed with nothing cut off", readable=True), printed("formulas", "The formulas are printed on 1 page, complete", pages=1, readable=True)],
                         ["Print values", "Page orientation: Landscape", "Page fit: 1 page wide", "Column E width 20", "Print formulas"], excel=EXAM_PRINT),
                    code("Your turn: print a selection",
                         "<p>Print only <strong>A1:B6</strong>, the items and their prices.</p>",
                         report(), "Select A1:B6 first. Then in Print Preview choose Print Selection and click Print.",
                         [printed("selection", "A1:B6 was printed on its own", area="A1:B6")], ["Print selection A1:B6"]),
                    code("Find the mistake: the wrong print area",
                         "<p>The whole table <strong>A1:E6</strong> should print, but a print area is still set to A1:B6. Fix it.</p>",
                         report(setup={"area": "A1:B6"}), "Click Clear Print Area.",
                         [page_check("No print area is set", area="")], ["Page area: none"]),
                ]})

    # 7. Quiz, final paper and certificate
    fpart1 = [*vals("D", [3000, 1800, 2560, 1650, 2700, 2944], 4),
              {"type": "value", "cell": "E5", "is": "Quiet", "formula": True, "label": "Status shows Busy for 60 tickets or more, otherwise Quiet", "fail": "E5 should show Quiet. It shows {got}."},
              {"type": "value", "cell": "E9", "is": "Busy", "formula": True, "label": "E9 shows Busy", "fail": "E9 should show Busy. It shows {got}."},
              {"type": "value", "cell": "C10", "is": 489, "formula": True, "label": "C10 totals the tickets", "fail": "C10 should show 489. It shows {got}."},
              {"type": "value", "cell": "D10", "is": 14654, "formula": True, "label": "D10 totals the takings", "fail": "D10 should show 14654. It shows {got}."},
              {"type": "value", "cell": "C11", "is": 82, "formula": True, "label": "C11 is the average, rounded to a whole number", "fail": "C11 should show 82. It shows {got}."},
              {"type": "uses_function", "cell": "C11", "name": "ROUND", "label": "C11 uses ROUND", "fail": "Use ROUND around AVERAGE."},
              {"type": "value", "cell": "C12", "is": 4, "formula": True, "label": "C12 counts the Busy routes", "fail": "C12 should show 4. It shows {got}."}]
    sol1 = [f"D{r}: =B{r}*C{r}" for r in range(4, 10)] + [f'E{r}: =IF(C{r}>=60,"Busy","Quiet")' for r in range(4, 10)] + ["C10: =SUM(C4:C9)", "D10: =SUM(D4:D9)", "C11: =ROUND(AVERAGE(C4:C9),0)", 'C12: =COUNTIF(E4:E9,"Busy")']
    ffoot = "Mia Chan, MO123, 4021"
    out.append({"id": "section-8-quiz-and-final-paper", "title": "Final Quiz, Exam-style Paper and Certificate",
                "summary": "Check what you learned, complete the Island Ferry paper in two parts, try it in Excel and print your certificate.",
                "certificate": True,
                "certificate_text": "and completed Excel for IGCSE ICT: models, functions, lookups, filtering, validation and printing.",
                "steps": [
                    {"type": "learn", "title": "Section 8 in a nutshell",
                     "html": "<ul><li><strong>#####</strong> means a column is too narrow. <strong>Hide</strong> keeps data but does not show or print it.</li>"
                             "<li><strong>Merge and centre</strong> makes a title. <strong>Wrap text</strong> fits long headings.</li>"
                             "<li>Number formats change the look, not the value.</li>"
                             "<li>Set the <strong>orientation</strong>, <strong>Scale to Fit</strong> and <strong>footer</strong>, then check the <strong>preview</strong>.</li></ul>"
                             "<p>The final paper uses skills from the whole course.</p>",
                     "remember": rem(10)},
                    quiz("A printout must be on one page wide. Which setting do you use?", ["Scale to Fit: Width 1 page", "Wrap text", "Set Print Area", "Freeze Panes"], "Scale to Fit shrinks the sheet until the columns fit."),
                    quiz("Which of these changes the value of a cell?", ["=ROUND(A1,0)", "Decrease Decimal", "Currency format", "Bold"], "Only a formula such as ROUND makes a new value. Formats change the look."),
                    quiz("A column is hidden. A formula uses its cells. What happens?", ["The formula still works", "The formula shows #REF!", "The formula shows 0", "The column is deleted"], "Hidden cells are still part of the sheet."),
                    quiz("What should you check before printing formulas?", ["Every formula can be read in full", "Every column is hidden", "The sheet is saved as CSV", "The text is red"], "A formula that is cut off cannot be marked."),
                    fill("Complete the sentences.", ["Put your name and numbers in the header or [[footer]].", "A title across columns uses [[Merge]] and centre."], ["Wrap", "gridline"], "These details and the title are common exam instructions."),
                    code("Final paper, part 1: the formulas",
                         "<p><strong>Island Ferry ticket sales.</strong> Complete the model.</p><ol><li><strong>D4:D9</strong>: takings = price × tickets.</li>"
                         "<li><strong>E4:E9</strong>: show <strong>Busy</strong> if tickets are 60 or more, otherwise <strong>Quiet</strong>.</li>"
                         "<li><strong>C10</strong> and <strong>D10</strong>: totals.</li><li><strong>C11</strong>: average tickets, rounded to a whole number.</li>"
                         "<li><strong>C12</strong>: count the Busy routes.</li></ol>",
                         ferry(False, target=TARGETS1, fill=True), "Write D4 and E4 first, then Fill down. You need SUM, ROUND, AVERAGE, IF and COUNTIF.",
                         fpart1, sol1),
                    code("Final paper, part 2: present and print",
                         "<ol><li>Merge and centre <strong>A1:E1</strong> and make it size <strong>16</strong>.</li><li>Make <strong>A3:E3</strong> bold.</li>"
                         "<li>Show <strong>B4:B9</strong> and <strong>D4:D10</strong> as <strong>MOP$</strong> with 2 decimal places.</li>"
                         f"<li>Footer: <strong>{ffoot}</strong></li><li>Landscape, 1 page wide.</li><li>Print the <strong>values</strong>.</li>"
                         "<li>Turn on gridlines and headings, show formulas, widen any column that cuts a formula, and print the <strong>formulas</strong> on 1 page.</li></ol>",
                         ferry(True, target=["A1"]), "Do the formats first, then the page setup, then print twice. For the formulas, columns C and E need more width: select a cell below the title, such as C4. The merged title would resize all five columns.",
                         [fmt_check("A1:E1", "The title is merged and centred", merge=True), fmt_check("A1", "The title is size 16", size=16), fmt_check("A3:E3", "The headings are bold", bold=True),
                          fmt_check("B4:B9", "The prices are in MOP$", number="currency", symbol="MOP$"), fmt_check("D4:D10", "The takings are in MOP$", number="currency", symbol="MOP$"),
                          page_check("The footer has the name and numbers", footer_has=["Mia Chan", "MO123", "4021"]),
                          printed("values", "Values printed: landscape, 1 page, nothing cut off", orientation="landscape", pages=1, readable=True),
                          printed("formulas", "Formulas printed: gridlines, headings, 1 page, nothing cut off", pages=1, gridlines=True, headings=True, readable=True)],
                         ["Format A1:E1: Merge and centre", "Format A1: Size 16", "Format A3:E3: Bold", "Format B4:B9: Currency MOP$", "Format D4:D10: Currency MOP$", f"Page footer: {ffoot}",
                          "Page orientation: Landscape", "Page fit: 1 page wide", "Print values", "Page gridlines: on", "Page headings: on", "Column C width 17", "Column E width 13", "Print formulas"], excel=EXAM_PRINT),
                    {"type": "learn", "title": "Try it in Excel",
                     "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li>"
                             "<li>Do the whole paper again in Excel, then check it in <strong>Print Preview</strong>.</li>"
                             "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
                ]})
    return out


def main():
    data = {"lessons": lessons()}
    widen(data["lessons"])
    balance(data["lessons"])
    (XC / "section-8.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", XC / "section-8.json", sum(len(les["steps"]) for les in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
