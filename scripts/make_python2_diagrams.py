"""Draws the SVG diagrams for Python Course 2 (Section 1, then Section 2 Working with Strings, and later sections) into images/python-course-2/.

Run:  python3 scripts/make_python2_diagrams.py
Same look as the Course 1 diagrams (images/python-course): white background, Arial text, thick lines, 640 wide.
Every diagram gets a <title> for screen readers; the lesson JSON carries the longer alt text.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "images" / "python-course-2"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#1e293b"
LINE = "#475569"
GREY = ("#e2e8f0", "#475569")
BLUE = ("#dbeafe", "#1d4ed8")
PURPLE = ("#ede9fe", "#6d28d9")
GREEN = ("#dcfce7", "#15803d")
AMBER = ("#fef3c7", "#b45309")
RED = ("#fee2e2", "#b91c1c")
WHITE = ("#ffffff", "#475569")
CODE_BG = "#0b1220"
MONO = "Consolas, 'DejaVu Sans Mono', monospace"


def svg(title, body, h=480, w=640):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, Helvetica, sans-serif">\n'
            f'  <title>{escape(title)}</title>\n'
            '  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{LINE}"/></marker></defs>\n'
            f'  <rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join("  " + b for b in body) + "\n</svg>\n")


def text(x, y, s, size=26, anchor="middle", fill=INK, bold=False, mono=False):
    fam = f' font-family="{MONO}"' if mono else ""
    wt = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{wt}{fam} xml:space="preserve">{escape(s)}</text>'


def box(x, y, w, h, col, rx=12, sw=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col[0]}" stroke="{col[1]}" stroke-width="{sw}"/>'


def term(cx, cy, w, h, col=GREY):
    return box(cx - w / 2, cy - h / 2, w, h, col, rx=h / 2)


def para(cx, cy, w, h, col=BLUE, skew=22):
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    pts = f"{x0 + skew},{y0} {x1},{y0} {x1 - skew},{y1} {x0},{y1}"
    return f'<polygon points="{pts}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>'


def diamond(cx, cy, w, h, col=AMBER):
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    return f'<polygon points="{pts}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>'


def subroutine(cx, cy, w, h, col=PURPLE):
    x, y = cx - w / 2, cy - h / 2
    return (box(x, y, w, h, col, rx=4) +
            f'<path d="M{x + 16} {y}V{y + h}M{x + w - 16} {y}V{y + h}" stroke="{col[1]}" stroke-width="3"/>')


def arrow(d, color=LINE, head=True):
    m = ' marker-end="url(#a)"' if head else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="4"{m}/>'


def code_panel(x, y, w, h, lines, size=22, label=None, pad=14, bands=None):
    """A dark code box with one line per list item. bands: {line number: colour} paints a light stripe behind a line."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{CODE_BG}"/>']
    lh = size * 1.45
    for n, line in enumerate(lines):
        ty = y + pad + size + n * lh
        if bands and n in bands:
            out.append(f'<rect x="{x + 4}" y="{ty - size}" width="{w - 8}" height="{lh}" rx="4" fill="{bands[n]}" fill-opacity="0.35"/>')
        out.append(text(x + pad, ty, line, size=size, anchor="start", fill="#e2e8f0", mono=True))
    return out


def save(name, title, body, h=480):
    (OUT / name).write_text(svg(title, body, h=h), encoding="utf-8")


def diagrams():
    # 1 The four stages
    b = []
    stages = [("1", "Analysis", "What must it do?", BLUE, 40, 40), ("2", "Design", "Plan the steps", PURPLE, 370, 40),
              ("3", "Coding", "Write the Python", GREEN, 370, 300), ("4", "Testing", "Does it work?", AMBER, 40, 300)]
    for n, name, sub, col, x, y in stages:
        b.append(box(x, y, 230, 140, col))
        b.append(f'<circle cx="{x + 32}" cy="{y + 34}" r="20" fill="{col[1]}"/>' + text(x + 32, y + 43, n, 26, fill="#ffffff", bold=True))
        b.append(text(x + 130, y + 52, name, 32, bold=True))
        b.append(text(x + 115, y + 100, sub, 24))
    b += [arrow("M272 110H366"), arrow("M485 184V296"), arrow("M368 370H274"), arrow("M155 296V184")]
    b += [text(320, 228, "Repeat until", 24, bold=True, fill=LINE), text(320, 258, "it works", 24, bold=True, fill=LINE)]
    save("life-cycle.svg", "The four stages of making a program as a cycle: analysis, design, coding and testing, then back round until it works", b)

    # 2 Input, process, output
    b = []
    for x, name, col, ex in [(20, "INPUT", BLUE, ["hours the", "bike is hired"]), (235, "PROCESS", GREEN, ["hours × 4", "= the price"]),
                             (450, "OUTPUT", PURPLE, ["show the", "price"])]:
        b.append(box(x, 40, 170, 80, col))
        b.append(text(x + 85, 93, name, 30, bold=True))
        b.append(box(x, 200, 170, 130, WHITE))
        b.append(text(x + 85, 255, ex[0], 25))
        b.append(text(x + 85, 292, ex[1], 25))
        b.append(f'<path d="M{x + 85} 122V196" stroke="{LINE}" stroke-width="4" stroke-dasharray="2 8" stroke-linecap="round"/>')
    b += [arrow("M192 80H231"), arrow("M407 80H446")]
    b += [text(320, 385, "Bike hire shop example", 24, fill=LINE, bold=True), text(320, 428, "Ask: what goes in? what must happen? what comes out?", 24)]
    save("input-process-output.svg", "Three boxes in a row: input, process and output, with a bike hire shop example: hours go in, hours times 4 gives the price, and the price comes out", b)

    # 3 Structure diagram
    b = [box(170, 20, 300, 64, BLUE), text(320, 62, "Cinema ticket booth", 28, bold=True)]
    groups = [(10, "Get the", "order", ["Ask for", "the age"], ["Ask for", "seats"]), (220, "Work out", "the price", ["Find the", "price"], ["Add up", "the cost"]),
              (430, "Show the", "receipt", ["Print the", "total"], ["Say", "thanks"])]
    for x, l1, l2, c1, c2 in groups:
        cx = x + 100
        b.append(arrow(f"M320 84V118H{cx}V146", head=True))
        b.append(box(x + 10, 150, 180, 84, PURPLE))
        b.append(text(cx, 188, l1, 25, bold=True))
        b.append(text(cx, 218, l2, 25, bold=True))
        for k, child in enumerate((c1, c2)):
            ccx = x + 48 + k * 104 + 2
            b.append(arrow(f"M{cx} 234V262H{ccx}V290", head=True))
            b.append(box(x + 2 + k * 104, 294, 96, 84, GREEN, rx=8))
            b.append(text(ccx, 330, child[0], 20))
            b.append(text(ccx, 358, child[1], 20))
    b += [text(320, 425, "Each box is a smaller job.", 24, bold=True), text(320, 458, "The boxes at the bottom are small enough to code.", 24)]
    save("structure-diagram.svg", "A structure diagram for a cinema ticket booth: the top box splits into three jobs, and each job splits into two small tasks", b)

    # 4 Abstraction
    b = [box(15, 20, 290, 380, GREY), box(335, 20, 290, 380, GREEN)]
    b += [text(160, 66, "In real life", 28, bold=True), text(480, 66, "The program keeps", 28, bold=True)]
    for k, s in enumerate(["colour of the box", "driver's name", "weather outside", "music in the shop"]):
        y = 130 + k * 66
        b.append(text(48, y, "✗", 30, fill="#b91c1c", bold=True) + text(80, y, s, 24, anchor="start"))
    for k, s in enumerate(["size", "toppings", "price"]):
        y = 130 + k * 66
        b.append(text(368, y, "✓", 30, fill="#15803d", bold=True) + text(400, y, s, 26, anchor="start", bold=True))
    b += [text(320, 445, "Abstraction: keep the details that matter, ignore the rest.", 23, bold=True)]
    save("abstraction.svg", "Abstraction for a pizza order program: the colour of the box, the driver's name, the weather and the music are ignored, and size, toppings and price are kept", b)

    # 5 Flowchart symbols
    b = []
    rows = [("Terminator", "start or end of the flowchart"), ("Process", "a calculation or an assignment"), ("Input / output", "get a value or show a value"),
            ("Decision", "a question with Yes and No"), ("Subroutine", "a procedure or function"), ("Flow line", "shows the order to follow")]
    for k, (name, desc) in enumerate(rows):
        cy = 46 + k * 76
        if k == 0:
            b += [term(100, cy, 150, 52), text(100, cy + 9, "START", 24, bold=True)]
        elif k == 1:
            b += [box(25, cy - 26, 150, 52, GREEN, rx=4), text(100, cy + 9, "Total ← 0", 22, mono=True)]
        elif k == 2:
            b += [para(100, cy, 160, 52), text(100, cy + 8, "INPUT Age", 21, mono=True)]
        elif k == 3:
            b += [diamond(100, cy, 150, 68), text(100, cy + 8, "Age > 12?", 19, mono=True)]
        elif k == 4:
            b += [subroutine(100, cy, 150, 52), text(100, cy + 8, "Total", 22, mono=True)]
        else:
            b += [arrow(f"M25 {cy}H170")]
        b += [text(215, cy - 2, name, 26, anchor="start", bold=True), text(215, cy + 26, desc, 22, anchor="start", fill=LINE)]
    save("flowchart-symbols.svg", "The six flowchart symbols: terminator, process, input and output, decision, subroutine and flow line, each with what it means", b)

    # 6 A small flowchart to read
    b = [term(320, 36, 160, 50), text(320, 45, "START", 24, bold=True), arrow("M320 62V96"),
         para(320, 125, 250, 58), text(320, 134, "INPUT Age", 24, mono=True), arrow("M320 154V178"),
         diamond(320, 238, 230, 112), text(320, 247, "Age >= 13 ?", 22, mono=True),
         arrow("M205 238H110V318", color="#15803d"), text(150, 222, "Yes", 26, fill="#15803d", bold=True),
         arrow("M435 238H530V318", color="#b91c1c"), text(490, 222, "No", 26, fill="#b91c1c", bold=True),
         para(110, 352, 210, 66, PURPLE), text(110, 346, "OUTPUT", 20, mono=True), text(110, 372, '"Welcome"', 20, mono=True),
         para(530, 352, 210, 66, PURPLE), text(530, 346, "OUTPUT", 20, mono=True), text(530, 372, '"Too young"', 20, mono=True),
         f'<path d="M110 385V412H320M530 385V412H320" fill="none" stroke="{LINE}" stroke-width="4"/>',
         arrow("M320 410V424"), term(320, 450, 160, 48), text(320, 459, "END", 24, bold=True)]
    save("flowchart-example.svg", "A flowchart that asks for an age: if the age is 13 or more it outputs Welcome, otherwise it outputs Too young, then it ends", b)

    # 7 Flowchart symbol to Python line
    b = []
    rows = [("para", "INPUT Age", "age = int(input())"), ("proc", "Total ← Total + 5", "total = total + 5"),
            ("dec", "Age >= 13 ?", "if age >= 13:"), ("para2", "OUTPUT Total", "print(total)")]
    for k, (kind, label, code) in enumerate(rows):
        cy = 70 + k * 105
        if kind == "para":
            b += [para(120, cy, 210, 62), text(120, cy + 8, label, 21, mono=True)]
        elif kind == "proc":
            b += [box(10, cy - 31, 220, 62, GREEN, rx=4), text(120, cy + 8, "Total ← Total + 5", 19, mono=True)]
        elif kind == "dec":
            b += [diamond(120, cy, 210, 86), text(120, cy + 8, label, 20, mono=True)]
        else:
            b += [para(120, cy, 210, 62, PURPLE), text(120, cy + 8, label, 21, mono=True)]
        b += [arrow(f"M238 {cy}H316")]
        b += [box(326, cy - 32, 300, 64, WHITE, rx=8)]
        b += [text(341, cy + 9, code, 23, anchor="start", mono=True, bold=True)]
    b += [text(320, 470, "One symbol becomes one or two lines of Python.", 23, bold=True)]
    save("flowchart-to-python.svg", "Four flowchart symbols and the Python each one becomes: input becomes input(), a process becomes an assignment, a decision becomes if, and output becomes print()", b)

    # 8 Symbols that differ between pseudocode and Python
    b = [box(10, 8, 620, 52, BLUE, rx=8), text(110, 44, "Meaning", 25, bold=True), text(320, 44, "Pseudocode", 25, bold=True), text(530, 44, "Python", 25, bold=True)]
    rows = [("store a value", "Score ← 5", "score = 5"), ("is equal to", "Score = 5", "score == 5"), ("is not equal to", "Score <> 5", "score != 5"),
            ("whole-number divide", "DIV(17, 5)", "17 // 5"), ("remainder", "MOD(17, 5)", "17 % 5"), ("comment", "// note", "# note")]
    for k, (m, p, y) in enumerate(rows):
        top = 72 + k * 62
        if k % 2 == 0:
            b.append(f'<rect x="10" y="{top}" width="620" height="56" rx="6" fill="#f1f5f9"/>')
        b += [text(24, top + 37, m, 22, anchor="start"), text(262, top + 37, p, 22, anchor="start", mono=True, bold=True), text(450, top + 37, y, 22, anchor="start", mono=True, bold=True)]
    b.append(text(320, 470, "Careful: = is not the same in both!", 23, bold=True, fill=LINE))
    save("symbol-translation.svg", "A table of six things written one way in Cambridge pseudocode and another way in Python: storing a value, equal to, not equal to, DIV, MOD and comments", b)

    # 9 WHILE test first, REPEAT test last
    b = [text(160, 36, "WHILE", 30, bold=True), text(480, 36, "REPEAT ... UNTIL", 30, bold=True),
         diamond(160, 130, 200, 96), text(160, 139, "x < 3 ?", 24, mono=True),
         arrow("M160 178V232", color="#15803d"), text(185, 212, "Yes", 22, anchor="start", fill="#15803d", bold=True),
         box(80, 236, 160, 60, GREEN), text(160, 274, "body", 26, bold=True),
         arrow("M80 266H34V130H58", color=LINE), f'<path d="M58 130H60" stroke="{LINE}" stroke-width="4"/>',
         arrow("M260 130H300", color="#b91c1c"), text(262, 112, "No", 22, anchor="start", fill="#b91c1c", bold=True),
         box(400, 70, 160, 60, GREEN), text(480, 108, "body", 26, bold=True),
         arrow("M480 130V176"), diamond(480, 240, 200, 96), text(480, 249, "x = 3 ?", 24, mono=True),
         arrow("M380 240H340V100H396", color="#b91c1c"), text(332, 226, "No", 22, anchor="end", fill="#b91c1c", bold=True),
         arrow("M480 288V338", color="#15803d"), text(500, 322, "Yes", 22, anchor="start", fill="#15803d", bold=True),
         box(400, 342, 160, 46, GREY), text(480, 374, "exit", 24, bold=True),
         text(160, 420, "Test first", 25, bold=True), text(160, 454, "May run 0 times", 23),
         text(480, 420, "Test last", 25, bold=True), text(480, 454, "Runs at least once", 23)]
    save("repeat-until.svg", "Two loop flowcharts: WHILE tests its condition before the body and may never run, REPEAT UNTIL tests after the body so it always runs at least once", b)

    # 10 CASE as if / elif
    pseudo = ["CASE OF Choice", '  1 : OUTPUT "Soup"', '  2 : OUTPUT "Pasta"', '  OTHERWISE OUTPUT "No"', "ENDCASE"]
    py = ["if choice == 1:", '    print("Soup")', "elif choice == 2:", '    print("Pasta")', "else:", '    print("No")']
    b = [text(160, 38, "Pseudocode", 26, bold=True), text(480, 38, "Python", 26, bold=True)]
    b += code_panel(12, 56, 298, 196, pseudo, size=18, bands={1: "#60a5fa", 2: "#4ade80", 3: "#fbbf24"})
    b += code_panel(330, 56, 298, 196, py, size=18, bands={0: "#60a5fa", 1: "#60a5fa", 2: "#4ade80", 3: "#4ade80", 4: "#fbbf24", 5: "#fbbf24"})
    b += [text(320, 306, "Same colour = same job", 25, bold=True),
          text(320, 358, "CASE OF picks one line to run,", 23), text(320, 390, "just like if / elif / else.", 23),
          text(320, 436, "OTHERWISE is the else.", 23, bold=True)]
    save("case-ladder.svg", "CASE OF in pseudocode next to if, elif and else in Python, with matching lines in the same colour: case 1, case 2 and otherwise", b)

    # 11 Data types in exam words
    b = [box(10, 10, 620, 56, BLUE, rx=8), text(110, 48, "Exam name", 24, bold=True), text(350, 48, "Example", 24, bold=True), text(540, 48, "Python", 24, bold=True)]
    rows = [("INTEGER", "42", "int"), ("REAL", "3.5", "float"), ("STRING", '"Hello"', "str"), ("CHAR", "'A'", "str"), ("BOOLEAN", "TRUE", "bool")]
    for k, (n, e, p) in enumerate(rows):
        top = 78 + k * 74
        if k % 2 == 0:
            b.append(f'<rect x="10" y="{top}" width="620" height="68" rx="6" fill="#f1f5f9"/>')
        b += [text(24, top + 44, n, 26, anchor="start", mono=True, bold=True), text(350, top + 44, e, 26, mono=True), text(450, top + 44, p, 24, anchor="start", mono=True, bold=True)]
    b.append(text(320, 470, "CHAR is one character. In Python it is a str of length 1.", 21, fill=LINE, bold=True))
    save("data-types-exam.svg", "The five exam data types and their Python types: INTEGER is int, REAL is float, STRING is str, CHAR is a one letter str and BOOLEAN is bool", b)

    # 12 DECLARE and CONSTANT
    b = [text(160, 34, "Pseudocode", 26, bold=True), text(480, 34, "Python", 26, bold=True)]
    b += code_panel(12, 50, 298, 64, ["DECLARE Score : INTEGER"], size=19)
    b += code_panel(330, 50, 298, 64, ["score = 0"], size=22)
    b += [text(320, 148, "DECLARE names a variable and its type first.", 23), text(320, 180, "Python has no DECLARE. The first = creates it.", 23, bold=True)]
    b += code_panel(12, 232, 298, 64, ["CONSTANT Rate ← 2.5"], size=19)
    b += code_panel(330, 232, 298, 64, ["RATE = 2.5"], size=22)
    b += [text(320, 330, "A CONSTANT never changes while the program runs.", 23), text(320, 362, "Python cannot lock it, so use CAPITALS as a promise.", 23, bold=True)]
    b += [box(40, 396, 560, 62, AMBER), text(320, 435, "Change it in one place and it changes everywhere.", 22, bold=True)]
    save("declare-constant.svg", "DECLARE and CONSTANT in pseudocode beside Python: Python has no DECLARE, and a constant is written in capital letters", b)

    # 13 RANDOM and ROUND
    b = []
    def bar(y, label, hi, mark, mark_label, ticks=None):
        x0, x1 = 60, 580
        out = [text(20, y - 52, label, 24, anchor="start", bold=True, mono=True),
               f'<path d="M{x0} {y}H{x1}" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>']
        for t in (ticks or [0, hi]):
            tx = x0 + (x1 - x0) * t / hi
            out += [f'<path d="M{tx} {y - 12}V{y + 12}" stroke="{LINE}" stroke-width="4"/>', text(tx, y + 40, str(t), 22)]
        mx = x0 + (x1 - x0) * mark / hi
        out += [f'<circle cx="{mx}" cy="{y}" r="14" fill="#f97316" stroke="#9a3412" stroke-width="3"/>', text(mx, y - 26, mark_label, 22, bold=True, fill="#9a3412")]
        return out
    b += bar(80, "RANDOM()", 1, 0.37, "0.37", [0, 1])
    b += bar(215, "RANDOM() * 5", 5, 1.85, "1.85", [0, 1, 2, 3, 4, 5])
    b += bar(350, "ROUND(RANDOM() * 5, 0)", 5, 2, "2", [0, 1, 2, 3, 4, 5])
    b += [text(320, 440, "* 5 stretches it, ROUND makes it whole,", 22), text(320, 470, "and + 1 makes a dice roll from 1 to 6.", 22, bold=True)]
    save("round-random.svg", "Number lines showing RANDOM() giving a number from 0 to 1, times 5 stretching it to between 0 and 5, and ROUND making it a whole number. Adding 1 gives a dice roll from 1 to 6", b)


