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


section_1()

if __name__ == "__main__":
    print(len(ALT), "diagrams written to", OUT)
