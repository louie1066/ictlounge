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
    return [box(x, y, w, h, PURPLE, rx=8), *[left(x + 14, y + 16 + size + k * gap, t, size, mono=True) for k, t in enumerate(lines)]]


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


def section_2():
    pic("section-2-fields-that-look-right", "A letter where the date 4/10/2027 becomes 10 April 2027 and the number 85 becomes 85.00 pounds", [
        sheet(20, 24, 200, 292, True), left(38, 62, "Dear Ms Silva,", 20, bold=True), *rows(38, 88, 164, 2), *field(38, 146, "4/10/2027", 20, 104), *rows(38, 174, 164, 2), *field(38, 232, "85", 20, 36), *rows(38, 260, 164, 2),
        arrow(156, 139, 252, 139), arrow(88, 225, 252, 225), box(262, 108, 200, 58, GREEN, rx=8), text(362, 145, "10 April 2027", 23, bold=True), box(262, 196, 200, 58, GREEN, rx=8), text(362, 233, "\u00a385.00", 25, bold=True)])
    write("repair-the-list", "Four problems in a list: a title above the names, a whole name in one field, two records in one row, and an empty row", [
        head("Is the list ready for Word?"), *[q for k, (a, b, c) in enumerate((("A title in row 1", "Word reads it as field names", "delete the title row"), ("Ms Ana Silva in one field", "you cannot use only Silva", "make three fields"), ("Two fields with one name", "Word cannot tell them apart", "Phone and Phone_2"), ("An empty row", "it can make an empty letter", "delete the row"))) for q in (box(24, 62 + k * 101, 592, 90, (AMBER, BLUE)[k % 2], rx=9), left(42, 96 + k * 101, a, 22, bold=True), left(42, 128 + k * 101, b, 19), cross(326, 98 + k * 101), arrow(356, 107 + k * 101, 394, 107 + k * 101), left(404, 114 + k * 101, c, 20, bold=True))]])
    write("address-block-or-fields", "Left: four single fields on four lines. Right: one Address Block. Both give the same address", [
        head("Two ways to write an address"), sheet(24, 64, 284, 180), left(40, 94, "single fields", 19, bold=True), *field(40, 126, "\u00abTitle\u00bb", 17, 58), *field(102, 126, "\u00abLast_Name\u00bb", 17, 108), *field(40, 158, "\u00abAddress\u00bb", 17, 86), *field(40, 190, "\u00abTown\u00bb", 17, 64), *field(40, 222, "\u00abPostcode\u00bb", 17, 94),
        sheet(332, 64, 284, 180), left(348, 94, "one block", 19, bold=True), *field(348, 126, "\u00abAddressBlock\u00bb", 17, 136), arrow(166, 250, 240, 282), arrow(474, 250, 400, 282),
        box(190, 290, 260, 130, GREEN, rx=8), left(210, 322, "Ms Ana Silva", 20, bold=True), left(210, 350, "4 Quay Street", 20), left(210, 378, "Otter Bay", 20), left(210, 406, "OB1 4QS", 20), text(320, 456, "An exam often asks for single fields, one on each line.", 21, bold=True)])
    write("field-code-parts", "The code MERGEFIELD Start_Date with the switch backslash at and the format d MMMM yyyy in quotation marks, with a label for each part", [
        head("Inside a merge field"), *codebox(24, 66, 592, 56, '{ MERGEFIELD Start_Date \\@ "d MMMM yyyy" }', size=20), arrow(110, 172, 110, 128), arrow(256, 172, 256, 128), arrow(352, 172, 352, 128), arrow(456, 172, 456, 128),
        text(110, 196, "what it is", 20, bold=True), text(250, 196, "field name", 20, bold=True), text(352, 196, "switch", 20, bold=True), text(476, 196, "format", 20, bold=True), *card(24, 224, 288, 112, BLUE, "Alt + F9", "all the codes", "on or off"), *card(328, 224, 288, 112, BLUE, "Shift + F9", "only the code of the", "field that you clicked"),
        *card(24, 352, 592, 108, AMBER, "Change a code with care", "Keep the { } and both quotation marks.", "Then press F9, or click Preview Results twice.", size=21)])
    p = [head("Letters for a date: Saturday 5 June 2027")]
    for k, (a, b, c) in enumerate((("d", "5", "day, short"), ("dd", "05", "day, two digits"), ("dddd", "Saturday", "name of the day"), ("MM", "06", "month, two digits"), ("MMM", "Jun", "month, three letters"), ("MMMM", "June", "name of the month"), ("yy", "27", "year, two digits"), ("yyyy", "2027", "whole year"))):
        y = 58 + k * 46
        p += [rect(24, y, 130, 42, PURPLE[0], PURPLE[1], 2, 0), left(40, y + 29, a, 22, bold=True, mono=True), rect(154, y, 170, 42, "#ffffff", LINE, 2, 0), left(170, y + 29, b, 22, bold=True), rect(324, y, 292, 42, "#ffffff", LINE, 2, 0), left(340, y + 28, c, 20)]
    write("date-letters", "A table of date letters with examples: d is 5, dd is 05, dddd is Saturday, MM is 06, MMM is Jun, MMMM is June, yy is 27, yyyy is 2027", [*p, text(320, 456, "Capital M is the month. Small m is minutes!", 22, bold=True, fill=RED[1])])
    write("number-pictures", "Number formats: 0.00 gives 85.00, pound sign 0.00 gives 85.00 pounds, comma format gives 1,250.50, and 0 gives 1251", [
        head("Formats for numbers and money"), *[q for k, (a, b, c) in enumerate((('\\# "0.00"', "85", "85.00"), ('\\# "\u00a30.00"', "7.5", "\u00a37.50"), ('\\# "\u00a3#,##0.00"', "1250.5", "\u00a31,250.50"), ('\\# "0"', "1250.5", "1251"))) for q in (box(24, 62 + k * 68, 250, 56, PURPLE, rx=8), left(40, 98 + k * 68, a, 21, bold=True, mono=True), text(330, 98 + k * 68, b, 22), arrow(380, 91 + k * 68, 428, 91 + k * 68), box(440, 62 + k * 68, 176, 56, GREEN, rx=8), text(528, 99 + k * 68, c, 24, bold=True))],
        *card(24, 344, 288, 116, BLUE, "0", "a digit always shows", "7 with 0.00 is 7.00"), *card(328, 344, 288, 116, BLUE, "#,##0", "a comma after thousands", "1250 is 1,250")])
    write("today-and-properties", "A letter with today's date at the top, and the company name and author at the bottom, which come from the document properties", [
        head("Facts that are not in the list"), sheet(24, 64, 300, 392, True), *field(170, 104, "26 December 2026", 16, 144), *rows(44, 140, 256, 7, 24), left(44, 326, "Yours sincerely", 18), *field(44, 362, "Mina Okoro", 18, 104), *field(44, 396, "Otter Bay Sailing School", 18, 212),
        *card(344, 64, 272, 170, AMBER, "Date field", "DATE", "The day when you open", "or print the letter.", "It changes tomorrow."), *card(344, 252, 272, 204, GREEN, "Document property", "Title, Author, Company", "They are saved with the", "file: File > Info.", "Every letter gets the", "same words.")])