def more_diagrams():
    # 14 Decomposition: one big problem splits into small jobs
    b = [box(20, 150, 210, 180, GREY), text(125, 225, "One big", 30, bold=True), text(125, 265, "problem", 30, bold=True)]
    for k, (y, col) in enumerate([(50, BLUE), (200, GREEN), (350, PURPLE)]):
        b += [arrow(f"M230 240C300 240 310 {y + 30} 376 {y + 30}"), box(380, y, 240, 60, col), text(500, y + 40, f"Small job {k + 1}", 26, bold=True)]
    b += [text(320, 440, "Small jobs are easier to write, test and fix.", 24, bold=True)]
    save("decomposition.svg", "Decomposition: one big problem is broken down into three small jobs that are each easier to write, test and fix", b)

    # 15 Structure diagram boxes become procedures
    b = [box(10, 20, 190, 60, PURPLE), text(105, 59, "Get the order", 22, bold=True), box(10, 110, 190, 60, PURPLE), text(105, 149, "Work out price", 22, bold=True),
         box(10, 200, 190, 60, PURPLE), text(105, 239, "Show receipt", 22, bold=True),
         arrow("M204 50H246"), arrow("M204 140H246"), arrow("M204 230H246")]
    lines = ["def get_order():", "    ...", "def work_out_price():", "    ...", "def show_receipt():", "    ...", "", "get_order()", "work_out_price()", "show_receipt()"]
    b += code_panel(250, 14, 380, 330, lines, size=21, bands={0: "#a78bfa", 2: "#a78bfa", 4: "#a78bfa", 7: "#4ade80", 8: "#4ade80", 9: "#4ade80"})
    b += [text(125, 330, "Each box", 24, bold=True), text(125, 360, "is a job", 24, bold=True),
          text(320, 400, "Purple: each job becomes a procedure.", 23, bold=True, fill="#6d28d9"), text(320, 436, "Green: the main program calls them in order.", 23, bold=True, fill="#15803d")]
    save("structure-to-code.svg", "Each box in the structure diagram becomes a procedure written with def, and the main program calls the procedures in order", b)

    # 16 A simple flowchart to follow: sweets
    b = [term(320, 36, 170, 50), text(320, 45, "START", 24, bold=True), arrow("M320 62V96"),
         para(320, 124, 280, 56), text(320, 132, "INPUT Sweets", 24, mono=True), arrow("M320 152V184"),
         box(180, 188, 280, 56, GREEN, rx=4), text(320, 225, "Cost ← Sweets * 3", 24, mono=True), arrow("M320 244V276"),
         para(320, 304, 280, 56, PURPLE), text(320, 312, "OUTPUT Cost", 24, mono=True), arrow("M320 332V366"),
         term(320, 392, 170, 50), text(320, 401, "END", 24, bold=True)]
    save("flowchart-sweets.svg", "A flowchart with five symbols in a line: START, input the number of sweets, work out the cost as sweets times 3, output the cost, END", b, h=440)

    # 17 FOR ... TO includes the last number, range() stops before it
    b = [text(20, 40, "FOR Count ← 1 TO 4", 27, anchor="start", mono=True, bold=True), text(20, 90, "counts:", 22, anchor="start", fill=LINE)]
    for k in range(1, 5):
        b += [box(140 + (k - 1) * 90, 62, 76, 60, GREEN), text(178 + (k - 1) * 90, 104, str(k), 30, bold=True)]
    b += [text(20, 190, "TO includes the last number.", 24, anchor="start", bold=True, fill="#15803d")]
    b += [text(20, 270, "for count in range(1, 5):", 27, anchor="start", mono=True, bold=True), text(20, 320, "counts:", 22, anchor="start", fill=LINE)]
    for k in range(1, 6):
        col = GREEN if k < 5 else GREY
        b += [box(140 + (k - 1) * 90, 292, 76, 60, col), text(178 + (k - 1) * 90, 334, str(k), 30, bold=True, fill=INK if k < 5 else "#64748b")]
    b += [text(538, 378, "stop", 22, fill=LINE, bold=True)]
    b += [text(20, 420, "range() stops just before the end number.", 24, anchor="start", bold=True, fill="#b91c1c"),
          text(20, 456, "To count to 4, write range(1, 5).", 24, anchor="start", bold=True)]
    save("for-to-range.svg", "FOR Count from 1 TO 4 counts 1, 2, 3 and 4, but Python range(1, 5) also counts 1, 2, 3 and 4 because it stops just before 5", b)

    # 18 IF ... THEN ... ELSE ... ENDIF next to if ... else
    pseudo = ["IF Mark >= 50", "  THEN", '    OUTPUT "Pass"', "  ELSE", '    OUTPUT "Try again"', "ENDIF"]
    py = ["if mark >= 50:", '    print("Pass")', "else:", '    print("Try again")']
    b = [text(160, 38, "Pseudocode", 26, bold=True), text(480, 38, "Python", 26, bold=True)]
    b += code_panel(12, 56, 298, 196, pseudo, size=18, bands={1: "#60a5fa", 2: "#60a5fa", 3: "#fbbf24", 4: "#fbbf24"})
    b += code_panel(330, 56, 298, 196, py, size=18, bands={1: "#60a5fa", 3: "#fbbf24"})
    b += [text(320, 306, "Same colour = same job", 25, bold=True),
          text(320, 358, "THEN lines are the indented lines under if.", 23), text(320, 392, "ELSE lines are the indented lines under else.", 23),
          text(320, 436, "Python uses colons and indents. No ENDIF.", 23, bold=True)]
    save("if-pseudo-python.svg", "IF, THEN, ELSE and ENDIF in pseudocode next to if and else in Python, with matching lines in the same colour", b)

    # 19 The same idea three ways
    b = [text(110, 30, "Flowchart", 24, bold=True), text(320, 30, "Pseudocode", 24, bold=True), text(530, 30, "Python", 24, bold=True),
         term(110, 80, 120, 40), text(110, 88, "START", 18, bold=True), arrow("M110 100V120"),
         para(110, 146, 150, 46), text(110, 153, "INPUT Name", 17, mono=True), arrow("M110 169V189"),
         para(110, 216, 150, 46, PURPLE), text(110, 223, "OUTPUT Name", 17, mono=True), arrow("M110 239V259"),
         term(110, 282, 120, 40), text(110, 290, "END", 18, bold=True)]
    b += code_panel(224, 50, 194, 130, ["INPUT Name", "OUTPUT Name"], size=18)
    b += code_panel(436, 50, 194, 130, ["name = input()", "print(name)"], size=18)
    b += [text(320, 360, "Three ways to write the same plan.", 26, bold=True), text(320, 400, "A flowchart is a picture. Pseudocode is plain text.", 23),
          text(320, 434, "Python is the program the computer runs.", 23)]
    save("same-idea-three-ways.svg", "The same plan written three ways: as a flowchart, as Cambridge pseudocode and as Python code. All three input a name and output it", b)


def flowchart_car_park():
    """The project flowchart: car park charge calculator (first hour free, 2 dollars per extra hour, never more than 10)."""
    b = [term(320, 36, 170, 52), text(320, 46, "START", 26, bold=True), arrow("M320 63V93"),
         para(320, 122, 290, 62), text(320, 131, "INPUT Hours", 25, mono=True), arrow("M320 154V190"),
         diamond(320, 244, 250, 108), text(320, 253, "Hours <= 1 ?", 24, mono=True),
         arrow("M195 244H110V312", color="#15803d"), text(150, 226, "Yes", 26, fill="#15803d", bold=True),
         arrow("M445 244H500V312", color="#b91c1c"), text(480, 226, "No", 26, fill="#b91c1c", bold=True),
         box(15, 316, 190, 66, GREEN, rx=4), text(110, 357, "Charge ← 0", 24, mono=True),
         box(380, 316, 240, 66, GREEN, rx=4), text(500, 345, "Charge ←", 23, mono=True), text(500, 372, "(Hours - 1) * 2", 23, mono=True),
         f'<path d="M110 382V418H320M500 382V418H320" fill="none" stroke="{LINE}" stroke-width="4"/>',
         arrow("M320 416V452"), diamond(320, 506, 250, 108), text(320, 515, "Charge > 10 ?", 24, mono=True),
         arrow("M195 506H110V574", color="#15803d"), text(150, 488, "Yes", 26, fill="#15803d", bold=True),
         arrow("M445 506H565V690H320", color="#b91c1c", head=False), text(490, 488, "No", 26, fill="#b91c1c", bold=True),
         box(15, 578, 190, 66, GREEN, rx=4), text(110, 619, "Charge ← 10", 24, mono=True),
         f'<path d="M110 644V690H320" fill="none" stroke="{LINE}" stroke-width="4"/>',
         arrow("M320 688V722"), para(320, 752, 290, 62, PURPLE), text(320, 761, "OUTPUT Charge", 25, mono=True),
         arrow("M320 783V812"), term(320, 838, 170, 52), text(320, 848, "END", 26, bold=True)]
    save("car-park-flowchart.svg", "A flowchart for a car park charge calculator: input the hours; if the hours are 1 or less the charge is 0, otherwise the charge is the hours minus 1, times 2; if the charge is more than 10 it becomes 10; then output the charge", b, h=870)


# ---------------------------------------------------------------------------------------------------------------
# Section 2: Working with Strings
# ---------------------------------------------------------------------------------------------------------------

def cells(x, y, s, cell=64, h=64, fills=None, size=30, space_label=False):
    """A row of boxes, one character per box, left edge x, top y. fills: {character number: colour pair}."""
    out = []
    for i, ch in enumerate(s):
        col = (fills or {}).get(i, GREY if ch == " " else WHITE)
        cx = x + i * cell
        out.append(box(cx, y, cell, h, col, rx=6))
        if ch == " ":
            if space_label:
                out.append(text(cx + cell / 2, y + h / 2 + 6, "space", 17, fill=LINE))
        else:
            out.append(text(cx + cell / 2, y + h / 2 + size * 0.36, ch, size, bold=True, mono=True))
    return out


def numbers(x, y, items, cell=64, size=22, fill=INK, bold=False):
    """Small numbers centred under (or over) each box of a row."""
    return [text(x + i * cell + cell / 2, y, str(t), size, fill=fill, bold=bold) for i, t in enumerate(items)]


def number_boxes(x, y, items, cell, h, col, size=24, hi=None, hicol=AMBER):
    out = []
    for i, t in enumerate(items):
        c = hicol if hi and i in hi else col
        out.append(box(x + i * cell, y, cell, h, c, rx=6))
        out.append(text(x + i * cell + cell / 2, y + h / 2 + size * 0.36, str(t), size, bold=True))
    return out


def chip(x, y, w, h, label, col, size=24, mono=False, bold=True):
    return [box(x, y, w, h, col, rx=10), text(x + w / 2, y + h / 2 + size * 0.35, label, size, bold=bold, mono=mono)]


def string_diagrams_1():
    # --- Lesson 1 ------------------------------------------------------------------------------------------
    # 1 A string is a row of characters
    s, cell = "ROBO-7", 76
    x0 = (640 - cell * len(s)) / 2
    fills = {0: BLUE, 1: BLUE, 2: BLUE, 3: BLUE, 4: AMBER, 5: GREEN}
    b = [text(320, 46, "A string is a row of characters", 28, bold=True)]
    b += [text(x0 - 24, 178, '"', 72, bold=True, fill=LINE), text(x0 + cell * len(s) + 24, 178, '"', 72, bold=True, fill=LINE)]
    b += cells(x0, 100, s, cell, cell, fills, 38)
    yb = 100 + cell + 24
    b.append(f'<path d="M{x0} {yb}V{yb + 18}H{x0 + cell * len(s)}V{yb}" fill="none" stroke="{LINE}" stroke-width="4"/>')
    b.append(text(320, yb + 58, "6 characters", 28, bold=True))
    for k, (col, name) in enumerate([(BLUE, "letters"), (AMBER, "symbols"), (GREEN, "digits")]):
        lx = 70 + k * 190
        b += [box(lx, 318, 34, 34, col, rx=6), text(lx + 48, 346, name, 24, anchor="start")]
    b += [text(320, 420, "A space is a character too.", 24, bold=True)]
    save("string-letters.svg", "A string drawn as a row of boxes inside quote marks. The string ROBO-7 has six characters: four letters, one symbol and one digit", b, h=450)

    # 2 Length counts every character
    s, cell = "Hi Zoe!", 70
    x0 = (640 - cell * len(s)) / 2
    b = [text(320, 42, 'How many characters are in "Hi Zoe!"?', 26, bold=True)]
    b += cells(x0, 80, s, cell, 70, {6: AMBER}, 36, space_label=True)
    for i in range(len(s)):
        b.append(f'<circle cx="{x0 + i * cell + cell / 2}" cy="188" r="21" fill="{BLUE[1]}"/>' + text(x0 + i * cell + cell / 2, 196, str(i + 1), 22, fill="#ffffff", bold=True))
    yb = 232
    b.append(f'<path d="M{x0} {yb}V{yb + 18}H{x0 + cell * len(s)}V{yb}" fill="none" stroke="{LINE}" stroke-width="4"/>')
    b += [text(320, 298, "The length is 7", 30, bold=True), text(320, 342, "The space and the ! count too.", 24)]
    b += [box(60, 372, 520, 60, GREEN), text(320, 411, 'len("Hi Zoe!")   →   7', 25, mono=True, bold=True)]
    save("string-length.svg", "The string Hi Zoe! drawn as seven boxes numbered one to seven. The space and the exclamation mark are counted, so the length is 7", b, h=455)

    # 3 Position (pseudocode) and index (Python)
    s, cell = "PLANET", 80
    x0 = 80
    b = [text(320, 36, "Two ways to count the same letters", 27, bold=True)]
    b += [text(x0, 84, "Pseudocode position: starts at 1", 22, anchor="start", bold=True, fill=PURPLE[1])]
    b += number_boxes(x0, 96, [1, 2, 3, 4, 5, 6], cell, 50, PURPLE, hi={2})
    b += cells(x0, 146, s, cell, 80, {2: AMBER}, 40)
    b += number_boxes(x0, 226, [0, 1, 2, 3, 4, 5], cell, 50, GREEN, hi={2})
    b += [text(x0, 306, "Python index: starts at 0", 22, anchor="start", bold=True, fill=GREEN[1])]
    b += [text(320, 372, "index = position − 1", 30, bold=True)]
    b += [text(320, 420, "Python:  word[2]", 24, mono=True), text(320, 456, "Pseudocode:  SUBSTRING(Word, 3, 1)", 24, mono=True)]
    save("index-positions.svg", "The word PLANET with two rows of numbers. Pseudocode positions run 1 to 6 above the letters. Python indexes run 0 to 5 below them. The letter A is position 3 and index 2", b, h=490)

    # 4 Counting from the end
    b = [text(320, 36, "Counting from the end", 28, bold=True)]
    b += [text(x0, 84, "Index from the start", 22, anchor="start", bold=True, fill=GREEN[1])]
    b += number_boxes(x0, 96, [0, 1, 2, 3, 4, 5], cell, 50, GREEN, hi={5})
    b += cells(x0, 146, s, cell, 80, {5: AMBER}, 40)
    b += number_boxes(x0, 226, [-6, -5, -4, -3, -2, -1], cell, 50, BLUE, hi={5})
    b += [text(x0, 306, "Index from the end: starts at -1", 22, anchor="start", bold=True, fill=BLUE[1])]
    b += [text(320, 372, "word[-1] is the last letter", 28, bold=True)]
    b += [text(320, 416, "word[len(word) - 1] is the same letter", 24)]
    save("negative-index.svg", "The word PLANET with Python indexes 0 to 5 counted from the start above the letters, and indexes minus 6 to minus 1 counted from the end below them. The last letter T is index 5 and index minus 1", b, h=450)

    # 5 IndexError
    s, cell = "PLANET", 80
    x0 = 40
    b = [text(520, 62, "word[6]", 28, mono=True, bold=True, fill="#b91c1c"), arrow("M520 76V132", color="#b91c1c")]
    b += cells(x0, 140, s, cell, 80, None, 40)
    b += [f'<rect x="{x0 + 6 * cell}" y="140" width="{cell}" height="80" rx="6" fill="{RED[0]}" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="8 6"/>', text(x0 + 6 * cell + cell / 2, 190, "?", 40, bold=True, fill=RED[1])]
    b += number_boxes(x0, 232, [0, 1, 2, 3, 4, 5, 6], cell, 46, GREEN, size=22)
    b += [box(x0 + 6 * cell, 232, cell, 46, RED, rx=6), text(x0 + 6 * cell + cell / 2, 263, "6", 22, bold=True)]
    b += [box(40, 312, 560, 64, RED), text(320, 353, "IndexError: string index out of range", 23, mono=True, bold=True)]
    b += [box(40, 392, 560, 64, GREEN), text(320, 433, "Last index = length − 1 = 6 − 1 = 5", 25, bold=True)]
    save("index-error.svg", "The word PLANET with indexes 0 to 5. Index 6 is drawn as a dashed red box with a question mark, because there is no letter there. Asking for word[6] gives an IndexError. The last index is the length minus 1", b, h=480)


def string_diagrams_2():
    # --- Lesson 2 ------------------------------------------------------------------------------------------
    s, cell = "pineapple", 62
    x0 = 41
    # 6 A slice window
    b = [text(320, 40, 'word[2:5] cuts out "nea"', 28, bold=True)]
    b += cells(x0, 150, s, cell, 70, {2: GREEN, 3: GREEN, 4: GREEN}, 34)
    b += numbers(x0, 262, range(9), cell, 24, fill=GREEN[1], bold=True)
    xs, xe = x0 + 2 * cell, x0 + 5 * cell
    b.append(f'<path d="M{xs} 108V238" stroke="#b91c1c" stroke-width="5"/><path d="M{xe} 108V238" stroke="#b91c1c" stroke-width="5" stroke-dasharray="10 6"/>')
    b += [text(xs, 90, "start 2", 24, bold=True, fill="#b91c1c"),
          text(xe, 90, "stop 5", 24, bold=True, fill="#b91c1c")]
    b += [text(x0 + 2 * cell + cell / 2, 298, "included", 22, fill=GREEN[1], bold=True), text(x0 + 5 * cell + cell / 2, 298, "left out", 22, fill="#b91c1c", bold=True)]
    b += [text(320, 380, "Length of the piece = stop − start = 3", 25, bold=True)]
    b += [box(160, 408, 320, 56, GREEN), text(320, 445, "word[2:5]   →   nea", 25, mono=True, bold=True)]
    save("slice-window.svg", "The word pineapple with indexes 0 to 8. A slice from index 2 to index 5 picks out the letters n, e and a. The start index 2 is included. The stop index 5 is not included. The piece has 3 characters", b, h=490)

    # 7 Slice shortcuts
    cell = 46
    x0 = (640 - cell * 9) / 2
    rows = [("word[:4]", "pine", {0, 1, 2, 3}), ("word[4:]", "apple", {4, 5, 6, 7, 8}), ("word[-3:]", "ple", {6, 7, 8})]
    b = []
    for k, (label, result, hi) in enumerate(rows):
        y = 20 + k * 124
        b += [text(x0, y + 28, label, 25, anchor="start", mono=True, bold=True), text(x0 + cell * 9, y + 28, result, 25, anchor="end", mono=True, bold=True, fill=GREEN[1])]
        b += cells(x0, y + 44, s, cell, 52, {i: GREEN for i in hi}, 26)
    b += [text(320, 420, "No start number: begin at the front.", 24), text(320, 454, "No stop number: go to the end.", 24)]
    save("slice-shortcuts.svg", "Three slices of the word pineapple. word[:4] gives pine, the first four letters. word[4:] gives apple, everything from index 4 to the end. word[-3:] gives ple, the last three letters", b, h=480)

    # 8 SUBSTRING to a slice
    cell = 62
    x0 = 41
    b = [text(x0, 30, "Position (pseudocode)", 21, anchor="start", bold=True, fill=PURPLE[1])]
    b += number_boxes(x0, 40, range(1, 10), cell, 46, PURPLE, size=22, hi={2, 3, 4, 5})
    b += cells(x0, 86, s, cell, 66, {2: AMBER, 3: AMBER, 4: AMBER, 5: AMBER}, 32)
    b += number_boxes(x0, 152, range(9), cell, 46, GREEN, size=22, hi={2, 3, 4, 5})
    b += [text(x0, 224, "Index (Python)", 21, anchor="start", bold=True, fill=GREEN[1])]
    b += [box(30, 262, 270, 62, PURPLE), text(165, 302, "SUBSTRING(Word, 3, 4)", 20, mono=True, bold=True), arrow("M304 293H334"), box(338, 262, 270, 62, GREEN), text(473, 302, "word[2:6]", 24, mono=True, bold=True)]
    b += [text(320, 384, "start index = Start − 1 = 3 − 1 = 2", 24), text(320, 424, "stop = start index + Length = 2 + 4 = 6", 24), text(320, 472, 'The piece is "neap"', 26, bold=True)]
    save("substring-to-slice.svg", "The word pineapple with pseudocode positions 1 to 9 above and Python indexes 0 to 8 below. SUBSTRING(Word, 3, 4) takes positions 3 to 6, which are the letters n, e, a and p. In Python this is the slice word[2:6]. Start index equals Start minus 1, and stop equals the start index plus the length", b, h=500)

    # 9 The last letters
    b = [text(320, 38, "The last 3 letters", 28, bold=True)]
    b += cells(x0, 62, s, cell, 66, {6: GREEN, 7: GREEN, 8: GREEN}, 32)
    b += numbers(x0, 168, range(-9, 0), cell, 22, fill=BLUE[1], bold=True)
    b += [text(320, 202, "negative index (counting from the end)", 21, fill=LINE)]
    b += [text(30, 248, "Python", 24, anchor="start", bold=True, fill=GREEN[1])]
    b += code_panel(30, 258, 580, 58, ['word[-3:]    →    "ple"'], size=25)
    b += [text(30, 360, "Cambridge pseudocode", 24, anchor="start", bold=True, fill=PURPLE[1])]
    b += code_panel(30, 370, 580, 122, ["Start ← LENGTH(Word) - 3 + 1", "OUTPUT SUBSTRING(Word, Start, 3)", "( Start is 9 - 3 + 1 = 7 )"], size=22)
    save("last-letters.svg", "The word pineapple with the last three letters ple highlighted and negative indexes minus 9 to minus 1 below. In Python the slice word[-3:] gives them. In pseudocode the start position is the length minus 3 plus 1, which is 7, then SUBSTRING takes 3 characters", b, h=516)


