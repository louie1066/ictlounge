"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 1 "Python for Data",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics.py
The look and helpers of Data Analysis Intermediate (scripts/data_course2_draw.py, data_course2_covers.py). ALT holds the alt
text of each picture. Never edit the SVGs by hand."""
from pathlib import Path

from data_course2_draw import LINE, BLUE, GREEN, AMBER, GREY, WHITE, text, box, title, foot, note, fits
from make_sql_diagrams import svg, grid, panel, code_lines, KW, NAME, STR, NUM, PUN
from data_course2_covers import bar
import section_pics_lib as sp

OUT = Path(__file__).resolve().parent.parent / "images" / "data-course-3"

ALT = {
    "script-or-by-hand": "Two ways to make a Monday report. By hand, you open, clean, count and write, then do it all again next Monday. "
                         "With one script, you run the file monday_report.py and get the reports for Week 1, Week 2 and Week 3 with the same steps in the same order every time.",
    "cells-share-memory": "Three cells are run from top to bottom. Cell 1, a = 30, puts a into what Python remembers. Cell 2, b = a * 2, uses a and puts in b, which is 60. "
                          "Cell 3, print(b), uses b.",
    "list-or-array": "Multiplying by 2 does different things. The list [0, 4, 12] * 2 gives [0, 4, 12, 0, 4, 12], so the list is repeated. "
                     "The array [0, 4, 12] * 2 gives [0, 8, 24], so every number is doubled.",
    "array-maths": "Two arrays are added position by position. Morning 2, 0, 5, 1 plus evening 3, 4, 0, 1 gives day 5, 4, 5, 2. "
                   "Lines join the boxes in the same position.",
    "mask": "The rain values are 0, 4, 12, 0 and 7. The question rain > 5 makes a mask: False, False, True, False, True. "
            "Only 12 and 7 are kept. True counts as 1, so the sum of the mask is 2.",
    "dataframe-parts": "A pandas table with index 0, 1, 2 and columns day (Mon, Tue, Wed) and rain (0, 4, 12). Labels show the index, the column names, "
                       "the highlighted rain column as one Series, df[\"rain\"], and the whole table as a DataFrame.",
    "csv-to-dataframe": "The text file rain.csv has the headings date, rain_mm and max_temp and three lines of values. A comma starts the next column and a new line starts the next row. "
                        "pd.read_csv turns it into a table with index 0, 1, 2: 2026-08-01, 7.2, 21; 2026-08-02, 4.3, 25; and 2026-08-03, 0.0, 20.",
    "section-1-python-for-data": "A code window with two cells sends data into a table with one highlighted column, next to a raindrop. Python, NumPy and pandas.",
}


def arrow(d, head=True):
    """Thinner than the SQL arrow, so that some line shows even on a short one"""
    m = ' marker-end="url(#a)"' if head else ""
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="3"{m}/>'


def rule(d):
    return arrow(d, head=False)


def cell(x, y, w, h, col, s, size=20, mono=True, bold=True):
    """A box with one value in the middle"""
    fits(str(s), size, w - 8, mono=mono, bold=bold)
    return [box(x, y, w, h, col, rx=8, sw=2), text(x + w / 2, y + h / 2 + size * 0.36, s, size=size, mono=mono, bold=bold)]


def label(x, y, s, size=19, **how):
    how.setdefault("bold", True)
    return text(x, y, s, size=size, **how)


def script_or_by_hand():
    p = title("By hand or with a script?")
    p += [box(16, 58, 296, 348, AMBER), label(164, 90, "By hand, every Monday", size=21, fill=AMBER[1])]
    for k, s in enumerate(("Open", "Clean", "Count", "Write")):
        y = 108 + k * 68
        p += cell(94, y, 180, 38, WHITE, s, mono=False)
        if k:
            p.append(arrow(f"M184 {y - 28}V{y - 8}"))
    p += [arrow("M92 331H50V127H84"), label(184, 385, "again next Monday", size=19)]
    p += [box(328, 58, 296, 348, BLUE), label(476, 90, "One script", size=21, fill=BLUE[1]),
          *cell(356, 108, 240, 48, WHITE, "monday_report.py", size=19),
          arrow("M476 160V232"), label(492, 202, "Run", size=21, anchor="start")]
    for k in range(3):
        x = 344 + k * 92
        p += [box(x, 244, 80, 116, WHITE, rx=8, sw=2), label(x + 40, 270, f"Week {k + 1}", size=18)]
        p += [rule(f"M{x + 14} {288 + j * 14}H{x + 66}") for j in range(3)]
        p.append(f'<path d="M{x + 28} 340l9 9l16 -18" fill="none" stroke="{GREEN[1]}" stroke-width="5"/>')
    p.append(label(476, 388, "3 finished reports"))
    p += foot("Same steps, same order, every time", y=420)
    return p


def cells_share_memory():
    p = title("Cells share one memory")
    codes = ([("a ", NAME), ("= ", PUN), ("30", NUM)], [("b ", NAME), ("= ", PUN), ("a ", NAME), ("* ", PUN), ("2", NUM)], [("print", KW), ("(b)", NAME)])
    for k, c in enumerate(codes):
        y = 64 + k * 124
        p += [box(56, y, 184, 92, BLUE, rx=10), label(148, y + 28, f"Cell {k + 1}", fill=BLUE[1]), panel(68, y + 40, 160, 40), *code_lines(86, y + 67, [c], size=21)]
    p += [box(412, 64, 212, 340, AMBER), label(518, 96, "What Python", size=21, fill=AMBER[1]), label(518, 122, "remembers", size=21, fill=AMBER[1]),
          *cell(448, 148, 140, 52, WHITE, "a = 30", size=22), *cell(448, 278, 140, 52, WHITE, "b = 60", size=22),
          arrow("M246 108L437 164"), label(352, 118, "puts a in"),
          arrow("M444 188L250 222"), label(352, 232, "uses a"),
          arrow("M246 236L437 298"), label(322, 292, "puts b in"),
          arrow("M444 320L250 354"), label(352, 366, "uses b"),
          arrow("M30 68V390")]
    p += foot("Run from top to bottom", y=420)
    return p


def list_or_array():
    p = title("What does * 2 do?")
    for y, col, kind, code, out, words in ((56, AMBER, "List", "[0, 4, 12] * 2", (0, 4, 12, 0, 4, 12), "the list is repeated"),
                                           (268, BLUE, "Array", "np.array([0, 4, 12]) * 2", (0, 8, 24), "every number is doubled")):
        p += [box(16, y, 608, 196, col), label(36, y + 34, kind, size=23, anchor="start", fill=col[1]),
              panel(180, y + 12, 300, 34), label(330, y + 36, code, size=18, mono=True, bold=False, fill="#ffffff")]
        for k, v in enumerate((0, 4, 12)):
            p += cell(30 + k * 52, y + 86, 52, 50, WHITE, v)
        p += [arrow(f"M194 {y + 111}H254"), label(222, y + 98, "* 2", mono=True)]
        x0 = 266 + (6 - len(out)) * 28
        for k, v in enumerate(out):
            p += cell(x0 + k * 57, y + 86, 57, 50, WHITE, v)
        p.append(label(434, y + 172, words, size=21))
    return p


def array_maths():
    p = title("Adding two arrays")
    rows = (("morning", (2, 0, 5, 1), 80, BLUE), ("evening", (3, 4, 0, 1), 188, AMBER), ("day", (5, 4, 5, 2), 310, GREEN))
    for name, vals, y, col in rows:
        p.append(label(150, y + 36, name, size=22, anchor="end", mono=True))
        for k, v in enumerate(vals):
            p += cell(196 + k * 106, y, 84, 56, col, v, size=24)
    for k in range(4):
        x = 238 + k * 106
        p += [rule(f"M{x} 136V188"), rule(f"M{x} 244V310")]
    p += [label(44, 171, "+", size=36), label(44, 289, "=", size=36)]
    p += foot("Each place is added to the same place.", y=404)
    return p


def mask():
    p = title("A mask picks out values")
    xs = [104 + k * 72 for k in range(5)]
    for name, y in (("rain", 96), ("mask", 260), ("kept", 372)):
        p.append(label(88, y, name, size=21, anchor="end", mono=True))
    for x, v in zip(xs, (0, 4, 12, 0, 7)):
        p += cell(x, 64, 64, 50, BLUE, v, size=22)
    p += [arrow("M280 118V142"), panel(196, 150, 168, 42), *code_lines(230, 178, [[("rain ", NAME), ("> ", PUN), ("5", NUM)]], size=21),
          arrow("M280 196V220")]
    for x, v in zip(xs, (False, False, True, False, True)):
        p += cell(x, 228, 64, 50, GREEN if v else GREY, str(v), size=18)
    for k, v in ((2, 12), (4, 7)):
        p += [arrow(f"M{xs[k] + 32} 282V330"), *cell(xs[k], 340, 64, 50, BLUE, v, size=22)]
    p += note(470, 178, 154, 150, AMBER, "Counting", "True counts", "as 1, so the", "sum is 2")
    p += foot("Only the True places are kept.", y=412)
    return p


def dataframe_parts():
    p = title("The parts of a table")
    hl = {(r, 2): AMBER for r in (-1, 0, 1, 2)} | {(r, 0): GREY for r in (0, 1, 2)}
    p += grid(150, 142, ["", "day", "rain"], [[0, "Mon", 0], [1, "Tue", 4], [2, "Wed", 12]], [64, 110, 110], size=21, rh=50, hl=hl)
    p += [label(324, 84, "Column names", size=21), rule("M300 96L269 142"), rule("M350 96L379 142"),
          label(66, 254, "Index", size=21), rule("M98 247L150 217"), rule("M98 247H150"), rule("M98 247L150 317"),
          label(536, 228, "One Series:", size=21, fill=AMBER[1]), label(536, 258, 'df["rain"]', size=20, mono=True, fill=AMBER[1]), rule("M434 242H468"),
          rule("M150 354V368H434V354"), rule("M292 368V386")]
    p += foot("DataFrame: the whole table", y=390, col=BLUE, size=22)
    return p


def csv_to_dataframe():
    p = title("From a CSV file to a table")
    p += [label(154, 76, "rain.csv", mono=True), panel(16, 88, 276, 130),
          *code_lines(34, 118, [[(s, NAME)] for s in ("date,rain_mm,max_temp", "2026-08-01,7.2,21", "2026-08-02,4.3,25", "2026-08-03,0.0,20")], size=19, lh=29)]
    p += note(310, 88, 314, 60, AMBER, "a comma", "starts the next column")
    p += note(310, 158, 314, 60, BLUE, "a new line", "starts the next row")
    p += [arrow("M154 224V276"), label(174, 256, "pd.read_csv", size=21, anchor="start", mono=True)]
    p += grid(135, 288, ["", "date", "rain_mm", "max_temp"], [[0, "2026-08-01", "7.2", 21], [1, "2026-08-02", "4.3", 25], [2, "2026-08-03", "0.0", 20]],
              [44, 126, 96, 104], size=18, rh=42, hl={(r, 0): GREY for r in (0, 1, 2)})
    return p


def cover():
    pic = sp.Pic(ALT["section-1-python-for-data"])
    top = pic.window(14, 24, 238, 234)
    for k, lines in enumerate((("import pandas", "as pd"), ("df[\"rain\"]", ".sum()"))):
        pic.code(28, top + 14 + k * 98, 210, list(lines), size=19)
    pic.line("M258 188H286")
    for r in range(5):
        for c in range(3):
            pic.rect(298 + c * 54, 122 + r * 27, 54, 27, sp.AMBER if c == 1 else sp.GREY if r == 0 else sp.WHITE, 0, 2)
    pic.path("M379 22C379 22 346 64 346 80a33 33 0 0 0 66 0C412 64 379 22 379 22Z", stroke=sp.BLUE[1], fill=sp.BLUE[0], sw=4)
    pic.path("M361 80a18 18 0 0 0 16 18", stroke=sp.BLUE[1], sw=4)
    bar(pic, "Python, NumPy, pandas")
    return pic.svg()


DIAGRAMS = {"script-or-by-hand": script_or_by_hand, "cells-share-memory": cells_share_memory, "list-or-array": list_or_array,
            "array-maths": array_maths, "mask": mask, "dataframe-parts": dataframe_parts, "csv-to-dataframe": csv_to_dataframe}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / "section-1-python-for-data.svg").write_text(cover(), encoding="utf-8")
    print("wrote section-1-python-for-data")
