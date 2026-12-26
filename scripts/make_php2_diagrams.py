"""Draws the SVG diagrams for PHP and SQL into images/php-course-2/. Run: python3 scripts/make_php2_diagrams.py
Same look and helpers as PHP Basic (scripts/make_php_diagrams.py): 640 x 480, text 18px or larger. The lesson JSON has the longer alt text.
Then run: python3 scripts/fix_arrows.py images/php-course-2/*.svg. New file names only (browser cache)."""
import make_php_diagrams as pd
from make_php_diagrams import (AMBER, BLUE, C_TAG, GREEN, GREY, INK, LINE, PH, PUN, PURPLE, RED, STR, WHITE, arrow, at, box, browser, line, text)

pd.OUT = pd.OUT.parent / "php-course-2"
pd.OUT.mkdir(parents=True, exist_ok=True)
write = pd.write
V = "#7dd3fc"   # variables


def head(words):
    return text(320, 42, words, size=26, bold=True)


def note(y, words, size=21):
    return text(320, y, words, size=size, bold=True)


def dark(x, y, w, h, pieces, s):
    """A dark box with one line of code in the middle."""
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>',
            line(x + w / 2 - sum(len(t) for t, _ in pieces) * 0.602 * s / 2, y + h / 2 + s * 0.34, pieces, s)]


def drum(x, y, w, h, col, e=16):
    """A database: a drum. x, y: the top left corner."""
    r = w / 2
    return [f'<path d="M{x} {y + e}V{y + h - e}A{r} {e} 0 0 0 {x + w} {y + h - e}V{y + e}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>',
            f'<ellipse cx="{x + r}" cy="{y + e}" rx="{r}" ry="{e}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>']


def table(x, y, widths, rows, size=19, lh=32, col=GREEN):
    """A small table. The first row is the heading."""
    out, w = [box(x, y, sum(widths), lh * len(rows), WHITE, rx=4), box(x, y, sum(widths), lh, col, rx=4)], sum(widths)
    for r, row in enumerate(rows):
        px = x
        if r:
            out.append(f'<path d="M{x} {y + r * lh}H{x + w}" stroke="{col[1]}" stroke-width="2"/>')
        for c, words in zip(widths, row):
            out.append(text(px + 10, y + r * lh + lh * 0.7, words, size=size, anchor="start", bold=r == 0))
            px += c
    return out


def section_1():
    # 1. Browser, PHP, database
    b, top = browser(14, 120, 164, 150, tab="Shop", url="/")
    write("php2-three-parts.svg", "The browser asks PHP, PHP asks the database, and the answers come back", [
        head("PHP stands in the middle"),
        text(96, 104, "Browser", size=22, bold=True, fill=BLUE[1]), *b, text(96, top + 38, "Space Racer", size=21, bold=True),
        text(320, 104, "PHP", size=22, bold=True, fill=PURPLE[1]), box(246, 120, 148, 150, PURPLE, rx=12), text(320, 186, "index.php", size=21, bold=True, mono=True), text(320, 220, "on the server", size=19),
        text(552, 104, "Database", size=22, bold=True, fill=GREEN[1]), *drum(482, 120, 140, 150, GREEN), text(552, 204, "shop.db", size=21, bold=True, mono=True), text(552, 234, "40 games", size=19),
        arrow("M184 166H238"), text(211, 154, "1", size=22, bold=True), arrow("M400 166H474"), text(437, 154, "2", size=22, bold=True),
        arrow("M476 236H402"), text(437, 224, "3", size=22, bold=True), arrow("M240 236H186"), text(211, 224, "4", size=22, bold=True),
        box(20, 300, 600, 160, GREY, rx=10),
        *[text(40, 336 + k * 36, w, size=21, anchor="start") for k, w in enumerate(("1  Please send me the page", "2  A query: SELECT * FROM games", "3  The result: rows with games", "4  The finished page, in HTML"))]])

    # 2. A variable is gone, stored data stays
    write("php2-stored-data.svg", "A variable is gone when the page has finished. Data in the database stays", [
        head("What is left when the page has finished?"),
        text(262, 88, "while the page runs", size=20, bold=True), text(512, 88, "after the page", size=20, bold=True),
        box(16, 102, 608, 160, AMBER, rx=12), text(86, 174, "Variable", size=22, bold=True), text(86, 204, "$game", size=21, mono=True),
        box(170, 130, 184, 104, WHITE, rx=8), text(262, 190, "Lava Maze", size=25, bold=True), arrow("M364 182H410"),
        '<rect x="420" y="130" width="184" height="104" rx="8" fill="none" stroke="#64748b" stroke-width="3" stroke-dasharray="9 8"/>', text(512, 190, "gone", size=25, bold=True, fill=RED[1]),
        box(16, 278, 608, 160, GREEN, rx=12), text(86, 350, "Database", size=22, bold=True), text(86, 380, "shop.db", size=21, mono=True),
        *drum(180, 298, 164, 120, WHITE, 14), text(262, 372, "Lava Maze", size=25, bold=True), arrow("M364 358H410"),
        *drum(430, 298, 164, 120, WHITE, 14), text(512, 372, "Lava Maze", size=25, bold=True),
        text(320, 466, "The next visitor sees the data too.", size=20, bold=True)])

    # 3. Class, new, object
    write("php2-object.svg", "new makes an object from the class DateTime. The object has methods", [
        head("From a plan to an object"),
        box(16, 84, 220, 200, GREY, rx=12), text(126, 120, "Class", size=24, bold=True), text(126, 152, "the plan", size=20),
        '<rect x="34" y="172" width="184" height="92" rx="8" fill="#ffffff" stroke="#64748b" stroke-width="3" stroke-dasharray="9 8"/>', text(126, 226, "DateTime", size=24, bold=True, mono=True),
        text(294, 166, "new", size=26, bold=True, mono=True, fill=PURPLE[1]), arrow("M246 184H342"),
        box(354, 84, 270, 300, BLUE, rx=12), text(489, 120, "Object", size=24, bold=True), text(489, 152, "in the variable $now", size=20),
        text(372, 192, "It holds data:", size=20, bold=True, anchor="start"), box(372, 202, 234, 48, WHITE, rx=8), text(489, 234, "25 Dec 2026, 18:43", size=21),
        text(372, 286, "It can do jobs:", size=20, bold=True, anchor="start"), box(372, 296, 112, 48, AMBER, rx=8), text(428, 327, "format()", size=20, bold=True, mono=True), box(494, 296, 112, 48, AMBER, rx=8), text(550, 327, "modify()", size=20, bold=True, mono=True),
        text(489, 372, "These are its methods", size=19),
        *dark(16, 306, 322, 66, [("$now", V), (" = ", PUN), ("new ", PH), ("DateTime();", PUN)], 20),
        note(436, "One plan can make many objects.")])

    # 4. The arrow
    s, x = 40, 72
    write("php2-arrow.svg", "The parts of a method call: object, arrow, method and brackets", [
        head("Object, arrow, method"),
        '<rect x="50" y="176" width="540" height="88" rx="12" fill="#0b1220"/>',
        line(x, 234, [("$now", V), ("->", PH), ("format", "#fde68a"), ('("Y")', STR), (";", PUN)], s),
        box(20, 78, 190, 58, BLUE, rx=10), text(115, 115, "the object", size=22, bold=True), arrow(f"M115 136V172", color=BLUE[1], width=3),
        box(238, 78, 382, 58, AMBER, rx=10), text(429, 115, "the method: the job to do", size=22, bold=True), arrow(f"M{at(x, s, 8)} 136V172", color=AMBER[1], width=3),
        box(60, 312, 256, 84, PURPLE, rx=10), text(188, 346, "The arrow", size=22, bold=True), text(188, 376, "a minus sign and a >", size=20), arrow(f"M{at(x, s, 4) + 12} 312V268", color=PURPLE[1], width=3),
        box(344, 312, 276, 84, GREEN, rx=10), text(482, 346, "Round brackets", size=22, bold=True), text(482, 376, "how to do it: show the year", size=20), arrow(f"M{at(x, s, 14)} 312V268", color=GREEN[1], width=3),
        note(446, "No spaces round the arrow.")])

    # 5. The DSN
    s = 36
    x = 320 - 16 * 0.602 * s / 2
    write("php2-dsn.svg", "The DSN has the kind of database, a colon and the file name. new PDO opens it", [
        head("What does PDO need to know?"),
        box(30, 72, 270, 58, PURPLE, rx=10), text(165, 109, "the kind of database", size=22, bold=True), box(330, 72, 280, 58, GREEN, rx=10), text(470, 109, "the name of the file", size=22, bold=True),
        '<rect x="90" y="172" width="460" height="80" rx="12" fill="#0b1220"/>', line(x, 224, [('"', PUN), ("sqlite", "#d8b4fe"), (":", PUN), ("shop.db", STR), ('"', PUN)], s),
        arrow(f"M{at(x, s, 3)} 130V168", color=PURPLE[1], width=3), arrow(f"M{at(x, s, 11)} 130V168", color=GREEN[1], width=3),
        arrow("M320 256V290"), *dark(150, 298, 340, 60, [("$db", V), (" = ", PUN), ("new ", PH), ("PDO(", PUN), ("$dsn", V), (");", PUN)], 24),
        box(60, 380, 520, 78, BLUE, rx=10), text(320, 412, "$db is the connection:", size=22, bold=True), text(320, 442, "the open line to the database", size=21)])

    # 6. A wrong file name
    parts = [head("Check the file name")]
    for k, (col, dsn, name, words, more) in enumerate(((GREEN, "sqlite:shop.db", "shop.db", ("games, customers,", "orders, order_items"), "The shop, with 4 tables"), (RED, "sqlite:shp.db", "shp.db", ("no tables",), "New and empty"))):
        y = 66 + k * 190
        parts += [box(16, y, 608, 176, col, rx=12), *dark(34, y + 34, 230, 52, [(dsn, STR)], 24), text(149, y + 126, more, size=21, bold=True), arrow(f"M274 {y + 60}H350"),
                  *drum(364, y + 14, 236, 148, WHITE), text(482, y + 74, name, size=22, bold=True, mono=True), *[text(482, y + 106 + n * 26, w, size=20) for n, w in enumerate(words)]]
    parts.append(note(468, "SQLite shows no error. It makes a new file."))
    write("php2-wrong-file.svg", "With the right file name PHP opens the shop. With a wrong name SQLite makes an empty database", parts)

    # 7. SQL, query, fetch
    parts = [head("Three steps to a value")]
    rows = ((BLUE, "1  Write the SQL", [("$sql", V), (' = "SELECT ..."', STR), (";", PUN)], "text"),
            (PURPLE, "2  Send it", [("$db", V), ("->", PH), ("query", "#fde68a"), ("(", PUN), ("$sql", V), (")", PUN)], "a result"),
            (GREEN, "3  Take a row", [("$result", V), ("->", PH), ("fetch", "#fde68a"), ("()", PUN)], "one row"))
    for k, (col, name, code, gives) in enumerate(rows):
        y = 62 + k * 104
        parts += [box(16, y, 608, 74, col, rx=12), text(32, y + 45, name, size=21, bold=True, anchor="start", fill=col[1]), *dark(216, y + 11, 274, 52, code, 20), text(557, y + 45, gives, size=21, bold=True)]
        parts.append(arrow(f"M320 {y + 76}V{y + 101}", width=3))
    parts += [box(16, 374, 608, 86, AMBER, rx=12), text(32, 425, "Show it", size=21, bold=True, anchor="start", fill=AMBER[1]), *dark(140, 390, 280, 54, [("echo ", PH), ("$game", V), ('["title"]', STR), (";", PUN)], 20), text(522, 424, "Space Racer", size=23, bold=True)]
    write("php2-query-steps.svg", "Write the SQL, send it with query, take a row with fetch and show a value", parts)

    # 8. fetch gives the next row
    parts = [head("Each fetch() gives the next row"), text(150, 86, "The result", size=22, bold=True), *table(24, 100, [180, 74], [["title", "price"], ["Space Racer", "19.99"], ["Drum Planet", "29.99"]], lh=66, size=21), text(151, 330, "no more rows", size=20)]
    for k, (col, a, b_) in enumerate(((GREEN, "1st fetch()", "Space Racer"), (GREEN, "2nd fetch()", "Drum Planet"), (RED, "3rd fetch()", "false"))):
        y = 166 + k * 66 if k < 2 else 298
        parts += [arrow(f"M286 {y + 33}H338"), box(348, y + 4, 274, 58, col, rx=8), text(360, y + 41, a, size=20, anchor="start"), text(612, y + 41, b_, size=20, bold=True, anchor="end")]
    parts += [box(60, 386, 520, 76, AMBER, rx=10), text(320, 418, "It is like taking cards", size=21, bold=True), text(320, 446, "from the top of a pile.", size=21, bold=True)]
    write("php2-fetch-rows.svg", "The first fetch gives row 1, the second gives row 2, and the third gives false", parts)

    # 9. A database error
    write("php2-error-message.svg", "A database error: the kind, a code to skip, and the useful words at the end", [
        head("How to read a database error"),
        box(20, 66, 600, 134, WHITE, rx=10), text(40, 102, "Uncaught PDOException:", size=22, bold=True, anchor="start", fill=PURPLE[1]),
        text(40, 140, "SQLSTATE[HY000]: General error: 1", size=21, anchor="start", fill=LINE), text(40, 180, "no such table: gmes", size=25, bold=True, anchor="start", fill=RED[1]),
        box(20, 222, 600, 62, PURPLE, rx=10), text(40, 261, "PDOException", size=21, bold=True, anchor="start"), text(230, 261, "The database could not do it.", size=20, anchor="start"),
        box(20, 296, 600, 62, GREY, rx=10), text(40, 335, "SQLSTATE ...", size=21, bold=True, anchor="start"), text(230, 335, "A code. You can skip it.", size=20, anchor="start"),
        box(20, 370, 600, 90, RED, rx=10), text(40, 408, "The last words", size=21, bold=True, anchor="start"), text(230, 408, "This is what went wrong.", size=20, anchor="start"), text(230, 438, "The table is games, not gmes.", size=20, anchor="start")])

    # 10. Three messages
    parts = [head("Three messages, three places to look")]
    for k, (col, msg, a, b_) in enumerate(((BLUE, "no such table: gmes", "Check the name after FROM.", "Then check the file name."), (GREEN, "no such column: titel", "Check the column name.", "Text needs single quotes: 'Puzzle'"), (AMBER, 'near "FORM": syntax error', "Check this word,", "and the word before it."))):
        y = 62 + k * 136
        parts += [box(16, y, 608, 124, col, rx=12), text(34, y + 38, msg, size=22, bold=True, anchor="start", mono=True), text(34, y + 74, a, size=21, anchor="start"), text(34, y + 104, b_, size=21, anchor="start")]
    write("php2-three-errors.svg", "Three database errors, and what to check for each one", parts)


