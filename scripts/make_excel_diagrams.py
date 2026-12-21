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


def section_5():
    def cellbox(x, y, w, h, s, fill="#ffffff", color=INK, size=21, bold=False, italic=False, align="left", stroke=GRIDL, sw=1.5):
        tx = x + 8 if align == "left" else x + w - 8 if align == "right" else x + w / 2
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
                + text(tx, y + h / 2 + size * 0.35, s, size=size, bold=bold, italic=italic, fill=color, anchor={"left": "start", "right": "end"}.get(align, "middle")))

    def rbtn(x, y, w, label, size=20, bold=False, italic=False, pressed=False):
        return (box(x, y, w, 38, ("#d3ecdc" if pressed else "#ffffff", XL if pressed else LINE), rx=5, sw=2)
                + text(x + w / 2, y + 26, label, size=size, bold=bold, italic=italic))

    # Course page picture: a small formatted table (bold header with a fill, money format, a border)
    parts = [text(240, 44, "Making it look good", size=26, bold=True)]
    x0, y0 = 40, 70
    for k, (a, b) in enumerate([("Item", "Price"), ("Pen", "$1.50"), ("Book", "$7.99"), ("Bag", "$24.00")]):
        yy = y0 + k * 56
        head = k == 0
        parts += [cellbox(x0, yy, 220, 56, a, fill="#DDEBF7" if head else "#ffffff", bold=head, size=24, stroke=INK if True else GRIDL, sw=2),
                  cellbox(x0 + 220, yy, 180, 56, b, fill="#DDEBF7" if head else "#ffffff", bold=head, size=24, align="right" if not head else "center", stroke=INK, sw=2)]
    parts += [text(240, 318, "Bold, colour, borders and money", size=20, fill=LINE)]
    write("section-5-making-it-look-good.svg", svg("A small table with a bold header row in light blue, prices shown as money such as $1.50, and black borders round every cell", parts, h=340, w=480))

    # 1. Home tab groups
    parts = [text(320, 36, "The Home tab: three groups", size=26, bold=True),
             box(20, 56, 600, 200, ("#f3f4f6", LINE), rx=8, sw=2)]
    parts += [rbtn(34, 74, 40, "B", bold=True), rbtn(80, 74, 40, "I", italic=True), box(126, 74, 60, 38, ("#ffffff", LINE), rx=5, sw=2), text(156, 100, "11", size=20),
              rbtn(34, 122, 46, "A"), f'<rect x="40" y="152" width="34" height="5" fill="#C00000"/>',
              box(86, 122, 46, 38, ("#ffffff", LINE), rx=5, sw=2), f'<rect x="96" y="130" width="26" height="22" fill="#FFF2CC" stroke="{LINE}" stroke-width="1.5"/>',
              box(138, 122, 48, 38, ("#ffffff", LINE), rx=5, sw=2), f'<rect x="148" y="130" width="28" height="22" fill="none" stroke="{INK}" stroke-width="2.5"/>',
              text(110, 244, "Font", size=22, bold=True), f'<path d="M206 66V246" stroke="{GRIDL}" stroke-width="2"/>']
    for k, (y1, w1) in enumerate([(84, 26), (84, 18), (84, 26)]):
        bx = 222 + k * 48
        lines = {0: [(0, 26), (0, 16), (0, 26)], 1: [(0, 26), (5, 16), (0, 26)], 2: [(0, 26), (10, 16), (0, 26)]}[k]
        parts.append(box(bx, 74, 42, 38, ("#ffffff", LINE), rx=5, sw=2))
        for j, (off, ln) in enumerate(lines):
            parts.append(f'<path d="M{bx + 8 + off} {84 + j * 9}h{ln}" stroke="{INK}" stroke-width="2.5"/>')
    parts += [rbtn(222, 122, 138, "Wrap Text", size=18), rbtn(222, 168, 168, "Merge & Center", size=18),
              text(306, 244, "Alignment", size=22, bold=True), f'<path d="M402 66V246" stroke="{GRIDL}" stroke-width="2"/>',
              box(416, 74, 190, 38, ("#ffffff", LINE), rx=5, sw=2), text(428, 100, "General", size=20, anchor="start"), text(592, 99, "\u25be", size=18, anchor="end"),
              rbtn(416, 122, 44, "%"), rbtn(466, 122, 66, ".0\u2192.00", size=16), rbtn(538, 122, 66, ".00\u2192.0", size=16),
              text(511, 244, "Number", size=22, bold=True),
              box(20, 274, 600, 190, AMBER, rx=12),
              text(320, 306, "Font: letters, colours and borders", size=21, bold=True),
              text(320, 342, "Alignment: where things sit in a cell", size=21, bold=True),
              text(320, 380, "Number: how numbers look", size=21, bold=True),
              text(320, 428, "Select the cells first, then click a button", size=21)]
    write("home-tab-groups.svg", svg("The Home tab of the Excel ribbon with three groups labelled: Font, with Bold, Italic, font size, font colour, fill colour and borders; Alignment, with left, centre, right, Wrap Text and Merge and Center; and Number, with the Number Format box, Percent Style and the decimal buttons", parts))

    # 2. Font group: bold, italic, size, colour
    parts = [text(320, 36, "Four ways to change text", size=26, bold=True)]
    rows = [("Bold", "Total", dict(bold=True)), ("Italic", "Note", dict(italic=True)), ("Font size 16", "Club fees", dict(size=30)), ("Font colour", "Club fees", dict(color="#1F3864", bold=True))]
    for k, (lab, word, kw) in enumerate(rows):
        yy = 62 + k * 82
        parts += [box(30, yy, 220, 64, BLUE, rx=10), text(140, yy + 41, lab, size=22, bold=True),
                  arrow(f"M258 {yy + 32}H300", width=4),
                  cellbox(310, yy + 4, 300, 56, word, size=kw.get("size", 24), bold=kw.get("bold", False), italic=kw.get("italic", False), color=kw.get("color", INK), stroke=LINE, sw=2)]
    parts += [box(30, 400, 580, 66, AMBER, rx=12), text(320, 432, "The words stay the same.", size=21, bold=True), text(320, 457, "Only how they look changes", size=19)]
    write("font-group.svg", svg("Four ways to change text. Bold makes the word Total thicker. Italic slants the word Note. Font size 16 makes the title bigger than size 11. Font colour Dark blue changes the colour of the letters but not the cell", parts))

    # 3. Fill colour vs font colour
    parts = [text(320, 36, "Font colour or fill colour?", size=26, bold=True),
             text(170, 84, "Font colour: red", size=22, bold=True), cellbox(60, 104, 220, 80, "Total", color="#C00000", size=32, bold=True, align="center", stroke=LINE, sw=2),
             text(170, 222, "The letters change", size=20), text(170, 248, "colour", size=20),
             text(470, 84, "Fill colour: light yellow", size=22, bold=True), cellbox(360, 104, 220, 80, "Total", fill="#FFF2CC", size=32, bold=True, align="center", stroke=LINE, sw=2),
             text(470, 222, "The cell behind", size=20), text(470, 248, "changes colour", size=20),
             box(40, 300, 560, 160, ("#f1f5f9", LINE), rx=12),
             text(320, 338, "On the Home tab, both are in the Font group:", size=20, bold=True),
             text(320, 376, "the red A is font colour,", size=21), text(320, 408, "the paint pot is fill colour", size=21),
             text(320, 442, "Use light fills, so dark text stays easy to read", size=18, fill=LINE)]
    write("fill-and-font-colour.svg", svg("Two cells side by side. In the first, the font colour is red: the letters are red and the cell is white. In the second, the fill colour is light yellow: the cell is yellow behind black letters", parts))

    # 4. Borders and gridlines
    def table(x, y, grid_col, border):
        out = []
        for r, (a, b) in enumerate([("Team", "Won"), ("Red", "4"), ("Blue", "3")]):
            for c, s_ in enumerate((a, b)):
                out.append(f'<rect x="{x + c * 110}" y="{y + r * 46}" width="110" height="46" fill="#ffffff" stroke="{grid_col}" stroke-width="{2.5 if border else 1.5}"/>')
                out.append(text(x + c * 110 + (10 if c == 0 else 100), y + r * 46 + 31, s_, size=21, bold=r == 0, anchor="start" if c == 0 else "end"))
        return out
    parts = [text(320, 36, "Gridlines do not print. Borders do", size=26, bold=True),
             text(160, 82, "On screen", size=22, bold=True), *table(50, 98, "#c9ced6", False), text(160, 268, "pale gridlines", size=19, fill=LINE),
             text(480, 82, "Printed", size=22, bold=True), box(370, 92, 220, 160, ("#ffffff", LINE), rx=4, sw=1.5)]
    for r, (a, b) in enumerate([("Team", "Won"), ("Red", "4"), ("Blue", "3")]):
        parts += [text(390, 130 + r * 46, a, size=21, bold=r == 0, anchor="start"), text(570, 130 + r * 46, b, size=21, bold=r == 0, anchor="end")]
    parts += [text(480, 268, "no lines at all", size=19, fill=LINE),
              text(160, 318, "With borders", size=22, bold=True), *table(50, 334, INK, True),
              box(330, 330, 280, 130, AMBER, rx=12), text(470, 368, "Borders show on", size=21, bold=True), text(470, 398, "screen and on paper.", size=21, bold=True),
              text(470, 436, "Home > Font > Borders", size=19)]
    write("borders-and-gridlines.svg", svg("The same table twice. On screen it has pale grey gridlines. When printed, the gridlines are gone, but black borders added round the table still show", parts))

    # 5. Alignment
    parts = [text(320, 36, "Left, centre and right", size=26, bold=True)]
    for k, (al, lab) in enumerate([("left", "Align left"), ("center", "Centre"), ("right", "Align right")]):
        xx = 30 + k * 200
        parts += [text(xx + 90, 82, lab, size=21, bold=True), cellbox(xx, 96, 180, 50, "Maths", align=al, bold=True, size=22, stroke=LINE, sw=2)]
        for j, n in enumerate(["72", "58", "90"]):
            parts.append(cellbox(xx, 146 + j * 44, 180, 44, n, align="right", size=21, stroke=GRIDL))
    parts += [box(30, 304, 580, 158, ("#f1f5f9", LINE), rx=12),
              text(320, 340, "Text starts on the left. Numbers sit on the right.", size=20, bold=True),
              text(320, 378, "Align a heading right (or centre it)", size=20), text(320, 408, "so it sits over its numbers", size=20),
              text(320, 444, "Home > Alignment", size=19, fill=LINE)]
    write("cell-alignment.svg", svg("Three cells showing the word Maths aligned left, centred and aligned right. Under them, a column of numbers lines up on the right, so the heading aligned right sits over the numbers", parts))

    # 6. Wrap text and merge and centre
    parts = [text(320, 34, "Wrap Text and Merge & Center", size=26, bold=True),
             text(30, 78, "Without Wrap Text", size=20, bold=True, anchor="start"),
             f'<rect x="30" y="92" width="150" height="44" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>',
             f'<clipPath id="cw"><rect x="30" y="92" width="150" height="44"/></clipPath>',
             f'<g clip-path="url(#cw)">{text(38, 121, "Total cost for the trip", size=20, anchor="start")}</g>',
             text(30, 162, "cut off", size=18, fill=RED[1], anchor="start"),
             text(350, 78, "With Wrap Text", size=20, bold=True, anchor="start"),
             f'<rect x="350" y="92" width="150" height="70" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>',
             text(358, 120, "Total cost for", size=20, anchor="start"), text(358, 148, "the trip", size=20, anchor="start"),
             text(350, 186, "two lines, taller row", size=18, fill=GREEN[1], anchor="start"),
             arrow("M200 114H330", width=4),
             f'<path d="M20 210H620" stroke="{GRIDL}" stroke-width="2" stroke-dasharray="6 6"/>',
             text(30, 246, "Merge & Center over A1 to D1", size=20, bold=True, anchor="start")]
    for c, L in enumerate("ABCD"):
        parts.append(text(80 + c * 140, 284, L, size=19, bold=True, fill=LINE))
    parts += [cellbox(10, 292, 560, 50, "Snack shop sales", align="center", bold=True, size=24, stroke=INK, sw=2.5)]
    for c, s_ in enumerate(["Item", "Mon", "Tue", "Wed"]):
        parts.append(cellbox(10 + c * 140, 342, 140, 44, s_, bold=True, size=20, align="left" if c == 0 else "right"))
    parts += [box(30, 404, 580, 62, AMBER, rx=12), text(320, 432, "One wide cell, named A1. Use it for titles only", size=20, bold=True),
              text(320, 456, "Alt + Enter starts a new line yourself", size=18)]
    write("wrap-and-merge.svg", svg("Top: the heading Total cost for the trip is cut off in its cell; with Wrap Text it shows on two lines and the row is taller. Bottom: four cells A1 to D1 are merged into one, and the title Snack shop sales is centred over the table", parts))

    # 7. Number formats: same number, different look
    parts = [text(320, 36, "Same number, different look", size=26, bold=True),
             box(30, 60, 580, 50, ("#ffffff", LINE), rx=4, sw=2), text(50, 93, "fx", size=20, italic=True, fill=LINE, anchor="start"),
             text(90, 93, "0.15", size=24, mono=True, bold=True, anchor="start"), text(590, 93, "what the cell holds", size=18, fill=LINE, anchor="end")]
    for k, (fmtname, shown) in enumerate([("General", "0.15"), ("Percentage", "15%"), ("Number, 1 place", "0.2")]):
        xx = 30 + k * 200
        parts += [text(xx + 90, 150, fmtname, size=20, bold=True), cellbox(xx, 164, 180, 56, shown, align="right", size=28, bold=True, stroke=LINE, sw=2)]
    parts += [box(30, 252, 580, 92, BLUE, rx=12), text(130, 290, "4.5", size=30, mono=True, bold=True), arrow("M190 282H300", width=4),
              text(245, 270, "Currency", size=18, fill=LINE), text(420, 290, "$4.50", size=30, bold=True),
              text(320, 330, "a money sign and 2 decimal places", size=19),
              box(30, 368, 580, 96, AMBER, rx=12), text(320, 404, "The number does not change.", size=22, bold=True),
              text(320, 438, "Only what the cell shows changes", size=21)]
    write("number-formats-look.svg", svg("One number, three looks. The cell holds 0.15. With the General format it shows 0.15, with the Percentage format it shows 15%, and the formula bar still shows 0.15. Below, 4.5 with the Currency format shows $4.50", parts))

    # 8. Decimal places
    parts = [text(320, 36, "Decrease and Increase Decimal", size=26, bold=True),
             box(30, 58, 580, 50, ("#ffffff", LINE), rx=4, sw=2), text(50, 91, "fx", size=20, italic=True, fill=LINE, anchor="start"),
             text(90, 91, "=B2/3", size=24, mono=True, bold=True, anchor="start"), text(590, 91, "same every time", size=18, fill=LINE, anchor="end")]
    for k, (shown, lab) in enumerate([("3.333333333", "General"), ("3.33", "2 places"), ("3.3", "1 place"), ("3", "0 places")]):
        yy = 130 + k * 66
        parts += [cellbox(60, yy, 240, 52, shown, align="right", size=26, bold=True, stroke=LINE, sw=2), text(330, yy + 34, lab, size=21, anchor="start")]
        if k < 3:
            parts.append(arrow(f"M180 {yy + 54}V{yy + 64}", width=3))
    parts += [box(440, 140, 160, 76, ("#ffffff", LINE), rx=8, sw=2), text(520, 176, ".00\u2192.0", size=22, bold=True), text(520, 204, "Decrease", size=18),
              box(440, 236, 160, 76, ("#ffffff", LINE), rx=8, sw=2), text(520, 272, ".0\u2192.00", size=22, bold=True), text(520, 300, "Increase", size=18),
              box(30, 404, 580, 62, AMBER, rx=12), text(320, 432, "Formulas still use the full number", size=21, bold=True),
              text(320, 456, "Home > Number", size=18)]
    write("decimal-places.svg", svg("The number 3.333333333 in a cell. Decrease Decimal shows it as 3.33, then 3.3, then 3. Increase Decimal adds the places back. The formula bar shows the same number every time", parts))

    # 9. Dates are numbers
    parts = [text(320, 36, "A date is a number of days", size=26, bold=True),
             text(150, 82, "Short date", size=21, bold=True), cellbox(40, 96, 220, 56, "25/12/2026", align="right", size=26, bold=True, stroke=LINE, sw=2),
             arrow("M276 124H362", width=4), text(320, 110, "General", size=18, fill=LINE),
             text(490, 82, "General", size=21, bold=True), cellbox(380, 96, 220, 56, "46381", align="right", size=26, bold=True, stroke=LINE, sw=2),
             text(320, 190, "46381 days after the start of 1900", size=20),
             box(30, 224, 580, 150, BLUE, rx=12), text(320, 258, "So you can subtract dates", size=22, bold=True),
             text(320, 302, "01/01/2027 \u2212 25/12/2026", size=26, mono=True, bold=True), text(320, 346, "= 7 days", size=26, bold=True),
             box(30, 396, 580, 70, AMBER, rx=12), text(320, 426, "Day first or month first?", size=21, bold=True),
             text(320, 454, "It depends on your computer's region settings", size=18)]
    write("dates-are-numbers.svg", svg("The date 25/12/2026 in a cell. With the General format the same cell shows 46381, the number of days since the start of 1900. Below, 01/01/2027 minus 25/12/2026 equals 7 days", parts))

    # 10. Readable table: before and after
    data = [("Month", "Income", "Spent"), ("Jan", "120", "85"), ("Feb", "120", "110"), ("Mar", "150", "90")]
    money = [("Month", "Income", "Spent"), ("Jan", "$120.00", "$85.00"), ("Feb", "$120.00", "$110.00"), ("Mar", "$150.00", "$90.00")]
    parts = [text(320, 36, "Before and after", size=26, bold=True), text(160, 76, "Before", size=22, bold=True), text(480, 76, "After", size=22, bold=True)]
    for r in range(4):
        for c in range(3):
            w = [88, 92, 90][c]
            x = 14 + sum([88, 92, 90][:c])
            parts.append(cellbox(x, 92 + r * 46, w, 46, data[r][c], size=19, align="left" if c == 0 or r == 0 else "right"))
            w2 = [80, 110, 110][c]
            x2 = 326 + sum([80, 110, 110][:c])
            head = r == 0
            parts.append(cellbox(x2, 92 + r * 46, w2, 46, money[r][c], size=19, bold=head, fill="#DDEBF7" if head else "#ffffff",
                                 align="left" if c == 0 else "right" if not head else "center", stroke=INK if head else GRIDL, sw=2.5 if head else 1.5))
    parts += [box(30, 302, 580, 164, ("#f1f5f9", LINE), rx=12),
              text(320, 338, "A bold header row with a light fill", size=21, bold=True),
              text(320, 372, "A line under the headings", size=21, bold=True),
              text(320, 406, "Money in the Currency format, every row", size=21, bold=True),
              text(320, 444, "One colour, used for a reason", size=19, fill=LINE)]
    write("readable-table.svg", svg("The same table twice. Before: no formatting, plain numbers. After: a bold header row with a light blue fill and a line under it, and every money column in the Currency format, so it is much quicker to read", parts))

    # 11. The finished invoice
    cw = [220, 110, 70, 130]
    xs = [55]
    for w in cw:
        xs.append(xs[-1] + w)
    rows_ = [("Item", "Price", "Qty", "Total"), ("Paintbrushes, set of 10", "$4.50", "2", "$9.00"), ("Glue", "$1.25", "4", "$5.00"),
             ("Card", "$0.60", "10", "$6.00"), ("Scissors", "$3.00", "1", "$3.00")]
    parts = [cellbox(xs[0], 16, xs[-1] - xs[0], 52, "Invoice", align="center", bold=True, size=28, stroke=LINE, sw=2)]
    y = 68
    for r, row in enumerate(rows_):
        h = 62 if r == 1 else 42
        for c, s_ in enumerate(row):
            head = r == 0
            if r == 1 and c == 0:
                parts.append(f'<rect x="{xs[c]}" y="{y}" width="{cw[c]}" height="{h}" fill="#ffffff" stroke="{INK}" stroke-width="2.2"/>')
                parts += [text(xs[c] + 8, y + 26, "Paintbrushes,", size=19, anchor="start"), text(xs[c] + 8, y + 50, "set of 10", size=19, anchor="start")]
                continue
            parts.append(cellbox(xs[c], y, cw[c], h, s_, size=19, bold=head, fill="#E2EFDA" if head else "#ffffff",
                                 align="left" if c == 0 else "center" if head else "right", stroke=INK, sw=2.2))
        y += h
    for lab, b, d in [("Subtotal", "", "$23.00"), ("Tax rate", "10%", "$2.30"), ("Total to pay", "", "$25.30")]:
        parts += [cellbox(xs[0], y, cw[0], 42, lab, size=19, bold=lab == "Total to pay", stroke=GRIDL), cellbox(xs[1], y, cw[1], 42, b, size=19, align="right", stroke=GRIDL),
                  cellbox(xs[2], y, cw[2], 42, "", stroke=GRIDL), cellbox(xs[3], y, cw[3], 42, d, size=19, align="right", bold=lab == "Total to pay", stroke=GRIDL)]
        y += 42
    parts += [text(320, y + 28, "Merged title, header fill, wrapped text, Currency and %", size=18, fill=LINE)]
    write("invoice-layout.svg", svg("A finished invoice: the title Invoice merged and centred over four columns, a bold header row with a light fill, prices and totals in the Currency format, a long item name wrapped on two lines, a tax rate of 10%, and the total to pay, $25.30", parts))


