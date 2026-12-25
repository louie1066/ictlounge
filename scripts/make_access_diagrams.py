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


def formbox(x, y, w, title, rows, lw=120, rh=44, size=20, hot=(), bar=True):
    """A form. rows: [(label, value, width of the box)]. hot: the rows with an amber box. bar: the record buttons. Its height is 48 + rows * rh + 12, and 40 more for the bar."""
    h = 48 + len(rows) * rh + 12 + (40 if bar else 0)
    p = [rect(x, y, w, h, "#ffffff", LINE, 3, 8), f'<path d="M{x} {y + 42}V{y + 8}a8 8 0 0 1 8-8h{w - 16}a8 8 0 0 1 8 8v34z" fill="{AC}"/>', text(x + 14, y + 29, title, size=size + 1, anchor="start", fill="#ffffff", bold=True)]
    for i, (lab, v, bw) in enumerate(rows):
        t = y + 52 + i * rh
        p += [text(x + 14, t + rh / 2 + 4, lab, size=size, anchor="start", bold=True), rect(x + lw, t, bw, rh - 8, AMBER[0] if i in hot else "#ffffff", AMBER[1] if i in hot else "#64748b", 2, 3), text(x + lw + 9, t + rh / 2 + 4, v, size=size, anchor="start")]
    return p


def buttons(x, y, rec, col="#ffffff", star=False):   # the record buttons at the bottom of a form
    p = [text(x, y + 22, "Record:", size=18, anchor="start")]
    for i, d in enumerate(("M17 9v14M27 9l-9 7 9 7z", "M26 9l-10 7 10 7z", "", "M16 9l10 7-10 7z", "M17 9l9 7-9 7zM28 9v14")):
        bx = x + 74 + i * 38 + (32 if i > 2 else 0)
        p += [rect(bx, y, 66 if i == 2 else 34, 32, "#ffffff", "#64748b", 2, 4), text(bx + 33, y + 23, rec, size=18) if i == 2 else f'<path transform="translate({bx - 5} {y})" d="{d}" fill="{INK}" stroke="{INK}" stroke-width="2"/>']
    bx = x + 74 + 5 * 38 + 32
    return p + [rect(bx, y, 40, 32, AMBER[0] if star else "#ffffff", AMBER[1] if star else "#64748b", 3 if star else 2, 4), f'<path transform="translate({bx - 6} {y})" d="M13 9l9 7-9 7z" fill="{INK}"/>', text(bx + 28, y + 30, "*", size=28, bold=True)]