def section_2():
    # 1. fetchAll takes every row
    parts = [head("fetchAll() takes all the rows"), text(130, 88, "The result", size=22, bold=True), *table(24, 102, [212], [["title"], ["Space Racer"], ["Drum Planet"], ["Frost Dash"]], lh=56, size=22),
             text(466, 88, "The array $games", size=22, bold=True), arrow("M246 242H318"), text(282, 226, "all", size=21, bold=True)]
    for k, name in enumerate(("Space Racer", "Drum Planet", "Frost Dash")):
        y = 158 + k * 56
        parts += [box(328, y, 54, 48, PURPLE, rx=8), text(355, y + 32, str(k), size=22, bold=True, mono=True), box(390, y, 230, 48, WHITE, rx=8), text(505, y + 32, name, size=22)]
    parts += [*dark(110, 352, 420, 52, [("$games", V), ("[", PUN), ("2", PH), ("][", PUN), ('"title"', STR), ("]", PUN)], 24), note(446, "Row number 2, column title: Frost Dash")]
    write("php2-fetch-all.svg", "fetchAll puts all the rows of the result in the array $games", parts)

    # 2. One row in each round
    parts = [head("In each round, $game is the next row"), text(94, 90, "Round", size=21, bold=True), text(294, 90, "$game", size=21, bold=True, mono=True), text(520, 90, "HTML sent", size=21, bold=True)]
    for k, (name, col) in enumerate((("Space Racer", BLUE), ("Drum Planet", GREEN), ("Frost Dash", AMBER))):
        y = 106 + k * 92
        parts += [box(16, y, 608, 76, col, rx=12), text(94, y + 48, str(k + 1), size=28, bold=True), box(190, y + 12, 208, 52, WHITE, rx=8), text(294, y + 46, name, size=22, bold=True), arrow(f"M406 {y + 38}H434"),
                  text(530, y + 45, "<li>" + name.split()[0] + " ...", size=20, mono=True)]
    parts += [*dark(110, 392, 420, 50, [("foreach ", PH), ("(", PUN), ("$games", V), (" as ", PH), ("$game", V), (")", PUN)], 22), note(470, "3 rows, so the block runs 3 times.")]
    write("php2-loop-rows.svg", "A foreach loop takes the rows one by one", parts)

    # 3. Before, in and after the loop
    parts = [head("What goes where?")]
    for k, (col, name, words, codes) in enumerate(((BLUE, "Before the loop", "one time", ("<table>", "<tr><th>Game</th></tr>")), (GREEN, "In the loop", "once for each game", ("<tr><td>$t</td></tr>",)), (BLUE, "After the loop", "one time", ("</table>",)))):
        y = 64 + k * 116
        parts += [box(16, y, 608, 102, col, rx=12), text(34, y + 46, name, size=22, bold=True, anchor="start", fill=col[1]), text(34, y + 76, words, size=20, anchor="start"),
                  f'<rect x="246" y="{y + 12}" width="362" height="78" rx="8" fill="#0b1220"/>',
                  *[line(262, y + (58 if len(codes) == 1 else 44 + n * 32), [(c, STR)], 23) for n, c in enumerate(codes)]]
    parts.append(note(452, "The heading row is not in the loop."))
    write("php2-table-parts.svg", "The heading row goes before the loop, the data rows in it and the end tag after it", parts)

    # 4. ORDER BY
    write("php2-order-by.svg", "ORDER BY sorts the rows in the database before PHP gets them", [
        head("The database sorts, PHP shows"),
        text(120, 92, "In the table", size=22, bold=True), *table(20, 106, [200], [["title"], ["Space Racer"], ["Drum Planet"], ["Frost Dash"]], lh=54, size=22),
        text(520, 92, "What PHP gets", size=22, bold=True), *table(420, 106, [200], [["title"], ["Drum Planet"], ["Frost Dash"], ["Space Racer"]], lh=54, size=22, col=PURPLE),
        arrow("M230 236H410"), *dark(236, 164, 168, 48, [("ORDER BY", PH)], 22), text(320, 270, "title, A to Z", size=20, bold=True),
        box(60, 356, 520, 96, AMBER, rx=10), text(320, 394, "Another order?", size=22, bold=True), text(320, 428, "Change the SQL, not the loop.", size=22)])

    # 5. With and without e()
    parts = [head("The same title, two pages"), box(60, 62, 520, 56, GREY, rx=10), text(320, 98, "Cats & <b>Dogs</b>", size=24, bold=True, mono=True)]
    for x, col, name, words in ((16, RED, "Without e()", "The browser uses the tags."), (330, GREEN, "With e()", "The browser shows the tags.")):
        parts += [arrow(f"M{x + 147} 120V158"), box(x, 166, 294, 220, col, rx=12), text(x + 147, 204, name, size=23, bold=True, fill=col[1]), box(x + 14, 222, 266, 92, WHITE, rx=8), text(x + 147, 352, words, size=20)]
    parts += ['<text x="163" y="276" font-size="26" text-anchor="middle" fill="#1e293b" font-family="Arial, sans-serif">Cats &amp; <tspan font-weight="900">Dogs</tspan></text>', text(477, 276, "Cats & <b>Dogs</b>", size=25),
              note(430, "e() makes text safe to show.")]
    write("php2-escape.svg", "Without e() the browser uses the tags in a title. With e() it shows them as text", parts)

    # 6. e() at the last moment
    parts = [head("Use e() at the last moment")]
    for k, (col, name, words) in enumerate(((GREY, "1  Somebody types it", "Tom & Jo"), (GREEN, "2  The database keeps it", "Tom & Jo"), (PURPLE, "3  PHP shows it with e()", "Tom &amp; Jo"))):
        y = 66 + k * 122
        parts += [box(16, y, 608, 92, col, rx=12), text(34, y + 54, name, size=22, bold=True, anchor="start", fill=col[1]), box(356, y + 16, 250, 60, WHITE, rx=8), text(481, y + 54, words, size=24, mono=True)]
        if k < 2:
            parts.append(arrow(f"M320 {y + 94}V{y + 119}", width=3))
    parts += [note(442, "Save the text just as it is."), text(320, 470, "&amp; is the code for the sign &.", size=20)]
    write("php2-where-e.svg", "The database keeps the text as it is. PHP uses e() when it shows the text", parts)

    # 7. List page and detail page
    a, top = browser(16, 72, 270, 270, tab="Games", url="index.php")
    b, top2 = browser(354, 72, 270, 270, tab="Game", url="game.php?id=3")
    parts = [head("One file shows every game"), *a, *b]
    for k, (name, n) in enumerate((("Drum Planet", 2), ("Frost Dash", 3), ("Garden Club", 4))):
        y = top + 16 + k * 50
        if n == 3:
            parts.append(box(26, y, 250, 42, AMBER, rx=8))
        parts += [text(40, y + 29, name, size=21, bold=True, anchor="start", fill=BLUE[1]), text(264, y + 29, f"id={n}", size=19, mono=True, anchor="end")]
    parts += [arrow(f"M290 {top + 87}H350"), text(489, top2 + 44, "Frost Dash", size=26, bold=True), text(489, top2 + 88, "Price: $12.99", size=21), text(489, top2 + 122, "In stock: 38", size=21),
              box(40, 368, 560, 88, PURPLE, rx=10), text(320, 402, "game.php reads the ID from the address.", size=21, bold=True), text(320, 434, "Another ID gives another game.", size=21)]
    write("php2-detail-page.svg", "A link with an ID opens the page of one game", parts)

    # 8. What (int) makes
    parts = [head("(int) always gives a whole number"), text(170, 86, "In the address", size=21, bold=True), text(496, 86, "In $id", size=21, bold=True)]
    for k, (a_, b_, col) in enumerate((("?id=3", "3", GREEN), ("?id=14", "14", GREEN), ("?id=abc", "0", AMBER), ("?id=3abc", "3", AMBER), ("nothing", "0", AMBER))):
        y = 100 + k * 62
        parts += [box(40, y, 260, 50, WHITE, rx=8), text(170, y + 33, a_, size=22, mono=a_ != "nothing"), arrow(f"M308 {y + 25}H424"), box(434, y, 124, 50, col, rx=8), text(496, y + 34, b_, size=24, bold=True, mono=True)]
        parts.append(text(364, y + 16, "(int)", size=18, bold=True, mono=True, fill=PURPLE[1]))
    parts.append(note(448, "No game has the number 0."))
    write("php2-int.svg", "What (int) makes from different values in the address", parts)

    # 9. No rows
    parts = [head("The query worked, but found nothing"), *dark(110, 62, 420, 52, [("WHERE ", PH), ("game_id = ", PUN), ("99", STR)], 24)]
    for x, col, name, gives, check in ((16, BLUE, "fetch()", "false", "=== false"), (330, GREEN, "fetchAll()", "[ ]", "=== []")):
        parts += [arrow(f"M{x + 147} 118V150"), box(x, 158, 294, 210, col, rx=12), text(x + 147, 194, name, size=24, bold=True, mono=True, fill=col[1]), text(x + 147, 224, "gives", size=20), box(x + 67, 236, 160, 46, WHITE, rx=8), text(x + 147, 267, gives, size=24, bold=True, mono=True),
                  *dark(x + 37, 300, 220, 50, [(check, "#fde68a")], 24)]
    parts += [box(60, 388, 520, 74, AMBER, rx=10), text(320, 418, "Check first. Then show a message:", size=21, bold=True), text(320, 448, "Game not found.", size=21)]
    write("php2-empty-result.svg", "With no rows, fetch gives false and fetchAll gives an empty array", parts)

    # 10. The plan of the project
    parts = [head("Game catalogue: the plan")]
    for x, name, title, rows in ((16, "index.php", "List page", ("40 games", "a table", "each title is a link")), (374, "game.php", "Detail page", ("one game,", "or the message", "Game not found."))):
        parts += [box(x, 66, 250, 230, BLUE if x < 100 else GREEN, rx=12), text(x + 125, 102, name, size=24, bold=True, mono=True), text(x + 125, 132, title, size=20), box(x + 14, 150, 222, 130, WHITE, rx=8),
                  *[text(x + 125, 188 + k * 36, w, size=21) for k, w in enumerate(rows)]]
    parts += [arrow("M270 180H368"), text(318, 164, "?id=14", size=19, bold=True, mono=True), arrow("M370 244H272"), text(320, 228, "All games", size=18, bold=True),
              text(320, 334, "Ready files for both pages", size=21, bold=True), box(40, 350, 270, 92, PURPLE, rx=10), text(175, 388, "db.php", size=23, bold=True, mono=True), text(175, 420, "opens the shop", size=20),
              box(330, 350, 270, 92, PURPLE, rx=10), text(465, 388, "tools.php", size=23, bold=True, mono=True), text(465, 420, "e() and money()", size=20)]
    write("php2-catalogue-plan.svg", "index.php links to game.php with an ID, and game.php links back", parts)


