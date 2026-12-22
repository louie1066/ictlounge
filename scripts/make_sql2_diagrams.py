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
from make_sql2_section3 import ALT3  # noqa: E402
from make_sql2_section4 import ALT4  # noqa: E402
from make_sql2_section5 import ALT5  # noqa: E402
from make_sql2_section6 import ALT6  # noqa: E402
from make_sql2_section7 import ALT7  # noqa: E402
from make_sql2_section8 import ALT8  # noqa: E402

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


def section_3():
    """Section 3 Joining More Tables. Numbers are real values from the small shop file (FACTS_SMALL in make_sql2_section3.py)."""
    # 1. a chain of three tables
    write("sql2-join-chain.svg", ALT3["chain"], [
        text(320, 38, "Three tables, two joins", size=26, bold=True),
        text(16, 78, "orders", size=20, bold=True, mono=True, anchor="start", fill=BLUE[1]),
        *grid(16, 88, ["order_id", "order_date"], [["7", "2025-03-10"]], [100, 122], size=17, rh=38, hl={(0, 0): AMBER, (0, 1): BLUE}),
        text(418, 78, "games", size=20, bold=True, mono=True, anchor="start", fill=PURPLE[1]),
        *grid(418, 88, ["game_id", "title"], [["37", "Lava Pilots"], ["4", "Garden Club"]], [92, 114], size=17, rh=38, hl={(0, 0): PURPLE, (1, 0): PURPLE}),
        text(222, 210, "order_items", size=20, bold=True, mono=True, anchor="start", fill=GRN2[1]),
        *grid(222, 218, ["order_id", "game_id"], [["7", "37"], ["7", "4"]], [100, 92], size=17, rh=34, hl={(0, 0): AMBER, (1, 0): AMBER, (0, 1): PURPLE, (1, 1): PURPLE}),
        arrow("M66 168V268H216"), arrow("M420 268H464V208"),
        text(84, 256, "ON order_id", size=18, bold=True, anchor="start", fill=AMBER[1]), text(478, 256, "ON game_id", size=18, bold=True, anchor="start", fill=PURPLE[1]),
        text(150, 384, "Result", size=20, bold=True, anchor="end"),
        *grid(170, 330, ["order_date", "title"], [["2025-03-10", "Lava Pilots"], ["2025-03-10", "Garden Club"]], [144, 146], size=19, rh=29, hl={(0, 0): BLUE, (1, 0): BLUE, (0, 1): PURPLE, (1, 1): PURPLE}),
        box(16, 424, 608, 44, GRN2, rx=10), text(320, 453, "order_items is the middle table: it holds both keys.", size=20, bold=True)])

    # 2. line totals, then SUM
    write("sql2-money.svg", ALT3["money"], [
        text(320, 38, "Money taken in for order 7", size=26, bold=True),
        *grid(24, 64, ["title", "price", "quantity", "line total"], [["Lava Pilots", "39.99", "3", "119.97"], ["Garden Club", "49.99", "2", "99.98"]], [176, 116, 130, 170], size=20, rh=48,
              hl={(0, 1): BLUE, (1, 1): BLUE, (0, 2): PURPLE, (1, 2): PURPLE, (0, 3): GRN2, (1, 3): GRN2}),
        text(320, 242, "price x quantity = line total", size=22, bold=True),
        arrow("M531 214V274"),
        text(400, 312, "SUM", size=24, bold=True, mono=True), arrow("M428 304H448"),
        box(456, 280, 150, 48, AMBER, rx=10), text(531, 312, "219.95", size=24, bold=True),
        text(184, 300, "119.97 + 99.98", size=22), text(184, 328, "add the line totals", size=19),
        panel(70, 348, 500, 48), *code_lines(92, 379, [[("SUM", KW), ("(g.price * i.quantity)", NAME)]], size=22),
        box(16, 414, 608, 54, AMBER, rx=10), text(320, 448, "Multiply each line first, then add them up.", size=21, bold=True)])

    # 3. the join path
    parts = [text(320, 38, "The path from customer to game", size=26, bold=True)]
    path = [("customers", "name, city", BLUE, "customer_id"), ("orders", "order_date", GRN2, "order_id"), ("order_items", "quantity", AMBER, "game_id"), ("games", "title, price", PURPLE, None)]
    for k, (name, has, col, key) in enumerate(path):
        y = 60 + k * 92
        parts += [box(60, y, 520, 50, col, rx=10), text(84, y + 33, name, size=23, bold=True, mono=True, anchor="start", fill=col[1]), text(556, y + 33, has, size=20, anchor="end")]
        if key:
            parts += [arrow(f"M200 {y + 54}V{y + 86}"), text(222, y + 78, f"ON {key}", size=20, bold=True, mono=True, anchor="start")]
    parts += [box(16, 414, 608, 54, BLUE, rx=10), text(320, 448, "Four tables, three joins, three keys.", size=21, bold=True)]
    write("sql2-join-path.svg", ALT3["path"], parts)

    # 4. double counting
    parts = [text(320, 38, "Owen Khan: 14 rows, 3 orders", size=26, bold=True)]
    for k, (order, n) in enumerate(((14, 4), (24, 4), (33, 6))):
        y = 62 + k * 62
        parts += [box(16, y, 150, 50, BLUE, rx=8), text(91, y + 33, f"order {order}", size=21, bold=True), arrow(f"M170 {y + 25}H198")]
        for j in range(n):
            parts.append(box(206 + j * 70, y + 4, 62, 42, GRN2, rx=6, sw=2))
            parts.append(text(237 + j * 70, y + 31, "row", size=18))
    parts += [text(320, 266, "The join gives one row for each order line.", size=20),
              box(16, 284, 296, 112, RED, rx=12), text(164, 316, "COUNT(*)", size=20, bold=True, mono=True, fill=RED[1]), text(164, 350, "14", size=28, bold=True), text(164, 382, "order lines, not orders", size=19),
              box(328, 284, 296, 112, GRN2, rx=12), text(476, 316, "COUNT(DISTINCT o.order_id)", size=17, bold=True, mono=True, fill=GRN2[1]), text(476, 350, "3", size=28, bold=True), text(476, 382, "each order counted once", size=19),
              box(16, 414, 608, 54, AMBER, rx=10), text(320, 448, "Ask what one row is before you count.", size=21, bold=True)]
    write("sql2-double-count.svg", ALT3["double"], parts)

    # 5. INNER JOIN and LEFT JOIN
    write("sql2-left-join.svg", ALT3["left"], [
        text(320, 38, "INNER JOIN and LEFT JOIN", size=26, bold=True),
        text(162, 78, "customers (left table)", size=19, bold=True, fill=PURPLE[1]), *grid(60, 90, ["customer_id", "first"], [["16", "Vera"], ["13", "Jack"]], [130, 74], size=17, rh=34, hl={(1, 0): AMBER, (1, 1): AMBER}),
        text(478, 78, "orders", size=19, bold=True, fill=BLUE[1]), *grid(363, 90, ["order_id", "customer_id"], [["1", "16"], ["58", "16"]], [100, 130], size=17, rh=34),
        arrow("M164 200V222"), arrow("M476 200V222"),
        box(12, 228, 302, 174, BLUE, rx=12), text(163, 258, "INNER JOIN", size=21, bold=True, mono=True, fill=BLUE[1]),
        *grid(63, 270, ["first", "order_id"], [["Vera", "1"], ["Vera", "58"]], [90, 110], size=18, rh=31), text(163, 390, "Jack is left out", size=19, bold=True),
        box(326, 228, 302, 174, GRN2, rx=12), text(477, 258, "LEFT JOIN", size=21, bold=True, mono=True, fill=GRN2[1]),
        *grid(377, 270, ["first", "order_id"], [["Vera", "1"], ["Vera", "58"], ["Jack", "NULL"]], [90, 110], size=18, rh=31, hl={(2, 0): AMBER, (2, 1): AMBER}),
        box(12, 416, 616, 52, AMBER, rx=10), text(320, 449, "LEFT JOIN keeps every row from the left table.", size=21, bold=True)])

    # 6. rows with no match
    write("sql2-no-match.svg", ALT3["nomatch"], [
        text(320, 38, "Find the game never sold", size=26, bold=True),
        text(16, 78, "1. Keep every game", size=21, bold=True, anchor="start", fill=BLUE[1]),
        panel(16, 90, 608, 44), *code_lines(32, 119, [[("FROM ", KW), ("games ", NAME), ("AS ", KW), ("g ", NAME), ("LEFT JOIN ", KW), ("order_items ", NAME), ("AS ", KW), ("i", NAME)]], size=19),
        *grid(190, 146, ["title", "item_id"], [["Garden Club", "15"], ["Lava Builder", "NULL"]], [150, 110], size=19, rh=36, hl={(1, 0): AMBER, (1, 1): AMBER}),
        text(16, 290, "2. Keep only the rows with NULL", size=21, bold=True, anchor="start", fill=PURPLE[1]),
        panel(16, 302, 608, 44), *code_lines(32, 331, [[("WHERE ", KW), ("i.item_id ", NAME), ("IS NULL", KW)]], size=20),
        arrow("M320 350V370"),
        box(200, 374, 240, 36, GRN2, rx=8), text(320, 399, "Lava Builder", size=21, bold=True),
        box(16, 422, 608, 46, AMBER, rx=10), text(320, 452, "NULL in the right table's key means no match.", size=20, bold=True)])

    # 7. a true zero
    write("sql2-true-zero.svg", ALT3["zero"], [
        text(320, 38, "Is it 1 or 0?", size=26, bold=True),
        text(320, 74, "After the LEFT JOIN", size=20, bold=True),
        *grid(210, 86, ["first", "order_id"], [["Vera", "1"], ["Vera", "58"], ["Jack", "NULL"]], [100, 120], size=20, rh=36, hl={(2, 0): AMBER, (2, 1): AMBER}),
        arrow("M250 236L180 262"), arrow("M390 236L460 262"),
        box(12, 268, 302, 134, RED, rx=12), text(163, 300, "COUNT(*)", size=20, bold=True, mono=True, fill=RED[1]), text(163, 326, "counts rows", size=19),
        text(163, 356, "Vera 2", size=21), text(163, 386, "Jack 1: a false 1", size=21, bold=True, fill=RED[1]),
        box(326, 268, 302, 134, GRN2, rx=12), text(477, 300, "COUNT(o.order_id)", size=20, bold=True, mono=True, fill=GRN2[1]), text(477, 326, "skips NULL", size=19),
        text(477, 356, "Vera 2", size=21), text(477, 386, "Jack 0: a true zero", size=21, bold=True, fill=GRN2[1]),
        box(12, 416, 616, 52, AMBER, rx=10), text(320, 449, "Count the right table's key.", size=21, bold=True)])