def section_6():
    """Section 6 Sorting and Filtering (21 Dec 2026). Run on its own: python3 -c "import make_excel_diagrams as m; m.section_6()" in scripts/."""
    YEL = "#FFF2CC"
    FBLUE = "#0b5394"

    def cell(x, y, w, h, s, fill="#ffffff", size=20, bold=False, align="left", color=INK, stroke=GRIDL, sw=1.5):
        tx = x + 8 if align == "left" else x + w - 8 if align == "right" else x + w / 2
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
                + text(tx, y + h / 2 + size * 0.35, s, size=size, bold=bold, fill=color, anchor={"left": "start", "right": "end"}.get(align, "middle")))

    def tbl(x, y, widths, rows, rh=38, size=19, fills=None, nums=(), heads=None, head_color=INK, arrows=False, funnel=()):
        """A small table: row 0 is the bold header. fills: {row index: colour}. nums: column indexes lined up right.
        heads: row numbers drawn at the left (a list, one per row); arrows: filter arrows in the header; funnel: columns with a funnel."""
        out = []
        fills = fills or {}
        x0 = x
        if heads:
            for k, hnum in enumerate(heads):
                out.append(cell(x, y + k * rh, 40, rh, str(hnum), fill=HEAD, size=size - 2, bold=True, align="center",
                                color=FBLUE if k and isinstance(hnum, int) and head_color == FBLUE else INK))
            x0 = x + 40
        for r, line in enumerate(rows):
            cx = x0
            for c, s in enumerate(line):
                w = widths[c]
                out.append(cell(cx, y + r * rh, w, rh, str(s), fill=fills.get(r, "#ffffff"), size=size, bold=r == 0,
                                align="right" if (c in nums and r) else "left"))
                if r == 0 and arrows:
                    used = c in funnel
                    out.append(f'<rect x="{cx + w - 26}" y="{y + 7}" width="20" height="{rh - 14}" rx="3" fill="{"#e3eefb" if used else "#f3f3f3"}" stroke="{FBLUE if used else "#8a8a8a"}" stroke-width="1.5"/>')
                    if used:
                        out.append(f'<path d="M{cx + w - 22} {y + 13}h12l-4.5 5.5v5l-3 1.5v-6.5z" fill="none" stroke="{FBLUE}" stroke-width="1.6" stroke-linejoin="round"/>')
                    else:
                        out.append(f'<path d="M{cx + w - 21} {y + rh / 2 - 2}l5 6 5-6z" fill="{INK}"/>')
                cx += w
        return out

    # Course page picture: a sorted table with filter arrows
    parts = [text(240, 40, "Sorting and filtering", size=26, bold=True)]
    parts += tbl(60, 66, [190, 130], [["Name", "Score"], ["Cai", "20"], ["Eli", "17"], ["Ana", "14"], ["Dee", "12"], ["Ben", "9"]], rh=40, size=22, nums=(1,), arrows=True)
    parts += [arrow("M410 110V270", color=XL, width=5), text(416, 300, "Largest", size=17, anchor="middle", fill=LINE), text(416, 320, "first", size=17, anchor="middle", fill=LINE)]
    write("section-6-sorting-and-filtering.svg", svg("A small table of names and scores sorted from the highest score to the lowest, with filter arrows in the header row", parts, h=340, w=480))

    # 1. Sort A to Z
    before = ["Zara", "Leo", "Amir", "Ella", "Kofi", "Mia"]
    parts = [text(320, 36, "Sort A to Z", size=26, bold=True), text(140, 74, "Before", size=22, bold=True), text(500, 74, "After Sort A to Z", size=22, bold=True)]
    parts += tbl(60, 88, [160], [["Name"]] + [[n] for n in before], rh=40, size=21)
    parts += tbl(420, 88, [160], [["Name"]] + [[n] for n in sorted(before)], rh=40, size=21)
    parts += [arrow("M240 230H400", color=XL, width=5)]
    parts += [box(30, 378, 580, 88, AMBER, rx=12), text(320, 412, "A to Z = ascending (first to last)", size=21, bold=True),
              text(320, 446, "Z to A = descending (last to first)", size=21, bold=True)]
    write("sort-a-to-z.svg", svg("A list of six names before and after sorting. Before: Zara, Leo, Amir, Ella, Kofi, Mia. After Sort A to Z: Amir, Ella, Kofi, Leo, Mia, Zara. An arrow shows that A to Z is ascending and Z to A is descending", parts))

    # 2. Data tab > Sort & Filter group, and the header row staying put
    def rb(x, y, w, label, size=19, pressed=False):
        return (box(x, y, w, 40, ("#d3ecdc" if pressed else "#ffffff", XL if pressed else LINE), rx=5, sw=2) + text(x + w / 2, y + 27, label, size=size, bold=True))
    parts = [text(320, 36, "Data tab: Sort & Filter", size=26, bold=True), box(30, 54, 580, 116, ("#f3f4f6", LINE), rx=8, sw=2),
             rb(50, 70, 80, "A\u2192Z"), rb(140, 70, 80, "Z\u2192A"), rb(230, 70, 90, "Sort"), rb(330, 70, 120, "Filter"), rb(460, 70, 110, "Clear"),
             f'<path d="M346 82h16l-6 7v6l-4 2v-8z" fill="none" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>',
             text(320, 150, "Sort & Filter", size=19, fill=LINE)]
    parts += tbl(170, 196, [150, 150], [["Name", "Club"], ["Amir", "Music"], ["Ella", "Drama"], ["Kofi", "Chess"]], rh=40, size=21)
    parts += [box(30, 196, 128, 40, GREEN, rx=8, sw=2), text(94, 222, "Stays put", size=18, bold=True),
              arrow("M158 216H168", color=GREEN[1], width=3),
              box(30, 248, 128, 112, BLUE, rx=8, sw=2), text(94, 290, "Sorted", size=18, bold=True), text(94, 316, "rows", size=18, bold=True),
              box(30, 386, 580, 76, AMBER, rx=12), text(320, 418, "A bold header row stays at the top.", size=21, bold=True),
              text(320, 448, "Only the rows under it are sorted", size=20)]
    write("data-tab-sort-filter.svg", svg("The Sort and Filter group on Excel's Data tab, with the buttons Sort A to Z, Sort Z to A, Sort, Filter and Clear labelled. Below, a table whose bold header row Name and Club stays at the top while the rows under it are sorted", parts))

    # 3. Sort numbers
    sc = [14, 9, 20, 12, 17, 11]
    parts = [text(320, 36, "Sorting numbers", size=26, bold=True),
             text(110, 74, "Before", size=20, bold=True), text(320, 74, "Smallest to Largest", size=20, bold=True), text(530, 74, "Largest to Smallest", size=20, bold=True)]
    for x, vals in [(50, sc), (260, sorted(sc)), (470, sorted(sc, reverse=True))]:
        parts += tbl(x, 88, [120], [["Score"]] + [[v] for v in vals], rh=40, size=21, nums=(0,), fills={1: YEL} if x == 470 else None)
    parts += [box(30, 382, 580, 84, AMBER, rx=12), text(320, 414, "Largest to Smallest puts the top score first", size=21, bold=True),
              text(320, 446, "Both are the same buttons as A to Z and Z to A", size=19)]
    write("sort-numbers.svg", svg("A column of scores, 14, 9, 20, 12, 17 and 11, sorted two ways. Smallest to Largest gives 9, 11, 12, 14, 17, 20. Largest to Smallest gives 20, 17, 14, 12, 11, 9, so the top score is first", parts))

    # 4. Numbers stored as text
    parts = [text(320, 36, "A number stored as text", size=26, bold=True), text(160, 74, "Before", size=21, bold=True), text(480, 74, "After Smallest to Largest", size=21, bold=True)]
    col1 = [("14", "r"), ("9", "r"), ("20", "r"), ("12", "l"), ("17", "r"), ("11", "r")]
    col2 = [("9", "r"), ("11", "r"), ("14", "r"), ("17", "r"), ("20", "r"), ("12", "l")]
    for x, col in [(80, col1), (400, col2)]:
        parts.append(cell(x, 88, 160, 40, "Score", size=21, bold=True))
        for k, (v, al) in enumerate(col):
            parts.append(cell(x, 128 + k * 40, 160, 40, v, size=21, align="right" if al == "r" else "left", fill=YEL if al == "l" else "#ffffff"))
            if al == "l":
                parts.append(f'<path d="M{x + 2} {130 + k * 40}h12l-12 12z" fill="#15803d"/>')
    parts += [arrow("M250 250H390", color=XL, width=5),
              box(30, 384, 580, 82, AMBER, rx=12), text(320, 416, "Text lines up left and sorts after the numbers", size=20, bold=True),
              text(320, 448, "Type 12 again without the ' to fix it", size=19)]
    write("numbers-stored-as-text.svg", svg("A column of scores where 12 lines up on the left because it is stored as text. After Sort Smallest to Largest the real numbers 9, 11, 14, 17, 20 come first, and the text 12 is left at the bottom", parts))

    # 5. Sorting one column mixes up the rows
    start = [["Ana", 12], ["Ben", 18], ["Cai", 7]]
    parts = [text(320, 36, "Sort the whole table", size=26, bold=True)]
    parts += [box(20, 56, 290, 300, RED, rx=12), text(165, 90, "Wrong: one column", size=21, bold=True)]
    parts += tbl(55, 110, [110, 110], [["Name", "Points"], ["Ana", "18"], ["Ben", "12"], ["Cai", "7"]], rh=44, size=21, nums=(1,))
    parts += [text(165, 316, "Ana has Ben's 18!", size=20, bold=True, fill=RED[1]), text(165, 342, "The rows are mixed up", size=18, fill=RED[1])]
    parts += [box(330, 56, 290, 300, GREEN, rx=12), text(475, 90, "Right: whole rows", size=21, bold=True)]
    parts += tbl(365, 110, [110, 110], [["Name", "Points"], ["Ben", "18"], ["Ana", "12"], ["Cai", "7"]], rh=44, size=21, nums=(1,))
    parts += [text(475, 316, "Ben keeps his 18", size=20, bold=True, fill=GREEN[1]), text(475, 342, "Each record moved as one", size=18, fill=GREEN[1]),
              box(20, 376, 600, 90, AMBER, rx=12), text(320, 410, "Sort Warning? Choose", size=21, bold=True),
              text(320, 442, "\u201cExpand the selection\u201d", size=21, bold=True)]
    write("sort-mixing-rows.svg", svg("Two results of sorting a table of names and points by points. Wrong: only the Points column was sorted, so Ana now has 18 points, which belong to Ben. Right: the whole table was sorted, so each name kept its own points", parts))
    del start

    # 6. The Sort box, and a row's fill moving with it
    parts = [text(320, 36, "The Sort box", size=26, bold=True), box(20, 54, 330, 300, ("#ffffff", LINE), rx=8, sw=2),
             f'<rect x="20" y="54" width="330" height="40" rx="8" fill="#e5e7eb"/>', text(36, 81, "Sort", size=20, bold=True, anchor="start"),
             f'<rect x="38" y="110" width="22" height="22" rx="3" fill="{XL}"/>', '<path d="M42 121l5 5 9-10" fill="none" stroke="#fff" stroke-width="3"/>',
             text(70, 128, "My data has headers", size=19, anchor="start"),
             text(40, 174, "Sort by", size=19, anchor="start", bold=True), box(40, 184, 290, 40, ("#ffffff", LINE), rx=5, sw=2), text(52, 211, "Points", size=19, anchor="start"),
             text(40, 254, "Order", size=19, anchor="start", bold=True), box(40, 264, 290, 40, ("#ffffff", LINE), rx=5, sw=2), text(52, 291, "Largest to Smallest", size=19, anchor="start"),
             box(150, 314, 84, 32, ("#d3ecdc", XL), rx=5, sw=2), text(192, 336, "OK", size=18, bold=True),
             box(244, 314, 90, 32, ("#ffffff", LINE), rx=5, sw=2), text(289, 336, "Cancel", size=18)]
    parts += tbl(380, 80, [120, 110], [["Name", "Points"], ["Ben", "18"], ["Dee", "15"], ["Ana", "12"], ["Fay", "11"]], rh=42, size=20, nums=(1,), fills={1: YEL})
    parts += [text(495, 316, "Ben's yellow row", size=19, bold=True), text(495, 340, "moved to the top", size=19, bold=True),
              box(20, 376, 600, 90, AMBER, rx=12), text(320, 410, "Formats move with their rows", size=21, bold=True), text(320, 442, "Ctrl + Z undoes a sort", size=20)]
    write("sort-box.svg", svg("The Sort box: Sort by Points, Order Largest to Smallest, and a ticked box My data has headers, with OK and Cancel buttons. Beside it, the yellow row for Ben moves to the top with its fill", parts))

    # 7. Filter arrows, the funnel and blue row numbers
    rows = [["Name", "Event", "Points"], ["Ben", "Relay", "6"], ["Dee", "Relay", "10"], ["Gus", "Relay", "8"]]
    parts = [text(320, 36, "Filter: only the Relay rows", size=26, bold=True)]
    parts += tbl(90, 62, [130, 160, 110], rows, rh=46, size=21, nums=(2,), heads=[1, 3, 5, 8], head_color=FBLUE, arrows=True, funnel=(1,))
    parts += [box(30, 262, 280, 108, BLUE, rx=10, sw=2), text(170, 296, "Blue row numbers", size=20, bold=True),
              text(170, 324, "skip 2, 4, 6, 7, 9:", size=19), text(170, 350, "those rows are hidden", size=19),
              box(330, 262, 280, 108, GREEN, rx=10, sw=2), text(470, 296, "A funnel on the arrow", size=20, bold=True),
              text(470, 324, "shows this column", size=19), text(470, 350, "is filtered", size=19),
              box(30, 388, 580, 78, AMBER, rx=12), text(320, 420, "3 of 8 records found", size=21, bold=True), text(320, 450, "Hidden, not deleted", size=20)]
    write("filter-arrows.svg", svg("A sports day table with filter arrows in the header row. The Event column is filtered to Relay, so its arrow shows a funnel. Only rows 3, 5 and 8 show, their row numbers are blue, and the hidden rows are skipped", parts))

    # 8. Number Filters, and SUM still adds hidden rows
    parts = [text(320, 36, "Number Filters", size=26, bold=True), box(20, 54, 300, 300, ("#ffffff", LINE), rx=8, sw=2)]
    items = [("Sort Smallest to Largest", False), ("Sort Largest to Smallest", False), ("Clear Filter From \u201cPoints\u201d", False), ("Number Filters \u25b8", True)]
    for k, (lab, hi) in enumerate(items):
        yy = 66 + k * 44
        if hi:
            parts.append(f'<rect x="26" y="{yy}" width="288" height="40" rx="4" fill="#d3ecdc"/>')
        parts.append(text(40, yy + 27, lab, size=18, anchor="start", bold=hi))
    parts += [text(40, 274, "Greater Than Or Equal To", size=18, anchor="start", bold=True),
              box(40, 288, 120, 40, ("#ffffff", LINE), rx=5, sw=2), text(56, 315, "8", size=20, anchor="start")]
    parts += tbl(344, 60, [100, 100], [["Name", "Points"], ["Ana", "8"], ["Cai", "9"], ["Dee", "10"], ["Gus", "8"], ["Hana", "9"]], rh=40, size=19, nums=(1,), arrows=True, funnel=(1,))
    parts += [cell(344, 312, 100, 40, "Total", size=19, bold=True), cell(444, 312, 100, 40, "62", size=19, align="right", bold=True, fill=YEL),
              box(20, 376, 600, 90, AMBER, rx=12), text(320, 410, "5 rows show, but SUM still shows 62:", size=20, bold=True),
              text(320, 442, "SUM adds the hidden rows too", size=20)]
    write("number-filters.svg", svg("The filter arrow menu of the Points column: Sort Smallest to Largest, Sort Largest to Smallest, Clear Filter From Points, and Number Filters with Greater Than Or Equal To 8. Below, five rows with 8 or more points are showing, and the SUM total underneath still shows 62", parts))

    # 9. Project: the film collection, sorted by year and filtered to DVD
    rows = [["Title", "Year", "Format", "My rating"], ["Home Alone", "1990", "DVD", "7"], ["The Lion King", "1994", "DVD", "9"],
            ["Toy Story", "1995", "DVD", "8"], ["Finding Nemo", "2003", "DVD", "9"]]
    parts = [text(320, 36, "Film collection", size=26, bold=True)]
    parts += tbl(14, 60, [180, 90, 130, 140], rows, rh=46, size=20, nums=(1, 3), heads=[1, 2, 3, 4, 6], head_color=FBLUE, arrows=True, funnel=(2,))
    parts += [box(20, 300, 600, 62, ("#ffffff", LINE), rx=8, sw=2), cell(30, 310, 190, 42, "Coco, 2017", fill=YEL, size=18),
              text(232, 338, "Blu-ray: hidden, and still yellow", size=18, anchor="start"),
              box(20, 378, 600, 88, AMBER, rx=12), text(320, 410, "Sorted by Year, oldest first", size=21, bold=True), text(320, 442, "Filtered to DVD: 4 of 8 records found", size=20)]
    write("film-collection.svg", svg("A film collection table with the columns Title, Year, Format and My rating, sorted by year from Home Alone (1990) to Coco (2017), with filter arrows in the header row. The Format column is filtered to DVD, and Coco's row has a yellow fill", parts))


