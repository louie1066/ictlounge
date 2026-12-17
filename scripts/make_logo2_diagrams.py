"""Draws the SVG diagrams for Logo Course 2 "Think Like a Programmer with Logo" into images/logo-course-2/.

Run:  python3 scripts/make_logo2_diagrams.py            (all sections)
      python3 scripts/make_logo2_diagrams.py section_1  (one section)
Same look as the Course 1 diagrams (scripts/make_logo_diagrams.py, whose helpers this file uses): white background, Arial text,
thick lines, a 640 x 480 view box and text 20px or larger. Every diagram gets a <title>; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_logo_diagrams import (svg, text, box, arrow, line, code_panel, turtle, paper, INK, LINE, BLUE, GREEN, AMBER, RED,  # noqa: E402
                                PURPLE, GREY, C_KW, C_NUM, C_TEXT, C_COM)

OUT = Path(__file__).resolve().parent.parent / "images" / "logo-course-2"
OUT.mkdir(parents=True, exist_ok=True)
ORANGE = ("#ffedd5", "#c2410c")


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def path(points, color=INK, width=5, close=False):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points) + (" Z" if close else "")
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def rect_path(x, y, w, h, color=INK, width=4, fill="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{color}" stroke-width="{width}"/>'


def lines_of(x, y, rows, size=20, gap=None, anchor="start", fill=INK, bold=False, mono=False):
    gap = gap or size * 1.45
    return [text(x, y + i * gap, r, size=size, anchor=anchor, fill=fill, bold=bold, mono=mono) for i, r in enumerate(rows)]


def term(x, y, w, h, label, col=BLUE, size=22):   # a rounded flowchart START/STOP
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>',
            text(x + w / 2, y + h / 2 + size * 0.36, label, size=size, bold=True, fill=col[1])]


def proc_box(x, y, w, h, label, col=GREEN, size=21, mono=False):
    return [box(x, y, w, h, col, rx=4), text(x + w / 2, y + h / 2 + size * 0.36, label, size=size, mono=mono, bold=not mono)]


def diamond(cx, cy, w, h, label, col=AMBER, size=21):
    pts = f"{cx},{cy - h / 2} {cx + w / 2},{cy} {cx},{cy + h / 2} {cx - w / 2},{cy}"
    return [f'<polygon points="{pts}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>',
            text(cx, cy + size * 0.36, label, size=size, bold=True, fill=col[1])]


def para(x, y, w, h, label, col=PURPLE, size=21, slant=18):
    pts = f"{x + slant},{y} {x + w},{y} {x + w - slant},{y + h} {x},{y + h}"
    return [f'<polygon points="{pts}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>',
            text(x + w / 2, y + h / 2 + size * 0.36, label, size=size, bold=True, fill=col[1])]


def mini_robot(cx, cy, s, col=INK, w=3, parts=("head", "body", "arms", "legs")):
    """The Section 1 robot (body 100 x 120, head 60, arms 20 x 70, legs 30 x 70), centred at (cx, cy), s pixels per step."""
    out = []
    def r(x, y, wd, ht):   # Logo coordinates (y up) of the bottom-left corner
        out.append(rect_path(cx + x * s, cy - (y + ht) * s, wd * s, ht * s, col, w))
    if "body" in parts:
        r(-50, -80, 100, 120)
    if "head" in parts:
        r(-30, 40, 60, 60)
    if "arms" in parts:
        r(-70, -40, 20, 70)
        r(50, -40, 20, 70)
    if "legs" in parts:
        r(-40, -150, 30, 70)
        r(10, -150, 30, 70)
    return out


def section_1():
    # 1. An algorithm in English and the same algorithm in Logo, and what it draws
    write("logo2-algorithm-vs-code.svg", svg("An algorithm written as steps in English, the same algorithm written as Logo code, and the square it draws", [
        text(320, 40, "One algorithm, written two ways", size=28, bold=True),
        box(24, 66, 290, 214, BLUE),
        text(169, 100, "Algorithm (English)", size=22, bold=True, fill=BLUE[1]),
        *lines_of(42, 140, ["1. Forward 100 steps.", "2. Turn right 90.", "3. Do steps 1 and 2", "    four times in all."], size=21),
        text(476, 100, "Code (Logo)", size=22, bold=True, fill=GREEN[1]),
        *code_panel(336, 116, 280, 130, ["REPEAT 4 [", "  FD 100 RT 90", "]"], size=22),
        arrow("M316 180H332"),
        paper(232, 300, 176, 160),
        path([(265, 440), (265, 330), (375, 330), (375, 440)], width=5, close=True),
        turtle(265, 440, 0, s=1.4),
        text(120, 386, "It draws:", size=22, bold=True, fill=LINE),
        text(526, 386, "a square", size=22, bold=True, fill=LINE),
    ]))

    # 2. Same steps, different order
    write("logo2-order-matters.svg", svg("The same three steps in two different orders make two different drawings, an L shape and one long line", [
        text(320, 40, "Same steps, different order", size=28, bold=True),
        text(160, 84, "Order A", size=24, bold=True, fill=BLUE[1]),
        *code_panel(60, 100, 200, 120, ["FD 100", "RT 90", "FD 60"], size=22),
        paper(40, 240, 240, 200),
        path([(110, 420), (110, 270), (200, 270)], width=6),
        turtle(200, 270, 90, s=1.4),
        text(480, 84, "Order B", size=24, bold=True, fill=PURPLE[1]),
        *code_panel(380, 100, 200, 120, ["RT 90", "FD 100", "FD 60"], size=22),
        paper(360, 240, 240, 200),
        path([(390, 400), (570, 400)], width=6),
        turtle(570, 400, 90, s=1.4),
        text(320, 470, "The order of the steps is part of the algorithm.", size=21, fill=LINE),
    ]))

    # 3. English steps, pseudocode and Logo for a triangle
    write("logo2-three-ways.svg", svg("A triangle algorithm written three ways: as steps in English, in Cambridge pseudocode and in Logo", [
        text(320, 40, "Three ways to write one algorithm", size=28, bold=True),
        box(16, 66, 176, 250, BLUE),
        text(104, 98, "English", size=22, bold=True, fill=BLUE[1]),
        *lines_of(28, 136, ["Do this 3 times:", " go forward 100,", " turn right 120."], size=19),
        box(200, 66, 240, 250, AMBER),
        text(320, 98, "Pseudocode", size=22, bold=True, fill=AMBER[1]),
        *lines_of(210, 136, ["FOR S ← 1 TO 3", "  CALL Forward(100)", "  CALL Right(120)", "NEXT S"], size=18, mono=True),
        box(448, 66, 176, 250, GREEN),
        text(536, 98, "Logo", size=22, bold=True, fill=GREEN[1]),
        *code_panel(458, 114, 156, 112, ["REPEAT 3 [", " FD 100", " RT 120]"], size=19),
        text(104, 360, "for people", size=21, bold=True, fill=BLUE[1]),
        text(320, 360, "for planning", size=21, bold=True, fill=AMBER[1]),
        text(536, 360, "for the turtle", size=21, bold=True, fill=GREEN[1]),
        text(320, 420, "All three say the same steps in the same order.", size=21),
        text(320, 452, "Only the Logo can run.", size=21, fill=LINE),
    ]))

    # 4. Decomposition: a robot broken into parts
    parts = []
    for i, (name, p) in enumerate((("HEAD", "head"), ("BODY", "body"), ("ARMS", "arms"), ("LEGS", "legs"))):
        x = 24 + i * 152
        parts += [box(x, 300, 136, 160, GREY), text(x + 68, 332, name, size=22, bold=True, mono=True),
                  *mini_robot(x + 68, 392, 0.42, col=BLUE[1], w=3, parts=(p,)), path([(320, 230), (x + 68, 300)], color=LINE, width=3)]
    write("logo2-decomposition-tree.svg", svg("Decomposition: the ROBOT picture is broken into four smaller parts, HEAD, BODY, ARMS and LEGS", [
        text(320, 40, "Decomposition: break it into parts", size=28, bold=True),
        box(220, 62, 200, 168, AMBER),
        text(320, 92, "ROBOT", size=24, bold=True, mono=True, fill=AMBER[1]),
        *mini_robot(320, 172, 0.4, col=INK, w=3),
        *parts,
    ]))

    # 5. Each part becomes a procedure, and the main procedure uses them in order
    write("logo2-parts-to-procedures.svg", svg("Each part of the house becomes a procedure: WALLS draws a square, ROOF draws a triangle, and HOUSE runs WALLS then ROOF", [
        text(320, 40, "Each part becomes a procedure", size=28, bold=True),
        text(110, 84, "WALLS", size=24, bold=True, mono=True, fill=BLUE[1]),
        paper(30, 100, 160, 140),
        path([(70, 220), (70, 140), (150, 140), (150, 220)], color=BLUE[1], width=5, close=True),
        text(110, 290, "+", size=40, bold=True),
        text(110, 336, "ROOF", size=24, bold=True, mono=True, fill=PURPLE[1]),
        paper(30, 352, 160, 110),
        path([(70, 440), (110, 371), (150, 440)], color=PURPLE[1], width=5, close=True),
        arrow("M200 290H236"),
        text(430, 84, "HOUSE", size=24, bold=True, mono=True, fill=GREEN[1]),
        *code_panel(250, 100, 360, 170, [[("TO ", C_KW), ("HOUSE", C_TEXT)], [("  WALLS", C_TEXT)], [("  ROOF", C_TEXT)], [("END", C_KW)]], size=22),
        paper(340, 290, 180, 172),
        path([(390, 450), (390, 370), (470, 370), (470, 450)], color=BLUE[1], width=5, close=True),
        path([(390, 370), (430, 301), (470, 370)], color=PURPLE[1], width=5),
        text(542, 330, "the", size=20, anchor="start", fill=LINE),
        text(542, 356, "main", size=20, anchor="start", fill=LINE),
        text(542, 382, "part", size=20, anchor="start", fill=LINE),
    ]))

    # 6. Flowchart symbols
    write("logo2-flowchart-symbols.svg", svg("The flowchart symbols: a rounded box for start and stop, a rectangle for a process, a slanted box for input or output, a diamond for a decision, and arrows for the flow", [
        text(320, 40, "Flowchart symbols", size=28, bold=True),
        *term(40, 70, 220, 56, "START", col=BLUE),
        text(380, 106, "Start or stop (terminator)", size=21, anchor="start"),
        *proc_box(40, 150, 220, 60, "FD 100", col=GREEN, mono=True),
        text(380, 188, "Process: do something", size=21, anchor="start"),
        *para(40, 234, 220, 60, "PRINT XCOR", col=PURPLE),
        text(380, 272, "Input or output", size=21, anchor="start"),
        *diamond(150, 352, 220, 96, "Size > 50?", col=AMBER),
        text(380, 344, "Decision: a question", size=21, anchor="start"),
        text(380, 372, "with two ways out", size=21, anchor="start"),
        arrow("M110 444H190", width=4),
        text(380, 452, "Flow line: what comes next", size=21, anchor="start"),
        line(290, 98, 370, 98, color="#cbd5e1", width=2), line(290, 180, 370, 180, color="#cbd5e1", width=2),
        line(290, 264, 370, 264, color="#cbd5e1", width=2), line(290, 352, 370, 352, color="#cbd5e1", width=2),
        line(290, 444, 370, 444, color="#cbd5e1", width=2),
    ]))

    # 7. A flowchart for a square, with a counter and a decision
    write("logo2-flowchart-square.svg", svg("A flowchart that draws a square: start, set Count to 0, forward 100 and right 90, add 1 to Count, then ask Count = 4? No goes back to the forward step, Yes goes to stop", [
        *term(150, 10, 170, 46, "START", col=BLUE, size=21),
        arrow("M235 56V74"),
        *proc_box(140, 78, 190, 48, "Count ← 0", col=GREEN),
        arrow("M235 126V144"),
        *proc_box(140, 148, 190, 48, "FD 100  RT 90", col=GREEN, mono=True, size=20),
        arrow("M235 196V214"),
        *proc_box(120, 218, 230, 48, "Count ← Count + 1", col=GREEN),
        arrow("M235 266V284"),
        *diamond(235, 336, 220, 100, "Count = 4?", col=AMBER),
        text(108, 326, "No", size=21, bold=True, fill=RED[1]),
        arrow("M125 336H70V172H136", color=RED[1], marker="r"),
        arrow("M235 386V414", color=GREEN[1], marker="g"),
        text(252, 408, "Yes", size=21, bold=True, fill=GREEN[1], anchor="start"),
        *term(150, 418, 170, 46, "STOP", col=BLUE, size=21),
        paper(410, 120, 200, 200),
        path([(460, 290), (460, 170), (580, 170), (580, 290)], width=5, close=True),
        turtle(460, 290, 0, s=1.3),
        text(510, 352, "It draws a square:", size=21, bold=True, fill=LINE),
        text(510, 380, "4 sides, then stop.", size=21, fill=LINE),
    ]))

    # 8. A decision in a flowchart and in Logo
    write("logo2-flowchart-decision.svg", svg("A decision: if Size is more than 50 the pen turns red, otherwise blue, and then the turtle goes forward Size. In Logo this is IFELSE", [
        text(320, 36, "A decision has two ways out", size=28, bold=True),
        *proc_box(30, 60, 200, 48, "Size ← 80", col=GREEN),
        arrow("M130 108V124"),
        *diamond(130, 180, 220, 100, "Size > 50?", col=AMBER),
        arrow("M130 230V272", color=GREEN[1], marker="g"),
        text(146, 262, "Yes", size=21, bold=True, fill=GREEN[1], anchor="start"),
        *proc_box(30, 276, 200, 48, "Pen red", col=RED),
        arrow("M240 180H310V276", color=RED[1], marker="r"),
        text(258, 168, "No", size=21, bold=True, fill=RED[1], anchor="start"),
        *proc_box(236, 280, 150, 48, "Pen blue", col=BLUE),
        arrow("M130 324V360H200V384"),
        arrow("M311 328V360H240V384"),
        *proc_box(120, 388, 200, 48, "FD Size", col=GREEN, mono=True),
        text(510, 78, "In Logo", size=22, bold=True, fill=GREEN[1]),
        *code_panel(404, 96, 220, 200, [[("MAKE ", C_KW), ('"size ', C_TEXT), ("80", C_NUM)],
                                        [("IFELSE ", C_KW), (":size > ", C_TEXT), ("50", C_NUM)],
                                        [("  [", C_TEXT), ("SETPC ", C_KW), ("red", C_TEXT), ("]", C_TEXT)],
                                        [("  [", C_TEXT), ("SETPC ", C_KW), ("blue", C_TEXT), ("]", C_TEXT)],
                                        [("FD ", C_KW), (":size", C_TEXT)]], size=19),
        text(514, 340, "80 is more than 50,", size=20, fill=LINE),
        text(514, 368, "so the line is red.", size=20, fill=LINE),
        line(480, 440, 600, 440, color="#ff0000", width=7),
    ]))

    # 9. A trace table
    rows = [("start", "0", "0", "0"), ("1", "0", "100", "0"), ("2", "0", "100", "90"), ("3", "50", "100", "90"), ("4", "50", "100", "0")]
    table = []
    cols = [298, 385, 465, 552]
    table.append(f'<rect x="250" y="70" width="368" height="46" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="2"/>')
    for x, h in zip(cols, ("Line", "x", "y", "heading")):
        table.append(text(x, 101, h, size=21, bold=True, fill=BLUE[1]))
    for r, row in enumerate(rows):
        y = 116 + r * 50
        table.append(f'<rect x="250" y="{y}" width="368" height="50" fill="{"#ffffff" if r % 2 else GREY[0]}" stroke="#94a3b8" stroke-width="2"/>')
        for x, v in zip(cols, row):
            table.append(text(x, y + 33, v, size=21, mono=True, bold=(r == len(rows) - 1)))
    for x in (346, 425, 505):
        table.append(line(x, 70, x, 366, color="#94a3b8", width=2))
    write("logo2-trace-table.svg", svg("A trace table for FD 100, RT 90, FD 50, LT 90. It starts at x 0, y 0, heading 0, and records x, y and heading after each line. At the end x is 50, y is 100 and the heading is 0", [
        text(320, 40, "A trace table", size=28, bold=True),
        text(120, 92, "The code", size=22, bold=True, fill=GREEN[1]),
        *code_panel(24, 108, 210, 190, [[("1 ", C_COM), ("FD ", C_KW), ("100", C_NUM)], [("2 ", C_COM), ("RT ", C_KW), ("90", C_NUM)],
                                        [("3 ", C_COM), ("FD ", C_KW), ("50", C_NUM)], [("4 ", C_COM), ("LT ", C_KW), ("90", C_NUM)]], size=24),
        *table,
        text(320, 412, "Work it out on paper, one line at a time.", size=22),
        text(320, 446, "This is called a dry run.", size=22, bold=True, fill=AMBER[1]),
    ]))

    # 10. PRINT and the Output panel
    write("logo2-output-panel.svg", svg("PRINT shows a value in the Output panel under the drawing. After FD 100, RT 90 and FD 50, PRINT XCOR shows 50, PRINT YCOR shows 100 and PRINT HEADING shows 90", [
        text(320, 40, "PRINT shows a value in the Output panel", size=26, bold=True),
        *code_panel(24, 70, 260, 230, [[("FD ", C_KW), ("100", C_NUM)], [("RT ", C_KW), ("90", C_NUM)], [("FD ", C_KW), ("50", C_NUM)],
                                       [("PRINT ", C_KW), ("XCOR", C_KW)], [("PRINT ", C_KW), ("YCOR", C_KW)], [("PRINT ", C_KW), ("HEADING", C_KW)]], size=22),
        paper(340, 70, 270, 160),
        path([(400, 210), (400, 110), (450, 110)], width=5),
        turtle(450, 110, 90, s=1.3),
        text(475, 262, "Output", size=22, bold=True, anchor="middle"),
        f'<rect x="340" y="274" width="270" height="130" rx="6" fill="#0b1220" stroke="#94a3b8" stroke-width="3"/>',
        *lines_of(360, 306, ["50", "100", "90"], size=24, mono=True, fill=C_TEXT, gap=34),
        arrow("M288 198C316 198 316 300 334 300"),
        text(320, 446, "x is 50, y is 100, and the turtle faces right (90).", size=21, fill=LINE),
    ]))

    # 11. Syntax errors and logic errors
    write("logo2-error-types.svg", svg("Two kinds of error. A syntax error, like FD100 with no space, breaks the rules of Logo, so the program does not run and the yellow Fix this box explains it. A logic error, like RT 60 in a triangle, runs but draws the wrong thing", [
        text(320, 40, "Two kinds of error", size=28, bold=True),
        box(16, 62, 296, 404, RED),
        text(164, 96, "Syntax error", size=24, bold=True, fill=RED[1]),
        *code_panel(40, 112, 248, 56, [[("FD100", C_KW)]], size=24),
        f'<rect x="40" y="186" width="248" height="112" rx="6" fill="#fef9c3" stroke="#ca8a04" stroke-width="3"/>',
        *lines_of(54, 216, ["Fix this", "Put a space between", "FD and 100."], size=20, gap=28),
        *lines_of(164, 340, ["It breaks the rules", "of Logo, so it", "does not run."], size=21, anchor="middle", gap=30),
        box(328, 62, 296, 404, AMBER),
        text(476, 96, "Logic error", size=24, bold=True, fill=AMBER[1]),
        *code_panel(352, 112, 248, 84, [[("REPEAT ", C_KW), ("3 ", C_NUM), ("[", C_TEXT)], [("  FD ", C_KW), ("60 ", C_NUM), ("RT ", C_KW), ("60", C_NUM), ("]", C_TEXT)]], size=21),
        paper(380, 206, 192, 112),
        f'<path d="M430 300L466 238L502 300Z" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="7 6"/>',
        path([(430, 300), (430, 246), (477, 219), (524, 246)], width=5),
        *lines_of(476, 340, ["It runs, but it draws", "the wrong thing:", "RT 60 should be RT 120."], size=21, anchor="middle", gap=30),
    ]))

    # 12. Debugging cycle
    steps = [("1. Run it", 320, 110, GREEN), ("2. Spot it", 530, 250, AMBER), ("3. Find the line", 320, 390, PURPLE), ("4. Fix one thing", 110, 250, BLUE)]
    parts = []
    for label, cx, cy, col in steps:
        parts += [box(cx - 96, cy - 36, 192, 72, col), text(cx, cy + 8, label, size=21, bold=True, fill=col[1])]
    write("logo2-debug-cycle.svg", svg("Debugging is a cycle: 1 run it, 2 spot what is wrong, 3 find the line, using the Fix this box, a trace table or PRINT, 4 change one thing, then run it again", [
        text(320, 40, "How to debug", size=28, bold=True),
        *parts,
        arrow("M420 116C480 136 530 170 530 208"),
        arrow("M530 292C530 340 480 372 420 384"),
        arrow("M220 384C160 372 110 340 110 292"),
        arrow("M110 208C110 170 160 136 220 116"),
        *lines_of(320, 220, ["Use Fix this,", "a trace table", "or PRINT to", "find the line."], size=20, anchor="middle", fill=LINE, gap=27),
        text(320, 466, "Then run it again. Repeat until it works.", size=21, bold=True),
    ]))

    # 13. The robot plan for the project
    s = 1.3
    cx, cy = 290, 262

    def lab(x, y, label, col, anchor="end"):
        return text(cx + x * s, cy - y * s, label, size=20, bold=True, fill=col, mono=True, anchor=anchor)
    write("logo2-robot-plan.svg", svg("The robot plan. BODY is 100 wide and 120 tall with its bottom-left corner at -50 -80. HEAD is 60 by 60 at -30 40. The arms are 20 by 70 at -70 -40 and 50 -40. The legs are 30 by 70 at -40 -150 and 10 -150", [
        text(320, 40, "The robot plan", size=28, bold=True),
        f'<path d="M{cx} 70V470M60 {cy}H470" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="6 6"/>',
        *mini_robot(cx, cy, s, col=INK, w=4),
        f'<circle cx="{cx - 50 * s}" cy="{cy + 80 * s}" r="6" fill="{RED[1]}"/>', lab(-58, -86, "-50 -80", RED[1]),
        f'<circle cx="{cx - 30 * s}" cy="{cy - 40 * s}" r="6" fill="{RED[1]}"/>', lab(-38, 44, "-30 40", RED[1]),
        f'<circle cx="{cx - 70 * s}" cy="{cy + 40 * s}" r="6" fill="{RED[1]}"/>', lab(-78, -46, "-70 -40", RED[1]),
        f'<circle cx="{cx + 50 * s}" cy="{cy + 40 * s}" r="6" fill="{RED[1]}"/>', lab(76, -46, "50 -40", RED[1], anchor="start"),
        f'<circle cx="{cx - 40 * s}" cy="{cy + 150 * s}" r="6" fill="{RED[1]}"/>', lab(-48, -146, "-40 -150", RED[1]),
        f'<circle cx="{cx + 10 * s}" cy="{cy + 150 * s}" r="6" fill="{RED[1]}"/>', lab(46, -146, "10 -150", RED[1], anchor="start"),
        text(cx, cy - 70 * s, "HEAD", size=20, bold=True, fill=BLUE[1]),
        text(cx, cy + 10 * s, "BODY", size=20, bold=True, fill=BLUE[1]),
        text(520, 120, "Each red dot is where", size=20, fill=LINE),
        text(520, 146, "a part starts drawing.", size=20, fill=LINE),
        text(520, 186, "Every part is", size=20, fill=LINE),
        text(520, 212, "a RECT :w :h", size=20, fill=LINE, mono=True),
        text(520, 238, "(width, height).", size=20, fill=LINE),
    ]))


def out_panel(x, y, w, h, rows, size=22, title="Output", indent=14):
    """The Output panel: a light box with a small title and the printed lines, one per row."""
    o = [box(x, y, w, h, GREY, rx=8), text(x + 12, y + 24, title, size=20, anchor="start", fill=LINE, bold=True)]
    o += [text(x + indent, y + 28 + size * 1.35 * (i + 1), r, size=size, anchor="start", mono=True) for i, r in enumerate(rows)]
    return o


def tick(cx, cy, col=GREEN[1]):
    return (f'<circle cx="{cx}" cy="{cy}" r="17" fill="{GREEN[0]}" stroke="{col}" stroke-width="3"/>'
            f'<path d="M{cx - 8} {cy} L{cx - 2} {cy + 7} L{cx + 9} {cy - 8}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')


def section_2():
    # 1. Text or a sum
    def row(y, code, shown, note, col):
        return [*code_panel(20, y, 316, 56, [code], size=21), arrow(f"M342 {y + 28}H378"),
                box(384, y, 236, 56, col, rx=10), text(502, y + 36, shown, size=22, mono=True, bold=True, fill=col[1]),
                text(502, y + 86, note, size=20, fill=LINE)]
    write("logo2-text-or-sum.svg", svg("PRINT with square brackets shows text, and PRINT with a sum shows the answer", [
        text(320, 40, "Text or a sum?", size=28, bold=True),
        *row(70, "PRINT [Hello, turtle!]", "Hello, turtle!", "text: shown as typed", BLUE),
        *row(190, "PRINT 2 + 3", "5", "a sum: Logo works it out", GREEN),
        *row(310, "PRINT [2 + 3]", "2 + 3", "text: shown as typed", BLUE),
        text(320, 450, "[ ] means text. No brackets means work it out.", size=22, bold=True, fill=INK),
    ]))

    # 2. SE joins a label and a value
    def band(y, code, label, value, sub, shown):
        return [*code_panel(20, y, 600, 48, [code], size=22),
                box(20, y + 70, 140, 64, BLUE, rx=10), text(90, y + 110, label, size=22, bold=True, fill=BLUE[1]),
                text(178, y + 112, "+", size=32, bold=True),
                box(196, y + 70, 180, 64, AMBER, rx=10), text(286, y + 98, value, size=21, mono=True, bold=True, fill=AMBER[1]), text(286, y + 124, sub, size=20, fill=AMBER[1]),
                arrow(f"M380 {y + 102}H404"),
                box(408, y + 70, 212, 64, GREEN, rx=10), text(514, y + 110, shown, size=22, mono=True, bold=True, fill=GREEN[1])]
    write("logo2-join-text.svg", svg("SE joins a label and a value into one line, and a sum in brackets is worked out before it is joined", [
        text(320, 38, "SE joins a label and a value", size=28, bold=True),
        *band(60, "PRINT SE [Side:] :side", "Side:", ":side", "is 40", "Side: 40"),
        *band(250, "PRINT SE [Perimeter:] (:side * 4)", "Perimeter:", "(:side * 4)", "worked out: 160", "Perimeter: 160"),
        text(320, 450, "Brackets make Logo work out the sum first.", size=22, bold=True),
    ]))

    # 3. TYPE, PRINT and SHOW
    def dots(x, y0, step, cols):
        return [f'<circle cx="{x}" cy="{y0 + i * step}" r="7" fill="{c}"/>' for i, c in enumerate(cols)]
    write("logo2-print-type-show.svg", svg("TYPE stays on the same line, PRINT starts a new line, and SHOW keeps the square brackets of a list", [
        text(320, 40, "TYPE, PRINT and SHOW", size=28, bold=True),
        *code_panel(34, 66, 300, 148, ["TYPE [Side: ]", "PRINT 40", "PRINT [red green]", "SHOW [red green]"], size=21),
        *dots(18, 98, 31.5, [BLUE[1], BLUE[1], GREEN[1], AMBER[1]]),
        arrow("M342 140H376"),
        *out_panel(382, 66, 238, 148, ["Side: 40", "red green", "[red green]"], indent=34),
        *dots(398, 120.5, 29.7, [BLUE[1], GREEN[1], AMBER[1]]),
        box(20, 250, 600, 62, BLUE, rx=10), text(36, 288, "TYPE stays on the line, so PRINT 40 joins it.", size=22, anchor="start", fill=BLUE[1], bold=True),
        box(20, 322, 600, 62, GREEN, rx=10), text(36, 360, "PRINT hides the brackets of a list.", size=22, anchor="start", fill=GREEN[1], bold=True),
        box(20, 394, 600, 62, AMBER, rx=10), text(36, 432, "SHOW keeps the brackets of a list.", size=22, anchor="start", fill=AMBER[1], bold=True),
    ]))

    # 4. The function machine
    write("logo2-function-machine.svg", svg("A function is a machine: the input 4 goes in, the function doubles it, and the answer 8 comes out", [
        text(320, 40, "A function is a machine", size=28, bold=True),
        text(70, 150, "input", size=22, bold=True, fill=BLUE[1]),
        box(30, 170, 80, 64, BLUE, rx=10), text(70, 214, "4", size=34, bold=True, fill=BLUE[1]),
        arrow("M114 202H196"),
        box(200, 100, 240, 204, AMBER, rx=14),
        text(320, 134, "function", size=22, bold=True, fill=AMBER[1]),
        *code_panel(214, 150, 212, 136, ["TO DOUBLE :n", "  OUTPUT", "   :n * 2", "END"], size=20, pad=10),
        arrow("M444 202H526"),
        text(570, 150, "answer", size=22, bold=True, fill=GREEN[1]),
        box(530, 170, 80, 64, GREEN, rx=10), text(570, 214, "8", size=34, bold=True, fill=GREEN[1]),
        text(320, 350, "PRINT DOUBLE 4  shows  8", size=24, mono=True, bold=True),
        text(320, 400, "A different input gives a different answer:", size=21, fill=LINE),
        text(320, 434, "PRINT DOUBLE 25  shows  50", size=24, mono=True, bold=True),
    ]))

    # 5. Command or function
    write("logo2-command-vs-function.svg", svg("A command does a job and gives nothing back. A function gives back a value, and the value goes to PRINT, MAKE or another command", [
        box(12, 20, 288, 450, BLUE), box(316, 20, 312, 450, GREEN),
        text(156, 58, "Command", size=28, bold=True, fill=BLUE[1]),
        *code_panel(40, 84, 232, 56, ["SQUARE 50"], size=24),
        *lines_of(156, 180, ["does a job:", "it draws a square"], size=22, anchor="middle", fill=INK),
        paper(86, 250, 140, 140), path([(116, 360), (116, 290), (186, 290), (186, 360), (116, 360)], width=5), turtle(116, 360, 0, s=1.2),
        text(156, 428, "gives nothing back", size=22, bold=True, fill=BLUE[1]),
        text(472, 58, "Function", size=28, bold=True, fill=GREEN[1]),
        *code_panel(344, 84, 256, 56, ["DOUBLE 4"], size=24),
        text(472, 180, "gives back  8", size=24, bold=True, fill=GREEN[1]),
        text(472, 212, "and 8 must go somewhere:", size=20, fill=LINE),
        text(332, 258, "PRINT DOUBLE 4", size=20, anchor="start", mono=True, bold=True), text(332, 282, "shows 8 in the Output panel", size=20, anchor="start", fill=LINE),
        text(332, 330, "MAKE \"n DOUBLE 4", size=20, anchor="start", mono=True, bold=True), text(332, 354, "stores 8 in :n", size=20, anchor="start", fill=LINE),
        text(332, 402, "FD DOUBLE 4", size=20, anchor="start", mono=True, bold=True), text(332, 426, "moves forward 8", size=20, anchor="start", fill=LINE),
    ]))

    # 6. Two inputs: parameters and arguments
    write("logo2-two-inputs.svg", svg("The function AREA has two parameters, :w and :h. In AREA 3 4, the first argument 3 goes into :w and the second argument 4 goes into :h", [
        text(320, 38, "Arguments fill the parameters in order", size=26, bold=True),
        text(320, 76, "Parameters: the names in the TO line", size=22, bold=True, fill=BLUE[1]),
        text(20, 134, "TO AREA", size=24, anchor="start", mono=True, bold=True),
        box(180, 94, 100, 56, BLUE, rx=10), text(230, 132, ":w", size=28, mono=True, bold=True, fill=BLUE[1]),
        box(420, 94, 100, 56, BLUE, rx=10), text(470, 132, ":h", size=28, mono=True, bold=True, fill=BLUE[1]),
        arrow("M230 262V156", color=LINE, width=4), arrow("M470 262V156", color=LINE, width=4),
        text(244, 214, "3 goes in :w", size=20, anchor="start", fill=LINE), text(484, 214, "4 goes in :h", size=20, anchor="start", fill=LINE),
        text(320, 304, "Arguments: the values you give", size=22, bold=True, fill=GREEN[1]),
        text(20, 362, "AREA", size=24, anchor="start", mono=True, bold=True),
        box(180, 322, 100, 56, GREEN, rx=10), text(230, 360, "3", size=28, mono=True, bold=True, fill=GREEN[1]),
        box(420, 322, 100, 56, GREEN, rx=10), text(470, 360, "4", size=28, mono=True, bold=True, fill=GREEN[1]),
        box(120, 410, 400, 56, AMBER, rx=10), text(320, 448, "gives back  3 * 4 = 12", size=26, bold=True, fill=AMBER[1]),
    ]))

    # 7. A function inside a command
    write("logo2-function-in-command.svg", svg("Logo works out FD DOUBLE 40 in steps: DOUBLE 40 gives back 80, so the line becomes FD 80 and the turtle moves forward 80", [
        text(320, 40, "Logo works from the inside out", size=26, bold=True),
        *code_panel(60, 66, 300, 62, ["FD DOUBLE 40"], size=28),
        arrow("M210 134V178"), text(226, 164, "1. call the function", size=21, anchor="start", fill=LINE, bold=True),
        box(60, 184, 300, 66, AMBER, rx=10), text(210, 226, "DOUBLE 40 gives back 80", size=22, bold=True, fill=AMBER[1]),
        arrow("M210 256V300"), text(226, 286, "2. use the answer", size=21, anchor="start", fill=LINE, bold=True),
        *code_panel(60, 306, 300, 62, ["FD 80"], size=28),
        arrow("M210 374V418"), text(226, 404, "3. run it", size=21, anchor="start", fill=LINE, bold=True),
        text(210, 454, "The turtle moves forward 80", size=22, bold=True, fill=GREEN[1]),
        paper(440, 90, 180, 360),
        line(530, 410, 530, 250, width=6), turtle(530, 232, 0, s=1.8),
        text(546, 336, "80", size=24, anchor="start", bold=True, fill=BLUE[1]),
    ]))

    # 8. Brackets change the answer
    write("logo2-tight-function.svg", svg("DOUBLE 40 + 10 gives 90, because DOUBLE takes only the 40. DOUBLE (40 + 10) gives 100, because the brackets are worked out first", [
        text(320, 38, "Brackets change the answer", size=28, bold=True),
        box(12, 60, 300, 410, BLUE), box(328, 60, 300, 410, GREEN),
        *code_panel(32, 84, 260, 56, ["DOUBLE 40 + 10"], size=22),
        text(162, 188, "DOUBLE takes only 40", size=21, fill=INK),
        text(162, 226, "DOUBLE 40 gives 80", size=22, bold=True, fill=BLUE[1]),
        text(162, 270, "then add 10", size=21, fill=INK),
        text(162, 308, "80 + 10", size=22, bold=True, fill=BLUE[1]),
        box(52, 346, 220, 84, WHITE_BOX := ("#ffffff", BLUE[1])), text(162, 402, "90", size=48, bold=True, fill=BLUE[1]),
        *code_panel(348, 84, 260, 56, ["DOUBLE (40 + 10)"], size=22),
        text(478, 188, "brackets come first", size=21, fill=INK),
        text(478, 226, "(40 + 10) is 50", size=22, bold=True, fill=GREEN[1]),
        text(478, 270, "then DOUBLE it", size=21, fill=INK),
        text(478, 308, "DOUBLE 50", size=22, bold=True, fill=GREEN[1]),
        box(368, 346, 220, 84, ("#ffffff", GREEN[1])), text(478, 402, "100", size=48, bold=True, fill=GREEN[1]),
    ]))

    # 9. Nested calls
    write("logo2-nested-functions.svg", svg("In DOUBLE DOUBLE 5, Logo works out the inside call first, DOUBLE 5 gives 10, then the outside call, DOUBLE 10 gives 20", [
        text(320, 40, "DOUBLE DOUBLE 5", size=30, mono=True, bold=True),
        box(30, 70, 580, 370, PURPLE, rx=16),
        text(320, 108, "2nd: DOUBLE 10 gives back 20", size=23, bold=True, fill=PURPLE[1]),
        box(80, 130, 480, 270, BLUE, rx=14),
        text(320, 168, "1st: DOUBLE 5 gives back 10", size=23, bold=True, fill=BLUE[1]),
        box(220, 196, 200, 170, GREEN, rx=12),
        text(320, 262, "5", size=60, bold=True, fill=GREEN[1]),
        text(320, 304, "the input", size=22, fill=GREEN[1], bold=True),
        text(320, 340, "starts here", size=20, fill=GREEN[1]),
        text(320, 468, "QUADRUPLE 5 does the same: the answer is 20", size=22, bold=True),
    ]))

    # 10. A global variable
    write("logo2-global-variable.svg", svg("A global variable is shared: the procedure POINT and the main program both read and write the same :score", [
        text(320, 38, "A global variable is shared", size=28, bold=True),
        box(16, 60, 608, 410, GREY, rx=16),
        text(320, 94, "The whole program", size=22, bold=True, fill=LINE),
        box(210, 120, 220, 120, AMBER, rx=12),
        text(320, 160, ":score", size=30, mono=True, bold=True, fill=AMBER[1]),
        text(320, 208, "now: 2", size=26, bold=True, fill=AMBER[1]),
        box(36, 330, 220, 100, BLUE, rx=12), text(146, 372, "POINT", size=26, mono=True, bold=True, fill=BLUE[1]), text(146, 410, "reads and writes", size=20, fill=BLUE[1]),
        box(384, 330, 220, 100, BLUE, rx=12), text(494, 372, "PRINT :score", size=22, mono=True, bold=True, fill=BLUE[1]), text(494, 410, "reads", size=20, fill=BLUE[1]),
        arrow("M146 326L222 246", color=BLUE[1], marker="b"), arrow("M222 246L146 326", color=BLUE[1], marker="b"),
        arrow("M494 326L418 246", color=BLUE[1], marker="b"),
        text(320, 456, "Everyone uses the same :score.", size=21, fill=LINE),
    ]))

    # 11. A local variable
    write("logo2-local-variable.svg", svg("A local variable lives only inside its procedure. The global :n stays 100, and the local :n inside SHOW.N is 3", [
        text(320, 38, "A local variable stays inside", size=28, bold=True),
        box(16, 60, 280, 330, BLUE, rx=16), text(156, 96, "Main program", size=24, bold=True, fill=BLUE[1]),
        box(46, 130, 220, 100, AMBER, rx=12), text(156, 168, "global :n", size=22, mono=True, bold=True, fill=AMBER[1]), text(156, 208, "100", size=34, bold=True, fill=AMBER[1]),
        text(156, 280, "PRINT :n  shows 100", size=21, mono=True, bold=True), text(156, 316, "(after SHOW.N has ended)", size=20, fill=LINE),
        box(344, 60, 280, 330, GREEN, rx=16), text(484, 96, "SHOW.N 3", size=24, bold=True, fill=GREEN[1], mono=True),
        box(374, 130, 220, 100, PURPLE, rx=12), text(484, 168, "local :n", size=22, mono=True, bold=True, fill=PURPLE[1]), text(484, 208, "3", size=34, bold=True, fill=PURPLE[1]),
        text(484, 280, "PRINT :n  shows 3", size=21, mono=True, bold=True), text(484, 316, "(while SHOW.N runs)", size=20, fill=LINE),
        arrow("M300 180H340", dash=True),
        text(320, 430, "At END, the local :n disappears.", size=24, bold=True),
        text(320, 462, "The two :n variables never meet.", size=22, fill=LINE),
    ]))

    # 12. LOCAL protects the global
    def panel(x, head, col, lines, after, after_col, extra):
        return [box(x, 56, 300, 410, col, rx=14), text(x + 150, 92, head, size=26, bold=True, fill=col[1]),
                *code_panel(x + 20, 112, 260, 38 + 32 * len(lines), lines, size=21, pad=12),
                text(x + 150, 290, "global :x before", size=20, fill=INK), box(x + 60, 300, 180, 50, ("#ffffff", AMBER[1])), text(x + 150, 335, "5", size=30, bold=True, fill=AMBER[1]),
                arrow(f"M{x + 150} 354V378"),
                text(x + 150, 400, "global :x after", size=20, fill=INK), box(x + 60, 414, 180, 44, ("#ffffff", after_col)), text(x + 150, 446, after, size=28, bold=True, fill=after_col)]
    write("logo2-local-protects.svg", svg("Without LOCAL the procedure TEST changes the global :x from 5 to 9. With LOCAL the global :x stays 5, because MAKE changes only a new local :x", [
        *panel(12, "Without LOCAL", RED, ["MAKE \"x 9"], "9", RED[1], ""),
        *panel(328, "With LOCAL", GREEN, ["LOCAL \"x", "MAKE \"x 9"], "5", GREEN[1], ""),
    ]))

    # 13. Area and perimeter
    def rect_dim(x):
        return [text(x + 120, 116, "80", size=24, bold=True, fill=BLUE[1]), text(x - 12, 213, "50", size=24, anchor="end", bold=True, fill=BLUE[1])]
    grid = "".join(f'<path d="M{380 + 30 * i} 130V280" stroke="#86efac" stroke-width="2"/>' for i in range(1, 8)) + \
           "".join(f'<path d="M380 {130 + 30 * j}H620" stroke="#86efac" stroke-width="2"/>' for j in range(1, 5))
    write("logo2-area-perimeter.svg", svg("A rectangle 80 wide and 50 tall. The perimeter is the distance round the outside, 2 times 80 plus 50, which is 260. The area is the space inside, 80 times 50, which is 4000", [
        text(180, 56, "Perimeter", size=28, bold=True, fill=RED[1]), text(500, 56, "Area", size=28, bold=True, fill=GREEN[1]),
        text(180, 86, "the way round", size=22, fill=LINE), text(500, 86, "the space inside", size=22, fill=LINE),
        *rect_dim(60), *rect_dim(380),
        f'<rect x="60" y="130" width="240" height="150" fill="#ffffff" stroke="{RED[1]}" stroke-width="8" stroke-linejoin="round"/>',
        f'<rect x="380" y="130" width="240" height="150" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="4"/>', grid,
        text(180, 340, "2 * (80 + 50)", size=24, mono=True, bold=True), text(180, 380, "= 260", size=28, bold=True, fill=RED[1]),
        text(500, 340, "80 * 50", size=24, mono=True, bold=True), text(500, 380, "= 4000", size=28, bold=True, fill=GREEN[1]),
        box(80, 410, 480, 52, BLUE, rx=10), text(320, 445, "Triangle area: base * height / 2", size=23, bold=True, fill=BLUE[1]),
    ]))

    # 14. The turning angle
    import math
    def poly(cx, cy, r, n, col):
        pts = [(cx + r * math.cos(math.radians(-90 + 360 * k / n)), cy + r * math.sin(math.radians(-90 + 360 * k / n))) for k in range(n)]
        return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{col[0]}" stroke="{col[1]}" stroke-width="5" stroke-linejoin="round"/>'
    cells = [(3, BLUE), (4, GREEN), (5, AMBER), (6, PURPLE)]
    body = []
    for i, (n, col) in enumerate(cells):
        cx = 80 + 160 * i
        body += [poly(cx, 190, 60, n, col), text(cx, 300, f"{n} sides", size=22, bold=True, fill=col[1]),
                 text(cx, 338, f"360 / {n}", size=22, mono=True), text(cx, 380, f"turn {360 // n}", size=28, bold=True, fill=col[1])]
    write("logo2-angle-for.svg", svg("The turning angle of a regular shape is 360 divided by its number of sides: a triangle turns 120, a square 90, a pentagon 72 and a hexagon 60", [
        text(320, 44, "Turn at each corner = 360 / sides", size=26, bold=True), *body,
        text(320, 450, "ANGLE.FOR :sides  gives back  360 / :sides", size=21, mono=True, bold=True, fill=LINE),
    ]))

    # 15. A test table
    rows = [("PERIMETER 3 4", "14", "14"), ("PERIMETER 10 5", "30", "30"), ("PERIMETER 1 1", "4", "4")]
    body = [box(16, 60, 608, 52, BLUE, rx=6), text(40, 94, "Test case", size=22, anchor="start", bold=True, fill=BLUE[1]), text(350, 94, "Expected", size=22, bold=True, fill=BLUE[1]),
            text(462, 94, "Got", size=22, bold=True, fill=BLUE[1]), text(548, 94, "Pass?", size=22, bold=True, fill=BLUE[1])]
    for i, (t, e, g) in enumerate(rows):
        y = 112 + 62 * i
        body += [f'<rect x="16" y="{y}" width="608" height="62" fill="{"#f8fafc" if i % 2 == 0 else "#ffffff"}" stroke="#cbd5e1" stroke-width="2"/>',
                 text(40, y + 40, t, size=22, anchor="start", mono=True, bold=True), text(350, y + 40, e, size=24, bold=True),
                 text(462, y + 40, g, size=24, bold=True, fill=GREEN[1]), tick(548, y + 31)]
    body += [*lines_of(30, 340, ["1. Work out the Expected answers by hand first.", "2. Run the function and fill in the Got column.", "3. If Got is different from Expected, you have found a bug."], size=22, gap=40)]
    write("logo2-test-table.svg", svg("A test table for PERIMETER with three test cases. Each has an expected answer worked out by hand, the answer the function gave, and a tick when they match", [
        text(320, 40, "A test table", size=28, bold=True), *body]))

    # 16. Shape facts plan
    write("logo2-shape-facts-plan.svg", svg("The Shape facts plan: the functions PERIMETER and AREA give back answers, and the command SHAPE.FACTS draws the rectangle and prints four lines", [
        box(16, 14, 300, 120, GREEN, rx=12), text(166, 50, "PERIMETER :w :h", size=22, mono=True, bold=True, fill=GREEN[1]), text(166, 84, "a function: gives back", size=20, fill=INK), text(166, 116, "2 * (:w + :h)", size=22, mono=True, bold=True, fill=GREEN[1]),
        box(324, 14, 300, 120, GREEN, rx=12), text(474, 50, "AREA :w :h", size=22, mono=True, bold=True, fill=GREEN[1]), text(474, 84, "a function: gives back", size=20, fill=INK), text(474, 116, ":w * :h", size=22, mono=True, bold=True, fill=GREEN[1]),
        arrow("M166 138V182"), arrow("M474 138V182"),
        box(100, 188, 440, 90, BLUE, rx=12), text(320, 226, "SHAPE.FACTS :w :h", size=24, mono=True, bold=True, fill=BLUE[1]),
        text(320, 262, "a command: draws, then prints", size=21, fill=INK),
        arrow("M320 282V316"),
        *out_panel(140, 322, 360, 150, ["Width: 120", "Height: 70", "Perimeter: 380", "Area: 8400"], size=20, title="Output for SHAPE.FACTS 120 70"),
    ]))


def cross(cx, cy, col=RED[1]):
    return (f'<circle cx="{cx}" cy="{cy}" r="17" fill="{RED[0]}" stroke="{col}" stroke-width="3"/>'
            f'<path d="M{cx - 7} {cy - 7} L{cx + 7} {cy + 7} M{cx + 7} {cy - 7} L{cx - 7} {cy + 7}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>')


def tf(x, y, v, size=22, anchor="middle"):
    """true in green, false in red."""
    return text(x, y, v, size=size, bold=True, anchor=anchor, fill=GREEN[1] if v == "true" else RED[1], mono=True)


def section_3():
    # ---- Lesson 1: Comparing
    def qrow(y, code, question, ans):
        col = GREEN if ans == "true" else RED
        return [*code_panel(20, y, 270, 52, [code], size=22), text(30, y + 80, question, size=21, anchor="start", fill=LINE),
                arrow(f"M296 {y + 26}H352"), box(360, y, 260, 52, col, rx=10), text(490, y + 35, ans, size=24, mono=True, bold=True, fill=col[1])]
    write("logo2-true-false.svg", svg("A condition is a question that is true or false. PRINT 5 > 3 shows true, PRINT 2 > 8 shows false and PRINT 4 = 4 shows true", [
        text(320, 38, "A condition is a yes or no question", size=26, bold=True),
        *qrow(64, "PRINT 5 > 3", "Is 5 more than 3?", "true"),
        *qrow(170, "PRINT 2 > 8", "Is 2 more than 8?", "false"),
        *qrow(276, "PRINT 4 = 4", "Is 4 equal to 4?", "true"),
        text(320, 414, "The answer is always true or false.", size=23, bold=True),
        text(320, 448, "A value that is only true or false is a Boolean.", size=21, fill=LINE),
    ]))

    rows = [("=", "is equal to", "4 = 4", "true"), ("<>", "is not equal to", "4 <> 5", "true"), ("<", "is less than", "3 < 2", "false"),
            (">", "is more than", "3 > 2", "true"), ("<=", "is less than or equal to", "5 <= 5", "true"), (">=", "is more than or equal to", "4 >= 6", "false")]
    body = [f'<rect x="16" y="52" width="608" height="40" fill="{GREY[0]}" stroke="#cbd5e1" stroke-width="2"/>',
            text(64, 80, "Sign", size=21, bold=True, fill=LINE), text(130, 80, "Means", size=21, bold=True, anchor="start", fill=LINE), text(410, 80, "Example", size=21, bold=True, anchor="start", fill=LINE)]
    for i, (s, m, e, r) in enumerate(rows):
        y = 92 + i * 62
        body += [f'<rect x="16" y="{y}" width="608" height="62" fill="{"#ffffff" if i % 2 else "#f8fafc"}" stroke="#cbd5e1" stroke-width="2"/>',
                 text(64, y + 41, s, size=30, mono=True, bold=True, fill=BLUE[1]), text(130, y + 40, m, size=22, anchor="start"),
                 text(410, y + 40, e, size=22, mono=True, bold=True, anchor="start"), tf(606, y + 40, r, size=21, anchor="end")]
    write("logo2-comparison-signs.svg", svg("The six comparison signs: = is equal to, <> is not equal to, < is less than, > is more than, <= is less than or equal to and >= is more than or equal to", [
        text(320, 34, "The six comparison signs", size=26, bold=True), *body]))

    write("logo2-if-question.svg", svg("IF asks a question. If the answer is yes, the list inside the square brackets runs. If the answer is no, Logo skips the list and carries on", [
        text(320, 34, "IF runs a list only when the answer is yes", size=25, bold=True),
        *diamond(320, 128, 300, 110, ":size > 50 ?", col=AMBER, size=22),
        arrow("M320 183V252", marker="g", color=GREEN[1]), text(336, 224, "yes", size=22, anchor="start", bold=True, fill=GREEN[1]),
        box(220, 254, 200, 56, GREEN, rx=8), text(320, 290, "SETPC red", size=22, mono=True, bold=True, fill=GREEN[1]),
        arrow("M320 310V344"),
        box(220, 346, 200, 56, BLUE, rx=8), text(320, 382, "FD :size", size=22, mono=True, bold=True, fill=BLUE[1]),
        arrow("M470 128H560V374H426", marker="r", color=RED[1]), text(520, 114, "no: skip it", size=21, anchor="middle", bold=True, fill=RED[1]),
        *code_panel(90, 420, 460, 48, ["IF :size > 50 [SETPC red]"], size=22),
    ]))

    # ---- Lesson 2: AND, OR, NOT
    def mark_axis(vals, y, xf):
        o = [line(40, y, 600, y, color=LINE, width=4)]
        for v in vals:
            o += [line(xf(v), y - 8, xf(v), y + 8, color=LINE, width=3), text(xf(v), y + 32, str(v), size=21, bold=True)]
        return o
    xa = lambda v: 60 + (v - 80) * 5.2
    write("logo2-and-numberline.svg", svg("AND needs both conditions true. For :h > 100 AND :h < 150, only the middle part of the number line, from 100 to 150, is true for both. :h = 120 gives true and :h = 170 gives false", [
        text(320, 34, "AND: both must be true", size=26, bold=True),
        line(xa(100), 56, xa(100), 262, color=LINE, width=3), line(xa(150), 56, xa(150), 262, color=LINE, width=3),
        box(xa(100), 56, 580 - xa(100), 46, BLUE, rx=6), text((xa(100) + 580) / 2, 88, ":h > 100", size=22, mono=True, bold=True, fill=BLUE[1]),
        box(60, 114, xa(150) - 60, 46, GREEN, rx=6), text((60 + xa(150)) / 2, 146, ":h < 150", size=22, mono=True, bold=True, fill=GREEN[1]),
        box(xa(100), 172, xa(150) - xa(100), 56, AMBER, rx=6, sw=4), text((xa(100) + xa(150)) / 2, 207, "both", size=24, bold=True, fill=AMBER[1]),
        *mark_axis([80, 100, 150, 180], 270, xa),
        tick(xa(120), 350), text(xa(120), 392, ":h = 120", size=21, mono=True, bold=True), tf(xa(120), 420, "true", size=21),
        cross(xa(170), 350), text(xa(170), 392, ":h = 170", size=21, mono=True, bold=True), tf(xa(170), 420, "false", size=21),
        text(320, 462, ":h > 100 AND :h < 150", size=22, mono=True, bold=True, fill=AMBER[1]),
    ]))
    xo = lambda v: 320 + v * 1.8
    write("logo2-or-numberline.svg", svg("OR needs at least one condition true. For :x < -100 OR :x > 100, the two outer parts of the number line are true. :x = 130 gives true and :x = 0 gives false", [
        text(320, 34, "OR: at least one is true", size=26, bold=True),
        box(40, 56, xo(-100) - 40, 46, BLUE, rx=6),
        text(40, 130, ":x < -100", size=21, mono=True, bold=True, anchor="start", fill=BLUE[1]),
        box(xo(100), 56, 600 - xo(100), 46, GREEN, rx=6), text(600, 130, ":x > 100", size=21, mono=True, bold=True, anchor="end", fill=GREEN[1]),
        box(40, 172, xo(-100) - 40, 56, AMBER, rx=6, sw=4), box(xo(100), 172, 600 - xo(100), 56, AMBER, rx=6, sw=4),
        text(40 + (xo(-100) - 40) / 2, 207, "either", size=20, bold=True, fill=AMBER[1]), text(xo(100) + (600 - xo(100)) / 2, 207, "either", size=20, bold=True, fill=AMBER[1]),
        text(320, 207, "neither", size=22, bold=True, fill=RED[1]),
        line(xo(-100), 146, xo(-100), 262, color=LINE, width=3), line(xo(100), 146, xo(100), 262, color=LINE, width=3),
        *mark_axis([-150, -100, 0, 100, 150], 270, xo),
        tick(xo(130), 350), text(xo(130), 392, ":x = 130", size=21, mono=True, bold=True), tf(xo(130), 420, "true", size=21),
        cross(xo(0), 350), text(xo(0), 392, ":x = 0", size=21, mono=True, bold=True), tf(xo(0), 420, "false", size=21),
        text(320, 462, ":x < -100 OR :x > 100", size=22, mono=True, bold=True, fill=AMBER[1]),
    ]))

    def notrow(y, code, before, after):
        cb, ca = (GREEN if before == "true" else RED), (GREEN if after == "true" else RED)
        return [*code_panel(16, y, 190, 52, [code], size=22), arrow(f"M212 {y + 26}H234"),
                box(238, y, 110, 52, cb, rx=10), text(293, y + 35, before, size=22, mono=True, bold=True, fill=cb[1]),
                arrow(f"M354 {y + 26}H376"), box(380, y, 100, 52, AMBER, rx=10), text(430, y + 35, "NOT", size=24, bold=True, fill=AMBER[1]),
                arrow(f"M486 {y + 26}H508"), box(512, y, 112, 52, ca, rx=10), text(568, y + 35, after, size=22, mono=True, bold=True, fill=ca[1])]
    write("logo2-not-flip.svg", svg("NOT flips an answer. 3 = 4 is false, so NOT 3 = 4 is true. 3 < 4 is true, so NOT 3 < 4 is false", [
        text(320, 38, "NOT flips the answer", size=26, bold=True),
        *notrow(70, "3 = 4", "false", "true"), *notrow(160, "3 < 4", "true", "false"),
        box(40, 270, 560, 170, BLUE, rx=14),
        text(320, 312, "NOT covers the whole question after it", size=22, bold=True, fill=BLUE[1]),
        text(320, 356, "NOT :x = 3", size=26, mono=True, bold=True),
        text(320, 390, "means the same as", size=21, fill=LINE),
        text(320, 426, ":x <> 3", size=26, mono=True, bold=True),
    ]))

    def table(x, y, head, rows3, wcol=96):
        cols = len(head)
        o = []
        for c, h in enumerate(head):
            o += [f'<rect x="{x + c * wcol}" y="{y}" width="{wcol}" height="42" fill="{BLUE[0]}" stroke="#94a3b8" stroke-width="2"/>', text(x + c * wcol + wcol / 2, y + 29, h, size=20, bold=True, fill=BLUE[1])]
        for r, row in enumerate(rows3):
            for c, v in enumerate(row):
                o += [f'<rect x="{x + c * wcol}" y="{y + 42 + r * 40}" width="{wcol}" height="40" fill="{"#ffffff" if r % 2 else "#f8fafc"}" stroke="#cbd5e1" stroke-width="2"/>',
                      tf(x + c * wcol + wcol / 2, y + 42 + r * 40 + 27, v, size=20)]
        return o
    write("logo2-truth-tables.svg", svg("Truth tables for AND, OR and NOT. A AND B is true only when both are true. A OR B is false only when both are false. NOT A is the opposite of A", [
        text(320, 34, "Truth tables", size=26, bold=True),
        *table(16, 56, ["A", "B", "A AND B"], [["true", "true", "true"], ["true", "false", "false"], ["false", "true", "false"], ["false", "false", "false"]]),
        *table(336, 56, ["A", "B", "A OR B"], [["true", "true", "true"], ["true", "false", "true"], ["false", "true", "true"], ["false", "false", "false"]]),
        *table(170, 290, ["A", "NOT A"], [["true", "false"], ["false", "true"]], wcol=150),
        text(320, 450, "NOT turns true into false, and false into true.", size=21, fill=LINE),
    ]))

    # ---- Lesson 3: IFELSE and functions that decide
    write("logo2-ifelse-paths.svg", svg("IFELSE chooses one of two lists. If :size > 50 is true, SETPC red runs. If it is false, SETPC blue runs. Then the program carries on with REPEAT 4", [
        text(320, 34, "IFELSE chooses one of two lists", size=26, bold=True),
        *diamond(320, 122, 320, 110, ":size > 50 ?", col=AMBER, size=22),
        arrow("M160 122H150V246", marker="r", color=RED[1]), text(100, 108, "false", size=22, bold=True, fill=RED[1]),
        arrow("M480 122H490V246", marker="g", color=GREEN[1]), text(545, 108, "true", size=22, bold=True, fill=GREEN[1]),
        box(40, 250, 220, 66, BLUE, rx=10), text(150, 292, "SETPC blue", size=22, mono=True, bold=True, fill=BLUE[1]),
        box(380, 250, 220, 66, RED, rx=10), text(490, 292, "SETPC red", size=22, mono=True, bold=True, fill=RED[1]),
        arrow("M150 316V384"), arrow("M490 316V384"),
        box(130, 388, 380, 62, GREEN, rx=10), text(320, 428, "REPEAT 4 [FD :size RT 90]", size=21, mono=True, bold=True, fill=GREEN[1]),
        text(320, 470, "Only one of the two lists runs.", size=20, fill=LINE),
    ]))
    write("logo2-max-function.svg", svg("The function MAX gives back the bigger of two numbers. MAX 3 9 asks if :a > :b, which is false, so the second list runs and OUTPUT :b gives back 9", [
        text(320, 34, "A function that makes a decision", size=26, bold=True),
        box(14, 136, 120, 56, BLUE, rx=10), text(74, 172, ":a = 3", size=22, mono=True, bold=True, fill=BLUE[1]),
        box(14, 226, 120, 56, BLUE, rx=10), text(74, 262, ":b = 9", size=22, mono=True, bold=True, fill=BLUE[1]),
        arrow("M140 164H164"), arrow("M140 254H164"),
        box(168, 76, 330, 262, AMBER, rx=14), text(333, 112, "MAX 3 9", size=26, mono=True, bold=True, fill=AMBER[1]),
        *code_panel(184, 130, 298, 118, ["IFELSE :a > :b", "  [OUTPUT :a]", "  [OUTPUT :b]"], size=21),
        text(333, 288, "3 > 9 is false,", size=21, bold=True, fill=AMBER[1]), text(333, 318, "so the second list runs", size=21, bold=True, fill=AMBER[1]),
        arrow("M504 207H534"), box(538, 178, 86, 58, GREEN, rx=10), text(581, 220, "9", size=38, bold=True, fill=GREEN[1]),
        text(320, 396, "OUTPUT :b gives back 9,", size=23, bold=True), text(320, 430, "so PRINT MAX 3 9 shows 9.", size=23, bold=True),
    ]))
    def brow(y, call, word, note):
        return [text(24, y + 33, call, size=21, mono=True, bold=True, anchor="start"), arrow(f"M176 {y + 26}H206"),
                box(210, y, 118, 52, GREEN, rx=10), text(269, y + 35, word, size=22, mono=True, bold=True, fill=GREEN[1]), text(344, y + 33, note, size=20, anchor="start", fill=LINE)]
    write("logo2-early-output.svg", svg("The function BIGGER with three outcomes. OUTPUT ends the function at once. BIGGER 9 3 gives first on line 2, BIGGER 3 9 gives second on line 3 and BIGGER 4 4 reaches the last line and gives same", [
        text(320, 34, "OUTPUT ends the function at once", size=25, bold=True),
        *code_panel(16, 56, 396, 182, ["TO BIGGER :a :b", "  IF :a > :b [OUTPUT \"first]", "  IF :a < :b [OUTPUT \"second]", "  OUTPUT \"same", "END"], size=20),
        box(426, 56, 198, 182, AMBER, rx=12), *lines_of(525, 108, ["The first OUTPUT", "that runs ends", "the function.", "Nothing after", "it is read."], size=20, gap=30, anchor="middle", bold=True, fill=AMBER[1]),
        *brow(262, "BIGGER 9 3", "first", "stops at line 2"), *brow(332, "BIGGER 3 9", "second", "stops at line 3"), *brow(402, "BIGGER 4 4", "same", "reaches the last line"),
    ]))

    # ---- Lesson 4: Nested decisions
    write("logo2-nested-tree.svg", svg("A nested decision. The first question is :t < 30. If yes, the answer is green. If no, a second question is asked, :t < 40. If yes, the answer is yellow, and if no, the answer is red", [
        text(320, 30, "A decision inside a decision", size=25, bold=True),
        *diamond(170, 112, 240, 100, ":t < 30 ?", col=AMBER, size=22),
        arrow("M290 112H396", marker="g", color=GREEN[1]), text(342, 100, "yes", size=21, bold=True, fill=GREEN[1]),
        box(400, 86, 170, 54, GREEN, rx=10), text(485, 121, "green", size=24, mono=True, bold=True, fill=GREEN[1]),
        arrow("M170 162V240", marker="r", color=RED[1]), text(186, 208, "no", size=21, anchor="start", bold=True, fill=RED[1]),
        *diamond(170, 290, 240, 100, ":t < 40 ?", col=AMBER, size=22),
        arrow("M290 290H396", marker="g", color=GREEN[1]), text(342, 278, "yes", size=21, bold=True, fill=GREEN[1]),
        box(400, 264, 170, 54, AMBER, rx=10), text(485, 299, "yellow", size=24, mono=True, bold=True, fill=AMBER[1]),
        arrow("M170 340V398", marker="r", color=RED[1]), text(186, 376, "no", size=21, anchor="start", bold=True, fill=RED[1]),
        box(90, 400, 160, 54, RED, rx=10), text(170, 435, "red", size=24, mono=True, bold=True, fill=RED[1]),
        box(330, 372, 290, 94, BLUE, rx=12), *lines_of(475, 404, ["The second question is", "asked only when the", "first answer is no."], size=20, gap=28, anchor="middle", fill=BLUE[1], bold=True),
    ]))
    xr = lambda v: 40 + v * 9.33
    write("logo2-ranges-line.svg", svg("Ranges on a number line from 0 to 60. Under 30 is green, 30 to 39 is yellow and 40 or more is red. Every value falls in exactly one range", [
        text(320, 34, "Ranges on a number line", size=26, bold=True),
        text(xr(15), 106, "under 30", size=21, bold=True), text(xr(35), 106, "30 to 39", size=20, bold=True), text(xr(50), 106, "40 or more", size=20, bold=True),
        box(xr(0), 120, xr(30) - xr(0), 62, GREEN, rx=4, sw=4), text(xr(15), 160, "green", size=24, bold=True, fill=GREEN[1]),
        box(xr(30), 120, xr(40) - xr(30), 62, AMBER, rx=4, sw=4), text(xr(35), 160, "yellow", size=21, bold=True, fill=AMBER[1]),
        box(xr(40), 120, xr(60) - xr(40), 62, RED, rx=4, sw=4), text(xr(50), 160, "red", size=24, bold=True, fill=RED[1]),
        *mark_axis([0, 30, 40, 60], 206, xr),
        text(320, 292, "Test the ranges in order. The first match wins.", size=22, bold=True),
        *code_panel(60, 322, 520, 120, ["IF :t < 30 [OUTPUT \"green]", "IF :t < 40 [OUTPUT \"yellow]", "OUTPUT \"red"], size=21),
    ]))
    bt = [("29", "green", AMBER[0]), ("30", "yellow", AMBER[0]), ("39", "yellow", PURPLE[0]), ("40", "red", PURPLE[0])]
    body = [f'<rect x="16" y="52" width="608" height="44" fill="{GREY[0]}" stroke="#94a3b8" stroke-width="2"/>',
            text(110, 82, "Input", size=21, bold=True, fill=LINE), text(300, 82, "Expected", size=21, bold=True, fill=LINE), text(450, 82, "Got", size=21, bold=True, fill=LINE)]
    for i, (t, e, f) in enumerate(bt):
        y = 96 + i * 56
        body += [f'<rect x="16" y="{y}" width="608" height="56" fill="{f}" stroke="#cbd5e1" stroke-width="2"/>',
                 text(110, y + 37, "LIGHT " + t, size=22, mono=True, bold=True), text(300, y + 37, e, size=22, mono=True, bold=True), text(450, y + 37, e, size=22, mono=True, bold=True, fill=GREEN[1]), tick(560, y + 28)]
    write("logo2-boundary-values.svg", svg("Test the edges of each range. LIGHT 29 and LIGHT 30 sit either side of the first edge, and LIGHT 39 and LIGHT 40 sit either side of the second edge", [
        text(320, 34, "Test the edges of each range", size=26, bold=True), *body,
        text(320, 350, "29 and 30 are either side of the first edge.", size=22, bold=True, fill=AMBER[1]),
        text(320, 388, "39 and 40 are either side of the second edge.", size=22, bold=True, fill=PURPLE[1]),
        text(320, 436, "A value on an edge is a boundary value.", size=22, bold=True),
    ]))

    # ---- Lesson 5: Staying on the screen
    s5 = 320 / 300
    cx5, cy5 = 320, 236
    write("logo2-screen-limits.svg", svg("The walls of the screen at x = 150, x = -150, y = 150 and y = -150, with the middle at 0 0. The turtle at XCOR 30 and YCOR 70 is inside the walls", [
        text(320, 30, "Where is the turtle?", size=26, bold=True),
        paper(cx5 - 160, cy5 - 160, 320, 320),
        line(cx5 - 160, cy5, cx5 + 160, cy5, color="#cbd5e1", width=2), line(cx5, cy5 - 160, cx5, cy5 + 160, color="#cbd5e1", width=2),
        rect_path(cx5 - 150 * s5, cy5 - 150 * s5, 300 * s5, 300 * s5, color=RED[1], width=4),
        text(cx5, 64, "y = 150", size=20, bold=True, fill=RED[1]), text(cx5, 420, "y = -150", size=20, bold=True, fill=RED[1]),
        text(cx5 - 150 * s5 - 8, cy5 + 6, "x = -150", size=20, bold=True, fill=RED[1], anchor="end"), text(cx5 + 150 * s5 + 8, cy5 + 6, "x = 150", size=20, bold=True, fill=RED[1], anchor="start"),
        text(cx5 + 8, cy5 + 22, "0 0", size=20, bold=True, fill=LINE, anchor="start"),
        f'<line x1="{cx5 + 30 * s5}" y1="{cy5 - 70 * s5}" x2="{cx5 + 30 * s5}" y2="{cy5}" stroke="{BLUE[1]}" stroke-width="3" stroke-dasharray="6 6"/>',
        f'<line x1="{cx5}" y1="{cy5 - 70 * s5}" x2="{cx5 + 30 * s5}" y2="{cy5 - 70 * s5}" stroke="{BLUE[1]}" stroke-width="3" stroke-dasharray="6 6"/>',
        turtle(cx5 + 30 * s5, cy5 - 70 * s5, 0, s=1.6),
        text(cx5 + 30 * s5 + 22, cy5 - 70 * s5 - 4, "XCOR 30", size=20, anchor="start", bold=True, fill=BLUE[1]), text(cx5 + 30 * s5 + 22, cy5 - 70 * s5 + 22, "YCOR 70", size=20, anchor="start", bold=True, fill=BLUE[1]),
        text(320, 462, "XCOR and YCOR tell you where the turtle is.", size=21, bold=True),
    ]))

    xw = lambda v: 60 + v * 3.9
    def wall_axis(extra=()):
        return [line(40, 210, 600, 210, color=LINE, width=4), line(xw(100), 104, xw(100), 250, color=RED[1], width=5),
                text(xw(100), 92, "wall: x = 100", size=21, bold=True, fill=RED[1]),
                *[text(xw(v), 246, str(v), size=21, bold=True) for v in (0, 40, 80, 120)], *extra]
    write("logo2-test-before-move.svg", svg("Testing before moving can overshoot. The turtle starts at 0 and moves 40 each time while XCOR < 100. At 80 the test is true, so it moves 40 and lands on 120, past the wall at 100", [
        text(320, 34, "Test before you move: it can overshoot", size=24, bold=True),
        *wall_axis(),
        *[f'<circle cx="{xw(v)}" cy="210" r="9" fill="{BLUE[1]}"/>' for v in (0, 40, 80)], f'<circle cx="{xw(120)}" cy="210" r="11" fill="{RED[1]}"/>',
        arrow(f"M{xw(0) + 12} 186H{xw(40) - 12}", marker="b", color=BLUE[1]), arrow(f"M{xw(40) + 12} 186H{xw(80) - 12}", marker="b", color=BLUE[1]), arrow(f"M{xw(80) + 12} 186H{xw(120) - 14}", marker="r", color=RED[1]),
        text(320, 312, "At 80, the test XCOR < 100 is true.", size=22, bold=True), text(320, 348, "So the turtle moves 40 and lands on 120.", size=22, bold=True),
        text(320, 396, "It has gone past the wall!", size=26, bold=True, fill=RED[1]),
        *code_panel(100, 414, 440, 50, ["IF XCOR < 100 [FD 40]"], size=22),
    ]))
    write("logo2-look-ahead.svg", svg("Looking ahead keeps the turtle inside the wall. At 80 the test XCOR + 40 <= 100 asks about 120, which is false, so the turtle stays at 80", [
        text(320, 34, "Look ahead before you move", size=25, bold=True),
        *wall_axis(),
        *[f'<circle cx="{xw(v)}" cy="210" r="9" fill="{GREEN[1]}"/>' for v in (0, 40, 80)],
        f'<circle cx="{xw(120)}" cy="210" r="11" fill="#ffffff" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="5 4"/>',
        arrow(f"M{xw(0) + 12} 186H{xw(40) - 12}", marker="g", color=GREEN[1]), arrow(f"M{xw(40) + 12} 186H{xw(80) - 12}", marker="g", color=GREEN[1]),
        arrow(f"M{xw(80) + 12} 186H{xw(120) - 16}", marker="r", color=RED[1], dash=True),
        text(548, 168, "not allowed", size=20, bold=True, fill=RED[1]),
        text(320, 304, "At 80, XCOR + 40 is 120, which is more than 100.", size=21, bold=True), text(320, 338, "So the test is false and the turtle stays at 80.", size=21, bold=True),
        *code_panel(80, 370, 480, 50, ["IF XCOR + 40 <= 100 [FD 40]"], size=22),
        text(320, 456, "Work out where it will land, then test that.", size=22, bold=True, fill=GREEN[1]),
    ]))

    # ---- Lesson 6: Wall bouncer
    write("logo2-bounce-mirror.svg", svg("Bouncing mirrors the heading. At a side wall, heading 60 becomes 300, which is 360 minus 60. At the top wall, heading 30 becomes 150, which is 180 minus 30", [
        text(320, 30, "A bounce mirrors the heading", size=26, bold=True),
        box(16, 52, 296, 300, GREY, rx=10), box(328, 52, 296, 300, GREY, rx=10),
        line(272, 70, 272, 336, color=RED[1], width=8), text(256, 80, "side wall", size=20, anchor="end", bold=True, fill=RED[1]),
        arrow("M60 320L268 200", marker="b", color=BLUE[1], width=5), arrow("M268 200L146 130", marker="g", color=GREEN[1], width=5),
        text(110, 340, "heading 60", size=21, anchor="start", bold=True, fill=BLUE[1]), text(26, 160, "heading 300", size=21, anchor="start", bold=True, fill=GREEN[1]),
        line(346, 92, 606, 92, color=RED[1], width=8), text(606, 78, "top wall", size=20, anchor="end", bold=True, fill=RED[1]),
        arrow("M380 316L520 96", marker="b", color=BLUE[1], width=5), arrow("M520 96L586 208", marker="g", color=GREEN[1], width=5),
        text(392, 342, "heading 30", size=21, anchor="start", bold=True, fill=BLUE[1]), text(606, 252, "heading 150", size=21, anchor="end", bold=True, fill=GREEN[1]),
        text(164, 392, "SETH 360 - HEADING", size=21, mono=True, bold=True), text(164, 424, "60 becomes 300", size=21, fill=LINE),
        text(476, 392, "SETH 180 - HEADING", size=21, mono=True, bold=True), text(476, 424, "30 becomes 150", size=21, fill=LINE),
    ]))
    write("logo2-bounce-plan.svg", svg("The Wall bouncer plan: WALLS draws the box. Then a REPEAT 100 loop moves the turtle 10 steps, mirrors the heading at a side wall or at the top or bottom, and adds 1 to the bounce counter. At the end, PRINT shows the bounces", [
        text(320, 30, "Wall bouncer plan", size=26, bold=True),
        box(160, 46, 320, 56, GREEN, rx=10), text(320, 82, "1. WALLS: draw the box", size=22, bold=True, fill=GREEN[1]),
        arrow("M320 102V136"),
        box(50, 138, 540, 210, BLUE, rx=14), text(320, 172, "2. REPEAT 100 [ ... ]", size=23, mono=True, bold=True, fill=BLUE[1]),
        *lines_of(80, 208, ["FD 10", "side wall?  SETH 360 - HEADING", "top or bottom?  SETH 180 - HEADING", "bounced?  add 1 to :bounces"], size=21, gap=34, anchor="start", mono=True),
        arrow("M320 348V386"),
        box(110, 388, 420, 58, AMBER, rx=10), text(320, 424, "3. PRINT SE [Bounces:] :bounces", size=21, mono=True, bold=True, fill=AMBER[1]),
    ]))


if __name__ == "__main__":
    for fn in (section_1, section_2, section_3):
        if len(sys.argv) < 2 or fn.__name__ == sys.argv[1]:
            fn()
