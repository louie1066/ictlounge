"""Draws the SVG diagrams for Word Expert into images/word-expert/. Run: python3 scripts/make_word_expert_diagrams.py
The same look and helpers as Word for A-Level IT: 640 x 480, text 17px or larger. Section pictures are 480 x 340. New file names only."""
import make_word_advanced_diagrams as M
from make_word_advanced_diagrams import *   # noqa: F401,F403

OUT = M.OUT = M.OUT.parent / "word-expert"
OUT.mkdir(parents=True, exist_ok=True)
ALT = M.ALT = {}
COLS = (BLUE, GREEN, AMBER, PURPLE, RED)


def button(x, y, w, s, on=False, size=18, h=34):
    return [rect(x, y, w, h, "#dbeafe" if on else "#ffffff", WB if on else LINE, 3 if on else 2, 6), text(x + w / 2, y + h / 2 + size * 0.35, s, size, bold=on)]


def window(x, y, w, h, title):
    """A box of Word with a title bar."""
    return [rect(x, y, w, h, "#ffffff", LINE, 2, 6), f'<path d="M{x} {y + 32}V{y + 6}q0 -6 6 -6h{w - 12}q6 0 6 6v26z" fill="{WB}"/>', left(x + 12, y + 23, title, 18, bold=True, fill="#ffffff")]


def steps(name, alt, title, *items, note=None):
    """Numbered steps, one under the other. items: (bold words, more words)"""
    n = len(items)
    h = min(84, round((400 - (74 if note else 0)) / n))
    p = [head(title)]
    for k, (a, b) in enumerate(items):
        y = 62 + k * h
        p += [box(24, y, 592, h - 12, COLS[k % 4], rx=10), *num(56, y + (h - 12) / 2, k + 1), left(90, y + (h - 12) / 2 + 7, a, 21, bold=True), left(300, y + (h - 12) / 2 + 7, b, 19)]
    if note:
        p += [box(24, 402, 592, 60, RED, rx=10), text(320, 440, note, 20, bold=True)]
    write(name, alt, p)


def two(name, alt, title, a, b, *foot):
    """Two cards beside each other and one below. a, b: (color, title, parts or lines)"""
    p = [head(title)]
    for x, (col, t, body) in ((24, a), (332, b)):
        h = 280 if foot else 380
        p += [box(x, 66, 284, h, col, rx=10), text(x + 142, 98, t, 22, bold=True)]
        p += [q for k, s in enumerate(body) for q in ([left(x + 18, 136 + k * 32, s, 19)] if isinstance(s, str) else s)]
    if foot:
        p += [*card(24, 362, 592, 100, AMBER, foot[0], *foot[1:])]
    write(name, alt, p)


