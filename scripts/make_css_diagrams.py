"""Draws the SVG diagrams for CSS Basic into images/css-course/.

Run:  python3 scripts/make_css_diagrams.py
Same look and helpers as HTML Basic (scripts/make_html_diagrams.py): white background, Arial text, thick lines, 640 wide,
text 20px or larger. Every diagram gets a <title>; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom. New file names only (browser cache).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import (INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, WHITE, C_TAG, C_TEXT,  # noqa: E402
                                svg, text, box, arrow, code_panel, browser)

OUT = Path(__file__).resolve().parent.parent / "images" / "css-course"
OUT.mkdir(parents=True, exist_ok=True)
SEL = "#93c5fd"    # selector colour in the code box
PROP = "#fcd34d"   # property colour
VAL = "#fca5a5"    # value colour
PUN = "#e2e8f0"    # brackets, colon and semicolon
COM = "#94a3b8"    # comments


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def css_line(sel=None, prop=None, val=None, indent=""):
    """One line of CSS as coloured pieces: 'h1 { color: red; }', or '  color: red;' with no selector."""
    if sel and prop:
        return [(indent + sel, SEL), (" { ", PUN), (prop, PROP), (": ", PUN), (val, VAL), ("; }", PUN)]
    if sel:
        return [(indent + sel, SEL), (" {", PUN)]
    return [(indent + prop, PROP), (": ", PUN), (val, VAL), (";", PUN)]


def section_1():
    # 1. The same HTML, plain and styled
    b1, t1 = browser(20, 70, 290, 290, tab="Pet Club")
    b2, t2 = browser(330, 70, 290, 290, tab="Pet Club")
    parts = [text(320, 40, "Same HTML, add CSS", size=26, bold=True),
             *b1, text(40, t1 + 44, "Pet Club", size=28, anchor="start", bold=True, fill="#000000"),
             text(40, t1 + 86, "We meet on", size=20, anchor="start", fill="#000000"),
             text(40, t1 + 114, "Mondays.", size=20, anchor="start", fill="#000000"),
             text(165, 396, "HTML only", size=22, bold=True, fill=LINE),
             *b2, f'<rect x="338" y="{t2}" width="274" height="196" fill="#ecfeff"/>',
             f'<rect x="352" y="{t2 + 14}" width="246" height="52" rx="8" fill="#0e7490"/>',
             text(475, t2 + 50, "Pet Club", size=28, bold=True, fill="#ffffff"),
             text(475, t2 + 104, "We meet on", size=21, fill="#155e75"),
             text(475, t2 + 132, "Mondays.", size=21, fill="#155e75"),
             text(475, 396, "HTML + CSS", size=22, bold=True, fill=GREEN[1]),
             arrow("M312 215H328", width=4),
             box(20, 414, 290, 56, BLUE, rx=10), text(165, 450, "HTML: what is there", size=21, bold=True),
             box(330, 414, 290, 56, GREEN, rx=10), text(475, 450, "CSS: how it looks", size=21, bold=True)]
    write("css-plain-vs-styled.svg", svg("The same HTML page twice. On the left, HTML only: a black heading Pet Club and black text on white. On the right, the same HTML with CSS: a white heading on a teal band, centred teal text on a pale blue page. HTML says what is on the page and CSS says how it looks", parts))

    # 2. Your first rule: code to page
    b, top = browser(352, 90, 268, 230, tab="Hello")
    parts = [text(320, 40, "Your first CSS rule", size=26, bold=True),
             text(160, 100, "styles.css", size=22, bold=True, fill=BLUE[1], mono=True),
             *code_panel(20, 120, 300, 70, [css_line("h1", "color", "red")], size=22),
             arrow("M326 160H346", width=5),
             *b, text(372, top + 52, "Hello!", size=34, anchor="start", bold=True, fill="#dc2626"),
             text(372, top + 96, "A plain paragraph.", size=19, anchor="start", fill="#000000"),
             box(20, 220, 300, 100, AMBER, rx=10), text(170, 258, "Every h1 turns red.", size=21, bold=True),
             text(170, 290, "The p is not changed.", size=21, bold=True),
             box(20, 350, 600, 110, PURPLE, rx=10), text(320, 390, "A rule picks what to style,", size=22, bold=True),
             text(320, 424, "then says how to style it.", size=22, bold=True)]
    write("css-first-rule.svg", svg("The rule h1 { color: red; } in styles.css, and the page it makes: the heading Hello is red and the plain paragraph is not changed. Every h1 turns red. A rule picks what to style, then says how to style it", parts))

    # 3. The parts of a rule. The code is 36px monospace, about 21.7px a letter, centred on 320 (18 letters).
    cw, x0 = 21.7, 320 - 9 * 21.7
    cx = lambda i: x0 + (i + 0.5) * cw   # centre of letter i of "h1 { color: red; }"
    parts = [text(320, 40, "The parts of a rule", size=26, bold=True),
             f'<rect x="40" y="150" width="560" height="96" rx="12" fill="#0b1220"/>',
             f'<rect x="{cx(3) - 13:.0f}" y="168" width="26" height="54" rx="5" fill="none" stroke="#86efac" stroke-width="3"/>',
             f'<rect x="{cx(17) - 13:.0f}" y="168" width="26" height="54" rx="5" fill="none" stroke="#86efac" stroke-width="3"/>',
             f'<text x="320" y="212" font-size="36" font-family="Consolas, \'DejaVu Sans Mono\', monospace" text-anchor="middle" xml:space="preserve">'
             f'<tspan fill="{SEL}">h1</tspan><tspan fill="{PUN}"> {{ </tspan><tspan fill="{PROP}">color</tspan><tspan fill="{PUN}">: </tspan>'
             f'<tspan fill="{VAL}">red</tspan><tspan fill="{PUN}">; }}</tspan></text>',
             f'<path d="M{cx(5):.0f} 232H{cx(15):.0f}" stroke="#c4b5fd" stroke-width="4" fill="none"/>',
             box(20, 64, 150, 56, BLUE, rx=10), text(95, 100, "Selector", size=22, bold=True),
             arrow(f"M95 120V134H{x0 + cw:.0f}V160", color=BLUE[1], width=3),
             box(222, 64, 150, 56, AMBER, rx=10), text(297, 100, "Property", size=22, bold=True),
             arrow(f"M297 120V134H{cx(7):.0f}V160", color=AMBER[1], width=3),
             box(440, 64, 150, 56, RED, rx=10), text(515, 100, "Value", size=22, bold=True),
             arrow(f"M515 120V134H{cx(13):.0f}V160", color=RED[1], width=3),
             box(170, 290, 210, 56, PURPLE, rx=10), text(275, 326, "Declaration", size=22, bold=True),
             arrow(f"M275 290V270H{cx(10):.0f}V240", color=PURPLE[1], width=3),
             box(410, 290, 210, 56, GREEN, rx=10), text(515, 326, "Curly brackets", size=22, bold=True),
             arrow(f"M{cx(17):.0f} 290V228", color=GREEN[1], width=3),
             text(320, 404, "selector { property: value; }", size=24, bold=True, mono=True),
             text(320, 444, "A declaration ends with a semicolon ;", size=21, fill=LINE)]
    write("css-rule-parts.svg", svg("The parts of the rule h1 { color: red; }. The selector h1 picks what to style. The curly brackets hold the declarations. The property color is the thing to change. The value red is its setting. color: red; is a declaration: a property and its value, ending with a semicolon. Every rule follows selector { property: value; }", parts))

    # 4. Three places for CSS
    rows = [(BLUE, "1. Inline style", [[("<p ", C_TAG), ("style", PROP), ("=", C_TEXT), ('"color: red;"', VAL), (">", C_TAG)]], "One tag only"),
            (AMBER, "2. style tag", [[("<style>", C_TAG)], css_line("p", "color", "red", "  "), [("</style>", C_TAG)]], "One page"),
            (GREEN, "3. Stylesheet", [[("styles.css", COM)], css_line("p", "color", "red")], "Every page")]
    parts = [text(320, 36, "Three places for CSS", size=26, bold=True)]
    y = 56
    for colr, name, code, reach in rows:
        h = 52 + 30 * len(code)
        parts += [box(20, y, 600, h, colr, rx=12), text(36, y + 30, name, size=22, bold=True, anchor="start"),
                  text(604, y + 30, reach, size=21, bold=True, anchor="end", fill=colr[1]),
                  *code_panel(36, y + 40, 568, 30 * len(code) + 4, code, size=20, pad=4)]
        y += h + 14
    parts += [text(320, 452, "This course uses styles.css.", size=22, bold=True, fill=PURPLE[1])]
    write("css-three-places.svg", svg("Three places to write CSS. 1, an inline style: a style attribute on one tag, which styles only that tag. 2, a style tag in the head, which styles one page. 3, a stylesheet file called styles.css, which every page of a website can share. This course uses styles.css", parts))

    # 5. The link tag joins the stylesheet to the page
    code = [[("<head>", C_TAG)],
            [("  <title>", C_TAG), ("Club", C_TEXT), ("</title>", C_TAG)],
            [("  <link ", C_TAG), ("rel", PROP), ("=", C_TEXT), ('"stylesheet"', VAL)],
            [("    href", PROP), ("=", C_TEXT), ('"styles.css"', VAL), (">", C_TAG)],
            [("</head>", C_TAG)]]
    parts = [text(320, 40, "The link tag joins them", size=26, bold=True),
             text(180, 84, "index.html", size=22, bold=True, mono=True, fill=BLUE[1]),
             *code_panel(20, 100, 330, 186, code, size=20),
             text(500, 84, "styles.css", size=22, bold=True, mono=True, fill=GREEN[1]),
             *code_panel(396, 100, 224, 110, [css_line("h1", None, None), [("  color", PROP), (": ", PUN), ("teal", VAL), (";", PUN)], [("}", PUN)]], size=20),
             arrow("M352 214H372V160H392", color=GREEN[1], width=4),
             box(20, 310, 600, 66, AMBER, rx=10), text(320, 350, 'href is the stylesheet file name', size=22, bold=True),
             box(20, 392, 600, 74, PURPLE, rx=10), text(320, 424, "The link goes in the head.", size=22, bold=True),
             text(320, 452, "One stylesheet can style every page.", size=20, bold=True)]
    write("css-link-tag.svg", svg("The head of index.html with a link tag: link rel=stylesheet href=styles.css. An arrow joins it to the file styles.css, which holds the rule h1 color teal. href is the stylesheet file name. The link goes in the head, and one stylesheet can style every page", parts))

    # 6. CSS comments
    code = [[("/* Main heading */", COM)],
            css_line("h1", "color", "navy"),
            [("", PUN)],
            [("/* p { color: red; } */", COM)]]
    parts = [text(320, 40, "CSS comments", size=26, bold=True),
             *code_panel(20, 70, 600, 160, code, size=24),
             box(20, 256, 290, 110, GREEN, rx=10), text(165, 292, "A note for people", size=21, bold=True),
             text(165, 324, "/* ... */", size=24, bold=True, mono=True), text(165, 352, "the browser skips it", size=19),
             box(330, 256, 290, 110, AMBER, rx=10), text(475, 292, "Switch a rule off", size=21, bold=True),
             text(475, 324, "p is not red now", size=21), text(475, 352, "while you test", size=19),
             box(20, 386, 600, 80, RED, rx=10), text(320, 420, "HTML comments <!-- --> do not", size=22, bold=True),
             text(320, 450, "work in CSS.", size=22, bold=True)]
    write("css-comment.svg", svg("CSS comments. The comment Main heading, between slash star and star slash, is a note for people: the browser skips it. Putting a whole rule such as p color red inside a comment switches it off while you test. HTML comments do not work in CSS", parts))


if __name__ == "__main__":
    section_1()
