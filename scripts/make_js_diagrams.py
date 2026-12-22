"""Draws the SVG diagrams for JavaScript Basic into images/js-course/.

Run:  python3 scripts/make_js_diagrams.py
Same look and helpers as HTML Basic and CSS Basic (scripts/make_html_diagrams.py): white background, Arial text, thick lines,
640 x 480, text 18px or larger. Every diagram gets a <title>; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom. New file names only (browser cache).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import (INK, LINE, GREY, BLUE, PURPLE, GREEN, AMBER, RED, C_TAG, C_TEXT, MONO,  # noqa: E402
                                svg, text, box, arrow, code_panel, browser)

OUT = Path(__file__).resolve().parent.parent / "images" / "js-course"
OUT.mkdir(parents=True, exist_ok=True)
FN = "#93c5fd"     # names such as console.log
STR = "#86efac"    # strings
NUM = "#fca5a5"    # numbers
PUN = "#e2e8f0"    # brackets, operators and semicolons
COM = "#94a3b8"    # comments
ERR = "#b91c1c"    # an error in the console


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def log(inner):
    """console.log( ... ); as coloured pieces. inner: a list of (text, colour)."""
    return [("console.log", FN), ("(", PUN), *inner, (");", PUN)]


def console_box(x, y, w, lines, size=20, title="Console"):
    """A light console panel with a heading. lines: (text, colour)."""
    lh = size * 1.5
    h = 52 + lh * len(lines) + 8
    out = [box(x, y, w, h, ("#ffffff", LINE), rx=10),
           f'<rect x="{x + 2}" y="{y + 2}" width="{w - 4}" height="36" rx="8" fill="#f1f5f9"/>',
           text(x + 14, y + 27, title, size=19, bold=True, anchor="start")]
    for n, (t, c) in enumerate(lines):
        out.append(text(x + 14, y + 52 + size + n * lh - 6, t, size=size, anchor="start", fill=c, mono=True))
    return out


def mono(x, y, pieces, size):
    """Monospace text with every letter placed at x + i * 0.6 * size, so marks drawn around letters line up in any font.
    pieces: (text, colour). Returns (svg, centre of letter i)."""
    cw, i, spans = size * 0.6, 0, []
    for t, c in pieces:
        xs = " ".join(f"{x + (i + k) * cw:.1f}" for k in range(len(t)))
        spans.append(f'<tspan x="{xs}" fill="{c}">{t.replace("&", "&amp;").replace("<", "&lt;")}</tspan>')
        i += len(t)
    return (f'<text y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{"".join(spans)}</text>',
            lambda k: x + (k + 0.5) * cw)


def section_1():
    # 1. Three layers: HTML content, CSS looks, JavaScript actions
    rows = [(BLUE, "HTML", "the content", "Words, pictures, buttons", [[("<button>", C_TAG), ("Go", C_TEXT), ("</button>", C_TAG)]]),
            (GREEN, "CSS", "the looks", "Colours, sizes, layout", [[("button", FN), (" { ", PUN), ("color", "#fcd34d"), (": ", PUN), ("red", NUM), ("; }", PUN)]]),
            (AMBER, "JavaScript", "the actions", "What happens on a click", [[("button", FN), (".", PUN), ("onclick", FN), (" = ", PUN), ("go", C_TEXT), (";", PUN)]])]
    parts = [text(320, 40, "Three layers of a web page", size=26, bold=True)]
    y = 62
    for col, name, job, more, code in rows:
        parts += [box(20, y, 600, 120, col, rx=12),
                  text(40, y + 44, name, size=28, bold=True, anchor="start", fill=col[1]),
                  text(40, y + 78, job, size=22, bold=True, anchor="start"),
                  text(40, y + 106, more, size=18, anchor="start", fill=LINE),
                  *code_panel(316, y + 30, 288, 60, code, size=21, pad=12)]
        y += 134
    write("js-three-layers.svg", svg("Three layers of a web page. HTML is the content: words, pictures and buttons, such as a button tag. CSS is the looks: colours, sizes and layout, such as making the button red. JavaScript is the actions: what happens when someone clicks, such as running go when the button is clicked", parts))

    # 2. The console: code on the left, what it writes on the right
    code = [log([('"Hello!"', STR)]), log([('"I can count:"', STR)]), log([("1 + 2 + 3", NUM)])]
    parts = [text(320, 40, "The console shows your output", size=26, bold=True),
             text(200, 88, "Your code", size=22, bold=True, fill=BLUE[1]),
             *code_panel(16, 104, 372, 136, code, size=19, pad=16),
             arrow("M394 172H426", width=5),
             *console_box(432, 104, 192, [("Hello!", INK), ("I can count:", INK), ("6", INK)], size=19),
             box(20, 276, 290, 150, BLUE, rx=12),
             text(165, 316, "Sections 1 to 6", size=22, bold=True),
             text(165, 352, "Your code writes", size=20),
             text(165, 380, "in the console.", size=20),
             box(330, 276, 290, 150, GREEN, rx=12),
             text(475, 316, "Sections 7 to 9", size=22, bold=True),
             text(475, 352, "Your code changes", size=20),
             text(475, 380, "a real web page.", size=20),
             text(320, 460, "Coders use the console to test ideas.", size=20, fill=LINE)]
    write("js-console.svg", svg("The console shows your output. Three lines of code, console.log Hello!, console.log I can count:, and console.log 1 + 2 + 3, write Hello!, I can count: and 6 in the console. In Sections 1 to 6 your code writes in the console. In Sections 7 to 9 your code changes a real web page", parts))

    # 3. The parts of console.log("Hi"); (18 letters at 40px, centred on 320)
    line, cx = mono(320 - 9 * 24, 230, [("console.log", FN), ("(", PUN), ('"Hi"', STR), (");", PUN)], 40)
    parts = [text(320, 40, "Your first line of JavaScript", size=26, bold=True),
             '<rect x="40" y="172" width="560" height="88" rx="12" fill="#0b1220"/>', line,
             f'<path d="M{cx(0) - 10:.0f} 244H{cx(10) + 10:.0f}" stroke="{FN}" stroke-width="4"/>',
             f'<rect x="{cx(11) - 14:.0f}" y="186" width="{cx(16) - cx(11) + 28:.0f}" height="60" rx="6" fill="none" stroke="#c4b5fd" stroke-width="3"/>',
             box(20, 66, 260, 70, BLUE, rx=10), text(150, 96, "console.log", size=22, bold=True, mono=True),
             text(150, 124, "write a line", size=19),
             arrow(f"M150 136V170", color=BLUE[1], width=3),
             box(320, 66, 300, 70, GREEN, rx=10), text(470, 96, "\"Hi\" is text", size=22, bold=True),
             text(470, 124, "in quote marks", size=19),
             arrow(f"M{cx(13.5):.0f} 136V184", color=GREEN[1], width=3),
             box(20, 296, 290, 70, PURPLE, rx=10), text(165, 326, "Brackets ( )", size=22, bold=True),
             text(165, 354, "hold what to show", size=19),
             arrow(f"M165 296V278H{cx(11):.0f}V262", color=PURPLE[1], width=3),
             box(350, 296, 270, 70, AMBER, rx=10), text(485, 326, "Semicolon ;", size=22, bold=True),
             text(485, 354, "ends the statement", size=19),
             arrow(f"M485 296V278H{cx(17):.0f}V262", color=AMBER[1], width=3),
             *console_box(200, 384, 240, [("Hi", INK)], size=22)]
    write("js-first-line.svg", svg("The parts of console.log(\"Hi\");. console.log writes a line in the console. \"Hi\" is text in quote marks. The brackets hold what to show. The semicolon ends the statement. The console shows Hi", parts))

    # 4. Strings and numbers
    parts = [text(320, 40, "Text or number?", size=26, bold=True),
             box(20, 64, 290, 330, GREEN, rx=12), text(165, 102, "String (text)", size=24, bold=True, fill=GREEN[1]),
             text(165, 132, "in quote marks", size=19),
             *code_panel(40, 150, 250, 56, [[('"5"', STR)]], size=26, pad=12),
             text(165, 250, "\"5\" + \"5\"", size=24, bold=True, mono=True),
             arrow("M165 262V290", width=4),
             text(165, 330, "55", size=34, bold=True, mono=True, fill=GREEN[1]),
             text(165, 370, "joined together", size=20),
             box(330, 64, 290, 330, RED, rx=12), text(475, 102, "Number", size=24, bold=True, fill=RED[1]),
             text(475, 132, "no quote marks", size=19),
             *code_panel(350, 150, 250, 56, [[("5", NUM)]], size=26, pad=12),
             text(475, 250, "5 + 5", size=24, bold=True, mono=True),
             arrow("M475 262V290", width=4),
             text(475, 330, "10", size=34, bold=True, mono=True, fill=RED[1]),
             text(475, 370, "added up", size=20),
             text(320, 440, "Quote marks make a value text.", size=22, bold=True, fill=PURPLE[1])]
    write("js-string-number.svg", svg("Text or number? A string is text in quote marks, such as \"5\". \"5\" + \"5\" joins the text to make 55. A number has no quote marks, such as 5. 5 + 5 adds up to 10. Quote marks make a value text", parts))

    # 5. Maths operators and the order they are worked out
    ops = [("+", "add", "5 + 3", "8"), ("-", "take away", "10 - 4", "6"), ("*", "multiply", "6 * 7", "42"), ("/", "divide", "20 / 4", "5")]
    parts = [text(320, 40, "Maths in JavaScript", size=26, bold=True)]
    for k, (sym, name, eg, ans) in enumerate(ops):
        x = 20 + k * 152
        parts += [box(x, 62, 144, 150, BLUE, rx=10),
                  text(x + 72, 106, sym, size=40, bold=True, mono=True, fill=BLUE[1]),
                  text(x + 72, 140, name, size=19, bold=True),
                  text(x + 72, 172, eg, size=19, mono=True),
                  text(x + 72, 198, "= " + ans, size=19, bold=True, mono=True, fill=RED[1])]
    parts += [box(20, 232, 600, 230, AMBER, rx=12),
              text(320, 268, "Which part is worked out first?", size=22, bold=True),
              text(170, 312, "2 + 3 * 4", size=24, bold=True, mono=True),
              text(170, 348, "* first: 3 * 4 = 12", size=19),
              text(170, 376, "then 2 + 12", size=19),
              text(170, 414, "= 14", size=26, bold=True, mono=True, fill=RED[1]),
              f'<path d="M320 292V440" stroke="{AMBER[1]}" stroke-width="2"/>',
              text(470, 312, "(2 + 3) * 4", size=24, bold=True, mono=True),
              text(470, 348, "brackets first: 5", size=19),
              text(470, 376, "then 5 * 4", size=19),
              text(470, 414, "= 20", size=26, bold=True, mono=True, fill=RED[1])]
    write("js-maths.svg", svg("Maths in JavaScript. + adds: 5 + 3 = 8. - takes away: 10 - 4 = 6. * multiplies: 6 * 7 = 42. / divides: 20 / 4 = 5. In 2 + 3 * 4, the * is worked out first, 3 * 4 = 12, then 2 + 12 = 14. In (2 + 3) * 4, the brackets come first, 5, then 5 * 4 = 20", parts))

    # 6. Comments
    code = [[("// Say hello", COM)],
            log([('"One"', STR)]),
            [("// console.log(\"Two\");", COM)],
            log([('"Three"', STR)]),
            [("/* A note over", COM)],
            [("   two lines */", COM)]]
    parts = [text(320, 40, "Comments are skipped", size=26, bold=True),
             *code_panel(16, 64, 376, 250, code, size=20, pad=16),
             arrow("M398 150H426", width=5),
             *console_box(432, 92, 192, [("One", INK), ("Three", INK)], size=20),
             box(20, 336, 186, 124, BLUE, rx=10), text(113, 372, "//", size=26, bold=True, mono=True, fill=BLUE[1]),
             text(113, 404, "a note to the", size=18), text(113, 428, "end of the line", size=18),
             box(227, 336, 186, 124, PURPLE, rx=10), text(320, 372, "/*  */", size=26, bold=True, mono=True, fill=PURPLE[1]),
             text(320, 404, "a note over", size=18), text(320, 428, "many lines", size=18),
             box(434, 336, 186, 124, AMBER, rx=10), text(527, 372, "// in front", size=22, bold=True, fill=AMBER[1]),
             text(527, 404, "switches a line", size=18), text(527, 428, "off for now", size=18)]
    write("js-comments.svg", svg("Comments are skipped. The code has a // comment, a line that shows One, the line console.log Two switched off with // in front, a line that shows Three, and a /* */ comment over two lines. The console shows only One and Three. // makes a note to the end of the line, /* */ makes a note over many lines, and // in front of a line switches it off for now", parts))

    # 7. Reading an error message: the type on the first line, what is wrong and where on the second
    l1, c1 = mono(40, 196, [("Uncaught ", ERR), ("ReferenceError:", ERR)], 20)
    l2, c2 = mono(40, 230, [("consol is not defined ", ERR), ("(line 2)", ERR)], 20)
    parts = [text(320, 40, "Reading an error message", size=26, bold=True),
             box(20, 138, 600, 112, ("#ffffff", LINE), rx=10),
             '<rect x="22" y="140" width="596" height="30" rx="8" fill="#f1f5f9"/>',
             text(34, 162, "Console", size=19, bold=True, anchor="start"), l1, l2,
             f'<path d="M{c1(9) - 6:.0f} 202H{c1(23) + 6:.0f}" stroke="{RED[1]}" stroke-width="3"/>',
             f'<path d="M{c2(0) - 6:.0f} 236H{c2(20) + 6:.0f}" stroke="{PURPLE[1]}" stroke-width="3"/>',
             f'<path d="M{c2(22) - 6:.0f} 236H{c2(29) + 6:.0f}" stroke="{BLUE[1]}" stroke-width="3"/>',
             box(20, 60, 260, 56, RED, rx=10), text(150, 95, "Type of error", size=21, bold=True),
             arrow(f"M150 116V124H{c1(16):.0f}V180", color=RED[1], width=3),
             arrow(f"M{c2(10):.0f} 238V258", color=PURPLE[1], width=3),
             text(c2(10), 284, "What is wrong", size=21, bold=True, fill=PURPLE[1]),
             arrow(f"M{c2(25.5):.0f} 238V258", color=BLUE[1], width=3),
             text(c2(25.5), 284, "Where", size=21, bold=True, fill=BLUE[1])]
    steps = ["Read the line", "Read the type", "Fix the line", "Run again"]
    for k, s in enumerate(steps):
        x = 20 + k * 152
        parts += [box(x, 318, 144, 96, GREEN, rx=10), text(x + 72, 356, str(k + 1), size=28, bold=True, fill=GREEN[1]),
                  text(x + 72, 392, s, size=18, bold=True)]
    parts.append(text(320, 448, "Fix the first error first. Then run again.", size=21, bold=True, fill=PURPLE[1]))
    write("js-error-message.svg", svg("Reading an error message. The console shows Uncaught ReferenceError: consol is not defined (line 2). ReferenceError is the type of error, consol is not defined says what is wrong, and line 2 says where. The steps: 1 read the line, 2 read the type, 3 fix the line, 4 run again. Fix the first error first, then run again", parts))


def panel(parts, y, lines, size=22, h=None):
    """A dark code panel across the middle. lines: lists of (text, colour)."""
    parts += code_panel(40, y, 560, h or 24 + size * 1.6 * len(lines), lines, size=size, pad=18)


def jar(x, y, name, value, col, w=170):
    """A labelled box: the name on top, the value inside."""
    return [text(x + w / 2, y, name, size=24, bold=True, mono=True),
            box(x, y + 14, w, 100, col, rx=14), text(x + w / 2, y + 78, value, size=34, bold=True, mono=True)]


def note(y, t, col=PURPLE):
    return text(320, y, t, size=21, bold=True, fill=col[1])


def card(x, y, w, h, col, title, lines, mono_title=False):
    out = [box(x, y, w, h, col, rx=12), text(x + w / 2, y + 34, title, size=21, bold=True, fill=col[1], mono=mono_title)]
    for n, t in enumerate(lines):
        out.append(text(x + w / 2, y + 66 + n * 28, t, size=19))
    return out


def kw(word, name, value, colour=NUM, sign=" = "):
    return [(word + " ", "#c4b5fd"), (name, C_TEXT), (sign, PUN), (value, colour), (";", PUN)]


def title(t):
    return [text(320, 40, t, size=26, bold=True)]


def draw(name, alt, parts):
    write(name, svg(alt, parts))


def section_2(alt):
    parts = title("A variable is a labelled box")
    panel(parts, 66, [kw("let", "score", "10")], 26)
    parts += [arrow("M320 138V172", width=5), *jar(235, 200, "score", "10", BLUE),
              *card(20, 350, 290, 80, GREEN, "Name: score", ["the label on the box"]),
              *card(330, 350, 290, 80, AMBER, "Value: 10", ["what is inside"]),
              note(462, "Use the name to get the value.")]
    draw("js-var-box.svg", alt["box"], parts)

    parts = title("Changing a value")
    panel(parts, 66, [kw("let", "lives", "3"), [("lives", C_TEXT), (" = ", PUN), ("2", NUM), (";", PUN)]], 24)
    parts += [*jar(70, 224, "lives", "3", BLUE), arrow("M256 288H384", width=6), text(320, 270, "lives = 2;", size=19, bold=True, mono=True),
              *jar(400, 224, "lives", "2", GREEN),
              text(155, 374, "before", size=20), text(485, 374, "after", size=20),
              note(420, "let is written once, when the box is made."),
              note(452, "The new value replaces the old one.", GREEN)]
    draw("js-let-change.svg", alt["change"], parts)

    parts = title("let or const?")
    parts += [box(20, 64, 290, 360, BLUE, rx=12), text(165, 102, "let", size=28, bold=True, mono=True, fill=BLUE[1]),
              *code_panel(34, 118, 262, 92, [kw("let", "age", "12"), [("age", C_TEXT), (" = ", PUN), ("13", NUM), (";", PUN)]], size=21, pad=14),
              text(165, 262, "Can be changed", size=22, bold=True), text(165, 300, "age is now 13", size=20),
              text(165, 380, "Scores, lives, age", size=19),
              box(330, 64, 290, 360, RED, rx=12), text(475, 102, "const", size=28, bold=True, mono=True, fill=RED[1]),
              *code_panel(344, 118, 262, 92, [kw("const", "DAYS", "7"), [("DAYS", C_TEXT), (" = ", PUN), ("8", NUM), (";", PUN)]], size=21, pad=14),
              text(475, 262, "Cannot be changed", size=22, bold=True), text(475, 300, "TypeError!", size=22, bold=True, fill=RED[1]),
              text(475, 380, "Days in a week", size=19),
              note(462, "Use const unless the value must change.")]
    draw("js-let-const.svg", alt["const"], parts)

    parts = title("Naming rules and camelCase")
    panel(parts, 64, [kw("let", "topScore", "50")], 26)
    parts += [text(320, 172, "top + Score = topScore", size=24, bold=True, mono=True),
              text(320, 204, "the second word starts with a capital", size=19),
              *card(20, 230, 290, 180, GREEN, "Allowed", ["age", "topScore", "player2"]),
              *card(330, 230, 290, 180, RED, "Not allowed", ["2player (number first)", "top score (space)", "const (keyword)"]),
              note(450, "score and Score are different names.")]
    draw("js-names.svg", alt["names"], parts)

    parts = title("Joining text with +")
    panel(parts, 64, [kw("let", "name", '"Sam"', STR), [("console.log", FN), ("(", PUN), ('"Hi "', STR), (" + ", PUN), ("name", C_TEXT), (");", PUN)]], 24)
    parts += [*card(40, 208, 220, 90, GREEN, '"Hi "', ["a string"], True), text(320, 264, "+", size=40, bold=True, mono=True),
              *card(380, 208, 220, 90, BLUE, "name", ['holds "Sam"'], True),
              arrow("M320 290V318", width=5), *console_box(200, 324, 240, [("Hi Sam", INK)], size=22),
              note(462, "The space inside \"Hi \" keeps the words apart.")]
    draw("js-join.svg", alt["join"], parts)

    parts = title("Template strings")
    panel(parts, 66, [[("`Hi ", STR), ("${name}", FN), ("!`", STR)]], 34, h=80)
    parts += [*card(20, 176, 190, 120, GREEN, "Backtick `", ["at both ends"]),
              *card(225, 176, 190, 120, BLUE, "${ }", ["a gap to fill"], True),
              *card(430, 176, 190, 120, AMBER, "name", ['holds "Sam"'], True),
              arrow("M320 300V332", width=5), *console_box(200, 340, 240, [("Hi Sam!", INK)], size=22),
              note(462, "In normal quotes, ${ } stays as plain text.")]
    draw("js-template.svg", alt["template"], parts)

    parts = title("Remainder % and ++")
    parts.append(text(320, 82, "17 % 5: share 17 sweets between 5", size=21, bold=True))
    for g in range(3):
        x = 40 + g * 150
        parts.append(box(x, 98, 130, 56, BLUE, rx=10))
        parts += [f'<circle cx="{x + 17 + k * 24}" cy="126" r="9" fill="{BLUE[1]}"/>' for k in range(5)]
    parts.append(box(490, 98, 110, 56, RED, rx=10))
    parts += [f'<circle cx="{521 + k * 48}" cy="126" r="9" fill="{RED[1]}"/>' for k in range(2)]
    parts += [text(255, 182, "3 full groups", size=19), text(545, 182, "2 left", size=19, bold=True, fill=RED[1]),
              text(320, 222, "17 % 5 = 2", size=30, bold=True, mono=True),
              *card(20, 246, 290, 120, GREEN, "Even or odd?", ["8 % 2 = 0  even", "7 % 2 = 1  odd"]),
              *card(330, 246, 290, 120, AMBER, "count++;", ["adds 1 to count", "4 becomes 5"], True),
              note(420, "% gives what is left over after dividing.")]
    draw("js-remainder.svg", alt["remainder"], parts)

    parts = title("typeof and Number()")
    for k, (v, a, col) in enumerate([('"5"', "string", GREEN), ("5", "number", BLUE), ("true", "boolean", AMBER)]):
        x = 20 + k * 204
        parts += [box(x, 64, 192, 110, col, rx=12), text(x + 96, 100, "typeof " + v, size=19, bold=True, mono=True),
                  arrow(f"M{x + 96} 112V134", width=3), text(x + 96, 162, a, size=22, bold=True, fill=col[1])]
    for y, a, b, col in [(204, '"5"', "5", GREEN), (300, '"ten"', "NaN", RED)]:
        parts += [box(40, y, 130, 70, PURPLE, rx=12), text(105, y + 44, a, size=26, bold=True, mono=True),
                  arrow(f"M178 {y + 35}H462", width=5), text(320, y + 24, "Number( )", size=20, bold=True, mono=True),
                  box(470, y, 130, 70, col, rx=12), text(535, y + 44, b, size=26, bold=True, mono=True)]
    parts.append(note(420, "Change text to a number before maths."))
    draw("js-typeof.svg", alt["typeof"], parts)


def diamond(cx, cy, w, h, lines, size=20):
    """A decision shape with the question inside."""
    out = [f'<path d="M{cx} {cy - h / 2}L{cx + w / 2} {cy}L{cx} {cy + h / 2}L{cx - w / 2} {cy}Z" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>']
    y0 = cy + size * 0.35 - (len(lines) - 1) * size * 0.6
    return out + [text(cx, y0 + n * size * 1.2, t, size=size, bold=True, mono=True) for n, t in enumerate(lines)]


def tf(x, y, value):
    """A true or false label."""
    return text(x, y, "true" if value else "false", size=20, bold=True, mono=True, fill=(GREEN if value else RED)[1])


def section_3(alt):
    parts = title("Comparisons give true or false")
    rows = [("===", "equal", "5 === 5", 1), ("!==", "not equal", "5 !== 8", 1), (">", "greater than", "7 > 9", 0),
            ("<", "less than", "3 < 9", 1), (">=", "greater or equal", "7 >= 7", 1), ("<=", "less or equal", "8 <= 7", 0)]
    for k, (sym, name, eg, val) in enumerate(rows):
        x, y = 20 + (k % 3) * 204, 62 + (k // 3) * 158
        parts += [box(x, y, 192, 146, BLUE, rx=10), text(x + 96, y + 42, sym, size=32, bold=True, mono=True, fill=BLUE[1]),
                  text(x + 96, y + 72, name, size=19), text(x + 96, y + 104, eg, size=20, mono=True), tf(x + 96, y + 132, val)]
    parts += [box(20, 380, 600, 82, AMBER, rx=12), text(320, 414, '5 === "5" is false', size=23, bold=True, mono=True),
              text(320, 446, "A number is not the same as a string.", size=20)]
    draw("js-compare.svg", alt["compare"], parts)

    parts = title("How if works")
    parts += [*diamond(320, 132, 260, 124, ["age > 12 ?"], 23),
              arrow("M190 132H130V226", width=4), text(158, 120, "true", size=20, bold=True, mono=True, fill=GREEN[1]),
              arrow("M450 132H510V226", width=4), text(484, 120, "false", size=20, bold=True, mono=True, fill=RED[1]),
              *card(20, 234, 250, 104, GREEN, "Run the block", ["{ the code in here }"]),
              *card(385, 234, 235, 104, RED, "Skip the block", ["do nothing"]),
              arrow("M145 338V392H206", width=4), arrow("M502 338V392H434", width=4),
              box(214, 366, 212, 52, BLUE, rx=12), text(320, 399, "Next line", size=21, bold=True),
              note(456, "The block runs only when the condition is true.")]
    draw("js-if-flow.svg", alt["if"], parts)

    parts = title("if ... else: two paths")
    parts += [*diamond(320, 132, 280, 124, ["age > 12 ?"], 23),
              arrow("M180 132H130V226", width=4), text(152, 120, "true", size=20, bold=True, mono=True, fill=GREEN[1]),
              arrow("M460 132H510V226", width=4), text(492, 120, "false", size=20, bold=True, mono=True, fill=RED[1]),
              *card(20, 234, 280, 130, GREEN, "if block", ["shows: Over 12"]),
              *card(340, 234, 280, 130, RED, "else block", ["shows: 12 or under"]),
              arrow("M160 364V400H206", width=4), arrow("M480 364V400H434", width=4),
              box(214, 376, 212, 48, BLUE, rx=12), text(320, 407, "Next line", size=21, bold=True),
              note(460, "Only one of the two blocks runs.")]
    draw("js-if-else.svg", alt["else"], parts)

    parts = title("Taking 1 away with --")
    panel(parts, 66, [[("lives", C_TEXT), ("--", FN), (";", PUN)]], 28, h=72)
    parts += [*jar(70, 194, "lives", "3", BLUE), arrow("M256 258H384", width=6), text(316, 234, "lives--;", size=19, bold=True, mono=True),
              *jar(400, 194, "lives", "2", RED), text(155, 342, "before", size=20), text(485, 342, "after", size=20),
              *card(20, 364, 290, 86, GREEN, "++", ["adds 1"], True), *card(330, 364, 290, 86, RED, "--", ["takes 1 away"], True)]
    draw("js-decrement.svg", alt["minus"], parts)

    parts = title("An else if chain: mark is 65")
    for y, q, val, out, col in [(66, "mark >= 80 ?", 0, "Top", ("#f1f5f9", LINE)), (184, "mark >= 50 ?", 1, "Pass", GREEN)]:
        parts += [box(20, y, 290, 74, AMBER, rx=12), text(165, y + 46, q, size=24, bold=True, mono=True),
                  arrow(f"M314 {y + 37}H440", width=4), text(372, y + 24, "true", size=20, bold=True, mono=True, fill=GREEN[1] if val else LINE),
                  box(448, y, 172, 74, col, rx=12), text(534, y + 46, out, size=24, bold=True)]
    parts += [arrow("M165 142V178", width=4), text(180, 168, "false", size=20, bold=True, mono=True, fill=RED[1], anchor="start"),
              arrow("M165 260V296", width=4), text(180, 286, "false", size=20, bold=True, mono=True, fill=LINE, anchor="start"),
              box(20, 302, 290, 74, ("#f1f5f9", LINE), rx=12), text(165, 348, "else", size=24, bold=True, mono=True),
              arrow("M314 339H440", width=4), box(448, 302, 172, 74, ("#f1f5f9", LINE), rx=12), text(534, 348, "Try again", size=24, bold=True),
              note(420, "65 passes the second test, so Pass is shown.", GREEN), note(452, "JavaScript stops at the first true condition.")]
    draw("js-else-if.svg", alt["chain"], parts)

    parts = title("And, or, not")
    for x, sym, name, say, res in [(20, "&&", "and", "both must be true", [1, 0, 0, 0]), (330, "||", "or", "at least one is true", [1, 1, 1, 0])]:
        parts += [box(x, 60, 290, 262, BLUE if x < 100 else PURPLE, rx=12), text(x + 145, 98, f"{sym}  {name}", size=26, bold=True, mono=True),
                  text(x + 145, 126, say, size=19)]
        for n, ((a, b), v) in enumerate(zip([(1, 1), (1, 0), (0, 1), (0, 0)], res)):
            y = 166 + n * 42
            parts += [tf(x + 48, y, a), text(x + 102, y, sym, size=20, bold=True, mono=True), tf(x + 156, y, b), text(x + 202, y, "=", size=20, bold=True), tf(x + 246, y, v)]
    parts += [box(20, 336, 600, 78, AMBER, rx=12), text(90, 384, "! not", size=26, bold=True, mono=True),
              text(230, 383, "!true =", size=20, bold=True, mono=True), tf(310, 383, 0),
              text(450, 383, "!false =", size=20, bold=True, mono=True), tf(534, 383, 1),
              note(452, "! turns true and false around.")]
    draw("js-and-or-not.svg", alt["logic"], parts)

    parts = title("Making a dice roll")
    steps = [(BLUE, "Math.random()", "0.62", "0 to just under 1"), (PURPLE, "* 6", "3.72", "0 to just under 6"),
             (AMBER, "Math.floor()", "3", "0, 1, 2, 3, 4 or 5"), (GREEN, "+ 1", "4", "1, 2, 3, 4, 5 or 6")]
    for k, (col, what, val, say) in enumerate(steps):
        y = 60 + k * 90
        parts += [box(20, y, 210, 66, col, rx=12), text(125, y + 41, what, size=21, bold=True, mono=True),
                  text(300, y + 43, val, size=28, bold=True, mono=True, fill=col[1]), text(368, y + 41, say, size=20, anchor="start")]
        if k:
            parts.append(arrow(f"M125 {y - 24}V{y - 4}", width=4))
    parts.append(f'<rect x="552" y="332" width="66" height="66" rx="12" fill="#ffffff" stroke="{GREEN[1]}" stroke-width="4"/>')
    parts += [f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}"/>' for x in (571, 599) for y in (351, 379)]
    parts.append(note(446, "Math.floor() rounds down. + 1 starts the dice at 1."))
    draw("js-dice.svg", alt["dice"], parts)


def for_line(start, test, step):
    """for ( start; test; step ) { as coloured pieces."""
    return [("for ", "#c4b5fd"), ("(", PUN), (start, FN), ("; ", PUN), (test, "#fcd34d"), ("; ", PUN), (step, STR), (") {", PUN)]


def section_4(alt):
    hello = [("  ", PUN), *log([('"Hello"', STR)])]
    parts = title("Five lines or one loop?")
    parts += [text(165, 80, "Without a loop", size=22, bold=True, fill=RED[1]), text(475, 80, "With a loop", size=22, bold=True, fill=GREEN[1]),
              *code_panel(20, 94, 290, 176, [hello[1:]] * 5, size=19, pad=14),
              *code_panel(330, 94, 290, 176, [[("for ", "#c4b5fd"), ("(", PUN), ("let i = 1;", FN)], [("     i <= ", "#fcd34d"), ("5", NUM), ("; ", PUN), ("i++", STR), (") {", PUN)], hello, [("}", PUN)]], size=18, pad=18),
              arrow("M165 274V302", width=4), arrow("M475 274V302", width=4),
              box(20, 308, 600, 62, BLUE, rx=12), text(320, 346, "Both show Hello five times.", size=22, bold=True),
              note(410, "For 100 times, write 100 lines ...", RED), note(444, "... or change one number in the loop.", GREEN)]
    draw("js-why-loops.svg", alt["why"], parts)

    parts = title("The three parts of a for loop")
    line, cx = mono(320 - 15 * 18, 104, for_line("let i = 1", "i <= 3", "i++"), 30)
    parts += ['<rect x="20" y="62" width="600" height="68" rx="12" fill="#0b1220"/>', line]
    for a, b, x, col, name, code, l1, l2 in [(5, 13, 20, BLUE, "Start", "let i = 1", "makes the counter", "runs once"),
                                             (16, 21, 224, AMBER, "Test", "i <= 3", "go round again?", "before every repeat"),
                                             (24, 26, 428, GREEN, "Step", "i++", "adds 1 to i", "after every repeat")]:
        mid = (cx(a) + cx(b)) / 2
        parts += [f'<path d="M{cx(a) - 9:.0f} 116H{cx(b) + 9:.0f}" stroke="{col[0]}" stroke-width="4"/>',
                  arrow(f"M{mid:.0f} 134V152H{x + 96}V172", color=col[1], width=4),
                  box(x, 180, 192, 164, col, rx=12), text(x + 96, 216, name, size=25, bold=True, fill=col[1]),
                  text(x + 96, 250, code, size=21, bold=True, mono=True), text(x + 96, 288, l1, size=19), text(x + 96, 318, l2, size=19)]
    parts += [box(20, 362, 600, 52, PURPLE, rx=12), text(320, 395, "{ The code to repeat goes in here. }", size=21, bold=True),
              note(452, "Semicolons go between the three parts.")]
    draw("js-for-parts.svg", alt["parts"], parts)

    parts = title("How a for loop runs")
    parts += [box(30, 66, 220, 62, BLUE, rx=12), text(140, 105, "let i = 1", size=22, bold=True, mono=True), text(270, 104, "1. Start", size=21, bold=True, anchor="start", fill=BLUE[1]),
              arrow("M140 130V160", width=4), *diamond(140, 226, 236, 124, ["i <= 3 ?"], 23), text(140, 312, "2. Test", size=21, bold=True, fill=AMBER[1]),
              arrow("M260 226H374", width=4), text(314, 214, "true", size=20, bold=True, mono=True, fill=GREEN[1]),
              box(382, 190, 238, 72, GREEN, rx=12), text(501, 222, "Run the block", size=22, bold=True), text(501, 249, "3. Block", size=19, bold=True, fill=GREEN[1]),
              arrow("M501 264V318", width=4), box(382, 326, 238, 72, PURPLE, rx=12), text(501, 358, "i++", size=24, bold=True, mono=True), text(501, 387, "4. Step", size=19, bold=True, fill=PURPLE[1]),
              arrow("M382 362H320V270H222", width=4), text(312, 350, "again", size=19, anchor="end"),
              arrow("M140 322V382", width=4), text(128, 358, "false", size=20, bold=True, mono=True, fill=RED[1], anchor="end"),
              box(30, 390, 220, 58, ("#f1f5f9", LINE), rx=12), text(140, 427, "Next line", size=22, bold=True)]
    draw("js-for-flow.svg", alt["flow"], parts)

    parts = title("Three ways to count")
    for k, (col, name, code, nums) in enumerate([(BLUE, "Up", ("let i = 1", "i <= 5", "i++"), "12345"), (RED, "Down", ("let i = 5", "i >= 1", "i--"), "54321"),
                                                 (GREEN, "In steps", ("let i = 0", "i < 9", "i += 2"), "02468")]):
        y = 60 + k * 136
        parts += [box(20, y, 600, 126, col, rx=12), text(38, y + 38, name, size=23, bold=True, anchor="start", fill=col[1]),
                  *code_panel(160, y + 12, 446, 42, [for_line(*code)], size=21, pad=9)]
        for n, d in enumerate(nums):
            x = 90 + n * 115
            parts += [f'<circle cx="{x}" cy="{y + 90}" r="24" fill="#ffffff" stroke="{col[1]}" stroke-width="3"/>', text(x, y + 98, d, size=24, bold=True)]
            if n:
                parts.append(arrow(f"M{x - 87} {y + 90}H{x - 33}", color=col[1], width=3))
    draw("js-counting.svg", alt["counting"], parts)

    parts = title("Trace table: adding 1 to 4")
    parts += code_panel(20, 66, 280, 176, [kw("let", "total", "0"), [("for ", "#c4b5fd"), ("(", PUN), ("i", FN), (" from 1 to 4", COM), (") {", PUN)],
                                           [("  total ", C_TEXT), ("+= ", PUN), ("i", FN), (";", PUN)], [("}", PUN)], log([("total", C_TEXT)])], size=18, pad=18)
    parts += [*card(20, 262, 280, 96, AMBER, "total += i;", ["old total + i"], True), *card(20, 374, 280, 76, GREEN, "Console: 10", [])]
    for x, w, head, col in [(324, 110, "i", BLUE), (434, 186, "total", GREEN)]:
        parts += [f'<rect x="{x}" y="66" width="{w}" height="54" fill="{col[1]}" stroke="{LINE}" stroke-width="2"/>', text(x + w / 2, 102, head, size=23, bold=True, mono=True, fill="#ffffff")]
        for n, v in enumerate(["start", "1", "2", "3", "4"] if head == "i" else ["0", "0 + 1 = 1", "1 + 2 = 3", "3 + 3 = 6", "6 + 4 = 10"]):
            y = 120 + n * 66
            parts += [f'<rect x="{x}" y="{y}" width="{w}" height="66" fill="{"#ffffff" if n % 2 else "#f1f5f9"}" stroke="{LINE}" stroke-width="2"/>', text(x + w / 2, y + 41, v, size=22, bold=bool(n))]
    draw("js-trace-total.svg", alt["trace"], parts)

    parts = title("How a while loop runs")
    parts += [box(30, 62, 250, 54, BLUE, rx=12), text(155, 97, "let coins = 0;", size=21, bold=True, mono=True),
              arrow("M155 118V142", width=4), *diamond(155, 210, 290, 126, ["coins < 10 ?"], 22),
              arrow("M302 210H366", width=4), text(334, 196, "true", size=20, bold=True, mono=True, fill=GREEN[1]),
              *card(374, 160, 246, 104, GREEN, "coins += 4;", ["the update"], True),
              arrow("M497 264V304H234V252", width=4), text(372, 330, "ask again", size=20),
              arrow("M155 275V322", width=4), text(142, 306, "false", size=20, bold=True, mono=True, fill=RED[1], anchor="end"),
              box(30, 330, 250, 50, ("#f1f5f9", LINE), rx=12), text(155, 363, "Loop ends", size=21, bold=True)]
    for n, v in enumerate(["0", "4", "8", "12"]):
        x = 210 + n * 100
        parts += [box(x - 34, 402, 68, 54, RED if n == 3 else GREEN, rx=10), text(x, 438, v, size=24, bold=True)]
        if n:
            parts.append(arrow(f"M{x - 64} 429H{x - 42}", width=3))
    parts += [text(100, 437, "coins:", size=22, bold=True, mono=True), text(582, 437, "stop", size=20, bold=True, fill=RED[1])]
    draw("js-while-flow.svg", alt["while"], parts)

    parts = title("A loop with an if inside")
    parts += [text(320, 78, "The loop counts 1 to 6", size=21, bold=True, fill=BLUE[1]), box(140, 176, 360, 62, AMBER, rx=12), text(320, 215, "i % 2 === 0 ?", size=24, bold=True, mono=True)]
    for n in range(6):
        x, even = 70 + n * 100, n % 2
        parts += [box(x - 32, 92, 64, 52, BLUE, rx=10), text(x, 127, str(n + 1), size=25, bold=True)]
    parts += [arrow("M320 146V170", width=4), arrow("M210 240V282", width=4), arrow("M430 240V282", width=4),
              text(196, 268, "true", size=20, bold=True, mono=True, fill=GREEN[1], anchor="end"), text(446, 268, "false", size=20, bold=True, mono=True, fill=RED[1], anchor="start"),
              box(20, 290, 290, 128, GREEN, rx=12), text(165, 326, "Shown", size=22, bold=True, fill=GREEN[1]), text(165, 384, "2   4   6", size=32, bold=True),
              box(330, 290, 290, 128, RED, rx=12), text(475, 326, "Skipped", size=22, bold=True, fill=RED[1]), text(475, 384, "1   3   5", size=32, bold=True),
              note(454, "The if is checked again on every repeat.")]
    draw("js-loop-if.svg", alt["filter"], parts)

    parts = title("Endless loop or break?")
    parts += [box(20, 60, 290, 352, RED, rx=12), text(165, 96, "Endless loop", size=23, bold=True, fill=RED[1]),
              *code_panel(34, 112, 262, 142, [kw("let", "n", "1"), [("while ", "#c4b5fd"), ("(", PUN), ("n > 0", "#fcd34d"), (") {", PUN)], [("  n++", STR), (";", PUN)], [("}", PUN)]], size=20, pad=14),
              text(165, 294, "1, 2, 3, 4, 5 ...", size=24, bold=True), text(165, 336, "n > 0 is always true,", size=20), text(165, 364, "so it never ends.", size=20),
              box(330, 60, 290, 352, GREEN, rx=12), text(475, 96, "break", size=23, bold=True, fill=GREEN[1], mono=True),
              *code_panel(344, 112, 262, 142, [[("if ", "#c4b5fd"), ("(", PUN), ("i === 4", "#fcd34d"), (") {", PUN)], [("  break", "#c4b5fd"), (";", PUN)], [("}", PUN)], log([("i", FN)])], size=20, pad=14),
              text(475, 294, "1, 2, 3, stop", size=24, bold=True), text(475, 336, "When i is 4, break", size=20), text(475, 364, "ends the loop.", size=20),
              note(450, "Every loop needs a way to end.")]
    draw("js-endless-break.svg", alt["break"], parts)


VIO = "#c4b5fd"    # words such as function, return and const


def fn_line(name, params=""):
    """function name(params) { as coloured pieces."""
    return [("function ", VIO), (name, FN), ("(", PUN), *([(params, C_TEXT)] if params else []), (") {", PUN)]


def section_5(alt):
    end = [("}", PUN)]
    parts = title("A function is a named recipe")
    parts += [text(155, 82, "A recipe", size=22, bold=True, fill=AMBER[1]), text(465, 82, "A function", size=22, bold=True, fill=BLUE[1]),
              box(20, 96, 270, 200, AMBER, rx=12), text(155, 134, "Pancakes", size=25, bold=True),
              *[text(60, 178 + n * 38, t, size=22, anchor="start") for n, t in enumerate(["1. Mix", "2. Pour", "3. Flip"])],
              *code_panel(310, 96, 310, 200, [fn_line("greet"), [("  ", PUN), *log([('"Hello!"', STR)])], [("  ", PUN), *log([('"Welcome."', STR)])], end], size=18, pad=16),
              *card(20, 316, 270, 96, AMBER, "The name", ["Pancakes"]), *card(310, 316, 310, 96, BLUE, "The name", ["greet"]),
              note(454, "Write it once. Use its name when you need it.")]
    draw("js-function-recipe.svg", alt["recipe"], parts)

    parts = title("What happens when you call a function")
    parts += code_panel(20, 62, 330, 218, [fn_line("cheer"), [("  ", PUN), *log([('"Go team!"', STR)])], end, [], [("cheer", FN), ("();", PUN)], log([('"Done"', STR)])], size=19, pad=16)
    parts += [arrow("M352 206H386V96H358", width=4), *console_box(410, 62, 210, [("Go team!", INK), ("Done", INK)], size=20)]
    for n, (col, head, more) in enumerate([(BLUE, "1. Read", "Remember cheer,"), (AMBER, "2. Call", "cheer(); jumps"), (GREEN, "3. Run", "The code in { }"), (PURPLE, "4. Go back", "Carry on with")]):
        x = 20 + (n % 2) * 310
        y = 296 + (n // 2) * 84
        tail = ["but do not run it", "to the function", "shows Go team!", "the next line"][n]
        parts += [box(x, y, 290, 76, col, rx=12), text(x + 14, y + 45, head, size=20, bold=True, anchor="start", fill=col[1]),
                  text(x + 128, y + 33, more, size=18, anchor="start"), text(x + 128, y + 58, tail, size=18, anchor="start")]
    draw("js-function-call.svg", alt["call"], parts)

    parts = title("Parameters and arguments")
    line, cx = mono(320 - 6.5 * 18, 108, [("greet", FN), ("(", PUN), ('"Ada"', STR), (");", PUN)], 30)
    line2, cy = mono(320 - 11 * 16.2, 262, fn_line("greet", "name"), 27)
    parts += ['<rect x="150" y="66" width="340" height="66" rx="12" fill="#0b1220"/>', line, '<rect x="80" y="222" width="480" height="62" rx="12" fill="#0b1220"/>', line2,
              arrow(f"M{cx(8):.0f} 136V176H{cy(16.5):.0f}V216", color=GREEN[1], width=5), text(500, 106, "argument", size=21, bold=True, anchor="start", fill=GREEN[1]),
              text(320, 166, "the value goes in", size=19, anchor="end"), text(cy(16.5), 314, "parameter", size=21, bold=True, fill=BLUE[1]),
              arrow("M200 290V332", width=4), *console_box(40, 338, 260, [("Hi, Ada!", INK)], size=21),
              box(330, 338, 290, 90, GREEN, rx=12), text(475, 374, 'Send "Sam" and it', size=20), text(475, 404, "shows Hi, Sam!", size=20),
              note(462, "One function, many values.")]
    draw("js-parameters.svg", alt["params"], parts)

    parts = title("Input, process, output")
    parts += [text(90, 84, "Input", size=22, bold=True, fill=BLUE[1]), text(320, 84, "Process", size=22, bold=True, fill=AMBER[1]), text(550, 84, "Output", size=22, bold=True, fill=GREEN[1]),
              box(40, 104, 100, 64, BLUE, rx=12), text(90, 146, "2", size=30, bold=True, mono=True), box(40, 192, 100, 64, BLUE, rx=12), text(90, 234, "3", size=30, bold=True, mono=True),
              arrow("M144 136H202", width=5), arrow("M144 224H202", width=5),
              box(212, 100, 216, 160, AMBER, rx=16), text(320, 148, "add(a, b)", size=25, bold=True, mono=True), text(320, 196, "2 + 3", size=26, bold=True, mono=True), text(320, 236, "a is 2, b is 3", size=19),
              arrow("M432 180H490", width=5), text(462, 164, "return", size=18, bold=True), box(500, 146, 100, 68, GREEN, rx=12), text(550, 191, "5", size=32, bold=True, mono=True)]
    panel(parts, 284, [[("return ", VIO), ("a + b", C_TEXT), (";", PUN)], [("let ", VIO), ("sum", C_TEXT), (" = ", PUN), ("add", FN), ("(", PUN), ("2", NUM), (", ", PUN), ("3", NUM), (");", PUN)]], 24)
    parts += [note(420, "return sends the answer back."), note(452, "Now sum holds 5.", GREEN)]
    draw("js-return.svg", alt["return"], parts)

    parts = title("One function, many calls")
    parts += code_panel(170, 60, 300, 118, [fn_line("area", "w, h"), [("  return ", VIO), ("w * h", C_TEXT), (";", PUN)], end], size=20, pad=14)
    for n, (a, b) in enumerate([("area(2, 3)", "6"), ("area(4, 5)", "20"), ("area(10, 2)", "20")]):
        x = 116 + n * 204
        col = [BLUE, AMBER, PURPLE][n]
        parts += [arrow(f"M{[230, 320, 410][n]} 182L{x} 224", width=4), box(x - 96, 232, 192, 60, col, rx=12), text(x, 270, a, size=22, bold=True, mono=True),
                  arrow(f"M{x} 296V326", width=4), box(x - 50, 334, 100, 60, GREEN, rx=12), text(x, 374, b, size=28, bold=True, mono=True)]
    parts.append(note(440, "Fix the function once and every call is fixed."))
    draw("js-function-reuse.svg", alt["reuse"], parts)

    parts = title("A local variable stays inside")
    parts += [box(20, 60, 600, 200, GREEN, rx=14), text(40, 94, "Inside the function", size=22, bold=True, anchor="start", fill=GREEN[1]),
              *code_panel(40, 108, 350, 138, [fn_line("bill", "price"), [("  let ", VIO), ("tax", C_TEXT), (" = ", PUN), ("2", NUM), (";", PUN)], [("  return ", VIO), ("price + tax", C_TEXT), (";", PUN)], end], size=20, pad=11),
              text(505, 168, "tax works here", size=22, bold=True), text(505, 206, "✓", size=34, bold=True, fill=GREEN[1]),
              box(20, 278, 600, 132, RED, rx=14), text(40, 312, "Outside the function", size=22, bold=True, anchor="start", fill=RED[1]),
              *code_panel(40, 328, 270, 58, [log([("tax", C_TEXT)])], size=21, pad=16), text(470, 346, "ReferenceError:", size=21, bold=True, fill=RED[1]), text(470, 376, "tax is not defined", size=21),
              note(450, "Use return to send a value out.")]
    draw("js-local-variable.svg", alt["local"], parts)

    parts = title("Built-in tools")
    for n, (col, code, res, why) in enumerate([(BLUE, "Math.round(3.7)", "4", "the nearest"), (AMBER, "Math.floor(3.7)", "3", "always down"), (PURPLE, "Math.max(4, 9)", "9", "the largest"),
                                               (GREEN, '"cat".toUpperCase()', "CAT", "capitals"), (("#f1f5f9", LINE), '"cat".length', "3", "no brackets")]):
        y = 58 + n * 76
        parts += [box(20, y, 300, 64, col, rx=12), text(170, y + 40, code, size=21, bold=True, mono=True), arrow(f"M326 {y + 32}H372", width=5),
                  box(382, y, 86, 64, ("#ffffff", LINE), rx=12), text(425, y + 42, res, size=26, bold=True, mono=True), text(484, y + 40, why, size=20, bold=True, anchor="start", fill=col[1])]
    parts.append(note(460, "JavaScript made these for you."))
    draw("js-built-in.svg", alt["builtin"], parts)

    parts = title("Two ways to write the same function")
    parts += [text(320, 78, "Normal function", size=22, bold=True, fill=BLUE[1]), *code_panel(150, 90, 340, 124, [fn_line("double", "n"), [("  return ", VIO), ("n * 2", C_TEXT), (";", PUN)], end], size=21, pad=14),
              text(320, 252, "Arrow function", size=22, bold=True, fill=GREEN[1])]
    line, cx = mono(320 - 14 * 16.2, 304, [("const ", VIO), ("double", FN), (" = ", PUN), ("(n)", C_TEXT), (" => ", "#fcd34d"), ("n * 2", C_TEXT), (";", PUN)], 27)
    parts += ['<rect x="60" y="264" width="520" height="60" rx="12" fill="#0b1220"/>', line]
    for k, x, col, t in [(16, 210, BLUE, "n goes in"), (24, 460, AMBER, "n * 2 comes out")]:
        parts += [arrow(f"M{x} 366L{cx(k):.0f} 332", color=col[1], width=4), box(x - 110, 370, 220, 48, col, rx=12), text(x, 401, t, size=21, bold=True)]
    parts.append(note(454, "Both give 8 for double(4)."))
    draw("js-arrow-function.svg", alt["arrow"], parts)


def cells(x, y, w, items, cols=None, h=66, size=24, index=True, gap=0):
    """An array as a row of boxes, with the index under each one."""
    out = []
    for n, v in enumerate(items):
        bx = x + n * (w + gap)
        out += [box(bx, y, w, h, (cols or [BLUE] * len(items))[n], rx=6), text(bx + w / 2, y + h / 2 + 9, v, size=size, bold=True, mono=True)]
        if index:
            out.append(text(bx + w / 2, y + h + 26, str(n), size=21, bold=True, fill=PURPLE[1], mono=True))
    return out


def dark(x, y, w, pieces, size=21, h=48):
    """One line of code, centred in a dark box."""
    n = sum(len(t) for t, _ in pieces)
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#0b1220"/>', mono(x + w / 2 - n * size * 0.3, y + h / 2 + size * 0.35, pieces, size)[0]]


def section_6(alt):
    team = ['"Jo"', '"Al"', '"Di"']
    white = ("#ffffff", LINE)
    sq = lambda name, i: [(name, C_TEXT), ("[", PUN), (i, NUM), ("]", PUN)]
    call = lambda name, fn, *arg: [(name, C_TEXT), (".", PUN), (fn, FN), ("(", PUN), *arg, (")", PUN)]

    parts = title("An array is a numbered list")
    parts += [text(320, 88, "pets", size=26, bold=True, mono=True, fill=BLUE[1]), *cells(110, 106, 140, ['"cat"', '"dog"', '"fish"'], [BLUE, AMBER, GREEN], h=90, size=27, index=False)]
    for n in range(3):
        parts.append(text(180 + n * 140, 234, str(n), size=30, bold=True, fill=PURPLE[1], mono=True))
    parts += [text(96, 232, "index", size=21, bold=True, anchor="end", fill=PURPLE[1]), text(96, 158, "items", size=21, bold=True, anchor="end", fill=BLUE[1])]
    for n, (i, v, col) in enumerate([("0", '"cat"', BLUE), ("2", '"fish"', GREEN)]):
        y = 268 + n * 76
        parts += [*dark(110, y, 190, sq("pets", i), 25, 60), arrow(f"M310 {y + 30}H366", width=5), box(380, y, 150, 60, col, rx=12), text(455, y + 40, v, size=26, bold=True, mono=True)]
    parts.append(note(456, "Counting starts at 0, not 1."))
    draw("js-array-index.svg", alt["index"], parts)

    parts = title("Length and last index")
    parts += [*cells(80, 70, 120, team, [BLUE, BLUE, GREEN], h=76, size=26),
              '<rect x="440" y="70" width="120" height="76" rx="6" fill="#ffffff" stroke="#b91c1c" stroke-width="3" stroke-dasharray="9 7"/>', text(500, 116, "nothing", size=21, fill=ERR), text(500, 172, "3", size=21, bold=True, fill=ERR, mono=True)]
    for n, (code, res, why, col) in enumerate([([("team.length", C_TEXT)], "3", "three items", BLUE), (sq("team", "2"), '"Di"', "last index: 3 - 1", GREEN), (sq("team", "3"), "undefined", "no item there", RED)]):
        y = 204 + n * 74
        parts += [*dark(20, y, 190, code, 22, 58), arrow(f"M218 {y + 29}H258", width=5), box(270, y, 150, 58, col, rx=12), text(345, y + 38, res, size=23, bold=True, mono=True), text(436, y + 37, why, size=21, anchor="start")]
    parts.append(note(456, "The last index is one less than the length."))
    draw("js-array-last.svg", alt["last"], parts)

    parts = title("Changing one item")
    parts += [text(100, 122, "Before", size=23, bold=True), *cells(180, 78, 150, ['"cat"', '"dog"'], [BLUE, AMBER], h=74, size=26),
              *dark(150, 206, 340, [*sq("pets", "1"), (" = ", PUN), ('"hen"', STR), (";", PUN)], 25, 62), arrow("M405 272V306", width=5),
              text(100, 362, "After", size=23, bold=True), *cells(180, 316, 150, ['"cat"', '"hen"'], [BLUE, GREEN], h=74, size=26),
              note(456, "Only the item at index 1 changes.")]
    draw("js-array-change.svg", alt["change"], parts)

    parts = title("push adds, pop removes")
    for n, (y, items, cols) in enumerate([(62, ['"map"', '"key"'], [BLUE] * 2), (198, ['"map"', '"key"', '"pen"'], [BLUE, BLUE, GREEN]), (334, ['"map"', '"key"'], [BLUE] * 2)]):
        parts += [text(92, y + 42, "bag", size=23, bold=True, mono=True), *cells(140, y, 120, items, cols, h=62, size=23, index=False)]
    parts += [*dark(352, 144, 268, [*call("bag", "push", ('"pen"', STR)), (";", PUN)], 21, 44), arrow("M320 134V188", width=5),
              *dark(410, 282, 210, [*call("bag", "pop"), (";", PUN)], 21, 44), arrow("M320 294V324", width=5),
              box(474, 346, 146, 54, GREEN, rx=12), text(547, 380, '"pen"', size=23, bold=True, mono=True), arrow("M515 328V340", width=4), text(547, 424, "given back", size=19),
              note(460, "Both work at the end of the array.")]
    draw("js-push-pop.svg", alt["pushpop"], parts)

    parts = title("Two ways to loop")
    for y, head, code, vals, col, sub in [(58, "for...of gives the items", [("for ", VIO), ("(", PUN), ("let ", VIO), ("name", C_TEXT), (" of ", VIO), ("team", C_TEXT), (")", PUN)], team, GREEN, "name is"),
                                          (256, "for with i gives the indexes", [("for ", VIO), ("(", PUN), ("let ", VIO), ("i", C_TEXT), (" = ", PUN), ("0", NUM), ("; i < n; i++)", PUN)], ["0", "1", "2"], PURPLE, "i is")]:
        parts += [box(20, y, 600, 178, col, rx=14), text(320, y + 34, head, size=23, bold=True, fill=col[1]), *dark(70, y + 48, 500, code, 22, 48), text(130, y + 144, sub, size=22, bold=True, anchor="end")]
        for n, v in enumerate(vals):
            x = 150 + n * 150
            parts += [box(x, y + 110, 104, 54, white, rx=10), text(x + 52, y + 145, v, size=24, bold=True, mono=True)]
            if n:
                parts.append(arrow(f"M{x - 42} {y + 137}H{x - 8}", width=4))
    parts.append(note(464, "With i, use team[i] to get each item."))
    draw("js-array-loop.svg", alt["loop"], parts)

    parts = title("Finding things in an array")
    parts += [text(120, 104, "team", size=24, bold=True, mono=True), *cells(170, 62, 120, team, h=66)]
    for k, (y, head, fn, rows, col) in enumerate([(172, "Is it there?", "includes", [('"Di"', "true"), ('"Bo"', "false")], GREEN), (312, "Where is it?", "indexOf", [('"Di"', "2"), ('"Bo"', "-1")], AMBER)]):
        parts += [box(20, y, 600, 130, col, rx=14), text(100, y + 60, head.rsplit(" ", 1)[0], size=22, bold=True, fill=col[1]), text(100, y + 88, head.rsplit(" ", 1)[1], size=22, bold=True, fill=col[1])]
        for n, (a, b) in enumerate(rows):
            r = y + 14 + n * 54
            parts += [*dark(180, r, 280, call("team", fn, (a, STR)), 21, 46), arrow(f"M466 {r + 23}H498", width=4), box(510, r, 96, 46, white, rx=10), text(558, r + 31, b, size=22, bold=True, mono=True)]
    parts.append(note(466, "-1 means: not in the array."))
    draw("js-array-find.svg", alt["find"], parts)

    parts = title("Trace table: the highest number")
    parts += cells(160, 56, 80, ["6", "9", "4", "12"], h=48, index=False)
    x = 40
    for w, head, vals, col in [(110, "n", ["start", "6", "9", "4", "12"], BLUE), (280, "n > high?", ["", "6 > 6 false", "9 > 6 true", "4 > 9 false", "12 > 9 true"], AMBER), (170, "high", ["6", "6", "9", "9", "12"], GREEN)]:
        parts += [f'<rect x="{x}" y="122" width="{w}" height="50" fill="{col[1]}" stroke="{LINE}" stroke-width="2"/>', text(x + w / 2, 156, head, size=23, bold=True, mono=True, fill="#ffffff")]
        for n, v in enumerate(vals):
            y = 172 + n * 52
            hit = n in (2, 4)
            parts += [f'<rect x="{x}" y="{y}" width="{w}" height="52" fill="{GREEN[0] if hit else "#ffffff"}" stroke="{LINE}" stroke-width="2"/>', text(x + w / 2, y + 35, v, size=22, bold=hit or head == "high")]
        x += w
    parts.append(note(464, "high changes only when n is bigger."))
    draw("js-highest-trace.svg", alt["highest"], parts)

    parts = title("Finding the average")
    for n, (v, col) in enumerate([(6, BLUE), (9, AMBER), (3, PURPLE)]):
        x = 60 + n * 90
        parts += [box(x, 290 - v * 22, 70, v * 22, col, rx=6), text(x + 35, 320, str(v), size=25, bold=True)]
    parts += ['<path d="M44 158H326" stroke="#b91c1c" stroke-width="4" stroke-dasharray="10 7"/>', text(334, 165, "6", size=25, bold=True, fill=ERR, anchor="start"),
              *card(376, 66, 244, 100, BLUE, "1. Add them up", ["6 + 9 + 3 = 18"]), arrow("M498 170V192", width=4), *card(376, 200, 244, 100, GREEN, "2. Divide by 3 items", ["18 / 3 = 6"]),
              *dark(60, 346, 520, [("let ", VIO), ("avg", C_TEXT), (" = ", PUN), ("total", C_TEXT), (" / ", PUN), ("nums.length", C_TEXT), (";", PUN)], 24, 60),
              note(450, "Divide after the loop, when the total is complete.")]
    draw("js-average.svg", alt["average"], parts)

    parts = title("join makes one string")
    parts += [text(320, 76, "An array of three items", size=21), *cells(110, 90, 120, team, [BLUE, AMBER, PURPLE], h=66, size=25, index=False, gap=30),
              arrow("M320 162V186", width=5), *dark(150, 194, 340, call("team", "join", ('" + "', STR)), 24, 58), arrow("M320 256V280", width=5),
              box(110, 290, 420, 74, GREEN, rx=12), text(320, 337, '"Jo + Al + Di"', size=30, bold=True, mono=True), text(320, 396, "One string", size=21),
              note(448, "The separator goes only between the items.")]
    draw("js-array-join.svg", alt["join"], parts)

    parts = title("Why numbers sort strangely")
    parts += [text(196, 96, "nums", size=24, bold=True, mono=True), *cells(240, 60, 90, ["10", "9", "2"], [white] * 3, h=54, index=False)]
    for y, code, res, why, col in [(132, [("nums", C_TEXT), (".", PUN), ("sort", FN), ("()", PUN)], ["10", "2", "9"], 'As text: "1" comes before "2" and "9".', RED),
                                   (284, [("nums", C_TEXT), (".", PUN), ("sort", FN), ("((a, b) ", PUN), ("=> ", "#fcd34d"), ("a - b", C_TEXT), (")", PUN)], ["2", "9", "10"], "As numbers: smallest first.", GREEN)]:
        parts += [box(20, y, 600, 140, col, rx=14), *dark(36, y + 16, 336, code, 19, 52), arrow(f"M378 {y + 42}H404", width=4), *cells(414, y + 16, 64, res, [white] * 3, h=52, size=22, index=False),
                  text(320, y + 112, why, size=22, bold=True, fill=col[1])]
    parts.append(note(460, "For numbers, always give sort a compare function."))
    draw("js-array-sort.svg", alt["sort"], parts)


def section_7(alt):
    white = ("#ffffff", LINE)
    find = lambda sel: [("document", C_TEXT), (".", PUN), ("querySelector", FN), ("(", PUN), (sel, STR), (")", PUN)]
    red = ("#b91c1c", "#7f1d1d")

    def node(x, y, name, col, w=130, h=56):
        return [box(x - w / 2, y, w, h, col, rx=12), text(x, y + 37, name, size=25, bold=True, mono=True)]

    def shown(x, y, w, h, label, hot=False):
        """A box as the page shows it: plain, or with the class hot."""
        return [box(x, y, w, h, red if hot else white, rx=8), text(x + w / 2, y + h / 2 + 8, label, size=22, bold=True, fill="#ffffff" if hot else INK)]

    parts = title("The page as a tree")
    parts += [text(152, 100, "document", size=23, bold=True, mono=True, fill=PURPLE[1]), arrow("M214 93H246", color=PURPLE[1], width=4), *node(320, 66, "body", GREY),
              arrow("M320 124V146M190 176V146H450V176", head=False), *node(190, 176, "h1", BLUE), *node(450, 176, "ul", AMBER),
              arrow("M450 234V256M370 286V256H530V286", head=False), *node(370, 286, "li", GREEN, 120), *node(530, 286, "li", GREEN, 120),
              text(536, 212, "parent", size=21, bold=True, anchor="start", fill=AMBER[1]), text(450, 376, "children of ul", size=21, bold=True, fill=GREEN[1]),
              note(428, "body is the parent of h1 and ul."), note(460, "ul is the parent of two li elements.")]
    draw("js-dom-tree.svg", alt["tree"], parts)

    parts = title("Three kinds of selector")
    for n, (sel, what, tag, col) in enumerate([('"h1"', "no sign: a tag", "<h1>Shop</h1>", BLUE), ('"#hi"', "# means an id", '<p id="hi">Hello!</p>', PURPLE), ('".hot"', ". means a class", '<p class="hot">Big sale</p>', RED)]):
        y = 64 + n * 124
        parts += [box(20, y, 600, 110, col, rx=14), *dark(36, y + 14, 130, [(sel, STR)], 25, 50), text(36, y + 94, what, size=20, bold=True, anchor="start", fill=col[1]),
                  arrow(f"M176 {y + 39}H212", width=5), box(222, y + 14, 384, 50, white, rx=8), text(414, y + 46, tag.replace("&", "&amp;"), size=21, mono=True)]
    parts.append(note(460, "querySelector uses the same selectors as CSS."))
    draw("js-query-selector.svg", alt["select"], parts)

    parts = title("The first match, or null")
    parts += [box(20, 62, 250, 176, white, rx=10), text(145, 94, "The page", size=20, bold=True, fill=LINE),
              box(40, 108, 210, 52, GREEN, rx=8), text(145, 142, "li: Ant", size=22, bold=True), box(40, 172, 210, 52, white, rx=8), text(145, 206, "li: Bee", size=22),
              arrow("M390 134H262", color=GREEN[1], width=5), text(400, 128, "first match", size=22, bold=True, anchor="start", fill=GREEN[1]), text(400, 156, "it stops here", size=20, anchor="start")]
    for y, sel, res, col in [(262, '"li"', "li: Ant", GREEN), (344, '"#no"', "null", RED)]:
        parts += [*dark(20, y, 390, find(sel), 21, 62), arrow(f"M418 {y + 31}H456", width=5), box(468, y, 152, 62, col, rx=12), text(544, y + 40, res, size=24, bold=True, mono=res == "null")]
    parts.append(note(456, "null means: nothing on the page matches."))
    draw("js-query-null.svg", alt["null"], parts)

    parts = title("Changing the text of an element")
    for x, head, words, col in [(20, "Before", "Old title", BLUE), (340, "After", "New title", GREEN)]:
        win, top = browser(x, 66, 280, 210, tab="My page", url="index.html")
        parts += [*win, box(x + 26, top + 28, 228, 62, col, rx=8), text(x + 140, top + 69, words, size=30, bold=True)]
    parts += [text(160, 304, "Before", size=22, bold=True, fill=BLUE[1]), text(480, 304, "After", size=22, bold=True, fill=GREEN[1]),
              *dark(60, 326, 520, [("title", C_TEXT), (".", PUN), ("textContent", FN), (" = ", PUN), ('"New title"', STR), (";", PUN)], 24, 64),
              note(424, "The page in the browser changes."), note(458, "The file index.html does not.")]
    draw("js-text-content.svg", alt["text"], parts)

    parts = title("CSS names in JavaScript")
    parts += [text(160, 88, "In CSS", size=23, bold=True, fill=BLUE[1]), text(480, 88, "In JavaScript", size=23, bold=True, fill=AMBER[1])]
    for n, (a, b) in enumerate([("font-size", "fontSize"), ("background-color", "backgroundColor"), ("border-radius", "borderRadius")]):
        y = 104 + n * 82
        parts += [box(20, y, 270, 64, BLUE, rx=12), text(155, y + 41, a, size=24, bold=True, mono=True), arrow(f"M298 {y + 32}H336", width=5), box(350, y, 270, 64, AMBER, rx=12), text(485, y + 41, b, size=24, bold=True, mono=True)]
    parts += [*dark(70, 362, 500, [("title", C_TEXT), (".", PUN), ("style", FN), (".", PUN), ("fontSize", FN), (" = ", PUN), ('"40px"', STR), (";", PUN)], 24, 60), note(460, "No dash. The next letter is a capital.")]
    draw("js-style-names.svg", alt["style"], parts)

    parts = title("Classes switch styles on and off")
    parts += [*code_panel(135, 60, 370, 128, [[(".hot", FN), (" {", PUN)], [("  background-color", C_TEXT), (": ", PUN), ("#b91c1c", NUM), (";", PUN)], [("  color", C_TEXT), (": ", PUN), ("white", NUM), ("; }", PUN)]], size=19, pad=18)]
    for y, fn, a, b in [(212, "add", False, True), (322, "remove", True, False)]:
        parts += [*shown(20, y + 34, 104, 56, "Box", a), arrow(f"M132 {y + 62}H500", width=5), *dark(144, y, 344, [("box", C_TEXT), (".", PUN), ("classList", FN), (".", PUN), (fn, FN), ("(", PUN), ('"hot"', STR), (")", PUN)], 19, 48), *shown(516, y + 34, 104, 56, "Box", b)]
    parts.append(note(460, "One class can change many styles at once."))
    draw("js-class-list.svg", alt["classes"], parts)

    parts = title("toggle works like a light switch")
    parts += [*dark(120, 62, 400, [("box", C_TEXT), (".", PUN), ("classList", FN), (".", PUN), ("toggle", FN), ("(", PUN), ('"hot"', STR), (")", PUN)], 21, 56)]
    for n, (head, hot, sub) in enumerate([("Start", False, "no class"), ("After toggle 1", True, 'class "hot"'), ("After toggle 2", False, "no class")]):
        x = 20 + n * 220
        parts += [text(x + 80, 176, head, size=22, bold=True), *shown(x, 194, 160, 100, "Box", hot), text(x + 80, 330, sub, size=21)]
        if n:
            parts.append(arrow(f"M{x - 54} 244H{x - 8}", width=5))
    parts += [note(396, "Missing? toggle adds it."), note(430, "There already? toggle removes it.")]
    draw("js-class-toggle.svg", alt["toggle"], parts)

    parts = title("Making a new element")
    rows = [("1. Create", [("document", C_TEXT), (".", PUN), ("createElement", FN), ("(", PUN), ('"li"', STR), (")", PUN)], BLUE), ("2. Give it text", [("item", C_TEXT), (".", PUN), ("textContent", FN), (" = ", PUN), ('"Eggs"', STR), (";", PUN)], AMBER), ("3. Append", [("list", C_TEXT), (".", PUN), ("append", FN), ("(item);", PUN)], GREEN)]
    for n, (head, code, col) in enumerate(rows):
        y = 58 + n * 120
        parts += [box(20, y, 400, 108, col, rx=14), text(36, y + 34, head, size=22, bold=True, anchor="start", fill=col[1]), *dark(34, y + 46, 372, code, 19, 48)]
    parts += [box(476, 92, 110, 48, white, rx=8), text(531, 172, "empty li", size=20), arrow("M426 114H466", width=4),
              box(476, 206, 110, 48, white, rx=8), text(531, 239, "Eggs", size=22, bold=True), text(531, 282, "not on the page", size=19), arrow("M426 230H466", width=4),
              box(466, 302, 154, 114, white, rx=8), text(484, 334, "ul", size=19, anchor="start", fill=LINE, mono=True), text(484, 364, "• Milk", size=22, anchor="start"), box(478, 374, 130, 36, GREEN, rx=6), text(484, 400, "• Eggs", size=22, bold=True, anchor="start"), arrow("M426 352H458", width=4),
              note(460, "It is on the page only after step 3.")]
    draw("js-create-append.svg", alt["create"], parts)

    parts = title("From an array to the page")
    parts += [text(70, 100, "pets", size=24, bold=True, mono=True), *cells(120, 62, 140, ['"cat"', '"dog"', '"hen"'], [BLUE, AMBER, GREEN], h=60, index=False), arrow("M320 130V160", width=5),
              box(20, 170, 350, 224, PURPLE, rx=14), text(195, 206, "The loop: 3 turns", size=22, bold=True, fill=PURPLE[1])]
    for n, line in enumerate(["1. Create an li", "2. Give it text", "3. Append it"]):
        parts += [box(44, 222 + n * 56, 302, 46, white, rx=8), text(60, 253 + n * 56, line, size=22, anchor="start")]
    parts += [arrow("M378 282H412", width=5)]
    win, top = browser(422, 170, 198, 224, tab="Pets", url="index.html")
    parts += win
    for n, (v, col) in enumerate([("cat", BLUE), ("dog", AMBER), ("hen", GREEN)]):
        parts += [box(442, top + 8 + n * 42, 158, 36, col, rx=6), text(456, top + 34 + n * 42, "• " + v, size=22, bold=True, anchor="start")]
    parts.append(note(450, "Each turn makes a new li."))
    draw("js-append-loop.svg", alt["append"], parts)


def section_8(alt):
    white = ("#ffffff", LINE)
    listen = lambda fn: [('"click"', STR), (", ", PUN), *fn]

    def button(x, y, w, label, h=52):
        return [box(x, y, w, h, BLUE, rx=10), text(x + w / 2, y + h / 2 + 8, label, size=22, bold=True)]

    def field(x, y, w, words, h=52):
        """An input box with typed text and a cursor."""
        return [box(x, y, w, h, white, rx=6), text(x + 16, y + h / 2 + 8, words, size=24, anchor="start"), f'<path d="M{x + 20 + len(words) * 13.5} {y + 12}V{y + h - 12}" stroke="{INK}" stroke-width="2.5"/>']

    def pointer(x, y):
        return f'<path d="M{x} {y}v34l9-8 7 15 8-4-7-15h12z" fill="#ffffff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'

    parts = title("An event makes your code run")
    for x, head, col, lines in [(16, "1. Event", BLUE, ["Someone clicks", "the button."]), (226, "2. Listener", AMBER, ["It hears", "the click."]), (436, "3. Handler", GREEN, ["The function", "hi() runs."])]:
        parts += [box(x, 66, 188, 236, col, rx=14), text(x + 94, 102, head, size=24, bold=True, fill=col[1]), *[text(x + 94, 244 + k * 30, t, size=22) for k, t in enumerate(lines)]]
    parts += [*button(40, 134, 140, "Click me"), pointer(136, 166), *dark(240, 134, 160, [('"click"', STR)], 24, 56), *dark(450, 134, 160, [("hi", FN), ("() { }", PUN)], 24, 56),
              arrow("M206 162H222", width=5), arrow("M416 162H432", width=5),
              box(16, 330, 294, 82, GREY, rx=12), text(163, 364, "When the page loads:", size=21, bold=True), text(163, 394, "hi() waits", size=21),
              box(330, 330, 294, 82, GREEN, rx=12), text(477, 364, "At each click:", size=21, bold=True), text(477, 394, "hi() runs again", size=21), note(454, "You write the function. The event starts it.")]
    draw("js-event-flow.svg", alt["flow"], parts)

    parts = title("The three parts of a listener")
    size, cw = 28, 28 * 0.6
    code = [("btn", C_TEXT), (".", PUN), ("addEventListener", FN), ("(", PUN), ('"click"', STR), (", ", PUN), ("hi", NUM), (");", PUN)]
    x0 = 320 - 34 * cw / 2
    parts += [f'<rect x="16" y="72" width="608" height="76" rx="10" fill="#0b1220"/>', mono(x0, 120, code, size)[0]]
    for (a, n), bx, col, head, lines in [((0, 3), 16, BLUE, "btn", ["Which element", "should wait?"]), ((21, 7), 226, GREEN, '"click"', ["Which event", "should it wait for?"]), ((30, 2), 436, RED, "hi", ["Which function", "should run?"])]:
        m = x0 + (a + n / 2) * cw
        parts += [f'<path d="M{x0 + a * cw} 158H{x0 + (a + n) * cw}" stroke="{col[1]}" stroke-width="6"/>', arrow(f"M{m} 162V196H{bx + 94}V226", color=col[1]),
                  box(bx, 236, 188, 142, col, rx=14), text(bx + 94, 276, head, size=26, bold=True, mono=True, fill=col[1]), *[text(bx + 94, 318 + k * 30, t, size=20) for k, t in enumerate(lines)]]
    parts += [note(420, "The event name is in quote marks."), note(454, "The function name has no brackets.")]
    draw("js-add-listener.svg", alt["parts"], parts)

    parts = title("With or without brackets?")
    for y, fn, col, head, lines in [(62, [("hi", FN)], GREEN, "Right", ["The browser gets the name.", "hi runs at each click."]), (250, [("hi", FN), ("()", NUM)], RED, "Wrong", ["hi runs now, only once.", "A click does nothing."])]:
        parts += [box(20, y, 600, 174, col, rx=14), text(40, y + 38, head, size=25, bold=True, anchor="start", fill=col[1]), *dark(40, y + 58, 240, listen(fn), 26, 64),
                  arrow(f"M290 {y + 90}H322", width=5), *[text(334, y + 80 + k * 36, t, size=19, anchor="start", bold=k == 0) for k, t in enumerate(lines)]]
    parts.append(note(456, "Brackets mean: run it now."))
    draw("js-listener-brackets.svg", alt["brackets"], parts)

    parts = title("Where do you make the counter?")
    for x, head, col, code, shows in [(16, "Outside", GREEN, [[("let", FN), (" count = ", C_TEXT), ("0", NUM), (";", PUN)], [("function", FN), (" add() {", C_TEXT)], [("  count++;", C_TEXT)], [("}", PUN)]], "123"),
                                      (328, "Inside", RED, [[("function", FN), (" add() {", C_TEXT)], [("  let", FN), (" count = ", C_TEXT), ("0", NUM), (";", PUN)], [("  count++;", C_TEXT)], [("}", PUN)]], "111")]:
        parts += [box(x, 60, 296, 350, col, rx=14), text(x + 148, 96, head + " the function", size=23, bold=True, fill=col[1]), *code_panel(x + 14, 112, 268, 142, code, size=21, pad=12)]
        for k, v in enumerate(shows):
            cx = x + 22 + k * 86
            parts += [text(cx + 40, 288, f"Click {k + 1}", size=20), box(cx, 300, 80, 66, white, rx=8), text(cx + 40, 344, v, size=30, bold=True)]
        parts.append(text(x + 148, 396, "It keeps its value." if x == 16 else "It starts again at 0.", size=21, bold=True, fill=col[1]))
    parts.append(note(450, "Make the counter once, above the function."))
    draw("js-counter-button.svg", alt["counter"], parts)

    parts = title("From an input box to a number")
    parts += [text(110, 116, "On the page", size=21, bold=True), *field(20, 131, 180, "12", 60), arrow("M208 161H236", width=5),
              *dark(244, 76, 170, [("box", C_TEXT), (".", PUN), ("value", FN)], 22, 44), box(244, 130, 170, 62, AMBER, rx=10), text(329, 170, '"12"', size=28, bold=True, mono=True), text(329, 220, "a string", size=21, bold=True, fill=AMBER[1]),
              arrow("M422 160H450", width=5), *dark(458, 76, 164, [("Number", FN), ("( )", PUN)], 22, 44), box(458, 130, 164, 62, GREEN, rx=10), text(540, 170, "12", size=28, bold=True, mono=True), text(540, 220, "a number", size=21, bold=True, fill=GREEN[1])]
    for y, code, res, say, col in [(252, [('"12"', STR), (" + ", PUN), ("1", NUM)], '"121"', "joins", AMBER), (336, [("12", NUM), (" + ", PUN), ("1", NUM)], "13", "adds", GREEN)]:
        parts += [*dark(40, y, 220, code, 26, 66), arrow(f"M270 {y + 33}H310", width=5), box(320, y, 160, 66, col, rx=10), text(400, y + 43, res, size=28, bold=True, mono=True), text(500, y + 42, say, size=24, bold=True, anchor="start", fill=col[1])]
    parts.append(note(450, "Use Number() before you do maths."))
    draw("js-input-value.svg", alt["value"], parts)

    parts = title("Check the input in this order")
    for y, q, code, a in [(62, "1. Is the box empty?", [("text", C_TEXT), (" === ", PUN), ('""', STR)], "Type a number."), (206, "2. Is it NaN?", [("Number.isNaN", FN), ("(n)", PUN)], "Use digits.")]:
        parts += [box(20, y, 320, 108, BLUE, rx=14), text(180, y + 36, q, size=22, bold=True), *dark(40, y + 48, 280, code, 22, 48), arrow(f"M348 {y + 54}H416", color=RED[1], width=5), text(376, y + 36, "yes", size=21, bold=True, fill=RED[1]),
                  box(426, y + 14, 194, 80, RED, rx=12), text(523, y + 62, a, size=22, bold=True), arrow(f"M180 {y + 112}V{y + 140}", color=GREEN[1], width=5), text(200, y + 134, "no", size=21, bold=True, anchor="start", fill=GREEN[1])]
    parts += [box(20, 350, 320, 66, GREEN, rx=14), text(180, 391, "3. Work out the answer", size=22, bold=True), note(456, 'Empty comes first: Number("") is 0.')]
    draw("js-check-input.svg", alt["check"], parts)

    parts = title("Four events you can listen for")
    for n, (ev, say, col) in enumerate([("click", "a click or a tap", BLUE), ("input", "the text in a box changes", GREEN), ("keydown", "a key goes down", AMBER), ("mouseover", "the pointer moves onto it", PURPLE)]):
        y = 60 + n * 92
        parts += [box(20, y, 600, 80, col, rx=14), *dark(34, y + 13, 200, [(f'"{ev}"', STR)], 25, 54), text(254, y + 48, say, size=22, bold=True, anchor="start")]
        if ev == "click":
            parts += [box(538, y + 20, 66, 40, white, rx=8), text(571, y + 48, "OK", size=20, bold=True), pointer(586, y + 38)]
        elif ev == "input":
            parts += [box(546, y + 20, 58, 40, white, rx=5), text(554, y + 48, "ca|", size=20, anchor="start")]
        elif ev == "keydown":
            parts += [box(556, y + 18, 46, 44, white, rx=8), text(579, y + 48, "A", size=22, bold=True)]
        else:
            parts += [box(548, y + 20, 56, 40, white, rx=5), pointer(566, y + 28)]
    parts.append(note(456, "addEventListener works with all of them."))
    draw("js-event-types.svg", alt["events"], parts)

    parts = title("setTimeout waits, and runs once")
    parts += [*code_panel(100, 60, 440, 92, [[("setTimeout", FN), ("(hi, ", PUN), ("2000", NUM), (");", PUN)], log([('"I am first"', STR)])], size=24, pad=14),
              arrow("M50 300H606", width=5), text(320, 408, "1 second is 1000 milliseconds", size=22)]
    for x, t in [(90, "0 s"), (310, "1 s"), (530, "2 s")]:
        parts += [f'<path d="M{x} 288V312" stroke="{LINE}" stroke-width="5"/>', text(x, 346, t, size=24, bold=True)]
    parts += [box(20, 180, 200, 78, BLUE, rx=12), text(120, 212, "The timer starts.", size=20), text(120, 242, "I am first", size=21, bold=True), arrow("M90 262V282", color=BLUE[1]),
              box(440, 180, 180, 78, GREEN, rx=12), text(530, 212, "Time is up:", size=20), text(530, 242, "hi() runs", size=21, bold=True), arrow("M530 262V282", color=GREEN[1]),
              text(330, 226, "waiting...", size=22, italic=True), note(450, "The next line of code does not wait.")]
    draw("js-set-timeout.svg", alt["timeout"], parts)

    parts = title("setInterval repeats until you stop it")
    parts += [*dark(60, 60, 520, [("timer", C_TEXT), (" = ", PUN), ("setInterval", FN), ("(tick, ", PUN), ("1000", NUM), (");", PUN)], 23, 58)]
    for n, v in enumerate("3210"):
        x = 24 + n * 156
        col = RED if v == "0" else GREEN if n else GREY
        parts += [box(x, 158, 124, 104, col, rx=14), text(x + 62, 230, v, size=54, bold=True), text(x + 62, 296, "Start" if not n else f"{n} s", size=23, bold=True), text(x + 62, 326, "" if not n else "tick()", size=21, mono=True)]
        if n:
            parts.append(arrow(f"M{x - 30} 210H{x - 6}", width=5))
    parts += [*dark(170, 352, 440, [("clearInterval", FN), ("(timer);", PUN)], 24, 56), arrow("M554 336V346", color=RED[1]), text(150, 387, "At 0, stop:", size=22, bold=True, anchor="end", fill=RED[1]), note(450, "Without clearInterval, it never stops.")]
    draw("js-set-interval.svg", alt["interval"], parts)


def section_9(alt):
    white = ("#ffffff", LINE)

    def btn(x, y, w, label, col=BLUE, h=44, size=20):
        return [box(x, y, w, h, col, rx=8), text(x + w / 2, y + h / 2 + 7, label, size=size, bold=True)]

    def head(x, y, t, col, size=22):
        return text(x, y, t, size=size, bold=True, fill=col[1])

    parts = title("The plan: two views")
    parts += [box(20, 64, 280, 320, BLUE, rx=14), head(160, 98, "Question view", BLUE), text(160, 134, "Score: 1", size=20), text(160, 168, "Capital of Japan?", size=21, bold=True)]
    for k, t in enumerate(["Kyoto", "Tokyo", "Osaka"]):
        parts += btn(60, 184 + k * 46, 200, t, white, 38)
    parts += [*btn(100, 332, 120, "Next", AMBER, 40), box(396, 64, 224, 320, GREEN, rx=14), head(508, 98, "End view", GREEN), text(508, 180, "You got", size=22), text(508, 214, "2 out of 3.", size=26, bold=True), *btn(424, 270, 168, "Play again", AMBER, 48),
              arrow("M306 180H390", width=5), text(348, 130, "after", size=19), text(348, 153, "the last", size=19), arrow("M390 300H306", width=5), text(348, 332, "play", size=19), text(348, 354, "again", size=19), note(446, "Only one view is on the page at a time.")]
    draw("js-quiz-plan.svg", alt["plan"], parts)

    parts = title("Matching arrays: same index")
    for y, i, q, row, r, col in [(62, 0, "Capital of Japan?", ["Kyoto", "Tokyo", "Osaka"], "Tokyo", BLUE), (244, 1, "How many legs has a spider?", ["6", "10", "8"], "8", GREEN)]:
        parts += [box(20, y, 600, 168, col, rx=14), box(34, y + 54, 58, 60, white, rx=8), text(63, y + 94, str(i), size=32, bold=True, mono=True)]
        for k, (nm, val) in enumerate([("asks", q), ("opts", None), ("right", r)]):
            yy = y + 14 + k * 48
            parts.append(text(110, yy + 28, f"{nm}[{i}]", size=21, bold=True, anchor="start", mono=True, fill=col[1]))
            if val is None:
                for m, v in enumerate(row):
                    parts += [box(244 + m * 122, yy, 114, 42, white, rx=6), text(301 + m * 122, yy + 28, v, size=20)]
            else:
                parts += [box(244, yy, 358, 42, white, rx=6), text(423, yy + 28, val, size=20, bold=k == 2)]
    parts.append(note(450, "Question 0 needs answers 0 and right answer 0."))
    draw("js-matching-arrays.svg", alt["arrays"], parts)

    parts = title("How opts[1][2] works")
    parts += [*dark(200, 60, 240, [("opts", FN), ("[", PUN), ("1", NUM), ("][", PUN), ("2", STR), ("]", PUN)], 32, 64)]
    for r, row in enumerate([["Kyoto", "Tokyo", "Osaka"], ["6", "10", "8"], ["Jupiter", "Mars", "Earth"]]):
        y = 188 + r * 66
        parts.append(text(116, y + 37, f"opts[{r}]", size=22, bold=True, mono=True, fill=RED[1] if r == 1 else INK))
        for k, v in enumerate(row):
            parts += [box(190 + k * 140, y, 132, 58, GREEN if (r, k) == (1, 2) else AMBER if r == 1 else GREY, rx=8), text(256 + k * 140, y + 37, v, size=22, bold=r == 1)]
    parts += [*[text(256 + k * 140, 174, str(k), size=22, bold=True, mono=True, fill=GREEN[1] if k == 2 else INK) for k in range(3)], text(320, 420, "First number: the question (row 1)", size=21), note(454, "Second number: the answer (item 2)", GREEN)]
    draw("js-array-of-arrays.svg", alt["nested"], parts)

    parts = title("From the arrays to the page")
    parts += [text(155, 82, "Your arrays, q is 0", size=21, bold=True), text(490, 82, "The page", size=21, bold=True), box(362, 96, 258, 320, white, rx=14)]
    for k, (code, v) in enumerate([("asks[q]", "Capital of Japan?"), ("opts[q][0]", "Kyoto"), ("opts[q][1]", "Tokyo"), ("opts[q][2]", "Osaka")]):
        y = 112 + k * 76
        col = PURPLE if not k else BLUE
        parts += [*dark(20, y, 250, [(code.split("[")[0], FN), (code[4:], PUN)], 25, 58), arrow(f"M278 {y + 29}H374", width=5, color=col[1])]
        parts += [text(498, y + 37, v, size=22, bold=True)] if not k else btn(386, y + 4, 210, v, BLUE, 50, 22)
    parts.append(note(454, "Change q, and you get another question."))
    draw("js-fill-question.svg", alt["fill"], parts)

    parts = title("Checking an answer")
    parts += [box(150, 60, 340, 62, BLUE, rx=12), text(320, 99, "The player clicks a button", size=22, bold=True), arrow("M320 126V150", width=5),
              box(80, 156, 480, 116, AMBER, rx=14), text(320, 190, "Is this the right answer?", size=22, bold=True), *dark(130, 204, 380, [("text", C_TEXT), (" === ", PUN), ("right[q]", FN)], 24, 52),
              arrow("M170 276V318", color=GREEN[1], width=5), text(190, 306, "yes", size=22, bold=True, anchor="start", fill=GREEN[1]), arrow("M470 276V318", color=RED[1], width=5), text(490, 306, "no", size=22, bold=True, anchor="start", fill=RED[1]),
              box(20, 326, 290, 94, GREEN, rx=12), text(165, 364, "score++", size=24, bold=True, mono=True), text(165, 400, "Correct!", size=22), box(330, 326, 290, 94, RED, rx=12), text(475, 364, "No point", size=22, bold=True), text(475, 400, "No, it is Tokyo.", size=22), note(456, "Then turn the answer buttons off.")]
    draw("js-check-answer.svg", alt["check"], parts)

    parts = title("Turn the button off after a click")
    for x, hd, col, shows, foot in [(16, "Always on", RED, "123", "3 points for 1 answer"), (328, "Off after 1 click", GREEN, "111", "1 point. That is fair.")]:
        parts += [box(x, 60, 296, 300, col, rx=14), head(x + 148, 98, hd, col, 23), *btn(x + 78, 116, 140, "Tokyo", BLUE if x == 16 else GREY, 52, 22), text(x + 148, 204, "Score after each click:", size=20)]
        for k, v in enumerate(shows):
            cx = x + 22 + k * 86
            parts += [text(cx + 40, 236, f"Click {k + 1}", size=19), box(cx, 246, 80, 60, white, rx=8), text(cx + 40, 287, v, size=28, bold=True)]
        parts.append(text(x + 148, 342, foot, size=21, bold=True, fill=col[1]))
    parts += dark(110, 384, 420, [("btn", C_TEXT), (".", PUN), ("disabled", FN), (" = ", PUN), ("true", NUM), (";", PUN)], 26, 60)
    draw("js-disabled.svg", alt["off"], parts)

    parts = title("What the Next button does")
    parts += [*dark(220, 60, 200, [("q", C_TEXT), ("++;", PUN)], 28, 58), text(436, 97, "Add 1 to q", size=21, anchor="start"), arrow("M320 122V148", width=5),
              box(80, 154, 480, 116, AMBER, rx=14), text(320, 188, "Is there another question?", size=22, bold=True), *dark(130, 202, 380, [("q", C_TEXT), (" < ", PUN), ("asks.length", FN)], 24, 52),
              arrow("M170 274V318", color=GREEN[1], width=5), text(190, 306, "yes", size=22, bold=True, anchor="start", fill=GREEN[1]), arrow("M470 274V318", color=RED[1], width=5), text(490, 306, "no", size=22, bold=True, anchor="start", fill=RED[1]),
              box(20, 326, 290, 88, GREEN, rx=12), text(165, 362, "showQ()", size=24, bold=True, mono=True), text(165, 396, "the next question", size=21), box(330, 326, 290, 88, RED, rx=12), text(475, 362, "finish()", size=24, bold=True, mono=True), text(475, 396, "the end view", size=21), note(454, "3 questions: the last index is 2.")]
    draw("js-next-question.svg", alt["next"], parts)

    parts = title("Play again resets everything")
    for x, hd, col, rows in [(16, "At the end", RED, ["3", "2", "End"]), (376, "New game", GREEN, ["0", "0", "Question 0"])]:
        parts += [box(x, 64, 248, 336, col, rx=14), head(x + 124, 102, hd, col, 24)]
        for k, (nm, v) in enumerate(zip(["q", "score", "view"], rows)):
            y = 122 + k * 90
            parts += [text(x + 16, y + 46, nm, size=22, bold=True, anchor="start", mono=k < 2), box(x + 96, y, 138, 74, white, rx=10), text(x + 165, y + 46, v, size=32 if k < 2 else 22, bold=True)]
    parts += [arrow("M272 236H368", width=6), text(320, 208, "again()", size=20, bold=True, mono=True), note(446, "Forget one, and the second game goes wrong.")]
    draw("js-play-again.svg", alt["reset"], parts)

    parts = title("A test plan")
    parts += [box(20, 60, 330, 48, BLUE, rx=8), head(185, 92, "What I do", BLUE), box(358, 60, 262, 48, GREEN, rx=8), head(489, 92, "What should happen", GREEN, 21)]
    for k, (a, b) in enumerate([("1. All answers right", "3 out of 3"), ("2. All answers wrong", "0 out of 3"), ("3. Click right answer twice", "Score goes up once"), ("4. Click Play again", "Score: 0, first question")]):
        y = 118 + k * 74
        parts += [box(20, y, 330, 64, white, rx=8), text(36, y + 40, a, size=21, anchor="start"), box(358, y, 262, 64, white, rx=8), text(374, y + 40, b, size=21, anchor="start")]
    parts.append(note(452, "Not the same? You found a bug!"))
    draw("js-test-plan.svg", alt["tests"], parts)

    parts = title("Answer buttons on a phone")
    for x, hd, col in [(60, "Hard to tap", RED), (350, "Easy to tap", GREEN)]:
        parts += [box(x, 60, 230, 340, ("#ffffff", INK), rx=26), text(x + 115, 112, "Capital of Japan?", size=20, bold=True), text(x + 115, 436, hd, size=24, bold=True, fill=col[1])]
        for k, t in enumerate(["Kyoto", "Tokyo", "Osaka"]):
            parts += btn(x + 20 + k * 62, 140, 60, t, BLUE, 32, 18) if x == 60 else btn(x + 20, 140 + k * 80, 190, t, BLUE, 60, 24)
    draw("js-phone-width.svg", alt["phone"], parts)

    parts = title("Remove an element from the page")
    for x, hd, items in [(20, "Before", ["Milk", "Eggs", "Rice"]), (400, "After", ["Milk", "Rice"])]:
        parts += [box(x, 64, 220, 290, white, rx=14), text(x + 110, 100, hd, size=24, bold=True)]
        for k, t in enumerate(items):
            col = RED if t == "Eggs" else GREY
            parts += [box(x + 20, 118 + k * 74, 180, 60, col, rx=8), text(x + 110, 156 + k * 74, t, size=24, bold=True)]
    parts += [arrow("M250 222H390", width=6), text(320, 200, "Eggs goes", size=21, bold=True, fill=RED[1]), *dark(160, 378, 320, [("item", C_TEXT), (".", PUN), ("remove", FN), ("();", PUN)], 26, 58)]
    draw("js-remove-element.svg", alt["remove"], parts)


if __name__ == "__main__":
    from make_js_section2 import ALT as ALT2   # noqa: E402
    from make_js_section3 import ALT as ALT3   # noqa: E402 (after Section 2: section 3 swaps in its own ALT)
    from make_js_section4 import ALT as ALT4   # noqa: E402
    from make_js_section5 import ALT as ALT5   # noqa: E402
    from make_js_section6 import ALT as ALT6   # noqa: E402
    from make_js_section7 import ALT as ALT7   # noqa: E402
    from make_js_section8 import ALT as ALT8   # noqa: E402
    from make_js_section9 import ALT as ALT9   # noqa: E402
    section_1()
    section_2(ALT2)
    section_3(ALT3)
    section_4(ALT4)
    section_5(ALT5)
    section_6(ALT6)
    section_7(ALT7)
    section_8(ALT8)
    section_9(ALT9)