def section_3():
    pic("section-3-choose-who-gets-a-letter", "A list of six people goes through a filter, and only the three people from Otter Bay get a letter", [
        *grid(16, 40, [70, 110], [["Name", "Town"], ["Ana", "Otter Bay"], ["Ben", "Westhaven"], ["Fay", "Otter Bay"], ["Eli", "Westhaven"], ["Hana", "Otter Bay"]], 17, 36), f'<path d="M222 70h96l-34 74v96l-28 22v-118z" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="5" stroke-linejoin="round"/>', text(270, 58, "filter", 21, bold=True), arrow(302, 200, 338, 200),
        *[q for k, n in enumerate(("Ana", "Fay", "Hana")) for q in (sheet(350, 30 + k * 100, 116, 84, True), left(364, 64 + k * 100, f"Dear {n}", 18, bold=True), *rows(364, 82 + k * 100, 88, 2))]])
    write("tick-boxes", "The Mail Merge Recipients box: Ana, Chloe and Dina are ticked and get a letter, Ben has no tick and gets none", [
        head("Mail Merge Recipients"), *[q for k, (n, t, on) in enumerate((("Ana", "Otter Bay", 1), ("Ben", "Westhaven", 0), ("Chloe", "Otter Bay", 1), ("Dina", "Little Marrow", 1))) for q in (rect(40, 64 + k * 54, 360, 54, "#ffffff" if on else "#f1f5f9", LINE, 2, 0), rect(56, 78 + k * 54, 26, 26, "#ffffff", INK), *([tick(59, 91 + k * 54, 0.8)] if on else []), left(100, 98 + k * 54, n, 21, bold=True), left(210, 98 + k * 54, t, 20), arrow(410, 91 + k * 54, 446, 91 + k * 54), text(530, 98 + k * 54, "gets a letter" if on else "no letter", 20, bold=True, fill=GREEN[1] if on else RED[1]))],
        *card(24, 300, 592, 156, AMBER, "Good for one or two people", "For 200 people, use a filter. It is faster,", "and you cannot miss anybody.", size=21)])
    write("sort-the-letters", "The list in the order of typing on the left, and sorted by town and then by last name on the right", [
        head("The letters come in the order of the list"), text(150, 76, "as typed", 20, bold=True), *grid(24, 88, [110, 142], [["Last_Name", "Town"], ["Silva", "Otter Bay"], ["Cole", "Westhaven"], ["Adeyemi", "Otter Bay"], ["Brandt", "Westhaven"]], 18, 38), arrow(288, 180, 352, 180), text(490, 76, "sorted", 20, bold=True, fill=GREEN[1]), *grid(364, 88, [110, 142], [["Last_Name", "Town"], ["Adeyemi", "Otter Bay"], ["Silva", "Otter Bay"], ["Brandt", "Westhaven"], ["Cole", "Westhaven"]], 18, 38),
        *card(24, 304, 288, 152, BLUE, "Sort by: Town", "First all the letters for", "Otter Bay, then those", "for Westhaven."), *card(328, 304, 288, 152, BLUE, "Then by: Last_Name", "If the town is the same,", "the last name decides.")])
    write("filter-rule", "A filter rule has three parts: the field Town, the comparison Equal to, and the value Otter Bay", [
        head("A filter rule is a question"), *[q for k, (a, b, c) in enumerate((("Field", "Town", BLUE), ("Comparison", "Equal to", AMBER), ("Compare to", "Otter Bay", GREEN))) for q in (box(24 + k * 200, 66, 190, 96, c, rx=9), text(119 + k * 200, 98, a, 19), text(119 + k * 200, 138, b, 24, bold=True))], text(320, 206, "Is the town equal to Otter Bay?", 24, bold=True),
        *[q for k, (n, t, on) in enumerate((("Ana", "Otter Bay", 1), ("Ben", "Westhaven", 0), ("Dina", "Little Marrow", 0), ("Fay", "Otter Bay", 1))) for q in (rect(60, 228 + k * 56, 330, 48, "#ffffff"), left(80, 260 + k * 56, n, 21, bold=True), left(190, 260 + k * 56, t, 20), text(500, 260 + k * 56, "yes: a letter" if on else "no", 21, bold=True, fill=GREEN[1] if on else RED[1]))]])
    write("and-or", "Two circles. And: only the part where both circles overlap. Or: both whole circles", [
        head("And: both. Or: one is enough."), *[q for x, name, both in ((24, "And", True), (328, "Or", False)) for q in (rect(x, 60, 288, 250, "#ffffff"), f'<circle cx="{x + 104}" cy="190" r="80" fill="{"#ffffff" if both else GREEN[0]}" stroke="{WB}" stroke-width="4"/>', f'<circle cx="{x + 184}" cy="190" r="80" fill="{"#ffffff" if both else GREEN[0]}" stroke="{WB}" stroke-width="4"/>', *([f'<path d="M{x + 144} 121a80 80 0 0 1 0 138a80 80 0 0 1 0 -138z" fill="{GREEN[0]}" stroke="{WB}" stroke-width="4"/>'] if both else [f'<path d="M{x + 144} 121a80 80 0 0 1 0 138a80 80 0 0 1 0 -138z" fill="none" stroke="{WB}" stroke-width="3"/>']),
            text(x + 144, 94, name, 25, bold=True), text(x + 62, 197, "Otter", 18), text(x + 62, 217, "Bay", 18), text(x + 226, 197, "owes", 18), text(x + 226, 217, "money", 18))], *card(24, 326, 288, 132, BLUE, "Town = Otter Bay And", "Owed > 0", "Only people in Otter Bay", "who owe money."), *card(328, 326, 288, 132, BLUE, "Town = Otter Bay Or", "Owed > 0", "All of Otter Bay, and all", "who owe money.")])
    write("skip-record-if", "At the start of each letter Word asks: is the town Westhaven? If true, it skips the person. If false, it makes the letter", [
        head("Skip Record If: true means NO letter"), *codebox(24, 62, 592, 54, '{ SKIPIF { MERGEFIELD Town } = "Westhaven" }', size=20), sheet(40, 150, 170, 60), text(125, 188, "Ben", 23, bold=True), sheet(40, 240, 170, 60), text(125, 278, "Ana", 23, bold=True), arrow(216, 180, 262, 180), arrow(216, 270, 262, 270),
        box(270, 146, 170, 68, RED, rx=9), text(355, 175, "Westhaven?", 19), text(355, 202, "true", 22, bold=True), box(270, 236, 170, 68, GREEN, rx=9), text(355, 265, "Westhaven?", 19), text(355, 292, "false", 22, bold=True), arrow(446, 180, 484, 180), arrow(446, 270, 484, 270), text(556, 187, "skipped", 22, bold=True, fill=RED[1]), text(556, 277, "a letter", 22, bold=True, fill=GREEN[1]),
        *card(24, 326, 592, 132, AMBER, "Put it at the very start of the letter", "The preview still shows everybody.", "Only the finished letters leave people out.", size=21)])
    write("filter-or-rule", "A comparison: a filter names the people you want, is kept with the list and shows in the preview. Skip Record If names the people you do not want, is a field in the letter, and works only in the finished letters", [
        head("Two ways to choose people"), *card(24, 62, 288, 268, BLUE, "Filter", "names who gets a letter", "is in the recipient list", "And, Or: many rules", "the preview shows only", "the chosen people", "", "nothing in the letter"), *card(328, 62, 288, 268, GREEN, "Skip Record If", "names who is left OUT", "is a field in the letter", "one condition each", "the preview shows", "everybody", "", "Alt + F9 shows it"), *card(24, 346, 592, 114, AMBER, "Do not tick by hand in an exam", "A filter or a rule still works when the list gets new people.", "That is an efficient method, and it can earn a mark.", size=20)])