def bands(rows, top=62, h=124, gap=12, size=22):
    """Coloured bands, one under the other: (colour, bold words, then one or two lines). A word that starts with a tab is code in a dark box."""
    parts = []
    for k, (col, name, *lines) in enumerate(rows):
        y = top + k * (h + gap)
        parts += [box(16, y, 608, h, col, rx=12), text(34, y + 36, name, size=size, bold=True, anchor="start", fill=col[1])]
        for n, words in enumerate(lines):
            if words.startswith("\t"):
                parts += [f'<rect x="30" y="{y + 48 + n * 36}" width="580" height="34" rx="6" fill="#0b1220"/>', line(42, y + 72 + n * 36, [(words[1:], STR)], 21)]
            else:
                parts.append(text(34, y + 72 + n * 30, words, size=20, anchor="start"))
    return parts


def flow(steps, top=66, h=70, gap=30):
    """Boxes from top to bottom with an arrow between them: (colour, bold words, more words)."""
    parts = []
    for k, (col, name, words) in enumerate(steps):
        y = top + k * (h + gap)
        parts += [box(60, y, 520, h, col, rx=10), text(78, y + h / 2 + 8, name, size=22, bold=True, anchor="start"), text(562, y + h / 2 + 7, words, size=20, anchor="end")]
        if k:
            parts.append(arrow(f"M320 {y - gap + 2}V{y - 3}"))
    return parts


