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


def cells(x, y, w, h, parts, size=24):
    """A row of small boxes with one part of a pattern in each. parts: (text, width, color)"""
    out = []
    for t, k, c in parts:
        out += [rect(x, y, k, h, c[0], c[1], 3, 6), text(x + k / 2, y + h / 2 + size * 0.35, t, size, bold=True, mono=True)]
        x += k + 6
    return out


def section_3():
    pic("section-3-find-replace-and-paste", "A messy list with extra spaces and empty lines becomes a neat list with one wildcard pattern", [
        sheet(20, 20, 190, 180), left(34, 54, "Silva ,Ana", 21), left(34, 112, "Cole  , Ben", 21), left(34, 170, "Haddad,Dina", 21), arrow(222, 110, 262, 110), sheet(274, 20, 186, 180, True), left(290, 62, "Ana Silva", 22, bold=True), left(290, 108, "Ben Cole", 22, bold=True), left(290, 154, "Dina Haddad", 22, bold=True),
        box(20, 226, 440, 92, PURPLE, rx=10), left(36, 262, "Find:    (<*>), (<*>)", 22, mono=True), left(36, 298, "Replace: \\2 \\1", 22, mono=True)])
    write("special-characters", "Codes for characters that you cannot see: caret p is the end of a paragraph, caret t is a tab, caret l is a line break", [
        head("A code for each character that you cannot see"), *[q for k, (a, b, c) in enumerate((("^p", "Enter: the end of a paragraph", "\u00b6"), ("^t", "the Tab key", "\u2192"), ("^l", "a line break (Shift + Enter)", "\u21b5"), ("^#", "any digit, 0 to 9", "7"), ("^&", "what was found (only in Replace with)", "..."))) for q in (
            box(24, 62 + k * 68, 592, 58, COLS[k % 4], rx=8), text(74, 99 + k * 68, a, 27, bold=True, mono=True), left(134, 98 + k * 68, b, 21), text(578, 99 + k * 68, c, 25, bold=True))], *card(24, 408, 592, 58, AMBER, "Two times ^p = one empty line", tsize=22)])
    write("wildcards", "Four wildcards: question mark is one character, star is any number of characters, less than is the start of a word, greater than is the end of a word", [
        head("A sign that stands for other characters"), *[q for k, (a, b, c, d) in enumerate((("?", "one character", "b?t", "bat  bet  bit"), ("*", "any characters", "(*)", "(old)  (see page 4)"), ("<", "start of a word", "<rent", "rent  rental"), (">", "end of a word", "ing>", "parking  letting"))) for q in (
            box(24, 64 + k * 84, 592, 72, COLS[k], rx=8), text(62, 110 + k * 84, a, 32, bold=True, mono=True), left(100, 107 + k * 84, b, 20), rect(290, 80 + k * 84, 90, 40, "#ffffff", LINE, 2, 5), text(335, 107 + k * 84, c, 21, bold=True, mono=True), left(396, 107 + k * 84, d, 20))], *card(24, 406, 592, 60, RED, "First tick: Use wildcards", tsize=22)])
    write("sets-and-counts", "Square brackets give a set of characters: 0 to 9 is one digit. Curly brackets give how many: 2 comma 4 is two to four", [
        head("Which characters, and how many?"), *cells(168, 74, 0, 64, [("[0-9]", 150, BLUE), ("{2,4}", 150, GREEN)], 30), arrow(243, 146, 160, 190), arrow(399, 146, 480, 190), *card(24, 200, 284, 150, BLUE, "[ ] = a set", "[0-9]   one digit", "[A-Z]   one capital", "[!a-z]  not a to z"), *card(332, 200, 284, 150, GREEN, "{ } = how many", "{3}     exactly 3", "{2,}    2 or more", "{2,4}   2, 3 or 4"),
        *card(24, 370, 592, 92, AMBER, "[0-9]{2,4} finds", "12     450     2027     but not 7", tsize=22, size=22)])
    write("swap-the-parts", "Round brackets make parts. Part 1 is Haddad and part 2 is Dina. Backslash 2 space backslash 1 gives Dina Haddad", [
        head("Brackets make parts, numbers put them back"), left(40, 88, "Find what", 20, bold=True), *cells(40, 100, 0, 56, [("(<*>)", 150, BLUE), (", ", 44, ("#f8fafc", "#475569")), ("(<*>)", 150, GREEN)], 26), left(420, 136, "3 pieces", 20), left(40, 196, "It finds", 20, bold=True), *cells(40, 208, 0, 56, [("Haddad", 150, BLUE), (", ", 44, ("#f8fafc", "#475569")), ("Dina", 150, GREEN)], 24), text(115, 288, "\\1", 24, bold=True, fill=BLUE[1]), text(315, 288, "\\2", 24, bold=True, fill=GREEN[1]),
        left(40, 330, "Replace with", 20, bold=True), *cells(40, 342, 0, 56, [("\\2", 80, GREEN), (" ", 44, ("#f8fafc", "#475569")), ("\\1", 80, BLUE)], 26), arrow(268, 370, 330, 370), *cells(346, 342, 0, 56, [("Dina", 100, GREEN), ("Haddad", 140, BLUE)], 24), text(320, 444, "The comma has no brackets, so it is gone.", 20, bold=True)])
    write("replace-a-format", "Find a format without any words: every red text becomes the style Heading 2", [
        head("Find a look, not a word"), sheet(24, 66, 250, 240), left(42, 106, "Parking", 24, bold=True, fill=RED[1]), *rows(42, 124, 210, 3), left(42, 206, "Bicycles", 24, bold=True, fill=RED[1]), *rows(42, 224, 210, 3), arrow(286, 186, 350, 186), sheet(364, 66, 252, 240, True), left(382, 106, "Parking", 24, bold=True, fill=WB), *rows(382, 124, 210, 3), left(382, 206, "Bicycles", 24, bold=True, fill=WB), *rows(382, 224, 210, 3),
        *card(24, 326, 284, 136, RED, "Find what: (empty)", "Format: Bold, Red"), *card(332, 326, 284, 136, BLUE, "Replace with: (empty)", "Style: Heading 2")])
    write("paste-options", "Four ways to paste the same text: keep the source formatting, merge the formatting, use the destination styles, or keep the text only", [
        head("One text, four ways to paste it"), *[q for k, (a, b, c) in enumerate((("Keep Source Formatting", "It looks as it did before.", 0), ("Merge Formatting", "Your font. Bold and italic stay.", 1), ("Use Destination Styles", "Same style name, your look.", 2), ("Keep Text Only", "Only the letters.", 3))) for q in (box(24 + (k % 2) * 308, 64 + (k // 2) * 168, 284, 154, COLS[k], rx=10), left(42 + (k % 2) * 308, 96 + (k // 2) * 168, a, 20, bold=True), left(42 + (k % 2) * 308, 122 + (k // 2) * 168, b, 18), rect(42 + (k % 2) * 308, 138 + (k // 2) * 168, 248, 62, "#ffffff", LINE, 2, 4))],
        text(74, 178, "Free", 25, bold=True, fill="#1d4ed8", anchor="start"), text(136, 178, "tools", 25, anchor="start", fill="#1d4ed8"), text(382, 178, "Free", 22, bold=True, anchor="start"), text(436, 178, "tools", 22, anchor="start"), text(74, 346, "Free tools", 24, bold=True, fill=WB, anchor="start"), text(382, 346, "Free tools", 22, anchor="start"), *card(24, 406, 592, 60, AMBER, "Click Paste Options (Ctrl) after you paste", tsize=21)])


def pill(x, y, w, s, c, size=20, h=42):
    return [rect(x, y, w, h, c[0], c[1], 3, 8), text(x + w / 2, y + h / 2 + size * 0.35, s, size, bold=True)]


def section_4():
    pic("section-4-styles-and-page-layout", "A family tree of three styles beside a page with line numbers and a table", [
        *pill(24, 24, 170, "GR Base", PURPLE), arrow(86, 72, 66, 104), arrow(134, 72, 154, 104), *pill(12, 110, 96, "Head", BLUE), *pill(116, 110, 96, "Body", GREEN), sheet(232, 20, 226, 300, True), *[left(242, 58 + k * 26, str(k + 1), 17, fill="#475569") for k in range(5)], *rows(270, 52, 170, 5, 26), *grid(254, 196, [90, 96], [["Day", "Hours"], ["Mon", "9-17"], ["Fri", "9-13"]], 18, 34), *card(12, 190, 200, 110, AMBER, "Change one,", "and the family", "follows.")])
    write("three-kinds-of-styles", "A paragraph style is for the whole paragraph, a character style is for some words, and a linked style can do both", [
        head("Who gets the look?"), *[q for k, (a, b, d) in enumerate((("\u00b6", "Paragraph style", "the whole paragraph, with its spaces"), ("a", "Character style", "only the selected words"), ("\u00b6a", "Linked style", "words, or the whole paragraph"))) for q in (box(24, 64 + k * 132, 592, 120, COLS[k], rx=10), text(66, 118 + k * 132, a, 34, bold=True), left(108, 100 + k * 132, b, 22, bold=True), left(108, 128 + k * 132, d, 19))],
        rect(430, 84, 170, 36, "#ffffff", WB, 3, 4), text(515, 109, "Office hours", 20, bold=True, fill=WB), left(410, 238, "Flat", 20), rect(450, 218, 54, 28, "#dcfce7", GREEN[1], 3, 4), text(477, 239, "A7", 20, bold=True, fill=GREEN[1]), left(512, 238, "is free.", 20), left(398, 370, "Please", 20), rect(462, 350, 140, 28, "#fef3c7", AMBER[1], 3, 4), text(532, 371, "read this", 20, bold=True), text(320, 470, "The signs \u00b6 and a are beside the names in the Styles pane.", 18)])
    write("style-family-tree", "The base style has the font Calibri. Three styles are based on it. When the base changes to Georgia, all of them change", [
        head("A family of styles"), *pill(210, 64, 220, "GR Base: Calibri", PURPLE, 22, 50), arrow(250, 122, 130, 166), arrow(320, 122, 320, 166), arrow(390, 122, 510, 166), *pill(40, 174, 170, "GR Heading", BLUE), *pill(236, 174, 168, "GR Body", GREEN), *pill(430, 174, 170, "GR Note", AMBER), text(125, 244, "+ bold, 16 pt", 19), text(320, 244, "+ 11 pt", 19), text(515, 244, "+ italic", 19),
        *card(24, 270, 284, 104, PURPLE, "Based on", "The child has all from the", "parent, but not its own part."), *card(332, 270, 284, 104, BLUE, "Next paragraph", "GR Heading, then Enter:", "GR Body comes by itself."), *card(24, 392, 592, 72, GREEN, "Change GR Base to Georgia: all four styles are in Georgia", tsize=20)])
    write("table-style", "A table style says how the header row, the banded rows and the borders look. Two tables with the same style look the same", [
        head("One style for every table"), *[q for k in range(2) for q in (*[r for i in range(4) for r in (rect(40, 76 + k * 180 + i * 38, 250, 38, WB if i == 0 else "#dbeafe" if i % 2 else "#ffffff", LINE, 2, 0), text(102, 101 + k * 180 + i * 38, (("Flat", "Rent", "A7", "\u00a3450", "B2", "\u00a3470", "C1", "\u00a3300"), ("Day", "Bin", "Mon", "blue", "Fri", "green", "Sat", "brown"))[k][i * 2], 19, bold=i == 0, fill="#ffffff" if i == 0 else INK), text(226, 101 + k * 180 + i * 38, (("Flat", "Rent", "A7", "\u00a3450", "B2", "\u00a3470", "C1", "\u00a3300"), ("Day", "Bin", "Mon", "blue", "Fri", "green", "Sat", "brown"))[k][i * 2 + 1], 19, bold=i == 0, fill="#ffffff" if i == 0 else INK))],)],
        *card(330, 76, 286, 84, BLUE, "Header row", "dark blue, white, bold"), *card(330, 176, 286, 84, GREEN, "Banded rows", "every second row is light"), *card(330, 276, 286, 84, AMBER, "Whole table", "all borders"), text(473, 396, "saved as: GR Table", 21, bold=True, fill=WB)])
    write("copy-styles", "The Organizer copies styles from the company file into another document. The text there gets the new look at once", [
        head("The Organizer copies styles"), *window(24, 70, 592, 290, "Organizer"), rect(44, 124, 220, 190, "#ffffff", LINE, 2, 4), text(154, 118, "", 1), left(56, 152, "In company.docx", 18, bold=True), *[q for k, t in enumerate(("GR Base", "GR Body", "GR Heading")) for q in (rect(52, 164 + k * 46, 204, 38, "#dbeafe" if k else "#ffffff", WB if k else LINE, 2, 4), left(64, 189 + k * 46, t, 20))], *button(276, 196, 88, "Copy ->", True, 18, 38), rect(376, 124, 220, 190, "#ffffff", LINE, 2, 4), left(388, 152, "To letter.docx", 18, bold=True), *[q for k, t in enumerate(("Heading 1", "Normal", "GR Heading")) for q in (rect(384, 164 + k * 46, 204, 38, "#dcfce7" if k == 2 else "#ffffff", GREEN[1] if k == 2 else LINE, 2, 4), left(396, 189 + k * 46, t, 20))],
        *card(24, 380, 592, 82, AMBER, "Same name in both files?", "The copied one wins. Word asks you first.", tsize=21, size=19)])
    write("hyphenation", "Without hyphens the right side has big gaps. With hyphens the long word is broken at the end of the line and the gaps are small", [
        head("Long words, big holes"), *[q for k, (t, col, ls) in enumerate((("no hyphens", RED, (("The", 0), ("temperature", 118), ("in", 0), ("an", 96), ("old", 200), ("apartment", 0), ("is", 170), ("low.", 206))), ("automatic", GREEN, ()))) for q in (box(24 + k * 308, 62, 284, 250, col, rx=10), text(166 + k * 308, 94, t, 22, bold=True))],
        rect(44, 110, 244, 186, "#ffffff", LINE), left(56, 146, "Please", 21), right(276, 146, "check", 21), left(56, 182, "the", 21), right(276, 182, "temperature", 21), left(56, 218, "in", 21), right(276, 218, "every", 21), left(56, 254, "apartment", 21), right(276, 254, "now.", 21), rect(352, 110, 244, 186, "#ffffff", LINE), left(364, 146, "Please check the tem-", 21), left(364, 182, "perature in every apart-", 21), left(364, 218, "ment now.", 21),
        *card(24, 330, 284, 130, BLUE, "Automatic", "Word does it, and does", "it again after a change."), *card(332, 330, 284, 130, AMBER, "Manual", "Word asks you about", "each word: Yes or No.")])
    write("line-numbers", "A page with a number beside every line. The heading has no number because its numbers are suppressed", [
        head("\u201cPlease look at line 4\u201d"), sheet(40, 66, 350, 320, True), left(92, 106, "Agreement", 25, bold=True), *[q for k in range(8) for q in (left(56, 146 + k * 28, str(k + 1), 18, bold=k == 3, fill=RED[1] if k == 3 else "#475569"), line(92, 140 + k * 28, 360 if k % 4 != 3 else 280, 140 + k * 28, "#dc2626" if k == 3 else "#94a3b8", 5))],
        *card(412, 66, 204, 128, BLUE, "Continuous", "1 to the end", "of the document"), *card(412, 208, 204, 128, GREEN, "Restart", "each page or", "each section"), *card(24, 402, 592, 66, AMBER, "Heading: Suppress for Current Paragraph", tsize=21)])
    write("page-rules-in-a-style", "Three page rules inside styles: keep with next, keep lines together, page break before", [
        head("Page rules belong in the style"), *[q for k, (a, b, c) in enumerate((("Keep with next", "A heading stays with", "the text under it."), ("Keep lines together", "A short rule is never", "cut in two."), ("Page break before", "Each chapter starts", "on a new page."))) for q in (box(24, 62 + k * 116, 592, 104, COLS[k], rx=10), left(44, 96 + k * 116, a, 23, bold=True), left(44, 126 + k * 116, b, 19), left(44, 150 + k * 116, c, 19), rect(400, 70 + k * 116, 80, 88, "#ffffff", LINE), rect(510, 70 + k * 116, 80, 88, "#ffffff", LINE))],
        *rows(410, 84, 60, 3), rect(518, 80, 64, 12, WB, WB, 1, 2), *rows(518, 104, 64, 3), *rows(410, 200, 60, 3), rect(516, 194, 68, 40, "#dcfce7", GREEN[1], 2, 2), *rows(522, 204, 56, 2, 14), *rows(410, 316, 60, 2), rect(518, 312, 64, 14, AMBER[1], AMBER[1], 1, 2), *rows(518, 340, 64, 3), *card(24, 414, 592, 56, PURPLE, "Set once, and right in every document", tsize=21)])


def swatch(x, y, c, w=44, h=44):
    return rect(x, y, w, h, c, INK, 2, 6)


def section_5():
    pic("section-5-one-look-for-every-document", "Three documents with the same colors and fonts, and a box with four colors and two letters", [
        *[q for k, t in enumerate(("Letter", "Report", "Notice")) for q in (sheet(18 + k * 150, 20, 136, 176, True), rect(30 + k * 150, 34, 112, 30, WB, WB, 1, 3), text(86 + k * 150, 56, t, 19, bold=True, fill="#ffffff"), *rows(30 + k * 150, 84, 112, 3, 22), rect(30 + k * 150, 152, 112, 28, "#dbeafe", WB, 2, 3))], *box_theme(18, 212, 436)])
    write("what-a-theme-is", "A theme has three parts: colors, fonts and effects. A change of the theme changes the whole document", [
        head("Theme = colors + fonts + effects"), *card(20, 62, 190, 128, BLUE, "Colors", tsize=22), *[swatch(34 + k * 42, 116, c, 36, 50) for k, c in enumerate(("#0E2841", "#156082", "#E97132", "#196B24"))], *card(225, 62, 190, 128, GREEN, "Fonts", "Aa for headings", "Aa for the text", tsize=22), *card(430, 62, 190, 128, PURPLE, "Effects", "shadows and", "lines of shapes", tsize=22),
        *[q for k, (n, a, b) in enumerate((("one theme", "#156082", "#E97132"), ("another theme", "#3F7A2B", "#8AB833"))) for q in (sheet(70 + k * 290, 214, 210, 176, True), rect(86 + k * 290, 230, 178, 34, a, a, 1, 3), text(175 + k * 290, 254, "Report", 21, bold=True, fill="#ffffff"), *rows(86 + k * 290, 286, 178, 3, 20), rect(86 + k * 290, 346, 90, 30, b, b, 1, 3), text(175 + k * 290, 414, n, 19, bold=True))], arrow(292, 300, 350, 300), text(320, 452, "One click, and everything changes together.", 21, bold=True)])
    write("color-contrast", "Dark blue on white has a contrast of 8.6 and is easy to read. Light orange on white has 1.8 and is hard to read", [
        head("Can everybody read it?"), *[q for k, (c, n, t, col, ok) in enumerate((("#1F4E79", "8.6", "good", GREEN, True), ("#F4B183", "1.8", "too light", RED, False))) for q in (box(24 + k * 308, 64, 284, 220, col, rx=10), rect(44 + k * 308, 84, 244, 60, "#ffffff", LINE, 2, 6), text(166 + k * 308, 124, "Rent day", 30, bold=True, fill=c), rect(44 + k * 308, 154, 244, 60, c, c, 1, 6), text(166 + k * 308, 194, "Rent day", 30, bold=True, fill="#ffffff"), text(166 + k * 308, 250, "contrast " + n + ": " + t, 22, bold=True))],
        *card(24, 306, 592, 74, BLUE, "Text needs a contrast of 4.5 or more with the page.", tsize=21), *card(24, 394, 592, 74, AMBER, "#1F4E79 is a color code: six signs, 0 to 9 and A to F.", tsize=21)])
    write("font-set", "A font set has two fonts: one for headings and one for the text", [
        head("Two fonts, not ten"), sheet(40, 66, 330, 300, True), rect(56, 86, 298, 60, "#dbeafe", WB, 2, 4), t_serif(205, 128, "House rules", 34), rect(56, 164, 298, 180, "#dcfce7", GREEN[1], 2, 4), left(70, 200, "Quiet hours start at", 24), left(70, 232, "22:00. Please close", 24), left(70, 264, "the doors softly.", 24), arrow(400, 116, 362, 116), arrow(400, 250, 362, 250), *card(404, 72, 216, 100, BLUE, "Heading font", "Georgia"), *card(404, 204, 216, 100, GREEN, "Body font", "Verdana"), *card(24, 390, 592, 76, AMBER, "The body font must be easy to read when it is small.", tsize=21)])
    write("save-a-theme", "Colors and fonts are saved together in one theme file. Word, PowerPoint and Excel can use it", [
        head("Save it once, use it everywhere"), *pill(30, 76, 180, "GR Colors", BLUE), *pill(30, 146, 180, "GR Fonts", GREEN), arrow(218, 100, 262, 122), arrow(218, 166, 262, 144), box(268, 86, 200, 96, PURPLE, rx=10), text(368, 126, "GR Theme", 25, bold=True), text(368, 158, "a file: .thmx", 19), *[q for k, (t, c) in enumerate((("Word", BLUE), ("PowerPoint", AMBER), ("Excel", GREEN))) for q in (arrow(368, 190, 120 + k * 200, 252), *pill(35 + k * 200, 258, 170, t, c, 22, 60))], *card(24, 344, 592, 116, AMBER, "Browse for Themes", "Takes the theme of any document or template,", "also when nobody saved it as a file.", tsize=22, size=20)])
    write("style-sets", "The same text with three style sets: simple, centered and shaded", [
        head("Same words, three looks"), *[q for k, n in enumerate(("Basic (Simple)", "Centered", "Shaded")) for q in (sheet(20 + k * 206, 64, 190, 250, True), text(115 + k * 206, 344, n, 20, bold=True))],
        left(34, 100, "Report", 27, bold=True), left(34, 140, "Bins", 20, bold=True), *rows(34, 160, 160, 3), left(34, 236, "Lift", 20, bold=True), *rows(34, 256, 160, 2),
        text(321, 100, "Report", 27, fill=WB), text(321, 140, "Bins", 21, fill=WB), *rows(240, 160, 160, 3), text(321, 236, "Lift", 21, fill=WB), *rows(240, 256, 160, 2),
        left(446, 100, "Report", 27, bold=True, fill=WB), rect(446, 122, 162, 26, WB, WB, 1, 2), left(454, 142, "Bins", 19, bold=True, fill="#ffffff"), *rows(446, 162, 160, 3), rect(446, 218, 162, 26, WB, WB, 1, 2), left(454, 238, "Lift", 19, bold=True, fill="#ffffff"), *rows(446, 258, 160, 2),
        *card(20, 366, 602, 98, AMBER, "It changes styles only.", "A line without a style does not change.", tsize=22, size=20)])
    write("attach-a-template", "An old document gets the company template. With a tick in the box, its styles become the styles of the template", [
        head("New clothes for an old document"), sheet(24, 70, 150, 190, True), text(99, 104, "Rules", 27, bold=True, fill="#dc2626"), *rows(40, 130, 118, 5, 22), text(99, 288, "old letter.docx", 19), text(200, 172, "+", 38, bold=True), box(228, 96, 164, 130, PURPLE, rx=10), text(310, 140, "company", 23, bold=True), text(310, 168, ".dotx", 23, bold=True), text(310, 204, "the styles", 19), arrow(404, 166, 452, 166), sheet(466, 70, 150, 190, True), text(541, 104, "Rules", 27, bold=True, fill=WB), *rows(482, 130, 118, 5, 22), text(541, 288, "new look", 19),
        box(24, 312, 592, 64, GREEN, rx=10), rect(42, 330, 28, 28, "#ffffff", INK, 2, 3), line(46, 344, 54, 352, GREEN[1], 5), line(54, 352, 68, 332, GREEN[1], 5), left(86, 352, "Automatically update document styles", 22, bold=True), *card(24, 390, 592, 76, AMBER, "Colors look wrong? Take the theme too.", "Design > Themes > Browse for Themes", tsize=21)])


def box_theme(x, y, w):
    return [rect(x, y, w, 100, "#f5f3ff", PURPLE[1], 3, 10), *[swatch(x + 18 + k * 56, y + 28, c, 46, 46) for k, c in enumerate(("#1F4E79", "#B45309", "#2E7D32", "#0E2841"))], t_serif(x + 294, y + 66, "Aa", 44), text(x + 370, y + 66, "Aa", 44)]


def t_serif(x, y, s, size):
    return text(x, y, s, size, bold=True).replace("<text ", '<text font-family="Georgia, serif" ', 1)


def block3d(x, y, w, h, s, c, size=20):
    return [rect(x + 8, y + 8, w, h, c[1], c[1], 1, 8), rect(x, y, w, h, c[0], c[1], 3, 8), text(x + w / 2, y + h / 2 + size * 0.36, s, size, bold=True)]


def section_6():
    pic("section-6-building-blocks", "Four building blocks: address, rent clause, closing and logo line. They go into a letter", [
        *block3d(18, 24, 170, 54, "Address", BLUE), *block3d(18, 98, 170, 54, "Pet rule", GREEN), *block3d(18, 172, 170, 54, "Closing", AMBER), *block3d(18, 246, 170, 54, "Header", PURPLE), arrow(206, 160, 254, 160), sheet(268, 20, 188, 296, True), rect(282, 34, 160, 24, "#ede9fe", PURPLE[1], 2, 3), rect(282, 68, 100, 42, "#dbeafe", WB, 2, 3), *rows(282, 128, 160, 2, 20), rect(282, 166, 160, 48, "#dcfce7", GREEN[1], 2, 3), *rows(282, 232, 160, 1), rect(282, 252, 110, 42, "#fef3c7", AMBER[1], 2, 3)])
    write("autotext-f3", "Type the short name gra and press F3. Word replaces it with the full address", [
        head("Three letters, and F3"), sheet(30, 76, 250, 200, True), left(50, 126, "Our office:", 24), left(50, 168, "gra", 28, bold=True, fill=WB), line(98, 146, 98, 174, INK, 3), rect(296, 144, 74, 60, "#e2e8f0", INK, 3, 8), text(333, 184, "F3", 28, bold=True), arrow(378, 174, 400, 174), sheet(410, 76, 210, 200, True), left(424, 126, "Our office:", 24), left(424, 164, "Gannet Row", 22, bold=True, fill=WB), left(424, 192, "Homes,", 22, bold=True, fill=WB), left(424, 220, "3 Harbour Road", 22, bold=True, fill=WB),
        *card(24, 300, 284, 120, GREEN, "Good names", "short, and not a real", "word: gra, grclose"), *card(332, 300, 284, 120, RED, "Bad names", "\u201cthe\u201d or \u201crent\u201d: you type", "them all the time")])
    write("quick-part-settings", "The box for a new building block asks for name, gallery, category, description, save in and options", [
        head("Five questions about a block"), *window(24, 60, 330, 400, "Create New Building Block"), *[q for k, (a, b) in enumerate((("Name", "Pet rule"), ("Gallery", "Quick Parts"), ("Category", "Agreements"), ("Save in", "company.dotx"), ("Options", "own paragraph"))) for q in (left(40, 128 + k * 62, a, 19, bold=True), rect(140, 106 + k * 62, 196, 34, "#ffffff", LINE, 2, 4), left(150, 130 + k * 62, b, 19))],
        *[q for k, (a, c) in enumerate((("What do I type?", BLUE), ("In which menu?", GREEN), ("In which group?", AMBER), ("Who can use it?", PURPLE), ("How does it go in?", RED))) for q in (arrow(384, 123 + k * 62, 346, 123 + k * 62), *pill(390, 102 + k * 62, 230, a, c, 20, 44))]])
    write("building-blocks-organizer", "The Organizer lists all blocks. You can insert, edit the properties of, or delete a block", [
        head("All blocks in one list"), *window(24, 62, 592, 280, "Building Blocks Organizer"), *grid(44, 112, [150, 150, 140, 112], [["Name", "Gallery", "Category", "Template"], ["Closing", "Quick Parts", "Letters", "company"], ["gra", "AutoText", "General", "Normal"], ["Old closing", "Quick Parts", "General", "Normal"]], 18, 38), *button(44, 286, 100, "Insert", False, 18, 38), *button(158, 286, 170, "Edit Properties", False, 18, 38), *button(342, 286, 100, "Delete", False, 18, 38), *button(500, 286, 96, "Close", True, 18, 38),
        *card(24, 358, 284, 106, BLUE, "Edit Properties", "changes the name or the", "place, not the text"), *card(332, 358, 284, 106, GREEN, "New text for a block?", "Save it again with the", "same name.", tsize=21)])
    write("blocks-for-pages", "Three galleries for whole pages: header, cover page and watermark", [
        head("Blocks that know their place"), *[q for k, (t, c, a, b) in enumerate((("Header", BLUE, "goes to the top", "of every page"), ("Cover Page", GREEN, "comes before", "page 1"), ("Watermark", AMBER, "is behind the", "text"))) for q in (box(20 + k * 206, 62, 190, 360, c, rx=10), text(115 + k * 206, 94, t, 23, bold=True), sheet(48 + k * 206, 110, 134, 190), text(115 + k * 206, 338, a, 20), text(115 + k * 206, 364, b, 20))],
        rect(58, 122, 114, 24, "#dbeafe", WB, 2, 3), *rows(58, 166, 114, 5, 24), rect(264, 122, 114, 166, GREEN[1], GREEN[1], 1, 3), text(321, 196, "House", 24, bold=True, fill="#ffffff"), text(321, 224, "rules", 24, bold=True, fill="#ffffff"), *rows(470, 132, 114, 6, 26), text(527, 216, "DRAFT", 34, bold=True, fill="#b45309"), text(320, 458, "They are building blocks too, so you can make your own.", 20, bold=True)])
    write("share-blocks", "A block saved in Normal.dotm is only on your computer. A block saved in the company template is for everybody who uses the template", [
        head("Who can use this block?"), *[q for k, (t, c, who, say) in enumerate((("Normal.dotm", RED, 1, "only me"), ("company.dotx", GREEN, 3, "everybody with this template"))) for q in (box(24, 66 + k * 176, 592, 160, c, rx=10), *pill(44, 118 + k * 176, 190, t, PURPLE, 21, 56), arrow(244, 146 + k * 176, 300, 146 + k * 176), *[z for n in range(who) for z in person(350 + n * 90, 100 + k * 176)], left(320, 212 + k * 176, say, 20, bold=True))], *card(24, 416, 592, 54, BLUE, "Choose the template in the box Save in.", tsize=21)])


def person(x, y):
    return [rect(x - 13, y - 8, 26, 26, "#fde68a", INK, 3, 13), rect(x - 26, y + 22, 52, 48, "#93c5fd", INK, 3, 12)]


def house(x, y, w=110, h=74):
    return [rect(x, y, w, h, "#e0f2fe", INK, 2, 4), rect(x + w * 0.28, y + h * 0.45, w * 0.44, h * 0.45, "#fbbf24", INK, 2, 0), path_(f"M{x + w * 0.2} {y + h * 0.47} L{x + w * 0.5} {y + h * 0.15} L{x + w * 0.8} {y + h * 0.47} Z", "#dc2626", INK)]


def path_(d, fill, stroke, w=2):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'


def section_7():
    pic("section-7-captions-figures-and-an-index", "A page with a picture and a caption, a list of figures, and an index with page numbers", [
        sheet(16, 20, 170, 296, True), *house(36, 40, 130, 90), text(101, 156, "Figure 1", 20, bold=True, fill=WB), *rows(36, 178, 130, 5, 24), arrow(196, 90, 226, 90), arrow(196, 240, 226, 240), box(234, 20, 226, 138, BLUE, rx=10), left(250, 52, "Figures", 21, bold=True), *[q for k, n in enumerate("259") for q in (left(250, 82 + k * 26, "Figure " + str(k + 1), 18), right(446, 82 + k * 26, n, 18))], box(234, 176, 226, 140, GREEN, rx=10), left(250, 208, "Index", 21, bold=True), *[q for k, (a, n) in enumerate((("bats", "3, 7"), ("caves", "2"), ("water", "5"))) for q in (left(250, 238 + k * 26, a, 18), right(446, 238 + k * 26, n, 18))]])
    write("caption-labels", "A caption has a label, a number that Word counts, and your words", [
        head("Label + number + your words"), *[q for k, (t, w, c, n) in enumerate((("Figure", 130, BLUE, "label"), ("3", 60, AMBER, "Word counts"), ("The new front door", 270, GREEN, "your words"))) for q in (rect((60, 206, 282)[k], 66, w, 54, c[0], c[1], 3, 8), text((60, 206, 282)[k] + w / 2, 102, t, 24, bold=True), text((60, 206, 282)[k] + w / 2, 148, n, 19))],
        sheet(40, 172, 260, 210), *house(100, 188, 140, 100), text(170, 316, "Figure 1 Our house", 20, bold=True, fill=WB), text(170, 362, "below a picture", 19), sheet(340, 172, 260, 210), text(470, 206, "Table 1 Rent", 20, bold=True, fill=WB), *grid(370, 222, [100, 100], [["Flat", "Rent"], ["A7", "450"]], 19, 36), text(470, 362, "above a table", 19), *card(40, 400, 560, 66, AMBER, "Your own label: Photo, Map, Plan ...", tsize=21)])
    write("chapter-numbers", "Figure 2-1 is the first figure in chapter 2. The number of the chapter comes from the numbered heading", [
        head("Figure 2-1: chapter 2, figure 1"), *[q for k in range(2) for q in (sheet(40 + k * 300, 66, 260, 270, True), left(56 + k * 300, 102, f"{k + 1}  " + ("Houses", "Gardens")[k], 26, bold=True, fill=WB), *house(60 + k * 300, 118, 90, 60), text(105 + k * 300, 200, f"Figure {k + 1}-1", 18, bold=True), *house(60 + k * 300, 220, 90, 60), text(105 + k * 300, 302, f"Figure {k + 1}-2", 18, bold=True), *rows(170 + k * 300, 130, 116, 6, 26))],
        *card(40, 352, 270, 112, GREEN, "First", "Number the headings:", "Multilevel List", tsize=22), *card(330, 352, 270, 112, BLUE, "Then", "Numbering > Include", "chapter number", tsize=22)])
    write("table-of-figures", "A table of figures collects all the captions with one label, with their page numbers", [
        head("Word collects the captions"), *[q for k in range(3) for q in (sheet(24 + k * 86, 70 + k * 30, 120, 150, True), *house(36 + k * 86, 82 + k * 30, 96, 56), text(84 + k * 86, 160 + k * 30, f"Figure {k + 1}", 17, bold=True))], arrow(330, 190, 368, 190), sheet(376, 66, 244, 240, True), left(392, 102, "Figures", 23, bold=True, fill=WB), *[q for k, (t, n) in enumerate((("Figure 1 Door", "2"), ("Figure 2 Roof", "5"), ("Figure 3 Lift", "9"))) for q in (left(392, 142 + k * 44, t, 18), right(606, 142 + k * 44, n, 18), line(394, 150 + k * 44, 604, 150 + k * 44, LINE, 1))],
        *card(24, 330, 284, 126, BLUE, "One list for one label", "Figure: one list", "Table: another list", tsize=21), *card(332, 330, 284, 126, RED, "Not in the list?", "You typed the caption", "by hand.", tsize=21)])
    write("update-the-list", "After a change: first update the captions with F9, then update the entire table", [
        head("You changed something?"), *[q for k, (a, b, c, d) in enumerate((("1", "Ctrl + A, then F9", "The numbers of the captions", "are right again."), ("2", "Update entire table", "New words and new page", "numbers in the list."))) for q in (box(24, 66 + k * 118, 592, 104, (AMBER, GREEN)[k], rx=10), rect(42, 88 + k * 118, 60, 60, "#ffffff", INK, 3, 30), text(72, 128 + k * 118, a, 30, bold=True), left(122, 106 + k * 118, b, 25, bold=True), left(122, 134 + k * 118, c, 19), left(122, 158 + k * 118, d, 19))], *card(24, 310, 284, 150, BLUE, "Update page", "numbers only: the", "words of the list", "stay old", tsize=22), *card(332, 310, 284, 150, RED, "Never type in the list.", "At the next update,", "your words are gone.", tsize=21)])
    write("index-entries", "An index entry is a hidden field after the word. The index at the end shows the word and its pages", [
        head("Mark the word, and Word finds the page"), sheet(24, 66, 340, 190, True), left(40, 104, "The lift stops at floor 3.", 22), left(40, 144, "Ask for the key of the", 22), left(40, 184, "lift", 22, bold=True), rect(80, 162, 130, 32, "#f1f5f9", INK, 2, 3), left(88, 185, '{XE "lift"}', 21, bold=True, fill="#b45309"), left(218, 184, ".", 22), text(194, 236, "page 4", 18), arrow(372, 160, 418, 160), sheet(428, 66, 190, 190, True), left(444, 102, "Index", 23, bold=True, fill=WB), left(444, 142, "keys, 2", 21), left(444, 176, "lift, 4", 21, bold=True), left(444, 210, "rent, 1, 3", 21), *card(24, 280, 284, 176, BLUE, "Mark", "One entry, at this place.", "You can change the words", "of the entry.", tsize=23), *card(332, 280, 284, 176, GREEN, "Mark All", "The first time in each", "paragraph, with the same", "capital letters.", tsize=23)])
    write("subentries-see-ranges", "Three special index entries: a subentry under dogs, a See entry, and a page range", [
        head("Three special entries"), *[q for k, (a, code, l1, l2) in enumerate((("Subentry", '{XE "pets:dogs"}', "pets", "   dogs, 4"), ("Cross-reference", '{XE "cat" \\t "See pets"}', "cat, See pets", ""), ("Page range", '{XE "lift" \\r "Lift"}', "lift, 5\u20138", ""))) for q in (box(24, 64 + k * 118, 592, 104, COLS[k], rx=10), left(42, 98 + k * 118, a, 23, bold=True), left(42, 136 + k * 118, code, 20), arrow(352, 116 + k * 118, 398, 116 + k * 118), rect(410, 76 + k * 118, 190, 80, "#ffffff", LINE, 2, 4), left(424, 108 + k * 118, l1, 21, bold=True), left(424, 138 + k * 118, l2, 21))], *card(24, 418, 592, 54, PURPLE, "A page range needs a bookmark over all its pages.", tsize=21)])
    write("make-the-index", "The index is made from the entries. A change in the index itself is lost, so change the entry in the text", [
        head("The index comes from the entries"), *card(24, 64, 180, 130, BLUE, "Text", '{XE "lift"}', '{XE "rent"}', tsize=23), arrow(214, 128, 262, 128), *card(270, 64, 160, 130, GREEN, "Index", "lift, 4", "rent, 1", tsize=23), arrow(440, 128, 476, 128), *card(484, 64, 136, 130, AMBER, "Reader", "finds", "the page", tsize=22), box(24, 218, 592, 110, RED, rx=10), left(44, 252, "A mistake in the index?", 23, bold=True), left(44, 282, "Do not correct it there. Correct the entry in the text,", 20), left(44, 310, "and then click Update Index.", 20), *card(24, 348, 592, 112, PURPLE, "Before you print", "Hide the entries with \u00b6. When they are visible, the text", "is longer, and the page numbers are wrong.", tsize=23, size=20)])


def book(x, y, c, s, w=52, h=170):
    return [rect(x, y, w, h, c[0], c[1], 3, 5), f'<g transform="rotate(-90 {x + w / 2} {y + h / 2})">' + text(x + w / 2, y + h / 2 + 7, s, 19, bold=True) + "</g>"]


def section_8():
    pic("section-8-sources-and-bibliography", "Three books, a sentence with a citation, and a list of sources", [
        *book(18, 26, BLUE, "Varga"), *book(76, 26, GREEN, "Okoro"), *book(134, 26, AMBER, "Lind"), rect(12, 198, 182, 12, "#92400e", "#92400e", 1, 2), arrow(206, 116, 244, 116), sheet(256, 20, 204, 296, True), *rows(272, 46, 172, 2, 22), left(272, 104, "... warm", 19), rect(350, 84, 100, 28, "#dbeafe", WB, 2, 4), text(400, 105, "(Okoro)", 19, bold=True, fill=WB), *rows(272, 132, 172, 2, 22), line(272, 176, 444, 176, LINE, 2), left(272, 206, "References", 20, bold=True), *[left(272, 236 + k * 26, t, 18) for k, t in enumerate(("Lind, S.", "Okoro, D.", "Varga, I."))], *card(12, 230, 230, 84, PURPLE, "Say where you", "found it.", tsize=20)])
    write("why-we-name-sources", "One source has three parts: the source with its details, the citation in the text, and the line in the bibliography", [
        head("One source, three places"), box(24, 64, 180, 300, BLUE, rx=10), text(114, 98, "Source", 24, bold=True), *book(88, 114, GREEN, "Warm Flats", 52, 130), text(114, 276, "author, title,", 19), text(114, 302, "year, city,", 19), text(114, 328, "publisher", 19), arrow(212, 140, 252, 140), arrow(212, 280, 252, 280), *card(260, 64, 356, 140, GREEN, "Citation, in your text", "Old windows lose heat", "(Okoro, 2022).", tsize=23), *card(260, 224, 356, 140, AMBER, "Bibliography, at the end", "Okoro, D. (2022). Warm Flats.", "Leeds: Lantern House.", tsize=23, size=20), *card(24, 384, 592, 84, PURPLE, "You type the details once.", "Word writes the other two.", tsize=22)])
    write("citation-with-page", "A citation stands before the full stop. It has the name, the year and the page", [
        head("Name, year, page"), box(24, 66, 592, 104, BLUE, rx=10), left(44, 128, "Heat goes out", 23), rect(196, 98, 270, 44, "#ffffff", WB, 3, 6), text(331, 128, "(Okoro, 2022, p. 14)", 23, bold=True, fill=WB), left(472, 128, ".", 28, bold=True), text(476, 158, "full stop", 17),
        *[q for k, (a, b, c) in enumerate((("Okoro", "from the source", GREEN), ("2022", "from the source", GREEN), ("p. 14", "Edit Citation", AMBER))) for q in (box(24 + k * 204, 192, 184, 100, c, rx=10), text(116 + k * 204, 234, a, 25, bold=True), text(116 + k * 204, 270, b, 19))], *card(24, 312, 284, 150, PURPLE, "The name is in your", "sentence already?", "Okoro (2022) says ...", "Suppress: Author", tsize=21), *card(332, 312, 284, 150, RED, "Do not type the page", "into the citation itself.", "At the next update,", "it is gone.", tsize=21)])
    write("placeholder", "A placeholder keeps the place of a source that you do not know yet. Later, Edit Source fills in the details", [
        head("No details yet? Keep the place"), sheet(24, 70, 260, 150, True), *rows(40, 100, 226, 2, 24), left(40, 172, "... in May", 21), rect(134, 150, 130, 32, "#fef3c7", AMBER[1], 3, 4), text(199, 173, "(Bins23)", 21, bold=True), arrow(296, 146, 348, 146), text(322, 126, "later", 18), sheet(358, 70, 260, 150, True), *rows(374, 100, 226, 2, 24), left(374, 172, "... in May", 21), rect(466, 150, 142, 32, "#dcfce7", GREEN[1], 3, 4), text(537, 173, "(Lind, 2023)", 20, bold=True), *card(24, 244, 592, 90, BLUE, "Edit Source", "Fill in author, title and year. All its citations change.", tsize=23, size=20), *card(24, 352, 592, 112, RED, "Last name first", "Okoro, Daniel. Not: Daniel, Okoro. That gives (Daniel, 2022).", "A company goes into the box Corporate Author.", tsize=23, size=20)])
    write("source-manager", "The master list is on your computer, the current list is in the document. Copy brings a source from left to right", [
        head("Two lists"), *window(24, 62, 592, 270, "Source Manager"), left(44, 116, "Master List", 21, bold=True), left(376, 116, "Current List", 21, bold=True), *[q for k, t in enumerate(("Lind: Bins", "Okoro: Warm Flats", "Varga: Peat")) for q in (rect(44, 128 + k * 46, 210, 38, "#dbeafe" if k == 2 else "#ffffff", LINE, 2, 4), left(56, 153 + k * 46, t, 19))], *button(266, 184, 98, "Copy ->", True, 18, 38), *[q for k, t in enumerate(("\u2713  Okoro: Warm Flats", "?   Bins23")) for q in (rect(376, 128 + k * 46, 220, 38, "#ffffff", LINE, 2, 4), left(388, 153 + k * 46, t, 19))], text(149, 306, "this computer", 18), text(486, 306, "this document", 18), *card(24, 350, 284, 110, GREEN, "\u2713", "The text has a", "citation of it."), *card(332, 350, 284, 110, AMBER, "?", "A placeholder:", "details are missing.")])
    write("bibliography-styles", "The same source in APA and in MLA. Word writes the sixth edition of APA", [
        head("One source, two styles"), *card(24, 62, 592, 112, BLUE, "APA (Sixth Edition)", "In the text: (Okoro, 2022, p. 14)", "Okoro, D. (2022). Warm Flats. Leeds: Lantern House.", tsize=22, size=19), *card(24, 190, 592, 112, GREEN, "MLA (Seventh Edition)", "In the text: (Okoro 14)", "Okoro, Daniel. Warm Flats. Leeds: Lantern House, 2022.", tsize=22, size=19), box(24, 318, 592, 150, AMBER, rx=10), left(44, 352, "Your school wants APA 7? Word cannot do it.", 22, bold=True), left(44, 384, "1. Finish the text.   2. Convert to static text.", 19), left(44, 412, "3. Correct it by hand. In APA 7, a book has no city:", 19), left(44, 444, "Okoro, D. (2022). Warm Flats. Lantern House.", 19, bold=True)])


def ctl(x, y, w, s, c=("#ffffff", "#475569"), h=36, size=18):
    return [rect(x, y, w, h, c[0], c[1], 2, 4), left(x + 10, y + h / 2 + size * 0.35, s, size)]


def section_9():
    pic("section-9-fields-and-forms-for-work", "A form with a list, a date, a tick box and a picture, and a field with its result", [
        sheet(16, 18, 270, 300, True), left(34, 54, "Repair form", 24, bold=True, fill=WB), *ctl(34, 72, 234, "Room: Kitchen"), text(250, 97, "\u25bc", 16), *ctl(34, 118, 234, "Date: 4 May"), *ctl(34, 164, 26, "\u2713", GREEN, 28), left(70, 184, "urgent", 19), *house(34, 206, 110, 70), *ctl(160, 222, 108, "+ Add", BLUE), box(306, 18, 154, 138, AMBER, rx=10), left(320, 50, "{ NUMWORDS }", 17, bold=True), arrow(382, 64, 382, 96), text(382, 130, "248", 32, bold=True, fill=WB), *card(306, 176, 154, 142, PURPLE, "Locked", "and nobody", "can break it", tsize=20)])
    write("the-field-box", "The Field box has categories, names and formats. Word shows the result of the code", [
        head("Categories, names, format"), *window(24, 60, 592, 250, "Field"), left(44, 116, "Categories", 19, bold=True), *ctl(44, 126, 170, "Doc. Information"), left(230, 116, "Field names", 19, bold=True), *[q for k, t in enumerate(("Author", "FileName", "NumWords")) for q in (rect(230, 126 + k * 38, 170, 34, "#dbeafe" if k == 2 else "#ffffff", LINE, 2, 3), left(242, 149 + k * 38, t, 19))], left(416, 116, "Format", 19, bold=True), *ctl(416, 126, 180, "UPPERCASE"), left(44, 280, "{ NUMWORDS }", 21, bold=True, fill="#b45309"), *button(500, 258, 96, "OK", True, 18, 36),
        *card(24, 328, 284, 134, BLUE, "Code", "what Word must do", "Alt + F9 shows it", tsize=23), *card(332, 328, 284, 134, GREEN, "Result", "what you see: 248", "F9 makes it new", tsize=23)])
    write("styleref-and-properties", "StyleRef takes the text of the nearest heading into the header. A property is typed once and shown in many places", [
        head("Type once, show everywhere"), *[q for k, t in enumerate(("Pets", "Parking")) for q in (sheet(24 + k * 150, 66, 136, 180, True), rect(34 + k * 150, 76, 116, 28, "#ede9fe", PURPLE[1], 2, 3), text(92 + k * 150, 96, t, 18, bold=True), left(36 + k * 150, 138, t, 22, bold=True, fill=WB), *rows(36 + k * 150, 156, 112, 3, 22))], left(330, 100, "StyleRef", 24, bold=True), left(330, 132, "The header takes the", 20), left(330, 158, "text of the heading on", 20), left(330, 184, "each page.", 20),
        *pill(24, 316, 210, "Contract = GR-204", AMBER, 20, 54), *[q for k in range(3) for q in (arrow(244, 343, 296, 300 + k * 44), rect(302, 282 + k * 48, 150, 38, "#ffffff", LINE, 2, 4), text(377, 308 + k * 48, "GR-204", 20, bold=True))], left(470, 312, "DocProperty", 21, bold=True), left(470, 340, "One change,", 19), left(470, 366, "then F9.", 19), text(320, 460, "File > Info > Properties > Advanced Properties > Custom", 18)])
    write("update-lock-unlink", "Update makes the result new, lock keeps it, unlink makes normal text", [
        head("Three things to do with a field"), *[q for k, (a, b, c, d) in enumerate((("Update", "F9", "The result is new.", "4 May  ->  5 May"), ("Lock", "Ctrl + F11", "The result stays, but it is still a field.", "You can unlock it: Ctrl + Shift + F11"), ("Unlink", "Ctrl + Shift + F9", "Now it is normal text, for ever.", "There is no way back, only Undo."))) for q in (box(24, 62 + k * 128, 592, 114, (GREEN, AMBER, RED)[k], rx=10), left(44, 100 + k * 128, a, 26, bold=True), rect(230, 74 + k * 128, 230, 38, "#ffffff", INK, 2, 6), text(345, 100 + k * 128, b, 20, bold=True), left(44, 136 + k * 128, c, 20), left(44, 162 + k * 128, d, 19))], text(320, 464, "Alt + F9 shows the codes of all fields.", 20, bold=True)])
    write("more-controls", "Drop-down list: only the items. Combo box: the items or your own words. Picture and building block gallery", [
        head("Which control?"), *[q for k, (a, b, c) in enumerate((("Drop-Down List", "choose, and nothing else", BLUE), ("Combo Box", "choose, or type your own", GREEN), ("Picture", "one place for one photo", AMBER), ("Building Block Gallery", "choose a ready text", PURPLE))) for q in (box(24, 62 + k * 102, 592, 92, c, rx=10), left(44, 100 + k * 102, a, 23, bold=True), left(44, 130 + k * 102, b, 19))],
        *ctl(400, 86, 190, "Kitchen"), text(572, 111, "\u25bc", 16), *ctl(400, 188, 190, "Bike shed (typed)"), *house(450, 274, 90, 66), *ctl(400, 380, 190, "Quiet hours start ..."), ])
    write("repeating-section", "One item has three lines. A click on plus adds the same lines again, with empty controls", [
        head("The form grows"), rect(40, 66, 8, 110, WB, WB, 1, 0), *ctl(60, 70, 250, "Name: Ms Ito"), *ctl(60, 114, 250, "Room: Kitchen"), text(185, 172, "item 1", 18), arrow(330, 120, 392, 120), text(361, 100, "+", 32, bold=True), *[q for k in range(2) for q in (rect(410, 66 + k * 118, 8, 96, (WB, GREEN[1])[k], (WB, GREEN[1])[k], 1, 0), *ctl(428, 70 + k * 118, 186, ("Name: Ms Ito", "Name: ...")[k]), *ctl(428, 112 + k * 118, 186, ("Room: Kitchen", "Room: ...")[k]))], *card(24, 310, 284, 150, BLUE, "Good for", "witnesses, broken", "things, children,", "visitors", tsize=23), *card(332, 310, 284, 150, GREEN, "First the controls,", "then select the lines,", "then Repeating Section", "Content Control", tsize=21)])
    write("control-settings", "The properties of a control: title, prompt, style and two locks", [
        head("Four settings that help"), *[q for k, (a, b, c, d) in enumerate((("Title", "the name on the control", "Phone number", BLUE), ("Prompt", "the words in the empty control", "e.g. 0123 456 789", GREEN), ("Style", "the look of the answer", "0987 654 321", AMBER))) for q in (box(24, 60 + k * 84, 592, 74, d, rx=10), left(44, 92 + k * 84, a, 23, bold=True), left(44, 120 + k * 84, b, 19), rect(390, 76 + k * 84, 210, 40, "#ffffff", LINE, 2, 4), text(495, 103 + k * 84, c, 19, bold=k == 2, fill=WB if k == 2 else INK))],
        *card(24, 318, 284, 144, RED, "Lock 1", "The control cannot be", "deleted. People can still", "fill it in.", tsize=23), *card(332, 318, 284, 144, PURPLE, "Lock 2", "The contents cannot be", "edited. Good for a text", "that must not change.", tsize=23)])


def section_10():
    pic("section-10-mail-merge-for-work", "Three envelopes with different addresses, and a list with a tick, a tick and a cross", [
        *[q for k in range(3) for q in (rect(18 + k * 24, 24 + k * 40, 250, 130, "#ffffff", INK, 3, 5), rect(230 + k * 24, 34 + k * 40, 28, 32, "#fecaca", RED[1], 2, 2), *rows(130 + k * 24, 90 + k * 40, 100, 3, 18))], sheet(332, 20, 128, 200, True), *[q for k, (t, c) in enumerate((("Ito", GREEN), ("Ng", GREEN), ("Ng", RED), ("Berg", GREEN))) for q in (rect(344, 36 + k * 44, 26, 26, c[0], c[1], 3, 4), left(382, 57 + k * 44, t, 20))], *card(18, 256, 442, 62, AMBER, "Check first. Then print.", tsize=23)])
    write("envelope-parts", "An envelope has a return address at the top left and the delivery address below. Letter and envelope use the same list", [
        head("Who sends it, and who gets it"), rect(40, 70, 560, 240, "#ffffff", INK, 3, 8), rect(520, 86, 62, 70, "#fecaca", RED[1], 3, 3), text(551, 128, "stamp", 17), rect(56, 86, 220, 76, "#dbeafe", WB, 2, 4), left(68, 114, "Gannet Row Homes", 19), left(68, 142, "3 Harbour Road", 19), text(166, 184, "return address", 18, bold=True, fill=WB), rect(290, 186, 270, 96, "#dcfce7", GREEN[1], 2, 4), left(304, 216, "\u00abAddressBlock\u00bb", 22, bold=True), left(304, 246, "one for each person", 19), text(425, 304, "", 1), text(180, 268, "delivery address", 18, bold=True, fill=GREEN[1]), arrow(256, 262, 284, 248),
        *card(24, 336, 284, 126, AMBER, "DL", "11 x 22 cm: for a letter", "that is folded two times", tsize=23), *card(332, 336, 284, 126, PURPLE, "Omit", "No return address, when", "it is printed already", tsize=23)])
    write("find-duplicates", "Two records with the same name: Word puts them in a group, and you take the tick away from one", [
        head("One person, two letters?"), *window(24, 62, 592, 210, "Find Duplicates"), left(44, 118, "Group 1", 21, bold=True), *[q for k, (t, on) in enumerate((("Ms   Yuki   Ito   Flat A7", True), ("Yuki   Ito   Flat 7", False))) for q in (rect(44, 134 + k * 52, 552, 42, "#ffffff", LINE, 2, 4), rect(56, 143 + k * 52, 24, 24, "#ffffff", INK, 2, 3), *([line(60, 155 + k * 52, 67, 163 + k * 52, GREEN[1], 5), line(67, 163 + k * 52, 78, 145 + k * 52, GREEN[1], 5)] if on else []), left(96, 162 + k * 52, t, 20))],
        *card(24, 292, 284, 170, BLUE, "Same name, but two", "people? Then keep both.", "Father and son can have", "the same name. Look at", "the address.", tsize=20), *card(332, 292, 284, 170, AMBER, "Better: repair the list", "The tick helps only this", "one merge. Delete the", "record in the file, and it", "is gone for ever.", tsize=20)])
    write("check-for-errors", "Word finds fields that are not in the list. It does not find empty or wrong data", [
        head("What Word checks, and what it does not"), *card(24, 62, 592, 130, GREEN, "Word finds", "a field in the letter that is not in the list:", "\u00abFristname\u00bb: Invalid Merge Field", tsize=25, size=21), *card(24, 208, 592, 130, RED, "Word does not find", "an empty postcode, a wrong name,", "the 31st of February, two spaces", tsize=25, size=21), *pill(24, 356, 184, "1. Check", BLUE, 21, 54), arrow(212, 383, 236, 383), *pill(240, 356, 184, "2. Preview", AMBER, 21, 54), arrow(428, 383, 452, 383), *pill(456, 356, 160, "3. Print", GREEN, 21, 54), text(320, 452, "Two minutes of checking can save 200 envelopes.", 20, bold=True)])
    write("merge-to-email", "Word gives each message to Outlook: the To field, the subject line and the format", [
        head("From Word to the Outbox"), *card(24, 62, 176, 150, BLUE, "Word", "the letter", "and the list", tsize=25), arrow(206, 136, 240, 136), *card(246, 62, 160, 150, PURPLE, "Outlook", "classic, on", "Windows", tsize=25), arrow(412, 136, 446, 136), *[q for k in range(3) for q in (rect(452 + k * 12, 72 + k * 40, 140, 52, "#ffffff", INK, 2, 4), line(452 + k * 12, 72 + k * 40, 522 + k * 12, 100 + k * 40, INK, 2), line(522 + k * 12, 100 + k * 40, 592 + k * 12, 72 + k * 40, INK, 2))],
        *[q for k, (a, b) in enumerate((("To", "the field with the e-mail addresses"), ("Subject line", "never leave it empty"), ("Mail format", "HTML keeps the look of your letter"))) for q in (box(24, 238 + k * 56, 592, 48, COLS[k], rx=8), left(44, 269 + k * 56, a, 21, bold=True), left(210, 269 + k * 56, b, 20))], *card(24, 412, 592, 56, RED, "There is no Undo. Send one message to yourself first.", tsize=20)])


n = 1
while f"section_{n}" in globals() and globals()[f"section_{n}"].__module__ == __name__:   # every import draws the pictures again: they are always the same
    globals()[f"section_{n}"]()
    n += 1
if __name__ == "__main__":
    print("wrote", len(ALT), "drawings to", OUT)