def section_4():
    pic("section-4-text-that-changes", "One question, has Ana paid, leads to two different sentences in two letters", [
        box(20, 26, 210, 62, PURPLE, rx=9), text(125, 65, "Owed > 0 ?", 26, bold=True, mono=True), arrow(80, 96, 80, 144), arrow(172, 96, 296, 144), text(44, 128, "yes", 20, bold=True, fill=RED[1]), text(262, 116, "no", 20, bold=True, fill=GREEN[1]),
        *[q for x, n, a, b, c in ((20, "Ben", "Please pay", "\u00a340.00.", RED), (250, "Ana", "You have paid.", "Thank you!", GREEN)) for q in (sheet(x, 152, 208, 166, True), left(x + 18, 186, f"Dear {n},", 21, bold=True), *rows(x + 18, 206, 172, 1), rect(x + 14, 222, 180, 66, c[0], c[1], 2, 6), left(x + 26, 248, a, 20), left(x + 26, 274, b, 20, bold=True))]])
    write("if-then-else", "The rule If Town is equal to Otter Bay inserts Walk to the harbour, otherwise it inserts Take the free bus", [
        head("If ... Then ... Else"), box(190, 60, 260, 66, AMBER, rx=9), text(320, 88, "If Town is equal to", 20), text(320, 115, "Otter Bay", 22, bold=True), arrow(230, 132, 170, 172), arrow(410, 132, 470, 172), text(172, 148, "true", 20, bold=True, fill=GREEN[1]), text(470, 148, "false", 20, bold=True, fill=RED[1]),
        *card(24, 180, 288, 100, GREEN, "Insert this text", "Walk to the harbour.", tsize=20, size=21), *card(328, 180, 288, 100, RED, "Otherwise insert this text", "Take the free bus.", tsize=20, size=21), text(320, 318, "The code behind the rule", 21, bold=True), *codebox(24, 332, 592, 124, 'IF { MERGEFIELD Town } = "Otter Bay"', '"Walk to the harbour."', '"Take the free bus."', size=20, gap=32)])
    write("text-or-nothing", "If the space is outside the rule, an empty text leaves two spaces. If the space is inside the text, nothing is left over", [
        head("A text, or nothing at all"), text(320, 76, 'The empty text is ""', 21), *card(24, 92, 592, 168, RED, "The space is outside the rule"), left(44, 158, "Hello Ana.", 21), rect(146, 140, 12, 24, "#fee2e2", RED[1], 2, 2), *field(162, 158, "If...", 20, 54), rect(220, 140, 12, 24, "#fee2e2", RED[1], 2, 2), left(238, 158, "See you soon.", 21), left(44, 204, "Hello Ana.  See you soon.", 22, bold=True), text(500, 204, "two spaces", 20, fill=RED[1], bold=True),
        *card(24, 276, 592, 180, GREEN, "The space is inside the text"), left(44, 342, "Hello Ana.", 21), *field(146, 342, "If...", 20, 54), left(206, 342, "See you soon.", 21), text(478, 342, '" Please pay." ""', 20, mono=True), left(44, 388, "Hello Ben. Please pay. See you soon.", 22, bold=True), left(44, 426, "Hello Ana. See you soon.", 22, bold=True), tick(560, 414)])
    p = [head("Test the number on the line")]
    for k, (a, b, c, on) in enumerate((("17", "Age >= 18", "false", 0), ("18", "Age >= 18", "true", 1), ("19", "Age >= 18", "true", 1), ("18", "Age > 18", "false", 0))):
        y = 62 + k * 62
        p += [rect(24, y, 110, 52, "#ffffff"), text(79, y + 35, a, 24, bold=True), arrow(144, y + 26, 186, y + 26), box(196, y, 210, 52, PURPLE, rx=8), text(301, y + 34, b, 22, mono=True), arrow(416, y + 26, 458, y + 26), box(468, y, 148, 52, GREEN if on else RED, rx=8), text(542, y + 35, c, 24, bold=True)]
    write("boundary-value", "Age 17, 18 and 19 tested with greater than or equal to 18, and age 18 tested with greater than 18, which is false", [*p, *card(24, 322, 288, 136, AMBER, "Boundary value", "The number where the text", "changes. Test it, and one", "number on each side."), *card(328, 322, 288, 136, BLUE, "Is blank", 'compares with ""', "Good for a missing title", "or a missing date.")])
    write("field-in-a-text", "The text Please pay followed by the field Owed is inside the If rule, and the letter shows Please pay 40.00 pounds", [
        head("A field inside the text of an If"), *codebox(24, 60, 592, 146, 'IF { MERGEFIELD Owed } > 0', '"Please pay { MERGEFIELD Owed \\# "\u00a30.00" }."', '"You have paid."', size=19, gap=38), rect(170, 110, 352, 32, "none", GREEN[1], 4, 6), arrow(400, 146, 400, 246), text(480, 274, "a nested field", 21, bold=True, fill=GREEN[1]),
        sheet(40, 236, 260, 90, True), left(58, 270, "Dear Ben,", 20, bold=True), left(58, 304, "Please pay \u00a340.00.", 21), *card(24, 346, 592, 112, AMBER, "How to do it in Word", "Make the rule first and leave a space for the field. Press Alt + F9.", "Click between the quotation marks and insert the field there.", size=19)])
    write("nested-if-tree", "A decision tree. Is Age less than 13? Yes: child ticket. No: is Age less than 18? Yes: youth ticket. No: adult ticket", [
        head("Three texts need two questions"), box(24, 62, 176, 62, AMBER, rx=9), text(112, 101, "Age < 13 ?", 22, bold=True, mono=True), arrow(206, 93, 262, 93), text(232, 76, "yes", 18, bold=True, fill=GREEN[1]), box(270, 62, 180, 62, GREEN, rx=9), text(360, 101, "Child ticket", 22, bold=True), arrow(112, 130, 112, 162), text(136, 152, "no", 18, bold=True, fill=RED[1]),
        box(24, 168, 176, 62, AMBER, rx=9), text(112, 207, "Age < 18 ?", 22, bold=True, mono=True), arrow(206, 199, 262, 199), text(232, 182, "yes", 18, bold=True, fill=GREEN[1]), box(270, 168, 180, 62, GREEN, rx=9), text(360, 207, "Youth ticket", 22, bold=True), arrow(112, 236, 112, 268), text(136, 258, "no", 18, bold=True, fill=RED[1]), box(24, 274, 176, 62, GREEN, rx=9), text(112, 313, "Adult ticket", 22, bold=True), left(228, 296, "The second If stands in the", 20), left(228, 324, "\u201cotherwise\u201d part of the first.", 20),
        *codebox(24, 352, 592, 108, 'IF { MERGEFIELD Age } < 13 "Child ticket"', '"{ IF { MERGEFIELD Age } < 18', '"Youth ticket" "Adult ticket" }"', size=19, gap=29)])
    write("fill-in-question", "While Word merges, a box asks: What did Ana do well? The answer goes into the letter for Ana. The box comes again for the next person", [
        head("Fill-in asks for every letter"), *[q for k, (n, t) in enumerate((("Ana", "Ana tied perfect knots."), ("Ben", "Ben was never late."))) for q in (rect(24, 66 + k * 142, 280, 122, "#ffffff", WB, 3, 6), rect(24, 66 + k * 142, 280, 30, WB, WB, 1, 0), left(36, 88 + k * 142, "Microsoft Word", 17, bold=True, fill="#ffffff"), left(38, 122 + k * 142, f"What did {n} do well?", 20), rect(38, 134 + k * 142, 250, 34, "#ffffff"), left(46, 157 + k * 142, t, 18), arrow(314, 126 + k * 142, 368, 126 + k * 142), sheet(378, 66 + k * 142, 238, 122, True), left(394, 98 + k * 142, f"Dear {n},", 20, bold=True), left(394, 132 + k * 142, t, 19), *rows(394, 154 + k * 142, 196, 1))],
        *card(24, 356, 592, 104, AMBER, "Use it for words that are not in the list", "If the answer is the same for everybody, tick Ask once.", "", size=20)])
    write("ask-and-ref", "Ask puts the answer, room 5, in a box with the name Room. Two Ref fields print it in two places", [
        head("Ask keeps the answer. Ref prints it."), *codebox(24, 60, 360, 54, 'ASK Room "Which room?"', size=20), arrow(394, 87, 438, 87), rect(448, 58, 168, 58, "#ffffff", WB, 3, 6), text(532, 94, "room 5", 23, bold=True), arrow(532, 122, 532, 158), box(448, 164, 168, 76, AMBER, rx=9), text(532, 194, "bookmark", 19), text(532, 224, "Room", 23, bold=True), arrow(440, 202, 372, 202),
        sheet(24, 136, 340, 200, True), left(44, 172, "The meeting is in", 20), *field(44, 206, "REF Room", 19, 110), left(164, 206, "room 5.", 20, bold=True), *rows(44, 228, 300, 2), left(44, 280, "Please find", 20), *field(152, 280, "REF Room", 19, 110), left(44, 314, "room 5 before two.", 20, bold=True), *card(24, 354, 288, 104, BLUE, "Fill-in", "one place", "prints your answer"), *card(328, 354, 288, 104, GREEN, "Ask + Ref", "many places", "Ask itself prints nothing")])


