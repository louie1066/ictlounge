"""Draws the SVG diagrams for HTML Course 1 into images/html-course/.

Run:  python3 scripts/make_html_diagrams.py
Same look as the Python Course diagrams: white background, Arial text, thick lines, 640 wide, text 20px or larger.
Every diagram gets a <title> for screen readers; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "images" / "html-course"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#1e293b"
LINE = "#475569"
GREY = ("#e2e8f0", "#475569")
BLUE = ("#dbeafe", "#1d4ed8")
PURPLE = ("#ede9fe", "#6d28d9")
GREEN = ("#dcfce7", "#15803d")
AMBER = ("#fef3c7", "#b45309")
RED = ("#fee2e2", "#b91c1c")
WHITE = ("#ffffff", "#475569")
CODE_BG = "#0b1220"
MONO = "Consolas, 'DejaVu Sans Mono', monospace"
# Code colours (the same idea as the editor: tags blue, attributes yellow, text white, comments grey)
C_TAG, C_TEXT, C_COM = "#7dd3fc", "#f8fafc", "#94a3b8"


def svg(title, body, h=480, w=640):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, Helvetica, sans-serif">\n'
            f'  <title>{escape(title)}</title>\n'
            '  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{LINE}"/></marker></defs>\n'
            f'  <rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join("  " + b for b in body) + "\n</svg>\n")


def text(x, y, s, size=26, anchor="middle", fill=INK, bold=False, mono=False, italic=False):
    fam = f' font-family="{MONO}"' if mono else ""
    wt = ' font-weight="700"' if bold else ""
    it = ' font-style="italic"' if italic else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{wt}{it}{fam} xml:space="preserve">{escape(s)}</text>'


def box(x, y, w, h, col, rx=12, sw=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col[0]}" stroke="{col[1]}" stroke-width="{sw}"/>'


def arrow(d, color=LINE, head=True, width=4):
    m = ' marker-end="url(#a)"' if head else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{m}/>'


def code_panel(x, y, w, h, lines, size=21, pad=14):
    """A dark code box. Each line is a list of (text, colour) pieces, or a plain string (shown as tag colour)."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{CODE_BG}"/>']
    lh = size * 1.45
    for n, line in enumerate(lines):
        ty = y + pad + size + n * lh
        pieces = [(line, C_TAG)] if isinstance(line, str) else line
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        out.append(f'<text x="{x + pad}" y="{ty}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>')
    return out


def browser(x, y, w, h, tab="My page", url="my-page.html"):
    """A simple browser window: a tab with the page title, an address bar and a white page area. Returns (parts, top of page area)."""
    out = [box(x, y, w, h, ("#f1f5f9", "#475569"), rx=10),
           f'<path d="M{x + 14} {y + 42}V{y + 16}a6 6 0 0 1 6-6h{min(220, w - 80)}a6 6 0 0 1 6 6V{y + 42}" fill="#ffffff" stroke="#475569" stroke-width="2"/>',
           text(x + 26, y + 34, tab, size=18, anchor="start"),
           f'<rect x="{x + 12}" y="{y + 50}" width="{w - 24}" height="28" rx="14" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>',
           text(x + 28, y + 70, url, size=16, anchor="start", fill="#475569"),
           f'<rect x="{x + 8}" y="{y + 86}" width="{w - 16}" height="{h - 94}" rx="4" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>']
    return out, y + 86


