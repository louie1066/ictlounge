"""Draws the SVG diagrams for Excel for IGCSE ICT into images/excel-igcse/.

Run:  python3 scripts/make_excel_igcse_diagrams.py
Same look as the Excel Basic diagrams (scripts/make_excel_diagrams.py): white background, Arial text, thick lines, 640 x 480,
text 17px or larger. Pictures of Excel are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, GREEN, AMBER, RED, svg, text, box, arrow  # noqa: E402
from make_excel_diagrams import grid, t, XL, GREY_BOX  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "excel-igcse"
OUT.mkdir(parents=True, exist_ok=True)


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def section_1():
    # Course page picture (480 x 340): a model, inputs feed a formula that gives a result
    g, cb = grid(30, 70, 2, 3, cw=120, rh=44, hw=44, hh=32, size=21,
                 cells={"A1": t("Price"), "B1": t("4", "right"), "A2": t("Sold"), "B2": t("30", "right"), "A3": t("Income", bold=True), "B3": t("120", "right", True)}, sel="B3")
    parts = [text(240, 38, "A spreadsheet model", size=24, bold=True), *g,
             box(352, 84, 112, 56, AMBER, rx=10, sw=2), text(408, 108, "What if", size=20, bold=True), text(408, 130, "price is 5?", size=18),
             arrow("M350 112H322", color=AMBER[1], width=4),
             box(352, 176, 112, 56, GREEN, rx=10, sw=2), text(408, 200, "Income", size=20, bold=True), text(408, 222, "is now 150", size=18),
             arrow("M408 142V172", color=GREEN[1], width=4),
             box(30, 270, 424, 48, BLUE, rx=10, sw=2), text(242, 302, "Change a number. The results change.", size=20, bold=True)]
    write("section-1-spreadsheet-models.svg", svg("A small spreadsheet with a price of 4, 30 tickets sold and an income of 120, and a note that asking what if the price is 5 gives an income of 150", parts, h=340, w=480))

    # 1. What a model is: inputs -> formula -> results
    parts = [text(320, 40, "A model: inputs, a formula, results", size=26, bold=True),
             box(30, 90, 170, 150, BLUE, rx=12), text(115, 126, "Inputs", size=24, bold=True),
             text(115, 164, "Price: 4", size=21), text(115, 196, "Sold: 30", size=21), text(115, 226, "you can change", size=17),
             arrow("M204 165H240", color=LINE),
             box(244, 110, 152, 110, AMBER, rx=12), text(320, 146, "Formula", size=24, bold=True), text(320, 184, "=B1*B2", size=24, bold=True, mono=True), text(320, 208, "price x sold", size=17),
             arrow("M400 165H436", color=LINE),
             box(440, 90, 170, 150, GREEN, rx=12), text(525, 126, "Result", size=24, bold=True), text(525, 170, "Income:", size=21), text(525, 202, "120", size=30, bold=True),
             box(30, 280, 580, 76, AMBER, rx=12, sw=2), text(320, 314, "What if the price is 5?", size=23, bold=True),
             text(320, 344, "Change the input to 5. The result becomes 150.", size=20),
             box(30, 380, 580, 70, GREEN, rx=12, sw=2), text(320, 412, "The formulas stay the same.", size=22, bold=True),
             text(320, 440, "Only the numbers you change are different.", size=20)]
    write("model-what-if.svg", svg("A model drawn as three boxes: inputs (a price of 4 and 30 sold), a formula (price times sold), and a result (an income of 120). Below, a what-if: changing the price to 5 makes the income 150", parts))

    # 2. Order of operations
    parts = [text(320, 38, "The order Excel works in", size=26, bold=True)]
    rows = [("1", "Brackets ( )", BLUE), ("2", "Powers ^", GREEN), ("3", "Multiply * and divide /", AMBER), ("4", "Add + and subtract -", RED)]
    for k, (n, label, col) in enumerate(rows):
        y = 64 + k * 56
        parts += [box(30, y, 580, 46, col, rx=10, sw=2), text(62, y + 32, n, size=24, bold=True), text(100, y + 32, label, size=22, bold=True, anchor="start")]
    parts += [text(320, 306, "Same level? Work from left to right.", size=20, bold=True, fill=LINE),
              box(30, 326, 580, 128, GREY_BOX, rx=12, sw=2), text(320, 360, "=2+3*2^2", size=26, bold=True, mono=True),
              text(320, 394, "2^2 is 4, then 3*4 is 12, then 2+12 is 14", size=20),
              text(320, 428, "BIDMAS: Brackets, Indices, Division and Multiplication,", size=17, fill=LINE),
              text(320, 448, "Addition and Subtraction", size=17, fill=LINE)]
    write("order-of-operations-bidmas.svg", svg("The order Excel works in: brackets first, then powers, then multiply and divide, then add and subtract, working left to right at the same level. The example =2+3*2^2 gives 14", parts))

    # 3. Lock a value with $ (absolute reference)
    g, cb = grid(30, 60, 3, 6, cw=92, rh=38, hw=40, hh=32, size=20,
                 cells={"A1": t("Rate"), "B1": t("0.8", "right", True), "A3": t("Item", bold=True), "B3": t("Price", "right", True), "C3": t("Sale", "right", True),
                        "A4": t("Pens"), "B4": t("20", "right"), "C4": t("16", "right"), "A5": t("Ruler"), "B5": t("30", "right"), "C5": t("24", "right"),
                        "A6": t("Bag"), "B6": t("50", "right"), "C6": t("40", "right")}, sel="B1")
    parts = [text(320, 38, "Lock the rate with $", size=26, bold=True), *g,
             box(410, 150, 210, 140, AMBER, rx=12), text(515, 180, "Column C formulas", size=19, bold=True),
             text(515, 213, "=B4*$B$1", size=21, mono=True, bold=True), text(515, 243, "=B5*$B$1", size=21, mono=True, bold=True), text(515, 273, "=B6*$B$1", size=21, mono=True, bold=True),
             text(515, 96, "$B$1 stays put", size=19, bold=True, fill=XL), arrow("M268 112H400", color=XL, width=4),
             box(30, 346, 590, 112, GREEN, rx=12, sw=2), text(325, 382, "$ locks the column and the row.", size=22, bold=True),
             text(325, 414, "B1 never moves, but B4 becomes B5, then B6.", size=20), text(325, 442, "Press F4 after typing B1 to add the $ signs.", size=18)]
    write("lock-the-rate.svg", svg("A small sheet with a rate of 0.8 in B1 and three prices. The sale formulas in column C are =B4*$B$1, =B5*$B$1 and =B6*$B$1, so the rate cell stays the same when the formula is copied down", parts))

    # 4. Insert a row
    before, _ = grid(24, 70, 2, 5, cw=100, rh=40, hw=40, hh=30, size=19, sel=None,
                     cells={"A1": t("Item", bold=True), "B1": t("Qty", "right", True), "A2": t("Pens"), "B2": t("5", "right"), "A3": t("Ruler"), "B3": t("2", "right"),
                            "A4": t("Paper"), "B4": t("4", "right"), "A5": t("Total", bold=True), "B5": t("11", "right", True)}, shade_row=3)
    after, _ = grid(344, 70, 2, 6, cw=100, rh=40, hw=40, hh=30, size=19, sel=None,
                    cells={"A1": t("Item", bold=True), "B1": t("Qty", "right", True), "A2": t("Pens"), "B2": t("5", "right"), "A4": t("Ruler"), "B4": t("2", "right"),
                           "A5": t("Paper"), "B5": t("4", "right"), "A6": t("Total", bold=True), "B6": t("11", "right", True)}, shade_row=3)
    parts = [text(320, 36, "Insert a row above row 3", size=26, bold=True), text(124, 62, "Before", size=20, bold=True), text(444, 62, "After", size=20, bold=True),
             *before, *after, arrow("M290 190H330", color=XL, width=5),
             box(24, 354, 270, 60, GREY_BOX, rx=10, sw=2), text(159, 378, "Total in B5:", size=18), text(159, 404, "=SUM(B2:B4)", size=20, mono=True, bold=True),
             box(344, 354, 272, 60, GREEN, rx=10, sw=2), text(480, 378, "Total now in B6:", size=18), text(480, 404, "=SUM(B2:B5)", size=20, mono=True, bold=True),
             text(320, 444, "The new row is blank. Formulas follow their cells.", size=21, bold=True),
             text(320, 470, "The total's range grows to include the new row.", size=19)]
    write("insert-a-row.svg", svg("A list with Pens, Ruler and Paper and a total of =SUM(B2:B4) in B5. After inserting a row above row 3 there is a blank row 3, Ruler and Paper move down, and the total moves to B6 with the formula =SUM(B2:B5)", parts))

    # 5. Delete a column, and Delete vs the Delete key
    before, _ = grid(24, 66, 4, 3, cw=70, rh=40, hw=36, hh=30, size=18, sel=None,
                     cells={"A1": t("Name", bold=True), "B1": t("T1", "right", True), "C1": t("Note", "right", True), "D1": t("T2", "right", True),
                            "A2": t("Ali"), "B2": t("7", "right"), "C2": t("late", "right"), "D2": t("9", "right")}, shade_col="C")
    after, _ = grid(384, 66, 3, 3, cw=70, rh=40, hw=36, hh=30, size=18, sel=None,
                    cells={"A1": t("Name", bold=True), "B1": t("T1", "right", True), "C1": t("T2", "right", True),
                           "A2": t("Ali"), "B2": t("7", "right"), "C2": t("9", "right")})
    parts = [text(320, 36, "Delete column C", size=26, bold=True), text(150, 60, "Before", size=18, bold=True), text(504, 60, "After", size=18, bold=True),
             *before, *after, arrow("M346 142H378", color=XL, width=5),
             box(24, 232, 590, 96, GREEN, rx=12, sw=2), text(319, 266, "Delete removes the cells and closes the gap.", size=22, bold=True),
             text(319, 300, "Cells on the right move left. Their formulas are fixed for you.", size=19),
             box(24, 344, 590, 110, AMBER, rx=12, sw=2), text(319, 378, "The Delete key is different.", size=22, bold=True),
             text(319, 410, "It only clears what is inside the cells.", size=20), text(319, 438, "The gap stays, and nothing moves.", size=20)]
    write("delete-a-column.svg", svg("A table with columns Name, T1, Note and T2. After deleting the Note column, T2 moves left into column C and the gap closes. A note says the Delete key only clears what is inside the cells", parts))

    # 6. CSV vs xlsx
    parts = [text(320, 36, "CSV file or Excel workbook?", size=26, bold=True),
             box(24, 70, 250, 290, GREY_BOX, rx=12, sw=3), text(149, 104, "SALES.CSV", size=24, bold=True, mono=True),
             text(40, 150, "Item,Qty,Price", size=20, mono=True, anchor="start"), text(40, 184, "Pens,5,0.8", size=20, mono=True, anchor="start"),
             text(40, 218, "Ruler,2,1.5", size=20, mono=True, anchor="start"), text(40, 252, "Paper,4,2", size=20, mono=True, anchor="start"),
             text(149, 300, "Plain text, commas", size=18, bold=True), text(149, 326, "Values only", size=18, bold=True),
             arrow("M280 215H356", color=XL, width=6), text(318, 196, "Save As", size=18, bold=True, fill=XL), text(318, 244, ".xlsx", size=20, bold=True, fill=XL, mono=True),
             box(362, 70, 254, 290, GREEN, rx=12, sw=3), text(489, 104, "SALES.xlsx", size=24, bold=True, mono=True),
             text(489, 146, "Formulas", size=21, bold=True), text(489, 178, "Colours and formats", size=21, bold=True), text(489, 210, "Column widths", size=21, bold=True),
             text(489, 242, "Many sheets", size=21, bold=True), text(489, 300, "An Excel workbook", size=18, bold=True), text(489, 326, "Keeps all your work", size=18, bold=True),
             box(24, 384, 592, 70, AMBER, rx=12, sw=2), text(320, 416, "Open the CSV, then Save As .xlsx", size=22, bold=True), text(320, 442, "before you add formulas or formatting.", size=20)]
    write("csv-vs-xlsx.svg", svg("A CSV file shown as plain text lines with commas, and an arrow labelled Save As .xlsx to an Excel workbook that keeps formulas, colours, column widths and many sheets", parts))

    # 7. Check the data cell by cell
    parts = [text(320, 36, "Check every cell against the original", size=26, bold=True),
             box(24, 62, 270, 230, GREY_BOX, rx=12, sw=3), text(159, 96, "The question paper", size=21, bold=True),
             text(48, 140, "Sally", size=22, anchor="start"), text(240, 140, "12", size=22, anchor="end"), text(48, 178, "Omar", size=22, anchor="start"), text(240, 178, "9", size=22, anchor="end"),
             text(48, 216, "Mei Ling", size=22, anchor="start"), text(240, 216, "15", size=22, anchor="end"), text(48, 254, "Tomas", size=22, anchor="start"), text(240, 254, "7", size=22, anchor="end"),
             box(346, 62, 270, 230, WHITE_BOX if False else ("#ffffff", "#475569"), rx=12, sw=3), text(481, 96, "What you typed", size=21, bold=True),
             box(360, 118, 242, 34, RED, rx=6, sw=2), text(372, 142, "Sallly", size=22, anchor="start", bold=True), text(590, 142, "12", size=22, anchor="end"),
             text(372, 178, "Omar", size=22, anchor="start"), text(590, 178, "9", size=22, anchor="end"),
             text(372, 216, "Mei Ling", size=22, anchor="start"), box(540, 194, 62, 34, RED, rx=6, sw=2), text(590, 216, "51", size=22, anchor="end", bold=True),
             text(372, 254, "Tomas", size=22, anchor="start"), text(590, 254, "7", size=22, anchor="end"),
             text(320, 190, "vs", size=20, bold=True, fill=LINE),
             box(24, 312, 592, 142, AMBER, rx=12, sw=2), text(320, 346, "Two mistakes: an extra letter and two digits swapped.", size=21, bold=True),
             text(320, 380, "Proofread: point at each cell and each number", size=20), text(320, 408, "in the original. Do not trust a quick look.", size=20),
             text(320, 440, "Exam marks go to exact data.", size=20, bold=True, fill=RED[1])]
    write("check-every-cell.svg", svg("The data from a question paper beside the data a student typed. Sally was typed as Sallly and 15 was typed as 51, both marked in red as mistakes to find by proofreading cell by cell", parts))


def section_2():
    # Course page picture (480 x 340): a name stands for a cell
    g, cb = grid(30, 78, 2, 3, cw=120, rh=44, hw=44, hh=32, size=21,
                 cells={"A1": t("Tax rate"), "B1": t("0.2", "right", True), "A2": t("Price"), "B2": t("50", "right"), "A3": t("Tax", bold=True), "B3": t("10", "right", True)}, sel="B1")
    parts = [text(240, 38, "Give a cell a name", size=24, bold=True), *g,
             box(344, 84, 110, 60, GREEN, rx=10, sw=2), text(399, 108, "Name Box", size=18, bold=True), text(399, 132, "Rate", size=22, bold=True),
             arrow("M342 114H300", color=XL, width=4),
             box(30, 262, 424, 58, BLUE, rx=10, sw=2), text(242, 288, "=B2*Rate", size=26, bold=True, mono=True), text(242, 312, "Easy to read", size=18)]
    write("section-2-named-cells-and-ranges.svg", svg("A small sheet with a tax rate of 0.2 in B1. The Name Box shows the name Rate, and the formula =B2*Rate is easy to read", parts, h=340, w=480))

    # 1. Why name a cell
    parts = [text(320, 38, "A name says what the cell holds", size=26, bold=True),
             box(24, 70, 280, 190, RED, rx=12, sw=3), text(164, 104, "Cell reference", size=22, bold=True),
             text(164, 160, "=B4*B1", size=32, mono=True, bold=True), text(164, 206, "What is B1?", size=22), text(164, 236, "You have to go and look.", size=18),
             box(336, 70, 280, 190, GREEN, rx=12, sw=3), text(476, 104, "Name", size=22, bold=True),
             text(476, 160, "=B4*Rate", size=32, mono=True, bold=True), text(476, 206, "Price times the rate.", size=22), text(476, 236, "The formula explains itself.", size=18),
             box(24, 286, 592, 168, AMBER, rx=12, sw=2), text(320, 322, "B1 has been given the name Rate.", size=22, bold=True),
             text(320, 356, "The name works like $B$1: it always points", size=20), text(320, 384, "at the same cell, even when you copy the formula.", size=20),
             text(320, 424, "Pick a name that says what is inside.", size=20, bold=True)]
    write("why-name-a-cell.svg", svg("Two versions of the same tax formula. =B4*B1 needs you to look at B1 to find out what it is. =B4*Rate says what the cell holds, because B1 has been given the name Rate", parts))

    # 2. Valid names
    parts = [text(320, 38, "Which names does Excel accept?", size=26, bold=True)]
    rows = [("Tax_rate", True, "Starts with a letter, no spaces"), ("Pocket_money", True, "Underscore, no space"),
            ("Tax rate", False, "A space is not allowed"), ("3Rate", False, "Cannot start with a number"), ("B3", False, "Looks like a cell")]
    for k, (nm, ok, why) in enumerate(rows):
        y = 62 + k * 62
        col = GREEN if ok else RED
        parts += [box(24, y, 592, 52, col, rx=10, sw=2), text(40, y + 35, nm, size=24, bold=True, mono=True, anchor="start"),
                  text(250, y + 35, "Valid" if ok else "Not valid", size=21, bold=True, anchor="start"), text(366, y + 35, why, size=17, anchor="start")]
    parts += [box(24, 382, 592, 74, AMBER, rx=12, sw=2), text(320, 414, "Capitals do not matter: Rate and RATE are the same name.", size=20, bold=True),
              text(320, 442, "Keep it short, and say what is inside.", size=19)]
    write("valid-names.svg", svg("A table of names. Tax_rate and Pocket_money are valid. Tax rate is not valid because it has a space, 3Rate is not valid because it starts with a number, and B3 is not valid because it looks like a cell", parts))

    # 3. Name Box steps
    steps = [("1", "Select the cell", "Click B1"), ("2", "Type the name", "Price, in Name Box"), ("3", "Press Enter", "The name is made")]
    parts = [text(320, 38, "Name a cell with the Name Box", size=26, bold=True)]
    for k, (n, a, b) in enumerate(steps):
        x = 24 + k * 204
        parts += [box(x, 66, 184, 150, BLUE, rx=12, sw=3), text(x + 92, 102, n, size=28, bold=True), text(x + 92, 140, a, size=21, bold=True), text(x + 92, 172, b, size=18)]
        if k < 2:
            parts.append(arrow(f"M{x + 186} 140H{x + 202}", color=LINE))
    parts += [box(24, 250, 592, 56, WHITE_FILL, rx=8, sw=3) if False else box(24, 250, 592, 56, ("#ffffff", "#475569"), rx=8, sw=3),
              box(36, 260, 110, 36, ("#f1f5f9", "#94a3b8"), rx=6, sw=2), text(91, 286, "Price", size=22, bold=True),
              text(170, 286, "=", size=22, anchor="start"), text(200, 286, "fx", size=20, anchor="start", italic=True), text(250, 286, "4", size=22, anchor="start"),
              box(24, 330, 592, 124, GREEN, rx=12, sw=2), text(320, 366, "Now the Name Box shows Price whenever B1 is selected.", size=21, bold=True),
              text(320, 400, "Type Price in the Name Box later,", size=20), text(320, 428, "and Excel takes you back to B1.", size=20)]
    write("name-box-steps.svg", svg("Three steps: click the cell B1, click the Name Box and type Price, then press Enter. Afterwards the Name Box shows Price whenever B1 is selected", parts))

    # 4. Define Name box
    parts = [text(320, 38, "Formulas > Define Name", size=26, bold=True),
             box(70, 64, 500, 300, ("#ffffff", "#475569"), rx=10, sw=3), box(70, 64, 500, 44, ("#e2e8f0", "#475569"), rx=10, sw=3), text(100, 94, "New Name", size=22, bold=True, anchor="start"),
             text(96, 148, "Name:", size=22, anchor="start", bold=True), box(210, 124, 330, 40, ("#f8fafc", "#94a3b8"), rx=6, sw=2), text(224, 152, "Price", size=22, anchor="start"),
             text(96, 214, "Refers to:", size=22, anchor="start", bold=True), box(210, 190, 330, 40, ("#f8fafc", "#94a3b8"), rx=6, sw=2), text(224, 218, "=Sheet1!$B$1", size=22, anchor="start", mono=True),
             box(330, 300, 90, 44, GREEN, rx=8, sw=2), text(375, 330, "OK", size=22, bold=True), box(440, 300, 100, 44, GREY_BOX, rx=8, sw=2), text(490, 330, "Cancel", size=22, bold=True),
             box(24, 386, 592, 70, AMBER, rx=12, sw=2), text(320, 418, "Refers to shows the cells the name stands for.", size=21, bold=True),
             text(320, 444, "The $ signs mean it always points at B1.", size=19)]
    write("define-name-box.svg", svg("The Define Name box with Name set to Price and Refers to set to =Sheet1!$B$1. The Refers to line shows the cell the name stands for", parts))

    # 5. Name Manager
    parts = [text(320, 38, "Formulas > Name Manager", size=26, bold=True),
             box(24, 64, 592, 250, ("#ffffff", "#475569"), rx=10, sw=3), box(24, 64, 592, 44, ("#e2e8f0", "#475569"), rx=10, sw=3),
             text(44, 94, "Name", size=21, bold=True, anchor="start"), text(214, 94, "Refers to", size=21, bold=True, anchor="start"),
             box(34, 120, 572, 46, BLUE, rx=6, sw=2), text(44, 151, "Price", size=22, anchor="start", mono=True), text(214, 151, "=Sheet1!$B$1", size=22, anchor="start", mono=True),
             text(44, 207, "Sold", size=22, anchor="start", mono=True), text(214, 207, "=Sheet1!$B$4:$B$8", size=22, anchor="start", mono=True),
             box(300, 262, 90, 40, GREY_BOX, rx=8, sw=2), text(345, 290, "New", size=20, bold=True), box(404, 262, 90, 40, GREY_BOX, rx=8, sw=2), text(449, 290, "Edit", size=20, bold=True),
             box(508, 262, 98, 40, RED, rx=8, sw=2), text(557, 290, "Delete", size=20, bold=True),
             box(24, 338, 592, 118, AMBER, rx=12, sw=2), text(320, 374, "Change or delete a name here.", size=22, bold=True),
             text(320, 408, "The Name Box cannot do this: it can only make", size=19), text(320, 434, "a name or go to one.", size=19)]
    write("name-manager-list.svg", svg("The Name Manager with two names. Price refers to =Sheet1!$B$1 and Sold refers to =Sheet1!$B$4:$B$8. Buttons beside the list say New, Edit and Delete", parts))

    # 6. Named range
    g, cb = grid(40, 62, 2, 6, cw=110, rh=40, hw=40, hh=30, size=19,
                 cells={"A1": t("Day", bold=True), "B1": t("Sold", "right", True), "A2": t("Mon"), "B2": t("6", "right"), "A3": t("Tue"), "B3": t("9", "right"),
                        "A4": t("Wed"), "B4": t("4", "right"), "A5": t("Thu"), "B5": t("7", "right"), "A6": t("Fri"), "B6": t("5", "right")}, sel=None)
    bx, by, bw, bh = cb("B2")
    _, ey, _, eh = cb("B6")
    parts = [text(320, 36, "A range with one name", size=26, bold=True), *g,
             f'<rect x="{bx - 3}" y="{by - 3}" width="{bw + 6}" height="{ey + eh - by + 6}" rx="6" fill="none" stroke="{XL}" stroke-width="5"/>',
             arrow(f"M326 {by + 80}H{bx + bw + 10}", color=XL, width=4),
             box(330, 100, 286, 120, GREEN, rx=12, sw=3), text(473, 136, "Sold = B2:B6", size=24, bold=True, mono=True),
             text(473, 172, "=SUM(Sold)", size=26, bold=True, mono=True), text(473, 204, "gives 31", size=21),
             box(330, 244, 286, 70, AMBER, rx=12, sw=2), text(473, 276, "Leave out the heading", size=19, bold=True), text(473, 300, "and any total", size=19, bold=True),
             box(24, 372, 592, 82, BLUE, rx=12, sw=2), text(320, 406, "Select the whole range first,", size=21, bold=True), text(320, 436, "then type the name in the Name Box.", size=21, bold=True)]
    write("named-range.svg", svg("A column of five numbers from B2 to B6 with a bracket around them labelled Sold. The formula =SUM(Sold) is the same as =SUM(B2:B6) and gives 31", parts))

    # 7. Name errors
    parts = [text(320, 38, "Two errors to know", size=26, bold=True),
             box(24, 66, 292, 230, AMBER, rx=12, sw=3), text(170, 100, "#NAME?", size=30, bold=True, fill=RED[1], mono=True),
             text(170, 144, "=B5*Rte", size=26, mono=True, bold=True), text(170, 188, "Excel does not know", size=20), text(170, 214, "the word Rte.", size=20),
             text(170, 258, "Check the spelling.", size=20, bold=True),
             box(324, 66, 292, 230, RED, rx=12, sw=3), text(470, 100, "#REF!", size=30, bold=True, fill=RED[1], mono=True),
             text(470, 144, "=B4*Rate", size=26, mono=True, bold=True), text(470, 188, "The cells Rate stood", size=20), text(470, 214, "for were deleted.", size=20),
             text(470, 258, "Undo brings them back.", size=20, bold=True),
             box(24, 322, 592, 132, GREEN, rx=12, sw=2), text(320, 358, "Inserting a row does not break a name.", size=22, bold=True),
             text(320, 392, "The name moves with its cells, and a range", size=20), text(320, 420, "grows if the new row is inside it.", size=20)]
    write("name-errors.svg", svg("Two errors. =B5*Rte shows #NAME? because the name is spelt Rate. =B4*Rate shows #REF! after the cells that Rate stood for were deleted", parts))


def section_3():
    # Course page picture (480 x 340): ROUND and COUNTIF
    g, cb = grid(30, 70, 2, 3, cw=110, rh=44, hw=44, hh=32, size=21,
                 cells={"A1": t("Cost"), "B1": t("2.988", "right"), "A2": t("Rounded", bold=True), "B2": t("2.99", "right", True), "A3": t("Fiction", bold=True), "B3": t("5", "right", True)}, sel="B2")
    parts = [text(240, 38, "Round it. Count it.", size=24, bold=True), *g,
             box(352, 90, 112, 60, BLUE, rx=10, sw=2), text(408, 116, "ROUND", size=20, bold=True), text(408, 140, "2 places", size=18),
             arrow("M350 130L304 164", color=XL, width=4),
             box(352, 176, 112, 60, GREEN, rx=10, sw=2), text(408, 202, "COUNTIF", size=20, bold=True), text(408, 226, "Fiction", size=18),
             arrow("M350 210L304 212", color=XL, width=4),
             box(30, 262, 434, 58, AMBER, rx=10, sw=2), text(247, 288, "=ROUND(B1,2)", size=24, bold=True, mono=True), text(247, 312, "2.988 becomes 2.99", size=18)]
    write("section-3-rounding-and-counting.svg", svg("A small sheet with a cost of 2.988 that ROUND turns into 2.99, and a COUNTIF that counts 5 fiction books", parts, h=340, w=480))

    # 1. INT always goes down (to the left on a number line)
    def line(y, ticks, dot, label_dot, label_res, res_x):
        out = [f'<path d="M60 {y}H590" stroke="{LINE}" stroke-width="4"/>']
        for x, lab in ticks:
            out += [f'<path d="M{x} {y - 12}V{y + 12}" stroke="{LINE}" stroke-width="4"/>', text(x, y + 42, lab, size=24, bold=True)]
        out += [f'<circle cx="{dot}" cy="{y}" r="11" fill="{AMBER[1]}"/>', text(dot, y - 26, label_dot, size=22, bold=True, fill=AMBER[1]),
                arrow(f"M{dot - 16} {y - 4}H{res_x + 10}", color=XL, width=5),
                box(res_x - 6, y - 78, 0, 0, GREEN) if False else "",
                text(res_x + 6, y - 58, label_res, size=21, bold=True, anchor="start", fill=XL)]
        return out
    parts = [text(320, 38, "INT goes down to the whole number", size=26, bold=True),
             *line(130, [(100, "7"), (320, "8"), (540, "9")], 518, "8.9", "INT(8.9) = 8", 320),
             *line(290, [(100, "-10"), (320, "-9"), (540, "-8")], 496, "-8.2", "INT(-8.2) = -9", 320),
             box(24, 372, 592, 88, AMBER, rx=12, sw=2), text(320, 406, "Down means towards the smaller number: to the left.", size=21, bold=True),
             text(320, 440, "For a negative number, that is away from zero.", size=20)]
    write("int-number-line.svg", svg("Two number lines. 8.9 sits between 8 and 9 and INT moves it left to 8. -8.2 sits between -9 and -8 and INT moves it left to -9, because INT always goes down", parts))

    # 2. ROUND and digits
    rows = [("0", "2", "a whole number"), ("1", "2.1", "one decimal place"), ("2", "2.15", "two decimal places")]
    parts = [text(320, 38, "ROUND(2.149, digits)", size=28, bold=True, mono=True)]
    for k, (d, res, say) in enumerate(rows):
        y = 64 + k * 82
        parts += [box(24, y, 592, 70, BLUE, rx=10, sw=2), text(44, y + 44, "digits " + d, size=24, bold=True, anchor="start", mono=True),
                  text(250, y + 44, "gives", size=21, anchor="start"), text(330, y + 46, res, size=30, bold=True, anchor="start", mono=True), text(450, y + 44, say, size=18, anchor="start")]
    parts += [box(24, 322, 592, 134, AMBER, rx=12, sw=2), text(320, 358, "Look at the digit after the last one you keep.", size=21, bold=True),
              text(320, 392, "5 or more: round up.  4 or less: stay.", size=22, bold=True, fill=RED[1]),
              text(320, 428, "ROUND(2.15, 1) is 2.2.  ROUND(2.149, 1) is 2.1.", size=18, mono=True)]
    write("round-digits.svg", svg("ROUND of 2.149 with digits 0 gives 2, with digits 1 gives 2.1 and with digits 2 gives 2.15. The digit after the last one you keep decides: 5 or more rounds up, 4 or less stays", parts))

    # 3. A number format only changes how it looks; ROUND changes the value
    def panel(x, title, shown, bar, col):
        return [box(x, 66, 292, 250, col, rx=12, sw=3), text(x + 146, 100, title, size=22, bold=True),
                box(x + 16, 120, 260, 40, ("#ffffff", "#475569"), rx=6, sw=2), text(x + 28, 148, "fx", size=20, italic=True, anchor="start"), text(x + 66, 148, bar, size=20, mono=True, anchor="start"),
                box(x + 76, 184, 140, 52, ("#ffffff", XL), rx=4, sw=4), text(x + 206, 220, shown, size=26, bold=True, anchor="end"),
                text(x + 146, 276, "=B1*10 shows", size=19), text(x + 146, 304, "21.49" if shown == "2.1" and "ROUND" not in bar else "21", size=24, bold=True, mono=True)]
    parts = [text(320, 38, "Look or value?", size=26, bold=True),
             *panel(24, "Decrease Decimal", "2.1", "2.149", AMBER), *panel(324, "ROUND", "2.1", "=ROUND(2.149,1)", GREEN)]
    parts[-1] = parts[-1]
    parts += [box(24, 336, 592, 120, BLUE, rx=12, sw=2), text(320, 372, "Decrease Decimal changes how the number looks.", size=21, bold=True),
              text(320, 404, "The real value is still 2.149.", size=20), text(320, 436, "ROUND changes the real value to 2.1.", size=20, bold=True)]
    write("display-vs-real.svg", svg("Two cells that both show 2.1. After Decrease Decimal the formula bar still holds 2.149, so a formula that multiplies the cell by 10 gives 21.49. After ROUND the cell holds 2.1, so the same formula gives 21", parts))

    # 4. Negative digits
    parts = [text(320, 38, "ROUND(4567, digits)", size=28, bold=True, mono=True)]
    cols = [("4", "thousands", "-3"), ("5", "hundreds", "-2"), ("6", "tens", "-1"), ("7", "ones", "0")]
    for k, (dg, nm, d) in enumerate(cols):
        x = 40 + k * 140
        parts += [box(x, 62, 124, 96, BLUE, rx=10, sw=2), text(x + 62, 118, dg, size=48, bold=True, mono=True), text(x + 62, 148, nm, size=19),
                  text(x + 62, 190, "digits " + d, size=20, bold=True, mono=True)]
    res = [("-1", "4570", "nearest 10"), ("-2", "4600", "nearest 100"), ("-3", "5000", "nearest 1000")]
    for k, (d, r, say) in enumerate(res):
        y = 222 + k * 66
        parts += [box(24, y, 592, 56, GREEN, rx=10, sw=2), text(44, y + 37, "ROUND(4567," + d + ")", size=22, bold=True, mono=True, anchor="start"),
                  text(300, y + 37, "=", size=22, anchor="start"), text(334, y + 38, r, size=26, bold=True, mono=True, anchor="start"), text(460, y + 37, say, size=19, anchor="start")]
    parts += [box(24, 424, 592, 40, AMBER, rx=10, sw=2), text(320, 452, "Minus digits round to the left of the decimal point.", size=19, bold=True)]
    write("round-negative-digits.svg", svg("The number 4567 with its digits labelled thousands, hundreds, tens and ones, matching ROUND digits of -3, -2, -1 and 0. ROUND(4567,-1) gives 4570, ROUND(4567,-2) gives 4600 and ROUND(4567,-3) gives 5000", parts))

    # 5. COUNT and COUNTA
    cells = {"A1": t("Name", bold=True), "B1": t("Score", "right", True)}
    data = [("Ali", "8"), ("Bea", "Absent"), ("Cy", "6"), ("Dee", ""), ("Eli", "9"), ("Fay", "Absent"), ("Gus", "7")]
    for k, (n, v) in enumerate(data, 2):
        cells[f"A{k}"] = t(n)
        if v:
            cells[f"B{k}"] = t(v, "right")
    g, cb = grid(24, 60, 2, 8, cw=100, rh=36, hw=36, hh=28, size=19, cells=cells, sel=None)
    parts = [text(320, 36, "What each function counts", size=26, bold=True), *g]
    for k, (n, v) in enumerate(data, 2):
        bx, by, bw, bh = cb(f"B{k}")
        if v and v != "Absent":
            parts.append(f'<rect x="{bx + 2}" y="{by + 2}" width="{bw - 4}" height="{bh - 4}" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>')
        elif v:
            parts.append(f'<rect x="{bx + 2}" y="{by + 2}" width="{bw - 4}" height="{bh - 4}" fill="none" stroke="{AMBER[1]}" stroke-width="4" stroke-dasharray="8 5"/>')
    parts += [box(300, 66, 316, 110, GREEN, rx=12, sw=3), text(458, 100, "COUNT = 4", size=26, bold=True, mono=True), text(458, 130, "Numbers only (green)", size=19), text(458, 156, "8, 6, 9 and 7", size=19),
              box(300, 192, 316, 110, AMBER, rx=12, sw=3), text(458, 226, "COUNTA = 6", size=26, bold=True, mono=True), text(458, 256, "Numbers and text (green", size=19), text(458, 282, "and dashed amber)", size=19),
              box(300, 318, 316, 92, BLUE, rx=12, sw=3), text(458, 352, "COUNTA - COUNT = 2", size=22, bold=True, mono=True), text(458, 384, "the text cells", size=19),
              box(24, 416, 592, 50, GREY_BOX, rx=10, sw=2), text(320, 448, "The empty cell in B5 is not counted by either.", size=20, bold=True)]
    write("count-vs-counta.svg", svg("A column of seven scores. Four are numbers, two say Absent and one is empty. COUNT counts the four numbers, COUNTA counts the four numbers and the two Absent cells, which is six, and neither counts the empty cell", parts))

    # 6. COUNTIF: two parts
    parts = [text(320, 38, "COUNTIF has two parts", size=26, bold=True),
             text(60, 120, '=COUNTIF(B2:B9,"Fiction")', size=36, mono=True, bold=True, anchor="start"),
             f'<path d="M254 140H362" stroke="{XL}" stroke-width="6"/>', f'<path d="M384 140H578" stroke="{AMBER[1]}" stroke-width="6"/>',
             box(70, 170, 260, 130, GREEN, rx=12, sw=3), text(200, 208, "1. The range", size=23, bold=True), text(200, 244, "B2:B9", size=26, bold=True, mono=True), text(200, 280, "Where to look", size=20),
             box(350, 170, 260, 130, AMBER, rx=12, sw=3), text(480, 208, "2. The criteria", size=23, bold=True), text(480, 244, '"Fiction"', size=26, bold=True, mono=True), text(480, 280, "What to count", size=20),
             box(24, 330, 592, 126, BLUE, rx=12, sw=2), text(320, 366, "COUNTIF counts the cells in the range", size=21, bold=True),
             text(320, 398, "that match the criteria.", size=21, bold=True), text(320, 438, "It does not add up the numbers.", size=19)]
    write("countif-two-parts.svg", svg("The formula =COUNTIF(B2:B9,\"Fiction\") split into two parts: the range B2:B9, which is where to look, and the criteria \"Fiction\", which is what to count", parts))

    # 7. Comparison operators
    ops = [(">", "more than", '">5"'), ("<", "less than", '"<5"'), (">=", "more than or equal to", '">=10"'), ("<=", "less than or equal to", '"<=10"'), ("<>", "not equal to", '"<>Red"'), ("=", "equal to", '"=Red" or "Red"')]
    parts = [text(320, 36, "Comparison operators", size=26, bold=True)]
    for k, (o, say, eg) in enumerate(ops):
        y = 56 + k * 56
        parts += [box(24, y, 592, 48, BLUE if k % 2 == 0 else GREY_BOX, rx=8, sw=2), text(60, y + 34, o, size=28, bold=True, mono=True), text(120, y + 33, say, size=20, anchor="start", bold=True),
                  text(600, y + 33, eg, size=21, mono=True, anchor="end")]
    parts += [box(24, 400, 592, 66, AMBER, rx=12, sw=2), text(320, 430, "A comparison goes inside quote marks.", size=21, bold=True), text(320, 456, '=COUNTIF(B2:B9,">=10")', size=20, mono=True)]
    write("comparison-operators.svg", svg("Six comparison operators for COUNTIF criteria: greater than, less than, greater than or equal to, less than or equal to, not equal to and equal to, each with an example in quote marks", parts))

    # 8. Lock the range with $ when you copy down
    parts = [text(320, 36, "Copy COUNTIF down", size=26, bold=True),
             box(24, 56, 292, 300, RED, rx=12, sw=3), text(170, 90, "No $ signs", size=22, bold=True, fill=RED[1])]
    for k, (a, b) in enumerate([("A2:A9", "D2"), ("A3:A10", "D3"), ("A4:A11", "D4")]):
        parts += [text(40, 140 + k * 58, "E" + str(k + 2), size=19, anchor="start", bold=True), text(80, 140 + k * 58, "=COUNTIF(" + a + "," + b + ")", size=17, anchor="start", mono=True)]
    parts += [text(170, 312, "The range slides down", size=19, bold=True), text(170, 338, "and misses cells.", size=19),
              box(324, 56, 292, 300, GREEN, rx=12, sw=3), text(470, 90, "With $ signs", size=22, bold=True, fill=GREEN[1])]
    for k, b in enumerate(["D2", "D3", "D4"]):
        parts += [text(340, 140 + k * 58, "E" + str(k + 2), size=19, anchor="start", bold=True), text(380, 140 + k * 58, "=COUNTIF($A$2:$A$9," + b + ")", size=17, anchor="start", mono=True)]
    parts += [text(470, 312, "The range stays put.", size=19, bold=True), text(470, 338, "D2 moves down: no $.", size=19),
              box(24, 376, 592, 88, BLUE, rx=12, sw=2), text(320, 410, "A name does the same job as $ signs.", size=21, bold=True), text(320, 442, "=COUNTIF(Drinks,D2) can be copied down.", size=20, mono=True)]
    write("countif-lock-range.svg", svg("Two columns of formulas copied down. Without dollar signs the range slides down from A2:A9 to A3:A10 and A4:A11 and misses cells. With dollar signs the range stays A2:A9 in every row while the criteria cell moves down from D2 to D4", parts))


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