def section_4():
    """Section 4 Subqueries and CASE. Numbers are real values from the small shop file (FACTS_SMALL in make_sql2_section4.py)."""
    # 1. a subquery that gives one value
    write("sql2-subquery.svg", ALT4["sub"], [
        text(320, 38, "A query inside a query", size=26, bold=True),
        box(16, 58, 608, 172, BLUE, rx=12), text(34, 88, "Outer query", size=20, bold=True, anchor="start", fill=BLUE[1]),
        panel(34, 100, 270, 116), *code_lines(50, 134, [[("SELECT ", KW), ("title", NAME)], [("FROM ", KW), ("games", NAME)], [("WHERE ", KW), ("price ", NAME), (">", PUN)]], size=21, lh=33),
        box(322, 74, 286, 142, AMBER, rx=10), text(338, 102, "Subquery: runs first", size=19, bold=True, anchor="start", fill=AMBER[1]),
        panel(338, 114, 254, 88), *code_lines(350, 146, [[("(", PUN), ("SELECT ", KW), ("AVG", KW), ("(price)", NAME)], [(" FROM ", KW), ("games", NAME), (")", PUN)]], size=20, lh=34),
        arrow("M465 222V262"),
        box(385, 268, 160, 50, AMBER, rx=10), text(465, 301, "26.34", size=25, bold=True),
        text(34, 301, "One value takes its place:", size=20, bold=True, anchor="start"),
        panel(130, 336, 380, 48), *code_lines(150, 367, [[("WHERE ", KW), ("price ", NAME), ("> ", PUN), ("26.34", NUM)]], size=22),
        box(16, 408, 608, 58, GRN2, rx=10), text(320, 444, "Result: 15 games cost more than the average.", size=21, bold=True)])

    # 2. a list for IN
    write("sql2-list-subquery.svg", ALT4["list"], [
        text(320, 38, "Is the customer in the list?", size=26, bold=True),
        text(120, 78, "The subquery's list", size=20, bold=True, fill=AMBER[1]),
        *grid(50, 90, ["customer_id"], [["8"], ["16"], ["22"], ["22"]], [140], size=18, rh=38, hl={(r, 0): AMBER for r in range(4)}),
        text(120, 308, "Orders in", size=19), text(120, 332, "November 2026", size=19),
        text(440, 78, "The outer query tests each customer", size=20, bold=True, fill=BLUE[1]),
        *grid(262, 90, ["customer_id", "first", "in list?"], [["8", "Sofia", "yes"], ["13", "Jack", "no"], ["16", "Vera", "yes"], ["22", "Ben", "yes"]], [138, 90, 122], size=18, rh=38,
              hl={(0, 2): GRN2, (1, 2): RED, (2, 2): GRN2, (3, 2): GRN2}),
        arrow("M194 176H256"),
        arrow("M440 284V312"),
        box(290, 318, 300, 50, GRN2, rx=10), text(440, 351, "Sofia, Vera, Ben", size=22, bold=True),
        box(16, 400, 608, 66, AMBER, rx=10), text(320, 428, "22 is in the list twice, but Ben is shown once.", size=20, bold=True), text(320, 454, "IN only asks: yes or no?", size=20)])

    # 3. the NULL trap
    parts = [text(320, 38, "The NULL trap", size=26, bold=True), text(320, 72, "Is Hillcrest NOT IN the list?", size=21, bold=True)]
    for x, head, last, col, end1, end2 in ((12, "With a NULL", ("NULL", "not known", AMBER), RED, "Not sure, so", "the row is hidden"), (326, "Without the NULL", None, GRN2, "Yes, so", "the row is shown")):
        parts += [box(x, 88, 302, 310, col, rx=12), text(x + 151, 120, head, size=21, bold=True, fill=col[1])]
        lines = [("Seaview", "no", None), ("Oakport", "no", None), ("Millbridge", "no", None)] + ([last] if last else [])
        parts += grid(x + 18, 134, ["list", "same?"], [[a, b] for a, b, _ in lines], [126, 140], size=19, rh=36, hl={(r, k): c for r, (_, _, c) in enumerate(lines) if c for k in (0, 1)})
        parts += [text(x + 151, 352, end1, size=21, bold=True), text(x + 151, 380, end2, size=21, bold=True)]
    parts += [box(12, 414, 616, 52, AMBER, rx=10), text(320, 447, "Add IS NOT NULL inside the brackets.", size=21, bold=True)]
    write("sql2-null-trap.svg", ALT4["trap"], parts)

    # 4. a derived table
    write("sql2-derived-table.svg", ALT4["derived"], [
        text(320, 38, "A table made by a query", size=26, bold=True),
        text(16, 78, "1. The subquery counts", size=21, bold=True, anchor="start", fill=AMBER[1]),
        panel(16, 90, 352, 116), *code_lines(32, 124, [[("SELECT ", KW), ("COUNT", KW), ("(*) ", PUN), ("AS ", KW), ("total", NAME)], [("FROM ", KW), ("orders", NAME)], [("GROUP BY ", KW), ("customer_id", NAME)]], size=20, lh=33),
        arrow("M374 148H430"),
        text(520, 78, "t", size=22, bold=True, mono=True, fill=AMBER[1]),
        *grid(440, 90, ["total"], [["4"], ["2"], ["..."]], [160], size=20, rh=36, hl={(0, 0): AMBER, (1, 0): AMBER}),
        text(520, 262, "24 rows", size=19, bold=True),
        arrow("M520 272V300"),
        text(16, 290, "2. The outer query uses that table", size=21, bold=True, anchor="start", fill=BLUE[1]),
        panel(16, 304, 400, 84), *code_lines(32, 338, [[("SELECT ", KW), ("AVG", KW), ("(total)", NAME)], [("FROM ", KW), ("( ... ) ", PUN), ("AS ", KW), ("t", NAME)]], size=21, lh=33),
        box(440, 308, 160, 76, GRN2, rx=10), text(520, 342, "2.5", size=28, bold=True), text(520, 370, "orders each", size=19),
        box(16, 410, 608, 56, AMBER, rx=10), text(320, 445, "First the totals, then the average of the totals.", size=21, bold=True)])

    # 5. how CASE chooses
    parts = [text(320, 38, "CASE stops at the first yes", size=26, bold=True)]
    for k, (test, band, eg, col) in enumerate((("price < 10 ?", "Budget", "7.99", GRN2), ("price < 40 ?", "Standard", "19.99", BLUE), ("ELSE", "Premium", "59.99", PURPLE))):
        y = 66 + k * 114
        parts += [box(24, y, 220, 60, AMBER if k < 2 else ("#f1f5f9", LINE), rx=10), text(134, y + 38, test, size=22, bold=True, mono=True),
                  arrow(f"M250 {y + 30}H338"), box(346, y, 160, 60, col, rx=10), text(426, y + 38, band, size=23, bold=True, fill=col[1]), text(568, y + 38, eg, size=22)]
        if k < 2:
            parts += [text(292, y + 20, "yes", size=19, bold=True), arrow(f"M134 {y + 64}V{y + 108}"), text(152, y + 94, "no", size=19, bold=True, anchor="start")]
    parts += [box(16, 410, 608, 56, AMBER, rx=10), text(320, 445, "With <, put the smallest number first.", size=21, bold=True)]
    write("sql2-case.svg", ALT4["case"], parts)

    # 6. COALESCE
    write("sql2-coalesce.svg", ALT4["coalesce"], [
        text(320, 38, "Fill in a NULL", size=26, bold=True),
        text(130, 78, "In the table", size=20, bold=True, fill=BLUE[1]),
        *grid(20, 90, ["first", "city"], [["Quinn", "Stonehaven"], ["Dev", "NULL"]], [90, 134], size=20, rh=48, hl={(1, 1): AMBER}),
        text(500, 78, "In the result", size=20, bold=True, fill=GRN2[1]),
        *grid(386, 90, ["first", "city"], [["Quinn", "Stonehaven"], ["Dev", "Not given"]], [90, 144], size=20, rh=48, hl={(1, 1): GRN2}),
        arrow("M256 162H374"), arrow("M256 210H374"),
        panel(90, 262, 460, 50), *code_lines(110, 294, [[("COALESCE", KW), ("(city, ", NAME), ("'Not given'", STR), (")", PUN)]], size=23),
        text(320, 350, "Is the city NULL?", size=21, bold=True),
        text(320, 380, "No: use the city.    Yes: use the fallback value.", size=20),
        box(16, 408, 608, 58, AMBER, rx=10), text(320, 444, "It changes what you see, not what is stored.", size=21, bold=True)])

    # 7. which tool
    parts = [text(320, 38, "Which tool do you need?", size=26, bold=True)]
    for k, (need, tool, col) in enumerate((("Compare with one value", "> ( SELECT AVG... )", AMBER), ("Check a list", "IN ( SELECT ... )", BLUE), ("Use the answers as a table", "FROM ( SELECT ... ) AS t", GRN2),
                                           ("Choose a value for each row", "CASE WHEN ... END", PURPLE), ("Fill in a NULL", "COALESCE(city, ...)", RED))):
        y = 58 + k * 70
        parts += [box(16, y, 608, 58, col, rx=10), text(32, y + 37, need, size=20, bold=True, anchor="start"), text(608, y + 37, tool, size=19, bold=True, mono=True, anchor="end", fill=col[1])]
    parts += [box(16, 414, 608, 52, AMBER, rx=10), text(320, 447, "Say what you need first. Then choose the tool.", size=21, bold=True)]
    write("sql2-which-tool.svg", ALT4["tools"], parts)