def section_3():
    # 1. Joined into SQL
    write("php2-join-into-sql.svg", "PHP puts the visitor's word between the quote marks of the query", [
        head("The visitor's word goes into your SQL"), box(200, 66, 240, 74, AMBER, rx=10), text(320, 96, "The visitor types", size=20), text(320, 126, "Racing", size=25, bold=True),
        arrow("M320 143V186"), *dark(20, 192, 600, 64, [("WHERE genre = ", PH), ("'", PUN), ("Racing", "#fcd34d"), ("'", PUN)], 27),
        box(20, 284, 330, 80, BLUE, rx=10), text(185, 332, "You wrote this part", size=22, bold=True), box(370, 284, 250, 80, AMBER, rx=10), text(495, 318, "The visitor", size=21, bold=True), text(495, 346, "typed this part", size=21, bold=True),
        note(410, "The database gets one long text."), note(442, "It cannot see who wrote which part.")])

    # 2. A quote mark too many
    write("php2-quote-mark.svg", "Racing gives two quote marks and works. Kid's gives three and breaks the query", [
        head("Count the quote marks"),
        box(16, 64, 608, 170, GREEN, rx=12), *dark(32, 80, 576, 58, [("genre = ", PH), ("'", PUN), ("Racing", STR), ("'", PUN)], 27), text(320, 174, "2 quote marks: start and end", size=22, bold=True), text(320, 208, "The query works.", size=21),
        box(16, 252, 608, 206, RED, rx=12), *dark(32, 268, 576, 58, [("genre = ", PH), ("'", PUN), ("Kid", STR), ("'", PUN), ("s'", "#fca5a5")], 27), text(320, 362, "3 quote marks: the text ends after Kid", size=22, bold=True),
        text(320, 396, "The letter s and the last mark are left over.", size=21), text(320, 430, "The query breaks.", size=21)])

    # 3. The attack
    write("php2-sql-injection.svg", "The attack text changes the query, so it finds every row", [
        head("The visitor changes your query"), text(34, 88, "Ava types her name", size=21, bold=True, anchor="start"), *dark(16, 98, 608, 56, [("WHERE name = ", PH), ("'Ava'", STR)], 25), text(608, 184, "1 row", size=22, bold=True, anchor="end", fill=GREEN[1]),
        text(34, 222, "An attacker types SQL", size=21, bold=True, anchor="start"), *dark(16, 232, 608, 56, [("WHERE name = ", PH), ("'", PUN), ("x' OR 'a' = 'a", "#fca5a5"), ("'", PUN)], 25), text(608, 318, "all 3 rows", size=22, bold=True, anchor="end", fill=RED[1]),
        box(16, 338, 292, 118, GREY, rx=10), text(162, 376, "name = 'x'", size=22, bold=True, mono=True), text(162, 408, "true for nobody", size=20),
        box(332, 338, 292, 118, RED, rx=10), text(478, 376, "'a' = 'a'", size=22, bold=True, mono=True), text(478, 408, "always true,", size=20), text(478, 434, "for every row", size=20)])

    # 4. A list of allowed words
    write("php2-allowed-list.svg", "Racing is on the list and goes to the query. Kid's is not on the list", [
        head("Is the word on your list?"), box(230, 70, 180, 190, BLUE, rx=12), text(320, 104, "The list", size=22, bold=True, fill=BLUE[1]), *[text(320, 144 + k * 38, w, size=22) for k, w in enumerate(("Racing", "Puzzle", "Sport"))],
        box(20, 84, 160, 60, GREEN, rx=10), text(100, 122, "Racing", size=23, bold=True), arrow("M184 114H223"), arrow("M414 114H457"), box(464, 74, 160, 80, GREEN, rx=10), text(544, 108, "Yes: send", size=21, bold=True), text(544, 136, "the query", size=21, bold=True),
        box(20, 190, 160, 60, RED, rx=10), text(100, 228, "Kid's", size=23, bold=True), arrow("M184 220H223"), arrow("M414 220H457"), box(464, 180, 160, 80, RED, rx=10), text(544, 214, "No: show", size=21, bold=True), text(544, 242, "a message", size=21, bold=True),
        box(40, 300, 560, 140, AMBER, rx=12), text(320, 340, "Good for a menu with a few words.", size=22, bold=True), text(320, 376, "Not for a search box:", size=22), text(320, 408, "there, every word is allowed.", size=22)])

    # 5. SQL and value apart
    write("php2-sql-and-value-apart.svg", "Joined: one text arrives. Prepared: first the SQL, then the value", [
        head("One text, or two parts?"),
        box(16, 62, 608, 150, RED, rx=12), text(34, 96, "Joined", size=22, bold=True, anchor="start", fill=RED[1]), *dark(32, 108, 390, 50, [("genre = ", PH), ("'Racing'", "#fcd34d")], 23), arrow("M428 133H476"), *drum(484, 86, 118, 96, GREY), text(543, 146, "?", size=30, bold=True), text(34, 192, "One text. The value can change the query.", size=20, anchor="start"),
        box(16, 230, 608, 222, GREEN, rx=12), text(34, 264, "Prepared", size=22, bold=True, anchor="start", fill=GREEN[1]), *dark(32, 276, 390, 50, [("genre = ", PH), ("?", "#fcd34d")], 23), arrow("M428 301H476"), text(452, 288, "1", size=22, bold=True),
        box(32, 344, 390, 50, AMBER, rx=8), text(227, 377, "Racing", size=23, bold=True), arrow("M428 369H476"), text(452, 356, "2", size=22, bold=True), *drum(484, 274, 118, 120, GREY), text(543, 344, "OK", size=26, bold=True), text(34, 432, "Two parts. The value is only data.", size=20, anchor="start")])

    # 6. Four steps
    parts = [head("Four steps for a safe query")]
    for k, (col, code, words) in enumerate(((BLUE, "WHERE genre = ?", "Write the SQL"), (PURPLE, "prepare($sql)", "Send the SQL"), (AMBER, "execute([$g])", "Send the value"), (GREEN, "fetchAll()", "Take the rows"))):
        y = 66 + k * 98
        parts += [box(16, y, 608, 82, col, rx=12), text(48, y + 51, str(k + 1), size=30, bold=True, fill=col[1]), text(84, y + 50, words, size=22, bold=True, anchor="start"), *dark(296, y + 14, 312, 54, [(code, STR)], 23)]
    write("php2-four-steps.svg", "Write the SQL, prepare it, execute it with the value, then take the rows", parts)

    # 7. Named values
    write("php2-named-values.svg", "The names in the SQL and the names in the array are the same", [
        head("The names join them"), text(34, 88, "In the SQL", size=22, bold=True, anchor="start"), f'<rect x="16" y="100" width="608" height="110" rx="8" fill="#0b1220"/>',
        line(36, 142, [("WHERE genre = ", PH), (":genre", "#fcd34d")], 26), line(36, 188, [("AND price < ", PH), (":max", "#86efac")], 26),
        text(34, 268, "In the array", size=22, bold=True, anchor="start"), f'<rect x="16" y="280" width="608" height="110" rx="8" fill="#0b1220"/>',
        line(36, 322, [('"max"', "#86efac"), (" => 20,", PUN)], 26), line(36, 368, [('"genre"', "#fcd34d"), (' => "Racing",', PUN)], 26), note(432, "The same names. The order does not matter."), text(320, 462, "The colon is only in the SQL.", size=20)])

    # 8. Only values
    write("php2-only-values.svg", "A placeholder stands for a text or a number, not for a table, a column or an SQL word", [
        head("What can a placeholder stand for?"), box(16, 66, 296, 300, GREEN, rx=12), text(164, 104, "Yes: values", size=24, bold=True, fill=GREEN[1]), *[text(164, 160 + k * 62, w, size=24, mono=True) for k, w in enumerate(('"Racing"', "20", '"2025-01-01"'))],
        box(328, 66, 296, 300, RED, rx=12), text(476, 104, "No: names and SQL", size=24, bold=True, fill=RED[1]), *[text(476, 160 + k * 62, w, size=24, mono=True) for k, w in enumerate(("games", "ORDER BY title", "DESC"))],
        box(60, 388, 520, 72, AMBER, rx=10), text(320, 420, "For a column name, use a list", size=21, bold=True), text(320, 446, "of allowed words.", size=21, bold=True)])

    # 9. LIKE patterns
    parts = [head("Where is the word in the title?")]
    for k, (col, code, words, found) in enumerate(((BLUE, "%Dash%", "anywhere", "Frost Dash, Bubble Dash"), (GREEN, "Garden%", "at the start", "Garden Club, Garden Run"), (PURPLE, "%Maze", "at the end", "Lava Maze, Ocean Maze"))):
        y = 66 + k * 112
        parts += [box(16, y, 608, 98, col, rx=12), *dark(32, y + 20, 190, 58, [(code, STR)], 26), text(244, y + 44, words, size=22, bold=True, anchor="start"), text(244, y + 76, found, size=21, anchor="start")]
    parts += [note(432, "% stands for any text, or for no text.")]
    write("php2-like-patterns.svg", "%Dash% finds the word anywhere, Garden% at the start and %Maze at the end", parts)

    # 10. The way of a search word
    write("php2-search-flow.svg", "The search word: trim it, check for an empty text, add the % signs, send it and show the rows", [
        head("The way of a search word"), *flow([(AMBER, "The visitor types", "  dash  "), (BLUE, "trim($q)", "dash"), (GREY, "Is it empty?", "Yes: only the form"), (PURPLE, "%$q%", "%dash%"), (GREEN, "prepare, execute", "6 games")], top=60, h=56, gap=26)])

    # 11. The project
    b, top = browser(20, 74, 270, 250, tab="Search", url="/index.php?q=dash")
    b2, _ = browser(370, 74, 250, 250, tab="Game", url="/game.php?id=3")
    write("php2-shop-search-plan.svg", "index.php has a search form and links to game.php, which links back", [
        head("Shop search: two pages"), *b, box(38, top + 14, 140, 34, WHITE, rx=4, sw=2), text(48, top + 38, "dash", size=20, anchor="start"), box(186, top + 14, 86, 34, BLUE, rx=6, sw=2), text(229, top + 38, "Search", size=18, bold=True),
        text(38, top + 82, "Games found: 6", size=20, bold=True, anchor="start"), text(38, top + 114, "Bubble Dash", size=20, anchor="start", fill=BLUE[1]), text(38, top + 144, "Frost Dash", size=20, anchor="start", fill=BLUE[1]),
        *b2, text(495, top + 44, "Frost Dash", size=26, bold=True), text(495, top + 80, "Price: $12.99", size=20), text(495, top + 110, "In stock: 38", size=20), text(495, top + 146, "New search", size=20, fill=BLUE[1]),
        arrow("M296 230H362"), arrow("M362 280H296"), text(329, 218, "id=3", size=19, bold=True),
        box(40, 352, 560, 104, AMBER, rx=10), text(320, 392, "Into the SQL: prepare and execute", size=22, bold=True), text(320, 428, "Onto the page: e()", size=22, bold=True)])


