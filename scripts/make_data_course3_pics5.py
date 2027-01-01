"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 5 "Explore the Data",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics5.py
Same look and helpers as Sections 1 to 4 (scripts/make_data_course3_pics.py to pics4.py). Values are those of the files of
files/data-course-3/, or small made-up examples. ALT holds the alt text of each picture. Never edit the SVGs by hand."""
from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, text, box, title, foot, columns, dots
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics2 import code
from make_sql_diagrams import svg, grid, NAME, STR, PUN
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-5-explore-the-data"

ALT = {
    "guess-then-check": "A loop with four steps. 1, write a question. 2, write your guess. 3, run the code. 4, compare the result with your guess. "
                        "Then a new question starts the loop again.",
    "split-vanishes": "Two bar drawings of the mean trip in minutes. For all riders, weekdays have 24.6 and the weekend 28.0. "
                      "Split by rider, members have 15.3 on weekdays and 15.3 at the weekend, and visitors 41.6 and 41.8. "
                      "Inside each group the difference is gone.",
    "minutes-shape": "How the 99,500 trips with minutes are spread, in steps of 10 minutes: 14,490, then 38,984, 17,605, 11,324, 7,485, 4,536, 2,418, "
                     "and 2,658 trips longer than 70 minutes. There are many short trips and a few long ones. About 90 percent take from 8 to 61 minutes.",
    "cut-edges": "pd.cut with the edges 0, 15, 30, 60 and 1500 makes four groups. A trip of exactly 15 minutes goes into the left group, over 0 and up to 15. "
                 "A trip of 16 minutes goes into the next one. A trip longer than the last edge becomes empty, without a warning.",
    "counts-to-shares": "A crosstab of stations and riders, then the same table with shares. Counts: Harbour has 9,758 member and 12,084 visitor trips, "
                        "Hospital 4,302 and 342. With normalize=\"index\", each row adds up to 1: Harbour 0.45 and 0.55, Hospital 0.93 and 0.07.",
    "r-within-groups": "Two drawings of the typical trip length of a day against the temperature, for some of the days. With all riders together, "
                       "the typical trip is longer on warm days, and r is 0.77. With members and visitors apart, both rows of dots stay flat: "
                       "r is -0.09 for members and -0.07 for visitors.",
    "empty-days": "Lighthouse in April 2026, counted in two ways. groupby goes from 12 April, with 11 trips, straight to 25 May, with 16 trips: "
                  "the closed days are left out. resample also lists 13 April and 14 April, with 0 trips.",
    "rolling-window": "A window of three rows moves down the numbers 4, 8, 6, 10, 2 and 12. The first two results are empty. "
                      "Then come the means 6, 8, 6 and 8.",
    "fence-or-list": "Two ways to look for odd trips. The fence at 63 minutes marks 4,184 trips, mostly normal long rides. The sorted list shows 14 trips "
                     "from 1,215 to 1,433 minutes, then a big gap, and the next trip takes 274 minutes.",
    "finding-parts": "A finding sentence with its parts marked. What you saw: visitors take a bigger part of the trips at the weekend. "
                     "How big it is: 48 percent. What you compare it with: 35 percent on weekdays. Then one thing that you do not know: why.",
    COVER: "A small drawing of columns with one very tall column under a magnifying glass. Beside it is a page with lines of writing and a tick. "
           "resample, crosstab and corr.",
}


def guess_then_check():
    p = title("Guess first, then check")
    for x, y, col, a, b in ((24, 66, BLUE, "1. Question", "Do weekend trips take longer?"), (356, 66, AMBER, "2. Guess", "I think they are longer."),
                            (356, 300, GREEN, "3. Run the code", "Get the numbers."), (24, 300, RED, "4. Compare", "Was the guess right?")):
        p += [box(x, y, 260, 104, col), label(x + 130, y + 40, a, size=23, fill=col[1]), label(x + 130, y + 78, b, size=17, bold=False)]
    p += [arrow("M296 118H344"), arrow("M486 182V288"), arrow("M344 352H296"), arrow("M154 288V182")]
    p += [label(320, 228, "then a new", size=20, bold=False), label(320, 256, "question", size=20, bold=False)]
    p += foot("Write the guess before you run the code", y=420)
    return p


def split_vanishes():
    p = title("Split, and the difference goes")

    def pair(x, values, col, head):
        out = [label(x + 62, 112, head, size=19)] if head else []
        for k, (v, name) in enumerate(zip(values, ("Mon-Fri", "Sat-Sun"))):
            h = v * 5.0
            bx = x + k * 66
            out += [f'<rect x="{bx}" y="{360 - h:.1f}" width="56" height="{h:.1f}" fill="{col[0]}" stroke="{col[1]}" stroke-width="2"/>',
                    label(bx + 28, 352 - h, f"{v:.1f}", size=19), label(bx + 28 + (3 if k else -3), 384, name, size=17, bold=False)]
        return out + [rule(f"M{x - 6} 360H{x + 128}")]
    p += [box(12, 58, 196, 340, WHITE), box(220, 58, 408, 340, WHITE)]
    p.append(label(110, 82, "all riders", size=21))
    p.append(label(424, 82, "split by rider", size=21))
    p += pair(48, (24.6, 28.0), GREY, "")
    p += pair(260, (15.3, 15.3), BLUE, "Members")
    p += pair(460, (41.6, 41.8), AMBER, "Visitors")
    p += foot("Same in each group: the gap was a mix", y=420, col=GREEN)
    return p


def minutes_shape():
    p = title("The shape of the minutes")
    values = [14490, 38984, 17605, 11324, 7485, 4536, 2418, 2658]
    p += columns(40, 112, 560, 240, values, BLUE, gap=4, marks={7: AMBER})
    for k, v in enumerate(values):
        p.append(label(75 + k * 70, 344 - 240 * v / 38984, f"{v:,}", size=17))
    for k, s in enumerate(("10", "20", "30", "40", "50", "60", "70", "more")):
        p.append(label(75 + k * 70, 376, s, size=17, bold=False))
    p.append(label(320, 400, "minutes, up to", size=17, bold=False))
    p += [label(236, 118, "many short trips", size=20, anchor="start"), label(484, 250, "a few long ones", size=20)]
    p += [arrow("M484 262L530 318")]
    p += foot("About 90% take 8 to 61 minutes", y=416, col=GREEN)
    return p


def cut_edges():
    p = title("Where do the edges belong?")
    p += code(80, 60, 480, [("pd.cut(m, [0, 15, 30, 60, 1500])", NAME)], size=21, h=48)
    for x, col, name in ((20, BLUE, "(0, 15]"), (170, AMBER, "(15, 30]"), (320, GREEN, "(30, 60]"), (470, GREY, "(60, 1500]")):
        p += cell(x, 196, 150, 60, col, name, size=21)
    for x, s in ((20, "0"), (170, "15"), (320, "30"), (470, "60"), (620, "1500")):
        p.append(label(x, 282, s, size=20, anchor="end" if s == "1500" else "start" if s == "0" else "middle"))
    p += [label(104, 138, "15 minutes", size=19), arrow("M134 150L156 186"), label(264, 138, "16 minutes", size=19), arrow("M250 150L232 186")]
    p.append(label(320, 326, "( means: the edge is not inside", size=20, bold=False))
    p.append(label(320, 356, "] means: the edge is inside", size=20, bold=False))
    p += foot("Past the last edge: empty, no warning", y=400, col=RED)
    return p


def counts_to_shares():
    p = title("From counts to shares")
    p.append(label(320, 74, "counts", size=20))
    p += grid(130, 86, ["station", "Member", "Visitor"], [["Harbour", "9,758", "12,084"], ["Hospital", "4,302", "342"]], [150, 110, 120], size=19, rh=38)
    p += [arrow("M320 212V246")]
    p += code(150, 254, 340, [("normalize=", NAME), ('"index"', STR)], size=21, h=44)
    p += grid(130, 312, ["station", "Member", "Visitor"], [["Harbour", "0.45", "0.55"], ["Hospital", "0.93", "0.07"]], [150, 110, 120], size=19, rh=38,
              hl={(0, 1): BLUE, (0, 2): BLUE, (1, 1): BLUE, (1, 2): BLUE})
    p.append(label(320, 456, "Each row adds up to 1", size=20))
    return p


# For every twelfth day of trips.csv: highest temperature, median minutes of all riders, of members, of visitors
DAYS = [(5, 19, 15.5, 35), (3, 16, 15, 30), (-1, 14, 13, 40.5), (5, 18, 14.5, 38), (8, 16, 14, 41), (4, 16, 15, 45.5), (9, 17, 14, 38), (12, 20, 14, 37),
        (14, 18, 14.5, 40.5), (13, 19, 16, 36.5), (12, 24, 14, 35), (16, 18, 13, 40), (18, 18, 13, 36), (16, 18, 14, 38), (23, 30.5, 14, 41), (23, 21, 15, 40),
        (27, 24, 13, 36), (21, 24, 15, 37.5), (19, 20, 14, 39), (25, 22, 13, 38), (17, 20, 15, 38.5), (17, 21.5, 14, 39), (17, 16.5, 14, 39), (17, 18, 14, 39),
        (13, 22, 14, 35), (11, 16, 14, 34), (12, 15, 13, 39), (9, 17, 15, 35.5), (8, 21, 14, 40.5), (5, 15, 14, 41.5), (3, 15, 14, 32), (3, 16.5, 14, 40),
        (8, 17, 16, 44), (7, 16.5, 14, 39), (3, 15, 14, 43), (0, 17, 15, 42), (7, 17.5, 15, 42), (6, 16, 14, 33), (9, 21, 14, 37.5), (9, 17, 15, 42),
        (16, 20, 14, 39), (14, 17, 13, 38), (20, 26, 15, 37), (16, 21, 14, 42), (22, 24.5, 13, 38), (24, 27, 14, 35.5), (23, 22, 14, 37.5), (23, 21, 13, 39.5),
        (20, 19, 13, 40), (24, 31, 15, 39), (20, 19, 13.5, 39.5), (21, 23, 13, 41.5), (19, 22, 14, 36), (16, 20, 14, 39), (14, 18, 14, 38), (15, 19, 14, 39.5),
        (14, 21, 13.5, 42), (8, 16.5, 14, 43)]


def r_within_groups():
    p = title("Strong together, flat apart")
    for x, head in ((16, "all riders"), (328, "split by rider")):
        p += [box(x, 58, 296, 348, WHITE), label(x + 148, 86, head, size=21), f'<path d="M{x + 30} 104V344H{x + 282}" fill="none" stroke="{LINE}" stroke-width="2"/>',
              label(x + 156, 368, "warmer day →", size=17, bold=False)]
        p.append(f'<text x="{x + 22}" y="224" font-size="17" text-anchor="middle" fill="{LINE}" transform="rotate(-90 {x + 22} 224)">typical minutes</text>')
    at = dict(xr=(-3, 29), yr=(5, 50))
    p += dots(48, 104, 250, 240, [(t, a) for t, a, _, _ in DAYS], GREY, **at)
    p += dots(360, 104, 250, 240, [(t, m) for t, _, m, _ in DAYS], BLUE, **at)
    p += dots(360, 104, 250, 240, [(t, v) for t, _, _, v in DAYS], AMBER, **at)
    p += [label(104, 132, "r = 0.77", size=21), label(486, 258, "Visitors, r = -0.07", size=18, fill=AMBER[1]),
          label(486, 334, "Members, r = -0.09", size=18, fill=BLUE[1])]
    p += foot("Warm days bring more visitors", y=420, col=GREEN)
    return p


def empty_days():
    p = title("What about a day with no trips?")
    p += code(24, 62, 280, [('groupby("trip_date")', NAME)], size=19, h=46)
    p += code(336, 62, 280, [('resample("D")', NAME)], size=19, h=46)
    p += grid(44, 124, ["date", "trips"], [["11 April", 8], ["12 April", 11], ["25 May", 16]], [140, 100], size=19, rh=40, hl={(2, 0): AMBER})
    p += grid(356, 124, ["date", "trips"], [["11 April", 8], ["12 April", 11], ["13 April", 0], ["14 April", 0], ["...", "..."], ["25 May", 16]], [140, 100],
              size=19, rh=34, hl={(2, 1): RED, (3, 1): RED})
    p += [label(164, 320, "13 April to 24 May", size=19), label(164, 348, "are not in the list", size=19)]
    p.append(label(476, 390, "closed days show 0", size=19))
    p += foot("Lighthouse was closed for 42 days", y=412, col=GREEN)
    return p


def rolling_window():
    p = title("A window that moves down")
    values, means = [4, 8, 6, 10, 2, 12], ["NaN", "NaN", "6.0", "8.0", "6.0", "8.0"]
    p += [label(126, 82, "values", size=20), label(520, 82, "mean of 3", size=20)]
    for k, (v, m) in enumerate(zip(values, means)):
        y = 96 + k * 50
        p += cell(86, y, 80, 42, WHITE, v, size=22) + cell(480, y, 80, 42, AMBER if k == 3 else GREY if m == "NaN" else WHITE, m, size=21)
    p.append(f'<rect x="76" y="142" width="100" height="150" rx="10" fill="none" stroke="{AMBER[1]}" stroke-width="5"/>')
    p += [arrow("M188 267H468"), label(328, 252, "(8 + 6 + 10) / 3 = 8", size=20)]
    p += [label(328, 118, "the first two have", size=18, bold=False), label(328, 142, "not enough rows", size=18, bold=False)]
    p += [label(328, 320, "then the window", size=18, bold=False), label(328, 344, "moves down one row", size=18, bold=False)]
    p += foot("day.rolling(3).mean()", y=412, col=GREEN)
    return p


def fence_or_list():
    p = title("Fence, or sorted list?")
    p += [box(16, 58, 608, 152, WHITE), label(36, 88, "The fence", size=21, anchor="start"), rule("M40 160H600")]
    p += [f'<path d="M190 118V178" stroke="{RED[1]}" stroke-width="5"/>', label(190, 200, "fence: 63 minutes", size=18)]
    p += [f'<circle cx="{x}" cy="160" r="7" fill="{GREY[0]}" stroke="{GREY[1]}" stroke-width="2"/>' for x in (52, 70, 88, 106, 124, 142, 160)]
    p += [f'<circle cx="{x}" cy="160" r="7" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="2"/>' for x in range(212, 372, 17)]
    p.append(label(420, 120, "4,184 trips marked", size=20))
    p.append(label(420, 145, "mostly normal rides", size=18, bold=False))
    p += [box(16, 222, 608, 186, WHITE), label(36, 252, "The sorted list, biggest first", size=21, anchor="start")]
    for k, v in enumerate(("1,433", "1,405", "...", "1,215")):
        p += cell(40 + k * 82, 270, 74, 44, WHITE if v == "..." else RED, v, size=20)
    for k, v in enumerate(("274", "187", "185")):
        p += cell(404 + k * 70, 270, 62, 44, WHITE, v, size=20)
    p += [label(201, 342, "14 trips", size=20), label(506, 342, "then normal long trips", size=18, bold=False)]
    p += [arrow("M388 348V322"), label(388, 376, "a big gap", size=20)]
    p += foot("Sort, and look at the top", y=420, col=GREEN)
    return p


def finding_parts():
    p = title("The parts of a finding")
    p += [box(16, 60, 608, 180, WHITE)]
    for y, col, words in ((76, BLUE, "Visitors take more of the weekend trips:"), (128, AMBER, "48% of them,"), (180, GREEN, "but only 35% of the weekday trips.")):
        p += [box(32, y, 576, 44, col, rx=8, sw=2), label(320, y + 29, words, size=20)]
    for y, col, words in ((256, BLUE, "what you saw"), (300, AMBER, "how big it is"), (344, GREEN, "what you compared it with")):
        p += [box(110, y, 36, 30, col, rx=6, sw=2), label(164, y + 22, words, size=20, anchor="start")]
    p += foot("And say what you do not know: why?", y=412, col=GREY)
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    for k, h in enumerate((60, 84, 70, 190, 66)):
        pic.rect(30 + k * 44, 250 - h, 32, h, sp.RED if k == 3 else sp.BLUE, 4, 2)
    pic.line("M20 250H254", arrow=False)
    pic.circle(178, 98, 50, ("none", sp.LINE), 8)
    pic.path("M214 134L258 178", stroke=sp.LINE, sw=14)
    pic.rect(292, 44, 166, 206, sp.WHITE, 10, 3)
    for k, w in enumerate((126, 110, 130, 92)):
        pic.path(f"M312 {84 + k * 32}h{w}", stroke=sp.LINE, sw=7)
    pic.tick(430, 220, 18)
    bar(pic, "resample, crosstab, corr")
    return pic.svg()


DIAGRAMS = {"guess-then-check": guess_then_check, "split-vanishes": split_vanishes, "minutes-shape": minutes_shape, "cut-edges": cut_edges,
            "counts-to-shares": counts_to_shares, "r-within-groups": r_within_groups, "empty-days": empty_days, "rolling-window": rolling_window,
            "fence-or-list": fence_or_list, "finding-parts": finding_parts}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
