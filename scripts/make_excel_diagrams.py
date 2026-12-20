"""Draws the SVG diagrams for Excel Basic into images/excel-course/.

Run:  python3 scripts/make_excel_diagrams.py
Same look as the other course diagrams (scripts/make_html_diagrams.py): white background, Arial text, thick lines, 640 x 480,
text 17px or larger. Pictures of Excel are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, GREEN, AMBER, RED, svg, text, box, arrow  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "excel-course"
OUT.mkdir(parents=True, exist_ok=True)
XL = "#107c41"          # Excel green (selected cell)
HEAD = "#e5e7eb"        # column letters and row numbers
GRIDL = "#94a3b8"


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def grid(x, y, cols, rows, cw=90, rh=40, hw=44, hh=32, cells=None, sel=None, size=20, shade_col=None, shade_row=None, widths=None):
    """A small spreadsheet: column letters, row numbers and cells. cells: {"B2": ("text", "left"|"right"|"center", bold)}.
    Returns (parts, cell_box) where cell_box(key) gives (x, y, w, h) of a cell."""
    cells = cells or {}
    widths = widths or {}
    xs = [x + hw]
    for c in range(cols):
        xs.append(xs[-1] + widths.get(chr(65 + c), cw))
    out = [f'<rect x="{x}" y="{y}" width="{xs[-1] - x}" height="{hh + rows * rh}" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>',
           f'<rect x="{x}" y="{y}" width="{xs[-1] - x}" height="{hh}" fill="{HEAD}"/>',
           f'<rect x="{x}" y="{y}" width="{hw}" height="{hh + rows * rh}" fill="{HEAD}"/>']
    if shade_col:
        c = ord(shade_col) - 65
        out.append(f'<rect x="{xs[c]}" y="{y + hh}" width="{xs[c + 1] - xs[c]}" height="{rows * rh}" fill="#dbeafe"/>')
    if shade_row:
        out.append(f'<rect x="{x + hw}" y="{y + hh + (shade_row - 1) * rh}" width="{xs[-1] - x - hw}" height="{rh}" fill="#fef3c7"/>')
    for c in range(cols + 1):
        out.append(f'<path d="M{xs[c]} {y}V{y + hh + rows * rh}" stroke="{GRIDL}" stroke-width="1.5"/>')
    for r in range(rows + 1):
        out.append(f'<path d="M{x} {y + hh + r * rh}H{xs[-1]}" stroke="{GRIDL}" stroke-width="1.5"/>')
    for c in range(cols):
        out.append(text((xs[c] + xs[c + 1]) / 2, y + hh - 9, chr(65 + c), size=size - 2, bold=True))
    for r in range(rows):
        out.append(text(x + hw / 2, y + hh + r * rh + rh / 2 + 7, str(r + 1), size=size - 2, bold=True))

    def cell_box(key):
        c, r = ord(key[0]) - 65, int(key[1:]) - 1
        return xs[c], y + hh + r * rh, xs[c + 1] - xs[c], rh

    for key, (s, align, bold) in cells.items():
        cx, cy, w, h = cell_box(key)
        tx = cx + 8 if align == "left" else cx + w - 8 if align == "right" else cx + w / 2
        out.append(text(tx, cy + h / 2 + 7, s, size=size, anchor={"left": "start", "right": "end"}.get(align, "middle"), bold=bold))
    if sel:
        cx, cy, w, h = cell_box(sel)
        out.append(f'<rect x="{cx}" y="{cy}" width="{w}" height="{h}" fill="none" stroke="{XL}" stroke-width="4"/>')
    return out, cell_box


def t(s, align="left", bold=False):
    return (s, align, bold)


def section_1():
    # Course page picture: a small grid, B3 selected, the Name Box shows B3
    g, cb = grid(40, 120, 3, 4, cw=120, rh=44, hw=46, hh=34, size=22,
                 cells={"A1": t("Item", bold=True), "B1": t("Cost", bold=True), "A2": t("Pens"), "B2": t("2", "right"),
                        "A3": t("Ruler"), "B3": t("1", "right"), "A4": t("Total", bold=True), "B4": t("3", "right", True)}, sel="B3")
    parts = [box(40, 52, 96, 46, ("#ffffff", LINE), rx=4, sw=2), text(88, 84, "B3", size=24, bold=True),
             text(156, 84, "fx", size=22, italic=True, fill=LINE),
             box(184, 52, 262, 46, ("#ffffff", LINE), rx=4, sw=2), text(196, 84, "1", size=22, anchor="start"),
             *g]
    write("section-1-meet-the-spreadsheet.svg", svg("A small spreadsheet grid with columns A to C and rows 1 to 4. The cell B3 is selected, and the Name Box above the grid shows B3", parts, h=340, w=480))

    # 1. Paper list vs spreadsheet
    paper = [f'<rect x="24" y="80" width="270" height="300" rx="6" fill="#fffbeb" stroke="#b45309" stroke-width="3"/>']
    for k in range(6):
        paper.append(f'<path d="M40 {148 + k * 40}H278" stroke="#fcd34d" stroke-width="2"/>')
    paper += [text(159, 124, "Shopping", size=24, bold=True, fill="#92400e"),
              text(44, 176, "Pens", size=22, anchor="start", fill="#1e293b", italic=True), text(262, 176, "2", size=22, anchor="end", italic=True),
              text(44, 216, "Ruler", size=22, anchor="start", italic=True), text(262, 216, "1", size=22, anchor="end", italic=True),
              text(44, 256, "Paper", size=22, anchor="start", italic=True), text(262, 256, "3", size=22, anchor="end", italic=True),
              '<path d="M200 276H270" stroke="#1e293b" stroke-width="2"/>',
              text(44, 300, "Total", size=22, anchor="start", bold=True, italic=True), text(262, 300, "6", size=22, anchor="end", bold=True, italic=True),
              text(159, 350, "You add it up", size=20, fill="#92400e", bold=True)]
    g, cb = grid(336, 110, 2, 5, cw=118, rh=46, hw=44, hh=32, size=21,
                 cells={"A1": t("Item", bold=True), "B1": t("Cost", bold=True), "A2": t("Pens"), "B2": t("2", "right"),
                        "A3": t("Ruler"), "B3": t("1", "right"), "A4": t("Paper"), "B4": t("3", "right"),
                        "A5": t("Total", bold=True), "B5": t("6", "right", True)}, sel="B5")
    parts = [text(320, 42, "Paper list or spreadsheet?", size=26, bold=True), *paper, *g,
             text(477, 400, "It adds up for you", size=20, bold=True, fill=XL),
             box(60, 416, 520, 52, GREEN, rx=10),
             text(320, 449, "Change a number and the total changes too", size=21, bold=True)]
    write("paper-vs-spreadsheet.svg", svg("A shopping list written on paper with a total worked out by hand, beside the same list in a spreadsheet grid where the total cell works it out by itself", parts))

    # 2. The labelled grid
    g, cb = grid(120, 92, 5, 5, cw=82, rh=48, hw=48, hh=34, size=22, shade_col="C", shade_row=2,
                 cells={"C2": t("C2", "center", True)}, sel="C2")
    parts = [text(320, 40, "Columns, rows and cells", size=26, bold=True), *g,
             text(325, 76, "Column C goes down", size=20, bold=True, fill=BLUE[1]),
             text(100, 128, "Row 2", size=20, bold=True, fill=AMBER[1], anchor="end"),
             text(100, 152, "goes", size=20, bold=True, fill=AMBER[1], anchor="end"), text(100, 176, "across", size=20, bold=True, fill=AMBER[1], anchor="end"),
             arrow("M102 150H116", color=AMBER[1], width=4),
             box(110, 398, 420, 64, GREEN, rx=10),
             text(320, 428, "Column letter + row number", size=21, bold=True),
             text(320, 452, "C2 is column C, row 2", size=20)]
    write("grid-labelled.svg", svg("A grid with columns A to E across the top and rows 1 to 5 down the side. Column C is shaded and labelled column, row 2 is shaded and labelled row, and the cell where they meet is labelled C2", parts))

    # 3. The Excel window: a smaller window on the left, labels in a column on the right
    W = 420
    parts = [text(320, 32, "The Excel window", size=26, bold=True),
             f'<rect x="16" y="48" width="{W}" height="420" rx="8" fill="#f8fafc" stroke="{LINE}" stroke-width="2"/>',
             f'<rect x="16" y="48" width="{W}" height="30" rx="8" fill="{XL}"/>', f'<rect x="16" y="66" width="{W}" height="12" fill="{XL}"/>',
             text(16 + W / 2, 69, "Book1 - Excel", size=17, fill="#ffffff", bold=True)]
    tx = 26
    for name in ("File", "Home", "Insert", "Formulas", "Data"):
        w = len(name) * 10 + 14
        parts.append(text(tx + w / 2, 100, name, size=17, bold=name == "Home", fill=INK))
        if name == "Home":
            parts.append(f'<path d="M{tx + 4} 106H{tx + w - 4}" stroke="{XL}" stroke-width="3"/>')
        tx += w + 6
    parts += [f'<rect x="24" y="112" width="{W - 16}" height="40" rx="4" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>']
    for k in range(8):
        parts.append(f'<rect x="{34 + k * 48}" y="119" width="36" height="26" rx="4" fill="#e2e8f0"/>')
    parts += [f'<rect x="24" y="196" width="70" height="32" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', text(59, 219, "B3", size=19, bold=True),
              text(106, 219, "fx", size=18, italic=True, fill=LINE),
              f'<rect x="124" y="196" width="{W - 116}" height="32" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', text(134, 219, "=B1+B2", size=19, anchor="start", mono=True)]
    g, cb = grid(24, 238, 4, 4, cw=86, rh=34, hw=36, hh=26, size=18, cells={"B1": t("4", "right"), "B2": t("5", "right"), "B3": t("9", "right")}, sel="B3")
    parts += g
    parts += [f'<path d="M34 410V440h86V410" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', text(77, 432, "Sheet1", size=17, bold=True),
              text(140, 433, "+", size=22, fill=LINE, bold=True)]
    def lab(y, s, col=AMBER):
        return [box(456, y - 22, 168, 32, col, rx=8, sw=2), text(540, y, s, size=18, bold=True)]
    parts += lab(104, "Ribbon tabs") + [arrow("M454 100H386", width=3)]
    parts += lab(140, "Ribbon buttons") + [arrow("M454 134H420", width=3)]
    parts += lab(186, "Formula bar", BLUE) + [arrow("M454 186C440 190 430 198 420 204", width=3)]
    parts += lab(300, "The grid") + [arrow("M454 296H404", width=3)]
    parts += lab(432, "Sheet tab") + [arrow("M454 428H156", width=3)]
    parts += [box(24, 158, 120, 30, GREEN, rx=8, sw=2), text(84, 179, "Name Box", size=17, bold=True), arrow("M60 188V194", width=3)]
    write("excel-window.svg", svg("A drawing of the Excel window with labels: the ribbon with tabs across the top, the Name Box showing B3, the formula bar next to it, the grid of cells, and the sheet tab called Sheet1 at the bottom", parts))

    # 4. Text on the left, numbers on the right
    g, cb = grid(70, 96, 2, 4, cw=200, rh=56, hw=50, hh=36, size=24,
                 cells={"A1": t("Pet", bold=True), "B1": t("Weight", bold=True), "A2": t("Cat"), "B2": t("4", "right"),
                        "A3": t("Dog"), "B3": t("12 kg"), "A4": t("Rabbit"), "B4": t("2", "right")})
    x3, y3, w3, h3 = cb("B3")
    parts = [text(320, 42, "Text left, numbers right", size=26, bold=True), *g,
             f'<rect x="{x3 + 3}" y="{y3 + 3}" width="{w3 - 6}" height="{h3 - 6}" fill="none" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="8 5"/>',
             box(40, 366, 270, 92, BLUE, rx=10), text(175, 398, "Text: on the left", size=21, bold=True), text(175, 428, "Cat, Dog, Rabbit", size=20),
             box(330, 366, 270, 92, RED, rx=10), text(465, 398, "12 kg is text!", size=21, bold=True), text(465, 428, "It cannot be added", size=20)]
    write("text-vs-numbers.svg", svg("Two columns of cells. In the first, the words Cat, Dog and Rabbit line up on the left. In the second, the numbers 4, 12 and 2 line up on the right, except 12 kg, which lines up on the left because it is text", parts))

    # 5. Column width: drag or double-click the line between the letters
    g, cb = grid(80, 90, 2, 3, cw=150, rh=52, hw=50, hh=44, size=22, widths={"A": 150, "B": 150},
                 cells={"A1": t("Planet", bold=True), "B1": t("Moons", bold=True), "A2": t("Mercury"), "B2": t("0", "right"), "A3": t("Jupiter (the b"), "B3": t("95", "right")})
    lx = 80 + 50 + 150
    parts = [text(320, 42, "Make a column wider", size=26, bold=True), *g,
             f'<path d="M{lx} 84V140" stroke="{RED[1]}" stroke-width="5"/>',
             f'<path d="M{lx - 30} 112H{lx + 30}M{lx - 30} 112l10 -8M{lx - 30} 112l10 8M{lx + 30} 112l-10 -8M{lx + 30} 112l-10 8" stroke="{INK}" stroke-width="3" fill="none"/>',
             text(470, 100, "", size=18),
             box(40, 318, 270, 100, AMBER, rx=10), text(175, 356, "Drag the line", size=21, bold=True), text(175, 386, "to any width", size=20),
             box(330, 318, 270, 100, GREEN, rx=10), text(465, 352, "Double-click it", size=21, bold=True), text(465, 380, "to fit the", size=20), text(465, 404, "longest entry", size=20),
             text(320, 456, "The line is on the right of the column letter", size=20, fill=LINE)]
    write("column-width.svg", svg("The top of a sheet with column letters A and B. A pointer with two arrows sits on the line between A and B, showing where to drag or double-click to make column A wider", parts))


PURPLE = ("#f3e8ff", "#7e22ce")


def section_2():
    # Course page picture: a total worked out by a formula, B4 selected
    g, cb = grid(40, 120, 3, 4, cw=120, rh=44, hw=46, hh=34, size=22,
                 cells={"A1": t("Item", bold=True), "B1": t("Cost", bold=True), "A2": t("Pens"), "B2": t("2", "right"),
                        "A3": t("Ruler"), "B3": t("5", "right"), "A4": t("Total", bold=True), "B4": t("7", "right", True)}, sel="B4")
    parts = [box(40, 52, 96, 46, ("#ffffff", LINE), rx=4, sw=2), text(88, 84, "B4", size=24, bold=True),
             text(156, 84, "fx", size=22, italic=True, fill=LINE),
             box(184, 52, 262, 46, ("#ffffff", LINE), rx=4, sw=2), text(196, 84, "=B2+B3", size=22, anchor="start", mono=True), *g]
    write("section-2-your-first-formulas.svg", svg("A small spreadsheet where the formula bar shows =B2+B3 and the selected cell B4 shows the result, 7", parts, h=340, w=480))

    # 1. A formula and its result
    g, cb = grid(120, 214, 3, 3, cw=100, rh=44, hw=44, hh=30, size=22, cells={"B2": t("5", "right", True)}, sel="B2")
    parts = [text(320, 36, "A formula and its result", size=26, bold=True),
             box(40, 52, 250, 64, BLUE, rx=10), text(165, 82, "The formula bar shows", size=19, bold=True), text(165, 106, "what you typed", size=19),
             arrow("M165 118V138", width=3),
             box(40, 140, 80, 40, ("#ffffff", LINE), rx=4, sw=2), text(80, 168, "B2", size=22, bold=True), text(142, 168, "fx", size=20, italic=True, fill=LINE),
             box(170, 140, 300, 40, ("#ffffff", LINE), rx=4, sw=2), text(184, 169, "=2+3", size=24, anchor="start", mono=True, bold=True),
             *g,
             box(472, 262, 150, 76, GREEN, rx=10), text(547, 293, "The cell shows", size=19, bold=True), text(547, 319, "the result", size=19),
             arrow("M470 306H368", width=3),
             box(60, 400, 520, 56, AMBER, rx=10), text(320, 435, "A formula always starts with =", size=23, bold=True)]
    write("formula-and-result.svg", svg("A cell showing the result 5 with the formula bar above it showing =2+3, and an arrow from the formula bar to the cell labelled Excel works it out", parts))

    # 2. Four operators
    def op(x, y, col, sign, name, eg, res, big=58, dy=0):
        return [box(x, y, 280, 150, col, rx=12), text(x + 62, y + 92 + dy, sign, size=big, bold=True),
                text(x + 180, y + 52, name, size=22, bold=True), text(x + 180, y + 92, eg, size=26, mono=True, bold=True), text(x + 180, y + 126, res, size=20)]
    parts = [text(320, 38, "Four signs for four jobs", size=26, bold=True),
             *op(30, 60, BLUE, "+", "Add", "=8+2", "shows 10"), *op(330, 60, AMBER, "-", "Take away", "=8-2", "shows 6"),
             *op(30, 230, GREEN, "*", "Multiply", "=8*2", "shows 16", big=96, dy=26), *op(330, 230, PURPLE, "/", "Divide", "=8/2", "shows 4"),
             box(60, 404, 520, 56, RED, rx=10), text(320, 439, "Use * and /, not \u00d7 and \u00f7", size=23, bold=True)]
    write("four-operators.svg", svg("Four boxes, one for each sign. The plus sign adds and =8+2 shows 10. The minus sign takes away and =8-2 shows 6. The asterisk multiplies and =8*2 shows 16. The forward slash divides and =8/2 shows 4", parts))

    # 3. Typed numbers or cell references
    def panel(x, col, head, formula, now, result, cap, capcol):
        return [box(x, 60, 280, 330, col, rx=12), text(x + 140, 100, head, size=24, bold=True), text(x + 140, 156, formula, size=34, mono=True, bold=True),
                text(x + 140, 214, "The bus fare changes", size=20), text(x + 140, 240, "from 3 to 5", size=20),
                box(x + 70, 266, 140, 64, ("#ffffff", LINE), rx=6, sw=2), text(x + 140, 312, result, size=40, bold=True, fill=capcol),
                text(x + 140, 366, cap, size=21, bold=True, fill=capcol)]
    parts = [text(320, 38, "Typed numbers or cell references?", size=26, bold=True),
             *panel(30, RED, "Typed numbers", "=3+4", 3, "7", "Stuck at 7", RED[1]),
             *panel(330, GREEN, "Cell references", "=B2+B3", 3, "9", "Updates to 9", GREEN[1]),
             text(320, 436, "B2 holds the bus fare and B3 holds the lunch price", size=20, fill=LINE)]
    write("typed-vs-reference.svg", svg("Two formulas side by side. =3+4 uses typed numbers, so when the bus fare changes from 3 to 5 the answer stays 7. =B2+B3 uses cell references, so the answer changes to 9", parts))

    # 4. Order of operations
    def row(y, n, col, name, signs):
        return [box(60, y, 520, 76, col, rx=12), f'<circle cx="104" cy="{y + 38}" r="24" fill="{col[1]}"/>', text(104, y + 47, str(n), size=26, bold=True, fill="#ffffff"),
                text(150, y + 47, name, size=25, anchor="start", bold=True), text(556, y + 49, signs, size=30, anchor="end", mono=True, bold=True)]
    parts = [text(320, 38, "The order Excel works in", size=26, bold=True),
             *row(58, 1, BLUE, "Brackets", "( )"), *row(148, 2, GREEN, "Powers", "^"), *row(238, 3, AMBER, "Multiply and divide", "* /"), *row(328, 4, PURPLE, "Add and take away", "+ -"),
             box(60, 420, 520, 48, ("#ffffff", LINE), rx=10), text(320, 452, "Signs on the same step go from left to right", size=21, bold=True)]
    write("order-of-operations.svg", svg("Four numbered steps showing the order Excel works in: 1 brackets, 2 powers with the ^ sign, 3 multiply and divide with * and /, 4 add and subtract with + and -. Signs on the same step go left to right", parts))

    # 5. Inputs, formulas and results
    def col3(x, colr, head, lines):
        out = [box(x, 70, 160, 250, colr, rx=12), text(x + 80, 106, head, size=23, bold=True)]
        for k, (s, mono) in enumerate(lines):
            out.append(text(x + 80, 160 + k * 46, s, size=20 if not mono else 22, mono=mono, bold=mono))
        return out
    parts = [text(320, 36, "Inputs, formulas and results", size=26, bold=True),
             *col3(24, BLUE, "Inputs", [("Per week", False), ("6", True), ("Weeks", False), ("10", True)]),
             *col3(240, AMBER, "Formulas", [("Total saved", False), ("=B1*B2", True), ("Still needed", False), ("=B4-B3", True)]),
             *col3(456, GREEN, "Results", [("Total saved", False), ("60", True), ("Still needed", False), ("140", True)]),
             arrow("M186 195H238", width=4), arrow("M402 195H454", width=4),
             box(60, 352, 520, 100, ("#ffffff", LINE), rx=12), text(320, 392, "Change an input and Excel", size=23, bold=True), text(320, 424, "recalculates the results", size=23, bold=True)]
    write("inputs-and-answers.svg", svg("Three boxes in a row joined by arrows: inputs you type (saved each week and weeks), formulas that work out the answers, and results (total saved and still needed). A note says change an input and the results change", parts))

    # 6. Error values
    def err(x, code, formula, note, cap):
        return [box(x, 60, 280, 280, RED, rx=12), text(x + 140, 98, note, size=21), box(x + 50, 118, 180, 64, ("#ffffff", LINE), rx=6, sw=2),
                text(x + 140, 162, code, size=32, bold=True, fill=RED[1]), text(x + 140, 226, formula, size=30, mono=True, bold=True),
                text(x + 140, 278, cap, size=22, bold=True)]
    parts = [text(320, 38, "Two common error values", size=26, bold=True),
             *err(30, "#DIV/0!", "=10/0", "Dividing by zero", "Nothing to share out"),
             *err(330, "#VALUE!", "=A1*2", "A1 says apples", "Maths with text"),
             box(60, 372, 520, 90, AMBER, rx=12), text(320, 410, "An error is Excel telling you", size=23, bold=True), text(320, 442, "where to look", size=23, bold=True)]
    write("error-values.svg", svg("Two cells that show errors. The first holds =10/0 and shows #DIV/0! because it divides by zero. The second holds =A1*2 where A1 says apples, and shows #VALUE! because it does maths with text", parts))


if __name__ == "__main__":
    section_1()
    section_2()
