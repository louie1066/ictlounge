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
GREY_BOX = ("#e2e8f0", "#475569")
WHITE_BOX = ("#ffffff", "#475569")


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


def section_3():
    # Course page picture: a total worked out by SUM, B4 selected, B1:B3 shaded
    g, cb = grid(40, 120, 3, 4, cw=120, rh=44, hw=46, hh=34, size=22,
                 cells={"A1": t("Pens"), "B1": t("2", "right"), "A2": t("Ruler"), "B2": t("5", "right"),
                        "A3": t("Glue"), "B3": t("3", "right"), "A4": t("Total", bold=True), "B4": t("10", "right", True)}, sel="B4")
    x0, y0, w0, h0 = cb("B1")
    x1, y1, w1, h1 = cb("B3")
    parts = [box(40, 52, 96, 46, ("#ffffff", LINE), rx=4, sw=2), text(88, 84, "B4", size=24, bold=True),
             text(156, 84, "fx", size=22, italic=True, fill=LINE),
             box(184, 52, 280, 46, ("#ffffff", LINE), rx=4, sw=2), text(196, 84, "=SUM(B1:B3)", size=22, anchor="start", mono=True), *g,
             f'<rect x="{x0}" y="{y0}" width="{w0}" height="{y1 + h1 - y0}" fill="#bfdbfe" fill-opacity="0.45" stroke="#1d4ed8" stroke-width="3" stroke-dasharray="7 5"/>']
    write("section-3-functions.svg", svg("A small spreadsheet where the formula bar shows =SUM(B1:B3), the cells B1 to B3 are outlined, and the selected cell B4 shows the total, 10", parts, h=340, w=480))

    # 1. The long way or a function
    parts = [text(320, 38, "Same answer, shorter formula", size=26, bold=True),
             box(30, 60, 580, 140, RED, rx=12), text(320, 96, "The long way", size=23, bold=True),
             text(320, 144, "=B2+B3+B4+B5+B6+B7+B8+B9", size=26, mono=True, bold=True), text(320, 180, "Long to type, easy to get wrong", size=20),
             text(320, 236, "Both show the same total", size=21, bold=True),
             box(30, 254, 580, 140, GREEN, rx=12), text(320, 290, "With the SUM function", size=23, bold=True),
             text(320, 338, "=SUM(B2:B9)", size=38, mono=True, bold=True), text(320, 374, "Short and clear", size=20),
             box(60, 414, 520, 56, AMBER, rx=10), text(320, 449, "A function is a ready-made formula", size=23, bold=True)]
    write("long-formula-vs-function.svg", svg("Two formulas that give the same total. The long way is =B2+B3+B4+B5+B6+B7+B8+B9. With the SUM function it is just =SUM(B2:B9), which is shorter and clearer", parts))

    # 2. Parts of a function
    cw, pad, gap = 29, 12, 6
    pieces = [("=", AMBER), ("SUM", BLUE), ("(", GREY_BOX), ("B2:B5", GREEN), (")", GREY_BOX)]
    total = sum(cw * len(s_) + 2 * pad for s_, _ in pieces) + gap * 4
    x = (640 - total) / 2
    parts = [text(320, 38, "The parts of a function", size=26, bold=True)]
    xs = []
    for s_, col in pieces:
        w = cw * len(s_) + 2 * pad
        parts += [box(x, 110, w, 84, col, rx=8, sw=3), text(x + w / 2, 166, s_, size=48, mono=True, bold=True)]
        xs.append((x, w))
        x += w + gap
    cx = [a + b / 2 for a, b in xs]
    parts += [text(cx[0], 86, "Equals", size=20, bold=True), text(cx[2] - 20, 86, "Open", size=20, bold=True), text(cx[4] + 20, 86, "Close", size=20, bold=True),
              arrow(f"M{cx[0]} 92V106", width=3), arrow(f"M{cx[2]} 92V106", width=3), arrow(f"M{cx[4]} 92V106", width=3),
              arrow(f"M{cx[1]} 262V200", width=3), text(cx[1], 292, "Name", size=23, bold=True), text(cx[1], 318, "of the function", size=19),
              arrow(f"M{cx[3]} 262V200", width=3), text(cx[3], 292, "Argument", size=23, bold=True), text(cx[3], 318, "what it works on", size=19),
              box(60, 372, 520, 84, AMBER, rx=12), text(320, 408, "=SUM(B2:B5) adds up the numbers", size=22, bold=True), text(320, 438, "in B2, B3, B4 and B5", size=22, bold=True)]
    write("parts-of-a-function.svg", svg("The function =SUM(B2:B5) split into parts: the equals sign, the name SUM, an opening bracket, the argument B2:B5 that says what it works on, and a closing bracket", parts))

    # 3. SUM adds up a range
    g, cb = grid(30, 70, 3, 6, cw=100, rh=40, hw=44, hh=32, size=22,
                 cells={"A1": t("Day", bold=True), "B1": t("Cakes", "right", True), "A2": t("Mon"), "B2": t("12", "right"), "A3": t("Tue"), "B3": t("9", "right"),
                        "A4": t("Wed"), "B4": t("15", "right"), "A5": t("Thu"), "B5": t("11", "right"), "A6": t("Total", bold=True), "B6": t("47", "right", True)}, sel="B6")
    bx, by, bw, bh = cb("B2")
    ex, ey, ew, eh = cb("B5")
    parts = [text(320, 36, "SUM adds up the cells in the range", size=26, bold=True), *g,
             f'<rect x="{bx}" y="{by}" width="{bw}" height="{ey + eh - by}" fill="#bfdbfe" fill-opacity="0.5" stroke="#1d4ed8" stroke-width="3"/>',
             box(396, 80, 220, 66, ("#ffffff", LINE), rx=6, sw=2), text(506, 124, "=SUM(B2:B5)", size=26, mono=True, bold=True),
             arrow("M404 214H284", width=3), text(510, 208, "The range B2:B5", size=20, bold=True), text(510, 234, "the cells to add up", size=19),
             arrow("M404 322H284", width=3), text(510, 316, "The total goes", size=20, bold=True), text(510, 342, "in B6", size=20, bold=True),
             box(60, 396, 520, 64, AMBER, rx=10), text(320, 436, "12 + 9 + 15 + 11 = 47", size=26, bold=True)]
    write("sum-a-range.svg", svg("A column of cake sales in B2 to B5 is outlined in blue. The formula =SUM(B2:B5) in B6 adds them up: 12 plus 9 plus 15 plus 11 makes 47", parts))

    # 4. AutoSum steps
    g, cb = grid(40, 196, 2, 5, cw=130, rh=38, hw=44, hh=30, size=22, widths={"A": 100, "B": 160},
                 cells={"B1": t("6", "right"), "B2": t("4", "right"), "B3": t("9", "right"), "B4": t("5", "right"), "B5": t("=SUM(B1:B4)", "right", True)}, sel="B5")
    dx, dy, dw, dh = cb("B1")
    ex, ey, ew, eh = cb("B4")
    parts = [text(320, 34, "AutoSum types SUM for you", size=26, bold=True),
             box(30, 50, 580, 124, ("#f1f5f9", LINE), rx=8, sw=2),
             text(70, 78, "File", size=20), box(104, 58, 70, 30, ("#ffffff", XL), rx=4, sw=3), text(139, 80, "Home", size=20, bold=True), text(212, 78, "Insert", size=20), text(300, 78, "Formulas", size=20),
             f'<path d="M30 92H610" stroke="{GRIDL}" stroke-width="2"/>',
             box(398, 100, 190, 52, GREEN, rx=8), text(430, 138, "\u03a3", size=34, bold=True), text(506, 134, "AutoSum", size=22, bold=True),
             text(493, 168, "Editing", size=16, fill=LINE), *g,
             f'<rect x="{dx}" y="{dy}" width="{dw}" height="{ey + eh - dy}" fill="none" stroke="#1d4ed8" stroke-width="3" stroke-dasharray="8 5"/>',
             f'<circle cx="372" cy="126" r="16" fill="{XL}"/>', text(372, 133, "2", size=20, bold=True, fill="#ffffff"),
             f'<circle cx="392" cy="270" r="16" fill="{XL}"/>', text(392, 277, "1", size=20, bold=True, fill="#ffffff"),
             text(418, 268, "Click the cell under", size=19, anchor="start", bold=True), text(418, 292, "the numbers first", size=19, anchor="start", bold=True),
             f'<circle cx="392" cy="352" r="16" fill="{XL}"/>', text(392, 359, "3", size=20, bold=True, fill="#ffffff"),
             text(418, 350, "Check the dotted", size=19, anchor="start", bold=True), text(418, 374, "line, press Enter", size=19, anchor="start", bold=True),
             box(60, 430, 520, 42, AMBER, rx=10), text(320, 459, "Shortcut: Alt + =   (Mac: Command + Shift + T)", size=20, bold=True)]
    write("autosum-steps.svg", svg("The Home tab of the ribbon with the AutoSum button, then a column of numbers with a dotted line round them and =SUM(B1:B4) in the cell below. Click the cell under the numbers, click AutoSum, check the dotted line and press Enter. The shortcut is Alt plus equals", parts))

    # 5. #NAME? error
    def nm(x, col, head, formula, shows, cap, capcol):
        return [box(x, 60, 280, 280, col, rx=12), text(x + 140, 98, head, size=22, bold=True), text(x + 140, 156, formula, size=25, mono=True, bold=True),
                box(x + 50, 182, 180, 64, ("#ffffff", LINE), rx=6, sw=2), text(x + 140, 226, shows, size=30, bold=True, fill=capcol),
                text(x + 140, 286, cap, size=21, bold=True), ]
    parts = [text(320, 38, "Spell the function name correctly", size=26, bold=True),
             *nm(30, RED, "A spelling mistake", "=SUMM(B2:B5)", "#NAME?", "One M too many", RED[1]),
             *nm(330, GREEN, "The right name", "=SUM(B2:B5)", "47", "Excel knows SUM", GREEN[1]),
             box(60, 372, 520, 90, AMBER, rx=12), text(320, 410, "#NAME? means Excel does not", size=23, bold=True), text(320, 442, "know the name you typed", size=23, bold=True)]
    write("name-error.svg", svg("Two formulas side by side. =SUMM(B2:B5) has one M too many, so Excel shows #NAME?. =SUM(B2:B5) has the right name and shows the total, 47", parts))

    # 6. Ranges
    g1, cb1 = grid(30, 70, 3, 5, cw=70, rh=36, hw=40, hh=30, size=20, cells={"B2": t("", "right")}, sel=None)
    bx, by, bw, bh = cb1("B2")
    ex, ey, ew, eh = cb1("B5")
    g2, cb2 = grid(330, 120, 5, 2, cw=48, rh=36, hw=36, hh=30, size=20, cells={}, sel=None)
    cx_, cy_, cw_, ch_ = cb2("B2")
    dx, dy, dw, dh = cb2("D2")
    parts = [text(320, 36, "A range is a group of cells", size=26, bold=True), *g1,
             f'<rect x="{bx}" y="{by}" width="{bw}" height="{ey + eh - by}" fill="#bfdbfe" fill-opacity="0.55" stroke="#1d4ed8" stroke-width="3"/>',
             *g2, f'<rect x="{cx_}" y="{cy_}" width="{dx + dw - cx_}" height="{ch_}" fill="#bbf7d0" fill-opacity="0.6" stroke="#15803d" stroke-width="3"/>',
             text(120, 304, "B2:B5", size=34, mono=True, bold=True, fill=BLUE[1]), text(120, 338, "down a column", size=21), text(120, 364, "B2, B3, B4, B5", size=20, mono=True),
             text(470, 304, "B2:D2", size=34, mono=True, bold=True, fill=GREEN[1]), text(470, 338, "along a row", size=21), text(470, 364, "B2, C2, D2", size=20, mono=True),
             box(60, 398, 520, 66, AMBER, rx=12), text(320, 425, "First cell, a colon, last cell", size=23, bold=True), text(320, 452, "The colon means \u201cto\u201d", size=21)]
    write("ranges.svg", svg("Two ranges. B2:B5 is shaded down column B and covers B2, B3, B4 and B5. B2:D2 is shaded along row 2 and covers B2, C2 and D2. A range is written as the first cell, a colon, then the last cell", parts))

    # 7. Average
    base, scale = 360, 28
    vals = [("B2", 8), ("B3", 6), ("B4", 9), ("B5", 5)]
    parts = [text(320, 36, "The average is the typical number", size=26, bold=True),
             f'<path d="M60 {base}H600" stroke="{LINE}" stroke-width="3"/>']
    for k, (ref, v) in enumerate(vals):
        bx_ = 90 + k * 130
        parts += [box(bx_, base - v * scale, 90, v * scale, BLUE, rx=6, sw=3), text(bx_ + 45, base - 16, str(v), size=28, bold=True), text(bx_ + 45, base + 28, ref, size=20)]
    ya = base - 7 * scale
    parts += [f'<path d="M60 {ya}H600" stroke="{RED[1]}" stroke-width="4" stroke-dasharray="12 8"/>', text(596, ya - 12, "Average = 7", size=24, bold=True, fill=RED[1], anchor="end"),
              box(60, 404, 520, 62, AMBER, rx=12), text(320, 442, "=AVERAGE(B2:B5)    28 \u00f7 4 = 7", size=24, mono=True, bold=True)]
    write("average.svg", svg("Four bars for the scores 8, 6, 9 and 5 with a dashed line across at 7, the average. =AVERAGE(B2:B5) adds the scores to make 28 and divides by 4 to get 7", parts))

    # 8. MIN and MAX
    rows = [("B2", 12), ("B3", 9), ("B4", 15), ("B5", 7), ("B6", 11)]
    parts = [text(320, 36, "The biggest and the smallest", size=26, bold=True)]
    for k, (ref, v) in enumerate(rows):
        col = GREEN if v == 15 else AMBER if v == 7 else WHITE_BOX
        yy = 62 + k * 62
        parts += [box(40, yy, 170, 52, col, rx=6, sw=3), text(58, yy + 34, ref, size=19, anchor="start", fill=LINE), text(196, yy + 37, str(v), size=28, anchor="end", bold=True)]
    parts += [box(330, 62, 280, 112, GREEN, rx=12), text(470, 100, "MAX: the biggest", size=22, bold=True), text(470, 132, "=MAX(B2:B6)", size=26, mono=True, bold=True), text(470, 160, "shows 15", size=20),
              arrow("M326 118L216 172", width=3),
              box(330, 262, 280, 112, AMBER, rx=12), text(470, 300, "MIN: the smallest", size=22, bold=True), text(470, 332, "=MIN(B2:B6)", size=26, mono=True, bold=True), text(470, 360, "shows 7", size=20),
              arrow("M326 318L216 304", width=3),
              box(60, 408, 520, 56, ("#ffffff", LINE), rx=10), text(320, 443, "They skip empty cells and words", size=22, bold=True)]
    write("min-and-max.svg", svg("A list of five numbers in B2 to B6: 12, 9, 15, 7 and 11. The biggest, 15, is marked green and =MAX(B2:B6) shows it. The smallest, 7, is marked amber and =MIN(B2:B6) shows it", parts))

    # 9. COUNT and COUNTA
    items = [("B2", "12", BLUE, "number"), ("B3", "absent", AMBER, "word"), ("B4", "15", BLUE, "number"), ("B5", "", None, "empty")]
    parts = [text(320, 36, "COUNT and COUNTA", size=26, bold=True)]
    for k, (ref, v, col, kind) in enumerate(items):
        yy = 64 + k * 66
        if col:
            parts += [box(40, yy, 170, 54, col, rx=6, sw=3), text(58, yy + 36, ref, size=19, anchor="start", fill=LINE), text(196, yy + 38, v, size=26, anchor="end", bold=True)]
        else:
            parts += [f'<rect x="40" y="{yy}" width="170" height="54" rx="6" fill="#ffffff" stroke="{LINE}" stroke-width="3" stroke-dasharray="8 6"/>', text(58, yy + 36, ref, size=19, anchor="start", fill=LINE)]
        parts += [text(232, yy + 36, kind, size=20, anchor="start", fill=LINE)]
    parts += [box(340, 64, 270, 120, BLUE, rx=12), text(475, 100, "COUNT: numbers", size=22, bold=True), text(475, 134, "=COUNT(B2:B5)", size=24, mono=True, bold=True), text(475, 166, "shows 2", size=21),
              box(340, 206, 270, 120, GREEN, rx=12), text(475, 242, "COUNTA: not empty", size=22, bold=True), text(475, 276, "=COUNTA(B2:B5)", size=24, mono=True, bold=True), text(475, 308, "shows 3", size=21),
              box(60, 372, 520, 90, AMBER, rx=12), text(320, 410, "COUNT counts numbers only", size=22, bold=True), text(320, 442, "COUNTA counts anything that is there", size=22, bold=True)]
    write("count-and-counta.svg", svg("A list of four cells in B2 to B5: the number 12, the word absent, the number 15 and an empty cell. =COUNT(B2:B5) counts only the two numbers and shows 2. =COUNTA(B2:B5) counts every cell that is not empty and shows 3", parts))