def string_diagrams_3():
    # --- Lesson 3 ------------------------------------------------------------------------------------------
    # 10 Joining strings
    b = [text(320, 36, "Concatenation: joining strings end to end", 26, bold=True)]
    b += chip(60, 66, 140, 70, "Good", BLUE, 32, mono=True) + [text(225, 112, "+", 40, bold=True)]
    b += chip(250, 66, 140, 70, '" "', GREY, 32, mono=True) + [text(415, 112, "+", 40, bold=True)]
    b += chip(440, 66, 140, 70, "luck", GREEN, 32, mono=True)
    b += [arrow("M130 138V166H320V196"), arrow("M320 138V196", head=False), arrow("M510 138V166H320V196", head=False)]
    b += chip(150, 200, 340, 76, "Good luck", GREEN, 36, mono=True)
    b += [text(320, 326, "A space is a character, so add it yourself.", 24)]
    b += [text(30, 372, "Python", 24, anchor="start", bold=True, fill=GREEN[1])]
    b += code_panel(30, 380, 270, 52, ['first + " " + second'], size=21)
    b += [text(330, 372, "Cambridge pseudocode", 24, anchor="start", bold=True, fill=PURPLE[1])]
    b += code_panel(330, 380, 280, 52, ['First & " " & Second'], size=21)
    save("joining-text.svg", "Three strings joined end to end: Good, a single space and luck make Good luck. Python joins strings with a plus sign. Cambridge pseudocode joins strings with an ampersand", b, h=460)

    # 11 Text and numbers
    b = [box(15, 16, 300, 214, BLUE), text(165, 56, "Strings: + joins", 26, bold=True),
         text(165, 112, '"5" + "3"', 30, mono=True, bold=True), text(165, 156, "↓", 30, bold=True), text(165, 204, '"53"', 32, mono=True, bold=True, fill=BLUE[1]),
         box(325, 16, 300, 214, GREEN), text(475, 56, "Numbers: + adds", 26, bold=True),
         text(475, 112, "5 + 3", 30, mono=True, bold=True), text(475, 156, "↓", 30, bold=True), text(475, 204, "8", 32, mono=True, bold=True, fill=GREEN[1])]
    b += [box(15, 258, 300, 150, RED), text(165, 296, "Text + number", 25, bold=True), text(165, 338, '"Score: " + 7', 24, mono=True, bold=True),
          text(165, 384, "TypeError", 26, bold=True, fill=RED[1])]
    b += [box(325, 258, 300, 150, GREEN), text(475, 296, "Change it with str()", 25, bold=True), text(475, 338, '"Score: " + str(7)', 23, mono=True, bold=True),
          text(475, 384, "Score: 7", 26, bold=True, fill=GREEN[1], mono=True)]
    b += [text(320, 446, "str() turns a number into a string.", 24, bold=True)]
    save("str-vs-number.svg", "On the left, plus joins strings, so the strings 5 and 3 make 53. On the right, plus adds numbers, so 5 plus 3 makes 8. Below, joining the text Score and the number 7 is a TypeError, but joining it with str of 7 gives Score: 7", b, h=470)

    # 12 upper() and lower()
    b = chip(170, 20, 300, 76, 'name = "zoe Khan"', GREY, 24, mono=True)
    b += [arrow("M250 98V124H160V150"), arrow("M390 98V124H480V150")]
    b += [text(160, 172, "name.lower()", 22, mono=True, bold=True), text(480, 172, "name.upper()", 22, mono=True, bold=True)]
    b += chip(20, 190, 280, 76, '"zoe khan"', BLUE, 28, mono=True) + chip(340, 190, 280, 76, '"ZOE KHAN"', GREEN, 28, mono=True)
    b += [text(160, 306, "LCASE(Name)", 21, mono=True, fill=PURPLE[1], bold=True), text(480, 306, "UCASE(Name)", 21, mono=True, fill=PURPLE[1], bold=True)]
    b += [box(60, 344, 520, 76, WHITE), text(320, 376, "The original is not changed.", 25, bold=True), text(320, 408, 'name is still "zoe Khan"', 23, mono=True)]
    save("upper-lower.svg", "The string zoe Khan goes through lower to make zoe khan and through upper to make ZOE KHAN. The pseudocode names are LCASE and UCASE. The original string is not changed", b, h=450)

    # 13 Compare without worrying about case
    b = []
    for k, w in enumerate(["YES", "Yes", "yes"]):
        y = 30 + k * 100
        b += chip(20, y, 150, 60, f'"{w}"', BLUE, 26, mono=True)
    b += [arrow("M172 60H198V135H226"), arrow("M172 160H226"), arrow("M172 260H198V185H226")]
    b += chip(230, 100, 180, 120, ".lower()", PURPLE, 28, mono=True)
    b += [arrow("M412 160H466")]
    b += chip(470, 124, 150, 72, '"yes"', GREEN, 30, mono=True)
    b += code_panel(40, 336, 560, 56, ['answer.lower() == "yes"    →    True'], size=24)
    b += [text(320, 440, "Capital letters no longer matter.", 26, bold=True)]
    save("compare-case.svg", "The answers YES, Yes and yes all go through lower and come out as yes. Then answer.lower() == yes is True for all three, so capital letters no longer matter", b, h=470)

    # 14 f-string slots
    b = code_panel(30, 20, 580, 60, ['print(f"{name} paid ${price:.2f}")'], size=24)
    b += [text(30, 120, "Each pair of curly brackets is a slot.", 24, anchor="start", bold=True)]
    b += chip(30, 146, 250, 62, "{name}", AMBER, 26, mono=True) + [arrow("M356 177H290", head=True)] + chip(360, 146, 250, 62, 'name = "Zoe"', GREEN, 24, mono=True)
    b += chip(30, 232, 250, 62, "{price:.2f}", AMBER, 26, mono=True) + [arrow("M356 263H290", head=True)] + chip(360, 232, 250, 62, "price = 3.5", GREEN, 24, mono=True)
    b += [text(320, 332, ".2f means 2 decimal places", 24)]
    b += [text(320, 384, "The program shows", 24), box(130, 400, 380, 64, GREEN), text(320, 442, "Zoe paid $3.50", 29, mono=True, bold=True)]
    save("fstring-slots.svg", "An f-string with two slots. The slot name is filled with Zoe. The slot price with the format .2f is filled with 3.5 shown to 2 decimal places as 3.50. The program shows Zoe paid $3.50", b, h=490)


def string_diagrams_4():
    # --- Lesson 4 ------------------------------------------------------------------------------------------
    # 15 for letter in word
    b = []
    for k, (ch, rnd) in enumerate([("C", 1), ("A", 2), ("T", 3)]):
        y = 20 + k * 140
        b += [text(30, y + 54, f"Round {rnd}", 26, anchor="start", bold=True)]
        b += cells(190, y, "CAT", 70, 70, {k: GREEN}, 36)
        b += [text(420, y + 44, f'letter = "{ch}"', 25, anchor="start", mono=True, bold=True)]
    b += [text(320, 458, "The loop ends after the last letter.", 26, bold=True)]
    save("loop-over-letters.svg", "A for loop over the word CAT. In round 1 the variable letter is C, in round 2 it is A, and in round 3 it is T. The loop then ends", b, h=490)

    # 16 loop by index
    b = code_panel(20, 16, 600, 56, ["for i in range(len(word)):"], size=25)
    b += code_panel(20, 88, 600, 56, ["FOR Index ← 1 TO LENGTH(Word)"], size=25)
    b += chip(20, 172, 292, 48, "Python: index i", GREEN, 23) + chip(328, 172, 292, 48, "Pseudocode: position", PURPLE, 23)
    for k, ch in enumerate("CAT"):
        y = 232 + k * 62
        b += [box(20, y, 292, 52, WHITE, rx=8), text(166, y + 34, f'i = {k}     word[{k}] = "{ch}"', 20, mono=True, bold=True)]
        b += [box(328, y, 292, 52, WHITE, rx=8), text(474, y + 34, f'Index = {k + 1}     "{ch}"', 22, mono=True, bold=True)]
    b += [text(320, 458, "Same letters, different counting.", 26, bold=True)]
    save("loop-by-index.svg", "Looping by position over the word CAT. In Python the loop variable i counts 0, 1, 2 and word[i] gives C, A, T. In pseudocode the loop variable Index counts 1, 2, 3 and SUBSTRING gives the same letters", b, h=490)

    # 17 Counting letters
    s, cell, x0 = "pepper", 80, 80
    b = [text(320, 40, 'Counting the letter "p"', 27, bold=True)]
    b += cells(x0, 70, s, cell, 80, {0: AMBER, 2: AMBER, 3: AMBER}, 40)
    for i, v in enumerate([1, 1, 2, 3, 3, 3]):
        cx = x0 + i * cell + cell / 2
        b.append(f'<circle cx="{cx}" cy="212" r="26" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="3"/>' + text(cx, 221, str(v), 26, bold=True))
        b.append(arrow(f"M{cx} 152V180", color=LINE))
    b += [text(320, 276, "count after each letter", 24, fill=LINE, bold=True)]
    b += [box(40, 312, 560, 56, GREY), text(320, 349, 'if letter == "p":', 24, mono=True, bold=True)]
    b += [text(320, 420, "count = 3", 32, bold=True, mono=True, fill=BLUE[1])]
    save("count-letters.svg", "The word pepper with the three letters p highlighted. The count after each letter is 1, 1, 2, 3, 3, 3, so the final count is 3", b, h=450)

    # 18 Build a new string
    b = [text(320, 34, 'Hide the letter "o" in "robot"', 26, bold=True)]
    b += [text(60, 82, "letter", 21, bold=True, anchor="start", fill=LINE), text(210, 82, "hidden after this letter", 21, bold=True, anchor="start", fill=LINE)]
    rows = [("", '""', "start with an empty string", GREY), ("r", '"r"', "add r", BLUE), ("o", '"r*"', "o is hidden, add *", AMBER), ("b", '"r*b"', "add b", BLUE), ("o", '"r*b*"', "o is hidden, add *", AMBER), ("t", '"r*b*t"', "add t", BLUE)]
    for k, (ch, res, note, col) in enumerate(rows):
        y = 96 + k * 64
        if ch:
            b += [box(50, y, 70, 52, col, rx=8), text(85, y + 36, ch, 28, mono=True, bold=True), arrow(f"M124 {y + 26}H168")]
        b += [box(172, y, 200, 52, WHITE if k < 5 else GREEN, rx=8), text(272, y + 35, res, 25, mono=True, bold=True), text(388, y + 34, note, 20, anchor="start", fill=INK)]
    save("build-string.svg", "Building a new string from the word robot, one letter at a time. It starts empty, then becomes r, r*, r*b, r*b* and finally r*b*t, because each letter o is replaced by a star", b, h=510)

    # 19 Build backwards
    b = [text(320, 36, "Add each letter to the front", 27, bold=True)]
    b += [text(60, 84, "letter", 21, bold=True, anchor="start", fill=LINE), text(200, 84, "backwards = letter + backwards", 21, bold=True, anchor="start", fill=LINE)]
    rows = [("", 'start: ""', "", GREY), ("c", '"c" + ""', '"c"', BLUE), ("a", '"a" + "c"', '"ac"', BLUE), ("t", '"t" + "ac"', '"tac"', GREEN)]
    for k, (ch, calc, res, col) in enumerate(rows):
        y = 100 + k * 76
        if ch:
            b += [box(50, y, 70, 58, col, rx=8), text(85, y + 40, ch, 30, mono=True, bold=True)]
        b += [box(150, y, 220, 58, WHITE if res else GREY, rx=8), text(260, y + 38, calc, 24, mono=True, bold=True)]
        if res:
            b += [arrow(f"M374 {y + 29}H420"), box(424, y, 180, 58, col, rx=8), text(514, y + 40, res, 27, mono=True, bold=True)]
    b += [text(320, 440, 'The word "cat" comes out as "tac".', 25, bold=True)]
    save("reverse-build.svg", "Building a reversed string. Start with an empty string. Join c in front to make c, then a in front to make ac, then t in front to make tac, so cat becomes tac", b, h=470)


def string_diagrams_5():
    # --- Lesson 5 ------------------------------------------------------------------------------------------
    cell = 40
    # 20 The in test
    b = []
    for k, (mail, hi, ans) in enumerate([("zoe@school.org", {3}, True), ("zoeschool.org", set(), False)]):
        y = 18 + k * 200
        x0 = (640 - cell * len(mail)) / 2
        b += [text(x0, y + 24, f'email = "{mail}"', 22, anchor="start", mono=True, bold=True)]
        b += cells(x0, y + 40, mail, cell, 46, {i: AMBER for i in hi}, 22)
        col = GREEN if ans else RED
        b += [box(120, y + 106, 400, 56, col), text(320, y + 143, f'"@" in email   →   {ans}', 25, mono=True, bold=True)]
    b += [text(320, 440, "in gives True or False.", 25, bold=True)]
    save("in-test.svg", 'Two emails tested with the word in. The email zoe@school.org contains an at sign, so "@" in email is True. The text zoeschool.org has no at sign, so "@" in email is False', b, h=470)

    # 21 find
    s, cell, x0 = "pineapple", 62, 41
    b = [text(320, 40, 'word.find("app")', 28, mono=True, bold=True)]
    b += cells(x0, 70, s, cell, 70, {4: GREEN, 5: GREEN, 6: GREEN}, 34)
    b += numbers(x0, 178, range(9), cell, 24, fill=GREEN[1], bold=True)
    b += [arrow(f"M{x0 + 4 * cell + 31} 232V196", color="#15803d"), text(x0 + 4 * cell + 31, 262, "app starts at index 4", 23, bold=True, fill=GREEN[1])]
    b += [text(320, 340, 'word.find("z")', 28, mono=True, bold=True)]
    b += [box(160, 360, 320, 64, RED), text(320, 402, "-1   (not found)", 27, mono=True, bold=True)]
    save("find-position.svg", "The word pineapple. Calling find with app gives 4, the index where app starts. Calling find with z gives minus 1, which means not found", b, h=450)

    # 22 count and replace
    cell, x0 = 52, 8
    s = "see you soon"
    os_ = {5, 9, 10}
    b = [text(320, 38, 'text.count("o")   →   3', 27, mono=True, bold=True)]
    b += cells(x0, 56, s, cell, 56, {i: AMBER for i in os_}, 26)
    b += [text(320, 160, "↓", 30, bold=True), text(320, 214, 'text.replace("o", "0")', 27, mono=True, bold=True)]
    new = s.replace("o", "0")
    b += cells(x0, 234, new, cell, 56, {i: GREEN for i in os_}, 26)
    b += [box(60, 332, 520, 76, WHITE), text(320, 364, "replace gives a new string.", 25, bold=True), text(320, 396, "The old string is not changed.", 23)]
    save("count-replace.svg", 'The string see you soon has three letter o characters, so count of o is 3. Replace swaps every o for a zero and gives the new string see y0u s00n. The old string is not changed', b, h=440)

    # 23 split and join
    b = code_panel(30, 16, 580, 58, ['line = "Ana,12,9,15"'], size=25)
    b += [arrow("M320 78V128"), text(332, 108, 'line.split(",")', 23, mono=True, bold=True, anchor="start")]
    for k, item in enumerate(["Ana", "12", "9", "15"]):
        x = 30 + k * 150
        b += [box(x, 134, 130, 62, BLUE if k == 0 else GREEN, rx=8), text(x + 65, 174, f'"{item}"', 25, mono=True, bold=True), text(x + 65, 226, str(k), 22, fill=GREEN[1], bold=True)]
    b += [text(320, 262, "a list of 4 strings", 24, fill=LINE, bold=True)]
    b += [arrow("M320 280V332"), text(332, 314, '" - ".join(parts)', 23, mono=True, bold=True, anchor="start")]
    b += [box(100, 340, 440, 64, GREEN), text(320, 382, '"Ana - 12 - 9 - 15"', 25, mono=True, bold=True)]
    save("split-join.svg", 'The string Ana,12,9,15 is cut by split on the comma into a list of four strings: Ana, 12, 9 and 15, with indexes 0 to 3. The join method puts the list back together with a dash between the items to make Ana - 12 - 9 - 15', b, h=430)


def string_diagrams_6():
    # --- Lesson 6 ------------------------------------------------------------------------------------------
    # 24 Mask the word
    s, cell, x0 = "robot", 80, 130
    b = [text(320, 36, 'guessed = "ob"', 27, mono=True, bold=True)]
    b += [text(10, 112, "secret", 20, anchor="start", bold=True)] + cells(x0, 70, s, cell, 70, None, 36)
    ins = [False, True, True, True, False]
    b += [text(10, 214, "in guessed?", 19, anchor="start", bold=True)]
    for i, yes in enumerate(ins):
        b += [box(x0 + i * cell + 6, 188, cell - 12, 44, GREEN if yes else RED, rx=8), text(x0 + i * cell + cell / 2, 218, "Yes" if yes else "No", 23, bold=True)]
        b += [arrow(f"M{x0 + i * cell + cell / 2} 144V184")]
    b += [text(10, 332, "shown", 20, anchor="start", bold=True)] + cells(x0, 290, "_obo_", cell, 70, {1: GREEN, 2: GREEN, 3: GREEN}, 36)
    for i in range(5):
        b += [arrow(f"M{x0 + i * cell + cell / 2} 236V286")]
    b += [text(320, 420, "Yes: show the letter.   No: show _", 24, bold=True)]
    save("mask-word.svg", 'The secret word robot with the guessed letters o and b. Each letter is tested with in guessed. The letters r and t are not guessed, so they show as an underscore. The letters o, b and o are guessed, so they show as themselves. The word shown is _obo_', b, h=450)

    # 25 Plan for the word guess game
    X, R = 225, 505
    b = [term(X, 34, 150, 48), text(X, 43, "START", 24, bold=True), arrow(f"M{X} 58V92"),
         box(X - 165, 94, 330, 74, GREEN, rx=4), text(X, 122, 'secret ← "robot"', 22, mono=True), text(X, 152, 'guessed ← ""', 22, mono=True), arrow(f"M{X} 168V202"),
         box(X - 180, 204, 360, 84, GREEN, rx=4), text(X, 236, "Build shown: each letter", 22, mono=True), text(X, 266, "if guessed, else _", 22, mono=True), arrow(f"M{X} 288V322"),
         para(X, 350, 270, 56, PURPLE), text(X, 358, "OUTPUT shown", 22, mono=True), arrow(f"M{X} 378V412"),
         diamond(X, 470, 270, 112), text(X, 478, "shown = secret ?", 21, mono=True),
         arrow(f"M{X} 526V572", color="#15803d"), text(X + 42, 556, "Yes", 24, fill="#15803d", bold=True),
         para(X, 602, 270, 56, PURPLE), text(X, 610, "OUTPUT You got it", 20, mono=True), arrow(f"M{X} 630V664"),
         term(X, 690, 150, 48), text(X, 699, "END", 24, bold=True),
         arrow(f"M{X + 135} 470H{R}V518", color="#b91c1c"), text(X + 175, 452, "No", 24, fill="#b91c1c", bold=True),
         para(R, 552, 220, 64, BLUE), text(R, 560, "INPUT guess", 21, mono=True), arrow(f"M{R} 584V626"),
         box(R - 110, 628, 220, 68, GREEN, rx=4), text(R, 656, "guessed ←", 20, mono=True), text(R, 682, "guessed + guess", 20, mono=True),
         f'<path d="M{R} 696V738H14V246H{X - 184}" fill="none" stroke="{LINE}" stroke-width="4" marker-end="url(#a)"/>']
    save("word-guess-plan.svg", "A flowchart for the word guess game. Start, then set secret to robot and guessed to an empty string. Build the shown word from each letter that was guessed, or an underscore. Output shown. If shown equals secret, output You got it and end. If not, input a guess, add it to guessed, and go back to build shown again", b, h=760)


def tick(cx, cy, s=14, color="#15803d"):
    return f'<path d="M{cx - s} {cy}L{cx - s * 0.3} {cy + s * 0.8}L{cx + s} {cy - s * 0.8}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'


def cross(cx, cy, s=12, color="#b91c1c"):
    return (f'<path d="M{cx - s} {cy - s}L{cx + s} {cy + s}M{cx + s} {cy - s}L{cx - s} {cy + s}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"/>')


def lines2(cx, cy, a, b, size=22, mono=False, bold=False):
    return [text(cx, cy - 4, a, size, mono=mono, bold=bold), text(cx, cy + size, b, size, mono=mono, bold=bold)]


