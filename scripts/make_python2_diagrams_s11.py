"""Draws the Section 11 (Final Project: the House Cup) SVG diagrams for Python Course 2 into images/python-course-2/.

Run:  python3 scripts/make_python2_diagrams_s11.py
Uses the shared helpers and look of scripts/make_python2_diagrams.py. The <title> of each picture is its alt text in section-11.json,
so run scripts/make_python2_section11.py first when an alt text changes.
"""
from make_python2_diagrams import (AMBER, BLUE, GREEN, GREY, LINE, PURPLE, RED, WHITE, arrow, box, code_panel, cross, diamond, lines2,
                                   mini_table, para, save, subroutine, term, text, tick)
from make_python2_section11 import SECTION

G, R = "#15803d", "#b91c1c"
ALT = {st["image"]["src"].split("/")[-1]: st["image"] for les in SECTION["lessons"] for st in les["steps"] if st.get("image")}


def draw(name, b):
    im = ALT[name + ".svg"]
    save(name + ".svg", im["alt"], b, h=im["height"])


def head(s, size=27):
    return text(320, 36, s, size, bold=True)


def criteria():
    b = [head("From the scenario to success criteria", 26)]
    b += [box(16, 64, 210, 344, GREY), text(121, 98, "Scenario", 24, bold=True)]
    for k, (h, c) in enumerate([("Red", RED), ("Blue", BLUE), ("Green", GREEN)]):
        b += [box(41, 120 + k * 66, 160, 52, c), text(121, 154 + k * 66, h, 24, bold=True)]
    b += [text(121, 350, "Students win", 20), text(121, 378, "points for a house", 20), arrow("M230 236H278")]
    for k, s in enumerate(["Keeps results in a file", "Adds a result, checks data", "Finds one student", "Shows house totals and winner", "Shows a sorted table"]):
        y = 64 + k * 71
        b += [box(286, y, 338, 58, WHITE), tick(312, y + 29, 12), text(334, y + 36, s, 18.5, anchor="start", bold=True)]
    draw("cup-criteria", b)


def structure():
    b = [box(210, 16, 220, 56, BLUE), text(320, 53, "House Cup", 27, bold=True)]
    b += [arrow("M320 74V98", head=False), arrow("M168 96H472", head=False)]
    for cx, name, sub, col in [(170, "load()", "once, at the start", PURPLE), (470, "menu loop", "until the user quits", AMBER)]:
        b += [arrow(f"M{cx} 94V124"), box(cx - 105, 128, 210, 76, col), text(cx, 161, name, 23, bold=True, mono=name != "menu loop"), text(cx, 189, sub, 19)]
    b += [arrow("M470 206V230", head=False), arrow("M74 228H568", head=False)]
    for k, name in enumerate(["add()", "find()", "totals()", "show()", "save()"]):
        cx = 76 + k * 122.5
        b += [arrow(f"M{cx} 226V254"), box(cx - 57, 258, 114, 48, GREEN), text(cx, 289, name, 20, bold=True, mono=True)]
    b += [text(320, 342, "The data: three parallel lists", 21, bold=True)]
    for k, name in enumerate(["names", "teams", "pts"]):
        b += [box(95 + k * 155, 356, 140, 48, GREY), text(165 + k * 155, 387, name, 23, bold=True, mono=True)]
    draw("cup-structure", b)


def stubs():
    b = [head("Stubs hold the place")]
    for x, t, done in [(16, "Day 1", ()), (226, "Lesson 3", ("add", "show")), (436, "Lesson 5", ("add", "find", "totals", "show", "save"))]:
        b += [box(x, 58, 188, 262, WHITE), text(x + 94, 90, t, 23, bold=True)]
        for k, n in enumerate(["add", "find", "totals", "show", "save"]):
            ok = n in done
            y = 104 + k * 42
            b += [box(x + 12, y, 164, 34, GREEN if ok else AMBER, rx=6, sw=2), text(x + 24, y + 24, n + "()", 18, anchor="start", bold=True, mono=True), text(x + 166, y + 24, "done" if ok else "to do", 17, anchor="end")]
    b += [arrow("M206 188H222"), arrow("M416 188H432")]
    b += [box(16, 338, 608, 46, GREY), text(320, 368, "The program runs the whole time", 22, bold=True)]
    draw("cup-stubs", b)


