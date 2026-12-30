"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 2 "Look, Select and Sort",
into images/data-course-3/. Run: python3 scripts/make_data_course3_pics2.py
Same look and helpers as Section 1 (scripts/make_data_course3_pics.py). Numbers are those of stations.csv, except the small
made-up example of rank-ties. ALT holds the alt text of each picture. Never edit the SVGs by hand."""
from data_course2_draw import BLUE, GREEN, AMBER, RED, GREY, WHITE, text, box, title, foot, note
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_sql_diagrams import svg, grid, panel, code_lines, KW, NAME, STR, NUM, PUN
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-2-look-select-and-sort"

ALT = {
    "look-first": "Three ways to look at a new table. A table of stations with the columns name, bikes and area starts with Harbour, Castle and Market. "
                  "head() shows the first 5 rows, index 0 to 4. info() lists the columns, how many values are filled and the types: "
                  "name has 11 values of the type str, bikes has 11 of the type int64 and area has 11 of the type str. "
                  "describe() sums up the bikes numbers: mean 23.2, median 22, smallest 10 and biggest 40.",
    "choose-columns": "One or two pairs of brackets. df[\"bikes\"], with one pair, gives a Series: one column, 40, 20 and 25, with the index 0, 1, 2. "
                      "df[[\"name\", \"bikes\"]], with two pairs, gives a table with the columns name and bikes: Harbour 40, Castle 20 and Market 25.",
    "loc-rows-columns": "In df.loc[big, \"name\"], the first part, big, says which rows and the second part, \"name\", says which columns. "
                        "big is df[\"bikes\"] > 25. In a table of Harbour 40 bikes, Castle 20, Park 12 and University 30, the rows with index 0 and 5 are highlighted. "
                        "The result is a Series with 0 Harbour and 5 University.",
    "loc-or-iloc": "The same table with index 0 Harbour, 1 Castle, 2 Market and 3 Park is shown twice. df.loc[0:2] picks the labels 0 to 2. "
                   "The last one is included, so there are 3 rows. df.iloc[0:2] picks positions 0 and 1 and stops before 2, so there are 2 rows.",
    "two-masks": "Two tests are joined. Test a is bikes over 22 and test b is bikes under 38. Castle, 20: a False, b True, a & b False, a | b True. "
                 "Market, 25: all True. Station Road, 35: all True. Harbour, 40: a True, b False, a & b False, a | b True. "
                 "& needs both tests. | needs at least one.",
    "sort-keeps-labels": "Before sorting, the rows are 0 Harbour 40, 1 Castle 20, 2 Market 25 and 3 Park 12. After s = df.sort_values(\"bikes\"), "
                         "they are 3 Park 12, 1 Castle 20, 2 Market 25 and 0 Harbour 40, so each label moves with its row. "
                         "s.iloc[0] is the top row, Park. s.loc[0] is still Harbour.",
    "rank-ties": "Four stations are ranked by trips, biggest first, with ascending=False. A has 90 trips, B 120, C 90 and D 60. "
                 "The normal rank is A 2.5, B 1, C 2.5 and D 4. With method=\"min\" it is A 2, B 1, C 2 and D 4. A and C are a tie.",
    "new-column": "The line df[\"hours\"] = df[\"min\"] / 60 makes a new column. A table with the column min, holding 30, 90 and 120, "
                  "becomes the same table with a new highlighted column, hours, holding 0.5, 1.5 and 2.0.",
    "where-chooses": "np.where(long, \"Long\", \"Short\") chooses a word for each row, where long is df[\"min\"] > 60. "
                     "75 is True and gets Long. 20 is False and gets Short. An empty cell is False and also gets Short, marked in red with the note: "
                     "we do not know this one. 130 is True and gets Long.",
    "copy-or-same": "Two cases. With b = a, the names a and b point to one table, so after a change to row 0 of b, both names show Suburb in row 0. "
                    "With b = a.copy(), there are two tables: after the same change, b shows Suburb and a still shows Centre.",
    COVER: "A table with one highlighted row and one highlighted column is looked at through a magnifying glass. "
           "Beside it, bars are sorted from big to small, with an arrow. loc, sort_values and np.where.",
}


def code(x, y, w, segs, size=19, h=40):
    """One line of code, centred on a dark panel"""
    n = sum(len(t) for t, _ in segs)
    return [panel(x, y, w, h), *code_lines(x + (w - n * size * 0.6) / 2, y + h / 2 + size * 0.36, [segs], size=size)]


def look_first():
    p = title("Three ways to look at a new table")
    p += grid(150, 54, ["", "name", "bikes", "area"], [[0, "Harbour", 40, "Centre"], [1, "Castle", 20, "Centre"], [2, "Market", 25, "Centre"]],
              [40, 130, 70, 100], size=17, rh=28)
    p += [rule("M320 166V182"), rule("M114 182H526"), arrow("M114 182V212"), arrow("M320 182V212"), arrow("M526 182V212")]
    for x, col, name, words in ((16, BLUE, "head()", ("the first", "5 rows")), (222, AMBER, "info()", ("columns, filled", "values, types")),
                                (428, GREEN, "describe()", ("mean, median,", "min, max"))):
        p += [box(x, 216, 196, 252, col), *code(x + 24, 228, 148, [(name, NAME)], size=20),
              text(x + 98, 294, words[0], size=18), text(x + 98, 318, words[1], size=18), box(x + 10, 334, 176, 124, WHITE, rx=6, sw=2)]
    for k, (i, v) in enumerate(enumerate((40, 20, 25, 12, 18))):
        y = 340 + k * 23
        p += [text(44, y + 17, i, size=17, mono=True), f'<rect x="62" y="{y + 4}" width="{v * 3}" height="15" rx="3" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="2"/>']
    for k, row in enumerate((("name", "11", "str"), ("bikes", "11", "int64"), ("area", "11", "str"))):
        y = 366 + k * 34
        for x, s in zip((240, 308, 340), row):
            p.append(text(x, y, s, size=17, anchor="start", mono=True))
    for k, (a, b) in enumerate((("mean", "23.2"), ("median", "22"), ("min", "10"), ("max", "40"))):
        y = 360 + k * 28
        p += [text(456, y, a, size=17, anchor="start", mono=True), text(596, y, b, size=17, anchor="end", mono=True)]
    return p


def choose_columns():
    p = title("One pair of brackets, or two?")
    p += [box(16, 56, 608, 188, AMBER), label(36, 90, "One pair: a Series", size=21, anchor="start", fill=AMBER[1]),
          label(36, 222, "one column, with index", size=18, anchor="start", bold=False),
          *code(36, 124, 280, [("df[", NAME), ('"bikes"', STR), ("]", NAME)], size=20, h=48), arrow("M330 148H436")]
    for k, v in enumerate((40, 20, 25)):
        y = 90 + k * 40
        p += [label(466, y + 27, k, size=19, mono=True), *cell(490, y, 90, 40, WHITE, v)]
    p += [box(16, 260, 608, 204, BLUE), label(36, 294, "Two pairs: a table", size=21, anchor="start", fill=BLUE[1]),
          label(36, 436, "names in a list", size=18, anchor="start", bold=False),
          *code(36, 338, 280, [("df[[", NAME), ('"name"', STR), (", ", PUN), ('"bikes"', STR), ("]]", NAME)], size=18, h=48), arrow("M330 362H368")]
    p += grid(376, 290, ["", "name", "bikes"], [[0, "Harbour", 40], [1, "Castle", 20], [2, "Market", 25]], [40, 116, 80], size=19, rh=38)
    return p


def loc_rows_columns():
    p = title("loc: rows first, then columns")
    size = 28
    x0 = 320 - 19 * size * 0.6 / 2
    at = lambda k: x0 + k * size * 0.6
    p += code(120, 54, 400, [("df.loc[", NAME), ("big", KW), (", ", PUN), ('"name"', STR), ("]", NAME)], size=size, h=52)
    for a, b, lx, words, col in ((7, 10, 230, "which rows", AMBER), (12, 18, 444, "which columns", GREEN)):
        mid = (at(a) + at(b)) / 2
        p += [rule(f"M{at(a):.0f} 110V118H{at(b):.0f}V110"), rule(f"M{mid:.0f} 118L{lx} 132"), label(lx, 154, words, size=20, fill=col[1])]
    p += code(170, 168, 300, [("big = df[", NAME), ('"bikes"', STR), ("] > ", PUN), ("25", NUM)], size=18, h=36)
    hl = {(r, c): AMBER for r in (0, 3) for c in range(4)} | {(0, 1): GREEN, (3, 1): GREEN}
    p += grid(16, 220, ["", "name", "bikes", "area"], [[0, "Harbour", 40, "Centre"], [1, "Castle", 20, "Centre"], [3, "Park", 12, "Suburb"], [5, "University", 30, "Suburb"]],
              [40, 136, 70, 100], size=19, rh=36, hl=hl)
    p += [arrow("M370 310H434"), label(532, 258, "Result: a Series", size=19)]
    for k, (i, s) in enumerate(((0, "Harbour"), (5, "University"))):
        y = 274 + k * 40
        p += [label(462, y + 27, i, size=19, mono=True), *cell(486, y, 138, 40, GREEN, s, size=19, mono=False, bold=False)]
    p += foot("Rows where big is True, only the name", y=416)
    return p


def loc_or_iloc():
    p = title("loc or iloc?")
    rows = [[0, "Harbour"], [1, "Castle"], [2, "Market"], [3, "Park"]]
    for x, col, cmd, n, words in ((16, BLUE, "df.loc[0:2]", 3, ("labels 0 to 2", "the last one is included")),
                                  (328, AMBER, "df.iloc[0:2]", 2, ("positions 0 and 1", "stops before 2"))):
        p += [box(x, 56, 296, 408, col), *code(x + 48, 70, 200, [(cmd, NAME)], size=22, h=46)]
        p += grid(x + 48, 132, ["", "name"], rows, [48, 152], size=20, rh=40, hl={(r, c): col for r in range(n) for c in (0, 1)})
        p += [label(x + 148, 370, words[0], size=21), label(x + 148, 399, words[1], size=19, bold=False),
              label(x + 148, 444, f"{n} rows", size=26, fill=col[1])]
    return p


def two_masks():
    p = title("Join two tests")
    p += code(32, 54, 280, [("a = df[", NAME), ('"bikes"', STR), ("] > ", PUN), ("22", NUM)], size=18, h=36)
    p += code(328, 54, 280, [("b = df[", NAME), ('"bikes"', STR), ("] < ", PUN), ("38", NUM)], size=18, h=36)
    xs, ws = (24, 180, 260, 356, 452, 536), (150, 74, 90, 90, 78, 80)
    for x, w, top, under in zip(xs, ws, ("", "bikes", "a", "b", "a & b", "a | b"), ("station", "", "over 22", "under 38", "", "")):
        mid = x + w / 2
        if top and under:
            p += [label(mid, 122, top, size=20, mono=True), label(mid, 146, under, size=17, bold=False)]
        else:
            p.append(label(mid, 136, top or under, size=20, mono=bool(top)))
    for k, (name, v) in enumerate((("Castle", 20), ("Market", 25), ("Station Road", 35), ("Harbour", 40))):
        y = 160 + k * 60
        a, b = v > 22, v < 38
        p += cell(xs[0], y, ws[0], 48, WHITE, name, size=19, mono=False, bold=False)
        p += cell(xs[1], y, ws[1], 48, WHITE, v)
        for x, w, val in zip(xs[2:], ws[2:], (a, b, a and b, a or b)):
            p += cell(x, y, w, 48, GREEN if val else GREY, str(val), size=19)
    p += foot("& needs both.  | needs at least one.", y=412)
    return p


def sort_keeps_labels():
    p = title("Sorting moves whole rows")
    p += code(150, 54, 340, [("s = df.sort_values(", NAME), ('"bikes"', STR), (")", NAME)], size=19, h=40)
    widths = [44, 120, 70]
    for x, name, rows, hl_rows in ((16, "df: before", [[0, "Harbour", 40], [1, "Castle", 20], [2, "Market", 25], [3, "Park", 12]], {0: BLUE, 3: AMBER}),
                                   (390, "s: after", [[3, "Park", 12], [1, "Castle", 20], [2, "Market", 25], [0, "Harbour", 40]], {0: AMBER, 3: BLUE})):
        p.append(label(x + 117, 126, name, size=21))
        p += grid(x, 138, ["", "name", "bikes"], rows, widths, size=19, rh=38, hl={(r, c): col for r, col in hl_rows.items() for c in range(3)})
    p += [arrow("M262 233H378"), label(320, 214, "sort", size=20), label(320, 268, "small", size=18, bold=False), label(320, 290, "to big", size=18, bold=False)]
    p += note(16, 354, 296, 110, AMBER, "s.iloc[0] is Park", "position 0:", "the top row now")
    p += note(328, 354, 296, 110, BLUE, "s.loc[0] is Harbour", "label 0 moved", "with its row")
    return p


def rank_ties():
    p = title("Ranking when there is a tie")
    p += code(60, 56, 520, [("df[", NAME), ('"trips"', STR), ("].rank(ascending=", NAME), ("False", KW), (")", NAME)], size=20, h=44)
    hl = {(r, c): AMBER for r in (0, 2) for c in range(4)}
    p += grid(40, 120, ["station", "trips", "rank", 'method="min"'], [["A", 90, "2.5", 2], ["B", 120, 1, 1], ["C", 90, "2.5", 2], ["D", 60, 4, 4]],
              [130, 110, 130, 190], size=21, rh=44, hl=hl)
    p += note(16, 358, 296, 106, AMBER, "Normal rank", "A and C share places", "2 and 3: both get 2.5")
    p += note(328, 358, 296, 106, BLUE, 'method="min"', "A and C both get", "the smaller place: 2")
    return p


def new_column():
    p = title("Making a new column")
    p += code(70, 62, 500, [("df[", NAME), ('"hours"', STR), ("] = df[", NAME), ('"min"', STR), ("] / ", PUN), ("60", NUM)], size=22, h=54)
    p.append(label(105, 172, "before", size=21))
    p += grid(40, 186, ["", "min"], [[0, 30], [1, 90], [2, 120]], [44, 86], size=21, rh=48)
    p += [arrow("M190 282H298"), label(244, 264, "/ 60", size=22, mono=True)]
    p.append(label(460, 172, "after", size=21))
    p += grid(320, 186, ["", "min", "hours"], [[0, 30, "0.5"], [1, 90, "1.5"], [2, 120, "2.0"]], [44, 96, 140], size=21, rh=48,
              hl={(r, 2): AMBER for r in (-1, 0, 1, 2)})
    p += foot("One line works out every row.", y=412)
    return p


def where_chooses():
    p = title("np.where chooses for each row")
    p += code(120, 52, 400, [("long = df[", NAME), ('"min"', STR), ("] > ", PUN), ("60", NUM)], size=19, h=36)
    p += code(90, 96, 460, [("np.where(long, ", NAME), ('"Long"', STR), (", ", PUN), ('"Short"', STR), (")", NAME)], size=20, h=42)
    for x, s in ((76, "min"), (196, "long"), (328, "result")):
        p.append(label(x, 176, s, size=21, mono=True))
    for k, (v, m) in enumerate((("75", True), ("20", False), ("(empty)", False), ("130", True))):
        y = 190 + k * 56
        p += cell(24, y, 104, 46, WHITE, v, size=19 if v[0] == "(" else 21, mono=v[0] != "(")
        p += cell(148, y, 96, 46, GREEN if m else GREY, str(m), size=19)
        p += cell(272, y, 112, 46, RED if k == 2 else WHITE, "Long" if m else "Short", size=21)
    p += note(444, 280, 180, 90, RED, "We do not", "know this one", size=20)
    p.append(arrow("M442 325H392"))
    p += foot("An empty cell is not over 60: False", y=418)
    return p


def copy_or_same():
    p = title("The same table, or a copy?")
    for x, col, cmd in ((16, AMBER, "b = a"), (328, BLUE, "b = a.copy()")):
        p += [box(x, 54, 296, 410, col), *code(x + 48, 66, 200, [(cmd, NAME)], size=21, h=42)]
        p.append(label(x + 148, 142, "then row 0 of b changes", size=20))
    for x, s in ((104, "a"), (224, "b"), (400, "a"), (552, "b")):
        p += cell(x - 28, 170, 56, 42, WHITE, s, size=23)
    p += [arrow("M104 214L138 260"), arrow("M224 214L190 260"), arrow("M400 214V260"), arrow("M552 214V260")]

    def table(x, area):
        return grid(x, 264, ["", "area"], [[0, area], [1, "Centre"]], [30, 86], size=19, rh=38, hl={(0, 1): AMBER} if area == "Suburb" else {})

    p += table(106, "Suburb") + table(342, "Centre") + table(494, "Suburb")
    p += [label(164, 418, "One table", size=21), label(164, 446, "both names see it", size=18, bold=False),
          label(476, 418, "Two tables", size=21), label(476, 446, "a does not change", size=18, bold=False)]
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    top = pic.window(14, 24, 262, 236)
    for r in range(6):
        for c in range(4):
            fill = sp.AMBER if r == 3 or c == 1 else sp.GREY if r == 0 else sp.WHITE
            pic.rect(31 + c * 57, top + 17 + r * 30, 57, 30, fill, 0, 2)
            if r != 3 and c != 1 and r:
                pic.path(f"M{43 + c * 57} {top + 32 + r * 30}h30", stroke=sp.WHITE[1], sw=4)
    pic.path("M258 214L292 250", stroke=sp.BLUE[1], sw=14)
    pic.raw(f'<circle cx="224" cy="180" r="48" fill="{sp.BLUE[0]}" fill-opacity="0.45" stroke="{sp.BLUE[1]}" stroke-width="8"/>')
    pic.path("M196 170a30 30 0 0 1 22 -22", stroke="#ffffff", sw=6)
    for k, h in enumerate((160, 122, 86, 52)):
        pic.rect(310 + k * 40, 256 - h, 32, h, sp.BLUE if k else sp.AMBER, 4, 3)
    pic.line("M338 54L458 160")
    bar(pic, "loc, sort_values, np.where")
    return pic.svg()


DIAGRAMS = {"look-first": look_first, "choose-columns": choose_columns, "loc-rows-columns": loc_rows_columns, "loc-or-iloc": loc_or_iloc,
            "two-masks": two_masks, "sort-keeps-labels": sort_keeps_labels, "rank-ties": rank_ties, "new-column": new_column,
            "where-chooses": where_chooses, "copy-or-same": copy_or_same}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
