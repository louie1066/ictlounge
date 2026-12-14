"""Draws the SVG diagrams for Python Course 2 (Section 1, then Section 2 Working with Strings) into images/python-course-2/.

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
    print("drew", len(list(OUT.glob("*.svg"))), "diagrams in", OUT)