def section_5():
    pic("section-5-sums-labels-and-lists", "A sheet of labels, a list of names and a sum: three more things that mail merge can make", [
        sheet(24, 26, 208, 280, True), *[q for r in range(4) for c in range(2) for q in (rect(38 + c * 92, 42 + r * 63, 86, 56, "#ffffff", PURPLE[1], 2, 6), *rows(48 + c * 92, 58 + r * 63, 62, 2))],
        sheet(254, 26, 202, 160, True), *[left(270, 60 + k * 34, n, 20) for k, n in enumerate(("Cole, Ben", "Haddad, Dina", "Silva, Ana", "Vuk, Goran"))], box(254, 206, 202, 100, AMBER, rx=9), text(355, 246, "85 - 40", 26, mono=True), text(355, 286, "= \u00a345.00", 26, bold=True)])
    write("formula-field", "The formula field starts with an equals sign. It takes 40 from 85, and the letter shows 45 pounds", [
        head("Word can calculate"), *codebox(24, 60, 592, 90, "= { MERGEFIELD Fee } - { MERGEFIELD Paid }", '\\# "\u00a30.00"', size=20, gap=34), arrow(320, 158, 320, 190), box(120, 198, 400, 60, AMBER, rx=9), text(320, 238, "85 - 40 = 45", 27, bold=True, mono=True), arrow(320, 264, 320, 296),
        sheet(120, 302, 400, 66, True), left(144, 344, "You still owe \u00a345.00.", 23), *[q for k, (a, b) in enumerate((("+", "add"), ("-", "take away"), ("*", "times"), ("/", "divide"))) for q in (box(24 + k * 150, 388, 142, 70, BLUE, rx=8), text(95 + k * 150, 416, a, 25, bold=True, mono=True), text(95 + k * 150, 446, b, 19))]])
    names = ["Ana", "Ben", "Chloe", "Dina", "Eli", "Fay"]
    p = [head("One sheet, many labels"), arrow(304, 222, 336, 222)]
    for x, title, done in ((24, "Your sheet", 0), (340, "The finished sheet", 1)):
        p += [text(x + 138, 78, title, 21, bold=True), sheet(x, 90, 276, 266, True)]
        for k in range(6):
            lx, ly = x + 12 + k % 2 * 128, 102 + k // 2 * 82
            p += [rect(lx, ly, 122, 74, "#ffffff", PURPLE[1], 2, 6)]
            if done:
                p += [left(lx + 12, ly + 32, names[k], 20, bold=True), *rows(lx + 12, ly + 44, 80, 2)]
            elif k:
                p += [left(lx + 8, ly + 30, "\u00abNext...\u00bb", 18, fill=PURPLE[1], bold=True), left(lx + 8, ly + 58, "\u00abName\u00bb", 18)]
            else:
                p += [left(lx + 8, ly + 44, "\u00abName\u00bb", 18)]
    write("label-sheet", "On the left, the master document: the first label has the fields, the others have Next Record and the same fields. On the right, six labels with six different people", [*p, *card(24, 374, 592, 84, AMBER, "Fill in only the first label", "Then click Update Labels. Word does the others for you.", tsize=22, size=20)])
    write("custom-label", "A label sheet with three labels across and four down. Arrows show the height and the width of one label", [
        head("Measure your own labels"), sheet(150, 66, 300, 290, True), *[rect(166 + c * 91, 82 + r * 66, 84, 58, AMBER[0] if not (r or c) else "#ffffff", PURPLE[1], 2, 5) for r in range(4) for c in range(3)],
        text(80, 104, "height", 20, bold=True), text(80, 128, "4 cm", 20), arrow(116, 111, 160, 111), text(208, 390, "width 6 cm", 20, bold=True), arrow(208, 372, 208, 344), text(540, 104, "3 across", 21, bold=True), arrow(498, 98, 456, 98), text(540, 300, "4 down", 21, bold=True), arrow(502, 294, 456, 294), *card(24, 408, 592, 54, BLUE, "Height x down and width x across must fit on the page.", tsize=20)])
    write("directory", "Letters: one page for each record. Directory: all the records on one page", [
        head("Letters or a directory?"), *card(24, 60, 280, 236, BLUE, "Letters"), *[q for k, n in enumerate(("Ana", "Ben", "Chloe")) for q in (sheet(44 + k * 82, 120, 76, 100), text(82 + k * 82, 160, n, 18, bold=True), *rows(54 + k * 82, 174, 54, 2))], text(164, 262, "one page for each record", 20),
        *card(336, 60, 280, 236, GREEN, "Directory"), sheet(366, 104, 220, 132, True), *[left(382, 136 + k * 30, n, 19) for k, n in enumerate(("Silva, Ana: 15", "Cole, Ben: 34", "Adeyemi, Chloe: 47"))], text(476, 268, "all the records in one list", 20),
        *card(24, 314, 592, 144, AMBER, "Two things to remember", "Press Enter after the last field.", "Type the title only in the finished document.", "In the master document, it would come again for every record.", size=20)])
    write("next-record", "A page with two tickets. Next Record stands between them, so the first ticket is for Ana and the second one for Ben", [
        head("Next Record stays on the same page"), *[q for x, f in ((24, 0), (356, 1)) for q in (sheet(x, 66, 260, 260, True), rect(x + 16, 84, 228, 78, "#ffffff", PURPLE[1], 2, 8), rect(x + 16, 230, 228, 78, "#ffffff", PURPLE[1], 2, 8), text(x + 130, 132, "Ticket for Ana" if f else "Ticket for \u00abName\u00bb", 21, bold=True), text(x + 130, 278, "Ticket for Ben" if f else "Ticket for \u00abName\u00bb", 21, bold=True))],
        *field(60, 204, "\u00abNext Record\u00bb", 21, 176), arrow(292, 196, 348, 196), *card(24, 344, 288, 114, BLUE, "Next Record", "always goes on to the", "next person"), *card(328, 344, 288, 114, AMBER, "Next Record If", "goes on only if a", "condition is true")])
    write("embed-or-link", "Embedded: the table is a copy inside the document. Linked: the table shows what is in the workbook, also after a change", [
        head("Embedded or linked?"), *card(24, 60, 280, 272, BLUE, "Embedded"), *card(336, 60, 280, 272, GREEN, "Linked"), *[q for x, lk in ((24, 0), (336, 1)) for q in (box(x + 24, 106, 100, 88, ("#dcfce7", "#15803d"), rx=7), text(x + 74, 142, "Excel", 21, bold=True), text(x + 74, 174, "9 \u2192 12", 21), sheet(x + 156, 106, 100, 130, True), text(x + 206, 150, "Word", 21, bold=True), text(x + 206, 192, "12" if lk else "9", 28, bold=True))],
        arrow(464, 150, 488, 150), text(164, 270, "a copy inside the letter", 20), text(164, 302, "It does not change.", 20), text(476, 270, "a link to the workbook", 20), text(476, 302, "It can be updated.", 20), *card(24, 350, 592, 108, AMBER, "Which one?", "You send the file to other people: embed it.", "The numbers will change and you have the workbook: link it.", size=20)])
    p = [head("Before you hand in")]
    for k, (a, b) in enumerate((("Who?", "the right people, and nobody else"), ("Fields?", "spaces, commas and no empty lines"), ("Dates and money?", "the format of the task"), ("Text?", "one letter with each conditional text"), ("Files?", "exact names, in the right folder"))):
        y = 58 + k * 80
        p += [box(24, y, 592, 70, GREEN if k % 2 else BLUE, rx=9), tick(52, y + 36), left(84, y + 31, a, 22, bold=True), left(84, y + 58, b, 20)]
    write("merge-checklist", "A checklist: who, fields, dates and money, text, files", p)

