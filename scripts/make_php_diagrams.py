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


def section_5():
    F = lambda a, b, c: [("for ", PH), ("(", PUN), (a, V), ("; ", PUN), (b, V), ("; ", PUN), (c, V), (") {", PUN)]   # noqa: E731
    note = lambda y, words, s=21: text(320, y, words, size=s, bold=True)   # noqa: E731

    # 1. Five lines or one loop
    parts = [text(320, 42, "Write it once, repeat it 5 times", size=26, bold=True), box(16, 62, 608, 170, RED, rx=12), box(16, 250, 608, 136, GREEN, rx=12),
             text(36, 92, "Without a loop: 5 lines", size=21, bold=True, anchor="start", fill=RED[1]), text(36, 280, "With a loop: 3 lines", size=21, bold=True, anchor="start", fill=GREEN[1]),
             '<rect x="32" y="102" width="576" height="120" rx="8" fill="#0b1220"/>', '<rect x="32" y="290" width="576" height="88" rx="8" fill="#0b1220"/>']
    parts += [line(46, 122 + k * 23, [("echo ", PH), (f'"<p>Level {k + 1}</p>"', STR), (";", PUN)], 18) for k in range(5)]
    parts += [line(46, 314 + k * 26, r, 20) for k, r in enumerate((F("$i = 1", "$i <= 5", "$i++"), [("  echo ", PH), ('"<p>Level $i</p>"', STR), (";", PUN)], [("}", PUN)]))]
    parts += [note(420, "Both send Level 1 to Level 5."), note(452, "For 100 levels, change only the 5.")]
    write("php-why-loops.svg", "Five echo lines, or one loop that repeats one echo line five times", parts)

    # 2. The parts of for
    s, x = 31, 44
    parts = [text(320, 42, "The three parts of for", size=26, bold=True), '<rect x="20" y="76" width="600" height="80" rx="12" fill="#0b1220"/>', line(x, 126, F("$i = 1", "$i <= 5", "$i++"), s)]
    for k, (a, n, bx, col, name, l1, l2) in enumerate(((5, 6, 20, BLUE, "Start", "runs once,", "at the start"), (13, 7, 226, AMBER, "Condition", "asked before", "each repeat"), (22, 4, 432, GREEN, "Step", "runs after", "each repeat"))):
        cx = x + (a + n / 2) * 0.602 * s
        parts += [f'<path d="M{cx - n * 9:.0f} 140H{cx + n * 9:.0f}" stroke="{col[0]}" stroke-width="5"/>', box(bx, 232, 188, 142, col, rx=12), arrow(f"M{bx + 94} 230L{cx:.0f} 164", color=col[1]),
                  text(bx + 94, 268, name, size=25, bold=True, fill=col[1]), text(bx + 94, 312, l1, size=21), text(bx + 94, 342, l2, size=21)]
    parts += [note(420, "Put semicolons between the parts."), note(452, "No semicolon after the last round bracket.")]
    write("php-for-parts.svg", "A for loop has a start, a condition and a step, with semicolons between them", parts)

    # 3. The path of a for loop
    write("php-for-path.svg", "PHP asks the question before each repeat, runs the block, does the step and asks again", [
        text(320, 42, "Round and round", size=26, bold=True),
        box(40, 62, 280, 54, BLUE, rx=10), text(180, 97, "Start: $i = 1", size=23, bold=True), arrow("M180 118V140"),
        f'<polygon points="180,146 330,206 180,266 30,206" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>', text(180, 214, "$i <= 5 ?", size=25, bold=True, mono=True),
        arrow("M180 268V312"), text(134, 298, "true", size=22, bold=True, fill=GREEN[1]),
        box(40, 320, 280, 54, GREEN, rx=10), text(180, 355, "Run the block", size=23, bold=True), arrow("M180 376V400"),
        box(40, 408, 280, 54, PURPLE, rx=10), text(180, 443, "Step: $i++", size=23, bold=True),
        arrow("M322 435H386V240L300 224"), text(400, 340, "Ask again", size=22, bold=True, anchor="start"),
        arrow("M332 200H424"), text(376, 186, "false", size=22, bold=True, fill=RED[1]),
        box(432, 150, 188, 100, GREY, rx=10), text(526, 193, "The page", size=22, bold=True), text(526, 223, "carries on", size=22, bold=True)])

    # 4. Saving with while
    parts = [text(320, 42, "Save 15 a week until you have 60", size=26, bold=True)]
    for k in range(5):
        y, v = 66 + k * 62, k * 15
        parts += [text(24, y + 34, "Start" if not k else f"Week {k}", size=21, bold=True, anchor="start"), box(126, y, 300, 48, WHITE, rx=8),
                  *([f'<rect x="128" y="{y + 2}" width="{v / 60 * 296:.0f}" height="44" rx="6" fill="{GREEN[0]}"/>'] if v else []), text(276, y + 33, str(v), size=24, bold=True),
                  text(446, y + 33, f"{v} < 60 ?", size=20, anchor="start", mono=True), text(588, y + 33, "true" if v < 60 else "false", size=20, bold=True, fill=(GREEN if v < 60 else RED)[1])]
    parts += [box(100, 386, 440, 76, GREEN, rx=10), text(320, 417, "At 60 the condition is false.", size=22, bold=True), text(320, 446, "The loop stops after 4 weeks.", size=22, bold=True)]
    write("php-while-saving.svg", "The loop repeats while the savings are less than 60, and stops after 4 weeks", parts)

    # 5. for or while
    parts = [text(320, 42, "Which loop do you need?", size=26, bold=True)]
    for x, name, head, rs, col in ((20, "for", "You know how many", ("10 rows", "5 stars", "7 days"), BLUE), (330, "while", "You do not know yet", ("until you have 60", "until you roll a 6", "until stock is 0"), PURPLE)):
        parts += [box(x, 66, 290, 342, col, rx=12), text(x + 145, 112, name, size=36, bold=True, mono=True, fill=col[1]), text(x + 145, 146, head, size=22, bold=True)]
        for k, w in enumerate(rs):
            parts += [box(x + 20, 170 + k * 76, 250, 60, WHITE, rx=10), text(x + 145, 208 + k * 76, w, size=22)]
    parts.append(note(452, "Do you know the number before you start?"))
    write("php-for-or-while.svg", "Use for when you know the number of repeats, and while when you do not", parts)

    # 6. A trace table
    parts = [text(320, 42, "Be the computer: trace the loop", size=26, bold=True), box(20, 62, 600, 56, GREY, rx=10), text(320, 98, "Start at 1. Add 2 after each repeat.", size=22)]
    xs = (20, 170, 420, 620)
    for r_, (a, b, c) in enumerate((("$i", "$i <= 5 ?", "sends"), ("1", "true", "1"), ("3", "true", "3"), ("5", "true", "5"), ("7", "false", "stop"))):
        y = 134 + r_ * 56
        for k, w in enumerate((a, b, c)):
            col = BLUE if not r_ else RED if r_ == 4 else WHITE
            parts += [f'<rect x="{xs[k]}" y="{y}" width="{xs[k + 1] - xs[k]}" height="56" fill="{col[0]}" stroke="{LINE}" stroke-width="2.5"/>',
                      text((xs[k] + xs[k + 1]) / 2, y + 37, w, size=24, bold=not r_ or r_ == 4 or k == 1, mono=not r_ and k < 2, fill=INK if not r_ or k != 1 else (RED if r_ == 4 else GREEN)[1])]
    parts.append(note(454, "Write one row for each question. Stop at false."))
    write("php-trace-table.svg", "A trace table shows the value of the counter at each repeat", parts)

    # 7. Three causes
    parts = [text(320, 42, "Why does it never stop?", size=26, bold=True)]
    for k, (name, why, bad, good) in enumerate((("1  No update", "1, 1, 1, 1 ...", "nothing", "$i++;"), ("2  The wrong direction", "1, 0, -1, -2 ...", "$i--", "$i++"), ("3  A jump over the end", "7, 9, 11, 13 ...", "$i !== 10", "$i < 10"))):
        y = 62 + k * 128
        parts += [box(16, y, 608, 116, AMBER, rx=12), text(34, y + 34, name, size=23, bold=True, anchor="start"), text(606, y + 34, why, size=20, anchor="end", mono=True),
                  box(34, y + 50, 250, 52, RED, rx=8), text(159, y + 84, bad, size=23, bold=True, mono=k > 0, fill=RED[1]), arrow(f"M292 {y + 76}H346"), box(356, y + 50, 250, 52, GREEN, rx=8), text(481, y + 84, good, size=23, bold=True, mono=True, fill=GREEN[1])]
    parts.append(note(466, "Red never ends. Green stops."))
    write("php-endless-causes.svg", "Three causes of an endless loop: no update, the wrong direction and a jump over the end", parts)

    # 8. Inside or outside the loop
    parts = [text(320, 42, "What goes inside the loop?", size=26, bold=True)]
    for y, h, col, code, head, sub in ((66, 76, BLUE, [("<ul>", C_TAG)], "Before", "sent once"), (156, 170, GREEN, [("<li>", C_TAG), ("Level $i", C_TEXT), ("</li>", C_TAG)], "Inside", "sent 3 times"), (340, 76, BLUE, [("</ul>", C_TAG)], "After", "sent once")):
        parts += [box(16, y, 608, h, col, rx=12), f'<rect x="32" y="{y + 14}" width="322" height="48" rx="8" fill="#0b1220"/>', line(48, y + 46, code, 24 if len(code) == 1 else 25),
                  text(376, y + 34, head, size=22, bold=True, anchor="start", fill=col[1]), text(376, y + 61, sub, size=20, anchor="start")]
    parts += [part for k in range(3) for part in (box(32 + k * 194, 250, 184, 58, WHITE, rx=8), text(124 + k * 194, 286, f"\u2022 Level {k + 1}", size=23, bold=True))]
    parts.append(note(454, "Things you need once stay outside."))
    write("php-list-inside-outside.svg", "The ul tags are outside the loop, and the li line is inside it", parts)

    # 9. One repeat, one row
    parts = [text(320, 42, "One repeat makes one row", size=26, bold=True), '<rect x="16" y="98" width="306" height="190" rx="12" fill="#0b1220"/>', text(169, 86, "In the loop", size=22, bold=True)]
    parts += [line(30, 136 + k * 42, [("echo ", PH), (f'"{w}"', STR), (";", PUN)], 20) for k, w in enumerate(("<tr>", "<td>$i</td>", "<td>$cost</td>", "</tr>"))]
    parts += [text(500, 86, "On the page", size=22, bold=True), arrow("M328 193H378")]
    for r_, (a, b) in enumerate((("Games", "Cost"), ("1", "20"), ("2", "40"), ("3", "60"))):
        for k, w in enumerate((a, b)):
            parts += [f'<rect x="{388 + k * 116}" y="{98 + r_ * 48}" width="116" height="48" fill="{(BLUE if not r_ else GREEN if r_ == 1 else WHITE)[0]}" stroke="{LINE}" stroke-width="2.5"/>', text(446 + k * 116, 130 + r_ * 48, w, size=23, bold=not r_)]
    for k, (tag, words) in enumerate((("<tr>", "one row"), ("<td>", "one cell in a row"), ("<th>", "a heading cell"))):
        parts += [box(16, 308 + k * 52, 608, 44, GREY, rx=8), text(90, 338 + k * 52, tag, size=22, bold=True, mono=True, fill=PURPLE[1]), text(170, 338 + k * 52, words, size=22, anchor="start")]
    write("php-table-row.svg", "Each repeat sends an opening tr tag, the cells and a closing tr tag", parts)

    # 10. A running total
    parts = [text(320, 42, "Add up in a loop", size=26, bold=True), box(20, 62, 600, 56, BLUE, rx=10), text(40, 98, "Before the loop", size=22, bold=True, anchor="start", fill=BLUE[1]), text(600, 98, "$sum = 0", size=24, bold=True, mono=True, anchor="end"),
             box(20, 132, 600, 234, GREEN, rx=12), text(40, 164, "In the loop:  $sum += $i", size=22, bold=True, anchor="start", fill=GREEN[1])]
    for k, (i, a, b) in enumerate(((1, 0, 1), (2, 1, 3), (3, 3, 6), (4, 6, 10))):
        x = 36 + k * 144
        parts += [box(x, 180, 136, 172, WHITE, rx=8), text(x + 68, 214, f"$i is {i}", size=22, bold=True), text(x + 68, 256, f"{a} + {i}", size=24), arrow(f"M{x + 68} 268V292"), text(x + 68, 334, str(b), size=32, bold=True, fill=GREEN[1])]
    parts += [box(20, 380, 600, 56, BLUE, rx=10), text(40, 416, "After the loop", size=22, bold=True, anchor="start", fill=BLUE[1]), text(600, 416, "Total: 10", size=25, bold=True, anchor="end"), note(466, "Set the total to 0 only once.")]
    write("php-total-in-loop.svg", "The total starts at 0 before the loop and grows on each repeat", parts)