def section_1():
    # 1. From code to page: the browser reads the HTML and shows the page
    b, top = browser(352, 120, 272, 220, tab="Space Club")
    write("html-code-to-page.svg", svg("The browser reads HTML code and shows it as a web page", [
        text(320, 44, "The browser turns HTML into a page", size=26, bold=True),
        text(160, 100, "HTML code", size=22, bold=True, fill=BLUE[1]),
        *code_panel(16, 140, 288, 180, [
            [("<h1>", C_TAG), ("Space Club", C_TEXT), ("</h1>", C_TAG)],
            [("<p>", C_TAG), ("We meet on", C_TEXT)],
            [("Fridays.", C_TEXT), ("</p>", C_TAG)],
        ], size=20),
        arrow("M306 230H346"),
        text(488, 100, "Web page", size=22, bold=True, fill=GREEN[1]),
        *b,
        text(372, top + 44, "Space Club", size=30, anchor="start", bold=True),
        text(372, top + 86, "We meet on Fridays.", size=18, anchor="start"),
        box(40, 384, 560, 60, AMBER, rx=10),
        text(320, 422, "You write the code. The browser draws the page.", size=22),
    ]))

    # 2. The parts of an element
    write("html-element-parts.svg", svg("An element is an opening tag, the content and a closing tag", [
        text(320, 50, "The parts of an element", size=28, bold=True),
        f'<rect x="40" y="150" width="560" height="96" rx="10" fill="{CODE_BG}"/>',
        text(100, 212, "<p>", size=40, fill=C_TAG, mono=True, anchor="start"),
        text(186, 212, "I like cats", size=40, fill=C_TEXT, mono=True, anchor="start"),
        text(458, 212, "</p>", size=40, fill=C_TAG, mono=True, anchor="start"),
        arrow("M128 140V108", head=False), text(128, 98, "opening tag", size=22, fill=BLUE[1], bold=True),
        arrow("M320 140V108", head=False), text(320, 98, "content", size=22, fill=GREEN[1], bold=True),
        arrow("M510 140V108", head=False), text(510, 98, "closing tag", size=22, fill=RED[1], bold=True),
        text(510, 290, "The closing tag has a /", size=20, fill=RED[1]),
        f'<path d="M60 316H580" stroke="{PURPLE[1]}" stroke-width="4"/>',
        f'<path d="M60 304V328M580 304V328" stroke="{PURPLE[1]}" stroke-width="4"/>',
        text(320, 360, "All three together are one element", size=24, bold=True, fill=PURPLE[1]),
        box(70, 392, 500, 60, GREY, rx=10),
        text(320, 430, "The p is short for paragraph.", size=22),
    ]))

    # 3. Nesting: tags close in the opposite order
    write("html-nesting.svg", svg("Nested tags: the tag opened last is closed first", [
        text(320, 44, "Tags inside tags", size=28, bold=True),
        box(30, 80, 580, 150, GREEN, rx=12),
        text(56, 116, "Right", size=24, anchor="start", bold=True, fill=GREEN[1]),
        *code_panel(56, 132, 528, 54, [[("<p>", C_TAG), ("Hi ", C_TEXT), ("<b>", "#fcd34d"), ("there", C_TEXT), ("</b>", "#fcd34d"), ("</p>", C_TAG)]], size=26),
        text(320, 214, "<b> is inside <p>, so </b> comes first", size=21),
        box(30, 256, 580, 150, RED, rx=12),
        text(56, 292, "Wrong", size=24, anchor="start", bold=True, fill=RED[1]),
        *code_panel(56, 308, 528, 54, [[("<p>", C_TAG), ("Hi ", C_TEXT), ("<b>", "#fcd34d"), ("there", C_TEXT), ("</p>", C_TAG), ("</b>", "#fcd34d")]], size=26),
        text(320, 390, "The tags cross over each other", size=21),
        text(320, 452, "Last opened, first closed.", size=24, bold=True, fill=PURPLE[1]),
    ]))

    # 4. The structure of a page: html holds head and body
    write("html-page-structure.svg", svg("A web page: html holds the head and the body. The title goes in the head, the content in the body", [
        text(320, 40, "The structure of a web page", size=26, bold=True),
        text(40, 86, "<!DOCTYPE html>", size=21, anchor="start", mono=True, fill=GREY[1]),
        text(600, 86, "says: this is HTML", size=18, anchor="end", fill=GREY[1], italic=True),
        box(30, 102, 580, 360, PURPLE, rx=14),
        text(50, 134, "<html>", size=22, anchor="start", mono=True, fill=PURPLE[1], bold=True),
        text(590, 134, "the whole page", size=18, anchor="end", fill=PURPLE[1], italic=True),
        box(56, 150, 528, 110, AMBER, rx=12),
        text(76, 180, "<head>", size=21, anchor="start", mono=True, fill=AMBER[1], bold=True),
        text(566, 180, "information about the page", size=17, anchor="end", fill=AMBER[1], italic=True),
        box(80, 194, 480, 50, WHITE, rx=8),
        f'<text x="98" y="226" font-size="20" font-family="{MONO}" xml:space="preserve"><tspan fill="{AMBER[1]}">&lt;title&gt;</tspan><tspan fill="{INK}">Space Club</tspan><tspan fill="{AMBER[1]}">&lt;/title&gt;</tspan></text>',
        box(56, 278, 528, 168, BLUE, rx=12),
        text(76, 308, "<body>", size=21, anchor="start", mono=True, fill=BLUE[1], bold=True),
        text(566, 308, "what you see on the page", size=17, anchor="end", fill=BLUE[1], italic=True),
        box(80, 322, 480, 50, WHITE, rx=8),
        text(98, 354, "<h1>Space Club</h1>", size=20, anchor="start", mono=True),
        box(80, 382, 480, 50, WHITE, rx=8),
        text(98, 414, "<p>We meet on Fridays.</p>", size=20, anchor="start", mono=True),
    ]))

    # 5. Where the head and body show up in the browser
    b, top = browser(250, 70, 370, 340, tab="Space Club", url="space-club.html")
    write("html-head-and-body.svg", svg("The title from the head shows on the browser tab; the body fills the page", [
        *b,
        text(272, top + 54, "Space Club", size=32, anchor="start", bold=True),
        text(272, top + 100, "We meet on Fridays.", size=20, anchor="start"),
        box(16, 40, 200, 84, AMBER, rx=10),
        text(116, 74, "<title>", size=22, mono=True, fill=AMBER[1], bold=True),
        text(116, 104, "goes on the tab", size=18),
        arrow("M216 82H262"),
        box(16, 230, 200, 110, BLUE, rx=10),
        text(116, 264, "<body>", size=22, mono=True, fill=BLUE[1], bold=True),
        text(116, 294, "fills the", size=18),
        text(116, 318, "page area", size=18),
        arrow("M216 285H262"),
        text(320, 450, "Nothing in the head shows on the page itself.", size=21, bold=True),
    ]))

    # 6. Comments are skipped
    b, top = browser(352, 110, 272, 230, tab="Pets")
    write("html-comment.svg", svg("A comment is in the code but the browser does not show it on the page", [
        text(320, 44, "Comments are not shown", size=28, bold=True),
        *code_panel(16, 140, 296, 150, [
            [("<!-- My pet page -->", C_COM)],
            [("<h1>", C_TAG), ("My Pets", C_TEXT), ("</h1>", C_TAG)],
            [("<!-- add photos -->", C_COM)],
            [("<p>", C_TAG), ("I have a dog.", C_TEXT), ("</p>", C_TAG)],
        ], size=19),
        arrow("M314 225H346"),
        *b,
        text(372, top + 44, "My Pets", size=30, anchor="start", bold=True),
        text(372, top + 84, "I have a dog.", size=19, anchor="start"),
        box(60, 380, 520, 70, GREY, rx=10),
        text(320, 410, "<!-- starts a comment and --> ends it.", size=21, mono=False),
        text(320, 438, "Comments are notes for people, not the browser.", size=19),
    ]))