def section_5():
    """Section 5 Safe Changes. Numbers are real values from the small shop file (FACTS in make_sql2_section5.py); the testers, reviews
    and players tables are the ones the lessons make."""
    # 1. rules on a table
    parts = [text(320, 38, "Rules guard the table", size=26, bold=True),
             panel(90, 58, 460, 84), *code_lines(110, 92, [[("email ", NAME), ("TEXT ", KW), ("UNIQUE", KW)], [("stars ", NAME), ("INTEGER ", KW), ("CHECK ", KW), ("(stars <= ", PUN), ("5", NUM), (")", PUN)]], size=20, lh=33)]
    for k, (row, end, why, col) in enumerate(((("Ana", "ana@example.com", "4"), "goes in", "It follows every rule.", GRN2), (("Bo", "ana@example.com", "3"), "refused", "UNIQUE: the email is used already.", RED),
                                              (("Cy", "cy@example.com", "9"), "refused", "CHECK: 9 is more than 5.", RED))):
        y = 158 + k * 82
        parts += [box(16, y, 608, 72, col, rx=10), text(32, y + 30, row[0], size=20, bold=True, anchor="start"), text(82, y + 30, row[1], size=20, anchor="start"), text(300, y + 30, row[2] + " stars", size=20, anchor="start"),
                  text(608, y + 30, end, size=21, bold=True, anchor="end", fill=col[1]), text(32, y + 58, why, size=19, anchor="start")]
    parts += [box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, "SQL refuses the whole row if it breaks one rule.", size=21, bold=True)]
    write("sql2-table-rules.svg", ALT5["rules"], parts)

    # 2. a pair that cannot repeat
    write("sql2-unique-pair.svg", ALT5["pair"], [
        text(320, 38, "The pair cannot repeat", size=26, bold=True),
        panel(100, 58, 440, 46), *code_lines(120, 88, [[("UNIQUE ", KW), ("(customer_id, game_id)", NAME)]], size=20),
        text(166, 142, "In the table", size=20, bold=True, fill=BLUE[1]),
        *grid(16, 156, ["customer_id", "game_id"], [["16", "1"], ["16", "2"], ["8", "1"]], [160, 140], size=20, rh=44, hl={(0, 0): AMBER, (0, 1): AMBER}),
        text(478, 142, "New rows", size=20, bold=True, fill=PURPLE[1]),
        box(340, 156, 284, 76, RED, rx=10), text(356, 188, "16 and 1", size=22, bold=True, anchor="start"), text(608, 188, "refused", size=21, bold=True, anchor="end", fill=RED[1]), text(356, 218, "This pair is used already.", size=18, anchor="start"),
        box(340, 256, 284, 76, GRN2, rx=10), text(356, 288, "8 and 2", size=22, bold=True, anchor="start"), text(608, 288, "goes in", size=21, bold=True, anchor="end", fill=GRN2[1]), text(356, 318, "This is a new pair.", size=18, anchor="start"),
        text(320, 376, "Customer 16 is there twice, and so is game 1. That is fine.", size=20),
        box(16, 404, 608, 62, AMBER, rx=10), text(320, 443, "The rule looks at both columns together.", size=21, bold=True)])

    # 3. foreign keys on
    parts = [text(320, 38, "Foreign keys are switched on", size=26, bold=True),
             text(92, 80, "customers", size=20, bold=True, mono=True, fill=BLUE[1]),
             *grid(16, 92, ["customer_id"], [["1"], ["13"], ["16"], ["..."], ["25"]], [152], size=19, rh=44, hl={(1, 0): GRN2, (2, 0): AMBER})]
    for k, (head, what, end, col) in enumerate((("New order", "for customer 13", "goes in", GRN2), ("New order", "for customer 999", "refused", RED), ("Delete", "customer 16, who has 2 orders", "refused", RED))):
        y = 72 + k * 100
        parts += [box(220, y, 404, 82, col, rx=10), text(238, y + 34, head, size=21, bold=True, anchor="start"), text(606, y + 34, end, size=21, bold=True, anchor="end", fill=col[1]), text(238, y + 65, what, size=20, anchor="start")]
    parts += [arrow("M214 113L176 172"), text(92, 382, "No row 999", size=19, bold=True, fill=RED[1]),
              box(16, 404, 608, 62, AMBER, rx=10), text(320, 443, "Every child row must point to a real parent.", size=21, bold=True)]
    write("sql2-foreign-key-on.svg", ALT5["fk"], parts)

    # 4. ON DELETE choices
    parts = [text(320, 38, "Team 1 is deleted. What about its players?", size=25, bold=True)]
    for k, (name, team, rows, say, col) in enumerate((("RESTRICT", "Team 1 stays", [["Ada", "1"], ["Ben", "1"]], ("The delete", "is refused."), BLUE), ("CASCADE", "Team 1 is gone", [], ("The players", "are deleted too."), RED),
                                                      ("SET NULL", "Team 1 is gone", [["Ada", "NULL"], ["Ben", "NULL"]], ("The players stay,", "with no team."), GRN2))):
        x = 12 + k * 208
        parts += [box(x, 62, 200, 332, col, rx=12), text(x + 100, 98, name, size=22, bold=True, mono=True, fill=col[1]), text(x + 100, 132, team, size=20, bold=True),
                  *grid(x + 12, 152, ["name", "team_id"], rows or [["", ""], ["", ""]], [76, 100], size=18, rh=42, hl={(r, 1): AMBER for r in range(2)} if k == 2 else {}),
                  text(x + 100, 330, say[0], size=20), text(x + 100, 358, say[1], size=20)]
        if not rows:
            parts += [box(x + 30, 218, 140, 38, ("#ffffff", RED[1]), rx=6, sw=2), text(x + 100, 244, "no rows left", size=19, bold=True, fill=RED[1])]
    parts += [box(12, 412, 616, 54, AMBER, rx=10), text(320, 446, "You choose when you make the table.", size=21, bold=True)]
    write("sql2-on-delete.svg", ALT5["ondelete"], parts)

    # 5. a transaction
    parts = [text(320, 38, "One sale, three changes", size=26, bold=True),
             panel(230, 58, 180, 44), *code_lines(278, 88, [[("BEGIN", KW), (";", PUN)]], size=22), box(60, 118, 520, 226, BLUE, rx=14)]
    for k, (t, say) in enumerate((("orders", "Add order 61"), ("order_items", "Add 1 copy of Space Racer"), ("games", "Take 1 from the stock"))):
        y = 132 + k * 68
        parts += [box(78, y, 484, 58, ("#ffffff", LINE), rx=8, sw=2), text(96, y + 37, str(k + 1), size=22, bold=True, anchor="start"), text(126, y + 37, t, size=20, bold=True, mono=True, anchor="start", fill=BLUE[1]),
                  text(546, y + 37, say, size=20, anchor="end")]
    parts += [panel(230, 358, 180, 44), *code_lines(272, 388, [[("COMMIT", KW), (";", PUN)]], size=22),
              box(16, 414, 608, 52, AMBER, rx=10), text(320, 447, "COMMIT saves all three changes together.", size=21, bold=True)]
    write("sql2-transaction.svg", ALT5["tx"], parts)

    # 6. COMMIT or ROLLBACK
    write("sql2-rollback.svg", ALT5["rollback"], [
        text(320, 38, "Save it, or undo it", size=26, bold=True),
        box(16, 66, 176, 96, GRN2, rx=10), text(104, 100, "Before", size=20, bold=True), text(104, 138, "19.99", size=26, bold=True),
        arrow("M198 114H226"), panel(234, 66, 172, 96), *code_lines(250, 98, [[("BEGIN", KW), (";", PUN)], [("UPDATE", KW), (" ...", PUN)]], size=21, lh=38), arrow("M412 114H440"),
        box(448, 66, 176, 96, RED, rx=10), text(536, 100, "Price now", size=20, bold=True), text(536, 138, "0", size=26, bold=True),
        text(320, 200, "Check it with SELECT. Is it right?", size=21, bold=True),
        arrow("M250 212L190 240"), arrow("M390 212L450 240"), text(168, 232, "no", size=20, bold=True), text(472, 232, "yes", size=20, bold=True),
        panel(56, 250, 220, 46), *code_lines(100, 281, [[("ROLLBACK", KW), (";", PUN)]], size=22), panel(364, 250, 220, 46), *code_lines(420, 281, [[("COMMIT", KW), (";", PUN)]], size=22),
        arrow("M166 300V322"), arrow("M474 300V322"),
        box(26, 328, 280, 66, GRN2, rx=10), text(166, 356, "19.99 again", size=21, bold=True), text(166, 382, "Everything is undone.", size=19),
        box(334, 328, 280, 66, BLUE, rx=10), text(474, 356, "The change is saved", size=21, bold=True), text(474, 382, "No undo after this.", size=19),
        box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, "Look first. Then COMMIT or ROLLBACK.", size=21, bold=True)])

    # 7. which tool
    parts = [text(320, 38, "Which tool keeps your data safe?", size=26, bold=True)]
    for k, (what, tool, col) in enumerate((("Stop an empty value", "NOT NULL", BLUE), ("Stop a repeat", "UNIQUE", BLUE), ("Stop a silly value", "CHECK ( ... )", BLUE), ("Stop a link to nothing", "REFERENCES", PURPLE),
                                           ("Keep changes together", "BEGIN ... COMMIT", GRN2), ("Undo a mistake", "ROLLBACK", RED))):
        y = 58 + k * 59
        parts += [box(16, y, 608, 50, col, rx=10), text(32, y + 33, what, size=20, bold=True, anchor="start"), text(608, y + 33, tool, size=20, bold=True, mono=True, anchor="end", fill=col[1])]
    parts += [box(16, 416, 608, 50, AMBER, rx=10), text(320, 448, "Rules stop bad data. Transactions undo mistakes.", size=21, bold=True)]
    write("sql2-safe-tools.svg", ALT5["tools"], parts)


