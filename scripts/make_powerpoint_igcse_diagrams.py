"""Draws the SVG diagrams for PowerPoint for IGCSE ICT into images/powerpoint-igcse/. Run: python3 scripts/make_powerpoint_igcse_diagrams.py
The same look and helpers as PowerPoint Basic (scripts/make_powerpoint_diagrams.py): 640 x 480, text 17px or larger, drawn windows and no screenshots.
Add each new section as a new function. New file names only."""
import math
import re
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


DARKBLUE, PALE, DARKRED = "#002060", "#fff6cc", "#7f1d1d"
SERIF = "'Times New Roman', Times, serif"


def words(x, y, s, size=20, fill=INK, bold=False, italic=False, serif=False, anchor="start"):   # like text(), with a serif font for headings of the master
    t = text(x, y, s, size=size, anchor=anchor, fill=fill, bold=bold, italic=italic)
    return t.replace("<text ", f'<text font-family="{SERIF}" ', 1) if serif else t


def tick(x, y, ok, r=17):   # a green tick or a red cross in a circle
    col = GREEN[1] if ok else RED[1]
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><path d="{f"M{x - 8} {y}l6 7l10 -13" if ok else f"M{x - 7} {y - 7}l14 14m0 -14l-14 14"}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'


def section_2():   # the picture of the section, and lessons 1 to 4
    def small(x, y, w, h, title, lines, size, line=LINE, sw=3):   # a slide with the look of the master in these pictures
        return [rect(x, y, w, h, PALE, line, sw), words(x + 12, y + size + 10, title, size + 2, DARKBLUE, True, serif=True), *[words(x + 12, y + size * 2.6 + 6 + k * size * 1.5, "\u25aa " + t, size) for k, t in enumerate(lines)]]

    # Course page picture
    write("section-2-the-master-slide", "One master slide with arrows to three slides. All three slides have the same background, heading and bullets as the master", [
        rect(140, 16, 200, 128, PALE, PP, 5), words(156, 54, "Master title", 26, DARKBLUE, True, serif=True), words(156, 90, "\u25aa First level", 20), words(176, 120, "\u2013 Second level", 18, italic=True),
        arrow("M190 150L92 196", width=5), arrow("M240 150V196", width=5), arrow("M290 150L388 196", width=5),
        *[q for k, (a, b, c) in enumerate([("Music", "New songs", "Old hits"), ("News", "School news", "Sport"), ("Quiz", "Two teams", "Ten rounds")]) for q in small(12 + k * 157, 206, 142, 116, a, (b, c), 18)]], h=340, w=480)

    # 1. One master, many slides
    write("one-master-many-slides", "A master slide at the top with arrows to three slides under it. The master has a dark blue heading and a pale yellow background, and so have all three slides. Change the master once, and every slide changes", [
        text(320, 36, "One master, many slides", size=27, bold=True), rect(196, 56, 248, 152, PALE, PP, 5), words(214, 98, "Master title", 32, DARKBLUE, True, serif=True), words(214, 140, "\u25aa First level", 23), words(238, 178, "\u2013 Second level", 20, italic=True),
        text(96, 128, "Slide master", size=22, bold=True, fill=PP), arrow("M250 214L122 262", width=5), arrow("M320 214V262", width=5), arrow("M390 214L518 262", width=5),
        *[q for k, (a, b, c) in enumerate([("What we play", "New songs", "Old hits"), ("The team", "Speakers", "Editors"), ("Join us", "Come to room 4", "Bring ideas")]) for q in [*small(16 + k * 208, 272, 192, 118, a, (b, c), 20), text(112 + k * 208, 414, f"Slide {k + 1}", size=19)]],
        box(40, 428, 560, 44, GREEN, rx=10), text(320, 457, "Change the master once. Every slide changes.", size=21, bold=True)])

    # 1. The top slide and its layouts
    p = [rect(12, 12, 616, 456, "#e2e8f0", rx=8), f'<path d="M13 48V20a8 8 0 0 1 8-8h598a8 8 0 0 1 8 8v28z" fill="{PP}"/>', left(30, 37, "Slide Master view", 20, bold=True, fill="#ffffff"),
         rect(30, 64, 176, 108, PALE, PP, 5), words(44, 98, "Master title", 25, DARKBLUE, True, serif=True), words(44, 128, "\u25aa First level", 18), words(62, 154, "\u2013 Second level", 17, italic=True)]
    for k, name in enumerate(("Title Slide", "Title and Content", "Two Content")):
        y = 190 + k * 92
        p += [f'<path d="M42 {y - 14 if not k else y - 48}V{y + 38}H72" fill="none" stroke="{LINE}" stroke-width="3" stroke-dasharray="5 5"/>', rect(76, y, 130, 78, PALE, LINE, 2), rect(*((94, y + 20, 94, 18) if not k else (88, y + 10, 106, 14)), "#e2e8f0", "#64748b", 1.5),
              *([rect(106, y + 46, 70, 12, "#e2e8f0", "#64748b", 1.5)] if not k else [rect(88, y + 32, 106, 34, "#e2e8f0", "#64748b", 1.5)] if k == 1 else [rect(88, y + 32, 50, 34, "#e2e8f0", "#64748b", 1.5), rect(144, y + 32, 50, 34, "#e2e8f0", "#64748b", 1.5)])]
        p.append(left(222, y + 46, name, 19))
    p += [arrow("M298 118H216", width=5), box(302, 64, 312, 108, GREEN, rx=10), left(318, 96, "The top slide: slide master", 21, bold=True), left(318, 126, "A change here reaches", 20), left(318, 152, "every slide.", 20),
          f'<path d="M388 194h14v262h-14" fill="none" stroke="{LINE}" stroke-width="4"/>', box(412, 226, 202, 198, AMBER, rx=10), left(426, 260, "Layout masters", 21, bold=True), left(426, 294, "A change here", 20), left(426, 322, "reaches only the", 20), left(426, 350, "slides with that", 20), left(426, 378, "layout.", 20)]
    write("top-slide-and-its-layouts", "Slide Master view. The large top slide on the left is the slide master: a change here reaches every slide. The smaller slides under it are the layout masters Title Slide, Title and Content, and Two Content: a change here reaches only the slides with that layout", p)

    # 2. Which part of the master changes which words
    p = [text(320, 36, "Which part changes which words?", size=27, bold=True), text(160, 72, "On the master", size=21, bold=True, fill=PP), text(478, 72, "On your slides", size=21, bold=True)]
    for y, h, col, m, a, b in ((88, 104, BLUE, "Master title style", "Heading", "Recycling Team"), (206, 104, GREEN, "First level", "Text", "\u2022 Paper goes in blue bins"), (324, 136, AMBER, "Master subtitle style", "Subheading", "We need your help")):
        p += [box(16, y, 278, h, col, rx=10), text(155, y + h / 2 + 8, m, size=24, bold=True), arrow(f"M302 {y + h / 2}H338", width=5), box(346, y, 278, h, col, rx=10), text(485, y + 38, a, size=22, bold=True), text(485, y + 76, b, size=21)]
    p[-5] = text(155, 324 + 58, "Master subtitle style", size=24, bold=True)
    p += [text(155, 324 + 92, "(Title Slide layout)", size=20), text(485, 324 + 108, "(on the title slide)", size=19)]
    write("parts-of-the-master", "Three parts of the master and the words that they change. Master title style changes the headings, such as Recycling Team. First level changes the text, such as Paper goes in blue bins. Master subtitle style, on the Title Slide layout, changes the subheading on the title slide, such as We need your help", p)

    # 3. Levels and bullets
    p = [text(320, 36, "Each level has its own look", size=27, bold=True), text(160, 72, "On the master", size=21, bold=True, fill=PP), text(480, 72, "On your slides", size=21, bold=True), rect(16, 84, 288, 226, line=PP, sw=5), rect(336, 84, 288, 226, sw=3)]
    for x, t, a, b in ((16, "Master title", ("First level",), ("Second level",)), (336, "Learn to play", ("Meet at lunch",), ("In the library", "Bring a friend"))):
        p += [left(x + 18, 126, t, 28, bold=True), box(x + 12, 146, 264, 42, BLUE, rx=6, sw=2), left(x + 22, 175, "\u25aa " + a[0], 24)]
        p += [box(x + 12, 196, 264, 42 if len(b) == 1 else 76, AMBER, rx=6, sw=2), *[left(x + 48, 224 + k * 33, "\u2013 " + w, 20, italic=True) for k, w in enumerate(b)]]
    p += [arrow("M308 190H330", width=5), box(16, 328, 608, 62, BLUE, rx=10), left(36, 367, "Level 1:", 23, bold=True), left(140, 367, "square bullet, bigger text", 21), box(16, 404, 608, 62, AMBER, rx=10), left(36, 443, "Level 2:", 23, bold=True), left(140, 443, "dash, smaller and italic", 21)]
    write("levels-and-bullets", "A master slide beside a slide that follows it. On the master, the first level has a square bullet and the second level has a dash and smaller, italic text. On the slide, Meet at lunch has a square bullet, and the lines In the library and Bring a friend have dashes and are smaller and italic", p)

    # 4. Easy and hard to read
    p = [text(320, 36, "Can you read it from the back?", size=27, bold=True)]
    for x, y, back, ink, a, b, ok in ((16, 56, PALE, DARKBLUE, "Bake Sale", "Dark blue on pale yellow", True), (332, 56, "#002060", "#ffffff", "Bake Sale", "White on dark blue", True), (16, 266, "#002060", "#0b3d91", "Bake Sale", "Blue on dark blue", False), (332, 266, "#ffffff", "#ffe600", "Bake Sale", "Yellow on white", False)):
        p += [rect(x, y, 292, 156, back, GREEN[1] if ok else RED[1], 5), text(x + 146, y + 70, a, size=40, bold=True, fill=ink), text(x + 146, y + 112, "In the hall at 12", size=24, fill=ink), tick(x + 22, y + 182, ok), left(x + 48, y + 189, b, 20, bold=True)]
    write("easy-and-hard-backgrounds", "The same slide on four backgrounds. Dark blue words on pale yellow, and white words on dark blue, are easy to read. Blue words on dark blue, and yellow words on white, are hard to read", p)


def cap(x, y, d):   # the end of a measuring line: d is "h" or "v"
    return f'<path d="M{x} {y - 9}v18" stroke="{PP}" stroke-width="4"/>' if d == "h" else f'<path d="M{x - 9} {y}h18" stroke="{PP}" stroke-width="4"/>'


def dashed(x, y, w, h, name, size=18, col="#64748b", bold=False):   # a placeholder on the master
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{col}" stroke-width="{4 if bold else 2}" stroke-dasharray="7 5"/>', text(x + w / 2, y + h / 2 + 7, name, size=size, bold=bold)]


