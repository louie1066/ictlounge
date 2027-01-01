"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 4 "Group, Join and Reshape",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics4.py
Same look and helpers as Sections 1 to 3 (scripts/make_data_course3_pics.py, pics2.py, pics3.py). Values are those of the files of
files/data-course-3/, or small made-up examples. ALT holds the alt text of each picture. Never edit the SVGs by hand."""
from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, text, box, title, foot
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics2 import code
from make_data_course3_pics3 import cross, tick
from make_sql_diagrams import svg, grid, NAME, STR, PUN
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-4-group-join-and-reshape"

ALT = {
    "groupby-split": "Groupby in three steps, with a small example. A table of five trips has the columns rider and min: Member 10, Visitor 40, Member 14, "
                     "Visitor 30 and Member 12. Step 1, split: the rows go into a Member group with 10, 14 and 12, and a Visitor group with 40 and 30. "
                     "Step 2, work out: the mean of each group is 12 and 35. Step 3, put together: one row for each group.",
    "size-and-count": "size and count on the member trips. A small group of four rows has the minutes 12, 9, an empty value and 15. "
                      "size counts all the rows and gives 4. count of the minutes leaves out the empty value and gives 3. "
                      "In trips.csv, size gives 61,396 member trips and count gives 61,086.",
    "named-summary": "A named summary in agg has three parts. In top=(\"minutes\", \"max\"), top is your name for the new column, "
                     "\"minutes\" is the old column and \"max\" is the tool. The result is a table with the group, station, "
                     "and a new column called top.",
    "merge-by-key": "A merge on bike_id. The bikes table has bike 1 Red and bike 2 Blue. The repairs table has bike 2 Chain, bike 1 Brakes "
                    "and bike 2 Lights. After bikes.merge(repairs, on=\"bike_id\"), each repair stands next to the colour of its bike: "
                    "1 Red Brakes, 2 Blue Chain and 2 Blue Lights. Bike 1 is there once and bike 2 twice.",
    "inner-or-left": "Two kinds of merge. Bikes 74, 75 and 76 are on the left, and only bikes 74 and 76 have a repair. "
                     "A normal merge keeps bikes 74 and 76. With how=\"left\", bike 75 stays too, and its repair is NaN.",
    "rows-multiply": "A list with a repeat makes rows multiply. The trips table has one trip from Harbour. The docks list has two rows for Harbour, "
                     "with 44 and with 52 docks. After the merge, the one trip is there twice, once with 44 and once with 52.",
    "merge-marks": "With indicator=True, the column _merge says where each row comes from. Station names on the left are Harbour and Station Road, "
                   "and on the right Harbour and Station road. Harbour is in both. Station Road is left_only and Station road is right_only, "
                   "because the capital letter is different.",
    "pivot-shape": "A pivot table turns a long list into a grid. The list has the columns day and rider, with one row for each trip. "
                   "index=\"day\" makes the rows of the grid and columns=\"rider\" makes its columns. In each box is the count of trips: "
                   "Sunday, 6608 members and 6040 visitors, and Monday, 9457 members and 5346 visitors.",
    "wide-and-tidy": "A wide table becomes a tidy table with melt. The wide table has one row for each station and the columns June, July and August. "
                     "The tidy table has the columns station, month and target, with one row for each station and month. "
                     "For Harbour: June 1200, July 1300 and August 1400.",
    "melt-counts": "Rows times month columns gives the new number of rows. 10 stations and 3 months are shown as a grid of 10 by 3 boxes. "
                   "10 times 3 gives 30 rows in the tidy table.",
    COVER: "A table with rows of two colours is split into two small groups, which are then joined into one new table with a tick. "
           "groupby, merge and melt.",
}


def groupby_split():
    p = title("Split, work out, put together")
    p.append(label(92, 74, "1. split", size=20))
    colour = {"Member": BLUE, "Visitor": AMBER}
    rows = [("Member", 10), ("Visitor", 40), ("Member", 14), ("Visitor", 30), ("Member", 12)]
    p += grid(14, 90, ["rider", "min"], [list(r) for r in rows], [100, 56], size=18, rh=36,
              hl={(r, 0): colour[w] for r, (w, _) in enumerate(rows)})
    for y, name, values, mean in ((90, "Member", (10, 14, 12), 12), (268, "Visitor", (40, 30), 35)):
        col = colour[name]
        p += [box(230, y, 180, 130, col), label(320, y + 30, name, size=20, fill=col[1])]
        for k, v in enumerate(values):
            p += cell(230 + (180 - len(values) * 52) / 2 + k * 52 + 3, y + 52, 46, 46, WHITE, v, size=20)
        p += [label(320, y + 122, "a group", size=17, bold=False), arrow(f"M414 {y + 65}H466"), *cell(470, y + 40, 150, 50, col, f"mean {mean}", size=20)]
    p += [arrow("M174 160L226 150"), arrow("M174 230L226 310")]
    p += [label(440, 74, "2. work out", size=20), label(545, 222, "3. one row", size=19), label(545, 248, "for each group", size=19)]
    p += foot("g = df.groupby(\"rider\")", y=428, col=GREEN, size=21)
    return p


def size_and_count():
    p = title("size or count?")
    p.append(label(320, 76, "One group: four member trips", size=21, bold=False))
    for k, v in enumerate((12, 9, "NaN", 15)):
        p += cell(132 + k * 96, 92, 84, 54, RED if v == "NaN" else WHITE, v, size=22)
    p += [arrow("M260 154L190 190"), arrow("M380 154L450 190")]
    for x, col, cmd, n, words in ((16, BLUE, "g.size()", 4, "counts every row"), (328, AMBER, 'g["minutes"].count()', 3, "leaves out the gap")):
        p += [box(x, 196, 296, 190, col), *code(x + 18, 210, 260, [(cmd, NAME)], size=19, h=44),
              label(x + 148, 320, n, size=48), label(x + 148, 362, words, size=20, bold=False)]
    p += foot("In trips.csv: 61,396 rows, 61,086 minutes", y=404, col=GREEN, size=20)
    return p


def named_summary():
    p = title("Your name, the column, the tool")
    p += code(100, 70, 440, [("top=(", NAME), ('"minutes"', STR), (", ", PUN), ('"max"', STR), (")", NAME)], size=26, h=62)
    for x, tx, col, a, b in ((112, 210, GREEN, "your name for", "the new column"), (320, 312, BLUE, "the old", "column"), (528, 448, AMBER, "the tool", "")):
        p += [arrow(f"M{x} 196L{tx} 140"), box(x - 96, 200, 192, 78, col), label(x, 232 if b else 246, a, size=19), label(x, 260, b, size=19)]
    p += [arrow("M320 288V316")]
    p += grid(170, 320, ["station", "top"], [["Harbour", 274], ["Market", 1433]], [180, 120], size=20, rh=40, hl={(-1, 1): GREEN})
    p.append(label(320, 466, "g.agg(...) gives one row for each group", size=18, bold=False))
    return p


def merge_by_key():
    p = title("merge puts the same key side by side")
    p.append(label(150, 78, "bikes", size=20, mono=True))
    p += grid(54, 90, ["bike_id", "colour"], [[1, "Red"], [2, "Blue"]], [104, 86], size=19, rh=36, hl={(0, 0): GREEN, (1, 0): AMBER})
    p.append(label(478, 78, "repairs", size=20, mono=True))
    p += grid(382, 90, ["bike_id", "problem"], [[2, "Chain"], [1, "Brakes"], [2, "Lights"]], [104, 100], size=19, rh=36,
              hl={(0, 0): AMBER, (1, 0): GREEN, (2, 0): AMBER})
    p += [arrow("M150 204L250 268"), arrow("M476 240L400 268")]
    p += code(80, 272, 480, [("bikes.merge(repairs, on=", NAME), ('"bike_id"', STR), (")", NAME)], size=20, h=44)
    p += grid(140, 326, ["bike_id", "colour", "problem"], [[1, "Red", "Brakes"], [2, "Blue", "Chain"], [2, "Blue", "Lights"]], [120, 120, 120],
              size=19, rh=34, hl={(0, 0): GREEN, (1, 0): AMBER, (2, 0): AMBER})
    return p


def inner_or_left():
    p = title("Which bikes stay?")
    p.append(label(320, 76, "Bike 75 never had a repair", size=21, bold=False))
    p += grid(110, 112, ["bike_id"], [[74], [75], [76]], [112], size=19, rh=28, hl={(1, 0): RED})
    p += grid(368, 112, ["bike_id", "problem"], [[74, "Chain"], [76, "Brakes"]], [112, 100], size=19, rh=28)
    p += [label(166, 104, "bikes", size=18, mono=True), label(474, 104, "repairs", size=18, mono=True)]
    for x, col, cmd, rows, under in ((16, BLUE, "a normal merge", [[74, "Chain"], [76, "Brakes"]], "bike 75 is gone"),
                                     (328, GREEN, 'how="left"', [[74, "Chain"], [75, "NaN"], [76, "Brakes"]], "bike 75 stays")):
        p += [box(x, 236, 296, 232, col), label(x + 148, 266, cmd, size=20, mono=cmd.startswith("how"))]
        p += grid(x + 45, 280, ["bike_id", "problem"], rows, [106, 100], size=19, rh=34, hl={(1, 1): AMBER} if len(rows) == 3 else None)
        p.append(label(x + 148, 452, under, size=19, bold=False))
    return p


def rows_multiply():
    p = title("A repeat makes rows multiply")
    p.append(label(150, 80, "trips", size=20, mono=True))
    p += grid(40, 92, ["trip", "station"], [[7, "Harbour"]], [80, 140], size=19, rh=40)
    p.append(label(480, 80, "docks", size=20, mono=True))
    p += grid(370, 92, ["station", "docks"], [["Harbour", 44], ["Harbour", 52]], [140, 80], size=19, rh=40, hl={(0, 0): RED, (1, 0): RED})
    p += [arrow("M160 180L260 250"), arrow("M470 220L390 250")]
    p += code(150, 252, 340, [("trips.merge(docks, on=", NAME), ('"station"', STR), (")", NAME)], size=16, h=40)
    p += grid(170, 304, ["trip", "station", "docks"], [[7, "Harbour", 44], [7, "Harbour", 52]], [70, 150, 80], size=19, rh=34, hl={(0, 0): AMBER, (1, 0): AMBER})
    p += foot("1 trip became 2. No error!", y=420, col=RED, size=23)
    return p


def merge_marks():
    p = title("Where does each row come from?")
    p.append(label(150, 78, "left table", size=20))
    p += grid(60, 90, ["station"], [["Harbour"], ["Station Road"]], [180], size=19, rh=38, hl={(1, 0): AMBER})
    p.append(label(490, 78, "right table", size=20))
    p += grid(400, 90, ["station"], [["Harbour"], ["Station road"]], [180], size=19, rh=38, hl={(1, 0): AMBER})
    p += [arrow("M160 210L240 256"), arrow("M480 210L400 256")]
    p += code(170, 258, 300, [("indicator=", NAME), ("True", PUN)], size=20, h=42)
    p += grid(130, 312, ["station", "_merge"], [["Harbour", "both"], ["Station Road", "left_only"], ["Station road", "right_only"]], [200, 180],
              size=19, rh=36, hl={(0, 1): GREEN, (1, 1): AMBER, (2, 1): AMBER})
    return p


def pivot_shape():
    p = title("From a long list to a grid")
    p.append(label(122, 76, "one row for each trip", size=18, bold=False))
    p += grid(36, 88, ["day", "rider"], [["Sunday", "Member"], ["Monday", "Visitor"], ["Sunday", "Member"], ["Monday", "Member"], ["...", "..."]],
              [90, 90], size=17, rh=34, hl={**{(r, 0): BLUE for r in (0, 2)}, **{(r, 1): AMBER for r in (1,)}})
    p += [arrow("M222 190H286"), label(254, 172, "pivot", size=18)]
    p.append(label(466, 100, 'columns="rider"', size=19, mono=True))
    p += [arrow("M466 110V134")]
    p += grid(304, 140, ["day", "Member", "Visitor"], [["Sunday", 6608, 6040], ["Monday", 9457, 5346]], [116, 104, 104], size=18, rh=44,
              hl={(0, 0): BLUE, (1, 0): BLUE, (-1, 1): AMBER, (-1, 2): AMBER})
    p += [arrow("M362 302V278"), label(362, 326, 'index="day"', size=19, mono=True)]
    p += code(300, 352, 332, [("aggfunc=", NAME), ('"count"', STR)], size=20, h=44)
    p.append(label(466, 424, "what goes in each box", size=18, bold=False))
    return p


def wide_and_tidy():
    p = title("Wide or tidy?")
    p.append(label(320, 74, "wide: one column for each month", size=20))
    p += grid(100, 86, ["station", "June", "July", "August"], [["Harbour", 1200, 1300, 1400], ["Castle", 500, 600, 600]], [140, 100, 100, 100],
              size=18, rh=34, hl={(0, 1): BLUE, (0, 2): AMBER, (0, 3): GREEN})
    p += [arrow("M320 196V250"), label(342, 228, "melt", size=20, mono=True, anchor="start")]
    p.append(label(320, 276, "tidy: one row for each record", size=20))
    p += grid(130, 288, ["station", "month", "target"], [["Harbour", "June", 1200], ["Harbour", "July", 1300], ["Harbour", "August", 1400], ["Castle", "June", 500]],
              [160, 120, 100], size=18, rh=34, hl={(0, 2): BLUE, (1, 2): AMBER, (2, 2): GREEN})
    return p


def melt_counts():
    p = title("How many rows after melt?")
    p.append(label(200, 80, "10 stations", size=21))
    for c, (name, col) in enumerate((("June", BLUE), ("July", AMBER), ("August", GREEN))):
        x = 92 + c * 76
        p.append(label(x + 34, 112, name, size=18))
        for r in range(10):
            p.append(box(x, 122 + r * 30, 68, 26, col, rx=4, sw=2))
    p += [label(48, 270, "10", size=24), label(200, 448, "3 months", size=21)]
    p += [arrow("M330 270H402"), box(412, 190, 212, 160, GREEN), label(518, 244, "10 × 3 = 30", size=30), label(518, 290, "rows in the", size=20, bold=False),
          label(518, 318, "tidy table", size=20, bold=False)]
    return p


def cover():
    pic = sp.Pic(ALT[COVER])

    def table(x, y, cols, rows):
        for r, fill in enumerate(rows):
            for c in range(cols):
                pic.rect(x + c * 46, y + r * 30, 46, 30, fill, 0, 2)
                pic.path(f"M{x + c * 46 + 11} {y + r * 30 + 15}h24", stroke=sp.LINE, sw=4)
    table(22, 56, 2, (sp.GREY, sp.BLUE, sp.AMBER, sp.BLUE, sp.AMBER, sp.BLUE))
    pic.line("M122 120L168 86")
    pic.line("M122 176L168 204")
    table(176, 50, 2, (sp.BLUE, sp.BLUE, sp.BLUE))
    table(176, 174, 2, (sp.AMBER, sp.AMBER))
    pic.line("M274 92L318 130")
    pic.line("M274 204L318 162")
    table(326, 100, 3, (sp.GREY, sp.GREEN, sp.GREEN))
    pic.tick(440, 66, 18)
    bar(pic, "groupby, merge, melt")
    return pic.svg()


DIAGRAMS = {"groupby-split": groupby_split, "size-and-count": size_and_count, "named-summary": named_summary, "merge-by-key": merge_by_key,
            "inner-or-left": inner_or_left, "rows-multiply": rows_multiply, "merge-marks": merge_marks, "pivot-shape": pivot_shape,
            "wide-and-tidy": wide_and_tidy, "melt-counts": melt_counts}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
