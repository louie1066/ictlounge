"""Draws the SVG diagrams for SQL Basic into images/sql-course/.

Run:  python3 scripts/make_sql_diagrams.py
Same look and helpers as HTML Basic and JavaScript Basic (scripts/make_html_diagrams.py): white background, Arial text, thick
lines, 640 x 480, text 17px or larger. Every diagram gets a <title>; the lesson JSON carries the longer alt text.
Rows shown are real rows of files/sql-course/shop-small.db (scripts/make_shop_db.py), so what learners see matches their queries.
Add the diagrams for each new section as a new function, and call it at the bottom. New file names only (browser cache).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import (INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, GREY, MONO,  # noqa: E402
                                svg, text, box, arrow, code_panel)

OUT = Path(__file__).resolve().parent.parent / "images" / "sql-course"
OUT.mkdir(parents=True, exist_ok=True)
KW = "#93c5fd"     # SQL keywords
NAME = "#e2e8f0"   # table and column names
STR = "#86efac"    # text in quotes
NUM = "#fca5a5"    # numbers
PUN = "#e2e8f0"    # * ; ,
HEAD = "#f1f5f9"   # table heading row


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def grid(x, y, cols, rows, widths, size=18, rh=36, hl=None):
    """A table: a grey heading row (cols), then rows. widths: px per column. hl: {(row, col): colour pair} to highlight cells.
    Returns svg parts; row -1 is the heading."""
    hl = hl or {}
    out = []
    total = sum(widths)
    out.append(box(x, y, total, rh * (len(rows) + 1), ("#ffffff", LINE), rx=6, sw=2))
    out.append(f'<rect x="{x + 1}" y="{y + 1}" width="{total - 2}" height="{rh - 1}" fill="{HEAD}"/>')
    for r in range(-1, len(rows)):
        cx = x
        for c, w in enumerate(widths):
            ty = y + (r + 1) * rh
            if (r, c) in hl:
                out.append(box(cx + 2, ty + 2, w - 4, rh - 4, hl[(r, c)], rx=4, sw=2))
            val = cols[c] if r == -1 else rows[r][c]
            out.append(text(cx + 8, ty + rh * 0.68, str(val), size=size, anchor="start", bold=(r == -1), mono=(r == -1)))
            cx += w
    for c in range(1, len(widths)):
        lx = x + sum(widths[:c])
        out.append(f'<path d="M{lx} {y}V{y + rh * (len(rows) + 1)}" stroke="#cbd5e1" stroke-width="1.5"/>')
    for r in range(1, len(rows) + 1):
        out.append(f'<path d="M{x} {y + r * rh}H{x + total}" stroke="#cbd5e1" stroke-width="1.5"/>')
    return out


def section_1():
    # 1. A database holds tables (a spreadsheet beside a database)
    parts = [text(320, 40, "Spreadsheet or database?", size=26, bold=True),
             box(16, 66, 292, 300, GREEN, rx=12),
             text(162, 100, "Spreadsheet", size=24, bold=True, fill=GREEN[1])]
    for r in range(6):
        for c in range(4):
            parts.append(f'<rect x="{40 + c * 61}" y="{120 + r * 30}" width="61" height="30" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>')
    parts += [text(162, 332, "You scroll and look.", size=20),
              box(332, 66, 292, 300, BLUE, rx=12),
              text(478, 100, "Database", size=24, bold=True, fill=BLUE[1])]
    for k, (name, n) in enumerate([("games", 40), ("customers", 25), ("orders", 60), ("order_items", 150)]):
        y = 118 + k * 46
        parts += [box(352, y, 252, 38, ("#ffffff", BLUE[1]), rx=6, sw=2),
                  text(366, y + 26, name, size=19, anchor="start", mono=True, bold=True),
                  text(590, y + 26, f"{n} rows", size=17, anchor="end", fill=LINE)]
    parts += [text(478, 332, "You ask. It finds.", size=20),
              box(40, 392, 560, 66, AMBER, rx=10),
              text(320, 420, "A database keeps data in tables,", size=21),
              text(320, 446, "and can search millions of rows in a moment.", size=21)]
    write("sql-database-tables.svg", svg("A spreadsheet is one sheet you scroll through. A database holds several tables, here games, customers, orders and order_items, and finds rows for you", parts))

    # 2. The parts of a table: table name, column, row (record), field
    cols = ["game_id", "title", "genre", "price"]
    rows = [[1, "Space Racer", "Racing", 19.99], [2, "Drum Planet", "Music", 29.99], [3, "Frost Dash", "Racing", 12.99]]
    hl = {(1, c): ("#fef3c7", "#b45309") for c in range(4)}
    hl[(-1, 3)] = ("#dbeafe", "#1d4ed8")
    for r in range(3):
        hl[(r, 3)] = ("#dbeafe", "#1d4ed8")
    hl[(0, 3)] = ("#dcfce7", "#15803d")
    parts = [text(320, 40, "The parts of a table", size=26, bold=True),
             text(40, 92, "Table:", size=22, bold=True, anchor="start"),
             text(118, 92, "games", size=22, anchor="start", mono=True, bold=True, fill=BLUE[1]),
             *grid(40, 112, cols, rows, [110, 200, 140, 110], size=19, rh=44, hl=hl)]
    for k, (col, word, say) in enumerate([(BLUE, "Column", "one kind of fact, such as price"),
                                          (AMBER, "Row (record)", "everything about one game"),
                                          (GREEN, "Field", "one box: one fact, such as 19.99")]):
        y = 310 + k * 54
        parts += [box(40, y, 40, 36, col, rx=6, sw=2),
                  text(96, y + 26, word, size=21, bold=True, anchor="start", fill=col[1]),
                  text(260, y + 26, say, size=20, anchor="start")]
    write("sql-table-parts.svg", svg("The games table with its parts labelled. A column, such as price, is one kind of fact. A row, or record, is everything about one game. A field is one box, such as the price 19.99 of Space Racer", parts))

    # 3. Data types
    types = [("TEXT", "Letters and words", "'Space Racer'", BLUE), ("INTEGER", "Whole numbers", "12", GREEN),
             ("REAL", "Decimal numbers", "19.99", PURPLE), ("Date (as TEXT)", "Year-month-day", "'2024-03-15'", AMBER)]
    parts = [text(320, 40, "Every column has a data type", size=26, bold=True)]
    for k, (name, say, eg, col) in enumerate(types):
        x, y = 20 + (k % 2) * 310, 66 + (k // 2) * 176
        parts += [box(x, y, 290, 156, col, rx=12),
                  text(x + 145, y + 40, name, size=24, bold=True, fill=col[1]),
                  text(x + 145, y + 74, say, size=20),
                  f'<rect x="{x + 30}" y="{y + 92}" width="230" height="44" rx="8" fill="#0b1220"/>',
                  text(x + 145, y + 122, eg, size=21, mono=True, fill=STR if eg.startswith("'") else NUM)]
    parts += [text(320, 438, "Text and dates go in single quotes.", size=21),
              text(320, 466, "Numbers do not.", size=21)]
    write("sql-data-types.svg", svg("Four data types. TEXT holds letters and words, such as Space Racer in quotes. INTEGER holds whole numbers, such as 12. REAL holds decimal numbers, such as 19.99. A date is stored as text, year-month-day, such as 2024-03-15. Text and dates go in single quotes; numbers do not", parts))

    # 4. Primary key
    cols = ["game_id", "title", "genre"]
    rows = [[1, "Space Racer", "Racing"], [2, "Drum Planet", "Music"], [3, "Frost Dash", "Racing"], [4, "Garden Club", "Sport"]]
    hl = {(r, 0): ("#fef3c7", "#b45309") for r in range(-1, 4)}
    hl[(0, 2)] = hl[(2, 2)] = ("#fee2e2", "#b91c1c")
    parts = [text(320, 40, "A primary key is never repeated", size=26, bold=True),
             *grid(60, 70, cols, rows, [130, 200, 150], size=19, rh=44, hl=hl),
             text(125, 320, "🔑 game_id", size=21, bold=True, fill=AMBER[1]),
             text(125, 348, "1, 2, 3, 4", size=19),
             text(125, 374, "never the same", size=19),
             text(465, 320, "genre", size=21, bold=True, fill=RED[1]),
             text(465, 348, "Racing twice", size=19),
             text(465, 374, "not a key", size=19),
             box(40, 398, 560, 66, BLUE, rx=10),
             text(320, 426, "The key finds exactly one row:", size=21),
             text(320, 452, "game 3 is always Frost Dash.", size=21)]
    write("sql-primary-key.svg", svg("A primary key is never repeated. In the games table, game_id is 1, 2, 3, 4, never the same twice, so it is the primary key. The genre Racing appears twice, so genre cannot be a key. The key finds exactly one row: game 3 is always Frost Dash", parts))

    # 5. The parts of a query
    parts = [text(320, 40, "The parts of a query", size=26, bold=True),
             f'<rect x="150" y="100" width="340" height="120" rx="10" fill="#0b1220"/>',
             *code_lines(176, 148, [[("SELECT ", KW), ("*", PUN)], [("FROM ", KW), ("games", NAME), (";", PUN)]], size=34, lh=50),
             arrow("M170 136H70V96", head=False), text(70, 86, "show", size=20, bold=True, fill=BLUE[1]),
             arrow("M329 128V96H470", head=False), text(476, 102, "every column", size=20, bold=True, fill=PURPLE[1], anchor="start"),
             arrow("M170 186H70V250", head=False), text(70, 274, "look in", size=20, bold=True, fill=BLUE[1]),
             arrow("M329 214V256", head=False), text(329, 280, "this table", size=20, bold=True, fill=GREEN[1]),
             arrow("M402 190H560V250", head=False), text(560, 274, "end", size=20, bold=True, fill=RED[1]),
             arrow("M320 300V330"),
             *grid(110, 340, ["game_id", "title", "price"], [[1, "Space Racer", 19.99], [2, "Drum Planet", 29.99]], [110, 190, 120], size=18, rh=34),
             text(320, 470, "...every row: 40 rows", size=19, fill=LINE)]
    write("sql-query-parts.svg", svg("The parts of the query SELECT star FROM games semicolon. SELECT says show, the star means every column, FROM says look in, games is the table, and the semicolon ends the query. The result is a table of every row: 40 rows", parts))

    # 6. The SQL editor tour
    parts = [text(320, 36, "The SQL editor", size=26, bold=True),
             f'<rect x="20" y="60" width="290" height="96" rx="8" fill="#0b1220"/>',
             text(36, 98, "SELECT *", size=22, mono=True, fill=KW, anchor="start"),
             text(36, 132, "FROM games;", size=22, mono=True, fill=KW, anchor="start"),
             f'<rect x="20" y="168" width="96" height="40" rx="8" fill="#f59e0b"/>',
             text(68, 195, "▶ Run", size=19, bold=True, fill="#1e293b"),
             f'<rect x="126" y="168" width="184" height="40" rx="8" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>',
             text(218, 195, "↺ Reset database", size=17, fill=INK),
             box(20, 222, 290, 150, GREY, rx=8, sw=2),
             text(34, 250, "Tables", size=19, bold=True, anchor="start"),
             text(34, 282, "games", size=18, mono=True, anchor="start", bold=True), text(296, 282, "40 rows", size=17, anchor="end", fill=LINE),
             text(34, 310, "🔑 game_id  title  price", size=17, anchor="start", mono=True),
             text(34, 346, "customers", size=18, mono=True, anchor="start", bold=True), text(296, 346, "25 rows", size=17, anchor="end", fill=LINE),
             text(330, 84, "Result", size=19, bold=True, anchor="start"),
             *grid(330, 96, ["game_id", "title"], [[1, "Space Racer"], [2, "Drum Planet"], [3, "Frost Dash"]], [100, 190], size=17, rh=34),
             text(330, 256, "40 rows in 0.01 s", size=17, anchor="start", fill=LINE)]
    for n, (x, y) in enumerate([(300, 62), (24, 172), (300, 226), (612, 100)], 1):
        parts += [f'<circle cx="{x}" cy="{y}" r="15" fill="{BLUE[1]}"/>', text(x, y + 7, str(n), size=19, bold=True, fill="#ffffff")]
    for n, say in enumerate(["Type your query", "Press Run", "Tables: the names to use", "The result table"], 1):
        x, y = 40 + ((n - 1) % 2) * 300, 410 + ((n - 1) // 2) * 40
        parts += [f'<circle cx="{x}" cy="{y - 7}" r="14" fill="{BLUE[1]}"/>', text(x, y, str(n), size=18, bold=True, fill="#ffffff"),
                  text(x + 24, y, say, size=20, anchor="start")]
    write("sql-editor-tour.svg", svg("The SQL editor. 1: type your query in the dark box, such as SELECT star FROM games. 2: press the orange Run button; Reset database puts the data back. 3: the Tables panel lists each table, its row count and its columns. 4: the result table shows the rows found, with a line such as 40 rows in 0.01 seconds", parts))

    # 7. Reading an error message
    parts = [text(320, 40, "Reading an error message", size=26, bold=True),
             f'<rect x="20" y="64" width="270" height="110" rx="8" fill="#0b1220"/>',
             text(30, 104, "1", size=20, mono=True, fill="#64748b", anchor="start"),
             text(58, 104, "SELECT *", size=22, mono=True, fill=KW, anchor="start"),
             text(30, 146, "2", size=20, mono=True, fill="#fca5a5", anchor="start"),
             text(58, 146, "FROM game;", size=22, mono=True, fill=KW, anchor="start"),
             arrow("M296 120H322"),
             box(330, 64, 290, 110, AMBER, rx=10),
             text(346, 96, "Line 2: There is no", size=19, anchor="start", bold=True),
             text(346, 124, "table called game.", size=19, anchor="start"),
             text(346, 152, "Did you mean games?", size=19, anchor="start", fill=AMBER[1], bold=True)]
    for k, step in enumerate(["Read the line number", "Read what is wrong", "Fix that line", "Run again"]):
        y = 204 + k * 62
        parts += [f'<circle cx="64" cy="{y + 24}" r="22" fill="{BLUE[1]}"/>',
                  text(64, y + 32, str(k + 1), size=22, bold=True, fill="#ffffff"),
                  box(100, y, 500, 48, BLUE, rx=10, sw=2),
                  text(120, y + 32, step, size=21, anchor="start")]
    parts.append(text(320, 466, "Most errors are spelling mistakes in a name.", size=19, fill=LINE))
    write("sql-error-reading.svg", svg("Reading an error message. The query SELECT star FROM game gives the help: Line 2, there is no table called game. Did you mean games? The steps: 1 read the line number, 2 read what is wrong, 3 fix that line, 4 run again. Most errors are spelling mistakes in a name", parts))


CMT = "#94a3b8"    # comments
GRN2 = ("#dcfce7", "#15803d")
FADE = ("#f1f5f9", "#cbd5e1")


def code_lines(x, y, lines, size=20, lh=None):
    """Coloured code on a dark panel: lines is a list of lists of (text, colour). Every letter gets its own x (0.6 of the size apart),
    so there are no gaps between colours and pointers meet the right letter in every font (Consolas is narrower than DejaVu Sans Mono)."""
    lh = lh or size * 1.5
    out = []
    for i, segs in enumerate(lines):
        xs = " ".join(f"{x + k * size * 0.6:.1f}" for k in range(sum(len(t) for t, _ in segs)))
        spans = "".join(f'<tspan fill="{col}">{t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")}</tspan>' for t, col in segs)
        out.append(f'<text x="{xs}" y="{y + i * lh}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>')
    return out


def panel(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#0b1220"/>'


def section_2():
    games = [[1, "Space Racer", "Racing", 19.99], [2, "Drum Planet", "Music", 29.99], [3, "Frost Dash", "Racing", 12.99]]
    # 1. Choosing columns
    hl = {(r, c): BLUE for r in range(-1, 3) for c in (1, 3)}
    parts = [text(320, 36, "Choose the columns you want", size=26, bold=True),
             panel(170, 48, 300, 70), *code_lines(190, 78, [[("SELECT ", KW), ("title", NAME), (",", PUN), (" price", NAME)], [("FROM ", KW), ("games", NAME), (";", PUN)]]),
             *grid(60, 130, ["game_id", "title", "genre", "price"], games, [100, 190, 130, 100], size=18, rh=30, hl=hl),
             text(320, 278, "keep the blue columns", size=20, fill=BLUE[1], bold=True), arrow("M320 286V312"),
             *grid(180, 320, ["title", "price"], [[g[1], g[3]] for g in games], [190, 100], size=18, rh=30, hl={(-1, 0): BLUE, (-1, 1): BLUE}),
             text(320, 466, "All 40 games, only 2 columns", size=20, fill=LINE)]
    write("sql-choose-columns.svg", svg("The query SELECT title, price FROM games keeps the title and price columns of the games table and drops the others. All 40 games are still shown", parts))

    # 2. AS
    parts = [text(320, 36, "AS gives a column a new name", size=26, bold=True),
             panel(170, 52, 300, 74), *code_lines(190, 84, [[("SELECT ", KW), ("price ", NAME), ("AS ", KW), ("cost", NAME)], [("FROM ", KW), ("games", NAME), (";", PUN)]]),
             text(130, 168, "In the table", size=21, bold=True, fill=LINE),
             *grid(60, 186, ["price"], [[g[3]] for g in games], [140], size=19, rh=40, hl={(-1, 0): AMBER}),
             arrow("M230 262H410"), text(320, 250, "AS cost", size=21, mono=True, bold=True, fill=AMBER[1]),
             text(510, 168, "In the result", size=21, bold=True, fill=LINE),
             *grid(440, 186, ["cost"], [[g[3]] for g in games], [140], size=19, rh=40, hl={(-1, 0): GRN2}),
             box(60, 384, 520, 70, BLUE, rx=10),
             text(320, 414, "Only the heading changes.", size=22, bold=True),
             text(320, 442, "The table keeps the name price.", size=20)]
    write("sql-alias.svg", svg("AS renames a column in the result. The price column of the games table, with 19.99, 29.99 and 12.99, is shown in the result under the heading cost. The numbers are the same and the table is unchanged", parts))

    # 3. DISTINCT
    left = ["Racing", "Music", "Racing", "Sport", "Adventure", "Platform"]
    right = ["Racing", "Music", "Sport", "Adventure", "Platform"]
    hl = {(0, 0): RED, (2, 0): RED}
    parts = [text(320, 36, "DISTINCT: each value once", size=26, bold=True),
             panel(20, 56, 280, 40), *code_lines(34, 82, [[("SELECT ", KW), ("genre", NAME)]], size=20),
             panel(340, 56, 280, 40), *code_lines(354, 82, [[("SELECT ", KW), ("DISTINCT ", KW), ("genre", NAME)]], size=20),
             *grid(40, 112, ["genre"], [[v] for v in left], [240], size=19, rh=36, hl=hl),
             *grid(360, 112, ["genre"], [[v] for v in right], [240], size=19, rh=36, hl={(r, 0): GRN2 for r in range(5)}),
             arrow("M312 230H340"),
             text(160, 398, "Racing shows twice", size=20, fill=RED[1], bold=True),
             text(480, 398, "No repeats", size=20, fill=GRN2[1], bold=True),
             box(40, 418, 560, 44, AMBER, rx=10), text(320, 447, "All 40 games: 7 genres, shown once each.", size=20)]
    write("sql-distinct.svg", svg("DISTINCT removes repeats. SELECT genre shows Racing twice among the first six games. SELECT DISTINCT genre shows each genre once. For all 40 games there are 7 different genres", parts))

    # 4. LIMIT
    rows8 = [[1, "Space Racer"], [2, "Drum Planet"], [3, "Frost Dash"], [4, "Garden Club"], [5, "Tiny Quest"], [6, "Frost Jump"], [7, "Bubble Tower"], [8, "Rocket Maze"]]
    hl = {(r, c): (GRN2 if r < 5 else FADE) for r in range(8) for c in (0, 1)}
    parts = [text(320, 36, "LIMIT: only the first rows", size=26, bold=True),
             panel(316, 70, 304, 112), *code_lines(334, 104, [[("SELECT ", KW), ("*", PUN)], [("FROM ", KW), ("games", NAME)], [("LIMIT ", KW), ("5", NUM), (";", PUN)]]),
             *grid(30, 66, ["game_id", "title"], rows8, [100, 160], size=18, rh=38, hl=hl),
             text(160, 440, "rows 6 to 40 are left out", size=19, fill=LINE),
             text(468, 250, "Shows rows 1 to 5", size=22, bold=True, fill=GRN2[1]),
             text(468, 284, "The other 35 rows", size=20, fill=LINE), text(468, 310, "stay in the table.", size=20, fill=LINE),
             box(316, 350, 304, 70, AMBER, rx=10), text(468, 380, "LIMIT is the last line.", size=21), text(468, 406, "End it with a semicolon.", size=19)]
    write("sql-limit.svg", svg("LIMIT 5 shows only the first 5 rows of the games table. The other 35 of the 40 rows are left out of the result", parts))

    # 5. Calculation
    parts = [text(320, 36, "A calculation for every row", size=26, bold=True),
             panel(150, 52, 340, 74), *code_lines(170, 84, [[("SELECT ", KW), ("title", NAME), (",", PUN)], [("  price ", NAME), ("* ", PUN), ("2", NUM)]], size=20),
             *grid(20, 160, ["title", "price"], [[g[1], g[3]] for g in games], [150, 90], size=18, rh=44, hl={(r, 1): BLUE for r in range(-1, 3)}),
             arrow("M270 250H350"), text(310, 236, "* 2", size=24, bold=True, fill=PURPLE[1]),
             *grid(360, 160, ["title", "price * 2"], [[g[1], round(g[3] * 2, 2)] for g in games], [150, 120], size=18, rh=44, hl={(r, 1): PURPLE for r in range(-1, 3)}),
             box(40, 370, 560, 90, AMBER, rx=10),
             text(320, 404, "+  -  *  /", size=28, mono=True, bold=True),
             text(320, 440, "add, take away, times, divide", size=20)]
    write("sql-calculation.svg", svg("A calculation in a query. SELECT title, price * 2 FROM games works out the price times 2 for every row: 19.99 becomes 39.98, 29.99 becomes 59.98 and 12.99 becomes 25.98. The price column in the table does not change", parts))

    # 6. Joining text
    parts = [text(320, 36, "|| joins text together", size=26, bold=True),
             text(115, 80, "first_name", size=20, mono=True, fill=BLUE[1], bold=True), text(320, 80, "a space", size=20, fill=AMBER[1], bold=True), text(525, 80, "last_name", size=20, mono=True, fill=BLUE[1], bold=True),
             box(30, 96, 170, 64, BLUE, rx=10), text(115, 138, "Quinn", size=26, bold=True),
             box(235, 96, 170, 64, AMBER, rx=10), text(320, 138, "' '", size=26, mono=True, bold=True),
             box(440, 96, 170, 64, BLUE, rx=10), text(525, 138, "Taylor", size=26, bold=True),
             text(217, 138, "||", size=26, mono=True, bold=True, fill=PURPLE[1]), text(422, 138, "||", size=26, mono=True, bold=True, fill=PURPLE[1]),
             arrow("M320 170V228"),
             box(170, 238, 300, 76, GRN2, rx=12), text(320, 288, "Quinn Taylor", size=30, bold=True),
             panel(60, 350, 520, 54), *code_lines(80, 385, [[("first_name ", NAME), ("|| ", PUN), ("' '", STR), (" || ", PUN), ("last_name", NAME)]], size=22),
             text(320, 440, "Text you type goes in single quotes.", size=21),
             text(320, 468, "Use ||, not +, to join text.", size=21, fill=RED[1], bold=True)]
    write("sql-concat.svg", svg("Joining text. first_name || ' ' || last_name joins Quinn, a space in single quotes and Taylor into one piece of text, Quinn Taylor. Use two bars, not a plus sign, to join text", parts))

    # 7. Comments and layout
    parts = [text(320, 36, "Comments and tidy layout", size=26, bold=True),
             text(160, 80, "Hard to read", size=22, bold=True, fill=RED[1]), text(480, 80, "Easy to read", size=22, bold=True, fill=GRN2[1]),
             panel(16, 96, 296, 100), *code_lines(30, 140, [[("SELECT ", KW), ("title,genre,price", NAME)], [("FROM ", KW), ("games", NAME), (";", PUN)]], size=17),
             panel(330, 96, 296, 270), *code_lines(344, 132, [[("-- Titles and prices", CMT)], [("SELECT", KW)], [("  title,", NAME)], [("  genre,", NAME)], [("  price", NAME)], [("FROM ", KW), ("games", NAME), (";", PUN)]], size=19, lh=38),
             box(330, 384, 296, 76, AMBER, rx=10), text(478, 414, "-- is a comment:", size=20, bold=True), text(478, 442, "SQL ignores it.", size=20),
             box(16, 216, 296, 76, BLUE, rx=10), text(164, 246, "One clause per line.", size=20, bold=True), text(164, 274, "One column per line.", size=20)]
    write("sql-layout.svg", svg("Comments and layout. On the left, a squashed query is hard to read. On the right, the same query has a comment on top that starts with two dashes, which SQL ignores, and each clause and each column on its own line", parts))


def section_3():
    """Section 3 Searching with WHERE. Numbers are real counts from files/sql-course/shop-large.db.gz."""
    # 1. WHERE as a sieve
    parts = [text(320, 36, "WHERE keeps the rows that match", size=25, bold=True),
             box(150, 56, 340, 70, BLUE, rx=10), text(320, 88, "customers", size=21, mono=True, bold=True), text(320, 114, "20,000 rows", size=20)]
    for k in range(9):   # rows falling into the sieve
        parts.append(f'<rect x="{186 + k * 30}" y="140" width="22" height="10" rx="2" fill="#93c5fd"/>')
    parts += ['<path d="M120 166H520L420 266H220Z" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>',
              panel(150, 178, 340, 40), *code_lines(166, 204, [[("WHERE ", KW), ("city ", NAME), ("= ", PUN), ("'Seaview'", STR)]], size=20),
              text(320, 250, "true or false?", size=18, fill=AMBER[1], bold=True),
              arrow("M320 270V316"),
              box(200, 324, 240, 66, GRN2, rx=10), text(320, 354, "2,461 rows", size=24, bold=True), text(320, 380, "the condition is true", size=18),
              arrow("M520 190C580 200 590 260 590 300", color=RED[1]), text(590, 328, "left out", size=19, fill=RED[1], bold=True, anchor="middle"),
              box(60, 408, 520, 58, AMBER, rx=10), text(320, 444, "The table keeps all 20,000 rows.", size=21)]
    write("sql-where-sieve.svg", svg("WHERE works like a sieve. 20,000 customer rows go in, the condition city = 'Seaview' is tested on each row, and 2,461 rows come out. The rest are left out of the result, but stay in the table", parts))

    # 2. Comparison operators
    ops = [["=", "is equal to", "stock = 0"], ["<>", "is not equal to", "platform <> 'PC'"], ["<", "less than", "price < 5"],
           [">", "greater than", "price > 50"], ["<=", "less than or equal to", "stock <= 3"], [">=", "greater than or equal to", "stock >= 50"]]
    hl = {(r, 0): BLUE for r in range(6)}
    parts = [text(320, 38, "Comparison operators", size=26, bold=True),
             *grid(20, 60, ["sign", "meaning", "example"], ops, [80, 280, 240], size=19, rh=46, hl=hl),
             box(20, 400, 600, 64, AMBER, rx=10), text(320, 432, "In >= and <= the equals sign goes second.", size=20, bold=True),
             text(320, 456, "There are no spaces inside the signs.", size=18)]
    write("sql-compare.svg", svg("The six comparison operators: = is equal to, <> is not equal to, < is less than, > is greater than, <= is less than or equal to, >= is greater than or equal to, each with an example", parts))

    # 3. Text, numbers and dates
    parts = [text(320, 38, "Text, numbers and dates", size=26, bold=True),
             box(20, 60, 290, 204, BLUE, rx=12), text(165, 92, "Text: in quotes", size=21, bold=True, fill=BLUE[1]),
             panel(36, 108, 258, 40), *code_lines(48, 134, [[("genre ", NAME), ("= ", PUN), ("'Racing'", STR)]], size=19),
             text(165, 176, "finds 209 games", size=19, fill=GRN2[1], bold=True),
             panel(36, 190, 258, 40), *code_lines(48, 216, [[("genre ", NAME), ("= ", PUN), ("'racing'", STR)]], size=19),
             text(165, 252, "finds 0: capitals differ", size=18, fill=RED[1], bold=True),
             box(330, 60, 290, 204, PURPLE, rx=12), text(475, 92, "Numbers: no quotes", size=21, bold=True, fill=PURPLE[1]),
             panel(346, 108, 258, 40), *code_lines(358, 134, [[("price ", NAME), ("= ", PUN), ("19.99", NUM)]], size=19),
             text(475, 186, "Without quotes, a word", size=18), text(475, 210, "is read as a column name.", size=18),
             box(20, 280, 600, 188, GREEN, rx=12), text(320, 310, "Dates: text in quotes, year-month-day", size=21, bold=True, fill=GREEN[1]),
             panel(130, 324, 380, 40), *code_lines(146, 350, [[("order_date ", NAME), ("= ", PUN), ("'2024-02-29'", STR)]], size=19),
             text(196, 396, "2024", size=24, bold=True, mono=True), text(280, 396, "02", size=24, bold=True, mono=True), text(350, 396, "29", size=24, bold=True, mono=True),
             text(196, 424, "year", size=18), text(280, 424, "month", size=18), text(350, 424, "day", size=18),
             text(480, 412, "< and > work", size=18), text(480, 436, "on dates too", size=18)]
    write("sql-text-number.svg", svg("Text such as 'Racing' goes in single quotes and must match capitals, so 'racing' finds nothing. Numbers such as 19.99 have no quotes. Dates are text in quotes, written year, month, day, like '2024-02-29'", parts))

    # 4. Truth table
    T, F = "true", "false"
    rows4 = [[T, T, T, T], [T, F, F, T], [F, T, F, T], [F, F, F, F]]
    hl = {}
    for r, row in enumerate(rows4):
        for c in (2, 3):
            hl[(r, c)] = GRN2 if row[c] == T else RED
    parts = [text(320, 38, "AND, OR and NOT", size=26, bold=True),
             *grid(40, 58, ["A", "B", "A AND B", "A OR B"], rows4, [120, 120, 160, 160], size=20, rh=46, hl=hl),
             text(180, 312, "AND: both must be true", size=19, bold=True, fill=GRN2[1]),
             text(470, 312, "OR: one is enough", size=19, bold=True, fill=GRN2[1]),
             *grid(160, 336, ["A", "NOT A"], [[T, F], [F, T]], [160, 160], size=20, rh=40, hl={(0, 1): RED, (1, 1): GRN2}),
             text(320, 472, "NOT turns true and false round.", size=19)]
    write("sql-truth-table.svg", svg("A truth table. A AND B is true only when A and B are both true. A OR B is true when one or both are true, and false only when both are false. NOT turns true into false and false into true", parts))

    # 5. BETWEEN and IN
    parts = [text(320, 38, "BETWEEN and IN", size=26, bold=True),
             panel(110, 56, 420, 40), *code_lines(126, 82, [[("price ", NAME), ("BETWEEN ", KW), ("10 ", NUM), ("AND ", KW), ("20", NUM)]], size=20),
             '<path d="M50 160H590" stroke="#475569" stroke-width="3"/>',
             '<path d="M230 160H410" stroke="#15803d" stroke-width="12" stroke-linecap="round"/>']
    for v, x in ((0, 50), (5, 140), (10, 230), (15, 320), (20, 410), (25, 500), (30, 590)):
        parts += [f'<path d="M{x} 150V170" stroke="#475569" stroke-width="3"/>', text(x, 196, str(v), size=19)]
    parts += ['<circle cx="230" cy="160" r="10" fill="#15803d"/>', '<circle cx="410" cy="160" r="10" fill="#15803d"/>',
              text(320, 226, "10 and 20 both count", size=20, bold=True, fill=GRN2[1]),
              '<path d="M20 248H620" stroke="#cbd5e1" stroke-width="2"/>',
              panel(80, 266, 480, 40), *code_lines(96, 292, [[("platform ", NAME), ("IN ", KW), ("(", PUN), ("'PC'", STR), (", ", PUN), ("'Phone'", STR), (")", PUN)]], size=20)]
    for k, (name, on) in enumerate((("PC", True), ("Console", False), ("Handheld", False), ("Phone", True))):
        x = 26 + k * 150
        parts += [box(x, 330, 136, 56, GRN2 if on else FADE, rx=10), text(x + 68, 366, name, size=20, bold=on, fill=INK if on else LINE)]
    parts += [text(320, 420, "Kept if the value is anywhere in the list.", size=20),
              text(320, 452, "The list goes in brackets, with commas.", size=19, fill=LINE)]
    write("sql-between-in.svg", svg("BETWEEN and IN. On a number line from 0 to 30, price BETWEEN 10 AND 20 keeps the values from 10 to 20, and both ends count. platform IN ('PC', 'Phone') keeps PC and Phone and leaves out Console and Handheld", parts))

    # 6. LIKE and wildcards
    parts = [text(320, 38, "LIKE and wildcards", size=26, bold=True),
             panel(20, 58, 290, 40), *code_lines(34, 84, [[("LIKE ", KW), ("'Moon%'", STR)]], size=20),
             text(165, 128, "% = any letters, even none", size=18, bold=True, fill=PURPLE[1])]
    for k, (name, ok) in enumerate((("Moon Racer", True), ("Moon Maze", True), ("Moon", True), ("Neon Racer", False))):
        y = 146 + k * 56
        parts += [box(30, y, 270, 46, GRN2 if ok else RED, rx=8), text(46, y + 31, name, size=20, anchor="start", bold=True),
                  text(282, y + 31, "yes" if ok else "no", size=19, anchor="end", bold=True, fill=GRN2[1] if ok else RED[1])]
    parts += [panel(330, 58, 290, 40), *code_lines(344, 84, [[("LIKE ", KW), ("'___'", STR)]], size=20),
              text(475, 128, "_ = exactly one letter", size=18, bold=True, fill=PURPLE[1])]
    for k, (name, ok) in enumerate((("Sam", True), ("Leo", True), ("Maya", False), ("Al", False))):
        y = 146 + k * 56
        parts += [box(340, y, 270, 46, GRN2 if ok else RED, rx=8), text(356, y + 31, name, size=20, anchor="start", bold=True),
                  text(592, y + 31, "yes" if ok else "no", size=19, anchor="end", bold=True, fill=GRN2[1] if ok else RED[1])]
    parts += [box(20, 390, 600, 76, AMBER, rx=10), text(320, 422, "Wildcards only work with LIKE.", size=21, bold=True),
              text(320, 450, "LIKE ignores capitals for A to Z.", size=19)]
    write("sql-like.svg", svg("LIKE and wildcards. 'Moon%' matches Moon Racer, Moon Maze and Moon, but not Neon Racer: the percent sign stands for any letters, even none. '___' with three underscores matches Sam and Leo, but not Maya or Al: each underscore is exactly one letter", parts))

    # 7. NULL
    cust = [["Leo", "Seaview"], ["Ava", ""], ["Sam", "Oakport"]]
    parts = [text(320, 38, "NULL: an empty value", size=26, bold=True),
             *grid(100, 56, ["first_name", "city"], [[c[0], c[1] or "NULL"] for c in cust], [160, 160], size=19, rh=40, hl={(1, 1): AMBER}),
             text(450, 158, "nothing stored", size=19, fill=AMBER[1], bold=True, anchor="start"),
             arrow("M446 152H428", color=AMBER[1]),
             panel(20, 236, 290, 40), *code_lines(34, 262, [[("WHERE ", KW), ("city ", NAME), ("IS NULL", KW)]], size=19),
             box(20, 290, 290, 60, GRN2, rx=10), text(165, 328, "finds Ava", size=21, bold=True),
             panel(330, 236, 290, 40), *code_lines(344, 262, [[("WHERE ", KW), ("city ", NAME), ("= ", PUN), ("NULL", KW)]], size=19),
             box(330, 290, 290, 60, RED, rx=10), text(475, 328, "finds no rows", size=21, bold=True),
             box(20, 376, 600, 88, BLUE, rx=10), text(320, 410, "NULL is not 0, and not empty text.", size=21, bold=True),
             text(320, 442, "Use IS NULL or IS NOT NULL.", size=20)]
    write("sql-null.svg", svg("NULL is an empty value. Of three customers, Ava has no city, so her city is NULL. WHERE city IS NULL finds Ava. WHERE city = NULL finds no rows at all", parts))

    # 8. Brackets
    parts = [text(320, 38, "AND works before OR", size=26, bold=True),
             text(165, 76, "No brackets", size=21, bold=True, fill=RED[1]), text(475, 76, "With brackets", size=21, bold=True, fill=GRN2[1]),
             panel(16, 90, 298, 112), *code_lines(26, 120, [[("genre", NAME), (" = ", PUN), ("'Racing'", STR)], [("OR ", KW), ("genre", NAME), (" = ", PUN), ("'Sport'", STR)], [("AND ", KW), ("price", NAME), (" < ", PUN), ("10", NUM)]], size=17, lh=32),
             panel(326, 90, 298, 112), *code_lines(336, 120, [[("(", PUN), ("genre", NAME), (" = ", PUN), ("'Racing'", STR)], [("OR ", KW), ("genre", NAME), (" = ", PUN), ("'Sport'", STR), (")", PUN)], [("AND ", KW), ("price", NAME), (" < ", PUN), ("10", NUM)]], size=17, lh=32),
             box(16, 218, 298, 124, RED, rx=10), text(165, 250, "Every Racing game,", size=19), text(165, 276, "and only the cheap", size=19), text(165, 302, "Sport games", size=19),
             text(165, 332, "234 rows", size=21, bold=True),
             box(326, 218, 298, 124, GRN2, rx=10), text(475, 250, "Racing or Sport,", size=19), text(475, 276, "and every one", size=19), text(475, 302, "costs under 10", size=19),
             text(475, 332, "78 rows", size=21, bold=True),
             box(16, 364, 608, 100, AMBER, rx=10), text(320, 400, "a OR b AND c  means  a OR (b AND c)", size=20, mono=True, bold=True),
             text(320, 440, "Brackets make a part work first.", size=20)]
    write("sql-brackets.svg", svg("Brackets in conditions. Without brackets, AND works first, so genre = 'Racing' OR genre = 'Sport' AND price < 10 finds every Racing game and only cheap Sport games, 234 rows. With brackets round the OR part, it finds only cheap Racing and Sport games, 78 rows", parts))


def section_4():
    """Section 4 Sorting and Counting. Numbers are real values from files/sql-course/shop-large.db.gz."""
    # 1. ORDER BY
    stored, asc, desc = ["29.99", "99.99", "19.99", "39.99"], ["19.99", "29.99", "39.99", "99.99"], ["99.99", "39.99", "29.99", "19.99"]
    parts = [text(320, 38, "ORDER BY puts rows in order", size=26, bold=True)]
    for x, head, vals, col in ((20, "no ORDER BY", stored, FADE), (230, "ASC", asc, GRN2), (440, "DESC", desc, PURPLE)):
        parts += [text(x + 90, 78, head, size=21, bold=True, mono=True, fill=col[1] if col is not FADE else LINE),
                  *grid(x, 96, ["price"], [[v] for v in vals], [180], size=22, rh=48, hl={(r, 0): col for r in range(4)})]
    parts += [text(110, 372, "any order", size=19), text(320, 372, "smallest first", size=19, bold=True), text(530, 372, "biggest first", size=19, bold=True),
              box(20, 396, 600, 70, AMBER, rx=10), text(320, 426, "ASC is the default. DESC is on purpose.", size=21, bold=True),
              text(320, 452, "ORDER BY price DESC", size=19, mono=True)]
    write("sql-order-by.svg", svg("ORDER BY puts rows in order. With no ORDER BY the prices 29.99, 99.99, 19.99 and 39.99 come in any order. ORDER BY price ASC puts the smallest first: 19.99, 29.99, 39.99, 99.99. ORDER BY price DESC puts the biggest first", parts))

    # 2. Two columns
    rows = [["Adventure", "99.99"], ["Adventure", "59.99"], ["Adventure", "4.99"], ["Music", "29.99"], ["Racing", "59.99"], ["Racing", "4.99"]]
    parts = [text(320, 38, "Sort by two columns", size=26, bold=True),
             panel(120, 56, 400, 40), *code_lines(136, 82, [[("ORDER BY ", KW), ("genre", NAME), (", ", PUN), ("price ", NAME), ("DESC", KW)]], size=20),
             *grid(120, 116, ["genre", "price"], rows, [240, 160], size=21, rh=44, hl={**{(r, 0): BLUE for r in range(6)}, **{(r, 1): PURPLE for r in range(6)}}),
             text(320, 450, "1st column first. The 2nd column sorts each tie.", size=19, bold=True),
             text(320, 474, "Adventure appears 3 times: a tie.", size=18)]
    write("sql-order-two.svg", svg("Sorting by two columns. ORDER BY genre, price DESC sorts by genre first. Rows with the same genre are a tie, so price puts them in order, biggest first: Adventure 99.99, 59.99, 4.99, then Music 29.99, then Racing 59.99 and 4.99", parts))

    # 3. Top 10
    top = [["1st", "Golden Comet Quest", "99.99"], ["2nd", "Atomic Island", "59.99"], ["3rd", "Bubble Island 2", "59.99"]]
    parts = [text(320, 38, "A top 10 list", size=26, bold=True),
             box(20, 60, 250, 70, BLUE, rx=10), text(145, 92, "games", size=21, mono=True, bold=True), text(145, 118, "1,000 rows", size=19),
             arrow("M145 134V166"),
             box(20, 170, 250, 70, GRN2, rx=10), text(145, 200, "ORDER BY", size=21, mono=True, bold=True), text(145, 226, "price DESC, title", size=19, mono=True),
             arrow("M145 244V276"),
             box(20, 280, 250, 70, PURPLE, rx=10), text(145, 310, "LIMIT 10", size=21, mono=True, bold=True), text(145, 336, "keep the first 10", size=19),
             *grid(300, 100, ["rank", "title", "price"], top, [64, 196, 60], size=17, rh=44, hl={(0, 0): AMBER, (1, 0): AMBER, (2, 0): AMBER}),
             text(460, 296, "...and 7 more rows", size=18, fill=LINE),
             box(20, 378, 600, 88, AMBER, rx=10), text(320, 412, "Sort first, then LIMIT.", size=21, bold=True),
             text(320, 442, "The title breaks the tie at 59.99.", size=19)]
    write("sql-top10.svg", svg("A top 10 list. The games table has 1,000 rows. ORDER BY price DESC, title sorts them with the dearest first and the title breaking ties. LIMIT 10 keeps the first 10 rows. The top three are Golden Comet Quest 99.99, Atomic Island 59.99 and Bubble Island 2 59.99", parts))

    # 4. COUNT(*)
    parts = [text(320, 38, "COUNT(*) counts the rows", size=26, bold=True),
             box(20, 60, 270, 120, BLUE, rx=12), text(155, 96, "orders", size=22, mono=True, bold=True), text(155, 128, "100,000 rows", size=22), text(155, 158, "too many to count by eye", size=17)]
    for k in range(10):
        parts.append(f'<rect x="{50 + k * 22}" y="168" width="16" height="6" rx="2" fill="#93c5fd"/>')
    parts += [arrow("M300 120H356"),
              panel(364, 60, 256, 120), *code_lines(378, 100, [[("SELECT ", KW), ("COUNT", KW), ("(*)", PUN)], [("FROM ", KW), ("orders;", NAME)]], size=20, lh=34),
              arrow("M492 184V230"),
              *grid(180, 238, ["COUNT(*)"], [["100000"]], [280], size=26, rh=56, hl={(0, 0): GRN2}),
              text(320, 388, "One row, one number.", size=22, bold=True),
              box(20, 410, 600, 56, AMBER, rx=10), text(320, 446, "COUNT(*) counts every row.", size=21, bold=True)]
    write("sql-count.svg", svg("COUNT(*) counts the rows. The orders table has 100,000 rows. SELECT COUNT(*) FROM orders gives a result table with one column, COUNT(*), and one row holding the number 100000", parts))

    # 5. COUNT with WHERE
    parts = [text(320, 38, "COUNT with WHERE", size=26, bold=True),
             box(120, 56, 400, 64, BLUE, rx=10), text(320, 86, "orders: 100,000 rows", size=22, bold=True), text(320, 110, "every day from 2023 to 2026", size=17),
             arrow("M320 124V160"),
             panel(60, 164, 520, 40), *code_lines(76, 190, [[("WHERE ", KW), ("order_date ", NAME), ("= ", PUN), ("'2025-12-25'", STR)]], size=19),
             arrow("M320 208V244"),
             box(120, 248, 400, 64, GRN2, rx=10), text(320, 278, "75 matching rows", size=22, bold=True), text(320, 302, "the other 99,925 are left out", size=17),
             arrow("M320 316V352"),
             panel(60, 356, 520, 40), *code_lines(76, 382, [[("SELECT ", KW), ("COUNT", KW), ("(*)", PUN), (" FROM ", KW), ("orders", NAME)]], size=19),
             box(20, 412, 600, 56, PURPLE, rx=10), text(320, 438, "Result: 75", size=22, bold=True),
             text(320, 460, "orders on Christmas Day 2025", size=17)]
    write("sql-count-where.svg", svg("COUNT with WHERE. Of the 100,000 orders, the condition order_date = '2025-12-25' keeps 75 matching rows and leaves out the other 99,925. COUNT(*) then counts the matching rows, so the result is 75", parts))

    # 6. COUNT(column) and COUNT(DISTINCT)
    cities = [["Seaview"], ["Seaview"], ["NULL"], ["Oakport"], ["Seaview"]]
    parts = [text(320, 38, "Three ways to count", size=26, bold=True),
             *grid(20, 58, ["city"], cities, [190], size=21, rh=44, hl={(2, 0): AMBER}),
             text(115, 340, "an empty city", size=17, fill=AMBER[1], bold=True),
             panel(240, 58, 380, 40), *code_lines(254, 84, [[("COUNT", KW), ("(*)", PUN)]], size=20), text(560, 84, "5", size=24, bold=True, fill="#ffffff"),
             text(430, 122, "every row", size=17),
             panel(240, 142, 380, 40), *code_lines(254, 168, [[("COUNT", KW), ("(city)", NAME)]], size=20), text(560, 168, "4", size=24, bold=True, fill="#ffffff"),
             text(430, 206, "skips the empty city", size=17),
             panel(240, 226, 380, 40), *code_lines(254, 252, [[("COUNT", KW), ("(", PUN), ("DISTINCT ", KW), ("city)", NAME)]], size=20), text(560, 252, "2", size=24, bold=True, fill="#ffffff"),
             text(430, 290, "Seaview and Oakport", size=17),
             box(20, 372, 600, 94, BLUE, rx=10), text(320, 406, "In the shop: 20,000 customers,", size=20), text(320, 432, "19,721 with a city, 8 different cities.", size=20, bold=True)]
    write("sql-count-distinct.svg", svg("Three ways to count a column of five cities: Seaview, Seaview, empty, Oakport, Seaview. COUNT(*) counts every row and gives 5. COUNT(city) skips the empty city and gives 4. COUNT(DISTINCT city) counts each different city once and gives 2", parts))


ALT5_SUM = 'SUM adds up a column. Four order lines have the quantities 2, 1, 3 and 1. SUM(quantity) adds them: 2 + 1 + 3 + 1 = 7, and the result is one row with one number. COUNT(*) would only count the four rows. In the shop, the 199,985 order lines add up to 314,326 items sold.'
ALT5_AVG = 'AVG works out the average. Four prices are 10, 20, 30 and 40. SUM adds them to 100, and 100 divided by 4 is an average of 25. ROUND tidies a long number: ROUND(AVG(price), 2) turns 25.855 into 25.86 by keeping 2 decimal places.'
ALT5_MINMAX = 'MIN and MAX. The prices 29.99, 99.99, 19.99 and 39.99 are in a column. MIN(price) is the smallest, 19.99. MAX(price) is the biggest, 99.99. They give the value, not the whole row. In the shop, the games cost from 4.99 to 99.99.'
ALT5_REPORT = 'A report with several totals in one query. SELECT COUNT(*), SUM(stock), ROUND(AVG(price), 2), MIN(price), MAX(price) FROM games gives one row: 1000 games, 29530 copies in stock, an average price of 25.86, a cheapest price of 4.99 and a dearest price of 99.99.'
ALT5_WHERE = "Totals with WHERE. The games table has 1,000 rows. WHERE platform = 'PC' keeps the 246 PC games and leaves out the other 754. SUM(stock) then adds up the stock of the PC games only, and the result is 6794. Without WHERE, the total of all 1,000 games is 29530."
ALT5_DATE = "Picking part of a date. The date 2025-12-25 is text written year, month, day. strftime('%Y', date) takes the year, 2025. strftime('%m', date) takes the month, 12. strftime('%Y-%m', date) takes the year and month together, 2025-12. In the shop, 2,210 orders were placed in December 2025."

def section_5():
    """Section 5 Totals and Averages. Numbers are real values from files/sql-course/shop-large.db.gz."""
    # 1. SUM
    qty = [["2"], ["1"], ["3"], ["1"]]
    parts = [text(320, 38, "SUM adds up a column", size=26, bold=True),
             *grid(30, 62, ["quantity"], qty, [180], size=24, rh=50, hl={(r, 0): BLUE for r in range(4)}),
             arrow("M222 190H292"),
             panel(300, 100, 320, 40), *code_lines(314, 126, [[("SUM", KW), ("(quantity)", NAME)]], size=20),
             text(460, 174, "2 + 1 + 3 + 1", size=22, bold=True),
             arrow("M460 190V214"),
             *grid(340, 220, ["SUM(quantity)"], [["7"]], [240], size=26, rh=54, hl={(0, 0): GRN2}),
             text(460, 350, "one row, one number", size=19),
             box(20, 372, 600, 94, AMBER, rx=10), text(320, 406, "SUM adds the values. COUNT(*) counts rows.", size=20, bold=True),
             text(320, 436, "In the shop: 199,985 lines add up to 314,326 items.", size=18)]
    write("sql-sum.svg", svg(ALT5_SUM, parts))

    # 2. AVG and ROUND
    parts = [text(320, 38, "AVG and ROUND", size=26, bold=True),
             *grid(30, 62, ["price"], [["10"], ["20"], ["30"], ["40"]], [150], size=24, rh=38, hl={(r, 0): BLUE for r in range(4)}),
             arrow("M190 160H250"),
             box(256, 80, 164, 56, PURPLE, rx=10), text(338, 106, "total", size=19), text(338, 128, "100", size=22, bold=True),
             text(338, 164, "divided by", size=17),
             box(256, 176, 164, 56, PURPLE, rx=10), text(338, 202, "how many", size=19), text(338, 224, "4", size=22, bold=True),
             arrow("M424 156H474"),
             box(480, 126, 140, 70, GRN2, rx=10), text(550, 156, "average", size=19), text(550, 184, "25", size=26, bold=True),
             panel(40, 272, 560, 40), *code_lines(56, 298, [[("ROUND", KW), ("(", PUN), ("AVG", KW), ("(price), ", NAME), ("2", NUM), (")", PUN)]], size=20),
             text(320, 346, "25.855  becomes  25.86", size=24, bold=True),
             box(20, 372, 600, 94, AMBER, rx=10), text(320, 406, "The 2 is how many decimal places to keep.", size=20, bold=True),
             text(320, 436, "Use ROUND on every average and every money total.", size=18)]
    write("sql-avg-round.svg", svg(ALT5_AVG, parts))

    # 3. MIN and MAX
    vals = ["29.99", "99.99", "19.99", "39.99"]
    parts = [text(320, 38, "MIN and MAX", size=26, bold=True),
             *grid(30, 62, ["price"], [[v] for v in vals], [180], size=24, rh=50,
                   hl={(0, 0): BLUE, (1, 0): PURPLE, (2, 0): GRN2, (3, 0): BLUE}),
             arrow("M222 138H292"),
             panel(300, 110, 320, 40), *code_lines(314, 136, [[("MIN", KW), ("(price)", NAME)]], size=20),
             text(460, 186, "smallest: 19.99", size=22, bold=True, fill=GRN2[1]),
             panel(300, 214, 320, 40), *code_lines(314, 240, [[("MAX", KW), ("(price)", NAME)]], size=20),
             text(460, 290, "biggest: 99.99", size=22, bold=True, fill=PURPLE[1]),
             text(120, 330, "4 prices", size=18),
             box(20, 372, 600, 94, AMBER, rx=10), text(320, 406, "They give the value, not the whole row.", size=20, bold=True),
             text(320, 436, "In the shop the games cost 4.99 to 99.99.", size=18)]
    write("sql-min-max.svg", svg(ALT5_MINMAX, parts))

    # 4. report
    parts = [text(320, 38, "A report in one row", size=26, bold=True),
             panel(20, 56, 330, 184),
             *code_lines(34, 86, [[("SELECT ", KW), ("COUNT", KW), ("(*),", PUN)], [("  SUM", KW), ("(stock),", NAME)], [("  ROUND", KW), ("(", PUN), ("AVG", KW), ("(price),", NAME), (" 2", NUM), (")", PUN), (",", PUN)],
                                [("  MIN", KW), ("(price),", NAME)], [("  MAX", KW), ("(price)", NAME)], [("FROM ", KW), ("games;", NAME)]], size=19, lh=28),
             arrow("M180 244V268"),
             *grid(20, 274, ["games", "copies", "avg", "min", "max"], [["1000", "29530", "25.86", "4.99", "99.99"]], [96, 110, 100, 96, 110], size=18, rh=40,
                   hl={(0, c): GRN2 for c in range(5)}),
             text(500, 120, "five functions", size=21, bold=True), text(500, 150, "five numbers", size=21, bold=True),
             text(500, 180, "one row", size=21, bold=True),
             box(20, 368, 600, 98, AMBER, rx=10), text(320, 402, "Use a comma between functions. Use AS to name them.", size=19, bold=True),
             text(320, 432, "Do not add a plain column such as title.", size=18)]
    write("sql-report.svg", svg(ALT5_REPORT, parts))

    # 5. totals with WHERE
    parts = [text(320, 38, "Filter first, then add up", size=26, bold=True),
             box(120, 56, 400, 64, BLUE, rx=10), text(320, 86, "games: 1,000 rows", size=22, bold=True), text(320, 110, "stock in every row", size=17),
             arrow("M320 124V160"),
             panel(60, 164, 520, 40), *code_lines(76, 190, [[("WHERE ", KW), ("platform ", NAME), ("= ", PUN), ("'PC'", STR)]], size=19),
             arrow("M320 208V244"),
             box(120, 248, 400, 64, GRN2, rx=10), text(320, 278, "246 PC games kept", size=22, bold=True), text(320, 302, "the other 754 are left out", size=17),
             arrow("M320 316V352"),
             panel(60, 356, 520, 40), *code_lines(76, 382, [[("SELECT ", KW), ("SUM", KW), ("(stock) ", NAME), ("FROM ", KW), ("games", NAME)]], size=19),
             box(20, 412, 600, 56, PURPLE, rx=10), text(320, 438, "Result: 6794 copies", size=22, bold=True),
             text(320, 460, "all 1,000 games would give 29530", size=17)]
    write("sql-total-where.svg", svg(ALT5_WHERE, parts))

    # 6. strftime
    rows5 = [("%Y", "2025"), ("%m", "12"), ("%Y-%m", "2025-12")]
    parts = [text(320, 38, "Picking part of a date", size=26, bold=True),
             box(170, 56, 300, 60, BLUE, rx=10), text(320, 98, "2025-12-25", size=32, bold=True, mono=True)]
    for i, (code, ans) in enumerate(rows5):
        y = 150 + i * 70
        parts += [panel(30, y, 340, 48), *code_lines(44, y + 31, [[("strftime", KW), ("('", PUN), (code, STR), ("', date)", NAME)]], size=19),
                  arrow(f"M376 {y + 24}H420"),
                  box(426, y, 190, 48, GRN2, rx=10), text(521, y + 32, ans, size=24, bold=True, mono=True)]
    parts += [box(20, 372, 600, 94, AMBER, rx=10), text(320, 404, "The answer is text, so write it in quotes.", size=20, bold=True),
              text(320, 434, "strftime('%Y', order_date) = '2025'", size=19, mono=True)]
    write("sql-strftime.svg", svg(ALT5_DATE, parts))


def section_6():
    """Section 6 Adding, Changing and Deleting. Rows are real rows of files/sql-course/shop-small.db."""
    import sqlite3
    from make_sql_section6 import ALT6
    db = sqlite3.connect(str(OUT.parent.parent / "files" / "sql-course" / "shop-small.db"))
    g = lambda lo, hi, c="game_id, title, genre, price": db.execute(f"SELECT {c} FROM games WHERE game_id BETWEEN {lo} AND {hi} ORDER BY 1").fetchall()  # noqa: E731

    # 1. INSERT one row
    last = g(39, 40)
    parts = [text(320, 36, "INSERT adds a new row", size=26, bold=True),
             panel(100, 52, 440, 126), *code_lines(116, 80, [[("INSERT INTO ", KW), ("games", NAME)], [("VALUES ", KW), ("(41, ", NUM), ("'Star Tiles'", STR), (",", PUN)],
                                                          [("  'Puzzle'", STR), (", ", PUN), ("'Phone'", STR), (", 6.99,", NUM)], [("  20, ", NUM), ("'2026-12-01'", STR), (");", PUN)]], size=19, lh=27),
             arrow("M320 186V214"),
             *grid(50, 222, ["game_id", "title", "genre", "price"], [list(r) for r in last] + [[41, "Star Tiles", "Puzzle", 6.99]], [100, 200, 130, 110], size=18, rh=34,
                   hl={(2, c): GRN2 for c in range(4)}),
             text(320, 392, "...and 3 more columns", size=17, fill=LINE),
             box(40, 410, 560, 54, AMBER, rx=10), text(320, 444, "A new row at the bottom: 40 rows become 41.", size=21, bold=True)]
    write("sql-insert-row.svg", svg(ALT6["insert"], parts))

    # 2. INSERT with named columns
    parts = [text(320, 36, "Name the columns first", size=26, bold=True),
             panel(60, 52, 520, 126), *code_lines(76, 80, [[("INSERT INTO ", KW), ("games", NAME)], [("  (title, genre, platform,", NAME)], [("  price, stock, release_date)", NAME)],
                                                         [("VALUES ", KW), ("('Star Tiles', ...);", STR)]], size=19, lh=27),
             arrow("M320 186V212"),
             *grid(70, 220, ["game_id", "title", "genre", "price"], [[41, "Star Tiles", "Puzzle", 6.99]], [100, 190, 130, 110], size=18, rh=36,
                   hl={(-1, 0): AMBER, (0, 0): AMBER, (0, 1): GRN2, (0, 2): GRN2, (0, 3): GRN2}),
             arrow("M120 300V334", color=AMBER[1]), text(120, 362, "not in my list:", size=18, bold=True, fill=AMBER[1]), text(120, 384, "SQL made it", size=18, bold=True, fill=AMBER[1]),
             box(250, 322, 350, 74, GRN2, rx=10), text(425, 352, "These come from the", size=19), text(425, 378, "values in my list", size=19),
             box(40, 414, 560, 52, BLUE, rx=10), text(320, 447, "A column left out is filled in or left empty.", size=20, bold=True)]
    write("sql-insert-named.svg", svg(ALT6["named"], parts))

    # 3. UPDATE and SET
    rows3 = g(1, 3, "game_id, title, price")
    after3 = [list(r) for r in rows3]
    after3[0][2] = 14.99
    parts = [text(320, 36, "UPDATE changes a value", size=26, bold=True),
             panel(160, 52, 320, 100), *code_lines(176, 80, [[("UPDATE ", KW), ("games", NAME)], [("SET ", KW), ("price = ", NAME), ("14.99", NUM)], [("WHERE ", KW), ("game_id = ", NAME), ("1", NUM), (";", PUN)]], size=19, lh=27),
             text(150, 196, "Before", size=22, bold=True), text(490, 196, "After", size=22, bold=True),
             *grid(15, 208, ["id", "title", "price"], [list(r) for r in rows3], [50, 150, 90], size=18, rh=36, hl={(0, 0): AMBER, (0, 1): AMBER, (0, 2): AMBER}),
             arrow("M312 262H342"),
             *grid(345, 208, ["id", "title", "price"], after3, [50, 150, 90], size=18, rh=36, hl={(0, 2): GRN2}),
             text(160, 372, "WHERE picks this row", size=19, fill=AMBER[1], bold=True),
             text(490, 372, "only its price changes", size=19, fill=GRN2[1], bold=True),
             box(40, 396, 560, 70, BLUE, rx=10), text(320, 426, "SET gives the new value.", size=21, bold=True), text(320, 452, "The other rows stay the same.", size=20)]
    write("sql-update-set.svg", svg(ALT6["update"], parts))

    # 4. UPDATE with and without WHERE
    rows4 = g(10, 12, "game_id, title, stock")
    one = [list(r) for r in rows4]
    one[1][2] = 0
    allr = [[r[0], r[1], 0] for r in rows4]
    parts = [text(320, 34, "No WHERE changes every row", size=26, bold=True),
             text(160, 74, "With WHERE", size=23, bold=True, fill=GRN2[1]), text(480, 74, "No WHERE", size=23, bold=True, fill=RED[1]),
             panel(15, 88, 290, 78), *code_lines(26, 114, [[("SET ", KW), ("stock = ", NAME), ("0", NUM)], [("WHERE ", KW), ("game_id = ", NAME), ("11", NUM), (";", PUN)]], size=18, lh=26),
             panel(335, 88, 290, 78), *code_lines(346, 114, [[("UPDATE ", KW), ("games", NAME)], [("SET ", KW), ("stock = ", NAME), ("0", NUM), (";", PUN)]], size=18, lh=26),
             *grid(15, 184, ["id", "title", "stock"], one, [50, 170, 70], size=18, rh=36, hl={(1, 2): AMBER}),
             *grid(335, 184, ["id", "title", "stock"], allr, [50, 170, 70], size=18, rh=36, hl={(r, 2): RED for r in range(3)}),
             text(160, 352, "1 row changed", size=22, bold=True, fill=GRN2[1]), text(480, 352, "40 rows changed", size=22, bold=True, fill=RED[1]),
             box(40, 386, 560, 80, RED, rx=10), text(320, 420, "There is no undo!", size=24, bold=True), text(320, 450, "Reset database puts the shop back.", size=20)]
    write("sql-update-all.svg", svg(ALT6["updateall"], parts))

    # 5. DELETE
    rows5 = g(28, 30, "game_id, title, price")
    after5 = [list(r) for r in rows5 if r[0] != 29]
    parts = [text(320, 36, "DELETE removes a row", size=26, bold=True),
             panel(160, 52, 320, 76), *code_lines(176, 80, [[("DELETE FROM ", KW), ("games", NAME)], [("WHERE ", KW), ("game_id = ", NAME), ("29", NUM), (";", PUN)]], size=19, lh=27),
             text(150, 172, "Before: 40 rows", size=21, bold=True), text(490, 172, "After: 39 rows", size=21, bold=True),
             *grid(15, 186, ["id", "title", "price"], [list(r) for r in rows5], [50, 150, 90], size=18, rh=36, hl={(1, c): RED for c in range(3)}),
             arrow("M312 258H342"),
             *grid(345, 186, ["id", "title", "price"], after5, [50, 150, 90], size=18, rh=36),
             text(160, 354, "this row is removed", size=19, bold=True, fill=RED[1]),
             text(490, 354, "the others stay", size=19, bold=True, fill=LINE),
             box(40, 376, 560, 90, AMBER, rx=10), text(320, 410, "DELETE removes the whole row.", size=21, bold=True), text(320, 440, "With no WHERE, it removes every row.", size=20)]
    write("sql-delete-row.svg", svg(ALT6["delete"], parts))

    # 6. Check your change
    def step(y, n, code, result, col):
        out = [f'<circle cx="34" cy="{y + 50}" r="20" fill="{col[1]}"/>', text(34, y + 58, str(n), size=22, bold=True, fill="#ffffff"),
               panel(66, y, 290, 100), *code_lines(80, y + 28, code, size=18, lh=25), *result]
        return out
    pick = [[("SELECT ", KW), ("title, stock", NAME)], [("FROM ", KW), ("games", NAME)], [("WHERE ", KW), ("game_id = ", NAME), ("11", NUM), (";", PUN)]]
    upd = [[("UPDATE ", KW), ("games", NAME)], [("SET ", KW), ("stock = stock + ", NAME), ("10", NUM)], [("WHERE ", KW), ("game_id = ", NAME), ("11", NUM), (";", PUN)]]
    parts = [text(320, 34, "Look, change, look again", size=26, bold=True),
             *step(52, 1, pick, grid(376, 62, ["title", "stock"], [["Bubble Tactics", 3]], [150, 90], size=17, rh=34, hl={(0, 1): AMBER}), BLUE),
             *step(172, 2, upd, [box(376, 188, 244, 66, GRN2, rx=10), text(498, 216, "Done. 1 row", size=19, bold=True), text(498, 240, "was changed.", size=19, bold=True)], AMBER),
             *step(292, 3, pick, grid(376, 302, ["title", "stock"], [["Bubble Tactics", 13]], [150, 90], size=17, rh=34, hl={(0, 1): GRN2}), GRN2),
             arrow("M34 154V170", head=True), arrow("M34 274V290", head=True),
             text(320, 430, "Use the same WHERE in the SELECT", size=21, bold=True), text(320, 458, "and in the change.", size=21, bold=True)]
    write("sql-check-change.svg", svg(ALT6["check"], parts))


def section_7():
    """Section 7 Making Your Own Tables. The shop's own tables (games, customers) appear by name only."""
    from make_sql_section7 import ALT7

    # 1. CREATE TABLE anatomy
    parts = [text(320, 34, "CREATE TABLE makes a new table", size=26, bold=True),
             panel(100, 52, 440, 150), *code_lines(120, 84, [[("CREATE TABLE ", KW), ("pets", NAME), (" (", PUN)], [("  pet_id ", NAME), ("INTEGER", KW), (",", PUN)],
                                                          [("  name ", NAME), ("TEXT", KW), (",", PUN)], [("  age ", NAME), ("INTEGER", KW)], [(");", PUN)]], size=20, lh=28),
             arrow("M320 210V240"),
             *grid(60, 250, ["pet_id", "name", "age"], [], [140, 160, 110], size=19, rh=40),
             text(550, 277, "0 rows", size=22, bold=True, fill=LINE),
             box(40, 316, 270, 70, BLUE, rx=10), text(175, 346, "name, then type", size=21, bold=True), text(175, 372, "for each column", size=21, bold=True),
             box(330, 316, 270, 70, GREEN, rx=10), text(465, 346, "commas between", size=21, bold=True), text(465, 372, "the columns", size=21, bold=True),
             box(40, 404, 560, 60, AMBER, rx=10), text(320, 440, "A new table is empty: columns, no rows.", size=22, bold=True)]
    write("sql-create-table.svg", svg(ALT7["create"], parts))

    # 2. Four data types
    def card(x, y, col, word, what, eg):
        return [box(x, y, 280, 170, col, rx=12), text(x + 140, y + 44, word, size=28, bold=True, mono=True), text(x + 140, y + 86, what, size=20),
                text(x + 140, y + 120, eg, size=21, mono=True, bold=True, fill=col[1])]
    parts = [text(320, 34, "Four data types", size=26, bold=True),
             *card(30, 52, BLUE, "INTEGER", "whole numbers", "2024   12"), *card(330, 52, GREEN, "TEXT", "words and letters", "'Rex'  '0712345'"),
             *card(30, 238, AMBER, "REAL", "has a decimal point", "6.99   12.5"), *card(330, 238, PURPLE, "DATE", "text, year first", "'2026-12-21'"),
             box(40, 426, 560, 44, GREY, rx=10), text(320, 456, "Pick the type that fits the facts.", size=21, bold=True)]
    write("sql-column-types.svg", svg(ALT7["types"], parts))

    # 3. AUTOINCREMENT counts for you
    parts = [text(320, 32, "SQL counts for you", size=26, bold=True),
             *grid(40, 52, ["pet_id", "name"], [[1, "Rex"], [2, "Mia"], [3, "Sam"]], [110, 150], size=19, rh=36, hl={(0, 0): GRN2, (1, 0): GRN2, (2, 0): GRN2}),
             box(330, 60, 270, 120, GRN2, rx=10), text(465, 98, "You gave only", size=20, bold=True), text(465, 124, "the names.", size=20, bold=True), text(465, 158, "SQL gave 1, 2, 3.", size=20, bold=True),
             text(320, 228, "Delete Sam (3), then add Zed", size=21, bold=True, fill=LINE),
             arrow("M320 236V254"),
             *grid(40, 264, ["pet_id", "name"], [[1, "Rex"], [2, "Mia"], [4, "Zed"]], [110, 150], size=19, rh=36, hl={(2, 0): AMBER}),
             box(330, 272, 270, 120, AMBER, rx=10), text(465, 310, "Zed gets 4,", size=21, bold=True), text(465, 338, "not 3.", size=21, bold=True), text(465, 372, "3 is never reused.", size=19),
             box(40, 424, 560, 48, BLUE, rx=10), text(320, 455, "INTEGER PRIMARY KEY AUTOINCREMENT", size=20, bold=True, mono=True)]
    write("sql-primary-auto.svg", svg(ALT7["primary"], parts))

    # 4. NOT NULL and DEFAULT
    parts = [text(320, 32, "Two rules for a column", size=26, bold=True),
             panel(60, 48, 520, 78), *code_lines(80, 82, [[("name ", NAME), ("TEXT NOT NULL", KW), (",", PUN)], [("city ", NAME), ("TEXT DEFAULT ", KW), ("'Unknown'", STR)]], size=20, lh=30),
             box(30, 150, 285, 130, RED, rx=10), text(172, 184, "Only a city given", size=21, bold=True), text(172, 216, "Refused: name", size=20), text(172, 244, "must have a value.", size=20),
             box(325, 150, 285, 130, GREEN, rx=10), text(467, 184, "Only a name given", size=21, bold=True), text(467, 216, "SQL fills in the", size=20), text(467, 244, "city for you.", size=20),
             text(172, 330, "No row is added.", size=22, bold=True, fill=RED[1]),
             *grid(340, 300, ["name", "city"], [["Mia", "Unknown"]], [100, 170], size=19, rh=38, hl={(0, 1): AMBER}),
             box(40, 410, 560, 56, BLUE, rx=10), text(320, 446, "NOT NULL: always needed.  DEFAULT: filled in.", size=21, bold=True)]
    write("sql-not-null-default.svg", svg(ALT7["notnull"], parts))

    # 5. A new table fills up
    def stage(y, n, lines, rows, note):
        out = [f'<circle cx="26" cy="{y + 45}" r="18" fill="{AMBER[1]}"/>', text(26, y + 52, str(n), size=21, bold=True, fill="#ffffff"),
               panel(52, y, 270, 98), *code_lines(66, y + 32, lines, size=18, lh=26),
               *grid(345, y + 6, ["book_id", "title"], rows, [95, 190], size=18, rh=36, hl={(len(rows) - 1, c): GRN2 for c in range(2)} if rows else None)]
        out.append(text(345 + 142, y + 6 + 36 * (len(rows) + 1) + 24, note, size=19, bold=True, fill=LINE))
        return out
    parts = [text(320, 32, "A new table fills up", size=26, bold=True),
             *stage(44, 1, [[("CREATE TABLE ", KW), ("books", NAME)], [("  (book_id, title...);", NAME)]], [], "0 rows"),
             *stage(148, 2, [[("INSERT INTO ", KW), ("books", NAME)], [("VALUES ", KW), ("('Moon Pirates'", STR)], [("  ...);", NAME)]], [[1, "Moon Pirates"]], "1 row"),
             *stage(262, 3, [[("INSERT INTO ", KW), ("books", NAME)], [("VALUES ", KW), ("('Cake Wars'", STR)], [("  ...);", NAME)]], [[1, "Moon Pirates"], [2, "Cake Wars"]], "2 rows"),
             box(40, 424, 560, 48, AMBER, rx=10), text(320, 455, "Each INSERT adds a row. SQL numbers it.", size=21, bold=True)]
    write("sql-new-rows.svg", svg(ALT7["newrows"], parts))

    # 6. ADD COLUMN
    parts = [text(320, 32, "ADD COLUMN on a table with rows", size=26, bold=True),
             panel(100, 46, 440, 66), *code_lines(120, 76, [[("ALTER TABLE ", KW), ("pets", NAME)], [("ADD COLUMN ", KW), ("colour TEXT", NAME), (";", PUN)]], size=20, lh=28),
             text(150, 148, "Before", size=22, bold=True), text(470, 148, "After", size=22, bold=True),
             *grid(30, 160, ["pet_id", "name"], [[1, "Rex"], [2, "Mia"]], [100, 130], size=18, rh=36),
             arrow("M270 214H300"),
             *grid(320, 160, ["pet_id", "name", "colour"], [[1, "Rex", "NULL"], [2, "Mia", "NULL"]], [90, 100, 110], size=18, rh=36, hl={(0, 2): AMBER, (1, 2): AMBER}),
             text(320, 296, "With a DEFAULT, old rows get it instead:", size=20, bold=True),
             panel(30, 318, 250, 66), *code_lines(44, 346, [[("ADD COLUMN ", KW), ("colour TEXT", NAME)], [("  DEFAULT ", KW), ("'brown'", STR)]], size=17, lh=26),
             arrow("M285 352H312"),
             *grid(320, 308, ["pet_id", "name", "colour"], [[1, "Rex", "brown"], [2, "Mia", "brown"]], [90, 100, 110], size=18, rh=36, hl={(0, 2): GRN2, (1, 2): GRN2}),
             box(40, 428, 560, 44, AMBER, rx=10), text(320, 457, "NULL means empty. The old rows were first.", size=21, bold=True)]
    write("sql-alter-add.svg", svg(ALT7["alter"], parts))

    # 7. DROP TABLE
    def tab(x, y, name, col, dash=False):
        if dash:
            return [f'<rect x="{x}" y="{y}" width="240" height="46" rx="10" fill="#ffffff" stroke="{col}" stroke-width="3" stroke-dasharray="8 6"/>', text(x + 120, y + 31, name, size=22, bold=True, fill=col)]
        return [box(x, y, 240, 46, col, rx=10), text(x + 120, y + 31, name, size=22, bold=True, mono=True)]
    parts = [text(320, 32, "DROP TABLE deletes a table", size=26, bold=True),
             panel(150, 46, 340, 56), *code_lines(172, 82, [[("DROP TABLE ", KW), ("scrap", NAME), (";", PUN)]], size=22),
             text(150, 148, "Before", size=22, bold=True), text(490, 148, "After", size=22, bold=True),
             *tab(30, 162, "games", BLUE), *tab(30, 220, "customers", BLUE), *tab(30, 278, "scrap", RED),
             arrow("M284 300H340"),
             *tab(370, 162, "games", BLUE), *tab(370, 220, "customers", BLUE), *tab(370, 278, "scrap is gone", RED[1], dash=True),
             box(40, 360, 560, 106, AMBER, rx=10), text(320, 400, "There is no undo.", size=24, bold=True), text(320, 432, "Only drop tables you made yourself.", size=21, bold=True)]
    write("sql-drop-table.svg", svg(ALT7["drop"], parts))