def section_4():
    def wishes(y, rows, col=GREEN, x=330):
        return table(x, y, [54, 90, 150], [["id", "name", "game"], *rows], size=19, lh=40, col=col)

    # 1. INSERT
    write("php2-insert-a-row.svg", "A form with Ana and Star Farm becomes a new row in the table", [
        head("A form becomes a new row"), box(16, 74, 230, 250, WHITE, rx=10), text(34, 112, "Name", size=20, bold=True, anchor="start"), box(34, 122, 194, 40, GREY, rx=4, sw=2), text(46, 149, "Ana", size=21, anchor="start"),
        text(34, 194, "Game", size=20, bold=True, anchor="start"), box(34, 204, 194, 40, GREY, rx=4, sw=2), text(46, 231, "Star Farm", size=21, anchor="start"), box(34, 266, 110, 42, BLUE, rx=6), text(89, 294, "Send", size=21, bold=True),
        arrow("M252 200H320"), text(477, 96, "wishes", size=22, bold=True, mono=True), *wishes(110, [["1", "Ana", "Star Farm"], ["", "", ""]]), text(477, 266, "The database made", size=20), text(477, 292, "the number 1 itself.", size=20),
        *dark(16, 352, 608, 50, [("INSERT INTO", PH), (" wishes (name, game)", PUN)], 23), *dark(16, 410, 608, 50, [("VALUES", PH), (" (:name, :game)", "#fcd34d")], 23)])

    # 2. GET or POST
    write("php2-get-or-post.svg", "GET is for looking at data, POST is for changing it", [
        head("Look or change?"), box(16, 66, 296, 320, GREEN, rx=12), text(164, 108, "GET: look", size=26, bold=True, fill=GREEN[1]), *[text(164, 160 + k * 46, w, size=22) for k, w in enumerate(("search", "open a page", "sort a list"))], text(164, 330, "You can repeat it.", size=21, bold=True), text(164, 360, "Nothing changes.", size=21),
        box(328, 66, 296, 320, AMBER, rx=12), text(476, 108, "POST: change", size=26, bold=True, fill=AMBER[1]), *[text(476, 160 + k * 46, w, size=22) for k, w in enumerate(("add a row", "change a row", "delete a row"))], text(476, 330, "It must not happen", size=21, bold=True), text(476, 360, "by accident.", size=21, bold=True),
        note(434, "Does the form change data? Use POST.", 23)])

    # 3. Check, then save
    write("php2-check-then-save.svg", "With errors, show the messages and save nothing. With no errors, save the row", [
        head("Check first, then save"), box(190, 66, 260, 64, BLUE, rx=10), text(320, 106, "The form was sent", size=22, bold=True), arrow("M320 134V166"), box(190, 172, 260, 64, GREY, rx=10), text(320, 212, "Are there errors?", size=22, bold=True),
        arrow("M250 240L160 300"), text(168, 262, "Yes", size=22, bold=True, fill=RED[1]), arrow("M390 240L480 300"), text(472, 262, "No", size=22, bold=True, fill=GREEN[1]),
        box(16, 306, 290, 140, RED, rx=12), text(161, 344, "Show the messages", size=21, bold=True), text(161, 376, "and the form again.", size=21), text(161, 416, "Save nothing.", size=22, bold=True), box(334, 306, 290, 140, GREEN, rx=12), text(479, 366, "Save the row.", size=22, bold=True), text(479, 402, "Say thank you.", size=21)])

    # 4. The Reload problem
    parts = [head("What does Reload do?")]
    for x, col, title, rows, words in ((16, RED, "Without a redirect", [["1", "Star Farm"], ["2", "Star Farm"], ["3", "Star Farm"]], ("Reload sends the form", "again: more rows.")), (328, GREEN, "With a redirect", [["1", "Star Farm"]], ("Reload only opens", "the list again."))):
        parts += [box(x, 66, 296, 330, col, rx=12), text(x + 148, 104, title, size=23, bold=True, fill=col[1]), text(x + 148, 142, "Send, Reload, Reload", size=20), *table(x + 38, 162, [50, 170], [["id", "game"], *rows], size=20, lh=36, col=col), text(x + 148, 346, words[0], size=20, bold=True), text(x + 148, 374, words[1], size=20, bold=True)]
    write("php2-reload-problem.svg", "Without a redirect, Reload saves the same wish again. With a redirect, it does not", parts + [note(440, "Save, then send the browser on.", 23)])

    # 5. The redirect
    write("php2-redirect-steps.svg", "The browser sends the form, PHP answers with a redirect, and the browser asks for the page", [
        head("Save, then send the browser on"), box(16, 70, 150, 330, BLUE, rx=12), text(91, 240, "Browser", size=24, bold=True), box(474, 70, 150, 330, GREEN, rx=12), text(549, 240, "PHP", size=26, bold=True),
        text(320, 112, "1  POST: here is a wish", size=21, bold=True), arrow("M172 126H466"), text(320, 206, "2  Saved. Now open", size=21, bold=True), text(320, 232, "index.php", size=21, bold=True, mono=True), arrow("M466 246H174"),
        text(320, 322, "3  GET: index.php, please", size=21, bold=True), arrow("M172 336H466"), text(320, 380, "4  The page with the list", size=21, bold=True), arrow("M466 392H174"), note(446, "Reload repeats only step 3.", 23)])

    # 6. UPDATE
    write("php2-update-one-row.svg", "UPDATE changes the stock of one game and leaves the other rows as they are", [
        head("UPDATE changes one row"), f'<rect x="16" y="62" width="608" height="134" rx="8" fill="#0b1220"/>', line(36, 98, [("UPDATE", PH), (" games", PUN)], 24), line(36, 138, [("SET", PH), (" stock = ", PUN), ("40", "#fcd34d")], 24), line(36, 178, [("WHERE", PH), (" game_id = ", PUN), ("3", "#86efac")], 24),
        text(150, 232, "Before", size=22, bold=True), *table(20, 246, [44, 150, 70], [["id", "title", "stock"], ["1", "Space Racer", "12"], ["2", "Drum Planet", "5"], ["3", "Frost Dash", "38"]], size=20, lh=38, col=GREY),
        text(486, 232, "After", size=22, bold=True), *table(356, 246, [44, 150, 70], [["id", "title", "stock"], ["1", "Space Racer", "12"], ["2", "Drum Planet", "5"], ["3", "Frost Dash", "40"]], size=20, lh=38, col=GREEN), arrow("M290 322H346"), box(356, 360, 264, 38, ("none", AMBER[1]), rx=4, sw=5), note(444, "WHERE chooses the row.", 23)])

    # 7. The hidden field
    write("php2-hidden-field.svg", "The visitor sees the stock box. The hidden field sends the ID as well", [
        head("The form also sends the ID"), box(16, 70, 290, 260, WHITE, rx=10), text(161, 112, "Frost Dash", size=26, bold=True), text(36, 152, "Stock", size=20, bold=True, anchor="start"), box(36, 162, 250, 42, GREY, rx=4, sw=2), text(48, 190, "40", size=21, anchor="start"), box(36, 218, 110, 42, BLUE, rx=6), text(91, 246, "Save", size=21, bold=True),
        f'<rect x="36" y="274" width="250" height="42" rx="4" fill="#fef3c7" stroke="{AMBER[1]}" stroke-width="3" stroke-dasharray="8 6"/>', text(161, 302, "hidden: id = 3", size=20, bold=True), arrow("M312 200H372"), box(382, 118, 242, 164, PURPLE, rx=12), text(503, 156, "PHP gets", size=22, bold=True, fill=PURPLE[1]), text(503, 200, "stock = 40", size=22, mono=True), text(503, 240, "id = 3", size=22, mono=True),
        box(40, 356, 560, 100, AMBER, rx=12), text(320, 396, "The visitor does not see the ID on the page.", size=21, bold=True), text(320, 430, "But it is in the HTML. It is not a secret.", size=21)])

    # 8. The Sure? page
    write("php2-sure-page.svg", "The link Delete opens a question. Only the button deletes the game", [
        head("Ask before you delete"), box(16, 80, 180, 160, WHITE, rx=10), text(106, 116, "The list", size=21, bold=True), text(106, 162, "Frost Dash", size=20), text(106, 200, "Delete", size=21, bold=True, fill=BLUE[1]), arrow("M202 160H248"), text(225, 146, "GET", size=18, bold=True),
        box(256, 70, 210, 180, AMBER, rx=10), text(361, 108, "Delete", size=22, bold=True), text(361, 136, "Frost Dash?", size=22, bold=True), box(276, 156, 170, 40, RED, rx=6), text(361, 183, "Yes, delete", size=20, bold=True), text(361, 230, "No", size=21, bold=True, fill=BLUE[1]), arrow("M472 176H518"), text(495, 162, "POST", size=18, bold=True), box(526, 130, 98, 92, RED, rx=10), text(575, 170, "The row", size=19, bold=True), text(575, 196, "is gone", size=19, bold=True),
        arrow("M361 256V300H106V248"), text(234, 326, "back, nothing changes", size=20), box(40, 356, 560, 100, GREEN, rx=12), text(320, 396, "A link only opens the question.", size=22, bold=True), text(320, 430, "The button changes the data.", size=22, bold=True)])

    # 9. What changed
    write("php2-what-changed.svg", "rowCount tells how many rows changed, lastInsertId tells the number of the new row", [
        head("Two questions after a query"), box(16, 66, 608, 176, BLUE, rx=12), text(320, 104, "How many rows did it change?", size=23, bold=True, fill=BLUE[1]), *dark(120, 118, 400, 50, [("$stmt", V), ("->", PUN), ("rowCount()", STR)], 24), text(320, 200, "1: it worked", size=21), text(320, 228, "0: no row matched", size=21),
        box(16, 262, 608, 176, GREEN, rx=12), text(320, 300, "Which number did the new row get?", size=23, bold=True, fill=GREEN[1]), *dark(120, 314, 400, 50, [("$db", V), ("->", PUN), ("lastInsertId()", STR)], 24), text(320, 398, "57: your order is number 57", size=21)])

    # 10. The project
    parts = [head("Stock manager: four pages"), box(200, 66, 240, 90, BLUE, rx=12), text(320, 104, "index.php", size=24, bold=True, mono=True), text(320, 136, "the list", size=21)]
    for k, (name, words, col) in enumerate((("add.php", "a new game", GREEN), ("edit.php", "price and stock", AMBER), ("delete.php", "ask, then delete", RED))):
        x = 16 + k * 208
        parts += [box(x, 236, 192, 100, col, rx=12), text(x + 96, 276, name, size=23, bold=True, mono=True), text(x + 96, 310, words, size=20)]
    parts += [arrow("M250 160L130 230"), arrow("M320 160V230"), arrow("M390 160L510 230"), text(352, 206, "?id=3", size=20, bold=True), box(40, 366, 560, 92, GREY, rx=12), text(320, 404, "Each page saves with POST", size=22, bold=True), text(320, 438, "and then goes back to index.php.", size=22, bold=True)]
    write("php2-stock-manager-plan.svg", "index.php links to add.php, edit.php and delete.php, and they all go back to it", parts)