def section_6():
    """Section 6 Designing a Database. The tables are the small ones the lessons make; 19.99 is the real price of game 36."""
    def note(t):
        return [box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, t, size=20, bold=True)]

    def label(x, y, t, col):
        return text(x, y, t, size=20, bold=True, mono=True, fill=col[1])

    # 1. one messy table
    parts = [text(320, 38, "One messy table", size=26, bold=True),
             *grid(68, 60, ["customer", "city", "game", "price"], [["Vera", "Lakeside", "Racer", "20"], ["Vera", "Lakeside", "Puzzler", "10"], ["Sofia", "Hilltop", "Racer", "20"], ["Jack", "Hilltop", "Maze", "15"]],
                   [130, 140, 140, 94], size=19, rh=42, hl={(0, 1): AMBER, (1, 1): AMBER, (3, 2): RED, (3, 3): RED})]
    for k, (head, a, b, col) in enumerate((("Update", "Change one city,", "miss the other.", AMBER), ("Insert", "A new game has", "no customer.", BLUE), ("Delete", "Delete Jack and", "lose Maze too.", RED))):
        x = 16 + k * 208
        parts += [box(x, 286, 192, 112, col, rx=10), text(x + 96, 318, head, size=22, bold=True, fill=col[1]), text(x + 96, 351, a, size=19), text(x + 96, 379, b, size=19)]
    write("sql2-messy-table.svg", ALT6["messy"], parts + note("Repeated facts cause three kinds of trouble."))

    # 2. 1NF
    write("sql2-first-normal-form.svg", ALT6["nf1"], [
        text(320, 38, "First normal form (1NF)", size=26, bold=True), text(320, 78, "Before: a list in one cell", size=20, bold=True, fill=RED[1]),
        *grid(140, 92, ["player", "games"], [["Vera", "Racer, Puzzler"]], [140, 220], size=20, rh=46, hl={(0, 1): RED}),
        arrow("M320 194V226"), text(320, 256, "After: one value in each cell", size=20, bold=True, fill=GRN2[1]),
        *grid(140, 270, ["player", "game"], [["Vera", "Racer"], ["Vera", "Puzzler"]], [140, 220], size=20, rh=42, hl={(0, 1): GRN2, (1, 1): GRN2}),
        *note("One value in each cell.")])

    # 3. 2NF
    write("sql2-second-normal-form.svg", ALT6["nf2"], [
        text(320, 38, "Second normal form (2NF)", size=26, bold=True), text(320, 76, "The key is order_no and game_id", size=20),
        *grid(58, 90, ["order_no", "game_id", "title", "quantity"], [["1", "5", "Maze", "2"], ["2", "5", "Maze", "1"]], [134, 134, 130, 126], size=19, rh=40, hl={(0, 2): RED, (1, 2): RED}),
        text(320, 240, "title depends on game_id only, so it moves", size=20, bold=True), arrow("M180 250V276"), arrow("M460 250V276"),
        label(176, 304, "basket", BLUE), *grid(16, 316, ["order_no", "game_id", "quantity"], [["1", "5", "2"]], [110, 104, 110], size=18, rh=38),
        label(490, 304, "titles", PURPLE), *grid(374, 316, ["game_id", "title"], [["5", "Maze"]], [130, 120], size=18, rh=38),
        *note("Every other column depends on the whole key.")])

    # 4. 3NF
    write("sql2-third-normal-form.svg", ALT6["nf3"], [
        text(320, 38, "Third normal form (3NF)", size=26, bold=True),
        *grid(110, 62, ["order_no", "buyer", "city"], [["1", "Vera", "Lakeside"], ["2", "Vera", "Lakeside"]], [140, 140, 140], size=19, rh=42, hl={(0, 2): RED, (1, 2): RED}),
        text(320, 222, "city depends on buyer, not on order_no", size=20, bold=True), arrow("M180 232V260"), arrow("M460 232V260"),
        label(164, 290, "orders", BLUE), *grid(38, 304, ["order_no", "buyer"], [["1", "Vera"], ["2", "Vera"]], [130, 120], size=18, rh=34),
        label(476, 290, "buyers", PURPLE), *grid(346, 304, ["buyer", "city"], [["Vera", "Lakeside"]], [120, 140], size=18, rh=34),
        *note("No column depends on a column that is not a key.")])

    # 5. link table
    write("sql2-link-table.svg", ALT6["link"], [
        text(320, 38, "Many-to-many needs a link table", size=25, bold=True),
        label(112, 82, "players", BLUE), *grid(14, 94, ["player_id", "name"], [["1", "Ada"], ["2", "Ben"]], [118, 72], size=18, rh=42, hl={(0, 0): BLUE}),
        label(328, 82, "joined", GRN2), *grid(220, 94, ["player_id", "club_id"], [["1", "1"], ["1", "2"], ["2", "1"]], [120, 96], size=18, rh=42),
        label(536, 82, "clubs", PURPLE), *grid(448, 94, ["club_id", "club"], [["1", "Chess"], ["2", "Art"]], [96, 80], size=18, rh=42, hl={(0, 0): PURPLE}),
        arrow("M218 160H208"), arrow("M438 160H446"),
        text(320, 314, "Ada is in both clubs.", size=20), text(320, 346, "Chess has two players.", size=20),
        text(320, 388, "The key is player_id and club_id together.", size=20, bold=True),
        *note("Each row is one pair.")])

    # 6. ER diagram
    def entity(x, y, name, attrs, col):
        return [box(x, y, 192, 128, col, rx=10), label(x + 96, y + 30, name, col)] + [text(x + 96, y + 62 + i * 28, a, size=18, mono=True) for i, a in enumerate(attrs)]

    def foot(x, y, side):
        """A crow's foot touching a box at (x, y); side is where the line comes from"""
        dx, dy = {"l": (-22, 0), "r": (22, 0), "t": (0, -22)}[side]
        ends = ((x, y - 13), (x, y + 13)) if dy == 0 else ((x - 13, y), (x + 13, y))
        return "".join(f'<path d="M{x + dx} {y + dy}L{a} {b}" stroke="{LINE}" stroke-width="4" fill="none"/>' for a, b in ends)

    def line(d):
        return f'<path d="{d}" stroke="{LINE}" stroke-width="4" fill="none"/>'

    write("sql2-er-diagram.svg", ALT6["er"], [
        text(320, 38, "The shop as an ER diagram", size=26, bold=True),
        *entity(16, 66, "customers", ["customer_id", "first_name", "city"], BLUE), *entity(432, 66, "orders", ["order_id", "customer_id", "order_date"], GRN2),
        *entity(16, 254, "games", ["game_id", "title", "price"], PURPLE), *entity(432, 254, "order_items", ["order_id", "game_id", "quantity"], AMBER),
        line("M208 130H432"), foot(432, 130, "l"), line("M528 194V254"), foot(528, 254, "t"), line("M208 318H432"), foot(432, 318, "l"),
        text(320, 116, "one to many", size=18), text(320, 304, "one to many", size=18),
        *note("The crow's foot marks the many end.")])

    # 7. price paid
    parts = [text(320, 38, "Save the price paid", size=26, bold=True), text(164, 80, "On the day of the sale", size=20, bold=True), text(476, 80, "A month later", size=20, bold=True)]
    for x, price, col in ((24, "19.99", GRN2), (336, "24.99", RED)):
        parts += [label(x + 140, 116, "games", PURPLE), box(x, 128, 280, 66, col, rx=10), text(x + 140, 170, "price " + price, size=24, bold=True),
                  label(x + 140, 250, "order_items", BLUE), box(x, 262, 280, 66, GRN2, rx=10), text(x + 140, 304, "price_paid 19.99", size=24, bold=True)]
    parts += [arrow("M164 198V222"), text(320, 372, "The price changes. The old order does not.", size=20, bold=True)]
    write("sql2-price-paid.svg", ALT6["price"], parts + note("price_paid is a snapshot."))

    # 8. the project
    parts = [text(320, 38, "Fix the messy table", size=26, bold=True), label(320, 84, "signups", RED), box(100, 96, 440, 74, RED, rx=10),
             text(320, 127, "player, phone, event, day, fee", size=20, mono=True), text(320, 156, "names and numbers repeated", size=18), arrow("M320 178V212")]
    for x, name, attrs, col in ((16, "players", ["player_id", "name", "phone"], BLUE), (224, "entries", ["player_id", "event_id", "fee_paid"], GRN2), (432, "events", ["event_id", "name", "day, fee"], PURPLE)):
        parts += entity(x, 224, name, attrs, col)
    parts += [line("M208 288H224"), foot(224, 288, "l"), line("M416 288H432"), foot(416, 288, "r"), text(320, 388, "entries links players and events", size=20, bold=True)]
    write("sql2-design-project.svg", ALT6["project"], parts + note("Three tidy tables. Nothing is lost."))