def section_8():
    """Section 8 Tables That Work Together. Rows shown are real rows of shop-small.db (read here), so the pictures match the queries."""
    import sqlite3
    from make_sql_section8 import ALT8
    db = sqlite3.connect(str(Path(__file__).resolve().parent.parent / "files" / "sql-course" / "shop-small.db"))
    q = lambda sql: [list(r) for r in db.execute(sql).fetchall()]   # noqa: E731

    # 1. One big table repeats facts
    rows = [[3, "Quinn Taylor", "Stonehaven", "Tiny Dash"], [12, "Quinn Taylor", "Stonehaven", "Robot Tactics"],
            [27, "Quinn Taylor", "Stonehaven", "Jungle Club"], [49, "Quinn Taylor", "Stonehaven", "Lava Maze"]]
    parts = [text(320, 32, "One big table repeats facts", size=26, bold=True),
             *grid(20, 50, ["order_id", "customer", "city", "game"], rows, [92, 160, 140, 188], size=18, rh=38, hl={(r, 2): AMBER for r in range(4)}),
             text(320, 268, "flat_orders", size=20, bold=True, mono=True, fill=LINE),
             box(40, 290, 560, 56, AMBER, rx=10), text(320, 326, "Stonehaven is written 4 times", size=24, bold=True),
             box(40, 360, 560, 100, RED, rx=10), text(320, 396, "If Quinn moves, 4 cells must change.", size=22, bold=True), text(320, 432, "Miss one, and the data is wrong.", size=22, bold=True)]
    write("sql-repeat-data.svg", svg(ALT8["repeat"], parts))

    # 2. Split into two tables
    parts = [text(320, 32, "Store each fact once", size=26, bold=True),
             text(30, 70, "customers", size=22, bold=True, mono=True, anchor="start"),
             *grid(30, 82, ["customer_id", "first_name", "city"], [[1, "Quinn", "Stonehaven"]], [130, 130, 180], size=18, rh=38, hl={(0, 2): GRN2, (0, 0): GRN2}),
             arrow("M200 232V168"),
             text(30, 224, "orders", size=22, bold=True, mono=True, anchor="start"),
             *grid(30, 238, ["order_id", "customer_id"], [[3, 1], [12, 1], [27, 1], [49, 1]], [110, 130], size=18, rh=38, hl={(r, 1): AMBER for r in range(4)}),
             box(330, 244, 290, 92, GREEN, rx=10), text(475, 280, "The city is written", size=21, bold=True), text(475, 310, "once.", size=21, bold=True),
             box(330, 350, 290, 78, BLUE, rx=10), text(475, 384, "Orders hold only", size=20, bold=True), text(475, 410, "customer_id 1.", size=20, bold=True),
             box(30, 440, 580, 34, GREY, rx=10), text(320, 464, "If Quinn moves, one cell changes.", size=20, bold=True)]
    write("sql-split-tables.svg", svg(ALT8["split"], parts))

    # 3. Foreign key to primary key (real rows: orders 6-8, customers 20-22)
    o = q("SELECT order_id, customer_id FROM orders WHERE order_id BETWEEN 6 AND 8 ORDER BY order_id")
    c = q("SELECT customer_id, first_name, last_name FROM customers WHERE customer_id BETWEEN 20 AND 22 ORDER BY customer_id")
    assert o[1] == [7, 21] and c[1][0] == 21
    parts = [text(30, 40, "orders (child table)", size=21, bold=True, anchor="start"),
             *grid(30, 50, ["order_id", "customer_id"], o, [100, 130], size=17, rh=36, hl={(1, 1): AMBER}),
             arrow("M260 140H320V358H378", color=LINE),
             text(274, 128, "foreign key", size=20, bold=True, anchor="start", fill=AMBER[1]),
             text(30, 256, "customers (parent table)", size=21, bold=True, anchor="start"),
             *grid(30, 268, ["customer_id", "first_name", "last_name"], c, [124, 114, 104], size=17, rh=36, hl={(1, 0): GRN2, (1, 1): GRN2, (1, 2): GRN2}),
             text(392, 364, "primary key", size=20, bold=True, anchor="start", fill=GRN2[1]),
             box(30, 428, 580, 44, BLUE, rx=10), text(320, 458, "The 21 in orders finds row 21 in customers.", size=20, bold=True)]
    write("sql-fk-link.svg", svg(ALT8["fk"], parts))

    # 4. One customer, many orders (real: customer 22, orders 9, 35, 44, 59, 60)
    c22 = q("SELECT customer_id, first_name, last_name FROM customers WHERE customer_id = 22")
    o22 = q("SELECT order_id, customer_id FROM orders WHERE customer_id = 22 ORDER BY order_id")
    assert len(o22) == 5
    parts = [text(30, 36, "customers (parent table): 1 row", size=20, bold=True, anchor="start"),
             *grid(30, 48, ["customer_id", "first_name", "last_name"], c22, [124, 114, 104], size=17, rh=36, hl={(0, 0): GRN2}),
             text(30, 186, "orders (child table): 5 rows", size=20, bold=True, anchor="start"),
             *grid(30, 198, ["order_id", "customer_id"], o22, [100, 130], size=17, rh=36, hl={(r, 1): AMBER for r in range(5)}),
             *[arrow(f"M260 {198 + 36 * (i + 1) + 18}H320", head=False, width=3) for i in range(5)],
             arrow("M320 " + str(198 + 36 * 5 + 18) + "V126", width=3),
             box(340, 214, 270, 70, GREEN, rx=10), text(475, 244, "Many orders...", size=22, bold=True), text(475, 270, "one customer", size=22, bold=True),
             box(340, 300, 270, 96, AMBER, rx=10), text(475, 334, "The foreign key", size=21, bold=True), text(475, 362, "is in the many", size=21, bold=True), text(475, 386, "table.", size=21, bold=True)]
    write("sql-one-many.svg", svg(ALT8["onemany"], parts))

    # 5. JOIN puts two tables side by side (real: order 7, customer 21)
    o7 = q("SELECT order_id, customer_id FROM orders WHERE order_id = 7")
    c21 = q("SELECT customer_id, first_name, last_name FROM customers WHERE customer_id = 21")
    assert o7 == [[7, 21]] and c21 == [[21, "Omar", "Hughes"]]
    parts = [text(30, 40, "orders", size=21, bold=True, anchor="start"), text(300, 40, "customers", size=21, bold=True, anchor="start"),
             *grid(30, 50, ["order_id", "customer_id"], o7, [90, 124], size=17, rh=38, hl={(0, 1): AMBER}),
             text(265, 122, "=", size=44, bold=True, fill=AMBER[1]),
             *grid(286, 50, ["customer_id", "first_name", "last_name"], c21, [124, 110, 104], size=17, rh=38, hl={(0, 0): AMBER}),
             arrow("M100 132V214"), arrow("M526 132V176H430V214"),
             *grid(60, 220, ["order_id", "first_name", "last_name"], [[7, "Omar", "Hughes"]], [120, 160, 160], size=19, rh=38, hl={(0, c): GRN2 for c in range(3)}),
             text(320, 316, "one joined row", size=19, bold=True, fill=GRN2[1]),
             panel(30, 328, 580, 72), *code_lines(48, 358, [[("ON ", KW), ("orders.customer_id", NAME)], [("  = ", PUN), ("customers.customer_id", NAME)]], size=21, lh=30),
             box(30, 414, 580, 52, GREEN, rx=10), text(320, 448, "JOIN lines up the matching rows.", size=22, bold=True)]
    write("sql-join-side.svg", svg(ALT8["join"], parts))

    # 6. Orphan row (real: orders 59, 60; the orphan is the lesson's new order, 61)
    o = q("SELECT order_id, customer_id, order_date FROM orders WHERE order_id IN (59, 60) ORDER BY order_id") + [[61, 999, "2026-12-21"]]
    parts = [text(30, 40, "orders", size=21, bold=True, anchor="start"),
             *grid(30, 50, ["order_id", "customer_id", "order_date"], o, [90, 120, 150], size=18, rh=36, hl={(2, 1): RED}),
             arrow("M170 194V250", color=RED[1]),
             f'<rect x="60" y="256" width="250" height="62" rx="10" fill="#ffffff" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="8 6"/>',
             text(185, 284, "customer 999", size=21, bold=True, fill=RED[1]), text(185, 308, "does not exist", size=19, fill=RED[1]),
             box(410, 50, 200, 76, BLUE, rx=10), text(510, 82, "customers", size=22, bold=True, mono=True), text(510, 110, "ids 1 to 25", size=20),
             box(410, 150, 200, 50, AMBER, rx=10), text(510, 182, "orders: 61 rows", size=20, bold=True),
             box(410, 212, 200, 50, GREEN, rx=10), text(510, 244, "join finds: 60", size=20, bold=True),
             box(30, 340, 580, 56, RED, rx=10), text(320, 376, "An orphan row: its key points at nothing", size=22, bold=True),
             box(30, 410, 580, 56, AMBER, rx=10), text(320, 446, "SQLite lets it in. You must check.", size=22, bold=True)]
    write("sql-orphan-row.svg", svg(ALT8["orphan"], parts))

    # 7. A plan for a school library
    def table(x, y, w, h, name, tag, col, lines):
        out = [box(x, y, w, h, col, rx=12), text(x + w / 2, y + 30, name, size=24, bold=True, mono=True), text(x + w / 2, y + 54, tag, size=18, italic=True)]
        for i, (word, note, hot) in enumerate(lines):
            out.append(text(x + 16, y + 86 + 28 * i, word, size=19, mono=True, anchor="start", bold=hot, fill=AMBER[1] if hot else INK))
            out.append(text(x + w - 14, y + 86 + 28 * i, note, size=17, anchor="end", fill=AMBER[1] if hot else LINE, bold=hot))
        return out
    parts = [text(320, 28, "Plan: three tables, two links", size=24, bold=True),
             *table(30, 44, 270, 152, "members", "parent table", BLUE, [("member_id", "key", False), ("name", "", False), ("form", "", False)]),
             *table(340, 44, 270, 152, "books", "parent table", BLUE, [("book_id", "key", False), ("title", "", False), ("author", "", False)]),
             *table(150, 246, 340, 192, "loans", "child table", GREEN, [("loan_id", "key", False), ("member_id", "foreign key", True), ("book_id", "foreign key", True), ("loan_date", "", False)]),
             arrow("M220 244L170 200", color=AMBER[1]), arrow("M420 244L470 200", color=AMBER[1]),
             box(30, 446, 580, 30, AMBER, rx=10), text(320, 468, "loans links members to books", size=20, bold=True)]
    write("sql-library-plan.svg", svg(ALT8["library"], parts))


