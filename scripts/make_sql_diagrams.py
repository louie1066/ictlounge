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
             text(176, 148, "SELECT", size=34, mono=True, fill=KW, anchor="start"),
             text(326, 148, "*", size=34, mono=True, fill=PUN, anchor="start"),
             text(176, 198, "FROM", size=34, mono=True, fill=KW, anchor="start"),
             text(286, 198, "games", size=34, mono=True, fill=NAME, anchor="start"),
             text(388, 198, ";", size=34, mono=True, fill=PUN, anchor="start"),
             arrow("M170 136H70V96", head=False), text(70, 86, "show", size=20, bold=True, fill=BLUE[1]),
             arrow("M346 128V96H470", head=False), text(476, 102, "every column", size=20, bold=True, fill=PURPLE[1], anchor="start"),
             arrow("M170 186H70V250", head=False), text(70, 274, "look in", size=20, bold=True, fill=BLUE[1]),
             arrow("M336 214V256", head=False), text(336, 280, "this table", size=20, bold=True, fill=GREEN[1]),
             arrow("M406 190H560V250", head=False), text(560, 274, "end", size=20, bold=True, fill=RED[1]),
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


if __name__ == "__main__":
    section_1()