TEAL = "#0f4761"


def section_6():
    pic("section-6-long-documents", "A long document with numbered headings 1, 1.1 and 1.2, a small note at the foot of the page and the page number 3", [
        sheet(110, 14, 260, 312, True), left(132, 54, "1  On the land", 23, bold=True, fill=TEAL), *rows(132, 72, 214, 2), left(132, 122, "1.1  What to wear", 19, bold=True, fill=TEAL), *rows(132, 138, 214, 2), left(132, 186, "1.2  The jetty", 19, bold=True, fill=TEAL), *rows(132, 202, 190, 2), left(330, 212, "1", 17, bold=True, fill=RED[1]),
        line(132, 252, 214, 252, INK, 2), left(132, 276, "1 A place for boats.", 17), text(240, 314, "3", 19, bold=True), arrow(30, 48, 100, 48), arrow(450, 206, 380, 206), arrow(450, 270, 380, 270)])
    write("heading-levels", "A plan of a handbook. Level 1 is On the land. Level 2 is What to wear and Moving the boats. Level 3 is With a trolley and By hand", [
        head("Plan first: three levels of headings"), *[q for k, (lv, t, c) in enumerate(((1, "On the land", BLUE), (2, "What to wear", GREEN), (2, "Moving the boats", GREEN), (3, "With a trolley", AMBER), (3, "By hand", AMBER), (1, "On the water", BLUE))) for q in (box(24 + (lv - 1) * 56, 62 + k * 46, 330, 40, c, rx=7), left(40 + (lv - 1) * 56, 89 + k * 46, t, 25 - lv * 2, bold=True))],
        text(550, 90, "Heading 1", 21, bold=True), text(550, 158, "Heading 2", 21, bold=True), text(550, 228, "Heading 3", 21, bold=True),
        *card(24, 350, 592, 108, PURPLE, "Do not miss a level", "Heading 3 always comes under a Heading 2.", "Heading 2 always comes under a Heading 1.", size=21)])
    write("numbered-headings", "Before: typed numbers are wrong when a new chapter is added. After: Word counts the headings again by itself", [
        head("Let Word count the headings"), *card(24, 60, 284, 250, RED, "Typed numbers"), *[left(44, 126 + k * 34, t, 21, fill=TEAL if b else INK, bold=b) for k, (t, b) in enumerate((("1 Welcome", True), ("Parking (new)", True), ("2 On the land", True), ("2.1 What to wear", True), ("2.2 The jetty", True)))], cross(280, 152),
        *card(332, 60, 284, 250, GREEN, "Multilevel List"), *[left(352, 126 + k * 34, t, 21, fill=TEAL, bold=True) for k, t in enumerate(("1 Welcome", "2 Parking (new)", "3 On the land", "3.1 What to wear", "3.2 The jetty"))], tick(584, 154),
        *card(24, 330, 592, 128, BLUE, "The number belongs to the style", "Heading 1 gets 1, 2, 3. Heading 2 gets 1.1, 1.2.", "Add, move or delete a heading: Word counts again.", "", size=21)])
    write("cross-reference", "The words see 3.2 on page 5 are two fields. They look at the heading. After a change, they are old until you press F9", [
        head("A cross-reference looks at its target"), sheet(24, 62, 270, 150, True), *rows(44, 84, 220, 2), left(44, 146, "See", 21), *field(82, 146, "3.2", 21, 44), left(132, 146, "on page", 21), *field(214, 146, "5", 21, 26), *rows(44, 168, 220, 2),
        arrow(304, 138, 352, 138), sheet(362, 62, 254, 150, True), left(380, 100, "3.2 Signals", 24, bold=True, fill=TEAL), *rows(380, 118, 214, 4), text(489, 202, "page 5", 18),
        *[q for k, (a, b, c) in enumerate((("1  The heading moves", "It is 4.2 on page 6 now.", BLUE), ("2  The field is old", "It still says 3.2 on page 5.", RED), ("3  Ctrl + A, then F9", "Now it says 4.2 on page 6.", GREEN))) for q in (box(24, 234 + k * 76, 592, 66, c, rx=9), left(44, 275 + k * 76, a, 22, bold=True), left(316, 275 + k * 76, b, 21))]])
    write("footnotes-endnotes", "On the left, a footnote: the text is at the foot of the same page. On the right, an endnote: the text is at the end of the document", [
        head("Footnote or endnote?"), *card(24, 60, 284, 300, BLUE, "Footnote"), sheet(80, 106, 170, 214), *rows(96, 126, 138, 4), left(186, 180, "1", 17, bold=True, fill=RED[1]), line(96, 270, 150, 270, INK, 2), left(96, 292, "1 The text", 17), text(166, 346, "same page", 20, bold=True),
        *card(332, 60, 284, 300, GREEN, "Endnote"), sheet(352, 106, 110, 150), *rows(364, 124, 84, 3), left(432, 160, "i", 17, bold=True, fill=RED[1]), arrow(468, 190, 494, 190), sheet(500, 106, 104, 150), *rows(512, 124, 78, 3), line(512, 206, 550, 206, INK, 2), left(512, 228, "i The text", 17), text(474, 316, "end of the", 20, bold=True), text(474, 342, "document", 20, bold=True),
        *card(24, 376, 592, 84, AMBER, "Word counts the notes", "Footnotes: 1, 2, 3. Endnotes: i, ii, iii.", size=21)])
    write("contents-list-settings", "The same contents list with two levels and dots, and with one level and no dots", [
        head("Choose levels and dots"), *[q for x, name, L, dots in ((24, "2 levels, dots", (("1 Welcome", "2", 0), ("2 On the land", "3", 0), ("2.1 What to wear", "3", 1), ("2.2 The jetty", "4", 1), ("3 On the water", "5", 0)), True), (332, "1 level, no dots", (("1 Welcome", "2", 0), ("2 On the land", "3", 0), ("3 On the water", "5", 0)), False)) for q in (sheet(x, 62, 284, 244, True), left(x + 18, 96, "Contents", 22, bold=True, fill=TEAL), *[z for k, (t, n, d) in enumerate(L) for z in (left(x + 18 + d * 22, 132 + k * 34, t, 19), right(x + 266, 132 + k * 34, n, 19), *([line(x + 30 + d * 22 + len(t) * 10, 130 + k * 34, x + 246, 130 + k * 34, INK, 2.5, "2 6")] if dots else []))], text(x + 142, 334, name, 21, bold=True))],
        *card(24, 352, 592, 106, AMBER, "Update Table", "Page numbers only: the words in the list stay.", "Entire table: new headings and new words too.", size=21)])
    write("first-odd-even", "Four pages: the first has no header, page 2 has its number on the left, page 3 on the right, page 4 on the left", [
        head("Not every page needs the same header"), *[q for k, (a, b, c) in enumerate((("first page", "", ""), ("even page", "2", ""), ("odd page", "", "3"), ("even page", "4", ""))) for q in (sheet(24 + k * 151, 66, 138, 190, True), *([line(36 + k * 151, 104, 150 + k * 151, 104, LINE, 2)] if k else [text(93, 150, "Safety", 21, bold=True), text(93, 176, "Handbook", 21, bold=True)]), left(38 + k * 151, 96, b, 21, bold=True, fill=RED[1]), right(148 + k * 151, 96, c, 21, bold=True, fill=RED[1]), *(rows(38 + k * 151, 128, 110, 6) if k else []), text(93 + k * 151, 284, a, 19, bold=True))],
        *card(24, 310, 288, 148, BLUE, "Different First Page", "The title page has its", "own header and footer.", "Often it is empty."), *card(328, 310, 288, 148, GREEN, "Odd & Even Pages", "For paper printed on both", "sides: the numbers are on", "the outside edge.")])
    write("page-numbers-in-parts", "Section 1 with the contents list has the pages i and ii. After a next page section break, section 2 starts again at 1", [
        head("Two sections, two kinds of numbers"), *[q for k, n in enumerate(("i", "ii", "1", "2", "3")) for q in (sheet(24 + k * 104 + (72 if k > 1 else 0), 90, 94, 134, True), *rows(36 + k * 104 + (72 if k > 1 else 0), 112, 70, 4), text(71 + k * 104 + (72 if k > 1 else 0), 212, n, 21, bold=True, fill=RED[1]))], line(268, 76, 268, 240, AMBER[1], 5, "10 7"), text(122, 262, "section 1: contents", 20, bold=True), text(268, 290, "section break (next page)", 20, bold=True, fill=AMBER[1]), text(456, 262, "section 2: the report", 20, bold=True),
        *card(24, 312, 288, 146, BLUE, "Section 1", "Number format: i, ii, iii"), *card(328, 312, 288, 146, GREEN, "Section 2", "Number format: 1, 2, 3", "Start at: 1", "Not: Continue from ...")])

