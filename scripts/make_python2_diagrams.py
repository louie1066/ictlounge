"""Draws the SVG diagrams for Python Course 2, Section 1 into images/python-course-2/.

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


if __name__ == "__main__":
    diagrams()
    more_diagrams()
    flowchart_car_park()
    print("drew", len(list(OUT.glob("*.svg"))), "diagrams in", OUT)