def check_diagrams_1():
    # --- Lessons 1 and 2 -----------------------------------------------------------------------------------
    # 1 The validation gate
    G, R = "#15803d", "#b91c1c"
    b = [text(320, 36, "Validation sits between the user and the program", 24, bold=True)]
    b += [box(20, 110, 150, 84, BLUE)] + lines2(95, 146, "User types", "some data", 22)
    b += [arrow("M170 152H238"), diamond(330, 152, 184, 130), *lines2(330, 146, "Possible and", "sensible?", 20)]
    b += [arrow("M422 152H470", color=G), text(446, 138, "Yes", 22, fill=G, bold=True)]
    b += [box(472, 110, 150, 84, GREEN)] + lines2(547, 146, "Program uses", "the data", 21)
    b += [arrow("M330 217V290", color=R), text(364, 262, "No", 22, fill=R, bold=True)]
    b += [box(220, 292, 220, 84, RED)] + lines2(330, 328, "Show a message", "and ask again", 21)
    b += [f'<path d="M220 334H95V198" fill="none" stroke="{LINE}" stroke-width="4" marker-end="url(#a)"/>']
    b += [text(320, 420, "Bad data never reaches the program.", 23, bold=True)]
    save("validation-gate.svg", "A flowchart. The user types some data. A decision asks if the data is possible and sensible. If yes, the program uses the data. If no, a message is shown and the user is asked again, so bad data never reaches the program", b, h=445)

    # 2 Valid but not correct
    b = [text(320, 34, "The user meant 15 but typed 12", 26, bold=True)]
    b += [box(30, 66, 270, 330, BLUE, rx=14), text(165, 102, "Validation", 28, bold=True, fill=BLUE[1])]
    b += lines2(165, 150, "Is 12 possible?", "Range 11 to 15", 22)
    b += [arrow("M165 196V226"), box(75, 230, 180, 56, GREEN), text(165, 267, "Yes: accepted", 23, bold=True)]
    b += [tick(165, 330, 16), text(165, 378, "Passes, but is wrong", 21, bold=True)]
    b += [box(340, 66, 270, 330, PURPLE, rx=14), text(475, 102, "Verification", 28, bold=True, fill=PURPLE[1])]
    b += lines2(475, 150, "Did you mean 12?", "Type it again: 15", 22)
    b += [arrow("M475 196V226"), box(385, 230, 180, 56, RED), text(475, 267, "No: they differ", 23, bold=True)]
    b += [cross(475, 330, 16), text(475, 378, "Catches the mistake", 21, bold=True)]
    save("valid-not-correct.svg", "Two panels. The user meant 15 but typed 12. Validation asks if 12 is possible in the range 11 to 15, so the data is accepted even though it is wrong. Verification asks the user to type it again as 15, the two entries differ, and the mistake is caught", b, h=420)

    # 3 Range check number line
    b = [text(320, 36, "Range check: ages 11 to 15", 28, bold=True)]
    x0, step = 40, 60
    b += [f'<rect x="{x0 + 2 * step}" y="120" width="{5 * step}" height="56" rx="8" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="3"/>']
    b += [f'<path d="M{x0 - 20} 148H600" stroke="{LINE}" stroke-width="4"/>']
    for i, v in enumerate(range(9, 18)):
        cx = x0 + i * step + 30
        ok = 11 <= v <= 15
        b += [box(cx - 26, 122, 52, 52, GREEN if ok else WHITE, rx=8, sw=3 if ok else 2), text(cx, 158, str(v), 24, bold=True, fill=INK if ok else "#64748b")]
    b += [text(310, 108, "accepted", 22, bold=True, fill="#15803d")]
    b += [arrow("M130 250V184", color="#b91c1c"), box(80, 252, 100, 60, RED), *lines2(130, 278, "10 is", "too low", 18)]
    b += [arrow("M490 250V184", color="#b91c1c"), box(440, 252, 100, 60, RED), *lines2(490, 278, "16 is", "too high", 18)]
    b += [box(60, 350, 520, 64, GREEN), text(320, 392, "11 <= age <= 15", 28, mono=True, bold=True)]
    save("range-check-line.svg", "A number line from 9 to 17. The ages 11 to 15 are shaded green as accepted. 10 is rejected as too low and 16 is rejected as too high. The Python test is 11 <= age <= 15", b, h=440)

    # 4 Length check
    b = [text(320, 36, "Length check: at least 8 characters", 26, bold=True)]
    b += [text(20, 98, "robot", 20, anchor="start", mono=True, bold=True)] + cells(130, 62, "robot", 48, 56, None, 26)
    b += [f'<rect x="{130 + 5 * 48}" y="62" width="{3 * 48}" height="56" rx="6" fill="none" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="8 6"/>']
    b += [box(530, 62, 90, 56, RED), text(575, 98, "5: no", 22, bold=True)]
    b += [text(20, 218, "rocket42", 20, anchor="start", mono=True, bold=True)] + cells(130, 182, "rocket42", 48, 56, {}, 26)
    b += [box(530, 182, 90, 56, GREEN), text(575, 218, "8: yes", 22, bold=True)]
    b += [box(60, 290, 520, 64, GREEN), text(320, 332, "len(password) >= 8", 28, mono=True, bold=True)]
    b += [text(320, 396, "Count the characters, then compare.", 23, bold=True)]
    save("length-check.svg", "The password robot has 5 characters so it is rejected when 8 are needed. The password rocket42 has 8 characters so it is accepted. The Python test is len(password) >= 8", b, h=420)

    # 5 Type check
    b = [text(320, 36, "Type check: is it a whole number?", 27, bold=True)]
    for i, (v, ok, why) in enumerate([("14", True, "digits only"), ("fourteen", False, "letters"), ("1.5", False, "has a dot"), ("-3", False, "has a minus")]):
        y = 66 + i * 72
        b += [box(40, y, 170, 56, WHITE), text(125, y + 37, v, 26, mono=True, bold=True)]
        b += [arrow(f"M214 {y + 28}H290"), box(294, y, 180, 56, GREEN if ok else RED), text(384, y + 37, "Accept" if ok else "Reject", 24, bold=True)]
        b += [text(490, y + 36, why, 21, anchor="start")]
    b += [box(40, 366, 560, 70, BLUE), *lines2(320, 400, "Every character must be", 'between "0" and "9"', 23, bold=True)]
    save("type-check.svg", "Four typed values tested for being a whole number. 14 has digits only so it is accepted. fourteen has letters, 1.5 has a dot and -3 has a minus sign, so they are rejected. The rule is that every character must be between 0 and 9", b, h=460)


def check_diagrams_2():
    # --- Lesson 3 ------------------------------------------------------------------------------------------
    G, R = "#15803d", "#b91c1c"
    # 6 Presence check
    b = [text(320, 36, "Presence check: is anything there?", 27, bold=True)]
    b += [text(30, 112, "Name", 24, anchor="start", bold=True), box(110, 80, 300, 56, WHITE, rx=6), text(120, 117, '""', 26, anchor="start", mono=True, fill="#64748b")]
    b += [arrow("M414 108H460"), box(464, 80, 150, 56, RED), text(539, 117, "Reject", 24, bold=True)]
    b += [text(30, 212, "Name", 24, anchor="start", bold=True), box(110, 180, 300, 56, WHITE, rx=6), text(120, 217, '"Zoe"', 26, anchor="start", mono=True, bold=True)]
    b += [arrow("M414 208H460"), box(464, 180, 150, 56, GREEN), text(539, 217, "Accept", 24, bold=True)]
    b += [box(60, 280, 520, 64, GREEN), text(320, 322, 'name != ""', 28, mono=True, bold=True)]
    b += [text(320, 386, "An empty string has a length of 0.", 23, bold=True)]
    save("presence-check.svg", "Two Name fields. The empty field is rejected by the presence check. The field containing Zoe is accepted. The Python test is name != empty string, because an empty string has a length of 0", b, h=410)

    # 7 Format check
    b = [text(320, 36, "Format check: a pattern", 28, bold=True)]
    b += [text(320, 78, "Pattern: 2 letters, a dash, 3 digits", 23, bold=True)]
    pat = [("L", BLUE), ("L", BLUE), ("-", AMBER), ("D", GREEN), ("D", GREEN), ("D", GREEN)]
    for i, (t, c) in enumerate(pat):
        b += [box(110 + i * 70, 98, 64, 56, c, rx=8), text(142 + i * 70, 136, t, 28, bold=True)]
    for row, (code, ok) in enumerate([("RB-204", True), ("R4-20B", False)]):
        y = 206 + row * 96
        b += [text(30, y + 38, code, 22, anchor="start", mono=True, bold=True)] if False else []
        b += cells(110, y, code, 70, 64, {i: GREEN for i in range(6)}, 30) if ok else cells(110, y, code, 70, 64, {1: RED, 5: RED}, 30)
        if ok:
            b += [tick(560, y + 32, 18)]
        else:
            b += [cross(560, y + 32, 16)]
    b += [text(320, 440, "RB-204 matches.   R4-20B breaks the pattern.", 23, bold=True)]
    b += [text(320, 184, "L = letter     D = digit", 20, fill=LINE)]
    save("format-check.svg", "The pattern is two letters, a dash, then three digits. The code RB-204 matches the pattern. The code R4-20B does not, because the second character is a digit and the last character is a letter", b, h=465)

    # 8 Working out a check digit
    b = [text(320, 34, "Working out a check digit", 28, bold=True)]
    digs, wts = [4, 7, 2, 9, 1, 6], [1, 3, 1, 3, 1, 3]
    b += [text(24, 96, "digit", 20, anchor="start", bold=True), text(24, 162, "weight", 20, anchor="start", bold=True), text(24, 230, "product", 20, anchor="start", bold=True)]
    for i, (d, w) in enumerate(zip(digs, wts)):
        x = 130 + i * 78
        b += [box(x, 66, 68, 44, WHITE, rx=6), text(x + 34, 98, str(d), 26, bold=True), box(x, 134, 68, 44, AMBER, rx=6), text(x + 34, 166, f"x{w}", 24, bold=True), arrow(f"M{x + 34} 112V132"), box(x, 202, 68, 44, BLUE, rx=6), text(x + 34, 234, str(d * w), 26, bold=True), arrow(f"M{x + 34} 180V200")]
    b += [box(60, 268, 520, 56, GREEN), text(320, 305, "4 + 21 + 2 + 27 + 1 + 18 = 73", 25, mono=True, bold=True)]
    b += [box(60, 338, 520, 56, GREEN), text(320, 375, "73 MOD 10 = 3,  10 - 3 = 7", 25, mono=True, bold=True)]
    b += [box(160, 410, 320, 64, PURPLE), text(320, 452, "Code: 472916 + 7", 27, mono=True, bold=True)]
    save("check-digit-calc.svg", "The digits 4 7 2 9 1 6 are multiplied by the weights 1 3 1 3 1 3, giving 4 21 2 27 1 and 18. They add up to 73. 73 MOD 10 is 3, and 10 minus 3 is 7. The check digit is 7, so the full code is 4729167", b, h=495)

    # 9 Checking a typed code
    b = [text(320, 34, "Checking a typed code", 28, bold=True)]
    b += [text(320, 76, "The user types 4729163", 24, bold=True)]
    b += cells(110, 92, "4729163", 60, 56, {6: AMBER}, 28)
    b += [arrow("M200 152V196"), text(200, 224, "first 6 digits", 21)]
    b += [box(100, 232, 200, 56, BLUE), text(200, 268, "work out 7", 25, bold=True)]
    b += [arrow("M470 152V232", color=LINE), text(470, 258, "last digit: 3", 21, fill=LINE, bold=True)]
    b += [arrow("M300 260H410"), diamond(470, 300, 130, 100)] if False else []
    b += [box(360, 232, 220, 56, AMBER), text(470, 268, "typed digit: 3", 24, bold=True)]
    b += [arrow("M200 292V330"), arrow("M470 292V330")]
    b += [box(110, 334, 420, 64, RED), *lines2(320, 362, "7 is not 3", "so reject the code", 23, bold=True)]
    b += [text(320, 440, "One wrong digit changes the answer, so the mistake is spotted.", 20)]
    save("check-digit-check.svg", "The user types 4729163. The program works out the check digit from the first six digits, which is 7. The typed last digit is 3. They are different, so the code is rejected", b, h=460)

    # --- Lesson 4 ------------------------------------------------------------------------------------------
    # 10 Double entry
    b = [text(320, 34, "Double entry", 28, bold=True)]
    b += [box(30, 70, 190, 70, BLUE)] + lines2(125, 98, "Type the", "password", 22)
    b += [arrow("M222 105H250"), box(252, 70, 190, 70, BLUE)] + lines2(347, 98, "Type it", "again", 22)
    b += [arrow("M347 142V184"), diamond(347, 232, 230, 96), *lines2(347, 226, "Are the two", "the same?", 20)]
    b += [arrow("M347 282V330", color=G), text(380, 312, "Yes", 22, fill=G, bold=True), box(247, 332, 200, 56, GREEN), text(347, 368, "Accept", 24, bold=True)]
    b += [arrow("M462 232H516", color=R), text(490, 218, "No", 22, fill=R, bold=True), box(518, 204, 112, 56, RED), *lines2(574, 228, "Reject,", "start again", 17)]
    b += [f'<path d="M565 242V105H442" fill="none" stroke="{R}" stroke-width="4" stroke-dasharray="8 6"/>'] if False else []
    save("double-entry.svg", "A flowchart. The user types the password, then types it again. A decision asks if the two are the same. If yes, accept. If no, reject and start again", b, h=420)

    # 11 Visual check
    b = [text(320, 34, "Visual check", 28, bold=True)]
    b += [box(60, 64, 520, 180, "#0b1220" and ("#0f172a", "#475569"), rx=12)]
    for i, t in enumerate(["You typed:", "Name: Zoe", "Age: 12", "Is this right? (y/n)"]):
        b += [text(90, 108 + i * 38, t, 24, anchor="start", mono=True, fill="#e2e8f0")]
    b += [arrow("M200 248V300", color=G), text(230, 282, "y", 24, fill=G, bold=True, mono=True), box(100, 302, 200, 56, GREEN), text(200, 338, "Accept", 24, bold=True)]
    b += [arrow("M440 248V300", color=R), text(470, 282, "n", 24, fill=R, bold=True, mono=True), box(340, 302, 200, 56, RED), text(440, 338, "Type again", 24, bold=True)]
    b += [text(320, 408, "The person checks. The program cannot know what they meant.", 20, bold=True)]
    save("visual-check.svg", "A screen shows what the user typed: Name Zoe and Age 12, and asks if this is right. If the user answers y the data is accepted. If they answer n they type it again. The person does the checking, because the program cannot know what they meant", b, h=430)


def check_diagrams_3():
    # --- Lessons 5, 6 and 7 --------------------------------------------------------------------------------
    G, R = "#15803d", "#b91c1c"
    # 12 The four kinds of test data on a number line (accepted range 11 to 15)
    b = [text(320, 34, "Test data for ages 11 to 15", 28, bold=True)]
    x0, step = 40, 58
    for i, v in enumerate(range(9, 18)):
        cx = x0 + i * step + 29
        ok = 11 <= v <= 15
        b += [box(cx - 25, 100, 50, 50, GREEN if ok else RED, rx=8, sw=3), text(cx, 134, str(v), 23, bold=True)]
    def tag(v, y, label, col, h=46):
        cx = x0 + (v - 9) * step + 29
        return [arrow(f"M{cx} {y}V154", color=LINE), box(cx - 34, y, 68, h, col, rx=8), text(cx, y + 31, label, 21, bold=True)]
    b += tag(13, 188, "13", BLUE)
    b += [text(40, 90, "rejected", 20, anchor="start", bold=True, fill=R), text(40 + 2 * step + 29 + 25, 90, "accepted", 20, anchor="start", bold=True, fill=G)]
    b += [box(20, 262, 140, 44, BLUE), text(90, 292, "Normal", 22, bold=True), text(176, 292, "13: inside the range", 20, anchor="start")]
    b += [box(20, 316, 140, 44, AMBER), text(90, 346, "Extreme", 22, bold=True), text(176, 346, "11 and 15: smallest, largest", 20, anchor="start")]
    b += [box(20, 370, 140, 44, PURPLE), text(90, 400, "Boundary", 22, bold=True), text(176, 400, "10, 11, 15, 16: the edges", 20, anchor="start")]
    b += [box(20, 424, 140, 44, RED), text(90, 454, "Abnormal", 22, bold=True), text(176, 454, '3, 40 or "abc": reject', 20, anchor="start")]
    save("test-data-kinds.svg", "A number line from 9 to 17 with 11 to 15 shaded green as accepted and the rest red as rejected. Normal data is 13, inside the range. Extreme data is 11 and 15. Boundary data is 10, 11, 15 and 16, the values on the edges. Abnormal data is 3, 40 or abc, which should be rejected", b, h=490)

    # 13 A test plan table
    b = [text(320, 34, "A test plan: choose data, then expected result", 24, bold=True)]
    heads = [("Kind", 40, 130), ("Input", 170, 110), ("Expected", 280, 160), ("Actual", 440, 160)]
    for h, x, w in heads:
        b += [box(x, 60, w, 44, GREY, rx=4), text(x + w / 2, 90, h, 22, bold=True)]
    rows = [("Normal", BLUE, "13", "Accepted"), ("Extreme", AMBER, "15", "Accepted"), ("Boundary", PURPLE, "16", "Rejected"), ("Abnormal", RED, "abc", "Rejected")]
    for r, (k, c, i_, e) in enumerate(rows):
        y = 108 + r * 56
        b += [box(40, y, 130, 48, c, rx=4), text(105, y + 32, k, 21, bold=True), box(170, y, 110, 48, WHITE, rx=4), text(225, y + 32, i_, 23, mono=True, bold=True), box(280, y, 160, 48, WHITE, rx=4), text(360, y + 32, e, 22), box(440, y, 160, 48, WHITE, rx=4)]
        b += [text(520, y + 32, "run it, then fill in", 16, fill="#64748b")] if False else []
    b += [box(40, 350, 560, 64, GREEN), *lines2(320, 376, "Write the expected result BEFORE", "you run the program.", 22, bold=True)]
    save("test-plan-table.svg", "A test plan table with four rows. Normal 13 should be accepted. Extreme 15 should be accepted. Boundary 16 should be rejected. Abnormal abc should be rejected. The Actual column is left empty until the program is run. The expected result is written before running", b, h=440)

    # 14 Crash vs try/except
    b = [text(320, 34, 'int("abc") is a problem', 28, mono=True, bold=True)]
    b += [box(20, 66, 290, 330, RED, rx=14), text(165, 102, "No try", 28, bold=True, fill=R)]
    b += [box(50, 128, 230, 56, WHITE), text(165, 165, "age = int(text)", 22, mono=True)]
    b += [arrow("M165 186V230", color=R), box(50, 232, 230, 70, RED), *lines2(165, 258, "ValueError", "program stops", 22, bold=True)]
    b += [cross(165, 350, 18)]
    b += [box(330, 66, 290, 330, GREEN, rx=14), text(475, 102, "With try", 28, bold=True, fill=G)]
    b += [box(360, 128, 230, 56, WHITE), text(475, 165, "try: int(text)", 22, mono=True)]
    b += [arrow("M475 186V230", color=G), box(360, 232, 230, 70, AMBER), *lines2(475, 258, "except runs:", "message shown", 21, bold=True)]
    b += [arrow("M475 304V330", color=G), text(475, 372, "Program carries on", 23, bold=True)]
    save("try-except.svg", "Two panels. Without try, int of abc raises a ValueError and the program stops. With try, the error is caught, the except part runs and shows a message, and the program carries on", b, h=420)

    # 15 Retry loop with try
    X = 250
    b = [term(X, 34, 150, 46), text(X, 43, "START", 22, bold=True), arrow(f"M{X} 58V84")]
    b += [box(X - 120, 86, 240, 50, BLUE), text(X, 118, "while True:", 22, mono=True), arrow(f"M{X} 138V170")]
    b += [box(X - 140, 172, 280, 56, AMBER), text(X, 208, "try: age = int(...)", 22, mono=True), arrow(f"M{X} 230V268", color=G), text(X + 60, 256, "works", 21, fill=G, bold=True)]
    b += [box(X - 140, 270, 280, 56, GREEN), text(X, 306, "break (leave loop)", 22, mono=True), arrow(f"M{X} 328V362", color=G)]
    b += [term(X, 388, 150, 46), text(X, 397, "NEXT", 22, bold=True)]
    b += [arrow(f"M{X + 142} 200H446", color=R), text(520, 160, "ValueError", 20, fill=R, bold=True)]
    b += [box(448, 172, 144, 56, RED), *lines2(520, 196, "except: show", "a message", 18)]
    b += [f'<path d="M592 200H616V111H{X + 122}" fill="none" stroke="{LINE}" stroke-width="4" marker-end="url(#a)"/>']
    save("retry-loop.svg", "A flowchart. A while True loop tries to turn the typed text into a whole number. If it works, break leaves the loop and the program carries on. If a ValueError happens, the except part shows a message and the loop goes round again", b, h=420)

    # 16 Sign-up form plan
    b = [text(320, 34, "Sign-up form: five steps", 28, bold=True)]
    steps = [("1  Username", "presence + length", BLUE), ("2  Age", "type + range", GREEN), ("3  Password", "length check", AMBER), ("4  Password again", "double entry", PURPLE), ("5  Show details", "visual check", RED)]
    for i, (a, c, col) in enumerate(steps):
        y = 62 + i * 80
        b += [box(60, y, 250, 52, col), text(185, y + 35, a, 24, bold=True), arrow(f"M312 {y + 26}H340"), box(342, y, 250, 52, WHITE), text(467, y + 35, c, 23)]
        if i < 4:
            b += [arrow(f"M185 {y + 54}V{y + 78}")]
    b += [text(320, 478, "A wrong answer repeats the step.", 22, bold=True)]
    save("signup-plan.svg", "A plan for the sign-up form with five steps, each with its check. Step 1 username has a presence check and a length check. Step 2 age has a type check and a range check. Step 3 password has a length check. Step 4 password again has double entry. Step 5 show the details has a visual check. A wrong answer repeats the step", b, h=500)