def section_2b():   # lessons 5 to 7
    # 5. Position from the left and the top
    write("position-from-left-and-top", "A slide with a bicycle logo near the bottom. One line goes from the left side of the slide to the logo: this is the horizontal position. Another line goes from the top of the slide down to the logo: this is the vertical position. Both lines end at the top left corner of the logo", [
        text(320, 36, "Two numbers say where it is", size=27, bold=True), rect(40, 60, 560, 315, sw=4), left(66, 112, "How it works", 30, bold=True),
        f'<path d="M42 250H336" stroke="{PP}" stroke-width="4"/>', cap(43, 250, "h"), cap(337, 250, "h"), f'<path d="M340 62V246" stroke="{PP}" stroke-width="4"/>', cap(340, 63, "v"),
        rect(340, 250, 150, 100, "#dbeafe", "#1d4ed8", 3), f'<g fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"><circle cx="382" cy="312" r="22"/><circle cx="448" cy="312" r="22"/><path d="M382 312l18 -34h34l14 34M400 278l16 34h-34M416 312l18 -34M394 272h14M434 278l-4 -10h12"/></g>',
        f'<circle cx="340" cy="250" r="9" fill="{PP}"/>', text(188, 238, "10 cm from the left", size=21, bold=True, fill=PP), left(354, 150, "6 cm from", 21, bold=True, fill=PP), left(354, 178, "the top", 21, bold=True, fill=PP),
        box(20, 392, 294, 74, BLUE, rx=10), text(167, 422, "Horizontal position", size=22, bold=True), text(167, 450, "from the left side", size=20), box(326, 392, 294, 74, AMBER, rx=10), text(473, 422, "Vertical position", size=22, bold=True), text(473, 450, "from the top", size=20)])

    # 6. The three footer boxes
    write("three-footer-boxes", "The slide master has three boxes at the bottom: the date on the left, the footer in the middle and the slide number on the right. On the slide under it, the footer shows Sam Lee ZZ999 9999. The date and the number are not turned on, so they do not show", [
        text(320, 36, "Three boxes at the bottom", size=27, bold=True), left(40, 72, "On the master", 21, bold=True, fill=PP), rect(40, 82, 560, 164, line=PP, sw=5), left(62, 128, "Master title", 28, bold=True), left(62, 164, "\u2022 First level", 21),
        *dashed(56, 194, 130, 38, "Date"), *dashed(200, 194, 240, 38, "Footer", 20, PP, True), *dashed(454, 194, 130, 38, "\u2039#\u203a", 21),
        arrow("M320 254V288", width=5), left(40, 288, "On your slides", 21, bold=True), rect(40, 298, 560, 164, sw=4), left(62, 344, "Where we go", 28, bold=True), left(62, 380, "\u2022 We meet at the old gate", 21),
        box(200, 412, 240, 38, GREEN, rx=4), text(320, 438, "Sam Lee ZZ999 9999", size=21, bold=True)])

    # 7. Moving the number box
    p = [text(320, 36, "Move the box once", size=27, bold=True), text(150, 74, "On the master", size=21, bold=True, fill=PP), text(478, 74, "On every slide", size=21, bold=True), rect(20, 88, 260, 280, line=PP, sw=5), left(36, 176, "Master title", 27, bold=True), left(36, 214, "\u2022 First level", 21),
         *dashed(178, 102, 88, 38, "\u2039#\u203a", 21, PP, True), f'<rect x="178" y="318" width="88" height="38" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 5"/>', text(222, 343, "before", size=18), arrow("M222 312V148", width=5), arrow("M288 228H338", width=5)]
    for k, (a, b) in enumerate((("What we do", "Pick apples"), ("What to bring", "A strong bag"), ("When to come", "Saturday at 10"))):
        y = 88 + k * 98
        p += [rect(352, y, 256, 84, sw=3), left(368, y + 40, a, 23, bold=True), left(368, y + 68, "\u2022 " + b, 18), f'<circle cx="584" cy="{y + 22}" r="16" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="2"/>', text(584, y + 29, str(k + 2), size=20, bold=True)]
    p += [box(20, 390, 288, 76, AMBER, rx=10), left(36, 421, "1. Place", 22, bold=True), left(36, 450, "Move the box on the master", 19), box(322, 390, 298, 76, GREEN, rx=10), left(338, 421, "2. Show", 22, bold=True), left(338, 450, "Slide Number, Apply to All", 19)]
    write("moving-the-number-box", "On the slide master, the slide number box moves from the bottom right to the top right. On slides 2, 3 and 4 the numbers are now at the top right too. Two jobs: first move the box on the master, then show the numbers with Slide Number and Apply to All", p)


def pic(name, x, y, w, h):   # one of our drawings, as wide and as high as asked: it can be distorted
    root = OUT.parent
    src = next(f for f in (root / "powerpoint-pics" / f"{name}.svg", root / "word-pics" / f"{name}.svg") if f.exists()).read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', src)[1]
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="none">{re.sub(r"<title>.*?</title>", "", src[src.index(">", src.index("<svg")) + 1:src.rindex("</svg>")])}</svg>'


def head(x1, y1, x2, y2, col, w=6, s=22):   # an arrow like the one in PowerPoint: a line and a triangle whose point is at (x2, y2)
    n = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - ux * s, y2 - uy * s
    return f'<path d="M{x1} {y1}L{bx:.1f} {by:.1f}" stroke="{col}" stroke-width="{w}"/><path d="M{x2} {y2}L{bx - uy * s / 2:.1f} {by + ux * s / 2:.1f}L{bx + uy * s / 2:.1f} {by - ux * s / 2:.1f}z" fill="{col}"/>'


def callout(x, y, w, h, tx, ty, words, size=22, line=LINE):   # a rectangle with a tip at (tx, ty)
    dx, dy = tx - x - w / 2, ty - y - h / 2
    if abs(dy) * w >= abs(dx) * h:
        a, b, e = (x + w * 7 / 12, x + w * 10 / 12, y + h if dy > 0 else y) if dx > 0 else (x + w * 2 / 12, x + w * 5 / 12, y + h if dy > 0 else y)
        d = f"M{x} {y}" + (f"L{a} {e}L{tx} {ty}L{b} {e}" if dy < 0 else "") + f"L{x + w} {y}L{x + w} {y + h}" + (f"L{b} {e}L{tx} {ty}L{a} {e}" if dy > 0 else "") + f"L{x} {y + h}z"
    else:
        a, b = (y + h * 7 / 12, y + h * 10 / 12) if dy > 0 else (y + h * 2 / 12, y + h * 5 / 12)
        d = f"M{x} {y}L{x + w} {y}" + (f"L{x + w} {a}L{tx} {ty}L{x + w} {b}" if dx > 0 else "") + f"L{x + w} {y + h}L{x} {y + h}" + (f"L{x} {b}L{tx} {ty}L{x} {a}" if dx < 0 else "") + "z"
    ls = words if isinstance(words, (list, tuple)) else [words]
    return [f'<path d="{d}" fill="{PALE}" stroke="{line}" stroke-width="3" stroke-linejoin="round"/>', *[text(x + w / 2, y + h / 2 + size * 0.36 + (k - (len(ls) - 1) / 2) * size * 1.25, t, size=size, bold=True) for k, t in enumerate(ls)]]


def yellow(x, y, r=9):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd500" stroke="#5c4a00" stroke-width="3"/>'


def field(x, y, w, s, unit="cm"):   # a box with a number in it
    return [rect(x, y, w, 34, "#ffffff", "#64748b", 2, 4), left(x + 10, y + 24, s, 19), left(x + w + 8, y + 24, unit, 18)]


def table(x, y, w, rows, rh, size, heads=True, fills=None):
    out, cw = [], w / len(rows[0])
    for r, row in enumerate(rows):
        for c, t in enumerate(row):
            f = (fills or {}).get(r) or ("#156082" if heads and not r else "#ffffff")
            out += [rect(x + c * cw, y + r * rh, cw, rh, f, "#64748b", 2, 0), text(x + (c + 0.5) * cw, y + r * rh + rh / 2 + size * 0.36, t, size=size, bold=heads and not r, fill="#ffffff" if f == "#156082" else INK)]
    return out


