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


PINK = ("#fce7f3", "#be185d")
TEAL = ("#ccfbf1", "#0f766e")
CW = 0.6   # width of one letter of monospace code, as a fraction of the font size


def fcode(x, y, w, h, lines, size=20, padx=14, pady=14):
    """Like code_panel, but every letter is placed at its own x (centred in its cell), so the letters and the
    highlight circles and boxes line up in every font. Returns (parts, centre); centre(line, i) is the middle of letter i of that line."""
    cwid, lh = size * CW, size * 1.45
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>']
    for n, line in enumerate(lines):
        ty = y + pady + size + n * lh
        spans, i = "", 0
        for t, c in line:
            for ch in t:
                if ch != " ":
                    spans += f'<tspan x="{x + padx + (i + 0.5) * cwid:.1f}" fill="{c}">{ch.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")}</tspan>'
                i += 1
        out.append(f'<text y="{ty:.1f}" font-size="{size}" font-family="Consolas, \'DejaVu Sans Mono\', monospace" text-anchor="middle">{spans}</text>')
    return out, lambda n, i: (x + padx + (i + 0.5) * cwid, y + pady + size + n * lh - size * 0.32)


def ring(cx, cy, r):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="none" stroke="#86efac" stroke-width="3"/>'


def cell_box(cx, cy, size=20):
    """A highlight box round one letter of fcode. Its sides sit in the gaps between letters, so it does not cut through the letter or its neighbour."""
    w, h = size * CW + 3, size * 1.4
    return f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="none" stroke="#86efac" stroke-width="2"/>'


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

    # 3. The parts of a rule. 36px code, every letter placed at its own x (see fcode), 18 letters centred on 320.
    cw = 36 * CW
    x0 = 320 - 9 * cw
    cx = lambda i: x0 + (i + 0.5) * cw   # centre of letter i of "h1 { color: red; }"
    code, _ = fcode(40, 150, 560, 96, [[("h1", SEL), (" { ", PUN), ("color", PROP), (": ", PUN), ("red", VAL), ("; }", PUN)]], size=36, padx=x0 - 40, pady=26)
    hl = lambda i, col: f'<rect x="{cx(i) - 14:.0f}" y="170" width="28" height="54" rx="5" fill="none" stroke="{col}" stroke-width="3"/>'
    parts = [text(320, 40, "The parts of a rule", size=26, bold=True), *code,
             hl(3, "#86efac"), hl(17, "#86efac"), hl(10, "#f9a8d4"), hl(15, "#5eead4"),
             f'<path d="M{cx(5) - 12:.0f} 234H{cx(15) + 12:.0f}" stroke="#c4b5fd" stroke-width="4" fill="none"/>']
    for x, col, name, tx in [(20, BLUE, "Selector", cx(1)), (142, AMBER, "Property", cx(7)), (264, PINK, "Colon", cx(10)),
                             (386, RED, "Value", cx(13)), (508, TEAL, "Semicolon", cx(15))]:
        parts += [box(x, 64, 112, 50, col, rx=10), text(x + 56, 97, name, size=20 if len(name) > 8 else 21, bold=True),
                  arrow(f"M{x + 56} 114V132H{tx:.0f}V164", color=col[1], width=3)]
    parts += [box(20, 290, 210, 56, PURPLE, rx=10), text(125, 326, "Declaration", size=22, bold=True),
              arrow(f"M125 290V270H{cx(6):.0f}V240", color=PURPLE[1], width=3),
              box(410, 290, 210, 56, GREEN, rx=10), text(515, 326, "Curly brackets", size=22, bold=True),
              arrow(f"M{cx(17):.0f} 290V228", color=GREEN[1], width=3),
              text(320, 392, "selector { property: value; }", size=24, bold=True, mono=True),
              text(320, 428, "The colon : joins a property to its value.", size=21, fill=LINE),
              text(320, 458, "The semicolon ; ends the declaration.", size=21, fill=LINE)]
    write("css-rule-parts.svg", svg("The parts of the rule h1 { color: red; }. The selector h1 picks what to style. The property color is the thing to change. The colon joins the property to its value. The value red is its setting. The semicolon ends the declaration. color: red; is a declaration: a property, a colon, a value and a semicolon. The curly brackets hold the declarations. Every rule follows selector { property: value; }", parts))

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


def section_2():
    page_ink = "#000000"

    # 1. A tag selector picks every element of that kind
    b, top = browser(352, 80, 268, 290, tab="Pets")
    parts = [text(320, 40, "A tag selector picks every p", size=26, bold=True),
             text(170, 96, "styles.css", size=22, bold=True, fill=BLUE[1], mono=True),
             *code_panel(20, 112, 300, 70, [css_line("p", "color", "blue")], size=22),
             arrow("M326 147H346", width=5),
             *b, text(372, top + 46, "Pets", size=30, anchor="start", bold=True, fill=page_ink),
             text(372, top + 92, "Dogs bark.", size=21, anchor="start", fill="#2563eb"),
             text(372, top + 126, "Cats purr.", size=21, anchor="start", fill="#2563eb"),
             text(372, top + 160, "Fish swim.", size=21, anchor="start", fill="#2563eb"),
             box(20, 210, 300, 130, AMBER, rx=10), text(170, 252, "The selector is p.", size=22, bold=True),
             text(170, 292, "All three paragraphs", size=21), text(170, 320, "turn blue.", size=21),
             box(20, 388, 600, 76, PURPLE, rx=10), text(320, 420, "The h1 is a different tag,", size=22, bold=True),
             text(320, 449, "so it is not changed.", size=22, bold=True)]
    write("css-tag-selector.svg", svg("The rule p { color: blue; } in styles.css, and the page it makes: a black heading Pets and three paragraphs, Dogs bark, Cats purr and Fish swim, all in blue. A tag selector picks every element of that kind. The h1 is a different tag, so it is not changed", parts))

    # 2. Grouping with a comma
    gp, g_at = fcode(330, 98, 290, 112, [[("h1", SEL), (",", "#86efac"), (" h2", SEL), (" {", PUN)], [("  color", PROP), (": ", PUN), ("navy", VAL), (";", PUN)], [("}", PUN)]], size=20)
    parts = [text(320, 40, "Group selectors with a comma", size=26, bold=True),
             text(165, 84, "Two rules", size=22, bold=True, fill=RED[1]),
             *code_panel(20, 98, 290, 112, [css_line("h1", "color", "navy"), css_line("h2", "color", "navy")], size=20),
             text(475, 84, "One rule", size=22, bold=True, fill=GREEN[1]),
             *gp, cell_box(*g_at(0, 2)),
             text(320, 242, "Both give the same result", size=22, bold=True),
             box(120, 256, 400, 110, WHITE, rx=10),
             text(320, 304, "Big heading", size=34, bold=True, fill="#1e3a8a"),
             text(320, 346, "Smaller heading", size=24, bold=True, fill="#1e3a8a"),
             box(20, 384, 600, 70, GREEN, rx=10), text(320, 428, "Share one rule, write it once.", size=22, bold=True)]
    write("css-grouping.svg", svg("Two ways to style h1 and h2 the same. On the left, two rules: h1 color navy and h2 color navy. On the right, one rule with a comma between the selectors: h1, h2 color navy. Both give navy headings. A comma lets selectors share one rule, so you write it once", parts))

    # 3. A class selector starts with a dot
    cp, c_at = fcode(386, 96, 234, 116, [[(".note", SEL), (" {", PUN)], [("  color", PROP), (": ", PUN), ("red", VAL), (";", PUN)], [("}", PUN)]], size=20)
    parts = [text(320, 40, "A class selector starts with a dot", size=26, bold=True),
             text(190, 82, "index.html", size=21, bold=True, fill=BLUE[1], mono=True),
             *code_panel(20, 96, 340, 116, [[("<p ", C_TAG), ("class", PROP), ("=", C_TEXT), ('"note"', VAL), (">Milk</p>", C_TAG)],
                                            [("<p>", C_TAG), ("Bread</p>", C_TAG)],
                                            [("<p ", C_TAG), ("class", PROP), ("=", C_TEXT), ('"note"', VAL), (">Eggs</p>", C_TAG)]], size=18),
             text(500, 82, "styles.css", size=21, bold=True, fill=GREEN[1], mono=True),
             *cp, cell_box(*c_at(0, 0)),
             text(320, 254, "The page", size=22, bold=True),
             box(20, 268, 180, 70, WHITE, rx=10), text(110, 314, "Milk", size=28, bold=True, fill="#dc2626"),
             box(230, 268, 180, 70, WHITE, rx=10), text(320, 314, "Bread", size=28, bold=True, fill=page_ink),
             box(440, 268, 180, 70, WHITE, rx=10), text(530, 314, "Eggs", size=28, bold=True, fill="#dc2626"),
             box(20, 362, 600, 94, AMBER, rx=10), text(320, 402, "Many elements can share one class.", size=22, bold=True),
             text(320, 436, "You choose the name. The dot goes in CSS only.", size=20)]
    write("css-class-selector.svg", svg("A class selector. The HTML has three paragraphs: Milk and Eggs have class=note, and Bread has no class. The rule .note color red, with a dot before the class name, makes Milk and Eggs red and leaves Bread black. Many elements can share one class", parts))

    # 4. An id selector starts with a hash sign
    ip, i_at = fcode(386, 96, 234, 110, [[("#top", SEL), (" {", PUN)], [("  color", PROP), (": ", PUN), ("red", VAL), (";", PUN)], [("}", PUN)]], size=20)
    parts = [text(320, 40, "An id selector starts with #", size=26, bold=True),
             text(190, 82, "index.html", size=21, bold=True, fill=BLUE[1], mono=True),
             *code_panel(20, 96, 340, 110, [[("<h1 ", C_TAG), ("id", PROP), ("=", C_TEXT), ('"top"', VAL), (">Pets</h1>", C_TAG)],
                                           [("<p>", C_TAG), ("Dogs bark.", C_TEXT), ("</p>", C_TAG)]], size=18),
             text(500, 82, "styles.css", size=21, bold=True, fill=GREEN[1], mono=True),
             *ip, cell_box(*i_at(0, 0)),
             text(320, 236, "The page", size=22, bold=True),
             box(120, 252, 400, 108, WHITE, rx=10),
             text(140, 302, "Pets", size=36, anchor="start", bold=True, fill="#dc2626"),
             text(140, 342, "Dogs bark.", size=24, anchor="start", fill=page_ink),
             box(20, 380, 600, 78, RED, rx=10), text(320, 414, "An id names one element only.", size=22, bold=True),
             text(320, 442, "Use each id once on a page.", size=21)]
    write("css-id-selector.svg", svg("An id selector. The HTML has a heading with id=top and a paragraph. The rule #top color red, with a hash sign before the id, makes only the heading red. An id names one element only, so use each id once on a page", parts))

    # 5. A descendant selector: a space means inside
    parts = [text(320, 40, "A space means inside", size=26, bold=True),
             *code_panel(20, 64, 600, 64, [css_line("nav a", "color", "red")], size=26),
             box(20, 150, 290, 130, ("#e2e8f0", "#475569"), rx=10),
             text(165, 180, "nav", size=20, bold=True, mono=True, fill=LINE),
             text(85, 232, "Home", size=26, bold=True, fill="#dc2626"),
             text(240, 232, "About", size=26, bold=True, fill="#dc2626"),
             text(165, 266, "links inside the nav", size=19, fill=LINE),
             box(20, 296, 290, 62, WHITE, rx=10), text(165, 336, "Contact", size=26, bold=True, fill=page_ink),
             box(330, 150, 290, 130, GREEN, rx=10), text(475, 192, "Home and About", size=22, bold=True),
             text(475, 226, "are inside the nav,", size=20), text(475, 254, "so they are red.", size=20),
             box(330, 296, 290, 62, AMBER, rx=10), text(475, 335, "Contact is outside.", size=21, bold=True),
             box(20, 380, 600, 76, PURPLE, rx=10), text(320, 414, "nav a means an a inside a nav.", size=22, bold=True),
             text(320, 442, "Only those links are styled.", size=20)]
    write("css-descendant-selector.svg", svg("A descendant selector. The rule nav a color red has a space between nav and a, which means a inside nav. The links Home and About are inside the nav, so they are red. The link Contact is outside the nav, so it is not changed", parts))

    # 6. The universal selector
    up, u_at = fcode(20, 64, 290, 120, [[("*", SEL), (" {", PUN)], [("  color", PROP), (": ", PUN), ("navy", VAL), (";", PUN)], [("}", PUN)]], size=22)
    parts = [text(320, 40, "The * picks everything", size=26, bold=True),
             *up, ring(*u_at(0, 0), 16),
             arrow("M316 124H346", width=5),
             box(352, 64, 268, 270, WHITE, rx=10),
             text(372, 118, "Heading", size=32, anchor="start", bold=True, fill="#1e3a8a"),
             text(372, 164, "A paragraph", size=22, anchor="start", fill="#1e3a8a"),
             text(372, 204, "Another one", size=22, anchor="start", fill="#1e3a8a"),
             text(372, 250, "A link", size=22, anchor="start", bold=True, fill="#1e3a8a"),
             text(372, 296, "A list item", size=22, anchor="start", fill="#1e3a8a"),
             box(20, 204, 290, 130, AMBER, rx=10), text(165, 244, "* matches every", size=22, bold=True),
             text(165, 278, "element on the page,", size=21), text(165, 308, "so all the text is navy.", size=21),
             box(20, 356, 600, 100, PURPLE, rx=10), text(320, 396, "Use it for something you want", size=22, bold=True),
             text(320, 430, "everywhere. A rule that is more exact still wins.", size=19)]
    write("css-universal-selector.svg", svg("The universal selector. The rule * color navy picks every element on the page, so the heading, the paragraphs, the link and the list item are all navy. Use it for something you want everywhere. A rule that is more exact still wins", parts))

    # 7. The specificity ladder
    base = 316
    parts = [text(320, 40, "Which rule wins?", size=26, bold=True)]
    steps = [(20, 90, BLUE, "Tag", "p"), (226, 160, AMBER, "Class", ".note"), (432, 230, GREEN, "id", "#top")]
    for x, h, colr, name, ex in steps:
        parts += [box(x, base - h, 188, h, colr, rx=10), text(x + 94, base - h + 38, name, size=26, bold=True),
                  text(x + 94, base - h + 74, ex, size=28, bold=True, mono=True, fill=colr[1])]
    parts += [arrow("M40 346H600", width=4),
              text(40, 378, "weaker", size=21, anchor="start", bold=True, fill=LINE),
              text(600, 378, "stronger", size=21, anchor="end", bold=True, fill=LINE),
              box(20, 396, 600, 62, PURPLE, rx=10),
              text(320, 434, "Same strength? The later rule wins.", size=23, bold=True)]
    write("css-specificity-ladder.svg", svg("The specificity ladder, from weaker to stronger: a tag selector such as p is weakest, a class selector such as .note is stronger, and an id selector such as #top is strongest. If two rules are equally strong, the later rule wins", parts))