def proc_diagrams():
    # --- Section 4: Procedures, Functions and Menus -------------------------------------------------------
    G, R = "#15803d", "#b91c1c"
    # 1 Calling a procedure
    b = [text(320, 34, "Calling a procedure", 28, bold=True)]
    b += code_panel(20, 66, 290, 124, ['print("Start")', 'greet("Zoe")', 'print("End")'], size=22, bands={1: "#f59e0b"})
    b += [text(20, 214, "main program", 20, anchor="start", fill=LINE, bold=True)]
    b += code_panel(340, 230, 280, 100, ["def greet(name):", '    print("Hi", name)'], size=20)
    b += [text(480, 224, "procedure", 20, fill="#6d28d9", bold=True)]
    b += [arrow("M312 128H326V268H338", color="#b45309"), text(314, 248, "1  call", 22, anchor="end", bold=True, fill="#b45309")]
    b += [arrow("M480 332V372H200V192", color=G), text(472, 362, "2  back to the next line", 20, anchor="end", bold=True, fill=G)]
    b += [box(20, 396, 600, 44, GREY), text(320, 426, "Screen shows:  Start,  Hi Zoe,  End", 22, bold=True)]
    save("proc-call.svg", "Calling a procedure. The main program prints Start, then calls greet with Zoe. The program jumps to the procedure, which prints Hi Zoe. It then goes back to the line after the call and prints End", b, h=460)

    # 2 Parameter and argument
    b = [text(320, 34, "Parameter and argument", 28, bold=True)]
    b += [box(20, 70, 260, 60, BLUE), text(150, 110, 'greet("Zoe")', 24, mono=True, bold=True)]
    b += [box(360, 70, 260, 60, PURPLE), text(490, 110, "def greet(name):", 24, mono=True, bold=True)]
    b += [arrow("M282 100H356"), text(319, 90, "sent in", 18, bold=True)]
    b += [text(150, 164, "the call has", 20), text(150, 190, "an argument:", 20), text(150, 222, '"Zoe"', 24, mono=True, bold=True, fill="#1d4ed8")]
    b += [text(490, 164, "the definition has", 20), text(490, 190, "a parameter:", 20), text(490, 222, "name", 24, mono=True, bold=True, fill="#6d28d9")]
    b += [arrow("M490 240V274", color="#6d28d9"), box(360, 276, 260, 56, GREEN), text(490, 312, 'name = "Zoe"', 24, mono=True, bold=True)]
    b += [box(20, 356, 600, 70, WHITE), *lines2(320, 380, "A new call can send a new argument.", 'greet("Sam") makes name = "Sam"', 22, bold=False)]
    save("params-args.svg", "The call greet with the argument Zoe sends the value in. The definition def greet with the parameter name receives it, so name is set to Zoe. A new call such as greet with Sam makes name equal to Sam", b, h=450)

    # 3 Procedure vs function
    b = [text(320, 34, "Procedure or function?", 28, bold=True)]
    b += [box(20, 66, 290, 380, BLUE, rx=14), text(165, 104, "Procedure", 28, bold=True, fill="#1d4ed8")]
    b += [box(45, 130, 240, 56, WHITE), text(165, 166, "show_total(5)", 23, mono=True)]
    b += [arrow("M165 188V232"), box(45, 234, 240, 56, GREY), text(165, 270, "Total: 5", 24, bold=True), text(165, 306, "on the screen", 20)]
    b += [box(45, 340, 240, 80, WHITE), *lines2(165, 366, "Nothing is sent back.", "Use it to do a job.", 20)]
    b += [box(330, 66, 290, 380, GREEN, rx=14), text(475, 104, "Function", 28, bold=True, fill=G)]
    b += [box(355, 130, 240, 56, WHITE), text(475, 166, "x = double(5)", 23, mono=True)]
    b += [arrow("M475 188V232", color=G), box(355, 234, 240, 56, GREEN), text(475, 270, "return 10", 24, mono=True, bold=True), text(475, 306, "sent back", 20)]
    b += [box(355, 340, 240, 80, WHITE), *lines2(475, 366, "A value comes back.", "Use it in the program.", 20)]
    save("proc-vs-func.svg", "Two panels. A procedure such as show_total prints Total 5 on the screen and sends nothing back. A function such as double returns 10, a value that comes back to the program so it can be used", b, h=460)

    # 4 Return flow
    b = [text(320, 34, "How a function returns a value", 28, bold=True)]
    b += [box(110, 66, 420, 60, BLUE), text(320, 106, "a = area(3, 4)", 26, mono=True, bold=True)]
    b += [arrow("M200 128V196"), text(190, 168, "3 and 4 go in", 20, anchor="end", bold=True)]
    b += code_panel(110, 198, 420, 104, ["def area(w, h):", "    return w * h"], size=24, bands={1: "#22c55e"})
    b += [arrow("M440 196V130", color=G), text(450, 168, "12 comes back", 20, anchor="start", bold=True, fill=G)]
    b += [box(110, 340, 420, 56, GREEN), text(320, 376, "a is now 12", 26, bold=True)]
    b += [arrow("M320 304V338", color=G, head=True), text(340, 326, "w * h = 3 * 4", 20, anchor="start")]
    save("return-flow.svg", "The call a equals area with 3 and 4 sends 3 and 4 into the function. The function works out w times h and returns 12. The value 12 comes back and is stored in a", b, h=420)

    # 5 print vs return
    b = [text(320, 34, "print is not the same as return", 28, bold=True)]
    b += [box(20, 66, 290, 360, RED, rx=14), text(165, 102, "print", 28, bold=True, fill=R)]
    b += code_panel(40, 120, 250, 76, ["def f(x):", "    print(x * 2)"], size=20)
    b += [box(40, 214, 250, 50, WHITE), text(165, 246, "y = f(5)", 22, mono=True), box(40, 282, 250, 50, GREY), text(165, 314, "screen: 10", 22, bold=True)]
    b += [box(40, 348, 250, 56, WHITE), text(165, 384, "y is None", 22, mono=True, bold=True, fill=R)]
    b += [box(330, 66, 290, 360, GREEN, rx=14), text(475, 102, "return", 28, bold=True, fill=G)]
    b += code_panel(350, 120, 250, 76, ["def f(x):", "    return x * 2"], size=20)
    b += [box(350, 214, 250, 50, WHITE), text(475, 246, "y = f(5)", 22, mono=True), box(350, 282, 250, 50, GREY), text(475, 314, "screen: nothing", 22, bold=True)]
    b += [box(350, 348, 250, 56, WHITE), text(475, 384, "y is 10", 22, mono=True, bold=True, fill=G)]
    save("print-vs-return.svg", "Two panels. With print, the function shows 10 on the screen but the variable y is None, so the answer is lost. With return, nothing is shown, but y is 10 and the program can use it", b, h=450)

    # 6 Local and global
    b = [text(320, 34, "Where a variable can be used", 28, bold=True)]
    b += [box(20, 60, 600, 400, GREY, rx=14), text(40, 92, "Outside every function", 20, anchor="start", bold=True, fill=LINE)]
    b += [box(50, 110, 250, 56, BLUE), text(175, 146, "score = 10", 24, mono=True, bold=True), text(175, 186, "global", 20, bold=True, fill="#1d4ed8")]
    b += [box(50, 214, 300, 226, AMBER, rx=12), text(70, 244, "def show():", 22, anchor="start", mono=True, bold=True)]
    b += [box(74, 262, 250, 56, WHITE), text(199, 298, "bonus = 5", 24, mono=True, bold=True), text(199, 340, "local", 20, bold=True, fill="#b45309")]
    b += [box(74, 356, 250, 54, WHITE), text(199, 391, "print(score)", 22, mono=True), tick(300, 383, 12)]
    b += [box(390, 110, 210, 56, RED), text(495, 146, "print(bonus)", 24, mono=True, bold=True), cross(585, 206, 12)]
    b += [text(495, 214, "NameError", 22, bold=True, fill=R), text(495, 242, "bonus is only", 20), text(495, 266, "inside show()", 20)]
    b += [box(390, 300, 210, 140, WHITE), *lines2(495, 340, "Global: used", "everywhere.", 20, bold=True), *lines2(495, 400, "Local: used only", "in its function.", 20, bold=True)]
    save("local-global.svg", "A large box for the whole program holds the global variable score equal to 10. Inside it a smaller box for the function show holds the local variable bonus equal to 5. The function can read score. Code outside the function that prints bonus gives a NameError, because bonus is only inside show", b, h=480)

    # 7 Same name, different variables
    b = [text(320, 34, "Same name, two different boxes", 28, bold=True)]
    b += [box(20, 66, 290, 250, BLUE, rx=14), text(165, 102, "Outside", 26, bold=True, fill="#1d4ed8")]
    b += [box(60, 130, 210, 80, WHITE), text(165, 160, "x", 22, mono=True, bold=True), text(165, 196, "1", 36, bold=True)]
    b += [text(165, 250, "global x", 22, bold=True), text(165, 282, 'x = 1', 22, mono=True)]
    b += [box(330, 66, 290, 250, AMBER, rx=14), text(475, 102, "Inside def f():", 26, bold=True, fill="#b45309")]
    b += [box(370, 130, 210, 80, WHITE), text(475, 160, "x", 22, mono=True, bold=True), text(475, 196, "5", 36, bold=True)]
    b += [text(475, 250, "local x", 22, bold=True), text(475, 282, 'x = 5', 22, mono=True)]
    b += [box(20, 340, 600, 100, GREEN), *lines2(320, 376, "f() prints 5, the local x.", "After f() ends, print(x) shows 1.", 24, bold=True)]
    save("same-name.svg", "Two separate boxes both called x. The global x holds 1. The local x inside the function f holds 5. The function prints 5. After the function ends, printing x shows 1, because the global x never changed", b, h=460)

    # 8 Library routines
    b = [text(320, 34, "Library routines are ready-made", 28, bold=True)]
    b += [box(20, 66, 270, 300, PURPLE, rx=14), text(155, 102, "Library", 28, bold=True, fill="#6d28d9")]
    for i, (a, c) in enumerate([("random.randint(1, 6)", "dice number"), ("math.sqrt(16)", "square root"), ("round(3.14159, 2)", "tidy number")]):
        y = 124 + i * 78
        b += [box(36, y, 238, 66, WHITE), text(155, y + 28, a, 17, mono=True, bold=True), text(155, y + 53, c, 18)]
    b += [arrow("M292 216H348"), text(320, 204, "use", 20, bold=True)]
    b += code_panel(350, 120, 270, 172, ["import random", "", "n = random.randint(", "          1, 6)", "print(n)"], size=20)
    b += [box(350, 306, 270, 60, GREY), text(485, 344, "screen: 4", 24, bold=True)]
    b += [box(20, 388, 600, 74, WHITE), *lines2(320, 414, "You use them. You do not write them.", "Pseudocode has ROUND and RANDOM too.", 22, bold=True)]
    save("library-routines.svg", "A library box holds ready-made routines: random.randint for a dice number, math.sqrt for a square root and round to tidy a number. A program imports random, calls random.randint with 1 and 6 and prints a number such as 4. You use library routines but do not write them", b, h=480)

    # 9 Menu flow
    b = [term(320, 30, 150, 44), text(320, 38, "START", 22, bold=True), arrow("M320 54V76")]
    b += [box(200, 78, 240, 52, BLUE), text(320, 112, "show_menu()", 24, mono=True, bold=True), arrow("M320 132V158")]
    b += [para(320, 184, 250, 52, BLUE), text(320, 192, "choice = input()", 21, mono=True), arrow("M320 212V234")]
    b += [diamond(320, 276, 220, 80), text(320, 284, "Which?", 24, bold=True)]
    b += [arrow("M210 276H120V332"), text(160, 266, "1", 22, bold=True), arrow("M320 316V332"), text(306, 328, "2", 22, bold=True, anchor="end"), arrow("M430 276H520V332"), text(480, 266, "3", 22, bold=True)]
    b += [box(30, 334, 180, 54, GREEN), text(120, 369, "add_item()", 22, mono=True, bold=True)]
    b += [box(230, 334, 180, 54, GREEN), text(320, 369, "show_bill()", 22, mono=True, bold=True)]
    b += [box(430, 334, 180, 54, RED), text(520, 369, "quit", 22, mono=True, bold=True)]
    b += [arrow("M120 390V430H20V104H198"), f'<path d="M320 390V430H120" fill="none" stroke="{LINE}" stroke-width="4"/>', text(320, 456, "go round again", 20, bold=True, fill=LINE)]
    b += [arrow("M520 390V428"), term(520, 452, 130, 44), text(520, 460, "END", 22, bold=True)]
    save("menu-flow.svg", "A menu loop. The program shows the menu, asks for a choice, then a decision picks the path. Choice 1 calls add_item, choice 2 calls show_bill, and both go back to show the menu again. Choice 3 quits and the program ends", b, h=490)

    # 10 Maintainable code
    b = [text(320, 34, "Easy to read and change", 28, bold=True)]
    b += [box(20, 66, 290, 340, RED, rx=14), text(165, 100, "Hard to maintain", 24, bold=True, fill=R)]
    b += code_panel(36, 118, 258, 100, ["x = 7", "y = x * 0.15", "z = x + y"], size=20)
    b += [text(165, 250, "What are x, y, z?", 20, bold=True), text(165, 282, "Where does 0.15 come from?", 20), text(165, 314, "Copied again and again.", 20), cross(165, 366, 16)]
    b += [box(330, 66, 290, 340, GREEN, rx=14), text(475, 100, "Easy to maintain", 24, bold=True, fill=G)]
    b += code_panel(346, 118, 258, 100, ["TAX = 0.15", "def tax(price):", "    return price * TAX"], size=18)
    b += [text(475, 276, "Meaningful names", 20, bold=True), text(475, 304, "A comment", 20, bold=True), text(475, 332, "A constant for 0.15", 20, bold=True), text(475, 360, "A function to reuse", 20, bold=True), tick(475, 386, 14)]
    save("maintainable-code.svg", "Two panels. Hard to maintain code uses names like x, y and z, an unexplained 0.15 and copies the same lines again and again. Easy to maintain code uses meaningful names, a comment, a constant for the tax rate and a function that can be reused", b, h=430)

    # 11 Logic gates
    b = [text(320, 34, "Three logic gates", 28, bold=True)]
    def table(cx, rows, head):
        out = []
        cw = 44
        n = len(head)
        x0 = cx - n * cw / 2
        for j, h_ in enumerate(head):
            out += [box(x0 + j * cw, 214, cw, 34, GREY, rx=3, sw=2), text(x0 + j * cw + cw / 2, 238, h_, 20, bold=True)]
        for r, row in enumerate(rows):
            for j, v in enumerate(row):
                col = (GREEN if v == 1 else WHITE) if j == n - 1 else WHITE
                out += [box(x0 + j * cw, 250 + r * 34, cw, 34, col, rx=3, sw=2), text(x0 + j * cw + cw / 2, 274 + r * 34, str(v), 20, mono=True, bold=True)]
        return out
    # AND
    b += [text(107, 78, "AND", 26, bold=True, fill="#1d4ed8")]
    b += ['<path d="M62 98H97A30 30 0 0 1 97 158H62Z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3"/>', '<path d="M42 113H62M42 143H62M127 128H152" stroke="#475569" stroke-width="3" fill="none"/>']
    b += table(107, [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 1)], ["A", "B", "Out"])
    b += [text(107, 408, "1 only if both", 19, bold=True), text(107, 432, "inputs are 1", 19, bold=True)]
    # OR
    b += [text(320, 78, "OR", 26, bold=True, fill=G)]
    b += ['<path d="M268 98Q310 98 346 128Q310 158 268 158Q288 128 268 98Z" fill="#dcfce7" stroke="#15803d" stroke-width="3"/>', '<path d="M248 113H278M248 143H278M346 128H372" stroke="#475569" stroke-width="3" fill="none"/>']
    b += table(320, [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)], ["A", "B", "Out"])
    b += [text(320, 408, "1 if at least one", 19, bold=True), text(320, 432, "input is 1", 19, bold=True)]
    # NOT
    b += [text(533, 78, "NOT", 26, bold=True, fill="#b45309")]
    b += ['<path d="M493 98L533 128L493 158Z" fill="#fef3c7" stroke="#b45309" stroke-width="3"/><circle cx="539" cy="128" r="6" fill="#fff" stroke="#b45309" stroke-width="3"/>', '<path d="M468 128H493M545 128H578" stroke="#475569" stroke-width="3" fill="none"/>']
    b += table(533, [(0, 1), (1, 0)], ["A", "Out"])
    b += [text(533, 340, "the opposite of", 19, bold=True), text(533, 364, "the input", 19, bold=True)]
    save("logic-gates.svg", "Three logic gates with their truth tables. The AND gate gives 1 only when both inputs are 1. The OR gate gives 1 when at least one input is 1. The NOT gate gives the opposite of its input", b, h=450)

    # 12 Rows in a truth table
    b = [text(320, 34, "How many rows? It doubles", 28, bold=True)]
    for k, (n, cols) in enumerate([(1, 2), (2, 4), (3, 8)]):
        x = 20 + k * 205
        b += [box(x, 66, 190, 330, [BLUE, GREEN, AMBER][k], rx=14), text(x + 95, 104, f"{n} input" + ("s" if n > 1 else ""), 24, bold=True)]
        for r in range(cols):
            bits = format(r, f"0{n}b")
            b += [box(x + 30, 124 + r * 32, 130, 28, WHITE, rx=3, sw=2), text(x + 95, 146 + r * 32, "  ".join(bits), 19, mono=True, bold=True)]
        b += [text(x + 95, 124 + cols * 32 + 36 if cols < 8 else 400, f"{cols} rows", 22, bold=True) if cols < 8 else text(x + 95, 424, "8 rows", 22, bold=True)]
    save("truth-table-rows.svg", "Three panels showing every combination of inputs. One input has 2 rows. Two inputs have 4 rows. Three inputs have 8 rows. Each extra input doubles the number of rows", b, h=440)

    # 13 A gate as a function
    b = [text(320, 34, "A gate is a function", 28, bold=True)]
    b += [box(20, 66, 300, 120, PURPLE), text(170, 100, "and_gate(a, b)", 24, mono=True, bold=True)]
    b += [text(170, 134, "inputs a and b: 0 or 1", 19), text(170, 162, "returns 1 or 0", 19, bold=True)]
    b += code_panel(20, 210, 300, 150, ["for a in (0, 1):", "  for b in (0, 1):", "    print(a, b,", "      and_gate(a, b))"], size=19)
    b += [arrow("M322 285H350"), text(336, 270, "", 10)]
    b += [box(352, 210, 268, 150, GREY)]
    for r, row in enumerate(["0 0 0", "0 1 0", "1 0 0", "1 1 1"]):
        b += [text(486, 246 + r * 32, row, 22, mono=True, bold=True)]
    b += [text(486, 198, "screen shows", 20, bold=True)]
    b += [box(20, 380, 600, 56, GREEN), text(320, 416, "Loops run every row of the truth table.", 24, bold=True)]
    save("gate-function.svg", "The function and_gate takes inputs a and b, each 0 or 1, and returns 1 or 0. Two nested loops call it for every pair of inputs. The screen shows four rows: 0 0 0, 0 1 0, 1 0 0 and 1 1 1", b, h=460)

    # 14 Canteen app plan
    b = [text(320, 34, "Canteen order app", 28, bold=True)]
    b += [box(200, 60, 240, 56, BLUE), text(320, 96, "main loop", 24, bold=True)]
    kids = [("show_menu()", "prints the list", 20), ("add_item()", "asks, checks, adds", 230), ("show_bill()", "totals the order", 440)]
    for a, c, x in kids:
        b += [arrow(f"M320 118V140H{x + 90}V170")]
        b += [box(x, 172, 180, 56, GREEN), text(x + 90, 208, a, 22, mono=True, bold=True), text(x + 90, 252, c, 19)]
    b += [box(20, 290, 600, 150, WHITE, rx=14), text(320, 322, "Data the procedures share", 22, bold=True)]
    b += [box(40, 340, 170, 80, AMBER), *lines2(125, 372, "ITEMS", "names", 19, bold=True), box(235, 340, 170, 80, AMBER), *lines2(320, 372, "PRICES", "costs", 19, bold=True), box(430, 340, 170, 80, AMBER), *lines2(515, 372, "order", "so far", 19, bold=True)]
    save("canteen-plan.svg", "A structure diagram for the canteen app. A main loop calls three procedures: show_menu prints the list, add_item asks, checks and adds, and show_bill totals the order. They share the data ITEMS, PRICES and the order so far", b, h=460)

    # 15 Function that answers a question (bool)
    b = [text(320, 34, "A function can answer yes or no", 28, bold=True)]
    b += [box(20, 70, 250, 56, BLUE), text(145, 106, "is_even(6)", 24, mono=True, bold=True)]
    b += [arrow("M272 98H320"), box(322, 70, 298, 56, PURPLE), text(471, 106, "return n % 2 == 0", 22, mono=True, bold=True)]
    b += [arrow("M471 128V176", color=G), text(481, 158, "True", 22, anchor="start", bold=True, fill=G)]
    b += [diamond(471, 224, 240, 90, AMBER), text(471, 232, "if is_even(6):", 20, mono=True)]
    b += [arrow("M351 224H240", color=G), text(300, 214, "True", 20, bold=True, fill=G), box(60, 196, 180, 56, GREEN), text(150, 232, 'print("Even")', 21, mono=True)]
    b += [arrow("M471 270V312", color=R), text(481, 296, "False", 20, anchor="start", bold=True, fill=R), box(371, 314, 200, 56, RED), text(471, 350, 'print("Odd")', 21, mono=True)]
    save("bool-function.svg", "The call is_even with 6 runs a function that returns n mod 2 equals 0, which is True. The if test uses that True, so the program prints Even. If the function returned False it would print Odd", b, h=400)



def idx_chips(x, y, items, cell, col=GREEN, h=40, size=20):
    """Small index chips under or over a row of boxes."""
    return number_boxes(x, y, items, cell, h, col, size=size)


