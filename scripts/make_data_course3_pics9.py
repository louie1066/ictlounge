"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 9 "Save Time with
Automation", into images/data-course-3/. Run: python3 scripts/make_data_course3_pics9.py
Same look and helpers as Sections 1 to 8 (scripts/make_data_course3_pics.py to pics8.py). Numbers are those of the files of
files/data-course-3/, or small made-up examples. ALT holds the alt text of each picture. Never edit the SVGs by hand."""
import math

from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, box, title, foot
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics7 import bold_box, dash, rect
from make_sql_diagrams import svg, panel, code_lines, NAME, STR, NUM, PUN
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-9-save-time-with-automation"

ALT = {
    "copy-or-function": "On the left, the same code is copied three times for July, August and October. The copy for August still says "
                        "2026-07, which is marked as the mistake. On the right, the three months go into one function, pick(t, m). "
                        "With a function you change the code in one place.",
    "pipeline": "A pipeline inside main(\"2026-08\"). First, read takes trips.csv and gives a table. Next, pick keeps the rows of one month. "
                "Then top finds the 3 busiest stations. Each one uses the result before it.",
    "path-parts": "The path months/2026-07.csv split into parts. months is the folder. 2026-07.csv is the name. 2026-07 is the stem.",
    "folder-to-table": "A folder called months holds four files: 2026-07.csv with 5,702 rows, 2026-08.csv with 5,808, 2026-09.csv with 5,335 "
                       "and 2026-10.csv with 4,458. concat joins them into one table with 21,303 rows. Count the rows before and after.",
    "two-headers": "One table has the column station with the value Park. Another has the column Station, with a capital S, with the value Beach. "
                   "concat gives two columns, station and Station. The rows are Park, NaN and NaN, Beach. There is no error, but there are two columns.",
    "quiet-error": "Two bars. The file says 3,802 trips, but there are really 3,644 trips. The top of the first bar is 158 repeated rows. "
                   "There is no error message, but the number is wrong.",
    "try-except": "A file goes into check(d). If the file is fine, it goes to the list called parts and is used. If there is a ValueError, "
                  "it goes to the list called skipped and its name is kept. One bad file does not stop the others.",
    "fair-comparison": "Bars for September and October. Trips in the month are 5,335 and 4,458, a change of -16%. Trips a day are 178 and 144, "
                       "a change of -19%. September has 30 days and October has 31, so compare months per day.",
    "report-page": "A file called report.txt says: Report for 2026-10, Trips: 4,458, Per day: 144, Change: -19%, Busiest: Harbour. "
                   "Arrows show that the values come from the table t. Never type a number yourself.",
    "save-outside": "The folder months holds the data and goes into main(), which writes all.csv outside the folder. That is right. "
                    "Saving all.csv back into months is crossed out, because the trips would be counted twice: 42,606.",
    "test-table": "A tiny table with the column minutes holds 10, an empty cell and 20. The right mean is 15, from (10 + 20) / 2. "
                  "The AI's code gives 10, from (10 + 0 + 20) / 3. You know the answer before you start.",
    "weekend-days": "Seven days from Mon to Sun have the dayofweek numbers 0 to 6. The test > 5 picks only Sun, which is wrong. "
                    "The test >= 5 picks Sat and Sun, which is right. Test it on a few days that you know.",
    COVER: "A folder with several files. An arrow goes through a gear to a finished report with a tick, and a small clock is next to it. Automate.",
}


def tick(x, y, s=1.0, col=GREEN):
    return f'<path d="M{x - 10 * s} {y}l{7 * s} {8 * s}l{13 * s} {-16 * s}" fill="none" stroke="{col[1]}" stroke-width="5"/>'


def cross(x, y, r=9, col=RED):
    return f'<path d="M{x - r} {y - r}l{2 * r} {2 * r}m0 {-2 * r}l{-2 * r} {2 * r}" fill="none" stroke="{col[1]}" stroke-width="5"/>'


def folder(x, y, w, h, head):
    """A folder shape with its name on the tab"""
    return [f'<path d="M{x} {y + 34}V{y + 10}q0 -10 10 -10H{x + 112}l18 22H{x + w - 10}q10 0 10 10V{y + h - 10}q0 10 -10 10H{x + 10}q-10 0 -10 -10Z" '
            f'fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>', label(x + 14, y + 27, head, size=20, anchor="start", mono=True)]


def copy_or_function():
    p = title("Copy the code, or write a function?")
    for y, head, month, wrong in ((64, "July", "07", False), (178, "August: still says July", "07", True), (292, "October", "10", False)):
        p.append(label(40 if wrong else 16, y + 16, head, size=18, anchor="start", fill=RED[1] if wrong else LINE))
        if wrong:
            p += [cross(24, y + 10, 7), f'<rect x="10" y="{y + 22}" width="338" height="70" rx="13" fill="none" stroke="{RED[1]}" stroke-width="4"/>']
        value = [('"2026-', STR), (month, NUM if wrong else STR), ('"', STR)]
        p += [panel(16, y + 28, 326, 58),
              *code_lines(26, y + 52, [[("a = t[t[\"month\"] == ", NAME)] + value + [("]", PUN)], [("print(len(a))", NAME)]], size=17, lh=24)]
        if wrong:
            p.append(f'<path d="M{26 + 20 * 10.2:.0f} {y + 58}h{9 * 10.2:.0f}" stroke="{NUM}" stroke-width="3"/>')
    p.append(label(495, 84, "one function", size=21))
    for k, m in enumerate(("07", "08", "10")):
        y = 130 + k * 80
        p += cell(366, y, 96, 44, WHITE, f"2026-{m}", size=17)
        p.append(arrow(f"M466 {y + 22}L494 {210 + (k - 1) * 30 + 22}"))
    p += bold_box(502, 164, 124, 136, GREEN, ("pick(t, m)", True), size=18)
    p += foot("Change it in one place", y=412, col=GREEN)
    return p


def pipeline():
    p = title("A pipeline")
    p += [box(12, 66, 616, 320, GREY), label(320, 108, 'main("2026-08")', size=23, mono=True)]
    for x, col, name, into, out in ((26, BLUE, "read", ("in:", "trips.csv"), ("out:", "a table")),
                                    (238, AMBER, "pick", ("the rows", "of one"), ("month", "")),
                                    (450, GREEN, "top", ("the 3", "busiest"), ("stations", ""))):
        p += [box(x, 134, 164, 228, col), label(x + 82, 176, name, size=27, mono=True)]
        if name == "read":
            for k, s in enumerate(into + out):
                p.append(label(x + 82, 222 + k * 30 + (14 if k > 1 else 0), s, size=20, bold=k % 2 == 1))
        else:
            for k, s in enumerate((into + out)[:3]):
                p.append(label(x + 82, 236 + k * 32, s, size=21, bold=False))
    p += [arrow("M194 248H230"), arrow("M406 248H442")]
    p += foot("Each one uses the result before it", y=412, col=GREEN)
    return p


def path_parts():
    p = title("The parts of a path")
    size, step, x0, base = 46, 28, 68, 218
    at = lambda i: x0 + i * step
    p += [rect(at(0) - 2, 174, 6 * step + 4, 58, BLUE[0], BLUE[1], 3), rect(at(7) - 2, 174, 7 * step + 4, 58, GREEN[0], GREEN[1], 3),
          rect(at(14) + 2, 174, 4 * step, 58, GREY[0], GREY[1], 3)]
    for i, ch in enumerate("months/2026-07.csv"):
        p.append(label(at(i) + step / 2, base, ch, size=size, mono=True))
    for a, b, y, drop, col in ((0, 6, 150, 14, BLUE), (7, 18, 150, 14, LINE), (7, 14, 256, -14, GREEN)):
        c = col if isinstance(col, str) else col[1]
        p.append(f'<path d="M{at(a) + 2} {y + drop}V{y}H{at(b) - 2}V{y + drop}" fill="none" stroke="{c}" stroke-width="4"/>')
    p += [label(at(3), 134, "folder", size=24, fill=BLUE[1]), label(at(12.5), 134, "name", size=24),
          label(at(10.5), 290, "stem", size=24, fill=GREEN[1])]
    for k, (col, head, val) in enumerate(((BLUE, "folder", "months"), (GREY, "name", "2026-07.csv"), (GREEN, "stem", "2026-07"))):
        y = 316 + k * 52
        p += [box(112, y, 416, 44, col, rx=8), label(216, y + 29, head, size=22), label(300, y + 29, val, size=22, anchor="start", mono=True)]
    return p


def folder_to_table():
    p = title("Four files, one table")
    p += folder(16, 62, 338, 330, "months/")
    for k, (name, n) in enumerate((("2026-07.csv", "5,702"), ("2026-08.csv", "5,808"), ("2026-09.csv", "5,335"), ("2026-10.csv", "4,458"))):
        y = 112 + k * 68
        p += [box(30, y, 310, 54, WHITE, rx=8, sw=2), label(42, y + 33, name, size=18, anchor="start", mono=True),
              label(328, y + 33, f"{n} rows", size=18, anchor="end", bold=False)]
    p += [label(404, 214, "concat", size=20, mono=True), arrow("M362 236H444")]
    p += [box(456, 110, 168, 256, BLUE, rx=10), label(540, 142, "one table", size=21)]
    for r in range(5):
        for c in range(3):
            p.append(rect(474 + c * 44, 160 + r * 28, 44, 28, "#ffffff", BLUE[1], 2))
    p += [label(540, 332, "21,303", size=27), label(540, 356, "rows", size=20)]
    p += foot("Count the rows before and after", y=412, col=GREEN)
    return p


def two_headers():
    p = title("station or Station?")
    for x, col, head, val in ((70, BLUE, "station", "Park"), (390, AMBER, "Station", "Beach")):
        p += cell(x, 66, 180, 46, col, head, size=22) + cell(x, 112, 180, 46, WHITE, val, size=22, mono=False, bold=False)
    p += [arrow("M160 166L248 226"), arrow("M480 166L392 226"), label(320, 188, "concat", size=21, mono=True)]
    p += cell(140, 236, 180, 46, BLUE, "station", size=22) + cell(320, 236, 180, 46, AMBER, "Station", size=22)
    for y, a, b in ((282, "Park", "NaN"), (328, "NaN", "Beach")):
        for x, v in ((140, a), (320, b)):
            gap = v == "NaN"
            p += cell(x, y, 180, 46, RED if gap else WHITE, v, size=22, mono=gap, bold=gap)
    p += foot("No error, but two columns", y=412)
    return p


def quiet_error():
    p = title("A quiet error")
    base, k = 350, 240 / 3802
    top, real = base - 3802 * k, base - 3644 * k
    p += [rect(110, real, 130, base - real, BLUE[0], BLUE[1], 3), rect(110, top, 130, real - top, RED[1], RED[1], 2),
          rect(390, real, 130, base - real, GREEN[0], GREEN[1], 3)]
    p += [label(175, top - 14, "3,802 trips", size=24), label(455, real - 14, "3,644 trips", size=24)]
    p += [rule(f"M244 {(top + real) / 2:.1f}H300V174"), label(262, 204, "158 repeated", size=20, anchor="start", fill=RED[1]),
          label(262, 230, "rows", size=20, anchor="start", fill=RED[1])]
    p += [rule(f"M60 {base}H580"), label(175, base + 34, "the file says", size=22), label(455, base + 34, "really", size=22)]
    p += foot("No error message, but wrong", y=412)
    return p


def try_except():
    p = title("try and except")
    p += [f'<path d="M24 176h62l26 26v98H24Z" fill="{WHITE[0]}" stroke="{LINE}" stroke-width="3"/>',
          f'<path d="M86 176v26h26" fill="none" stroke="{LINE}" stroke-width="3"/>']
    p += [rule(f"M38 {y}H96") for y in (224, 244, 264)]
    p += [label(68, 332, "a file", size=21), arrow("M118 238H158")]
    p += bold_box(168, 198, 150, 80, BLUE, ("check(d)", True), size=22)
    p += [arrow("M322 216L430 132"), arrow("M322 260L430 338")]
    p += [label(344, 148, "fine", size=21, fill=GREEN[1]), label(356, 320, "ValueError", size=21, anchor="end", fill=AMBER[1])]
    p += bold_box(440, 70, 186, 112, GREEN, ("parts", True), ("used", False), size=23, step=34)
    p += bold_box(440, 278, 186, 112, AMBER, ("skipped", True), ("the name", False), ("is kept", False), size=22, step=30)
    p += [tick(466, 92), cross(462, 298, 7, AMBER)]
    p += foot("One bad file does not stop the others", y=412, col=GREEN)
    return p


def fair_comparison():
    p = title("A fair comparison")
    base = 306
    for x, col, head, vals, scale, change in ((16, GREY, "trips in the month", ((5335, "5,335"), (4458, "4,458")), 160 / 5335, "-16%"),
                                              (328, BLUE, "trips a day", ((178, "178"), (144, "144")), 160 / 178, "-19%")):
        p += [box(x, 56, 296, 316, col), label(x + 148, 88, head, size=22)]
        for k, ((v, shown), month) in enumerate(zip(vals, ("Sep", "Oct"))):
            bx, h = x + 52 + k * 112, v * scale
            p += [rect(bx, base - h, 80, h, WHITE[0], col[1], 3), label(bx + 40, base - h - 10, shown, size=22),
                  label(bx + 40, base + 27, month, size=20)]
        p += [rule(f"M{x + 28} {base}H{x + 268}"), label(x + 148, 362, f"change: {change}", size=22)]
    p.append(label(320, 398, "September has 30 days, October has 31", size=19, bold=False))
    p += foot("Compare months per day", y=414, col=GREEN)
    return p


def report_page():
    p = title("The code writes the report")
    p += [box(16, 60, 300, 336, WHITE, rx=10), label(166, 92, "report.txt", size=21, mono=True), rule("M16 106H316")]
    ys = [146 + k * 54 for k in range(5)]
    for y, s in zip(ys, ("Report for 2026-10", "Trips: 4,458", "Per day: 144", "Change: -19%", "Busiest: Harbour")):
        p.append(label(32, y, s, size=18, anchor="start", mono=True, bold=False))
    p += [box(480, 170, 144, 220, BLUE, rx=10), label(552, 206, "table t", size=22)]
    for r in range(4):
        for c in range(3):
            p.append(rect(498 + c * 36, 228 + r * 30, 36, 30, "#ffffff", BLUE[1], 2))
    p.append(label(398, 132, "values from t", size=19))
    p += [arrow(f"M474 {y - 6}H326") for y in ys[1:]]
    p += foot("Never type a number yourself", y=412, col=GREEN)
    return p


def save_outside():
    p = title("Save reports outside the data folder")
    p += folder(16, 108, 240, 200, "months/")
    for k in range(4):
        p += [box(32, 150 + k * 38, 208, 32, WHITE, rx=6, sw=2), label(136, 172 + k * 38, f"2026-{k + 7:02d}.csv", size=18, mono=True, bold=False)]
    p += [arrow("M262 178H310")]
    p += bold_box(320, 146, 124, 64, BLUE, ("main()", True), size=22)
    p += [arrow("M448 178H492")]
    p += bold_box(502, 146, 122, 64, GREEN, ("all.csv", True), size=21)
    p += [tick(563, 240, 1.4), label(563, 276, "outside", size=20, fill=GREEN[1])]
    p.append('<defs><marker id="r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
             f'<path d="M0 0L10 5L0 10z" fill="{RED[1]}"/></marker></defs>')
    p.append(f'<path d="M382 214C382 292 340 292 266 292" fill="none" stroke="{RED[1]}" stroke-width="4" stroke-dasharray="10 5" marker-end="url(#r)"/>')
    p += [cross(360, 276, 14), label(320, 362, "counted twice: 42,606", size=23, fill=RED[1])]
    p += foot("Data in one place, reports in another", y=412, col=GREEN)
    return p


def test_table():
    p = title("A tiny test table")
    p += cell(36, 98, 160, 54, GREY, "minutes", size=22)
    for k, v in enumerate(("10", "(empty)", "20")):
        p += cell(36, 152 + k * 60, 160, 60, WHITE, v, size=24 if k != 1 else 21, mono=k != 1, bold=k != 1)
    for y, col, head, sums in ((70, GREEN, "right: 15", "(10 + 20) / 2"), (232, RED, "the AI's code: 10", "(10 + 0 + 20) / 3")):
        p += [box(232, y, 392, 146, col), label(428, y + 54, head, size=27), label(428, y + 108, sums, size=24, mono=True, bold=False)]
        p.append(tick(264, y + 32, 1.2) if col == GREEN else cross(264, y + 32, 11))
    p += foot("You know the answer before you start", y=412)
    return p


def weekend_days():
    p = title("Which days are the weekend?")
    xs = [19 + k * 87 for k in range(7)]
    for k, (x, day) in enumerate(zip(xs, ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"))):
        p += cell(x, 170, 80, 60, AMBER if k > 4 else WHITE, day, size=23, mono=False)
        p.append(label(x + 40, 262, k, size=24, mono=True))
    p.append(label(320, 296, "dayofweek", size=20, mono=True, bold=False))
    sun, sat, end = xs[6], xs[5], xs[6] + 80
    p.append(f'<path d="M{sun} 160V142H{end}V160" fill="none" stroke="{RED[1]}" stroke-width="5"/>')
    p += [label(end, 124, "> 5: only Sun", size=23, anchor="end", fill=RED[1]), cross(end - 184, 116, 9)]
    p.append(f'<path d="M{sat} 310V328H{end}V310" fill="none" stroke="{GREEN[1]}" stroke-width="5"/>')
    p += [label(end, 364, ">= 5: Sat and Sun", size=23, anchor="end", fill=GREEN[1]), tick(end - 228, 356)]
    p += foot("Test it on a few days that you know", y=412, col=GREEN)
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    # the folder with three files
    pic.raw(f'<path d="M20 92V70q0 -10 10 -10H78l16 20H148q10 0 10 10V236q0 10 -10 10H30q-10 0 -10 -10Z" fill="{sp.AMBER[0]}" '
            f'stroke="{sp.AMBER[1]}" stroke-width="3"/>')
    for k in range(3):
        y = 100 + k * 46
        pic.rect(36, y, 106, 36, sp.WHITE, 5, 2)
        pic.path(f"M48 {y + 12}H128M48 {y + 24}H108", sp.LINE, sw=3)
    # arrow, gear, arrow
    pic.line("M166 164H188")
    cx, cy, pts = 240, 164, []
    for k in range(8):
        for da, r in ((-14, 30), (-9, 43), (9, 43), (14, 30)):
            a = math.radians(k * 45 + da)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    pic.poly(pts, sp.BLUE)
    pic.circle(cx, cy, 12, sp.WHITE, 3)
    pic.line("M292 164H316")
    # the finished report
    pic.rect(328, 70, 132, 176, sp.WHITE, 8, 3)
    for k, w in enumerate((92, 70, 92, 60, 80)):
        pic.path(f"M346 {100 + k * 22}h{w}", sp.LINE, sw=4)
    pic.tick(428, 220, 20)
    # a small clock
    pic.circle(240, 58, 32, sp.WHITE, 4)
    pic.path("M240 40V58L254 66", sp.LINE, sw=4)
    bar(pic, "automate")
    return pic.svg()


DIAGRAMS = {"copy-or-function": copy_or_function, "pipeline": pipeline, "path-parts": path_parts, "folder-to-table": folder_to_table,
            "two-headers": two_headers, "quiet-error": quiet_error, "try-except": try_except, "fair-comparison": fair_comparison,
            "report-page": report_page, "save-outside": save_outside, "test-table": test_table, "weekend-days": weekend_days}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
