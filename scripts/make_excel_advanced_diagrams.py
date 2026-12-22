"""Draws the SVG diagrams for Excel Advanced into images/excel-advanced/.

Run:  python3 scripts/make_excel_advanced_diagrams.py
Same look as the other Excel courses: white background, Arial text, thick lines, 640 x 480 (section pictures 480 x 340), text 17px or larger.
Pictures of Excel are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import LINE, BLUE, GREEN, AMBER, RED, svg, text, box, arrow  # noqa: E402
from make_excel_diagrams import grid, t, XL, GREY_BOX, WHITE_BOX  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "excel-advanced"
OUT.mkdir(parents=True, exist_ok=True)
PURPLE = ("#ede9fe", "#6d28d9")
NOTE = ("#fffbd6", "#a08a2c")


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def padlock(x, y, s=1.0, col="#b45309", open_=False):
    """A small padlock with its top-left corner at x, y (about 34 x 44 at size 1). open_: the bar is lifted."""
    bar = f"M{x + 8 * s} {y + 20 * s}V{y + 12 * s}a{9 * s} {9 * s} 0 0 1 {18 * s} 0V{y + (8 if open_ else 20) * s}"
    return (f'<path d="{bar}" fill="none" stroke="{col}" stroke-width="{4.5 * s}" stroke-linecap="round"/>'
            f'<rect x="{x}" y="{y + 20 * s}" width="{34 * s}" height="{24 * s}" rx="{4 * s}" fill="{col}"/>')


def section_1():
    # Course page picture: two sheet tabs, a grid formula and a lock
    alt = "A price grid filled by one formula, =$A2*B$1, with two sheet tabs called Orders and Prices under it and a padlock beside it"
    g, cb = grid(24, 60, 4, 3, cw=72, rh=42, hw=40, hh=30, size=20,
                 cells={"A1": t("Price", bold=True), "B1": t("10", "right", True), "C1": t("20", "right", True), "D1": t("50", "right", True),
                        "A2": t("2", "right"), "B2": t("20", "right"), "C2": t("40", "right"), "D2": t("100", "right"),
                        "A3": t("3", "right"), "B3": t("30", "right"), "C3": t("60", "right"), "D3": t("150", "right")}, sel="B2")
    parts = [text(240, 38, "One formula, many sheets", size=24, bold=True), *g,
             box(24, 218, 100, 34, WHITE_BOX, rx=4, sw=2), text(74, 241, "Orders", size=18, bold=True), box(128, 218, 100, 34, GREY_BOX, rx=4, sw=2), text(178, 241, "Prices", size=18),
             padlock(384, 104, 1.7), text(412, 210, "Protected", size=18, bold=True),
             box(24, 272, 432, 50, BLUE, rx=10, sw=2), text(240, 305, "=$A2*B$1", size=26, bold=True, mono=True)]
    write("section-1-bigger-workbooks.svg", svg(alt, parts, h=340, w=480))

    # 1. Mixed references
    parts = [text(320, 38, "The $ locks what comes straight after it", size=25, bold=True)]
    for x, ref, col, lock, move in ((24, "$A3", BLUE, "Column A is locked", "The row can change"), (332, "B$2", GREEN, "Row 2 is locked", "The column can change")):
        parts += [box(x, 62, 284, 176, col, rx=12, sw=3), text(x + 142, 132, ref, size=58, bold=True, mono=True), text(x + 142, 180, lock, size=22, bold=True), text(x + 142, 214, move, size=20)]
    parts += [box(24, 258, 592, 196, AMBER, rx=12, sw=2), text(320, 292, "Copy =$A3*B$2 from cell B3:", size=22, bold=True)]
    for k, (where, f) in enumerate((("one row down (B4)", "=$A4*B$2"), ("one column right (C3)", "=$A3*C$2"), ("both (C4)", "=$A4*C$2"))):
        y = 332 + k * 42
        parts += [text(60, y, where, size=21, anchor="start"), text(360, y, f, size=25, bold=True, mono=True, anchor="start")]
    write("mixed-reference-locks.svg", svg("Two mixed references. In $A3 the dollar sign is before the letter, so column A is locked and the row can change. In B$2 the dollar sign is before the number, so row 2 is locked and the column can change", parts))

    # 2. Sheet reference
    parts = [text(320, 38, "A cell on another sheet", size=26, bold=True),
             box(40, 62, 40, 70, GREY_BOX, rx=8, sw=2), text(60, 108, "=", size=34, bold=True, mono=True),
             box(90, 62, 270, 70, BLUE, rx=8, sw=3), text(225, 109, "Prices", size=36, bold=True, mono=True),
             box(370, 62, 60, 70, AMBER, rx=8, sw=3), text(400, 109, "!", size=36, bold=True, mono=True),
             box(440, 62, 160, 70, GREEN, rx=8, sw=3), text(520, 109, "B2", size=36, bold=True, mono=True),
             text(225, 160, "sheet name", size=20, bold=True), text(400, 160, "mark", size=20, bold=True), text(520, 160, "cell", size=20, bold=True)]
    g1, c1 = grid(24, 216, 3, 2, cw=78, rh=44, hw=34, hh=30, size=18, cells={"A1": t("Drink", bold=True), "B1": t("Sold", "right", True), "C1": t("Price", "right", True), "A2": t("Mango"), "B2": t("12", "right"), "C2": t("5", "right")}, sel="C2")
    g2, c2 = grid(388, 216, 2, 2, cw=92, rh=44, hw=34, hh=30, size=18, cells={"A1": t("Drink", bold=True), "B1": t("Price", "right", True), "A2": t("Mango"), "B2": t("5", "right")}, sel="B2")
    parts += [*g1, *g2, text(158, 206, "Orders sheet", size=19, bold=True), text(498, 206, "Prices sheet", size=19, bold=True),
              arrow("M560 340V366H254V342", color=XL, width=4), text(407, 390, "The value comes from here", size=18),
              box(24, 408, 592, 50, AMBER, rx=10, sw=2), text(320, 440, "A space in the name? Use quotes: ='Price list'!B2", size=20, bold=True)]
    write("sheet-reference-parts.svg", svg("The formula =Prices!B2 split into three parts: the sheet name Prices, an exclamation mark, and the cell B2. An arrow goes from cell C2 on the Orders sheet to cell B2 on the Prices sheet", parts))

    # 3. Freeze panes
    names = ["Stop", "Mill Lane", "Castle Hill", "Museum", "Station", "Library"]
    cells = {f"A{r}": t(n, bold=r == 1) for r, n in enumerate(names, 1)}
    for c, h, v in zip("BCDE", ["Mon", "Tue", "Wed", "Thu"], [41, 63, 28, 55]):
        cells[f"{c}1"] = t(h, "right", True)
        cells |= {f"{c}{r}": t(str(v + r * 3), "right") for r in range(2, 7)}
    g, cb = grid(24, 62, 5, 6, cw=78, rh=40, hw=36, hh=30, size=18, cells=cells, sel="B2", shade_col="A", shade_row=1, widths={"A": 128})
    x, y, w, h = cb("B2")
    parts = [text(320, 38, "Click B2, then Freeze Panes", size=26, bold=True), *g,
             f'<path d="M24 {y}H{500}M{x} 62V{332}" stroke="#1e293b" stroke-width="5"/>',
             text(562, 118, "stays", size=20, bold=True), text(562, 220, "scrolls", size=20, bold=True),
             box(24, 352, 288, 104, AMBER, rx=12, sw=2), text(168, 388, "Above B2:", size=21, bold=True), text(168, 422, "row 1 is frozen", size=21),
             box(328, 352, 288, 104, BLUE, rx=12, sw=2), text(472, 388, "To the left of B2:", size=21, bold=True), text(472, 422, "column A is frozen", size=21)]
    write("freeze-panes-split.svg", svg("A sheet with cell B2 selected. Row 1 is above B2 and column A is to the left of B2, and both are shaded to show they are frozen. The rest of the sheet scrolls", parts))

    # 4. Comment or note
    parts = [text(320, 38, "Comment or note?", size=26, bold=True),
             box(24, 62, 288, 290, PURPLE, rx=12, sw=3), text(168, 98, "Comment", size=25, bold=True), text(168, 128, "To discuss a cell", size=20),
             box(44, 148, 248, 76, WHITE_BOX, rx=8, sw=2), text(58, 176, "Ana", size=18, bold=True, anchor="start"), text(58, 206, "Is 3 correct?", size=20, anchor="start"),
             box(72, 236, 220, 76, WHITE_BOX, rx=8, sw=2), text(86, 264, "Ben (reply)", size=18, bold=True, anchor="start"), text(86, 294, "Yes, I counted.", size=20, anchor="start"),
             text(168, 340, "Has replies", size=20, bold=True),
             box(328, 62, 288, 290, AMBER, rx=12, sw=3), text(472, 98, "Note", size=25, bold=True), text(472, 128, "To explain a cell", size=20),
             box(348, 148, 248, 110, NOTE, rx=2, sw=2), text(362, 190, "The price is for", size=20, anchor="start"), text(362, 220, "one slice.", size=20, anchor="start"),
             text(472, 340, "No replies", size=20, bold=True),
             box(24, 372, 592, 82, GREEN, rx=12, sw=2), text(320, 406, "Neither one changes the value in the cell.", size=22, bold=True), text(320, 436, "Formulas do not see the words.", size=20)]
    write("comment-or-note.svg", svg("Two cells side by side. The comment asks a question and has a reply under it. The note is a short yellow reminder with no reply box", parts))

    # 5. Unlock, then protect
    parts = [text(320, 38, "Unlock first, protect last", size=26, bold=True)]
    for k, (n, a, b) in enumerate((("1", "Select", "the input cells"), ("2", "Untick Locked", "Format Cells"), ("3", "Protect Sheet", "Review tab"))):
        x = 24 + k * 204
        parts += [box(x, 60, 184, 124, BLUE, rx=12, sw=3), text(x + 92, 94, n, size=27, bold=True), text(x + 92, 130, a, size=21, bold=True), text(x + 92, 162, b, size=18)]
        if k < 2:
            parts.append(arrow(f"M{x + 186} 122H{x + 202}", color=LINE))
    g, cb = grid(60, 210, 2, 3, cw=120, rh=44, hw=40, hh=30, size=19, widths={"A": 180, "B": 110},
                 cells={"A1": t("Save each week"), "B1": t("15", "right"), "A2": t("Weeks"), "B2": t("20", "right"), "A3": t("Total saved", bold=True), "B3": t("300", "right", True)})
    parts += [*g, padlock(412, 246, 0.8, "#15803d", True), padlock(412, 290, 0.8, "#15803d", True), padlock(412, 334, 0.8, "#b91c1c"),
              text(456, 272, "can change", size=19, anchor="start"), text(456, 316, "can change", size=19, anchor="start"), text(456, 360, "cannot change", size=19, bold=True, anchor="start"),
              box(24, 398, 592, 58, AMBER, rx=12, sw=2), text(320, 434, "Every cell starts locked, so unlock the inputs.", size=21, bold=True)]
    write("lock-then-protect.svg", svg("Three steps in order. Step 1: select the input cells. Step 2: untick Locked. Step 3: protect the sheet. The input cells can still be changed and the formula cannot", parts))

    # 6. Three kinds of protection
    parts = [text(320, 38, "What does each one guard?", size=26, bold=True)]
    for k, (name, what, stops, col) in enumerate((("Protect Sheet", "the cells", "Stops typing over formulas", BLUE), ("Protect Workbook", "the sheet tabs", "Stops deleting or renaming sheets", AMBER),
                                                  ("Password to open", "the whole file", "Stops people reading the data", RED))):
        y = 62 + k * 112
        parts += [box(24, y, 592, 98, col, rx=12, sw=3), padlock(48, y + 26, 1.05, col[1]), text(108, y + 42, name, size=24, bold=True, anchor="start"), text(592, y + 42, what, size=22, bold=True, anchor="end"),
                  text(108, y + 76, stops, size=20, anchor="start")]
    parts += [box(24, 402, 592, 54, GREEN, rx=12, sw=2), text(320, 436, "You can use more than one at the same time.", size=21, bold=True)]
    write("three-kinds-of-protection.svg", svg("Three kinds of protection. Protect Sheet guards the cells. Protect Workbook guards the sheet tabs. A password to open guards the whole file", parts))

    # 7. Inputs, calculations, results
    parts = [text(320, 38, "Give each job its own area", size=26, bold=True)]
    for k, (name, a, b, col) in enumerate((("Inputs", "Guests: 12", "Slices each: 3", AMBER), ("Calculations", "Slices needed", "=B4*B5", BLUE), ("Results", "Pizzas to buy", "5", GREEN))):
        y = 60 + k * 112
        parts += [box(24, y, 330, 92, col, rx=12, sw=3), text(189, y + 36, name, size=24, bold=True), text(189, y + 70, {0: "Guests 12, slices 3", 1: "=B4*B5", 2: "Pizzas to buy: 5"}[k], size=21, mono=k == 1),
                  text(376, y + 40, {0: "The user types here.", 1: "The formulas do the work.", 2: "The user reads these."}[k], size=19, bold=True, anchor="start"),
                  text(376, y + 68, {0: "Unlocked", 1: "Locked", 2: "Locked"}[k], size=19, anchor="start")]
        if k < 2:
            parts.append(arrow(f"M189 {y + 94}V{y + 110}", color=LINE))
    parts += [box(24, 398, 592, 58, GREY_BOX, rx=12, sw=2), text(320, 434, "In a big workbook, use one sheet for each area.", size=21, bold=True)]
    write("inputs-calculations-results.svg", svg("A sheet split into three labelled areas: inputs that the user types, calculations that hold the formulas, and results that show the answer. An arrow goes from each area to the next", parts))


if __name__ == "__main__":
    section_1()