def array_diagrams():
    # --- Section 5: 1D Arrays and the Standard Methods ---------------------------------------------------
    G, R, A = "#15803d", "#b91c1c", "#b45309"
    # 1 One name, many values
    vals, cell = [6200, 8100, 4500, 9300, 7000], 100
    x0 = 70
    b = [text(320, 38, "One name, many values", 28, bold=True)]
    b += chip(20, 70, 140, 50, "steps", BLUE, 26, mono=True)
    b += [arrow("M160 95H200V140")]
    b += number_boxes(x0, 150, vals, cell, 74, WHITE, size=26, hi={3})
    b += [text(x0 + 3.5 * cell - 14, 104, "one element", 20, anchor="end", bold=True, fill=A), arrow(f"M{x0 + 3.5 * cell - 8} 98H{x0 + 3.5 * cell}V146", color=A, head=True)]
    b += idx_chips(x0, 236, [0, 1, 2, 3, 4], cell)
    b += [text(x0, 306, "index: the position number, starting at 0", 22, anchor="start", bold=True, fill=G)]
    b += [box(20, 336, 600, 62, GREY), text(320, 376, "steps = [6200, 8100, 4500, 9300, 7000]", 21, mono=True, bold=True)]
    save("array-boxes.svg", "A list called steps drawn as a row of five boxes holding 6200, 8100, 4500, 9300 and 7000. Each box is one element. Under each box is its index, 0 to 4", b, h=420)

    # 2 Index 0 in Python, 1 in pseudocode
    b = [text(320, 36, "Two ways to number the same boxes", 27, bold=True)]
    b += [text(x0, 82, "Pseudocode: Steps[1] to Steps[5]", 21, anchor="start", bold=True, fill=PURPLE[1])]
    b += number_boxes(x0, 94, [1, 2, 3, 4, 5], cell, 44, PURPLE, size=22, hi={2})
    b += number_boxes(x0, 138, vals, cell, 74, WHITE, size=26, hi={2})
    b += number_boxes(x0, 212, [0, 1, 2, 3, 4], cell, 44, GREEN, size=22, hi={2})
    b += [text(x0, 284, "Python: steps[0] to steps[4]", 21, anchor="start", bold=True, fill=G)]
    b += [box(20, 314, 600, 112, WHITE), text(320, 352, "The same element, 4500:", 23, bold=True),
          text(320, 398, "steps[2]  in Python,  Steps[3]  in pseudocode", 21, mono=True)]
    save("array-index-0-1.svg", "The same five values with two rows of numbers. Pseudocode numbers them 1 to 5 above the boxes. Python numbers them 0 to 4 below. The value 4500 is steps[2] in Python and Steps[3] in pseudocode", b, h=450)

    # 3 Changing one element
    b = [text(320, 36, "Change one element", 28, bold=True)]
    b += [text(x0, 82, "Before", 22, anchor="start", bold=True, fill=LINE)]
    b += number_boxes(x0, 94, vals, cell, 64, WHITE, size=24)
    b += [box(160, 182, 320, 52, BLUE), text(320, 216, "steps[2] = 5000", 24, mono=True, bold=True), arrow("M320 236V262")]
    b += [text(x0, 290, "After", 22, anchor="start", bold=True, fill=LINE)]
    b += number_boxes(x0, 302, [6200, 8100, 5000, 9300, 7000], cell, 64, WHITE, size=24, hi={2})
    b += idx_chips(x0, 370, [0, 1, 2, 3, 4], cell)
    b += [text(320, 446, "Only index 2 changes. The old 4500 is gone.", 22, bold=True)]
    save("array-change.svg", "Before: the list holds 6200, 8100, 4500, 9300, 7000. The line steps[2] = 5000 puts 5000 in the box with index 2. After: the list holds 6200, 8100, 5000, 9300, 7000. Only that one box changed", b, h=470)

    # 4 append adds to the end
    b = [text(320, 36, "append adds to the end", 28, bold=True)]
    rows = [("times = []", []), ("times.append(8)", [8]), ("times.append(15)", [8, 15]), ("times.append(22)", [8, 15, 22])]
    for k, (code, items) in enumerate(rows):
        y = 70 + k * 92
        b += [box(20, y, 270, 60, BLUE), text(155, y + 39, code, 21, mono=True, bold=True), arrow(f"M292 {y + 30}H330")]
        if items:
            b += number_boxes(340, y, items, 90, 60, WHITE, size=26, hi={len(items) - 1})
        else:
            b.append(f'<rect x="340" y="{y}" width="90" height="60" rx="6" fill="none" stroke="{LINE}" stroke-width="3" stroke-dasharray="8 6"/>')
            b.append(text(450, y + 38, "empty", 20, anchor="start", fill=LINE))
    b += [text(320, 446, "The list grows by one each time.", 23, bold=True)]
    save("array-append.svg", "Four steps. times starts as an empty list. times.append(8) gives a list holding 8. append(15) adds 15 on the end, and append(22) adds 22 on the end, so the list grows by one each time", b, h=470)

    # 5 Loop by index
    buses, cell = [8, 15, 22, 29], 110
    xb = 100
    b = [text(320, 36, "range(len(buses)) gives every index", 26, bold=True)]
    b += number_boxes(xb, 66, buses, cell, 64, WHITE, size=26)
    b += idx_chips(xb, 130, [0, 1, 2, 3], cell)
    b += [box(20, 196, 600, 50, GREY), text(320, 229, "len(buses) is 4, so i is 0, 1, 2, then 3", 21, bold=True)]
    b += [box(140, 262, 160, 44, BLUE), text(220, 292, "i", 22, mono=True, bold=True), box(300, 262, 200, 44, BLUE), text(400, 292, "buses[i]", 22, mono=True, bold=True)]
    for k, v in enumerate(buses):
        y = 306 + k * 40
        b += [box(140, y, 160, 40, WHITE, rx=0, sw=2), text(220, y + 28, str(k), 22), box(300, y, 200, 40, WHITE, rx=0, sw=2), text(400, y + 28, str(v), 22)]
    save("array-loop-index.svg", "A list of bus times 8, 15, 22 and 29 with indexes 0 to 3. len(buses) is 4, so the loop variable i takes the values 0, 1, 2 and 3. A table shows each i and the value buses[i]: 8, 15, 22 and 29", b, h=480)

    # 6 Filling a list from input
    b = [text(320, 36, "Fill a list from input", 28, bold=True)]
    for k, nm in enumerate(["Ana", "Raj", "Lee"]):
        cx = 140 + k * 180
        b += [box(cx - 80, 66, 160, 56, BLUE), text(cx, 102, f"Name: {nm}", 21, bold=True)]
        b += [text(cx, 150, f"time {k + 1}", 19, fill=LINE), arrow(f"M{cx} 160V214")]
        b += [box(cx - 80, 220, 160, 64, WHITE), text(cx, 262, nm, 26, bold=True)]
        b += number_boxes(cx - 80, 284, [k], 160, 40, GREEN, size=20)
    b += [box(20, 350, 600, 70, GREY), *lines2(320, 378, "Each time round the loop, input gives one", "name and append puts it on the end.", 22)]
    save("array-fill-input.svg", "Three times round a loop. The user types Ana, then Raj, then Lee. Each name goes on the end of the list, so Ana gets index 0, Raj index 1 and Lee index 2", b, h=440)

    # 7 Totalling trace
    b = [text(320, 36, "Totalling: add each value to the total", 26, bold=True)]
    b += number_boxes(160, 62, [4, 7, 3, 6], 80, 56, WHITE, size=26)
    b += [text(150, 98, "sales", 22, anchor="end", mono=True, bold=True)]
    b += [box(150, 140, 150, 44, BLUE), text(225, 170, "s", 22, mono=True, bold=True), box(300, 140, 190, 44, BLUE), text(395, 170, "total", 22, mono=True, bold=True)]
    rows = [("start", "0"), ("4", "0 + 4 = 4"), ("7", "4 + 7 = 11"), ("3", "11 + 3 = 14"), ("6", "14 + 6 = 20")]
    for k, (s, t) in enumerate(rows):
        y = 184 + k * 40
        col = AMBER if k == 4 else WHITE
        b += [box(150, y, 150, 40, WHITE, rx=0, sw=2), text(225, y + 28, s, 21, fill=LINE if k == 0 else INK), box(300, y, 190, 40, col, rx=0, sw=2), text(395, y + 28, t, 21)]
    b += [text(320, 420, "Total: 20", 26, bold=True, fill=G)]
    save("array-total-trace.svg", "The sales list 4, 7, 3 and 6. A table follows total: it starts at 0, then becomes 4, 11, 14 and finally 20 as each value is added. The program shows Total: 20", b, h=440)

    # 8 Counting
    b = [text(320, 36, "Counting: add 1 when the rule is true", 26, bold=True)]
    b += [box(20, 60, 600, 46, GREY), text(320, 92, "Rule:  s >= 5", 24, mono=True, bold=True)]
    sales, cell, xs = [4, 7, 3, 6], 120, 80
    counts = [0, 1, 1, 2]
    b += number_boxes(xs, 126, sales, cell, 64, WHITE, size=28, hi={1, 3}, hicol=GREEN)
    for k, v in enumerate(sales):
        cx = xs + k * cell + cell / 2
        b.append(tick(cx, 226) if v >= 5 else cross(cx, 226))
        b += [text(cx, 278, "+1" if v >= 5 else "no", 22, bold=True, fill=G if v >= 5 else R)]
        b += [box(cx - 40, 296, 80, 50, BLUE if v >= 5 else WHITE), text(cx, 330, str(counts[k]), 24, bold=True)]
    b += [text(xs - 10, 330, "count", 21, anchor="end", mono=True, bold=True)]
    b += [text(320, 400, "Big sales: 2", 26, bold=True, fill=G)]
    save("array-count.svg", "The rule is s is at least 5. The sales 4, 7, 3 and 6 are checked in turn. 7 and 6 pass, so count goes 0, 1, 1, 2. The program shows Big sales: 2", b, h=420)

    # 9 Highest so far
    temps, cell, xt = [21, 25, 19, 28, 23], 100, 70
    high = [21, 25, 25, 28, 28]
    b = [text(320, 36, "Keep the highest so far", 28, bold=True)]
    b += [text(xt, 78, "temps", 22, anchor="start", mono=True, bold=True)]
    b += number_boxes(xt, 90, temps, cell, 64, WHITE, size=28)
    b += idx_chips(xt, 154, [0, 1, 2, 3, 4], cell)
    b += [text(xt, 236, "highest after each step", 22, anchor="start", mono=False, bold=True)]
    changed = {0, 1, 3}
    b += number_boxes(xt, 248, high, cell, 64, BLUE, size=28, hi=changed)
    for k in range(5):
        cx = xt + k * cell + cell / 2
        b += [text(cx, 340, "start" if k == 0 else ("new!" if k in changed else "same"), 20, bold=True, fill=A if k in changed else LINE)]
    b += [box(20, 362, 600, 56, GREY), text(320, 398, "if t > highest:  highest = t", 23, mono=True, bold=True)]
    save("array-max-walk.svg", "Temperatures 21, 25, 19, 28 and 23. highest starts at the first value, 21. It changes to 25, stays 25 for 19, changes to 28, and stays 28 for 23. The rule is: if t is bigger than highest, highest becomes t", b, h=440)

    # 10 Highest and lowest
    b = [text(320, 36, "Highest and lowest: one sign changes", 26, bold=True)]
    for x, title, sign, col, ans in [(20, "Highest (maximum)", ">", AMBER, "28"), (330, "Lowest (minimum)", "<", BLUE, "19")]:
        b += [box(x, 64, 290, 280, col), text(x + 145, 104, title, 24, bold=True)]
        b += code_panel(x + 15, 124, 260, 120, [f"{'top' if sign == '>' else 'low'} = temps[0]", "for t in temps:", f"  if t {sign} {'top' if sign == '>' else 'low'}:"], size=20)
        b += [text(x + 145, 290, f"Answer: {ans}", 26, bold=True)]
    b += [box(20, 362, 600, 56, GREY), text(320, 398, "Shortcuts: max(temps) and min(temps)", 23, bold=True)]
    save("array-max-min.svg", "Two panels side by side. To find the highest, start from temps[0] and use if t > top. To find the lowest, use the same code with a less-than sign. For 21, 25, 19, 28, 23 the highest is 28 and the lowest is 19", b, h=440)

    # 11 Why start from the first element
    night, cell, xn = [-3, -7, -1, -5], 110, 100
    b = [text(320, 36, "Night temperatures: why start from [0]?", 25, bold=True)]
    b += number_boxes(xn, 62, night, cell, 64, WHITE, size=28)
    b += [box(20, 152, 290, 200, RED), text(165, 190, "highest = 0", 24, mono=True, bold=True), *lines2(165, 236, "No value beats 0,", "so the answer is 0.", 22),
          text(160, 316, "0 is not in the list!", 22, bold=True, fill=R), cross(286, 310)]
    b += [box(330, 152, 290, 200, GREEN), text(475, 190, "highest = night[0]", 22, mono=True, bold=True), *lines2(475, 236, "Starts at -3, then", "-1 beats it.", 22),
          text(460, 316, "Answer: -1", 24, bold=True, fill=G), tick(586, 310)]
    b += [text(320, 400, "Start from the first element, not from 0.", 23, bold=True)]
    save("array-max-start-zero.svg", "Night temperatures -3, -7, -1 and -5. Starting highest at 0 gives the wrong answer 0, because every value is below 0 and 0 is not in the list. Starting at night[0] gives the right answer, -1", b, h=420)

    # 12 Average
    rt, cell, xr = [310, 280, 295, 315], 110, 100
    b = [text(320, 36, "Average = total ÷ how many", 28, bold=True)]
    b += number_boxes(xr, 64, rt, cell, 64, WHITE, size=26)
    yb = 140
    b.append(f'<path d="M{xr} {yb}V{yb + 16}H{xr + 4 * cell}V{yb}" fill="none" stroke="{LINE}" stroke-width="4"/>')
    b += [arrow(f"M{xr + 2 * cell} {yb + 18}V{yb + 50}")]
    b += [box(60, 214, 200, 80, BLUE), text(160, 248, "total", 22, bold=True), text(160, 280, "1200", 26, bold=True)]
    b += [text(290, 266, "÷", 40, bold=True)]
    b += [box(320, 214, 150, 80, PURPLE), text(395, 248, "how many", 21, bold=True), text(395, 280, "4", 26, bold=True)]
    b += [text(500, 266, "=", 40, bold=True), box(530, 214, 90, 80, GREEN), text(575, 264, "300.0", 22, bold=True)]
    b += [box(20, 318, 600, 62, GREY), text(320, 357, "average = total / len(times)", 23, mono=True, bold=True)]
    save("array-average.svg", "Four reaction times 310, 280, 295 and 315 are added to make a total of 1200. The total is divided by how many there are, 4, to give the average 300.0", b, h=400)

    # 13 Divide by zero
    b = [text(320, 36, "An empty list has no average", 28, bold=True)]
    b += [box(220, 62, 200, 56, WHITE), text(320, 98, "times = []", 23, mono=True, bold=True)]
    b += [diamond(320, 176, 300, 84), text(320, 184, "len(times) > 0 ?", 22, mono=True, bold=True)]
    b += [arrow("M170 176H110V236"), text(140, 166, "Yes", 22, bold=True, fill=G), arrow("M470 176H530V236"), text(500, 166, "No", 22, bold=True, fill=R)]
    b += [box(20, 240, 260, 80, GREEN), *lines2(150, 272, "work out", "total / len(times)", 21)]
    b += [box(360, 240, 260, 80, AMBER), *lines2(490, 272, "show", '"No times yet"', 21)]
    b += [box(20, 342, 600, 56, RED), text(320, 377, "No check: ZeroDivisionError", 23, mono=True, bold=True)]
    save("array-divide-zero.svg", "A flowchart. If the length of times is more than 0, work out total divided by length. If not, show No times yet. Without the check, an empty list causes a ZeroDivisionError", b, h=420)

    # 14 Parallel arrays
    names, jumps, cell, xp = ["Ava", "Ben", "Cai"], ["3.4", "4.1", "3.8"], 140, 180
    b = [text(320, 36, "Parallel arrays share an index", 28, bold=True)]
    b += [text(xp - 14, 100, "names", 22, anchor="end", mono=True, bold=True), text(xp - 14, 184, "jumps", 22, anchor="end", mono=True, bold=True)]
    b += number_boxes(xp, 64, names, cell, 60, WHITE, size=26, hi={1})
    b += number_boxes(xp, 148, jumps, cell, 60, WHITE, size=26, hi={1})
    b += idx_chips(xp, 216, [0, 1, 2], cell)
    b.append(f'<rect x="{xp + cell - 6}" y="56" width="{cell + 12}" height="208" rx="10" fill="none" stroke="{A}" stroke-width="4" stroke-dasharray="10 6"/>')
    b += [box(20, 290, 600, 112, GREY), text(320, 330, "Index 1 is one person:", 23, bold=True), text(320, 376, "names[1] is Ben,  jumps[1] is 4.1", 22, mono=True)]
    save("parallel-arrays.svg", "Two lists lined up. names holds Ava, Ben and Cai. jumps holds 3.4, 4.1 and 3.8. A dashed frame goes round index 1 in both lists: names[1] is Ben and jumps[1] is 4.1, so they belong to the same person", b, h=420)

    # 15 Find the winner
    b = [text(320, 36, "Find the position, then the name", 27, bold=True)]
    b += [text(xp - 14, 100, "jumps", 22, anchor="end", mono=True, bold=True)]
    b += number_boxes(xp, 64, jumps, cell, 60, WHITE, size=26, hi={1})
    b += idx_chips(xp, 124, [0, 1, 2], cell)
    cx = xp + 1.5 * cell
    b += [arrow(f"M{cx} 166V196", color=A), box(cx - 100, 200, 200, 56, BLUE), text(cx, 236, "best = 1", 24, mono=True, bold=True)]
    b += [text(20, 222, "1  Find where the", 22, anchor="start", bold=True), text(20, 250, "biggest jump is", 22, anchor="start", bold=True)]
    b += [arrow(f"M{cx} 258V288", color=A)]
    b += [text(cx + 16, 280, "2  same index", 21, anchor="start", bold=True, fill=A)]
    b += [text(xp - 14, 334, "names", 22, anchor="end", mono=True, bold=True)]
    b += number_boxes(xp, 292, names, cell, 60, WHITE, size=26, hi={1})
    b += [box(20, 376, 600, 56, GREY), text(320, 412, "names[best]  →  Winner: Ben", 24, bold=True, fill=G)]
    save("parallel-winner.svg", "Step 1: look through jumps and find where the biggest value, 4.1, is. It is index 1, so best is 1. Step 2: use the same index in names. names[1] is Ben, so the winner is Ben", b, h=450)

    # 16 Grade calculator plan
    b = [box(150, 20, 340, 60, BLUE), text(320, 59, "Class grade calculator", 27, bold=True)]
    groups = [(10, ["Get the", "marks"], ["Ask for each", "mark"], ["Check it is", "0 to 100"]),
              (220, ["Show each", "student"], ["Name and", "mark"], ["grade(mark)", "gives A, B, C"]),
              (430, ["Show the", "class results"], ["Average and", "top student"], ["Count who", "passed"])]
    for x, top, c1, c2 in groups:
        cx = x + 100
        b.append(arrow(f"M320 82V110H{cx}V134"))
        b += [box(x, 136, 200, 72, PURPLE), *lines2(cx, 166, top[0], top[1], 21, bold=True)]
        b += [arrow(f"M{cx} 210V236"), box(x + 10, 238, 180, 72, WHITE), *lines2(cx, 268, c1[0], c1[1], 20)]
        b += [arrow(f"M{cx} 312V338"), box(x + 10, 340, 180, 72, WHITE), *lines2(cx, 370, c2[0], c2[1], 20)]
    b += [text(320, 450, "Data: names and marks are parallel arrays", 22, bold=True, fill=LINE)]
    save("grade-calculator-plan.svg", "A structure diagram for the class grade calculator. It splits into three parts: get the marks (ask for each mark and check it is 0 to 100), show each student (name, mark and the grade from the grade function), and show the class results (average, top student and how many passed). Names and marks are parallel arrays", b, h=470)


def mini_table(x, y, cols, rows, cw, rh=40, size=20, hi_rows=None, head=BLUE):
    """A small trace table: a header row and value rows, with column widths cw (a list)."""
    out, cx = [], x
    for k, c in enumerate(cols):
        out += [box(cx, y, cw[k], rh, head, rx=0, sw=2), text(cx + cw[k] / 2, y + rh / 2 + size * 0.36, c, size, bold=True, mono=True)]
        cx += cw[k]
    for r, row in enumerate(rows):
        cx, ry = x, y + rh * (r + 1)
        col = AMBER if hi_rows and r in hi_rows else WHITE
        for k, v in enumerate(row):
            out += [box(cx, ry, cw[k], rh, col, rx=0, sw=2)]
            if v:
                out.append(text(cx + cw[k] / 2, ry + rh / 2 + size * 0.36, v, size, mono=True))
            cx += cw[k]
    return out


