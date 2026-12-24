"""Draws the SVG diagrams for Markdown Basic into images/markdown-course/. Run: python3 scripts/make_md_diagrams.py
Same look and helpers as the HTML and JavaScript courses: white background, Arial, 640 x 480, text 18px or larger. The alt text and
the <title> come from ALT in the section script. Add a function for each new section. New file names only (browser cache)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, C_TEXT, svg, text, box, arrow, code_panel   # noqa: E402
from make_md_section1 import ALT   # noqa: E402
from make_md_section2 import ALT as ALT2   # noqa: E402
from make_md_section3 import ALT as ALT3   # noqa: E402
from make_md_section4 import ALT as ALT4   # noqa: E402
from make_md_section5 import ALT as ALT5   # noqa: E402
from make_md_section6 import ALT as ALT6   # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "markdown-course"
OUT.mkdir(parents=True, exist_ok=True)
MARK = "#fcd34d"   # a mark such as # in a dark code box
PAPER = ("#ffffff", "#94a3b8")


def write(name, title, parts):
    (OUT / f"{name}.svg").write_text(svg(title, parts), encoding="utf-8")
    print("wrote", name)


def m(mark, words=""):
    """One code line: the mark in yellow, then the words in white."""
    return [(mark, MARK), (words, C_TEXT)]


def head(s):
    return text(320, 40, s, size=26, bold=True)


def tick(x, y):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="{GREEN[1]}"/><path d="M{x - 7} {y}l5 6l9-11" fill="none" stroke="#ffffff" stroke-width="4"/>'


def cross(x, y):
    return f'<circle cx="{x}" cy="{y}" r="15" fill="{RED[1]}"/><path d="M{x - 6} {y - 6}l12 12M{x + 6} {y - 6}l-12 12" stroke="#ffffff" stroke-width="4"/>'


def section_1():
    # 1. Text, Markdown, page
    write("md-text-to-page", ALT["page"], [
        head("From plain text to a page"),
        text(150, 92, "1. You type", size=22, bold=True, fill=BLUE[1]),
        *code_panel(20, 108, 260, 150, [m("#", " My Page"), "", m("", "I like cats.")], size=24, pad=18),
        text(150, 288, "plain text with a mark", size=20, fill=LINE),
        arrow("M290 184H344", width=5),
        text(490, 92, "3. The finished page", size=22, bold=True, fill=GREEN[1]),
        box(360, 108, 260, 150, PAPER, rx=8),
        text(380, 162, "My Page", size=34, bold=True, anchor="start"), text(380, 214, "I like cats.", size=22, anchor="start"),
        text(490, 288, "the # does not show", size=20, fill=LINE),
        box(120, 330, 400, 110, PURPLE), text(320, 374, "2. Markdown reads the marks", size=22, bold=True, fill=PURPLE[1]),
        text(320, 412, "# and a space means: make a heading", size=20),
        arrow("M317 326V196", color=PURPLE[1], width=3)])

    # 2. Six levels
    sizes = [40, 34, 29, 25, 21, 18]
    parts = [head("Six heading levels"), text(150, 80, "You type", size=20, bold=True, fill=LINE), text(470, 80, "The page shows", size=20, bold=True, fill=LINE)]
    for k, size in enumerate(sizes):
        y = 94 + k * 56
        parts += code_panel(30, y, 240, 46, [m("#" * (k + 1), f" Level {k + 1}")], size=21, pad=9)
        parts += [arrow(f"M280 {y + 23}H326", width=4), text(350, y + 23 + size * .35, f"Level {k + 1}", size=size, bold=True, anchor="start")]
    parts.append(text(320, 462, "More # signs make a smaller heading.", size=21, bold=True, fill=PURPLE[1]))
    write("md-heading-levels", ALT["levels"], parts)

    # 3. The space after #  (letters are placed one by one, so the space is marked exactly)
    def letters(x, y, s, size=30):
        cw = size * .6
        return f'<text y="{y}" font-size="{size}" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{C_TEXT}">' + "".join(
            f'<tspan x="{x + i * cw:.1f}"{" fill=" + chr(34) + MARK + chr(34) if ch == "#" else ""}>{ch}</tspan>' for i, ch in enumerate(s) if ch != " ") + "</text>"
    parts = [head("Leave a space after the #")]
    for x, col, sign, label, s in ((20, GREEN, tick, "With a space", "# My Page"), (330, RED, cross, "No space", "#My Page")):
        parts += [box(x, 64, 290, 340, col), sign(x + 34, 98), text(x + 60, 106, label, size=23, bold=True, anchor="start", fill=col[1]),
                  f'<rect x="{x + 20}" y="132" width="250" height="74" rx="8" fill="#0b1220"/>', letters(x + 42, 180, s),
                  arrow(f"M{x + 145} 216V252", width=5), box(x + 20, 264, 250, 110, PAPER, rx=8)]
    parts += [f'<rect x="80" y="150" width="18" height="40" rx="3" fill="none" stroke="#86efac" stroke-width="3"/>',
              text(60, 334, "My Page", size=36, bold=True, anchor="start"), text(370, 328, "#My Page", size=22, anchor="start"),
              text(320, 446, "A # on the page? Look for a missing space.", size=22, bold=True, fill=PURPLE[1])]
    write("md-heading-space", ALT["space"], parts)

    # 4. Outline
    parts = [head("Title, sections, sub-sections"), box(20, 62, 600, 396, BLUE), text(44, 104, "# My Page", size=26, bold=True, mono=True, anchor="start"),
             text(596, 104, "title", size=21, anchor="end", fill=BLUE[1], bold=True),
             box(44, 122, 552, 218, AMBER), text(66, 162, "## My hobbies", size=24, bold=True, mono=True, anchor="start"),
             text(574, 162, "section", size=21, anchor="end", fill=AMBER[1], bold=True)]
    for y, s in ((178, "### Football"), (256, "### Drawing")):
        parts += [box(70, y, 500, 66, GREEN), text(92, y + 41, s, size=22, bold=True, mono=True, anchor="start"),
                  text(550, y + 41, "sub-section", size=21, anchor="end", fill=GREEN[1], bold=True)]
    parts += [box(44, 358, 552, 80, AMBER), text(66, 406, "## My pets", size=24, bold=True, mono=True, anchor="start"),
              text(574, 406, "section", size=21, anchor="end", fill=AMBER[1], bold=True)]
    write("md-heading-outline", ALT["outline"], parts)

    # 5. Do not jump
    parts = [head("Go down one level at a time")]
    for x, col, sign, label, rows in ((20, RED, cross, "Jumps a level", [("# My Town", 0), None, ("#### Shops", 0)]),
                                      (330, GREEN, tick, "One at a time", [("# My Town", 0), ("## Shops", 22), ("### Bakery", 44)])):
        parts += [box(x, 64, 290, 340, col), sign(x + 34, 98), text(x + 60, 106, label, size=23, bold=True, anchor="start", fill=col[1])]
        for k, row in enumerate(rows):
            y = 132 + k * 88
            if row:
                parts += [*code_panel(x + 18 + row[1], y, 254 - row[1], 54, [m(row[0].split(" ", 1)[0], " " + row[0].split(" ", 1)[1])], size=22, pad=12)]
            else:
                parts += [f'<rect x="{x + 18}" y="{y}" width="254" height="54" rx="8" fill="#ffffff" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="9 7"/>',
                          text(x + 145, y + 35, "## is missing", size=20, bold=True, fill=RED[1])]
    parts.append(text(320, 446, "First #, then ##, then ###.", size=23, bold=True, fill=PURPLE[1]))
    write("md-heading-skip", ALT["skip"], parts)

    # 6. Blank line or one Enter
    parts = [head("Leave a blank line")]
    for x, col, label, lines in ((20, GREEN, "Enter twice", ["I like cats.", None, "I like dogs."]), (330, AMBER, "Enter once", ["I like cats.", "I like dogs."])):
        parts += [box(x, 64, 290, 350, col), text(x + 145, 100, label, size=24, bold=True, fill=col[1]),
                  f'<rect x="{x + 18}" y="116" width="254" height="124" rx="8" fill="#0b1220"/>']
        for k, l in enumerate(lines):
            y = 150 + k * 34
            if l:
                parts.append(text(x + 36, y, l, size=22, mono=True, anchor="start", fill=C_TEXT))
            else:
                parts += [f'<rect x="{x + 32}" y="{y - 22}" width="226" height="30" rx="4" fill="#14532d" stroke="#86efac" stroke-width="2"/>',
                          text(x + 145, y, "blank line", size=18, fill="#dcfce7")]
        parts += [arrow(f"M{x + 145} 248V274", width=5), box(x + 18, 286, 254, 108, PAPER, rx=8)]
    parts += [text(56, 326, "I like cats.", size=21, anchor="start"), text(56, 374, "I like dogs.", size=21, anchor="start"),
              text(475, 346, "I like cats. I like dogs.", size=20),
              text(165, 450, "Two paragraphs", size=22, bold=True, fill=GREEN[1]), text(475, 450, "One paragraph", size=22, bold=True, fill=AMBER[1])]
    write("md-blank-line", ALT["blank"], parts)

    # 7. Line break with a backslash
    write("md-line-break", ALT["break"], [
        head("A new line, with no gap"),
        text(165, 100, "You type", size=22, bold=True, fill=BLUE[1]),
        *code_panel(20, 116, 290, 116, [[("12 Sun Lane", C_TEXT), ("\\", MARK)], m("", "Oakby")], size=26, pad=18),
        arrow("M322 174H366", width=5),
        text(500, 100, "The page shows", size=22, bold=True, fill=GREEN[1]),
        box(380, 116, 240, 116, PAPER, rx=8), text(404, 166, "12 Sun Lane", size=25, anchor="start"), text(404, 202, "Oakby", size=25, anchor="start"),
        box(20, 290, 290, 150, AMBER), text(165, 332, "\\", size=36, bold=True, mono=True, fill=AMBER[1]),
        text(165, 374, "The backslash goes at", size=20), text(165, 402, "the very end of the line.", size=20),
        arrow("M225 286V186", color=AMBER[1], width=3),
        box(330, 290, 290, 150, GREEN), text(475, 336, "Same paragraph", size=22, bold=True, fill=GREEN[1]),
        text(475, 374, "The lines stay close", size=20), text(475, 402, "together, with no gap.", size=20)])

    # 8. Backslash or two spaces (the dots sit in the two places after "Lane")
    size, cw = 26, 26 * .6
    dots = "".join(f'<circle cx="{38 + (11.5 + k) * cw:.1f}" cy="288" r="5" fill="#fb923c"/>' for k in range(2))
    row = lambda y, s: "".join(f'<text x="{38 + i * cw:.1f}" y="{y}" font-size="{size}" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{MARK if ch == chr(92) else C_TEXT}">{ch}</text>' for i, ch in enumerate(s) if ch != " ")
    write("md-two-spaces", ALT["spaces"], [
        head("Two ways to make a line break"),
        text(165, 90, "1. A backslash", size=22, bold=True, fill=BLUE[1]),
        '<rect x="20" y="104" width="290" height="104" rx="8" fill="#0b1220"/>', row(148, "12 Sun Lane\\"), row(186, "Oakby"),
        text(165, 238, "2. Two spaces", size=22, bold=True, fill=BLUE[1]),
        '<rect x="20" y="252" width="290" height="104" rx="8" fill="#0b1220"/>', dots, row(296, "12 Sun Lane"), row(334, "Oakby"),
        arrow("M322 156H352V232H384", width=4), arrow("M322 304H352V244H384", width=4),
        text(510, 160, "The same page", size=22, bold=True, fill=GREEN[1]),
        box(396, 178, 226, 116, PAPER, rx=8), text(418, 228, "12 Sun Lane", size=25, anchor="start"), text(418, 264, "Oakby", size=25, anchor="start"),
        box(20, 384, 600, 74, AMBER), text(320, 414, "You cannot see spaces, so \\ is easier to check.", size=20, bold=True),
        text(320, 443, "Press Show spaces to see each one as a dot.", size=20)])

    # 9. Project plan
    parts = [head("Plan: All about me"), box(20, 60, 600, 402, PAPER), text(44, 104, "# All about me", size=26, bold=True, mono=True, anchor="start", fill=BLUE[1]),
             text(596, 104, "title", size=20, anchor="end", fill=LINE)]
    for y, h, col, s, notes in ((120, 88, AMBER, "## About me", ["Two paragraphs, with a blank line between them"]),
                                (218, 108, GREEN, "## My hobbies", None), (336, 112, PURPLE, "## My favourite places", ["A made-up address on three lines,", "with \\ at the end of the first two"])):
        parts += [box(40, y, 560, h, col), text(60, y + 36, s, size=23, bold=True, mono=True, anchor="start", fill=col[1])]
        for k, n in enumerate(notes or []):
            parts.append(text(60, y + 66 + k * 27, n, size=20, anchor="start"))
    parts += [box(84, 264, 496, 50, PAPER, rx=8), text(102, 297, "### Chess", size=22, bold=True, mono=True, anchor="start"), text(562, 297, "sub-section", size=20, anchor="end", fill=LINE)]
    write("md-project-plan", ALT["plan"], parts)


def dark(x, y, w, rows, size=24, gap=36, pad=20, lit=()):
    """A dark code box on an exact letter grid. rows: strings; {x} shows x as a mark (yellow). lit: (row, column, columns, colour) boxes
    around letters or spaces."""
    cw, h = size * .6, len(rows) * gap + 22
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#0b1220"/>']
    for r, c, n, col in lit:
        out.append(f'<rect x="{x + pad + c * cw:.1f}" y="{y + 11 + r * gap + 2}" width="{n * cw - 2:.1f}" height="{gap - 4}" rx="3" fill="none" stroke="{col}" stroke-width="3"/>')
    for r, row in enumerate(rows):
        c, on, base = 0, False, y + 11 + r * gap + gap / 2 + size * .34
        for ch in row:
            if ch in "{}":
                on = ch == "{"
                continue
            if ch != " ":
                esc = {"&": "&amp;", "<": "&lt;", ">": "&gt;"}.get(ch, ch)
                out.append(f'<text x="{x + pad + c * cw:.1f}" y="{base:.1f}" font-size="{size}" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{MARK if on else C_TEXT}">{esc}</text>')
            c += 1
    return out


def dot(x, y, words, size=23, ring=False):
    """A bullet and its words, as on the page."""
    shape = f'<circle cx="{x}" cy="{y - size * .32:.1f}" r="5" ' + (f'fill="none" stroke="{INK}" stroke-width="2"/>' if ring else f'fill="{INK}"/>')
    return [shape, text(x + 16, y, words, size=size, anchor="start")]


def rich(x, y, words, size, bold=False, italic=False):
    return text(x, y, words, size=size, bold=bold, italic=italic, anchor="start")


def section_2():
    note = lambda s, y=450: text(320, y, s, size=22, bold=True, fill=PURPLE[1])
    pair = lambda: [text(155, 86, "You type", size=21, bold=True, fill=BLUE[1]), text(490, 86, "The page shows", size=21, bold=True, fill=GREEN[1])]

    # 1. Bold, italic, both
    parts = [head("Stars change the text"), *pair()]
    for k, (code, words, b, i, label) in enumerate((("{**}Stop!{**}", "Stop!", True, False, "bold"), ("{*}Moon Cat{*}", "Moon Cat", False, True, "italic"), ("{***}Very hot{***}", "Very hot", True, True, "bold and italic"))):
        y = 102 + k * 106
        parts += [*dark(20, y, 270, [code], size=25, gap=52, pad=18), arrow(f"M300 {y + 37}H348", width=5), box(360, y, 260, 74, PAPER, rx=8),
                  rich(380, y + 47, words, 28, b, i), text(490, y + 96, label, size=19, fill=LINE)]
    write("md-bold-italic", ALT2["bold"], parts + [note("The same stars go at both ends.", 454)])

    # 2. Both ends, no space
    parts = [head("Marks touch the words, at both ends")]
    for k, (col, sign, code, shown, why, lit) in enumerate(((GREEN, tick, "{**}Stop!{**}", None, "both ends, no space", ()), (RED, cross, "{**} Stop!{**}", "** Stop!**", "a space after the first marks", ((0, 2, 1, "#fca5a5"),)), (RED, cross, "{**}Stop!", "**Stop!", "no marks at the end", ((0, 7, 2, "#fca5a5"),)))):
        y = 62 + k * 122
        parts += [box(20, y, 600, 110, col), sign(48, y + 50), *dark(76, y + 14, 230, [code], size=25, gap=48, pad=18, lit=lit), arrow(f"M316 {y + 49}H358", width=5),
                  box(370, y + 14, 232, 70, PAPER, rx=8), rich(392, y + 58, shown or "Stop!", 26, not shown), text(191, y + 103, why, size=18, bold=True, fill=col[1])]
    write("md-bold-ends", ALT2["ends"], parts + [note("Stars on the page? Check both ends.", 456)])

    # 3. Crossed out
    write("md-crossed-out", ALT2["strike"], [
        head("Cross out what has changed"), *pair(), *dark(20, 104, 270, ["{~~}£10{~~} £8"], size=29, gap=84, pad=24), arrow("M302 157H348", width=5),
        box(360, 104, 260, 106, PAPER, rx=8), text(394, 170, "£10", size=36, anchor="start"), f'<path d="M388 158H460" stroke="{RED[1]}" stroke-width="4"/>', text(486, 170, "£8", size=36, anchor="start"),
        box(20, 260, 290, 140, AMBER), text(165, 304, "~~ at both ends", size=23, bold=True, fill=AMBER[1]), text(165, 342, "The ~ sign is called", size=20), text(165, 370, "a tilde. Type two.", size=20),
        box(330, 260, 290, 140, GREEN), text(475, 304, "Old and new", size=23, bold=True, fill=GREEN[1]), text(475, 342, "Readers can see what", size=20), text(475, 370, "the price was before.", size=20),
        note("Only the words between the marks change.")])

    # 4. Escape
    parts = [head("A backslash shows the mark")]
    for y, col, code, label in ((66, AMBER, "{#} is called hash", "No backslash: # makes a heading"), (250, GREEN, "{\\}# is called hash", "Backslash first: # is normal text")):
        parts += [box(20, y, 600, 166, col), text(40, y + 34, label, size=22, bold=True, anchor="start", fill=col[1]), *dark(38, y + 56, 280, [code], size=23, gap=62, pad=16),
                  arrow(f"M326 {y + 98}H356", width=5), box(366, y + 56, 238, 84, PAPER, rx=8)]
    parts += [text(380, 174, "is called hash", size=31, bold=True, anchor="start"), text(380, 355, "# is called hash", size=22, anchor="start"), note("The backslash does not show on the page.", 454)]
    write("md-escape", ALT2["escape"], parts)

    # 5. Bullets
    parts = [head("A dash and a space for each item"), *pair(), *dark(20, 104, 270, ["{-} Eggs", "{-} Milk", "{-} Bread"], size=28, gap=50, pad=28, lit=((0, 1, 1, "#86efac"),)), arrow("M302 190H348", width=5), box(360, 104, 260, 172, PAPER, rx=8)]
    for k, w in enumerate(("Eggs", "Milk", "Bread")):
        parts += dot(396, 150 + k * 50, w, 27)
    parts += [box(20, 320, 270, 92, GREEN), text(155, 358, "Leave a space here", size=22, bold=True, fill=GREEN[1]), text(155, 390, "after every dash", size=20),
              box(360, 320, 260, 92, BLUE), text(490, 358, "Any order is fine", size=22, bold=True, fill=BLUE[1]), text(490, 390, "so use bullets", size=20),
              '<path d="M73 318V166" stroke="#86efac" stroke-width="3" stroke-dasharray="6 5"/>', note("One item on each line.")]
    write("md-bullet-list", ALT2["bullets"], parts)

    # 6. Counting
    parts = [head("The first number sets the start")]
    for x, col, typed_, shown in ((20, BLUE, (1, 1, 1), (1, 2, 3)), (330, GREEN, (5, 6, 9), (5, 6, 7))):
        parts += [box(x, 62, 290, 350, col), text(x + 145, 94, "You type", size=20, bold=True, fill=col[1]),
                  *dark(x + 20, 106, 250, ["{%d.} %s" % (n, w) for n, w in zip(typed_, ("Red", "Blue", "Green"))], size=24, gap=34, pad=22, lit=((0, 0, 2, "#86efac"),)),
                  arrow(f"M{x + 145} 236V262", width=5), text(x + 250, 256, "page", size=20, bold=True, fill=col[1], anchor="end"), box(x + 20, 272, 250, 124, PAPER, rx=8)]
        for k, (n, w) in enumerate(zip(shown, ("Red", "Blue", "Green"))):
            parts.append(text(x + 46, 306 + k * 36, f"{n}. {w}", size=24, anchor="start"))
    write("md-numbered-start", ALT2["numbers"], parts + [note("After the first number, Markdown counts up.")])

    # 7. Nested
    parts = [head("A list inside a list"), *pair(), *dark(20, 104, 270, ["{-} Fruit", "  {-} Apples", "  {-} Pears", "{-} Bread"], size=26, gap=50, pad=24, lit=((1, 0, 2, "#86efac"), (2, 0, 2, "#86efac"))),
             arrow("M302 215H348", width=5), box(360, 104, 260, 222, PAPER, rx=8), f'<rect x="398" y="164" width="206" height="98" rx="8" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="2"/>',
             *dot(388, 146, "Fruit", 26), *dot(420, 198, "Apples", 26, True), *dot(420, 246, "Pears", 26, True), *dot(388, 300, "Bread", 26),
             box(20, 350, 600, 66, GREEN), text(320, 391, "Two spaces put Apples and Pears inside Fruit.", size=22, bold=True, fill=GREEN[1]), note("No spaces: Bread is back at the left.", 454)]
    write("md-nested-list", ALT2["nested"], parts)

    # 8. Line up
    parts = [head("Line up with the first letter")]
    for x, rows, n, title, target in ((20, ["{-} Fruit", "  {-} Apples"], 2, "Under a bullet: 2", "F"), (330, ["{1.} Mix", "   {-} eggs"], 3, "Under a number: 3", "M")):
        cx = x + 16 + 24 + (n + .5) * 28 * .6
        parts += [box(x, 64, 290, 334, BLUE), text(x + 145, 102, title, size=23, bold=True, fill=BLUE[1]), *dark(x + 16, 122, 258, rows, size=28, gap=60, pad=24, lit=((1, 0, n, "#86efac"),)),
                  f'<path d="M{cx:.1f} 178V212" stroke="#fb923c" stroke-width="3" stroke-dasharray="6 4"/>',
                  text(x + 145, 332, f"The dash is under the {target},", size=20), text(x + 145, 360, f"after {'two' if n == 2 else 'three'} spaces.", size=20)]
    write("md-indent-line-up", ALT2["lineup"], parts + [note("The green box shows the spaces.")])

    # 9. Quote
    write("md-quote", ALT2["quote"], [
        head("Show that the words are not yours"), text(320, 90, "You type", size=21, bold=True, fill=BLUE[1]), *dark(110, 104, 420, ["{>} Well done, team!"], size=29, gap=58, pad=30), arrow("M320 194V228", width=5),
        text(320, 258, "The page shows", size=21, bold=True, fill=GREEN[1]), box(110, 272, 420, 100, PAPER, rx=8), '<rect x="140" y="292" width="7" height="60" fill="#94a3b8"/>', text(166, 332, "Well done, team!", size=27, anchor="start", fill="#475569"),
        text(320, 410, "The bar tells readers that someone else said this.", size=21), note("One > at the start of the line.", 452)])

    # 10. Dividing line or heading
    parts = [head("Leave a blank line above ---")]
    for x, col, sign, label, rows in ((20, GREEN, tick, "Blank line", ["Part one", "", "{---}"]), (330, RED, cross, "No blank line", ["Part one", "{---}"])):
        parts += [box(x, 62, 290, 350, col), sign(x + 34, 94), text(x + 60, 102, label, size=23, bold=True, anchor="start", fill=col[1]), *dark(x + 20, 124, 250, rows, size=25, gap=36 if len(rows) == 3 else 54, pad=20),
                  arrow(f"M{x + 145} 262V288", width=5), box(x + 20, 298, 250, 96, PAPER, rx=8)]
    parts += ['<rect x="44" y="170" width="222" height="34" rx="4" fill="#14532d" stroke="#86efac" stroke-width="2"/>', text(155, 194, "blank line", size=18, fill="#dcfce7"),
              text(60, 336, "Part one", size=22, anchor="start"), '<path d="M56 366H254" stroke="#94a3b8" stroke-width="5"/>', text(368, 358, "Part one", size=35, bold=True, anchor="start"),
              text(165, 446, "A dividing line", size=22, bold=True, fill=GREEN[1]), text(475, 446, "A big heading", size=22, bold=True, fill=RED[1])]
    write("md-dividing-line", ALT2["line"], parts)

    # 11. Recipe card plan
    parts = [head("Plan: Recipe card"), box(20, 58, 600, 406, PAPER), text(44, 98, "# Fruit Pancakes", size=25, bold=True, mono=True, anchor="start", fill=BLUE[1]), text(596, 98, "title", size=20, anchor="end", fill=LINE),
             text(44, 128, "one line with bold and italic text", size=20, anchor="start")]
    for y, h, col, s, a, b_ in ((144, 104, GREEN, "## You need", "- three or more bullets", "  - two or more inside one bullet"), (258, 80, AMBER, "## Steps", "1. three or more steps", None)):
        parts += [box(40, y, 560, h, col), text(60, y + 33, s, size=22, bold=True, mono=True, anchor="start", fill=col[1]), text(60, y + 62, a, size=20, anchor="start")]
        if b_:
            parts.append(text(92, y + 90, b_.strip(), size=20, anchor="start"))
    parts += [box(40, 350, 560, 98, PURPLE), text(60, 384, "---", size=24, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(140, 384, "a dividing line", size=20, anchor="start"),
              text(60, 428, ">", size=24, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(140, 428, "a quote about the food", size=20, anchor="start")]
    write("md-recipe-plan", ALT2["recipe"], parts)


LINK = "#1d4ed8"   # link words, as in the preview


def link(x, y, words, size=24, anchor="start"):
    """Link words as on the page: blue with a line under them."""
    return text(x, y, words, size=size, anchor=anchor, fill=LINK).replace("<text ", '<text text-decoration="underline" ', 1)


def sunset(x, y, w):
    """A small drawing of the course's sample picture sunset.jpg (3:2)."""
    h = w * 2 / 3
    s = w / 240
    return [f'<g transform="translate({x} {y}) scale({s:.3f})"><rect width="240" height="160" fill="#f97316"/><rect width="240" height="58" fill="#be185d"/><rect y="50" width="240" height="24" fill="#ea580c"/>'
            '<circle cx="110" cy="100" r="34" fill="#fde047"/><rect y="100" width="240" height="60" fill="#1e3a8a"/><path d="M88 112H132M94 124H126M100 136H120" stroke="#fde047" stroke-width="4"/>'
            f'<path d="M190 72V104L170 104Z" fill="#ffffff"/><path d="M168 108H208L200 120H176Z" fill="#0f172a"/></g><rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" fill="none" stroke="#94a3b8" stroke-width="2"/>']


