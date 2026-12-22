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


if __name__ == "__main__":
    section_1()
    section_2()
