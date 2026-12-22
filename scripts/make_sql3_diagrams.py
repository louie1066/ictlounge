"""Draws the SVG diagrams for SQL Advanced into images/sql-course-3/. Run: python3 scripts/make_sql3_diagrams.py
Same look and helpers as SQL Intermediate (scripts/make_sql2_diagrams.py): 640 x 480, text 17px or larger, new file names only.
The <title> of each picture is its alt text (ALT1 in make_sql3_section1.py, ALT2 in make_sql3_section2.py, ALT3 in make_sql3_section3.py, ALT4 in make_sql3_section4.py). Add a function for each new section."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_diagrams import (LINE, BLUE, PURPLE, AMBER, RED, svg, text, box, arrow,  # noqa: E402
                               grid, panel, code_lines, KW, NAME, STR, NUM, PUN, GRN2)
from make_sql3_section1 import ALT1  # noqa: E402
from make_sql3_section2 import ALT2  # noqa: E402
from make_sql3_section3 import ALT3  # noqa: E402
from make_sql3_section4 import ALT4  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "sql-course-3"
OUT.mkdir(parents=True, exist_ok=True)


def write(name, alt, parts):
    (OUT / name).write_text(svg(alt, parts), encoding="utf-8")
    print("wrote", name)


def note(words):
    """The yellow line at the bottom of a picture"""
    return [box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, words, size=21, bold=True)]


def section_1():
    """Section 1 Queries in Steps. Numbers are real values from the shop files (FACTS in make_sql3_section1.py)."""
    # 1. a named step
    write("sql3-named-step.svg", ALT1["named"], [
        text(320, 38, "Name a step, then use it", size=26, bold=True),
        box(16, 58, 608, 150, AMBER, rx=12), text(34, 88, "Named step", size=20, bold=True, anchor="start", fill=AMBER[1]),
        panel(34, 100, 380, 94), *code_lines(50, 127, [[("WITH ", KW), ("dear ", STR), ("AS ", KW), ("(", PUN)], [("  SELECT ", KW), ("title, genre", NAME)], [("  ... ", PUN), ("WHERE ", KW), ("price > ", NAME), ("40", NUM), (")", PUN)]], size=19, lh=28),
        box(446, 112, 160, 70, ("#ffffff", AMBER[1]), rx=10), text(526, 142, "dear", size=23, bold=True, mono=True, fill=AMBER[1]), text(526, 170, "8 rows", size=19),
        box(16, 226, 608, 166, BLUE, rx=12), text(34, 256, "Main query", size=20, bold=True, anchor="start", fill=BLUE[1]),
        panel(34, 268, 380, 108), *code_lines(50, 300, [[("SELECT ", KW), ("genre, ", NAME), ("COUNT", KW), ("(*)", PUN)], [("FROM ", KW), ("dear", STR)], [("GROUP BY ", KW), ("genre", NAME), (";", PUN)]], size=20, lh=31),
        arrow("M526 186V288"),
        text(520, 318, "reads the step", size=19, bold=True), text(520, 344, "like a table", size=19, bold=True),
        *note("First find the games. Then count them.")])

    # 2. two steps
    parts = [text(320, 38, "Each step uses the one above", size=26, bold=True)]
    for k, (name, what, n, col) in enumerate((("order_items", "the table", "150 rows", ("#f1f5f9", LINE)), ("totals", "money for each order", "60 rows", AMBER), ("big", "only orders over 200", "7 rows", PURPLE), ("SELECT COUNT(*)", "the main query", "7", GRN2))):
        y = 58 + k * 88
        parts += [box(30, y, 580, 62, col, rx=10), text(48, y + 39, name, size=21, bold=True, mono=True, anchor="start"), text(256, y + 39, what, size=20, anchor="start"), text(592, y + 39, n, size=21, bold=True, anchor="end")]
        if k < 3:
            parts.append(arrow(f"M320 {y + 64}V{y + 84}"))
    write("sql3-two-steps.svg", ALT1["two"], parts + note("WITH once. A comma between the steps."))

    # 3. one step, two jobs
    write("sql3-use-twice.svg", ALT1["twice"], [
        text(320, 38, "Write it once, use it twice", size=26, bold=True),
        box(180, 58, 280, 84, AMBER, rx=12), text(320, 92, "counts", size=24, bold=True, mono=True, fill=AMBER[1]), text(320, 124, "18,147 rows, one per buyer", size=19),
        arrow("M250 146L170 184"), arrow("M390 146L470 184"),
        box(16, 190, 294, 96, BLUE, rx=12), text(163, 222, "Use 1: test each buyer", size=20, bold=True, fill=BLUE[1]), text(163, 260, "total > ...", size=22, mono=True),
        box(330, 190, 294, 96, PURPLE, rx=12), text(477, 222, "Use 2: the average", size=20, bold=True, fill=PURPLE[1]), text(477, 260, "5.51 orders", size=22, bold=True),
        arrow("M163 290L250 330"), arrow("M477 290L390 330"),
        box(150, 336, 340, 54, GRN2, rx=10), text(320, 371, "8,742 are above it", size=22, bold=True),
        *note("A change is made in one place only.")])

    # 4. how a recursive query counts
    parts = [text(320, 38, "Each row makes the next one", size=26, bold=True),
             panel(16, 60, 348, 186), *code_lines(32, 92, [[("WITH RECURSIVE", KW)], [("  count_up ", STR), ("AS ", KW), ("(", PUN)], [("SELECT ", KW), ("1 ", NUM), ("AS ", KW), ("n", NAME)], [("UNION ALL", KW)], [("SELECT ", KW), ("n + ", NAME), ("1 ", NUM), ("FROM ", KW), ("count_up", STR)], [("WHERE ", KW), ("n < ", NAME), ("5", NUM), (")", PUN)]], size=19, lh=28)]
    for k in range(5):
        y = 60 + k * 66
        parts += [box(420, y, 80, 46, AMBER if k == 0 else GRN2, rx=10), text(460, y + 32, str(k + 1), size=24, bold=True)]
        if k < 4:
            parts += [arrow(f"M460 {y + 48}V{y + 64}"), text(516, y + 62, "+ 1", size=19, bold=True, anchor="start")]
    parts += [text(512, 90, "starting row", size=18, bold=True, anchor="start", fill=AMBER[1]),
              box(16, 262, 348, 134, BLUE, rx=12), text(34, 292, "Row before is 4: 4 < 5, yes.", size=20, anchor="start"), text(34, 318, "Make 5.", size=20, bold=True, anchor="start"),
              text(34, 352, "Row before is 5: 5 < 5, no.", size=20, anchor="start"), text(34, 378, "Stop.", size=20, bold=True, anchor="start"),
              *note("UNION ALL puts all the rows in one list.")]
    write("sql3-recursive.svg", ALT1["recursive"], parts)

    # 5. the stopping rule
    parts = [text(320, 38, "Tell it when to stop", size=26, bold=True)]
    for x, head, sub, nums, last, col in ((16, "WHERE n < 5", "a stopping rule", "12345", "stops at 5", GRN2), (330, "no WHERE", "nothing to stop it", "1234567", "never ends", RED)):
        parts += [box(x, 58, 294, 336, col, rx=12), text(x + 147, 94, head, size=23, bold=True, mono=True, fill=col[1]), text(x + 147, 124, sub, size=20)]
        for k, n in enumerate(nums):
            cx, cy = x + 26 + (k % 4) * 62, 146 + (k // 4) * 64
            parts += [box(cx, cy, 52, 48, ("#ffffff", col[1]), rx=8), text(cx + 26, cy + 33, n, size=23, bold=True)]
        if last == "never ends":
            parts.append(text(x + 26 + 3 * 62 + 26, 146 + 64 + 33, "...", size=28, bold=True))
        parts.append(text(x + 147, 330, last, size=24, bold=True, fill=col[1]))
    parts += [text(163, 364, "5 rows, and the query is done", size=19), text(477, 364, "stopped by the time limit", size=19)]
    write("sql3-stopping-rule.svg", ALT1["stop"], parts + note("The rule must become false in the end."))

    # 6. the calendar
    write("sql3-calendar.svg", ALT1["gap"], [
        text(320, 38, "Find the missing month", size=26, bold=True),
        text(150, 78, "GROUP BY only", size=21, bold=True, fill=RED[1]),
        *grid(30, 92, ["month", "total"], [["2025-10", "2"], ["2025-11", "1"], ["2026-01", "3"]], [140, 100], size=21, rh=50),
        text(150, 330, "Where is December?", size=20, bold=True),
        arrow("M290 200H352"),
        text(486, 78, "Calendar + LEFT JOIN", size=21, bold=True, fill=GRN2[1]),
        *grid(366, 92, ["month", "total"], [["2025-10", "2"], ["2025-11", "1"], ["2025-12", "0"], ["2026-01", "3"]], [140, 100], size=21, rh=50, hl={(2, 0): AMBER, (2, 1): AMBER}),
        text(486, 376, "the zero row", size=20, bold=True, fill=AMBER[1]),
        *note("Start from the calendar, and keep every month.")])

    # 7. which tool
    parts = [text(320, 38, "Three tools for long queries", size=26, bold=True)]
    for k, (need, tool, col) in enumerate((("Name a step", [[("WITH ", KW), ("totals ", STR), ("AS ", KW), ("( ... )", PUN)]], AMBER), ("Add another step", [[("...", PUN), ("), ", PUN), ("big ", STR), ("AS ", KW), ("( ... )", PUN)]], BLUE),
                                           ("Make new rows", [[("WITH RECURSIVE ", KW), ("days ", STR), ("AS ", KW), ("(", PUN)], [("  start ", NAME), ("UNION ALL ", KW), ("next", NAME)], [("  WHERE ", KW), ("not finished yet )", NAME)]], GRN2))):
        y, h = 60 + k * 90, 74 if k < 2 else 150
        parts += [box(16, y, 608, h, col, rx=10), text(32, y + 45, need, size=20, bold=True, anchor="start", fill=col[1]), panel(226, y + 12, 384, h - 24), *code_lines(242, y + 44, tool, size=19, lh=32)]
    write("sql3-which-tool.svg", ALT1["tools"], parts + note("Build one step, test it, then add the next."))


def people(places, w=84, h=42, size=20):
    """Name boxes of the staff tree. places: {name: (centre x, top y, colour)}"""
    return [p for n, (x, y, col) in places.items() for p in (box(x - w / 2, y, w, h, col, rx=8), text(x, y + h * 0.68, n, size=size, bold=True))]


def section_2():
    """Section 2 Tables That Join Themselves. Real rows of the staff table in files/sql-course/shop-extra.db."""
    white = ("#ffffff", LINE)
    # 1. a self join
    write("sql3-self-join.svg", ALT2["self"], [
        text(320, 38, "One table, used twice", size=26, bold=True),
        text(156, 78, "staff AS e (workers)", size=20, bold=True, fill=BLUE[1]), text(484, 78, "staff AS m (managers)", size=20, bold=True, fill=PURPLE[1]),
        *grid(16, 92, ["name", "manager_id"], [["Cal", "1"], ["Bea", "1"], ["Edie", "2"], ["Dot", "2"]], [120, 160], size=20, rh=42, hl={(3, 0): BLUE, (3, 1): AMBER}),
        *grid(364, 92, ["staff_id", "name"], [["1", "Ada"], ["2", "Cal"], ["3", "Bea"], ["4", "Edie"]], [130, 120], size=20, rh=42, hl={(1, 0): AMBER, (1, 1): PURPLE}),
        arrow("M298 281L360 200"),
        text(320, 340, "Result", size=20, bold=True),
        box(180, 352, 140, 46, BLUE, rx=8), text(250, 382, "Dot", size=22, bold=True), box(320, 352, 140, 46, PURPLE, rx=8), text(390, 382, "Cal", size=22, bold=True),
        *note("The worker's manager_id is the manager's staff_id.")])

    # 2. inner or left
    write("sql3-left-self-join.svg", ALT2["left"], [
        text(320, 38, "Where is Ada?", size=26, bold=True),
        text(163, 80, "INNER JOIN", size=22, bold=True, fill=RED[1]), text(477, 80, "LEFT JOIN", size=22, bold=True, fill=GRN2[1]),
        *grid(33, 96, ["worker", "manager"], [["Cal", "Ada"], ["Bea", "Ada"], ["...", "..."]], [130, 130], size=21, rh=46),
        *grid(347, 96, ["worker", "manager"], [["Ada", "NULL"], ["Cal", "Ada"], ["Bea", "Ada"], ["...", "..."]], [130, 130], size=21, rh=46, hl={(0, 0): AMBER, (0, 1): AMBER}),
        text(163, 318, "13 people", size=22, bold=True), text(163, 346, "Ada is missing", size=20),
        text(477, 362, "14 people", size=22, bold=True), text(477, 390, "Ada has no manager", size=20),
        *note("LEFT JOIN keeps every worker, even the boss.")])

    # 3. the tree
    L1, L2, L3, L4, L5 = 58, 128, 198, 268, 338
    at = {"Ada": (300, L1, AMBER), "Bea": (150, L2, BLUE), "Cal": (450, L2, BLUE), "Gus": (96, L3, GRN2), "Lou": (206, L3, GRN2), "Dot": (350, L3, GRN2), "Edie": (512, L3, GRN2),
          "Joe": (58, L4, PURPLE), "Kit": (152, L4, PURPLE), "Ivy": (350, L4, PURPLE), "Fay": (462, L4, PURPLE), "Hal": (562, L4, PURPLE), "Nell": (58, L5, white), "Moe": (462, L5, white)}
    boss = {"Bea": "Ada", "Cal": "Ada", "Gus": "Bea", "Lou": "Bea", "Dot": "Cal", "Edie": "Cal", "Joe": "Gus", "Kit": "Gus", "Ivy": "Dot", "Fay": "Edie", "Hal": "Edie", "Nell": "Joe", "Moe": "Fay"}
    lines = [f'<path d="M{at[b][0]} {at[b][1] + 42}V{at[b][1] + 56}H{at[n][0]}V{at[n][1]}" fill="none" stroke="{LINE}" stroke-width="3"/>' for n, b in boss.items()]
    write("sql3-staff-tree.svg", ALT2["tree"], [text(320, 38, "The shop's staff tree", size=26, bold=True), *lines, *people(at), *note("Everyone has one manager, except Ada.")])

    # 4. walking down
    parts = [text(320, 38, "Walk down from Cal", size=26, bold=True)]
    for k, (head, names, col) in enumerate((("Starting row", ["Cal"], AMBER), ("Round 1", ["Edie", "Dot"], BLUE), ("Round 2", ["Fay", "Hal", "Ivy"], GRN2), ("Round 3", ["Moe"], PURPLE), ("Round 4", [], ("#f1f5f9", LINE)))):
        y = 56 + k * 70
        parts += [box(16, y, 608, 54, col, rx=10), text(34, y + 34, head, size=21, bold=True, anchor="start")]
        parts += people({n: (250 + j * 104, y + 7, white) for j, n in enumerate(names)}, h=40) if names else [text(208, y + 34, "nobody new, so stop", size=21, bold=True, anchor="start")]
        if k < 4:
            parts.append(arrow(f"M590 {y + 38}V{y + 68}"))
    write("sql3-walk-down.svg", ALT2["walk"], parts + note("7 people: Cal and everyone below him."))

    # 5. levels and paths
    parts = [text(320, 38, "One step down: + 1 level, + 1 name", size=26, bold=True)]
    for k, (n, path, col) in enumerate((("Ada", "Ada", AMBER), ("Cal", "Ada > Cal", BLUE), ("Dot", "Ada > Cal > Dot", GRN2), ("Ivy", "Ada > Cal > Dot > Ivy", PURPLE))):
        y = 96 + k * 78
        parts += [box(30 + k * 26, y, 90, 50, col, rx=8), text(75 + k * 26, y + 34, n, size=22, bold=True), text(252, y + 34, str(k + 1), size=24, bold=True), box(300, y, 324, 50, white, rx=8), text(316, y + 33, path, size=20, bold=True, anchor="start")]
        if k < 3:
            parts.append(arrow(f"M{88 + k * 26} {y + 52}V{y + 76}"))
    write("sql3-levels-paths.svg", ALT2["path"], parts + [text(252, 82, "level", size=20, bold=True, mono=True), text(316, 82, "path", size=20, bold=True, mono=True, anchor="start"), *note("ORDER BY path keeps each team together.")])

    # 6. the grid of genres and platforms
    names = list(GRID)
    write("sql3-grid.svg", ALT2["grid"], [
        text(320, 38, "Every pair, and the gaps", size=26, bold=True),
        *grid(16, 60, ["genre", "Console", "Handheld", "PC", "Phone"], [[n, *GRID[n]] for n in names], [150, 116, 122, 104, 116], size=20, rh=41, hl={(r, c + 1): AMBER for r, n in enumerate(names) for c in range(4) if GRID[n][c] == 0}),
        *note("7 x 4 = 28 pairs. 9 of them have no game.")])

    # 7. each pair once
    three = ["Edie", "Dot", "Gus"]
    parts = [text(320, 38, "Three ways to pair 3 people", size=26, bold=True)]
    for x, head, n, keep, col in ((16, "no test", 9, lambda a, b: True, RED), (222, "a <> b", 6, lambda a, b: a != b, AMBER), (428, "a < b", 3, lambda a, b: a < b, GRN2)):
        parts += [box(x, 58, 196, 338, col, rx=12), text(x + 98, 92, head, size=23, bold=True, mono=True, fill=col[1]), text(x + 98, 122, f"{n} pairs", size=21, bold=True)]
        parts += [text(x + 98, 152 + 27 * k, f"{three[a]} + {three[b]}", size=19) for k, (a, b) in enumerate([(a, b) for a in range(3) for b in range(3) if keep(a, b)])]
    write("sql3-pairs.svg", ALT2["pairs"], parts + note("a.staff_id < b.staff_id gives each pair once."))

    # 8. which tool
    parts = [text(320, 38, "One level, every level, every pair", size=26, bold=True)]
    for k, (need, eg, tool, col) in enumerate((("One level", "a person and their manager", "self join", BLUE), ("Every level", "the whole tree", "WITH RECURSIVE", GRN2), ("Every pair", "a grid of genres and platforms", "CROSS JOIN", PURPLE))):
        y = 60 + k * 114
        parts += [box(16, y, 608, 98, col, rx=12), text(34, y + 42, need, size=23, bold=True, anchor="start", fill=col[1]), text(34, y + 74, eg, size=19, anchor="start"),
                  panel(356, y + 22, 250, 54), text(481, y + 57, tool, size=22, bold=True, mono=True, fill=KW)]
    write("sql3-tree-tools.svg", ALT2["tools"], parts + note("Ask how many levels you need first."))


def section_3():
    """Section 3 Ranking with Windows. Real rows: shop-small, except the top 3 (shop-large)."""
    white = ("#ffffff", LINE)
    # 1. GROUP BY or OVER
    adv = [["Moon Quest", "49.99"], ["Comet Explorers", "24.99"], ["Garden Rescue", "7.99"], ["Tiny Quest", "7.99"]]
    write("sql3-over.svg", ALT3["over"], [
        text(320, 38, "One row, or every row?", size=26, bold=True),
        text(134, 80, "GROUP BY", size=23, bold=True, mono=True, fill=RED[1]), text(446, 80, "AVG(price) OVER ()", size=22, bold=True, mono=True, fill=GRN2[1]),
        *grid(16, 176, ["genre", "average"], [["Adventure", "22.74"]], [124, 112], size=20, rh=46, hl={(0, 1): AMBER}),
        text(134, 304, "4 rows become 1", size=20, bold=True), text(134, 332, "The games are gone", size=19),
        *grid(268, 96, ["title", "price", "average"], [[*r, "22.74"] for r in adv], [166, 82, 108], size=19, rh=46, hl={(r, 2): AMBER for r in range(4)}),
        text(446, 360, "All 4 rows are still there", size=20, bold=True), text(446, 386, "The average is beside each one", size=19),
        *note("A window function keeps every row.")])

    # 2. share of the total
    stock = [("Racing", 232), ("Puzzle", 165), ("Platform", 148), ("Strategy", 122), ("Adventure", 103), ("Sport", 101), ("Music", 5)]
    parts = [text(320, 38, "A share of 876 games in stock", size=26, bold=True)]
    for k, (name, n) in enumerate(stock):
        y = 58 + k * 49
        parts += [text(130, y + 28, name, size=20, bold=(k == 0), anchor="end"), box(142, y, max(6, n * 1.3), 40, AMBER if k == 0 else BLUE, rx=5, sw=2),
                  text(142 + n * 1.3 + 14, y + 28, f"{n}  =  {n * 100 / 876:.1f}%", size=20, bold=(k == 0), anchor="start")]
    write("sql3-share.svg", ALT3["share"], parts + note("Part x 100.0 / total = share"))

    # 3. partitions
    rows = [["Adventure", "Moon Quest", "49.99", "22.74"], ["Adventure", "Comet Explorers", "24.99", "22.74"], ["Adventure", "Garden Rescue", "7.99", "22.74"], ["Adventure", "Tiny Quest", "7.99", "22.74"], ["Music", "Drum Planet", "29.99", "29.99"],
            ["Sport", "Garden Club", "49.99", "28.99"], ["Sport", "Turbo Club", "29.99", "28.99"], ["Sport", "Jungle League", "24.99", "28.99"], ["Sport", "Candy League", "19.99", "28.99"], ["Sport", "Jungle Club", "19.99", "28.99"]]
    col = {"Adventure": BLUE, "Music": PURPLE, "Sport": GRN2}
    write("sql3-partition.svg", ALT3["partition"], [
        text(320, 38, "Each genre has its own window", size=26, bold=True),
        *grid(16, 58, ["genre", "title", "price", "average"], rows, [130, 178, 90, 110], size=18, rh=31, hl={(r, c): col[v[0]] for r, v in enumerate(rows) for c in (0, 3)}),
        *[p for a, b, words, cl in ((0, 4, "4 games", BLUE), (4, 5, "1 game", PURPLE), (5, 10, "5 games", GRN2)) for p in (
            f'<path d="M534 {94 + a * 31}H544V{84 + b * 31}H534" fill="none" stroke="{cl[1]}" stroke-width="3"/>', text(552, 89 + (a + b) * 15.5 + 7, words, size=19, bold=True, anchor="start", fill=cl[1]))],
        *note("PARTITION BY genre starts again for each genre.")])

    # 4. numbers and a tie-breaker
    top = [["1", "Cloud Run", "59.99"], ["2", "Lava Builder", "59.99"], ["3", "Neon Tactics", "59.99"], ["4", "Ocean Maze", "59.99"], ["5", "Tiny Dash", "59.99"], ["6", "Garden Club", "49.99"]]
    write("sql3-row-number.svg", ALT3["number"], [
        text(320, 38, "Number the rows", size=26, bold=True),
        panel(16, 54, 608, 46), *code_lines(34, 84, [[("ORDER BY ", KW), ("price ", NAME), ("DESC", KW), (", ", PUN), ("title", STR)]], size=22),
        *grid(16, 112, ["place", "title", "price"], top, [90, 170, 100], size=20, rh=41, hl={**{(r, 0): AMBER for r in range(6)}, **{(r, 1): GRN2 for r in range(5)}}),
        box(400, 154, 224, 120, GRN2, rx=10), text(512, 188, "The same price,", size=20, bold=True), text(512, 216, "so the title decides:", size=20, bold=True), text(512, 250, "C, L, N, O, T", size=21, bold=True, fill=GRN2[1]),
        box(400, 300, 224, 92, BLUE, rx=10), text(512, 338, "A lower price", size=20, bold=True), text(512, 366, "comes after them", size=20, bold=True),
        *note("title is the tie-breaker.")])

    # 5. ties
    sport = [["Turbo Club", "10", "1", "1", "1"], ["Candy League", "8", "2", "2", "2"], ["Garden Club", "8", "3", "2", "2"], ["Jungle Club", "6", "4", "4", "3"], ["Jungle League", "2", "5", "5", "4"]]
    write("sql3-ties.svg", ALT3["ties"], [
        text(320, 38, "What happens to a tie?", size=26, bold=True),
        text(312, 80, "ROW_", size=18, bold=True, mono=True), text(312, 102, "NUMBER", size=18, bold=True, mono=True), text(428, 102, "RANK", size=18, bold=True, mono=True), text(552, 80, "DENSE_", size=18, bold=True, mono=True), text(552, 102, "RANK", size=18, bold=True, mono=True),
        *grid(16, 112, ["title", "sold", "", "", ""], sport, [160, 74, 124, 108, 140], size=21, rh=44, hl={**{(r, 1): AMBER for r in (1, 2)}, **{(r, 2): RED for r in (1, 2)}, **{(r, c): GRN2 for r in (1, 2) for c in (3, 4)}, (3, 3): BLUE, (3, 4): BLUE}),
        text(312, 398, "tie is split", size=18, bold=True, fill=RED[1]), text(428, 398, "gap: no 3", size=18, bold=True, fill=BLUE[1]), text(552, 398, "no gap", size=18, bold=True, fill=BLUE[1]),
        *note("Decide what a tie should do, then choose.")])

    # 6. filter a step
    parts = [text(320, 38, "Why WHERE cannot see the place", size=26, bold=True),
             text(150, 78, "One query", size=22, bold=True, fill=RED[1]), text(478, 78, "With a named step", size=22, bold=True, fill=GRN2[1])]
    for k, (word, what, cl) in enumerate((("1. FROM", "get the rows", white), ("2. WHERE", "no place yet!", RED), ("3. OVER", "makes the place", AMBER))):
        y = 94 + k * 100
        parts += [box(16, y, 268, 78, cl, rx=10), text(150, y + 33, word, size=22, bold=True, mono=True), text(150, y + 62, what, size=20)]
        if k < 2:
            parts.append(arrow(f"M150 {y + 80}V{y + 98}"))
    parts += [box(332, 94, 292, 126, AMBER, rx=10), text(478, 126, "ranked AS (...)", size=22, bold=True, mono=True), text(478, 160, "RANK() OVER (...)", size=20, mono=True), text(478, 194, "makes the place first", size=20),
              arrow("M478 224V256"),
              box(332, 260, 292, 112, GRN2, rx=10), text(478, 292, "FROM ranked", size=22, bold=True, mono=True), text(478, 324, "WHERE place <= 3", size=22, bold=True, mono=True), text(478, 356, "now it works", size=20)]
    write("sql3-filter-step.svg", ALT3["filter"], parts + note("Rank in a step. Then filter the step."))

    # 7. top 3 in each genre
    parts = [text(320, 38, "Every genre has its own top 3", size=26, bold=True)]
    y = 56
    for name, cl, rows in (("Racing", BLUE, [("1", "Ocean Dash", "379"), ("2", "River Pilots", "374"), ("3", "Puppy Pilots", "373")]),
                           ("Sport", GRN2, [("1", "Planet League", "367"), ("1", "Volcano Club", "367"), ("3", "Garden League", "361"), ("3", "Laser Club 2", "361")]), ("Music", PURPLE, [("1", "Drum Planet", "290")])):
        h = len(rows) * 36 + 10
        parts += [box(16, y, 608, h, cl, rx=10), text(34, y + h / 2 + 7, name, size=22, bold=True, anchor="start", fill=cl[1])]
        for k, (p, t, n) in enumerate(rows):
            ry = y + 4 + k * 36
            parts += [box(146, ry + 2, 42, 34, white, rx=6, sw=2), text(167, ry + 27, p, size=20, bold=True), text(204, ry + 27, t, size=20, anchor="start"), text(420, ry + 27, n, size=20, anchor="end")]
        parts.append(text(524, y + h / 2 + 7, {"Racing": "3 rows", "Sport": "4 rows (ties)", "Music": "only 1 game"}[name], size=20, bold=True))
        y += h + 8
    write("sql3-top-3.svg", ALT3["top"], parts + note("With RANK, a tie can give more than 3 rows."))

    # 8. which tool
    parts = [text(320, 38, "Which tool do you need?", size=26, bold=True)]
    for k, (need, tool, cl) in enumerate((("One row for each group", "GROUP BY", PURPLE), ("Every row, plus a total", "SUM(...) OVER (...)", BLUE), ("Numbers with no repeats", "ROW_NUMBER()", AMBER), ("Places that can be shared", "RANK(), DENSE_RANK()", GRN2))):
        y = 58 + k * 86
        parts += [box(16, y, 608, 74, cl, rx=12), text(32, y + 44, need, size=20, bold=True, anchor="start", fill=cl[1]), panel(320, y + 13, 290, 48), text(465, y + 44, tool, size=20, bold=True, mono=True, fill=KW)]
    write("sql3-window-tools.svg", ALT3["tools"], parts + note("Add PARTITION BY to start again for each group."))


def section_4():
    """Section 4 Change over Time. Real rows of files/sql-course/shop-small.db."""
    white = ("#ffffff", LINE)
    # 1. a running total
    parts = [text(320, 38, "Each row adds to the total", size=26, bold=True),
             text(110, 84, "month", size=20, bold=True), text(300, 84, "orders", size=20, bold=True), text(520, 84, "running total", size=20, bold=True)]
    for k, (m, n, t) in enumerate((("January", 2, 2), ("February", 2, 4), ("March", 5, 9), ("April", 1, 10))):
        y = 98 + k * 78
        parts += [box(16, y, 190, 52, white, rx=8), text(110, y + 35, m, size=22, bold=True), box(250, y, 100, 52, BLUE, rx=8), text(300, y + 36, str(n), size=25, bold=True),
                  arrow(f"M356 {y + 26}H458"), text(406, y + 18, f"+ {n}", size=20, bold=True), box(466, y, 108, 52, GRN2, rx=8), text(520, y + 36, str(t), size=25, bold=True)]
        if k < 3:
            parts.append(arrow(f"M520 {y + 54}V{y + 76}"))
    write("sql3-running-total.svg", ALT4["running"], parts + note("ORDER BY month goes inside OVER."))

    # 2. start again each year
    write("sql3-restart-total.svg", ALT4["restart"], [
        text(320, 38, "A new year, a new total", size=26, bold=True),
        *grid(16, 60, ["year", "month", "orders", "running"], [["2025", "2025-10", "2", "27"], ["2025", "2025-11", "1", "28"], ["2026", "2026-01", "3", "3"], ["2026", "2026-02", "2", "5"]], [90, 130, 100, 110], size=21, rh=54,
              hl={(r, c): (BLUE if r < 2 else GRN2) for r in range(4) for c in (0, 3)}),
        text(538, 172, "2025 ends", size=20, bold=True, fill=BLUE[1]), text(538, 200, "at 28", size=20, bold=True, fill=BLUE[1]),
        text(538, 270, "2026 starts", size=20, bold=True, fill=GRN2[1]), text(538, 298, "again at 3", size=20, bold=True, fill=GRN2[1]),
        panel(16, 346, 608, 50), *code_lines(34, 378, [[("PARTITION BY ", KW), ("year ", NAME), ("ORDER BY ", KW), ("month", NAME)]], size=22),
        *note("PARTITION BY first. Then ORDER BY.")])

    # 3. LAG and LEAD
    parts = [text(320, 38, "Look back, or look forward", size=26, bold=True)]
    for k, (m, n, cl) in enumerate((("February", "2", BLUE), ("March", "5", AMBER), ("April", "1", PURPLE))):
        y = 66 + k * 92
        parts += [box(170, y, 300, 62, cl, rx=10), text(190, y + 40, m, size=23, bold=True, anchor="start"), text(440, y + 41, n, size=26, bold=True)]
    parts += [arrow("M164 184C100 170 100 110 162 98"), text(60, 128, "LAG", size=23, bold=True, mono=True, fill=BLUE[1]), text(60, 156, "gets 2", size=20),
              arrow("M476 194C540 208 540 268 478 280"), text(580, 230, "LEAD", size=23, bold=True, mono=True, fill=PURPLE[1]), text(580, 258, "gets 1", size=20),
              text(60, 206, "this row", size=19, bold=True, fill=AMBER[1]),
              box(110, 338, 420, 58, GRN2, rx=10), text(320, 375, "Change in March: 5 - 2 = 3", size=23, bold=True), *note("New minus old gives the change.")]
    write("sql3-lag-lead.svg", ALT4["lag"], parts)

    # 4. the missing month
    write("sql3-missing-month.svg", ALT4["missing"], [
        text(320, 38, "LAG goes back one row", size=26, bold=True),
        text(156, 80, "No calendar", size=22, bold=True, fill=RED[1]), text(484, 80, "With a calendar step", size=22, bold=True, fill=GRN2[1]),
        *grid(16, 96, ["month", "orders", "LAG"], [["2025-11", "1", "2"], ["2026-01", "3", "1"]], [116, 92, 72], size=20, rh=52, hl={(0, 1): AMBER, (1, 2): AMBER}),
        text(156, 286, "January looks at", size=20), text(156, 314, "November: wrong", size=20, bold=True, fill=RED[1]),
        *grid(344, 96, ["month", "orders", "LAG"], [["2025-11", "1", "2"], ["2025-12", "0", "1"], ["2026-01", "3", "0"]], [116, 92, 72], size=20, rh=52, hl={(1, 1): AMBER, (2, 2): AMBER}),
        text(484, 338, "January looks at", size=20), text(484, 366, "December: right", size=20, bold=True, fill=GRN2[1]),
        *note("Give every month a row, even with 0.")])

    # 5. days between orders
    parts = [text(320, 38, "How long did customer 1 wait?", size=26, bold=True)]
    for k, (d, gap) in enumerate((("10 Feb 2025", None), ("3 June 2025", 113), ("20 Oct 2025", 139), ("9 Aug 2026", 293))):
        y = 58 + k * 90
        parts += [box(40, y, 220, 58, BLUE, rx=10), text(150, y + 38, d, size=23, bold=True)]
        if gap:
            parts += [arrow(f"M150 {y - 30}V{y - 4}"), box(330, y, 270, 58, GRN2, rx=10), text(465, y + 38, f"{gap} days", size=23, bold=True)]
        else:
            parts += [box(330, y, 270, 58, ("#f1f5f9", LINE), rx=10), text(465, y + 38, "NULL (first order)", size=21, bold=True)]
    write("sql3-days-between.svg", ALT4["days"], parts + note("JULIANDAY(new) - JULIANDAY(old)"))

    # 6. a moving average
    parts = [text(320, 38, "The frame moves down", size=26, bold=True)]
    for x, frame, avg, cl, sums in ((16, (0, 3), "3.0", GRN2, "(2 + 2 + 5) / 3"), (330, (1, 4), "2.7", PURPLE, "(2 + 5 + 1) / 3")):
        parts += [box(x, 56, 294, 340, white, rx=12), text(x + 147, 88, "Average for " + ("March" if frame[0] == 0 else "April"), size=21, bold=True, fill=cl[1])]
        for k, (m, n) in enumerate((("Jan", "2"), ("Feb", "2"), ("Mar", "5"), ("Apr", "1"), ("May", "1"))):
            y, inside = 102 + k * 42, frame[0] <= k < frame[1]
            parts += [box(x + 50, y, 194, 36, cl if inside else ("#f1f5f9", "#cbd5e1"), rx=6, sw=2), text(x + 84, y + 26, m, size=20, bold=inside, anchor="start"), text(x + 208, y + 26, n, size=21, bold=inside)]
        parts += [text(x + 147, 342, sums, size=21), text(x + 147, 378, f"= {avg}", size=24, bold=True, fill=cl[1])]
    write("sql3-moving-average.svg", ALT4["moving"], parts + note("2 PRECEDING + this row = 3 rows"))

    # 7. a pivot table
    write("sql3-pivot.svg", ALT4["pivot"], [
        text(320, 38, "Turn a long list on its side", size=26, bold=True),
        text(146, 78, "Long list", size=22, bold=True), text(486, 78, "Pivot table", size=22, bold=True),
        *grid(16, 92, ["genre", "year", "sold"], [["Racing", "2025", "29"], ["Racing", "2026", "22"], ["Sport", "2025", "13"], ["Sport", "2026", "21"]], [100, 84, 76], size=21, rh=52, hl={(0, 2): BLUE, (2, 2): BLUE, (1, 2): GRN2, (3, 2): GRN2}),
        arrow("M286 222H338"),
        *grid(350, 144, ["genre", "2025", "2026"], [["Racing", "29", "22"], ["Sport", "13", "21"]], [106, 84, 84], size=21, rh=52, hl={(r, c): cl for r in (-1, 0, 1) for c, cl in ((1, BLUE), (2, GRN2))}),
        text(146, 382, "a row for each year", size=20), text(486, 340, "a column for each year", size=20, bold=True),
        *note("GROUP BY makes rows. CASE makes columns.")])

    # 8. which tool
    parts = [text(320, 38, "Which tool do you need?", size=26, bold=True)]
    for k, (need, tool, cl) in enumerate((("Growth so far", "SUM + ORDER BY", GRN2), ("The row before", "LAG(...)", BLUE), ("Days between dates", "JULIANDAY(...)", PURPLE), ("The trend", "AVG + ROWS", AMBER), ("Years across the top", "SUM(CASE ...)", RED))):
        y = 56 + k * 70
        parts += [box(16, y, 608, 60, cl, rx=12), text(32, y + 38, need, size=21, bold=True, anchor="start", fill=cl[1]), panel(330, y + 8, 280, 44), text(470, y + 38, tool, size=21, bold=True, mono=True, fill=KW)]
    write("sql3-time-tools.svg", ALT4["tools"], parts + note("Check for missing months first."))


# Games for each genre on Console, Handheld, PC and Phone, read from the file
def _grid():
    import sqlite3
    db = sqlite3.connect(Path(__file__).resolve().parent.parent / "files" / "sql-course" / "shop-extra.db")
    return {g: tuple(db.execute("SELECT COUNT(*) FROM games WHERE genre = ? AND platform = ?", (g, p)).fetchone()[0] for p in ("Console", "Handheld", "PC", "Phone"))
            for (g,) in db.execute("SELECT DISTINCT genre FROM games ORDER BY genre")}


GRID = _grid()

if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
