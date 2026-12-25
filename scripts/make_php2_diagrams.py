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


if __name__ == "__main__":
    section_1()