def main_flow():
    cx = 250
    b = [term(cx, 36, 150, 46), text(cx, 45, "START", 22, bold=True), arrow(f"M{cx} 61V80"), subroutine(cx, 108, 230, 48), text(cx, 116, "load()", 22, mono=True, bold=True),
         arrow(f"M{cx} 134V172"), subroutine(cx, 200, 230, 48), text(cx, 208, "menu()", 22, mono=True, bold=True), arrow(f"M{cx} 226V246"), para(cx, 274, 250, 50), text(cx, 282, "INPUT Choice", 21, bold=True),
         arrow(f"M{cx} 301V320"), diamond(cx, 376, 220, 104), text(cx, 384, "Choice = 6?", 21, bold=True), arrow(f"M{cx} 430V456"), text(cx + 16, 450, "Yes", 20, anchor="start", bold=True, fill=G),
         term(cx, 482, 290, 48), text(cx, 490, "\"Goodbye\", then STOP", 21, bold=True)]
    b += [arrow("M362 376H434"), text(396, 364, "No", 20, bold=True, fill=R), subroutine(528, 376, 180, 86, GREEN), text(528, 368, "Call one", 20, bold=True), text(528, 396, "procedure", 20, bold=True),
          arrow(f"M528 330V150H{cx}", head=False)]
    draw("cup-main-flow", b)


def file_lists():
    b = [head("One line, three lists")]
    b += [box(180, 58, 280, 54, GREY), text(320, 94, "Cy,Green,9", 27, bold=True, mono=True), text(470, 92, "one line", 19, anchor="start"), arrow("M320 114V146"), text(338, 140, "split(\",\")", 20, anchor="start", mono=True)]
    for k, (f, lst, col, vals) in enumerate([("Cy", "names", BLUE, ["Ana", "Ben", "Cy"]), ("Green", "teams", GREEN, ["Red", "Blue", "Green"]), ("9", "pts", AMBER, ["8", "6", "9"])]):
        x = 26 + k * 200
        c = x + 94
        b += [box(x, 152, 188, 50, col), text(c - 34, 184, f"p[{k}]", 20, mono=True, fill=LINE), text(c + 38, 185, f, 22, bold=True), arrow(f"M{c} 204V232"), text(c, 256, lst, 23, bold=True, mono=True)]
        for r, v in enumerate(vals):
            y = 266 + r * 46
            b += [box(x + 44, y, 130, 42, col if r == 2 else WHITE, rx=4, sw=2), text(x + 109, y + 29, v, 21, bold=r == 2, mono=True), text(x + 22, y + 29, str(r), 20, fill=LINE)]
    b += [text(320, 430, "All three are at index 2", 21, bold=True)]
    draw("cup-file-lists", b)


def checks():
    b = [head("Check first, then store")]
    for k, (n, l1, l2, col) in enumerate([("Name", "not empty,", "no comma", BLUE), ("House", "in the list", "houses", GREEN), ("Points", "a whole number", "from 0 to 10", AMBER)]):
        y = 62 + k * 100
        b += [box(16, y, 128, 78, col), text(80, y + 47, n, 24, bold=True), arrow(f"M148 {y + 39}H184"), box(192, y, 210, 78, WHITE), *lines2(297, y + 34, l1, l2, 21, bold=True), arrow(f"M406 {y + 39}H442"),
              box(450, y, 174, 78, GREEN), text(520, y + 47, "Store it", 22, bold=True), tick(592, y + 39, 13)]
    b += [box(16, 368, 608, 54, RED), text(320, 403, "Wrong? Show \"Invalid\" and ask again", 22, bold=True)]
    draw("cup-checks", b)


