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


DARKBLUE, PALE = "#002060", "#fff6cc"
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


section_1()
section_2()
section_2b()
if __name__ == "__main__":
    print("wrote", len(ALT), "diagrams to", OUT)