def section_3():
    # Course page picture
    write("section-3-objects-on-a-slide", "One slide with a picture of an octopus, a callout box that points at its head, an arrow that points at its arm, and a small table", [
        rect(14, 14, 452, 312, line=PP, sw=5), left(34, 56, "Meet the octopus", 27, bold=True), pic("octopus", 34, 76, 210, 168), *callout(272, 78, 176, 62, 158, 116, "Hello!", 24), head(330, 200, 236, 200, DARKRED, 6), left(340, 207, "Arm", 23, bold=True), *table(34, 260, 412, [["Arms", "Bones"], ["8", "0"]], 27, 18)], h=340, w=480)

    # 1. The Format pane
    write("format-pane", "A slide with a penguin, and the Format pane beside it. The pane has a box for the height, a box for the width, a ticked Lock aspect ratio box, a box for the horizontal position and a box for the vertical position", [
        text(320, 34, "The Format pane", size=27, bold=True), rect(14, 56, 340, 250, line=LINE, sw=4), left(30, 92, "Meet the penguins", 21, bold=True), pic("penguin", 150, 130, 108, 144), f'<rect x="150" y="130" width="108" height="144" fill="none" stroke="{INK}" stroke-width="3"/>',
        f'<path d="M16 160H146" stroke="{PP}" stroke-width="4"/>', cap(17, 160, "h"), cap(147, 160, "h"), text(82, 150, "15", size=20, bold=True, fill=PP), f'<path d="M236 58V126" stroke="{PP}" stroke-width="4"/>', cap(236, 59, "v"), cap(236, 127, "v"), left(250, 114, "7", 20, bold=True, fill=PP),
        rect(372, 56, 254, 408, "#f8fafc", LINE, 3, 6), left(388, 88, "Format Picture", 22, bold=True), left(388, 122, "Size", 20, bold=True, fill=PP), left(388, 154, "Height", 19), *field(496, 131, 74, "8"), left(388, 196, "Width", 19), *field(496, 173, 74, "6"),
        rect(388, 220, 24, 24, "#1d4ed8", "#1d4ed8", 2, 4), f'<path d="M393 232l5 6l9 -12" fill="none" stroke="#ffffff" stroke-width="3.5"/>', left(422, 239, "Lock aspect ratio", 19), left(388, 288, "Position", 20, bold=True, fill=PP), left(388, 320, "Horizontal position", 19), *field(388, 330, 90, "15"), left(388, 394, "Vertical position", 19), *field(388, 404, 90, "7"),
        box(14, 326, 340, 138, BLUE, rx=10), left(32, 360, "Type the numbers.", 22, bold=True), left(32, 394, "Positions start at the top", 20), left(32, 422, "left corner of the slide.", 20), left(32, 450, "They are in centimetres.", 20)])

    # 1. The lock
    p = [text(320, 36, "Type a new height: 4 cm", size=27, bold=True)]
    for x, name, col, w, ok, a, b in ((14, "Lock aspect ratio is on", GREEN, 78, True, "The width changes too.", "The penguin looks right."), (330, "Lock aspect ratio is off", RED, 156, False, "Only the height changes.", "The penguin is distorted.")):
        p += [text(x + 148, 74, name, size=21, bold=True), rect(x, 88, 296, 268, sw=3), pic("penguin", x + 12, 116, 117, 156), text(x + 70, 300, "8 x 6 cm", size=19), arrow(f"M{x + 134} 196H{x + 164}", width=4), pic("penguin", x + (194 if ok else 172), 194, 58 if ok else 117, 78),
              text(x + 226, 300, "4 x 3 cm" if ok else "4 x 6 cm", size=19, bold=True), tick(x + 148, 334, ok), box(x, 372, 296, 92, col, rx=10), text(x + 148, 410, a, size=21, bold=True), text(x + 148, 442, b, size=20)]
    write("lock-aspect-ratio", "The same penguin twice, 8 cm high and 6 cm wide. Both get a new height of 4 cm. With Lock aspect ratio on, the width becomes 3 cm and the penguin looks right. With the lock off, the width stays 6 cm and the penguin is distorted", p)

    # 2. Lines and arrows
    write("lines-and-arrows", "A blue horizontal line, a green vertical line and a red arrow. The arrow starts at the label Tent and its arrowhead is at the tent. The start of the arrow is next to the words, and the end, with the arrowhead, is next to the thing that it points at", [
        text(320, 36, "Lines and arrows", size=27, bold=True), f'<path d="M30 84H290" stroke="#0070c0" stroke-width="8"/>', text(160, 118, "Horizontal line: blue, 6 pt", size=20), f'<path d="M350 62V164" stroke="#14532d" stroke-width="4"/>', left(370, 104, "Vertical line:", 20), left(370, 132, "dark green, 3 pt", 20),
        rect(30, 178, 580, 172, sw=3), left(56, 272, "Our tent", 28, bold=True), head(196, 264, 412, 264, "#b91c1c", 7, 26), f'<path d="M424 326L510 200L596 326z" fill="#ffc000" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/><path d="M484 326L510 262L536 326z" fill="#7c2d12"/>',
        text(210, 312, "start", size=20, fill="#334155"), text(362, 312, "arrowhead", size=20, bold=True), box(30, 370, 280, 94, BLUE, rx=10), text(170, 406, "Start", size=22, bold=True), text(170, 438, "next to the words", size=20), box(330, 370, 280, 94, GREEN, rx=10), text(470, 406, "Arrowhead", size=22, bold=True), text(470, 438, "next to the real thing", size=20)])

    # 3. Callouts
    p = [text(320, 36, "Box first, then the tip", size=27, bold=True)]
    for x, name, (bx, by), (tx, ty) in ((14, "1. Move the box", (30, 104), (76, 196)), (330, "2. Drag the yellow handle", (346, 104), (548, 220))):
        p += [text(x + 148, 72, name, size=21, bold=True), rect(x, 84, 296, 272, sw=3), pic("giraffe", x + 178, 176, 112, 168), *callout(bx, by, 156, 62, tx, ty, "I eat leaves", 21), yellow(tx, ty)]
    p += [box(14, 374, 296, 90, BLUE, rx=10), text(162, 410, "The tip moves with it.", size=21, bold=True), text(162, 442, "It points at nothing yet.", size=20), box(330, 374, 296, 90, GREEN, rx=10), text(478, 410, "Now only the tip moves.", size=21, bold=True), text(478, 442, "It points at the giraffe.", size=20)]
    write("callout-box-then-tip", "Two pictures of the same slide with a giraffe and a callout that says I eat leaves. First, the box is moved to its place, and the tip moves with it and points at nothing. Then the yellow handle is dragged, so that only the tip moves, and it points at the head of the giraffe", p)

    # 4. The Symbol box
    p = [text(320, 34, "The Symbol box", size=27, bold=True), rect(14, 52, 612, 318, "#f8fafc", LINE, 4, 8), left(34, 90, "Font:", 20), rect(90, 66, 200, 36, "#ffffff", "#64748b", 2, 4), left(102, 91, "(normal text)", 19), left(312, 90, "Subset:", 20), rect(392, 66, 216, 36, "#ffffff", "#64748b", 2, 4), left(404, 91, "Latin-1 Supplement", 19)]
    for k, t in enumerate("\u00a2\u00a3\u00a5\u00a7\u00a9\u00ae\u00b0\u00b1\u00b2\u00b3\u00bc\u00bd\u00be\u00d7\u00f7\u00b5\u00b6\u00bf"):
        x, y, on = 34 + k % 9 * 64, 118 + k // 9 * 60, t == "\u00b0"
        p += [rect(x, y, 62, 58, "#fde7df" if on else "#ffffff", PP if on else "#94a3b8", 5 if on else 2, 2), text(x + 31, y + 40, t, size=30, bold=on)]
    p += [left(34, 276, "Degree Sign", 21, bold=True), left(250, 276, "Character code:", 20), rect(404, 252, 90, 36, "#ffffff", PP, 4, 4), left(416, 277, "00B0", 20, bold=True), rect(382, 312, 106, 42, PP, PP, 2, 4), text(435, 340, "Insert", size=20, bold=True, fill="#ffffff"), rect(502, 312, 106, 42, "#ffffff", "#64748b", 2, 4), text(555, 340, "Close", size=20),
          box(14, 384, 296, 82, RED, rx=10), text(140, 434, "20 oC", size=30, bold=True), tick(280, 425, False), box(330, 384, 296, 82, GREEN, rx=10), text(456, 434, "20 \u00b0C", size=30, bold=True), tick(596, 425, True)]
    write("symbol-box", "The Symbol box in PowerPoint. At the top are the font and the subset Latin-1 Supplement. The degree sign is chosen, and its character code is 00B0. Under the box, 20 with a small letter o and C is wrong, and 20 with the degree sign and C is right", p)

    # 5. From data to a table
    data = [["Plant", "Price"], ["Basil", "\u20ac2"], ["Mint", "\u20ac3"]]
    p = [text(320, 36, "From given data to a table", size=27, bold=True)]
    for k, (name, a, col) in enumerate((("1. Count", "2 columns, 3 rows", BLUE), ("2. Insert", "Insert > Table", AMBER), ("3. Fill in", "Type each word", GREEN), ("4. Check", "Cell by cell", RED))):
        x, y = 14 + k % 2 * 316, 54 + k // 2 * 210
        p += [box(x, y, 296, 198, col, rx=10), left(x + 16, y + 34, name, 23, bold=True), left(x + 124, y + 34, a, 19)]
        if k == 0:
            p += [rect(x + 40, y + 52, 216, 130, "#ffffff", LINE, 2), *[q for r, row in enumerate(data) for q in (left(x + 66, y + 88 + r * 36, row[0], 22, bold=not r), left(x + 170, y + 88 + r * 36, row[1], 22, bold=not r))]]
        else:
            p += table(x + 40, y + 52, 216, [["", ""]] * 3 if k == 1 else data, 43, 22)
        if k == 3:
            p += [tick(x + 132 + c * 108, y + 116 + r * 43, True, 11) for r in range(2) for c in range(2)]
    write("from-data-to-table", "Four steps. 1, count: the data has 2 columns and 3 rows. 2, insert an empty table of that size. 3, fill in: type each word in its cell. 4, check cell by cell against the data", p)

    # 6. The three-part check
    p = [text(320, 36, "Three checks for every slide", size=27, bold=True)]
    for k, (name, q1, q2, col) in enumerate((("1. Overlap", "Does an object", "cover any words?", BLUE), ("2. Edges", "Is any part", "off the slide?", AMBER), ("3. Alt text", "Can a screen reader", "say what it shows?", GREEN))):
        y = 58 + k * 138
        p += [box(14, y, 612, 126, col, rx=10), left(270, y + 40, name, 24, bold=True), left(270, y + 72, q1, 21), left(270, y + 100, q2, 21)]
        if k == 0:
            p += [rect(34, y + 12, 180, 102, sw=3), left(46, y + 40, "\u2022 Keep calm", 19), left(46, y + 68, "\u2022 Call for help", 19), rect(96, y + 50, 104, 52, "#ffc000", INK, 3)]
        elif k == 1:
            p += [rect(34, y + 12, 180, 102, sw=3), left(46, y + 40, "First aid", 20, bold=True), pic("apple", 176, y + 50, 66, 60)]
        else:
            p += [pic("dog", 34, y + 12, 178, 102), f'<rect x="34" y="{y + 12}" width="178" height="102" fill="none" stroke="{LINE}" stroke-width="3"/>', rect(484, y + 14, 130, 98, "#ffffff", LINE, 3, 8), text(549, y + 44, "A brown", size=19), text(549, y + 70, "dog on", size=19), text(549, y + 96, "the grass", size=19)]
    write("three-checks", "Three checks for every slide. 1, overlap: does an object cover any words? The picture shows a yellow box on top of a bullet. 2, edges: is any part off the slide? The picture shows an apple that hangs over the edge. 3, alt text: can a screen reader say what it shows? The picture shows a dog with the words A brown dog on the grass", p)


C1, C2, C3, C4 = "#156082", "#c2570c", "#2e7d32", "#7b3fa0"   # the colours of the charts on the slides