def section_7():
    """Section 7 Views and Indexes. Prices are real values from shop-small.db; visit rows 18904 and 38904 are real visits of customer 777."""
    def note(t):
        return [box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, t, size=20, bold=True)]

    def label(x, y, t, col):
        return text(x, y, t, size=20, bold=True, mono=True, fill=col[1])

    # 1. what a view is
    write("sql2-view.svg", ALT7["view"], [
        text(320, 38, "A view is a saved query", size=26, bold=True),
        label(148, 80, "games", BLUE), text(148, 106, "the base table holds the rows", size=17),
        *grid(16, 118, ["title", "price"], [["Tiny Quest", "7.99"], ["Space Racer", "19.99"], ["Rocket Maze", "4.99"], ["Garden Club", "49.99"]], [170, 94], size=19, rh=40,
              hl={(r, c): GRN2 for r in (0, 2) for c in (0, 1)}),
        arrow("M288 218H322"),
        label(478, 80, "cheap_games", PURPLE), text(478, 106, "the view holds the query", size=17),
        panel(332, 118, 292, 100), *code_lines(346, 148, [[("SELECT ", KW), ("title, price", NAME)], [("FROM ", KW), ("games", NAME)], [("WHERE ", KW), ("price < ", NAME), ("10", NUM)]], size=19, lh=28),
        arrow("M478 224V250"),
        *grid(346, 258, ["title", "price"], [["Tiny Quest", "7.99"], ["Rocket Maze", "4.99"]], [170, 94], size=19, rh=40, hl={(r, c): GRN2 for r in (0, 1) for c in (0, 1)}),
        *note("Use the view like a table. It runs its query.")])

    # 2. always up to date
    parts = [text(320, 38, "A view is always up to date", size=26, bold=True), text(156, 76, "Before", size=21, bold=True), text(484, 76, "After the UPDATE", size=21, bold=True)]
    for x, price, rows, col in ((16, "29.99", [["Rocket Maze", "4.99"], ["Tiny Quest", "7.99"]], ("#eef1f5", LINE)), (344, "4.99", [["Drum Planet", "4.99"], ["Rocket Maze", "4.99"], ["Tiny Quest", "7.99"]], GRN2)):
        parts += [label(x + 140, 106, "games", BLUE), *grid(x, 116, ["title", "price"], [["Drum Planet", price]], [180, 100], size=19, rh=38, hl={(0, 1): col}),
                  arrow(f"M{x + 140} 198V222"), label(x + 140, 246, "cheap_games", PURPLE),
                  *grid(x, 256, ["title", "price"], rows, [180, 100], size=19, rh=36, hl={(0, 0): GRN2, (0, 1): GRN2} if len(rows) == 3 else None)]
    write("sql2-view-live.svg", ALT7["live"], parts + [arrow("M302 154H336")] + note("Change the table, and the view changes too."))

    # 3. full table scan
    scan = [["1", "7920"], ["2", "15839"], ["3", "3758"], ["...", "..."], ["18904", "777"], ["...", "..."]]
    write("sql2-full-scan.svg", ALT7["scan"], [
        text(320, 38, "A full table scan", size=26, bold=True), label(236, 78, "visits", BLUE),
        *grid(96, 90, ["visit_id", "customer_id"], scan, [130, 150], size=20, rh=42, hl={(4, 0): GRN2, (4, 1): GRN2}),
        arrow("M60 96V376", ), *[text(434, 160 + r * 42, t, size=20, bold=True, fill=c[1], anchor="start") for r, (t, c) in enumerate((("no", RED), ("no", RED), ("no", RED), ("no, no, no", RED), ("yes!", GRN2), ("keep looking", RED)))],
        *note("No index: check every row to the end.")])

    # 4. index
    write("sql2-index.svg", ALT7["index"], [
        text(320, 38, "An index is a sorted list", size=26, bold=True),
        text(150, 78, "Index on customer_id", size=20, bold=True, fill=PURPLE[1]), text(490, 78, "The visits table", size=20, bold=True, fill=BLUE[1]),
        *grid(16, 92, ["customer", "row"], [["776", "21225"], ["777", "18904"], ["777", "38904"], ["778", "16583"]], [140, 120], size=20, rh=44, hl={(r, c): GRN2 for r in (1, 2) for c in (0, 1)}),
        *grid(358, 92, ["visit_id", "customer_id"], [["1", "7920"], ["...", "..."], ["18904", "777"], ["...", "..."], ["38904", "777"], ["...", "..."]], [108, 158], size=20, rh=42, hl={(r, c): GRN2 for r in (2, 4) for c in (0, 1)}),
        arrow("M282 202L350 238"), arrow("M282 246L350 322"),
        text(146, 346, "In order, so 777", size=19), text(146, 372, "is quick to find.", size=19),
        *note("Find the value, then jump to its rows.")])

    # 5. scan and search
    parts = [text(320, 38, "Two plans for one search", size=26, bold=True), panel(16, 58, 608, 48), *code_lines(40, 89, [[("SELECT ", KW), ("* ", PUN), ("FROM ", KW), ("visits ", NAME), ("WHERE ", KW), ("customer_id = ", NAME), ("777", NUM), (";", PUN)]], size=19)]
    for x, head, plan, hit, col in ((16, "No index", ["SCAN visits"], range(6), RED), (330, "With an index", ["SEARCH visits", "USING INDEX", "visits_customer"], (2, 4), GRN2)):
        parts += [box(x, 122, 294, 272, col, rx=12), text(x + 147, 154, head, size=22, bold=True, fill=col[1])]
        parts += [text(x + 178, 206 + k * 30, t, size=18, bold=(k == 0), mono=True) for k, t in enumerate(plan)]
        parts += [box(x + 18, 176 + r * 34, 60, 26, col if r in hit else ("#ffffff", LINE), rx=4, sw=3 if r in hit else 2) for r in range(6)]
        parts += [text(x + 178, 330, "every row", size=20) if len(hit) == 6 else text(x + 178, 330, "only the rows", size=20), text(x + 178, 358, "is read" if len(hit) == 6 else "that match", size=20)]
    write("sql2-query-plan.svg", ALT7["plan"], parts + note("SCAN reads everything. SEARCH does not."))

    # 6. write cost
    parts = [text(320, 38, "What three indexes cost", size=26, bold=True), text(320, 74, "Add one visit", size=21)]
    parts += [box(16, 92, 190, 296, BLUE, rx=12), text(111, 126, "No index", size=22, bold=True, fill=BLUE[1]), box(36, 150, 150, 50, GRN2), text(111, 182, "table", size=20, bold=True),
              text(111, 336, "1 change", size=23, bold=True), box(226, 92, 398, 296, RED, rx=12), text(425, 126, "Three indexes", size=22, bold=True, fill=RED[1])]
    for k, t in enumerate(("table", "customer_id index", "game_id index", "visit_date index")):
        parts += [box(300, 142 + k * 44, 250, 38, GRN2 if k == 0 else AMBER, rx=8), text(425, 168 + k * 44, t, size=19, bold=True)]
    write("sql2-write-cost.svg", ALT7["cost"], parts + [text(425, 354, "4 changes", size=23, bold=True)] + note("More indexes mean slower INSERTs."))

    # 7. hidden column
    parts = [text(320, 38, "Do not hide the column", size=26, bold=True)]
    for y, code, plan, col, why in ((60, [[("WHERE ", KW), ("strftime", KW), ("(", PUN), ("'%Y'", STR), (", visit_date) = ", NAME), ("'2025'", STR)]], "SCAN", RED, "Work out the year of every date."),
                                    (236, [[("WHERE ", KW), ("visit_date ", NAME), ("BETWEEN", KW)], [("  '2025-01-01' ", STR), ("AND ", KW), ("'2025-12-31'", STR)]], "SEARCH", GRN2, "Jump to 2025 in the sorted dates.")):
        n = len(code)
        parts += [box(16, y, 608, 160, col, rx=12), panel(32, y + 14, 576, 30 + n * 28), *code_lines(48, y + 44, code, size=19, lh=28),
                  text(110, y + 132, plan, size=26, bold=True, mono=True, fill=col[1]), text(400, y + 131, why, size=20)]
    write("sql2-hidden-column.svg", ALT7["hidden"], parts + note("Leave the column on its own in WHERE."))

    # 8. the project
    parts = [text(320, 38, "Speed up the shop", size=26, bold=True), box(16, 58, 608, 170, PURPLE, rx=12), text(320, 90, "Part 1: a view", size=22, bold=True, fill=PURPLE[1])]
    for k, t in enumerate(("orders", "order_items", "games")):
        parts += [box(36, 104 + k * 39, 190, 33, BLUE, rx=8), text(131, 127 + k * 39, t, size=18, bold=True, mono=True)]
    parts += [arrow("M240 162H330"), box(346, 128, 250, 68, GRN2, rx=10), text(471, 170, "order_lines", size=23, bold=True, mono=True),
              box(16, 240, 608, 158, BLUE, rx=12), text(320, 274, "Part 2: an index", size=22, bold=True, fill=BLUE[1]),
              box(36, 298, 230, 76, RED, rx=10), text(151, 344, "SCAN", size=26, bold=True, mono=True), arrow("M280 336H360"), box(374, 298, 230, 76, GRN2, rx=10), text(489, 344, "SEARCH", size=26, bold=True, mono=True)]
    write("sql2-speed-project.svg", ALT7["project"], parts + note("Easier reports and faster searches."))


