"""Draws the SVG diagrams for Word Basic into images/word-course/.

Run:  python3 scripts/make_word_diagrams.py
Same look as the other course diagrams (scripts/make_html_diagrams.py): white background, Arial text, thick lines, 640 x 480,
text 17px or larger. Pictures of Word are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, GREEN, AMBER, RED, GREY, svg, text, box, arrow  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "word-course"
OUT.mkdir(parents=True, exist_ok=True)
WD = "#185abd"          # Word blue
PAPER = ("#ffffff", "#475569")
ALT = {}                # file name without .svg -> alt text (also the <title>), used by the section and notes scripts


def write(name, alt, parts, h=480, w=640):
    ALT[name] = alt
    (OUT / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")


def page(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>'


def lines(x, y, rows, size=20, gap=30, **kw):
    return [text(x, y + k * gap, s, size=size, anchor="start", **kw) for k, s in enumerate(rows)]


def cursor(x, y, h=26, col="#dc2626"):
    return f'<rect x="{x}" y="{y - h + 5}" width="4" height="{h}" fill="{col}"/>'


def key(x, y, s, w=60, h=46, size=20, col=("#f1f5f9", "#475569")):
    return [f'<rect x="{x}" y="{y + 4}" width="{w}" height="{h}" rx="8" fill="{col[1]}"/>', box(x, y, w, h, col, rx=8, sw=2), text(x + w / 2, y + h / 2 + 7, s, size=size, bold=True)]


def section_1():
    # Course page picture
    write("section-1-meet-word", "A page in a Word window with a few lines of text, a red cursor after the last word, and a status bar that shows the word count", [
        f'<rect x="40" y="24" width="400" height="292" rx="10" fill="#e2e8f0" stroke="{LINE}" stroke-width="3"/>',
        f'<path d="M40 60V34a10 10 0 0 1 10-10h380a10 10 0 0 1 10 10v26z" fill="{WD}"/>', text(60, 50, "Document1 - Word", size=19, anchor="start", fill="#ffffff", bold=True),
        page(92, 82, 296, 186), *lines(114, 122, ["Dear Mr Okoro,", "Thank you for", "helping me."], size=24, gap=38), cursor(242, 198, 30),
        text(60, 300, "Page 1 of 1", size=18, anchor="start"), text(420, 300, "8 words", size=18, anchor="end")], h=340, w=480)

    # 1. Handwritten page or Word page
    write("handwritten-vs-word", "Two versions of the same note. On paper, a wrong word is crossed out and the right word is squeezed in above it. In Word, the wrong word has been changed and the page looks clean", [
        text(320, 40, "Changing one word", size=26, bold=True), text(166, 78, "On paper", size=22, bold=True, fill=AMBER[1]), text(476, 78, "In Word", size=22, bold=True, fill=WD),
        f'<rect x="30" y="92" width="272" height="270" rx="4" fill="#fffbeb" stroke="{AMBER[1]}" stroke-width="3"/>',
        *[f'<path d="M46 {158 + k * 44}H286" stroke="#fcd34d" stroke-width="2"/>' for k in range(5)],
        *lines(50, 150, ["The trip is on", "Monday."], size=24, gap=88, italic=True), '<path d="M46 232L146 224M46 224L146 234" stroke="#b91c1c" stroke-width="4"/>',
        text(152, 212, "Friday", size=24, anchor="start", italic=True, fill="#b91c1c"), text(50, 326, "Bring lunch.", size=24, anchor="start", italic=True),
        page(340, 92, 272, 270), *lines(364, 150, ["The trip is on", "Friday."], size=24, gap=44), text(364, 246, "Bring lunch.", size=24, anchor="start"), cursor(440, 194, 30),
        text(166, 392, "You cross it out", size=20), text(476, 392, "You just type over it", size=20),
        box(60, 412, 520, 50, GREEN, rx=10), text(320, 444, "A word processor keeps the page tidy", size=21, bold=True)])

    # 2. The Word window
    W = 420
    p = [text(320, 32, "The Word window", size=26, bold=True), f'<rect x="16" y="48" width="{W}" height="420" rx="8" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>',
         f'<path d="M16 80V56a8 8 0 0 1 8-8h{W - 16}a8 8 0 0 1 8 8v24z" fill="{WD}"/>', text(16 + W / 2, 70, "Document1 - Word", size=17, fill="#ffffff", bold=True),
         f'<rect x="17" y="80" width="{W - 2}" height="80" fill="#f8fafc"/>']
    tx = 24
    for name in ("File", "Home", "Insert", "Layout", "View"):
        w = len(name) * 10 + 16
        p.append(text(tx + w / 2, 102, name, size=17, bold=name == "Home"))
        if name == "Home":
            p.append(f'<path d="M{tx + 6} 108H{tx + w - 6}" stroke="{WD}" stroke-width="3"/>')
        tx += w + 6
    p += [f'<rect x="{28 + k * 50}" y="116" width="38" height="34" rx="4" fill="#cbd5e1"/>' for k in range(8)]
    p += [page(76, 178, 300, 240), *lines(100, 220, ["The swimming club", "meets on Fridays."], size=21, gap=32), cursor(270, 252),
          f'<rect x="17" y="434" width="{W - 2}" height="33" fill="#f8fafc"/>', text(30, 457, "Page 1 of 1", size=17, anchor="start"), text(150, 457, "6 words", size=17, anchor="start")]
    for y, s, col, d in [(120, "Ribbon", AMBER, "M464 114H432"), (228, "Cursor", RED, "M464 224C400 214 330 218 284 236"), (330, "Page", BLUE, "M464 324H384"), (450, "Status bar", GREEN, "M464 446H224")]:
        p += [box(468, y - 24, 156, 38, col, rx=8, sw=2), text(546, y + 2, s, size=20, bold=True), arrow(d, width=3)]
    write("word-window", "A drawing of the Word window with labels: the ribbon with tabs and buttons across the top, the white page, the cursor after the last word, and the status bar at the bottom that shows Page 1 of 1 and 6 words", p)

    # 3. Word wrap
    write("word-wrap", "The same sentence on a wide page and on a narrow page. On the wide page it fills two lines. On the narrow page the words move down by themselves and fill four lines", [
        text(320, 40, "Word wrap", size=26, bold=True), text(190, 82, "Wide page", size=21, bold=True), page(30, 96, 320, 250), *lines(52, 142, ["The fair opens at ten and", "there is free juice."], size=23, gap=38),
        text(505, 82, "Narrow page", size=21, bold=True), page(410, 96, 190, 250), *lines(432, 142, ["The fair", "opens at ten", "and there is", "free juice."], size=23, gap=38),
        arrow("M358 220H400", color=WD), box(50, 370, 540, 84, BLUE, rx=10), text(320, 404, "The words move by themselves.", size=22, bold=True), text(320, 436, "Nobody pressed Enter.", size=21)])

    # 4. Enter starts a paragraph
    ent = lambda x, y: [f'<rect x="{x}" y="{y - 18}" width="58" height="26" rx="5" fill="{RED[0]}" stroke="{RED[1]}" stroke-width="2"/>', text(x + 29, y + 1, "Enter", size=17, bold=True, fill=RED[1])]
    good = lambda x, y: [f'<rect x="{x}" y="{y - 18}" width="58" height="26" rx="5" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="2"/>', text(x + 29, y + 1, "Enter", size=17, bold=True, fill=GREEN[1])]
    write("enter-starts-a-paragraph", "Two pages. On the wrong page, Enter was pressed at the end of every line. On the right page, Enter was pressed once, at the end of the first paragraph, to start a second paragraph", [
        text(320, 40, "When to press Enter", size=26, bold=True), text(166, 80, "Wrong: every line", size=21, bold=True, fill=RED[1]), text(478, 80, "Right: new paragraph", size=21, bold=True, fill=GREEN[1]),
        page(24, 94, 284, 290), *lines(40, 136, ["We are growing", "beans in pots", "by the window."], size=21, gap=40), *ent(198, 136), *ent(180, 176), *ent(192, 216),
        *lines(40, 276, ["They need water", "every day."], size=21, gap=40), *ent(206, 276), *ent(146, 316),
        page(336, 94, 284, 290), *lines(352, 136, ["We are growing", "beans in pots by", "the window."], size=21, gap=32), *good(474, 200),
        *lines(352, 254, ["They need water", "every day."], size=21, gap=32),
        box(60, 402, 520, 58, GREEN, rx=10), text(320, 438, "One Enter at the end of each paragraph", size=21, bold=True)])

    # 5. Moving the cursor
    p = [text(320, 40, "Keys that move the cursor", size=26, bold=True)]
    p += key(74, 72, "\u2191") + key(10 + 0, 124, "\u2190") + key(74, 124, "\u2193") + key(138, 124, "\u2192")
    p += [text(230, 122, "One letter left or right,", size=21, anchor="start"), text(230, 150, "one line up or down", size=21, anchor="start"), '<path d="M10 196H630" stroke="#cbd5e1" stroke-width="2"/>']
    p += key(10, 214, "Home", w=84) + key(114, 214, "End", w=84) + [text(230, 244, "Start or end of the line", size=21, anchor="start"), '<path d="M10 280H630" stroke="#cbd5e1" stroke-width="2"/>']
    p += key(10, 298, "Ctrl", w=70) + [text(92, 329, "+", size=22, bold=True)] + key(106, 298, "Home", w=84) + [text(230, 328, "Start of the document", size=21, anchor="start"), '<path d="M10 364H630" stroke="#cbd5e1" stroke-width="2"/>']
    p += key(10, 382, "Ctrl", w=70) + [text(92, 413, "+", size=22, bold=True)] + key(106, 382, "End", w=84) + [text(230, 412, "End of the document", size=21, anchor="start"), text(320, 462, "Or click with the mouse where you want the cursor", size=20, fill=LINE)]
    write("moving-the-cursor", "Keys that move the cursor. The arrow keys move one letter or one line. Home and End go to the start and end of the line. Ctrl and Home go to the start of the document. Ctrl and End go to the end of the document", p)

    # 6. Backspace and Delete
    def word(x, y, s, cur, hit, col):
        out = []
        for k, c in enumerate(s):
            cx = x + k * 44
            out += [box(cx, y, 40, 50, col if k == hit else PAPER, rx=6, sw=3 if k == hit else 2), text(cx + 20, y + 35, c, size=28, bold=True)]
        return out + [f'<rect x="{x + cur * 44 - 4}" y="{y - 10}" width="4" height="70" fill="#dc2626"/>']
    p = [text(320, 40, "Which letter goes?", size=26, bold=True), text(320, 74, "The red line is the cursor", size=20, fill="#b91c1c")]
    p += word(188, 112, "plaant", 3, 2, AMBER) + key(20, 112, "Backspace", w=130, h=50) + [text(478, 134, "The letter", size=20, anchor="start"), text(478, 160, "before it", size=20, anchor="start", bold=True), arrow("M298 212V182", color=AMBER[1]), text(298, 238, "goes", size=20, bold=True, fill=AMBER[1])]
    p += ['<path d="M20 256H620" stroke="#cbd5e1" stroke-width="2"/>']
    p += word(188, 290, "plaant", 3, 3, BLUE) + key(20, 290, "Delete", w=130, h=50) + [text(478, 312, "The letter", size=20, anchor="start"), text(478, 338, "after it", size=20, anchor="start", bold=True), arrow("M340 390V360", color=BLUE[1]), text(340, 414, "goes", size=20, bold=True, fill=BLUE[1])]
    p += [text(320, 458, "Both ways you get: plant", size=22, bold=True)]
    write("backspace-and-delete", "The word plaant with the cursor in the middle, between the two letters a. Backspace removes the a before the cursor. Delete removes the a after the cursor. Both ways the word becomes plant", p)

    # 7. Undo and Redo
    p = [text(320, 40, "Undo steps back, Redo steps forward", size=25, bold=True)]
    for x, rows, n in [(20, ["Milk"], "Step 1"), (235, ["Milk", "Eggs"], "Step 2"), (450, ["Milk", "Eggs", "Rice"], "Step 3")]:
        p += [text(x + 85, 146, n, size=20, bold=True), page(x, 158, 170, 160), *lines(x + 24, 200, rows, size=24, gap=40)]
    p += [arrow("M530 116C480 78 370 78 330 112", color=AMBER[1]), arrow("M310 116C260 78 150 78 110 112", color=AMBER[1]), text(320, 82, "Undo", size=20, bold=True, fill=AMBER[1]),
          arrow("M110 332C150 372 260 372 310 336", color=WD), arrow("M330 332C370 372 480 372 530 336", color=WD), text(320, 382, "Redo", size=20, bold=True, fill=WD)]
    p += key(50, 404, "Ctrl + Z", w=120, h=50, col=AMBER) + [text(186, 436, "Undo", size=22, anchor="start", bold=True)] + key(360, 404, "Ctrl + Y", w=120, h=50, col=BLUE) + [text(496, 436, "Redo", size=22, anchor="start", bold=True)]
    write("undo-and-redo", "Three steps of a shopping list: Milk, then Eggs added, then Rice added. Undo, Ctrl and Z, goes back one step at a time. Redo, Ctrl and Y, goes forward again", p)

    # 8. File name and folder
    fold = lambda x, y, s, col=AMBER: [f'<path d="M{x} {y + 8}h22l8 8h30v32H{x}z" fill="{col[0]}" stroke="{col[1]}" stroke-width="3" stroke-linejoin="round"/>', text(x + 74, y + 40, s, size=22, anchor="start", bold=True)]
    p = [text(320, 40, "Where is my file?", size=26, bold=True), *fold(40, 66, "Documents"), f'<path d="M66 120V288H100M66 182H100" fill="none" stroke="{LINE}" stroke-width="3"/>', *fold(110, 150, "School"), *fold(110, 256, "Home"),
         f'<path d="M136 204V234H176" fill="none" stroke="{LINE}" stroke-width="3"/>', box(184, 212, 28, 36, ("#ffffff", WD), rx=3), text(224, 238, "volcano-report.docx", size=21, anchor="start", bold=True, fill=WD),
         box(40, 336, 560, 120, BLUE, rx=10), text(228, 388, "volcano-report", size=30, bold=True, fill=WD), text(434, 388, ".docx", size=30, bold=True, fill=AMBER[1]),
         f'<path d="M118 400H338" stroke="{WD}" stroke-width="3"/>', f'<path d="M392 400H476" stroke="{AMBER[1]}" stroke-width="3"/>', text(228, 432, "says what is in it", size=20), text(434, 432, "a Word file", size=20)]
    write("file-name-and-folder", "A Documents folder with two folders inside it, School and Home. The file volcano-report.docx is in the School folder. The name volcano-report says what is in the file, and the ending .docx shows it is a Word file", p)

    # 9. AutoSave
    p = [text(320, 40, "Who saves your changes?", size=26, bold=True), text(166, 82, "File on this computer", size=21, bold=True), text(478, 82, "File in OneDrive", size=21, bold=True, fill=WD),
         box(66, 104, 200, 130, ("#f1f5f9", LINE), rx=8), box(138, 128, 56, 72, ("#ffffff", WD), rx=4), '<path d="M40 246H292" stroke="#475569" stroke-width="10" stroke-linecap="round"/>',
         f'<path d="M398 214a40 40 0 0 1 4-80a58 58 0 0 1 108-14a48 48 0 0 1 50 94z" fill="{BLUE[0]}" stroke="{WD}" stroke-width="3"/>', box(450, 138, 48, 62, ("#ffffff", WD), rx=4),
         text(166, 294, "You save", size=24, bold=True), *key(96, 312, "Ctrl + S", w=140, h=50, col=AMBER), text(478, 294, "AutoSave is on", size=24, bold=True),
         text(478, 332, "Word saves for you", size=20), text(478, 358, "every few seconds", size=20), '<path d="M322 70V384" stroke="#cbd5e1" stroke-width="2"/>',
         box(50, 400, 540, 58, GREEN, rx=10), text(320, 436, "Not sure? Press Ctrl + S. It never hurts.", size=21, bold=True)]
    write("autosave", "Two ways a file is saved. For a file on this computer, you save your changes with Ctrl and S. For a file in OneDrive, AutoSave is on and Word saves for you every few seconds", p)


def section_2():
    hi = lambda x, y, w, h=30, col="#a9c8f5": f'<rect x="{x}" y="{y - h + 8}" width="{w}" height="{h}" fill="{col}"/>'
    bad = lambda x, y, w: f'<path d="M{x} {y + 7}' + "".join(f"q3 -6 6 0t6 0" for _ in range(int(w // 12))) + '" fill="none" stroke="#d11a1a" stroke-width="2.5"/>'
    web = lambda x, y, s, size=23: f'<text x="{x}" y="{y}" font-size="{size}" font-family="Georgia, serif" fill="#1d4ed8" xml:space="preserve">{s}</text>'

    # Course page picture
    write("section-2-selecting-and-editing", "A page with one word selected in blue, and three buttons beside it: Cut, Copy and Paste", [
        page(30, 24, 280, 292), *lines(54, 74, ["Dear parents,"], size=24), hi(52, 122, 71, 34), *lines(54, 122, ["Green Lake is"], size=24), *lines(54, 164, ["an hour away", "by bus. Bring", "a warm jacket."], size=24, gap=42),
        *[p for k, s in enumerate(("Cut", "Copy", "Paste")) for p in key(336, 52 + k * 86, s, w=116, h=56, size=24, col=(BLUE, GREEN, AMBER)[k])]], h=340, w=480)

    # 1. Selecting with the mouse
    p = [text(320, 40, "Selecting with the mouse", size=26, bold=True)]
    for y, how, what, bars in [(64, "Double-click a word", "one word", [(72, 0, 43)]), (198, "Click left of a line", "one line", [(24, 0, 226)]), (332, "Click 3 times", "one paragraph", [(24, 0, 226), (24, 1, 142)])]:
        p += [page(12, y, 296, 116), *[hi(x, y + 48 + r * 38, w, 32) for x, r, w in bars], *lines(26, y + 48, ["The bus is late again", "this morning."], size=24, gap=38),
              text(330, y + 50, how, size=23, anchor="start", bold=True), text(330, y + 82, "selects " + what, size=21, anchor="start")]
    write("ways-to-select", "Three ways to select with the mouse. Double-click a word to select one word. Click to the left of a line to select that line. Click three times in a paragraph to select all of it. Selected text is shown in blue", p)

    # 2. Cut or copy
    p = [text(320, 40, "Cut moves it. Copy repeats it.", size=26, bold=True), text(166, 82, "Cut, then paste", size=22, bold=True, fill=BLUE[1]), text(478, 82, "Copy, then paste", size=22, bold=True, fill=GREEN[1]), '<path d="M322 66V450" stroke="#cbd5e1" stroke-width="2"/>']
    for x, col, after in ((30, BLUE, ["Socks", "Shoes"]), (342, GREEN, ["Shoes", "Socks", "Shoes"])):
        p += [page(x, 98, 272, 126), hi(x + 24, 142, 74, 32), *lines(x + 24, 142, ["Shoes", "Socks"], size=26, gap=48), text(x + 252, 142, "before", size=19, anchor="end"),
              arrow(f"M{x + 136} 234V268", color=col[1]), page(x, 278, 272, 172), *lines(x + 24, 322, after, size=26, gap=48), text(x + 252, 322, "after", size=19, anchor="end")]
    write("cut-or-copy", "Two lists that start with Shoes and then Socks. Cutting Shoes and pasting it below Socks gives Socks, Shoes. Copying Shoes and pasting it below Socks gives Shoes, Socks, Shoes", p)

    # 3. The clipboard
    p = [text(320, 40, "The clipboard keeps your text", size=26, bold=True), page(14, 100, 176, 210), hi(32, 150, 104, 32), *lines(34, 150, ["Meet at 9", "by the gate"], size=24, gap=46),
         arrow("M198 200H242", color=WD), text(220, 176, "Copy", size=20, bold=True, fill=WD), box(254, 116, 136, 190, AMBER, rx=10), box(292, 98, 60, 34, GREY, rx=6), box(268, 146, 108, 142, PAPER, rx=4, sw=2),
         *lines(280, 206, ["Meet", "at 9"], size=26, gap=38), arrow("M398 200H440", color=WD), text(420, 176, "Paste", size=20, bold=True, fill=WD), page(450, 100, 176, 210), *lines(470, 150, ["Hi Tom!", "Meet at 9"], size=24, gap=46), cursor(580, 196),
         text(102, 342, "Select it", size=21, bold=True), text(322, 342, "The clipboard", size=21, bold=True), text(538, 342, "Paste it", size=21, bold=True),
         box(40, 372, 560, 84, BLUE, rx=10), text(320, 406, "You can paste the same text many times.", size=22, bold=True), text(320, 438, "Copy or cut again, and Paste gives you the new text.", size=20)]
    write("the-clipboard", "Text is selected on one page and copied to the clipboard. From the clipboard it is pasted on another page. You can paste the same text many times, until you copy or cut something else", p)

    # 4. Paste with the look or without it
    p = [text(320, 40, "Two ways to paste", size=26, bold=True), box(120, 60, 400, 92, ("#ffffff", LINE), rx=8), f'<path d="M121 90V68a7 7 0 0 1 7-7h384a7 7 0 0 1 7 7v22z" fill="#e2e8f0"/>', text(136, 82, "A web page", size=17, anchor="start", bold=True),
         '<rect x="138" y="104" width="306" height="36" fill="#fef9c3"/>', web(144, 130, "Red pandas eat bamboo.", 26),
         arrow("M220 160L170 196"), arrow("M420 160L470 196")]
    for x, head, col, sub in ((20, "Paste", RED, "The old look comes too"), (334, "Keep Text Only", GREEN, "Only the words come")):
        p += [text(x + 143, 222, head, size=23, bold=True, fill=col[1]), page(x, 236, 286, 150), *lines(x + 18, 276, ["My notes"], size=23), text(x + 143, 420, sub, size=21, bold=True)]
    p += ['<rect x="34" y="296" width="262" height="34" fill="#fef9c3"/>', web(38, 320, "Red pandas eat bamboo."), *lines(352, 320, ["Red pandas eat bamboo."], size=22), text(320, 458, "Ctrl + V pastes with the look. Ctrl + Shift + V keeps text only.", size=20)]
    write("paste-or-text-only", "Blue text on a yellow background is copied from a web page. Pasted the normal way, it keeps its old look and does not match the notes. With Keep Text Only, the words match the rest of the notes", p)

    # 5. Marks on a page
    dot = lambda x, y: f'<circle cx="{x}" cy="{y - 7}" r="3.2" fill="{WD}"/>'
    p = [text(320, 40, "What the marks mean", size=26, bold=True), page(30, 66, 580, 218)]
    mono = lambda x, y, s: f'<text x="{x}" y="{y}" font-size="28" font-family="DejaVu Sans Mono, Consolas, monospace" fill="{INK}" xml:space="preserve" textLength="{len(s) * 17}">{s}</text>'
    for y, s in ((120, "Lost dog"), (168, ""), (216, "He has  one brown ear."), (264, "Call Ana.")):
        p += ([mono(56, y, s)] if s else []) + [dot(56 + k * 17 + 8.5, y) for k, c in enumerate(s) if c == " "] + [text(56 + len(s) * 17 + 14, y, "\u00b6", size=28, bold=True, fill=WD)]
    p += [f'<rect x="{56 + 6 * 17 - 3}" y="188" width="40" height="38" rx="6" fill="none" stroke="#b91c1c" stroke-width="3"/>', '<rect x="50" y="140" width="38" height="38" rx="6" fill="none" stroke="#b91c1c" stroke-width="3"/>',
          text(480, 172, "extra empty line", size=20, bold=True, fill=RED[1]), arrow("M390 164H96", color=RED[1], width=2), text(524, 256, "two spaces", size=20, bold=True, fill=RED[1]), arrow("M464 250C380 250 260 252 186 230", color=RED[1], width=2),
          f'<circle cx="86" cy="330" r="6" fill="{WD}"/>', text(120, 338, "a space", size=23, anchor="start"), text(86, 384, "\u00b6", size=32, bold=True, fill=WD), text(120, 382, "the end of a paragraph", size=23, anchor="start"),
          text(66, 426, "\u2192", size=32, bold=True, fill=WD, anchor="start"), text(120, 426, "a tab", size=23, anchor="start"), box(396, 316, 210, 110, GREEN, rx=10), text(501, 362, "The marks", size=22, bold=True), text(501, 394, "do not print", size=22, bold=True)]
    write("marks-on-a-page", "A page with the marks showing. A dot is a space, the paragraph sign is the end of a paragraph and an arrow is a tab. The marks show an empty line that is not needed and two spaces between two words", p)

    # 6. Find and Replace
    p = [text(320, 40, "Find and Replace", size=26, bold=True), box(30, 62, 580, 178, ("#f8fafc", LINE), rx=8)]
    for y, lab, val in ((78, "Find what", "Tuesday"), (132, "Replace with", "Friday")):
        p += [text(50, y + 30, lab, size=21, anchor="start", bold=True), box(200, y, 384, 42, PAPER, rx=4, sw=2), text(214, y + 29, val, size=22, anchor="start")]
    for x, s, w in ((50, "Find Next", 150), (216, "Replace", 130), (362, "Replace All", 160)):
        p += [box(x, 188, w, 40, BLUE, rx=6, sw=2), text(x + w / 2, 215, s, size=20, bold=True)]
    p += [page(30, 262, 266, 122), hi(135, 304, 88, 32, "#ffe08a"), hi(48, 350, 88, 32, "#ffe08a"), *lines(50, 304, ["Art club: Tuesday", "Tuesday is busy."], size=22, gap=46),
          arrow("M304 322H336", color=WD), page(346, 262, 266, 122), *lines(366, 304, ["Art club: Friday", "Friday is busy."], size=22, gap=46),
          box(60, 404, 520, 56, GREEN, rx=10), text(320, 440, "One change is made in every place", size=22, bold=True)]
    write("find-and-replace", "The Find and Replace box with Tuesday in Find what and Friday in Replace with, and the buttons Find Next, Replace and Replace All. Below it, both places that said Tuesday now say Friday", p)

    # 7. Whole words and Match case
    p = [text(320, 40, "Find the right words only", size=26, bold=True)]
    for y, find_, tick, yes, no in ((62, "art", "Find whole words only", "art", "party"), (266, "May", "Match case", "May", "may")):
        p += [box(20, y, 600, 186, ("#f8fafc", LINE), rx=10, sw=2), text(44, y + 40, "Find:", size=22, anchor="start"), text(104, y + 40, find_, size=22, anchor="start", bold=True), box(330, y + 18, 28, 28, PAPER, rx=4), f'<path d="M335 {y + 32}l7 8 12-16" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>',
              text(370, y + 40, tick, size=21, anchor="start", bold=True), box(60, y + 72, 220, 90, GREEN, rx=8), text(170, y + 110, yes, size=30, bold=True), text(170, y + 146, "found", size=20), box(360, y + 72, 220, 90, GREY, rx=8), text(470, y + 110, no, size=30, bold=True), text(470, y + 146, "left alone", size=20)]
    write("whole-words-and-match-case", "Two examples. With Find whole words only ticked, a search for art finds art and leaves party alone. With Match case ticked, a search for May finds May with a capital letter and leaves may alone", p)

    # 8. Spelling marks
    p = [text(320, 40, "Lines under your words", size=26, bold=True), page(30, 64, 580, 84), *lines(56, 116, ["Please bring a warm jaket."], size=28), bad(319, 116, 60), arrow("M349 156V184", color=RED[1]),
         box(214, 192, 240, 120, PAPER, rx=6, sw=2), hi(222, 226, 224, 38, "#dbeafe"), text(236, 226, "jacket", size=22, anchor="start", bold=True), text(236, 262, "jackets", size=22, anchor="start"), text(236, 298, "Ignore", size=22, anchor="start"),
         text(108, 240, "Right-click", size=21, bold=True), text(108, 268, "the word", size=21), text(544, 240, "Pick the", size=21, bold=True), text(544, 268, "right one", size=21, bold=True),
         text(150, 368, "jaket", size=28, anchor="end"), bad(91, 368, 60), text(190, 368, "red wavy line: check the spelling", size=22, anchor="start"),
         text(150, 428, "dogs is", size=28, anchor="end"), '<path d="M61 437H150M61 442H150" stroke="#185abd" stroke-width="2"/>', text(190, 428, "blue double line: check the grammar", size=22, anchor="start")]
    write("spelling-marks", "The word jaket has a wavy red line under it. Right-click the word to see suggestions such as jacket, and pick the right one. A blue double line, as under the words dogs is, means check the grammar", p)

    # 9. What the checker can miss
    p = [text(320, 40, "Real words in the wrong place", size=26, bold=True), text(166, 84, "What it says", size=21, bold=True, fill=RED[1]), text(478, 84, "What it should say", size=21, bold=True, fill=GREEN[1])]
    for k, (a, w1, b, w2) in enumerate([("a letter ", "form", "Ana", "from"), ("swim in the ", "see", "", "sea"), ("it is ", "to", "hot", "too")]):
        y = 100 + k * 92
        p += [box(24, y, 284, 76, RED, rx=8, sw=2), box(336, y, 284, 76, GREEN, rx=8, sw=2)]
        for x, w, col in ((42, w1, RED[1]), (354, w2, GREEN[1])):
            p.append(f'<text x="{x}" y="{y + 47}" font-size="25" fill="{INK}" xml:space="preserve">{a}<tspan font-weight="700" fill="{col}">{w}</tspan>{" " + b if b else ""}</text>')
    p += [box(40, 388, 560, 72, BLUE, rx=10), text(320, 418, "There may be no red line, because", size=21), text(320, 446, "form, see and to are all real words.", size=21, bold=True)]
    write("what-the-checker-misses", "Three mistakes a spelling checker can miss: a letter form Ana should say from, swim in the see should say sea, and it is to hot should say too. All the wrong words are real words", p)


def section_3():
    word = lambda x, y, s, size=34, font="Arial, Helvetica, sans-serif", fill=INK, extra="", anchor="start": f'<text x="{x}" y="{y}" font-size="{size}" font-family="{font}" fill="{fill}" text-anchor="{anchor}" {extra} xml:space="preserve">{s}</text>'
    serif, comic = "Georgia, 'Times New Roman', serif", "'Comic Sans MS', 'Comic Neue', cursive"
    rule = lambda y: f'<path d="M24 {y}H616" stroke="#cbd5e1" stroke-width="2"/>'

    # Course page picture
    write("section-3-making-text-look-good", "A club notice on a page: a big bold dark blue title, a line with a yellow highlight and a line in italics, beside buttons for bold, italic, underline and font colour", [
        page(30, 24, 306, 292), word(54, 84, "Art Club", 44, fill="#002060", extra='font-weight="700"'), '<rect x="50" y="112" width="196" height="36" fill="#ffff00"/>', word(54, 139, "Friday at 3 pm", 27),
        word(54, 194, "Bring an old shirt.", 25), word(54, 240, "We will paint", 25), word(54, 282, "Sunset at Sea.", 25, extra='font-style="italic"'),
        *key(360, 30, "B", w=90, h=56, size=30), *[f'<rect x="360" y="{y}" width="90" height="56" rx="8" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>' for y in (102, 174, 246)],
        word(405, 141, "I", 32, serif, extra='font-style="italic"', anchor="middle"), word(405, 212, "U", 30, extra='text-decoration="underline"', anchor="middle"), word(405, 278, "A", 30, extra='font-weight="700"', anchor="middle"), '<rect x="388" y="284" width="34" height="8" fill="#c00000"/>'], h=340, w=480)

    # 1. Bold, italic, underline
    p = [text(320, 40, "Three ways to change a word", size=26, bold=True)]
    for y, k, s, extra, what in ((66, "Ctrl + B", "Bold", 'font-weight="700"', "thicker and darker"), (200, "Ctrl + I", "Italic", 'font-style="italic"', "leans to the right"), (334, "Ctrl + U", "Underline", 'text-decoration="underline"', "a line under it")):
        p += [*key(24, y + 34, k, w=130, h=54, size=22, col=BLUE), page(182, y, 214, 118), word(289, y + 72, s, 38, extra=extra, anchor="middle"), text(420, y + 68, what, size=22, anchor="start")]
    write("bold-italic-underline", "Ctrl and B makes a word bold, so it is thicker and darker. Ctrl and I makes it italic, so it leans to the right. Ctrl and U underlines it, so it has a line under it", p)

    # 2. The same words in three fonts (only fonts that nearly every device has, or can copy closely)
    p = [text(320, 40, "Same words, different fonts", size=26, bold=True)]
    for k, (name, fam) in enumerate((("Arial", "Arial, Helvetica, sans-serif"), ("Times New Roman", "'Times New Roman', Times, serif"), ("Courier New", "'Courier New', Courier, monospace"))):
        p += [page(24, 62 + k * 114, 592, 102), word(210, 128 + k * 114, "Good day", 50, fam, anchor="middle"), text(586, 122 + k * 114, name, size=22, fill=LINE, bold=True, anchor="end")]
    p += [box(60, 412, 520, 50, BLUE, rx=10), text(320, 444, "A font is the design of the letters", size=22, bold=True)]
    write("same-words-different-fonts", "The words Good day in three fonts: Arial, Times New Roman and Courier New. The letters have a different design in each one", p)

    # 3. Sizes in points
    p = [text(320, 40, "Font size is measured in points (pt)", size=25, bold=True), page(24, 62, 592, 300)]
    for y, n in ((104, 12), (148, 18), (206, 24), (282, 36)):
        p += [word(150, y, "Hello", round(n * 1.9, 1)), text(126, y, f"{n} pt", size=21, anchor="end", bold=True, fill=WD)]
    p += [text(330, 104, "main text", size=21, anchor="start"), text(330, 206, "a title", size=21, anchor="start"), text(330, 282, "a poster title", size=21, anchor="start"), text(320, 342, "Real sizes are smaller than in this picture", size=18, fill=LINE),
          box(40, 384, 560, 74, GREEN, rx=10), text(320, 414, "A bigger number means bigger letters.", size=22, bold=True), text(320, 444, "72 points is 1 inch (about 2.5 cm).", size=20)]
    write("sizes-in-points", "The word Hello at 12, 18, 24 and 36 points. 12 points suits main text, 24 a title and 36 a poster title. A bigger number means bigger letters, and 72 points is one inch", p)

    # 4. Font colour or highlight
    p = [text(320, 40, "Colour the letters, or colour behind them", size=25, bold=True), text(166, 84, "Font colour", size=22, bold=True), text(478, 84, "Highlight", size=22, bold=True)]
    p += [page(24, 100, 284, 160), page(336, 100, 284, 160), '<rect x="396" y="146" width="164" height="58" fill="#ffff00"/>', word(166, 192, "Today", 54, fill="#c00000", anchor="middle"), word(478, 192, "Today", 54, anchor="middle"),
          text(166, 296, "The letters change colour", size=20), text(478, 296, "The background changes", size=20), rule(322),
          text(46, 362, "To remove a highlight, choose", size=21, anchor="start"), box(366, 336, 170, 42, PAPER, rx=6, sw=2), '<rect x="378" y="346" width="22" height="22" fill="#ffffff" stroke="#475569" stroke-width="2"/>', text(412, 364, "No Color", size=21, anchor="start", bold=True),
          box(40, 396, 560, 64, AMBER, rx=10), text(320, 435, "You can use both on the same word", size=21, bold=True)]
    write("colour-or-highlight", "The word Today twice. With a font colour the letters are red. With a highlight the letters stay black and the background is yellow. To remove a highlight, choose No Color", p)

    # 5. Change Case
    p = [text(320, 40, "Change Case", size=26, bold=True), box(150, 58, 340, 54, RED, rx=8), text(320, 94, "mY BLUE BAG IS LOST.", size=25, bold=True), arrow("M320 118V142")]
    for k, (name, s) in enumerate((("Sentence case.", "My blue bag is lost."), ("lowercase", "my blue bag is lost."), ("UPPERCASE", "MY BLUE BAG IS LOST."), ("Capitalize Each Word", "My Blue Bag Is Lost."))):
        y = 150 + k * 62
        p += [box(24, y, 268, 52, BLUE, rx=8, sw=2), text(158, y + 34, name, size=22, bold=True), box(306, y, 310, 52, PAPER, rx=8, sw=2), text(322, y + 34, s, size=23, anchor="start")]
    p += [text(320, 434, "You do not need to type the words again.", size=21, bold=True), text(320, 462, "Shift + F3 goes from one kind to the next.", size=20)]
    write("change-case", "A sentence typed with Caps Lock on: mY BLUE BAG IS LOST. Change Case can turn it into sentence case, lowercase, uppercase or a capital letter for each word, without typing it again", p)

    # 6. Superscript and subscript
    line = lambda y, x1, x2: f'<path d="M{x1} {y}H{x2}" stroke="{WD}" stroke-width="2" stroke-dasharray="7 6"/>'
    p = [text(320, 40, "Above the line, below the line", size=26, bold=True), text(166, 84, "Superscript", size=23, bold=True, fill=GREEN[1]), text(478, 84, "Subscript", size=23, bold=True, fill=BLUE[1]), page(24, 100, 284, 210), page(336, 100, 284, 210),
         line(236, 40, 292), line(236, 352, 604), word(84, 236, "10", 92), word(188, 190, "2", 54, fill=GREEN[1], extra='font-weight="700"'), word(382, 236, "H", 92), word(450, 256, "2", 54, fill=BLUE[1], extra='font-weight="700"'), word(482, 236, "O", 92),
         text(166, 290, "sits higher", size=21), text(478, 290, "sits lower", size=21), text(166, 350, "10\u00b2  m\u00b2  5\u00b3", size=28, bold=True), text(166, 384, "powers and units", size=20), text(478, 350, "H\u2082O  CO\u2082", size=28, bold=True), text(478, 384, "chemical formulas", size=20),
         box(60, 408, 520, 50, AMBER, rx=10), text(320, 440, "Select only the small character first", size=21, bold=True)]
    write("superscript-and-subscript", "In 10 squared the small 2 is a superscript: it sits higher than the normal line. In H2O the small 2 is a subscript: it sits lower. Superscript is used for powers and units, and subscript for chemical formulas", p)

    # 7. Format Painter
    look = 'font-weight="700"'
    p = [text(320, 40, "Copy the look, not the words", size=26, bold=True), page(20, 66, 176, 180), word(38, 116, "Monday", 31, serif, "#c00000", look), *lines(38, 160, ["Bring your", "sports shoes."], size=20, gap=32), text(108, 282, "1. Select text with", size=20), text(108, 308, "the look you like", size=20),
         box(242, 106, 156, 96, BLUE, rx=10), '<path d="M284 126h56v24h-56zM340 134h14v28h-34v10M313 172h14v20h-14z" fill="#ffffff" stroke="#185abd" stroke-width="4" stroke-linejoin="round"/>', arrow("M202 154H236", color=WD), arrow("M404 154H438", color=WD),
         text(320, 282, "2. Click", size=20), text(320, 308, "Format Painter", size=20, bold=True), page(444, 66, 176, 180), word(462, 116, "Tuesday", 31, serif, "#c00000", look), *lines(462, 160, ["Bring a book", "to read."], size=20, gap=32), text(532, 282, "3. Select the text", size=20), text(532, 308, "to change", size=20),
         box(30, 336, 280, 118, GREEN, rx=10), text(170, 380, "Click once", size=23, bold=True), text(170, 414, "to paint one time", size=20), box(330, 336, 280, 118, AMBER, rx=10), text(470, 374, "Double-click", size=23, bold=True), text(470, 406, "to paint many times.", size=20), text(470, 434, "Press Esc to stop.", size=20)]
    write("format-painter", "Select the red heading Monday, click Format Painter, then select Tuesday. Tuesday gets the same look, but its words do not change. Click once to paint one time, or double-click to paint many times and press Esc to stop", p)

    # 8. Clear All Formatting
    p = [text(320, 40, "Back to the normal look", size=26, bold=True), text(166, 84, "Before", size=22, bold=True), text(478, 84, "After", size=22, bold=True), page(24, 98, 284, 210), page(336, 98, 284, 210),
         word(42, 150, "Big and red", 38, comic, "#c00000", look), '<rect x="38" y="238" width="196" height="36" fill="#ffff00"/>', word(42, 206, "Slanted words", 27, serif, extra='font-style="italic" text-decoration="underline"'), word(42, 264, "With highlight", 27, extra=look),
         arrow("M312 200H332", color=WD, width=3), *lines(356, 150, ["Big and red"], size=22), *lines(356, 206, ["Slanted words"], size=22), '<rect x="352" y="242" width="146" height="30" fill="#ffff00"/>', *lines(356, 264, ["With highlight"], size=22),
         box(40, 330, 560, 54, BLUE, rx=10), text(320, 365, "Select the text, then Clear All Formatting", size=22, bold=True), box(40, 398, 560, 62, AMBER, rx=10), text(320, 424, "The highlight is still there.", size=20, bold=True), text(320, 449, "Use Text Highlight Color > No Color for that.", size=20)]
    write("clear-all-formatting", "Three lines with different fonts, sizes and colours. After Clear All Formatting they all have the normal look of the page. A yellow highlight is still there, and No Color removes it", p)

    # 9. Contrast
    p = [text(320, 40, "Can everybody read it?", size=26, bold=True), text(166, 84, "Weak contrast", size=22, bold=True, fill=RED[1]), text(478, 84, "Strong contrast", size=22, bold=True, fill=GREEN[1])]
    for y, a, bg1, c, bg2 in ((98, "#bfbfbf", "#ffffff", "#1f1f1f", "#ffffff"), (204, "#ffff00", "#ffffff", "#002060", "#ffffff"), (310, "#0070c0", "#002060", "#ffffff", "#002060")):
        for x, f, bg in ((24, a, bg1), (336, c, bg2)):
            p += [f'<rect x="{x}" y="{y}" width="284" height="92" rx="3" fill="{bg}" stroke="{LINE}" stroke-width="3"/>', word(x + 142, y + 57, "Exit is here", 34, fill=f, anchor="middle")]
    p += [text(320, 448, "The text and the paper need very different colours", size=21, bold=True)]
    write("weak-and-strong-contrast", "The words Exit is here in six colour pairs. Light grey on white, yellow on white and blue on dark blue have weak contrast and are hard to read. Black on white, dark blue on white and white on dark blue have strong contrast", p)

    # 10. Serif and sans serif
    p = [text(320, 40, "Look at the ends of the letters", size=26, bold=True), text(166, 84, "Serif", size=23, bold=True, fill=AMBER[1]), text(478, 84, "Sans serif", size=23, bold=True, fill=GREEN[1]), page(24, 98, 284, 206), page(336, 98, 284, 206),
         word(166, 244, "Till", 150, "'Times New Roman', Times, serif", anchor="middle"), word(478, 244, "Till", 150, anchor="middle"), text(166, 288, "small lines at the ends", size=20), text(478, 288, "plain ends", size=20),
         text(166, 344, "Times New Roman, Georgia", size=20, bold=True), text(478, 344, "Arial, Verdana, Aptos", size=20, bold=True),
         box(40, 372, 560, 84, BLUE, rx=10), text(320, 406, "Sans means without.", size=22, bold=True), text(320, 438, "Use one or two fonts in a document.", size=21)]
    write("serif-and-sans-serif", "The word Till in two fonts. In a serif font, such as Times New Roman, the letters have small lines at their ends. In a sans serif font, such as Arial, the ends are plain. Sans means without", p)


def section_4():
    bar = lambda x, y, w, col="#94a3b8", h=12: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}"/>'
    dash = lambda x, y1, y2, col=WD: f'<path d="M{x} {y1}V{y2}" stroke="{col}" stroke-width="2" stroke-dasharray="7 6"/>'
    dot = lambda x, y, r=6: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{INK}"/>'
    left = lambda x, y, s, size=22, **kw: text(x, y, s, size=size, anchor="start", **kw)
    updown = lambda x, y1, y2, col=WD: f'<path d="M{x} {y1 + 3}V{y2 - 3}M{x - 7} {y1 + 11}L{x} {y1 + 2}L{x + 7} {y1 + 11}M{x - 7} {y2 - 11}L{x} {y2 - 2}L{x + 7} {y2 - 11}" fill="none" stroke="{col}" stroke-width="3"/>'

    # Course page picture
    write("section-4-paragraphs-and-lists", "A page with a centred title, a bulleted list and a numbered list, beside buttons for centre, bullets and numbering", [
        page(30, 24, 306, 292), text(183, 70, "Pancakes", size=34, bold=True), *[x for k, w in enumerate(("flour", "eggs", "milk")) for x in (dot(64, 105 + k * 32), left(84, 113 + k * 32, w, 25))],
        *[left(54, 222 + k * 34, w, 25) for k, w in enumerate(("1. Mix it all.", "2. Heat the pan.", "3. Pour and flip."))],
        *[f'<rect x="360" y="{y}" width="90" height="74" rx="8" fill="#f1f5f9" stroke="#475569" stroke-width="2"/>' for y in (30, 130, 230)],
        *[bar(405 - w / 2, 46 + k * 13, w, INK, 6) for k, w in enumerate((60, 36, 60, 36))], *[x for k in range(3) for x in (dot(380, 149 + k * 18, 5), bar(394, 146 + k * 18, 42, INK, 6))],
        *[x for k in range(3) for x in (text(381, 254 + k * 18, str(k + 1), size=17, bold=True), bar(394, 245 + k * 18, 42, INK, 6))]], h=340, w=480)

    # 1. Four ways to align
    p = [text(320, 40, "Four ways to line up text", size=26, bold=True)]
    W = (210, 150, 190, 110)
    for k, (name, keys) in enumerate((("Align left", "Ctrl + L"), ("Center", "Ctrl + E"), ("Align right", "Ctrl + R"), ("Justify", "Ctrl + J"))):
        x, y = 24 + (k % 2) * 306, 60 + (k // 2) * 206
        p += [page(x, y, 286, 134), dash(x + 32, y + 12, y + 122), dash(x + 254, y + 12, y + 122)]
        for j, w in enumerate(W if k < 3 else (222, 222, 222, 110)):
            p.append(bar(x + 32 + (0, (222 - w) / 2, 222 - w, 0)[k], y + 22 + j * 26, w))
        p += [left(x + 6, y + 164, name, 23, bold=True), text(x + 280, y + 164, keys, size=20, anchor="end", fill=WD, bold=True)]
    p.append(text(320, 462, "The dotted lines are the sides of the text area.", size=19))
    write("four-ways-to-align", "The same paragraph lined up in four ways. Align left makes the left side straight, Center puts each line in the middle, Align right makes the right side straight, and Justify makes both sides straight. The keys are Ctrl with L, E, R and J", p)

    # 2. What justify does to the gaps
    p = [text(320, 40, "Where do the extra spaces come from?", size=25, bold=True), text(166, 84, "Align left", size=22, bold=True), text(478, 84, "Justify", size=22, bold=True), page(24, 98, 284, 200), page(336, 98, 284, 200)]
    rows = ((58, 40, 70), (76, 62), (44, 82, 36), (64, 50))
    for k, ws in enumerate(rows):
        x = 44
        for w in ws:
            p.append(bar(x, 122 + k * 42, w, "#475569", 18))
            x += w + 14
        x, gap = 356, 14 if k == 3 else (244 - sum(ws)) / (len(ws) - 1)
        for j, w in enumerate(ws):
            p.append(bar(x, 122 + k * 42, w, "#475569", 18))
            if j < len(ws) - 1 and k < 3:
                p.append(bar(x + w + 3, 122 + k * 42, gap - 6, "#fcd34d", 18))
            x += w + gap
    p += [text(166, 330, "All gaps are the same.", size=20), text(478, 330, "Yellow gaps are wider.", size=20), box(40, 354, 560, 100, BLUE, rx=10), text(320, 394, "Justify makes the gaps wider,", size=22, bold=True), text(320, 426, "so every full line reaches both sides.", size=21)]
    write("how-justify-works", "Two paragraphs drawn as blocks. With Align left, the gaps between words are the same and the right side is uneven. With Justify, Word makes the gaps wider so that every full line reaches both sides. The last line stays short", p)

    # 3. Line spacing
    p = [text(320, 40, "Line spacing", size=26, bold=True)]
    for x, name, gap, use in ((20, "1.0", 27, "close together"), (224, "1.5", 40, "easy to read"), (428, "2.0", 54, "room for notes")):
        p += [page(x, 62, 192, 256), *[left(x + 22, 104 + k * gap, w, 22) for k, w in enumerate(("The boat left", "the harbour", "before the", "sun was up."))], text(x + 96, 352, name, size=28, bold=True, fill=WD), text(x + 96, 382, use, size=20)]
    p += [box(40, 404, 560, 56, GREEN, rx=10), text(320, 440, "A bigger number means more space.", size=22, bold=True)]
    write("line-spacing", "The same four lines of text with line spacing 1.0, 1.5 and 2.0. At 1.0 the lines are close together, 1.5 is easy to read, and 2.0 leaves room for notes. A bigger number means more space", p)

    # 4. Space before and after
    p = [text(320, 40, "The gap above and the gap below", size=26, bold=True), page(24, 60, 400, 330)]
    p += [left(48, 100, "The bus stops at the gate.", 23), f'<rect x="40" y="112" width="368" height="62" fill="{BLUE[0]}"/>', left(48, 204, "Lunch", 29, bold=True), f'<rect x="40" y="214" width="368" height="30" fill="{GREEN[0]}"/>',
          left(48, 270, "Bring your own food.", 23), left(48, 302, "There is no shop near", 23), left(48, 334, "the lake.", 23), updown(380, 112, 174, BLUE[1]), updown(380, 214, 244, GREEN[1]),
          box(444, 112, 176, 66, BLUE, rx=8, sw=2), text(532, 140, "Space before", size=21, bold=True), text(532, 166, "18 pt", size=20), box(444, 198, 176, 66, GREEN, rx=8, sw=2), text(532, 226, "Space after", size=21, bold=True), text(532, 252, "6 pt", size=20),
          text(320, 426, "A heading sits closer to the text it belongs to.", size=22, bold=True), text(320, 456, "Set the gap once. No empty lines are needed.", size=20)]
    write("space-before-and-after", "The heading Lunch with a big gap above it, called space before, 18 points, and a small gap below it, called space after, 6 points. The heading sits closer to the text it belongs to", p)

    # 5. Blank lines or space after
    mark = lambda x, y: text(x, y, "\u00b6", size=22, fill="#b91c1c", bold=True, anchor="start")
    p = [text(320, 40, "Same look, different page", size=26, bold=True), text(166, 84, "Empty lines", size=22, bold=True, fill=RED[1]), text(478, 84, "Space after", size=22, bold=True, fill=GREEN[1]), page(24, 98, 284, 220), page(336, 98, 284, 220)]
    for x in (24, 336):
        p += [left(x + 20, 140, "Doors open at six.", 23), left(x + 20, 214, "Tickets are free.", 23), left(x + 20, 288, "See you there!", 23)]
    p += [mark(232, 140), mark(44, 177), mark(212, 214), mark(44, 251), mark(198, 288), *[text(x, y, "\u00b6", size=22, fill=WD, bold=True, anchor="start") for x, y in ((544, 140), (524, 214), (510, 288))], updown(590, 148, 194, GREEN[1]), updown(590, 222, 268, GREEN[1]),
          text(166, 352, "Press Enter many times", size=20), text(478, 352, "Set it once for all", size=20), box(40, 374, 560, 86, AMBER, rx=10), text(320, 408, "Every \u00b6 is one press of Enter.", size=22, bold=True), text(320, 440, "Empty lines are hard to change later.", size=21)]
    write("empty-lines-or-space-after", "Two pages that look the same. The first has empty lines between the paragraphs, each with its own paragraph mark. The second has no empty lines: the gap is space after. Empty lines are hard to change later", p)

    # 6. Indents
    p = [text(320, 40, "Two kinds of indent", size=26, bold=True), text(166, 84, "Indent", size=23, bold=True, fill=BLUE[1]), text(478, 84, "First line indent", size=23, bold=True, fill=GREEN[1]), page(24, 100, 284, 210), page(336, 100, 284, 210), dash(46, 112, 298), dash(358, 112, 298)]
    p += [bar(46, 124, 240), bar(46, 148, 190), *[bar(92, 184 + k * 24, w, BLUE[1]) for k, w in enumerate((194, 194, 120))], bar(46, 268, 240), arrow("M50 214H86", color=BLUE[1], width=3),
          bar(404, 124, 194, GREEN[1]), bar(358, 148, 240), bar(358, 172, 170), bar(404, 212, 194, GREEN[1]), bar(358, 236, 240), bar(358, 260, 120), arrow("M362 130H398", color=GREEN[1], width=3), arrow("M362 218H398", color=GREEN[1], width=3),
          text(166, 344, "All the lines move in.", size=20), text(166, 370, "Good for a quote.", size=20), text(478, 344, "Only the first line moves in.", size=20), text(478, 370, "Used in story books.", size=20),
          box(40, 394, 560, 64, AMBER, rx=10), text(320, 433, "Never push text along with rows of spaces", size=21, bold=True)]
    write("indent-and-first-line-indent", "With an indent, all the lines of a paragraph move in from the side of the page, which is good for a quote. With a first line indent, only the first line of each paragraph moves in, as in story books", p)

    # 7. Tab stops
    p = [text(320, 40, "One press of Tab, one straight column", size=25, bold=True), page(24, 62, 592, 230), f'<rect x="26" y="64" width="588" height="46" fill="#e2e8f0"/>']
    for k in range(0, 13, 2):
        p += [f'<path d="M{50 + k * 42} 86V98" stroke="#475569" stroke-width="2"/>', text(50 + k * 42, 82, str(k), size=17)]
    p += [f'<path d="M386 90V108H400" fill="none" stroke="{RED[1]}" stroke-width="5"/>', dash(386, 112, 284, RED[1])]
    for k, (a, w, b) in enumerate((("Mia", 86, "scissors"), ("Hassan", 128, "coloured paper"), ("Li", 66, "glue"))):
        y = 152 + k * 52
        p += [left(50, y, a, 25), arrow(f"M{w + 16} {y - 8}H374", color=WD, width=3), left(394, y, b, 25)]
    p += [box(40, 312, 260, 140, BLUE, rx=10), text(170, 350, "Tab key", size=22, bold=True), text(170, 384, "The text jumps to", size=20), text(170, 412, "the next tab stop.", size=20), box(340, 312, 260, 140, RED, rx=10), text(470, 350, "Tab stop at 8 cm", size=22, bold=True), text(470, 384, "Move the stop and the", size=20), text(470, 412, "whole column moves.", size=20)]
    write("tab-stops", "Three names on the left and three things on the right. One press of Tab after each name makes the next word jump to the tab stop at 8 cm, so the second column is straight. Move the tab stop and the whole column moves", p)

    # 8. Bulleted list
    p = [text(320, 40, "A list is easier to read", size=26, bold=True), text(166, 84, "In a sentence", size=22, bold=True, fill=AMBER[1]), text(478, 84, "In a bulleted list", size=22, bold=True, fill=GREEN[1]), page(24, 98, 284, 216), page(336, 98, 284, 216),
         *lines(44, 140, ["For the beach clean,", "bring gloves, a hat,", "strong shoes, a bag", "and some water."], size=23, gap=42), left(356, 140, "For the beach clean, bring:", 21)]
    for k, w in enumerate(("gloves", "a hat", "strong shoes", "a bag", "some water")):
        p += [dot(380, 165 + k * 31), left(400, 173 + k * 31, w, 23)]
    p += [box(40, 336, 560, 118, BLUE, rx=10), text(320, 372, "Type * and a space to start a list.", size=22, bold=True), text(320, 404, "Press Enter for the next item.", size=21), text(320, 434, "Press Enter twice to end the list.", size=21)]
    write("sentence-or-bulleted-list", "The same five things in a long sentence and in a bulleted list. The list is easier to read. Type a star and a space to start a list, press Enter for the next item, and press Enter twice to end the list", p)

    # 9. Numbered list counts by itself
    p = [text(320, 40, "Word counts for you", size=26, bold=True), text(150, 84, "Before", size=22, bold=True), text(490, 84, "After", size=22, bold=True), page(24, 98, 252, 200), page(364, 98, 252, 200)]
    for x, rows in ((24, ("Dig a hole.", "Eat a biscuit.", "Add the seed.", "Water it.")), (364, ("Dig a hole.", "Add the seed.", "Water it."))):
        for k, w in enumerate(rows):
            p += [left(x + 20, 140 + k * 42, f"{k + 1}.", 23, bold=True, fill=WD), left(x + 54, 140 + k * 42, w, 23)]
    p += [f'<path d="M40 174H236" stroke="{RED[1]}" stroke-width="4"/>', arrow("M286 198H354", color=WD), text(320, 180, "delete", size=19), box(40, 322, 270, 132, RED, rx=10), text(175, 360, "Typed by hand", size=22, bold=True), text(175, 394, "You must change every", size=20), text(175, 422, "number yourself.", size=20),
          box(330, 322, 270, 132, GREEN, rx=10), text(465, 360, "Numbering button", size=22, bold=True), text(465, 394, "The numbers change", size=20), text(465, 422, "by themselves.", size=20)]
    write("numbered-list-counts", "A numbered list with four steps. Step 2 is deleted, and steps 3 and 4 become 2 and 3 by themselves. If you type the numbers by hand, you must change every number yourself", p)

    # 10. Sub-lists
    p = [text(320, 40, "A list inside a list", size=26, bold=True), page(24, 62, 350, 300)]
    for k, (x, n, w) in enumerate(((44, "1.", "Pack your bag."), (92, "a.", "Put in a towel."), (92, "b.", "Add a snack."), (44, "2.", "Lock the door."), (44, "3.", "Walk to the pool."))):
        p += [left(x, 108 + k * 54, n, 25, bold=True, fill=WD if x < 60 else GREEN[1]), left(x + 36, 108 + k * 54, w, 25)]
    p += [arrow("M46 154H84", color=GREEN[1], width=3), arrow("M46 208H84", color=GREEN[1], width=3), box(394, 76, 226, 122, GREEN, rx=10), *key(410, 92, "Tab", w=80, h=44), left(504, 122, "moves in", 21, bold=True), text(507, 180, "starts a sub-list", size=20),
          box(394, 222, 226, 134, BLUE, rx=10), *key(404, 238, "Shift", w=78, h=44), text(494, 268, "+", size=22, bold=True), *key(506, 238, "Tab", w=70, h=44), text(507, 318, "moves back out", size=21, bold=True), text(507, 344, "to the main list", size=19),
          box(40, 386, 560, 72, AMBER, rx=10), text(320, 416, "First put the cursor at the start of the item,", size=21), text(320, 444, "in front of its first letter.", size=21, bold=True)]
    write("sub-lists", "A numbered list with a sub-list. Under step 1, Pack your bag, are items a and b, moved in to the right. Tab at the start of an item moves it in, and Shift and Tab moves it back out to the main list", p)


def section_5():
    TEAL = "#0f4761"
    left = lambda x, y, s, size=22, **kw: text(x, y, s, size=size, anchor="start", **kw)
    bar = lambda x, y, w, col="#94a3b8", h=10: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}"/>'
    btn = lambda x, y, s, w=130, h=48, fill=TEAL, size=22: [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#ffffff" stroke="{WD}" stroke-width="3"/>', text(x + w / 2, y + h / 2 + 8, s, size=size, fill=fill)]
    tick = lambda x, y: f'<path d="M{x} {y}l8 9l15 -20" fill="none" stroke="{GREEN[1]}" stroke-width="5" stroke-linecap="round"/>'
    cross = lambda x, y: f'<path d="M{x} {y - 10}l18 18M{x + 18} {y - 10}l-18 18" stroke="{RED[1]}" stroke-width="5" stroke-linecap="round"/>'

    # Course page picture
    p = [f'<rect x="24" y="24" width="140" height="292" rx="6" fill="#f1f5f9" stroke="{LINE}" stroke-width="3"/>', left(38, 58, "Navigation", 19, bold=True), page(176, 24, 280, 292), text(316, 72, "Owls", size=38)]
    for k, w in enumerate(("Food", "Homes")):
        p += [left(40, 98 + k * 72, w, 22, fill=TEAL, bold=True), left(56, 128 + k * 72, ("At night", "Nests")[k], 19), left(200, 118 + k * 104, w, 28, fill=TEAL), bar(200, 134 + k * 104, 230), bar(200, 154 + k * 104, 190), bar(200, 174 + k * 104, 212)]
    write("section-5-styles", "A document called Owls with two headings in the same style, beside a Navigation pane that lists the headings", p, h=340, w=480)

    # 1. One click, many formats
    p = [text(320, 40, "One click sets many formats", size=26, bold=True), text(320, 82, "You click one style:", size=21), *btn(240, 96, "Heading 1", w=160)]
    for k, (a, b) in enumerate((("Size", "20 pt"), ("Colour", "dark teal"), ("Before", "18 pt"), ("After", "4 pt"))):
        x = 24 + k * 152
        p += [arrow(f"M320 150L{x + 68} 188", width=3), box(x, 194, 136, 84, BLUE, rx=10, sw=2), text(x + 68, 228, a, size=20), text(x + 68, 260, b, size=22, bold=True)]
    p += [page(60, 300, 520, 116), left(84, 346, "New members", 30, fill=TEAL), left(84, 388, "Everyone is welcome on Monday evening.", 21), text(320, 452, "A style is a set of formats with a name.", size=22, bold=True)]
    write("one-click-many-formats", "One click on the style Heading 1 sets four formats at once: size 20 points, the colour dark teal, 18 points of space before and 4 points of space after. Below is a heading in that style", p)

    # 2. One style, many headings
    p = [text(320, 40, "One style, many headings", size=26, bold=True), *btn(24, 206, "Heading 1", w=160), page(300, 62, 316, 330)]
    for k, w in enumerate(("Getting there", "What to bring", "Lunch")):
        y = 112 + k * 106
        p += [arrow(f"M188 230L316 {y - 9}", color=WD, width=3), left(326, y, w, 28, fill=TEAL), bar(326, y + 16, 260), bar(326, y + 36, 210)]
    p.append(box(40, 410, 560, 52, GREEN, rx=10))
    p.append(text(320, 443, "All the headings match, on every page.", size=22, bold=True))
    write("one-style-many-headings", "The style Heading 1 is used for three headings in one document: Getting there, What to bring and Lunch. All the headings match", p)

    # 3. Title, Heading 1, Heading 2, Normal
    p = [text(320, 38, "Four styles and their jobs", size=26, bold=True), page(20, 56, 330, 400), left(44, 110, "Our School Garden", 34), left(44, 146, "We grow food for the kitchen.", 20), left(44, 200, "Vegetables", 27, fill=TEAL), left(44, 240, "Beans", 22, fill=TEAL), left(44, 270, "They grow up tall sticks.", 20),
         left(44, 312, "Pumpkins", 22, fill=TEAL), left(44, 342, "They need a lot of space.", 20), left(44, 396, "Flowers", 27, fill=TEAL), left(44, 430, "Bees visit them all day.", 20)]
    for y, a, b, col, d in ((66, "Title", "the whole document", AMBER, "M404 98H362"), (162, "Heading 1", "a main part", BLUE, "M404 194H210"), (258, "Heading 2", "a smaller part", GREEN, "M404 290C330 250 240 238 126 234"), (370, "Normal", "ordinary text", GREY, "M404 402C370 380 330 352 300 344")):
        p += [arrow(d, color=col[1], width=3), box(408, y, 212, 66, col, rx=8, sw=2), text(514, y + 28, a, size=22, bold=True), text(514, y + 54, b, size=19)]
    write("title-headings-and-normal", "A document about a school garden. Title is the name of the whole document, Heading 1 is a main part such as Vegetables, Heading 2 is a smaller part such as Beans, and Normal is ordinary text", p)

    # 4. Enter after a heading
    p = [text(320, 40, "Word goes back to Normal", size=26, bold=True)]
    for k, (n, s) in enumerate((("1", "Type the heading."), ("2", "Press Enter."), ("3", "Type your text."))):
        y = 78 + k * 88
        p += [f'<circle cx="46" cy="{y + 30}" r="20" fill="{WD}"/>', text(46, y + 37, n, size=22, bold=True, fill="#ffffff"), left(80, y + 38, s, 23)]
    p += [page(330, 70, 286, 246), left(354, 128, "Beans", 29, fill=TEAL), *key(486, 98, "Enter", w=86, h=42), left(354, 206, "They grow up", 23), left(354, 238, "tall sticks.", 23), cursor(462, 238), text(473, 296, "This text is Normal.", size=20, fill=GREEN[1], bold=True),
          box(40, 346, 560, 104, BLUE, rx=10), text(320, 386, "After a title or a heading, the next", size=22), text(320, 420, "paragraph has the Normal style.", size=22, bold=True)]
    write("enter-after-a-heading", "Three steps: type the heading, press Enter, type your text. After a title or a heading, the next paragraph has the Normal style by itself", p)

    # 5. By hand or with a style
    p = [text(320, 40, "New colour for 30 headings", size=26, bold=True), text(166, 84, "By hand", size=23, bold=True, fill=RED[1]), text(478, 84, "With a style", size=23, bold=True, fill=GREEN[1]), page(24, 98, 284, 210), page(336, 98, 284, 210)]
    for x in (24, 336):
        for k, w in enumerate(("Food", "Homes", "Sounds")):
            miss = x == 24 and k == 1
            p += [left(x + 20, 138 + k * 64, w, 26, fill=TEAL if miss else "#c00000"), bar(x + 20, 150 + k * 64, 240 - k * 22), *([left(x + 116, 138 + k * 64, "forgotten!", 20, italic=True, fill=RED[1])] if miss else [])]
    p += [text(166, 344, "30 headings,", size=21), text(166, 372, "30 changes", size=23, bold=True), text(478, 344, "30 headings,", size=21), text(478, 372, "1 change", size=23, bold=True), box(40, 396, 560, 62, GREEN, rx=10), text(320, 434, "Change the style, not each heading.", size=23, bold=True)]
    write("by-hand-or-with-a-style", "Changing the colour of 30 headings. By hand you need 30 changes, and one heading was forgotten. With a style you need 1 change, and all the headings match", p)

    # 6. Update to Match Selection
    p = [text(320, 38, "Change a style in three steps", size=26, bold=True)]
    for k, (a, b) in enumerate((("Change the look", "of one heading."), ("Right-click", "the style."), ("Click Update to", "Match Selection."))):
        x = 14 + k * 208
        p += [box(x, 58, 196, 300, GREY if k < 2 else GREEN, rx=10, sw=2), f'<circle cx="{x + 98}" cy="86" r="19" fill="{WD}"/>', text(x + 98, 93, str(k + 1), size=21, bold=True, fill="#ffffff"), text(x + 98, 310, a, size=20, bold=True), text(x + 98, 337, b, size=20, bold=True)]
    for x, cols in ((14, ("#c00000", TEAL)), (430, ("#c00000", "#c00000"))):
        p.append(page(x + 18, 118, 160, 160))
        for j, w in enumerate(("Food", "Homes")):
            p += [left(x + 32, 158 + j * 72, w, 26, fill=cols[j]), bar(x + 32, 170 + j * 72, 126), bar(x + 32, 186 + j * 72, 96)]
    p += [*btn(250, 122, "Heading 1", w=140), f'<path d="M330 160l22 22l-11 1l7 14l-7 3l-6 -14l-8 8z" fill="{INK}" stroke="#ffffff" stroke-width="2"/>', f'<rect x="232" y="206" width="176" height="64" rx="4" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', text(320, 232, "Update Heading 1", size=18), text(320, 256, "to Match...", size=18),
          box(40, 378, 560, 82, BLUE, rx=10), text(320, 411, "Every heading with that style changes too.", size=22, bold=True), text(320, 442, "New headings get the new look as well.", size=20)]
    write("update-to-match-selection", "Three steps. 1: change the look of one heading. 2: right-click its style, Heading 1. 3: click Update Heading 1 to Match Selection. Then every heading with that style changes too, and new headings get the new look", p)

    # 7. The Navigation pane
    p = [text(320, 38, "A map of your document", size=26, bold=True), f'<rect x="20" y="56" width="600" height="318" rx="8" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>', f'<path d="M20 86V64a8 8 0 0 1 8 -8h584a8 8 0 0 1 8 8v22z" fill="{WD}"/>', text(320, 78, "camp-handbook.docx - Word", size=18, fill="#ffffff", bold=True),
         f'<rect x="21" y="86" width="208" height="287" fill="#ffffff"/>', left(36, 118, "Navigation", 21, bold=True), f'<rect x="28" y="239" width="194" height="36" fill="{BLUE[0]}"/><rect x="28" y="239" width="5" height="36" fill="{WD}"/>']
    for k, (w, sub) in enumerate((("Arriving", 0), ("Tents", 0), ("Your bed", 1), ("Food", 0), ("Breakfast", 1), ("Going home", 0))):
        p.append(left(66 if sub else 44, 156 + k * 36, w, 20, bold=k == 3, fill=INK))
    p += [page(256, 104, 340, 252), left(280, 156, "Food", 30, fill=TEAL), bar(280, 172, 286), bar(280, 192, 250), left(280, 238, "Breakfast", 24, fill=TEAL), bar(280, 252, 286), bar(280, 272, 220), bar(280, 292, 262), arrow("M226 257C248 257 238 148 272 148", color=RED[1]),
          text(320, 412, "Click a heading in the pane.", size=22, bold=True), text(320, 444, "Word takes you to that part of the document.", size=21)]
    write("navigation-pane", "A Word window with the Navigation pane on the left. It lists the headings, with smaller parts moved in. Food is clicked, and the page beside it shows the part called Food", p)

    # 8. What shows in the pane
    p = [text(320, 40, "What shows in the pane?", size=26, bold=True), text(170, 82, "On the page", size=21, bold=True), text(500, 82, "In the pane?", size=21, bold=True)]
    for k, (w, sz, col, b, st, yes) in enumerate((("Camp Handbook", 32, INK, False, "Title", False), ("Tents", 28, TEAL, False, "Heading 1", True), ("Your bed", 23, TEAL, False, "Heading 2", True), ("Lost property", 26, INK, True, "Normal, made big and bold", False), ("Bring a warm blanket.", 21, INK, False, "Normal", False))):
        y = 98 + k * 70
        p += [box(24, y, 592, 60, GREEN if yes else GREY, rx=8, sw=2), left(44, y + 38, w, sz, fill=col, bold=b), *( [tick(480, y + 30), left(516, y + 38, "Yes", 23, bold=True, fill=GREEN[1])] if yes else [cross(480, y + 32), left(516, y + 38, "No", 23, bold=True, fill=RED[1])])]
        if k != 3:
            p.append(text(376, y + 37, st, size=19))
        else:
            p += [text(360, y + 26, "Normal, made", size=18), text(360, y + 48, "big and bold", size=18)]
    write("what-shows-in-the-pane", "Five lines from a document. Tents in Heading 1 and Your bed in Heading 2 show in the Navigation pane. The Title, a Normal line made big and bold, and ordinary text do not", p)

    # 9. What a screen reader says
    wave = lambda x, y: f'<path d="M{x} {y - 7}h7l10 -9v32l-10 -9h-7z" fill="{WD}"/><path d="M{x + 24} {y - 6}a10 10 0 0 1 0 13M{x + 31} {y - 13}a19 19 0 0 1 0 27" fill="none" stroke="{WD}" stroke-width="3"/>'
    p = [text(320, 40, "What does a screen reader say?", size=26, bold=True)]
    for y, name, col, b, f, said, note, c in ((62, "Big, bold text", INK, True, "Opening hours", "\u201cOpening hours\u201d", "It sounds like any other text.", RED), (242, "Heading 1", TEAL, False, "Opening hours", "\u201cHeading level 1, Opening hours\u201d", "It sounds like a new part.", GREEN)):
        p += [box(20, y, 600, 166, c, rx=10, sw=2), left(40, y + 32, name, 21, bold=True), page(40, y + 46, 220, 60), left(56, y + 85, f, 26, fill=col, bold=b), wave(282, y + 76), left(328, y + 83, said if len(said) < 20 else said[:17], 20, bold=True), text(320, y + 146, note, size=21)]
        if len(said) >= 20:
            p.append(left(328, y + 109, said[17:].strip(), 20, bold=True))
    p.append(text(320, 446, "The exact words depend on the program.", size=20))
    write("what-a-screen-reader-says", "The same words, Opening hours, made in two ways. As big, bold text, a screen reader says only the words. In the style Heading 1, it says that this is a heading at level 1, so the listener knows that a new part starts", p)

    # 10. Heading levels
    p = [text(320, 40, "Put smaller parts inside bigger ones", size=25, bold=True), text(166, 82, "Good order", size=22, bold=True, fill=GREEN[1]), text(478, 82, "A level is skipped", size=22, bold=True, fill=RED[1])]
    for x, rows, c in ((20, (("Cats", 1), ("Food", 2), ("Sleep", 2), ("Dogs", 1), ("Food", 2)), GREEN), (332, (("Food", 2), ("Sleep", 2), ("Dogs", 1), ("Food", 2)), RED)):
        p.append(box(x, 96, 288, 280, c, rx=10, sw=2))
        for k, (w, lv) in enumerate(rows):
            y = 110 + k * 52
            p += [box(x + (14 if lv == 1 else 54), y, 262 if lv == 1 else 220, 44, BLUE if lv == 1 else ("#ffffff", "#1d4ed8"), rx=6, sw=2), left(x + (28 if lv == 1 else 68), y + 30, w, 22, bold=lv == 1), text(x + 262, y + 29, f"Heading {lv}", size=18, anchor="end")]
    p += [text(476, 354, "Food of which animal?", size=21, bold=True), box(40, 396, 560, 62, AMBER, rx=10), text(320, 434, "Choose a style for its level, not its size.", size=22, bold=True)]
    write("heading-levels", "Two lists of headings. In good order, Cats is a Heading 1 with Food and Sleep below it as Heading 2, then Dogs with its own Food. In the other list the first heading is a Heading 2 with nothing above it, so nobody knows which animal the food is for", p)


def section_6():
    from make_word_pics import P, SIZES
    left = lambda x, y, s, size=22, **kw: text(x, y, s, size=size, anchor="start", **kw)
    bar = lambda x, y, w, col="#94a3b8", h=10: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}"/>'
    tick = lambda x, y: f'<path d="M{x} {y}l8 9l15 -20" fill="none" stroke="{GREEN[1]}" stroke-width="5" stroke-linecap="round"/>'
    cross = lambda x, y: f'<path d="M{x} {y - 10}l18 18M{x + 18} {y - 10}l-18 18" stroke="{RED[1]}" stroke-width="5" stroke-linecap="round"/>'

    def pic(name, x, y, w, h=None, crop=(0, 0), op=1):   # one of our own pictures (scripts/make_word_pics.py). crop: percent hidden at the left and right
        sw, sh = SIZES[name][0] * 100, SIZES[name][1] * 100
        vx, vw = sw * crop[0] / 100, sw * (1 - (crop[0] + crop[1]) / 100)
        return f'<svg x="{x}" y="{y}" width="{w}" height="{h or w * sh / vw:.0f}" viewBox="{vx:.0f} 0 {vw:.0f} {sh}" preserveAspectRatio="none" opacity="{op}">{"".join(P[name])}</svg>'

    def handles(x, y, w, h, hot=()):   # the line and the eight sizing handles
        pts = {"nw": (0, 0), "n": (.5, 0), "ne": (1, 0), "e": (1, .5), "se": (1, 1), "s": (.5, 1), "sw": (0, 1), "w": (0, .5)}
        return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{LINE}" stroke-width="2"/>', *[f'<circle cx="{x + a * w}" cy="{y + b * h}" r="{11 if k in hot else 8}" fill="{GREEN[1] if k in hot else "#ffffff"}" stroke="{LINE}" stroke-width="3"/>' for k, (a, b) in pts.items()]]

    # Course page picture
    write("section-6-pictures", "A page about a frog. The picture is on the right with sizing handles around it, the words go around it, and a caption is below", [
        page(60, 16, 360, 308), left(84, 66, "The Tree Frog", 32, bold=True), *[bar(84, 92 + k * 24, w) for k, w in enumerate((120, 104, 116, 120, 96, 110))], pic("frog", 222, 88, 172), *handles(222, 88, 172, 129), *[bar(84, 244 + k * 24, w) for k, w in enumerate((310, 286, 200))]], h=340, w=480)

    # 1. The cursor decides where a picture goes
    p = [text(320, 38, "The cursor decides the place", size=26, bold=True), text(166, 78, "Before", size=22, bold=True), text(476, 78, "After", size=22, bold=True)]
    for x in (26, 336):
        p += [page(x, 92, 280, 300), left(x + 22, 138, "Missing Cat", 28, bold=True)]
    p += [cursor(50, 184, 32), left(66, 180, "the cursor", 20, fill=RED[1], bold=True), bar(48, 214, 230), bar(48, 236, 190), pic("cat", 400, 156, 150), bar(358, 326, 230), bar(358, 348, 190), arrow("M308 240H330", width=4),
          box(40, 408, 560, 54, BLUE, rx=10), text(320, 443, "Click first. Then click Insert, Pictures.", size=22, bold=True)]
    write("insert-a-picture", "Before: the cursor is on the empty line under the heading Missing Cat. After: the picture of the cat is in that place, and the text has moved down", p)

    # 2. The Picture Format tab
    p = [text(320, 38, "A tab that comes and goes", size=26, bold=True)]
    for y, sel, note in ((58, False, "The picture is not selected."), (262, True, "The picture is selected.")):
        tabs = ("Home", "Insert", "Layout", "View") + (("Picture Format",) if sel else ())
        p += [f'<rect x="24" y="{y}" width="592" height="42" fill="#f1f5f9" stroke="{LINE}" stroke-width="2"/>']
        tx = 40
        for t in tabs:
            w = len(t) * 10.6
            p.append(left(tx, y + 28, t, 20, bold=t == "Picture Format", fill=WD if t == "Picture Format" else INK))
            if t == "Picture Format":
                p.append(f'<path d="M{tx} {y + 37}h{w + 4:.0f}" stroke="{WD}" stroke-width="4"/>')
            tx += w + 24
        p += [f'<rect x="24" y="{y + 42}" width="592" height="146" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', pic("apple", 60, y + 56, 118), *(handles(60, y + 56, 118, 118) if sel else []), left(226, y + 104, note, 23, bold=True), left(226, y + 138, "The tab shows." if sel else "The tab is hidden.", 21)]
    write("picture-format-tab", "Two views of Word. When the picture is not selected, there is no Picture Format tab. When the picture is selected, it has handles around it and the tab Picture Format shows", p)

    # 3. Corner or side handle
    p = [text(320, 38, "Which handle do you drag?", size=26, bold=True)]
    for x, hot, head, l1, col in ((20, ("nw", "ne", "se", "sw"), "Corner", "The shape stays right", GREEN), (332, ("n", "e", "s", "w"), "Side", "The picture stretches", RED)):
        p += [box(x, 56, 288, 330, col, rx=10, sw=2), text(x + 144, 92, f"{head} handles", size=24, bold=True), pic("frog", x + 44, 130, 200), *[h.replace(GREEN[1], col[1]) for h in handles(x + 44, 130, 200, 150, hot)], text(x + 144, 330, l1, size=21), *([tick(x + 132, 358)] if col is GREEN else [cross(x + 135, 360)])]
    p += [box(40, 404, 560, 56, BLUE, rx=10), text(320, 440, "Drag a corner to resize a picture.", size=23, bold=True)]
    write("corner-or-side-handles", "A selected picture has eight handles. The four corner handles keep the shape of the picture. The four side handles stretch it", p)

    # 4. Proportions
    p = [text(320, 38, "Keep the proportions", size=26, bold=True), pic("frog", 24, 84, 192, 144), text(120, 70, "First size", size=21, bold=True), text(120, 256, "8 cm wide, 6 cm high", size=18), text(290, 70, "Smaller", size=21, bold=True), pic("frog", 242, 120, 96, 72), text(290, 220, "4 cm wide,", size=18), text(290, 244, "3 cm high", size=18), tick(278, 270),
         text(492, 70, "Stretched", size=21, bold=True), pic("frog", 368, 126, 248, 60), text(492, 214, "10 cm wide,", size=18), text(492, 238, "2.5 cm high", size=18), cross(484, 268), box(24, 300, 592, 160, GREY, rx=10, sw=2), text(320, 336, "Half the width needs half the height.", size=22, bold=True), text(320, 372, "8 to 4 is half. 6 to 3 is half.", size=21), text(320, 408, "The frog still looks like a frog.", size=21), text(320, 442, "Drag a corner and Word does this for you.", size=21)]
    write("keep-the-proportions", "A frog picture 8 cm wide and 6 cm high. At 4 cm wide and 3 cm high it is smaller and still looks right. At 10 cm wide and 2.5 cm high it is stretched and looks flat", p)

    # 5. In Line with Text
    p = [text(320, 38, "In Line with Text", size=26, bold=True), page(40, 58, 560, 300), left(66, 100, "The harbour is old. The light", 22), left(66, 268, "is on", 22), pic("lighthouse", 122, 118, 113, 150), left(246, 268, "from sunset, every day of", 22), left(66, 306, "the year, in rain, wind and snow.", 22), f'<rect x="118" y="114" width="121" height="158" fill="none" stroke="{WD}" stroke-width="3" stroke-dasharray="8 6"/>',
         left(264, 172, "This line is as tall", 21, fill=WD, bold=True), left(264, 200, "as the picture.", 21, fill=WD, bold=True), box(40, 378, 560, 82, AMBER, rx=10), text(320, 412, "The picture is like one very big letter.", size=22, bold=True), text(320, 442, "It leaves a big gap in the text.", size=21)]
    write("in-line-with-text", "A picture of a lighthouse sits in the middle of a line of text, like one very big letter. The line is as tall as the picture, so there is a big gap in the text", p)

    # 6. Square, or Top and Bottom
    p = [text(320, 38, "Where do the words go?", size=26, bold=True), text(166, 78, "Square", size=23, bold=True), text(476, 78, "Top and Bottom", size=23, bold=True), page(24, 92, 284, 290), page(334, 92, 284, 290), pic("lighthouse", 46, 116, 105, 140)]
    p += [bar(166, 122 + k * 24, w) for k, w in enumerate((118, 104, 116, 98, 118, 110))] + [bar(46, 274 + k * 24, w) for k, w in enumerate((238, 226, 238, 150))]
    p += [bar(356, 116, 238), bar(356, 140, 180), pic("lighthouse", 356, 162, 105, 140), bar(356, 322, 238), bar(356, 346, 200), text(166, 414, "Beside the picture", size=21), text(476, 414, "Above it and below it", size=21), text(320, 454, "Square saves space on the page.", size=22, bold=True)]
    write("square-or-top-and-bottom", "Two pages with the same picture. With Square, the words go beside the picture and then under it. With Top and Bottom, the words are only above and below the picture", p)

    # 7. Crop
    p = [text(320, 38, "Crop: hide what you do not want", size=26, bold=True), text(190, 78, "Drag the black handle", size=21, bold=True), text(500, 78, "The result", size=21, bold=True), pic("boat", 24, 96, 336, 224, op=.35), pic("boat", 128, 96, 232, 224, crop=(31, 0)),
         f'<rect x="128" y="96" width="232" height="224" fill="none" stroke="{LINE}" stroke-width="2"/>', *[f'<path d="{d}" stroke="#111111" stroke-width="9" fill="none"/>' for d in ("M128 184v48", "M360 184v48", "M220 96h48", "M220 320h48", "M128 122V96h26", "M334 96h26v26", "M360 294v26h-26", "M154 320h-26v-26")], arrow("M40 208H116", color=RED[1], width=5),
         pic("boat", 392, 96, 232, 224, crop=(31, 0)), text(76, 350, "hidden", size=20, fill=RED[1], bold=True), text(244, 350, "stays", size=20, fill=GREEN[1], bold=True), box(40, 374, 560, 86, BLUE, rx=10), text(320, 408, "The bin is hidden.", size=22, bold=True), text(320, 440, "The boat did not change its size or its shape.", size=21)]
    write("crop-a-picture", "A picture of a sailing boat with a rubbish bin at the left. The black handle on the left side is dragged past the bin. In the result, only the boat and the sea show, and the boat is the same size as before", p)

    # 8. Hidden, not gone
    p = [text(320, 38, "Cropped parts are hidden, not gone", size=25, bold=True), text(166, 80, "What you see", size=22, bold=True), text(476, 80, "What is in the file", size=22, bold=True), page(24, 94, 284, 210), page(334, 94, 284, 210), pic("boat", 80, 116, 172, 166, crop=(31, 0)), pic("boat", 352, 116, 249, 166),
         box(24, 322, 592, 138, AMBER, rx=10), text(320, 356, "Other people could bring the bin back.", size=22, bold=True), text(320, 392, "To take it out of the file for good:", size=21), text(320, 420, "Picture Format, Compress Pictures,", size=21), text(320, 446, "Delete cropped areas of pictures", size=21)]
    write("hidden-not-gone", "On the page you see only the boat, but the file still has the whole picture with the bin. Compress Pictures, with Delete cropped areas of pictures, takes the hidden part out of the file for good", p)

    # 9. What alt text does
    wave = lambda x, y: f'<path d="M{x} {y - 7}h7l10 -9v32l-10 -9h-7z" fill="{WD}"/><path d="M{x + 24} {y - 6}a10 10 0 0 1 0 13M{x + 31} {y - 13}a19 19 0 0 1 0 27" fill="none" stroke="{WD}" stroke-width="3"/>'
    p = [text(320, 38, "What does the listener hear?", size=26, bold=True)]
    for y, head, l, c in ((58, "No alt text", ("\u201cPicture\u201d",), RED), (244, "With alt text", ("\u201cPicture. A tree with", "red apples on a hill\u201d"), GREEN)):
        p += [box(20, y, 600, 170, c, rx=10, sw=2), pic("tree", 40, y + 16, 118, 138), left(182, y + 40, head, 22, bold=True), wave(184, y + 86), *[left(234, y + 93 + k * 28, t, 22, bold=True) for k, t in enumerate(l)], *([left(182, y + 146, "What is in it? Nobody knows.", 20)] if c is RED else [])]
    p.append(text(320, 450, "The exact words depend on the program.", size=20))
    write("what-alt-text-does", "The same picture of an apple tree. Without alt text, a screen reader can say only that there is a picture. With alt text, it says: a tree with red apples on a hill", p)

    # 10. Alt text or caption
    p = [text(320, 38, "Two texts, two jobs", size=26, bold=True), page(20, 58, 250, 330), pic("flower", 66, 80, 158, 190), *[left(40, 304 + k * 26, t, 19, italic=True, fill="#002060") for k, t in enumerate(("Figure 1 The first", "flower of the year"))]]
    p += [box(296, 58, 324, 156, BLUE, rx=10, sw=2), left(314, 92, "Alt text", 23, bold=True), left(314, 124, "Hidden on the page", 20), left(314, 152, "Says what the picture shows:", 20), left(314, 186, "\u201cA pink flower with two leaves\u201d", 19, italic=True),
          box(296, 232, 324, 156, GREEN, rx=10, sw=2), left(314, 266, "Caption", 23, bold=True), left(314, 298, "Shows under the picture", 20), left(314, 326, "Tells the reader more:", 20), left(314, 360, "\u201cThe first flower of the year\u201d", 19, italic=True), arrow("M296 318C280 330 262 322 240 312", color=GREEN[1], width=3), text(320, 436, "Good pages often need both.", size=23, bold=True)]
    write("alt-text-or-caption", "A page with a picture of a flower and the caption Figure 1 The first flower of the year. The alt text is hidden and says what the picture shows: a pink flower with two leaves. The caption shows under the picture and tells the reader more", p)

    # 11. Who owns a picture
    p = [text(320, 38, "Who decides about a picture?", size=26, bold=True)]
    for k, (n, a, b) in enumerate((("kite", "You draw it", "You decide."), ("sun", "Rosa takes it", "Rosa decides."), ("cat", "You find it online", "The maker decides."))):
        x = 14 + k * 208
        col = (GREEN, BLUE, AMBER)[k]
        w = 100 if n == "kite" else 134
        p += [box(x, 60, 196, 260, col, rx=10, sw=2), pic(n, x + 98 - w / 2, 80, w, 134), text(x + 98, 250, a, size=20, bold=True), text(x + 98, 284, b, size=20)]
    p += [box(30, 340, 580, 118, GREY, rx=10, sw=2), text(320, 374, "This is copyright.", size=23, bold=True), text(320, 406, "It starts when the picture is made,", size=21), text(320, 436, "even if there is no \u00a9 sign.", size=21)]
    write("who-decides-about-a-picture", "Three pictures. If you draw it, you decide who may use it. If Rosa takes a photo, Rosa decides. If you find a picture online, its maker decides. This is copyright, and it starts when the picture is made, even without a copyright sign", p)

    # 12. May I use it?
    p = [text(320, 38, "May I use this picture?", size=26, bold=True)]
    for k, (a, b, c) in enumerate((("Your own photo or drawing", "Yes", GREEN), ("The maker says yes to you", "Yes, as you agreed", GREEN), ("Licence: CC0", "Yes, no credit needed", GREEN), ("Licence: CC BY", "Yes, with credit", BLUE), ("No licence that you can find", "No. Ask first", RED))):
        y = 58 + k * 66
        p += [box(20, y, 600, 56, c, rx=8, sw=2), left(38, y + 36, a, 21), text(602, y + 36, b, size=21, bold=True, anchor="end", fill=c[1])]
    p += [text(320, 420, "A credit line:", size=20), text(320, 452, "Bicycle by Rosa Lind, CC BY 4.0", size=22, bold=True)]
    write("may-i-use-this-picture", "Five cases. Your own photo or drawing: yes. The maker says yes to you: yes. Licence CC0: yes, and no credit is needed. Licence CC BY: yes, with credit. No licence that you can find: no, ask first. Below is a credit line: Bicycle by Rosa Lind, CC BY 4.0", p)


def section_7():
    left = lambda x, y, s, size=22, **kw: text(x, y, s, size=size, anchor="start", **kw)
    tick = lambda x, y: f'<path d="M{x} {y}l8 9l15 -20" fill="none" stroke="{GREEN[1]}" stroke-width="5" stroke-linecap="round"/>'
    cross = lambda x, y: f'<path d="M{x} {y - 10}l18 18M{x + 18} {y - 10}l-18 18" stroke="{RED[1]}" stroke-width="5" stroke-linecap="round"/>'

    def grid(x, y, widths, rows, h=40, size=20, head="#d6e6f5", fills=None, right=(), lw=2):   # a table: rows of words, the top row bold and shaded. fills: {(row, column): colour}
        out, fills = [], fills or {}
        for r, row in enumerate(rows):
            cx = x
            for c, (w, t) in enumerate(zip(widths, row)):
                top = r == 0 and head
                out.append(f'<rect x="{cx}" y="{y + r * h}" width="{w}" height="{h}" fill="{fills.get((r, c), head if top else "#ffffff")}" stroke="{LINE}" stroke-width="{lw}"/>')
                if t:
                    out.append(text(cx + w - 10, y + r * h + h / 2 + 7, t, size=size, anchor="end", bold=bool(top)) if c in right and r else left(cx + 10, y + r * h + h / 2 + 7, t, size, bold=bool(top)))
                cx += w
        return out

    # Course page picture
    write("section-7-tables", "A page with the title My Week above a table. The top row is shaded and says Day, Club and Time, and one cell has a blue frame around it", [
        page(40, 16, 400, 308), left(64, 70, "My Week", 32, bold=True), *grid(64, 96, (120, 130, 102), [("Day", "Club", "Time"), ("Monday", "Chess", "4:00"), ("Tuesday", "Swimming", "5:30"), ("Friday", "Drama", "4:15")], h=48, size=21),
        f'<rect x="184" y="192" width="130" height="48" fill="none" stroke="{WD}" stroke-width="5"/>'], h=340, w=480)

    # 1. When a table helps
    p = [text(320, 38, "Which one is easier to read?", size=26, bold=True), box(20, 58, 270, 300, AMBER, rx=10, sw=2), *lines(38, 98, ["Chess is on Monday", "in Room 4. Art is on", "Tuesday in Room 12.", "Drama is on Friday,", "and it is in the hall."], size=22, gap=36), text(155, 332, "Long to search", size=21, bold=True, fill=AMBER[1]),
         *grid(312, 74, (98, 110, 100), [("Club", "Day", "Room"), ("Chess", "Monday", "4"), ("Art", "Tuesday", "12"), ("Drama", "Friday", "Hall")], h=52), text(466, 332, "Quick to search", size=21, bold=True, fill=GREEN[1]),
         box(20, 378, 600, 82, BLUE, rx=10), text(320, 412, "Each club has the same kinds of facts:", size=22, bold=True), text(320, 442, "a day and a room. So a table helps.", size=22)]
    write("when-a-table-helps", "The same facts twice. As sentences, the days and rooms of three clubs are long to search. In a table with the columns Club, Day and Room, they are quick to search", p)

    # 2. The parts of a table
    p = [text(320, 38, "The parts of a table", size=26, bold=True), *grid(150, 108, (150, 150, 150), [("Pet", "Age", "Food"), ("Rabbit", "3", "Hay"), ("Parrot", "12", "Seeds"), ("Cat", "7", "Fish")], h=58, size=22, head=None, fills={(1, 0): "#fef3c7", (1, 1): "#fef3c7", (1, 2): "#fef3c7", (0, 2): "#dbeafe", (2, 2): "#dbeafe", (3, 2): "#dbeafe", (3, 0): "#bbf7d0"}),
         left(24, 202, "Row", 24, bold=True, fill=AMBER[1]), arrow("M82 194H142", color=AMBER[1], width=4), text(525, 72, "Column", size=24, bold=True, fill=BLUE[1]), arrow("M525 80V102", color=BLUE[1], width=4), left(24, 318, "Cell", 24, bold=True, fill=GREEN[1]), arrow("M82 310H142", color=GREEN[1], width=4),
         text(320, 386, "A row goes across. A column goes down.", size=22, bold=True), text(320, 420, "A cell is one box.", size=22), text(320, 454, "This table has 4 rows and 3 columns.", size=22)]
    write("parts-of-a-table", "A table with 4 rows and 3 columns. An arrow points to a row, which goes across. An arrow points to a column, which goes down. An arrow points to one cell, which is one box", p)

    # 3. Insert > Table
    p = [text(320, 38, "Insert, Table, then point", size=26, bold=True), box(24, 62, 270, 330, GREY, rx=8, sw=2), text(159, 96, "3x4 Table", size=22, bold=True)]
    p += [f'<rect x="{44 + c * 40}" y="{112 + r * 38}" width="32" height="30" fill="{"#ffd9a8" if c < 3 and r < 4 else "#ffffff"}" stroke="{"#b45309" if c < 3 and r < 4 else "#64748b"}" stroke-width="2"/>' for r in range(7) for c in range(6)]
    p += [f'<path d="M142 244v34l8 -8l7 15l7 -3l-7 -15h12z" fill="#ffffff" stroke="{LINE}" stroke-width="2.5"/>', arrow("M304 226H346", width=5), page(356, 62, 262, 330), *grid(376, 104, (74, 74, 74), [("", "", "")] * 4, h=44, head=None), cursor(384, 134, 28),
          text(487, 320, "3 columns", size=22, bold=True), text(487, 350, "4 rows", size=22, bold=True), box(40, 408, 560, 54, BLUE, rx=10), text(320, 443, "Word says the columns first, then the rows.", size=22, bold=True)]
    write("insert-a-table-grid", "The small squares under Insert, Table. The pointer is on the square three across and four down, and Word says 3x4 Table. The new table has 3 columns and 4 rows", p)

    # 4. The Tab key
    p = [text(320, 38, "Tab goes to the next cell", size=26, bold=True), *grid(110, 70, (140, 140, 140), [("Name", "Food", "Drink"), ("Omar", "Rice", "Water"), ("Lena", "Fruit", "Tea")], h=66, size=22, head=None)]
    for r in range(3):
        for c in range(3):
            p += [f'<circle cx="{226 + c * 140}" cy="{114 + r * 66}" r="15" fill="{WD}"/>', text(226 + c * 140, 120 + r * 66, str(r * 3 + c + 1), size=18, bold=True, fill="#ffffff")]
    p += [*grid(110, 268, (140, 140, 140), [("", "", "")], h=56, head=None, fills={(0, c): "#dcfce7" for c in range(3)}), text(320, 303, "a new row", size=22, bold=True, fill=GREEN[1]), arrow("M530 252h40v44H542", color=GREEN[1], width=4),
          *key(84, 348, "Tab", 90), left(192, 379, "Next cell. In the last cell: a new row", 21), *key(24, 412, "Shift", 80), left(112, 443, "+", 24), *key(136, 412, "Tab", 80), left(234, 443, "The cell before", 21)]
    write("tab-between-cells", "A table with the cells numbered 1 to 9. The Tab key goes from cell to cell in that order, along each row and then to the next row. In the last cell, Tab makes a new row. Shift and Tab together go back to the cell before", p)

    # 5. Above, below, left, right
    p = [text(320, 38, "Where does the new one go?", size=26, bold=True), *grid(214, 176, (72, 72, 72), [("", "", ""), ("", "", ""), ("", "", "")], h=44, head=None, fills={(1, 1): "#dbeafe"}), cursor(294, 250, 28)]
    p += [f'<rect x="214" y="{y}" width="216" height="34" fill="#dcfce7" stroke="{GREEN[1]}" stroke-width="3"/>' for y in (126, 324)] + [f'<rect x="{x}" y="176" width="46" height="132" fill="#fef3c7" stroke="{AMBER[1]}" stroke-width="3"/>' for x in (154, 444)]
    p += [text(320, 106, "Insert Above", size=23, bold=True, fill=GREEN[1]), text(320, 390, "Insert Below", size=23, bold=True, fill=GREEN[1]), text(78, 236, "Insert", size=23, bold=True, fill=AMBER[1]), text(78, 264, "Left", size=23, bold=True, fill=AMBER[1]), text(562, 236, "Insert", size=23, bold=True, fill=AMBER[1]), text(562, 264, "Right", size=23, bold=True, fill=AMBER[1]),
          box(40, 408, 560, 54, BLUE, rx=10), text(320, 443, "It all starts from the cell with the cursor.", size=22, bold=True)]
    write("insert-rows-and-columns", "The cursor is in the middle cell of a table. Insert Above and Insert Below add a row. Insert Left and Insert Right add a column. All four start from the cell with the cursor", p)

    # 6. Delete key or Delete Rows
    T0 = [("Team", "Goals"), ("Foxes", "3"), ("Owls", "1"), ("Bears", "2")]
    p = [text(320, 38, "Two kinds of delete", size=26, bold=True), text(320, 72, "The row Owls is selected.", size=21)]
    for x, head, rows, a, b, col in ((24, "Delete key", [*T0[:2], ("", ""), T0[3]], "The words go.", "The row stays.", AMBER), (334, "Delete Rows", [*T0[:2], T0[3]], "The words go.", "The row goes too.", GREEN)):
        p += [box(x, 90, 282, 286, col, rx=10, sw=2), text(x + 141, 126, head, size=23, bold=True), *grid(x + 41, 142, (110, 90), rows, h=38), text(x + 141, 326, a, size=21), text(x + 141, 356, b, size=21, bold=True)]
    p += [box(40, 394, 560, 66, BLUE, rx=10), text(320, 434, "To remove a row: Table Layout, Delete", size=22, bold=True)]
    write("delete-key-or-delete-rows", "Two copies of a table of teams. With the Delete key, the words in the row go, but an empty row stays. With Delete Rows, the whole row goes", p)

    # 7. A header row
    p = [text(320, 38, "What do these numbers mean?", size=26, bold=True), text(166, 78, "No header row", size=22, bold=True, fill=RED[1]), text(476, 78, "With a header row", size=22, bold=True, fill=GREEN[1]), *grid(44, 144, (110, 66, 66), [("Oak", "20", "150"), ("Birch", "15", "60"), ("Pine", "30", "200")], h=48, head=None),
         *grid(326, 96, (84, 126, 84), [("Tree", "Height (m)", "Age"), ("Oak", "20", "150"), ("Birch", "15", "60"), ("Pine", "30", "200")], h=48), text(166, 326, "Metres? Years?", size=21), text(476, 326, "20 metres high, 150 years old", size=21),
         box(24, 350, 592, 112, BLUE, rx=10), text(320, 384, "Switch on Header Row, too.", size=22, bold=True), text(320, 416, "Then Word knows that the top row is a header,", size=21), text(320, 444, "and a screen reader can use it.", size=21)]
    write("a-header-row", "The same table about trees twice. Without a header row, nobody knows what the numbers mean. With the header row Tree, Height in metres and Age, it is clear", p)

    # 8. Shading and contrast
    p = [text(320, 38, "Can you read the top row?", size=26, bold=True)]
    for k, (bg, fg, note, good) in enumerate((("#0070c0", "#1f1f1f", "Black on blue", False), ("#d6e6f5", "#1f1f1f", "Dark text, light shading", True), ("#002060", "#ffffff", "White text, dark shading", True))):
        y = 62 + k * 112
        p += [f'<rect x="24" y="{y}" width="300" height="46" fill="{bg}" stroke="{LINE}" stroke-width="2"/>', f'<rect x="24" y="{y + 46}" width="300" height="42" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>', f'<path d="M184 {y}v88" stroke="{LINE}" stroke-width="2"/>',
              left(38, y + 31, "Ticket", 23, bold=True, fill=fg), left(198, y + 31, "Price", 23, bold=True, fill=fg), left(38, y + 75, "Child", 21), left(198, y + 75, "2.50", 21), tick(344, y + 48) if good else cross(346, y + 46), left(384, y + 53, note, 21, bold=True)]
    p += [box(40, 402, 560, 58, BLUE, rx=10), text(320, 438, "The more contrast, the easier it is to read.", size=22, bold=True)]
    write("shading-and-contrast", "Three tables with a shaded top row. Black text on blue is hard to read. Dark text on light shading and white text on dark shading are easy to read", p)

    # 9. Column width
    p = [text(320, 38, "Give the words enough room", size=26, bold=True), text(120, 78, "Too narrow", size=22, bold=True, fill=RED[1]), text(460, 78, "Wide enough", size=22, bold=True, fill=GREEN[1])]
    p += [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{LINE}" stroke-width="2"/>' for x, w in ((30, 90), (120, 90)) for y, h, f in ((94, 66, "#d6e6f5"), (160, 66, "#ffffff"), (226, 66, "#ffffff"))]
    p += [left(38, 122, "Subje", 22, bold=True), left(38, 148, "ct", 22, bold=True), left(128, 134, "Room", 22, bold=True), left(38, 188, "Geogr", 22), left(38, 214, "aphy", 22), left(128, 200, "7", 22), left(38, 254, "Mathe", 22), left(38, 280, "matics", 22), left(128, 266, "12", 22), arrow("M232 190H286", width=5),
          *grid(310, 94, (190, 110), [("Subject", "Room"), ("Geography", "7"), ("Mathematics", "12")], h=50, size=22), f'<path d="M500 90V252" stroke="{WD}" stroke-width="4" stroke-dasharray="8 6"/>', arrow("M494 268H460", color=WD, width=4), arrow("M506 268H540", color=WD, width=4),
          box(24, 312, 592, 148, GREY, rx=10, sw=2), text(320, 346, "Three ways to change the width:", size=22, bold=True), text(320, 380, "1. Drag the line between two columns.", size=21), text(320, 412, "2. Type a number in the Width box.", size=21), text(320, 444, "3. Click AutoFit Contents.", size=21)]
    write("make-a-column-wider", "A table with narrow columns, where the words Subject, Geography and Mathematics break in two. In the second table the column is wide enough. You can drag the line between two columns, type a width, or use AutoFit Contents", p)

    # 10. Words left, numbers right
    R = [("Town", "People"), ("Ashby", "950"), ("Lowmere", "12,400"), ("Port Hale", "3,075")]
    p = [text(320, 38, "Words left, numbers right", size=26, bold=True), text(166, 80, "Numbers on the left", size=21, bold=True, fill=AMBER[1]), text(476, 80, "Numbers on the right", size=21, bold=True, fill=GREEN[1]), *grid(34, 96, (134, 130), R, h=50, size=22), *grid(344, 96, (134, 130), R, h=50, size=22, right=(1,)),
         f'<path d="M598 300v22" stroke="{GREEN[1]}" stroke-width="4"/>', text(476, 330, "The ends line up", size=21), text(166, 330, "Which is biggest?", size=21), box(30, 352, 580, 114, BLUE, rx=10), text(320, 390, "Ones are under ones, and tens under tens.", size=22, bold=True), text(320, 424, "The longest number is the biggest,", size=21), text(320, 450, "and you can see it at once.", size=21)]
    write("words-left-numbers-right", "The same table of towns twice. With the numbers on the left, they are hard to compare. With the numbers on the right, their ends line up, and you can see at once that Lowmere has the most people", p)

    # 11. Merge and split
    H = [("Time", "Mon", "Tue", "Wed"), ("11:00", "Art", "Music", "Art"), ("12:00", "Lunch", "", ""), ("13:00", "Sport", "Art", "Sport")]
    p = [text(320, 38, "Merge Cells and Split Cells", size=26, bold=True), *grid(16, 96, (62, 68, 68, 62), H, h=44, size=19, fills={(2, c): "#fef3c7" for c in (1, 2, 3)}), *grid(364, 96, (62, 68, 68, 62), H, h=44, size=19), f'<rect x="426" y="184" width="198" height="44" fill="#bbf7d0" stroke="{LINE}" stroke-width="2"/>', text(525, 213, "Lunch", size=20),
         arrow("M284 160H356", color=GREEN[1], width=5), text(320, 136, "Merge", size=20, bold=True, fill=GREEN[1]), arrow("M356 226H284", color=AMBER[1], width=5), text(320, 256, "Split", size=20, bold=True, fill=AMBER[1]), text(146, 300, "3 cells", size=22, bold=True), text(494, 300, "1 cell", size=22, bold=True),
         box(24, 326, 592, 134, GREY, rx=10, sw=2), text(320, 362, "Lunch is at the same time every day,", size=22), text(320, 394, "so one big cell can say it once.", size=22), text(320, 434, "Select the cells first, then click Merge Cells.", size=22, bold=True)]
    write("merge-and-split-cells", "A plan for three days. The word Lunch is in the first of three cells. Merge Cells makes one big cell for Lunch across the three days. Split Cells makes three cells again", p)

    # 12. When not to merge
    p = [text(320, 38, "Where does the title go?", size=26, bold=True)]
    for x, col, head in ((20, RED, "In a merged row"), (332, GREEN, "Above the table")):
        p += [box(x, 58, 288, 286, col, rx=10, sw=2), text(x + 144, 92, head, size=22, bold=True)]
    p += [f'<rect x="44" y="110" width="240" height="44" fill="#fef3c7" stroke="{LINE}" stroke-width="2"/>', text(164, 139, "Club Times", size=22, bold=True), *grid(44, 154, (120, 120), [("Club", "Time"), ("Chess", "4:00"), ("Art", "5:30")], h=42, size=21), left(356, 142, "Club Times", 24, bold=True), *grid(356, 158, (120, 120), [("Club", "Time"), ("Chess", "4:00"), ("Art", "5:30")], h=42, size=21), cross(155, 316), tick(464, 312),
          box(20, 356, 600, 110, BLUE, rx=10), text(320, 392, "A screen reader counts the cells in each row.", size=22, bold=True), text(320, 426, "A merged cell can make it lose its place.", size=21), text(320, 451, "A title above the table does no harm.", size=21)]
    write("title-above-the-table", "Two ways to give a table a title. A title in a merged top row can confuse a screen reader, because it counts the cells. A title on its own line above the table is better", p)


def section_8():
    left = lambda x, y, s, size=20, **kw: text(x, y, s, size=size, anchor="start", **kw)
    bars = lambda x, y, w, n, gap=16, short=0.6: "".join(f'<rect x="{x}" y="{y + k * gap}" width="{w * (short if k == n - 1 else 1):.0f}" height="6" rx="3" fill="#94a3b8"/>' for k in range(n))   # lines of text
    head = lambda x, y, w: f'<rect x="{x}" y="{y}" width="{w}" height="11" rx="3" fill="#0f4761"/>'
    dots = lambda x1, x2, y: f'<path d="M{x1} {y}H{x2}" stroke="{LINE}" stroke-width="2.5" stroke-dasharray="2 5"/>'

    # Course page picture
    write("section-8-pages-and-printing", "Three pages of one document side by side. The first has the title My Club and a contents list. Every page has a header and its own number: 1, 2 and 3", [
        *[x for k in range(3) for x in (page(22 + k * 148, 40, 138, 196), text(91 + k * 148, 62, "My Club", size=17, fill="#475569"), text(91 + k * 148, 226, str(k + 1), size=19, bold=True, fill=WD))],
        left(36, 96, "Contents", 19, bold=True, fill="#0f4761"), *[y for k, t in enumerate(("Join", "Play", "Rules")) for y in (left(36, 124 + k * 26, t, 17), dots(84, 128, 121 + k * 26), left(134, 124 + k * 26, str(k + 1), 17))],
        head(184, 84, 70), bars(184, 108, 110, 5), head(332, 84, 60), bars(332, 108, 110, 3),
        box(60, 262, 360, 52, BLUE, rx=10), text(240, 296, "Page by page", size=24, bold=True)], h=340, w=480)

    # 1. Size and orientation
    write("page-size-and-orientation", "On the left, a tall A4 page, 21 cm wide and 29.7 cm tall, is portrait. On the right, the same paper turned on its side is landscape. A smaller A5 page is half as big", [
        text(320, 36, "The same paper, two ways", size=26, bold=True), page(40, 60, 189, 267), head(64, 88, 90), bars(64, 116, 140, 9, 20), text(134, 354, "Portrait", size=23, bold=True, fill=WD), text(134, 380, "taller than it is wide", size=18),
        page(268, 60, 267, 189), head(292, 88, 110), bars(292, 116, 218, 5, 20), text(401, 276, "Landscape", size=23, bold=True, fill=WD), text(401, 302, "wider than it is tall", size=18),
        page(558, 114, 67, 95), text(592, 168, "A5", size=20, bold=True), text(592, 236, "half of", size=17), text(592, 257, "A4", size=17),
        box(268, 326, 357, 62, GREY, rx=10, sw=2), text(446, 352, "A4 paper: 21 cm x 29.7 cm", size=20, bold=True), text(446, 377, "USA and Canada: Letter", size=18),
        box(40, 408, 585, 54, BLUE, rx=10), text(332, 442, "Portrait for letters. Landscape for wide tables and signs.", size=20, bold=True)])

    # 2. Margins
    p = [text(320, 36, "Margins are the empty space", size=26, bold=True)]
    for x, name, m in ((30, "Narrow", 12), (236, "Normal", 23), (442, "Wide", 46)):
        t = 12 if name == "Narrow" else 23
        p += [page(x, 58, 168, 238), f'<rect x="{x + m}" y="{58 + t}" width="{168 - 2 * m}" height="{238 - 2 * t}" fill="#dbeafe" stroke="{WD}" stroke-width="2" stroke-dasharray="6 4"/>', bars(x + m + 6, 58 + t + 12, 168 - 2 * m - 12, {"Narrow": 5, "Normal": 6, "Wide": 9}[name], 20), text(x + 84, 326, name, size=22, bold=True)]
    p += [text(114, 352, "1.27 cm", size=18), text(320, 352, "2.54 cm", size=18), text(526, 352, "5.08 cm at the sides", size=18), box(40, 376, 560, 84, AMBER, rx=10), text(320, 410, "The text stays inside the blue box.", size=21, bold=True), text(320, 440, "Wide margins: short lines, and more of them", size=20)]
    write("margins-around-the-text", "Three pages with the same text. Narrow margins of 1.27 cm leave a big box for the text. Normal margins are 2.54 cm. Wide margins, 5.08 cm at the sides, leave a thin box, so the lines are short and there are more of them", p)

    # 3. Page break or Enter
    p = [text(320, 36, "You add three lines to page 1", size=26, bold=True), text(166, 70, "With a page break", size=21, bold=True, fill=GREEN[1]), text(474, 70, "With lots of Enters", size=21, bold=True, fill=RED[1])]
    for x, good in ((30, True), (338, False)):
        p += [page(x, 84, 130, 184), head(x + 14, 102, 50), bars(x + 14, 124, 102, 2), "".join(f'<rect x="{x + 14}" y="{156 + k * 16}" width="102" height="6" rx="3" fill="#f59e0b"/>' for k in range(3)), page(x + 142, 84, 130, 184)]
        p += [f'<path d="M{x + 12} 216H{x + 118}" stroke="{WD}" stroke-width="3" stroke-dasharray="4 4"/>', text(x + 65, 240, "Page Break", size=17, fill=WD), head(x + 156, 102, 70), bars(x + 156, 124, 102, 3)] if good else ["".join(left(x + 16, 214 + k * 17, "\u00b6", 17, fill="#b91c1c") for k in range(3)), "".join(left(x + 158, 116 + k * 20, "\u00b6", 17, fill="#b91c1c") for k in range(3)), head(x + 156, 168, 70), bars(x + 156, 190, 102, 3)]
    p += [text(166, 298, "Part 2 stays at the top", size=20), text(474, 298, "Part 2 moves down", size=20), *key(196, 326, "Ctrl", 80), text(296, 358, "+", size=26, bold=True), *key(316, 326, "Enter", 100), text(306, 402, "starts a new page", size=20), box(40, 416, 560, 48, GREEN, rx=10), text(320, 447, "A page break keeps its place", size=21, bold=True)]
    write("page-break-or-enter", "Three new lines are added to page 1. With a page break, part 2 stays at the top of page 2. With many empty lines made by Enter, part 2 moves down page 2. Ctrl and Enter together make a page break", p)

    # 4. Two kinds
    write("two-kinds-of-page-break", "Left: page 1 is full, so Word starts page 2 by itself. This is an automatic page break. Right: page 1 is half empty, and you add a page break. It can be deleted", [
        text(320, 36, "Two kinds of page break", size=26, bold=True), text(166, 74, "Automatic", size=22, bold=True, fill=AMBER[1]), text(474, 74, "Yours", size=22, bold=True, fill=WD),
        page(30, 88, 130, 184), bars(44, 106, 102, 10, 16, 1), page(172, 88, 130, 184), bars(186, 106, 102, 4), page(338, 88, 130, 184), bars(352, 106, 102, 3), f'<path d="M350 166H456" stroke="{WD}" stroke-width="3" stroke-dasharray="4 4"/>', text(403, 190, "Page Break", size=17, fill=WD), page(480, 88, 130, 184), bars(494, 106, 102, 4),
        text(166, 304, "The page is full.", size=20), text(166, 332, "Word starts a new one.", size=20), text(474, 304, "You press Ctrl + Enter.", size=20), text(474, 332, "You can delete it.", size=20),
        box(40, 360, 560, 100, BLUE, rx=10), text(320, 398, "Click \u00b6 on the Home tab to see your page breaks.", size=20, bold=True), text(320, 432, "Then you can select one and delete it.", size=20)])

    # 5. Header and footer
    write("header-and-footer", "A page with three parts. The header is at the top and says My Travel Diary. The main text is in the middle. The footer is at the bottom and says Rosa", [
        text(320, 36, "The parts of a page", size=26, bold=True), page(60, 56, 290, 346), f'<rect x="78" y="68" width="254" height="40" rx="4" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="2" stroke-dasharray="6 4"/>', left(90, 95, "My Travel Diary", 20),
        left(90, 150, "Day 1", 24, bold=True, fill="#0f4761"), bars(90, 172, 230, 8, 20), f'<rect x="78" y="350" width="254" height="40" rx="4" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="2" stroke-dasharray="6 4"/>', left(90, 377, "Rosa", 20),
        left(420, 86, "Header", 24, bold=True, fill=AMBER[1]), left(420, 112, "every page", 19), arrow("M410 88H344", color=AMBER[1], width=4), left(420, 232, "Main text", 24, bold=True, fill=WD), left(420, 258, "different on", 19), left(420, 282, "each page", 19), arrow("M410 234H336", color=WD, width=4),
        left(420, 368, "Footer", 24, bold=True, fill=GREEN[1]), left(420, 394, "every page", 19), arrow("M410 370H344", color=GREEN[1], width=4), box(40, 418, 560, 46, BLUE, rx=10), text(320, 448, "Double-click the top or bottom to open it", size=21, bold=True)])

    # 6. Once
    p = [text(320, 36, "Type it once", size=26, bold=True)]
    for k in range(3):
        x = 40 + k * 196
        p += [page(x, 150, 168, 220), f'<rect x="{x + 12}" y="160" width="144" height="32" rx="4" fill="{AMBER[0]}"/>', text(x + 84, 183, "Party Guide", size=20, bold=True), head(x + 18, 212, 80), bars(x + 18, 236, 132, 5, 20), text(x + 84, 396, f"Page {k + 1}", size=19)]
    p += [box(200, 56, 240, 48, AMBER, rx=10), text(320, 88, "Party Guide", size=22, bold=True), *[arrow(f"M320 104L{124 + k * 196} 146", color=AMBER[1], width=4) for k in range(3)], box(40, 412, 560, 50, GREEN, rx=10), text(320, 444, "Change it once, and it changes on every page", size=21, bold=True)]
    write("one-header-every-page", "The words Party Guide are typed once in the header. Arrows go to three pages, and all of them have Party Guide at the top", p)

    # 7. A field
    p = [text(320, 36, "One field, a different number on each page", size=25, bold=True)]
    for k, m in enumerate(("Spring", "Summer", "Autumn")):
        x = 40 + k * 196
        p += [page(x, 62, 168, 220), left(x + 18, 98, m, 22, bold=True, fill="#0f4761"), bars(x + 18, 116, 132, 5, 20), f'<circle cx="{x + 84}" cy="258" r="18" fill="{BLUE[0]}" stroke="{WD}" stroke-width="3"/>', text(x + 84, 265, str(k + 1), size=21, bold=True)]
    p += [box(180, 316, 280, 48, BLUE, rx=10), text(320, 347, "Page number (a field)", size=21, bold=True), *[arrow(f"M{240 + k * 80} 316L{124 + k * 196} 284", color=WD, width=4) for k in range(3)], box(40, 386, 560, 76, GREY, rx=10, sw=2), text(320, 418, "If you type 1 in the footer, every page says 1.", size=20), text(320, 446, "A field counts for you.", size=20, bold=True)]
    write("a-page-number-is-a-field", "Three pages called Spring, Summer and Autumn. One page number field gives them the numbers 1, 2 and 3. If you type the number 1 in the footer, every page says 1", p)

    # 8. Counting again
    p = [text(320, 36, "You add a page. Word counts again.", size=26, bold=True)]
    for y, names, new in ((62, ("Breakfast", "Dinner"), None), (262, ("Breakfast", "Lunch", "Dinner"), 1)):
        x0 = 320 - len(names) * 85
        for k, m in enumerate(names):
            x = x0 + k * 170
            p += [page(x + 10, y, 150, 130), text(x + 85, y + 36, m, size=22, bold=True, fill="#0f4761"), bars(x + 28, y + 52, 114, 2), text(x + 85, y + 116, str(k + 1), size=24, bold=True, fill=GREEN[1] if new and k else WD)]
            if new == k:
                p.append(f'<rect x="{x + 4}" y="{y - 6}" width="162" height="142" rx="6" fill="none" stroke="{AMBER[1]}" stroke-width="4" stroke-dasharray="8 5"/>')
    p += [arrow("M320 200V248", width=5), left(340, 232, "a new page", 20, fill=AMBER[1], bold=True), box(40, 414, 560, 48, GREEN, rx=10), text(320, 445, "Dinner was page 2. Now it is page 3.", size=21, bold=True)]
    write("page-numbers-count-again", "Before: Breakfast is page 1 and Dinner is page 2. A new page called Lunch is added between them. After: Lunch is page 2 and Dinner is page 3", p)

    # 9. From headings
    p = [text(320, 36, "Word makes the list from your headings", size=25, bold=True), page(24, 66, 250, 250), left(46, 106, "Contents", 24, bold=True, fill="#0f4761")]
    for k, (t, n) in enumerate((("The Library", 1), ("Science Rooms", 2), ("The Hall", 3))):
        p += [left(46, 150 + k * 44, t, 20), dots(62 + len(t) * 10, 236, 146 + k * 44), left(242, 150 + k * 44, str(n), 20, bold=True), page(400, 62 + k * 92, 200, 80), left(414, 94 + k * 92, t, 20, bold=True, fill="#0f4761"), bars(414, 106 + k * 92, 160, 2), text(584, 134 + k * 92, str(n), size=19, bold=True), arrow(f"M394 {100 + k * 92}L282 {144 + k * 44}", color=WD, width=4)]
    p += [box(40, 356, 560, 104, BLUE, rx=10), text(320, 390, "1. Give each part the style Heading 1 or Heading 2.", size=20), text(320, 418, "2. Click References, then Table of Contents.", size=20), text(320, 446, "Bold text is not a heading, so it is not in the list.", size=19, bold=True)]
    write("contents-list-from-headings", "Three pages have the headings The Library, Science Rooms and The Hall. Arrows go from each heading to a line in the contents list, which shows its page number: 1, 2 and 3", p)

    # 10. Update
    p = [text(320, 36, "Trains is now Trains and Trams, on page 3", size=24, bold=True)]
    for x, title, rows, col, note in ((20, "Before", (("Buses", 1), ("Trains", 2)), GREY, "the old words"), (226, "Numbers only", (("Buses", 1), ("Trains", 3)), AMBER, "only the numbers"), (432, "Entire table", (("Buses", 1), ("Trams...", 3)), GREEN, "words and numbers")):
        if x == 432:
            rows = (("Buses", 1), ("Trains and", ""), ("Trams", 3))
        p += [box(x, 62, 188, 46, col, rx=8, sw=2), text(x + 94, 92, title, size=20, bold=True), page(x, 118, 188, 168), left(x + 16, 150, "Contents", 20, bold=True, fill="#0f4761")]
        p += [z for k, (t, n) in enumerate(rows) for z in (left(x + 16, 184 + k * (34 if len(rows) == 2 else 28), t, 19), dots(x + 26 + len(t) * 10, x + 150, 180 + k * (34 if len(rows) == 2 else 28)) if n else "", left(x + 158, 184 + k * (34 if len(rows) == 2 else 28), str(n), 19, bold=True))]
        p.append(text(x + 94, 312, note, size=18))
    p += [box(40, 336, 560, 124, BLUE, rx=10), text(320, 370, "The list does not change by itself.", size=21, bold=True), text(320, 402, "Click Update Table. For new or changed headings,", size=20), text(320, 430, "choose Update entire table.", size=20)]
    write("update-the-contents-list", "The heading Trains was changed to Trains and Trams, and it moved from page 2 to page 3. The old list says Trains, page 2. Update page numbers only gives Trains, page 3. Update entire table gives Trains and Trams, page 3", p)

    # 11. Print preview
    p = [text(320, 36, "Look before you print", size=26, bold=True), f'<rect x="24" y="56" width="592" height="318" rx="8" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>', left(48, 98, "Print", 26, bold=True), left(48, 142, "Copies", 20), box(140, 118, 60, 34, PAPER, rx=4, sw=2), text(170, 142, "1", size=20),
         left(48, 194, "Pages", 20), box(140, 170, 90, 34, PAPER, rx=4, sw=2), text(185, 194, "2-3", size=20), box(48, 230, 120, 46, GREEN, rx=8), text(108, 260, "Print", size=21, bold=True),
         page(330, 74, 176, 248), text(418, 100, "Sports Day", size=18, fill="#475569"), head(350, 118, 90), bars(350, 142, 136, 6, 20), text(418, 310, "2", size=18, bold=True), text(418, 354, "\u25c0  Page 2 of 3  \u25b6", size=20, bold=True),
         box(24, 390, 592, 74, AMBER, rx=10), text(320, 420, "Check every page with the arrows.", size=20, bold=True), text(320, 448, "2-3 prints pages 2 and 3. 1, 3 prints pages 1 and 3.", size=20)]
    write("print-preview", "The Print screen. On the left: 1 copy, pages 2-3 and the Print button. On the right: a picture of page 2 as it will look on paper, with arrows to go to the other pages", p)

    # 12. .docx or PDF
    p = [text(320, 36, "Two files, two jobs", size=26, bold=True)]
    for x, name, col, rows in ((30, "menu.docx", BLUE, ("For you", "Easy to change", "Can look different on", "another computer")), (330, "menu.pdf", RED, ("For other people", "Keeps its layout", "Looks the same on", "most devices"))):
        p += [box(x, 58, 280, 306, col, rx=12), page(x + 85, 76, 110, 130), head(x + 99, 96, 60), bars(x + 99, 118, 82, 3), f'<rect x="{x + 85}" y="172" width="110" height="34" fill="{col[1]}"/>', text(x + 140, 196, "Word" if "docx" in name else "PDF", size=20, bold=True, fill="#ffffff"), text(x + 140, 238, name, size=22, bold=True), *[text(x + 140, 270 + k * 28, t, size=19, bold=k == 0) for k, t in enumerate(rows)]]
    p += [box(40, 386, 560, 76, GREEN, rx=10), text(320, 418, "Keep the .docx file. Share the PDF.", size=22, bold=True), text(320, 446, "File, Save As, then choose PDF", size=20)]
    write("word-file-or-pdf", "Two files. menu.docx is for you: it is easy to change, but it can look different on another computer. menu.pdf is for other people: it keeps its layout and looks the same on most devices", p)


def section_9():
    left = lambda x, y, s, size=20, **kw: text(x, y, s, size=size, anchor="start", **kw)
    bars = lambda x, y, w, n, gap=16, short=0.6: "".join(f'<rect x="{x}" y="{y + k * gap}" width="{w * (short if k == n - 1 else 1):.0f}" height="6" rx="3" fill="#94a3b8"/>' for k in range(n))   # lines of text
    head = lambda x, y, w: f'<rect x="{x}" y="{y}" width="{w}" height="11" rx="3" fill="#0f4761"/>'
    dots = lambda x1, x2, y: f'<path d="M{x1} {y}H{x2}" stroke="{LINE}" stroke-width="2.5" stroke-dasharray="2 5"/>'
    TEAL = "#0f4761"

    def tower(x, y, w, h):   # a small picture of a lighthouse
        c, u = x + w / 2, h / 100
        return "".join([f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#bfe3f5"/>', f'<rect x="{x}" y="{y + 82 * u}" width="{w}" height="{18 * u}" fill="#2b7bb0"/>', f'<path d="M{c - 9 * u} {y + 30 * u}H{c + 9 * u}L{c + 14 * u} {y + 86 * u}H{c - 14 * u}Z" fill="#ffffff"/>',
                        *[f'<path d="M{c - (10 + k * 2.4) * u} {y + (38 + k * 22) * u}H{c + (10 + k * 2.4) * u}V{y + (49 + k * 22) * u}H{c - (10 + k * 2.4) * u}Z" fill="#d64545"/>' for k in range(2)], f'<rect x="{c - 7 * u}" y="{y + 18 * u}" width="{14 * u}" height="{12 * u}" fill="#ffe066"/>', f'<path d="M{c - 10 * u} {y + 18 * u}H{c + 10 * u}L{c} {y + 6 * u}Z" fill="#d64545"/>'])

    def grid(x, y, w, h, rows, cols):   # a small table with a light blue top row
        return "".join([f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff"/>', f'<rect x="{x}" y="{y}" width="{w}" height="{h / rows}" fill="#d6e6f5"/>', f'<path d="' + "".join(f"M{x} {y + h * k / rows}H{x + w}" for k in range(rows + 1)) + "".join(f"M{x + w * k / cols} {y}V{y + h}" for k in range(cols + 1)) + f'" stroke="{LINE}" stroke-width="2" fill="none"/>'])

    # Course page picture
    write("section-9-local-area-guide", "A guide called Gull Point with a contents list, a picture of a lighthouse beside some text, a small table and a page number", [
        page(40, 24, 188, 236), left(56, 62, "Gull Point", 24, bold=True), left(56, 96, "Contents", 19, bold=True, fill=TEAL), *[y for k, t in enumerate(("Places", "Travel", "Safety")) for y in (left(56, 126 + k * 28, t, 18), dots(120, 194, 122 + k * 28), left(200, 126 + k * 28, str((2, 3, 3)[k]), 18))], text(134, 250, "1", size=19, bold=True, fill=WD),
        page(252, 24, 188, 236), head(268, 44, 90), bars(268, 70, 82, 5), tower(362, 44, 62, 90), head(268, 154, 70), grid(268, 176, 156, 48, 3, 3), text(346, 250, "2", size=19, bold=True, fill=WD),
        box(60, 278, 360, 48, GREEN, rx=10), text(240, 310, "A guide to your area", size=23, bold=True)], h=340, w=480)

    # 1. Audience
    write("who-will-read-it", "The same town, two groups of readers. Visitors want to know what to see, how to get there and where to eat. New neighbours want to know about schools, the doctor and the day for rubbish", [
        text(320, 38, "One town, two groups of readers", size=26, bold=True),
        *[q for x, name, rows, col in ((30, "Visitors", ("What can we see?", "How do we get there?", "Where can we eat?"), BLUE), (330, "New neighbours", ("Where is the school?", "Where is the doctor?", "Which day is rubbish day?"), AMBER)) for q in (
            f'<circle cx="{x + 90}" cy="92" r="20" fill="{col[1]}"/>', f'<circle cx="{x + 140}" cy="84" r="24" fill="{col[1]}"/>', f'<circle cx="{x + 190}" cy="92" r="20" fill="{col[1]}"/>', f'<path d="M{x + 60} 146a30 30 0 0 1 60 0zM{x + 104} 146a36 36 0 0 1 72 0zM{x + 160} 146a30 30 0 0 1 60 0z" fill="{col[1]}"/>',
            text(x + 140, 180, name, size=24, bold=True), box(x, 196, 280, 166, col, rx=12), *[text(x + 140, 236 + k * 46, r, size=21) for k, r in enumerate(rows)])],
        box(40, 388, 560, 72, GREEN, rx=10), text(320, 418, "Choose your readers first.", size=22, bold=True), text(320, 446, "Then write what they need to know.", size=20)])

    # 2. Outline
    p = [text(320, 38, "Your outline becomes your headings", size=26, bold=True), box(24, 60, 270, 300, AMBER, rx=8), left(44, 96, "Outline", 23, bold=True), page(366, 60, 250, 300), left(384, 100, "Gull Point", 27, bold=True)]
    for k, (t, sub) in enumerate((("Places to Visit", 0), ("The Lighthouse", 1), ("The Harbour", 1), ("Getting Around", 0))):
        y = 146 + k * 56
        p += [left(44 + sub * 30, y, "- " + t, 21, italic=True), left(384, y, t, 20 if sub else 23, bold=True, fill=TEAL), bars(384, y + 10, 200, 2, 12), arrow(f"M302 {y - 6}H358", color=WD, width=4)]
    p += [box(40, 382, 560, 78, BLUE, rx=10), text(320, 414, "Main parts: Heading 1. Parts inside a part: Heading 2.", size=20, bold=True), text(320, 444, "The name of the guide: Title", size=20)]
    write("outline-to-headings", "On the left, an outline: Places to Visit, with The Lighthouse and The Harbour inside it, and Getting Around. Arrows go to a page where the same words are headings with text under them", p)

    # 3. Which tool
    p = [text(320, 38, "Which tool is best?", size=26, bold=True)]
    for k, (a, b, col) in enumerate((("Times and prices", "Table", BLUE), ("Things to bring", "Bulleted list", GREEN), ("Steps to follow", "Numbered list", AMBER), ("What a place looks like", "Picture", GREY))):
        y = 60 + k * 84
        p += [left(40, y + 44, a, 22), arrow(f"M288 {y + 36}H336", color=LINE, width=4), box(348, y, 252, 72, col, rx=10), left(440, y + 44, b, 21, bold=True)]
        p += [grid(364, y + 14, 60, 44, 3, 3) if k == 0 else tower(372, y + 8, 44, 56) if k == 3 else "".join((f'<circle cx="372" cy="{y + 18 + n * 18}" r="5" fill="{INK}"/>' if k == 1 else left(364, y + 24 + n * 18, f"{n + 1}.", 17, bold=True)) + f'<rect x="386" y="{y + 15 + n * 18}" width="38" height="6" rx="3" fill="#64748b"/>' for n in range(3))]
    p += [box(40, 408, 560, 52, GREEN, rx=10), text(320, 441, "Everything else: short paragraphs of text", size=21, bold=True)]
    write("which-tool-is-best", "Four kinds of facts and the best tool for each. Times and prices go in a table. Things to bring go in a bulleted list. Steps to follow go in a numbered list. What a place looks like is shown in a picture", p)

    # 4. Draft to document
    p = [text(320, 38, "From a draft to a document", size=26, bold=True)]
    for k, (name, col) in enumerate((("1. Draft", GREY), ("2. Styles", BLUE), ("3. Lists", GREEN))):
        x = 24 + k * 206
        p += [box(x, 58, 180, 44, col, rx=8, sw=2), text(x + 90, 88, name, size=21, bold=True), page(x, 112, 180, 230)]
        p += [left(x + 14, 148, "Beach Day", 20 if not k else 26, bold=bool(k), fill=TEAL if k else INK), left(x + 14, 184, "Bring:", 20)]
        for n, t in enumerate(("Towel", "Water", "Sun hat")):
            p += [left(x + (34 if k == 2 else 14), 220 + n * 38, t, 20)] + ([f'<circle cx="{x + 21}" cy="{214 + n * 38}" r="5" fill="{INK}"/>'] if k == 2 else [])
        if k:
            p.append(arrow(f"M{x - 24} 226H{x - 4}", color=WD, width=4))
    p += [box(40, 366, 560, 94, AMBER, rx=10), text(320, 402, "Get the words right first.", size=22, bold=True), text(320, 434, "It is easier to change a draft than a finished page.", size=20)]
    write("draft-to-document", "The same page in three steps. Step 1, a draft: plain words. Step 2, styles: Beach Day is a big heading. Step 3, lists: Towel, Water and Sun hat have bullets", p)

    # 5. A page of the guide with its parts named
    p = [text(320, 36, "A page from a good guide", size=26, bold=True), page(40, 54, 300, 396), left(60, 90, "The Lighthouse", 23, bold=True, fill=TEAL), bars(60, 108, 142, 6), tower(218, 104, 102, 106), left(60, 252, "Getting Around", 23, bold=True, fill=TEAL), bars(60, 268, 260, 2), grid(60, 304, 260, 84, 3, 3), text(110, 324, "Bus", size=17, bold=True), text(190, 324, "First", size=17, bold=True), text(276, 324, "Last", size=17, bold=True), text(190, 436, "2", size=21, bold=True, fill=WD)]
    for y, a, b, to, col in ((84, "Heading", "in the contents list", "M390 80H252", WD), (156, "Picture", "small, with alt text", "M390 152H326", GREEN[1]), (318, "Header row", "names each column", "M390 314H326", AMBER[1]), (424, "Page number", "Word counts for you", "M390 428H212", WD)):
        p += [left(400, y, a, 22, bold=True, fill=col), left(400, y + 25, b, 19), arrow(to, color=col, width=4)]
    write("a-page-from-a-good-guide", "A page with its parts named: a heading, which is in the contents list, a small picture with alt text beside the words, a table with a header row, and a page number at the bottom", p)

    # 6. The order of the work
    p = [text(320, 38, "A good order for the work", size=26, bold=True)]
    for k, (a, b, col) in enumerate((("1. Words, styles and lists", "the headings must be there first", GREY), ("2. Pictures and tables", "they change how much fits on a page", BLUE), ("3. Page breaks and page numbers", "now you know what goes where", AMBER), ("4. Contents list", "it needs the headings and the pages", GREEN))):
        y = 58 + k * 82
        p += [box(70, y, 500, 64, col, rx=10), text(320, y + 28, a, size=22, bold=True), text(320, y + 53, b, size=19)] + ([arrow(f"M320 {y + 64}V{y + 80}", width=4)] if k < 3 else [])
    p += [text(320, 412, "Did you change something after that?", size=21), text(320, 446, "Click Update Table.", size=23, bold=True, fill=WD)]
    write("contents-list-last", "Four steps in order. 1: words, styles and lists. 2: pictures and tables. 3: page breaks and page numbers. 4: the contents list. If something changes after that, click Update Table", p)

    # 7. The checker and you
    write("the-checker-and-you", "The sentence is: The bus leaves form the staton. The spelling checker puts a red line under staton. It does not mark form, which is a real word. You find that one when you read the text", [
        text(320, 38, "Two mistakes. Word may mark only one.", size=25, bold=True), page(40, 60, 560, 96), left(84, 118, "The bus leaves", 26), left(270, 118, "form", 26, bold=True), left(340, 118, "the", 26), left(392, 118, "staton.", 26, bold=True),
        f'<path d="M392 128q5 -7 10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0" stroke="#dc2626" stroke-width="3" fill="none"/>', arrow("M430 206V140", color="#dc2626", width=4), arrow("M296 206V132", color=GREEN[1], width=4),
        box(350, 212, 250, 128, RED, rx=10), text(475, 246, "The checker", size=22, bold=True), text(475, 278, "finds staton. It is", size=20), text(475, 304, "not a word.", size=20), box(70, 212, 250, 128, GREEN, rx=10), text(195, 246, "You", size=22, bold=True), text(195, 278, "find form. It is a word,", size=20), text(195, 304, "but the wrong one.", size=20),
        box(40, 366, 560, 94, BLUE, rx=10), text(320, 402, "Read slowly, one line at a time.", size=22, bold=True), text(320, 434, "Reading aloud helps you to hear mistakes.", size=20)])

    # 8. Checklist
    p = [text(320, 38, "Check before you share", size=26, bold=True), page(40, 58, 560, 322)]
    for k, (a, b) in enumerate((("Words", "spelling, names, times and dates"), ("Headings", "all real styles, none missing"), ("Pictures", "not stretched, and with alt text"), ("Tables", "a header row, and words that fit"), ("Pages", "no empty page, no heading alone"), ("Contents list", "updated after the last change"))):
        y = 92 + k * 50
        p += [f'<rect x="62" y="{y - 20}" width="26" height="26" rx="4" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="3"/>', f'<path d="M67 {y - 8}l6 7l10 -13" stroke="{GREEN[1]}" stroke-width="4" fill="none"/>', left(104, y, a, 21, bold=True), left(256, y, b, 20)]
    p += [box(40, 398, 560, 62, BLUE, rx=10), text(320, 436, "Then save the .docx, and make the PDF last", size=21, bold=True)]
    write("check-before-you-share", "A checklist with six ticks: words, headings, pictures, tables, pages and contents list. After that, save the .docx file and make the PDF last", p)

    # 9. The finished guide
    p = [text(320, 36, "The finished guide has three pages", size=26, bold=True)]
    for k in range(3):
        x = 22 + k * 206
        p += [page(x, 56, 186, 330), text(x + 93, 374, str(k + 1), size=20, bold=True, fill=WD)]
    p += [left(34, 92, "Gull Point", 23, bold=True), left(34, 124, "Contents", 19, bold=True, fill=TEAL), *[y for k, (t, n) in enumerate((("Welcome", 1), ("Places", 2), ("Travel", 3), ("Safety", 3))) for y in (left(34, 152 + k * 25, t, 17), dots(108, 176, 148 + k * 25), left(182, 152 + k * 25, str(n), 17))], left(34, 268, "Welcome", 19, bold=True, fill=TEAL), bars(34, 282, 160, 2), *[f'<circle cx="42" cy="{320 + n * 14}" r="4" fill="{INK}"/><rect x="54" y="{317 + n * 14}" width="{90 - n * 12}" height="6" rx="3" fill="#94a3b8"/>' for n in range(3)],
          left(240, 88, "Places to Visit", 20, bold=True, fill=TEAL), bars(240, 106, 88, 6), tower(338, 102, 64, 92), head(240, 214, 80), bars(240, 236, 160, 2), f'<rect x="240" y="272" width="110" height="66" fill="#cfeaf7"/><path d="M240 318H350V338H240Z" fill="#2f86bd"/><path d="M296 280V314H272Z" fill="#ffffff"/><path d="M301 284V314H322Z" fill="#e8590c"/><path d="M264 316H330L320 328H274Z" fill="#8b4a2b"/>', f'<rect x="240" y="346" width="96" height="5" rx="2" fill="{WD}"/>',
          left(446, 88, "Getting Around", 20, bold=True, fill=TEAL), bars(446, 104, 160, 2), grid(446, 138, 160, 66, 3, 3), left(446, 246, "Stay Safe", 20, bold=True, fill=TEAL), bars(446, 262, 160, 1, 16, 1), *[left(448, 296 + n * 22, f"{n + 1}.", 17, bold=True) + f'<rect x="470" y="{288 + n * 22}" width="{128 - n * 14}" height="6" rx="3" fill="#94a3b8"/>' for n in range(3)],
          box(40, 404, 560, 58, GREEN, rx=10), text(320, 440, "Everything from Sections 1 to 8, in one document", size=21, bold=True)]
    write("the-finished-guide", "Three pages. Page 1 has the title Gull Point, a contents list and a welcome with a bulleted list. Page 2 has a lighthouse beside the text and a boat with a caption. Page 3 has a table and a numbered list", p)


section_1()
section_2()
section_3()
section_4()
section_5()
section_6()
section_7()
section_8()
section_9()

if __name__ == "__main__":
    print(len(ALT), "diagrams written to", OUT)
