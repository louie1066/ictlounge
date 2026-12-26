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


def padlock(x, y, s=1, col=AMBER[1]):
    return [f'<g transform="translate({x} {y}) scale({s})"><path d="M8 22V14a14 14 0 0 1 28 0v8" fill="none" stroke="{col}" stroke-width="6"/><rect x="0" y="22" width="44" height="34" rx="6" fill="{col}"/><circle cx="22" cy="36" r="5" fill="#ffffff"/><rect x="20" y="38" width="4" height="10" fill="#ffffff"/></g>']


def section_2():
    pic("section-2-versions-and-protection", "Two versions of a rule sheet go into one document that shows the differences, and a padlock protects it", [
        sheet(20, 24, 130, 130), text(85, 56, "May", 20, bold=True), *rows(38, 76, 94, 4), sheet(20, 184, 130, 130), text(85, 216, "June", 20, bold=True), *rows(38, 236, 94, 4), arrow(162, 96, 216, 142), arrow(162, 248, 216, 200),
        sheet(230, 40, 226, 260, True), *rows(250, 72, 186, 2), left(250, 132, "\u00a3450", 23, fill=RED[1]), line(246, 125, 304, 125, RED[1], 3), left(316, 132, "\u00a3470", 23, bold=True, fill=GREEN[1]), line(314, 140, 372, 140, GREEN[1], 4), *rows(250, 164, 186, 5), *padlock(386, 232, 1.1)])
    write("version-history-list", "A list of versions of one file with date and name. Open an old version, look at it, and restore it if you need it", [
        head("Every save is a step you can go back to"), *window(24, 66, 330, 330, "Version History"), *[q for k, (a, b, on) in enumerate((("Today, 14:10", "Lena", 0), ("Today, 9:05", "Tom", 0), ("Yesterday, 16:30", "Lena", 1), ("Monday, 11:00", "Mina", 0))) for q in (rect(38, 112 + k * 68, 302, 58, "#fef3c7" if on else "#f8fafc", AMBER[1] if on else LINE, 4 if on else 2, 6), left(52, 137 + k * 68, a, 20, bold=True), left(52, 160 + k * 68, b, 18))],
        arrow(364, 276, 404, 276), sheet(416, 150, 200, 190, True), text(516, 186, "Yesterday, 16:30", 19, bold=True), *rows(434, 210, 164, 4), *button(446, 290, 140, "Restore", True, 19, 36), *card(24, 410, 592, 58, BLUE, "The version of today does not get lost. It stays in the list.", tsize=19)])
    write("compare-idea", "The original document plus the revised document makes a third document with the differences as tracked changes", [
        head("Two files in, one new file out"), text(118, 78, "original", 21, bold=True), sheet(24, 90, 188, 150), left(40, 130, "Rent: \u00a3450", 21), *rows(40, 154, 156, 3), text(118, 278, "revised", 21, bold=True), sheet(24, 290, 188, 150), left(40, 330, "Rent: \u00a3470", 21), *rows(40, 354, 156, 3),
        text(262, 276, "Compare", 21, bold=True, fill=WB), arrow(222, 170, 322, 232), arrow(222, 366, 322, 304), text(476, 78, "a third document", 21, bold=True), sheet(336, 90, 280, 260, True), left(356, 136, "Rent:", 22), left(414, 136, "\u00a3450", 22, fill=RED[1]), line(410, 129, 466, 129, RED[1], 3), left(476, 136, "\u00a3470", 22, bold=True, fill=GREEN[1]), line(474, 144, 532, 144, GREEN[1], 4), *rows(356, 170, 240, 8), *card(336, 364, 280, 76, GREEN, "Two old files:", "not changed", tsize=20, size=19)])
    write("combine-two-people", "Two people have changed two copies of one document. Combine puts the changes of both into one document, each with a name", [
        head("Two copies, two people, one document"), *[q for k, (n, t, c) in enumerate((("Theo", "+ bikes in the yard", COLS[0]), ("Ana", "+ quiet after 22:00", COLS[3]))) for q in (box(24, 70 + k * 170, 236, 150, c, rx=10), text(142, 104 + k * 170, n, 23, bold=True), left(40, 142 + k * 170, "House rules", 20), left(40, 176 + k * 170, t, 19, bold=True, fill=c[1]))],
        arrow(272, 146, 334, 200), arrow(272, 314, 334, 262), sheet(348, 90, 268, 280, True), left(366, 128, "House rules", 22, bold=True), *rows(366, 148, 230, 2), left(366, 212, "+ bikes in the yard", 20, bold=True, fill=COLS[0][1]), left(366, 238, "Theo", 18), left(366, 284, "+ quiet after 22:00", 20, bold=True, fill=COLS[3][1]), left(366, 310, "Ana", 18), *card(24, 404, 592, 60, AMBER, "Then decide about each change: Accept or Reject", tsize=21)])
    write("linked-text", "One source file with the rent rules is linked to three documents. Change the source once and update the links", [
        head("Change it once, not three times"), sheet(220, 66, 200, 120, True), text(320, 100, "rent-rules.docx", 20, bold=True), text(320, 132, "Rent day: 1st", 20), text(320, 160, "the source", 18), *[q for k in range(3) for q in (sheet(34 + k * 204, 262, 164, 120), text(116 + k * 204, 292, ("Letter", "Agreement", "Handbook")[k], 19, bold=True), rect(48 + k * 204, 306, 136, 34, "#dbeafe", WB, 2, 4), text(116 + k * 204, 329, "Rent day: 1st", 18), *rows(50 + k * 204, 358, 132, 1))],
        arrow(256, 196, 150, 252), arrow(320, 196, 320, 252), arrow(384, 196, 490, 252), *card(24, 402, 592, 64, AMBER, "After a change in the source: Update Link (F9)", tsize=22)])
    write("exceptions-in-a-read-only-document", "A read-only page with a padlock. One line has brackets and a yellow background: everybody can change this part", [
        head("Locked, but not everywhere"), sheet(40, 66, 330, 330, True), *padlock(318, 76, 0.8), left(62, 112, "Notice", 25, bold=True), *rows(62, 140, 280, 4), rect(58, 212, 294, 44, "#fff3b0", "#a16207", 2, 0), left(66, 241, "[ Date: write here ]", 22, bold=True), *rows(62, 284, 280, 5),
        *card(394, 90, 222, 120, GREEN, "Exception", "Everyone may", "change this part."), *card(394, 230, 222, 120, RED, "All the rest", "You can read it.", "You cannot change it."), arrow(392, 190, 360, 226), *card(24, 408, 592, 60, BLUE, "Select the part, tick Everyone, then start the protection", tsize=20)])
    two("two-passwords", "A password to open means nobody can read the file without it. A password to modify means everybody can read it, but only some can save changes", "Two passwords, two jobs",
        (RED, "Password to open", [*[padlock(140, 116, 1.3)], "", "", "", "Without it, nobody", "can read the file.", "The text is encrypted."]), (AMBER, "Password to modify", [*[padlock(448, 116, 1.3)], "", "", "", "Everybody can read it.", "Only with it can you", "save your changes."]), "A lost password is lost", "Word cannot find it for you. Keep it in a safe place.")
    write("before-you-send-it", "Two checks before a file leaves the office: Inspect Document finds secrets, Check Accessibility finds problems for some readers", [
        head("Two checks before you click Send"), *card(24, 66, 284, 300, RED, "Inspect Document"), left(42, 134, "Is there a secret in it?", 20, bold=True), *[q for k, t in enumerate(("old comments", "the author's name", "hidden text", "headers and footers")) for q in (rect(44, 158 + k * 48, 26, 26, "#ffffff", INK), left(84, 178 + k * 48, t, 20))],
        *card(332, 66, 284, 300, GREEN, "Check Accessibility"), left(350, 134, "Can everybody read it?", 20, bold=True), *[q for k, t in enumerate(("pictures with alt text", "tables with a header row", "dark text on white", "headings with styles")) for q in (rect(352, 158 + k * 48, 26, 26, "#ffffff", INK), left(392, 178 + k * 48, t, 20))], *card(24, 384, 592, 82, AMBER, "Work on a copy", "What the Inspector removes, you cannot always get back.", tsize=21, size=19)])


n = 1
while f"section_{n}" in globals() and globals()[f"section_{n}"].__module__ == __name__:   # every import draws the pictures again: they are always the same
    globals()[f"section_{n}"]()
    n += 1
if __name__ == "__main__":
    print("wrote", len(ALT), "drawings to", OUT)
