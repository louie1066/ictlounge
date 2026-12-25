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
             arrow("M344 114H322", color=XL, width=4),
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


def section_4():
    # Course page picture (480 x 340): conditional totals
    g, cb = grid(30, 70, 2, 3, cw=110, rh=44, hw=44, hh=32, size=21,
                 cells={"A1": t("Drink"), "B1": t("30", "right"), "A2": t("Food"), "B2": t("18", "right"), "A3": t("Drink", bold=True), "B3": t("22.5", "right", True)}, sel=None)
    parts = [text(240, 38, "Add only what passes", size=24, bold=True), *g]
    for c in ("A1", "B1", "A3", "B3"):
        bx, by, bw, bh = cb(c)
        parts.append(f'<rect x="{bx + 2}" y="{by + 2}" width="{bw - 4}" height="{bh - 4}" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>')
    parts += [box(352, 90, 112, 60, GREEN, rx=10, sw=2), text(408, 116, "SUMIF", size=20, bold=True), text(408, 140, "Drink only", size=18),
              arrow("M350 130L304 130", color=XL, width=4),
              box(352, 176, 112, 60, BLUE, rx=10, sw=2), text(408, 202, "AVERAGEIF", size=18, bold=True), text(408, 226, "Drink only", size=18),
              arrow("M350 210L304 190", color=XL, width=4),
              box(30, 262, 434, 58, AMBER, rx=10, sw=2), text(247, 288, '=SUMIF(A1:A3,"Drink",B1:B3)', size=21, bold=True, mono=True), text(247, 312, "30 + 22.5 = 52.5", size=18)]
    write("section-4-conditional-totals.svg", svg("A small sheet with two Drink rows worth 30 and 22.5 and one Food row worth 18. SUMIF adds only the Drink rows to give 52.5, and AVERAGEIF averages only the Drink rows", parts, h=340, w=480))

    # 1. SUMIF: the range and the sum range
    cells = {"A1": t("Type", bold=True), "B1": t("Income", "right", True)}
    data = [("Food", "18"), ("Drink", "30"), ("Food", "10"), ("Drink", "22.5"), ("Food", "15"), ("Drink", "37.5")]
    for k, (a, b) in enumerate(data, 2):
        cells[f"A{k}"] = t(a)
        cells[f"B{k}"] = t(b, "right")
    g, cb = grid(24, 60, 2, 7, cw=130, rh=42, hw=36, hh=30, size=21, cells=cells, sel=None)
    parts = [text(320, 36, "Check one column. Add the other.", size=26, bold=True), *g]
    for k, (a, b) in enumerate(data, 2):
        if a == "Drink":
            for col in ("A", "B"):
                bx, by, bw, bh = cb(f"{col}{k}")
                parts.append(f'<rect x="{bx + 2}" y="{by + 2}" width="{bw - 4}" height="{bh - 4}" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>')
    parts += [box(340, 66, 276, 100, BLUE, rx=12, sw=3), text(478, 100, "Range (Type)", size=23, bold=True), text(478, 130, "SUMIF looks here", size=19), text(478, 154, 'for "Drink"', size=19),
              box(340, 180, 276, 100, GREEN, rx=12, sw=3), text(478, 214, "Sum range (Income)", size=22, bold=True), text(478, 244, "SUMIF adds these", size=19), text(478, 268, "for the Drink rows", size=19),
              box(340, 294, 276, 66, AMBER, rx=12, sw=3), text(478, 320, "30 + 22.5 + 37.5", size=22, bold=True, mono=True), text(478, 346, "= 90", size=22, bold=True, mono=True),
              box(24, 392, 592, 66, GREY_BOX, rx=10, sw=2), text(320, 420, "Both ranges are the same size: 6 rows.", size=21, bold=True), text(320, 446, '=SUMIF(A2:A7,"Drink",B2:B7)', size=19, mono=True)]
    write("sumif-ranges.svg", svg("A small table with a Type column and an Income column. SUMIF checks the Type column, the range, for Drink, and adds the Income column, the sum range, for those rows: 30 plus 22.5 plus 37.5 makes 90. Both ranges have six rows", parts))

    # 2. SUMIFS: both tests must be true
    rows = [("Wed", "Food", "17.5", False), ("Wed", "Drink", "13.5", True), ("Wed", "Food", "24", False), ("Wed", "Drink", "33", True), ("Mon", "Drink", "30", False)]
    parts = [text(320, 36, "Both conditions must be true", size=26, bold=True),
             box(24, 56, 184, 40, BLUE, rx=8, sw=2), text(116, 83, "Day is Wed", size=21, bold=True),
             box(224, 56, 196, 40, BLUE, rx=8, sw=2), text(322, 83, "Type is Drink", size=21, bold=True),
             text(536, 83, "Income", size=21, bold=True)]
    for k, (d, ty, inc, ok) in enumerate(rows):
        y = 112 + k * 56
        col = GREEN if ok else GREY_BOX
        parts += [box(24, y, 592, 48, col, rx=8, sw=3 if ok else 2),
                  text(116, y + 33, d, size=22, bold=ok), text(322, y + 33, ty, size=22, bold=ok), text(556, y + 33, inc, size=22, bold=ok, anchor="end"),
                  text(600, y + 33, "yes" if ok else "no", size=19, bold=True, anchor="end", fill=GREEN[1] if ok else RED[1])]
    parts += [box(24, 400, 592, 62, AMBER, rx=12, sw=2), text(320, 428, "Only the green rows are added: 13.5 + 33 = 46.5", size=21, bold=True),
              text(320, 452, "A row that passes only one test is left out.", size=19)]
    write("sumifs-both-true.svg", svg("Five rows of the tuck shop table with two conditions: Day is Wed and Type is Drink. Only the two rows that pass both, with incomes of 13.5 and 33, are added to give 46.5. A Wed Food row and a Mon Drink row each pass only one test and are left out", parts))

    # 3. COUNTIFS between two numbers
    nums = [8, 9, 10, 12, 14, 15, 16, 20, 22, 25]
    parts = [text(320, 36, "Count the numbers from 10 to 15", size=26, bold=True),
             f'<rect x="130" y="82" width="232" height="104" rx="10" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="4"/>']
    for k, n in enumerate(nums):
        x = 48 + k * 56
        inside = 10 <= n <= 15
        parts += [box(x - 22, 110, 48, 48, GREEN if inside else GREY_BOX, rx=8, sw=3 if inside else 2), text(x + 2, 144, str(n), size=22, bold=inside, mono=True)]
    parts += [text(246, 74, "inside the window", size=19, bold=True, fill=GREEN[1]),
              box(24, 210, 592, 74, BLUE, rx=12, sw=2), text(320, 242, '=COUNTIFS(D2:D11,">=10",D2:D11,"<=15")', size=22, bold=True, mono=True),
              text(320, 270, "The same column is used twice.", size=19),
              box(24, 300, 288, 94, AMBER, rx=12, sw=2), text(168, 332, "First pair", size=21, bold=True), text(168, 362, '">=10": 10 or more', size=19),
              box(328, 300, 288, 94, AMBER, rx=12, sw=2), text(472, 332, "Second pair", size=21, bold=True), text(472, 362, '"<=15": 15 or less', size=19),
              box(24, 410, 592, 52, GREEN, rx=12, sw=2), text(320, 444, "Passes both: 10, 12, 14 and 15. The answer is 4.", size=21, bold=True)]
    write("countifs-between.svg", svg("Ten Sold numbers in a row: 8, 9, 10, 12, 14, 15, 16, 20, 22 and 25. A window from 10 to 15 holds 10, 12, 14 and 15, so COUNTIFS with greater than or equal to 10 and less than or equal to 15 on the same column gives 4", parts))

    # 4. Order of the parts in the *IF and *IFS functions
    rows = [("SUMIF", [("range", BLUE), ("criteria", AMBER), ("sum range", GREEN)]),
            ("AVERAGEIF", [("range", BLUE), ("criteria", AMBER), ("average range", GREEN)]),
            ("SUMIFS", [("sum range", GREEN), ("range 1", BLUE), ("criteria 1", AMBER), ("range 2, criteria 2...", GREY_BOX)]),
            ("AVERAGEIFS", [("average range", GREEN), ("range 1", BLUE), ("criteria 1", AMBER), ("range 2, criteria 2...", GREY_BOX)]),
            ("COUNTIFS", [("range 1", BLUE), ("criteria 1", AMBER), ("range 2, criteria 2...", GREY_BOX)])]
    parts = [text(320, 34, "The order of the parts", size=26, bold=True)]
    widths = {"range": 92, "criteria": 100, "sum range": 112, "average range": 136, "range 1": 86, "criteria 1": 104, "range 2, criteria 2...": 100}
    for k, (name, items) in enumerate(rows):
        y = 52 + k * 78
        parts.append(text(24, y + 38, name, size=19, bold=True, mono=True, anchor="start"))
        x = 168
        for label, col in items:
            lab = "more pairs" if label.startswith("range 2") else label
            w = widths[label]
            parts += [box(x, y + 6, w, 50, col, rx=8, sw=2), text(x + w / 2, y + 38, lab, size=18, bold=True)]
            x += w + 8
    parts += [box(24, 444, 592, 24, GREY_BOX, rx=6, sw=0), text(320, 463, "In SUMIFS and AVERAGEIFS the cells to add or average come first", size=17, bold=True)]
    write("ifs-argument-order.svg", svg("The order of the parts in five functions. SUMIF and AVERAGEIF: range, criteria, then the cells to add or average last. SUMIFS and AVERAGEIFS: the cells to add or average first, then pairs of range and criteria. COUNTIFS: only pairs of range and criteria", parts))

    # 5. A not test counts blanks (the twelve Paid answers of the Class Trip list)
    cells = ["Yes", "No", "Yes", "", "Yes", "No", "Yes", "", "Yes", "No", "Yes", "Yes"]
    parts = [text(320, 36, "A blank is not No", size=26, bold=True)]
    for k, v in enumerate(cells):
        x = 22 + k * 50
        col = GREY_BOX if v == "" else (RED if v == "No" else GREEN)
        parts += [box(x, 62, 46, 64, col, rx=8, sw=3), text(x + 23, 102, v if v else "-", size=18 if v else 22, bold=bool(v))]
    parts += [box(24, 150, 592, 124, AMBER, rx=12, sw=3), text(320, 184, 'COUNTIF(range,"<>No")', size=24, bold=True, mono=True),
              text(320, 216, "counts every cell that is not No:", size=20), text(320, 248, "7 Yes + 2 empty = 9", size=26, bold=True),
              box(24, 292, 592, 124, GREEN, rx=12, sw=3), text(320, 326, 'COUNTIFS(range,"<>No",range,"<>")', size=22, bold=True, mono=True),
              text(320, 358, "not No AND not empty:", size=20), text(320, 392, "7 Yes = 7", size=26, bold=True),
              box(24, 430, 592, 34, BLUE, rx=8, sw=2), text(320, 454, 'The test "<>" on its own means not empty. A dash is an empty cell.', size=17, bold=True)]
    write("not-criteria-blank.svg", svg("Twelve Paid cells: seven Yes, three No and two empty, shown as dashes. COUNTIF with not No counts the seven Yes and the two empty cells, which is nine. COUNTIFS with not No and not empty counts only the seven Yes cells", parts))

    # 6. Empty is not zero
    vals = ["20", "0", "", "20", ""]
    parts = [text(320, 36, "Empty is not zero", size=26, bold=True)]
    for k, v in enumerate(vals):
        x = 40 + k * 112
        col = GREY_BOX if v == "" else (AMBER if v == "0" else BLUE)
        parts += [box(x, 62, 100, 70, col, rx=8, sw=3), text(x + 50, 108, v if v else "empty", size=28 if v else 19, bold=bool(v))]
    parts += [box(24, 160, 592, 116, GREY_BOX, rx=12, sw=3), text(320, 194, "COUNTBLANK(range)", size=24, bold=True, mono=True),
              text(320, 226, "counts the empty cells (grey)", size=20), text(320, 260, "= 2", size=28, bold=True),
              box(24, 296, 592, 116, AMBER, rx=12, sw=3), text(320, 330, "COUNTIF(range,0)", size=24, bold=True, mono=True),
              text(320, 362, "counts the cells that hold 0 (amber)", size=20), text(320, 396, "= 1", size=28, bold=True),
              box(24, 428, 592, 36, BLUE, rx=8, sw=2), text(320, 454, "A cell with a space typed in it is not empty.", size=19, bold=True)]
    write("empty-vs-zero.svg", svg("A column of five Amount cells: 20, 0, an empty cell, 20 and another empty cell. COUNTBLANK counts the two empty cells and does not count the 0. COUNTIF with 0 counts only the one cell that holds 0", parts))