def section_3():
    import math

    def chip(x, y, w, h, fill, rx=8):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#475569" stroke-width="2"/>'

    # 1. color vs background-color, and some colour names
    parts = [text(320, 40, "color and background-color", size=26, bold=True),
             *code_panel(20, 66, 330, 128, [[("h1", SEL), (" {", PUN)], [("  color", PROP), (": ", PUN), ("white", VAL), (";", PUN)],
                                            [("  background-color", PROP), (": ", PUN), ("navy", VAL), (";", PUN)], [("}", PUN)]], size=18),
             arrow("M354 130H370", width=4),
             box(374, 66, 246, 128, WHITE, rx=10), chip(390, 102, 214, 58, "#000080"),
             text(497, 141, "Book Club", size=26, bold=True, fill="#ffffff"),
             box(20, 214, 290, 92, AMBER, rx=10), text(165, 250, "color", size=24, bold=True, mono=True), text(165, 284, "colours the text", size=20),
             box(330, 214, 290, 92, BLUE, rx=10), text(475, 250, "background-color", size=21, bold=True, mono=True), text(475, 284, "colours the space behind", size=20),
             text(320, 340, "Some of the 148 colour names", size=22, bold=True)]
    for i, name in enumerate(["crimson", "navy", "teal", "gold", "darkgreen"]):
        x = 20 + i * 122
        parts += [chip(x, 356, 112, 52, name), text(x + 56, 436, name, size=18, mono=True)]
    parts.append(text(320, 468, "Each name is one word, with no spaces.", size=20))
    write("css-color-vs-background.svg", svg("Two colour properties. The rule h1 with color white and background-color navy makes a heading with white letters on a navy band. color sets the colour of the text. background-color sets the colour behind it. Below, a few of the 148 colour names: crimson, navy, teal, gold and darkgreen", parts))

    # 2. A hex code in three pairs
    parts = [text(320, 40, "A hex code has three pairs", size=26, bold=True),
             text(84, 140, "#", size=60, bold=True, mono=True)]
    for x, col, pair, say in [(122, RED, "ff", "red: all"), (288, GREEN, "80", "green: half"), (454, BLUE, "00", "blue: none")]:
        parts += [box(x, 76, 150, 90, col, rx=10), text(x + 75, 140, pair, size=54, bold=True, mono=True, fill=col[1]),
                  text(x + 75, 196, say, size=21, bold=True)]
    parts += [chip(130, 216, 180, 64, "#ff8000"), text(330, 258, "= #ff8000, orange", size=22, anchor="start", bold=True),
              box(20, 302, 600, 76, AMBER, rx=10), text(320, 334, "Each pair goes from 00 (none)", size=22, bold=True),
              text(320, 364, "to ff (all). ff is 255.", size=21),
              chip(20, 398, 290, 60, "#000000"), text(165, 436, "#000000 black", size=22, bold=True, mono=True, fill="#ffffff"),
              chip(330, 398, 290, 60, "#ffffff"), text(475, 436, "#ffffff white", size=22, bold=True, mono=True)]
    write("css-hex-code.svg", svg("The hex code #ff8000 split into three pairs: ff is red at full, 80 is green at about half, and 00 is blue at none, which makes orange. Each pair goes from 00, none, to ff, all. #000000 is black and #ffffff is white", parts))

    # 3. Mixing light with rgb
    parts = [text(320, 38, "rgb mixes red, green and blue light", size=25, bold=True),
             '<rect x="20" y="58" width="330" height="270" rx="10" fill="#000000"/>',
             '<g style="isolation:isolate">'
             '<circle cx="142" cy="160" r="78" fill="#ff0000" style="mix-blend-mode:screen"/>'
             '<circle cx="228" cy="160" r="78" fill="#00ff00" style="mix-blend-mode:screen"/>'
             '<circle cx="185" cy="232" r="78" fill="#0000ff" style="mix-blend-mode:screen"/></g>']
    for i, (fill, say) in enumerate([("#ffff00", "red + green = yellow"), ("#00ffff", "green + blue = cyan"),
                                     ("#ff00ff", "red + blue = magenta"), ("#ffffff", "all three = white")]):
        y = 82 + i * 62
        parts += [chip(368, y, 36, 36, fill, rx=6), text(414, y + 26, say, size=19, anchor="start", bold=True)]
    parts += [*code_panel(20, 346, 600, 58, [[("color", PROP), (": ", PUN), ("rgb(255, 255, 0)", VAL), (";", PUN)]], size=24),
              text(320, 444, "Each number goes from 0 (off) to 255 (full).", size=21, bold=True)]
    write("css-rgb-mixing.svg", svg("Mixing light with rgb. Red, green and blue light overlap. Red and green make yellow, green and blue make cyan, red and blue make magenta, and all three make white. rgb(255, 255, 0) is yellow. Each number goes from 0 to 255", parts))

    # 4. The hsl colour wheel
    cx, cy, r, hole = 165, 236, 124, 54
    parts = [text(320, 38, "hsl: hue, saturation, lightness", size=25, bold=True)]
    for h in range(0, 360, 10):
        a0, a1 = math.radians(h - 5), math.radians(h + 5.5)
        x0, y0 = cx + r * math.sin(a0), cy - r * math.cos(a0)
        x1, y1 = cx + r * math.sin(a1), cy - r * math.cos(a1)
        parts.append(f'<path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}z" fill="hsl({h}, 100%, 50%)"/>')
    parts += [f'<circle cx="{cx}" cy="{cy}" r="{hole}" fill="#ffffff" stroke="#475569" stroke-width="2"/>',
              text(cx, cy + 8, "hue", size=24, bold=True)]
    parts += [text(cx, cy - r - 12, "0 red", size=20, bold=True),   # 0 at the top; 120 and 240 sit below the wheel, on their side
              text(cx + 92, cy + r + 34, "120 green", size=20, bold=True), text(cx - 92, cy + r + 34, "240 blue", size=20, bold=True),
              text(cx, cy + r + 76, "Hue goes from 0 to 360.", size=19)]
    parts += ['<defs><linearGradient id="sat"><stop offset="0" stop-color="hsl(0, 0%, 50%)"/><stop offset="1" stop-color="hsl(0, 100%, 50%)"/></linearGradient>'
              '<linearGradient id="lit"><stop offset="0" stop-color="#000000"/><stop offset="0.5" stop-color="#ff0000"/><stop offset="1" stop-color="#ffffff"/></linearGradient></defs>',
              text(340, 96, "Saturation", size=22, anchor="start", bold=True),
              '<rect x="340" y="108" width="280" height="40" rx="6" fill="url(#sat)" stroke="#475569" stroke-width="2"/>',
              text(340, 174, "0% grey", size=19, anchor="start"), text(620, 174, "100% strong", size=19, anchor="end"),
              text(340, 222, "Lightness", size=22, anchor="start", bold=True),
              '<rect x="340" y="234" width="280" height="40" rx="6" fill="url(#lit)" stroke="#475569" stroke-width="2"/>',
              text(340, 300, "0% black", size=19, anchor="start"), text(480, 300, "50%", size=19), text(620, 300, "100% white", size=19, anchor="end"),
              box(340, 330, 280, 128, AMBER, rx=10), text(480, 370, "hsl(120, 100%, 50%)", size=20, bold=True, mono=True),
              text(480, 404, "hue, saturation,", size=20), text(480, 432, "then lightness", size=20)]
    write("css-hsl-wheel.svg", svg("The hsl colour wheel. Hue is a place on the wheel from 0 to 360: 0 is red, 120 green and 240 blue. Saturation goes from grey at 0% to strong colour at 100%. Lightness goes from black at 0%, through the full colour at 50%, to white at 100%", parts))

    # 5. opacity vs rgba
    parts = [text(320, 38, "Two ways to see through", size=26, bold=True),
             text(165, 86, "opacity: 0.5", size=22, bold=True, mono=True),
             '<g opacity="0.5">' + chip(20, 102, 290, 140, "#000080") + text(165, 186, "Hello!", size=38, bold=True, fill="#ffffff") + '</g>',
             text(165, 272, "Box and words fade", size=21, bold=True),
             text(475, 86, "rgba(0, 0, 255, 0.3)", size=20, bold=True, mono=True),
             '<rect x="330" y="102" width="290" height="140" rx="8" fill="rgba(0, 0, 255, 0.3)" stroke="#475569" stroke-width="2"/>',
             text(475, 186, "Hello!", size=38, bold=True, fill="#0b1220"),
             text(475, 272, "Only the colour fades", size=21, bold=True)]
    for i, o in enumerate(["0", "0.25", "0.5", "0.75", "1"]):
        x = 20 + i * 122
        parts += [f'<rect x="{x}" y="306" width="112" height="70" rx="8" fill="#000080" opacity="{o}"/>',
                  f'<rect x="{x}" y="306" width="112" height="70" rx="8" fill="none" stroke="#475569" stroke-width="2" stroke-dasharray="6 4"/>',
                  text(x + 56, 406, o, size=22, bold=True, mono=True)]
    parts += [text(20, 448, "0 = see-through", size=20, anchor="start"), text(620, 448, "1 = solid", size=20, anchor="end")]
    write("css-opacity-rgba.svg", svg("Two ways to make something see-through. opacity 0.5 fades the whole box, so the words fade too. rgba(0, 0, 255, 0.3) fades only the blue background, so the words stay solid. A scale from 0, see-through, to 1, solid", parts))

    # 6. Good and bad contrast
    parts = [text(320, 40, "Contrast: easy or hard to read", size=26, bold=True)]
    for i, (bg, fg, ratio, ok) in enumerate([("#ffffff", "#000080", "16:1", True), ("#ffffff", "#ffff00", "1.1:1", False), ("#c0c0c0", "#808080", "2.2:1", False)]):
        y = 64 + i * 92
        col = GREEN if ok else RED
        parts += [chip(20, y, 400, 76, bg), text(220, y + 49, "Easy to read" if ok else "Hard to read", size=30, bold=True, fill=fg),
                  box(440, y, 180, 76, col, rx=10), text(530, y + 34, ratio, size=24, bold=True),
                  text(530, y + 62, "good" if ok else "too low", size=19, bold=True, fill=col[1])]
    parts += [box(20, 350, 600, 106, PURPLE, rx=10), text(320, 392, "Normal text needs at least 4.5:1.", size=24, bold=True),
              text(320, 428, "Black on white is 21:1, the most.", size=21)]
    write("css-contrast.svg", svg("Good and bad contrast. Navy text on white has a contrast ratio of about 16 to 1 and is easy to read. Yellow on white is about 1.1 to 1, and grey on silver about 2.2 to 1: both are too low. Normal text needs at least 4.5 to 1", parts))

    # 7. Three colour themes
    parts = [text(320, 40, "Three colour themes, one page", size=26, bold=True)]
    themes = [("Day", "#fff8dc", "#000080", "#333333", ["Bright and", "clear."]),
              ("Night", "#0f173c", "#ffd700", "#ffffff", ["Calm and", "dark."]),
              ("Sea", "#c2f0f0", "#004d4d", "#134e4a", ["Cool and", "fresh."])]
    for i, (name, bg, h, p, lines) in enumerate(themes):
        x = 20 + i * 210
        parts += [chip(x, 64, 180, 266, bg, rx=12), text(x + 90, 120, name, size=32, bold=True, fill=h),
                  text(x + 90, 166, lines[0], size=21, fill=p), text(x + 90, 194, lines[1], size=21, fill=p)]
        for k, c in enumerate([bg, h, p]):
            parts.append(f'<circle cx="{x + 46 + k * 44}" cy="276" r="18" fill="{c}" stroke="#475569" stroke-width="2"/>')
    parts += [box(20, 350, 600, 106, AMBER, rx=10), text(320, 392, "A theme is a few colours that go together.", size=22, bold=True),
              text(320, 428, "Check each text colour on its background.", size=20)]
    write("css-colour-themes.svg", svg("Three colour themes for the same card. Day: dark blue text on pale yellow. Night: gold and white text on dark navy. Sea: dark teal text on light aqua. A colour theme is a small set of colours that work well together, and every text colour must be easy to read on its background", parts))


