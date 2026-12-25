"""Draws the SVG diagrams for Word for IGCSE ICT into images/word-igcse/. Run: python3 scripts/make_word_igcse_diagrams.py
The same look and helpers as Word Basic: 640 x 480, text 17px or larger, drawn windows and no screenshots. Section pictures are 480 x 340.
Add each new section as a new function. New file names only."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, arrow, box, svg, text  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "word-igcse"
OUT.mkdir(parents=True, exist_ok=True)
WB = "#185abd"          # Word blue
ALT = {}                # file name without .svg -> alt text (also the <title>)


def write(name, alt, parts, h=480, w=640):
    ALT[name] = alt
    (OUT / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")


def pic(name, alt, parts):
    write(name, alt, parts, h=340, w=480)


def rect(x, y, w, h, fill="#ffffff", line=LINE, sw=2, rx=3, dash=None):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{line}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"


def left(x, y, s, size=20, **kw):
    return text(x, y, s, size=size, anchor="start", **kw)


def right(x, y, s, size=20, **kw):
    return text(x, y, s, size=size, anchor="end", **kw)


def head(s, y=40, size=27):
    return text(320, y, s, size=size, bold=True)


def line(x1, y1, x2, y2, col="#94a3b8", sw=3, dash=None):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="{sw}" fill="none" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"


def rows(x, y, w, n, gap=16, last=0.6, col="#94a3b8", sw=5):
    """Grey lines that stand for text."""
    return [line(x, y + k * gap, x + (w * last if k == n - 1 else w), y + k * gap, col, sw) for k in range(n)]


def sheet(x, y, w, h, blue=False):
    return rect(x, y, w, h, line=WB if blue else LINE, sw=4 if blue else 3)


def num(x, y, n, r=17):
    return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>', text(x, y + 7, str(n), size=20, bold=True, fill="#ffffff")]


def tick(x, y, s=1):
    return f'<path d="M{x} {y}l{8 * s} {9 * s}l{15 * s} {-19 * s}" fill="none" stroke="{GREEN[1]}" stroke-width="{5 * s}" stroke-linecap="round" stroke-linejoin="round"/>'


def cross(x, y, s=1):
    return f'<path d="M{x} {y}l{16 * s} {16 * s}m0 {-16 * s}l{-16 * s} {16 * s}" fill="none" stroke="{RED[1]}" stroke-width="{5 * s}" stroke-linecap="round"/>'


def card(x, y, w, h, col, title, *lines, size=20, tsize=23):
    return [box(x, y, w, h, col, rx=10), left(x + 18, y + 32, title, tsize, bold=True), *[left(x + 18, y + 60 + k * 27, t, size) for k, t in enumerate(lines)]]


def section_1():
    pic("section-1-set-up-the-document", "A page with a header in two parts, lines of text, and a footer that shows the file name and Page 1 of 3", [
        sheet(110, 14, 260, 312, True), left(126, 44, "Sam Reed", 17), right(354, 44, "ZZ999", 17), line(126, 54, 354, 54, WB, 2), text(240, 96, "Clock Museum", 24, bold=True),
        *rows(126, 126, 228, 9), line(126, 286, 354, 286, WB, 2), left(126, 310, "museum.docx", 16), right(354, 310, "Page 1 of 3", 16)])
    p = [head("The document task")]
    for k, (a, b, col) in enumerate([("1. Open", "Open the source file and save it as a Word file", BLUE), ("2. Set up", "Margins, header, footer, page numbers", GREEN), ("3. Style", "Create and apply the house styles", AMBER), ("4. Lay out", "Columns, lists, tables and pictures", PURPLE), ("5. Check", "Proofread, look at every page, save", RED)]):
        y = 58 + k * 84
        p += [box(40, y, 560, 62, col, rx=10), left(60, y + 40, a, 23, bold=True), left(196, y + 40, b, 19)]
        if k < 4:
            p.append(arrow(f"M320 {y + 63}V{y + 81}", width=4))
    write("document-task-steps", "The document task in five steps, from top to bottom. 1, Open the source file and save it as a Word file. 2, Set up the margins, header, footer and page numbers. 3, Style: create and apply the house styles. 4, Lay out the columns, lists, tables and pictures. 5, Check: proofread, look at every page, save", p)
    p = [head("Exam words and what to do")]
    for k, (a, b, col) in enumerate([("Set the font to Arial, 14 point", "Select, then choose the font and size", BLUE), ("Make the word bold", "Select the word, then Ctrl + B", GREEN), ("CO2 with the 2 as a subscript", "Select only the 2, then Subscript", AMBER), ("Replace all occurrences of ...", "Ctrl + H, then Replace All", PURPLE), ("Set the left margin to 3 cm", "Layout > Margins > Custom Margins", RED)]):
        y = 60 + k * 82
        p += [box(24, y, 592, 72, col, rx=10), left(42, y + 30, a, 21, bold=True), left(42, y + 57, b, 19)]
    write("exam-words", "Five exam instructions, each with what to do. Set the font to Arial, 14 point: select, then choose the font and size. Make the word bold: select the word, then press Ctrl and B. CO2 with the 2 as a subscript: select only the 2, then Subscript. Replace all occurrences: Ctrl and H, then Replace All. Set the left margin to 3 cm: Layout, Margins, Custom Margins", p)
    write("open-rtf-save-docx", "On the left a file called cave.rtf, the source file. An arrow goes to the Save As box, with the file name CAVE GUIDE and the type Word Document. A second arrow goes to the new file CAVE GUIDE.docx. The source file stays as it was", [
        head("Open one file, save a new one"), sheet(24, 90, 130, 160), text(89, 130, "cave", 24, bold=True), *rows(40, 158, 98, 4), text(89, 280, ".rtf", 24, bold=True, fill=WB), text(89, 312, "the source file", 18), text(89, 336, "does not change", 18), arrow("M162 170H196", width=5),
        rect(206, 72, 240, 226, "#f8fafc", WB, 3, 8), f'<path d="M207 104V80a8 8 0 0 1 8-8h222a8 8 0 0 1 8 8v24z" fill="{WB}"/>', left(222, 95, "Save As", 19, bold=True, fill="#ffffff"),
        left(222, 132, "File name", 18), rect(222, 140, 208, 36), left(232, 165, "CAVE GUIDE", 19, bold=True), left(222, 206, "Save as type", 18), rect(222, 214, 208, 36, "#dbeafe", WB, 3), left(232, 238, "Word (*.docx)", 19, bold=True), rect(352, 260, 78, 30, WB, WB), text(391, 282, "Save", 18, bold=True, fill="#ffffff"),
        arrow("M454 170H488", width=5), sheet(498, 90, 130, 160, True), text(563, 130, "CAVE", 22, bold=True), *rows(514, 158, 98, 4), text(563, 280, ".docx", 24, bold=True, fill=WB), text(563, 312, "your new file", 18),
        box(24, 372, 592, 84, AMBER), left(44, 406, "Copy the name exactly: capital letters, spaces and all.", 20, bold=True), left(44, 438, "CAVE GUIDE is not the same as Cave Guide.", 20)])
    write("three-places", "A footer with three places. Left lines up with the left margin, center is in the middle, and right lines up with the right margin. Below, Insert Alignment Tab moves from one place to the next", [
        head("Three places in one line"), sheet(40, 62, 560, 214, True), line(110, 62, 110, 276, "#64748b", 2, "7 6"), line(530, 62, 530, 276, "#64748b", 2, "7 6"), line(320, 256, 320, 276, "#64748b", 2, "7 6"), *rows(110, 96, 420, 5),
        left(114, 244, "cave.docx", 20, bold=True), text(320, 244, "Page 1 of 2", 20, bold=True), right(526, 244, "26/12/2026", 20, bold=True),
        text(110, 306, "left margin", 19), text(320, 306, "center", 19), text(530, 306, "right margin", 19), box(40, 336, 270, 118, GREEN), left(58, 370, "Right", 22, bold=True), left(58, 400, "Insert Alignment Tab,", 19), left(58, 426, "or press Tab in the footer", 19), box(330, 336, 270, 118, RED), left(348, 370, "Wrong", 22, bold=True), left(348, 400, "Lots of spaces between", 19), left(348, 426, "the three parts", 19)])
    write("field-and-code", "A field has two faces. The result is what you see, such as museum.docx. The code is the instruction behind it, FILENAME in curly brackets. Alt and F9 switch between them. F9 updates the result", [
        head("A field has two faces"), box(24, 70, 270, 150, BLUE), text(159, 106, "The result", 23, bold=True), rect(44, 130, 230, 54, "#e7eaee"), text(159, 165, "museum.docx", 25, bold=True), box(346, 70, 270, 150, PURPLE), text(481, 106, "The field code", 23, bold=True), rect(366, 130, 230, 54, "#e7eaee"), text(481, 165, "{ FILENAME }", 25, bold=True),
        arrow("M300 132H338", width=4), arrow("M340 172H302", width=4), text(320, 262, "Alt + F9 switches between the two", 22, bold=True), *card(24, 292, 592, 74, GREEN, "F9 updates the field you clicked", "Use it after you save with a new name."), *card(24, 380, 592, 74, AMBER, "Update automatically", "Tick this box, and the date changes to today's date.")])
    write("current-position", "The same footer, Sam Reed, twice. With Page Number, Bottom of Page, the name is gone and only a number is left. With Current Position, the name stays and Page 1 of 3 is added on the right", [
        head("Which Page Number choice?"), text(320, 78, "Before", 21, bold=True), rect(110, 90, 420, 50, line=LINE, sw=3), left(126, 122, "Sam Reed", 21), arrow("M220 146L170 180", width=5), arrow("M420 146L470 180", width=5),
        box(20, 192, 290, 176, RED), text(165, 226, "Bottom of Page", 22, bold=True), rect(36, 246, 258, 50), text(165, 278, "1", 22, bold=True), left(36, 330, "The name has gone.", 20), cross(262, 318, 1.2), box(330, 192, 290, 176, GREEN), text(475, 226, "Current Position", 22, bold=True), rect(346, 246, 258, 50), left(356, 278, "Sam Reed", 19), right(596, 278, "Page 1 of 3", 19, bold=True), left(346, 330, "The name is still there.", 20), tick(578, 324, 1),
        text(320, 414, "Click where the number should go first.", 21, bold=True), text(320, 444, "Then choose Current Position.", 21)])


SERIF = "Georgia, 'Times New Roman', Times, serif"


def ser(x, y, s, size=20, anchor="start", **kw):
    return text(x, y, s, size=size, anchor=anchor, **kw).replace("<text ", f'<text font-family="{SERIF}" ', 1)


def section_2():
    pic("section-2-house-styles", "Three pages with the same dark blue heading and the same body text, beside a list with the styles LC-Title and LC-Body", [
        *[q for x, y in ((190, 20), (170, 44), (150, 68)) for q in (sheet(20 + x - 150, y, 190, 240, x == 150), *([left(36 + x - 150, y + 36, "Clocks", 24, bold=True, fill="#002060")] if x == 150 else []), *rows(36 + x - 150, y + 60, 158, 9, 18))],
        box(276, 110, 190, 150, BLUE), left(292, 144, "LC-Title", 22, bold=True), left(292, 180, "LC-Subhead", 22), left(292, 214, "LC-Body", 22), left(292, 246, "LC-Table", 22)])
    p = [head("One house style, every document")]
    for k, (n, w) in enumerate([("Guide", "clock.docx"), ("Letter", "letter.docx"), ("Poster", "poster.docx")]):
        x = 24 + k * 202
        p += [sheet(x, 62, 188, 210, True), left(x + 16, 100, n, 27, bold=True, fill="#002060"), *rows(x + 16, 126, 156, 7, 19)]
    p += [text(320, 304, "Same fonts, same sizes, same spacing", 21, bold=True), *card(24, 322, 288, 134, GREEN, "For the reader", "It looks professional.", "It is easy to read.", "You know who wrote it."), *card(328, 322, 288, 134, BLUE, "For the company", "Everybody works", "in the same way.", "It saves time.")]
    write("house-style-documents", "A guide, a letter and a poster with the same heading color, fonts and spacing. For the reader: it looks professional, it is easy to read, and you know who wrote it. For the company: everybody works in the same way, and it saves time", p)
    p = [head("Read a style table"), box(24, 58, 288, 130, BLUE), ser(168, 128, "Clock", 58, "middle", bold=True), text(168, 172, "serif: small feet", 20), box(328, 58, 288, 130, GREEN), text(472, 128, "Clock", 58, bold=True), text(472, 172, "sans serif: no feet", 20)]
    for k, (a, b) in enumerate([("24 pt", "the font size is 24"), ("enhancement: bold", "bold on, italic and underline off"), ("enhancement: none", "bold, italic and underline all off"), ("line spacing: 1.5", "Multiple, at 1.5"), ("space after: 6 pt", "After: 6 pt")]):
        y = 204 + k * 53
        p += [rect(24, y, 592, 46, "#f8fafc"), left(40, y + 31, a, 20, bold=True), arrow(f"M262 {y + 24}H290", width=4), left(304, y + 31, b, 20)]
    write("read-a-style-table", "Serif letters have small feet and sans serif letters do not. Below, words from a style table and their meaning. 24 pt: the font size is 24. Enhancement bold: bold on, italic and underline off. Enhancement none: all three off. Line spacing 1.5: Multiple at 1.5. Space after 6 pt: After 6 pt", p)
    write("new-style-box", "The box Create New Style from Formatting. 1, Name: LC-Title. 2, Style based on: Normal. 3, the font, the size and the letters B, I and U. 4, the Format button, which opens Paragraph", [
        rect(40, 20, 560, 440, "#f8fafc", WB, 4, 8), f'<path d="M42 58V28a8 8 0 0 1 8-8h540a8 8 0 0 1 8 8v30z" fill="{WB}"/>', left(58, 46, "Create New Style from Formatting", 21, bold=True, fill="#ffffff"),
        left(60, 100, "Name", 20), rect(250, 74, 290, 38, line=WB, sw=3), left(264, 100, "LC-Title", 21, bold=True), left(60, 152, "Style based on", 20), rect(250, 126, 290, 38), left(264, 152, "Normal", 21),
        rect(60, 188, 210, 40), left(74, 215, "Georgia", 21), rect(282, 188, 66, 40), text(315, 215, "24", 21), *[q for k, c in enumerate("BIU") for q in (rect(362 + k * 48, 188, 42, 40, "#dbeafe" if c == "B" else "#ffffff"), text(383 + k * 48, 216, c, 22, bold=c == "B", italic=c == "I"))],
        rect(60, 250, 480, 130), ser(300, 330, "Sample Text", 46, "middle", bold=True), rect(60, 402, 130, 42, "#dbeafe", WB, 3), left(76, 430, "Format", 21, bold=True), rect(440, 402, 100, 42, WB, WB), text(490, 430, "OK", 21, bold=True, fill="#ffffff"), left(206, 430, "opens Paragraph", 19),
        *num(568, 94, 1), *num(568, 146, 2), *num(568, 208, 3), *num(40, 424, 4)])
    write("line-spacing-in-points", "Two paragraphs with their spacing. Before is the space above a paragraph, After is the space below it, and line spacing is the space between the lines inside it. Multiple 1 is single, 1.5 is one and a half lines, 2 is double", [
        head("Three kinds of space"), sheet(40, 62, 330, 270, True), rect(56, 76, 298, 28, AMBER[0], AMBER[1], 1), text(205, 97, "Before: 12 pt", 18, bold=True), *rows(60, 124, 290, 4, 24, 0.7), rect(56, 210, 298, 22, GREEN[0], GREEN[1], 1), text(205, 227, "After: 6 pt", 18, bold=True), *rows(60, 254, 290, 3, 24, 0.5),
        line(392, 124, 392, 148, WB, 4), left(408, 143, "line spacing", 20, bold=True), left(408, 226, "between", 19), left(408, 250, "paragraphs", 19),
        *[q for k, (a, b) in enumerate([("Multiple 1", "single"), ("Multiple 1.5", "one and a half"), ("Multiple 2", "double")]) for q in (box(24 + k * 202, 356, 188, 100, BLUE), text(118 + k * 202, 396, a, 22, bold=True), text(118 + k * 202, 430, b, 20))]])
    write("based-on-normal", "Normal is at the top with Aptos, 12 pt and 8 pt after. LC-Body is based on it. It takes every setting from Normal, until you change it: the font is now Calibri and the size 11, but 8 pt after is still there", [
        head("Based on Normal"), box(150, 60, 340, 92, BLUE), text(320, 94, "Normal", 24, bold=True), text(320, 128, "Aptos, 12 pt, 8 pt after", 21), arrow("M320 156V196", width=5), left(338, 184, "LC-Body starts with all of this", 19),
        box(90, 206, 460, 152, GREEN), text(320, 240, "LC-Body", 24, bold=True), left(116, 274, "Calibri, 11 pt", 21, bold=True), left(330, 274, "you changed this", 20), left(116, 310, "8 pt after", 21, bold=True, fill=RED[1]), left(330, 310, "still from Normal!", 20, fill=RED[1]), left(116, 344, "Check every setting, also the ones you did not touch.", 17),
        text(320, 400, "If the table says 6 pt after, you must type 6.", 21, bold=True), text(320, 434, "If it says no enhancement, turn Bold off.", 21)])
    write("style-or-by-hand", "Two paragraphs that look the same. The first has the style LC-Subhead. The second is Normal text that somebody made bold by hand. After the style changes to dark red, only the first one changes", [
        head("They look the same, but ..."), text(170, 80, "Before", 21, bold=True), text(480, 80, "After the style changes", 21, bold=True), sheet(24, 94, 290, 170), sheet(326, 94, 290, 170, True),
        left(40, 134, "The long hall", 25, bold=True), *rows(40, 158, 258, 2), left(40, 214, "The workshop", 25, bold=True), *rows(40, 238, 258, 2), left(342, 134, "The long hall", 25, bold=True, fill=RED[1]), *rows(342, 158, 258, 2), left(342, 214, "The workshop", 25, bold=True), *rows(342, 238, 258, 2),
        *card(24, 286, 592, 78, GREEN, "The long hall has the style LC-Subhead", "It changes with the style."), *card(24, 378, 592, 78, RED, "The workshop is Normal text, made bold by hand", "The style cannot change it. It earns no marks.")])


def cols2(x, y, w, h, n=2, gap=16, g=15):
    cw = (w - gap * (n - 1)) / n
    return [q for k in range(n) for q in rows(x + k * (cw + gap), y, cw, int(h // g), g, 0.7, sw=4)]


def section_3():
    pic("section-3-columns-and-breaks", "A page with a title and one wide paragraph, a dotted line that says Section Break, and two columns of text under it", [
        sheet(110, 12, 260, 316, True), text(240, 48, "Museum News", 25, bold=True), *rows(128, 72, 224, 3), line(128, 124, 352, 124, WB, 2, "3 5"), text(240, 144, "Section Break", 17, fill=WB), *cols2(128, 168, 224, 150)])
    p = [head("Which break do I need?")]
    for k, (a, b, col) in enumerate([("Page", "The rest starts on a new page. Same layout.", GREY), ("Column", "The rest starts at the top of the next column.", GREEN), ("Section: Next Page", "New page and new layout, such as landscape.", AMBER), ("Section: Continuous", "Same page, new layout, such as two columns.", BLUE)]):
        y = 62 + k * 82
        p += [box(24, y, 592, 72, col, rx=10), left(42, y + 30, a, 22, bold=True), left(42, y + 58, b, 20)]
    p += [text(320, 418, "Does the layout change? Use a section break.", 21, bold=True), text(320, 448, "Does only the place change? Use a page or column break.", 20)]
    write("which-break", "Four kinds of breaks. Page: the rest starts on a new page, with the same layout. Column: the rest starts at the top of the next column. Section, Next Page: a new page and a new layout, such as landscape. Section, Continuous: the same page, but a new layout, such as two columns. If the layout changes, use a section break. If only the place changes, use a page or column break", p)
    write("sections-of-a-page", "One page with three sections. Section 1 has the title in one column. Section 2 has two columns. Section 3 has one column again. A continuous section break stands between them", [
        head("One page, three sections"), sheet(40, 58, 330, 400, True), text(205, 100, "Museum News", 27, bold=True), *rows(60, 122, 290, 2), line(56, 158, 354, 158, WB, 3, "4 6"), *cols2(60, 180, 290, 170, gap=24, g=17), line(56, 360, 354, 360, WB, 3, "4 6"), *rows(60, 386, 290, 4),
        *[q for y, h, a, b, col in ((62, 86, "Section 1", "one column", BLUE), (166, 184, "Section 2", "two columns", GREEN), (368, 86, "Section 3", "one column", BLUE)) for q in (box(392, y, 224, h, col, rx=10), text(504, y + h / 2 - 4, a, 23, bold=True), text(504, y + h / 2 + 24, b, 20))]])
    write("space-between-columns", "Two columns of 7 centimeters with 2 centimeters between them. The spacing is the empty space in the middle. The Columns box has fields for the number, the width and the spacing", [
        head("Spacing is the gap in the middle"), sheet(60, 60, 520, 210, True), *cols2(96, 88, 448, 170, gap=70, g=19), f'<rect x="286" y="76" width="68" height="184" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="2"/>', text(320, 162, "2 cm", 23, bold=True), text(190, 302, "7 cm", 22, bold=True), text(450, 302, "7 cm", 22, bold=True), line(98, 282, 284, 282, LINE, 3), line(356, 282, 542, 282, LINE, 3),
        rect(60, 330, 520, 130, "#f8fafc", WB, 3, 8), left(78, 362, "Number of columns", 20), rect(290, 340, 60, 32), text(320, 363, "2", 20, bold=True), left(78, 402, "Spacing", 20), rect(290, 380, 90, 32, "#fef3c7", AMBER[1]), text(335, 403, "2 cm", 20, bold=True), left(78, 442, "Apply to", 20), rect(290, 420, 180, 32), left(302, 443, "Selected text", 20, bold=True)])
    write("unequal-columns", "Left, two columns with different widths, 10 centimeters and 5 centimeters, with 1 centimeter between them. The widths and the spacing together must be the width of the text, 16 centimeters. Right, a column break moves the heading to the top of the second column", [
        head("Your own widths, your own break"), sheet(24, 60, 288, 250, True), *rows(40, 86, 162, 12, 18, sw=4), *rows(222, 86, 74, 12, 18, sw=4), text(121, 336, "10 cm", 20, bold=True), text(259, 336, "5 cm", 20, bold=True), sheet(328, 60, 288, 250, True), *rows(344, 86, 122, 5, 18, sw=4), line(344, 176, 466, 176, WB, 3, "3 5"), text(405, 200, "Column Break", 17, fill=WB), left(484, 96, "Next part", 20, bold=True), *rows(484, 116, 116, 9, 18, sw=4), arrow("M475 176V108", width=3),
        text(472, 336, "starts at the top", 20, bold=True), box(24, 360, 592, 96, AMBER), left(44, 396, "10 cm + 1 cm space + 5 cm = 16 cm", 24, bold=True), left(44, 432, "It must fit between the margins.", 21)])
    write("one-landscape-page", "Three pages. Page 1 is portrait, page 2 is landscape with a wide table, page 3 is portrait again. A next page section break stands before and after the landscape page", [
        head("One wide page in the middle"), sheet(24, 120, 130, 184), *rows(38, 146, 102, 9, 17, sw=4), sheet(228, 146, 184, 130, True), *[rect(242 + a * 39, 164 + b * 24, 39, 24) for a in range(4) for b in range(4)], sheet(486, 120, 130, 184), *rows(500, 146, 102, 9, 17, sw=4),
        line(191, 92, 191, 322, WB, 4, "5 7"), line(449, 92, 449, 322, WB, 4, "5 7"), text(89, 336, "portrait", 20, bold=True), text(320, 336, "landscape", 20, bold=True), text(551, 336, "portrait", 20, bold=True), text(191, 78, "break", 19, fill=WB, bold=True), text(449, 78, "break", 19, fill=WB, bold=True),
        *card(24, 362, 592, 94, BLUE, "Two breaks: Section Breaks > Next Page", "One before the wide page, and one after it.")])
    write("margins-and-gutter", "Two pages of a booklet that are joined at the left. Without a gutter, some letters disappear in the join. With a gutter of 1 centimeter there is extra space at the edge where the pages are joined", [
        head("The gutter keeps the text visible"), text(165, 80, "No gutter", 22, bold=True), text(475, 80, "Gutter: 1 cm", 22, bold=True), sheet(40, 94, 250, 260), f'<rect x="40" y="94" width="46" height="260" fill="{GREY[0]}" stroke="{LINE}" stroke-width="2"/>', *rows(66, 124, 196, 12, 19, sw=4), sheet(350, 94, 250, 260, True), f'<rect x="350" y="94" width="46" height="260" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="2"/>', *rows(422, 124, 150, 12, 19, sw=4),
        *[rect(x + 14, y, 18, 6, INK, INK, 1, 0) for x in (40, 350) for y in (150, 296)], left(56, 386, "Text is lost in the join.", 20), cross(264, 372, 1), left(366, 386, "All the text is there.", 20), tick(564, 380), text(320, 440, "Word adds the gutter to the left margin.", 21, bold=True)])


def ruler(x, y, w, n, step):
    return [rect(x, y, w, 26, "#f1f5f9", LINE, 2, 2), *[q for k in range(1, n) for q in (text(x + k * step, y + 19, str(k), 15), )]]


def section_4():
    pic("section-4-paragraphs-tabs-and-lists", "A price list with names on the left and prices lined up at the decimal point, and a list with square bullets", [
        sheet(70, 14, 340, 312, True), text(240, 52, "Museum Shop", 25, bold=True), *[q for k, (a, b) in enumerate([("Map", "2.50"), ("Pocket clock", "14.75"), ("Pencil", "0.80")]) for q in (left(92, 94 + k * 32, a, 20), right(340, 94 + k * 32, b, 20, bold=True))], line(315, 66, 315, 76, WB, 3), line(315, 166, 315, 176, WB, 3),
        *[q for k, a in enumerate(["Open every day", "Pay by card", "Ask for a bag"]) for q in (rect(112, 208 + k * 36, 11, 11, INK, INK, 1, 0), left(138, 221 + k * 36, a, 20))]])
    write("paragraph-box", "The Paragraph box. Indentation has Left, Right and Special. Spacing has Before, After and Line spacing with the number at At. The small arrow in the corner of the Paragraph group opens it", [
        rect(40, 20, 560, 330, "#f8fafc", WB, 4, 8), f'<path d="M42 58V28a8 8 0 0 1 8-8h540a8 8 0 0 1 8 8v30z" fill="{WB}"/>', left(58, 46, "Paragraph", 22, bold=True, fill="#ffffff"),
        left(60, 94, "Indentation", 21, bold=True), *[q for (x, y, a, b) in ((60, 134, "Left:", "1 cm"), (60, 178, "Right:", "0 cm"), (330, 134, "Special:", "Hanging"), (330, 178, "By:", "1.5 cm")) for q in (left(x, y, a, 20), rect(x + 90, y - 25, 130, 36), left(x + 102, y, b, 20))],
        left(60, 228, "Spacing", 21, bold=True), *[q for (x, y, a, b) in ((60, 268, "Before:", "12 pt"), (60, 312, "After:", "6 pt"), (330, 268, "Line:", "Multiple"), (330, 312, "At:", "1.25")) for q in (left(x, y, a, 20), rect(x + 90, y - 25, 130, 36, "#dbeafe"), left(x + 102, y, b, 20, bold=True))],
        rect(40, 372, 240, 88), text(150, 444, "Paragraph", 20), line(40, 416, 280, 416, LINE, 2), f'<path d="M250 428h12v12m0 0l-14 -14" fill="none" stroke="{WB}" stroke-width="4"/>', f'<circle cx="256" cy="434" r="20" fill="none" stroke="{RED[1]}" stroke-width="4"/>', left(304, 410, "Click the small arrow in the", 21), left(304, 440, "corner of the group to open it.", 21)])
    p = [head("Where do the lines start?")]
    for k, (n, a, b, col) in enumerate([("Left indent", 40, 40, BLUE), ("First line indent", 40, 0, GREEN), ("Hanging indent", 0, 40, AMBER)]):
        y = 62 + k * 136
        p += [box(24, y, 592, 124, col, rx=10), left(42, y + 34, n, 23, bold=True), rect(272, y + 12, 328, 100), line(290, y + 18, 290, y + 106, "#94a3b8", 2, "4 5"), *[line(290 + (a if j == 0 else b), y + 30 + j * 21, 580 if j < 3 else 470, y + 30 + j * 21, INK, 6) for j in range(4)],
              left(42, y + 66, ("All the lines move in.", "Only line 1 moves in.", "Line 1 stays, the")[k], 19), left(42, y + 92, ("", "", "others move in.")[k], 19)]
    write("three-indents", "Three paragraphs beside the left margin. Left indent: all the lines move in. First line indent: only line 1 moves in. Hanging indent: line 1 stays at the margin, and the other lines move in", p)
    p = [head("Four kinds of tab stops"), sheet(24, 60, 592, 214, True)]
    for x, n, ws, an in ((60, "Left", ("Map", "Pencil", "Clock"), "start"), (226, "Center", ("red", "yellow", "blue"), "middle"), (392, "Right", ("9", "120", "48"), "end")):
        p += [line(x, 102, x, 118, WB, 3), line(x, 238, x, 260, WB, 3), text(x, 92, n, 20, bold=True, anchor=an if an != "middle" else "middle"), *[text(x, 142 + k * 42, w, 22, anchor=an) for k, w in enumerate(ws)]]
    p += [line(530, 102, 530, 118, WB, 3), line(530, 238, 530, 260, WB, 3), text(530, 92, "Decimal", 20, bold=True), *[q for k, (a, b) in enumerate((("2", "50"), ("0", "8"), ("14", "75"))) for q in (right(527, 142 + k * 42, a, 22), left(527, 142 + k * 42, "." + b, 22))]]
    for k, (a, b) in enumerate([("Left", "The text starts at the stop."), ("Center", "The middle of the text is at the stop."), ("Right", "The text ends at the stop."), ("Decimal", "The decimal points are at the stop.")]):
        p += [left(40, 316 + k * 40, a, 21, bold=True), left(150, 316 + k * 40, b, 21)]
    write("four-tab-stops", "Four columns of text, each with another kind of tab stop. Left: the text starts at the stop. Center: the middle of the text is at the stop. Right: the text ends at the stop. Decimal: the decimal points of the numbers are at the stop", p)
    write("bullet-position", "A bullet list beside a ruler. The bullet is 1.5 centimeters from the left margin, and the text starts at 2.5 centimeters. The box Adjust List Indents has Bullet position 1.5 cm and Text indent 2.5 cm", [
        head("Bullet at 1.5 cm, text at 2.5 cm"), sheet(24, 60, 592, 210, True), line(60, 60, 60, 270, "#64748b", 2, "5 5"), *ruler(60, 74, 530, 5, 110), line(225, 100, 225, 250, RED[1], 2, "4 5"), line(335, 100, 335, 250, WB, 2, "4 5"),
        *[q for k, w in enumerate(("Clocks", "Watches", "Bells")) for q in (rect(225, 128 + k * 40, 13, 13, INK, INK, 1, 0), left(335, 142 + k * 40, w, 23))], left(66, 142, "margin", 17), arrow("M62 200H219", RED[1], width=3), left(110, 192, "1.5 cm", 19, bold=True, fill=RED[1]),
        rect(100, 296, 440, 164, "#f8fafc", WB, 3, 8), left(120, 328, "Adjust List Indents", 21, bold=True), left(120, 372, "Bullet position:", 20), rect(300, 346, 120, 38, "#fee2e2", RED[1]), left(314, 372, "1.5 cm", 20, bold=True), left(120, 424, "Text indent:", 20), rect(300, 398, 120, 38, "#dbeafe", WB), left(314, 424, "2.5 cm", 20, bold=True)])
    p = [head("Choose how the list counts")]
    for k, (n, m) in enumerate([("1, 2, 3", ("1.", "2.", "3.")), ("a, b, c", ("a.", "b.", "c.")), ("i, ii, iii", ("i.", "ii.", "iii."))]):
        x = 24 + k * 202
        p += [sheet(x, 62, 188, 190, k == 2), text(x + 94, 96, n, 23, bold=True), *[q for j, w in enumerate(m) for q in (left(x + 24, 140 + j * 40, w, 22, bold=True), line(x + 66, 133 + j * 40, x + 164, 133 + j * 40, "#94a3b8", 5))]]
    p += [sheet(24, 274, 288, 186), left(44, 310, "1.  Before the race", 21, bold=True), left(82, 342, "a.  Fold the boat", 20), left(82, 372, "b.  Write your name", 20), left(44, 406, "2.  On the day", 21, bold=True), left(82, 438, "a.  Come at nine", 20), *card(328, 274, 288, 186, GREEN, "A sub-list", "Click Increase Indent.", "The sub-list has its", "own kind of number,", "and it starts again at a.")]
    write("number-formats", "Three lists that count in different ways: 1, 2, 3, then a, b, c, then i, ii, iii. Below, a numbered list with a sub-list that counts a, b under each number", p)
    write("sort-and-drop-cap", "Left, a list in any order, tree, boat, lamp, bell, and the same list sorted in ascending order: bell, boat, lamp, tree. Right, a paragraph that starts with a drop cap, a letter T that is three lines high", [
        head("Sort a list, and start with a big letter"), sheet(24, 64, 130, 210), *[left(44, 108 + k * 44, w, 23) for k, w in enumerate(("tree", "boat", "lamp", "bell"))], arrow("M162 168H196", width=5), sheet(206, 64, 130, 210, True), *[left(226, 108 + k * 44, w, 23, bold=True) for k, w in enumerate(("bell", "boat", "lamp", "tree"))], text(180, 304, "Ascending: A to Z", 20, bold=True),
        sheet(356, 64, 260, 210, True), text(400, 160, "T", 92, bold=True, fill=WB), *[line(442, 96 + k * 26, 596, 96 + k * 26, "#94a3b8", 6) for k in range(3)], *rows(376, 188, 220, 4, 22, sw=6), text(486, 304, "Drop cap: 3 lines", 20, bold=True),
        *card(24, 330, 288, 126, BLUE, "Ascending", "A to Z, 1 to 9", "the oldest date first"), *card(328, 330, 288, 126, AMBER, "Descending", "Z to A, 9 to 1", "the newest date first")])


def grid(x, y, ws, h, data, size=20, bold0=True, sw=2, outer=2, fill0="#dbeafe", anchor=None, hidden=False):
    """A table: column widths ws, row height h, rows of words."""
    W, H = sum(ws), h * len(data)
    p = [rect(x, y, W, H, "#ffffff", "#ffffff", 0, 0), rect(x, y, W, h, fill0, fill0, 0, 0)]
    if not hidden:
        p += [line(x, y + k * h, x + W, y + k * h, INK, sw) for k in range(1, len(data))] + [line(x + sum(ws[:k]), y, x + sum(ws[:k]), y + H, INK, sw) for k in range(1, len(ws))]
    for r, row_ in enumerate(data):
        for c, t in enumerate(row_):
            p.append(left(x + sum(ws[:c]) + 10, y + r * h + h / 2 + size * 0.35, t, size, bold=r == 0 and bold0))
    return p + ([rect(x, y, W, H, "none", INK, outer, 0)] if outer else [])


def section_5():
    pic("section-5-tables-the-exam-way", "A table of tickets with a thick line around it, thin lines inside and a shaded header row", [
        sheet(50, 14, 380, 312, True), text(240, 54, "Tickets", 26, bold=True), *grid(78, 76, [184, 140], 48, [("Ticket", "Price"), ("Day ticket", "6.50"), ("Night tour", "12.00"), ("Family", "15.00")], 22, outer=6), *rows(78, 292, 324, 2, 16, sw=6)])
    write("csv-to-table", "A csv file has one row on each line, with commas between the cells. Text from File puts it on the page, and Convert Text to Table makes a table with three columns", [
        head("From commas to cells"), rect(24, 62, 270, 158, "#f8fafc", LINE, 3, 4), left(40, 94, "tickets.csv", 20, bold=True, fill=WB), *[left(40, 128 + k * 32, t, 20) for k, t in enumerate(("Ticket,Price,Places", "Day ticket,6.50,80", "Night tour,12.00,20"))],
        arrow("M306 140H346", width=5), *grid(358, 82, [112, 74, 72], 40, [("Ticket", "Price", "Places"), ("Day ticket", "6.50", "80"), ("Night tour", "12.00", "20")], 18), text(487, 226, "each comma: a new cell", 19),
        *card(24, 244, 592, 106, BLUE, "1. Text from File", "Insert > Object (small arrow) > Text from File", "Show All Files to see the .csv file."), *card(24, 360, 592, 106, GREEN, "2. Convert Text to Table", "Select the lines. Insert > Table > Convert Text to Table.", "Separate text at: Commas.")])
    write("sort-whole-rows", "A table of clocks before and after a sort by year. Every row stays together: the name, the room and the year of a clock move as one", [
        head("Sort by year: the whole row moves"), text(160, 80, "before", 21), *grid(24, 92, [100, 90, 80], 42, [("Clock", "Room", "Year"), ("Dragon", "Tower", "1788"), ("Cuckoo", "Cafe", "1902"), ("Sundial", "Garden", "950")], 19), arrow("M302 176H338", width=5),
        text(482, 80, "after", 21), *grid(346, 92, [100, 90, 80], 42, [("Clock", "Room", "Year"), ("Sundial", "Garden", "950"), ("Dragon", "Tower", "1788"), ("Cuckoo", "Cafe", "1902")], 19),
        *card(24, 290, 288, 170, GREEN, "Right", "Click in the table.", "Tick Header row.", "Choose the column,", "the type and the order."), *card(328, 290, 288, 170, RED, "Wrong", "Cutting and pasting", "one column. The years", "then belong to the", "wrong clocks.")])
    write("rows-columns-split", "Left, a new row is added below the Night tour row. Right, one cell is split into two columns, and the other rows do not change", [
        head("Put it in exactly the right place"), text(160, 82, "Insert Below", 22, bold=True), *grid(24, 96, [150, 120], 42, [("Ticket", "Price"), ("Day ticket", "6.50"), ("Night tour", "12.00"), ("", ""), ("Family", "15.00")], 20), rect(27, 224, 264, 36, "#bbf7d0", GREEN[1], 3), text(159, 249, "new row", 19),
        text(484, 82, "Split Cells", 22, bold=True), *grid(348, 96, [110, 160], 42, [("Tour", "Times"), ("Tower", ""), ("Workshop", "14:00")], 20), line(538, 138, 538, 180, RED[1], 4), left(468, 166, "10:00", 18), left(548, 166, "11:30", 18), text(484, 250, "one cell, now two", 19),
        *card(24, 330, 592, 130, BLUE, "First click in the right cell", "Insert Above and Below, Left and Right count from your cursor.", "To delete, use Delete > Rows or Columns.", "The Delete key takes away only the words.")])
    write("borders-of-a-table", "Three tables. The first has a thick line outside and thin lines inside. The second has only the outside line. The third has no lines, only light dotted gridlines that do not print", [
        head("Outside lines and inside lines"), *[q for k, (n, m, o, i) in enumerate([("Outside 3 pt", "inside 0.5 pt", 7, 2), ("Outside 1.5 pt", "inside: no line", 4, 0), ("No lines", "gridlines do not print", 0, 0)]) for x in [24 + k * 202] for q in (
            *grid(x + 4, 74, [90, 90], 44, [("Day", "Open"), ("Monday", "10:00"), ("Friday", "12:00")], 19, sw=i, outer=o, hidden=not i), *([rect(x + 4, 74, 180, 132, "none", "#94a3b8", 1.5, 0, dash="3 4") if False else "", *[line(a, b, c, d, "#64748b", 1.5, "2 5") for a, b, c, d in ((x + 4, 74, x + 184, 74), (x + 4, 118, x + 184, 118), (x + 4, 162, x + 184, 162), (x + 4, 206, x + 184, 206), (x + 4, 74, x + 4, 206), (x + 94, 74, x + 94, 206), (x + 184, 74, x + 184, 206))]] if not o else []),
            text(x + 94, 240, n, 20, bold=True), text(x + 94, 266, m, 18))],
        *card(24, 300, 288, 160, BLUE, "Borders and Shading", "Choose the setting,", "the width of the line,", "and Apply to: Table."), *card(328, 300, 288, 160, AMBER, "Gridlines", "Hidden lines show as", "dots on the screen.", "They do not print.")])
    write("inside-a-cell", "A table row that is 2 centimeters high. The text of one cell is at the top, of one in the middle and of one at the bottom. The first cell of the table has text that reads up", [
        head("Where is the text in the cell?"), rect(24, 70, 592, 160, "#ffffff", INK, 3, 0), rect(24, 70, 70, 160, "#dbeafe", INK, 3, 0), '<g transform="translate(68 150) rotate(-90)">' + text(0, 0, "Opening", 22, bold=True) + "</g>",
        *[line(94 + k * 174, 70, 94 + k * 174, 230, INK, 2) for k in (1, 2)], text(181, 98, "Top", 23, bold=True), text(355, 158, "Center", 23, bold=True), text(529, 218, "Bottom", 23, bold=True),
        *card(24, 262, 188, 198, BLUE, "Row height", "At least 2 cm:", "the row can get", "taller for more", "text."), *card(226, 262, 188, 198, GREEN, "Vertical", "Top, center or", "bottom of the", "cell."), *card(428, 262, 188, 198, AMBER, "Direction", "Turn the text", "by 90 or 270", "degrees.")])
    def two(x, w, col, ok):
        return [sheet(x, 66, 288, 220), *rows(x + 18, 96, 116, 7, 26, sw=6), *rows(x + 154, 96, 116, 1, 26, sw=6), *rows(x + 154, 214, 116, 3, 26, sw=6), line(x + 144, 84, x + 144, 270, "#94a3b8", 2, "4 5"), *grid(x + 154, 116, [w / 2, w / 2], 26, [("Day", "Open"), ("Mon", "10:00"), ("Fri", "12:00")], 15, outer=3), (tick if ok else cross)(x + 266, 300)]
    write("fit-the-column", "Two pages with two columns of text. On the left page, the table is wider than its column and goes over the edge of the paper. On the right page, AutoFit Window makes the table as wide as the column", [
        head("The table must fit in its column"), *two(24, 176, RED, False), *two(328, 116, GREEN, True), left(40, 316, "Too wide", 21, bold=True), left(344, 316, "AutoFit Window", 21, bold=True),
        *card(24, 340, 288, 120, BLUE, "AutoFit Contents", "Each column is as wide", "as its words need."), *card(328, 340, 288, 120, GREEN, "AutoFit Window", "The table is as wide", "as the text column.")])
    write("space-below-a-table", "A table with a paragraph below it. A double arrow between them shows 12 points. The space is set as Before on the paragraph under the table", [
        head("12 pt of space below the table"), sheet(24, 62, 330, 398, True), *rows(52, 96, 274, 2, 24), *grid(52, 142, [150, 124], 40, [("Ticket", "Price"), ("Day ticket", "6.50"), ("Night tour", "12.00")], 20, outer=3), rect(168, 264, 16, 40, RED[1], RED[1], 0, 0), left(196, 288, "12 pt", 21, bold=True, fill=RED[1]), *rows(52, 316, 274, 5, 26),
        *card(372, 62, 244, 190, BLUE, "Click under it", "A table has no setting", "for the space under it.", "Click in the paragraph", "after the table."), *card(372, 268, 244, 192, GREEN, "Before: 12 pt", "Open the Paragraph", "box. Type 12 at Before.", "Do not press Enter:", "an empty line is wrong.")])


def use(name, x, y, w, h, more=""):
    """A picture of images/word-igcse/pic-....svg inside a diagram."""
    import re
    from pathlib import Path
    src = (Path(__file__).resolve().parent.parent / "images" / "word-igcse" / f"pic-{name}.svg").read_text(encoding="utf-8")
    box, inner = re.search(r'viewBox="([^"]+)"', src).group(1), re.search(r"<svg[^>]*>(.*)</svg>", src, re.S).group(1)
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{box}" preserveAspectRatio="none" {more}>{inner}</svg>'


def section_6():
    pic("section-6-images-and-other-objects", "A page with text around a picture of a clock tower on the right, and a round watch below", [
        sheet(60, 14, 360, 312, True), text(240, 52, "The Tower Clock", 25, bold=True), *rows(82, 84, 176, 6, 24, sw=6), use("tower", 276, 74, 118, 157), *rows(180, 252, 214, 3, 24, sw=6), use("watch", 84, 226, 80, 80)])
    write("exact-size", "Three pictures of a tram. The first has its first size. The second is smaller, with the same proportions. The third is stretched. Below, the Size box with Width 4.5 and Lock aspect ratio ticked", [
        head("Change the size, not the shape"), use("tram", 24, 74, 240, 160), text(144, 262, "9 cm x 6 cm", 21, bold=True), use("tram", 296, 154, 120, 80), text(356, 262, "4.5 x 3", 21, bold=True), tick(356, 126), use("tram", 460, 94, 70, 140), text(495, 262, "stretched", 21, bold=True), cross(570, 150),
        rect(24, 290, 592, 170, "#f8fafc", WB, 3, 8), left(44, 324, "Layout: Size", 21, bold=True), left(44, 368, "Width:", 20), rect(120, 342, 130, 38, "#dbeafe", WB), left(134, 368, "4.5 cm", 20, bold=True), left(300, 368, "Height:", 20), rect(384, 342, 130, 38), left(398, 368, "3 cm", 20),
        rect(44, 404, 26, 26, "#dbeafe", WB), '<path d="M49 417l6 7l11 -14" fill="none" stroke="#1d4ed8" stroke-width="4"/>', left(84, 424, "Lock aspect ratio: the other side follows", 20)])
    g = lambda t: f'transform="{t}"'   # noqa: E731
    def turned(name, x, y, w, h, how):
        return f'<g transform="translate({x} {y}) {how}">' + use(name, -w / 2, -h / 2, w, h) + "</g>"
    write("rotate-and-flip", "A tram that drives to the right. Flip Horizontal: it drives to the left, and its words are mirrored. Flip Vertical: it is upside down. Rotate Right 90 degrees: it points down", [
        head("Rotate turns. Flip makes a mirror picture."), use("tram", 24, 66, 180, 120), text(114, 212, "the first picture", 20, bold=True), turned("tram", 320, 126, 180, 120, "scale(-1 1)"), text(320, 212, "Flip Horizontal", 20, bold=True), turned("tram", 526, 126, 180, 120, "scale(1 -1)"), text(526, 212, "Flip Vertical", 20, bold=True),
        turned("tram", 100, 338, 180, 120, "rotate(90)"), text(100, 456, "Rotate Right 90\u00b0", 20, bold=True), *card(204, 246, 412, 100, BLUE, "Rotate", "The picture turns like a wheel.", "Type any angle in the Size box."), *card(204, 358, 412, 104, GREEN, "Flip", "Left and right, or top and bottom, change", "places. Words in the picture are mirrored.")])
    p = [head("How does the text go around it?")]
    for k, (n, y1) in enumerate([("In Line", 0), ("Square", 1), ("Tight", 2), ("Top and Bottom", 3)]):
        x = 20 + k * 152
        p += [sheet(x, 64, 144, 190), text(x + 72, 282, n, 19, bold=True)]
        if k == 0:
            p += [*rows(x + 14, 84, 116, 1, 20, 116, 5), use("watch", x + 14, 98, 56, 56), line(x + 78, 151, x + 130, 151, "#94a3b8", 5), *rows(x + 14, 176, 116, 4, 20, sw=5)]
        elif k == 3:
            p += [*rows(x + 14, 84, 116, 2, 20, 116, 5), use("watch", x + 44, 116, 56, 56), *rows(x + 14, 192, 116, 3, 20, sw=5)]
        else:
            sides = [0] * 8 if k == 1 else [0, 6, 0, 0, 0, 0, 0, 0]
            import math
            for j in range(8):
                yy = 84 + j * 21
                hit = 112 < yy < 196 if k == 1 else 116 < yy < 190
                cut_ = x + 14
                if hit:
                    cut_ = x + 86 if k == 1 else x + 48 + math.sqrt(max(0, 36 ** 2 - (yy - 153) ** 2)) + 8
                p.append(line(cut_, yy, x + 130, yy, "#94a3b8", 5))
            p.append(use("watch", x + 14, 119, 68, 68))
    p += [*card(24, 308, 288, 152, BLUE, "Square and Tight", "The text is beside the", "picture. Tight follows", "its shape."), *card(328, 308, 288, 152, GREEN, "Top and Bottom", "The text is above and", "below the picture. The", "sides stay empty.")]
    write("wrap-around", "Four small pages. In Line: the picture is in the text, like a big letter. Square: the text is beside a square around the picture. Tight: the text follows the round edge. Top and Bottom: text is only above and below", p)
    write("line-it-up", "A page with two columns. A picture is at the right edge of the second column, and its top is level with the first line of a paragraph. A dashed line shows the right margin", [
        head("Level with the text, at the margin"), sheet(24, 60, 330, 400, True), text(189, 98, "Night Tours", 22, bold=True), *rows(48, 128, 126, 12, 24, sw=6), *rows(200, 128, 126, 3, 24, sw=6), *[line(200, 214 + k * 24, 236 if k < 5 else 326, 214 + k * 24, "#94a3b8", 6) for k in range(10)], use("tower", 246, 208, 80, 107), line(326, 66, 326, 454, RED[1], 2, "6 5"), line(190, 208, 346, 208, WB, 2, "6 5"),
        *card(372, 60, 244, 186, RED, "Horizontal", "Alignment: Right", "relative to: Margin", "or Column.", "Read which one."), *card(372, 262, 244, 198, BLUE, "Vertical", "0 cm below", "Paragraph: the top of", "the picture is level", "with the first line."), ])
    write("brightness-contrast", "The same dark cellar picture three times. As it was, with brightness plus 40 percent, and with brightness and contrast changed so that the clock and the stairs are easy to see", [
        head("Too dark? Change two numbers."), use("cellar", 24, 70, 188, 141), use("cellar", 226, 70, 188, 141, 'style="filter:brightness(1.9)"'), use("cellar", 428, 70, 188, 141, 'style="filter:brightness(3) contrast(1.3)"'), text(118, 238, "as it was", 20, bold=True), text(320, 238, "brighter", 20, bold=True), text(522, 238, "and more contrast", 20, bold=True),
        *card(24, 270, 288, 190, AMBER, "Brightness", "How light or dark the", "whole picture is.", "+40% is lighter,", "-40% is darker."), *card(328, 270, 288, 190, BLUE, "Contrast", "How different the light", "and the dark parts are.", "More contrast: clearer.", "Less: it looks foggy.")])
    write("layers-and-groups", "A plan of the museum with an arrow and a text box on top of it. The Selection Pane lists three objects, with the text box at the top and the plan at the bottom", [
        head("Objects lie on top of each other"), use("plan", 24, 64, 330, 231), '<path d="M120 266L216 220L206 206L258 208L240 252L228 238L134 284z" fill="#c00000" stroke="#1e293b" stroke-width="2"/>', rect(40, 262, 130, 44, "#ffe066", INK, 2, 0), text(105, 291, "Start here", 20, bold=True),
        rect(376, 64, 240, 231, "#f8fafc", WB, 3, 6), left(392, 96, "Selection Pane", 20, bold=True), *[q for k, n in enumerate(("Text Box", "Right arrow", "plan.png")) for q in (rect(392, 112 + k * 56, 208, 46, "#dbeafe" if k < 2 else "#ffffff", LINE, 2, 4), left(406, 142 + k * 56, n, 19))],
        *card(24, 326, 288, 134, BLUE, "Layer", "The top of the list is", "in front. Bring to Front", "moves an object up."), *card(328, 326, 288, 134, GREEN, "Group", "Grouped objects move", "together, as if they", "were one.")])
    write("from-other-programs", "Three things from other programs on one page: a chart from Excel, two rows of cells from Excel as a table, and a screenshot of a web page", [
        head("From another program to your page"), use("visitors", 24, 64, 188, 113), text(118, 204, "a chart", 21, bold=True), *grid(230, 84, [96, 84], 32, [("Month", "Visitors"), ("May", "880")], 17), text(320, 204, "cells: an extract", 21, bold=True), use("tickets", 428, 64, 188, 113), text(522, 204, "a screenshot", 21, bold=True),
        *card(24, 232, 592, 104, BLUE, "Chart or cells", "Select it in Excel and copy. Paste it in Word.", "An extract is only a part: the cells that the task names."), *card(24, 350, 592, 110, GREEN, "Screenshot", "Insert > Screenshot, or Windows + Shift + S.", "Crop it to the part that matters, so that the text is easy to read.")])


def section_7():
    ul = lambda x, y, w: line(x, y + 5, x + w, y + 5, "#0563c1", 2)   # noqa: E731
    pic("section-7-links-and-proofing", "A page with a blue link, a magnifying glass that finds a spelling mistake, and a tick", [
        sheet(70, 14, 340, 312, True), text(240, 52, "Visitor Guide", 25, bold=True), *rows(94, 84, 290, 3, 26, sw=6), left(94, 178, "See the prices", 21, fill="#0563c1"), ul(94, 178, 136), *rows(94, 208, 290, 2, 26, sw=6), left(94, 274, "Open evry day", 22), '<path d="M154 282q5 -6 10 0t10 0t10 0t10 0" fill="none" stroke="#dc2626" stroke-width="3"/>',
        '<circle cx="176" cy="266" r="44" fill="none" stroke="#1e293b" stroke-width="7"/>', line(208, 298, 246, 330, INK, 11), tick(346, 278)])
    write("replace-and-count", "The Find and Replace box with guest in Find what and visitor in Replace with, and Match case ticked. After Replace All, a message says: All done. We made 6 replacements", [
        rect(40, 20, 560, 250, "#f8fafc", WB, 4, 8), f'<path d="M42 58V28a8 8 0 0 1 8-8h540a8 8 0 0 1 8 8v30z" fill="{WB}"/>', left(58, 46, "Find and Replace", 22, bold=True, fill="#ffffff"), left(60, 102, "Find what:", 21), rect(210, 76, 360, 40), left(224, 103, "guest", 21), left(60, 154, "Replace with:", 21), rect(210, 128, 360, 40), left(224, 155, "visitor", 21),
        rect(60, 190, 26, 26, "#dbeafe", WB), '<path d="M65 203l6 7l11 -14" fill="none" stroke="#1d4ed8" stroke-width="4"/>', left(98, 211, "Match case", 21), rect(420, 206, 150, 44, WB, WB, 2, 4), text(495, 235, "Replace All", 20, bold=True, fill="#ffffff"),
        arrow("M320 276V306", width=5), rect(110, 316, 420, 74, "#ffffff", INK, 3, 6), text(320, 348, "All done.", 21), text(320, 376, "We made 6 replacements.", 21, bold=True), text(320, 430, "Take the screenshot now, before you click OK.", 21), text(320, 458, "It shows the words and the number.", 21)])
    write("bookmark-and-link", "Page 1 has the words See the prices as a blue link. An arrow goes to page 3, where the heading Prices has a bookmark with the name Prices", [
        head("A bookmark is a named place"), sheet(24, 64, 240, 260), text(144, 98, "page 1", 20), *rows(46, 126, 196, 3, 26, sw=6), left(46, 220, "See the prices", 22, fill="#0563c1"), ul(46, 220, 144), *rows(46, 250, 196, 2, 26, sw=6), sheet(376, 64, 240, 260, True), text(496, 98, "page 3", 20), rect(396, 116, 90, 38, "#fef3c7", AMBER[1], 3, 4), text(441, 143, "Prices", 23, bold=True), *rows(398, 180, 196, 5, 26, sw=6),
        arrow("M200 214C290 200 300 140 384 136", RED[1], width=5), *card(24, 346, 288, 114, AMBER, "1. The bookmark", "Select the heading.", "Name it: Prices"), *card(328, 346, 288, 114, BLUE, "2. The link", "Select the words. Link to", "Place in This Document.")])
    p = [head("Four places that a link can go to")]
    for k, (n, a, b, col) in enumerate([("Bookmark", "a place in this document", "Prices", AMBER), ("File", "another file, in the same folder", "map.docx", GREEN), ("Web page", "an address with https://", "https://larkmere-clocks.example", BLUE), ("E-mail", "opens a new message", "info@larkmere-clocks.example", RED)]):
        y = 58 + k * 102
        p += [box(24, y, 592, 92, col, rx=10), left(44, y + 38, n, 23, bold=True), left(44, y + 70, a, 20), right(600, y + 38, b, 20, bold=True)]
    write("four-links", "Four kinds of links. A bookmark in this document, such as Prices. A file, such as map.docx. A web page that starts with https. An email address with one at sign", p)
    write("parts-of-a-link", "A blue link with the words Buy a ticket. The words are the text to display. Under them, in a box, is the address, which the reader does not see. Right-click shows Edit Hyperlink, Open Hyperlink and Remove Hyperlink", [
        head("The words and the address are two things"), sheet(24, 62, 330, 210), left(50, 120, "Buy a ticket", 30, fill="#0563c1"), ul(50, 122, 166), text(120, 162, "text to display", 19, bold=True), rect(44, 188, 290, 58, "#dbeafe", WB, 2, 4), left(56, 212, "address:", 17, bold=True), left(56, 236, "https://larkmere-clocks.example", 17), rect(376, 62, 240, 210, "#ffffff", INK, 3, 4), left(394, 94, "Right-click the link:", 19, bold=True), *[q for k, t in enumerate(("Edit Hyperlink", "Open Hyperlink", "Remove Hyperlink")) for q in (rect(390, 108 + k * 52, 212, 44, "#f1f5f9", LINE, 1, 3), left(404, 137 + k * 52, t, 20))],
        *card(24, 296, 592, 164, GREEN, "Test every link", "Hold Ctrl and click it. Does it go to the right place?", "Wrong place: Edit Hyperlink. Change only the address.", "Not a link any more: Remove Hyperlink. The words stay.")])
    def pages(x, a, b, ok, bad_a=None):
        y1 = [92 + k * 22 for k in range(a)]
        p = [sheet(x, 62, 126, 190), sheet(x + 138, 62, 126, 190)]
        p += [line(x + 16, 236 - (a - 1 - k) * 22, x + 110, 236 - (a - 1 - k) * 22, INK if k >= a - ok[0] else "#cbd5e1", 7) for k in range(a)]
        p += [line(x + 154, 84 + k * 22, x + (248 if k < ok[1] - 1 or k >= ok[1] else 214), 84 + k * 22, INK if k < ok[1] else "#cbd5e1", 7) for k in range(b)]
        return p
    write("widow-and-orphan", "Two pages. On the left, a widow: the last line of a paragraph is alone at the top of the next page. On the right, an orphan: the first line of a paragraph is alone at the bottom of a page. Widow/Orphan control keeps at least two lines together", [
        head("No line is left alone"), *pages(24, 7, 6, (4, 1)), *pages(352, 7, 6, (1, 4)), f'<circle cx="209" cy="84" r="0" fill="none"/>', rect(170, 70, 88, 28, "none", RED[1], 4, 4), rect(360, 222, 110, 28, "none", RED[1], 4, 4), text(156, 288, "Widow: last line alone", 20, bold=True), text(484, 288, "Orphan: first line alone", 20, bold=True),
        *card(24, 316, 592, 144, GREEN, "Widow/Orphan control", "Paragraph box > Line and Page Breaks.", "With the tick, Word keeps two or more lines together", "on each side of the page break.")])
    write("keep-together", "Before: a heading is at the bottom of page 1 and its text is on page 2. After: with Keep with next, the heading moves to page 2 with its text", [
        head("A heading belongs to its text"), text(156, 72, "before", 21), *[q for x, h1, h2 in ((24, True, False), (352, False, True)) for q in (sheet(x, 86, 126, 170), sheet(x + 138, 86, 126, 170), *rows(x + 14, 112, 98, 4 if h1 else 4, 24, sw=6), *([left(x + 14, 240, "Prices", 21, bold=True, fill=RED[1])] if h1 else []), *([left(x + 152, 120, "Prices", 21, bold=True, fill=GREEN[1])] if h2 else []), *rows(x + 152, 116 if h1 else 146, 98, 4, 24, sw=6))], text(484, 72, "after: Keep with next", 21, bold=True), arrow("M298 170H342", width=5),
        *card(24, 280, 288, 180, BLUE, "Keep with next", "Stays on the same page", "as the next paragraph.", "For headings, and for", "the rows of a table."), *card(328, 280, 288, 180, GREEN, "Keep lines together", "One paragraph is not", "split into two parts.", "", "")])
    p = [head("Check by eye, in this order")]
    for k, (a, b) in enumerate([("Words", "a right word in the wrong place: form, from"), ("Data", "names, dates and prices as in the source"), ("Styles", "every heading and every paragraph"), ("Spaces", "no empty lines, one space after a full stop"), ("Pages", "no blank page, no heading alone"), ("Links", "every link goes to the right place")]):
        y = 62 + k * 67
        p += [box(24, y, 592, 58, (BLUE, GREEN)[k % 2], rx=8), rect(40, y + 16, 26, 26, "#ffffff", INK), f'<path d="M45 {y + 29}l6 7l11 -14" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>', left(82, y + 37, a, 22, bold=True), left(180, y + 37, b, 20)]
    write("proof-checklist", "A list with six ticks: Words, Data, Styles, Spaces, Pages and Links, each with what to look for", p)


def section_8():
    pic("section-8-practice-papers", "A clock beside an exam paper with ticks, and a certificate with a ribbon", [
        sheet(40, 30, 190, 280, True), text(135, 70, "Task", 25, bold=True), *[q for k in range(6) for q in (rect(60, 92 + k * 34, 20, 20, "#dbeafe", WB, 2, 2), *([f'<path d="M64 {102 + k * 34}l5 5l8 -10" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>'] if k < 5 else []), line(92, 102 + k * 34, 208, 102 + k * 34, "#94a3b8", 6))],
        use("watch", 256, 24, 130, 130), rect(256, 180, 200, 130, "#fffbeb", AMBER[1], 4, 4), text(356, 216, "Well done", 24, bold=True), line(286, 236, 426, 236, "#94a3b8", 5), line(300, 254, 412, 254, "#94a3b8", 5), '<circle cx="418" cy="288" r="18" fill="#b91c1c"/><path d="M408 300l-6 24l14 -8l14 8l-4 -24z" fill="#b91c1c"/>'])
    p = [head("25 marks: about 50 minutes")]
    x = 24
    for n, w, col in (("5", 60, AMBER), ("35 minutes", 414, BLUE), ("10 min", 118, GREEN)):
        p += [rect(x, 70, w, 96, col[0], col[1], 3, 0), text(x + w / 2, 126, n, 23, bold=True)]
        x += w
    p += [text(54, 194, "read", 20), text(291, 194, "do the steps in order", 20), text(557, 194, "check", 20), *card(24, 222, 190, 238, AMBER, "Read", "Read the whole", "task. Underline", "file names, style", "names, numbers."), *card(226, 222, 190, 238, BLUE, "Do", "Tick each step.", "Stuck for three", "minutes? Mark", "it and go on.", "Save often."), *card(428, 222, 188, 238, GREEN, "Check", "Go back to the", "marked steps.", "Look at all the", "pages. Save", "again.")]
    write("time-plan", "A time bar for 25 marks and 50 minutes: 5 minutes to read, 35 minutes to do the steps in order, and 10 minutes to check. Stuck for three minutes? Mark the step and go on", p)
    write("evidence-document", "An Evidence Document with a name and numbers in the header, two screenshots with a step number each, and notes: show the whole box, make it big enough to read, one screenshot for each step that asks for it", [
        head("The Evidence Document"), sheet(24, 60, 280, 400, True), text(164, 90, "Sam Reed    ZZ999    0001", 17), line(44, 102, 284, 102, LINE, 2), left(44, 134, "Step 4", 20, bold=True), rect(44, 146, 240, 110, "#f1f5f9", WB, 3), rect(44, 146, 240, 26, WB, WB, 1, 0), left(54, 165, "Find and Replace", 16, bold=True, fill="#ffffff"), text(164, 210, "We made 6", 18), text(164, 234, "replacements.", 18),
        left(44, 290, "Step 5", 20, bold=True), rect(44, 302, 240, 130, "#f1f5f9", WB, 3), rect(44, 302, 240, 26, WB, WB, 1, 0), left(54, 321, "Modify Style", 16, bold=True, fill="#ffffff"), *rows(58, 350, 210, 4, 22, sw=6),
        *card(324, 60, 292, 190, BLUE, "Every screenshot", "shows the whole box", "is big enough to read", "has its step number", "is taken before OK"), *card(324, 268, 292, 192, AMBER, "Make it at the start", "Open a new document.", "Put your name and", "numbers in the header.", "Save it, then begin.")])


if __name__ != "__never__":
    for f in [v for k, v in sorted(globals().items(), key=lambda x: int(x[0].split("_")[1]) if x[0].startswith("section_") else 0) if k.startswith("section_")]:
        f()
