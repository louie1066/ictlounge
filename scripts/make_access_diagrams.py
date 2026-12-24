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


section_1()
if __name__ == "__main__":
    print("drew", len(ALT), "diagrams")