def section_1():
    pic("section-1-set-up-word-for-work", "A Word window with a small toolbar, a Developer tab, and red lines under words that are checked in the wrong language", [
        *window(20, 20, 440, 300, "Notice.docx - Word"), *button(34, 62, 62, "Save", size=16, h=28), *button(102, 62, 72, "Speak", True, 16, 28), *button(180, 62, 58, "Undo", size=16, h=28), left(34, 118, "Home   Insert   View", 18), *button(216, 98, 108, "Developer", True, 17, 30), line(20, 138, 460, 138, "#cbd5e1", 2),
        left(44, 178, "Welcome to our office.", 21), left(44, 218, "Bienvenidos a la oficina.", 21), f'<path d="M44 226q5 -6 10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0t10 0" fill="none" stroke="#dc2626" stroke-width="3"/>', *button(300, 200, 130, "Spanish", True, 18, 34), *rows(44, 256, 380, 3)])
    write("exam-four-parts", "The MO-111 exam has four parts: options and settings, editing and formatting, custom elements, and advanced features. The last part is the largest", [
        head("The four parts of the exam"), *[q for k, (a, b, w) in enumerate((("Options and settings", "20-25%", 25), ("Editing and formatting", "20-25%", 25), ("Your own design elements", "20-25%", 25), ("Advanced Word features", "25-30%", 30))) for q in (
            text(320, 88 + k * 90, "", 1), left(40, 86 + k * 90, a, 21, bold=True), right(600, 86 + k * 90, b, 20), rect(40, 96 + k * 90, 560, 26, "#f1f5f9", LINE, 2, 6), rect(40, 96 + k * 90, w * 5.6, 26, COLS[k][1], COLS[k][1], 2, 6))], text(320, 456, "The numbers show how much each part counts.", 19)])
    write("quick-access-toolbar", "The tab changes from Home to Insert, but the Quick Access Toolbar with Save, Undo and Speak stays the same", [
        head("The tab changes, the toolbar stays"), *[q for k, (t, bs) in enumerate((("Home", ("Bold", "Italic", "Styles")), ("Insert", ("Table", "Pictures", "Shapes")))) for q in (*window(40, 66 + k * 170, 560, 150, "Letter.docx - Word"), rect(48, 104 + k * 170, 270, 42, "#fef3c7", AMBER[1], 3, 8), *[b for i, s in enumerate(("Save", "Undo", "Speak")) for b in button(56 + i * 86, 108 + k * 170, 80, s, size=17)],
         *button(334, 108 + k * 170, 90, t, True), *[b for i, s in enumerate(bs) for b in button(56 + i * 116, 164 + k * 170, 106, s, size=17)])], *card(24, 402, 592, 66, AMBER, "Quick Access Toolbar: always there, always one click", tsize=21)])
    write("customize-the-ribbon", "In Word Options, Customize Ribbon, a list of Main Tabs has tick boxes. A tick beside Developer shows the Developer tab on the ribbon", [
        head("No tick, no tab"), *window(24, 66, 280, 300, "Main Tabs"), *[q for k, (t, on) in enumerate((("Home", 1), ("Insert", 1), ("Review", 1), ("View", 1), ("Developer", 1))) for q in (rect(44, 112 + k * 48, 26, 26, "#ffffff", INK), *([f'<path d="M49 {125 + k * 48}l6 7l11 -14" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>'] if on else []), left(86, 132 + k * 48, t, 21, bold=t == "Developer"))],
        rect(36, 296, 256, 48, "none", AMBER[1], 4, 8), arrow(312, 320, 372, 220), *window(384, 120, 232, 170, "Word"), left(398, 184, "View", 19), *button(452, 162, 120, "Developer", True, 18), *rows(400, 220, 200, 3), *card(24, 388, 592, 74, BLUE, "File > Options > Customize Ribbon", tsize=22)])
    write("normal-template", "The Normal template gives its font to every new blank document. Old documents keep their own font", [
        head("Normal.dotm: the start of every document"), box(220, 66, 200, 96, PURPLE, rx=10), text(320, 100, "Normal.dotm", 22, bold=True), text(320, 130, "Calibri, 11 pt", 20), arrow(262, 172, 150, 224), arrow(320, 172, 320, 224), *[q for k in range(2) for q in (sheet(70 + k * 170, 236, 140, 110, True), text(140 + k * 170, 270, "new", 20, bold=True), text(140 + k * 170, 298, "Calibri", 19), text(140 + k * 170, 324, "11 pt", 19))],
        sheet(440, 236, 150, 110), text(515, 270, "made before", 20, bold=True), text(515, 298, "Aptos", 19), text(515, 324, "12 pt", 19), line(430, 152, 480, 222, RED[1], 4, "8 6"), cross(456, 186), *card(24, 374, 592, 90, AMBER, "Set As Default", "Choose \u201cAll documents based on the Normal template\u201d.")])
    write("three-language-settings", "Three language settings: the display language for menus, the authoring language for typing, and the proofing language for checking the text", [
        head("One program, three languages"), *[q for k, (a, b, c, d) in enumerate((("1  Display", "Menus and buttons", "Inicio  Insertar  Vista", "Here: Spanish"), ("2  Authoring", "The languages you write in", "English, French, Spanish", "Here: three languages"), ("3  Proofing", "Checks the spelling", "Bonjour \u00e0 tous", "Here: French"))) for q in (
            box(24, 66 + k * 134, 592, 120, COLS[k], rx=10), left(44, 102 + k * 134, a, 24, bold=True), left(44, 134 + k * 134, b, 20), left(44, 166 + k * 134, d, 19), rect(330, 88 + k * 134, 266, 76, "#ffffff", LINE, 2, 8), text(463, 133 + k * 134, c, 21, bold=True))]])
    write("red-lines-and-languages", "Good Spanish words have red lines when Word checks them in English. With the proofing language Spanish the red lines are gone", [
        head("Good words with red lines?"), box(24, 66, 592, 128, RED, rx=10), left(44, 100, "Checked in English", 21, bold=True), left(44, 150, "La puerta abre a las ocho.", 26), f'<path d="M44 160{"q5 -7 10 0t10 0" * 15}" fill="none" stroke="#dc2626" stroke-width="3"/>', arrow(320, 204, 320, 244), text(470, 232, "Set Proofing Language", 20, bold=True, fill=WB),
        box(24, 254, 592, 110, GREEN, rx=10), left(44, 288, "Checked in Spanish", 21, bold=True), left(44, 334, "La puerta abre a las ocho.", 26), tick(560, 312), *card(24, 382, 592, 80, AMBER, "Names and codes, such as GR-204", "Tick: Do not check spelling or grammar")])


n = 1
while f"section_{n}" in globals() and globals()[f"section_{n}"].__module__ == __name__:   # every import draws the pictures again: they are always the same
    globals()[f"section_{n}"]()
    n += 1
if __name__ == "__main__":
    print("wrote", len(ALT), "drawings to", OUT)
