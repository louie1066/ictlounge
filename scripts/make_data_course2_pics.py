"""Draws the diagrams (640 x 480) and section pictures (480 x 340) of Data Analysis Intermediate into images/data-course-2/. Run: python3 scripts/make_data_course2_pics.py
The look and helpers of the SQL courses (scripts/make_sql_diagrams.py). Alt text comes from ALT in the section script. Never edit the SVGs by hand."""
from make_sql_diagrams import LINE, BLUE, PURPLE, GREEN, AMBER, RED, GREY, svg, text, box, arrow, grid, panel, code_lines, KW, NAME, STR, NUM, PUN
from data_course2_lib import ROOT, DB
from make_data_course2_section1 import ALT
import section_pics_lib as sp

OUT = ROOT / "images" / "data-course-2"
WHITE = ("#ffffff", LINE)


def write(name, alt, parts):
    (OUT / f"{name}.svg").write_text(svg(alt, parts), encoding="utf-8")
    print("wrote", name)


def section_1():
    # 1. spreadsheet or database
    parts = [text(320, 38, "Spreadsheet or database?", size=26, bold=True),
             box(16, 60, 292, 326, GREEN), text(162, 94, "One Excel sheet", size=22, bold=True, fill=GREEN[1])]
    for r in range(5):
        for c in range(4):
            parts.append(f'<rect x="{40 + c * 61}" y="{112 + r * 30}" width="61" height="30" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>')
    parts += [text(162, 294, "at most 1,048,576 rows", size=20, bold=True), text(162, 328, "You scroll and look.", size=20), text(162, 360, "Big files get slow.", size=20),
              box(332, 60, 292, 326, BLUE), text(478, 94, "Database", size=22, bold=True, fill=BLUE[1])]
    for k, name in enumerate(("trips", "stations", "members")):
        n = DB.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
        parts += [box(352, 112 + k * 50, 252, 40, WHITE, rx=6, sw=2), text(366, 139 + k * 50, name, size=19, anchor="start", mono=True, bold=True), text(590, 139 + k * 50, f"{n:,} rows", size=18, anchor="end")]
    parts += [text(478, 294, "many tables", size=20, bold=True), text(478, 328, "You ask. It finds.", size=20), text(478, 360, "Many people can use it.", size=20),
              box(16, 404, 608, 60, AMBER, rx=10), text(320, 442, "Small list: a sheet. Big, shared data: a database.", size=22, bold=True)]
    write("sheet-or-database", ALT["limit"], parts)

    # 2. schema: every table with its real columns
    def table(x, y, w, name, columns, col):
        out = [box(x, y, w, 34 + 25 * len(columns) + 8, WHITE, rx=8, sw=2), f'<path d="M{x} {y + 34}V{y + 8}Q{x} {y} {x + 8} {y}H{x + w - 8}Q{x + w} {y} {x + w} {y + 8}V{y + 34}Z" fill="{col[0]}" stroke="{col[1]}" stroke-width="2"/>',
               text(x + w / 2, y + 25, name, size=20, bold=True, mono=True, fill=col[1])]
        for k, c in enumerate(columns):
            out.append(text(x + 12, y + 56 + k * 25, c, size=17, anchor="start", mono=True, bold=(k == 0)))
        return out
    colsof = {t: [r[1] for r in DB.execute(f"PRAGMA table_info({t})")] for t in ("stations", "bikes", "members", "trips", "repairs", "weather")}
    parts = [text(320, 36, "The schema of the bikes database", size=26, bold=True),
             *table(16, 58, 180, "stations", colsof["stations"], BLUE), *table(230, 58, 180, "trips", colsof["trips"], AMBER), *table(444, 58, 180, "bikes", colsof["bikes"], GREEN),
             *table(16, 260, 180, "members", colsof["members"], PURPLE), *table(444, 214, 180, "repairs", colsof["repairs"], GREEN), *table(230, 306, 180, "weather", colsof["weather"], GREY),
             arrow("M228 137H204"), arrow("M412 160H428V108H438"), arrow("M228 186H214V280H202"),
             arrow("M534 212V180"), arrow("M106 258V231"),
             box(16, 436, 608, 38, AMBER, rx=8), text(320, 462, "An arrow goes from a foreign key to its table.", size=20, bold=True)]
    write("bikes-schema", ALT["schema"], parts)

    # 3. primary and foreign key
    trips = [list(r) for r in DB.execute("SELECT trip_id, station_id, minutes FROM trips LIMIT 5")]
    assert [t[1] for t in trips] == [5, 6, 1, 1, 1], trips   # the alt text says so
    parts = [text(320, 38, "A key links two tables", size=26, bold=True),
             text(140, 80, "trips", size=22, bold=True, mono=True), text(505, 80, "stations", size=22, bold=True, mono=True),
             *grid(16, 92, ["trip_id", "station_id"], trips and [t[:2] for t in trips], [112, 140], size=19, rh=42, hl={(r, 1): AMBER for r in (-1, 2, 3, 4)}),
             *grid(386, 92, ["station_id", "name"], [[1, "Harbour"], [2, "Castle"], [3, "Market"]], [138, 100], size=19, rh=42, hl={(-1, 0): BLUE, (0, 0): BLUE, (0, 1): BLUE}),
             *(arrow(f"M272 {92 + 42 * (r + 1) + 21}H326V155" + ("H378" if r == 2 else ""), head=(r == 2)) for r in (2, 3, 4)),
             box(16, 366, 290, 98, AMBER, rx=10), text(161, 398, "Foreign key", size=22, bold=True, fill=AMBER[1]), text(161, 426, "It can repeat:", size=20), text(161, 452, "1, 1, 1", size=20, bold=True),
             box(334, 366, 290, 98, BLUE, rx=10), text(479, 398, "Primary key", size=22, bold=True, fill=BLUE[1]), text(479, 426, "It never repeats:", size=20), text(479, 452, "1, 2, 3", size=20, bold=True)]
    write("primary-and-foreign-key", ALT["keys"], parts)

    # 4. SELECT chooses columns, WHERE chooses rows
    rowsx = [[11, 5, 20], [12, 1, 75], [13, 3, 41], [14, 1, 90]]
    hl = {(r, c): GREEN for r in (1, 3) for c in range(3)} | {(-1, 0): BLUE, (-1, 2): BLUE}
    parts = [text(320, 38, "Choose columns, choose rows", size=26, bold=True),
             *grid(16, 62, ["trip_id", "station_id", "minutes"], rowsx, [100, 134, 104], size=19, rh=42, hl=hl),
             panel(374, 62, 250, 120), *code_lines(388, 96, [[("SELECT ", KW), ("trip_id,", NAME)], [("  minutes", NAME)], [("FROM ", KW), ("trips", NAME)]], size=19, lh=28), 
             panel(374, 190, 250, 82), *code_lines(388, 224, [[("WHERE ", KW), ("minutes ", NAME), ("> ", PUN), ("60", NUM), (";", PUN)]], size=19),
             text(499, 256, "keeps the green rows", size=18, fill="#ffffff"),
             arrow("M185 278V312"), *grid(83, 320, ["trip_id", "minutes"], [[12, 75], [14, 90]], [100, 104], size=19, rh=42, hl={(r, c): GREEN for r in (0, 1) for c in (0, 1)}),
             box(324, 320, 300, 58, BLUE, rx=10), text(474, 356, "SELECT: which columns", size=21, bold=True, fill=BLUE[1]),
             box(324, 390, 300, 58, GREEN, rx=10), text(474, 426, "WHERE: which rows", size=21, bold=True, fill=GREEN[1])]
    write("select-and-where", ALT["select"], parts)

    # 5. AND
    parts = [text(320, 38, "AND: both must be true", size=26, bold=True), panel(110, 56, 420, 48), *code_lines(140, 87, [[("bikes ", NAME), ("> ", PUN), ("10 ", NUM), ("AND ", KW), ("bikes ", NAME), ("< ", PUN), ("30", NUM)]], size=22),
             text(120, 142, "Station", size=20, bold=True), text(284, 142, "bikes > 10", size=20, bold=True), text(424, 142, "bikes < 30", size=20, bold=True), text(560, 142, "Result", size=20, bold=True)]
    for k, (name, n) in enumerate((("Park", 12), ("Harbour", 40), ("Northgate", 10))):
        assert DB.execute("SELECT bikes FROM stations WHERE name = ?", (name,)).fetchone()[0] == n
        a, b, y = n > 10, n < 30, 158 + k * 76
        parts += [box(16, y, 200, 62, WHITE, rx=8, sw=2), text(116, y + 39, f"{name}: {n}", size=21, bold=True)]
        for x, ok, words in ((224, a, ("true", "false")), (364, b, ("true", "false")), (504, a and b, ("stays", "goes"))):
            col = GREEN if ok else RED
            parts += [box(x, y, 120, 62, col, rx=8), text(x + 60, y + 39, words[0] if ok else words[1], size=21, bold=True, fill=col[1])]
    parts += [box(16, 402, 608, 62, AMBER, rx=10), text(320, 441, "One false is enough to lose the row.", size=22, bold=True)]
    write("and-both-true", ALT["and"], parts)

    # 6. sort, then limit
    start = [["Harbour", 40], ["Castle", 20], ["Market", 25], ["University", 30], ["Station Road", 35]]
    assert all(DB.execute("SELECT bikes FROM stations WHERE name = ?", (a,)).fetchone()[0] == b for a, b in start)
    order = sorted(start, key=lambda x: -x[1])
    w = [114, 68]
    parts = [text(320, 38, "Sort first, then keep the top", size=26, bold=True)]
    for x, head, data, hl in ((8, "As stored", start, {}), (229, "ORDER BY", order, {(r, c): GREEN for r in range(3) for c in range(2)}), (450, "LIMIT 3", order[:3], {(r, c): GREEN for r in range(3) for c in range(2)})):
        parts += [text(x + 91, 84, head, size=20, bold=True, mono=head != "As stored"), *grid(x, 98, ["name", "bikes"], data, w, size=17, rh=42, hl=hl)]
    parts += [arrow("M194 224H221"), arrow("M415 224H442"),
              panel(100, 368, 440, 44), *code_lines(120, 397, [[("ORDER BY ", KW), ("bikes ", NAME), ("DESC ", KW), ("LIMIT ", KW), ("3", NUM), (";", PUN)]], size=21),
              box(16, 424, 608, 46, AMBER, rx=10), text(320, 454, "LIMIT keeps the first rows, so sort before it.", size=21, bold=True)]
    write("sort-then-limit", ALT["order"], parts)

    # 7. aggregate functions and an empty value
    parts = [text(320, 38, "Many rows, one answer", size=26, bold=True),
             *grid(24, 74, ["trip_id", "minutes"], [[1, 10], [2, 20], [3, ""], [4, 30]], [110, 116], size=20, rh=48, hl={(2, 1): RED}),
             text(137, 344, "Trip 3 has no minutes.", size=19, bold=True, fill=RED[1])]
    for k, (code, ans, why, col) in enumerate((("COUNT(*)", "4", "every row", BLUE), ("SUM(minutes)", "60", "10 + 20 + 30", GREEN), ("AVG(minutes)", "20", "60 / 3, not 60 / 4", PURPLE))):
        y = 68 + k * 96
        parts += [arrow(f"M256 {y + 42}H292"), box(300, y, 324, 84, col, rx=10), text(316, y + 35, code, size=21, bold=True, mono=True, anchor="start", fill=col[1]), text(316, y + 66, why, size=19, anchor="start"), text(604, y + 54, ans, size=32, bold=True, anchor="end")]
    parts += [box(16, 384, 608, 78, AMBER, rx=10), text(320, 416, "SUM and AVG leave out the empty value.", size=22, bold=True), text(320, 446, "Empty means “we do not know”. It is not zero.", size=20)]
    write("many-rows-one-answer", ALT["aggregate"], parts)

    # Section picture
    from make_data_course2_course import SECTIONS
    p = sp.Pic(SECTIONS[0][3])
    for r in range(6):
        for c in range(3):
            p.rect(24 + c * 48, 40 + r * 32, 48, 32, sp.GREEN if r == 0 else sp.WHITE, 0, 2)
    p.line("M182 136H232")
    p.rect(246, 24, 214, 226, sp.BLUE, 12)
    for k, name in enumerate(("trips", "stations", "bikes")):
        p.rect(264, 44 + k * 66, 178, 52, sp.WHITE, 8, 2)
        p.text(353, 77 + k * 66, name, 21, True, True)
    p.rect(14, 276, 452, 46, sp.AMBER)
    p.text(240, 307, "SELECT, WHERE, COUNT", 21, True)
    (OUT / f"{SECTIONS[0][2]}.svg").write_text(p.svg(), encoding="utf-8")


def sections(only=()):
    """Sections 2 to 10: the diagrams are in PICS of each section script, the section pictures in data_course2_covers.py"""
    from importlib import import_module
    from make_data_course2_course import SECTIONS
    from data_course2_covers import COVERS
    from data_course2_lib import use_db
    for n in range(2, 11):
        if (only and n not in only) or not (ROOT / "scripts" / f"make_data_course2_section{n}.py").exists():
            continue
        use_db("bikes")   # a section with its own small database changes this
        for name, (alt, parts) in import_module(f"make_data_course2_section{n}").PICS.items():
            write(name, alt, parts)
        p = sp.Pic(SECTIONS[n - 1][3])
        COVERS[n](p)
        (OUT / f"{SECTIONS[n - 1][2]}.svg").write_text(p.svg(), encoding="utf-8")


if __name__ == "__main__":
    import sys
    numbers = [int(a) for a in sys.argv[1:]]   # python3 scripts/make_data_course2_pics.py 4 5 draws only these sections
    if not numbers or 1 in numbers:
        section_1()
    sections(numbers)