def person(x, y, name, col):
    return [f'<circle cx="{x}" cy="{y}" r="24" fill="{col[0]}" stroke="{col[1]}" stroke-width="4"/>', text(x, y + 8, name[0], 23, bold=True), text(x, y + 48, name, 19, bold=True)]


def ins(x, y, s, size=20, col="#7e22ce"):
    return [left(x, y, s, size, fill=col, bold=True), line(x, y + 5, x + len(s) * size * 0.56, y + 5, col, 2.5)]


def dele(x, y, s, size=20, col="#166534"):
    return [left(x, y, s, size, fill=col), line(x, y - size * 0.3, x + len(s) * size * 0.53, y - size * 0.3, col, 2.5)]


def section_7():
    pic("section-7-work-together", "A page with one word deleted, one word added and a comment beside it with a reply", [
        sheet(20, 20, 262, 300, True), left(40, 62, "Hall Rules", 24, bold=True), *rows(40, 82, 220, 2), left(40, 142, "Close at", 20), *dele(124, 142, "11 pm", 20), *ins(186, 142, "10 pm", 20), *rows(40, 164, 220, 3), rect(36, 222, 90, 30, "#fdecc8", AMBER[1], 2, 3), left(44, 244, "\u00a320 a day", 18), *rows(40, 270, 220, 2),
        box(314, 60, 150, 96, AMBER, rx=9), left(328, 90, "Ana", 20, bold=True), left(328, 118, "Is this still", 19), left(328, 142, "enough?", 19), box(334, 170, 130, 74, BLUE, rx=9), left(348, 200, "You", 20, bold=True), left(348, 228, "Yes, it is.", 19)])
    write("comment-parts", "A comment belongs to the words 10 pm. The box shows who wrote it, the question, the reply and the button Reply", [
        head("A comment talks about the text"), sheet(24, 64, 280, 240, True), left(44, 108, "Hall Rules", 25, bold=True), *rows(44, 130, 236, 2), left(44, 194, "The hall closes at", 20), rect(212, 173, 62, 30, "#fdecc8", AMBER[1], 2, 3), left(218, 194, "10 pm", 20), *rows(44, 220, 236, 3),
        box(356, 64, 260, 240, AMBER, rx=10), left(376, 98, "Ana", 22, bold=True), left(376, 128, "Why not 11 pm?", 21), line(376, 146, 596, 146, "#cbd5e1", 2), left(394, 180, "You", 22, bold=True), left(394, 210, "The neighbours", 21), left(394, 236, "asked for this.", 21), box(376, 254, 104, 38, BLUE, rx=6), text(428, 280, "Reply", 20, bold=True), arrow(286, 186, 348, 160),
        *card(24, 324, 288, 134, BLUE, "The text stays", "A comment changes no word", "of the document."), *card(328, 324, 288, 134, GREEN, "Ask and answer", "The reply is under the", "question, so everybody", "can read both.")])
    write("resolve-or-delete", "Resolve: the comment turns grey and stays in the document. Delete: the comment is gone", [
        head("Resolve or delete?"), *card(24, 62, 284, 250, GREEN, "Resolve thread"), box(50, 114, 232, 88, ("#f1f5f9", "#94a3b8"), rx=8), left(66, 146, "Ana: Why not 11 pm?", 20, fill="#64748b"), left(66, 178, "Resolved", 20, bold=True, fill="#64748b"), left(44, 240, "The question is answered.", 20), left(44, 268, "The comment turns grey.", 20), left(44, 296, "You can open it again.", 20),
        *card(332, 62, 284, 250, RED, "Delete thread"), rect(358, 114, 232, 88, "#ffffff", "#cbd5e1", 3, 8, "9 7"), cross(474, 158, 1.4), left(352, 240, "The comment is gone,", 20), left(352, 268, "with all its replies.", 20), left(352, 296, "Nobody can read it.", 20),
        *card(24, 330, 592, 128, AMBER, "While you work: resolve. For the final copy: delete.", "A resolved comment is still in the file.", "A person who gets the file can read it.", "", size=21)])
    write("track-changes-idea", "Without tracking you see only the new text. With tracking the old word is crossed out and the new word is underlined", [
        head("Track Changes keeps the old words"), *card(24, 62, 592, 112, RED, "Tracking is off"), left(44, 140, "The hall closes at 10 pm.", 24), text(486, 126, "Who changed it?", 20), text(486, 154, "What was it before?", 20),
        *card(24, 190, 592, 112, GREEN, "Tracking is on"), left(44, 268, "The hall closes at", 24), *dele(250, 268, "11 pm", 24), *ins(326, 268, "10 pm", 24), text(500, 254, "Theo deleted 11 pm.", 19), text(500, 282, "Mina added 10 pm.", 19),
        *card(24, 318, 288, 140, BLUE, "Added", "underlined, in the colour", "of the person"), *card(328, 318, 288, 140, BLUE, "Deleted", "crossed out. The word is", "still there until somebody", "accepts the change.")])
    p = [head("Four ways to look at the same changes")]
    for k, (a, b) in enumerate((("All Markup", "everything"), ("Simple Markup", "new text, red line"), ("No Markup", "if you accept all"), ("Original", "before the changes"))):
        y = 60 + k * 74
        p += [box(24, y, 592, 64, (BLUE, GREEN)[k % 2], rx=9), left(42, y + 28, a, 21, bold=True), left(42, y + 53, b, 19), left(270, y + 41, "Close at", 22)]
        p += [*dele(360, y + 41, "11 pm", 22), *ins(430, y + 41, "10 pm", 22)] if k == 0 else [left(360, y + 41, "11 pm" if k == 3 else "10 pm", 22, bold=True), *([line(258, y + 14, 258, y + 52, "#dc2626", 5)] if k == 1 else [])]
    write("four-views", "All Markup shows 11 pm crossed out and 10 pm underlined. Simple Markup shows 10 pm and a red line. No Markup shows 10 pm. Original shows 11 pm", [*p, *card(24, 362, 592, 98, AMBER, "No Markup does not remove anything", "The changes are only hidden. Accept or reject them.", size=21)])
    write("accept-or-reject", "The change from 11 pm to 10 pm: accept gives 10 pm, reject gives 11 pm. Both take the marks away", [
        head("Accept or reject each change"), sheet(170, 62, 300, 66, True), left(190, 104, "Close at", 23), *dele(284, 104, "11 pm", 23), *ins(362, 104, "10 pm", 23), arrow(230, 136, 170, 186), arrow(410, 136, 470, 186), text(110, 160, "Accept both", 21, bold=True, fill=GREEN[1]), text(540, 160, "Reject both", 21, bold=True, fill=RED[1]),
        box(24, 194, 288, 70, GREEN, rx=9), text(168, 238, "Close at 10 pm", 25, bold=True), box(328, 194, 288, 70, RED, rx=9), text(472, 238, "Close at 11 pm", 25, bold=True), *card(24, 286, 288, 172, BLUE, "Accept", "The added word stays.", "The deleted word goes.", "The marks are gone."), *card(328, 286, 288, 172, BLUE, "Reject", "The added word goes.", "The deleted word is back.", "The marks are gone.")])
    write("lock-and-clean", "Before: lock tracking so that nobody can turn it off. At the end: unlock, accept or reject everything, delete the comments and save under a new name", [
        head("From the first draft to a clean copy"), *[q for k, (a, b, c) in enumerate((("Lock Tracking", "only with a password", AMBER), ("Everybody works", "each change has a name", BLUE), ("Unlock", "type the password", AMBER), ("Accept or reject", "every change", GREEN), ("Delete the comments", "also the resolved ones", GREEN), ("Save a new file", "keep the draft too", BLUE))) for q in (box(24, 60 + k * 67, 592, 58, c, rx=9), *num(56, 89 + k * 67, k + 1), left(88, 96 + k * 67, a, 21, bold=True), left(330, 96 + k * 67, b, 21))]])