def section_5():
    def cbox(x, y, w, h, col, lines, size=21):
        out = [box(x, y, w, h, col, rx=12, sw=3)]
        step = size + 9
        y0 = y + h / 2 - step * (len(lines) - 1) / 2 + size / 3
        return out + [text(x + w / 2, y0 + k * step, ln, size=size, bold=k == 0) for k, ln in enumerate(lines)]

    # Course page picture (480 x 340)
    parts = [text(240, 38, "Make the sheet decide", size=24, bold=True), *cbox(130, 60, 220, 62, AMBER, ["B2 >= 10 ?"], 24),
             arrow("M180 124L120 168", color=GREEN[1], width=4), arrow("M300 124L360 168", color=RED[1], width=4),
             text(122, 142, "true", size=19, bold=True, fill=GREEN[1]), text(362, 142, "false", size=19, bold=True, fill=RED[1]),
             *cbox(30, 172, 180, 62, GREEN, ["Award"], 24), *cbox(270, 172, 180, 62, RED, ["Keep going"], 24),
             *cbox(30, 262, 420, 56, BLUE, ['=IF(B2>=10,"Award","Keep going")'], 19)]
    write("section-5-decisions.svg", svg("IF asks whether B2 is 10 or more. True leads to Award and false leads to Keep going", parts, h=340, w=480))

    # 1. The three parts of IF
    parts = [text(320, 40, "IF has three parts", size=26, bold=True), *cbox(24, 68, 592, 66, GREY_BOX, ['=IF(B2>=10,"Award","Keep going")'], 25)]
    for k, (col, name, eg, note) in enumerate([(AMBER, "Logical test", "B2>=10", "the question"), (GREEN, "Value if true", '"Award"', "shown when yes"), (RED, "Value if false", '"Keep going"', "shown when no")]):
        parts += cbox(24, 164 + k * 98, 592, 82, col, [f"{k + 1}. {name}: {eg}", note], 22)
    write("if-three-parts.svg", svg("The formula IF B2 is 10 or more, Award, Keep going, split into three parts: the logical test, the value if true and the value if false", parts))

    def flow(title, q1, a1, q2, a2, a3):
        return [text(320, 36, title, size=26, bold=True),
                *cbox(40, 58, 300, 70, AMBER, [q1], 23), arrow("M344 93H416", color=LINE, width=4), text(378, 82, "yes", size=19, bold=True), *cbox(420, 58, 196, 70, GREEN, [a1], 23),
                arrow("M190 132V196", color=LINE, width=4), text(214, 170, "no", size=19, bold=True),
                *cbox(40, 200, 300, 70, AMBER, [q2], 23), arrow("M344 235H416", color=LINE, width=4), text(378, 224, "yes", size=19, bold=True), *cbox(420, 200, 196, 70, GREEN, [a2], 23),
                arrow("M190 274V338", color=LINE, width=4), text(214, 312, "no", size=19, bold=True), *cbox(40, 342, 300, 70, BLUE, [a3], 23)]

    write("nested-if-flow.svg", svg("A flow diagram. Is B2 20 or more? Yes gives Gold. No leads to a second question: is B2 10 or more? Yes gives Silver, no gives Keep going",
                                    flow("Excel stops at the first yes", "B2 >= 20 ?", "Gold", "B2 >= 10 ?", "Silver", "Keep going")))
    write("blank-test-first.svg", svg("A flow diagram. Is B2 empty? Yes shows nothing. No leads to the question: is B2 10 or more? Yes gives Award, no gives Keep going",
                                      flow("Test for blank first", 'B2 = "" ?', "(nothing)", "B2 >= 10 ?", "Award", "Keep going")))

    # 3. AND
    parts = [text(320, 40, "AND: every test must be true", size=26, bold=True)]
    for k, (a, b, out) in enumerate([("true", "true", "Prize"), ("true", "false", "No prize"), ("false", "true", "No prize")]):
        y = 118 + k * 82
        col = GREEN if out == "Prize" else RED
        parts += [*cbox(24, y, 170, 66, GREY_BOX, [a], 23), *cbox(214, y, 170, 66, GREY_BOX, [b], 23), arrow(f"M390 {y + 33}H430", color=LINE, width=4), *cbox(436, y, 180, 66, col, [out], 23)]
    parts += [text(109, 98, "10+ books?", size=21, bold=True), text(299, 98, "Form back?", size=21, bold=True), *cbox(24, 376, 592, 70, AMBER, ['=IF(AND(B2>=10,C2="Yes"),"Prize","No prize")'], 20)]
    write("and-both-true.svg", svg("Two tests, 10 books or more and form returned. Only when both are true does AND give true and the pupil gets a prize. One false test is enough to give no prize", parts))

    # 4. OR and NOT
    parts = [text(320, 40, "AND, OR and NOT", size=26, bold=True), text(96, 92, "Test 1", size=21, bold=True), text(236, 92, "Test 2", size=21, bold=True), text(392, 92, "AND", size=22, bold=True), text(536, 92, "OR", size=22, bold=True)]
    for k, (a, b) in enumerate([(True, True), (True, False), (False, True), (False, False)]):
        y = 106 + k * 58
        for x, w, v, col in ((34, 124, a, GREY_BOX), (174, 124, b, GREY_BOX), (328, 128, a and b, GREEN if a and b else RED), (472, 128, a or b, GREEN if a or b else RED)):
            parts += cbox(x, y, w, 46, col, ["true" if v else "false"], 21)
    parts += cbox(34, 364, 566, 82, AMBER, ["NOT turns it round", "NOT(true) is false. NOT(false) is true."], 21)
    write("or-and-not.svg", svg("A table of two tests. AND is true only when both are true. OR is true when at least one is true. NOT turns true into false and false into true", parts))


