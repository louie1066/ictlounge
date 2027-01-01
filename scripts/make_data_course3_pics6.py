"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 6 "Charts with Matplotlib",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics6.py
Same look and helpers as Sections 1 to 5 (scripts/make_data_course3_pics.py to pics5.py). Values are those of the files of
files/data-course-3/, or small made-up examples. ALT holds the alt text of each picture. Never edit the SVGs by hand."""
from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, PURPLE, box, title, foot, columns, dots, follow
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics2 import code
from make_sql_diagrams import svg, NAME, STR, PUN
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-6-charts-with-matplotlib"
NAVY, CHOCOLATE = ("#000080", "#000080"), ("#d2691e", "#d2691e")   # the colours of the lesson charts

ALT = {
    "figure-and-axes": "The parts of a picture made with Matplotlib. The outer box is the figure, fig: the whole picture. Inside it is the axes, ax: one chart with a line. "
                       "Under it are the three steps: make it with plt.subplots(), draw on it with ax.plot(month, n), and show it with plt.show().",
    "zero-or-not": "The trips of each month of 2025, drawn twice. On the left, the side starts at 2,600, and February looks almost empty. "
                   "On the right, it starts at 0, and February, with 2,768 trips, is nearly half as high as July, with 5,959.",
    "which-chart": "Four questions and their charts. Compare groups, such as stations: bars. Follow time, such as months: a line. "
                   "See the shape of one column, such as minutes: a histogram. Look at two columns of numbers, such as temperature and trips: a scatter chart.",
    "edge-of-a-bin": "Where does a trip of 15 minutes go, with the edges 0, 15 and 30? In a histogram it goes to the right group, the one that starts at 15. "
                     "With pd.cut it goes to the left group, the one that ends at 15.",
    "colour-and-shape": "The same small scatter chart three times. With one colour, you cannot see the groups. With two colours, most people can. "
                        "With two colours and two shapes, dots for dry days and crosses for wet days, everybody can.",
    "groups-or-number": "Two ways to show a third column. Dry or wet is a group: use two colours, two shapes and a legend. "
                        "Millimetres of rain is a number: use a scale of colours and a colour bar, from yellow for a little rain to dark purple for a lot.",
    "axs-and-names": "plt.subplots(2, 2) makes four places: axs[0, 0], axs[0, 1], axs[1, 0] and axs[1, 1]. "
                     "axs.flat gives them one by one, and zip gives each one a name: Beach, Castle, Lighthouse and Market.",
    "same-scale": "Harbour and Hospital in 2026, drawn twice. With their own scales, up to 1,500 and up to 250, the two lines look about the same. "
                  "With the same scale, up to 1,500, Hospital is a low, flat line.",
    "contrast": "Four colours on white with their contrast ratio. Yellow has 1.1 and silver 1.8, which is too pale. Grey has 3.9, enough for bars, lines and dots. "
                "Navy has 16.0, enough for text too.",
    "cut-axis": "August 2025, with 5,493 trips, and August 2026, with 5,808, as two bars. When the axis starts at 5,400, the second bar looks 4.4 times as tall. "
                "When it starts at 0, the bars are almost the same: the difference is 5.7 percent.",
    "charts-as-functions": "Two functions, line(ax) and bars(ax), each draw one chart. On a page with two places, line(axs[0]) draws in the top place "
                           "and bars(axs[1]) draws in the one below.",
    COVER: "A chart with five bars, one of them in a strong colour, beside a small scatter plot with dots of two shapes and a rising line. bars, lines, dots and colour.",
}
MONTHS = [2771, 2768, 3348, 4347, 5071, 5604, 5959, 5493, 5026, 4358, 3677, 3078]   # trips.csv, 2025
HARBOUR = [540, 495, 705, 917, 1150, 1214, 1366, 1477, 1245, 980, 759]   # trips.csv, 2026
FOUR = [[228, 228, 290, 490, 625, 536, 555, 592, 516, 445, 330], [247, 250, 331, 417, 517, 481, 648, 582, 567, 423, 401],   # Beach, Castle, Lighthouse, Market
        [282, 300, 390, 143, 119, 385, 424, 386, 360, 311, 250], [278, 273, 350, 363, 529, 607, 544, 565, 563, 478, 399]]
HOSPITAL = [147, 158, 175, 218, 239, 245, 250, 230, 243, 197, 181]


def corner(x, y, w, h):
    return f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{LINE}" stroke-width="2"/>'


def crosses(x, y, w, h, points, col, xr, yr, r=5):
    at = [(x + w * (a - xr[0]) / (xr[1] - xr[0]), y + h - h * (b - yr[0]) / (yr[1] - yr[0])) for a, b in points]
    return [f'<path d="M{a - r:.1f} {b - r:.1f}l{2 * r} {2 * r}m0 {-2 * r}l{-2 * r} {2 * r}" stroke="{col[1]}" stroke-width="3" fill="none"/>' for a, b in at]


def side_word(x, y, s, size=17):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle" fill="{LINE}" transform="rotate(-90 {x} {y})">{s}</text>'


def figure_and_axes():
    p = title("The figure and the axes")
    p += [box(60, 58, 520, 240, AMBER), label(80, 88, "fig: the whole picture", size=21, anchor="start", fill=AMBER[1])]
    p += [box(150, 102, 340, 180, WHITE), label(174, 130, "ax: one chart", size=21, anchor="start", fill=BLUE[1]), corner(190, 142, 270, 104)]
    p += follow(200, 150, 250, 88, MONTHS, BLUE, lo=0, hi=6200, sw=4)
    p += [label(325, 271, "Month", size=17, bold=False), side_word(178, 194, "Trips")]
    for k, (words, src) in enumerate((("1. Make it", "plt.subplots()"), ("2. Draw on it", "ax.plot(month, n)"), ("3. Show it", "plt.show()"))):
        x = 16 + k * 206
        p += [label(x + 98, 338, words, size=20), *code(x, 352, 196, [(src, NAME)], size=17, h=44)]
    p += foot("You draw on ax, not on fig", y=416, col=GREEN)
    return p


def zero_or_not():
    p = title("Where does the side start?")
    for x, lo, head, low in ((16, 2600, "starts at 2,600", "2,600"), (328, 0, "starts at 0", "0")):
        p += [box(x, 58, 296, 340, WHITE), label(x + 148, 88, head, size=21), corner(x + 62, 110, 216, 240)]
        p += follow(x + 70, 110, 200, 240, MONTHS, BLUE, lo=lo, hi=6200, sw=4)
        p += [label(x + 54, 356, low, size=17, anchor="end", bold=False), label(x + 170, 380, "January to December", size=17, bold=False)]
        fy = 350 - 240 * (2768 - lo) / (6200 - lo)
        p.append(f'<circle cx="{x + 70 + 200 / 11:.1f}" cy="{fy:.1f}" r="7" fill="{RED[1]}"/>')
    p += [label(194, 318, "February looks", size=17), label(194, 339, "almost empty", size=17)]
    p += [label(498, 292, "February: 2,768", size=18), label(498, 316, "July: 5,959", size=18)]
    p += foot("ax.set_ylim(0) starts at zero", y=414, col=GREEN)
    return p


def which_chart():
    p = title("Which chart do you need?")
    for x, y, col, q, a in ((16, 58, BLUE, "Compare groups", "bars"), (328, 58, GREEN, "Follow time", "a line"),
                            (16, 266, AMBER, "See one column's shape", "a histogram"), (328, 266, PURPLE, "Compare two numbers", "a scatter chart")):
        p += [box(x, y, 296, 198, col), label(x + 148, y + 30, q, size=21, fill=col[1]), box(x + 28, y + 44, 240, 112, WHITE, rx=6, sw=2), label(x + 148, y + 184, a, size=21)]
    for k, w in enumerate((190, 120, 84, 50)):
        p.append(f'<rect x="58" y="{112 + k * 23}" width="{w}" height="16" fill="{BLUE[1]}"/>')
    p += follow(372, 114, 208, 84, MONTHS, GREEN, lo=2500, hi=6000, sw=5)
    p += columns(60, 322, 208, 92, [10, 38, 19, 12, 8, 5, 3, 1], AMBER)
    p += dots(372, 318, 208, 96, [(1, 2), (2, 3), (3, 2.4), (3.6, 4.4), (4.6, 4), (5, 6), (6, 5), (6.6, 7.4), (7.6, 6.6), (8.4, 8.6), (9, 7.6)], PURPLE, (0, 10), (0, 10), r=6)
    return p


def edge_of_a_bin():
    p = title("Where do 15 minutes go?")
    for y, head, left, right, hit in ((58, "Histogram", "15 is not here", "starts at 15", 1), (240, "pd.cut", "ends at 15", "15 is not here", 0)):
        p += [box(16, y, 608, 170, WHITE), label(36, y + 32, head, size=22, anchor="start", mono=head == "pd.cut")]
        for k, words in enumerate((left, right)):
            p += cell(120 + k * 200, y + 76, 200, 46, GREEN if k == hit else GREY, words, size=19, mono=False)
        for k, s in enumerate(("0", "15", "30")):
            p.append(label(120 + k * 200, y + 148, s, size=20))
        p += [label(320, y + 36, "15 minutes", size=20, fill=RED[1]), arrow(f"M320 {y + 42}L{366 if hit else 274} {y + 70}")]
    p += foot("Both are right, so the numbers can differ", y=424, col=AMBER)
    return p


DRY = [(4, 7), (7, 9), (9, 12.5), (12, 13), (14, 17), (17, 18), (19, 21), (22, 22), (24, 24)]
WET = [(5, 4.5), (8, 6), (11, 8), (13, 9.6), (16, 11), (18, 13), (21, 14), (24, 16)]
RANGE = {"xr": (0, 27), "yr": (0, 27)}


def colour_and_shape():
    p = title("Give each group a colour and a shape")
    for k, (head, words) in enumerate((("one colour", ("no groups", "to see")), ("two colours", ("good for most", "people")), ("and two shapes", ("good for", "everybody")))):
        x = 16 + k * 208
        p += [box(x, 58, 192, 340, GREEN if k == 2 else WHITE), label(x + 96, 88, head, size=20), box(x + 12, 104, 168, 202, WHITE, rx=6, sw=2), corner(x + 26, 116, 142, 176)]
        p += dots(x + 30, 120, 136, 168, DRY, CHOCOLATE if k else ("#64748b", "#64748b"), r=5, **RANGE)
        p += (crosses if k == 2 else lambda *a, **b: dots(*a, r=5, **b))(x + 30, 120, 136, 168, WET, NAVY if k else ("#64748b", "#64748b"), **RANGE)
        p += [label(x + 96, 338, words[0], size=19, bold=False), label(x + 96, 364, words[1], size=19, bold=False)]
    p += foot("Some people cannot tell all colours apart", y=414, col=AMBER)
    return p


def groups_or_number():
    p = title("Is the third column a group or a number?")
    p += [box(16, 58, 296, 340, WHITE), box(328, 58, 296, 340, WHITE), label(164, 88, "a group: dry or wet", size=21), label(476, 88, "a number: how much rain", size=21)]
    p += [corner(44, 108, 246, 190), corner(356, 108, 180, 190)]
    p += dots(50, 112, 236, 180, DRY, CHOCOLATE, r=6, **RANGE) + crosses(50, 112, 236, 180, WET, NAVY, r=6, **RANGE)
    p += [f'<circle cx="92" cy="334" r="7" fill="{CHOCOLATE[0]}"/>', label(108, 341, "Dry", size=20, anchor="start"), *crosses(180, 334, 1, 0, [(0, 0)], NAVY, (0, 1), (0, 1), r=7), label(196, 341, "Wet", size=20, anchor="start")]
    scale = ["#fde725", "#a0da39", "#4ac16d", "#1fa187", "#277f8e", "#365c8d", "#46327e", "#440154"]   # viridis, as in the chart
    for (a, b), c in zip(WET, (0, 3, 1, 5, 2, 7, 4, 6)):
        p += dots(360, 112, 172, 180, [(a, b)], (scale[c], "#64748b"), r=8, **RANGE)
    for k, c in enumerate(scale):
        p.append(f'<rect x="556" y="{274 - k * 23.75:.2f}" width="22" height="24" fill="{c}"/>')
    p += [label(584, 298, "0", size=17, anchor="start", bold=False), label(584, 122, "35", size=17, anchor="start", bold=False), label(540, 341, "a colour bar, in mm", size=19, anchor="end", bold=False)]
    p += [label(164, 380, "label= and ax.legend()", size=18, mono=True, bold=False), label(476, 380, "c= and fig.colorbar()", size=18, mono=True, bold=False)]
    p += foot("Groups: a legend. A number: a colour bar", y=414, col=GREEN)
    return p


def axs_and_names():
    p = title("Four charts, one by one")
    p += code(16, 58, 290, [("plt.subplots(2, 2)", NAME)], size=20, h=44)
    for k in range(4):
        x, y = 16 + k % 2 * 149, 116 + k // 2 * 146
        p += [box(x, y, 141, 136, BLUE), label(x + 70, y + 32, f"axs[{k // 2}, {k % 2}]", size=20, mono=True, fill=BLUE[1]), corner(x + 20, y + 48, 102, 70)]
        p += follow(x + 26, y + 54, 92, 58, FOUR[k], BLUE, lo=0, hi=660, sw=3)
    p += code(334, 58, 290, [("zip(axs.flat, names)", NAME)], size=20, h=44)
    for k, name in enumerate(("Beach", "Castle", "Lighthouse", "Market")):
        y = 120 + k * 71
        p += cell(334, y, 120, 54, BLUE, f"axs[{k // 2}, {k % 2}]", size=18) + [rule(f"M454 {y + 27}H486")] + cell(486, y, 138, 54, AMBER, name, size=20, mono=False)
    p += foot("The loop takes one pair each time", y=414, col=GREEN)
    return p


def same_scale():
    p = title("Own scales, or the same scale?")
    for y, head, tops, col in ((56, "own scales", ("1,500", "250"), RED), (238, "sharey=True", ("1,500", "1,500"), GREEN)):
        p += [box(16, y, 608, 172, col), label(36, y + 30, head, size=20, anchor="start", mono=head != "own scales", fill=col[1])]
        for k, (vals, name, top) in enumerate(zip((HARBOUR, HOSPITAL), ("Harbour", "Hospital"), tops)):
            x = 36 + k * 296
            p += [box(x, y + 40, 276, 122, WHITE, rx=6, sw=2), corner(x + 64, y + 50, 200, 98), label(x + 58, y + 64, top, size=17, anchor="end", bold=False), label(x + 58, y + 152, "0", size=17, anchor="end", bold=False)]
            p += follow(x + 70, y + 52, 188, 94, vals, BLUE, lo=0, hi=float(top.replace(",", "")), sw=4)
            p.append(label(x + 166, y + 138, name, size=19) if not (k and col == GREEN) else label(x + 166, y + 100, name, size=19))
    p += foot("With one scale, you can compare them", y=422, col=GREEN)
    return p


def contrast():
    p = title("Can you see it on white?")
    for k, (name, c, n, words, ok) in enumerate((("yellow", "#ffff00", "1.1", "too pale", 0), ("silver", "#c0c0c0", "1.8", "too pale", 0), ("grey", "#808080", "3.9", "bars, lines, dots", 1), ("navy", "#000080", "16.0", "text too", 1))):
        y = 62 + k * 87
        p += [box(16, y, 608, 76, WHITE), f'<rect x="36" y="{y + 16}" width="200" height="22" fill="{c}"/>', f'<path d="M36 {y + 56}H236" stroke="{c}" stroke-width="4"/>']
        p += [label(256, y + 46, name, size=22, anchor="start"), label(386, y + 47, n, size=25, fill=(GREEN if ok else RED)[1])]
        p.append(label(604, y + 46, words, size=20, anchor="end", bold=False))
    p += foot("3 for bars, lines and dots. 4.5 for text", y=414, col=AMBER)
    return p


def cut_axis():
    p = title("The same two numbers")
    for x, lo, hi, col, low, words in ((16, 5400, 5900, RED, "5,400", "looks 4.4 times as tall"), (328, 0, 6200, GREEN, "0", "5.7 percent more")):
        p += [box(x, 58, 296, 346, WHITE), label(x + 160, 90, words, size=20, fill=col[1]), corner(x + 66, 106, 214, 244)]
        for k, (v, year) in enumerate(((5493, "2025"), (5808, "2026"))):
            h = 236 * (v - lo) / (hi - lo)
            bx = x + 88 + k * 98
            p += [f'<rect x="{bx}" y="{350 - h:.1f}" width="76" height="{h:.1f}" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="3"/>', label(bx + 38, 378, year, size=20)]
            p.append(label(bx + 38, 350 - h + (26 if h > 60 else -10), f"{v:,}", size=20))
        p.append(label(x + 58, 356, low, size=18, anchor="end"))
    p += foot("Bars start at zero", y=418, col=AMBER)
    return p


def charts_as_functions():
    p = title("One function for each chart")
    for k, (name, col) in enumerate((("line", BLUE), ("bars", AMBER))):
        y = 76 + k * 166
        p += [box(16, y, 236, 138, col), *code(30, y + 14, 208, [("def ", PUN), (name, NAME), ("(ax):", PUN)], size=21, h=42), label(134, y + 86, "draws one chart", size=20, bold=False), label(134, y + 114, "on ax", size=20, bold=False)]
        p += [arrow(f"M258 {y + 69}H406"), label(330, y + 54, f"{name}(axs[{k}])", size=19, mono=True)]
    p += [box(412, 60, 212, 340, WHITE), box(426, 76, 184, 138, BLUE, rx=6, sw=2), box(426, 242, 184, 138, AMBER, rx=6, sw=2)]
    p += [corner(448, 92, 146, 104), *follow(456, 98, 130, 90, [2, 5, 4], BLUE, lo=0, hi=5.4, sw=5)]
    p += [corner(448, 258, 146, 104), f'<rect x="449" y="270" width="128" height="32" fill="{AMBER[1]}"/>', f'<rect x="449" y="318" width="56" height="32" fill="{AMBER[1]}"/>']
    p += foot("Draw it alone first, then on the page", y=416, col=GREEN)
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    pic.rect(18, 24, 210, 236, sp.WHITE, 10, 3)
    for k, w in enumerate((160, 92, 84, 72, 50)):
        pic.rect(38, 46 + k * 40, w, 28, sp.BLUE if k else ("#1d4ed8", "#1d4ed8"), 3, 2)
    pic.line("M38 36V250", arrow=False)
    pic.rect(252, 24, 210, 236, sp.WHITE, 10, 3)
    pic.line("M274 42V240H446", arrow=False)
    for x, y in ((292, 196), (316, 170), (338, 162), (360, 128), (388, 112), (412, 82), (434, 64)):
        pic.circle(x, y, 8, sp.AMBER, 3)
    for x, y in ((304, 222), (334, 208), (366, 186), (396, 170), (428, 142)):
        pic.path(f"M{x - 7} {y - 7}l14 14m0 -14l-14 14", stroke=sp.PURPLE[1], sw=5)
    pic.path("M284 222L440 86", stroke=sp.LINE, sw=4)
    bar(pic, "bars, lines, dots, colour")
    return pic.svg()


DIAGRAMS = {"figure-and-axes": figure_and_axes, "zero-or-not": zero_or_not, "which-chart": which_chart, "edge-of-a-bin": edge_of_a_bin,
            "colour-and-shape": colour_and_shape, "groups-or-number": groups_or_number, "axs-and-names": axs_and_names, "same-scale": same_scale,
            "contrast": contrast, "cut-axis": cut_axis, "charts-as-functions": charts_as_functions}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