def section_7():
    write("section-7-forms", "A form with the title Our animals. It shows one record in big boxes: Name Biscuit, Species Dog, Age 4", [
        *formbox(20, 24, 440, "Our animals", [("Name", "Biscuit", 200), ("Species", "Dog", 160), ("Age", "4", 80)], 130, 56, 22), *buttons(36, 250, "1 of 8")], h=340, w=480)

    # 1. Table or form
    write("datasheet-or-form", "On the left, a table with six animals in small rows. The row of Smudge is marked. On the right, a form shows only the record of Smudge in big boxes: Name Smudge, Species Cat, Age 9, Fee $40", [
        text(320, 38, "Many records, or one", size=26, bold=True), text(150, 80, "Table", size=22, bold=True), text(480, 80, "Form", size=22, bold=True),
        *grid(16, 96, [96, 118, 50], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Pepper", "Rabbit", "1"], ["Rolo", "Dog", "7"], ["Clover", "Rabbit", "3"], ["Smudge", "Cat", "9"]], 38, 19, fills={6: AMBER[0]}, right=(2,)),
        arrow("M288 343H326", color=AC), *formbox(338, 96, 286, "Animals", [("Name", "Smudge", 150), ("Species", "Cat", 150), ("Age", "9", 70), ("Fee", "$40.00", 100)], 112, 50, 21, bar=False),
        box(16, 384, 288, 78, BLUE, rx=10), text(160, 416, "Good for comparing", size=21, bold=True), text(160, 446, "many records", size=21), box(338, 384, 286, 78, GREEN, rx=10), text(481, 416, "Good for reading and", size=21, bold=True), text(481, 446, "typing one record", size=21)])

    # 2. The data is in the table
    write("form-and-table-share-the-data", "In the form, the Age of Biscuit changes from 4 to 5. An arrow goes to the table Animals, where the Age of Biscuit is 5 too. There is only one copy of the data", [
        text(320, 38, "Type in the form, and the table changes", size=26, bold=True), *formbox(16, 66, 262, "Form", [("Name", "Biscuit", 140), ("Species", "Dog", 140), ("Age", "5", 70)], 106, 50, 21, hot=(2,), bar=False), text(204, 246, "was 4", size=19, anchor="start"),
        arrow("M290 170H352", color=AC), text(320, 154, "saved", size=19, bold=True), text(494, 86, "Table Animals", size=21, bold=True), *grid(364, 98, [100, 100, 60], [["Name", "Species", "Age"], ["Biscuit", "Dog", "5"], ["Misty", "Cat", "2"], ["Pepper", "Rabbit", "1"]], 42, 20, fills={(1, 2): AMBER[0]}, right=(2,)),
        box(16, 306, 608, 154, BLUE, rx=12), text(320, 344, "There is only one copy of the data.", size=23, bold=True), text(320, 380, "It is in the table.", size=21), text(320, 414, "The form is a window. You look through it,", size=20), text(320, 442, "and you can change what you see.", size=20)])

    # 3. One click
    write("form-in-one-click", "Step 1: click the table Animals in the Navigation Pane. Step 2: click Form on the Create tab. Step 3: Access makes a form with a box for each field: AnimalID, AnimalName, Species and Age", [
        text(320, 38, "From a table to a form", size=26, bold=True), text(110, 82, "1. Click the table", size=20, bold=True), rect(16, 96, 188, 150, "#ffffff", LINE, 3, 8), text(32, 128, "Tables", size=20, anchor="start", bold=True), rect(26, 142, 168, 40, PALE, AC, 3, 5), text(40, 169, "Animals", size=21, anchor="start"), text(40, 218, "Volunteers", size=21, anchor="start"),
        arrow("M110 254V290", color=AC), text(110, 318, "2. Click Create > Form", size=19, bold=True), rect(36, 334, 148, 104, "#f1f5f9", LINE, 3, 8), rect(88, 348, 44, 40, "#ffffff", AC, 3, 4), f'<path d="M96 360h10M110 360h14M96 374h10M110 374h14" stroke="{AC}" stroke-width="4"/>', text(110, 420, "Form", size=22, bold=True),
        arrow("M212 386C248 386 236 240 270 240", color=AC), text(456, 82, "3. Access makes the form", size=20, bold=True), *formbox(282, 96, 342, "Animals", [("AnimalID", "1", 80), ("AnimalName", "Biscuit", 180), ("Species", "Dog", 180), ("Age", "4", 180)], 146, 48, 20), *buttons(286, 348, "1 of 8"),
        text(453, 422, "One box for each field", size=22, bold=True), text(453, 452, "of the table", size=20)])

    # 4. The parts of a form
    write("the-parts-of-a-form", "A form with its parts marked: the title at the top, the label Name on the left, the text box with Biscuit beside it, and the record buttons with a star button at the bottom", [
        text(320, 38, "The parts of a form", size=26, bold=True), *formbox(140, 84, 360, "Our animals", [("Name", "Biscuit", 190), ("Species", "Dog", 190), ("Age", "4", 90)], 130, 54, 22), *buttons(152, 304, "1 of 8"),
        text(66, 110, "Title", size=21, bold=True, fill=AC), arrow("M96 104H134", color=AC), text(60, 160, "Label", size=21, bold=True, fill=AC), arrow("M94 156H144", color=AC), text(574, 160, "Text box", size=21, bold=True, fill=AC), arrow("M526 156H470", color=AC),
        text(66, 300, "Record", size=21, bold=True, fill=AC), text(66, 326, "buttons", size=21, bold=True, fill=AC), arrow("M108 318H146", color=AC), text(574, 300, "New", size=21, bold=True, fill=AC), text(574, 326, "record", size=21, bold=True, fill=AC), arrow("M534 318H496", color=AC),
        box(16, 372, 608, 88, BLUE, rx=10), text(320, 408, "Form View is for using the form:", size=22, bold=True), text(320, 440, "read, add and change records.", size=21)])

    # 5. The wizard
    p = [text(320, 38, "Three questions in the Form Wizard", size=26, bold=True)]
    for i, (a, b, c, col) in enumerate((("1", "Which fields?", "AnimalName, Species, Age", AMBER), ("2", "Which layout?", "Columnar or Tabular", BLUE), ("3", "What title?", "Vet form", GREEN))):
        y = 60 + i * 96
        p += [box(16, y, 300, 78, col, rx=10), text(46, y + 48, a, size=30, bold=True), text(72, y + 48, b, size=23, anchor="start", bold=True)] + [text(336, y + 47, c, size=22, anchor="start")] + ([arrow(f"M46 {y + 80}V{y + 94}", color=AC, width=3)] if i < 2 else [])
    write("form-wizard-steps", "The Form Wizard asks three questions. 1: which fields? For example AnimalName, Species and Age. 2: which layout? Columnar or Tabular. 3: what title? For example Vet form. Then you click Finish, and the form is saved", p + [
        box(16, 354, 608, 106, ("#f8fafc", "#94a3b8"), rx=10), text(320, 392, "Then click Finish.", size=23, bold=True), text(320, 428, "The form opens, and it is saved already.", size=21)])

    # 6. Columnar or tabular
    write("columnar-or-tabular", "The same three fields in two layouts. Columnar shows one record, Biscuit, with the fields under each other. Tabular shows the records of Biscuit, Misty, Pepper and Rolo in rows", [
        text(320, 38, "The same fields, two layouts", size=26, bold=True), text(144, 84, "Columnar", size=23, bold=True), text(476, 84, "Tabular", size=23, bold=True), *formbox(16, 100, 256, "Vet form", [("Name", "Biscuit", 134), ("Species", "Dog", 134), ("Age", "4", 70)], 106, 52, 21, bar=False),
        rect(306, 100, 318, 216, "#ffffff", LINE, 3, 8), f'<path d="M306 142V108a8 8 0 0 1 8-8h302a8 8 0 0 1 8 8v34z" fill="{AC}"/>', text(320, 129, "Vet list", size=22, anchor="start", fill="#ffffff", bold=True), *grid(318, 152, [112, 116, 64], [["Name", "Species", "Age"], ["Biscuit", "Dog", "4"], ["Misty", "Cat", "2"], ["Pepper", "Rabbit", "1"]], 38, 20, right=(2,)),
        box(16, 338, 256, 122, BLUE, rx=10), text(144, 374, "One record", size=22, bold=True), text(144, 408, "Good for typing,", size=20), text(144, 436, "and for many fields", size=20), box(306, 338, 318, 122, GREEN, rx=10), text(465, 374, "Many records", size=22, bold=True), text(465, 408, "Good for comparing,", size=20), text(465, 436, "with only a few fields", size=20)])

    # 7. Required field
    write("required-fields-on-the-form", "Species is a required field. The form on the left has no box for Species, so Access stops the new record. The form on the right has boxes for Name and Species, so Access saves the record", [
        text(320, 38, "Put every required field on the form", size=26, bold=True), text(320, 74, "In the table, Species is required.", size=21), *formbox(16, 94, 288, "New animal", [("Name", "Juno", 150), ("Age", "3", 80)], 112, 52, 21, bar=False), *formbox(336, 94, 288, "Add an animal", [("Name", "Juno", 150), ("Species", "Dog", 150), ("Age", "3", 80)], 112, 52, 21, hot=(1,), bar=False),
        arrow("M160 268V322", color=RED[1]), arrow("M480 318V330", color=GREEN[1], width=3), box(16, 336, 288, 124, RED, rx=10), text(160, 374, "Not saved", size=23, bold=True), text(160, 408, "Species is empty, and", size=20), text(160, 436, "there is no box for it.", size=20),
        box(336, 336, 288, 124, GREEN, rx=10), text(480, 374, "Saved", size=23, bold=True), text(480, 408, "Every required field", size=20), text(480, 436, "has a value.", size=20)])

    # 8. Label and field name
    write("a-label-is-not-the-field-name", "On the form, the label changes from AnimalName to Name. In the table, the field is still called AnimalName", [
        text(320, 38, "A label is only text on the form", size=26, bold=True), text(156, 82, "Before", size=21, bold=True), text(484, 82, "After", size=21, bold=True), *formbox(16, 96, 288, "Animals", [("AnimalName", "Biscuit", 118), ("Species", "Dog", 118)], 154, 52, 20, bar=False), arrow("M308 168H334", color=AC), *formbox(340, 96, 284, "Our animals", [("Name", "Biscuit", 150), ("Species", "Dog", 150)], 112, 52, 20, bar=False),
        text(320, 304, "The table Animals, before and after", size=21, bold=True), *grid(140, 318, [150, 120, 90], [["AnimalName", "Species", "Age"], ["Biscuit", "Dog", "4"]], 40, 20, fills={(0, 0): AMBER[0]}, right=(2,)),
        text(320, 432, "The field name in the table stays the same.", size=22, bold=True), text(320, 460, "Queries and other forms still find the field.", size=20)])

    # 9. Wide enough
    write("wide-enough-for-the-longest-value", "A box for Species that is fine for Dog cuts off Guinea pig, so you read only Guin. A wider box shows both words completely", [
        text(320, 38, "Check the longest value", size=26, bold=True), text(210, 84, "Dog", size=21, bold=True), text(454, 84, "Guinea pig", size=21, bold=True),
        text(16, 136, "Too small", size=21, anchor="start", bold=True, fill=RED[1]), rect(176, 104, 66, 48, "#ffffff", "#64748b", 3, 4), text(188, 136, "Dog", size=22, anchor="start"), rect(400, 104, 66, 48, RED[0], RED[1], 3, 4), text(410, 136, "Guin", size=22, anchor="start"), good(276, 128), cross(500, 128),
        text(16, 216, "Wide enough", size=21, anchor="start", bold=True, fill=GREEN[1]), rect(176, 184, 136, 48, "#ffffff", "#64748b", 3, 4), text(188, 216, "Dog", size=22, anchor="start"), rect(400, 184, 136, 48, GREEN[0], GREEN[1], 3, 4), text(410, 216, "Guinea pig", size=22, anchor="start"), good(346, 208), good(570, 208),
        box(16, 268, 608, 192, BLUE, rx=12), text(320, 306, "How to change the size", size=23, bold=True), text(44, 344, "1. Go to the record with the longest value.", size=21, anchor="start"), text(44, 378, "2. Click the box in Layout View.", size=21, anchor="start"), text(44, 412, "3. Drag its right edge until you can read it all.", size=21, anchor="start"), text(44, 444, "4. Save the form.", size=21, anchor="start")])

    # 10. Move a box
    write("drag-a-box-to-move-it", "In Layout View, the box AnimalName is dragged from the bottom of the form to the top. Now the order is AnimalName, Species, Age", [
        text(320, 38, "Drag a box to a new place", size=26, bold=True), text(150, 84, "Before", size=21, bold=True), text(490, 84, "After", size=21, bold=True), *formbox(16, 98, 270, "Animals", [("Age", "4", 116), ("Species", "Dog", 116), ("Name", "Biscuit", 116)], 112, 56, 21, hot=(2,), bar=False), f'<path d="M256 280C308 280 308 172 262 160" fill="none" stroke="{AC}" stroke-width="4" stroke-dasharray="8 6"/>', f'<path d="M250 158l16 -7l-3 17z" fill="{AC}"/>',
        arrow("M306 230H342", color=AC), *formbox(354, 98, 270, "Animals", [("Name", "Biscuit", 116), ("Species", "Dog", 116), ("Age", "4", 116)], 112, 56, 21, hot=(0,), bar=False),
        box(16, 352, 608, 108, GREEN, rx=10), text(320, 390, "Put the most important field at the top.", size=22, bold=True), text(320, 426, "The order of the fields in the table does not change.", size=20)])

    # 11. New record
    write("new-record-before-you-type", "Wrong: a form shows record 1, Biscuit, and somebody types Poppy over the name, so Biscuit is lost. Right: click the button with the star first. The form is empty, and Poppy is a new record, number 9", [
        text(320, 38, "First the star, then type", size=26, bold=True), text(160, 82, "Wrong", size=22, bold=True, fill=RED[1]), text(480, 82, "Right", size=22, bold=True, fill=GREEN[1]), *formbox(8, 96, 306, "Our animals", [("Name", "Poppy", 170), ("Species", "Dog", 170)], 112, 50, 21, hot=(0,)), *buttons(-46, 256, "1")[1:],
        *formbox(326, 96, 306, "Our animals", [("Name", "Poppy", 170), ("Species", "", 170)], 112, 50, 21, hot=(0,)), *buttons(272, 256, "9", star=True)[1:],
        box(8, 308, 306, 98, RED, rx=10), text(161, 338, "This is still record 1.", size=21, bold=True), text(161, 366, "You change Biscuit", size=20), text(161, 392, "into Poppy.", size=20), box(326, 308, 306, 98, GREEN, rx=10), text(479, 338, "This is a new record.", size=21, bold=True), text(479, 366, "Biscuit is safe in", size=20), text(479, 392, "record 1.", size=20),
        text(320, 438, "Look at the record number before you type.", size=22, bold=True), text(320, 466, "Wrong record? Press Esc before you leave it.", size=20)])

    # 12. Search
    write("search-box-goes-to-the-first-match", "You type rabbit in the Search box. The form goes to record 3, Pepper, the first rabbit. Clover, record 5, is a rabbit too, and is the next match", [
        text(320, 38, "The Search box goes to the first match", size=26, bold=True), box(170, 60, 300, 58, AMBER, rx=8), lens(204, 84, 0.9), text(240, 97, "rabbit", size=24, anchor="start", bold=True), arrow("M320 124V146", color=AC),
        *grid(150, 152, [50, 150, 140], [["", "Name", "Species"], ["1", "Biscuit", "Dog"], ["2", "Misty", "Cat"], ["3", "Pepper", "Rabbit"], ["4", "Rolo", "Dog"], ["5", "Clover", "Rabbit"]], 38, 20, fills={3: GREEN[0], 5: BLUE[0]}), arrow("M560 286H500", color=GREEN[1]), text(566, 270, "first", size=20, anchor="middle", bold=True), text(560, 362, "next", size=20, bold=True), arrow("M536 356H500", color=BLUE[1]),
        text(320, 420, "All the other records are still there.", size=22, bold=True), text(320, 452, "A filter hides records. The Search box does not.", size=20)])

    # 13. Which button
    p = [text(320, 38, "Which button do I need?", size=26, bold=True)]
    for i, (a, b, col) in enumerate((("all the fields, quickly", "Form", AMBER), ("only some fields", "Form Wizard", AMBER), ("change labels, order, size", "Layout View", BLUE), ("read and type records", "Form View", GREEN), ("a new record", "Button with a star", GREEN), ("find one record", "Search box", GREEN))):
        y = 60 + i * 68
        p += [box(16, y, 300, 56, ("#ffffff", LINE), rx=8), text(34, y + 36, a, size=22, anchor="start"), arrow(f"M324 {y + 28}H362", color=AC), box(372, y, 252, 56, col, rx=8), text(498, y + 37, b, size=23, bold=True)]
    write("which-form-button-do-i-need", "All the fields, quickly: Form. Only some fields: Form Wizard. Change labels, order and size: Layout View. Read and type records: Form View. A new record: the button with a star. Find one record: the Search box", p)


def sheet(x, y, w, h, title="", size=20, fold=22):
    """A sheet of paper with a folded corner, and the title of a report."""
    return [f'<path d="M{x} {y}H{x + w - fold}L{x + w} {y + fold}V{y + h}H{x}z" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>', f'<path d="M{x + w - fold} {y}V{y + fold}H{x + w}" fill="{PALE}" stroke="{LINE}" stroke-width="3"/>'] + ([text(x + 14, y + 32, title, size=size + 1, anchor="start", bold=True, fill=AC)] if title else [])


def rlines(x, y, widths, lines, rh=30, size=18, right=(), hot=()):
    """The lines of a report, with no grid. lines: (kind, words); kind: h heading, g group, r record, t total, e grand total. hot: numbers of the lines on amber."""
    p, W = [], sum(widths)
    for i, (kind, words) in enumerate(lines):
        t = y + i * rh
        if i in hot:
            p.append(f'<rect x="{x}" y="{t + 2}" width="{W}" height="{rh - 3}" rx="4" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="2"/>')
        if kind in "ht":
            p.append(f'<path d="M{x} {t + rh if kind == "h" else t}H{x + W}" stroke="{AC if kind == "h" else "#94a3b8"}" stroke-width="{3 if kind == "h" else 2}"/>')
        if kind == "e":
            p.append(f'<path d="M{x} {t}H{x + W}M{x} {t + 4}H{x + W}" stroke="{INK}" stroke-width="2"/>')
        cx = x
        for c, w in enumerate(widths):
            if c < len(words) and words[c]:
                p.append(text(cx + w - 6 if c in right else cx + 6, t + rh / 2 + size * 0.38, words[c], size=size, anchor="end" if c in right else "start", bold=kind in "hgte", fill=AC if kind == "g" else INK))
            cx += w
    return p


def section_8():
    write("section-8-reports", "A printed report with the title Our animals. The records are in two groups, Cat and Dog, and each group has a count", [
        *sheet(60, 16, 360, 308, "Our animals", 24, 30), *rlines(76, 66, [110, 120, 90], [("h", ["Species", "Name", "Age"]), ("g", ["Cat"]), ("r", ["", "Misty", "2"]), ("t", ["", "Count: 1"]), ("g", ["Dog"]), ("r", ["", "Biscuit", "4"]), ("r", ["", "Rolo", "7"]), ("t", ["", "Count: 2"])], 31, 20, right=(2,))], h=340, w=480)

    # 1. Table, form or report
    p = [text(320, 38, "Three ways to show the same data", size=26, bold=True)]
    for x, name, use1, use2, col in ((16, "Table", "stores the", "data", BLUE), (226, "Form", "is for typing", "one record", GREEN), (436, "Report", "is for reading", "and printing", AMBER)):
        p += [text(x + 94, 82, name, size=23, bold=True), box(x, 352, 188, 96, col, rx=10), text(x + 94, 392, use1, size=22, bold=True), text(x + 94, 424, use2, size=22, bold=True)]
    write("table-form-or-report", "Three pictures of the same data. A table with small rows stores the data. A form with big boxes is for typing in one record. A report on a sheet of paper is for reading and printing", p + [
        *grid(16, 104, [104, 84], [["Name", "Kind"], ["Misty", "Cat"], ["Biscuit", "Dog"], ["Rolo", "Dog"], ["Pepper", "Rabbit"]], 42, 19), *formbox(226, 104, 188, "Animals", [("Name", "Misty", 98), ("Kind", "Cat", 98), ("Age", "2", 50)], 76, 48, 19, bar=False),
        *sheet(436, 100, 188, 226, "Our animals", 19), *rlines(446, 146, [94, 74], [("h", ["Name", "Kind"]), ("r", ["Biscuit", "Dog"]), ("r", ["Misty", "Cat"]), ("r", ["Pepper", "Rabbit"]), ("r", ["Rolo", "Dog"])], 33, 19)])

    # 2. The record source
    write("a-report-shows-the-newest-data", "The table Animals is the record source of a report. The fee for Rolo changes from $70 to $60 in the table. When you open the report again, it shows $60 too", [
        text(320, 38, "The data comes from the record source", size=26, bold=True), text(140, 86, "Table Animals", size=21, bold=True), *grid(20, 100, [110, 130], [["Name", "Fee"], ["Biscuit", "$90.00"], ["Rolo", "$60.00"], ["Smudge", "$40.00"]], 42, 20, fills={(2, 1): AMBER[0]}, right=(1,)), text(140, 296, "was $70.00", size=19),
        arrow("M276 184H346", color=AC), text(311, 168, "reads", size=19, bold=True), *sheet(362, 72, 258, 226, "Fee list", 21), *rlines(378, 120, [110, 116], [("h", ["Name", "Fee"]), ("r", ["Biscuit", "$90.00"]), ("r", ["Rolo", "$60.00"]), ("r", ["Smudge", "$40.00"])], 38, 20, right=(1,), hot=(2,)),
        box(16, 322, 608, 140, BLUE, rx=12), text(320, 360, "Change the data in the table, not in the report.", size=22, bold=True), text(320, 396, "Then open the report again.", size=21), text(320, 430, "It shows the data as it is now.", size=21)])

    # 3. One click
    write("report-in-one-click", "Step 1: click the table Animals in the Navigation Pane. Step 2: click Report on the Create tab. Step 3: Access makes a report with a column for each field and a line for each record", [
        text(320, 38, "From a table to a report", size=26, bold=True), text(110, 82, "1. Click the table", size=20, bold=True), rect(16, 96, 188, 150, "#ffffff", LINE, 3, 8), text(32, 128, "Tables", size=20, anchor="start", bold=True), rect(26, 142, 168, 40, PALE, AC, 3, 5), text(40, 169, "Animals", size=21, anchor="start"), text(40, 218, "Volunteers", size=21, anchor="start"),
        arrow("M110 254V290", color=AC), text(116, 318, "2. Click Create > Report", size=18, bold=True), rect(36, 334, 148, 104, "#f1f5f9", LINE, 3, 8), f'<path d="M92 346h26l12 12v32H92zM118 346v12h12M100 368h22M100 379h22" fill="#ffffff" stroke="{AC}" stroke-width="4" stroke-linejoin="round"/>', text(110, 422, "Report", size=22, bold=True),
        arrow("M212 386C248 386 236 240 270 240", color=AC), text(456, 82, "3. Access makes the report", size=20, bold=True), *sheet(282, 96, 342, 262, "Animals", 22), *rlines(296, 146, [58, 110, 96, 50], [("h", ["ID", "Name", "Species", "Age"]), ("r", ["1", "Biscuit", "Dog", "4"]), ("r", ["2", "Misty", "Cat", "2"]), ("r", ["3", "Pepper", "Rabbit", "1"]), ("r", ["4", "Rolo", "Dog", "7"])], 38, 20, right=(3,)),
        text(453, 400, "One column for each field,", size=21, bold=True), text(453, 432, "one line for each record", size=21, bold=True)])

    # 4. The views
    p = [text(320, 38, "Three views of a report", size=26, bold=True)]
    for i, (a, b, c, col) in enumerate((("Report View", "Read it on the screen", "You cannot change the data", BLUE), ("Layout View", "Change how it looks", "Title, headings, widths, groups", AMBER), ("Print Preview", "See the pages", "This is how it looks on paper", GREEN))):
        y = 62 + i * 134
        p += [box(16, y, 608, 118, col, rx=12), text(136, y + 68, a, size=25, bold=True), text(272, y + 50, b, size=23, anchor="start", bold=True), text(272, y + 84, c, size=21, anchor="start")]
    write("three-views-of-a-report", "Report View: read the report on the screen, you cannot change the data. Layout View: change how it looks, such as the title, headings, widths and groups. Print Preview: see the pages as they look on paper", p)

    # 5. The wizard
    p = [text(320, 38, "Five questions in the Report Wizard", size=26, bold=True)]
    for i, (b, c, col) in enumerate((("Which fields?", "AnimalName, Species, Age", AMBER), ("Any groups?", "Species, or no groups", BLUE), ("Which sort order?", "AnimalName, A to Z", GREEN), ("Which layout?", "Portrait or Landscape", BLUE), ("What title?", "Animals by species", AMBER))):
        y = 58 + i * 66
        p += [box(16, y, 304, 56, col, rx=10), text(44, y + 37, str(i + 1), size=26, bold=True), text(70, y + 36, b, size=22, anchor="start", bold=True), text(340, y + 36, c, size=21, anchor="start")]
    write("report-wizard-steps", "The Report Wizard asks five questions. 1: which fields? 2: any groups? 3: which sort order? 4: which layout, Portrait or Landscape? 5: what title? Then you click Finish, and the report is saved", p + [
        box(16, 394, 608, 70, ("#f8fafc", "#94a3b8"), rx=10), text(320, 424, "Then click Finish.", size=22, bold=True), text(320, 452, "The report is saved, and you see it in Print Preview.", size=20)])

    # 6. Its own order
    write("a-report-has-its-own-order", "The table has the animals in the order of their ID: Biscuit $90, Misty $60, Pepper $25, Rolo $70. The report has the same animals sorted by fee: Pepper $25, Misty $60, Rolo $70, Biscuit $90. The table does not change", [
        text(320, 38, "A report has its own order", size=26, bold=True), text(148, 86, "Table: in order of ID", size=20, bold=True), *grid(16, 100, [48, 110, 106], [["ID", "Name", "Fee"], ["1", "Biscuit", "$90.00"], ["2", "Misty", "$60.00"], ["3", "Pepper", "$25.00"], ["4", "Rolo", "$70.00"]], 42, 20, right=(2,)),
        arrow("M292 206H350", color=AC), *sheet(364, 72, 260, 246, "Sorted by fee", 21), *rlines(380, 118, [110, 116], [("h", ["Name", "Fee"]), ("r", ["Pepper", "$25.00"]), ("r", ["Misty", "$60.00"]), ("r", ["Rolo", "$70.00"]), ("r", ["Biscuit", "$90.00"])], 38, 20, right=(1,)),
        box(16, 344, 608, 116, BLUE, rx=12), text(320, 384, "Sort the report, not the table.", size=23, bold=True), text(320, 420, "The table stays in the same order.", size=21)])

    # 7. Groups
    write("put-the-records-in-groups", "On the left, one long list: Biscuit Dog, Misty Cat, Rolo Dog, Smudge Cat, Bruno Dog. On the right, the same animals in two groups. The group header Cat is above Misty and Smudge, and the group header Dog is above Biscuit, Bruno and Rolo", [
        text(320, 38, "One long list, or groups", size=26, bold=True), *sheet(16, 62, 252, 268, "Animals", 21), *rlines(30, 110, [110, 100], [("h", ["Name", "Species"]), ("r", ["Biscuit", "Dog"]), ("r", ["Misty", "Cat"]), ("r", ["Rolo", "Dog"]), ("r", ["Smudge", "Cat"]), ("r", ["Bruno", "Dog"])], 34, 20),
        arrow("M278 196H330", color=AC), *sheet(342, 62, 282, 346, "Animals by species", 21), *rlines(356, 110, [110, 120], [("h", ["Species", "Name"]), ("g", ["Cat"]), ("r", ["", "Misty"]), ("r", ["", "Smudge"]), ("g", ["Dog"]), ("r", ["", "Biscuit"]), ("r", ["", "Bruno"]), ("r", ["", "Rolo"])], 34, 20, hot=(1, 4)),
        box(16, 352, 300, 108, AMBER, rx=10), text(166, 388, "Group header", size=22, bold=True), text(166, 418, "It says which group", size=20), text(166, 444, "comes next.", size=20)])

    # 8. Which field
    write("which-field-makes-good-groups", "Species is a good field for groups: Dog has 3 animals, Cat has 2 and Rabbit has 2. AnimalName is a bad field for groups: Biscuit, Misty and Rolo are groups of 1", [
        text(320, 38, "Which field makes good groups?", size=26, bold=True), box(16, 60, 296, 330, GREEN, rx=12), text(164, 96, "Species", size=24, bold=True), *[y for i, (a, n) in enumerate((("Dog", 3), ("Cat", 2), ("Rabbit", 2))) for y in [text(36, 154 + i * 74, a, size=22, anchor="start", bold=True)] + [rect(128 + k * 56, 126 + i * 74, 46, 44, "#ffffff", GREEN[1], 3, 6) for k in range(n)]], text(164, 366, "A few big groups", size=22, bold=True),
        box(328, 60, 296, 330, RED, rx=12), text(476, 96, "AnimalName", size=24, bold=True), *[y for i, a in enumerate(("Biscuit", "Misty", "Rolo")) for y in [text(348, 154 + i * 74, a, size=22, anchor="start", bold=True), rect(446, 126 + i * 74, 46, 44, "#ffffff", RED[1], 3, 6)]], text(476, 366, "Groups of only 1", size=22, bold=True),
        text(320, 428, "Choose a field that has the same value", size=22, bold=True), text(320, 458, "in many records.", size=22, bold=True)])

    # 9. Count or sum
    write("count-or-sum", "Three fees: $25, $60 and $70. Count Records gives 3, because there are three records. Sum gives $155, because it adds up the numbers", [
        text(320, 38, "Count Records or Sum?", size=26, bold=True), *grid(190, 62, [130, 130], [["Name", "Fee"], ["Pepper", "$25.00"], ["Misty", "$60.00"], ["Rolo", "$70.00"]], 42, 20, right=(1,)), arrow("M230 238C214 262 176 262 164 282", color=AC), arrow("M410 238C426 262 464 262 476 282", color=AC),
        box(16, 292, 296, 168, BLUE, rx=12), text(164, 328, "Count Records", size=24, bold=True), text(164, 384, "3", size=46, bold=True), text(164, 418, "How many records", size=20), text(164, 444, "are there?", size=20),
        box(328, 292, 296, 168, GREEN, rx=12), text(476, 328, "Sum", size=24, bold=True), text(476, 384, "$155.00", size=42, bold=True), text(476, 418, "How much is it", size=20), text(476, 444, "all together?", size=20)])

    # 10. Group total and grand total
    write("group-totals-and-the-grand-total", "A report with fees in two groups. Under the group Cat there is a group total of $100. Under the group Dog there is a group total of $250. At the end there is the grand total of $350", [
        text(320, 38, "Group totals and the grand total", size=26, bold=True), *sheet(16, 58, 372, 402, "Fees by species", 22), *rlines(32, 108, [96, 110, 130], [("h", ["Species", "Name", "Fee"]), ("g", ["Cat"]), ("r", ["", "Misty", "$60.00"]), ("r", ["", "Smudge", "$40.00"]), ("t", ["", "", "$100.00"]), ("g", ["Dog"]), ("r", ["", "Biscuit", "$90.00"]), ("r", ["", "Bruno", "$90.00"]), ("r", ["", "Rolo", "$70.00"]), ("t", ["", "", "$250.00"]), ("e", ["", "", "$350.00"])], 31, 19, right=(2,), hot=(4, 9)),
        box(420, 223, 204, 48, AMBER, rx=10), text(522, 254, "Group total", size=22, bold=True), arrow("M416 247H382", color=AC), box(420, 346, 204, 48, AMBER, rx=10), text(522, 377, "Group total", size=22, bold=True), arrow("M416 380L382 398", color=AC),
        box(420, 410, 204, 48, GREEN, rx=10), text(522, 441, "Grand total", size=22, bold=True), arrow("M416 433H382", color=AC)])

    # 11. What Print Preview shows
    write("print-preview-finds-problems", "Three problems that you can see in Print Preview. A cut-off word: Guinea pig shows only Guine. A column that is too narrow for its numbers shows number signs. A report that is too wide puts its last column on a second page", [
        text(320, 38, "Look for these three problems", size=26, bold=True),
        text(108, 86, "Cut-off words", size=20, bold=True), *sheet(16, 100, 184, 178, "", 20), *rlines(26, 126, [70, 92], [("h", ["Speci", "Name"]), ("r", ["Dog", "Biscuit"]), ("r", ["Guine", "Hazel"])], 42, 21, hot=(2,)),
        text(320, 86, "Number signs", size=20, bold=True), *sheet(228, 100, 184, 178, "", 20), *rlines(238, 126, [92, 70], [("h", ["Name", "Fee"]), ("r", ["Biscuit", "####"]), ("r", ["Hazel", "####"])], 42, 21, right=(1,), hot=(1, 2)),
        text(532, 86, "An extra page", size=20, bold=True), *sheet(440, 100, 104, 178, "", 20, 16), *rlines(446, 126, [84], [("h", ["Name"]), ("r", ["Biscuit"]), ("r", ["Hazel"])], 42, 20), *sheet(556, 100, 68, 178, "", 20, 16), *rlines(560, 126, [56], [("h", ["Age"]), ("r", ["4"]), ("r", ["1"])], 42, 20, right=(0,)),
        box(16, 306, 396, 154, GREEN, rx=12), text(214, 346, "Too narrow?", size=23, bold=True), text(214, 382, "Go to Layout View and make", size=21), text(214, 412, "the column wider.", size=21), box(428, 306, 196, 154, BLUE, rx=12), text(526, 346, "Too wide?", size=23, bold=True), text(526, 382, "Narrower columns", size=20), text(526, 412, "or Landscape.", size=20)])

    # 12. Portrait or landscape
    write("portrait-or-landscape", "A tall page is portrait and a wide page is landscape. Four columns fit on the portrait page. Seven columns need the landscape page", [
        text(320, 38, "Which way up?", size=26, bold=True), text(140, 86, "Portrait: tall", size=22, bold=True), *sheet(50, 102, 180, 254, "", 20), *[rect(66 + k * 38, 142, 32, 190, PALE if k % 2 else "#ffffff", AC, 2, 3) for k in range(4)], text(140, 392, "A few columns,", size=21), text(140, 420, "a long list", size=21),
        text(458, 86, "Landscape: wide", size=22, bold=True), *sheet(330, 138, 254, 180, "", 20), *[rect(344 + k * 33, 178, 28, 118, PALE if k % 2 else "#ffffff", AC, 2, 3) for k in range(7)], text(458, 392, "Many columns", size=21), text(458, 420, "next to each other", size=21)])

    # 13. PDF
    write("a-pdf-for-people-without-access", "A database file opens only in Access. A PDF of the report opens on a phone, a tablet and any computer", [
        text(320, 38, "Send a PDF, not the database", size=26, bold=True), box(16, 66, 180, 120, ("#ffffff", AC), rx=10), text(106, 116, "animals", size=22, bold=True), text(106, 148, ".accdb", size=22, bold=True, fill=AC), arrow("M206 126H270", color=AC), box(282, 66, 342, 120, RED, rx=10), text(453, 116, "Opens only with Access", size=22, bold=True), text(453, 150, "on a Windows computer", size=21),
        *sheet(16, 216, 180, 130), text(106, 276, "animals", size=22, bold=True), text(106, 308, ".pdf", size=22, bold=True, fill=AC), arrow("M206 280H270", color=AC), box(282, 216, 342, 130, GREEN, rx=10), text(453, 270, "Opens on a phone, a tablet", size=22, bold=True), text(453, 304, "and any computer", size=22, bold=True),
        box(16, 372, 608, 88, AMBER, rx=10), text(320, 408, "A PDF is like a photo of the report.", size=22, bold=True), text(320, 440, "Make a new one when the data changes.", size=21)])

    # 14. Which button
    p = [text(320, 38, "Which button do I need?", size=26, bold=True)]
    for i, (q, a, col) in enumerate((("Every field, fast", "Report", BLUE), ("Choose the fields and groups", "Report Wizard", AMBER), ("Groups and order", "Group & Sort", GREEN), ("How many? How much?", "Totals", BLUE), ("Wider, new title", "Layout View", AMBER), ("Does it fit the page?", "Print Preview", GREEN))):
        y = 58 + i * 68
        p += [text(20, y + 37, q, size=21, anchor="start"), arrow(f"M340 {y + 30}H384", color=AC, width=3), box(396, y, 228, 58, col, rx=10), text(510, y + 37, a, size=22, bold=True)]
    write("which-report-button-do-i-need", "Every field, fast: Report. Choose the fields and groups: Report Wizard. Groups and order: Group and Sort. How many, how much: Totals. Wider columns or a new title: Layout View. Does it fit the page: Print Preview", p)


def tbox(x, y, w, name, fields, key="", rh=36, size=20, hot=()):
    """A table as it looks in the Relationships window: its name, and its fields under each other. key: the primary key. hot: fields with a colour. Row k has its middle at y + 38 + (k + 0.5) * rh."""
    p = [rect(x, y, w, 38 + rh * len(fields), "#ffffff", LINE, 3, 6), f'<path d="M{x} {y + 38}V{y + 6}a6 6 0 0 1 6 -6h{w - 12}a6 6 0 0 1 6 6v32z" fill="{AC}"/>', text(x + w / 2, y + 27, name, size=size + 1, bold=True, fill="#ffffff")]
    for k, f in enumerate(fields):
        t = y + 38 + k * rh
        if f in hot:
            p.append(rect(x + 3, t + 2, w - 6, rh - 4, AMBER[0], AMBER[1], 2, 4))
        if f == key:
            p.append(keymark(x + 9, t + rh / 2 - 7, 0.9))
        p.append(text(x + 38, t + rh / 2 + size * 0.36, f, size=size, anchor="start", bold=f in hot))
    return p


def link(x1, y1, x2, y2, marks=True, col=AC):   # the line between two tables, with 1 and the sign for many
    return [f'<path d="M{x1} {y1}h20L{x2 - 20} {y2}h20" fill="none" stroke="{col}" stroke-width="{5 if marks else 3}"/>'] + ([text(x1 + 13, y1 - 10, "1", size=24, bold=True), text(x2 - 14, y2 - 10, "\u221e", size=28, bold=True)] if marks else [])


def section_9():
    write("section-9-two-tables", "Two tables, Animals and Visits. A line goes from AnimalID in Animals to AnimalID in Visits. It has a 1 at the side of Animals and the sign for many at the side of Visits", [
        *tbox(20, 56, 174, "Animals", ["AnimalID", "AnimalName", "Species", "Age"], "AnimalID", 44, 20, ("AnimalID",)), *tbox(286, 56, 174, "Visits", ["VisitID", "AnimalID", "VisitDate", "Reason"], "VisitID", 44, 20, ("AnimalID",)), *link(194, 116, 286, 160)], h=340, w=480)

    # 1. Repeated data
    write("repeated-data-in-one-table", "One big table with vet visits. Misty, Cat, 2 is there three times, and Rolo, Dog, 7 is there twice. The same facts are typed again for each visit", [
        text(320, 38, "One big table", size=26, bold=True), *grid(16, 62, [112, 100, 70, 156, 170], [["Name", "Species", "Age", "Visit", "Reason"], ["Misty", "Cat", "2", "3-Feb-2026", "Check-up"], ["Rolo", "Dog", "7", "10-Feb-2026", "Sore paw"], ["Misty", "Cat", "2", "24-Mar-2026", "Vaccination"], ["Rolo", "Dog", "7", "31-Mar-2026", "Check-up"], ["Misty", "Cat", "2", "19-May-2026", "Check-up"]], 44, 20,
                                                                fills={**{(r, c): AMBER[0] for r in (1, 3, 5) for c in range(3)}, **{(r, c): BLUE[0] for r in (2, 4) for c in range(3)}}, right=(2,)),
        f'<path d="M20 338v12h274v-12" fill="none" stroke="{INK}" stroke-width="3"/>', box(16, 366, 608, 96, RED, rx=12), text(320, 404, "Repeated data", size=24, bold=True), text(320, 438, "The name, the species and the age are typed for each visit.", size=20)])

    # 2. Data that does not agree
    write("facts-that-do-not-agree", "In one big table, somebody changed the age of Misty to 3 in one record, but two other records still say 2. How old is Misty? In two tables, her age is there only once", [
        text(320, 38, "How old is Misty?", size=26, bold=True), text(156, 84, "One big table", size=21, bold=True), *grid(16, 98, [96, 66, 124], [["Name", "Age", "Reason"], ["Misty", "2", "Check-up"], ["Misty", "3", "Vaccination"], ["Misty", "2", "Check-up"]], 44, 20, fills={(1, 1): RED[0], (2, 1): RED[0], (3, 1): RED[0]}, right=(1,)),
        box(16, 296, 286, 60, RED, rx=10), text(159, 334, "2 or 3? Nobody knows.", size=22, bold=True),
        text(484, 84, "A table for the animals", size=21, bold=True), *grid(344, 98, [96, 104, 80], [["Name", "Species", "Age"], ["Misty", "Cat", "3"], ["Rolo", "Dog", "7"]], 44, 20, fills={(1, 2): GREEN[0]}, right=(2,)),
        box(344, 296, 280, 60, GREEN, rx=10), text(484, 334, "3. It is there once.", size=22, bold=True), box(16, 384, 608, 76, BLUE, rx=12), text(320, 431, "Type each fact once, in one place.", size=24, bold=True)])

    # 3. Primary key and foreign key
    write("a-foreign-key-points-to-a-record", "In the table Visits, the visit about a sore paw has the AnimalID 4. In the table Animals, the record with the AnimalID 4 is Rolo. So the visit was for Rolo", [
        text(320, 38, "Who had the sore paw?", size=26, bold=True), text(148, 82, "Animals", size=22, bold=True), *grid(16, 96, [104, 160], [["AnimalID", "AnimalName"], ["1", "Biscuit"], ["2", "Misty"], ["3", "Pepper"], ["4", "Rolo"]], 44, 20, fills={(4, 0): AMBER[0], (4, 1): AMBER[0]}, right=(0,)),
        text(500, 82, "Visits", size=22, bold=True), *grid(376, 96, [108, 140], [["AnimalID", "Reason"], ["2", "Check-up"], ["4", "Sore paw"], ["1", "Check-up"]], 44, 20, fills={2: AMBER[0]}, right=(0,)),
        arrow("M374 206C320 206 336 294 290 294", color=AC),
        box(16, 344, 296, 116, AMBER, rx=12), text(164, 382, "Primary key", size=23, bold=True), text(164, 414, "A different number", size=20), text(164, 440, "in every record", size=20),
        box(328, 344, 296, 116, BLUE, rx=12), text(476, 382, "Foreign key", size=23, bold=True), text(476, 414, "Says which animal", size=20), text(476, 440, "the visit is about", size=20)])

    # 4. The same kind of data
    p = [text(320, 38, "Can you link these two fields?", size=26, bold=True), text(150, 82, "Primary key", size=21, bold=True), text(414, 82, "Foreign key", size=21, bold=True)]
    for i, (n1, t1, n2, t2, on) in enumerate((("AnimalID", "AutoNumber", "AnimalID", "Number, Long Integer", True), ("AnimalID", "AutoNumber", "PetNumber", "Number, Long Integer", True), ("AnimalID", "AutoNumber", "AnimalID", "Short Text", False))):
        y = 98 + i * 96
        p += [box(16, y, 238, 80, AMBER, rx=10), text(135, y + 33, n1, size=22, bold=True), text(135, y + 62, t1, size=19), f'<path d="M258 {y + 40}H294" stroke="{INK}" stroke-width="4"/>', box(298, y, 244, 80, BLUE, rx=10), text(420, y + 33, n2, size=22, bold=True), text(420, y + 62, t2, size=19), (good if on else cross)(588, y + 40, 1.5)]
    write("the-two-keys-must-match", "An AutoNumber links to a Number field with the size Long Integer, also when the field names are different. An AutoNumber does not link to a Short Text field", p + [
        box(16, 392, 608, 72, ("#f8fafc", "#94a3b8"), rx=12), text(320, 422, "The names can be different.", size=21, bold=True), text(320, 450, "The kind of data must be the same.", size=21, bold=True)])

    # 5. One to many
    p = [text(320, 38, "One animal, many visits", size=26, bold=True), text(116, 84, "One record", size=21, bold=True), text(456, 84, "Many records", size=21, bold=True), box(16, 178, 200, 118, AMBER, rx=12), text(116, 220, "Rolo", size=28, bold=True), text(116, 252, "Dog, 7 years", size=20), text(116, 280, "AnimalID 4", size=20)]
    for i, (d, why) in enumerate((("10-Feb-2026", "Sore paw"), ("31-Mar-2026", "Check-up"), ("5-May-2026", "Vaccination"))):
        y = 100 + i * 96
        p += [box(328, y, 296, 80, BLUE, rx=10), text(476, y + 34, d, size=22, bold=True), text(476, y + 63, f"{why}, AnimalID 4", size=19), arrow(f"M220 237C276 237 268 {y + 40} 318 {y + 40}", color=AC)]
    write("one-animal-many-visits", "Rolo has one record in the table Animals, with AnimalID 4. Three records in the table Visits have the AnimalID 4: a sore paw on 10 February, a check-up on 31 March and a vaccination on 5 May 2026", p + [
        box(16, 402, 608, 62, GREEN, rx=12), text(320, 441, "Each visit is for only one animal.", size=22, bold=True)])

    # 6. Where the foreign key goes
    write("where-the-foreign-key-goes", "Not good: the table Animals has the fields Visit1, Visit2 and Visit3. A fourth visit does not fit, and most boxes are empty. Good: the table Visits has a field AnimalID, and each visit is a new record", [
        text(320, 38, "Where does the foreign key go?", size=26, bold=True), cross(34, 78, 1.1), text(56, 86, "Visits in the table Animals", size=21, anchor="start", bold=True),
        *grid(16, 100, [122, 122, 122, 122], [["Name", "Visit1", "Visit2", "Visit3"], ["Rolo", "Sore paw", "Check-up", "Vaccination"], ["Bruno", "Sore paw", "", ""], ["Hazel", "", "", ""]], 40, 19, fills={(r, c): RED[0] for r, c in ((2, 2), (2, 3), (3, 1), (3, 2), (3, 3))}), text(568, 160, "Visit 4?", size=20, bold=True), text(568, 188, "No room", size=20),
        good(34, 296, 1.1), text(56, 304, "AnimalID in the table Visits", size=21, anchor="start", bold=True), *grid(16, 318, [96, 116, 160], [["VisitID", "AnimalID", "Reason"], ["2", "4", "Sore paw"], ["6", "4", "Check-up"], ["10", "4", "Vaccination"]], 36, 19, fills={(1, 1): GREEN[0], (2, 1): GREEN[0], (3, 1): GREEN[0]}, right=(0, 1)),
        box(404, 318, 220, 144, GREEN, rx=12), text(514, 360, "A new visit is", size=21, bold=True), text(514, 392, "a new record.", size=21, bold=True), text(514, 430, "There is always room.", size=19)])

    # 7. The Relationships window
    write("the-relationships-window", "The Relationships window shows the tables Animals and Visits as two boxes with their fields. The primary key of each table has a key sign. There is no line between them yet", [
        text(320, 38, "The Relationships window", size=26, bold=True), rect(16, 58, 608, 300, "#e2e8f0", LINE, 3, 10), f'<path d="M16 96V68a10 10 0 0 1 10-10h588a10 10 0 0 1 10 10v28z" fill="{AC}"/>', text(34, 84, "Relationships", size=20, anchor="start", fill="#ffffff", bold=True),
        *tbox(48, 116, 200, "Animals", ["AnimalID", "AnimalName", "Species", "Age", "Fee"], "AnimalID"), *tbox(392, 116, 200, "Visits", ["VisitID", "AnimalID", "VisitDate", "Reason", "Cost"], "VisitID"), text(320, 210, "no line", size=20, bold=True), text(320, 236, "yet", size=20, bold=True),
        box(16, 378, 608, 84, BLUE, rx=12), text(320, 412, "Each table is a box with its fields.", size=22, bold=True), text(320, 444, "The key sign shows the primary key.", size=21)])

    # 8. Drag, check, create
    write("drag-one-key-onto-the-other", "Step 1: drag AnimalID from the table Animals onto AnimalID in the table Visits. Step 2: check the two fields in the box Edit Relationships. Step 3: click Create. A line links the two tables", [
        text(320, 38, "Make a relationship", size=26, bold=True), text(16, 78, "1. Drag the primary key onto the foreign key", size=21, anchor="start", bold=True), *tbox(16, 92, 196, "Animals", ["AnimalID", "AnimalName"], "AnimalID", 34, 19, ("AnimalID",)), *tbox(428, 92, 196, "Visits", ["VisitID", "AnimalID"], "VisitID", 34, 19, ("AnimalID",)), arrow("M216 147C300 147 330 181 420 181", color=AC),
        text(16, 240, "2. Check the two fields", size=21, anchor="start", bold=True), rect(16, 254, 440, 130, "#ffffff", LINE, 3, 8), text(34, 284, "Edit Relationships", size=20, anchor="start", bold=True), text(34, 316, "Animals", size=19, anchor="start"), text(236, 316, "Visits", size=19, anchor="start"), rect(34, 326, 184, 42, AMBER[0], AMBER[1], 2, 4), text(46, 354, "AnimalID", size=20, anchor="start"), rect(236, 326, 184, 42, AMBER[0], AMBER[1], 2, 4), text(248, 354, "AnimalID", size=20, anchor="start"),
        text(478, 240, "3. Click Create", size=21, anchor="start", bold=True), box(490, 288, 122, 56, (AC, AC), rx=8), text(551, 324, "Create", size=23, bold=True, fill="#ffffff"),
        box(16, 402, 608, 62, GREEN, rx=12), text(320, 441, "Now a line links the two tables.", size=22, bold=True)])

    # 9. The signs on the line
    write("the-signs-on-the-line", "Without referential integrity, the line between Animals and Visits is thin and has no signs. With referential integrity, it is thick, with a 1 at the side of Animals and the sign for many at the side of Visits", [
        text(320, 38, "Look at the line", size=26, bold=True), text(320, 78, "Referential integrity is off", size=21, bold=True), *tbox(40, 92, 190, "Animals", ["AnimalID"], "AnimalID", 40, 20), *tbox(410, 92, 190, "Visits", ["AnimalID"], "", 40, 20), *link(230, 150, 410, 150, False), text(320, 134, "a plain line", size=20),
        text(320, 222, "Referential integrity is on", size=21, bold=True), *tbox(40, 236, 190, "Animals", ["AnimalID"], "AnimalID", 40, 20), *tbox(410, 236, 190, "Visits", ["AnimalID"], "", 40, 20), *link(230, 294, 410, 294), text(320, 342, "a thick line with signs", size=20),
        box(16, 360, 296, 102, AMBER, rx=12), text(56, 425, "1", size=44, bold=True), text(192, 404, "The one side:", size=21, bold=True), text(192, 436, "each animal once", size=20), box(328, 360, 296, 102, BLUE, rx=12), text(370, 426, "\u221e", size=48, bold=True), text(508, 404, "The many side:", size=21, bold=True), text(508, 436, "many visits", size=20)])

    # 10. What it stops
    p = [text(320, 38, "What does referential integrity stop?", size=26, bold=True)]
    for i, (a, b, c, on) in enumerate((("Add a visit for animal 12", "There is no animal 12.", "", False), ("Delete Rolo", "He still has 3 visits.", "", False), ("Add a visit for animal 4", "Animal 4 is Rolo.", "", True), ("Delete Hazel", "She has no visits.", "", True))):
        y = 62 + i * 82
        p += [box(16, y, 608, 70, GREEN if on else RED, rx=10), (good if on else cross)(52, y + 35, 1.3), text(88, y + 43, a, size=22, anchor="start", bold=True), text(372, y + 43, b, size=21, anchor="start")]
    write("what-referential-integrity-stops", "Access stops a visit for animal 12, because there is no animal 12. It stops you when you delete Rolo, because he still has 3 visits. A visit for animal 4 is fine, because that is Rolo. Deleting Hazel is fine, because she has no visits", p + [
        box(16, 396, 608, 68, BLUE, rx=12), text(320, 438, "First the animal, then its visits.", size=23, bold=True)])

    # 11. An orphan record
    write("an-orphan-record", "The table Animals has the records 1, 2, 3 and 4. A visit has the AnimalID 12, and no animal has that number. The visit is an orphan record: nobody knows which animal it is about", [
        text(320, 38, "A visit for nobody", size=26, bold=True), text(148, 82, "Animals", size=22, bold=True), *grid(16, 96, [104, 160], [["AnimalID", "AnimalName"], ["1", "Biscuit"], ["2", "Misty"], ["3", "Pepper"], ["4", "Rolo"]], 44, 20, right=(0,)),
        text(500, 82, "Visits", size=22, bold=True), *grid(376, 96, [108, 140], [["AnimalID", "Reason"], ["2", "Check-up"], ["4", "Sore paw"], ["12", "Check-up"]], 44, 20, fills={3: RED[0]}, right=(0,)),
        f'<path d="M372 250H330" fill="none" stroke="{RED[1]}" stroke-width="4" stroke-dasharray="10 8"/>', text(304, 262, "?", size=36, bold=True, fill=RED[1]), text(500, 306, "Animal 12 is not there.", size=20, bold=True),
        box(16, 344, 608, 116, RED, rx=12), text(320, 386, "Orphan record", size=24, bold=True), text(320, 424, "Its foreign key has no match in the other table.", size=21)])

    # 12. A query on two tables
    write("a-query-on-two-tables", "The query has the tables Animals and Visits, with a join line from AnimalID to AnimalID. The grid has AnimalName from Animals, and VisitDate and Reason from Visits. The row Table shows where each field comes from", [
        text(320, 38, "One question, two tables", size=26, bold=True), *tbox(96, 58, 180, "Animals", ["AnimalID", "AnimalName"], "AnimalID", 32, 19), *tbox(366, 58, 180, "Visits", ["AnimalID", "VisitDate", "Reason"], "", 32, 19), *link(276, 112, 366, 112), text(320, 160, "join line", size=19, bold=True),
        *[q for r, row in enumerate((("Field:", "AnimalName", "VisitDate", "Reason"), ("Table:", "Animals", "Visits", "Visits"), ("Show:", "", "", ""))) for q in grid(16, 212 + r * 44, [92, 172, 172, 172], [row], 44, 20, head=False, fills={(0, 0): "#e2e8f0", **({(0, 1): AMBER[0], (0, 2): BLUE[0], (0, 3): BLUE[0]} if r == 1 else {})})], *tick(194, 322, True), *tick(366, 322, True), *tick(538, 322, True),
        box(16, 362, 608, 100, BLUE, rx=12), text(320, 402, "The join line puts each visit", size=22, bold=True), text(320, 434, "beside the right animal.", size=22, bold=True)])

    # 13. Only the records that match
    write("only-records-that-match", "Animals has Misty 2, Rolo 4 and Hazel 7. Visits has two visits for animal 2 and one for animal 4. The result has Misty twice and Rolo once. Hazel has no visits, so she is not in the result", [
        text(320, 38, "Only the records that match", size=26, bold=True), text(126, 80, "Animals", size=21, bold=True), *grid(16, 92, [106, 124], [["AnimalID", "Name"], ["2", "Misty"], ["4", "Rolo"], ["7", "Hazel"]], 40, 19, fills={1: AMBER[0], 2: BLUE[0], 3: "#ffffff"}, right=(0,)),
        text(490, 80, "Visits", size=21, bold=True), *grid(348, 92, [106, 170], [["AnimalID", "Reason"], ["2", "Check-up"], ["4", "Sore paw"], ["2", "Vaccination"]], 40, 19, fills={1: AMBER[0], 2: BLUE[0], 3: AMBER[0]}, right=(0,)),
        arrow("M150 258L214 296", color=AC), arrow("M490 258L426 296", color=AC), text(320, 292, "Result", size=21, bold=True), *grid(172, 304, [130, 170], [["Name", "Reason"], ["Misty", "Check-up"], ["Misty", "Vaccination"], ["Rolo", "Sore paw"]], 40, 19, fills={1: AMBER[0], 2: AMBER[0], 3: BLUE[0]}),
        box(490, 304, 134, 160, RED, rx=12), text(557, 344, "Hazel", size=22, bold=True), text(557, 376, "has no", size=20), text(557, 402, "visits, so", size=20), text(557, 428, "she is not", size=20), text(557, 453, "there.", size=20)])

    # 14. The steps
    p = [text(320, 38, "Two tables, step by step", size=26, bold=True)]
    for i, (a, b, col) in enumerate((("Split the facts", "A table for each kind of thing", BLUE), ("Add a foreign key", "In the table on the many side", BLUE), ("Mend the data", "Every foreign key has a match", AMBER), ("Link the tables", "Drag key to key", GREEN), ("Switch the rule on", "Enforce Referential Integrity", GREEN), ("Ask questions", "A query on both tables", BLUE))):
        y = 58 + i * 68
        p += [box(16, y, 284, 58, col, rx=10), text(42, y + 38, str(i + 1), size=26, bold=True), text(66, y + 37, a, size=22, anchor="start", bold=True), text(318, y + 37, b, size=21, anchor="start")]
    write("two-tables-step-by-step", "1: split the facts, a table for each kind of thing. 2: add a foreign key in the table on the many side. 3: mend the data, so every foreign key has a match. 4: link the tables, drag key to key. 5: switch on Enforce Referential Integrity. 6: ask questions with a query on both tables", p)


def section_10():
    write("section-10-toy-library", "Two linked tables, Toys and Loans, on the left. Arrows go to a query, a form and a report on the right", [
        *tbox(16, 40, 150, "Toys", ["ToyID", "ToyName"], "ToyID", 38, 19, ("ToyID",)), *tbox(16, 200, 150, "Loans", ["LoanID", "ToyID"], "LoanID", 38, 19, ("ToyID",)),
        f'<path d="M166 97h26V295h-26" fill="none" stroke="{AC}" stroke-width="5"/>', text(178, 90, "1", size=22, bold=True), text(180, 320, "\u221e", size=26, bold=True),
        *[p for i, (a, b, col) in enumerate((("Query", "Not back yet", BLUE), ("Form", "Borrow a toy", AMBER), ("Report", "To bring back", GREEN))) for p in (
            arrow(f"M200 196L262 {76 + i * 96}", color=AC), box(272, 38 + i * 96, 192, 76, col, rx=10), text(368, 70 + i * 96, a, size=22, bold=True), text(368, 98 + i * 96, b, size=19))]], h=340, w=480)

    # 1. From the purpose to the fields
    p = [text(320, 38, "From a question to a field", size=26, bold=True), box(16, 58, 608, 78, AMBER, rx=12), text(320, 90, "Purpose", size=22, bold=True), text(320, 120, "Helpers plan walks and see who is coming.", size=20),
         text(170, 172, "People will ask", size=21, bold=True), text(494, 172, "So you need", size=21, bold=True)]
    for i, (a, b) in enumerate((("How long is the walk?", "Miles"), ("Is it easy or hard?", "Level"), ("Who is coming?", "WalkerName"), ("Who has not paid?", "Paid"))):
        y = 186 + i * 70
        p += [box(16, y, 308, 58, BLUE, rx=10), text(170, y + 37, a, size=21), arrow(f"M330 {y + 29}H366", color=AC), box(378, y, 246, 58, GREEN, rx=10), text(501, y + 37, b, size=22, bold=True)]
    write("from-a-question-to-a-field", "The purpose: helpers plan walks and see who is coming. How long is the walk? You need the field Miles. Is it easy or hard? Level. Who is coming? WalkerName. Who has not paid? Paid", p)

    # 2. A plan on paper
    write("a-database-plan", "A plan with two tables. Walks: WalkID, primary key, AutoNumber; WalkName, Short Text; Miles, Number; Level, Short Text. Signups: SignupID, primary key, AutoNumber; WalkID, foreign key, Number; WalkerName, Short Text; Paid, Yes/No. One walk has many sign-ups", [
        text(320, 38, "A database plan", size=26, bold=True),
        text(160, 82, "Walks", size=23, bold=True), *grid(16, 96, [138, 150], [["Field", "Data type"], ["WalkID", "AutoNumber"], ["WalkName", "Short Text"], ["Miles", "Number"], ["Level", "Short Text"]], 46, 20, fills={1: AMBER[0]}),
        text(480, 82, "Signups", size=23, bold=True), *grid(336, 96, [138, 150], [["Field", "Data type"], ["SignupID", "AutoNumber"], ["WalkID", "Number"], ["WalkerName", "Short Text"], ["Paid", "Yes/No"]], 46, 20, fills={1: AMBER[0], 2: BLUE[0]}),
        box(16, 346, 296, 52, AMBER, rx=10), text(164, 379, "Primary key", size=21, bold=True), box(328, 346, 296, 52, BLUE, rx=10), text(476, 379, "Foreign key", size=21, bold=True),
        box(16, 412, 608, 52, GREEN, rx=10), text(320, 445, "One walk has many sign-ups.", size=22, bold=True)])

    # 3. The order to build in
    p = [text(320, 38, "Build in this order", size=26, bold=True)]
    for i, (a, b, col) in enumerate((("Tables", "Fields, data types, primary keys", BLUE), ("Rules", "Lists, required fields, messages", BLUE), ("Relationship", "Primary key to foreign key", BLUE), ("Test data", "A few made-up records", AMBER), ("Real data", "All the records", GREEN))):
        y = 58 + i * 88
        p += [box(16, y, 608, 50, col, rx=10), text(44, y + 34, str(i + 1), size=26, bold=True), text(74, y + 33, a, size=22, anchor="start", bold=True), text(260, y + 33, b, size=21, anchor="start")]
        p += [arrow(f"M320 {y + 52}V{y + 82}", color=AC)] if i < 4 else []
    write("build-in-this-order", "1: make the tables with fields, data types and primary keys. 2: add the rules, such as lists, required fields and messages. 3: make the relationship. 4: type test data, a few made-up records. 5: type the real data", p)

    # 4. Test a rule
    p = [text(320, 38, "Test the rule with test data", size=26, bold=True), box(16, 58, 608, 76, BLUE, rx=12), text(320, 90, "Miles: Between 1 And 20", size=23, bold=True), text(320, 120, "Message: Type 1 to 20 miles.", size=20), text(120, 172, "You type", size=21, bold=True), text(430, 172, "Access should", size=21, bold=True)]
    for i, (a, b, on) in enumerate((("5", "save the record", True), ("20", "save it: 20 is included", True), ("0", "stop you, with the message", False), ("50", "stop you, with the message", False))):
        y = 186 + i * 70
        p += [box(16, y, 608, 58, GREEN if on else RED, rx=10), text(120, y + 39, a, size=26, bold=True), text(236, y + 37, b, size=21, anchor="start"), (good if on else cross)(588, y + 29, 1.2)]
    write("test-a-rule", "The rule for Miles is Between 1 And 20. Type 5: Access should save the record. Type 20: it should save it, because 20 is included. Type 0 or 50: Access should stop you and show the message", p)

    # 5. Data and information
    write("data-or-information", "Data: a table of sign-ups with walker names and tick boxes for Paid. A query asks who has not paid. Information: Ben and Finn have not paid yet", [
        text(320, 38, "From data to information", size=26, bold=True), text(136, 84, "Data", size=23, bold=True), *grid(16, 98, [140, 100], [["Name", "Paid"], ["Ana", ""], ["Ben", ""], ["Cara", ""], ["Finn", ""]], 46, 20),
        *[q for i, on in enumerate((True, False, True, False)) for q in tick(206, 167 + i * 46, on)], arrow("M262 212H298", color=AC), box(306, 160, 128, 104, BLUE, rx=12), text(370, 200, "Query", size=22, bold=True), text(370, 230, "Who has", size=19), text(370, 252, "not paid?", size=19), arrow("M438 212H474", color=AC),
        text(552, 142, "Information", size=21, bold=True), box(484, 160, 140, 104, GREEN, rx=12), text(554, 206, "Ben", size=23, bold=True), text(554, 240, "Finn", size=23, bold=True),
        box(16, 356, 608, 104, AMBER, rx=12), text(320, 398, "Data is facts.", size=23, bold=True), text(320, 434, "Information answers a question.", size=23, bold=True)])

    # 6. The expected result
    p = [text(320, 38, "Work out the answer first", size=26, bold=True), text(320, 74, "Which walks are shorter than 5 miles?", size=21), *grid(16, 92, [150, 90], [["WalkName", "Miles"], ["Lake Loop", "3"], ["Crow Hill", "7"], ["Mill Path", "4"], ["Pine Ridge", "6"], ["Sunset Walk", "2"]], 42, 20, fills={1: GREEN[0], 3: GREEN[0], 5: GREEN[0]}, right=(1,)),
         box(276, 92, 348, 74, AMBER, rx=12), text(450, 122, "Expected result", size=21, bold=True), text(450, 151, "You count 3 walks.", size=20)]
    for i, (a, b, on) in enumerate((("The query finds 3", "It agrees.", True), ("The query finds 6", "Look at the criteria.", False))):
        y = 184 + i * 86
        p += [box(276, y, 348, 74, GREEN if on else RED, rx=12), text(296, y + 32, a, size=21, anchor="start", bold=True), text(296, y + 60, b, size=20, anchor="start"), (good if on else cross)(590, y + 37, 1.3)]
    write("work-out-the-answer-first", "Which walks are shorter than 5 miles? In the table you count three: Lake Loop, Mill Path and Sunset Walk. This is the expected result. If the query finds 3, it agrees. If it finds 6, look at the criteria", p + [
        box(16, 372, 608, 90, BLUE, rx=12), text(320, 408, "Use a few records that you can count.", size=21, bold=True), text(320, 440, "Then trust the query with many.", size=21, bold=True)])

    # 7. A checklist before you share a report
    p = [text(320, 38, "Check before you share", size=26, bold=True), *sheet(16, 62, 286, 312, "Sign-up list"), *rlines(30, 112, [128, 130], [("h", ["Walk", "Walker"]), ("r", ["Crow Hill", "Ana Ruiz"]), ("r", ["Crow Hill", "Ben Cole"]), ("r", ["Lake Loop", "Finn Gray"]), ("r", ["Mill Path", "Eva Lind"]), ("e", ["4"])], 38, 20)]
    for i, s in enumerate(("The title is clear", "No word is cut off", "The order helps", "The count is right", "It fits on the page")):
        y = 62 + i * 64
        p += [box(318, y, 306, 54, GREEN, rx=10), good(348, y + 27, 1.1), text(376, y + 35, s, size=21, anchor="start")]
    write("check-before-you-share", "A report with the title Sign-up list and a checklist: the title is clear, no word is cut off, the order helps, the count is right, it fits on the page", p + [
        box(16, 396, 608, 66, BLUE, rx=12), text(320, 437, "A checklist helps you remember every check.", size=22, bold=True)])

    # 8. Back up and restore
    def file(x, y, w, name, col, note=""):
        return [box(x, y, w, 62, col, rx=10), text(x + w / 2, y + (28 if note else 38), name, size=19, bold=True)] + ([text(x + w / 2, y + 51, note, size=18)] if note else [])
    write("back-up-and-restore", "Back up: Access copies walking-club.accdb to walking-club_2026_05_20.accdb, with the date in the name. Keep it on a different drive. Restore: walking-club.accdb is damaged. Rename it, and give the backup the name walking-club.accdb", [
        text(320, 38, "Back up and restore", size=26, bold=True), text(16, 80, "Back up", size=22, anchor="start", bold=True), *file(16, 94, 220, "walking-club.accdb", BLUE, "your database"), arrow("M242 125H284", color=AC), *file(294, 94, 330, "walking-club_2026_05_20.accdb", GREEN, "the backup, with the date"),
        text(320, 188, "Keep the backup in another place, such as a USB drive.", size=20),
        f'<path d="M16 208H624" stroke="#94a3b8" stroke-width="2"/>', text(16, 242, "Restore", size=22, anchor="start", bold=True), *file(16, 256, 220, "walking-club.accdb", RED, "damaged"), arrow("M242 287H284", color=AC), *file(294, 256, 330, "walking-club-old.accdb", ("#f8fafc", "#94a3b8"), "1. Rename the damaged file"),
        *file(16, 334, 330, "walking-club_2026_05_20.accdb", GREEN, "the backup"), arrow("M352 365H388", color=AC), *file(398, 334, 226, "walking-club.accdb", BLUE, "2. Give it the old name"),
        box(16, 412, 608, 52, AMBER, rx=10), text(320, 445, "What you typed after the backup is not in it.", size=21, bold=True)])

    # 9. The whole database
    p = [text(320, 38, "A whole database, step by step", size=26, bold=True)]
    for i, (a, b, col) in enumerate((("Plan", "Purpose, questions, tables, keys", AMBER), ("Build", "Tables, rules, relationship", BLUE), ("Test", "Good and bad values", BLUE), ("Ask", "Queries that give information", GREEN), ("Show", "A form to type, a report to read", GREEN), ("Protect", "A backup in another place", AMBER))):
        y = 58 + i * 68
        p += [box(16, y, 196, 58, col, rx=10), text(42, y + 38, str(i + 1), size=26, bold=True), text(66, y + 37, a, size=22, anchor="start", bold=True), text(232, y + 37, b, size=21, anchor="start")]
    write("a-whole-database-step-by-step", "1: plan the purpose, questions, tables and keys. 2: build the tables, rules and relationship. 3: test with good and bad values. 4: ask with queries that give information. 5: show, with a form to type and a report to read. 6: protect the database with a backup in another place", p)


section_1()
section_2()
section_3()
section_4()
section_5()
section_6()
section_7()
section_8()
section_9()
section_10()
if __name__ == "__main__":
    print("drew", len(ALT), "diagrams")