def section_4():
    SERIF, SANS, MONO = "Georgia, 'Times New Roman', serif", "Arial, Helvetica, sans-serif", "Consolas, 'DejaVu Sans Mono', monospace"

    def t(x, y, s, size=20, family=SANS, fill=INK, extra="", anchor="middle"):
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{family}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'

    def head(s):
        return text(320, 40, s, size=26, bold=True)

    # 1. Font families and back-up fonts
    parts = [head("Fonts and back-up fonts")]
    for x, col, fam, name, say in [(20, AMBER, SERIF, "serif", "with feet"), (226, BLUE, SANS, "sans-serif", "no feet"),
                                   (432, GREEN, MONO, "monospace", "same widths")]:
        parts += [box(x, 64, 188, 160, col, rx=10), t(x + 94, 140, "Aa", 64, fam), t(x + 94, 184, name, 24, fam), t(x + 94, 212, say, 19)]
    parts += [*code_panel(20, 246, 600, 58, [[("font-family", PROP), (": ", PUN), ("Verdana, Arial, sans-serif", VAL), (";", PUN)]], size=21)]
    for i, (name, say) in enumerate([("Verdana", "1. try this"), ("Arial", "2. or this"), ("sans-serif", "3. or any like it")]):
        x = 20 + i * 212
        parts += [box(x, 336, 176, 62, PURPLE, rx=10), text(x + 88, 376, name, size=23, bold=True), text(x + 88, 430, say, size=19)]
        if i < 2:
            parts.append(arrow(f"M{x + 180} 367H{x + 208}", width=4))
    write("css-font-families.svg", svg("Three kinds of font, serif, sans-serif and monospace, and the order of back-up fonts Verdana, Arial, sans-serif", parts))

    # 2. Size units
    parts = [head("Font size units"), text(320, 76, "Text around it: 20px. Whole page: 16px.", size=20, bold=True)]
    for i, (code, px, how, col) in enumerate([("24px", 24, "always 24px", AMBER), ("1.5em", 30, "1.5 x 20 = 30px", BLUE),
                                               ("150%", 30, "150% of 20 = 30px", GREEN), ("1.5rem", 24, "1.5 x 16 = 24px", PURPLE)]):
        y = 94 + i * 94
        parts += [box(20, y, 600, 82, col, rx=10), text(36, y + 50, code, size=26, bold=True, mono=True, anchor="start"),
                  t(240, y + 41 + px * 0.35, "Hello", px), text(604, y + 50, how, size=20, anchor="end")]
    write("css-size-units.svg", svg("Four font sizes. 24px is always 24 pixels. When the text around it is 20px, 1.5em and 150% are both 30px. 1.5rem uses the 16px page size, so it is 24px", parts))

    # 3. Weight and style
    parts = [head("Weight and style"), text(165, 86, "font-weight", size=23, bold=True, mono=True), text(475, 86, "font-style", size=23, bold=True, mono=True),
             box(20, 104, 290, 150, AMBER, rx=10), t(165, 162, "Cat", 46, extra='font-weight="400"'), t(165, 224, "Cat", 46, extra='font-weight="700"'),
             box(330, 104, 290, 150, BLUE, rx=10), t(475, 162, "Cat", 46), t(475, 224, "Cat", 46, extra='font-style="italic"'),
             text(165, 286, "normal = 400", size=21), text(165, 318, "bold = 700", size=21),
             text(475, 286, "normal (upright)", size=21), text(475, 318, "italic (slanted)", size=21),
             *code_panel(20, 344, 600, 100, [[("font-weight", PROP), (": ", PUN), ("bold", VAL), (";", PUN)],
                                            [("font-style", PROP), (": ", PUN), ("italic", VAL), (";", PUN)]], size=23)]
    write("css-weight-style.svg", svg("font-weight sets how thick letters are: normal is 400 and bold is 700. font-style makes text upright or italic", parts))

    # 4. Alignment and spacing
    parts = [head("Alignment and spacing")]
    for x, val, anchor, tx in [(20, "left", "start", 34), (226, "center", "middle", 320), (432, "right", "end", 606)]:
        parts += [box(x, 64, 188, 120, BLUE, rx=10), text(x + 94, 212, val, size=22, bold=True, mono=True)]
        for k, word in enumerate(["A short", "poem", "about cats"]):
            parts.append(t(tx, 98 + k * 32, word, 21, anchor=anchor))
    for x, label, gap in [(20, "line-height: 1", 22), (330, "line-height: 2", 40)]:
        parts += [box(x, 232, 290, 130, AMBER, rx=10), text(x + 145, 390, label, size=21, bold=True, mono=True)]
        for k, word in enumerate(["The sun is up.", "The sky is blue.", "Birds sing."]):
            parts.append(t(x + 145, 262 + k * gap, word, 21))
    parts += [t(165, 436, "SPACE", 30), t(475, 436, "SPACE", 30, extra='letter-spacing="10"'),
              text(320, 470, "letter-spacing: 0 and 10px", size=19, mono=True)]
    write("css-align-spacing.svg", svg("text-align puts text on the left, centre or right. A bigger line-height gives more room between lines. letter-spacing adds room between letters", parts))

    # 5. Transform and decoration
    parts = [head("Change case, add lines"), text(320, 76, "text-transform", size=23, bold=True, mono=True)]
    for i, (val, out) in enumerate([("uppercase", "BIG NEWS"), ("lowercase", "big news"), ("capitalize", "Big News")]):
        x = 20 + i * 206
        parts += [box(x, 92, 188, 100, GREEN, rx=10), t(x + 94, 137, out, 27), text(x + 94, 174, val, size=19, mono=True)]
    parts += [text(320, 230, "HTML stays: big news", size=21, bold=True), text(320, 278, "text-decoration", size=23, bold=True, mono=True)]
    for i, (val, deco) in enumerate([("underline", "underline"), ("line-through", "line-through"), ("none", "none")]):
        x = 20 + i * 206
        parts += [box(x, 296, 188, 120, PURPLE, rx=10), t(x + 94, 346, "Home", 32, extra=f'text-decoration="{deco}"'), text(x + 94, 394, val, size=19, mono=True)]
    parts.append(text(320, 456, "Links are underlined unless you use none.", size=20))
    write("css-transform-decoration.svg", svg("text-transform shows text as uppercase, lowercase or capitalize without changing the HTML. text-decoration adds an underline or a line through, or removes lines with none", parts))

    # 6. Text shadow
    parts = [head("The parts of text-shadow"),
             *code_panel(20, 62, 600, 58, [[("text-shadow", PROP), (": ", PUN), ("4px 4px 3px gray", VAL), (";", PUN)]], size=24)]
    for i, (n, say, col) in enumerate([("4px", "right", AMBER), ("4px", "down", BLUE), ("3px", "blur", GREEN), ("gray", "colour", PURPLE)]):
        x = 20 + i * 153
        parts += [box(x, 138, 141, 86, col, rx=10), text(x + 70, 176, n, size=24, bold=True, mono=True), text(x + 70, 208, say, size=21)]
    for x, shadow, label, blur in [(20, "3px 3px 0px", "no blur", 0), (330, "3px 3px 5px", "5px blur", 5)]:
        parts += [box(x, 248, 290, 140, WHITE, rx=10), t(x + 145, 338, "Wow!", 70, extra=f'style="text-shadow: {shadow} #94a3b8" font-weight="bold"'),
                  text(x + 145, 420, label, size=22, bold=True)]
    parts.append(text(320, 462, "A minus number goes left or up.", size=20))
    write("css-text-shadow.svg", svg("The parts of text-shadow: 4px right, 4px down, 3px blur and the colour gray. A shadow with no blur has a sharp edge and a shadow with blur has a soft edge", parts))

    # 7. Text hierarchy
    parts = [head("Text hierarchy: what to read first"), box(20, 62, 440, 390, WHITE, rx=12),
             t(240, 132, "SPACE NEWS", 46, SERIF, extra='font-weight="bold"'),
             t(240, 192, "A new trip to the Moon", 27, SERIF, extra='font-style="italic"'),
             *[t(240, 248 + k * 32, s, 19) for k, s in enumerate(["The crew will fly round the", "Moon and then come home.",
                                                                   "They will take photos and", "test the ship on the way."])]]
    for y, n, say in [(116, "1", "headline"), (186, "2", "intro"), (296, "3", "story")]:
        parts += [box(478, y - 28, 142, 58, AMBER, rx=10), text(549, y + 9, f"{n}. {say}", size=21, bold=True)]
    write("css-text-hierarchy.svg", svg("A magazine page with a big bold headline, a smaller italic intro and small story text, numbered in the order you read them", parts))


