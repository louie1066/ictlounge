"""Draws the SVG diagrams for Access Basic into images/access-course/.

Run:  python3 scripts/make_access_diagrams.py
Same look as the other course diagrams (scripts/make_html_diagrams.py): white background, Arial text, thick lines, 640 x 480,
text 17px or larger. Pictures of Access are drawn, not screenshots. Add each new section as a new function. New file names only.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, GREY, BLUE, GREEN, AMBER, RED, svg, text, box, arrow  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "access-course"
OUT.mkdir(parents=True, exist_ok=True)
AC = "#a4373a"          # the red of Access
PALE = "#f6dfe0"
ALT = {}                # file name without .svg -> alt text (also the <title>), used by the section and notes scripts


def write(name, alt, parts, h=480, w=640):
    ALT[name] = alt
    (OUT / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")


def rect(x, y, w, h, fill="#ffffff", col=LINE, sw=2, rx=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def grid(x, y, widths, rows, rh=34, size=18, head=True, fills=None, right=(), sw=2):
    """A table. rows: lists of words, the first one is the heading row. fills: {(row, column) or row: colour}. right: columns that line up on the right."""
    fills = fills or {}
    out = []
    for r, row in enumerate(rows):
        cx = x
        for c, w in enumerate(widths):
            fill = fills.get((r, c), fills.get(r, "#e2e8f0" if head and r == 0 else "#ffffff"))
            out.append(rect(cx, y + r * rh, w, rh, fill, "#64748b", sw))
            s = row[c] if c < len(row) else ""
            if s:
                side = c in right and (r > 0 or not head)
                out.append(text(cx + w - 9 if side else cx + 9, y + r * rh + rh / 2 + size * 0.36, s, size=size, anchor="end" if side else "start", bold=head and r == 0))
            cx += w
    return out


def tick(x, y, on):   # a tick box, (x, y) is its middle
    return [rect(x - 9, y - 9, 18, 18, AC if on else "#ffffff", AC if on else "#64748b", 2, 3)] + ([f'<path d="M{x - 5} {y}l4 4l7 -8" fill="none" stroke="#ffffff" stroke-width="3"/>'] if on else [])


def key(x, y, s, w=60, h=46, size=20, col=("#f1f5f9", "#475569")):
    return [rect(x, y + 4, w, h, col[1], col[1], 2, 8), box(x, y, w, h, col, rx=8, sw=2), text(x + w / 2, y + h / 2 + 7, s, size=size, bold=True)]


def pencil(x, y, s=1.0, col="#ffffff"):   # (x, y) is its top left corner, 20 x 20
    return f'<path transform="translate({x} {y}) scale({s})" d="M2 18l1.5 -5L14 2.5l3.5 3.5L7 16.5z" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>'


def section_1():
    # Course page picture
    write("section-1-meet-access", "An Access window with a list of objects on the left and a table of rescued animals: Biscuit, Misty and Pepper", [
        rect(20, 24, 440, 292, "#e2e8f0", LINE, 3, 10), f'<path d="M20 60V34a10 10 0 0 1 10-10h420a10 10 0 0 1 10 10v26z" fill="{AC}"/>', text(38, 49, "willow-lane.accdb", size=20, anchor="start", fill="#ffffff", bold=True),
        rect(21, 60, 118, 254, "#ffffff", "#94a3b8", 2), text(34, 88, "Tables", size=18, anchor="start", bold=True), rect(26, 100, 108, 32, PALE, AC, 2, 4), text(36, 122, "Animals", size=18, anchor="start"),
        text(34, 164, "Forms", size=18, anchor="start", bold=True), text(36, 194, "Add animal", size=18, anchor="start"),
        *grid(152, 74, [106, 100, 86], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Pepper", "Rabbit", "1"], ["", "", ""]], 40, 19, fills={2: PALE}, right=(2,)),
        text(152, 302, "Record 2 of 3", size=18, anchor="start")], h=340, w=480)

    # 1. Cards in a box, or a table
    card = lambda x, y, a, b, c: [rect(x, y, 196, 118, "#fffdf5", AMBER[1], 3, 6), text(x + 14, y + 32, a, size=22, anchor="start", bold=True), text(x + 14, y + 64, b, size=19, anchor="start"), text(x + 14, y + 94, c, size=19, anchor="start")]
    write("what-a-database-is", "On the left, three paper cards for the animals Rolo, Misty and Biscuit lie on top of each other in a box. On the right, the same facts are in a table with the headings Name, Species and Age", [
        text(320, 38, "The same facts, two ways", size=26, bold=True), text(136, 82, "Paper cards", size=21, bold=True), text(476, 82, "A database table", size=21, bold=True),
        *card(58, 100, "Biscuit", "Dog", "4 years old"), *card(38, 176, "Misty", "Cat", "2 years old"), *card(18, 252, "Rolo", "Dog", "7 years old"),
        arrow("M262 238H312", color=AC), *grid(330, 124, [110, 100, 80], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Rolo", "Dog", "7"], ["Pepper", "Rabbit", "1"], ["Clover", "Rabbit", "3"]], 40, 20, right=(2,)),
        box(18, 398, 284, 66, AMBER, rx=10), text(160, 427, "To find all the dogs,", size=19), text(160, 451, "you read every card.", size=19),
        box(330, 398, 292, 66, GREEN, rx=10), text(476, 427, "To find all the dogs,", size=19), text(476, 451, "you ask the database.", size=19)])

    # 2. Spreadsheet or database
    write("spreadsheet-or-database", "Two boxes side by side. A spreadsheet is good for sums, charts and trying out numbers. A database is good for long lists, checking what people type, and tables that work together", [
        text(320, 38, "Spreadsheet or database?", size=26, bold=True),
        box(16, 60, 296, 394, ("#ffffff", "#107c41"), rx=10), rect(16, 60, 296, 48, "#107c41", "#107c41", 2, 10), text(164, 92, "Spreadsheet (Excel)", size=21, fill="#ffffff", bold=True),
        *grid(44, 126, [120, 120], [["Dog food", "$40"], ["Hay", "$25"], ["Total", "$65"]], 34, 19, head=False, fills={2: "#dcfce7"}, right=()),
        text(36, 268, "Good for:", size=20, anchor="start", bold=True), text(36, 304, "\u2022 sums and totals", size=20, anchor="start"), text(36, 340, "\u2022 charts", size=20, anchor="start"), text(36, 376, "\u2022 trying out numbers", size=20, anchor="start"),
        box(328, 60, 296, 394, ("#ffffff", AC), rx=10), rect(328, 60, 296, 48, AC, AC, 2, 10), text(476, 92, "Database (Access)", size=21, fill="#ffffff", bold=True),
        *grid(344, 126, [112], [["Animals"], ["Biscuit"], ["Misty"]], 34, 19), *grid(496, 126, [112], [["Vet visits"], ["Misty"], ["Misty"]], 34, 19), f'<path d="M456 211H496" stroke="{AC}" stroke-width="4"/>',
        text(348, 268, "Good for:", size=20, anchor="start", bold=True), text(348, 304, "\u2022 long lists of records", size=20, anchor="start"), text(348, 340, "\u2022 checking what is typed", size=20, anchor="start"), text(348, 376, "\u2022 tables that work", size=20, anchor="start"), text(364, 402, "together", size=20, anchor="start")])

    # 3. The Access window
    W = 452
    p = [text(320, 32, "The Access window", size=26, bold=True), rect(12, 48, W, 420, "#e2e8f0", LINE, 2, 8), f'<path d="M12 80V56a8 8 0 0 1 8-8h{W - 16}a8 8 0 0 1 8 8v24z" fill="{AC}"/>', text(12 + W / 2, 70, "willow-lane : Database - Access", size=17, fill="#ffffff", bold=True),
         f'<rect x="13" y="80" width="{W - 2}" height="78" fill="#f8fafc"/>']
    tx = 18
    for name in ("File", "Home", "Create", "External Data"):
        w = len(name) * 9 + 20
        p.append(text(tx + w / 2, 102, name, size=17, bold=name == "Home"))
        if name == "Home":
            p.append(f'<path d="M{tx + 6} 108H{tx + w - 6}" stroke="{AC}" stroke-width="3"/>')
        tx += w + 6
    p += [f'<rect x="{26 + k * 53}" y="116" width="40" height="34" rx="4" fill="#cbd5e1"/>' for k in range(8)]
    p += [rect(13, 158, 130, 309, "#ffffff", "#94a3b8", 2)]
    for y, s, b in ((184, "Tables", 1), (212, "Animals", 0), (248, "Queries", 1), (276, "Dogs", 0), (312, "Forms", 1), (340, "Animal form", 0), (376, "Reports", 1), (404, "Animal list", 0)):
        p += ([rect(16, y - 20, 124, 28, PALE, AC, 2, 4)] if s == "Animals" else []) + [text(22 if b else 30, y, s, size=17, anchor="start", bold=bool(b))]
    p += [rect(152, 168, 96, 30, "#ffffff", "#94a3b8", 2, 4), text(200, 189, "Animals", size=17, bold=True), *grid(152, 198, [104, 90, 54], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Pepper", "Rabbit", "1"], ["Rolo", "Dog", "7"]], 32, 17, right=(2,)), text(154, 450, "Record 1 of 4", size=17, anchor="start")]
    for y, y2, s, col, d in [(112, 112, "Ribbon", AMBER, "M482 112H466"), (270, 270, "An open table", BLUE, "M482 270H404"), (412, 412, "Navigation", GREEN, "M482 424H146")]:
        p += [arrow(d, width=3), box(484, y - 20, 148, 40 if s != "Navigation" else 62, col, rx=8, sw=2), text(558, y + 7 if s != "Navigation" else y + 6, s, size=19, bold=True)]
    p += [text(558, 442, "Pane", size=19, bold=True)]
    write("access-window", "A drawing of the Access window with labels: the ribbon across the top, the Navigation Pane on the left with the headings Tables, Queries, Forms and Reports, and the open table Animals in the middle", p)

    # 4. The four main objects
    p = [text(320, 38, "Four kinds of object", size=26, bold=True)]
    for x, y, name, says, col in ((16, 60, "Table", "holds the data", RED), (328, 60, "Query", "asks a question", BLUE), (16, 268, "Form", "shows one record", GREEN), (328, 268, "Report", "is ready to print", AMBER)):
        p += [box(x, y, 296, 196, ("#ffffff", col[1]), rx=10), text(x + 16, y + 34, name, size=23, anchor="start", bold=True), text(x + 280, y + 34, says, size=19, anchor="end")]
    p += grid(32, 110, [96, 96, 72], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Rolo", "Dog", "7"]], 32, 18, right=(2,))
    p += [text(476, 130, "Which are dogs?", size=20, bold=True), arrow("M476 138V158", color=BLUE[1], width=3), *grid(380, 166, [110, 82], [["Biscuit", "4"], ["Rolo", "7"]], 32, 18, head=False, right=(1,))]
    for k, (a, b) in enumerate((("Name", "Biscuit"), ("Species", "Dog"), ("Age", "4"))):
        p += [text(36, 342 + k * 42, a, size=19, anchor="start"), rect(122, 320 + k * 42, 160, 32), text(132, 342 + k * 42, b, size=19, anchor="start")]
    p += [rect(392, 316, 168, 138, "#ffffff", LINE, 2), text(476, 344, "Our animals", size=19, bold=True), text(408, 374, "Biscuit, dog", size=18, anchor="start"), text(408, 402, "Misty, cat", size=18, anchor="start"), text(408, 430, "Rolo, dog", size=18, anchor="start")]
    write("four-kinds-of-object", "Four boxes. A table holds the data in rows and columns. A query asks a question, such as which are dogs, and shows Biscuit and Rolo. A form shows one record at a time with a box for each field. A report is a neat list, ready to print", p)

    # 5. Table, record, field
    write("table-record-field", "A table called Animals with the fields Name, Species and Age. One row, Misty, Cat, 2, is marked as a record. One column, Species, is marked as a field", [
        text(320, 38, "Table, record and field", size=26, bold=True), text(196, 102, "Animals", size=22, anchor="start", bold=True), text(290, 102, "(the table)", size=20, anchor="start"),
        *grid(196, 118, [140, 140, 110], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Pepper", "Rabbit", "1"], ["Rolo", "Dog", "7"]], 46, 22, fills={2: BLUE[0], (0, 1): AMBER[0], (1, 1): AMBER[0], (3, 1): AMBER[0], (4, 1): AMBER[0]}, right=(2,)),
        rect(196, 210, 390, 46, "none", BLUE[1], 5), rect(336, 118, 140, 230, "none", AMBER[1], 5),
        box(16, 206, 130, 54, BLUE, rx=8), text(81, 241, "Record", size=23, bold=True), arrow("M148 233H190", color=BLUE[1]), box(341, 392, 130, 54, AMBER, rx=8), text(406, 427, "Field", size=23, bold=True), arrow("M406 390V356", color=AMBER[1]),
        text(16, 292, "all about Misty", size=20, anchor="start"), text(486, 412, "one kind of fact", size=20, anchor="start"), text(486, 438, "about each animal", size=18, anchor="start")])

    # 6. One fact in each field
    write("one-fact-in-each-field", "Two tables. In the wrong one, the Species field says Cat, 9 years and the Age field is empty. In the right one, Species says Cat and Age says 9", [
        text(320, 38, "One fact in each field", size=26, bold=True), text(40, 92, "Wrong", size=22, anchor="start", bold=True, fill=RED[1]),
        *grid(40, 106, [160, 240, 160], [["Name", "Species", "Age"], ["Smudge", "Cat, 9 years", ""]], 48, 23, fills={(1, 1): RED[0], (1, 2): RED[0]}, right=(2,)), text(40, 236, "Access cannot find or sort the ages.", size=20, anchor="start"),
        text(40, 292, "Right", size=22, anchor="start", bold=True, fill=GREEN[1]),
        *grid(40, 306, [160, 240, 160], [["Name", "Species", "Age"], ["Smudge", "Cat", "9"]], 48, 23, fills={(1, 1): GREEN[0], (1, 2): GREEN[0]}, right=(2,)), text(40, 436, "Each field holds one kind of fact.", size=20, anchor="start")])

    # 7. Moving with the keys
    p = [text(320, 38, "Move from field to field", size=26, bold=True), *grid(156, 66, [40, 150, 150, 120], [["", "Name", "Species", "Age"], ["", "Biscuit", "Dog", "4"], ["", "Pepper", "Rabbit", "1"], ["", "Misty", "Cat", "2"]], 46, 22, fills={3: PALE, (3, 0): AC}, right=(3,)),
         rect(196, 204, 150, 46, "none", AC, 5), arrow("M270 258C300 288 380 288 412 262", color=BLUE[1]), arrow("M430 258C460 288 520 288 552 262", color=BLUE[1]), text(76, 222, "Current", size=20, bold=True), text(76, 247, "record", size=20, bold=True), arrow("M120 227H150", color=AC), text(341, 304, "Tab", size=19, bold=True, fill=BLUE[1]), text(491, 304, "Tab", size=19, bold=True, fill=BLUE[1])]
    for x, y, k, w, s in ((40, 334, "Tab", 84, "next field"), (330, 334, "Shift + Tab", 140, "field before"), (40, 408, "Down", 84, "next record"), (330, 408, "Up", 140, "record before")):
        p += key(x, y, k, w=w, h=46, size=19) + [text(x + w + 14, y + 30, s, size=20, anchor="start")]
    write("move-from-field-to-field", "A table with the record Misty marked as the current record. Arrows show the Tab key moving from Name to Species to Age. Tab goes to the next field, Shift and Tab goes to the field before, Down goes to the next record and Up goes to the record before", p)

    # 8. Record buttons
    p = [text(320, 38, "The record buttons", size=26, bold=True), rect(20, 206, 600, 68, "#e2e8f0", LINE, 3, 8), text(34, 247, "Record:", size=20, anchor="start")]
    shapes = {"first": "M-9 -11v22M9 -11v22l-13 -11z", "prev": "M7 -11v22l-14 -11z", "next": "M-7 -11v22l14 -11z", "last": "M9 -11v22M-9 -11v22l13 -11z"}
    for x, s, l1, l2, up in ((146, "first", "First", "record", 1), (212, "prev", "Record", "before", 0), (412, "next", "Next", "record", 1), (478, "last", "Last", "record", 0)):
        p += [rect(x - 26, 216, 52, 48, "#ffffff", LINE, 2, 5), f'<path transform="translate({x} 240)" d="{shapes[s]}" fill="{INK}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>']
        p += [arrow(f"M{x} {146 if up else 334}V{204 if up else 276}", width=3), text(x, 108 if up else 360, l1, size=20, bold=True), text(x, 132 if up else 386, l2, size=20, bold=True)]
    p += [rect(248, 216, 128, 48, "#ffffff", AC, 3, 5), text(312, 247, "3 of 8", size=22, bold=True), arrow("M312 146V204", width=3), text(312, 108, "The current", size=20, bold=True), text(312, 132, "record", size=20, bold=True),
          rect(518, 216, 68, 48, "#ffffff", LINE, 2, 5), f'<path transform="translate(540 240)" d="{shapes["next"]}" fill="{INK}"/>', text(568, 254, "*", size=32, bold=True), arrow("M560 146V204", width=3), text(560, 108, "New", size=20, bold=True), text(560, 132, "record", size=20, bold=True),
          box(60, 412, 520, 48, GREEN, rx=10), text(320, 443, "Type a number in the box to go to that record", size=20, bold=True)]
    write("record-buttons", "The bar at the bottom of a table with its buttons: first record, the record before, a box that says 3 of 8 for the current record, next record, last record, and new record with a star", p)

    # 9. Add a record
    head = ["", "ID", "Name", "Species", "Age"]
    p = [text(320, 38, "Adding a record", size=26, bold=True)]
    for y, n, says, row in ((66, "1", "Click the row with the star.", ["", "(New)", "", "", ""]), (206, "2", "Type. The pencil means: not saved yet.", ["", "9", "Poppy", "Goat", ""]), (346, "3", "Go to another record. Poppy is saved.", ["", "9", "Poppy", "Goat", "2"])):
        p += [f'<circle cx="34" cy="{y + 13}" r="17" fill="{AC}"/>', text(34, y + 20, n, size=20, fill="#ffffff", bold=True), text(62, y + 20, says, size=21, anchor="start", bold=True)]
        p += grid(62, y + 36, [44, 84, 150, 150, 90], [head, row], 36, 20, fills={1: PALE if n != "3" else "#ffffff", (1, 0): AC if n != "3" else "#e2e8f0"}, right=(1, 4))
    p += [text(84, 168, "*", size=32, fill="#ffffff", bold=True), pencil(74, 288)]
    write("add-a-record", "Three steps. One: click the row with the star at the end of the table. Two: type Poppy and Goat. A pencil at the start of the row means the record is not saved yet. Three: go to another record. The pencil goes away and Poppy is saved with the number 9", p)

    # 10. Undo or delete
    p = [text(320, 38, "Undo a change, or delete a record", size=25, bold=True), box(16, 60, 608, 196, ("#ffffff", BLUE[1]), rx=10), text(36, 94, "Still in the record? Press Esc.", size=21, anchor="start", bold=True),
         *key(36, 116, "Esc", w=72, h=46, col=BLUE), text(124, 146, "once: this field goes back", size=21, anchor="start"), *key(36, 184, "Esc", w=72, h=46, col=BLUE), *key(118, 184, "Esc", w=72, h=46, col=BLUE), text(206, 214, "twice: the whole record goes back", size=21, anchor="start"),
         box(16, 272, 608, 192, ("#ffffff", RED[1]), rx=10), text(36, 306, "Deleting? Access asks you first.", size=21, anchor="start", bold=True), rect(36, 322, 330, 128, "#f8fafc", LINE, 2, 6), text(52, 352, "You are about to delete", size=20, anchor="start"), text(52, 378, "1 record.", size=20, anchor="start"),
         rect(52, 394, 90, 42, AC, AC, 2, 6), text(97, 422, "Yes", size=20, bold=True, fill="#ffffff"), rect(156, 394, 90, 42, "#ffffff", LINE, 2, 6), text(201, 422, "No", size=20, bold=True), text(386, 358, "Check the name", size=20, anchor="start"), text(386, 386, "before you click Yes.", size=20, anchor="start"), text(386, 422, "It may be gone for good.", size=19, anchor="start", bold=True)]
    write("undo-or-delete", "Top: while you are still in the record, press Esc once to put this field back, or twice to put the whole record back. Bottom: when you delete a record, Access asks first. Check the name before you click Yes, because the record may be gone for good", p)

    # 11. Who saves what
    write("who-saves-what", "Two boxes. Records: Access saves a record for you when you go to another one. Design: you save the design of a table with Ctrl and S, such as giving a new table its name", [
        text(320, 38, "Who saves what?", size=26, bold=True), box(16, 60, 296, 400, ("#ffffff", GREEN[1]), rx=10), text(164, 98, "The records", size=23, bold=True), text(164, 128, "Access saves them", size=20),
        *grid(36, 150, [40, 124, 62], [["", "Biscuit", "4"], ["", "Misty", "3"], ["", "Pepper", "1"]], 44, 21, head=False, fills={1: PALE, (1, 0): AC}, right=(2,)), pencil(46, 206), arrow("M266 216C296 226 296 254 270 262", color=GREEN[1]),
        text(164, 326, "You go to another", size=20), text(164, 352, "record, and the last", size=20), text(164, 378, "one is saved.", size=20),
        box(328, 60, 296, 400, ("#ffffff", BLUE[1]), rx=10), text(476, 98, "The design", size=23, bold=True), text(476, 128, "You save it", size=20), rect(362, 150, 228, 132, "#f8fafc", LINE, 2, 6), text(376, 180, "Table name:", size=20, anchor="start"), rect(376, 194, 200, 36), text(386, 219, "Visits", size=21, anchor="start"), rect(376, 240, 70, 34, AC, AC, 2, 5), text(411, 264, "OK", size=19, bold=True, fill="#ffffff"),
        *key(384, 312, "Ctrl", w=74, h=48), text(476, 344, "+", size=24, bold=True), *key(494, 312, "S", w=54, h=48), text(476, 400, "For example, the name", size=20), text(476, 426, "of a new table.", size=20)])

    # 12. File name and Enable Content
    write("accdb-and-enable-content", "Top: the file name willow-lane.accdb. The name willow-lane says what is in the file, and the ending .accdb shows it is an Access database. Bottom: a yellow bar with the button Enable Content. Click it only if you know who made the file", [
        text(320, 38, "The database file", size=26, bold=True), f'<path d="M40 62h52l20 20v72H40z" fill="#ffffff" stroke="{AC}" stroke-width="3"/>', f'<path d="M58 104c0-6 8-9 18-9s18 3 18 9-8 9-18 9-18-3-18-9zM58 104v26c0 6 8 9 18 9s18-3 18-9v-26" fill="{PALE}" stroke="{AC}" stroke-width="3"/>', text(134, 122, "willow-lane.accdb", size=30, anchor="start", bold=True),
        box(30, 176, 340, 74, GREEN, rx=10), text(200, 206, "willow-lane", size=22, bold=True), text(200, 234, "says what is in the file", size=20), box(388, 176, 222, 74, RED, rx=10), text(499, 206, ".accdb", size=22, bold=True), text(499, 234, "an Access file", size=20),
        '<path d="M16 276H624" stroke="#cbd5e1" stroke-width="2"/>', rect(16, 296, 608, 62, "#fff4ce", "#6b5900", 2, 4), text(32, 334, "SECURITY WARNING", size=20, anchor="start", bold=True), rect(424, 307, 184, 40, "#ffffff", "#6b5900", 2, 5), text(516, 334, "Enable Content", size=20, bold=True),
        box(16, 378, 296, 84, GREEN, rx=10), text(164, 412, "Made by you, or by", size=20), text(164, 438, "someone you trust: click", size=20), box(328, 378, 296, 84, RED, rx=10), text(476, 412, "From a stranger:", size=20), text(476, 438, "do not click", size=20)])


def keymark(x, y, s=1.0, col=AMBER[1]):   # a key, (x, y) is its top left corner, about 26 x 14
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{col}" stroke-width="3.2" stroke-linecap="round"><circle cx="6" cy="7" r="5"/><path d="M11 7H25M20 7v5M25 7v5"/></g>'


def section_2():
    # Course page picture
    write("section-2-build-a-table", "The design of a table called Games: the fields GameID, GameName, Price and Lent with their data types. A key marks GameID", [
        rect(20, 24, 440, 292, "#e2e8f0", LINE, 3, 10), f'<path d="M20 60V34a10 10 0 0 1 10-10h420a10 10 0 0 1 10 10v26z" fill="{AC}"/>', text(38, 49, "Games: Design View", size=20, anchor="start", fill="#ffffff", bold=True),
        *grid(36, 76, [48, 190, 170], [["", "Field Name", "Data Type"], ["", "GameID", "AutoNumber"], ["", "GameName", "Short Text"], ["", "Price", "Currency"], ["", "Lent", "Yes/No"]], 44, 21, fills={1: PALE}), keymark(47, 135)], h=340, w=480)

    # 1. A plan before the table
    write("plan-the-fields", "A plan on paper for a table of supplies. Three questions: what is it, how many are there, what does it cost. Each question becomes one field: ItemName, Packs and Price", [
        text(320, 38, "Plan the fields first", size=26, bold=True), box(16, 64, 270, 330, ("#fffdf5", AMBER[1]), rx=8), text(151, 100, "What must we know?", size=21, bold=True),
        *[text(36, y, q, size=21, anchor="start") for y, q in ((166, "What is it?"), (246, "How many packs?"), (326, "What does it cost?"))], *[arrow(f"M290 {y}H350", color=AC) for y in (159, 239, 319)],
        text(490, 100, "One field for each", size=21, bold=True), *[x for y, f in ((132, "ItemName"), (212, "Packs"), (292, "Price")) for x in (box(360, y, 260, 54, BLUE, rx=8), text(490, y + 35, f, size=23, bold=True))],
        box(60, 412, 520, 50, GREEN, rx=10), text(320, 444, "One question, one fact, one field", size=21, bold=True)])

    # 2. Split a field with two facts
    write("split-the-field", "The field FullName with Ines Costa becomes two fields: FirstName with Ines and LastName with Costa. Then you can sort by last name", [
        text(320, 38, "Two facts? Make two fields", size=26, bold=True), text(180, 88, "Hard to sort", size=21, bold=True, fill=RED[1], anchor="start"), *grid(180, 100, [280], [["FullName"], ["Ines Costa"], ["Tom Reed"]], 42, 22, fills={1: RED[0], 2: RED[0]}),
        arrow("M320 232V270", color=AC), text(80, 296, "Easy to sort", size=21, bold=True, fill=GREEN[1], anchor="start"), *grid(80, 308, [240, 240], [["FirstName", "LastName"], ["Ines", "Costa"], ["Tom", "Reed"]], 42, 22, fills={1: GREEN[0], 2: GREEN[0]}), text(320, 462, "Now you can sort by first name or last name.", size=20)])

    # 3. Which type?
    p = [text(320, 38, "Which data type?", size=26, bold=True)]
    for i, (a, b, c, col) in enumerate((("Words or codes", "Short Text", "Biscuit", BLUE), ("A long note", "Long Text", "Shy at first, but...", BLUE), ("Do you do maths with it?", "Number", "4", GREEN), ("Is it money?", "Currency", "$12.50", GREEN), ("When?", "Date/Time", "5-Mar-2026", AMBER), ("Yes or no?", "Yes/No", "", RED))):
        y = 60 + i * 68
        p += [text(20, y + 37, a, size=20, anchor="start"), arrow(f"M252 {y + 29}H278", width=3), box(286, y, 142, 56, col, rx=8), text(357, y + 36, b, size=21, bold=True), text(442, y + 36, c, size=18, anchor="start")] + (tick(456, y + 29, True) if not c else [])
    write("which-data-type", "Six questions and the data type for each. Words or codes: Short Text. A long note: Long Text. Do you do maths with it: Number. Is it money: Currency. When: Date/Time. Yes or no: Yes/No, shown as a tick box", p)

    # 4. The lost zero
    write("phone-number-as-text", "The phone number 05550134 in a Number field becomes 5550134, because the zero at the front is lost. In a Short Text field it stays 05550134", [
        text(320, 38, "A phone number is not a number", size=26, bold=True), text(16, 116, "You type", size=21, anchor="start"), box(16, 130, 180, 60, AMBER, rx=8), text(106, 168, "05550134", size=25, bold=True), arrow("M202 150L286 124", color=RED[1]), arrow("M202 172L286 306", color=GREEN[1]),
        box(296, 66, 328, 150, ("#ffffff", RED[1]), rx=10), text(460, 100, "Number field", size=22, bold=True), rect(346, 114, 228, 46, RED[0], RED[1], 2, 4), text(460, 146, "5550134", size=25, bold=True), text(460, 194, "The zero is lost.", size=20),
        box(296, 240, 328, 150, ("#ffffff", GREEN[1]), rx=10), text(460, 274, "Short Text field", size=22, bold=True), rect(346, 288, 228, 46, GREEN[0], GREEN[1], 2, 4), text(460, 320, "05550134", size=25, bold=True), text(460, 368, "Every digit stays.", size=20),
        box(16, 410, 608, 52, BLUE, rx=10), text(320, 443, "No maths? Choose Short Text.", size=21, bold=True)])

    # 5. Design View and Datasheet View
    write("two-views-of-a-table", "The same table in two views. Design View has one row for each field: AnimalName is Short Text and Age is Number. Datasheet View has one row for each record: Biscuit 4 and Misty 2", [
        text(320, 38, "One table, two views", size=26, bold=True), box(16, 60, 608, 192, ("#ffffff", AC), rx=10), text(34, 94, "Design View", size=22, anchor="start", bold=True), text(606, 94, "each row is a field", size=20, anchor="end"),
        *grid(34, 110, [190, 160, 220], [["Field Name", "Data Type", "Description"], ["AnimalName", "Short Text", ""], ["Age", "Number", "In years"]], 42, 20, fills={1: PALE, 2: PALE}),
        box(16, 270, 608, 192, ("#ffffff", BLUE[1]), rx=10), text(34, 304, "Datasheet View", size=22, anchor="start", bold=True), text(606, 304, "each row is a record", size=20, anchor="end"),
        *grid(34, 320, [190, 160], [["AnimalName", "Age"], ["Biscuit", "4"], ["Misty", "2"]], 42, 20, fills={1: BLUE[0], 2: BLUE[0]}, right=(1,)), text(500, 380, "The View button", size=19), text(500, 406, "changes the view.", size=19)])

    # 6. Four steps
    p = [text(320, 38, "Make a table in four steps", size=26, bold=True)]
    for i, (a, b) in enumerate((("Click Create, then Table Design", "An empty design opens."), ("Type a field name", "For example, ItemName."), ("Choose a data type from the list", "For example, Short Text."), ("Press Ctrl + S and type a name", "Call the table Supplies."))):
        y = 62 + i * 102
        p += [box(16, y, 608, 88, ("#ffffff", AC if i % 3 else BLUE[1]), rx=10), f'<circle cx="60" cy="{y + 44}" r="25" fill="{AC}"/>', text(60, y + 53, str(i + 1), size=26, fill="#ffffff", bold=True), text(104, y + 38, a, size=22, anchor="start", bold=True), text(104, y + 68, b, size=20, anchor="start")]
    write("make-a-table-in-four-steps", "Four steps. One: click Create, then Table Design. Two: type a field name. Three: choose a data type from the list. Four: press Ctrl and S and type a name for the table", p)

    # 7. Primary key
    write("primary-key-two-rolos", "A table with two dogs called Rolo. Their names are the same, but the field AnimalID says 4 and 9, so you can tell them apart. A key marks AnimalID", [
        text(320, 38, "Which Rolo?", size=26, bold=True), *grid(70, 80, [150, 180, 170], [["     ID", "Name", "Species"], ["4", "Rolo", "Dog"], ["6", "Smudge", "Cat"], ["9", "Rolo", "Dog"]], 50, 23, fills={1: PALE, 3: PALE}, right=(0,)), keymark(78, 97), rect(70, 80, 150, 200, "none", AMBER[1], 5),
        box(16, 312, 296, 150, AMBER, rx=10), text(164, 346, "Primary key: ID", size=22, bold=True), text(164, 382, "different in every record", size=20), text(164, 410, "never empty", size=20), text(164, 438, "4 is this Rolo, 9 is that one", size=19),
        box(328, 312, 296, 150, RED, rx=10), text(476, 346, "Not a good key: Name", size=22, bold=True), text(476, 382, "two animals can have", size=20), text(476, 410, "the same name", size=20)])

    # 8. AutoNumber
    write("autonumber-gives-numbers", "Three records get the numbers 1, 2 and 3 by themselves. Record 2 is deleted. The next new record gets 4, not 2", [
        text(320, 38, "AutoNumber counts for you", size=26, bold=True), text(16, 84, "New records get 1, 2, 3.", size=21, anchor="start", bold=True), *grid(16, 98, [70, 210], [["ID", "ItemName"], ["1", "Hay"], ["2", "Cat food"], ["3", "Blankets"]], 42, 21, right=(0,)),
        text(344, 84, "Delete number 2.", size=21, anchor="start", bold=True), *grid(344, 98, [70, 210], [["ID", "ItemName"], ["1", "Hay"], ["3", "Blankets"]], 42, 21, right=(0,)), arrow("M302 182H336", color=AC),
        arrow("M484 232V286", color=AC), text(16, 306, "The next record", size=21, anchor="start", bold=True), text(16, 334, "gets 4, not 2.", size=21, anchor="start", bold=True), *grid(344, 296, [70, 210], [["1", "Hay"], ["3", "Blankets"], ["4", "Bird seed"]], 42, 21, head=False, fills={2: GREEN[0]}, right=(0,)),
        box(16, 362, 300, 60, BLUE, rx=8), text(166, 399, "A gap is fine.", size=21, bold=True), text(320, 460, "The number is only there to tell records apart.", size=20)])

    # 9. Field size
    cells = lambda x, y, word, n, col: [q for i in range(n) for q in ([rect(x + i * 34, y, 34, 44, col, "#64748b", 2)] + ([text(x + 17 + i * 34, y + 31, word[i], size=23, bold=True)] if i < len(word) else []))]
    write("field-size", "Top: Field Size 10 is a row of ten boxes. Blankets fits, with two boxes empty. Dog biscuits does not fit: the last two letters have no box. Bottom: Long Integer holds whole numbers such as 3, and Double holds decimals such as 2.5", [
        text(320, 38, "Field size sets the limit", size=26, bold=True), text(20, 84, "Short Text, Field Size 10", size=21, anchor="start", bold=True), *cells(20, 98, "Blankets", 10, GREEN[0]), text(376, 128, "It fits.", size=21, anchor="start"),
        *cells(20, 164, "Dog biscui", 10, RED[0]), text(376, 196, "ts", size=23, anchor="start", bold=True, fill=RED[1]), text(412, 196, "has no room.", size=21, anchor="start"), '<path d="M16 232H624" stroke="#cbd5e1" stroke-width="2"/>', text(20, 268, "Number", size=21, anchor="start", bold=True),
        box(20, 284, 290, 170, BLUE, rx=10), text(165, 320, "Long Integer", size=22, bold=True), text(165, 368, "3", size=34, bold=True), text(165, 410, "whole numbers", size=20), text(165, 436, "such as packs", size=20), box(330, 284, 290, 170, AMBER, rx=10), text(475, 320, "Double", size=22, bold=True), text(475, 368, "2.5", size=34, bold=True), text(475, 410, "numbers with decimals", size=20), text(475, 436, "such as kilos", size=20)])

    # 10. Format
    write("format-changes-the-look", "One stored date, 5 March 2026, is shown in two ways. Long Date shows Thursday, 5 March 2026. Medium Date shows 05-Mar-26. The data stays the same", [
        text(320, 38, "Format changes the look", size=26, bold=True), box(180, 68, 280, 100, AMBER, rx=10), text(320, 104, "In the table", size=21, bold=True), text(320, 142, "5 March 2026", size=24, bold=True), arrow("M270 174L190 232", color=AC), arrow("M370 174L450 232", color=AC),
        box(16, 242, 300, 130, ("#ffffff", BLUE[1]), rx=10), text(166, 278, "Long Date", size=22, bold=True), text(166, 326, "Thursday, 5 March 2026", size=22), box(328, 242, 296, 130, ("#ffffff", BLUE[1]), rx=10), text(476, 278, "Medium Date", size=22, bold=True), text(476, 326, "05-Mar-26", size=22), box(60, 400, 520, 56, GREEN, rx=10), text(320, 436, "Same data, different look", size=22, bold=True)])

    # 11. Add or rename
    write("add-or-rename-a-field", "Top: the field Nmae is renamed to ItemName and its data Hay and Cat food stays. Bottom: a new field, BoughtOn, is added and it is empty at first", [
        text(320, 38, "Rename or add a field", size=26, bold=True), text(20, 86, "Rename: the data stays.", size=21, anchor="start", bold=True), *grid(20, 100, [180], [["Nmae"], ["Hay"], ["Cat food"]], 42, 22, fills={0: RED[0]}), arrow("M214 163H290", color=AC), *grid(304, 100, [180], [["ItemName"], ["Hay"], ["Cat food"]], 42, 22, fills={0: GREEN[0]}),
        '<path d="M16 254H624" stroke="#cbd5e1" stroke-width="2"/>', text(20, 292, "Add: the new field is empty.", size=21, anchor="start", bold=True), *grid(20, 306, [180], [["ItemName"], ["Hay"], ["Cat food"]], 42, 22), arrow("M214 369H290", color=AC), *grid(304, 306, [180, 140], [["ItemName", "BoughtOn"], ["Hay", ""], ["Cat food", ""]], 42, 22, fills={(0, 1): GREEN[0], (1, 1): GREEN[0], (2, 1): GREEN[0]}), text(320, 462, "Type the new facts in Datasheet View.", size=20)])

    # 12. What can be lost
    p = [text(320, 38, "What can be lost?", size=26, bold=True)]
    for i, (a, b, c) in enumerate((("Delete a field", "Colour: Brown, White", "All its data goes."), ("Make the size smaller", "Guinea pig, size 6", "Only Guinea stays."), ("Change the data type", "\u201cabout 4\u201d to Number", "The box is empty."))):
        y = 60 + i * 96
        p += [box(16, y, 608, 84, RED, rx=10), text(34, y + 35, a, size=22, anchor="start", bold=True), text(34, y + 65, b, size=20, anchor="start"), arrow(f"M352 {y + 42}H398", color=RED[1]), text(412, y + 49, c, size=20, anchor="start", bold=True)]
    p += [box(16, 356, 608, 106, GREEN, rx=10), text(320, 392, "Make a backup first", size=23, bold=True), text(320, 424, "Then you still have the old data", size=20), text(320, 448, "if something goes wrong.", size=20)]
    write("what-can-be-lost", "Three changes that lose data. Delete a field: all its data goes. Make the size smaller: Guinea pig in size 6 becomes Guinea. Change the data type: about 4 cannot be a number, so the box is empty. Make a backup first", p)


def cross(x, y, s=1.0, col=RED[1]):   # a cross, (x, y) is its middle
    return f'<path transform="translate({x} {y}) scale({s})" d="M-9 -9L9 9M9 -9L-9 9" fill="none" stroke="{col}" stroke-width="4.5" stroke-linecap="round"/>'


def good(x, y, s=1.0, col=GREEN[1]):   # a tick, (x, y) is its middle
    return f'<path transform="translate({x} {y}) scale({s})" d="M-11 1L-3 9L12 -9" fill="none" stroke="{col}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'


def arrowhead(x, y, col=INK):   # the arrow of a drop-down list
    return f'<path d="M{x - 7} {y - 4}h14l-7 9z" fill="{col}"/>'


def section_3():
    # Course page picture
    write("section-3-keep-data-correct", "A table of club members. The Club field has an open list with Art, Chess and Coding. The age 61 is stopped, with the message: Type an age from 11 to 16", [
        rect(20, 24, 440, 292, "#ffffff", LINE, 3, 10), f'<path d="M20 60V34a10 10 0 0 1 10-10h420a10 10 0 0 1 10 10v26z" fill="{AC}"/>', text(38, 49, "Members", size=20, anchor="start", fill="#ffffff", bold=True),
        *grid(36, 76, [150, 170, 88], [["FirstName", "Club", "Age"], ["Omar", "Chess", "61"]], 42, 21, fills={(1, 2): RED[0]}, right=(2,)), arrowhead(338, 140), *grid(186, 160, [170], [["Art"], ["Chess"], ["Coding"]], 34, 20, head=False, fills={1: PALE}),
        cross(400, 184, 1.5), rect(36, 270, 408, 36, RED[0], RED[1], 2, 6), text(240, 295, "Type an age from 11 to 16.", size=20, bold=True)], h=340, w=480)

    # 1. Wrong data, wrong answers
    write("wrong-data-wrong-answers", "A table with three dogs: Biscuit, Rolo and Juno. The species of Rolo is typed as Dgo. A search for Dog finds only Biscuit and Juno, so the answer is 2 and not 3", [
        text(320, 38, "One typing mistake, one wrong answer", size=25, bold=True), *grid(16, 66, [150, 130], [["Name", "Species"], ["Biscuit", "Dog"], ["Misty", "Cat"], ["Rolo", "Dgo"], ["Juno", "Dog"]], 46, 22, fills={(1, 1): GREEN[0], (3, 1): RED[0], (4, 1): GREEN[0]}),
        arrow("M304 180H352", color=AC), box(362, 66, 262, 92, BLUE, rx=10), text(493, 102, "The question:", size=21, bold=True), text(493, 136, "How many dogs?", size=22),
        box(362, 172, 262, 124, RED, rx=10), text(493, 208, "The answer: 2", size=23, bold=True), text(493, 244, "Rolo is missing,", size=20), text(493, 272, "because of Dgo.", size=20),
        box(16, 326, 608, 130, GREEN, rx=10), text(320, 364, "Stop the mistake when it is typed", size=23, bold=True), text(320, 400, "Mending one record now takes a second.", size=20), text(320, 430, "Finding it later in 500 records takes hours.", size=20)])

    # 2. Valid or accurate
    p = [text(320, 38, "Biscuit is 4 years old. The rule: 0 to 30", size=25, bold=True)]
    for i, (v, a, b, c, col) in enumerate((("4", True, True, "Right.", GREEN), ("14", True, False, "The rule cannot see this.", AMBER), ("400", False, False, "The rule stops it.", RED))):
        y = 100 + i * 104
        p += [box(16, y, 608, 90, col, rx=10), text(90, y + 58, v, size=34, bold=True), (good if a else cross)(190, y + 34), (good if b else cross)(318, y + 34), text(190, y + 72, "valid" if a else "not valid", size=19), text(318, y + 72, "accurate" if b else "not accurate", size=19), text(412, y + 38, *(["Right."] if i == 0 else ["The rule"]), size=20, anchor="start", bold=True)]
        p += [text(412, y + 66, "Nothing to do.", size=20, anchor="start")] if i == 0 else [text(412, y + 66, "cannot see this." if i == 1 else "stops it.", size=20, anchor="start", bold=True)]
    p += [text(90, 84, "You type", size=20, bold=True), text(320, 444, "Valid: it follows the rules. Accurate: it is true.", size=22, bold=True)]
    write("valid-or-accurate", "Biscuit is 4 years old and the rule is 0 to 30. If you type 4, it is valid and accurate. If you type 14, it is valid but not accurate, and the rule cannot see this. If you type 400, it is not valid and the rule stops it", p)

    # 3. Required
    write("required-field", "A new record has a species and an age, but AnimalName is empty. AnimalName is required, so Access does not save the record. With the name Juno, it is saved", [
        text(320, 38, "A required field must have a value", size=26, bold=True), text(16, 88, "AnimalName is empty", size=21, anchor="start", bold=True, fill=RED[1]), *grid(16, 102, [180, 120, 80], [["AnimalName", "Species", "Age"], ["", "Dog", "3"]], 46, 22, fills={(1, 0): RED[0]}, right=(2,)), arrow("M404 148H448", color=RED[1]), box(456, 102, 168, 92, RED, rx=10), cross(540, 128), text(540, 174, "Not saved", size=22, bold=True),
        text(16, 252, "AnimalName has a value", size=21, anchor="start", bold=True, fill=GREEN[1]), *grid(16, 266, [180, 120, 80], [["AnimalName", "Species", "Age"], ["Juno", "Dog", "3"]], 46, 22, fills={(1, 0): GREEN[0]}, right=(2,)), arrow("M404 312H448", color=GREEN[1]), box(456, 266, 168, 92, GREEN, rx=10), good(540, 292), text(540, 338, "Saved", size=22, bold=True),
        box(16, 396, 608, 62, BLUE, rx=10), text(320, 435, "In Design View: Required = Yes", size=23, bold=True)])

    # 4. Default value
    write("default-value", "The Default Value of Species is Dog. The new record row shows Dog before you type. The old records Misty, Cat and Pepper, Rabbit do not change", [
        text(320, 38, "A default value is typed for you", size=26, bold=True), box(16, 64, 608, 62, AMBER, rx=10), text(320, 103, "Species: Default Value = \u201cDog\u201d", size=23, bold=True), *grid(16, 152, [44, 190, 150], [["", "AnimalName", "Species"], ["", "Misty", "Cat"], ["", "Pepper", "Rabbit"], ["*", "", "Dog"]], 48, 22, fills={(3, 2): GREEN[0]}),
        text(418, 220, "The old records", size=20, anchor="start"), text(418, 248, "do not change.", size=20, anchor="start"), arrow("M456 320H410", color=GREEN[1]), text(466, 316, "The new record", size=20, anchor="start", bold=True), text(466, 344, "starts with Dog.", size=20, anchor="start", bold=True),
        box(16, 376, 608, 82, BLUE, rx=10), text(320, 410, "Is the new animal a cat?", size=21, bold=True), text(320, 440, "Type Cat over it. A default is only a start.", size=20)])

    # 5. The rule as a gate
    p = [text(320, 38, "A rule tests every value", size=26, bold=True), box(228, 66, 184, 330, (PALE, AC), rx=12), text(320, 110, "Age", size=24, bold=True), text(320, 216, "Between", size=23, bold=True), text(320, 248, "0 And 30", size=23, bold=True), text(320, 356, "the rule", size=20)]
    for i, (v, on) in enumerate((("4", True), ("-2", False), ("30", True), ("31", False))):
        y = 72 + i * 84
        p += [box(40, y, 110, 62, BLUE, rx=8), text(95, y + 42, v, size=27, bold=True), arrow(f"M156 {y + 31}H220"), arrow(f"M418 {y + 31}H476", color=GREEN[1] if on else RED[1]), box(484, y, 140, 62, GREEN if on else RED, rx=8), text(554, y + 40, "Saved" if on else "Stopped", size=21, bold=True)]
    write("validation-rule-tests-values", "The rule of Age is Between 0 And 30. The values 4 and 30 pass and are saved. The values -2 and 31 are stopped", p + [text(320, 444, "0 and 30 are in the range too.", size=22, bold=True)])

    # 6. How to write a rule
    p = [text(320, 38, "How to write a rule", size=26, bold=True), *grid(16, 62, [300, 308], [["You type", "It lets in"], [">=0", "0 or more"], ["<=30", "30 or less"], [">0", "more than 0, not 0"], ["Between 0 And 30", "0 to 30, both included"], [">=0 And <=30", "the same as Between"], ["\u201cDog\u201d Or \u201cCat\u201d", "only these two words"]], 50, 22, fills={(r, 0): PALE for r in range(1, 7)}),
         box(16, 426, 608, 42, BLUE, rx=8), text(320, 454, "Words go in quotation marks. Numbers do not.", size=20, bold=True)]
    write("how-to-write-a-rule", "Six validation rules. >=0 lets in 0 or more. <=30 lets in 30 or less. >0 lets in more than 0. Between 0 And 30 lets in 0 to 30. >=0 And <=30 is the same. Dog Or Cat, in quotation marks, lets in only these two words", p)

    # 7. Rule and text work together
    write("rule-and-message", "Somebody types the age 300. The validation rule Between 0 And 30 stops it. Then Access shows the validation text: Type an age from 0 to 30. The person types 3", [
        text(320, 38, "The rule stops, the text helps", size=26, bold=True), box(16, 66, 250, 70, BLUE, rx=10), text(141, 109, "You type 300", size=23, bold=True), arrow("M272 101H338", color=AC), box(346, 66, 278, 70, RED, rx=10), text(485, 94, "Validation rule", size=20, bold=True), text(485, 122, "Between 0 And 30", size=21), arrow("M485 142V182", color=AC),
        rect(140, 190, 484, 146, "#ffffff", AC, 3, 8), f'<path d="M140 226v-28a8 8 0 0 1 8-8h468a8 8 0 0 1 8 8v28z" fill="{AC}"/>', text(158, 215, "Microsoft Access", size=18, anchor="start", fill="#ffffff"), text(382, 268, "Type an age from 0 to 30.", size=23, bold=True), box(336, 286, 92, 38, ("#f1f5f9", LINE), rx=5, sw=2), text(382, 312, "OK", size=20), text(16, 256, "Validation", size=20, anchor="start", bold=True), text(16, 282, "text", size=20, anchor="start", bold=True),
        arrow("M382 342V376", color=GREEN[1]), box(140, 384, 484, 70, GREEN, rx=10), text(382, 427, "Now you know what to do: 3", size=23, bold=True)])

    # 8. Good and poor messages
    p = [text(320, 38, "Which message helps?", size=26, bold=True)]
    for i, (a, b, on) in enumerate((("Wrong!", "What is wrong?", False), ("Error 12", "Nobody knows what this is.", False), ("Type an age from 0 to 30.", "It says what to do.", True), ("Type a fee of 0 or more.", "It says what to do.", True))):
        y = 62 + i * 88
        p += [box(16, y, 608, 76, GREEN if on else RED, rx=10), (good if on else cross)(52, y + 38, 1.3), text(88, y + 33, a, size=23, anchor="start", bold=True), text(88, y + 62, b, size=20, anchor="start")]
    write("a-message-that-helps", "Two poor messages: Wrong, and Error 12. Two good messages: Type an age from 0 to 30, and Type a fee of 0 or more. The good ones say what to do", p + [text(320, 448, "Good validation text says how to mend it.", size=22, bold=True)])

    # 9. The list
    write("drop-down-list", "Without a list, people type the species as Dog, Dgo and Doggy. With a drop-down list, they click the arrow and choose Dog, Cat or Rabbit, so it is always spelled the same", [
        text(320, 38, "Choose, do not type", size=26, bold=True), text(145, 84, "Without a list", size=22, bold=True, fill=RED[1]), *grid(30, 98, [230], [["Species"], ["Dog"], ["Dgo"], ["Doggy"]], 48, 23, fills={1: "#ffffff", 2: RED[0], 3: RED[0]}), text(145, 322, "Three ways to write it", size=20),
        text(485, 84, "With a list", size=22, bold=True, fill=GREEN[1]), *grid(360, 98, [250], [["Species"], ["Dog"]], 48, 23), rect(566, 146, 44, 48, PALE, "#64748b", 2), arrowhead(588, 170), *grid(360, 196, [250], [["Dog"], ["Cat"], ["Rabbit"]], 42, 22, head=False, fills={0: PALE}), text(485, 350, "One way to write it", size=20),
        box(16, 380, 608, 78, BLUE, rx=10), text(320, 412, "A list is right when there are only a few answers.", size=21, bold=True), text(320, 442, "A name or a phone number needs no list.", size=20)])

    # 10. The wizard
    p = [text(320, 38, "The Lookup Wizard", size=26, bold=True)]
    for i, (a, b) in enumerate((("Choose Lookup Wizard as the data type", "It is the last one in the list of types."), ("\u201cI will type in the values that I want\u201d", "Then click Next."), ("Type each value in its own row", "Dog, Cat, Rabbit. Then click Next."), ("Tick Limit to List and click Finish", "Now nobody can type anything else."))):
        y = 62 + i * 102
        p += [box(16, y, 608, 88, ("#ffffff", AC if i % 3 else BLUE[1]), rx=10), f'<circle cx="60" cy="{y + 44}" r="25" fill="{AC}"/>', text(60, y + 53, str(i + 1), size=26, fill="#ffffff", bold=True), text(104, y + 38, a, size=22, anchor="start", bold=True), text(104, y + 68, b, size=20, anchor="start")]
    write("lookup-wizard-steps", "Four steps. One: choose Lookup Wizard as the data type. Two: choose, I will type in the values that I want. Three: type each value in its own row. Four: tick Limit to List and click Finish", p)

    # 11. CSV
    write("csv-file-to-table", "A CSV file has the lines AnimalName,Species,Age and Poppy,Goat,2 and Juno,Dog,3. The first line becomes the field names and each other line becomes a record. The commas split the values", [
        text(320, 38, "From a CSV file to a table", size=26, bold=True), box(70, 62, 500, 166, ("#fffdf5", AMBER[1]), rx=8), text(90, 92, "new-animals.csv", size=19, anchor="start", bold=True), *[text(90, y, t, size=23, anchor="start") for y, t in ((130, "AnimalName,Species,Age"), (168, "Poppy,Goat,2"), (206, "Juno,Dog,3"))],
        arrow("M320 234V276", color=AC), text(342, 262, "import", size=20, anchor="start", bold=True), *grid(70, 284, [220, 170, 110], [["AnimalName", "Species", "Age"], ["Poppy", "Goat", "2"], ["Juno", "Dog", "3"]], 42, 22, fills={0: AMBER[0]}, right=(2,)),
        text(320, 436, "The first line has the names of the fields.", size=20), text(320, 462, "Each comma starts a new field.", size=20)])

    # 12. Names must match
    write("field-names-must-match", "The names in the file, AnimalName, Kind and Age, are compared with the fields of the table, AnimalName, Species and Age. Kind has no match, so Access cannot add the records. Change Kind to Species in the file", [
        text(320, 38, "Do the names match?", size=26, bold=True), text(140, 86, "In the file", size=22, bold=True), text(500, 86, "In the table", size=22, bold=True),
        *[x for i, (a, b, on) in enumerate((("AnimalName", "AnimalName", True), ("Kind", "Species", False), ("Age", "Age", True))) for x in (box(16, 104 + i * 76, 248, 60, GREEN if on else RED, rx=8), text(140, 143 + i * 76, a, size=23, bold=True), box(376, 104 + i * 76, 248, 60, GREEN if on else RED, rx=8), text(500, 143 + i * 76, b, size=23, bold=True), (good if on else cross)(320, 134 + i * 76, 1.5))],
        box(16, 346, 608, 112, BLUE, rx=10), text(320, 384, "Change Kind to Species in the file.", size=22, bold=True), text(320, 416, "The columns can be in a different order,", size=20), text(320, 442, "but each name must be the same.", size=20)])


def lens(x, y, s=1.0, col=INK):   # a magnifying glass, (x, y) is the middle of the glass
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"><circle r="13"/><path d="M10 10L23 23"/></g>'


def funnel(x, y, s=1.0, col=AC):   # a filter, (x, y) is its middle
    return f'<path transform="translate({x} {y}) scale({s})" d="M-16 -14H16L4 1V15L-4 11V1Z" fill="{col}" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>'


def section_4():
    # Course page picture
    write("section-4-find-sort-and-filter", "A table of animals with a filter on Species. Only the dogs Biscuit, Bruno and Rolo show, in the order A to Z. A magnifying glass lies beside the table", [
        rect(20, 24, 440, 292, "#ffffff", LINE, 3, 10), f'<path d="M20 60V34a10 10 0 0 1 10-10h420a10 10 0 0 1 10 10v26z" fill="{AC}"/>', text(38, 49, "Animals", size=20, anchor="start", fill="#ffffff", bold=True),
        *grid(36, 78, [138, 134, 62], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Bruno", "Dog", "5"], ["Rolo", "Dog", "7"]], 42, 21, fills={1: PALE, 2: PALE, 3: PALE}, right=(2,)), text(156, 106, "\u2191", size=22, bold=True, fill=AC), funnel(290, 99, 0.7),
        lens(408, 180, 1.4, AC), box(36, 264, 166, 38, BLUE, rx=6), text(119, 290, "Record 1 of 3", size=19, bold=True), box(214, 264, 130, 38, AMBER, rx=6), text(279, 290, "Filtered", size=19, bold=True)], h=340, w=480)

    # 1. A sort moves whole records
    write("sort-moves-whole-records", "On the left, the records Rolo, Misty and Biscuit are in no order. After a sort by Name, A to Z, they are Biscuit, Misty and Rolo. Each animal keeps its own species and age", [
        text(320, 38, "A sort moves whole records", size=26, bold=True), text(16, 84, "Before", size=21, anchor="start", bold=True), text(356, 84, "Sorted by Name, A to Z", size=21, anchor="start", bold=True),
        *grid(16, 98, [102, 100, 58], [["Name", "Species", "Age"], ["Rolo", "Dog", "7"], ["Misty", "Cat", "2"], ["Biscuit", "Dog", "4"]], 52, 20, fills={1: BLUE[0], 2: AMBER[0], 3: GREEN[0]}, right=(2,)), arrow("M284 202H344", color=AC),
        *grid(356, 98, [102, 100, 58], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Rolo", "Dog", "7"]], 52, 20, fills={1: GREEN[0], 2: AMBER[0], 3: BLUE[0]}, right=(2,)),
        box(16, 344, 608, 114, GREEN, rx=10), text(320, 384, "The order is new. The facts are the same.", size=23, bold=True), text(320, 416, "Rolo is still a dog, and he is still 7.", size=20), text(320, 442, "A sort never mixes the records.", size=20)])

    # 2. Ascending and descending
    p = [text(320, 38, "Which way does it go?", size=26, bold=True), text(276, 88, "Ascending", size=23, bold=True, fill=GREEN[1]), text(502, 88, "Descending", size=23, bold=True, fill=BLUE[1])]
    for i, (a, b, c) in enumerate((("Words", "A to Z", "Z to A"), ("Numbers", "1, 4, 9", "9, 4, 1"), ("Dates", "oldest first", "newest first"))):
        y = 108 + i * 90
        p += [text(20, y + 48, a, size=23, anchor="start", bold=True), box(168, y, 216, 76, GREEN, rx=10), text(276, y + 47, b, size=25, bold=True), box(394, y, 216, 76, BLUE, rx=10), text(502, y + 47, c, size=25, bold=True)]
    write("ascending-and-descending", "Ascending means A to Z for words, 1, 4, 9 for numbers and oldest first for dates. Descending means Z to A, 9, 4, 1 and newest first", p + [box(16, 390, 608, 70, AMBER, rx=10), text(320, 420, "An old date is a small value,", size=20), text(320, 446, "so ascending starts with the oldest date.", size=20)])

    # 3. Two fields
    write("sort-by-two-fields", "A table sorted by Species first: Cat, Cat, Dog, Dog, Dog. Inside each species, the names are in order: Misty, Smudge, then Biscuit, Bruno, Rolo", [
        text(320, 38, "Two fields decide the order", size=26, bold=True), *grid(110, 100, [180, 180], [["Species", "Name"], ["Cat", "Misty"], ["Cat", "Smudge"], ["Dog", "Biscuit"], ["Dog", "Bruno"], ["Dog", "Rolo"]], 46, 23, fills={1: AMBER[0], 2: AMBER[0], 3: BLUE[0], 4: BLUE[0], 5: BLUE[0]}),
        text(200, 84, "main", size=21, bold=True, fill=AC), text(380, 84, "second", size=21, bold=True, fill=AC), text(484, 186, "the cats, A to Z", size=20, anchor="start"), text(484, 304, "the dogs, A to Z", size=20, anchor="start"),
        box(16, 392, 608, 70, GREEN, rx=10), text(320, 420, "Three records say Dog.", size=20), text(320, 447, "Then the second field, Name, decides.", size=21, bold=True)])

    # 4. The second field first
    write("second-field-first", "You want Species first, then Age. Step one: sort the second field, Age. Step two: sort the main field, Species. The cats are now 2 and 9, and the dogs are 4 and 7", [
        text(320, 38, "Goal: by Species, then by Age", size=26, bold=True), text(16, 86, "Step 1: sort Age", size=22, anchor="start", bold=True), text(348, 86, "Step 2: sort Species", size=22, anchor="start", bold=True),
        *grid(16, 100, [140, 120], [["Species", "Age"], ["Cat", "2"], ["Dog", "4"], ["Dog", "7"], ["Cat", "9"]], 46, 23, fills={(r, 1): GREEN[0] for r in range(1, 5)}, right=(1,)), arrow("M284 216H338", color=AC),
        *grid(348, 100, [140, 120], [["Species", "Age"], ["Cat", "2"], ["Cat", "9"], ["Dog", "4"], ["Dog", "7"]], 46, 23, fills={1: AMBER[0], 2: AMBER[0], 3: BLUE[0], 4: BLUE[0]}, right=(1,)),
        box(16, 354, 608, 106, AMBER, rx=10), text(320, 390, "The last sort is the main one.", size=23, bold=True), text(320, 420, "Access keeps the order of Age", size=20), text(320, 446, "inside each species.", size=20)])

    # 5. Find
    write("find-goes-to-a-record", "The Find box has Find What: Hazel. Access goes to record 4, Hazel. The records Rolo, Clover, Smudge and Bruno are still there", [
        text(320, 38, "Find takes you there", size=26, bold=True), rect(16, 70, 270, 172, "#ffffff", AC, 3, 8), f'<path d="M16 108v-30a8 8 0 0 1 8-8h254a8 8 0 0 1 8 8v30z" fill="{AC}"/>', text(32, 96, "Find", size=20, anchor="start", fill="#ffffff", bold=True),
        text(32, 142, "Find What:", size=20, anchor="start"), rect(140, 118, 130, 36, "#ffffff", "#64748b", 2), text(150, 143, "Hazel", size=21, anchor="start"), box(140, 180, 130, 44, ("#f1f5f9", LINE), rx=6, sw=2), text(205, 208, "Find Next", size=20, bold=True), arrow("M292 262H336", color=AC),
        *grid(348, 70, [46, 226], [["", "Name"], ["", "Rolo"], ["", "Clover"], ["", "Smudge"], ["", "Hazel"], ["", "Bruno"]], 46, 22, fills={4: "#ffe98a"}), f'<path d="M362 268l16 9l-16 9z" fill="{AC}"/>',
        box(16, 376, 608, 84, GREEN, rx=10), text(320, 410, "All the other records are still there.", size=22, bold=True), text(320, 441, "Now you can read or change the record of Hazel.", size=20)])

    # 6. Whole Field or Any Part of Field
    p = [text(320, 38, "You look for: pig", size=26, bold=True), text(170, 88, "Whole Field", size=23, bold=True), text(476, 88, "Any Part of Field", size=23, bold=True)]
    for x, hits in ((32, (False, True)), (338, (True, True))):
        for i, (w, on) in enumerate(zip(("Guinea pig", "Pig"), hits)):
            y = 104 + i * 86
            p += [box(x, y, 270, 72, GREEN if on else RED, rx=10), text(x + 20, y + 45, w, size=24, anchor="start", bold=True), (good if on else cross)(x + 236, y + 36, 1.3)]
    write("whole-field-or-any-part", "You look for the word pig. With Whole Field, Access finds Pig but not Guinea pig. With Any Part of Field, it finds both", p + [
        box(32, 292, 270, 88, BLUE, rx=10), text(167, 328, "Everything in the", size=20), text(167, 356, "field must match.", size=20), box(338, 292, 270, 88, BLUE, rx=10), text(473, 328, "The word can be", size=20), text(473, 356, "anywhere in the field.", size=20),
        text(320, 430, "Nothing found? Try Any Part of Field.", size=23, bold=True)])

    # 7. A filter hides
    write("filter-hides-records", "A table has the records Biscuit, Misty, Pepper and Rolo. With a filter for Dog, only Biscuit and Rolo show. Misty and Pepper are hidden, but they are still in the table", [
        text(320, 38, "A filter hides, it does not delete", size=26, bold=True), text(16, 84, "All 4 records", size=21, anchor="start", bold=True), *grid(16, 98, [130, 110], [["Name", "Species"], ["Biscuit", "Dog"], ["Misty", "Cat"], ["Pepper", "Rabbit"], ["Rolo", "Dog"]], 46, 22, fills={1: GREEN[0], 4: GREEN[0]}),
        funnel(312, 176, 1.8), text(312, 236, "Species", size=20), text(312, 262, "= Dog", size=20, bold=True), text(384, 84, "You see 2 records", size=21, anchor="start", bold=True), *grid(384, 98, [130, 110], [["Name", "Species"], ["Biscuit", "Dog"], ["Rolo", "Dog"]], 46, 22, fills={1: GREEN[0], 2: GREEN[0]}),
        '<rect x="384" y="250" width="240" height="78" rx="8" fill="#f1f5f9" stroke="#64748b" stroke-width="2.5" stroke-dasharray="8 6"/>', text(504, 282, "Hidden:", size=20, bold=True), text(504, 311, "Misty and Pepper", size=20),
        box(16, 360, 608, 100, BLUE, rx=10), text(320, 398, "Take the filter away, and all 4 come back.", size=22, bold=True), text(320, 434, "Access shows the word Filtered under the table.", size=20)])

    # 8. Filter by selection
    p = [text(320, 38, "Filter by selection", size=26, bold=True)]
    for i, (a, b) in enumerate((("Click a value in the table", "For example, Dog."), ("Click Selection on the Home tab", "A short menu opens."), ("Choose Equals \u201cDog\u201d", "Only the dogs show."))):
        y = 62 + i * 96
        p += [box(16, y, 608, 82, ("#ffffff", AC if i % 2 else BLUE[1]), rx=10), f'<circle cx="60" cy="{y + 41}" r="25" fill="{AC}"/>', text(60, y + 50, str(i + 1), size=26, fill="#ffffff", bold=True), text(104, y + 35, a, size=22, anchor="start", bold=True), text(104, y + 64, b, size=20, anchor="start")]
    write("filter-by-selection-steps", "Three steps. One: click a value in the table, such as Dog. Two: click Selection on the Home tab. Three: choose Equals Dog. The choice Does Not Equal Dog shows all the other animals", p + [
        box(16, 358, 608, 102, AMBER, rx=10), text(320, 394, "Does Not Equal \u201cDog\u201d", size=22, bold=True), text(320, 428, "shows every animal that is not a dog.", size=20)])

    # 9. The filter list
    rows = [("(Select All)", False), ("Cat", True), ("Dog", False), ("Guinea pig", False), ("Rabbit", True)]
    p = [text(320, 38, "Tick what you want to see", size=26, bold=True), *grid(24, 70, [270], [["Species"]], 46, 23), funnel(268, 94, 0.8), rect(24, 116, 270, 226, "#ffffff", "#64748b", 2.5)]
    for i, (w, on) in enumerate(rows):
        p += [*tick(50, 142 + i * 43, on), text(74, 149 + i * 43, w, size=22, anchor="start")]
    write("filter-list-ticks", "The filter list of Species has tick boxes. Cat and Rabbit are ticked. Dog and Guinea pig are not. The table shows only Misty, Pepper, Clover and Smudge", p + [
        arrow("M302 206H350", color=AC), *grid(362, 70, [136, 126], [["Name", "Species"], ["Misty", "Cat"], ["Pepper", "Rabbit"], ["Clover", "Rabbit"], ["Smudge", "Cat"]], 46, 22, fills={r: GREEN[0] for r in range(1, 5)}),
        text(493, 334, "cats and rabbits", size=20, bold=True), box(16, 366, 608, 92, BLUE, rx=10), text(320, 402, "First click (Select All) to take away all the ticks.", size=21, bold=True), text(320, 434, "Then tick the values that you want, and click OK.", size=20)])

    # 10. Two filters
    p = [text(320, 38, "Two filters: both must match", size=26, bold=True), box(16, 60, 296, 58, BLUE, rx=8), text(164, 97, "Species = Dog", size=22, bold=True), box(328, 60, 296, 58, AMBER, rx=8), text(476, 97, "Adopted = No", size=22, bold=True)]
    for i, (n, sp, ad, on) in enumerate((("Biscuit", "Dog", "No", True), ("Bruno", "Dog", "Yes", False), ("Pepper", "Rabbit", "No", False), ("Misty", "Cat", "Yes", False))):
        y = 134 + i * 62
        p += [box(16, y, 608, 52, GREEN if on else ("#f8fafc", "#94a3b8"), rx=8), text(32, y + 35, n, size=22, anchor="start", bold=True), text(166, y + 35, sp, size=21, anchor="start"), (good if sp == "Dog" else cross)(260, y + 26, 0.9), text(306, y + 35, ad, size=21, anchor="start"), (good if ad == "No" else cross)(370, y + 26, 0.9), text(506, y + 35, "You see it" if on else "Hidden", size=21, bold=on)]
    write("two-filters-both-match", "Two filters: Species is Dog, and Adopted is No. Biscuit is a dog and is not adopted, so you see the record. Bruno, Pepper and Misty miss one or both, so they are hidden", p + [text(320, 422, "One match is not enough.", size=22, bold=True), text(320, 454, "The more filters, the fewer records you see.", size=20)])

    # 11. Toggle or clear
    write("toggle-or-clear", "Toggle Filter switches the filters off and on again. Access remembers them. Clear All Filters takes them away for good, and you must make them again", [
        text(320, 38, "Switch off, or take away?", size=26, bold=True), box(16, 64, 296, 292, BLUE, rx=12), text(164, 104, "Toggle Filter", size=24, bold=True), funnel(90, 178, 1.7), arrow("M128 168H196", color=BLUE[1]), arrow("M196 192H128", color=BLUE[1]), funnel(236, 178, 1.7, "#94a3b8"), text(90, 236, "on", size=21, bold=True), text(236, 236, "off", size=21, bold=True), text(164, 286, "Access remembers", size=20), text(164, 314, "the filters.", size=20),
        box(328, 64, 296, 292, AMBER, rx=12), text(476, 104, "Clear All Filters", size=24, bold=True), funnel(402, 178, 1.7), arrow("M440 180H508", color=AMBER[1]), cross(548, 178, 1.8), text(402, 236, "on", size=21, bold=True), text(548, 236, "gone", size=21, bold=True), text(476, 286, "The filters are gone.", size=20), text(476, 314, "You must make them again.", size=20),
        box(16, 380, 608, 80, GREEN, rx=10), text(320, 414, "In both cases, no record is lost.", size=22, bold=True), text(320, 443, "All the records are in the table.", size=20)])

    # 12. Which tool
    p = [text(320, 38, "Which tool do you need?", size=26, bold=True)]
    for i, (q, a, col) in enumerate((("Who is the oldest?", "Sort", BLUE), ("Where is the record of Hazel?", "Find", AMBER), ("Which animals are cats?", "Filter", GREEN), ("Which dogs are not adopted?", "Two filters", GREEN))):
        y = 64 + i * 88
        p += [box(16, y, 366, 74, ("#ffffff", LINE), rx=10), text(34, y + 45, q, size=21, anchor="start"), arrow(f"M390 {y + 37}H434", color=AC), box(444, y, 180, 74, col, rx=10), text(534, y + 46, a, size=23, bold=True)]
    write("sort-find-or-filter", "Who is the oldest? Use a sort. Where is the record of Hazel? Use Find. Which animals are cats? Use a filter. Which dogs are not adopted? Use two filters", p + [text(320, 444, "Order: sort. One record: find. A group: filter.", size=22, bold=True)])


def qgrid(x, y, first, w, cols, rh=42, size=20, fills=None):
    """The design grid of a query. cols: one dictionary for each field, with Field, Sort, Show, Criteria and or. first: the width of the row names. w: the width of one field, or a list."""
    names = ["Field", "Sort", "Show", "Criteria", "or"]
    names = [n for n in names if any(n in c for c in cols)]
    ws = w if isinstance(w, list) else [w] * len(cols)
    out = [part for r, n in enumerate(names) for part in grid(x, y + r * rh, [first], [[n + ":"]], rh, size, fills={0: "#e2e8f0"})]
    for k, c in enumerate(cols):
        cx = x + first + sum(ws[:k])
        for r, n in enumerate(names):
            v = c.get(n, "")
            out += grid(cx, y + r * rh, [ws[k]], [["" if n == "Show" else v]], rh, size, head=False, fills={0: (fills or {}).get((n, k), "#ffffff")})
            if n == "Show":
                out += tick(cx + ws[k] / 2, y + r * rh + rh / 2, v != "No")
    return out


def section_5():
    # Course page picture
    write("section-5-your-first-queries", "A question goes into a query, Which animals are dogs? The design grid has the criteria Dog under Species, and the result shows Biscuit, Rolo and Bruno", [
        rect(20, 24, 440, 292, "#ffffff", LINE, 3, 10), f'<path d="M20 60V34a10 10 0 0 1 10-10h420a10 10 0 0 1 10 10v26z" fill="{AC}"/>', text(38, 49, "Which animals are dogs?", size=20, anchor="start", fill="#ffffff", bold=True),
        *qgrid(36, 74, 92, [130, 110], [{"Field": "Name", "Criteria": ""}, {"Field": "Species", "Criteria": "\u201cDog\u201d"}], 36, 19, {("Criteria", 1): AMBER[0]}), arrow("M202 154V178", color=AC),
        *grid(92, 186, [130, 110], [["Name", "Species"], ["Biscuit", "Dog"], ["Rolo", "Dog"], ["Bruno", "Dog"]], 31, 19, fills={1: GREEN[0], 2: GREEN[0], 3: GREEN[0]}), text(408, 260, "?", size=110, bold=True, fill=AC)], h=340, w=480)

    # 1. Table, question, answer
    write("table-question-result", "The table Animals has five records. The query asks: Which animals are dogs? The result has two records, Biscuit and Rolo. The table does not change", [
        text(320, 38, "A query asks the data a question", size=26, bold=True), text(124, 84, "The table", size=21, bold=True), *grid(16, 98, [112, 104], [["Name", "Species"], ["Biscuit", "Dog"], ["Misty", "Cat"], ["Pepper", "Rabbit"], ["Rolo", "Dog"], ["Smudge", "Cat"]], 42, 20, fills={1: GREEN[0], 4: GREEN[0]}),
        arrow("M238 200H262", color=AC), box(268, 140, 124, 122, AMBER, rx=12), text(330, 180, "Which", size=20, bold=True), text(330, 208, "animals", size=20, bold=True), text(330, 236, "are dogs?", size=20, bold=True), arrow("M398 200H420", color=AC),
        text(526, 120, "The result", size=21, bold=True), *grid(424, 134, [104, 92], [["Name", "Species"], ["Biscuit", "Dog"], ["Rolo", "Dog"]], 42, 20, fills={1: GREEN[0], 2: GREEN[0]}),
        box(16, 376, 608, 84, BLUE, rx=10), text(320, 410, "The table keeps all its records.", size=22, bold=True), text(320, 441, "The query only shows the ones that you ask for.", size=20)])

    # 2. Three parts of a question
    p = [text(320, 38, "Turn your question into a query", size=26, bold=True), box(16, 60, 608, 62, AMBER, rx=10), text(320, 99, "\u201cWhat are the names and ages of the dogs?\u201d", size=22, bold=True)]
    for i, (a, b, c) in enumerate((("1", "Which table?", "Animals"), ("2", "Which fields?", "AnimalName and Age"), ("3", "Which records?", "Species is Dog"))):
        y = 142 + i * 88
        p += [box(16, y, 608, 74, ("#ffffff", AC), rx=10), f'<circle cx="58" cy="{y + 37}" r="24" fill="{AC}"/>', text(58, y + 46, a, size=25, fill="#ffffff", bold=True), text(100, y + 45, b, size=22, anchor="start", bold=True), text(600, y + 45, c, size=22, anchor="end")]
    write("three-parts-of-a-question", "The question, What are the names and ages of the dogs, has three parts. Which table? Animals. Which fields? AnimalName and Age. Which records? Those where Species is Dog", p + [text(320, 438, "Table, fields, records: that is every query.", size=22, bold=True)])

    # 3. From the field list to the grid
    write("fields-go-in-the-grid", "At the top is the list of fields of the table Animals: AnimalID, AnimalName, Species and Age. Arrows go from AnimalName and Age down to the design grid, where each one has its own column", [
        text(320, 38, "Double-click a field to add it", size=26, bold=True), rect(200, 60, 240, 38, AC, AC, 2, 0), text(320, 86, "Animals", size=21, fill="#ffffff", bold=True),
        *grid(200, 98, [240], [["AnimalID"], ["AnimalName"], ["Species"], ["Age"]], 36, 20, head=False, fills={1: GREEN[0], 3: BLUE[0]}), arrow("M196 152C120 160 150 230 196 268", color=GREEN[1]), arrow("M444 224C520 226 520 240 494 268", color=BLUE[1]),
        *qgrid(40, 278, 120, 215, [{"Field": "AnimalName", "Show": "Yes"}, {"Field": "Age", "Show": "Yes"}], 44, 21, {("Field", 0): GREEN[0], ("Field", 1): BLUE[0]}),
        box(16, 384, 608, 76, AMBER, rx=10), text(320, 416, "Each column of the grid holds one field.", size=22, bold=True), text(320, 446, "Leave out the fields that you do not need.", size=20)])

    # 4. Run
    write("run-shows-the-result", "In Design View, the grid has the fields AnimalName and Age. Click Run, and Datasheet View shows the result: Biscuit 4, Misty 2 and Pepper 1. Click Design View to go back", [
        text(320, 38, "Run: ask the question", size=26, bold=True), text(150, 88, "Design View", size=22, bold=True), *qgrid(16, 102, 72, [128, 74], [{"Field": "AnimalName", "Show": "Yes"}, {"Field": "Age", "Show": "Yes"}], 48, 18),
        box(306, 118, 86, 64, GREEN, rx=10), text(349, 159, "! Run", size=22, bold=True), arrow("M396 150H424", color=GREEN[1]), text(528, 88, "Datasheet View", size=22, bold=True), *grid(428, 102, [138, 62], [["AnimalName", "Age"], ["Biscuit", "4"], ["Misty", "2"], ["Pepper", "1"]], 46, 19, right=(1,)),
        arrow("M424 266H226", color=BLUE[1]), text(320, 254, "Design View", size=20, bold=True), box(16, 318, 608, 142, BLUE, rx=10), text(320, 356, "Is the result not what you want?", size=22, bold=True), text(320, 390, "Go back to Design View, change the grid,", size=20), text(320, 418, "and click Run again.", size=20), text(320, 446, "The table is safe.", size=20)])

    # 5. Criteria
    write("criteria-choose-the-records", "The word Dog is in the Criteria row, under the field Species. Biscuit and Rolo pass the test. Misty is a cat and Pepper is a rabbit, so they are not in the result", [
        text(320, 38, "Criteria choose the records", size=26, bold=True), *qgrid(70, 60, 120, 190, [{"Field": "AnimalName", "Criteria": ""}, {"Field": "Species", "Criteria": "\u201cDog\u201d"}], 46, 22, {("Criteria", 1): "#ffe98a"}),
        *[x for i, (n, sp) in enumerate((("Biscuit", "Dog"), ("Misty", "Cat"), ("Pepper", "Rabbit"), ("Rolo", "Dog"))) for x in (box(70, 170 + i * 56, 500, 48, GREEN if sp == "Dog" else ("#f8fafc", "#94a3b8"), rx=8), text(90, 201 + i * 56, n, size=21, anchor="start", bold=True), text(210, 201 + i * 56, sp, size=21, anchor="start"), (good if sp == "Dog" else cross)(330, 194 + i * 56), text(372, 201 + i * 56, "in the result" if sp == "Dog" else "left out", size=20, anchor="start"))],
        text(320, 430, "Type the criteria under the field that you test.", size=22, bold=True), text(320, 460, "Here, that field is Species.", size=20)])

    # 6. Quotation marks
    p = [text(320, 38, "Quotation marks or not?", size=26, bold=True)]
    for i, (a, b, c, col) in enumerate((("Text", "\u201cDog\u201d", "with quotation marks", BLUE), ("Number", "4", "digits only", GREEN), ("Currency", "25", "digits only, with no $", GREEN))):
        y = 62 + i * 88
        p += [box(16, y, 608, 74, col, rx=10), text(40, y + 46, a, size=23, anchor="start", bold=True), rect(180, y + 13, 150, 48, "#ffffff", "#64748b", 2.5), text(255, y + 46, b, size=24, bold=True), text(356, y + 45, c, size=21, anchor="start")]
    write("quotation-marks-for-text", "Text criteria have quotation marks, such as Dog in quotation marks. Number criteria are digits only, such as 4. Currency criteria are digits only too, such as 25 with no dollar sign", p + [
        box(16, 334, 608, 126, AMBER, rx=10), text(320, 370, "The value must match the whole field.", size=22, bold=True), text(320, 404, "\u201cpig\u201d does not find Guinea pig.", size=20), text(320, 434, "\u201cguinea pig\u201d does. Capital letters do not matter.", size=20)])

    # 7. Four signs
    p = [text(320, 38, "Which ages does it find?", size=26, bold=True)]
    for i, (a, b, on) in enumerate(((">5", "more than 5", (6, 7)), (">=5", "5 or more", (5, 6, 7)), ("<5", "less than 5", (3, 4)), ("<=5", "5 or less", (3, 4, 5)))):
        y = 60 + i * 80
        p += [box(16, y, 96, 64, AMBER, rx=8), text(64, y + 42, a, size=26, bold=True), text(128, y + 40, b, size=21, anchor="start")]
        for k, n in enumerate((3, 4, 5, 6, 7)):
            p += [box(272 + k * 72, y + 4, 62, 56, GREEN if n in on else ("#f8fafc", "#94a3b8"), rx=8), text(303 + k * 72, y + 41, str(n), size=24, bold=n in on)]
    write("four-comparison-signs", "The ages 3, 4, 5, 6 and 7. More than 5 finds 6 and 7. More than or equal to 5 finds 5, 6 and 7. Less than 5 finds 3 and 4. Less than or equal to 5 finds 3, 4 and 5", p + [
        box(16, 386, 608, 74, BLUE, rx=10), text(320, 417, "Look at the number 5.", size=22, bold=True), text(320, 447, "The = sign decides if 5 itself is in the result.", size=20)])

    # 8. Not equal to
    write("not-equal-to", "The criteria are not equal to Dog. Misty the cat, Pepper the rabbit and Hazel the guinea pig are in the result. Biscuit and Rolo are dogs, so they are left out", [
        text(320, 38, "<> means: not equal to", size=26, bold=True), box(170, 58, 300, 64, AMBER, rx=10), text(320, 99, "<>\u201cDog\u201d", size=28, bold=True),
        *[x for i, (n, sp) in enumerate((("Misty", "Cat"), ("Pepper", "Rabbit"), ("Hazel", "Guinea pig"), ("Biscuit", "Dog"), ("Rolo", "Dog"))) for x in (box(90, 138 + i * 48, 460, 42, GREEN if sp != "Dog" else ("#f8fafc", "#94a3b8"), rx=8), text(110, 166 + i * 48, n, size=21, anchor="start", bold=True), text(240, 166 + i * 48, sp, size=21, anchor="start"), (good if sp != "Dog" else cross)(500, 159 + i * 48, 0.9))],
        text(320, 418, "It finds everything but the value that you type.", size=22, bold=True), text(320, 450, "It works with numbers too: <>4 finds every age but 4.", size=20)])

    # 9. Sort from the left
    write("sort-from-the-left", "The grid has Species on the left and Age on the right, both ascending. The result is in order of Species first: Cat 2, Cat 9, Dog 4, Dog 5, Dog 7. Inside each species, the youngest is first", [
        text(320, 38, "The field on the left sorts first", size=26, bold=True), *qgrid(60, 58, 100, 210, [{"Field": "Species", "Sort": "Ascending"}, {"Field": "Age", "Sort": "Ascending"}], 44, 21, {("Sort", 0): AMBER[0], ("Sort", 1): BLUE[0]}),
        text(265, 172, "main", size=21, bold=True, fill=AC), text(475, 172, "second", size=21, bold=True, fill=AC), *grid(160, 186, [210, 210], [["Species", "Age"], ["Cat", "2"], ["Cat", "9"], ["Dog", "4"], ["Dog", "5"], ["Dog", "7"]], 33, 20, fills={1: AMBER[0], 2: AMBER[0], 3: BLUE[0], 4: BLUE[0], 5: BLUE[0]}),
        box(16, 400, 608, 62, GREEN, rx=10), text(320, 438, "Wrong order? Move the main field to the left.", size=22, bold=True)])

    # 10. Hide a field
    write("hide-a-field", "Species has the criteria Dog, but its Show box is empty. The result shows only the names and ages of the dogs. The field Species still chooses the records", [
        text(320, 38, "Use a field, but do not show it", size=26, bold=True), *qgrid(16, 60, 108, [180, 160, 160], [{"Field": "AnimalName", "Show": "Yes", "Criteria": ""}, {"Field": "Age", "Show": "Yes", "Criteria": ""}, {"Field": "Species", "Show": "No", "Criteria": "\u201cDog\u201d"}], 44, 20, {("Show", 2): "#ffe98a", ("Criteria", 2): "#ffe98a"}),
        arrow("M200 198V226", color=AC), *grid(60, 234, [160, 90], [["AnimalName", "Age"], ["Biscuit", "4"], ["Rolo", "7"], ["Bruno", "5"]], 38, 20, fills={1: GREEN[0], 2: GREEN[0], 3: GREEN[0]}, right=(1,)),
        box(340, 234, 284, 152, BLUE, rx=10), text(482, 270, "All of them are dogs.", size=21, bold=True), text(482, 304, "The word Dog on every", size=20), text(482, 330, "row would tell you", size=20), text(482, 356, "nothing new.", size=20),
        text(320, 424, "No tick: the field is hidden,", size=22, bold=True), text(320, 454, "but its criteria and its sort still work.", size=20)])

    # 11. A saved query keeps the question
    write("a-query-keeps-the-question", "The saved query Dogs keeps the question: Species is Dog. On Monday the table has 3 dogs, and the result has 3 records. On Friday the table has 4 dogs, and the same query gives 4 records", [
        text(320, 38, "Save the question, not the answer", size=26, bold=True), box(170, 60, 300, 90, AMBER, rx=12), text(320, 95, "Query: Dogs", size=24, bold=True), text(320, 130, "Species is \u201cDog\u201d", size=21), arrow("M240 156L170 198", color=AC), arrow("M400 156L470 198", color=AC),
        box(16, 206, 296, 170, BLUE, rx=12), text(164, 242, "Monday", size=23, bold=True), text(164, 278, "3 dogs in the table", size=20), text(164, 322, "Biscuit, Rolo, Bruno", size=20), text(164, 356, "3 records", size=22, bold=True),
        box(328, 206, 296, 170, GREEN, rx=12), text(476, 242, "Friday", size=23, bold=True), text(476, 278, "4 dogs in the table", size=20), text(476, 322, "+ Juno, a new dog", size=20), text(476, 356, "4 records", size=22, bold=True),
        text(320, 418, "You do not change the query.", size=22, bold=True), text(320, 450, "Run it again to get the new answer.", size=20)])

    # 12. A change in the result changes the table
    write("result-and-table-share-the-data", "In the result of a query, the age of Rolo changes from 7 to 8. The same record in the table Animals changes to 8 too, because there is only one copy of the data", [
        text(320, 38, "There is only one copy of the data", size=26, bold=True), text(140, 86, "Result of the query", size=21, bold=True), *grid(16, 100, [150, 100], [["Name", "Age"], ["Biscuit", "4"], ["Rolo", "8"], ["Bruno", "5"]], 46, 22, fills={(2, 1): "#ffe98a"}, right=(1,)), arrow("M274 214H352", color=AC),
        text(490, 86, "The table Animals", size=21, bold=True), *grid(360, 100, [150, 110], [["Name", "Age"], ["Biscuit", "4"], ["Misty", "2"], ["Rolo", "8"], ["Smudge", "9"]], 46, 22, fills={(3, 1): "#ffe98a"}, right=(1,)), text(312, 200, "saved", size=20, bold=True),
        box(16, 352, 608, 108, AMBER, rx=10), text(320, 388, "Be careful when you type in a result.", size=22, bold=True), text(320, 420, "You change the real data in the table,", size=20), text(320, 446, "not a copy of it.", size=20)])

    # 13. From words to criteria
    p = [text(320, 38, "From words to criteria", size=26, bold=True)]
    for i, (a, f, b) in enumerate((("the cats", "Species", "\u201cCat\u201d"), ("not a dog", "Species", "<>\u201cDog\u201d"), ("older than 5", "Age", ">5"), ("at least 5", "Age", ">=5"), ("under $50", "Fee", "<50"), ("$50 or less", "Fee", "<=50"))):
        y = 60 + i * 60
        p += [box(16, y, 240, 50, ("#ffffff", LINE), rx=8), text(34, y + 33, a, size=22, anchor="start"), arrow(f"M264 {y + 25}H300", color=AC), box(310, y, 144, 50, BLUE, rx=8), text(382, y + 33, f, size=21), box(464, y, 160, 50, AMBER, rx=8), text(544, y + 34, b, size=24, bold=True)]
    write("from-words-to-criteria", "The cats: Species, Cat. Not a dog: Species, not equal to Dog. Older than 5: Age, more than 5. At least 5: Age, more than or equal to 5. Under 50 dollars: Fee, less than 50. 50 dollars or less: Fee, less than or equal to 50", p + [text(320, 448, "First choose the field. Then type the criteria.", size=22, bold=True)])


def verdicts(x, y, w, rows, h=44, cols=(16, 150), end=None, size=21):
    """Lines with a name, more words, and a tick (in the result) or a cross (left out). rows: (True or False, word, word, ...). cols: where each word starts. end: where the mark is."""
    return [p for i, (on, *words) in enumerate(rows) for p in (
        box(x, y + i * (h + 6), w, h, GREEN if on else ("#f8fafc", "#94a3b8"), rx=8), *[text(x + c, y + i * (h + 6) + h / 2 + 7, s, size=size, anchor="start", bold=k == 0) for k, (c, s) in enumerate(zip(cols, words))],
        (good if on else cross)(x + (end or w - 32), y + i * (h + 6) + h / 2, 0.9))]


def section_6():
    HOT = "#ffe98a"
    # Course page picture
    write("section-6-better-questions", "A query with two rules. The design grid has Cat under Species and No under Adopted, in the same row. Smudge and Dusty pass both rules", [
        rect(20, 24, 440, 292, "#ffffff", LINE, 3, 10), f'<path d="M20 60V34a10 10 0 0 1 10-10h420a10 10 0 0 1 10 10v26z" fill="{AC}"/>', text(38, 49, "Which cats still need a home?", size=20, anchor="start", fill="#ffffff", bold=True),
        *qgrid(36, 74, 92, [150, 150], [{"Field": "Species", "Criteria": "\u201cCat\u201d", "or": ""}, {"Field": "Adopted", "Criteria": "No", "or": ""}], 34, 19, {("Criteria", 0): AMBER[0], ("Criteria", 1): AMBER[0]}), arrow("M240 180V202", color=AC),
        *verdicts(60, 208, 360, [(True, "Smudge", "Cat, no home yet"), (True, "Dusty", "Cat, no home yet")], h=40, size=19, cols=(16, 120))], h=340, w=480)

    # 1. AND
    write("and-both-must-be-true", "The rules Dog and less than 5 are in the same Criteria row. Biscuit is a dog of 4, so he passes both. Rolo is a dog of 7 and Misty is a cat of 2. They pass only one rule, so they are left out", [
        text(320, 38, "AND: both rules must be true", size=26, bold=True), *qgrid(70, 58, 120, 190, [{"Field": "Species", "Criteria": "\u201cDog\u201d"}, {"Field": "Age", "Criteria": "<5"}], 46, 22, {("Criteria", 0): HOT, ("Criteria", 1): HOT}),
        text(320, 184, "Same row: Dog AND less than 5", size=21, bold=True, fill=AC),
        *verdicts(40, 202, 560, [(True, "Biscuit", "Dog, 4", "passes both"), (False, "Rolo", "Dog, 7", "too old"), (False, "Misty", "Cat, 2", "not a dog"), (False, "Smudge", "Cat, 9", "passes no rule")], cols=(16, 140, 300)),
        text(320, 434, "One rule is not enough.", size=22, bold=True), text(320, 462, "A record must pass every rule in the row.", size=20)])

    # 2. Two rules for one field
    p = [text(320, 38, "Two rules for one field", size=26, bold=True), box(120, 58, 400, 62, AMBER, rx=10), text(320, 98, "Age:  >=2 And <=5", size=26, bold=True)]
    for j, (lab, on) in enumerate(((">=2", (2, 3, 4, 5, 6, 7)), ("<=5", (1, 2, 3, 4, 5)), ("both", (2, 3, 4, 5)))):
        y = 144 + j * 78
        p += [text(24, y + 38, lab, size=24, anchor="start", bold=True)]
        for k, n in enumerate(range(1, 8)):
            p += [box(112 + k * 72, y, 62, 56, (GREEN if j == 2 else BLUE) if n in on else ("#f8fafc", "#94a3b8"), rx=8), text(143 + k * 72, y + 37, str(n), size=24, bold=n in on)]
    write("two-rules-in-one-box", "The ages 1 to 7. The rule 2 or more finds 2 to 7. The rule 5 or less finds 1 to 5. Joined with And, they find only 2, 3, 4 and 5", p + [
        text(320, 408, "Type the word And between the two rules.", size=22, bold=True), text(320, 442, "Only the ages that pass both are in the result.", size=20)])

    # 3. OR
    write("or-one-is-enough", "Cat is in the Criteria row and Rabbit is in the or row, both under Species. Misty the cat and Pepper the rabbit are in the result. Biscuit and Rolo are dogs, so they are left out", [
        text(320, 38, "OR: one rule is enough", size=26, bold=True), *qgrid(70, 58, 120, 190, [{"Field": "AnimalName", "Criteria": "", "or": ""}, {"Field": "Species", "Criteria": "\u201cCat\u201d", "or": "\u201cRabbit\u201d"}], 44, 22, {("Criteria", 1): HOT, ("or", 1): BLUE[0]}),
        *verdicts(40, 206, 560, [(True, "Misty", "Cat", "passes the first row"), (True, "Pepper", "Rabbit", "passes the or row"), (False, "Biscuit", "Dog", "passes no row"), (False, "Rolo", "Dog", "passes no row")], cols=(16, 140, 260)),
        text(320, 438, "In words you say \u201cthe cats and the rabbits\u201d.", size=21, bold=True), text(320, 464, "In a query, that is OR.", size=20)])

    # 4. Repeat the rule in the or row
    write("repeat-the-rule", "Two design grids. On the left, less than 5 is only in the row with Dog, so the or row finds cats of any age, and Smudge of 9 is in the result. On the right, less than 5 is in both rows, so only young dogs and young cats are in the result", [
        text(320, 38, "Dogs or cats, younger than 5", size=26, bold=True),
        text(156, 82, "Wrong", size=22, bold=True, fill=RED[1]), *qgrid(8, 96, 88, [106, 98], [{"Field": "Species", "Criteria": "\u201cDog\u201d", "or": "\u201cCat\u201d"}, {"Field": "Age", "Criteria": "<5", "or": ""}], 46, 20, {("or", 1): RED[0], ("Criteria", 1): GREEN[0]}),
        text(484, 82, "Right", size=22, bold=True, fill=GREEN[1]), *qgrid(336, 96, 88, [106, 98], [{"Field": "Species", "Criteria": "\u201cDog\u201d", "or": "\u201cCat\u201d"}, {"Field": "Age", "Criteria": "<5", "or": "<5"}], 46, 20, {("or", 1): GREEN[0], ("Criteria", 1): GREEN[0]}),
        box(8, 254, 292, 118, RED, rx=10), text(154, 290, "The or row says: cats.", size=20, bold=True), text(154, 322, "So Smudge is in the", size=20), text(154, 350, "result, and he is 9.", size=20),
        box(336, 254, 292, 118, GREEN, rx=10), text(482, 290, "Both rows test the age.", size=20, bold=True), text(482, 322, "Smudge is left out.", size=20), text(482, 350, "Misty, who is 2, stays.", size=20),
        text(320, 418, "Each row works on its own.", size=22, bold=True), text(320, 450, "Repeat every rule that both rows need.", size=20)])

    # 5. Not
    write("not-finds-the-others", "The criteria are Not Dog. Misty the cat, Pepper the rabbit and Hazel the guinea pig are in the result. Biscuit and Rolo are dogs, so they are left out", [
        text(320, 38, "Not turns the rule round", size=26, bold=True), box(170, 58, 300, 62, AMBER, rx=10), text(320, 98, "Not \u201cDog\u201d", size=28, bold=True),
        *verdicts(90, 138, 460, [(True, "Misty", "Cat"), (True, "Pepper", "Rabbit"), (True, "Hazel", "Guinea pig"), (False, "Biscuit", "Dog"), (False, "Rolo", "Dog")]),
        text(320, 420, "Not \u201cDog\u201d and <>\u201cDog\u201d find the same records.", size=22, bold=True), text(320, 452, "You can put Not before other rules too.", size=20)])

    # 6. Not skips empty fields
    write("not-skips-empty-fields", "Four animals and their carers. Ana cares for Biscuit, Ben for Misty, and Pepper has no carer. Not Ana finds only Misty. Is Null finds only Pepper, because the field Carer is empty", [
        text(320, 38, "Who does Ana not look after?", size=26, bold=True), *grid(20, 60, [130, 110], [["Name", "Carer"], ["Biscuit", "Ana"], ["Misty", "Ben"], ["Pepper", ""], ["Bruno", "Cara"]], 46, 21, fills={(3, 1): HOT}), text(205, 229, "(empty)", size=19, fill="#475569"),
        box(284, 60, 340, 106, BLUE, rx=10), text(454, 100, "Not \u201cAna\u201d", size=25, bold=True), text(454, 140, "finds Misty and Bruno", size=21), box(284, 184, 340, 106, AMBER, rx=10), text(454, 224, "Is Null", size=25, bold=True), text(454, 264, "finds Pepper", size=21),
        box(20, 318, 604, 142, GREEN, rx=10), text(322, 354, "Do you want all three?", size=22, bold=True), text(322, 390, "Type Not \u201cAna\u201d in the Criteria row", size=21), text(322, 418, "and Is Null in the or row.", size=21), text(322, 448, "Not does not find an empty field.", size=20)])

    # 7. The asterisk
    p = [text(320, 38, "* stands for any number of characters", size=26, bold=True)]
    for i, (a, b, c, col) in enumerate((("B*", "starts with B", "Biscuit, Bruno", AMBER), ("*o", "ends in o", "Rolo, Bruno", BLUE), ("*e*", "has an e in it", "Pepper, Hazel", GREEN))):
        y = 62 + i * 96
        p += [box(16, y, 120, 80, col, rx=10), text(76, y + 51, a, size=30, bold=True), text(156, y + 48, b, size=22, anchor="start"), arrow(f"M330 {y + 40}H372", color=AC), text(390, y + 48, c, size=22, anchor="start", bold=True)]
    write("asterisk-patterns", "B and an asterisk finds names that start with B, such as Biscuit and Bruno. An asterisk and o finds names that end in o, such as Rolo and Bruno. An e between two asterisks finds names with an e in them, such as Pepper and Hazel", p + [
        box(16, 362, 608, 98, ("#f8fafc", "#94a3b8"), rx=10), text(320, 400, "Put the * where the letters are missing.", size=22, bold=True), text(320, 434, "It can also stand for no characters at all.", size=20)])

    # 8. The question mark
    p = [text(320, 38, "? stands for exactly one character", size=26, bold=True)]
    for k, ch in enumerate("R?lo"):
        p += [box(176 + k * 74, 62, 64, 66, AMBER if ch == "?" else BLUE, rx=8), text(208 + k * 74, 106, ch, size=32, bold=True)]
    write("question-mark-one-character", "The pattern is R, question mark, l, o. It finds Rolo and Rilo. It does not find Rollo, which has two letters there, or Rlo, which has no letter there", p + [
        *verdicts(90, 148, 460, [(True, "Rolo", "one letter between R and lo"), (True, "Rilo", "one letter between R and lo"), (False, "Rollo", "two letters there"), (False, "Rlo", "no letter there")], h=46, cols=(16, 110)),
        box(16, 368, 608, 92, GREEN, rx=10), text(320, 404, "Two letters missing? Type ?? for them.", size=22, bold=True), text(320, 438, "??sty finds Misty and Dusty, but not Crusty.", size=20)])

    # 9. Between
    p = [text(320, 38, "Between includes both ends", size=26, bold=True), box(140, 60, 360, 62, AMBER, rx=10), text(320, 100, "Between 2 And 5", size=28, bold=True)]
    for k, n in enumerate(range(1, 8)):
        on = 2 <= n <= 5
        p += [box(44 + k * 80, 150, 70, 70, GREEN if on else ("#f8fafc", "#94a3b8"), rx=8), text(79 + k * 80, 195, str(n), size=28, bold=on)]
    write("between-includes-both-ends", "The ages 1 to 7. Between 2 And 5 finds 2, 3, 4 and 5. The first value, 2, and the last value, 5, are both in the result", p + [
        arrow("M159 268V228", color=AC), arrow("M399 268V228", color=AC), text(159, 294, "first value", size=20, bold=True), text(399, 294, "last value", size=20, bold=True),
        box(16, 322, 608, 138, BLUE, rx=10), text(320, 360, "It is the same as >=2 And <=5.", size=22, bold=True), text(320, 396, "Between is shorter, and easier to read.", size=20), text(320, 430, "It works with numbers, prices and dates.", size=20)])

    # 10. Dates
    write("dates-with-number-signs", "The criteria are Between 1 March 2026 And 31 March 2026, with number signs around each date. Biscuit came on 5 March and Smudge on 31 March, so they are in the result. Bruno came on 28 February and Dusty on 1 April, so they are left out", [
        text(320, 38, "Who arrived in March?", size=26, bold=True), box(40, 58, 560, 62, AMBER, rx=10), text(320, 97, "Between #1-Mar-2026# And #31-Mar-2026#", size=23, bold=True),
        *verdicts(90, 138, 460, [(False, "Bruno", "28-Feb-2026"), (True, "Biscuit", "5-Mar-2026"), (True, "Smudge", "31-Mar-2026"), (False, "Dusty", "1-Apr-2026")], cols=(16, 160)),
        box(16, 354, 608, 106, BLUE, rx=10), text(320, 392, "Put # before and after each date.", size=22, bold=True), text(320, 428, "Type the month in letters: Mar, not 3.", size=20)])

    # 11. Yes/No
    write("yes-no-criteria", "Adopted is a Yes/No field with tick boxes. The criteria Yes find Misty and Clover, who have a tick. The criteria No find Biscuit and Pepper, who have no tick", [
        text(320, 38, "Yes finds the ticks. No finds the rest.", size=26, bold=True), *grid(20, 70, [130, 120], [["Name", "Adopted"], ["Biscuit", ""], ["Misty", ""], ["Pepper", ""], ["Clover", ""]], 50, 21, fills={2: GREEN[0], 4: GREEN[0], 1: BLUE[0], 3: BLUE[0]}),
        *[x for i, on in enumerate((False, True, False, True)) for x in tick(210, 145 + i * 50, on)], box(300, 70, 324, 112, GREEN, rx=10), text(462, 112, "Yes", size=28, bold=True), text(462, 154, "finds Misty and Clover", size=21), box(300, 204, 324, 112, BLUE, rx=10), text(462, 246, "No", size=28, bold=True), text(462, 288, "finds Biscuit and Pepper", size=21),
        box(16, 346, 608, 114, RED, rx=10), text(320, 384, "Do not type \u201cYes\u201d with quotation marks.", size=22, bold=True), text(320, 418, "Then Access looks for text, and it stops with", size=20), text(320, 445, "the message Data type mismatch.", size=20)])

    # 12. From question to criteria, and check
    p = [text(320, 38, "Say it in words first", size=26, bold=True), box(16, 58, 608, 58, AMBER, rx=10), text(320, 95, "\u201cYoung cats that still need a home\u201d", size=23, bold=True)]
    for i, (a, b, c) in enumerate((("cats", "Species", "\u201cCat\u201d"), ("young", "Age", "<5"), ("need a home", "Adopted", "No"))):
        y = 132 + i * 58
        p += [box(16, y, 200, 48, ("#ffffff", LINE), rx=8), text(34, y + 32, a, size=22, anchor="start"), arrow(f"M224 {y + 24}H262", color=AC), box(272, y, 160, 48, BLUE, rx=8), text(352, y + 32, b, size=22), box(444, y, 180, 48, AMBER, rx=8), text(534, y + 33, c, size=24, bold=True)]
    write("say-it-in-words-first", "The question is: young cats that still need a home. Cats becomes Species, Cat. Young becomes Age, less than 5. Need a home becomes Adopted, No. Then check the result: Dusty is a cat of 3 with no home, so he should be in it. Misty has a home, so she should not", p + [
        text(320, 344, "Then check a few records", size=22, bold=True), *verdicts(16, 360, 608, [(True, "Dusty", "cat, 3, no home yet", "should be in"), (False, "Misty", "cat, 2, has a home", "should be out")], cols=(16, 120, 390))])

    # 13. Which criteria?
    p = [text(320, 38, "Which criteria do I need?", size=26, bold=True)]
    for i, (a, b) in enumerate((("both must be true", "the same row"), ("either one", "the or row"), ("anything but this", "Not \u201cDog\u201d"), ("nothing typed in", "Is Null"), ("only a part of the word", "Like \u201cB*\u201d"), ("from here to there", "Between 2 And 5"), ("a date", "#5-Mar-2026#"), ("a tick box", "Yes or No"))):
        y = 56 + i * 51
        p += [box(16, y, 286, 43, ("#ffffff", LINE), rx=8), text(34, y + 29, a, size=22, anchor="start"), arrow(f"M310 {y + 21}H346", color=AC), box(356, y, 268, 43, AMBER, rx=8), text(490, y + 30, b, size=22, bold=True)]
    write("which-criteria-do-i-need", "Both must be true: the same row. Either one: the or row. Anything but this: Not Dog. Nothing typed in: Is Null. Only a part of the word: Like B and an asterisk. From here to there: Between 2 And 5. A date: number signs around it. A tick box: Yes or No", p)


section_1()
section_2()
section_3()
section_4()
section_5()
section_6()
if __name__ == "__main__":
    print("drew", len(ALT), "diagrams")
