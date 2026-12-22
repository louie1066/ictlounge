"""Draws the SVG diagrams for SQL Intermediate into images/sql-course-2/. Run: python3 scripts/make_sql2_diagrams.py
Same look and helpers as SQL Basic (scripts/make_sql_diagrams.py): 640 x 480, text 17px or larger, new file names only.
The <title> of each picture is its alt text (ALT1 in make_sql2_section1.py). Add a function for each new section."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_diagrams import (LINE, BLUE, PURPLE, AMBER, RED, svg, text, box, arrow,  # noqa: E402
                               grid, panel, code_lines, KW, NAME, STR, NUM, PUN, GRN2)
from make_sql2_section1 import ALT1  # noqa: E402
from make_sql2_section2 import ALT2  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "sql-course-2"
OUT.mkdir(parents=True, exist_ok=True)


def write(name, alt, parts):
    (OUT / name).write_text(svg(alt, parts), encoding="utf-8")
    print("wrote", name)


def section_1():
    """Section 1 Grouping. Numbers are real values from files/sql-course/shop-large.db.gz (FACTS in make_sql2_section1.py)."""
    # 1. one number, or one for each group
    write("sql2-why-group.svg", ALT1["group"], [
        text(320, 38, "One number, or one for each group", size=26, bold=True),
        box(16, 62, 284, 320, BLUE, rx=12), text(158, 98, "No groups", size=22, bold=True, fill=BLUE[1]),
        panel(32, 114, 252, 78), *code_lines(46, 146, [[("SELECT ", KW), ("COUNT", KW), ("(*)", PUN)], [("FROM ", KW), ("games;", NAME)]], size=20, lh=30),
        arrow("M158 198V230"),
        *grid(58, 238, ["COUNT(*)"], [["1000"]], [200], size=22, rh=46, hl={(0, 0): GRN2}),
        text(158, 362, "1 row", size=20, bold=True),
        box(320, 62, 304, 320, PURPLE, rx=12), text(472, 98, "GROUP BY genre", size=21, bold=True, mono=True, fill=PURPLE[1]),
        *grid(346, 114, ["genre", "COUNT(*)"], [["Adventure", "201"], ["Racing", "209"], ["Sport", "99"], ["...", "..."]], [132, 120], size=19, rh=42,
              hl={(r, 1): GRN2 for r in range(3)}),
        text(472, 356, "7 rows, one per genre", size=20, bold=True),
        box(16, 402, 608, 62, AMBER, rx=10), text(320, 441, "\"For each genre\" means one row per genre.", size=21, bold=True)])

    # 2. how GROUP BY works
    games = ["Racing", "Sport", "Racing", "Puzzle", "Sport", "Racing"]
    col = {"Racing": BLUE, "Sport": GRN2, "Puzzle": PURPLE}
    parts = [text(320, 38, "How GROUP BY works", size=26, bold=True),
             *grid(16, 66, ["genre"], [[g] for g in games], [130], size=20, rh=44, hl={(r, 0): col[g] for r, g in enumerate(games)}),
             arrow("M152 220H190")]
    y = 74
    for g, n in (("Puzzle", 1), ("Racing", 3), ("Sport", 2)):
        h = 30 + n * 30
        parts.append(box(198, y, 170, h, col[g], rx=10))
        for k in range(n):
            parts.append(text(283, y + 36 + k * 30, g, size=20))
        y += h + 14
    parts += [arrow("M374 220H412"),
              *grid(420, 132, ["genre", "COUNT(*)"], [["Puzzle", "1"], ["Racing", "3"], ["Sport", "2"]], [92, 112], size=18, rh=44, hl={(0, 0): PURPLE, (1, 0): BLUE, (2, 0): GRN2}),
              text(81, 400, "6 rows", size=19, bold=True), text(283, 400, "3 groups", size=19, bold=True), text(522, 400, "3 summary rows", size=19, bold=True),
              box(16, 416, 608, 50, AMBER, rx=10), text(320, 448, "Same value, same group. One row for each group.", size=20, bold=True)]
    write("sql2-group-by.svg", ALT1["groupby"], parts)

    # 3. totals per group
    rows3 = [["PC", "10"], ["PC", "20"], ["Phone", "5"], ["Phone", "10"], ["Phone", "15"]]
    write("sql2-group-totals.svg", ALT1["totals"], [
        text(320, 38, "An average for each group", size=26, bold=True),
        *grid(20, 66, ["platform", "price"], rows3, [130, 100], size=20, rh=44, hl={(r, c): (BLUE if r < 2 else PURPLE) for r in range(5) for c in range(2)}),
        arrow("M256 156H296"), arrow("M256 266H296"),
        box(304, 116, 316, 76, BLUE, rx=10), text(462, 146, "PC: 10 + 20 = 30", size=20), text(462, 176, "30 / 2 = 15", size=21, bold=True),
        box(304, 226, 316, 76, PURPLE, rx=10), text(462, 256, "Phone: 5 + 10 + 15 = 30", size=20), text(462, 286, "30 / 3 = 10", size=21, bold=True),
        panel(20, 348, 600, 44), *code_lines(38, 377, [[("SELECT ", KW), ("platform, ", NAME), ("AVG", KW), ("(price) ", NAME), ("... ", PUN), ("GROUP BY ", KW), ("platform", NAME)]], size=18),
        box(20, 410, 600, 56, AMBER, rx=10), text(320, 446, "The function works on one group at a time.", size=21, bold=True)])

    # 4. subgroups
    parts = [text(320, 38, "Groups inside groups", size=26, bold=True),
             box(200, 60, 240, 72, BLUE, rx=10), text(320, 90, "Racing", size=23, bold=True), text(320, 118, "209 games", size=20)]
    for k, (p, n) in enumerate((("Console", 50), ("Handheld", 51), ("PC", 58), ("Phone", 50))):
        x = 16 + k * 154
        parts += [arrow(f"M{260 + k * 40} 136L{x + 73} 196"), box(x, 204, 146, 84, GRN2, rx=10), text(x + 73, 238, p, size=21, bold=True), text(x + 73, 270, str(n), size=22)]
    parts += [text(320, 326, "50 + 51 + 58 + 50 = 209", size=22, bold=True),
              panel(90, 348, 460, 44), *code_lines(116, 377, [[("GROUP BY ", KW), ("genre, platform", NAME)]], size=21),
              box(16, 410, 608, 56, AMBER, rx=10), text(320, 446, "One row for each pair of genre and platform.", size=21, bold=True)]
    write("sql2-subgroups.svg", ALT1["subgroups"], parts)

    # 5. months and the part year
    write("sql2-months.svg", ALT1["months"], [
        text(320, 38, "Group by month: keep the year", size=26, bold=True),
        box(16, 60, 296, 206, GRN2, rx=12), text(164, 96, "'%Y-%m'", size=24, bold=True, mono=True, fill=GRN2[1]),
        *grid(40, 112, ["month", "orders"], [["2025-01", "2230"], ["2026-01", "2192"]], [138, 110], size=20, rh=40), text(164, 254, "two Januaries, two groups", size=18, bold=True),
        box(328, 60, 296, 206, RED, rx=12), text(476, 96, "'%m'", size=24, bold=True, mono=True, fill=RED[1]),
        *grid(352, 112, ["month", "orders"], [["01", "8771"]], [138, 110], size=20, rh=40), text(476, 224, "every January from", size=18, bold=True), text(476, 248, "2023 to 2026 mixed", size=18, bold=True),
        text(320, 304, "2026 is a part year", size=22, bold=True),
        *[p for k, m in enumerate("JFMAMJJASOND") for p in (
            box(38 + k * 47.5, 320, 42, 50, (AMBER if k < 11 else ("#ffffff", RED[1])), rx=6, sw=2), text(59 + k * 47.5, 353, m, size=20, bold=True, fill=(AMBER[1] if k < 11 else RED[1])))],
        text(320, 396, "The orders stop on 30 November 2026.", size=19),
        box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, "Do not compare a part year with a full year.", size=21, bold=True)])

    # 6. WHERE and HAVING
    write("sql2-where-having.svg", ALT1["having"], [
        text(320, 36, "WHERE for rows, HAVING for groups", size=25, bold=True),
        box(20, 56, 230, 54, BLUE, rx=10), text(135, 90, "1,000 games", size=22, bold=True),
        arrow("M135 114V136"),
        panel(20, 142, 330, 42), *code_lines(36, 170, [[("WHERE ", KW), ("price ", NAME), ("< ", PUN), ("10", NUM)]], size=20), text(486, 170, "filters the rows", size=20, bold=True, fill=BLUE[1]),
        arrow("M135 188V208"),
        box(20, 214, 230, 48, BLUE, rx=10), text(135, 245, "244 games", size=21, bold=True),
        arrow("M256 238H296"),
        panel(304, 217, 316, 42), *code_lines(320, 245, [[("GROUP BY ", KW), ("genre", NAME)]], size=20),
        arrow("M462 263V285"),
        box(347, 291, 230, 48, PURPLE, rx=10), text(462, 322, "6 groups", size=21, bold=True),
        arrow("M341 315H302"),
        panel(20, 294, 276, 42), *code_lines(32, 322, [[("HAVING ", KW), ("COUNT", KW), ("(*) >= ", PUN), ("50", NUM)]], size=19),
        text(158, 362, "filters the groups", size=20, bold=True, fill=PURPLE[1]),
        arrow("M158 372V394"),
        box(20, 400, 600, 66, GRN2, rx=10), text(320, 428, "2 groups are left", size=20, bold=True), text(320, 455, "Racing 53   and   Strategy 61", size=21)])

    # 7. clause order
    lines = [("SELECT", "choose the columns", BLUE), ("FROM", "choose the table", BLUE), ("WHERE", "filter the rows", GRN2), ("GROUP BY", "make the groups", PURPLE),
             ("HAVING", "filter the groups", PURPLE), ("ORDER BY", "sort the result", AMBER), ("LIMIT", "keep the first few", AMBER)]
    parts = [text(320, 38, "The order of a query", size=26, bold=True)]
    for k, (w, say, c) in enumerate(lines):
        y = 58 + k * 51
        parts += [box(60, y, 520, 44, c, rx=8, sw=2), text(84, y + 30, str(k + 1), size=20, bold=True), text(112, y + 30, w, size=22, bold=True, mono=True, anchor="start", fill=c[1]),
                  text(270, y + 30, say, size=20, anchor="start")]
    parts += [text(320, 446, "Leave out the lines you do not need.", size=20, bold=True), text(320, 470, "Keep the rest in this order.", size=19, fill=LINE)]
    write("sql2-clause-order.svg", ALT1["order"], parts)


def section_2():
    """Section 2 Joining Two Tables. Numbers are real values (FACTS_SMALL and FACTS_LARGE in make_sql2_section2.py), except the
    three order lines in sql2-join-group.svg, which are a small example."""
    # 1. two rows become one
    write("sql2-inner-join.svg", ALT2["inner"], [
        text(320, 38, "INNER JOIN: two rows become one", size=26, bold=True),
        text(16, 82, "orders", size=21, bold=True, mono=True, anchor="start", fill=BLUE[1]),
        *grid(16, 94, ["order_id", "customer_id"], [["2", "11"], ["3", "1"], ["4", "2"]], [102, 146], size=18, rh=42, hl={(1, 0): BLUE, (1, 1): AMBER}),
        text(326, 82, "customers", size=21, bold=True, mono=True, anchor="start", fill=PURPLE[1]),
        *grid(326, 94, ["customer_id", "first", "last"], [["1", "Quinn", "Taylor"], ["2", "Adam", "Varga"], ["3", "Ella", "Martin"]], [146, 74, 80], size=18, rh=42,
              hl={(0, 0): AMBER, (0, 1): PURPLE, (0, 2): PURPLE}),
        arrow("M268 199L320 164"),
        text(320, 296, "customer_id 1 = customer_id 1", size=21, bold=True, fill=AMBER[1]),
        arrow("M320 306V328"),
        *grid(170, 336, ["order_id", "first", "last"], [["3", "Quinn", "Taylor"]], [106, 96, 98], size=19, rh=38, hl={(0, 0): BLUE, (0, 1): PURPLE, (0, 2): PURPLE}),
        box(16, 424, 608, 44, GRN2, rx=10), text(320, 453, "One joined row, made from two matching rows.", size=20, bold=True)])

    # 2. rows with no match
    write("sql2-unmatched.svg", ALT2["unmatched"], [
        text(320, 38, "Rows with no match are left out", size=26, bold=True),
        text(16, 84, "customers", size=21, bold=True, mono=True, anchor="start", fill=PURPLE[1]),
        *grid(16, 96, ["customer_id", "first"], [["13", "Jack"], ["16", "Vera"]], [152, 84], size=19, rh=46, hl={(0, 0): RED, (0, 1): RED, (1, 0): GRN2, (1, 1): GRN2}),
        text(368, 84, "orders", size=21, bold=True, mono=True, anchor="start", fill=BLUE[1]),
        *grid(368, 96, ["order_id", "customer_id"], [["1", "16"], ["2", "11"]], [108, 148], size=19, rh=46, hl={(0, 0): GRN2, (0, 1): GRN2}),
        arrow("M256 211L362 166"),
        text(128, 268, "Jack: no order has 13", size=20, bold=True, fill=RED[1]), text(500, 268, "Vera: a match on 16", size=20, bold=True, fill=GRN2[1]),
        arrow("M320 282V310"),
        text(320, 336, "The result", size=20, bold=True),
        *grid(220, 346, ["first", "order_id"], [["Vera", "1"]], [90, 110], size=20, rh=34),
        box(16, 424, 608, 44, AMBER, rx=10), text(320, 453, "Jack is missing, and SQL does not warn you.", size=20, bold=True)])

    # 3. short names
    write("sql2-table-alias.svg", ALT2["alias"], [
        text(320, 38, "Short table names", size=26, bold=True),
        panel(90, 60, 460, 196), *code_lines(112, 94, [[("SELECT ", KW), ("o", STR), (".order_id, ", NAME), ("c", STR), (".first_name", NAME)],
                                                        [("FROM ", KW), ("orders ", NAME), ("AS ", KW), ("o", STR)], [("INNER JOIN ", KW), ("customers ", NAME), ("AS ", KW), ("c", STR)],
                                                        [("ON ", KW), ("o", STR), (".customer_id", NAME)], [("  = ", PUN), ("c", STR), (".customer_id;", NAME)]], size=20, lh=34),
        box(20, 276, 292, 60, BLUE, rx=10), text(166, 314, "o = orders", size=23, bold=True, mono=True),
        box(328, 276, 292, 60, PURPLE, rx=10), text(474, 314, "c = customers", size=23, bold=True, mono=True),
        box(20, 354, 292, 52, GRN2, rx=10), text(166, 387, "o.order_id works", size=20, bold=True),
        box(328, 354, 292, 52, RED, rx=10), text(474, 387, "orders.order_id: error", size=20, bold=True),
        box(20, 422, 600, 46, AMBER, rx=10), text(320, 452, "Named it o? Then write o everywhere in that query.", size=20, bold=True)])

    # 4. ON links, WHERE chooses
    write("sql2-on-where.svg", ALT2["onwhere"], [
        text(320, 38, "ON links, WHERE chooses", size=26, bold=True),
        box(70, 58, 230, 50, BLUE, rx=10), text(185, 91, "60 orders", size=22, bold=True),
        box(340, 58, 230, 50, PURPLE, rx=10), text(455, 91, "25 customers", size=22, bold=True),
        arrow("M185 112L262 138"), arrow("M455 112L378 138"),
        panel(110, 144, 420, 44), *code_lines(126, 172, [[("ON ", KW), ("o.customer_id = c.customer_id", NAME)]], size=20),
        text(320, 214, "links the tables", size=20, bold=True, fill=BLUE[1]),
        arrow("M320 222V244"),
        box(190, 250, 260, 48, GRN2, rx=10), text(320, 281, "60 joined rows", size=22, bold=True),
        arrow("M320 302V320"),
        panel(110, 326, 420, 44), *code_lines(160, 354, [[("WHERE ", KW), ("c.city = ", NAME), ("'Oakport'", STR)]], size=20),
        text(320, 392, "chooses the rows", size=20, bold=True, fill=PURPLE[1]),
        arrow("M320 400V418"),
        box(130, 422, 380, 46, AMBER, rx=10), text(320, 452, "19 rows: orders from Oakport", size=21, bold=True)])

    # 5. the forgotten ON
    def fan(x, on):
        out = []
        for k in range(3):
            out += [box(x, 104 + k * 50, 92, 38, BLUE, rx=6, sw=2), text(x + 46, 130 + k * 50, f"order {k + 1}", size=18)]
        for k, n in enumerate(("Quinn", "Hugo", "Vera")):
            out += [box(x + 176, 104 + k * 50, 84, 38, PURPLE, rx=6, sw=2), text(x + 218, 130 + k * 50, n, size=18)]
        for a, b in ([(0, 2), (1, 1), (2, 0)] if on else [(a, b) for a in range(3) for b in range(3)]):
            out.append(f'<path d="M{x + 94} {123 + a * 50}L{x + 174} {123 + b * 50}" stroke="{GRN2[1] if on else RED[1]}" stroke-width="{4 if on else 2.5}" fill="none"/>')
        return out
    write("sql2-cross-join.svg", ALT2["cross"], [
        text(320, 38, "The forgotten ON", size=26, bold=True),
        box(12, 56, 302, 330, RED, rx=12), text(163, 90, "No ON line", size=22, bold=True, fill=RED[1]), *fan(32, False),
        text(163, 288, "every order with", size=20), text(163, 314, "every customer", size=20), text(163, 360, "60 x 25 = 1,500 rows", size=22, bold=True),
        box(326, 56, 302, 330, GRN2, rx=12), text(477, 90, "With ON", size=22, bold=True, fill=GRN2[1]), *fan(346, True),
        text(477, 288, "each order with", size=20), text(477, 314, "its own customer", size=20), text(477, 360, "60 rows", size=22, bold=True),
        box(12, 404, 616, 62, AMBER, rx=10), text(320, 430, "SQLite gives no error for a missing ON.", size=20, bold=True), text(320, 456, "Check the number of rows.", size=20, bold=True)])

    # 6. join, then group
    three = [["1", "Racing", "2"], ["2", "Puzzle", "1"], ["3", "Racing", "2"]]
    hl = {(r, 1): (BLUE if three[r][1] == "Racing" else PURPLE) for r in range(3)}
    write("sql2-join-group.svg", ALT2["group"], [
        text(320, 38, "Join, then group, then sort", size=26, bold=True),
        *grid(16, 100, ["item", "genre", "copies"], three, [64, 96, 88], size=19, rh=44, hl=hl), text(140, 84, "1. Joined rows", size=20, bold=True),
        arrow("M272 188H308"),
        text(386, 84, "2. Groups", size=20, bold=True),
        box(316, 100, 140, 92, BLUE, rx=10), text(386, 134, "Racing", size=21, bold=True), text(386, 168, "2 + 2 = 4", size=21),
        box(316, 206, 140, 70, PURPLE, rx=10), text(386, 234, "Puzzle", size=21, bold=True), text(386, 262, "1", size=21),
        arrow("M462 188H484"),
        text(558, 84, "3. Sorted", size=20, bold=True),
        *grid(490, 122, ["genre", "sold"], [["Racing", "4"], ["Puzzle", "1"]], [84, 58], size=18, rh=44, hl={(0, 0): BLUE, (1, 0): PURPLE}),
        panel(90, 296, 460, 104), *code_lines(112, 328, [[("INNER JOIN ", KW), ("games ", NAME), ("AS ", KW), ("g ", NAME), ("ON ", KW), ("...", PUN)], [("GROUP BY ", KW), ("g.genre", NAME)], [("ORDER BY ", KW), ("sold ", NAME), ("DESC", KW), (";", PUN)]], size=20, lh=30),
        box(16, 416, 608, 50, AMBER, rx=10), text(320, 448, "GROUP BY works on the joined rows.", size=21, bold=True)])

    # 7. same names
    write("sql2-same-name.svg", ALT2["samename"], [
        text(320, 38, "The same-name trap", size=26, bold=True),
        box(12, 58, 302, 336, RED, rx=12), text(163, 92, "Group by name only", size=21, bold=True, fill=RED[1]),
        *grid(34, 110, ["name", "orders"], [["Omar Lopez", "187"]], [160, 98], size=20, rh=46, hl={(0, 1): AMBER}),
        text(163, 246, "One row, but", size=21), text(163, 280, "35 customers", size=26, bold=True, fill=RED[1]), text(163, 312, "have this name.", size=21),
        text(163, 368, "Different people, mixed", size=20, bold=True),
        box(326, 58, 302, 336, GRN2, rx=12), text(477, 92, "Group by the key", size=21, bold=True, fill=GRN2[1]),
        panel(342, 110, 270, 106), *code_lines(356, 142, [[("GROUP BY ", KW), ("c.customer_id,", STR)], [("  c.first_name,", NAME)], [("  c.last_name", NAME)]], size=17, lh=30),
        text(477, 250, "One row for each", size=21), text(477, 280, "customer.", size=21), text(477, 326, "The most orders is 18.", size=21, bold=True),
        text(477, 368, "Each person on their own", size=20, bold=True),
        box(12, 412, 616, 54, AMBER, rx=10), text(320, 446, "Names can repeat. Primary keys cannot.", size=21, bold=True)])


if __name__ == "__main__":
    section_1()
    section_2()
