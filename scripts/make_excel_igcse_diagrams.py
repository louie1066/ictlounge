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


if __name__ == "__main__":
    section_1()