def section_6():
    dark = lambda x, y, w, h, pieces, s: [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>',   # noqa: E731
                                          line(x + w / 2 - sum(len(t) for t, _ in pieces) * 0.602 * s / 2, y + h / 2 + s * 0.34, pieces, s)]
    note = lambda y, words, s=21: text(320, y, words, size=s, bold=True)   # noqa: E731

    def cells(x, y, w, h, items, col=WHITE, size=26, last=None, index=True, gap=0):
        """The items of an array as boxes in a row, with the index under each box. last: another colour for the last box."""
        out = []
        for k, item in enumerate(items):
            cx = x + k * (w + gap)
            out += [box(cx, y, w, h, last if last and k == len(items) - 1 else col, rx=6), text(cx + w / 2, y + h / 2 + size * 0.36, item, size=size, bold=True)]
            if index:
                out.append(text(cx + w / 2, y + h + 30, str(k), size=24, bold=True, mono=True, fill=PURPLE[1]))
        return out

    # 1. An array as boxes
    write("php-array-boxes.svg", "An array is one variable with many boxes. The index numbers start at 0", [
        text(320, 42, "One variable, many values", size=26, bold=True),
        *dark(40, 64, 560, 54, [("$games", V), (" = [", PUN), ('"Maze"', STR), (", ", PUN), ('"Race"', STR), (", ", PUN), ('"Golf"', STR), ("];", PUN)], 24),
        text(40, 164, "$games", size=24, bold=True, mono=True, anchor="start"), *cells(40, 180, 180, 84, ["Maze", "Race", "Golf"], AMBER, 32, gap=10),
        text(320, 332, "The index: it starts at 0", size=22, bold=True, fill=PURPLE[1]),
        *dark(60, 354, 200, 54, [("$games", V), ("[0]", PUN)], 26), arrow("M268 381H326"), box(336, 354, 244, 54, GREEN, rx=8), text(458, 390, "Maze", size=26, bold=True),
        note(452, "3 items: the last index is 2")])

    # 2. foreach goes from item to item
    parts = [text(320, 42, "Once for each item", size=26, bold=True), *dark(70, 62, 500, 54, [("foreach ", PH), ("(", PUN), ("$games", V), (" as ", PH), ("$game", V), (") {", PUN)], 25)]
    for k, w in enumerate(("Maze", "Race", "Golf")):
        y = 134 + k * 84
        parts += [box(20, y, 600, 72, BLUE, rx=10), text(36, y + 44, f"Repeat {k + 1}", size=22, bold=True, anchor="start"), text(262, y + 45, "$game", size=23, bold=True, mono=True, anchor="end"), text(280, y + 44, "holds", size=21, anchor="start"),
                  box(346, y + 12, 110, 48, AMBER, rx=8), text(401, y + 45, w, size=25, bold=True), arrow(f"M464 {y + 36}H498"), text(558, y + 44, w, size=24, bold=True, fill=GREEN[1])]
    parts += [box(120, 392, 400, 66, GREY, rx=10), text(320, 433, "No more items: the loop stops", size=23, bold=True)]
    write("php-foreach-path.svg", "In each repeat, $game holds the next item of $games", parts)

    # 3. Add and count
    write("php-array-add.svg", "Empty square brackets add an item to the end, and count gives the number of items", [
        text(320, 42, "Add an item to the end", size=26, bold=True),
        text(40, 88, "Before", size=22, bold=True, anchor="start"), *cells(40, 100, 136, 66, ["Maze", "Race"], AMBER, 27, gap=8), text(600, 142, "count: 2", size=25, bold=True, anchor="end"),
        *dark(150, 214, 340, 54, [("$games", V), ("[] = ", PUN), ('"Golf"', STR), (";", PUN)], 26), arrow("M396 270V304"),
        text(40, 306, "After", size=22, bold=True, anchor="start"), *cells(40, 318, 136, 66, ["Maze", "Race", "Golf"], AMBER, 27, last=GREEN, gap=8), text(600, 360, "count: 3", size=25, bold=True, anchor="end"),
        note(454, "Last index = count - 1")])

    # 4. sort and rsort
    parts = [text(320, 42, "Put the items in order", size=26, bold=True)]
    for y, name, items, col, head in ((66, None, ("Race", "Golf", "Maze"), GREY, "At first"), (196, "sort", ("Golf", "Maze", "Race"), GREEN, "A to Z"), (326, "rsort", ("Race", "Maze", "Golf"), BLUE, "Z to A")):
        parts += [box(16, y, 608, 118, col, rx=12), text(34, y + 32, head, size=22, bold=True, anchor="start", fill=col[1]), *cells(262, y + 14, 110, 56, items, WHITE, 25, gap=6)]
        if name:
            parts += dark(32, y + 48, 210, 50, [(name, PH), ("(", PUN), ("$games", V), (");", PUN)], 20)
    parts.append(note(470, "Numbers: sort puts the smallest first."))
    write("php-array-sort.svg", "sort puts the items in order from A to Z, and rsort from Z to A", parts)

    # 5. Index numbers or named keys
    parts = [text(320, 42, "Numbers or names?", size=26, bold=True)]
    for x, head, ks, why, col in ((16, "A list", ("0", "1", "2"), "Which game is 1?", GREY), (326, "Named keys", ("Maze", "Race", "Golf"), "Easy to read", GREEN)):
        parts += [box(x, 62, 298, 340, col, rx=12), text(x + 149, 98, head, size=25, bold=True, fill=col[1]), text(x + 80, 134, "key", size=21), text(x + 226, 134, "value", size=21)]
        for k, (key, v) in enumerate(zip(ks, (20, 15, 10))):
            y = 146 + k * 66
            parts += [box(x + 14, y, 132, 54, PURPLE, rx=8), text(x + 80, y + 36, key, size=25, bold=True), arrow(f"M{x + 150} {y + 27}H{x + 176}"), box(x + 184, y, 98, 54, WHITE, rx=8), text(x + 233, y + 36, str(v), size=26, bold=True)]
        parts.append(text(x + 149, 382, why, size=22, bold=True))
    parts += [*dark(130, 416, 220, 50, [("$price", V), ("[", PUN), ('"Race"', STR), ("]", PUN)], 24), arrow("M358 441H406"), text(442, 450, "15", size=30, bold=True)]
    write("php-named-keys.svg", "A list has numbers as keys. An associative array has names as keys", parts)

    # 6. Key and value in foreach
    parts = [text(320, 42, "Key and value together", size=26, bold=True), *dark(40, 62, 560, 54, [("foreach ", PH), ("(", PUN), ("$cart", V), (" as ", PH), ("$k", V), (" => ", PUN), ("$v", V), (") {", PUN)], 26)]
    for k, (a, b) in enumerate((("Maze", 2), ("Race", 1))):
        y = 136 + k * 134
        parts += [box(20, y, 600, 120, BLUE, rx=12), text(38, y + 66, f"Repeat {k + 1}", size=23, bold=True, anchor="start"),
                  text(270, y + 34, "$k", size=25, bold=True, mono=True), box(180, y + 46, 180, 58, PURPLE, rx=8), text(270, y + 85, a, size=29, bold=True), arrow(f"M368 {y + 75}H410"),
                  text(500, y + 34, "$v", size=25, bold=True, mono=True), box(420, y + 46, 160, 58, WHITE, rx=8), text(500, y + 85, str(b), size=30, bold=True)]
    parts += [note(436, "k is for key, v is for value.", 23)]
    write("php-key-value.svg", "In each repeat, $k holds the key and $v holds the value", parts)

    # 7. A record
    parts = [text(320, 42, "One game, one record", size=26, bold=True), box(20, 74, 220, 310, BLUE, rx=14), box(38, 92, 184, 110, PURPLE, rx=8),
             f'<path d="M58 180V122H92V154H126V112H162V166H202" fill="none" stroke="{LINE}" stroke-width="6"/>', text(130, 248, "Lava Maze", size=28, bold=True), text(130, 296, "$20", size=30, bold=True), text(130, 346, "3 left", size=26), arrow("M248 229H290"),
             text(384, 96, "key", size=22, bold=True, fill=PURPLE[1]), text(544, 96, "value", size=22, bold=True)]
    for k, (a, b) in enumerate((("name", "Lava Maze"), ("price", "20"), ("stock", "3"))):
        y = 112 + k * 92
        parts += [box(300, y, 130, 72, PURPLE, rx=8), text(365, y + 45, a, size=25, bold=True, mono=True), box(438, y, 184, 72, WHITE, rx=8), text(530, y + 46, b, size=28, bold=True)]
    parts.append(note(440, "Named keys say what each value means."))
    write("php-record.svg", "A game card and a record with the keys name, price and stock", parts)

    # 8. Read a nested array from left to right
    s, x = 34, 152
    parts = [text(320, 42, "Read it from left to right", size=26, bold=True), '<rect x="130" y="62" width="380" height="62" rx="10" fill="#0b1220"/>', line(x, 104, [("$games", V), ("[0]", C_TAG), ("[", PUN), ('"name"', STR), ("]", PUN)], s)]
    for k, (col, name, words) in enumerate(((AMBER, "$games", "the whole list"), (BLUE, "[0]", "the first record"), (GREEN, '["name"]', "one value"))):
        y = 142 + k * 104
        parts += [box(16, y, 608, 92, col, rx=12), text(34, y + 38, name, size=24, bold=True, mono=True, anchor="start"), text(34, y + 70, words, size=21, anchor="start")]
    for k, (n, p) in enumerate((("Lava Maze", 20), ("Robo Race", 15))):
        parts += [box(238 + k * 192, 152, 184, 72, WHITE, rx=8), text(330 + k * 192, 183, n, size=22, bold=True), text(330 + k * 192, 211, str(p), size=21)]
    parts += [box(238, 256, 184, 72, WHITE, rx=8), text(330, 287, "Lava Maze", size=22, bold=True), text(330, 315, "20", size=21),
              box(238, 368, 184, 56, WHITE, rx=8), text(330, 404, "Lava Maze", size=25, bold=True), note(466, "First the record, then its key")]
    write("php-nested-array.svg", "$games is the list, [0] picks a record and [name] picks a value", parts)

    # 9. in_array
    parts = [text(320, 42, "Is it in the list?", size=26, bold=True), *cells(74, 66, 160, 66, ["Maze", "Race", "Golf"], AMBER, 28, index=False, gap=6)]
    for k, (w, why, yes) in enumerate((("Race", "the same word", True), ("race", "a small r", False), ("Rac", "only a part", False))):
        y, col = 154 + k * 90, GREEN if yes else RED
        parts += [box(16, y, 608, 78, col, rx=12), *dark(30, y + 14, 316, 50, [("in_array", PH), ("(", PUN), (f'"{w}"', STR), (", ", PUN), ("$games", V), (")", PUN)], 20), text(424, y + 47, why, size=20), text(556, y + 48, "true" if yes else "false", size=26, bold=True, fill=col[1])]
    parts.append(note(456, "It must be the whole item, letter by letter."))
    write("php-in-array.svg", "in_array is true for Race, and false for race and Rac", parts)

    # 10. The average
    parts = [text(320, 42, "Total and average", size=26, bold=True), *cells(74, 64, 160, 66, ["8", "9", "10"], AMBER, 32, index=False, gap=6), arrow("M200 136L164 178"), arrow("M440 136L476 178"),
             box(20, 186, 290, 112, BLUE, rx=12), text(165, 222, "array_sum", size=24, bold=True, mono=True), text(165, 272, "27", size=38, bold=True, fill=BLUE[1]),
             box(330, 186, 290, 112, PURPLE, rx=12), text(475, 222, "count", size=24, bold=True, mono=True), text(475, 272, "3", size=38, bold=True, fill=PURPLE[1]),
             arrow("M164 302L236 344"), arrow("M476 302L404 344"), box(120, 350, 400, 76, GREEN, rx=12), text(320, 400, "27 / 3 = 9", size=36, bold=True, fill=GREEN[1]), note(462, "Average = total / how many")]
    write("php-average.svg", "array_sum gives 27 and count gives 3, so the average is 9", parts)

    # 11. Which kind of array?
    parts = [text(320, 42, "Which array do you need?", size=26, bold=True)]
    for k, (col, head, sub, code) in enumerate(((BLUE, "Many things of one kind", "names of games", [("$games", V), ("[0]", PUN)]), (PURPLE, "Facts about one thing", "name, price, stock", [("$game", V), ("[", PUN), ('"name"', STR), ("]", PUN)]), (GREEN, "Many things with facts", "every game in the shop", [("$games", V), ("[0][", PUN), ('"name"', STR), ("]", PUN)]))):
        y = 62 + k * 128
        parts += [box(16, y, 608, 116, col, rx=12), text(34, y + 36, head, size=24, bold=True, anchor="start", fill=col[1]), text(606, y + 36, ("a list", "named keys", "a list of records")[k], size=22, bold=True, anchor="end"),
                  text(34, y + 82, sub, size=21, anchor="start"), *dark(330, y + 54, 276, 48, code, 23)]
    parts.append(note(466, "Lists have numbers. Records have names."))
    write("php-which-array.svg", "Use a list for many things, named keys for one thing, and a list of records for many things with facts", parts)


