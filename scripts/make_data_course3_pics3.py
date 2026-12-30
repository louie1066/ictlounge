"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 3 "Clean with pandas",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics3.py
Same look and helpers as Sections 1 and 2 (scripts/make_data_course3_pics.py, make_data_course3_pics2.py). Values are those of
the workshop files jobs_oct.csv and jobs_nov.csv, or small made-up examples. ALT holds the alt text of each picture.
Never edit the SVGs by hand."""
from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, text, box, title, foot
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics2 import code
from make_sql_diagrams import INK, HEAD, svg, grid, code_lines, NAME, STR, NUM, PUN
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-3-clean-with-pandas"

ALT = {
    "gaps-three-tools": "Three tools for a gap. A table with index 0, 1, 2 has the columns job (101, 102, 103) and cost (12, NaN, 20). "
                        "isna() finds the gap: False for index 0, True for index 1 and False for index 2. "
                        "dropna() leaves the row out: job 101 with cost 12 keeps index 0, and job 103 with cost 20 keeps index 2. "
                        "fillna(\"not given\") fills the gap. It is shown on a text column, problem: index 0 chain, index 1 not given, index 2 brakes.",
    "empty-is-not-zero": "The costs are 10, 20 and one missing. Leave the gap out, which is right: the mean is (10 + 20) / 2 = 15. "
                         "Fill the gap with 0, which is wrong: the mean is (10 + 20 + 0) / 3 = 10. \"We do not know\" is not zero.",
    "strip-and-lower": "Three texts are cleaned in two steps. A marked box shows a space. As typed: \" Flat tyre\" with a space in front, "
                       "\"FLAT TYRE\", and \"flat tyre \" with a space at the end. Step 1, .str.strip(), gives Flat tyre, FLAT TYRE and flat tyre. "
                       "Step 2, .str.lower(), gives flat tyre three times. 3 spellings become 1.",
    "text-or-number-sum": "The plus sign does two different things. Adding text joins: \"12\" + \"5\" gives \"125\". "
                          "Adding numbers adds: 12 + 5 gives 17.",
    "pound-sign-first": "The values £12.50 and ? are changed to numbers in two ways. Wrong order: pd.to_numeric with errors=\"coerce\" at once "
                        "gives NaN and NaN, so the 12.50 is lost. Right order: first str.replace(\"£\", \"\") gives \"12.50\" and \"?\", "
                        "then pd.to_numeric with errors=\"coerce\" gives 12.5 and NaN.",
    "day-or-month-first": "The text 03/10/2026 is read in two ways. With format=\"%d/%m/%Y\" the day comes first: a calendar page shows 3 October 2026. "
                          "Without a format, pandas guesses that the month comes first: a calendar page shows 10 March 2026, which is wrong here.",
    "date-parts": "d holds one real date, 2026-10-03. Three arrows take out parts of it. d.dt.year gives 2026, d.dt.month gives 10 "
                  "and d.dt.day_name() gives Saturday.",
    "hidden-duplicate": "Two rows of job 110, both costing £17.00. Before cleaning, the problem is Chain in one row and chain with a space at the end "
                        "in the other. The texts are different, so duplicated() says False, False. After .str.strip() and .str.lower(), "
                        "both are chain, and duplicated() says False, True.",
    "same-or-not": "A table with the columns job, bike_id and problem has two rows: 103, 140, flat tyre and 116, 140, flat tyre. "
                   "drop_duplicates() compares every column, so 2 rows stay. This is right, because the job numbers are different. "
                   "With the subset [\"bike_id\", \"problem\"], only 1 row stays, job 103. Job 116 is crossed out: a real job is lost.",
    "cleaning-function": "One function cleans two files. jobs_oct.csv, with 20 messy rows, and jobs_nov.csv, with 12 messy rows, go into the box "
                         "def clean(df). Its steps are: copy, tidy text, numbers, dates, no duplicates, return. "
                         "Out come 17 clean rows for October and 10 clean rows for November.",
    COVER: "A messy table with crooked marks, an empty cell and a repeated row goes past a brush and becomes a tidy table with even rows and a tick. "
           ".str, to_datetime and clean().",
}


def marked(cx, y, s, size=19):
    """Text in code letters, centred on cx, with every space drawn as a small marked box"""
    w = size * 0.6
    x = cx - len(s) * w / 2
    out = [f'<rect x="{x + k * w + 0.5:.1f}" y="{y - size * 0.8:.1f}" width="{w - 1:.1f}" height="{size}" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="2"/>'
           f'<circle cx="{x + (k + 0.5) * w:.1f}" cy="{y - size * 0.3:.1f}" r="2.5" fill="{AMBER[1]}"/>'
           for k, ch in enumerate(s) if ch == " "]
    return out + code_lines(round(x, 1), y, [[(s, INK)]], size=size)


def cross(x, y, r=9):
    return f'<path d="M{x - r} {y - r}L{x + r} {y + r}M{x - r} {y + r}L{x + r} {y - r}" fill="none" stroke="{RED[1]}" stroke-width="5"/>'


def tick(x, y):
    return f'<path d="M{x - 11} {y}l8 8l15 -17" fill="none" stroke="{GREEN[1]}" stroke-width="5"/>'


def gaps_three_tools():
    p = title("Three tools for a gap")
    p += grid(220, 54, ["", "job", "cost"], [[0, 101, 12], [1, 102, "NaN"], [2, 103, 20]], [44, 76, 80], size=19, rh=30, hl={(1, 2): AMBER})
    p += [label(190, 120, "df", size=22, mono=True, anchor="end"), label(522, 136, "one gap", size=20, fill=AMBER[1]), arrow("M472 129H424")]
    p += [rule("M320 174V192"), rule("M114 192H526"), arrow("M114 192V228"), arrow("M320 192V228"), arrow("M526 192V228")]
    for x, col, cmd, words in ((16, BLUE, "isna()", "finds the gap"), (222, AMBER, "dropna()", "leaves the row out"), (428, GREEN, 'fillna("not given")', "fills the gap")):
        p += [box(x, 232, 196, 232, col), *code(x + 6, 242, 184, [(cmd, NAME)], size=16 if len(cmd) > 12 else 20),
              label(x + 98, 450, words, size=18)]
    for k, v in enumerate(("False", "True", "False")):
        y = 320 + k * 36
        p += [label(72, y + 22, k, size=18, mono=True), *cell(94, y, 90, 32, AMBER if v == "True" else WHITE, v, size=19)]
    p += grid(232, 308, ["", "job", "cost"], [[0, 101, 12], [2, 103, 20]], [40, 66, 70], size=18, rh=34)
    p += grid(438, 290, ["", "problem"], [[0, "chain"], [1, "not given"], [2, "brakes"]], [36, 140], size=18, rh=34, hl={(1, 1): GREEN})
    return p


def empty_is_not_zero():
    p = title("An empty cell is not zero")
    p.append(label(320, 76, "Three costs: 10, 20 and one missing", size=21, bold=False))
    for x, col, head, third, calc, n, good in ((16, GREEN, "Leave the gap out", "NaN", "(10 + 20) / 2", 15, True),
                                              (328, RED, "Fill the gap with 0", "0", "(10 + 20 + 0) / 3", 10, False)):
        p += [box(x, 94, 296, 306, col), label(x + 148, 128, head, size=22, fill=col[1])]
        for k, v in enumerate((10, 20, third)):
            p += cell(x + 34 + k * 80, 148, 68, 52, WHITE if k < 2 else GREY if good else RED, v, size=22)
        p += [label(x + 148, 232, "mean", size=19, bold=False), *code(x + 28, 244, 240, [(calc, NAME)], size=20, h=44),
              arrow(f"M{x + 148} 290V318"), label(x + 148, 350, f"= {n}", size=30)]
        p += [tick(x + 108, 378), label(x + 130, 385, "right", size=20, anchor="start")] if good else [cross(x + 108, 378), label(x + 130, 385, "wrong", size=20, anchor="start")]
    p += foot('"We do not know" is not zero.', y=414)
    return p


def strip_and_lower():
    p = title("Tidy the text in two steps")
    xs = (16, 236, 456)
    for x, head, under, col in zip(xs, ("as typed", ".str.strip()", ".str.lower()"), ("", "step 1", "step 2"), (GREY, AMBER, GREEN)):
        p.append(label(x + 84, 88, head, size=20, mono=bool(under)))
        if under:
            p.append(label(x + 84, 66, under, size=18, bold=False))
        for k in range(3):
            p.append(box(x, 104 + k * 70, 168, 54, col, rx=8, sw=2))
    for k, row in enumerate(((" Flat tyre", "Flat tyre", "flat tyre"), ("FLAT TYRE", "FLAT TYRE", "flat tyre"), ("flat tyre ", "flat tyre", "flat tyre"))):
        y = 104 + k * 70
        for x, s in zip(xs, row):
            p += marked(x + 84, y + 34, s)
        p += [arrow(f"M188 {y + 27}H232"), arrow(f"M408 {y + 27}H452")]
    p += marked(248, 340, " ", size=22)
    p.append(label(266, 339, "= a space", size=20, anchor="start", bold=False))
    p += foot("3 spellings become 1.", y=380, col=GREEN, size=23)
    return p


def text_or_number_sum():
    p = title("Join or add?")
    for y, col, head, a, b, out, colour in ((60, AMBER, "Adding text joins", '"12"', '"5"', '"125"', STR),
                                            (268, BLUE, "Adding numbers adds", "12", "5", "17", NUM)):
        p += [box(16, y, 608, 188, col), label(320, y + 40, head, size=24, fill=col[1]),
              *code(56, y + 66, 270, [(a, colour), (" + ", PUN), (b, colour)], size=30, h=62),
              arrow(f"M340 {y + 97}H428"), *cell(440, y + 66, 144, 62, WHITE, out, size=30),
              label(320, y + 166, "text in quotes: put end to end" if colour == STR else "numbers: worked out as a sum", size=20, bold=False)]
    return p


def pound_sign_first():
    p = title("Take out the £ first")

    def pair(x, y, a, b, cols=(WHITE, WHITE)):
        return cell(x + 34, y, 108, 34, cols[0], a, size=19) + cell(x + 154, y, 108, 34, cols[1], b, size=19)

    def numeric(x):
        return [
            f'<rect x="{x + 46}" y="294" width="204" height="52" rx="10" fill="#0b1220"/>',
            *code_lines(x + 66, 315, [[("pd.to_numeric(c,", NAME)], [('errors="coerce")', STR)]], size=17, lh=22)]

    for x, col, head in ((16, RED, "Wrong order"), (328, GREEN, "Right order")):
        p += [box(x, 52, 296, 414, col), label(x + 148, 80, head, size=21, fill=col[1]), *pair(x, 92, "£12.50", "?")]
    p += [cross(52, 74), tick(366, 74)]
    p += [arrow("M164 128V290"), *numeric(16), arrow("M164 348V376"), *pair(16, 380, "NaN", "NaN", (RED, AMBER)),
          label(164, 446, "12.50 is lost", size=20, fill=RED[1])]
    p += [arrow("M476 128V156"), *code(336, 160, 280, [("c.str.replace(", NAME), ('"£"', STR), (", ", PUN), ('""', STR), (")", NAME)], size=17, h=32),
          arrow("M476 194V222"), *pair(328, 226, "12.50", "?"), arrow("M476 262V290"), *numeric(328), arrow("M476 348V376"),
          *pair(328, 380, "12.5", "NaN", (GREEN, AMBER)), label(476, 446, "12.50 is saved", size=20, fill=GREEN[1])]
    return p


def calendar(x, y, month, day, col):
    """A page torn from a calendar: rings, a coloured band with the month, a big day number"""
    out = [box(x, y, 180, 156, WHITE, rx=10), f'<path d="M{x + 1.5} {y + 44}V{y + 11}a9.5 9.5 0 0 1 9.5 -9.5H{x + 169}a9.5 9.5 0 0 1 9.5 9.5V{y + 44}Z" fill="{col[0]}"/>',
           rule(f"M{x} {y + 44}H{x + 180}")]
    out += [f'<path d="M{x + dx} {y - 8}V{y + 8}" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>' for dx in (30, 150)]
    return out + [label(x + 90, y + 31, month, size=20), label(x + 90, y + 122, day, size=64)]


def day_or_month_first():
    p = title("Day first, or month first?")
    p += cell(220, 56, 200, 54, AMBER, "03/10/2026", size=26)
    p += [arrow("M250 112L190 150"), arrow("M390 112L450 150")]
    p += [box(16, 154, 296, 310, GREEN), box(328, 154, 296, 310, RED)]
    p += code(28, 166, 272, [("format=", NAME), ('"%d/%m/%Y"', STR)], size=20, h=44)
    p += [label(164, 240, "day first", size=22), *calendar(74, 264, "October 2026", 3, GREEN), tick(92, 444), label(116, 451, "3 October 2026", size=20, anchor="start")]
    p += [label(476, 190, "no format:", size=20), label(476, 215, "pandas guesses", size=20, bold=False), label(476, 240, "month first", size=22),
          *calendar(386, 264, "March 2026", 10, RED), cross(358, 444, 8), label(376, 451, "wrong: 10 March 2026", size=19, anchor="start")]
    return p


def date_parts():
    p = title("The parts of a date")
    p.append(label(320, 82, "d holds a real date", size=20, bold=False))
    p += cell(200, 96, 240, 62, AMBER, "2026-10-03", size=30)
    p += [arrow("M232 160L124 248"), arrow("M320 160V248"), arrow("M408 160L516 248")]
    for x, col, cmd, v, words in ((16, BLUE, "d.dt.year", 2026, "the year"), (222, GREEN, "d.dt.month", 10, "the month"),
                                  (428, AMBER, "d.dt.day_name()", "Saturday", "the weekday")):
        p += [box(x, 254, 196, 180, col), *code(x + 8, 266, 180, [(cmd, NAME)], size=17, h=42),
              *cell(x + 24, 328, 148, 52, WHITE, v, size=24), label(x + 98, 414, words, size=20, bold=False)]
    return p


def hidden_duplicate():
    p = title("A repeat that hides")
    widths, x0 = (70, 160, 100, 170), 70

    def table(y, problems, says, hot):
        out = []
        x = x0
        for w, s in zip(widths, ("job", "problem", "cost", "duplicated()")):
            out += [f'<rect x="{x}" y="{y}" width="{w}" height="34" fill="{HEAD}" stroke="{LINE}" stroke-width="2"/>', label(x + w / 2, y + 23, s, size=18, mono=True)]
            x += w
        for r, (s, v) in enumerate(zip(problems, says)):
            yy, x = y + 34 + r * 38, x0
            for c, (w, val) in enumerate(zip(widths, (110, s, "£17.00", str(v)))):
                col = hot if c == 3 and v else WHITE
                out.append(f'<rect x="{x}" y="{yy}" width="{w}" height="38" fill="{col[0]}" stroke="{LINE}" stroke-width="2"/>')
                out += marked(x + w / 2, yy + 26, val) if c == 1 else [text(x + w / 2, yy + 26, val, size=19, mono=True)]
                x += w
        return out

    p.append(label(320, 72, "Before: the texts are different", size=20))
    p += table(84, ("Chain", "chain "), (False, False), AMBER)
    p += [arrow("M110 200V260"), *code(130, 213, 360, [(".str.strip()", NAME), (" then ", PUN), (".str.lower()", NAME)], size=18, h=36)]
    p.append(label(320, 284, "After: pandas can see the repeat", size=20))
    p += table(296, ("chain", "chain"), (False, True), GREEN)
    p += marked(250, 446, " ", size=22)
    p.append(label(268, 445, "= a space", size=20, anchor="start", bold=False))
    return p


def same_or_not():
    p = title("Same row, or a real new job?")
    widths = [52, 102, 116]
    head, a, b = ["job", "bike_id", "problem"], [103, 140, "flat tyre"], [116, 140, "flat tyre"]
    p += grid(185, 56, head, [a, b], widths, size=19, rh=34)
    p += [arrow("M230 160L190 196"), arrow("M410 160L450 196")]
    p += [box(16, 200, 296, 264, GREEN), box(328, 200, 296, 264, RED)]
    p += code(24, 212, 280, [("df.drop_duplicates()", NAME)], size=19, h=42)
    p.append(label(164, 280, "compares every column", size=19, bold=False))
    p += grid(29, 292, head, [a, b], widths, size=18, rh=32)
    p += [tick(70, 415), label(92, 422, "2 rows stay: right", size=21, anchor="start"), label(164, 450, "the job numbers differ", size=18, bold=False)]
    p += code(336, 212, 280, [("[", NAME), ('"bike_id"', STR), (", ", PUN), ('"problem"', STR), ("]", NAME)], size=19, h=42)
    p.append(label(476, 280, "subset: only two columns", size=19, bold=False))
    p += grid(341, 292, head, [a, b], widths, size=18, rh=32, hl={(1, c): RED for c in range(3)})
    p += [f'<path d="M345 372H607" stroke="{RED[1]}" stroke-width="2"/>',
          cross(378, 415), label(398, 422, "1 row stays", size=21, anchor="start"), label(476, 450, "a real job is lost", size=20, fill=RED[1])]
    return p


def cleaning_function():
    p = title("One function cleans both files")
    p += [box(224, 60, 192, 394, BLUE), *code(232, 72, 176, [("def clean(df)", NAME)], size=19, h=42)]
    for k, s in enumerate(("copy", "tidy text", "numbers", "dates", "no duplicates", "return")):
        y = 130 + k * 52
        p += cell(238, y, 164, 38, WHITE, s, size=19, mono=False, bold=False)
        if k:
            p.append(rule(f"M320 {y - 14}V{y}"))
    for y, name, messy, clean, month in ((128, "jobs_oct.csv", 20, 17, "October"), (304, "jobs_nov.csv", 12, 10, "November")):
        p += [box(12, y, 160, 110, AMBER), label(92, y + 34, name, size=17, mono=True), label(92, y + 66, f"{messy} rows", size=22), label(92, y + 94, "messy", size=20, bold=False),
              arrow(f"M174 {y + 55}H220"), arrow(f"M418 {y + 55}H464"),
              box(468, y, 160, 110, GREEN), label(548, y + 34, month, size=19, bold=False), label(548, y + 66, f"{clean} rows", size=22), label(548, y + 94, "clean", size=20, bold=False)]
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    # the messy table: cells that do not line up, crooked marks, a gap and a repeated pair of rows
    shift = (0, 9, -5, 7, 7, -4)
    for r, dx in enumerate(shift):
        for c in range(3):
            x, y = 22 + c * 46 + dx, 50 + r * 33
            gap, again = r == 2 and c == 1, r in (3, 4)
            pic.rect(x, y, 46, 33, sp.RED if gap else sp.AMBER if again else sp.WHITE, 0, 2, dash="5 4" if gap else None)
            if not gap:
                k = 0 if again else (r + c) % 3
                pic.path(("M{0} {1}l8 -7l8 9l9 -8", "M{0} {1}l25 -8", "M{0} {1}l7 5M{2} {1}l14 -6")[k].format(x + 10, y + 19, x + 24), stroke=sp.LINE, sw=3)
    # the brush
    pic.path("M262 56L232 140", stroke=sp.BLUE[1], sw=16)
    pic.poly([(202, 134), (262, 156), (254, 178), (194, 156)], sp.BLUE)
    for k in range(7):
        x, y = 197 + k * 9.3, 159 + k * 3.4
        pic.path(f"M{x:.1f} {y:.1f}l-10 28", stroke=sp.AMBER[1], sw=4)
    pic.line("M178 244H302")
    # the tidy table
    for r in range(6):
        for c in range(3):
            x, y = 316 + c * 50, 50 + r * 33
            pic.rect(x, y, 50, 33, sp.GREY if r == 0 else sp.GREEN, 0, 2)
            pic.path(f"M{x + 12} {y + 17}h26", stroke=sp.LINE, sw=4)
    pic.tick(448, 42, 18)
    bar(pic, ".str, to_datetime, clean()")
    return pic.svg()


DIAGRAMS = {"gaps-three-tools": gaps_three_tools, "empty-is-not-zero": empty_is_not_zero, "strip-and-lower": strip_and_lower,
            "text-or-number-sum": text_or_number_sum, "pound-sign-first": pound_sign_first, "day-or-month-first": day_or_month_first,
            "date-parts": date_parts, "hidden-duplicate": hidden_duplicate, "same-or-not": same_or_not, "cleaning-function": cleaning_function}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
