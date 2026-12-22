"""Draws the SVG diagrams for Markdown Basic into images/markdown-course/. Run: python3 scripts/make_md_diagrams.py
Same look and helpers as the HTML and JavaScript courses: white background, Arial, 640 x 480, text 18px or larger. The alt text and
the <title> come from ALT in the section script. Add a function for each new section. New file names only (browser cache)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, C_TEXT, svg, text, box, arrow, code_panel   # noqa: E402
from make_md_section1 import ALT   # noqa: E402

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


if __name__ == "__main__":
    section_1()