def section_7():
    dark = lambda x, y, w, h, pieces, s: [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>',   # noqa: E731
                                          line(x + w / 2 - sum(len(t) for t, _ in pieces) * 0.602 * s / 2, y + h / 2 + s * 0.34, pieces, s)]
    note = lambda y, words, s=21: text(320, y, words, size=s, bold=True)   # noqa: E731
    head = lambda words: text(320, 42, words, size=26, bold=True)   # noqa: E731
    call = lambda name, *args: [(name, C_TAG), ("(", PUN), *args, (")", PUN)]   # noqa: E731

    # 1. Make it once, call it many times
    s, x = 24, 44
    write("php-make-and-call.svg", "A function is written once. Each call runs its block", [
        head("Write it once, call it many times"),
        box(16, 62, 608, 170, PURPLE, rx=12), text(34, 94, "The function", size=22, bold=True, anchor="start", fill=PURPLE[1]),
        f'<rect x="32" y="106" width="430" height="112" rx="8" fill="#0b1220"/>',
        line(x, 138, [("function ", PH), ("welcome", C_TAG), ("() {", PUN)], s), line(x, 170, [("  echo ", PH), ('"Welcome!"', STR), (";", PUN)], s), line(x, 202, [("}", PUN)], s),
        text(544, 156, "nothing", size=21), text(544, 182, "happens yet", size=21),
        *[part for k in range(2) for part in (box(16, 250 + k * 90, 608, 78, GREEN, rx=12), text(34, 296 + k * 90, f"Call {k + 1}", size=22, bold=True, anchor="start"),
                                             *dark(124, 264 + k * 90, 190, 50, [("welcome", C_TAG), ("();", PUN)], 24), arrow(f"M324 {289 + k * 90}H392"), box(402, 264 + k * 90, 206, 50, WHITE, rx=8), text(505, 298 + k * 90, "Welcome!", size=25, bold=True))],
        note(460, "Each call runs the block one time.")])

    # 2. A parameter gets its value from the call
    write("php-parameter.svg", "The value in the call goes into the parameter $name", [
        head("The call fills the gap"),
        text(320, 88, "The call", size=22, bold=True), *dark(200, 100, 240, 56, call("hi", ('"Ana"', STR)) + [(";", PUN)], 28),
        arrow("M320 162V214"), text(338, 196, "Ana", size=22, bold=True, anchor="start"),
        box(70, 222, 500, 148, PURPLE, rx=12), *dark(90, 238, 300, 52, [("function ", PH), ("hi", C_TAG), ("(", PUN), ("$name", V), (")", PUN)], 25), text(100, 342, "The parameter:", size=22, anchor="start"),
        *var_box(410, 262, 140, 90, "$name", "Ana", 30),
        arrow("M320 376V404"), box(180, 410, 280, 56, WHITE, rx=8), text(320, 448, "Hi Ana!", size=28, bold=True)])

    # 3. The order of the values
    parts = [head("The order decides"), text(40, 106, "Call", size=22, bold=True, anchor="start"), *dark(130, 70, 380, 60, call("tag", ('"Maze"', STR), (", ", PUN), ("20", C_TEXT)), 30),
             text(40, 296, "Function", size=22, bold=True, anchor="start"), *dark(150, 260, 340, 60, call("tag", ("$n", V), (", ", PUN), ("$p", V)), 30)]
    fx, tx = 320 - 16 * 0.602 * 15, 320 - 11 * 0.602 * 15   # where the two lines of code start
    a1, a2, b1, b2 = at(fx, 30, 6.5), at(fx, 30, 12.5), at(tx, 30, 4.5), at(tx, 30, 8.5)
    parts += [arrow(f"M{a1} 134L{b1} 252", color=AMBER[1]), arrow(f"M{a2} 134L{b2} 252", color=GREEN[1]), box(110, 170, 118, 46, AMBER, rx=8), text(169, 201, "first", size=23, bold=True), box(424, 170, 118, 46, GREEN, rx=8), text(483, 201, "second", size=23, bold=True),
              box(150, 346, 340, 62, WHITE, rx=8), text(320, 387, "Maze: 20", size=30, bold=True), note(450, "First value to first parameter, second to second")]
    write("php-values-in-order.svg", "The first value goes to the first parameter, and the second value to the second parameter", parts)

    # 4. Local variables: two separate spaces
    write("php-local-variable.svg", "The page and the function have their own variables. A value gets in through the brackets", [
        head("Two separate spaces"),
        box(16, 66, 296, 250, BLUE, rx=12), text(164, 102, "Your page", size=24, bold=True, fill=BLUE[1]), *var_box(44, 160, 240, 100, "$shop", "Pixel Games", 28),
        box(328, 66, 296, 250, PURPLE, rx=12), text(476, 102, "The function", size=24, bold=True, fill=PURPLE[1]), box(366, 160, 220, 100, WHITE, rx=10), text(476, 202, "$shop?", size=27, bold=True, mono=True), text(476, 238, "not here", size=23, fill=RED[1], bold=True),
        text(320, 360, "The way in is through the brackets:", size=22, bold=True),
        *dark(60, 378, 220, 54, call("sign", ("$shop", V)) + [(";", PUN)], 25), arrow("M290 405H336"), *dark(346, 378, 250, 54, [("function ", PH), ("sign", C_TAG), ("(", PUN), ("$shop", V), (")", PUN)], 18), text(320, 466, "Now the function has its own copy.", size=20)])

    # 5. return gives the answer back
    write("php-return-value.svg", "20 goes into the function half, and 10 comes back", [
        head("A value goes in, an answer comes back"),
        box(20, 146, 120, 90, AMBER, rx=10), text(80, 204, "20", size=40, bold=True), arrow("M146 191H190"),
        box(200, 84, 240, 214, PURPLE, rx=14), text(320, 122, "half", size=28, bold=True, mono=True), *dark(212, 146, 216, 56, [("return ", PH), ("$p", V), (" / 2;", PUN)], 23), text(320, 244, "20 / 2 is 10", size=24, bold=True), text(320, 278, "$p holds 20", size=21),
        arrow("M446 191H490"), box(500, 146, 120, 90, GREEN, rx=10), text(560, 204, "10", size=40, bold=True),
        text(80, 266, "goes in", size=21), text(560, 266, "comes back", size=21),
        *dark(150, 330, 340, 60, [("$new", V), (" = ", PUN), ("half", C_TAG), ("(", PUN), ("20", C_TEXT), (");", PUN)], 28), note(436, "Now $new holds 10.", 25)])

    # 6. echo or return
    parts = [head("echo or return?")]
    for k, (col, word, lines_, out) in enumerate(((AMBER, "echo", ("shows the answer", "on the page"), "The code gets nothing."), (GREEN, "return", ("gives the answer", "back to the code"), "The page shows nothing yet."))):
        px = 16 + k * 312
        parts += [box(px, 62, 296, 316, col, rx=12), *dark(px + 24, 82, 248, 56, [(word + " ", PH), ("$p", V), (" / 2;", PUN)], 25), text(px + 148, 182, lines_[0], size=23, bold=True), text(px + 148, 212, lines_[1], size=23, bold=True)]
        if k == 0:
            parts += [box(px + 58, 236, 180, 84, WHITE, rx=8), f'<path d="M{px + 58} 256H{px + 238}" stroke="{LINE}" stroke-width="2"/>', text(px + 148, 302, "10", size=36, bold=True)]
        else:
            parts += var_box(px + 78, 250, 140, 70, "$new", "10", 32)
        parts.append(text(px + 148, 356, out, size=20))
    parts += [note(420, "With return, you can store the answer,", 22), note(450, "show it, or use it in a sum.", 22)]
    write("php-echo-or-return.svg", "echo shows the answer on the page, and return gives it back to the code", parts)

    # 7. Three types
    parts = [head("Which type do you need?")]
    for k, (col, t, what, ex, use) in enumerate(((BLUE, "string", "text", '"Lava Maze"', "a name"), (GREEN, "int", "whole numbers", "3", "how many"), (AMBER, "float", "decimal part", "24.50", "a price"))):
        y = 62 + k * 126
        parts += [box(16, y, 608, 112, col, rx=12), *dark(34, y + 28, 150, 56, [(t, PH)], 30), text(202, y + 50, what, size=24, bold=True, anchor="start"), text(202, y + 82, "for " + use, size=21, anchor="start"),
                  box(396, y + 24, 212, 64, WHITE, rx=8), text(502, y + 65, ex, size=26, bold=True)]
    parts.append(note(464, "The type comes first: int $qty"))
    write("php-types.svg", "string is for text, int is for whole numbers and float is for prices", parts)

    # 8. Default values
    parts = [head("No value? PHP uses the default"), *dark(80, 62, 480, 58, [("function ", PH), ("sale", C_TAG), ("(", PUN), ("$p", V), (", ", PUN), ("$off", V), (" = 10", C_TEXT), (")", PUN)], 26)]
    for k, (args, off, why, ans, col) in enumerate(((("20",), "10", "the default", "18", GREY), (("20", "50"), "50", "from the call", "10", GREEN))):
        y = 146 + k * 142
        code = [("sale", C_TAG), ("(", PUN), (", ".join(args), C_TEXT), (")", PUN)]
        parts += [box(16, y, 608, 126, col, rx=12), *dark(32, y + 34, 212, 56, code, 25), arrow(f"M252 {y + 62}H290"), *var_box(302, y + 34, 130, 58, "$off", off, 28), text(367, y + 117, why, size=20), arrow(f"M442 {y + 62}H480"),
                  box(490, y + 30, 116, 64, WHITE, rx=8), text(548, y + 74, ans, size=34, bold=True)]
    parts.append(note(464, "20 with 10% off is 18. With 50% off it is 10."))
    write("php-default-value.svg", "sale(20) uses the default value 10 for $off, and sale(20, 50) uses 50", parts)

    # 9. One header, many pages
    parts = [head("One header, every page"), box(180, 64, 280, 100, AMBER, rx=12), text(320, 98, "header.php", size=23, bold=True, mono=True), text(320, 138, "Pixel Games Shop", size=25, bold=True), arrow("M230 170L128 226"), arrow("M320 170V226"), arrow("M410 170L512 226"), text(340, 206, "include", size=21, bold=True, mono=True, anchor="start")]
    for k, (name, words) in enumerate((("index.php", "Welcome!"), ("games.php", "Our games"), ("about.php", "About us"))):
        px = 20 + k * 206
        parts += [box(px, 234, 188, 178, WHITE, rx=10), box(px + 10, 244, 168, 48, AMBER, rx=6), text(px + 94, 274, "Pixel Games Shop", size=18, bold=True), text(px + 94, 344, words, size=24), text(px + 94, 396, name, size=20, bold=True, mono=True)]
    parts.append(note(456, "Change one file, and all the pages change."))
    write("php-include.svg", "Three pages include the same header.php, so all of them show the shop name", parts)

    # 10. A missing file
    parts = [head("What if the file is missing?")]
    for k, (col, word, res, use) in enumerate(((AMBER, "include", "The page goes on", "for a header"), (RED, "require", "The page stops", "for functions"))):
        px = 16 + k * 312
        parts += [box(px, 62, 296, 350, col, rx=12), *dark(px + 58, 80, 180, 52, [(word, PH)], 28), box(px + 38, 150, 220, 160, WHITE, rx=8), f'<path d="M{px + 38} 172H{px + 258}" stroke="{LINE}" stroke-width="2"/>',
                  text(px + 148, 208, "Warning" if k == 0 else "Fatal error", size=24, bold=True, fill=RED[1]), text(px + 148, 262, "Our games" if k == 0 else "", size=26, bold=True),
                  text(px + 148, 346, res, size=24, bold=True), text(px + 148, 386, "Use it " + use, size=21)]
    parts.append(note(454, "Without its functions, a page cannot work."))
    write("php-include-or-require.svg", "With include the page goes on after a warning. With require the page stops", parts)

    # 11. The files of the project
    parts = [head("Three files, one page")]
    for y, col, name, rows_ in ((66, AMBER, "header.php", ["the heading"]), (204, PURPLE, "tools.php", ["money", "sale", "postage"])):
        h = 118 if len(rows_) == 1 else 200
        parts += [box(16, y, 252, h, col, rx=12), text(142, y + 36, name, size=24, bold=True, mono=True)]
        parts += [part for k, r in enumerate(rows_) for part in (box(38, y + 52 + k * 46, 208, 40, WHITE, rx=6), text(142, y + 80 + k * 46, r, size=22, bold=True, mono=len(rows_) > 1))]
    parts += [box(400, 66, 224, 338, GREEN, rx=12), text(512, 102, "index.php", size=24, bold=True, mono=True), box(416, 118, 192, 270, WHITE, rx=8), text(512, 154, "Price toolkit", size=22, bold=True),
              *[text(512, 196 + k * 42, w, size=21) for k, w in enumerate(("Price", "Club price", "Sale price", "Postage", "Total"))],
              arrow("M274 125H392"), text(332, 112, "include", size=21, bold=True, mono=True), arrow("M274 304H392"), text(332, 290, "require", size=21, bold=True, mono=True), note(450, "The functions are ready for the next page too.")]
    write("php-toolkit-files.svg", "index.php includes header.php and requires tools.php, which holds money, sale and postage", parts)