def notes_1():
    # Notes: an HTML page as a family tree of elements
    def node(x, y, w, tag, col):
        return [box(x - w // 2, y, w, 46, col, rx=10), text(x, y + 31, f"<{tag}>", size=22, mono=True, bold=True, fill=col[1])]

    def link(x1, y1, x2, y2):
        mid = (y1 + y2) // 2
        return f'<path d="M{x1} {y1}V{mid}H{x2}V{y2}" fill="none" stroke="{LINE}" stroke-width="3"/>'
    write("html-element-tree.svg", svg("A web page as a family tree: html holds head and body. The head holds title. The body holds h1 and p, and the p holds b", [
        text(320, 40, "A page is a family tree of elements", size=26, bold=True),
        *node(320, 66, 120, "html", PURPLE),
        link(320, 112, 160, 160), link(320, 112, 450, 160),
        *node(160, 160, 120, "head", AMBER), *node(450, 160, 120, "body", BLUE),
        link(160, 206, 160, 260), link(450, 206, 340, 260), link(450, 206, 540, 260),
        *node(160, 260, 120, "title", AMBER), *node(340, 260, 100, "h1", BLUE), *node(540, 260, 100, "p", BLUE),
        link(540, 306, 540, 350),
        *node(540, 350, 100, "b", GREEN),
        box(30, 330, 400, 100, GREY, rx=10),
        text(230, 366, "An element inside another", size=21),
        text(230, 394, "is its child. The outer one", size=21),
        text(230, 422, "is its parent.", size=21),
        text(320, 462, "Every tag you open is closed inside its parent.", size=19, bold=True, fill=PURPLE[1]),
    ]))

    # Notes: write, save as .html, open in the browser
    b, top = browser(448, 120, 172, 150, tab="Hi", url="index.html")
    write("html-make-a-file.svg", svg("Three steps to make a page: write the code in a text editor, save it as index.html, then double-click the file to open it in a browser", [
        text(320, 40, "Make a page on your computer", size=26, bold=True),
        box(14, 76, 190, 250, BLUE, rx=12), text(109, 110, "1. Write", size=24, bold=True, fill=BLUE[1]),
        *code_panel(26, 126, 166, 70, [[("<h1>", C_TAG), ("Hi", C_TEXT), ("</h1>", C_TAG)]], size=20),
        text(109, 236, "in a plain text", size=19), text(109, 262, "editor, such as", size=19), text(109, 288, "Notepad", size=19),
        arrow("M206 200H226"),
        box(228, 76, 190, 250, AMBER, rx=12), text(323, 110, "2. Save", size=24, bold=True, fill=AMBER[1]),
        f'<path d="M290 130h44l24 24v64a6 6 0 0 1-6 6h-62a6 6 0 0 1-6-6v-82a6 6 0 0 1 6-6z" fill="#ffffff" stroke="{AMBER[1]}" stroke-width="3"/>',
        text(323, 250, "index.html", size=20, mono=True, bold=True),
        text(323, 282, "end the name", size=19), text(323, 308, "with .html", size=19, bold=True),
        arrow("M420 200H440"),
        box(442, 76, 184, 250, GREEN, rx=12), text(534, 110, "3. Open", size=24, bold=True, fill=GREEN[1]),
        *browser(452, 124, 164, 140, tab="Hi", url="index.html")[0],
        text(468, 252, "Hi", size=26, anchor="start", bold=True),
        text(534, 290, "double-click the", size=19), text(534, 314, "file", size=19),
        box(40, 356, 560, 92, WHITE, rx=12),
        text(320, 392, "Change the code, save the file,", size=22),
        text(320, 424, "then refresh the browser.", size=22, bold=True, fill=PURPLE[1]),
    ]))


def section_2():
    # 1. Six heading sizes: h1 biggest, h6 smallest
    rows = [("h1", 46), ("h2", 38), ("h3", 31), ("h4", 26), ("h5", 22), ("h6", 18)]
    parts = [text(320, 44, "Six sizes of heading", size=28, bold=True)]
    y = 92
    for tag, size in rows:
        parts += [box(24, y - 4, 108, 50, BLUE, rx=8),
                  text(78, y + 30, f"<{tag}>", size=22, mono=True, fill=BLUE[1], bold=True),
                  arrow(f"M136 {y + 21}H170"),
                  text(182, y + 21 + size * 0.35, f"Heading {tag[1]}", size=size, anchor="start", bold=True)]
        y += 58
    parts += [text(600, 120, "biggest", size=20, anchor="end", fill=GREEN[1], bold=True),
              text(600, 146, "most important", size=18, anchor="end", fill=GREEN[1]),
              text(600, 410, "smallest", size=20, anchor="end", fill=RED[1], bold=True),
              arrow("M560 160V380", color=PURPLE[1]),
              text(320, 462, "There is no <h7>. Headings stop at <h6>.", size=21, bold=True, fill=PURPLE[1])]
    write("html-heading-sizes.svg", svg("The six heading tags from h1, the biggest and most important, down to h6, the smallest", parts))

    # 2. Headings show the plan of the page, like a contents page
    def row(x, y, w, tag, label, col):
        return [box(x, y, w, 52, col, rx=10),
                text(x + 16, y + 34, f"<{tag}>", size=20, anchor="start", mono=True, fill=col[1], bold=True),
                text(x + 96, y + 34, label, size=22, anchor="start")]
    write("html-heading-outline.svg", svg("Headings make a plan of the page: one h1 for the page, h2 for each main part, h3 for smaller parts inside an h2", [
        text(320, 44, "Headings make a plan of the page", size=26, bold=True),
        *row(30, 76, 580, "h1", "Looking After Pets", PURPLE),
        f'<path d="M58 128V358M58 160H74M58 290H74" fill="none" stroke="{LINE}" stroke-width="3"/>',
        *row(74, 134, 536, "h2", "Dogs", BLUE),
        f'<path d="M102 186V228M102 228H118" fill="none" stroke="{LINE}" stroke-width="3"/>',
        *row(118, 200, 492, "h3", "Walking a dog", GREEN),
        *row(74, 264, 536, "h2", "Cats", BLUE),
        f'<path d="M102 316V358M102 358H118" fill="none" stroke="{LINE}" stroke-width="3"/>',
        *row(118, 330, 492, "h3", "Feeding a cat", GREEN),
        box(40, 404, 560, 60, AMBER, rx=10),
        text(320, 442, "Like the contents page of a book", size=22),
    ]))

    # 3. Paragraphs are blocks with a gap between them
    b, top = browser(330, 96, 296, 340, tab="Sports Day")
    write("html-paragraphs.svg", svg("Each p element is shown as its own block of text, with a gap above and below it", [
        text(320, 44, "Each paragraph is its own block", size=26, bold=True),
        *code_panel(10, 150, 290, 130, [
            [("<h1>", C_TAG), ("Sports Day", C_TEXT), ("</h1>", C_TAG)],
            [("<p>", C_TAG), ("It is on May 9.", C_TEXT), ("</p>", C_TAG)],
            [("<p>", C_TAG), ("Bring water.", C_TEXT), ("</p>", C_TAG)],
            [("<p>", C_TAG), ("Wear trainers.", C_TEXT), ("</p>", C_TAG)],
        ], size=18),
        arrow("M304 214H324"),
        *b,
        text(350, top + 44, "Sports Day", size=28, anchor="start", bold=True),
        box(346, top + 66, 200, 36, BLUE, rx=6, sw=2), text(358, top + 91, "It is on May 9.", size=19, anchor="start"),
        box(346, top + 130, 200, 36, BLUE, rx=6, sw=2), text(358, top + 155, "Bring water.", size=19, anchor="start"),
        box(346, top + 194, 200, 36, BLUE, rx=6, sw=2), text(358, top + 219, "Wear trainers.", size=19, anchor="start"),
        f'<path d="M560 {top + 104}V{top + 128}M560 {top + 168}V{top + 192}" stroke="{AMBER[1]}" stroke-width="4"/>',
        text(570, top + 122, "gap", size=17, anchor="start", fill=AMBER[1], bold=True),
        text(570, top + 186, "gap", size=17, anchor="start", fill=AMBER[1], bold=True),
        text(320, 466, "The browser adds the gaps for you.", size=22, bold=True),
    ]))

    # 4. White space: many spaces and new lines become one space
    dot = "#64748b"
    b, top = browser(40, 264, 560, 150, tab="Hello", url="hello.html")
    write("html-white-space.svg", svg("Extra spaces and new lines in the code are shown as one space on the page", [
        text(320, 44, "Extra spaces are squashed", size=28, bold=True),
        *code_panel(40, 70, 560, 150, [
            [("<p>", C_TAG), ("Hello", C_TEXT), ("······", dot), ("world", C_TEXT), ("↵", dot)],
            [("↵", dot)],
            [("···", dot), ("from", C_TEXT), ("····", dot), ("Sam", C_TEXT), ("</p>", C_TAG)],
        ], size=22),
        text(320, 246, "· is a space   ↵ is a new line (Enter)", size=19, fill=GREY[1], italic=True),
        *b,
        text(64, top + 44, "Hello world from Sam", size=26, anchor="start"),
        box(60, 426, 520, 48, AMBER, rx=10),
        text(320, 458, "Any white space shows as one space.", size=22, bold=True),
    ]))

    # 5. br compared with p
    write("html-line-break.svg", svg("br starts a new line with no gap; a new p element starts a new block with a gap", [
        text(320, 44, "<br> or a new <p>?", size=28, bold=True),
        box(14, 74, 300, 392, GREEN, rx=12),
        text(164, 108, "<br>: a new line", size=22, bold=True, fill=GREEN[1]),
        *code_panel(28, 124, 272, 116, [
            [("<p>", C_TAG), ("Sam Lee", C_TEXT), ("<br>", "#fcd34d")],
            [("12 Oak Road", C_TEXT), ("<br>", "#fcd34d")],
            [("Leeds", C_TEXT), ("</p>", C_TAG)],
        ], size=19),
        box(28, 256, 272, 124, WHITE, rx=8),
        text(44, 290, "Sam Lee", size=21, anchor="start"),
        text(44, 320, "12 Oak Road", size=21, anchor="start"),
        text(44, 350, "Leeds", size=21, anchor="start"),
        text(164, 420, "Lines stay together:", size=19),
        text(164, 446, "no gap", size=19, bold=True),
        box(326, 74, 300, 392, BLUE, rx=12),
        text(476, 108, "<p>: a new block", size=22, bold=True, fill=BLUE[1]),
        *code_panel(340, 124, 272, 116, [
            [("<p>", C_TAG), ("I like maths.", C_TEXT), ("</p>", C_TAG)],
            [("<p>", C_TAG), ("Art is fun", C_TEXT)],
            [("too.", C_TEXT), ("</p>", C_TAG)],
        ], size=19),
        box(340, 256, 272, 124, WHITE, rx=8),
        text(356, 294, "I like maths.", size=21, anchor="start"),
        f'<path d="M596 304V330" stroke="{AMBER[1]}" stroke-width="4"/>',
        text(588, 322, "gap", size=16, anchor="end", fill=AMBER[1], bold=True),
        text(356, 360, "Art is fun too.", size=21, anchor="start"),
        text(476, 420, "A new idea:", size=19),
        text(476, 446, "a gap before it", size=19, bold=True),
    ]))


def notes_2():
    # Notes: who uses your headings
    cols = [(14, BLUE, "Readers"), (222, PURPLE, "Screen readers"), (430, GREEN, "Search engines")]
    parts = [text(320, 40, "Who uses your headings?", size=26, bold=True)]
    for x, col, name in cols:
        parts += [box(x, 64, 196, 340, col, rx=12), text(x + 98, 100, name, size=22, bold=True, fill=col[1])]
    x = 14   # readers: a page with heading bars and lines of text
    parts += [box(x + 20, 120, 156, 150, WHITE, rx=6),
              f'<rect x="{x + 34}" y="136" width="110" height="16" rx="3" fill="{INK}"/>',
              f'<rect x="{x + 34}" y="164" width="128" height="9" rx="3" fill="#cbd5e1"/>',
              f'<rect x="{x + 34}" y="182" width="112" height="9" rx="3" fill="#cbd5e1"/>',
              f'<rect x="{x + 34}" y="206" width="86" height="16" rx="3" fill="{INK}"/>',
              f'<rect x="{x + 34}" y="234" width="128" height="9" rx="3" fill="#cbd5e1"/>',
              f'<rect x="{x + 34}" y="252" width="100" height="9" rx="3" fill="#cbd5e1"/>']
    parts += [text(x + 98, 304 + 26 * k, s, size=19) for k, s in enumerate(["skim the", "headings to find", "the part they", "want"])]
    x = 222   # screen readers: a list of the page's headings
    parts += [box(x + 18, 120, 160, 150, WHITE, rx=6)]
    parts += [text(x + 34, 152 + 32 * k, s, size=19, anchor="start", mono=True) for k, s in enumerate(["h1 Pets", " h2 Dogs", " h2 Cats", "  h3 Food"])]
    parts += [text(x + 98, 304 + 26 * k, s, size=19) for k, s in enumerate(["read pages out", "loud and jump", "from heading", "to heading"])]
    x = 430   # search engines: a search box and a result
    parts += [f'<rect x="{x + 16}" y="120" width="164" height="38" rx="19" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>',
              text(x + 32, 146, "dog walking", size=18, anchor="start"),
              box(x + 16, 172, 164, 98, WHITE, rx=6),
              text(x + 28, 202, "Looking After", size=18, anchor="start", fill=BLUE[1], bold=True),
              text(x + 28, 226, "Pets", size=18, anchor="start", fill=BLUE[1], bold=True),
              f'<rect x="{x + 28}" y="242" width="136" height="9" rx="3" fill="#cbd5e1"/>']
    parts += [text(x + 98, 304 + 26 * k, s, size=19) for k, s in enumerate(["read headings", "to find out what", "the page is", "about"])]
    parts += [text(320, 450, "Clear headings, in order, help everyone.", size=22, bold=True, fill=PURPLE[1])]
    write("html-heading-helpers.svg", svg("Headings help three groups: readers skim them, screen readers jump between them, and search engines read them to find out what a page is about", parts))

    # Notes: the same paragraph wraps differently on a phone and a laptop
    write("html-wrapping.svg", svg("One paragraph of code. On a narrow phone the text wraps onto five lines; on a wide laptop it fits on two lines", [
        text(320, 40, "Text wraps to fit the screen", size=26, bold=True),
        *code_panel(20, 58, 600, 82, [[("<p>", C_TAG), ("Red pandas live in", C_TEXT)],
                                      [("tall trees in the mountains of Asia.", C_TEXT), ("</p>", C_TAG)]], size=20),
        arrow("M133 144V166"), arrow("M436 144V176"),
        box(48, 170, 170, 236, ("#f1f5f9", "#475569"), rx=22),
        f'<rect x="62" y="194" width="142" height="188" rx="4" fill="#ffffff" stroke="#cbd5e1"/>',
        *[text(74, 224 + 30 * k, s, size=20, anchor="start") for k, s in enumerate(["Red pandas", "live in tall", "trees in the", "mountains of", "Asia."])],
        text(133, 446, "Phone: 5 lines", size=20, bold=True, fill=BLUE[1]),
        box(266, 182, 340, 150, ("#f1f5f9", "#475569"), rx=10),
        f'<rect x="280" y="196" width="312" height="122" rx="4" fill="#ffffff" stroke="#cbd5e1"/>',
        f'<path d="M244 348H628l-20 20H264z" fill="#e2e8f0" stroke="#475569" stroke-width="3"/>',
        text(294, 230, "Red pandas live in tall trees", size=19, anchor="start"),
        text(294, 258, "in the mountains of Asia.", size=19, anchor="start"),
        text(436, 446, "Laptop: 2 lines", size=20, bold=True, fill=GREEN[1]),
        text(436, 404, "The browser does this by itself.", size=18, fill=LINE),
    ]))

    # Notes: messy and tidy code make the same page
    b, top = browser(380, 150, 246, 210, tab="My Pets")
    write("html-tidy-code.svg", svg("Messy code squashed onto three lines and tidy code with one element on each line both make the same page: the heading My Pets and two paragraphs", [
        text(320, 40, "Messy or tidy: the same page", size=26, bold=True),
        text(20, 82, "Messy", size=22, anchor="start", bold=True, fill=RED[1]),
        *code_panel(20, 94, 336, 106, [
            [("<h1>", C_TAG), ("My Pets", C_TEXT), ("</h1><p>", C_TAG), ("I", C_TEXT)],
            [("have a dog.", C_TEXT), ("</p>   <p>", C_TAG)],
            [("He is Max.", C_TEXT), ("</p>", C_TAG)],
        ], size=18),
        text(20, 234, "Tidy", size=22, anchor="start", bold=True, fill=GREEN[1]),
        *code_panel(20, 246, 336, 132, [
            [("<h1>", C_TAG), ("My Pets", C_TEXT), ("</h1>", C_TAG)],
            "",
            [("<p>", C_TAG), ("I have a dog.", C_TEXT), ("</p>", C_TAG)],
            [("<p>", C_TAG), ("He is Max.", C_TEXT), ("</p>", C_TAG)],
        ], size=18),
        arrow("M358 148L376 196"), arrow("M358 312L376 300"),
        *b,
        text(396, top + 40, "My Pets", size=28, anchor="start", bold=True),
        text(396, top + 76, "I have a dog.", size=18, anchor="start"),
        text(396, top + 104, "He is Max.", size=18, anchor="start"),
        text(320, 422, "The browser shows both the same way.", size=21),
        text(320, 454, "Tidy code is easier for people to read.", size=21, bold=True, fill=PURPLE[1]),
    ]))

    # Notes: a normal element has two tags, an empty element has one
    write("html-empty-element.svg", svg("A normal element such as p has an opening tag, content and a closing tag. An empty element such as br is one tag with no content and nothing to close", [
        text(320, 42, "Normal and empty elements", size=26, bold=True),
        box(24, 64, 592, 150, BLUE, rx=12),
        text(44, 100, "Normal element", size=22, anchor="start", bold=True, fill=BLUE[1]),
        *code_panel(44, 116, 280, 64, [[("<p>", C_TAG), ("Hi", C_TEXT), ("</p>", C_TAG)]], size=28),
        *[text(350, 138 + 26 * k, s, size=20, anchor="start") for k, s in enumerate(["opening tag,", "content and", "closing tag"])],
        box(24, 232, 592, 150, GREEN, rx=12),
        text(44, 268, "Empty element", size=22, anchor="start", bold=True, fill=GREEN[1]),
        *code_panel(44, 284, 140, 64, [[("<br>", C_TAG)]], size=28),
        *[text(212, 306 + 26 * k, s, size=20, anchor="start") for k, s in enumerate(["one tag only: no content,", "so there is nothing to close"])],
        box(24, 400, 592, 60, RED, rx=10),
        text(320, 438, "Do not write </br>. There is nothing to close.", size=21, bold=True, fill=RED[1]),
    ]))


def section_3():
    Y = "#fcd34d"   # attribute colour in the editor
    S = "#fca5a5"   # value colour (strings)
    CW = 0.602      # width of one monospace character, as a share of the text size

    def mono(x, y, pieces, size):
        """One line of code in one <text>, so the letters sit exactly where col() says."""
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def col(x, size, start, length=1):   # the middle of characters start .. start+length-1
        return round(x + (start + length / 2) * CW * size)

    # 1. The parts of an attribute
    code = [("<h1 ", C_TAG), ("style", Y), ("=", C_TEXT), ('"color: red"', S), (">", C_TAG), ("Hi", C_TEXT), ("</h1>", C_TAG)]
    X, SZ = 44, 28
    write("html-attribute-parts.svg", svg("An attribute goes inside the opening tag: a name, an equals sign and a value in quote marks", [
        text(320, 44, "An attribute goes inside the opening tag", size=25, bold=True),
        f'<rect x="20" y="160" width="600" height="76" rx="10" fill="{CODE_BG}"/>',
        mono(X, 208, code, SZ),
        arrow(f"M{col(X, SZ, 1, 2)} 152V96", head=False), text(col(X, SZ, 1, 2), 86, "tag name", size=21, bold=True, fill=BLUE[1]),
        arrow(f"M{col(X, SZ, 4, 5)} 152V128", head=False), text(col(X, SZ, 4, 5) + 30, 118, "attribute name", size=21, bold=True, fill=AMBER[1]),
        arrow(f"M{col(X, SZ, 9)} 244V262", head=False), text(col(X, SZ, 9), 284, "equals sign", size=21, bold=True, fill=INK),
        arrow(f"M{col(X, SZ, 10, 12)} 244V302", head=False), text(col(X, SZ, 10, 12) + 20, 324, "value in quote marks", size=21, bold=True, fill=RED[1]),
        box(40, 350, 560, 106, GREY, rx=10),
        text(320, 388, "A space goes between the tag name and", size=21),
        text(320, 416, "the attribute. The closing tag never", size=21),
        text(320, 444, "has an attribute.", size=21),
    ]))

    # 2. Property and value inside the style
    code = [('style="', Y), ("color", C_TEXT), (": ", C_TEXT), ("red", S), ('"', Y)]
    X, SZ = 120, 32
    b, top = browser(330, 270, 296, 196, tab="Planets")
    write("html-style-parts.svg", svg("Inside the style: the property, a colon, then the value", [
        text(320, 44, "Inside the style attribute", size=26, bold=True),
        f'<rect x="20" y="124" width="600" height="72" rx="10" fill="{CODE_BG}"/>',
        mono(X, 172, code, SZ),
        arrow(f"M{col(X, SZ, 7, 5)} 116V96", head=False), text(col(X, SZ, 7, 5), 86, "property", size=21, bold=True, fill=BLUE[1]),
        arrow(f"M{col(X, SZ, 12)} 206V226", head=False), text(col(X, SZ, 12), 250, "colon", size=21, bold=True, fill=INK),
        arrow(f"M{col(X, SZ, 14, 3)} 116V96", head=False), text(col(X, SZ, 14, 3) + 10, 86, "value", size=21, bold=True, fill=RED[1]),
        box(14, 270, 300, 196, AMBER, rx=12),
        text(164, 310, "Spell it color", size=24, bold=True, fill=AMBER[1]),
        text(164, 344, "the American way,", size=20),
        text(164, 372, "with no u.", size=20),
        text(164, 414, "colour does not", size=20, bold=True, fill=RED[1]),
        text(164, 442, "work in code", size=20, bold=True, fill=RED[1]),
        *b,
        text(350, top + 46, "Mars", size=32, anchor="start", bold=True, fill="#dc2626"),
        text(350, top + 88, "A red planet.", size=20, anchor="start"),
    ]))

    # 3. Font sizes compared
    rows = [(12, "12px: small print"), (16, "16px: normal text"), (24, "24px: bigger"), (40, "40px: huge")]
    parts = [text(320, 44, "font-size in px", size=28, bold=True), box(20, 70, 600, 300, WHITE, rx=12)]
    y = 84
    for size, label in rows:
        y += size + 34
        parts.append(text(44, y, label, size=size, anchor="start", bold=size == 16, fill=INK))
    parts += [box(20, 390, 600, 76, BLUE, rx=10),
              text(320, 422, "px means pixels: the tiny dots on a screen.", size=21),
              text(320, 450, "Normal text is 16px. A bigger number is bigger text.", size=19)]
    write("html-font-sizes.svg", svg("Text at 12px, 16px, 24px and 40px. Normal text is 16px; a bigger number makes bigger text", parts))

    # 4. Two properties with a semicolon
    code = [('<p style="', C_TAG), ("color: red", C_TEXT), (";", Y), (" font-size: 30px", C_TEXT), ('">', C_TAG)]
    X, SZ = 34, 22
    b, top = browser(130, 256, 380, 160, tab="Sale")
    write("html-two-properties.svg", svg("Two properties in one style attribute, with a semicolon between them", [
        text(320, 44, "Two properties? Add a semicolon", size=26, bold=True),
        f'<rect x="14" y="80" width="612" height="72" rx="10" fill="{CODE_BG}"/>',
        mono(X, 124, code, SZ),
        f'<circle cx="{col(X, SZ, 20) + 3}" cy="117" r="17" fill="none" stroke="{AMBER[1]}" stroke-width="4"/>',
        arrow(f"M{col(X, SZ, 20) + 3} 162V194", color=AMBER[1]),
        text(320, 226, "the semicolon goes between them", size=21, bold=True, fill=AMBER[1]),
        *b,
        text(320, top + 50, "Half price today!", size=30, fill="#dc2626"),
        box(40, 428, 560, 44, RED, rx=10),
        text(320, 458, "With no semicolon, both properties are ignored.", size=19, bold=True, fill=RED[1]),
    ]))

    # 5. Font families
    rows = [("sans-serif", "Arial, Helvetica, sans-serif", "Plain letters, easy on screens"),
            ("serif", "Georgia, 'Times New Roman', serif", "Small feet on the letters, like a book"),
            ("monospace", "'Courier New', Courier, monospace", "Every letter the same width")]
    parts = [text(320, 40, "Three kinds of font", size=28, bold=True)]
    for k, (name, fam, say) in enumerate(rows):
        y = 64 + k * 136
        parts += [box(20, y, 600, 122, [BLUE, PURPLE, GREEN][k], rx=12),
                  text(40, y + 34, name, size=22, anchor="start", bold=True, fill=[BLUE, PURPLE, GREEN][k][1]),
                  f'<text x="40" y="{y + 84}" font-size="40" fill="{INK}" font-family="{escape(fam)}">Hello 123</text>',
                  text(600, y + 108, say, size=18, anchor="end")]
    write("html-font-families.svg", svg("Three kinds of font: sans-serif with plain letters, serif with small feet on the letters, and monospace where every letter is the same width", parts))

    # 6. Back-up fonts
    write("html-font-fallback.svg", svg("A font list with back-up fonts: the browser uses the first font the computer has", [
        text(320, 40, "Back-up fonts", size=28, bold=True),
        f'<rect x="20" y="62" width="600" height="60" rx="10" fill="{CODE_BG}"/>',
        text(36, 101, "font-family: ", size=21, fill=C_TEXT, mono=True, anchor="start"),
        text(204, 101, "Verdana, Arial, sans-serif", size=21, fill=S, mono=True, anchor="start"),
        box(20, 146, 184, 120, BLUE, rx=12), text(112, 182, "1. Verdana", size=22, bold=True, fill=BLUE[1]),
        text(112, 214, "Does this", size=19), text(112, 240, "computer have it?", size=19),
        box(228, 146, 184, 120, BLUE, rx=12), text(320, 182, "2. Arial", size=22, bold=True, fill=BLUE[1]),
        text(320, 214, "If not, does it", size=19), text(320, 240, "have this one?", size=19),
        box(436, 146, 184, 120, GREEN, rx=12), text(528, 182, "3. sans-serif", size=22, bold=True, fill=GREEN[1]),
        text(528, 214, "Every computer", size=19), text(528, 240, "has one of these", size=19),
        arrow("M206 206H224"), arrow("M414 206H432"),
        box(20, 290, 600, 76, AMBER, rx=10),
        text(320, 322, "The browser uses the first font in the list", size=21),
        text(320, 350, "that the computer has.", size=21),
        box(20, 384, 600, 82, GREY, rx=10),
        text(320, 416, "Put commas between the fonts. A font name with", size=19),
        text(320, 446, "spaces goes in single quotes: 'Times New Roman'", size=19),
    ]))

    # 7. b and strong
    b1, t1 = browser(20, 194, 290, 150, tab="b")
    b2, t2 = browser(330, 194, 290, 150, tab="strong")
    write("html-bold-strong.svg", svg("b and strong both show bold text; strong also tells screen readers and search engines the text is important", [
        text(320, 40, "<b> and <strong>", size=28, bold=True),
        *code_panel(20, 70, 290, 54, [[("<b>", Y), ("Mars", C_TEXT), ("</b>", Y)]], size=24),
        *code_panel(330, 70, 290, 54, [[("<strong>", Y), ("Stop!", C_TEXT), ("</strong>", Y)]], size=20),
        text(165, 160, "Looks bold", size=20, bold=True, fill=BLUE[1]),
        text(475, 160, "Looks bold AND", size=20, bold=True, fill=RED[1]),
        text(475, 184, "means important", size=20, bold=True, fill=RED[1]),
        *b1, text(165, t1 + 46, "Mars", size=30, bold=True),
        *b2, text(475, t2 + 46, "Stop!", size=30, bold=True),
        box(20, 362, 600, 104, GREY, rx=10),
        text(320, 396, "Both look the same on the page. A screen reader", size=19),
        text(320, 424, "can say strong words more firmly, so use", size=19),
        text(320, 452, "<strong> for warnings and key facts.", size=19, bold=True),
    ]))

    # 8. i and em
    b1, t1 = browser(20, 194, 290, 150, tab="i")
    b2, t2 = browser(330, 194, 290, 150, tab="em")
    write("html-italic-em.svg", svg("i and em both show sloping text; em also means the word is stressed", [
        text(320, 40, "<i> and <em>", size=28, bold=True),
        *code_panel(20, 70, 290, 54, [[("<i>", Y), ("Titanic", C_TEXT), ("</i>", Y)]], size=24),
        *code_panel(330, 70, 290, 54, [[("<em>", Y), ("really", C_TEXT), ("</em>", Y)]], size=24),
        text(165, 160, "Looks sloping", size=20, bold=True, fill=BLUE[1]),
        text(475, 160, "Looks sloping AND", size=20, bold=True, fill=PURPLE[1]),
        text(475, 184, "means stressed", size=20, bold=True, fill=PURPLE[1]),
        *b1, text(165, t1 + 46, "Titanic", size=30, italic=True),
        *b2, f'<text x="475" y="{t2 + 46}" font-size="26" text-anchor="middle" fill="{INK}">I <tspan font-style="italic">really</tspan> did!</text>',
        box(20, 362, 600, 104, GREY, rx=10),
        text(320, 396, "Use <i> for the names of ships, and for words", size=19),
        text(320, 424, "from other languages. Use <em> for a word", size=19),
        text(320, 452, "you would say louder: I really did!", size=19, bold=True),
    ]))

    # 9. Old font tag and the new way
    write("html-font-tag.svg", svg("Old code uses the font tag with color, size and face. New code uses the style attribute with color, font-size and font-family", [
        text(320, 40, "Old code and new code", size=28, bold=True),
        box(14, 62, 612, 140, RED, rx=12),
        text(34, 96, "Old: the font tag (do not use)", size=21, anchor="start", bold=True, fill=RED[1]),
        *code_panel(28, 108, 584, 80, [
            [("<p><font ", C_TAG), ('color="red" ', Y), ('face="Arial"', Y), (">", C_TAG)],
            [("Hi", C_TEXT), ("</font></p>", C_TAG)],
        ], size=20),
        box(14, 218, 612, 140, GREEN, rx=12),
        text(34, 252, "New: the style attribute", size=21, anchor="start", bold=True, fill=GREEN[1]),
        *code_panel(28, 264, 584, 80, [
            [("<p ", C_TAG), ('style="color: red;', Y)],
            [('  font-family: Arial"', Y), (">", C_TAG), ("Hi", C_TEXT), ("</p>", C_TAG)],
        ], size=20),
        box(14, 374, 612, 92, GREY, rx=10),
        *[mono(190, 404 + 26 * k, [(a, AMBER[1]), (" → ", LINE), (bb, INK)], 20) for k, (a, bb) in
          enumerate([("color", "color"), ("face ", "font-family"), ("size ", "font-size")])],
    ]))


def notes_3():
    Y, S, CW = "#fcd34d", "#fca5a5", 0.602   # attribute and value colours, and the monospace character width (as in section_3)

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def col(x, size, start, length=1):   # the middle of characters start .. start+length-1
        return round(x + (start + length / 2) * CW * size)

    # Notes: a few of the colour names every browser knows
    names = [("red", "#ff0000"), ("orange", "#ffa500"), ("gold", "#ffd700"), ("green", "#008000"),
             ("teal", "#008080"), ("blue", "#0000ff"), ("navy", "#000080"), ("purple", "#800080"),
             ("pink", "#ffc0cb"), ("brown", "#a52a2a"), ("gray", "#808080"), ("black", "#000000")]
    parts = [text(320, 42, "Colour names the browser knows", size=26, bold=True)]
    for k, (name, hexv) in enumerate(names):
        x, y = 22 + (k % 4) * 152, 70 + (k // 4) * 92
        parts += [f'<rect x="{x}" y="{y}" width="56" height="56" rx="8" fill="{hexv}" stroke="#475569" stroke-width="2"/>',
                  text(x + 66, y + 36, name, size=21, anchor="start", mono=True)]
    parts += [box(22, 352, 596, 108, GREY, rx=10),
              text(320, 388, "Two words? Write them as one word:", size=21),
              mono(160, 426, [("darkgreen", INK), ("   ", INK), ("lightblue", INK)], 24),
              f'<rect x="160" y="436" width="130" height="4" fill="#006400"/>', f'<rect x="346" y="436" width="130" height="4" fill="#add8e6"/>']
    write("html-colour-names.svg", svg("Twelve colour names that browsers know, each beside a square of its colour: red, orange, gold, green, teal, blue, navy, purple, pink, brown, gray and black. Two-word colours are written as one word, such as darkgreen and lightblue", parts))

    # Notes: the three marks in a style attribute
    BL, GR, RD = "#93c5fd", "#86efac", "#fca5a5"   # light versions of the label colours, readable on the dark code box
    code = [('style', Y), ("=", BL), ('"', C_TEXT), ("color", C_TEXT), (":", GR), (" ", C_TEXT), ("red", C_TEXT), (";", RD), (" font-size", C_TEXT),
            (":", GR), (" ", C_TEXT), ("30px", C_TEXT), ('"', C_TEXT)]
    X, SZ = 38, 26
    parts = [text(320, 42, "Three marks in every style", size=26, bold=True),
             f'<rect x="20" y="132" width="600" height="64" rx="10" fill="{CODE_BG}"/>', mono(X, 174, code, SZ)]
    for c, label, colr, up in [(5, "=", BLUE, True), (12, ":", GREEN, False), (17, ";", RED, True), (28, ":", GREEN, False)]:
        cx = col(X, SZ, c)
        parts += [arrow(f"M{cx} {124 if up else 206}V{96 if up else 230}", head=False, color=colr[1], width=3)]
    parts += [text(col(X, SZ, 5), 88, "=", size=36, bold=True, fill=BLUE[1], mono=True), text(col(X, SZ, 17), 88, ";", size=36, bold=True, fill=RED[1], mono=True),
              text(col(X, SZ, 12), 262, ":", size=36, bold=True, fill=GREEN[1], mono=True), text(col(X, SZ, 28), 262, ":", size=36, bold=True, fill=GREEN[1], mono=True)]
    for k, (mark, colr, words) in enumerate([("=", BLUE, "after the word style"), (":", GREEN, "between a property and its value"), (";", RED, "between two properties")]):
        y = 284 + k * 62
        parts += [box(40, y, 560, 50, colr, rx=10), text(78, y + 35, mark, size=30, bold=True, fill=colr[1], mono=True),
                  text(116, y + 33, words, size=21, anchor="start")]
    write("html-style-punctuation.svg", svg("The code style=\"color: red; font-size: 30px\" with its marks circled. An equals sign goes after the word style. A colon goes between a property and its value. A semicolon goes between two properties", parts))

    # Notes: quote marks around a font name with a space
    wrong = [("<p ", C_TAG), ('style="font-family: ', Y), ('"', "#f87171"), ("Courier New", C_TEXT), ('""', Y), (">", C_TAG)]
    right = [("<p ", C_TAG), ('style="font-family: ', Y), ("'Courier New'", S), ('"', Y), (">", C_TAG)]
    X, SZ = 32, 21
    qx = col(X, SZ, 23)
    write("html-font-quotes.svg", svg("Wrong: style=\"font-family: \"Courier New\"\" uses double quote marks inside double quote marks, so the style ends too early. Right: put single quote marks round the font name: style=\"font-family: 'Courier New'\"", [
        text(320, 42, "A font name with a space", size=26, bold=True),
        box(16, 62, 608, 176, RED, rx=12), text(36, 96, "Wrong", size=22, anchor="start", bold=True, fill=RED[1]),
        f'<rect x="20" y="110" width="600" height="52" rx="8" fill="{CODE_BG}"/>', mono(X, 144, wrong, SZ),
        arrow(f"M{qx} 190V170", color=RED[1], width=3),
        text(qx, 210, "This quote mark ends the style here.", size=20, fill=RED[1]),
        box(16, 258, 608, 176, GREEN, rx=12), text(36, 292, "Right", size=22, anchor="start", bold=True, fill=GREEN[1]),
        f'<rect x="20" y="306" width="600" height="52" rx="8" fill="{CODE_BG}"/>', mono(X, 340, right, SZ),
        text(320, 392, "Single quote marks round the font name,", size=20),
        text(320, 418, "double quote marks round the whole style.", size=20),
    ]))

    # Notes: bold and italic together: close the tag you opened last first
    def pairs(y, pieces, arcs, colr):
        out = [f'<rect x="150" y="{y}" width="340" height="62" rx="10" fill="{CODE_BG}"/>', mono(178, y + 42, pieces, 30)]
        for a, b, h, c in arcs:
            xa, xb = col(178, 30, a), col(178, 30, b)
            out.append(f'<path d="M{xa} {y - 4}C{xa} {y - h} {xb} {y - h} {xb} {y - 4}" fill="none" stroke="{c}" stroke-width="4"/>')
        return out
    good = [("<b>", C_TAG), ("<i>", Y), ("Wow", C_TEXT), ("</i>", Y), ("</b>", C_TAG)]
    bad = [("<b>", C_TAG), ("<i>", Y), ("Wow", C_TEXT), ("</b>", C_TAG), ("</i>", Y)]
    write("html-bold-italic-nesting.svg", svg("Right: <b><i>Wow</i></b>. The i tag opened last is closed first, so the pairs sit one inside the other. Wrong: <b><i>Wow</b></i>. The pairs cross over", [
        text(320, 42, "Bold and italic together", size=26, bold=True),
        box(16, 62, 608, 180, GREEN, rx=12), text(36, 96, "Right", size=22, anchor="start", bold=True, fill=GREEN[1]),
        *pairs(140, good, [(1, 13, 66, "#1d4ed8"), (4, 10, 36, "#b45309")], GREEN),
        text(320, 230, "The pairs sit one inside the other.", size=20),
        box(16, 256, 608, 180, RED, rx=12), text(36, 290, "Wrong", size=22, anchor="start", bold=True, fill=RED[1]),
        *pairs(334, bad, [(1, 10, 66, "#1d4ed8"), (4, 13, 36, "#b45309")], RED),
        text(320, 424, "The pairs cross over.", size=20),
        text(320, 466, "Close the tag you opened last first.", size=22, bold=True, fill=PURPLE[1]),
    ]))

    # Notes: old font sizes 1 to 7 and the px size each one makes
    rows = [(1, 10), (2, 13), (3, 16), (4, 18), (5, 24), (6, 32), (7, 48)]
    parts = [text(320, 40, "Old font sizes in px", size=26, bold=True),
             box(40, 58, 560, 40, GREY, rx=6),
             text(110, 86, "size=", size=20, bold=True, mono=True), text(270, 86, "font-size", size=20, bold=True, mono=True),
             text(480, 86, "looks like", size=20, bold=True)]
    y = 98
    for n, px in rows:
        h = px + 18
        fill = AMBER if n == 3 else WHITE
        parts += [f'<rect x="40" y="{y}" width="560" height="{h}" fill="{fill[0]}" stroke="#cbd5e1" stroke-width="1"/>',
                  text(110, y + h / 2 + 7, str(n), size=20, mono=True),
                  text(270, y + h / 2 + 7, f"{px}px", size=20, mono=True),
                  text(400, y + h / 2 + px * 0.36, "Hello", size=px, anchor="start")]
        y += h
    parts += [text(320, y + 30, "Size 3 (16px) is normal text.", size=20, bold=True, fill=AMBER[1])]
    write("html-font-sizes-old.svg", svg("The old font tag sizes 1 to 7 and the font-size each one makes: 1 is 10px, 2 is 13px, 3 is 16px (normal text), 4 is 18px, 5 is 24px, 6 is 32px and 7 is 48px", parts, h=y + 46))


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


if __name__ == "__main__":
    section_1()
    notes_1()
    section_2()
    notes_2()
    section_3()
    notes_3()
