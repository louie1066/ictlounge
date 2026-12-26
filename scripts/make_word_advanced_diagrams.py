"""Draws the SVG diagrams for Word for A-Level IT into images/word-advanced/. Run: python3 scripts/make_word_advanced_diagrams.py
The same look and helpers as Word for IGCSE ICT: 640 x 480, text 17px or larger. Section pictures are 480 x 340. Add each new section as a new function. New file names only."""
import make_word_igcse_diagrams as D
from make_word_igcse_diagrams import *   # noqa: F401,F403

OUT = D.OUT.parent / "word-advanced"
OUT.mkdir(parents=True, exist_ok=True)
ALT = {}


def arrow(x1, y1, x2, y2, width=5):
    return D.arrow(f"M{x1} {y1}L{x2} {y2}", width=width)


def write(name, alt, parts, h=480, w=640):
    ALT[name] = alt
    (OUT / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")


def pic(name, alt, parts):
    write(name, alt, parts, h=340, w=480)


def field(x, y, s, size=18, w=None):
    """A merge field with its grey background. x is the left side, y the line of the text."""
    w = w or round(len(s) * size * 0.56 + 10)
    return [f'<rect x="{x}" y="{y - size}" width="{w}" height="{size + 8}" rx="4" fill="#dbe3ee"/>', left(x + 5, y, s, size)]


def grid(x, y, ws, rows_, size=17, h=30, head_=True):
    """A small table of data."""
    out = []
    for r, row in enumerate(rows_):
        cx = x
        for c, t in enumerate(row):
            out += [rect(cx, y + r * h, ws[c], h, "#dbeafe" if head_ and r == 0 else "#ffffff", WB if head_ and r == 0 else LINE, 2, 0), left(cx + 7, y + r * h + h - 9, t, size, bold=head_ and r == 0)]
            cx += ws[c]
    return out


def codebox(x, y, w, h, *lines, size=18, gap=26):
    return [box(x, y, w, h, PURPLE, rx=8), *[left(x + 14, y + 28 + k * gap, t, size, mono=True) for k, t in enumerate(lines)]]


def section_1():
    pic("section-1-your-first-mail-merge", "One letter with merge fields and one list of names make three finished letters", [
        sheet(20, 20, 150, 170, True), text(95, 52, "Dear", 18), *field(40, 82, "«Name»", 18, 78), *rows(36, 106, 118, 4), *grid(20, 212, [150], [["Name"], ["Ana"], ["Ben"], ["Eli"]], 17, 28),
        arrow(182, 150, 236, 150), *[q for k, n in enumerate(("Ana", "Ben", "Eli")) for q in (sheet(256 + k * 34, 24 + k * 68, 140, 160), left(272 + k * 34, 58 + k * 68, f"Dear {n},", 19, bold=True), *rows(272 + k * 34, 80 + k * 68, 108, 4 if k == 2 else 1))]])
    write("mail-merge-idea", "A letter with the fields Title and Last_Name and a list with three people are merged into three finished letters", [
        head("One letter + one list = many letters"), text(130, 78, "master document", 20, bold=True), sheet(24, 90, 212, 160, True), left(42, 124, "Dear", 19), *field(90, 124, "«Title»", 18, 60), *field(42, 154, "«Last_Name»", 18, 118), left(161, 154, ",", 19), *rows(42, 180, 176, 3, 18),
        text(130, 284, "data source", 20, bold=True), *grid(24, 296, [66, 146], [["Title", "Last_Name"], ["Ms", "Silva"], ["Mr", "Cole"], ["Dr", "Adeyemi"]], 18, 34),
        arrow(248, 180, 312, 220), arrow(248, 340, 312, 280), text(300, 254, "merge", 21, bold=True, fill=WB), text(490, 78, "merged document", 20, bold=True),
        *[q for k, n in enumerate(("Ms Silva", "Mr Cole", "Dr Adeyemi")) for q in (sheet(364 + k * 14, 92 + k * 122, 236, 112), left(382 + k * 14, 126 + k * 122, f"Dear {n},", 21, bold=True), *rows(382 + k * 14, 150 + k * 122, 196, 3, 18))]])
    write("record-and-field", "A list with the field names in the first row. One row is a record. One column is a field", [
        head("Records and fields"), *grid(60, 100, [90, 150, 150, 170], [["Title", "First_Name", "Last_Name", "Town"], ["Ms", "Ana", "Silva", "Otter Bay"], ["Mr", "Ben", "Cole", "Westhaven"], ["Dr", "Chloe", "Adeyemi", "Otter Bay"]], 20, 44),
        text(320, 84, "field names: always the first row", 20, bold=True, fill=WB), f'<rect x="54" y="186" width="572" height="48" rx="6" fill="none" stroke="{AMBER[1]}" stroke-width="5"/>', f'<rect x="446" y="94" width="184" height="188" rx="6" fill="none" stroke="{GREEN[1]}" stroke-width="5" stroke-dasharray="12 7"/>',
        *card(24, 310, 288, 146, AMBER, "Record = one row", "All the data about one", "person or thing.", "Here: everything about Ben."), *card(328, 310, 288, 146, GREEN, "Field = one column", "One kind of data.", "Here: the town of", "every person.")])
    write("link-letter-and-list", "Three steps: Select Recipients, Use an Existing List, choose the file and the sheet. Then the letter remembers where the list is", [
        head("Link the letter to its list"), *[q for k, (a, b) in enumerate((("Mailings", "Select Recipients"), ("Use an Existing List", "find members.xlsx"), ("Select Table", "choose the sheet, OK"))) for q in (box(24, 66 + k * 86, 330, 70, (BLUE, GREEN, AMBER)[k], rx=10), *num(56, 101 + k * 86, k + 1), left(86, 96 + k * 86, a, 21, bold=True), left(86, 122 + k * 86, b, 19))],
        sheet(410, 70, 130, 110, True), left(426, 104, "letter.docx", 18, bold=True), *rows(426, 126, 98, 3), sheet(450, 214, 150, 100), left(462, 246, "members.xlsx", 18, bold=True), *rows(464, 268, 120, 2), f'<path d="M475 184v26" stroke="{WB}" stroke-width="6"/>', text(560, 206, "linked", 19, bold=True, fill=WB),
        *card(24, 336, 592, 122, RED, "The letter remembers the place of the list", "If you move or rename members.xlsx, Word cannot find it.", "Keep both files in the same folder.")])
    write("spaces-between-fields", "Without spaces the result is DearMsSilva. With spaces and a comma typed between the fields the result is Dear Ms Silva, with a comma", [
        head("You type the spaces and the comma"), text(320, 88, "no spaces typed", 20, bold=True, fill=RED[1]), left(70, 130, "Dear", 22), *field(120, 130, "«Title»", 22, 74), *field(196, 130, "«Last_Name»", 22, 142), arrow(364, 122, 412, 122), left(428, 130, "DearMsSilva", 23, bold=True), cross(592, 112),
        line(24, 164, 616, 164, "#cbd5e1", 3), text(320, 202, "spaces and a comma typed", 20, bold=True, fill=GREEN[1]), left(34, 246, "Dear", 22), rect(85, 226, 12, 26, "#fef3c7", AMBER[1], 2, 2), *field(101, 246, "«Title»", 22, 74), rect(179, 226, 12, 26, "#fef3c7", AMBER[1], 2, 2), *field(195, 246, "«Last_Name»", 22, 142), rect(341, 224, 16, 32, "#fef3c7", AMBER[1], 2, 2), left(346, 246, ",", 24, bold=True), arrow(366, 238, 402, 238), left(412, 246, "Dear Ms Silva,", 22, bold=True), tick(584, 240),
        *card(24, 286, 592, 172, BLUE, "Word puts in only the data", "«First_Name» «Last_Name»   one space between them", "«Town», «Postcode»   a comma and a space", "£«Fee»   the £ is text that you type", "", size=21)])
    write("preview-checklist", "Five things to look for in the preview: spaces, commas, empty lines, wrong field, every record", [
        head("Look at every letter"), *[q for k, (a, b) in enumerate((("Spaces", "not DearMs and not Dear  Ms"), ("Signs", "commas, full stops, £"), ("Empty lines", "a gap where data is missing"), ("The right field", "a town where a town belongs"), ("Every record", "use the arrows to the last one"))) for q in (box(24, 66 + k * 80, 592, 66, (BLUE, GREEN)[k % 2], rx=8), rect(42, 84 + k * 80, 30, 30, "#ffffff", INK), f'<path d="M48 {99 + k * 80}l7 8l12 -16" fill="none" stroke="{GREEN[1]}" stroke-width="4"/>', left(90, 107 + k * 80, a, 22, bold=True), left(262, 107 + k * 80, b, 20))]])
    write("two-files-to-save", "Finish and Merge makes a second document. Save the master document with its fields and the merged document with the finished letters", [
        head("After the merge you have two documents"), *card(24, 70, 284, 250, BLUE, "Master document"), left(44, 134, "Dear", 20), *field(94, 134, "«Title»", 19, 64), *field(44, 166, "«Last_Name»", 19, 124), left(170, 166, ",", 20), *rows(44, 194, 240, 3), left(44, 262, "Has the fields.", 20), left(44, 290, "You can merge it again.", 20),
        *card(332, 70, 284, 250, GREEN, "Merged document"), left(352, 134, "Dear Ms Silva,", 20, bold=True), *rows(352, 158, 240, 2), left(352, 204, "Dear Mr Cole,", 20, bold=True), *rows(352, 228, 240, 1), left(352, 262, "Has only text.", 20), left(352, 290, "One letter for each person.", 20),
        *card(24, 344, 592, 114, AMBER, "Save both", "The master document proves how you did it.", "The merged document proves that it works.", size=21)])


if __name__ != "__never__":
    for f in [v for k, v in sorted(globals().items(), key=lambda x: int(x[0].split("_")[1]) if x[0].startswith("section_") else 0) if k.startswith("section_") and v.__module__ == __name__]:
        f()