def section_8():
    dark = lambda x, y, w, h, pieces, s: [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>',   # noqa: E731
                                          line(x + w / 2 - sum(len(t) for t, _ in pieces) * 0.602 * s / 2, y + h / 2 + s * 0.34, pieces, s)]
    note = lambda y, words, s=21: text(320, y, words, size=s, bold=True)   # noqa: E731
    head = lambda words: text(320, 42, words, size=26, bold=True)   # noqa: E731
    key = lambda arr, k: [(arr, V), ("[", PUN), (f'"{k}"', STR), ("]", PUN)]   # noqa: E731
    pill = lambda x, y, w, words, s=20: [f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="20" fill="#ffffff" stroke="#94a3b8" stroke-width="3"/>', text(x + w / 2, y + 27, words, size=s, mono=True)]   # noqa: E731
    field = lambda x, y, w, words, bad=False: [box(x, y, w, 42, ("#ffffff", RED[1] if bad else "#94a3b8"), rx=4), text(x + 12, y + 29, words, size=22, anchor="start")]   # noqa: E731

    # 1. The journey of a value
    write("php-form-journey.svg", "A value goes from the box in the form to PHP, and an answer comes back", [
        head("From the box to PHP"),
        box(16, 66, 608, 108, BLUE, rx=12), text(34, 98, "1  The visitor types", size=22, bold=True, anchor="start", fill=BLUE[1]), text(34, 146, "game", size=22, anchor="start", mono=True), *field(110, 116, 250, "Maze"), box(380, 116, 130, 42, GREY, rx=8), text(445, 144, "Search", size=22, bold=True),
        arrow("M320 178V196"),
        box(16, 204, 608, 92, AMBER, rx=12), text(34, 236, "2  The browser sends", size=22, bold=True, anchor="start", fill=AMBER[1]), *pill(120, 244, 400, "search.php?game=Maze", 22),
        arrow("M320 300V318"),
        box(16, 326, 608, 134, GREEN, rx=12), text(34, 358, "3  PHP reads and answers", size=22, bold=True, anchor="start", fill=GREEN[1]), *dark(34, 378, 260, 56, key("$_GET", "game"), 26), arrow("M302 406H342"), box(352, 378, 254, 56, WHITE, rx=8), text(479, 414, "You want Maze", size=25, bold=True)])

    # 2. The parts of a form
    s, x = 25, 50
    write("php-form-parts.svg", "The parts of a form: action, name and the button", [
        head("Three parts of a form"),
        '<rect x="30" y="150" width="580" height="176" rx="12" fill="#0b1220"/>',
        line(x, 192, [("<form ", C_TAG), ('action="search.php"', STR), (">", C_TAG)], s), line(x, 230, [("  <input ", C_TAG), ('name="game"', STR), (">", C_TAG)], s), line(x, 268, [("  <button>", C_TAG), ("Search", C_TEXT), ("</button>", C_TAG)], s), line(x, 306, [("</form>", C_TAG)], s),
        box(20, 62, 340, 62, GREEN, rx=10), text(190, 101, "action: where the values go", size=22, bold=True), arrow(f"M{at(x, s, 9)} 124V164", color=GREEN[1], width=3),
        box(376, 62, 244, 62, AMBER, rx=10), text(498, 101, "name: the key for PHP", size=21, bold=True), arrow(f"M520 124V223H{at(x, s, 23)}", color=AMBER[1], width=3),
        box(70, 354, 330, 62, BLUE, rx=10), text(235, 393, "button: sends the form", size=22, bold=True), arrow(f"M{at(x, s, 12)} 354V280", color=BLUE[1], width=3),
        note(456, "The visitor does not see the name.")])

    # 3. The query string
    write("php-query-string.svg", "The query string search.php?game=Maze&qty=2 and the two values that PHP gets", [
        head("Values in the address"),
        '<rect x="30" y="72" width="580" height="62" rx="31" fill="#ffffff" stroke="#94a3b8" stroke-width="3"/>',
        line(66, 112, [("search.php", LINE), ("?", RED[1]), ("game=Maze", BLUE[1]), ("&", RED[1]), ("qty=2", GREEN[1])], 32),
        arrow("M162 176V142", color=LINE, width=3), text(162, 200, "the page", size=21, bold=True),
        arrow(f"M{at(66, 32, 15)} 142V252", color=BLUE[1]), arrow(f"M{at(66, 32, 23)} 142V252", color=GREEN[1]),
        box(110, 262, 420, 128, PURPLE, rx=12), *dark(128, 274, 220, 46, key("$_GET", "game"), 21), *dark(128, 332, 220, 46, key("$_GET", "qty"), 21),
        text(376, 306, "Maze", size=28, bold=True, anchor="start", fill=BLUE[1]), text(376, 364, "2", size=28, bold=True, anchor="start", fill=GREEN[1]),
        text(320, 424, "? starts the values, and & stands between them.", size=22, bold=True), text(320, 456, "Anyone can change them.", size=21)])

    # 4. Missing or empty
    parts = [head("Missing or empty?"), text(150, 88, "The address", size=21, bold=True), text(382, 88, "isset", size=21, bold=True, mono=True), text(536, 88, "The value", size=21, bold=True)]
    for k, (col, addr, yes, val, words) in enumerate(((GREY, "index.php", "false", "none", "Nothing was sent."), (AMBER, "?game=", "true", '""', "The box was empty."), (GREEN, "?game=Maze", "true", '"Maze"', "The visitor typed Maze."))):
        y = 102 + k * 112
        parts += [box(16, y, 608, 100, col, rx=12), *pill(34, y + 14, 240, addr, 21), text(382, y + 43, yes, size=25, bold=True), text(536, y + 43, val, size=25, bold=True, mono=k > 0), text(34, y + 84, words, size=21, anchor="start")]
    parts.append(note(462, 'With ?? "" the first two are the same: an empty text.', 20))
    write("php-missing-or-empty.svg", "A value can be missing, empty or filled in", parts)

    # 5. GET or POST
    parts = [head("GET or POST?")]
    for k, (col, word, arr, where, uses_) in enumerate(((BLUE, "GET", "$_GET", ("in the address", "?game=Maze"), ("a search", "a menu", "a page number")), (GREEN, "POST", "$_POST", ("inside the request", "game=Maze"), ("an order", "a message", "a log-in")))):
        px = 16 + k * 312
        parts += [box(px, 62, 296, 350, col, rx=12), text(px + 148, 102, word, size=32, bold=True, fill=col[1]), text(px + 148, 138, where[0], size=22, bold=True), *pill(px + 38, 150, 220, where[1], 21), *dark(px + 68, 206, 160, 48, [(arr, V)], 27),
                  text(px + 148, 292, "Good for", size=21, bold=True), *[text(px + 148, 324 + n * 30, w, size=22) for n, w in enumerate(uses_)]]
    parts.append(note(452, "GET looks something up. POST does something."))
    write("php-get-or-post.svg", "GET puts the values in the address. POST sends them inside the request", parts)

    # 6. The checks, one after the other
    parts = [head("Check it step by step"), box(16, 60, 290, 46, GREY, rx=8), text(161, 91, "trim the spaces", size=22, bold=True)]
    for k, (q, msg) in enumerate((("Is it empty?", "Type a number."), ("Not only digits?", "Type a number."), ("Less than 1?", "Order 1 or more."))):
        y = 132 + k * 84
        parts += [arrow(f"M161 {y - 24}V{y - 8}"), box(16, y, 290, 54, BLUE, rx=8), text(161, y + 35, q, size=23, bold=True), arrow(f"M310 {y + 27}H372", color=RED[1]), text(338, y + 16, "yes", size=19, bold=True), box(380, y, 244, 54, RED, rx=8), text(502, y + 35, msg, size=22, bold=True)]
    parts += [arrow("M161 358V376"), text(184, 374, "no", size=19, bold=True, anchor="start"), box(16, 384, 290, 54, GREEN, rx=8), text(161, 419, "Use the value", size=24, bold=True), text(470, 419, "ctype_digit finds the", size=20), text(470, 444, "first two mistakes.", size=20)]
    write("php-check-ladder.svg", "A value goes through three checks before the page uses it", parts)

    # 7. Which check
    parts = [head("Which check do you need?")]
    for k, (col, what, ex, code) in enumerate(((GREY, "any text", "Ana", [('trim($n) === ""', C_TEXT)]), (AMBER, "a number", "2.5", [("is_numeric", C_TAG), ("($p)", PUN)]), (GREEN, "a whole number", "3", [("ctype_digit", C_TAG), ("($q)", PUN)]), (BLUE, "an email", "ana@example.com", [("filter_var", C_TAG), ("(...)", PUN)]))):
        y = 62 + k * 96
        parts += [box(16, y, 608, 84, col, rx=12), text(34, y + 36, what, size=23, bold=True, anchor="start"), text(34, y + 66, "such as " + ex, size=20, anchor="start"), *dark(330, y + 16, 278, 52, code, 24)]
    parts.append(note(464, "The first one asks: is it empty?"))
    write("php-which-check.svg", "Four kinds of values, and the check for each one", parts)

    # 8. HTML in the input
    parts = [head("What if a visitor types HTML?"), text(34, 88, "The visitor types:", size=21, bold=True, anchor="start"), *field(240, 62, 330, "<h1>Ha ha</h1>")]
    for k, (col, word, code) in enumerate(((RED, "Not safe", [("echo ", PH), ("$name", V), (";", PUN)]), (GREEN, "Safe", [("echo ", PH), ("e", C_TAG), ("(", PUN), ("$name", V), (");", PUN)]))):
        px = 16 + k * 312
        parts += [box(px, 124, 296, 280, col, rx=12), text(px + 148, 162, word, size=26, bold=True, fill=col[1]), *dark(px + 24, 178, 248, 52, code, 25), arrow(f"M{px + 148} 236V256"), box(px + 18, 264, 260, 120, WHITE, rx=8),
                  text(px + 148, 344 if k == 0 else 332, "Ha ha" if k == 0 else "<h1>Ha ha</h1>", size=54 if k == 0 else 24, bold=k == 0)]
    parts += [note(440, "e() is a short name for htmlspecialchars.")]
    write("php-html-danger.svg", "Without htmlspecialchars the tags work. With it, they are only text", parts)

    # 9. Entities
    parts = [head("Each sign gets a code"), text(140, 88, "The sign", size=22, bold=True), text(470, 88, "The entity", size=22, bold=True)]
    for k, (sign, ent, why) in enumerate((("<", "&lt;", "less than"), (">", "&gt;", "greater than"), ("&", "&amp;", "ampersand"), ('"', "&quot;", "quote mark"))):
        y = 102 + k * 82
        parts += [box(16, y, 608, 72, (AMBER, GREEN, BLUE, PURPLE)[k], rx=12), text(80, y + 48, sign, size=36, bold=True, mono=True), text(118, y + 45, why, size=21, anchor="start"), arrow(f"M284 {y + 36}H346"), *dark(368, y + 10, 204, 52, [(ent, STR)], 30)]
    parts.append(note(462, "The browser shows the sign, and starts no tag."))
    write("php-entities.svg", "The entities for four signs", parts)

    # 10. A sticky form
    parts = [head("After a mistake"), text(320, 80, "The visitor sent: Ana, and ana@", size=21)]
    for k, (col, word, a, b, end) in enumerate(((RED, "Forgets", "", "", "Type it all again"), (GREEN, "Sticky", "Ana", "ana@", "Repair one box"))):
        px = 16 + k * 312
        parts += [box(px, 98, 296, 300, col, rx=12), text(px + 148, 134, word, size=26, bold=True, fill=col[1]), box(px + 18, 150, 260, 190, WHITE, rx=8), text(px + 34, 180, "Check email.", size=20, bold=True, anchor="start", fill=RED[1]),
                  text(px + 34, 224, "Name", size=20, anchor="start"), *field(px + 104, 196, 158, a), text(px + 34, 280, "Email", size=20, anchor="start"), *field(px + 104, 252, 158, b, bad=True), text(px + 148, 378, end, size=22, bold=True)]
    parts += dark(120, 412, 400, 50, [("value=", C_TAG), ('"', STR), ("<?=", PH), (" e($name) ", V), ("?>", PH), ('"', STR)], 24)
    write("php-sticky-form.svg", "A form that forgets, and a sticky form that keeps the text", parts)

    # 11. The form or a thank-you
    write("php-form-or-thanks.svg", "With errors the page shows the form again. Without errors it says thank you", [
        head("The form or a thank-you?"), box(190, 62, 260, 54, GREY, rx=8), text(320, 97, "The form was sent", size=23, bold=True), arrow("M320 120V140"),
        f'<path d="M320 148L460 200L320 252L180 200Z" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>', text(320, 208, "Any errors?", size=23, bold=True),
        arrow("M176 200H150V280"), text(120, 246, "yes", size=22, bold=True), arrow("M464 200H490V280"), text(520, 246, "no", size=22, bold=True),
        box(16, 290, 292, 130, RED, rx=12), text(162, 326, "The errors", size=24, bold=True), text(162, 360, "and the form,", size=24, bold=True), text(162, 396, "with the text still in it", size=21),
        box(332, 290, 292, 130, GREEN, rx=12), text(478, 340, "Thank you!", size=30, bold=True), text(478, 384, "and no form", size=21),
        note(458, "First visit: only the empty form.")])

    # 12. The plan of the project
    parts = [head("The plan of the contact form")]
    for k, (col, word, items) in enumerate(((BLUE, "1  Get", "name, email and message"), (AMBER, "2  Check", "collect the errors"))):
        y = 62 + k * 98
        parts += [box(16, y, 608, 76, col, rx=12), text(34, y + 48, word, size=26, bold=True, anchor="start", fill=col[1]), text(200, y + 48, items, size=24, anchor="start"), arrow(f"M320 {y + 78}V{y + 92}" if k == 0 else "M250 238L180 262")]
    parts += [arrow("M390 238L460 262"), box(16, 270, 292, 172, RED, rx=12), text(162, 306, "3  With errors", size=24, bold=True, fill=RED[1]), text(162, 348, "the errors", size=23), text(162, 382, "and the form,", size=23), text(162, 416, "still filled in", size=23),
              box(332, 270, 292, 172, GREEN, rx=12), text(478, 306, "3  No errors", size=24, bold=True, fill=GREEN[1]), text(352, 344, "To: shop@example.com", size=20, anchor="start"), text(352, 374, "Reply to: ana@...", size=20, anchor="start"), text(352, 404, "Subject: Message", size=20, anchor="start"), text(352, 430, "from Ana", size=20, anchor="start")]
    write("php-contact-plan.svg", "Get the values, check them, then show the form again or the email preview", parts)



def section_9():
    dark = lambda x, y, w, h, pieces, s: [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>',   # noqa: E731
                                          line(x + w / 2 - sum(len(t) for t, _ in pieces) * 0.602 * s / 2, y + h / 2 + s * 0.34, pieces, s)]
    note = lambda y, words, s=21: text(320, y, words, size=s, bold=True)   # noqa: E731
    head = lambda words: text(320, 42, words, size=26, bold=True)   # noqa: E731
    left = lambda x, y, words, s=22, **k: text(x, y, words, size=s, anchor="start", **k)   # noqa: E731

    # 1. The plan
    parts = [head("The plan of the order page")]
    for k, (col, word, rows) in enumerate(((BLUE, "Get", ("name, game", "and how many")), (AMBER, "Check", ("Is there a name? Is the game in the shop?", "Is the number right? Are there enough?")), (GREEN, "Show", ("the errors and the form,", "or the receipt")))):
        y = 64 + k * 126
        parts += [box(16, y, 608, 98, col, rx=12), left(34, y + 59, word, 28, bold=True, fill=col[1]), *[left(150, y + 42 + n * 32, r, 22) for n, r in enumerate(rows)]]
        parts += [arrow(f"M320 {y + 100}V{y + 118}")] if k < 2 else []
    parts.append(note(452, "Build one part, test it, then build the next."))
    write("php-order-plan.svg", "The order page gets values, checks them, and shows errors or a receipt", parts)

    # 2. Three page states
    parts = [head("One page, three states")]
    for k, (col, word, rows) in enumerate(((BLUE, "First visit", ("the games", "an empty form")), (RED, "Errors", ("the messages", "the form, filled in")), (GREEN, "All right", ("the receipt", "no form")))):
        x = 16 + k * 208
        parts += [box(x, 64, 192, 330, col, rx=12), text(x + 96, 100, word, size=25, bold=True, fill=col[1]), box(x + 14, 116, 164, 170, WHITE, rx=8)]
        if k < 2:
            parts += [*([left(x + 26, 144, "How many?", 19, bold=True, fill=RED[1])] if k else [f'<path d="M{x + 26} 132H{x + 166}M{x + 26} 146H{x + 126}" stroke="{LINE}" stroke-width="4"/>']),
                      box(x + 26, 160, 140, 32, ("#ffffff", "#94a3b8"), rx=4), box(x + 26, 200, 140, 32, ("#ffffff", RED[1] if k else "#94a3b8"), rx=4), *([left(x + 34, 183, "Ana", 19), left(x + 34, 223, "0", 19)] if k else []), box(x + 26, 242, 90, 34, AMBER, rx=6), text(x + 71, 266, "Order", size=19, bold=True)]
        else:
            parts += [text(x + 96, 152, "Receipt", size=23, bold=True), f'<path d="M{x + 32} 176H{x + 160}M{x + 32} 198H{x + 130}" stroke="{LINE}" stroke-width="4"/>', text(x + 96, 252, "$44.50", size=30, bold=True)]
        parts += [text(x + 96, 326 + n * 32, r, size=20) for n, r in enumerate(rows)]
    parts.append(note(446, "index.php decides which one to show."))
    write("php-page-states.svg", "The order page on the first visit, with errors, and with a receipt", parts)

    # 3. The test plan
    parts = [head("A test plan"), *[left(x, 86, w, 21, bold=True) for x, w in ((34, "Name"), (130, "Game"), (240, "Number"), (356, "The page should show"))]]
    for k, (a, b, c, d, col) in enumerate((("Ana", "maze", "2", "Total: $44.50", GREEN), ("", "maze", "2", "Type a name.", RED), ("Ana", "", "2", "Pick a game.", RED), ("Ana", "maze", "0", "How many?", RED), ("Ana", "race", "9", "Only 3 left.", RED))):
        y = 100 + k * 64
        parts += [box(16, y, 608, 54, col, rx=10), *[left(x, y + 35, w or "empty", 22, italic=not w) for x, w in ((34, a), (130, b), (240, c))], left(356, y + 35, d, 22, bold=True)]
    parts.append(note(456, "Right values, and many wrong ones"))
    write("php-order-tests.svg", "Five tests for the order page: the values, and what the page should show", parts)

    # 4. One data file, many pages
    parts = [head("One data file, many pages"), box(16, 64, 608, 176, PURPLE, rx=12), text(320, 96, "games.php", size=23, bold=True, mono=True)]
    for k, (i, n, p) in enumerate((("maze", "Lava Maze", "20"), ("race", "Robo Race", "24.50"), ("jump", "Frost Jump", "15"))):
        x = 32 + k * 196
        parts += [box(x, 110, 184, 116, WHITE, rx=8), *dark(x + 14, 122, 156, 36, [(f'"{i}"', STR)], 21), text(x + 92, 188, n, size=21, bold=True), text(x + 92, 214, p, size=20)]
    parts += [arrow("M170 244V288"), arrow("M470 244V288"), left(186, 272, "require", 20, mono=True), left(486, 272, "require", 20, mono=True)]
    for x, col, w, d in ((40, BLUE, "Shop page", "shows all the games"), (340, GREEN, "Order page", "looks up one game")):
        parts += [box(x, 296, 260, 96, col, rx=12), text(x + 130, 336, w, size=24, bold=True), text(x + 130, 370, d, size=21)]
    parts.append(note(440, "Change a price once, and both pages have it."))
    write("php-data-file.svg", "The data file games.php is loaded by the shop page and the order page", parts)

    # 5. select: words and value
    write("php-select-value.svg", "The visitor picks Robo Race, and PHP gets the value race", [
        head("Words for people, value for PHP"),
        box(16, 64, 296, 190, BLUE, rx=12), text(164, 98, "The visitor sees", size=22, bold=True, fill=BLUE[1]), box(40, 112, 248, 124, WHITE, rx=6), left(56, 146, "Lava Maze", 23), f'<rect x="43" y="160" width="242" height="38" fill="{BLUE[0]}"/>', left(56, 187, "Robo Race", 23, bold=True), left(56, 224, "Star Golf", 23),
        box(328, 64, 296, 190, GREEN, rx=12), text(476, 98, "PHP gets", size=22, bold=True, fill=GREEN[1]), *dark(348, 116, 256, 52, [("$_POST", V), ("[", PUN), ('"game"', STR), ("]", PUN)], 24), text(476, 218, "race", size=34, bold=True, mono=True),
        '<rect x="60" y="312" width="520" height="66" rx="10" fill="#0b1220"/>',
        line(82, 354, [("<option ", C_TAG), ('value="race"', STR), (">", C_TAG), ("Robo Race", C_TEXT)], 25),
        arrow(f"M{at(82, 25, 25)} 308V284H164V262", color=BLUE[1], width=3), arrow(f"M{at(82, 25, 13)} 308V298H560V262", color=GREEN[1], width=3),
        text(320, 412, "The words are for the visitor.", size=22, bold=True), text(320, 444, "The value goes to PHP.", size=22, bold=True)])

    # 6. Tampering
    write("php-tampering.svg", "A visitor sends a game that is not in the list, and PHP finds it", [
        head("A list is not a lock"),
        box(16, 64, 290, 130, BLUE, rx=12), text(161, 96, "Your list", size=22, bold=True, fill=BLUE[1]), text(161, 136, "maze", size=25, mono=True), text(161, 172, "race", size=25, mono=True),
        box(334, 64, 290, 130, RED, rx=12), text(479, 96, "The visitor sends", size=22, bold=True, fill=RED[1]), *dark(364, 114, 230, 56, [("game=", C_TEXT), ("gold", STR)], 27),
        arrow("M479 198V224"), box(16, 232, 608, 96, AMBER, rx=12), text(320, 264, "PHP looks up the ID", size=22, bold=True, fill=AMBER[1]), *dark(110, 274, 420, 44, [("$games", V), ("[", PUN), ("$id", V), ("] ?? []", PUN)], 24),
        arrow("M320 332V356"), box(130, 364, 380, 56, RED, rx=10), text(320, 400, "Pick a game.", size=26, bold=True),
        note(456, "There is no gold in $games, so this is an error.")])

    # 7. The receipt
    parts = [head("From the order to the total")]
    for k, (col, what, sum_, res) in enumerate(((BLUE, "Sum", "$20.00 x 2", "$40.00"), (AMBER, "Postage", "less than $50", "$4.50"), (GREEN, "Total", "$40.00 + $4.50", "$44.50"))):
        y = 64 + k * 112
        parts += [box(16, y, 608, 86, col, rx=12), left(34, y + 53, what, 26, bold=True, fill=col[1]), text(300, y + 53, sum_, size=25), arrow(f"M410 {y + 44}H458"), text(540, y + 54, res, size=30, bold=True)]
        parts += [arrow(f"M320 {y + 88}V{y + 104}")] if k < 2 else []
    parts += [text(320, 418, "The price comes from games.php.", size=22, bold=True), text(320, 450, "Only the number comes from the visitor.", size=22, bold=True)]
    write("php-order-total.svg", "Price times number, then postage, then the total", parts)

    # 8. The guest book
    write("php-guest-book.svg", "A message goes from the form to a file, and from the file to the page", [
        head("A page that remembers"),
        box(16, 64, 608, 82, BLUE, rx=12), left(34, 113, "1  The visitor sends", 22, bold=True, fill=BLUE[1]), text(470, 100, "Ana", size=22), text(470, 130, "Nice pool", size=22), arrow("M320 148V166"),
        box(16, 174, 608, 146, AMBER, rx=12), left(34, 206, "2  PHP adds a line to book.txt", 22, bold=True, fill=AMBER[1]), box(110, 220, 420, 86, WHITE, rx=6), left(130, 252, "Kai: Good soup", 22, mono=True), left(130, 288, "Ana: Nice pool", 22, mono=True, bold=True), arrow("M320 322V340"),
        box(16, 348, 608, 106, GREEN, rx=12), left(34, 380, "3  The page shows every line", 22, bold=True, fill=GREEN[1]), left(130, 410, "•  Kai: Good soup", 21), left(130, 440, "•  Ana: Nice pool", 21)])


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
