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


if __name__ == "__main__":
    section_1()