def points_line():
    b = [head("Which points are accepted?")]
    x = lambda n: 110 + n * 42
    b += [f'<rect x="{x(0) - 18}" y="120" width="{x(10) - x(0) + 36}" height="44" rx="8" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="3"/>', text(x(5), 106, "accepted: 0 to 10", 21, bold=True, fill=G)]
    b += [f'<path d="M40 142H600" stroke="{LINE}" stroke-width="3"/>']
    for n in range(-1, 12):
        b += [f'<circle cx="{x(n)}" cy="142" r="{9 if n in (-1, 0, 10, 11) else 5}" fill="{R if n in (-1, 11) else G}"/>', text(x(n), 190, str(n), 20, bold=n in (-1, 0, 10, 11))]
    for y, a, c, col in [(214, "Normal", "5", GREEN), (214, "Extreme", "0 and 10", GREEN), (290, "Boundary", "-1 and 11", RED), (290, "Abnormal", "ten", RED)]:
        px = 16 if a in ("Normal", "Boundary") else 328
        b += [box(px, y, 296, 62, col), text(px + 16, y + 40, a, 22, anchor="start", bold=True), text(px + 248, y + 40, c, 22, anchor="end", mono=True), (tick if col == GREEN else cross)(px + 274, y + 31, 10)]
    draw("cup-points-line", b)


def search():
    b = [head("Search for Cy")]
    b += mini_table(150, 60, ["i", "names[i]", "found"], [["0", "Ana", "False"], ["1", "Ben", "False"], ["2", "Cy", "True"]], [70, 150, 120], rh=48, size=21, hi_rows=[2])
    b += [cross(520, 132, 11), cross(520, 180, 11), tick(520, 228, 13)]
    b += [text(320, 290, "Use the same index in the other lists", 21, bold=True)]
    for k, (a, v, col) in enumerate([("names[2]", "Cy", BLUE), ("teams[2]", "Red", RED), ("pts[2]", "9", AMBER)]):
        b += [box(26 + k * 200, 308, 188, 72, col), text(120 + k * 200, 337, a, 19, mono=True), text(120 + k * 200, 367, v, 24, bold=True)]
    draw("cup-search", b)


def group_total():
    b = [head("The total for Red only")]
    b += mini_table(40, 60, ["name", "house", "points"], [["Ana", "Red", "8"], ["Ben", "Blue", "6"], ["Cy", "Green", "9"], ["Dee", "Red", "4"], ["Eli", "Blue", "7"]], [110, 110, 110], rh=46, size=20, hi_rows=[0, 3])
    b += [arrow("M374 129H424"), arrow("M374 267H424"), box(432, 104, 180, 50, RED), text(522, 137, "t = 0 + 8", 22, bold=True, mono=True), box(432, 242, 180, 50, RED), text(522, 275, "t = 8 + 4", 22, bold=True, mono=True),
          arrow("M522 158V238"), box(40, 354, 572, 50, GREY), text(326, 387, "Red total: 12. The other rows are not added", 21, bold=True)]
    draw("cup-group-total", b)


def tie():
    b = [head("A tie: two winners")]
    for k, (n, v, col) in enumerate([("Red", 12, RED), ("Blue", 13, BLUE), ("Green", 13, GREEN)]):
        y = 60 + k * 62
        b += [text(96, y + 33, n, 23, anchor="end", bold=True), box(110, y, v * 28, 48, col, rx=6), text(126, y + 33, str(v), 23, anchor="start", bold=True)]
        if v == 13:
            b += [tick(506, y + 24, 13), text(530, y + 32, "wins", 22, anchor="start", bold=True, fill=G)]
    b += [box(16, 262, 296, 74, AMBER), *lines2(164, 294, "Loop 1: find the", "best total, 13", 21, bold=True), arrow("M316 299H340"), box(348, 262, 276, 74, GREEN), *lines2(486, 294, "Loop 2: show every", "house with 13", 21, bold=True)]
    b += [box(16, 358, 608, 50, GREY), text(320, 391, "One loop shows only the first winner", 21, bold=True)]
    draw("cup-tie", b)