def section_6():
    from make_excel_igcse_section6 import SHOP, ACT

    def cbox(x, y, w, h, col, lines, size=21):
        step = size + 9
        y0 = y + h / 2 - step * (len(lines) - 1) / 2 + size / 3
        return [box(x, y, w, h, col, rx=12, sw=3)] + [text(x + w / 2, y0 + k * step, ln, size=size, bold=k == 0) for k, ln in enumerate(lines)]

    def ring(b, col, sw=5):
        x, y, w, h = b
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{col[1]}" stroke-width="{sw}"/>'

    def table(x, y, rows, **kw):
        c = {f"{'ABCDEF'[k]}{r}": t(v, "right" if v.isdigit() else "left", r == 1) for r, row in enumerate(rows, 1) for k, v in enumerate(row) if v}
        return grid(x, y, len(rows[0]), len(rows), cells=c, **kw)

    shop = [("Code", "Item", "Price")] + SHOP

    # Course page picture (480 x 340)
    g, cb = table(60, 60, shop, cw=105, rh=36, hw=40, hh=30, size=20)
    parts = [text(240, 38, "Find it in a table", size=24, bold=True), *g, ring(cb("A3"), AMBER), ring(cb("C3"), GREEN), arrow("M254 180H302", width=4),
             *cbox(30, 286, 420, 44, BLUE, ["=VLOOKUP(A2,Prices!A2:C5,3,FALSE)"], 20)]
    write("section-6-lookups.svg", svg("A price table with the code MUG found in the first column and its price 4 read from the third column by a VLOOKUP formula", parts, h=340, w=480))

    # 1. Lookup table (in columns D to F, as in the lesson)
    g, cb = table(150, 92, shop, cw=120, rh=44, hw=44, hh=34, size=22)
    g = [p.replace(">A</text>", ">D</text>").replace(">B</text>", ">E</text>").replace(">C</text>", ">F</text>") for p in g]
    ax, ay, aw, ah = cb("A3")
    cx, cy, cw_, ch = cb("C3")
    parts = [text(320, 40, "Down, then across", size=26, bold=True), text(ax + 60, 82, "column 1", size=18), text(ax + 180, 82, "column 2", size=18), text(ax + 300, 82, "column 3", size=18), *g,
             ring((ax, ay, aw, ah), AMBER), ring((cx, cy, cw_, ch), GREEN),
             *cbox(14, 178, 124, 76, AMBER, ["MUG", "look for"], 20), arrow(f"M{ax + 84} {ay + 24}H{ax + 118}", width=4), arrow(f"M{ax + 176} {ay + 24}H{ax + 236}", width=4),
             *cbox(24, 370, 592, 78, GREEN, ["Answer: 4", "MUG is in the first column. Its price is in column 3."], 21)]
    write("lookup-table-parts.svg", svg("A lookup table with the columns Code, Item and Price. The code MUG is found going down the first column, then the formula reads across to column 3 and brings back the price 4", parts))

    # 2. Exact match
    parts = [text(320, 40, "The code PEG is not in the table", size=26, bold=True),
             *cbox(24, 66, 592, 56, GREY_BOX, ["Codes: BLK, MUG, ROP, TOR"], 22),
             *cbox(24, 146, 592, 60, RED, ["=VLOOKUP(\"PEG\",D2:F5,3)"], 22), arrow("M320 210V238"), *cbox(24, 242, 592, 60, RED, ["4  (the price of a mug: wrong)"], 22),
             *cbox(24, 326, 592, 60, GREEN, ["=VLOOKUP(\"PEG\",D2:F5,3,FALSE)"], 22), arrow("M320 390V414"), *cbox(24, 418, 592, 54, GREEN, ["#N/A  (not in the table: honest)"], 22)]
    write("exact-match-false.svg", svg("Looking up the code PEG, which is not in the table. Without FALSE the formula gives 4, the price of a mug, which is wrong. With FALSE it gives the error N/A, which tells you the code is not there", parts))

    # 3. HLOOKUP
    y0 = 128
    parts = [text(320, 40, "Across, then down", size=26, bold=True), text(320, 78, "Look for: Climb", size=22)]
    for r, row in enumerate(ACT):
        for c, v in enumerate(row):
            x, y = 100 + c * 128, y0 + r * 62
            col = AMBER if v == "Climb" else GREEN if v == "15" else GREY_BOX if c == 0 else ("#ffffff", LINE)
            parts += [box(x, y, 128, 62, col, rx=0, sw=2), text(x + 64, y + 39, v, size=22, bold=r == 0 or c == 0)]
        parts.append(text(52, y0 + r * 62 + 39, f"row {r + 1}", size=19))
    parts += [arrow("M232 114H400", width=4), arrow("M464 178V200", width=4), *cbox(24, 344, 592, 104, BLUE, ["=HLOOKUP(A2,$B$7:$D$9,2,FALSE)", "Go across the top row to Climb,", "then down to row 2: 15"], 21)]
    write("hlookup-across.svg", svg("A table with Kayak, Climb and Archery along the top row. HLOOKUP goes across the top row to find Climb, then down to row 2 of the table and brings back the price 15", parts))

    # 4. IF before the lookup, and IF choosing the column
    def flow(title, q, yes, no, bottom):
        return [text(320, 40, title, size=26, bold=True), *cbox(170, 74, 300, 78, AMBER, [q], 24), arrow("M250 156L170 224", color=GREEN[1]), arrow("M390 156L470 224", color=RED[1]),
                text(176, 190, "yes", size=21, bold=True), text(466, 190, "no", size=21, bold=True), *cbox(24, 230, 286, 104, GREEN, yes, 21), *cbox(330, 230, 286, 104, RED, no, 21), *cbox(24, 372, 592, 72, BLUE, bottom, 19)]

    write("if-before-lookup.svg", svg("A flow diagram. Is A2 not empty? Yes does the lookup and shows the price. No shows nothing, so there is no N/A error in empty rows",
                                      flow("Is there a code to look up?", 'A2 <> "" ?', ["Do the lookup", "show the price"], ["Show nothing", "no #N/A error"], ['=IF(A2<>"",VLOOKUP(...),"")'])))
    write("if-empty-then-lookup.svg", svg("A flow diagram. Is A2 empty? Yes shows nothing. No does the VLOOKUP and shows the price",
                                          flow("Is the cell empty?", 'A2 = "" ?', ["Show nothing", '""'], ["Do the VLOOKUP", "show the price"], ['=IF(A2="","",VLOOKUP(...))'])))
    write("if-chooses-column.svg", svg("The IF inside a VLOOKUP asks if B2 is Staff. Yes gives column 3, the staff price of 6. No gives column 2, the camper price of 8",
                                       flow("IF picks the column", 'B2 = "Staff" ?', ["Column 3", "staff price: 6"], ["Column 2", "camper price: 8"], ['=VLOOKUP(A2,$E$2:$G$5,IF(B2="Staff",3,2),FALSE)'])))

    # 5. + 1
    parts = [text(320, 40, "Item number + 1 = row number", size=26, bold=True), text(112, 92, "Item", size=21, bold=True), text(330, 92, "+ 1", size=21, bold=True), text(500, 92, "Table", size=21, bold=True)]
    for k, name in enumerate(["Lake", "Kayak", "Swim", "Fish"]):
        y = 108 + k * 68
        parts += [text(372, y + 37, f"row {k + 1}", size=20), *cbox(420, y, 180, 56, GREY_BOX if k == 0 else GREEN, [name], 22)]
        if k:
            parts += [*cbox(62, y, 100, 56, AMBER, [str(k)], 24), arrow(f"M168 {y + 28}H322", width=4)]
    parts += [text(204, 144, "heading: not an item", size=20), *cbox(24, 392, 592, 66, BLUE, ["=HLOOKUP($B$1,$D$1:$F$6,A4+1,FALSE)"], 23)]
    write("hlookup-plus-one.svg", svg("A table with the heading Lake in row 1 and the activities Kayak, Swim and Fish in rows 2, 3 and 4. Item 1 is in row 2, item 2 is in row 3 and item 3 is in row 4, so the row number is the item number plus 1", parts))

    # 6. Another sheet
    g1, c1 = table(16, 108, [("Code", "Price"), ("ROP", "6")], cw=92, rh=44, hw=36, hh=32, size=20)
    g2, c2 = table(296, 108, shop, cw=96, rh=40, hw=36, hh=32, size=20)
    parts = [text(320, 40, "The table is on another sheet", size=26, bold=True), text(126, 92, "Orders", size=22, bold=True), text(458, 92, "Prices", size=22, bold=True), *g1, *g2,
             ring(c1("B2"), GREEN), ring(c2("A4"), AMBER), ring(c2("C4"), GREEN), arrow("M560 344V366H190V236", width=4),
             *cbox(24, 386, 592, 72, BLUE, ["=VLOOKUP(A2,Prices!$A$2:$C$5,3,FALSE)"], 23)]
    write("lookup-another-sheet.svg", svg("Two sheets, Orders and Prices. The formula on the Orders sheet searches the table Prices!$A$2:$C$5 on the other sheet and brings the price 6 back", parts))

    # 7. XLOOKUP
    parts = [text(320, 40, "XLOOKUP: no counting", size=26, bold=True), *cbox(24, 66, 592, 62, GREY_BOX, ["=XLOOKUP(A2,$D$2:$D$5,$F$2:$F$5)"], 25)]
    for k, (col, a, b) in enumerate([(AMBER, "1. What to find", "A2"), (BLUE, "2. Cells to search", "$D$2:$D$5"), (GREEN, "3. Cells with the answers", "$F$2:$F$5"), (GREY_BOX, "4. If not found (extra)", '"Not found"')]):
        y = 150 + k * 78
        parts += [box(24, y, 592, 64, col), text(44, y + 40, a, size=22, anchor="start", bold=True), text(596, y + 40, b, size=22, anchor="end")]
    write("xlookup-parts.svg", svg("The three parts of XLOOKUP: what to find (A2), the cells to search (D2 to D5) and the cells with the answers (F2 to F5). An extra fourth part says what to show if nothing is found", parts))


