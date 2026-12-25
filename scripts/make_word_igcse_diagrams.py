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


if __name__ != "__never__":
    for f in [v for k, v in sorted(globals().items(), key=lambda x: int(x[0].split("_")[1]) if x[0].startswith("section_") else 0) if k.startswith("section_")]:
        f()
