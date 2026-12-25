"""Draws the SVG diagrams for HTML Basic into images/html-course/.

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


def char_xs(x, pieces, size):
    """The x of every letter of a line of code, so pointers and rings meet the right letter in every font (Consolas is narrower than DejaVu Sans Mono)."""
    return " ".join(f"{x + i * 0.602 * size:.1f}" for i in range(sum(len(t) for t, _ in pieces)))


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
        return f'<text x="{char_xs(x, pieces, size)}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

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
        f'<rect x="{col(X, SZ, 20) - 8}" y="99" width="16" height="36" rx="4" fill="none" stroke="#fbbf24" stroke-width="3"/>',
        arrow(f"M{col(X, SZ, 20)} 162V194", color=AMBER[1]),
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
        return f'<text x="{char_xs(x, pieces, size)}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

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


def section_4():
    Y = "#fcd34d"                      # attribute colour in the editor
    S = "#fca5a5"                      # value colour (strings)
    CR, CG, CB = "#fca5a5", "#86efac", "#93c5fd"   # red, green and blue on the dark code background
    CW = 0.602

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def col(x, size, start, length=1):
        return round(x + (start + length / 2) * CW * size)

    def swatch(x, y, w, h, fill, rx=8):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#475569" stroke-width="3"/>'

    # 1. Background colour on the body and on one element
    b1, top1 = browser(20, 150, 290, 230, tab="Whole page")
    b2, top2 = browser(330, 150, 290, 230, tab="One paragraph")
    write("html-background-colour.svg", svg("background-color on the body colours the whole page; on a paragraph it colours only that paragraph", [
        text(320, 40, "Background colour", size=26, bold=True),
        f'<rect x="20" y="60" width="600" height="64" rx="8" fill="{CODE_BG}"/>',
        mono(36, 102, [("<body ", C_TAG), ("style", Y), ("=", C_TEXT), ('"background-color: lightyellow"', S), (">", C_TAG)], 20),
        *b1, f'<rect x="28" y="{top1}" width="274" height="136" rx="4" fill="#ffffe0"/>',
        text(44, top1 + 40, "Sports Day", size=26, anchor="start", bold=True),
        text(44, top1 + 74, "Races start at 10 am.", size=18, anchor="start"),
        *b2, text(346, top2 + 40, "Sports Day", size=26, anchor="start", bold=True),
        f'<rect x="342" y="{top2 + 54}" width="262" height="30" fill="#add8e6"/>',
        text(348, top2 + 76, "Races start at 10 am.", size=18, anchor="start"),
        text(165, 410, "style on the body", size=21, bold=True, fill=BLUE[1]),
        text(165, 434, "colours the whole page", size=21),
        text(475, 410, "style on a paragraph", size=21, bold=True, fill=BLUE[1]),
        text(475, 434, "colours only that paragraph", size=21),
        text(320, 466, "The property is background-color, with no u.", size=20, fill=AMBER[1], bold=True),
    ]))

    # 2. The parts of a hex colour code
    X, SZ = 227, 44
    write("html-hex-parts.svg", svg("The hex colour code #ffa500: a hash sign, then two digits each for red, green and blue", [
        text(320, 40, "A hexadecimal colour code", size=26, bold=True),
        f'<rect x="20" y="60" width="600" height="84" rx="10" fill="{CODE_BG}"/>',
        mono(X, 120, [("#", C_TEXT), ("ff", CR), ("a5", CG), ("00", CB)], SZ),
        arrow(f"M{col(X, SZ, 1, 2)} 154L110 188"), arrow(f"M{col(X, SZ, 3, 2)} 154L320 188"), arrow(f"M{col(X, SZ, 5, 2)} 154L530 188"),
        box(30, 192, 160, 132, RED, rx=10), text(110, 224, "red", size=24, bold=True, fill=RED[1]),
        text(110, 262, "ff = 255", size=24, mono=True), text(110, 296, "full amount", size=21),
        box(240, 192, 160, 132, GREEN, rx=10), text(320, 224, "green", size=24, bold=True, fill=GREEN[1]),
        text(320, 262, "a5 = 165", size=24, mono=True), text(320, 296, "some", size=21),
        box(450, 192, 160, 132, BLUE, rx=10), text(530, 224, "blue", size=24, bold=True, fill=BLUE[1]),
        text(530, 262, "00 = 0", size=24, mono=True), text(530, 296, "none", size=21),
        swatch(120, 348, 110, 64, "#ffa500"), text(250, 392, "= orange", size=28, anchor="start", bold=True),
        box(40, 428, 560, 38, GREY, rx=10), text(320, 455, "Start with #, then red, green and blue.", size=21),
    ]))

    # 3. The 16 hex digits
    parts = ["Hex counts with 16 digits.", ]
    cells = []
    for row, (digits, y0) in enumerate((("01234567", 96), ("89ABCDEF", 226))):
        for k, d in enumerate(digits):
            x = 35 + k * 72
            letter = d.isalpha()
            cells.append(box(x, y0, 66, 62, AMBER if letter else BLUE, rx=8))
            cells.append(text(x + 33, y0 + 43, d, size=34, bold=True, mono=True, fill=AMBER[1] if letter else BLUE[1]))
            cells.append(text(x + 33, y0 + 92, str(int(d, 16)), size=22, fill=LINE))
    write("html-hex-digits.svg", svg("The 16 hexadecimal digits: 0 to 9, then A to F, which stand for 10 to 15", [
        text(320, 40, "The 16 hex digits", size=26, bold=True),
        text(320, 74, "The numbers 0 to 9, then the letters A to F", size=21),
        *cells,
        box(40, 344, 560, 112, GREY, rx=10),
        text(320, 376, "A is 10, B is 11 ... F is 15.", size=22),
        text(320, 408, "Two digits make one amount:", size=22),
        text(320, 440, "00 is none and ff is the most (255).", size=22, bold=True),
    ]))

    # 4. The parts of an rgb code
    X, SZ = 137, 38
    write("html-rgb-parts.svg", svg("The rgb colour code rgb(255, 165, 0): three numbers for red, green and blue, each from 0 to 255", [
        text(320, 40, "An rgb colour code", size=26, bold=True),
        f'<rect x="20" y="60" width="600" height="84" rx="10" fill="{CODE_BG}"/>',
        mono(X, 116, [("rgb(", C_TEXT), ("255", CR), (", ", C_TEXT), ("165", CG), (", ", C_TEXT), ("0", CB), (")", C_TEXT)], SZ),
        arrow(f"M{col(X, SZ, 4, 3)} 154L110 188"), arrow(f"M{col(X, SZ, 9, 3)} 154L320 188"), arrow(f"M{col(X, SZ, 14)} 154L530 188"),
        box(30, 192, 160, 132, RED, rx=10), text(110, 224, "red", size=24, bold=True, fill=RED[1]),
        text(110, 262, "255", size=28, mono=True), text(110, 296, "full amount", size=21),
        box(240, 192, 160, 132, GREEN, rx=10), text(320, 224, "green", size=24, bold=True, fill=GREEN[1]),
        text(320, 262, "165", size=28, mono=True), text(320, 296, "some", size=21),
        box(450, 192, 160, 132, BLUE, rx=10), text(530, 224, "blue", size=24, bold=True, fill=BLUE[1]),
        text(530, 262, "0", size=28, mono=True), text(530, 296, "none", size=21),
        swatch(120, 348, 110, 64, "#ffa500"), text(250, 392, "= orange", size=28, anchor="start", bold=True),
        box(40, 428, 560, 38, GREY, rx=10), text(320, 455, "Each number is from 0 to 255.", size=21),
    ]))

    # 5. One colour, three ways
    rows = [("Name", "orange", 190), ("Hex", "#ffa500", 270), ("RGB", "rgb(255, 165, 0)", 350)]
    parts = [text(320, 40, "One colour, three ways", size=26, bold=True), swatch(220, 60, 200, 100, "#ffa500", rx=12)]
    for label, value, y in rows:
        parts += [box(30, y, 110, 62, BLUE, rx=10), text(85, y + 41, label, size=26, bold=True, fill=BLUE[1]),
                  f'<rect x="150" y="{y}" width="460" height="62" rx="10" fill="{CODE_BG}"/>',
                  text(176, y + 42, value, size=30, anchor="start", mono=True, fill=C_TEXT)]
    parts += [text(320, 454, "All three give the same orange.", size=24, bold=True, fill=PURPLE[1])]
    write("html-same-colour.svg", svg("The colour orange written three ways: the name orange, the hex code #ffa500 and rgb(255, 165, 0)", parts))

    # 6. Mixing light: red, green and blue
    write("html-colour-mixing.svg", svg("Screens mix red, green and blue light: red and green make yellow, green and blue make cyan, red and blue make magenta, all three make white", [
        '<defs><clipPath id="cr"><circle cx="250" cy="160" r="88"/></clipPath><clipPath id="cg"><circle cx="390" cy="160" r="88"/></clipPath>'
        '<clipPath id="cb"><circle cx="320" cy="280" r="88"/></clipPath></defs>',
        text(320, 40, "Screens mix light", size=26, bold=True),
        '<rect x="20" y="56" width="600" height="324" rx="12" fill="#000000"/>',
        '<circle cx="250" cy="160" r="88" fill="#ff0000"/>', '<circle cx="390" cy="160" r="88" fill="#00ff00"/>', '<circle cx="320" cy="280" r="88" fill="#0000ff"/>',
        '<g clip-path="url(#cr)"><circle cx="390" cy="160" r="88" fill="#ffff00"/><circle cx="320" cy="280" r="88" fill="#ff00ff"/></g>',
        '<g clip-path="url(#cg)"><circle cx="320" cy="280" r="88" fill="#00ffff"/></g>',
        '<g clip-path="url(#cr)"><g clip-path="url(#cg)"><circle cx="320" cy="280" r="88" fill="#ffffff"/></g></g>',
        text(205, 130, "red", size=24, bold=True, fill="#ffffff"), text(428, 130, "green", size=24, bold=True, fill="#000000"),
        text(320, 340, "blue", size=24, bold=True, fill="#ffffff"),
        swatch(40, 398, 26, 26, "#ffff00", rx=4), text(76, 419, "red + green = yellow", size=21, anchor="start"),
        swatch(330, 398, 26, 26, "#00ffff", rx=4), text(366, 419, "green + blue = cyan", size=21, anchor="start"),
        swatch(40, 434, 26, 26, "#ff00ff", rx=4), text(76, 455, "red + blue = magenta", size=21, anchor="start"),
        swatch(330, 434, 26, 26, "#ffffff", rx=4), text(366, 455, "all three = white", size=21, anchor="start"),
    ]))

    # 7. Greys and lighter colours
    parts = [text(320, 36, "The same number three times makes a grey", size=22, bold=True)]
    for k, (v, name) in enumerate([(0, "black"), (85, "dark grey"), (170, "light grey"), (255, "white")]):
        x = 20 + k * 150
        parts += [swatch(x, 52, 130, 90, f"rgb({v},{v},{v})"), text(x + 65, 172, f"{v},{v},{v}", size=20, mono=True),
                  text(x + 65, 198, name, size=20, fill=LINE)]
    parts += [text(320, 252, "Raise green and blue to make red lighter", size=22, bold=True)]
    for k, v in enumerate([0, 85, 170, 255]):
        x = 20 + k * 150
        parts += [swatch(x, 268, 130, 90, f"rgb(255,{v},{v})"), text(x + 65, 388, f"255,{v},{v}", size=20, mono=True)]
    parts += [box(40, 410, 560, 54, GREY, rx=10), text(320, 444, "A bigger number means more of that colour.", size=22)]
    write("html-rgb-greys.svg", svg("Grey: the same number for red, green and blue, from 0, 0, 0 (black) to 255, 255, 255 (white). Lighter red: raise green and blue", parts))

    # 8. Contrast
    def card(x, y, bg, fg, label, ratio, ok):
        return [f'<rect x="{x}" y="{y}" width="290" height="90" rx="10" fill="{bg}" stroke="#475569" stroke-width="3"/>',
                text(x + 145, y + 58, label, size=34, bold=True, fill=fg),
                text(x + 145, y + 122, ratio, size=21, bold=True, fill=GREEN[1] if ok else RED[1])]
    write("html-contrast.svg", svg("Contrast: navy on white is 16 to 1 and white on teal 4.8 to 1, which are easy to read; yellow on white is 1.1 to 1 and grey on white 3.9 to 1, which are not", [
        text(320, 36, "Contrast: how well text stands out", size=24, bold=True),
        text(30, 70, "Easy to read", size=22, anchor="start", bold=True, fill=GREEN[1]),
        *card(20, 84, "#ffffff", "#000080", "Sports Day", "16 to 1", True), *card(330, 84, "#008080", "#ffffff", "Sports Day", "4.8 to 1", True),
        text(30, 250, "Hard to read", size=22, anchor="start", bold=True, fill=RED[1]),
        *card(20, 264, "#ffffff", "#ffff00", "Sports Day", "1.1 to 1", False), *card(330, 264, "#ffffff", "#808080", "Sports Day", "3.9 to 1", False),
        box(40, 400, 560, 70, AMBER, rx=10), text(320, 432, "Normal text needs at least 4.5 to 1", size=22, bold=True), text(320, 458, "to pass the AA check.", size=21),
    ]))

    # 9. Red on green
    def pane(x, bg, fg, label):
        return [f'<rect x="{x}" y="96" width="270" height="130" rx="10" fill="{bg}" stroke="#475569" stroke-width="3"/>',
                text(x + 135, 174, "SALE", size=46, bold=True, fill=fg), text(x + 135, 252, label, size=21, bold=True)]
    write("html-colour-clash.svg", svg("Red text on a green background has very low contrast, and looks almost the same grey in black and white; dark text on a pale background is clear", [
        text(320, 40, "Red on green is hard to read", size=26, bold=True),
        *pane(20, "#008000", "#ff0000", "In colour"), arrow("M298 160H342"), *pane(350, "#6e6e6e", "#808080", "Without colour"),
        text(320, 296, "Red and green are about the same light or dark,", size=21), text(320, 324, "and some people cannot tell them apart.", size=21),
        box(40, 350, 560, 112, GREEN, rx=10), text(320, 384, "Fix: make one colour dark and one light.", size=22, bold=True, fill=GREEN[1]),
        f'<rect x="150" y="402" width="340" height="44" rx="8" fill="#ffffe0" stroke="#475569" stroke-width="2"/>', text(320, 434, "Dark green on pale yellow", size=24, bold=True, fill="#006400"),
    ]))

    # 10. A short hex code
    SZ = 44; cw = CW * SZ; X1, X2 = 320 - 2 * cw, 320 - 3.5 * cw
    arrows = [arrow(f"M{round(X1 + (i + 0.5) * cw)} 168L{round(X2 + 2 * i * cw)} 204") for i in (1, 2, 3)]
    write("html-hex-short.svg", svg("The short hex code #f60 is the same as #ff6600: the browser doubles each digit", [
        text(320, 38, "A short hex code", size=26, bold=True),
        text(320, 80, "Short code", size=21, fill=LINE),
        '<rect x="20" y="90" width="600" height="76" rx="10" fill="#0b1220"/>',
        mono(round(X1), 146, [("#", C_TEXT), ("f", CR), ("6", CG), ("0", CB)], SZ),
        *arrows,
        '<rect x="20" y="208" width="600" height="76" rx="10" fill="#0b1220"/>',
        mono(round(X2), 264, [("#", C_TEXT), ("ff", CR), ("66", CG), ("00", CB)], SZ),
        text(320, 316, "Long code", size=21, fill=LINE),
        swatch(150, 336, 100, 56, "#ff6600"), text(274, 374, "= the same orange", size=26, anchor="start", bold=True),
        box(40, 408, 560, 60, GREY, rx=10), text(320, 434, "The browser doubles each digit.", size=22), text(320, 458, "f is ff, 6 is 66 and 0 is 00.", size=21),
    ]))


def section_5():
    CR, CG, CB = "#fca5a5", "#86efac", "#93c5fd"
    Y, S = "#fcd34d", "#fca5a5"          # attribute and value colours in the editor
    CW = 0.602

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{char_xs(x, pieces, size)}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def col(x, size, start, length=1):
        return round(x + (start + length / 2) * CW * size)

    def mini_robot(x, y, k=1.0):
        """A small robot picture (head and body) with its top left corner at x, y; about 80 x 90 at k = 1."""
        def r(a, b, w, h, fill, rx=6):
            return f'<rect x="{x + a * k:.1f}" y="{y + b * k:.1f}" width="{w * k:.1f}" height="{h * k:.1f}" rx="{rx * k:.1f}" fill="{fill}" stroke="#1e3a8a" stroke-width="{max(1.5, 2 * k):.1f}"/>'
        def c(a, b, rad, fill):
            return f'<circle cx="{x + a * k:.1f}" cy="{y + b * k:.1f}" r="{rad * k:.1f}" fill="{fill}" stroke="#1e3a8a" stroke-width="{max(1, 1.5 * k):.1f}"/>'
        return [f'<line x1="{x + 40 * k:.1f}" y1="{y:.1f}" x2="{x + 40 * k:.1f}" y2="{y + 12 * k:.1f}" stroke="#475569" stroke-width="{2 * k:.1f}"/>',
                c(40, 0, 4, "#ef4444"), r(10, 12, 60, 42, "#93c5fd", 9), c(28, 30, 8, "#ffffff"), c(52, 30, 8, "#ffffff"), c(28, 30, 3, "#1e293b"), c(52, 30, 3, "#1e293b"),
                r(20, 58, 40, 30, "#fde68a", 6)]

    # 1. The img tag and its two attributes
    code = [("<img", C_TAG), (" src", Y), ("=", C_TEXT), ('"robot.png"', S), (" alt", Y), ("=", C_TEXT), ('"A smiling robot"', S), (">", C_TAG)]
    X0, SZ = 22, 22
    parts = [text(320, 40, "The img tag", size=26, bold=True),
             f'<rect x="12" y="150" width="616" height="64" rx="10" fill="{CODE_BG}"/>', mono(X0, 192, code, SZ)]
    for c0, ln, label, colr, up in [(0, 4, "tag", BLUE, True), (5, 3, "src", AMBER, False), (16, 3, "alt", AMBER, True)]:
        cx = col(X0, SZ, c0, ln)
        parts += [arrow(f"M{cx} {142 if up else 222}V{102 if up else 262}", head=False, color=colr[1], width=3), text(cx, 90 if up else 290, label, size=24, bold=True, fill=colr[1], mono=True)]
    parts += [box(30, 322, 580, 62, AMBER, rx=10), text(320, 350, "src: the picture's file name or web address", size=21, bold=True), text(320, 374, "alt: a few words that describe the picture", size=21, bold=True),
              box(30, 396, 580, 64, GREEN, rx=10), text(320, 424, "img is an empty tag: it has no closing tag", size=21, bold=True), text(320, 448, "and it is not written as </img>.", size=21)]
    write("html-img-parts.svg", svg("The img tag <img src=\"robot.png\" alt=\"A smiling robot\">: img is the tag, src is the file name or web address of the picture, alt is words describing the picture. The tag is empty, so it has no closing tag", parts))

    # 2. The picture sits in the same folder as the page
    parts = [text(320, 38, "The page and the picture share a folder", size=24, bold=True),
             f'<path d="M30 70h120l16 20h284a10 10 0 0 1 10 10v200a10 10 0 0 1-10 10H40a10 10 0 0 1-10-10z" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>',
             text(60, 112, "my-website", size=22, anchor="start", bold=True, fill=AMBER[1], mono=True),
             box(60, 140, 190, 120, WHITE, rx=8), text(155, 176, "my-page.html", size=20, mono=True, bold=True), text(155, 204, "the web page", size=19, fill=LINE),
             *code_panel(66, 214, 178, 38, [[("<img src=", C_TAG), ('"robot.png"', S)]], size=13, pad=10),
             box(290, 140, 160, 120, WHITE, rx=8), *mini_robot(330, 150, 0.62), text(370, 238, "robot.png", size=20, mono=True, bold=True), text(370, 256, "", size=10),
             arrow("M240 232C262 232 262 210 288 210"),
             text(320, 342, "robot.png is in the same folder, so the page finds it by its name.", size=20),
             box(30, 366, 580, 100, BLUE, rx=10), text(320, 398, "A picture in a different folder needs the folder name too:", size=21),
             f'<rect x="130" y="412" width="380" height="42" rx="8" fill="{CODE_BG}"/>', text(320, 441, 'src="pictures/robot.png"', size=22, mono=True, fill=C_TEXT)]
    write("html-same-folder.svg", svg("A folder called my-website holds the web page my-page.html and the picture robot.png. The page uses src=\"robot.png\" and the browser finds it because the picture is in the same folder. A picture in another folder needs the folder name too, like pictures/robot.png", parts))

    # 3. The parts of a web address
    SZ3 = 14
    pieces = [("https://", CR), ("computelounge.com", CG), ("/images/html-course/samples/", CB), ("robot.png", Y)]
    url = "".join(t for t, _ in pieces)
    X3 = 320 - len(url) * CW * SZ3 / 2
    parts = [text(320, 38, "A picture's web address", size=26, bold=True), f'<rect x="10" y="64" width="620" height="60" rx="10" fill="{CODE_BG}"/>', mono(round(X3), 100, pieces, SZ3)]
    labels = [("how to fetch it", RED, CR), ("the website", GREEN, CG), ("the folder on that website", BLUE, CB), ("the file name", AMBER, Y)]
    shown = ["https://", "computelounge.com", "/images/.../samples/", "robot.png"]
    for (t, cc), (lab, colr, light), sh, y in zip(pieces, labels, shown, (156, 226, 296, 366)):
        parts += [box(40, y - 26, 560, 56, colr, rx=10), f'<rect x="40" y="{y - 26}" width="16" height="56" rx="6" fill="{light}"/>',
                  text(76, y + 8, sh, size=19, anchor="start", mono=True, bold=True, fill=colr[1]), text(590, y + 8, lab, size=20, anchor="end", bold=True)]
    parts += [text(320, 436, "Copy the whole address, from https:// to the end.", size=21, bold=True, fill=PURPLE[1]), text(320, 462, "One missing letter and the picture will not load.", size=20, fill=LINE)]
    write("html-web-address.svg", svg("A web address for a picture split into four parts: https:// says how to fetch it, computelounge.com is the website, /images/html-course/samples/ is the folder on that website, and robot.png is the file name", parts))

    # 4. File types
    parts = [text(320, 36, "Four picture file types", size=26, bold=True)]
    for k, (ext, use, note, colr) in enumerate([(".jpg", "Photos", "Many colours. Small files.", BLUE), (".png", "Graphics and logos", "Can have see-through parts.", GREEN),
                                                (".gif", "Simple pictures", "Few colours. Can move.", AMBER), (".svg", "Drawings", "Stay sharp at any size.", PURPLE)]):
        x, y = 24 + (k % 2) * 300, 64 + (k // 2) * 190
        parts += [box(x, y, 292, 176, colr, rx=12), text(x + 146, y + 62, ext, size=48, bold=True, mono=True, fill=colr[1]), text(x + 146, y + 102, use, size=24, bold=True),
                  text(x + 146, y + 136, note, size=19, fill=INK)]
    parts += [text(320, 464, "The file name must end with the file type.", size=21, bold=True)]
    write("html-file-types.svg", svg("Four picture file types: jpg for photos, png for graphics and logos that can have see-through parts, gif for simple pictures that can move, and svg for drawings that stay sharp at any size", parts))

    # 5. Who owns a picture
    parts = [text(320, 36, "Who owns a picture you find online?", size=24, bold=True)]
    rows = [(("You made it",), ("Use it freely.",), GREEN), (("The website says it is", "free to use"), ("Use it.", "Give credit if it asks."), GREEN), (("It says nothing",), ("Do not use it.", "Ask the owner, or find another."), RED)]
    for k, (q, a, colr) in enumerate(rows):
        y = 66 + k * 124
        parts += [box(30, y, 270, 96, GREY, rx=10), arrow(f"M300 {y + 48}H340"), box(340, y, 270, 96, colr, rx=10)]
        for i, line in enumerate(q):
            parts += [text(165, y + (56 if len(q) == 1 else 42 + i * 28), line, size=21, bold=True)]
        for i, line in enumerate(a):
            parts += [text(475, y + (56 if len(a) == 1 else 40 + i * 28), line, size=21 if i == 0 else 18, bold=(i == 0), fill=colr[1] if i == 0 else INK)]
    parts += [text(320, 450, "Most pictures belong to someone.", size=20, bold=True, fill=PURPLE[1]), text(320, 474, "Being easy to copy does not make a picture free.", size=19, fill=LINE)]
    write("html-picture-rights.svg", svg("Who owns a picture you find online: if you made it, use it freely; if the site says it is free to use, use it and give credit if it asks; if it says nothing, do not use it, ask the owner or find another picture", parts))

    # 6. The file name must match exactly
    parts = [text(320, 38, "The file name must match exactly", size=24, bold=True), box(30, 56, 580, 70, GREY, rx=10), text(60, 83, "The file on the computer:", size=19, anchor="start", fill=LINE), text(60, 112, "robot.png", size=30, anchor="start", mono=True, bold=True)]
    for k, (src, ok, why) in enumerate([('src="robot.png"', True, "Exactly the same"), ('src="Robot.png"', False, "Capital R: not the same"), ('src="robot.jpg"', False, "Wrong file type"), ('src="my robot.png"', False, "A space: not the same")]):
        y = 150 + k * 78
        colr = GREEN if ok else RED
        parts += [box(30, y, 580, 64, colr, rx=10), f'<rect x="44" y="{y + 11}" width="290" height="42" rx="8" fill="{CODE_BG}"/>', text(60, y + 41, src, size=21, anchor="start", mono=True, fill=C_TEXT),
                  text(350, y + 40, ("✓ " if ok else "✗ ") + why, size=20, anchor="start", bold=True, fill=colr[1])]
    parts += [text(320, 470, "Tip: use small letters and no spaces in picture names.", size=20, bold=True, fill=PURPLE[1])]
    write("html-exact-name.svg", svg("The picture file is robot.png. src=\"robot.png\" matches exactly, but Robot.png with a capital R, robot.jpg with the wrong file type and my robot.png with a different name all fail. Tip: use small letters and no spaces in picture names", parts))

    # 7. What alt text is for
    def page(x, label, robot):
        out = [box(x, 70, 280, 200, WHITE, rx=10)]
        if robot:
            out += mini_robot(x + 100, 100, 1.0)
        else:
            out += [f'<rect x="{x + 70}" y="104" width="140" height="100" rx="6" fill="#f1f5f9" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 6"/>',
                    text(x + 140, 160, "A smiling robot", size=19, italic=True), text(x + 140, 186, "(the alt text)", size=15, fill=LINE)]
        return out + [text(x + 140, 296, label, size=20, bold=True)]
    parts = [text(320, 36, "What alt text is for", size=26, bold=True), *page(30, "The picture loads", True), *page(330, "The picture is missing", False),
             box(30, 322, 580, 140, PURPLE, rx=12), text(320, 356, "Alt text is also read aloud to people who cannot see the picture,", size=20), text(320, 382, "and it helps search engines understand your page.", size=20),
             f'<rect x="150" y="404" width="340" height="44" rx="22" fill="#ffffff" stroke="{PURPLE[1]}" stroke-width="3"/>', text(320, 433, "\u201cA smiling robot\u201d", size=22, bold=True, fill=PURPLE[1], italic=True)]
    write("html-alt-text.svg", svg("Alt text is shown in place of a picture that is missing, read aloud by a screen reader for people who cannot see the picture, and used by search engines. A robot picture is shown on the left, and on the right the words A smiling robot appear where the picture should be", parts))

    # 8. Good and weak alt text
    parts = [text(320, 36, "Write alt text that describes the picture", size=24, bold=True)]
    for k, (alt, ok, why) in enumerate([("image", False, "Says nothing about this picture"), ("IMG_2043.jpg", False, "A file name means nothing to a listener"), ("robot", False, "Too short: what is it doing?"), ("A smiling blue robot waving", True, "Short, clear and specific")]):
        y = 62 + k * 94
        colr = GREEN if ok else RED
        parts += [box(24, y, 592, 80, colr, rx=10), f'<rect x="38" y="{y + 10}" width="400" height="34" rx="6" fill="{CODE_BG}"/>', text(52, y + 34, f'alt="{alt}"', size=19, anchor="start", mono=True, fill=C_TEXT),
                  text(560, y + 34, "✓" if ok else "✗", size=34, bold=True, fill=colr[1]), text(38, y + 66, why, size=19, anchor="start", fill=INK)]
    parts += [text(320, 458, "No picture of use to the page? Use alt=\"\" so screen readers skip it.", size=17, fill=LINE)]
    write("html-alt-good-bad.svg", svg("Weak alt text and good alt text: alt=image, alt=IMG_2043.jpg and alt=robot say too little, while alt=A smiling blue robot waving is short, clear and specific", parts))

    # 9. Width and height
    parts = [text(320, 36, "Width and height", size=26, bold=True)]
    for k, (w, label) in enumerate([(60, 'width="100"'), (95, 'width="160"'), (150, 'width="250"')]):
        cx = [110, 320, 530][k]
        parts += [*mini_robot(cx - w / 2, 250 - w * 1.125, w / 80), text(cx, 278, label, size=17, mono=True, bold=True)]
    parts += [text(320, 318, "Set only the width, and the height follows.", size=21, bold=True),
              box(30, 346, 280, 120, GREEN, rx=10), *mini_robot(40, 360, 0.62), text(180, 396, 'width="200"', size=18, anchor="start", mono=True), text(180, 424, "Looks right", size=21, bold=True, anchor="start", fill=GREEN[1]),
              box(330, 346, 280, 120, RED, rx=10),
              f'<g transform="translate(350 380) scale(1.35 0.45)">' + "".join(mini_robot(0, 0, 0.8)) + '</g>',
              text(470, 396, 'width="200"', size=18, anchor="start", mono=True), text(470, 420, 'height="50"', size=18, anchor="start", mono=True), text(470, 448, "Stretched", size=21, bold=True, anchor="start", fill=RED[1])]
    write("html-img-size.svg", svg("The same robot picture shown at widths 100, 160 and 250 pixels, growing but keeping its shape. Setting only the width keeps the shape. Setting both width and height to different proportions stretches the picture", parts))


def notes_4():
    CR, CG, CB = "#fca5a5", "#86efac", "#93c5fd"   # red, green and blue on the dark code background
    CW = 0.602

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def swatch(x, y, w, h, fill, rx=8):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="#475569" stroke-width="3"/>'

    # 1. color is the text, background-color is behind the text
    def row(y, code, bg, fg, label):
        lines = code.split("|")
        if len(lines) == 1:
            code_text = [text(36, y + 40, lines[0], size=21, anchor="start", mono=True, fill=C_TEXT)]
        else:
            code_text = [text(36, y + 27, lines[0], size=19, anchor="start", mono=True, fill=C_TEXT), text(36, y + 52, lines[1], size=19, anchor="start", mono=True, fill=C_TEXT)]
        return [f'<rect x="20" y="{y}" width="330" height="62" rx="8" fill="{CODE_BG}"/>', *code_text,
                arrow(f"M356 {y + 31}H388"),
                f'<rect x="394" y="{y}" width="226" height="62" rx="8" fill="{bg}" stroke="#475569" stroke-width="3"/>',
                text(507, y + 42, "Hello", size=32, bold=True, fill=fg),
                text(320, y + 90, label, size=20, fill=LINE)]
    write("html-bg-vs-text.svg", svg("Three code lines and what they show: color red makes red text on white, background-color yellow makes black text on a yellow background, and both together make red text on a yellow background", [
        text(320, 38, "Text colour or background colour?", size=26, bold=True),
        *row(64, "color: red", "#ffffff", "#ff0000", "color changes the text"),
        *row(184, "background-color: yellow", "#ffff00", "#000000", "background-color changes the space behind the text"),
        *row(304, "color: red;|background-color: yellow", "#ffff00", "#ff0000", "Use both together, with a semicolon between them"),
        text(320, 450, "Write color and background-color the American way.", size=20, bold=True, fill=PURPLE[1]),
    ]))

    # 2. How a hex pair becomes a number from 0 to 255
    def pair(y, a, b, an, bn, total, colr):
        return [box(24, y, 592, 108, colr, rx=12),
                text(40, y + 68, a + b, size=54, bold=True, anchor="start", mono=True, fill=colr[1]),
                text(236, y + 36, f"{a} is {an}, so {an} x 16 = {an * 16}", size=20, anchor="start"),
                text(236, y + 64, f"{b} is {bn}, so {bn} x 1 = {bn}", size=20, anchor="start"),
                text(236, y + 94, f"{an * 16} + {bn} = {total}", size=22, anchor="start", bold=True, fill=colr[1])]
    write("html-hex-pair-maths.svg", svg("How a pair of hex digits becomes a number from 0 to 255: ff is 15 times 16 plus 15, which is 255; a5 is 10 times 16 plus 5, which is 165; 00 is 0", [
        text(320, 38, "A pair of hex digits is a number", size=26, bold=True),
        *pair(54, "f", "f", 15, 15, 255, RED), *pair(172, "a", "5", 10, 5, 165, GREEN),
        box(24, 290, 592, 80, BLUE, rx=12), text(40, 346, "00", size=54, bold=True, anchor="start", mono=True, fill=BLUE[1]),
        text(236, 340, "0 x 16 + 0 = 0: none at all", size=22, anchor="start", bold=True, fill=BLUE[1]),
        box(40, 388, 560, 74, GREY, rx=10), text(320, 420, "The first digit counts 16 times.", size=22), text(320, 450, "The second digit counts once.", size=22),
    ]))

    # 3. Bars for rgb(255, 165, 0)
    parts = [text(320, 38, "rgb(255, 165, 0) as three bars", size=26, bold=True)]
    for k, (name, v, colr) in enumerate([("red", 255, "#ff0000"), ("green", 165, "#00a000"), ("blue", 0, "#0000ff")]):
        y = 76 + k * 92
        w = round(v / 255 * 400)
        parts += [text(24, y + 42, name, size=24, anchor="start", bold=True),
                  f'<rect x="130" y="{y}" width="400" height="56" rx="8" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>',
                  f'<rect x="130" y="{y}" width="{max(w, 0)}" height="56" rx="8" fill="{colr}"/>' if v else "",
                  text(556, y + 40, str(v), size=28, bold=True, mono=True, anchor="start")]
    parts += [text(130, 362, "0", size=20, anchor="middle"), text(530, 362, "255", size=20, anchor="middle"), text(330, 362, "none  to  the most", size=20, fill=LINE),
              swatch(30, 388, 90, 64, "rgb(255,165,0)"), text(140, 428, "= orange: full red, some green, no blue", size=22, anchor="start", bold=True)]
    write("html-rgb-bars.svg", svg("Three bars for rgb(255, 165, 0): the red bar is full at 255, the green bar is about two thirds full at 165 and the blue bar is empty at 0, which together make orange", parts))

    # 4. Darker and lighter
    parts = [text(320, 36, "Make a colour darker or lighter", size=26, bold=True),
             text(320, 74, "Darker: lower the high numbers", size=22, bold=True, fill=BLUE[1])]
    for k, (r, g, b) in enumerate([(0, 128, 255), (0, 85, 170), (0, 43, 85), (0, 0, 0)]):
        x = 20 + k * 150
        parts += [swatch(x, 90, 130, 90, f"rgb({r},{g},{b})"), text(x + 65, 208, f"{r},{g},{b}", size=19, mono=True)]
    parts += [text(320, 272, "Lighter: raise the low numbers", size=22, bold=True, fill=BLUE[1])]
    for k, (r, g, b) in enumerate([(0, 128, 255), (85, 170, 255), (170, 213, 255), (255, 255, 255)]):
        x = 20 + k * 150
        parts += [swatch(x, 288, 130, 90, f"rgb({r},{g},{b})"), text(x + 65, 406, f"{r},{g},{b}", size=19, mono=True)]
    parts += [box(40, 424, 560, 44, GREY, rx=10), text(320, 453, "All zeros is black. All 255s is white.", size=22)]
    write("html-darker-lighter.svg", svg("One blue made darker by lowering its numbers until it reaches black, and lighter by raising its low numbers until it reaches white", parts))

    # 5. The contrast scale
    X = lambda r: round(40 + (r - 1) / 20 * 560)

    def dot(cx, cy, n, colr):
        return [f'<circle cx="{cx}" cy="{cy}" r="10" fill="{colr}"/>', text(cx, cy + 5, str(n), size=14, bold=True, fill="#ffffff")]
    items = [(1.1, "Yellow on white", False), (3.9, "Grey on white", False), (4.8, "White on teal", True), (16, "Navy on white", True)]
    parts = [text(320, 36, "The contrast scale", size=26, bold=True),
             f'<rect x="40" y="150" width="{X(4.5) - 40}" height="44" fill="#fecaca" stroke="#475569" stroke-width="2"/>',
             f'<rect x="{X(4.5)}" y="150" width="{600 - X(4.5)}" height="44" fill="#bbf7d0" stroke="#475569" stroke-width="2"/>',
             text(86, 178, "fail", size=22, bold=True, fill=RED[1]), text(370, 178, "pass", size=22, bold=True, fill=GREEN[1]),
             f'<path d="M{X(4.5)} 100V204" stroke="#1e293b" stroke-width="4"/>', text(X(4.5) + 10, 86, "4.5 to 1: the pass mark", size=21, bold=True, anchor="start"),
             text(40, 226, "1", size=20), text(600, 226, "21", size=20)]
    for n, (r, label, ok) in enumerate(items, 1):
        colr = GREEN[1] if ok else RED[1]
        cy = 232 if ok else 130
        parts += [f'<path d="M{X(r)} {cy + (-10 if ok else 10)}V{194 if ok else 150}" stroke="{colr}" stroke-width="3"/>' if False else "",
                  f'<path d="M{X(r)} {150 if not ok else 194}V{cy}" stroke="{colr}" stroke-width="3"/>', *dot(X(r), cy, n, colr)]
    for n, (r, label, ok) in enumerate(items, 1):
        colr = GREEN[1] if ok else RED[1]
        y = 286 + (n - 1) * 44
        parts += [*dot(60, y, n, colr), text(84, y + 7, f"{label}: {r} to 1", size=22, anchor="start", bold=True, fill=colr),
                  text(430, y + 7, "passes" if ok else "fails", size=22, anchor="start", fill=colr)]
    parts += [text(320, 472, "The higher the ratio, the easier it is to read.", size=20, fill=LINE)]
    write("html-contrast-scale.svg", svg("A scale of contrast ratios from 1 to 21 with the 4.5 pass mark: yellow on white at 1.1 and grey on white at 3.9 fail, white on teal at 4.8 and navy on white at 16 pass", parts))


def notes_5():
    """The five diagrams that are new in the Section 5 notes. The lesson diagrams are reused in the notes with their lesson alt text."""
    Y, S = "#fcd34d", "#fca5a5"          # attribute and value colours in the editor
    OLD, NEW = "#94a3b8", "#fcd34d"      # code already written, and the piece just added
    GOOD = "#86efac"
    CW = 0.602

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    # 1. Build an img tag one piece at a time
    steps = [([("<img", NEW)], "1. Start with the tag name", BLUE),
             ([("<img", OLD), (' src="robot.png"', NEW)], "2. Add src: which picture to show", AMBER),
             ([("<img", OLD), (' src="robot.png"', OLD), (' alt="A smiling robot"', NEW)], "3. Add alt: what the picture shows", AMBER),
             ([("<img", OLD), (' src="robot.png"', OLD), (' alt="A smiling robot"', OLD), (">", NEW)], "4. Finish with > and nothing else", GREEN)]
    parts = [text(320, 36, "Build an img tag, one piece at a time", size=24, bold=True)]
    for k, (pieces, label, colr) in enumerate(steps):
        y = 58 + k * 96
        parts += [f'<rect x="20" y="{y}" width="600" height="44" rx="8" fill="{CODE_BG}"/>', mono(34, y + 31, pieces, 20), text(320, y + 74, label, size=21, bold=True, fill=colr[1])]
    parts += [text(320, 458, "There is no closing tag: img is an empty tag.", size=21, bold=True, fill=PURPLE[1])]
    write("html-img-build.svg", svg("An img tag built in four steps: first the tag name img, then src=robot.png to say which picture to show, then alt=A smiling robot to say what it shows, and finally the greater than sign. There is no closing tag because img is an empty tag", parts))

    # 2. Copy a picture's address
    def row_label(y, n, a, b):
        return [f'<circle cx="46" cy="{y}" r="22" fill="{BLUE[1]}"/>', text(46, y + 9, str(n), size=26, bold=True, fill="#ffffff"),
                text(84, y - 4, a, size=22, anchor="start", bold=True), text(84, y + 24, b, size=22, anchor="start", bold=True)]
    parts = [text(320, 36, "Copy a picture's web address", size=24, bold=True)]
    # row 1: right-click the picture
    parts += [box(14, 56, 612, 112, GREY, rx=12), *row_label(112, 1, "Right-click", "the picture"),
              '<rect x="330" y="68" width="150" height="88" rx="6" fill="#bae6fd" stroke="#475569" stroke-width="3"/>',
              '<circle cx="440" cy="94" r="14" fill="#fcd34d"/>', '<path d="M330 156V132L372 104L408 128L436 112L480 140V156z" fill="#86efac"/>',
              '<rect x="330" y="68" width="150" height="88" rx="6" fill="none" stroke="#475569" stroke-width="3"/>',
              '<path d="M440 120l0 34l9-8l7 16l8-4l-7-16l12 0z" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>']
    # row 2: choose Copy image address
    parts += [box(14, 182, 612, 126, GREY, rx=12), *row_label(245, 2, "Choose Copy", "image address")]
    for k, (item, hot) in enumerate([("Open image in new tab", False), ("Copy image address", True), ("Save image as", False)]):
        y = 192 + k * 36
        parts += [f'<rect x="300" y="{y}" width="300" height="34" rx="4" fill="{"#fde68a" if hot else "#ffffff"}" stroke="{AMBER[1] if hot else "#94a3b8"}" stroke-width="{3 if hot else 2}"/>',
                  text(314, y + 24, item, size=19, anchor="start", bold=hot)]
    # row 3: paste into src
    parts += [box(14, 322, 612, 112, GREY, rx=12), *row_label(378, 3, "Paste it", "into src"),
              f'<rect x="250" y="346" width="364" height="64" rx="8" fill="{CODE_BG}"/>',
              mono(262, 372, [("<img ", C_TAG), ("src", Y), ("=", C_TEXT), ('"', S)], 17),
              mono(262, 398, [("https://example.com/tree.png", GOOD), ('"', S)], 17),
              text(320, 466, "First ask: who owns this picture?", size=21, bold=True, fill=PURPLE[1])]
    write("html-copy-address.svg", svg("Three steps to use a picture from another website. Step one: right-click the picture. Step two: choose Copy image address from the menu. Step three: paste the address into src, between the quote marks. A reminder says to ask who owns the picture first", parts))

    # 3. Use a picture from your own device
    def card(x, y, n, title):
        return [box(x, y, 296, 186, GREY, rx=12), f'<circle cx="{x + 30}" cy="{y + 30}" r="18" fill="{BLUE[1]}"/>', text(x + 30, y + 38, str(n), size=22, bold=True, fill="#ffffff"),
                text(x + 58, y + 38, title, size=22, anchor="start", bold=True)]
    parts = [text(320, 34, "Use a picture from your device", size=24, bold=True)]
    # 1 rename
    parts += [*card(14, 52, 1, "Name it well"),
              f'<rect x="34" y="106" width="256" height="34" rx="6" fill="{RED[0]}" stroke="{RED[1]}" stroke-width="2"/>', text(48, 130, "My Cat.JPG", size=19, anchor="start", mono=True), text(272, 130, "✗", size=24, bold=True, anchor="end", fill=RED[1]),
              f'<rect x="34" y="150" width="256" height="34" rx="6" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="2"/>', text(48, 174, "my-cat.jpg", size=19, anchor="start", mono=True), text(272, 174, "✓", size=24, bold=True, anchor="end", fill=GREEN[1])]
    # 2 add picture
    parts += [*card(330, 52, 2, "Press Add picture"),
              f'<rect x="372" y="118" width="212" height="52" rx="26" fill="{BLUE[1]}"/>', text(478, 152, "Add picture", size=24, bold=True, fill="#ffffff"),
              text(478, 196, "", size=10), text(478, 204, "", size=10)]
    # 3 write name
    parts += [*card(14, 254, 3, "Use its name in src"),
              f'<rect x="34" y="308" width="256" height="66" rx="8" fill="{CODE_BG}"/>', mono(46, 334, [("<img ", C_TAG), ("src", Y), ("=", C_TEXT), ('"my-cat.jpg"', S)], 17), mono(46, 360, [("alt", Y), ("=", C_TEXT), ('"My cat"', S), (">", C_TAG)], 17)]
    # 4 check the preview
    parts += [*card(330, 254, 4, "Check the preview"),
              '<rect x="372" y="312" width="86" height="64" rx="6" fill="#bae6fd" stroke="#475569" stroke-width="3"/>', '<circle cx="440" cy="332" r="9" fill="#fcd34d"/>', '<path d="M372 376V358L400 336L420 352L436 344L458 362V376z" fill="#86efac"/>',
              '<rect x="372" y="312" width="86" height="64" rx="6" fill="none" stroke="#475569" stroke-width="3"/>',
              text(474, 340, "✓", size=34, bold=True, anchor="start", fill=GREEN[1]), text(474, 366, "It shows", size=19, anchor="start", bold=True)]
    parts += [text(320, 466, "The name in src must be the name of the file.", size=21, bold=True, fill=PURPLE[1])]
    write("html-add-picture.svg", svg("Four steps to use your own picture: rename it with small letters and a hyphen, like my-cat.jpg instead of My Cat.JPG; press the Add picture button in the editor; write its name in src; check that the picture shows in the preview. The name in src must be the name of the file", parts))

    # 4. Which alt text?
    parts = [text(320, 34, "Which alt text should I write?", size=24, bold=True),
             box(110, 50, 420, 76, BLUE, rx=12), text(320, 83, "Does the picture tell the reader", size=21, bold=True), text(320, 111, "something new?", size=21, bold=True),
             arrow("M240 126L170 176"), arrow("M400 126L470 176"),
             text(160, 156, "Yes", size=22, bold=True, anchor="end", fill=GREEN[1]), text(480, 156, "No", size=22, bold=True, anchor="start", fill=AMBER[1]),
             box(20, 182, 292, 150, GREEN, rx=12), text(166, 214, "Describe it", size=24, bold=True, fill=GREEN[1]),
             f'<rect x="34" y="228" width="264" height="52" rx="8" fill="{CODE_BG}"/>', mono(44, 250, [("alt", Y), ("=", C_TEXT), ('"A red and', S)], 16), mono(44, 270, [("white rocket", S), ('"', S)], 16),
             text(166, 312, "A few clear words", size=19),
             box(328, 182, 292, 150, AMBER, rx=12), text(474, 214, "Leave it empty", size=24, bold=True, fill=AMBER[1]),
             f'<rect x="342" y="228" width="264" height="52" rx="8" fill="{CODE_BG}"/>', mono(354, 261, [("alt", Y), ("=", C_TEXT), ('""', S)], 20),
             text(474, 304, "It is only for looks.", size=18), text(474, 324, "Screen readers skip it.", size=18),
             box(20, 350, 600, 112, GREY, rx=12), text(320, 384, "Say what the picture shows, in a few words.", size=21, bold=True),
             text(320, 414, "Do not use a file name, like rocket.png.", size=20), text(320, 442, "Do not start with \u201cpicture of\u201d.", size=20)]
    write("html-alt-decision.svg", svg("A guide to choosing alt text. If the picture tells the reader something new, describe it in a few clear words, like A red and white rocket. If the picture is only for looks, leave the alt empty with alt equals two quote marks, and screen readers will skip it. Do not use a file name and do not start with picture of", parts))

    # 5. Why set only the width
    def pic(x, y, w, h, base=(160, 120)):
        sx, sy = w / base[0], h / base[1]
        return (f'<g transform="translate({x} {y}) scale({sx:.4f} {sy:.4f})">'
                '<rect width="160" height="120" fill="#bae6fd"/><circle cx="118" cy="34" r="16" fill="#fcd34d" stroke="#b45309" stroke-width="3" vector-effect="non-scaling-stroke"/>'
                '<path d="M0 120V84L44 48L82 78L110 62L160 98V120z" fill="#86efac" stroke="#15803d" stroke-width="3" vector-effect="non-scaling-stroke"/>'
                '<rect width="160" height="120" fill="none" stroke="#475569" stroke-width="3" vector-effect="non-scaling-stroke"/></g>')
    parts = [text(320, 34, "Why set only the width?", size=24, bold=True),
             box(14, 50, 200, 262, GREY, rx=12), text(114, 82, "The real picture", size=20, bold=True), pic(34, 104, 160, 120), text(114, 258, "400 wide", size=19), text(114, 284, "300 high", size=19),
             box(220, 50, 200, 262, GREEN, rx=12), text(320, 82, 'width="200"', size=20, bold=True, mono=True), pic(240, 104, 80, 60), text(320, 198, "200 wide", size=19), text(320, 224, "150 high: worked out", size=19), text(320, 250, "by the browser", size=19), text(320, 284, "✓ Same shape", size=21, bold=True, fill=GREEN[1]),
             box(426, 50, 200, 262, RED, rx=12), text(526, 82, 'width="200"', size=20, bold=True, mono=True), text(526, 106, 'height="100"', size=20, bold=True, mono=True), pic(446, 122, 80, 40), text(526, 198, "200 wide", size=19), text(526, 224, "100 high: too short", size=19), text(526, 284, "✗ Stretched", size=21, bold=True, fill=RED[1]),
             box(14, 332, 612, 130, PURPLE, rx=12), text(320, 368, "Set only the width.", size=24, bold=True, fill=PURPLE[1]),
             text(320, 402, "The browser works out the height,", size=21), text(320, 430, "so the picture keeps its shape.", size=21)]
    write("html-keep-shape.svg", svg("A picture that is really 400 pixels wide and 300 high. With width=200 only, the browser works out the height as 150 and the picture keeps its shape. With width=200 and height=100, the picture is squashed flat and stretched out of shape. Set only the width", parts))


def section_6():
    CR, CG, CB = "#fca5a5", "#86efac", "#93c5fd"
    Y, S = "#fcd34d", "#fca5a5"          # attribute and value colours in the editor
    LINK = "#1d4ed8"                      # how a browser draws a link
    CW = 0.602

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{char_xs(x, pieces, size)}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def col(x, size, start, length=1):
        return round(x + (start + length / 2) * CW * size)

    def link_text(x, y, s, size=22, anchor="start", fill=LINK):
        """Text drawn the way a browser draws a link: blue and underlined."""
        return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" text-decoration="underline" xml:space="preserve">{escape(s)}</text>'

    def win(x, y, w, h, tabs, active, lines):
        """A small browser window: a strip of tabs and a white page. tabs: names; active: index; lines: ready-made parts drawn in the page."""
        out = [box(x, y, w, h, ("#f1f5f9", "#475569"), rx=10)]
        tx = x + 12
        for k, name in enumerate(tabs):
            on = k == active
            out += [f'<path d="M{tx} {y + 38}V{y + 14}a6 6 0 0 1 6-6h96a6 6 0 0 1 6 6V{y + 38}" fill="{"#ffffff" if on else "#cbd5e1"}" stroke="#475569" stroke-width="2"/>',
                    text(tx + 54, y + 30, name, size=18, bold=on)]
            tx += 118
        out += [f'<rect x="{x + 8}" y="{y + 38}" width="{w - 16}" height="{h - 46}" rx="4" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>']
        return out + lines

    def mini_rocket(x, y, k=1.0):
        """A small red rocket with its top left corner at x, y; about 60 x 100 at k = 1."""
        def P(d, fill):
            return f'<path d="{d}" transform="translate({x} {y}) scale({k})" fill="{fill}" stroke="#7f1d1d" stroke-width="{2 / k:.2f}" stroke-linejoin="round"/>'
        return [P("M30 0C46 18 50 40 46 70H14C10 40 14 18 30 0Z", "#ef4444"),
                f'<circle cx="{x + 30 * k:.1f}" cy="{y + 34 * k:.1f}" r="{7 * k:.1f}" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="{2 * k:.1f}"/>',
                P("M14 52L2 76H14Z", "#b91c1c"), P("M46 52L58 76H46Z", "#b91c1c"), P("M20 70H40L30 92Z", "#fbbf24")]

    # 1. The parts of a link
    code = [("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S), (">", C_TAG), ("Visit NASA", C_TEXT), ("</a>", C_TAG)]
    X0, SZ = 50, 20
    parts = [text(320, 38, "The parts of a link", size=26, bold=True),
             f'<rect x="40" y="186" width="560" height="64" rx="10" fill="{CODE_BG}"/>', mono(X0, 226, code, SZ)]
    for c0, ln, label, colr, y0 in [(0, 2, "a tag", BLUE, 96), (3, 4, "href", AMBER, 138), (8, 22, "the address", RED, 96)]:
        cx = col(X0, SZ, c0, ln)
        parts += [arrow(f"M{cx} {y0 + 10}V180", head=False, color=colr[1], width=3), text(cx, y0, label, size=22, bold=True, fill=colr[1], mono=label in ("href",))]
    for c0, ln, label, colr, y0 in [(31, 10, "link text", GREEN, 306), (41, 4, "closing tag", BLUE, 350)]:
        cx = col(X0, SZ, c0, ln)
        parts += [arrow(f"M{cx} 256V{y0 - 24}", head=False, color=colr[1], width=3), text(cx, y0, label, size=22, bold=True, fill=colr[1])]
    parts += [box(24, 384, 592, 84, AMBER, rx=10), text(320, 416, "href says where the link goes.", size=22, bold=True),
              text(320, 448, "The link text is the words the visitor clicks.", size=22, bold=True)]
    write("html-link-parts.svg", svg("The link <a href=\"https://www.nasa.gov\">Visit NASA</a> with its parts labelled. The a tag starts the link, href says where the link goes, the address is https://www.nasa.gov, the link text Visit NASA is the words the visitor clicks, and the closing tag ends the link", parts))

    # 2. What the visitor sees and where they go
    code2 = [("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S), (">", C_TAG), ("Visit NASA", C_TEXT), ("</a>", C_TAG)]
    parts = [text(320, 36, "What you see and where you go", size=24, bold=True),
             *win(20, 56, 270, 168, ["My page"], 0, [link_text(40, 130, "Visit NASA", size=26), text(40, 168, "The visitor sees", size=19, anchor="start", fill=LINE), text(40, 192, "only the link text.", size=19, anchor="start", fill=LINE)]),
             *win(350, 56, 270, 168, ["NASA"], 0, [f'<circle cx="400" cy="140" r="28" fill="#1e3a8a"/>', f'<circle cx="412" cy="134" r="8" fill="#fbbf24"/>', text(450, 150, "NASA", size=30, anchor="start", bold=True, fill="#1e3a8a"), text(370, 196, "nasa.gov", size=19, anchor="start", fill=LINE)]),
             arrow("M296 140H344", width=5), text(320, 124, "click", size=21, bold=True, fill=PURPLE[1]),
             box(20, 242, 270, 78, BLUE, rx=10), text(155, 274, "The link text", size=22, bold=True), text(155, 304, "is what you see.", size=21),
             box(350, 242, 270, 78, RED, rx=10), text(485, 274, "The href", size=22, bold=True), text(485, 304, "is where you go.", size=21),
             f'<rect x="40" y="346" width="560" height="64" rx="10" fill="{CODE_BG}"/>', mono(X0, 386, code2, SZ),
             text(320, 450, "You choose the link text. It can be any words.", size=21, bold=True, fill=PURPLE[1])]
    write("html-link-two-views.svg", svg("A browser page shows only the link text Visit NASA in blue and underlined. When the visitor clicks, the browser goes to the address in href and shows the NASA website. The link text is what you see, and the href is where you go", parts))

    # 3. Close the link
    parts = [text(320, 36, "Always close the link", size=26, bold=True)]
    for y, colr, ok, code_line, shown, note in [
            (54, GREEN, True, [("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S), (">", C_TAG), ("NASA", C_TEXT), ("</a>", C_TAG), (" is fun.", C_TEXT)], "NASA", "✓ Only the word NASA is a link"),
            (240, RED, False, [("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S), (">", C_TAG), ("NASA is fun.", C_TEXT)], "NASA is fun. …and everything after it", "✗ Everything after it is a link too")]:
        parts += [box(24, y, 592, 172, colr, rx=12), f'<rect x="40" y="{y + 12}" width="560" height="50" rx="8" fill="{CODE_BG}"/>', mono(52, y + 44, code_line, 18),
                  box(40, y + 72, 560, 46, WHITE, rx=8)]
        if ok:
            parts += [link_text(56, y + 104, "NASA", size=24), text(56 + 70, y + 104, "is fun.", size=24, anchor="start")]
        else:
            parts += [link_text(56, y + 104, shown, size=24)]
        parts += [text(320, y + 150, note, size=22, bold=True, fill=colr[1])]
    parts += [text(320, 450, "Put </a> straight after the link text.", size=21, bold=True, fill=PURPLE[1])]
    write("html-link-close.svg", svg("A link that is closed and a link that is not. With the closing a tag after NASA, only the word NASA is a link and is fun is plain text. Without the closing a tag, NASA is fun and everything after it becomes part of the link", parts))

    # 4. Copy the web address
    parts = [text(320, 36, "Use the full web address", size=26, bold=True)]
    wp, top = browser(30, 56, 580, 150, tab="NASA", url="https://www.nasa.gov")
    parts += wp + [f'<rect x="42" y="106" width="556" height="28" rx="14" fill="none" stroke="{AMBER[1]}" stroke-width="4"/>',
                   text(320, 176, "The address bar shows the page's web address.", size=20, fill=LINE),
                   arrow("M320 214V262", color=AMBER[1], width=5), text(344, 246, "copy it, then paste it", size=21, anchor="start", bold=True, fill=AMBER[1]),
                   f'<rect x="40" y="270" width="560" height="64" rx="10" fill="{CODE_BG}"/>',
                   mono(76, 310, [("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S), (">", C_TAG), ("NASA", C_TEXT), ("</a>", C_TAG)], 18),
                   box(24, 358, 592, 108, BLUE, rx=12), text(320, 394, "The address must start with https://", size=23, bold=True),
                   text(320, 426, "Copy all of it, from the first letter to the last.", size=21), text(320, 452, "One missing letter and the link will not work.", size=21)]
    write("html-copy-link-address.svg", svg("A browser with the address https://www.nasa.gov in its address bar. The address is copied and pasted into the href of a link. The address must start with https:// and be copied in full", parts))

    # 5. Two kinds of address
    parts = [text(320, 34, "Two places a link can go", size=26, bold=True),
             box(24, 52, 592, 184, BLUE, rx=12), f'<circle cx="74" cy="112" r="26" fill="#ffffff" stroke="{BLUE[1]}" stroke-width="3"/>',
             f'<ellipse cx="74" cy="112" rx="11" ry="26" fill="none" stroke="{BLUE[1]}" stroke-width="2.5"/>', f'<path d="M48 112H100M54 96H94M54 128H94" stroke="{BLUE[1]}" stroke-width="2.5" fill="none"/>',
             text(130, 98, "A page on another website", size=23, anchor="start", bold=True), f'<rect x="130" y="112" width="410" height="44" rx="8" fill="{CODE_BG}"/>',
             mono(144, 142, [("href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S)], 20), text(130, 190, "Use the full web address.", size=21, anchor="start"), text(130, 218, "It starts with https://", size=21, anchor="start", bold=True, fill=BLUE[1]),
             box(24, 252, 592, 184, GREEN, rx=12), f'<path d="M48 288h30l8 10h32a6 6 0 0 1 6 6v46a6 6 0 0 1-6 6H54a6 6 0 0 1-6-6z" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>',
             text(130, 290, "A page in your own folder", size=23, anchor="start", bold=True), f'<rect x="130" y="304" width="410" height="44" rx="8" fill="{CODE_BG}"/>',
             mono(144, 334, [("href", Y), ("=", C_TEXT), ('"about.html"', S)], 20), text(130, 382, "Use just the file name.", size=21, anchor="start"), text(130, 410, "The page sits next to this one.", size=21, anchor="start", bold=True, fill=GREEN[1]),
             text(320, 464, "Both kinds of address go inside href.", size=21, bold=True, fill=PURPLE[1])]
    write("html-link-addresses.svg", svg("Two places a link can go. A page on another website uses the full web address starting with https://, like href=\"https://www.nasa.gov\". A page in your own folder uses just its file name, like href=\"about.html\". Both go inside href", parts))

    # 6. Good and weak link text
    parts = [text(320, 36, "Write link text that says where it goes", size=24, bold=True)]
    for k, (words, ok, why) in enumerate([("click here", False, "Says nothing about the page"), ("here", False, "Too short to mean anything"), ("https://www.nasa.gov", False, "Long and hard to read aloud"), ("Visit the NASA website", True, "Clear and short")]):
        y = 62 + k * 94
        colr = GREEN if ok else RED
        parts += [box(24, y, 592, 80, colr, rx=10), f'<rect x="38" y="{y + 10}" width="410" height="34" rx="6" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>', link_text(52, y + 34, words, size=21),
                  text(560, y + 36, "✓" if ok else "✗", size=34, bold=True, fill=colr[1]), text(38, y + 67, why, size=19, anchor="start", fill=INK)]
    parts += [text(320, 458, "Screen readers and search engines read link text too.", size=19, fill=LINE)]
    write("html-link-text.svg", svg("Weak and good link text. Click here, here and a long web address say too little or are hard to read aloud, while Visit the NASA website is clear and short. Screen readers and search engines read link text too", parts))

    # 7. Why a link breaks
    parts = [text(320, 38, "Check the address when a link breaks", size=24, bold=True), box(30, 56, 580, 56, GREY, rx=10), text(320, 94, "The real address is https://www.nasa.gov", size=22, bold=True)]
    for k, (src, ok, why) in enumerate([('href="https://www.nasa.gov"', True, "It works"), ('href="www.nasa.gov"', False, "No https:// at the start"), ('href="https//www.nasa.gov"', False, "The colon is missing"), ('href="https://www.nasa.go"', False, "A letter is missing")]):
        y = 132 + k * 78
        colr = GREEN if ok else RED
        parts += [box(30, y, 580, 64, colr, rx=10), f'<rect x="44" y="{y + 11}" width="300" height="42" rx="8" fill="{CODE_BG}"/>', text(56, y + 41, src, size=17, anchor="start", mono=True, fill=C_TEXT),
                  text(358, y + 40, ("✓ " if ok else "✗ ") + why, size=19, anchor="start", bold=True, fill=colr[1])]
    parts += [text(320, 466, "A link that does not work is called a broken link.", size=21, bold=True, fill=PURPLE[1])]
    write("html-broken-links.svg", svg("The real address is https://www.nasa.gov. The link href=\"https://www.nasa.gov\" works. Three broken links: href=\"www.nasa.gov\" has no https:// at the start, href=\"https//www.nasa.gov\" has no colon, and href=\"https://www.nasa.go\" is missing a letter", parts))

    # 8. Same tab or new tab
    def heading_box(x, colr, a, b):
        return [box(x, 14, 296, 62, colr, rx=10), text(x + 148, 42, a, size=21, bold=True, mono=a.startswith("target")), text(x + 148, 66, b, size=19)]
    page_my = [text(32, 134, "My page", size=21, anchor="start", bold=True), link_text(32, 166, "Visit NASA", size=21)]
    page_nasa = [text(344, 160, "NASA", size=26, anchor="start", bold=True, fill="#1e3a8a")]
    parts = [*heading_box(14, BLUE, "No target", "opens in the same tab"), *heading_box(330, GREEN, 'target="_blank"', "opens in a new tab"),
             *win(14, 90, 296, 120, ["My page"], 0, [text(32, 160, "My page", size=21, anchor="start", bold=True), link_text(32, 190, "Visit NASA", size=21)]),
             *win(330, 90, 296, 120, ["My page"], 0, [text(348, 160, "My page", size=21, anchor="start", bold=True), link_text(348, 190, "Visit NASA", size=21)]),
             arrow("M162 214V254", width=5), text(210, 242, "click", size=20, bold=True, fill=PURPLE[1], anchor="start"), arrow("M478 214V254", width=5), text(526, 242, "click", size=20, bold=True, fill=PURPLE[1], anchor="start"),
             *win(14, 260, 296, 120, ["NASA"], 0, [text(32, 336, "NASA", size=26, anchor="start", bold=True, fill="#1e3a8a"), text(32, 364, "nasa.gov", size=18, anchor="start", fill=LINE)]),
             *win(330, 260, 296, 120, ["My page", "NASA"], 1, [text(348, 336, "NASA", size=26, anchor="start", bold=True, fill="#1e3a8a"), text(348, 364, "nasa.gov", size=18, anchor="start", fill=LINE)]),
             box(14, 394, 296, 72, RED, rx=10), text(162, 426, "Your page is replaced.", size=21, bold=True), text(162, 452, "The visitor must go Back.", size=19),
             box(330, 394, 296, 72, GREEN, rx=10), text(478, 426, "Your page stays open", size=21, bold=True), text(478, 452, "in its own tab.", size=19)]
    write("html-new-tab.svg", svg("Two links to NASA. A link with no target opens NASA in the same tab, so the visitor's page is replaced and they must go Back. A link with target=\"_blank\" opens NASA in a new tab, so the visitor's page stays open in its own tab", parts))

    # 9. When to use a new tab
    parts = [text(320, 36, "When to open a new tab", size=26, bold=True),
             box(24, 56, 292, 226, GREEN, rx=12), text(170, 90, "Good idea ✓", size=24, bold=True, fill=GREEN[1]),
             text(170, 130, "A link to another", size=21), text(170, 156, "website", size=21), text(170, 200, "Visitors keep", size=21), text(170, 226, "your page open.", size=21),
             box(324, 56, 292, 226, RED, rx=12), text(470, 90, "Not needed ✗", size=24, bold=True, fill=RED[1]),
             text(470, 130, "A link to another", size=21), text(470, 156, "page of your own", size=21), text(470, 200, "Too many tabs", size=21), text(470, 226, "can annoy visitors.", size=21),
             box(24, 298, 592, 170, PURPLE, rx=12), text(320, 330, "Tell the visitor in the link text", size=22, bold=True, fill=PURPLE[1]),
             *code_panel(60, 344, 520, 46, [[("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S), (" target", Y), ("=", C_TEXT), ('"_blank"', S), (">", C_TAG)]], size=17, pad=10),
             link_text(320, 424, "Visit NASA (opens in a new tab)", size=22, anchor="middle"), text(320, 454, "Screen reader users hear it too.", size=19, fill=INK)]
    write("html-new-tab-when.svg", svg("When to open a link in a new tab. It is a good idea for a link to another website, so visitors keep your page open. It is not needed for a link to another page of your own, because too many tabs can annoy visitors. Tell the visitor in the link text, for example Visit NASA (opens in a new tab)", parts))

    # 10. An id gives a place a name
    parts = [text(320, 36, "An id gives a place a name", size=26, bold=True), box(24, 56, 360, 270, WHITE, rx=10)]
    for k, (head, tag) in enumerate([("My space page", None), ("Fun facts", 'id="facts"'), ("Planets", 'id="planets"')]):
        y = 96 + k * 88
        parts += [text(44, y, head, size=24, anchor="start", bold=True), f'<rect x="44" y="{y + 12}" width="260" height="8" rx="4" fill="#cbd5e1"/>', f'<rect x="44" y="{y + 28}" width="200" height="8" rx="4" fill="#cbd5e1"/>']
        if tag:
            parts += [arrow(f"M{44 + len(head) * 13 + 20} {y - 8}H402", head=False, color=AMBER[1], width=3), box(402, y - 30, 214, 40, AMBER, rx=8), text(509, y - 2, tag, size=20, bold=True, mono=True, fill=AMBER[1])]
    parts += [f'<rect x="40" y="346" width="560" height="56" rx="10" fill="{CODE_BG}"/>', mono(76, 382, [("<h2", C_TAG), (" id", Y), ("=", C_TEXT), ('"facts"', S), (">", C_TAG), ("Fun facts", C_TEXT), ("</h2>", C_TAG)], 18),
              box(24, 412, 592, 62, GREEN, rx=10), text(320, 440, "An id belongs to one place only.", size=21, bold=True), text(320, 463, "No two places can share an id.", size=19)]
    write("html-id-name.svg", svg("A page with three headings. The heading Fun facts has the id facts and the heading Planets has the id planets, so each place on the page has its own name. The code <h2 id=\"facts\">Fun facts</h2> gives the heading its id. An id belongs to one place only", parts))

    # 11. A link that jumps to an id
    parts = [text(320, 36, "A link that jumps to an id", size=26, bold=True), box(24, 56, 330, 408, WHITE, rx=10),
             link_text(44, 100, "Jump to the fun facts", size=21)]
    for k in range(7):
        parts += [f'<rect x="44" y="{124 + k * 28}" width="{250 if k % 2 else 280}" height="8" rx="4" fill="#cbd5e1"/>']
    parts += [text(44, 372, "Fun facts", size=24, anchor="start", bold=True), f'<rect x="44" y="388" width="260" height="8" rx="4" fill="#cbd5e1"/>', f'<rect x="44" y="410" width="200" height="8" rx="4" fill="#cbd5e1"/>',
              *code_panel(372, 70, 248, 52, [[("href", Y), ("=", C_TEXT), ('"#facts"', S)]], size=22, pad=12),
              *code_panel(372, 340, 248, 52, [[("id", Y), ("=", C_TEXT), ('"facts"', S)]], size=22, pad=12),
              arrow("M360 96H372", head=False, color=BLUE[1], width=3), arrow("M360 366H372", head=False, color=GREEN[1], width=3),
              arrow("M496 128V334", color=PURPLE[1], width=5), text(506, 236, "jump", size=22, anchor="start", bold=True, fill=PURPLE[1]),
              box(372, 410, 248, 54, BLUE, rx=10), text(496, 434, "# means: look on", size=19), text(496, 456, "this page", size=19)]
    write("html-jump-link.svg", svg("A link with href=\"#facts\" at the top of a long page jumps down to the heading Fun facts, which has id=\"facts\". The # means look on this page. The name after the # is the id of the place to jump to", parts))

    # 12. The names must match
    parts = [text(320, 38, "The name after # must match the id", size=24, bold=True), box(30, 56, 580, 70, GREY, rx=10), text(60, 83, "The heading on the page:", size=19, anchor="start", fill=LINE), text(60, 113, '<h2 id="facts">', size=26, anchor="start", mono=True, bold=True)]
    for k, (src, ok, why) in enumerate([('href="#facts"', True, "Exactly the same"), ('href="#Facts"', False, "Capital F: not the same"), ('href="#fact"', False, "A letter is missing"), ('href="facts"', False, "No #: it looks for a file")]):
        y = 150 + k * 78
        colr = GREEN if ok else RED
        parts += [box(30, y, 580, 64, colr, rx=10), f'<rect x="44" y="{y + 11}" width="250" height="42" rx="8" fill="{CODE_BG}"/>', text(56, y + 41, src, size=21, anchor="start", mono=True, fill=C_TEXT),
                  text(310, y + 40, ("✓ " if ok else "✗ ") + why, size=20, anchor="start", bold=True, fill=colr[1])]
    parts += [text(320, 470, "Tip: use small letters and no spaces in ids.", size=20, bold=True, fill=PURPLE[1])]
    write("html-id-match.svg", svg("The heading is <h2 id=\"facts\">. href=\"#facts\" matches exactly, but href=\"#Facts\" with a capital F, href=\"#fact\" with a letter missing and href=\"facts\" with no hash all fail. Tip: use small letters and no spaces in ids", parts))

    # 13. A picture inside a link
    parts = [text(320, 36, "A picture inside a link", size=26, bold=True),
             box(24, 56, 372, 304, BLUE, rx=12), text(210, 92, '<a href="https://www.nasa.gov">', size=17, mono=True, bold=True, fill=BLUE[1]),
             box(54, 108, 312, 188, GREEN, rx=10), text(210, 138, '<img ...>', size=19, mono=True, bold=True, fill=GREEN[1]), *mini_rocket(180, 156, 1.1),
             text(210, 342, "</a>", size=17, mono=True, bold=True, fill=BLUE[1]),
             arrow("M404 208H430", width=5), *win(432, 120, 192, 176, ["NASA"], 0, [f'<circle cx="480" cy="212" r="22" fill="#1e3a8a"/>', text(512, 222, "NASA", size=22, anchor="start", bold=True, fill="#1e3a8a")]),
             text(528, 112, "click the picture", size=19, bold=True, fill=PURPLE[1]),
             f'<rect x="40" y="374" width="560" height="96" rx="10" fill="{CODE_BG}"/>',
             mono(54, 402, [("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"https://www.nasa.gov"', S), (">", C_TAG)], 17),
             mono(54, 430, [("  <img", C_TAG), (" src", Y), ("=", C_TEXT), ('"rocket.png"', S), (" alt", Y), ("=", C_TEXT), ('"Visit NASA"', S), (">", C_TAG)], 17),
             mono(54, 458, [("</a>", C_TAG)], 17)]
    write("html-picture-link.svg", svg("A picture link. The img tag with the rocket picture sits inside an a tag with href=\"https://www.nasa.gov\", between the opening a tag and the closing a tag. When the visitor clicks the picture, the browser goes to the NASA website", parts))

    # 14. Alt text on a picture link
    parts = [text(320, 36, "Alt text on a picture link", size=26, bold=True)]
    for y, colr, ok, alt, said, note in [(48, RED, False, "A red rocket", "link, A red rocket", "✗ It describes the picture, not where the link goes"),
                                         (252, GREEN, True, "Visit the NASA website", "link, Visit the NASA website", "✓ It says where the link goes")]:
        parts += [box(24, y, 592, 192, colr, rx=12), f'<rect x="40" y="{y + 14}" width="560" height="44" rx="8" fill="{CODE_BG}"/>',
                  mono(54, y + 43, [("<img", C_TAG), (" src", Y), ("=", C_TEXT), ('"rocket.png"', S), (" alt", Y), ("=", C_TEXT), (f'"{alt}"', S), (">", C_TAG)], 17),
                  text(54, y + 92, "A screen reader says:", size=19, anchor="start", fill=LINE), f'<rect x="54" y="{y + 102}" width="500" height="40" rx="20" fill="#ffffff" stroke="{colr[1]}" stroke-width="3"/>',
                  text(304, y + 130, "\u201c" + said + "\u201d", size=22, bold=True, italic=True, fill=colr[1]), text(320, y + 172, note, size=20, bold=True, fill=colr[1])]
    parts += [text(320, 474, "For a picture link, alt tells the visitor where it goes.", size=19, bold=True, fill=PURPLE[1])]
    write("html-link-alt.svg", svg("Alt text on a picture link. With alt=\"A red rocket\" a screen reader says link, A red rocket, which describes the picture but not where the link goes. With alt=\"Visit the NASA website\" a screen reader says link, Visit the NASA website, which says where the link goes", parts))


def notes_6():
    """The five diagrams that are new in the Section 6 notes. The lesson diagrams are reused in the notes with their lesson alt text."""
    Y, S = "#fcd34d", "#fca5a5"          # attribute and value colours in the editor
    OLD, NEW = "#94a3b8", "#fcd34d"      # code already written, and the piece just added
    LINK = "#1d4ed8"                      # how a browser draws a link

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{char_xs(x, pieces, size)}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def link_text(x, y, s, size=22, anchor="start", fill=LINK):
        return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" text-decoration="underline" xml:space="preserve">{escape(s)}</text>'

    def num(x, y, n):
        return [f'<circle cx="{x}" cy="{y}" r="18" fill="{BLUE[1]}"/>', text(x, y + 8, str(n), size=22, bold=True, fill="#ffffff")]

    # 1. Build a link one piece at a time
    URL = ' href="https://www.nasa.gov"'
    steps = [([("<a", NEW)], "1. Start with the a tag", BLUE),
             ([("<a", OLD), (URL, NEW)], "2. Add href: where the link goes", AMBER),
             ([("<a", OLD), (URL, OLD), (">Visit NASA", NEW)], "3. Add > and the link text", AMBER),
             ([("<a", OLD), (URL, OLD), (">Visit NASA", OLD), ("</a>", NEW)], "4. Close the link with </a>", GREEN)]
    parts = [text(320, 36, "Build a link, one piece at a time", size=24, bold=True)]
    for k, (pieces, label, colr) in enumerate(steps):
        y = 58 + k * 96
        parts += [f'<rect x="20" y="{y}" width="600" height="44" rx="8" fill="{CODE_BG}"/>', mono(34, y + 31, pieces, 19), text(320, y + 74, label, size=21, bold=True, fill=colr[1])]
    parts += [text(320, 458, "The link text goes between the two tags.", size=21, bold=True, fill=PURPLE[1])]
    write("html-link-build.svg", svg("A link built in four steps: first the a tag, then href with the web address to say where the link goes, then the greater than sign and the link text Visit NASA, and finally the closing a tag. The link text goes between the two tags", parts))

    # 2. Which address do I write?
    parts = [text(320, 34, "Which address do I write?", size=24, bold=True),
             box(110, 50, 420, 76, BLUE, rx=12), text(320, 83, "Where is the page you", size=21, bold=True), text(320, 111, "want to link to?", size=21, bold=True),
             arrow("M240 126L170 176"), arrow("M400 126L470 176"),
             text(160, 156, "Another website", size=20, bold=True, anchor="end", fill=GREEN[1]), text(480, 156, "My own folder", size=20, bold=True, anchor="start", fill=AMBER[1]),
             box(20, 182, 292, 150, GREEN, rx=12), text(166, 214, "Full web address", size=24, bold=True, fill=GREEN[1]),
             f'<rect x="34" y="228" width="264" height="52" rx="8" fill="{CODE_BG}"/>', mono(44, 250, [("href", Y), ("=", C_TEXT), ('"https://', S)], 17), mono(44, 271, [('www.nasa.gov"', S)], 17),
             text(166, 312, "It starts with https://", size=19),
             box(328, 182, 292, 150, AMBER, rx=12), text(474, 214, "Just the file name", size=24, bold=True, fill=AMBER[1]),
             f'<rect x="342" y="228" width="264" height="52" rx="8" fill="{CODE_BG}"/>', mono(354, 261, [("href", Y), ("=", C_TEXT), ('"about.html"', S)], 18),
             text(474, 300, "The page is in the", size=19), text(474, 326, "same folder as mine.", size=19),
             box(20, 350, 600, 112, GREY, rx=12), text(320, 384, "Before you save, check the address:", size=21, bold=True),
             text(320, 414, "It starts with https:// for another website.", size=20), text(320, 442, "It is copied in full and spelt right.", size=20)]
    write("html-address-choice.svg", svg("A guide to choosing the address in href. If the page is on another website, write the full web address, starting with https://, like href=https://www.nasa.gov. If the page is in your own folder, write just its file name, like href=about.html. Before you save, check the address starts with https:// for another website, and that it is copied in full and spelt right", parts))

    # 3. Add target to open a new tab
    tag = [("<a", OLD), (' href="https://www.nasa.gov"', OLD), (" ", OLD), ('target="_blank"', NEW), (">", OLD)]
    parts = [text(320, 34, "Open a link in a new tab", size=24, bold=True),
             f'<rect x="20" y="52" width="600" height="56" rx="8" fill="{CODE_BG}"/>', mono(34, 88, tag, 18),
             arrow("M451 140V116", color=AMBER[1], width=4), text(451, 164, "add target inside the opening tag", size=20, bold=True, fill=AMBER[1]),
             box(20, 180, 292, 170, GREEN, rx=12), text(166, 214, "Right", size=24, bold=True, fill=GREEN[1]),
             f'<rect x="34" y="228" width="264" height="48" rx="8" fill="{CODE_BG}"/>', mono(48, 260, [("target", Y), ("=", C_TEXT), ('"_blank"', S)], 20),
             text(166, 306, "The underscore is part", size=19), text(166, 330, "of the word. New tab.", size=19),
             box(328, 180, 292, 170, RED, rx=12), text(474, 214, "Wrong", size=24, bold=True, fill=RED[1]),
             f'<rect x="342" y="228" width="264" height="48" rx="8" fill="{CODE_BG}"/>', mono(356, 260, [("target", Y), ("=", C_TEXT), ('"blank"', S)], 20),
             text(474, 306, "No underscore. It is not", size=19), text(474, 330, "the special word.", size=19),
             box(20, 368, 600, 94, PURPLE, rx=12), text(320, 400, "Tell visitors that it opens a new tab:", size=21, bold=True),
             link_text(320, 440, "Visit NASA (opens in a new tab)", size=24, anchor="middle")]
    write("html-target-build.svg", svg("How to open a link in a new tab. Add target=_blank inside the opening a tag, after the href. The underscore is part of the word. Writing target=blank with no underscore is wrong, because it is not the special word. Tell visitors in the link text that it opens a new tab, for example Visit NASA (opens in a new tab)", parts))

    # 4. Make a jump link in three steps
    parts = [text(320, 34, "Make a jump link in three steps", size=24, bold=True)]
    rows = [(48, 110, "Give the place a name", [[("<h2", C_TAG), (" id", Y), ("=", C_TEXT), ('"facts"', S), (">", C_TAG), ("Fun facts", C_TEXT), ("</h2>", C_TAG)]]),
            (166, 110, "Link to that name", [[("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"#facts"', S), (">", C_TAG), ("Jump to the fun facts", C_TEXT), ("</a>", C_TAG)]]),
            (284, 136, "Add a way back to the top", [[("<h1", C_TAG), (" id", Y), ("=", C_TEXT), ('"top"', S), (">", C_TAG), ("Space", C_TEXT), ("</h1>", C_TAG)],
                                                    [("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"#top"', S), (">", C_TAG), ("Back to the top", C_TEXT), ("</a>", C_TAG)]])]
    for y0, h, title, code_lines in rows:
        n = rows.index((y0, h, title, code_lines)) + 1
        parts += [box(20, y0, 600, h, GREY, rx=12), *num(48, y0 + 30, n), text(76, y0 + 38, title, size=22, bold=True, anchor="start")]
        ph = 16 + 26 * len(code_lines)
        parts.append(f'<rect x="34" y="{y0 + 56}" width="572" height="{ph}" rx="8" fill="{CODE_BG}"/>')
        for j, line in enumerate(code_lines):
            parts.append(mono(48, y0 + 56 + 28 + j * 26, line, 18))
    parts += [text(320, 450, "The name after the # must match the id exactly.", size=21, bold=True, fill=PURPLE[1]),
              text(320, 474, "Use small letters and no spaces.", size=20, fill=LINE)]
    write("html-jump-steps.svg", svg("Three steps to make a jump link. Step one: give the place a name with an id, like h2 id=facts. Step two: link to that name with href=#facts. Step three: add a way back, an id=top on the heading and a link with href=#top that says Back to the top. The name after the hash must match the id exactly", parts))

    # 5. Make a picture into a link
    def rocket(x, y, k):
        def P(d, fill):
            return f'<path d="{d}" transform="translate({x} {y}) scale({k})" fill="{fill}" stroke="#7f1d1d" stroke-width="{2 / k:.2f}" stroke-linejoin="round"/>'
        return [P("M30 0C46 18 50 40 46 70H14C10 40 14 18 30 0Z", "#ef4444"), f'<circle cx="{x + 30 * k:.1f}" cy="{y + 34 * k:.1f}" r="{7 * k:.1f}" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="{2 * k:.1f}"/>',
                P("M14 52L2 76H14Z", "#b91c1c"), P("M46 52L58 76H46Z", "#b91c1c"), P("M20 70H40L30 92Z", "#fbbf24")]
    IMG = '<img src="rocket.png" alt="Visit the NASA website">'
    parts = [text(320, 34, "Make a picture into a link", size=24, bold=True),
             *num(40, 72, 1), text(68, 80, "Start with a picture", size=22, bold=True, anchor="start"),
             f'<rect x="20" y="92" width="600" height="46" rx="8" fill="{CODE_BG}"/>', mono(34, 122, [(IMG, NEW)], 17),
             *num(40, 170, 2), text(68, 178, "Wrap it in an a tag", size=22, bold=True, anchor="start"),
             f'<rect x="20" y="190" width="600" height="104" rx="8" fill="{CODE_BG}"/>',
             mono(34, 218, [('<a href="https://www.nasa.gov">', NEW)], 17), mono(34, 246, [(IMG, OLD)], 17), mono(34, 274, [("</a>", NEW)], 17),
             *num(40, 330, 3), text(68, 338, "Click the picture to follow the link", size=22, bold=True, anchor="start"),
             box(20, 354, 600, 78, GREY, rx=12),
             f'<rect x="40" y="362" width="62" height="62" rx="6" fill="#ffffff" stroke="{LINK}" stroke-width="4"/>', *rocket(58, 366, 0.5),
             arrow("M114 393H214", width=5), text(164, 382, "click", size=19, bold=True, fill=PURPLE[1]),
             box(224, 366, 250, 54, ("#ffffff", "#475569"), rx=10), text(349, 401, "nasa.gov opens", size=22, bold=True, fill="#1e3a8a"),
             text(320, 462, "The picture needs alt. The link needs href.", size=21, bold=True, fill=PURPLE[1])]
    write("html-picture-link-build.svg", svg("A picture link made in three steps. First an img tag with src=rocket.png and alt=Visit the NASA website. Then the img tag is wrapped in an a tag, between the opening a tag with href=https://www.nasa.gov and the closing a tag. Then the visitor clicks the picture and the NASA website opens. The picture needs alt and the link needs href", parts))


def section_7():
    """The eight diagrams for Section 7, Final Project: plan, sketch, placeholders, tidy code, quotes, testing, fixing bugs and building in stages."""
    Y, S = "#fcd34d", "#fca5a5"          # attribute and value colours in the editor
    LINK = "#1d4ed8"
    PENCIL = "#57534e"

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def tick(x, y, colr=GREEN[1], k=1.0):
        return f'<path d="M{x} {y}l{8 * k:.0f} {8 * k:.0f}l{14 * k:.0f} -{16 * k:.0f}" fill="none" stroke="{colr}" stroke-width="{5 * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'

    # 1. Four steps to a great page
    parts = [text(320, 40, "Four steps to a great page", size=26, bold=True)]
    cells = [(40, 70, "1. Plan", "Choose a topic and", "who it is for.", BLUE),
             (350, 70, "2. Sketch", "Draw the page on", "paper first.", PURPLE),
             (350, 270, "3. Build", "Write the HTML one", "part at a time.", AMBER),
             (40, 270, "4. Test", "Check every part", "works and looks right.", GREEN)]
    for x, y, head, l1, l2, colr in cells:
        parts += [box(x, y, 250, 130, colr, rx=14), text(x + 125, y + 42, head, size=26, bold=True, fill=colr[1]),
                  text(x + 125, y + 80, l1, size=20), text(x + 125, y + 106, l2, size=20)]
    parts += [arrow("M296 135H344", width=5), arrow("M475 206V264", width=5), arrow("M344 320H296", width=5),
              arrow("M165 406C165 456 475 456 475 412", color=RED[1], width=4),
              text(320, 466, "Found a bug? Fix it, then test again.", size=20, bold=True, fill=RED[1])]
    write("html-plan-steps.svg", svg("Four steps in a cycle: 1 Plan, choose a topic and who it is for. 2 Sketch, draw the page on paper first. 3 Build, write the HTML one part at a time. 4 Test, check every part works and looks right. A red arrow goes from Test back to Build: found a bug, fix it, then test again", parts))

    # 2. From sketch to tags
    parts = [text(320, 36, "Each part of the sketch becomes a tag", size=24, bold=True),
             f'<rect x="24" y="56" width="300" height="356" rx="6" fill="#fffbeb" stroke="#d6d3d1" stroke-width="2" transform="rotate(-1.5 174 234)"/>']
    rows = [(70, 44, "Chess Club", "<h1>", True), (124, 70, "picture of a board", "<img>", False), (204, 44, "when we meet", "<p>", False),
            (258, 40, "How to join", "<h2>", True), (308, 44, "ask Mr Lee", "<p>", False), (362, 40, "chess website", "<a>", False)]
    for y, h, label, tag, bold in rows:
        parts += [f'<rect x="44" y="{y}" width="262" height="{h}" rx="4" fill="none" stroke="{PENCIL}" stroke-width="2.5" stroke-dasharray="7 4"/>',
                  text(175, y + h / 2 + 7, label, size=20, bold=bold, fill=PENCIL, italic=not bold),
                  arrow(f"M312 {y + h / 2}H436", color=LINE, width=3),
                  f'<rect x="444" y="{y + h / 2 - 22}" width="112" height="44" rx="8" fill="{CODE_BG}"/>',
                  text(500, y + h / 2 + 8, tag, size=22, mono=True, fill=C_TAG)]
    parts += [box(24, 420, 592, 50, BLUE, rx=10), text(320, 453, "Plan the boxes, then write the tags.", size=22, bold=True)]
    write("html-page-sketch.svg", svg("On the left, a pencil sketch of a Chess Club page drawn as boxes: the heading Chess Club, a picture of a board, when we meet, the smaller heading How to join, ask Mr Lee, and a link to a chess website. Arrows match each box to its tag: h1, img, p, h2, p and a", parts))

    # 3. Placeholders first
    COM = C_COM
    before = [[("<body>", C_TAG)], [("  <!-- Heading goes here -->", COM)], [("  <!-- Picture goes here -->", COM)],
              [("  <!-- Words go here -->", COM)], [("</body>", C_TAG)]]
    after = [[("<body>", C_TAG)], [("  <h1>", C_TAG), ("Chess Club", C_TEXT), ("</h1>", C_TAG)], [("  <!-- Picture goes here -->", COM)],
             [("  <!-- Words go here -->", COM)], [("</body>", C_TAG)]]
    parts = [text(320, 36, "Placeholders first, then fill them in", size=24, bold=True),
             text(40, 74, "Start: a comment for each part", size=20, anchor="start", bold=True, fill=PURPLE[1]),
             *code_panel(40, 84, 400, 150, before, size=19),
             arrow("M240 240V270", width=5),
             text(270, 262, "replace one comment", size=20, anchor="start", bold=True, fill=AMBER[1]),
             *code_panel(40, 280, 400, 150, after, size=19),
             f'<rect x="44" y="{280 + 14 + 19 + 19 * 1.45 - 22:.0f}" width="392" height="30" rx="4" fill="none" stroke="{Y}" stroke-width="3"/>']
    pg, top = browser(456, 280, 168, 150, tab="Chess")
    parts += pg + [text(540, top + 40, "Chess Club", size=20, bold=True),
                   text(540, 466, "One part done", size=20, bold=True, fill=GREEN[1])]
    parts += [box(456, 84, 168, 150, GREY, rx=10), text(540, 122, "The browser", size=20, bold=True),
              text(540, 150, "does not show", size=20), text(540, 176, "comments, so", size=20), text(540, 202, "the page works.", size=20)]
    write("html-placeholders.svg", svg("Two code boxes. The first is a body with three placeholder comments: heading goes here, picture goes here, words go here. The browser does not show comments, so the page still works. In the second box the first comment has been replaced with the heading Chess Club, and the preview shows that heading: one part done", parts))

    # 4. Messy code and tidy code
    messy = ["<html><head><title>Robots", "</title></head><body><h1>", "Robots</h1><p>Join us!</p", "></body></html>"]
    tidy = ["<html>", "  <head>", "    <title>Robots</title>", "  </head>", "  <body>", "    <h1>Robots</h1>", "    <p>Join us!</p>", "  </body>", "</html>"]
    parts = [text(320, 36, "The same page, written two ways", size=24, bold=True),
             box(16, 56, 296, 330, RED, rx=12), text(164, 88, "✗ Messy", size=24, bold=True, fill=RED[1]),
             *code_panel(28, 100, 272, 136, [[(s, C_TAG)] for s in messy], size=17, pad=10),
             text(164, 280, "Hard to see what", size=20), text(164, 306, "is inside what.", size=20),
             text(164, 344, "A missing tag", size=20), text(164, 370, "is hard to find.", size=20),
             box(328, 56, 296, 330, GREEN, rx=12), text(476, 88, "✓ Tidy", size=24, bold=True, fill=GREEN[1]),
             *code_panel(340, 100, 272, 274, [[(s, C_TAG)] for s in tidy], size=17, pad=10),
             box(16, 404, 608, 66, BLUE, rx=10), text(320, 432, "Both make the same page in the browser.", size=21, bold=True),
             text(320, 458, "Tidy code is easier for people to read and fix.", size=20)]
    write("html-messy-tidy.svg", svg("The same page written two ways. Messy code is squashed onto a few long lines, so it is hard to see what is inside what or find a missing tag. Tidy code has one element per line, indented two spaces inside head and body. Both make the same page, but tidy code is easier for people to read and fix", parts))

    # 5. Quotes around values
    parts = [text(320, 36, "Put quotes around every value", size=26, bold=True)]
    for y, colr, ok, code_line, reads, shown, fill in [
            (56, GREEN, True, [("<p", C_TAG), (" style", Y), ("=", C_TEXT), ('"color: red"', S), (">", C_TAG), ("Hi!", C_TEXT), ("</p>", C_TAG)], "color: red", "Hi!", "#dc2626"),
            (250, RED, False, [("<p", C_TAG), (" style", Y), ("=", C_TEXT), ("color: red", S), (">", C_TAG), ("Hi!", C_TEXT), ("</p>", C_TAG)], "color:", "Hi!", INK)]:
        parts += [box(24, y, 592, 176, colr, rx=12), f'<rect x="40" y="{y + 14}" width="400" height="48" rx="8" fill="{CODE_BG}"/>', mono(54, y + 46, code_line, 20),
                  box(456, y + 14, 144, 48, WHITE, rx=8), text(528, y + 47, shown, size=26, bold=True, fill=fill),
                  text(40, y + 100, "The browser reads the style as:", size=20, anchor="start"),
                  f'<rect x="40" y="{y + 114}" width="{40 + 12.04 * len(reads):.0f}" height="38" rx="6" fill="{CODE_BG}"/>',
                  text(60, y + 141, reads, size=20, anchor="start", mono=True, fill=S),
                  text(600, y + 141, "✓ red" if ok else "✗ stops at the space", size=21, anchor="end", bold=True, fill=colr[1])]
    parts += [text(320, 460, "Without quotes, a value ends at the first space.", size=21, bold=True, fill=PURPLE[1])]
    write("html-quotes.svg", svg("Two versions of a paragraph. With quotes, style=\"color: red\", the browser reads the whole value color: red and the text is red. Without quotes, style=color: red, the browser stops at the first space, reads only color:, and the text stays black", parts))

    # 6. A testing checklist
    items = ["The page matches your sketch", "Every link goes to the right place", "Every picture shows and has alt text",
             "The text is easy to read", "Check your code finds no problems"]
    parts = [text(320, 36, "Test with a checklist", size=26, bold=True),
             f'<rect x="70" y="58" width="500" height="404" rx="14" fill="#fef3c7" stroke="#92400e" stroke-width="4"/>',
             f'<rect x="250" y="46" width="140" height="30" rx="8" fill="#94a3b8" stroke="#475569" stroke-width="3"/>']
    for k, item in enumerate(items):
        y = 104 + k * 70
        parts += [f'<rect x="96" y="{y}" width="448" height="56" rx="8" fill="#ffffff" stroke="#d6d3d1" stroke-width="2"/>',
                  f'<rect x="110" y="{y + 12}" width="32" height="32" rx="6" fill="#ffffff" stroke="{GREEN[1]}" stroke-width="3"/>',
                  tick(116, y + 28), text(158, y + 36, item, size=20, anchor="start")]
    write("html-test-checklist.svg", svg("A testing checklist on a clipboard with five ticked boxes: the page matches your sketch, every link goes to the right place, every picture shows and has alt text, the text is easy to read, and Check your code finds no problems", parts))

    # 7. Fix one bug at a time
    parts = [text(320, 36, "Fix one bug at a time", size=26, bold=True)]
    cells = [(205, 60, "1. Read", "the message in", "the yellow box", BLUE),
             (420, 196, "2. Find", "the line it", "names", PURPLE),
             (205, 332, "3. Fix", "one thing", "only", AMBER),
             (20, 196, "4. Run", "and test that", "part again", GREEN)]
    for x, y, head, l1, l2, colr in cells:
        parts += [box(x, y, 200, 112, colr, rx=14), text(x + 100, y + 36, head, size=24, bold=True, fill=colr[1]),
                  text(x + 100, y + 66, l1, size=20), text(x + 100, y + 92, l2, size=20)]
    parts += [arrow("M410 116C470 116 515 140 518 188", width=4), arrow("M518 316C515 360 470 388 412 388", width=4),
              arrow("M198 388C140 388 122 360 120 316", width=4), arrow("M120 188C122 140 150 116 198 116", width=4),
              text(320, 248, "Still a bug?", size=20, bold=True, fill=RED[1]), text(320, 274, "Go round again.", size=20, fill=RED[1]),
              text(320, 470, "Change one thing, so you know what fixed it.", size=20, bold=True, fill=PURPLE[1])]
    write("html-fix-loop.svg", svg("A loop of four steps: 1 Read the message in the yellow box. 2 Find the line it names. 3 Fix one thing only. 4 Run and test that part again. If there is still a bug, go round again. Change one thing at a time, so you know what fixed it", parts))

    # 8. Build a page in stages
    parts = [text(320, 36, "Build a page in stages", size=26, bold=True)]
    for k, (head, sub, bg, hc) in enumerate([("Stage 1", "words", "#ffffff", INK), ("Stage 2", "colours", "#e0f2fe", "#1e3a8a"),
                                             ("Stage 3", "pictures, links", "#e0f2fe", "#1e3a8a")]):
        x = 16 + k * 212
        parts += [box(x, 60, 186, 270, ("#f1f5f9", LINE), rx=10),
                  f'<rect x="{x + 8}" y="72" width="170" height="250" rx="4" fill="{bg}" stroke="#cbd5e1" stroke-width="1"/>',
                  text(x + 93, 106, "Robot Club", size=22, bold=True, fill=hc)]
        for j in range(3):
            parts.append(f'<rect x="{x + 22}" y="{124 + j * 16}" width="{142 - j * 24}" height="7" rx="3" fill="#64748b"/>')
        parts.append(text(x + 93, 196, "When we meet", size=18, bold=True, fill=hc))
        for j in range(2):
            parts.append(f'<rect x="{x + 22}" y="{210 + j * 16}" width="{140 - j * 30}" height="7" rx="3" fill="#64748b"/>')
        if k == 2:
            parts += [f'<rect x="{x + 22}" y="246" width="52" height="56" rx="10" fill="#93c5fd" stroke="#1e3a8a" stroke-width="3"/>',
                      f'<circle cx="{x + 38}" cy="268" r="6" fill="#1e293b"/>', f'<circle cx="{x + 58}" cy="268" r="6" fill="#1e293b"/>',
                      f'<path d="M{x + 36} 286q12 10 24 0" fill="none" stroke="#1e3a8a" stroke-width="3"/>',
                      f'<text x="{x + 86}" y="270" font-size="17" fill="{LINK}" text-decoration="underline">Join us</text>',
                      f'<text x="{x + 86}" y="296" font-size="17" fill="{LINK}" text-decoration="underline">Top</text>']
        parts += [text(x + 93, 362, head, size=22, bold=True), text(x + 93, 390, sub, size=20),
                  f'<circle cx="{x + 93}" cy="428" r="20" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="3"/>', tick(x + 82, 428, k=0.9)]
    parts += [arrow("M204 195H224", width=4), arrow("M416 195H436", width=4),
              text(320, 472, "Test after every stage before you go on.", size=20, bold=True, fill=GREEN[1])]
    write("html-build-stages.svg", svg("Three small pages side by side. Stage 1, words: black headings and paragraphs on white. Stage 2, colours: a pale blue background and dark blue headings. Stage 3, pictures and links: a robot picture and two blue links. A green tick under each stage shows it was tested before the next stage began", parts))


def notes_7():
    """The four diagrams that are new in the Section 7 notes. The lesson diagrams are reused in the notes with their lesson alt text."""
    Y, S = "#fcd34d", "#fca5a5"          # attribute and value colours in the editor
    BAD = "#f87171"                       # the part of the code that is wrong

    def mono(x, y, pieces, size):
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'

    def tick(x, y, colr=GREEN[1], k=1.0):
        return f'<path d="M{x} {y}l{8 * k:.0f} {8 * k:.0f}l{14 * k:.0f} -{16 * k:.0f}" fill="none" stroke="{colr}" stroke-width="{5 * k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'

    def num(x, y, n):
        return [f'<circle cx="{x}" cy="{y}" r="18" fill="{BLUE[1]}"/>', text(x, y + 8, str(n), size=22, bold=True, fill="#ffffff")]

    # 1. Plan with three questions
    parts = [text(320, 36, "Plan with three questions", size=24, bold=True)]
    rows = [("What is my page about?", "A school chess club."), ("Who will read it?", "New students."), ("What should they know or do?", "When we meet, and how to join.")]
    for k, (q, a) in enumerate(rows):
        y = 56 + k * 104
        parts += [box(20, y, 600, 90, GREY, rx=12), *num(52, y + 45, k + 1), text(86, y + 38, q, size=22, bold=True, anchor="start"),
                  text(86, y + 70, a, size=21, anchor="start", italic=True, fill=BLUE[1])]
        if k < 2:
            parts.append(arrow(f"M320 {y + 90}V{y + 104}", width=4))
    parts += [arrow("M320 354V372", width=4), box(20, 374, 600, 90, GREEN, rx=12), text(320, 410, "Now you have a plan.", size=24, bold=True, fill=GREEN[1]),
              text(320, 444, "Next, sketch the page on paper.", size=21)]
    write("html-plan-questions.svg", svg("Plan with three questions. Question 1: what is my page about? For example, a school chess club. Question 2: who will read it? For example, new students. Question 3: what should they know or do? For example, when we meet, and how to join. Then you have a plan, and the next step is to sketch the page on paper", parts))

    # 2. Four tidy habits
    cards = [(20, 52, "1. One element per line", [[("<h1>", C_TAG), ("Robot Club", C_TEXT), ("</h1>", C_TAG)], [("<p>", C_TAG), ("I like robots.", C_TEXT), ("</p>", C_TAG)]], "Each tag starts a new line."),
             (330, 52, "2. Indent inside", [[("<body>", C_TAG)], [("  <h1>", C_TAG), ("Robot Club", C_TEXT), ("</h1>", C_TAG)], [("</body>", C_TAG)]], "Move in two spaces."),
             (20, 250, "3. Small letters", [[("<h1>", C_TAG), ("Robot Club", C_TEXT), ("</h1>", C_TAG)], [("<H1>", C_COM), ("Robot Club", C_COM), ("</H1>", C_COM)]], "Both work. Use small letters."),
             (330, 250, "4. Quotes on values", [[("<img", C_TAG), (" alt", Y), ("=", C_TEXT), ('"A robot"', S), (">", C_TAG)], [("<img", C_COM), (" alt=A robot", C_COM), (">", C_COM)]], "Always use quote marks.")]
    parts = [text(320, 34, "Four tidy habits", size=24, bold=True)]
    for x, y, head, code, cap in cards:
        parts += [box(x, y, 290, 186, GREY, rx=12), text(x + 145, y + 34, head, size=22, bold=True)]
        ph = 18 + 28 * len(code)
        parts.append(f'<rect x="{x + 14}" y="{y + 48}" width="262" height="{ph}" rx="8" fill="{CODE_BG}"/>')
        for j, line in enumerate(code):
            parts.append(mono(x + 26, y + 48 + 29 + j * 28, line, 18))
        parts.append(text(x + 145, y + 172, cap, size=19))
    # a green tick beside each good line, a grey cross beside the line to avoid
    parts += [tick(268, 250 + 48 + 22, k=0.8), f'<path d="M270 {250 + 48 + 38}l16 16m0 -16l-16 16" stroke="{RED[1]}" stroke-width="4" stroke-linecap="round"/>',
              tick(578, 250 + 48 + 22, k=0.8), f'<path d="M580 {250 + 48 + 38}l16 16m0 -16l-16 16" stroke="{RED[1]}" stroke-width="4" stroke-linecap="round"/>']
    parts.append(text(320, 470, "Tidy code is easier to read and fix.", size=21, bold=True, fill=PURPLE[1]))
    write("html-tidy-habits.svg", svg("Four tidy habits. One: put each element on its own line. Two: indent the lines inside an element by two spaces. Three: write tags in small letters, like h1. A capital H1 also works, but small letters are the normal way. Four: always put quote marks around attribute values, like alt=\"A robot\"", parts))

    # 3. Four places a bug hides
    rows = [([("<p>Meet ", C_TEXT), ("<strong>", BAD), ("Mondays.", C_TEXT), ("</p>", C_TAG)], "Tag not closed", "Add the closing tag."),
            ([("<a", C_TAG), (" href", Y), ("=", C_TEXT), ('"', S), ("www.nasa.gov", BAD), ('"', S), (">", C_TAG)], "No https://", "Add it at the start."),
            ([("<p", C_TAG), (" style", Y), ("=", C_TEXT), ("color: red", BAD), (">", C_TAG)], "No quote marks", "Put quotes round it."),
            ([("<img", C_TAG), (" src", Y), ("=", C_TEXT), ('"', S), ("robt.png", BAD), ('"', S), (">", C_TAG)], "Spelt wrong", "Match the file name.")]
    parts = [text(320, 34, "Four places a bug hides", size=24, bold=True)]
    for k, (code, head, fix) in enumerate(rows):
        y = 50 + k * 100
        parts += [box(20, y, 600, 88, GREY, rx=12), *num(46, y + 44, k + 1),
                  f'<rect x="72" y="{y + 12}" width="330" height="64" rx="8" fill="{CODE_BG}"/>', mono(84, y + 52, code, 18),
                  text(418, y + 38, head, size=21, bold=True, anchor="start", fill=RED[1]), text(418, y + 66, fix, size=19, anchor="start")]
    parts.append(text(320, 462, "Check these four places first.", size=21, bold=True, fill=PURPLE[1]))
    write("html-bug-places.svg", svg("Four places a bug hides. One: a tag that is not closed, like a strong tag with no closing tag. Two: a web address with no https:// at the start. Three: an attribute value with no quote marks, like style=color: red. Four: a name that is spelt wrong, like the picture file robt.png. Check these four places first", parts))

    # 4. Why test after every stage
    parts = [text(320, 34, "Why test after every stage?", size=24, bold=True)]
    bands = [(52, GREEN, "Stage 1: the words", "Tested. No bugs."), (140, BLUE, "Stage 2: the colours", "Tested. No bugs."), (228, AMBER, "Stage 3: pictures and links", "New lines. Not tested yet.")]
    for k, (y, colr, head, sub) in enumerate(bands):
        parts += [box(20, y, 390, 76, colr, rx=12), text(40, y + 34, head, size=22, bold=True, anchor="start", fill=colr[1]), text(40, y + 62, sub, size=20, anchor="start")]
        if k < 2:
            parts.append(tick(372, y + 28, k=1.1))
    parts += [f'<circle cx="520" cy="266" r="46" fill="{RED[0]}" stroke="{RED[1]}" stroke-width="4"/>', text(520, 276, "Bug!", size=28, bold=True, fill=RED[1]),
              arrow("M466 266H416", color=RED[1], width=5),
              text(520, 150, "The bug is in", size=21, bold=True), text(520, 178, "the new lines.", size=21, bold=True),
              box(20, 328, 600, 140, PURPLE, rx=12), text(320, 362, "After every stage:", size=22, bold=True, fill=PURPLE[1]),
              text(320, 400, "1. Add a few lines, then run the page.", size=21), text(320, 429, "2. Test the new part.", size=21), text(320, 458, "3. Save your work, then go on.", size=21)]
    write("html-stage-test.svg", svg("Why test after every stage. Stage 1, the words, and stage 2, the colours, are tested and have no bugs. Stage 3, pictures and links, is new and not tested yet. A bug shows up, so the bug must be in the new stage 3 lines. After every stage: add a few lines and run the page, test the new part, then save your work and go on", parts))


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
    section_4()
    notes_4()
    section_5()
    notes_5()
    section_6()
    notes_6()
    section_7()
    notes_7()