CH = ["#4472C4", "#ED7D31", "#A5A5A5", "#FFC000", "#5B9BD5", "#70AD47", "#264478", "#9E480E", "#636363", "#997300", "#255E91", "#43682B"]   # Excel's chart colours


def nice(hi):
    """A round top for an axis from 0, and its step (about 4 or 5 steps)."""
    import math
    raw = hi / 5
    p = 10 ** math.floor(math.log10(raw))
    f = raw / p
    step = (1 if f <= 1 else 2 if f <= 2 else 2.5 if f <= 2.5 else 5 if f <= 5 else 10) * p
    return math.ceil(hi / step - 1e-9) * step, step


def fmtn(v):
    return str(int(v)) if float(v).is_integer() else f"{v:g}"


def mchart(x, y, w, h, kind, cats, series, size=17, labels=False, legend=False, title=None, xt=None, yt=None, dots=True):
    """A chart drawn the way Excel draws it (white, light grid lines, Excel's colours), with text of at least 17px.
    kind: column, bar, line or pie. series: [(name, [values])]. A pie uses the first series. xt and yt: axis titles."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#ffffff" stroke="#bfbfbf" stroke-width="1.5"/>']
    top, bottom, left, right = y + 10, y + h - 8, x + 8, x + w - 12
    cw = size * 0.56   # about how wide one letter is
    if title:
        out.append(text(x + w / 2, y + size + 14, title, size=size + 2, fill="#404040"))
        top = y + size + 30
    if legend:   # under the chart, on two lines if one is too wide
        names = cats if kind == "pie" else [n for n, _ in series]
        widths = [22 + len(n) * size * 0.52 + 16 for n in names]
        lines = [list(range(len(names)))]
        if sum(widths) > w - 16:
            half = (len(names) + 1) // 2
            lines = [list(range(half)), list(range(half, len(names)))]
        for li, line in enumerate(lines):
            ly = bottom - (len(lines) - 1 - li) * (size + 10)
            lx = x + (w - sum(widths[i] for i in line)) / 2
            for i in line:
                out.append(f'<rect x="{lx:.1f}" y="{ly - size - 1:.1f}" width="14" height="14" fill="{CH[i % len(CH)]}"/>')
                out.append(text(lx + 20, ly - 4, names[i], size=size, anchor="start", fill="#404040"))
                lx += widths[i]
        bottom -= len(lines) * (size + 10) + 4
    if kind == "pie":
        import math
        vals = series[0][1]
        total = sum(vals)
        cx, cy = x + w / 2, (top + bottom) / 2
        r = min(right - left, bottom - top) / 2 - 4
        a = -math.pi / 2
        for i, v in enumerate(vals):
            a2 = a + v / total * 2 * math.pi
            big = 1 if a2 - a > math.pi else 0
            p1 = f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}"
            p2 = f"{cx + r * math.cos(a2):.1f} {cy + r * math.sin(a2):.1f}"
            out.append(f'<path d="M{cx:.1f} {cy:.1f}L{p1}A{r:.1f} {r:.1f} 0 {big} 1 {p2}Z" fill="{CH[i % len(CH)]}" stroke="#ffffff" stroke-width="2"/>')
            if labels and v / total >= 0.06:
                m = (a + a2) / 2
                dark = CH[i % len(CH)] in ("#ED7D31", "#A5A5A5", "#FFC000", "#5B9BD5", "#70AD47")
                out.append(text(cx + r * 0.62 * math.cos(m), cy + r * 0.62 * math.sin(m) + size * 0.35, fmtn(v), size=size, bold=True, fill="#1f1f1f" if dark else "#ffffff"))
            a = a2
        return out
    hi = max(max(v for v in vals) for _, vals in series)
    top_v, step = nice(hi)
    ticks = [step * k for k in range(int(round(top_v / step)) + 1)]
    if xt:
        out.append(text(x + w / 2, bottom - 4, xt, size=size, bold=True, fill="#404040"))
        bottom -= size + 12
    if yt:
        ym = (top + bottom) / 2
        out.append(f'<text x="{left + size:.1f}" y="{ym:.1f}" font-size="{size}" font-weight="700" fill="#404040" text-anchor="middle" transform="rotate(-90 {left + size:.1f} {ym:.1f})">{yt}</text>')
        left += size + 12
    n = len(cats)
    if kind == "bar":
        catw = max(len(c) for c in cats) * cw + 10
        pl, pb, pt = left + catw, bottom - size - 8, top
        band = (pb - pt) / n
        gap = (right - pl) / max(1, len(ticks) - 1)
        every = 1 if gap > max(len(fmtn(t)) for t in ticks) * cw + 12 else 2   # leave out every other label when they would touch
        for k, t in enumerate(ticks):
            tx = pl + t / top_v * (right - pl)
            out.append(f'<path d="M{tx:.1f} {pt}V{pb:.1f}" stroke="#d9d9d9" stroke-width="1.5"/>')
            if k % every == 0:
                out.append(text(tx, pb + size + 4, fmtn(t), size=size, fill="#404040"))
        gh = band * 0.64 / len(series)
        for i, c in enumerate(cats):
            cy = pb - band * (i + 0.5)
            out.append(text(pl - 8, cy + size * 0.35, c, size=size, anchor="end", fill="#404040"))
            for si, (_, vals) in enumerate(series):
                by = pb - band * (i + 1) + band * 0.18 + gh * (len(series) - 1 - si)
                out.append(f'<rect x="{pl:.1f}" y="{by:.1f}" width="{vals[i] / top_v * (right - pl):.1f}" height="{gh - 1:.1f}" fill="{CH[si]}"/>')
                if labels:
                    out.append(text(pl + vals[i] / top_v * (right - pl) + 6, by + gh / 2 + size * 0.35, fmtn(vals[i]), size=size, anchor="start", bold=True, fill="#404040"))
        out.append(f'<path d="M{pl:.1f} {pt}V{pb:.1f}" stroke="#8c8c8c" stroke-width="2"/>')
        return out
    tw = max(len(fmtn(t)) for t in ticks) * cw + 10
    pl, pb, pt = left + tw, bottom - size - 10, top
    band = (right - pl) / n
    yof = lambda v: pb - v / top_v * (pb - pt)
    for t in ticks:
        out.append(f'<path d="M{pl:.1f} {yof(t):.1f}H{right}" stroke="#d9d9d9" stroke-width="1.5"/>')
        out.append(text(pl - 6, yof(t) + size * 0.35, fmtn(t), size=size, anchor="end", fill="#404040"))
    fit = max(1, int((band - 4) / (size * 0.52)))
    for i, c in enumerate(cats):
        shown = c if len(c) <= fit else c[:max(1, fit - 1)] + "\u2026"
        out.append(text(pl + band * (i + 0.5), pb + size + 6, shown, size=size, fill="#404040"))
    if kind == "column":
        gw = band * 0.64 / len(series)
        for si, (_, vals) in enumerate(series):
            for i, v in enumerate(vals):
                bx = pl + band * i + band * 0.18 + gw * si
                out.append(f'<rect x="{bx:.1f}" y="{yof(v):.1f}" width="{gw - 1:.1f}" height="{pb - yof(v):.1f}" fill="{CH[si]}"/>')
                if labels:
                    out.append(text(bx + gw / 2, yof(v) - 6, fmtn(v), size=size, bold=True, fill="#404040"))
    else:
        for si, (_, vals) in enumerate(series):
            pts = " L".join(f"{pl + band * (i + 0.5):.1f} {yof(v):.1f}" for i, v in enumerate(vals))
            out.append(f'<path d="M{pts}" fill="none" stroke="{CH[si]}" stroke-width="4" stroke-linejoin="round"/>')
            for i, v in enumerate(vals):
                if dots:
                    out.append(f'<circle cx="{pl + band * (i + 0.5):.1f}" cy="{yof(v):.1f}" r="5.5" fill="{CH[si]}" stroke="#fff" stroke-width="1.5"/>')
                if labels:
                    out.append(text(pl + band * (i + 0.5), yof(v) - 12, fmtn(v), size=size, bold=True, fill="#404040"))
    out.append(f'<path d="M{pl:.1f} {pb:.1f}H{right}" stroke="#8c8c8c" stroke-width="2"/>')
    return out


def section_7():
    """Section 7 Charts (21 Dec 2026). Run on its own: python3 -c "import make_excel_diagrams as m; m.section_7()" in scripts/.
    The numbers are made up, as in the lessons (scripts/make_excel_section7.py)."""
    def tbl(x, y, widths, rows, rh=40, size=19, nums=(), shade=None):
        """A small table: row 0 is bold. shade: {column index: colour} for the data rows."""
        out = []
        for r, line in enumerate(rows):
            cx = x
            for c, s in enumerate(line):
                w = widths[c]
                fill = (shade or {}).get(c, "#ffffff") if r else "#f3f4f6"
                out.append(f'<rect x="{cx}" y="{y + r * rh}" width="{w}" height="{rh}" fill="{fill}" stroke="{GRIDL}" stroke-width="1.5"/>')
                right = c in nums and r
                out.append(text(cx + w - 8 if right else cx + 8, y + r * rh + rh / 2 + size * 0.35, str(s), size=size, bold=r == 0, anchor="end" if right else "start"))
                cx += w
        return out

    books = [("Ana", 4), ("Ben", 7), ("Cai", 2), ("Dee", 5), ("Eli", 6)]
    # Course page picture
    parts = [text(240, 36, "Charts", size=26, bold=True)]
    parts += mchart(16, 54, 216, 270, "column", ["A", "B", "C", "D"], [("x", [4, 7, 2, 5])], size=17)
    parts += mchart(248, 54, 216, 270, "line", ["1", "2", "3", "4"], [("x", [2, 5, 4, 8])], size=17)
    write("section-7-charts.svg", svg("A column chart and a line chart drawn from a small table of numbers", parts, h=340, w=480))

    # 1. Why charts help: a table and the same numbers as a chart
    parts = [text(320, 36, "A table or a chart?", size=26, bold=True)]
    parts += tbl(20, 64, [110, 100], [["Name", "Books"]] + [list(b) for b in books], rh=44, size=20, nums=(1,))
    parts += [arrow("M240 196H268", color=XL, width=5)]
    parts += mchart(280, 60, 340, 280, "column", [b[0] for b in books], [("Books", [b[1] for b in books])], size=17, title="Books")
    parts += [box(20, 368, 600, 98, AMBER, rx=12), text(320, 404, "Which pupil read the most? The fewest?", size=21, bold=True),
              text(320, 438, "The chart shows it at a glance: Ben and Cai", size=20)]
    write("why-charts-help.svg", svg("The same five numbers shown two ways. On the left, a table of how many books five pupils read: Ana 4, Ben 7, Cai 2, Dee 5 and Eli 6. On the right, a column chart of the same numbers, where Ben's tall column and Cai's short column stand out at once", parts))

    # 2. Series and categories
    parts = [text(320, 36, "Series and categories", size=26, bold=True)]
    parts += tbl(30, 64, [110, 100], [["Name", "Books"]] + [list(b) for b in books], rh=42, size=20, nums=(1,), shade={0: "#dbeafe", 1: "#fef3c7"})
    parts += [f'<rect x="30" y="64" width="210" height="252" fill="none" stroke="{XL}" stroke-width="4"/>', text(135, 340, "Data range A1:B6", size=19, bold=True, fill=XL)]
    parts += mchart(300, 60, 320, 250, "column", [b[0] for b in books], [("Books", [b[1] for b in books])], size=17, title="Books")
    parts += [box(30, 364, 280, 102, BLUE, rx=10, sw=2), text(170, 398, "Column A: categories", size=19, bold=True),
              text(170, 428, "the labels under", size=18), text(170, 452, "the columns", size=18),
              box(330, 364, 290, 102, AMBER, rx=10, sw=2), text(475, 398, "Column B: one series", size=19, bold=True),
              text(475, 428, "the heights; its heading", size=18), text(475, 452, "Books is the title", size=18)]
    write("series-and-categories.svg", svg("A data range A1:B6 with its parts labelled. Column A holds the categories, the names Ana to Eli, which become the labels under the columns. Column B holds the series Books, which becomes the height of each column. The heading Books becomes the chart title", parts))

    # 3. The two axes
    goals = [("Ana", 6), ("Ben", 3), ("Cai", 8), ("Dee", 5)]
    parts = [text(320, 36, "The axes of a column chart", size=26, bold=True)]
    parts += mchart(150, 58, 340, 300, "column", [g[0] for g in goals], [("Goals", [g[1] for g in goals])], size=18, title="Goals")
    parts += [box(10, 120, 130, 110, BLUE, rx=10, sw=2), text(75, 154, "Vertical", size=19, bold=True), text(75, 180, "axis:", size=19, bold=True), text(75, 208, "the scale", size=18),
              arrow("M140 175H150", color=BLUE[1], width=4),
              box(500, 270, 130, 110, GREEN, rx=10, sw=2), text(565, 302, "Horizontal", size=19, bold=True), text(565, 328, "axis: the", size=18), text(565, 354, "categories", size=18),
              arrow("M500 328H494", color=GREEN[1], width=4),
              box(20, 386, 600, 80, AMBER, rx=12), text(320, 418, "The scale starts at 0,", size=21, bold=True), text(320, 448, "so the heights are fair to compare", size=20)]
    write("chart-axes.svg", svg("A column chart of goals for four players, Ana 6, Ben 3, Cai 8 and Dee 5. The horizontal axis along the bottom is labelled with the player names, and the vertical axis up the side has a scale from 0 to 8 goals", parts))

    # 4. Column or bar for long labels
    clubs = [("Chess club", 12), ("Football club", 25), ("Art and craft club", 18), ("Coding club", 15), ("School choir", 21)]
    parts = [text(320, 36, "Long labels: use a bar chart", size=26, bold=True),
             text(160, 74, "Column: names cut short", size=19, bold=True, fill=RED[1]), text(480, 74, "Bar: names in full", size=19, bold=True, fill=GREEN[1])]
    parts += mchart(10, 88, 300, 280, "column", [c[0] for c in clubs], [("Pupils", [c[1] for c in clubs])], size=17)
    parts += mchart(320, 88, 310, 280, "bar", [c[0] for c in clubs], [("Pupils", [c[1] for c in clubs])], size=17)
    parts += [box(20, 384, 600, 82, AMBER, rx=12), text(320, 416, "A bar chart puts the labels at the left.", size=20, bold=True),
              text(320, 446, "The first row of the table is at the bottom", size=19)]
    write("column-vs-bar.svg", svg("The same club numbers drawn twice. In the column chart the long club names under the columns are squashed and hard to read. In the bar chart the names Chess club, Football club, Art and craft club, Coding club and School choir sit at the left in full, with a sideways bar for each", parts))

    # 5. A line chart and its trend
    plant = [2, 4, 7, 9, 12, 14]
    parts = [text(320, 36, "A line shows change over time", size=26, bold=True)]
    parts += mchart(30, 56, 580, 316, "line", [f"Wk {k}" for k in range(1, 7)], [("Height (cm)", plant)], size=18, title="Height (cm)")
    parts += [arrow("M200 330L440 229", color=GREEN[1], width=5), text(480, 300, "Trend: going up", size=21, bold=True, fill=GREEN[1]),
              box(20, 386, 600, 80, AMBER, rx=12), text(320, 418, "Each dot is one data point.", size=21, bold=True), text(320, 448, "The line joins them in row order", size=20)]
    write("line-chart-trend.svg", svg("A line chart of a bean plant's height over six weeks: 2, 4, 7, 9, 12 and 14 centimetres. Each value is a dot, the dots are joined by a line, and an arrow along the line is labelled trend: going up", parts))

    # 6. Times out of order make the line jump
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    vis = [120, 150, 140, 190, 230, 260]
    mixed = ["Mar", "Jan", "Jun", "Feb", "May", "Apr"]
    mvals = [vis[months.index(m)] for m in mixed]
    parts = [text(320, 36, "Keep the times in order", size=26, bold=True),
             text(160, 74, "In order: a clear trend", size=19, bold=True, fill=GREEN[1]), text(480, 74, "Mixed up: it jumps about", size=19, bold=True, fill=RED[1])]
    parts += mchart(10, 88, 305, 280, "line", months, [("Visitors", vis)], size=17)
    parts += mchart(325, 88, 305, 280, "line", mixed, [("Visitors", mvals)], size=17)
    parts += [box(20, 384, 600, 82, AMBER, rx=12), text(320, 416, "Excel draws the points in the order of the rows,", size=20, bold=True),
              text(320, 446, "so sort the times into order first", size=19)]
    write("line-order-mistake.svg", svg("Two line charts of the same six months of visitors. In the first the months are in order, Jan to Jun, and the line climbs steadily. In the second the table has the months mixed up, Mar, Jan, Jun, Feb, May, Apr, so the line jumps up and down and shows no clear trend", parts))

    # 7. A pie chart of a day
    day = [("Sleep", 9), ("School", 7), ("Homework", 2), ("Play", 3), ("Meals", 2), ("Other", 1)]
    parts = [text(320, 36, "A pie: parts of a whole", size=26, bold=True)]
    parts += mchart(30, 54, 580, 322, "pie", [d[0] for d in day], [("Hours", [d[1] for d in day])], size=17, labels=True, legend=True, title="Hours in a school day")
    parts += [box(20, 388, 600, 78, AMBER, rx=12), text(320, 420, "The slices together make the whole: 24 hours.", size=20, bold=True),
              text(320, 448, "A bigger value gets a bigger slice", size=19)]
    write("pie-chart-day.svg", svg("A pie chart of the 24 hours in a school day: Sleep 9 hours is the biggest slice, then School 7, Play 3, Homework 2, Meals 2 and Other 1. A legend under the pie says which colour is which activity", parts))

    # 8. A few slices, or far too many
    parts = [text(320, 36, "Keep to about 6 slices", size=26, bold=True),
             text(160, 74, "4 slices: easy to read", size=19, bold=True, fill=GREEN[1]), text(480, 74, "12 slices: too many", size=19, bold=True, fill=RED[1])]
    parts += mchart(10, 88, 300, 280, "pie", ["a", "b", "c", "d"], [("x", [12, 9, 5, 4])], size=18, labels=True)
    parts += mchart(330, 88, 300, 280, "pie", [str(k) for k in range(12)], [("x", [9, 8, 8, 7, 7, 6, 6, 5, 5, 4, 4, 3])], size=17)
    parts += [box(20, 384, 600, 82, AMBER, rx=12), text(320, 416, "Data labels write each value on its slice.", size=20, bold=True),
              text(320, 446, "Thin slices are hard to tell apart", size=19)]
    write("pie-too-many-slices.svg", svg("Two pie charts. The first has four slices with data labels, 12, 9, 5 and 4, and is easy to read. The second has twelve thin slices in similar colours, which are hard to tell apart", parts))

    # 9. Choosing a chart
    parts = [text(320, 36, "Which chart?", size=26, bold=True), box(20, 56, 600, 46, GREY_BOX, rx=10, sw=2), text(320, 86, "What do the numbers show?", size=21, bold=True)]
    rows = [(("Comparing", "separate things"), "Column or bar", "column"), (("Change", "over time"), "Line", "line"), (("Parts of", "a whole"), "Pie", "pie")]
    for k, (q, a, kind) in enumerate(rows):
        yy = 120 + k * 116
        parts += [box(20, yy, 250, 96, BLUE, rx=10, sw=2), text(145, yy + 42, q[0], size=19, bold=True), text(145, yy + 68, q[1], size=19, bold=True),
                  arrow(f"M272 {yy + 48}H320", color=XL, width=5), box(330, yy, 150, 96, GREEN, rx=10, sw=2), text(405, yy + 56, a, size=20, bold=True)]
        parts += mchart(492, yy, 128, 96, kind, ["", "", ""] if kind != "pie" else ["a", "b", "c"], [("x", [3, 5, 4] if kind != "line" else [2, 3, 5])], size=1)
    write("choose-a-chart.svg", svg("A decision diagram for choosing a chart. Comparing separate things leads to a column or bar chart. Change over time leads to a line chart. Parts of a whole leads to a pie chart. A small picture of each chart is beside its answer", parts))

    # 10. Change Chart Type
    money = [("Snacks", 4), ("Games", 6), ("Saving", 8), ("Gifts", 2)]
    parts = [text(320, 36, "Change Chart Type", size=26, bold=True), box(20, 54, 600, 72, ("#f3f4f6", LINE), rx=8, sw=2),
             text(40, 82, "Chart Design", size=18, bold=True, anchor="start", fill=XL), f'<path d="M40 88H150" stroke="{XL}" stroke-width="3"/>',
             box(166, 64, 124, 50, WHITE_BOX, rx=5, sw=2), text(228, 95, "Add Element", size=17),
             box(302, 64, 196, 50, ("#d3ecdc", XL), rx=5, sw=3), text(400, 95, "Change Chart Type", size=17, bold=True),
             box(510, 64, 96, 50, WHITE_BOX, rx=5, sw=2), text(558, 95, "Styles", size=17)]
    parts += mchart(20, 146, 280, 230, "line", [m[0] for m in money], [("Pocket money", [m[1] for m in money])], size=17)
    parts += [arrow("M306 260H334", color=XL, width=5)]
    parts += mchart(340, 146, 280, 230, "pie", [m[0] for m in money], [("Pocket money", [m[1] for m in money])], size=17, labels=True, legend=True)
    parts += [box(20, 390, 600, 76, AMBER, rx=12), text(320, 420, "The data stays the same.", size=21, bold=True), text(320, 450, "A pie has no axes, so axis titles go", size=19)]
    write("change-chart-type.svg", svg("The Chart Design tab with the Change Chart Type button. An arrow shows a line chart of pocket money turning into a pie chart of the same numbers, Snacks 4, Games 6, Saving 8 and Gifts 2", parts))

    # 11. Chart elements and the + button
    rain = [("Jan", 78), ("Feb", 55), ("Mar", 61), ("Apr", 42), ("May", 48)]
    parts = [text(320, 36, "Chart elements", size=26, bold=True)]
    parts += mchart(20, 54, 390, 320, "column", [r[0] for r in rain], [("Rain (mm)", [r[1] for r in rain])], size=17, title="Rain each month", xt="Month", yt="Rain (mm)")
    parts += [box(380, 60, 30, 30, ("#ffffff", "#8c8c8c"), rx=4, sw=2), text(395, 83, "+", size=24, bold=True, fill=XL),
              box(426, 54, 194, 214, ("#ffffff", LINE), rx=8, sw=2), text(440, 84, "Chart Elements", size=18, bold=True, anchor="start")]
    for k, (lab, on) in enumerate([("Chart Title", True), ("Axis Titles", True), ("Legend", False), ("Data Labels", False)]):
        yy = 104 + k * 40
        parts += [f'<rect x="440" y="{yy}" width="20" height="20" rx="3" fill="{XL if on else "#ffffff"}" stroke="{XL if on else LINE}" stroke-width="2"/>',
                  '<path d="M444 {0}l5 5 8-10" fill="none" stroke="#fff" stroke-width="3"/>'.format(yy + 10) if on else "",
                  text(470, yy + 17, lab, size=18, anchor="start")]
    parts += [box(426, 284, 194, 90, BLUE, rx=10, sw=2), text(523, 314, "Put the units", size=18, bold=True), text(523, 340, "in the axis title:", size=18), text(523, 364, "Rain (mm)", size=18, bold=True),
              box(20, 390, 600, 76, AMBER, rx=12), text(320, 420, "Click the + beside a chart to add", size=20, bold=True), text(320, 450, "the title, axis titles, legend and data labels", size=19)]
    write("chart-elements.svg", svg("A column chart of monthly rain with its parts labelled: the chart title Rain each month at the top, the vertical axis title Rain (mm) up the side, the horizontal axis title Month under the chart, and the plus button, Chart Elements, at the top right with a menu of tick boxes for Chart Title, Axis Titles, Legend and Data Labels", parts))

    # 12. When a legend matters
    g2 = [("Ana", 6, 4), ("Ben", 3, 6), ("Cai", 8, 2), ("Dee", 5, 5)]
    parts = [text(320, 36, "When does a chart need a legend?", size=26, bold=True),
             text(160, 74, "Two series: yes", size=19, bold=True, fill=GREEN[1]), text(480, 74, "One series: no", size=19, bold=True, fill=LINE)]
    parts += mchart(10, 88, 305, 290, "column", [g[0] for g in g2], [("Goals", [g[1] for g in g2]), ("Assists", [g[2] for g in g2])], size=17, legend=True, title="Goals and assists")
    parts += mchart(325, 88, 305, 290, "column", [g[0] for g in g2], [("Goals", [g[1] for g in g2])], size=17, title="Goals")
    parts += [box(20, 392, 600, 74, AMBER, rx=12), text(320, 422, "The legend says which colour is which series.", size=20, bold=True),
              text(320, 450, "With one series, the title says it", size=19)]
    write("chart-legend.svg", svg("Two column charts. The first has two series, Goals in blue and Assists in orange, and a legend under it that names the colours. The second has one series and no legend, because its title already says what the columns are", parts))

    # 13. Project: the weather chart
    week = [("Mon", 14, 2), ("Tue", 16, 0), ("Wed", 15, 5), ("Thu", 11, 12), ("Fri", 12, 8), ("Sat", 17, 1), ("Sun", 19, 0)]
    parts = [text(320, 36, "Weather chart", size=26, bold=True)]
    parts += tbl(10, 56, [56, 96, 80], [["Day", "Temp \u00b0C", "Rain"]] + [list(w) for w in week], rh=40, size=18, nums=(1, 2), shade={0: "#dbeafe", 1: "#fef3c7"})
    parts += mchart(254, 56, 376, 320, "line", [w[0] for w in week], [("Max temp", [w[1] for w in week])], size=17, title="Temperature this week", xt="Day", yt="Temperature (\u00b0C)")
    parts += [box(10, 392, 620, 74, AMBER, rx=12), text(320, 422, "A line chart of A1:B8, with a title", size=20, bold=True), text(320, 450, "and axis titles: the line dips on Thursday", size=19)]
    write("weather-chart.svg", svg("A weather table for one week, with the day, the highest temperature in \u00b0C and the rain each day, and the line chart made from it. The chart has the title Temperature this week, the horizontal axis title Day and the vertical axis title Temperature (\u00b0C), and the line rises to 19 degrees on Sunday", parts))


def section_8():
    """Section 8 Simple Decisions (21 Dec 2026). Run on its own: python3 -c "import make_excel_diagrams as m; m.section_8()" in scripts/.
    The numbers are made up, as in the lessons (scripts/make_excel_section8.py). Conditional formatting colours are Excel's presets."""
    from make_html_diagrams import MONO
    CF = {"red": ("#FFC7CE", "#9C0006"), "yellow": ("#FFEB9C", "#9C5700"), "green": ("#C6EFCE", "#006100")}

    def tbl(x, y, widths, rows, rh=40, size=19, nums=(), paint=None, head=True):
        """A small table: row 0 is bold (head). paint: {(row, col): "red" | "yellow" | "green" | "#hex"} colours a cell."""
        out = []
        for r, line in enumerate(rows):
            cx = x
            for c, v in enumerate(line):
                w = widths[c]
                p = (paint or {}).get((r, c))
                fill, ink = (CF[p] if p in CF else (p, INK)) if p else (("#f3f4f6" if r == 0 and head else "#ffffff"), INK)
                out.append(f'<rect x="{cx}" y="{y + r * rh}" width="{w}" height="{rh}" fill="{fill}" stroke="{GRIDL}" stroke-width="1.5"/>')
                right = c in nums and r
                out.append(text(cx + w - 8 if right else cx + 8, y + r * rh + rh / 2 + size * 0.35, str(v), size=size, bold=r == 0 and head,
                                anchor="end" if right else "start", fill=ink))
                cx += w
        return out

    def code(x, y, pieces, size=24, anchor="middle"):
        """Monospaced code. pieces: [(text, colour)]. Each piece is pinned to its place with textLength, so boxes drawn under a piece
        line up in every font. Returns (parts, places) where places[k] = (x of the piece's start, its width)."""
        cw = size * 0.6
        total = sum(len(t) for t, _ in pieces) * cw
        x0 = x - total / 2 if anchor == "middle" else x
        out, places, k = [], [], 0
        for t_, colr in pieces:
            w = len(t_) * cw
            out.append(f'<text x="{x0 + k * cw:.1f}" y="{y}" font-size="{size}" font-family="{MONO}" fill="{colr}" textLength="{w:.1f}" '
                       f'lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape_(t_)}</text>')
            places.append((x0 + k * cw, w))
            k += len(t_)
        return out, places

    def escape_(s):
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    def mono(x, y, s, size=20, anchor="middle", fill=INK, bold=False):
        return text(x, y, s, size=size, anchor=anchor, fill=fill, bold=bold, mono=True)

    # Course page picture
    parts = [text(240, 36, "Simple Decisions", size=26, bold=True)]
    parts += tbl(40, 58, [110, 140, 150], [["Name", "Score", "Result"], ["Ana", 72, "Pass"], ["Ben", 45, "Try again"], ["Cai", 91, "Pass"], ["Dee", 38, "Try again"]],
                 rh=44, size=20, nums=(1,), paint={(2, 1): "red", (4, 1): "red"})
    parts += [box(20, 288, 440, 40, GREY_BOX, rx=8, sw=2), mono(240, 315, '=IF(B2>=50,"Pass","Try again")', size=18)]
    write("section-8-simple-decisions.svg", svg("A column of test scores with an IF formula showing Pass or Try again beside each one, and the low scores coloured light red", parts, h=340, w=480))

    # 1. Comparison signs
    signs = [("Sign", "Means"), ("=", "equal to"), ("<>", "not equal to"), (">", "greater than"), ("<", "less than"), (">=", "greater than or equal to"), ("<=", "less than or equal to")]
    parts = [text(320, 36, "Comparison signs", size=26, bold=True)]
    for r, (sg, mean) in enumerate(signs):
        y = 56 + r * 44
        fill = "#f3f4f6" if r == 0 else "#ffffff"
        parts += [f'<rect x="20" y="{y}" width="70" height="44" fill="{fill}" stroke="{GRIDL}" stroke-width="1.5"/>',
                  f'<rect x="90" y="{y}" width="262" height="44" fill="{fill}" stroke="{GRIDL}" stroke-width="1.5"/>',
                  (text(55, y + 29, sg, size=19, bold=True) if r == 0 else mono(55, y + 30, sg, size=23, bold=True, fill=BLUE[1])),
                  text(100, y + 29, mean, size=19, anchor="start", bold=r == 0)]
    parts += [box(376, 60, 244, 132, GREEN, rx=10, sw=2), text(498, 92, "B2 holds 72", size=19), mono(498, 128, "=B2>=50", size=22),
              text(498, 170, "TRUE", size=26, bold=True, fill=GREEN[1]),
              box(376, 220, 244, 132, RED, rx=10, sw=2), text(498, 252, "B2 holds 45", size=19), mono(498, 288, "=B2>=50", size=22),
              text(498, 330, "FALSE", size=26, bold=True, fill=RED[1]),
              box(20, 386, 600, 80, AMBER, rx=12), text(320, 418, "A comparison always gives", size=21, bold=True),
              text(320, 448, "TRUE (yes) or FALSE (no)", size=20)]
    write("comparison-signs.svg", svg("The six comparison signs with what they mean: = equal to, <> not equal to, > greater than, < less than, >= greater than or equal to, and <= less than or equal to. Beside them, the formula =B2>=50 with B2 holding 72 gives TRUE, and with B2 holding 45 gives FALSE", parts))

    # 2. Not equal to, and text
    parts = [text(320, 36, "Not equal to, and text", size=26, bold=True)]
    parts += [mono(205, 76, 'C2: =B2<>"Art"', size=21, fill=BLUE[1], bold=True)]
    parts += tbl(20, 92, [110, 120, 140], [["Name", "Club", "Not Art?"], ["Zara", "Art", "FALSE"], ["Leo", "Chess", "TRUE"], ["Amir", "Music", "TRUE"], ["Ella", "Art", "FALSE"]],
                 rh=44, size=20, paint={(1, 2): "#fee2e2", (2, 2): "#dcfce7", (3, 2): "#dcfce7", (4, 2): "#fee2e2"})
    parts += [box(412, 100, 208, 116, BLUE, rx=10, sw=2), mono(516, 146, "<>", size=30, bold=True, fill=BLUE[1]), text(516, 188, "not equal to", size=20),
              box(412, 236, 208, 76, GREY_BOX, rx=10, sw=2), text(516, 266, "TRUE when the", size=18), text(516, 292, "values are different", size=18),
              box(20, 346, 600, 120, AMBER, rx=12), text(320, 382, "Put text in quotes. Capitals do not matter:", size=20, bold=True),
              mono(320, 422, '"art" = "Art" = "ART"', size=22), text(320, 452, "so =B2<>\"Art\" is FALSE for all three", size=18)]
    write("not-equal-text.svg", svg("A small table of pupils and their clubs, with =B2<>\"Art\" in column C. Zara's Art gives FALSE, Leo's Chess gives TRUE. A note says that capital letters do not matter, so art in small letters equals Art", parts))

    # 3. IF flow
    parts = [text(320, 36, "How IF decides", size=26, bold=True), mono(320, 74, '=IF(B2>=50,"Pass","Try again")', size=21, bold=True, fill=BLUE[1])]
    parts += [box(230, 92, 180, 50, GREY_BOX, rx=10, sw=2), text(320, 124, "Score in B2", size=20, bold=True),
              arrow("M320 142V166", width=4),
              f'<path d="M320 170L470 232L320 294L170 232Z" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="3"/>',
              text(320, 226, "Is B2 50", size=21, bold=True), text(320, 252, "or more?", size=21, bold=True),
              arrow("M170 232H100V318", color=GREEN[1], width=4), text(120, 220, "TRUE", size=19, bold=True, fill=GREEN[1]),
              arrow("M470 232H540V318", color=RED[1], width=4), text(520, 220, "FALSE", size=19, bold=True, fill=RED[1]),
              box(20, 324, 160, 64, GREEN, rx=10), text(100, 364, "Pass", size=23, bold=True),
              box(440, 324, 180, 64, RED, rx=10), text(530, 364, "Try again", size=23, bold=True),
              text(320, 432, "72 \u2192 Pass", size=21), text(320, 462, "45 \u2192 Try again", size=21)]
    write("if-flow.svg", svg("A flow diagram of =IF(B2>=50,\"Pass\",\"Try again\"). The score in B2 goes into a diamond that asks: is B2 50 or more? The TRUE arrow leads to Pass and the FALSE arrow leads to Try again", parts))

    # 4. The three parts of IF
    parts = [text(320, 36, "The three parts of IF", size=26, bold=True)]
    pieces = [("=IF(", INK), ("B2<5", BLUE[1]), (",", RED[1]), ('"Reorder"', GREEN[1]), (",", RED[1]), ('"OK"', AMBER[1]), (")", INK)]
    cp, pl = code(320, 140, pieces, size=28)
    for k, colr in ((1, BLUE), (3, GREEN), (5, AMBER)):
        x0, w = pl[k]
        parts.append(f'<rect x="{x0 - 1:.1f}" y="106" width="{w + 2:.1f}" height="46" rx="6" fill="{colr[0]}" stroke="{colr[1]}" stroke-width="2"/>')
    for k in (2, 4):   # a red mark over each comma
        x0, w = pl[k]
        parts.append(arrow(f"M{x0 + w / 2:.1f} 72V100", color=RED[1], width=3))
    parts.append(text(320, 66, "commas", size=18, bold=True, fill=RED[1]))
    parts += cp
    labels = [(1, BLUE, ["logical test", "(the comparison)"]), (3, GREEN, ["value if", "true"]), (5, AMBER, ["value if", "false"])]
    lx = [110, 320, 530]
    for (k, colr, words), cx in zip(labels, lx):
        x0, w = pl[k]
        parts.append(arrow(f"M{x0 + w / 2:.1f} 156L{cx} 206", color=colr[1], width=3, head=False))
        parts += [box(cx - 100, 206, 200, 76, colr, rx=10, sw=2), text(cx, 238, words[0], size=19, bold=True), text(cx, 264, words[1], size=19, bold=True)]
    parts += [box(20, 312, 600, 154, ("#f8fafc", "#475569"), rx=12, sw=2),
              text(40, 348, "\u2022 Commas split the three parts.", size=20, anchor="start"),
              text(40, 384, "\u2022 Text answers go in quotes: \"Reorder\".", size=20, anchor="start"),
              text(40, 420, "\u2022 Numbers do not: =IF(B2>=30,0,5)", size=20, anchor="start"),
              text(40, 452, "  shows the number 0 or 5.", size=20, anchor="start")]
    write("if-parts.svg", svg("The formula =IF(B2<5,\"Reorder\",\"OK\") with its three parts labelled: B2<5 is the logical test, \"Reorder\" is the value if true and \"OK\" is the value if false. The two commas between the parts are circled", parts))

    # 5. COUNTIF counts the matches
    res = [["Name", "Result"], ["Ana", "Pass"], ["Ben", "Try again"], ["Cai", "Pass"], ["Dee", "Try again"], ["Eli", "Pass"]]
    parts = [text(320, 36, "COUNTIF counts the matches", size=26, bold=True)]
    parts += tbl(20, 62, [100, 150], res, rh=44, size=20, paint={(1, 1): "#dcfce7", (3, 1): "#dcfce7", (5, 1): "#dcfce7"})
    for r in (1, 3, 5):
        parts.append(text(276, 62 + r * 44 + 30, "\u2714", size=22, fill=GREEN[1], anchor="start"))
    parts += [arrow("M300 196H332", color=XL, width=5),
              box(340, 120, 280, 160, BLUE, rx=12, sw=2), mono(480, 168, "=COUNTIF(C2:C6,", size=19), mono(480, 196, '"Pass")', size=19),
              text(480, 256, "3", size=44, bold=True, fill=BLUE[1]),
              box(20, 352, 600, 114, AMBER, rx=12), text(320, 390, "3 cells say Pass, so COUNTIF shows 3", size=21, bold=True),
              text(320, 426, "COUNTIF counts cells. It does not add them up.", size=19)]
    write("countif-count.svg", svg("A results table with Pass or Try again in column C. The three Pass cells are ticked, and an arrow leads from them to =COUNTIF(C2:C6,\"Pass\"), which shows 3", parts))

    # 6. Criteria
    crits = [('"Pass"', "cells that say Pass"), ('">=50"', "numbers of 50 or more"), ('"<>Art"', "cells that do not say Art"), ("10", "cells equal to 10")]
    parts = [text(320, 36, "Criteria: what to look for", size=26, bold=True)]
    for k, (c_, mean) in enumerate(crits):
        y = 62 + k * 88
        parts += [box(20, y, 190, 68, GREY_BOX, rx=10, sw=2), mono(115, y + 43, c_, size=24, bold=True, fill=BLUE[1]),
                  arrow(f"M214 {y + 34}H250", width=4),
                  box(256, y, 364, 68, ("#ffffff", "#475569"), rx=10, sw=2), text(272, y + 42, "counts " + mean, size=19, anchor="start")]
    parts += [box(20, 420, 600, 50, AMBER, rx=12), text(320, 452, "Signs and words go inside quotes. A plain number does not need them.", size=17, bold=True)]
    write("countif-criteria.svg", svg("Four COUNTIF criteria and what each one counts. \"Pass\" counts cells that say Pass. \">=50\" counts numbers of 50 or more. \"<>Art\" counts cells that do not say Art. The number 10 counts cells equal to 10. The signs and words are inside quotes", parts))

    # 7. SUMIF adds one group
    sales = [["Item", "Type", "Sold"], ["Crisps", "Snacks", 12], ["Juice", "Drinks", 8], ["Apples", "Snacks", 15], ["Water", "Drinks", 10], ["Cookies", "Snacks", 9]]
    snack = {(r, c): "#fef3c7" for r in (1, 3, 5) for c in (0, 1, 2)}
    parts = [text(320, 36, "SUMIF adds one group", size=26, bold=True)]
    parts += tbl(20, 58, [110, 100, 70], sales, rh=42, size=19, nums=(2,), paint=snack)
    parts += [arrow("M306 180H334", color=XL, width=5),
              box(340, 92, 280, 176, AMBER, rx=12, sw=2), mono(480, 134, "=SUMIF(B2:B6,", size=19), mono(480, 162, '"Snacks",C2:C6)', size=19),
              text(480, 208, "12 + 15 + 9", size=21), text(480, 248, "= 36", size=30, bold=True, fill=AMBER[1])]
    chips = [("B2:B6", "the range", "to test"), ('"Snacks"', "the criteria:", "what to look for"), ("C2:C6", "the sum range:", "the numbers to add")]
    for k, (a, b, c_) in enumerate(chips):
        x = 20 + k * 205
        parts += [box(x, 330, 190, 136, (BLUE, GREEN, AMBER)[k], rx=10, sw=2), mono(x + 95, 368, a, size=21, bold=True),
                  text(x + 95, 404, b, size=18), text(x + 95, 432, c_, size=18)]
    write("sumif-total.svg", svg("A sales table with the types Snacks and Drinks in column B and the number sold in column C. The Snacks rows are shaded. Arrows from their numbers, 12, 15 and 9, lead to =SUMIF(B2:B6,\"Snacks\",C2:C6), which shows 36", parts))

    # 8. How many? How much?
    parts = [text(320, 36, "How many? How much?", size=26, bold=True)]
    for k, (colr, name, l1, l2, big, words) in enumerate([(BLUE, "COUNTIF", "=COUNTIF(B2:B6,", '"Snacks")', "3", "snack rows"),
                                                          (AMBER, "SUMIF", "=SUMIF(B2:B6,", '"Snacks",C2:C6)', "36", "snacks sold")]):
        x = 20 + k * 310
        parts += [box(x, 60, 290, 320, colr, rx=12, sw=2), text(x + 145, 100, name, size=25, bold=True),
                  text(x + 145, 136, "how many?" if k == 0 else "how much?", size=20, italic=True),
                  mono(x + 145, 190, l1, size=19), mono(x + 145, 218, l2, size=19),
                  text(x + 145, 300, big, size=52, bold=True, fill=colr[1]), text(x + 145, 348, words, size=20)]
    parts += [text(320, 426, "The same three rows: COUNTIF counts them,", size=20), text(320, 456, "SUMIF adds up their numbers", size=20)]
    write("countif-vs-sumif.svg", svg("The same sales table used twice. =COUNTIF(B2:B6,\"Snacks\") answers how many: 3 rows. =SUMIF(B2:B6,\"Snacks\",C2:C6) answers how much: 36 sold", parts))

    # 9. Highlight Cells Rules
    parts = [text(320, 32, "Highlight Cells Rules", size=26, bold=True), text(320, 64, "Home > Conditional Formatting > Highlight Cells Rules", size=18)]
    parts += [box(20, 82, 200, 150, ("#ffffff", "#475569"), rx=6, sw=2)]
    for k, item in enumerate(["Greater Than\u2026", "Less Than\u2026", "Equal To\u2026"]):
        y = 92 + k * 44
        if k == 1:
            parts.append(f'<rect x="26" y="{y}" width="188" height="40" rx="4" fill="#dbeafe" stroke="{BLUE[1]}" stroke-width="1.5"/>')
        parts.append(text(40, y + 27, item, size=19, anchor="start", bold=k == 1))
    parts += [arrow("M222 156H244", width=4),
              box(250, 82, 370, 172, ("#f8fafc", "#475569"), rx=8, sw=2), text(266, 112, "Less Than", size=20, bold=True, anchor="start"),
              text(266, 142, "Format cells that are LESS THAN:", size=17, anchor="start"),
              f'<rect x="266" y="154" width="90" height="36" fill="#ffffff" stroke="#475569" stroke-width="1.5"/>', text(278, 179, "5", size=19, anchor="start"),
              text(370, 179, "with", size=17, anchor="start"),
              f'<rect x="266" y="198" width="340" height="40" fill="{CF["red"][0]}" stroke="#475569" stroke-width="1.5"/>',
              text(276, 225, "Light Red Fill with Dark Red Text", size=17, anchor="start", fill=CF["red"][1])]
    stock = [("Pens", 24), ("Rulers", 3), ("Glue", 0), ("Tape", 8), ("Paper", 4), ("Folders", 12)]
    for k, (item, n_) in enumerate(stock):
        x = 20 + k * 100
        low = n_ < 5
        parts += [f'<rect x="{x}" y="296" width="100" height="40" fill="#f3f4f6" stroke="{GRIDL}" stroke-width="1.5"/>', text(x + 50, 323, item, size=18, bold=True),
                  f'<rect x="{x}" y="336" width="100" height="48" fill="{CF["red"][0] if low else "#ffffff"}" stroke="{GRIDL}" stroke-width="1.5"/>',
                  text(x + 50, 368, str(n_), size=22, bold=low, fill=CF["red"][1] if low else INK)]
    parts += [text(320, 280, "Stock", size=19, bold=True),
              box(20, 404, 600, 62, AMBER, rx=12), text(320, 442, "3, 0 and 4 are less than 5, so they turn light red", size=19, bold=True)]
    write("highlight-cells-rules.svg", svg("The Home tab with the Conditional Formatting menu open at Highlight Cells Rules, which lists Greater Than, Less Than and Equal To. Beside it, the Less Than box says Format cells that are LESS THAN 5 with Light Red Fill with Dark Red Text. Under it, a stock column where 3, 0 and 4 are coloured light red", parts))

    # 10. Equal To, and Clear Rules
    parts = [text(320, 36, "Equal To, and Clear Rules", size=26, bold=True)]
    parts += tbl(20, 58, [170], [["Result"], ["Pass"], ["Try again"], ["Pass"], ["Try again"], ["Pass"]], rh=42, size=20,
                 paint={(1, 0): "green", (2, 0): "yellow", (3, 0): "green", (4, 0): "yellow", (5, 0): "green"})
    parts += [text(226, 96, "Equal To \"Pass\": green", size=18, anchor="start", fill=CF["green"][1], bold=True),
              text(226, 124, "Equal To \"Try again\": yellow", size=18, anchor="start", fill=CF["yellow"][1], bold=True),
              box(226, 146, 394, 138, ("#ffffff", "#475569"), rx=6, sw=2), text(242, 176, "Clear Rules \u25b8", size=19, bold=True, anchor="start"),
              f'<rect x="234" y="190" width="378" height="40" rx="4" fill="#dbeafe" stroke="{BLUE[1]}" stroke-width="1.5"/>',
              text(244, 217, "Clear Rules from Selected Cells", size=18, anchor="start"), text(244, 262, "Clear Rules from Entire Sheet", size=18, anchor="start"),
              box(20, 324, 600, 142, RED, rx=12, sw=2), text(320, 354, "Select only the data, not the heading", size=20, bold=True)]
    for k, (v, hot) in enumerate([("Score", True), ("72", True), ("45", False), ("91", True)]):
        x = 60 + k * 130
        parts += [f'<rect x="{x}" y="370" width="130" height="44" fill="{CF["red"][0] if hot else "#ffffff"}" stroke="{GRIDL}" stroke-width="1.5"/>',
                  text(x + 65, 400, v, size=20, bold=k == 0, fill=CF["red"][1] if hot else INK)]
    parts += [text(320, 446, "Text counts as greater than any number", size=19)]
    write("equal-to-and-clear.svg", svg("A results column with an Equal To rule: Pass cells green and Try again cells yellow. Beside it, the Clear Rules menu with Clear Rules from Selected Cells and Clear Rules from Entire Sheet. A warning note shows a heading turned red by a Greater Than rule, because text counts as greater than any number", parts))

    # 11. The stock checker project
    shop = [["Item", "Type", "Stock", "Status"], ["Pens", "Stationery", 24, "OK"], ["Rulers", "Stationery", 3, "Reorder"], ["Glue sticks", "Stationery", 0, "Reorder"],
            ["Crisps", "Snacks", 4, "Reorder"], ["Apples", "Snacks", 15, "OK"], ["Juice", "Snacks", 8, "OK"]]
    parts = [text(320, 32, "Stock checker", size=26, bold=True)]
    parts += tbl(20, 48, [150, 140, 90, 130], shop, rh=40, size=19, nums=(2,), paint={(2, 2): "red", (3, 2): "red", (4, 2): "red"})
    parts += tbl(20, 344, [290, 90], [["To reorder", 3], ["Snacks in stock", 27]], rh=40, size=19, nums=(1,), head=False)
    for k, (lab, colr) in enumerate([("D: IF", BLUE), ("C9: COUNTIF", GREEN), ("C10: SUMIF", AMBER), ("C2:C7: Less Than 5", RED)]):
        parts += [box(420, 344 + k * 30, 200, 26, colr, rx=6, sw=1.5), text(520, 363 + k * 30, lab, size=17, bold=True)]
    write("stock-checker.svg", svg("The finished stock checker: a table of six items with their type, stock and status. Rulers, Glue sticks and Crisps show Reorder, and their stock numbers 3, 0 and 4 are coloured light red. Under the table, To reorder shows 3 and Snacks in stock shows 27", parts))


