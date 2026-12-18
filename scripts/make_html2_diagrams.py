"""Draws the SVG diagrams for HTML Course 2 into images/html-course-2/.

Run:  python3 scripts/make_html2_diagrams.py
Same look and helpers as HTML Course 1 (scripts/make_html_diagrams.py): white background, Arial text, thick lines, 640 wide,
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


if __name__ == "__main__":
    section_1()
