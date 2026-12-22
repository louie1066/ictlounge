"""Draws the SVG diagrams for Excel Advanced into images/excel-advanced/.

Run:  python3 scripts/make_excel_advanced_diagrams.py
Same look as the other Excel courses: white background, Arial text, thick lines, 640 x 480 (section pictures 480 x 340), text 17px or larger.
Pictures of Excel are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, GREEN, AMBER, RED, svg, text, box, arrow  # noqa: E402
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


def chars(word, x, y, w=60, h=62, cols=None, size=32, nums=True):
    """A word in boxes, one for each character, with its position under each box. cols: {position: colour pair}. A space shows as a grey box."""
    out = []
    for k, ch in enumerate(word, 1):
        cx = x + (k - 1) * w
        out.append(box(cx + 2, y, w - 4, h, (cols or {}).get(k, GREY_BOX if ch == " " else WHITE_BOX), rx=6, sw=2))
        if ch != " ":
            out.append(text(cx + w / 2, y + h / 2 + size * 0.36, ch, size=size, bold=True, mono=True))
        if nums:
            out.append(text(cx + w / 2, y + h + 24, str(k), size=19))
    return out


def paint(a, b, c):
    return {k: c for k in range(a, b + 1)}


def section_2():
    # Course page picture: a code split into three cells
    parts = [text(240, 40, "Take text apart", size=26, bold=True), *chars("LIS-0450-X", 30, 62, w=42, h=52, size=26, nums=False, cols=paint(1, 3, BLUE) | paint(5, 8, GREEN) | paint(10, 10, AMBER))]
    for x, w, fx, got, c, x0 in ((20, 128, "LEFT", "LIS", BLUE, 93), (172, 148, "MID", "450", GREEN, 282), (344, 116, "RIGHT", "X", AMBER, 429)):
        mid = x + w / 2
        parts += [arrow(f"M{x0} 118L{mid} 156"), box(x, 162, w, 92, c, rx=10, sw=3), text(mid, 194, fx, size=20, bold=True, mono=True), text(mid, 236, got, size=32, bold=True, mono=True)]
    parts += [box(20, 274, 440, 48, PURPLE, rx=10, sw=2), text(240, 306, '=A2&" "&B2', size=24, bold=True, mono=True)]
    write("section-2-working-with-text.svg", svg("The code LIS-0450-X split into three parts: LEFT gives LIS, MID gives 450 and RIGHT gives X. Under it is the formula =A2&\" \"&B2, which joins text", parts, h=340, w=480))

    # 1. Characters, LEFT and RIGHT
    parts = [text(320, 40, "Every character counts", size=26, bold=True), *chars("OAK-17-N", 80, 66, cols=paint(1, 3, BLUE) | paint(8, 8, AMBER)),
             arrow("M170 164V206"), arrow("M530 164V206"),
             box(24, 212, 288, 120, BLUE), text(168, 256, "=LEFT(A2,3)", size=26, bold=True, mono=True), text(168, 304, "OAK", size=34, bold=True, mono=True),
             box(328, 212, 288, 120, AMBER), text(472, 256, "=RIGHT(A2,1)", size=26, bold=True, mono=True), text(472, 304, "N", size=34, bold=True, mono=True),
             text(168, 362, "3 from the start", size=21), text(472, 362, "1 from the end", size=21),
             box(24, 388, 592, 66, GREY_BOX, sw=2), text(320, 429, "The two dashes are characters too, so there are 8.", size=21, bold=True)]
    write("text-code-positions.svg", svg("The code OAK-17-N in eight numbered boxes, one for each character. LEFT with 3 takes OAK from the start, and RIGHT with 1 takes N from the end", parts))

    # 2. MID
    parts = [text(320, 40, "MID: where to start, how many", size=26, bold=True), *chars("MTB-27-RED", 20, 66, cols=paint(5, 6, GREEN)), arrow("M290 206V166"),
             text(290, 232, "start at 5, take 2", size=21, bold=True),
             text(320, 296, "=MID(A2,5,2)", size=42, bold=True, mono=True)]
    for x, w, a, b, c in ((24, 184, "A2", "the text", GREY_BOX), (228, 184, "5", "where to start", AMBER), (432, 184, "2", "how many", GREEN)):
        parts += [box(x, 326, w, 84, c, sw=2), text(x + w / 2, 360, a, size=26, bold=True, mono=True), text(x + w / 2, 394, b, size=21)]
    parts += [text(320, 448, "Answer: 27", size=26, bold=True)]
    write("mid-start-and-count.svg", svg("The bike code MTB-27-RED in ten numbered boxes. The formula =MID(A2,5,2) starts at box 5 and takes 2 characters, which are 2 and 7", parts))

    # 3. FIND
    parts = [text(320, 40, "FIND gives a position", size=26, bold=True), *chars("12 kg", 150, 64, w=68, h=64, cols={3: AMBER, 4: GREEN})]
    for y, f, got, why, c in ((184, '=FIND(" ",A2)', "3", "the space is number 3", AMBER), (276, '=FIND("k",A2)', "4", "the small k is number 4", GREEN), (368, '=FIND("K",A2)', "#VALUE!", "there is no capital K", RED)):
        parts += [box(24, y, 592, 80, c, sw=2), text(44, y + 50, f, size=25, bold=True, mono=True, anchor="start"), text(596, y + 34, got, size=25, bold=True, mono=True, anchor="end"), text(596, y + 64, why, size=20, anchor="end")]
    write("find-gives-a-position.svg", svg("The text 12 kg in five numbered boxes. FIND of a space gives 3 and FIND of a small k gives 4. FIND of a capital K gives the error #VALUE! because capital and small letters are different", parts))

    # 4. Split at the space
    parts = [text(320, 40, "Split at the space", size=26, bold=True), *chars("Ana Silva", 50, 64, cols=paint(1, 3, BLUE) | {4: AMBER} | paint(5, 9, GREEN)),
             text(320, 192, 'FIND(" ",A2) gives 4', size=24, bold=True, mono=True),
             box(24, 214, 592, 108, BLUE, sw=3), text(320, 256, '=LEFT(A2,FIND(" ",A2)-1)', size=27, bold=True, mono=True), text(320, 300, "4 \u2212 1 = 3, so take 3 characters: Ana", size=22),
             box(24, 344, 592, 108, GREEN, sw=3), text(320, 386, '=MID(A2,FIND(" ",A2)+1,50)', size=27, bold=True, mono=True), text(320, 430, "4 + 1 = 5, so start at character 5: Silva", size=22)]
    write("split-at-the-space.svg", svg("The name Ana Silva in nine numbered boxes with the space at number 4. LEFT takes 4 minus 1, which is 3 characters: Ana. MID starts at 4 plus 1, which is 5: Silva", parts))

    # 5. Join
    parts = [text(320, 40, "Join the pieces with &", size=26, bold=True), text(320, 104, '=A2&" "&B2', size=46, bold=True, mono=True)]
    for x, w, a, b, c in ((24, 180, "Ana", "from A2", BLUE), (230, 180, '" "', "a space in quotes", AMBER), (436, 180, "Silva", "from B2", GREEN)):
        parts += [box(x, 144, w, 104, c), text(x + w / 2, 194, a, size=34, bold=True, mono=True), text(x + w / 2, 230, b, size=20), arrow(f"M{x + w / 2} 254L{320 + (x + w / 2 - 320) * 0.45} 300")]
    parts += [box(150, 308, 340, 70, WHITE_BOX, sw=3), text(320, 354, "Ana Silva", size=36, bold=True, mono=True),
              box(24, 398, 592, 58, GREY_BOX, sw=2), text(320, 434, "Without the space, you get AnaSilva.", size=22, bold=True)]
    write("join-text-parts.svg", svg("The formula =A2&\" \"&B2 joins three parts: Ana from A2, a space in quotes, and Silva from B2. The result is Ana Silva", parts))

    # 6. TRIM
    parts = [text(320, 40, "TRIM removes the extra spaces", size=26, bold=True), text(26, 82, "Before: LEN gives 12", size=22, bold=True, anchor="start"),
             *chars("  Mint  tea ", 20, 98, w=50, h=58, size=30, cols={1: RED, 2: RED, 8: RED, 12: RED}),
             arrow("M320 194V236"), text(346, 222, "=TRIM(A2)", size=26, bold=True, mono=True, anchor="start"),
             text(120, 266, "After: LEN gives 8", size=22, bold=True, anchor="start"), *chars("Mint tea", 120, 282, w=50, h=58, size=30, cols={5: GREEN}),
             box(24, 392, 592, 62, GREY_BOX, sw=2), text(320, 431, "One space stays between the words.", size=22, bold=True)]
    write("trim-extra-spaces.svg", svg("Before TRIM the text has two spaces at the start, two in the middle and one at the end, 12 characters in all. After TRIM it is Mint tea with one space in the middle, 8 characters", parts))

    # 7. VALUE
    parts = [text(320, 40, "From text to a real number", size=26, bold=True)]
    for y, f, got, side, why, c in ((66, "A2", "JAM-0340", "left", "the code", GREY_BOX), (190, "=RIGHT(A2,4)", "0340", "left", "text: SUM leaves it out", RED), (314, "=VALUE(RIGHT(A2,4))", "340", "right", "a number: SUM can use it", GREEN)):
        parts += [box(24, y, 592, 90, c, sw=2), text(44, y + 40, f, size=24, bold=True, mono=True, anchor="start"), text(44, y + 72, why, size=20, anchor="start"), box(396, y + 18, 200, 54, WHITE_BOX, rx=2, sw=2),
                  text(408 if side == "left" else 584, y + 55, got, size=28, bold=True, mono=True, anchor="start" if side == "left" else "end")]
        if y < 300:
            parts.append(arrow(f"M320 {y + 94}V{y + 118}"))
    parts += [text(320, 446, "Text sits on the left. Numbers sit on the right.", size=21, bold=True)]
    write("text-to-number.svg", svg("The code JAM-0340 goes through RIGHT, which gives 0340 as text on the left of the cell. Then VALUE turns it into the number 340 on the right of the cell, and SUM can use it", parts))


def section_3():
    def calendar(x, y, w, top, day, foot, c=BLUE):
        """One page of a calendar: the month, a big day number and a line under it."""
        return [box(x, y, w, w * 0.96, WHITE_BOX, rx=10, sw=3), box(x, y, w, w * 0.25, c, rx=10, sw=3), text(x + w / 2, y + w * 0.18, top, size=round(w * 0.13), bold=True),
                text(x + w / 2, y + w * 0.63, day, size=round(w * 0.36), bold=True), text(x + w / 2, y + w * 0.86, foot, size=round(w * 0.135), bold=True)]

    # Course page picture: a calendar page, a clock and the hours formula
    parts = [*calendar(28, 20, 212, "March 2027", "14", "Sunday"), text(134, 254, "= 46460", size=26, bold=True, mono=True),
             f'<circle cx="352" cy="122" r="98" fill="#ffffff" stroke="{GREEN[1]}" stroke-width="5"/>']
    for k in range(12):   # the hour marks
        a = math.radians(k * 30)
        parts.append(f'<path d="M{352 + 80 * math.sin(a):.1f} {122 - 80 * math.cos(a):.1f}L{352 + 90 * math.sin(a):.1f} {122 - 90 * math.cos(a):.1f}" stroke="{INK}" stroke-width="4"/>')
    a = math.radians(9.5 * 30)
    parts += [f'<path d="M352 122L{352 + 48 * math.sin(a):.1f} {122 - 48 * math.cos(a):.1f}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>', f'<path d="M352 122V192" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
              f'<circle cx="352" cy="122" r="7" fill="{INK}"/>', text(352, 254, "9:30", size=26, bold=True, mono=True),
              box(20, 274, 440, 48, PURPLE, rx=10, sw=2), text(240, 306, "=(C2-B2)*24", size=26, bold=True, mono=True)]
    write("section-3-dates-and-times.svg", svg("A calendar page for Sunday 14 March 2027 with its serial number 46460, and a clock at 9:30. Under them is the formula =(C2-B2)*24, which gives decimal hours", parts, h=340, w=480))

    # 1. Serial numbers
    parts = [text(320, 42, "Every date is a number", size=26, bold=True)]
    for k, (day, name, n) in enumerate((("13", "Saturday", "46459"), ("14", "Sunday", "46460"), ("15", "Monday", "46461"))):
        x = 24 + k * 208
        parts += [*calendar(x, 70, 176, "March 2027", day, name), arrow(f"M{x + 88} 246V282"), box(x, 290, 176, 62, GREEN if k == 1 else GREY_BOX, sw=2), text(x + 88, 332, n, size=30, bold=True, mono=True)]
    parts += [text(216, 384, "+1", size=26, bold=True), text(424, 384, "+1", size=26, bold=True), box(24, 404, 592, 54, AMBER, sw=2), text(320, 439, "Day 1 was 1 January 1900.", size=22, bold=True)]
    write("date-serial-numbers.svg", svg("Three days in a row with their serial numbers. 13 March 2027 is 46459, 14 March 2027 is 46460 and 15 March 2027 is 46461. Each day adds 1", parts))

    # 2. DAY, MONTH and YEAR
    parts = [text(320, 42, "Take a date apart", size=26, bold=True), box(140, 66, 360, 86, WHITE_BOX, sw=3), text(320, 126, "14/03/2027", size=48, bold=True, mono=True), text(84, 120, "A2", size=30, bold=True)]
    for x, x0, f, got, why, c in ((24, 190, "=DAY(A2)", "14", "the day", BLUE), (226, 290, "=MONTH(A2)", "3", "the month", GREEN), (428, 420, "=YEAR(A2)", "2027", "the year", AMBER)):
        parts += [arrow(f"M{x0} 160L{x + 94} 208"), box(x, 216, 188, 160, c), text(x + 94, 254, f, size=24, bold=True, mono=True), text(x + 94, 316, got, size=46, bold=True, mono=True), text(x + 94, 356, why, size=22)]
    parts += [box(24, 400, 592, 56, GREY_BOX, sw=2), text(320, 436, "All three answers are ordinary numbers.", size=22, bold=True)]
    write("day-month-year.svg", svg("The date 14/03/2027 in cell A2 split into three numbers: DAY gives 14, MONTH gives 3 and YEAR gives 2027", parts))

    # 3. DATE rolls over
    parts = [text(320, 42, "Month 14 rolls over to the next year", size=26, bold=True), text(320, 104, "=DATE(2027,14,1)", size=42, bold=True, mono=True)]
    for k, (n, a, b, c) in enumerate((("12", "December", "2027", BLUE), ("13", "January", "2028", GREEN), ("14", "February", "2028", GREEN))):
        x = 24 + k * 208
        parts += [box(x, 150, 176, 160, c), text(x + 88, 190, f"month {n}", size=22), text(x + 88, 238, a, size=30, bold=True), text(x + 88, 284, b, size=30, bold=True)]
        if k:
            parts.append(arrow(f"M{x - 28} 230H{x - 6}"))
    parts += [box(24, 340, 592, 110, AMBER, sw=3), text(320, 384, "The answer is 01/02/2028", size=30, bold=True), text(320, 426, "2027 has only 12 months, so Excel keeps counting.", size=21)]
    write("date-roll-over.svg", svg("The formula DATE(2027,14,1). Month 12 is December 2027, month 13 is January 2028 and month 14 is February 2028, so the answer is 01/02/2028", parts))

    # 4. WEEKDAY numbers
    parts = [text(320, 42, "Which day is number 1?", size=26, bold=True)]
    for y, f, days, c, why in ((70, "=WEEKDAY(A2)", "Sun Mon Tue Wed Thu Fri Sat", BLUE, "Sunday is 1"), (262, "=WEEKDAY(A2,2)", "Mon Tue Wed Thu Fri Sat Sun", GREEN, "Monday is 1")):
        parts += [text(24, y + 26, f, size=27, bold=True, mono=True, anchor="start"), text(616, y + 26, why, size=23, bold=True, anchor="end")]
        for k, d in enumerate(days.split()):
            x = 24 + k * 85
            parts += [box(x, y + 44, 80, 104, AMBER if d[0] == "S" else c, sw=3, rx=8), text(x + 40, y + 78, d, size=24, bold=True), text(x + 40, y + 130, str(k + 1), size=36, bold=True, mono=True)]
    parts += [text(320, 446, "With 2, the weekend is 6 and 7: above 5.", size=23, bold=True)]
    write("weekday-numbers.svg", svg("Two rows of day numbers. With WEEKDAY(A2), Sunday is 1 and Saturday is 7. With WEEKDAY(A2,2), Monday is 1, Saturday is 6 and Sunday is 7", parts))

    # 5. Format codes
    parts = [text(320, 42, "Friday 5 March 2027", size=28, bold=True)]
    for x, head, c, rows in ((24, "Day", BLUE, (("d", "5"), ("dd", "05"), ("ddd", "Fri"), ("dddd", "Friday"))), (328, "Month", GREEN, (("m", "3"), ("mm", "03"), ("mmm", "Mar"), ("mmmm", "March")))):
        parts += [box(x, 64, 288, 322, c), text(x + 144, 102, head, size=26, bold=True)]
        for k, (code, got) in enumerate(rows):
            y = 118 + k * 65
            parts += [box(x + 16, y, 256, 56, WHITE_BOX, sw=2, rx=6), text(x + 32, y + 38, code, size=28, bold=True, mono=True, anchor="start"), text(x + 256, y + 38, got, size=28, bold=True, anchor="end")]
    parts += [box(24, 404, 592, 54, AMBER, sw=2), text(320, 439, "yy shows 27 and yyyy shows 2027.", size=23, bold=True)]
    write("date-format-codes.svg", svg("The code letters for Friday 5 March 2027. d gives 5, dd gives 05, ddd gives Fri and dddd gives Friday. m gives 3, mm gives 03, mmm gives Mar and mmmm gives March", parts))

    # 6. A time is part of a day
    parts = [text(320, 42, "One whole day is 1", size=28, bold=True)]
    for k, (a, c) in enumerate((("night", GREY_BOX), ("morning", AMBER), ("afternoon", AMBER), ("evening", GREY_BOX))):
        parts += [box(40 + k * 140, 150, 140, 84, c, rx=0, sw=3), text(110 + k * 140, 202, a, size=23, bold=True)]
    for k, (t, n) in enumerate((("00:00", "0"), ("06:00", "0.25"), ("12:00", "0.5"), ("18:00", "0.75"), ("24:00", "1"))):
        x = 40 + k * 140
        parts += [text(max(48, min(592, x)), 128, t, size=25, bold=True, mono=True), text(max(48, min(592, x)), 284, n, size=28, bold=True, mono=True)]
    parts += [box(24, 316, 592, 134, GREEN, sw=3), text(320, 360, "12:00 is half a day, so it is 0.5", size=26, bold=True), text(320, 400, "One hour is 1/24 of a day.", size=23), text(320, 432, "One minute is 1/1440 of a day.", size=23)]
    write("time-part-of-a-day.svg", svg("A bar that shows one whole day. 00:00 is 0, 06:00 is 0.25, 12:00 is 0.5, 18:00 is 0.75 and the end of the day is 1", parts))

    # 7. Decimal hours
    parts = [text(320, 42, "From a time to pay", size=28, bold=True)]
    for y, f, got, why, c in ((66, "16:30 \u2212 09:00", "7:30", "stored as 0.3125 of a day", BLUE), (194, "\u00d7 24", "7.5", "decimal hours", GREEN), (322, "\u00d7 $12", "$90", "the pay", AMBER)):
        parts += [box(24, y, 592, 94, c, sw=3), text(48, y + 58, f, size=32, bold=True, mono=True, anchor="start"), text(592, y + 46, got, size=36, bold=True, mono=True, anchor="end"), text(592, y + 78, why, size=21, anchor="end")]
        if y < 300:
            parts.append(arrow(f"M320 {y + 98}V{y + 122}"))
    parts += [text(320, 450, "There are 24 hours in a day.", size=23, bold=True)]
    write("time-to-decimal-hours.svg", svg("Finish 16:30 minus start 09:00 gives 7:30, which Excel stores as 0.3125 of a day. Multiplied by 24 it is 7.5 hours. 7.5 hours at $12 an hour is $90", parts))

    # 8. Night shift
    parts = [text(320, 42, "A shift that passes midnight", size=28, bold=True), box(24, 116, 296, 96, BLUE, rx=0, sw=3), box(320, 116, 296, 96, AMBER, rx=0, sw=3), text(24, 96, "today", size=24, bold=True, anchor="start"), text(616, 96, "tomorrow", size=24, bold=True, anchor="end"),
             text(320, 96, "midnight", size=23, bold=True), box(246, 140, 296, 48, GREEN, rx=8, sw=3), text(283, 172, "2 h", size=23, bold=True), text(431, 172, "6 hours", size=23, bold=True),
             f'<path d="M320 104V224" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6"/>', text(246, 250, "22:00", size=26, bold=True, mono=True), text(542, 250, "06:00", size=26, bold=True, mono=True),
             text(320, 312, "=IF(C2<B2,C2+1,C2)-B2", size=36, bold=True, mono=True),
             box(24, 340, 592, 112, GREY_BOX, sw=2), text(320, 382, "06:00 is on the next day, so add 1.", size=25, bold=True), text(320, 424, "The shift lasts 8 hours.", size=25)]
    write("night-shift.svg", svg("A night shift from 22:00 to 06:00 across midnight: 2 hours before midnight and 6 hours after it, 8 hours in all. The formula adds 1 to the finish time because it is on the next day", parts))


def section_4():
    red = ("#FFC7CE", "#9C0006")

    # Course page picture: IFS pairs, an error turned into a message, and a coloured row
    parts = [text(240, 38, "Smarter decisions", size=26, bold=True)]
    for k, (a, b, c) in enumerate((("\u2265 50", "Gold", AMBER), ("\u2265 30", "Silver", GREY_BOX), ("TRUE", "Bronze", BLUE))):
        y = 58 + k * 58
        parts += [box(24, y, 90, 48, WHITE_BOX, rx=8, sw=2), text(69, y + 33, a, size=22, bold=True, mono=True), arrow(f"M118 {y + 24}H138"), box(144, y, 104, 48, c, rx=8, sw=2), text(196, y + 32, b, size=22, bold=True)]
    parts += [box(284, 58, 172, 48, red, rx=8, sw=2), text(370, 91, "#DIV/0!", size=24, bold=True, mono=True), arrow("M370 112V166"), box(284, 174, 172, 48, GREEN, rx=8, sw=2), text(370, 206, "No laps", size=24, bold=True),
              text(382, 146, "IFERROR", size=20, bold=True, anchor="start"), box(24, 250, 432, 70, red, rx=10, sw=2), text(240, 294, '=$E4="No laps"', size=26, bold=True, mono=True)]
    write("section-4-smarter-decisions.svg", svg("IFS gives Gold, Silver or Bronze from three tests. IFERROR turns the error #DIV/0! into the message No laps. A red box holds the rule =$E4=\"No laps\"", parts, h=340, w=480))

    # 1. IFS pairs
    parts = [text(320, 42, "Read the pairs in order", size=26, bold=True)]
    for k, (a, b, c, why) in enumerate((("B2>=50", '"Gold"', AMBER, "1st"), ("B2>=30", '"Silver"', GREY_BOX, "2nd"), ("TRUE", '"Bronze"', BLUE, "last"))):
        y = 66 + k * 106
        parts += [text(24, y + 48, why, size=22, bold=True, anchor="start"), box(90, y, 220, 74, WHITE_BOX), text(200, y + 47, a, size=30, bold=True, mono=True), arrow(f"M318 {y + 37}H384", ), text(350, y + 24, "true", size=18), box(396, y, 220, 74, c), text(506, y + 47, b, size=30, bold=True, mono=True)]
        if k < 2:
            parts += [arrow(f"M200 {y + 78}V{y + 102}"), text(216, y + 98, "false", size=18, anchor="start")]
    parts += [box(24, 384, 592, 72, GREEN, sw=2), text(320, 416, "Excel stops at the first true test.", size=24, bold=True), text(320, 444, "TRUE at the end catches everything else.", size=21)]
    write("ifs-pairs.svg", svg("Three pairs of an IFS formula, read in order. B2>=50 gives Gold. If that is false, B2>=30 gives Silver. TRUE at the end gives Bronze", parts))

    # 2. Bands
    parts = [text(320, 42, "One word for each band", size=26, bold=True)]
    for x, w, name, why, c in ((24, 148, "Cold", "B2<5", BLUE), (172, 148, "Cool", "B2<15", GREEN), (320, 148, "Warm", "B2<25", AMBER), (468, 148, "Hot", "TRUE", RED)):
        parts += [box(x, 120, w, 110, c, rx=0), text(x + w / 2, 186, name, size=30, bold=True), text(x + w / 2, 262, why, size=25, bold=True, mono=True)]
    for x, n in ((172, "5"), (320, "15"), (468, "25")):
        parts += [f'<path d="M{x} 104V240" stroke="{INK}" stroke-width="5"/>', text(x, 94, n, size=28, bold=True, mono=True)]
    parts += [box(24, 296, 592, 156, GREY_BOX, sw=2), text(320, 336, "15 is not less than 15, so it is Warm.", size=25, bold=True), text(320, 378, "Excel tests the bands from the left.", size=23), text(320, 418, "If it reaches B2<15, the number is 5 or more.", size=23)]
    write("ifs-bands.svg", svg("A temperature line with four bands. Below 5 is Cold, from 5 to below 15 is Cool, from 15 to below 25 is Warm, and 25 or more is Hot", parts))

    # 3. MAXIFS parts
    parts = [text(320, 40, "Three parts, in this order", size=26, bold=True), text(24, 92, "=MAXIFS(", size=25, bold=True, mono=True, anchor="start")]
    for x, w, s, why, c in ((158, 122, "C2:C6", "answer range", GREEN), (290, 122, "B2:B6", "range to test", BLUE), (422, 160, '"Junior"', "condition", AMBER)):
        parts += [box(x, 62, w, 46, c, rx=8), text(x + w / 2, 94, s, size=25, bold=True, mono=True), text(x + w / 2, 134, why, size=19, bold=True)]
    parts.append(text(588, 92, ")", size=25, bold=True, mono=True, anchor="start"))
    rows = [("Name", "Group", "Jump"), ("Aisha", "Junior", "412"), ("Bruno", "Senior", "538"), ("Carmen", "Junior", "437"), ("Deepak", "Senior", "561"), ("Ewa", "Junior", "405")]
    cells = {f"{'ABC'[c]}{r}": t(v, "right" if c == 2 and r > 1 else "left", r == 1 or v == "437") for r, row in enumerate(rows, 1) for c, v in enumerate(row)}
    g, cb = grid(24, 156, 3, 6, cw=108, rh=42, hw=36, hh=30, size=20, cells=cells, sel="C4")
    parts += g
    for r in (2, 4, 6):
        x, y, w, h = cb(f"B{r}")
        parts.append(f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="{h - 4}" fill="none" stroke="{AMBER[1]}" stroke-width="3" rx="4"/>')
    parts += [box(412, 196, 204, 96, AMBER, sw=2), text(514, 232, "Junior rows:", size=22, bold=True), text(514, 266, "412, 437, 405", size=22), arrow("M514 298V324"), box(412, 332, 204, 96, GREEN), text(514, 368, "The largest", size=22, bold=True), text(514, 410, "437", size=36, bold=True, mono=True)]
    write("maxifs-parts.svg", svg("MAXIFS has three parts: the answer range C2:C6, the range to test B2:B6 and the condition Junior. The Junior rows hold 412, 437 and 405, so the answer is 437", parts))

    # 4. MAX and MAXA
    parts = [text(320, 42, "The same cells, two answers", size=26, bold=True)]
    for x, name, c, vals, got, why in ((24, "MAX", GREY_BOX, ("ignored",) * 3, "0", "It finds no numbers."), (332, "MAXA", GREEN, ("1", "0", "1"), "1", "The largest value is 1.")):
        parts += [box(x, 64, 284, 386, c), text(x + 142, 106, name, size=32, bold=True, mono=True)]
        for k, (v, n) in enumerate(zip(("TRUE", "FALSE", "TRUE"), vals)):
            y = 124 + k * 62
            parts += [box(x + 18, y, 104, 52, WHITE_BOX, rx=6, sw=2), text(x + 70, y + 35, v, size=23, bold=True, mono=True), arrow(f"M{x + 128} {y + 26}H{x + 156}"), text(x + 212, y + 35, n, size=24 if len(n) > 1 else 30, bold=len(n) == 1, mono=len(n) == 1)]
        parts += [text(x + 142, 374, got, size=54, bold=True, mono=True), text(x + 142, 424, why, size=22)]
    write("max-and-maxa.svg", svg("Three cells hold TRUE, FALSE and TRUE. MAX ignores them and gives 0. MAXA counts them as 1, 0 and 1 and gives 1", parts))

    # 5. IFERROR
    parts = [text(320, 42, '=IFERROR(B2/C2,"No rides")', size=30, bold=True, mono=True)]
    for x, a, b, got, why, c, d in ((24, "84 / 4", "works", "21", "the answer", BLUE, GREEN), (332, "0 / 0", "#DIV/0!", "No rides", "your message", red, AMBER)):
        parts += [box(x, 72, 284, 124, c), text(x + 142, 122, a, size=36, bold=True, mono=True), text(x + 142, 172, b, size=27, bold=True, mono=b[0] == "#"), arrow(f"M{x + 142} 202V244"), box(x, 252, 284, 124, d), text(x + 142, 312, got, size=38, bold=True), text(x + 142, 356, why, size=23)]
    parts += [box(24, 396, 592, 58, GREY_BOX, sw=2), text(320, 433, "The message shows only when there is an error.", size=23, bold=True)]
    write("iferror-two-paths.svg", svg("IFERROR has two paths. 84 divided by 4 works, so the cell shows 21. 0 divided by 0 gives #DIV/0!, so the cell shows No rides", parts))

    # 6. IFERROR or ISERROR
    parts = [text(320, 40, "What does the cell show?", size=26, bold=True), text(300, 84, "D2 holds 12", size=22, bold=True), text(510, 84, "D2 holds #N/A", size=22, bold=True)]
    for y, f1, f2, a, b in ((104, "=IFERROR(", 'D2,"Check")', "12", "Check"), (240, "=IF(ISERROR(D2),", '"Check","OK")', "OK", "Check")):
        parts += [text(24, y + 30, f1 + f2, size=24, bold=True, mono=True, anchor="start"), box(204, y + 46, 192, 70, GREEN), text(300, y + 93, a, size=32, bold=True), box(414, y + 46, 192, 70, red), text(510, y + 93, b, size=32, bold=True)]
    parts += [text(24, 194, "IFERROR", size=22, bold=True, anchor="start"), text(24, 330, "Error check", size=22, bold=True, anchor="start"),
              box(24, 380, 592, 74, GREY_BOX, sw=2), text(320, 411, "IFERROR keeps the good answer.", size=23, bold=True), text(320, 441, "An error check lets you change both.", size=23, bold=True)]
    write("iferror-or-iserror.svg", svg("Two formulas for the same cell. When D2 holds 12, IFERROR shows 12 and the error check shows OK. When D2 holds #N/A, both show Check", parts))

    # 7. The rule moves
    parts = [text(320, 40, "Write one rule. Excel moves it.", size=26, bold=True)]
    rows = [("Room", "Budget", "Spent"), ("Kitchen", "900", "1150"), ("Hall", "200", "180"), ("Garden", "300", "365")]
    cells = {f"{'ABC'[c]}{r}": t(v, "right" if c and r > 1 else "left", r == 1) for r, row in enumerate(rows, 1) for c, v in enumerate(row)}
    g, cb = grid(24, 70, 3, 4, cw=104, rh=62, hw=36, hh=34, size=21, cells={k: v for k, v in cells.items() if k not in ("C2", "C4")})
    parts += g
    for k in ("C2", "C4"):
        x, y, w, h = cb(k)
        parts += [f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" fill="{red[0]}"/>', text(x + w - 8, y + 39, cells[k][0], size=21, bold=True, fill=red[1], anchor="end")]
    for r, f, c in ((2, "=C2>B2", AMBER), (3, "=C3>B3", GREY_BOX), (4, "=C4>B4", GREY_BOX)):
        x, y, w, h = cb(f"C{r}")
        parts += [arrow(f"M{x + w + 6} {y + 31}H{x + w + 34}"), box(420, y + 5, 196, 52, c, rx=8, sw=3 if r == 2 else 2), text(518, y + 40, f, size=27, bold=True, mono=True)]
    parts += [box(24, 376, 592, 78, BLUE, sw=2), text(320, 408, "You type the rule for C2, the top-left cell.", size=23, bold=True), text(320, 438, "TRUE turns the cell red. FALSE does nothing.", size=22)]
    write("formula-rule-moves.svg", svg("The rule =C2>B2 is typed for cell C2. Excel tests =C3>B3 for C3 and =C4>B4 for C4. 1150 is more than 900 and 365 is more than 300, so C2 and C4 are red", parts))

    # 8. Row rule
    parts = []
    for y, f, n, why, c in ((16, '=$D2="Late"', 4, "Every cell looks at column D.", GREEN), (252, '=D2="Late"', 1, "B2 looks at E2. C2 looks at F2.", AMBER)):
        parts += [text(24, y + 34, f, size=30, bold=True, mono=True, anchor="start"), text(616, y + 32, "whole row" if n == 4 else "one cell", size=24, bold=True, anchor="end")]
        vals = {"A1": "Job", "B1": "Worker", "C1": "Days", "D1": "Status", "A2": "Tiles", "B2": "Bill", "C2": "3", "D2": "Late"}
        g, cb = grid(24, y + 50, 4, 2, cw=138, rh=44, hw=40, hh=30, size=21, cells={k: t(v, "left", k[1] == "1") for k, v in vals.items() if k[1] == "1" or "ABCD".index(k[0]) >= n})
        parts += g
        for k in "ABCD"[:n]:
            bx, by, w, h = cb(k + "2")
            parts += [f'<rect x="{bx + 1}" y="{by + 1}" width="{w - 2}" height="{h - 2}" fill="{red[0]}"/>', text(bx + 8, by + 30, vals[k + "2"], size=21, bold=True, fill=red[1], anchor="start")]
        parts += [box(24, y + 178, 592, 40, c, rx=8, sw=2), text(320, y + 206, why, size=22, bold=True)]
    write("row-rule-dollar.svg", svg("Two rules on the same row. With =$D2=\"Late\" all four cells are red, because every cell looks at column D. With =D2=\"Late\" only the first cell is red", parts))


def section_4b():
    """Lesson Colour a Whole Row, added to Section 4 later. Run: python3 scripts/make_excel_advanced_diagrams.py 4b"""
    cf = {"red": ("#FFC7CE", "#9C0006"), "yellow": ("#FFEB9C", "#9C5700"), "green": ("#C6EFCE", "#006100")}

    def tint(cb, key, s, align="left", style="red", size=20, bold=True):
        """A cell coloured by a formatting rule, drawn over the grid."""
        x, y, w, h = cb(key)
        tx = x + 8 if align == "left" else x + w - 8
        return (f'<rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" fill="{cf[style][0]}"/>'
                + text(tx, y + h / 2 + 7, s, size=size, bold=bold, anchor="start" if align == "left" else "end", fill=cf[style][1]))

    def table_(x, y, heads, rows, hot, **kw):
        """A small sheet with coloured cells. hot: {"C3": "red"}"""
        cells = {f"{'ABCDE'[c]}1": t(h, "left" if c == 0 else "right", True) for c, h in enumerate(heads)}
        cells |= {f"{'ABCDE'[c]}{r}": t(v, "left" if c == 0 else "right") for r, row in enumerate(rows, 2) for c, v in enumerate(row)}
        g, cb = grid(x, y, len(heads), len(rows) + 1, cells={k: v for k, v in cells.items() if k not in hot}, **kw)
        return g + [tint(cb, k, cells[k][0], cells[k][1], c, size=kw.get("size", 20)) for k, c in hot.items()], cb

    # The whole-row rule
    parts = [text(320, 62, "=$D2<5", size=52, bold=True, mono=True), text(222, 100, "$ locks column D", size=22, bold=True), text(456, 100, "the row can change", size=22, bold=True)]
    g, cb = table_(48, 128, ["Item", "Shelf", "Price", "Left"], [["Pens", "A1", "2", "24"], ["Glue", "A2", "3", "4"], ["Paper", "B1", "6", "11"]], {k: "red" for k in ("A3", "B3", "C3", "D3")}, cw=122, rh=50, hw=44, hh=34, size=23)
    parts += [*g, box(24, 384, 592, 74, AMBER, sw=2), text(320, 415, "Every cell in row 3 checks D3.", size=24, bold=True), text(320, 445, "D3 is below 5, so the whole row is red.", size=22)]
    write("whole-row-rule.svg", svg("The rule =$D2<5 on A2:D4. In row 3 every cell checks D3, which holds 4, so the whole row is red. The dollar sign locks column D and the row number is free to change", parts))


def section_5():
    """Advanced Lookups. Run: python3 scripts/make_excel_advanced_diagrams.py 5"""
    boats = [("Route", "Foot", "Bike", "Car"), ("Bay", "6", "9", "24"), ("Cove", "8", "12", "31"), ("Reef", "11", "15", "40")]

    def sheet_(x, y, rows, tint=None, size=22, **kw):
        """A small sheet. tint: {"B3": BLUE} colours a cell and makes its text bold."""
        cells = {f"{'ABCDEFG'[c]}{r}": t(v, "right" if v.replace(".", "").isdigit() else "left", r == 1) for r, row in enumerate(rows, 1) for c, v in enumerate(row) if v}
        tint = tint or {}
        g, cb = grid(x, y, len(rows[0]), len(rows), size=size, cells={k: v for k, v in cells.items() if k not in tint}, **kw)
        for k, c in tint.items():
            bx, by, w, h = cb(k)
            v, al, _ = cells[k]
            g += [f'<rect x="{bx + 1}" y="{by + 1}" width="{w - 2}" height="{h - 2}" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/>', text(bx + 8 if al == "left" else bx + w - 8, by + h / 2 + 7, v, size=size, bold=True, anchor="start" if al == "left" else "end")]
        return g, cb

    def strong(cb, key, c=AMBER):
        x, y, w, h = cb(key)
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{c[1]}" stroke-width="5"/>'

    # Course page picture: the Cove row and the Car column meet
    g, cb = sheet_(24, 56, boats, {"A3": BLUE, "B3": BLUE, "C3": BLUE, "D1": GREEN, "D2": GREEN, "D3": AMBER}, cw=97, rh=42, hw=44, hh=30, size=21)
    parts = [text(240, 38, "Advanced lookups", size=26, bold=True), *g, strong(cb, "D3"), box(24, 268, 432, 52, AMBER, sw=2), text(240, 302, "=INDEX(\u2026,MATCH,MATCH)", size=25, bold=True, mono=True)]
    write("section-5-advanced-lookups.svg", svg("A price table with the Cove row and the Car column coloured. They meet at 31. Under it is the formula INDEX with two MATCH functions", parts, h=340, w=480))

    # 1. MATCH gives a position
    g, cb = sheet_(40, 86, [r[:2] for r in boats], {"A2": GREY_BOX, "A3": AMBER, "A4": GREY_BOX}, cw=118, rh=62, hw=48, hh=34, size=25)
    parts = [text(320, 50, '=MATCH("Cove",A2:A4,0)', size=33, bold=True, mono=True), *g, strong(cb, "A3")]
    for k, (r, c) in enumerate(((2, WHITE_BOX), (3, AMBER), (4, WHITE_BOX)), 1):
        y = cb(f"A{r}")[1]
        parts += [arrow(f"M378 {y + 31}H338"), box(384, y + 6, 60, 50, c, sw=4 if k == 2 else 2), text(414, y + 42, str(k), size=30, bold=True, mono=True)]
    parts += [text(456, cb("A3")[1] + 41, "the answer", size=25, bold=True, anchor="start"), text(456, cb("A2")[1] + 39, "start here", size=22, anchor="start"),
              box(24, 388, 592, 70, GREY_BOX, sw=2), text(320, 418, "Cove is in row 3 of the sheet,", size=24, bold=True), text(320, 447, "but it is number 2 in the range A2:A4.", size=24, bold=True)]
    write("match-position.svg", svg("=MATCH(\"Cove\",A2:A4,0) looks down A2:A4. Bay is 1, Cove is 2 and Reef is 3, so the answer is 2, even though Cove is in row 3 of the sheet", parts))

    # 2. Nearest match on a number line
    parts = [text(320, 46, "=MATCH(12,A2:A4,1)", size=33, bold=True, mono=True)]
    for x, w, n, k, c in ((24, 128, "0", 1, BLUE), (152, 244, "5", 2, AMBER), (396, 220, "20", 3, GREEN)):
        parts += [box(x, 176, w, 92, c, rx=0, sw=4 if k == 2 else 3), text(x + w / 2, 234, f"position {k}", size=23, bold=True), f'<path d="M{x} 166V282" stroke="{INK}" stroke-width="5"/>', text(x + (6 if k == 1 else 0), 312, n, size=30, bold=True, mono=True)]
    parts += [box(238, 82, 84, 50, WHITE_BOX), text(280, 117, "12", size=30, bold=True, mono=True), arrow("M280 136V170"), box(24, 340, 592, 114, GREY_BOX, sw=2),
              text(320, 376, "20 is too big. 5 is the largest value", size=24, bold=True), text(320, 406, "that is not bigger than 12.", size=24, bold=True), text(320, 440, "5 is in position 2, so the answer is 2.", size=23)]
    write("match-nearest.svg", svg("A number line with bands that start at 0, 5 and 20. The value 12 is between 5 and 20. The largest value that is not bigger than 12 is 5, which is in position 2", parts))

    # 3. INDEX goes down, then across
    g, cb = sheet_(24, 78, boats, {k: BLUE for k in ("B2", "C2", "D2", "B3", "C3", "B4", "C4", "D4")} | {"D3": AMBER}, cw=100, rh=62, hw=46, hh=34, size=25)
    yb = cb("D3")[1]
    parts = [text(320, 50, "=INDEX(B2:D4,2,3)", size=35, bold=True, mono=True), *g, strong(cb, "D3")]
    parts += [box(488, 92, 128, 84, GREEN), text(552, 126, "row 2", size=25, bold=True), text(552, 158, "go down", size=21), box(488, 190, 128, 84, PURPLE), text(552, 224, "column 3", size=25, bold=True), text(552, 256, "go across", size=21),
              box(488, 288, 128, 74, AMBER), text(552, 338, "31", size=38, bold=True, mono=True), box(24, 388, 592, 70, GREY_BOX, sw=2), text(320, 418, "Count inside the blue range B2:D4.", size=24, bold=True), text(320, 447, "Its first row is row 2 of the sheet.", size=23)]
    write("index-down-across.svg", svg("=INDEX(B2:D4,2,3). Inside the range B2:D4, go down to the second row and across to the third column. The cell there is D3 and it holds 31", parts))

    # 4. INDEX with MATCH, answer on the left
    g, cb = sheet_(110, 92, [("Name", "Town", "Card"), ("Amal", "Ely", "4417"), ("Boris", "Bath", "2096"), ("Carla", "Ely", "5530"), ("Dilip", "York", "3182")],
                   {"C2": BLUE, "C3": BLUE, "C4": BLUE, "A4": AMBER}, cw=124, rh=48, hw=46, hh=32, size=23)
    y = cb("A4")[1] + 24
    parts = [text(320, 40, "=INDEX(A2:A5,", size=29, bold=True, mono=True), text(320, 74, "MATCH(5530,C2:C5,0))", size=29, bold=True, mono=True), *g, strong(cb, "C4", BLUE), strong(cb, "A4"),
             text(536, 152, "1. MATCH", size=19, bold=True, anchor="start", fill=BLUE[1]), text(536, 178, "goes", size=20, anchor="start"), text(536, 202, "down", size=20, anchor="start"), arrow("M600 162V230", color=BLUE[1]),
             text(16, 152, "2. INDEX", size=20, bold=True, anchor="start", fill=AMBER[1]), text(16, 176, "answers", size=19, anchor="start"),
             box(24, 384, 288, 74, BLUE, sw=2), text(168, 415, "MATCH finds 5530", size=23, bold=True), text(168, 445, "in position 3.", size=23), box(328, 384, 288, 74, AMBER, sw=2), text(472, 415, "INDEX takes the", size=23), text(472, 445, "3rd name: Carla.", size=23, bold=True)]
    write("index-match-left.svg", svg("MATCH goes down the Card column and finds 5530 in position 3. INDEX then takes the third value of the Name column, which is Carla. The answer is to the left of the search column", parts))

    # 5. Two-way lookup
    g, cb = sheet_(24, 60, boats, {"A3": BLUE, "B3": BLUE, "C3": BLUE, "D1": GREEN, "D2": GREEN, "D3": AMBER}, cw=98, rh=56, hw=44, hh=34, size=25)
    parts = [text(320, 40, "Where do Cove and Car meet?", size=27, bold=True), *g, strong(cb, "D3"),
             box(476, 66, 140, 74, GREEN), text(546, 98, "MATCH Car", size=19, bold=True), text(546, 128, "column 3", size=22), box(476, 152, 140, 74, BLUE), text(546, 184, "MATCH Cove", size=19, bold=True), text(546, 214, "row 2", size=22), box(476, 238, 140, 80, AMBER), text(546, 292, "31", size=42, bold=True, mono=True),
             box(24, 340, 592, 118, GREY_BOX, sw=2), text(44, 376, "=INDEX(B2:D4,", size=25, bold=True, mono=True, anchor="start"), text(44, 410, "  MATCH(\"Cove\",A2:A4,0),", size=25, bold=True, mono=True, anchor="start", fill=BLUE[1]), text(44, 444, "  MATCH(\"Car\",B1:D1,0))", size=25, bold=True, mono=True, anchor="start", fill=GREEN[1]),
             text(604, 410, "row", size=23, bold=True, anchor="end", fill=BLUE[1]), text(604, 444, "column", size=23, bold=True, anchor="end", fill=GREEN[1])]
    parts = [p.replace("  MATCH", "\u00a0\u00a0MATCH") for p in parts]
    write("two-way-lookup.svg", svg("The first MATCH finds Cove in row 2 of the range. The second MATCH finds Car in column 3. INDEX takes the value where they meet, which is 31", parts))

    # 6. LOOKUP: two lists
    parts = [text(320, 46, "=LOOKUP(24,A2:A4,B2:B4)", size=33, bold=True, mono=True), text(262, 92, "list to search", size=22, bold=True), text(498, 92, "result range", size=22, bold=True)]
    for k, (a, b) in enumerate((("1", "0%"), ("10", "5%"), ("50", "12%"))):
        y, hot = 104 + k * 82, k == 1
        parts += [box(174, y, 176, 68, AMBER if hot else WHITE_BOX, sw=4 if hot else 2), text(262, y + 47, a, size=33, bold=True, mono=True), box(410, y, 176, 68, AMBER if hot else WHITE_BOX, sw=4 if hot else 2), text(498, y + 47, b, size=33, bold=True, mono=True)]
        if hot:
            parts += [arrow(f"M356 {y + 34}H402"), box(24, y + 4, 90, 60, BLUE), text(69, y + 46, "24", size=33, bold=True, mono=True), arrow(f"M120 {y + 34}H166")]
    parts += [box(24, 362, 592, 94, GREY_BOX, sw=2), text(320, 400, "24 is not in the list. 50 is too big, so use 10.", size=24, bold=True), text(320, 436, "The answer is beside it: 5%.", size=24)]
    write("lookup-two-lists.svg", svg("LOOKUP searches the list 1, 10, 50 for 24. The largest value that is not bigger is 10. It gives the answer from the same place in the second list, which is 5%", parts))

    # 7. TRANSPOSE spills
    g1, _ = sheet_(24, 78, [("Month", "Sales"), ("Jan", "120"), ("Feb", "95"), ("Mar", "140")], {"A1": BLUE, "A2": BLUE, "A3": BLUE, "A4": BLUE, "B1": GREEN, "B2": GREEN, "B3": GREEN, "B4": GREEN}, cw=88, rh=48, hw=40, hh=30, size=21)
    parts = [text(132, 58, "4 rows, 2 columns", size=22, bold=True), *g1, arrow("M252 190H298"), text(462, 98, "2 rows, 4 columns", size=22, bold=True)]
    for r, (row, c) in enumerate(((("Month", "Jan", "Feb", "Mar"), BLUE), (("Sales", "120", "95", "140"), GREEN))):
        for k, v in enumerate(row):
            w = 90 if k == 0 else 72
            x = 308 + (0 if k == 0 else 90 + (k - 1) * 72)
            parts += [box(x, 114 + r * 62, w, 62, c, rx=0, sw=2), text(x + w / 2, 153 + r * 62, v, size=22, bold=k == 0)]
    parts += [f'<rect x="308" y="114" width="90" height="62" fill="none" stroke="{AMBER[1]}" stroke-width="6"/>', text(308, 272, "\u2191 The formula is only here.", size=22, bold=True, anchor="start", fill=AMBER[1]),
              text(320, 362, "=TRANSPOSE(A1:B4)", size=35, bold=True, mono=True), box(24, 386, 592, 72, GREY_BOX, sw=2), text(320, 416, "One formula fills all eight cells.", size=24, bold=True), text(320, 446, "They must be empty, or you see #SPILL!", size=23)]
    write("transpose-spill.svg", svg("The table A1:B4 has 4 rows and 2 columns. TRANSPOSE typed in one cell fills 2 rows and 4 columns: Month, Jan, Feb, Mar and Sales, 120, 95, 140", parts))

    # 8. Which lookup?
    parts = [text(320, 42, "Which lookup do I need?", size=28, bold=True)]
    for k, (a, b, f1, f2, c) in enumerate((("One exact answer", "a code, a name", "XLOOKUP", "or INDEX with MATCH", BLUE), ("A row and a column", "a price table", "INDEX", "with two MATCH functions", GREEN), ("A band", "a grade, a discount", "LOOKUP", "or MATCH with 1", AMBER))):
        y = 66 + k * 132
        parts += [box(24, y, 254, 116, c), text(151, y + 52, a, size=25, bold=True), text(151, y + 86, b, size=21), arrow(f"M284 {y + 58}H326"), box(334, y, 282, 116, WHITE_BOX), text(475, y + 54, f1, size=33, bold=True, mono=True), text(475, y + 90, f2, size=20, bold=True)]
    write("choose-a-lookup.svg", svg("Three jobs and the function for each. One exact answer: XLOOKUP, or INDEX with MATCH. A row and a column: INDEX with two MATCH functions. A band: LOOKUP, or MATCH with 1", parts))


def section_6():
    """Cleaning and Combining Data. Run: python3 scripts/make_excel_advanced_diagrams.py 6"""

    def cells_(x, y, rows, ws, h, size=22, tint=None, head=True, mono=False):
        """A plain table without row and column letters. tint: {(row, column): colour}."""
        out, tint = [], tint or {}
        for r, row in enumerate(rows):
            cx = x
            for c, v in enumerate(row):
                col = tint.get((r, c)) or (GREY_BOX if head and r == 0 else WHITE_BOX)
                out += [box(cx, y + r * h, ws[c], h, col, rx=0, sw=2), text(cx + 10, y + r * h + h / 2 + size * 0.35, v, size=size, bold=head and r == 0 or (r, c) in tint, anchor="start", mono=mono)]
                cx += ws[c]
        return out

    # Course page picture: messy to clean
    parts = [text(240, 38, "Clean your data", size=26, bold=True), text(106, 76, "Before", size=20, bold=True), text(374, 76, "After", size=20, bold=True),
             *cells_(20, 88, [("Ana", "Medium"), ("Bo", "Med"), ("Ana", "Medium"), ("Mei", "Large")], (72, 100), 44, 21, {(1, 1): AMBER, (2, 0): RED, (2, 1): RED}, head=False), arrow("M204 176H276"),
             *cells_(288, 88, [("Ana", "Medium"), ("Bo", "Medium"), ("Mei", "Large")], (72, 100), 44, 21, {(1, 1): GREEN}, head=False),
             box(20, 282, 440, 42, BLUE, rx=10, sw=2), text(240, 311, "import \u2022 split \u2022 fix \u2022 combine", size=23, bold=True)]
    write("section-6-cleaning-data.svg", svg("A messy list with Med, Medium and a repeated Ana goes through an arrow and becomes a clean list with three different people and one spelling of Medium", parts, h=340, w=480))

    # 1. A text file becomes columns
    parts = [text(320, 42, "Each delimiter starts a new column", size=27, bold=True), box(60, 64, 520, 132, GREY_BOX, sw=2), text(80, 94, "desk.txt", size=20, bold=True, anchor="start")]
    for x, v, c in ((104, "0041", BLUE), (232, ";", AMBER), (278, "Ana", GREEN), (386, ";", AMBER), (432, "Expert", PURPLE)):
        w = 40 if v == ";" else 122 if v != "Ana" else 102
        parts += [box(x, 110, w, 62, c, rx=6, sw=4 if v == ";" else 2), text(x + w / 2, 152, v, size=29 if v == "Expert" else 32, bold=True, mono=True)]
    parts += [arrow("M165 204V262"), arrow("M329 204V262"), arrow("M493 204V262"),
              *cells_(74, 270, [("Number", "Name", "Level"), ("0041", "Ana", "Expert")], (164, 164, 164), 50, 25, {(1, 0): BLUE, (1, 1): GREEN, (1, 2): PURPLE}),
              box(24, 392, 592, 64, AMBER, sw=2), text(320, 432, "In this file, the delimiter is a semicolon: ;", size=25, bold=True)]
    write("text-file-to-columns.svg", svg("A text file with the line 0041;Ana;Expert. Each semicolon starts a new field, so 0041, Ana and Expert go in three columns", parts))

    # 2. General or Text
    parts = [text(320, 46, "One code, two column types", size=28, bold=True), box(220, 68, 200, 84, GREY_BOX), text(320, 96, "in the file", size=20), text(320, 138, "0041", size=36, bold=True, mono=True), arrow("M250 158L172 210"), arrow("M390 158L468 210")]
    for x, name, v, why, c, al in ((24, "General", "41", "a number: no zeros", RED, "end"), (332, "Text", "0041", "text: the zeros stay", GREEN, "start")):
        parts += [box(x, 218, 284, 164, c), text(x + 142, 254, name, size=28, bold=True), box(x + 42, 270, 200, 56, WHITE_BOX, rx=0, sw=2), text(x + (230 if al == "end" else 54), 310, v, size=34, bold=True, mono=True, anchor=al), text(x + 142, 362, why, size=22)]
    parts += [box(24, 400, 592, 58, AMBER, sw=2), text(320, 437, "Codes and phone numbers: choose Text.", size=25, bold=True)]
    write("column-types.svg", svg("The code 0041 imported in two ways. As General it becomes the number 41 on the right of its cell. As Text it stays 0041 on the left of its cell", parts))

    # 3. Text to Columns
    parts = [text(320, 44, "Text to Columns, split at the space", size=27, bold=True)]
    for x, L, w in ((40, "A", 220), (260, "B", 170), (430, "C", 170)):
        parts += [text(x + w / 2, 84, L, size=22, bold=True)]
    parts += [text(24, 124, "1", size=20, bold=True), text(24, 176, "2", size=20, bold=True),
              *cells_(40, 92, [("Member", "First name", "Surname"), ("Ana Reyes", "Ana", "Reyes")], (220, 170, 170), 52, 25, {(1, 1): BLUE, (1, 2): GREEN}),
              f'<rect x="260" y="144" width="170" height="52" fill="none" stroke="{AMBER[1]}" stroke-width="6"/>', arrow("M345 262V206"), text(345, 292, "Destination: B2", size=25, bold=True, fill=AMBER[1]),
              box(24, 318, 288, 138, GREY_BOX, sw=2), text(168, 354, "Destination B2:", size=24, bold=True), text(168, 390, "column A stays", size=24), text(168, 422, "as it was", size=24),
              box(328, 318, 288, 138, RED, sw=2), text(472, 354, "Destination A2:", size=24, bold=True), text(472, 390, "Ana replaces the", size=24), text(472, 422, "full name", size=24)]
    write("text-to-columns.svg", svg("Ana Reyes is in A2. Text to Columns splits it at the space. With the Destination B2, Ana goes in B2, Reyes goes in C2, and A2 does not change. With the Destination A2, Ana replaces the full name", parts))

    # 4. Paste Values
    parts = [text(320, 44, "What is inside C2?", size=28, bold=True)]
    for y, name, inside, note, c in ((66, "Before", '=A2&" "&B2', "C2 needs A2 and B2.", AMBER), (262, "After Paste Values", "Ana Reyes", "C2 needs no other cells.", GREEN)):
        parts += [box(24, y, 592, 150, c), text(44, y + 36, name, size=25, bold=True, anchor="start"), box(44, y + 52, 330, 58, WHITE_BOX, sw=2), text(60, y + 91, inside, size=29, bold=True, mono=True, anchor="start"), text(44, y + 138, note, size=22, anchor="start"),
                  text(500, y + 58, "The cell shows", size=20), box(404, y + 70, 192, 50, WHITE_BOX, rx=0, sw=2), text(500, y + 104, "Ana Reyes", size=25)]
    parts += [arrow("M320 220V256"), text(320, 448, "Now you can delete columns A and B.", size=25, bold=True)]
    write("paste-values.svg", svg("Before Paste Values, C2 holds the formula =A2&\" \"&B2 and needs A2 and B2. After it, C2 holds the text Ana Reyes and needs no other cells, so columns A and B can be deleted", parts))

    # 5. Replace: part of a cell or the whole cell
    parts = [text(320, 44, "Replace Med with Medium", size=28, bold=True), text(206, 96, "without the tick", size=21, bold=True), text(476, 84, "Match entire", size=21, bold=True), text(476, 108, "cell contents", size=21, bold=True)]
    for k, (old, a, b, ca, cb) in enumerate((("Med", "Medium", "Medium", GREEN, GREEN), ("Medium", "Mediumium", "Medium", RED, GREEN))):
        y = 124 + k * 112
        parts += [text(24, y + 26, "The cell holds " + old + ":", size=22, anchor="start"), box(60, y + 38, 250, 56, ca), text(185, y + 76, a, size=29, bold=True), box(350, y + 38, 250, 56, cb), text(475, y + 76, b, size=29, bold=True)]
    parts += [box(24, 362, 592, 94, AMBER, sw=2), text(320, 400, "Medium starts with Med, so it changes too.", size=25, bold=True), text(320, 434, "The tick leaves it alone.", size=24)]
    write("replace-whole-cell.svg", svg("Replace Med with Medium. Without the tick, Med becomes Medium, but Medium becomes Mediumium. With Match entire cell contents, Med becomes Medium and Medium does not change", parts))

    # 6. Which columns must match
    rows = [("11", "Mei Tan"), ("14", "Piet Lund"), ("17", "Mei Tan"), ("14", "Piet Lund")]
    parts = [text(320, 42, "Which columns do you tick?", size=28, bold=True)]
    for x, name, gone, note, note2, c in ((24, "Tick Name", (2, 3), "Member 17 is lost,", "a real person!", RED), (332, "Tick No", (3,), "Only the repeated", "member 14 is gone.", GREEN)):
        parts += [box(x, 62, 284, 396, c), text(x + 142, 98, name, size=26, bold=True), *cells_(x + 17, 114, [("No", "Name"), *rows], (70, 180), 46, 23, {(r + 1, k): GREY_BOX for r in gone for k in (0, 1)})]
        parts += [f'<path d="M{x + 22} {114 + (r + 1) * 46 + 23}H{x + 262}" stroke="{RED[1]}" stroke-width="5"/>' for r in gone]
        parts += [text(x + 142, 388, note, size=23, bold=True), text(x + 142, 420, note2, size=23, bold=True)]
    write("which-columns-match.svg", svg("The same list compared in two ways. Tick Name and member 17 is lost, because two people are called Mei Tan. Tick No and only the repeated member 14 is removed", parts))

    # 7. Append or match
    parts = [text(320, 40, "Two ways to combine two lists", size=27, bold=True), box(24, 58, 592, 196, BLUE), text(44, 92, "Append: more rows", size=25, bold=True, anchor="start"),
             *cells_(44, 106, [("Ana", "2"), ("Bo", "1")], (90, 50), 42, 22, head=False), text(212, 158, "+", size=36, bold=True), *cells_(240, 106, [("Dana", "3")], (90, 50), 42, 22, {(0, 0): GREEN, (0, 1): GREEN}, head=False), arrow("M394 148H444"),
             *cells_(454, 106, [("Ana", "2"), ("Bo", "1"), ("Dana", "3")], (90, 50), 42, 22, {(2, 0): GREEN, (2, 1): GREEN}, head=False),
             box(24, 270, 592, 188, AMBER), text(44, 304, "Match: more columns", size=25, bold=True, anchor="start"),
             *cells_(44, 320, [("C14", "Ada"), ("C08", "Cleo")], (64, 76), 42, 22, {(0, 0): PURPLE, (1, 0): PURPLE}, head=False), text(204, 372, "+", size=36, bold=True), *cells_(224, 320, [("C08", "60"), ("C14", "75")], (64, 50), 42, 22, {(0, 0): PURPLE, (1, 0): PURPLE, (0, 1): GREEN, (1, 1): GREEN}, head=False),
             arrow("M346 362H384"), *cells_(396, 320, [("C14", "Ada", "75"), ("C08", "Cleo", "60")], (64, 76, 50), 42, 22, {(0, 0): PURPLE, (1, 0): PURPLE, (0, 2): GREEN, (1, 2): GREEN}, head=False),
             text(320, 440, "The card number is the shared field.", size=23, bold=True)]
    write("two-ways-to-combine.svg", svg("Two ways to combine lists. Append puts Dana's row under Ana and Bo. Match uses the card number, the shared field, to bring each payment in as a new column", parts))


def rows_(x, y, rows, ws, h, size=22, tint=None, gap=()):
    """A plain table: every row a tuple of text. The last column is on the right. tint: {row: colour}. gap: rows drawn pale, because they are hidden."""
    out, tint = [], tint or {}
    for r, row in enumerate(rows):
        cx = x
        for c, v in enumerate(row):
            last = c == len(row) - 1
            out += [box(cx, y + r * h, ws[c], h, tint.get(r, WHITE_BOX), rx=0, sw=2),
                    text(cx + (ws[c] - 10 if last else 10), y + r * h + h / 2 + size * 0.35, v, size=size, bold=r in tint and r not in gap, anchor="end" if last else "start", fill="#6b7280" if r in gap else INK)]
            cx += ws[c]
    return out


def section_7():
    """Summarising Data, lessons 1 to 3. Run: python3 scripts/make_excel_advanced_diagrams.py 7"""
    # Course page picture: a long list becomes a short one
    parts = [text(240, 38, "From long to short", size=26, bold=True),
             *rows_(20, 60, [("Books", "35"), ("Books", "50"), ("Books", "25"), ("Cakes", "60"), ("Cakes", "45"), ("Toys", "20"), ("Toys", "30")], (100, 56), 30, 19), arrow("M186 165H236"),
             *rows_(246, 88, [("Books", "110"), ("Cakes", "105"), ("Toys", "50"), ("Total", "265")], (140, 74), 40, 23, {3: GREEN}),
             box(20, 284, 440, 42, BLUE, rx=10, sw=2), text(240, 312, "=SUBTOTAL(9,C2:C8)", size=23, bold=True, mono=True)]
    write("section-7-summarising-data.svg", svg("A long list of stalls goes through an arrow and becomes a short list with one total for Books, Cakes and Toys and a grand total of 265", parts, h=340, w=480))

    # 1. SUM or SUBTOTAL on a filtered list
    pale = ("#f3f4f6", "#9ca3af")
    parts = [text(320, 40, "A filter shows only the blue items", size=27, bold=True)]
    for x, name, res, col, tint, g, say in ((24, "SUM", "40", AMBER, {0: AMBER, 1: AMBER, 2: AMBER, 3: AMBER}, (), "adds every row"),
                                            (332, "SUBTOTAL", "25", GREEN, {0: GREEN, 1: pale, 2: pale, 3: GREEN}, (1, 2), "adds what shows")):
        parts += [box(x, 60, 284, 398, WHITE_BOX), text(x + 142, 98, name, size=28, bold=True, mono=True),
                  *rows_(x + 22, 116, [("Goggles", "Blue", "14"), ("Cap", "Red", "9"), ("Towel", "Red", "6"), ("Fins", "Blue", "11")], (104, 76, 60), 46, 22, tint, g),
                  arrow(f"M{x + 142} 306V340"), box(x + 72, 346, 140, 58, col), text(x + 142, 387, res, size=36, bold=True), text(x + 142, 440, say, size=24, bold=True)]
    write("sum-or-subtotal.svg", svg("The same filtered list added up in two ways. SUM still adds the hidden rows and gives 40. SUBTOTAL leaves out the two red rows, which the filter hides, and gives 25", parts))

    # 2. Sort first
    parts = [text(320, 40, "Sort before you add subtotals", size=28, bold=True)]
    for x, head, rows, col, tint, say in ((24, "Not sorted", [("Books", "35"), ("Books Total", "35"), ("Cakes", "60"), ("Cakes Total", "60"), ("Books", "50"), ("Books Total", "50")], RED, {1: RED, 3: GREY_BOX, 5: RED}, "Two totals for Books"),
                                          (332, "Sorted A to Z", [("Books", "35"), ("Books", "50"), ("Books Total", "85"), ("Cakes", "60"), ("Cakes Total", "60")], GREEN, {2: GREEN, 4: GREY_BOX}, "One total for Books")):
        parts += [box(x, 60, 284, 398, WHITE_BOX), text(x + 142, 96, head, size=26, bold=True), *rows_(x + 22, 112, rows, (174, 66), 46, 23, tint), box(x + 14, 402, 256, 44, col, rx=8, sw=2), text(x + 142, 432, say, size=22, bold=True)]
    write("sort-before-subtotal.svg", svg("The same list with subtotals in two ways. Not sorted, Books gets two subtotals, 35 and 50. Sorted from A to Z first, Books gets one subtotal, 85", parts))

    # 3. Three outline levels
    lists = [("1", [("Grand Total", "265")], "the grand total"), ("2", [("Books Total", "110"), ("Cakes Total", "105"), ("Toys Total", "50"), ("Grand Total", "265")], "the subtotals"),
             ("3", [("Books", "35"), ("Books", "50"), ("Books", "25"), ("Books Total", "110"), ("Cakes", "60"), ("\u2026", "\u2026"), ("Grand Total", "265")], "every row")]
    parts = [text(320, 38, "Click a number to choose the detail", size=27, bold=True)]
    for k, (n, rows, say) in enumerate(lists):
        x = 16 + k * 206
        tint = {r: (GREEN if v[0] == "Grand Total" else BLUE) for r, v in enumerate(rows) if v[0].endswith("Total")}
        parts += [box(x, 56, 196, 408, WHITE_BOX), box(x + 74, 68, 48, 48, AMBER, rx=6), text(x + 98, 103, n, size=32, bold=True), *rows_(x + 6, 130, rows, (130, 54), 40, 20, tint), text(x + 98, 448, say, size=21, bold=True)]
    write("outline-levels.svg", svg("The same list at three outline levels. Level 1 shows only the grand total, 265. Level 2 also shows the totals for Books, Cakes and Toys. Level 3 shows every row", parts))



def bars(x, y, w, h, groups, cols, top=10):
    """Columns side by side on an axis. groups: [(label, [values])]."""
    out, gw = [], w / len(groups)
    for k, (name, vals) in enumerate(groups):
        bw = (gw - 16) / len(vals)
        for i, v in enumerate(vals):
            bh = h * v / top
            out.append(f'<rect x="{x + k * gw + 8 + i * bw:.1f}" y="{y + h - bh:.1f}" width="{bw - 3:.1f}" height="{bh:.1f}" fill="{cols[i][0]}" stroke="{cols[i][1]}" stroke-width="2"/>')
        out.append(text(x + k * gw + gw / 2, y + h + 25, name, size=20, bold=True))
    return out + [f'<path d="M{x} {y + h}H{x + w}" stroke="{INK}" stroke-width="3"/>']


def section_7b():
    """Summarising Data, lessons 4 to 7: pivot tables and pivot charts. Run: python3 scripts/make_excel_advanced_diagrams.py 7b"""
    # 1. From a list to a pivot table
    drinks = [("Mango", "12"), ("Berry", "8"), ("Mango", "15"), ("Lime", "6"), ("Berry", "10"), ("Lime", "9"), ("Mango", "7")]
    col = {"Mango": AMBER, "Berry": PURPLE, "Lime": GREEN}
    parts = [text(320, 40, "One row for each different drink", size=28, bold=True), text(134, 84, "The list", size=24, bold=True), text(474, 84, "The pivot table", size=24, bold=True),
             *rows_(34, 98, [("Drink", "Sold")] + drinks, (124, 76), 44, 23, {0: GREY_BOX} | {k: col[d] for k, (d, _) in enumerate(drinks, 1)}), arrow("M248 270H318", width=6),
             *rows_(334, 160, [("Row Labels", "Sum of Sold"), ("Berry", "18"), ("Lime", "15"), ("Mango", "34"), ("Grand Total", "67")], (140, 142), 46, 22, {0: BLUE, 1: PURPLE, 2: GREEN, 3: AMBER, 4: BLUE})]
    write("list-to-pivot-table.svg", svg("A list of seven sales goes through an arrow and becomes a pivot table. It has one row for each drink: Berry 18, Lime 15 and Mango 34, and a grand total of 67", parts))

    # 2. The four areas
    parts = [text(320, 40, "Where does each field go?", size=28, bold=True), text(150, 84, "The four boxes", size=23, bold=True), text(476, 84, "The pivot table", size=23, bold=True)]
    for x, y, name, f, c in ((20, 100, "Filters", "Age", RED), (154, 100, "Columns", "Day", GREEN), (20, 226, "Rows", "Type", BLUE), (154, 226, "Values", "Loans", AMBER)):
        parts += [box(x, y, 128, 116, c, rx=8), text(x + 64, y + 38, name, size=24, bold=True), box(x + 14, y + 56, 100, 42, WHITE_BOX, rx=6, sw=2), text(x + 64, y + 85, f, size=22)]
    parts += [box(316, 100, 150, 46, RED, rx=4), text(391, 131, "Age: All", size=22, bold=True)]
    for k, d in enumerate(("Mon", "Tue", "Wed")):
        parts += [box(420 + k * 68, 166, 68, 48, GREEN, rx=0, sw=2), text(454 + k * 68, 198, d, size=22, bold=True)]
    for r, (n, v) in enumerate((("Comics", "14 9 12"), ("Guides", "4 6 2"), ("Novels", "11 16 8"))):
        parts += [box(316, 214 + r * 48, 104, 48, BLUE, rx=0, sw=2), text(368, 246 + r * 48, n, size=22, bold=True)]
        for k, q in enumerate(v.split()):
            parts += [box(420 + k * 68, 214 + r * 48, 68, 48, AMBER, rx=0, sw=2), text(454 + k * 68, 246 + r * 48, q, size=22)]
    parts += [box(20, 384, 604, 72, GREY_BOX, rx=10, sw=2), text(322, 413, "Rows go down. Columns go across.", size=23, bold=True), text(322, 443, "Values are the numbers in the middle.", size=22)]
    write("pivot-table-areas.svg", svg("The four areas of the PivotTable Fields list beside a pivot table. The Rows field goes down the side, the Columns field goes across the top, the Values are the numbers in the middle and the Filters field is above the table", parts))

    # 3. The average uses all the records
    parts = [text(320, 40, "The grand total uses all the flights", size=28, bold=True)]
    for x, name, vals, m, c in ((24, "Dart", ("12", "18", "15"), "15", BLUE), (344, "Glider", ("20", "24"), "22", GREEN)):
        parts += [box(x, 62, 272, 160, c), text(x + 136, 98, name, size=27, bold=True), text(x + 136, 205, f"Average: {m}", size=26, bold=True)]
        w = 72 * len(vals)
        parts += [q for k, v in enumerate(vals) for q in (box(x + 136 - w / 2 + k * 72 + 4, 114, 64, 50, WHITE_BOX, rx=6, sw=2), text(x + 136 - w / 2 + k * 72 + 36, 148, v, size=26))]
    for y, c, ok, a, b in ((244, GREEN, "\u2713", "12 + 18 + 15 + 20 + 24 = 89", "89 / 5 flights = 17.8"), (354, RED, "\u2717", "15 + 22 = 37", "37 / 2 planes = 18.5")):
        parts += [box(24, y, 592, 98, c), text(66, y + 63, ok, size=44, bold=True), text(346, y + 40, a, size=26), text(346, y + 78, b, size=27, bold=True)]
    write("average-of-all-records.svg", svg("Five flights: Dart 12, 18 and 15, Glider 20 and 24. The average for Dart is 15 and for Glider 22. All five flights together have an average of 17.8, which is the grand total. The average of 15 and 22 is 18.5, and it is wrong", parts))

    # 4. Swap the fields, swap the chart
    may, jun = ("#4472c4", "#264478"), ("#ed7d31", "#9e480e")
    parts = [text(320, 40, "Swap the fields to turn the chart", size=28, bold=True)]
    for x, rows, cols, groups, cc, names in ((16, "Team", "Month", [("Foxes", [4, 8]), ("Hawks", [5, 2]), ("Owls", [6, 3])], (may, jun), ("May", "Jun")),
                                             (328, "Month", "Team", [("May", [4, 5, 6]), ("Jun", [8, 2, 3])], (("#fbbf24", "#92400e"), ("#a78bfa", "#5b21b6"), ("#34d399", "#065f46")), ("Foxes", "Hawks", "Owls"))):
        parts += [box(x, 60, 296, 400, WHITE_BOX), text(x + 148, 94, f"Rows: {rows}", size=23, bold=True), text(x + 148, 124, f"Columns: {cols}", size=23, bold=True), *bars(x + 18, 146, 260, 220, groups, cc)]
        step = 268 / len(names)
        for k, n in enumerate(names):
            cx = x + 14 + k * step + (step - 24 - len(n) * 11) / 2
            parts += [f'<rect x="{cx:.0f}" y="418" width="18" height="18" fill="{cc[k][0]}" stroke="{cc[k][1]}" stroke-width="2"/>', text(cx + 24, 434, n, size=20, anchor="start")]
    write("pivot-chart-swap.svg", svg("The same goals in two pivot charts. With Team in Rows and Month in Columns, the teams are along the axis and the months are the colours. With the fields swapped, the months are along the axis and the teams are the colours", parts))


def wedge(cx, cy, r, a, z, col, pull=0):
    """A pie slice from a to z (parts of the pie, from the top), pulled out by pull pixels."""
    from math import cos, pi, sin
    a, z = a * 2 * pi - pi / 2, z * 2 * pi - pi / 2
    m = (a + z) / 2
    cx, cy = cx + pull * cos(m), cy + pull * sin(m)
    return f'<path d="M{cx:.1f} {cy:.1f}L{cx + r * cos(a):.1f} {cy + r * sin(a):.1f}A{r} {r} 0 {int(z - a > pi)} 1 {cx + r * cos(z):.1f} {cy + r * sin(z):.1f}Z" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>'


def section_8():
    """Exam Charts. Run: python3 scripts/make_excel_advanced_diagrams.py 8"""
    blue, orange, green, amber = ("#60a5fa", "#1e3a8a"), ("#fb923c", "#7c2d12"), ("#4ade80", "#14532d"), ("#fbbf24", "#78350f")

    def two_axes(x, y, w, h, vals, line, left, right, names, size):
        """Columns with a scale on the left and a line with a scale on the right."""
        out = bars(x, y, w, h, [(n, [v]) for n, v in zip(names, vals)], [blue], left[-1])
        gw, pts = w / len(names), []
        for k, v in enumerate(line):
            pts.append((x + gw * (k + 0.5), y + h - h * v / right[-1]))
        out.append(f'<path d="M{" L".join(f"{a:.0f} {b:.0f}" for a, b in pts)}" fill="none" stroke="#c2410c" stroke-width="5" stroke-linejoin="round"/>')
        out += [f'<circle cx="{a:.0f}" cy="{b:.0f}" r="8" fill="#fb923c" stroke="#7c2d12" stroke-width="2"/>' for a, b in pts]
        out += [text(x - 8, y + h - h * v / left[-1] + 7, str(v), size=size, anchor="end", bold=True, fill="#1e40af") for v in left]
        out += [text(x + w + 8, y + h - h * v / right[-1] + 7, str(v), size=size, anchor="start", bold=True, fill="#9a3412") for v in right]
        return out

    # Course page picture: a combination chart
    parts = [text(240, 38, "Two scales, one chart", size=26, bold=True), box(14, 54, 452, 272, WHITE_BOX), *two_axes(72, 82, 332, 200, [180, 240, 310, 430, 390], [18, 21, 24, 28, 27], [0, 250, 500], [0, 15, 30], ["Mon", "Tue", "Wed", "Thu", "Fri"], 20)]
    write("section-8-exam-charts.svg", svg("A combination chart with blue columns from Monday to Friday and an orange line. The columns use the scale on the left, from 0 to 500, and the line uses the scale on the right, from 0 to 30", parts, h=340, w=480))

    # 1. Separate ranges
    rows = [("Plant", "Stock", "Price", "Sold"), ("Fern", "40", "6", "31"), ("Ivy", "25", "4", "18"), ("Rose", "60", "9", "47")]
    pale, wide = ("#f3f4f6", "#9ca3af"), (78, 74, 70, 66)
    parts = [text(320, 40, "Select only the columns you need", size=28, bold=True)]
    for r, row in enumerate(rows):
        cx = 18
        for c, v in enumerate(row):
            on = c in (0, 3)
            parts += [box(cx, 84 + r * 52, wide[c], 52, GREEN if on else pale, rx=0, sw=2), text(cx + wide[c] / 2, 118 + r * 52, v, size=22, bold=on, fill=INK if on else "#4b5563")]
            cx += wide[c]
    parts += [box(18, 320, 288, 52, WHITE_BOX, rx=8), text(162, 354, "A1:A4,D1:D4", size=27, bold=True, mono=True), text(162, 410, "Hold Ctrl for the", size=23), text(162, 438, "second range", size=23), arrow("M312 200H350", width=6),
              box(358, 72, 268, 380, WHITE_BOX), text(492, 108, "Sold", size=26, bold=True), *bars(376, 126, 232, 270, [("Fern", [31]), ("Ivy", [18]), ("Rose", [47])], [green], 50)]
    write("separate-ranges.svg", svg("A table with four columns. The Plant and Sold columns are green, because they are selected as A1:A4 and D1:D4. The two columns in between are grey. An arrow goes to a column chart of the plants sold", parts))

    # 2. Switch Row/Column
    parts = [text(320, 40, "Switch Row/Column", size=28, bold=True)]
    for x, say, groups, cols, keys in ((16, "Groups: drinks", [("Tea", [24, 36]), ("Cocoa", [18, 42]), ("Juice", [30, 15])], (blue, orange), ("Small", "Large")),
                                       (328, "Groups: sizes", [("Small", [24, 18, 30]), ("Large", [36, 42, 15])], (green, amber, ("#a78bfa", "#4c1d95")), ("Tea", "Cocoa", "Juice"))):
        parts += [box(x, 60, 296, 400, WHITE_BOX), text(x + 148, 98, say, size=25, bold=True), *bars(x + 18, 122, 260, 244, groups, cols, 45)]
        step = 272 / len(keys)
        for k, n in enumerate(keys):
            cx = x + 12 + k * step + (step - 24 - len(n) * 11) / 2
            parts += [f'<rect x="{cx:.0f}" y="418" width="18" height="18" fill="{cols[k][0]}" stroke="{cols[k][1]}" stroke-width="2"/>', text(cx + 24, 434, n, size=20, anchor="start")]
    write("switch-row-column.svg", svg("The same numbers in two charts. In the first chart, the groups are the drinks and the colours are the sizes. After Switch Row/Column, the groups are the sizes and the colours are the drinks", parts))

    # 3. Two number scales
    parts = [text(320, 40, "Each series has its own scale", size=28, bold=True), box(14, 58, 612, 330, WHITE_BOX), *two_axes(92, 96, 456, 240, [180, 240, 310, 430, 390], [18, 21, 24, 28, 27], [0, 100, 200, 300, 400, 500], [0, 6, 12, 18, 24, 30], ["Mon", "Tue", "Wed", "Thu", "Fri"], 21),
             box(14, 400, 298, 66, BLUE), text(163, 427, "Primary axis (left)", size=22, bold=True), text(163, 455, "Ice creams sold", size=21), box(328, 400, 298, 66, AMBER), text(477, 427, "Secondary axis (right)", size=22, bold=True), text(477, 455, "Temperature (\u00b0C)", size=21)]
    write("two-number-scales.svg", svg("A combination chart. Blue columns use the primary axis on the left, from 0 to 500 ice creams. An orange line uses the secondary axis on the right, from 0 to 30 degrees", parts))

    # 4. Start at zero
    parts = [text(320, 40, "The same two numbers", size=28, bold=True)]
    for x, lo, hi, ticks, c, say in ((16, 480, 500, (480, 490, 500), RED, "Starts at 480: a trick"), (328, 0, 600, (0, 200, 400, 600), GREEN, "Starts at 0: fair")):
        parts += [box(x, 58, 296, 340, WHITE_BOX), *bars(x + 66, 92, 212, 250, [("North", [485 - lo]), ("East", [498 - lo])], [blue], hi - lo)]
        parts += [text(x + 58, 92 + 250 - 250 * (t - lo) / (hi - lo) + 7, str(t), size=21, anchor="end") for t in ticks]
        parts += [text(x + 66 + 53, 92 + 250 - 250 * (485 - lo) / (hi - lo) - 8, "485", size=22, bold=True), text(x + 66 + 159, 92 + 250 - 250 * (498 - lo) / (hi - lo) - 6, "498", size=22, bold=True), box(x, 410, 296, 54, c), text(x + 148, 445, say, size=23, bold=True)]
    write("start-at-zero.svg", svg("The same two numbers, 485 and 498, in two charts. When the axis starts at 480, the second column looks more than three times as tall. When the axis starts at 0, the two columns look almost the same", parts))

    # 5. The parts of a label
    parts = [text(320, 40, "What can a label say?", size=28, bold=True), wedge(170, 262, 144, 0, 0.45, blue), wedge(170, 262, 144, 0.45, 0.7, ("#e5e7eb", "#6b7280")), wedge(170, 262, 144, 0.7, 0.9, ("#e5e7eb", "#6b7280")), wedge(170, 262, 144, 0.9, 1, ("#e5e7eb", "#6b7280")), text(238, 262, "Bus", size=30, bold=True)]
    for k, (a, b, c) in enumerate((("Category name", "Bus", BLUE), ("Value", "90", AMBER), ("Percentage", "45%", GREEN))):
        parts += [box(356, 78 + k * 126, 264, 108, c), text(488, 116 + k * 126, a, size=24, bold=True), text(488, 164 + k * 126, b, size=36, bold=True)]
    parts += [text(170, 446, "90 of 200 students", size=23)]
    write("label-parts.svg", svg("A pie chart with one blue slice for Bus, 90 of 200 students. Three boxes show the labels that it can have: the category name Bus, the value 90 and the percentage 45%", parts))

    # 6. One sector or the whole pie
    cols, cuts = (blue, orange, amber, green), (0, 0.4, 0.6, 0.85, 1)
    parts = [text(320, 40, "One sector, or the whole pie?", size=28, bold=True)]
    for x, pulls, c, a, b in ((16, (0, 0, 0, 30), GREEN, "Click the pie, then", "click one slice again"), (328, (24, 24, 24, 24), RED, "Click the pie only once:", "every slice moves")):
        parts += [box(x, 58, 296, 320, WHITE_BOX), *[wedge(x + 148, 222, 108, cuts[k], cuts[k + 1], cols[k], p) for k, p in enumerate(pulls)], box(x, 390, 296, 76, c), text(x + 148, 422, a, size=23, bold=True), text(x + 148, 452, b, size=23, bold=True)]
    write("pull-out-one-sector.svg", svg("Two pie charts. In the first one, only one green sector is pulled out. In the second one, every sector is pulled out, because the whole pie was selected", parts))


def section_9():
    """What-if Models. Run: python3 scripts/make_excel_advanced_diagrams.py 9"""
    # Course page picture: forwards and backwards through a model
    parts = [text(240, 38, "Forwards and backwards", size=26, bold=True),
             box(16, 104, 150, 136, BLUE), text(91, 136, "Inputs", size=24, bold=True), text(91, 174, "Price 15", size=22), text(91, 208, "Places 12", size=22),
             box(314, 104, 150, 136, GREEN), text(389, 136, "Result", size=24, bold=True), text(389, 194, "Profit 30", size=26, bold=True),
             text(240, 88, "What if?", size=24, bold=True, fill="#1e40af"), arrow("M176 144H304", width=7), text(240, 274, "Goal Seek", size=24, bold=True, fill="#9a3412"), arrow("M304 204H176", width=7),
             box(16, 288, 448, 40, AMBER, rx=8, sw=2), text(240, 316, "Profit 150? The price must be 25", size=22, bold=True)]
    write("section-9-what-if-models.svg", svg("A model with its inputs, price 15 and places 12, on the left and the profit, 30, on the right. An arrow called What if goes from the inputs to the profit. An arrow called Goal Seek goes from the profit back to the inputs. For a profit of 150, the price must be 25", parts, h=340, w=480))

    # 1. Income, costs and profit as bars of the same length (120 dollars = 576 px)
    parts = [text(320, 42, "40 faces at $3 each", size=29, bold=True), box(32, 84, 576, 88, GREEN, rx=6), text(320, 139, "Income $120", size=32, bold=True)]
    x = 32
    for w, a, b, c in ((96, "$20", "", RED), (120, "$25", "", AMBER), (360, "Profit $75", "", BLUE)):
        parts += [box(x, 208, w, 88, c, rx=6), text(x + w / 2, 263, a, size=30, bold=True)]
        x += w
    parts += [box(32, 334, 280, 112, RED, rx=8), text(172, 372, "Variable costs", size=26, bold=True), text(172, 404, "Paint for every face", size=23), text(172, 433, "40 \u00d7 $0.50 = $20", size=22),
              box(328, 334, 280, 112, AMBER, rx=8), text(468, 372, "Fixed costs", size=26, bold=True), text(468, 404, "One table for the day", size=23), text(468, 433, "$25", size=22)]
    write("income-costs-profit.svg", svg("Income of 120 dollars is a long green bar. Under it, the same length is split into variable costs of 20 dollars, fixed costs of 25 dollars and a profit of 75 dollars", parts))

    # 2. Three scenarios
    parts = [text(320, 42, "One model, three scenarios", size=29, bold=True)]
    for x, name, case, n, p, c in ((14, "Rainy", "Worst case", "80", "\u2212$120", RED), (222, "Cloudy", "Most likely", "200", "$240", AMBER), (430, "Sunny", "Best case", "320", "$600", GREEN)):
        parts += [box(x, 70, 196, 300, c), text(x + 98, 114, name, size=31, bold=True), text(x + 98, 148, case, size=24), text(x + 98, 212, n, size=40, bold=True), text(x + 98, 242, "customers", size=23), text(x + 98, 310, p, size=38, bold=True), text(x + 98, 342, "profit", size=23)]
    parts += [box(14, 390, 612, 66, WHITE_BOX), text(320, 432, "The formulas are the same in all three", size=25, bold=True)]
    write("three-scenarios.svg", svg("Three cards for the noodle van. Rainy, the worst case: 80 customers and a loss of 120 dollars. Cloudy, the most likely case: 200 customers and a profit of 240 dollars. Sunny, the best case: 320 customers and a profit of 600 dollars", parts))

    # 3. The scenario picker
    parts = [text(320, 42, "One choice changes the model", size=29, bold=True), box(32, 72, 270, 62, AMBER, rx=6), text(140, 113, "Sunny", size=30, bold=True), box(252, 72, 50, 62, WHITE_BOX, rx=6), '<path d="M264 96h26l-13 16z" fill="#374151"/>',
             text(470, 100, "Choose here", size=25, bold=True), text(470, 130, "(a drop-down list)", size=22)]
    for r, row in enumerate((("Input", "Rainy", "Cloudy", "Sunny"), ("Customers", "80", "200", "320"), ("Spends ($)", "5", "5", "6"))):
        parts += rows_(32, 172 + r * 52, [row], (180, 132, 132, 132), 52, size=24, tint=None)
    parts += [f'<rect x="{32 + 180 + 264}" y="172" width="132" height="156" fill="none" stroke="#b45309" stroke-width="6"/>', arrow("M542 334V372", width=7), box(32, 378, 576, 74, GREEN), text(320, 425, "Model: 320 customers, $6 each", size=28, bold=True)]
    write("scenario-picker.svg", svg("The word Sunny is chosen in a drop-down list. In the table under it, the Sunny column has a thick border. An arrow takes its numbers, 320 customers and 6 dollars each, into the model", parts))

    # 4. The three boxes of Goal Seek
    parts = [text(320, 42, "Goal Seek has three boxes", size=29, bold=True)]
    for k, (a, b, q, c) in enumerate((("Set cell", "B9", "Which result?", GREEN), ("To value", "150", "How much do I want?", BLUE), ("By changing cell", "B4", "Which input may change?", AMBER))):
        y = 72 + k * 98
        parts += [box(20, y, 600, 84, c), text(36, y + 38, a, size=27, bold=True, anchor="start"), text(36, y + 69, q, size=23, anchor="start"), box(440, y + 14, 160, 56, WHITE_BOX, rx=4), text(520, y + 53, b, size=30, bold=True, mono=True)]
    parts += [box(20, 376, 600, 80, WHITE_BOX), text(320, 410, "Excel changes B4 again and again,", size=24, bold=True), text(320, 442, "until B9 shows 150", size=24, bold=True)]
    write("goal-seek-three-boxes.svg", svg("The three boxes of Goal Seek. Set cell, B9: which result? To value, 150: how much do I want? By changing cell, B4: which input may change? Excel changes B4 again and again, until B9 shows 150", parts))

    # 5. Break-even: soap at 8 dollars, 3 dollars each to make, 140 dollars for the table. 0 to 50 bars, 0 to 400 dollars
    X0, Y0, W, H = 92, 396, 500, 316
    px, py = (lambda n: X0 + W * n / 50), (lambda d: Y0 - H * d / 400)
    parts = [text(320, 40, "The break-even point", size=29, bold=True), f'<path d="M{X0} {Y0 - H}V{Y0}H{X0 + W}" fill="none" stroke="{INK}" stroke-width="3"/>']
    parts += [text(X0 - 10, py(d) + 7, str(d), size=21, anchor="end") for d in (0, 100, 200, 300, 400)] + [text(px(n), Y0 + 26, str(n), size=21) for n in (0, 10, 20, 30, 40, 50)]
    parts += [f'<path d="M{px(0)} {py(140)}L{px(28):.0f} {py(224):.0f}V{py(224):.0f}L{px(0)} {py(0)}Z" fill="#fee2e2"/>', f'<path d="M{px(28):.0f} {py(224):.0f}L{px(50)} {py(400)}V{py(290):.0f}Z" fill="#dcfce7"/>',
              f'<path d="M{px(0)} {py(140):.0f}L{px(50)} {py(290):.0f}" stroke="#b91c1c" stroke-width="6" fill="none"/>', f'<path d="M{px(0)} {py(0)}L{px(50)} {py(400)}" stroke="#15803d" stroke-width="6" fill="none"/>',
              f'<path d="M{px(28):.0f} {py(224):.0f}V{Y0}" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>', f'<circle cx="{px(28):.0f}" cy="{py(224):.0f}" r="11" fill="#fbbf24" stroke="{INK}" stroke-width="3"/>',
              text(px(3), py(196), "Loss", size=26, bold=True, fill="#991b1b", anchor="start"), text(px(46.6), py(303), "Profit", size=21, bold=True, fill="#14532d"), text(px(37), py(356), "Income", size=24, bold=True, fill="#15803d", anchor="end"), text(px(49), py(238), "Costs", size=24, bold=True, fill="#b91c1c", anchor="end"),
              text(px(29.5), py(60), "28 bars: profit 0", size=24, bold=True, anchor="start"), text(X0 + W / 2, 456, "Bars sold", size=23, bold=True), text(X0 - 10, 62, "$", size=24, bold=True, anchor="end")]
    write("break-even-lines.svg", svg("Two lines on a chart of soap bars and dollars. The costs start at 140 dollars and rise slowly. The income starts at 0 and rises faster. They cross at 28 bars, the break-even point. Before it there is a loss, and after it there is a profit", parts))

    # 6. The steps of a test
    parts = [text(320, 42, "How to test a model", size=29, bold=True)]
    for x, y, n, a, b, c in ((20, 70, "1", "Choose the data", "10 parcels", BLUE), (332, 70, "2", "Expected result", "10 \u00d7 $4 = $40", AMBER), (332, 234, "3", "Actual result", "The model: $40", GREEN), (20, 234, "4", "Compare them", "The same: pass", WHITE_BOX)):
        parts += [box(x, y, 288, 126, c), f'<circle cx="{x + 32}" cy="{y + 32}" r="20" fill="{INK}"/>', text(x + 32, y + 40, n, size=24, bold=True, fill="#ffffff"), text(x + 62, y + 41, a, size=25, bold=True, anchor="start"), text(x + 144, y + 96, b, size=27)]
    parts += [arrow("M310 133H328", width=5), arrow("M476 198V228", width=5), arrow("M330 297H312", width=5), box(20, 384, 600, 72, RED), text(320, 414, "Different? Check your own answer first,", size=23, bold=True), text(320, 443, "then look for a logic error", size=23, bold=True)]
    write("test-a-model.svg", svg("The steps of a test. 1: choose the data, 10 parcels. 2: work out the expected result, 40 dollars. 3: run the model and read the actual result, 40 dollars. 4: compare them. They are the same, so the test passes. If they are different, look for a logic error", parts))


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1", "2", "3", "4", "4b", "5", "6", "7", "7b", "8", "9"]:
        globals()[f"section_{n}"]()
