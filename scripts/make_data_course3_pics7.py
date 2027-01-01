"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 7 "Test an Idea",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics7.py
Same look and helpers as Sections 1 to 6 (scripts/make_data_course3_pics.py to pics6.py). Numbers are those of the files of
files/data-course-3/ with np.random.default_rng(1), or small made-up examples. ALT holds the alt text of each picture.
Never edit the SVGs by hand."""
from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, PURPLE, box, title, foot
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics2 import code
from make_sql_diagrams import svg, NAME, NUM, PUN
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-7-test-an-idea"

ALT = {
    "two-random-splits": "The same 245 bikes are split by chance into a group of 123 and a group of 122, six times. The six gaps between the groups are "
                         "-0.05, -0.13, -0.44, 0.26, -0.26 and -0.08, shown as bars left and right of a zero line. "
                         "A dashed line marks 0.24, the gap between the red and blue bikes.",
    "same-seed": "default_rng(1) is run twice and gives the same numbers both times with rng.integers(0, 2, 10): 0 1 1 1 0 0 1 1 0 0. "
                 "default_rng(2), with another seed, gives other numbers: 1 0 0 0 0 1 0 0 0 1.",
    "two-ideas": "Two ideas about the bikes. The null hypothesis: the colour does not matter. The gap is chance. "
                 "The alternative hypothesis: the colour does matter. The gap is real.",
    "shuffle-the-labels": "Bikes 1 to 4 have 12, 6, 6 and 6 repairs. Their real colours are Red, Blue, Red, Blue. After a shuffle the colours are "
                          "Blue, Blue, Blue, Red. The repairs stay where they are and only the colours move.",
    "p-value-picture": "A histogram of the gaps from 1,000 shuffles, around 0, with two dashed lines at -0.24 and 0.24. The parts outside the lines "
                       "are coloured and striped. They hold 470 of the 1,000 shuffles, so p = 0.47.",
    "two-mistakes": "A table of two by two. The truth is no difference or a real difference, and the test says not proven or different. "
                    "No difference and not proven: right. A real difference and not proven: a missed effect, Type II. "
                    "No difference and different: a false alarm, Type I. A real difference and different: right.",
    "power": "Three bars show how often a test found the difference between dry days and wet days in 100 tries. "
             "With 5 days it was found 37 of 100 times, with 10 days 80 of 100 and with 20 days 100 of 100.",
    "gap-and-range": "Two gaps, each with its range on a number line. Red and blue bikes: the gap is 0.24 and the range is from -0.40 to 0.88. "
                     "0 is inside, so it is not proven. Dry and wet days: the gap is 51 trips and the range is from 45 to 57. 0 is outside.",
    "which-test": "Which test to use. With two columns of words, such as colour and repair type, use a chi-square test on a table of counts. "
                  "With words and a number, such as colour and number of repairs, use a t-test on two groups.",
    "expected-counts": "Chain repairs of blue and red bikes, as bars. Blue: 102 real and 115.2 expected. Red: 134 real and 120.8 expected. "
                       "p = 0.38 for the whole table, so a difference is not proven.",
    "ab-test": "An A/B test. People are split by chance. One group sees the old screen and is the control group. The other group sees the new screen. "
               "Then the two results are compared.",
    "significant-or-big": "Two tests. A small test: 8 of 20 against 4 of 20 is a gap of 20 points with p = 0.30, a big gap but not proven. "
                          "A huge test: 10.3% against 10.0% of 100,000 each is a gap of 0.3 points with p = 0.027, significant but tiny.",
    "many-tests": "20 small boxes stand for 20 tests where every gap is only chance. One box, with p = 0.038, is below 0.05: a false alarm. "
                  "The chance of at least one false alarm in 20 tests is 64%. The new limit is 0.05 / 20 = 0.0025.",
    COVER: "A group of round dots and a group of square dots with a question mark between them. Below, a small bell-shaped histogram "
           "has coloured ends. Chance or real?",
}
GAPS = (-0.05, -0.13, -0.44, 0.26, -0.26, -0.08)
# 1,000 shuffled gaps of bikes.csv and repairs.csv, default_rng(1), in bins of a third of the real gap from -14 to 14 thirds
SHUFFLES = [1, 1, 3, 3, 7, 12, 20, 32, 38, 61, 66, 82, 80, 100, 105, 87, 76, 62, 67, 35, 32, 11, 6, 6, 3, 1, 1, 2]


def dash(d, col=LINE, sw=3):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-dasharray="7 5"/>'


def rect(x, y, w, h, fill, stroke, sw=2):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def bold_box(x, y, w, h, col, *rows, size=20, step=28):
    """A coloured box with lines of text in the middle; each row is (words, bold)"""
    top = y + h / 2 - (len(rows) - 1) * step / 2 + size * 0.36
    return [box(x, y, w, h, col, rx=10)] + [label(x + w / 2, top + k * step, s, size=size, bold=b) for k, (s, b) in enumerate(rows)]


def two_random_splits():
    p = title("The same bikes, split by chance")
    p += cell(16, 56, 170, 44, WHITE, "245 bikes", mono=False)
    p += [arrow("M192 78H244")]
    p += cell(250, 56, 110, 44, BLUE, "123", mono=False) + cell(370, 56, 110, 44, AMBER, "122", mono=False)
    p.append(label(492, 85, "by chance", size=19, anchor="start", bold=False))
    zero, unit = 380, 420
    p += [label(zero, 134, "0", size=19), label(zero + 20, 134, "0.24 = red and blue bikes", size=18, anchor="start", fill=RED[1])]
    for k, g in enumerate(GAPS):
        y = 152 + k * 40
        end = zero + g * unit
        p.append(label(24, y + 20, f"split {k + 1}", size=19, anchor="start", bold=False))
        p.append(rect(min(zero, end), y, abs(end - zero), 28, BLUE[0], BLUE[1]))
        p.append(label(end + (8 if g > 0 else -8), y + 21, f"{g:.2f}", size=19, anchor="start" if g > 0 else "end"))
    p += [rule(f"M{zero} 144V392"), dash(f"M{zero + 0.24 * unit} 144V392", RED[1])]
    p += foot("Chance alone makes gaps, some of them big", y=412)
    return p


def same_seed():
    p = title("The same seed, the same numbers")
    p += code(120, 56, 400, [("rng.integers(", NAME), ("0", NUM), (", ", PUN), ("2", NUM), (", ", PUN), ("10", NUM), (")", NAME)], size=21, h=44)
    for y, head, seed, vals, col in ((136, "first run", 1, "0111001100", BLUE), (226, "run again", 1, "0111001100", BLUE), (326, "new seed", 2, "1000010001", AMBER)):
        p.append(label(20, y - 10, f"{head}: default_rng({seed})", size=19, anchor="start"))
        for k, v in enumerate(vals):
            p += cell(20 + k * 47, y, 43, 44, col, v, size=23)
    p += [rule("M494 158H508V248H494"), rule("M508 203H520"), label(562, 210, "same", size=21), label(562, 355, "other", size=21)]
    p += foot("With a seed, you can repeat your work", y=412, col=GREEN)
    return p


def two_ideas():
    p = title("Two ideas to choose between")
    for y, col, head, a, b in ((58, GREY, "Null hypothesis", "The colour does not matter.", "The gap is chance."),
                               (238, AMBER, "Alternative hypothesis", "The colour does matter.", "The gap is real.")):
        p += [box(16, y, 608, 156, col), label(320, y + 38, head, size=23, fill=col[1]),
              label(320, y + 88, a, size=25, bold=False), label(320, y + 128, b, size=25, bold=False)]
    p += foot("A test starts from the null hypothesis", y=412, col=BLUE)
    return p


def shuffle_the_labels():
    p = title("Shuffle the labels")
    xs = [196 + k * 108 for k in range(4)]
    for k, x in enumerate(xs):
        p.append(label(x + 48, 76, f"bike {k + 1}", size=20))
    for y, name in ((88, "repairs"), (172, "real colour"), (302, "shuffled")):
        p.append(label(176, y + 33, name, size=21, anchor="end"))
    for x, n in zip(xs, (12, 6, 6, 6)):
        p += cell(x, 88, 96, 52, WHITE, n, size=25)
    for x, c in zip(xs, ("Red", "Blue", "Red", "Blue")):
        p += cell(x, 172, 96, 52, RED if c == "Red" else BLUE, c, size=22, mono=False)
    p += [arrow("M408 232V290"), label(426, 268, "shuffle the colours", size=19, anchor="start", bold=False)]
    for x, c in zip(xs, ("Blue", "Blue", "Blue", "Red")):
        p += cell(x, 302, 96, 52, RED if c == "Red" else BLUE, c, size=22, mono=False)
    p += foot("The repairs stay. The colours move.", y=400)
    return p


def p_value_picture():
    p = title("How often is chance this far out?")
    p.append('<defs><pattern id="far" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<rect width="8" height="8" fill="{AMBER[0]}"/><path d="M0 0V8" stroke="{AMBER[1]}" stroke-width="5"/></pattern></defs>')
    base = 344
    for k, n in enumerate(SHUFFLES):
        t = k - 14   # left edge of the bin, in thirds of the real gap
        far = t < -3 or t >= 3
        h = n * 2.1
        p.append(rect(320 + t * 20, base - h, 20, h, "url(#far)" if far else GREY[0], AMBER[1] if far else GREY[1], 1.5))
    p.append(rule(f"M32 {base}H608"))
    p += [dash("M260 92V344", RED[1]), dash("M380 92V344", RED[1]), label(260, 80, "-0.24", size=20, fill=RED[1]), label(380, 80, "0.24", size=20, fill=RED[1])]
    p += [label(112, 118, "striped:", size=20), label(112, 144, "470 of 1,000", size=22, fill=AMBER[1]), label(528, 132, "p = 0.47", size=28)]
    for v, s in ((-1, "-1"), (0, "0"), (1, "1")):
        x = 320 + v * 60 / 0.2439
        p += [rule(f"M{x:.1f} {base}v7"), label(round(x), 370, s, size=18, bold=False)]
    p.append(label(320, 394, "the gap in each of 1,000 shuffles", size=19, bold=False))
    p += foot("A gap of 0.24 or more is common here", y=412)
    return p


def two_mistakes():
    p = title("A test can be wrong in two ways")
    p += [label(404, 74, "The truth", size=22), label(293, 108, "no difference", size=20), label(513, 108, "real difference", size=20)]
    p += [label(92, 108, "The test says", size=20)]
    p += [label(92, 191, '"not proven"', size=21), label(92, 319, '"different"', size=21)]
    for x, y, col, rows in ((186, 124, GREEN, (("right", True),)), (406, 124, RED, (("missed effect", True), ("Type II", False))),
                            (186, 252, RED, (("false alarm", True), ("Type I", False))), (406, 252, GREEN, (("right", True),))):
        p += bold_box(x, y, 214, 120, col, *rows, size=23, step=32)
        mx, my = x + 21, y + 20
        p.append(f'<path d="M{mx - 9} {my}l7 8l13 -16" fill="none" stroke="{col[1]}" stroke-width="5"/>' if col == GREEN
                 else f'<path d="M{mx - 8} {my - 8}l16 16m0 -16l-16 16" fill="none" stroke="{col[1]}" stroke-width="5"/>')
    p += foot("No test is sure: it can always be wrong", y=404)
    return p


def power():
    p = title("More days, more power")
    p += [label(320, 74, "dry days against wet days, 100 tries each", size=20, bold=False)]
    base = 350
    for k, (days, n) in enumerate((("5 days", 37), ("10 days", 80), ("20 days", 100))):
        x, h = 90 + k * 180, n * 2.15
        p += [rect(x, base - h, 100, h, BLUE[0], BLUE[1], 3), label(x + 50, base - h - 12, f"{n} of 100", size=22), label(x + 50, base + 30, days, size=22)]
    p.append(rule(f"M50 {base}H590"))
    p += foot("Found: how often the test saw the difference", y=412, col=GREEN)
    return p


def gap_and_range():
    p = title("The gap and its range")
    for y, col, head, words, lo, hi, ticks, a, b, mid, ends, unit in (
            (56, AMBER, "Red and blue bikes: gap 0.24 repairs", "0 is inside: not proven", -1.0, 1.0, (-1, -0.5, 0, 0.5, 1), -0.40, 0.88, 0.24, ("-0.40", "0.88"), "0.24"),
            (246, GREEN, "Dry and wet days: gap 51 trips", "0 is outside", -10, 70, (0, 20, 40, 60), 45, 57, 51, ("45", "57"), "51")):
        at = lambda v: 60 + 520 * (v - lo) / (hi - lo)
        axis = y + 112
        p += [box(16, y, 608, 180, WHITE), label(320, y + 30, head, size=21)]
        p += [rule(f"M48 {axis}H592"), dash(f"M{at(0):.1f} {y + 66}V{axis}", LINE)]
        for t in ticks:
            p += [rule(f"M{at(t):.1f} {axis}v8"), label(round(at(t)), axis + 28, f"{t:g}", size=18, bold=False)]
        ry = y + 82
        p.append(rect(at(a), ry, at(b) - at(a), 16, col[0], col[1], 3))
        p.append(f'<circle cx="{at(mid):.1f}" cy="{ry + 8}" r="9" fill="{col[1]}"/>')
        p += [label(round(at(a)), ry - 12, ends[0], size=19), label(round(at(mid)), ry - 12, unit, size=19, fill=col[1]), label(round(at(b)), ry - 12, ends[1], size=19)]
        p.append(label(320, y + 168, words, size=21, fill=col[1]))
    p += [label(320, 456, "Each line has its own scale", size=19, bold=False)]
    return p


def which_test():
    p = title("Which test do you need?")
    for x, col, head, names, rows, test, under in (
            (16, BLUE, "two columns of words", ("colour", "repair"), (("Red", "chain"), ("Blue", "brake")), "chi-square test", "on a table of counts"),
            (328, AMBER, "words and a number", ("colour", "repairs"), (("Red", "2"), ("Blue", "0")), "t-test", "on two groups")):
        p += [box(x, 58, 296, 338, col), label(x + 148, 90, head, size=21, fill=col[1])]
        for k, s in enumerate(names):
            p += cell(x + 28 + k * 120, 108, 120, 38, GREY, s, size=19, mono=False)
        for j, row in enumerate(rows):
            for k, s in enumerate(row):
                p += cell(x + 28 + k * 120, 146 + j * 38, 120, 38, WHITE, s, size=19, mono=False, bold=False)
        p.append(arrow(f"M{x + 148} 232V280"))
        p += bold_box(x + 24, 292, 248, 88, WHITE, (test, True), (under, False))
    p += foot("Look at your columns first", y=412, col=GREEN)
    return p


def expected_counts():
    p = title("Chain repairs: real and expected")
    p += [rect(110, 60, 26, 20, BLUE[1], BLUE[1]), label(144, 77, "real", size=20, anchor="start"),
          f'<rect x="240" y="60" width="26" height="20" fill="{GREY[0]}" stroke="{LINE}" stroke-width="3" stroke-dasharray="6 3"/>',
          label(274, 77, "expected if colour did not matter", size=20, anchor="start")]
    base = 344
    for k, (name, real, exp, col) in enumerate((("Blue bikes", 102, 115.2, BLUE), ("Red bikes", 134, 120.8, RED))):
        x = 90 + k * 280
        for j, (v, s) in enumerate(((real, str(real)), (exp, str(exp)))):
            h = v * 1.7
            bx = x + j * 98
            p.append(rect(bx, base - h, 82, h, col[1], col[1]) if j == 0 else
                     f'<rect x="{bx}" y="{base - h:.1f}" width="82" height="{h:.1f}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3" stroke-dasharray="8 4"/>')
            p.append(label(bx + 41, base - h - 10, s, size=22))
        p.append(label(x + 90, base + 32, name, size=22))
    p.append(rule(f"M60 {base}H580"))
    p += foot("p = 0.38 for the whole table: not proven", y=412)
    return p


def ab_test():
    p = title("An A/B test")
    p += [box(190, 54, 260, 84, WHITE)]
    for k in range(6):
        x = 226 + k * 38
        p.append(f'<circle cx="{x}" cy="78" r="9" fill="{GREY[0]}" stroke="{LINE}" stroke-width="3"/>')
        p.append(f'<path d="M{x - 13} 106a13 14 0 0 1 26 0z" fill="{GREY[0]}" stroke="{LINE}" stroke-width="3"/>')
    p.append(label(320, 130, "people", size=20))
    p += [arrow("M320 142V166")]
    p += cell(200, 172, 240, 44, AMBER, "chance decides", size=21, mono=False)
    p += [rule("M200 194H164"), arrow("M164 194V238"), rule("M440 194H476"), arrow("M476 194V238")]
    p += bold_box(16, 248, 296, 84, GREY, ("old screen", True), ("the control group", False), size=21)
    p += bold_box(328, 248, 296, 84, BLUE, ("new screen", True), ("the test group", False), size=21)
    p += [rule("M164 336V368H230"), rule("M476 336V368H410"), arrow("M226 368H232"), arrow("M414 368H408")]
    p += cell(240, 346, 160, 44, GREEN, "compare", size=22, mono=False)
    p += foot("Only the screen is different on purpose", y=412, col=GREEN)
    return p


def significant_or_big():
    p = title("Significant, or big?")
    for x, col, head, sub, vals, gap, pv, words in (
            (16, AMBER, "Small test", "20 people in each group", ((40, "8 of 20"), (20, "4 of 20")), "gap: 20 points", "p = 0.30", "big gap, not proven"),
            (328, BLUE, "Huge test", "100,000 in each group", ((10.3, "10.3%"), (10.0, "10.0%")), "gap: 0.3 points", "p = 0.027", "significant, but tiny")):
        p += [box(x, 58, 296, 396, col), label(x + 148, 90, head, size=23, fill=col[1]), label(x + 148, 118, sub, size=19, bold=False)]
        base = 302
        for k, (v, s) in enumerate(vals):
            bx, h = x + 52 + k * 112, v * 3.4
            p += [rect(bx, base - h, 80, h, WHITE[0], col[1], 3), label(bx + 40, base - h - 10, s, size=20)]
        p += [rule(f"M{x + 28} {base}H{x + 268}"), label(x + 148, 340, gap, size=22), label(x + 148, 378, pv, size=22), label(x + 148, 430, words, size=21, fill=col[1])]
    return p


def many_tests():
    p = title("20 tests, and every gap is chance")
    for k in range(20):
        x, y = 16 + k % 5 * 123, 56 + k // 5 * 52
        if k == 16:   # the 17th test, as in the lesson
            p += [box(x, y, 116, 44, RED, rx=8, sw=5), label(x + 58, y + 28, "p = 0.038", size=18)]
        else:
            p += cell(x, y, 116, 44, WHITE, f"test {k + 1}", size=18, mono=False, bold=False)
    p.append(label(320, 290, "p = 0.038 is below 0.05: a false alarm", size=21, fill=RED[1]))
    p += bold_box(16, 308, 296, 92, AMBER, ("at least one false alarm:", False), ("a 64% chance", True), size=21, step=30)
    p += bold_box(328, 308, 296, 92, GREEN, ("new limit for each test:", False), ("0.05 / 20 = 0.0025", True), size=21, step=30)
    p += foot("More tests, more false alarms", y=416)
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    pic.rect(16, 18, 170, 128, sp.WHITE, 10, 3)
    pic.rect(294, 18, 170, 128, sp.WHITE, 10, 3)
    for x, y in ((48, 52), (92, 44), (140, 58), (64, 90), (112, 84), (154, 104), (46, 118), (100, 118)):
        pic.circle(x, y, 13, sp.BLUE, 3)
    for x, y in ((326, 48), (376, 60), (428, 46), (346, 94), (402, 90), (442, 108), (312, 122), (380, 120)):
        pic.rect(x - 12, y - 12, 24, 24, sp.AMBER, 2, 3)
    pic.text(240, 112, "?", 80, True)
    for k, h in enumerate((6, 12, 24, 44, 68, 88, 96, 88, 68, 44, 24, 12, 6)):
        col = sp.RED if k < 3 or k > 9 else sp.GREY
        pic.rect(58 + k * 28, 260 - h, 28, h, col, 0, 2)
    pic.line("M40 261H440", arrow=False)
    pic.path("M142 160V260M338 160V260", sp.LINE, sw=3, dash="7 6")
    bar(pic, "chance or real?")
    return pic.svg()


DIAGRAMS = {"two-random-splits": two_random_splits, "same-seed": same_seed, "two-ideas": two_ideas, "shuffle-the-labels": shuffle_the_labels,
            "p-value-picture": p_value_picture, "two-mistakes": two_mistakes, "power": power, "gap-and-range": gap_and_range,
            "which-test": which_test, "expected-counts": expected_counts, "ab-test": ab_test, "significant-or-big": significant_or_big,
            "many-tests": many_tests}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
