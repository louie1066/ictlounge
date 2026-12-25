"""Draws the SVG diagrams for PowerPoint Basic into images/powerpoint-course/.

Run:  python3 scripts/make_powerpoint_diagrams.py
Same look as the other course diagrams (scripts/make_html_diagrams.py): white background, Arial text, thick lines, 640 x 480,
text 17px or larger. Pictures of PowerPoint are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, GREEN, AMBER, RED, svg, text, box, arrow  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "powerpoint-course"
OUT.mkdir(parents=True, exist_ok=True)
PP = "#b7472a"          # PowerPoint red
PAPER = ("#ffffff", "#475569")
ALT = {}                # file name without .svg -> alt text (also the <title>), used by the section and notes scripts


def write(name, alt, parts, h=480, w=640):
    ALT[name] = alt
    (OUT / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")


def slide(x, y, w, col=LINE, sw=3):   # an empty 16:9 slide
    return f'<rect x="{x}" y="{y}" width="{w}" height="{round(w * 9 / 16)}" rx="3" fill="#ffffff" stroke="{col}" stroke-width="{sw}"/>'


def bars(x, y, widths, gap=16, h=6, col="#94a3b8"):   # lines of text, too small to read
    return [f'<rect x="{x}" y="{y + k * gap}" width="{w}" height="{h}" rx="3" fill="{col}"/>' for k, w in enumerate(widths)]


def dashed(x, y, w, h, col="#64748b"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="6 5"/>'


def key(x, y, s, w=60, h=46, size=20, col=("#f1f5f9", "#475569")):
    return [f'<rect x="{x}" y="{y + 4}" width="{w}" height="{h}" rx="8" fill="{col[1]}"/>', box(x, y, w, h, col, rx=8, sw=2), text(x + w / 2, y + h / 2 + 7, s, size=size, bold=True)]


def person(x, y, s=1.0, col="#475569"):   # head and shoulders. (x, y) is the middle of the head
    return [f'<circle cx="{x}" cy="{y}" r="{20 * s}" fill="{col}"/>', f'<path d="M{x - 36 * s} {y + 70 * s}c0-{44 * s} {14 * s}-{46 * s} {36 * s}-{46 * s}s{36 * s} {2 * s} {36 * s} {46 * s}z" fill="{col}"/>']


def section_1():
    # Course page picture
    write("section-1-meet-powerpoint", "A PowerPoint window with a title slide called My Hobby and three thumbnails beside it", [
        f'<rect x="24" y="24" width="432" height="292" rx="10" fill="#e2e8f0" stroke="{LINE}" stroke-width="3"/>',
        f'<path d="M24 60V34a10 10 0 0 1 10-10h412a10 10 0 0 1 10 10v26z" fill="{PP}"/>', text(44, 50, "my-hobby.pptx - PowerPoint", size=19, anchor="start", fill="#ffffff", bold=True),
        slide(40, 82, 86, PP, 4), slide(40, 146, 86), slide(40, 210, 86), *bars(62, 100, [42, 26], 14), *bars(48, 158, [44, 60, 50], 12), *bars(48, 222, [36, 56, 62], 12),
        slide(150, 86, 284), text(292, 168, "My Hobby", size=36, bold=True), text(292, 206, "By Sam", size=22), text(44, 300, "Slide 1 of 3", size=18, anchor="start")], h=340, w=480)

    # 1. What a presentation is
    write("what-a-presentation-is", "A speaker stands beside a big screen that shows one slide. The audience sits in front, looking at the speaker and the slide. Labels name the speaker, the slide and the audience", [
        text(320, 38, "A presentation", size=26, bold=True), slide(196, 62, 400, LINE, 4), text(396, 132, "Our School Garden", size=30, bold=True),
        text(250, 186, "\u2022 We grow beans", size=24, anchor="start"), text(250, 222, "\u2022 We need helpers", size=24, anchor="start"),
        *person(96, 150, 1.25, PP), f'<path d="M126 190L186 158" stroke="{PP}" stroke-width="12" stroke-linecap="round"/>',
        *[p for k in range(6) for p in person(110 + k * 84, 366, 0.8)],
        box(30, 254, 134, 38, RED, rx=8, sw=2), text(97, 280, "Speaker", size=20, bold=True), box(484, 236, 96, 38, BLUE, rx=8, sw=2), text(532, 262, "Slide", size=20, bold=True),
        box(245, 434, 150, 38, GREEN, rx=8, sw=2), text(320, 460, "Audience", size=20, bold=True)])

    # 2. The PowerPoint window
    W = 440
    p = [text(320, 32, "The PowerPoint window", size=26, bold=True), f'<rect x="12" y="48" width="{W}" height="420" rx="8" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>',
         f'<path d="M12 80V56a8 8 0 0 1 8-8h{W - 16}a8 8 0 0 1 8 8v24z" fill="{PP}"/>', text(12 + W / 2, 70, "Presentation1 - PowerPoint", size=17, fill="#ffffff", bold=True),
         f'<rect x="13" y="80" width="{W - 2}" height="78" fill="#f8fafc"/>']
    tx = 18
    for name in ("File", "Home", "Insert", "Design", "Slide Show"):
        w = len(name) * 9 + 18
        p.append(text(tx + w / 2, 102, name, size=17, bold=name == "Home"))
        if name == "Home":
            p.append(f'<path d="M{tx + 6} 108H{tx + w - 6}" stroke="{PP}" stroke-width="3"/>')
        tx += w + 4
    p += [f'<rect x="{26 + k * 52}" y="116" width="40" height="34" rx="4" fill="#cbd5e1"/>' for k in range(8)]
    p += [slide(34, 176, 84, PP, 4), slide(34, 244, 84), slide(34, 312, 84), *bars(54, 194, [44, 28], 13), *bars(42, 256, [40, 58, 50], 12), *bars(42, 324, [48, 56, 38], 12),
          *[text(24, y, n, size=17) for y, n in ((192, "1"), (260, "2"), (328, "3"))], f'<path d="M132 158V467" stroke="#94a3b8" stroke-width="2"/>',
          slide(150, 180, 284), text(292, 256, "Our School Garden", size=26, bold=True), text(292, 290, "By Class 8", size=19),
          f'<rect x="133" y="372" width="{W - 122}" height="95" fill="#ffffff"/>', text(150, 404, "Say hello. Tell them who", size=18, anchor="start"), text(150, 430, "helped to dig the garden.", size=18, anchor="start")]
    for y, s, col, d in [(116, "Ribbon", AMBER, "M478 116H452"), (212, "Slide", BLUE, "M478 212H440"), (354, "Thumbnails", RED, "M478 354H126"), (414, "Notes pane", GREEN, "M478 414H396")]:
        p += [arrow(d, width=3), box(480, y - 20, 150, 40, col, rx=8, sw=2), text(555, y + 7, s, size=20, bold=True)]
    write("powerpoint-window", "A drawing of the PowerPoint window with labels: the ribbon across the top, the thumbnails of three slides on the left, the big slide in the middle, and the notes pane under it with words for the speaker", p)

    # 3. Placeholders
    write("placeholders", "The same slide twice. Before typing, the title box says Click to add title and the text box says Click to add text. After typing, the boxes say Pancakes, Mix the flour and milk, and Cook both sides", [
        text(320, 38, "Placeholders", size=26, bold=True), text(162, 76, "Before you type", size=21, bold=True), text(478, 76, "After you type", size=21, bold=True),
        *[f'<rect x="{x}" y="92" width="292" height="232" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>' for x in (16, 332)],
        dashed(30, 108, 264, 56), text(42, 145, "Click to add title", size=26, anchor="start", fill="#64748b"), dashed(30, 178, 264, 130), text(42, 210, "\u2022 Click to add text", size=21, anchor="start", fill="#64748b"),
        dashed(346, 108, 264, 56), text(358, 145, "Pancakes", size=30, anchor="start", bold=True), dashed(346, 178, 264, 130), text(358, 212, "\u2022 Mix the flour and milk", size=21, anchor="start"), text(358, 248, "\u2022 Cook both sides", size=21, anchor="start"),
        box(50, 348, 540, 104, GREEN, rx=10), text(320, 386, "The grey words go away when you type.", size=22, bold=True), text(320, 420, "PowerPoint picks the size and place for you.", size=21)])

    # 4. Undo and Redo
    p = [text(320, 38, "Undo steps back, Redo steps forward", size=25, bold=True)]
    for x, rows, n in [(10, ["Pets"], "Step 1"), (222, ["Pets", "Cats"], "Step 2"), (434, ["Pets", "Cats", "Dogs"], "Step 3")]:
        p += [text(x + 98, 150, n, size=20, bold=True), f'<rect x="{x}" y="162" width="196" height="136" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', text(x + 16, 200, rows[0], size=28, anchor="start", bold=True)]
        p += [text(x + 16, 236 + k * 34, "\u2022 " + r, size=22, anchor="start") for k, r in enumerate(rows[1:])]
    p += [arrow("M532 122C480 80 370 80 330 118", color=AMBER[1]), arrow("M310 122C260 80 150 80 108 118", color=AMBER[1]), text(320, 82, "Undo", size=20, bold=True, fill=AMBER[1]),
          arrow("M108 312C150 354 260 354 310 316", color=BLUE[1]), arrow("M330 312C370 354 480 354 532 316", color=BLUE[1]), text(320, 366, "Redo", size=20, bold=True, fill=BLUE[1])]
    p += key(50, 400, "Ctrl + Z", w=120, h=50, col=AMBER) + [text(186, 432, "Undo", size=22, anchor="start", bold=True)] + key(360, 400, "Ctrl + Y", w=120, h=50, col=BLUE) + [text(496, 432, "Redo", size=22, anchor="start", bold=True)]
    write("undo-and-redo-slides", "Three steps of a slide about pets: the title Pets, then the point Cats added, then the point Dogs added. Undo, Ctrl and Z, goes back one step at a time. Redo, Ctrl and Y, goes forward again", p)

    # 5. Where a new slide goes
    p = [text(320, 38, "Where does a new slide go?", size=26, bold=True), text(120, 82, "Before", size=21, bold=True), text(520, 82, "After", size=21, bold=True)]
    for y, n, s, on in ((98, 1, "Pets", 1), (208, 2, "Dogs", 0)):
        p += [slide(50, y, 160, PP if on else LINE, 5 if on else 3), text(28, y + 52, str(n), size=22, bold=True), text(130, y + 56, s, size=28, bold=True)]
    for y, n, s, on in ((98, 1, "Pets", 0), (208, 2, "New slide", 1), (318, 3, "Dogs", 0)):
        p += [slide(450, y, 160, PP if on else LINE, 5 if on else 3), text(428, y + 52, str(n), size=22, bold=True), text(530, y + 56, s, size=28 if not on else 26, bold=True, fill=PP if on else INK)]
    p += key(238, 176, "Ctrl", w=74, h=50) + [text(328, 209, "+", size=24, bold=True)] + key(344, 176, "M", w=54, h=50) + [arrow("M236 256H410", color=PP), text(320, 292, "Slide 1 is open", size=20), box(40, 424, 560, 46, GREEN, rx=10), text(320, 454, "The new slide goes after the slide that is open", size=21, bold=True)]
    write("where-a-new-slide-goes", "Before: slide 1 is Pets and slide 2 is Dogs, and slide 1 is open. After pressing Ctrl and M: slide 1 is Pets, slide 2 is a new slide, and Dogs has moved down to slide 3", p)

    # 6. Editing and the slide show
    p = [text(320, 38, "Working on slides, or showing them", size=25, bold=True), text(156, 80, "You work here", size=21, bold=True), text(484, 80, "Your audience sees this", size=21, bold=True),
         f'<rect x="16" y="94" width="280" height="176" rx="6" fill="#e2e8f0" stroke="{LINE}" stroke-width="3"/>', f'<path d="M17 118V100a5 5 0 0 1 5-5h268a5 5 0 0 1 5 5v18z" fill="{PP}"/>', '<rect x="18" y="118" width="276" height="24" fill="#f8fafc"/>',
         slide(28, 152, 52, PP), slide(28, 190, 52), slide(28, 228, 52), slide(94, 154, 188), text(188, 214, "Pets", size=34, bold=True),
         f'<rect x="344" y="94" width="280" height="176" rx="6" fill="#0f172a" stroke="{LINE}" stroke-width="3"/>', '<rect x="352" y="106" width="264" height="150" fill="#ffffff"/>', text(484, 198, "Pets", size=54, bold=True), arrow("M302 182H338", color=PP),
         '<path d="M16 290H624" stroke="#cbd5e1" stroke-width="2"/>']
    for x, y, k, s in ((20, 306, "F5", "Start from the first slide"), (20, 362, "Shift + F5", "Start from the slide that is open"), (20, 418, "Esc", "End the show")):
        p += key(x, y, k, w=130, h=44) + [text(170, y + 29, s, size=21, anchor="start")]
    write("slide-show", "On the left, the PowerPoint window with the ribbon, thumbnails and a slide. On the right, the slide show, where only the slide fills the screen. F5 starts the show from the first slide, Shift and F5 starts it from the slide that is open, and Esc ends it", p)

    # 7. File name and folder
    fold = lambda x, y, s, col=AMBER: [f'<path d="M{x} {y + 8}h22l8 8h30v32H{x}z" fill="{col[0]}" stroke="{col[1]}" stroke-width="3" stroke-linejoin="round"/>', text(x + 74, y + 40, s, size=22, anchor="start", bold=True)]
    write("pptx-file-name", "A Documents folder with two folders inside it, School and Home. The file garden-talk.pptx is in the School folder. The name garden-talk says what is in the file, and the ending .pptx shows it is a PowerPoint file", [
        text(320, 38, "Where is my file?", size=26, bold=True), *fold(40, 62, "Documents"), f'<path d="M66 116V284H100M66 178H100" fill="none" stroke="{LINE}" stroke-width="3"/>', *fold(110, 146, "School"), *fold(110, 252, "Home"),
        arrow("M286 178H336", color=PP), f'<path d="M352 136h46l16 16v58h-62z" fill="#ffffff" stroke="{PP}" stroke-width="3"/>', *bars(362, 166, [40, 40, 28], 13, col=PP), text(428, 186, "garden-talk.pptx", size=22, anchor="start", bold=True),
        box(30, 330, 360, 118, GREEN, rx=10), text(210, 376, "garden-talk", size=28, bold=True), text(210, 414, "says what is in the file", size=21),
        box(410, 330, 200, 118, RED, rx=10), text(510, 376, ".pptx", size=28, bold=True), text(510, 414, "a PowerPoint file", size=21)])

    # 8. AutoSave
    write("autosave-slides", "Two ways a presentation is saved. For a file on this computer, you save your changes with Ctrl and S. For a file in OneDrive, AutoSave is on and PowerPoint saves for you every few seconds", [
        text(320, 38, "Who saves your changes?", size=26, bold=True),
        box(20, 66, 290, 380, BLUE, rx=12), text(165, 106, "File on this computer", size=22, bold=True), f'<rect x="85" y="130" width="160" height="100" rx="8" fill="#ffffff" stroke="{LINE}" stroke-width="4"/>', f'<path d="M145 232v22M110 256H220" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>', slide(112, 146, 106, PP),
        *key(66, 288, "Ctrl", w=80, h=50), text(163, 321, "+", size=24, bold=True), *key(184, 288, "S", w=64, h=50), text(165, 386, "You save it", size=24, bold=True), text(165, 418, "again and again", size=20),
        box(330, 66, 290, 380, GREEN, rx=12), text(475, 106, "File in OneDrive", size=22, bold=True), f'<path d="M412 234h122a34 34 0 0 0 4-68 48 48 0 0 0-92-12 40 40 0 0 0-34 80z" fill="#ffffff" stroke="{LINE}" stroke-width="4"/>', slide(438, 170, 78, PP),
        f'<rect x="388" y="288" width="174" height="50" rx="25" fill="{GREEN[1]}"/>', '<circle cx="536" cy="313" r="18" fill="#ffffff"/>', text(450, 321, "AutoSave", size=21, fill="#ffffff", bold=True),
        text(475, 386, "PowerPoint saves it", size=24, bold=True), text(475, 418, "every few seconds", size=20)])


def section_2():
    LAY = {"Title Slide": [(12.5, 16.4, 75, 34.8), (12.5, 54, 75, 22)], "Title and Content": [(6.9, 6, 86.2, 19), (6.9, 29, 86.2, 61)], "Two Content": [(6.9, 6, 86.2, 19), (6.9, 29, 41, 61), (52, 29, 41, 61)],
           "Section Header": [(6.9, 25, 86.2, 40), (6.9, 69, 86.2, 21)], "Title Only": [(6.9, 6, 86.2, 19)]}

    def layout(x, y, w, name, col=LINE, sw=3):   # a slide with the boxes of a layout
        h = w * 9 / 16
        return [slide(x, y, w, col, sw)] + [f'<rect x="{x + a * w / 100:.1f}" y="{y + b * h / 100:.1f}" width="{c * w / 100:.1f}" height="{d * h / 100:.1f}" fill="{"#fbd5ca" if k == 0 else "#dbeafe"}" stroke="#64748b" stroke-width="1.5"/>' for k, (a, b, c, d) in enumerate(LAY[name])]

    def named(x, y, w, s, col=LINE, sw=3, size=24, n=None):   # a slide with one word on it, and its number
        return [slide(x, y, w, col, sw), text(x + w / 2, y + w * 9 / 32 + size / 3, s, size=size, bold=True)] + ([text(x - 16, y + 24, str(n), size=20, bold=True)] if n else [])

    # Course page picture
    write("section-2-working-with-slides", "Six slides in rows, like Slide Sorter. An arrow shows slide 5 moving to a place between slides 1 and 2", [
        f'<rect x="16" y="20" width="448" height="300" rx="10" fill="#e2e8f0" stroke="{LINE}" stroke-width="3"/>', text(240, 58, "Slide Sorter", size=26, bold=True),
        *layout(52, 88, 110, "Title Slide"), *layout(196, 88, 110, "Two Content"), *layout(340, 88, 110, "Title and Content"), *layout(52, 214, 110, "Section Header"), *layout(196, 214, 110, "Title and Content", PP, 5), *layout(340, 214, 110, "Title Only"),
        *[text(x, y, n, size=19, bold=True) for x, y, n in ((38, 108, "1"), (184, 108, "2"), (328, 108, "3"), (38, 234, "4"), (184, 234, "5"), (328, 234, "6"))],
        f'<path d="M173 82V158" stroke="{PP}" stroke-width="6" stroke-linecap="round"/>', arrow("M222 210C214 186 196 180 180 168", color=PP, width=5), text(240, 304, "Drag to move a slide", size=19)], h=340, w=480)

    # 1. The five layouts
    p = [text(320, 38, "Slide layouts", size=26, bold=True)]
    for x, y, n in ((22, 62, "Title Slide"), (230, 62, "Title and Content"), (438, 62, "Two Content"), (126, 222, "Section Header"), (334, 222, "Title Only")):
        p += layout(x, y, 180, n) + [text(x + 90, y + 128, n, size=20, bold=True)]
    p += ['<rect x="70" y="386" width="30" height="22" fill="#fbd5ca" stroke="#64748b" stroke-width="1.5"/>', text(112, 404, "a box for the title", size=20, anchor="start"), '<rect x="334" y="386" width="30" height="22" fill="#dbeafe" stroke="#64748b" stroke-width="1.5"/>', text(376, 404, "a box for words or a picture", size=20, anchor="start"),
          text(320, 448, "A layout decides where the boxes go", size=22, bold=True)]
    write("slide-layouts", "Five slide layouts. Title Slide has a title in the middle with a small box under it. Title and Content has a title and one big box. Two Content has a title and two boxes side by side. Section Header has a large title low on the slide with a small box under it. Title Only has just a title", p)

    # 2. Change a layout
    pts = lambda x, y, l: [text(x, y + k * 28, "\u2022 " + s, size=19, anchor="start") for k, s in enumerate(l)]
    write("change-the-layout", "Before: a slide called Cats or dogs? has the layout Title and Content, with two points about cats in one big box. After: the layout is Two Content. The points about cats are in the left box, and the right box is empty and says Click to add text", [
        text(320, 38, "Change the layout", size=26, bold=True), text(154, 78, "Title and Content", size=21, bold=True), text(486, 78, "Two Content", size=21, bold=True),
        slide(14, 94, 280), slide(346, 94, 280, PP, 4), dashed(24, 104, 260, 40), text(34, 132, "Cats or dogs?", size=22, anchor="start", bold=True), dashed(24, 152, 260, 90), *pts(34, 180, ["Quiet cats", "Clean cats"]),
        dashed(356, 104, 260, 40), text(366, 132, "Cats or dogs?", size=22, anchor="start", bold=True), dashed(356, 152, 126, 90), dashed(490, 152, 126, 90),
        text(362, 180, "\u2022 Quiet cats", size=18, anchor="start"), text(362, 206, "\u2022 Clean cats", size=18, anchor="start"), text(498, 180, "\u2022 Click to add", size=17, anchor="start", fill="#64748b"), text(511, 202, "text", size=17, anchor="start", fill="#64748b"),
        arrow("M302 172H338", color=PP), box(60, 286, 520, 60, AMBER, rx=10), text(320, 324, "Home  >  Layout  >  Two Content", size=24, bold=True), box(60, 370, 520, 84, GREEN, rx=10), text(320, 404, "Your words stay on the slide.", size=22, bold=True), text(320, 436, "Now there is a box for dogs too.", size=20)])

    # 3. A box that stays
    write("a-box-that-stays", "A Two Content slide about tea and juice is changed to Title Only. Title Only has no boxes under the title, but both boxes with words are still on the slide", [
        text(320, 38, "A layout with fewer boxes", size=26, bold=True), text(154, 78, "Two Content", size=21, bold=True), text(486, 78, "Title Only", size=21, bold=True), slide(14, 94, 280), slide(346, 94, 280, PP, 4),
        *[q for x in (0, 332) for q in (dashed(24 + x, 104, 260, 40), text(34 + x, 132, "Tea or juice?", size=22, anchor="start", bold=True), dashed(24 + x, 152, 126, 90), text(32 + x, 184, "\u2022 Hot", size=20, anchor="start"), dashed(158 + x, 152, 126, 90), text(166 + x, 184, "\u2022 Cold", size=20, anchor="start"))],
        arrow("M302 172H338", color=PP), box(40, 286, 560, 100, GREEN, rx=10), text(320, 326, "Boxes with words stay, so nothing is lost.", size=22, bold=True), text(320, 360, "Boxes with no words go away.", size=21), text(320, 434, "Do not need the words? Delete them first.", size=21)])

    # 4. Duplicate and delete
    p = [text(320, 38, "Duplicate and delete", size=26, bold=True)]
    for x, t in ((40, "At the start"), (250, "Duplicate slide 2"), (460, "Delete slide 2")):
        p.append(text(x + 75, 82, t, size=19, bold=True))
    for x, l in ((40, ["Title", "Monday", "The end"]), (250, ["Title", "Monday", "Monday", "The end"]), (460, ["Title", "The end"])):
        for k, s in enumerate(l):
            new = x == 250 and k == 2
            p += named(x, 98 + k * 92, 140, s, PP if new or x == 40 and k == 1 else LINE, 5 if new or x == 40 and k == 1 else 3, 22, k + 1)
    p += [text(218, 344, "copy", size=18, fill=PP, bold=True), arrow("M190 236H228", color=PP), text(530, 312, "The end moves", size=20), text(530, 338, "up to slide 2", size=20)]
    write("duplicate-and-delete", "A talk has three slides: Title, Monday and The end. After Duplicate on slide 2, a copy of Monday is slide 3 and The end is slide 4. After Delete on slide 2 of the first talk, only Title and The end are left, and The end is slide 2", p)

    # 5. Move a slide
    p = [text(320, 38, "Move a slide", size=26, bold=True), text(130, 80, "Before", size=21, bold=True), text(510, 80, "After", size=21, bold=True)]
    for x, l in ((50, ["Eat", "Mix", "Bake"]), (430, ["Mix", "Bake", "Eat"])):
        for k, s in enumerate(l):
            p += named(x, 94 + k * 104, 160, s, PP if s == "Eat" else LINE, 5 if s == "Eat" else 3, 28, k + 1)
    p += [f'<path d="M50 396H210" stroke="{PP}" stroke-width="7" stroke-linecap="round"/>', arrow("M222 140C274 190 274 360 224 392", color=PP, width=5), text(320, 252, "Drag", size=22, bold=True, fill=PP), text(320, 280, "down", size=22, bold=True, fill=PP),
          box(40, 422, 560, 48, GREEN, rx=10), text(320, 453, "The line shows where the slide will go", size=21, bold=True)]
    write("move-a-slide", "Before: slide 1 is Eat, slide 2 is Mix and slide 3 is Bake. An arrow shows Eat being dragged down to a line under Bake. After: slide 1 is Mix, slide 2 is Bake and slide 3 is Eat", p)

    # 6. The two views
    p = [text(320, 38, "Two views of the same slides", size=26, bold=True), text(162, 80, "Normal view", size=22, bold=True), text(478, 80, "Slide Sorter", size=22, bold=True)]
    for x in (16, 332):
        p += [f'<rect x="{x}" y="94" width="292" height="216" rx="6" fill="#e2e8f0" stroke="{LINE}" stroke-width="3"/>', f'<path d="M{x + 1} 118V100a5 5 0 0 1 5-5h280a5 5 0 0 1 5 5v18z" fill="{PP}"/>']
    p += [slide(28, 130 + k * 42, 56, PP if k == 0 else LINE, 4 if k == 0 else 2) for k in range(4)] + [slide(100, 142, 194), text(197, 206, "My Trip", size=30, bold=True)]
    p += [slide(346 + (k % 3) * 92, 134 + (k // 3) * 84, 80, PP if k == 0 else LINE, 4 if k == 0 else 2) for k in range(6)] + [text(386, 162, "My Trip", size=17, bold=True)]
    p += [box(16, 330, 292, 124, BLUE, rx=10), text(162, 366, "One big slide", size=22, bold=True), text(162, 400, "Type and make", size=21), text(162, 428, "changes here", size=21), box(332, 330, 292, 124, GREEN, rx=10), text(478, 366, "All your slides", size=22, bold=True), text(478, 400, "Check the order and", size=21), text(478, 428, "move slides here", size=21)]
    write("normal-view-and-slide-sorter", "Two views of the same presentation. Normal view shows thumbnails on the left and one big slide, for typing and changing things. Slide Sorter shows all the slides as small pictures in rows, for checking the order and moving slides", p)

    # 7. Start, middle, end
    p = [text(320, 38, "Every talk has three parts", size=26, bold=True)]
    for x, w, t, col, d1, d2 in ((14, 180, "Start", BLUE, "Say what the", "talk is about"), (206, 228, "Middle", AMBER, "One idea on", "each slide"), (446, 180, "End", GREEN, "Remind people of", "the main points")):
        p += [box(x, 62, w, 306, col, rx=12), text(x + w / 2, 98, t, size=25, bold=True), text(x + w / 2, 320, d1, size=20), text(x + w / 2, 346, d2, size=20)]
    p += named(34, 160, 140, "Our pond", size=22) + named(216, 122, 100, "Frogs", size=20) + named(324, 122, 100, "Ducks", size=20) + named(270, 208, 100, "Fish", size=20) + named(466, 160, 140, "Help us!", size=22)
    p += [text(104, 404, "Introduction", size=22, bold=True, fill=BLUE[1]), text(536, 404, "Conclusion", size=22, bold=True, fill=GREEN[1]), text(320, 450, "Write your plan before you make the slides", size=21, bold=True)]
    write("start-middle-end", "The three parts of a talk about a pond. The start, or introduction, is one slide that says what the talk is about. The middle has one slide each for frogs, ducks and fish. The end, or conclusion, is a slide that says Help us and reminds people of the main points", p)


def section_3():
    def lines(x, y, rows, size=22, gap=32, dx=30):   # (level, words) as bullet points
        return [q for k, (lv, t) in enumerate(rows) for q in (f'<circle cx="{x + lv * dx + 5}" cy="{y + k * gap - size * 0.32:.1f}" r="{3.6 - lv * 0.6:.1f}" fill="{INK}"/>', text(x + lv * dx + 17, y + k * gap, t, size=size - lv * 2, anchor="start"))]

    def para(x, y, rows, size=17, gap=21):
        return [text(x, y + k * gap, t, size=size, anchor="start") for k, t in enumerate(rows)]

    def wave(x, y, w, col="#d11a1a"):   # a wavy red line
        return f'<path d="M{x} {y}' + "".join(f'q4 {-6 if k % 2 == 0 else 6} 8 0' for k in range(round(w / 8))) + f'" fill="none" stroke="{col}" stroke-width="2.5"/>'

    # Course page picture
    write("section-3-text-on-slides", "A slide with a crossed-out wall of small text, and an arrow to a slide with a large title and three short points", [
        text(240, 40, "Less text, bigger text", size=26, bold=True), slide(16, 86, 190), *bars(30, 108, [160, 154, 162, 150, 158, 146], 13, 5), f'<path d="M24 94L198 186M198 94L24 186" stroke="{RED[1]}" stroke-width="5" stroke-linecap="round"/>',
        arrow("M214 140H244", color=PP, width=5), slide(252, 74, 214, PP, 5), text(268, 108, "Camp", size=28, anchor="start", bold=True), *lines(268, 136, [(0, "Bring a torch"), (0, "Wear boots"), (0, "Have fun")], size=19, gap=23),
        *[q for x, t, col in ((16, "Size", BLUE), (170, "Colour", GREEN), (324, "Bullets", AMBER)) for q in (box(x, 234, 142, 52, col, rx=10), text(x + 71, 268, t, size=22, bold=True))]], h=340, w=480)

    # 1. List levels
    write("list-levels", "A slide called Pets with two main points, Dogs and Cats. Dogs has two sub-bullets, Need long walks and Like to play. Cats has one sub-bullet, Sleep a lot. Main points are level 1 and sub-bullets are level 2. Tab moves a point in and Shift and Tab moves it back", [
        text(320, 38, "Points and sub-bullets", size=26, bold=True), f'<rect x="16" y="60" width="390" height="262" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', text(36, 104, "Pets", size=34, anchor="start", bold=True),
        *lines(36, 144, [(0, "Dogs"), (1, "Need long walks"), (1, "Like to play"), (0, "Cats"), (1, "Sleep a lot")], size=26, gap=38, dx=40),
        *[q for y, x, t, col in ((136, 130, "Level 1", BLUE), (174, 300, "Level 2", GREEN), (212, 250, "Level 2", GREEN), (250, 130, "Level 1", BLUE), (288, 236, "Level 2", GREEN)) for q in (f'<path d="M{x} {y}H452" stroke="{col[1]}" stroke-width="2" stroke-dasharray="3 5"/>', box(456, y - 17, 150, 34, col, rx=8, sw=2), text(531, y + 7, t, size=20, bold=True))],
        *key(40, 352, "Tab", w=150, h=46), text(210, 382, "moves the point in", size=21, anchor="start"), *key(40, 412, "Shift + Tab", w=150, h=46), text(210, 442, "moves it back", size=21, anchor="start")])

    # 2. Font, size and bold
    write("font-size-and-bold", "The word Hello in two fonts, in three sizes and in normal and bold letters. 18 points is small, 28 points is a main point and 44 points is a title", [
        text(320, 38, "Font, size and bold", size=26, bold=True),
        box(16, 60, 608, 116, BLUE, rx=10), text(36, 96, "Font", size=22, anchor="start", bold=True), text(36, 126, "the design", size=19, anchor="start"), text(36, 150, "of the letters", size=19, anchor="start"), text(300, 134, "Hello", size=48), f'<text x="500" y="134" font-size="50" text-anchor="middle" fill="{INK}" font-family="Georgia, \'Times New Roman\', serif">Hello</text>',
        box(16, 190, 608, 140, GREEN, rx=10), text(36, 226, "Font size", size=22, anchor="start", bold=True), text(36, 256, "how big", size=19, anchor="start"), text(36, 280, "they are", size=19, anchor="start"),
        text(236, 274, "Hello", size=22), text(368, 274, "Hello", size=36), text(526, 274, "Hello", size=58), text(236, 312, "18 pt", size=19), text(368, 312, "28 pt", size=19), text(526, 312, "44 pt", size=19),
        box(16, 344, 608, 116, AMBER, rx=10), text(36, 380, "Bold", size=22, anchor="start", bold=True), text(36, 410, "thicker and", size=19, anchor="start"), text(36, 434, "darker", size=19, anchor="start"), text(300, 418, "Hello", size=48), text(500, 418, "Hello", size=48, bold=True)])

    # 3. Alignment
    p = [text(320, 38, "Where the text lines up", size=26, bold=True)]
    for x, t, k, an, tx, use1, use2 in ((14, "Left", "L", "start", 14, "Lists and", "most text"), (222, "Center", "E", "middle", 98, "Titles and", "short text"), (430, "Right", "R", "end", 182, "Now and then,", "such as a date")):
        p += [text(x + 98, 82, t, size=23, bold=True), f'<rect x="{x}" y="96" width="196" height="132" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', *[text(x + tx, 134 + n * 34, w, size=22, anchor=an) for n, w in enumerate(("Our club", "meets here", "on Friday"))]]
        p += key(x + 28, 248, "Ctrl + " + k, w=140, h=48) + [text(x + 98, 334, use1, size=20), text(x + 98, 360, use2, size=20)]
    p += [box(40, 394, 560, 60, GREEN, rx=10), text(320, 432, "Do not press the space bar to move text", size=22, bold=True)]
    write("text-alignment", "Three boxes with the words Our club meets here on Friday. Left, Ctrl and L, is for lists and most text. Center, Ctrl and E, is for titles and short text. Right, Ctrl and R, is used now and then, such as for a date", p)

    # 4. Line spacing
    p = [text(320, 38, "Line spacing", size=26, bold=True)]
    for x, t, gap in ((14, "1.0", 28), (222, "1.5", 42), (430, "2.0", 56)):
        p += [text(x + 98, 82, t, size=24, bold=True), f'<rect x="{x}" y="96" width="196" height="240" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', *lines(x + 14, 134, [(0, "Wash it"), (0, "Peel it"), (0, "Cut it"), (0, "Eat it")], size=24, gap=gap)]
    p += [text(112, 372, "close together", size=20), text(320, 372, "easy to read", size=20), text(528, 372, "far apart", size=20), box(40, 398, 560, 56, GREEN, rx=10), text(320, 434, "A little more space helps a short list", size=22, bold=True)]
    write("line-spacing-slides", "The same four points with line spacing 1.0, 1.5 and 2.0. The bigger the number, the more space there is between the lines", p)

    # 5. A wall of text
    wall = ["If you are coming to the club on", "Friday then please remember that", "you will need to bring your own", "paints and also some brushes, and", "it is a good idea to wear an old", "shirt because paint is messy."]
    write("wall-of-text", "The same slide twice. The first is a wall of text with one long sentence about bringing paints and brushes and wearing an old shirt. The second has three short points: Bring paints, Bring brushes, Wear an old shirt", [
        text(320, 38, "A wall of text, or short points?", size=26, bold=True), text(162, 80, "A wall of text", size=21, bold=True, fill=RED[1]), text(478, 80, "Short points", size=21, bold=True, fill=GREEN[1]),
        f'<rect x="12" y="94" width="300" height="196" rx="3" fill="#ffffff" stroke="{RED[1]}" stroke-width="4"/>', text(26, 132, "Art club", size=26, anchor="start", bold=True), *para(26, 162, wall),
        f'<rect x="328" y="94" width="300" height="196" rx="3" fill="#ffffff" stroke="{GREEN[1]}" stroke-width="4"/>', text(344, 132, "Art club", size=30, anchor="start", bold=True), *lines(344, 176, [(0, "Bring paints"), (0, "Bring brushes"), (0, "Wear an old shirt")], size=25, gap=40),
        box(12, 312, 300, 132, RED, rx=10), text(162, 350, "People read it", size=22, bold=True), text(162, 382, "and stop listening", size=21), text(162, 412, "to you.", size=21), box(328, 312, 300, 132, GREEN, rx=10), text(478, 350, "People look once", size=22, bold=True), text(478, 382, "and then listen", size=21), text(478, 412, "to you.", size=21)])

    # 6. From a paragraph to points
    write("from-a-paragraph-to-points", "Three steps. Step 1: find the key words in a sentence. In the sentence You need to feed the fish every morning, and you must clean the tank once a week, the key words are feed the fish, every morning, clean the tank and once a week. Step 2: make one point for each idea. Step 3: say the rest out loud", [
        text(320, 38, "From a paragraph to points", size=26, bold=True),
        box(16, 58, 608, 150, BLUE, rx=10), text(36, 92, "1. Find the key words", size=22, anchor="start", bold=True),
        *[q for x, y, w, t in ((156, 108, 128, "feed the fish"), (292, 108, 148, "every morning,"), (166, 152, 146, "clean the tank"), (320, 152, 124, "once a week.")) for q in (f'<rect x="{x}" y="{y}" width="{w}" height="32" fill="#fde68a"/>', text(x + w / 2, y + 24, t, size=20, bold=True))],
        text(36, 132, "You need to", size=20, anchor="start"), text(36, 176, "and you must", size=20, anchor="start"),
        box(16, 222, 608, 116, GREEN, rx=10), text(36, 256, "2. One point for each idea", size=22, anchor="start", bold=True), *lines(48, 292, [(0, "Feed the fish every morning"), (0, "Clean the tank once a week")], size=22, gap=32),
        box(16, 352, 608, 106, AMBER, rx=10), text(36, 388, "3. Say the rest out loud", size=22, anchor="start", bold=True), text(36, 424, "Why every morning? You explain that.", size=21, anchor="start")])

    # 7. Can they read it from the back?
    p = [text(320, 38, "Can they read it from the back?", size=26, bold=True), slide(150, 58, 340, PP, 4)]
    for y, n, t, s in ((112, "44 pt", "Title", 44), (160, "28 pt", "Main point", 28), (194, "18 pt", "The smallest", 18), (220, "10 pt", "Too small to read", 9)):
        p += [text(172, y, t, size=s, anchor="start", bold=s == 44), text(500, y, n, size=20, anchor="start", bold=True, fill=RED[1] if s < 12 else INK)]
    p += [*[q for k in range(6) for q in person(105 + k * 86, 300, 0.7)], *[q for k in range(7) for q in person(62 + k * 86, 356, 0.8)], box(20, 418, 290, 48, GREEN, rx=10), text(165, 450, "24 pt or bigger is good", size=21, bold=True), box(330, 418, 290, 48, RED, rx=10), text(475, 450, "Never under 18 pt", size=21, bold=True)]
    write("read-from-the-back", "An audience looks at a slide. The title is 44 points and the main point is 28 points, and both are easy to read. 18 points is the smallest size to use. A line of 10 points is too small to read", p)

    # 8. Contrast
    p = [text(320, 38, "Strong and weak contrast", size=26, bold=True)]
    for x, y, back, ink, t, good in ((16, 60, "#ffffff", "#002060", "Dark on light", 1), (332, 60, "#0f172a", "#ffffff", "Light on dark", 1), (16, 262, "#ffffff", "#bfbfbf", "Pale on light", 0), (332, 262, "#1e3a5f", "#4b6a8f", "Dark on dark", 0)):
        col = GREEN[1] if good else RED[1]
        p += [f'<rect x="{x}" y="{y}" width="292" height="150" rx="3" fill="{back}" stroke="{LINE}" stroke-width="3"/>', text(x + 146, y + 68, "Join us!", size=44, bold=True, fill=ink), text(x + 146, y + 110, t, size=24, fill=ink),
              f'<circle cx="{x + 86}" cy="{y + 172}" r="13" fill="{col}"/>', f'<path d="M{x + 80} {y + 172}l5 5 8-10" fill="none" stroke="#ffffff" stroke-width="3"/>' if good else f'<path d="M{x + 81} {y + 167}l10 10m0-10l-10 10" stroke="#ffffff" stroke-width="3"/>', text(x + 108, y + 179, "Easy to read" if good else "Hard to read", size=20, anchor="start", bold=True, fill=col)]
    write("strong-and-weak-contrast", "Four slides that say Join us. Dark blue words on white and white words on dark blue are easy to read. Pale grey words on white and dark blue words on dark blue are hard to read", p)

    # 9. Serif and sans serif
    serif = "font-family=\"Georgia, 'Times New Roman', serif\""
    write("sans-serif-fonts", "A large letter T in a sans serif font has plain ends. A large letter T in a serif font has small lines at its ends, marked with circles. Sans serif fonts such as Arial are a good choice for slides", [
        text(320, 38, "Sans serif or serif?", size=26, bold=True), box(16, 60, 296, 320, GREEN, rx=12), text(164, 98, "Sans serif", size=24, bold=True), text(164, 270, "T", size=190), text(164, 316, "plain ends", size=21), text(164, 354, "such as Arial", size=21),
        box(328, 60, 296, 320, BLUE, rx=12), text(476, 98, "Serif", size=24, bold=True), f'<text x="476" y="270" font-size="190" text-anchor="middle" fill="{INK}" {serif}>T</text>', text(476, 316, "small lines at the ends", size=21), text(476, 354, "such as Times New Roman", size=20),
        *[f'<circle cx="{x}" cy="{y}" r="20" fill="none" stroke="{RED[1]}" stroke-width="4"/>' for x, y in ((420, 148), (532, 148), (476, 266))],
        box(40, 402, 560, 56, GREEN, rx=10), text(320, 438, "Plain letters are easier to read on a slide", size=22, bold=True)])

    # 10. Spelling marks
    write("spelling-marks-on-a-slide", "A slide with the point Bring a freind. The word freind has a wavy red line under it. A menu beside it offers friend, Add to Dictionary and Ignore All", [
        text(320, 38, "Fix a word with a red line", size=26, bold=True), f'<rect x="16" y="60" width="350" height="230" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', text(36, 108, "Film night", size=34, anchor="start", bold=True), *lines(36, 160, [(0, "Friday at six"), (0, "Bring a freind")], size=26, gap=46), wave(142, 214, 72),
        arrow("M226 204C300 204 330 180 384 164", color=PP), f'<rect x="392" y="84" width="232" height="182" rx="6" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', '<rect x="396" y="90" width="224" height="50" fill="#fde2d8"/>', text(412, 124, "friend", size=24, anchor="start", bold=True), text(412, 176, "Add to Dictionary", size=21, anchor="start"), text(412, 224, "Ignore All", size=21, anchor="start"), '<path d="M396 142H620M396 192H620" stroke="#cbd5e1" stroke-width="2"/>',
        *[q for n, y, t in ((1, 330, "Right-click the word with the red line."), (2, 380, "Click the right spelling."), (3, 430, "Is it a name? Click Ignore All.")) for q in (f'<circle cx="46" cy="{y}" r="18" fill="{PP}"/>', text(46, y + 7, str(n), size=20, bold=True, fill="#ffffff"), text(78, y + 7, t, size=22, anchor="start"))]])

    # 11. What the checker misses
    p = [text(320, 38, "Real words in the wrong place", size=26, bold=True), text(180, 80, "On the slide", size=21, bold=True), text(500, 80, "It should be", size=21, bold=True)]
    for k, (a, bad, c, good) in enumerate((("A letter ", "form", " Ana", "from"), ("Meet ", "hear", " at two", "here"), ("It is ", "to", " cold", "too"))):
        y = 96 + k * 92
        p += [box(16, y, 356, 74, PAPER, rx=8), f'<text x="36" y="{y + 47}" font-size="27" fill="{INK}" xml:space="preserve">{a}<tspan font-weight="700" fill="{RED[1]}">{bad}</tspan>{c}</text>', arrow(f"M380 {y + 37}H418", color=LINE), box(426, y, 198, 74, GREEN, rx=8), text(525, y + 48, good, size=28, bold=True)]
    p += [box(16, 384, 608, 76, AMBER, rx=10), text(320, 416, "These words may have no red line.", size=22, bold=True), text(320, 446, "Read every slide yourself.", size=21)]
    write("what-the-checker-misses", "Three mistakes that the spelling checker can miss. A letter form Ana should say from. Meet hear at two should say here. It is to cold should say too. The wrong words are real words, so there may be no red line", p)


def section_4():
    TH = {"harbour": (("#ffffff", "#1f2937", "#0b4a7a", "#0b4a7a"), ("#dceefb", "#12263a", "#0b3b66", "#1d6fa5"), ("#0b3b66", "#ffffff", "#ffe08a", "#5bb5e8"), ("#12263a", "#ffffff", "#9bd3f7", "#5bb5e8")),   # background, text, title, edge: as in js/powerpoint-course.js
          "meadow": (("#ffffff", "#1f2a1f", "#1f6b35", "#3f9b4f"),), "sunset": (("#ffffff", "#2b1b2e", "#9a3412", "#ea7a2f"), ("#fdebd8", "#3b1f14", "#8a2c0d", "#ea7a2f")), "plain": (("#ffffff", "#1f1f1f", "#1f1f1f", None),)}

    def small(x, y, w, look, title, rows=2, size=18, back=None, ink=None):   # a small slide in a theme, with grey lines for the text
        b, t, hd, edge = look
        h, k = round(w * 9 / 16), w / 190
        out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{back or b}" stroke="{LINE}" stroke-width="2.5"/>']
        if edge:
            place = {"harbour": (0, 0, 7 * k, h), "meadow": (0, h - 7 * k, w, 7 * k), "sunset": (0, 0, w, 7 * k)}[next(n for n, v in TH.items() if look in v)]
            out.append(f'<rect x="{x + place[0]}" y="{y + place[1]:.1f}" width="{place[2]:.1f}" height="{place[3]:.1f}" fill="{edge}"/>')
        out.append(text(x + 18 * k, y + max(36 * k, size + 6), title, size=size, anchor="start", bold=True, fill=ink or hd))
        return out + [f'<rect x="{x + 18 * k:.1f}" y="{y + (54 + n * 17) * k:.1f}" width="{(130 - n * 28) * k:.1f}" height="{7 * k:.1f}" rx="3" fill="{ink or t}" opacity="0.75"/>' for n in range(rows)]

    def tick(x, y, good, r=15):
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN[1] if good else RED[1]}"/>', f'<path d="M{x - 7} {y}l5 6 9-12" fill="none" stroke="#ffffff" stroke-width="3.5"/>' if good else f'<path d="M{x - 6} {y - 6}l12 12m0-12l-12 12" stroke="#ffffff" stroke-width="3.5"/>']

    def busy(x, y, w, h, op=1.0):   # a drawn picture: hills, a sun and flowers
        return [f'<g opacity="{op}"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7cc4f0"/><circle cx="{x + w * 0.8:.0f}" cy="{y + h * 0.24:.0f}" r="{h * 0.14:.0f}" fill="#f7b500"/>'
                f'<path d="M{x} {y + h * 0.62:.0f}q{w * 0.25:.0f} -{h * 0.36:.0f} {w * 0.5:.0f} 0t{w * 0.5:.0f} -{h * 0.06:.0f}V{y + h}H{x}z" fill="#2f7d3b"/>'
                + "".join(f'<circle cx="{x + w * (0.07 + 0.124 * k):.0f}" cy="{y + h * (0.88 if k % 2 else 0.74):.0f}" r="{h * 0.045:.0f}" fill="{("#e11d48", "#f7b500", "#ffffff")[k % 3]}"/>' for k in range(8)) + "</g>"]

    A = TH["harbour"][0]
    # Course page picture
    write("section-4-themes-and-backgrounds", "A plain white slide, and an arrow to the same slide in three themes: blue, green and orange", [
        text(240, 40, "One click, a new look", size=26, bold=True), *small(20, 112, 170, TH["plain"][0], "My talk"), arrow("M200 160H244", color=PP, width=5),
        *small(262, 62, 150, TH["harbour"][2], "My talk", size=16), *small(286, 142, 150, TH["meadow"][0], "My talk", size=16), *small(310, 222, 150, TH["sunset"][1], "My talk", size=16), text(105, 246, "Design tab", size=22, bold=True), text(105, 276, "Themes", size=22)], h=340, w=480)

    # 1. One theme, every slide
    p = [text(320, 38, "One theme changes every slide", size=26, bold=True), text(120, 78, "Before", size=22, bold=True), text(520, 78, "After", size=22, bold=True)]
    for n, t in enumerate(("Our zoo", "Lions", "Birds")):
        p += small(26, 94 + n * 118, 188, TH["plain"][0], t, size=22) + small(426, 94 + n * 118, 188, TH["harbour"][2], t, size=22)
    p += [arrow("M232 262H408", color=PP, width=7), box(238, 178, 164, 62, AMBER, rx=10), text(320, 217, "1 theme", size=24, bold=True), text(320, 304, "The look changes.", size=20), text(320, 332, "The words stay.", size=20)]
    write("one-theme-every-slide", "Three plain white slides called Our zoo, Lions and Birds. One theme turns all three dark blue with yellow titles. The look changes and the words stay the same", p)

    # 2. What is in a theme
    serif = "font-family=\"Georgia, 'Times New Roman', serif\""
    write("what-is-in-a-theme", "A slide with a dark blue title and a blue edge. Labels show the three parts of a theme: two fonts, one for titles and one for the rest, a set of colours, and a background", [
        text(320, 38, "What is in a theme?", size=26, bold=True), f'<rect x="20" y="62" width="370" height="208" fill="{A[0]}" stroke="{LINE}" stroke-width="3"/>', f'<rect x="20" y="62" width="14" height="208" fill="{A[3]}"/>',
        f'<text x="54" y="122" font-size="40" fill="{A[2]}" {serif}>Our zoo</text>', *[q for k, t in enumerate(("Lions sleep a lot", "Owls hunt at night")) for q in (f'<circle cx="60" cy="{162 + k * 40}" r="4" fill="{A[1]}"/>', text(74, 170 + k * 40, t, size=25, anchor="start", fill=A[1]))],
        box(410, 62, 214, 98, BLUE, rx=10), text(517, 94, "Two fonts", size=22, bold=True), text(517, 122, "one for titles,", size=19), text(517, 146, "one for the rest", size=19),
        box(410, 172, 214, 98, GREEN, rx=10), text(517, 204, "A background", size=22, bold=True), text(517, 232, "the colour behind", size=19), text(517, 256, "everything", size=19),
        box(20, 292, 604, 168, AMBER, rx=10), text(322, 328, "A set of colours that look good together", size=22, bold=True),
        *[f'<rect x="{48 + k * 94}" y="350" width="78" height="60" rx="6" fill="{c}" stroke="{LINE}" stroke-width="2"/>' for k, c in enumerate(("#0b4a7a", "#1d6fa5", "#5bb5e8", "#dceefb", "#ffe08a", "#12263a"))], text(322, 442, "the theme colours", size=20)])

    # 3. The Design tab
    p = [text(320, 38, "The Design tab", size=26, bold=True), f'<rect x="12" y="58" width="616" height="194" rx="8" fill="#f8fafc" stroke="{LINE}" stroke-width="3"/>', f'<path d="M12 98V66a8 8 0 0 1 8-8h600a8 8 0 0 1 8 8v32z" fill="#e2e8f0"/>']
    for x, t in ((50, "File"), (122, "Home"), (202, "Insert"), (288, "Design"), (394, "Transitions"), (520, "Slide Show")):
        p.append(text(x, 85, t, size=20, bold=t == "Design"))
    p += [f'<path d="M252 95H324" stroke="{PP}" stroke-width="5"/>', *small(26, 118, 78, TH["plain"][0], "Aa", rows=0, size=20), *small(114, 118, 78, TH["harbour"][0], "Aa", rows=0, size=20), *small(202, 118, 78, TH["meadow"][0], "Aa", rows=0, size=20),
          *[q for k, look in enumerate(TH["harbour"][1:]) for q in small(312 + k * 64, 124, 56, look, "Aa", rows=0, size=17)], f'<rect x="530" y="116" width="76" height="52" rx="5" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', f'<path d="M548 146l18-20 14 14-16 16h-10zM542 160h52" fill="none" stroke="{PP}" stroke-width="3.5" stroke-linejoin="round"/>',
          '<path d="M296 106V242M514 106V242" stroke="#cbd5e1" stroke-width="2"/>', text(153, 224, "Themes", size=21, bold=True), text(405, 224, "Variants", size=21, bold=True), text(570, 204, "Format", size=17, bold=True), text(570, 226, "Background", size=17, bold=True)]
    for y, n, a, b in ((292, "1", "Themes:", "the look of every slide"), (350, "2", "Variants:", "other colours of the same theme"), (408, "3", "Format Background:", "the colour behind the text")):
        p += [f'<circle cx="46" cy="{y}" r="19" fill="{PP}"/>', text(46, y + 7, n, size=20, bold=True, fill="#ffffff"), text(80, y + 8, a, size=22, anchor="start", bold=True), text({"1": 180, "2": 184, "3": 308}[n], y + 8, b, size=21, anchor="start")]
    write("the-design-tab", "The Design tab of the ribbon has small pictures of themes on the left, variants in the middle and Format Background on the right. Themes change the look of every slide, variants are other colours of the same theme, and Format Background changes the colour behind the text", p)

    # 4. Variants
    p = [text(320, 38, "One theme, four variants", size=26, bold=True)]
    for k, (look, n) in enumerate(zip(TH["harbour"], ("white", "pale blue", "blue", "navy"))):
        x, y = 24 + (k % 2) * 306, 60 + (k // 2) * 194
        p += small(x, y, 286, look, "Our zoo", size=32) + [text(x + 143, y + 183, f"Variant {k + 1}: {n}", size=20, bold=True)]
    write("theme-variants", "The same slide in four variants of one theme. Variant 1 is white, variant 2 is pale blue, variant 3 is blue and variant 4 is navy. The blue edge and the fonts stay the same", p[:1] + p[1:] + [text(320, 466, "The fonts and the edge stay the same.", size=21)])

    # 5. Light or dark?
    p = [text(320, 38, "Light slides or dark slides?", size=26, bold=True)]
    for x, wall, look, t, a, b, ink in ((16, "#fef3c7", TH["harbour"][1], "A bright room", "Light slides are often", "easier to see.", INK), (328, "#1e293b", TH["harbour"][3], "A dark hall", "Dark slides do not shine", "in people's eyes.", "#ffffff")):
        p += [f'<rect x="{x}" y="60" width="296" height="290" rx="10" fill="{wall}" stroke="{LINE}" stroke-width="3"/>', text(x + 148, 94, t, size=23, bold=True, fill=ink), *small(x + 48, 112, 200, look, "Our zoo", size=24), *[q for k in range(4) for q in person(x + 52 + k * 64, 270, 0.7, "#64748b")],
              text(x + 148, 384, a, size=20), text(x + 148, 410, b, size=20)]
    p += [text(320, 456, "Try your slides in the real room.", size=22, bold=True)]
    write("light-or-dark-slides", "Light slides are often easier to see in a bright room. Dark slides do not shine in people's eyes in a dark hall. Try your slides in the real room", p)

    # 6. Apply to All
    B, PB = TH["plain"][0], "#dbeafe"
    p = [text(320, 38, "This slide, or all of them?", size=26, bold=True), text(162, 80, "Choose a colour", size=21, bold=True), text(478, 80, "Then Apply to All", size=21, bold=True)]
    for x, blue in ((66, (1,)), (382, (0, 1, 2))):
        for k in range(3):
            p += small(x, 96 + k * 114, 192, B, f"Slide {k + 1}", size=22, back=PB if k in blue else None)
    p += [arrow("M276 256H364", color=PP, width=7), text(162, 462, "Only one slide changes", size=20), text(478, 462, "Every slide changes", size=20)]
    write("apply-to-all", "Three slides. When you choose a background colour, only the open slide turns blue. After Apply to All, all three slides are blue", p)

    # 7. Text and background
    p = [text(320, 38, "Can you read the text?", size=26, bold=True)]
    for x, y, back, ink, t, good in ((16, 60, "#002060", "#1f1f1f", "Dark on dark", 0), (332, 60, "#002060", "#ffffff", "Light on dark", 1), (16, 254, "#fff6cc", "#ffffff", "Light on light", 0), (332, 254, "#fff6cc", "#1f1f1f", "Dark on light", 1)):
        p += [f'<rect x="{x}" y="{y}" width="292" height="142" fill="{back}" stroke="{LINE}" stroke-width="3"/>', text(x + 146, y + 66, "Swim club", size=42, bold=True, fill=ink), text(x + 146, y + 108, "Every Monday", size=25, fill=ink), *tick(x + 66, y + 164, good), text(x + 90, y + 171, t, size=20, anchor="start", bold=True)]
    p.append(text(320, 462, "A new background does not change the text colour.", size=21, bold=True))
    write("text-on-a-background", "Four slides that say Swim club. Dark text on a dark background and light text on a light background are hard to read. Light on dark and dark on light are easy to read. A new background does not change the text colour", p)

    # 8. A picture as the background
    p = [text(320, 38, "A picture behind the text", size=26, bold=True)]
    for x, t, op, good, a in ((16, "Transparency 0%", 1, 0, "The picture fights the text"), (332, "Transparency 80%", 0.2, 1, "The text is clear")):
        p += [text(x + 146, 82, t, size=22, bold=True), f'<rect x="{x}" y="98" width="292" height="164" fill="#ffffff"/>', *busy(x, 98, 292, 164, op), f'<rect x="{x}" y="98" width="292" height="164" fill="none" stroke="{LINE}" stroke-width="3"/>', text(x + 20, 146, "In the hills", size=34, anchor="start", bold=True), text(x + 20, 192, "Bring good shoes", size=24, anchor="start"), text(x + 20, 232, "Bring some water", size=24, anchor="start"),
              *tick(x + 16, 292, good, 14), text(x + 38, 299, a, size=19, anchor="start", bold=True)]
    p += [box(40, 328, 560, 126, BLUE, rx=10), text(320, 362, "Transparency", size=22, bold=True), '<path d="M130 396H510" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>', f'<path d="M130 396H434" stroke="{PP}" stroke-width="8" stroke-linecap="round"/>', f'<circle cx="434" cy="396" r="14" fill="#ffffff" stroke="{PP}" stroke-width="5"/>', text(110, 440, "0%: strong colours", size=19, anchor="start"), text(530, 440, "100%: you cannot see it", size=19, anchor="end")]
    write("background-picture-transparency", "The same slide with a picture of hills behind the text. With transparency 0% the picture is strong and the text is hard to read. With transparency 80% the picture is pale and the text is clear", p)

    # 9. One look, or a mix
    p = [text(320, 38, "One talk, one look", size=26, bold=True), text(162, 80, "A mix", size=22, bold=True, fill=RED[1]), text(478, 80, "The same look", size=22, bold=True, fill=GREEN[1])]
    for k, (look, kw) in enumerate(((TH["sunset"][1], {}), (TH["plain"][0], {"back": "#ffff00", "ink": "#c00000"}), (TH["harbour"][3], {}))):
        p += small(72, 96 + k * 112, 180, look, ("Welcome", "Our plan", "Thank you")[k], size=21, **kw) + small(388, 96 + k * 112, 180, TH["harbour"][1], ("Welcome", "Our plan", "Thank you")[k], size=21)
    p += [text(162, 456, "It looks like three talks", size=20), text(478, 456, "It looks like one talk", size=20)]
    write("one-talk-one-look", "On the left, three slides with three different looks seem to come from three talks. On the right, the same three slides have one theme and look like one talk", p)

    # 10. Theme colours and standard colours
    p = [text(320, 38, "Which colours change with the theme?", size=26, bold=True), box(16, 60, 296, 176, GREEN, rx=10), text(164, 94, "Theme Colors", size=23, bold=True), box(328, 60, 296, 176, AMBER, rx=10), text(476, 94, "Standard Colors", size=23, bold=True),
         *[f'<rect x="{36 + k * 44}" y="112" width="36" height="36" fill="{c}" stroke="{LINE}" stroke-width="2"/>' for k, c in enumerate(("#ffffff", "#1f2937", "#0b4a7a", "#1d6fa5", "#5bb5e8", "#dceefb"))], *[f'<rect x="{348 + k * 44}" y="112" width="36" height="36" fill="{c}" stroke="{LINE}" stroke-width="2"/>' for k, c in enumerate(("#c00000", "#ff0000", "#ffc000", "#00b050", "#0070c0", "#7030a0"))],
         text(164, 184, "change when you", size=20), text(164, 212, "choose a new theme", size=20), text(476, 184, "stay the same in", size=20), text(476, 212, "every theme", size=20)]
    for x, look, t in ((40, TH["harbour"][0], "Blue theme"), (384, TH["sunset"][0], "Orange theme")):
        p += [f'<rect x="{x}" y="258" width="216" height="122" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', f'<rect x="{x}" y="258" width="216" height="8" fill="{look[3]}"/>', text(x + 18, 310, "Theme colour", size=25, anchor="start", bold=True, fill=look[2]), text(x + 18, 352, "Standard red", size=25, anchor="start", bold=True, fill="#c00000"), text(x + 108, 412, t, size=21, bold=True)]
    p += [arrow("M272 318H368", color=PP, width=7), text(320, 456, "The words in standard red did not change.", size=21)]
    write("theme-and-standard-colours", "Font Color shows theme colours and standard colours. Words in a theme colour go from blue to orange when the theme changes. Words in the standard colour red stay red", p)

    # 11. Reset
    p = [text(320, 38, "Reset: back to the look of the theme", size=26, bold=True), f'<rect x="16" y="66" width="270" height="172" fill="#ffffff" stroke="{RED[1]}" stroke-width="4"/>', f'<rect x="354" y="66" width="270" height="172" fill="#ffffff" stroke="{GREEN[1]}" stroke-width="4"/>', f'<rect x="354" y="66" width="10" height="172" fill="{A[3]}"/>', f'<rect x="16" y="66" width="10" height="172" fill="{A[3]}"/>',
         '<text x="150" y="118" font-size="34" text-anchor="middle" fill="#7030a0" font-family="Impact, sans-serif">Our choir</text>', '<text x="44" y="164" font-size="19" fill="#00b050" font-family="Georgia, serif">We sing on Mondays</text>', '<text x="268" y="212" font-size="30" text-anchor="end" fill="#ff0000" font-family="Arial, sans-serif">Come along</text>',
         text(382, 118, "Our choir", size=34, anchor="start", bold=True, fill=A[2]), *[q for k, t in enumerate(("We sing on Mondays", "Come along")) for q in (f'<circle cx="388" cy="{156 + k * 38}" r="4" fill="{A[1]}"/>', text(400, 164 + k * 38, t, size=22, anchor="start", fill=A[1]))], arrow("M296 152H342", color=PP, width=7),
         text(151, 270, "Too many fonts and colours", size=20), text(489, 270, "The theme chooses", size=20), box(16, 296, 296, 160, GREEN, rx=10), text(164, 330, "Reset changes", size=22, bold=True), *[text(164, 362 + k * 28, t, size=20) for k, t in enumerate(("fonts, sizes and colours", "bold and alignment", "the place of the boxes"))],
         box(328, 296, 296, 160, BLUE, rx=10), text(476, 330, "Reset does not change", size=22, bold=True), *[text(476, 362 + k * 28, t, size=20) for k, t in enumerate(("your words", "the theme", "the background"))]]
    write("reset-a-slide", "A slide with three fonts and three colours becomes tidy after Reset. Reset changes fonts, sizes, colours, bold, alignment and the place of the boxes. It does not change your words, the theme or the background", p)


def section_5():
    import make_powerpoint_pics as new
    import make_word_pics as old

    def draw(name, x, y, w, h=None, crop=(0, 0, 0, 0), op=1.0):   # one of our pictures. h: another height stretches it. crop: percent hidden at the left, top, right and bottom
        m = new if name in new.P else old
        W, H = (n * 100 for n in m.SIZES[name])
        l, t, r, b = (crop[0] * W / 100, crop[1] * H / 100, crop[2] * W / 100, crop[3] * H / 100)
        h = h or w * (H - t - b) / (W - l - r)
        return f'<svg x="{x}" y="{y}" width="{w}" height="{h:.1f}" viewBox="{l:g} {t:g} {W - l - r:g} {H - t - b:g}" preserveAspectRatio="none" opacity="{op}">{"".join(m.P[name])}</svg>'

    def handles(x, y, w, h, r=7, only=None, col="#ffffff"):
        pts = {"nw": (0, 0), "n": (.5, 0), "ne": (1, 0), "e": (1, .5), "se": (1, 1), "s": (.5, 1), "sw": (0, 1), "w": (0, .5)}
        return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#3f4a59" stroke-width="2.5"/>'] + [f'<circle cx="{x + a * w:.0f}" cy="{y + b * h:.0f}" r="{r}" fill="{col if not only or k in only else "#ffffff"}" stroke="#3f4a59" stroke-width="2.5"/>' for k, (a, b) in pts.items()]

    def tick(x, y, good, r=17):
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN[1] if good else RED[1]}"/>', f'<path d="M{x - 8} {y}l6 7 10-14" fill="none" stroke="#ffffff" stroke-width="4"/>' if good else f'<path d="M{x - 7} {y - 7}l14 14m0-14l-14 14" stroke="#ffffff" stroke-width="4"/>']

    def step(x, y, n):
        return [f'<circle cx="{x}" cy="{y}" r="19" fill="{PP}"/>', text(x, y + 7, n, size=20, bold=True, fill="#ffffff")]

    # Course page picture
    write("section-5-pictures", "A slide called Penguins with two lines of text on the left and a picture of a penguin on the right. The picture is selected and has round handles", [
        text(240, 38, "A picture helps people remember", size=25, bold=True), slide(36, 58, 408, LINE, 4), text(62, 112, "Penguins", size=32, anchor="start", bold=True),
        *[q for k, t in enumerate(("They cannot fly", "They swim fast")) for q in (f'<circle cx="68" cy="{158 + k * 40}" r="4.5" fill="{INK}"/>', text(82, 166 + k * 40, t, size=24, anchor="start"))],
        draw("penguin", 290, 82, 134), *handles(290, 82, 134, 179), text(240, 322, "Insert, resize, move and crop", size=22)], h=340, w=480)

    # 1. Insert a picture
    p = [text(320, 38, "The picture goes into the empty box", size=26, bold=True)]
    for x, done in ((20, False), (350, True)):
        p += [slide(x, 150, 270, LINE, 3), text(x + 16, 182, "Smoky, our cat", size=20, anchor="start", bold=True), *bars(x + 18, 206, [92, 70, 84], 24, 9), dashed(x + 14, 194, 112, 94)]
        p += [draw("cat", x + 148, 194, 96)] if done else [dashed(x + 140, 194, 114, 94, PP), text(x + 197, 248, "empty", size=19)]
    p += [arrow("M298 226H342", color=PP, width=6), text(155, 334, "Before", size=22, bold=True), text(485, 334, "After", size=22, bold=True),
          *step(150, 90, "1"), text(178, 98, "Insert", size=24, anchor="start", bold=True), *step(296, 90, "2"), text(324, 98, "Pictures", size=24, anchor="start", bold=True),
          box(60, 364, 520, 92, AMBER, rx=10), text(320, 402, "No empty box on the slide?", size=22, bold=True), text(320, 434, "Then you put the picture in its place yourself.", size=20)]
    write("insert-a-picture", "Insert, then Pictures. Before: a slide with text on the left and an empty box on the right. After: a picture of a cat is in the empty box. If there is no empty box, you put the picture in its place yourself", p)

    # 2. The Picture Format tab
    p = [text(320, 38, "Click the picture, and a new tab shows", size=26, bold=True), f'<rect x="12" y="58" width="616" height="150" rx="8" fill="#f8fafc" stroke="{LINE}" stroke-width="3"/>', f'<path d="M12 98V66a8 8 0 0 1 8-8h600a8 8 0 0 1 8 8v32z" fill="#e2e8f0"/>']
    p += [text(x, 85, t, size=20, bold=t == "Picture Format", fill=PP if t == "Picture Format" else INK) for x, t in ((52, "Home"), (132, "Insert"), (216, "Design"), (314, "View"), (470, "Picture Format"))]
    p += [f'<path d="M392 95H548" stroke="{PP}" stroke-width="5"/>', *[q for x, w, t in ((26, 150, "Reset Picture"), (188, 104, "Alt Text"), (304, 86, "Crop"), (402, 212, "Height and Width")) for q in (box(x, 122, w, 62, BLUE, rx=8, sw=2), text(x + w / 2, 160, t, size=20, bold=True))],
          slide(40, 236, 330, LINE, 3), text(60, 278, "Our apple tree", size=24, anchor="start", bold=True), draw("apple", 150, 296, 108), *handles(150, 296, 108, 108), f'<path d="M232 372l0 44 11-10 9 20 9-4-9-19h15z" fill="{INK}" stroke="#ffffff" stroke-width="2"/>',
          text(504, 288, "The line and the", size=20), text(504, 314, "circles show that", size=20), text(504, 340, "the picture is", size=20), text(504, 366, "selected.", size=20, bold=True), text(504, 412, "Click beside it, and", size=20), text(504, 438, "the tab goes away.", size=20)]
    write("picture-format-tab", "The ribbon with one more tab called Picture Format, which has Reset Picture, Alt Text, Crop, Height and Width. Below it, a slide with an apple that is selected: it has a line and eight circles around it", p)

    # 3. Corner or side
    p = [text(320, 38, "Which handle do you drag?", size=26, bold=True)]
    for x, good, t, only in ((20, True, "A corner", ("nw", "ne", "se", "sw")), (330, False, "A side", ("n", "e", "s", "w"))):
        w, h = (256, 192) if good else (280, 120)
        p += [box(x, 60, 290, 394, GREEN if good else RED, rx=12), *tick(x + 34, 92, good), text(x + 160, 100, t, size=25, bold=True), draw("frog", x + 65, 122, 160), *handles(x + 65, 122, 160, 120, 8, only, PP),
              draw("frog", x + 85, 272, 120, 90) if good else draw("frog", x + 10, 272, 270, 90), text(x + 145, 398, "Smaller," if good else "Wider, but", size=21), text(x + 145, 426, "and still the same frog" if good else "the frog looks squashed", size=21)]
    write("corner-or-side-handles", "Two frogs with handles. Dragging a corner handle makes the frog smaller and it still looks right. Dragging a side handle makes the frog wide and squashed", p)

    # 4. Stretched and correct
    p = [text(320, 38, "Keep the proportions", size=26, bold=True)]
    for x, w, h, good, a, b in ((44, 150, 200, True, "6 cm wide", "8 cm high"), (252, 75, 200, False, "3 cm wide", "8 cm high"), (386, 210, 140, False, "12 cm wide", "8 cm high")):
        h = 200
        p += [draw("penguin", x, 70, w, h), f'<rect x="{x}" y="70" width="{w}" height="{h}" fill="none" stroke="{LINE}" stroke-width="2.5"/>', text(x + w / 2, 302, a, size=20), text(x + w / 2, 328, b, size=20), *tick(x + w / 2, 362, good)]
    p += [box(40, 396, 560, 66, AMBER, rx=10), text(320, 437, "Width and height must change together.", size=23, bold=True)]
    write("stretched-and-correct", "Three penguins that are all 8 cm high. The first is 6 cm wide and looks right. The second is 3 cm wide and looks too thin. The third is 12 cm wide and looks too fat. Width and height must change together", p)

    # 5. Big enough to see
    p = [text(320, 38, "Can people at the back see it?", size=26, bold=True)]
    for x, good in ((20, False), (330, True)):
        p += [slide(x, 62, 290, LINE, 4), text(x + 18, 98, "Lighthouses", size=22, anchor="start", bold=True), *bars(x + 20, 124, [104, 84, 96], 26, 10), draw("lighthouse", x + 220, 160, 27) if not good else draw("lighthouse", x + 176, 84, 98), *tick(x + 145, 264, good),
              *[q for k in range(3) for q in person(x + 52 + k * 92, 316, 0.72)]]
    p += [text(165, 420, "Too small.", size=22, bold=True), text(165, 450, "\u201cWhat is that?\u201d", size=21), text(475, 420, "Big and clear.", size=22, bold=True), text(475, 450, "\u201cA lighthouse!\u201d", size=21)]
    write("big-enough-to-see", "Two slides about lighthouses with people watching. On the first slide the picture is tiny and people ask what it is. On the second slide the lighthouse is big and clear", p)

    # 6. Smart guides
    red = '<path d="{}" fill="none" stroke="#dc2626" stroke-width="3.5" stroke-dasharray="9 7"/>'
    p = [text(320, 38, "Smart guides help you line things up", size=26, bold=True), slide(70, 60, 500, LINE, 4), text(96, 106, "At the market", size=28, anchor="start", bold=True), draw("apple", 130, 150, 140), draw("flower", 372, 150, 117), *handles(372, 150, 117, 140),
         red.format("M90 150H556"), red.format("M90 290H556"), f'<path d="M432 230l0 48 12-11 10 22 10-5-10-20h16z" fill="{INK}" stroke="#ffffff" stroke-width="2"/>',
         box(40, 366, 560, 92, AMBER, rx=10), text(320, 404, "The red dashed lines say:", size=22, bold=True), text(320, 436, "both pictures have the same top and the same bottom.", size=20)]
    write("smart-guides", "A slide with an apple and a flower. While the flower moves, two red dashed lines show that both pictures have the same top and the same bottom", p)

    # 7. Nudge
    p = [text(320, 38, "Tiny moves with the arrow keys", size=26, bold=True), draw("sun", 70, 100, 200), *handles(70, 100, 200, 200), draw("sun", 370, 100, 200, op=0.3), draw("sun", 386, 100, 200), *handles(386, 100, 200, 200), arrow("M290 200H352", color=PP, width=6),
         text(170, 336, "Click the picture.", size=21), text(478, 336, "It moves a tiny bit.", size=21), *key(290, 372, "\u2191", 60, 40, 24), *key(222, 420, "\u2190", 60, 40, 24), *key(290, 420, "\u2193", 60, 40, 24), *key(358, 420, "\u2192", 60, 40, 24, ("#fde8e1", PP))]
    write("nudge-with-the-arrow-keys", "A picture of a sun is selected. After one press of the right arrow key it is a tiny bit further to the right", p)

    # 8. Crop
    p = [text(320, 38, "Crop: hide what you do not need", size=26, bold=True), draw("dog", 30, 66, 340, op=0.35), draw("dog", 30 + 136, 66, 204, crop=(40, 0, 0, 0)), f'<rect x="166" y="66" width="204" height="194" fill="none" stroke="#111111" stroke-width="3"/>',
         *[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#111111" stroke="#ffffff" stroke-width="1.5"/>' for x, y, w, h in ((161, 142, 10, 42), (365, 142, 10, 42), (247, 61, 42, 10), (247, 255, 42, 10))], arrow("M92 162H150", color=PP, width=7),
         arrow("M388 162H424", color=PP, width=6), draw("dog", 434, 74, 186, crop=(40, 0, 0, 0)), text(200, 300, "Drag a black handle inwards.", size=21), text(527, 300, "Only the dog", size=21),
         box(30, 330, 280, 126, BLUE, rx=10), text(170, 366, "Resize", size=23, bold=True), text(170, 398, "all of the picture,", size=20), text(170, 426, "bigger or smaller", size=20), box(330, 330, 280, 126, GREEN, rx=10), text(470, 366, "Crop", size=23, bold=True), text(470, 398, "a part of the picture,", size=20), text(470, 426, "the rest is hidden", size=20)]
    write("crop-a-picture", "A picture of a rubbish bin and a dog. A black crop handle at the left is dragged inwards, so the bin is hidden and only the dog is left. Resize changes all of the picture. Crop hides a part of it", p)

    # 9. Cropped parts stay in the file
    p = [text(320, 38, "Hidden, but not gone", size=26, bold=True), text(120, 82, "On your slide", size=21, bold=True), draw("dog", 40, 98, 160, crop=(40, 0, 0, 0)), text(424, 82, "In the file", size=21, bold=True), draw("dog", 290, 98, 268), f'<rect x="290" y="98" width="107" height="153" fill="none" stroke="#d11a1a" stroke-width="4" stroke-dasharray="9 6"/>',
         text(343, 278, "still there", size=20, fill="#b91c1c", bold=True), *step(50, 330, "1"), text(82, 338, "Picture Format", size=21, anchor="start", bold=True), text(238, 338, "> Compress Pictures", size=21, anchor="start"), *step(50, 380, "2"), text(82, 388, "Tick", size=21, anchor="start"), text(130, 388, "Delete cropped areas of pictures", size=21, anchor="start", bold=True),
         *step(50, 430, "3"), text(82, 438, "Click OK and save the file. Now they are gone.", size=21, anchor="start")]
    write("cropped-parts-stay-in-the-file", "On the slide you see only the dog. In the file the rubbish bin is still there. To delete it, choose Picture Format, then Compress Pictures, tick Delete cropped areas of pictures, click OK and save", p)

    # 10. Alt text read aloud
    p = [text(320, 38, "Alt text puts the picture into words", size=26, bold=True), draw("giraffe", 40, 70, 150), arrow("M206 180H254", color=PP, width=6), box(266, 90, 350, 170, AMBER, rx=10), text(441, 126, "Alt Text", size=23, bold=True),
         *[text(441, 162 + k * 30, t, size=21) for k, t in enumerate(("A giraffe stands on", "green grass in the sun,", "beside a small tree."))], arrow("M441 272V316", color=PP, width=6),
         *person(110, 352, 1.15), f'<path d="M78 350a34 34 0 0 1 66 0" fill="none" stroke="{PP}" stroke-width="7"/><rect x="68" y="344" width="16" height="28" rx="7" fill="{PP}"/><rect x="137" y="344" width="16" height="28" rx="7" fill="{PP}"/>',
         box(222, 326, 394, 116, BLUE, rx=10), text(419, 368, "A screen reader says it aloud,", size=21, bold=True), text(419, 402, "so everyone knows what is there.", size=21), f'<path d="M210 356q-14 20 0 40M194 346q-22 30 0 60" fill="none" stroke="{BLUE[1]}" stroke-width="5" stroke-linecap="round"/>']
    write("alt-text-read-aloud", "A picture of a giraffe has the alt text: A giraffe stands on green grass in the sun, beside a small tree. A screen reader says it aloud to a person with headphones", p)

    # 11. Good and weak alt text
    p = [text(320, 38, "Good and weak alt text", size=26, bold=True), draw("penguin", 24, 96, 180), f'<rect x="24" y="96" width="180" height="240" fill="none" stroke="{LINE}" stroke-width="2.5"/>']
    for k, (good, a, b) in enumerate(((False, "\u201cIMG_0042.png\u201d", "a file name"), (False, "\u201cImage of a penguin\u201d", "people know it is an image"), (False, "\u201cPenguin\u201d", "too short"), (True, "\u201cA penguin with a red", "scarf stands on the ice\u201d"))):
        y = 70 + k * 96
        p += [box(226, y, 394, 80, GREEN if good else RED, rx=10, sw=2), *tick(256, y + 40, good), text(288, y + 34, a, size=22, anchor="start", bold=True), text(288, y + 62, b, size=22 if good else 19, anchor="start", bold=good)]
    p += [text(114, 372, "What matters", size=21, bold=True), text(114, 400, "in this picture?", size=21)]
    write("good-and-weak-alt-text", "A penguin with a red scarf. Weak alt texts are a file name, Image of a penguin, and the single word Penguin. Good alt text is: A penguin with a red scarf stands on the ice", p)

    # 12. Who owns a picture
    p = [text(320, 38, "Whose picture is it?", size=26, bold=True), *person(110, 100, 1.2, PP), f'<rect x="152" y="118" width="58" height="42" rx="7" fill="{INK}"/><rect x="166" y="108" width="24" height="12" rx="3" fill="{INK}"/><circle cx="181" cy="139" r="13" fill="#ffffff"/><circle cx="181" cy="139" r="7" fill="{INK}"/>',
         arrow("M226 138H286", color=PP, width=6), draw("kite", 304, 66, 112), text(110, 222, "The maker", size=22, bold=True), text(360, 244, "The picture", size=22, bold=True), text(530, 116, "The maker", size=20), text(530, 142, "decides who", size=20), text(530, 168, "may use it.", size=20),
         box(24, 270, 288, 186, GREEN, rx=12), *tick(56, 302, True), text(182, 310, "You may", size=22, bold=True), text(168, 350, "use your own photos", size=20), text(168, 384, "use a picture when its", size=20), text(168, 410, "licence says yes", size=20),
         box(328, 270, 288, 186, RED, rx=12), *tick(360, 302, False), text(486, 310, "You may not", size=22, bold=True), text(472, 350, "take any picture that", size=20), text(472, 376, "you find online", size=20), text(472, 410, "say that you made it", size=20)]
    write("who-owns-a-picture", "A person with a camera makes a picture of a kite. The maker decides who may use it. You may use your own photos, and a picture when its licence says yes. You may not take any picture that you find online or say that you made it", p)

    # 13. Where to find pictures
    p = [text(320, 38, "Where can you find pictures?", size=26, bold=True)]
    for k, (col, a, b, c) in enumerate(((GREEN, "Your own", "Take a photo or draw.", "It is yours."), (GREEN, "Stock Images", "Insert > Pictures > Stock Images", "You may use them on your slides."), (AMBER, "Creative Commons", "Insert > Pictures > Online Pictures", "Read the licence of each picture."), (RED, "Any other web page", "Ask the maker first.", "No answer means no."))):
        y = 60 + k * 102
        p += [box(24, y, 592, 90, col, rx=12), *step(62, y + 45, str(k + 1)), text(96, y + 52, a, size=20, anchor="start", bold=True), text(318, y + 38, b, size=18, anchor="start"), text(318, y + 68, c, size=18, anchor="start")]
    write("where-to-find-pictures", "Four places. 1: your own photos and drawings. 2: Stock Images, which you may use on your slides. 3: Creative Commons pictures in Online Pictures, where you read the licence of each picture. 4: any other web page, where you ask the maker first", p)

    # 14. Credit a picture
    p = [text(320, 38, "Give credit to the maker", size=26, bold=True), slide(120, 58, 400, LINE, 4), text(146, 102, "Flying a kite", size=26, anchor="start", bold=True), draw("kite", 368, 82, 112), *bars(148, 134, [150, 120, 138], 28, 11), text(504, 262, "Photo: Ana Ruiz, CC BY 4.0", size=18, anchor="end"),
         arrow("M320 320V276", color=PP, width=5)]
    for x, w, a, b in ((24, 188, "Photo:", "what it is"), (226, 188, "Ana Ruiz,", "who made it"), (428, 188, "CC BY 4.0", "the licence")):
        p += [box(x, 326, w, 122, AMBER, rx=10), text(x + w / 2, 376, a, size=25, bold=True), text(x + w / 2, 416, b, size=20)]
    write("credit-a-picture", "A slide with a picture of a kite and a small line under it: Photo: Ana Ruiz, CC BY 4.0. The line says what it is, who made it and which licence it has", p)


def section_6():
    sys.path.insert(0, str(OUT.parent.parent))
    from generate import PPT_PAINTS, ppt_outline   # the same drawings as on the practice slides
    import make_powerpoint_pics as new
    import make_word_pics as old

    def sh(kind, x, y, w, h, fill="teal", line="deep", sw=2.5, say="", size=20, ink="#ffffff", bold=True, dy=0, dash=False):   # a shape, w x h pixels
        col = lambda c: PPT_PAINTS.get(c, c) if c else "none"
        return [f'<path transform="translate({x} {y})" d="{ppt_outline(kind, w, h)}" fill="{col(fill)}" stroke="{col(line)}" stroke-width="{sw}" stroke-linejoin="round"{" stroke-dasharray=" + chr(34) + "7 5" + chr(34) if dash else ""}/>'] + ([text(x + w / 2, y + h / 2 + size * 0.36 + dy, say, size=size, bold=bold, fill=ink)] if say else [])

    def draw(name, x, y, w):   # one of our pictures
        m = new if name in new.P else old
        W, H = (n * 100 for n in m.SIZES[name])
        return f'<svg x="{x}" y="{y}" width="{w}" height="{w * H / W:.1f}" viewBox="0 0 {W:g} {H:g}">{"".join(m.P[name])}</svg>'

    def frame(x, y, w, h, r=6):
        return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#3f4a59" stroke-width="2.5"/>'] + [f'<circle cx="{x + a * w:.0f}" cy="{y + b * h:.0f}" r="{r}" fill="#ffffff" stroke="#3f4a59" stroke-width="2.5"/>' for a, b in ((0, 0), (.5, 0), (1, 0), (1, .5), (1, 1), (.5, 1), (0, 1), (0, .5))]

    def tick(x, y, good, r=17):
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN[1] if good else RED[1]}"/>', f'<path d="M{x - 8} {y}l6 7 10-14" fill="none" stroke="#ffffff" stroke-width="4"/>' if good else f'<path d="M{x - 7} {y - 7}l14 14m0-14l-14 14" stroke="#ffffff" stroke-width="4"/>']

    # Course page picture
    write("section-6-shapes-and-text-boxes", "A slide with a small diagram: three boxes with the words Plan, Make and Show, with an arrow between them", [
        text(240, 38, "Draw it with shapes", size=25, bold=True), slide(36, 58, 408, LINE, 4), text(60, 106, "How we work", size=28, anchor="start", bold=True),
        *sh("round", 54, 146, 98, 74, say="Plan", size=22), *sh("right", 158, 168, 36, 30, "orange", ""), *sh("round", 200, 146, 98, 74, "darkgreen", say="Make", size=22), *sh("right", 304, 168, 36, 30, "orange", ""), *sh("round", 346, 146, 84, 74, "purple", say="Show", size=22),
        text(240, 266, "One look, and people understand.", size=19), text(240, 322, "Shapes, fill, order, align and group", size=22)], h=340, w=480)

    # 1. Text box or placeholder
    p = [text(320, 38, "Two kinds of boxes for words", size=26, bold=True)]
    for x, col, name, a, b in ((20, BLUE, "Placeholder", ("The layout gives it to you.", "It has its own place.", "The theme and the layout", "can change it."), ("the title", "the main text")), (330, AMBER, "Text box", ("You add it yourself.", "You choose the place.", "It stays there with", "another layout."), ("a label", "a short note"))):
        p += [box(x, 58, 290, 400, col, rx=12), text(x + 145, 94, name, size=25, bold=True), slide(x + 35, 112, 220, LINE, 3)]
        p += [dashed(x + 49, 122, 192, 32), text(x + 57, 146, "Our dog Rex", size=20, anchor="start", bold=True)] + ([dashed(x + 49, 160, 192, 66), *bars(x + 60, 174, [150, 120, 138], 18, 7)] if name == "Placeholder" else [draw("dog", x + 60, 160, 112), text(x + 182, 200, "Rex", size=20, anchor="start", bold=True), f'<rect x="{x + 176}" y="180" width="50" height="28" fill="none" stroke="{PP}" stroke-width="2.5"/>'])
        p += [text(x + 145, 268 + k * 25, t, size=19) for k, t in enumerate(a)] + [text(x + 145, 382, "Good for:", size=20, bold=True), *[text(x + 145, 410 + k * 26, t, size=20) for k, t in enumerate(b)]]
    write("text-box-or-placeholder", "Two slides. A placeholder comes from the layout, has its own place, and the theme and layout can change it. It is good for the title and the main text. A text box is one that you add yourself, in a place that you choose. It is good for a label or a short note", p)

    # 2. Labels
    p = [text(320, 38, "Labels say what people see", size=26, bold=True), slide(70, 60, 500, LINE, 4), text(96, 106, "A boat on the lake", size=27, anchor="start", bold=True), draw("sailboat", 190, 122, 260)]
    p += [text(120, 200, "Sail", size=24, bold=True), text(504, 290, "Water", size=24, bold=True), arrow("M150 192H312", color=PP, width=4), arrow("M466 282H420", color=PP, width=4)]
    p += [box(40, 366, 560, 92, AMBER, rx=10), text(320, 404, "Keep a label short, and put it close", size=21, bold=True), text(320, 436, "to the part that it names.", size=21, bold=True)]
    write("label-a-picture", "A slide with a sailing boat. The label Sail is close to the sail and the label Water is close to the water. A label is short and close to the part that it names", p)

    # 3. The eight shapes
    p = [text(320, 38, "Insert > Shapes", size=26, bold=True)]
    for k, (kind, name, w, h, use) in enumerate((("rect", "Rectangle", 104, 62, "a box"), ("round", "Rounded", 104, 62, "a step"), ("oval", "Oval", 70, 70, "a circle"), ("tri", "Triangle", 86, 70, "a roof"), ("right", "Right Arrow", 104, 58, "what is next"), ("down", "Down Arrow", 52, 74, "what is next"), ("star", "Star", 78, 74, "look here!"), ("bubble", "Bubble", 104, 58, "what I say"))):
        x, y = 16 + (k % 4) * 154, 64 + (k // 4) * 200
        p += [box(x, y, 146, 184, ("#f8fafc", LINE), rx=10, sw=2), *sh(kind, x + 73 - w / 2, y + 56 - h / 2, w, h), text(x + 73, y + 136, name, size=20, bold=True), text(x + 73, y + 164, use, size=18)]
    write("eight-shapes", "Eight shapes and what they are good for: a rectangle and a rounded rectangle for boxes and steps, an oval for a circle, a triangle for a roof, a right arrow and a down arrow for what is next, a star for look here, and a speech bubble for what somebody says", p)

    # 4. Words inside a shape
    p = [text(320, 38, "Type in the shape, not on top of it", size=26, bold=True)]
    for y, good, a, b in ((60, True, "The words are in the shape.", "Move it, and they come too."), (262, False, "The words are in a text box", "on top. They stay behind.")):
        p += [box(16, y, 608, 190, GREEN if good else RED, rx=12), *tick(48, y + 32, good), *sh("rect", 40, y + 66, 120, 66, say="Start" if good else "", size=24, dash=True, fill="#7fa3b3"), arrow(f"M174 {y + 99}H226", color=PP, width=6), *sh("rect", 240, y + 66, 120, 66, say="Start" if good else "", size=24)]
        p += [] if good else [text(100, y + 108, "Start", size=24, bold=True)]
        p += [text(496, y + 96, a, size=18, bold=True), text(496, y + 124, b, size=18)]
    write("words-inside-a-shape", "Two examples. When the word Start is typed in the shape, it moves with the shape. When the word is in a text box on top of the shape, the shape moves away and the word stays behind", p)

    # 5. Shift
    p = [text(320, 38, "Shift keeps the shape", size=26, bold=True)]
    for x, good, w, h, a in ((20, False, 220, 96, "Drag a corner"), (330, True, 150, 150, "Hold Shift and drag")):
        p += [box(x, 60, 290, 330, GREEN if good else ("#f8fafc", LINE), rx=12), text(x + 145, 98, a, size=22, bold=True), *sh("oval", x + 145 - 45, 116, 90, 90, "#7fa3b3", "deep", 2, dash=True), *sh("oval", x + 145 - w / 2, 226 if good else 252, w, h), *frame(x + 145 - w / 2, 226 if good else 252, w, h)]
    p += [text(165, 380, "It can become an egg", size=20), *key(420, 402, "Shift", 110, 48, 24, ("#fde8e1", PP)), text(320, 434, "A circle stays a circle with", size=22, anchor="end")]
    write("shift-keeps-the-shape", "Without Shift, dragging a corner can turn a circle into an egg. With the Shift key down, the circle stays a circle", p)

    # 6. Fill, outline, weight
    p = [text(320, 38, "Two colours in one shape", size=26, bold=True), *sh("oval", 210, 76, 220, 220, "yellow", "red", 16), box(20, 100, 150, 78, AMBER, rx=10), text(95, 132, "Fill", size=24, bold=True), text(95, 160, "the inside", size=20), arrow("M172 146H262", color=INK, width=4),
         box(470, 100, 150, 78, RED, rx=10), text(545, 132, "Outline", size=24, bold=True), text(545, 160, "the edge", size=20), arrow("M468 146H430", color=INK, width=4), text(320, 338, "Weight: how thick the outline is", size=22, bold=True)]
    for k, (w, sw) in enumerate((("1 pt", 2), ("3 pt", 6), ("6 pt", 12))):
        p += [*sh("rect", 60 + k * 190, 362, 140, 56, "white", "red", sw), text(130 + k * 190, 452, w, size=21)]
    write("fill-outline-weight", "A circle with a yellow fill and a red outline. The fill is the inside and the outline is the edge. Below it, three boxes with an outline of 1 pt, 3 pt and 6 pt", p)

    # 7. Words that people can read in a shape
    p = [text(320, 38, "Can you read the words?", size=26, bold=True)]
    for k, (fill, ink, good) in enumerate((("yellow", "#ffffff", False), ("yellow", "#000000", True), ("darkblue", "#000000", False), ("darkblue", "#ffffff", True))):
        x, y = 20 + (k % 2) * 310, 62 + (k // 2) * 160
        p += [box(x, y, 290, 146, GREEN if good else RED, rx=12), *sh("round", x + 22, y + 26, 190, 92, fill, say="Open today", size=26, ink=ink), *tick(x + 250, y + 72, good, 20)]
    p += [text(320, 418, "Light fill: dark words. Dark fill: light words.", size=23, bold=True), text(320, 452, "Did you change the fill? Look at the words again.", size=20)]
    write("readable-words-in-shapes", "White words on yellow and black words on dark blue are hard to read. Black words on yellow and white words on dark blue are easy to read. Light fill, dark words. Dark fill, light words", p)

    # 8. Front and back
    p = [text(320, 38, "Which one is in front?", size=26, bold=True), *sh("oval", 90, 96, 120, 120, "orange"), *sh("tri", 60, 150, 220, 130, "darkgreen"), text(170, 316, "The hill is in front.", size=21), *sh("tri", 380, 150, 220, 130, "darkgreen"), *sh("oval", 410, 96, 120, 120, "orange"), text(490, 316, "The sun is in front.", size=21),
         box(30, 340, 280, 116, BLUE, rx=10), text(170, 374, "Send to Back", size=22, bold=True), text(170, 404, "The sun goes behind", size=20), text(170, 430, "all the other objects.", size=20), box(330, 340, 280, 116, GREEN, rx=10), text(470, 374, "Bring to Front", size=22, bold=True), text(470, 404, "The sun goes in front of", size=20), text(470, 430, "all the other objects.", size=20)]
    write("front-and-back", "A sun and a green hill. After Send to Back the sun is behind the hill. After Bring to Front the sun is in front of the hill", p)

    # 9. Selection Pane
    p = [text(320, 38, "The Selection Pane shows the order", size=26, bold=True), slide(20, 76, 350, LINE, 4), *sh("tri", 60, 150, 190, 104, "darkgreen"), *sh("oval", 200, 106, 90, 90, "orange"), text(310, 232, "Sunset", size=20, bold=True), box(392, 76, 232, 200, ("#f8fafc", LINE), rx=8, sw=2), text(508, 104, "Selection Pane", size=21, bold=True)]
    p += [q for k, t in enumerate(("Text Box 3", "Oval 2", "Triangle 1")) for q in (box(406, 118 + k * 50, 204, 42, ("#ffffff", PP if k == 1 else LINE), rx=6, sw=4 if k == 1 else 2), text(508, 146 + k * 50, t, size=20))]
    p += [text(195, 312, "Top of the list: in front", size=21), text(195, 342, "Bottom of the list: at the back", size=21), box(40, 366, 560, 92, AMBER, rx=10), text(320, 404, "Is something hidden behind a big shape?", size=22, bold=True), text(320, 436, "Click its name in the list, and it is selected.", size=20)]
    write("selection-pane", "A slide with a hill, a sun and a text box, and the Selection Pane beside it. The list has Text Box 3 at the top, then Oval 2, then Triangle 1. The top of the list is in front, and the bottom is at the back. A click on a name selects the object", p)

    # 10. Align
    p = [text(320, 38, "Align: put them in a line", size=26, bold=True), text(160, 82, "Before", size=22, bold=True), text(480, 82, "Align Middle", size=22, bold=True)]
    for x, ys in ((20, (112, 168, 130)), (340, (140, 140, 140))):
        p += [q for k, y in enumerate(ys) for q in sh("rect", x + k * 96, y, 82, 60, ("teal", "darkgreen", "purple")[k], say="ABC"[k], size=26)]
    p += [f'<path d="M332 170H628" stroke="#dc2626" stroke-width="3" stroke-dasharray="8 6"/>', arrow("M300 170H328", color=PP, width=5)]
    for k, (n, name) in enumerate((("left", "Left"), ("center", "Center"), ("right", "Right"), ("top", "Top"), ("middle", "Middle"), ("bottom", "Bottom"))):
        x = 22 + k * 101
        p += [box(x, 268, 92, 118, ("#f8fafc", LINE), rx=8, sw=2), text(x + 46, 414, name, size=19, bold=True)]
        a, b = (58, 34) if k < 3 else (22, 22)
        if k < 3:
            at = {"left": lambda w: x + 16, "center": lambda w: x + 46 - w / 2, "right": lambda w: x + 76 - w}[n]
            p += [f'<rect x="{at(a)}" y="290" width="{a}" height="24" fill="#156082"/>', f'<rect x="{at(b)}" y="332" width="{b}" height="24" fill="#ffc000"/>', f'<path d="M{ {"left": x + 16, "center": x + 46, "right": x + 76}[n] } 278V374" stroke="#dc2626" stroke-width="3"/>']
        else:
            at = {"top": lambda h: 290, "middle": lambda h: 327 - h / 2, "bottom": lambda h: 364 - h}[n]
            p += [f'<rect x="{x + 18}" y="{at(70)}" width="24" height="70" fill="#156082"/>', f'<rect x="{x + 52}" y="{at(40)}" width="24" height="40" fill="#ffc000"/>', f'<path d="M{x + 8} { {"top": 290, "middle": 327, "bottom": 364}[n] }H{x + 84}" stroke="#dc2626" stroke-width="3"/>']
    p += [text(320, 454, "Top, Middle or Bottom for objects that stand side by side", size=20)]
    write("align-objects", "Three boxes at different heights are in one straight line after Align Middle. Six small pictures show Align Left, Center, Right, Top, Middle and Bottom", p)

    # 11. Distribute
    p = [text(320, 38, "Distribute: make the gaps equal", size=26, bold=True)]
    for y, xs, a in ((72, (40, 170, 460), "Before: a small gap and a big gap"), (252, (40, 250, 460), "Distribute Horizontally: equal gaps")):
        p += [text(320, y + 18, a, size=22, bold=True), *[q for k, x in enumerate(xs) for q in sh("rect", x, y + 36, 120, 70, ("teal", "darkgreen", "purple")[k], say=("Mon", "Tue", "Wed")[k], size=24)]]
        for l, r_ in ((xs[0] + 120, xs[1]), (xs[1] + 120, xs[2])):
            p += [f'<path d="M{l + 3} {y + 120}v14M{r_ - 3} {y + 120}v14M{l + 3} {y + 127}H{r_ - 3}" stroke="{PP}" stroke-width="3.5"/>']
    p += [text(320, 414, "The first and the last object stay where they are.", size=21), text(320, 446, "You need three or more objects.", size=21, bold=True)]
    write("distribute-objects", "Three boxes with the words Mon, Tue and Wed. Before, there is a small gap and a big gap. After Distribute Horizontally, the gaps are equal. The first and the last box stay in their place. You need three or more objects", p)

    # 12. Group and ungroup
    p = [text(320, 38, "Group: many objects become one", size=26, bold=True)]
    house = lambda x, y, k=1.0: [*sh("rect", x + 20 * k, y + 70 * k, 120 * k, 90 * k, "paleyellow"), *sh("tri", x, y, 160 * k, 70 * k, "darkred"), *sh("rect", x + 64 * k, y + 104 * k, 32 * k, 56 * k, "teal")]
    p += [*house(50, 84), *frame(70, 154, 120, 90, 5), *frame(50, 84, 160, 70, 5), *frame(114, 188, 32, 56, 5), text(130, 284, "Three objects,", size=20), text(130, 310, "three frames", size=20), *key(250, 120, "Ctrl", 74, 46, 21, ("#fde8e1", PP)), text(342, 151, "+", size=26), *key(358, 120, "G", 50, 46, 21, ("#fde8e1", PP)), arrow("M250 196H408", color=PP, width=6), text(329, 228, "Group", size=22, bold=True),
          *house(446, 84), *frame(446, 84, 160, 160), text(526, 284, "One group,", size=20), text(526, 310, "one frame", size=20)]
    p += [box(20, 336, 290, 122, GREEN, rx=10), text(165, 370, "Now you can", size=21, bold=True), text(165, 402, "move it, copy it and", size=20), text(165, 430, "change its size as one", size=20), box(330, 336, 290, 122, BLUE, rx=10), text(475, 370, "Ungroup", size=21, bold=True), text(475, 402, "makes them separate", size=20), text(475, 430, "again: Ctrl + Shift + G", size=20)]
    write("group-and-ungroup", "A house made of a wall, a roof and a door has three frames. After Ctrl and G it is one group with one frame. You can move, copy and resize it as one. Ungroup, Ctrl and Shift and G, makes the objects separate again", p)


def section_7():
    ACC, T1, T2 = "#156082", "#c7d8df", "#e8eff3"

    def table(x, y, widths, rows, h=34, size=19, head=True, right=(), plain=False):   # the Medium style of the practice slides. right: columns (from 0) with their text on the right
        out = []
        for r, row in enumerate(rows):
            cx, top = x, head and r == 0
            for c, t in enumerate(row):
                w = widths[c]
                out.append(f'<rect x="{cx}" y="{y + r * h}" width="{w}" height="{h}" fill="{"#ffffff" if plain else ACC if top else (T1 if (r - head) % 2 == 0 else T2)}" stroke="{INK if plain else "#ffffff"}" stroke-width="2"/>')
                if t:
                    out.append(text(cx + (w - 9 if c in right else 9), y + r * h + h / 2 + size * 0.36, t, size=size, anchor="end" if c in right else "start", bold=top, fill="#ffffff" if top and not plain else INK))
                cx += w
        return out

    def chart(x, y, w, h, bars_, size=18, col=ACC):   # columns on a line, from 0. bars_: (name, number)
        most, step = max(n for _, n in bars_), w / len(bars_)
        out = [f'<path d="M{x} {y + h}H{x + w}" stroke="{INK}" stroke-width="3"/>']
        for k, (name, n) in enumerate(bars_):
            bh = (h - 26) * n / most
            out += [f'<rect x="{x + k * step + step * 0.18:.1f}" y="{y + h - bh:.1f}" width="{step * 0.64:.1f}" height="{bh:.1f}" fill="{col}"/>', text(round(x + (k + 0.5) * step, 1), y + h + size + 4, name, size=size), text(round(x + (k + 0.5) * step, 1), round(y + h - bh - 7, 1), str(n), size=size, bold=True)]
        return out

    def tick(x, y, good, r=17):
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN[1] if good else RED[1]}"/>', f'<path d="M{x - 8} {y}l6 7 10-14" fill="none" stroke="#ffffff" stroke-width="4"/>' if good else f'<path d="M{x - 7} {y - 7}l14 14m0-14l-14 14" stroke="#ffffff" stroke-width="4"/>']

    BOOKS = (("Mon", 12), ("Tue", 30), ("Wed", 18), ("Thu", 24))
    # Course page picture
    write("section-7-tables-and-charts", "Two slides. One has a table with clubs and days, the other has a column chart with four columns", [
        text(240, 38, "Show facts and numbers", size=25, bold=True), slide(18, 66, 214, LINE, 4), slide(248, 66, 214, LINE, 4), *table(34, 92, (92, 92), (("Club", "Day"), ("Chess", "Monday"), ("Art", "Friday")), h=26, size=17),
        *chart(268, 74, 174, 82, BOOKS, 17), text(125, 222, "Table", size=22, bold=True), text(125, 250, "exact facts", size=19), text(355, 222, "Chart", size=22, bold=True), text(355, 250, "compare numbers", size=19), text(240, 312, "Words, a table or a chart?", size=23)], h=340, w=480)

    # 1. Words, table or chart
    p = [text(320, 38, "Which one fits your facts?", size=26, bold=True)]
    for y, col, name, a, b in ((58, AMBER, "Words", "One or two facts", ""), (192, BLUE, "Table", "Exact facts about", "many things"), (326, GREEN, "Chart", "Numbers that people", "should compare")):
        p += [box(16, y, 608, 126, col, rx=12), text(40, y + 44, name, size=25, anchor="start", bold=True), text(40, y + 76, a, size=20, anchor="start"), text(40, y + 102, b, size=20, anchor="start")]
    p += [f'<rect x="290" y="78" width="314" height="86" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', text(447, 130, "We open at 9:00.", size=25, bold=True), *table(290, 206, (112, 118, 84), (("Club", "Day", "Room"), ("Chess", "Monday", "4"), ("Art", "Friday", "12")), h=32),
          f'<rect x="290" y="336" width="314" height="106" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', *chart(304, 340, 286, 74, BOOKS, 17)]
    write("words-table-or-chart", "Three ways to show facts. Words are for one or two facts, such as We open at 9:00. A table is for exact facts about many things, such as the day and the room of each club. A chart is for numbers that people should compare, such as books on four days", p)

    # 2. The same numbers twice
    p = [text(320, 38, "The same numbers, two ways", size=26, bold=True), text(145, 84, "Books borrowed", size=21, bold=True), *table(40, 102, (112, 98), (("Day", "Books"), ("Mon", "12"), ("Tue", "30"), ("Wed", "18"), ("Thu", "24")), h=40, size=21, right=(1,)), text(450, 84, "Books borrowed", size=21, bold=True), *chart(300, 96, 310, 200, BOOKS, 20)]
    p += [box(20, 344, 260, 112, BLUE, rx=10), text(150, 380, "You read each number.", size=20, bold=True), text(150, 412, "How many on Wednesday?", size=19), text(150, 440, "18", size=21, bold=True), box(300, 344, 320, 112, GREEN, rx=10), text(460, 380, "You see the answer at once.", size=20, bold=True), text(460, 412, "Which day was the busiest?", size=19), text(460, 440, "Tuesday", size=21, bold=True)]
    write("same-numbers-table-and-chart", "The books borrowed on four days, in a table and in a column chart: Monday 12, Tuesday 30, Wednesday 18, Thursday 24. In the table you read each exact number. In the chart you see at once that Tuesday was the busiest day", p)

    # 3. Rows, columns, cells
    PETS = (("Pet", "Age", "Food"), ("Rabbit", "3", "Hay"), ("Parrot", "12", "Seeds"), ("Cat", "7", "Fish"))
    p = [text(320, 38, "Rows, columns and cells", size=26, bold=True), *table(130, 110, (140, 110, 140), PETS, h=58, size=24, right=(1,))]
    p += [f'<rect x="130" y="168" width="390" height="58" fill="none" stroke="#b45309" stroke-width="6"/>', f'<rect x="270" y="110" width="110" height="232" fill="none" stroke="#166534" stroke-width="6"/>', f'<rect x="380" y="284" width="140" height="58" fill="none" stroke="{PP}" stroke-width="6"/>',
          text(62, 204, "Row", size=24, bold=True, fill="#92400e"), arrow("M90 197H122", color="#b45309", width=5), text(325, 78, "Column", size=24, bold=True, fill="#166534"), arrow("M325 84V104", color="#166534", width=5), text(585, 320, "Cell", size=24, bold=True, fill=PP), arrow("M556 313H528", color=PP, width=5)]
    p += [box(40, 374, 560, 84, AMBER, rx=10), text(320, 408, "A row goes across. A column goes down.", size=22, bold=True), text(320, 440, "A cell is one box.", size=22)]
    write("rows-columns-and-cells", "A table of pets with their age and food. A row goes across, a column goes down, and a cell is one box, such as the box with the word Fish", p)

    # 4. The table grid
    p = [text(320, 38, "Insert > Table", size=26, bold=True), box(20, 62, 262, 296, ("#f8fafc", LINE), rx=10, sw=2), text(151, 94, "3x4 Table", size=23, bold=True)]
    p += [f'<rect x="{42 + c * 45}" y="{110 + r * 33}" width="39" height="27" fill="{"#ffd9a8" if c < 3 and r < 4 else "#ffffff"}" stroke="{"#b45309" if c < 3 and r < 4 else "#64748b"}" stroke-width="2.5"/>' for r in range(7) for c in range(5)]
    p += [f'<path d="M158 230l0 34 9-8 6 15 8-3-6-15 12 0z" fill="{INK}" stroke="#ffffff" stroke-width="2"/>', arrow("M294 200H330", color=PP, width=6), slide(342, 102, 280, LINE, 4), text(360, 138, "Our clubs", size=23, anchor="start", bold=True), *table(360, 152, (82, 82, 82), (("", "", ""),) * 4, h=22)]
    p += [text(482, 298, "3 columns and 4 rows", size=21, bold=True), box(40, 378, 560, 84, AMBER, rx=10), text(320, 412, "The first number is the columns.", size=22, bold=True), text(320, 444, "The second number is the rows.", size=22, bold=True)]
    write("table-grid-on-a-slide", "Under Insert, Table there are small squares. The mouse points at the third square in the fourth line, and the menu says 3x4 Table. The slide gets a table with 3 columns and 4 rows. The first number is the columns, the second is the rows", p)

    # 5. Tab
    p = [text(320, 38, "Tab goes from cell to cell", size=26, bold=True), *table(30, 74, (130, 130), (("Name", "Snack"), ("Ivo", "Apple"), ("Sana", "Nuts")), h=56, size=22), *key(352, 126, "Tab", 90, 48, 22, ("#fde8e1", PP)), arrow("M306 214H458", color=PP, width=6)]
    p += [*table(476, 74, (72, 72), (("Name", "Snack"), ("Ivo", "Apple"), ("Sana", "Nuts"), ("", "")), h=56, size=18), f'<rect x="162" y="188" width="126" height="52" fill="none" stroke="{PP}" stroke-width="5"/>', f'<rect x="477" y="243" width="70" height="54" fill="#ffffff" stroke="{PP}" stroke-width="5"/>', f'<path d="M488 256v28" stroke="{INK}" stroke-width="3"/>']
    p += [text(160, 276, "the last cell", size=20), text(548, 330, "a new row", size=21, bold=True, fill=PP), box(24, 352, 288, 106, BLUE, rx=10), text(168, 392, "Tab", size=23, bold=True), text(168, 426, "the next cell", size=21), box(328, 352, 288, 106, GREEN, rx=10), text(472, 392, "Shift + Tab", size=23, bold=True), text(472, 426, "the cell before", size=21)]
    write("tab-makes-a-new-row", "The cursor is in the last cell of a table. The Tab key makes a new empty row below. Tab goes to the next cell, and Shift and Tab goes to the cell before", p)

    # 6. Header row
    TRIP = (("Trip", "Price", "Places"), ("Zoo", "$8", "30"), ("Farm", "$5", "24"))
    p = [text(320, 38, "A header row says what is what", size=26, bold=True), box(16, 60, 608, 180, RED, rx=12), *tick(48, 92, False), *table(84, 84, (120, 110, 110), TRIP[1:], h=48, size=23, head=False, right=(1, 2)), text(530, 118, "$8 and 30:", size=21, bold=True), text(530, 146, "what are they?", size=21), text(254, 218, "No header row", size=22, bold=True)]
    p += [box(16, 256, 608, 202, GREEN, rx=12), *tick(48, 288, True), *table(84, 274, (120, 110, 110), TRIP, h=46, size=23, right=(1, 2)), text(530, 330, "A price, and", size=21, bold=True), text(530, 358, "free places", size=21, bold=True), text(254, 444, "With a header row", size=22, bold=True)]
    write("header-row-on-a-slide", "Two tables about trips. Without a header row, nobody knows what $8 and 30 are. With the header row Trip, Price, Places, everyone knows that $8 is a price and 30 is the number of places", p)

    # 7. A small table with big words
    big = [("Day", "Time", "Class", "Room", "Notes")] + [(d, t, c, r, "") for d, t, c, r in (("Mon", "16:00", "Yoga", "2"), ("Mon", "18:00", "Judo", "1"), ("Tue", "16:00", "Dance", "2"), ("Wed", "17:00", "Boxing", "1"), ("Thu", "16:00", "Yoga", "2"), ("Fri", "18:00", "Judo", "1"))]
    p = [text(320, 38, "Small table, big words", size=26, bold=True), slide(16, 62, 296, "#b91c1c", 4), slide(328, 62, 296, "#166534", 4)]
    p += [f'<rect x="{30 + c * 53.6:.1f}" y="{100 + r * 17}" width="52" height="15.5" fill="{ACC if r == 0 else (T1 if r % 2 else T2)}"/>' for r in range(7) for c in range(5)] + [f'<rect x="{34 + c * 53.6:.1f}" y="{105 + r * 17}" width="{(26, 32, 34, 12, 0)[c]}" height="5" rx="2" fill="{"#ffffff" if r == 0 else "#475569"}"/>' for r in range(7) for c in range(4)]
    p += [text(30, 90, "Classes", size=19, anchor="start", bold=True), text(342, 90, "Classes", size=19, anchor="start", bold=True), *table(342, 100, (88, 100, 80), (("Class", "Day", "Time"), ("Yoga", "Monday", "16:00"), ("Dance", "Tuesday", "16:00"), ("Boxing", "Friday", "17:00")), h=29, size=18)]
    p += [*tick(40, 256, False), text(180, 263, "5 columns, 7 rows", size=21, bold=True), *tick(352, 256, True), text(494, 263, "3 columns, 4 rows", size=21, bold=True)]
    p += [box(24, 294, 592, 164, AMBER, rx=12), text(320, 330, "Too much for one slide?", size=23, bold=True), text(320, 366, "Take away what people do not need.", size=21), text(320, 398, "Use two slides.", size=21), text(320, 430, "Print the long table and hand it out.", size=21)]
    write("small-table-big-words", "Two slides with a table of classes. The table with 5 columns and 7 rows has tiny words. The table with 3 columns and 4 rows has words that everyone can read. When there is too much, take away what people do not need, use two slides, or print the long table", p)

    # 8. Words left, numbers right
    P = (("Drink", "Price"), ("Lemonade", "$2"), ("Hot chocolate", "$3"), ("Party jug", "$14"))
    p = [text(320, 38, "Words left, numbers right", size=26, bold=True), *table(20, 72, (170, 110), P, h=52, size=22), *table(350, 72, (170, 110), P, h=52, size=22, right=(1,)), *tick(160, 316, False), *tick(490, 316, True), text(160, 362, "$2 or $14:", size=21, bold=True), text(160, 390, "hard to compare", size=21), text(490, 362, "The ones are under", size=21, bold=True), text(490, 390, "the ones", size=21, bold=True), f'<path d="M625 128V276" stroke="#dc2626" stroke-width="3" stroke-dasharray="7 5"/>']
    p += [text(320, 444, "The heading goes on the same side as its numbers.", size=21)]
    write("words-left-numbers-right", "Two price lists. When the prices are on the left, $2 and $14 are hard to compare. When they are on the right, the ones are under the ones. The heading goes on the same side as its numbers", p)

    # PR 7b: charts
    ORANGE, OK_, C3 = "#c2570c", "#166534", "#2e7d32"

    def grid(x, y, widths, rows, h=30, size=18, own=None, gone=()):   # the grid of a chart, with its letters and numbers. own: (rows, columns) with the blue line around them. gone: cells (row, column from 0) that go away
        out, right = [], [x + 28 + sum(widths[:k]) for k in range(len(widths) + 1)]
        for c, w in enumerate(widths):
            out += [f'<rect x="{right[c]}" y="{y}" width="{w}" height="24" fill="#e2e8f0" stroke="#94a3b8"/>', text(right[c] + w / 2, y + 18, "ABCD"[c], size=17)]
        for r, row in enumerate(rows):
            top = y + 24 + r * h
            out += [f'<rect x="{x}" y="{top}" width="28" height="{h}" fill="#e2e8f0" stroke="#94a3b8"/>', text(x + 14, top + h / 2 + 6, str(r + 1), size=17)]
            for c, t in enumerate(row):
                off = (r, c) in gone
                out.append(f'<rect x="{right[c]}" y="{top}" width="{widths[c]}" height="{h}" fill="{"#fee2e2" if off else "#ffffff"}" stroke="#94a3b8"/>')
                if t:
                    out.append(text(right[c] + (widths[c] - 7 if r and c else 7), top + h / 2 + 6, t, size=size, anchor="end" if r and c else "start", bold=not r or not c, fill="#991b1b" if off else INK))
        if own:
            out.append(f'<rect x="{right[0]}" y="{y + 24}" width="{right[own[1]] - right[0]}" height="{own[0] * h}" fill="none" stroke="#1d4ed8" stroke-width="4"/>')
        return out

    def pie(cx, cy, r, parts, cols, labels=()):   # slices from the top, clockwise. labels: words beside the slices
        import math
        out, at, whole = [], 0, sum(parts)
        for k, v in enumerate(parts):
            to = at + v / whole * 2 * math.pi
            p = lambda a, q: (round(cx + q * math.sin(a), 1), round(cy - q * math.cos(a), 1))
            (ax, ay), (zx, zy), (lx, ly) = p(at, r), p(to, r), p((at + to) / 2, r + 12)
            out.append(f'<path d="M{cx} {cy}L{ax} {ay}A{r} {r} 0 {int(to - at > math.pi)} 1 {zx} {zy}Z" fill="{cols[k]}" stroke="#ffffff" stroke-width="3"/>')
            if labels:
                side = math.sin((at + to) / 2)
                out.append(text(lx, round(ly + 6 - 6 * math.cos((at + to) / 2), 1), labels[k], size=20, bold=True, anchor="start" if side > 0.2 else "end" if side < -0.2 else "middle"))
            at = to
        return out

    def key4(x, y, names, cols, size=19):   # a legend, one line under the other
        return [q for k, t in enumerate(names) for q in (f'<rect x="{x}" y="{y + k * 28 - 14}" width="16" height="16" fill="{cols[k]}"/>', text(x + 24, y + k * 28, t, size=size, anchor="start"))]

    TREES = (("Class 5", 14), ("Class 6", 9), ("Class 7", 17))
    # 9. The parts of a column chart
    p = [text(320, 38, "The parts of a column chart", size=26, bold=True), box(120, 62, 390, 300, ("#ffffff", LINE), rx=6, sw=2), text(315, 96, "Trees planted", size=23, bold=True)]
    p += [q for k in range(5) for q in (f'<path d="M166 {316 - k * 50}H496" stroke="{INK if not k else "#cbd5e1"}" stroke-width="{3 if not k else 1.5}"/>', text(156, 322 - k * 50, str(k * 5), size=18, anchor="end"))]
    p += [q for k, (t, n) in enumerate(TREES) for q in (f'<rect x="{188 + k * 108}" y="{316 - n * 10}" width="70" height="{n * 10}" fill="{ACC}"/>', text(223 + k * 108, 344, t, size=19))]
    p += [text(612, 82, "Title", size=21, bold=True, fill=PP, anchor="end"), arrow("M558 88H414", color=PP, width=4), text(624, 214, "Column", size=21, bold=True, fill=PP, anchor="end"), arrow("M544 208H478", color=PP, width=4), text(52, 170, "Scale", size=21, bold=True, fill=PP), arrow("M52 180V240H126", color=PP, width=4), text(52, 306, "Starts", size=19), text(52, 330, "at 0", size=19), text(628, 330, "Category", size=21, bold=True, fill=PP, anchor="end"), arrow("M534 338H480", color=PP, width=4)]
    p += [box(40, 382, 560, 80, GREEN, rx=10), text(320, 414, "Class 7 has the tallest column,", size=21), text(320, 444, "so Class 7 planted the most trees.", size=21, bold=True)]
    write("parts-of-a-column-chart", "A column chart called Trees planted. Class 5 planted 14 trees, Class 6 planted 9 and Class 7 planted 17. Labels show the title, a column, the scale on the left that starts at 0, and a category under a column. Class 7 has the tallest column", p)

    # 10. A chart and its grid
    ROWS = (("", "Birds"), ("Robin", "9"), ("Magpie", "3"), ("Sparrow", "6"))
    p = [text(320, 38, "You type in the grid, the chart changes", size=25, bold=True), slide(24, 66, 312, LINE, 4), text(44, 98, "Birds in our garden", size=19, anchor="start", bold=True), *chart(60, 104, 240, 104, (("Robin", 9), ("Magpie", 3), ("Sparrow", 6)), 17)]
    p += [*grid(366, 72, (118, 76), ROWS, h=36, size=20, own=(4, 2)), f'<rect x="512" y="132" width="76" height="36" fill="none" stroke="{PP}" stroke-width="5"/>', arrow("M504 262C440 300 180 300 112 254", color=PP, width=5), text(320, 322, "A new number gives a new column height.", size=20, bold=True)]
    p += [box(24, 346, 290, 112, BLUE, rx=10), text(169, 380, "On our practice slides", size=20, bold=True), text(169, 412, "the grid opens", size=20), text(169, 438, "under the slide", size=20), box(326, 346, 290, 112, AMBER, rx=10), text(471, 380, "In PowerPoint", size=20, bold=True), text(471, 412, "it opens in a small", size=20), text(471, 438, "window of its own", size=20)]
    write("a-chart-and-its-grid", "A slide with a column chart of birds, and the grid with its data: Robin 9, Magpie 3, Sparrow 6. An arrow goes from the grid to the chart, because a new number gives a new column height. On our practice slides the grid opens under the slide. In PowerPoint it opens in a small window of its own", p)

    # 11. Categories and series
    p = [text(320, 38, "Categories and series", size=26, bold=True), *grid(20, 92, (112, 66, 66), (("", "Cake", "Juice"), ("Monday", "12", "5"), ("Tuesday", "9", "10"), ("Wed", "15", "11")), h=38, size=19)]
    p += [f'<rect x="48" y="154" width="112" height="114" fill="none" stroke="{OK_}" stroke-width="5"/>', f'<rect x="160" y="116" width="132" height="38" fill="none" stroke="{PP}" stroke-width="5"/>', text(104, 300, "Categories", size=21, bold=True, fill=OK_), text(226, 82, "Series", size=21, bold=True, fill=PP)]
    p += [f'<path d="M340 262H620" stroke="{INK}" stroke-width="3"/>'] + [q for k, (d, a, b) in enumerate((("Monday", 12, 5), ("Tuesday", 9, 10), ("Wed", 15, 11))) for q in (f'<rect x="{352 + k * 94}" y="{262 - a * 11}" width="34" height="{a * 11}" fill="{ACC}"/>', f'<rect x="{388 + k * 94}" y="{262 - b * 11}" width="34" height="{b * 11}" fill="{ORANGE}"/>', text(387 + k * 94, 286, d, size=19, bold=True, fill=OK_))]
    p += [f'<rect x="400" y="302" width="16" height="16" fill="{ACC}"/>', text(424, 317, "Cake", size=19, anchor="start", bold=True, fill=PP), f'<rect x="492" y="302" width="16" height="16" fill="{ORANGE}"/>', text(516, 317, "Juice", size=19, anchor="start", bold=True, fill=PP)]
    p += [box(24, 344, 290, 114, GREEN, rx=10), text(169, 380, "Category", size=22, bold=True), text(169, 412, "one group of bars:", size=20), text(169, 438, "Monday, Tuesday, Wed", size=20), box(326, 344, 290, 114, RED, rx=10), text(471, 380, "Series", size=22, bold=True), text(471, 412, "one set of numbers,", size=20), text(471, 438, "all in one colour", size=20)]
    write("categories-and-series", "A grid and its column chart. The categories Monday, Tuesday and Wednesday are in the first column of the grid and under the groups of bars. The series Cake and Juice are in the top row of the grid and in the legend. Each series is one set of numbers in one colour", p)

    # 12. Delete the sample data
    S = (("", "Birds", "Series 2", "Series 3"), ("Robin", "6", "2.4", "2"), ("Magpie", "3", "4.4", "2"), ("Sparrow", "11", "1.8", "3"), ("Category 4", "4.5", "2.8", "5"))
    p = [text(320, 38, "Delete the sample numbers", size=26, bold=True), *grid(20, 66, (122, 66, 92, 92), S, h=34, size=19, own=(4, 2), gone={(r, c) for r in range(5) for c in range(4) if r == 4 or c > 1})]
    p += [text(520, 104, "Red: sample", size=20, bold=True, fill="#991b1b"), text(520, 132, "words and numbers", size=19), text(520, 184, "Blue line:", size=20, bold=True, fill="#1d4ed8"), text(520, 212, "your own numbers", size=19)]
    p += [box(16, 284, 298, 174, RED, rx=10), *tick(44, 312, False), f'<path d="M40 412H300" stroke="{INK}" stroke-width="3"/>']
    p += [f'<rect x="{46 + k * 64 + j * 18}" y="{412 - v * 8:.1f}" width="16" height="{v * 8:.1f}" fill="{(ACC, ORANGE, C3)[j]}"/>' for k, row in enumerate(S[1:]) for j, v in enumerate(map(float, row[1:]))] + [text(165, 442, "What is Category 4?", size=20, bold=True)]
    p += [box(326, 284, 298, 174, GREEN, rx=10), *tick(354, 312, True), *chart(376, 290, 230, 112, (("Robin", 6), ("Magpie", 3), ("Sparrow", 11)), 17), text(490, 451, "Only your own facts", size=18, bold=True)]
    write("delete-the-sample-data", "The grid of a chart about birds. A blue line is around the three birds and their numbers. Series 2, Series 3 and Category 4 are red, because they are sample data. With the sample data, people see bars that mean nothing. Without it, the chart has only three columns, for Robin, Magpie and Sparrow", p)

    # 13. Edit Data
    p = [text(320, 38, "A number changes, and the chart follows", size=25, bold=True), text(150, 84, "Before", size=22, bold=True), text(490, 84, "After", size=22, bold=True)]
    p += [*grid(30, 98, (112, 80), (("", "Pets"), ("Dog", "9"), ("Cat", "7")), h=34, size=20), *grid(370, 98, (112, 80), (("", "Pets"), ("Dog", "11"), ("Cat", "7")), h=34, size=20), f'<rect x="510" y="156" width="80" height="34" fill="none" stroke="{PP}" stroke-width="5"/>', arrow("M268 176H346", color=PP, width=6), text(306, 160, "Edit Data", size=19, bold=True)]
    p += [f'<path d="M{x} 382H{x + 200}" stroke="{INK}" stroke-width="3"/>' for x in (50, 390)] + [q for x, a in ((50, 9), (390, 11)) for q in (f'<rect x="{x + 24}" y="{382 - a * 11}" width="60" height="{a * 11}" fill="{ACC}"/>', text(x + 54, 374 - a * 11, str(a), size=20, bold=True), f'<rect x="{x + 116}" y="305" width="60" height="77" fill="{ACC}"/>', text(x + 146, 297, "7", size=20, bold=True), text(x + 54, 406, "Dog", size=20), text(x + 146, 406, "Cat", size=20))]
    p += [text(320, 446, "You do not need to make a new chart.", size=22, bold=True)]
    write("edit-data-changes-the-chart", "Before, the grid says Dog 9 and Cat 7, and the chart has two columns. After Edit Data, the grid says Dog 11, and the column for Dog is taller. You do not need to make a new chart", p)

    # 14. Chart titles
    p = [text(320, 38, "What does this chart show?", size=26, bold=True)]
    for x, col, good, t in ((16, RED, False, "Chart Title"), (326, GREEN, True, "How we come to school")):
        p += [box(x, 60, 298, 250, col, rx=12), f'<rect x="{x + 14}" y="74" width="270" height="176" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', text(x + 149, 102, t, size=21, bold=True), *chart(x + 24, 106, 250, 112, (("Walk", 12), ("Bus", 9), ("Bike", 6), ("Car", 3)), 18), *tick(x + 40, 282, good), text(x + 164, 289, "Everybody knows" if good else "12 what?", size=21, bold=True)]
    p += [box(40, 330, 560, 128, AMBER, rx=12), text(320, 366, "A good chart title answers:", size=22, bold=True), text(320, 400, "What did you count?", size=21), text(320, 432, "Who or where, and when?", size=21)]
    write("clear-chart-titles", "The same column chart with two titles. With Chart Title, nobody knows what the numbers are. With How we come to school, everybody knows. A good chart title answers: what did you count, who or where, and when", p)

    # 15. Column chart or pie chart
    COLS = (ACC, ORANGE, C3, "#7b3fa0")
    p = [text(320, 38, "Column chart or pie chart?", size=26, bold=True), box(16, 60, 298, 300, BLUE, rx=12), box(326, 60, 298, 300, GREEN, rx=12), text(165, 94, "Column chart", size=23, bold=True), text(475, 94, "Pie chart", size=23, bold=True)]
    p += [*chart(30, 108, 270, 140, (("Walk", 12), ("Bus", 9), ("Bike", 6), ("Car", 3)), 19), *pie(412, 190, 72, (12, 9, 6, 3), COLS), *key4(506, 156, ("Walk", "Bus", "Bike", "Car"), COLS)]
    p += [text(165, 306, "Which one is the biggest?", size=20, bold=True), text(165, 336, "Compare the heights.", size=20), text(475, 306, "How big a part is it?", size=20, bold=True), text(475, 336, "All slices make a whole.", size=20)]
    p += [box(40, 376, 560, 84, AMBER, rx=10), text(320, 410, "Pie: only one series, and about 6 slices or fewer.", size=21, bold=True), text(320, 442, "Do the numbers not make a whole? Use columns.", size=20)]
    write("column-chart-or-pie-chart", "The same numbers in a column chart and in a pie chart: Walk 12, Bus 9, Bike 6, Car 3. A column chart shows which one is the biggest. A pie chart shows how big a part of the whole each one is. A pie has only one series and about 6 slices or fewer. If the numbers do not make a whole, use columns", p)

    # 16. Data labels
    p = [text(320, 38, "Data labels: numbers on the chart", size=26, bold=True)]
    for x, t, l in ((16, "None", ()), (221, "Value", ("12", "9", "6", "3")), (426, "Percentage", ("40%", "30%", "20%", "10%"))):
        p += [box(x, 62, 198, 236, ("#f8fafc", LINE), rx=10, sw=2), text(x + 99, 94, t, size=22, bold=True), *pie(x + 99, 196, 42, (12, 9, 6, 3), COLS, l)]
    p += [q for k, t in enumerate(("Walk", "Bus", "Bike", "Car")) for q in (f'<rect x="{128 + k * 104}" y="312" width="16" height="16" fill="{COLS[k]}"/>', text(150 + k * 104, 327, t, size=20, anchor="start"))]
    p += [box(24, 350, 290, 108, BLUE, rx=10), text(169, 386, "Value", size=22, bold=True), text(169, 418, "how many pupils", size=20), text(169, 444, "(30 in all)", size=19), box(326, 350, 290, 108, GREEN, rx=10), text(471, 386, "Percentage", size=22, bold=True), text(471, 418, "how many of every 100", size=20), text(471, 444, "(100% in all)", size=19)]
    write("data-labels-on-a-pie", "Three pie charts of how 30 pupils come to school. The first has no data labels. The second has the values 12, 9, 6 and 3. The third has the percentages 40%, 30%, 20% and 10%", p)

    # 17. Alt text for a chart
    p = [text(320, 38, "Alt text for a chart", size=26, bold=True), box(170, 60, 300, 156, ("#ffffff", LINE), rx=8, sw=2), *pie(254, 138, 58, (12, 9, 6, 3), COLS), *key4(346, 102, ("Walk", "Bus", "Bike", "Car"), COLS)]
    p += [box(16, 236, 608, 84, RED, rx=12), *tick(48, 278, False), text(80, 270, "Chart", size=21, anchor="start", bold=True), text(80, 300, "What kind of chart? What does it say?", size=20, anchor="start"), box(16, 334, 608, 124, GREEN, rx=12), *tick(48, 396, True), text(80, 368, "Pie chart: most pupils walk or take the bus", size=22, anchor="start", bold=True), text(80, 402, "1. The kind of chart", size=20, anchor="start"), text(80, 434, "2. The most important thing that it shows", size=20, anchor="start")]
    write("alt-text-for-a-chart", "A pie chart with the slices Walk, Bus, Bike and Car. The alt text Chart does not help anybody. The alt text Pie chart: most pupils walk or take the bus is good, because it says the kind of chart and the most important thing that it shows", p)


def section_8():
    MOVE = "#1d4ed8"

    def tick(x, y, good, r=17):
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN[1] if good else RED[1]}"/>', f'<path d="M{x - 8} {y}l6 7 10-14" fill="none" stroke="#ffffff" stroke-width="4"/>' if good else f'<path d="M{x - 7} {y - 7}l14 14m0-14l-14 14" stroke="#ffffff" stroke-width="4"/>']

    def num(x, y, n, col=PP):   # an animation number
        return [f'<rect x="{x}" y="{y}" width="28" height="28" rx="4" fill="#ffffff" stroke="{col}" stroke-width="3"/>', text(x + 14, y + 21, str(n), size=20, bold=True)]

    def mouse(x, y):   # a pointer
        return f'<path d="M{x} {y}l0 34 9-8 6 15 8-3-6-15 12 0z" fill="{INK}" stroke="#ffffff" stroke-width="2"/>'

    # Course page picture
    write("section-8-transitions-and-animations", "One slide pushes another slide away, and under them three points appear one after the other with the numbers 1, 2 and 3", [
        text(240, 38, "Movement on slides", size=25, bold=True), slide(24, 62, 170, "#94a3b8"), text(109, 116, "Old slide", size=20, fill="#64748b"), slide(214, 62, 242, PP, 4), text(335, 138, "New slide", size=28, bold=True), arrow("M206 176H150", color=MOVE, width=6),
        *[q for k, s in enumerate(("First point", "Second point", "Third point")) for q in (*num(90, 216 + k * 36, k + 1), text(132, 238 + k * 36, s, size=21, anchor="start", bold=not k, fill=INK if k < 2 else "#64748b"))], text(388, 262, "One click", size=20, bold=True), text(388, 288, "at a time", size=20, bold=True)], h=340, w=480)

    # 1. Transition or animation
    p = [text(320, 38, "Transition or animation?", size=26, bold=True), box(16, 60, 608, 192, BLUE, rx=12), text(36, 94, "Transition", size=24, anchor="start", bold=True), text(36, 126, "The whole slide", size=20, anchor="start"), text(36, 152, "moves.", size=20, anchor="start")]
    p += [slide(230, 92, 168, "#94a3b8"), text(314, 146, "Slide 1", size=22, fill="#64748b"), slide(430, 92, 168, PP, 4), text(514, 146, "Slide 2", size=24, bold=True), arrow("M596 216H440", color=MOVE, width=6)]
    p += [box(16, 268, 608, 196, GREEN, rx=12), text(36, 302, "Animation", size=24, anchor="start", bold=True), text(36, 334, "One thing on a", size=20, anchor="start"), text(36, 360, "slide moves.", size=20, anchor="start")]
    p += [slide(300, 288, 270, LINE, 4), text(318, 324, "Who has eight arms?", size=22, anchor="start", bold=True), f'<rect x="330" y="368" width="180" height="44" rx="4" fill="#fde8e1" stroke="{PP}" stroke-width="3"/>', text(420, 397, "An octopus", size=22, bold=True), arrow("M232 390H322", color=MOVE, width=6)]
    write("transition-or-animation", "A transition moves the whole slide: slide 2 comes in and slide 1 goes away. An animation moves one thing on a slide: the words An octopus come in under the question Who has eight arms?", p)

    # 2. Which slide has the transition
    p = [text(320, 38, "The transition is on the slide that comes in", size=25, bold=True)]
    for x, n, s, on in ((16, 1, "Boats", 0), (228, 2, "Fish", 1), (440, 3, "Birds", 0)):
        p += [slide(x, 100, 184, PP if on else LINE, 6 if on else 3), text(x + 92, 160, s, size=30, bold=True), text(x + 92, 232, f"Slide {n}", size=21, bold=True)]
    p += [arrow("M108 94C140 74 250 74 284 92", color=MOVE, width=6), text(197, 68, "Fade", size=22, bold=True, fill=MOVE), text(426, 88, "no transition", size=20), text(320, 266, "Fade is on this slide", size=21, bold=True, fill=PP)]
    p += [box(24, 292, 592, 74, GREEN, rx=10), text(320, 322, "You see Fade when Fish comes in.", size=22, bold=True), text(320, 350, "Boats goes away softly at the same time.", size=20), box(24, 382, 592, 74, AMBER, rx=10), text(320, 412, "You do not see Fade when Birds comes in.", size=22, bold=True), text(320, 440, "Birds has no transition of its own.", size=20)]
    write("which-slide-has-the-transition", "Three slides: Boats, Fish and Birds. The transition Fade is on slide 2, Fish. You see it when Fish comes in after Boats. When Birds comes in there is no transition, because Birds does not have one", p)

    # 3. Duration
    p = [text(320, 38, "Duration: how long the movement takes", size=25, bold=True)]
    for y, sec, col, good, a, b in ((64, 1, GREEN, True, "1 second", "People keep listening to you."), (260, 5, RED, False, "5 seconds", "Everyone waits, and you stop talking.")):
        p += [box(16, y, 608, 180, col, rx=12), *tick(48, y + 34, good), text(80, y + 42, a, size=24, anchor="start", bold=True), f'<path d="M60 {y + 98}H580" stroke="{LINE}" stroke-width="3"/>', f'<rect x="60" y="{y + 82}" width="{sec * 104}" height="32" fill="{PP}"/>']
        p += [q for k in range(6) for q in (f'<path d="M{60 + k * 104} {y + 74}V{y + 122}" stroke="{LINE}" stroke-width="3"/>', text(60 + k * 104, y + 70, str(k), size=18))] + [text(320, y + 158, b, size=21, bold=True)]
    write("short-and-long-duration", "Two time lines in seconds. A transition of 1 second is short, and people keep listening to you. A transition of 5 seconds is long: everyone waits, and you stop talking", p)

    # 4. Apply To All
    p = [text(320, 38, "Apply To All", size=26, bold=True), text(320, 74, "Before", size=22, bold=True)]
    for x, n, s in ((16, 1, "Fade"), (172, 2, "Push"), (328, 3, "none"), (484, 4, "Wipe")):
        p += [slide(x, 88, 140, PP if n == 1 else LINE, 5 if n == 1 else 3), text(x + 70, 136, str(n), size=26, bold=True), text(x + 70, 194, s, size=21, bold=n == 1), slide(x, 296, 140, PP, 4), text(x + 70, 344, str(n), size=26, bold=True), text(x + 70, 402, "Fade", size=21, bold=True, fill=PP)]
    p += [box(120, 212, 250, 46, AMBER, rx=8), text(245, 242, "Click Apply To All", size=21, bold=True), arrow("M400 214V262", color=MOVE, width=6), text(520, 242, "Slide 1 is open", size=20), text(320, 284, "After", size=22, bold=True), text(320, 448, "Now every slide has the same transition and speed.", size=21, bold=True)]
    write("apply-to-all-slides", "Before: four slides with Fade, Push, no transition and Wipe. Slide 1, with Fade, is open. After a click on Apply To All, all four slides have Fade, with the same speed", p)

    # 5. On a click
    p = [text(320, 38, "The answer waits for your click", size=26, bold=True)]
    for x, done in ((16, False), (344, True)):
        p += [slide(x, 100, 280, LINE, 4), text(x + 16, 140, "What has keys but", size=22, anchor="start", bold=True), text(x + 16, 168, "opens no doors?", size=22, anchor="start", bold=True)]
        p += [f'<rect x="{x + 60}" y="196" width="160" height="42" rx="4" fill="#fde8e1" stroke="{PP}" stroke-width="3"/>', text(x + 140, 224, "A piano", size=23, bold=True)] if done else [dashed(x + 60, 196, 160, 42)]
    p += [text(156, 82, "First", size=22, bold=True), text(484, 82, "After one click", size=22, bold=True), arrow("M300 180H338", color=MOVE, width=6), mouse(308, 200)]
    p += [box(16, 282, 280, 172, AMBER, rx=12), text(156, 318, "You ask the question.", size=21, bold=True), text(156, 352, "People have time", size=21), text(156, 380, "to think.", size=21), box(344, 282, 280, 172, GREEN, rx=12), text(484, 318, "You click.", size=21, bold=True), text(484, 352, "The answer appears", size=21), text(484, 380, "when you want it.", size=21)]
    write("the-answer-waits-for-a-click", "The same slide twice. First it shows only the question What has keys but opens no doors?, so people have time to think. After one click the answer appears: A piano", p)

    # 6. Click by click
    p = [text(320, 38, "By Paragraph: one point for each click", size=25, bold=True)]
    pts = ("Tent", "Torch", "Warm socks")
    for k in range(4):
        x, y = 16 + (k % 2) * 316, 72 + (k // 2) * 200
        p += [text(x + 146, y + 4, ("At first", "Click 1", "Click 2", "Click 3")[k], size=21, bold=True, fill=INK if not k else MOVE), slide(x, y + 14, 292, LINE, 4), text(x + 16, y + 50, "What to pack", size=23, anchor="start", bold=True)]
        p += [text(x + 24, y + 86 + j * 32, "\u2022 " + s, size=22, anchor="start", bold=j == k - 1, fill=PP if j == k - 1 else INK) for j, s in enumerate(pts[:k])]
    write("one-point-for-each-click", "The slide What to pack four times. At first there is only the title. Click 1 brings Tent, click 2 brings Torch, and click 3 brings Warm socks", p)

    # 7. Numbers and order
    p = [text(320, 38, "The numbers show the order", size=26, bold=True)]
    for y, good, order_, a in ((60, False, (3, 1, 2), "Rinse comes before Wet."), (262, True, (1, 2, 3), "The steps come in the right order.")):
        p += [box(16, y, 608, 190, GREEN if good else RED, rx=12), *tick(48, y + 34, good), text(80, y + 41, a if good else "The last step comes first.", size=22, anchor="start", bold=True)]
        for k, s in enumerate(("Wet", "Soap", "Rinse")):
            x = 62 + k * 182
            p += [f'<rect x="{x}" y="{y + 92}" width="140" height="70" rx="6" fill="#156082" stroke="#0a3041" stroke-width="3"/>', text(x + 70, y + 136, s, size=25, bold=True, fill="#ffffff"), *num(x - 14, y + 76, order_[k] if good else (2, 3, 1)[k])]
    write("animation-numbers-show-the-order", "Two slides with the steps Wet, Soap and Rinse. In the first one the numbers are 2, 3 and 1, so Rinse, the last step, comes first. In the second one the numbers are 1, 2 and 3, so the steps come in the right order", p)

    # 8. Busy and calm
    p = [text(320, 38, "Where do people look?", size=26, bold=True), text(160, 80, "Everything moves", size=22, bold=True), text(480, 80, "One thing appears", size=22, bold=True)]
    p += [slide(16, 94, 288, "#b91c1c", 4), text(36, 132, "Our bake sale", size=24, anchor="start", bold=True), *[text(44, 164 + k * 30, "\u2022 " + s, size=20, anchor="start") for k, s in enumerate(("Cakes", "Bread", "Tea"))]]
    p += [f'<path d="M{x} {y}q14 -34 28 0q12 -22 24 0q8 -12 16 0" fill="none" stroke="#b91c1c" stroke-width="4" stroke-linecap="round"/>' for x, y in ((210, 128), (124, 166), (124, 198), (108, 228))] + [f'<circle cx="236" cy="196" r="28" fill="#f59e0b" stroke="{LINE}" stroke-width="3"/>', arrow("M196 232C220 262 266 250 280 214", color="#b91c1c", width=5)]
    p += [slide(336, 94, 288, "#166534", 4), text(356, 132, "Our bake sale", size=24, anchor="start", bold=True), *[text(364, 164 + k * 30, "\u2022 " + s, size=20, anchor="start", bold=k == 2, fill=PP if k == 2 else INK) for k, s in enumerate(("Cakes", "Bread", "Tea"))], f'<circle cx="556" cy="196" r="28" fill="#f59e0b" stroke="{LINE}" stroke-width="3"/>', arrow("M486 218H436", color=MOVE, width=5)]
    p += [box(16, 284, 288, 172, RED, rx=12), *tick(44, 314, False), text(160, 322, "Hard to follow", size=22, bold=True), text(160, 360, "People watch the show.", size=20), text(160, 390, "They stop listening", size=20), text(160, 418, "to you.", size=20), box(336, 284, 288, 172, GREEN, rx=12), *tick(364, 314, True), text(480, 322, "Easy to follow", size=22, bold=True), text(480, 360, "People look at Tea,", size=20), text(480, 390, "because you talk", size=20), text(480, 418, "about it now.", size=20)]
    write("busy-slide-and-calm-slide", "Two slides about a bake sale. In the first, the title, the points and the picture all move, so people watch the show and stop listening. In the second, only the point Tea appears, so people look at what the speaker is talking about", p)

    # 9. Does it need movement?
    p = [text(320, 38, "Does it need movement?", size=26, bold=True), box(100, 60, 440, 84, AMBER, rx=12), text(320, 94, "Should people see this", size=22, bold=True), text(320, 124, "later than the rest of the slide?", size=22, bold=True)]
    p += [arrow("M210 146V196", color=MOVE, width=6), arrow("M430 146V196", color=MOVE, width=6), text(180, 180, "No", size=22, bold=True), text(466, 180, "Yes", size=22, bold=True), box(16, 204, 290, 176, BLUE, rx=12), text(161, 242, "No animation", size=24, bold=True), text(161, 278, "Titles, pictures, and", size=20), text(161, 306, "words that can be there", size=20), text(161, 334, "from the start", size=20)]
    p += [box(334, 204, 290, 176, GREEN, rx=12), text(479, 242, "Appear or Fade", size=24, bold=True), text(479, 278, "Answers, steps,", size=20), text(479, 306, "and one point", size=20), text(479, 334, "at a time", size=20), box(16, 396, 608, 66, RED, rx=12), text(320, 437, "\u201cIt looks fun\u201d is not a good reason.", size=22, bold=True)]
    write("does-it-need-movement", "A choice: should people see this later than the rest of the slide? If no, use no animation: titles, pictures and words can be there from the start. If yes, use Appear or Fade, for answers, steps and one point at a time. It looks fun is not a good reason", p)


def section_9():
    MOVE = "#1d4ed8"

    def tick(x, y, good, r=17):
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN[1] if good else RED[1]}"/>', f'<path d="M{x - 8} {y}l6 7 10-14" fill="none" stroke="#ffffff" stroke-width="4"/>' if good else f'<path d="M{x - 7} {y - 7}l14 14m0-14l-14 14" stroke="#ffffff" stroke-width="4"/>']

    # Course page picture
    write("section-9-ready-to-present", "A speaker points at a slide with the number 3. The speaker's notes are on a card that the audience does not see", [
        text(240, 38, "Ready to present", size=25, bold=True), slide(196, 58, 260, PP, 4), text(326, 118, "Feed the birds", size=28, bold=True), text(326, 156, "in winter", size=24), text(440, 194, "3", size=22, bold=True, fill=PP),
        *person(84, 106, 1.2, PP), f'<path d="M114 142L186 116" stroke="{PP}" stroke-width="12" stroke-linecap="round"/>', box(40, 226, 400, 92, AMBER, rx=10), text(60, 258, "My notes", size=21, anchor="start", bold=True), text(60, 288, "Say hello. Ask: who has a garden?", size=21, anchor="start")], h=340, w=480)

    # 1. On the slide, in the notes
    p = [text(320, 38, "Few words on the slide, more in the notes", size=25, bold=True), slide(130, 58, 380, LINE, 4), text(154, 106, "Feed the birds", size=30, anchor="start", bold=True), text(160, 158, "\u2022 Seeds", size=25, anchor="start"), text(160, 196, "\u2022 Fresh water", size=25, anchor="start"), text(160, 234, "\u2022 Every morning", size=25, anchor="start")]
    p += [box(130, 282, 380, 72, AMBER, rx=6), text(146, 311, "Show the bag of seeds.", size=21, anchor="start"), text(146, 340, "Ask: who has a garden?", size=21, anchor="start"), text(66, 160, "Slide", size=22, bold=True, fill=PP), text(66, 324, "Notes", size=22, bold=True, fill=PP)]
    p += [box(16, 374, 298, 88, BLUE, rx=10), text(165, 410, "Everyone sees the slide.", size=21, bold=True), text(165, 440, "Keep it short.", size=21), box(326, 374, 298, 88, GREEN, rx=10), text(475, 410, "Only you see the notes.", size=21, bold=True), text(475, 440, "They help you to speak.", size=21)]
    write("words-on-the-slide-and-in-the-notes", "The slide Feed the birds has three short points. The notes under it say: show the bag of seeds, and ask who has a garden. Everyone sees the slide, so keep it short. Only you see the notes, and they help you to speak", p)

    # 2. A script or short cues
    p = [text(320, 38, "Short cues are easier to use", size=26, bold=True), box(16, 60, 298, 300, RED, rx=12), box(326, 60, 298, 300, GREEN, rx=12), *tick(46, 92, False), *tick(356, 92, True), text(178, 100, "Every word", size=23, bold=True), text(488, 100, "Short cues", size=23, bold=True)]
    p += [text(32, 142 + k * 29, s, size=19, anchor="start") for k, s in enumerate(("Good morning everybody and", "thank you for coming here", "today. My name is Leo and I", "am going to talk to you", "about the birds that visit our", "garden when it gets cold and", "what they like to eat."))]
    p += [text(350, 154 + k * 44, "\u2022 " + s, size=23, anchor="start") for k, s in enumerate(("Say hello, my name", "Show the seeds", "Story: the robin", "Ask a question"))]
    p += [text(165, 396, "You look down and read.", size=21, bold=True), text(475, 396, "One look, then you talk.", size=21, bold=True), text(320, 446, "A cue reminds you. It does not say everything.", size=21)]
    write("script-or-short-cues", "Two sets of notes. In the first, every word of the talk is written down, so the speaker looks down and reads. The second has four short cues: say hello and my name, show the seeds, the story of the robin, ask a question. One look is enough, and then the speaker talks", p)

    # 3. Where the number and the footer go
    p = [text(320, 38, "The bottom of a slide", size=26, bold=True), slide(70, 60, 500, LINE, 4), text(100, 118, "What you need", size=34, anchor="start", bold=True), text(108, 176, "\u2022 Three soft balls", size=26, anchor="start"), text(108, 218, "\u2022 Some space", size=26, anchor="start")]
    p += [text(320, 326, "Learn to Juggle", size=21), text(546, 326, "2", size=24, bold=True), f'<rect x="230" y="300" width="180" height="36" fill="none" stroke="{MOVE}" stroke-width="3"/>', f'<rect x="522" y="300" width="42" height="36" fill="none" stroke="{PP}" stroke-width="3"/>', arrow("M250 382V342", color=MOVE, width=5), arrow("M542 382V342", color=PP, width=5)]
    p += [box(40, 384, 330, 78, BLUE, rx=10), text(205, 416, "Footer", size=22, bold=True), text(205, 446, "the name of your talk", size=20), box(400, 384, 220, 78, RED, rx=10), text(510, 416, "Slide number", size=22, bold=True), text(510, 446, "which slide it is", size=20)]
    write("the-footer-and-the-slide-number", "The slide What you need. At the bottom, in the middle, is the footer with the name of the talk, Learn to Juggle. At the bottom right is the slide number, 2", p)

    # 4. Typed number or real slide number
    p = [text(320, 38, "Slide 4 moves up. What happens to its number?", size=23, bold=True)]
    for y, good, a, b in ((58, False, "4", "A number in a text box stays the same."), (264, True, "2", "A real slide number changes by itself.")):
        p += [box(16, y, 608, 196, GREEN if good else RED, rx=12), *tick(46, y + 32, good), text(76, y + 40, b, size=21, anchor="start", bold=True)]
        for x, t, n, w in ((60, "Slide 4 of the talk", "4", "Before"), (380, "Now it is slide 2", a, "After")):
            p += [slide(x, y + 62, 180, LINE, 3), text(x + 90, y + 118, w, size=23, bold=True), text(x + 162, y + 154, n, size=26, bold=True, fill=PP), text(x + 90, y + 185, t, size=18)]
        p += [arrow(f"M262 {y + 112}H360", color=MOVE, width=6)]
    write("typed-number-or-slide-number", "Slide 4 moves up and becomes slide 2. A number that you typed in a text box still says 4, and that is wrong. A real slide number changes by itself and says 2", p)

    # 5. Four checks
    p = [text(320, 38, "Four checks before you present", size=26, bold=True)]
    for k, (t, a, b, col) in enumerate((("Spelling", "Look for red lines.", "Then read every slide.", BLUE), ("Slide titles", "Every slide has one.", "No two are the same.", GREEN), ("Alt text", "Every picture says", "what it shows.", AMBER), ("Reading order", "Title first, then the rest", "in an order that makes sense.", ("#f3e8ff", "#7b3fa0")))):
        x, y = 16 + (k % 2) * 310, 62 + (k // 2) * 176
        p += [box(x, y, 298, 160, col, rx=12), f'<circle cx="{x + 34}" cy="{y + 36}" r="20" fill="{PP}"/>', text(x + 34, y + 44, str(k + 1), size=23, bold=True, fill="#ffffff"), text(x + 66, y + 45, t, size=25, anchor="start", bold=True), text(x + 149, y + 96, a, size=20), text(x + 149, y + 126, b, size=20)]
    p += [text(320, 446, "PowerPoint helps, but you decide.", size=22, bold=True)]
    write("four-checks-before-you-present", "Four checks before you present. Spelling: look for red lines, then read every slide. Slide titles: every slide has one, and no two are the same. Alt text: every picture says what it shows. Reading order: the title first, then the rest in an order that makes sense. PowerPoint helps, but you decide", p)

    # 6. Reading order
    def num(x, y, n):
        return [f'<circle cx="{x}" cy="{y}" r="17" fill="{MOVE}"/>', text(x, y + 7, str(n), size=21, bold=True, fill="#ffffff")]
    p = [text(320, 38, "What does a screen reader say first?", size=25, bold=True)]
    for x, good, o in ((16, False, (1, 3, 2)), (344, True, (1, 2, 3))):
        p += [slide(x, 62, 280, LINE, 4), text(x + 150, 100, "At the farm", size=25, bold=True), f'<rect x="{x + 88}" y="116" width="104" height="58" rx="4" fill="#dcfce7" stroke="{LINE}" stroke-width="3"/>', f'<circle cx="{x + 162}" cy="134" r="9" fill="#f59e0b"/>', f'<path d="M{x + 90} 172l28-34 22 24 14-12 34 22z" fill="#166534"/>', text(x + 140, 203, "The farm in May", size=21)]
        p += [*num(x + 36, 92, o[0]), *num(x + 64, 146, o[1]), *num(x + 46, 197, o[2]), box(x, 238, 280, 176, GREEN if good else RED, rx=12), *tick(x + 30, 270, good)]
        p += [text(x + 24, 312 + k * 34, s, size=20, anchor="start") for k, s in enumerate(("1  At the farm",) + (("2  Green hills and the sun", "3  The farm in May") if good else ("2  The farm in May", "3  Green hills and the sun")))]
        p += [text(x + 58, 277, "This makes sense" if good else "The label is too early", size=21, anchor="start", bold=True)]
    p += [text(320, 450, "The words for a picture come from its alt text.", size=21)]
    write("reading-order-one-two-three", "The slide At the farm twice, with a picture and the label The farm in May. In the first one the label is read before the picture, so it is too early. In the second one a screen reader says the title, then the alt text Green hills and the sun, then the label. This makes sense", p)

    # 7. Two screens
    p = [text(320, 38, "Two screens, one talk", size=26, bold=True), text(160, 78, "Your screen", size=23, bold=True), text(480, 78, "The big screen", size=23, bold=True), f'<rect x="16" y="92" width="290" height="226" rx="8" fill="#262626" stroke="{LINE}" stroke-width="4"/>', f'<rect x="334" y="92" width="290" height="226" rx="8" fill="#0f172a" stroke="{LINE}" stroke-width="4"/>']
    p += [slide(28, 106, 160), text(108, 158, "Fly it", size=30, bold=True), slide(200, 106, 96), text(248, 140, "Next", size=19), text(30, 232, "0:42", size=22, anchor="start", bold=True, fill="#ffffff"), f'<rect x="100" y="210" width="196" height="96" rx="4" fill="#fff6cc"/>', text(112, 240, "Hold up the kite.", size=20, anchor="start"), text(112, 270, "Ask: who has", size=20, anchor="start"), text(112, 296, "one at home?", size=20, anchor="start")]
    p += [slide(344, 128, 270), text(479, 218, "Fly it", size=50, bold=True), box(16, 336, 290, 122, GREEN, rx=10), text(161, 372, "Only you see this", size=22, bold=True), text(161, 404, "slide, next slide,", size=20), text(161, 432, "time and notes", size=20), box(334, 336, 290, 122, BLUE, rx=10), text(479, 372, "Your audience sees this", size=22, bold=True), text(479, 404, "only the slide", size=20)]
    write("your-screen-and-the-big-screen", "Two screens with the same talk. Your screen is Presenter view: it shows the slide Fly it, the next slide, the time 0:42 and the notes Hold up the kite, Ask: who has one at home? The big screen, which your audience sees, shows only the slide Fly it", p)

    # 8. Keys in the show
    p = [text(320, 38, "Useful keys in the slide show", size=26, bold=True)]
    for k, (ks, a, b, col) in enumerate(((("B",), "Black screen", "Press it again to go back", AMBER), (("4", "Enter"), "Go to slide 4", "Type any slide number", BLUE), (("\u2192",), "Next slide", "The space bar works too", GREEN), (("\u2190",), "Slide before", "If you went too far", GREEN), (("Esc",), "End the show", "Back to your slides", RED))):
        y, x = 60 + k * 82, 40
        p += [box(16, y, 608, 72, col, rx=10)]
        for j, t in enumerate(ks):
            w = 84 if len(t) > 1 else 54
            p += key(x, y + 11, t, w=w, h=44, size=21)
            x += w + 14
        p += [text(236, y + 32, a, size=22, anchor="start", bold=True), text(236, y + 59, b, size=20, anchor="start")]
    write("useful-keys-in-the-show", "Useful keys in the slide show. B: black screen, press it again to go back. A number and Enter, such as 4 and Enter: go to that slide. Right arrow or the space bar: next slide. Left arrow: the slide before. Esc: end the show", p)

    # 9. Five minutes
    p = [text(320, 38, "A plan for a five-minute talk", size=26, bold=True), f'<path d="M40 210H600" stroke="{LINE}" stroke-width="3"/>']
    for k, (t, w, col) in enumerate((("Hello", 0.5, AMBER), ("Idea 1", 1, BLUE), ("Idea 2", 1, BLUE), ("Idea 3", 1, BLUE), ("End", 0.5, AMBER), ("Questions", 1, GREEN))):
        x = 40 + 112 * (0, 0.5, 1.5, 2.5, 3.5, 4)[k]
        p += [box(x, 96, 112 * w, 84, col, rx=4), text(x + 56 * w, 145, t, size=18 if w < 1 or k == 5 else 21, bold=True)]
    p += [q for k in range(6) for q in (f'<path d="M{40 + k * 112} 198V222" stroke="{LINE}" stroke-width="3"/>', text(40 + k * 112, 248, str(k), size=21, bold=True))] + [text(320, 280, "minutes", size=20)]
    p += [box(16, 304, 298, 156, GREEN, rx=12), *tick(46, 336, True), text(76, 344, "Too long?", size=23, anchor="start", bold=True), text(165, 388, "Take out a slide that", size=21), text(165, 418, "repeats an idea.", size=21), box(326, 304, 298, 156, RED, rx=12), *tick(356, 336, False), text(386, 344, "Too long?", size=23, anchor="start", bold=True), text(475, 388, "Do not talk faster.", size=21), text(475, 418, "People cannot follow.", size=21)]
    write("a-plan-for-five-minutes", "A time line of five minutes: half a minute to say hello, one minute for each of three ideas, half a minute for the end, and one minute for questions. If the talk is too long, take out a slide that repeats an idea. Do not talk faster, because people cannot follow", p)

    # 10. Print layouts
    p = [text(320, 38, "Three ways to print slides", size=26, bold=True)]
    for x, t in ((16, "Full Page Slides"), (222, "3 Slides"), (428, "Notes Pages")):
        p += [text(x + 98, 82, t, size=22, bold=True)]
    p += [f'<rect x="24" y="134" width="180" height="128" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', slide(38, 150, 152, "#475569", 2), text(114, 200, "Kites", size=30, bold=True)]
    p += [f'<rect x="{x}" y="98" width="156" height="218" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>' for x in (242, 448)]
    p += [q for k in range(3) for q in (slide(252, 112 + k * 66, 68, "#475569", 2), text(286, 138 + k * 66, str(k + 1), size=20, bold=True), *[f'<path d="M330 {118 + k * 66 + j * 11}H388" stroke="#475569" stroke-width="2"/>' for j in range(4)])]
    p += [slide(462, 112, 128, "#475569", 2), text(526, 156, "Kites", size=27, bold=True), text(462, 216, "Hold up the", size=20, anchor="start"), text(462, 242, "kite. Ask: who", size=20, anchor="start"), text(462, 268, "has one?", size=20, anchor="start")]
    for x, a, b, c, col in ((16, "One big slide", "on each page.", "Uses a lot of paper", RED), (222, "For your audience.", "They can write", "on the lines.", BLUE), (428, "For you.", "One slide and its", "notes on each page.", GREEN)):
        p += [box(x, 336, 196, 122, col, rx=10), *[text(x + 98, 372 + k * 32, s, size=20, bold=not k) for k, s in enumerate((a, b, c))]]
    write("three-ways-to-print-slides", "Three pages. Full Page Slides has one big slide on each page and uses a lot of paper. The 3 Slides handout has three small slides with lines beside them, so your audience can write. Notes Pages has one slide on each page with your notes under it, and it is for you", p)

    # 11. .pptx or PDF
    p = [text(320, 38, "Keep both files", size=26, bold=True)]
    for x, name, col, good in ((16, "river-walk.pptx", (("#fde8e1", PP)), (("Easy to change", 1), ("It keeps your notes", 1), ("It moves in the show", 1), ("Looks the same everywhere", 0))), (326, "river-walk.pdf", BLUE, (("Easy to change", 0), ("It moves in the show", 0), ("Looks the same everywhere", 1), ("Opens without PowerPoint", 1)))):
        p += [box(x, 60, 298, 316, col, rx=12), f'<path d="M{x + 112} 80h52l24 24v66h-76z" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', text(x + 150, 144, "P" if name.endswith("x") else "PDF", size=34 if name.endswith("x") else 24, bold=True, fill=PP if name.endswith("x") else "#b91c1c"), text(x + 149, 204, name, size=23, bold=True)]
        p += [q for k, (s, g) in enumerate(good) for q in (*tick(x + 28, 236 + k * 36, g, 13), text(x + 50, 243 + k * 36, s, size=19, anchor="start"))]
    p += [box(16, 392, 298, 70, ("#fde8e1", PP), rx=10), text(165, 435, "For you", size=23, bold=True), box(326, 392, 298, 70, BLUE, rx=10), text(475, 435, "For other people", size=23, bold=True)]
    write("pptx-or-pdf", "Two files. river-walk.pptx is for you: it is easy to change, it keeps your notes and it moves in the show, but it does not look the same everywhere. river-walk.pdf is for other people: it looks the same everywhere and opens without PowerPoint, but it is not easy to change and nothing moves in it. Keep both files", p)


def section_10():
    MOVE = "#1d4ed8"

    def tick(x, y, good, r=17):
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GREEN[1] if good else RED[1]}"/>', f'<path d="M{x - 8} {y}l6 7 10-14" fill="none" stroke="#ffffff" stroke-width="4"/>' if good else f'<path d="M{x - 7} {y - 7}l14 14m0-14l-14 14" stroke="#ffffff" stroke-width="4"/>']

    def flower(x, y, s=1.0):   # (x, y) is the middle of the flower
        return [f'<path d="M{x} {y}V{y + 62 * s}" stroke="#15803d" stroke-width="{7 * s}"/>', *[f'<circle cx="{x + dx * s}" cy="{y + dy * s}" r="{12 * s}" fill="#db2777"/>' for dx, dy in ((0, -17), (16, -5), (10, 14), (-10, 14), (-16, -5))], f'<circle cx="{x}" cy="{y}" r="{10 * s}" fill="#f59e0b"/>']

    def columns(x, y, hs, w=18, gap=8, col=MOVE):   # y: the bottom of the columns
        return [f'<rect x="{x + k * (w + gap)}" y="{y - h}" width="{w}" height="{h}" fill="{col}"/>' for k, h in enumerate(hs)]

    # Course page picture
    write("section-10-final-project", "A slide called Join Our Community Garden with a flower and a small chart, and a certificate with a star", [
        slide(24, 34, 320, PP, 4), text(184, 76, "Join Our", size=26, bold=True), text(184, 108, "Community Garden", size=26, bold=True), *flower(92, 150, 0.8), *columns(190, 200, (72, 40, 28, 16), 22, 8, "#15803d"),
        box(210, 184, 246, 140, AMBER, rx=8, sw=4), text(333, 218, "Certificate", size=25, bold=True), text(333, 250, "PowerPoint Basic", size=20), f'<path d="M333 262l7 15 17 2-12 12 3 17-15-8-15 8 3-17-12-12 17-2z" fill="{AMBER[1]}"/>'], h=340, w=480)

    # 1. One message
    p = [text(320, 38, "Every slide helps one message", size=26, bold=True), box(150, 186, 340, 104, ("#fde8e1", PP), rx=14, sw=4), text(320, 222, "Message", size=21, bold=True, fill=PP), text(320, 260, "Clean the park with us", size=26, bold=True)]
    for x, y, a, b, d in ((16, 62, "Why?", "The path is full of litter", "M150 146L190 180"), (334, 62, "What?", "We fill bags together", "M490 146L450 180"), (16, 330, "When?", "Sunday at ten", "M150 330L190 296"), (334, 330, "My new shoes", "This does not help", "")):
        good = bool(d)
        p += [box(x, y, 290, 84, BLUE if good else RED, rx=10), *tick(x + 30, y + 30, good), text(x + 58, y + 38, a, size=23, anchor="start", bold=True), text(x + 145, y + 70, b, size=20)]
        p += [arrow(d, width=5)] if good else []
    p += [text(320, 454, "Does a slide not help the message? Take it out.", size=22, bold=True)]
    write("one-message-for-the-whole-talk", "The message of a talk is in the middle: Clean the park with us. Three slides help it: why, the path is full of litter; what, we fill bags together; when, Sunday at ten. A fourth slide, My new shoes, does not help. If a slide does not help the message, take it out", p)

    # 2. Storyboard
    p = [text(320, 38, "A storyboard on paper", size=26, bold=True), f'<rect x="14" y="56" width="612" height="342" rx="6" fill="#fffbeb" stroke="{AMBER[1]}" stroke-width="3"/>']
    for k, t in enumerate(("Clean Up the Park", "Why?", "What we do", "How many bags?", "What to bring", "Come on Sunday!")):
        x, y = 30 + (k % 3) * 198, 74 + (k // 3) * 162
        p += [f'<rect x="{x}" y="{y}" width="184" height="118" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', text(x + 92, y + 142, t, size=20, bold=True), text(x + 12, y + 24, str(k + 1), size=19, bold=True, fill=PP)]
        if k == 0:
            p += bars(x + 32, y + 48, (120, 80), 24, 9)
        if k == 1:
            p += [f'<circle cx="{x + 132}" cy="{y + 50}" r="24" fill="#86efac" stroke="{LINE}" stroke-width="2"/>', f'<path d="M{x + 132} {y + 74}V{y + 102}" stroke="#92400e" stroke-width="8"/>', *bars(x + 24, y + 44, (64, 50, 60), 20, 7)]
        if k == 2:
            p += [q for j in range(3) for q in (box(x + 14 + j * 58, y + 46, 38, 30, BLUE, rx=5, sw=2), *([f'<path d="M{x + 55 + j * 58} {y + 61}h12" stroke="{LINE}" stroke-width="4"/>'] if j < 2 else []))]
        if k == 3:
            p += columns(x + 46, y + 102, (36, 66, 28), 24, 12)
        if k == 4:
            p += bars(x + 24, y + 44, (110, 90, 124), 20, 7)
        if k == 5:
            p += [text(x + 98, y + 78, "10:00", size=30, bold=True, fill=PP)]
    p += [text(320, 432, "One box is one slide. Draw quickly.", size=22, bold=True), text(320, 462, "Moving a box on paper is easy.", size=20)]
    write("a-storyboard-on-paper", "A sheet of paper with six boxes, one for each slide: 1 Clean Up the Park, 2 Why? with a tree, 3 What we do with three boxes in a row, 4 How many bags? with a small chart, 5 What to bring with a list, 6 Come on Sunday! with the time 10:00", p)

    # 3. Titles first
    p = [text(320, 38, "Build your talk in three rounds", size=26, bold=True)]
    for k, (t, a, b, col) in enumerate((("Titles", "Is the order", "right?", BLUE), ("Layout and points", "A few words", "for each idea", AMBER), ("Theme", "One look for", "every slide", GREEN))):
        x = 14 + k * 210
        p += [box(x, 60, 192, 396, col, rx=12), f'<circle cx="{x + 96}" cy="92" r="21" fill="{PP}"/>', text(x + 96, 100, str(k + 1), size=24, bold=True, fill="#ffffff"), text(x + 96, 142, t, size=20 if k == 1 else 24, bold=True)]
        for j in range(3):
            y = 158 + j * 76
            p += [f'<rect x="{x + 38}" y="{y}" width="116" height="65" rx="3" fill="{"#e6f4e1" if k == 2 else "#ffffff"}" stroke="{LINE}" stroke-width="2"/>', f'<rect x="{x + 48}" y="{y + 10}" width="{(66, 50, 74)[j]}" height="9" rx="3" fill="{"#1c5a2c" if k == 2 else INK}"/>']
            p += bars(x + 48, y + 30, ((60, 44), (52, 70), (64, 50))[j], 14, 6) if k else []
            p += [f'<rect x="{x + 39}" y="{y + 58}" width="114" height="6" fill="#15803d"/>'] if k == 2 else []
        p += [text(x + 96, 412, a, size=20), text(x + 96, 440, b, size=20)]
    write("titles-first-then-details", "Three rounds to build a talk. 1 Titles: three slides with only a title, is the order right? 2 Layout and points: a few words for each idea. 3 Theme: one look for every slide", p)

    # 4. Which layout
    p = [text(320, 38, "Which layout do you need?", size=26, bold=True)]
    for k, (name, use, eg) in enumerate((("Title Slide", "The start of the talk", ""), ("Title and Content", "Points, a table or a chart", ""), ("Two Content", "Words beside a picture", ""), ("Title Only", "Your own diagram", ""))):
        x, y = 16 + (k % 2) * 312, 58 + (k // 2) * 206
        p += [box(x, y, 296, 192, (AMBER, BLUE, GREEN, ("#f3e8ff", "#7b3fa0"))[k], rx=12), slide(x + 58, y + 12, 180, LINE, 3), text(x + 148, y + 146, name, size=22, bold=True), text(x + 148, y + 176, use, size=20)]
        a, b = x + 58, y + 12
        if k == 0:
            p += [dashed(a + 24, b + 18, 132, 36), dashed(a + 40, b + 64, 100, 22)]
        else:
            p += [dashed(a + 12, b + 8, 156, 20)]
        if k == 1:
            p += [dashed(a + 12, b + 36, 156, 56), *bars(a + 22, b + 46, (90, 70, 100), 15)]
        if k == 2:
            p += [dashed(a + 12, b + 36, 74, 56), dashed(a + 94, b + 36, 74, 56), *bars(a + 20, b + 46, (54, 40, 50), 15), *flower(a + 131, b + 58, 0.5)]
        if k == 3:
            p += [q for j in range(3) for q in (box(a + 14 + j * 56, b + 48, 38, 28, BLUE, rx=5, sw=2), *([f'<path d="M{a + 54 + j * 56} {b + 62}h12" stroke="{LINE}" stroke-width="4"/>'] if j < 2 else []))]
    write("which-layout-do-you-need", "Four layouts and their jobs. Title Slide: the start of the talk. Title and Content: points, a table or a chart. Two Content: words beside a picture. Title Only: your own diagram", p)

    # 5. Picture, diagram or chart
    p = [text(320, 38, "Picture, diagram or chart?", size=26, bold=True)]
    for k, (q, t, a, col) in enumerate((("What does it look like?", "Picture", "The old tree by the lake", GREEN), ("What happens first?", "Diagram", "Meet, collect, sort", BLUE), ("Which is the most?", "Chart", "Bags from three places", AMBER))):
        y = 58 + k * 138
        p += [box(16, y, 608, 126, col, rx=12), text(40, y + 40, q, size=22, anchor="start"), text(40, y + 74, t, size=26, anchor="start", bold=True), text(40, y + 106, a, size=20, anchor="start"), f'<rect x="372" y="{y + 12}" width="236" height="102" rx="6" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>']
        if k == 0:
            p += [f'<path d="M490 {y + 60}V{y + 104}" stroke="#92400e" stroke-width="14"/>', *[f'<circle cx="{cx}" cy="{y + cy}" r="24" fill="#22c55e"/>' for cx, cy in ((490, 40), (466, 54), (514, 54))], f'<path d="M376 {y + 106}h228" stroke="#38bdf8" stroke-width="10"/>']
        if k == 1:
            p += [v for j, s in enumerate(("1", "2", "3")) for v in (box(388 + j * 78, y + 40, 48, 46, BLUE, rx=8), text(412 + j * 78, y + 71, s, size=24, bold=True), *([arrow(f"M{440 + j * 78} {y + 63}h20", width=4)] if j < 2 else []))]
        if k == 2:
            p += columns(420, y + 104, (44, 80, 34), 36, 16)
    write("picture-diagram-or-chart", "Three questions. What does it look like? Use a picture, such as the old tree by the lake. What happens first? Use a diagram, such as meet, collect, sort. Which is the most? Use a chart, such as bags from three places", p)

    # 6. Process diagram
    p = [text(320, 38, "A process diagram shows steps in order", size=25, bold=True)]
    for y, good in ((58, False), (264, True)):
        p += [box(16, y, 608, 196, GREEN if good else RED, rx=12), *tick(46, y + 32, good), text(76, y + 40, "One straight row with equal gaps" if good else "A crooked row with different gaps", size=22, anchor="start", bold=True)]
        for j, (s, x, dy) in enumerate((("Meet", 40, 0 if good else -12), ("Collect", 246, 0 if good else 24), ("Sort", 452 if good else 470, 0 if good else -4))):
            p += [box(x, y + 82 + dy, 146, 70, BLUE, rx=10), text(x + 73, y + 125 + dy, s, size=24, bold=True)]
        p += [arrow(f"M194 {y + 117}h38" if good else f"M192 {y + 104}l40 14", color="#b45309", width=7), arrow(f"M400 {y + 117}h38" if good else f"M404 {y + 134}l50 -14", color="#b45309", width=7)]
        p += [text(320 if good else 132, y + 182, "Easy to follow" if good else "Where do I look next?", size=20)]
    write("a-process-diagram", "Two diagrams with the same steps: Meet, Collect, Sort. The first is a crooked row with different gaps, so people ask where to look next. The second is one straight row with equal gaps, and it is easy to follow", p)

    # 7. Source
    p = [text(320, 38, "Where does the number come from?", size=26, bold=True), slide(80, 58, 480, LINE, 4), text(108, 102, "How many bags did we fill?", size=26, anchor="start", bold=True)]
    p += columns(150, 258, (66, 112, 53), 70, 60) + [v for k, (a, b, h) in enumerate((("5", "Path", 66), ("9", "Lake", 112), ("4", "Playground", 53))) for v in (text(185 + k * 130, 250 - h, a, size=22, bold=True), text(185 + k * 130, 280, b, size=20))]
    p += [text(108, 313, "Source: our own count, last spring", size=19, anchor="start"), f'<rect x="98" y="293" width="306" height="28" fill="none" stroke="{PP}" stroke-width="3"/>', arrow("M260 366V330", color=PP, width=5)]
    p += [box(16, 368, 608, 94, ("#fde8e1", PP), rx=12), text(320, 404, "Say who counted, and when.", size=23, bold=True), text(320, 438, "Then people can trust your chart.", size=21)]
    write("a-number-with-its-source", "A slide with a chart: path 5 bags, lake 9 bags, playground 4 bags. Under the chart are the words Source: our own count, last spring. Say who counted, and when. Then people can trust your chart", p)

    # 8. Last checklist
    p = [text(320, 38, "The last checklist", size=26, bold=True)]
    for x, t, col, items in ((16, "The slides", BLUE, ("Spelling is right", "Titles are different", "Pictures have alt text", "One theme", "Slide numbers")), (326, "The talk", GREEN, ("Short cues in the notes", "I practised out loud", "I got feedback", "It fits the time", "PDF saved last"))):
        p += [box(x, 58, 298, 330, col, rx=12), text(x + 149, 98, t, size=25, bold=True)]
        p += [v for k, s in enumerate(items) for v in (*tick(x + 32, 136 + k * 52, True, 15), text(x + 58, 143 + k * 52, s, size=20, anchor="start"))]
    p += [box(16, 404, 608, 60, AMBER, rx=12), text(320, 442, "Finish the slides first. Then practise.", size=22, bold=True)]
    write("the-last-checklist", "Two lists with ticks. The slides: spelling is right, titles are different, pictures have alt text, one theme, slide numbers. The talk: short cues in the notes, I practised out loud, I got feedback, it fits the time, PDF saved last. Finish the slides first, then practise", p)

    # 9. Backup copy
    p = [text(320, 38, "One file and its backup copy", size=26, bold=True), box(16, 60, 290, 250, BLUE, rx=12), box(334, 60, 290, 250, GREEN, rx=12), text(161, 98, "Your laptop", size=23, bold=True), text(479, 98, "A USB stick or OneDrive", size=21, bold=True)]
    p += [f'<rect x="76" y="118" width="170" height="108" rx="8" fill="#ffffff" stroke="{LINE}" stroke-width="5"/>', f'<path d="M52 240h218l-14-14H66z" fill="{LINE}"/>', f'<rect x="394" y="136" width="120" height="70" rx="8" fill="#ffffff" stroke="{LINE}" stroke-width="5"/>', f'<rect x="514" y="152" width="34" height="38" fill="#cbd5e1" stroke="{LINE}" stroke-width="4"/>']
    p += [f'<path d="M{x} {y}h30l14 14v40h-44z" fill="#fde8e1" stroke="{PP}" stroke-width="3"/>' for x, y in ((139, 144), (432, 144))] + [text(x, y, "P", size=26, bold=True, fill=PP) for x, y in ((161, 186), (454, 186))]
    p += [text(161, 286, "clean-up.pptx", size=22, bold=True), text(479, 286, "clean-up.pptx", size=22, bold=True), arrow("M262 176H380", color=PP, width=6)]
    p += [box(16, 328, 608, 132, AMBER, rx=12), text(320, 368, "Does the laptop break on the big day?", size=22, bold=True), text(320, 402, "Your talk is still safe in the other place.", size=21), text(320, 436, "Did you change the slides? Make a new copy.", size=21)]
    write("one-file-and-a-backup-copy", "The file clean-up.pptx is on your laptop, and a second copy is on a USB stick or in OneDrive. If the laptop breaks on the big day, your talk is still safe in the other place. If you change the slides, make a new copy", p)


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
if __name__ == "__main__":
    print("wrote", len(ALT), "diagrams to", OUT)