def section_3():
    note = lambda s, y=450: text(320, y, s, size=22, bold=True, fill=PURPLE[1])

    # 1. Two parts of a link (25px letters are 15px wide: words at columns 0-10, address at 11-35)
    write("md-link-parts", ALT3["link"], [
        head("A link has two parts"), *dark(20, 66, 600, ["{[}Bus times{](}https://example.com/bus{)}"], size=25, gap=70, pad=30, lit=((0, 0, 11, "#86efac"), (0, 11, 25, "#fdba74"))),
        f'<path d="M132 160V200" stroke="{GREEN[1]}" stroke-width="4"/>', f'<path d="M402 160V200" stroke="{AMBER[1]}" stroke-width="4"/>',
        box(20, 200, 240, 92, GREEN), text(140, 238, "Link words", size=23, bold=True, fill=GREEN[1]), text(140, 270, "[ square brackets ]", size=20),
        box(280, 200, 340, 92, AMBER), text(450, 238, "Web address", size=23, bold=True, fill=AMBER[1]), text(450, 270, "( round brackets )", size=20),
        arrow("M320 302V336", width=5), text(300, 330, "The page shows", size=20, bold=True, fill=LINE, anchor="end"), box(170, 344, 300, 72, PAPER, rx=8), link(320, 390, "Bus times", 30, "middle"),
        note("Click the words to open the address.", 454)])

    # 2. Bracket mistakes
    parts = [head("Square first, then round, no space")]
    for k, (col, sign, code, why) in enumerate(((GREEN, tick, "{[}BBC{](}https://www.bbc.co.uk{)}", "This link works"), (RED, cross, "{(}BBC{)[}https://www.bbc.co.uk{]}", "The brackets are the wrong way round"), (RED, cross, "{[}BBC{]} {(}https://www.bbc.co.uk{)}", "There is a space between the brackets"))):
        y = 62 + k * 122
        parts += [box(20, y, 600, 110, col), sign(50, y + 38), *dark(82, y + 12, 520, [code], size=26, gap=34, pad=18, lit=((0, 5, 1, "#fca5a5"),) if k == 2 else ()), text(320, y + 96, why, size=21, bold=True, fill=col[1])]
    write("md-link-brackets", ALT3["brackets"], parts + [note("Brackets on the page? Check these first.", 456)])

    # 3. Link words
    parts = [head("Say where the link goes")]
    for y, col, sign, label, before, words, x2 in ((62, RED, cross, "These words do not help", "For bus times,", "click here", 208), (250, GREEN, tick, "These words help", "Check the", "bus times", 170)):
        parts += [box(20, y, 600, 172, col), sign(52, y + 32), text(80, y + 40, label, size=23, bold=True, anchor="start", fill=col[1]), box(40, y + 60, 330, 92, PAPER, rx=8), text(60, y + 114, before, size=22, anchor="start"),
                  link(x2, y + 114, words, 22), arrow(f"M380 {y + 106}H414", width=4), text(510, y + 80, "Only the link:", size=19, bold=True, fill=LINE), link(510, y + 118, words, 25, "middle")]
    write("md-link-words", ALT3["words"], parts + [note("Read only the link. Does it make sense?", 456)])

    # 4. Parts of a picture (23px letters are 13.8px wide)
    write("md-picture-parts", ALT3["picture"], [
        head("A picture has three parts"), *dark(20, 62, 600, ["{![}Sun setting over the sea{](}sunset.jpg{)}"], size=23.5, gap=62, pad=20, lit=((0, 0, 1, "#c4b5fd"), (0, 1, 26, "#86efac"), (0, 27, 12, "#fdba74"))),
        box(20, 170, 150, 92, PURPLE), text(95, 208, "!", size=26, bold=True, mono=True, fill=PURPLE[1]), text(95, 242, "show a picture", size=19),
        box(186, 170, 220, 92, GREEN), text(296, 208, "Alt text", size=23, bold=True, fill=GREEN[1]), text(296, 242, "describes the picture", size=19),
        box(422, 170, 198, 92, AMBER), text(521, 208, "File name", size=23, bold=True, fill=AMBER[1]), text(521, 242, "with its ending", size=19),
        f'<path d="M47 147V168" stroke="{PURPLE[1]}" stroke-width="4"/>', f'<path d="M296 147V168" stroke="{GREEN[1]}" stroke-width="4"/>', f'<path d="M521 147V168" stroke="{AMBER[1]}" stroke-width="4"/>',
        arrow("M320 270V292", width=5), *sunset(228, 300, 184), note("No ! at the start? You get a link instead.", 460)])

    # 5. Two jobs of alt text
    write("md-alt-text", ALT3["alt"], [
        head("How alt text helps"), box(20, 62, 290, 350, BLUE), text(165, 98, "Read out loud", size=23, bold=True, fill=BLUE[1]), *sunset(65, 116, 200),
        '<path d="M58 292h18l22-18v60l-22-18h-18z" fill="#1d4ed8"/>', '<path d="M108 290q12 14 0 28M120 282q20 22 0 44" fill="none" stroke="#1d4ed8" stroke-width="4"/>',
        text(210, 298, "\"Sun setting", size=20, bold=True), text(210, 324, "over the sea\"", size=20, bold=True), text(165, 366, "A screen reader says", size=19), text(165, 392, "the words.", size=19),
        box(330, 62, 290, 350, AMBER), text(475, 98, "Picture is missing", size=23, bold=True, fill=AMBER[1]), box(375, 116, 200, 133, PAPER, rx=4),
        '<path d="M390 132h24v18h-24zM390 150l9-9l6 5l9-8" fill="none" stroke="#64748b" stroke-width="2"/>', text(475, 184, "Sun setting", size=21), text(475, 212, "over the sea", size=21),
        text(475, 298, "The words show", size=20, bold=True), text(475, 324, "in its place.", size=20, bold=True), text(475, 366, "Readers still know", size=19), text(475, 392, "what it was.", size=19),
        note("Say what is in the picture.")])

    # 6. Reference link: label to address line
    write("md-reference-link", ALT3["reference"], [
        head("The label finds the address"), *dark(20, 62, 600, ["Take the {[}night train{][}train{]}.", "", "{[}train{]:} https://example.com/train"], size=25, gap=56, pad=26, lit=((0, 22, 7, "#86efac"), (2, 0, 7, "#86efac"))),
        '<path d="M428 128V156H98V182" fill="none" stroke="#86efac" stroke-width="4" stroke-linejoin="round"/>', '<path d="M90 172l8 12l8-12" fill="none" stroke="#86efac" stroke-width="4"/>',
        text(446, 166, "same label", size=20, bold=True, anchor="start", fill="#86efac"),
        text(300, 292, "The page shows", size=20, bold=True, fill=LINE, anchor="end"), arrow("M320 260V298", width=5), box(120, 306, 400, 72, PAPER, rx=8), text(160, 351, "Take the", size=26, anchor="start"), link(268, 351, "night train", 26), text(385, 351, ".", size=26, anchor="start"),
        text(320, 412, "The address line does not show.", size=21), note("Same label, then a colon, then the address.", 454)])

    # 7. Heading address in three steps
    parts = [head("From heading to address"), *dark(120, 58, 400, ["{##} Where to eat?"], size=27, gap=44, pad=54)]
    for k, (col, label, s) in enumerate(((BLUE, "1. Small letters", "where to eat?"), (AMBER, "2. No ? or !", "where to eat"), (GREEN, "3. Dashes, and # first", "#where-to-eat"))):
        y = 146 + k * 94
        parts += [arrow(f"M320 {y - 18}V{y - 2}", width=4), box(20, y + 2, 600, 70, col), text(40, y + 45, label, size=22, bold=True, anchor="start", fill=col[1]), box(330, y + 11, 274, 52, PAPER, rx=6), text(350, y + 46, s, size=25, mono=True, bold=k == 2, anchor="start")]
    write("md-heading-address", ALT3["heading"], parts + [note("One # in the address, for every heading level.", 454)])

    # 8. Jump link
    parts = [head("Jump down the page"), box(90, 58, 400, 356, PAPER, rx=8), text(116, 98, "Oakby", size=30, bold=True, anchor="start")]
    for y, w in ((132, "What to see"), (166, "Where to eat")):
        parts += [f'<circle cx="126" cy="{y - 7}" r="4" fill="{INK}"/>', link(142, y, w, 23)]
    parts += [text(116, 224, "What to see", size=26, bold=True, anchor="start"), text(116, 256, "The old mill.", size=20, anchor="start"), f'<rect x="104" y="300" width="250" height="46" rx="6" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="3"/>',
              text(116, 332, "Where to eat", size=26, bold=True, anchor="start"), text(116, 376, "The lake cafe.", size=20, anchor="start"), arrow("M288 160H440V323H364", color=GREEN[1], width=5),
              box(502, 106, 118, 76, BLUE), text(561, 138, "contents", size=20, bold=True, fill=BLUE[1]), text(561, 164, "list", size=20, bold=True, fill=BLUE[1]), note("The address is #where-to-eat.")]
    write("md-jump-link", ALT3["jump"], parts)

    # 9. Travel guide plan
    parts = [head("Plan: Travel guide"), box(20, 56, 600, 410, PAPER), text(44, 92, "# Oakby Travel Guide", size=24, bold=True, mono=True, anchor="start", fill=BLUE[1]), text(596, 92, "title", size=20, anchor="end", fill=LINE),
             text(44, 122, "a contents list with three jump links", size=20, anchor="start")]
    for y, h, col, s, rows in ((136, 104, GREEN, "## What to see", ("a picture with alt text", "- three or more bullets, some bold text")), (250, 76, AMBER, "## Where to eat", ("a link with good link words",)), (336, 76, PURPLE, "## How to get there", ("a reference link",))):
        parts += [box(40, y, 560, h, col), text(60, y + 33, s, size=22, bold=True, mono=True, anchor="start", fill=col[1])] + [text(60, y + 62 + 28 * k, r_, size=20, anchor="start") for k, r_ in enumerate(rows)]
    parts += [text(44, 446, "[label]: address", size=20, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(596, 446, "address line, at the bottom", size=20, anchor="end", fill=LINE)]
    write("md-travel-plan", ALT3["travel"], parts)


def grid(x, y, widths, rows, h=40, size=20, align=None):
    """A table as on the finished page. rows[0] holds the headings. align: "l", "c" or "r" for each column."""
    out, align = [], align or "l" * len(widths)
    for r, row in enumerate(rows):
        cx = x
        for w, cell, a in zip(widths, row, align):
            out.append(f'<rect x="{cx}" y="{y + r * h}" width="{w}" height="{h}" fill="{"#eef2f6" if r == 0 else "#ffffff"}" stroke="#94a3b8" stroke-width="2"/>')
            tx, an = {"l": (cx + 12, "start"), "c": (cx + w / 2, "middle"), "r": (cx + w - 12, "end")}[a]
            out.append(text(tx, y + r * h + h / 2 + size * .35, cell, size=size, bold=r == 0, anchor=an))
            cx += w
    return out


def grey(x, y, w, rows, size=22, gap=32, pad=16):
    """A code block as on the finished page: a grey box with typewriter-style text, on an exact letter grid."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{len(rows) * gap + 20}" rx="6" fill="#e2e8f0"/>']
    for r, row in enumerate(rows):
        lead = len(row) - len(row.lstrip())
        out.append(text(x + pad + lead * size * .6, y + 10 + r * gap + gap / 2 + size * .34, row.lstrip(), size=size, mono=True, anchor="start"))
    return out


def section_4():
    note = lambda s, y=450: text(320, y, s, size=22, bold=True, fill=PURPLE[1])

    # 1. Inline code
    write("md-inline-code", ALT4["inline"], [
        head("Code in a sentence"), text(320, 88, "You type", size=21, bold=True, fill=BLUE[1]), *dark(90, 102, 460, ["Press {`}Esc{`} to stop."], size=30, gap=62, pad=34, lit=((0, 6, 1, "#86efac"), (0, 10, 1, "#86efac"))),
        text(320, 222, "a backtick at both ends", size=20, bold=True, fill=GREEN[1]), arrow("M320 240V280", width=5),
        text(320, 312, "The page shows", size=21, bold=True, fill=GREEN[1]), box(90, 326, 460, 84, PAPER, rx=8), text(126, 378, "Press", size=29, anchor="start"),
        '<rect x="212" y="348" width="70" height="42" rx="6" fill="#e2e8f0"/>', text(247, 378, "Esc", size=28, mono=True), text(294, 378, "to stop.", size=29, anchor="start"), note("The backticks do not show.", 454)])

    # 2. The backtick key
    parts = [head("Find the backtick key")]
    for x, y, w, s, on in ((40, 62, 74, "Esc", 0), (132, 62, 64, "F1", 0), (206, 62, 64, "F2", 0), (40, 132, 74, "`", 1), (124, 132, 64, "1", 0), (198, 132, 64, "2", 0), (272, 132, 64, "3", 0), (40, 202, 104, "Tab", 0), (154, 202, 64, "Q", 0), (228, 202, 64, "W", 0)):
        parts += [box(x, y, w, 60, GREEN if on else ("#f8fafc", "#94a3b8"), rx=8, sw=5 if on else 2), text(x + w / 2, y + (52 if on else 38), s, size=44 if on else 22, bold=True, mono=bool(on), fill=GREEN[1] if on else INK)]
    parts += [text(490, 130, "Under Esc,", size=22, bold=True, fill=GREEN[1]), text(490, 160, "next to 1", size=22, bold=True, fill=GREEN[1]), text(490, 196, "on many keyboards", size=20)]
    for x, col, sign, d, name, why in ((20, GREEN, tick, "M92 318L112 346", "Backtick", "makes code"), (330, RED, cross, "M104 316V348", "Apostrophe", "does not make code")):
        parts += [box(x, 284, 290, 124, col), sign(x + 32, 314), f'<path transform="translate({x - 12} 14)" d="{d}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>', text(x + 190, 340, name, size=24, bold=True, fill=col[1]), text(x + 145, 390, why, size=21)]
    write("md-backtick-key", ALT4["key"], parts + [note("They look alike, but they are different keys.", 450)])

    # 3. Code block
    write("md-code-block", ALT4["block"], [
        head("A box for code"), text(170, 84, "You type", size=21, bold=True, fill=BLUE[1]), text(490, 84, "The page shows", size=21, bold=True, fill=GREEN[1]),
        *dark(110, 98, 170, ["{```}", "JUMP", "  RUN", "# FLY", "{```}"], size=25, gap=48, pad=20), text(98, 141, "open", size=22, bold=True, anchor="end", fill=PURPLE[1]), text(98, 333, "close", size=22, bold=True, anchor="end", fill=PURPLE[1]),
        arrow("M296 228H352", width=5), box(366, 98, 254, 262, PAPER, rx=8), *grey(386, 146, 214, ["JUMP", "  RUN", "# FLY"], size=25, gap=48),
        text(320, 404, "The spaces and the # stay.", size=22), note("Three backticks above, and three below.", 446)])

    # 4. Block not closed
    parts = [head("Remember to close the block")]
    for x, col, sign, label, rows in ((20, RED, cross, "Not closed", ["{```}", "JUMP", "## Rules", "Play fair."]), (330, GREEN, tick, "Closed", ["{```}", "JUMP", "{```}", "## Rules", "Play fair."])):
        parts += [box(x, 58, 290, 366, col), sign(x + 32, 86), text(x + 58, 94, label, size=23, bold=True, anchor="start", fill=col[1]), *dark(x + 16, 110, 258, rows, size=21, gap=140 / len(rows), pad=16),
                  text(x + 145, 292, "The page shows", size=19, bold=True, fill=LINE), box(x + 16, 302, 258, 110, PAPER, rx=8)]
    parts += grey(44, 309, 242, ["JUMP", "## Rules", "Play fair."], size=19, gap=25, pad=12) + grey(354, 309, 242, ["JUMP"], size=19, gap=16, pad=12)
    parts += [text(358, 374, "Rules", size=25, bold=True, anchor="start"), text(358, 401, "Play fair.", size=19, anchor="start")]
    write("md-open-block", ALT4["unclosed"], parts + [note("No closing fence? Everything is code.", 456)])

    # 5. Language name
    parts = [head("The name helps an app add colours"), text(160, 84, "You type", size=21, bold=True, fill=BLUE[1]), text(490, 84, "Some apps show", size=21, bold=True, fill=GREEN[1])]
    for y, name, label in ((100, "", "no language name"), (270, "python", "named python")):
        parts += [*dark(20, y, 270, ["{```" + name + "}", 'print("Hi")', "{```}"], size=23, gap=36, pad=20), text(155, y + 152, label, size=20, bold=True, fill=PURPLE[1]), arrow(f"M302 {y + 65}H350", width=5),
                  f'<rect x="362" y="{y + 26}" width="258" height="78" rx="6" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/>']
        for s, col, at in (("print", "#1d4ed8", 0), ("(", INK, 5), ('"Hi"', "#15803d", 6), (")", INK, 10)):
            parts.append(text(388 + at * 14.4, y + 73, s, size=24, mono=True, bold=bool(name), anchor="start", fill=col if name else INK))
    write("md-language-name", ALT4["language"], parts + [note("The name does not show in the code.", 460)])

    # 6. Parts of a table (24px letters are 14.4px wide)
    write("md-table-parts", ALT4["table"], [
        head("The parts of a table"), *dark(20, 62, 330, ["{|} Key {|} Action {|}", "{|---|---|}", "{|} A {|} Jump {|}", "{|} D {|} Duck {|}"], size=24, gap=44, pad=24, lit=((1, 0, 9, "#86efac"),)),
        arrow("M440 98H362", color=BLUE[1]), text(450, 105, "headings", size=22, bold=True, anchor="start", fill=BLUE[1]), arrow("M440 140H362", color=GREEN[1]), text(450, 147, "dash row", size=22, bold=True, anchor="start", fill=GREEN[1]),
        text(450, 196, "Each | is a pipe.", size=20, anchor="start"), text(450, 222, "It goes between", size=20, anchor="start"), text(450, 248, "columns.", size=20, anchor="start"),
        arrow("M185 270V300", width=5), text(206, 294, "The page shows", size=20, bold=True, fill=LINE, anchor="start"), *grid(60, 310, (110, 170), [("Key", "Action"), ("A", "Jump"), ("D", "Duck")], h=38, size=21),
        f'<rect x="170" y="348" width="170" height="38" fill="none" stroke="{AMBER[1]}" stroke-width="5"/>', arrow("M440 367H352", color=AMBER[1]), text(450, 374, "cell", size=22, bold=True, anchor="start", fill=AMBER[1]), note("The dash row does not show.", 460)])

    # 7. Three mistakes
    parts = [head("Three things that spoil a table")]
    for k, (rows, label, fix) in enumerate(((["| Key | Do |", "| A | Jump |"], "No dash row", "Add |---|---| under the headings."), (["| Key | Do |", "|---|---|", "", "| A | Jump |"], "A blank line inside", "Delete the blank line."), (["|---|---|", "| A | Jump |", "Have fun!"], "No blank line below", "Add one above Have fun!"))):
        y, bad = 60 + k * 126, {0: (0, 0, 0, ""), 1: (2, 0, 12, "#fca5a5"), 2: (2, 0, 9, "#fca5a5")}[k]
        parts += [box(20, y, 600, 118, RED), *dark(34, y + 4, 226, rows, size=19, gap=88 / len(rows), pad=18, lit=(bad,) if k else ()), cross(290, y + 36), text(316, y + 44, label, size=23, bold=True, anchor="start", fill=RED[1]), text(280, y + 86, fix, size=20, bold=True, anchor="start", fill=GREEN[1])]
    write("md-table-mistakes", ALT4["tablefix"], parts + [note("Check the dash row first.", 462)])

    # 8. Three ways to align
    parts = [head("The colon shows the side")]
    for k, (col, d, name, a) in enumerate(((BLUE, "{:}---", "Left", "l"), (PURPLE, "{:}---{:}", "Centre", "c"), (GREEN, "---{:}", "Right", "r"))):
        x = 20 + k * 205
        n = len(d.replace("{", "").replace("}", ""))
        parts += [box(x, 62, 190, 340, col), text(x + 95, 102, name, size=26, bold=True, fill=col[1]), *dark(x + 15, 118, 160, [d], size=32, gap=48, pad=(160 - n * 19.2) / 2), arrow(f"M{x + 95} 196V222", width=5),
                  *grid(x + 15, 234, (160,), [("Score",), ("950",), ("1200",)], h=48, size=23, align=a)]
    write("md-align", ALT4["align"], parts + [note("Change only the dash row.", 446)])

    # 9. Numbers on the right
    parts = [head("Numbers line up on the right")]
    for x, col, sign, label, a, why in ((20, RED, cross, "On the left", "l", "hard to compare"), (330, GREEN, tick, "On the right", "r", "easy to compare")):
        parts += [box(x, 62, 290, 346, col), sign(x + 34, 94), text(x + 62, 102, label, size=24, bold=True, anchor="start", fill=col[1]), *grid(x + 55, 124, (180,), [("Score",)], h=52, size=25, align=a)]
        for r, s in enumerate(("950", "1200", "85")):
            y = 176 + r * 56
            parts += [f'<rect x="{x + 55}" y="{y}" width="180" height="56" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>', text(x + 67 if a == "l" else x + 223, y + 38, s, size=29, mono=True, anchor="start" if a == "l" else "end")]
        parts.append(text(x + 145, 386, why, size=22, bold=True, fill=col[1]))
    write("md-align-numbers", ALT4["numbers"], parts + [note("Which score is the biggest?", 450)])

    # 10. Game guide plan
    parts = [head("Plan: Game guide"), box(20, 56, 600, 410, PAPER), text(44, 90, "# Star Jump Guide", size=24, bold=True, mono=True, anchor="start", fill=BLUE[1]), text(596, 90, "title", size=20, anchor="end", fill=LINE)]
    for y, col, s, row in ((104, GREEN, "## Controls", "a table: Key and Action"), (192, AMBER, "## Cheat codes", "a sentence with code, and a code block"), (280, PURPLE, "## High scores", "a table: Player and Score, on the right"), (368, BLUE, "## Code it", "a code block named python")):
        parts += [box(40, y, 560, 80, col), text(60, y + 33, s, size=22, bold=True, mono=True, anchor="start", fill=col[1]), text(60, y + 63, row, size=20, anchor="start")]
    write("md-game-plan", ALT4["game"], parts)


def section_5():
    note = lambda t, y=452: text(320, y, t, size=22, bold=True, fill=PURPLE[1])
    out_box = lambda x, y, w, h: box(x, y, w, h, PAPER, rx=8)

    def check(x, y, on=False):
        """A tick box as on the finished page."""
        return [f'<rect x="{x}" y="{y}" width="24" height="24" rx="4" fill="{BLUE[1] if on else "#ffffff"}" stroke="{BLUE[1] if on else LINE}" stroke-width="3"/>'] + (
            [f'<path d="M{x + 5} {y + 12}l5 6l9-11" fill="none" stroke="#ffffff" stroke-width="4"/>'] if on else [])

    def alert(x, y, w, h, kind, words, fill, col):
        return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/><rect x="{x}" y="{y}" width="7" height="{h}" fill="{col}"/>',
                text(x + 24, y + 34, kind, size=23, bold=True, anchor="start", fill=col), text(x + 24, y + 68, words, size=21, anchor="start")]

    # 1. Task list
    parts = [head("A list of jobs with boxes"), text(170, 92, "You type", size=21, bold=True, fill=BLUE[1]), text(490, 92, "The page shows", size=21, bold=True, fill=GREEN[1]),
             *dark(20, 110, 300, ["{- [x]} Maths", "{- [ ]} Science", "{- [ ]} Art"], size=26, gap=56, pad=24), arrow("M330 205H362", width=5), out_box(374, 110, 246, 190)]
    for k, w in enumerate(("Maths", "Science", "Art")):
        parts += [*check(400, 132 + k * 56, k == 0), text(440, 152 + k * 56, w, size=24, anchor="start")]
    write("md-task-list", ALT5["tasks"], parts + [text(320, 356, "[x] gives a ticked box.", size=22), text(320, 390, "[ ] gives an empty box.", size=22), note("A dash, a space, a box, a space.")])

    # 2. Task boxes right and wrong
    parts = [head("Type the box carefully")]
    for k, (code, ok, why) in enumerate((("- [ ] Art", True, "an empty box"), ("- [x] Art", True, "a ticked box"), ("- [] Art", False, "nothing inside"), ("-[ ] Art", False, "no space after -"))):
        y, col = 62 + k * 95, GREEN if ok else RED
        parts += [box(20, y, 600, 84, col), (tick if ok else cross)(52, y + 42), *dark(84, y + 14, 210, [code], size=25, gap=34, pad=18), text(318, y + 50, why, size=23, bold=True, anchor="start", fill=col[1])]
    write("md-task-box", ALT5["taskbox"], parts + [note("One space inside an empty box.", 462)])

    # 3. Footnote
    write("md-footnote", ALT5["footnote"], [
        head("A note at the bottom"), text(320, 86, "You type", size=21, bold=True, fill=BLUE[1]),
        *dark(100, 100, 440, ["The Nile is long.{[^1]}", "", "{[^1]:} From my atlas."], size=27, gap=36, pad=30), arrow("M320 236V266", width=5),
        text(320, 296, "The page shows", size=21, bold=True, fill=GREEN[1]), out_box(100, 310, 440, 112),
        text(130, 348, "The Nile is long.", size=24, anchor="start"), text(317, 338, "1", size=17, bold=True, anchor="start", fill=BLUE[1]),
        f'<path d="M130 366H510" stroke="#94a3b8" stroke-width="2"/>', text(130, 402, "1. From my atlas.", size=22, anchor="start"), note("The same label goes in both places.", 456)])

    # 4. Numbers follow the text
    write("md-footnote-order", ALT5["footorder"], [
        head("The page does the numbering"), text(170, 86, "You type", size=21, bold=True, fill=BLUE[1]), text(490, 86, "The page shows", size=21, bold=True, fill=GREEN[1]),
        *dark(20, 104, 300, ["Bees.{[^bee]}", "Ants.{[^ant]}", "", "{[^ant]:} Film", "{[^bee]:} Book"], size=26, gap=50, pad=24), arrow("M330 240H362", width=5), out_box(374, 104, 246, 272),
        text(396, 148, "Bees.", size=24, anchor="start"), text(463, 138, "1", size=17, bold=True, fill=BLUE[1]), text(396, 192, "Ants.", size=24, anchor="start"), text(455, 182, "2", size=17, bold=True, fill=BLUE[1]),
        '<path d="M396 232H598" stroke="#94a3b8" stroke-width="2"/>', text(396, 276, "1. Book", size=24, anchor="start"), text(396, 318, "2. Film", size=24, anchor="start"),
        note("Used first in the text? It is number 1.", 446)])

    # 5. Alert box
    write("md-alert", ALT5["alert"], [
        head("A quote with a kind"), text(320, 88, "You type", size=21, bold=True, fill=BLUE[1]), *dark(130, 104, 380, ["{> [!TIP]}", "{>} Start early."], size=28, gap=48, pad=28),
        arrow("M320 232V270", width=5), text(320, 304, "The page shows", size=21, bold=True, fill=GREEN[1]), *alert(130, 320, 380, 90, "Tip", "Start early.", "#f0fdf4", GREEN[1]),
        note("The type goes alone on the first line.")])

    # 6. Three kinds
    parts = [head("Three kinds of box")]
    for k, (kind, label, words, fill, col) in enumerate((("NOTE", "Note", "Something useful", "#eff6ff", BLUE[1]), ("TIP", "Tip", "A good idea", "#f0fdf4", GREEN[1]), ("WARNING", "Warning", "A danger", "#fffbeb", "#92400e"))):
        y = 70 + k * 120
        parts += [*dark(20, y + 22, 240, ["{> [!%s]}" % kind], size=23, gap=34, pad=18), arrow(f"M270 {y + 50}H316", width=5), *alert(330, y + 6, 290, 90, label, words, fill, col)]
    write("md-alert-types", ALT5["kinds"], parts + [note("Use only one or two on a page.", 458)])

    # 7. br and comment
    write("md-br-comment", ALT5["html"], [
        head("A little HTML"), *dark(20, 70, 330, ["| Maths{<br>}Art |"], size=23, gap=60, pad=20), arrow("M362 111H404", width=5),
        out_box(416, 62, 204, 108), text(436, 104, "Maths", size=24, anchor="start"), text(436, 144, "Art", size=24, anchor="start"),
        text(320, 206, "<br> starts a new line.", size=22, bold=True, fill=BLUE[1]),
        *dark(20, 240, 380, ["{<!-- check this -->}"], size=25, gap=60, pad=24), arrow("M412 281H444", width=5), out_box(456, 240, 164, 82), text(538, 290, "(nothing)", size=22, fill=LINE),
        text(320, 364, "A comment does not show on the page.", size=22, bold=True, fill=PURPLE[1]), text(320, 402, "It is still in your file.", size=22)])

    # 8. Fold-out box
    write("md-fold-out", ALT5["fold"], [
        head("A fold-out box"), *dark(20, 62, 360, ["{<details>}", "{<summary>}Answer{</summary>}", "", "It is **7**.", "", "{</details>}"], size=21, gap=38, pad=20),
        arrow("M390 130H420", width=5), out_box(430, 96, 190, 66), '<path d="M452 120l18 10l-18 10z" fill="#1e293b"/>', text(484, 137, "Answer", size=23, anchor="start"),
        text(525, 196, "click", size=21, bold=True, fill=LINE), arrow("M525 208V242", width=5), out_box(430, 254, 190, 118),
        '<path d="M450 284l20 0l-10 17z" fill="#1e293b"/>', text(484, 302, "Answer", size=23, anchor="start"), text(452, 348, "It is 7.", size=23, anchor="start"),
        text(200, 340, "Blank lines around", size=21, bold=True, fill=PURPLE[1]), text(200, 370, "the Markdown", size=21, bold=True, fill=PURPLE[1]), note("Good for quiz answers.", 440)])

    # 9. Bold in different apps
    parts = [head("Bold is not the same everywhere")]
    for y, col, apps, code in ((70, BLUE, "GitHub, Google Docs, Discord", "{**}Go{**}"), (250, GREEN, "WhatsApp", "{*}Go{*}")):
        parts += [box(20, y, 600, 160, col), text(320, y + 38, apps, size=23, bold=True, fill=col[1]), *dark(70, y + 66, 220, [code], size=32, gap=44, pad=40), arrow(f"M304 {y + 99}H360", width=5),
                  out_box(376, y + 66, 180, 66), text(466, y + 110, "Go", size=32, bold=True)]
    write("md-app-bold", ALT5["bold"], parts + [note("Check which app you are in.")])

    # 10. Test first
    parts = [head("Test before you send")]
    for k, (col, a, b) in enumerate(((BLUE, "Check the help page", "Which marks does it list?"), (PURPLE, "Send a short test", "Send it to yourself."), (GREEN, "Send the message", "Now you know it works."))):
        y = 66 + k * 124
        parts += [box(70, y, 500, 92, col), f'<circle cx="116" cy="{y + 46}" r="23" fill="{col[1]}"/>', text(116, y + 55, str(k + 1), size=26, bold=True, fill="#ffffff"),
                  text(160, y + 40, a, size=24, bold=True, anchor="start", fill=col[1]), text(160, y + 72, b, size=21, anchor="start")]
        if k < 2:
            parts.append(arrow(f"M320 {y + 96}V{y + 118}", width=5))
    write("md-app-test", ALT5["test"], parts)

    # 11. Project plan
    parts = [head("Plan: Homework planner"), box(20, 56, 600, 410, PAPER), text(44, 92, "# Homework Planner", size=24, bold=True, mono=True, anchor="start", fill=BLUE[1]), text(596, 92, "title", size=20, anchor="end", fill=LINE)]
    for y, col, t, row in ((110, GREEN, "## This week", "a task list, at least one job ticked"), (222, AMBER, "## Timetable", "a table: Day, Subject, Due"), (334, PURPLE, "## Notes", "a fold-out box and a hidden comment")):
        parts += [box(40, y, 560, 96, col), text(60, y + 40, t, size=23, bold=True, mono=True, anchor="start", fill=col[1]), text(60, y + 74, row, size=21, anchor="start")]
    write("md-homework-plan", ALT5["plan"], parts + [text(320, 456, "Add a footnote and an alert box too.", size=20)])


def section_6():
    note = lambda t, y=452: text(320, y, t, size=22, bold=True, fill=PURPLE[1])
    out_box = lambda x, y, w, h: box(x, y, w, h, PAPER, rx=8)

    def link(x, y, s):
        return [text(x, y, s, size=20, anchor="start", fill=BLUE[1]), f'<path d="M{x} {y + 6}H{x + len(s) * 9.6:.0f}" stroke="{BLUE[1]}" stroke-width="2"/>']

    # 1. Labelled README
    parts = [head("The parts of a README"), out_box(30, 62, 390, 400),
             text(54, 112, "Dice Quest", size=34, bold=True, anchor="start"), text(54, 160, "A board game for two players.", size=20, anchor="start"),
             text(54, 228, "How to play", size=26, bold=True, anchor="start"), text(54, 272, "1. Set up the board.", size=20, anchor="start"),
             text(54, 308, "2. Roll the dice.", size=20, anchor="start"), text(54, 374, "Help", size=26, bold=True, anchor="start"), *link(54, 420, "Read the rules")]
    for y, label, col in ((102, "title", BLUE), (154, "description", GREEN), (220, "heading", AMBER), (290, "steps", PURPLE), (414, "link", RED)):
        parts += [arrow(f"M462 {y}H432", color=col[1], width=4), box(470, y - 24, 150, 48, col), text(545, y + 8, label, size=21, bold=True, fill=col[1])]
    write("md-readme-parts", ALT6["parts"], parts)

    # 2. The reader's two questions
    parts = [head("Your reader has two questions")]
    for y, col, q, a in ((70, BLUE, "What is it?", "The title and description"), (250, GREEN, "How do I use it?", "The steps")):
        parts += [box(60, y, 520, 70, col), text(320, y + 45, q, size=30, bold=True, fill=col[1]), arrow(f"M320 {y + 76}V{y + 102}", width=5),
                  out_box(100, y + 110, 440, 58), text(320, y + 147, a, size=23)]
    write("md-readme-reader", ALT6["reader"], parts + [note("Answer both near the top.", 462)])

    # 3. Outline
    parts = [head("An outline"), box(40, 66, 560, 390, BLUE), text(64, 110, "# Dice Quest", size=28, bold=True, mono=True, anchor="start"), text(576, 110, "title", size=21, anchor="end", fill=LINE),
             box(70, 132, 500, 190, AMBER), text(92, 176, "## How to play", size=25, bold=True, mono=True, anchor="start"), text(548, 176, "section", size=21, anchor="end", fill=LINE),
             box(100, 204, 440, 90, GREEN), text(122, 258, "### Winning", size=24, bold=True, mono=True, anchor="start"), text(518, 258, "part", size=21, anchor="end", fill=LINE),
             box(70, 344, 500, 84, AMBER), text(92, 396, "## Help", size=25, bold=True, mono=True, anchor="start"), text(548, 396, "section", size=21, anchor="end", fill=LINE)]
    write("md-readme-outline", ALT6["outline"], parts)

    # 4. Questions to headings
    parts = [head("Questions become headings")]
    for k, (q, h) in enumerate((("What do I need?", " What you need"), ("How do I start?", " Getting started"), ("Where is help?", " Help"))):
        y = 80 + k * 118
        parts += [box(20, y, 250, 86, BLUE), text(145, y + 52, q, size=23, bold=True), arrow(f"M280 {y + 43}H322", width=5), *dark(334, y + 14, 286, ["{##}" + h], size=21, gap=30, pad=20)]
    write("md-readme-questions", ALT6["questions"], parts + [note("One section for each question.", 456)])

    # 5. Top of a README
    write("md-readme-top", ALT6["top"], [
        head("Say what it is, first"), text(320, 88, "You type", size=21, bold=True, fill=BLUE[1]), *dark(90, 104, 460, ["{#} Dice Quest", "", "A board game for two players."], size=23, gap=40, pad=24),
        arrow("M320 250V284", width=5), text(320, 318, "The page shows", size=21, bold=True, fill=GREEN[1]), out_box(90, 334, 460, 108),
        text(118, 382, "Dice Quest", size=34, bold=True, anchor="start"), text(118, 422, "A board game for two players.", size=21, anchor="start")])

    # 6. Which way to show it
    parts = [head("Choose how to show it")]
    for y, col, a, b in ((70, BLUE, "Steps in order", "Numbered list: 1. 2. 3."), (196, GREEN, "Facts in rows", "Table: | Part | Number |"), (322, PURPLE, "What it looks like", "Picture with alt text")):
        parts += [box(40, y, 560, 104, col), text(320, y + 42, a, size=26, bold=True, fill=col[1]), text(320, y + 80, b, size=23)]
    write("md-readme-choose", ALT6["choose"], parts)

    # 7. Checks
    parts = [head("Check before you share")]
    for k, t in enumerate(("Headings go down one level", "Pictures have alt text", "Every link works", "Spelling is correct")):
        y = 70 + k * 94
        parts += [box(60, y, 520, 74, GREEN), tick(100, y + 37), text(136, y + 46, t, size=24, bold=True, anchor="start")]
    write("md-readme-checks", ALT6["checks"], parts)

    # 8. Broken link
    parts = [head("A broken link")]
    for y, col, sign, word, code in ((70, RED, cross, "Broken", "[Rules]{(#rule)}"), (262, GREEN, tick, "Fixed", "[Rules]{(#rules)}")):
        parts += [box(20, y, 600, 168, col), sign(56, y + 40), text(86, y + 48, word, size=24, bold=True, anchor="start", fill=col[1]),
                  *dark(44, y + 74, 270, [code], size=24, gap=40, pad=20), arrow(f"M328 {y + 111}H372", width=5), *dark(386, y + 74, 214, ["{##} Rules"], size=24, gap=40, pad=20)]
    write("md-readme-broken", ALT6["broken"], parts + [note("The heading's address is #rules.", 464)])

    # 9. Project plan
    parts = [head("Plan: your README"), box(20, 56, 600, 410, PAPER), text(44, 92, "# Name of my project", size=23, bold=True, mono=True, anchor="start", fill=BLUE[1]),
             text(44, 124, "a description, a picture, a contents list", size=20, anchor="start")]
    for y, col, t, row in ((142, GREEN, "## Getting started", "at least three numbered steps"), (248, AMBER, "## Features", "a table: Feature, What it does"), (354, PURPLE, "## Help", "a link with good link words")):
        parts += [box(40, y, 560, 94, col), text(60, y + 40, t, size=23, bold=True, mono=True, anchor="start", fill=col[1]), text(60, y + 74, row, size=21, anchor="start")]
    write("md-readme-project", ALT6["plan"], parts)


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