def section_5():
    """Section 5, The Box Model (new files css-box-model.svg and so on)."""
    def head(s):
        return text(320, 40, s, size=26, bold=True)

    def rect(x, y, w, h, fill, stroke="none", sw=0, rx=0, extra=""):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

    def panel(y, prop, val, size=23):
        return code_panel(20, y, 600, 58, [[(prop, PROP), (": ", PUN), (val, VAL), (";", PUN)]], size=size)

    # 1. The box model
    parts = [head("The box model"), rect(20, 62, 600, 400, "#fef3c7", AMBER[1], 3, extra='stroke-dasharray="10 7"'),
             text(320, 92, "margin", size=23, bold=True), rect(80, 108, 480, 308, "#dbeafe", BLUE[1], 12),
             text(320, 134, "border", size=23, bold=True), rect(130, 152, 380, 220, "#dcfce7"),
             text(320, 188, "padding", size=23, bold=True), rect(190, 212, 260, 108, "#ffffff", GREEN[1], 3),
             text(320, 260, "content", size=23, bold=True), text(320, 296, "Hello", size=28)]
    write("css-box-model.svg", svg("The box model: content in the middle, then padding, then the border, then margin", parts))

    # 2. Borders
    parts = [head("The parts of border"), *panel(62, "border", "6px solid navy", 26)]
    for i, (s, say) in enumerate([("6px", "width"), ("solid", "style"), ("navy", "colour")]):
        x = 20 + i * 206
        parts += [box(x, 138, 188, 86, [AMBER, BLUE, PURPLE][i], rx=10), text(x + 94, 176, s, size=26, bold=True, mono=True), text(x + 94, 208, say, size=21)]
    for i, (name, dash) in enumerate([("solid", ""), ("dashed", "18 10"), ("dotted", "1 14")]):
        x = 24 + i * 206
        cap = ' stroke-linecap="round"' if name == "dotted" else ""
        parts += [rect(x, 262, 180, 120, "#ffffff", INK, 8, extra=f'stroke-dasharray="{dash}"{cap}'), text(x + 90, 330, "Aa", size=36),
                  text(x + 90, 424, name, size=23, bold=True, mono=True)]
    parts.append(text(320, 464, "No style means no line.", size=20))
    write("css-borders.svg", svg("The parts of border: width, style and colour. Three boxes show solid, dashed and dotted lines", parts))

    # 3. Padding
    parts = [head("Padding: space inside"), rect(30, 82, 250, 130, "#ffffff", INK, 5), text(36, 112, "No room here", size=24, anchor="start"),
             text(155, 244, "padding: 0", size=20, mono=True), rect(360, 82, 250, 130, "#dcfce7", INK, 5), rect(400, 122, 170, 50, "#ffffff"),
             text(485, 155, "Room here", size=24), text(485, 244, "padding: 40px", size=20, mono=True),
             *panel(270, "padding", "5px 10px 15px 20px"), rect(220, 364, 200, 70, "#dcfce7", INK, 4), text(320, 407, "content", size=22),
             text(320, 354, "1. top 5px", size=20), text(430, 406, "2. right 10px", size=20, anchor="start"),
             text(320, 462, "3. bottom 15px", size=20), text(210, 406, "4. left 20px", size=20, anchor="end")]
    write("css-padding.svg", svg("Padding is the space between content and border. Four values go clockwise: top, right, bottom, left", parts))

    # 4. Margin
    parts = [head("Margin: space outside"), box(170, 66, 300, 60, BLUE, rx=0), text(320, 104, "Box one", size=22),
             arrow("M320 132V184", head=False), text(336, 165, "margin", size=20, anchor="start", bold=True),
             box(170, 190, 300, 60, BLUE, rx=0), text(320, 228, "Box two", size=22),
             *panel(278, "margin", "0 auto", 26), rect(20, 356, 600, 90, "#f1f5f9", LINE, 2), box(220, 371, 200, 60, AMBER, rx=0),
             text(320, 409, "width: 200px", size=20, mono=True), text(120, 408, "auto", size=24, bold=True, mono=True),
             text(520, 408, "auto", size=24, bold=True, mono=True), text(320, 472, "Equal space on both sides", size=20)]
    write("css-margin.svg", svg("Margin pushes two boxes apart. margin: 0 auto centres a box with a width, with equal space on both sides", parts))

    # 5. Width and max-width
    parts = [head("width and max-width")]
    for x, name, w, say in [(60, "width: 500px", 270, "Too wide: it sticks out"), (380, "max-width: 500px", 180, "Shrinks to fit")]:
        parts += [rect(x, 70, 200, 290, "#ffffff", INK, 6, rx=20), text(x + 100, 110, "phone", size=20, fill=LINE),
                  box(x + 10, 150, w, 90, GREEN if w == 180 else RED, rx=0), text(x + 100, 203, "box", size=24),
                  text(x + 100, 398, name, size=21, bold=True, mono=True), text(x + 100, 434, say, size=20)]
    write("css-width-height.svg", svg("On a phone, a box with width 500px is too wide for the screen, but a box with max-width 500px shrinks to fit", parts))

    # 6. box-sizing
    parts = [head("box-sizing"), text(320, 76, "width: 200px; padding: 20px; border: 5px", size=21, mono=True)]
    for y, name, total, say in [(104, "content-box (usual)", 250, "250px wide"), (284, "border-box", 200, "200px wide")]:
        w = total * 2
        x = 320 - w / 2
        parts += [text(320, y + 16, name, size=23, bold=True, mono=True), rect(x + 5, y + 36, w - 10, 70, "#dcfce7", INK, 10),
                  rect(x + 50, y + 51, w - 100, 40, "#ffffff"), text(320, y + 78, "content", size=20),
                  arrow(f"M{x} {y + 130}H{x + w}", head=False), arrow(f"M{x} {y + 120}v20", head=False),
                  arrow(f"M{x + w} {y + 120}v20", head=False), text(320, y + 162, say, size=22, bold=True)]
    write("css-box-sizing.svg", svg("With width 200px, padding 20px and border 5px, the box is 250px wide by default and 200px wide with border-box", parts))

    # 7. Corners and shadows
    parts = [head("Corners and shadows"), text(320, 76, "border-radius", size=23, bold=True, mono=True)]
    for i, (val, rx) in enumerate([("0", 0), ("16px", 24), ("50%", 60)]):
        x = 70 + i * 190
        parts += [rect(x, 94, 120, 120, AMBER[0], AMBER[1], 4, rx=rx), text(x + 60, 244, val, size=22, mono=True)]
    parts += [rect(228, 280, 200, 90, "#94a3b8", rx=8, extra='style="filter:blur(5px)"'), box(220, 272, 200, 90, BLUE, rx=8),
              *panel(396, "box-shadow", "8px 8px 10px gray"), text(320, 476, "right, down, blur, colour", size=20)]
    write("css-corners-shadows.svg", svg("border-radius rounds corners and 50% makes a circle. box-shadow takes right, down, blur and colour", parts))

    # 8. Profile card
    parts = [head("A profile card"), rect(188, 72, 280, 340, "#cbd5e1", rx=20), box(180, 64, 280, 340, WHITE, rx=20),
             f'<circle cx="320" cy="152" r="56" fill="{TEAL[0]}" stroke="{TEAL[1]}" stroke-width="5"/>', text(320, 162, "photo", size=22),
             text(320, 256, "Sam Lee", size=36, bold=True), text(320, 304, "I like to draw.", size=22), text(320, 336, "I am 13.", size=22),
             arrow("M140 380H206", width=4), text(132, 387, "padding", size=21, anchor="end", bold=True),
             arrow("M560 230H468", width=4), text(570, 214, "margin", size=20, anchor="middle", bold=True),
             text(320, 446, "One box for one topic.", size=22, bold=True)]
    write("css-profile-card.svg", svg("A profile card with a round photo, a name and two lines of text in one box with rounded corners and a shadow", parts))