def section_9():
    """Section 9 Final Project: Monthly Budget (21 Dec 2026). Run on its own: python3 -c "import make_excel_diagrams as m; m.section_9()" in scripts/.
    The numbers are made up, as in the lessons (scripts/make_excel_section9.py)."""
    from make_html_diagrams import MONO
    INC, SPD = ("#dcfce7", "#15803d"), ("#fef3c7", "#b45309")

    def cell(x, y, w, h, s, fill="#ffffff", size=19, bold=False, align="left", color=INK, stroke=GRIDL, sw=1.5, mono=False):
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>']
        if s != "":
            tx = x + 8 if align == "left" else x + w - 8 if align == "right" else x + w / 2
            out.append(text(tx, y + h / 2 + size * 0.35, s, size=size, anchor={"left": "start", "right": "end"}.get(align, "middle"), bold=bold, fill=color, mono=mono))
        return out

    BUD = [("Item", "Amount", "% of income"), ("Allowance", "$60.00", ""), ("Job", "$90.00", ""), ("Total income", "$150.00", ""),
           ("Food", "$45.00", "30%"), ("Phone", "$15.00", "10%"), ("Fun", "$30.00", "20%"), ("Total spending", "$90.00", ""),
           ("Left over", "$60.00", ""), ("Check", "On budget", "")]

    def budget(x, y, rh=34, size=18, widths=(150, 100, 110), rows=BUD, tint=True, heads=True, bolds=(3, 7, 8), fills=None):
        out = []
        for r, line in enumerate(rows):
            cx = x
            for c, v in enumerate(line):
                fill = "#ffffff"
                if r == 0 and heads:
                    fill = "#C6EFCE"
                elif tint and r in (1, 2):
                    fill = INC[0]
                elif tint and r in (4, 5, 6):
                    fill = SPD[0]
                if fills and (r, c) in fills:
                    fill = fills[(r, c)]
                out += cell(cx, y + r * rh, widths[c], rh, v, fill=fill, size=size, bold=(r == 0 and heads) or r in bolds, align="right" if c else "left")
                cx += widths[c]
        return out

    # Course page picture
    parts = [text(240, 34, "Monthly Budget", size=26, bold=True)]
    parts += budget(20, 52, rh=30, size=17, widths=(130, 90, 0), rows=[("Total income", "$150.00"), ("Total spending", "$90.00"), ("Left over", "$60.00")], tint=False, heads=False, bolds=(0, 1, 2))
    parts += [box(20, 152, 220, 44, GREEN, rx=8, sw=2), text(130, 182, "On budget", size=22, bold=True, fill=GREEN[1])]
    parts += mchart(256, 52, 210, 200, "pie", ["Food", "Phone", "Fun"], [("Amount", [45, 15, 30])], size=17, labels=True, legend=True, title="Where my money goes")
    parts += [box(20, 232, 220, 70, AMBER, rx=8, sw=2), text(130, 262, "=B4-B8", size=24, mono=True, bold=True),
              text(130, 290, "income minus spending", size=17)]
    write("section-9-monthly-budget.svg", svg("A small monthly budget with Total income $150.00, Total spending $90.00 and Left over $60.00, beside a pie chart of the spending and a green On budget message", parts, h=340, w=480))

    # 1. Paper sketch
    parts = [text(320, 36, "A sketch on paper", size=26, bold=True)]
    parts += budget(40, 56, rh=36, size=19, widths=(210, 160, 170))
    parts += [box(40, 432, 270, 34, INC, rx=6, sw=1.5), text(175, 456, "Income: money in", size=18, bold=True, fill=INC[1]),
              box(330, 432, 270, 34, SPD, rx=6, sw=1.5), text(465, 456, "Spending: money out", size=18, bold=True, fill=SPD[1])]
    write("budget-sketch.svg", svg("A paper sketch of a monthly budget table with three columns: Item, Amount and % of income. The rows are Allowance, Job, Total income, Food, Phone, Fun, Total spending, Left over and Check. Income rows are marked in green and spending rows in orange", parts))

    # 2. Inputs, calculations, outputs
    parts = [text(320, 36, "Inputs, calculations, outputs", size=26, bold=True)]
    cols3 = [(20, BLUE, "Inputs", "you type them", ["Allowance 60", "Job 90", "Food 45", "Phone 15", "Fun 30"], False),
             (230, AMBER, "Calculations", "formulas work out", ["=SUM(B2:B3)", "=SUM(B5:B7)", "=B4-B8", "=B5/$B$4"], True),
             (440, GREEN, "Outputs", "you read them", ["Left over $60", "On budget", "30%, 10%, 20%"], False)]
    for x, colr, head, sub, items, mono_ in cols3:
        parts += [box(x, 64, 180, 330, colr, rx=12), text(x + 90, 100, head, size=24, bold=True, fill=colr[1]), text(x + 90, 128, sub, size=17)]
        for k, it in enumerate(items):
            parts += [box(x + 10, 150 + k * 46, 160, 38, ("#ffffff", colr[1]), rx=6, sw=1.5), text(x + 90, 176 + k * 46, it, size=17 if mono_ else 18, mono=mono_, bold=False)]
    parts += [arrow("M202 230H228"), arrow("M412 230H438"),
              box(20, 414, 600, 52, AMBER, rx=12), text(320, 446, "Change one input and every output updates", size=21, bold=True)]
    write("budget-plan.svg", svg("A plan in three boxes joined by arrows. Inputs: allowance 60, job 90, food 45, phone 15 and fun 30. Calculations: total income =SUM(B2:B3), total spending =SUM(B5:B7) and left over =B4-B8. Outputs: left over $60 and the warning On budget", parts))

    # 3. The formulas
    parts = [text(320, 36, "The budget formulas", size=26, bold=True)]
    parts += budget(20, 56, rh=34, size=16, widths=(140, 84, 0), rows=[(a, b) for a, b, _ in BUD[:9]], tint=True, heads=True, bolds=(3, 7, 8))
    for r, (formula, ans, colr) in {3: ("=SUM(B2:B3)", "150", INC), 7: ("=SUM(B5:B7)", "90", SPD), 8: ("=B4-B8", "60", AMBER)}.items():
        y = 56 + r * 34
        parts += [arrow(f"M250 {y + 17}H300", width=3), box(304, y + 1, 316, 32, colr, rx=8, sw=2), text(314, y + 24, formula, size=20, anchor="start", mono=True, bold=True), text(610, y + 24, "= " + ans, size=20, anchor="end", bold=True)]
    parts += [box(304, 380, 316, 56, BLUE, rx=8, sw=2), text(462, 405, "SUM adds the cells you give it.", size=18), text(462, 427, "Totals are not typed.", size=18)]
    write("budget-formulas.svg", svg("The monthly budget with its formulas shown beside each answer: B4 =SUM(B2:B3) gives 150, B8 =SUM(B5:B7) gives 90 and B9 =B4-B8 gives 60. The income cells and the spending cells are outlined in different colours", parts))

    # 4. Left over
    def bars(x, spend, label, good):
        out = [box(x, 60, 290, 340, GREEN if good else RED, rx=12), text(x + 145, 96, label, size=23, bold=True, fill=(GREEN if good else RED)[1])]
        unit = 1.4
        out += [text(x + 20, 150, "Income", size=18, anchor="start", bold=True), f'<rect x="{x + 20}" y="160" width="{150 * unit:.0f}" height="34" fill="#15803d"/>', text(x + 24, 184, "150", size=18, anchor="start", fill="#ffffff", bold=True),
                text(x + 20, 236, "Spending", size=18, anchor="start", bold=True), f'<rect x="{x + 20}" y="246" width="{spend * unit:.0f}" height="34" fill="#b45309"/>', text(x + 24, 270, str(spend), size=18, anchor="start", fill="#ffffff", bold=True)]
        left = 150 - spend
        out += [mono(x + 145, 332, "=B4-B8", size=22), text(x + 145, 372, f"Left over: {'-' if left < 0 else ''}${abs(left)}", size=24, bold=True, fill=(GREEN if good else RED)[1])]
        return out

    def mono(x, y, s, size=20, anchor="middle", fill=INK, bold=False):
        return text(x, y, s, size=size, anchor=anchor, fill=fill, bold=bold, mono=True)

    parts = [text(320, 36, "What is left over?", size=26, bold=True)] + bars(20, 90, "Fun is 30", True) + bars(330, 160, "Fun is 100", False)
    parts += [text(320, 436, "A minus sign: you spend more than you get", size=21, bold=True, fill=RED[1])]
    write("budget-left-over.svg", svg("A balance with Income $150 on one side and Spending $90 on the other. The difference, 60, is labelled Left over, with the formula =B4-B8. A second picture shows Fun at 100: spending of 160 is more than income, and Left over is -10", parts))

    # 5. Locked total
    def fillcol(x, head, rows, colr, verdict):
        out = [box(x, 60, 290, 340, colr, rx=12), text(x + 145, 96, head, size=23, bold=True, fill=colr[1])]
        for k, (cellname, f, ans) in enumerate(rows):
            y = 126 + k * 74
            out += [box(x + 12, y, 266, 62, ("#ffffff", colr[1]), rx=8, sw=1.5), text(x + 24, y + 24, cellname, size=17, anchor="start", bold=True), mono(x + 24, y + 51, f, size=21, anchor="start", bold=True),
                    text(x + 268, y + 51, ans, size=19, anchor="end", bold=True, fill=colr[1])]
        out += [text(x + 145, 372, verdict, size=19, bold=True)]
        return out

    parts = [text(320, 36, "Lock the total with $", size=26, bold=True)]
    parts += fillcol(20, "Without $", [("C5", "=B5/B4", "0.3"), ("C6", "=B6/B5", "0.33"), ("C7", "=B7/B6", "2")], RED, "B4 slips down: wrong")
    parts += fillcol(330, "With $B$4", [("C5", "=B5/$B$4", "0.3"), ("C6", "=B6/$B$4", "0.1"), ("C7", "=B7/$B$4", "0.2")], GREEN, "$B$4 stays put: right")
    parts += [box(20, 420, 600, 48, AMBER, rx=12), text(320, 451, "$ locks a reference when you fill down", size=21, bold=True)]
    write("budget-lock.svg", svg("Two ways to fill down the percentage column. Wrong: =B5/B4 in C5 becomes =B6/B5 in C6, which divides by the wrong cell. Right: =B5/$B$4 in C5 stays =B6/$B$4 in C6, because $B$4 is locked, and shows 0.1", parts))

    # 6. Formats before and after
    plain = [("Item", "Amount", "% of income"), ("Allowance", "60", ""), ("Job", "90", ""), ("Total income", "150", ""), ("Food", "45", "0.3"), ("Phone", "15", "0.1"), ("Fun", "30", "0.2")]
    nice_ = [("Item", "Amount", "% of income"), ("Allowance", "$60.00", ""), ("Job", "$90.00", ""), ("Total income", "$150.00", ""), ("Food", "$45.00", "30%"), ("Phone", "$15.00", "10%"), ("Fun", "$30.00", "20%")]
    parts = [text(160, 36, "Before", size=24, bold=True), text(480, 36, "After", size=24, bold=True)]
    parts += budget(4, 56, rh=36, size=16, widths=(116, 76, 108), rows=plain, tint=False, heads=False, bolds=(), fills=None)
    parts += budget(334, 56, rh=36, size=16, widths=(116, 76, 108), rows=nice_, tint=False, heads=True, bolds=(3,))
    parts += [arrow("M310 150H330", width=4), box(20, 340, 296, 100, RED, rx=10, sw=2), text(168, 372, "Plain numbers:", size=19, bold=True), text(168, 400, "hard to read", size=19), text(168, 426, "at a glance", size=19),
              box(330, 340, 296, 100, GREEN, rx=10, sw=2), text(478, 372, "Currency, Percentage,", size=19, bold=True), text(478, 400, "bold headings and totals:", size=19), text(478, 426, "clear at a glance", size=19)]
    write("budget-formats.svg", svg("The budget before and after formatting. Before: plain numbers such as 60, 0.3 and 0.1. After: a bold green heading row, bold totals, money as $60.00 and $150.00, and the shares as 30%, 10% and 20%", parts))

    # 7. IF warning
    def warn(x, fun, good):
        spend = 45 + 15 + fun
        out = [box(x, 60, 290, 360, GREEN if good else RED, rx=12), text(x + 145, 96, f"Fun is {fun}", size=23, bold=True, fill=(GREEN if good else RED)[1]),
               text(x + 20, 140, f"Total income B4: 150", size=18, anchor="start"), text(x + 20, 170, f"Total spending B8: {spend}", size=18, anchor="start"),
               box(x + 12, 196, 266, 52, ("#ffffff", (GREEN if good else RED)[1]), rx=8, sw=1.5), mono(x + 145, 228, "=IF(B8>B4,...)", size=21, bold=True),
               text(x + 145, 280, f"{spend} > 150 is {'FALSE' if good else 'TRUE'}", size=21, bold=True)]
        out += [box(x + 40, 304, 210, 50, ("#ffffff", (GREEN if good else RED)[1]), rx=8, sw=3), text(x + 145, 338, "On budget" if good else "Over budget", size=26, bold=True, fill=(GREEN if good else RED)[1])]
        left = 150 - spend
        out += [text(x + 145, 392, f"Left over {'-' if left < 0 else ''}${abs(left)}.00", size=21, bold=True, fill="#9C0006" if left < 0 else INK)]
        return out

    parts = [text(320, 36, "The IF warning", size=26, bold=True)] + warn(20, 30, True) + warn(330, 100, False)
    parts += [text(320, 452, '=IF(B8>B4,"Over budget","On budget")', size=21, mono=True, bold=True)]
    write("budget-over-budget.svg", svg("The IF warning in B10. With Fun at 30, spending of 90 is not more than income of 150, so B10 shows On budget. With Fun at 100, spending of 160 is more than 150, so B10 shows Over budget and Left over is -$10.00", parts))

    # 8. Pie chart
    parts = [text(320, 36, "Where my money goes", size=26, bold=True)]
    parts += mchart(20, 56, 360, 360, "pie", ["Food", "Phone", "Fun"], [("Amount", [45, 15, 30])], size=19, labels=True, legend=True)
    parts += budget(396, 70, rh=34, size=16, widths=(86, 74, 0), rows=[("Food", "$45"), ("Phone", "$15"), ("Fun", "$30")], tint=False, heads=False, bolds=(), fills={(0, 0): SPD[0], (1, 0): SPD[0], (2, 0): SPD[0]})
    parts += [f'<rect x="388" y="64" width="180" height="112" rx="6" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>', text(476, 196, "A5:B7", size=21, mono=True, bold=True, fill=GREEN[1])]
    parts += cell(396, 220, 116, 34, "Total spending", fill=RED[0], size=14, stroke=RED[1], sw=2) + cell(512, 220, 56, 34, "$90", fill=RED[0], size=16, align="right", stroke=RED[1], sw=2)
    parts += [box(388, 272, 232, 100, RED, rx=10, sw=2), text(504, 304, "Not in the pie:", size=19, bold=True), text(504, 332, "the total would be", size=18), text(504, 356, "as big as all the rest", size=18),
              box(20, 428, 600, 40, AMBER, rx=10), text(320, 456, "Chart the items, not the totals", size=21, bold=True)]
    write("budget-pie.svg", svg("A pie chart titled Where my money goes, made from A5:B7. Food is half of the pie at 45, Fun a third at 30 and Phone a sixth at 15. A note says to leave out the Total spending row, because the total would be as big as all the other slices together", parts))

    # 9. File types
    parts = [text(160, 36, ".xlsx", size=26, bold=True), text(480, 36, "CSV", size=26, bold=True)]
    parts += [box(20, 56, 290, 330, GREEN, rx=12)]
    parts += budget(34, 72, rh=28, size=14, widths=(100, 70, 104), rows=[BUD[0], BUD[1], BUD[3], BUD[4], BUD[8]], tint=False, heads=True, bolds=(2, 4))
    parts += mchart(60, 226, 200, 150, "pie", ["Food", "Phone", "Fun"], [("Amount", [45, 15, 30])], size=14, labels=False, legend=False)
    parts += [box(330, 56, 290, 330, GREY_BOX, rx=12)]
    csv = ["Item,Amount,% of income", "Allowance,60,", "Job,90,", "Total income,150,", "Food,45,0.3", "Phone,15,0.1", "Fun,30,0.2"]
    for k, line in enumerate(csv):
        parts += [mono(344, 100 + k * 36, line, size=17, anchor="start")]
    parts += [box(20, 400, 290, 70, GREEN, rx=10, sw=2), text(165, 428, "Keeps formulas, formats", size=19, bold=True), text(165, 454, "and charts", size=19, bold=True),
              box(330, 400, 290, 70, RED, rx=10, sw=2), text(475, 428, "Keeps only the values of", size=19, bold=True), text(475, 454, "one sheet. No formats", size=19, bold=True)]
    write("file-types.svg", svg("The same budget saved two ways. As .xlsx it keeps the bold headings, the money formats, the formulas and the pie chart. As CSV it is plain text with one line per row: Item,Amount,% of income then Allowance,60 then Job,90, and the formulas, formats and chart are gone", parts))

    # 10. Page Layout tab
    def btn(x, y, w, h, label, size=16, on=False):
        return [box(x, y, w, h, (AMBER if on else ("#ffffff", GRIDL)), rx=6, sw=2 if on else 1.5), text(x + w / 2, y + h / 2 + size * 0.35, label, size=size, bold=on)]

    parts = [box(10, 20, 620, 44, ("#f3f4f6", GRIDL), rx=6, sw=1.5)]
    for k, (nm, on) in enumerate([("File", False), ("Home", False), ("Insert", False), ("Page Layout", True), ("Formulas", False), ("Data", False)]):
        parts += [box(18 + [0, 56, 130, 210, 340, 430][k], 26, [46, 66, 70, 120, 84, 60][k], 36, AMBER if on else ("#f3f4f6", "#f3f4f6"), rx=6, sw=2 if on else 0), text(18 + [0, 56, 130, 210, 340, 430][k] + [46, 66, 70, 120, 84, 60][k] / 2, 51, nm, size=17, bold=on)]
    parts += [box(10, 76, 620, 128, ("#ffffff", GRIDL), rx=6, sw=1.5)]
    for k, nm in enumerate(["Margins", "Orientation", "Size", "Print Area", "Print Titles"]):
        parts += btn(18 + k * 92, 90, 88, 60, nm, size=15, on=nm in ("Orientation", "Print Area"))
    parts += [text(240, 196, "Page Setup", size=17, bold=True, fill=LINE)]
    parts += [f'<path d="M484 84V196" stroke="{GRIDL}" stroke-width="2"/>']
    for k, nm in enumerate(["Width", "Height", "Scale"]):
        parts += [text(492, 106 + k * 30, nm + ":", size=15, anchor="start"), box(550, 88 + k * 30, 74, 26, ("#ffffff", GRIDL), rx=4, sw=1.5), text(587, 107 + k * 30, ["1 page", "Automatic", "100%"][k], size=14)]
    parts += [text(556, 196, "Scale to Fit", size=17, bold=True, fill=LINE)]
    # portrait and landscape pages
    parts += [box(60, 236, 100, 140, ("#ffffff", LINE), rx=4, sw=3), text(110, 316, "A4", size=24, bold=True), text(110, 404, "Portrait: tall", size=19, bold=True),
              box(220, 266, 140, 100, ("#ffffff", LINE), rx=4, sw=3), text(290, 326, "A4", size=24, bold=True), text(290, 404, "Landscape: wide", size=19, bold=True),
              box(400, 236, 220, 140, AMBER, rx=10, sw=2), text(510, 270, "Too wide?", size=20, bold=True), text(510, 300, "Try Landscape,", size=18), text(510, 326, "or Width: 1 page", size=18), text(510, 352, "in Scale to Fit", size=18),
              box(20, 424, 600, 44, BLUE, rx=10, sw=2), text(320, 454, "Print Area > Set Print Area prints only the cells you select", size=19, bold=True)]
    write("page-layout-tab.svg", svg("The Page Layout tab of the ribbon with two groups. Page Setup has Margins, Orientation, Size, Print Area and Print Titles. Scale to Fit has Width, Height and Scale. Orientation shows a tall portrait page and a wide landscape page", parts))

    # 11. Print preview
    parts = [box(10, 14, 250, 452, ("#f3f4f6", GRIDL), rx=8, sw=2), box(30, 30, 210, 48, GREEN, rx=8, sw=2), text(135, 62, "Print", size=24, bold=True, fill=GREEN[1])]
    for k, (a, b) in enumerate([("Printer", "Your printer"), ("Settings", "Print Active Sheets"), ("Orientation", "Landscape Orientation"), ("Scaling", "Fit Sheet on One Page")]):
        parts += [text(30, 112 + k * 80, a, size=17, anchor="start", bold=True), box(30, 120 + k * 80, 210, 38, ("#ffffff", GRIDL), rx=6, sw=1.5), text(135, 145 + k * 80, b, size=15 if len(b) > 18 else 17)]
    parts += [box(280, 14, 350, 452, ("#9ca3af", "#6b7280"), rx=8, sw=2), box(300, 34, 310, 400, ("#ffffff", "#6b7280"), rx=2, sw=2)]
    parts += budget(308, 46, rh=26, size=14, widths=(112, 80, 108), rows=BUD[:9], tint=False, heads=False, bolds=(0, 3, 7, 8))
    parts += mchart(340, 290, 240, 136, "pie", ["Food", "Phone", "Fun"], [("Amount", [45, 15, 30])], size=14, labels=False, legend=False)
    parts += [text(455, 456, "1 of 1", size=17, fill="#ffffff", bold=True), text(135, 456, "Ctrl + P", size=20, mono=True, bold=True)]
    write("print-preview.svg", svg("The print preview in Excel: a page showing the budget table with the pie chart under it, a note that this is page 1 of 1, and on the left the Print heading with the Orientation list and the scaling list, which says Fit Sheet on One Page", parts))

    # 12. Finished budget
    parts = [text(320, 34, "Sam's monthly budget", size=26, bold=True)]
    parts += budget(14, 52, rh=34, size=16, widths=(124, 84, 106), rows=BUD, tint=False, heads=True, bolds=(3, 7, 8))
    parts += mchart(334, 52, 290, 270, "pie", ["Food", "Phone", "Fun"], [("Amount", [45, 15, 30])], size=17, labels=True, legend=True, title="Where my money goes")
    parts += [box(334, 340, 290, 52, GREEN, rx=10, sw=2), text(479, 374, "On budget", size=26, bold=True, fill=GREEN[1]),
              box(14, 408, 610, 62, AMBER, rx=12), text(319, 434, "SUM, a $ reference, formats, IF and a pie chart", size=21, bold=True), text(319, 458, "all in one sheet", size=18)]
    write("budget-finished.svg", svg("The finished monthly budget: a green bold heading row, money in Currency, the shares 30%, 10% and 20%, Total income $150.00, Total spending $90.00, Left over $60.00 and On budget. Beside it, the pie chart Where my money goes", parts))


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
    section_7()
    section_8()
    section_9()