def section_9():
    """Section 9 Final Project: Shop Detective. Alt text comes from make_sql_section9.py (ALT9). Rows are real rows of shop-small.db."""
    import sqlite3
    from make_sql_section9 import ALT9
    db = sqlite3.connect(str(Path(__file__).resolve().parent.parent / "files" / "sql-course" / "shop-small.db"))
    q = lambda sql: [list(r) for r in db.execute(sql).fetchall()]   # noqa: E731

    # 1. From question to query
    rows = [("how many copies", "SUM(stock)"), ("only Sport games", "WHERE genre = 'Sport'"), ("the games table", "FROM games")]
    parts = [box(30, 18, 580, 60, BLUE, rx=10), text(320, 44, "How many Sport copies", size=22, bold=True), text(320, 68, "are in stock in all?", size=22, bold=True)]
    for i, (clue, clause) in enumerate(rows):
        y = 104 + i * 66
        parts += [box(30, y, 250, 50, AMBER, rx=10), text(155, y + 33, clue, size=20, bold=True),
                  arrow(f"M284 {y + 25}H336", color=LINE),
                  box(340, y, 270, 50, GRN2, rx=10), text(475, y + 33, clause, size=19, bold=True, mono=True)]
    parts += [text(155, 98, "clue", size=17, fill=AMBER[1], bold=True), text(475, 98, "clause", size=17, fill=GRN2[1], bold=True),
              arrow("M320 308V334"),
              panel(110, 340, 420, 120), *code_lines(134, 376, [[("SELECT ", KW), ("SUM", NAME), ("(stock)", PUN)], [("FROM ", KW), ("games", NAME)], [("WHERE ", KW), ("genre ", NAME), ("= ", PUN), ("'Sport'", STR), (";", PUN)]], size=22, lh=34)]
    write("sql-detective-plan.svg", svg(ALT9["plan"], parts))

    # 2. Sense check
    parts = [text(320, 36, "Does the answer make sense?", size=26, bold=True),
             box(30, 60, 580, 56, GREY, rx=8), text(320, 96, "all customers: 20,000", size=22, bold=True),
             box(30, 60, 9, 56, AMBER, rx=2),
             arrow("M34 122V160", color=AMBER[1]), text(46, 184, "279 customers have no city", size=21, bold=True, anchor="start", fill=AMBER[1]),
             box(30, 214, 280, 150, GRN2, rx=12), text(170, 250, "279", size=34, bold=True), text(170, 286, "smaller than 20,000", size=19, bold=True),
             text(170, 314, "A small share.", size=19), text(170, 342, "Believable.", size=19, bold=True, fill=GRN2[1]),
             box(330, 214, 280, 150, RED, rx=12), text(470, 250, "25,000", size=34, bold=True), text(470, 286, "more than all customers", size=19, bold=True),
             text(470, 314, "Impossible.", size=19), text(470, 342, "Look for a mistake.", size=19, bold=True, fill=RED[1]),
             box(30, 394, 580, 62, BLUE, rx=10), text(320, 432, "Sense check: could this answer be right?", size=23, bold=True)]
    write("sql-sense-check.svg", svg(ALT9["sense"], parts))

    # 3. Find the mistake, then fix it (the mess lesson 4 plants: game 41 with price 5999, order 61 twice)
    g = q("SELECT game_id, title, price FROM games WHERE game_id IN (39, 40) ORDER BY game_id") + [[41, "Star Tiles", "5999"]]
    o = q("SELECT order_id, customer_id, order_date FROM orders WHERE order_id = 60") + [[61, 3, "2026-12-01"], [62, 3, "2026-12-01"]]
    parts = [text(14, 30, "games", size=20, bold=True, mono=True, anchor="start"),
             *grid(14, 40, ["game_id", "title", "price"], g, [80, 110, 76], size=15, rh=34, hl={(2, 2): RED}),
             text(240, 204, "odd value", size=20, bold=True, fill=RED[1]),
             text(300, 30, "orders", size=20, bold=True, mono=True, anchor="start"),
             *grid(300, 40, ["order_id", "customer_id", "order_date"], o, [84, 110, 110], size=15, rh=34, hl={**{(1, c): AMBER for c in range(3)}, **{(2, c): AMBER for c in range(3)}}),
             text(452, 204, "duplicate row", size=20, bold=True, fill=AMBER[1])]
    steps = [("1  Find", "ORDER BY price DESC", BLUE), ("2  Fix", "UPDATE games SET price", GRN2), ("3  Check", "SELECT with the same WHERE", GREY)]
    for i, (h, c, col) in enumerate(steps):
        y = 226 + i * 76
        parts += [box(30, y, 580, 66, col, rx=10), text(46, y + 28, h, size=21, bold=True, anchor="start"), text(46, y + 54, c, size=19, mono=True, anchor="start")]
    parts += [text(320, 470, "Look, fix, then look again.", size=21, bold=True, fill=LINE)]
    write("sql-find-fix.svg", svg(ALT9["findfix"], parts))

    # 4. Plan your own database (the example answer: bands and gigs)
    def tbl(x, y, w, name, tag, col, lines):
        out = [box(x, y, w, 56 + 30 * len(lines), col, rx=12), text(x + w / 2, y + 28, name, size=23, bold=True, mono=True), text(x + w / 2, y + 48, tag, size=17, italic=True)]
        for i, (word, note) in enumerate(lines):
            out.append(text(x + 14, y + 78 + 30 * i, word, size=18, mono=True, anchor="start", bold=bool(note)))
            out.append(text(x + w - 12, y + 78 + 30 * i, note, size=16, anchor="end", fill=AMBER[1], bold=True))
        return out
    parts = [text(320, 30, "Plan your own database", size=25, bold=True),
             *tbl(24, 48, 270, "bands", "parent table", BLUE, [("band_id", "key"), ("name", ""), ("genre", "")]),
             *tbl(330, 48, 290, "gigs", "child table", GREEN, [("gig_id", "key"), ("band_id", "foreign key"), ("venue", ""), ("gig_date", "")]),
             arrow("M330 130H298", color=AMBER[1]),
             box(24, 238, 596, 38, GREY, rx=8), text(322, 264, "Test data: 3 bands, 3 gigs", size=20, bold=True)]
    for i, t in enumerate(["1  Choose the things you store (entities)", "2  Give each one columns and a primary key", "3  Make the parent table first", "4  Add test data, then check with a JOIN"]):
        parts += [box(24, 294 + i * 44, 596, 38, AMBER if i == 0 else GRN2 if i == 3 else BLUE, rx=8), text(40, 320 + i * 44, t, size=20, bold=True, anchor="start")]
    write("sql-own-plan.svg", svg(ALT9["ownplan"], parts))


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
    section_7()
    section_8()
    section_9()
