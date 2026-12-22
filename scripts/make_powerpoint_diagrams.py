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


section_1()
if __name__ == "__main__":
    print("wrote", len(ALT), "diagrams to", OUT)