def section_8():
    """Section 8 Final Project: Shop Detective 2. Numbers are real values from shop-large.db.gz (FACTS in make_sql2_section8.py)."""
    def note(t):
        return [box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, t, size=20, bold=True)]

    def label(x, y, t, col, size=20):
        return text(x, y, t, size=size, bold=True, mono=True, fill=col[1])

    # 1. step query, then the bigger query
    write("sql2-case-plan.svg", ALT8["plan"], [
        text(320, 38, "Small steps to a big answer", size=26, bold=True),
        text(130, 78, "The table", size=21, bold=True), label(130, 104, "order_items", BLUE),
        *grid(16, 116, ["order_id", "quantity"], [["1", "3"], ["2", "1"], ["3", "1"], ["4", "3"], ["4", "1"]], [118, 110], size=19, rh=38, hl={(r, c): PURPLE for r in (3, 4) for c in (0, 1)}),
        arrow("M250 230H284"),
        text(398, 78, "Step 1", size=21, bold=True), text(398, 104, "add up each order", size=18),
        *grid(292, 116, ["order_id", "copies"], [["1", "3"], ["2", "1"], ["3", "1"], ["4", "4"], ["...", "..."]], [116, 96], size=19, rh=38, hl={(r, 1): GRN2 for r in range(4)} | {(3, 0): PURPLE}),
        arrow("M510 230H540"),
        text(582, 78, "Step 2", size=21, bold=True), text(582, 104, "average", size=18), box(546, 192, 78, 76, GRN2, rx=10), text(585, 238, "AVG", size=22, bold=True),
        text(130, 376, "one row =", size=18), text(130, 400, "one order line", size=18, bold=True), text(398, 376, "one row =", size=18), text(398, 400, "one order", size=18, bold=True),
        text(576, 376, "one row =", size=18), text(576, 400, "the shop", size=18, bold=True),
        *note("Test step 1 on its own, then use it in FROM.")])

    # 2. cross-check
    write("sql2-cross-check.svg", ALT8["cross"], [
        text(320, 38, "Find it in two ways", size=26, bold=True),
        box(16, 62, 294, 256, BLUE, rx=12), text(163, 98, "Way 1", size=23, bold=True, fill=BLUE[1]), text(163, 140, "LEFT JOIN", size=20, bold=True, mono=True), text(163, 170, "and IS NULL", size=20, bold=True, mono=True),
        text(163, 214, "count the empty orders", size=19), text(163, 288, "35", size=46, bold=True),
        box(330, 62, 294, 256, PURPLE, rx=12), text(477, 98, "Way 2", size=23, bold=True, fill=PURPLE[1]), text(477, 140, "100,000 orders", size=20), text(477, 172, "- 99,965 with lines", size=20),
        f'<path d="M380 188H574" stroke="{LINE}" stroke-width="3"/>', text(477, 288, "35", size=46, bold=True),
        box(170, 336, 300, 54, GRN2, rx=10), text(320, 371, "They agree", size=23, bold=True),
        *note("Two ways, one answer: you can trust it.")])

    # 3. the empty orders, one table at a time
    parts = [text(320, 38, "Add one table at a time", size=26, bold=True)]
    for k, (t, how, n, what, col) in enumerate((("orders", "start here", "100,000", "all the orders", BLUE), ("order_items", "LEFT JOIN, IS NULL", "35", "the empty orders", PURPLE), ("customers", "INNER JOIN", "35", "with a name and a city", GRN2))):
        y = 60 + k * 116
        parts += [box(16, y, 330, 88, col, rx=12), label(181, y + 38, t, col, 23), text(181, y + 68, how, size=19, bold=True),
                  arrow(f"M354 {y + 44}H392"), text(508, y + 40, n + " rows", size=24, bold=True), text(508, y + 68, what, size=19)]
        if k:
            parts.append(arrow(f"M181 {y - 25}V{y - 6}"))
    write("sql2-empty-orders.svg", ALT8["empty"], parts + note("After each join, check the number of rows."))

    # 4. total or average
    parts = [text(320, 38, "Is it a fair comparison?", size=26, bold=True)]
    for y, head, rows, top in ((58, "Total money", (("Brookfield", "1,022,928", 300), ("Stonehaven", "999,758", 293)), 0), (236, "Money for each customer", (("Brookfield", "409.66", 296), ("Stonehaven", "415.70", 300)), 1)):
        parts += [text(320, y + 24, head, size=22, bold=True)]
        for r, (city, val, w) in enumerate(rows):
            yy = y + 38 + r * 56
            col = GRN2 if r == top else BLUE
            parts += [text(16, yy + 31, city, size=20, bold=True, anchor="start"), box(152, yy, w, 46, col, rx=6), text(152 + w / 2, yy + 31, val, size=21, bold=True)]
        parts.append(text(548, y + 38 + top * 56 + 31, "ahead", size=20, bold=True, fill=GRN2[1]))
    parts += [text(320, 222, "2,497 customers in Brookfield, 2,405 in Stonehaven", size=19)]
    write("sql2-fair-comparison.svg", ALT8["fair"], parts + note("Different sizes? Compare averages, not totals."))

    # 5. the recipe database
    def table(x, name, cols, col, w=186):
        out = [box(x, 96, w, 50, col, rx=8), text(x + w / 2, 128, name, size=20, bold=True, mono=True, fill=col[1]), box(x, 146, w, 34 + len(cols) * 34, ("#ffffff", LINE), rx=6, sw=2)]
        return out + [text(x + w / 2, 180 + r * 38, c, size=18, mono=True, bold=c.endswith("_id")) for r, c in enumerate(cols)]
    foot = lambda x, d: [f'<path d="M{x - d * 32} 200H{x}M{x - d * 16} 200L{x} 186M{x - d * 16} 200L{x} 214" fill="none" stroke="{LINE}" stroke-width="3"/>']   # noqa: E731
    write("sql2-own-database.svg", ALT8["own"], [
        text(320, 38, "Plan before you build", size=26, bold=True), text(320, 72, "many recipes, many ingredients", size=19),
        *table(10, "recipes", ["recipe_id", "name"], BLUE, 170), *table(216, "recipe_items", ["recipe_id", "ingredient_id", "grams"], GRN2, 208), *table(460, "ingredients", ["ingredient_id", "name"], PURPLE, 170),
        *foot(216, 1), *foot(424, -1),
        text(95, 316, "parent table", size=19, bold=True, fill=BLUE[1]), text(320, 316, "link table", size=19, bold=True, fill=GRN2[1]), text(545, 316, "parent table", size=19, bold=True, fill=PURPLE[1]),
        box(100, 340, 440, 48, GRN2, rx=8), text(320, 371, "key: recipe_id + ingredient_id", size=20, bold=True, mono=True),
        *note("Build and fill the parents first.")])


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
    section_7()
    section_8()