def search_sort_diagrams():
    # --- Section 6: Linear Search, Bubble Sort and Trace Tables ----------------------------------------
    G, R, A = "#15803d", "#b91c1c", "#b45309"
    # 1 A linear search walks along the list
    items, cell, x0 = ["hat", "glove", "scarf", "bag", "cap"], 112, 40
    b = [text(320, 38, "Linear search for \u201cscarf\u201d", 28, bold=True)]
    b += number_boxes(x0, 70, items, cell, 70, WHITE, size=24, hi={2}, hicol=GREEN)
    b += idx_chips(x0, 140, [0, 1, 2, 3, 4], cell)
    for k in range(3):
        cx = x0 + k * cell + cell / 2
        b += [text(cx, 220, f"check {k + 1}", 20, bold=True, fill=LINE)]
        b.append(cross(cx, 252) if k < 2 else tick(cx, 252))
    b += [arrow(f"M{x0 + 30} 290H{x0 + 2.5 * cell}", color=A), text(x0, 326, "Start at index 0 and move right, one at a time", 21, anchor="start", bold=True, fill=A)]
    b += [box(20, 350, 600, 56, GREEN), text(320, 386, "Found at index 2 after 3 checks", 23, bold=True)]
    b += [text(320, 436, "bag and cap are never checked", 21, fill=LINE)]
    save("search-linear-walk.svg", "A list of five items: hat, glove, scarf, bag and cap, with indexes 0 to 4. A linear search for scarf starts at index 0 and checks each item in turn. Hat and glove do not match. Scarf, the third item checked, matches, so the search finds it at index 2. Bag and cap are never checked", b, h=460)

    # 2 The found flag
    b = [text(320, 38, "A flag remembers what happened", 27, bold=True)]
    b += [box(30, 66, 260, 64, RED), text(160, 107, "found = False", 24, mono=True, bold=True), text(160, 158, "before the loop", 20, fill=LINE)]
    b += [arrow("M292 98H346")]
    b += [box(350, 66, 260, 64, GREEN), text(480, 107, "found = True", 24, mono=True, bold=True), text(480, 158, "when a match is found", 20, fill=LINE)]
    b += [box(20, 190, 600, 60, GREY), text(320, 228, "After the loop, the flag tells you the result", 22, bold=True)]
    b += [arrow("M200 252V286"), arrow("M440 252V286")]
    b += [box(60, 290, 280, 110, GREEN), text(200, 330, "if found:", 22, mono=True, bold=True), text(200, 372, "\u201cLocker in use\u201d", 21)]
    b += [box(360, 290, 220, 110, RED), text(470, 330, "else:", 22, mono=True, bold=True), text(470, 372, "\u201cFree locker\u201d", 21)]
    b += [text(320, 440, "A flag is True or False, like a light switch", 21, fill=LINE)]
    save("search-found-flag.svg", "Before the loop, found = False. When the search finds a match, it sets found = True. After the loop, if found is True the program says Locker in use; otherwise it says Free locker. A flag is True or False, like a light switch", b, h=460)

    # 3 for checks everything, while can stop early
    vals, cell, x0 = [6, 2, 8, 2, 5, 9], 86, 62
    b = [text(320, 36, "Searching for 8", 28, bold=True)]
    b += [text(x0, 82, "for loop: checks all 6 items", 22, anchor="start", bold=True, fill=LINE)]
    b += number_boxes(x0, 94, vals, cell, 60, WHITE, size=24, hi={2}, hicol=GREEN)
    for k in range(6):
        b += [tick(x0 + k * cell + cell / 2, 178, 10, LINE)]
    b += [text(x0, 252, "while loop: stops after 3 checks", 22, anchor="start", bold=True, fill=G)]
    b += number_boxes(x0, 264, vals, cell, 60, WHITE, size=24, hi={2}, hicol=GREEN)
    for k in range(3):
        b += [tick(x0 + k * cell + cell / 2, 348, 10, G)]
    b += [text(x0 + 4.5 * cell, 354, "not checked", 20, fill=LINE)]
    b += [box(20, 386, 600, 60, GREY), text(320, 424, "while i < n and not found:", 22, mono=True, bold=True)]
    save("search-stop-early.svg", "Searching for 8 in the list 6, 2, 8, 2, 5, 9. A for loop checks all 6 items. A while loop with the condition i < n and not found, where n is the length of the list, stops after 3 checks, as soon as it finds the 8 at index 2. The last three items are not checked", b, h=470)

    # 4 Search one list, read the other
    names, lockers, cell, x0 = ["Ivy", "Max", "Noor"], [14, 9, 27], 140, 110
    b = [text(320, 38, "Search one list, use the index in the other", 25, bold=True)]
    b += [text(x0 - 12, 109, "names", 22, anchor="end", mono=True, bold=True)]
    b += number_boxes(x0, 70, names, cell, 64, WHITE, size=24, hi={1}, hicol=GREEN)
    b += idx_chips(x0, 134, [0, 1, 2], cell)
    b += [text(x0 - 12, 223, "lockers", 22, anchor="end", mono=True, bold=True)]
    b += number_boxes(x0, 184, lockers, cell, 64, WHITE, size=24, hi={1}, hicol=GREEN)
    b += [box(20, 276, 600, 150, GREY), text(320, 314, "1. Search names for \u201cMax\u201d: pos = 1", 22, bold=True),
          text(320, 356, "2. Use the same index: lockers[1] is 9", 22, bold=True),
          text(320, 398, "No match? pos stays -1: not found", 21, fill=LINE)]
    save("search-parallel.svg", "Two parallel arrays: names holds Ivy, Max and Noor, and lockers holds 14, 9 and 27, with indexes 0 to 2. Searching names for Max gives pos = 1. The same index in lockers gives 9. If there is no match, pos stays -1, which means not found", b, h=450)

    # 5 Parts of a trace table
    b = [text(320, 36, "The parts of a trace table", 28, bold=True)]
    b += code_panel(20, 60, 290, 150, ["total = 0", "for n in [4, 7, 2]:", "    total = total + n", "print(total)"], size=19)
    b += mini_table(340, 60, ["n", "total", "OUTPUT"], [["", "0", ""], ["4", "4", ""], ["7", "11", ""], ["2", "13", ""], ["", "", "13"]], [70, 90, 120], rh=38, size=19)
    b += [box(20, 300, 600, 140, WHITE),
          text(40, 334, "\u2022 one column for each variable", 21, anchor="start", bold=True, fill=BLUE[1]),
          text(40, 370, "\u2022 an OUTPUT column for what is printed", 21, anchor="start", bold=True, fill=G),
          text(40, 406, "\u2022 a new row each time a value changes", 21, anchor="start", bold=True, fill=A)]
    save("trace-table-parts.svg", "A program that adds 4, 7 and 2 to a total beside its trace table. The table has a column for n, a column for total and an OUTPUT column. The rows read: total 0; n 4, total 4; n 7, total 11; n 2, total 13; output 13. One column for each variable, an OUTPUT column for what is printed, and a new row each time a value changes", b, h=460)

    # 6 Only write what changes
    b = [text(320, 36, "Only write a value when it changes", 27, bold=True)]
    b += code_panel(20, 60, 270, 150, ["x = 10", "while x > 4:", "    x = x - 3", "    print(x)"], size=20)
    b += mini_table(330, 60, ["x", "OUTPUT"], [["10", ""], ["7", "7"], ["4", "4"]], [110, 150], rh=42, size=21)
    b += [box(20, 236, 600, 90, AMBER), text(320, 272, "x is 4 and 4 > 4 is False,", 22, bold=True), text(320, 306, "so the loop stops", 22, bold=True)]
    b += [box(20, 344, 600, 90, WHITE), text(320, 380, "Empty box = nothing changed in that column", 21, bold=True, fill=LINE),
          text(320, 414, "Do not copy the old value down", 21, fill=LINE)]
    save("trace-only-changes.svg", "A loop that starts with x = 10 and takes 3 away while x is more than 4, printing x each time. Its trace table has the rows: x 10; x 7, output 7; x 4, output 4. Then 4 > 4 is False, so the loop stops. An empty box means nothing changed in that column; do not copy the old value down", b, h=450)

    # 7 Swap with a temporary variable
    b = [text(320, 36, "Swap two values with temp", 28, bold=True)]
    labels = ["a", "b", "temp"]
    states = [("Start", ["12", "9", ""]), ("temp = a", ["12", "9", "12"]), ("a = b", ["9", "9", "12"]), ("b = temp", ["9", "12", "12"])]
    for r, (code, vals3) in enumerate(states):
        y = 84 + r * 88
        b += [box(20, y, 190, 64, BLUE if r else GREY), text(115, y + 40, code, 22, mono=True, bold=True), arrow(f"M212 {y + 32}H246")]
        for k in range(3):
            changed = r and vals3[k] != states[r - 1][1][k]
            b += [box(256 + k * 124, y, 112, 64, GREEN if changed else WHITE, rx=8)]
            b += [text(256 + k * 124 + 56, y + 42, vals3[k] or "-", 24, bold=True)]
            if r == 0:
                b += [text(256 + k * 124 + 56, y - 8, labels[k], 20, mono=True, bold=True, fill=LINE)]
    b += [text(320, 446, "a and b have changed places", 23, bold=True, fill=G)]
    save("swap-temp.svg", "Swapping a = 12 and b = 9 in three steps. temp = a copies 12 into temp. a = b puts 9 in a. b = temp puts 12 in b. Now a is 9 and b is 12: they have changed places", b, h=470)

    # 8 Swap without temp loses a value
    b = [text(320, 36, "Without temp, a value is lost", 28, bold=True)]
    states = [("Start", ["12", "9"]), ("a = b", ["9", "9"]), ("b = a", ["9", "9"])]
    for r, (code, v2) in enumerate(states):
        y = 88 + r * 88
        b += [box(20, y, 190, 64, RED if r else GREY), text(115, y + 40, code, 22, mono=True, bold=True), arrow(f"M212 {y + 32}H246")]
        for k in range(2):
            b += [box(256 + k * 150, y, 130, 64, WHITE, rx=8), text(256 + k * 150 + 65, y + 42, v2[k], 24, bold=True)]
            if r == 0:
                b += [text(256 + k * 150 + 65, y - 8, "ab"[k], 20, mono=True, bold=True, fill=LINE)]
    b += [box(20, 350, 600, 56, RED), text(320, 386, "The 12 was overwritten before it was copied", 21, bold=True)]
    b += [text(320, 440, "This swap works:  a, b = b, a", 21, mono=True, bold=True, fill=G)]
    save("swap-wrong.svg", "Trying to swap a = 12 and b = 9 without a temporary variable. a = b makes a 9. b = a then copies that 9 into b, so both are 9. The 12 was overwritten before it was copied. The Python shortcut a, b = b, a does swap them", b, h=460)

    # 9 One pass of a bubble sort
    cell, x0 = 92, 150
    b = [text(320, 36, "One pass: compare neighbours, swap if needed", 24, bold=True)]
    rows = [([58, 52, 61, 49], (0, 1), "swap"), ([52, 58, 61, 49], (1, 2), "no swap"), ([52, 58, 61, 49], (2, 3), "swap")]
    for r, (vals4, pair, what) in enumerate(rows):
        y = 64 + r * 86
        b += [text(20, y + 40, f"i = {r}", 22, anchor="start", mono=True, bold=True)]
        b += number_boxes(x0, y, vals4, cell, 60, WHITE, size=24, hi=set(pair), hicol=AMBER)
        b += [text(x0 + 4 * cell + 14, y + 40, what, 21, anchor="start", bold=True, fill=G if what == "swap" else LINE)]
    b += [text(20, 364, "After", 22, anchor="start", bold=True)]
    b += number_boxes(x0, 326, [52, 58, 49, 61], cell, 60, WHITE, size=24, hi={3}, hicol=GREEN)
    b += [text(320, 430, "The largest value has bubbled to the end", 22, bold=True, fill=G)]
    save("bubble-one-pass.svg", "One pass of a bubble sort on the race times 58, 52, 61, 49. At i = 0, 58 and 52 are compared and swapped. At i = 1, 58 and 61 are already in order. At i = 2, 61 and 49 are swapped. After the pass the list is 52, 58, 49, 61: the largest value has bubbled to the end", b, h=450)

    # 10 Pass after pass until no swaps
    cell, x0 = 74, 130
    b = [text(320, 36, "Keep doing passes until nothing swaps", 26, bold=True)]
    b += [text(20, 98, "Start", 22, anchor="start", bold=True)]
    b += number_boxes(x0, 64, [7, 3, 9, 2], cell, 54, GREY, size=24)
    passes = [([3, 7, 2, 9], "2 swaps", {3}), ([3, 2, 7, 9], "1 swap", {2, 3}), ([2, 3, 7, 9], "1 swap", {0, 1, 2, 3}), ([2, 3, 7, 9], "0 swaps: stop", {0, 1, 2, 3})]
    for r, (v4, note, done) in enumerate(passes):
        y = 136 + r * 72
        b += [text(20, y + 36, f"Pass {r + 1}", 22, anchor="start", bold=True)]
        b += number_boxes(x0, y, v4, cell, 54, WHITE, size=24, hi=done, hicol=GREEN)
        b += [text(x0 + 4 * cell + 14, y + 36, note, 20, anchor="start", bold=True, fill=R if r == 3 else LINE)]
    b += [text(320, 448, "swapped = False at the start of each pass", 21, mono=True, bold=True)]
    save("bubble-passes.svg", "A bubble sort on 7, 3, 9, 2. Pass 1 makes 2 swaps and gives 3, 7, 2, 9. Pass 2 makes 1 swap and gives 3, 2, 7, 9. Pass 3 makes 1 swap and gives 2, 3, 7, 9. Pass 4 makes no swaps, so the sort stops. swapped is set to False at the start of each pass", b, h=470)

    # 11 Ascending and descending
    cell, x0 = 100, 170
    b = [text(320, 36, "Ascending or descending?", 28, bold=True)]
    b += [box(20, 66, 600, 168, WHITE), text(40, 102, "Ascending: smallest first", 23, anchor="start", bold=True, fill=G)]
    b += number_boxes(x0, 120, [56, 73, 81], cell, 56, GREEN, size=24)
    b += [text(320, 214, "if s[i] > s[i + 1]:  swap", 21, mono=True, bold=True)]
    b += [box(20, 254, 600, 168, WHITE), text(40, 290, "Descending: largest first", 23, anchor="start", bold=True, fill=BLUE[1])]
    b += number_boxes(x0, 308, [81, 73, 56], cell, 56, BLUE, size=24)
    b += [text(320, 402, "if s[i] < s[i + 1]:  swap", 21, mono=True, bold=True)]
    b += [text(320, 452, "Only the comparison sign changes", 22, bold=True, fill=LINE)]
    save("bubble-asc-desc.svg", "Ascending order is smallest first: 56, 73, 81, made by swapping when s[i] > s[i + 1]. Descending order is largest first: 81, 73, 56, made by swapping when s[i] < s[i + 1]. Only the comparison sign changes", b, h=470)

    # 12 Tracing a sort: write the list after each swap
    b = [text(320, 36, "Tracing a sort pass", 28, bold=True)]
    b += code_panel(20, 58, 600, 128, ["for i in range(len(s) - 1):", "    if s[i] > s[i + 1]:", "        (swap s[i] and s[i + 1])"], size=20)
    b += mini_table(40, 204, ["i", "s[0]", "s[1]", "s[2]"], [["", "5", "1", "3"], ["0", "1", "5", ""], ["1", "", "3", "5"]], [100, 140, 140, 140], rh=44, size=22, hi_rows={1, 2})
    b += [text(320, 412, "Write the elements that change after each swap", 21, bold=True, fill=A)]
    b += [text(320, 446, "Result: 1, 3, 5", 22, bold=True, fill=G)]
    save("trace-sort-example.svg", "One pass of a bubble sort on 5, 1, 3 traced in a table with columns i, s[0], s[1] and s[2]. The first row holds 5, 1, 3. When i is 0, s[0] becomes 1 and s[1] becomes 5. When i is 1, s[1] becomes 3 and s[2] becomes 5. Write the elements that change after each swap. The result is 1, 3, 5", b, h=470)

    # 13 Swap both parallel arrays together
    cell, x0 = 110, 150
    b = [text(320, 36, "Sorting parallel arrays: swap both", 26, bold=True)]
    b += [text(x0 - 12, 101, "team", 21, anchor="end", mono=True, bold=True)]
    b += number_boxes(x0, 66, ["Lions", "Comets", "Owls", "Foxes"], cell, 56, WHITE, size=20, hi={0, 1})
    b += [text(x0 - 12, 161, "pts", 21, anchor="end", mono=True, bold=True)]
    b += number_boxes(x0, 126, [9, 15, 4, 12], cell, 56, WHITE, size=22, hi={0, 1})
    b += [text(320, 222, "9 < 15, so swap index 0 and 1 in BOTH lists", 21, bold=True, fill=A)]
    b += number_boxes(x0, 244, ["Comets", "Lions", "Owls", "Foxes"], cell, 56, WHITE, size=20, hi={0, 1}, hicol=GREEN)
    b += number_boxes(x0, 304, [15, 9, 4, 12], cell, 56, WHITE, size=22, hi={0, 1}, hicol=GREEN)
    b += [box(20, 382, 600, 64, RED), text(320, 421, "Swap only pts and Lions gets Comets' points", 21, bold=True)]
    save("parallel-swap.svg", "Parallel arrays team (Lions, Comets, Owls, Foxes) and pts (9, 15, 4, 12). For a descending sort, 9 is less than 15, so index 0 and index 1 are swapped in both lists, giving Comets 15 then Lions 9. If only pts were swapped, Lions would get Comets' points", b, h=470)

    # 14 Leaderboard plan
    b = [text(320, 36, "Sports leaderboard plan", 28, bold=True), box(200, 56, 240, 56, BLUE), text(320, 92, "Leaderboard", 24, bold=True)]
    parts = [("Sort", "most points first,", "swap teams too"), ("Show", "each place:", "1 Comets 15"), ("Search", "ask for a team,", "show its place")]
    for k, (top, c1, c2) in enumerate(parts):
        x = 20 + k * 210
        cx = x + 100
        b.append(arrow(f"M320 114V140H{cx}V164"))
        b += [box(x, 166, 200, 60, PURPLE), text(cx, 204, top, 23, bold=True)]
        b += [arrow(f"M{cx} 228V254"), box(x + 10, 256, 180, 84, WHITE), *lines2(cx, 292, c1, c2, 20)]
    b += [text(320, 388, "Data: team and pts are parallel arrays", 22, bold=True, fill=LINE)]
    b += [text(320, 428, "Bubble sort, then a linear search", 22, bold=True, fill=G)]
    save("leaderboard-plan.svg", "A structure diagram for the sports leaderboard. It splits into three parts: sort (most points first, swapping the team names too), show (each place, such as 1 Comets 15) and search (ask for a team and show its place). Team and points are parallel arrays. The program uses a bubble sort, then a linear search", b, h=450)


def grid_cells(x, y, data, cw, ch, fills=None, size=22, mono=False):
    """A 2D grid of boxes. data: list of rows. fills: {(r, c): colour pair}."""
    out = []
    for r, row in enumerate(data):
        for c, v in enumerate(row):
            col = (fills or {}).get((r, c), WHITE)
            out.append(box(x + c * cw, y + r * ch, cw, ch, col, rx=4, sw=2))
            if v != "":
                out.append(text(x + c * cw + cw / 2, y + r * ch + ch / 2 + size * 0.36, str(v), size, bold=True, mono=mono))
    return out


