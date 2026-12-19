"""Draws the SVG diagrams for JavaScript Basic into images/js-course/.

Run:  python3 scripts/make_js_diagrams.py
Same look and helpers as HTML Basic and CSS Basic (scripts/make_html_diagrams.py): white background, Arial text, thick lines,
640 x 480, text 18px or larger. Every diagram gets a <title>; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom. New file names only (browser cache).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import (INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, C_TAG, C_TEXT, MONO,  # noqa: E402
                                svg, text, box, arrow, code_panel)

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


if __name__ == "__main__":
    section_1()
