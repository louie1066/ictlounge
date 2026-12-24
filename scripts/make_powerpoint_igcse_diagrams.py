"""Draws the SVG diagrams for PowerPoint for IGCSE ICT into images/powerpoint-igcse/. Run: python3 scripts/make_powerpoint_igcse_diagrams.py
The same look and helpers as PowerPoint Basic (scripts/make_powerpoint_diagrams.py): 640 x 480, text 17px or larger, drawn windows and no screenshots.
Add each new section as a new function. New file names only."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import AMBER, BLUE, GREEN, INK, LINE, RED, arrow, box, svg, text  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "powerpoint-igcse"
OUT.mkdir(parents=True, exist_ok=True)
PP = "#b7472a"          # PowerPoint red
ALT = {}                # file name without .svg -> alt text (also the <title>)


def write(name, alt, parts, h=480, w=640):
    ALT[name] = alt
    (OUT / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")


def rect(x, y, w, h, fill="#ffffff", line=LINE, sw=2, rx=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{line}" stroke-width="{sw}"/>'


def paper(x, y, w, h, name):   # a text file: a sheet with a folded corner and its name on top
    return [f'<path d="M{x} {y}h{w - 24}l24 24v{h - 24}h-{w}z" fill="#ffffff" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>', f'<path d="M{x + w - 24} {y}v24h24" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>',
            text(x + 14, y + 28, name, size=18, anchor="start", bold=True, fill=PP)]


def tab(x, y):   # a tab in a text file, drawn as an arrow. (x, y): the start of the line of text
    return f'<path d="M{x + 4} {y - 6}h22m-7 -6l7 6l-7 6" fill="none" stroke="{PP}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'


def left(x, y, s, size=20, **kw):
    return text(x, y, s, size=size, anchor="start", **kw)


def section_1():
    # Course page picture
    write("section-1-slides-from-a-text-file", "A text file with two titles and indented lines turns into two slides", [
        *paper(20, 44, 186, 250, "tides.txt"), left(34, 108, "The sea", 18, bold=True), tab(34, 138), left(68, 138, "Goes up", 18), tab(34, 166), left(68, 166, "Goes down", 18), left(34, 206, "The Moon", 18, bold=True), tab(34, 236), left(68, 236, "Pulls water", 18),
        arrow("M214 170H262", width=5), rect(274, 34, 186, 124, line=PP, sw=4), left(288, 68, "The sea", 24, bold=True), left(288, 102, "\u2022 Goes up", 19), left(288, 132, "\u2022 Goes down", 19),
        rect(274, 180, 186, 124, sw=3), left(288, 214, "The Moon", 24, bold=True), left(288, 248, "\u2022 Pulls water", 19)], h=340, w=480)

    # 1. The task in four parts
    p = [text(320, 40, "The presentation task", size=27, bold=True)]
    for k, (name, line, col) in enumerate([("1. Import", "Turn a text file into slides", BLUE), ("2. Master slide", "Give every slide the same look", AMBER), ("3. Objects", "Add charts, pictures, notes and links", GREEN), ("4. Output", "Save, print and show your evidence", RED)]):
        y = 66 + k * 102
        p += [box(40, y, 560, 78, col, rx=12), left(64, y + 34, name, 24, bold=True), left(64, y + 62, line, 20)]
        if k < 3:
            p.append(arrow(f"M320 {y + 79}V{y + 99}", width=4))
    write("presentation-task", "The presentation task in four parts, from top to bottom. 1, Import: turn a text file into slides. 2, Master slide: give every slide the same look. 3, Objects: add charts, pictures, notes and links. 4, Output: save, print and show your evidence", p)

    # 2. The layouts to know
    p = [text(320, 40, "Four layouts to know", size=27, bold=True)]
    for x, y, name, kind in [(24, 62, "Title Slide", 0), (332, 62, "Title and Content", 1), (24, 270, "Two Content", 2), (332, 270, "Title Only", 3)]:
        p += [rect(x, y, 284, 160, line=PP if not kind else LINE, sw=3), text(x + 142, y + 188, name, size=21, bold=True)]
        d = lambda a, b, w, h, s: [f'<rect x="{x + a}" y="{y + b}" width="{w}" height="{h}" fill="#f1f5f9" stroke="#64748b" stroke-width="2" stroke-dasharray="6 5"/>', text(x + a + w / 2, y + b + h / 2 + 7, s, size=18)]   # noqa: E731
        p += d(32, 34, 220, 54, "Title") + d(52, 98, 180, 36, "Subtitle") if not kind else d(14, 12, 256, 38, "Title")
        p += d(14, 60, 256, 86, "Bullets") if kind == 1 else d(14, 60, 122, 86, "Left") + d(148, 60, 122, 86, "Right") if kind == 2 else []
    write("four-layouts", "Four slide layouts. Title Slide has a title and a subtitle in the middle. Title and Content has a title and one box for bullets. Two Content has a title, a left box and a right box. Title Only has just a title", p)

    # 3. From text file to slides
    write("text-file-to-slides", "A text file called tides.txt beside the two slides it makes. Lines with no tab, The sea and The Moon, become slide titles. Lines that start with one tab become bullets. The line with two tabs becomes a sub-bullet", [
        text(320, 38, "Tabs decide what each line becomes", size=26, bold=True), *paper(16, 62, 270, 282, "tides.txt"),
        left(32, 128, "The sea", 20, bold=True), tab(32, 164), left(68, 164, "It goes up", 20), tab(32, 200), left(68, 200, "It goes down", 20), tab(32, 236), tab(64, 236), left(100, 236, "Twice a day", 20), left(32, 276, "The Moon", 20, bold=True), tab(32, 312), left(68, 312, "It pulls the water", 20),
        arrow("M294 204H338", width=5), rect(350, 62, 274, 154, line=PP, sw=4), left(366, 100, "The sea", 28, bold=True), left(366, 134, "\u2022 It goes up", 21), left(366, 166, "\u2022 It goes down", 21), left(394, 196, "\u2022 Twice a day", 18),
        rect(350, 236, 274, 108, sw=3), left(366, 274, "The Moon", 28, bold=True), left(366, 312, "\u2022 It pulls the water", 21),
        *[q for k, (a, b, col) in enumerate([("No tab", "a slide title", BLUE), ("One tab", "a bullet", GREEN), ("Two tabs", "a sub-bullet", AMBER)]) for q in (box(16 + k * 206, 372, 196, 88, col, rx=10), text(114 + k * 206, 408, a, size=22, bold=True), text(114 + k * 206, 440, b, size=20))]])

    # 4. An .rtf file: heading styles
    write("rtf-heading-styles", "In an .rtf file, a line with the style Heading 1 becomes a slide title, and a line with the style Heading 2 becomes a bullet. In a second file with no heading styles, each of the three lines becomes a slide of its own", [
        text(320, 38, "In an .rtf file, the styles decide", size=26, bold=True), text(162, 76, "With heading styles", size=21, bold=True), text(478, 76, "No heading styles", size=21, bold=True),
        *paper(20, 92, 284, 158, "tides.rtf"), *paper(336, 92, 284, 158, "tides-plain.rtf"),
        *[q for k, (st, w) in enumerate([("Heading 1", "The sea"), ("Heading 2", "It goes up"), ("Heading 2", "It goes down")]) for q in (left(34, 158 + k * 34, st, 17, fill=PP), left(136, 158 + k * 34, w, 20, bold=not k))],
        *[left(350, 158 + k * 34, w, 20) for k, w in enumerate(("The sea", "It goes up", "It goes down"))],
        arrow("M162 256V288", width=5), arrow("M478 256V288", width=5), rect(44, 300, 236, 128, line=PP, sw=4), left(60, 338, "The sea", 26, bold=True), left(60, 374, "\u2022 It goes up", 20), left(60, 406, "\u2022 It goes down", 20),
        *[q for k, w in enumerate(("The sea", "It goes up", "It goes down")) for q in (rect(378, 300 + k * 45, 200, 38, sw=3), left(392, 326 + k * 45, w, 19, bold=True))],
        text(162, 462, "1 slide", size=21, bold=True), text(478, 462, "3 slides", size=21, bold=True)])

    # 5. Where the command is
    write("slides-from-outline-menu", "The Home tab in PowerPoint with the New Slide list open. The arrow under New Slide is number 1. Slides from Outline, near the end of the list, is number 2. The Insert Outline box with the file tides.txt and an Insert button is number 3", [
        rect(16, 16, 608, 448, "#e2e8f0", rx=8), f'<path d="M17 52V24a8 8 0 0 1 8-8h590a8 8 0 0 1 8 8v28z" fill="{PP}"/>', left(34, 41, "Presentation1 - PowerPoint", 19, bold=True, fill="#ffffff"),
        rect(17, 52, 606, 112, "#f8fafc", "#f8fafc", 0, 0), left(34, 80, "File", 19), left(88, 80, "Home", 19, bold=True), f'<path d="M86 88h56" stroke="{PP}" stroke-width="4"/>', left(160, 80, "Insert", 19), left(230, 80, "Design", 19),
        rect(34, 98, 112, 58, "#ffffff", PP, 3), text(90, 122, "New Slide", size=18, bold=True), f'<path d="M82 136l8 8l8 -8" fill="none" stroke="{INK}" stroke-width="3"/>',
        rect(34, 164, 270, 286, "#ffffff", LINE, 3), *[q for k, (x, y) in enumerate([(50, 180), (174, 180), (50, 262), (174, 262)]) for q in (rect(x, y, 112, 62, "#f1f5f9"), rect(x + 10, y + 10, 92, 12, "#cbd5e1", "#cbd5e1", 0), *([] if not k else [rect(x + 10, y + 28, 92, 24, "#e2e8f0", "#e2e8f0", 0)]))],
        f'<path d="M44 340H294" stroke="#94a3b8" stroke-width="2"/>', left(52, 368, "Duplicate Slides", 19), rect(42, 382, 254, 34, "#fde7df", PP, 3), left(52, 406, "Slides from Outline...", 20, bold=True), left(52, 440, "Reuse Slides", 19),
        rect(346, 196, 262, 220, "#ffffff", LINE, 3), text(477, 226, "Insert Outline", size=21, bold=True), rect(362, 244, 230, 40, "#dbeafe", "#1d4ed8"), left(376, 271, "tides.txt", 20), rect(362, 290, 230, 40, "#ffffff", "#94a3b8"), left(376, 317, "list.txt", 20), rect(490, 352, 102, 44, PP, PP), text(541, 381, "Insert", size=20, bold=True, fill="#ffffff"),
        arrow("M300 399C326 399 320 330 342 316", width=4), *[q for x, y, n in ((164, 126, 1), (276, 372, 2), (474, 374, 3)) for q in (f'<circle cx="{x}" cy="{y}" r="17" fill="{INK}"/>', text(x, y + 7, str(n), size=20, bold=True, fill="#ffffff"))]])

    # 6. Check the import
    p = [text(320, 38, "Check the import", size=27, bold=True)]
    for k, (a, b, ok) in enumerate([("(empty)", "", False), ("The sea", "Goes up", True), ("The Moon", "Pulls water", True)]):
        x = 20 + k * 206
        p += [rect(x, 60, 188, 116, line=RED[1] if not ok else LINE, sw=5 if not ok else 3), text(x + 94, 204, f"Slide {k + 1}", size=20, bold=True)]
        p += [left(x + 14, 94, a, 23, bold=True), left(x + 14, 130, "\u2022 " + b, 19)] if ok else [f'<path d="M{x + 52} 84l84 68m0-68l-84 68" stroke="{RED[1]}" stroke-width="7" stroke-linecap="round"/>']
    for k, (a, b, col) in enumerate([("1. Count", "Is there a slide for every title in the file?", BLUE), ("2. Delete", "Take out the slides that are blank.", RED), ("3. Compare", "Every word is still the same as in the file.", GREEN)]):
        y = 226 + k * 82
        p += [box(20, y, 600, 68, col, rx=10), left(40, y + 43, a, 23, bold=True), left(184, y + 43, b, 20)]
    write("check-the-import", "Three slides after an import. Slide 1 is empty and has a red cross. Slides 2 and 3 have the words of the file. Under them are three jobs. 1, count: is there a slide for every title in the file? 2, delete the slides that are blank. 3, compare: every word is still the same as in the file", p)

    # 7. Demote and promote
    p = [text(320, 40, "Demote and promote", size=27, bold=True)]
    for x, name, dx, size in ((20, "Level 1", 0, 23), (344, "Level 2", 34, 20)):
        p += [rect(x, 66, 276, 196, line=PP if dx else LINE, sw=4), left(x + 16, 106, "Bring a torch", 26, bold=True), left(x + 16, 146, "\u2022 Use a small one", 23), left(x + 16 + dx, 186, "\u2022 Red is best", size, bold=True), left(x + 16, 226, "\u2022 Check it works", 23), text(x + 138, 292, name + (": a sub-bullet" if dx else ": a bullet"), size=20, bold=True)]
    p += [box(20, 322, 600, 62, GREEN, rx=10), left(40, 361, "Demote: press Tab", 23, bold=True), left(300, 361, "The bullet moves in one level.", 20), box(20, 400, 600, 62, AMBER, rx=10), left(40, 439, "Promote: press Shift + Tab", 21, bold=True), left(336, 439, "It moves out one level.", 20)]
    write("demote-and-promote", "The same slide twice. On the left, Red is best is a bullet at level 1. On the right it is a sub-bullet at level 2: it has moved in and is smaller. Tab demotes a bullet by one level, and Shift plus Tab promotes it by one level", p)


section_1()
if __name__ == "__main__":
    print("wrote", len(ALT), "diagrams to", OUT)