def section_6():
    """Section 6, Backgrounds (new files css-background-image.svg and so on)."""
    def head(s):
        return text(320, 40, s, size=26, bold=True)

    def rect(x, y, w, h, fill, stroke="none", sw=0, rx=0):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

    def photo(x, y, w, h):
        """The sample picture: a sun over two hills, 3 wide by 2 tall, drawn to fit w by h."""
        return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 150 100" preserveAspectRatio="none"><rect width="150" height="100" fill="#7dd3fc"/>'
                '<circle cx="75" cy="38" r="20" fill="#fde047"/><path d="M0 72Q38 44 82 100H0z" fill="#16a34a"/><path d="M50 100Q104 46 150 74V100z" fill="#15803d"/></svg>')

    def window(x, y, w, h, *inside):
        """A box that cuts off whatever sticks out of it (a nested svg clips its content), with a frame on top."""
        return f'<svg x="{x}" y="{y}" width="{w}" height="{h}">' + "".join(inside) + "</svg>" + rect(x, y, w, h, "none", INK, 4)

    def stops(gid, kind, attrs, *pairs):
        return f'<{kind}Gradient id="{gid}" {attrs}>' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in pairs) + f"</{kind}Gradient>"

    def cap(x, y, s, size=20, mono=True):
        return text(x, y, s, size=size, bold=mono, mono=mono)

    # 1. A picture behind the content
    parts = [head("A picture behind the content"), rect(20, 90, 170, 140, "#ffffff", INK, 4), text(105, 170, "Hello", size=34, bold=True),
             text(212, 172, "+", size=40, bold=True), window(234, 90, 170, 140, photo(-20, 0, 210, 140)), text(427, 172, "=", size=40, bold=True),
             window(450, 90, 170, 140, photo(-20, 0, 210, 140)), text(535, 170, "Hello", size=34, bold=True),
             text(105, 264, "content", size=22), text(319, 264, "picture", size=22), text(535, 264, "picture behind", size=22),
             *code_panel(20, 300, 600, 92, [[("background-image", PROP), (":", PUN)], [('  url("hills.jpg")', VAL), (";", PUN)]], size=24),
             text(320, 440, "The file name goes inside url( ).", size=22, bold=True)]
    write("css-background-image.svg", svg("A box with the word Hello plus a picture gives the word Hello with the picture behind it", parts))

    # 2. Repeat, no-repeat, cover and contain
    parts = [head("The same picture, four ways"),
             window(30, 66, 270, 130, *[photo(i * 75, j * 50, 75, 50) for i in range(4) for j in range(3)]),
             window(340, 66, 270, 130, photo(0, 0, 75, 50)),
             window(30, 270, 270, 130, photo(0, -25, 270, 180)), window(340, 270, 270, 130, photo(37, 0, 195, 130)),
             cap(165, 226, "repeat"), text(165, 250, "fills the box with tiles", size=20), cap(475, 226, "no-repeat"), text(475, 250, "shows once", size=20),
             cap(165, 430, "cover"), text(165, 456, "full box, parts cut off", size=20), cap(475, 430, "contain"), text(475, 456, "whole picture, gaps", size=20)]
    write("css-background-size.svg", svg("The same picture repeated, shown once, with cover and with contain", parts))

    # 3. Linear gradients
    rg = [(0, "red"), (1, "gold")]
    parts = [head("linear-gradient: a straight line"),
             "<defs>" + stops("lg1", "linear", 'x1="0" y1="0" x2="0" y2="1"', *rg) + stops("lg2", "linear", 'x1="0" y1="0" x2="1" y2="0"', *rg)
             + stops("lg3", "linear", 'x1="0" y1="0" x2="1" y2="1"', *rg) + "</defs>"]
    for i, (name, a) in enumerate([("no direction", "M{c} 120V220"), ("to right", "M{l} 170H{r}"), ("to bottom right", "M{l} 125L{r} 215")]):
        x = 20 + i * 206
        parts += [rect(x, 80, 188, 180, f"url(#lg{i + 1})", INK, 4), arrow(a.format(c=x + 94, l=x + 50, r=x + 132), color=INK, width=6), text(x + 94, 292, name, size=21, bold=True)]
    parts += [*code_panel(20, 320, 600, 92, [[("background-image", PROP), (":", PUN)], [("  linear-gradient(to right, red, gold)", VAL), (";", PUN)]], size=22),
              text(320, 452, "Direction first, then the colours.", size=22, bold=True)]
    write("css-linear-gradient.svg", svg("Three gradients from red to gold: top to bottom, left to right and corner to corner", parts))

    # 4. Radial gradients. Each reaches the corner of its box, as CSS does (farthest-corner)
    parts = [head("radial-gradient: from the middle"),
             "<defs>" + stops("rg1", "radial", 'cx="0.5" cy="0.5" r="0.707"', (0, "gold"), (1, "red"))
             + stops("rg2", "radial", 'gradientUnits="userSpaceOnUse" cx="320" cy="160" r="111"', (0, "gold"), (1, "red"))
             + stops("rg3", "radial", 'gradientUnits="userSpaceOnUse" cx="526" cy="160" r="111"', (0.5, "gold"), (1, "red")) + "</defs>"]
    for i, (a, b) in enumerate([("gold, red", "oval"), ("circle, gold, red", "round"), ("circle, gold 50%, red", "bigger middle")]):
        x = 20 + i * 206
        parts += [rect(x, 100, 188, 120, f"url(#rg{i + 1})", INK, 4), text(x + 94, 254, b, size=22, bold=True)]
    parts += [*code_panel(20, 286, 600, 92, [[("background-image", PROP), (":", PUN)], [("  radial-gradient(circle, gold 50%, red)", VAL), (";", PUN)]], size=22),
              text(320, 418, "First colour: the middle. Last colour: the edge.", size=22, bold=True),
              text(320, 452, "50% keeps gold up to halfway out.", size=20)]
    write("css-radial-gradient.svg", svg("Three radial gradients from gold to red: an oval, a circle and a circle with a bigger gold middle", parts))

    # 5. Text on a picture
    parts = [head("Text on a picture")]
    for y, fill, name in [(200, None, "3. picture"), (136, "#000000", "2. overlay"), (72, "#ffffff", "1. text")]:
        shape = f"M40 {y + 50}L110 {y}H330L260 {y + 50}z"
        parts += [f'<path d="{shape}" fill="{fill or "#7dd3fc"}" fill-opacity="{0.6 if y == 136 else 1}" stroke="{INK}" stroke-width="3"/>', text(360, y + 34, name, size=22, anchor="start", bold=True)]
        if fill is None:
            parts.append(f'<circle cx="190" cy="{y + 24}" r="14" fill="#fde047"/>')
    parts += [text(185, 106, "Beach", size=24, bold=True), text(500, 106, "on top", size=20, anchor="start"), text(500, 234, "at the back", size=20, anchor="start"),
              window(30, 290, 270, 120, photo(0, -30, 270, 180)), text(165, 362, "Beach", size=40, bold=True, fill="#ffffff"),
              window(340, 290, 270, 120, photo(0, -30, 270, 180), '<rect width="270" height="120" fill="#000000" fill-opacity="0.6"/>'),
              text(475, 362, "Beach", size=40, bold=True, fill="#ffffff"),
              text(165, 444, "Hard to read", size=22, bold=True, fill=RED[1]), text(475, 444, "Easy to read", size=22, bold=True, fill=GREEN[1])]
    write("css-text-on-picture.svg", svg("Three layers, text, overlay and picture. White text is easier to read with a dark overlay", parts))

    # 6. Event banner
    parts = [head("An event banner"), "<defs>" + stops("eb", "linear", 'x1="0" y1="0" x2="0" y2="1"', (0, "lightyellow"), (1, "gold")) + "</defs>",
             window(150, 66, 460, 210, photo(0, -45, 460, 307), '<rect width="460" height="210" fill="#000000" fill-opacity="0.6"/>'),
             text(380, 166, "Summer Fair", size=48, bold=True, fill="#ffffff"), text(380, 214, "Saturday 10am", size=28, fill="#ffffff"),
             rect(150, 276, 460, 110, "url(#eb)", INK, 4), text(380, 341, "Games and food", size=28)]
    def light(y, x):   # a label line that turns white, with a white head, where it crosses the dark picture
        return (f'<path d="M136 {y}H150" stroke="{LINE}" stroke-width="4"/><path d="M150 {y}H{x - 12}" stroke="#ffffff" stroke-width="4"/>'
                f'<path d="M{x - 14} {y - 9}L{x} {y}L{x - 14} {y + 9}z" fill="#ffffff"/>')

    parts += [text(130, 100, "picture and", size=20, bold=True, anchor="end"), text(130, 124, "overlay", size=20, bold=True, anchor="end"), light(104, 184),
              text(130, 157, "text", size=20, bold=True, anchor="end"), light(150, 224),
              text(130, 338, "gradient", size=20, bold=True, anchor="end"), arrow("M136 331H184", width=4)]
    parts += [text(320, 440, "Big words, a dark picture and a clear message.", size=22, bold=True)]
    write("css-event-banner.svg", svg("An event banner with white words on a darkened picture, above a box with a pale yellow gradient", parts))


