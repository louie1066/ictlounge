"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 8 "Predict",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics8.py
Same look and helpers as Sections 1 to 7 (scripts/make_data_course3_pics.py to pics7.py). Numbers are those of the files of
files/data-course-3/, or small made-up examples. ALT holds the alt text of each picture. Never edit the SVGs by hand."""
import csv
import gzip
from collections import Counter
from pathlib import Path

from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, box, title, foot
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics7 import bold_box, dash, rect
from make_sql_diagrams import svg
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-8-predict"
DATA = Path(__file__).resolve().parent.parent / "files" / "data-course-3"

ALT = {
    "two-guesses": "Three bars show the sum of the squared gaps between a line and the days. The line 50 + 8 × degrees has 961,286. "
                   "The line 60 + 6 × degrees has 646,570. The best line has 634,146, the smallest.",
    "best-line": "Six dots and a straight line through them. Dashed lines show the gap from each dot to the line. "
                 "The best line has the smallest sum of the squared gaps.",
    "slope-and-intercept": "The line trips = 68.7 + 5.57 × degrees. At 0 degrees it is at the intercept, about 69 trips. "
                           "A step of 10 degrees to the right goes about 56 trips up.",
    "outside-the-data": "The line over temperatures. It is solid from -5 to 30 degrees, where there are data, and dashed outside. "
                        "At -15 degrees it says -15 trips, which is impossible.",
    "error-picture": "One day on a trip axis. The line said 107.7 trips and there were 124. The error is 124 - 107.7 = 16.3 trips.",
    "two-clouds": "The errors of all days against temperature. Dry days, shown as circles, are mostly above zero. "
                  "Wet days, shown as crosses, are mostly below zero. So there are two clouds.",
    "prediction-range": "For 20 degrees the line says 180 trips. A band from 125 to 218 trips holds 9 of 10 errors.",
    "train-and-test": "The days are in order of time. The 365 days of 2025 are training data and make the model. "
                      "The 334 days of 2026 are test data and check it.",
    "by-heart": "Errors in trips. Learning by heart: 0 on the days of 2025 and 34.7 on the days of 2026. The line: 23.8 and 24.8.",
    "more-inputs": "The model for one day with 20 degrees, dry, on a weekday. Start 92.1, add 5.58 × 20 for temperature, "
                   "take 53.5 × 0 for wet and 24.1 × 0 for the weekend. The prediction is about 204 trips.",
    "useless-inputs": "Errors with 100 columns of random numbers added. The training error falls from 8.6 to 7.4. The test error rises from 9.7 to 11.4.",
    "shift": "A column of trips, 124, 133 and 126 (made-up numbers), and the same column moved down by one row with shift(1). The first row is then empty.",
    "data-leak": "Eight days in a row, and today is day 8. A mean of the 7 days before today uses days 1 to 7. "
                 "A mean with a leak uses days 2 to 8, which includes today.",
    "safety-margin": "A forecast of 137 trips and a margin of 14 trips on top of it give a plan for 151 trips.",
    COVER: "Round dots rising from left to right with a straight line through them. The line goes on as dashes to a question mark. Predict.",
}


def dot(x, y, col=BLUE, r=8):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>'


def bars(p, values, base, scale, x0, step, w, col):
    for k, (name, v, shown) in enumerate(values):
        x, h = x0 + k * step, v * scale
        p += [rect(x, base - h, w, h, col[0], col[1], 3), label(x + w / 2, base - h - 10, shown, size=21), label(x + w / 2, base + 30, name, size=19)]


def two_guesses():
    p = title("Smaller sum, better line")
    p.append(label(320, 74, "sum of the squared gaps", size=20, bold=False))
    base = 340
    bars(p, (("50 + 8 × deg", 961286, "961,286"), ("60 + 6 × deg", 646570, "646,570"), ("best line", 634146, "634,146")), base, 220 / 961286, 48, 200, 144, BLUE)
    p.append(rule(f"M30 {base}H610"))
    p += foot("The smaller sum wins", y=412, col=GREEN)
    return p


def best_line():
    p = title("The best line")
    at = lambda x, y: (60 + x * 82, 370 - y * 3)
    line = lambda x: 20 + 12 * x
    p += [rule("M60 380V60"), rule("M50 370H600")]
    for x, y in ((0.7, 40), (1.7, 30), (2.7, 66), (3.7, 52), (4.7, 90), (5.7, 80)):
        px, py = at(x, y)
        p += [dash(f"M{px} {py}V{at(x, line(x))[1]:.1f}", AMBER[1]), dot(px, py)]
    a, b = at(0.2, line(0.2)), at(6.2, line(6.2))
    p.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{RED[1]}" stroke-width="5"/>')
    p.append(label(74, 88, "dashed: the gaps", size=20, anchor="start", fill=AMBER[1]))
    p += foot("Smallest sum of squared gaps", y=412, col=GREEN)
    return p


def _frame(lo, hi, top, bottom):
    x = lambda t: 70 + 540 * (t - lo) / (hi - lo)
    y = lambda v: 370 - 300 * (v - bottom) / (top - bottom)
    return x, y


def _line(t):
    return 68.7 + 5.57 * t


def slope_and_intercept():
    p = title("Slope and intercept")
    x, y = _frame(-5, 30, 250, 0)
    p += [rule(f"M70 {y(0):.1f}H610"), rule(f"M{x(0):.1f} {y(0) + 8:.1f}V66")]
    for t in (0, 10, 20, 30):
        p += [label(round(x(t)), y(0) + 28, str(t), size=19, bold=False)]
    p.append(label(610, y(0) + 52, "degrees", size=19, anchor="end", bold=False))
    p.append(f'<path d="M{x(-5):.1f} {y(_line(-5)):.1f}L{x(30):.1f} {y(_line(30)):.1f}" fill="none" stroke="{RED[1]}" stroke-width="5"/>')
    p += [dot(x(0), y(_line(0)), AMBER), label(x(0) + 16, y(_line(0)) + 30, "intercept: 69", size=21, anchor="start")]
    p += [dash(f"M{x(10):.1f} {y(_line(10)):.1f}H{x(20):.1f}V{y(_line(20)):.1f}", BLUE[1]),
          label(x(15), y(_line(10)) + 28, "10 degrees more", size=20, fill=BLUE[1]),
          label(x(20) + 12, y(_line(15)) + 16, "56 trips more", size=20, anchor="start", fill=BLUE[1])]
    p += foot("Slope: about 5.6 trips for each degree", y=430, col=GREEN)
    return p


def outside_the_data():
    p = title("Where the line stops working")
    x, y = _frame(-20, 40, 300, -50)
    p += [rect(x(-5), 66, x(30) - x(-5), 304, GREEN[0], GREEN[1]), rule(f"M70 {y(0):.1f}H610")]
    for t in (-15, -5, 30):
        p += [rule(f"M{x(t):.1f} {y(0):.1f}v8"), label(round(x(t)), y(0) - 12 if t == -15 else y(0) + 30, str(t), size=19, bold=False)]
    p += [label(x(12.5), 92, "we have data here", size=21, fill=GREEN[1])]
    for a, b in ((-20, -5), (30, 40)):
        p.append(dash(f"M{x(a):.1f} {y(_line(a)):.1f}L{x(b):.1f} {y(_line(b)):.1f}", RED[1], 5))
    p.append(f'<path d="M{x(-5):.1f} {y(_line(-5)):.1f}L{x(30):.1f} {y(_line(30)):.1f}" fill="none" stroke="{RED[1]}" stroke-width="5"/>')
    p += [dot(x(-15), y(-14.85), RED), label(x(-15) - 8, y(-14.85) + 46, "-15 trips?", size=21, anchor="start", fill=RED[1])]
    p += foot("Predict only inside your data", y=430, col=AMBER)
    return p


def error_picture():
    p = title("The error of one day")
    p.append(label(320, 78, "1 January 2025", size=22))
    y = lambda v: 360 - (v - 90) * 6
    p += [rule("M140 370V100")]
    for v in (90, 100, 110, 120, 130):
        p += [rule(f"M132 {y(v)}H140"), label(122, y(v) + 7, str(v), size=19, anchor="end", bold=False)]
    p += [dash(f"M140 {y(107.7):.1f}H330", RED[1]), dash(f"M140 {y(124)}H330", BLUE[1]), dot(330, y(124), BLUE, 11), dot(330, y(107.7), RED, 11)]
    p += [label(352, y(124) + 7, "real: 124", size=22, anchor="start", fill=BLUE[1]),
          label(352, y(107.7) + 7, "line: 107.7", size=22, anchor="start", fill=RED[1]),
          arrow(f"M330 {y(107.7) - 13:.1f}V{y(124) + 17}"), label(352, y(115.8) + 7, "error: 16.3", size=22, anchor="start")]
    p += foot("Error = real - prediction", y=412, col=GREEN)
    return p


def _days():
    with gzip.open(DATA / "trips.csv.gz", "rt", encoding="utf-8") as f:
        trips = Counter(r["trip_date"] for r in csv.DictReader(f))
    with open(DATA / "weather.csv", encoding="utf-8") as f:
        weather = {r["date"]: (float(r["max_temp"]), float(r["rain_mm"]) > 0) for r in csv.DictReader(f)}
    return [(weather[d][0], trips[d] - (68.7 + 5.57 * weather[d][0]), weather[d][1]) for d in sorted(trips)]


def two_clouds():
    p = title("Two clouds of errors")
    x = lambda t: 70 + 540 * (t + 6) / 38
    y = lambda e: 220 - e * 1.25
    p += [rule("M70 360V66"), rule(f"M70 {y(0)}H610")]
    for e in (-100, 0, 100):
        p.append(label(60, y(e) + 7, str(e), size=19, anchor="end", bold=False))
    for t in (0, 10, 20, 30):
        p += [rule(f"M{x(t):.1f} 360v8"), label(round(x(t)), 386, str(t), size=19, bold=False)]
    for t, e, wet in _days()[::2]:   # every second day: the picture stays clear
        if not -108 < e < 108:
            continue
        cx, cy = x(t), y(e)
        p.append(f'<path d="M{cx - 4:.1f} {cy - 4:.1f}l8 8m0 -8l-8 8" stroke="{AMBER[1]}" stroke-width="2.5"/>' if wet
                 else f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.5" fill="none" stroke="{BLUE[1]}" stroke-width="2"/>')
    p += [dot(404, 78, BLUE, 7), label(420, 85, "dry", size=20, anchor="start"), f'<path d="M490 71l14 14m0 -14l-14 14" stroke="{AMBER[1]}" stroke-width="4"/>',
          label(514, 85, "wet", size=20, anchor="start")]
    p.append(label(340, 408, "temperature (error of every second day)", size=18, bold=False))
    p += foot("Two clouds: something is missing", y=424, col=AMBER)
    return p


def prediction_range():
    p = title("A range, not one number")
    p.append(label(320, 90, "20 degrees", size=24))
    x = lambda v: 60 + (v - 100) * 4
    p += [rule("M50 280H590")]
    for v in (100, 150, 200):
        p += [rule(f"M{x(v)} 280v8"), label(x(v), 310, str(v), size=19, bold=False)]
    p += [rect(x(125), 186, x(218) - x(125), 40, GREEN[0], GREEN[1], 3), dot(x(180), 206, RED, 12)]
    p += [label(x(125), 170, "125", size=24), label(x(218), 170, "218", size=24), label(x(180), 170, "180", size=24, fill=RED[1]),
          label(320, 354, "holds 9 of 10 errors", size=22, fill=GREEN[1])]
    p += foot("The range says how sure you are", y=412, col=GREEN)
    return p


def train_and_test():
    p = title("Train, then test")
    p.append(arrow("M60 96H580"))
    p.append(label(320, 80, "time", size=20))
    p += bold_box(16, 124, 316, 110, BLUE, ("2025: 365 days", True), ("training data", False), size=23, step=36)
    p += bold_box(348, 124, 276, 110, AMBER, ("2026: 334 days", True), ("test data", False), size=23, step=36)
    p += [arrow("M174 244V290"), arrow("M486 244V290")]
    p += bold_box(76, 300, 196, 80, GREY, ("make the model", True), size=21)
    p += bold_box(388, 300, 196, 80, GREY, ("check it", True), size=21)
    p += [arrow("M280 340H378")]
    p += foot("The test days are new to the model", y=412, col=GREEN)
    return p


def by_heart():
    p = title("Learning by heart")
    base = 338
    for x0, head, vals, col in ((60, "by heart", (0, 34.7), RED), (370, "the line", (23.8, 24.8), GREEN)):
        p.append(label(x0 + 105, 80, head, size=24))
        for k, (v, name) in enumerate(zip(vals, ("2025", "2026"))):
            x, h = x0 + k * 120, v * 6
            p += [rect(x, base - h, 90, max(h, 2), col[0], col[1], 3), label(x + 45, base - h - 10, f"{v:g}", size=23), label(x + 45, base + 30, name, size=21)]
        p.append(rule(f"M{x0 - 16} {base}H{x0 + 226}"))
    p += foot("Errors: only new days show the truth", y=412, col=AMBER)
    return p


def more_inputs():
    p = title("A model with three inputs")
    p.append(label(320, 74, "a dry weekday with 20 degrees", size=21, bold=False))
    for k, (name, one, slope, part) in enumerate((("start", "1", "92.1", "92.1"), ("temperature", "20", "5.58", "111.6"),
                                                  ("wet", "0", "-53.5", "0"), ("weekend", "0", "-24.1", "0"))):
        y = 124 + k * 50
        p.append(label(30, y + 28, name, size=21, anchor="start"))
        p += cell(200, y, 90, 42, BLUE, one) + [label(314, y + 28, "×", size=22)] + cell(338, y, 120, 42, GREY, slope)
        p += [label(482, y + 28, "=", size=22)] + cell(506, y, 110, 42, WHITE, part)
    p += [label(245, 112, "day", size=20), label(398, 112, "slopes b", size=20), rule("M506 330H616")]
    p.append(label(561, 362, "203.7", size=24))
    p += foot("day @ b multiplies and adds", y=412, col=GREEN)
    return p


def useless_inputs():
    p = title("100 columns of random numbers")
    base = 340
    for x0, head, vals, col in ((60, "training error", ((8.6, "before"), (7.4, "after")), GREEN), (370, "test error", ((9.7, "before"), (11.4, "after")), RED)):
        p.append(label(x0 + 105, 80, head, size=23))
        for k, (v, name) in enumerate(vals):
            x, h = x0 + k * 120, v * 18
            p += [rect(x, base - h, 90, h, col[0], col[1], 3), label(x + 45, base - h - 10, f"{v:g}", size=23), label(x + 45, base + 30, name, size=21)]
        p.append(rule(f"M{x0 - 16} {base}H{x0 + 226}"))
    p += foot("Better on old days, worse on new days", y=412, col=AMBER)
    return p


def shift():
    p = title("shift(1): one row down")
    p += [label(195, 82, "real", size=22), label(445, 82, "real.shift(1)", size=22, mono=True)]
    for k, (a, b) in enumerate((("124", "NaN"), ("133", "124"), ("126", "133"))):
        y = 104 + k * 72
        p += cell(120, y, 150, 52, WHITE, a, size=25) + cell(370, y, 150, 52, AMBER if k else GREY, b, size=25)
        if k < 2:
            p.append(arrow(f"M276 {y + 26}L362 {y + 96}"))
    p += foot("Each day gets the day before", y=412, col=GREEN)
    return p


def data_leak():
    p = title("Is today in the mean?")
    xs = [24 + k * 76 for k in range(8)]
    for head, y, used, col in (("honest: the 7 days before", 112, range(7), GREEN), ("a leak: today is inside", 260, range(1, 8), RED)):
        p.append(label(24, y - 22, head, size=22, anchor="start"))
        for k, x in enumerate(xs):
            p += cell(x, y, 66, 52, col if k in used else WHITE, k + 1, size=23)
        p.append(label(xs[7] + 33, y + 80, "today", size=19))
        p.append(f'<rect x="{xs[7] - 4}" y="{y - 4}" width="74" height="60" rx="10" fill="none" stroke="{LINE}" stroke-width="4"/>')
    p += foot("Coloured days go into the mean", y=412, col=AMBER)
    return p


def safety_margin():
    p = title("Plan with a margin")
    base, h = 370, lambda v: v * 1.8
    p += [rect(170, base - h(137), 130, h(137), BLUE[0], BLUE[1], 3), label(235, base - h(137) / 2, "137", size=30)]
    p += [rect(340, base - h(137), 130, h(137), BLUE[0], BLUE[1], 3), rect(340, base - h(151), 130, h(14), AMBER[0], AMBER[1], 3),
          label(405, base - h(137) / 2, "137", size=30), label(405, base - h(151) - 12, "151", size=28),
          label(486, base - h(144) + 7, "+14 margin", size=22, anchor="start")]
    p += [rule(f"M110 {base}H540"), label(235, base + 28, "forecast", size=21), label(405, base + 28, "plan", size=21)]
    p += foot("Enough on 9 of 10 days", y=414, col=GREEN)
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    for x, y in ((48, 226), (78, 196), (112, 210), (140, 166), (176, 174), (204, 134), (244, 148), (268, 112)):
        pic.circle(x, y, 13, sp.BLUE, 3)
    pic.path("M30 232L284 110", sp.LINE, sw=5)
    pic.path("M292 106L378 65", sp.LINE, sw=5, dash="9 8")
    pic.text(420, 70, "?", 80, True)
    pic.line("M24 262H456", arrow=False)
    bar(pic, "predict")
    return pic.svg()


DIAGRAMS = {"two-guesses": two_guesses, "best-line": best_line, "slope-and-intercept": slope_and_intercept, "outside-the-data": outside_the_data,
            "error-picture": error_picture, "two-clouds": two_clouds, "prediction-range": prediction_range, "train-and-test": train_and_test,
            "by-heart": by_heart, "more-inputs": more_inputs, "useless-inputs": useless_inputs, "shift": shift, "data-leak": data_leak,
            "safety-margin": safety_margin}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
