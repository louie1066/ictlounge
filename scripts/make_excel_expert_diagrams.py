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


def tbl(x, y, ws, rows, h=34, size=19, total=False, hot=(), arrows=True, plain=False, new=None):
    """An Excel table with its top-left corner at x, y. rows[0] is the headings; numbers go on the right. hot: (row, col) cells to colour amber.
    plain: an ordinary list with no table look. new: the number of a row to outline."""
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
            num = str(v).replace(".", "").isdigit()
            mark = arrows and r == 0 and not plain
            out.append(text(cx + (ws[c] - 9 if num else 9), y + r * h + h / 2 + size * 0.35, str(v), size=size, bold=r == 0 or last, anchor="end" if num else "start", fill=ink))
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


if __name__ == "__main__":
    section_1()