def grid_diagrams():
    # --- Section 7: 2D Arrays ------------------------------------------------------------------------------
    G, R, A, P = "#15803d", "#b91c1c", "#b45309", "#6d28d9"
    seats = [["Ava", "Ben", "Cal"], ["Dev", "Eli", "Fay"], ["Gus", "Hal", "Ivy"]]

    # 1 Rows and columns
    cw, ch, x0, y0 = 130, 70, 170, 96
    f = {(1, c): BLUE for c in range(3)}
    f.update({(r, 2): PURPLE for r in range(3)})
    f[(1, 2)] = GREEN
    b = [text(320, 38, "A 2D array: rows and columns", 28, bold=True)]
    b += [text(x0 + c * cw + cw / 2, 84, f"column {c}", 19, bold=True, fill=P) for c in range(3)]
    b += [text(x0 - 14, y0 + r * ch + ch / 2 + 7, f"row {r}", 20, anchor="end", bold=True, fill=BLUE[1]) for r in range(3)]
    b += grid_cells(x0, y0, seats, cw, ch, f, size=24)
    b += [box(20, 330, 600, 60, GREY), text(320, 369, "seats[1][2]  is  Fay", 24, mono=True, bold=True)]
    b += [text(320, 430, "Row 1 goes across. Column 2 goes down. Fay is where they cross.", 19, fill=LINE)]
    save("grid-rows-columns.svg", "The seating plan drawn as a grid of 3 rows and 3 columns: Ava, Ben, Cal in row 0; Dev, Eli, Fay in row 1; Gus, Hal, Ivy in row 2. Row 1 is shaded across the grid. Column 2 is shaded down the grid. Fay is where they cross: seats[1][2]", b, h=470)

    # 2 Row first, then column
    cw, ch, x0, y0 = 120, 60, 260, 76
    f = {(2, c): AMBER for c in range(3)}
    f[(2, 0)] = GREEN
    b = [text(320, 38, "seats[2][0]: row first, then column", 27, bold=True)]
    b += [text(x0 - 14, y0 + r * ch + ch / 2 + 7, f"row {r}", 20, anchor="end", bold=True, fill=LINE) for r in range(3)]
    b += grid_cells(x0, y0, seats, cw, ch, f, size=22)
    b += [arrow(f"M{x0 - 120} {y0 + 10}V{y0 + 2.5 * ch}H{x0 - 80}", color=A)]
    b += [text(x0 - 150, y0 + 30, "1", 30, bold=True, fill=A), text(x0 + cw / 2, y0 + 3 * ch + 34, "2", 30, bold=True, fill=G)]
    b += [box(20, 300, 600, 56, AMBER), text(40, 336, "1.  [2] goes down to row 2", 22, anchor="start", bold=True)]
    b += [box(20, 366, 600, 56, GREEN), text(40, 402, "2.  [0] goes along to column 0: Gus", 22, anchor="start", bold=True)]
    save("grid-lookup.svg", "Finding seats[2][0] in two steps. Step 1: the row index 2 goes down to the bottom row, Gus, Hal, Ivy. Step 2: the column index 0 goes along that row to the first cell, Gus", b, h=450)

    # 3 Index 0 in Python, 1 in pseudocode
    cw, ch = 64, 50
    b = [text(320, 38, "Two ways to number the same grid", 27, bold=True)]
    for k, (gx, start, label, code, col) in enumerate([(90, 0, "Python", "seats[0][0]", GREEN), (390, 1, "Pseudocode", "Seats[1, 1]", PURPLE)]):
        b += [text(gx + 1.5 * cw, 84, label, 24, bold=True, fill=col[1])]
        b += [text(gx + c * cw + cw / 2, 116, str(start + c), 20, bold=True, fill=col[1]) for c in range(3)]
        b += [text(gx - 12, 128 + r * ch + ch / 2 + 7, str(start + r), 20, anchor="end", bold=True, fill=col[1]) for r in range(3)]
        b += grid_cells(gx, 128, [["Ava", "", ""], ["", "", ""], ["", "", ""]], cw, ch, {(0, 0): col}, size=18)
        b += [box(gx - 40, 300, 272, 56, col), text(gx + 96, 336, code, 23, mono=True, bold=True)]
    b += [text(320, 410, "The same cell: top left, row first, then column", 21, bold=True)]
    b += [text(320, 444, "Pseudocode puts both numbers in one pair of brackets", 19, fill=LINE)]
    save("grid-index-0-1.svg", "The same 3 by 3 grid numbered two ways. Python numbers the rows and columns 0, 1, 2, and the top left cell is seats[0][0]. Pseudocode numbers them 1, 2, 3, and the same cell is Seats[1, 1]", b, h=460)

    # 4 Change one cell
    cw, ch = 64, 50
    free = [["-"] * 4 for _ in range(3)]
    after = [row[:] for row in free]
    after[1][2] = "X"
    b = [text(320, 38, "Book one seat", 28, bold=True)]
    b += [text(32, 84, "Before", 22, anchor="start", bold=True, fill=LINE), text(352, 84, "After", 22, anchor="start", bold=True, fill=LINE)]
    b += grid_cells(32, 98, free, cw, ch, size=24, mono=True)
    b += grid_cells(352, 98, after, cw, ch, {(1, 2): GREEN}, size=24, mono=True)
    b += [arrow("M300 173H344")]
    b += [box(140, 290, 360, 60, BLUE), text(320, 329, "cinema[1][2] = \"X\"", 24, mono=True, bold=True)]
    b += [text(320, 400, "Only row 1, seat 2 changes.", 22, bold=True), text(320, 436, "Every other seat stays free.", 20, fill=LINE)]
    save("grid-change.svg", "Before: a cinema of 3 rows and 4 seats, all free, shown as dashes. The line cinema[1][2] = \"X\" changes one cell. After: row 1, seat 2 holds X and every other seat is still free", b, h=470)

    # 5 len of rows and columns
    cw, ch, x0, y0 = 80, 56, 250, 120
    b = [text(320, 38, "How big is the grid?", 28, bold=True)]
    b += [arrow(f"M{x0} 100H{x0 + 4 * cw}", color=P), text(x0 + 2 * cw, 86, "len(grid[0]) = 4 columns", 21, mono=True, bold=True, fill=P)]
    b += [arrow(f"M{x0 - 20} {y0}V{y0 + 3 * ch}", color=G)]
    b += [text(x0 - 34, y0 + 70, "len(grid)", 21, anchor="end", mono=True, bold=True, fill=G), text(x0 - 34, y0 + 100, "= 3 rows", 21, anchor="end", bold=True, fill=G)]
    b += grid_cells(x0, y0, free, cw, ch, size=24, mono=True)
    b += [box(20, 330, 600, 80, GREY), text(320, 362, "The big list holds the rows.", 21, bold=True), text(320, 394, "Each row holds the columns.", 21, bold=True)]
    save("grid-len.svg", "A grid of 3 rows and 4 columns. An arrow down the side is labelled len(grid) = 3, the number of rows. An arrow along the top row is labelled len(grid[0]) = 4, the number of columns", b, h=440)

    # 6 The order the loops visit the cells
    cw, ch, x0, y0 = 120, 80, 200, 110
    b = [text(320, 38, "The order the loops visit the cells", 27, bold=True)]
    b += [text(x0 + c * cw + cw / 2, 96, f"c = {c}", 20, bold=True, fill=P, mono=True) for c in range(3)]
    b += [text(x0 - 16, y0 + r * ch + ch / 2 + 7, f"r = {r}", 20, anchor="end", bold=True, fill=BLUE[1], mono=True) for r in range(2)]
    b += grid_cells(x0, y0, [[1, 2, 3], [4, 5, 6]], cw, ch, {(0, c): BLUE for c in range(3)}, size=26)
    b += [arrow(f"M{x0 + 30} {y0 + 62}H{x0 + 3 * cw - 24}", color=A)]
    b += [arrow(f"M{x0 + 3 * cw - 24} {y0 + 62}L{x0 + 30} {y0 + ch + 20}", color=LINE)]
    b += [arrow(f"M{x0 + 30} {y0 + ch + 62}H{x0 + 3 * cw - 24}", color=A)]
    b += [box(20, 300, 600, 60, BLUE), text(320, 338, "Outer loop: picks the row (r)", 22, bold=True)]
    b += [box(20, 370, 600, 60, PURPLE), text(320, 408, "Inner loop: goes along it (c = 0, 1, 2)", 22, bold=True)]
    save("grid-loop-order.svg", "A grid of 2 rows and 3 columns holding 1 to 6. Numbered arrows show the order the loops visit the cells: along row 0 from left to right, then back to the start of row 1 and along it. The outer loop picks the row, r = 0 then r = 1. The inner loop goes along it, c = 0, 1, 2", b, h=460)

    # 7 Printing a grid row by row
    lines = ["for r in range(len(g)):", "    for c in range(len(g[0])):", "        print(g[r][c], end=\" \")", "    print()"]
    b = [text(320, 38, "Print a grid row by row", 28, bold=True)]
    b += code_panel(20, 66, 420, 170, lines, size=19, bands={2: "#fbbf24", 3: "#4ade80"})
    b += [box(460, 66, 160, 170, WHITE), text(540, 100, "Output", 20, bold=True, fill=LINE), text(540, 150, "1 2 3", 28, mono=True, bold=True), text(540, 200, "4 5 6", 28, mono=True, bold=True)]
    b += [box(20, 262, 600, 72, AMBER), text(320, 292, "end=\" \"  puts a space, not a new line", 21, bold=True), text(320, 320, "so the values in a row stay together", 19)]
    b += [box(20, 346, 600, 72, GREEN), text(320, 376, "print()  lines up with the inner for", 21, bold=True), text(320, 404, "so it runs once after each row: a new line", 19)]
    save("grid-print-rows.svg", "The code that prints a grid. print(g[r][c], end=\" \") runs inside the inner loop and keeps the values on one line with spaces. print() lines up with the inner loop, so it runs after each row and starts a new line. The output is 1 2 3, then 4 5 6 on the next line", b, h=460)

    # 8 / 10 Step counter grid helpers
    steps = [[4, 6, 5, 7, 3], [5, 2, 6, 4, 5], [7, 5, 8, 6, 4]]
    names = ["Zoe", "Raj", "Mia"]
    nw, cw, ch, x0 = 84, 70, 52, 50

    def step_grid(y0, fills=None):
        out = [text(x0 + nw + c * cw + cw / 2, y0 - 12, f"Day {c + 1}", 17, bold=True, fill=LINE) for c in range(5)]
        for r in range(3):
            out += [box(x0, y0 + r * ch, nw, ch, GREY, rx=4, sw=2), text(x0 + nw / 2, y0 + r * ch + ch / 2 + 8, names[r], 21, bold=True)]
        out += grid_cells(x0 + nw, y0, steps, cw, ch, fills, size=22)
        return out

    # 8 Row totals
    y0 = 90
    b = [text(320, 38, "Row totals: add along each row", 27, bold=True)]
    b += step_grid(y0, {(r, c): BLUE for r in range(3) for c in range(5)})
    tx = x0 + nw + 5 * cw
    for r in range(3):
        cy = y0 + r * ch + ch / 2
        b += [arrow(f"M{tx + 4} {cy}H{tx + 40}", color=A), box(tx + 44, y0 + r * ch + 4, 80, ch - 8, AMBER, rx=6), text(tx + 84, cy + 8, str(sum(steps[r])), 22, bold=True)]
    b += [text(tx + 84, y0 - 12, "Total", 17, bold=True, fill=A)]
    b += [box(20, 280, 600, 60, GREY), text(320, 318, "total = total + x", 23, mono=True, bold=True)]
    b += [text(320, 384, "One total for each friend: Zoe 25, Raj 22, Mia 30", 20, bold=True)]
    b += [text(320, 420, "The numbers are thousands of steps", 18, fill=LINE)]
    save("grid-row-totals.svg", "The step counter grid: Zoe 4, 6, 5, 7, 3; Raj 5, 2, 6, 4, 5; Mia 7, 5, 8, 6, 4. An arrow runs along each row to its total at the end: Zoe 25, Raj 22, Mia 30", b, h=450)

    # 9 Where total = 0 goes
    good = ["for r in range(3):", "    total = 0", "    for x in steps[r]:", "        total = total + x", "    print(names[r], total)"]
    bad = ["total = 0", "for r in range(3):", "    for x in steps[r]:", "        total = total + x", "    print(names[r], total)"]
    b = [text(320, 38, "Where does total = 0 go?", 28, bold=True)]
    b += [text(165, 82, "Inside the outer loop", 21, bold=True, fill=G), text(475, 82, "Before both loops", 21, bold=True, fill=R)]
    b += code_panel(14, 96, 302, 170, good, size=16, bands={1: "#4ade80"})
    b += code_panel(324, 96, 302, 170, bad, size=16, bands={0: "#f87171"})
    for k, (nm, gv, bv) in enumerate(zip(names, [25, 22, 30], [25, 47, 77])):
        y = 314 + k * 42
        b += [text(140, y, f"{nm} {gv}", 23, anchor="end", mono=True, bold=True), tick(170, y - 8)]
        b += [text(450, y, f"{nm} {bv}", 23, anchor="end", mono=True, bold=True), (tick(480, y - 8) if k == 0 else cross(480, y - 8))]
    b += [text(165, 448, "Each row starts at 0", 19, fill=G, bold=True), text(475, 448, "The total keeps growing", 19, fill=R, bold=True)]
    save("grid-reset-total.svg", "Where total = 0 goes. On the left, inside the outer loop: each row starts at 0, giving Zoe 25, Raj 22, Mia 30. On the right, before both loops: the total never goes back to 0 and keeps growing, giving Zoe 25, Raj 47, Mia 77", b, h=470)

    # 10 Column totals
    y0 = 90
    b = [text(320, 38, "Column totals: add down each column", 27, bold=True)]
    b += step_grid(y0, {(r, c): PURPLE for r in range(3) for c in range(5)})
    by = y0 + 3 * ch
    for c in range(5):
        cx = x0 + nw + c * cw + cw / 2
        b += [arrow(f"M{cx} {by + 4}V{by + 30}", color=A), box(cx - 30, by + 34, 60, 46, AMBER, rx=6), text(cx, by + 65, str(sum(r[c] for r in steps)), 22, bold=True)]
    b += [text(x0 + nw / 2, by + 65, "Total", 18, bold=True, fill=A)]
    b += [box(20, 340, 600, 60, GREY), text(320, 378, "total = total + row[c]", 23, mono=True, bold=True)]
    b += [text(320, 430, "The column loop goes on the outside", 20, bold=True)]
    save("grid-column-totals.svg", "The same step counter grid with an arrow down each column to a total underneath: Day 1 16, Day 2 13, Day 3 19, Day 4 17, Day 5 12. For column totals, the column loop is on the outside and the inner loop goes down the rows", b, h=450)

    # 11 Build a grid row by row
    b = [text(320, 38, "Build a grid one row at a time", 27, bold=True)]
    b += chip(20, 66, 280, 50, "row.append(\"-\")", BLUE, 22, mono=True)
    b += [text(320, 98, "four times: one row", 20, anchor="start", bold=True, fill=LINE)]
    b += grid_cells(20, 130, [["-"] * 4], 70, 50, {(0, c): BLUE for c in range(4)}, size=24, mono=True)
    b += [arrow("M310 155H360")]
    b += chip(370, 130, 250, 50, "board.append(row)", GREEN, 20, mono=True)
    b += [text(20, 236, "After three times round the outer loop:", 21, anchor="start", bold=True)]
    b += [text(30 + 4 * 70 + 16, 260 + k * 50 + 32, f"row {k}", 20, anchor="start", bold=True, fill=G) for k in range(3)]
    b += grid_cells(30, 260, [["-"] * 4 for _ in range(3)], 70, 50, {(2, c): GREEN for c in range(4)}, size=24, mono=True)
    b += [box(420, 270, 200, 120, GREY), text(520, 312, "board holds", 20, bold=True), text(520, 344, "3 rows of", 20, bold=True), text(520, 376, "4 dashes", 20, bold=True)]
    b += [text(320, 446, "row = [] is inside the outer loop, so each row is new", 19, fill=LINE)]
    save("grid-build.svg", "Building a grid row by row. The inner loop appends a dash four times to make one row. The outer loop then appends that row to board. After three times round the outer loop, board holds 3 rows of 4 dashes", b, h=470)

    # 12 Search a grid
    cw, ch, x0, y0 = 130, 62, 125, 70
    f = {(r, c): GREY for r in range(3) for c in range(3)}
    f[(2, 1)] = GREEN
    b = [text(320, 38, "Search the grid for Hal", 28, bold=True)]
    b += grid_cells(x0, y0, seats, cw, ch, f, size=22)
    for k in range(9):
        r, c = divmod(k, 3)
        b += [text(x0 + c * cw + 14, y0 + r * ch + 20, str(k + 1), 15, anchor="start", bold=True, fill=LINE)]
    b += [tick(x0 + cw * 1.5 + 44, y0 + 2.5 * ch, 12)]
    b += [text(320, 286, "The loops check the cells in order, row by row.", 19, fill=LINE)]
    b += [box(20, 306, 600, 60, GREEN), text(320, 344, "found = True   row = 2   col = 1", 22, mono=True, bold=True)]
    b += [box(20, 380, 600, 60, GREY), text(320, 418, "People count from 1: Row 3, Seat 2", 22, bold=True)]
    save("grid-search.svg", "Searching the seating plan for Hal. The loops check the cells in order, row by row: Ava, Ben, Cal, Dev, Eli, Fay, Gus, then Hal. At Hal, found becomes True and the program saves row = 2 and col = 1. People count from 1, so it shows Row 3, Seat 2", b, h=470)

    # 13 Save the position
    cw, ch, x0, y0 = 110, 76, 50, 90
    b = [text(320, 38, "Save the position when you find it", 27, bold=True)]
    b += grid_cells(x0, y0, [[4, 7], [5, 2]], cw, ch, {(0, 1): GREEN, (1, 1): AMBER}, size=28)
    b += [arrow(f"M{x0 + 2 * cw + 6} {y0 + ch / 2}H{x0 + 2 * cw + 50}", color=G)]
    b += [box(320, y0 + 4, 300, ch - 8, GREEN), text(470, y0 + 34, "found the 7: saved", 19, bold=True), text(470, y0 + 60, "row = 0   col = 1", 19, mono=True, bold=True)]
    b += [arrow(f"M{x0 + 2 * cw + 6} {y0 + 1.5 * ch}H{x0 + 2 * cw + 50}", color=A)]
    b += [box(320, y0 + ch + 4, 300, ch - 8, AMBER), text(470, y0 + ch + 34, "the loops end here", 19, bold=True), text(470, y0 + ch + 60, "r = 1   c = 1", 19, mono=True, bold=True)]
    b += [box(20, 290, 600, 110, GREY), text(320, 330, "After the loops, r and c are the last cell,", 21, bold=True), text(320, 366, "not the match. Copy them when you find it.", 21, bold=True)]
    save("grid-save-position.svg", "A grid holding 4, 7 in row 0 and 5, 2 in row 1. The 7 is found at row 0, column 1, and the program saves row = 0 and col = 1. The loops keep going to the last cell, so after the loops r = 1 and c = 1, which is the 2, not the 7", b, h=450)

    # 14 Trace a nested loop
    b = [text(320, 38, "A trace table for nested loops", 27, bold=True)]
    b += [text(110, 86, "g", 22, mono=True, bold=True)]
    b += grid_cells(40, 100, [[2, 4], [1, 3]], 70, 60, size=26)
    b += mini_table(240, 70, ["r", "c", "total", "OUTPUT"], [["", "", "0", ""], ["0", "0", "2", ""], ["", "1", "6", ""], ["1", "0", "7", ""], ["", "1", "10", ""], ["", "", "", "10"]], [70, 70, 100, 130], rh=40, size=20, hi_rows={1, 3})
    b += [box(20, 362, 600, 44, PURPLE), text(320, 391, "c, the inner variable, changes on every row", 20, bold=True)]
    b += [box(20, 414, 600, 44, BLUE), text(320, 443, "r, the outer variable, changes when a row ends", 20, bold=True)]
    save("trace-nested.svg", "A trace table for adding up a 2 by 2 grid holding 2, 4 in row 0 and 1, 3 in row 1. Columns r, c, total and OUTPUT. Rows: total 0; r 0, c 0, total 2; c 1, total 6; r 1, c 0, total 7; c 1, total 10; output 10. The inner variable c changes on every row; the outer variable r changes only when a row of the grid ends", b, h=470)

    # 15 The 8 winning lines
    s3, bx = 50, [40, 245, 450]
    b = [text(320, 38, "8 ways to win", 28, bold=True)]
    for k, gx in enumerate(bx):
        b += grid_cells(gx, 80, [[""] * 3 for _ in range(3)], s3, s3)
    for i in range(3):
        y = 80 + i * s3 + s3 / 2
        b += [f'<path d="M{bx[0] + 10} {y}H{bx[0] + 140}" stroke="{BLUE[1]}" stroke-width="7" stroke-linecap="round"/>']
        x = bx[1] + i * s3 + s3 / 2
        b += [f'<path d="M{x} 90V220" stroke="{P}" stroke-width="7" stroke-linecap="round"/>']
    b += [f'<path d="M{bx[2] + 12} 92L{bx[2] + 138} 218" stroke="{G}" stroke-width="7" stroke-linecap="round"/>',
          f'<path d="M{bx[2] + 138} 92L{bx[2] + 12} 218" stroke="{A}" stroke-width="7" stroke-linecap="round"/>']
    for gx, title, code1, code2, col in [(bx[0], "3 rows", "b[i][0]", "to b[i][2]", BLUE[1]), (bx[1], "3 columns", "b[0][i]", "to b[2][i]", P), (bx[2], "2 diagonals", "b[i][i]", "b[i][2 - i]", G)]:
        b += [text(gx + 75, 266, title, 22, bold=True, fill=col), text(gx + 75, 302, code1, 20, mono=True, bold=True), text(gx + 75, 332, code2, 20, mono=True, bold=True)]
    b += [box(20, 364, 600, 64, GREY), text(320, 404, "Count the player's marks on a line: 3 is a win", 21, bold=True)]
    save("ttt-win-lines.svg", "Three noughts and crosses boards showing the 8 winning lines. The first board shows the 3 rows, b[i][0] to b[i][2]. The second shows the 3 columns, b[0][i] to b[2][i]. The third shows the 2 diagonals: b[i][i] from top left to bottom right, and b[i][2 - i] from top right to bottom left", b, h=450)

    # 16 Project plan
    b = [text(320, 38, "Plan: noughts and crosses", 28, bold=True)]
    b += [box(190, 62, 260, 56, BLUE), text(320, 98, "The game", 24, bold=True)]
    parts = [("Show", ["print each", "row of the", "board"], GREY), ("Move", ["ask row and", "column; on the", "board and free?"], AMBER),
             ("Win?", ["3 rows,", "3 columns,", "2 diagonals"], GREEN), ("End", ["a win, or a", "draw after", "9 moves"], PURPLE)]
    for k, (title, lines, col) in enumerate(parts):
        x = 15 + k * 155
        b += [arrow(f"M320 120L{x + 72} 166")]
        b += [box(x, 170, 145, 190, col), text(x + 72, 204, title, 22, bold=True)]
        b += [text(x + 72, 244 + n * 30, line, 17) for n, line in enumerate(lines)]
    b += [text(320, 400, "board is a 3 by 3 2D array of \"-\", \"X\" and \"O\"", 19, bold=True)]
    b += [text(320, 436, "Build and test one part at a time", 19, fill=LINE)]
    save("ttt-plan.svg", "A structure diagram for noughts and crosses. The game splits into four parts: show the board (print each row), take a move (ask for a row and column, check it is on the board and free), check for a win (3 rows, 3 columns, 2 diagonals) and end the game (a win, or a draw after 9 moves). The board is a 3 by 3 2D array", b, h=470)


if __name__ == "__main__":
    diagrams()
    more_diagrams()
    flowchart_car_park()
    string_diagrams_1()
    string_diagrams_2()
    string_diagrams_3()
    string_diagrams_4()
    string_diagrams_5()
    string_diagrams_6()
    check_diagrams_1()
    check_diagrams_2()
    check_diagrams_3()
    proc_diagrams()
    array_diagrams()
    search_sort_diagrams()
    grid_diagrams()
    print("drew", len(list(OUT.glob("*.svg"))), "diagrams in", OUT)