def section_5():
    # 1. A cookie
    write("php2-cookie.svg", "PHP sends a cookie, the browser keeps it and sends it back", [
        head("A cookie goes out and comes back"), box(16, 70, 170, 300, BLUE, rx=12), text(101, 112, "Browser", size=24, bold=True), box(36, 180, 130, 80, AMBER, rx=10), text(101, 212, "cookie", size=20, bold=True), text(101, 242, "visits=1", size=20, mono=True), box(454, 70, 170, 300, GREEN, rx=12), text(539, 112, "PHP", size=26, bold=True),
        text(320, 118, "1  Page, please", size=21, bold=True), arrow("M192 132H446"), text(320, 206, "2  Keep visits=1", size=21, bold=True), arrow("M448 220H194"), text(320, 300, "3  Page, please", size=21, bold=True), text(320, 328, "I have visits=1", size=21, bold=True), arrow("M192 342H446"),
        note(420, "The browser keeps the cookie."), note(452, "So the visitor can change it.")])

    # 2. A session
    write("php2-session.svg", "The browser has only the session ID, the data is on the server", [
        head("The data stays on the server"), box(16, 74, 230, 240, BLUE, rx=12), text(131, 112, "Browser", size=24, bold=True), box(36, 150, 190, 90, AMBER, rx=10), text(131, 184, "cookie", size=20, bold=True), text(131, 218, "number 7f3a...", size=20, mono=True), text(131, 284, "only the number", size=20),
        arrow("M252 196H344"), box(352, 74, 272, 240, GREEN, rx=12), text(488, 112, "Server", size=24, bold=True), box(376, 130, 224, 160, WHITE, rx=8), text(488, 162, "box 7f3a...", size=20, bold=True, mono=True), text(488, 206, "n = 3", size=22, mono=True), text(488, 246, "me = ana", size=22, mono=True),
        box(40, 344, 560, 112, GREY, rx=12), text(320, 382, "Like a ticket for a coat:", size=22, bold=True), text(320, 414, "you have the number,", size=21), text(320, 442, "the coat stays behind the desk.", size=21)])

    # 3. The bag
    parts = [head("Out, change, back")]
    for k, (col, words, code) in enumerate(((BLUE, "Take it out", '$b = $_SESSION["bag"] ?? [];'), (AMBER, "Change it", "$b[] = $game;"), (GREEN, "Put it back", '$_SESSION["bag"] = $b;'))):
        y = 62 + k * 92
        parts += [box(16, y, 608, 78, col, rx=12), text(34, y + 48, words, size=22, bold=True, anchor="start"), *dark(190, y + 13, 420, 52, [(code, STR)], 21)]
    for k, games in enumerate((("Golf",), ("Golf", "Chess"), ("Golf", "Chess", "Maze"))):
        x = 16 + k * 208
        parts += [box(x, 346, 192, 116, PURPLE, rx=12), text(x + 96, 374, f"Visit {k + 1}", size=20, bold=True, fill=PURPLE[1]), *[text(x + 96, 400 + n * 24, g, size=20) for n, g in enumerate(games)]]
    write("php2-session-bag.svg", "Take the bag out of the session, change it and put it back", parts)

    # 4. A hash
    write("php2-password-hash.svg", "password_hash makes a hash from a password. There is no way back", [
        head("One way only"), box(120, 66, 400, 70, AMBER, rx=10), text(320, 110, "maple-river-42", size=26, bold=True, mono=True), arrow("M250 140V214"), text(236, 184, "password_hash()", size=21, bold=True, anchor="end"),
        arrow("M390 214V142", color="#94a3b8"), '<path d="M366 158L414 200M414 158L366 200" stroke="#b91c1c" stroke-width="8" stroke-linecap="round"/>', text(432, 186, "no way back", size=21, bold=True, anchor="start", fill=RED[1]),
        box(20, 222, 600, 70, GREEN, rx=10), text(320, 266, "$2y$08$XZ.M0uZYn6iuYOj...", size=25, bold=True, mono=True), box(60, 326, 520, 126, GREY, rx=12), text(320, 364, "Save the hash in the table.", size=23, bold=True), text(320, 400, "Nobody can read the password,", size=21), text(320, 430, "not even you.", size=21)])

    # 5. A stolen table
    write("php2-stolen-table.svg", "A thief can use plain passwords, but not hashes", [
        head("A thief steals the table"), box(16, 66, 296, 380, RED, rx=12), text(164, 104, "Plain passwords", size=23, bold=True, fill=RED[1]), *table(32, 124, [70, 194], [["name", "password"], ["ana", "maple-river-42"], ["ben", "sunny-desk-17"]], size=20, lh=44, col=RED), text(164, 306, "The thief logs in", size=22, bold=True), text(164, 336, "as Ana today.", size=22, bold=True), text(164, 384, "Also on other sites", size=20), text(164, 410, "with this password.", size=20),
        box(328, 66, 296, 380, GREEN, rx=12), text(476, 104, "Hashes", size=23, bold=True, fill=GREEN[1]), *table(344, 124, [70, 194], [["name", "hash"], ["ana", "$2y$08$XZ.M0..."], ["ben", "$2y$08$QnB.g..."]], size=20, lh=44, col=GREEN), text(476, 306, "The thief has only", size=22, bold=True), text(476, 336, "long texts.", size=22, bold=True), text(476, 384, "To guess a good password", size=20), text(476, 410, "takes a very long time.", size=20)])

    # 6. password_verify
    write("php2-password-verify.svg", "password_verify takes the typed password and the hash and answers true or false", [
        head("Does the password fit the hash?"), box(16, 70, 290, 96, AMBER, rx=12), text(161, 104, "The visitor types", size=20), text(161, 142, "maple-river-42", size=23, bold=True, mono=True), box(334, 70, 290, 96, GREEN, rx=12), text(479, 104, "The table has", size=20), text(479, 142, "$2y$08$XZ.M0...", size=23, bold=True, mono=True),
        arrow("M161 170L250 232"), arrow("M479 170L390 232"), *dark(130, 238, 380, 60, [("password_verify()", STR)], 27), arrow("M250 302L170 352"), arrow("M390 302L470 352"), box(50, 358, 230, 90, GREEN, rx=12), text(165, 394, "true", size=24, bold=True, mono=True), text(165, 426, "Come in!", size=21), box(360, 358, 230, 90, RED, rx=12), text(475, 394, "false", size=24, bold=True, mono=True), text(475, 426, "Try again.", size=21)])

    # 7. One message
    write("php2-one-message.svg", "Two different messages help an attacker. One message gives nothing away", [
        head("What does an attacker learn?"), box(16, 66, 608, 180, RED, rx=12), text(34, 102, "Two messages", size=22, bold=True, anchor="start", fill=RED[1]), box(34, 118, 270, 50, WHITE, rx=8), text(169, 151, "zoe: No such name.", size=20), box(324, 118, 284, 50, WHITE, rx=8), text(466, 151, "ben: Wrong password.", size=20), text(320, 216, "Now I know that ben works here!", size=22, bold=True),
        box(16, 266, 608, 180, GREEN, rx=12), text(34, 302, "One message", size=22, bold=True, anchor="start", fill=GREEN[1]), box(34, 318, 574, 50, WHITE, rx=8), text(320, 351, "zoe or ben: Wrong name or password.", size=21), text(320, 416, "I know nothing.", size=22, bold=True)])

    # 8. The login
    write("php2-login-flow.svg", "login.php checks the password, index.php is the staff room, logout.php ends the session", [
        head("The way in and the way out"), box(16, 70, 270, 130, AMBER, rx=12), text(151, 108, "login.php", size=24, bold=True, mono=True), text(151, 142, "Is the password right?", size=20), text(151, 172, "Write the name down.", size=20), arrow("M292 134H346"), box(354, 70, 270, 130, GREEN, rx=12), text(489, 108, "index.php", size=24, bold=True, mono=True), text(489, 142, "Is there a name", size=20), text(489, 172, "in the session?", size=20),
        arrow("M489 204V252"), box(354, 260, 270, 110, RED, rx=12), text(489, 300, "logout.php", size=24, bold=True, mono=True), text(489, 338, "Delete the session.", size=20), arrow("M348 316H151V206"), text(190, 346, "back to the login", size=20, bold=True),
        box(40, 396, 560, 62, PURPLE, rx=12), text(320, 434, '$_SESSION["me"] = "ana";', size=23, bold=True, mono=True)])

    # 9. The login check
    parts = [head("Every staff page has a guard")]
    for k, name in enumerate(("index.php", "edit.php", "delete.php")):
        y = 70 + k * 88
        parts += [box(330, y, 294, 72, GREEN, rx=10), text(477, y + 46, name, size=23, bold=True, mono=True), box(262, y, 60, 72, RED, rx=8), text(292, y + 48, "?", size=32, bold=True, fill=RED[1])]
    parts += [box(16, 120, 170, 132, BLUE, rx=12), text(101, 160, "A visitor", size=22, bold=True), text(101, 192, "types an", size=20), text(101, 220, "address", size=20), arrow("M192 160L254 112"), arrow("M192 188H254"), arrow("M192 216L254 270"),
              *dark(120, 350, 400, 50, [("staff_only();", STR)], 25), note(434, "No name in the session?"), note(462, "Go to login.php.")]
    write("php2-login-check.svg", "Each staff page checks if the visitor is logged in", parts)

    # 10. A forged form
    write("php2-forged-form.svg", "A button on another site sends a hidden form to the shop with Ana's cookie", [
        head("A trick from another site"), box(16, 70, 250, 190, RED, rx=12), text(141, 106, "Another site", size=22, bold=True, fill=RED[1]), text(141, 144, "You win!", size=24, bold=True), box(46, 162, 190, 44, WHITE, rx=8), text(141, 191, "Get my prize", size=21, bold=True), text(141, 240, "hidden: add = 5", size=20, mono=True),
        arrow("M272 166H372"), text(322, 124, "with Ana's", size=19, bold=True), text(322, 148, "cookie", size=19, bold=True), box(380, 70, 244, 190, GREEN, rx=12), text(502, 106, "Your shop", size=22, bold=True, fill=GREEN[1]), text(502, 150, "This is Ana.", size=21), text(502, 182, "She wants", size=21), text(502, 212, "5 more copies.", size=21),
        box(40, 292, 560, 160, AMBER, rx=12), text(320, 332, "Ana only wanted a prize.", size=23, bold=True), text(320, 372, "She did not see the hidden form,", size=21), text(320, 402, "and your page did not ask", size=21), text(320, 432, "where the form came from.", size=21)])

    # 11. The token
    write("php2-token.svg", "The shop's form has the same token as the session. The other form has none", [
        head("The token shows whose form it is"), box(16, 66, 380, 120, GREEN, rx=12), text(34, 102, "Your form", size=22, bold=True, anchor="start", fill=GREEN[1]), text(34, 146, "add = 5, token = 9c1e...", size=21, anchor="start", mono=True), arrow("M402 126H456"), box(464, 86, 160, 80, GREEN, rx=10), text(544, 120, "The same:", size=20, bold=True), text(544, 148, "save", size=21, bold=True),
        box(16, 206, 380, 120, RED, rx=12), text(34, 242, "The form of the other site", size=22, bold=True, anchor="start", fill=RED[1]), text(34, 286, "add = 5", size=21, anchor="start", mono=True), arrow("M402 266H456"), box(464, 226, 160, 80, RED, rx=10), text(544, 260, "No token:", size=20, bold=True), text(544, 288, "do nothing", size=21, bold=True),
        box(120, 350, 400, 100, PURPLE, rx=12), text(320, 388, "In the session", size=22, bold=True, fill=PURPLE[1]), text(320, 424, "token = 9c1e...", size=23, mono=True)])

    # 12. The project
    write("php2-staff-room-plan.svg", "login.php opens index.php, and logout.php ends the session", [
        head("Staff room: three pages"), box(16, 70, 180, 150, AMBER, rx=12), text(106, 110, "login.php", size=22, bold=True, mono=True), text(106, 148, "name", size=20), text(106, 178, "password", size=20), arrow("M202 144H222"),
        box(230, 70, 210, 210, GREEN, rx=12), text(335, 110, "index.php", size=22, bold=True, mono=True), text(335, 148, "only for the staff", size=20), text(335, 182, "notes", size=20), text(335, 216, "a form", size=20), text(335, 250, "with a token", size=20), arrow("M446 144H466"), box(474, 70, 150, 150, RED, rx=12), text(549, 110, "logout.php", size=21, bold=True, mono=True), text(549, 148, "ends the", size=20), text(549, 178, "session", size=20),
        arrow("M549 224V316H106V226"), text(320, 344, "back to the login", size=20, bold=True), box(40, 366, 560, 92, GREY, rx=12), text(320, 402, "Hash, session, check, token:", size=22, bold=True), text(320, 436, "you need all four.", size=22, bold=True)])


