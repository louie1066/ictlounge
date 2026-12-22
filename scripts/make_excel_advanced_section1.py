"""Builds content/excel-advanced/section-1.json (Excel Advanced, Section 1 Bigger Workbooks). Run: python3 scripts/make_excel_advanced_section1.py
Diagrams: scripts/make_excel_advanced_diagrams.py. Notes: scripts/make_excel_advanced_notes1.py. Practice files: scripts/make_excel_advanced_practice.py.
Test the tasks with: node scripts/test_excel_tasks.js excel-advanced

Syllabus: Cambridge International AS & A Level IT (9626), section 8. All data and tasks are original.
The key word cards (T) and Remember sentences (REM) are as Mark approved them on 22 Dec 2026: do not reword them.
Sheet options, solution lines and checks: see the top of js/excel-advanced.js.
Checked on Microsoft support pages (22 Dec 2026): Freeze Panes keeps the rows above and the columns left of the selected cell; every cell starts Locked, and the lock works
only when the sheet is protected; worksheet protection is not a security feature; Protect Workbook stops sheets being added, moved, deleted, hidden and renamed; File > Info >
Protect Workbook > Encrypt with Password; Excel cannot recover a lost password; comments have replies and notes do not; a name has workbook scope unless Scope is changed;
quotes round a sheet name with a space; [Book.xlsx]Sheet!A1 for another open workbook."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_section1 import chk, fix  # noqa: E402
from make_excel_section2 import val  # noqa: E402

XC = Path(__file__).resolve().parent.parent / "content" / "excel-advanced"


def img(name, alt, w=640, h=480):
    return {"src": f"excel-advanced/{name}.svg", "alt": alt, "width": w, "height": h}


# ---------- Checks ----------
def two(c):
    """The same check on the second sheet, which is Prices in the exam task."""
    return c | {"on": 2, "label": f"Prices sheet: {c['label']}"}


def uses(cell, *refs):
    names = " and ".join(refs)
    return chk("uses_ref", cell, f"{cell} uses {names}", f"{cell} should use {names}. It has {{got}}.", refs=list(refs))


def on_sheet(cell, sheet):
    return chk("uses_sheet", cell, f"{cell} uses a cell on the {sheet} sheet", f"{cell} should use a cell on the {sheet} sheet, such as {sheet}!B2. It has {{got}}.", sheet=sheet)


def grid(cells, rows, label=None):
    return fix(chk("values", cells, label or f"Every cell in {cells} holds a formula with the right answer", "{got}.", is_=rows, formula=True))


def frozen(at, label):
    return chk("frozen", "A1", label, f"{label.replace(' stay', ' should stay')}. {{got}}.", at=at)


def note(cell, kind, **kw):
    return chk("note", cell, f"{cell} has a {kind}" + (" with a reply" if kw.get("replies") else ""), "{got}.", **kw) | {"kind": kind}


def unlocked(cells, words):
    return chk("unlocked", cells, f"Only {words} can be changed", "{got}.")


def protected(what="sheet"):
    return chk(f"{what}_protected", "A1", f"The {what} is protected", "{got}.")


def named(name, refers):
    return chk("named_range", "A1", f"{name} names {refers.replace('!', ', cell ')}", f"{name} should refer to {refers}. {{got}}.", name=name, refers=refers)


def uses_name(cell, name):
    return chk("uses_name", cell, f"{cell} uses the name {name}", f"{cell} should use the name {name}. It shows {{got}}.", name=name)


# ---------- Key word cards and Remember sentences, as approved (22 Dec 2026) ----------
T = {
    "Mixed reference": ("A reference with one $ sign. It locks the column or the row, but not both.", "$A3 or B$2", "$"),
    "Locked column": ("The $ is before the letter. The column stays the same when you copy the formula.", "$A3", "$A"),
    "Locked row": ("The $ is before the number. The row stays the same when you copy the formula.", "B$2", "$2"),
    "Sheet reference": ("The sheet name and a ! before the cell, to use a cell on another sheet.", "=Prices!B2", "Prices!"),
    "Workbook name": ("A named cell or range that works on every sheet in the workbook.", "=B2*Tax_rate", "Tax_rate"),
    "External reference": ("A reference to a cell in a different workbook.", "=[Costs.xlsx]May!B2", "[Costs.xlsx]"),
    "Freeze Panes": ("Keeps chosen rows and columns on the screen while you scroll.", "View > Freeze Panes", None),
    "Unfreeze Panes": ("Lets all the rows and columns scroll again.", "View > Freeze Panes > Unfreeze Panes", None),
    "Comment": ("A message attached to a cell. Other people can reply to it.", "\u201cIs this price correct?\u201d", None),
    "Note": ("A short reminder attached to a cell. It has no reply box.", "\u201cPrices include tax\u201d", None),
    "Locked cell": ("A cell that cannot be changed once the sheet is protected.", "Format Cells > Protection", None),
    "Unlocked cell": ("A cell people can still change on a protected sheet.", "An input cell", None),
    "Protect Sheet": ("Turns on the locks for one sheet.", "Review > Protect Sheet", None),
    "Protect Workbook": ("Stops people adding, deleting, moving or renaming sheets.", "Review > Protect Workbook", None),
    "Password to open": ("A password needed before the file will open.", "File > Info", None),
    "Audience": ("The people who will use the spreadsheet.", "Shop staff, scientists, young children", None),
    "Input message": ("A hint that appears when someone selects a cell.", "\u201cType a number from 1 to 10\u201d", None),
}


def term(word):
    say, eg, mark = T[word]
    return {"word": word, "say": say, "eg": eg} | ({"mark": mark} if mark else {})


REM = [None,
       "The $ locks the part that comes straight after it.",
       "$A3 locks the column. B$2 locks the row.",
       "One mixed formula can fill a whole grid: =$A3*B$2.",
       "Write the sheet name, then !, then the cell: =Prices!B2.",
       "If the sheet name has a space, put it in single quotes: ='Price list'!B2.",
       "A workbook name works on every sheet, so you do not need the sheet name.",
       "Click the cell below the rows and to the right of the columns you want to keep on screen.",
       "To freeze row 1 and column A, click B2 first.",
       "Freezing changes what you see on screen, not the data or the printout.",
       "Use a comment to discuss a cell. Use a note to explain it.",
       "A comment or note does not change the value in the cell.",
       "Every cell starts locked, but the lock does nothing until you protect the sheet.",
       "Unlock the input cells first, then protect the sheet.",
       "Sheet protection stops mistakes. It does not keep data secret.",
       "Protect Sheet guards the cells. Protect Workbook guards the sheet tabs.",
       "Only a password to open stops other people reading the file.",
       "Keep passwords safe: Excel cannot tell you a lost one.",
       "Ask who will use the sheet and what they need to do.",
       "Keep inputs, calculations and results in separate, labelled areas.",
       "Use an input message to help before typing, and an error alert to stop wrong data.",
       "Protect the formulas and leave only the input cells open."]


def rem(*n):
    return [REM[k] for k in n]


# ---------- "In Excel" and "Exam tip" boxes ----------
F4_BOX = {"win": "F4", "mac": "Command + T",
          "note": "While you type a formula, put the cursor beside a reference and press the key. Each press moves on: <strong>B2</strong>, <strong>$B$2</strong>, <strong>B$2</strong>, <strong>$B2</strong>, then back to <strong>B2</strong>. "
                  "On some laptops you hold <kbd>Fn</kbd> as well. On this page you can also use the <strong>$ (F4)</strong> button above the sheet."}
SHEET_BOX = {"mouse": "type <strong>=</strong>, click the other sheet\u2019s tab, click the cell, then press Enter.",
             "note": "Excel writes the sheet name for you, with single quotes if they are needed."}
NAME_BOX = {"path": "Formulas > Defined Names > Define Name",
            "note": "The <strong>Scope</strong> list says where the name works. It starts as <strong>Workbook</strong>, which means every sheet. Leave it like that unless you are told to change it."}
FREEZE_BOX = {"path": "View > Freeze Panes > Freeze Panes",
              "note": "The same menu has <strong>Freeze Top Row</strong> and <strong>Freeze First Column</strong>. When something is frozen, the first choice changes to <strong>Unfreeze Panes</strong>."}
COMMENT_BOX = {"path": "Review > New Comment", "win": "Ctrl + Shift + F2",
               "note": "You can also right-click the cell and choose <strong>New Comment</strong>. Your name is shown on the comment."}
NOTE_BOX = {"path": "Review > Notes > New Note", "win": "Shift + F2",
            "note": "In older versions of Excel, notes were called comments. If a question says \u201cadd a comment\u201d to explain something, look at what your version of Excel offers."}
LOCK_BOX = {"path": "Home > Format > Format Cells > Protection", "win": "Ctrl + 1", "mac": "Command + 1",
            "note": "Untick <strong>Locked</strong> for the input cells and click <strong>OK</strong>. Then choose <strong>Review &gt; Protect Sheet</strong>."}
PROTECT_BOX = {"path": "Review > Protect Sheet",
               "note": "The password is optional. Without one, anyone can click <strong>Unprotect Sheet</strong>. The list in the box says what people may still do, such as select cells or format columns."}
WORKBOOK_BOX = {"path": "Review > Protect Workbook",
                "note": "Leave <strong>Structure</strong> ticked and click <strong>OK</strong>. A password is optional. Click the same button again to take the protection off."}
OPEN_BOX = {"path": "File > Info > Protect Workbook > Encrypt with Password",
            "note": "On a Mac, use <strong>Review &gt; Passwords</strong> or <strong>File &gt; Passwords</strong>, depending on your version. Write the password down and keep it somewhere safe."}
INPUT_BOX = {"path": "Data > Data Validation > Input Message",
             "note": "Type a short <strong>Title</strong> and the <strong>Input message</strong>. The <strong>Settings</strong> tab holds the rule and the <strong>Error Alert</strong> tab holds the message for wrong data."}
EXAM_MIXED = {"exam": True, "title": "Exam tip: one formula, then copy",
              "note": "If a question says \u201creplicate\u201d the formula, it wants <strong>one</strong> formula copied to every cell. Check the last cell of the grid: if it is right, your $ signs are right."}
EXAM_WHY = {"exam": True, "title": "Exam tip: say what it stops",
            "note": "If you are asked <strong>why</strong> cells are protected, do not write only \u201cto keep them safe\u201d. Say what could go wrong: a user could type over a formula by accident, and every total that uses it would be wrong."}
EXAM_TASK = {"exam": True, "title": "Exam tip: protect last",
             "note": "Do every other change first. Once the sheet is protected, you cannot format cells, add a note or unlock a cell until you unprotect it."}

BOLD_A = ["A1"]


def sheet(cells, cols, rows, **kw):
    return {"cells": cells, "cols": cols, "rows": rows} | kw


def col(letter, a, b):
    return [f"{letter}{r}" for r in range(a, b + 1)]


def block(letters, a, b):
    return [f"{c}{r}" for r in range(a, b + 1) for c in letters]


# ---------- Data (all made up) ----------
POSTER = {"A1": "Posters", "A2": "Price each", "B2": "10", "C2": "20", "D2": "50", "A3": "2", "A4": "3", "A5": "5"}
STOPS = ["Harbour Gate", "Mill Lane", "Castle Hill", "Fern Road", "Museum", "Old Pier", "Park North", "Park South", "Station", "Hospital", "Library", "Stadium",
         "Lakeside", "Maple Road", "City Hall", "Rose Street", "College", "Fish Market", "Bridge End", "Airport", "Windmill", "Cliff Top", "Town Farm", "Beach Road"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def bus(first=1, title=False):
    """24 bus stops with passengers for each day of a week. first: the row the headings are in."""
    cells = {}
    if title:
        cells |= {"A1": "Bus passengers"}
    for c, h in zip("ABCDEFGHIJ", ["Stop", "Zone"] + DAYS + ["Total"]):
        cells[f"{c}{first}"] = h
    for k, name in enumerate(STOPS):
        r = first + 1 + k
        cells |= {f"A{r}": name, f"B{r}": str(k % 4 + 1), f"J{r}": f"=SUM(C{r}:I{r})"}
        for d, c in enumerate("CDEFGHI"):
            cells[f"{c}{r}"] = str(20 + (k * 37 + d * 23 + k * d * 5) % 90)
    return cells


BUS_W = {"A": 136, "B": 56} | {c: 60 for c in "CDEFGHI"} | {"J": 68}
KAYAKS = [("Single", "8"), ("Double", "12"), ("Family", "18")]
BOOK = [("K01", "Single", 2), ("K02", "Double", 1), ("K03", "Family", 3), ("K04", "Double", 2), ("K05", "Single", 4), ("K06", "Single", 1), ("K07", "Family", 2), ("K08", "Double", 4),
        ("K09", "Single", 3), ("K10", "Family", 1), ("K11", "Double", 3), ("K12", "Single", 2), ("K13", "Family", 4), ("K14", "Single", 1), ("K15", "Double", 2), ("K16", "Family", 2)]


def kayak(done):
    """The exam workbook: (Bookings cells, Prices cells). done: with every formula of part 1."""
    b = {"A1": "Kayak Hire", "A3": "Booking", "B3": "Kayak", "C3": "Hours", "D3": "Full price", "E3": "Club price", "A20": "Total"}
    for k, (code, kind, hrs) in enumerate(BOOK):
        r = 4 + k
        b |= {f"A{r}": code, f"B{r}": kind, f"C{r}": str(hrs), f"D{r}": f"=VLOOKUP(B{r},Prices!$A$2:$B$4,2,FALSE)*C{r}"}
        if done:
            b[f"E{r}"] = f"=D{r}*(1-Club_discount)"
    b["D20"] = "=SUM(D4:D19)"
    p = {"A1": "Kayak", "B1": "Per hour", "C1": "1", "D1": "2", "E1": "4", "A6": "Club discount", "B6": "0.1", "A7": "Single, 1 hour, club"}
    for r, (kind, price) in enumerate(KAYAKS, 2):
        p |= {f"A{r}": kind, f"B{r}": price}
        if done:
            p |= {f"{c}{r}": f"=$B{r}*{c}$1" for c in "CDE"}
    if done:
        b["E20"] = "=SUM(E4:E19)"
        p["B7"] = "=C2*(1-Club_discount)"
    return b, p


KAYAK_W = {"A": 104, "B": 84, "C": 64, "D": 92, "E": 92}
PRICES_W = {"A": 168, "B": 80, "C": 60, "D": 60, "E": 60}
PER = dict(KAYAKS)
FULL = sum(int(PER[k]) * h for _, k, h in BOOK)
CLUB = round(FULL * 0.9, 2)


def lessons():
    out = []

    # ---------- Lesson 1: Mixed references ----------
    p5 = sheet(POSTER, 5, 6, bold=["A1", "A2", "B2", "C2", "D2"], fill=True, adv=["f4"], widths={"A": 96})
    out.append({
        "id": "mixed-references", "title": "Mixed References",
        "summary": "Lock only the column or only the row with one $ sign, so a single formula can fill a whole grid.",
        "steps": [
            {"type": "learn", "title": "A grid that goes wrong",
             "html": "<p>A print shop sells posters. The <strong>price of one poster</strong> is in column A. The <strong>number of posters</strong> is in row 2. Each cell in the grid needs price \u00d7 number.</p>"
                     "<p>The first cell is easy: <strong>=A3*B2</strong>. But watch what happens when you copy it. Click <strong>B3</strong>, then <strong>Fill right \u2192</strong>, and look at the answer in C3.</p>",
             "sheet": p5 | {"cells": POSTER | {"B3": "=A3*B2"}, "target": block("BCD", 3, 5)},
             "after": "<p>C3 should be 2 \u00d7 20 = 40, but it shows 400. The formula became <strong>=B3*C2</strong>. Excel moved <strong>both</strong> references one column to the right. We wanted the price to stay in column A.</p>"},
            {"type": "quiz", "title": "Predict the result", "ask": "B3 holds =A3*B2. You copy it down to B4. What does B4 hold?",
             "options": ["=A4*B3", "=A3*B2", "=A4*B2", "=B4*C3"], "answer": 0,
             "explain": "There are no $ signs, so both row numbers go up by 1. The price is right (A4), but the number of posters should still come from row 2."},
            {"type": "learn", "title": "One $ sign, not two",
             "html": "<p>You already know <strong>$E$1</strong>. It has two $ signs, so nothing moves. A <strong>mixed reference</strong> has only one.</p><!--term-->"
                     "<p>The $ locks whatever comes straight after it: the letter or the number.</p><!--term--><!--term-->",
             "terms": [term("Mixed reference"), term("Locked column"), term("Locked row")],
             "image": img("mixed-reference-locks", "Two mixed references. In $A3 the dollar sign is before the letter, so column A is locked and the row can change. In B$2 the dollar sign is before the number, so row 2 is locked and the column can change"),
             "cheat": [{"code": "$A3", "say": "Column A is locked. The row can change."}, {"code": "B$2", "say": "Row 2 is locked. The column can change."}],
             "remember": rem(1, 2)},
            {"type": "quiz", "ask": "You copy a formula in every direction. Which reference always looks in row 2?",
             "options": ["B$2", "$B2", "B2", "$2B"], "answer": 0, "explain": "The $ is straight before the 2, so the row is locked. $B2 locks column B instead, and $2B is not a cell reference."},
            {"type": "learn", "title": "Fill the whole grid",
             "html": "<p>Now ask two questions about the poster grid.</p><ul><li>Where are the prices? Always in <strong>column A</strong>, so lock the column: <strong>$A3</strong>.</li>"
                     "<li>Where are the numbers? Always in <strong>row 2</strong>, so lock the row: <strong>B$2</strong>.</li></ul>"
                     "<p>Type <strong>=$A3*B$2</strong> in B3. Fill it right to D3. Then select B3:D3 and fill it down to row 5.</p>",
             "sheet": p5 | {"target": block("BCD", 3, 5)},
             "excel": F4_BOX,
             "after": "<p>Check the last cell. D5 should show <strong>250</strong> (5 \u00d7 50), and its formula should be <strong>=$A5*D$2</strong>.</p>",
             "cheat": [{"code": "=$A3*B$2", "say": "Side heading times top heading, for a whole grid"}, {"code": "F4", "say": "Changes the $ signs in a reference"}],
             "remember": rem(3)},
            {"type": "quiz", "title": "Predict the result", "ask": "B3 holds =$A3*B$2. You copy it to C4. What does C4 hold?",
             "options": ["=$A4*C$2", "=$A3*B$2", "=$B4*C$3", "=$A4*C$3"], "answer": 0,
             "explain": "C4 is one row down and one column right. Column A and row 2 are locked. The other two parts move: row 3 becomes 4, and column B becomes C."},
            {"type": "fill", "ask": "Complete the formula and the sentences for the poster grid.",
             "code": ["=[[$A3]]*[[B$2]]", "$A3 locks the [[column]].", "B$2 locks the [[row]]."], "extra": ["A$3", "$B2"],
             "explain": "The prices are down column A, so the column is locked. The numbers are along row 2, so the row is locked."},
            {"type": "code", "title": "Your turn: the bike hire grid",
             "html": "<p>Each bike has a price for one hour in <strong>column A</strong>. The hours are in <strong>row 2</strong>.</p>"
                     "<ol><li>In <strong>B3</strong>, type one formula that uses mixed references.</li><li>Copy it to every cell in <strong>B3:D5</strong>.</li></ol>",
             "sheet": sheet({"A1": "Bike hire", "A2": "Per hour", "B2": "1", "C2": "3", "D2": "8", "A3": "4", "A4": "6", "A5": "9"}, 5, 6, bold=["A1", "A2", "B2", "C2", "D2"], fill=True, adv=["f4"],
                            target=block("BCD", 3, 5)),
             "hint": "Prices are always in column A, so use $A3. Hours are always in row 2, so use B$2. Fill right first, then select B3:D3 and fill down.",
             "checks": [uses("B3", "$A3", "B$2"), grid("B3:D5", [[4, 12, 32], [6, 18, 48], [9, 27, 72]])],
             "solution": [f"{c}{r}: =$A{r}*{c}$2" for r in (3, 4, 5) for c in "BCD"]},
            {"type": "code", "title": "Find the mistake: the wrong lock",
             "html": "<p>A swimming pool shows the price of tickets for groups. Row 3 is right, but the rows below it are <strong>wrong</strong>. The $ signs in B3 are in the wrong places.</p>"
                     "<p>Fix <strong>B3</strong>, then copy it over the whole grid <strong>B3:D5</strong>.</p>",
             "sheet": sheet({"A1": "Pool tickets", "A2": "One ticket", "B2": "2", "C2": "4", "D2": "6", "A3": "3", "A4": "5", "A5": "7"}
                            | {f"{c}{r}": f"=$A$3*{c}$2" for r in (3, 4, 5) for c in "BCD"},
                            5, 6, bold=["A1", "A2", "B2", "C2", "D2"], fill=True, adv=["f4"], widths={"A": 112}, open=block("BCD", 3, 5), target=block("BCD", 3, 5)),
             "hint": "Every row uses the ticket price in A3, because $A$3 has two $ signs. Which part of it should be free to change as you go down?",
             "checks": [uses("B3", "$A3", "B$2"), grid("B3:D5", [[6, 12, 18], [10, 20, 30], [14, 28, 42]])],
             "solution": [f"{c}{r}: =$A{r}*{c}$2" for r in (3, 4, 5) for c in "BCD"]},
        ]})

    # ---------- Lesson 2: Formulas across sheets ----------
    juice_o = {"A1": "Drink", "B1": "Sold", "C1": "Income", "A2": "Mango", "B2": "12", "A3": "Apple", "B3": "20", "A4": "Berry", "B4": "9"}
    juice_p = {"A1": "Drink", "B1": "Price", "A2": "Mango", "B2": "5", "A3": "Apple", "B3": "3", "A4": "Berry", "B4": "6", "A6": "Tax rate", "B6": "0.1"}
    head3 = ["A1", "B1", "C1"]
    juice = sheet(juice_o, 4, 7, bold=head3, fill=True, adv=["f4"], target=["C2", "C3", "C4"],
                  other={"tab": "Orders", "name": "Prices", "edit": True, "cells": juice_p, "bold": ["A1", "B1"], "open": ["B2", "B3", "B4", "B6"]})
    out.append({
        "id": "formulas-across-sheets", "title": "Formulas Across Sheets",
        "summary": "Use a cell on another sheet, use one name in the whole workbook, and read a reference to another file.",
        "steps": [
            {"type": "learn", "title": "Use a cell on another sheet",
             "html": "<p>Big workbooks keep different things on different sheets. This juice bar has its sales on <strong>Orders</strong> and its prices on <strong>Prices</strong>. A formula on one sheet can use a cell on the other.</p><!--term-->"
                     "<p>Click <strong>C2</strong> on Orders and type <strong>=B2*Prices!B2</strong>. Or type <strong>=B2*</strong>, click the <strong>Prices</strong> tab, click B2 and press <kbd>Enter</kbd>. Then fill down to C4.</p>",
             "terms": [term("Sheet reference")],
             "image": img("sheet-reference-parts", "The formula =Prices!B2 split into three parts: the sheet name Prices, an exclamation mark, and the cell B2. An arrow goes from cell C2 on the Orders sheet to cell B2 on the Prices sheet"),
             "sheet": juice, "excel": SHEET_BOX,
             "after": "<p>The answers are 60, 60 and 54. Now go to <strong>Prices</strong>, change the price of Mango, and come back. The income on Orders has changed too.</p>",
             "cheat": [{"code": "=Prices!B2", "say": "Cell B2 on the sheet called Prices"}],
             "remember": rem(4)},
            {"type": "quiz", "ask": "You are on the Orders sheet. Which formula multiplies B3 on this sheet by B3 on the Stock sheet?",
             "options": ["=B3*Stock!B3", "=B3*StockB3", "=B3*B3!Stock", "=Stock*B3"], "answer": 0, "explain": "The order is sheet name, exclamation mark, cell. B3 with no sheet name means B3 on the sheet you are on."},
            {"type": "learn", "title": "Sheet names with a space",
             "html": "<p>A sheet name can have a space in it, such as <strong>Price list</strong>. Then the name needs <strong>single quotes</strong> round it, so Excel can see where it starts and ends.</p>"
                     "<ul><li>No space: <strong>=Prices!B2</strong></li><li>With a space: <strong>='Price list'!B2</strong></li></ul>"
                     "<p>If you click the tab instead of typing, Excel adds the quotes for you. Try it in <strong>B2</strong> below.</p>",
             "sheet": sheet({"A1": "Item", "B1": "Price", "A2": "Kite"}, 3, 4, bold=["A1", "B1"], adv=["f4"], target=["B2"],
                            other={"tab": "Shop", "name": "Price list", "edit": True, "cells": {"A1": "Item", "B1": "Price", "A2": "Kite", "B2": "14"}, "bold": ["A1", "B1"]}),
             "cheat": [{"code": "='Price list'!B2", "say": "Quotes round a sheet name with a space"}],
             "remember": rem(5)},
            {"type": "quiz", "ask": "The sheet is called Term 1. Which formula shows its cell D4?",
             "options": ["='Term 1'!D4", "=Term 1!D4", "=\"Term 1\"!D4", "='Term 1!D4'"], "answer": 0, "explain": "The single quotes go round the sheet name only. The ! comes after the second quote, and then the cell."},
            {"type": "learn", "title": "One name for every sheet",
             "html": "<p>In Excel Intermediate you gave cells a name. A name has another strength: it works on <strong>every sheet</strong>.</p><!--term-->"
                     "<p>Here the cell <strong>B6</strong> on the Prices sheet has the name <strong>Tax_rate</strong>. Click <strong>D2</strong> on Orders and type <strong>=C2*Tax_rate</strong>. There is no sheet name and no $ sign. Then fill it down.</p>",
             "terms": [term("Workbook name")],
             "sheet": juice | {"cells": juice_o | {"D1": "Tax", "C2": "=B2*Prices!B2", "C3": "=B3*Prices!B3", "C4": "=B4*Prices!B4"}, "bold": head3 + ["D1"], "target": ["D2", "D3", "D4"],
                               "names": True, "named": {"Tax_rate": "Prices!B6"}},
             "excel": NAME_BOX,
             "after": "<p>The tax is 6, 6 and 5.4. The name always points at the same cell, so you can copy the formula anywhere.</p>",
             "cheat": [{"code": "=C2*Tax_rate", "say": "A name works on every sheet"}],
             "remember": rem(6)},
            {"type": "learn", "title": "A cell in another file",
             "html": "<p>A formula can even use a cell in a <strong>different workbook</strong>.</p><!--term-->"
                     "<p>Read it from left to right:</p><ul><li><strong>[Costs.xlsx]</strong> is the file, in square brackets.</li><li><strong>May</strong> is the sheet.</li><li><strong>!B2</strong> is the cell.</li></ul>"
                     "<p>If the other file is closed, Excel shows the whole folder path in front of it. If someone moves or renames the file, the link breaks, so keep linked files together.</p>",
             "terms": [term("External reference")],
             "cheat": [{"code": "=[Costs.xlsx]May!B2", "say": "File, sheet, cell"}]},
            {"type": "quiz", "ask": "A formula says =[Trips.xlsx]June!C5. Where is the value?",
             "options": ["Cell C5, on the June sheet of the file Trips.xlsx", "Cell C5, on the Trips sheet of the file June.xlsx", "Cell C5, in a folder called June", "Every sheet in Trips.xlsx"],
             "answer": 0, "explain": "The square brackets hold the file name. The sheet name comes next, then ! and the cell."},
            {"type": "fill", "ask": "Complete the formulas.", "code": ["Another sheet: =Prices[[!]]B2", "A space in the name: =[['Price list']]!B2", "A name for the whole workbook: =B2*[[Tax_rate]]"], "extra": ["?", "Price list"],
             "explain": "Use ! after the sheet name, single quotes when the name has a space, and a workbook name with no sheet name at all."},
            {"type": "code", "title": "Your turn: wages on two sheets",
             "html": "<p>The <strong>Hours</strong> sheet shows how long each helper worked. The pay for one hour is on the <strong>Rates</strong> sheet, in the same rows.</p>"
                     "<p>In <strong>C2:C5</strong> on Hours, work out the pay: hours \u00d7 the rate from the Rates sheet.</p>",
             "sheet": sheet({"A1": "Helper", "B1": "Hours", "C1": "Pay", "A2": "Ivo", "B2": "6", "A3": "Lena", "B3": "4", "A4": "Omar", "B4": "10", "A5": "Priya", "B5": "7"}, 4, 6, bold=head3, fill=True, adv=["f4"],
                            target=col("C", 2, 5), other={"tab": "Hours", "name": "Rates", "edit": True, "cells": {"A1": "Helper", "B1": "Per hour", "A2": "Ivo", "B2": "9", "A3": "Lena", "B3": "12", "A4": "Omar", "B4": "8", "A5": "Priya", "B5": "11"}, "bold": ["A1", "B1"]}),
             "hint": "In C2 type =B2*Rates!B2, then use Fill down.",
             "checks": [on_sheet("C2", "Rates"), grid("C2:C5", [[54], [48], [80], [77]])],
             "solution": [f"C{r}: =B{r}*Rates!B{r}" for r in range(2, 6)]},
            {"type": "code", "title": "Your turn: name it once, use it everywhere",
             "html": "<p>A museum gives the same school discount on every sheet.</p><ol><li>Go to the <strong>Settings</strong> sheet and name <strong>B2</strong> as <strong>Discount</strong>.</li>"
                     "<li>On the <strong>Tickets</strong> sheet, in <strong>C2:C4</strong>, work out the school price: <strong>=B2*(1-Discount)</strong>.</li></ol>",
             "sheet": sheet({"A1": "Ticket", "B1": "Price", "C1": "School price", "A2": "Child", "B2": "10", "A3": "Adult", "B3": "20", "A4": "Film", "B4": "8"}, 4, 5, bold=head3, fill=True, names=True, adv=["f4"], widths={"C": 108},
                            target=col("C", 2, 4), other={"tab": "Tickets", "name": "Settings", "edit": True, "cells": {"A1": "Setting", "B1": "Value", "A2": "School discount", "B2": "0.25"}, "bold": ["A1", "B1"], "open": ["B2"], "target": ["B2"], "widths": {"A": 132}}),
             "hint": "Click the Settings tab, click B2, type Discount in the Name Box and press Enter. Then go back to Tickets.",
             "checks": [named("Discount", "Settings!B2"), uses_name("C2", "Discount"), grid("C2:C4", [[7.5], [15], [6]])],
             "solution": ["Go to Settings", "Name B2 as Discount", "Go to Tickets"] + [f"C{r}: =B{r}*(1-Discount)" for r in (2, 3, 4)]},
        ]})

    # ---------- Lesson 3: Freeze panes ----------
    fz = {"cols": 10, "rows": 25, "bold": [f"{c}1" for c in "ABCDEFGHIJ"], "widths": BUS_W, "adv": ["freeze"]}
    out.append({
        "id": "freeze-panes", "title": "Freeze Panes",
        "summary": "Keep headings on the screen while you scroll through a long or wide table.",
        "steps": [
            {"type": "learn", "title": "Lost headings",
             "html": "<p>This table shows how many people got on a bus at 24 stops. Scroll down to <strong>Beach Road</strong>. The headings have gone, so which day is which?</p>"
                     "<p><strong>Freeze Panes</strong> solves this.</p><!--term-->"
                     "<p>Click <strong>Freeze Top Row</strong> above the sheet, then scroll down again.</p>",
             "terms": [term("Freeze Panes")],
             "sheet": {"cells": bus()} | fz,
             "after": "<p>Row 1 now stays at the top. A darker line shows where the frozen part ends.</p>"},
            {"type": "quiz", "ask": "A table is very wide. The names are in column A. Which button keeps the names on the screen while you scroll to the right?",
             "options": ["Freeze First Column", "Freeze Top Row", "Hide Column", "Wrap Text"], "answer": 0, "explain": "Freeze First Column keeps column A in place. Freeze Top Row helps when you scroll down."},
            {"type": "learn", "title": "Freeze rows and columns together",
             "html": "<p>To keep the headings <strong>and</strong> the stop names, use <strong>Freeze Panes</strong>. The cell you select decides what is frozen: everything <strong>above</strong> it and everything to the <strong>left</strong> of it.</p>"
                     "<p>Click <strong>B2</strong>, then click <strong>Freeze Panes</strong>. Scroll down and to the right.</p>",
             "image": img("freeze-panes-split", "A sheet with cell B2 selected. Row 1 is above B2 and column A is to the left of B2, and both are shaded to show they are frozen. The rest of the sheet scrolls"),
             "sheet": {"cells": bus()} | fz, "excel": FREEZE_BOX,
             "cheat": [{"code": "Click B2 > Freeze Panes", "say": "Keeps row 1 and column A on the screen"}],
             "remember": rem(7, 8)},
            {"type": "quiz", "title": "Predict the result", "ask": "You click C3 and choose Freeze Panes. What stays on the screen?",
             "options": ["Rows 1 and 2, and columns A and B", "Rows 1 to 3, and columns A to C", "Only cell C3", "Row 3 and column C"], "answer": 0, "explain": "Rows above C3 are 1 and 2. Columns to the left of C3 are A and B. Row 3 and column C can still scroll."},
            {"type": "learn", "title": "Take it off again",
             "html": "<p>Only one freeze can be on at a time. To choose a different place, take the old one off first.</p><!--term-->"
                     "<p>This sheet is frozen in the wrong place. Click <strong>Unfreeze Panes</strong> and scroll to check.</p>"
                     "<p>Freezing is only about the <strong>screen</strong>. If you want headings on every printed page, that is a different setting: <strong>Page Layout &gt; Print Titles</strong>.</p>",
             "terms": [term("Unfreeze Panes")],
             "sheet": {"cells": bus(), "state": {"fz": "C4"}} | fz,
             "remember": rem(9)},
            {"type": "quiz", "ask": "Row 1 is frozen. You print a table that needs three pages. What happens?",
             "options": ["The headings print only on page 1", "The headings print on all three pages", "Only row 1 prints", "Excel cannot print until you unfreeze"], "answer": 0, "explain": "Freezing does not change the printout. To repeat the headings on each page, use Page Layout > Print Titles."},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["Freeze Panes keeps the rows [[above]] the selected cell", "and the columns to its [[left]].", "To freeze row 1 and column A, click [[B2]]."], "extra": ["below", "A1"],
             "explain": "Excel freezes what is above and to the left of the selected cell. Only row 1 is above B2, and only column A is to its left."},
            {"type": "code", "title": "Your turn: keep the stops and headings",
             "html": "<p>Someone will read this table on a small screen. Freeze it so that <strong>row 1</strong> and <strong>columns A and B</strong> (the stop and its zone) stay on the screen.</p>",
             "sheet": {"cells": bus()} | fz,
             "hint": "Which cell is just below row 1 and just to the right of column B? Click it, then click Freeze Panes.",
             "checks": [frozen("C2", "Row 1 and columns A and B stay on the screen")],
             "solution": ["Freeze panes at C2"]},
            {"type": "code", "title": "Find the mistake: a title above the table",
             "html": "<p>This sheet has a title in row 1, and the headings are in <strong>row 3</strong>. It was frozen at B2, so the headings still scroll away.</p>"
                     "<p>Change it, so that <strong>rows 1 to 3</strong> and <strong>column A</strong> stay on the screen.</p>",
             "sheet": {"cells": bus(3, True), "cols": 10, "rows": 27, "bold": ["A1"] + [f"{c}3" for c in "ABCDEFGHIJ"], "widths": BUS_W, "adv": ["freeze"], "state": {"fz": "B2"}},
             "hint": "Click Unfreeze Panes first. Then click the cell just below row 3 and just to the right of column A.",
             "checks": [frozen("B4", "Rows 1 to 3 and column A stay on the screen")],
             "solution": ["Unfreeze panes", "Freeze panes at B4"]},
        ]})

    # ---------- Lesson 4: Comments and notes ----------
    cake = {"A1": "Cake stall", "A3": "Cake", "B3": "Price", "C3": "Made", "D3": "Sold", "A4": "Lemon", "B4": "2.5", "C4": "24", "D4": "24", "A5": "Carrot", "B5": "3", "C5": "18", "D5": "11", "A6": "Ginger", "B6": "2", "C6": "30", "D6": "3"}
    ck = {"cols": 5, "rows": 7, "bold": ["A1", "A3", "B3", "C3", "D3"], "adv": ["notes"]}
    out.append({
        "id": "comments-and-notes", "title": "Comments and Notes",
        "summary": "Attach words to a cell: a comment to talk about it, or a note to explain it.",
        "steps": [
            {"type": "learn", "title": "Talk about a cell",
             "html": "<p>Sometimes a number needs a few words, but typing them in the sheet would spoil the table. You can attach the words to the cell instead.</p><!--term-->"
                     "<p>In the sheet below, <strong>D6</strong> has a small purple mark in its corner. Click D6 to read the comment under the sheet. Then type an answer and click <strong>Reply</strong>.</p>",
             "terms": [term("Comment")],
             "sheet": {"cells": cake, "state": {"notes": {"D6": {"t": "comment", "says": ["Only 3 sold? Is this number correct?"]}}}} | ck,
             "excel": COMMENT_BOX,
             "after": "<p>All the messages stay together, so everyone who opens the workbook can follow the discussion.</p>"},
            {"type": "quiz", "ask": "Two people are checking the same workbook. One of them thinks a price is wrong and wants the other to answer. What is best?",
             "options": ["A comment on the price cell", "A note on the price cell", "A second price typed next to it", "A new sheet with no name"], "answer": 0, "explain": "A comment has a reply box, so the other person can answer in the same place. A note has no replies."},
            {"type": "learn", "title": "Explain a cell",
             "html": "<p>If you do not need an answer, use a note.</p><!--term-->"
                     "<p>Click <strong>B4</strong>, which has a small red triangle, to read its note. Then click <strong>C4</strong>, choose <strong>New Note</strong> and write what the number means.</p>",
             "terms": [term("Note")],
             "image": img("comment-or-note", "Two cells side by side. The comment asks a question and has a reply under it. The note is a short yellow reminder with no reply box"),
             "sheet": {"cells": cake, "state": {"notes": {"B4": {"t": "note", "says": ["The price is for one slice."]}}}} | ck,
             "excel": NOTE_BOX,
             "cheat": [{"code": "Review > New Comment", "say": "Discuss a cell (has replies)"}, {"code": "Review > Notes > New Note", "say": "Explain a cell (no replies)"}],
             "remember": rem(10)},
            {"type": "quiz", "title": "Predict the result", "ask": "B4 holds 2.5 and has a note that says \u201cUse 3 next week\u201d. What does =B4*2 show?",
             "options": ["5", "6", "#VALUE!", "8"], "answer": 0, "explain": "The note is only words attached to the cell. The value is still 2.5, so the answer is 5."},
            {"type": "learn", "title": "What a good note says",
             "html": "<p>A note should tell the reader something the sheet does not show. Compare these:</p><ul><li>Not useful: \u201cThis is the price.\u201d The heading already says that.</li>"
                     "<li>Useful: \u201cPrice from the supplier\u2019s list, May 2026. Check it again in June.\u201d</li></ul>"
                     "<p>Good things to write are: where a number came from, what unit it is in, and what a user should type.</p>"
                     "<p>To take a comment or note away, select the cell and click <strong>Delete</strong>.</p>",
             "remember": rem(11)},
            {"type": "quiz", "ask": "Which note helps a new user most?",
             "options": ["Weight in kilograms, without the box", "This cell has a number in it", "Important cell", "See column B"], "answer": 0, "explain": "It says the unit and exactly what was weighed. The others tell the reader nothing new."},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["To discuss a cell, use a [[comment]].", "To explain a cell, use a [[note]].", "Neither one changes the [[value]] in the cell."], "extra": ["formula bar", "filter"],
             "explain": "Comments have replies, notes do not, and both leave the value in the cell alone."},
            {"type": "code", "title": "Your turn: one of each",
             "html": "<p>Get the cake stall sheet ready for a friend to check.</p><ol><li>Add a <strong>note</strong> to <strong>B3</strong> that says the prices are for one slice.</li>"
                     "<li>Add a <strong>comment</strong> to <strong>D5</strong> that asks if 11 is correct.</li></ol>",
             "sheet": {"cells": cake, "target": ["B3", "D5"]} | ck,
             "hint": "Click B3 and choose New Note. Type your words and click Add note. Then click D5 and choose New Comment.",
             "checks": [note("B3", "note"), note("D5", "comment")],
             "solution": ["Note on B3: Prices are for one slice.", "Comment on D5: Is 11 correct?"]},
            {"type": "code", "title": "Find the mistake: a note in the wrong place",
             "html": "<p>The note \u201cSold out by noon\u201d should be on the <strong>Lemon</strong> cakes sold (<strong>D4</strong>), but it is on the Carrot cakes.</p>"
                     "<p>Delete the note from <strong>D5</strong>. Then add a note to <strong>D4</strong> that says <strong>Sold out by noon</strong>.</p>",
             "sheet": {"cells": cake, "target": ["D4"], "state": {"notes": {"D5": {"t": "note", "says": ["Sold out by noon"]}}}} | ck,
             "hint": "Click D5, then Delete. Click D4, then New Note.",
             "checks": [note("D4", "note", has="sold out"), chk("no_note", "D5", "D5 has no note", "D5 still has a note.")],
             "solution": ["Delete note D5", "Note on D4: Sold out by noon"]},
        ]})

    # ---------- Lesson 5: Protect cells and sheets ----------
    save = {"A1": "Savings planner", "A3": "Save each week", "B3": "15", "A4": "Weeks", "B4": "20", "A5": "Already saved", "B5": "40", "A7": "Total saved", "B7": "=B3*B4+B5"}
    sv = {"cols": 3, "rows": 8, "bold": ["A1", "A7", "B7"], "widths": {"A": 138}, "adv": ["protect"]}
    ins = ["B3", "B4", "B5"]
    out.append({
        "id": "protect-cells-and-sheets", "title": "Protect Cells and Sheets",
        "summary": "Unlock the cells people should type in, then protect the sheet so nobody breaks a formula by accident.",
        "steps": [
            {"type": "learn", "title": "Every cell starts locked",
             "html": "<p>One wrong key press can wipe out a formula. Click <strong>B7</strong> below and type <strong>500</strong>. The formula has gone, and nobody would notice. Press <strong>Undo</strong> to bring it back.</p>"
                     "<p>Excel can stop this. Each cell has a setting called <strong>Locked</strong>.</p><!--term-->"
                     "<p>Select any cell and click <strong>Protection\u2026</strong>. Locked is already ticked. So why could you change B7? Because the lock is not switched on yet.</p>",
             "terms": [term("Locked cell")],
             "sheet": {"cells": save, "open": ins + ["B7"]} | sv,
             "remember": rem(12)},
            {"type": "quiz", "ask": "You start a new workbook. A1 is set to Locked. Can you type in A1?",
             "options": ["Yes, because the sheet is not protected", "No, because the cell is locked", "Only if you know the password", "Only if A1 is empty"], "answer": 0, "explain": "All cells start with Locked ticked, but the lock does nothing until you protect the sheet."},
            {"type": "learn", "title": "Unlock first, then protect",
             "html": "<p>If you protect the sheet now, <strong>every</strong> cell is locked, and nobody can use the planner. So first choose the cells people need.</p><!--term--><!--term-->"
                     "<p>Try it in this order:</p><ol><li>Select <strong>B3:B5</strong> (the inputs).</li><li>Click <strong>Protection\u2026</strong>, untick <strong>Locked</strong> and click <strong>OK</strong>.</li>"
                     "<li>Click <strong>Protect Sheet</strong>, then <strong>OK</strong>.</li><li>Type a new number in B4. Then try to type in B7.</li></ol>",
             "terms": [term("Unlocked cell"), term("Protect Sheet")],
             "image": img("lock-then-protect", "Three steps in order. Step 1: select the input cells. Step 2: untick Locked. Step 3: protect the sheet. The input cells can still be changed and the formula cannot"),
             "sheet": {"cells": save, "open": ins + ["B7"]} | sv,
             "excel": LOCK_BOX,
             "cheat": [{"code": "Format Cells > Protection", "say": "Tick or untick Locked"}, {"code": "Review > Protect Sheet", "say": "Turn the locks on"}],
             "remember": rem(13)},
            {"type": "quiz", "title": "Predict the result", "ask": "Someone protects a sheet and forgets to unlock the input cells. What happens?",
             "options": ["Nobody can type in any cell", "Only the formulas can be changed", "The input cells still work", "Excel unlocks the inputs by itself"], "answer": 0, "explain": "Every cell is still locked, so every cell is stopped. Unprotect the sheet, unlock the inputs, then protect it again."},
            {"type": "learn", "title": "What protection does not do",
             "html": "<p>A protected sheet still shows everything. People can read it, and they can copy the numbers into another file. If there is no password, anyone can click <strong>Unprotect Sheet</strong>.</p>"
                     "<p>So use sheet protection to stop <strong>accidents</strong>. Do not use it to hide private data. The next lesson shows how to stop people opening the file.</p>",
             "excel": PROTECT_BOX, "remember": rem(14)},
            {"type": "quiz", "ask": "A club wants to keep members\u2019 phone numbers private. Is Protect Sheet enough?",
             "options": ["No, because people can still read the cells", "Yes, because the cells are locked", "Yes, if the numbers are in bold", "No, because it deletes the numbers"], "answer": 0, "explain": "Sheet protection stops changes, not reading. Private data needs a password to open the file."},
            {"type": "fill", "ask": "Put the steps in the right order.", "code": ["First, [[unlock]] the input cells.", "Then [[protect]] the sheet.", "The [[formulas]] stay locked."], "extra": ["delete", "headings row"],
             "explain": "Unlock the inputs first. When the sheet is protected, everything else, such as the formulas, cannot be changed."},
            {"type": "code", "title": "Your turn: a safe trip planner",
             "html": "<p>Teachers will type in three cells: <strong>B3</strong>, <strong>B4</strong> and <strong>B5</strong>. The formulas in B7 and B8 must be safe.</p>"
                     "<ol><li>Unlock only <strong>B3:B5</strong>.</li><li>Protect the sheet.</li></ol>",
             "sheet": {"cells": {"A1": "School trip", "A3": "Students", "B3": "28", "A4": "Bus cost", "B4": "420", "A5": "Ticket each", "B5": "6", "A7": "Total cost", "B7": "=B4+B3*B5", "A8": "Cost each", "B8": "=B7/B3"},
                       "cols": 3, "rows": 9, "bold": ["A1", "A7", "A8"], "widths": {"A": 110}, "adv": ["protect"], "target": ins, "open": ins},
             "hint": "Select B3:B5 (type it in the Name Box and press Enter). Click Protection\u2026, untick Locked, click OK, then click Protect Sheet.",
             "checks": [unlocked("B3:B5", "B3 to B5"), protected()],
             "solution": ["Unlock B3:B5", "Protect sheet"]},
            {"type": "code", "title": "Find the mistake: the wrong cell is open",
             "html": "<p>This planner is protected, but it is the wrong way round. Users <strong>can</strong> change the formula in <strong>B7</strong>, and they <strong>cannot</strong> type in B3:B5.</p>"
                     "<ol><li>Unprotect the sheet.</li><li>Lock <strong>B7</strong> and unlock <strong>B3:B5</strong>.</li><li>Protect the sheet again.</li></ol>",
             "sheet": {"cells": save, "open": ins, "target": ins + ["B7"], "state": {"unlocked": ["B7"], "prot": True}} | sv,
             "hint": "The Protection\u2026 button works only when the sheet is not protected, so click Unprotect Sheet first.",
             "checks": [unlocked("B3:B5", "B3 to B5"), protected()],
             "solution": ["Unprotect sheet", "Lock B7", "Unlock B3:B5", "Protect sheet"]},
        ]})

    # ---------- Lesson 6: Protect a workbook ----------
    swim = {"A1": "Swimmer", "B1": "Lengths", "C1": "Metres", "A2": "Aiko", "B2": "30", "A3": "Bram", "B3": "44", "A4": "Chloe", "B4": "26"}
    pool = {"A1": "Setting", "B1": "Value", "A2": "Pool length (m)", "B2": "25"}

    def swim_sheet(tab2, **kw):
        ref = f"'{tab2}'" if " " in tab2 else tab2
        return sheet(swim | {f"C{r}": f"=B{r}*{ref}!$B$2" for r in (2, 3, 4)}, 4, 5, bold=head3, adv=["book"],
                     other={"tab": "Swim", "name": tab2, "edit": True, "cells": pool, "bold": ["A1", "B1"], "widths": {"A": 128}, "open": ["B2"]}, **kw)
    out.append({
        "id": "protect-a-workbook", "title": "Protect a Workbook",
        "summary": "Guard the sheet tabs, stop people opening a private file, and choose the right kind of protection.",
        "steps": [
            {"type": "learn", "title": "Guard the sheet tabs",
             "html": "<p>Protect Sheet looks after the <strong>cells</strong>. But someone could still delete a whole sheet, and every formula that uses it would show <strong>#REF!</strong>.</p><!--term-->"
                     "<p>First, go to the <strong>Pool</strong> sheet and click <strong>Rename Sheet</strong>. Call it <strong>Settings</strong>. Look at the formulas on Swim: Excel has changed them for you.</p>"
                     "<p>Now click <strong>Protect Workbook</strong>, then <strong>OK</strong>. Rename Sheet stops working.</p>",
             "terms": [term("Protect Workbook")],
             "sheet": swim_sheet("Pool"), "excel": WORKBOOK_BOX,
             "after": "<p>You can still type in the cells. The two kinds of protection do different jobs, and you can use both.</p>",
             "cheat": [{"code": "Review > Protect Workbook", "say": "Guards the sheet tabs"}],
             "remember": rem(15)},
            {"type": "quiz", "ask": "The workbook is protected, but no sheet is. What can a user still do?",
             "options": ["Change the numbers in the cells", "Delete a sheet", "Rename a sheet", "Add a new sheet"], "answer": 0, "explain": "Protect Workbook guards the sheets, not what is in the cells. To guard the cells, use Protect Sheet as well."},
            {"type": "learn", "title": "Stop people opening the file",
             "html": "<p>Protect Sheet and Protect Workbook do not stop anyone <strong>reading</strong> your data. For private data, the file itself needs a password.</p><!--term-->"
                     "<p>Excel then <strong>encrypts</strong> the file. That means it scrambles the data, so the file makes no sense without the password.</p>",
             "terms": [term("Password to open")], "excel": OPEN_BOX,
             "after": "<p>Choose a password that is hard to guess, and do not send it in the same email as the file.</p>",
             "cheat": [{"code": "File > Info > Encrypt with Password", "say": "A password to open the file"}],
             "remember": rem(16, 17)},
            {"type": "quiz", "ask": "You forget the password you need to open your workbook. What can Excel do?",
             "options": ["Nothing: it cannot recover the password", "Send the password to your email", "Open the file as read-only", "Show the password in File > Info"], "answer": 0, "explain": "Excel cannot recover a lost password. Write it down and keep it somewhere safe."},
            {"type": "learn", "title": "Which protection do I need?",
             "html": "<p>Start with the problem, then choose the tool.</p><ul><li>Someone might type over a formula: <strong>Protect Sheet</strong>.</li><li>Someone might delete or rename a sheet: <strong>Protect Workbook</strong>.</li>"
                     "<li>Nobody else should read the data: <strong>a password to open</strong>.</li></ul>",
             "image": img("three-kinds-of-protection", "Three kinds of protection. Protect Sheet guards the cells. Protect Workbook guards the sheet tabs. A password to open guards the whole file"),
             "excel": EXAM_WHY},
            {"type": "quiz", "ask": "A shop shares a workbook with four sheets. A new worker keeps moving the sheets into a different order. What should the manager use?",
             "options": ["Protect Workbook", "Protect Sheet", "Freeze Panes", "A note on cell A1"], "answer": 0, "explain": "The order of the sheets is part of the workbook\u2019s structure. Protect Workbook stops sheets being moved."},
            {"type": "fill", "ask": "Match each tool with what it guards.", "code": ["Protect Sheet guards the [[cells]].", "Protect Workbook guards the [[sheet tabs]].", "A password to open guards the [[whole file]]."], "extra": ["printer", "ribbon"],
             "explain": "Cells, sheet tabs, whole file: each tool guards something bigger than the one before."},
            {"type": "code", "title": "Your turn: name it, then guard it",
             "html": "<p>The second sheet still has the name <strong>Sheet2</strong>, which tells nobody what it holds.</p><ol><li>Rename <strong>Sheet2</strong> to <strong>Pool</strong>.</li><li>Protect the workbook, so the name cannot be changed.</li></ol>",
             "sheet": swim_sheet("Sheet2"),
             "hint": "Click the Sheet2 tab, then Rename Sheet. Type Pool and click OK. Then click Protect Workbook.",
             "checks": [fix(chk("sheet_name", "A1", "The second sheet is called Pool", "The second sheet should be called Pool. {got}.", n=2, is_="Pool")), protected("workbook"),
                        grid("C2:C4", [[750], [1100], [650]], "The formulas in C2:C4 still work")],
             "solution": ["Rename sheet Sheet2 to Pool", "Protect workbook"]},
            {"type": "code", "title": "Find the mistake: a name nobody can fix",
             "html": "<p>Someone typed the sheet name <strong>Settngs</strong> with a letter missing, and then protected the workbook. So the name cannot be changed.</p>"
                     "<p>Take the protection off, rename the sheet to <strong>Settings</strong>, then protect the workbook again.</p>",
             "sheet": swim_sheet("Settngs", state={"wprot": True}),
             "hint": "Click Protect Workbook to turn it off. Go to the Settngs sheet and click Rename Sheet. Then click Protect Workbook again.",
             "checks": [fix(chk("sheet_name", "A1", "The second sheet is called Settings", "The second sheet should be called Settings. {got}.", n=2, is_="Settings")), protected("workbook")],
             "solution": ["Unprotect workbook", "Rename sheet Settngs to Settings", "Protect workbook"]},
        ]})

    # ---------- Lesson 7: Design for the user ----------
    party = {"A1": "Party food planner", "A3": "TYPE HERE", "A4": "Guests", "B4": "12", "A5": "Slices each", "B5": "3", "A6": "Slices in a pizza", "B6": "8", "A8": "ANSWERS", "A9": "Slices needed", "B9": "=B4*B5", "A10": "Pizzas to buy", "B10": "=-INT(-B9/B6)"}
    pt = {"cols": 4, "rows": 11, "bold": ["A1", "A3", "A8", "B10"], "widths": {"A": 146}, "valid": True}
    out.append({
        "id": "design-for-the-user", "title": "Design for the User",
        "summary": "Plan a sheet around the people who will use it, with clear areas and hints that appear as they type.",
        "steps": [
            {"type": "learn", "title": "Who is it for?",
             "html": "<p>A spreadsheet that you understand may confuse everyone else. Before you build it, think about its users.</p><!--term-->"
                     "<ul><li><strong>Young children</strong> need few words, big text and bright colours.</li><li><strong>Shop staff</strong> are busy, so they need only a few cells to fill in.</li><li><strong>Scientists</strong> need exact numbers, units and the full working.</li></ul>"
                     "<p>A company may also have a <strong>house style</strong>: rules about its fonts, colours and logo that every document must follow.</p>",
             "terms": [term("Audience")], "remember": rem(18)},
            {"type": "quiz", "ask": "You are making a height chart for children aged 6. Which design is best?",
             "options": ["Large text, short labels and one box to type in", "Small text, so everything fits on one screen", "Six decimal places in every result", "A long page of instructions at the top"], "answer": 0, "explain": "Young children need big text and very little to read. Exact decimals and long instructions suit a different audience."},
            {"type": "learn", "title": "Three areas",
             "html": "<p>Do not mix the numbers people type with the formulas. Give each job its own area and a clear label:</p><ul><li><strong>Inputs:</strong> cells the user types in.</li><li><strong>Calculations:</strong> the working.</li><li><strong>Results:</strong> the answers the user wants.</li></ul>"
                     "<p>In a big workbook, each area can have its own sheet. Use the same fill colour for every input cell, so users know where to type.</p>",
             "image": img("inputs-calculations-results", "A sheet split into three labelled areas: inputs that the user types, calculations that hold the formulas, and results that show the answer. An arrow goes from each area to the next"),
             "remember": rem(19)},
            {"type": "quiz", "ask": "In a party planner, which of these is an input?",
             "options": ["The number of guests", "The number of slices needed", "The number of pizzas to buy", "The formula =B4*B5"], "answer": 0, "explain": "The user types the number of guests. The sheet works out the slices and the pizzas from it."},
            {"type": "learn", "title": "Help before they type",
             "html": "<p>You know the <strong>error alert</strong> from data validation. It appears after someone types wrong data. An input message helps them <strong>before</strong> that.</p><!--term-->"
                     "<p>Click <strong>B4</strong> to see one. Then click <strong>B5</strong>, open <strong>Data Validation</strong> and write your own. Allow a <strong>whole number</strong> between <strong>1</strong> and <strong>6</strong>, and tell the user that.</p>",
             "terms": [term("Input message")],
             "sheet": {"cells": party, "open": ["B4", "B5", "B6"], "adv": ["input"], "dv": [{"range": "B4", "type": "whole", "op": "between", "a": 1, "b": 60, "style": "stop", "msg": "Type a whole number from 1 to 60.", "ititle": "Guests", "imsg": "Type a whole number from 1 to 60."}]} | pt,
             "excel": INPUT_BOX,
             "cheat": [{"code": "Data > Data Validation", "say": "Settings, Input Message and Error Alert"}],
             "remember": rem(20)},
            {"type": "quiz", "ask": "When does an input message appear?",
             "options": ["When the user selects the cell", "When the user types wrong data", "When the workbook is saved", "When the sheet is printed"], "answer": 0, "explain": "An input message shows as soon as the cell is selected. The error alert shows after wrong data is typed."},
            {"type": "learn", "title": "Finish with protection",
             "html": "<p>Now put the whole section together. A sheet that is ready for other people has:</p><ul><li>areas with clear labels;</li><li>input messages and validation rules on the inputs;</li><li>notes where something needs explaining;</li><li>unlocked inputs and a protected sheet.</li></ul>",
             "remember": rem(21)},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["The people who use the sheet are its [[audience]].", "A hint before typing is an [[input message]].", "A warning after wrong data is an [[error alert]]."], "extra": ["mixed reference", "external file"],
             "explain": "Know the audience, help them before they type, and stop wrong data after they type."},
            {"type": "code", "title": "Your turn: guide the user",
             "html": "<p>A running club asks new members to type three things. In <strong>B4</strong> they type their age.</p><ol><li>Add a validation rule to <strong>B4</strong>: a whole number between <strong>8</strong> and <strong>90</strong>.</li>"
                     "<li>Give the same cell an <strong>input message</strong> that tells people what to type.</li></ol>",
             "sheet": {"cells": {"A1": "Join the running club", "A3": "TYPE HERE", "A4": "Age", "A5": "Days free each week", "A6": "Best distance (km)"}, "cols": 4, "rows": 8, "bold": ["A1", "A3"], "widths": {"A": 172}, "valid": True, "adv": ["input"], "target": ["B4"]},
             "hint": "Click B4, then Data Validation. Choose Whole number, between, 8 and 90. Fill in the Input message box before you click OK.",
             "checks": [fix(chk("validation", "B4", "B4 allows only whole numbers from 8 to 90", "Not yet: {got}.", is_={"type": "whole", "op": "between", "a": 8, "b": 90})),
                        chk("input_message", "B4", "B4 shows an input message", "{got}.")],
             "solution": ["Validate B4: whole number between 8 and 90", "Input message B4: Age | Type your age in years, from 8 to 90."]},
            {"type": "code", "title": "Your turn: ready for other people",
             "html": "<p>Finish the party planner so that anyone can use it.</p><ol><li>Give <strong>B4:B6</strong> an input message, such as \u201cType a whole number\u201d.</li><li>Unlock only <strong>B4:B6</strong>.</li><li>Protect the sheet.</li></ol>",
             "sheet": {"cells": party, "open": ["B4", "B5", "B6"], "target": ["B4", "B5", "B6"], "adv": ["input", "protect"]} | pt,
             "hint": "Select B4:B6. Open Data Validation, leave Any value, and type an input message. Then use Protection\u2026 and Protect Sheet, in that order.",
             "checks": [chk("input_message", "B4:B6", "B4 to B6 show an input message", "{got}."), unlocked("B4:B6", "B4 to B6"), protected()],
             "solution": ["Input message B4:B6: Type here | Type a whole number.", "Unlock B4:B6", "Protect sheet"]},
        ]})

    # ---------- Lesson 8: Quiz and exam task ----------
    b0, p0 = kayak(False)
    b1, p1 = kayak(True)
    heads = ["A1", "A3", "B3", "C3", "D3", "E3", "A20"]
    phead = ["A1", "B1", "C1", "D1", "E1"]
    out.append({
        "id": "bigger-workbooks-exam-task", "title": "Quiz and Exam Task: Kayak Hire",
        "summary": "Check the whole section with a quiz, then finish a two-sheet workbook for a kayak hire shop.",
        "steps": [
            {"type": "learn", "title": "Section 1 in a nutshell",
             "html": "<ul><li><strong>$A3</strong> locks the column and <strong>B$2</strong> locks the row, so one formula fills a grid.</li><li><strong>=Prices!B2</strong> uses another sheet. A <strong>workbook name</strong> works on all of them.</li>"
                     "<li><strong>Freeze Panes</strong> keeps what is above and to the left of the selected cell.</li><li>Use a <strong>comment</strong> to discuss and a <strong>note</strong> to explain.</li>"
                     "<li><strong>Unlock</strong> the inputs, then <strong>protect</strong> the sheet.</li><li>Design for the <strong>audience</strong>, with <strong>input messages</strong> to guide them.</li></ul>"},
            {"type": "quiz", "ask": "A grid has prices in row 1 and amounts in column B. Which formula in C2 can fill the whole grid?",
             "options": ["=$B2*C$1", "=B$2*$C1", "=$B$2*$C$1", "=B2*C1"], "answer": 0, "explain": "The amounts are always in column B, so $B2. The prices are always in row 1, so C$1."},
            {"type": "quiz", "ask": "A workbook has a sheet called Summer sale. Which formula adds up its cells B2 to B9?",
             "options": ["=SUM('Summer sale'!B2:B9)", "=SUM(Summer sale!B2:B9)", "='SUM(Summer sale'!B2:B9)", "=SUM(\"Summer sale\"!B2:B9)"], "answer": 0, "explain": "The name has a space, so it needs single quotes. The quotes go round the sheet name only."},
            {"type": "quiz", "ask": "You want rows 1 to 4 to stay on the screen, but no columns. Which cell do you click before Freeze Panes?",
             "options": ["A5", "A4", "B5", "E1"], "answer": 0, "explain": "Rows 1 to 4 are above A5, and there is nothing to the left of column A. B5 would freeze column A as well."},
            {"type": "quiz", "ask": "A cell is locked, but you can still type in it. Why?",
             "options": ["The sheet is not protected", "The cell has a note", "The cell holds a formula", "The panes are frozen"], "answer": 0, "explain": "Locked does nothing on its own. The lock works only when the sheet is protected."},
            {"type": "quiz", "ask": "Which tool stops someone deleting a sheet?",
             "options": ["Protect Workbook", "Protect Sheet", "Data Validation", "Unfreeze Panes"], "answer": 0, "explain": "Protect Workbook guards the sheets themselves. Protect Sheet guards the cells on one sheet."},
            {"type": "code", "title": "Exam task, part 1: the formulas",
             "html": "<p><strong>Kayak Hire.</strong> The workbook has two sheets.</p><p>On the <strong>Prices</strong> sheet:</p><ol><li>In <strong>C2:E4</strong>, work out the price for each number of hours. Use <strong>one</strong> formula with mixed references and copy it.</li>"
                     "<li>Name the cell <strong>B6</strong> as <strong>Club_discount</strong>.</li><li>In <strong>B7</strong>, work out the price of a single kayak for 1 hour (C2) after the club discount.</li></ol>"
                     "<p>On the <strong>Bookings</strong> sheet:</p><ol start=\"4\"><li>In <strong>E4:E19</strong>, work out the club price: the full price after the club discount. Use the name.</li><li>In <strong>E20</strong>, add up the club prices.</li></ol>",
             "sheet": sheet(b0, 5, 21, bold=heads, widths=KAYAK_W, fill=True, names=True, adv=["f4"], target=col("E", 4, 20),
                            other={"tab": "Bookings", "name": "Prices", "edit": True, "cells": p0, "bold": phead, "widths": PRICES_W, "target": block("CDE", 2, 4) + ["B6", "B7"]}),
             "hint": "The grid formula is $B2 times C$1. A price after a discount is price*(1-Club_discount). After you name B6, the name works on both sheets.",
             "checks": [two(uses("C2", "$B2", "C$1")), two(grid("C2:E4", [[8, 16, 32], [12, 24, 48], [18, 36, 72]])), named("Club_discount", "Prices!B6"),
                        two(uses_name("B7", "Club_discount")), two(val("B7", 7.2, formula=True, fail="B7 on Prices should show 7.2. It shows {got}.")),
                        uses_name("E4", "Club_discount"), grid("E4:E19", [[round(int(PER[k]) * h * 0.9, 2)] for _, k, h in BOOK]), val("E20", CLUB, formula=True)],
             "solution": ["Go to Prices"] + [f"{c}{r}: =$B{r}*{c}$1" for r in (2, 3, 4) for c in "CDE"] + ["Name B6 as Club_discount", "B7: =C2*(1-Club_discount)", "Go to Bookings"]
                         + [f"E{r}: =D{r}*(1-Club_discount)" for r in range(4, 20)] + ["E20: =SUM(E4:E19)"]},
            {"type": "code", "title": "Exam task, part 2: ready for the shop",
             "html": "<p>The formulas are done. Now get the workbook ready for the shop staff.</p><ol><li>On <strong>Prices</strong>, add a <strong>note</strong> to <strong>B6</strong> that says who gets the discount: <strong>Club members only</strong>.</li>"
                     "<li>On <strong>Bookings</strong>, freeze <strong>rows 1 to 3</strong> and <strong>column A</strong>.</li><li>On <strong>Bookings</strong>, unlock only the cells staff type in: <strong>B4:C19</strong>.</li><li>Protect the <strong>Bookings</strong> sheet.</li></ol>",
             "excel": EXAM_TASK,
             "sheet": sheet(b1, 5, 21, bold=heads, widths=KAYAK_W, adv=["freeze", "notes", "protect"], named={"Club_discount": "Prices!B6"}, open=block("BC", 4, 19), target=block("BC", 4, 19),
                            other={"tab": "Bookings", "name": "Prices", "edit": True, "cells": p1, "bold": phead, "widths": PRICES_W, "target": ["B6"]}),
             "hint": "To freeze rows 1 to 3 and column A, click B4 first. Protect the sheet last, because you cannot unlock cells after that.",
             "checks": [two(note("B6", "note", has="member")), frozen("B4", "Rows 1 to 3 and column A stay on the screen"), unlocked("B4:C19", "B4 to C19"), protected()],
             "solution": ["Go to Prices", "Note on B6: Club members only", "Go to Bookings", "Freeze panes at B4", "Unlock B4:C19", "Protect sheet"]},
            {"type": "learn", "title": "Try it in Excel", "practice": True,
             "html": "<ol><li>Download the practice file below and open it. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>The steps are on the <strong>Task</strong> sheet. Do both parts of the exam task again in Excel.</li>"
                     "<li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> to save (on a Mac, <kbd>Command</kbd> + <kbd>S</kbd>), then compare with the model answer.</li></ol>"},
        ]})
    out[0]["steps"].insert(7, {"type": "learn", "title": "In the exam", "html": "<p>A question may ask you to complete a whole grid with a formula that can be copied. Plan the $ signs before you type: look at the <strong>side</strong> headings, then the <strong>top</strong> headings.</p>", "excel": EXAM_MIXED})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0, 2, 1, 3, 0, 1, 2, 0, 3, 2, 3, 1, 0]


def balance(les_):
    k = 0
    for les in les_:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1


def main():
    data = {"lessons": lessons()}
    balance(data["lessons"])
    used = [t["word"] for les in data["lessons"] for st in les["steps"] for t in st.get("terms", [])]
    said = [r for les in data["lessons"] for st in les["steps"] for r in st.get("remember", [])]
    assert sorted(used) == sorted(T) and sorted(said) == sorted(REM[1:]), "every approved card and Remember sentence is used once"
    for les in data["lessons"]:
        for st in les["steps"]:
            assert st.get("html", "").count("<!--term-->") == len(st.get("terms", [])), (les["id"], st.get("title"))
    (XC / "section-1.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote section-1.json", sum(len(x["steps"]) for x in data["lessons"]), "steps")


if __name__ == "__main__":
    main()