def section_7():
    def cbox(x, y, w, h, col, lines, size=21):
        step = size + 9
        y0 = y + h / 2 - step * (len(lines) - 1) / 2 + size / 3
        return [box(x, y, w, h, col, rx=12, sw=3)] + [text(x + w / 2, y0 + k * step, ln, size=size, bold=k == 0) for k, ln in enumerate(lines)]

    def tbl(x, y, rows, nums, cws, rh=38, size=20, shade=()):
        """A small table with its own row numbers (hidden rows are left out)."""
        parts, hw = [], 40
        for r, (n, row) in enumerate(zip(nums, rows)):
            yy = y + r * rh
            parts += [box(x, yy, hw, rh, GREY_BOX, rx=0, sw=1.5), text(x + hw / 2, yy + rh / 2 + 7, str(n), size=size - 2, bold=True)]
            xx = x + hw
            for k, v in enumerate(row):
                parts.append(box(xx, yy, cws[k], rh, BLUE if r == 0 else GREEN if n in shade else ("#ffffff", LINE), rx=0, sw=1.5))
                right = v.isdigit()
                parts.append(text(xx + (cws[k] - 10 if right else 10), yy + rh / 2 + 7, v, size=size, anchor="end" if right else "start", bold=r == 0))
                xx += cws[k]
        return parts

    head = ("Member", "Type")
    six = [("Sam", "Kayak"), ("Priya", "Canoe"), ("Sofia", "Kayak"), ("Leo", "Canoe"), ("Nadia", "Kayak")]

    # Course page picture (480 x 340)
    parts = [text(240, 38, "Search it. Check it.", size=24, bold=True), text(135, 76, "Filter: Kayak", size=20, bold=True), *tbl(24, 90, [head, six[0], six[2]], (1, 2, 4), (92, 92), rh=40, size=19),
             text(372, 76, "Rule: 1 to 8", size=20, bold=True), *cbox(280, 90, 184, 54, GREEN, ["8  accepted"], 22), *cbox(280, 156, 184, 54, RED, ["9  rejected"], 22),
             *cbox(24, 246, 440, 64, BLUE, ["Row 3 is hidden, not deleted"], 21)]
    write("section-7-interrogating-data.svg", svg("A table of bookings filtered to show only two kayaks, next to a validation rule that accepts 8 people and rejects 9", parts, h=340, w=480))

    # 1. A filter hides rows
    parts = [text(320, 40, "A filter hides rows", size=26, bold=True), text(150, 84, "All the rows", size=21, bold=True), text(490, 84, "Type = Kayak", size=21, bold=True),
             *tbl(24, 100, [head] + six, range(1, 7), (106, 106), rh=42), arrow("M286 226H352", width=5), *tbl(364, 100, [head, six[0], six[2], six[4]], (1, 2, 4, 6), (106, 106), rh=42, shade=(2, 4, 6)),
             *cbox(24, 380, 592, 78, AMBER, ["Look at the row numbers: 1, 2, 4, 6", "Rows 3 and 5 are hidden. They are not deleted."], 21)]
    write("filter-hides-rows.svg", svg("Five bookings before and after a filter for Kayak. The two canoe rows, 3 and 5, are hidden, and the row numbers 1, 2, 4 and 6 are left", parts))

    # 2. Between on a number line
    def px(v):
        return 60 + (v - 5) * 21.2
    parts = [text(320, 44, "Between 10 and 20", size=26, bold=True), text(320, 80, ">=10 And <=20", size=23, bold=True, mono=True),
             box(px(10) - 10, 128, px(20) - px(10) + 20, 164, GREEN, rx=12, sw=3), f'<path d="M40 230H606" stroke="{INK}" stroke-width="4"/>']
    for v in (5, 10, 15, 20, 25, 30):
        parts += [f'<path d="M{px(v)} 220V240" stroke="{INK}" stroke-width="3"/>', text(px(v), 270, str(v), size=21, bold=v in (10, 20))]
    for v in (9, 10, 12, 15, 16, 18, 20, 24, 28):
        inside = 10 <= v <= 20
        parts.append(f'<circle cx="{px(v)}" cy="190" r="8" fill="{GREEN[1] if inside else "#ffffff"}" stroke="{GREEN[1] if inside else RED[1]}" stroke-width="4"/>')
    parts += [text(320, 160, "6 prices show", size=20, bold=True), *cbox(24, 340, 592, 110, AMBER, ["Both ends are included", "A price of exactly 10 or exactly 20 is in.", "9, 24 and 28 are out."], 22)]
    write("filter-between.svg", svg("A number line from 5 to 30 with the prices of nine bookings. The part from 10 to 20 is shaded, and the prices 10 and 20 on the edges are included", parts))

    # 3. AND and OR as two circles
    def venn(x, title, both, sub):
        a, b, y = x + 98, x + 182, 214
        full = f'fill="{GREEN[0]}"'
        none = 'fill="#ffffff"'
        clip = f'<clipPath id="v{x}"><circle cx="{a}" cy="{y}" r="78"/></clipPath>'
        out = [clip, f'<circle cx="{a}" cy="{y}" r="78" {none if both else full}/>', f'<circle cx="{b}" cy="{y}" r="78" {none if both else full}/>']
        if both:
            out.append(f'<circle cx="{b}" cy="{y}" r="78" fill="{GREEN[1]}" fill-opacity="0.35" clip-path="url(#v{x})"/>')
        out += [f'<circle cx="{c}" cy="{y}" r="78" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>' for c in (a, b)]
        return out + [text(x + 140, 114, title, size=24, bold=True), text(a - 30, y + 7, "Kayak", size=19), text(b + 32, y + 7, "15 or", size=19), text(b + 32, y + 29, "less", size=19), text(x + 140, 322, sub, size=20, bold=True)]

    parts = [text(320, 44, "And, or Or?", size=26, bold=True), *venn(24, "AND: both tests", True, "Only the middle"), *venn(336, "OR: one is enough", False, "Both circles"),
             *cbox(24, 352, 286, 100, BLUE, ["Two columns filtered", "work like AND"], 21), *cbox(330, 352, 286, 100, BLUE, ["Or in one custom", "filter gives OR"], 21)]
    write("filter-and-or.svg", svg("Two overlapping circles, Kayak and 15 or less. With AND only the overlap in the middle is coloured, so a row must pass both tests. With OR both whole circles are coloured, so one test is enough", parts))

    # 4. Wildcards
    parts = [text(320, 42, "Wildcards", size=26, bold=True)]
    for k, (pat, what, found, col) in enumerate([("S*", "starts with S", "Sam, Sofia", GREEN), ("*a", "ends with a", "Priya, Sofia, Ana, Nadia, Lena", BLUE), ("???", "exactly 3 letters", "Sam, Leo, Ana, Kim", AMBER)]):
        y = 70 + k * 94
        parts += [box(24, y, 592, 80, col), text(94, y + 53, pat, size=36, bold=True, mono=True), text(180, y + 33, what, size=22, anchor="start", bold=True), text(180, y + 63, "finds " + found, size=21, anchor="start")]
    parts += cbox(24, 362, 592, 92, GREY_BOX, ["*  any number of characters, even none", "?  exactly one character"], 23)
    write("wildcards-star-and-question-mark.svg", svg("S star starts with S and finds Sam and Sofia. Star a ends with a and finds Priya, Sofia, Ana, Nadia and Lena. Three question marks find names with exactly 3 letters: Sam, Leo, Ana and Kim", parts))

    # 5. Two-level sort
    rows = [("Type", "Price"), ("Canoe", "16"), ("Canoe", "24"), ("Canoe", "28"), ("Kayak", "9"), ("Kayak", "15"), ("Kayak", "18")]
    parts = [text(320, 42, "Sort by Type, then by Price", size=26, bold=True), *tbl(150, 74, rows, range(1, 8), (130, 130), rh=40, size=21, shade=(2, 3, 4)),
             *cbox(14, 124, 124, 100, BLUE, ["Level 1", "Type", "A to Z"], 20), *cbox(464, 114, 162, 120, AMBER, ["Level 2", "Price goes up", "inside Canoe"], 20), *cbox(464, 244, 162, 110, AMBER, ["Starts again", "inside Kayak"], 20),
             *cbox(24, 380, 592, 78, GREEN, ["Price only decides when Type is the same", "The main column always comes first."], 21)]
    write("two-level-sort.svg", svg("A table sorted by Type from A to Z, then by Price from smallest to largest. The canoes are together with prices 16, 24 and 28, then the kayaks with 9, 15 and 18", parts))

    # 6. Validation as a gate
    parts = [text(320, 42, "Validation checks what you type", size=26, bold=True), *cbox(214, 86, 212, 236, BLUE, ["The rule", "Kayak", "Canoe", "Paddleboard"], 23),
             *cbox(20, 110, 130, 62, GREY_BOX, ["Kayak"], 23), arrow("M154 141H208", color=GREEN[1], width=5), arrow("M430 141H484", color=GREEN[1], width=5), *cbox(490, 104, 132, 74, GREEN, ["On the list", "goes in"], 20),
             *cbox(20, 236, 130, 62, GREY_BOX, ["Kyak"], 23), arrow("M154 267H208", color=RED[1], width=5), arrow("M430 267H484", color=RED[1], width=5), *cbox(490, 230, 132, 74, RED, ["Not there", "stopped"], 20),
             *cbox(24, 356, 592, 98, AMBER, ["Pasted data goes round the gate", "Data that was already in the cell is not checked."], 22)]
    write("validation-gate.svg", svg("Data validation drawn as a gate with a list of Kayak, Canoe and Paddleboard. Kayak is on the list, so it goes into the cell. Kyak is not on the list, so it is stopped. A note says pasted data goes round the gate", parts))

    # 7. Test data on a number line
    parts = [text(320, 42, "Rule: a whole number from 1 to 8", size=26, bold=True)]
    for k, v in enumerate(range(-2, 11)):
        x = 21 + k * 46
        col = AMBER if v in (1, 8) else GREEN if 1 < v < 8 else RED
        parts += [box(x, 84, 46, 62, col, rx=0, sw=2.5), text(x + 23, 124, str(v), size=22, bold=True)]
    for k, (col, a, b) in enumerate([(GREEN, "Normal", "2 to 7: inside the limits. Accepted."), (AMBER, "Extreme", "1 and 8: on the limits. Accepted."), (RED, "Abnormal", "0, 9, -2 or \"five\". Rejected.")]):
        y = 182 + k * 92
        parts += [box(24, y, 592, 78, col), text(44, y + 48, a, size=24, bold=True, anchor="start"), text(180, y + 47, b, size=21, anchor="start")]
    write("test-data-number-line.svg", svg("A number line from minus 2 to 10 for a rule of 1 to 8. The numbers 2 to 7 are normal, 1 and 8 are extreme, and 0, 9 and beyond are abnormal", parts))