def section_7():
    """Section 7, Hover and Simple Effects (new files css-hover-state.svg and so on)."""
    NAVY, ORANGE = "#000080", "#ffa500"

    def head(s):
        return text(320, 40, s, size=26, bold=True)

    def btn(cx, cy, s, fill=NAVY, ink="#ffffff", w=150, h=60, more="", size=26):
        return (f'<g {more}><rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="8" fill="{fill}"/>'
                + text(cx, cy + size * 0.35, s, size=size, bold=True, fill=ink) + "</g>")

    def ptr(x, y, k=1.0):
        """The arrow mouse pointer. Its tip is at x, y."""
        return f'<path transform="translate({x} {y}) scale({k})" d="M0 0V34L8 27L14 40L21 37L15 24H26z" fill="#ffffff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'

    def hand(x, y, k=1.0):
        """The hand pointer. The fingertip is at x, y."""
        return (f'<path transform="translate({x} {y}) scale({k})" d="M-5 5a5 5 0 0 1 10 0V22a5 5 0 0 1 9 1a5 5 0 0 1 9 2a5 5 0 0 1 8 4V42Q31 58 18 58H6Q-2 58 -7 48L-17 33a5 5 0 0 1 8 -6L-5 32z" '
                f'fill="#ffffff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')

    # 1. Normal and hover
    parts = [head("Normal and hover"), btn(165, 140, "Play", w=190, h=80, size=32), btn(475, 140, "Play", ORANGE, "#000000", w=190, h=80, size=32), arrow("M280 140H360", width=6),
             ptr(530, 152), text(165, 220, "normal", size=24, bold=True), text(475, 244, "mouse over it", size=24, bold=True),
             *code_panel(90, 274, 460, 126, [css_line("button:hover"), css_line(prop="background-color", val="orange", indent="  "), [("}", PUN)]], size=24),
             text(320, 446, "Used only while the mouse is over the button.", size=22, bold=True)]
    write("css-hover-state.svg", svg("A navy button turns orange while the mouse is over it", parts))

    # 2. Focus
    parts = [head("Focus: where am I on the page?")]
    for i, w in enumerate(["Home", "Games", "Help"]):
        parts.append(btn(120 + i * 200, 180, w))
    parts += [f'<rect x="237" y="142" width="166" height="76" rx="13" fill="none" stroke="{ORANGE}" stroke-width="7"/>',
              arrow("M130 132Q220 74 304 126", width=5), arrow("M336 126Q420 74 508 132", width=5),
              *[f'<rect x="{x - 34}" y="70" width="68" height="36" rx="6" fill="#f1f5f9" stroke="{INK}" stroke-width="3"/>' + text(x, 95, "Tab", size=20, bold=True) for x in (220, 420)],
              text(320, 254, "selected", size=24, bold=True),
              *code_panel(90, 282, 460, 126, [css_line("button:focus"), css_line(prop="outline", val="3px solid orange", indent="  "), [("}", PUN)]], size=24),
              text(320, 450, "The Tab key moves the focus to the next button.", size=22, bold=True)]
    write("css-focus-outline.svg", svg("Three buttons. The Tab key moves the focus, and the selected button has an orange outline", parts))

    # 3. first-child and nth-child
    parts = [head("Pick by place")]
    for i, (a, b, on) in enumerate([("li:", "first-child", {1}), ("li:", "nth-child(3)", {3}), ("li:", "nth-child(even)", {2, 4, 6})]):
        x = 20 + i * 206
        parts += [text(x + 94, 82, a, size=20, bold=True, mono=True), text(x + 94, 106, b, size=20, bold=True, mono=True)]
        for n in range(1, 7):
            y = 122 + (n - 1) * 46
            parts += [f'<rect x="{x}" y="{y}" width="188" height="42" rx="4" fill="{"#fcd34d" if n in on else "#f1f5f9"}" stroke="{INK if n in on else "#94a3b8"}" stroke-width="{3 if n in on else 2}"/>',
                      text(x + 94, y + 29, f"item {n}", size=22, bold=n in on)]
    parts.append(text(320, 442, "Counting starts at 1. Even is 2, 4, 6. Odd is 1, 3, 5.", size=22, bold=True))
    write("css-nth-child.svg", svg("Three lists. first-child picks item 1, nth-child(3) picks item 3 and nth-child(even) picks items 2, 4 and 6", parts))

    # 4. Cursor shapes
    parts = [head("Cursor shapes")]
    shapes = [("default", "the normal arrow", ptr(142, 82, 1.7)), ("pointer", "you can click", hand(466, 78, 1.35)),
              ("help", "extra information", ptr(128, 272, 1.7) + text(198, 322, "?", size=52, bold=True)),
              ("not-allowed", "you cannot use it", f'<circle cx="475" cy="306" r="32" fill="#ffffff" stroke="{RED[1]}" stroke-width="9"/><path d="M453 284L497 328" stroke="{RED[1]}" stroke-width="9"/>')]
    for i, (a, b, art) in enumerate(shapes):
        x, y = 20 + (i % 2) * 310, 62 + (i // 2) * 190
        parts += [f'<rect x="{x}" y="{y}" width="290" height="176" rx="12" fill="#f8fafc" stroke="{BLUE[1]}" stroke-width="3"/>', art,
                  text(x + 145, y + 132, a, size=24, bold=True, mono=True), text(x + 145, y + 160, b, size=20)]
    parts.append(text(320, 464, "The shape is a clue. It does not make a link.", size=22, bold=True))
    write("css-cursor-shapes.svg", svg("Four cursor shapes: default arrow, pointer hand, help question mark and not-allowed circle", parts))

    # 5. Transition over time
    mix = lambda t: "#" + "".join(f"{round(a + (b - a) * t):02x}" for a, b in zip((0, 0, 128), (255, 165, 0)))
    parts = [head("Jump or smooth change?"), text(20, 88, "No transition", size=22, bold=True, anchor="start"), text(20, 224, "transition: 0.3s", size=22, bold=True, anchor="start", mono=True)]
    for y, vals in [(104, [0, 1, 1, 1, 1]), (240, [0, 0.25, 0.5, 0.75, 1])]:
        for i, t in enumerate(vals):
            parts.append(f'<rect x="{20 + i * 122}" y="{y}" width="112" height="60" rx="8" fill="{mix(t)}" stroke="{INK}" stroke-width="2"/>')
    parts += [arrow("M20 330H616", width=5), text(20, 364, "0s", size=22, anchor="start", bold=True), text(320, 364, "time", size=22), text(620, 364, "0.3s", size=22, anchor="end", bold=True),
              text(320, 416, "The browser fills in the colours in between.", size=22, bold=True), text(320, 448, "The mouse is over the button from 0s.", size=20)]
    write("css-transition-time.svg", svg("Without a transition a button jumps from navy to orange. With a transition it changes step by step in 0.3 seconds", parts))

    # 6. Transforms
    parts = [head("transform: size, angle and place")]
    for i, (a, b, t) in enumerate([("normal", "no change", ""), ("scale(1.3)", "bigger", "scale(1.3)"), ("rotate(20deg)", "turned", "rotate(20)"), ("translate(20px, 20px)", "moved right and down", "translate(20 20)")]):
        cx, cy = 165 + (i % 2) * 310, 124 + (i // 2) * 190
        parts += [f'<g transform="translate({cx} {cy}) {t}"><rect x="-40" y="-40" width="80" height="80" fill="#ffd700" stroke="{INK}" stroke-width="3"/>' + text(0, 10, "Hi", size=28, bold=True) + "</g>"]
        if t:
            parts.append(f'<rect x="{cx - 40}" y="{cy - 40}" width="80" height="80" fill="none" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="7 5"/>')
        parts += [text(cx, cy + 90, a, size=22, bold=True, mono=True), text(cx, cy + 116, b, size=20)]
    parts.append(text(320, 466, "The dashed line shows where the box started.", size=20, bold=True))
    write("css-transform-types.svg", svg("A box that is normal, scaled bigger, rotated and moved with translate", parts))

    # 7. Button collection
    parts = [head("A button collection"), text(262, 78, "normal", size=22, bold=True), text(500, 78, "mouse over it", size=22, bold=True)]
    rows = [("Play", "colour", dict(fill="#dc143c")), ("Grow", "scale", None), ("Tilt", "rotate", None), ("Jump", "translate", None), ("Glow", "box-shadow", None)]
    for i, (w, fx, _) in enumerate(rows):
        y = 118 + i * 70
        parts += [text(20, y + 8, fx, size=22, anchor="start", bold=True), btn(262, y, w, w=120, h=46, size=22), arrow(f"M340 {y}H400", width=5)]
        if w == "Glow":
            parts += [f'<rect x="{500 - 60 - k}" y="{y - 23 - k}" width="{120 + 2 * k}" height="{46 + 2 * k}" rx="{8 + k}" fill="{ORANGE}" fill-opacity="0.3"/>' for k in (9, 6, 3)]
        spin = {"Grow": f"translate(500 {y}) scale(1.2) translate(-500 {-y})", "Tilt": f"rotate(-8 500 {y})", "Jump": "translate(0 -9)"}.get(w)
        parts.append(btn(500, y, w, "#dc143c" if w == "Play" else NAVY, w=120, h=46, size=22, more=f'transform="{spin}"' if spin else ""))
        if w == "Jump":
            parts.append(f'<rect x="440" y="{y - 23}" width="120" height="46" rx="8" fill="none" stroke="{RED[1]}" stroke-width="2" stroke-dasharray="6 4"/>')
    parts.append(text(320, 458, "Each button gives its own feedback.", size=22, bold=True))
    write("css-button-collection.svg", svg("Five buttons with five hover effects: colour, scale, rotate, translate and box-shadow", parts))


def section_8():
    """Section 8, Simple Layout (new files css-display-types.svg and so on)."""
    GOLD, SKY = "#ffd700", "#7dd3fc"

    def head(s):
        return text(320, 40, s, size=26, bold=True)

    def rect(x, y, w, h, fill, stroke=INK, sw=3, rx=0, extra=""):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

    def tile(x, y, w, h, s, fill=GOLD, size=24):
        return rect(x, y, w, h, fill) + text(x + w / 2, y + h / 2 + size * 0.35, s, size=size, bold=True)

    def ghost(x, y, w, h):
        return rect(x, y, w, h, "none", RED[1], 3, extra='stroke-dasharray="7 5"')

    def frame(x, y, w, h):
        return rect(x, y, w, h, "#f1f5f9", "#475569", 3)

    def hill(x, y, w, h):
        """A small picture: a sun over two hills."""
        return (f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 150 100" preserveAspectRatio="none"><rect width="150" height="100" fill="#7dd3fc"/>'
                '<circle cx="60" cy="38" r="18" fill="#fde047"/><path d="M0 72Q38 44 82 100H0z" fill="#16a34a"/><path d="M50 100Q104 46 150 74V100z" fill="#15803d"/></svg>' + rect(x, y, w, h, "none"))

    def badge(x, y, w=62, h=30, size=20):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#be123c"/>' + text(x + w / 2, y + h / 2 + size * 0.35, "New", size=size, bold=True, fill="#ffffff")

    # 1. Display values
    parts = [head("Four display values")]
    for i, (name, note) in enumerate([("block", "fills the whole line"), ("inline", "as wide as the word"), ("inline-block", "side by side, with a size"), ("none", "B is hidden, C moves up")]):
        x, y = 20 + (i % 2) * 310, 62 + (i // 2) * 208
        parts += [frame(x, y, 290, 124), text(x + 145, y + 154, name, size=24, bold=True, mono=True), text(x + 145, y + 180, note, size=20)]
        if name == "block":
            parts += [tile(x + 12, y + 14, 266, 42, "A"), tile(x + 12, y + 68, 266, 42, "B")]
        elif name == "inline":
            parts += [tile(x + 12, y + 44, 34, 34, "A", SKY), tile(x + 54, y + 44, 34, 34, "B", SKY), text(x + 98, y + 69, "and more text", size=22, anchor="start")]
        elif name == "inline-block":
            parts += [tile(x + 12, y + 22, 110, 80, "A", SKY), tile(x + 134, y + 22, 110, 80, "B", SKY)]
        else:
            parts += [tile(x + 12, y + 14, 266, 42, "A"), tile(x + 12, y + 68, 266, 42, "C")]
    write("css-display-types.svg", svg("display block, inline, inline-block and none", parts))

    # 2. Centring
    parts = [head("Three things to centre")]
    rows = [("Text", ["text-align: center;"]), ("A box", ["width: 100px;", "margin: 0 auto;"]), ("A picture", ["display: block;", "margin: 0 auto;"])]
    for i, (name, code) in enumerate(rows):
        y = 58 + i * 130
        parts += [frame(20, y, 290, 118), text(334, y + 26, name, size=24, bold=True, anchor="start")]
        parts += code_panel(330, y + 38, 290, 80, [css_line(prop=c.split(": ")[0], val=c.split(": ")[1][:-1]) for c in code], size=21, pad=10)
        if i == 0:
            parts += [text(165, y + 68, "Hello", size=30, bold=True)]
        else:
            parts += [tile(115, y + 24, 100, 70, "Box") if i == 1 else hill(115, y + 24, 100, 70),
                      arrow(f"M106 {y + 59}H34", width=4), arrow(f"M224 {y + 59}H296", width=4)]
    parts.append(text(320, 468, "auto makes the space on both sides the same.", size=22, bold=True))
    write("css-centring-ways.svg", svg("Text is centred with text-align. A box and a picture are centred with margin 0 auto", parts))

    # 3. Flex row
    parts = [head("display: flex makes a row"), frame(20, 66, 180, 214)]
    parts += [tile(32, 78 + i * 66, 156, 56, c) for i, c in enumerate("ABC")]
    parts += [text(110, 310, "before", size=22, bold=True), arrow("M212 172H262", width=6), frame(276, 116, 344, 112)]
    parts += [tile(290 + i * 113, 134, 90, 76, c) for i, c in enumerate("ABC")]
    parts += [text(448, 100, "flex container (the parent)", size=22, bold=True), arrow("M391 262V222", width=4), text(391, 286, "gap", size=22, bold=True),
              arrow("M561 262V214", width=4), text(561, 286, "flex item", size=22, bold=True),
              *code_panel(120, 318, 400, 154, [css_line(".row"), css_line(prop="display", val="flex", indent="  "), css_line(prop="gap", val="20px", indent="  "), [("}", PUN)]], size=23)]
    write("css-flex-row.svg", svg("Boxes A, B and C under each other, then side by side in a flex container with a gap", parts))

    # 4. justify-content and align-items
    parts = [text(320, 32, "justify-content: left to right", size=24, bold=True)]
    for i, (name, xs) in enumerate([("flex-start", (0, 48, 96)), ("center", (92, 140, 188)), ("flex-end", (184, 232, 280)), ("space-between", (0, 140, 280))]):
        y = 46 + i * 54
        parts += [text(20, y + 30, name, size=21, anchor="start", bold=True, mono=True), frame(284, y, 336, 44)]
        parts += [tile(288 + x, y + 5, 44, 34, c, size=20) for x, c in zip(xs, "ABC")]
    parts.append(text(320, 296, "align-items: top to bottom", size=24, bold=True))
    for i, (name, dy) in enumerate([("flex-start", 6), ("center", 44), ("flex-end", 82)]):
        x = 20 + i * 206
        parts += [frame(x, 310, 188, 122), text(x + 94, 460, name, size=21, bold=True, mono=True)]
        parts += [tile(x + 14 + k * 56, 310 + dy, 48, 34, c, size=20) for k, c in enumerate("ABC")]
    write("css-flex-align.svg", svg("justify-content places items from left to right and align-items lines them up from top to bottom", parts))

    # 5. flex-wrap
    parts = [head("When the row is full"), text(320, 84, "no wrap: squashed", size=24, bold=True), frame(130, 98, 380, 84)]
    parts += [tile(138 + i * 61, 108, 57, 64, c) for i, c in enumerate("ABCDEF")]
    parts += [text(320, 228, "flex-wrap: wrap", size=24, bold=True, mono=True), frame(130, 242, 380, 166)]
    parts += [tile(140 + (i % 3) * 122, 252 + (i // 3) * 76, 114, 68, c, GOLD if i < 3 else SKY) for i, c in enumerate("ABCDEF")]
    parts.append(text(320, 446, "D, E and F move to a new line.", size=22, bold=True))
    write("css-flex-wrap.svg", svg("Six boxes squashed into one row, then wrapped onto two lines with flex-wrap", parts))

    # 6. Position
    parts = [head("Three position values")]
    for i, (name, a, b) in enumerate([("relative", "moves from its", "normal place"), ("absolute", "an exact spot", "on the parent"), ("sticky", "stays at the top", "as you scroll")]):
        x = 20 + i * 206
        parts += [frame(x, 66, 188, 270), text(x + 94, 372, name, size=24, bold=True, mono=True), text(x + 94, 404, a, size=21), text(x + 94, 430, b, size=21)]
    parts += [tile(34, 84, 90, 50, "A"), ghost(34, 150, 90, 50), tile(34, 216, 90, 50, "C"), tile(104, 164, 90, 50, "B", SKY),
              hill(240, 126, 160, 120), badge(330, 134),
              *[rect(446, y, w, 14, "#cbd5e1", "none", 0) for y, w in [(140, 150), (168, 120), (196, 150), (224, 100), (252, 150), (280, 130)]],
              rect(434, 68, 184, 46, GOLD), text(526, 99, "Menu", size=24, bold=True), arrow("M604 312V150", width=5),
              text(320, 466, "The dashed line shows the old space of B.", size=20, bold=True)]
    write("css-position-types.svg", svg("relative moves a box, absolute puts a badge on a picture, sticky keeps a menu at the top", parts))

    # 7. Photo gallery at two widths
    parts = [head("One gallery, two screens"), frame(20, 104, 400, 190), text(220, 146, "My Photos", size=26, bold=True), frame(460, 72, 160, 310), text(540, 112, "My Photos", size=22, bold=True)]
    parts += [hill(35 + i * 95, 176, 85, 85) for i in range(4)] + [badge(66, 180, 50, 25, 18)]
    parts += [hill(474 + (i % 2) * 70, 136 + (i // 2) * 74, 62, 62) for i in range(4)] + [badge(492, 139, 41, 22, 16)]
    parts += [text(220, 332, "wide screen: one row", size=22, bold=True), text(540, 414, "phone: two rows", size=20, bold=True), text(320, 458, "The CSS is the same. The photos wrap.", size=22, bold=True)]
    write("css-photo-gallery.svg", svg("A photo gallery with four photos in one row on a wide screen and two rows on a phone", parts))


def section_9():
    """Section 9, Final Project: Page Makeover (new files css-style-guide.svg and so on)."""
    ICE, NAVY, GOLD, INDIGO, HOT = "#f0ffff", "#000080", "#ffd700", "#4b0082", "#ff69b4"
    BRIGHT = {"page": ICE, "text": NAVY, "head": NAVY, "title": "#ffffff", "link": GOLD, "card": "#ffffff", "line": "#94a3b8", "btn": GOLD, "ink": NAVY, "rx": 10}
    DARK = {"page": "#000000", "text": "#ffffff", "head": INDIGO, "title": "#ffffff", "link": HOT, "card": "#222222", "line": HOT, "btn": HOT, "ink": "#000000", "rx": 0}
    PLAIN = {"page": "#ffffff", "text": "#000000", "head": "none", "title": "#000000", "link": "#0000ee", "card": "none", "line": "none", "btn": "#e5e7eb", "ink": "#000000", "rx": 0}

    def head(s):
        return text(320, 40, s, size=26, bold=True)

    def rect(x, y, w, h, fill, stroke="none", sw=0, rx=0):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

    def club(x, y, w, k, bodyk=None, mono=False):
        """A small Pet Club page, w wide and w * 1.05 high. k: the colours of the parts."""
        h, cw = w * 1.05, (w - 40) / 3
        fs = max(20, w * 0.1)
        out = [rect(x, y, w, h, k["page"], INK, 3), rect(x + 2, y + 2, w - 4, h * 0.36, k["head"]),
               text(x + 12, y + h * 0.17, "Pet Club", size=fs, bold=True, anchor="start", fill=k["title"], mono=mono),
               text(x + 12, y + h * 0.31, "Home  Pets", size=20, anchor="start", fill=k["link"], mono=mono)]
        for i, n in enumerate(("Dog", "Cat", "Fish")):
            cx = x + 10 + i * (cw + 10)
            out += [rect(cx, y + h * 0.43, cw, h * 0.26, k["card"], k["line"], 2, k["rx"]), text(cx + cw / 2, y + h * 0.43 + h * 0.13 + 7, n, size=20, bold=True, fill=k["text"], mono=mono)]
        return out + [rect(x + 10, y + h * 0.77, w * 0.4, h * 0.17, k["btn"], INK if k is PLAIN else "none", 1, k["rx"] / 2), text(x + 10 + w * 0.2, y + h * 0.77 + h * 0.085 + 7, "Join", size=20, bold=True, fill=k["ink"], mono=mono)]

    # 1. Style guide
    parts = [head("Plan first, then style"), rect(20, 64, 290, 366, "#fffbeb", "#b45309", 3, 12), text(165, 100, "Style guide", size=26, bold=True)]
    for i, (c, n, use) in enumerate([(ICE, "azure", "page"), (NAVY, "navy", "text, header"), (GOLD, "gold", "accent")]):
        y = 118 + i * 62
        parts += [rect(38, y, 50, 50, c, INK, 2, 8), text(102, y + 22, n, size=22, bold=True, anchor="start"), text(102, y + 46, use, size=20, anchor="start", fill=LINE)]
    parts += [text(38, 336, "Font:", size=22, bold=True, anchor="start"), f'<text x="110" y="336" font-size="22" font-family="Verdana, \'DejaVu Sans\', sans-serif" fill="{INK}">Verdana</text>',
              text(38, 376, "Spacing:", size=22, bold=True, anchor="start"), text(146, 376, "20px", size=22, anchor="start"), rect(38, 392, 60, 10, "#b45309"),
              arrow("M320 240H352", width=6), *club(366, 110, 254, BRIGHT), text(493, 412, "The page follows it", size=22, bold=True),
              text(320, 466, "Few colours, one font, the same spacing.", size=22, bold=True)]
    write("css-style-guide.svg", svg("A style guide with three colours, a font and a spacing, and the page that follows it", parts))

    # 2. Inherit
    parts = [head("What inherits from body?"), *code_panel(20, 62, 600, 92, [css_line("body", "color", "navy"), css_line("body", "font-family", "Verdana")], size=23, pad=12)]
    parts += [arrow("M165 160V188", width=5), rect(20, 196, 290, 200, "#ecfdf5", GREEN[1], 3, 12), text(165, 228, "Inherit the style", size=22, bold=True, fill=GREEN[1])]
    parts += [text(165, 272, "Heading", size=30, bold=True, fill=NAVY), text(165, 314, "Paragraph text", size=22, fill=NAVY), text(165, 354, "List item", size=22, fill=NAVY)]
    parts += [rect(330, 196, 290, 200, "#fff7ed", AMBER[1], 3, 12), text(475, 228, "Keep their own", size=22, bold=True, fill=AMBER[1]),
              '<text x="475" y="282" font-size="24" font-family="Arial, sans-serif" text-anchor="middle" fill="#0000ee" text-decoration="underline">A link</text>',
              rect(415, 312, 120, 48, "#e5e7eb", "#475569", 2, 5), text(475, 343, "A button", size=20, fill="#000000")]
    parts += [text(320, 432, "Give links and buttons their own rules.", size=22, bold=True), text(320, 462, "A link takes the font, but keeps its own colour.", size=20, fill=LINE)]
    write("css-inherit.svg", svg("Headings, paragraphs and list items inherit the colour of body. Links and buttons need their own rules", parts))

    # 3. Order of a makeover
    parts = [head("Style a page in this order")]
    one = {**PLAIN, "page": ICE, "text": NAVY, "title": NAVY}
    two = {**one, "head": NAVY, "title": "#ffffff", "link": GOLD, "card": "#ffffff", "line": "#94a3b8"}
    for i, (k, n, a, b) in enumerate([(one, "1. Base", "body: font", "and colours"), (two, "2. Big parts", "header", "and cards"), (BRIGHT, "3. Details", "links, button", "and corners")]):
        x = 14 + i * 212
        kk = {**k, "link": "#0000ee"} if i == 0 else ({**k, "link": "#6b7cff"} if i == 1 else k)
        parts += [*club(x, 76, 188, kk), text(x + 94, 318, n, size=24, bold=True), text(x + 94, 350, a, size=21), text(x + 94, 376, b, size=21)]
        if i < 2:
            parts.append(arrow(f"M{x + 189} 175H{x + 209}", width=5))
    parts.append(text(320, 440, "Press Run after every rule.", size=24, bold=True))
    write("css-makeover-order.svg", svg("Style a page in three steps: base styles, big parts, small details", parts))

    # 4. One HTML, two stylesheets
    parts = [head("One HTML page, two looks"), box(210, 58, 220, 48, BLUE, rx=8), text(320, 90, "index.html", size=24, bold=True, mono=True),
             arrow("M250 110L185 142", width=5), arrow("M390 110L455 142", width=5), *club(34, 152, 252, BRIGHT), *club(354, 152, 252, DARK, mono=True),
             text(160, 446, "bright styles.css", size=22, bold=True), text(480, 446, "dark styles.css", size=22, bold=True)]
    write("css-two-makeovers.svg", svg("The same HTML page with a bright stylesheet and with a dark stylesheet", parts))

    # 5. Four checks
    parts = [head("Four checks for every page")]
    for i, (n, note) in enumerate([("1. Contrast", "easy to read"), ("2. Phone width", "nothing squashed"), ("3. Hover", "changes under the mouse"), ("4. Focus", "Tab shows an outline")]):
        x, y = 20 + (i % 2) * 310, 60 + (i // 2) * 208
        parts += [rect(x, y, 290, 192, "#f1f5f9", "#475569", 3, 12), text(x + 145, y + 34, n, size=24, bold=True), text(x + 145, y + 178, note, size=21)]
        if i == 0:
            parts += [rect(x + 20, y + 56, 118, 60, "#ffffff", INK, 2, 6), text(x + 79, y + 96, "Hello", size=28, bold=True, fill="#d1d5db"), text(x + 79, y + 145, "no", size=22, bold=True, fill=RED[1]),
                      rect(x + 152, y + 56, 118, 60, "#ffffff", INK, 2, 6), text(x + 211, y + 96, "Hello", size=28, bold=True, fill=NAVY), text(x + 211, y + 145, "yes", size=22, bold=True, fill=GREEN[1])]
        elif i == 1:
            parts += [rect(x + 100, y + 48, 90, 104, "#ffffff", INK, 4, 10)] + [rect(x + 110 + (j % 2) * 37, y + 58 + (j // 2) * 42, 32, 36, GOLD, INK, 2, 4) for j in range(3)]
        elif i == 2:
            parts += [rect(x + 20, y + 68, 110, 52, GOLD, INK, 2, 6), text(x + 75, y + 102, "Join", size=24, bold=True), rect(x + 160, y + 68, 110, 52, "#fb923c", INK, 2, 6), text(x + 215, y + 102, "Join", size=24, bold=True),
                      f'<path transform="translate({x + 246} {y + 100}) scale(1.5)" d="M0 0V24L6 18L10 28L15 26L11 16H19Z" fill="#ffffff" stroke="{INK}" stroke-width="2"/>']
        else:
            parts += [rect(x + 20, y + 68, 110, 52, GOLD, INK, 2, 6), text(x + 75, y + 102, "Join", size=24, bold=True), rect(x + 150, y + 58, 130, 72, "none", "#c2410c", 6, 8), rect(x + 160, y + 68, 110, 52, GOLD, INK, 2, 6), text(x + 215, y + 102, "Help", size=24, bold=True)]
    write("css-page-checks.svg", svg("Four checks for a page: contrast, phone width, hover and focus", parts))

    # 6. The makeover steps
    parts = [head("The makeover steps")]
    for i, (n, note, col) in enumerate([("Plan", "write a style guide", BLUE), ("Style", "body, big parts, details", PURPLE), ("Check", "contrast, phone, Tab", GREEN), ("Fix", "one thing at a time", AMBER)]):
        x, y = [(20, 80), (340, 80), (340, 280), (20, 280)][i]
        parts += [box(x, y, 280, 116, col, rx=14, sw=4), text(x + 140, y + 48, f"{i + 1}. {n}", size=30, bold=True, fill=col[1]), text(x + 140, y + 86, note, size=22)]
    parts += [arrow("M302 138H336", width=6), arrow("M480 200V274", width=6), arrow("M338 316H304", width=6), arrow("M302 362H336", width=6),
              text(320, 446, "After a fix, check the page again.", size=24, bold=True)]
    write("css-makeover-loop.svg", svg("Plan, style, check and fix. After a fix, check again", parts))


def web_layers():
    """The three layers of a web page (new file css-web-layers.svg): JavaScript on top, CSS in the middle, HTML at the bottom."""
    rows = [(70, AMBER, "JavaScript", "behaviour: what the page does", "A button that adds to a score"),
            (190, GREEN, "CSS", "presentation: how it looks", "Colours, fonts and spacing"),
            (310, BLUE, "HTML", "structure: what is on the page", "Headings, text, pictures, links")]
    parts = [text(320, 40, "The layers of a web page", size=26, bold=True)]
    for y, col, name, role, eg in rows:
        thick = 6 if name == "CSS" else 3
        parts += [box(20, y, 600, 100, col, rx=12, sw=thick),
                  text(40, y + 42, name, size=30, anchor="start", bold=True, fill=col[1]),
                  text(40, y + 72, role, size=21, anchor="start", bold=True),
                  text(600, y + 42, eg, size=19, anchor="end", fill=LINE)]
    parts += [f'<rect x="440" y="240" width="160" height="38" rx="19" fill="{GREEN[1]}"/>',
              text(520, 266, "This course", size=21, bold=True, fill="#ffffff"),
              arrow("M320 305V292", width=4), arrow("M320 185V172", width=4),
              text(320, 440, "Each layer sits on the one below it.", size=22, bold=True),
              text(320, 468, "A page needs HTML first. CSS and JavaScript are added on top.", size=19, fill=LINE)]
    write("css-web-layers.svg", svg("Three layers of a web page. At the bottom, HTML is the structure: what is on the page. In the middle, CSS is the presentation: how it looks. On top, JavaScript is the behaviour: what the page does. This course teaches the CSS layer", parts))


NAMED = ["red", "orange", "gold", "yellow", "lime", "green", "darkgreen", "teal", "aqua", "turquoise", "skyblue", "blue",
         "navy", "indigo", "purple", "violet", "orchid", "pink", "hotpink", "crimson", "coral", "salmon", "maroon", "brown",
         "saddlebrown", "tan", "beige", "ivory", "honeydew", "lavender", "white", "silver", "darkgray", "gray", "darkslategray", "black"]


def colour_names():
    """36 common colour names, each with a swatch, its name and its hex code (new file css-named-colours.svg). Hex from matplotlib's CSS4 table."""
    import matplotlib.colors as mc
    cols, rh, y0 = 3, 52, 64
    parts = [text(320, 40, "36 colour names and their hex codes", size=26, bold=True)]
    for i, n in enumerate(NAMED):
        x, y = 20 + (i % cols) * 204, y0 + (i // cols) * rh
        hx = mc.CSS4_COLORS[n].lower()
        parts += [f'<rect x="{x}" y="{y}" width="40" height="40" rx="6" fill="{hx}" stroke="#334155" stroke-width="2"/>',
                  text(x + 50, y + 18, n, size=19, anchor="start", bold=True),
                  text(x + 50, y + 38, hx, size=17, anchor="start", mono=True, fill=LINE)]
    h = y0 + (len(NAMED) // cols) * rh + 10
    parts[0:0] = []
    write("css-named-colours.svg", svg("Thirty-six CSS colour names, each beside a square of its colour and its hex code", parts, h=h))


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
    web_layers()
    colour_names()