def swap_three():
    b = [head("Swap in all three lists")]
    for x, t, rows in [(16, "Before", [("Ben", "Blue", "6"), ("Cy", "Green", "9")]), (346, "After", [("Cy", "Green", "9"), ("Ben", "Blue", "6")])]:
        b += [text(x + 139, 76, t, 24, bold=True)]
        for c, name in enumerate(["names", "teams", "pts"]):
            b.append(text(x + 62 + c * 88, 110, name, 19, bold=True, mono=True))
        for r, row in enumerate(rows):
            y = 122 + r * 74
            b.append(text(x + 6, y + 36, str(r), 19, fill=LINE))
            for c, v in enumerate(row):
                b += [box(x + 21 + c * 88, y, 82, 54, AMBER if row[0] == "Cy" else BLUE, rx=4, sw=2), text(x + 62 + c * 88, y + 35, v, 20, bold=True)]
    b += [arrow("M306 186H338")]
    b += code_panel(120, 270, 400, 122, ["swap(names, i)", "swap(teams, i)", "swap(pts, i)"], size=20)
    b += [text(320, 420, "Cy still has Green and 9", 22, bold=True)]
    draw("cup-swap-three", b)


def saving():
    b = [head("Save writes, load reads")]
    b += [box(16, 64, 250, 200, BLUE), text(141, 98, "Memory", 24, bold=True)]
    for k, s in enumerate(["names", "teams", "pts"]):
        b += [box(56, 114 + k * 46, 170, 38, WHITE, rx=6, sw=2), text(141, 140 + k * 46, s, 20, bold=True, mono=True)]
    b += [box(374, 64, 250, 200, GREEN), text(499, 98, "results.txt", 23, bold=True, mono=True)]
    for k, s in enumerate(["Cy,Green,9", "Ana,Red,8", "Eli,Blue,7"]):
        b.append(text(499, 142 + k * 40, s, 21, mono=True))
    b += [arrow("M270 134H368"), text(319, 122, "save()", 20, bold=True, mono=True), arrow("M370 208H272"), text(319, 238, "load()", 20, bold=True, mono=True)]
    b += [box(16, 286, 250, 76, RED), *lines2(141, 318, "Lost when the", "program closes", 21, bold=True), box(374, 286, 250, 76, GREEN), *lines2(499, 318, "Kept for the", "next time", 21, bold=True)]
    b += [text(320, 398, "Write every student, because \"w\" removes the old lines", 20, bold=True)]
    draw("cup-save", b)


def testing():
    b = [box(16, 16, 608, 210, BLUE), text(320, 50, "Iterative testing: part by part", 25, bold=True)]
    for x, s in [(40, "Write a part"), (240, "Test it"), (440, "Fix it")]:
        b += [box(x, 74, 160, 58, WHITE), text(x + 80, 110, s, 21, bold=True)]
    b += [arrow("M202 103H234"), arrow("M402 103H434"), arrow("M520 134V176H120V138"), text(320, 206, "then the next part", 21, bold=True), arrow("M320 228V256")]
    b += [box(16, 262, 608, 142, GREEN), text(320, 297, "Final testing: the whole program", 25, bold=True)]
    for x, w, s in [(34, 84, "Add"), (150, 88, "Save"), (270, 88, "Quit"), (390, 214, "Open it again")]:
        b += [box(x, 322, w, 56, WHITE), text(x + w / 2, 357, s, 21, bold=True)]
    b += [arrow("M120 350H146"), arrow("M240 350H266"), arrow("M360 350H386")]
    draw("cup-testing", b)


def projects():
    b = [head("Choose one project")]
    for x, col, t, rows in [(16, AMBER, "Animal Shelter", ["animals.txt", "Cat, Dog, Rabbit", "Days: 0 to 365", "2 Count", "3 Longest"]), (328, PURPLE, "Book Swap Club", ["members.txt", "7A, 7B, 8A", "Books: 0 to 100", "2 Totals", "3 Top"])]:
        b += [box(x, 58, 296, 300, col), text(x + 148, 94, t, 25, bold=True)]
        for k, s in enumerate(rows):
            b += [box(x + 20, 112 + k * 47, 256, 39, WHITE, rx=6, sw=2), text(x + 148, 139 + k * 47, s, 20, bold=k > 2, mono=k == 0)]
    b += [box(16, 376, 608, 88, GREEN), *lines2(320, 412, "Both: load the file, menu loop, 1 Add with checks,", "4 Save, 5 Quit", 21, bold=True)]
    draw("cup-projects", b)


if __name__ == "__main__":
    todo = [criteria, structure, stubs, main_flow, file_lists, checks, points_line, search, group_total, tie, swap_three, saving, testing, projects]
    for f in todo:
        f()
    print("drew", len(todo), "of", len(ALT), "pictures")