def cc(x, y, s, w, size=18, full=False):
    """A form control: a box with a grey hint, or with an answer."""
    return [rect(x, y - size - 4, w, size + 14, "#dbeafe" if full else "#f1f5f9", "#64748b", 2, 4), left(x + 8, y, s, size, fill=INK if full else "#5a6470", bold=full)]


def section_8():
    pic("section-8-templates-and-forms", "A form with a name, a date, a list and a tick box, and a padlock that protects it", [
        sheet(24, 18, 330, 304, True), left(46, 60, "Boat Hire", 25, bold=True), left(46, 106, "Name", 19, bold=True), *cc(120, 106, "Ana Silva", 206, 18, True), left(46, 154, "Day", 19, bold=True), *cc(120, 154, "05/06/2027", 206, 18, True), left(46, 202, "Boat", 19, bold=True), *cc(120, 202, "Choose an item.", 206), rect(46, 232, 26, 26, "#ffffff", INK, 3), tick(48, 245, 0.8), left(84, 252, "I can swim.", 19), *rows(46, 284, 280, 2),
        f'<path d="M392 176v-26a26 26 0 0 1 52 0v26" fill="none" stroke="{AMBER[1]}" stroke-width="9"/>', box(376, 174, 84, 70, AMBER, rx=9), f'<circle cx="418" cy="202" r="8" fill="{INK}"/>', line(418, 206, 418, 224, INK, 6)])
    write("template-idea", "One template gives three new documents. The template itself does not change", [
        head("One template, many documents"), box(24, 66, 210, 240, PURPLE, rx=10), text(129, 98, "NOTICE.dotx", 22, bold=True), sheet(44, 114, 170, 176), left(58, 146, "Otter Bay", 19, bold=True, fill=WB), left(58, 180, "Dear [NAME],", 19), *rows(58, 200, 140, 3), left(58, 272, "Mina Okoro", 18), arrow(244, 186, 304, 186),
        *[q for k, n in enumerate(("Ana", "Ben", "Eli")) for q in (sheet(318 + k * 101, 96, 92, 170), left(328 + k * 101, 128, "Otter B.", 17, bold=True, fill=WB), left(328 + k * 101, 160, f"Dear {n}", 17, bold=True), *rows(328 + k * 101, 180, 72, 3), text(364 + k * 101, 292, ".docx", 18))],
        *card(24, 326, 288, 132, GREEN, "Why use a template?", "Every letter looks the same.", "Nobody forgets a line.", "It saves time."), *card(328, 326, 288, 132, RED, "Not like this", "Open an old letter and type", "over it. Old names stay in", "it, and the old letter is lost.")])
    write("save-a-template", "Save As with the type Word Template dotx. Word goes to the folder Custom Office Templates by itself", [
        head("Save the document as a template"), box(24, 64, 592, 216, BLUE, rx=10), *[q for k, (a, b) in enumerate((("File name", "NOTICE"), ("Save as type", "Word Template (*.dotx)"), ("Folder", "Custom Office Templates"))) for q in (left(48, 112 + k * 58, a, 21, bold=True), rect(220, 84 + k * 58, 370, 42, "#ffffff", "#64748b", 2, 5), left(236, 112 + k * 58, b, 21))],
        *card(24, 300, 288, 158, AMBER, "First the type", "Then the folder changes", "by itself. In this folder,", "Word finds your templates", "under New > Personal."), *card(328, 300, 288, 158, GREEN, "Before you save", "Replace names and dates", "with [NAME] and [DATE].", "They are easy to find", "later.")])
    write("new-from-template", "File, New, Personal makes a new document without a name. File, Open opens the template itself", [
        head("New or Open?"), *card(24, 62, 284, 250, GREEN, "New > Personal"), box(48, 112, 96, 74, PURPLE, rx=7), text(96, 156, ".dotx", 20, bold=True), arrow(152, 149, 184, 149), sheet(194, 112, 96, 74, True), text(242, 156, ".docx", 20, bold=True), left(44, 226, "A new document.", 20), left(44, 254, "It has no name yet.", 20), left(44, 282, "The template stays.", 20),
        *card(332, 62, 284, 250, AMBER, "Open"), box(426, 112, 96, 74, PURPLE, rx=7), text(474, 156, ".dotx", 20, bold=True), left(352, 226, "The template itself.", 20), left(352, 254, "A change is in every", 20), left(352, 282, "NEW document.", 20), *card(24, 330, 592, 128, BLUE, "Old documents do not change", "A document that you made last week stays as it is,", "also when you change the template today.", size=21)])
    write("text-and-date-controls", "A line of underscores moves when you type. A text control keeps its place, and a date picker gives every date the same format", [
        head("A place for each answer"), *card(24, 60, 592, 100, RED, "A line of _ _ _"), left(44, 136, "Name: Ana Silva_________________", 22), text(500, 136, "The line moves.", 20, bold=True), *card(24, 176, 592, 100, GREEN, "Plain text control"), left(44, 252, "Name:", 22), *cc(116, 252, "Click or tap here to enter text.", 300, 20), text(520, 252, "It stays neat.", 20, bold=True),
        *card(24, 292, 592, 166, BLUE, "Date picker"), left(44, 368, "Day:", 22), *cc(100, 368, "05/06/2027", 130, 20, True), rect(262, 306, 200, 140, "#ffffff", "#64748b", 2, 6), text(362, 330, "June 2027", 18, bold=True), *[text(284 + (k % 7) * 26, 356 + (k // 7) * 26, str(k + 1), 17, bold=k == 4, fill=WB if k == 4 else INK) for k in range(28)], text(544, 356, "always the", 20, bold=True), text(544, 382, "same format", 20, bold=True)])
    write("list-and-tick-controls", "A drop-down list for one of several answers, and a tick box for yes or no", [
        head("Let people choose"), *card(24, 60, 284, 278, BLUE, "Drop-Down List"), *cc(48, 134, "Choose an item.", 230, 20), rect(48, 144, 230, 114, "#ffffff", "#64748b", 2, 4), *[left(60, 174 + k * 34, t, 20) for k, t in enumerate(("Dinghy", "Kayak", "Windsurfer"))], left(44, 292, "One answer from a list.", 20), left(44, 320, "No spelling mistakes.", 20),
        *card(332, 60, 284, 278, GREEN, "Check Box"), rect(356, 112, 30, 30, "#ffffff", INK, 3), tick(359, 127, 0.9), left(400, 135, "I can swim.", 21), rect(356, 164, 30, 30, "#ffffff", INK, 3), left(400, 187, "I have a life jacket.", 21), left(352, 240, "Yes or no.", 20), left(352, 268, "People can tick more", 20), left(352, 296, "than one box.", 20),
        *card(24, 356, 592, 102, AMBER, "Properties", "Give each control a title. In a list, type the items.", size=21)])
    write("protect-a-form", "In a protected form only the answers can change. The questions are locked", [
        head("Only the answers can change"), sheet(24, 62, 330, 220, True), left(44, 104, "Boat Hire", 24, bold=True), left(44, 152, "Name:", 21), *cc(116, 152, "Ana Silva", 210, 19, True), left(44, 202, "Boat:", 21), *cc(116, 202, "Kayak", 210, 19, True), *rows(44, 230, 280, 2),
        *card(378, 62, 238, 100, GREEN, "Answers", "open for everybody"), *card(378, 182, 238, 100, RED, "All other words", "locked"), *[q for k, (a, b) in enumerate((("Restrict Editing", "choose Filling in forms"), ("Yes, Start Enforcing Protection", "a password is optional"), ("Test it", "try to delete a question"))) for q in (box(24, 300 + k * 56, 592, 48, (BLUE, AMBER, GREEN)[k], rx=8), *num(54, 324 + k * 56, k + 1), left(84, 331 + k * 56, a, 20, bold=True), left(410, 331 + k * 56, b, 19))]])

def clock(x, y, r):
    return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{WB}" stroke-width="6"/>', line(x, y, x, y - r * 0.62, INK, 5), line(x, y, x + r * 0.45, y + r * 0.2, INK, 5)]


def section_9():
    pic("section-9-practice-papers", "Two practice papers with a clock, and a certificate with a star", [
        sheet(24, 60, 150, 220, True), left(36, 98, "Paper 1", 19, bold=True), *rows(42, 122, 114, 7, 20), sheet(116, 84, 150, 220, True), text(191, 124, "Paper 2", 23, bold=True), *rows(134, 146, 114, 7, 20), *clock(330, 92, 54),
        box(288, 184, 172, 118, AMBER, rx=8), text(374, 222, "Certificate", 23, bold=True), text(374, 272, "\u2605", 44, fill=AMBER[1])])
    write("exam-time-plan", "Paper 4 has 150 minutes for 90 marks. That is 1 minute 40 seconds a mark: 15 marks take 25 minutes, 30 marks take 50 minutes and 45 marks take 75 minutes", [
        head("One mark = 1 minute 40 seconds"), *clock(116, 144, 62), text(400, 110, "Paper 4: 2 h 30 min = 150 minutes", 22, bold=True), text(400, 146, "90 marks", 22, bold=True), text(400, 182, "150 \u00f7 90 = 1.67 minutes", 22),
        *[q for k, (m, t, w) in enumerate(((15, 25, 110), (30, 50, 220), (45, 75, 330))) for q in (left(24, 254 + k * 50, f"{m} marks", 21, bold=True), rect(134, 230 + k * 50, w, 36, GREEN[0], GREEN[1], 3, 6), text(134 + w / 2, 255 + k * 50, f"{t} min", 21, bold=True))],
        *card(24, 384, 592, 78, AMBER, "Try to be a little faster", "Then you have time to look at every finished letter.", size=20)])
    write("files-and-evidence", "Four things to hand in: the master document with its fields, the field codes, the finished letters, and the exact file names", [
        head("What proves your work?"), *[q for k, (a, b, c) in enumerate((("Master document", "It shows which fields you used.", BLUE), ("Field codes: Alt + F9", "They show formats, If and formulas.", PURPLE), ("Finished letters", "They show that the merge works.", GREEN), ("Exact names and folders", "SHIP MASTER is not Ship master.", AMBER))) for q in (box(24, 62 + k * 82, 592, 72, c, rx=9), *num(58, 98 + k * 82, k + 1), left(92, 92 + k * 82, a, 22, bold=True), left(92, 120 + k * 82, b, 20))], text(320, 424, "Read in the task what it wants to see:", 21, bold=True), text(320, 454, "a file, a printout or a screenshot.", 21)])
    write("read-the-task", "Words in a task and what to do: only means filter, in the format means a date or number switch, if and otherwise mean If Then Else, calculate means a formula field", [
        head("Words in the task, tools in Word"), *[q for k, (a, b) in enumerate((("only, all who ...", "Filter or Skip Record If"), ("in the order of", "Sort"), ("in the format", "\\@ or \\#"), ("if ... otherwise", "If...Then...Else"), ("calculate", "{ = ... }"), ("Word asks for", "Fill-in or Ask"))) for q in (box(24, 60 + k * 66, 280, 56, AMBER, rx=8), left(42, 96 + k * 66, a, 22, bold=True), arrow(312, 88 + k * 66, 352, 88 + k * 66), box(362, 60 + k * 66, 254, 56, BLUE, rx=8), left(378, 96 + k * 66, b, 20, bold=True))]])
    write("two-sets-from-one-master", "One master document. With the filter Member equal to Yes it makes one set of letters, with No it makes the other set", [
        head("One master, two sets of letters"), sheet(232, 62, 176, 120, True), text(320, 98, "SEWING MASTER", 18, bold=True), *rows(250, 116, 140, 3), arrow(250, 192, 170, 240), arrow(390, 192, 470, 240), box(24, 248, 280, 58, AMBER, rx=8), text(164, 285, "filter: Member = Yes", 21, bold=True), box(336, 248, 280, 58, AMBER, rx=8), text(476, 285, "filter: Member = No", 21, bold=True), arrow(164, 312, 164, 344), arrow(476, 312, 476, 344),
        *card(24, 350, 280, 108, GREEN, "MEMBER LETTERS", "merge, then save", "this set first", tsize=21), *card(336, 350, 280, 108, GREEN, "GUEST LETTERS", "change the filter,", "merge and save again", tsize=21)])
    write("long-document-checklist", "The order for a long document: styles, numbers, notes and references, sections and page numbers, contents list, update all, save", [
        head("A good order for a long document"), *[q for k, (a, b) in enumerate((("Styles", "Heading 1, 2 and 3"), ("Numbers", "Multilevel List"), ("Notes and references", "footnotes, \u201csee 2.1\u201d"), ("Sections", "breaks and page numbers"), ("Contents list", "levels and dots"), ("Update all", "Ctrl + A, then F9"))) for q in (box(24, 60 + k * 66, 592, 56, (BLUE, GREEN)[k % 2], rx=8), *num(56, 88 + k * 66, k + 1), left(90, 95 + k * 66, a, 22, bold=True), left(350, 95 + k * 66, b, 20))]])


if __name__ != "__never__":
    for f in [v for k, v in sorted(globals().items(), key=lambda x: int(x[0].split("_")[1]) if x[0].startswith("section_") else 0) if k.startswith("section_") and v.__module__ == __name__]:
        f()
