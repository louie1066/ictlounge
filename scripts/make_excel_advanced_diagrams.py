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


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1", "2", "3"]:
        globals()[f"section_{n}"]()