def section_8():
    def cbox(x, y, w, h, col, lines, size=21):
        step = size + 9
        y0 = y + h / 2 - step * (len(lines) - 1) / 2 + size / 3
        return [box(x, y, w, h, col, rx=12, sw=3)] + [text(x + w / 2, y0 + k * step, ln, size=size, bold=k == 0) for k, ln in enumerate(lines)]

    def tbl(x, y, rows, cws, rh=36, size=19):
        parts = []
        for r, row in enumerate(rows):
            xx = x
            for k, v in enumerate(row):
                parts += [box(xx, y + r * rh, cws[k], rh, BLUE if r == 0 else ("#ffffff", LINE), rx=0, sw=1.5), text(xx + cws[k] / 2, y + r * rh + rh / 2 + 7, v, size=size, bold=r == 0)]
                xx += cws[k]
        return parts

    paper = ("#ffffff", LINE)
    # Course page picture (480 x 340)
    parts = [text(240, 36, "Set it up. Print it.", size=24, bold=True), box(40, 56, 400, 264, paper, rx=4, sw=3), text(240, 90, "Art Fair Stall", size=22, bold=True),
             *tbl(90, 112, [("Item", "Takings"), ("Badges", "180"), ("Posters", "270")], (150, 150), rh=40), text(240, 296, "Mia Chan  4021", size=20)]
    write("section-8-presenting-and-printing.svg", svg("A landscape page with a title, a small table and a footer with a name and candidate number", parts, h=340, w=480))

    # 1. Too narrow
    parts = [text(320, 42, "##### means too narrow", size=26, bold=True), text(170, 92, "Narrow", size=21, bold=True), text(470, 92, "Wide enough", size=21, bold=True),
             *tbl(100, 110, [("D",), ("#####",), ("#####",)], (140,), rh=56, size=24), arrow("M262 194H358", width=5),
             *tbl(370, 110, [("D",), ("MOP$1,320.00",), ("MOP$270.00",)], (200,), rh=56, size=24),
             *cbox(24, 330, 592, 110, AMBER, ["The numbers are still there", "Make the column wider to see them."], 23)]
    write("column-too-narrow.svg", svg("Two columns of the same money values. The narrow column shows hash signs. The wider column shows MOP 1,320.00 and MOP 270.00", parts))

    # 2. Portrait and landscape
    head = ("A", "B", "C", "D")
    parts = [text(320, 40, "Portrait or landscape?", size=26, bold=True), text(170, 76, "Portrait: 2 pages", size=21, bold=True),
             box(30, 92, 134, 200, paper, rx=4, sw=3), *tbl(40, 110, [head[:3], ("", "", "")], (38, 38, 38)), box(176, 92, 134, 200, paper, rx=4, sw=3), *tbl(186, 110, [head[3:], ("",)], (38,)),
             text(476, 76, "Landscape: 1 page", size=21, bold=True), box(350, 122, 254, 170, paper, rx=4, sw=3), *tbl(363, 140, [head, ("", "", "", "")], (57, 57, 57, 57)),
             *cbox(24, 330, 592, 110, GREEN, ["A wide sheet suits landscape", "Read the question first."], 23)]
    write("portrait-and-landscape.svg", svg("A wide table on portrait pages is split over two pages, with column D on the second. On a landscape page all four columns fit on one", parts))

    # 3. Header and footer
    parts = [text(320, 40, "Header, table, footer", size=26, bold=True), box(100, 60, 320, 390, paper, rx=4, sw=3),
             *cbox(120, 76, 280, 46, BLUE, ["Art Fair Stall"], 21), *tbl(148, 170, [("", "A", "B"), ("1", "Item", "Sold"), ("2", "Badges", "18")], (34, 110, 80), rh=42),
             *cbox(120, 388, 280, 46, AMBER, ["Mia Chan  4021"], 21),
             arrow("M470 99H426", width=4), text(540, 106, "Header", size=22, bold=True), arrow("M470 411H426", width=4), text(540, 418, "Footer", size=22, bold=True),
             text(530, 224, "Gridlines and", size=20, bold=True), text(530, 252, "headings", size=20, bold=True)]
    write("header-and-footer.svg", svg("A page with a title in the header at the top, a table with gridlines, column letters and row numbers in the middle, and a name and candidate number in the footer", parts))

    # 4. Two rules
    parts = [text(320, 40, "Two rules on the same cells", size=26, bold=True)]
    for k, (v, col) in enumerate([("6", RED), ("10", paper), ("34", GREEN), ("3", RED), ("30", paper)]):
        parts += [box(80, 74 + k * 60, 140, 60, col, rx=0, sw=2), text(150, 113 + k * 60, v, size=26, bold=True)]
    parts += [*cbox(280, 86, 320, 90, RED, ["Less than 10", "red"], 23), *cbox(280, 200, 320, 90, GREEN, ["Greater than 30", "green"], 23), *cbox(280, 314, 320, 90, GREY_BOX, ["10 and 30", "no colour"], 23)]
    write("two-colour-rules.svg", svg("A column of stock numbers. 6 and 3 are red because they are less than 10. 34 is green because it is more than 30. 10 and 30 have no colour", parts))

    # 5. Values and formulas
    parts = [text(320, 40, "Two printouts of one sheet", size=26, bold=True), text(320, 82, "Values", size=22, bold=True),
             *tbl(130, 96, [("Price", "Sold", "Takings"), ("5", "40", "200"), ("8", "25", "200")], (120, 120, 140), rh=42),
             text(320, 270, "Formulas", size=22, bold=True), *tbl(60, 284, [("Price", "Sold", "Takings"), ("5", "40", "=A2*B2"), ("8", "25", "=A3*B3")], (120, 120, 280), rh=42),
             text(320, 446, "Formulas need wider columns.", size=21, bold=True)]
    write("values-and-formulas.svg", svg("The same small table printed twice. The first printout shows the answers. The second shows the formulas in a wider column", parts))


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
    section_7()
    section_8()