def plot(x, y, w, h, rows, top, kind="column", names=True, size=17, gap=0.3, cols=(C1, C2)):   # a small chart. (x, y): the top left corner of its axes. top: the highest number on the axis
    out, n = [], len(rows)
    band = (h if kind in ("bar", "sbar") else w) / n
    for i, (name, *vals) in enumerate(rows):
        done, wide = 0, band * (1 - gap) / (1 if kind in ("stack", "sbar") else len(vals))
        for j, v in enumerate(vals):
            if kind in ("bar", "sbar"):
                b, low = v / top * w, y + h - band * (i + gap / 2) - wide * (1 if kind == "sbar" else j + 1)
                out.append(f'<rect x="{x + done if kind == "sbar" else x:.1f}" y="{low:.1f}" width="{b:.1f}" height="{wide:.1f}" fill="{cols[j]}"/>')
                done += b
            else:
                b, left_ = v / top * h, x + band * (i + gap / 2) + (0 if kind == "stack" else wide * j)
                out.append(f'<rect x="{left_:.1f}" y="{y + h - (done if kind == "stack" else 0) - b:.1f}" width="{wide:.1f}" height="{b:.1f}" fill="{cols[j]}"/>')
                done += b
        if names:
            out.append(text(x - 8, round(y + h - band * (i + 0.5) + 6), name, size=size, anchor="end") if kind in ("bar", "sbar") else text(round(x + band * (i + 0.5)), y + h + size + 3, name, size=size))
    return out + [f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="3"/>']


def pie(cx, cy, r, parts, pull=None, by=0.16):   # parts: numbers, from the top and to the right. pull: the number of the sector that is pulled out
    out, a, total = [], 0, sum(parts)
    for i, v in enumerate(parts):
        z = a + v / total * 2 * math.pi
        m, d = (a + z) / 2, r * by if i == pull else 0
        ox, oy = cx + d * math.sin(m), cy - d * math.cos(m)
        out.append(f'<path d="M{ox:.1f} {oy:.1f}L{ox + r * math.sin(a):.1f} {oy - r * math.cos(a):.1f}A{r} {r} 0 {int(z - a > math.pi)} 1 {ox + r * math.sin(z):.1f} {oy - r * math.cos(z):.1f}Z" fill="{(C1, C2, C3, C4)[i]}" stroke="#ffffff" stroke-width="2.5"/>')
        a = z
    return out


def turned(x, y, s, size=20, **kw):   # words that go up the side of a chart
    return text(x, y, s, size=size, **kw).replace("<text ", f'<text transform="rotate(-90 {x} {y})" ', 1)


def section_4():   # the picture of the section, and lessons 1 to 4
    write("section-4-charts-for-the-exam", "One slide with a column chart on the left, three bullets on the right, and a small pie chart with one sector pulled out", [
        rect(14, 14, 452, 312, line=PP, sw=5), left(34, 54, "When we fly", 27, bold=True), *plot(50, 86, 224, 184, [["Fri", 24, 20], ["Sat", 42, 35], ["Sun", 38, 27]], 46, size=22), left(296, 100, "\u2022 At sunrise", 22), left(296, 134, "\u2022 In the evening", 22), *pie(366, 236, 66, [40, 25, 35], 0)], h=340, w=480)

    # 1. The four kinds
    two = [["Sat", 30, 20], ["Sun", 20, 25]]
    p = [text(320, 32, "The same numbers, four charts", size=26, bold=True)]
    for k, (name, exam, kind, col) in enumerate((("Clustered Column", "Exam: vertical bar chart", "column", GREEN), ("Clustered Bar", "Sideways bars", "bar", AMBER), ("Stacked Column", "The parts make a total", "stack", BLUE), ("Pie", "The parts of one whole", "pie", RED))):
        x, y = 14 + k % 2 * 316, 48 + k // 2 * 212
        p += [box(x, y, 296, 202, col, rx=10), rect(x + 14, y + 12, 268, 120, "#ffffff", LINE, 2)]
        p += pie(x + 148, y + 72, 50, [30, 20]) + [left(x + 214, y + 66, "Sat", 19), text(x + 82, y + 66, "Sun", size=19, anchor="end")] if kind == "pie" else plot(x + (66 if kind == "bar" else 40), y + 22, 200 if kind == "bar" else 216, 100 if kind == "bar" else 82, two, 52, kind, size=19)
        p += [text(x + 148, y + 160, name, size=22, bold=True), text(x + 148, y + 188, exam, size=20)]
    write("chart-types-exam", "Four charts with the same numbers for Saturday and Sunday. Clustered Column has upright bars side by side: the exam calls it a vertical bar chart. Clustered Bar has sideways bars. Stacked Column puts the parts on top of each other, so that they make a total. Pie shows the parts of one whole", p)

    # 2. From a data file to a chart
    data = [["Month", "Cars", "Visitors", "Lorries"], ["May", "120", "2400", "30"], ["June", "180", "3900", "34"], ["July", "260", "6100", "41"]]
    p = [text(320, 34, "Take only what the task asks for", size=26, bold=True), box(14, 50, 612, 48, BLUE, rx=10), text(320, 81, "Task: show the cars and the lorries for each month", size=21, bold=True)]
    ws = (100, 80, 110, 100)
    for r, row in enumerate([["A", "B", "C", "D"], *data]):
        x = 126
        for c, t in enumerate(row):
            on = c != 2
            p += [rect(x, 110 + r * 32, ws[c], 32, "#14532d" if on and not r else "#e2e8f0" if not r else "#cfe8d5" if on else "#ffffff", "#64748b", 2, 0), text(x + ws[c] / 2, 133 + r * 32, t, size=19, bold=r < 2, fill="#ffffff" if on and not r else INK)]
            x += ws[c]
    p += [arrow("M320 274V304", width=4), rect(60, 310, 520, 156, sw=3), *plot(120, 326, 290, 104, [["May", 120, 30], ["June", 180, 34], ["July", 260, 41]], 270, size=19), rect(440, 346, 18, 18, C1, C1, 1, 0), left(466, 362, "Cars", 19), rect(440, 378, 18, 18, C2, C2, 1, 0), left(466, 394, "Lorries", 19)]
    write("data-file-to-chart", "A data file with the columns Month, Cars, Visitors and Lorries. The task asks for the cars and the lorries for each month. So columns A, B and D are selected and column C, Visitors, is left out. Under it is the chart, with only cars and lorries for each month", p)

    # 3. The parts of a chart
    p = [rect(14, 14, 612, 452, sw=3), text(350, 56, "Library loans in spring", size=26, bold=True), text(560, 88, "Chart title", size=20, bold=True, fill=PP), arrow("M508 80L480 66", color=PP, head=False, width=3)]
    p += plot(170, 104, 400, 212, [["January", 64], ["February", 52], ["March", 71]], 80, size=21, gap=0.45)
    p += [text(160, 316 - v * 212 // 80 + 7, str(v), size=20, anchor="end") for v in (0, 20, 40, 60, 80)]
    p += [turned(116, 210, "Number of Loans", 22, bold=True), text(370, 374, "Month", size=22, bold=True),
          box(28, 396, 284, 58, BLUE, rx=10), text(170, 420, "Value axis: the numbers", size=20, bold=True), text(170, 444, "Its title: Number of Loans", size=19), box(328, 396, 284, 58, GREEN, rx=10), text(470, 420, "Category axis: the names", size=20, bold=True), text(470, 444, "Its title: Month", size=19)]
    write("chart-parts-exam", "A column chart with its parts. The chart title at the top is Library loans in spring. The value axis at the side has the numbers, and its title is Number of Loans. The category axis at the bottom has the names January, February and March, and its title is Month", p)

    # 4. The scale
    p = [text(320, 34, "Three numbers make the scale", size=26, bold=True), rect(14, 50, 612, 320, sw=3)]
    p += plot(120, 80, 230, 240, [["Fri", 28], ["Sat", 46], ["Sun", 39]], 60, size=21, gap=0.4)
    for v in (0, 15, 30, 45, 60):
        y = 320 - v * 4
        p += [f'<path d="M112 {y}H120" stroke="{INK}" stroke-width="3"/>', text(104, y + 7, str(v), size=22, anchor="end", bold=True)]
    p += [arrow("M396 80H360", color=PP, head=False, width=4), left(404, 76, "Axis maximum: 60", 21, bold=True), left(404, 102, "where the axis ends", 19), f'<path d="M360 144h16v52h-16" fill="none" stroke="{PP}" stroke-width="4"/>', left(404, 164, "Increment: 15", 21, bold=True), left(404, 190, "from one number", 19), left(404, 214, "to the next", 19),
          arrow("M396 320H360", color=PP, head=False, width=4), left(404, 310, "Axis minimum: 0", 21, bold=True), left(404, 336, "where the axis starts", 19),
          box(14, 384, 612, 82, BLUE, rx=10), text(320, 418, "PowerPoint: Minimum 0, Maximum 60, Major unit 15", size=21, bold=True), text(320, 448, "The exam says increments of 15.", size=20)]
    write("axis-scale-exam", "A column chart with the numbers 0, 15, 30, 45 and 60 on its value axis. The axis minimum is 0, where the axis starts. The axis maximum is 60, where the axis ends. The increment is 15, the gap from one number to the next. PowerPoint calls these Minimum, Maximum and Major unit", p)


def tops(x, y, w, h, rows, top, inside=False, size=18, gap=0.3, col=INK):   # the numbers of a chart that plot() drew with the same x, y, w, h, rows, top and gap: on top of the columns, or inside them
    band, out = w / len(rows), []
    for i, (_, *vals) in enumerate(rows):
        wide = band * (1 - gap) / len(vals)
        out += [text(round(x + band * (i + gap / 2) + wide * (j + 0.5)), round(y + h - v / top * h + (size + 3 if inside else -6)), str(v), size=size, bold=True, fill="#ffffff" if inside else col) for j, v in enumerate(vals)]
    return out


def section_4b():   # lessons 5 to 7
    # 5. Data labels and the legend
    one, two = [["Orange", 38], ["Apple", 24], ["Mango", 31]], [["Orange", 38, 20], ["Apple", 24, 28], ["Mango", 31, 22]]
    p = [text(320, 32, "Labels and legend: what helps?", size=26, bold=True)]
    for k, (name, say, rows, good) in enumerate((("Inside End", "Numbers in the columns", one, None), ("Outside End", "Numbers above the columns", one, None), ("Two series", "The legend helps", two, True), ("One series", "The legend adds nothing", one, False))):
        x, y = 14 + k % 2 * 316, 48 + k // 2 * 212
        p += [box(x, y, 296, 202, (BLUE, BLUE, GREEN, AMBER)[k], rx=10), rect(x + 14, y + 12, 268, 128, "#ffffff", LINE, 2)]
        p += plot(x + 28, y + (34 if k < 2 else 20), 240, 80 if k < 2 else 64, rows, 40, size=17, gap=0.4)
        if k < 2:
            p += tops(x + 28, y + 34, 240, 80, rows, 40, inside=not k, gap=0.4)
        elif k == 2:
            p += [rect(x + 40, y + 116, 14, 14, C1, C1, 1, 0), left(x + 60, y + 130, "Morning", 17), rect(x + 146, y + 116, 14, 14, C2, C2, 1, 0), left(x + 166, y + 130, "Afternoon", 17)]
        else:
            p += [rect(x + 104, y + 116, 14, 14, C1, C1, 1, 0), left(x + 124, y + 130, "Glasses", 17)]
        p += [text(x + 148, y + 166, name, size=22, bold=True), text(x + 148, y + 191, say, size=19)]
        if good is not None:
            p.append(tick(x + 262, y + 160, good, 14))
    write("labels-and-legend", "Four column charts. With Inside End, the numbers are in the columns. With Outside End, the numbers are above the columns. A chart with two series, Morning and Afternoon, needs its legend, because it says which colour is which. A chart with one series has a legend that adds nothing", p)

    # 6. A pie in three steps
    parts, names = [45, 25, 20, 10], ["Popcorn", "Nachos", "Ice cream", "Sweets"]
    p = [text(320, 34, "A pie chart for the exam, in three steps", size=26, bold=True)]
    for k, (t, a, b, col) in enumerate((("1. Numbers", "Data labels: tick", "Percentage", BLUE), ("2. Names", "Add Category Name.", "Outside, no legend", AMBER), ("3. Sector", "Pull out only the one", "that the task names", GREEN))):
        y = 48 + k * 142
        p += [box(14, y, 612, 134, col, rx=10), left(30, y + 40, t, 24, bold=True), left(30, y + 76, a, 20), left(30, y + 104, b, 20), rect(268, y + 8, 346, 118, "#ffffff", LINE, 2)]
        cx, cy, r = 361 if k == 0 else 441, y + 67, 44
        p += pie(cx, cy, r, parts, 0 if k == 2 else None, 0.2)
        a0 = 0
        for i, v in enumerate(parts):
            m = (a0 + v / 200) * 2 * math.pi
            a0 += v / 100
            push = 9 if k == 2 and i == 0 else 0
            if k == 0:
                p += [text(round(cx + (r + 6) * math.sin(m)), round(cy - (r + 6) * math.cos(m) + (4, 16, 6, -1)[i]), f"{v}%", size=17, anchor="start" if math.sin(m) > 0 else "end"), rect(474, y + 21 + i * 25, 15, 15, (C1, C2, C3, C4)[i], (C1, C2, C3, C4)[i], 1, 0), left(498, y + 35 + i * 25, names[i], 18)]
            else:
                sx, qx, qy = math.sin(m), (-12 if i == 1 else 0) + cx + (r + 8 + push) * math.sin(m), cy - (r + 8 + push) * math.cos(m)
                p.append(text(round(qx), round(qy + (6, 1, 6, 6)[i]), f"{names[i]} {v}%", size=17, anchor="start" if sx > 0 else "end"))
    write("pie-in-three-steps", "A pie chart in three steps. 1, numbers: tick Percentage in the data labels. The chart still has a legend with the names. 2, names: add Category Name, choose Outside End and take the legend away. Now Popcorn 45%, Nachos 25%, Ice cream 20% and Sweets 10% are beside their sectors. 3, sector: pull out only the one that the task names, here Popcorn", p)

    # 7. The mark check
    p = [text(320, 34, "Look at the slide as the examiner does", size=26, bold=True), rect(14, 50, 612, 250, "#ffffff", PP, 5), left(36, 92, "Friday is bowling night", 27, bold=True)]
    p += plot(74, 128, 230, 122, [["Fri", 42], ["Sat", 65], ["Sun", 53]], 72, size=20, gap=0.4) + tops(74, 128, 230, 122, [["", 42], ["", 65], ["", 53]], 72, size=19, gap=0.4) + [turned(56, 190, "Games", 20)]
    p += [rect(28, 106, 296, 184, "none", "#64748b", 2, 0), *[left(350, 146 + i * 46, "\u2022 " + t, 23) for i, t in enumerate(("We open at five", "Shoes are free", "Bring your friends"))]]
    for k, (t, a) in enumerate((("Correct side", "left or right, as in the task"), ("No overlap", "no words are covered"), ("No split words", "no word cut in two"), ("All labels", "fully visible"))):
        x, y = 14 + k % 2 * 316, 314 + k // 2 * 78
        p += [box(x, y, 296, 70, GREEN, rx=10), tick(x + 34, y + 35, True), left(x + 64, y + 31, t, 21, bold=True), left(x + 64, y + 57, a, 19)]
    write("chart-mark-check", "A finished slide with a column chart on the left and three bullets on the right. Under it are four checks. The chart is on the side that the task says. No words are covered. No word is cut in two. All labels are fully visible", p)


def inset(drawing, x, y, w, h):   # a picture of scripts/make_powerpoint_igcse_media.py inside a diagram
    return re.sub(r'^<svg [^>]*?viewBox="([^"]+)"[^>]*>', rf'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="\1">', drawing)


def bullets(x, y, points, size=20, step=32):
    return [left(x, y + k * step, "\u2022 " + t, size) for k, t in enumerate(points)]


def play(x, y, r=20):   # a round Play button
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111827" stroke="#ffffff" stroke-width="3"/><path d="M{x - r * 0.32:.1f} {y - r * 0.5:.1f}L{x + r * 0.55:.1f} {y}L{x - r * 0.32:.1f} {y + r * 0.5:.1f}z" fill="#ffffff"/>'


def thumb(x, y, n, title, on=False, cut=False, w=104, h=58):   # a slide in the slide list
    p = [text(x + 14, y + 26, str(n), size=20, bold=True), rect(x + 32, y, w, h, "#ffffff", PP if on else LINE, 4 if on else 2), text(x + 32 + w / 2, y + h / 2 + 6, title, size=17, fill="#94a3b8" if cut else INK)]
    return p + ([f'<path d="M{x + 1} {y + 8}L{x + 27} {y + 34}" stroke="{RED[1]}" stroke-width="4" stroke-linecap="round"/>'] if cut else [])


def section_5():
    from make_powerpoint_igcse_media import SPEAKER, hot_chocolate, marble_run
    # Course page picture
    write("section-5-sound-video-and-movement", "A slide with a video and a speaker icon, and beside it a slide list with a line through the number of slide 3", [
        *[q for k, t in enumerate(("Start", "Video", "Rota", "Visit")) for q in thumb(6, 20 + k * 78, k + 1, t, on=k == 1, cut=k == 2, w=88, h=60)],
        rect(146, 20, 320, 296, line=PP, sw=5), left(164, 62, "Marbles roll", 27, bold=True), inset(marble_run(1.4), 164, 82, 284, 160), play(306, 162, 26), inset(SPEAKER, 408, 258, 44, 44), *bullets(166, 278, ["Listen for the bell"], 20)], h=340, w=480)

    # 1. Three kinds
    p = [text(320, 34, "What does the task ask for?", size=26, bold=True)]
    for k, (name, file, moves, sound, col) in enumerate((("Still image", "cup.png", False, False, BLUE), ("Animated image", "cup.gif", True, False, AMBER), ("Video clip", "run.mp4", True, True, GREEN))):
        x = 10 + k * 210
        p += [box(x, 52, 200, 412, col, rx=12), rect(x + 14, 66, 172, 160, "#ffffff", LINE, 2)]
        p += [inset(marble_run(2), x + 18, 98, 164, 92), play(x + 100, 144, 20)] if k == 2 else [inset(hot_chocolate(0 if not k else 0.5), x + 36, 74, 128, 146)]
        p += [text(x + 100, 262, name, size=22, bold=True), text(x + 100, 294, file, size=20)]
        for j, (w, yes) in enumerate((("moves", moves), ("sound", sound))):
            p += [tick(x + 38, 340 + j * 56, yes, 17), left(x + 62, 347 + j * 56, ("can have sound" if w == "sound" else w) if yes else "no " + w.replace("moves", "movement"), 19)]
    write("still-animated-video", "Three cards. A still image, such as cup.png, has no movement and no sound. An animated image, such as cup.gif, moves but has no sound. A video clip, such as run.mp4, moves and can have sound", p)

    # 2. Three ways to start
    p = [text(320, 34, "How does the video start?", size=26, bold=True)]
    hand = lambda x, y: f'<path d="M{x} {y}l0 30l8 -7l7 15l8 -4l-7 -14l11 -1z" fill="#ffffff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'   # noqa: E731
    for k, (name, say, col) in enumerate((("Automatically", "By itself. No click.", GREEN), ("When Clicked On", "A click on the video", AMBER), ("In Click Sequence", "A click anywhere", BLUE))):
        y = 50 + k * 140
        p += [box(14, y, 612, 130, col, rx=12), rect(30, y + 11, 200, 108, "#ffffff", PP, 3), left(44, y + 40, "Our run", 19, bold=True), inset(marble_run(1.2), 128, y + 30, 92, 52)]
        p += [play(174, y + 56, 15)] if k == 0 else [hand(172, y + 54)] if k == 1 else [hand(66, y + 66)]
        p += [left(254, y + 58, name, 25, bold=True), left(254, y + 94, say, 22)]
    write("how-a-video-starts", "Three ways a video can start. Automatically: by itself, with no click. When Clicked On: a click on the video itself. In Click Sequence: a click anywhere on the slide", p)

    # 3. The audio icon
    p = [text(320, 34, "Where does the audio icon go?", size=26, bold=True)]
    for k, (t, a) in enumerate((("Good", "An empty corner"), ("Not good", "It covers the words"))):
        x = 14 + k * 316
        p += [box(x, 54, 296, 300, GREEN if not k else RED, rx=12), rect(x + 14, 68, 268, 170, "#ffffff", LINE, 3), left(x + 30, 104, "Find the beat", 23, bold=True), *bullets(x + 30, 140, ["Listen first", "Clap with it", "Then move"], 20, 32)]
        p += [inset(SPEAKER, x + 230, 188, 42, 42) if not k else inset(SPEAKER, x + 68, 130, 48, 48), tick(x + 40, 284, not k), left(x + 72, 292, t, 24, bold=True), left(x + 30, 330, a, 21)]
    p += [box(14, 370, 612, 96, BLUE, rx=12), text(320, 408, "Hide During Show hides the icon.", size=22, bold=True), text(320, 442, "Use it only if the sound starts automatically.", size=21)]
    write("place-for-the-audio-icon", "Two slides with an audio icon. On the good slide, the icon is in an empty corner. On the other slide, it covers the words of a bullet. Under them: Hide During Show hides the icon, so use it only if the sound starts automatically", p)

    # 4. Set once, Apply To All
    p = [text(320, 34, "Set one slide, then share it", size=26, bold=True), box(14, 54, 236, 412, BLUE, rx=12), text(132, 88, "One slide", size=22, bold=True), rect(40, 102, 184, 104, "#ffffff", PP, 5), text(132, 162, "Slide 1", size=23, bold=True)]
    for k, (n, t) in enumerate((("1", "Fade"), ("2", "Duration: 1 s"), ("3", "Apply To All"))):
        p += [f'<circle cx="48" cy="{252 + k * 70}" r="19" fill="{PP}"/>', text(48, 259 + k * 70, n, size=20, bold=True, fill="#ffffff"), left(80, 260 + k * 70, t, 23, bold=k == 2)]
    p += [arrow("M262 260H338", width=6), box(352, 54, 274, 412, GREEN, rx=12), text(489, 88, "Every slide", size=22, bold=True)]
    for k in range(4):
        x, y = 368 + k % 2 * 126, 104 + k // 2 * 132
        p += [rect(x, y, 116, 72, "#ffffff", LINE, 3), text(x + 58, y + 43, f"Slide {k + 1}", size=19), text(x + 58, y + 98, "\u2605 Fade, 1 s", size=18, bold=True)]
    p += [text(489, 396, "The same effect", size=21), text(489, 426, "and the same time", size=21)]
    write("set-once-apply-to-all", "On one slide you do three steps: 1 Fade, 2 Duration 1 second, 3 Apply To All. An arrow goes to four slides. Every slide now has a star and Fade, 1 second: the same effect and the same time", p)

    # 5. Animation Painter
    p = [text(320, 34, "Animation Painter copies the movement", size=26, bold=True)]
    for k, (t, pts) in enumerate((("What you can see", ("A robot", "A clock", "A bridge")), ("How to vote", ("Look", "Choose", "Vote")))):
        x = 14 + k * 366
        p += [rect(x, 60, 246, 214, line=PP if k else LINE, sw=4), left(x + 16, 98, t, 23, bold=True)]
        for j, b in enumerate(pts):
            p += [f'<rect x="{x + 12}" y="{118 + j * 48}" width="28" height="28" fill="#ffffff" stroke="{PP}" stroke-width="3"/>', text(x + 26, 139 + j * 48, str(j + 1), size=19, bold=True), left(x + 52, 140 + j * 48, "\u2022 " + b, 21)]
    p += [f'<path d="M296 128h40v24h-40z" fill="{AMBER[1]}"/><path d="M336 134h12v26h-30v14" fill="none" stroke="{INK}" stroke-width="5"/><path d="M311 172h14v34h-14z" fill="{INK}"/>', arrow("M268 232H368", width=5)]
    for k, (n, a) in enumerate((("1", "Click the list that moves already."), ("2", "Click Animation Painter."), ("3", "Click the other list."))):
        p += [box(14, 292 + k * 60, 612, 52, (BLUE, AMBER, GREEN)[k], rx=10), left(34, 326 + k * 60, n, 24, bold=True), left(70, 326 + k * 60, a, 22)]
    write("animation-painter-two-lists", "Two slides with lists. The points of the first list have the animation numbers 1, 2 and 3. A paint brush and an arrow go to the second list, which now has the same numbers. Steps: 1, click the list that moves already. 2, click Animation Painter. 3, click the other list", p)

    # 6. A hidden slide
    p = [text(320, 34, "Slide 4 is hidden", size=26, bold=True), box(14, 52, 236, 414, BLUE, rx=12), text(132, 86, "In the slide list", size=22, bold=True)]
    for k, t in enumerate(("Start", "Visit", "Shop", "Rota", "End")):
        p += thumb(44, 100 + k * 70, k + 1, t, cut=k == 3)
    p += [box(268, 52, 358, 260, GREEN, rx=12), text(447, 86, "In the slide show", size=22, bold=True), rect(286, 110, 138, 86, "#ffffff", LINE, 3), text(355, 160, "Slide 3", size=23, bold=True), arrow("M430 153H464", width=5), rect(472, 110, 138, 86, "#ffffff", LINE, 3), text(541, 160, "Slide 5", size=23, bold=True), text(447, 240, "After slide 3 comes slide 5.", size=21), text(447, 274, "Nobody sees slide 4.", size=21),
          box(268, 326, 358, 140, AMBER, rx=12), text(447, 360, "Your evidence", size=22, bold=True), text(447, 396, "The line through the 4", size=21), text(447, 428, "The last slide is still 5", size=21)]
    write("a-hidden-slide", "On the left, a slide list with slides 1 to 5. The number 4 has a line through it. On the right, the slide show goes from slide 3 to slide 5, so nobody sees slide 4. Your evidence: the line through the 4, and the last slide is still 5", p)


LINK = "#0563c1"


def linked(x, y, before, words, after="", size=21, anchor="start"):   # a line with blue, underlined words
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{INK}" xml:space="preserve">{before}<tspan fill="{LINK}" text-decoration="underline" font-weight="700">{words}</tspan>{after}</text>'


def pointer(x, y):
    return f'<path d="M{x} {y}l0 30l8 -7l7 15l8 -4l-7 -14l11 -1z" fill="#ffffff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'


def sun(cx, cy, r, fill="#156082"):
    p = [f'<circle cx="{cx}" cy="{cy}" r="{r * 0.5}" fill="{fill}"/>']
    for k in range(8):
        a = k * math.pi / 4
        p.append("<path d=\"M" + "L".join(f"{cx + r * q * math.sin(a + d):.1f} {cy - r * q * math.cos(a + d):.1f}" for q, d in ((1, 0), (0.62, 0.24), (0.62, -0.24))) + f"Z\" fill=\"{fill}\"/>")
    return "".join(p)


def home(x, y, w=64):
    c, m, g = x + w / 2, y + w / 2, w * 0.28
    return f'<rect x="{x}" y="{y}" width="{w}" height="{w}" fill="#156082"/><path d="M{c} {m - g}L{c - g} {m}h{g * 0.3}v{g}h{g * 1.4}v{-g}h{g * 0.3}z" fill="#ffffff"/>'


def section_6():
    # Course page picture
    write("section-6-links-and-buttons", "A slide with a blue link and a home button. An arrow goes from the link to another slide", [
        rect(14, 24, 270, 190, line=PP, sw=5), left(32, 66, "Our courses", 27, bold=True), linked(32, 112, "Try the ", "bread course", size=22), left(32, 146, "or bake a cake", 22), home(212, 146, 52), pointer(238, 106),
        f'<path d="M150 218V268H232" fill="none" stroke="{LINE}" stroke-width="5"/>', arrow("M230 268H278", width=5), rect(290, 196, 176, 126, sw=4), left(306, 236, "Bread", 26, bold=True), left(306, 272, "Four evenings", 20)], h=340, w=480)

    # 1. Where a link can go
    p = [text(320, 34, "Where can a link go?", size=26, bold=True), rect(14, 172, 200, 136, line=PP, sw=4), left(30, 206, "Contact", 22, bold=True), linked(30, 244, "", "Click here", size=22), pointer(116, 244)]
    for k, (t, a, col) in enumerate((("Another slide", "Place in This Document", BLUE), ("A file", "Existing File or Web Page", AMBER), ("A website", "Existing File or Web Page", AMBER), ("A new email", "E-mail Address", GREEN))):
        y = 54 + k * 104
        p += [box(312, y, 314, 90, col, rx=12), left(330, y + 38, t, 24, bold=True), left(330, y + 70, a, 20), arrow(f"M220 {206 + k * 22}L302 {y + 46}", width=4)]
    write("four-places-for-a-link", "A link on a slide can go to four places. Another slide: choose Place in This Document. A file or a website: choose Existing File or Web Page. A new email: choose E-mail Address", p)

    # 2. Why a link breaks
    p = [text(320, 34, "The link remembers the name and the place", size=26, bold=True)]
    folder = lambda x, y, name: [f'<path d="M{x} {y + 18}h70l14 16h188v118h-272z" fill="#fde68a" stroke="#92400e" stroke-width="3" stroke-linejoin="round"/>', text(x + 136, y + 58, name, size=20, bold=True)]   # noqa: E731
    doc = lambda x, y, name, col=LINE: [rect(x, y, 116, 50, "#ffffff", col, 3), text(x + 58, y + 32, name, size=18)]   # noqa: E731
    for k, (t, good) in enumerate((("Together in one folder", True), ("The file has a new name", False))):
        y = 52 + k * 208
        p += [box(14, y, 612, 196, GREEN if good else RED, rx=12), *folder(32, y + 12, "School"), *doc(44, y + 84, "slides.pptx", PP), *doc(176, y + 84, "menu.docx" if good else "food.docx"), tick(356, y + 40, good), left(384, y + 47, t, 20 if good else 19, bold=True)]
        p += [left(340, y + 96, "The link looks for", 20), left(340, y + 126, "menu.docx", 21, bold=True), left(340, y + 160, "and finds it." if good else "and finds nothing.", 20)]
    write("why-a-link-breaks", "Two folders. In the first one, slides.pptx and menu.docx are together. The link looks for menu.docx and finds it. In the second one, the file has the new name food.docx. The link looks for menu.docx and finds nothing, so it is broken", p)

    # 3. An email link
    p = [text(320, 34, "A click starts a new email", size=26, bold=True), rect(14, 56, 612, 122, line=PP, sw=4), left(36, 98, "Ask us", 26, bold=True), linked(36, 142, "", "Write to the garden team", size=24), pointer(236, 142), arrow("M320 184V220", width=5),
         rect(60, 228, 520, 238, sw=3), f'<rect x="60" y="228" width="520" height="44" fill="#334155"/>', text(320, 258, "New message", size=21, bold=True, fill="#ffffff"), left(82, 312, "To:", 21, bold=True), left(180, 312, "team@beegarden.example", 21), '<path d="M80 326H560M80 372H560" stroke="#94a3b8" stroke-width="2"/>', left(82, 358, "Subject:", 21, bold=True), left(180, 358, "My question", 21), left(82, 410, "You write the rest", 20), left(82, 440, "and send it yourself.", 20)]
    write("a-link-to-an-email", "A click on the link Write to the garden team starts a new message. The box To has team@beegarden.example and the box Subject has My question. You write the rest and send it yourself", p)

    # 4. ScreenTip
    flower = lambda x, y: "".join(f'<ellipse cx="{x}" cy="{y - 26}" rx="15" ry="22" fill="#ec4899" transform="rotate({a} {x} {y})"/>' for a in range(0, 360, 60)) + f'<path d="M{x} {y + 14}v70" stroke="#15803d" stroke-width="8"/><circle cx="{x}" cy="{y}" r="16" fill="#facc15"/>'   # noqa: E731
    p = [text(320, 34, "A ScreenTip says where the link goes", size=26, bold=True), rect(14, 54, 612, 250, line=PP, sw=4), left(40, 104, "Help the bees", 28, bold=True), *bullets(40, 156, ("They need flowers", "They drink water"), 22, 42), flower(470, 150), pointer(486, 170),
         rect(396, 256, 216, 38, "#fffbeb", INK, 2), text(504, 282, "See the plants", size=20)]
    for k, (t, a, col) in enumerate((("ScreenTip", ("For people with a mouse:", "where does it go?"), BLUE), ("Alt text", ("For people who cannot see:", "what is in the picture?"), GREEN))):
        x = 14 + k * 316
        p += [box(x, 322, 296, 144, col, rx=12), text(x + 148, 358, t, size=24, bold=True), text(x + 148, 398, a[0], size=20), text(x + 148, 430, a[1], size=20)]
    write("a-screentip", "The mouse rests on a picture of a flower, and a small label says See the plants. This is a ScreenTip: it tells people with a mouse where the link goes. Alt text is something else: it tells people who cannot see what is in the picture", p)

    # 5. Action buttons
    p = [text(320, 34, "Any shape can be a button", size=26, bold=True)]
    tri = lambda x, y, right: f'<rect x="{x}" y="{y}" width="64" height="64" fill="#156082"/><path d="M{x + (20 if right else 44)} {y + 14}v36L{x + (48 if right else 16)} {y + 32}z" fill="#ffffff"/>'   # noqa: E731
    star = lambda cx, cy, r: '<path d="M' + "L".join(f"{cx + r * (1 if k % 2 == 0 else 0.42) * math.sin(k * math.pi / 5):.1f} {cy - r * (1 if k % 2 == 0 else 0.42) * math.cos(k * math.pi / 5):.1f}" for k in range(10)) + 'Z" fill="#156082"/>'   # noqa: E731
    p += [box(14, 52, 302, 210, BLUE, rx=12), text(165, 86, "Ready-made", size=22, bold=True), tri(40, 104, False), tri(133, 104, True), home(226, 104), text(72, 194, "Back", size=19), text(165, 194, "Next", size=19), text(258, 194, "Home", size=19), text(165, 238, "Shapes > Action Buttons", size=20)]
    p += [box(324, 52, 302, 210, AMBER, rx=12), text(475, 86, "Your own shape", size=22, bold=True), sun(400, 146, 46), star(550, 150, 46), text(475, 238, "Shape, then Insert > Action", size=20)]
    p += [rect(60, 280, 520, 186, sw=3), '<rect x="60" y="280" width="520" height="42" fill="#334155"/>', text(320, 309, "Action Settings", size=21, bold=True, fill="#ffffff"), f'<circle cx="92" cy="358" r="11" fill="#ffffff" stroke="{INK}" stroke-width="3"/><circle cx="92" cy="358" r="5" fill="{INK}"/>', left(116, 365, "Hyperlink to:", 22, bold=True), rect(116, 382, 400, 44, "#ffffff", LINE, 2), left(132, 411, "First Slide", 21), f'<path d="M488 398l9 11l9 -11" fill="none" stroke="{INK}" stroke-width="3"/>', left(116, 452, "Pick the slide that the task names.", 19)]
    write("action-buttons-and-shapes", "On the left, ready-made action buttons: Back, Next and Home, from Shapes, Action Buttons. On the right, your own shapes: a sun and a star. Draw the shape, then choose Insert, Action. Under them, the Action Settings box with Hyperlink to: First Slide", p)

    # 6. Test
    p = [text(320, 34, "Click every link once", size=26, bold=True)]
    for k, (t, a, b, col) in enumerate((("1. Start the show", "Links do not work", "while you edit.", BLUE), ("2. Click", "Does it go to", "the right place?", GREEN), ("3. Repair", "Edit Link: a new place", "Remove Link: words stay", AMBER))):
        y = 52 + k * 140
        p += [box(14, y, 612, 130, col, rx=12), left(34, y + 42, t, 24, bold=True), left(34, y + 78, a, 21), left(34, y + 106, b, 21), rect(330, y + 13, 280, 104, "#ffffff", LINE, 3)]
    p += [play(470, 117, 32), linked(348, 262, "", "park rules", size=22), pointer(420, 262), tick(508, 256, True), tick(562, 256, False), rect(348, 354, 244, 36, "#e2e8f0", LINE, 2), left(364, 379, "Edit Link", 21), rect(348, 394, 244, 36, "#ffffff", LINE, 2), left(364, 419, "Remove Link", 21)]
    write("test-every-link", "Three steps. 1, start the show, because links do not work while you edit. 2, click: does the link go to the right place? 3, repair: Edit Link gives it a new place, and Remove Link takes it away while the words stay", p)


MONO, GREY = "#334155", ("#f1f5f9", "#475569")


def window(x, y, w, h, name, size=19):   # a window or a box of PowerPoint with its name
    return [rect(x, y, w, h, "#ffffff", MONO, 3), f'<rect x="{x}" y="{y}" width="{w}" height="38" fill="{MONO}"/>', text(x + w / 2, y + 26, name, size=size, bold=True, fill="#ffffff")]


def ticked(x, y, label, on=True, size=20, bold=False, dot=False):   # a check box or a round button with its words
    shape = f'<circle cx="{x + 11}" cy="{y - 7}" r="11" fill="#ffffff" stroke="{INK}" stroke-width="3"/>' + (f'<circle cx="{x + 11}" cy="{y - 7}" r="5" fill="{INK}"/>' if on else "") if dot else \
        f'<rect x="{x}" y="{y - 18}" width="22" height="22" fill="#ffffff" stroke="{INK}" stroke-width="3"/>' + (f'<path d="M{x + 4} {y - 8}l6 7l9 -13" fill="none" stroke="{PP}" stroke-width="4"/>' if on else "")
    return shape + left(x + 32, y, label, size, bold=bold)


def person(x, y):   # a speaker
    return f'<circle cx="{x}" cy="{y}" r="17" fill="#f1c27d" stroke="{INK}" stroke-width="3"/><path d="M{x - 26} {y + 78}v-30q0 -26 26 -26q26 0 26 26v30z" fill="#1d4ed8" stroke="{INK}" stroke-width="3"/><path d="M{x + 22} {y + 40}L{x + 54} {y + 16}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'


def round_arrow(cx, cy, r, width=6):   # a circle with an arrowhead: it starts again
    return f'<path d="M{cx + r * 0.5:.1f} {cy - r * 0.87:.1f}A{r} {r} 0 1 1 {cx - r * 0.5:.1f} {cy - r * 0.87:.1f}" fill="none" stroke="{PP}" stroke-width="{width}"/>' + f'<path d="M{cx - r * 0.5 - 4:.1f} {cy - r * 0.87 - 15:.1f}l25 10l-20 18z" fill="{PP}"/>'


def page7(x, y, w, h, n=0, lines=0):   # a printed page: n slides one above the other, or one slide with lines of notes
    p = [rect(x, y, w, h, "#ffffff", LINE, 3)]
    for k in range(n):
        sw = w * 0.62
        sh = sw * 9 / 16
        gap = (h - n * sh) / (n + 1) if not lines else h * 0.12
        p.append(f'<rect x="{x + (w - sw) / 2:.1f}" y="{y + gap + k * (sh + gap):.1f}" width="{sw:.1f}" height="{sh:.1f}" fill="#fff7ed" stroke="{PP}" stroke-width="3"/>')
    for k in range(lines):
        p.append(f'<path d="M{x + w * 0.19:.1f} {y + h * 0.62 + k * 14:.1f}h{w * (0.62 if k < lines - 1 else 0.38):.1f}" stroke="{INK}" stroke-width="3"/>')
    return p


def media(name, words, parts):   # a screenshot for lesson 6, in the folder of the clips
    old = OUT / f"{name}.svg"
    write(name, words, parts, h=400)
    (OUT.parent / "powerpoint-media" / f"{name}.svg").write_text(old.read_text(encoding="utf-8"), encoding="utf-8")
    old.unlink()


def section_7():
    # Course page picture
    write("section-7-showing-and-printing", "A screen with slides that start again, and a printed handout with two slides on the page", [
        rect(14, 30, 280, 180, line=PP, sw=5), left(34, 78, "Open today", 28, bold=True), left(34, 118, "Come in", 22), round_arrow(222, 138, 38), '<path d="M154 212v46M96 262h116" stroke="#334155" stroke-width="8" stroke-linecap="round"/>', *page7(322, 60, 144, 204, 2), text(394, 300, "2 slides", size=22, bold=True)], h=340, w=480)

    # 1. Presenter or loop
    p = [text(320, 34, "Is somebody there to speak?", size=26, bold=True)]
    for k, (t, a, b, col) in enumerate((("Yes", "Presenter controlled", ("The speaker clicks", "for the next slide."), BLUE), ("No", "Looped carousel", ("Slides change by themselves", "and start again."), GREEN))):
        x = 14 + k * 316
        p += [box(x, 54, 296, 412, col, rx=12), text(x + 148, 94, t, size=28, bold=True), rect(x + 76, 114, 206, 132, line=PP, sw=4), text(x + 148, 306, a, size=22, bold=True), text(x + 148, 352, b[0], size=19), text(x + 148, 380, b[1], size=19), text(x + 148, 434, ("A talk, a lesson" if k == 0 else "A shop window, a museum"), size=19)]
    p += [left(114, 160, "Our sea", 24, bold=True), left(114, 196, "Listen to me", 18), person(50, 176), round_arrow(510, 182, 42)]
    write("presenter-or-loop", "Is somebody there to speak? Yes: a presenter controlled show. The speaker clicks for the next slide, as in a talk or a lesson. No: a looped carousel. The slides change by themselves and start again, as in a shop window or a museum", p)

    # 2. Duration and After
    p = [text(320, 34, "Two boxes with seconds", size=26, bold=True), *window(14, 54, 612, 156, "Transitions > Timing"), left(36, 136, "Duration:", 21, bold=True), rect(150, 112, 96, 36, "#ffffff", LINE, 2), text(198, 137, "01.00", size=20), left(306, 124, "Advance Slide", 21, bold=True), ticked(306, 156, "On Mouse Click", False), ticked(306, 190, "After:", True), rect(410, 168, 110, 32, "#ffffff", LINE, 2), text(465, 191, "00:08.00", size=20)]
    p += [text(320, 246, "What you see in the show", size=22, bold=True), box(14, 264, 110, 90, AMBER, rx=0), box(124, 264, 392, 90, GREEN, rx=0), box(516, 264, 110, 90, AMBER, rx=0), text(69, 304, "It comes", size=19), text(69, 330, "in", size=19), text(320, 304, "The slide stays", size=22, bold=True), text(320, 334, "for 8 seconds", size=20), text(571, 304, "The next", size=19), text(571, 330, "one", size=19)]
    p += [arrow("M69 398V362"), arrow("M320 398V362"), box(14, 402, 210, 64, AMBER, rx=10), text(119, 430, "Duration", size=21, bold=True), text(119, 455, "how fast it comes in", size=19), box(236, 402, 390, 64, GREEN, rx=10), text(431, 430, "After", size=21, bold=True), text(431, 455, "how long it stays", size=19)]
    write("duration-and-after", "The Timing part of the Transitions tab has two boxes with seconds. Duration, here 1 second, is how fast the slide comes in. After, here 8 seconds, is how long the slide stays. On Mouse Click has no tick, and After has a tick", p)

    # 3. A loop needs two things
    p = [text(320, 34, "A loop needs two things", size=26, bold=True), box(14, 54, 612, 164, BLUE, rx=12), left(34, 92, "1. A time on every slide", 23, bold=True)]
    for k in range(4):
        x = 40 + k * 146
        p += [rect(x, 108, 104, 60, sw=3), text(x + 52, 146, str(k + 1), size=24, bold=True), text(x + 52, 200, "00:08", size=20)] + ([arrow(f"M{x + 108} 138H{x + 142}", width=4)] if k < 3 else [])
    p += [box(14, 232, 612, 234, GREEN, rx=12), left(34, 270, "2. The loop", 23, bold=True), *window(34, 288, 440, 164, "Set Up Show"), ticked(52, 356, "Presented by a speaker", True, 19, dot=True), ticked(52, 390, "Browsed at a kiosk", False, 19, dot=True), ticked(52, 432, "Loop continuously until 'Esc'", True, 20, bold=True), round_arrow(552, 366, 48)]
    write("a-loop-needs-two-things", "A loop needs two things. 1: a time on every slide, here 8 seconds on slides 1 to 4. 2: the loop. In the Set Up Show box, Loop continuously until Esc has a tick, so the show goes back to slide 1", p)

    # 4. Layouts
    p = [text(320, 34, "What is on each page?", size=26, bold=True)]
    for k, (t, a, col) in enumerate((("Full Page Slides", "one big slide", GREY), ("Handouts: 2 Slides", "for the audience", GREEN), ("Notes Pages", "for the speaker", BLUE))):
        x = 10 + k * 210
        p += [box(x, 54, 200, 282, col, rx=12), text(x + 100, 290, t, size=19, bold=True), text(x + 100, 318, a, size=19)]
    p += [rect(28, 118, 164, 116, "#ffffff", LINE, 3), f'<rect x="38" y="130" width="144" height="90" fill="#fff7ed" stroke="{PP}" stroke-width="3"/>', *page7(256, 74, 128, 182, 2), *page7(466, 74, 128, 182, 1, 4)]
    p += [box(10, 350, 620, 118, AMBER, rx=12), rect(40, 364, 62, 88, "#ffffff", LINE, 3), left(122, 402, "Portrait", 22, bold=True), left(122, 432, "taller than wide", 19), rect(330, 378, 90, 62, "#ffffff", LINE, 3), left(440, 402, "Landscape", 22, bold=True), left(440, 432, "wider than tall", 19)]
    write("three-print-layouts", "Three print layouts. Full Page Slides: one big slide. Handouts, 2 Slides: two slides on each page, for the audience. Notes Pages: one slide with its notes, for the speaker. A portrait page is taller than it is wide. A landscape page is wider than it is tall", p)

    # 5. Notes for one slide, no hidden slides
    p = [text(320, 34, "Choose what goes on the paper", size=26, bold=True), box(14, 54, 300, 412, BLUE, rx=12), box(326, 54, 300, 412, GREEN, rx=12), text(164, 92, "Notes of slide 4", size=23, bold=True), text(476, 92, "No hidden slides", size=23, bold=True)]
    p += [left(34, 138, "Slides:", 21, bold=True), rect(112, 112, 70, 38, "#ffffff", LINE, 2), text(147, 139, "4", size=22), left(34, 180, "Notes Pages", 21), *page7(88, 200, 152, 206, 1, 4), text(164, 444, "1 page", size=21, bold=True)]
    p += [ticked(344, 138, "Print Hidden Slides", False, 20)]
    for k in range(5):
        x, y = 350 + (k % 3) * 90, 170 + (k // 3) * 74
        p += [f'<g opacity="{0.45 if k == 3 else 1}">{rect(x, y, 74, 48, sw=3)}</g>', text(x + 37, y + 33, str(k + 1), size=22, bold=True)] + ([f'<path d="M{x + 14} {y + 44}L{x + 60} {y + 4}" stroke="{PP}" stroke-width="5"/>'] if k == 3 else [])
    p += [arrow("M476 304V330", width=4), *page7(364, 336, 70, 92, 2), *page7(446, 336, 70, 92, 2), text(476, 454, "4 slides, 2 pages", size=20, bold=True), left(530, 390, "1 2 3 5", 21, bold=True)]
    write("notes-and-hidden-slides", "Left: for the notes of slide 4, type 4 in the Slides box and choose Notes Pages. The result is one page with the slide and its notes. Right: Print Hidden Slides has no tick. Slide 4 is hidden, so slides 1, 2, 3 and 5 are on two pages", p)

    # 6. Evidence
    p = [text(320, 34, "Can the examiner read it?", size=26, bold=True)]
    for k, (good, t) in enumerate(((True, "The setting is there, big and clear"), (False, "Too small to read"))):
        x, w = (14, 386) if good else (412, 214)
        p += [box(x, 54, w, 412, GREEN if good else RED, rx=12), rect(x + 14, 70, w - 28, 330, "#ffffff", LINE, 3), tick(x + 32, 432, good), left(x + 54, 439, t, 19, bold=True) if good else left(x + 54, 439, "Too small", 19, bold=True)]
    p += [left(42, 104, "Name: Ana Reed", 19), left(42, 130, "Centre number: ZZ001", 19), left(42, 156, "Candidate number: 0042", 19), *window(42, 172, 330, 214, "Print"), left(60, 246, "Handouts: 2 Slides", 21, bold=True), left(60, 284, "Portrait Orientation", 21, bold=True), left(60, 322, "Slides: all", 20), left(60, 360, "Hidden slides: no", 20)]
    p += [rect(446, 96, 64, 46, "#ffffff", MONO, 2), f'<rect x="446" y="96" width="64" height="10" fill="{MONO}"/>', '<path d="M452 116h30M452 124h40M452 132h24" stroke="#64748b" stroke-width="2"/>', left(440, 200, "No name", 20), left(440, 230, "No number", 20)]
    write("good-and-bad-evidence", "Two pages of an Evidence Document. The good one has the name, the centre number and the candidate number, and a big screenshot of the print settings: Handouts, 2 Slides, Portrait Orientation. The bad one has no name and no number, and its screenshot is too small to read", p)

    # The screenshots of lesson 6, 640 x 400
    media("print-settings", "Print settings", [f'<rect x="0" y="0" width="640" height="400" fill="#f3f4f6"/>', *window(10, 10, 620, 380, "Print", 24), left(34, 92, "Settings", 28, bold=True), *(x for k, t in enumerate(("Print All Slides", "Handouts: 2 Slides", "Portrait Orientation")) for x in (rect(34, 110 + k * 88, 300, 66, "#ffffff", LINE, 3), left(50, 152 + k * 88, t, 25, bold=True))), *page7(396, 74, 200, 290, 2)])
    media("set-up-show", "The Set Up Show box", [f'<rect x="0" y="0" width="640" height="400" fill="#f3f4f6"/>', *window(10, 10, 620, 380, "Set Up Show", 24), left(34, 92, "Show type", 26, bold=True), ticked(50, 136, "Presented by a speaker", True, 25, dot=True), ticked(50, 178, "Browsed at a kiosk", False, 25, dot=True), left(34, 238, "Show options", 26, bold=True), ticked(50, 284, "Loop continuously until 'Esc'", True, 25), rect(490, 330, 116, 42, "#e2e8f0", LINE, 3), text(548, 359, "OK", size=24, bold=True)])
    media("only-the-slide", "Only the first slide", [f'<rect x="0" y="0" width="640" height="400" fill="#e5e7eb"/>', f'<rect x="0" y="0" width="640" height="44" fill="{PP}"/>', left(20, 31, "PowerPoint", 24, bold=True).replace(f'fill="{INK}"', 'fill="#ffffff"'), rect(70, 76, 500, 282, sw=3), text(320, 200, "Welcome", size=52, bold=True), text(320, 256, "Our first slide", size=28)])


def clock_face(cx, cy, r):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{PP}" stroke-width="{r * 0.12:.1f}"/><path d="M{cx} {cy}V{cy - r * 0.62:.1f}M{cx} {cy}L{cx + r * 0.42:.1f} {cy + r * 0.24:.1f}" stroke="{INK}" stroke-width="{r * 0.1:.1f}" stroke-linecap="round"/>'


def section_8():
    # Course page picture
    p = [rect(24, 34, 180, 270, sw=4), text(114, 74, "Paper 1", size=25, bold=True)]
    for k in range(5):
        p += [tick(54, 108 + k * 38, True), f'<path d="M80 {108 + k * 38}h{96 if k % 2 else 78}" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/>']
    p += [clock_face(338, 92, 58), rect(244, 178, 212, 126, "#fffbeb", AMBER[1], 4), text(350, 218, "Well done", 25, bold=True), '<path d="M274 240H426M292 260H408" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/><path d="M408 296l-8 26l16 -9l16 9l-6 -26z" fill="#1d4ed8"/><circle cx="416" cy="282" r="17" fill="#1d4ed8"/>']
    write("section-8-practice-papers", "An exam paper with five ticks beside a clock, and a certificate with a ribbon that says Well done", p, h=340, w=480)

    # 1. Time
    p = [text(320, 34, "18 marks: about 35 minutes", size=26, bold=True)]
    x = 24
    for n, w, col, t in (("5", 84, AMBER, "read"), ("25 minutes", 424, BLUE, "do the steps in order"), ("5", 84, GREEN, "check")):
        p += [box(x, 60, w, 84, col, rx=0), text(x + w / 2, 111, n, size=24, bold=True), text(x + w / 2, 174, t, size=20)]
        x += w
    for k, (a, b, c, col) in enumerate((("[1]", "about", "2 minutes", BLUE), ("[2]", "about", "4 minutes", BLUE), ("[3]", "about", "6 minutes", BLUE))):
        p += [box(24 + k * 202, 200, 188, 116, col, rx=12), text(118 + k * 202, 242, a, size=30, bold=True), text(118 + k * 202, 274, b, size=19), text(118 + k * 202, 302, c, size=22, bold=True)]
    p += [box(24, 336, 592, 128, AMBER, rx=12), clock_face(86, 400, 40), left(150, 378, "Stuck for three minutes?", 23, bold=True), left(150, 412, "Mark the step on the paper and go on.", 20), left(150, 442, "Come back when the rest is done.", 20)]
    write("two-minutes-for-each-mark", "A time bar for 18 marks and about 35 minutes: 5 minutes to read, 25 minutes to do the steps in order and 5 minutes to check. A step with 1 mark takes about 2 minutes, with 2 marks about 4 and with 3 marks about 6. Stuck for three minutes? Mark the step and go on", p)

    # 2. Command words
    p = [text(320, 34, "What does the word ask for?", size=26, bold=True)]
    for k, (a, b, c) in enumerate((("import", "Bring a file in.", "Do not type it."), ("create", "Make something new.", "A chart, a link, a button"), ("hide", "Keep it in the file.", "Do not delete it."), ("extract", "Pull a sector out.", "Only this one"), ("print", "Choose the settings.", "Take a screenshot."))):
        y = 54 + k * 84
        p += [box(24, y, 592, 74, (BLUE, GREEN)[k % 2], rx=10), left(48, y + 46, a, 26, bold=True), left(220, y + 32, b, 21, bold=True), left(220, y + 60, c, 20)]
    write("command-words", "Five command words. Import: bring a file in, do not type it. Create: make something new, such as a chart, a link or a button. Hide: keep it in the file, do not delete it. Extract: pull one sector out. Print: choose the settings and take a screenshot", p)


section_1()
section_2()
section_2b()
section_3()
section_4()
section_4b()
section_5()
section_6()
section_7()
section_8()
if __name__ == "__main__":
    print("wrote", len(ALT), "diagrams to", OUT)