def section_6():
    # 1. The two roles
    parts = [head("Who can do what?")]
    for x, col, name, can in ((16, BLUE, "Guests", ("read the messages", "post a message")), (328, GREEN, "Staff", ("read the messages", "post a message", "log in and log out", "delete a message"))):
        parts += [box(x, 66, 296, 300, col, rx=12), text(x + 148, 108, name, size=27, bold=True, fill=col[1])]
        for k, w in enumerate(can):
            parts += [box(x + 20, 130 + k * 56, 256, 46, WHITE, rx=8), text(x + 148, 160 + k * 56, w, size=21, bold=k > 1)]
    write("php2-hotel-roles.svg", "Guests can read and post. The staff can also log in, delete and log out", parts + [box(40, 388, 560, 70, AMBER, rx=12), text(320, 431, "Only the staff need a login.", size=23, bold=True)])

    # 2. The files
    parts = [head("Eight small files"), text(34, 86, "Pages: a browser opens them", size=22, bold=True, anchor="start", fill=BLUE[1])]
    for k, (name, words) in enumerate((("index.php", "the board"), ("login.php", "log in"), ("logout.php", "log out"), ("delete.php", "delete a post"))):
        x = 16 + (k % 2) * 312; y = 98 + (k // 2) * 82
        parts += [box(x, y, 296, 70, BLUE, rx=10), text(x + 16, y + 44, name, size=22, bold=True, anchor="start", mono=True), text(x + 280, y + 43, words, size=20, anchor="end")]
    parts.append(text(34, 300, "Helpers: the pages load them", size=22, bold=True, anchor="start", fill=GREEN[1]))
    for k, (name, words) in enumerate((("db.php", "opens hotel.db"), ("tables.php", "the table"), ("staff.php", "the staff"), ("tools.php", "e(), go() ..."))):
        x = 16 + (k % 2) * 312; y = 312 + (k // 2) * 78
        parts += [box(x, y, 296, 66, GREEN, rx=10), text(x + 16, y + 42, name, size=22, bold=True, anchor="start", mono=True), text(x + 280, y + 41, words, size=20, anchor="end")]
    write("php2-hotel-files.svg", "Four pages that a browser opens and four helper files that the pages load", parts)

    # 3. The table
    write("php2-messages-table.svg", "The table messages: PHP sends name, topic and message, the database fills in id and posted", [
        head("Who fills in which column?"), text(320, 88, "messages", size=23, bold=True, mono=True), *table(12, 102, [40, 72, 84, 230, 190], [["id", "name", "topic", "message", "posted"], ["1", "Ana", "Pool", "The water is warm.", "2026-12-26 09:30:00"], ["2", "Kai", "Food", "Try the soup!", "2026-12-26 09:41:12"]], size=18, lh=46),
        box(100, 282, 310, 92, BLUE, rx=12), text(255, 318, "PHP sends these three:", size=21, bold=True), text(255, 350, "name, topic, message", size=21), arrow("M255 278V246"), box(424, 282, 200, 92, AMBER, rx=12), text(524, 318, "The database", size=21, bold=True), text(524, 350, "writes the time", size=21), arrow("M524 278V246"),
        note(424, "The database also makes the ID.", 22)])

    # 4. Post a message
    write("php2-post-a-message.svg", "Check the token and the values. Then save and redirect, or show the errors", [
        head("The way of a message"), *flow([(BLUE, "The guest presses Post", "name, topic, message"), (GREY, "Is the token right?", "No: save nothing"), (GREY, "Are there errors?", "Yes: show them"), (GREEN, "Save the message", "INSERT INTO"), (PURPLE, "Open the board again", 'go("index.php")')], top=60, h=56, gap=26)])

    # 5. Two views
    parts = [head("One page, two views")]
    for x, col, who, staff in ((16, BLUE, "A guest sees", False), (328, GREEN, "Ana sees", True)):
        parts += [text(x + 148, 88, who, size=23, bold=True, fill=col[1]), box(x, 102, 296, 280, col, rx=12), box(x + 16, 118, 264, 46, WHITE, rx=8)]
        parts += [text(x + 32, 148, "Hello, ana!", size=20, anchor="start"), text(x + 264, 148, "Log out", size=20, bold=True, anchor="end")] if staff else [text(x + 148, 148, "Staff login", size=20, bold=True, fill=BLUE[1])]
        for k, (a, b_) in enumerate((("Kai: Food", "Try the soup!"), ("Ana: Pool", "It is warm."))):
            y = 180 + k * 98
            parts += [box(x + 16, y, 264, 86, WHITE, rx=8), text(x + 32, y + 34, a, size=21, bold=True, anchor="start"), text(x + 32, y + 66, b_, size=20, anchor="start")] + ([text(x + 268, y + 34, "Delete", size=20, bold=True, anchor="end", fill=RED[1])] if staff else [])
    write("php2-two-views.svg", "A guest sees the messages and Staff login. Ana also sees Log out and a Delete link for each message", parts + [note(424, "PHP asks the session who is there."), text(320, 456, "Then it sends the right HTML.", size=21)])

    # 6. Three questions
    parts = [head("Three questions before you delete")]
    for k, (words, code, no) in enumerate((("Is somebody logged in?", "staff_only()", "Go to login.php"), ("Is the form ours?", "token_ok()", "Delete nothing"), ("Is there such a message?", "$row === false", "Message not found."))):
        y = 64 + k * 96
        parts += [box(16, y, 372, 82, AMBER, rx=12), text(34, y + 34, words, size=21, bold=True, anchor="start"), text(34, y + 66, code, size=20, anchor="start", mono=True), arrow(f"M394 {y + 41}H424"), box(432, y, 192, 82, RED, rx=12), text(528, y + 34, "No:", size=20, bold=True), text(528, y + 62, no, size=19)]
    write("php2-three-questions.svg", "Is somebody logged in, is the form ours, and does the message exist? Only then it is deleted", parts + [arrow("M202 340V372"), box(16, 380, 372, 74, GREEN, rx=12), text(202, 425, "Three times yes: delete", size=22, bold=True)])

    # 7. A real site
    parts = [head("From practice to a real site"), box(16, 66, 220, 370, BLUE, rx=12), text(126, 106, "Now", size=25, bold=True, fill=BLUE[1]), text(126, 170, "Only you", size=22, bold=True), text(126, 200, "can see it.", size=21), text(126, 270, "It is only", size=21), text(126, 300, "in your browser.", size=21), arrow("M242 250H284"), box(292, 66, 332, 370, GREEN, rx=12), text(458, 106, "A real site needs", size=24, bold=True, fill=GREEN[1])]
    for k, w in enumerate(("a web host with PHP", "https", "new passwords", "a backup every day", "somebody to read the posts")):
        parts += [box(308, 124 + k * 60, 300, 50, WHITE, rx=8), text(458, 156 + k * 60, w, size=20, bold=True)]
    write("php2-real-site.svg", "A real site needs a host with PHP, https, new passwords, backups and somebody who reads the posts", parts)


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