def mono_x(cx, s, size):
    """Left edge of a monospace string of font size `size` centred on cx (character width about 0.6 of the size)."""
    return cx - len(s) * size * 0.6 / 2


def section_4():
    cw6 = 0.6   # monospace character width, as a share of the font size

    def fixed(x, y, s_, size_):
        """Bold monospace text with each character placed on its own 0.6-of-the-size slot, so highlights behind it line up in any font."""
        w = size_ * cw6
        return "".join(text(round(x + (i + 0.5) * w, 1), y, ch, size=size_, mono=True, bold=True) for i, ch in enumerate(s_))
    # Course page picture: C2 selected with its fill handle, dashed C3:C4 being filled
    g, cb = grid(40, 120, 3, 4, cw=120, rh=44, hw=46, hh=34, size=22,
                 cells={"A1": t("Price", bold=True), "B1": t("Qty", bold=True), "C1": t("Total", bold=True), "A2": t("2", "right"), "B2": t("5", "right"), "C2": t("10", "right", True),
                        "A3": t("1", "right"), "B3": t("3", "right"), "A4": t("3", "right"), "B4": t("4", "right")}, sel="C2")
    x2, y2, w2, h2 = cb("C2")
    x4, y4, w4, h4 = cb("C4")
    parts = [box(40, 52, 96, 46, ("#ffffff", LINE), rx=4, sw=2), text(88, 84, "C2", size=24, bold=True),
             text(156, 84, "fx", size=22, italic=True, fill=LINE),
             box(184, 52, 280, 46, ("#ffffff", LINE), rx=4, sw=2), text(196, 84, "=A2*B2", size=22, anchor="start", mono=True), *g,
             f'<rect x="{x2}" y="{y2 + h2}" width="{w2}" height="{y4 + h4 - y2 - h2}" fill="#dcfce7" fill-opacity="0.6" stroke="{XL}" stroke-width="3" stroke-dasharray="7 5"/>',
             f'<rect x="{x2 + w2 - 7}" y="{y2 + h2 - 7}" width="14" height="14" fill="{XL}" stroke="#ffffff" stroke-width="2"/>',
             arrow(f"M{x2 + w2 + 22} {y2 + h2}V{y4 + h4 - 6}", color=XL, width=4)]
    write("section-4-copying-formulas.svg", svg("A small spreadsheet where C2 holds =A2*B2 and shows 10. The small square at the corner of C2 is the fill handle, and the cells C3 and C4 below it are outlined, ready to be filled", parts, h=340, w=480))

    # 1. Copy and paste a formula
    g, cb = grid(98, 60, 4, 3, cw=100, rh=44, hw=44, hh=32, size=21,
                 cells={"A1": t("Item", bold=True), "B1": t("Price", bold=True), "C1": t("Qty", bold=True), "D1": t("Total", bold=True),
                        "A2": t("Pens"), "B2": t("2", "right"), "C2": t("5", "right"), "D2": t("10", "right"),
                        "A3": t("Ruler"), "B3": t("1", "right"), "C3": t("3", "right"), "D3": t("3", "right")}, sel="D3")
    dx, dy, dw, dh = cb("D2")
    parts = [text(320, 38, "Paste moves the references", size=26, bold=True), *g,
             f'<rect x="{dx + 4}" y="{dy + 4}" width="{dw - 8}" height="{dh - 8}" fill="none" stroke="{XL}" stroke-width="3" stroke-dasharray="7 5"/>',
             box(40, 250, 250, 96, BLUE, rx=10), text(165, 282, "D2 (copied)", size=20, bold=True), text(165, 324, "=B2*C2", size=30, mono=True, bold=True),
             arrow("M298 298H342", width=4), text(320, 276, "paste", size=18, fill=LINE),
             box(350, 250, 250, 96, GREEN, rx=10), text(475, 282, "D3 (pasted)", size=20, bold=True), text(475, 324, "=B3*C3", size=30, mono=True, bold=True),
             box(40, 372, 560, 88, AMBER, rx=12), text(320, 408, "The formula moved down 1 row,", size=22, bold=True), text(320, 440, "so B2 became B3 and C2 became C3", size=22, bold=True)]
    write("copy-paste-formula.svg", svg("The formula =B2*C2 in D2 is copied and pasted into D3. In D3 it has changed to =B3*C3, so it works out the total for row 3", parts))

    # 2. The fill handle
    g, cb = grid(30, 60, 4, 5, cw=78, rh=42, hw=44, hh=32, size=21, widths={"A": 86, "D": 100},
                 cells={"A1": t("Drink", bold=True), "B1": t("Price", bold=True), "C1": t("Sold", bold=True), "D1": t("Takings", bold=True),
                        "A2": t("Tea"), "B2": t("2", "right"), "C2": t("12", "right"), "D2": t("24", "right"),
                        "A3": t("Juice"), "B3": t("3", "right"), "C3": t("9", "right"), "A4": t("Milk"), "B4": t("1", "right"), "C4": t("15", "right"),
                        "A5": t("Water"), "B5": t("1", "right"), "C5": t("20", "right")}, sel="D2")
    x2, y2, w2, h2 = cb("D2")
    x5, y5, w5, h5 = cb("D5")
    hx, hy = x2 + w2, y2 + h2
    parts = [text(320, 38, "Drag the fill handle to copy", size=26, bold=True), *g,
             f'<rect x="{x2 + 3}" y="{hy + 3}" width="{w2 - 6}" height="{y5 + h5 - hy - 6}" fill="#dcfce7" fill-opacity="0.6" stroke="{XL}" stroke-width="3" stroke-dasharray="7 5"/>',
             f'<rect x="{hx - 7}" y="{hy - 7}" width="14" height="14" fill="{XL}" stroke="#ffffff" stroke-width="2"/>',
             f'<path d="M{hx + 14} {hy + 4}h18M{hx + 23} {hy - 5}v18" stroke="{INK}" stroke-width="4"/>',
             arrow(f"M{hx + 44} {hy + 20}V{y5 + h5 - 8}", color=XL, width=4),
             text(548, 136, "Fill handle:", size=21, bold=True), text(548, 162, "the small square", size=18), text(548, 184, "at the corner", size=18),
             text(548, 262, "Drag it down", size=21, bold=True), text(548, 288, "to D5", size=18),
             box(40, 384, 560, 80, AMBER, rx=12), text(320, 416, "The formula is copied into D3, D4 and D5,", size=21, bold=True),
             text(320, 446, "and each copy works out its own row", size=21, bold=True)]
    write("fill-handle.svg", svg("The selected cell D2 has a small green square at its bottom-right corner. The mouse pointer is a plus sign on the square, and it is dragged down to D5. The formula is copied into D3, D4 and D5", parts))

    # 3. Fill down and fill right
    parts = [text(320, 36, "Fill down and fill right", size=26, bold=True),
             box(30, 52, 580, 196, BLUE, rx=12), text(50, 84, "Fill down  (Ctrl + D)", size=22, bold=True, anchor="start")]
    for k, f in enumerate(["=B2*C2", "=B3*C3", "=B4*C4", "=B5*C5"]):
        yy = 98 + k * 36
        fillc = "#ffffff" if k == 0 else "#dcfce7"
        parts += [f'<rect x="60" y="{yy}" width="170" height="36" fill="{fillc}" stroke="{LINE}" stroke-width="2"/>', text(145, yy + 25, f, size=21, mono=True, bold=k == 0)]
    parts += [arrow("M252 104V236", color=XL, width=4),
              text(290, 140, "Copies the top cell", size=20, anchor="start"), text(290, 166, "into the cells below.", size=20, anchor="start"),
              text(290, 206, "Use it for a total", size=20, anchor="start"), text(290, 232, "on every row.", size=20, anchor="start"),
              box(30, 264, 580, 150, GREEN, rx=12), text(50, 296, "Fill right  (Ctrl + R)", size=22, bold=True, anchor="start")]
    for k, f in enumerate(["=SUM(B2:B3)", "=SUM(C2:C3)", "=SUM(D2:D3)"]):
        xx = 50 + k * 180
        fillc = "#ffffff" if k == 0 else "#dcfce7"
        parts += [f'<rect x="{xx}" y="{354}" width="180" height="40" fill="{fillc}" stroke="{LINE}" stroke-width="2"/>', text(xx + 90, 382, f, size=20, mono=True, bold=k == 0)]
    parts += [arrow("M60 330H580", color=XL, width=4),
              box(60, 426, 520, 46, AMBER, rx=10), text(320, 457, "The first cell is copied, the references move", size=20, bold=True)]
    write("fill-down-and-right.svg", svg("Two small sheets. On the left, a formula in D2 is filled down to D5. On the right, the total =SUM(B2:B3) in B4 is filled right to C4 and D4, where it becomes =SUM(C2:C3) and =SUM(D2:D3)", parts))

    # 4. Relative references
    parts = [text(320, 38, "Relative references move with the formula", size=25, bold=True)]
    for k in range(4):
        yy = 66 + k * 76
        r = k + 2
        parts += [text(110, yy + 37, f"D{r}", size=22, bold=True, anchor="end", fill=LINE),
                  box(124, yy, 230, 54, WHITE_BOX if k == 0 else GREEN, rx=8, sw=3), text(239, yy + 37, f"=B{r}*C{r}", size=28, mono=True, bold=True)]
        if k < 3:
            parts += [arrow(f"M239 {yy + 56}V{yy + 74}", width=3)]
    parts += [text(390, 120, "One row down:", size=21, bold=True, anchor="start"), text(390, 148, "every row number", size=20, anchor="start"),
              text(390, 174, "goes up by 1", size=20, anchor="start"),
              text(390, 238, "Each formula uses", size=20, anchor="start"), text(390, 264, "the cells on its", size=20, anchor="start"), text(390, 290, "own row", size=20, anchor="start"),
              box(60, 380, 520, 84, AMBER, rx=12), text(320, 414, "A normal reference like B2 is relative.", size=21, bold=True),
              text(320, 444, "Copy it right and the letter moves: C2", size=21, bold=True)]
    write("relative-references.svg", svg("The formula =B2*C2 in D2 is filled down. Arrows show it becoming =B3*C3 in D3, =B4*C4 in D4 and =B5*C5 in D5. Each row number goes up by one, the same as the row the formula is in", parts))

    # 5. Copy without $
    g, cb = grid(83, 60, 5, 3, cw=80, rh=48, hw=44, hh=32, size=21, widths={"D": 80, "E": 110},
                 cells={"A1": t("Item", bold=True), "B1": t("Price", bold=True), "C1": t("Tax", bold=True), "E1": t("Tax rate", bold=True),
                        "A2": t("Book"), "B2": t("8", "right"), "C2": t("0.8", "right"), "E2": t("10%", "right"),
                        "A3": t("Cap"), "B3": t("12", "right"), "C3": t("0", "right", True)}, sel="C3")
    cx2, cy2, cw2, ch2 = cb("C2")
    ex2, ey2, ew2, eh2 = cb("E2")
    cx3, cy3, cw3, ch3 = cb("C3")
    ex3, ey3, ew3, eh3 = cb("E3")
    parts = [text(320, 38, "Copied down, E2 became E3", size=26, bold=True), *g,
             arrow(f"M{cx2 + cw2 + 8} {cy2 + ch2 / 2}H{ex2 - 8}", color=GREEN[1], width=4),
             arrow(f"M{cx3 + cw3 + 8} {cy3 + ch3 / 2}H{ex3 - 8}", color=RED[1], width=4),
             f'<rect x="{ex3 + 3}" y="{ey3 + 3}" width="{ew3 - 6}" height="{eh3 - 6}" fill="none" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="6 5"/>',
             box(40, 254, 270, 100, GREEN, rx=10), text(175, 288, "C2  =B2*E2", size=24, mono=True, bold=True), text(175, 326, "uses E2: shows 0.8", size=20),
             box(330, 254, 270, 100, RED, rx=10), text(465, 288, "C3  =B3*E3", size=24, mono=True, bold=True), text(465, 326, "uses E3: shows 0", size=20),
             box(40, 378, 560, 84, AMBER, rx=12), text(320, 412, "E3 is empty, and an empty cell counts as 0.", size=21, bold=True),
             text(320, 442, "The tax rate reference should not move.", size=21, bold=True)]
    write("copy-without-dollar.svg", svg("C2 holds =B2*E2 and shows the right tax. When it is filled down, C3 becomes =B3*E3. E3 is empty, so C3 shows 0. The reference to the tax rate moved when it should have stayed on E2", parts))

    # 6. Absolute reference
    parts = [text(320, 38, "$E$2 stays the same in every row", size=26, bold=True)]
    for k in range(4):
        yy = 64 + k * 70
        r = k + 2
        parts += [text(70, yy + 35, f"C{r}", size=21, bold=True, anchor="end", fill=LINE),
                  box(80, yy, 250, 52, WHITE_BOX if k == 0 else GREEN, rx=8, sw=3), text(205, yy + 35, f"=B{r}*$E$2", size=26, mono=True, bold=True),
                  arrow(f"M334 {yy + 26}L436 {176 + k * 8}", width=3)]
    parts += [box(440, 132, 160, 104, BLUE, rx=10), text(520, 172, "E2", size=22, bold=True, fill=LINE), text(520, 214, "10%", size=32, bold=True),
              text(520, 264, "tax rate", size=19),
              box(40, 350, 560, 116, AMBER, rx=12), text(320, 384, "The price moves: B2, B3, B4, B5.", size=21, bold=True),
              text(320, 416, "$E$2 is absolute, so every row", size=21, bold=True), text(320, 448, "uses the tax rate in E2.", size=21, bold=True)]
    write("absolute-reference.svg", svg("C2 holds =B2*$E$2. It is filled down to C5. In every row the price reference moves (B3, B4, B5) but $E$2 stays the same, so every row uses the tax rate in E2", parts))

    # 7. F4 adds the $ signs
    size = 40
    a, b = "=B2*E2", "=B2*$E$2"
    xa, xb = mono_x(320, a, size), mono_x(320, b, size)
    cwp = size * cw6
    parts = [text(320, 38, "F4 adds the $ signs", size=26, bold=True),
             box(110, 62, 420, 86, WHITE_BOX, rx=8, sw=3),
             f'<rect x="{xa + 4 * cwp - 3}" y="78" width="{2 * cwp + 6}" height="54" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="2"/>',
             fixed(xa, 120, a, size),
             text(320, 176, "Click on E2 in the formula bar", size=19, fill=LINE),
             arrow("M320 188V214", width=4),
             box(270, 218, 100, 64, ("#f1f5f9", INK), rx=10, sw=3), text(320, 262, "F4", size=30, bold=True),
             arrow("M320 286V312", width=4),
             box(110, 318, 420, 86, GREEN, rx=8, sw=3),
             f'<rect x="{xb + 4 * cwp - 3}" y="334" width="{4 * cwp + 6}" height="54" fill="#bbf7d0" stroke="{XL}" stroke-width="2"/>',
             fixed(xb, 376, b, size),
             box(40, 418, 560, 50, AMBER, rx=10), text(320, 450, "Press F4 once. Mac: Command + T", size=21, bold=True)]
    write("f4-key.svg", svg("In the formula =B2*E2 the reference E2 is selected. Pressing the F4 key once changes it to $E$2. Pressing F4 again gives other choices, so stop at $E$2", parts))

    # 8. Input cell
    parts = [text(320, 38, "Change one input cell, every answer updates", size=24, bold=True)]
    for k, (item, tax) in enumerate([("Book", "0.8"), ("Cap", "1.2"), ("Mug", "0.5"), ("Pen", "0.2")]):
        yy = 66 + k * 70
        parts += [box(40, yy, 250, 52, GREEN, rx=8, sw=3), text(58, yy + 34, f"C{k + 2}", size=20, bold=True, anchor="start", fill=LINE),
                  text(110, yy + 34, item, size=21, anchor="start"), text(272, yy + 35, tax, size=26, bold=True, anchor="end"),
                  arrow(f"M438 {170 + k * 10}L296 {yy + 26}", width=3)]
    parts += [box(440, 120, 160, 110, BLUE, rx=10), text(520, 154, "E2", size=22, bold=True, fill=LINE), text(520, 196, "10%", size=32, bold=True),
              text(520, 260, "Input cell", size=21, bold=True), text(520, 286, "typed once", size=19),
              box(40, 350, 560, 116, AMBER, rx=12), text(320, 384, "Each tax formula uses $E$2.", size=21, bold=True),
              text(320, 416, "Type 20% in E2 and all four", size=21, bold=True), text(320, 448, "answers change by themselves.", size=21, bold=True)]
    write("input-cell.svg", svg("The tax rate 10% is in E2, the input cell. Arrows go from E2 to the four tax formulas in C2 to C5, which all use $E$2. Change E2 once and all four answers change", parts))

    # 9. Exchange rate
    parts = [text(320, 38, "Dollars to pounds with an exchange rate", size=25, bold=True),
             box(30, 80, 170, 120, BLUE, rx=12), text(115, 120, "B2", size=20, fill=LINE, bold=True), text(115, 162, "10", size=36, bold=True), text(115, 190, "dollars", size=19),
             text(232, 158, "\u00d7", size=40, bold=True),
             box(265, 80, 150, 120, AMBER, rx=12), text(340, 120, "E2 rate", size=20, fill=LINE, bold=True), text(340, 162, "0.8", size=36, bold=True), text(340, 190, "input cell", size=19),
             text(447, 158, "=", size=40, bold=True),
             box(470, 80, 140, 120, GREEN, rx=12), text(540, 120, "C2", size=20, fill=LINE, bold=True), text(540, 162, "8", size=36, bold=True), text(540, 190, "pounds", size=19),
             box(150, 236, 340, 70, WHITE_BOX, rx=8, sw=3), text(320, 282, "=B2*$E$2", size=34, mono=True, bold=True),
             box(40, 340, 560, 120, ("#f1f5f9", LINE), rx=12), text(320, 378, "Rates change every day.", size=22, bold=True),
             text(320, 410, "Keep the rate in one input cell", size=21), text(320, 438, "and use $E$2 in every formula.", size=21)]
    write("exchange-rate.svg", svg("A book costs 10 dollars. The exchange rate in E2 is 0.8, so the formula =B2*$E$2 shows 8 pounds. Every row uses the same rate in E2", parts))


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
