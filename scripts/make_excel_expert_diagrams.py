"""Draws the SVG diagrams for Excel Expert into images/excel-expert/.

Run:  python3 scripts/make_excel_expert_diagrams.py
Same look as the other Excel courses: white background, Arial text, 640 x 480 (section pictures 480 x 340), text 17px or larger.
Pictures of Excel are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, GREEN, AMBER, RED, svg, text, box, arrow  # noqa: E402
from make_excel_diagrams import GREY_BOX, WHITE_BOX  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "excel-expert"
OUT.mkdir(parents=True, exist_ok=True)
HEAD, BAND, EDGE = "#1f5f8b", "#d5e6f2", "#9db8cb"


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def tbl(x, y, ws, rows, h=34, size=19, total=False, hot=(), arrows=True, plain=False, new=None, bare=False):
    """An Excel table with its top-left corner at x, y. rows[0] is the headings; numbers go on the right. hot: (row, col) cells to colour amber.
    plain: an ordinary list with no table look. bare: the first row is data, not headings. new: the number of a row to outline."""
    out = []
    for r, row in enumerate(rows):
        cx = x
        last = total and r == len(rows) - 1
        for c, v in enumerate(row):
            fill = "#ffffff" if plain or last else HEAD if r == 0 else BAND if r % 2 else "#ffffff"
            if (r, c) in hot:
                fill = "#fde68a"
            ink = "#ffffff" if r == 0 and not plain and (r, c) not in hot else INK
            out.append(f'<rect x="{cx}" y="{y + r * h}" width="{ws[c]}" height="{h}" fill="{fill}" stroke="{EDGE}" stroke-width="1.5"/>')
            num = str(v).lstrip("-").replace(".", "").replace(",", "").isdigit()
            mark = arrows and r == 0 and not plain
            out.append(text(cx + (ws[c] - 9 if num else 9), y + r * h + h / 2 + size * 0.35, str(v), size=size, bold=r == 0 and not bare or last, anchor="end" if num else "start", fill=ink))
            if mark:
                ax = cx + ws[c] - 24
                out.append(f'<rect x="{ax}" y="{y + h / 2 - 9}" width="18" height="18" rx="2" fill="#ffffff"/><path d="M{ax + 4} {y + h / 2 - 3}h10l-5 6z" fill="{INK}"/>')
            cx += ws[c]
        if last:
            out.append(f'<path d="M{x} {y + r * h}H{x + sum(ws)}M{x} {y + r * h + 4}H{x + sum(ws)}" stroke="{INK}" stroke-width="1.5"/>')
    if new is not None:
        out.append(f'<rect x="{x - 3}" y="{y + new * h - 1}" width="{sum(ws) + 6}" height="{h + 2}" fill="none" stroke="#b45309" stroke-width="4" rx="3"/>')
    return out


def section_1():
    # Course page picture
    alt = "A blue and white Excel Table called Orders with a new row being added at the bottom. Under it is the formula =SUM(Orders[Total])"
    parts = [text(240, 36, "A table that grows", size=26, bold=True),
             *tbl(70, 56, [150, 100, 90], [["Item", "Sold", "Total"], ["Mug", 4, 48], ["Bowl", 2, 30], ["Vase", 1, 30], ["Jug", 3, 54]], h=36, size=20, arrows=False, new=4),
             text(420, 226, "new", size=20, bold=True, anchor="start", fill="#b45309"),
             box(40, 262, 400, 56, BLUE, rx=10, sw=2), text(240, 299, "=SUM(Orders[Total])", size=27, bold=True, mono=True)]
    write("section-1-tables-and-fast-data-entry.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. Parts of a table
    alt = "An Excel Table with its parts named: the blue heading row with filter buttons, banded rows with light and dark shading, and the name Orders in the Table Name box"
    rows = [["Item", "Sold", "Price"], ["Mug", 4, 12], ["Bowl", 2, 15], ["Vase", 1, 30], ["Plate", 6, 10], ["Teapot", 1, 45]]
    parts = [text(320, 38, "The parts of an Excel table", size=26, bold=True),
             text(30, 93, "Table Name:", size=20, anchor="start"), box(150, 66, 140, 40, WHITE_BOX, rx=3, sw=2), text(164, 93, "Orders", size=21, bold=True, anchor="start"),
             *tbl(30, 130, [130, 140, 110], rows, h=46, size=21),
             box(446, 66, 170, 40, AMBER, rx=8, sw=2), text(531, 93, "table name", size=20, bold=True), arrow("M444 86H298"),
             box(446, 132, 170, 42, AMBER, rx=8, sw=2), text(531, 160, "filter arrows", size=20, bold=True), arrow("M444 153H416"),
             box(446, 238, 170, 68, AMBER, rx=8, sw=2), text(531, 267, "banded rows:", size=20, bold=True), text(531, 292, "light, dark", size=20), arrow("M444 262L416 246"), arrow("M444 284L416 292"),
             box(30, 424, 586, 42, GREEN, rx=10, sw=2), text(323, 452, "Excel knows that these cells belong together", size=21, bold=True)]
    write("parts-of-an-excel-table.svg", svg(alt, parts))

    # L1, 2. The table grows
    alt = "Before and after. Jug is typed in the row under a table. Then the table includes the new row, with the same colours and the formula already filled in"
    base = [["Item", "Sold", "Price", "Total"], ["Mug", 4, 12, 48], ["Bowl", 2, 15, 30]]
    ws = [76, 56, 68, 66]
    parts = [text(320, 38, "Type under the table, and it grows", size=26, bold=True),
             box(20, 60, 290, 40, GREY_BOX, rx=8, sw=2), text(165, 87, "1. You type Jug", size=21, bold=True),
             *tbl(32, 116, ws, base, h=44, size=19, arrows=False), f'<rect x="32" y="248" width="76" height="44" fill="#ffffff" stroke="#b45309" stroke-width="4"/>', text(41, 277, "Jug", size=19, anchor="start"),
             box(330, 60, 290, 40, GREEN, rx=8, sw=2), text(475, 87, "2. The row joins in", size=21, bold=True),
             *tbl(342, 116, ws, [*base, ["Jug", 3, 18, 54]], h=44, size=19, arrows=False, hot=[(3, 3)], new=3),
             arrow("M575 366V300"), box(330, 370, 290, 84, AMBER, rx=10, sw=2), text(475, 402, "The formula fills itself in:", size=20, bold=True), text(475, 434, "3 × 18 = 54", size=22, bold=True),
             box(20, 370, 290, 84, BLUE, rx=10, sw=2), text(165, 402, "Colours, formulas and", size=20), text(165, 430, "filters include the new row", size=20)]
    write("the-table-grows.svg", svg(alt, parts))

    # L1, 3. Total Row and a filter
    alt = "The same table twice. With every row on show, the Total Row says 273. With a filter that shows only Shop, the Total Row says 129"
    ws = [100, 100, 80]
    parts = [text(320, 38, "The Total Row follows the filter", size=26, bold=True),
             text(160, 78, "Every row shows", size=21, bold=True), text(480, 78, "Only Shop shows", size=21, bold=True),
             *tbl(20, 94, ws, [["Item", "Where", "Paid"], ["Mug", "Shop", 48], ["Bowl", "Online", 30], ["Vase", "Shop", 36], ["Plate", "Online", 60], ["Teapot", "Shop", 45], ["Jug", "Online", 54], ["Total", "", 273]], h=38, size=20, total=True, arrows=False, hot=[(7, 2)]),
             *tbl(340, 94, ws, [["Item", "Where", "Paid"], ["Mug", "Shop", 48], ["Vase", "Shop", 36], ["Teapot", "Shop", 45], ["Total", "", 129]], h=38, size=20, total=True, arrows=False, hot=[(4, 2)]),
             text(480, 318, "The hidden rows", size=20), text(480, 344, "are left out", size=20),
             box(20, 416, 600, 48, BLUE, rx=10, sw=2), text(320, 447, "=SUBTOTAL(109,[Paid])", size=24, bold=True, mono=True)]
    write("total-row-and-filter.svg", svg(alt, parts))

    # L1, 4. Table or range
    alt = "A list of differences. A table has a name, grows by itself and fills its formulas. A range keeps the colours but does none of these"
    parts = [text(320, 38, "Convert to Range: what changes?", size=26, bold=True),
             box(250, 62, 176, 48, BLUE, rx=8, sw=2), text(338, 93, "Table", size=23, bold=True), box(440, 62, 176, 48, GREY_BOX, rx=8, sw=2), text(528, 93, "Range", size=23, bold=True)]
    for k, (what, a, b) in enumerate((("Has a name", 1, 0), ("Grows by itself", 1, 0), ("Fills formulas", 1, 0), ("Filter arrows", 1, 0), ("Keeps the colours", 1, 1), ("Keeps your data", 1, 1))):
        y = 122 + k * 56
        parts += [text(24, y + 32, what, size=21, bold=True, anchor="start")]
        for x, ok in ((250, a), (440, b)):
            parts += [box(x, y, 176, 46, GREEN if ok else RED, rx=6, sw=2), text(x + 88, y + 31, "✓ yes" if ok else "✗ no", size=22, bold=True)]
    write("table-or-range.svg", svg(alt, parts))

    # L2, 1. Parts of a structured reference
    alt = "The formula =SUM(Orders[Total]) in parts: Orders is the table name and Total in square brackets is the column. An arrow goes to the Total column of the table"
    parts = [text(320, 38, "Read it like a sentence", size=26, bold=True),
             text(118, 104, "=SUM(", size=34, bold=True, mono=True), box(176, 64, 160, 60, BLUE, rx=8, sw=3), text(256, 105, "Orders", size=33, bold=True, mono=True),
             box(346, 64, 170, 60, AMBER, rx=8, sw=3), text(431, 105, "[Total]", size=33, bold=True, mono=True), text(538, 104, ")", size=34, bold=True, mono=True),
             text(256, 152, "the table", size=21, bold=True), text(431, 152, "the column", size=21, bold=True),
             *tbl(60, 190, [150, 120, 120, 130], [["Item", "Sold", "Price", "Total"], ["Mug", 4, 12, 48], ["Bowl", 2, 15, 30], ["Vase", 1, 30, 30]], h=44, size=21, arrows=False, hot=[(1, 3), (2, 3), (3, 3)]),
             arrow("M431 160L508 186"),
             box(20, 390, 600, 70, GREEN, rx=10, sw=2), text(320, 419, "Add up the Total column of Orders:", size=21), text(320, 447, "48 + 30 + 30 = 108", size=22, bold=True)]
    write("structured-reference-parts.svg", svg(alt, parts))

    # L2, 2. This row or the column
    alt = "Two copies of a table. Orders[Total] colours all the cells in the Total column. [@Total] colours only one cell, on the same row as the formula"
    rows = [["Item", "Sold", "Total"], ["Mug", 4, 48], ["Bowl", 2, 30], ["Vase", 1, 30], ["Plate", 6, 60]]
    parts = [text(320, 38, "The whole column, or only this row?", size=26, bold=True),
             box(20, 60, 290, 54, BLUE, rx=8, sw=3), text(165, 96, "Orders[Total]", size=26, bold=True, mono=True), box(330, 60, 290, 54, AMBER, rx=8, sw=3), text(475, 96, "[@Total]", size=26, bold=True, mono=True),
             *tbl(30, 134, [110, 70, 90], rows, h=44, size=21, arrows=False, hot=[(r, 2) for r in range(1, 5)]), *tbl(340, 134, [110, 70, 90], rows, h=44, size=21, arrows=False, hot=[(2, 2)]),
             text(165, 392, "every row in the column", size=21, bold=True), text(475, 392, "the row with the formula", size=21, bold=True),
             box(20, 414, 600, 48, GREEN, rx=10, sw=2), text(320, 445, "Read @ as \"on this row\"", size=22, bold=True)]
    write("this-row-or-the-column.svg", svg(alt, parts))

    # L2, 3. The names follow the table
    alt = "The formula =SUM(Orders[Total]) gives 213. After a new row it gives 267. After the table gets the name Sales, the formula says =SUM(Sales[Total])"
    parts = [text(320, 38, "You change the table. Excel does the rest.", size=25, bold=True)]
    for k, (what, f, n, col) in enumerate((("At the start", "=SUM(Orders[Total])", "213", GREY_BOX), ("Add a row worth 54", "=SUM(Orders[Total])", "267", GREEN), ("Name the table Sales", "=SUM(Sales[Total])", "267", AMBER))):
        y = 66 + k * 136
        parts += [box(20, y, 600, 104, col, rx=12, sw=2), text(44, y + 36, what, size=22, bold=True, anchor="start"), text(44, y + 78, f, size=26, bold=True, mono=True, anchor="start"),
                  box(500, y + 26, 100, 52, WHITE_BOX, rx=6, sw=2), text(550, y + 61, n, size=26, bold=True)]
        if k < 2:
            parts.append(arrow(f"M320 {y + 106}V{y + 132}", width=4))
    write("the-names-follow-the-table.svg", svg(alt, parts))

    # L2, 4. The parts with a hash
    alt = "A table with three brackets beside it. #Headers is the heading row, #Totals is the Total Row, and #All is everything"
    parts = [text(320, 38, "Pick a part of the table with #", size=26, bold=True),
             *tbl(24, 76, [120, 80, 100], [["Item", "Sold", "Total"], ["Mug", 4, 48], ["Bowl", 2, 30], ["Vase", 1, 30], ["Total", "", 108]], h=54, size=21, total=True, arrows=False),
             box(352, 80, 150, 46, BLUE, rx=8, sw=2), text(427, 111, "#Headers", size=22, bold=True, mono=True), arrow("M350 103H330"),
             box(352, 296, 150, 46, AMBER, rx=8, sw=2), text(427, 327, "#Totals", size=22, bold=True, mono=True), arrow("M350 319H330"),
             f'<path d="M518 78h14v266h-14" fill="none" stroke="{LINE}" stroke-width="4"/>', box(546, 188, 78, 46, GREEN, rx=8, sw=2), text(585, 219, "#All", size=22, bold=True, mono=True),
             box(20, 376, 600, 84, GREY_BOX, rx=10, sw=2), text(320, 408, "The Total column in the Total Row:", size=21), text(320, 442, "=Orders[[#Totals],[Total]]", size=25, bold=True, mono=True)]
    write("parts-with-a-hash.svg", svg(alt, parts))


def cell(x, y, w, h, t, fill="#ffffff", size=22, bold=False, end=True, mono=False, ink=INK):
    """One cell of a sheet, with its text on the right (numbers) or on the left."""
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{EDGE}" stroke-width="2"/>',
            text(x + (w - 12 if end else 12), y + h / 2 + size * 0.35, t, size=size, bold=bold, anchor="end" if end else "start", mono=mono, fill=ink)]


Y, G, R = "#FFEB9C", "#C6EFCE", "#FFC7CE"
YT, GT, RT = "#7a4300", "#006100", "#9C0006"


def section_1b():
    """Lessons 3 to 6 (PR 1b)."""
    # L3, 1. Step and stop
    alt = "The numbers 5, 10, 15 and 20 in a row, with an arrow marked + 5 between each pair. The first number is the start and the last one is the stop value"
    parts = [text(320, 40, "One rule makes the whole series", size=26, bold=True)]
    for k, n in enumerate((5, 10, 15, 20)):
        x = 40 + k * 150
        parts += [box(x, 170, 110, 80, AMBER if k == 0 else GREEN if k == 3 else WHITE_BOX, rx=8, sw=3), text(x + 55, 223, str(n), size=36, bold=True)]
        if k < 3:
            parts += [f'<path d="M{x + 62} 164C{x + 80} 118 {x + 170} 118 {x + 194} 154" fill="none" stroke="{LINE}" stroke-width="4"/><path d="M{x + 184} 146l12 16 3-19z" fill="{LINE}"/>', text(x + 130, 116, "+ 5", size=25, bold=True)]
    parts += [text(95, 286, "first number", size=21, bold=True), text(545, 286, "stop value", size=21, bold=True), text(320, 286, "step value: 5", size=21, bold=True),
              box(20, 330, 600, 124, BLUE, rx=12, sw=2), text(320, 366, "Home > Fill > Series", size=24, bold=True), text(320, 402, "Columns, Linear", size=22), text(320, 434, "Step value 5, stop value 20", size=22)]
    write("step-and-stop.svg", svg(alt, parts))

    # L3, 2. Linear or Growth
    alt = "Two rows of bars that both start at 2. Linear goes 2, 4, 6, 8, 10. Growth goes 2, 4, 8, 16, 32 and gets tall quickly"
    parts = [text(320, 38, "The same start and the same step", size=26, bold=True)]
    for x, name, how, ns, fill in ((20, "Linear", "+ 2 each time", (2, 4, 6, 8, 10), "#7fb2d6"), (330, "Growth", "× 2 each time", (2, 4, 8, 16, 32), "#e0a44a")):
        parts += [box(x, 58, 290, 66, BLUE if x == 20 else AMBER, rx=8, sw=2), text(x + 145, 86, name, size=24, bold=True), text(x + 145, 113, how, size=20)]
        for k, n in enumerate(ns):
            bx, bh = x + 12 + k * 54, n * 8
            parts += [f'<rect x="{bx}" y="{430 - bh}" width="42" height="{bh}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>', text(bx + 21, 422 - bh, str(n), size=21, bold=True)]
        parts.append(f'<path d="M{x} 430H{x + 290}" stroke="{INK}" stroke-width="3"/>')
    parts += [text(165, 460, "2 + 2 + 2 + 2 + 2", size=20), text(475, 460, "2 × 2 × 2 × 2 × 2", size=20)]
    write("linear-or-growth.svg", svg(alt, parts))

    # L3, 3. Weekdays
    alt = "A calendar week from Monday 4 to Monday 11 January 2027. The weekday series uses Monday to Friday, jumps over Saturday and Sunday, and goes on with Monday"
    parts = [text(320, 40, "Date unit: Weekday", size=26, bold=True), text(320, 76, "January 2027", size=21)]
    for k, (d, n) in enumerate((("Mon", 4), ("Tue", 5), ("Wed", 6), ("Thu", 7), ("Fri", 8), ("Sat", 9), ("Sun", 10), ("Mon", 11))):
        x, off = 16 + k * 77, k in (5, 6)
        parts += [box(x, 110, 69, 110, GREY_BOX if off else GREEN, rx=8, sw=2), text(x + 34, 144, d, size=20, bold=True), text(x + 34, 190, str(n), size=30, bold=True)]
        if off:
            parts.append(f'<path d="M{x + 10} 206L{x + 59} 156" stroke="#b91c1c" stroke-width="5"/>')
    parts += [f'<path d="M358 228C390 290 540 290 582 238" fill="none" stroke="{LINE}" stroke-width="4"/><path d="M572 236l16-10 2 19z" fill="{LINE}"/>', text(472, 302, "jumps over the weekend", size=21, bold=True),
              box(20, 334, 600, 120, BLUE, rx=12, sw=2), text(320, 374, "Fri 08/01/2027  →  Mon 11/01/2027", size=24, bold=True), text(320, 416, "Day would also use Saturday and Sunday", size=21)]
    write("series-with-weekdays.svg", svg(alt, parts))

    # L4, 1. Flash Fill copies a pattern
    alt = "Before and after. Ana is typed beside Ana Reyes. After Ctrl + E, the cells under it say Ben, Cara and Dev"
    people = ("Ana Reyes", "Ben Okoro", "Cara Holm", "Dev Patel")
    parts = [text(320, 38, "One example is enough", size=26, bold=True), text(150, 80, "You type one answer", size=21, bold=True), text(490, 80, "Excel does the rest", size=21, bold=True)]
    for x, done in ((14, False), (354, True)):
        for r, who in enumerate(people):
            first = who.split()[0]
            parts += cell(x, 96 + r * 54, 150, 54, who, end=False, size=21)
            parts += cell(x + 150, 96 + r * 54, 122, 54, first if done or r == 0 else "", fill="#fde68a" if r == 0 else G if done else "#ffffff", end=False, size=21, bold=True)
    parts += [arrow("M292 204H346", width=5),
              box(20, 344, 600, 112, BLUE, rx=12, sw=2), text(320, 386, "Ctrl + E", size=30, bold=True), text(320, 430, "The pattern: take the first word", size=22)]
    write("flash-fill-copies-a-pattern.svg", svg(alt, parts))

    # L4, 2. Check every row
    alt = "One example, Reyes, makes Excel take the second word, so Ella May Novak becomes May. A second example, Novak, shows Excel to take the last word"
    parts = [text(320, 38, "Which word do you want?", size=26, bold=True)]
    for y, head, col, a, b, note in ((60, "One example: the second word?", RED, "Reyes", "May", "✗ wrong"), (262, "Two examples: the last word!", GREEN, "Reyes", "Novak", "✓ right")):
        parts += [box(20, y, 600, 182, col, rx=12, sw=2), text(40, y + 36, head, size=23, bold=True, anchor="start"),
                  *cell(40, y + 54, 210, 52, "Ana Reyes", end=False), *cell(250, y + 54, 140, 52, a, fill="#fde68a", end=False, bold=True), text(410, y + 88, "your example", size=20, anchor="start"),
                  *cell(40, y + 106, 210, 52, "Ella May Novak", end=False), *cell(250, y + 106, 140, 52, b, fill="#fde68a" if y > 100 else "#ffffff", end=False, bold=True), text(410, y + 140, note if y < 100 else "second example", size=20, bold=y < 100, anchor="start")]
    write("check-every-row.svg", svg(alt, parts))

    # L5, 1. 0 or #
    alt = "The number 7 with two codes. 000 has three digit places, so it shows 007. ### shows only 7. Below, 1500 with the code #,##0 shows 1,500"
    parts = [text(320, 38, "Digit places in a format code", size=26, bold=True)]
    for y, n, code, shown, why, col in ((64, "7", "000", "007", "0 always shows a digit", AMBER), (196, "7", "###", "7", "# shows only the digits it needs", BLUE), (328, "1500", "#,##0", "1,500", "the comma splits the thousands", GREEN)):
        parts += [box(20, y, 600, 120, col, rx=12, sw=2), *cell(40, y + 18, 110, 50, n), text(172, y + 51, "+", size=28, bold=True), text(290, y + 54, code, size=34, bold=True, mono=True), arrow(f"M380 {y + 43}H440", width=4),
                  *cell(456, y + 18, 140, 50, shown, bold=True, size=26), text(320, y + 102, why, size=21, bold=True)]
    write("zero-or-hash.svg", svg(alt, parts))

    # L5, 2. Same value, new look
    alt = "A cell shows 5 kg, but the formula bar shows 5. Text typed as 5 kg cannot be added up. The number 5 with a format can"
    parts = [text(320, 38, "The look changes. The value does not.", size=25, bold=True)]
    for x, head, col, bar, bold, l1, l2 in ((20, "Type 5, use a format", GREEN, "5", True, "a number", "✓ SUM works"), (330, "Type 5 kg", RED, "5 kg", False, "text", "✗ SUM leaves it out")):
        parts += [box(x, 60, 290, 394, col, rx=12, sw=2), text(x + 145, 98, head, size=22, bold=True),
                  text(x + 20, 142, "formula bar", size=19, anchor="start"), box(x + 20, 152, 250, 50, WHITE_BOX, rx=3, sw=2), text(x + 36, 185, "fx", size=20, anchor="start", fill="#475569"), text(x + 76, 186, bar, size=24, bold=True, anchor="start"),
                  text(x + 20, 246, "cell", size=19, anchor="start"), *cell(x + 20, 256, 250, 60, "5 kg", size=28, bold=True, end=bold),
                  text(x + 145, 366, l1, size=23), text(x + 145, 412, l2, size=24, bold=True)]
    write("same-value-new-look.svg", svg(alt, parts))

    # L5, 3. Sections
    alt = "A format code with four sections in order: positive, negative, zero and text, with semicolons between them. Examples show 4, -3, None and the word closed"
    parts = [text(320, 40, "Always in this order", size=26, bold=True)]
    for k, (code, name, value, shown, col) in enumerate((("0", "positive", "4", "4", GREEN), ("-0", "negative", "-3", "-3", RED), ('"None"', "zero", "0", "None", AMBER), ("@", "text", "closed", "closed", BLUE))):
        x = 16 + k * 154
        parts += [box(x + 6, 74, 124, 72, col, rx=8, sw=3), text(x + 68, 120, code, size=28, bold=True, mono=True), text(x + 68, 180, name, size=22, bold=True), arrow(f"M{x + 68} 192V222", width=4),
                  text(x + 68, 250, "value", size=18), *cell(x + 8, 258, 120, 46, value, end=k < 3), text(x + 68, 336, "looks like", size=18), *cell(x + 8, 344, 120, 46, shown, end=k < 3, bold=True)]
        if k < 3:
            parts.append(text(x + 145, 122, ";", size=34, bold=True, mono=True))
    parts += [box(20, 410, 600, 52, GREY_BOX, rx=10, sw=2), text(320, 444, "The text section is optional", size=22, bold=True)]
    write("format-code-sections.svg", svg(alt, parts))

    # L6, 1. The top rule wins
    alt = "The number 120 meets two rules. With over 50 at the top, it is yellow. With over 100 at the top, it is green"
    parts = [text(320, 38, "120 meets both rules", size=26, bold=True)]
    for x, rs, col, ink, verdict in ((20, (("over 50", Y, YT), ("over 100", G, GT)), Y, YT, "✗ not what we want"), (330, (("over 100", G, GT), ("over 50", Y, YT)), G, GT, "✓ strictest at the top")):
        parts += [box(x, 60, 290, 398, GREY_BOX, rx=12, sw=2), text(x + 145, 96, "Rule order", size=22, bold=True)]
        for k, (t, f, c) in enumerate(rs):
            parts += [text(x + 34, 146 + k * 68, str(k + 1), size=24, bold=True), f'<rect x="{x + 56}" y="{112 + k * 68}" width="212" height="54" rx="6" fill="{f}" stroke="{INK}" stroke-width="{3 if k == 0 else 1.5}"/>', text(x + 162, 147 + k * 68, t, size=23, bold=k == 0, fill=c)]
        parts += [arrow(f"M{x + 145} 252V296", width=5), *cell(x + 75, 304, 140, 64, "120", fill=col, size=32, bold=True, ink=ink), text(x + 145, 420, verdict, size=21, bold=True)]
    write("the-top-rule-wins.svg", svg(alt, parts))

    # L6, 2. The Rules Manager
    alt = "The Rules Manager box with two rules. Labels show the buttons, the rule, its colours, the Applies to box and the Stop If True tick box"
    parts = [text(320, 36, "The Rules Manager", size=26, bold=True), box(14, 54, 612, 250, WHITE_BOX, rx=8, sw=3)]
    for x, w, t in ((26, 100, "Edit Rule"), (134, 118, "Delete Rule"), (260, 112, "Move Up"), (380, 134, "Move Down")):
        parts += [box(x, 68, w, 40, GREY_BOX, rx=5, sw=2), text(x + w / 2, 95, t, size=19, bold=True)]
    for x, t in ((26, "Rule"), (222, "Format"), (358, "Applies to"), (532, "Stop")):
        parts.append(text(x, 140, t, size=19, bold=True, anchor="start"))
    for k, (t, f, c) in enumerate((("Value > 100", G, GT), ("Value > 50", Y, YT))):
        y = 152 + k * 72
        parts += [f'<rect x="22" y="{y}" width="596" height="62" rx="4" fill="{"#dcebf6" if k == 0 else "#ffffff"}" stroke="{EDGE}" stroke-width="2"/>', text(34, y + 39, t, size=20, bold=True, anchor="start"),
                  f'<rect x="222" y="{y + 11}" width="118" height="40" fill="{f}" stroke="{EDGE}"/>', text(281, y + 38, "AaBbCc", size=20, fill=c), box(356, y + 11, 158, 40, WHITE_BOX, rx=3, sw=2), text(366, y + 38, "=$B$2:$B$7", size=19, anchor="start"),
                  f'<rect x="546" y="{y + 18}" width="26" height="26" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>']
    for x, w, l1, l2, tip, col in ((14, 150, "The top rule", "comes first", 90, BLUE), (174, 142, "The colours", "it gives", 281, GREEN), (326, 150, "The cells", "it checks", 430, AMBER), (486, 140, "Tick it to", "stop here", 559, RED)):
        parts += [arrow(f"M{x + w / 2} 346L{tip} 300", width=4), box(x, 350, w, 86, col, rx=8, sw=2), text(x + w / 2, 386, l1, size=20, bold=True), text(x + w / 2, 416, l2, size=20, bold=True)]
    write("rules-manager-parts.svg", svg(alt, parts))

    # L6, 3. Stop If True
    alt = "A path with two rules. If the first rule, paid is Yes, is true, Excel stops and adds no colour. If it is not true, Excel checks the second rule, over 50"
    parts = [text(320, 38, "Stop If True", size=26, bold=True),
             box(30, 66, 330, 96, BLUE, rx=10, sw=3), text(195, 104, "Rule 1: is it paid?", size=23, bold=True), text(195, 140, "☑ Stop If True", size=22),
             arrow("M362 114H436", width=5), text(398, 100, "yes", size=21, bold=True), box(442, 66, 178, 96, RED, rx=10, sw=3), text(531, 106, "Stop here", size=23, bold=True), text(531, 138, "no colour", size=21),
             arrow("M195 164V222", width=5), text(222, 202, "no", size=21, bold=True, anchor="start"),
             box(30, 228, 330, 80, AMBER, rx=10, sw=3), text(195, 276, "Rule 2: is it over 50?", size=23, bold=True),
             arrow("M362 268H436", width=5), text(398, 254, "yes", size=21, bold=True), f'<rect x="442" y="228" width="178" height="80" rx="10" fill="{Y}" stroke="{INK}" stroke-width="3"/>', text(531, 276, "yellow", size=24, bold=True, fill=YT),
             box(20, 338, 600, 120, GREY_BOX, rx=12, sw=2)]
    for k, (a, b, c, fill, ink) in enumerate((("120", "Yes", "no colour", "#ffffff", INK), ("80", "No", "yellow", Y, YT))):
        y = 350 + k * 50
        parts += [*cell(44, y, 110, 46, a, fill=fill, ink=ink, bold=True), *cell(154, y, 110, 46, b, end=False), text(290, y + 31, f"Paid: {b}, so {c}", size=21, bold=True, anchor="start")]
    write("stop-if-true.svg", svg(alt, parts))


def key(x, y, fill, s=1.0):
    """A small key, about 60 x 26."""
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="13" cy="13" r="10" fill="none" stroke="{fill}" stroke-width="6"/><path d="M24 13H60M48 13v10M58 13v10" stroke="{fill}" stroke-width="6" fill="none"/></g>'


def lock(x, y, fill=INK, s=1.0):
    """A closed padlock, about 32 x 42."""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M7 20V12a9 9 0 0 1 18 0v8" fill="none" stroke="{fill}" stroke-width="5"/><rect x="0" y="19" width="32" height="23" rx="4" fill="{fill}"/></g>'


def section_2():
    # Course page picture
    alt = "Three sheets, Harbour, Park and Station, with arrows into one summary sheet. A key and a padlock are beside it"
    parts = [text(240, 34, "One workbook, many people", size=26, bold=True)]
    for k, (name, col) in enumerate((("Harbour", BLUE), ("Park", GREEN), ("Station", AMBER))):
        x = 24 + k * 150
        parts += [box(x, 54, 132, 96, col, rx=8, sw=2), text(x + 66, 84, name, size=21, bold=True), f'<path d="M{x + 16} 102H{x + 116}M{x + 16} 120H{x + 116}M{x + 16} 136H{x + 80}" stroke="{EDGE}" stroke-width="5"/>', arrow(f"M{x + 66} 156L{180 + k * 60} 206", width=5)]
    parts += [box(110, 214, 260, 100, WHITE_BOX, rx=10, sw=3), text(240, 256, "Summary", size=26, bold=True), text(240, 292, "600 + 450 + 600", size=22), key(30, 250, "#b45309", 1.1), lock(400, 238, INK, 1.2)]
    write("section-2-workbooks-for-a-team.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. Parts of a link
    alt = "The link =[Costs.xlsx]June!$B$6 in three parts: the file in square brackets, the sheet with an exclamation mark, and the cell"
    parts = [text(320, 40, "File, sheet, cell", size=26, bold=True), text(30, 124, "=", size=34, bold=True, mono=True)]
    for x, w, code, name, col in ((52, 280, "[Costs.xlsx]", "the file", BLUE), (342, 128, "June!", "the sheet", AMBER), (480, 136, "$B$6", "the cell", GREEN)):
        parts += [box(x, 82, w, 64, col, rx=8, sw=3), text(x + w / 2, 125, code, size=33, bold=True, mono=True), text(x + w / 2, 180, name, size=23, bold=True)]
    parts += [box(20, 222, 280, 226, GREY_BOX, rx=12, sw=2), text(160, 258, "Costs.xlsx", size=23, bold=True), text(160, 286, "source", size=20), *tbl(50, 304, [120, 100], [["Cost", "Amount"], ["Parts", 420], ["Total", 850]], h=42, size=20, plain=True, hot=[(2, 1)]),
              arrow("M306 366H334", width=6), box(340, 222, 280, 226, GREY_BOX, rx=12, sw=2), text(480, 258, "Summary.xlsx", size=23, bold=True), text(480, 286, "destination", size=20), *tbl(370, 304, [120, 100], [["June", "Amount"], ["Sales", 1400], ["Costs", 850]], h=42, size=20, plain=True, hot=[(2, 1)])]
    write("parts-of-a-workbook-link.svg", svg(alt, parts))

    # L1, 2. Open or closed
    alt = "The same link twice. With the file open, it starts with [Costs.xlsx]. With the file closed, it starts with the folder C:\\Team"
    parts = [text(320, 40, "One link, two looks", size=26, bold=True)]
    for y, head, col, code, note in ((66, "Costs.xlsx is open", GREEN, "=[Costs.xlsx]June!$B$6", "only the file name"), (266, "Costs.xlsx is closed", AMBER, "='C:\\Team\\[Costs.xlsx]June'!$B$6", "the folder comes first: the full path")):
        parts += [box(20, y, 600, 176, col, rx=12, sw=2), text(320, y + 40, head, size=24, bold=True), box(34, y + 60, 572, 56, WHITE_BOX, rx=4, sw=2), text(320, y + 97, code, size=26, bold=True, mono=True), text(320, y + 152, note, size=22)]
    write("open-or-closed-source.svg", svg(alt, parts))

    # L1, 3. $ signs
    alt = "Fill down with $B$2 gives 45 in every row. Fill down with B2 gives 45, 20 and 35, because the row number changes"
    parts = [text(320, 40, "Fill a link down", size=26, bold=True)]
    for x, head, col, refs, vals, note in ((20, "With $ signs", RED, ("$B$2", "$B$2", "$B$2"), (45, 45, 45), "✗ always the same cell"), (330, "Without $ signs", GREEN, ("B2", "B3", "B4"), (45, 20, 35), "✓ one row down each time")):
        parts += [box(x, 62, 290, 390, col, rx=12, sw=2), text(x + 145, 102, head, size=24, bold=True), text(x + 90, 144, "reads", size=20), text(x + 220, 144, "shows", size=20)]
        for k in range(3):
            y = 158 + k * 70
            parts += [box(x + 20, y, 140, 56, WHITE_BOX, rx=4, sw=2), text(x + 90, y + 37, refs[k], size=26, bold=True, mono=True), *cell(x + 172, y, 96, 56, str(vals[k]), size=26, bold=True)]
        parts.append(text(x + 145, 422, note, size=21, bold=True))
    write("dollar-signs-in-a-link.svg", svg(alt, parts))

    # L1, 4. Break a link
    alt = "Before, the cell holds a link and shows 850. After Break link, the cell holds only the number 850"
    parts = [text(320, 40, "Break link", size=26, bold=True)]
    for x, head, col, bar, note, note2 in ((20, "Before", BLUE, "=[Costs.xlsx]…", "a formula", "it can change"), (350, "After", AMBER, "850", "a value", "it stays 850")):
        parts += [box(x, 64, 270, 300, col, rx=12, sw=2), text(x + 135, 104, head, size=25, bold=True), text(x + 18, 142, "formula bar", size=19, anchor="start"), box(x + 16, 152, 238, 50, WHITE_BOX, rx=3, sw=2), text(x + 28, 185, bar, size=23, bold=True, mono=True, anchor="start"),
                  text(x + 18, 236, "cell", size=19, anchor="start"), *cell(x + 16, 246, 238, 54, "850", size=27, bold=True), text(x + 135, 344, f"{note}: {note2}", size=20, bold=True)]
    parts += [arrow("M294 230H344", width=6), box(20, 386, 600, 70, RED, rx=10, sw=2), text(320, 430, "You cannot undo this. Save a copy first.", size=24, bold=True)]
    write("break-a-link.svg", svg(alt, parts))

    # L2, 1. Manual
    alt = "Three steps in Manual. B2 is 3 and the income is 270. B2 changes to 10, but the income is still 270. After F9, the income is 900"
    parts = [text(320, 40, "Manual: Excel waits for you", size=26, bold=True)]
    for k, (head, jobs, inc, note, col, hot) in enumerate((("1. Start", 3, 270, "up to date", GREEN, None), ("2. You change the jobs", 10, 270, "old answer!", RED, 1), ("3. You press F9", 10, 900, "up to date", GREEN, 2))):
        y = 62 + k * 134
        parts += [box(20, y, 600, 122, col, rx=12, sw=2), text(40, y + 34, head, size=22, bold=True, anchor="start"), text(120, y + 66, "jobs", size=19), text(265, y + 66, "price", size=19), text(420, y + 66, "income", size=19)]
        for x, v, h in ((70, jobs, hot == 1), (215, 90, False), (360, inc, hot == 2)):
            parts += cell(x, y + 72, 110, 42, str(v), fill="#fde68a" if h else "#ffffff", size=23, bold=True)
        parts += [text(198, y + 101, "×", size=26, bold=True), text(343, y + 101, "=", size=26, bold=True), text(480, y + 101, note, size=21, bold=True, anchor="start")]
    write("manual-keeps-old-answers.svg", svg(alt, parts))

    # L2, 2. F9 or Shift + F9
    alt = "F9 works out all the sheets in all the open files. Shift + F9 works out only the sheet you are on"
    parts = [text(320, 40, "How much do you want to calculate?", size=26, bold=True)]
    for x, keys, name, on in ((20, "F9", "Calculate Now", (1, 1, 1, 1)), (330, "Shift + F9", "Calculate Sheet", (1, 0, 0, 0))):
        parts += [box(x, 62, 290, 388, GREY_BOX, rx=12, sw=2), box(x + 45, 78, 200, 52, WHITE_BOX, rx=8, sw=3), text(x + 145, 113, keys, size=26, bold=True), text(x + 145, 162, name, size=22, bold=True)]
        for f, y in (("File 1", 178), ("File 2", 312)):
            parts += [text(x + 20, y + 24, f, size=20, bold=True, anchor="start")]
            for s in range(2):
                ok = on[(0 if f == "File 1" else 2) + s]
                parts += [box(x + 20 + s * 128, y + 34, 120, 76, GREEN if ok else WHITE_BOX, rx=6, sw=2), text(x + 80 + s * 128, y + 66, f"Sheet {s + 1}", size=20, bold=True), text(x + 80 + s * 128, y + 96, "✓ new" if ok else "waits", size=20)]
    write("f9-or-shift-f9.svg", svg(alt, parts))

    # L3, 1. A range for each team
    alt = "A protected sheet with three coloured columns, Central, Airport and Mall. Each column has its own key. The headings and the parts are locked for everyone"
    parts = [text(320, 40, "Each team has its own key", size=26, bold=True), lock(66, 72, INK, 1.3), text(88, 160, "locked", size=20, bold=True)]
    cols = (("Central", "#cfe3f2", "#1f5f8b", (8, 12, 4)), ("Airport", "#d9efcf", "#3f7d20", (5, 9, 3)), ("Mall", "#fde9b8", "#b45309", (6, 7, 5)))
    for r, t in enumerate(("Part", "Screens", "Batteries", "Cameras")):
        parts += cell(20, 178 + r * 56, 138, 56, t, fill="#e5e7eb", end=False, size=21, bold=r == 0)
    for k, (name, fill, ink, vals) in enumerate(cols):
        x = 158 + k * 154
        parts += [key(x + 42, 84, ink, 1.2), text(x + 77, 160, name.lower() + "1", size=20, bold=True, fill=ink), *cell(x, 178, 154, 56, name, fill="#e5e7eb", end=False, size=21, bold=True)]
        for r, v in enumerate(vals):
            parts += cell(x, 234 + r * 56, 154, 56, str(v), fill=fill, size=23)
    parts += [box(20, 416, 600, 48, GREY_BOX, rx=10, sw=2), text(320, 447, "Grey cells: only the owner can change them", size=21, bold=True)]
    write("a-range-for-each-team.svg", svg(alt, parts))

    # L3, 2. Locked or unlocked
    alt = "Two ways. A locked cell in a range asks for the password. An unlocked cell in a range does not ask, so anyone can change it"
    parts = [text(320, 40, "A range with a password", size=26, bold=True)]
    for x, head, col, l1, l2, verdict in ((20, "The cells are locked", GREEN, "Excel asks for", "the password", "✓ only the team"), (330, "The cells are unlocked", RED, "Excel does", "not ask", "✗ anyone can type")):
        parts += [box(x, 62, 290, 390, col, rx=12, sw=2), text(x + 145, 104, head, size=23, bold=True), *cell(x + 65, 128, 160, 66, "6", size=30, bold=True), arrow(f"M{x + 145} 204V240", width=5),
                  box(x + 25, 246, 240, 96, WHITE_BOX, rx=8, sw=3), text(x + 145, 286, l1, size=23, bold=True), text(x + 145, 320, l2, size=23, bold=True), text(x + 145, 410, verdict, size=24, bold=True)]
        parts.append(lock(x + 78, 138, INK, 1.05) if x == 20 else f'<g transform="translate({x + 78} 138) scale(1.05)"><path d="M7 20V12a9 9 0 0 1 18 0" transform="translate(18 0)" fill="none" stroke="{INK}" stroke-width="5"/><rect x="0" y="19" width="32" height="23" rx="4" fill="{INK}"/></g>')
    write("locked-cells-and-ranges.svg", svg(alt, parts))

    # L4, 1. Version History
    alt = "A list of three versions of Stock.xlsx: today 10:40 with half the list gone, yesterday 16:05 with the full list, and Monday 09:12. An arrow shows that Restore brings back the version from yesterday"
    parts = [text(320, 40, "Version History: Stock.xlsx", size=26, bold=True)]
    for k, (when, who, what, col) in enumerate((("Today, 10:40", "Ben", "half the list is gone", RED), ("Yesterday, 16:05", "Ana", "the full list", GREEN), ("Monday, 09:12", "Ana", "an early list", GREY_BOX))):
        y = 64 + k * 104
        parts += [box(20, y, 400, 90, col, rx=10, sw=3 if k == 1 else 2), text(40, y + 38, when, size=24, bold=True, anchor="start"), text(40, y + 70, f"{who}: {what}", size=21, anchor="start")]
    parts += [f'<path d="M424 213H530V118H440" fill="none" stroke="{LINE}" stroke-width="6"/><path d="M446 106l-20 12 20 12z" fill="{LINE}"/>', box(452, 144, 170, 52, AMBER, rx=8, sw=3), text(537, 178, "Restore", size=24, bold=True),
              box(20, 384, 600, 72, BLUE, rx=10, sw=2), text(320, 428, "Only for files in OneDrive or SharePoint", size=24, bold=True)]
    write("version-history.svg", svg(alt, parts))

    # L4, 2. Ask, tell or lock
    alt = "Three signs. Always Open Read-Only asks a question. Mark as Final shows a message. A password to open is a real lock"
    parts = [text(320, 40, "Ask, tell or lock?", size=26, bold=True)]
    for k, (name, does, says, end, col) in enumerate((("Always Open Read-Only", "asks", "Open as read-only?", "People can say no", AMBER), ("Mark as Final", "tells", "This file is final", "People can click Edit Anyway", AMBER), ("Password to open", "locks", "Type the password", "No password, no file", GREEN))):
        y = 62 + k * 134
        parts += [box(20, y, 600, 122, col, rx=12, sw=2), text(40, y + 40, name, size=24, bold=True, anchor="start"), text(600, y + 40, does, size=24, bold=True, anchor="end"),
                  box(40, y + 58, 250, 48, WHITE_BOX, rx=6, sw=2), text(165, y + 89, says, size=21), text(308, y + 89, end, size=21, bold=True, anchor="start")]
    write("ask-or-lock.svg", svg(alt, parts))

    # L5, 1. By position
    alt = "Three sheets on top of each other. B2 on every sheet goes into B2 of the summary: 5 + 3 + 4 = 12"
    parts = [text(320, 40, "By position: the same place", size=26, bold=True)]
    for k, (name, v) in enumerate((("Central", (5, 8)), ("Airport", (3, 6)), ("Mall", (4, 2)))):
        x = 20 + k * 206
        parts += [text(x + 94, 82, name, size=22, bold=True), *tbl(x, 94, [118, 70], [["Part", "Sold"], ["Screens", v[0]], ["Batteries", v[1]]], h=42, size=20, plain=True, hot=[(1, 1)]), arrow(f"M{x + 150} 226L{300 + k * 50} 270", width=5)]
    parts += [text(320, 304, "Summary", size=22, bold=True), *tbl(210, 316, [130, 90], [["Part", "All"], ["Screens", 12], ["Batteries", 16]], h=42, size=21, plain=True, hot=[(1, 1)]),
              text(446, 386, "5 + 3 + 4", size=23, bold=True, anchor="start"), text(320, 472, "Excel does not read the labels", size=21)]
    write("consolidate-by-position.svg", svg(alt, parts))

    # L5, 2. By category
    alt = "Two lists in a different order. Lines join the same labels, so Batteries 8 and Batteries 6 give 14 in the summary"
    parts = [text(320, 40, "By category: the same label", size=26, bold=True), text(120, 82, "Central", size=22, bold=True), text(520, 82, "Airport", size=22, bold=True),
             *tbl(20, 94, [130, 70], [["Part", "Sold"], ["Screens", 5], ["Batteries", 8]], h=42, size=21, plain=True, hot=[(0, 0), (0, 1), (1, 0), (2, 0), (2, 1)]),
             *tbl(420, 94, [130, 70], [["Part", "Sold"], ["Batteries", 6], ["Cameras", 2], ["Screens", 3]], h=42, size=21, plain=True, hot=[(0, 0), (0, 1), (1, 0), (2, 0), (3, 0), (1, 1)]),
             f'<path d="M224 199C320 199 320 157 416 157" fill="none" stroke="{LINE}" stroke-width="5"/>', text(320, 150, "same label", size=20, bold=True), arrow("M320 190V276", width=5),
             text(320, 300, "Summary", size=22, bold=True), *tbl(210, 310, [140, 80], [["", "Sold"], ["Screens", 8], ["Batteries", 14], ["Cameras", 2]], h=38, size=21, plain=True, hot=[(2, 1)]),
             text(448, 412, "8 + 6", size=23, bold=True, anchor="start"), text(20, 370, "Tick Top row", size=20, bold=True, anchor="start"), text(20, 398, "and Left column", size=20, bold=True, anchor="start")]
    write("consolidate-by-category.svg", svg(alt, parts))

    # L5, 3. Labels must match
    alt = "Batteries and Batteries make one row with 14. Batteries and Battery make two rows, with 8 and 6"
    parts = [text(320, 40, "The labels must match", size=26, bold=True)]
    for y, col, b, rows, verdict in ((62, GREEN, "Batteries", [["Batteries", 14]], "✓ one row"), (266, RED, "Battery", [["Batteries", 8], ["Battery", 6]], "✗ two rows")):
        parts += [box(20, y, 600, 186, col, rx=12, sw=2), text(130, y + 34, "the two sheets", size=20), *tbl(40, y + 48, [124, 60], [["Batteries", 8]], h=48, size=21, plain=True), *tbl(40, y + 112, [124, 60], [[b, 6]], h=48, size=21, plain=True, hot=[(0, 0)] if b == "Battery" else ()),
                  arrow(f"M240 {y + 104}H330", width=6), text(445, y + 34, "the summary", size=20)]
        for k, r in enumerate(rows):
            parts += tbl(346, y + 48 + k * 48, [130, 70], [r], h=48, size=21, plain=True)
        parts.append(text(446, y + 172, verdict, size=22, bold=True))
    write("labels-must-match.svg", svg(alt, parts))


def cells(x, y, w, h, vals, hot=(), size=22, fill="#ffffff"):
    """A column of cells with its top-left corner at x, y. hot: the numbers of the cells to colour amber."""
    out = []
    for r, v in enumerate(vals):
        out += [f'<rect x="{x}" y="{y + r * h}" width="{w}" height="{h}" fill="{"#fde68a" if r in hot else fill}" stroke="{EDGE}" stroke-width="1.5"/>', text(x + w / 2, y + r * h + h / 2 + size * 0.35, str(v), size=size, bold=r in hot)]
    return out


def spill_line(x, y, w, h, dash=False):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{"#dc2626" if dash else "#1d4ed8"}" stroke-width="5"{" stroke-dasharray='12 8'" if dash else ""}/>'


HIRE = [["Tool", "Days", "Price", "Cost"], ["Drill", 3, 12, 36], ["Saw", 2, 15, 30], ["Ladder", 5, 8, 40], ["Sander", 1, 10, 10], ["Mixer", 4, 20, 80]]


def section_3():
    # Course page picture
    alt = "One formula in the top cell of a column. A blue line and an arrow show that it fills all five cells"
    parts = [text(240, 36, "One formula, many cells", size=26, bold=True), box(40, 54, 400, 50, BLUE, rx=10, sw=2), text(240, 88, "=B2:B6*C2:C6", size=27, bold=True, mono=True),
             arrow("M240 108V126", width=5), *cells(150, 134, 180, 37, [36, 30, 40, 10, 80], hot=(0,), size=23), spill_line(150, 134, 180, 185), text(350, 160, "formula", size=20, bold=True, anchor="start", fill="#b45309"),
             text(350, 234, "answers", size=20, bold=True, anchor="start", fill="#1d4ed8")]
    write("section-3-dynamic-arrays.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. One formula
    alt = "The formula =B2:B6*C2:C6 is typed in D2 only. An arrow shows that it fills all five cells from D2 to D6 with 36, 30, 40, 10 and 80"
    ws = [130, 100, 110, 120]
    parts = [text(320, 40, "One formula fills the whole column", size=26, bold=True), box(150, 60, 340, 52, BLUE, rx=10, sw=2), text(320, 95, "=B2:B6*C2:C6", size=27, bold=True, mono=True),
             f'<path d="M494 86H580V196H500" fill="none" stroke="{LINE}" stroke-width="5"/><path d="M506 184l-22 12 22 12z" fill="{LINE}"/>',
             *tbl(20, 128, ws, HIRE, h=46, size=22, plain=True, hot=[(1, 3)]), spill_line(360, 174, 120, 230),
             text(500, 234, "type here", size=21, bold=True, anchor="start", fill="#b45309"), text(500, 330, "Excel fills", size=21, bold=True, anchor="start", fill="#1d4ed8"), text(500, 356, "these cells", size=21, bold=True, anchor="start", fill="#1d4ed8"),
             box(20, 422, 600, 44, GREEN, rx=10, sw=2), text(320, 451, "3 × 12, then 2 × 15, then 5 × 8 ...", size=22, bold=True)]
    write("one-formula-many-cells.svg", svg(alt, parts))

    # L1, 2. The spill range
    alt = "D2 holds the formula. D3 to D6 only show its answers. A blue line goes around D2 to D6, with the words: edit here beside D2"
    parts = [text(320, 40, "The spill range: D2 to D6", size=26, bold=True)]
    for r in range(5):
        parts.append(text(196, 118 + r * 66, f"D{r + 2}", size=23, bold=True, anchor="end"))
    parts += [*cells(214, 78, 170, 66, [36, 30, 40, 10, 80], hot=(0,), size=28), spill_line(214, 78, 170, 330),
              box(424, 82, 196, 58, AMBER, rx=8, sw=2), text(522, 119, "✎ edit here", size=24, bold=True), arrow("M422 111H396", width=5),
              box(424, 210, 196, 130, GREY_BOX, rx=8, sw=2), text(522, 250, "only answers:", size=22, bold=True), text(522, 282, "the formula", size=21), text(522, 312, "is grey here", size=21), arrow("M422 275H396", width=5),
              box(20, 422, 600, 44, BLUE, rx=10, sw=2), text(320, 451, "Change D2, and every answer changes", size=22, bold=True)]
    write("the-spill-range.svg", svg(alt, parts))

    # L1, 3. Something in the way
    alt = "Before and after. The word ask is in D5, so D2 shows #SPILL!. When D5 is empty, the answers fill D2 to D6"
    parts = [text(320, 40, "A spill needs empty cells", size=26, bold=True)]
    for x, col, head, vals, hot, dash, end in ((20, RED, "D5 is not empty", ["#SPILL!", "", "", "ask", ""], (3,), True, "✗ no answers"), (330, GREEN, "D5 is empty", [36, 30, 40, 10, 80], (), False, "✓ five answers")):
        parts += [box(x, 60, 290, 402, col, rx=12, sw=2), text(x + 145, 98, head, size=24, bold=True), *cells(x + 85, 116, 130, 56, vals, hot=hot, size=25), spill_line(x + 85, 116, 130, 280, dash), text(x + 145, 440, end, size=24, bold=True)]
        parts += [text(x + 74, 152 + r * 56, f"D{r + 2}", size=20, bold=True, anchor="end") for r in range(5)]
    write("something-in-the-way.svg", svg(alt, parts))

    # L1, 4. The # sign
    alt = "The formula =SUM(D2#) in parts. D2 is the cell with the formula and # means all of its answers. An arrow goes to a blue line around D2 to D6"
    parts = [text(320, 40, "D2# means all the answers", size=26, bold=True), box(20, 70, 350, 76, BLUE, rx=10, sw=2), text(195, 122, "=SUM(D2#)", size=40, bold=True, mono=True),
             box(20, 210, 170, 92, AMBER, rx=8, sw=2), text(105, 247, "D2", size=26, bold=True), text(105, 281, "the first cell", size=21), box(206, 210, 170, 92, AMBER, rx=8, sw=2), text(291, 247, "#", size=28, bold=True), text(291, 281, "all of its spill", size=21),
             arrow("M150 206L210 152", width=5), arrow("M290 206L276 152", width=5), *cells(470, 90, 130, 56, [36, 30, 40, 10, 80], hot=(0,), size=26), spill_line(470, 90, 130, 280), arrow("M382 256H458", width=5),
             *[text(460, 126 + r * 56, f"D{r + 2}", size=20, bold=True, anchor="end") for r in (0, 4)],
             text(195, 356, "36 + 30 + 40 + 10 + 80 = 196", size=22, bold=True), box(20, 410, 600, 54, GREEN, rx=10, sw=2), text(320, 445, "If the spill gets longer, D2# gets longer too", size=23, bold=True)]
    write("the-spill-sign.svg", svg(alt, parts))

    # L1, 5. Beside a table
    alt = "Two places for a spilling formula. Inside the table it shows #SPILL!. Beside the table it works, and it grows when the table gets a new row"
    base = [["Tool", "Days"], ["Drill", 3], ["Saw", 2], ["Jack", 2]]
    parts = [text(320, 40, "Put it beside the table", size=26, bold=True), box(20, 60, 290, 402, RED, rx=12, sw=2), text(165, 98, "Inside", size=24, bold=True), *tbl(36, 122, [84, 66, 110], [[*a, b] for a, b in zip(base, ("Cost", "#SPILL!", "#SPILL!", "#SPILL!"))], h=52, size=21, arrows=False),
             text(165, 380, "✗ A table does", size=23, bold=True), text(165, 410, "not allow a spill", size=23, bold=True),
             box(330, 60, 290, 402, GREEN, rx=12, sw=2), text(475, 98, "Beside", size=24, bold=True), *tbl(346, 122, [84, 66], base, h=52, size=21, arrows=False, new=3), *cells(520, 122, 84, 52, ["Cost", 36, 30, 18], size=21), spill_line(520, 174, 84, 156),
             text(475, 380, "✓ It works, and it grows", size=22, bold=True), text(475, 410, "with a new row", size=22, bold=True)]
    write("beside-a-table.svg", svg(alt, parts))

    # L2, 1. FILTER
    kit = [["T01", "Drill", "Out"], ["T02", "Saw", "In"], ["T03", "Drill", "In"], ["T04", "Ladder", "Out"], ["T05", "Mixer", "Out"], ["T06", "Saw", "Out"], ["T07", "Drill", "Out"], ["T08", "Sander", "In"]]
    out_ = [r for r in kit if r[2] == "Out"]
    alt = "A list of eight tools. The five rows that say Out are yellow. Arrows go to a new list with only those five rows"
    w3 = [64, 88, 80]
    parts = [text(320, 38, "FILTER takes the rows that pass", size=26, bold=True), box(20, 54, 600, 48, BLUE, rx=10, sw=2), text(320, 86, '=FILTER(A2:C9,C2:C9="Out")', size=25, bold=True, mono=True),
             *tbl(20, 118, w3, [["Code", "Tool", "Where"], *kit], h=38, size=20, plain=True, hot=[(r, c) for r, k in enumerate(kit, 1) if k[2] == "Out" for c in range(3)]), arrow("M262 290H376", width=7), text(312, 262, "Out only", size=21, bold=True),
             *tbl(388, 194, w3, out_, h=38, size=20, plain=True, hot=[(r, c) for r in range(5) for c in range(3)]), spill_line(388, 194, 232, 190), text(505, 180, "5 rows", size=22, bold=True), text(505, 420, "The list on the left", size=20), text(505, 446, "does not change", size=20)]
    write("filter-takes-some-rows.svg", svg(alt, parts))

    # L2, 2. It keeps up
    alt = "Two ways to filter. The FILTER function updates at once when a tool comes back. The filter buttons still show the old rows until you click Reapply"
    parts = [text(320, 40, "The drill comes back to the shop", size=26, bold=True)]
    for y, col, head, l1, l2, l3 in ((62, GREEN, "The FILTER function", "The drill leaves the list", "at once.", "✓ always up to date"), (268, AMBER, "The filter buttons", "The drill stays in the list", "until you click Reapply.", "! check before you print")):
        parts += [box(20, y, 600, 190, col, rx=12, sw=2), text(46, y + 46, head, size=26, bold=True, anchor="start"), text(46, y + 90, l1, size=23, anchor="start"), text(46, y + 120, l2, size=23, anchor="start"), text(46, y + 164, l3, size=23, bold=True, anchor="start")]
    parts += [*cells(400, 82, 190, 50, ["T04 Ladder", "T05 Mixer", "T06 Saw"], size=22), *cells(400, 288, 190, 50, ["T01 Drill", "T04 Ladder", "T05 Mixer"], hot=(0,), size=22)]
    write("filter-keeps-up.svg", svg(alt, parts))

    # L2, 3. If empty
    alt = "Two formulas that look for an axe. Without the third part, FILTER shows #CALC!. With None as the third part, it shows None"
    parts = [text(320, 40, "The shop has no axe", size=26, bold=True)]
    for y, col, f, res, say in ((62, RED, '=FILTER(A2:C9,B2:B9="Axe")', "#CALC!", "✗ What does that mean?"), (268, GREEN, '=FILTER(A2:C9,B2:B9="Axe","None")', "None", "✓ Everybody understands it")):
        parts += [box(20, y, 600, 190, col, rx=12, sw=2), box(36, y + 18, 568, 50, WHITE_BOX, rx=8, sw=2), text(320, y + 51, f, size=24, bold=True, mono=True), arrow(f"M120 {y + 72}V{y + 98}", width=5), *cells(46, y + 106, 150, 58, [res], hot=(0,), size=27), text(216, y + 144, say, size=24, bold=True, anchor="start")]
    write("filter-if-empty.svg", svg(alt, parts))

    # L3, 1. And
    alt = "Three tools and two tests. A drill that is out gives 1 times 1, which is 1, so it shows. A drill that is in gives 1 times 0, and a saw that is out gives 0 times 1. Both are 0, so they are hidden"
    parts = [text(320, 40, "And: multiply the tests", size=26, bold=True), text(100, 88, "Tool", size=22, bold=True), text(262, 88, "Drill?", size=22, bold=True), text(382, 88, "Out?", size=22, bold=True), text(536, 88, "Result", size=22, bold=True)]
    for k, (tool, a, b) in enumerate((("Drill, Out", 1, 1), ("Drill, In", 1, 0), ("Saw, Out", 0, 1))):
        y, ok = 106 + k * 96, a * b
        parts += [box(20, y, 600, 84, GREEN if ok else GREY_BOX, rx=12, sw=2), text(100, y + 51, tool, size=24, bold=True)]
        for x, v in ((262, a), (382, b)):
            parts += [f'<circle cx="{x}" cy="{y + 42}" r="28" fill="{"#ffffff" if v else "#fecaca"}" stroke="{INK}" stroke-width="2.5"/>', text(x, y + 52, str(v), size=29, bold=True)]
        parts += [text(322, y + 51, "×", size=30, bold=True), text(436, y + 51, "=", size=30, bold=True), text(476, y + 52, str(ok), size=31, bold=True), text(554, y + 50, "✓ shows" if ok else "hidden", size=22, bold=True)]
    parts += [box(20, 402, 600, 60, BLUE, rx=10, sw=2), text(320, 441, "One 0 makes the answer 0", size=25, bold=True)]
    write("and-with-ones-and-zeros.svg", svg(alt, parts))

    # L3, 2. Or
    alt = "Two circles, Drill and Saw. With plus, everything in the two circles shows: one test is enough. Any answer that is not 0 counts as true"
    parts = [text(320, 40, "Or: add the tests", size=26, bold=True)]
    for x, name, codes, sums, fill in ((170, "Drill", ("T01", "T03", "T07"), "1 + 0 = 1", "#cfe3f2"), (470, "Saw", ("T02", "T06"), "0 + 1 = 1", "#d9efcf")):
        parts += [f'<circle cx="{x}" cy="206" r="122" fill="{fill}" stroke="{INK}" stroke-width="3"/>', text(x, 130, name, size=28, bold=True), *[text(x, 168 + k * 34, c, size=25) for k, c in enumerate(codes)], text(x, 292, sums, size=24, bold=True)]
    parts += [text(320, 224, "+", size=54, bold=True), box(20, 366, 290, 96, GREEN, rx=10, sw=2), text(165, 405, "1 or 2: it shows", size=24, bold=True), text(165, 440, "one test is enough", size=22), box(330, 366, 290, 96, GREY_BOX, rx=10, sw=2), text(475, 405, "0: hidden", size=24, bold=True), text(475, 440, "a ladder: 0 + 0", size=22)]
    write("or-adds-the-tests.svg", svg(alt, parts))

    # L3, 3. Not AND
    alt = "AND looks at all eight rows and gives one answer, FALSE. The star gives eight answers, one for each row, so FILTER can use them"
    parts = [text(320, 40, "One answer or eight?", size=26, bold=True)]
    for x, col, head, l1, l2 in ((20, RED, "AND( ... , ... )", "one answer for", "the whole list"), (330, GREEN, "( ... ) * ( ... )", "one answer for", "each row")):
        parts += [box(x, 60, 290, 402, col, rx=12, sw=2), text(x + 145, 100, head, size=24, bold=True, mono=True), text(x + 145, 416, l1, size=23, bold=True), text(x + 145, 445, l2, size=23, bold=True)]
        for r in range(8):
            parts.append(box(x + 30, 122 + r * 32, 80, 28, WHITE_BOX, rx=4, sw=2)); parts.append(text(x + 70, 143 + r * 32, f"row {r + 2}", size=18))
    parts += [f'<path d="M136 126q16 0 16 24v78q0 20 16 20q-16 0-16 20v78q0 24-16 24" fill="none" stroke="{LINE}" stroke-width="4"/>', *cells(182, 218, 106, 60, ["FALSE"], hot=(0,), size=26)]
    for r, v in enumerate((1, 0, 0, 0, 0, 0, 1, 0)):
        parts += [arrow(f"M446 {136 + r * 32}H494", width=3), *cells(508, 122 + r * 32, 70, 28, [v], hot=(0,) if v else (), size=20)]
    write("and-gives-one-answer.svg", svg(alt, parts))


def flow(formula, parts_, y=70, x0=20, w=600, size=30):
    """A formula in a blue box, with a box for each of its parts under it. parts_: [(the part, line 1, line 2)]"""
    n = len(parts_); bw = (w - (n - 1) * 12) / n
    out = [box(x0, y, w, 66, BLUE, rx=10, sw=2), text(x0 + w / 2, y + 44, formula, size=size, bold=True, mono=True)]
    for k, (p, a, b) in enumerate(parts_):
        x = x0 + k * (bw + 12)
        out += [box(round(x, 1), y + 92, round(bw, 1), 110, AMBER, rx=8, sw=2), text(round(x + bw / 2, 1), y + 126, p, size=23, bold=True, mono=True), text(round(x + bw / 2, 1), y + 158, a, size=20), text(round(x + bw / 2, 1), y + 184, b, size=20), arrow(f"M{x + bw / 2:.1f} {y + 90}V{y + 72}", width=4)]
    return out


def section_3b():
    five = [["T01", "Drill", 12], ["T02", "Saw", 15], ["T04", "Ladder", 8], ["T05", "Mixer", 25], ["T08", "Sander", 10]]
    up = sorted(five, key=lambda r: r[2])
    head = ["Code", "Tool", "Price"]
    w3 = [68, 92, 72]

    # L4, 1. SORT
    alt = "A list in code order on the left. The formula =SORT(A2:C6,3) makes a new list on the right, from the lowest price to the highest. The first list does not change"
    parts = [text(320, 38, "SORT makes a new list in order", size=26, bold=True), box(120, 56, 400, 52, BLUE, rx=10, sw=2), text(320, 91, "=SORT(A2:C6,3)", size=28, bold=True, mono=True),
             text(136, 144, "your list", size=22, bold=True), text(504, 144, "the new list", size=22, bold=True), *tbl(20, 158, w3, [head, *five], h=42, size=21, plain=True), arrow("M264 292H374", width=7), text(319, 268, "by column 3", size=20, bold=True),
             *tbl(388, 158, w3, [head, *up], h=42, size=21, plain=True, hot=[(r, 2) for r in range(1, 6)]), spill_line(388, 200, 232, 210), text(136, 444, "does not change", size=22, bold=True), text(504, 444, "8 is first, 25 is last", size=22, bold=True)]
    write("sort-makes-a-new-list.svg", svg(alt, parts))

    # L4, 2. The direction
    alt = "Two lists with the same prices. With 1 they go up from 8 to 25. With -1 they go down from 25 to 8"
    parts = [text(320, 40, "Which direction?", size=26, bold=True)]
    for x, col, f, rows, a, b in ((20, GREEN, "1", up, "smallest first", "text: A to Z"), (330, BLUE, "-1", up[::-1], "largest first", "text: Z to A")):
        parts += [box(x, 60, 290, 402, col, rx=12, sw=2), text(x + 145, 104, f, size=36, bold=True, mono=True), *tbl(x + 60, 124, [100, 70], [r[1:] for r in rows], h=46, size=22, plain=True, bare=True, hot=[(r, 1) for r in range(5)]), text(x + 145, 398, a, size=25, bold=True), text(x + 145, 434, b, size=23)]
    write("sort-order-one-or-minus-one.svg", svg(alt, parts))

    # L4, 3. SORTBY
    alt = "The formula =SORTBY(A2:A9,D2:D9,-1) in parts: the list to show, the list that decides the order, and -1 for largest first"
    parts = [text(320, 40, "SORTBY uses two lists", size=26, bold=True), *flow("=SORTBY(A2:A9,D2:D9,-1)", [("A2:A9", "the list", "you see"), ("D2:D9", "decides", "the order"), ("-1", "largest", "first")]),
             *tbl(60, 300, [76, 70], [["Code", "Price"], ["T01", 12], ["T04", 8], ["T05", 25]], h=38, size=21, plain=True, hot=[(r, 1) for r in range(1, 4)]), arrow("M222 376H376", width=7), text(299, 354, "25, 12, 8", size=22, bold=True), *cells(390, 338, 90, 38, ["T05", "T01", "T04"], size=22), spill_line(390, 338, 90, 114), text(498, 390, "only the", size=20, bold=True, anchor="start"), text(498, 416, "codes show", size=20, bold=True, anchor="start")]
    write("sortby-uses-two-lists.svg", svg(alt, parts))

    # L4, 4. A new column
    alt = "Somebody adds a column before the price. SORT still uses column 2, which is now the wrong column. SORTBY still uses the price column"
    parts = [text(320, 40, "Somebody adds a column", size=26, bold=True), *tbl(150, 60, [110, 110, 110], [["Tool", "new", "Price"], ["Drill", "", 12], ["Saw", "", 15], ["Ladder", "", 8]], h=42, size=22, plain=True, hot=[(r, 1) for r in range(4)])]
    for x, col, name, a, b, end in ((20, RED, "SORT", "still sorts by", "column number 2", "✗ now it is wrong"), (330, GREEN, "SORTBY", "still sorts by", "the Price column", "✓ still correct")):
        parts += [box(x, 258, 290, 204, col, rx=12, sw=2), text(x + 145, 300, name, size=28, bold=True, mono=True), text(x + 145, 340, a, size=23), text(x + 145, 372, b, size=23, bold=True), text(x + 145, 430, end, size=24, bold=True)]
    write("a-new-column.svg", svg(alt, parts))

    # L5, 1. UNIQUE
    tools = ["Drill", "Saw", "Drill", "Ladder", "Mixer", "Saw", "Drill", "Sander"]
    kinds = list(dict.fromkeys(tools))
    alt = "A list with Drill three times, Saw two times and three other tools. UNIQUE makes a list of five different tools"
    parts = [text(320, 38, "Each value once", size=26, bold=True), box(120, 56, 400, 50, BLUE, rx=10, sw=2), text(320, 90, "=UNIQUE(B2:B9)", size=28, bold=True, mono=True), *cells(80, 124, 140, 41, tools, hot=(2, 5, 6), size=23), arrow("M236 288H400", width=7), text(318, 262, "no repeats", size=22, bold=True),
             *cells(416, 186, 140, 41, kinds, size=23), spill_line(416, 186, 140, 205), text(486, 170, "5 kinds", size=23, bold=True), text(486, 432, "yellow = seen before", size=20)]
    write("unique-each-value-once.svg", svg(alt, parts))

    # L5, 2. Nested
    alt = "The formula =SORT(UNIQUE(B2:B9)). Step 1: UNIQUE, on the inside, makes a list. Step 2: SORT, on the outside, puts it in order from A to Z"
    parts = [text(320, 40, "The inside works first", size=26, bold=True), box(60, 62, 520, 84, BLUE, rx=10, sw=2), box(206, 76, 312, 56, AMBER, rx=8, sw=2), text(142, 114, "=SORT(", size=29, bold=True, mono=True), text(362, 114, "UNIQUE(B2:B9)", size=29, bold=True, mono=True), text(544, 114, ")", size=29, bold=True, mono=True),
             box(60, 172, 220, 290, AMBER, rx=12, sw=2), text(170, 208, "1. UNIQUE", size=24, bold=True), *cells(105, 224, 130, 40, kinds, size=22), text(170, 450, "each one once", size=20), arrow("M288 324H350", width=7),
             box(360, 172, 220, 290, BLUE, rx=12, sw=2), text(470, 208, "2. SORT", size=24, bold=True), *cells(405, 224, 130, 40, sorted(kinds), size=22), text(470, 450, "from A to Z", size=20)]
    write("nested-functions-inside-first.svg", svg(alt, parts))

    # L5, 3. An extra space
    alt = "Drill has 5 characters. Drill with an extra space has 6. For UNIQUE, they are two different values"
    parts = [text(320, 40, "They look the same, but ...", size=26, bold=True)]
    for y, letters, n in ((66, "Drill", "5"), (206, "Drill ", "6")):
        for k, ch in enumerate(letters):
            parts += [f'<rect x="{40 + k * 68}" y="{y}" width="62" height="84" rx="6" fill="{"#fde68a" if ch == " " else "#ffffff"}" stroke="{INK}" stroke-width="2.5"/>', text(71 + k * 68, y + 55 if ch != " " else y + 50, ch if ch != " " else "space", size=38 if ch != " " else 18, bold=True)]
        parts += [text(536, y + 42, n, size=36, bold=True), text(536, y + 72, "characters", size=21)]
    parts += [box(20, 326, 290, 134, RED, rx=12, sw=2), text(165, 366, "UNIQUE sees", size=23), text(165, 400, "two values", size=26, bold=True), text(165, 438, "✗ Drill is there twice", size=22), box(330, 326, 290, 134, GREEN, rx=12, sw=2), text(475, 366, "Take out the space", size=23, bold=True), text(475, 402, "or use TRIM", size=23), text(475, 438, "✓ Drill is there once", size=22)]
    write("an-extra-space.svg", svg(alt, parts))

    # L5, 4. Exactly once
    alt = "Two ways to use UNIQUE on Drill, Drill, Saw and Mixer. The normal way shows Drill, Saw and Mixer. Exactly once shows only Saw and Mixer"
    parts = [text(320, 40, "Once, or exactly once?", size=26, bold=True), *cells(30, 176, 124, 52, ["Drill", "Drill", "Saw", "Mixer"], hot=(0, 1), size=24), text(92, 160, "the list", size=21, bold=True)]
    for y, col, f, vals, a, b in ((62, BLUE, "=UNIQUE(B2:B5)", ["Drill", "Saw", "Mixer"], "every value,", "one time each"), (266, GREEN, "=UNIQUE(B2:B5,,TRUE)", ["Saw", "Mixer"], "only values with", "no repeat")):
        parts += [box(210, y, 410, 192, col, rx=12, sw=2), text(415, y + 38, f, size=26, bold=True, mono=True), *cells(232, y + 56, 124, 40, vals, size=22), text(374, y + 98, a, size=22, bold=True, anchor="start"), text(374, y + 128, b, size=22, bold=True, anchor="start")]
    parts += [arrow("M160 250L202 200", width=5), arrow("M160 314L202 352", width=5)]
    write("once-or-exactly-once.svg", svg(alt, parts))

    # L5, 5. The report
    rep = [["Drill", 72], ["Ladder", 40], ["Mixer", 125], ["Saw", 45]]
    alt = "A report made by two formulas. SORT and UNIQUE make the list of tools. SUMIFS with E2# gives a total for each one: Drill 72, Ladder 40, Mixer 125, Saw 45"
    parts = [text(320, 40, "Two formulas make the report", size=26, bold=True), box(20, 62, 600, 52, AMBER, rx=10, sw=2), text(320, 97, "E2: =SORT(UNIQUE(B2:B9))", size=26, bold=True, mono=True), box(20, 126, 600, 52, BLUE, rx=10, sw=2), text(320, 161, "F2: =SUMIFS(C2:C9,B2:B9,E2#)", size=26, bold=True, mono=True),
             *tbl(180, 200, [150, 130], [["Tool", "Total"], *rep], h=44, size=24, plain=True), spill_line(180, 244, 150, 176), spill_line(330, 244, 130, 176), text(168, 322, "E2#", size=24, bold=True, anchor="end", fill="#1d4ed8"), text(168, 350, "the list", size=20, anchor="end"), text(474, 322, "one total", size=21, bold=True, anchor="start"), text(474, 350, "for each tool", size=21, bold=True, anchor="start"), text(320, 456, "A new tool gets its own row", size=22, bold=True)]
    write("a-report-with-two-formulas.svg", svg(alt, parts))

    # L6, 1. SEQUENCE
    alt = "The block of =SEQUENCE(3,4). An arrow goes across the first row, 1 to 4, then to the next row, 5 to 8, and then to 9 to 12"
    parts = [text(320, 40, "Across first, then down", size=26, bold=True), box(150, 60, 340, 54, BLUE, rx=10, sw=2), text(320, 96, "=SEQUENCE(3,4)", size=28, bold=True, mono=True)]
    for r in range(3):
        y = 140 + r * 92
        parts += [f'<rect x="{120 + c * 100}" y="{y}" width="100" height="60" fill="{"#fde68a" if r + c == 0 else "#ffffff"}" stroke="{EDGE}" stroke-width="2"/>' for c in range(4)] + [text(170 + c * 100, y + 40, str(r * 4 + c + 1), size=29, bold=r + c == 0) for c in range(4)]
        if r < 2:
            parts.append(arrow(f"M530 {y + 30}H566V{y + 76}H84V{y + 122}H110", width=4))
    parts += [box(90, 408, 460, 54, GREEN, rx=10, sw=2), text(320, 443, "3 rows and 4 columns: 12 numbers", size=23, bold=True)]
    write("sequence-across-then-down.svg", svg(alt, parts))

    # L6, 2. Start and step
    alt = "The formula =SEQUENCE(5,1,10,10) in four parts: 5 rows, 1 column, start at 10, add 10 each time. The answers are 10, 20, 30, 40 and 50"
    parts = [text(320, 40, "Rows, columns, start, step", size=26, bold=True), *flow("=SEQUENCE(5,1,10,10)", [("5", "rows", ""), ("1", "column", ""), ("10", "start: the", "first number"), ("10", "step: add", "this much")])]
    for k in range(5):
        x = 40 + k * 118
        parts += [f'<rect x="{x}" y="340" width="76" height="58" fill="{"#fde68a" if k == 0 else "#ffffff"}" stroke="{EDGE}" stroke-width="2"/>', text(x + 38, 379, str(10 + k * 10), size=27, bold=k == 0)]
        if k < 4:
            parts += [arrow(f"M{x + 80} 369H{x + 112}", width=4), text(x + 97, 326, "+10", size=20, bold=True)]
    parts += [text(320, 446, "On the sheet, they go down, in 5 rows", size=22)]
    write("sequence-four-parts.svg", svg(alt, parts))

    # L6, 3. RANDARRAY
    alt = "The formula =RANDARRAY(5,1,1,6,TRUE) in five parts: 5 rows, 1 column, smallest 1, biggest 6, and TRUE for whole numbers. Five dice show the results"
    pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}
    parts = [text(320, 40, "Five throws of a dice", size=26, bold=True), *flow("=RANDARRAY(5,1,1,6,TRUE)", [("5", "rows", ""), ("1", "column", ""), ("1", "smallest", "number"), ("6", "biggest", "number"), ("TRUE", "whole", "numbers")])]
    for k, n in enumerate((4, 1, 6, 3, 4)):
        x = 64 + k * 108
        parts += [f'<rect x="{x}" y="304" width="80" height="80" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="3"/>', *[f'<circle cx="{x + 40 + a * 21}" cy="{344 + b * 21}" r="7.5" fill="{INK}"/>' for a, b in pips[n]]]
    parts += [box(20, 408, 600, 54, RED, rx=10, sw=2), text(320, 443, "New numbers every time Excel calculates", size=23, bold=True)]
    write("randarray-five-parts.svg", svg(alt, parts))

    # L6, 4. Keep them
    alt = "Before: a formula in B2, and the numbers change all the time. After copy and Paste Values: plain numbers that stay the same"
    parts = [text(320, 40, "Keep the numbers", size=26, bold=True)]
    for x, col, name, bar, a, b in ((20, RED, "Formula", "=RANDARRAY(...)", "✗ the numbers", "change again"), (370, GREEN, "Values", "4", "✓ the numbers", "stay the same")):
        parts += [box(x, 62, 250, 400, col, rx=12, sw=2), text(x + 125, 100, name, size=25, bold=True), box(x + 14, 116, 222, 44, WHITE_BOX, rx=6, sw=2), text(x + 125, 145, bar, size=21, bold=True, mono=True), *cells(x + 70, 180, 110, 40, [4, 1, 6, 3, 4], hot=(0,), size=23), text(x + 125, 416, a, size=22, bold=True), text(x + 125, 444, b, size=22, bold=True)]
        if x == 20:
            parts.append(spill_line(90, 180, 110, 200))
    parts += [arrow("M278 280H354", width=6), text(320, 194, "Copy,", size=20, bold=True), text(320, 218, "Paste", size=20, bold=True), text(320, 242, "Values", size=20, bold=True)]
    write("keep-random-numbers.svg", svg(alt, parts))

    # L6, 5. A random order
    alt = "Each name gets a random number: Ana 0.71, Ben 0.12, Chloe 0.48. Sorted by these numbers, the order is Ben, Chloe, Ana"
    parts = [text(320, 40, "Sort by random numbers", size=26, bold=True), box(20, 60, 600, 54, BLUE, rx=10, sw=2), text(320, 96, "=SORTBY(A2:A4,RANDARRAY(3))", size=27, bold=True, mono=True),
             text(150, 156, "1. Random numbers", size=22, bold=True), *tbl(50, 174, [110, 90], [["Ana", 0.71], ["Ben", 0.12], ["Chloe", 0.48]], h=58, size=25, plain=True, bare=True), arrow("M272 260H378", width=7), text(325, 236, "sort", size=22, bold=True),
             text(490, 156, "2. The new order", size=22, bold=True), *cells(420, 174, 130, 58, ["Ben", "Chloe", "Ana"], hot=(0,), size=26), spill_line(420, 174, 130, 174), text(568, 212, "0.12", size=20, anchor="start"), text(568, 270, "0.48", size=20, anchor="start"), text(568, 328, "0.71", size=20, anchor="start"),
             box(20, 392, 600, 70, GREEN, rx=10, sw=2), text(320, 435, "Every name is there once, in a random order", size=24, bold=True)]
    write("random-order-of-names.svg", svg(alt, parts))


def month(x, y, days, w=84, h=74, heads=True):
    """A row of days from a calendar. days: [(weekday, number, colour, line under it)]"""
    out = []
    for k, (wd, n, col, under) in enumerate(days):
        cx = x + k * (w + 6)
        out += [box(cx, y, w, h, col, rx=8, sw=2), text(cx + w / 2, y + 26, wd, size=20), text(cx + w / 2, y + 60, str(n), size=29, bold=True)]
        if under:
            out.append(text(cx + w / 2, y + h + 26, under, size=20, bold=True))
    return out


def cross(x, y, w, h):
    return f'<path d="M{x + 8} {y + 8}L{x + w - 8} {y + h - 8}M{x + w - 8} {y + 8}L{x + 8} {y + h - 8}" stroke="#dc2626" stroke-width="4" stroke-linecap="round"/>'


def section_4():
    # Course page picture
    alt = "A long formula with cell names only, and under it the same formula with LET and clear words"
    parts = [text(240, 36, "Say what you mean", size=26, bold=True), box(30, 56, 420, 78, RED, rx=10, sw=2), text(240, 88, "=IF(B2*C2>50,", size=22, bold=True, mono=True), text(240, 118, "B2*C2*0.9,B2*C2)", size=22, bold=True, mono=True), arrow("M240 140V172", width=6),
             box(30, 182, 420, 138, GREEN, rx=10, sw=2), text(54, 218, "=LET(price,B2*C2,", size=22, bold=True, mono=True, anchor="start"), text(54, 252, "  IF(price>50,", size=22, bold=True, mono=True, anchor="start"), text(54, 286, "  price*0.9,price))", size=22, bold=True, mono=True, anchor="start")]
    write("section-4-easy-to-read.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. SWITCH
    alt = "The code M goes into SWITCH. SWITCH goes down a list: S gives Small, M gives Medium, L gives Large. M matches, so the answer is Medium"
    parts = [text(320, 40, "SWITCH looks for a match", size=26, bold=True), box(20, 206, 110, 96, AMBER, rx=10, sw=2), text(75, 240, "B2", size=20), text(75, 282, "M", size=36, bold=True), arrow("M136 254H186", width=6),
             box(196, 70, 270, 330, BLUE, rx=12, sw=2), text(331, 106, "SWITCH", size=25, bold=True, mono=True)]
    for k, (a, b) in enumerate((("S", "Small"), ("M", "Medium"), ("L", "Large"))):
        y = 126 + k * 88
        parts += [f'<rect x="212" y="{y}" width="238" height="70" rx="6" fill="{"#fde68a" if k == 1 else "#ffffff"}" stroke="{EDGE}" stroke-width="2"/>', text(246, y + 46, a, size=30, bold=True), arrow(f"M272 {y + 36}H306", width=4), text(376, y + 45, b, size=27, bold=k == 1)]
    parts += [arrow("M472 254H506", width=6), box(516, 206, 112, 96, GREEN, rx=10, sw=2), text(572, 262, "Medium", size=25, bold=True), text(320, 446, "M is in the second pair, so SWITCH shows Medium", size=23, bold=True)]
    write("switch-matches-a-code.svg", svg(alt, parts))

    # L1, 2. The default
    alt = "Without a default, the code X gives #N/A. With the default Check at the end, the code X gives Check"
    parts = [text(320, 40, "The code X is not in the list", size=26, bold=True)]
    for y, col, head, f, end, ans in ((64, RED, "No default", '"L","Large")', "✗", "#N/A"), (268, GREEN, "With a default", '"L","Large","Check")', "✓", "Check")):
        parts += [box(20, y, 600, 190, col, rx=12, sw=2), text(320, y + 40, head, size=25, bold=True), box(40, y + 60, 560, 50, WHITE_BOX, rx=6, sw=2), text(320, y + 94, "=SWITCH(B2, ... " + f, size=25, bold=True, mono=True), text(200, y + 158, "X", size=32, bold=True), arrow(f"M232 {y + 148}H316", width=6), text(420, y + 159, f"{end} {ans}", size=30, bold=True)]
    write("switch-default.svg", svg(alt, parts))

    # L1, 3. The first match
    alt = "A list with Plain 8, Plain 99 and Matt 14. SWITCH stops at the first Plain and gives 8. It never gets to 99"
    parts = [text(320, 40, "The first match wins", size=26, bold=True), text(135, 104, "looking for", size=22), text(135, 140, "Plain", size=32, bold=True), arrow("M190 150H262", width=6)]
    for k, (a, b, col) in enumerate((("Plain", "8", GREEN), ("Plain", "99", GREY_BOX), ("Matt", "14", GREY_BOX))):
        y = 76 + k * 108
        parts += [box(272, y, 330, 88, col, rx=10, sw=2), text(362, y + 55, a, size=29, bold=k == 0), arrow(f"M420 {y + 45}H480", width=4), text(540, y + 56, b, size=32, bold=k == 0)]
    parts += [text(135, 258, "SWITCH does", size=22), text(135, 288, "not look here", size=22), arrow("M210 268H262", width=4), box(20, 408, 600, 54, GREEN, rx=10, sw=2), text(320, 443, "The answer is 8. SWITCH never gets to 99.", size=24, bold=True)]
    write("switch-first-match.svg", svg(alt, parts))

    # L1, 4. SWITCH or IFS
    alt = "Two questions. Is it exactly this code? Use SWITCH. Is it more or less than a number? Use IFS"
    parts = [text(320, 40, "Which one do you need?", size=26, bold=True)]
    for x, col, q1, q2, name, l1, l2 in ((20, BLUE, "Is it exactly", "this code?", "SWITCH", "P is Post", "V is Van"), (330, AMBER, "Is it more or less", "than a number?", "IFS", "over 50 is Large", "over 25 is Medium")):
        parts += [box(x, 66, 290, 390, col, rx=12, sw=2), text(x + 145, 116, q1, size=26, bold=True), text(x + 145, 150, q2, size=26, bold=True), arrow(f"M{x + 145} 172V220", width=6), box(x + 40, 230, 210, 74, WHITE_BOX, rx=10, sw=2), text(x + 145, 280, name, size=34, bold=True, mono=True), text(x + 145, 360, l1, size=24), text(x + 145, 400, l2, size=24)]
    write("switch-or-ifs.svg", svg(alt, parts))

    # L2, 1. LET
    alt = "The formula =LET(area,B2*C2,area*0.02) in three parts: the name area, its value B2*C2, and the calculation area*0.02"
    parts = [text(320, 40, "Name, value, calculation", size=26, bold=True), *flow("=LET(area,B2*C2,area*0.02)", [("area", "the name", ""), ("B2*C2", "its value", ""), ("area*0.02", "the", "calculation")]),
             *tbl(120, 304, [110, 110, 130], [["Width", "Height", "Price"], [40, 50, 40]], h=46, size=23, plain=True, hot=[(1, 2)]), text(492, 364, "2000 × 0.02", size=22, bold=True, anchor="start"), box(20, 412, 600, 52, GREEN, rx=10, sw=2), text(320, 446, "Let area be B2*C2. Show area*0.02.", size=24, bold=True)]
    write("let-three-parts.svg", svg(alt, parts))

    # L2, 2. Write it once
    alt = "Without LET, B2*C2*0.02 is in the formula three times. With LET, it is there once and has the name price"
    parts = [text(320, 40, "Write it once", size=26, bold=True), box(20, 60, 600, 186, RED, rx=12, sw=2), text(40, 100, "=IF(", size=25, bold=True, mono=True, anchor="start")]
    for x, y, after in ((104, 74, ">50,"), (104, 120, "*0.9,"), (104, 166, ")")):
        parts += [f'<rect x="{x}" y="{y}" width="190" height="38" rx="6" fill="#fde68a" stroke="#b45309" stroke-width="2"/>', text(x + 95, y + 27, "B2*C2*0.02", size=25, bold=True, mono=True), text(x + 198, y + 27, after, size=25, bold=True, mono=True, anchor="start")]
    parts += [text(500, 132, "✗ the same", size=23, bold=True), text(500, 162, "sum, 3 times", size=23, bold=True), text(320, 232, "", size=20),
              box(20, 266, 600, 196, GREEN, rx=12, sw=2), text(40, 308, "=LET(price,", size=25, bold=True, mono=True, anchor="start"), '<rect x="212" y="281" width="190" height="38" rx="6" fill="#fde68a" stroke="#b45309" stroke-width="2"/>', text(307, 308, "B2*C2*0.02", size=25, bold=True, mono=True), text(406, 308, ",", size=25, bold=True, mono=True, anchor="start"),
              text(104, 356, "IF(price>50,", size=25, bold=True, mono=True, anchor="start"), text(104, 402, "price*0.9,price))", size=25, bold=True, mono=True, anchor="start"), text(510, 366, "✓ only", size=23, bold=True), text(510, 396, "one time", size=23, bold=True)]
    write("let-write-it-once.svg", svg(alt, parts))

    # L2, 3. Names
    alt = "Good names: area, price, tax, total_cost. Names that do not work: tax1 looks like a cell, 2nd starts with a number, unit price has a space"
    parts = [text(320, 40, "Choose a good name", size=26, bold=True), box(20, 62, 250, 400, GREEN, rx=12, sw=2), text(145, 102, "✓ These work", size=25, bold=True), *[text(145, 166 + k * 72, n, size=30, bold=True, mono=True) for k, n in enumerate(("area", "price", "tax", "total_cost"))],
             box(290, 62, 330, 400, RED, rx=12, sw=2), text(455, 102, "✗ These do not", size=25, bold=True)]
    for k, (n, why) in enumerate((("tax1", "It looks like a cell"), ("2nd", "It starts with a number"), ("unit price", "It has a space"))):
        parts += [text(455, 166 + k * 104, n, size=30, bold=True, mono=True), text(455, 200 + k * 104, why, size=23)]
    write("let-good-names.svg", svg(alt, parts))

    # L2, 4. Two names
    alt = "A LET formula on three lines. Line 1: glass is B2*C2*0.01. Line 2: wood is (B2+C2)*0.2. Line 3: show glass+wood"
    parts = [text(320, 40, "One line for each name", size=26, bold=True)]
    for y, f, col, a in ((70, "=LET(glass,B2*C2*0.01,", BLUE, "glass is 20"), (184, "wood,(B2+C2)*0.2,", AMBER, "wood is 18"), (298, "glass+wood)", GREEN, "show 20 + 18")):
        parts += [box(20, y, 390, 92, col, rx=10, sw=2), text(40, y + 56, f, size=26, bold=True, mono=True, anchor="start"), arrow(f"M416 {y + 46}H452", width=5), text(462, y + 54, a, size=24, bold=True, anchor="start")]
    parts += [text(320, 446, "For a frame of 40 × 50, the cost is 38", size=24, bold=True)]
    write("let-two-names.svg", svg(alt, parts))

    # L3, 1. The machine
    alt = "A machine called LAMBDA. The values 40 and 50 go in as width and height. The machine works out width*height, and 2000 comes out"
    parts = [text(320, 40, "A function is like a machine", size=26, bold=True), box(20, 118, 90, 66, AMBER, rx=10, sw=2), text(65, 162, "40", size=31, bold=True), box(20, 256, 90, 66, AMBER, rx=10, sw=2), text(65, 300, "50", size=31, bold=True), arrow("M116 151H176", width=6), arrow("M116 289H176", width=6),
             box(186, 76, 290, 288, BLUE, rx=16, sw=4), text(331, 116, "LAMBDA", size=28, bold=True, mono=True), text(204, 160, "width", size=26, bold=True, anchor="start"), text(204, 298, "height", size=26, bold=True, anchor="start"), box(206, 196, 250, 56, WHITE_BOX, rx=8, sw=2), text(331, 233, "width*height", size=28, bold=True, mono=True),
             arrow("M482 224H520", width=6), box(530, 186, 96, 76, GREEN, rx=10, sw=2), text(578, 235, "2000", size=32, bold=True), box(20, 398, 600, 62, GREY_BOX, rx=10, sw=2), text(320, 438, "=LAMBDA(width,height,width*height)(40,50)", size=23, bold=True, mono=True)]
    write("lambda-machine.svg", svg(alt, parts))

    # L3, 2. The call
    alt = "Without a call, the LAMBDA shows #CALC!. With the call (40,50) at the end, it shows 2000"
    parts = [text(320, 40, "Call it with real values", size=26, bold=True)]
    for y, col, head, call, ans in ((64, RED, "No call", "", "✗ #CALC!"), (268, GREEN, "With a call", "(40,50)", "✓ 2000")):
        parts += [box(20, y, 600, 190, col, rx=12, sw=2), text(320, y + 38, head, size=25, bold=True), text(34, y + 92, "=LAMBDA(width,height,width*height)", size=22, bold=True, mono=True, anchor="start"), text(320, y + 158, ans, size=32, bold=True)]
        if call:
            parts += [f'<rect x="492" y="{y + 66}" width="112" height="40" rx="6" fill="#fde68a" stroke="#b45309" stroke-width="2"/>', text(548, y + 93, call, size=22, bold=True, mono=True)]
    write("lambda-needs-a-call.svg", svg(alt, parts))

    # L3, 3. The order
    alt = "The first value goes to the first parameter and the second value to the second. (50,40) gives 10. (40,50) gives -10. (50) gives #VALUE!"
    parts = [text(320, 40, "First to first, second to second", size=26, bold=True), box(20, 60, 600, 150, BLUE, rx=12, sw=2), text(170, 104, "frame", size=28, bold=True, mono=True), text(330, 104, "picture", size=28, bold=True, mono=True), text(170, 188, "50", size=30, bold=True), text(330, 188, "40", size=30, bold=True), arrow("M170 160V118", width=5), arrow("M330 160V118", width=5), text(516, 104, "frame-picture", size=23, bold=True, mono=True), text(516, 188, "50 - 40 = 10", size=24, bold=True)]
    for k, (c, a, col) in enumerate((("(50,40)", "10", GREEN), ("(40,50)", "-10", AMBER), ("(50)", "#VALUE!", RED))):
        x = 20 + k * 205
        parts += [box(x, 236, 190, 150, col, rx=12, sw=2), text(x + 95, 286, c, size=28, bold=True, mono=True), text(x + 95, 350, a, size=32, bold=True)]
    parts += [text(115, 424, "right", size=24, bold=True), text(320, 424, "mixed up", size=24, bold=True), text(525, 424, "one is missing", size=24, bold=True)]
    write("lambda-order-matters.svg", svg(alt, parts))

    # L3, 4. LET inside LAMBDA
    alt = "A LAMBDA with a LET inside. LAMBDA names the values that come from outside: width and height. LET names a step on the way: price"
    parts = [text(320, 40, "LET inside LAMBDA", size=26, bold=True), box(20, 62, 600, 296, BLUE, rx=14, sw=3), text(40, 104, "LAMBDA(width,height,", size=27, bold=True, mono=True, anchor="start"), text(40, 140, "names the values from outside", size=22, anchor="start"),
             box(60, 162, 530, 176, AMBER, rx=12, sw=3), text(80, 204, "LET(price,width*height*0.02,", size=26, bold=True, mono=True, anchor="start"), text(80, 238, "names a step on the way", size=22, anchor="start"), text(80, 284, "IF(price>50,", size=26, bold=True, mono=True, anchor="start"), text(80, 320, "price*0.9,price)))", size=26, bold=True, mono=True, anchor="start"),
             arrow("M320 364V396", width=5), box(180, 404, 280, 58, GREEN, rx=10, sw=2), text(320, 442, "(60,80) gives 86.4", size=26, bold=True)]
    write("let-inside-lambda.svg", svg(alt, parts))

    # L4, 1. Define Name
    alt = "The New Name box. Name: FRAMEPRICE. Comment: Price from width and height in cm. Refers to: the LAMBDA with no call at the end"
    parts = [text(320, 38, "Save your function", size=26, bold=True), f'<rect x="20" y="56" width="600" height="330" rx="8" fill="#f8fafc" stroke="{INK}" stroke-width="3"/><path d="M20 98H620" stroke="{INK}" stroke-width="2"/>', text(40, 86, "New Name", size=23, bold=True, anchor="start")]
    for y, lab, v, mono in ((116, "Name:", "FRAMEPRICE", False), (180, "Comment:", "Price from width and height in cm", False), (244, "Refers to:", "=LAMBDA(width,height,", True)):
        hh = 48 if not mono else 76
        parts += [text(40, y + 32, lab, size=22, anchor="start"), box(160, y, 440, hh, WHITE_BOX, rx=4, sw=2), text(174, y + 32, v, size=24 if not mono else 23, bold=True, mono=mono, anchor="start")]
    parts += [text(174, 306, "width*height*0.02)", size=23, bold=True, mono=True, anchor="start"), box(488, 334, 112, 40, BLUE, rx=6, sw=2), text(544, 362, "OK", size=23, bold=True), box(20, 406, 600, 56, GREEN, rx=10, sw=2), text(320, 442, "Now =FRAMEPRICE(B2,C2) works in any cell", size=24, bold=True)]
    write("save-a-function.svg", svg(alt, parts))

    # L4, 2. Change it once
    alt = "One change in the Name Manager, from 0.02 to 0.03. Arrows go to five cells, and all of them show the new price"
    parts = [text(320, 40, "One change, five new prices", size=26, bold=True), box(20, 130, 270, 210, BLUE, rx=12, sw=2), text(155, 168, "Name Manager", size=24, bold=True), text(155, 212, "FRAMEPRICE", size=25, bold=True), text(155, 266, "... *0.02)", size=26, mono=True), f'<path d="M154 258H219" stroke="#dc2626" stroke-width="4"/>', text(155, 312, "... *0.03)", size=28, bold=True, mono=True)]
    for r, (a, b) in enumerate(((40, 60), (24, 36), (96, 144), (70, 105), (12, 18))):
        y = 76 + r * 68
        parts += [f'<rect x="420" y="{y}" width="200" height="56" fill="#ffffff" stroke="{EDGE}" stroke-width="2"/>', text(466, y + 37, str(a), size=24), arrow(f"M494 {y + 28}H530", width=4), text(576, y + 38, str(b), size=28, bold=True), arrow(f"M296 {200 + r * 18}L410 {y + 28}", width=3)]
    parts += [text(320, 452, "You do not touch the formulas in the cells", size=23, bold=True)]
    write("change-it-once.svg", svg(alt, parts))

    # L4, 3. It spills
    alt = "One formula, =FRAMEPRICE(B2:B6,C2:C6), fills five cells with 40, 24, 96, 70 and 12"
    parts = [text(320, 40, "Your function can spill", size=26, bold=True), box(60, 60, 520, 54, BLUE, rx=10, sw=2), text(320, 96, "=FRAMEPRICE(B2:B6,C2:C6)", size=28, bold=True, mono=True), *tbl(130, 138, [120, 120, 140], [["Width", "Height", "Price"], [40, 50, 40], [30, 40, 24], [60, 80, 96], [50, 70, 70], [20, 30, 12]], h=46, size=23, plain=True, hot=[(1, 2)]), spill_line(370, 184, 140, 230), text(320, 452, "One formula in D2, and five prices", size=23, bold=True)]
    write("own-function-spills.svg", svg(alt, parts))

    # L5, 1. TODAY or NOW
    alt = "TODAY gives the date only: 17/03/2027. NOW gives the date and the time: 17/03/2027 10:30"
    parts = [text(320, 40, "The date, or the date and time", size=26, bold=True)]
    for y, col, f, v, w in ((70, BLUE, "=TODAY()", "17/03/2027", "the date"), (262, AMBER, "=NOW()", "17/03/2027 10:30", "the date and the time")):
        parts += [box(20, y, 600, 172, col, rx=12, sw=2), text(150, y + 98, f, size=34, bold=True, mono=True), arrow(f"M262 {y + 86}H318", width=6), box(328, y + 46, 274, 70, WHITE_BOX, rx=8, sw=2), text(465, y + 92, v, size=30, bold=True), text(465, y + 150, w, size=22)]
    write("today-or-now.svg", svg(alt, parts))

    # L5, 2. Not a clock
    alt = "NOW shows 10:30 and stays like that. After F9 it shows 10:35. The same file, opened the next day, shows a new date"
    parts = [text(320, 40, "NOW waits for a calculation", size=26, bold=True)]
    for k, (a, b, c, d, col) in enumerate((("You type it", "17/03", "10:30", "", BLUE), ("5 minutes later", "17/03", "10:30", "no change", GREY_BOX), ("You press F9", "17/03", "10:35", "new time", GREEN), ("Open it tomorrow", "18/03", "09:00", "new date", GREEN))):
        x, y = 20 + (k % 2) * 310, 64 + (k // 2) * 202
        parts += [box(x, y, 290, 184, col, rx=12, sw=2), text(x + 145, y + 38, f"{k + 1}. {a}", size=24, bold=True), box(x + 45, y + 56, 200, 62, WHITE_BOX, rx=8, sw=2), text(x + 145, y + 97, f"{b}  {c}", size=28, bold=True), text(x + 145, y + 156, d, size=23, bold=True)]
    write("now-is-not-a-clock.svg", svg(alt, parts))

    # L5, 3. One cell
    alt = "TODAY is in one cell, E2. Three formulas use $E$2. To try another day, you change only E2"
    parts = [text(320, 40, "Put TODAY in one cell", size=26, bold=True), text(500, 100, "E2", size=24, bold=True), box(410, 114, 190, 68, AMBER, rx=8, sw=3), text(505, 158, "=TODAY()", size=28, bold=True, mono=True)]
    for r in range(3):
        y = 88 + r * 96
        parts += [box(40, y, 220, 68, WHITE_BOX, rx=6, sw=2), text(150, y + 45, f"=B{r + 2}-$E$2", size=28, bold=True, mono=True), arrow(f"M402 {148 + (r - 1) * 14}L270 {y + 34}", width=4)]
    parts += [text(505, 250, "To try another day,", size=22), text(505, 280, "change only E2", size=22, bold=True), box(20, 404, 600, 56, GREEN, rx=10, sw=2), text(320, 440, "$E$2 stays the same when you fill down", size=24, bold=True)]
    write("today-in-one-cell.svg", svg(alt, parts))

    # L5, 4. Stamp or formula
    alt = "An order on 17 March. With =TODAY(), the sheet shows 18 March the next day, which is wrong. With a typed date, it still shows 17 March"
    parts = [text(320, 40, "The order came on 17 March", size=26, bold=True), text(330, 96, "on 17 March", size=22, bold=True), text(520, 96, "the next day", size=22, bold=True)]
    for y, col, a, b, v, end in ((112, RED, "Formula", "=TODAY()", "18/03", "✗ wrong"), (290, GREEN, "Typed", "17/3/2027", "17/03", "✓ still right")):
        parts += [box(20, y, 600, 160, col, rx=12, sw=2), text(135, y + 66, a, size=26, bold=True), text(135, y + 104, b, size=25, bold=True, mono=True), box(262, y + 44, 136, 64, WHITE_BOX, rx=8, sw=2), text(330, y + 87, "17/03", size=30, bold=True), arrow(f"M404 {y + 76}H442", width=5), box(452, y + 44, 136, 64, WHITE_BOX, rx=8, sw=2), text(520, y + 87, v, size=30, bold=True), text(520, y + 140, end, size=23, bold=True)]
    write("stamp-or-formula.svg", svg(alt, parts))

    # L6, 1. WORKDAY
    alt = "A calendar from Wednesday 17 to Monday 22 March. Thursday is day 1, Friday is day 2. Saturday and Sunday are left out. Monday is day 3"
    parts = [text(320, 40, "Three working days after 17 March", size=26, bold=True), box(120, 62, 400, 54, BLUE, rx=10, sw=2), text(320, 98, "=WORKDAY(B2,3)", size=28, bold=True, mono=True),
             *month(23, 156, [("Wed", 17, AMBER, "start"), ("Thu", 18, WHITE_BOX, "1"), ("Fri", 19, WHITE_BOX, "2"), ("Sat", 20, GREY_BOX, ""), ("Sun", 21, GREY_BOX, ""), ("Mon", 22, GREEN, "3")], w=94, h=92), cross(323, 156, 94, 92), cross(423, 156, 94, 92),
             text(420, 278, "weekend", size=21, bold=True), box(20, 320, 600, 62, GREY_BOX, rx=10, sw=2), text(320, 359, "The start day is not counted", size=24, bold=True), box(20, 398, 600, 62, GREEN, rx=10, sw=2), text(320, 437, "The answer is Monday 22 March", size=24, bold=True)]
    write("workday-jumps-the-weekend.svg", svg(alt, parts))

    # L6, 2. WORKDAY or NETWORKDAYS
    alt = "The week from Monday to Friday. WORKDAY from Monday with 4 gives Friday: Monday is not counted. NETWORKDAYS from Monday to Friday gives 5: both days are counted"
    parts = [text(320, 40, "Do you count the first day?", size=26, bold=True)]
    for y, col, f, nums, end in ((60, BLUE, "WORKDAY: a date", ["start", "1", "2", "3", "4"], "4 working days after Monday is Friday"), (264, GREEN, "NETWORKDAYS: a number", ["1", "2", "3", "4", "5"], "From Monday to Friday there are 5 days")):
        parts += [box(20, y, 600, 196, col, rx=12, sw=2), text(320, y + 36, f, size=25, bold=True)]
        for k, (d, n) in enumerate(zip(("Mon", "Tue", "Wed", "Thu", "Fri"), nums)):
            x = 50 + k * 110
            parts += [box(x, y + 52, 100, 90, AMBER if (k == 4 if y == 60 else True) else WHITE_BOX, rx=8, sw=2), text(x + 50, y + 82, d, size=22), text(x + 50, y + 124, n, size=28, bold=True)]
        parts.append(text(320, y + 178, end, size=22, bold=True))
    write("workday-or-networkdays.svg", svg(alt, parts))

    # L6, 3. Holidays
    alt = "A calendar with the weekend and two holidays, 26 and 29 March, crossed out. The holidays are in the cells F2 and F3, and the formula uses $F$2:$F$3"
    parts = [text(320, 40, "Tell Excel about your holidays", size=26, bold=True), box(20, 60, 600, 54, BLUE, rx=10, sw=2), text(320, 96, "=WORKDAY(B2,C2,$F$2:$F$3)", size=28, bold=True, mono=True),
             *month(23, 142, [("Thu", 25, WHITE_BOX, ""), ("Fri", 26, RED, "holiday"), ("Sat", 27, GREY_BOX, ""), ("Sun", 28, GREY_BOX, ""), ("Mon", 29, RED, "holiday"), ("Tue", 30, WHITE_BOX, "")], w=94, h=92), *[cross(23 + k * 100, 142, 94, 92) for k in (1, 2, 3, 4)], text(320, 260, "weekend", size=20, bold=True),
             *tbl(60, 296, [180], [["Holidays"], ["26/03/2027"], ["29/03/2027"]], h=46, size=23, plain=True, hot=[(1, 0), (2, 0)]), text(46, 373, "F2", size=21, bold=True, anchor="end"), text(46, 419, "F3", size=21, bold=True, anchor="end"), text(440, 340, "After Thursday 25,", size=23), text(440, 372, "the next working day", size=23), text(440, 404, "is Tuesday 30", size=23, bold=True)]
    write("list-your-holidays.svg", svg(alt, parts))


def cellbox(x, y, w, h, v, name="", col=WHITE_BOX, size=26, mono=False, tri=False):
    """One big cell with its name above it. tri: a green triangle in the top left corner."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col[0]}" stroke="{col[1]}" stroke-width="2"/>', text(x + w / 2, y + h / 2 + size * 0.35, v, size=size, bold=True, mono=mono)]
    if name:
        out.append(text(x + w / 2, y - 9, name, size=20, bold=True))
    if tri:
        out.append(f'<path d="M{x + 1} {y + 1}h20l-20 20z" fill="#15803d"/>')
    return out


