"""Draws the SVG diagrams for PHP Basic into images/php-course/. Run: python3 scripts/make_php_diagrams.py
Same look and helpers as the other web courses (scripts/make_html_diagrams.py): 640 x 480, text 18px or larger. The lesson JSON has the longer
alt text. Add the diagrams of each new section as a new function, and call it at the bottom. New file names only (browser cache)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import (INK, LINE, GREY, BLUE, PURPLE, GREEN, AMBER, RED, WHITE, C_TAG, C_TEXT, C_COM, MONO,  # noqa: E402
                                svg, text, box, arrow, code_panel, browser, char_xs, escape)

OUT = Path(__file__).resolve().parent.parent / "images" / "php-course"
OUT.mkdir(parents=True, exist_ok=True)
PH, STR, PUN = "#f0abfc", "#86efac", "#e2e8f0"   # PHP tags and echo, text in quotes, signs


def write(name, title, parts):
    (OUT / name).write_text(svg(title, parts), encoding="utf-8")
    print("wrote", name)


def echo(s):
    return [("echo ", PH), (f'"{s}"', STR), (";", PUN)]


def line(x, y, pieces, size):
    """One line of code, with each letter at a fixed place, so pointers meet the right letter in every font."""
    spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
    return f'<text x="{char_xs(x, pieces, size)}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'


def at(x, size, k):
    return round(x + (k + 0.5) * 0.602 * size)


def section_1():
    # 1. Browser and server: request and response
    b, top = browser(20, 110, 240, 220, tab="Shop", url="/index.php")
    write("php-request-response.svg", "A browser asks a server for a page, and the server sends it", [
        text(320, 42, "The browser asks. The server answers.", size=26, bold=True),
        text(140, 94, "Browser", size=22, bold=True, fill=BLUE[1]), *b,
        text(140, top + 62, "Pixel Games", size=24, bold=True), text(140, top + 92, "Shop", size=24, bold=True),
        text(530, 94, "Server", size=22, bold=True, fill=GREEN[1]),
        *[part for k in range(3) for part in (box(440, 110 + k * 76, 180, 66, GREEN, rx=8), f'<circle cx="464" cy="{143 + k * 76}" r="7" fill="{GREEN[1]}"/>',
                                             f'<path d="M490 {143 + k * 76}H600" stroke="{GREEN[1]}" stroke-width="4"/>')],
        text(350, 152, "1  request", size=20, bold=True), arrow("M268 166H432"),
        text(350, 262, "3  response", size=20, bold=True), arrow("M432 276H268"),
        box(20, 356, 600, 104, GREY, rx=10),
        text(40, 388, "1  Please send me /index.php", size=20, anchor="start"),
        text(40, 417, "2  The server gets the page ready", size=20, anchor="start"),
        text(40, 446, "3  Here is the HTML of the page", size=20, anchor="start")])

    # 2. PHP runs on the server
    b, top = browser(400, 96, 224, 230, tab="Shop", url="/index.php")
    write("php-on-the-server.svg", "PHP code on the server becomes HTML, and the browser shows it", [
        text(320, 42, "PHP builds the page on the server", size=26, bold=True),
        box(16, 66, 330, 350, GREEN, rx=12), text(181, 98, "On the server", size=22, bold=True, fill=GREEN[1]),
        text(34, 134, "index.php", size=19, anchor="start", bold=True),
        *code_panel(32, 144, 298, 96, [[("<?php", PH)], echo("<h1>Welcome!</h1>")], size=18),
        arrow("M181 246V284"), text(196, 272, "PHP runs", size=19, bold=True, anchor="start"),
        text(34, 316, "HTML", size=19, anchor="start", bold=True),
        *code_panel(32, 326, 298, 60, [[("<h1>", C_TAG), ("Welcome!", C_TEXT), ("</h1>", C_TAG)]], size=20),
        *b, text(512, top + 80, "Welcome!", size=32, bold=True),
        text(512, 84, "In the browser", size=22, bold=True, fill=BLUE[1]),
        arrow("M350 356H512V334"), text(436, 384, "sent", size=19, bold=True),
        text(320, 452, "The browser never sees the PHP code.", size=22, bold=True, fill=PURPLE[1])])

    # 3. The parts of a first PHP file
    s, x = 34, 146
    write("php-first-line.svg", "The parts of a first PHP file: the PHP tag, echo, text and a semicolon", [
        text(320, 42, "Your first PHP", size=26, bold=True),
        '<rect x="120" y="150" width="400" height="128" rx="12" fill="#0b1220"/>',
        line(x, 200, [("<?php", PH)], s), line(x, 254, [("echo", PH), (' "Hello"', STR), (";", PUN)], s),
        box(40, 66, 260, 56, PURPLE, rx=10), text(170, 102, "PHP starts here", size=21, bold=True),
        arrow(f"M{at(x, s, 2)} 122V164", color=PURPLE[1], width=3),
        box(20, 312, 186, 84, BLUE, rx=10), text(113, 346, "echo", size=22, bold=True, mono=True), text(113, 376, "sends to the page", size=19),
        arrow(f"M{at(x, s, 1)} 312V268", color=BLUE[1], width=3),
        box(222, 312, 196, 84, GREEN, rx=10), text(320, 346, "Text", size=22, bold=True), text(320, 376, "in quote marks", size=19),
        arrow(f"M{at(x, s, 8)} 312V268", color=GREEN[1], width=3),
        box(434, 312, 186, 84, AMBER, rx=10), text(527, 346, "Semicolon", size=22, bold=True), text(527, 376, "ends the line", size=19),
        arrow(f"M480 312V292H{at(x, s, 12)}V268", color=AMBER[1], width=3),
        text(320, 446, "The page shows: Hello", size=24, bold=True)])

    # 4. Page and HTML sent
    write("php-page-and-sent.svg", "The same run in two views: Page shows how it looks, and HTML sent shows the HTML", [
        text(320, 42, "Two ways to look at one run", size=26, bold=True),
        *code_panel(140, 62, 360, 88, [[("<?php", PH)], echo("<h1>Hello</h1>")], size=21),
        arrow("M240 154L180 200"), arrow("M400 154L460 200"),
        box(20, 208, 290, 200, WHITE, rx=10), box(20, 208, 290, 46, BLUE, rx=10), text(165, 239, "Page", size=22, bold=True),
        text(165, 346, "Hello", size=48, bold=True),
        box(330, 208, 290, 200, WHITE, rx=10), box(330, 208, 290, 46, GREEN, rx=10), text(475, 239, "HTML sent", size=22, bold=True),
        *code_panel(344, 304, 262, 60, [[("<h1>", C_TAG), ("Hello", C_TEXT), ("</h1>", C_TAG)]], size=22),
        text(165, 446, "how it looks", size=21), text(475, 446, "what the browser gets", size=21)])

    # 5. PHP inside HTML
    rows = [(92, BLUE, "HTML", "sent as it is", [[("<h1>", C_TAG), ("Games", C_TEXT), ("</h1>", C_TAG)]], 58),
            (166, PURPLE, "PHP", "runs first", [[("<?php", PH)], echo("<p>Welcome!</p>"), [("?>", PH)]], 132),
            (314, BLUE, "HTML", "sent as it is", [[("<p>", C_TAG), ("Open every day.", C_TEXT), ("</p>", C_TAG)]], 58)]
    parts = [text(320, 42, "One file, two languages", size=26, bold=True), text(30, 82, "index.php", size=20, bold=True, anchor="start")]
    for y, col, name, note, code, h in rows:
        parts += [box(20, y, 600, h + 8, col, rx=10), *code_panel(28, y + 4, 370, h, code, size=21),
                  text(510, y + h / 2 + 2, name, size=22, bold=True, fill=col[1]), text(510, y + h / 2 + 26, note, size=18)]
    parts += [arrow("M320 386V408"), text(320, 442, "One page: a heading and two paragraphs", size=22, bold=True)]
    write("php-inside-html.svg", "A file with HTML, then PHP, then HTML again, which makes one page", parts)

    # 6. Static and dynamic pages
    def page(x, y, words, day):
        return [text(x + 98, y - 10, day, size=19, bold=True), box(x, y, 196, 88, WHITE, rx=8), f'<path d="M{x} {y + 20}H{x + 196}" stroke="{LINE}" stroke-width="2"/>',
                text(x + 98, y + 62, words, size=19)]
    write("php-static-dynamic.svg", "A static page is the same every day. A dynamic page is built again each time", [
        text(320, 42, "Static or dynamic?", size=26, bold=True),
        box(20, 62, 600, 186, GREY, rx=12), text(110, 142, "Static", size=24, bold=True), text(110, 172, "about.html", size=19, mono=True),
        *page(204, 114, "We sell games", "Monday"), *page(412, 114, "We sell games", "Friday"), text(406, 234, "the same every time", size=19),
        box(20, 266, 600, 186, GREEN, rx=12), text(110, 346, "Dynamic", size=24, bold=True, fill=GREEN[1]), text(110, 376, "index.php", size=19, mono=True),
        *page(204, 318, "Today is Monday", "Monday"), *page(412, 318, "Today is Friday", "Friday"), text(406, 438, "PHP builds it each time", size=19)])

    # 7. Statements and semicolons
    s, x = 28, 60
    parts = [text(320, 42, "End every statement with a semicolon", size=26, bold=True)]
    for k, words in enumerate(("Open", "Until 6 pm")):
        y = 84 + k * 124
        parts += [box(20, y, 600, 104, BLUE, rx=12), f'<rect x="40" y="{y + 40}" width="400" height="52" rx="8" fill="#0b1220"/>', text(40, y + 29, f"Statement {k + 1}", size=20, bold=True, anchor="start", fill=BLUE[1]),
                  line(x, y + 75, echo(words), s), f'<rect x="{at(x, s, 7 + len(words)) - 8}" y="{y + 48}" width="20" height="38" rx="6" fill="none" stroke="#fcd34d" stroke-width="3"/>',
                  text(534, y + 72, "one instruction", size=18)]
    parts += [box(20, 346, 600, 100, AMBER, rx=12), text(320, 386, "; works like a full stop", size=24, bold=True), text(320, 422, "It shows PHP where the statement ends.", size=20)]
    write("php-semicolons.svg", "Two statements, each with a semicolon at the end", parts)

    # 8. Comments: what is sent?
    rows = [([("// opening times", C_COM)], "PHP comment", False), ([("/* by Ana */", C_COM)], "PHP block comment", False),
            (echo("Open"), "statement", True), ([("<!-- by Ana -->", C_COM)], "HTML comment", True)]
    parts = [text(320, 42, "Which lines does the browser get?", size=26, bold=True), text(180, 84, "In your file", size=20, bold=True), text(512, 84, "Sent to visitors?", size=20, bold=True)]
    for k, (code, name, sent) in enumerate(rows):
        y, col = 98 + k * 90, GREEN if sent else RED
        parts += [*code_panel(20, y, 320, 50, [code], size=21, pad=12), text(24, y + 72, name, size=18, anchor="start"), arrow(f"M350 {y + 25}H404"),
                  box(414, y, 206, 50, col, rx=8), text(517, y + 33, "yes, sent" if sent else "no, PHP skips it", size=20, bold=True, fill=col[1])]
    parts += [text(320, 466, "Never put a secret in an HTML comment.", size=20, bold=True, fill=PURPLE[1])]
    write("php-comments.svg", "PHP comments are not sent to the browser, but HTML comments are", parts)

    # 9. The parts of an error message
    write("php-error-message.svg", "An error message says what kind of mistake it is, what went wrong, and on which line", [
        text(320, 42, "How to read an error message", size=26, bold=True),
        box(20, 62, 600, 136, WHITE, rx=10),
        text(40, 98, "Parse error:", size=22, bold=True, anchor="start", fill=RED[1]), text(180, 98, "the kind of mistake", size=19, anchor="start", fill=LINE),
        text(40, 136, 'syntax error, unexpected token "echo"', size=20, anchor="start"), text(420, 136, "what went wrong", size=19, anchor="start", fill=LINE),
        text(40, 176, "on line 3", size=22, bold=True, anchor="start", fill=BLUE[1]), text(180, 176, "where PHP noticed it", size=19, anchor="start", fill=LINE),
        *[text(38, 262 + k * 32, str(k + 1), size=20, mono=True, fill=LINE) for k in range(3)],
        '<rect x="56" y="230" width="360" height="110" rx="8" fill="#0b1220"/>',
        *[line(70, 262 + k * 32, c, 20) for k, c in enumerate(([("<?php", PH)], [("echo ", PH), ('"<h1>Games</h1>"', STR)], echo("<p>Open</p>")))],
        box(440, 226, 180, 58, RED, rx=8), text(530, 251, "Line 2: the ;", size=19, bold=True), text(530, 274, "is missing", size=19, bold=True),
        arrow(f"M438 262L{at(70, 20, 21)} 280", color=RED[1], width=3),
        box(440, 298, 180, 58, BLUE, rx=8), text(530, 323, "Line 3: PHP", size=19, bold=True), text(530, 346, "notices it", size=19, bold=True),
        arrow(f"M438 326H{at(70, 20, 18) + 10}", color=BLUE[1], width=3),
        box(20, 380, 600, 76, AMBER, rx=10), text(320, 412, "If the line in the message looks right,", size=21, bold=True), text(320, 440, "check the line above it.", size=21, bold=True)])

    # 10. Three kinds of error
    parts = [text(320, 42, "Three kinds of error", size=26, bold=True), text(38, 84, "The mistake is on line 2. Which lines run?", size=20, anchor="start")]
    rows = [(PURPLE, "Parse error", "PHP cannot read it", ("no", "mistake", "no")), (RED, "Fatal error", "PHP stops here", ("runs", "stops", "no")), (AMBER, "Warning", "PHP carries on", ("runs", "warning", "runs"))]
    for k in range(3):
        parts.append(text(286 + k * 130, 120, f"Line {k + 1}", size=20, bold=True))
    for r, (col, name, note, cells) in enumerate(rows):
        y = 134 + r * 104
        parts += [box(20, y, 600, 92, col, rx=12), text(36, y + 42, name, size=22, bold=True, anchor="start", fill=col[1]), text(36, y + 70, note, size=18, anchor="start")]
        for k, word in enumerate(cells):
            c = GREEN if word == "runs" else GREY if word == "no" else WHITE
            parts += [box(226 + k * 130, y + 20, 120, 52, c, rx=8), text(286 + k * 130, y + 53, {"no": "does not run"}.get(word, word), size=18 if word != "runs" else 20, bold=word != "no")]
    parts.append(text(320, 470, "Fix one mistake, then run again.", size=21, bold=True))
    write("php-error-kinds.svg", "A parse error stops every line, a fatal error stops PHP at one line, and after a warning PHP carries on", parts)


def var_box(x, y, w, h, name, value, size=26):
    """A variable as a box: the name on the label, the value inside."""
    lw = len(name) * 13 + 28
    return [box(x, y, w, h, AMBER, rx=10), box(x + (w - lw) / 2, y - 20, lw, 38, WHITE, rx=6), text(x + w / 2, y + 7, name, size=20, bold=True, mono=True),
            text(x + w / 2, y + h / 2 + 22, value, size=size, bold=True)]


V = "#fcd34d"   # variables in code


def section_2():
    # 1. A variable is a box with a label
    s, x = 30, 76
    code = [("$game", V), (" = ", PUN), ('"Lava Maze"', STR), (";", PUN)]
    write("php-variable-box.svg", "A variable is like a box: the name is on the label and the value is inside", [
        text(320, 42, "A variable holds a value", size=26, bold=True),
        *var_box(190, 92, 260, 120, "$game", "Lava Maze", 32),
        text(96, 116, "the name", size=20, bold=True), arrow("M146 110H254"), text(544, 178, "the value", size=20, bold=True), arrow("M494 172H430"),
        '<rect x="50" y="250" width="540" height="70" rx="10" fill="#0b1220"/>', line(x, 295, code, s),
        box(20, 372, 180, 78, AMBER, rx=10), text(110, 404, "Name", size=21, bold=True), text(110, 432, "starts with $", size=18), arrow(f"M{at(x, s, 2)} 372V312", color=AMBER[1], width=3),
        box(216, 372, 190, 78, BLUE, rx=10), text(311, 404, "Equals sign", size=21, bold=True), text(311, 432, "puts the value in", size=18), arrow(f"M260 372V346H{at(x, s, 6)}V312", color=BLUE[1], width=3),
        box(422, 372, 198, 78, GREEN, rx=10), text(521, 404, "Value", size=21, bold=True), text(521, 432, "text in quote marks", size=18), arrow(f"M480 372V346H{at(x, s, 13)}V312", color=GREEN[1], width=3)])

    # 2. A new value replaces the old one
    write("php-variable-change.svg", "A new value replaces the old one", [
        text(320, 42, "A new value replaces the old one", size=26, bold=True),
        *code_panel(40, 78, 230, 60, [[("$stock", V), (" = 5;", PUN)]], size=24), arrow("M280 108H350"), *var_box(370, 88, 220, 90, "$stock", "5", 34),
        *code_panel(40, 218, 230, 60, [[("$stock", V), (" = 4;", PUN)]], size=24), arrow("M280 248H350"), *var_box(370, 228, 220, 90, "$stock", "4", 34),
        text(155, 306, "The 5 is gone.", size=20, bold=True, fill=RED[1]),
        *code_panel(40, 350, 230, 60, [[("echo ", PH), ("$stock", V), (";", PUN)]], size=24), arrow("M280 380H350"),
        box(370, 346, 220, 68, GREEN, rx=10), text(480, 389, "sends 4", size=24, bold=True),
        text(320, 456, "A variable holds one value at a time.", size=21, bold=True)])

    # 3. Names that work and names that do not
    parts = [text(320, 42, "Which names work?", size=26, bold=True)]
    rows = [("$game", None), ("$game_2", None), ("$total_price", None), ("$2game", "starts with a number"), ("$game-name", "has a hyphen"), ("$game name", "has a space"), ("game", "has no dollar sign")]
    for k, (name, why) in enumerate(rows):
        y, col = 62 + k * 58, RED if why else GREEN
        parts += [box(20, y, 600, 50, col, rx=8), text(40, y + 33, name, size=22, bold=True, mono=True, anchor="start"), text(270, y + 33, "No: " + why if why else "Yes", size=21, bold=True, anchor="start", fill=col[1])]
    write("php-variable-names.svg", "Variable names that PHP accepts, and names that it does not", parts)

    # 4. Two styles for two words
    s, parts = 42, [text(320, 42, "Two words in one name", size=26, bold=True)]
    for y, name, k, style, note, col in ((66, "$game_title", 5, "snake_case", "small letters, _ between the words", BLUE), (246, "$gameTitle", 5, "camelCase", "a capital starts each new word", PURPLE)):
        x = 320 - len(name) * 0.602 * s / 2
        parts += [box(20, y, 600, 164, col, rx=12), text(320, y + 34, style, size=22, bold=True, fill=col[1]), f'<rect x="150" y="{y + 48}" width="340" height="68" rx="8" fill="#0b1220"/>',
                  line(x, y + 96, [(name, V)], s), f'<rect x="{at(x, s, k) - 15}" y="{y + 52}" width="30" height="61" rx="6" fill="none" stroke="#86efac" stroke-width="3"/>', text(320, y + 146, note, size=20)]
    parts.append(text(320, 450, "Pick one style and use it everywhere.", size=21, bold=True))
    write("php-name-styles.svg", "snake_case and camelCase: two ways to write a name with two words", parts)

    # 5. The dot joins text
    write("php-join-dot.svg", "Dots join two variables and a text into one piece", [
        text(320, 42, "The dot joins text", size=26, bold=True),
        *code_panel(60, 66, 520, 66, [[("$game", V), (" . ", PUN), ('" costs "', STR), (" . ", PUN), ("$price", V)]], size=27, pad=16),
        *var_box(20, 196, 180, 84, "$game", "Lava Maze", 24), text(217, 256, ".", size=48, bold=True),
        box(234, 196, 172, 84, GREEN, rx=10), text(320, 224, "text", size=18), text(320, 260, '" costs "', size=26, bold=True, mono=True), text(423, 256, ".", size=48, bold=True),
        *var_box(440, 196, 180, 84, "$price", "24.99", 24),
        arrow("M110 288L200 334"), arrow("M320 288V334"), arrow("M530 288L440 334"),
        box(90, 344, 460, 68, BLUE, rx=10), text(320, 388, "Lava Maze costs 24.99", size=30, bold=True),
        text(320, 452, "Three pieces need two dots.", size=21, bold=True)])

    # 6. The dot adds no space
    parts = [text(320, 42, "The dot adds no space", size=26, bold=True)]
    for y, words, out, note, col in ((66, '"costs"', "Lava Mazecosts", "No space in the quote marks", RED), (250, '" costs"', "Lava Maze costs", "A space in the quote marks", GREEN)):
        parts += [box(20, y, 600, 166, col, rx=12), text(320, y + 32, note, size=21, bold=True, fill=col[1]), *code_panel(120, y + 44, 400, 52, [[("echo ", PH), ("$game", V), (" . ", PUN), (words, STR), (";", PUN)]], size=23, pad=11),
                  text(320, y + 144, out, size=32, bold=True)]
    parts.append(text(320, 458, "Put the space inside the quote marks.", size=21, bold=True))
    write("php-join-space.svg", "Without a space in the quote marks, the two words stick together", parts)

    # 7. Double and single quotes
    parts = [text(320, 42, "Two kinds of quote marks", size=26, bold=True), *var_box(210, 78, 220, 74, "$game", "Lava Maze", 24)]
    for x, name, q, out, note, col in ((20, "Double quotes", '"', "Play Lava Maze", "shows the value", GREEN), (330, "Single quotes", "'", "Play $game", "shows the name", PURPLE)):
        code = [(q + "Play ", STR), ("$game", V), (q, STR)] if q == '"' else [("'Play $game'", STR)]
        parts += [box(x, 174, 290, 232, col, rx=12), text(x + 145, 208, name, size=22, bold=True, fill=col[1]), *code_panel(x + 25, 222, 240, 56, [code], size=24, pad=13),
                  arrow(f"M{x + 145} 286V314"), text(x + 145, 348, out, size=28, bold=True), text(x + 145, 386, note, size=20)]
    parts.append(text(320, 450, "PHP looks for variables only in double quotes.", size=21, bold=True))
    write("php-quotes.svg", "Double quotes show the value of a variable, and single quotes show its name", parts)

    # 8. Curly braces
    parts = [text(320, 42, "Where does the name end?", size=26, bold=True), *var_box(210, 78, 220, 74, "$item", "game", 24)]
    for y, code, a, b, col in ((172, [('"Two ', STR), ("$items", V), ('"', STR)], "PHP looks for $items.", "Warning: it has no value", RED), (292, [('"Two ', STR), ("{$item}", V), ('s"', STR)], "The braces show the name.", "Two games", GREEN)):
        parts += [box(20, y, 600, 104, col, rx=12), *code_panel(36, y + 22, 260, 60, [code], size=24, pad=14), text(312, y + 44, a, size=20, anchor="start"), text(312, y + 78, b, size=22, bold=True, anchor="start", fill=col[1])]
    parts.append(text(320, 442, "Use { } when a letter follows the name.", size=21, bold=True))
    write("php-curly-braces.svg", "Curly braces show PHP where the name of the variable ends", parts)

    # 9. The short echo
    write("php-short-echo.svg", "The short echo does the same job as a PHP tag, echo and a closing tag", [
        text(320, 42, "Two lines, one job", size=26, bold=True),
        text(320, 90, "long", size=21, bold=True), *code_panel(90, 104, 460, 66, [[("<?php echo ", PH), ("$game", V), ("; ", PUN), ("?>", PH)]], size=27, pad=16),
        text(320, 208, "short", size=21, bold=True), *code_panel(190, 222, 260, 66, [[("<?= ", PH), ("$game", V), (" ?>", PH)]], size=27, pad=16),
        arrow("M320 296V330"), box(170, 340, 300, 64, GREEN, rx=10), text(320, 382, "Lava Maze", size=30, bold=True),
        text(320, 446, "The short echo already means echo.", size=21, bold=True)])

    # 10. A template
    b, top = browser(416, 116, 210, 250, tab="Shop", url="/index.php")
    write("php-template.svg", "Values at the top, HTML with gaps below, and the finished page", [
        text(320, 42, "A template has gaps for values", size=26, bold=True),
        box(14, 62, 356, 168, PURPLE, rx=10), text(192, 90, "PHP: get the values ready", size=20, bold=True, fill=PURPLE[1]),
        *code_panel(24, 100, 336, 120, [[("$game", V), (" = ", PUN), ('"Lava Maze"', STR), (";", PUN)], [("$price", V), (" = 24.99;", PUN)]], size=21, pad=24),
        arrow("M192 234V262"),
        box(14, 268, 356, 168, BLUE, rx=10), text(192, 296, "HTML: with gaps", size=20, bold=True, fill=BLUE[1]),
        *code_panel(24, 306, 336, 120, [[("<h2>", C_TAG), ("<?= ", PH), ("$game", V), (" ?>", PH), ("</h2>", C_TAG)], [("<p>", C_TAG), ("<?= ", PH), ("$price", V), (" ?>", PH), ("</p>", C_TAG)]], size=21, pad=24),
        arrow("M374 300H408"), *b, text(521, top + 66, "Lava Maze", size=28, bold=True), text(521, top + 112, "24.99", size=24), text(521, 398, "the finished page", size=19, bold=True),
        text(320, 468, "New values, same HTML.", size=21, bold=True)])

    # 11. The parts of a function call
    s, x = 40, 158
    write("php-function-parts.svg", "A function has a name and an argument in brackets, and it gives an answer back", [
        text(320, 42, "The parts of a function", size=26, bold=True),
        '<rect x="120" y="156" width="400" height="84" rx="12" fill="#0b1220"/>', line(x, 212, [("strlen", PH), ("(", PUN), ('"Maze"', STR), (")", PUN)], s),
        box(60, 66, 220, 56, PURPLE, rx=10), text(170, 102, "Name", size=22, bold=True), arrow(f"M{at(x, s, 2)} 122V166", color=PURPLE[1], width=3),
        box(330, 66, 250, 56, GREEN, rx=10), text(455, 102, "Argument, in brackets", size=21, bold=True), arrow(f"M{at(x, s, 9)} 122V166", color=GREEN[1], width=3),
        arrow("M320 246V288"), text(340, 274, "gives back", size=20, bold=True, anchor="start"),
        box(260, 298, 120, 78, AMBER, rx=10), text(320, 352, "4", size=42, bold=True),
        text(320, 424, "strlen counts the characters.", size=22, bold=True), text(320, 456, "Maze has 4.", size=21)])

    # 12. Four text functions
    parts = [text(320, 42, "Four text functions", size=26, bold=True), text(120, 82, "Function", size=19, bold=True), text(336, 82, "Goes in", size=19, bold=True), text(538, 82, "Comes out", size=19, bold=True)]
    for k, (name, a, b, col) in enumerate((("strlen", '"Lava Maze"', "9", BLUE), ("strtoupper", '"sale"', '"SALE"', PURPLE), ("trim", '"  Maze  "', '"Maze"', GREEN), ("str_replace", '"Old Maze"', '"New Maze"', AMBER))):
        y = 96 + k * 82
        parts += [box(20, y, 200, 66, col, rx=10), text(120, y + 41, name, size=23, bold=True, mono=True), box(252, y, 168, 66, WHITE, rx=10), text(336, y + 41, a, size=22, mono=True),
                  arrow(f"M424 {y + 33}H448"), box(454, y, 168, 66, WHITE, rx=10), text(538, y + 41, b, size=22, bold=True, mono=True)]
    parts.append(text(320, 452, "The variable itself does not change.", size=21, bold=True))
    write("php-text-functions.svg", "What goes into strlen, strtoupper, trim and str_replace, and what comes out", parts)


def section_3():
    dark = lambda x, y, w, h, pieces, s: [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>',   # noqa: E731
                                          line(x + w / 2 - sum(len(t) for t, _ in pieces) * 0.602 * s / 2, y + h / 2 + s * 0.34, pieces, s)]

    # 1. The four operators
    parts = [text(320, 42, "Four signs for sums", size=26, bold=True)]
    for k, (sign, word, out, col) in enumerate((("+", "add", "15", BLUE), ("-", "take away", "5", PURPLE), ("*", "multiply", "50", GREEN), ("/", "divide", "2", AMBER))):
        y = 66 + k * 92
        parts += [box(20, y, 600, 80, col, rx=12), text(66, y + 54, sign, size=42, bold=True, mono=True), text(112, y + 48, word, size=23, bold=True, anchor="start"),
                  *dark(270, y + 14, 190, 52, [("10 ", PUN), (sign, PH), (" 5", PUN)], 27), arrow(f"M470 {y + 40}H506"), text(562, y + 50, out, size=32, bold=True)]
    parts.append(text(320, 462, "Use a star and a slash, not x and \u00f7.", size=21, bold=True))
    write("php-operators.svg", "The four operators: plus, minus, star and forward slash", parts)

    # 2. The order of a sum, with and without brackets
    parts = [text(320, 42, "Which part comes first?", size=26, bold=True)]
    for x, name, a, b, c, mid, out, first, col in ((20, "No brackets", "10 + ", "5 * 2", "", "10 + 10", "20", "PHP multiplies first", BLUE), (330, "Brackets", "", "(10 + 5)", " * 2", "15 * 2", "30", "PHP starts in the brackets", GREEN)):
        parts += [box(x, 66, 290, 338, col, rx=12), text(x + 145, 100, name, size=22, bold=True, fill=col[1]), *dark(x + 20, 114, 250, 58, [(a, PUN), (b, V), (c, PUN)], 26),
                  text(x + 145, 204, first, size=19), arrow(f"M{x + 145} 216V244"), *dark(x + 60, 252, 170, 52, [(mid, PUN)], 26), arrow(f"M{x + 145} 310V338"), text(x + 145, 384, out, size=42, bold=True)]
    parts.append(text(320, 450, "The yellow part is worked out first.", size=21, bold=True))
    write("php-order-of-sums.svg", "Brackets change which part of a sum PHP works out first", parts)

    # 3. / and intdiv and %
    parts = [text(320, 42, "Three ways to divide 17 by 5", size=26, bold=True)]
    for k, (code, out, note, col) in enumerate((([("17 / 5", PUN)], "3.4", "the exact answer", BLUE), ([("intdiv", PH), ("(17, 5)", PUN)], "3", "the full boxes", GREEN), ([("17 % 5", PUN)], "2", "what is left", AMBER))):
        y = 68 + k * 118
        parts += [box(20, y, 600, 102, col, rx=12), *dark(36, y + 22, 264, 58, code, 27), arrow(f"M308 {y + 51}H346"), text(394, y + 65, out, size=40, bold=True), text(446, y + 58, note, size=20, bold=True, anchor="start", fill=col[1])]
    parts.append(text(320, 456, "Choose the one that answers your question.", size=21, bold=True))
    write("php-divide-three-ways.svg", "Slash gives 3.4, intdiv gives 3 and modulo gives 2", parts)

    # 4. 17 games in boxes of 5
    parts = [text(320, 42, "17 games, 5 in each box", size=26, bold=True)]
    dot = lambda x, y, col: f'<rect x="{x - 13}" y="{y - 13}" width="26" height="26" rx="5" fill="{col}"/>'   # noqa: E731
    for k in range(3):
        x = 20 + k * 150
        parts += [box(x, 84, 136, 130, GREEN, rx=10), *[dot(x + 68 + dx, 149 + dy, GREEN[1]) for dx, dy in ((-36, -30), (36, -30), (0, 0), (-36, 30), (36, 30))], text(x + 68, 242, f"box {k + 1}", size=20, bold=True)]
    parts += [f'<rect x="478" y="84" width="142" height="130" rx="10" fill="none" stroke="{AMBER[1]}" stroke-width="3" stroke-dasharray="9 7"/>', dot(525, 149, AMBER[1]), dot(573, 149, AMBER[1]), text(549, 242, "left over", size=20, bold=True),
              box(20, 280, 436, 132, GREEN, rx=12), *dark(40, 298, 396, 56, [("intdiv", PH), ("(17, 5)", PUN)], 27), text(238, 394, "3 full boxes", size=25, bold=True),
              box(478, 280, 142, 132, AMBER, rx=12), *dark(488, 298, 122, 56, [("17 % 5", PUN)], 24), text(549, 394, "2 left", size=25, bold=True),
              text(320, 456, "3 boxes of 5 is 15, and 2 more is 17.", size=21, bold=True)]
    write("php-boxes-left.svg", "17 games fill three boxes of 5, and 2 games are left over", parts)

    # 5. A running total
    parts = [text(320, 42, "The total grows", size=26, bold=True)]
    for k, (code, val, note) in enumerate(((" = 0;", "0", "start at 0"), (" += 20;", "20", "0 + 20"), (" += 15;", "35", "20 + 15"))):
        y = 92 + k * 120
        parts += [*code_panel(24, y + 6, 262, 60, [[("$total", V), (code, PUN)]], size=24, pad=16), arrow(f"M294 {y + 36}H344"), *var_box(356, y, 150, 76, "$total", val, 32), text(518, y + 46, note, size=20, bold=True, anchor="start")]
    parts.append(text(320, 458, "+= adds to the value that is already there.", size=21, bold=True))
    write("php-running-total.svg", "A running total starts at 0 and grows to 20 and then to 35", parts)

    # 6. Short ways to change a number
    parts = [text(320, 42, "$n holds 5. What happens?", size=26, bold=True)]
    for k, (code, note, out, col) in enumerate((("$n += 2;", "adds 2", "7", BLUE), ("$n -= 2;", "takes 2 away", "3", PURPLE), ("$n++;", "adds 1", "6", GREEN), ("$n--;", "takes 1 away", "4", AMBER))):
        y = 66 + k * 92
        parts += [box(20, y, 600, 80, col, rx=12), *dark(36, y + 13, 190, 54, [("$n", V), (code[2:], PUN)], 27), text(250, y + 49, note, size=23, bold=True, anchor="start"), arrow(f"M446 {y + 40}H500"), text(556, y + 53, out, size=36, bold=True)]
    parts.append(text(320, 462, "Each line keeps the new value in $n.", size=21, bold=True))
    write("php-short-sums.svg", "What +=, -=, ++ and -- do to a variable that holds 5", parts)

    # 7. The parts of number_format
    s = 30
    x = 320 - 22 * 0.602 * s / 2
    write("php-number-format.svg", "number_format takes a number and a number of decimal places, and gives back neat text", [
        text(320, 42, "The parts of number_format", size=26, bold=True),
        box(70, 66, 250, 56, BLUE, rx=10), text(195, 102, "The number", size=22, bold=True), arrow(f"M300 122V146H{at(x, s, 15)}V163", color=BLUE[1], width=3),
        box(370, 66, 250, 56, GREEN, rx=10), text(495, 102, "Decimal places", size=22, bold=True), arrow(f"M{at(x, s, 20)} 122V163", color=GREEN[1], width=3),
        '<rect x="60" y="166" width="520" height="80" rx="12" fill="#0b1220"/>', line(x, 216, [("number_format", PH), ("(", PUN), ("1250", V), (", ", PUN), ("2", STR), (")", PUN)], s),
        arrow("M320 252V288"), text(340, 276, "gives back", size=20, bold=True, anchor="start"),
        box(180, 298, 280, 84, AMBER, rx=10), text(320, 356, "1,250.00", size=44, bold=True),
        text(320, 424, "A comma for thousands,", size=22, bold=True), text(320, 456, "and two digits after the point.", size=21)])

    # 8. Sums first, format last
    parts = [text(320, 42, "Sums first, format last", size=26, bold=True)]
    for k, (n, name, code, out, col) in enumerate((("1", "Do the sums", [("24.9 * 3", PUN)], "74.7", BLUE), ("2", "Format", [("number_format", PH)], "74.70", PURPLE), ("3", "Show", [('"$"', STR), (" . ", PUN), ("$show", V)], "$74.70", GREEN))):
        y = 68 + k * 122
        parts += [box(20, y, 600, 100, col, rx=12), f'<circle cx="54" cy="{y + 50}" r="20" fill="{col[1]}"/>', text(54, y + 58, n, size=23, bold=True, fill="#ffffff"), text(88, y + 58, name, size=22, bold=True, anchor="start"),
                  *dark(242, y + 22, 204, 56, code, 24), text(536, y + 62, out, size=32, bold=True)]
        if k:
            parts.append(arrow(f"M536 {y - 22}V{y + 20}"))
    parts.append(text(320, 456, "A formatted price is for people, not for sums.", size=21, bold=True))
    write("php-format-last.svg", "First do the sums, then format the price, then show it", parts)

    # 9. Rounding on a number line
    px = lambda v: 70 + (v - 4) * 500   # noqa: E731
    parts = [text(320, 42, "Which whole number is nearest?", size=26, bold=True), f'<path d="M50 230H590" stroke="{INK}" stroke-width="4"/>']
    for k in range(11):
        big = k in (0, 5, 10)
        parts.append(f'<path d="M{px(4 + k / 10):.0f} {216 if big else 222}V{244 if big else 238}" stroke="{INK}" stroke-width="{4 if big else 2}"/>')
    parts += [text(70, 278, "4", size=32, bold=True), text(570, 278, "5", size=32, bold=True), text(320, 272, "the middle", size=19)]
    for v, to, col, y in ((4.4, 4, BLUE, 150), (4.5, 5, PURPLE, 90), (4.8, 5, GREEN, 150)):
        c = px(v)
        parts += [f'<path d="M{c:.0f} {y + 34}V212" stroke="{col[1]}" stroke-width="3" stroke-dasharray="6 5"/>', f'<circle cx="{c:.0f}" cy="230" r="9" fill="{col[1]}"/>', box(c - 38, y - 6, 76, 40, col, rx=8), text(c, y + 22, str(v), size=23, bold=True)]
    for k, (a, b, col) in enumerate((("round(4.4)", "4", BLUE), ("round(4.5)", "5", PURPLE), ("round(4.8)", "5", GREEN))):
        parts += [box(20 + k * 204, 306, 192, 104, col, rx=10), text(116 + k * 204, 340, a, size=22, bold=True, mono=True), text(116 + k * 204, 394, b, size=40, bold=True)]
    parts.append(text(320, 454, "Halves round up.", size=21, bold=True))
    write("php-round-line.svg", "On a number line, 4.4 is nearer to 4, and 4.5 and 4.8 round to 5", parts)

    # 10. A random number from a range
    s = 34
    x = 320 - 16 * 0.602 * s / 2
    parts = [text(320, 42, "PHP picks a number", size=26, bold=True),
             box(60, 66, 230, 56, BLUE, rx=10), text(175, 102, "Smallest number", size=21, bold=True), arrow(f"M240 122V144H{at(x, s, 11)}V163", color=BLUE[1], width=3),
             box(380, 66, 230, 56, GREEN, rx=10), text(495, 102, "Largest number", size=21, bold=True), arrow(f"M{at(x, s, 14)} 122V163", color=GREEN[1], width=3),
             '<rect x="110" y="166" width="420" height="78" rx="12" fill="#0b1220"/>', line(x, 216, [("random_int", PH), ("(", PUN), ("1", V), (", ", PUN), ("6", STR), (")", PUN)], s)]
    for n in range(1, 7):
        x, hit = 26 + (n - 1) * 100, n == 4
        parts += [box(x, 296, 88, 88, AMBER if hit else WHITE, rx=12), text(x + 44, 354, str(n), size=38, bold=True)]
        if hit:
            parts += [arrow(f"M{x + 44} 250V288"), text(x + 60, 278, "this time", size=19, bold=True, anchor="start")]
    parts += [text(320, 424, "It can pick any of these, 1 and 6 too.", size=22, bold=True), text(320, 456, "Run the page again, and PHP picks again.", size=20)]
    write("php-random-range.svg", "random_int(1, 6) picks one whole number from 1 to 6", parts)


def section_4():
    dark = lambda x, y, w, h, pieces, s: [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>',   # noqa: E731
                                          line(x + w / 2 - sum(len(t) for t, _ in pieces) * 0.602 * s / 2, y + h / 2 + s * 0.34, pieces, s)]
    tf = lambda x, y, w, h, yes, s=22: [box(x, y, w, h, GREEN if yes else RED, rx=8), text(x + w / 2, y + h / 2 + s * 0.36, "true" if yes else "false", size=s, bold=True, fill=(GREEN if yes else RED)[1])]   # noqa: E731

    # 1. The signs that compare
    parts = [text(320, 40, "$age holds 12. Which are true?", size=26, bold=True)]
    for k, (sign, word, yes) in enumerate(((">", "more than", False), ("<", "less than", False), (">=", "12 or more", True), ("<=", "12 or less", True), ("===", "the same", True), ("!==", "different", False))):
        y = 60 + k * 68
        parts += [box(20, y, 600, 60, BLUE if k < 4 else PURPLE, rx=10), *dark(32, y + 8, 220, 44, [("$age ", V), (sign, PH), (" 12", PUN)], 24), text(276, y + 38, word, size=22, bold=True, anchor="start"), *tf(490, y + 10, 116, 40, yes)]
    write("php-comparison-signs.svg", "Six signs that compare two values, tested with an age of 12", parts)

    # 2. === checks the value and the type
    parts = [text(320, 42, "=== is strict", size=26, bold=True)]
    for k, (a, b, note, yes) in enumerate((("5", "5", "two numbers", True), ('"5"', "5", "text and a number", False), ('"Maze"', '"Maze"', "the same letters", True), ('"Maze"', '"maze"', "M is not m", False))):
        y = 66 + k * 92
        parts += [box(20, y, 600, 80, GREEN if yes else RED, rx=12), *dark(34, y + 14, 282, 52, [(a, STR if '"' in a else V), (" === ", PH), (b, STR if '"' in b else V)], 25), text(332, y + 48, note, size=20, anchor="start"),
                  text(570, y + 49, "true" if yes else "false", size=25, bold=True, fill=(GREEN if yes else RED)[1])]
    parts.append(text(320, 462, "The value and the type must be the same.", size=21, bold=True))
    write("php-same-and-type.svg", "Three equals signs compare the value and the type", parts)

    # 3. Two paths
    write("php-if-else-path.svg", "A question splits the path in two: true runs the if block, and false runs the else block", [
        text(320, 42, "One question, two paths", size=26, bold=True),
        f'<polygon points="320,66 490,138 320,210 150,138" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>', text(320, 147, "$stock > 0 ?", size=25, bold=True, mono=True),
        arrow("M150 138H120V240"), text(84, 196, "true", size=23, bold=True, fill=GREEN[1]), arrow("M490 138H520V240"), text(560, 196, "false", size=23, bold=True, fill=RED[1]),
        box(20, 250, 270, 104, GREEN, rx=12), text(155, 282, "if block", size=21, bold=True, fill=GREEN[1]), text(155, 330, "In stock", size=30, bold=True),
        box(350, 250, 270, 104, RED, rx=12), text(485, 282, "else block", size=21, bold=True, fill=RED[1]), text(485, 330, "Sold out", size=30, bold=True),
        arrow("M155 356V384H280V408", head=False), arrow("M485 356V384H360V408", head=False),
        box(170, 408, 300, 54, GREY, rx=10), text(320, 443, "The page carries on", size=22, bold=True)])

    # 4. The parts of if and else
    s, x, lh = 26, 40, 43
    rows = [[("if", PH), (" (", PUN), ("$stock", V), (" > 0", PUN), (")", PUN), (" {", PUN)], [("  echo ", PH), ('"In stock"', STR), (";", PUN)], [("} ", PUN), ("else", PH), (" {", PUN)], [("  echo ", PH), ('"Sold out"', STR), (";", PUN)], [("}", PUN)]]
    parts = [text(320, 42, "The parts of if and else", size=26, bold=True), box(170, 62, 260, 48, AMBER, rx=10), text(300, 94, "Condition: a question", size=21, bold=True), arrow(f"M{at(x, s, 8)} 112V142", color=AMBER[1], width=3),
             '<rect x="20" y="146" width="376" height="234" rx="12" fill="#0b1220"/>', *[line(x, 186 + k * lh, r, s) for k, r in enumerate(rows)]]
    for y, col, name, note in ((204, GREEN, "if block", "runs when true"), (290, RED, "else block", "runs when false")):
        parts += [box(420, y, 200, 74, col, rx=10), text(520, y + 31, name, size=22, bold=True, fill=col[1]), text(520, y + 58, note, size=19), arrow(f"M418 {y + 37}H400", color=col[1], width=3),
                  f'<rect x="{at(x, s, 2) - 14}" y="{y - 3}" width="318" height="36" rx="6" fill="none" stroke="{"#86efac" if col is GREEN else "#fca5a5"}" stroke-width="2.5"/>']
    parts += [text(320, 420, "Round brackets for the question,", size=22, bold=True), text(320, 452, "curly braces for the code.", size=22, bold=True)]
    write("php-if-else-parts.svg", "The condition is in round brackets, and each block is in curly braces", parts)

    # 5. The elseif ladder
    parts = [text(320, 42, "$t holds 60. PHP reads from the top", size=26, bold=True)]
    for k, (code, note, note2, col) in enumerate((([("if ", PH), ("($t >= 100)", PUN)], "false", "go on", RED), ([("elseif ", PH), ("($t >= 50)", PUN)], "true", "run it and stop", GREEN), ([("else", PH)], "not read", "PHP is done", GREY))):
        y = 72 + k * 122
        parts += [box(20, y, 600, 92, col, rx=12), *dark(36, y + 18, 330, 56, code, 25), text(500, y + 42, note, size=25, bold=True, fill=col[1]), text(500, y + 71, note2, size=20)]
        if not k:
            parts.append(arrow(f"M201 {y + 94}V{y + 118}"))
    parts += [f'<path d="M181 296L221 308M181 308L221 296" stroke="{RED[1]}" stroke-width="5" stroke-linecap="round"/>', text(320, 446, "The page shows: 10% off", size=24, bold=True)]
    write("php-elseif-ladder.svg", "PHP stops at the first question that is true", parts)

    # 6. Boundaries on a number line
    px = lambda v: 40 + v * 3.7   # noqa: E731
    parts = [text(320, 42, "Where does the answer change?", size=26, bold=True)]
    for a, b, words, col in ((0, 50, "No discount", GREY), (50, 100, "10% off", BLUE), (100, 151, "20% off", GREEN)):
        parts += [f'<rect x="{px(a):.0f}" y="92" width="{(b - a) * 3.7:.0f}" height="96" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>', text(px((a + b) / 2), 148, words, size=24, bold=True, fill=col[1])]
    parts += [arrow("M40 214H608"), text(40, 250, "0", size=22, bold=True)]
    for v in (50, 100):
        parts += [f'<path d="M{px(v):.0f} 78V228" stroke="{RED[1]}" stroke-width="5"/>', text(px(v), 256, str(v), size=28, bold=True, fill=RED[1])]
    parts += [text(320, 298, "50 and 100 are boundaries. Test three values:", size=21, bold=True)]
    for k, (v, words, col) in enumerate((("49", "No discount", GREY), ("50", "10% off", BLUE), ("51", "10% off", BLUE))):
        parts += [box(20 + k * 204, 318, 192, 96, col, rx=10), text(116 + k * 204, 356, v, size=30, bold=True), text(116 + k * 204, 394, words, size=22, bold=True, fill=col[1])]
    parts.append(text(320, 454, ">= counts the number itself.", size=21, bold=True))
    write("php-boundary-line.svg", "The discount changes at 50 and at 100, so test the numbers around them", parts)

    # 7. And, or
    parts = [text(320, 42, "And needs both. Or needs one.", size=26, bold=True)]
    for x, sign, name, col, f in ((20, "&&", "and", BLUE, lambda a, b: a and b), (330, "||", "or", PURPLE, lambda a, b: a or b)):
        parts += [box(x, 64, 290, 344, col, rx=12), text(x + 145, 104, f"{sign}  ({name})", size=28, bold=True, fill=col[1])]
        for k, (a, b) in enumerate(((True, True), (True, False), (False, True), (False, False))):
            y = 124 + k * 70
            parts += [text(x + 42, y + 36, "true" if a else "false", size=20, mono=True), text(x + 93, y + 36, sign, size=20, bold=True, mono=True), text(x + 144, y + 36, "true" if b else "false", size=20, mono=True), arrow(f"M{x + 180} {y + 29}H{x + 196}", width=3), *tf(x + 201, y + 6, 78, 46, f(a, b), 21)]
    parts.append(text(320, 450, "! turns true into false, and false into true.", size=21, bold=True))
    write("php-and-or-tables.svg", "And is true only when both sides are true. Or is true when one side is true", parts)

    # 8. A full comparison on each side
    parts = [text(320, 42, '$g holds "Quiz". Is it Maze or Race?', size=26, bold=True)]
    for y, col, name, right, notes, out in ((66, RED, "Wrong", [('"Race"', STR)], ("false", "text counts as true"), "always true"), (254, GREEN, "Right", [("$g", V), (" === ", PH), ('"Race"', STR)], ("false", "false"), "false")):
        parts += [box(20, y, 600, 174, col, rx=12), text(40, y + 34, name, size=23, bold=True, anchor="start", fill=col[1]),
                  *dark(36, y + 46, 256, 50, [("$g", V), (" === ", PH), ('"Maze"', STR)], 23), text(320, y + 80, "||", size=28, bold=True, mono=True), *dark(348, y + 46, 256, 50, right, 23),
                  text(164, y + 124, notes[0], size=20), text(476, y + 124, notes[1], size=20), text(320, y + 158, f"The whole condition: {out}", size=22, bold=True, fill=col[1])]
    parts.append(text(320, 462, "Write $g === again on the second side.", size=21, bold=True))
    write("php-full-comparison.svg", "Text on its own counts as true, so write a full comparison on each side of or", parts)

    # 9. The parts of match
    s, x, lh = 25, 40, 44
    rows = [[("$post", V), (" = ", PUN), ("match", PH), (" (", PUN), ("$area", V), (") {", PUN)], [('  "city"', STR), (" => ", PH), ("3,", PUN)], [('  "island"', STR), (" => ", PH), ("8,", PUN)], [("  default", PH), (" => ", PH), ("5,", PUN)], [("};", PUN)]]
    y0 = 180
    parts = [text(320, 42, "The parts of match", size=26, bold=True), box(210, 62, 360, 52, AMBER, rx=10), text(390, 96, '$area holds "island"', size=22, bold=True), arrow(f"M{at(x, s, 17)} 116V142", color=AMBER[1], width=3),
             '<rect x="20" y="146" width="392" height="232" rx="12" fill="#0b1220"/>', f'<rect x="{x + 20}" y="{y0 + 2 * lh - 27}" width="336" height="38" rx="6" fill="#14532d" stroke="#86efac" stroke-width="2.5"/>', *[line(x, y0 + k * lh, r, s) for k, r in enumerate(rows)]]
    for k, note, col in ((1, "does not fit", GREY), (2, "fits: gives 8", GREEN), (3, "for all others", GREY)):
        y = y0 + k * lh - 28
        parts += [box(446, y, 174, 38, col, rx=8), text(533, y + 26, note, size=20, bold=k == 2), arrow(f"M444 {y + 19}H418", color=col[1], width=3)]
    parts += [box(120, 400, 400, 56, GREEN, rx=10), text(320, 436, "$post gets 8", size=27, bold=True)]
    write("php-match-parts.svg", "match finds the line that fits the value and gives back its result", parts)

    # 10. if or match?
    parts = [text(320, 42, "Which one do you need?", size=26, bold=True)]
    for x, name, head, rows, col in ((20, "if", "a question", ("50 or more?", "from 12 to 17?", "VIP and big order?"), BLUE), (330, "match", "a list of exact values", ('"city"', '"island"', '"farm"'), GREEN)):
        parts += [box(x, 66, 290, 342, col, rx=12), text(x + 145, 112, name, size=36, bold=True, mono=True, fill=col[1]), text(x + 145, 146, head, size=22, bold=True)]
        for k, r in enumerate(rows):
            parts += [box(x + 20, 170 + k * 76, 250, 60, WHITE, rx=10), text(x + 145, 208 + k * 76, r, size=22)]
    parts.append(text(320, 454, "You can use both on one page.", size=21, bold=True))
    write("php-if-or-match.svg", "Use if for questions and match for a list of exact values", parts)


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
