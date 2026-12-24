"""Draws the SVG diagrams for HTML and CSS Advanced into images/html-course-2/.

Run:  python3 scripts/make_html2_diagrams.py
Same look and helpers as HTML Basic (scripts/make_html_diagrams.py): white background, Arial text, thick lines, 640 wide,
text 20px or larger. Every diagram gets a <title>; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import (INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, WHITE, CODE_BG, MONO, C_TAG, C_TEXT,  # noqa: E402
                                svg, text, box, arrow, code_panel, browser)

OUT = Path(__file__).resolve().parent.parent / "images" / "html-course-2"
OUT.mkdir(parents=True, exist_ok=True)
Y = "#fcd34d"      # attribute colour in the editor
S = "#fca5a5"      # value colour


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def bullet_rows(x, y, items, size=22, gap=34, numbers=None, indent=0):
    """Rows of a list as a browser draws it: a dot (or a number) then the words."""
    out = []
    for k, item in enumerate(items):
        ty = y + k * gap
        if numbers:
            out.append(text(x + indent, ty, f"{numbers[k]}.", size=size, anchor="end"))
        else:
            out.append(f'<circle cx="{x + indent - 8}" cy="{ty - size * 0.32:.1f}" r="5" fill="{INK}"/>')
        out.append(text(x + indent + 8, ty, item, size=size, anchor="start"))
    return out


def section_1():
    # 1. A bulleted list: the code and the page
    code = [[("<ul>", C_TAG)],
            [("  <li>", C_TAG), ("Pizza", C_TEXT), ("</li>", C_TAG)],
            [("  <li>", C_TAG), ("Pasta", C_TEXT), ("</li>", C_TAG)],
            [("  <li>", C_TAG), ("Salad", C_TEXT), ("</li>", C_TAG)],
            [("</ul>", C_TAG)]]
    b, top = browser(352, 70, 268, 260, tab="Lunch")
    parts = [text(320, 40, "A bulleted list", size=26, bold=True),
             *code_panel(20, 110, 300, 190, code, size=22),
             *b, *bullet_rows(402, top + 60, ["Pizza", "Pasta", "Salad"], size=24, gap=44),
             arrow("M326 205H346", width=5),
             box(20, 360, 290, 100, BLUE, rx=10), text(165, 396, "<ul> starts the list", size=21, bold=True), text(165, 432, "</ul> ends it", size=21, bold=True),
             box(330, 360, 290, 100, GREEN, rx=10), text(475, 396, "<li> ... </li>", size=21, bold=True), text(475, 432, "is one item", size=21, bold=True)]
    write("html2-list-ul.svg", svg("The code ul with three li items Pizza, Pasta and Salad, and the page it makes: three items, each with a bullet in front. ul starts and ends the list, and each li is one item", parts))

    # 2. Bulleted or numbered: does the order matter?
    parts = [text(320, 40, "Bulleted or numbered?", size=26, bold=True),
             box(20, 64, 290, 330, BLUE, rx=12), text(165, 102, "<ul>", size=26, bold=True, mono=True, fill=BLUE[1]),
             text(165, 134, "unordered list", size=21, fill=BLUE[1]),
             box(40, 152, 250, 140, WHITE, rx=8), *bullet_rows(72, 194, ["Football", "Chess", "Art club"], size=22, gap=38),
             text(165, 334, "The order", size=21, bold=True), text(165, 362, "does not matter.", size=21, bold=True),
             box(330, 64, 290, 330, GREEN, rx=12), text(475, 102, "<ol>", size=26, bold=True, mono=True, fill=GREEN[1]),
             text(475, 134, "ordered list", size=21, fill=GREEN[1]),
             box(350, 152, 250, 140, WHITE, rx=8), *bullet_rows(392, 194, ["Crack eggs", "Whisk", "Cook"], size=22, gap=38, numbers=[1, 2, 3]),
             text(475, 334, "The order", size=21, bold=True), text(475, 362, "matters.", size=21, bold=True),
             text(320, 440, "Both lists use <li> for every item.", size=22, bold=True, fill=PURPLE[1])]
    write("html2-list-types.svg", svg("Two lists side by side. ul, an unordered list, shows Football, Chess and Art club with bullets: the order does not matter. ol, an ordered list, shows Crack eggs, Whisk and Cook numbered 1, 2 and 3: the order matters. Both lists use li for every item", parts))

    # 3. start and reversed
    parts = [text(320, 40, "Change the numbers", size=26, bold=True)]
    for x, colr, line, nums, items, note in [
            (20, GREEN, [("<ol ", C_TAG), ("start", Y), ("=", C_TEXT), ('"5"', S), (">", C_TAG)], [5, 6, 7], ["Lion", "Tiger", "Bear"], "Starts at 5"),
            (330, AMBER, [("<ol ", C_TAG), ("reversed", Y), (">", C_TAG)], [3, 2, 1], ["Bronze", "Silver", "Gold"], "Counts down")]:
        parts += [box(x, 64, 290, 340, colr, rx=12), *code_panel(x + 16, 82, 258, 56, [line], size=22),
                  box(x + 16, 160, 258, 170, WHITE, rx=8), *bullet_rows(x + 70, 206, items, size=24, gap=44, numbers=nums),
                  text(x + 145, 370, note, size=24, bold=True, fill=colr[1])]
    parts += [text(320, 446, "reversed needs no value. start needs a number.", size=21, bold=True, fill=PURPLE[1])]
    write("html2-list-start-reversed.svg", svg("Two numbered lists. ol start=\"5\" numbers Lion, Tiger and Bear as 5, 6 and 7: it starts at 5. ol reversed numbers Bronze, Silver and Gold as 3, 2 and 1: it counts down. reversed needs no value", parts))

    # 4. A list inside a list: the tree and the page
    def node(x, y, w, label, colr, mono=False):
        return [box(x, y, w, 40, colr, rx=9), text(x + w / 2, y + 28, label, size=20, bold=True, mono=mono)]
    parts = [text(320, 40, "A list inside a list", size=26, bold=True),
             *node(20, 66, 80, "<ul>", BLUE, True),
             arrow("M60 106V350H86", width=3, head=False), arrow("M60 150H86", width=3, head=False),
             *node(86, 130, 150, "<li> Fruit", GREEN),
             arrow("M120 170V202H146", width=3, head=False),
             *node(146, 182, 80, "<ul>", BLUE, True),
             arrow("M180 222V296H206", width=3, head=False), arrow("M180 252H206", width=3, head=False),
             *node(206, 232, 140, "<li> Apple", AMBER), *node(206, 276, 140, "<li> Pear", AMBER),
             *node(86, 330, 200, "<li> Vegetables", GREEN)]
    b, top = browser(360, 70, 260, 300, tab="Shopping")
    parts += [*b,
              *bullet_rows(400, top + 50, ["Fruit"], size=22),
              *bullet_rows(440, top + 88, ["Apple", "Pear"], size=22, gap=36),
              *bullet_rows(400, top + 166, ["Vegetables"], size=22)]
    parts += [box(20, 394, 600, 70, PURPLE, rx=10), text(320, 426, "The inner list sits inside the Fruit item,", size=21, bold=True),
              text(320, 452, "so the browser moves it to the right.", size=21, bold=True)]
    write("html2-list-nested.svg", svg("A tree of a nested list: a ul holds two li items, Fruit and Vegetables. Inside the Fruit item there is another ul with Apple and Pear. In the browser, Apple and Pear are indented under Fruit, then Vegetables follows. The inner list sits inside the Fruit item, so the browser moves it to the right", parts))

    # 5. Where the inner list goes: before </li>
    code = [[("<ul>", C_TAG)],
            [("  <li>", C_TAG), ("Fruit", C_TEXT)],
            [("    <ul>", "#86efac")],
            [("      <li>", "#86efac"), ("Apple", C_TEXT), ("</li>", "#86efac")],
            [("      <li>", "#86efac"), ("Pear", C_TEXT), ("</li>", "#86efac")],
            [("    </ul>", "#86efac")],
            [("  </li>", C_TAG)],
            [("  <li>", C_TAG), ("Vegetables", C_TEXT), ("</li>", C_TAG)],
            [("</ul>", C_TAG)]]
    lh = 22 * 1.45
    yl = lambda n: 64 + 14 + 22 + n * lh   # baseline of code line n (0-based)
    parts = [text(320, 40, "Put the inner list inside the item", size=25, bold=True),
             *code_panel(20, 64, 330, 300, code, size=22),
             f'<rect x="56" y="{yl(2) - 24:.0f}" width="252" height="{3 * lh + 32:.0f}" rx="6" fill="none" stroke="#86efac" stroke-width="3" stroke-dasharray="7 5"/>',
             box(372, 100, 248, 96, GREEN, rx=10), text(496, 136, "1. The inner list", size=21, bold=True), text(496, 166, "goes after Fruit", size=21, bold=True),
             arrow(f"M372 150H312", color=GREEN[1], width=3),
             box(372, 230, 248, 96, BLUE, rx=10), text(496, 266, "2. Then close", size=21, bold=True), text(496, 296, "the item: </li>", size=21, bold=True),
             arrow(f"M372 {yl(6) - 7:.0f}H134", color=BLUE[1], width=3),
             box(20, 390, 600, 74, AMBER, rx=10), text(320, 422, "Close the inner list before you close", size=21, bold=True),
             text(320, 450, "the item it sits in.", size=21, bold=True)]
    write("html2-list-nested-code.svg", svg("The code of a nested list. Inside the li for Fruit, after the word Fruit, a second ul holds Apple and Pear. Then the inner ul is closed, and after it the closing li ends the Fruit item. Close the inner list before you close the item it sits in", parts))

    # 6. A description list
    code = [[("<dl>", C_TAG)],
            [("  <dt>", "#fcd34d"), ("Browser", C_TEXT), ("</dt>", "#fcd34d")],
            [("  <dd>", "#86efac"), ("Shows web pages.", C_TEXT), ("</dd>", "#86efac")],
            [("  <dt>", "#fcd34d"), ("Tag", C_TEXT), ("</dt>", "#fcd34d")],
            [("  <dd>", "#86efac"), ("A word in < >.", C_TEXT), ("</dd>", "#86efac")],
            [("</dl>", C_TAG)]]
    parts = [text(320, 40, "A description list", size=26, bold=True),
             *code_panel(20, 64, 380, 224, code, size=21),
             box(418, 74, 202, 92, AMBER, rx=10), text(519, 108, "<dt>", size=22, bold=True, mono=True), text(519, 140, "the word", size=21, bold=True),
             box(418, 186, 202, 92, GREEN, rx=10), text(519, 220, "<dd>", size=22, bold=True, mono=True), text(519, 252, "its meaning", size=21, bold=True),
             box(20, 308, 600, 156, WHITE, rx=10),
             text(44, 344, "Browser", size=23, anchor="start", bold=False), text(84, 376, "Shows web pages.", size=22, anchor="start", fill=LINE),
             text(44, 412, "Tag", size=23, anchor="start"), text(84, 444, "A word in < >.", size=22, anchor="start", fill=LINE),
             text(470, 396, "The meaning is", size=20, fill=GREEN[1], bold=True),
             text(470, 424, "moved to the right.", size=20, fill=GREEN[1], bold=True)]
    write("html2-list-dl.svg", svg("A description list. dl holds pairs: dt is the word, such as Browser, and dd is its meaning, such as Shows web pages. The page shows each word with its meaning under it, moved to the right", parts))

    # 7. Which list? (section review)
    parts = [text(320, 40, "Which list should I use?", size=26, bold=True),
             box(20, 70, 380, 66, PURPLE, rx=12), text(210, 112, "Words and their meanings?", size=22, bold=True),
             arrow("M400 103H462", width=4), text(431, 88, "yes", size=20, bold=True, fill=GREEN[1]),
             box(466, 73, 154, 60, AMBER, rx=10), text(543, 112, "<dl>", size=24, bold=True, mono=True),
             arrow("M210 136V184", width=4), text(228, 168, "no", size=20, bold=True, fill=RED[1], anchor="start"),
             box(20, 188, 380, 66, PURPLE, rx=12), text(210, 230, "Does the order matter?", size=22, bold=True),
             arrow("M120 254V310", width=4), text(102, 290, "yes", size=20, bold=True, fill=GREEN[1], anchor="end"),
             arrow("M300 254V310", width=4), text(318, 290, "no", size=20, bold=True, fill=RED[1], anchor="start"),
             box(26, 314, 180, 60, GREEN, rx=10), text(120, 353, "<ol>", size=24, bold=True, mono=True),
             box(214, 314, 180, 60, BLUE, rx=10), text(300, 353, "<ul>", size=24, bold=True, mono=True),
             text(120, 402, "steps, rankings", size=20, fill=GREEN[1]), text(300, 402, "shopping, hobbies", size=20, fill=BLUE[1]),
             text(543, 162, "a glossary", size=20, fill=AMBER[1]),
             text(320, 450, "ol and ul both hold <li> items.", size=22, bold=True, fill=PURPLE[1])]
    write("html2-list-choose.svg", svg("A flowchart for choosing a list. Words and their meanings? Yes: use dl. No: does the order matter? Yes: use ol, for steps or rankings. No: use ul, for shopping or hobbies. ol and ul both hold li items", parts))

# ---------------------------------------------------------------- Section 2: CSS Style Rules
CP, CV = "#fcd34d", "#fca5a5"      # property and value colours in CSS code panels (same as attribute and value)
C_SEL = "#93c5fd"                  # selector colour


def css_line(sel, prop, val, indent="  "):
    return [(sel, C_SEL)] if sel else [(indent + prop, CP), (": ", C_TEXT), (val, CV), (";", C_TEXT)]


def section_2():
    # 1. Ten inline styles or one rule
    inline = [[("<h2 ", C_TAG), ("style", Y), ("=", C_TEXT), ('"color:blue"', S), (">", C_TAG)],
              [("<h2 ", C_TAG), ("style", Y), ("=", C_TEXT), ('"color:blue"', S), (">", C_TAG)],
              [("<h2 ", C_TAG), ("style", Y), ("=", C_TEXT), ('"color:blue"', S), (">", C_TAG)],
              [("... 7 more times", C_TEXT)]]
    rule = [[("h2", C_SEL), (" {", C_TEXT)],
            [("  color", CP), (": ", C_TEXT), ("blue", CV), (";", C_TEXT)],
            [("}", C_TEXT)]]
    parts = [text(320, 38, "Ten styles or one rule?", size=26, bold=True),
             box(20, 60, 290, 340, RED, rx=12), text(165, 96, "Style on every tag", size=22, bold=True, fill=RED[1]),
             *code_panel(34, 114, 262, 130, inline, size=17),
             text(165, 290, "10 headings", size=21, bold=True), text(165, 320, "= 10 styles to type", size=21, bold=True),
             text(165, 366, "Changing colour: 10 edits", size=19, fill=RED[1], bold=True),
             box(330, 60, 290, 340, GREEN, rx=12), text(475, 96, "One style rule", size=22, bold=True, fill=GREEN[1]),
             *code_panel(344, 114, 262, 130, rule, size=21),
             text(475, 290, "10 headings", size=21, bold=True), text(475, 320, "= still 1 rule", size=21, bold=True),
             text(475, 366, "Changing colour: 1 edit", size=19, fill=GREEN[1], bold=True),
             box(20, 418, 600, 48, PURPLE, rx=10), text(320, 450, "The rule goes in one <style> block in the head.", size=20, bold=True)]
    write("html2-css-one-rule.svg", svg("Two ways to make ten headings blue. Left: a style attribute on every h2 tag, so ten styles to type and ten edits to change the colour. Right: one style rule, h2 with color blue, that styles all ten headings, so one edit changes them all", parts))

    # 2. The parts of a rule
    line = [[("h1", C_SEL), (" { ", C_TEXT), ("color", CP), (": ", C_TEXT), ("blue", CV), ("; }", C_TEXT)]]
    parts = [text(320, 38, "The parts of a rule", size=26, bold=True),
             *code_panel(20, 56, 600, 62, line, size=30, pad=14)]
    rows = [("h1", BLUE, "selector", "says which tags to style"), ("{ }", PURPLE, "curly brackets", "hold the declarations"),
            ("color", AMBER, "property", "says what to change"), ("blue", GREEN, "value", "the new setting"),
            (";", RED, "semicolon", "ends the declaration")]
    for k, (code, colr, name, sub) in enumerate(rows):
        y = 132 + k * 54
        parts += [box(20, y, 120, 46, colr, rx=8), text(80, y + 32, code, size=24, mono=True, bold=True, fill=colr[1]),
                  text(158, y + 32, name, size=23, anchor="start", bold=True), text(620, y + 32, sub, size=20, anchor="end", fill=LINE)]
    parts += [box(20, 408, 600, 56, AMBER, rx=10), text(320, 434, "color: blue; is a declaration.", size=21, bold=True),
              text(320, 456, "A missing ; can break the lines after it.", size=19)]
    write("html2-css-rule-parts.svg", svg("The parts of a style rule, h1 { color: blue; }. The selector h1 says which tags to style. The curly brackets hold the declarations. The property color says what to change. The value blue is the new setting. The semicolon ends the declaration. A property and its value together are called a declaration", parts))

    # 3. A group selector
    rule = [[("h1, h2, h3", C_SEL), (" {", C_TEXT)], [("  color", CP), (": ", C_TEXT), ("navy", CV), (";", C_TEXT)], [("}", C_TEXT)]]
    parts = [text(320, 38, "One rule for three tags", size=26, bold=True),
             *code_panel(20, 60, 330, 120, rule, size=24),
             box(380, 60, 240, 56, BLUE, rx=10), text(500, 98, "commas = and", size=22, bold=True, fill=BLUE[1]),
             text(500, 140, "h1 and h2 and h3", size=20, fill=LINE)]
    for k, (tag, sz) in enumerate([("h1", 40), ("h2", 32), ("h3", 26)]):
        y = 232 + k * 62
        parts += [arrow(f"M{185} 184C185 {y - 20} 120 {y - 20} 96 {y - 14}", color=BLUE[1], width=3) if False else "",
                  box(60, y, 520, 50, WHITE, rx=8), text(88, y + 36, f"An {tag} heading", size=sz if sz < 40 else 36, anchor="start", bold=True, fill="#1e3a8a"),
                  text(560, y + 33, f"<{tag}>", size=22, anchor="end", mono=True, fill=LINE)]
    parts += [text(320, 440, "All three headings turn navy.", size=22, bold=True, fill=BLUE[1]),
              text(320, 468, "Separate selectors with a comma.", size=20, fill=LINE)]
    write("html2-css-group.svg", svg("A group selector. The rule h1, h2, h3 with color navy styles all three headings, an h1, an h2 and an h3, navy with one rule. A comma between selectors means and", parts))

    # 4. text-align
    parts = [text(320, 38, "text-align", size=26, bold=True)]
    for k, (val, anchor) in enumerate([("left", "start"), ("center", "middle"), ("right", "end")]):
        y = 64 + k * 118
        parts += [box(20, y, 180, 104, BLUE, rx=10), text(110, y + 44, "text-align:", size=19, mono=True), text(110, y + 76, val + ";", size=24, mono=True, bold=True, fill=BLUE[1]),
                  box(220, y, 400, 104, WHITE, rx=8),
                  text({"start": 240, "middle": 420, "end": 600}[anchor], y + 40, "The quick brown fox", size=22, anchor=anchor),
                  text({"start": 240, "middle": 420, "end": 600}[anchor], y + 74, "jumps over the dog.", size=22, anchor=anchor)]
    parts += [text(320, 440, "The text moves inside its box.", size=21, bold=True, fill=PURPLE[1]),
              text(320, 466, "The default is left.", size=19, fill=LINE)]
    write("html2-css-text-align.svg", svg("Three boxes showing text-align. text-align left puts the text against the left edge. text-align center puts it in the middle. text-align right puts it against the right edge. The text moves inside its box, and the default is left", parts))

    # 5. font-weight, font-style, line-height
    parts = [text(320, 38, "Style the letters", size=26, bold=True)]
    rows = [("font-weight: normal;", "Chess club", False, False), ("font-weight: bold;", "Chess club", True, False),
            ("font-style: italic;", "Chess club", False, True)]
    for k, (code, sample, b, i) in enumerate(rows):
        y = 60 + k * 70
        parts += [box(20, y, 330, 58, AMBER, rx=8), text(34, y + 38, code, size=20, anchor="start", mono=True),
                  box(366, y, 254, 58, WHITE, rx=8), text(386, y + 40, sample, size=26, anchor="start", bold=b, italic=i)]
    parts += [text(320, 296, "line-height: the space between lines", size=22, bold=True)]
    for k, (val, gap, x) in enumerate([("line-height: 1;", 20, 20), ("line-height: 1.8;", 32, 330)]):
        parts += [box(x, 312, 290, 150, GREEN if k else RED, rx=10), text(x + 145, 342, val, size=19, mono=True, bold=True, fill=(GREEN if k else RED)[1]),
                  text(x + 24, 342 + 34 + 0, "Read the next line.", size=20, anchor="start"),
                  text(x + 24, 342 + 34 + gap, "Lines far apart are", size=20, anchor="start"),
                  text(x + 24, 342 + 34 + gap * 2, "easier to read.", size=20, anchor="start")]
    write("html2-css-text-style.svg", svg("Style the letters. font-weight bold makes text thick and font-weight normal makes it thin. font-style italic leans the letters. line-height sets the space between lines: line-height 1 packs lines close together and line-height 1.8 spreads them out, which is easier to read", parts))

    # 6. Backgrounds: repeat, no-repeat, size
    def stars(x, y, w, h, size, repeat=True):
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#e0f2fe"/>']
        pts = [(x + 6, y + 6)] if not repeat else [(x + 6 + i * (size + 4), y + 6 + j * (size + 4)) for i in range(int(w // (size + 4))) for j in range(int(h // (size + 4)))]
        for px, py in pts:
            cx, cy, r = px + size / 2, py + size / 2, size / 2
            poly = " ".join(f"{cx + r * (1 if k % 2 == 0 else .45) * __import__('math').sin(k * 3.14159 / 5):.1f},{cy - r * (1 if k % 2 == 0 else .45) * __import__('math').cos(k * 3.14159 / 5):.1f}" for k in range(10))
            out.append(f'<polygon points="{poly}" fill="#fde047" stroke="#f97316" stroke-width="2"/>')
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#475569" stroke-width="3"/>')
        return out
    parts = [text(320, 38, "A picture behind the page", size=26, bold=True)]
    for k, (x, title, code, size, rep) in enumerate([(20, "repeat (default)", "background-repeat: repeat;", 34, True),
                                                      (230, "no-repeat", "background-repeat: no-repeat;", 34, False),
                                                      (440, "smaller picture", "background-size: 20px;", 20, True)]):
        parts += [text(x + 90, 76, title, size=20, bold=True),
                  *stars(x, 92, 180, 150, size, rep)]
    parts += [box(20, 268, 600, 76, BLUE, rx=10), text(320, 302, 'background-image: url("star.svg");', size=22, mono=True, bold=True),
              text(320, 330, "url() says where the picture file is", size=19),
              box(20, 360, 290, 100, GREEN, rx=10), text(165, 394, "background-repeat", size=20, bold=True), text(165, 426, "copy it or not", size=19),
              box(330, 360, 290, 100, AMBER, rx=10), text(475, 394, "background-size", size=20, bold=True), text(475, 426, "how big it is", size=19)]
    write("html2-css-background.svg", svg("A picture behind an element. background-image with url and the picture's name puts the picture behind the element. By default a small picture repeats to fill the space, background-repeat no-repeat shows it once, and background-size sets how big the picture is", parts))

    # 7. list-style-type
    parts = [text(320, 38, "list-style-type", size=26, bold=True)]
    cells = [("disc", ["•", "•", "•"]), ("circle", ["○", "○", "○"]), ("square", ["■", "■", "■"]),
             ("decimal", ["1.", "2.", "3."]), ("lower-alpha", ["a.", "b.", "c."]), ("none", ["", "", ""])]
    for k, (val, marks) in enumerate(cells):
        x, y = 20 + (k % 3) * 204, 62 + (k // 3) * 196
        parts += [box(x, y, 192, 180, BLUE if k < 3 else GREEN, rx=10), text(x + 96, y + 34, val, size=21, bold=True, mono=True, fill=(BLUE if k < 3 else GREEN)[1])]
        for r, m in enumerate(marks):
            parts += [text(x + 44, y + 80 + r * 40, m, size=22, anchor="end"), text(x + 56, y + 80 + r * 40, ["Red", "Green", "Blue"][r], size=22, anchor="start")]
    parts += [text(320, 466, "Set it on the ul or ol, not on each li.", size=21, bold=True, fill=PURPLE[1])]
    write("html2-css-list-style.svg", svg("Six samples of list-style-type. disc shows filled dots, circle shows hollow circles, square shows filled squares, decimal shows 1, 2, 3, lower-alpha shows a, b, c, and none shows no marker at all. Set it on the ul or ol, not on each li", parts))

    # 8. CSS comments
    code = [[("/* Colours for headings */", "#94a3b8")],
            [("h1", C_SEL), (" {", C_TEXT)],
            [("  color", CP), (": ", C_TEXT), ("navy", CV), (";", C_TEXT)],
            [("}", C_TEXT)],
            [("/* The next line is not used", "#94a3b8")],
            [("   p { color: red; }  */", "#94a3b8")]]
    parts = [text(320, 38, "CSS comments", size=26, bold=True),
             *code_panel(20, 60, 380, 218, code, size=21),
             box(420, 60, 200, 100, BLUE, rx=10), text(520, 96, "starts with", size=19), text(520, 134, "/*", size=34, bold=True, mono=True, fill=BLUE[1]),
             box(420, 178, 200, 100, BLUE, rx=10), text(520, 214, "ends with", size=19), text(520, 252, "*/", size=34, bold=True, mono=True, fill=BLUE[1]),
             box(20, 300, 600, 76, AMBER, rx=10), text(320, 332, "The browser ignores comments.", size=22, bold=True),
             text(320, 362, "They are notes for people.", size=21),
             box(20, 392, 600, 72, RED, rx=10), text(320, 424, "Not <!-- -->. That is for HTML.", size=22, bold=True, fill=RED[1]),
             text(320, 452, "Inside <style>, use /* */ only.", size=20)]
    write("html2-css-comment.svg", svg("CSS comments. A CSS comment starts with slash star and ends with star slash. The browser ignores everything between them, so a comment is a note for people, and it can also switch a rule off. Inside a style block use slash star comments, not the HTML angle bracket comments", parts))



# ---------------------------------------------------------------- Section 3: Classes, ids, div and span
GREY = ("#e2e8f0", "#475569")


def page_box(x, y, w, h, fill="#ffffff"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="#475569" stroke-width="2"/>'


def section_3():
    # 1. A class styles some tags, not all
    css = [[(".note", C_SEL), (" { ", C_TEXT), ("color", CP), (": ", C_TEXT), ("red", CV), ("; }", C_TEXT)]]
    parts = [text(320, 38, "A class styles some tags", size=26, bold=True),
             *code_panel(20, 56, 600, 56, css, size=26, pad=10),
             text(320, 142, "The same rule is used by every tag with class=\"note\".", size=19, fill=LINE)]
    rows = [('<p class="note">', "Pay the bill", True), ("<p>", "Water the plants", False), ('<p class="note">', "Call Sam", True)]
    for k, (tag, words, red) in enumerate(rows):
        y = 160 + k * 74
        parts += [*code_panel(20, y, 330, 58, [[(tag, C_TAG)]], size=22, pad=10), arrow(f"M356 {y + 29}H394", width=4),
                  page_box(402, y, 218, 58), text(420, y + 39, words, size=22, anchor="start", bold=red, fill="#dc2626" if red else INK)]
    parts += [box(20, 392, 290, 70, BLUE, rx=10), text(165, 424, "In CSS: .note", size=22, bold=True, fill=BLUE[1]), text(165, 450, "with a dot", size=20),
              box(330, 392, 290, 70, GREEN, rx=10), text(475, 424, "In HTML: class=\"note\"", size=21, bold=True, fill=GREEN[1]), text(475, 450, "no dot", size=20)]
    write("html2-class-some.svg", svg("A class styles some tags and not others. The rule .note with color red is used by every tag that has class note. Two paragraphs have class note, so Pay the bill and Call Sam are red, and the paragraph without a class, Water the plants, stays black. In CSS the selector has a dot: .note. In HTML the class has no dot: class equals note", parts))

    # 2. A style attribute vs a class
    inline = [[('<p ', C_TAG), ("style", Y), ("=", C_TEXT), ('"color:red"', S), (">", C_TAG)]] * 3
    cls = [[(".tip", C_SEL), (" {", C_TEXT)], [("  color", CP), (": ", C_TEXT), ("red", CV), (";", C_TEXT)], [("}", C_TEXT)]]
    tags = [[('<p ', C_TAG), ("class", Y), ("=", C_TEXT), ('"tip"', S), (">", C_TAG)]] * 3
    parts = [text(320, 38, "A style or a class?", size=26, bold=True),
             box(20, 60, 290, 340, RED, rx=12), text(165, 96, "style on each tag", size=22, bold=True, fill=RED[1]),
             *code_panel(34, 114, 262, 120, inline, size=18),
             text(165, 280, "3 tags = 3 styles", size=21, bold=True), text(165, 312, "to type and to change", size=20),
             text(165, 372, "Change the look: 3 edits", size=19, bold=True, fill=RED[1]),
             box(330, 60, 290, 340, GREEN, rx=12), text(475, 96, "one class", size=22, bold=True, fill=GREEN[1]),
             *code_panel(344, 114, 262, 100, cls, size=19),
             *code_panel(344, 224, 262, 100, tags, size=18),
             text(475, 352, "3 tags = 1 rule", size=21, bold=True),
             text(475, 380, "Change the look: 1 edit", size=19, bold=True, fill=GREEN[1]),
             box(20, 418, 600, 48, PURPLE, rx=10), text(320, 450, "Tags that share a look should share a class.", size=20, bold=True)]
    write("html2-class-vs-style.svg", svg("Two ways to give three paragraphs the same look. Left: a style attribute on every tag, so three styles to type and three edits to change the look. Right: one class rule, .tip with color red, and class tip on each of the three paragraphs, so one edit changes all of them. Tags that share a look should share a class", parts))

    # 3. Several classes on one tag
    css = [[(".note", C_SEL), (" { ", C_TEXT), ("color", CP), (": ", C_TEXT), ("red", CV), ("; }", C_TEXT)],
           [(".big", C_SEL), (" { ", C_TEXT), ("font-size", CP), (": ", C_TEXT), ("30px", CV), ("; }", C_TEXT)]]
    parts = [text(320, 38, "Two classes on one tag", size=26, bold=True),
             *code_panel(20, 56, 600, 92, css, size=24, pad=10)]
    rows = [('<p class="note">', "Hello", "#dc2626", 22), ('<p class="big">', "Hello", INK, 34), ('<p class="note big">', "Hello", "#dc2626", 34)]
    for k, (tag, words, colr, sz) in enumerate(rows):
        y = 168 + k * 76
        parts += [*code_panel(20, y, 380, 62, [[(tag, C_TAG)]], size=22, pad=12), arrow(f"M406 {y + 31}H440", width=4),
                  page_box(446, y, 174, 62), text(464, y + 44 if sz < 30 else y + 47, words, size=sz, anchor="start", bold=True, fill=colr)]
    parts += [box(20, 402, 600, 62, AMBER, rx=10), text(320, 430, "Put a space between class names.", size=22, bold=True),
              text(320, 454, "Not a comma: class=\"note big\"", size=20)]
    write("html2-class-several.svg", svg("A tag can have more than one class. The rules are .note with color red and .big with font-size 30 pixels. A paragraph with class note is red. A paragraph with class big is large. A paragraph with class note big is red and large. Separate the class names with a space, not a comma", parts))

    # 4. div groups tags into one box
    code = [[("<div ", C_TAG), ("class", Y), ("=", C_TEXT), ('"card"', S), (">", C_TAG)],
            [("  <h2>", C_TAG), ("Cats", C_TEXT), ("</h2>", C_TAG)],
            [("  <p>", C_TAG), ("They purr.", C_TEXT), ("</p>", C_TAG)],
            [("</div>", C_TAG)]]
    b, top = browser(330, 60, 290, 246, tab="Pets")
    parts = [text(320, 38, "A div is a box around tags", size=26, bold=True),
             *code_panel(20, 70, 290, 150, code, size=19, pad=12), arrow("M314 140H326", width=4),
             *b, f'<rect x="346" y="{top + 14}" width="258" height="130" rx="4" fill="#fef9c3" stroke="#ca8a04" stroke-width="3" stroke-dasharray="8 5"/>',
             text(362, top + 56, "Cats", size=28, anchor="start", bold=True), text(362, top + 94, "They purr.", size=21, anchor="start"),
             text(475, top + 132, "div class=\"card\"", size=17, fill="#92400e", bold=True),
             box(20, 322, 600, 56, BLUE, rx=10), text(320, 358, ".card { background-color: lightyellow; }", size=22, mono=True, bold=True, fill=BLUE[1]),
             box(20, 392, 290, 74, GREEN, rx=10), text(165, 424, "One class on the div", size=20, bold=True, fill=GREEN[1]), text(165, 450, "styles the whole group", size=20),
             box(330, 392, 290, 74, AMBER, rx=10), text(475, 424, "A div starts", size=20, bold=True), text(475, 450, "on a new line", size=20)]
    write("html2-div-box.svg", svg("A div is a box that groups tags. The code has a div with class card holding an h2 heading Cats and a paragraph They purr. The page shows one light yellow box around both, made by the rule .card with background-color lightyellow. One class on the div styles the whole group, and a div starts on a new line", parts))

    # 5. span stays in the line, div breaks it
    parts = [text(320, 38, "span or div inside a line?", size=26, bold=True),
             box(20, 60, 290, 284, GREEN, rx=12), text(165, 96, "<span>", size=26, bold=True, mono=True, fill=GREEN[1]), text(165, 124, "stays in the line", size=20, fill=GREEN[1]),
             page_box(36, 142, 258, 110), text(50, 186, "The sea is", size=22, anchor="start"),
             f'<rect x="164" y="164" width="120" height="30" rx="4" fill="#fde047"/>', text(170, 186, "very cold", size=22, anchor="start", bold=True),
             text(50, 226, "today.", size=22, anchor="start"),
             text(165, 286, "Only the marked words", size=20), text(165, 314, "change.", size=20),
             box(330, 60, 290, 284, RED, rx=12), text(475, 96, "<div>", size=26, bold=True, mono=True, fill=RED[1]), text(475, 124, "breaks the line", size=20, fill=RED[1]),
             page_box(346, 142, 258, 110), text(362, 170, "The sea is", size=22, anchor="start"),
             f'<rect x="352" y="178" width="130" height="30" rx="4" fill="#fde047"/>', text(358, 200, "very cold", size=22, anchor="start", bold=True),
             text(362, 236, "today.", size=22, anchor="start"),
             text(475, 286, "Three lines instead", size=20), text(475, 314, "of one.", size=20),
             box(20, 366, 600, 100, BLUE, rx=10), text(320, 402, "span: a few words inside a tag", size=22, bold=True, fill=BLUE[1]),
             text(320, 436, "div: a group of tags", size=22, bold=True, fill=BLUE[1])]
    write("html2-span-line.svg", svg("Span or div inside a line of text. A span around the words very cold stays in the line, so the sentence The sea is very cold today reads as one line and only the marked words change. A div around the same words breaks the line, so the sentence splits into three lines. Use span for a few words inside a tag and div for a group of tags", parts))

    # 6. class and id: many or one
    parts = [text(320, 38, "A class is shared. An id is one.", size=26, bold=True),
             box(20, 60, 290, 280, BLUE, rx=12), text(165, 96, "class", size=26, bold=True, fill=BLUE[1]), text(165, 124, "like a team shirt", size=20, fill=BLUE[1])]
    for k in range(3):
        parts += [box(40, 140 + k * 56, 250, 46, WHITE, rx=8), text(165, 172 + k * 56, '<p class="note">', size=21, mono=True, bold=True)]
    parts += [text(165, 326, "Many tags can share it", size=19, bold=True, fill=BLUE[1]),
              box(330, 60, 290, 280, GREEN, rx=12), text(475, 96, "id", size=26, bold=True, fill=GREEN[1]), text(475, 124, "like a student number", size=20, fill=GREEN[1]),
              box(350, 140, 250, 46, WHITE, rx=8), text(475, 172, '<h1 id="title">', size=21, mono=True, bold=True),
              box(350, 196, 250, 46, RED, rx=8), text(475, 228, '<p id="title">', size=21, mono=True, bold=True, fill=RED[1]),
              text(475, 268, "A second tag with the", size=19, fill=RED[1], bold=True), text(475, 290, "same id is not allowed", size=19, fill=RED[1], bold=True),
              text(475, 326, "Only one tag can have it", size=19, bold=True, fill=GREEN[1]),
              box(20, 362, 290, 100, BLUE, rx=10), text(165, 398, ".note { }", size=26, mono=True, bold=True, fill=BLUE[1]), text(165, 440, "a dot in CSS", size=21),
              box(330, 362, 290, 100, GREEN, rx=10), text(475, 398, "#title { }", size=26, mono=True, bold=True, fill=GREEN[1]), text(475, 440, "a hash sign in CSS", size=21)]
    write("html2-id-one.svg", svg("A class is shared and an id is one. Many tags can share a class, such as three paragraphs with class note, and the CSS selector is .note with a dot. An id belongs to only one tag, such as an h1 with id title, and a second tag with the same id is not allowed. The CSS selector for an id is #title with a hash sign", parts))

    # 7. The specificity ladder
    parts = [text(320, 38, "Which rule wins?", size=26, bold=True),
             arrow("M596 400V92", width=6, color=PURPLE[1]), text(630, 78, "stronger", size=20, bold=True, fill=PURPLE[1], anchor="end")]
    rungs = [("id", "#title", "purple", PURPLE, 92), ("class", ".note", "green", BLUE, 202), ("tag", "p", "blue", GREY, 312)]
    for k, (name, sel, colr, col, y) in enumerate(rungs):
        parts += [box(20, y, 540, 92, col, rx=12), text(40, y + 38, name, size=28, anchor="start", bold=True, fill=col[1]),
                  text(40, y + 72, ["strongest", "stronger", "weakest"][k], size=19, anchor="start", fill=LINE),
                  *code_panel(172, y + 14, 376, 64, [[(sel, C_SEL), (" { ", C_TEXT), ("color", CP), (": ", C_TEXT), (colr, CV), ("; }", C_TEXT)]], size=21, pad=12)]
    parts += [box(20, 410, 600, 64, AMBER, rx=10), text(320, 438, "id beats class. Class beats tag.", size=21, bold=True),
              text(320, 462, "Equal strength: the rule lower down wins.", size=18)]
    write("html2-specificity.svg", svg("A ladder of three rules that clash. An id rule, #title with color purple, is the strongest. A class rule, .note with color green, is stronger than a tag rule. A tag rule, p with color blue, is the weakest. An id beats a class, and a class beats a tag. If two rules are equally strong, the rule lower down in the style block wins", parts))


def rect(x, y, w, h, fill="none", stroke=INK, sw=3, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def section_4():
    # 1. Borders: width, style, colour, radius
    code = [[("border", CP), (": ", C_TEXT), ("3px", CV), (" ", C_TEXT), ("solid", "#86efac"), (" ", C_TEXT), ("navy", "#93c5fd"), (";", C_TEXT)]]
    parts = [text(320, 38, "A border has three parts", size=26, bold=True),
             *code_panel(120, 56, 400, 56, code, size=26, pad=10),
             text(243, 140, "width", size=21, bold=True, fill=RED[1]), text(320, 140, "style", size=21, bold=True, fill=GREEN[1]), text(405, 140, "colour", size=21, bold=True, fill=BLUE[1])]
    for k, (name, dash, sw) in enumerate([("solid", None, 4), ("dashed", "14 8", 4), ("dotted", "2 8", 5), ("double", None, 8)]):
        x = 20 + k * 154
        if name == "double":
            parts += [rect(x + 2, 170, 126, 76, "#ffffff", "#1e3a8a", 3, 0), rect(x + 9, 177, 112, 62, "#ffffff", "#1e3a8a", 3, 0)]
        else:
            parts += [rect(x, 168, 130, 80, "#ffffff", "#1e3a8a", sw, 0, dash)]
        parts += [text(x + 65, 216, name, size=21, bold=True, mono=True)]
    parts += [text(320, 286, "border-style", size=20, fill=LINE),
              rect(70, 310, 200, 90, "#ffffff", "#1e3a8a", 4, 0), text(170, 362, "square corners", size=20),
              rect(370, 310, 200, 90, "#ffffff", "#1e3a8a", 4, 24), text(470, 352, "border-radius:", size=19, bold=True, mono=True), text(470, 378, "24px", size=19, bold=True, mono=True),
              box(20, 418, 600, 50, AMBER, rx=10), text(320, 450, "No style, no border: the default style is none.", size=21, bold=True)]
    write("html2-border.svg", svg("A border has three parts: width, style and colour, as in border 3px solid navy. The border styles solid, dashed, dotted and double look different. Below, one box has square corners and one has rounded corners made with border-radius 24 pixels. A border needs a style, because the default style is none and then nothing shows", parts))

    # 2. Padding: the space inside the border, and four values
    parts = [text(320, 38, "Padding is space inside", size=26, bold=True),
             text(165, 78, "no padding", size=21, bold=True, fill=RED[1]),
             rect(40, 92, 250, 74, "#fef9c3", "#92400e", 4), text(46, 136, "Hello there", size=24, anchor="start", bold=True),
             text(165, 210, "padding: 20px", size=21, bold=True, fill=GREEN[1], mono=True),
             rect(40, 224, 250, 116, "#fef9c3", "#92400e", 4), rect(60, 244, 210, 76, "#fde68a", "#ca8a04", 2, 0, "6 4"),
             text(165, 291, "Hello there", size=24, bold=True),
             text(165, 372, "The background fills", size=19), text(165, 396, "the padding too.", size=19),
             text(475, 78, "four values", size=21, bold=True, fill=PURPLE[1]),
             rect(400, 132, 150, 110, "#fef9c3", "#92400e", 4), text(475, 196, "content", size=21, bold=True),
             text(475, 122, "1  top", size=20, bold=True, fill=PURPLE[1]), text(585, 192, "2", size=20, bold=True, fill=PURPLE[1]),
             text(585, 214, "right", size=18, bold=True, fill=PURPLE[1]), text(475, 270, "3  bottom", size=20, bold=True, fill=PURPLE[1]),
             text(364, 192, "4", size=20, bold=True, fill=PURPLE[1]), text(364, 214, "left", size=18, bold=True, fill=PURPLE[1]),
             *code_panel(330, 312, 290, 56, [[("padding", CP), (": ", C_TEXT), ("10px 20px 30px 40px", CV), (";", C_TEXT)]], size=15, pad=13),
             text(475, 396, "Clockwise from the top", size=19, bold=True, fill=PURPLE[1]),
             box(20, 416, 600, 52, BLUE, rx=10), text(320, 449, "padding: 20px;  gives all four sides 20px.", size=21, bold=True, mono=True)]
    write("html2-padding.svg", svg("Padding is the space inside the border, between the content and the border. A box with no padding has its words touching the border. A box with padding 20 pixels has space around the words, and the background colour fills the padding. Four values go clockwise from the top: top, right, bottom, left, as in padding 10px 20px 30px 40px", parts))

    # 3. Margin: space outside, and centring with auto
    parts = [text(320, 38, "Margin is space outside", size=26, bold=True),
             text(165, 78, "margin: 20px", size=21, bold=True, fill=GREEN[1], mono=True),
             rect(40, 92, 250, 190, "#fef3c7", "#b45309", 3, 0, "8 5"), rect(90, 132, 150, 110, "#fef9c3", "#92400e", 4), text(165, 194, "Box", size=24, bold=True),
             text(165, 118, "20px", size=19, bold=True, fill=AMBER[1]), text(165, 268, "20px", size=19, bold=True, fill=AMBER[1]),
             text(64, 192, "20", size=18, bold=True, fill=AMBER[1]), text(266, 192, "20", size=18, bold=True, fill=AMBER[1]),
             text(165, 316, "Margin has no colour.", size=20), text(165, 342, "It pushes other boxes away.", size=20),
             text(475, 78, "margin: 0 auto", size=21, bold=True, fill=PURPLE[1], mono=True),
             rect(340, 96, 270, 200, "#ffffff", LINE, 3), rect(410, 126, 130, 80, "#fef9c3", "#92400e", 4), text(475, 174, "width: 130px", size=17, bold=True),
             arrow("M346 176H404", width=3, color=PURPLE[1]), arrow("M604 176H546", width=3, color=PURPLE[1]),
             text(375, 160, "auto", size=19, bold=True, fill=PURPLE[1]), text(575, 160, "auto", size=19, bold=True, fill=PURPLE[1]),
             text(475, 330, "Equal space on both sides.", size=20), text(475, 356, "The box needs a width.", size=20),
             box(20, 384, 600, 82, AMBER, rx=10), text(320, 418, "Padding: inside the border.", size=21, bold=True), text(320, 448, "Margin: outside the border.", size=21, bold=True)]
    write("html2-margin.svg", svg("Margin is the space outside the border. With margin 20 pixels, a box has 20 pixels of empty space on every side, outside its border. The space has no colour, and it pushes other boxes away. The rule margin 0 auto centres a box that has a width: the left and right margins are equal. Padding is inside the border and margin is outside it", parts))

    # 4. Width: pixels, percent and max-width
    def bar(x, y, w, label, fill="#bfdbfe", edge="#1d4ed8"):
        return [rect(x, y, w, 40, fill, edge, 3), text(x + w / 2, y + 28, label, size=19, bold=True, mono=True)]
    parts = [text(320, 38, "Width: px, % and max-width", size=26, bold=True),
             text(20, 76, "The page is 600px wide", size=20, anchor="start", fill=LINE), rect(20, 86, 600, 18, "#e2e8f0", LINE, 2),
             text(20, 142, "width: 300px", size=20, anchor="start", bold=True, mono=True), *bar(20, 152, 300, "300px"),
             text(20, 224, "width: 50%", size=20, anchor="start", bold=True, mono=True), *bar(20, 234, 300, "half of the page"),
             text(20, 306, "max-width: 300px", size=20, anchor="start", bold=True, mono=True),
             *bar(20, 316, 300, "wide page: stops at 300px"),
             rect(20, 368, 200, 6, "#e2e8f0", LINE, 1), *bar(20, 378, 200, "shrinks to fit"), text(232, 404, "page only 200px wide", size=18, anchor="start", fill=LINE),
             arrow("M330 336H430", width=3, color=PURPLE[1]), text(530, 322, "it can be narrower,", size=19, bold=True, fill=PURPLE[1]), text(530, 346, "never wider", size=19, bold=True, fill=PURPLE[1]),
             box(20, 430, 600, 40, AMBER, rx=10), text(320, 458, "Use max-width so a box can shrink on a phone.", size=20, bold=True)]
    write("html2-width.svg", svg("Three ways to size a box. Width 300 pixels is always 300 pixels wide. Width 50 percent is half of the space around it. Max-width 300 pixels means the box stops at 300 pixels on a wide page but shrinks to fit on a narrow page, so it can be narrower but never wider. Use max-width so a box can shrink on a phone", parts))

    # 5. The box model: four layers
    parts = [text(320, 38, "Every tag is a box", size=26, bold=True),
             rect(20, 60, 390, 396, "#fef3c7", "#b45309", 3, 0, "10 6"), text(215, 88, "margin", size=22, bold=True, fill=AMBER[1]),
             rect(60, 102, 310, 316, "#1e293b", "#1e293b", 3), text(215, 128, "border", size=22, bold=True, fill="#ffffff"),
             rect(76, 140, 278, 262, "#bbf7d0", "#15803d", 2), text(215, 168, "padding", size=22, bold=True, fill=GREEN[1]),
             rect(116, 184, 198, 176, "#bfdbfe", "#1d4ed8", 3), text(215, 262, "content", size=24, bold=True, fill=BLUE[1]), text(215, 292, "text or picture", size=18, fill=BLUE[1]),
             box(430, 70, 190, 78, AMBER, rx=10), text(525, 102, "margin", size=21, bold=True, fill=AMBER[1]), text(525, 130, "space outside", size=18),
             box(430, 168, 190, 78, WHITE, rx=10), text(525, 200, "border", size=21, bold=True), text(525, 228, "the edge line", size=18),
             box(430, 266, 190, 78, GREEN, rx=10), text(525, 298, "padding", size=21, bold=True, fill=GREEN[1]), text(525, 326, "space inside", size=18),
             box(430, 364, 190, 78, BLUE, rx=10), text(525, 396, "content", size=21, bold=True, fill=BLUE[1]), text(525, 424, "the words", size=18)]
    write("html2-box-model.svg", svg("The box model. Every tag is a box made of four layers. From the inside out: the content, which is the text or picture; the padding, which is space inside the border; the border, which is the edge line; and the margin, which is space outside the border", parts))

    # 6. box-sizing: content-box adds, border-box includes
    def row(y, content_w, title, total_label, note, colr):
        b, pd = 5, 20
        x0 = 40
        parts = [text(20, y - 18, title, size=21, bold=True, anchor="start", mono=True, fill=colr[1])]
        x = x0
        for w, fill, edge, lab in [(b, "#1e293b", "#1e293b", ""), (pd, "#bbf7d0", "#15803d", ""), (content_w, "#bfdbfe", "#1d4ed8", "content"), (pd, "#bbf7d0", "#15803d", ""), (b, "#1e293b", "#1e293b", "")]:
            parts.append(rect(x, y, w, 56, fill, edge, 2))
            if lab:
                parts.append(text(x + w / 2, y + 36, lab, size=19, bold=True, fill=BLUE[1]))
            x += w
        parts += [text(x0, y + 84, "border 5 + padding 20 on each side", size=17, anchor="start", fill=LINE), text(x + 14, y + 36, total_label, size=21, bold=True, anchor="start", fill=colr[1]),
                  text(x + 14, y + 60, note, size=17, anchor="start", fill=LINE)]
        return parts
    parts = [text(320, 38, "box-sizing changes the sum", size=26, bold=True),
             text(320, 68, "Both boxes use  width: 300px;  padding: 20px;  border: 5px", size=18, fill=LINE),
             *row(124, 300, "content-box (the default)", "350px", "wider than set", RED),
             *row(256, 250, "border-box", "300px", "the size you set", GREEN),
             box(20, 360, 600, 100, PURPLE, rx=10),
             text(320, 394, "content-box: width is the content only.", size=20, bold=True), text(320, 422, "border-box: width includes padding and border.", size=20, bold=True),
             text(320, 448, "Drawn to scale.", size=17, fill=LINE)]
    write("html2-box-sizing.svg", svg("Two boxes with width 300 pixels, padding 20 pixels and border 5 pixels. With content-box, the default, the width is only the content, so the box is 350 pixels wide in total. With border-box, the width includes the padding and border, so the box is 300 pixels wide in total, the size you set", parts))


def section_5():
    def cell(x, y, w, h, label, fill="#ffffff", edge=INK, size=22, bold=False, sw=3):
        return [rect(x, y, w, h, fill, edge, sw), text(x + w / 2, y + h / 2 + size * 0.35, label, size=size, bold=bold)]

    # 1. When to use a table
    parts = [text(320, 38, "Table or not?", size=26, bold=True),
             box(20, 60, 280, 320, GREEN, rx=12), text(160, 94, "Use a table", size=24, bold=True, fill=GREEN[1]),
             *cell(50, 116, 110, 44, "Day", "#bbf7d0", GREEN[1], 20, True), *cell(160, 116, 110, 44, "Lesson", "#bbf7d0", GREEN[1], 20, True),
             *cell(50, 160, 110, 44, "Mon", "#ffffff", GREEN[1], 20), *cell(160, 160, 110, 44, "Maths", "#ffffff", GREEN[1], 20),
             *cell(50, 204, 110, 44, "Tue", "#ffffff", GREEN[1], 20), *cell(160, 204, 110, 44, "Art", "#ffffff", GREEN[1], 20),
             text(160, 292, "Data with rows", size=21), text(160, 318, "and columns", size=21),
             text(160, 352, "timetable, scores, prices", size=18, fill=LINE),
             box(340, 60, 280, 320, RED, rx=12), text(480, 94, "Do not use a table", size=24, bold=True, fill=RED[1]),
             rect(370, 116, 220, 36, "#fecaca", RED[1], 3), text(480, 141, "header", size=20),
             rect(370, 160, 70, 130, "#fecaca", RED[1], 3), text(405, 230, "menu", size=20),
             rect(448, 160, 142, 130, "#ffffff", RED[1], 3), text(519, 230, "page text", size=20),
             text(480, 322, "To arrange a whole page", size=21), text(480, 352, "use div and CSS instead", size=18, fill=LINE),
             box(20, 400, 600, 64, AMBER, rx=10), text(320, 428, "A table is for data, not for the look of a page.", size=21, bold=True),
             text(320, 454, "Screen readers announce a table as data.", size=18)]
    write("html2-table-use.svg", svg("Table or not. A table is for data with rows and columns, such as a timetable, scores or prices. Do not use a table to arrange a whole page with a header, a menu and page text. Use div tags and CSS for that. Screen readers announce a table as data", parts))

    # 2. The parts of a table
    parts = [text(320, 34, "The parts of a table", size=26, bold=True),
             text(180, 74, "My week", size=21, bold=True),
             *cell(30, 84, 150, 46, "Day", "#fde68a", AMBER[1], 21, True), *cell(180, 84, 150, 46, "Lesson", "#fde68a", AMBER[1], 21, True),
             *cell(30, 130, 150, 46, "Mon", "#dbeafe", BLUE[1], 21), *cell(180, 130, 150, 46, "Maths", "#dbeafe", BLUE[1], 21),
             *cell(30, 176, 150, 46, "Tue", "#dbeafe", BLUE[1], 21), *cell(180, 176, 150, 46, "Art", "#dbeafe", BLUE[1], 21),
             text(352, 70, "caption", size=20, bold=True, anchor="start", mono=True), text(352, 108, "th  heading cell", size=20, bold=True, anchor="start", fill=AMBER[1]),
             text(352, 158, "td  data cell", size=20, bold=True, anchor="start", fill=BLUE[1]),
             text(352, 204, "tr  one row", size=20, bold=True, anchor="start", fill=PURPLE[1]), arrow("M346 198H336", width=3, color=PURPLE[1]),
             arrow("M346 104H336", width=3, color=AMBER[1]), arrow("M346 154H336", width=3, color=BLUE[1]), arrow("M346 66H250", width=3),
             *code_panel(20, 244, 600, 212, ["<table>", "  <caption>My week</caption>", "  <tr> <th>Day</th> <th>Lesson</th> </tr>", "  <tr> <td>Mon</td> <td>Maths</td> </tr>",
                                              "  <tr> <td>Tue</td> <td>Art</td> </tr>", "</table>"], size=21, pad=14)]
    write("html2-table-parts.svg", svg("The parts of a table. The table tag holds everything. The caption is the title of the table. Each tr tag is one row. A th tag is a heading cell, shown in bold, and a td tag is a data cell. The example has a caption, My week, a heading row with Day and Lesson, and two data rows, Monday Maths and Tuesday Art", parts))

    # 3. colspan and rowspan
    parts = [text(320, 36, "Joining cells", size=26, bold=True),
             text(150, 80, 'colspan="2"', size=22, bold=True, mono=True, fill=PURPLE[1]),
             *cell(20, 96, 180, 52, "A", "#ddd6fe", PURPLE[1], 24, True), *cell(200, 96, 90, 52, "B"),
             *cell(20, 148, 90, 52, "C"), *cell(110, 148, 90, 52, "D"), *cell(200, 148, 90, 52, "E"),
             text(150, 226, "A is across two columns", size=19), text(150, 252, "Row 1 has only 2 cells", size=19, fill=LINE),
             text(480, 80, 'rowspan="2"', size=22, bold=True, mono=True, fill=GREEN[1]),
             *cell(350, 96, 90, 104, "A", "#bbf7d0", GREEN[1], 24, True), *cell(440, 96, 90, 52, "B"), *cell(530, 96, 90, 52, "C"),
             *cell(440, 148, 90, 52, "D"), *cell(530, 148, 90, 52, "E"),
             text(485, 226, "A is down two rows", size=19), text(485, 252, "Row 2 has only 2 cells", size=19, fill=LINE),
             *code_panel(20, 280, 600, 84, [[("<td", C_TAG), (" colspan", CP), ("=", C_TEXT), ('"2"', CV), (">A</td>", C_TAG)], [("<td", C_TAG), (" rowspan", CP), ("=", C_TEXT), ('"2"', CV), (">A</td>", C_TAG)]], size=22, pad=12),
             box(20, 384, 600, 80, AMBER, rx=10), text(320, 416, "A joined cell takes the place of other cells.", size=21, bold=True), text(320, 446, "Leave those cells out, or the grid gets too wide.", size=20)]
    write("html2-table-span.svg", svg("Joining cells. The colspan attribute makes one cell stretch across columns: with colspan 2, cell A covers two columns, so its row has only two cells. The rowspan attribute makes one cell stretch down rows: with rowspan 2, cell A covers two rows, so the second row has one cell fewer. A joined cell takes the place of other cells, so leave those cells out", parts))

    # 4. border-collapse
    parts = [text(320, 36, "border-collapse", size=26, bold=True),
             text(160, 80, "default: separate", size=21, bold=True, fill=RED[1]), text(480, 80, "collapse: joined", size=21, bold=True, fill=GREEN[1])]
    for r in range(2):
        for c in range(2):
            parts += [rect(40 + c * 124, 100 + r * 76, 112, 64, "#ffffff", INK, 3)]
    parts += [text(96, 138, "A", size=22, bold=True), text(220, 138, "B", size=22, bold=True), text(96, 214, "C", size=22, bold=True), text(220, 214, "D", size=22, bold=True),
              text(160, 270, "each cell has its own border", size=19), text(160, 296, "so there are gaps", size=19)]
    for r in range(2):
        for c in range(2):
            parts += [rect(360 + c * 100, 100 + r * 70, 100, 70, "#ffffff", INK, 3)]
    parts += [text(410, 142, "A", size=22, bold=True), text(510, 142, "B", size=22, bold=True), text(410, 212, "C", size=22, bold=True), text(510, 212, "D", size=22, bold=True),
              text(480, 270, "neighbours share one line", size=19), text(480, 296, "so there are no gaps", size=19),
              *code_panel(40, 322, 560, 58, [[("table", C_SEL), (" { ", C_TEXT), ("border-collapse", CP), (": ", C_TEXT), ("collapse", CV), ("; }", C_TEXT)]], size=22, pad=12),
              box(20, 400, 600, 64, AMBER, rx=10), text(320, 428, "Write it once, on the table.", size=21, bold=True), text(320, 454, "The default is separate.", size=19)]
    write("html2-table-collapse.svg", svg("Border collapse. By default each cell draws its own border, so two borders and a small gap sit between neighbouring cells. With border-collapse collapse written on the table, neighbouring cells share one line and there are no gaps. Write the rule once, on the table. The default value is separate", parts))

    # 5. striped rows
    rows = [("Row 1", "#ffffff"), ("Row 2", "#bae6fd"), ("Row 3", "#ffffff"), ("Row 4", "#bae6fd"), ("Row 5", "#ffffff")]
    parts = [text(320, 36, "Striped rows", size=26, bold=True)]
    for k, (lab, fill) in enumerate(rows):
        y = 56 + k * 46
        parts += [rect(20, y, 270, 46, fill, INK, 3), text(40, y + 31, lab, size=22, anchor="start", bold=True),
                  text(330, y + 31, str(k + 1) + (" odd" if (k + 1) % 2 else " even"), size=21, anchor="start", bold=True, fill=BLUE[1] if k % 2 else LINE)]
    parts += [text(480, 100, "counted from 1", size=19, anchor="start", fill=LINE),
              *code_panel(20, 294, 600, 112, [[("tr:nth-child(even)", C_SEL), (" {", C_TEXT)], [("  background-color", CP), (": ", C_TEXT), ("#bae6fd", CV), (";", C_TEXT)], [("}", C_TEXT)]], size=21, pad=12),
              box(20, 416, 600, 56, AMBER, rx=10), text(320, 440, "even = rows 2, 4, 6 ...   odd = rows 1, 3, 5 ...", size=20, bold=True),
              text(320, 462, "Every second row gets a colour, so the eye follows a row.", size=18)]
    write("html2-table-stripes.svg", svg("Striped rows. The selector tr colon nth-child even picks every second row, rows 2, 4, 6 and so on, counted from 1. The rule gives those rows a light blue background colour, so the eye can follow a row across the table. The selector odd picks rows 1, 3, 5", parts))

    # 6. text-align and vertical-align
    parts = [text(320, 36, "Lining up text in a cell", size=26, bold=True)]
    spec = [("left", "top", 10, "start", 0), ("center", "middle", 220, "middle", 1), ("right", "bottom", 430, "end", 2)]
    for al, va, x, anc, k in spec:
        parts += [rect(x, 90, 200, 130, "#f1f5f9", INK, 3)]
        tx = x + 12 if anc == "start" else (x + 100 if anc == "middle" else x + 188)
        ty = {"top": 120, "middle": 164, "bottom": 206}[va]
        parts += [text(tx, ty, "Maths", size=24, anchor=anc, bold=True, fill=BLUE[1]),
                  text(x + 100, 252, f"text-align: {al};", size=18, bold=True, mono=True), text(x + 100, 278, "vertical-align:", size=18, bold=True, mono=True), text(x + 100, 304, f"{va};", size=18, bold=True, mono=True)]
    parts += [text(320, 340, "text-align moves the words left or right.", size=21), text(320, 368, "vertical-align moves them up or down.", size=21),
              box(20, 390, 600, 74, AMBER, rx=10), text(320, 420, "Defaults: td is left and middle. th is centre and middle.", size=20, bold=True), text(320, 450, "The cell must be taller than the words to see a change.", size=18)]
    write("html2-table-align.svg", svg("Lining up text in a table cell. Three tall cells show the word Maths. In the first, text-align left and vertical-align top put the word in the top left corner. In the second, centre and middle put it in the middle. In the third, right and bottom put it in the bottom right corner. The text-align property moves words left or right and the vertical-align property moves them up or down", parts))


def section_6():
    def player(x, y, w, tag_fill="#e2e8f0"):
        """A media control bar: play button, progress line, volume. Returns parts."""
        return [rect(x, y, w, 56, tag_fill, INK, 3, rx=28),
                f'<path d="M{x + 24} {y + 16}L{x + 24} {y + 40}L{x + 44} {y + 28}Z" fill="{INK}"/>',
                rect(x + 66, y + 25, w - 200, 6, "#ffffff", INK, 2, rx=3), f'<circle cx="{x + 100}" cy="{y + 28}" r="9" fill="{BLUE[1]}"/>',
                text(x + w - 104, y + 35, "0:01", size=18),
                f'<path d="M{x + w - 62} {y + 22}h8l10-8v28l-10-8h-8z" fill="{INK}"/>', f'<path d="M{x + w - 42} {y + 20}q9 8 0 16" fill="none" stroke="{INK}" stroke-width="3"/>']

    # 1. audio
    parts = [text(320, 38, "Sound on a page: audio", size=26, bold=True),
             *player(110, 70, 420),
             text(154, 150, "play and pause", size=19, bold=True, fill=GREEN[1]),
             text(320, 150, "where it is", size=19, bold=True, fill=BLUE[1]),
             text(496, 150, "volume", size=19, bold=True, fill=PURPLE[1]),
             *code_panel(20, 176, 600, 112, [[("<audio", C_TAG), (" src", CP), ("=", C_TEXT), ('"chime.mp3"', CV), (" controls", CP), (">", C_TAG)], [("</audio>", C_TAG)]], size=22, pad=14),
             box(20, 306, 290, 150, GREEN, rx=10), text(165, 340, "with controls", size=22, bold=True, fill=GREEN[1]), *player(34, 358, 262, "#ffffff")[:3], text(165, 442, "the player shows", size=19),
             box(330, 306, 290, 150, RED, rx=10), text(475, 340, "without controls", size=22, bold=True, fill=RED[1]), text(475, 392, "nothing shows", size=22), text(475, 442, "the page looks empty", size=19)]
    write("html2-media-audio.svg", svg("The audio tag. The audio tag with a src attribute holds the name of the sound file, such as chime dot mp3. With the controls attribute the browser shows a player with a play and pause button, a bar that shows where you are, and a volume button. Without controls the player does not show, so the page looks empty", parts))

    # 2. video + poster
    b, top = browser(20, 56, 300, 272, tab="Bounce", url="bounce.html")
    parts = [text(320, 36, "Video on a page: video", size=26, bold=True), *b,
             rect(40, top + 10, 260, 104, "#bbf7d0", GREEN[1], 3), f'<circle cx="170" cy="{top + 62}" r="24" fill="#f97316" stroke="{INK}" stroke-width="3"/>',
             *player(40, top + 124, 260, "#e2e8f0")[:3],
             text(470, 88, "the picture", size=20, bold=True, fill=GREEN[1]), text(470, 114, "is the poster", size=20, bold=True, fill=GREEN[1]), arrow("M370 100H326", width=3, color=GREEN[1]),
             text(470, 214, "the bar is made", size=20, bold=True, fill=PURPLE[1]), text(470, 240, "by controls", size=20, bold=True, fill=PURPLE[1]), arrow("M370 226H326", width=3, color=PURPLE[1]),
             *code_panel(20, 340, 600, 124, [[("<video", C_TAG), (" src", CP), ("=", C_TEXT), ('"ball.mp4"', CV)], [("       poster", CP), ("=", C_TEXT), ('"ball-poster.png"', CV)], [("       controls", CP), (">", C_TAG), ("</video>", C_TAG)]], size=21, pad=14)]
    write("html2-media-video.svg", svg("The video tag. The video tag with a src attribute holds the name of the video file, such as ball dot mp4. The poster attribute names a picture that shows before the video starts, and the controls attribute adds the play bar under the picture", parts))

    # 3. autoplay and muted
    def row(y, code_text, ok, words, sub):
        col = GREEN if ok else RED
        return [box(20, y, 600, 100, col, rx=10), text(36, y + 36, code_text, size=22, bold=True, mono=True, anchor="start"),
                text(36, y + 70, words, size=21, anchor="start", bold=True, fill=col[1]), text(36, y + 92, sub, size=18, anchor="start")]
    parts = [text(320, 36, "autoplay, muted and loop", size=26, bold=True),
             *row(54, "<video autoplay>", False, "Blocked: it waits for a click", "A video with sound may not start by itself."),
             *row(164, "<video autoplay muted>", True, "Plays by itself, with no sound", "The browser allows it because the sound is off."),
             *row(274, "<video autoplay muted loop>", True, "Plays again and again", "loop starts the video again when it ends."),
             box(20, 384, 600, 80, AMBER, rx=10), text(320, 416, "Browsers stop sound that starts by itself.", size=21, bold=True), text(320, 448, "A visitor can still press play when they are ready.", size=20)]
    write("html2-media-autoplay.svg", svg("Autoplay, muted and loop. A video with autoplay alone is usually blocked by the browser, because a sound that starts by itself is annoying. A video with autoplay and muted plays by itself with the sound off. Adding loop makes the video start again when it ends", parts))

    # 4. aspect ratio
    parts = [text(320, 36, "The shape of a video", size=26, bold=True),
             rect(20, 70, 288, 162, "#bfdbfe", BLUE[1], 3), text(164, 160, "16 : 9", size=30, bold=True), text(164, 262, "wide, like most videos", size=19), text(164, 286, "aspect-ratio: 16 / 9;", size=19, bold=True, mono=True),
             rect(344, 70, 216, 162, "#ddd6fe", PURPLE[1], 3), text(452, 160, "4 : 3", size=30, bold=True), text(452, 262, "older and squarer", size=19), text(452, 286, "aspect-ratio: 4 / 3;", size=19, bold=True, mono=True),
             box(20, 312, 290, 140, RED, rx=10), text(165, 344, "Width and height both", size=20, bold=True, fill=RED[1]), text(165, 370, "set by hand", size=20, bold=True, fill=RED[1]), text(165, 404, "the picture can look", size=19), text(165, 428, "squashed or stretched", size=19),
             box(330, 312, 290, 140, GREEN, rx=10), text(475, 344, "Set the width only", size=20, bold=True, fill=GREEN[1]), text(475, 370, "and give an aspect-ratio", size=20, bold=True, fill=GREEN[1]), text(475, 404, "the height follows", size=19), text(475, 428, "and the shape is kept", size=19)]
    write("html2-media-ratio.svg", svg("The shape of a video. The aspect ratio is the width compared with the height. A 16 to 9 video is wide, like most videos, and a 4 to 3 video is squarer. Setting both a width and a height by hand can squash or stretch the picture. Setting only a width and an aspect ratio lets the height follow, so the shape is kept", parts))

    # 5. fallback and captions
    parts = [text(320, 36, "Fallback text and captions", size=26, bold=True),
             *code_panel(20, 56, 600, 148, [[("<video", C_TAG), (" src", CP), ("=", C_TEXT), ('"ball.mp4"', CV), (" controls", CP), (">", C_TAG)], [("  <track", C_TAG), (" kind", CP), ("=", C_TEXT), ('"captions"', CV), (" src", CP), ("=", C_TEXT), ('"ball.vtt"', CV), (">", C_TAG)], [("  Your browser cannot play this video.", C_TEXT)], [("</video>", C_TAG)]], size=21, pad=12),
             box(20, 226, 290, 150, GREEN, rx=10), text(165, 258, "Browser can play it", size=21, bold=True, fill=GREEN[1]), rect(60, 276, 210, 58, "#bbf7d0", GREEN[1], 3), text(165, 312, "the video", size=21), text(165, 358, "fallback words stay hidden", size=18),
             box(330, 226, 290, 150, AMBER, rx=10), text(475, 258, "Browser cannot", size=21, bold=True, fill=AMBER[1]), rect(360, 276, 230, 58, "#ffffff", AMBER[1], 3), text(475, 301, "Your browser cannot", size=18), text(475, 322, "play this video.", size=18), text(475, 358, "the words show instead", size=18),
             box(20, 392, 600, 74, BLUE, rx=10), text(320, 424, "track adds captions: the words people say or hear.", size=21, bold=True), text(320, 452, "They help people who cannot hear, and anyone with the sound off.", size=19)]
    write("html2-media-fallback.svg", svg("Fallback text and captions. Words written between the video tags are fallback text. A browser that can play the video hides them, and a browser that cannot play it shows them instead. A track tag with kind captions and a captions file adds captions, the words that are spoken or heard, which help people who cannot hear and anyone who has the sound off", parts))

    # 6. iframe
    b, top = browser(20, 52, 330, 322, tab="My page", url="my-page.html")
    parts = [text(320, 34, "A page inside a page: iframe", size=26, bold=True), *b,
             text(185, top + 34, "My page", size=24, bold=True), rect(40, top + 56, 290, 140, "#f1f5f9", PURPLE[1], 4, dash="8 6"),
             rect(56, top + 72, 258, 28, "#ddd6fe", PURPLE[1], 2), text(185, top + 93, "Another page", size=19, bold=True),
             text(185, top + 130, "shown in a box", size=19), text(185, top + 154, "with its own scroll", size=19), text(185, top + 226, "My text carries on here.", size=19),
             text(490, 100, "iframe", size=22, bold=True, mono=True, fill=PURPLE[1]), text(490, 128, "is a window", size=20), text(490, 152, "onto another", size=20), text(490, 176, "page", size=20), arrow("M424 150H356", width=3, color=PURPLE[1]),
             *code_panel(20, 388, 600, 80, [[("<iframe", C_TAG), (" src", CP), ("=", C_TEXT), ('"sample-page.html"', CV)], [("        title", CP), ("=", C_TEXT), ('"A sample page"', CV), ("></iframe>", C_TAG)]], size=21, pad=14)]
    write("html2-media-iframe.svg", svg("The iframe tag. An iframe is a window on your page that shows another page inside a box. The other page has its own scroll bar, and your own text carries on below it. The src attribute names the page to show and the title attribute describes it for screen readers", parts))


def section_7():
    def lbl(x, y, w, h, name, col, size=22, sub=None):
        out = [box(x, y, w, h, col, rx=8), text(x + w / 2, y + h / 2 + (size * 0.35 if not sub else -2), name, size=size, bold=True, mono=True, fill=col[1])]
        if sub:
            out.append(text(x + w / 2, y + h / 2 + 22, sub, size=17))
        return out

    # 1. Semantic tags: a page map
    parts = [text(320, 36, "The parts of a page", size=26, bold=True),
             *lbl(20, 54, 600, 64, "<header>", BLUE, sub="title and logo"),
             *lbl(20, 128, 600, 50, "<nav>", PURPLE, size=21),
             rect(20, 188, 420, 196, "#ffffff", GREEN[1], 3, rx=8), text(230, 214, "<main>", size=21, bold=True, mono=True, fill=GREEN[1]),
             *lbl(36, 228, 388, 66, "<article>", AMBER, size=20, sub="a blog post"),
             *lbl(36, 304, 388, 66, "<article>", AMBER, size=20, sub="another post"),
             *lbl(452, 188, 168, 196, "<aside>", GREY if False else RED, size=21, sub="fact box"),
             *lbl(20, 394, 600, 64, "<footer>", BLUE, sub="who made it, contact")]
    write("html2-layout-semantic.svg", svg("A page map made of semantic tags. The header at the top holds the title and logo. The nav under it holds the main links. The main part holds the main content: here two articles, each a blog post. An aside beside the main part holds extra information such as a fact box. The footer at the bottom says who made the page and how to contact them", parts))

    # 2. Why they matter: what a screen reader and a search engine hear
    parts = [text(320, 36, "Who reads the tags?", size=26, bold=True),
             box(20, 56, 290, 270, RED, rx=10), text(165, 90, "Only div tags", size=22, bold=True, fill=RED[1]),
             *[x for k in range(4) for x in (rect(44, 108 + k * 50, 242, 38, "#ffffff", RED[1], 2, rx=6), text(165, 134 + k * 50, "div", size=20, mono=True))],
             text(165, 316, "\u201cgroup, group, group\u201d", size=18),
             box(330, 56, 290, 270, GREEN, rx=10), text(475, 90, "Semantic tags", size=22, bold=True, fill=GREEN[1]),
             *[x for k, w in enumerate(["header", "nav", "main", "footer"]) for x in (rect(354, 108 + k * 50, 242, 38, "#ffffff", GREEN[1], 2, rx=6), text(475, 134 + k * 50, w, size=20, mono=True))],
             text(475, 316, "\u201cnavigation, main, footer\u201d", size=18),
             box(20, 342, 600, 120, BLUE, rx=10),
             text(320, 374, "A screen reader can jump straight to main or nav.", size=20, bold=True),
             text(320, 404, "A search engine can tell the article from the menu.", size=20, bold=True),
             text(320, 440, "The page looks the same. It is easier to understand.", size=19)]
    write("html2-layout-why.svg", svg("Who reads the tags. On the left, a page made only of div tags: a screen reader can only say group, group, group. On the right, the same page made with header, nav, main and footer: a screen reader can say navigation, main and footer, and can jump straight to the main content or the links. A search engine can tell the article from the menu. The page looks the same, but it is easier to understand", parts))

    # 3. display: flex
    def items(x, y, n, w, h, gap, fill="#fde68a", edge="#b45309", labels=None, heights=None):
        out = []
        for k in range(n):
            hh = heights[k] if heights else h
            out += [rect(x + k * (w + gap), y, w, hh, fill, edge, 3, rx=6), text(x + k * (w + gap) + w / 2, y + min(hh, 44) / 2 + 8, (labels or "ABCDEFG")[k], size=21, bold=True)]
        return out
    parts = [text(320, 36, "display: flex makes a row", size=26, bold=True),
             text(150, 74, "no flex", size=21, bold=True, fill=RED[1]),
             rect(30, 88, 240, 196, "#ffffff", LINE, 3, dash="8 6"),
             *[x for k in range(3) for x in (rect(46, 102 + k * 60, 208, 46, "#fde68a", "#b45309", 3, rx=6), text(150, 133 + k * 60, "ABC"[k], size=21, bold=True))],
             text(150, 308, "each box on its own line", size=18),
             text(470, 74, "display: flex", size=21, bold=True, fill=GREEN[1], mono=True),
             rect(320, 88, 300, 80, "#ffffff", GREEN[1], 4, dash="8 6"), *items(336, 104, 3, 82, 48, 12),
             text(470, 198, "flex container", size=19, bold=True, fill=GREEN[1]), text(470, 222, "the box with display: flex", size=17),
             text(470, 258, "flex items", size=19, bold=True, fill="#b45309"), text(470, 282, "its children, now in a row", size=17),
             *code_panel(20, 330, 600, 132, [[(".row", C_SEL), (" {", C_TEXT)], [("  display", CP), (": ", C_TEXT), ("flex", CV), (";", C_TEXT)], [("}", C_TEXT)]], size=22, pad=14)]
    write("html2-layout-flex.svg", svg("display flex makes a row. With no flex, the three boxes A, B and C each sit on their own line. When the parent box has display flex, the boxes sit side by side in a row. The parent box is the flex container and its children are the flex items. The rule is .row with display flex", parts))

    # 4. justify-content and gap
    parts = [text(320, 34, "justify-content spreads the row", size=26, bold=True)]
    rows = [("flex-start", [0, 92, 184]), ("center", [160, 252, 344]), ("space-between", [0, 252, 504]), ("space-around", [52, 250, 448])]
    for k, (name, xs) in enumerate(rows):
        y = 52 + k * 84
        parts += [text(24, y + 22, name, size=19, bold=True, mono=True, anchor="start", fill=PURPLE[1]),
                  rect(24, y + 30, 592, 46, "#ffffff", LINE, 2, dash="6 5")]
        parts += [x for j, xx in enumerate(xs) for x in (rect(30 + xx, y + 34, 80, 38, "#fde68a", "#b45309", 3, rx=6), text(70 + xx, y + 60, "ABC"[j], size=19, bold=True))]
    parts += [box(20, 394, 600, 72, GREEN, rx=10), text(320, 424, "gap: 20px;  puts 20px between every item", size=21, bold=True, mono=True),
              text(320, 452, "flex-start is the default", size=19)]
    write("html2-layout-justify.svg", svg("justify-content spreads the items along the row. flex-start puts them at the start, which is the default. center puts them in the middle. space-between puts the first item at the start, the last at the end and equal space between them. space-around puts equal space around each item. gap 20 pixels puts 20 pixels between every item", parts))

    # 5. align-items
    parts = [text(320, 34, "align-items: top to bottom", size=26, bold=True)]
    for k, name in enumerate(["flex-start", "center", "flex-end", "stretch"]):
        x = 20 + k * 154
        parts += [text(x + 70, 72, name, size=18, bold=True, mono=True, fill=PURPLE[1]), rect(x, 86, 140, 200, "#ffffff", LINE, 2, dash="6 5")]
        hs = [60, 110, 80]
        for j, h in enumerate(hs):
            hh = 188 if name == "stretch" else h
            yy = {"flex-start": 92, "center": 186 - hh / 2, "flex-end": 280 - hh, "stretch": 92}[name]
            parts += [rect(x + 8 + j * 44, yy, 36, hh, "#fde68a", "#b45309", 3, rx=5), text(x + 26 + j * 44, yy + 26, "ABC"[j], size=18, bold=True)]
    parts += [box(20, 310, 600, 72, BLUE, rx=10), text(320, 342, "align-items: center;  is the one used most.", size=21, bold=True, mono=True),
              text(320, 370, "It lines up a logo and links in a header.", size=19),
              box(20, 394, 600, 72, AMBER, rx=10), text(320, 426, "stretch is the default:", size=21, bold=True), text(320, 454, "every item is as tall as the tallest.", size=19)]
    write("html2-layout-align.svg", svg("align-items lines the items up from top to bottom. Three boxes of different heights. flex-start lines them up along the top, center lines up their middles, flex-end lines them up along the bottom, and stretch, the default, makes every item as tall as the row. align-items center is the one used most, for example to line up a logo and links in a header", parts))

    # 6. flex-wrap
    parts = [text(320, 34, "flex-wrap: a new line when full", size=26, bold=True),
             text(165, 72, "no wrap", size=21, bold=True, fill=RED[1]), rect(20, 86, 290, 74, "#ffffff", LINE, 3, dash="6 5")]
    parts += [x for j in range(6) for x in (rect(26 + j * 47, 94, 42, 58, "#fde68a", "#b45309", 3, rx=5), text(47 + j * 47, 130, "ABCDEF"[j], size=18, bold=True))]
    parts += [text(165, 190, "6 items squashed thin", size=18),
              text(475, 72, "flex-wrap: wrap", size=21, bold=True, fill=GREEN[1], mono=True), rect(330, 86, 290, 160, "#ffffff", LINE, 3, dash="6 5")]
    parts += [x for j in range(6) for x in (rect(342 + (j % 3) * 90, 98 + (j // 3) * 74, 82, 60, "#fde68a", "#b45309", 3, rx=5), text(383 + (j % 3) * 90, 136 + (j // 3) * 74, "ABCDEF"[j], size=20, bold=True))]
    parts += [text(475, 272, "the row is full, so D, E, F", size=18), text(475, 296, "move onto the next line", size=18),
              *code_panel(20, 318, 600, 76, [[(".cards", C_SEL), (" { ", C_TEXT), ("display", CP), (": ", C_TEXT), ("flex", CV), ("; ", C_TEXT), ("flex-wrap", CP), (": ", C_TEXT), ("wrap", CV), ("; }", C_TEXT)]], size=21, pad=14),
              box(20, 408, 600, 58, GREEN, rx=10), text(320, 444, "Try the Phone button: the cards wrap on a small screen.", size=20, bold=True)]
    write("html2-layout-wrap.svg", svg("flex-wrap. With no wrap, six items squeeze into one row and become thin. With flex-wrap wrap, the row fills up and items D, E and F move onto the next line. The rule is .cards with display flex and flex-wrap wrap. On a phone screen the cards wrap onto more lines", parts))

    # 7. A nav bar
    parts = [text(320, 34, "From a list to a nav bar", size=26, bold=True),
             text(160, 72, "1. a list", size=21, bold=True), rect(20, 86, 280, 112, "#ffffff", LINE, 3),
             *bullet_rows(64, 116, ["Home", "Blog", "About"], size=21, gap=32),
             text(480, 72, "2. list-style: none", size=21, bold=True), rect(340, 86, 280, 112, "#ffffff", LINE, 3),
             text(376, 116, "Home", size=21, anchor="start"), text(376, 148, "Blog", size=21, anchor="start"), text(376, 180, "About", size=21, anchor="start"),
             arrow("M304 142H334", width=3),
             text(320, 228, "3. display: flex", size=21, bold=True),
             rect(20, 240, 600, 50, "#1d4ed8", "#1d4ed8", 2, rx=8),
             text(110, 273, "Home", size=22, bold=True, fill="#ffffff"), text(210, 273, "Blog", size=22, bold=True, fill="#ffffff"), text(320, 273, "About", size=22, bold=True, fill="#ffffff"),
             *code_panel(20, 302, 600, 166, [[("nav ul", C_SEL), (" {", C_TEXT)], [("  list-style", CP), (": ", C_TEXT), ("none", CV), (";", C_TEXT), ("  /* 2 */", "#94a3b8")],
                                              [("  display", CP), (": ", C_TEXT), ("flex", CV), (";", C_TEXT), ("     /* 3 */", "#94a3b8")], [("  gap", CP), (": ", C_TEXT), ("16px", CV), (";", C_TEXT)],
                                              [("}", C_TEXT)]], size=20, pad=12)]
    write("html2-layout-navbar.svg", svg("From a list to a nav bar in three steps. Step 1: a list of links, Home, Blog and About, with bullets. Step 2: list-style none removes the bullets. Step 3: display flex on the list puts the links in a row, making a nav bar. The rule nav ul has list-style none, display flex and gap 16 pixels", parts))


def section_8():
    FLD = ("#ffffff", "#475569")

    def field(x, y, w, h, hint="", fill="#ffffff", edge="#475569", sw=3, size=19, color="#64748b"):
        out = [rect(x, y, w, h, fill, edge, sw, rx=6)]
        if hint:
            out.append(text(x + 10, y + h / 2 + size * 0.35, hint, size=size, anchor="start", fill=color))
        return out

    # 1. The parts of a form: boxes on the page, and what they send
    parts = [text(320, 34, "What a form sends", size=26, bold=True),
             rect(20, 52, 290, 270, "#ffffff", "#475569", 3, rx=10), text(165, 80, "<form>", size=21, bold=True, mono=True, fill=BLUE[1]),
             text(36, 116, "Name", size=19, anchor="start", bold=True), *field(36, 124, 258, 38, "Sam"),
             text(36, 196, "Age", size=19, anchor="start", bold=True), *field(36, 204, 258, 38, "13"),
             rect(36, 262, 130, 44, "#1d4ed8", "#1d4ed8", 2, rx=8), text(101, 292, "Send", size=21, bold=True, fill="#ffffff"),
             arrow("M316 187H352", width=5),
             box(358, 52, 262, 270, GREEN, rx=10), text(489, 84, "The form sends", size=21, bold=True, fill=GREEN[1]),
             text(489, 130, "name=Sam", size=24, bold=True, mono=True), text(489, 176, "age=13", size=24, bold=True, mono=True),
             text(489, 226, "name= is the box's", size=18), text(489, 250, "name attribute,", size=18), text(489, 274, "then the answer", size=18),
             *code_panel(20, 338, 600, 140, [[("<form>", C_TAG)],
                                             [("  <input ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"name\"", CV), (">", C_TAG)],
                                             [("  <input ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"age\"", CV), (">", C_TAG)],
                                             [("</form>", C_TAG)]], size=21, pad=12)]
    write("html2-form-parts.svg", svg("The parts of a form. A form tag holds two boxes, Name with the answer Sam and Age with the answer 13, and a Send button. When the form is sent it sends name equals Sam and age equals 13. The word before the equals sign is the name attribute of the box, and the word after it is the answer. A box with no name attribute sends nothing", parts))

    # 2. A label joined to its box with for and id
    parts = [text(320, 34, "A label joined to its box", size=26, bold=True),
             text(24, 100, "Your name", size=24, bold=True, anchor="start"), *field(24, 114, 300, 46, "click the words..."),
             text(24, 200, "...and the cursor jumps into the box", size=20, anchor="start", fill=GREEN[1]),
             *code_panel(20, 232, 600, 104, [[("<label ", C_TAG), ("for", CP), ("=", C_TEXT), ("\"nm\"", CV), (">Your name</label>", C_TAG)],
                                             [("<input ", C_TAG), ("id", CP), ("=", C_TEXT), ("\"nm\"", CV), (" ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"name\"", CV), (">", C_TAG)]], size=21, pad=14),
             box(20, 360, 600, 70, GREEN, rx=10), text(320, 388, "The for and the id hold the same word.", size=21, bold=True),
             text(320, 416, "That word joins the label to its box.", size=19)]
    write("html2-form-label.svg", svg("A label joined to its box. The label Your name has for equals nm, and the input box has id equals nm and name equals name. Because the two words match, clicking the label puts the cursor in the box. The for and the id hold the same word", parts))

    # 3. Input types
    rows = [("text", "a short answer", "Sam"), ("email", "must look like an address", "sam@mail.com"), ("number", "digits only, with arrows", "13"),
            ("date", "a calendar pops up", "14 / 05 / 2013"), ("password", "shows dots", "\u25cf\u25cf\u25cf\u25cf\u25cf\u25cf"), ("color", "a colour picker", ""),
            ("range", "a slider", "")]
    parts = [text(320, 34, "The type changes the box", size=26, bold=True)]
    for k, (t, say, ex) in enumerate(rows):
        y = 52 + k * 58
        parts += [text(24, y + 32, t, size=21, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(150, y + 32, say, size=18, anchor="start")]
        if t == "color":
            parts += [rect(430, y + 6, 70, 40, "#2563eb", "#475569", 3, rx=6)]
        elif t == "range":
            parts += [rect(430, y + 22, 170, 8, "#cbd5e1", "#94a3b8", 1, rx=4), f'<circle cx="520" cy="{y + 26}" r="12" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>']
        else:
            parts += field(430, y + 6, 190, 40, ex, color="#0f172a")
    parts += [box(20, 458, 600, 18, WHITE, rx=4, sw=1)] if False else []
    write("html2-form-types.svg", svg("Seven input types and what each box looks like. Type text is a short answer. Type email must look like an email address. Type number takes digits only and has arrows. Type date opens a calendar. Type password shows dots instead of letters. Type color opens a colour picker. Type range is a slider. One tag, input, makes all seven. Only the type attribute changes", parts, h=470))

    # 4. Choices: radio, checkbox, select
    def radio(x, y, on=False):
        return [f'<circle cx="{x}" cy="{y}" r="13" fill="#ffffff" stroke="#475569" stroke-width="3"/>'] + ([f'<circle cx="{x}" cy="{y}" r="7" fill="#1d4ed8"/>'] if on else [])

    def tick(x, y, on=False):
        return [rect(x - 13, y - 13, 26, 26, "#ffffff", "#475569", 3, rx=4)] + ([f'<path d="M{x - 8} {y}l6 7l11 -14" fill="none" stroke="#1d4ed8" stroke-width="4"/>'] if on else [])
    parts = [text(320, 34, "Three ways to choose", size=26, bold=True),
             box(20, 52, 190, 250, BLUE, rx=10), text(115, 82, "radio", size=22, bold=True, mono=True, fill=BLUE[1]), text(115, 106, "pick one", size=18),
             *radio(48, 150, True), text(72, 157, "Small", size=20, anchor="start"), *radio(48, 200), text(72, 207, "Medium", size=20, anchor="start"), *radio(48, 250), text(72, 257, "Large", size=20, anchor="start"),
             box(225, 52, 190, 250, GREEN, rx=10), text(320, 82, "checkbox", size=22, bold=True, mono=True, fill=GREEN[1]), text(320, 106, "tick any number", size=18),
             *tick(253, 150, True), text(277, 157, "Chess", size=20, anchor="start"), *tick(253, 200, True), text(277, 207, "Art", size=20, anchor="start"), *tick(253, 250), text(277, 257, "Music", size=20, anchor="start"),
             box(430, 52, 190, 250, PURPLE, rx=10), text(525, 82, "select", size=22, bold=True, mono=True, fill=PURPLE[1]), text(525, 106, "a drop-down list", size=18),
             *field(446, 130, 158, 42, "Class 9B  \u25be", color="#0f172a", size=19), rect(446, 172, 158, 108, "#ffffff", "#475569", 2),
             text(458, 200, "Class 9A", size=18, anchor="start"), rect(447, 210, 156, 28, "#bfdbfe", "#bfdbfe", 1), text(458, 230, "Class 9B", size=18, anchor="start"), text(458, 262, "Class 9C", size=18, anchor="start"),
             *code_panel(20, 318, 600, 146, [[("<input ", C_TAG), ("type", CP), ("=", C_TEXT), ("\"radio\"", CV), (" ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"size\"", CV), (" ", C_TAG), ("value", CP), ("=", C_TEXT), ("\"S\"", CV), (">", C_TAG)],
                                             [("<input ", C_TAG), ("type", CP), ("=", C_TEXT), ("\"checkbox\"", CV), (" ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"club\"", CV), (">", C_TAG)],
                                             [("<select ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"class\"", CV), (">", C_TAG)],
                                             [("  <option>", C_TAG), ("Class 9A", C_TEXT), ("</option>", C_TAG)],
                                             [("</select>", C_TAG)]], size=18, pad=12)]
    write("html2-form-choices.svg", svg("Three ways to choose. Radio buttons let you pick only one choice, such as Small, Medium or Large, and radio buttons with the same name belong together. Checkboxes let you tick any number of choices, such as Chess, Art and Music. A select is a drop-down list with an option tag for each choice, such as Class 9A, 9B and 9C", parts))

    # 5. Longer answers and the button
    parts = [text(320, 34, "A longer answer and a button", size=26, bold=True),
             text(24, 84, "Tell us about yourself", size=22, bold=True, anchor="start"),
             rect(24, 98, 380, 150, "#ffffff", "#475569", 3, rx=6),
             text(38, 130, "I like chess and robots.", size=20, anchor="start", fill="#0f172a"), text(38, 160, "I am in Class 9B.", size=20, anchor="start", fill="#0f172a"),
             rect(380, 224, 20, 20, "#cbd5e1", "#94a3b8", 1, rx=3),
             text(430, 128, "textarea", size=22, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(430, 156, "many lines", size=19, anchor="start"), text(430, 182, "has an end tag", size=19, anchor="start"),
             rect(24, 268, 150, 48, "#1d4ed8", "#1d4ed8", 2, rx=8), text(99, 301, "Send", size=22, bold=True, fill="#ffffff"),
             text(200, 290, "button", size=22, bold=True, mono=True, anchor="start", fill=BLUE[1]), text(200, 314, "type=\"submit\" sends the form", size=19, anchor="start"),
             *code_panel(20, 340, 600, 124, [[("<textarea ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"about\"", CV), (" ", C_TAG), ("rows", CP), ("=", C_TEXT), ("\"4\"", CV), (">", C_TAG)],
                                             [("</textarea>", C_TAG)],
                                             [("<button ", C_TAG), ("type", CP), ("=", C_TEXT), ("\"submit\"", CV), (">", C_TAG), ("Send", C_TEXT), ("</button>", C_TAG)]], size=20, pad=12)]
    write("html2-form-textarea.svg", svg("A longer answer and a button. A textarea is a big box for several lines of text. It has a start tag and an end tag, and the rows attribute sets how tall it is. A button with type submit sends the form", parts))

    # 6. Checking answers before sending
    parts = [text(320, 34, "Checking answers before sending", size=26, bold=True),
             text(24, 80, "Email", size=20, bold=True, anchor="start"), *field(24, 90, 340, 42, "you@school.com", color="#94a3b8"),
             text(384, 118, "placeholder", size=21, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(384, 142, "a grey hint", size=18, anchor="start"),
             text(24, 176, "Age (10 to 18)", size=20, bold=True, anchor="start"), *field(24, 186, 340, 42, "25", color="#0f172a", edge=RED[1]),
             text(24, 252, "\u26a0 Please select a value that is no more than 18.", size=18, anchor="start", fill=RED[1], bold=True),
             text(384, 214, "min and max", size=21, bold=True, mono=True, anchor="start", fill=PURPLE[1]),
             rect(24, 276, 130, 44, "#1d4ed8", "#1d4ed8", 2, rx=8), text(89, 306, "Send", size=21, bold=True, fill="#ffffff"),
             text(176, 306, "required: blank box = no sending", size=18, anchor="start", fill=RED[1], bold=True),
             *code_panel(20, 338, 600, 126, [[("<input ", C_TAG), ("type", CP), ("=", C_TEXT), ("\"email\"", CV), (" ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"mail\"", CV), (" ", C_TAG), ("required", CP), (">", C_TAG)],
                                             [("<input ", C_TAG), ("type", CP), ("=", C_TEXT), ("\"number\"", CV), (" ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"age\"", CV)],
                                             [("       ", C_TAG), ("min", CP), ("=", C_TEXT), ("\"10\"", CV), (" ", C_TAG), ("max", CP), ("=", C_TEXT), ("\"18\"", CV), (">", C_TAG)]], size=19, pad=12)]
    write("html2-form-validation.svg", svg("Checking answers before sending. An email box with the grey placeholder hint you at school dot com. A number box with min 10 and max 18 where the visitor typed 25, so the browser shows a warning and does not send the form. The required attribute stops the form from being sent while a box is empty. Checking answers before they are sent is called validation", parts))

    # 7. Styling: attribute selector and :focus
    parts = [text(320, 34, "Styling the boxes", size=26, bold=True),
             text(150, 76, "normal", size=21, bold=True), *field(24, 90, 250, 46, "Sam", color="#0f172a", edge="#94a3b8", sw=2),
             text(490, 76, ":focus (typing here)", size=21, bold=True, fill=GREEN[1], mono=True), *field(366, 90, 250, 46, "Sam|", color="#0f172a", edge="#1d4ed8", sw=5),
             *code_panel(20, 164, 600, 150, [[("input[type=\"text\"]", C_SEL), (" {", C_TEXT)],
                                              [("  padding", CP), (": ", C_TEXT), ("10px", CV), (";", C_TEXT)],
                                              [("  border", CP), (": ", C_TEXT), ("2px solid gray", CV), (";", C_TEXT)], [("}", C_TEXT)]], size=21, pad=12),
             *code_panel(20, 326, 600, 140, [[("input:focus", C_SEL), (" {", C_TEXT)],
                                              [("  border-color", CP), (": ", C_TEXT), ("blue", CV), (";", C_TEXT)],
                                              [("  background", CP), (": ", C_TEXT), ("#eff6ff", CV), (";", C_TEXT)], [("}", C_TEXT)]], size=21, pad=12)]
    write("html2-form-style.svg", svg("Styling form boxes. The selector input with type equals text in square brackets picks only text boxes, and gives them padding and a grey border. The selector input colon focus picks the box the visitor is typing in, so it can get a blue border and a pale blue background. On the left a normal box, on the right the box with focus", parts))


def section_9():
    def folder(x, y, w, h, label, col=AMBER, size=20):
        """A folder: a tab on top of a box, with its name inside."""
        return [f'<path d="M{x} {y + 10}v-6a4 4 0 0 1 4-4h{w * 0.35:.0f}l8 10z" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>',
                rect(x, y + 10, w, h - 10, col[0], col[1], 3, rx=6),
                text(x + w / 2, y + h / 2 + 12, label, size=size, bold=True, mono=True, fill=col[1])]

    def file_(x, y, w, label, col=BLUE, size=19, h=40):
        """A file: a page with a folded corner, and its name beside it."""
        return [f'<path d="M{x} {y}h18l8 8v{h - 8}h-26z" fill="#ffffff" stroke="{col[1]}" stroke-width="3"/>',
                f'<path d="M{x + 18} {y}v8h8" fill="none" stroke="{col[1]}" stroke-width="2"/>',
                text(x + 38, y + h / 2 + 7, label, size=size, anchor="start", bold=True, mono=True, fill=col[1])]

    def branch(x, y1, y2, ys):
        """Tree lines: a line down from (x, y1), with a short line across to each row."""
        return [f'<path d="M{x} {y1}V{y2}" stroke="{LINE}" stroke-width="3" fill="none"/>'] + \
               [f'<path d="M{x} {yy}H{x + 22}" stroke="{LINE}" stroke-width="3" fill="none"/>' for yy in ys]

    # 1. A website is a folder of files
    parts = [text(320, 34, "A website is a folder of files", size=26, bold=True),
             *folder(24, 56, 250, 56, "club-website/"),
             *branch(52, 112, 362, [150, 206, 262, 342]),
             *file_(78, 132, 0, "index.html"), *file_(78, 188, 0, "about.html"),
             *file_(78, 244, 0, "styles.css", col=PURPLE),
             *folder(78, 318, 150, 46, "images/", size=19),
             *branch(108, 364, 444, [398, 444]),
             *file_(134, 380, 0, "robot.png", col=GREEN, h=36), *file_(134, 426, 0, "logo.png", col=GREEN, h=36),
             box(330, 120, 290, 84, BLUE, rx=10), text(475, 152, "index.html", size=21, bold=True, mono=True, fill=BLUE[1]),
             text(475, 182, "the home page", size=19),
             box(330, 220, 290, 84, PURPLE, rx=10), text(475, 252, "styles.css", size=21, bold=True, mono=True, fill=PURPLE[1]),
             text(475, 282, "one stylesheet for all", size=19),
             box(330, 320, 290, 128, AMBER, rx=10), text(475, 352, "Good file names", size=21, bold=True, fill=AMBER[1]),
             text(475, 384, "small letters", size=19), text(475, 410, "no spaces", size=19), text(475, 436, "the right ending", size=19)]
    write("html2-site-folder.svg", svg("A website is a folder of files. The folder club-website holds two pages, index.html and about.html, a stylesheet called styles.css, and a folder called images that holds robot.png and logo.png. index.html is the home page. Good file names use small letters, no spaces and the right ending, such as .html, .css or .png", parts))

    # 2. One stylesheet for every page
    parts = [text(320, 34, "One stylesheet, many pages", size=26, bold=True),
             box(24, 60, 170, 110, BLUE, rx=10), text(109, 98, "index.html", size=20, bold=True, mono=True, fill=BLUE[1]), text(109, 130, "home page", size=18),
             box(235, 60, 170, 110, BLUE, rx=10), text(320, 98, "about.html", size=20, bold=True, mono=True, fill=BLUE[1]), text(320, 130, "about us", size=18),
             box(446, 60, 170, 110, BLUE, rx=10), text(531, 98, "join.html", size=20, bold=True, mono=True, fill=BLUE[1]), text(531, 130, "join the club", size=18),
             arrow("M109 172L262 226", width=4), arrow("M320 172V224", width=4), arrow("M531 172L378 226", width=4),
             box(205, 232, 230, 66, PURPLE, rx=10), text(320, 274, "styles.css", size=23, bold=True, mono=True, fill=PURPLE[1]),
             text(320, 330, "Each page links to it in its head:", size=20, bold=True),
             *code_panel(20, 346, 600, 62, [[("<link ", C_TAG), ("rel", CP), ("=", C_TEXT), ("\"stylesheet\"", CV), (" ", C_TAG), ("href", CP), ("=", C_TEXT), ("\"styles.css\"", CV), (">", C_TAG)]], size=21, pad=12),
             text(320, 446, "Change one rule, and every page changes.", size=20, fill=GREEN[1], bold=True)]
    write("html2-site-stylesheet.svg", svg("One stylesheet for many pages. Three pages, index.html, about.html and join.html, all point to one file called styles.css. Each page links to it in its head with link rel equals stylesheet href equals styles.css. Change one rule in the stylesheet, and every page changes", parts))

    # 3. Relative and absolute paths
    parts = [text(320, 34, "Relative and absolute paths", size=26, bold=True),
             box(20, 56, 600, 170, GREEN, rx=10), text(40, 90, "Relative path", size=22, bold=True, anchor="start", fill=GREEN[1]),
             text(40, 118, "starts from the page's own folder", size=19, anchor="start"),
             rect(40, 132, 560, 44, "#0b1220", "#0b1220", 1, rx=6), text(56, 161, "images/robot.png", size=21, anchor="start", mono=True, fill="#e2e8f0"),
             text(40, 208, "\u2714 works on any computer and on the web", size=19, anchor="start", bold=True, fill=GREEN[1]),
             box(20, 242, 600, 170, RED, rx=10), text(40, 276, "Absolute path", size=22, bold=True, anchor="start", fill=RED[1]),
             text(40, 304, "the whole way from the top of one computer", size=19, anchor="start"),
             rect(40, 318, 560, 44, "#0b1220", "#0b1220", 1, rx=6), text(52, 347, "C:\\Users\\Sam\\site\\images\\robot.png", size=19, anchor="start", mono=True, fill="#e2e8f0"),
             text(40, 394, "\u2718 breaks when the website is moved", size=19, anchor="start", bold=True, fill=RED[1]),
             text(320, 448, "Up one folder:", size=20, bold=True, anchor="end"), text(330, 448, "../index.html", size=20, bold=True, anchor="start", mono=True, fill=PURPLE[1])]
    write("html2-site-paths.svg", svg("Relative and absolute paths. A relative path such as images/robot.png starts from the page's own folder, so it works on any computer and on the web. An absolute path such as C colon backslash Users backslash Sam backslash site backslash images backslash robot.png gives the whole way from the top of one computer, so it breaks when the website is moved. Two dots and a slash go up one folder, as in ../index.html", parts))

    # 4. The same menu on every page
    def mini(x, title, page, here):
        b, top = browser(x, 56, 290, 250, tab=title, url=page)
        out = b + [rect(x + 8, top, 274, 46, "#1e3a8a", "#1e3a8a", 1)]
        for k, (w, label) in enumerate([("Home", 0), ("About", 1), ("Join", 2)]):
            tx = x + 50 + k * 92
            out.append(text(tx, top + 30, w, size=19, bold=True, fill="#fde68a" if label == here else "#ffffff"))
        out.append(text(x + 145, top + 104, title, size=24, bold=True))
        return out
    parts = [text(320, 34, "The same menu on every page", size=26, bold=True),
             *mini(20, "Home", "index.html", 0), *mini(330, "About us", "about.html", 1),
             *code_panel(20, 322, 600, 146, [[("<nav>", C_TAG)],
                                              [("  <a ", C_TAG), ("href", CP), ("=", C_TEXT), ("\"index.html\"", CV), (">", C_TAG), ("Home", C_TEXT), ("</a>", C_TAG)],
                                              [("  <a ", C_TAG), ("href", CP), ("=", C_TEXT), ("\"about.html\"", CV), (">", C_TAG), ("About", C_TEXT), ("</a>", C_TAG)],
                                              [("  <a ", C_TAG), ("href", CP), ("=", C_TEXT), ("\"join.html\"", CV), (">", C_TAG), ("Join", C_TEXT), ("</a>", C_TAG)],
                                              [("</nav>", C_TAG)]], size=18, pad=10)]
    write("html2-site-menu.svg", svg("The same menu on every page. Two pages of one website, the Home page index.html and the About us page about.html, both have the same navigation bar with the links Home, About and Join. The link for the page you are on is shown in yellow. The menu is a nav tag holding links with relative paths: index.html, about.html and join.html", parts))

    # 5. The cascade: which style wins
    rows = [("styles.css", "p { color: blue; }", "linked in the head", BLUE, "blue"),
            ("<style> block", "p { color: green; }", "comes after the link", GREEN, "green"),
            ("style attribute", "style=\"color: red;\"", "on the tag itself", RED, "red")]
    parts = [text(320, 34, "Which style wins?", size=26, bold=True)]
    for k, (name, code, where, col, c) in enumerate(rows):
        y = 60 + k * 96
        parts += [box(20, y, 470, 82, col, rx=10), text(36, y + 32, name, size=21, bold=True, anchor="start", mono=True, fill=col[1]),
                  text(36, y + 64, code, size=19, anchor="start", mono=True), text(476, y + 32, where, size=17, anchor="end")]
    parts += [arrow("M560 330V78", width=6), text(560, 356, "wins", size=22, bold=True, fill=RED[1]),
              text(560, 380, "over the", size=18), text(560, 402, "ones below", size=18),
              box(20, 360, 470, 100, WHITE, rx=10), text(255, 394, "<p style=\"color: red;\">Hello</p>", size=19, mono=True),
              text(255, 438, "Hello", size=28, bold=True, fill="#dc2626")]
    write("html2-site-cascade.svg", svg("Which style wins: the cascade. Three rules give a paragraph a colour. The stylesheet styles.css, linked in the head, makes it blue. A style block that comes after the link makes it green, and wins over the stylesheet. A style attribute on the tag itself makes it red, and wins over both. So the paragraph Hello is red", parts))

    # 6. An email link
    parts = [text(320, 34, "An email link", size=26, bold=True),
             *code_panel(20, 56, 600, 100, [[("<a ", C_TAG), ("href", CP), ("=", C_TEXT), ("\"mailto:club@school.com", CV)],
                                            [("   ?subject=Join%20the%20club\"", CV), (">", C_TAG), ("Email us", C_TEXT), ("</a>", C_TAG)]], size=20, pad=14),
             arrow("M320 160V196", width=5),
             box(60, 200, 520, 200, WHITE, rx=12), rect(60, 200, 520, 44, "#e2e8f0", "#475569", 3, rx=12),
             text(84, 230, "New email", size=20, bold=True, anchor="start"),
             text(84, 280, "To:", size=20, bold=True, anchor="start"), text(170, 280, "club@school.com", size=20, anchor="start", mono=True, fill=BLUE[1]),
             text(84, 324, "Subject:", size=20, bold=True, anchor="start"), text(184, 324, "Join the club", size=20, anchor="start", fill=BLUE[1]),
             rect(84, 346, 110, 40, "#1d4ed8", "#1d4ed8", 2, rx=8), text(139, 373, "Send", size=19, bold=True, fill="#ffffff"),
             text(320, 440, "%20 stands for a space in an address.", size=20, bold=True, fill=PURPLE[1])]
    write("html2-site-mailto.svg", svg("An email link. The link href equals mailto colon club at school dot com, question mark subject equals Join percent 20 the percent 20 club, with the words Email us. Clicking it opens the visitor's email app with a new email to club at school dot com, with the subject Join the club already filled in. Percent 20 stands for a space in an address", parts))

    # 7. Where a link opens
    def tabs(x, y, names, new=None):
        out = []
        for k, n in enumerate(names):
            col = GREEN if k == new else GREY_
            out += [rect(x + k * 96, y, 90, 34, col[0], col[1], 2, rx=6), text(x + k * 96 + 45, y + 23, n, size=17, bold=k == new)]
        return out
    GREY_ = ("#f1f5f9", "#475569")
    rows = [("target=\"_self\"", "the same tab (the default)", ["Club"], 0),
            ("target=\"_blank\"", "a new tab", ["Club", "News"], 1),
            ("target=\"pics\"", "one window named pics, used again", ["Club", "pics"], 1)]
    parts = [text(320, 34, "Where a link opens", size=26, bold=True)]
    for k, (code, say, names, new) in enumerate(rows):
        y = 58 + k * 106
        parts += [box(20, y, 600, 92, BLUE if k != 2 else PURPLE, rx=10),
                  text(36, y + 34, code, size=20, bold=True, anchor="start", mono=True, fill=(BLUE if k != 2 else PURPLE)[1]),
                  text(36, y + 70, say, size=18, anchor="start"), *tabs(400, y + 28, names, new)]
    parts += [*code_panel(20, 384, 600, 82, [[("<base ", C_TAG), ("target", CP), ("=", C_TEXT), ("\"_blank\"", CV), (">", C_TAG)],
                                              [("in the head: every link opens a new tab", "#94a3b8")]], size=19, pad=12)]
    write("html2-site-targets.svg", svg("Where a link opens. target equals underscore self opens the page in the same tab, which is what happens when there is no target. target equals underscore blank opens a new tab. A name such as target equals pics opens a window called pics, and every link with the same name uses that window again. A base tag in the head with target equals underscore blank makes every link on the page open a new tab", parts))


def section_10():
    def phone(x, y, w, h, label=None):
        """A phone: a dark rounded body with a white screen. Returns (parts, screen_x, screen_y, screen_w, screen_h)."""
        out = [rect(x, y, w, h, "#1e293b", "#0f172a", 3, rx=22), rect(x + 10, y + 26, w - 20, h - 52, "#ffffff", "#0f172a", 2, rx=4),
               f'<circle cx="{x + w / 2}" cy="{y + h - 13}" r="6" fill="#64748b"/>']
        return out, x + 10, y + 26, w - 20, h - 52

    # 1. Head and body
    lines = ["<!DOCTYPE html>", "<html>", "  <head>", "    <meta charset=\"utf-8\">", "    <title>Robot Club</title>", "    <link rel=\"stylesheet\"", "      href=\"styles.css\">", "  </head>",
             "  <body>", "    <h1>Robot Club</h1>", "    <p>We build robots.</p>", "  </body>", "</html>"]
    size, pad, lh = 17, 14, 17 * 1.45
    top = 56
    def rows(a, b):   # the y range of code lines a..b (0-based)
        return top + pad + a * lh + 3, (b - a + 1) * lh
    hy, hh = rows(2, 7)
    by, bh = rows(8, 11)
    b, btop = browser(372, 56, 250, 214, tab="Robot Club", url="index.html")
    parts = [text(320, 34, "The head and the body", size=26, bold=True),
             *code_panel(20, top, 336, 13 * lh + 2 * pad, lines, size=size, pad=pad),
             f'<rect x="20" y="{hy:.1f}" width="336" height="{hh:.1f}" fill="{AMBER[1]}" opacity="0.30"/>',
             f'<rect x="20" y="{by:.1f}" width="336" height="{bh:.1f}" fill="{BLUE[1]}" opacity="0.38"/>',
             *b, text(497, btop + 56, "Robot Club", size=28, bold=True), text(497, btop + 96, "We build robots.", size=19),
             text(497, 296, "The title shows in the tab", size=18, fill=AMBER[1], bold=True),
             box(372, 312, 250, 66, AMBER, rx=10), text(497, 340, "head", size=22, bold=True, mono=True, fill=AMBER[1]), text(497, 366, "information about the page", size=17),
             box(372, 392, 250, 66, BLUE, rx=10), text(497, 420, "body", size=22, bold=True, mono=True, fill=BLUE[1]), text(497, 446, "what the visitor sees", size=17)]
    write("html2-head-parts.svg", svg("The head and the body of a page. The head holds the meta charset tag, the title Robot Club, and the link to styles.css. It holds information about the page and is not drawn on the page, although the title shows in the browser tab. The body holds the heading Robot Club and the paragraph We build robots, which are the things the visitor sees on the page", parts))

    # 2. A search result built from the head
    parts = [text(320, 34, "How a search result is made", size=26, bold=True),
             box(20, 56, 600, 168, WHITE, rx=12),
             text(40, 94, "www.robotclub.example", size=17, anchor="start", fill="#475569"),
             text(40, 132, "Robot Club - Build and Program Robots", size=26, anchor="start", bold=True, fill="#1d4ed8"),
             text(40, 168, "A friendly after-school club where you build", size=19, anchor="start"),
             text(40, 194, "and program your own robots. Join us on Mondays.", size=19, anchor="start"),
             arrow("M200 226V258", width=5), arrow("M440 226V258", width=5),
             text(120, 252, "title", size=19, bold=True, fill=BLUE[1]), text(520, 252, "description", size=19, bold=True, fill=GREEN[1]),
             *code_panel(20, 270, 600, 134, [[("<title>", C_TAG), ("Robot Club - Build and Program Robots", C_TEXT), ("</title>", C_TAG)],
                                              [("<meta ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"description\"", CV)],
                                              [("      content", CP), ("=", C_TEXT), ("\"A friendly after-school club where", CV)],
                                              [("      you build and program your own robots.\"", CV), (">", C_TAG)]], size=17, pad=14),
             text(320, 440, "A search engine may show these two lines of your head.", size=19, bold=True, fill=GREEN[1]),
             text(320, 466, "It can choose other words if they fit the search better.", size=17)]
    write("html2-head-search.svg", svg("How a search result is made from the head. A search result shows a title, Robot Club - Build and Program Robots, in blue, and a short description under it. The title comes from the title tag and the description comes from the meta tag with name description. A search engine may show these two lines of your head, or may choose other words if they fit the search better", parts))

    # 3. The viewport
    p1, sx, sy, sw_, sh = phone(40, 56, 200, 300)
    p2, tx, ty, tw, th = phone(400, 56, 200, 300)
    def tiny_page(x, y, w):   # a wide page shrunk: tiny text lines
        out = [rect(x, y, w, 16, "#1e3a8a", "#1e3a8a", 1)]
        for k in range(9):
            out.append(rect(x + 6, y + 30 + k * 14, w - 12 if k % 3 else (w - 12) * 0.6, 5, "#94a3b8", "#94a3b8", 1))
        return out
    parts = [text(320, 34, "The viewport tag", size=26, bold=True),
             text(140, 380, "No viewport tag", size=21, bold=True, fill=RED[1]), text(140, 406, "wide page, tiny text", size=18),
             text(500, 380, "With a viewport tag", size=21, bold=True, fill=GREEN[1]), text(500, 406, "page fits the screen", size=18),
             *p1, *tiny_page(sx, sy, sw_), *p2,
             rect(tx, ty, tw, 30, "#1e3a8a", "#1e3a8a", 1), text(tx + tw / 2, ty + 21, "Robot Club", size=17, bold=True, fill="#ffffff"),
             text(tx + 12, ty + 70, "We build", size=24, bold=True, anchor="start"), text(tx + 12, ty + 100, "robots.", size=24, bold=True, anchor="start"),
             rect(tx + 12, ty + 128, tw - 24, 8, "#94a3b8", "#94a3b8", 1), rect(tx + 12, ty + 148, tw - 24, 8, "#94a3b8", "#94a3b8", 1), rect(tx + 12, ty + 168, (tw - 24) * 0.7, 8, "#94a3b8", "#94a3b8", 1),
             rect(tx + 12, ty + 190, tw - 24, 46, "#dbeafe", BLUE[1], 2, rx=6),
             arrow("M262 206H378", width=6), text(320, 186, "add", size=20, bold=True), text(320, 238, "the tag", size=20, bold=True),
             *code_panel(20, 420, 600, 80, [[("<meta ", C_TAG), ("name", CP), ("=", C_TEXT), ("\"viewport\"", CV)],
                                             [("      content", CP), ("=", C_TEXT), ("\"width=device-width, initial-scale=1\">", CV)]], size=18, pad=10)]
    write("html2-head-viewport.svg", svg("The viewport tag. Without a viewport tag, a phone draws the page as if the screen were wide and then shrinks it, so the text is tiny. With the tag meta name viewport content width equals device-width, initial-scale equals 1, the page is drawn as wide as the phone screen, so the text is a normal size and fits", parts, h=520))

    # 4. Media queries
    def block(x, y, w, h, label):
        return [rect(x, y, w, h, "#dbeafe", BLUE[1], 2, rx=6), text(x + w / 2, y + h / 2 + 6, label, size=17, bold=True, fill=BLUE[1])]
    parts = [text(320, 34, "A media query changes the layout", size=26, bold=True)]
    b, bt = browser(20, 56, 380, 190, tab="Wide screen", url="index.html")
    parts += [*b, *block(34, bt + 14, 110, 70, "card 1"), *block(154, bt + 14, 110, 70, "card 2"), *block(274, bt + 14, 110, 70, "card 3"),
              text(210, 274, "Wide: cards in a row", size=19, bold=True)]
    p, sx, sy, sw_, sh = phone(450, 56, 130, 220)
    parts += [*p, *block(sx + 8, sy + 8, sw_ - 16, 38, "card 1"), *block(sx + 8, sy + 52, sw_ - 16, 38, "card 2"), *block(sx + 8, sy + 96, sw_ - 16, 38, "card 3"),
              text(515, 298, "Phone: in a column", size=19, bold=True)]
    parts += [*code_panel(20, 314, 600, 150, [[(".cards ", C_TAG), ("{ ", C_TEXT), ("display", CP), (": ", C_TEXT), ("flex", CV), ("; }", C_TEXT)],
                                               [("@media ", "#c4b5fd"), ("(max-width: 600px) ", CV), ("{", C_TEXT)],
                                               [("  .cards ", C_TAG), ("{ ", C_TEXT), ("flex-direction", CP), (": ", C_TEXT), ("column", CV), ("; }", C_TEXT)],
                                               [("}", C_TEXT)],
                                               [("Only works on screens 600px wide or narrower.", "#94a3b8")]], size=18, pad=12)]
    write("html2-head-media.svg", svg("A media query changes the layout. On a wide screen three cards sit in a row because the cards box uses display flex. On a phone the three cards sit in a column. The change comes from a media query, at media max-width 600px, which holds a rule that sets flex-direction to column. The rule inside only works on screens 600 pixels wide or narrower", parts))

    # 5. Pictures that shrink
    p1, sx, sy, sw_, sh = phone(40, 56, 200, 290)
    p2, tx, ty, tw, th = phone(400, 56, 200, 290)
    parts = [text(320, 34, "Pictures that fit the screen", size=26, bold=True), *p1,
             rect(sx, sy + 20, sw_, 110, "#fde68a", AMBER[1], 3), text(sx + 70, sy + 82, "600px wide", size=20, bold=True),
             text(sx + sw_ - 14, sy + 86, "\u203a\u203a", size=34, bold=True, fill=RED[1]),
             text(sx + sw_ / 2, sy + 168, "cut off: the page", size=17, fill=RED[1], bold=True), text(sx + sw_ / 2, sy + 190, "scrolls sideways", size=17, fill=RED[1], bold=True),
             *p2, rect(tx + 8, ty + 20, tw - 16, 76, "#fde68a", AMBER[1], 3), text(tx + tw / 2, ty + 66, "fits", size=22, bold=True),
             text(tx + tw / 2, ty + 138, "shrunk to fit", size=17, fill=GREEN[1], bold=True),
             text(140, 378, "Fixed width", size=21, bold=True, fill=RED[1]), text(500, 378, "max-width: 100%", size=21, bold=True, fill=GREEN[1]),
             *code_panel(20, 392, 600, 86, [[("img ", C_TAG), ("{ ", C_TEXT), ("max-width", CP), (": ", C_TEXT), ("100%", CV), ("; ", C_TEXT), ("height", CP), (": ", C_TEXT), ("auto", CV), ("; }", C_TEXT)],
                                              [("never wider than its box, and the right shape", "#94a3b8")]], size=19, pad=12),
             arrow("M262 200H378", width=6)]
    write("html2-head-pictures.svg", svg("Pictures that fit the screen. A picture with a fixed width of 600 pixels is wider than a phone screen, so it is cut off and the page scrolls sideways. With the rule img max-width 100 percent and height auto, the picture shrinks to fit the width of the screen and keeps its shape", parts))

    # 6. Three layers
    def layer(y, col, name, job, code):
        return [box(20, y, 600, 112, col, rx=12), text(40, y + 34, name, size=23, bold=True, anchor="start", fill=col[1]), text(40, y + 62, job, size=19, anchor="start"),
                rect(40, y + 74, 560, 28, CODE_BG, CODE_BG, 1, rx=5), text(52, y + 94, code, size=16, anchor="start", mono=True, fill="#e2e8f0")]
    parts = [text(320, 34, "Three layers of a web page", size=26, bold=True),
             *layer(56, BLUE, "HTML = content", "the words, pictures and links", "<button id=\"hello\">Say hello</button>"),
             *layer(184, PURPLE, "CSS = presentation", "how the page looks", "button { background: navy; color: white; }"),
             *layer(312, GREEN, "JavaScript = behaviour", "what the page does", "hello.addEventListener(\"click\", sayHello);"),
             text(320, 456, "Keep each layer in its own place.", size=20, bold=True)]
    write("html2-head-layers.svg", svg("Three layers of a web page. HTML is the content: the words, pictures and links, such as a button. CSS is the presentation: how the page looks, such as a navy button with white text. JavaScript is the behaviour: what the page does, such as showing a message when the button is clicked. Keep each layer in its own place", parts))


def section_11():
    # 1. Site map of a three-page website
    def page_box(x, y, name, file, col):
        return [box(x, y, 200, 76, col, rx=10), text(x + 100, y + 34, name, size=26, bold=True), text(x + 100, y + 62, file, size=19, mono=True)]
    parts = [text(320, 34, "A site map", size=26, bold=True),
             *page_box(220, 56, "Home", "index.html", BLUE), *page_box(40, 216, "Events", "events.html", GREEN), *page_box(400, 216, "Join", "join.html", AMBER),
             arrow("M250 134L150 212"), arrow("M130 212L230 134"), arrow("M390 134L490 212"), arrow("M510 212L410 134"),
             arrow("M244 244H396"), arrow("M396 264H244"),
             box(220, 372, 200, 60, GREY, rx=10), text(320, 410, "styles.css", size=24, bold=True, mono=True),
             arrow("M220 402H14V96H216", color="#64748b", width=3),
             text(320, 462, "Every page links to the other two and to one stylesheet.", size=19)]
    write("html2-final-sitemap.svg", svg("A site map of a three-page website. The Home page, index.html, is at the top. The Events page, events.html, and the Join page, join.html, are below it. Arrows run both ways between Home and Events, between Home and Join, and between Events and Join, so every page links to the other two. A grey box at the bottom, styles.css, is the one stylesheet that all three pages use", parts))

    # 2. Wireframes: desktop and phone
    def blk(x, y, w, h, name, col):
        return [box(x, y, w, h, col, rx=6, sw=2), text(x + w / 2, y + h / 2 + 7, name, size=20, bold=True)]
    parts = [text(320, 34, "A wireframe", size=26, bold=True),
             rect(20, 56, 380, 340, WHITE[0], LINE, 3, rx=8),
             *blk(32, 68, 356, 54, "header", AMBER), *blk(32, 130, 356, 40, "nav", PURPLE),
             *blk(32, 178, 232, 160, "main", BLUE), *blk(272, 178, 116, 160, "aside", GREEN), *blk(32, 346, 356, 40, "footer", GREY),
             text(210, 424, "Desktop", size=21, bold=True),
             rect(450, 56, 150, 340, WHITE[0], LINE, 3, rx=14),
             *blk(460, 68, 130, 40, "header", AMBER), *blk(460, 114, 130, 56, "nav", PURPLE), *blk(460, 176, 130, 112, "main", BLUE),
             *blk(460, 294, 130, 46, "aside", GREEN), *blk(460, 346, 130, 40, "footer", GREY),
             text(525, 424, "Phone", size=21, bold=True),
             text(320, 464, "Draw the boxes first. Then write the code.", size=19)]
    write("html2-final-wireframe.svg", svg("A wireframe of a page, drawn before any code. On the left, the desktop layout is boxes labelled header, nav, main and aside side by side, and footer. On the right, the phone layout has the same boxes stacked one under another in a narrow column, with the aside under the main part", parts))

    # 3. Colour palette and contrast
    sw = [("#1e3a8a", "navy", "#ffffff"), ("#ffffff", "white", INK), ("#f97316", "orange", INK), ("#dbeafe", "light blue", INK)]
    parts = [text(320, 34, "A colour palette", size=26, bold=True)]
    for k, (c, n, tc) in enumerate(sw):
        x = 20 + k * 150
        parts += [rect(x, 56, 130, 110, c, INK, 3, rx=10), text(x + 65, 100, n, size=22, bold=True, fill=tc), text(x + 65, 130, c, size=18, mono=True, fill=tc)]
    parts += [text(320, 214, "Contrast: can you read it?", size=24, bold=True),
              rect(20, 234, 290, 120, "#ffffff", INK, 3, rx=10), text(165, 288, "Easy to read", size=28, bold=True, fill="#1e3a8a"), text(165, 328, "navy on white", size=19),
              rect(330, 234, 290, 120, "#ffffff", INK, 3, rx=10), text(475, 288, "Hard to read", size=28, bold=True, fill="#cbd5e1"), text(475, 328, "pale grey on white", size=19),
              box(20, 376, 290, 50, GREEN, rx=10), text(165, 409, "Good contrast", size=21, bold=True, fill=GREEN[1]),
              box(330, 376, 290, 50, RED, rx=10), text(475, 409, "Poor contrast", size=21, bold=True, fill=RED[1]),
              text(320, 462, "Pick 3 or 4 colours and use them on every page.", size=19)]
    write("html2-final-palette.svg", svg("A colour palette and contrast. Four swatches: navy, white, orange and light blue, each with its code. Below, two boxes compare contrast. Navy text on a white background is easy to read and has good contrast. Pale grey text on a white background is hard to read and has poor contrast", parts))

    # 4. The page template
    def row(x, y, w, name, col):
        return [box(x, y, w, 40, col, rx=8, sw=2), text(x + w / 2, y + 27, name, size=18, bold=True)]
    hx, bx = 20, 340
    parts = [text(320, 34, "A page template", size=26, bold=True),
             box(hx, 56, 290, 350, AMBER, rx=12), text(hx + 145, 90, "head", size=26, bold=True, mono=True, fill=AMBER[1]),
             *row(hx + 14, 108, 262, "charset utf-8", WHITE), *row(hx + 14, 156, 262, "viewport", WHITE), *row(hx + 14, 204, 262, "title", WHITE),
             *row(hx + 14, 252, 262, "description", WHITE), *row(hx + 14, 300, 262, "link to styles.css", WHITE),
             text(hx + 145, 372, "the same on every page", size=18, fill=AMBER[1], bold=True),
             box(bx, 56, 280, 350, BLUE, rx=12), text(bx + 140, 90, "body", size=26, bold=True, mono=True, fill=BLUE[1]),
             *row(bx + 14, 108, 252, "header", WHITE), *row(bx + 14, 156, 252, "nav", WHITE), *row(bx + 14, 204, 252, "main", WHITE),
             *row(bx + 14, 252, 252, "footer", WHITE),
             text(bx + 140, 322, "the same menu", size=18, fill=BLUE[1], bold=True), text(bx + 140, 346, "on every page", size=18, fill=BLUE[1], bold=True),
             text(320, 452, "Copy the template, then change the title and the main part.", size=19)]
    write("html2-final-template.svg", svg("A page template. The head holds five lines that are the same on every page: the charset utf-8, the viewport, a title, a description and the link to styles.css. The body holds a header, a nav menu, a main part and a footer. The menu is the same on every page, and the title and the main part change", parts))

    # 5. Test checklist
    items = ["Every link goes to the right page", "Every path is relative", "The page fits Phone, Tablet and Desktop", "The spelling is right", "Every picture has alt text", "The headings are in order"]
    parts = [text(320, 34, "Test checklist", size=26, bold=True)]
    for k, it in enumerate(items):
        y = 62 + k * 58
        parts += [rect(30, y, 40, 40, GREEN[0], GREEN[1], 3, rx=6), f'<path d="M39 {y + 21}L48 {y + 31}L63 {y + 9}" fill="none" stroke="{GREEN[1]}" stroke-width="6"/>',
                  text(88, y + 28, it, size=22, anchor="start")]
    parts += [box(30, 420, 580, 44, AMBER, rx=10), text(320, 450, "Fix one mistake. Then test again.", size=22, bold=True, fill=AMBER[1])]
    write("html2-final-checklist.svg", svg("A test checklist with six ticked boxes: every link goes to the right page, every path is relative, the page fits Phone, Tablet and Desktop, the spelling is right, every picture has alt text, and the headings are in order. A note at the bottom says to fix one mistake and then test again", parts))

    # 6. Going online
    b, btop = browser(402, 150, 230, 170, tab="Space Club", url="www.spaceclub.example")
    parts = [text(320, 34, "Putting a website online", size=26, bold=True),
             box(20, 150, 130, 150, AMBER, rx=12), text(85, 182, "my-website", size=19, bold=True, mono=True),
             text(85, 214, "index.html", size=18, mono=True), text(85, 240, "events.html", size=18, mono=True), text(85, 266, "styles.css", size=18, mono=True),
             arrow("M154 225H212"), text(183, 205, "upload", size=18, bold=True, fill=AMBER[1]),
             box(216, 130, 130, 190, BLUE, rx=12), text(281, 172, "web host", size=24, bold=True, fill=BLUE[1]),
             text(281, 206, "keeps your", size=18), text(281, 228, "files safe and", size=18), text(281, 250, "ready to send", size=18),
             arrow("M398 225H350"), text(374, 205, "visit", size=18, bold=True, fill=GREEN[1]),
             *b, text(517, btop + 40, "Space Club", size=22, bold=True), text(517, btop + 72, "Welcome!", size=18),
             text(630, 112, "domain name", size=20, bold=True, fill=GREEN[1], anchor="end"), arrow("M600 122V196", color=GREEN[1], width=3),
             text(320, 400, "1. Upload your files to a web host.", size=21),
             text(320, 432, "2. Visitors type your domain name.", size=21)]
    write("html2-final-online.svg", svg("Putting a website online. A folder called my-website holds index.html, events.html and styles.css. An arrow labelled upload carries the files to a web host, a computer that keeps the files ready to send. An arrow labelled visit goes from a browser showing the address www.spaceclub.example, which is the domain name, to the web host, and the page Space Club appears", parts))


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
    section_10()
    section_11()