def tracer(x1, y1, x2, y2, col="#1d4ed8"):
    """A tracer arrow as Excel draws it: a dot at the start and a head at the end."""
    from math import atan2, cos, sin
    r = atan2(y2 - y1, x2 - x1)
    bx, by = x2 - 18 * cos(r), y2 - 18 * sin(r)
    return [f'<path d="M{x1} {y1}L{bx:.1f} {by:.1f}" stroke="{col}" stroke-width="4"/><circle cx="{x1}" cy="{y1}" r="7" fill="{col}"/>',
            f'<path d="M{x2} {y2}L{bx - 9 * sin(r):.1f} {by + 9 * cos(r):.1f}L{bx + 9 * sin(r):.1f} {by - 9 * cos(r):.1f}Z" fill="{col}"/>']


def banner(t, y=404, col=GREEN, size=24):
    return [box(20, y, 600, 58, col, rx=10, sw=2), text(320, y + 38, t, size=size, bold=True)]


def section_5():
    red = "#dc2626"
    # Course page picture
    alt = "Two cells with blue arrows to a total. The total has a green triangle, and a magnifying glass is over it"
    parts = [text(240, 36, "Find it and fix it", size=26, bold=True), *cellbox(30, 90, 110, 56, "84", "B2"), *cellbox(30, 214, 110, 56, "36", "B3"), *cellbox(270, 152, 150, 60, "102", "B4", AMBER, size=30, tri=True), *tracer(120, 118, 268, 172), *tracer(120, 242, 268, 194),
             f'<circle cx="352" cy="184" r="62" fill="none" stroke="{INK}" stroke-width="8"/><path d="M396 230L446 284" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>', text(240, 322, "84 + 36 is not 102", size=24, bold=True)]
    write("section-5-find-and-fix-errors.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. Precedents
    alt = "Arrows go from the cells B2, C2 and D2 to the formula in E2. These three cells are the precedents of E2"
    parts = [text(320, 40, "Three precedents of E2", size=26, bold=True)]
    for k, (n, h, v) in enumerate((("B2", "Kilos", "4"), ("C2", "Price", "3"), ("D2", "Ironing", "2"))):
        y = 96 + k * 104
        parts += [*cellbox(150, y, 130, 58, v, "", BLUE, size=30), text(136, y + 26, n, size=22, bold=True, anchor="end"), text(136, y + 50, h, size=20, anchor="end"), *tracer(262, y + 29, 432, 200 + k * 26 + 0)]
    parts += [*cellbox(436, 184, 160, 84, "14", "E2", AMBER, size=36), text(516, 306, "=B2*C2+D2", size=26, bold=True, mono=True), *banner("Precedents are the cells that a formula uses")]
    write("trace-precedents-arrows.svg", svg(alt, parts))

    # L1, 2. Before and after
    alt = "One cell in the middle, E2. On the left are its precedents B2 and C2. On the right are its dependents F2 and E7"
    parts = [text(320, 40, "Before and after a formula", size=26, bold=True), text(100, 92, "Precedents", size=24, bold=True), text(540, 92, "Dependents", size=24, bold=True)]
    for y, a, b in ((136, "B2", "F2"), (290, "C2", "E7")):
        parts += [*cellbox(40, y, 120, 62, a, "", BLUE, size=28), *cellbox(480, y, 120, 62, b, "", GREEN, size=28)]
    parts += [*cellbox(250, 208, 140, 72, "E2", "", AMBER, size=32), *tracer(142, 167, 248, 232), *tracer(142, 321, 248, 258), *tracer(372, 232, 478, 170), *tracer(372, 258, 478, 318), *banner("B2 and C2 feed E2. F2 and E7 need E2.")]
    write("precedents-or-dependents.svg", svg(alt, parts))

    # L1, 3. The red arrow
    alt = "B7 shows #DIV/0!. A red arrow leads back to B5, which has the same error. B5 divides by B4, and B4 is empty"
    parts = [text(320, 40, "Go back to where the error starts", size=26, bold=True), *cellbox(30, 90, 140, 62, "120", "B2 + B3", BLUE, size=28), *cellbox(30, 256, 140, 62, "", "B4", RED), text(100, 348, "empty!", size=24, bold=True, fill=red),
             *cellbox(250, 172, 150, 70, "#DIV/0!", "B5", AMBER, size=28), *cellbox(470, 172, 150, 70, "#DIV/0!", "B7", AMBER, size=28), *tracer(152, 121, 248, 194), *tracer(152, 287, 248, 222), *tracer(382, 207, 468, 207, red),
             text(325, 280, "=(B2+B3)/B4", size=22, bold=True, mono=True), text(545, 280, "=B5+B6", size=22, bold=True, mono=True), *banner("The red arrow leads to B5. The problem is B4.")]
    write("follow-the-red-arrow.svg", svg(alt, parts))

    # L2, 1. Step by step
    alt = "The formula (B2+C2)*D2 in steps. First (3+2)*D2, then 5*D2, then 5*4, and the answer is 20"
    parts = [text(320, 40, "One step at a time", size=26, bold=True)]
    for k, (f, a, n, say) in enumerate((("(B2+C2)*D2", 1, 5, "the cells first"), ("(3+2)*D2", 0, 5, "then the brackets"), ("5*D2", 2, 2, "the next cell"), ("5*4", 0, 3, "the last sum"), ("20", 0, 0, "the answer"))):
        y, w = 58 + k * 68, 18.6
        parts += [box(40, y, 270, 56, GREEN if k == 4 else WHITE_BOX, rx=6, sw=2), text(60, y + 38, f, size=31, bold=True, mono=True, anchor="start"), text(340, y + 37, f"{k + 1}. {say}", size=24, anchor="start")]
        if n:
            parts.append(f'<path d="M{60 + a * w:.0f} {y + 46}h{n * w:.0f}" stroke="#1d4ed8" stroke-width="4"/>')
    parts += banner("The underlined part is next", 410, BLUE)
    write("evaluate-step-by-step.svg", svg(alt, parts))

    # L2, 2. Order
    alt = "With brackets, (3+2)*4 gives 5*4, which is 20. Without brackets, 3+2*4 gives 3+8, which is 11"
    parts = [text(320, 40, "Brackets change the order", size=26, bold=True)]
    for x, col, h, rows in ((20, GREEN, "With brackets", ("(3+2)*4", "5*4", "20 ✓")), (330, RED, "No brackets", ("3+2*4", "3+8", "11 ✗"))):
        parts += [box(x, 62, 290, 326, col, rx=12, sw=2), text(x + 145, 104, h, size=25, bold=True)]
        for k, r in enumerate(rows):
            parts.append(text(x + 145, 170 + k * 92, r, size=36, bold=True, mono=True))
            if k:
                parts.append(arrow(f"M{x + 145} {94 + k * 92}V{124 + k * 92}", width=5))
    parts += banner("Brackets first, then * and /, then + and -")
    write("order-of-calculation.svg", svg(alt, parts))

    # L2, 3. Step In
    alt = "The formula of B7 is B4*B5-B6. Step In opens the formula of B4, which is B2+B3. Step Out goes back with the answer 10"
    parts = [text(320, 40, "Go inside a cell", size=26, bold=True), box(20, 66, 600, 84, WHITE_BOX, rx=8, sw=2), text(44, 118, "B7 = B4*B5-B6", size=32, bold=True, mono=True, anchor="start"), '<path d="M140 130h39" stroke="#1d4ed8" stroke-width="4"/>',
             arrow("M160 156V214", width=6), text(180, 194, "Step In", size=25, bold=True, anchor="start"), box(100, 224, 440, 84, AMBER, rx=8, sw=2), text(124, 276, "B4 = B2+B3 = 10", size=32, bold=True, mono=True, anchor="start"),
             arrow("M480 218V160", width=6), text(462, 194, "Step Out", size=25, bold=True, anchor="end"), box(20, 336, 600, 52, WHITE_BOX, rx=8, sw=2), text(44, 372, "B7 = 10*B5-B6", size=30, bold=True, mono=True, anchor="start"), *banner("Step Out brings the answer back: 10", 410)]
    write("step-in-step-out.svg", svg(alt, parts))

    # L2, 4. IF
    alt = "IF asks if B2 is more than 5. If TRUE, Excel works out B2*3. If FALSE, it works out B2*4. It never does both"
    parts = [text(320, 40, "IF chooses one way", size=26, bold=True), box(200, 66, 240, 84, BLUE, rx=12, sw=3), text(320, 120, "B2>5 ?", size=34, bold=True, mono=True), arrow("M250 156L160 236", width=6), arrow("M390 156L480 236", width=6), text(150, 196, "TRUE", size=25, bold=True), text(496, 196, "FALSE", size=25, bold=True)]
    for x, f, a in ((40, "B2*3", "8 kilos: 24"), (350, "B2*4", "3 kilos: 12")):
        parts += [box(x, 246, 250, 124, GREEN, rx=12, sw=2), text(x + 125, 296, f, size=34, bold=True, mono=True), text(x + 125, 346, a, size=25)]
    parts += banner("Excel never works out both answers", 400)
    write("if-goes-one-way.svg", svg(alt, parts))

    # L3, 1. The triangle
    alt = "A cell with 5 and a green triangle in its top left corner. The warning sign opens a menu: Number Stored as Text, Convert to Number, Ignore Error"
    parts = [text(320, 40, "A green triangle and its menu", size=26, bold=True), f'<rect x="150" y="100" width="150" height="76" fill="#ffffff" stroke="{INK}" stroke-width="3"/>', '<path d="M152 102h30l-30 30z" fill="#15803d"/>', text(190, 152, "5", size=36, bold=True), text(225, 86, "B4", size=22, bold=True),
             '<rect x="94" y="116" width="46" height="44" rx="6" fill="#ffd54a" stroke="#7a5a00" stroke-width="2"/>', text(117, 149, "!", size=32, bold=True), text(320, 128, "The 5 is on the left,", size=24, anchor="start"), text(320, 160, "like a word", size=24, anchor="start"),
             arrow("M117 168V208", width=5), f'<rect x="60" y="218" width="380" height="162" fill="#f8fafc" stroke="{INK}" stroke-width="2"/>', text(80, 254, "Number Stored as Text", size=24, bold=True, anchor="start"), f'<rect x="62" y="270" width="376" height="48" fill="#dcfce7"/>', text(80, 303, "Convert to Number", size=24, anchor="start"), text(80, 356, "Ignore Error", size=24, anchor="start"),
             arrow("M448 294H494", width=5), text(560, 304, "26 ✓", size=32, bold=True), text(560, 262, "the total", size=22), *banner("Click the cell, then the warning sign")]
    write("green-triangle-and-sign.svg", svg(alt, parts))

    # L3, 2. Inconsistent
    alt = "Three formulas in a column. The first and the last are B3*C3+D3 and B5*C5+D5. The one in the middle is B4*C4, so it does not match"
    parts = [text(320, 40, "One formula is different", size=26, bold=True)]
    for k, (n, f) in enumerate((("E3", "=B3*C3+D3"), ("E4", "=B4*C4"), ("E5", "=B5*C5+D5"))):
        y = 72 + k * 104
        parts += [text(70, y + 52, n, size=25, bold=True), *cellbox(110, y, 300, 82, f, "", RED if k == 1 else WHITE_BOX, size=31, mono=True, tri=k == 1), text(430, y + 52, "no ironing ✗" if k == 1 else "the same ✓", size=25, bold=True, anchor="start")]
    parts += banner("Excel compares each formula with its neighbours")
    write("inconsistent-formula.svg", svg(alt, parts))

    # L3, 3. Omits
    alt = "The total adds up only the first four numbers. The fifth number is next to the range but outside it"
    parts = [text(320, 40, "The range stops too soon", size=26, bold=True)]
    for k, v in enumerate(("14", "18", "26", "28", "12")):
        parts += [text(116, 100 + k * 50, f"E{k + 2}", size=22, bold=True, anchor="end"), *cellbox(130, 68 + k * 50, 140, 50, v, "", RED if k == 4 else WHITE_BOX, size=27)]
    parts += ['<rect x="127" y="65" width="146" height="206" fill="none" stroke="#1d4ed8" stroke-width="5"/>', text(300, 170, "=SUM(E2:E5)", size=29, bold=True, mono=True, anchor="start"), text(300, 204, "only these four", size=24, anchor="start"), text(300, 302, "12 is outside!", size=26, bold=True, anchor="start", fill=red),
              text(116, 366, "E7", size=22, bold=True, anchor="end"), *cellbox(130, 332, 140, 54, "86", "", AMBER, size=29, tri=True), text(300, 368, "It should be 98", size=26, bold=True, anchor="start"), *banner("Update the range to E2:E6")]
    write("total-misses-a-cell.svg", svg(alt, parts))

    # L3, 4. Fix or ignore
    alt = "A green triangle leads to a question: is the formula right? If yes, choose Ignore Error. If no, fix it"
    parts = [text(320, 40, "Read the formula first", size=26, bold=True), *cellbox(255, 62, 130, 60, "13", "", WHITE_BOX, size=30, tri=True), arrow("M320 128V160", width=5), box(150, 170, 340, 76, BLUE, rx=14, sw=3), text(320, 217, "Is the formula right?", size=27, bold=True), arrow("M240 252L170 296", width=5), arrow("M400 252L470 296", width=5),
             text(150, 276, "yes", size=25, bold=True), text(488, 276, "no", size=25, bold=True), box(30, 306, 270, 82, GREEN, rx=12, sw=2), text(165, 356, "Ignore Error", size=28, bold=True), box(340, 306, 270, 82, AMBER, rx=12, sw=2), text(475, 356, "Fix it", size=28, bold=True), *banner("A triangle is a warning, not always a mistake")]
    write("fix-it-or-ignore-it.svg", svg(alt, parts))

    # L3, 5. What Excel checks
    alt = "Excel checks for text numbers, different neighbours, short totals and error codes. It does not see a typed number over a formula, a wrong price or a wrong cell"
    parts = [text(320, 40, "What do the triangles find?", size=26, bold=True)]
    for x, col, h, rows in ((20, GREEN, "✓ Excel sees", ("numbers as text", "a different formula", "a total too short", "error codes")), (330, RED, "✗ Excel does not see", ("a typed number", "over a formula", "a wrong price", "the wrong cell"))):
        parts += [box(x, 62, 290, 322, col, rx=12, sw=2), text(x + 145, 106, h, size=25, bold=True), *[text(x + 145, 168 + k * 58 - (18 if x == 330 and k == 1 else 0), r, size=25) for k, r in enumerate(rows)]]
    parts += banner("No triangle does not mean no mistake")
    write("what-excel-checks.svg", svg(alt, parts))

    # L4, 1. The box
    alt = "You change a number at the top of a long sheet. The Watch Window shows the total in D20, far down the same sheet, and its new value"
    parts = [text(320, 40, "See a cell that is far away", size=26, bold=True), *tbl(30, 66, [90, 90], [["Order", "Kilos"], ["921", "10"], ["922", "4"], ["923", "2"]], h=44, size=22, plain=True, hot=[(1, 1)]), text(120, 274, "...", size=36, bold=True), text(120, 322, "D20 is down here", size=22), arrow("M120 334V372", width=5),
             f'<rect x="250" y="84" width="370" height="200" rx="6" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>', text(268, 116, "Watch Window", size=23, bold=True, anchor="start"), f'<path d="M250 130h370" stroke="{INK}" stroke-width="2"/>',
             text(268, 164, "Cell", size=21, anchor="start"), text(350, 164, "Value", size=21, anchor="start"), text(452, 164, "Formula", size=21, anchor="start"), text(268, 210, "D20", size=24, bold=True, anchor="start"), box(342, 182, 96, 42, AMBER, rx=6, sw=2), text(390, 211, "182.5", size=24, bold=True), text(446, 210, "=SUM(D2:D19)", size=20, mono=True, anchor="start"),
             text(435, 324, "You type at the top", size=23), text(435, 354, "and see the total change", size=23), *banner("The box stays in view")]
    write("watch-window-box.svg", svg(alt, parts))

    # L4, 2. Two sheets
    alt = "You type on the Prices sheet. The Watch Window shows the total on the Orders sheet at the same time"
    parts = [text(320, 40, "Watch a cell on another sheet", size=26, bold=True), box(20, 70, 260, 300, BLUE, rx=10, sw=2), text(150, 108, "Prices sheet", size=25, bold=True), *tbl(55, 136, [100, 90], [["Wash", "Price"], ["Cold", "3"], ["Hot", "5"]], h=50, size=24, plain=True, hot=[(2, 1)]), text(150, 336, "you are here", size=23),
             arrow("M288 220H346", width=6), f'<rect x="356" y="120" width="264" height="200" rx="6" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>', text(374, 154, "Watch Window", size=23, bold=True, anchor="start"), f'<path d="M356 168h264" stroke="{INK}" stroke-width="2"/>', text(374, 206, "Sheet: Orders", size=23, anchor="start"), text(374, 242, "Cell: D6", size=23, anchor="start"),
             box(370, 258, 150, 46, AMBER, rx=6, sw=2), text(445, 290, "91", size=29, bold=True), *banner("Change a price here, see the total there")]
    write("watch-another-sheet.svg", svg(alt, parts))

    # L4, 3. Names
    alt = "Two lines in a Watch Window. The first says only D8. The second says Big_total, D8, so you know what it is"
    parts = [text(320, 40, "A name tells you what it is", size=26, bold=True)]
    for y, col, n, say in ((80, GREY_BOX, "", "What is D8?"), (240, GREEN, "Big_total", "Now it is clear ✓")):
        parts += [box(20, y, 600, 136, col, rx=12, sw=2), box(40, y + 22, 240, 50, WHITE_BOX, rx=4, sw=2), text(160, y + 56, n or "(no name)", size=26, bold=bool(n)), box(290, y + 22, 120, 50, WHITE_BOX, rx=4, sw=2), text(350, y + 56, "D8", size=26, bold=True), box(420, y + 22, 180, 50, WHITE_BOX, rx=4, sw=2), text(510, y + 56, "86", size=26, bold=True), text(320, y + 112, say, size=25, bold=True)]
    parts += banner("Name the cells that matter")
    write("watch-with-a-name.svg", svg(alt, parts))

    # L5, 1. The loop
    alt = "The total in B10 adds up B2 to B10, so it needs its own answer. The right range stops at B9"
    parts = [text(320, 40, "A total must not add itself", size=26, bold=True)]
    for x, col, f, v, end, say in ((20, RED, "=SUM(B2:B10)", "0", 5, "✗ B10 needs B10"), (330, GREEN, "=SUM(B2:B9)", "40", 4, "✓ stops at B9")):
        parts += [box(x, 62, 290, 326, col, rx=12, sw=2), text(x + 145, 100, f, size=27, bold=True, mono=True)]
        for k, (n, c) in enumerate((("B2", "4"), ("B3", "6"), ("...", "..."), ("B9", "5"), ("B10", v))):
            parts += [text(x + 90, 145 + k * 42, n, size=22, bold=True, anchor="end"), *cellbox(x + 104, 118 + k * 42, 110, 42, c, "", AMBER if k == 4 else WHITE_BOX, size=24)]
        parts += [f'<rect x="{x + 101}" y="115" width="116" height="{end * 42 + 6}" fill="none" stroke="#1d4ed8" stroke-width="5"/>', text(x + 145, 366, say, size=25, bold=True)]
    parts += banner("The range must end above the total")
    write("total-uses-itself.svg", svg(alt, parts))

    # L5, 2. Indirect
    alt = "Profit needs Bonus, and Bonus needs Profit. The arrows make a circle"
    parts = [text(320, 40, "Which one comes first?", size=26, bold=True), box(30, 170, 210, 110, BLUE, rx=14, sw=3), text(135, 216, "Profit (B5)", size=27, bold=True), text(135, 256, "=B2-B3-B4", size=26, bold=True, mono=True), box(400, 170, 210, 110, AMBER, rx=14, sw=3), text(505, 216, "Bonus (B4)", size=27, bold=True), text(505, 256, "=B5*10%", size=26, bold=True, mono=True),
             arrow("M150 162C200 70 430 70 486 158", color=red, width=6), arrow("M490 288C430 380 200 380 154 294", color=red, width=6), text(320, 132, "B4 needs B5", size=24, bold=True), text(320, 330, "B5 needs B4", size=24, bold=True), *banner("Excel cannot finish this. Break the circle.")]
    write("indirect-loop.svg", svg(alt, parts))

    # L5, 3. Iterative calculation
    alt = "With iterative calculation off, Excel warns you about a loop. With it on, there is no warning, and a mistake can hide"
    parts = [text(320, 40, "Iterative calculation", size=26, bold=True)]
    for x, col, h, a, b, c in ((20, GREEN, "Off", "Excel finds a loop", "and warns you", "✓ you can fix it"), (330, RED, "On", "Excel repeats the loop", "and says nothing", "✗ a mistake can hide")):
        parts += [box(x, 62, 290, 322, col, rx=12, sw=2), text(x + 145, 122, h, size=38, bold=True), text(x + 145, 190, a, size=25), text(x + 145, 224, b, size=25), arrow(f"M{x + 145} 244V288", width=6), text(x + 145, 336, c, size=26, bold=True)]
    parts += banner("Leave it off for normal work")
    write("iterative-calculation-off.svg", svg(alt, parts))


def split_bar(x, y, w, h, part, a, b):
    """A bar in two parts: the loan (blue) and the interest (amber). part: the width of the interest."""
    return [f'<rect x="{x}" y="{y}" width="{w - part}" height="{h}" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="2"/><rect x="{x + w - part}" y="{y}" width="{part}" height="{h}" fill="#fde68a" stroke="{AMBER[1]}" stroke-width="2"/>',
            text(x + (w - part) / 2, y + h / 2 + 9, a, size=26, bold=True), text(x + w - part / 2, y + h / 2 + 8, b, size=22, bold=True)]


def section_6():
    # Course page picture
    alt = "Five bars, one for each year of a loan. Each bar is lower than the one before. Above them is the formula =PMT(6%/12,5*12,-18000)"
    parts = [box(30, 20, 420, 54, BLUE, rx=10, sw=2), text(240, 55, "=PMT(6%/12,5*12,-18000)", size=25, bold=True, mono=True)]
    for k, v in enumerate((190, 156, 120, 82, 42)):
        parts.append(f'<rect x="{50 + k * 80}" y="{286 - v}" width="62" height="{v}" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="3"/>')
    parts += [f'<path d="M36 286H446" stroke="{INK}" stroke-width="4"/>', text(240, 322, "What you still owe gets smaller", size=24, bold=True)]
    write("section-6-money-and-forecasts.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. PMT
    alt = "The formula =PMT(B2/12,B3*12,B1) in three parts: the rate for one month, the number of monthly payments, and the loan"
    parts = [text(320, 40, "Rate, payments, loan", size=26, bold=True), *flow("=PMT(B2/12,B3*12,B1)", [("B2/12", "the rate for", "one month"), ("B3*12", "how many", "payments"), ("B1", "the loan", "")])]
    for k, t in enumerate(("6% ÷ 12", "5 × 12 = 60", "18,000")):
        parts += [arrow(f"M{116 + k * 204} 276V310", width=5), box(20 + k * 204, 318, 192, 58, WHITE_BOX, rx=8, sw=2), text(116 + k * 204, 356, t, size=25, bold=True)]
    write("pmt-three-parts.svg", svg(alt, parts + banner("One payment is 347.99 a month")))

    # L1, 2. The minus
    alt = "With B1 in the formula, the payment is -347.99. With -B1, the payment is 347.99"
    parts = [text(320, 40, "Money in is +, money out is -", size=26, bold=True)]
    for y, col, f, a, t in ((64, AMBER, "=PMT(B2/12,B3*12,B1)", "-347.99", "You pay, so it is negative"), (234, GREEN, "=PMT(B2/12,B3*12,-B1)", "347.99", "Easier to use")):
        parts += [box(20, y, 600, 154, col, rx=12, sw=2), text(320, y + 44, f, size=27, bold=True, mono=True), arrow(f"M320 {y + 56}V{y + 78}", width=4), text(320, y + 112, a, size=33, bold=True), text(320, y + 142, t, size=22)]
    write("pmt-minus-sign.svg", svg(alt, parts + banner("Put the minus before the loan")))

    # L1, 3. Match the time
    alt = "Monthly rate with months is right. Yearly rate with years is right. Yearly rate with months is wrong"
    parts = [text(320, 40, "The two parts must match", size=26, bold=True)]
    for k, (a, b, col, c, d) in enumerate((("B2/12", "B3*12", GREEN, "✓ both monthly", "347.99 a month"), ("B2", "B3", GREEN, "✓ both yearly", "4,273.14 a year"), ("B2", "B3*12", RED, "✗ mixed up", "1,113.76 is wrong"))):
        y = 62 + k * 112
        parts += [box(20, y, 600, 98, col, rx=12, sw=2), box(36, y + 22, 122, 54, WHITE_BOX, rx=8, sw=2), text(97, y + 58, a, size=26, bold=True, mono=True), box(172, y + 22, 122, 54, WHITE_BOX, rx=8, sw=2), text(233, y + 58, b, size=26, bold=True, mono=True), text(314, y + 44, c, size=26, bold=True, anchor="start"), text(314, y + 76, d, size=24, anchor="start")]
    write("pmt-match-the-time.svg", svg(alt, parts + banner("Excel does not warn you about a mix")))

    # L1, 4. Interest
    alt = "A long bar of 20,879.43 is all the payments. It has two parts: the loan of 18,000 and the interest of 2,879.43"
    parts = [text(320, 40, "You pay back more than you borrow", size=26, bold=True), text(320, 98, "All the payments: 20,879.43", size=26, bold=True), f'<path d="M22 126V112H618V126" fill="none" stroke="{LINE}" stroke-width="4"/>', *split_bar(22, 134, 596, 100, 82, "Loan: 18,000.00", ""),
             arrow("M577 296V242", width=5), text(618, 324, "Interest: 2,879.43", size=26, bold=True, anchor="end"), text(320, 376, "payment × 60 months - loan", size=25)]
    write("pmt-total-interest.svg", svg(alt, parts + banner("Total paid - loan = interest")))

    # L2, 1. NPER
    alt = "The formula =NPER(B2/12,-B3,B1) in three parts: the rate for one month, the payment with a minus, and the loan"
    parts = [text(320, 40, "Rate, payment, loan", size=26, bold=True), *flow("=NPER(B2/12,-B3,B1)", [("B2/12", "the rate for", "one month"), ("-B3", "you pay:", "money out"), ("B1", "you get:", "money in")])]
    for k, t in enumerate(("6% ÷ 12", "-450", "18,000")):
        parts += [arrow(f"M{116 + k * 204} 276V310", width=5), box(20 + k * 204, 318, 192, 58, WHITE_BOX, rx=8, sw=2), text(116 + k * 204, 356, t, size=25, bold=True)]
    write("nper-three-parts.svg", svg(alt, parts + banner("The answer is 44.74 months")))

    # L2, 2. Round up
    alt = "After payment 44 there is still money to pay. Payment 45 is smaller, and then the loan is finished. 44.74 rounds up to 45"
    parts = [text(320, 40, "One more small payment", size=26, bold=True)]
    for k, (n, h, t) in enumerate((("42", 180, "450"), ("43", 180, "450"), ("44", 180, "450"), ("45", 133, "less"))):
        x = 50 + k * 142
        parts += [f'<rect x="{x}" y="{290 - h}" width="112" height="{h}" fill="{(GREEN if k == 3 else BLUE)[0]}" stroke="{(GREEN if k == 3 else BLUE)[1]}" stroke-width="3"/>', text(x + 56, 290 - h / 2 + 10, t, size=28, bold=True), text(x + 56, 326, n, size=26, bold=True)]
    parts += [f'<path d="M30 290H610" stroke="{INK}" stroke-width="4"/>', text(320, 368, "Number of the payment", size=22)]
    write("nper-round-up.svg", svg(alt, parts + banner("44.74 months means 45 payments")))

    # L2, 3. Savings
    alt = "Coins grow from 0 to 4,000 in 16 months. The present value is 0 and the future value is 4,000"
    parts = [text(320, 40, "Start with 0, end with 4,000", size=26, bold=True)]
    for k, n in enumerate((0, 2, 4, 6, 8)):
        x = 80 + k * 120
        parts += [f'<ellipse cx="{x}" cy="{296 - c * 22}" rx="42" ry="14" fill="#fde68a" stroke="{AMBER[1]}" stroke-width="3"/>' for c in range(n)]
    parts += [f'<path d="M24 316H616" stroke="{INK}" stroke-width="4"/>', text(80, 296, "0", size=34, bold=True), text(80, 346, "start", size=24), text(560, 110, "4,000", size=30, bold=True), text(560, 346, "16 months", size=24), text(320, 384, "250 goes in every month", size=24)]
    write("nper-save-for-a-goal.svg", svg(alt, parts + banner("=NPER(3%/12,-250,0,4000)")))

    # L2, 4. PMT or NPER
    alt = "Do you know how long? PMT tells you how much. Do you know how much? NPER tells you how long"
    parts = [text(320, 40, "Which one do you need?", size=26, bold=True)]
    for x, col, q, v, name, a, r in ((20, BLUE, "You know the time", "5 years", "PMT", "How much?", "347.99 a month"), (330, AMBER, "You know the payment", "450 a month", "NPER", "How long?", "45 months")):
        parts += [box(x, 62, 290, 322, col, rx=12, sw=2), text(x + 145, 104, q, size=25, bold=True), text(x + 145, 140, v, size=25), arrow(f"M{x + 145} 154V188", width=5), box(x + 50, 198, 190, 66, WHITE_BOX, rx=10, sw=2), text(x + 145, 244, name, size=36, bold=True, mono=True), arrow(f"M{x + 145} 270V302", width=5), text(x + 145, 334, a, size=25), text(x + 145, 368, r, size=26, bold=True)]
    write("pmt-or-nper.svg", svg(alt, parts + banner("Use one to check the other")))

    # L3, 1. Three plans
    alt = "Three bars show how long each plan takes: plan A 52 months, plan B 46 months, plan C 41 months. A line shows the limit of 48 months. Only plan A goes over it"
    parts = [text(320, 40, "How long does each plan take?", size=26, bold=True)]
    for k, (n, m, p) in enumerate((("A", 52, "400 a month"), ("B", 46, "440 a month"), ("C", 41, "480 a month"))):
        y = 112 + k * 88; col = RED if m > 48 else GREEN
        parts += [text(44, y + 42, n, size=32, bold=True), f'<rect x="76" y="{y}" width="{m * 9.6:.0f}" height="62" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>', text(94, y + 40, p, size=24, anchor="start"), text(76 + 41 * 9.6 - 12, y + 41, f"{m} months", size=26, bold=True, anchor="end")]
    x = 76 + 48 * 9.6
    parts += [f'<path d="M{x:.0f} 98V376" stroke="{INK}" stroke-width="4" stroke-dasharray="10 7"/>', text(round(x), 84, "limit: 48 months", size=23, bold=True)]
    write("forecast-three-plans.svg", svg(alt, parts + banner("Plan A goes over the limit")))

    # L3, 2. AND
    alt = "Plan A is cheap enough but too long, so No. Plan B passes both tests, so Yes. Plan C is short enough but costs too much, so No"
    parts = [text(320, 40, "A plan must pass both tests", size=26, bold=True), text(230, 90, "450 or less", size=21, bold=True), text(412, 90, "48 months or less", size=21, bold=True), text(566, 90, "OK?", size=23, bold=True)]
    for k, (n, a, ag, b, bg, r) in enumerate((("A", "400", True, "52", False, "No"), ("B", "440", True, "46", True, "Yes"), ("C", "480", False, "41", True, "No"))):
        y = 106 + k * 94
        parts += [box(20, y, 600, 82, GREEN if r == "Yes" else GREY_BOX, rx=10, sw=2), text(86, y + 53, "Plan " + n, size=27, bold=True)]
        for x, v, g in ((236, a, ag), (406, b, bg)):
            parts += [f'<rect x="{x - 66}" y="{y + 14}" width="132" height="54" rx="8" fill="{(GREEN if g else RED)[0]}" stroke="{(GREEN if g else RED)[1]}" stroke-width="2"/>', text(x, y + 51, ("✓ " if g else "✗ ") + v, size=27, bold=True)]
        parts.append(text(566, y + 53, r, size=30, bold=True))
    write("forecast-and-two-tests.svg", svg(alt, parts + banner("AND needs two green answers")))

    # L3, 3. Never
    alt = "The interest is 450, but the payment is 440. The loan grows from 18,000 to 18,010 in the first month, and then it keeps growing"
    parts = [text(320, 40, "The payment is too small", size=26, bold=True), text(96, 116, "Interest", size=25, bold=True, anchor="middle"), f'<rect x="170" y="76" width="450" height="64" fill="#fde68a" stroke="{AMBER[1]}" stroke-width="3"/>', text(395, 118, "450", size=30, bold=True),
             text(96, 200, "Payment", size=25, bold=True), f'<rect x="170" y="160" width="420" height="64" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="3"/>', text(380, 202, "440", size=30, bold=True), f'<rect x="590" y="160" width="30" height="64" fill="none" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="6 5"/>', text(620, 256, "10 is not paid", size=23, bold=True, anchor="end")]
    for k, (t, v) in enumerate((("Start", "18,000.00"), ("Month 1", "18,010.00"), ("Month 2", "18,020.25"))):
        parts += [box(20 + k * 212, 280, 176, 100, RED if k else GREY_BOX, rx=10, sw=2), text(108 + k * 212, 316, t, size=23), text(108 + k * 212, 356, v, size=28, bold=True)] + ([arrow(f"M{200 + (k - 1) * 212} 330H{226 + (k - 1) * 212}", width=5)] if k else [])
    write("nper-never-ends.svg", svg(alt, parts + banner("The loan grows, so it never ends", col=RED)))

    # L3, 4. One formula
    alt = "The formula has three layers. NPER gives the months, AND joins the two tests, and IF shows Yes or No"
    parts = [text(320, 40, "Read it from the inside", size=26, bold=True), box(20, 62, 600, 322, BLUE, rx=14, sw=3), text(44, 104, "3  IF", size=30, bold=True, mono=True, anchor="start"), text(596, 104, "shows Yes or No", size=24, anchor="end"),
             box(50, 124, 540, 240, GREEN, rx=14, sw=3), text(74, 166, "2  AND", size=30, bold=True, mono=True, anchor="start"), text(566, 166, "are both tests true?", size=24, anchor="end"), box(74, 186, 492, 58, WHITE_BOX, rx=8, sw=2), text(320, 224, "C2<=$H$3", size=26, bold=True, mono=True),
             box(74, 258, 492, 88, AMBER, rx=8, sw=2), text(94, 296, "1  NPER", size=30, bold=True, mono=True, anchor="start"), text(546, 296, "gives the months", size=24, anchor="end"), text(320, 332, "is it <=$H$4?", size=24)]
    write("forecast-one-formula.svg", svg(alt, parts + banner("NPER first, then AND, then IF")))

    # L4, 1. One payment
    alt = "The payment of 205.28 splits into 9.00 interest and 196.28 loan repaid. The loan goes from 1,200.00 to 1,003.72"
    parts = [text(320, 40, "One payment has two parts", size=26, bold=True), box(210, 60, 220, 72, WHITE_BOX, rx=10, sw=3), text(320, 90, "Payment", size=22), text(320, 122, "205.28", size=30, bold=True), arrow("M250 138L170 172", width=6), arrow("M390 138L470 172", width=6),
             box(40, 182, 250, 76, AMBER, rx=10, sw=2), text(165, 213, "Interest", size=23), text(165, 246, "9.00", size=30, bold=True), box(350, 182, 250, 76, GREEN, rx=10, sw=2), text(475, 213, "Loan repaid", size=23), text(475, 246, "196.28", size=30, bold=True), text(165, 288, "for the bank", size=22), arrow("M475 262V310", width=6),
             box(40, 318, 200, 72, BLUE, rx=10, sw=2), text(140, 348, "Start", size=22), text(140, 380, "1,200.00", size=28, bold=True), text(308, 356, "- 196.28", size=25, bold=True), arrow("M246 374H372", width=5), box(380, 318, 220, 72, BLUE, rx=10, sw=2), text(490, 348, "End", size=22), text(490, 380, "1,003.72", size=28, bold=True)]
    write("loan-table-one-payment.svg", svg(alt, parts + banner("Only the green part makes the loan smaller", y=406)))

    # L4, 2. The next row
    alt = "An arrow goes from the end balance of month 1, 1,003.72, to the start of month 2"
    ws = [84, 122, 108, 140, 122]
    parts = [text(320, 40, "The end is the next start", size=26, bold=True), *tbl(32, 76, ws, [["Month", "Start", "Interest", "Repaid", "End"], ["1", "1,200.00", "9.00", "196.28", "1,003.72"]], h=56, size=24, plain=True, hot=[(1, 4)]), *tbl(32, 258, ws, [["2", "1,003.72", "7.53", "197.75", "805.96"]], h=56, size=24, plain=True, bare=True, hot=[(0, 1)]),
             arrow("M546 192V224H180V250", width=6), text(364, 214, "B3: =E2", size=25, bold=True, mono=True), text(320, 362, "Then every row works in the same way", size=24)]
    write("loan-table-next-row.svg", svg(alt, parts + banner("Fill the row down to the last month")))

    # L4, 3. The two parts
    alt = "Six bars of the same height, one for each month. The interest part at the top gets smaller and the loan repaid gets bigger. The size of the interest is drawn bigger than it really is"
    parts = [text(320, 40, "Same payment, different parts", size=26, bold=True)]
    for k, (a, h) in enumerate((("9.00", 126), ("7.53", 105), ("6.04", 85), ("4.55", 64), ("3.04", 43), ("1.53", 30))):
        x = 30 + k * 99
        parts += [f'<rect x="{x}" y="68" width="82" height="{h}" fill="#fde68a" stroke="{AMBER[1]}" stroke-width="2"/><rect x="{x}" y="{68 + h}" width="82" height="{250 - h}" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="2"/>', text(x + 41, 68 + h / 2 + 8, a, size=22, bold=True), text(x + 41, 344, str(k + 1), size=24, bold=True)]
    parts += [box(40, 360, 26, 26, AMBER, rx=4, sw=2), text(76, 381, "Interest (not to scale)", size=22, anchor="start"), box(380, 360, 26, 26, GREEN, rx=4, sw=2), text(416, 381, "Loan repaid", size=22, anchor="start")]
    write("loan-table-two-parts.svg", svg(alt, parts + banner("You owe less, so the interest gets smaller")))

    # L4, 4. Checks
    alt = "Two checks. The last end balance is 0.00. The sum of the interest column is 31.70, the same as payment times months minus loan"
    parts = [text(320, 40, "Two quick checks", size=26, bold=True), box(20, 64, 600, 118, GREEN, rx=12, sw=2), text(46, 132, "1", size=40, bold=True, anchor="start"), text(96, 114, "The last end balance", size=26, bold=True, anchor="start"), text(96, 150, "E7 must be 0", size=24, anchor="start"), text(590, 136, "✓ 0.00", size=36, bold=True, anchor="end"),
             box(20, 200, 600, 184, GREEN, rx=12, sw=2), text(46, 300, "2", size=40, bold=True, anchor="start"), text(96, 238, "The total interest", size=26, bold=True, anchor="start"), text(96, 290, "=SUM(C2:C7)", size=27, bold=True, mono=True, anchor="start"), text(590, 290, "31.70", size=32, bold=True, anchor="end"), text(96, 346, "=H3*H4-H1", size=27, bold=True, mono=True, anchor="start"), text(590, 346, "✓ 31.70", size=32, bold=True, anchor="end")]
    write("loan-table-check.svg", svg(alt, parts + banner("If one is wrong, look for a mistake")))


def section_6b():
    # L5, 1. Three scenarios
    alt = "Three cards: Quiet month with 40 dogs at 28, Normal month with 60 dogs at 30, and Busy month with 80 dogs at 32. All three fill the same two cells, B11 and B12"
    parts = [text(320, 40, "Three scenarios, two cells", size=26, bold=True)]
    for k, (n, d, p, col) in enumerate((("Quiet month", "40", "28", BLUE), ("Normal month", "60", "30", GREEN), ("Busy month", "80", "32", AMBER))):
        x = 20 + k * 204
        parts += [box(x, 62, 192, 172, col, rx=12, sw=2), text(x + 96, 100, n, size=25, bold=True), text(x + 96, 156, f"{d} dogs", size=28, bold=True), text(x + 96, 204, f"{p} each", size=28, bold=True)]
    parts += [arrow("M116 240L236 284", width=5), arrow("M320 240V282", width=5), arrow("M524 240L404 284", width=5),
              *tbl(150, 292, [220, 120], [["B11: Dogs", "60"], ["B12: Price", "30"]], h=48, size=25, plain=True, bare=True, hot=[(0, 1), (1, 1)])]
    write("scenario-three-months.svg", svg(alt, parts + banner("One scenario at a time fills the cells")))

    # L5, 2. Show
    alt = "The Scenario Manager has a list: Normal month and Quiet month. Show puts 40 and 28 in the cells B11 and B12, and B14 changes to -127.99"
    parts = [text(320, 40, "Show fills the cells for you", size=26, bold=True), f'<rect x="20" y="70" width="270" height="300" rx="6" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>', text(155, 106, "Scenario Manager", size=24, bold=True), f'<path d="M20 122h270" stroke="{INK}" stroke-width="2"/>',
             text(44, 164, "Normal month", size=25, anchor="start"), f'<rect x="32" y="182" width="246" height="44" fill="#bfdbfe"/>', text(44, 213, "Quiet month", size=25, bold=True, anchor="start"), box(86, 288, 140, 54, WHITE_BOX, rx=8, sw=3), text(156, 324, "Show", size=27, bold=True),
             arrow("M236 315H352", width=6), *tbl(362, 110, [140, 116], [["B11", "40"], ["B12", "28"]], h=54, size=27, plain=True, bare=True, hot=[(0, 1), (1, 1)]), arrow("M560 224V262", width=5), *tbl(362, 268, [116, 140], [["B14", "-127.99"]], h=62, size=29, plain=True, bare=True), text(490, 366, "Money left", size=23)]
    write("scenario-show.svg", svg(alt, parts + banner("The old numbers in B11 and B12 are gone")))

    # L5, 3. The summary
    alt = "A scenario summary. The changing cells B11 and B12 and the result B14 are in rows, and each scenario has its own column: -127.99, 552.01 and 1,312.01"
    parts = [text(320, 40, "All the scenarios in one report", size=26, bold=True), *tbl(20, 76, [120, 160, 160, 160], [["", "Quiet month", "Normal month", "Busy month"]], h=56, size=20, plain=True), text(24, 160, "Changing cells", size=22, bold=True, anchor="start"),
             *tbl(20, 172, [120, 160, 160, 160], [["$B$11", "40", "60", "80"], ["$B$12", "28", "30", "32"]], h=50, size=25, plain=True, bare=True), text(24, 302, "Result cell", size=22, bold=True, anchor="start"), *tbl(20, 314, [120, 160, 160, 160], [["$B$14", "-127.99", "552.01", "1,312.01"]], h=58, size=27, plain=True, bare=True, hot=[(0, 1), (0, 2), (0, 3)])]
    write("scenario-summary-report.svg", svg(alt, parts + banner("It holds typed numbers, so it does not update")))

    # L5, 4. Names
    alt = "Two summaries. The first shows $B$11 and $B$14. The second shows the names Dogs and Money_left, so it is easy to read"
    parts = [text(320, 40, "Name the cells first", size=26, bold=True)]
    for y, col, a, b, say in ((64, GREY_BOX, "$B$11", "$B$14", "What is this?"), (232, GREEN, "Dogs", "Money_left", "Now it is clear ✓")):
        parts += [box(20, y, 600, 154, col, rx=12, sw=2), *tbl(40, y + 18, [190, 130], [[a, "60"], [b, "552.01"]], h=58, size=26, plain=True, bare=True), text(490, y + 86, say, size=26, bold=True)]
    write("scenario-names.svg", svg(alt, parts + banner("Use the Name Box, then make the summary")))

    # L6, 1. One input
    alt = "Four rates in a column. Excel puts each one in B6, reads the payment and writes it beside the rate: 339.68, 347.99, 356.42 and 364.98"
    parts = [text(320, 40, "Every rate takes a turn in B6", size=26, bold=True), *tbl(20, 80, [110, 150], [["", "=B8"], ["5%", "339.68"], ["6%", "347.99"], ["7%", "356.42"], ["8%", "364.98"]], h=58, size=27, plain=True, bare=True, hot=[(2, 0), (2, 1)]),
             box(400, 84, 220, 86, AMBER, rx=10, sw=2), text(510, 118, "Yearly rate, B6", size=23), text(510, 154, "6%", size=30, bold=True), arrow("M510 176V226", width=6), box(400, 234, 220, 86, BLUE, rx=10, sw=2), text(510, 268, "Payment, B8", size=23), text(510, 304, "347.99", size=30, bold=True),
             arrow("M290 210C330 130 350 128 392 128", width=5), arrow("M392 278C340 278 320 262 290 236", width=5)]
    write("data-table-one-input.svg", svg(alt, parts + banner("Column input cell: B6")))

    # L6, 2. Two inputs
    alt = "A table with years along the top and rates down the side. The corner holds =B8. The years go to B7, the row input cell, and the rates go to B6, the column input cell"
    parts = [text(320, 36, "Two inputs, nine answers", size=26, bold=True), box(196, 54, 424, 46, AMBER, rx=8, sw=2), text(408, 86, "Years: row input cell B7", size=25, bold=True), *tbl(82, 110, [114, 141, 141, 142], [["=B8", "3", "4", "5"], ["5%", "539.48", "414.53", "339.68"], ["6%", "547.59", "422.73", "347.99"], ["7%", "555.79", "431.03", "356.42"]], h=60, size=26, plain=True, bare=True, hot=[(0, 0)]),
             box(20, 170, 52, 180, BLUE, rx=8, sw=2), f'<text x="54" y="260" font-size="25" font-weight="700" text-anchor="middle" fill="{INK}" transform="rotate(-90 54 260)">Rates</text>', text(320, 386, "Rates: column input cell B6", size=25, bold=True)]
    write("data-table-two-inputs.svg", svg(alt, parts + banner("The corner holds the formula")))

    # L6, 3. All together
    alt = "You cannot change one answer in a Data Table. When you select all nine answers and press Delete, they all go"
    nine = [["539.48", "414.53", "339.68"], ["547.59", "422.73", "347.99"], ["555.79", "431.03", "356.42"]]
    parts = [text(320, 40, "All the answers, or none", size=26, bold=True)]
    for x, col, t, hot, say in ((20, RED, "One answer", [(1, 1)], "✗ Excel says no"), (330, GREEN, "All nine", [(r, c) for r in range(3) for c in range(3)], "✓ press Delete")):
        parts += [box(x, 62, 290, 322, col, rx=12, sw=2), text(x + 145, 106, t, size=27, bold=True), *tbl(x + 13, 130, [88, 88, 88], nine, h=56, size=22, plain=True, bare=True, hot=hot), text(x + 145, 354, say, size=27, bold=True)]
    write("data-table-all-together.svg", svg(alt, parts + banner("Select all the answers first")))


def pvt(x, y, ws, rows, h=40, size=21, hot=(), indent=()):
    """A pivot table: a light blue heading row and grand total. indent: the numbers of the rows that sit under another row."""
    out = []
    for r, row in enumerate(rows):
        cx = x
        edge = r == 0 or row[0] == "Grand Total"
        for c, v in enumerate(row):
            out += [f'<rect x="{cx}" y="{y + r * h}" width="{ws[c]}" height="{h}" fill="{"#fde68a" if (r, c) in hot else "#ddebf7" if edge else "#ffffff"}" stroke="{EDGE}" stroke-width="1.5"/>',
                    text(cx + (ws[c] - 9 if c else 9 + (22 if r in indent else 0)), y + r * h + h / 2 + size * 0.35, v, size=size, bold=edge, anchor="end" if c else "start")]
            cx += ws[c]
    return out


def section_7():
    # Course page picture
    alt = "A long list of dates goes into a small pivot table with three months. Each month shows its sales and its share of the total"
    parts = [text(240, 38, "Many dates, three months", size=26, bold=True)]
    for k, d in enumerate(("04/09", "11/09", "19/09", "02/10", "10/10", "06/11")):
        parts.append(box(24, 62 + k * 41, 96, 34, (BLUE, BLUE, BLUE, AMBER, AMBER, GREEN)[k], rx=6, sw=2)); parts.append(text(72, 62 + k * 41 + 25, d, size=21))
    parts += [arrow("M130 184H176", width=6), *pvt(186, 92, [86, 86, 98], [["", "Sales", "Share"], ["Sep", "95", "20.79%"], ["Oct", "143", "31.29%"], ["Nov", "219", "47.92%"]], h=46, size=22)]
    write("section-7-expert-pivot-tables.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. Group by months
    alt = "Ten order dates go into three groups. The pivot table then has one row for each month: Sep 95, Oct 143 and Nov 219"
    parts = [text(320, 40, "Ten dates become three months", size=26, bold=True)]
    for k, (days, col) in enumerate(((("04/09", "11/09", "19/09"), BLUE), (("02/10", "10/10", "23/10", "31/10"), AMBER), (("06/11", "14/11", "27/11"), GREEN))):
        y = 66 + k * 108
        parts.append(box(20, y, 250, 96, col, rx=12, sw=2))
        for i, d in enumerate(days):
            parts.append(text(82 + (i % 2) * 126, y + 40 + (i // 2) * 36, d, size=23))
        parts.append(arrow(f"M278 {y + 48}H336", width=5))
    parts += pvt(346, 90, [150, 124], [["Row Labels", "Sales"], ["Sep", "95"], ["Oct", "143"], ["Nov", "219"], ["Grand Total", "457"]], h=54, size=23)
    write("group-dates-into-months.svg", svg(alt, parts + banner("Right-click a date > Group > Months")))

    # L1, 2. Months and years
    alt = "With only Months, January 2026 and January 2027 share one row that says 80. With Months and Years, January 2026 shows 45 and January 2027 shows 35"
    parts = [text(320, 40, "Whose January is it?", size=26, bold=True), box(20, 62, 290, 322, RED, rx=12, sw=2), text(165, 102, "Months only", size=25, bold=True), *pvt(48, 124, [130, 104], [["", "Sales"], ["Jan", "80"], ["Feb", "45"], ["Dec", "90"]], h=46, size=23, hot=[(1, 1)]),
             text(165, 346, "45 + 35 = 80 ✗", size=25, bold=True), box(330, 62, 290, 322, GREEN, rx=12, sw=2), text(475, 102, "Months and Years", size=25, bold=True),
             *pvt(358, 116, [130, 104], [["", "Sales"], ["2026", "125"], ["Jan", "45"], ["...", "..."], ["2027", "60"], ["Jan", "35"], ["...", "..."]], h=37, size=21, hot=[(2, 1), (5, 1)], indent=(2, 3, 5, 6))]
    write("group-months-and-years.svg", svg(alt, parts + banner("More than one year? Tick Years too")))

    # L1, 3. Numbers
    alt = "The Grouping box says Starting at 1, Ending at 20, By 5. The four groups are 1-5 with 6 orders, 6-10 with 3, 11-15 with 2 and 16-20 with 1"
    parts = [text(320, 40, "Groups of five", size=26, bold=True), f'<rect x="20" y="70" width="262" height="300" rx="6" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>', text(151, 108, "Grouping", size=25, bold=True), f'<path d="M20 126h262" stroke="{INK}" stroke-width="2"/>']
    for k, (a, b) in enumerate((("Starting at", "1"), ("Ending at", "20"), ("By", "5"))):
        parts += [text(38, 178 + k * 66, a, size=24, anchor="start"), box(186, 146 + k * 66, 78, 48, WHITE_BOX, rx=4, sw=2), text(225, 179 + k * 66, b, size=25, bold=True)]
    parts += [arrow("M292 220H346", width=6), *pvt(356, 82, [138, 126], [["Packs", "Orders"], ["1-5", "6"], ["6-10", "3"], ["11-15", "2"], ["16-20", "1"]], h=56, size=25)]
    write("group-numbers-by-five.svg", svg(alt, parts + banner("Half of the orders have 1 to 5 packs")))

    # L1, 4. Quarters
    alt = "Quarter 1 holds January, February and March and has sales of 210. Quarter 2 holds April, May and June and has sales of 298"
    parts = [text(320, 40, "Three months make a quarter", size=26, bold=True)]
    for x, col, q, ms, t in ((20, BLUE, "Quarter 1", (("Jan", "89"), ("Feb", "36"), ("Mar", "85")), "210"), (330, AMBER, "Quarter 2", (("Apr", "108"), ("May", "55"), ("Jun", "135")), "298")):
        parts += [box(x, 62, 290, 322, col, rx=12, sw=2), text(x + 145, 106, q, size=28, bold=True)]
        for k, (a, b) in enumerate(ms):
            parts += [box(x + 30, 126 + k * 60, 230, 50, WHITE_BOX, rx=8, sw=2), text(x + 50, 160 + k * 60, a, size=25, anchor="start"), text(x + 240, 160 + k * 60, b, size=25, anchor="end")]
        parts += [text(x + 145, 352, f"Sales: {t}", size=28, bold=True)]
    write("group-quarters-and-months.svg", svg(alt, parts + banner("Tick Months and Quarters together")))

    # L1, 5. A date that is text
    alt = "A list of dates. Real dates are on the right side of the cell. The date 31/06/2026 is on the left side, because June has 30 days, so Excel keeps it as text"
    parts = [text(320, 40, "Which one is not a date?", size=26, bold=True)]
    for k, d in enumerate(("Date", "31/07/2026", "08/08/2026", "31/06/2026", "22/08/2026", "05/09/2026")):
        bad = k == 3
        parts += [f'<rect x="30" y="{66 + k * 53}" width="256" height="53" fill="{"#fecaca" if bad else BAND if not k else "#ffffff"}" stroke="{EDGE}" stroke-width="2"/>', text(42 if bad or not k else 274, 101 + k * 53, d, size=25, bold=not k or bad, anchor="start" if bad or not k else "end")]
    parts += [box(340, 84, 280, 96, GREEN, rx=10, sw=2), text(480, 122, "Real dates sit", size=25, bold=True), text(480, 156, "on the right ✓", size=25, bold=True), arrow("M336 132H296", width=5),
              box(340, 206, 280, 128, RED, rx=10, sw=2), text(480, 244, "Text sits on the left ✗", size=25, bold=True), text(480, 280, "June has only", size=24), text(480, 312, "30 days", size=24), arrow("M336 260L296 254", width=5)]
    write("group-text-date.svg", svg(alt, parts + banner("One text date can stop all the grouping", col=RED)))

    # L2, 1. Show Values As
    alt = "The sales of 189, 88 and 180 make a grand total of 457. As percentages of the grand total they are 41.36%, 19.26% and 39.39%"
    parts = [text(320, 40, "One total, two ways to show it", size=26, bold=True), *pvt(40, 72, [200, 160, 200], [["Row Labels", "Sales", "Share"], ["Ankle", "189", "41.36%"], ["Knee", "88", "19.26%"], ["Sport", "180", "39.39%"], ["Grand Total", "457", "100.00%"]], h=50, size=25, hot=[(1, 2), (2, 2), (3, 2)])]
    x = 40
    for w, col, t in ((41.36, BLUE, "Ankle"), (19.26, AMBER, "Knee"), (39.38, GREEN, "Sport")):
        parts += [f'<rect x="{x:.0f}" y="338" width="{w * 5.6:.0f}" height="48" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>', text(x + w * 2.8, 370, t, size=24, bold=True)]
        x += w * 5.6
    write("show-values-as.svg", svg(alt, parts + banner("189 ÷ 457 = 41.36%")))

    # L2, 2. A custom name
    alt = "The heading Sum of Sales2 changes to Share of sales. The name Sales is not allowed, because the list has a field with that name"
    parts = [text(320, 40, "Give the value a clear name", size=26, bold=True), box(20, 78, 258, 76, GREY_BOX, rx=8, sw=2), text(149, 126, "Sum of Sales2", size=28, bold=True), arrow("M288 116H350", width=6), box(360, 78, 260, 76, GREEN, rx=8, sw=2), text(490, 126, "Share of sales ✓", size=28, bold=True),
             box(20, 206, 600, 170, RED, rx=12, sw=2), text(320, 250, "✗ Sales", size=30, bold=True), text(320, 298, "PivotTable field name already exists.", size=27), text(320, 346, "The list has a field called Sales", size=24)]
    write("custom-name.svg", svg(alt, parts + banner("Use a name that is not in the list")))

    # L2, 3. Running total
    alt = "Six bars get taller from January to June, because each bar adds its month to the months before. The bar for May is the first one over the line at 350"
    parts = [text(320, 40, "Add up as you go", size=26, bold=True)]
    acc = 0
    for k, (m, v) in enumerate((("Jan", 89), ("Feb", 36), ("Mar", 85), ("Apr", 108), ("May", 55), ("Jun", 135))):
        x, s = 34 + k * 98, 0.5
        parts += [f'<rect x="{x}" y="{346 - acc * s:.0f}" width="80" height="{acc * s:.0f}" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="2"/>'] if acc else []
        parts += [f'<rect x="{x}" y="{346 - (acc + v) * s:.0f}" width="80" height="{v * s:.0f}" fill="#fde68a" stroke="{AMBER[1]}" stroke-width="2"/>', text(x + 40, 338, str(acc + v), size=24, bold=True), text(x + 40, 376, m, size=24)]
        acc += v
    parts += [f'<path d="M24 346H616" stroke="{INK}" stroke-width="4"/>', f'<path d="M24 171H616" stroke="#b91c1c" stroke-width="4" stroke-dasharray="12 8"/>', text(30, 160, "350", size=25, bold=True, anchor="start", fill="#b91c1c")]
    write("running-total.svg", svg(alt, parts + banner("May is the first month over 350")))

    # L2, 4. Difference
    alt = "The sales of each month from September to November, with the change from the month before: nothing for Sep, 48 more in Oct and 76 more in Nov"
    parts = [text(320, 40, "Compare with the month before", size=26, bold=True)]
    for k, (m, v) in enumerate((("Sep", 95), ("Oct", 143), ("Nov", 219))):
        x = 40 + k * 210
        parts += [f'<rect x="{x}" y="{340 - v}" width="140" height="{v}" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="3"/>', text(x + 70, 340 - v / 2 + 10, str(v), size=29, bold=True), text(x + 70, 374, m, size=25)]
    parts += [f'<path d="M24 340H616" stroke="{INK}" stroke-width="4"/>', box(152, 128, 128, 50, AMBER, rx=8, sw=2), text(216, 163, "+48", size=28, bold=True), box(362, 60, 128, 50, AMBER, rx=8, sw=2), text(426, 95, "+76", size=28, bold=True), arrow("M110 238L172 186", width=5), arrow("M320 190L382 118", width=5)]
    write("difference-from.svg", svg(alt, parts + banner("The first month has nothing before it")))

    # L3, 1. Profit
    alt = "The Insert Calculated Field box has the name Profit and the formula =Sales-Costs. The pivot table gets a new column: Ankle 111, Knee 45 and Sport 106"
    parts = [text(320, 40, "A new field from two old ones", size=26, bold=True), f'<rect x="20" y="62" width="600" height="128" rx="6" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>', text(150, 104, "Name", size=25, anchor="end"), box(166, 74, 434, 44, WHITE_BOX, rx=4, sw=2), text(180, 105, "Profit", size=26, bold=True, anchor="start"),
             text(150, 162, "Formula", size=25, anchor="end"), box(166, 132, 434, 44, WHITE_BOX, rx=4, sw=2), text(180, 163, "=Sales-Costs", size=26, bold=True, mono=True, anchor="start"), arrow("M320 194V216", width=5),
             *pvt(70, 220, [190, 150, 160], [["Row Labels", "Sales", "Profit"], ["Ankle", "189", "111"], ["Knee", "88", "45"], ["Sport", "180", "106"]], h=43, size=24, hot=[(1, 2), (2, 2), (3, 2)])]
    write("calculated-field-profit.svg", svg(alt, parts + banner("The list itself does not change")))

    # L3, 2. Totals first
    alt = "For ankle socks, Excel first adds up the sales, 189, and the profit, 111. Then it divides 111 by 189 and shows 58.73%"
    parts = [text(320, 40, "Add first, divide second", size=26, bold=True)]
    for x, col, n, vals, t in ((20, BLUE, "Profit", "15 + 32 + 9 + 55", "111"), (330, AMBER, "Sales", "27 + 54 + 18 + 90", "189")):
        parts += [box(x, 62, 290, 176, col, rx=12, sw=2), text(x + 145, 104, n, size=27, bold=True), text(x + 145, 146, vals, size=25), arrow(f"M{x + 145} 158V184", width=5), text(x + 145, 222, t, size=34, bold=True), arrow(f"M{x + 145} 244L{320 + (-50 if x < 100 else 50)} 286", width=5)]
    parts += [box(120, 294, 400, 86, GREEN, rx=12, sw=2), text(320, 350, "111 ÷ 189 = 58.73%", size=33, bold=True)]
    write("calculated-field-totals.svg", svg(alt, parts + banner("The formula works with the totals")))

    # L3, 3. Average of percentages
    alt = "A big order of 900 with a margin of 10% and a tiny order of 20 with a margin of 60%. The average of 10% and 60% is 35%, but the real margin is 102 divided by 920, which is 11.09%"
    parts = [text(320, 40, "A tiny order must not count as much", size=26, bold=True), box(20, 62, 470, 104, BLUE, rx=10, sw=2), text(255, 104, "Big order: sales of 900", size=26, bold=True), text(255, 144, "margin 10%", size=26), box(506, 62, 114, 104, AMBER, rx=10, sw=2), text(563, 104, "20", size=26, bold=True), text(563, 144, "60%", size=26),
             box(20, 188, 600, 88, RED, rx=10, sw=2), text(320, 224, "Average of the percentages", size=24), text(320, 260, "(10% + 60%) ÷ 2 = 35% ✗", size=29, bold=True), box(20, 292, 600, 88, GREEN, rx=10, sw=2), text(320, 328, "Total profit ÷ total sales", size=24), text(320, 364, "102 ÷ 920 = 11.09% ✓", size=29, bold=True)]
    write("average-of-percentages.svg", svg(alt, parts + banner("Divide the totals")))

    # L3, 4. Quotes
    alt = "The formula =Costs/Packs sold does not work, because Excel reads two words. With single quotes, =Costs/'Packs sold', it works"
    parts = [text(320, 40, "Where does the name end?", size=26, bold=True)]
    for y, col, f, t in ((64, RED, "=Costs/Packs sold", "✗ Excel sees two words"), (234, GREEN, "=Costs/'Packs sold'", "✓ One name, in single quotes")):
        parts += [box(20, y, 600, 154, col, rx=12, sw=2), text(320, y + 66, f, size=36, bold=True, mono=True), text(320, y + 122, t, size=27, bold=True)]
    write("field-name-quotes.svg", svg(alt, parts + banner("One word needs no quotes")))


def slicerbox(x, y, w, name, items, on, h=46, size=23, multi=False, clear=True):
    """A slicer: its name, the two small buttons, and one button for each item. on: the items that are chosen (blue)."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{58 + len(items) * (h + 6)}" rx="5" fill="#ffffff" stroke="#5b87ad" stroke-width="3"/>', text(x + 12, y + 34, name, size=size, bold=True, anchor="start"),
           f'<rect x="{x + w - 76}" y="{y + 9}" width="32" height="32" rx="4" fill="{"#fde68a" if multi else "#ffffff"}" stroke="{EDGE}" stroke-width="2"/><path d="M{x + w - 71} {y + 19}l4 4 6-7M{x + w - 71} {y + 31}l4 4 6-7M{x + w - 58} {y + 20}h9M{x + w - 58} {y + 32}h9" fill="none" stroke="{INK}" stroke-width="2.5"/>',
           f'<rect x="{x + w - 40}" y="{y + 9}" width="32" height="32" rx="4" fill="{"#fde68a" if not clear else "#ffffff"}" stroke="{EDGE}" stroke-width="2"/><path d="M{x + w - 34} {y + 16}h17l-7 8v9l-3-2v-7z" fill="none" stroke="{INK}" stroke-width="2"/><path d="M{x + w - 23} {y + 27}l9 9M{x + w - 14} {y + 27}l-9 9" stroke="#b91c1c" stroke-width="3"/>']
    for k, t in enumerate(items):
        out += [f'<rect x="{x + 8}" y="{y + 50 + k * (h + 6)}" width="{w - 16}" height="{h}" rx="4" fill="{"#bdd7ee" if t in on else "#ffffff"}" stroke="{"#5b87ad" if t in on else "#bfbfbf"}" stroke-width="2"/>', text(x + 20, y + 50 + k * (h + 6) + h / 2 + 8, t, size=size, bold=t in on, anchor="start")]
    return out


def columns(x, y, w, h, vals, names, title="", dark=False, col=None, size=21, top=None):
    """A small column chart with the number on each column."""
    ink, bg = ("#f2f2f2", "#262626") if dark else (INK, "#ffffff")
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{bg}" stroke="{EDGE}" stroke-width="2"/>']
    if title:
        out.append(text(x + w / 2, y + 30, title, size=size + 1, bold=True, fill=ink))
    base, high, band = y + h - 36, h - (100 if title else 72), (w - 20) / len(vals)
    for k, (v, n) in enumerate(zip(vals, names)):
        bh = v / (top or max(vals)) * high
        cx = x + 10 + band * (k + 0.5)
        out += [f'<rect x="{cx - band * 0.32:.0f}" y="{base - bh:.0f}" width="{band * 0.64:.0f}" height="{bh:.0f}" fill="{col or ("#6fa8dc" if dark else "#4472c4")}"/>', text(cx, base - bh - 8, str(v), size=size, bold=True, fill=ink), text(cx, base + 26, n, size=size, fill=ink)]
    return out + [f'<path d="M{x + 10} {base}H{x + w - 10}" stroke="{ink}" stroke-width="2.5"/>']


def section_7b():
    # L4, 1. The first slicer
    alt = "A slicer called Sock has three buttons. Ankle is blue, so the pivot table shows only the ankle socks: Jan 45, Mar 63, Apr 36, Jun 27 and a total of 171"
    parts = [text(320, 40, "Click a button to filter", size=26, bold=True), *slicerbox(24, 92, 236, "Sock", ["Ankle", "Knee", "Sport"], ["Ankle"], h=54, size=25), arrow("M270 210H330", width=6),
             *pvt(342, 72, [160, 114], [["Row Labels", "Sales"], ["Jan", "45"], ["Mar", "63"], ["Apr", "36"], ["Jun", "27"], ["Grand Total", "171"]], h=52, size=24, hot=[(5, 1)])]
    write("slicer-buttons.svg", svg(alt, parts + banner("Blue means: this one is chosen")))

    # L4, 2. Multi-Select and Clear Filter
    alt = "Two slicers. In the first one, Multi-Select is on, and Ankle and Knee are blue: 171 + 121 = 292. In the second one, Clear Filter was clicked, so all three buttons are blue: 508"
    three = ["Ankle", "Knee", "Sport"]
    parts = []
    for x, name, on, multi, clear, t in ((30, "Multi-Select", three[:2], True, True, "171 + 121 = 292"), (350, "Clear Filter", three, False, False, "Everything: 508")):
        parts += [text(x + 130, 44, name, size=27, bold=True), *slicerbox(x, 66, 260, "Sock", three, on, h=52, size=25, multi=multi, clear=clear), box(x, 318, 260, 60, AMBER, rx=8, sw=2), text(x + 130, 357, t, size=26, bold=True)]
    write("slicer-multi-select.svg", svg(alt, parts + banner("The two small buttons at the top")))

    # L4, 3. Two pivot tables
    alt = "One slicer called Town with arrows to two pivot tables. Leeds is chosen, and both pivot tables have a grand total of 200"
    parts = [text(320, 38, "One click changes both", size=26, bold=True), *slicerbox(20, 116, 206, "Town", ["Hull", "Leeds", "York"], ["Leeds"], h=48, size=24), arrow("M236 190L318 146", width=6), arrow("M236 230L318 296", width=6),
             *pvt(330, 60, [170, 116], [["PivotTable1", "Sales"], ["Ankle", "72"], ["Knee", "44"], ["Sport", "84"], ["Grand Total", "200"]], h=36, size=22, hot=[(4, 1)]), *pvt(330, 254, [170, 116], [["PivotTable2", "Sales"], ["Card", "156"], ["Cash", "44"], ["Grand Total", "200"]], h=36, size=22, hot=[(3, 1)])]
    write("slicer-two-tables.svg", svg(alt, parts + banner("Tick both tables in Report Connections")))

    # L4, 4. Deleting a slicer
    alt = "Two ways to take away a slicer. Delete it at once: the total stays 88, which is wrong. Clear the filter first and then delete it: the total is 457"
    parts = [text(320, 40, "The slicer shows only Knee", size=26, bold=True)]
    for x, col, st, t, good in ((20, RED, ["Delete the slicer"], "88", "\u2717 Still filtered"), (330, GREEN, ["1. Clear Filter", "2. Delete the slicer"], "457", "\u2713 Everything")):
        parts += [box(x, 62, 290, 322, col, rx=12, sw=2)]
        for k, z in enumerate(st):
            parts += [box(x + 16, 82 + k * 62, 258, 50, WHITE_BOX, rx=8, sw=2), text(x + 145, 115 + k * 62, z, size=24, bold=True)]
        parts += [arrow(f"M{x + 145} {144 + (len(st) - 1) * 62}V238", width=5), text(x + 145, 300, t, size=52, bold=True), text(x + 145, 352, good, size=25, bold=True)]
    write("slicer-delete-filter-stays.svg", svg(alt, parts + banner("Clear first, delete second")))

    # L5, 1. Chart styles
    alt = "The same column chart with sales of 95, 143 and 219, in a light style and in a dark style"
    parts = [text(320, 40, "Same numbers, new look", size=26, bold=True), *columns(20, 64, 290, 318, [95, 143, 219], ["Sep", "Oct", "Nov"], "Style 1", size=24), *columns(330, 64, 290, 318, [95, 143, 219], ["Sep", "Oct", "Nov"], "Style 2", dark=True, size=24)]
    write("chart-style-same-numbers.svg", svg(alt, parts + banner("A dark style uses a lot of ink")))

    # L5, 2. Field buttons
    alt = "On the left, a chart with grey field buttons on it. On the right, the same chart without the buttons. It is ready to print"
    parts = [text(165, 40, "With field buttons", size=25, bold=True), text(475, 40, "Without", size=25, bold=True), *columns(20, 58, 290, 326, [24, 60, 96], ["Sep", "Oct", "Nov"], size=24, top=130), *columns(330, 58, 290, 326, [24, 60, 96], ["Sep", "Oct", "Nov"], "Sport socks", size=24)]
    for x, y, w, t in ((30, 68, 96, "Sock \u25be"), (30, 108, 166, "Sum of Sales")):
        parts += [f'<rect x="{x}" y="{y}" width="{w}" height="34" rx="3" fill="#d9d9d9" stroke="#7f7f7f" stroke-width="2"/>', text(x + w / 2, y + 25, t, size=22)]
    write("field-buttons-hide.svg", svg(alt, parts + banner("Hide them before you print")))

    # L5, 3. Expand and collapse
    alt = "On the left, both quarters are closed: Qtr1 210 and Qtr2 298. On the right, Qtr2 is open and shows April 108, May 55 and June 135"
    parts = [text(165, 44, "Collapsed", size=27, bold=True), text(475, 44, "Expanded", size=27, bold=True), *pvt(20, 70, [170, 110], [["Row Labels", "Sales"], ["+ Qtr1", "210"], ["+ Qtr2", "298"], ["Grand Total", "508"]], h=48, size=25, hot=[(2, 0)]), arrow("M306 190H342", width=5),
             *pvt(350, 70, [170, 100], [["Row Labels", "Sales"], ["+ Qtr1", "210"], ["\u2212 Qtr2", "298"], ["Apr", "108"], ["May", "55"], ["Jun", "135"], ["Grand Total", "508"]], h=45, size=25, hot=[(2, 0)], indent=(3, 4, 5)),
             text(160, 316, "Click + to open", size=25), text(160, 352, "Click \u2212 to close", size=25)]
    write("expand-and-collapse.svg", svg(alt, parts + banner("The totals stay the same")))

    # L5, 4. Show Details
    alt = "A double-click on the number 88 opens a new sheet with three orders for knee socks: 44, 11 and 33"
    parts = [text(320, 40, "Which orders make 88?", size=26, bold=True), *pvt(20, 72, [160, 100], [["Row Labels", "Sales"], ["Ankle", "189"], ["Knee", "88"], ["Sport", "180"], ["Grand Total", "457"]], h=46, size=24, hot=[(2, 1)]), text(150, 344, "Double-click 88", size=25, bold=True), arrow("M288 188H342", width=6),
             text(485, 98, "New sheet", size=25, bold=True), *pvt(352, 114, [156, 112], [["Date", "Sales"], ["19/09/2026", "44"], ["10/10/2026", "11"], ["14/11/2026", "33"]], h=48, size=24), text(486, 350, "44 + 11 + 33 = 88 \u2713", size=25, bold=True)]
    write("show-details.svg", svg(alt, parts + banner("The new sheet is a copy")))

    # L6. A dashboard
    alt = "A dashboard on one sheet: a slicer at the top left, two pivot tables beside it and a chart under them. Each part answers one question"
    parts = [f'<rect x="14" y="54" width="612" height="336" rx="8" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>', text(320, 40, "One sheet, all the answers", size=26, bold=True), *slicerbox(28, 70, 180, "Course", ["Jungle", "Pirate", "Space"], ["Space"], h=30, size=21),
             *pvt(224, 70, [92, 96], [["Month", "Takings"], ["Apr", "28"], ["May", "98"], ["Jun", "182"]], h=36, size=21), *pvt(430, 70, [92, 90], [["Players", "Profit"], ["1-4", "65"], ["5-8", "175"], ["9-12", "162"]], h=36, size=21),
             *columns(224, 232, 388, 146, [308, 378], ["Quarter 2", "Quarter 3"], size=21), text(118, 292, "Slicer: which", size=21), text(118, 318, "course?", size=21), text(118, 360, "Click and look", size=21, bold=True)]
    write("dashboard-parts.svg", svg(alt, parts + banner("Every part answers one question")))


# ---------- Section 8: charts drawn from their numbers ----------
C_UP, C_DOWN, C_TOT = "#4472c4", "#ed7d31", "#a5a5a5"


def frame(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#ffffff" stroke="{EDGE}" stroke-width="2"/>'


def hist(x, y, w, h, counts, names=None, size=21, nums=True):
    """A histogram: the columns touch."""
    out, base, high, band = [frame(x, y, w, h)], y + h - (36 if names else 14), h - (76 if names else 44), (w - 20) / len(counts)
    for k, v in enumerate(counts):
        bh = v / max(counts) * high
        if v:
            out.append(f'<rect x="{x + 10 + band * k:.1f}" y="{base - bh:.1f}" width="{band:.1f}" height="{bh:.1f}" fill="{C_UP}" stroke="#ffffff" stroke-width="1.5"/>')
        if nums:
            out.append(text(x + 10 + band * (k + 0.5), base - bh - 7, str(v), size=size, bold=True))
        if names:
            out.append(text(x + 10 + band * (k + 0.5), base + 26, names[k], size=size))
    return out + [f'<path d="M{x + 10} {base}H{x + w - 10}" stroke="{INK}" stroke-width="2.5"/>']


def boxplot(cx, w, at, q, col=C_UP, mean=True):
    """One box. at turns a number into a height; q is (lowest, quartile 1, median, quartile 3, highest, mean, outliers)."""
    lo, q1, m, q3, hi, av, outs = q
    out = [f'<path d="M{cx} {at(hi):.0f}V{at(q3):.0f}M{cx} {at(q1):.0f}V{at(lo):.0f}M{cx - w / 4} {at(hi):.0f}h{w / 2}M{cx - w / 4} {at(lo):.0f}h{w / 2}" stroke="{INK}" stroke-width="3"/>',
           f'<rect x="{cx - w / 2}" y="{at(q3):.0f}" width="{w}" height="{at(q1) - at(q3):.0f}" fill="{col}" stroke="{INK}" stroke-width="2.5"/>', f'<path d="M{cx - w / 2} {at(m):.0f}h{w}" stroke="#ffffff" stroke-width="4"/>']
    if mean:
        out.append(f'<path d="M{cx - 8} {at(av) - 8:.0f}l16 16m0 -16l-16 16" stroke="#ffffff" stroke-width="4"/>')
    return out + [f'<circle cx="{cx}" cy="{at(v):.0f}" r="8" fill="{col}" stroke="{INK}" stroke-width="2"/>' for v in outs]


def fall(x, y, w, h, steps, size=21, nums=True, top=None, names=True):
    """A waterfall chart. steps: (name, amount) or (name, amount, "t") for a total."""
    run, pos = 0, []
    for n, v, *t in steps:
        a = 0 if t else run
        run = v if t else run + v
        pos.append((n, v, a, run, bool(t)))
    top = top or max(max(a, b) for _, _, a, b, _ in pos)
    out, base, band = [frame(x, y, w, h)], y + h - (36 if names else 14), (w - 20) / len(pos)

    def at(v):
        return base - v / top * (h - (80 if names else 50))
    for k, (n, v, a, b, t) in enumerate(pos):
        cx, hi, lo = x + 10 + band * (k + 0.5), at(max(a, b)), at(min(a, b))
        out.append(f'<rect x="{cx - band * 0.34:.1f}" y="{hi:.1f}" width="{band * 0.68:.1f}" height="{max(2, lo - hi):.1f}" fill="{C_TOT if t else C_DOWN if v < 0 else C_UP}"/>')
        if k + 1 < len(pos):
            nx = pos[k + 1]
            out.append(f'<path d="M{cx + band * 0.34:.1f} {at(b):.1f}L{cx + band * 0.66:.1f} {at(nx[3] if nx[4] else nx[2]):.1f}" stroke="{INK}" stroke-width="2.5"/>')
        if nums:
            out.append(text(cx, hi - 7, f"{v:,}" if v > 0 else f"\u2212{-v:,}", size=size, bold=True))
        if n:
            out.append(text(cx, base + 26, n, size=size))
    return out + [f'<path d="M{x + 10} {base}H{x + w - 10}" stroke="{INK}" stroke-width="2.5"/>']


WEEK = [("Start", 800, "t"), ("Toys", 450), ("Towels", 320), ("Rent", -500), ("Staff", -380), ("End", 690, "t")]
SPEND = [12, 7, 18, 4, 14, 23, 9, 16, 31, 13, 20, 11, 6, 19, 27, 14, 46, 8, 17, 12]   # as in make_excel_expert_section8.py


def section_8():
    # Course page picture
    alt = "Three small charts side by side: a histogram, a box and whisker chart with one dot, and a waterfall chart"
    parts = [text(240, 42, "Charts that tell more", size=27, bold=True), *hist(14, 66, 142, 214, [2, 5, 8, 4, 1], nums=False), frame(169, 66, 142, 214),
             *boxplot(207, 48, lambda v: 262 - v * 1.5, (10, 25, 38, 52, 70, 40, [])), *boxplot(273, 48, lambda v: 262 - v * 1.5, (30, 50, 64, 80, 94, 68, [118]), C_DOWN),
             *fall(324, 66, 142, 214, [("", 40, "t"), ("", 50), ("", 25), ("", -45), ("", 70, "t")], nums=False, names=False)]
    for x, t in ((85, "Histogram"), (240, "Box, whisker"), (395, "Waterfall")):
        parts.append(text(x, 314, t, size=21, bold=True))
    write("section-8-expert-charts.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. Counting
    alt = "Twenty numbers drop into three boxes for small, medium and large amounts. The box with the most numbers becomes the tallest column"
    parts = [text(320, 40, "Put the numbers in bins and count", size=26, bold=True)]
    for k, (a, b, col, n) in enumerate(((0, 10, BLUE, "0 to 10"), (10, 20, AMBER, "10 to 20"), (20, 50, GREEN, "above 20"))):
        g, x = [v for v in SPEND if a < v <= b], 20 + k * 206
        parts.append(box(x, 62, 188, 130, col, rx=10, sw=2))
        for i, v in enumerate(g):
            parts.append(text(x + 27 + (i % 4) * 45, 96 + (i // 4) * 37, str(v), size=23))
        parts += [f'<rect x="{x + 34}" y="{364 - len(g) * 11}" width="120" height="{len(g) * 11}" fill="{C_UP}"/>', text(x + 94, 356 - len(g) * 11, str(len(g)), size=27, bold=True), text(x + 94, 391, n, size=22)]
    write("histogram-counts-numbers.svg", svg(alt, parts + [f'<path d="M20 364H620" stroke="{INK}" stroke-width="3"/>'] + banner("20 numbers, 3 columns")))

    # L1, 2. Bin width
    alt = "Three histograms of the same numbers. With a bin width of 50 there is one wide column. With 10 you see a clear shape. With 2 there are many thin columns with gaps"

    def cut(w):
        out, a = [], min(SPEND)
        while a < max(SPEND):
            out.append(sum((v >= a if not out else v > a) and v <= a + w for v in SPEND))
            a += w
        return out
    parts = [text(320, 40, "The same numbers, three bin widths", size=26, bold=True)]
    for x, w, t, col in ((20, 50, "Too wide", RED), (226, 10, "Clear", GREEN), (432, 2, "Too narrow", RED)):
        parts += [*hist(x, 62, 188, 250, cut(w), nums=False), box(x, 324, 188, 66, col, rx=8, sw=2), text(x + 94, 351, f"Width {w}", size=23, bold=True), text(x + 94, 379, t, size=22)]
    write("histogram-bin-width.svg", svg(alt, parts + banner("Try a few widths. Keep the clearest one")))

    # L1, 3. Overflow and underflow
    alt = "A histogram with five columns: 10 or less has 5, 10 to 20 has 11, 20 to 30 has 2, 30 to 40 has 1 and more than 40 has 1. The first is the underflow bin and the last is the overflow bin"
    parts = [text(320, 40, "Two special bins at the ends", size=26, bold=True), *hist(20, 60, 600, 330, [5, 11, 2, 1, 1], ["\u2264 10", "10\u201320", "20\u201330", "30\u201340", "> 40"], size=24),
             box(270, 76, 340, 50, AMBER, rx=8, sw=2), text(440, 110, "Overflow: above 40", size=24, bold=True), arrow("M554 130V290", width=5),
             box(270, 144, 240, 78, BLUE, rx=8, sw=2), text(390, 176, "Underflow:", size=24, bold=True), text(390, 208, "10 or less", size=24, bold=True)]
    write("histogram-overflow-underflow.svg", svg(alt, parts + banner("The first column is the underflow bin")))

    # L1, 4. On the edge
    alt = "The number 20 stands on the line between two bins. An arrow shows that it goes in the lower bin, 10 to 20"
    parts = [text(320, 40, "Where does 20 go?", size=26, bold=True), box(40, 220, 270, 160, GREEN, rx=4, sw=3), box(330, 220, 270, 160, GREY_BOX, rx=4, sw=3), text(175, 290, "(10, 20]", size=42, bold=True), text(465, 290, "(20, 30]", size=42, bold=True), text(175, 346, "20 is in here \u2713", size=26, bold=True), text(465, 346, "starts above 20", size=26),
             f'<circle cx="320" cy="116" r="46" fill="#fde68a" stroke="{AMBER[1]}" stroke-width="4"/>', text(320, 130, "20", size=40, bold=True), arrow("M282 146L216 210", width=7)]
    write("histogram-edge.svg", svg(alt, parts + banner("( means not this number. ] means this number too", size=23)))

    # L2, 1. From an ordered list to a box
    alt = "Seven numbers in order: 3, 5, 6, 8, 9, 12 and 13. The box goes from 5 to 12, the line in the box is at 8 and the whiskers reach 3 and 13"

    def px(v):
        return 50 + (v - 3) * 54
    parts = [text(320, 40, "Put the numbers in order", size=26, bold=True)]
    for k, v in enumerate((3, 5, 6, 8, 9, 12, 13)):
        col = AMBER if v == 8 else BLUE if v in (5, 12) else WHITE_BOX
        parts += [box(28 + k * 86, 62, 68, 60, col, rx=8, sw=3 if v in (5, 8, 12) else 2), text(62 + k * 86, 104, str(v), size=32, bold=v in (5, 8, 12))]
    parts += [f'<path d="M{px(3)} 236H{px(5)}M{px(12)} 236H{px(13)}M{px(3)} 206V266M{px(13)} 206V266" stroke="{INK}" stroke-width="4"/>', f'<rect x="{px(5)}" y="176" width="{px(12) - px(5)}" height="120" fill="{C_UP}" stroke="{INK}" stroke-width="3"/>', f'<path d="M{px(8)} 176V296" stroke="#ffffff" stroke-width="6"/>']
    for v in (3, 5, 8, 12, 13):
        parts.append(text(px(v), 334, str(v), size=28, bold=True))
    parts += [text(px(8), 376, "median", size=25, bold=True), text(px(5), 376, "quartile", size=25), text(px(12), 376, "quartile", size=25)]
    write("box-from-ordered-list.svg", svg(alt, parts + banner("Excel draws the box upright, not flat")))

    # L2, 2. The parts
    alt = "The parts of a box and whisker chart: the top whisker, the box, the median line, the x for the mean, the bottom whisker and a dot for an outlier"

    def at(v):
        return 376 - v * 2.9
    parts = [text(320, 40, "The parts of the chart", size=26, bold=True), *boxplot(200, 130, at, (6, 26, 38, 72, 88, 54, [106]))]
    for y, t, col, to, v in ((58, "Outlier", RED, 216, 106), (114, "Whisker", GREY_BOX, 240, 88), (170, "Box: the middle half", BLUE, 272, 66), (226, "x: the mean", AMBER, 218, 54), (282, "Line: the median", GREEN, 270, 38), (338, "Whisker", GREY_BOX, 240, 6)):
        parts += [box(350, y, 270, 46, col, rx=8, sw=2), text(485, y + 31, t, size=24, bold=True), arrow(f"M346 {y + 23}L{to} {at(v):.0f}", width=4)]
    write("box-parts.svg", svg(alt, parts + banner("Click the box on the page to read its numbers")))

    # L2, 3. Mean and median
    alt = "The same list twice. With 73 in the list the mean is 22 and the median is 14. With 17 in place of 73, the mean is 14 and the median is still 14"
    parts = [text(320, 40, "One big number moves the mean", size=26, bold=True)]

    def at2(v):
        return 380 - v * 3.7
    for x, q, a, b in ((20, (11, 12, 14, 16, 16, 22, [73]), "22", "with 73"), (330, (11, 12, 14, 16, 17, 14, []), "14", "with 17")):
        my = at2(q[5])
        parts += [frame(x, 60, 290, 330), text(x + 190, 96, b, size=26, bold=True), *boxplot(x + 66, 84, at2, q, mean=False), f'<path d="M{x + 56} {my - 10:.0f}l20 20m0 -20l-20 20" stroke="#fde68a" stroke-width="9"/><path d="M{x + 56} {my - 10:.0f}l20 20m0 -20l-20 20" stroke="{INK}" stroke-width="4"/>',
                  box(x + 128, 206, 150, 56, AMBER, rx=8, sw=2), text(x + 203, 243, f"mean {a}", size=25, bold=True), box(x + 128, 300, 150, 56, GREEN, rx=8, sw=2), text(x + 203, 337, "median 14", size=25, bold=True)]
    write("box-mean-and-median.svg", svg(alt, parts + banner("The median stays at 14")))

    # L3, 1. Steps
    alt = "A waterfall chart. It starts at 800, goes up by 450 and 320, goes down by 500 and 380 and ends at 690"
    write("waterfall-steps.svg", svg(alt, [text(320, 40, "From 800 to 690, step by step", size=26, bold=True), *fall(20, 60, 600, 330, WEEK, size=24)] + banner("Blue goes up. Orange goes down")))

    # L3, 2. Set as total
    alt = "Before: the End column floats from 690 to 1,380. After Set as Total: the End column starts at 0 and stops at 690"
    parts = [text(165, 44, "\u2717 Not a total", size=26, bold=True), text(475, 44, "\u2713 Set as total", size=26, bold=True)]
    short = [("", v, *t) for _, v, *t in WEEK[:-1]]
    parts += fall(20, 62, 290, 322, [s[:2] for s in short] + [("End", 690)], size=24, nums=False, top=1700) + fall(330, 62, 290, 322, short + [("End", 690, "t")], size=24, nums=False, top=1700)
    parts += [text(264, 142, "1,380", size=25, bold=True), text(587, 240, "690", size=25, bold=True)]
    write("waterfall-set-as-total.svg", svg(alt, parts + banner("A total starts at 0")))

    # L3, 3. Connector lines
    alt = "On the left, the line to the End column is flat, so the total is right. On the right, the line goes up, so the total does not match the steps"
    parts = [text(165, 44, "Flat line \u2713", size=26, bold=True), text(475, 44, "Sloping line \u2717", size=26, bold=True)]
    for x, e in ((20, 690), (330, 1000)):
        parts += [*fall(x, 62, 290, 322, [("", 1070, "t"), ("Staff", -380), ("End", e, "t")], size=24, top=1250, nums=False), text(x + 235, 348 - e / 1250 * 242 - 10, f"{e:,}", size=25, bold=True)]
    write("waterfall-connector-lines.svg", svg(alt, parts + banner("The steps end at 690, so 1,000 is wrong")))

    # L3, 4. Subtotal
    alt = "A waterfall chart with three whole columns: Sales 900, Net sales 800 and Profit 200. Refunds, Stock and Staff float between them"
    write("waterfall-subtotal.svg", svg(alt, [text(320, 40, "Three totals, two parts of the story", size=26, bold=True), *fall(20, 60, 600, 330, [("Sales", 900, "t"), ("Refunds", -100), ("Net sales", 800, "t"), ("Stock", -350), ("Staff", -250), ("Profit", 200, "t")], size=22)] + banner("Set every grey column as a total")))


def funnel_pic(x, y, w, h, steps, size=22, names=0, nums=True, hot=()):
    """A funnel chart. steps: (name, number). names: the width of the column with names (0: no names)."""
    most, out, high, full = max(v for _, v in steps), [frame(x, y, w, h)], (h - 20) / len(steps), w - 20 - names
    for k, (n, v) in enumerate(steps):
        bw, by, cx = max(3, v / most * full), y + 10 + high * k, x + 10 + names + full / 2
        out.append(f'<rect x="{cx - bw / 2:.1f}" y="{by + high * 0.06:.1f}" width="{bw:.1f}" height="{high * 0.88:.1f}" fill="{C_DOWN if k in hot else C_UP}"/>')
        if nums:
            inside = bw > len(f"{v:,}") * size * 0.62 + 6
            out.append(text(cx if inside else cx + bw / 2 + 6, by + high / 2 + size * 0.36, f"{v:,}", size=size, bold=True, fill="#ffffff" if inside and k not in hot else INK, anchor="middle" if inside else "start"))
        if names:
            out.append(text(x + names, by + high / 2 + size * 0.36, n, size=size, anchor="end"))
    return out


def sun_pic(cx, cy, R, groups, size=20, names=True, cols=(C_UP, C_DOWN, C_TOT, "#ffc000")):
    """A sunburst chart. groups: (name, number) or (name, [groups inside]). The biggest part comes first, from the top and clockwise."""
    from math import cos, pi, sin

    def total(g):
        return g[1] if isinstance(g[1], (int, float)) else sum(total(q) for q in g[1])

    def deep(g):
        return 1 if isinstance(g[1], (int, float)) else 1 + max(deep(q) for q in g[1])
    levels, all_, out, marks = max(deep(g) for g in groups), sum(total(g) for g in groups), [], []
    ring = R / (levels + 0.45)

    def at(a, r):
        return f"{cx + r * sin(a * pi / 180):.1f} {cy - r * cos(a * pi / 180):.1f}"

    def draw(gs, a, level, top):
        for i, g in enumerate(sorted(gs, key=total, reverse=True)):
            z = a + total(g) / all_ * 360
            m, r1 = (a + z) / 2, R - ring * (levels - level)
            r2, t = r1 + ring, i if top is None else top
            out.append(f'<path d="M{at(a, r2)}A{r2:.1f} {r2:.1f} 0 0 1 {at(m, r2)}A{r2:.1f} {r2:.1f} 0 0 1 {at(z, r2)}L{at(z, r1)}A{r1:.1f} {r1:.1f} 0 0 0 {at(m, r1)}A{r1:.1f} {r1:.1f} 0 0 0 {at(a, r1)}Z" fill="{cols[t]}" stroke="#ffffff" stroke-width="2"/>')
            if names and g[0]:
                px, py = (float(v) for v in at(m, (r1 + r2) / 2).split())
                words = g[0].split("|")
                for k, w in enumerate(words):
                    marks.append(text(round(px, 1), round(py + size * 0.36 + (k - (len(words) - 1) / 2) * size * 1.05, 1), w, size=size, bold=True, fill="#ffffff" if t == 0 else INK))
            if isinstance(g[1], list):
                draw(g[1], a, level + 1, t)
            a = z
    draw(groups, 0, 0, None)
    return out + marks


WEB = [("Opened the web shop", 1200), ("Looked at a towel", 1000), ("Put it in the basket", 400), ("Typed an address", 320), ("Paid", 280)]
SHOP = [("Beach", [("Towels", [("Big|towel", 900), ("Small|towel", 500)]), ("Toys", [("Buckets", 400), ("Spades", 200)])]), ("Food", [("Ice|cream", [("Cones", 700), ("Tubs", 300)]), ("Drinks", [("Water", 250), ("Juice", 150)])])]   # as in make_excel_expert_section8.py


def section_8b():
    # L4, 1. The web shop
    alt = "A funnel with five bars: 1,200 people opened the web shop, 1,000 looked at a towel, 400 put it in the basket, 320 typed an address and 280 paid"
    write("funnel-web-shop.svg", svg(alt, [text(320, 40, "How many are left at each stage?", size=26, bold=True), *funnel_pic(20, 60, 600, 330, WEB, size=24, names=246)] + banner("1,200 people came in. 280 paid")))

    # L4, 2. The order
    alt = "On the left, bars in the order of a mixed list: they jump in and out. On the right, the same bars from the first stage to the last look like a funnel"
    short = [("Opened", 1200), ("Looked", 1000), ("Basket", 400), ("Address", 320), ("Paid", 280)]
    parts = [text(165, 44, "\u2717 Mixed rows", size=26, bold=True), text(475, 44, "\u2713 Rows in order", size=26, bold=True), *funnel_pic(20, 62, 290, 322, [short[k] for k in (3, 0, 4, 2, 1)], size=21, names=96), *funnel_pic(330, 62, 290, 322, short, size=21, names=96)]
    write("funnel-order.svg", svg(alt, parts + banner("The bars follow the order of the rows")))

    # L4, 3. The biggest drop
    alt = "A funnel with 1,200, 1,000, 400, 320 and 280 people. An arrow points at the step from 1,000 to 400, where 600 people leave"
    parts = [text(320, 40, "Where do most people stop?", size=26, bold=True), *funnel_pic(20, 60, 400, 330, WEB, size=26), box(444, 160, 176, 104, RED, rx=10, sw=3), text(532, 200, "600 people", size=27, bold=True), text(532, 238, "leave here", size=25), arrow("M440 212L312 196", width=6)]
    write("funnel-biggest-drop.svg", svg(alt, parts + banner("1,000 \u2212 400 = 600: the biggest drop")))

    # L4, 4. Not a process
    alt = "Two lists. Visited, Chose and Paid is a process, so a funnel is right. Blue, Green and Red are separate things, so a column chart is right"
    parts = [text(165, 44, "Stages: funnel", size=26, bold=True), text(475, 44, "Things: columns", size=26, bold=True)]
    for x, names in ((20, ("Visited", "Chose", "Paid")), (330, ("Blue", "Green", "Red"))):
        for k, n in enumerate(names):
            parts += [box(x + k * 99, 64, 92, 48, BLUE if x == 20 else WHITE_BOX, rx=8, sw=2), text(x + 46 + k * 99, 96, n, size=23, bold=True)]
    parts += [*funnel_pic(20, 130, 290, 256, [("", 90), ("", 50), ("", 20)], nums=False), frame(330, 130, 290, 256)]
    for k, v in enumerate((90, 70, 50)):
        parts.append(f'<rect x="{352 + k * 90}" y="{372 - v * 2.4:.0f}" width="64" height="{v * 2.4:.0f}" fill="{C_UP}"/>')
    write("funnel-not-a-process.svg", svg(alt, parts + [f'<path d="M340 372H610" stroke="{INK}" stroke-width="2.5"/>'] + banner("A red towel was never a blue towel")))

    # L5, 1. From the list to the rings
    alt = "A list with the columns Area, Type, Item and Sales. Arrows show that Area makes the inside ring, Type the middle ring and Item the outside ring"
    rows = [["Area", "Type", "Item", "Sales"], ["Beach", "Towels", "Big towel", 900], ["", "", "Small towel", 500], ["", "Toys", "Buckets", 400], ["", "", "Spades", 200], ["Food", "Ice cream", "Cones", 700], ["", "", "Tubs", 300], ["", "Drinks", "Water", 250], ["", "", "Juice", 150]]
    parts = [text(320, 38, "Each text column makes one ring", size=26, bold=True), *tbl(16, 56, [66, 96, 112, 68], rows, h=31, size=18.5, plain=True), *sun_pic(494, 194, 130, SHOP, names=False),
             box(16, 344, 196, 50, BLUE, rx=8, sw=2), text(114, 377, "1. Area: inside", size=23, bold=True), box(222, 344, 196, 50, AMBER, rx=8, sw=2), text(320, 377, "2. Type: middle", size=23, bold=True), box(428, 344, 196, 50, GREEN, rx=8, sw=2), text(526, 377, "3. Item: outside", size=23, bold=True)]
    write("sunburst-from-list.svg", svg(alt, parts + banner("Big groups on the left, numbers on the right")))

    # L5, 2. The rings
    alt = "A sunburst with three rings. Inside: Beach and Food. Middle: Towels, Toys, Ice cream and Drinks. Outside: the items"
    parts = [*sun_pic(226, 240, 218, SHOP, size=18)]
    for y, t, u, col in ((60, "Inside ring", "2 areas", BLUE), (190, "Middle ring", "4 types", AMBER), (320, "Outside ring", "8 items", GREEN)):
        parts += [box(462, y, 164, 92, col, rx=10, sw=2), text(544, y + 39, t, size=23, bold=True), text(544, y + 72, u, size=23)]
    write("sunburst-rings.svg", svg(alt, parts))

    # L5, 3. Empty cells
    alt = "The word Beach is in the first row. Grey arrows show that the three empty cells under it mean Beach too. Food starts a new group"
    parts = [text(320, 40, "What does an empty cell mean?", size=26, bold=True)]
    for k, (a, c) in enumerate((("Beach", "Big towel"), ("", "Small towel"), ("", "Buckets"), ("", "Spades"), ("Food", "Cones"), ("", "Tubs"))):
        y, col = 62 + k * 55, "#dbeafe" if k < 4 else "#ffedd5"
        parts += [f'<rect x="60" y="{y}" width="230" height="55" fill="{col}" stroke="{EDGE}" stroke-width="2"/><rect x="290" y="{y}" width="290" height="55" fill="#ffffff" stroke="{EDGE}" stroke-width="2"/>',
                  text(84, y + 37, a or ("(Beach)" if k < 4 else "(Food)"), size=27, bold=bool(a), anchor="start", fill=INK if a else "#4b5563"), text(312, y + 37, c, size=26, anchor="start")]
        if not a:
            parts.append(arrow(f"M250 {y - 22}V{y + 34}", width=4))
    write("sunburst-empty-cells.svg", svg(alt, parts + banner("The same group as the row above")))

    # L5, 4. One level
    alt = "On the left, a sunburst with one level is one ring, like a doughnut chart. On the right, a bar chart of the same numbers is easier to compare"
    items = [("Cones", 700), ("Tubs", 300), ("Water", 250), ("Juice", 150)]
    parts = [text(165, 44, "Sunburst: one ring", size=25, bold=True), text(475, 44, "Bar chart: clearer", size=25, bold=True), frame(20, 62, 290, 326), frame(330, 62, 290, 326), *sun_pic(165, 225, 136, items, size=22)]
    for k, (n, v) in enumerate(items):
        parts += [text(406, 116 + k * 78, n, size=23, anchor="end"), f'<rect x="416" y="{84 + k * 78}" width="{v * 0.19:.0f}" height="48" fill="{C_UP}"/>', text(424 + v * 0.19, 116 + k * 78, str(v), size=23, bold=True, anchor="start")]
    write("sunburst-one-level.svg", svg(alt, parts + banner("One level? Use a simpler chart")))

    # L6, 1. Start with the question
    alt = "Five questions with a small chart beside each one: spread, histogram. Compare spread, box and whisker. Change, waterfall. Stages, funnel. Groups in groups, sunburst"
    parts = [text(320, 36, "The question chooses the chart", size=26, bold=True)]
    for k, (q, c) in enumerate((("How are the numbers spread out?", "Histogram"), ("Which group is more spread out?", "Box and Whisker"), ("How did the total change?", "Waterfall"), ("How many are left at each stage?", "Funnel"), ("What is inside each group?", "Sunburst"))):
        y = 54 + k * 84
        parts += [box(16, y, 480, 76, BLUE if k % 2 else GREY_BOX, rx=10, sw=2), text(34, y + 32, q, size=23, anchor="start"), text(34, y + 62, c, size=24, bold=True, anchor="start")]
        pic = {0: lambda: hist(510, y, 114, 76, [2, 5, 8, 4, 1], nums=False), 2: lambda: fall(510, y, 114, 76, [("", 40, "t"), ("", 50), ("", 25), ("", -45), ("", 70, "t")], nums=False, names=False), 3: lambda: funnel_pic(510, y, 114, 76, [("", 9), ("", 6), ("", 4), ("", 2)], nums=False),
               4: lambda: [frame(510, y, 114, 76), *sun_pic(567, y + 38, 35, SHOP, names=False)]}.get(k)
        if pic:
            parts += pic()
        else:   # two boxes lying down
            parts.append(frame(510, y, 114, 76))
            for by, (a, b, m, c_, d, col) in ((y + 12, (532, 548, 560, 572, 588, C_UP)), (y + 44, (518, 538, 566, 592, 616, C_DOWN))):
                parts.append(f'<path d="M{a} {by + 10}H{d}M{a} {by + 3}v14M{d} {by + 3}v14" stroke="{INK}" stroke-width="2.5"/><rect x="{b}" y="{by}" width="{c_ - b}" height="20" fill="{col}" stroke="{INK}" stroke-width="2"/><path d="M{m} {by}v20" stroke="#ffffff" stroke-width="3"/>')
    write("choose-by-question.svg", svg(alt, parts))

    # L6, 2. Copy the results
    alt = "Three steps: a pivot table, then Copy and Paste Values into ordinary cells, then a waterfall chart of those cells"
    rows = [["Type", "Sales"], ["Towels", "1,400"], ["Ice cream", "1,000"], ["Toys", 600], ["Drinks", 400], ["Total", "3,400"]]
    parts = [text(320, 38, "Copy the results, then draw", size=26, bold=True)]
    for x, t, col, w in ((14, "1. Pivot table", GREY_BOX, 184), (226, "2. Paste Values", GREEN, 184), (438, "3. Chart", BLUE, 188)):
        parts += [box(x, 58, w, 48, col, rx=8, sw=2), text(x + w / 2, 90, t, size=23, bold=True)]
    parts += [*tbl(14, 124, [110, 74], rows, h=42, size=21, total=True, arrows=False), *tbl(226, 124, [110, 74], rows, h=42, size=21, plain=True), *fall(438, 124, 188, 252, [("", 1400), ("", 1000), ("", 600), ("", 400), ("", 3400, "t")], nums=False, names=False)]
    write("copy-pivot-results.svg", svg(alt, parts + [arrow("M200 250H222", width=6), arrow("M412 250H434", width=6)] + banner("The charts need ordinary cells")))

    # L6, 3. A simple chart first
    alt = "The question: which stall sold the most? On the left, a box and whisker chart needs an explanation. On the right, a column chart answers at once"
    parts = [text(320, 40, "\u201cWhich stall sold the most?\u201d", size=27, bold=True), text(165, 84, "You must explain it", size=23, bold=True), text(475, 84, "Everybody can read it", size=23, bold=True), frame(20, 98, 290, 290), frame(330, 98, 290, 290)]
    for k, (cx, q, col) in enumerate(((66, (20, 40, 52, 64, 80, 50, []), C_UP), (165, (40, 60, 70, 84, 96, 72, []), C_DOWN), (264, (10, 24, 34, 50, 66, 38, []), C_TOT))):
        parts += [*boxplot(cx, 58, lambda v: 366 - v * 2.5, q, col), f'<rect x="{352 + k * 90}" y="{374 - (160, 230, 110)[k]}" width="64" height="{(160, 230, 110)[k]}" fill="{C_UP}"/>']
    write("simple-chart-first.svg", svg(alt, parts + [f'<path d="M340 374H610" stroke="{INK}" stroke-width="2.5"/>'] + banner("Simple is often better")))

    # L7. A title and a finding
    alt = "Two funnel charts. The first has the title Chart Title. The second says 18% of the website visitors pay, with one sentence under it"
    book = [("", 4000), ("", 1800), ("", 1200), ("", 900), ("", 720)]
    parts = [text(165, 40, "\u2717 Says nothing", size=26, bold=True), text(475, 40, "\u2713 Tells the story", size=26, bold=True)]
    for x, t in ((20, ("Chart Title",)), (330, ("18% of the website", "visitors pay"))):
        parts += [frame(x, 56, 290, 334 if x == 20 else 250), *[text(x + 145, 88 + k * 27, u, size=23, bold=x > 20) for k, u in enumerate(t)], *funnel_pic(x + 8, 126 if x > 20 else 104, 274, 172 if x > 20 else 278, book, size=20)[1:]]
    parts += [box(330, 314, 290, 76, AMBER, rx=8, sw=2), text(475, 345, "Most people stop before", size=22), text(475, 374, "the booking page.", size=22)]
    write("chart-title-and-finding.svg", svg(alt, parts + banner("A clear title and one sentence")))


def codebox(x, y, w, rows, size=21, lh=32, hot=None, title=""):
    """A window with VBA code. rows: lines, each a string or (string, colour). hot: the number of a line with a yellow band."""
    top = 40 if title else 0
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{len(rows) * lh + 22 + top}" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="2"/>']
    if title:
        out += [f'<path d="M{x} {y + top}v-{top - 6}q0 -6 6 -6h{w - 12}q6 0 6 6v{top - 6}z" fill="#107c41" stroke="{INK}" stroke-width="2"/>', text(x + 14, y + 27, title, size=20, bold=True, anchor="start", fill="#ffffff")]
    for k, r in enumerate(rows):
        t, col = r if isinstance(r, tuple) else (r, INK)
        ty = y + top + 11 + k * lh
        if k == hot:
            out.append(f'<rect x="{x + 5}" y="{ty}" width="{w - 10}" height="{lh}" fill="#ffff00"/>')
        pad = len(t) - len(t.lstrip(" "))
        out.append(text(x + 14 + pad * size * 0.6, ty + lh / 2 + size * 0.35, t.strip(), size=size, mono=True, anchor="start", fill=col))
    return out


KW, NOTE_C, STR_C = "#1d4ed8", "#15803d", "#9a3412"


def pill(x, y, w, t, col=GREY_BOX, h=44, size=21, bold=True):
    return [box(x, y, w, h, col, rx=6, sw=2), text(x + w / 2, y + h / 2 + size * 0.35, t, size=size, bold=bold)]


def bar_(x, y, w, h, fill, title, words, button):
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="2"/>', text(x + 14, y + 34, title, size=21, bold=True, anchor="start"), text(x + 14, y + 66, words, size=20, anchor="start"), *pill(x + w - 194, y + 22, 180, button, WHITE_BOX, h=46)]


def section_9():
    # Course page picture
    alt = "A plain list, a key press and the same list with coloured headings and a late job marked. Under them is a line of VBA code"
    rows = [["Job", "Min"], ["501", "32"], ["503", "47"], ["504", "45"]]
    parts = [text(240, 34, "One key press does it all", size=25, bold=True), *tbl(14, 74, [66, 66], rows, h=40, size=21, plain=True), *pill(162, 122, 104, "Ctrl+Shift", h=42, size=18), *pill(190, 170, 48, "Q", h=42), arrow("M160 236H262", width=6),
             *tbl(282, 74, [58, 58, 70], [["Job", "Min", ""], ["501", "32", "OK"], ["503", "47", "Late"], ["504", "45", "OK"]], h=40, size=21, arrows=False, hot=[(2, 2)]), *codebox(14, 262, 452, [("If minutes > 45 Then", KW)], size=24, lh=40)]
    write("section-9-macros-and-vba.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. A macro repeats steps
    alt = "On the left, three steps by hand: bold, colour, widths. On the right, one key press does all three"
    parts = [text(160, 44, "By hand, every week", size=25, bold=True), text(480, 44, "With a macro", size=25, bold=True)]
    for k, t in enumerate(("1. Make it bold", "2. Add a colour", "3. Fix the widths")):
        parts += pill(30, 72 + k * 96, 260, t, AMBER, h=62, size=24)
        if k:
            parts.append(arrow(f"M160 {134 + (k - 1) * 96}V{164 + (k - 1) * 96}", width=5))
    parts += [*pill(370, 72, 220, "Ctrl+Shift+Q", BLUE, h=62, size=25), arrow("M480 134V164", width=5), *tbl(370, 172, [112, 108], [["Item", "Sold"], ["Tea pot", "24"], ["Scones", "31"], ["Soup", "12"]], h=39, size=21, arrows=False)]
    write("macro-repeats-steps.svg", svg(alt, parts + banner("Excel remembers the steps for you")))

    # L1, 2. File types
    alt = "Two files. Sales.xlsx keeps cells, formulas and charts but no macros. Sales.xlsm keeps all of them and macros too"
    parts = [text(320, 40, "Look at the last letter", size=26, bold=True)]
    for x, n, m, col in ((20, "Sales.xlsx", "\u2717 Macros", BLUE), (330, "Sales.xlsm", "\u2713 Macros", GREEN)):
        parts += [box(x, 60, 290, 322, WHITE_BOX, rx=10, sw=2), box(x, 60, 290, 62, col, rx=10, sw=2), text(x + 145, 101, n, size=28, bold=True)]
        parts += [text(x + 40, 168 + k * 46, t, size=24, anchor="start") for k, t in enumerate(("\u2713 Cells", "\u2713 Formulas", "\u2713 Charts"))]
        parts += [box(x + 24, 296, 242, 62, RED if x == 20 else GREEN, rx=8, sw=2), text(x + 145, 336, m, size=27, bold=True)]
    write("xlsx-or-xlsm.svg", svg(alt, parts + banner("m is for macro")))

    # L1, 3. Two bars
    alt = "Two bars. SECURITY WARNING has the button Enable Content: you decide. SECURITY RISK has only Learn More: the macros stay blocked"
    parts = [text(320, 40, "Which bar do you see?", size=26, bold=True), *bar_(20, 66, 600, 90, "#fff2cc", "SECURITY WARNING", "Macros have been disabled.", "Enable Content"), text(320, 190, "You decide. Do you know who made the file?", size=23),
             *bar_(20, 232, 600, 90, "#f8d7da", "SECURITY RISK", "Microsoft has blocked macros.", "Learn More"), text(320, 356, "The file came from the internet.", size=23)]
    write("two-warning-bars.svg", svg(alt, parts + banner("Not sure? Do not enable it", col=RED)))

    # L2, 1. Developer tab
    alt = "The Developer tab. The Code group has five buttons: Visual Basic, Macros, Record Macro, Use Relative References and Macro Security"
    tabs = [("Data", 80), ("Review", 100), ("View", 80), ("Developer", 140), ("Help", 80)]
    parts, x = [text(320, 40, "The Developer tab", size=26, bold=True), f'<rect x="20" y="64" width="600" height="300" fill="#f3f4f6" stroke="{INK}" stroke-width="2"/>'], 40
    for t, w in tabs:
        on = t == "Developer"
        parts.append(text(x + w / 2, 98, t, size=22, bold=on, fill="#107c41" if on else INK))
        if on:
            parts.append(f'<rect x="{x + 8}" y="108" width="{w - 16}" height="5" fill="#107c41"/>')
        x += w + 12
    parts += [f'<rect x="36" y="126" width="568" height="222" rx="8" fill="#ffffff" stroke="{LINE}" stroke-width="1.5"/>', *pill(52, 144, 120, "Visual", BLUE, h=140), *pill(184, 144, 116, "Macros", AMBER, h=140, size=23), text(320, 332, "Code", size=22, bold=True)]
    parts[-3:-3] = []
    parts += [f'<rect x="60" y="196" width="104" height="60" fill="{BLUE[0]}"/>', text(112, 206, "Visual", size=23, bold=True), text(112, 236, "Basic", size=23, bold=True)]
    for k, (t, c) in enumerate((("Record Macro", RED), ("Use Relative References", GREY_BOX), ("Macro Security", GREY_BOX))):
        parts += pill(312, 144 + k * 48, 280, t, c, h=42, size=21, bold=k == 0)
    write("developer-tab.svg", svg(alt, parts + banner("Tick Developer in File > Options > Customize Ribbon", size=22)))

    # L2, 2. The Record Macro box
    alt = "The Record Macro box: Macro name TidyHeadings, Shortcut key Ctrl+Shift+Q, Store macro in This Workbook, and a description"
    parts = [f'<rect x="60" y="20" width="520" height="440" rx="8" fill="#f3f4f6" stroke="{INK}" stroke-width="2"/>', text(84, 56, "Record Macro", size=25, bold=True, anchor="start")]
    for k, (t, v, hot) in enumerate((("Macro name:", "TidyHeadings", True), ("Shortcut key:", "Ctrl+Shift+ Q", True), ("Store macro in:", "This Workbook", True), ("Description:", "Bold, colour, widths", False))):
        y = 76 + k * 78
        parts += [text(84, y + 22, t, size=22, anchor="start", bold=True), f'<rect x="84" y="{y + 32}" width="472" height="38" fill="{"#fde68a" if hot else "#ffffff"}" stroke="{INK}" stroke-width="1.5"/>', text(98, y + 59, v, size=23, anchor="start")]
    parts += [*pill(300, 402, 120, "OK", GREEN, h=44, size=23), *pill(436, 402, 120, "Cancel", WHITE_BOX, h=44, size=23)]
    write("record-macro-box.svg", svg(alt, parts))

    # L3. Absolute or relative
    alt = "The macro runs with C5 selected. The absolute macro goes to A9. The relative macro writes in C5 and then one cell down, in C6"
    parts = [text(320, 36, "C5 is selected. You run the macro.", size=25, bold=True)]
    for x, t, col, marks in ((20, "Absolute", BLUE, {("A", 9): "Note"}), (330, "Relative", GREEN, {("C", 5): "Note", ("C", 6): "Sam"})):
        parts += pill(x, 52, 290, t, col, h=44, size=24)
        for c, L in enumerate("ABC"):
            parts.append(text(x + 40 + c * 84 + 41, 120, L, size=20, bold=True))
        for r in range(4, 11):
            y = 128 + (r - 4) * 38
            parts.append(text(x + 30, y + 26, str(r), size=20, bold=True, anchor="end"))
            for c, L in enumerate("ABC"):
                v = marks.get((L, r), "")
                parts.append(f'<rect x="{x + 40 + c * 84}" y="{y}" width="84" height="38" fill="{"#fde68a" if v else "#ffffff"}" stroke="{EDGE}" stroke-width="1.5"/>')
                if v:
                    parts.append(text(x + 82 + c * 84, y + 26, v, size=21, bold=True))
        parts.append(f'<rect x="{x + 208}" y="166" width="84" height="38" fill="none" stroke="#107c41" stroke-width="4"/>')
    write("absolute-or-relative.svg", svg(alt, parts + banner("Fixed cells, or from where you are")))

    # L4, 1. The editor
    alt = "The Visual Basic Editor. On the left, the workbook CopperKettle.xlsm with Module1. On the right, the code of the macro TidyHeadings"
    parts = [text(320, 38, "Alt + F11 opens the editor", size=26, bold=True), f'<rect x="14" y="56" width="612" height="332" fill="#e5e7eb" stroke="{INK}" stroke-width="2"/>', f'<rect x="24" y="66" width="222" height="312" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>', text(36, 94, "Project", size=21, bold=True, anchor="start"),
             *[text(36 + d * 20, 128 + k * 34, t, size=18, anchor="start", bold=b) for k, (d, t, b) in enumerate(((0, "CopperKettle.xlsm", True), (1, "Microsoft Excel...", False), (2, "Saturday", False), (2, "Sunday", False), (1, "Modules", False)))], f'<rect x="66" y="278" width="110" height="34" rx="4" fill="#fde68a" stroke="{INK}" stroke-width="1.5"/>', text(121, 302, "Module1", size=20, bold=True),
             *codebox(256, 66, 360, [("Sub TidyHeadings()", KW), ("  ' Bold", NOTE_C), '  Range("A1:D1") _', "    .Font.Bold = True", ("End Sub", KW)], size=20, lh=38), f'<rect x="256" y="278" width="360" height="100" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>', text(436, 336, "Your code is here", size=23, bold=True), arrow("M180 295H250", width=5)]
    write("visual-basic-editor.svg", svg(alt, parts + banner("Double-click a module to see its code")))

    # L4, 2. Object, property, method
    alt = "Two lines of code in parts. Range A1 to D1, Font, Bold = True: object, property and value. Columns A to D, AutoFit: object and method"
    parts = [text(320, 40, "Read around the dot", size=26, bold=True)]
    for y, bits in ((84, ((20, 270, 'Range("A1:D1")', BLUE, "Object"), (300, 200, ".Font.Bold", AMBER, "Property"), (510, 110, "= True", WHITE_BOX, "New value"))), (244, ((20, 270, 'Columns("A:D")', BLUE, "Object"), (300, 200, ".AutoFit", GREEN, "Method")))):
        for x, w, t, col, n in bits:
            parts += [box(x, y, w, 62, col, rx=8, sw=2), text(x + w / 2, y + 40, t, size=25, bold=True, mono=True), text(x + w / 2, y + 96, n, size=23, bold=True)]
    parts += [text(560, 270, "An action:", size=21), text(560, 298, "no = sign", size=21, bold=True)]
    write("object-property-method.svg", svg(alt, parts + banner("Thing . what you change or do")))

    # L4, 3. Recorded or short
    alt = "Recorded code: Range A1 to D1 Select, then Selection Font Bold = True. Short code: Range A1 to D1 Font Bold = True. Both do the same"
    parts = [text(320, 44, "Recorded: two lines", size=25, bold=True), *codebox(40, 62, 560, ['Range("A1:D1").Select', "Selection.Font.Bold = True"], size=26, lh=46), arrow("M320 180V220", width=6), text(320, 262, "Short: one line", size=25, bold=True), *codebox(40, 280, 560, ['Range("A1:D1").Font.Bold = True'], size=26, lh=50)]
    write("recorded-or-short.svg", svg(alt, parts + banner("The result is the same")))

    # L5, 1. RGB
    alt = "Six colours with their numbers: red 255, 0, 0; green 0, 176, 80; blue 0, 112, 192; yellow 255, 255, 0; white 255, 255, 255; black 0, 0, 0"
    parts = [text(320, 40, "RGB(red, green, blue)", size=28, bold=True, mono=True)]
    for k, (n, rgb, ink) in enumerate((("Red", (255, 0, 0), "#ffffff"), ("Green", (0, 176, 80), "#000000"), ("Blue", (0, 112, 192), "#ffffff"), ("Yellow", (255, 255, 0), "#000000"), ("White", (255, 255, 255), "#000000"), ("Black", (0, 0, 0), "#ffffff"))):
        x, y = 20 + k % 3 * 204, 64 + k // 3 * 166
        parts += [f'<rect x="{x}" y="{y}" width="192" height="100" rx="8" fill="rgb{rgb}" stroke="{INK}" stroke-width="2"/>', text(x + 96, y + 60, n, size=27, bold=True, fill=ink), text(x + 96, y + 130, ", ".join(map(str, rgb)), size=24, bold=True)]
    write("rgb-colours.svg", svg(alt, parts + banner("0 is nothing, 255 is the most")))

    # L5, 2. Debug
    alt = "Code with one yellow line, Range A1 to D1 Font Bald = True. The word should be Bold. Debug shows the line where the macro stopped"
    parts = [text(320, 40, "The macro stopped here", size=26, bold=True), *codebox(20, 60, 600, [("Sub TidyHeadings()", KW), ("  ' Make the headings stand out", NOTE_C), '  Range("A1:D1").Font.Bald = True', '  Columns("A:D").AutoFit', ("End Sub", KW)], size=25, lh=46, hot=2), arrow("M420 322V208", width=5), box(250, 324, 330, 56, AMBER, rx=8, sw=2), text(415, 360, "Bald? It must be Bold!", size=24, bold=True)]
    write("debug-yellow-line.svg", svg(alt, parts + banner("Correct the line, then Run > Reset")))

    # L6, 1. If
    alt = "A question, Is the stock less than 10? Yes goes to Order. No goes to OK. Both paths meet at End If"
    parts = [box(150, 24, 340, 74, AMBER, rx=37, sw=2), text(320, 70, "Is the stock < 10?", size=27, bold=True), arrow("M210 98L160 176", width=6), arrow("M430 98L480 176", width=6), text(140, 140, "Yes", size=25, bold=True), text(498, 140, "No", size=25, bold=True),
             box(40, 184, 240, 70, GREEN, rx=8, sw=2), text(160, 228, "Order", size=28, bold=True), box(360, 184, 240, 70, BLUE, rx=8, sw=2), text(480, 228, "OK", size=28, bold=True), text(160, 284, "Then", size=24, bold=True, mono=True), text(480, 284, "Else", size=24, bold=True, mono=True), arrow("M190 296L262 336", width=6), arrow("M450 296L378 336", width=6), *pill(240, 336, 160, "End If", GREY_BOX, h=50, size=25)]
    write("if-then-else-paths.svg", svg(alt, parts + banner("Only one of the two paths runs")))

    # L6, 2. Loop
    alt = "A list with rows 2 to 5. The variable i points to row 2, then 3, then 4, then 5. After Next i, the loop goes back to For"
    parts = [text(320, 40, "i goes down the list", size=26, bold=True), *tbl(300, 70, [150, 90], [["Item", "Stock"], ["Tea bags", "42"], ["Scones", "8"], ["Soup", "12"], ["Bread", "6"]], h=56, size=24, arrows=False)]
    parts.append(text(282, 107, "1", size=22, bold=True, anchor="end"))
    for k in range(4):
        parts += [*pill(140, 132 + k * 56, 96, f"i = {k + 2}", AMBER, h=44, size=24), arrow(f"M240 {154 + k * 56}H290", width=5)]
    parts += [f'<path d="M136 322H78V154" fill="none" stroke="{INK}" stroke-width="5"/>', arrow("M78 154H132", width=5), text(66, 246, "Next", size=23, bold=True, anchor="end")]
    write("loop-down-the-rows.svg", svg(alt, parts + banner("The same lines run again for each row")))

    # L6, 3. Last row
    alt = "Column A with a list that ends in row 11. An arrow goes up from the bottom of the sheet and stops at row 11, the last filled cell"
    parts = [text(320, 36, "Start at the bottom and go up", size=26, bold=True)]
    for k, (r, v) in enumerate((("9", "Coffee"), ("10", "Butter"), ("11", "Jam"), ("12", ""), ("13", ""), ("...", ""), ("1048576", ""))):
        y = 56 + k * 48
        parts += [text(228, y + 32, r, size=22, bold=True, anchor="end"), f'<rect x="240" y="{y}" width="160" height="48" fill="{"#fde68a" if r == "11" else "#ffffff"}" stroke="{EDGE}" stroke-width="1.5"/>', text(320, y + 32, v, size=24, bold=r == "11")]
    parts += [arrow("M440 366V188", width=7), text(462, 270, "End(xlUp)", size=25, bold=True, mono=True, anchor="start"), text(420, 168, "\u2190 row 11", size=24, bold=True, anchor="start")]
    write("find-the-last-row.svg", svg(alt, parts + banner("It works for 10 rows or 10,000")))

    # L7. Copy a module
    alt = "Project Explorer with two workbooks. Module2 is dragged from CopperKettle.xlsm to RiverShop.xlsm, and a copy of Module2 is there"
    parts = [text(320, 38, "Drag the module to the other workbook", size=25, bold=True)]
    for x, n, mods in ((20, "CopperKettle.xlsm", ("Module1", "Module2")), (340, "RiverShop.xlsm", ("Module2",))):
        parts += [f'<rect x="{x}" y="60" width="280" height="320" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="2"/>', *pill(x, 60, 280, n, BLUE, h=52, size=24), text(x + 24, 150, "Sheets", size=22, anchor="start"), text(x + 24, 192, "Modules", size=22, anchor="start", bold=True)]
        for k, m in enumerate(mods):
            hot = m == "Module2"
            parts += pill(x + 60, 212 + (k if x == 20 else 1) * 66, 170, m, AMBER if hot else GREY_BOX, h=50, size=24)
    parts.append(arrow("M254 303H392", width=7))
    write("copy-a-module.svg", svg(alt, parts + banner("Now each workbook has its own copy")))


def flag(x, y, s=1.0):
    return [f'<path d="M{x} {y}v{-46 * s:.0f}" stroke="{INK}" stroke-width="4"/><path d="M{x} {y - 46 * s:.0f}h{34 * s:.0f}l{-9 * s:.0f} {12 * s:.0f}l{9 * s:.0f} {12 * s:.0f}h{-34 * s:.0f}z" fill="#dc2626" stroke="{INK}" stroke-width="2"/>']


def section_10():
    # Course page picture
    alt = "A clock with 50 minutes, a list of tasks with ticks and one flag, and a bar for each exam area"
    parts = [f'<circle cx="98" cy="108" r="78" fill="#ffffff" stroke="{INK}" stroke-width="6"/><path d="M98 108V52M98 108L58 85" stroke="{INK}" stroke-width="7" stroke-linecap="round" fill="none"/><circle cx="98" cy="108" r="7" fill="{INK}"/>', text(98, 226, "50 minutes", size=26, bold=True)]
    for k, t in enumerate(("Task 1", "Task 2", "Task 3")):
        parts += pill(206, 26 + k * 62, 250, t, AMBER if k == 1 else GREEN, h=52, size=25)
        parts += flag(420, 100 + 34) if k == 1 else [text(428, 62 + k * 62, "\u2713", size=32, bold=True)]
    for k, (w, col) in enumerate(((60, BLUE), (130, GREEN), (110, AMBER), (110, RED))):
        parts.append(f'<rect x="{26 + (0, 72, 214, 336)[k]}" y="258" width="{w}" height="50" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>')
    write("section-10-practice-exams.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. The exam screen
    alt = "The exam screen. At the top is a workbook. Under it is a panel with the time left, three task tabs and the text of the task"
    parts = [f'<rect x="20" y="20" width="600" height="440" rx="8" fill="#ffffff" stroke="{INK}" stroke-width="3"/>', *pill(20, 20, 600, "The workbook (Excel)", GREEN, h=48, size=24),
             *tbl(110, 90, [150, 110, 110], [["Book", "Kind", "Copies"], ["The Salt Road", "Crime", "3"], ["Moth Winter", "Travel", "2"]], h=42, size=21, arrows=False),
             f'<rect x="21" y="248" width="598" height="211" fill="#f3f4f6"/><path d="M20 248H620" stroke="{INK}" stroke-width="3"/>', text(40, 286, "Exam panel", size=24, bold=True, anchor="start"), *pill(450, 260, 150, "42:10 left", AMBER, h=42, size=22)]
    for k in range(3):
        parts += pill(40 + k * 122, 314, 112, f"Task {k + 1}", BLUE if k == 0 else WHITE_BOX, h=44, size=22)
    parts += [f'<rect x="40" y="370" width="560" height="70" fill="#ffffff" stroke="{INK}" stroke-width="2"/>', text(58, 414, "Show only the crime books.", size=25, anchor="start")]
    write("exam-screen.svg", svg(alt, parts))

    # L1, 2. Four areas
    alt = "Four bars. Workbook options 10 to 15 percent, data 30 to 35 percent, formulas and macros 25 to 30 percent, charts and tables 25 to 30 percent"
    parts = [text(320, 40, "How much of the exam?", size=26, bold=True)]
    for k, (t, a, b, col) in enumerate((("Workbook options", 10, 15, BLUE), ("Manage and format data", 30, 35, GREEN), ("Formulas and macros", 25, 30, AMBER), ("Charts and tables", 25, 30, RED))):
        y = 64 + k * 84
        parts += [text(24, y + 22, t, size=23, bold=True, anchor="start"), f'<rect x="24" y="{y + 32}" width="{b * 12}" height="34" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>', text(24 + b * 12 + 14, y + 58, f"{a}-{b}%", size=25, bold=True, anchor="start")]
    write("four-exam-areas.svg", svg(alt, parts + banner("Data is the biggest part")))

    # L1, 3. Read the task
    alt = "A task text with three marked parts: the cells D2 to D4, the title Games lost, and the word only"
    parts = [text(320, 40, "Look for three things", size=26, bold=True)]
    for k, (a, hot, b, why, col) in enumerate((("In", "D2:D4", ", work out ...", "The place", BLUE), ("The title is", "Games lost", ".", "The exact words", AMBER), ("Change", "only", "column B.", "The limit", RED))):
        y = 64 + k * 112
        parts += [box(20, y, 600, 98, WHITE_BOX, rx=10, sw=2)]
        w1, w2 = {"In": 36, "The title is": 134, "Change": 100}[a], {"D2:D4": 96, "Games lost": 156, "only": 78}[hot]
        parts += [text(40, y + 60, a, size=25, anchor="start"), box(40 + w1, y + 26, w2, 48, col, rx=6, sw=2), text(40 + w1 + w2 / 2, y + 60, hot, size=25, bold=True), text(48 + w1 + w2, y + 60, b, size=25, anchor="start"), text(602, y + 60, why, size=22, bold=True, anchor="end")]
    write("read-the-task.svg", svg(alt, parts + banner("Read all of it before you click")))

    # L1, 4. Mark and come back
    alt = "Four tasks in a row. Task 2 has a flag. An arrow goes on to tasks 3 and 4, and then back to task 2"
    parts = [text(320, 40, "One hard task is not the end", size=26, bold=True)]
    for k in range(4):
        hard = k == 1
        parts += [box(24 + k * 152, 150, 132, 100, AMBER if hard else GREEN, rx=10, sw=3), text(90 + k * 152, 192, f"Task {k + 1}", size=25, bold=True), text(90 + k * 152, 230, "skip" if hard else "\u2713", size=25, bold=True)]
        if k < 3:
            parts.append(arrow(f"M{156 + k * 152} 200H{174 + k * 152}", width=4))
    parts += [*flag(228, 146), text(278, 122, "Review", size=22, bold=True, anchor="start"), arrow("M546 254V330H242V260", width=6), text(394, 368, "then come back", size=25, bold=True)]
    write("mark-and-come-back.svg", svg(alt, parts + banner("Easy marks first")))


def lst_(x, y, ws, rows, h=42, size=21, hot=(), messy=False):
    """A small list. messy: no table look. Green headings show a table that Power Query made."""
    t = tbl(x, y, ws, rows, h=h, size=size, arrows=False, plain=messy, hot=hot)
    return t if messy else [v.replace(HEAD, "#107c41").replace(BAND, "#e2f0d9") for v in t]


def section_11():
    # Course page picture
    alt = "Two messy lists go into a box with three steps: clean, join, refresh. One clean table comes out"
    parts = [text(240, 36, "Excel remembers the steps", size=26, bold=True), *lst_(14, 66, [122], [["Product"], ["  red wool"], ["SILK"]], h=38, size=20, messy=True), *lst_(14, 206, [122], [["Product"], ["COTTON"], ["red WOOL"]], h=38, size=20, messy=True),
             arrow("M139 126L159 140"), arrow("M139 260L159 246")]
    for k, (t, c) in enumerate((("Clean", BLUE), ("Join", AMBER), ("Refresh", GREEN))):
        parts += pill(168, 112 + k * 56, 122, t, c, h=46, size=23)
    parts += [arrow("M296 192H324", width=5), *lst_(332, 102, [136], [["Product"], ["Red Wool"], ["Silk"], ["Cotton"]], h=46, size=21)]
    write("section-11-power-query.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. A clean copy
    alt = "Three parts from left to right: a messy list, a query with three steps, and a clean table. The messy list does not change"
    parts = [text(110, 56, "1. Source", size=25, bold=True), text(320, 56, "2. Query", size=25, bold=True), text(530, 56, "3. Clean copy", size=25, bold=True),
             *lst_(20, 84, [180], [["Product"], ["  blue wool"], ["Cotton"], ["cotton "], ["RED WOOL"]], h=50, size=23, messy=True), arrow("M204 208H234", width=5)]
    for k, t in enumerate(("Trim", "Fix capitals", "No repeats")):
        parts += pill(242, 100 + k * 80, 156, t, AMBER, h=58, size=23)
    parts += [arrow("M402 208H432", width=5), *lst_(440, 84, [180], [["Product"], ["Blue Wool"], ["Cotton"], ["Red Wool"]], h=50, size=23), text(110, 368, "stays the same", size=22, bold=True)]
    write("query-makes-a-clean-copy.svg", svg(alt, parts + banner("Next week, the same steps run again")))

    # L1, 2. The editor
    alt = "The Power Query Editor in parts: the ribbon at the top, the queries on the left, the data in the middle, and the name and the steps on the right"
    parts = [f'<rect x="14" y="14" width="612" height="370" fill="#ffffff" stroke="{INK}" stroke-width="3"/>', *pill(14, 14, 612, "Ribbon: Home, Transform, Add Column, View", GREEN, h=54, size=22),
             *pill(26, 82, 128, "Queries", BLUE, h=44, size=22), text(40, 162, "Prices", size=21, bold=True, anchor="start"),
             *tbl(170, 82, [132, 92], [["Product", "Price"], ["Red Wool", "6"], ["Blue Wool", "6"], ["Cotton", "4"], ["Needles", "3"], ["Buttons", "2"]], h=44, size=20, arrows=False),
             *pill(412, 82, 202, "Query Settings", BLUE, h=44, size=22), text(424, 158, "Name", size=20, bold=True, anchor="start"), f'<rect x="424" y="168" width="178" height="38" fill="#fde68a" stroke="{INK}" stroke-width="1.5"/>', text(434, 194, "Prices", size=21, anchor="start"),
             text(424, 240, "Applied Steps", size=20, bold=True, anchor="start"), text(434, 272, "Source", size=20, anchor="start"), text(434, 302, "Changed Type", size=20, anchor="start"), f'<path d="M14 356H626" stroke="{LINE}" stroke-width="1.5"/>', text(28, 377, "2 COLUMNS, 5 ROWS", size=18, anchor="start")]
    write("power-query-editor.svg", svg(alt, parts + banner("Queries, data, steps", col=BLUE)))

    # L2, 1. Applied Steps
    alt = "The list Applied Steps with five steps, from Source to Removed Duplicates. The last one has an X beside it"
    parts = [f'<rect x="130" y="20" width="380" height="366" rx="8" fill="#f3f4f6" stroke="{INK}" stroke-width="2"/>', text(152, 60, "APPLIED STEPS", size=24, bold=True, anchor="start")]
    for k, t in enumerate(("Source", "Changed Type", "Trimmed Text", "Capitalized Each Word", "Removed Duplicates")):
        on = k == 4
        parts += [f'<rect x="146" y="{76 + k * 60}" width="348" height="52" fill="{"#fde68a" if on else "#ffffff"}" stroke="{INK if on else LINE}" stroke-width="{2.5 if on else 1.5}"/>', text(194, 110 + k * 60, t, size=24, bold=on, anchor="start")]
        if on:
            parts.append(text(168, 111 + k * 60, "\u2717", size=26, bold=True, fill="#b91c1c"))
    write("applied-steps-list.svg", svg(alt, parts + banner("Click the X to remove a step", col=AMBER)))

    # L2, 2. Trim and capitals
    alt = "Three names before and after. Trim takes away the spaces, and Capitalize Each Word fixes the letters: Blue Wool, Red Wool, Cotton"
    parts = []
    for x, t in ((112, "Before"), (320, "Trim"), (528, "Each Word")):
        parts.append(text(x, 54, t, size=25, bold=True))
    for k, (a, b, c, l, r) in enumerate((("blue wool", "blue wool", "Blue Wool", 2, 0), ("RED WOOL", "RED WOOL", "Red Wool", 0, 0), ("cotton", "cotton", "Cotton", 0, 1))):
        y = 76 + k * 104
        parts += [box(20, y, 184, 76, RED, rx=6, sw=2), box(228, y, 184, 76, AMBER, rx=6, sw=2), box(436, y, 184, 76, GREEN, rx=6, sw=2)]
        w = 22 * l
        parts += [f'<rect x="{34 + i * 22}" y="{y + 26}" width="17" height="24" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/>' for i in range(l)]
        parts += [text(34 + w, y + 47, a, size=24, anchor="start")]
        if r:
            parts.append(f'<rect x="108" y="{y + 26}" width="17" height="24" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/>')
        parts += [text(242, y + 47, b, size=24, anchor="start"), text(450, y + 47, c, size=24, bold=True, anchor="start")]
    parts.append(text(320, 384, "A red box is an extra space", size=20))
    write("trim-and-capitals.svg", svg(alt, parts + banner("Now the same product has one name")))

    # L3, 1. Append
    alt = "The list North has two rows and the list South has two rows. After Append, one list has all four rows"
    H = ["Order", "Product"]
    parts = [text(160, 40, "North", size=25, bold=True), *lst_(40, 54, [90, 150], [H, ["N01", "Red Wool"], ["N03", "Cotton"]], h=46, size=22), text(160, 238, "South", size=25, bold=True), *lst_(40, 252, [90, 150], [H, ["S02", "Red Wool"], ["S05", "Needles"]], h=46, size=22),
             arrow("M288 122L344 160", width=6), arrow("M288 320L344 282", width=6), text(480, 76, "AllSales", size=25, bold=True), *lst_(360, 92, [90, 150], [H, ["N01", "Red Wool"], ["N03", "Cotton"], ["S02", "Red Wool"], ["S05", "Needles"]], h=50, size=22)]
    write("append-puts-rows-under.svg", svg(alt, parts + banner("2 rows + 2 rows = 4 rows")))

    # L3, 2. Another heading
    alt = "North has the heading Product and South has the heading Item. After Append there are two columns, and each has null where the other list has names"
    parts = [text(160, 40, "North", size=25, bold=True), *lst_(40, 54, [90, 150], [H, ["N01", "Red Wool"]], h=48, size=22), text(480, 40, "South", size=25, bold=True), *lst_(360, 54, [90, 150], [["Order", "Item"], ["S05", "Needles"]], h=48, size=22, hot=[(0, 1)]),
             arrow("M160 156V194", width=6), arrow("M480 156V194", width=6), *lst_(90, 204, [110, 175, 175], [["Order", "Product", "Item"], ["N01", "Red Wool", "null"], ["S05", "null", "Needles"]], h=56, size=24, hot=[(0, 2), (1, 2), (2, 1)])]
    write("append-other-heading.svg", svg(alt, parts + banner("Other heading = extra column", col=RED)))

    # L4, 1. Merge
    alt = "The list Sales has Product and Packs. The list Prices has Product and Price. After Merge, Sales has the column Price too"
    parts = [text(145, 40, "Sales", size=25, bold=True), *lst_(30, 54, [140, 90], [["Product", "Packs"], ["Cotton", "4"], ["Needles", "2"]], h=44, size=22, hot=[(1, 0), (2, 0)]), text(495, 40, "Prices", size=25, bold=True), *lst_(380, 54, [140, 90], [["Product", "Price"], ["Cotton", "4"], ["Needles", "3"]], h=44, size=22, hot=[(1, 0), (2, 0)]),
             f'<path d="M264 120H376M264 164H376" stroke="#b45309" stroke-width="4" stroke-dasharray="9 7" fill="none"/>', text(320, 106, "match", size=21, bold=True, fill="#b45309"), arrow("M320 190V230", width=6), *lst_(145, 240, [150, 100, 100], [["Product", "Packs", "Price"], ["Cotton", "4", "4"], ["Needles", "2", "3"]], h=48, size=23)]
    write("merge-adds-a-column.svg", svg(alt, parts + banner("The same rows, and one more column")))

    # L4, 2. Join kinds
    alt = "Three sales: Cotton, Silk and Buttons. Silk has no price. Left Outer keeps all three rows, with null for Silk. Left Anti keeps only Silk"
    parts = [text(320, 38, "Silk is not in the price list", size=25, bold=True)]
    for x, t, col, rows_, hot, note in ((20, "Left Outer", GREEN, [["Product", "Price"], ["Cotton", "4"], ["Silk", "null"], ["Buttons", "2"]], [(2, 0), (2, 1)], "All the sales"), (340, "Left Anti", AMBER, [["Product", "Price"], ["Silk", "null"]], [(1, 0), (1, 1)], "Only what is missing")):
        parts += [*pill(x, 58, 280, t, col, h=50, size=25), *lst_(x + 15, 124, [140, 110], rows_, h=50, size=23, hot=hot), text(x + 140, 366, note, size=23, bold=True)]
    write("left-outer-or-left-anti.svg", svg(alt, parts + banner("Use Left Anti to find problems", col=BLUE)))

    # L5, 1. Unpivot
    alt = "A table with North and South down the side and Jan and Feb across the top. After Unpivot, there is a list with four rows: Shop, Month, Sales"
    parts = [text(145, 76, "Crosstab", size=25, bold=True), *tbl(20, 92, [100, 75, 75], [["Shop", "Jan", "Feb"], ["North", "40", "35"], ["South", "28", "31"]], h=56, size=23, arrows=False, hot=[(0, 1), (0, 2)]), arrow("M280 176H328", width=6),
             text(480, 40, "List", size=25, bold=True), *lst_(340, 54, [95, 95, 90], [["Shop", "Month", "Sales"], ["North", "Jan", "40"], ["North", "Feb", "35"], ["South", "Jan", "28"], ["South", "Feb", "31"]], h=62, size=23, hot=[(1, 1), (2, 1), (3, 1), (4, 1)])]
    write("unpivot-turns-columns-into-rows.svg", svg(alt, parts + banner("One row for each number")))

    # L5, 2. Other columns
    alt = "The column Shop is selected and stays. Jan, Feb, Mar and the new column Apr all turn into rows"
    parts = [text(320, 40, "Select what stays", size=26, bold=True), *tbl(60, 120, [140, 95, 95, 95, 95], [["Shop", "Jan", "Feb", "Mar", "Apr"], ["North", "40", "35", "52", "47"], ["South", "28", "31", "30", "33"], ["Online", "15", "22", "26", "29"]], h=48, size=23, arrows=False, hot=[(r, 4) for r in range(4)]),
             f'<rect x="58" y="118" width="144" height="196" fill="none" stroke="#107c41" stroke-width="6"/>', *pill(60, 60, 140, "stays", GREEN, h=44, size=23), *pill(208, 60, 372, "other columns", BLUE, h=44, size=23), text(130, 348, "Shop", size=23, bold=True), text(532, 348, "new", size=23, bold=True, fill="#b45309"), text(340, 348, "all of these turn into rows", size=22)]
    write("unpivot-other-columns.svg", svg(alt, parts + banner("Next month is included too")))

    # L6, 1. Refresh
    alt = "New rows go into the messy list. Refresh runs all the steps again, and the clean table gets the new rows"
    parts = [text(110, 50, "Source", size=25, bold=True), *lst_(20, 66, [180], [["Product"], ["Cotton"], ["RED WOOL"], ["cotton"], ["red wool"]], h=52, size=23, messy=True, hot=[(3, 0), (4, 0)]), text(110, 358, "2 new rows", size=22, bold=True, fill="#b45309"), arrow("M204 196H230", width=5),
             box(238, 128, 164, 136, AMBER, rx=14, sw=3), text(320, 182, "Refresh", size=27, bold=True), text(320, 222, "all the steps", size=22), arrow("M406 196H432", width=5),
             text(530, 50, "Clean table", size=25, bold=True), *lst_(440, 66, [180], [["Product"], ["Cotton"], ["Red Wool"], ["Cotton"], ["Red Wool"]], h=52, size=23, hot=[(3, 0), (4, 0)])]
    write("refresh-runs-the-steps.svg", svg(alt, parts + banner("One click does all the work")))

    # L6, 2. From Folder
    alt = "A folder with the files Week1.csv and Week2.csv. An arrow goes to one list with the rows of both files"
    parts = [f'<path d="M20 96v-26q0 -10 10 -10h80l22 26h118q10 0 10 10v250q0 10 -10 10H30q-10 0 -10 -10z" fill="#fde68a" stroke="{INK}" stroke-width="3"/>', text(140, 126, "Weeks", size=25, bold=True)]
    for k in range(2):
        parts += pill(48, 150 + k * 92, 184, f"Week{k + 1}.csv", WHITE_BOX, h=70, size=24)
    parts += [arrow("M268 226H322", width=7), text(480, 46, "Stall", size=25, bold=True), *lst_(334, 60, [146, 140], [["File", "Product"], ["Week1.csv", "Red Wool"], ["Week1.csv", "Cotton"], ["Week2.csv", "Cotton"], ["Week2.csv", "Needles"], ["...", "..."]], h=53, size=22)]
    write("one-list-from-a-folder.svg", svg(alt, parts + banner("Add Week3.csv and click Refresh")))


def tcard(x, y, w, name, cols, hot=(), h=36, size=21):
    """A table as a box, as in Diagram View: the name on top and the columns under it."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{44 + len(cols) * h}" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>', f'<path d="M{x} {y + 44}v-38q0 -6 6 -6h{w - 12}q6 0 6 6v38z" fill="{HEAD}" stroke="{INK}" stroke-width="2.5"/>', text(x + w / 2, y + 30, name, size=23, bold=True, fill="#ffffff")]
    for k, c in enumerate(cols):
        if k in hot:
            out.append(f'<rect x="{x + 4}" y="{y + 47 + k * h}" width="{w - 8}" height="{h - 4}" fill="#fde68a"/>')
        out.append(text(x + 14, y + 44 + k * h + h / 2 + size * 0.35, c, size=size, bold=k in hot, anchor="start"))
    return out


def link(d, one, many):
    """A relationship line with 1 and * at its ends."""
    return [f'<path d="{d}" fill="none" stroke="#b45309" stroke-width="5"/>', *(x for (cx, cy), t in ((one, "1"), (many, "*")) for x in (f'<circle cx="{cx}" cy="{cy}" r="16" fill="#ffffff" stroke="#b45309" stroke-width="3"/>', text(cx, cy + (8 if t == "1" else 14), t, size=22 if t == "1" else 30, bold=True, fill="#b45309")))]


def section_12():
    import make_excel_expert_section12 as S
    P, tot = S.PAID_BY, S.PAID
    # Course page picture
    alt = "A table Orders in the middle, linked to the tables Products and Shops. Under them are a measure and a line of Python code"
    parts = [text(240, 34, "Tables that work together", size=26, bold=True), *link("M136 116H178", (134, 116), (180, 116)), *link("M344 116H302", (346, 116), (300, 116)),
             *tcard(10, 54, 106, "Products", ["Product", "Price"], h=34, size=20), *tcard(198, 54, 84, "Orders", ["Shop", "Packs"], h=34, size=20), *tcard(364, 54, 106, "Shops", ["Shop", "Manager"], h=34, size=20),
             box(30, 190, 420, 54, BLUE, rx=10, sw=2), text(240, 225, "=SUM(Orders[Paid])", size=25, bold=True, mono=True), box(30, 262, 420, 54, GREEN, rx=10, sw=2), text(240, 297, 'df["Packs"].sum()', size=25, bold=True, mono=True)]
    write("section-12-power-pivot-and-python.svg", svg(alt, parts, h=340, w=480))

    # L1, 1. The Data Model
    alt = "The tables Orders, Products and Shops go into a box called Data Model. One pivot table comes out of it"
    parts = []
    for k, t in enumerate(("Orders", "Products", "Shops")):
        parts += [*pill(20, 60 + k * 104, 150, t, BLUE, h=66, size=25), arrow(f"M174 {93 + k * 104}L222 {(150, 197, 244)[k]}", width=5)]
    parts += [box(230, 100, 170, 194, AMBER, rx=16, sw=3), text(315, 188, "Data", size=30, bold=True), text(315, 226, "Model", size=30, bold=True), arrow("M404 197H430", width=5), text(531, 64, "Pivot table", size=25, bold=True),
              *pvt(436, 82, [112, 78], [["Manager", "Packs"], ["Ines", "27"], ["Omar", "10"], ["Total", "37"]], h=58, size=21)]
    write("three-tables-one-pivot.svg", svg(alt, parts + banner("One pivot table can use them all")))

    # L1, 2. Fact or lookup
    alt = "Orders is a long fact table with a new row for each sale. Products is a short lookup table with one row for each soap"
    parts = [*pill(20, 20, 300, "Fact table: Orders", BLUE, h=48, size=23), *tbl(20, 82, [80, 130, 90], [["Order", "ProductID", "Packs"], ["1001", "P1", "4"], ["1002", "P3", "2"], ["1003", "P2", "3"], ["1004", "P1", "4"], ["1005", "P4", "1"], ["...", "...", "..."]], h=38, size=21, arrows=False),
             *pill(350, 20, 270, "Lookup table: Products", AMBER, h=48, size=22), *tbl(350, 82, [50, 135, 85], [["ID", "Product", "Price"], ["P1", "Lavender", "4"], ["P2", "Oatmeal", "3"], ["P3", "Rose Box", "12"], ["P4", "Citrus Box", "10"]], h=38, size=21, arrows=False),
             text(485, 304, "one row for each soap", size=22), text(170, 382, "a new row for each sale", size=22)]
    write("fact-table-or-lookup-table.svg", svg(alt, parts + banner("What happened, and what it is", y=410)))

    # L2, 1. The relationship
    alt = "The table Orders and the table Products. A line goes from ProductID in Orders to ProductID in Products"
    parts = [*link("M260 178H380", (376, 178), (264, 178)), *tcard(30, 30, 216, "Orders", ["Order", "Customer", "ProductID", "Shop", "Packs"], hot=(2,), h=42, size=23), *tcard(394, 114, 216, "Products", ["ProductID", "Product", "Kind", "Price"], hot=(0,), h=42, size=23),
             text(138, 326, "foreign column", size=23, bold=True, fill="#b45309"), text(502, 366, "primary column", size=23, bold=True, fill="#b45309")]
    write("a-line-between-two-tables.svg", svg(alt, parts + banner("The same ID in both tables")))

    # L2, 2. One to many
    alt = "One row, P1 Lavender, in Products. Three lines go from it to three orders of P1"
    parts = [text(150, 50, "Products", size=25, bold=True), text(478, 50, "Orders", size=25, bold=True), *tbl(20, 156, [60, 200], [["ID", "Product"], ["P1", "Lavender"]], h=52, size=24, arrows=False, hot=[(1, 0), (1, 1)]),
             *tbl(370, 68, [90, 60, 92], [["Order", "ID", "Packs"], ["1001", "P1", "4"], ["1004", "P1", "4"], ["1008", "P1", "2"]], h=74, size=23, arrows=False, hot=[(1, 1), (2, 1), (3, 1)])]
    parts += [arrow(f"M284 234L362 {180 + k * 74}", width=5) for k in range(3)]
    write("one-soap-many-orders.svg", svg(alt, parts + banner("One soap, many orders")))

    # L2, 3. Diagram View
    alt = "Diagram View with Orders in the middle. One line goes to Products and one line goes to Shops"
    parts = [f'<rect x="10" y="10" width="620" height="376" fill="#f3f4f6" stroke="{INK}" stroke-width="2.5"/>', *link("M190 128H214V206H228", (190, 128), (228, 206)), *link("M450 128H426V242H412", (450, 128), (412, 242)),
             *tcard(24, 64, 150, "Products", ["ProductID", "Product", "Kind", "Price"], hot=(0,), h=38), *tcard(244, 64, 152, "Orders", ["Order", "Customer", "ProductID", "Shop", "Packs"], hot=(2, 3), h=38), *tcard(466, 64, 150, "Shops", ["Shop", "Manager"], hot=(0,), h=38)]
    write("diagram-view-three-tables.svg", svg(alt, parts + banner("Every line is one relationship", col=BLUE)))

    # L2, 4. Blank
    alt = "Orders has the ID P5. The table Products stops at P4. In the pivot table, the packs of P5 are beside (blank)"
    parts = [text(110, 44, "Orders", size=25, bold=True), *tbl(20, 60, [80, 100], [["ID", "Packs"], ["P4", "1"], ["P5", "4"], ["P5", "6"]], h=42, size=23, arrows=False, hot=[(2, 0), (2, 1), (3, 0), (3, 1)]), text(110, 258, "Who is P5?", size=24, bold=True, fill="#b91c1c"),
             text(400, 44, "Products", size=25, bold=True), *tbl(290, 60, [70, 160], [["ID", "Product"], ["P3", "Rose Box"], ["P4", "Citrus Box"]], h=50, size=23, arrows=False), f'<rect x="290" y="212" width="230" height="46" fill="none" stroke="#b91c1c" stroke-width="3" stroke-dasharray="9 7"/>', text(405, 243, "no P5", size=22, bold=True, fill="#b91c1c"),
             text(110, 326, "Pivot table", size=25, bold=True), *pvt(200, 276, [220, 100], [["Row Labels", "Packs"], ["(blank)", str(S.PACKS_BY["(blank)"])]], h=50, size=23, hot=[(1, 0), (1, 1)])]
    write("why-is-there-a-blank-row.svg", svg(alt, parts + banner("Add P5 to Products", col=RED)))

    # L3, 1. RELATED
    alt = "RELATED follows the line from an order of P3 to Products and brings back the price 12. Then 2 packs times 12 is 24"
    parts = [text(150, 44, "Orders", size=25, bold=True), *tbl(20, 60, [80, 90, 90], [["ID", "Packs", "Paid"], ["P3", "2", "24"]], h=60, size=24, arrows=False, hot=[(1, 0), (1, 2)]), text(500, 44, "Products", size=25, bold=True), *tbl(380, 60, [80, 160], [["ID", "Price"], ["P2", "3"], ["P3", "12"], ["P4", "10"]], h=60, size=24, arrows=False, hot=[(2, 0), (2, 1)]),
             arrow("M60 184V210H372", width=5), text(215, 200, "find P3", size=22, bold=True, fill="#b45309"), arrow("M540 304V340H320", width=5), text(430, 330, "price 12", size=22, bold=True, fill="#15803d"), box(24, 300, 288, 74, WHITE_BOX, rx=8, sw=2), text(168, 347, "2 × 12 = 24", size=30, bold=True)]
    write("related-brings-the-price.svg", svg(alt, parts + banner("RELATED follows the relationship")))

    # L3, 2. A measure
    alt = f"The measure Total Sales in a pivot table. The row Lavender shows {P['Lavender']}, the row Rose Box shows {P['Rose Box']}, and the Grand Total shows {tot}"
    parts = [box(20, 16, 600, 54, AMBER, rx=10, sw=2), text(320, 52, "Total Sales =SUM(Orders[Paid])", size=26, bold=True, mono=True), *pvt(20, 88, [170, 130], [["Row Labels", "Total Sales"], *[[k, str(P[k])] for k in sorted(P)], ["Grand Total", str(tot)]], h=42, size=22, hot=[(2, 1), (5, 1), (6, 1)]),
             *(x for y, t in ((130 + 63 - 8, "orders of Lavender"), (130 + 189 - 8, "orders of Rose Box"), (130 + 231, "all the orders")) for x in (arrow(f"M392 {y - 2}H330", width=4), *pill(400, y - 24, 220, t, GREEN, h=42, size=21)))]
    write("one-measure-many-cells.svg", svg(alt, parts + banner("One formula, a new answer in each row")))

    # L3, 3. DISTINCTCOUNT
    alt = "Five orders from Ada, Ben, Ada, Cleo and Dev. COUNT says 5 orders. DISTINCTCOUNT says 4 customers"
    parts = [*tbl(20, 24, [90, 130], [["Order", "Customer"], ["1001", "Ada"], ["1002", "Ben"], ["1003", "Ada"], ["1004", "Cleo"], ["1005", "Dev"]], h=58, size=24, arrows=False, hot=[(1, 1), (3, 1)]),
             box(290, 40, 330, 140, GREY_BOX, rx=14, sw=3), text(455, 88, "Count the orders", size=24), text(455, 152, "5", size=54, bold=True), box(290, 214, 330, 140, GREEN, rx=14, sw=3), text(455, 262, "DISTINCTCOUNT", size=26, bold=True), text(455, 326, "4", size=54, bold=True)]
    write("count-each-customer-once.svg", svg(alt, parts + banner("Ada bought twice, but she is one person", col=AMBER)))

    # L4, 1. Filter context
    may = S.paid_([r for r in S.SALES if r["Month"] == "May" and r["Product"] == "Lavender"])
    mays = {k: S.paid_([r for r in S.SALES if r["Month"] == "May" and r["Product"] == k]) for k in sorted(P)}
    alt = "A pivot table with products in the rows and the slicer set to May. An arrow goes to the cell Lavender. It uses only the orders with Lavender and May"
    parts = [*slicerbox(12, 24, 180, "Month", ["June", "May"], ["May"]), *pvt(214, 24, [180, 140], [["Row Labels", "Total Sales"], *[[k, str(v)] for k, v in mays.items()], ["Grand Total", str(sum(mays.values()))]], h=42, size=22, hot=[(2, 0), (2, 1)]),
             *pill(20, 340, 240, "Product: Lavender", AMBER, h=46, size=23), text(285, 371, "+", size=30, bold=True), *pill(310, 340, 160, "Month: May", AMBER, h=46, size=23), text(494, 371, "=", size=30, bold=True), *pill(520, 340, 100, str(may), GREEN, h=46, size=26)]
    write("the-filters-of-one-cell.svg", svg(alt, parts + banner("The row and the slicer work together", col=BLUE)))

    # L4, 2. CALCULATE in parts
    alt = "CALCULATE in two parts. The first part, Total Sales, says what to work out. The second part, Kind is Gift, says which rows to use"
    parts = [text(320, 62, "=CALCULATE(", size=36, bold=True, mono=True), box(60, 90, 520, 66, BLUE, rx=10, sw=3), text(320, 135, "[Total Sales],", size=34, bold=True, mono=True), text(320, 190, "what to work out", size=24, bold=True),
             box(60, 222, 520, 66, AMBER, rx=10, sw=3), text(320, 266, 'Products[Kind]="Gift"', size=34, bold=True, mono=True), text(320, 322, "which rows to use", size=24, bold=True), text(320, 372, ")", size=36, bold=True, mono=True)]
    write("the-parts-of-calculate.svg", svg(alt, parts + banner("The same measure, with a new filter")))

    # L4, 3. Replace
    g, e = S.GIFT, tot - S.GIFT
    alt = f"A pivot table with Everyday and Gift in the rows. Total Sales shows {e} and {g}. Gift Sales shows {g} in both rows"
    parts = [*pvt(20, 40, [190, 160, 160], [["Row Labels", "Total Sales", "Gift Sales"], ["Everyday", str(e), str(g)], ["Gift", str(g), str(g)], ["Grand Total", str(tot), str(g)]], h=58, size=25, hot=[(1, 2)]), arrow("M590 316V127H540", width=5),
             box(20, 318, 600, 64, WHITE_BOX, rx=10, sw=2), text(320, 358, "The row says Everyday. The measure says Gift.", size=22, bold=True)]
    write("calculate-replaces-the-filter.svg", svg(alt, parts + banner("CALCULATE wins", col=AMBER)))

    # L4, 4. ALL
    m = P["Mint"]
    alt = f"Mint sold {m}. All the products sold {tot}. {m} divided by {tot} is {S.SHARE['Mint']} percent"
    parts = [box(20, 40, 180, 130, BLUE, rx=14, sw=3), text(110, 86, "Mint", size=25), text(110, 146, str(m), size=48, bold=True), text(228, 122, "÷", size=48, bold=True), box(256, 40, 180, 130, AMBER, rx=14, sw=3), text(346, 86, "ALL(Products)", size=23, bold=True, mono=False), text(346, 146, str(tot), size=48, bold=True), text(462, 122, "=", size=48, bold=True), box(488, 40, 132, 130, GREEN, rx=14, sw=3), text(554, 86, "Share", size=25), text(554, 146, f"{S.SHARE['Mint']}%", size=42, bold=True)]
    x, order = 20, sorted(P, key=P.get, reverse=True)
    for k, c in zip(order, ("#93c5fd", "#86efac", "#fde68a", "#fdba74", "#ddd6fe")):
        w = 6 * S.SHARE[k]
        parts += [f'<rect x="{x}" y="226" width="{w}" height="80" fill="{c}" stroke="{INK}" stroke-width="2"/>', text(x + w / 2, 275, f"{S.SHARE[k]}%", size=22, bold=True)]
        parts.append(text(min(x + w / 2, 566), 336 if order.index(k) % 2 == 0 else 366, k, size=20))
        x += w
    write("a-share-of-the-total.svg", svg(alt, parts + banner("All the shares add up to 100%")))

    # L5, 1. The cloud
    alt = "A cell with Python code. The code and the table go to a cloud, and the result comes back to the sheet"
    parts = [text(130, 54, "Your sheet", size=25, bold=True), f'<rect x="20" y="72" width="230" height="270" fill="#ffffff" stroke="{INK}" stroke-width="3"/>', box(36, 92, 198, 60, GREEN, rx=4, sw=2), text(135, 130, "PY  code", size=25, bold=True, mono=True), box(36, 176, 198, 60, BLUE, rx=4, sw=2), text(135, 214, "table Orders", size=24), box(36, 260, 198, 60, AMBER, rx=4, sw=2), text(135, 299, "37", size=28, bold=True),
             f'<path d="M440 316q-46 0 -46 -44q0 -40 40 -44q4 -62 68 -62q46 0 60 40q56 -2 56 54q0 56 -52 56z" fill="#e0f2fe" stroke="{INK}" stroke-width="3"/>', text(506, 258, "Python runs", size=23, bold=True), text(506, 290, "here", size=23, bold=True), text(506, 140, "Microsoft's cloud", size=24, bold=True),
             arrow("M256 164H386L412 208", width=5), text(318, 150, "code + table", size=20), arrow("M404 306H342V290H258", width=5), text(328, 334, "result", size=20)]
    write("python-runs-in-the-cloud.svg", svg(alt, parts + banner("No internet, no Python in Excel", col=RED)))

    # L5, 2. Object or value
    alt = "On the left, one cell with a card and the word DataFrame. On the right, the same result as an Excel value: shops and packs in normal cells"
    parts = [*pill(20, 24, 285, "Python object", BLUE, h=54, size=25), *pill(335, 24, 285, "Excel value", GREEN, h=54, size=25), f'<rect x="40" y="150" width="245" height="64" fill="#ffffff" stroke="{INK}" stroke-width="3"/>', f'<rect x="54" y="166" width="32" height="32" rx="4" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/><path d="M60 176h20M60 184h20M60 192h12" stroke="#15803d" stroke-width="2.5"/>', text(100, 191, "DataFrame", size=25, bold=True, anchor="start"),
             *tbl(375, 104, [120, 90], [["Shop", "Packs"], *[[k, str(S.SHOP_PACKS[k])] for k in ("Market", "Online", "Station")]], h=54, size=25, arrows=False, plain=True), text(162, 356, "for the next Python cell", size=23), text(478, 356, "for charts and formulas", size=23)]
    write("python-object-or-excel-value.svg", svg(alt, parts + banner("The same result, shown in two ways", col=AMBER)))


if __name__ == "__main__":
    section_1()
    section_1b()
    section_2()
    section_3()
    section_3b()
    section_4()
    section_5()
    section_6()
    section_6b()
    section_7()
    section_7b()
    section_8()
    section_8b()
    section_9()
    section_10()
    section_11()
    section_12()
