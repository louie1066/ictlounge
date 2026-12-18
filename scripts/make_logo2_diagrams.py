"""Draws the SVG diagrams for Logo Course 2 "Think Like a Programmer with Logo" into images/logo-course-2/.

Run:  python3 scripts/make_logo2_diagrams.py            (all sections)
      python3 scripts/make_logo2_diagrams.py section_1  (one section)
Same look as the Course 1 diagrams (scripts/make_logo_diagrams.py, whose helpers this file uses): white background, Arial text,
thick lines, a 640 x 480 view box and text 20px or larger. Every diagram gets a <title>; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom.
"""
import json
import math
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


def flow_loop(cx, top, q, body, after, qw=300, col=AMBER, body_col=GREEN, size=21):
    """A pre-condition loop flowchart: the question diamond, yes down to the body box, an arrow back up to the question, no to the right."""
    o = [*diamond(cx, top + 55, qw, 110, q, col=col, size=size),
         arrow(f"M{cx} {top + 110}V{top + 160}", marker="g", color=GREEN[1]), text(cx + 14, top + 144, "yes", size=21, anchor="start", bold=True, fill=GREEN[1]),
         box(cx - 130, top + 162, 260, 58, body_col, rx=8), text(cx, top + 199, body, size=size, mono=True, bold=True, fill=body_col[1]),
         arrow(f"M{cx - 130} {top + 191}H{cx - qw / 2 - 40}V{top + 55}H{cx - qw / 2 - 6}"),
         arrow(f"M{cx + qw / 2} {top + 55}H{cx + qw / 2 + 50}V{top + 262}", marker="r", color=RED[1]), text(cx + qw / 2 + 58, top + 44, "no", size=21, anchor="start", bold=True, fill=RED[1]),
         box(cx + qw / 2 - 70, top + 264, 240, 54, BLUE, rx=8), text(cx + qw / 2 + 50, top + 299, after, size=size, mono=True, bold=True, fill=BLUE[1])]
    return o


def spiral_pts(start, grow, turn, x0, y0, scale, stop):
    """Corner points of a spiral drawn by WHILE [stop(len, x)] [FD :len RT turn MAKE "len :len + grow], from (x0, y0) facing up."""
    import math
    x, y, h, ln, pts, lx = 0.0, 0.0, 0.0, start, [(x0, y0)], 0.0
    while stop(ln, x):
        x += ln * math.sin(math.radians(h))
        y += ln * math.cos(math.radians(h))
        pts.append((round(x0 + x * scale, 1), round(y0 - y * scale, 1)))
        h += turn
        ln += grow
    return pts


def section_4():
    # ---- Lesson 1: REPEAT vs WHILE
    write("logo2-two-loops.svg", svg("Two kinds of loop. A count-controlled loop, REPEAT 4, runs exactly 4 times. A condition-controlled loop asks a question each time, such as YCOR < 100, goes round while the answer is yes and stops when it is no", [
        text(320, 34, "Two kinds of loop", size=27, bold=True),
        box(16, 56, 296, 340, BLUE, rx=14), box(328, 56, 296, 340, AMBER, rx=14),
        text(164, 92, "Count-controlled", size=23, bold=True, fill=BLUE[1]),
        *code_panel(40, 110, 248, 50, ["REPEAT 4 [ ... ]"], size=21),
        *[f'<circle cx="{58 + i * 64}" cy="214" r="24" fill="#ffffff" stroke="{BLUE[1]}" stroke-width="3"/>' for i in range(4)],
        *[text(58 + i * 64, 222, str(i + 1), size=24, bold=True, fill=BLUE[1]) for i in range(4)],
        *lines_of(164, 304, ["Runs exactly 4 times.", "You know the number", "before it starts."], size=20, gap=30, anchor="middle"),
        text(476, 92, "Condition-controlled", size=23, bold=True, fill=AMBER[1]),
        *diamond(476, 160, 236, 88, "YCOR < 100 ?", col=AMBER, size=21),
        f'<path d="M358 160C340 236 404 246 414 194" fill="none" stroke="{GREEN[1]}" stroke-width="4" marker-end="url(#g)"/>',
        text(346, 262, "yes: again", size=19, anchor="start", bold=True, fill=GREEN[1]),
        arrow("M476 204V236", marker="r", color=RED[1]), text(492, 230, "no: stop", size=19, anchor="start", bold=True, fill=RED[1]),
        *lines_of(476, 304, ["Asks a question", "each time round.", "Stops when it changes."], size=20, gap=30, anchor="middle"),
        text(320, 440, "REPEAT counts. WHILE asks.", size=24, bold=True),
    ]))
    write("logo2-while-flow.svg", svg("A flowchart for WHILE [YCOR < 100] [FD 30]. The question asks if YCOR is less than 100. If yes, FD 30 runs and the arrow goes back to the question. If no, the loop ends and PRINT YCOR runs", [
        text(320, 30, "How WHILE works", size=26, bold=True),
        *flow_loop(290, 50, "YCOR < 100 ?", "FD 30", "PRINT YCOR", qw=270),
        *code_panel(30, 384, 330, 50, ["WHILE [YCOR < 100] [FD 30]"], size=19, pad=12),
    ]))
    sq = [(120, 330), (120, 240), (210, 240), (210, 330)]
    write("logo2-repeat-as-while.svg", svg("The same square written two ways. REPEAT 4 counts for you. The WHILE version uses a counter that starts at 0 and goes up by 1 each time. When it reaches 4, the question :n < 4 is false and the loop stops", [
        text(320, 34, "The same square, two ways", size=26, bold=True),
        *code_panel(16, 60, 290, 50, ["REPEAT 4 [FD 60 RT 90]"], size=19, pad=12),
        *code_panel(16, 124, 608, 84, ["MAKE \"n 0", "WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]"], size=19, pad=12),
        path(sq, color=BLUE[1], width=6, close=True), turtle(120, 330, 0, s=1.3),
        text(330, 82, "counts for you", size=20, anchor="start", bold=True, fill=BLUE[1]),
        text(330, 248, ":n each time round", size=21, anchor="start", bold=True),
        *[box(330 + i * 56, 262, 46, 46, GREEN if i < 4 else RED, rx=8) for i in range(5)],
        *[text(353 + i * 56, 294, str(i), size=23, bold=True, fill=(GREEN if i < 4 else RED)[1]) for i in range(5)],
        text(330, 344, "0 to 3: draw a side, add 1", size=20, anchor="start", fill=GREEN[1], bold=True),
        text(330, 374, "4: 4 < 4 is false, stop", size=20, anchor="start", fill=RED[1], bold=True),
        text(320, 446, "Forget to add 1, and the loop never stops.", size=22, bold=True, fill=RED[1]),
    ]))

    # ---- Lesson 2: WHILE
    sp = spiral_pts(5, 5, 90, 300, 215, 1.95, lambda ln, x: ln < 150)
    write("logo2-while-spiral.svg", svg("A square spiral. The first line is 5 long, then 10, then 15, and each line is 5 longer than the one before. The loop asks :len < 150 before each line, and stops when :len reaches 150", [
        text(320, 30, "A spiral that grows", size=26, bold=True),
        paper(130, 50, 340, 330), path(sp, color=PURPLE[1], width=3.5), turtle(sp[-1][0], sp[-1][1], 0, s=1.2),
        text(486, 96, "Each line is", size=20, anchor="start", bold=True), text(486, 124, "5 longer:", size=20, anchor="start", bold=True),
        text(486, 156, "5, 10, 15", size=20, anchor="start", mono=True, bold=True, fill=PURPLE[1]),
        text(16, 96, "Before each", size=20, anchor="start", bold=True), text(16, 124, "line, ask:", size=20, anchor="start", bold=True),
        text(16, 156, ":len < 150 ?", size=20, anchor="start", mono=True, bold=True, fill=AMBER[1]),
        *code_panel(16, 396, 608, 66, ["WHILE [:len < 150] [FD :len RT 90 MAKE \"len :len + 5]"], size=18, pad=12),
    ]))
    k = 1.0
    se = spiral_pts(10, 10, 90, 300, 244, k, lambda ln, x: x < 140)
    write("logo2-spiral-edge.svg", svg("A square spiral with a red line at x = 140. The loop WHILE [XCOR < 140] keeps drawing while the turtle is left of the line. The last line takes the turtle to x = 140, the question becomes false and the spiral stops", [
        text(320, 30, "Stop at the edge", size=26, bold=True),
        paper(144, 52, 330, 356), path(se, color=PURPLE[1], width=3.5),
        line(300 + 140 * k, 56, 300 + 140 * k, 404, color=RED[1], width=5), text(300 + 140 * k + 12, 390, "x = 140", size=21, anchor="start", bold=True, fill=RED[1]),
        turtle(se[-1][0], se[-1][1], 180, s=1.2),
        f'<circle cx="300" cy="244" r="7" fill="{GREEN[1]}"/>',
        *code_panel(40, 418, 560, 48, ["WHILE [XCOR < 140] [ ... ]"], size=20, pad=11),
    ]))
    write("logo2-infinite-loop.svg", svg("An infinite loop. WHILE [:len < 150] [FD :len RT 90] has no line that changes :len. :len stays 5, so :len < 150 is always true and the loop goes round forever. The fix is to add MAKE \"len :len + 5 inside the loop", [
        text(320, 32, "A loop that never stops", size=26, bold=True),
        *code_panel(16, 54, 608, 50, ["WHILE [:len < 150] [FD :len RT 90]"], size=20, pad=12),
        rect_path(250, 150, 60, 60, color=RED[1], width=6),
        f'<path d="M210 180A70 70 0 1 1 280 250" fill="none" stroke="{RED[1]}" stroke-width="4" marker-end="url(#r)"/>',
        text(390, 160, ":len stays 5", size=22, anchor="start", bold=True),
        text(390, 196, ":len < 150 is", size=22, anchor="start", bold=True), text(390, 230, "always true", size=22, anchor="start", bold=True, fill=RED[1]),
        text(320, 300, "round and round, forever", size=22, bold=True, fill=RED[1]),
        box(40, 330, 560, 120, GREEN, rx=14), text(320, 366, "The fix: change :len inside the loop", size=22, bold=True, fill=GREEN[1]),
        *code_panel(70, 382, 500, 50, ["MAKE \"len :len + 5"], size=21, pad=12),
    ]))

    # ---- Lesson 3: UNTIL
    xu = lambda v: 560 + v * 3.2
    write("logo2-until-home.svg", svg("The turtle walks home with UNTIL [XCOR >= 0] [FD 25]. It starts at x = -150 and moves right 25 at a time until XCOR >= 0 is true at x = 0. It took 6 moves", [
        text(320, 34, "Walk until you get home", size=26, bold=True),
        line(xu(-150) - 20, 210, xu(0) + 30, 210, color=LINE, width=4),
        *[f'<circle cx="{xu(v)}" cy="210" r="8" fill="{BLUE[1]}"/>' for v in range(-150, 0, 25)],
        *[arrow(f"M{xu(v) + 10} 184H{xu(v + 25) - 10}", marker="b", color=BLUE[1]) for v in range(-150, 0, 25)],
        *[text(xu(v), 248, str(v), size=19, bold=True) for v in range(-150, 1, 25)],
        f'<rect x="{xu(0) - 26}" y="120" width="52" height="40" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="3"/>',
        f'<path d="M{xu(0) - 34} 122L{xu(0)} 92L{xu(0) + 34} 122Z" fill="{GREEN[1]}"/>', text(xu(0), 282, "home", size=20, bold=True, fill=GREEN[1]),
        turtle(xu(0), 210, 90, s=1.5),
        text(320, 336, "Before each move, ask: XCOR >= 0 ?", size=22, bold=True),
        text(320, 370, "false, false ... true at 0: stop.", size=22, bold=True, fill=GREEN[1]),
        *code_panel(110, 398, 420, 50, ["UNTIL [XCOR >= 0] [FD 25]"], size=22),
    ]))
    pairs = [("<", ">="), (">", "<="), ("=", "<>")]
    write("logo2-while-until-pair.svg", svg("WHILE and UNTIL do the same job with opposite questions. UNTIL [XCOR >= 0] [FD 25] is the same as WHILE [XCOR < 0] [FD 25]. Opposite pairs of signs are < and >=, > and <=, and = and <>", [
        text(320, 34, "WHILE and UNTIL: flip the question", size=25, bold=True),
        *code_panel(40, 60, 560, 50, ["UNTIL [XCOR >= 0] [FD 25]"], size=22),
        text(320, 146, "does the same job as", size=22, bold=True, fill=LINE),
        *code_panel(40, 166, 560, 50, ["WHILE [XCOR < 0] [FD 25]"], size=22),
        text(320, 262, "Opposite signs", size=23, bold=True),
        *[box(70 + i * 176, 284, 148, 64, PURPLE, rx=10) for i in range(3)],
        *[text(144 + i * 176, 326, f"{a}   {b}", size=26, mono=True, bold=True, fill=PURPLE[1]) for i, (a, b) in enumerate(pairs)],
        text(320, 404, "UNTIL stops when its question is true.", size=21, bold=True),
        text(320, 438, "WHILE stops when its question is false.", size=21, bold=True),
    ]))
    def pre_post(x, title, first_q, col):
        o = [box(x, 52, 296, 400, col, rx=14), text(x + 148, 84, title, size=22, bold=True, fill=col[1])]
        q = [*diamond(x + 148, 0, 200, 76, "question?", col=AMBER, size=20)]
        cmd = [box(x + 58, 0, 180, 50, GREEN, rx=8), text(x + 148, 0, "commands", size=20, bold=True, fill=GREEN[1])]
        if first_q:
            o += [*diamond(x + 148, 150, 200, 76, "question?", col=AMBER, size=20), arrow(f"M{x + 148} 188V236"),
                  box(x + 58, 238, 180, 50, GREEN, rx=8), text(x + 148, 270, "commands", size=20, bold=True, fill=GREEN[1]),
                  arrow(f"M{x + 58} 263H{x + 28}V150H{x + 42}"), arrow(f"M{x + 248} 150H{x + 272}V320", marker="r", color=RED[1]),
                  text(x + 148, 360, "asks first:", size=20, bold=True), text(x + 148, 390, "can run zero times", size=20, bold=True, fill=RED[1])]
        else:
            o += [box(x + 58, 112, 180, 50, GREEN, rx=8), text(x + 148, 144, "commands", size=20, bold=True, fill=GREEN[1]), arrow(f"M{x + 148} 162V198"),
                  *diamond(x + 148, 238, 200, 76, "question?", col=AMBER, size=20),
                  arrow(f"M{x + 48} 238H{x + 28}V137H{x + 54}"), arrow(f"M{x + 148} 276V318", marker="r", color=RED[1]),
                  text(x + 148, 360, "asks at the end:", size=20, bold=True), text(x + 148, 390, "always runs once", size=20, bold=True, fill=GREEN[1])]
        return o
    write("logo2-pre-post.svg", svg("Two flowcharts. A pre-condition loop, like WHILE and Logo's UNTIL, asks its question before the commands, so it can run zero times. A post-condition loop, like pseudocode REPEAT ... UNTIL, runs the commands first and asks at the end, so it always runs at least once", [
        text(320, 32, "Pre-condition and post-condition loops", size=24, bold=True),
        *pre_post(16, "Pre-condition", True, BLUE), *pre_post(328, "Post-condition", False, PURPLE),
        text(164, 432, "WHILE, Logo UNTIL", size=19, mono=True, bold=True), text(476, 432, "REPEAT ... UNTIL", size=19, mono=True, bold=True),
    ]))

    # ---- Lesson 4: FOR
    write("logo2-for-counter.svg", svg("FOR [i 1 5] [PRINT :i]. The first list holds the name i, the start 1 and the end 5. The loop variable :i is 1, 2, 3, 4 and 5, one for each pass", [
        text(320, 34, "FOR counts for you", size=26, bold=True),
        *code_panel(150, 64, 340, 54, ["FOR [i 1 5] [PRINT :i]"], size=24),
        arrow("M232 186V128"), text(224, 200, "name", size=20, bold=True, anchor="end", fill=BLUE[1]),
        arrow("M259 236V128"), text(259, 262, "start", size=20, bold=True, fill=GREEN[1]),
        arrow("M286 186V128"), text(294, 200, "end", size=20, bold=True, anchor="start", fill=RED[1]),
        text(320, 316, "The loop variable :i, pass by pass:", size=21, bold=True),
        *[box(110 + i * 88, 336, 72, 64, BLUE, rx=10) for i in range(5)],
        *[text(146 + i * 88, 378, str(i + 1), size=28, bold=True, fill=BLUE[1]) for i in range(5)],
        text(320, 444, "Each pass prints :i, so the Output shows 1 to 5.", size=21, fill=LINE),
    ]))
    sizes = [20, 40, 60, 80, 100]
    k4 = 2.6
    write("logo2-for-step.svg", svg("FOR [size 20 100 20] draws five squares from the same corner with sides of 20, 40, 60, 80 and 100. The start is 20, the end is 100 and the step is 20", [
        text(320, 32, "Counting in steps of 20", size=26, bold=True),
        *code_panel(16, 52, 608, 50, ["FOR [size 20 100 20] [REPEAT 4 [FD :size RT 90]]"], size=19, pad=12),
        text(96, 136, "start 20", size=20, bold=True, fill=GREEN[1]), text(228, 136, "end 100", size=20, bold=True, fill=RED[1]), text(360, 136, "step 20", size=20, bold=True, fill=PURPLE[1]),
        *[rect_path(120, 440 - s * k4, s * k4, s * k4, color=[BLUE[1], GREEN[1], AMBER[1], PURPLE[1], RED[1]][i], width=4) for i, s in enumerate(sizes)],
        *[text(120 + s * k4 + 8, 440 - s * k4 + 22, str(s), size=20, anchor="start", bold=True, fill=[BLUE[1], GREEN[1], AMBER[1], PURPLE[1], RED[1]][i]) for i, s in enumerate(sizes)],
        turtle(120, 440, 0, s=1.2),
        text(530, 300, ":size is", size=21, bold=True), text(530, 332, "20, 40, 60,", size=21, bold=True), text(530, 364, "80, 100", size=21, bold=True),
    ]))
    write("logo2-for-countdown.svg", svg("A countdown with FOR [i 5 1 -1]. The loop variable goes 5, 4, 3, 2, 1, down by 1 each time because the step is -1. Then Lift off! is printed", [
        text(320, 34, "Counting down with a step of -1", size=26, bold=True),
        *code_panel(110, 60, 420, 50, ["FOR [i 5 1 -1] [PRINT :i]"], size=22),
        *[box(40 + i * 118, 160, 84, 84, AMBER, rx=42) for i in range(5)],
        *[text(82 + i * 118, 216, str(5 - i), size=40, bold=True, fill=AMBER[1]) for i in range(5)],
        *[text(141 + i * 118, 150, "-1", size=19, bold=True, fill=PURPLE[1]) for i in range(4)],
        *[arrow(f"M{126 + i * 118} 202H{156 + i * 118}") for i in range(4)],
        arrow("M320 262V310"),
        box(180, 314, 280, 70, GREEN, rx=14), text(320, 360, "Lift off!", size=32, bold=True, fill=GREEN[1]),
        text(320, 440, "Start big, end small, and use a negative step.", size=21, bold=True),
    ]))

    # ---- Lesson 5: random walks
    write("logo2-random-dice.svg", svg("RANDOM 6 gives 0, 1, 2, 3, 4 or 5, picked by chance. 1 + RANDOM 6 adds 1, so it gives 1 to 6, like a dice", [
        text(320, 34, "RANDOM picks a number by chance", size=26, bold=True),
        *code_panel(30, 62, 240, 50, ["RANDOM 6"], size=24),
        *[box(300 + i * 54, 62, 46, 50, BLUE, rx=8) for i in range(6)], *[text(323 + i * 54, 97, str(i), size=24, bold=True, fill=BLUE[1]) for i in range(6)],
        text(320, 152, "6 possible numbers, from 0 up to 5. Never 6!", size=21, bold=True, fill=LINE),
        arrow("M320 170V206"), text(336, 196, "add 1", size=20, anchor="start", bold=True, fill=PURPLE[1]),
        *code_panel(30, 214, 240, 50, ["1 + RANDOM 6"], size=24),
        *[box(300 + i * 54, 214, 46, 50, GREEN, rx=8) for i in range(6)], *[text(323 + i * 54, 249, str(i + 1), size=24, bold=True, fill=GREEN[1]) for i in range(6)],
        text(320, 304, "Now it is 1 to 6, like a dice.", size=21, bold=True, fill=LINE),
        box(230, 330, 120, 120, GREY, rx=18),
        *[f'<circle cx="{x}" cy="{y}" r="10" fill="{INK}"/>' for x, y in ((260, 360), (320, 360), (260, 390), (320, 390), (260, 420), (320, 420))],
        text(370, 400, "a dice roll", size=21, anchor="start", bold=True),
    ]))
    import random as _r
    rng = _r.Random(7)
    while True:   # a fixed walk that leaves the box after a good wander
        x = y = h = 0
        pts = [(0, 0)]
        while abs(x) <= 100 and abs(y) <= 100 and len(pts) < 400:
            dx, dy = {0: (0, 10), 90: (10, 0), 180: (0, -10), 270: (-10, 0)}[h]
            x, y = x + dx, y + dy
            pts.append((x, y))
            h = (h + 90 * rng.randrange(4)) % 360
        if 60 <= len(pts) <= 140 and abs(x) <= 110 and abs(y) <= 110:
            break
    k5 = 1.6
    wp = [(320 + a * k5, 236 - b * k5) for a, b in pts]
    write("logo2-random-walk.svg", svg("A random walk inside a box from -100 to 100. The turtle starts in the middle and moves 10 at a time, turning 0, 90, 180 or 270 degrees by chance. The loop stops when the turtle crosses the edge of the box", [
        text(320, 30, "A random walk", size=26, bold=True),
        paper(320 - 120 * k5, 236 - 120 * k5, 240 * k5, 240 * k5),
        rect_path(320 - 100 * k5, 236 - 100 * k5, 200 * k5, 200 * k5, color=RED[1], width=4),
        path(wp, color=PURPLE[1], width=3), f'<circle cx="320" cy="236" r="7" fill="{GREEN[1]}"/>', turtle(wp[-1][0], wp[-1][1], 0, s=1.1),
        text(16, 330, "red box:", size=19, anchor="start", bold=True, fill=RED[1]),
        text(16, 354, "-100 to 100", size=19, anchor="start", bold=True, fill=RED[1]),
        text(16, 236, "start", size=20, anchor="start", bold=True, fill=GREEN[1]), arrow("M76 230H308", color=GREEN[1], marker="g"),
        *code_panel(40, 432, 560, 40, ["UNTIL [OUTSIDE] [FD 10 RT 90 * RANDOM 4]"], size=18, pad=8),
    ]))
    write("logo2-two-rules.svg", svg("A loop with two stopping rules. The question is :steps < 200 AND NOT OUTSIDE. The walk goes on while it has taken fewer than 200 steps and is still inside the box. Leaving the box prints Escaped!. Reaching 200 steps prints Tired out", [
        text(320, 32, "Two stopping rules", size=26, bold=True),
        box(40, 54, 560, 100, AMBER, rx=14), text(320, 92, "Keep walking while", size=22, bold=True, fill=AMBER[1]),
        text(320, 128, ":steps < 200 AND NOT OUTSIDE", size=22, mono=True, bold=True),
        arrow("M180 154V206", marker="r", color=RED[1]), arrow("M460 154V206", marker="r", color=RED[1]),
        box(30, 210, 290, 130, GREEN, rx=14), box(330, 210, 280, 130, PURPLE, rx=14),
        text(175, 246, "Rule 1", size=22, bold=True, fill=GREEN[1]), text(175, 280, "the turtle is outside", size=20, bold=True),
        text(175, 318, "Escaped!", size=24, mono=True, bold=True, fill=GREEN[1]),
        text(470, 246, "Rule 2", size=22, bold=True, fill=PURPLE[1]), text(470, 280, "200 steps taken", size=20, bold=True),
        text(470, 318, "Tired out", size=24, mono=True, bold=True, fill=PURPLE[1]),
        text(320, 396, "Either rule ends the loop.", size=23, bold=True),
        text(320, 432, "Rule 2 makes sure the loop always ends.", size=21, fill=LINE),
    ]))

    # ---- Lesson 6: READWORD
    def stage(y, n, label, col, inner):
        return [f'<circle cx="40" cy="{y + 30}" r="20" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>', text(40, y + 38, str(n), size=22, bold=True, fill=col[1]),
                text(76, y + 38, label, size=20, anchor="start", bold=True), *inner]
    write("logo2-readword-flow.svg", svg("How READWORD works. 1: PRINT asks the question. 2: READWORD waits while the user types Sam and presses Enter. 3: MAKE stores Sam in :name. 4: PRINT SE [Hello] :name shows Hello Sam", [
        text(320, 32, "How READWORD works", size=26, bold=True),
        *stage(54, 1, "Ask", BLUE, [box(250, 54, 370, 60, GREY, rx=8), text(270, 92, "What is your name?", size=21, anchor="start", mono=True)]),
        *stage(150, 2, "Wait for typing", AMBER, [box(250, 150, 370, 60, AMBER, rx=8), text(270, 188, "Sam", size=24, anchor="start", mono=True, bold=True),
                                                  box(510, 160, 96, 40, GREY, rx=6), text(558, 187, "Enter", size=18, bold=True)]),
        *stage(246, 3, "Store it", PURPLE, [box(250, 246, 160, 60, PURPLE, rx=8), text(330, 284, ":name", size=22, mono=True, bold=True, fill=PURPLE[1]),
                                           arrow("M416 276H450"), box(456, 246, 164, 60, GREY, rx=8), text(538, 284, "Sam", size=24, mono=True, bold=True)]),
        *stage(342, 4, "Use it", GREEN, [box(250, 342, 370, 60, GREY, rx=8), text(270, 380, "Hello Sam", size=22, anchor="start", mono=True, bold=True, fill=GREEN[1])]),
        text(320, 452, "MAKE \"name READWORD  does steps 2 and 3.", size=20, bold=True, fill=LINE),
    ]))
    write("logo2-input-size.svg", svg("One program, different inputs. The program asks How big? and draws a square with sides of :size. When the user types 40 it draws a small square. When the user types 120 it draws a big square", [
        text(320, 32, "Same code, different input", size=26, bold=True),
        *code_panel(90, 52, 460, 50, ["REPEAT 4 [FD :size RT 90]"], size=21),
        box(16, 120, 296, 340, GREY, rx=12), box(328, 120, 296, 340, GREY, rx=12),
        text(164, 156, "User types 40", size=22, bold=True, fill=BLUE[1]), text(476, 156, "User types 120", size=22, bold=True, fill=GREEN[1]),
        rect_path(124, 380 - 40 * 1.7, 40 * 1.7, 40 * 1.7, color=BLUE[1], width=5), turtle(124, 380, 0, s=1.1),
        rect_path(374, 432 - 120 * 1.7, 120 * 1.7, 120 * 1.7, color=GREEN[1], width=5), turtle(374, 432, 0, s=1.1),
    ]))
    write("logo2-validation-loop.svg", svg("A validation loop. The program reads a size. A WHILE loop asks if :size < 10 OR :size > 150. If yes, it prints Please type 10 to 150 and reads the size again. If no, the size is in range and the square is drawn", [
        text(320, 28, "A validation loop", size=26, bold=True),
        box(180, 42, 220, 46, BLUE, rx=8), text(290, 73, "read :size", size=21, bold=True, fill=BLUE[1]), arrow("M290 88V104"),
        *diamond(290, 160, 380, 108, ":size < 10 OR :size > 150 ?", size=18),
        arrow("M290 214V250", marker="g", color=GREEN[1]), text(304, 240, "yes: not in range", size=19, anchor="start", bold=True, fill=GREEN[1]),
        box(140, 252, 300, 46, AMBER, rx=8), text(290, 282, "Please type 10 to 150", size=19, mono=True, bold=True, fill=AMBER[1]),
        arrow("M290 298V318"), box(180, 320, 220, 46, AMBER, rx=8), text(290, 351, "read :size again", size=20, bold=True, fill=AMBER[1]),
        arrow("M180 343H70V160H96"), text(14, 250, "ask", size=18, anchor="start", bold=True, fill=LINE), text(14, 274, "again", size=18, anchor="start", bold=True, fill=LINE),
        arrow("M480 160H560V400", marker="r", color=RED[1]), text(570, 150, "no", size=20, anchor="start", bold=True, fill=RED[1]),
        box(440, 404, 190, 56, GREEN, rx=8), text(535, 430, "in range:", size=18, bold=True, fill=GREEN[1]), text(535, 452, "draw the square", size=18, bold=True, fill=GREEN[1]),
    ]))

    # ---- Lesson 7: Guess my number
    write("logo2-guess-plan.svg", svg("A flowchart for Guess my number. Choose the secret and set :guess to 0. A WHILE loop asks if :guess is not equal to :secret. If yes, read a guess and print Too high or Too low, then ask again. If no, print You got it!", [
        text(320, 28, "Guess my number: the plan", size=26, bold=True),
        box(170, 42, 240, 44, BLUE, rx=8), text(290, 71, "choose :secret", size=20, bold=True, fill=BLUE[1]), arrow("M290 86V98"),
        box(170, 100, 240, 44, BLUE, rx=8), text(290, 129, "MAKE \"guess 0", size=20, mono=True, bold=True, fill=BLUE[1]), arrow("M290 144V156"),
        *diamond(290, 204, 300, 92, ":guess <> :secret ?", size=19),
        arrow("M290 250V272", marker="g", color=GREEN[1]), text(304, 266, "yes", size=19, anchor="start", bold=True, fill=GREEN[1]),
        box(170, 274, 240, 44, AMBER, rx=8), text(290, 303, "read :guess", size=20, bold=True, fill=AMBER[1]), arrow("M290 318V332"),
        box(130, 334, 320, 44, AMBER, rx=8), text(290, 363, "Too high or Too low", size=20, bold=True, fill=AMBER[1]),
        arrow("M130 356H60V204H136"),
        arrow("M440 204H560V400", marker="r", color=RED[1]), text(572, 194, "no", size=20, anchor="start", bold=True, fill=RED[1]),
        box(460, 404, 170, 50, GREEN, rx=8), text(545, 436, "You got it!", size=20, bold=True, fill=GREEN[1]),
    ]))
    tests = [("50", "Too high", "1 to 49 left", RED), ("25", "Too low", "26 to 49 left", BLUE), ("37", "You got it!", "found it", GREEN)]
    body = [f'<rect x="16" y="88" width="608" height="44" fill="{GREY[0]}" stroke="#94a3b8" stroke-width="2"/>',
            text(80, 118, "Guess", size=21, bold=True, fill=LINE), text(260, 118, "Expected", size=21, bold=True, fill=LINE), text(500, 118, "What is left", size=21, bold=True, fill=LINE)]
    for i, (g, e, left, col) in enumerate(tests):
        y = 132 + i * 60
        body += [f'<rect x="16" y="{y}" width="608" height="60" fill="{"#ffffff" if i % 2 else "#f8fafc"}" stroke="#cbd5e1" stroke-width="2"/>',
                 text(80, y + 39, g, size=24, mono=True, bold=True), text(260, y + 39, e, size=22, mono=True, bold=True, fill=col[1]), text(500, y + 39, left, size=20, fill=LINE)]
    write("logo2-guess-test.svg", svg("A test plan with the fixed test value 37. Guess 50 should give Too high. Guess 25 should give Too low. Guess 37 should give You got it!. Each guess about halves the numbers that are left", [
        text(320, 32, "A test plan for secret = 37", size=26, bold=True),
        text(320, 66, "a fixed test value, so you know the answers", size=20, fill=LINE),
        *body,
        text(320, 368, "Guess in the middle each time.", size=22, bold=True),
        text(320, 402, "Each guess cuts what is left about in half,", size=21),
        text(320, 434, "so 7 guesses are always enough for 1 to 100.", size=21),
    ]))


LOGO_COL = {"red": "#dc2626", "orange": "#f97316", "yellow": "#facc15", "green": "#16a34a", "blue": "#2563eb", "magenta": "#c026d3"}


def cells(x, y, items, cw=96, h=60, col=BLUE, size=24, index=True, fills=None, sw=3, idx_size=21, start=1):
    """A list drawn as a row of boxes. Item numbers sit in small circles under the boxes."""
    o = []
    for i, it in enumerate(items):
        cx = x + i * cw
        f = fills[i] if fills else col[0]
        o.append(f'<rect x="{cx}" y="{y}" width="{cw}" height="{h}" fill="{f}" stroke="{col[1]}" stroke-width="{sw}"/>')
        o.append(text(cx + cw / 2, y + h / 2 + size * 0.36, str(it), size=size, mono=True, bold=True, fill=INK))
        if index:
            o.append(f'<circle cx="{cx + cw / 2}" cy="{y + h + 26}" r="16" fill="#ffffff" stroke="{LINE}" stroke-width="2.5"/>')
            o.append(text(cx + cw / 2, y + h + 33, str(i + start), size=idx_size, bold=True, fill=LINE))
    return o


def bars(x0, base, vals, scale, bw=30, gap=50, cols=None, size=1):
    o = [line(x0 - 36, base, x0 + (len(vals) - 1) * gap + 36, base, color=INK, width=4)]
    for i, v in enumerate(vals):
        cx = x0 + i * gap
        c = cols[i] if cols else BLUE[1]
        o.append(f'<rect x="{cx - bw / 2}" y="{base - v * scale}" width="{bw}" height="{v * scale}" fill="{c}"/>')
    return o


def section_5():
    # ---- Lesson 1: What is a list?
    write("logo2-list-boxes.svg", svg("A variable holds one value, like :size holding 50. A list holds many values in a row of boxes. The list :colours holds red, orange and yellow, in boxes numbered 1, 2 and 3", [
        text(320, 34, "A list is a row of boxes", size=27, bold=True),
        text(40, 100, ":size", size=24, mono=True, bold=True, anchor="start"),
        box(140, 70, 110, 56, BLUE, rx=6), text(195, 108, "50", size=26, mono=True, bold=True),
        text(280, 106, "a variable holds one value", size=21, anchor="start", fill=LINE),
        f'<line x1="30" y1="160" x2="610" y2="160" stroke="#cbd5e1" stroke-width="3"/>',
        text(40, 214, ":colours", size=24, mono=True, bold=True, anchor="start"),
        *cells(40, 236, ["red", "orange", "yellow"], cw=150, h=64, col=GREEN, size=26, fills=[GREEN[0]] * 3),
        text(500, 262, "a list holds", size=21, anchor="start", fill=LINE), text(500, 290, "many values", size=21, anchor="start", fill=LINE),
        text(40, 366, "item numbers", size=21, fill=LINE, bold=True, anchor="start"),
        *code_panel(40, 384, 560, 52, ["MAKE \"colours [red orange yellow]"], size=21, pad=12),
        text(320, 464, "One name, three items.", size=23, bold=True),
    ]))
    rows = [("tick", "[red orange yellow]", "spaces between items"), ("tick", "[40 90 65]", "numbers work too"), ("tick", "[]", "an empty list"),
            ("cross", "red orange yellow", "no square brackets"), ("cross", "[red, orange, yellow]", "commas stick on")]
    body = [text(320, 34, "How to write a list", size=27, bold=True)]
    for i, (kind, code, note) in enumerate(rows):
        y = 62 + i * 68
        body.append(tick(38, y + 27) if kind == "tick" else cross(38, y + 27))
        body += code_panel(70, y, 310, 54, [[(code, C_TEXT)]], size=21, pad=12)
        body.append(text(396, y + 34, note, size=19, anchor="start", fill=GREEN[1] if kind == "tick" else RED[1], bold=True))
    body.append(text(320, 432, "Square brackets, spaces, no commas.", size=23, bold=True))
    write("logo2-list-writing.svg", svg("How to write a list. Use square brackets and spaces between the items, for words or numbers. An empty list is two brackets with nothing between them. Leaving out the brackets, or adding commas, is wrong", body))
    body = [text(320, 34, "Why use a list?", size=27, bold=True), box(16, 56, 290, 372, RED, rx=14), box(334, 56, 290, 372, GREEN, rx=14),
            text(161, 92, "5 variables", size=23, bold=True, fill=RED[1]), text(479, 92, "1 list", size=23, bold=True, fill=GREEN[1])]
    for i, v in enumerate([40, 90, 65, 30, 80]):
        y = 108 + i * 52
        body += [text(52, y + 32, f"s{i + 1}", size=22, mono=True, bold=True, anchor="start"), box(112, y, 150, 42, BLUE, rx=6), text(187, y + 30, str(v), size=24, mono=True, bold=True)]
    body += [text(479, 138, ":scores", size=23, mono=True, bold=True), *cells(350, 156, [40, 90, 65, 30, 80], cw=52, h=58, col=GREEN, size=21, idx_size=19),
             *code_panel(346, 280, 266, 70, ["MAKE \"scores", "  [40 90 65 30 80]"], size=17, pad=10),
             *lines_of(479, 388, ["One name keeps", "all the values together."], size=20, gap=28, anchor="middle"),
             text(161, 400, "Five names to remember.", size=20, fill=RED[1], bold=True)]
    write("logo2-list-vs-variables.svg", svg("Five separate variables for five scores, compared with one list called :scores that keeps all five scores together under a single name", body))

    # ---- Lesson 2: FIRST, LAST, ITEM, COUNT
    items = ["red", "orange", "yellow", "green"]
    body = [text(320, 34, "FIRST and LAST", size=27, bold=True), text(70, 92, ":colours", size=22, mono=True, bold=True, anchor="start"),
            *cells(70, 112, items, cw=120, h=62, col=GREEN, size=23, fills=[GREEN[0]] * 4, index=False),
            arrow("M130 236V186", marker="g", color=GREEN[1]), arrow("M430 236V186", marker="r", color=RED[1]),
            text(130, 266, "FIRST", size=23, bold=True, fill=GREEN[1]), text(430, 266, "LAST", size=23, bold=True, fill=RED[1]),
            *code_panel(40, 304, 270, 50, ["PRINT FIRST :colours"], size=18, pad=10), *code_panel(330, 304, 270, 50, ["PRINT LAST :colours"], size=18, pad=10),
            *out_panel(40, 372, 270, 62, ["red"], size=22), *out_panel(330, 372, 270, 62, ["green"], size=22)]
    write("logo2-first-last.svg", svg("FIRST gives the first item of a list and LAST gives the last item. For the list :colours holding red, orange, yellow and green, FIRST gives red and LAST gives green", body))
    body = [text(320, 34, "ITEM: pick by number", size=27, bold=True), text(70, 92, ":colours", size=22, mono=True, bold=True, anchor="start"),
            *cells(70, 112, items, cw=120, h=62, col=GREEN, size=23, fills=[GREEN[0]] * 4, idx_size=23),
            arrow("M310 330V236", marker="b", color=BLUE[1]), *code_panel(160, 340, 300, 50, ["ITEM 3 :colours"], size=21, pad=12),
            text(296, 296, "item number 3", size=21, bold=True, fill=BLUE[1], anchor="end"), text(328, 296, "gives yellow", size=21, bold=True, fill=BLUE[1], anchor="start"),
            box(40, 410, 560, 52, AMBER, rx=10), text(320, 444, "Items are numbered from 1, not from 0.", size=22, bold=True, fill=AMBER[1])]
    write("logo2-item-index.svg", svg("ITEM 3 :colours gives the third item of the list, yellow. The items are numbered 1, 2, 3 and 4. Item numbers start at 1, not at 0", body))
    body = [text(320, 34, "COUNT: how many items?", size=27, bold=True), *cells(40, 66, [5, 8, 3, 9, 6], cw=100, h=58, col=BLUE, size=25, idx_size=21),
            f'<path d="M40 190V204H540V190" fill="none" stroke="{BLUE[1]}" stroke-width="4"/>', text(290, 238, "COUNT :scores gives 5", size=24, bold=True, fill=BLUE[1]),
            f'<line x1="30" y1="262" x2="610" y2="262" stroke="#cbd5e1" stroke-width="3"/>', text(320, 298, "A random item from any list", size=23, bold=True),
            *code_panel(40, 316, 560, 86, ["MAKE \"pick 1 + RANDOM COUNT :colours", "SETPC ITEM :pick :colours"], size=19, pad=12),
            text(320, 440, "RANDOM COUNT gives 0 to COUNT - 1. Add 1 to get 1 to COUNT.", size=19, fill=LINE, bold=True)]
    write("logo2-count.svg", svg("COUNT gives the number of items in a list: COUNT :scores is 5 for a list of five numbers. To pick a random item, make :pick equal to 1 plus RANDOM COUNT of the list, then use ITEM :pick of the list", body))

    # ---- Lesson 3: FOREACH
    body = [text(320, 34, "FOREACH: one pass per item", size=27, bold=True), *code_panel(30, 58, 580, 52, ["FOREACH [red orange yellow] [ ... ]"], size=21, pad=12)]
    body += [f'<rect x="30" y="132" width="580" height="44" fill="{GREY[0]}" stroke="#94a3b8" stroke-width="2"/>', text(110, 162, "Pass", size=21, bold=True, fill=LINE),
             text(310, 162, "? is the item", size=21, bold=True, fill=LINE), text(510, 162, "# is its number", size=21, bold=True, fill=LINE)]
    for i, (c, n) in enumerate([("red", 1), ("orange", 2), ("yellow", 3)]):
        y = 176 + i * 58
        body += [f'<rect x="30" y="{y}" width="580" height="58" fill="{"#ffffff" if i % 2 else "#f8fafc"}" stroke="#cbd5e1" stroke-width="2"/>', text(110, y + 38, str(n), size=24, bold=True),
                 f'<circle cx="266" cy="{y + 29}" r="14" fill="{LOGO_COL[c]}"/>', text(300, y + 38, c, size=24, mono=True, bold=True, anchor="start"), text(510, y + 38, str(n), size=24, mono=True, bold=True)]
    body += [text(320, 400, "The commands in the second [ ] run once for each item.", size=21, bold=True), text(320, 434, "Three items means three passes.", size=21, fill=LINE)]
    write("logo2-foreach-flow.svg", svg("FOREACH goes through a list one item at a time. On pass 1 the question mark stands for red and the hash for 1. On pass 2 it is orange and 2. On pass 3 it is yellow and 3", body))
    names = ["red", "orange", "yellow", "green", "blue", "magenta"]
    body = [text(320, 34, "A colour palette", size=27, bold=True), *code_panel(20, 56, 600, 80, ["FOREACH :colours [", "  SETPC ? SWATCH PU RT 90 FD 40 LT 90 PD]"], size=18, pad=12)]
    for i, c in enumerate(names):
        x = 40 + i * 96
        body += [f'<rect x="{x}" y="196" width="72" height="72" fill="{LOGO_COL[c]}" stroke="{INK}" stroke-width="3"/>', text(x + 36, 304, c, size=19, mono=True, bold=True)]
    body += [text(320, 360, "One list, six colours, six swatches.", size=24, bold=True), text(320, 398, "SWATCH draws and fills one square.", size=21, fill=LINE),
             text(320, 432, "Add a colour to the list to get one more swatch.", size=21, fill=LINE)]
    write("logo2-palette.svg", svg("A colour palette drawn with FOREACH. The list has red, orange, yellow, green, blue and magenta, and FOREACH sets the pen colour to each item and draws one filled square, so there are six swatches in a row", body))

    # ---- Lesson 4: FPUT and LPUT
    body = [text(320, 34, "LPUT adds to the end", size=27, bold=True), text(30, 92, ":scores", size=21, mono=True, bold=True, anchor="start"),
            *cells(30, 104, [40, 90], cw=90, h=56, col=BLUE, size=24, idx_size=19), box(250, 104, 90, 56, GREEN, rx=4), text(295, 140, "65", size=24, mono=True, bold=True),
            text(230, 140, "+", size=30, bold=True, fill=LINE), arrow("M400 176V248", marker="g", color=GREEN[1], width=5), text(418, 220, "LPUT", size=23, bold=True, fill=GREEN[1], anchor="start"),
            text(30, 260, "a NEW list", size=21, bold=True, fill=GREEN[1], anchor="start"), *cells(30, 272, [40, 90, 65], cw=90, h=56, col=GREEN, size=24, fills=[GREEN[0]] * 3, idx_size=19),
            *code_panel(20, 392, 600, 54, ["MAKE \"scores LPUT 65 :scores"], size=21, pad=12),
            text(320, 470, "LPUT makes a new list. MAKE keeps it.", size=22, bold=True, fill=AMBER[1])]
    write("logo2-lput.svg", svg("LPUT 65 :scores makes a new list with 65 added at the end: 40 90 65. LPUT does not change the old list, so use MAKE to keep the new one", body))
    body = [text(320, 34, "FPUT adds to the front", size=27, bold=True), text(30, 92, "item", size=21, anchor="start", fill=LINE, bold=True),
            box(30, 104, 90, 56, GREEN, rx=4), text(75, 140, "40", size=24, mono=True, bold=True), *cells(180, 104, [90, 65], cw=90, h=56, col=BLUE, size=24, index=False),
            text(180, 92, ":scores", size=21, mono=True, bold=True, anchor="start"), text(150, 140, "+", size=30, bold=True, fill=LINE),
            arrow("M400 176V232", marker="g", color=GREEN[1], width=5), text(418, 212, "FPUT", size=23, bold=True, fill=GREEN[1], anchor="start"),
            text(30, 230, "a NEW list", size=21, bold=True, fill=GREEN[1], anchor="start"), *cells(30, 242, [40, 90, 65], cw=90, h=56, col=GREEN, size=24, fills=[GREEN[0]] * 3, idx_size=19),
            *code_panel(20, 372, 600, 54, ["MAKE \"scores FPUT 40 :scores"], size=21, pad=12),
            text(320, 456, "FPUT is front. LPUT is last.", size=22, bold=True, fill=AMBER[1])]
    write("logo2-fput.svg", svg("FPUT 40 :scores makes a new list with 40 added at the front: 40 90 65. FPUT means first put and LPUT means last put", body))
    stages = [("start", [], "MAKE \"sizes []"), ("pass 1", [20], "REPCOUNT = 1"), ("pass 2", [20, 40], "REPCOUNT = 2"), ("pass 3", [20, 40, 60], "REPCOUNT = 3")]
    body = [text(320, 34, "Build a list in a loop", size=27, bold=True), *code_panel(30, 54, 580, 112, ["MAKE \"sizes []", "REPEAT 3 [MAKE \"n REPCOUNT * 20", "          MAKE \"sizes LPUT :n :sizes]"], size=18, pad=10)]
    for i, (lab, vals, note) in enumerate(stages):
        y = 186 + i * 62
        body += [text(30, y + 38, lab, size=21, bold=True, anchor="start", fill=LINE), *(cells(140, y, vals, cw=70, h=50, col=GREEN, size=22, index=False, fills=[GREEN[0]] * len(vals)) if vals else [text(150, y + 36, "[ ] empty", size=22, mono=True, bold=True, anchor="start", fill=LINE)]),
                 text(610, y + 36, note, size=18, anchor="end", fill=LINE)]
    body.append(text(320, 466, "Each pass adds one item to the end.", size=22, bold=True))
    write("logo2-build-loop.svg", svg("Building a list in a loop. The list starts empty. On pass 1 the loop adds 20, on pass 2 it adds 40 and on pass 3 it adds 60, so the list grows to 20 40 60", body))

    # ---- Lesson 5: Data to pictures
    vals = [40, 90, 65, 30, 80]
    body = [text(320, 34, "Data becomes a picture", size=27, bold=True), *code_panel(160, 50, 320, 48, ["FOREACH :data [BAR ?]"], size=20, pad=12), *cells(110, 114, vals, cw=84, h=52, col=BLUE, size=24, index=False)]
    for i, v in enumerate(vals):
        cx = 152 + i * 84
        body.append(arrow(f"M{cx} 174V194", color=LINE, width=3))
    body += [*bars(152, 436, vals, 2.3, bw=44, gap=84), *[text(152 + i * 84, 466, str(v), size=21, mono=True, bold=True) for i, v in enumerate(vals)]]
    write("logo2-data-to-bars.svg", svg("A list of numbers, 40 90 65 30 80, becomes a bar chart. Each number is the height of one bar, drawn by FOREACH and a BAR procedure", body))
    body = [text(320, 34, "A scale factor", size=27, bold=True), box(16, 56, 296, 372, RED, rx=14), box(328, 56, 296, 372, GREEN, rx=14),
            text(164, 92, "BAR ?", size=23, mono=True, bold=True, fill=RED[1]), text(476, 92, "BAR ? * 10", size=23, mono=True, bold=True, fill=GREEN[1]),
            *bars(70, 330, [4, 9, 6], 2.0, bw=40, gap=80), *bars(390, 330, [4, 9, 6], 20.0, bw=40, gap=80),
            text(164, 364, "data: 4 9 6", size=21, anchor="middle", fill=LINE), text(476, 364, "data: 4 9 6", size=21, anchor="middle", fill=LINE),
            text(164, 404, "too small to read", size=21, bold=True, fill=RED[1]), text(476, 404, "scale 10: clear", size=21, bold=True, fill=GREEN[1])]
    write("logo2-bar-scale.svg", svg("A scale factor. With the data 4, 9 and 6, BAR ? draws bars that are far too small. BAR ? times 10 uses a scale of 10 and draws bars that are easy to see", body))
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    body = [text(320, 34, "Labels from a second list", size=27, bold=True), text(20, 88, ":days", size=21, mono=True, bold=True, anchor="start"), *cells(110, 56, days, cw=84, h=48, col=GREEN, size=21, fills=[GREEN[0]] * 5, idx_size=19)]
    body += bars(152, 356, [30, 42, 36, 28, 46], 4.2, bw=44, gap=84)
    for i, d in enumerate(days):
        body += [text(152 + i * 84, 388, d, size=22, bold=True), text(152 + i * 84, 418, f"# = {i + 1}", size=18, fill=LINE)]
    body.append(text(320, 452, "LABEL ITEM # :days uses the pass number to pick the day.", size=19, bold=True, fill=GREEN[1]))
    write("logo2-bar-labels.svg", svg("Labels from a second list. The list :days holds Mon, Tue, Wed, Thu and Fri. On each pass of FOREACH, the hash symbol is the pass number, so ITEM # :days gives the day name to write under that bar", body))

    # ---- Lesson 6: weather chart
    data = [14, 18, 21, 17, 25]
    rows = [("1", "14", "0", "14", True), ("2", "18", "14", "18", True), ("3", "21", "18", "21", True), ("4", "17", "21", "21", False), ("5", "25", "21", "25", True)]
    body = [text(320, 34, "Finding the highest value", size=27, bold=True), *code_panel(20, 52, 600, 82, ["MAKE \"best 0", "FOREACH :temps [IF ? > :best [MAKE \"best ?]]"], size=19, pad=12)]
    body += [f'<rect x="20" y="152" width="600" height="42" fill="{GREY[0]}" stroke="#94a3b8" stroke-width="2"/>', text(80, 181, "Pass", size=20, bold=True, fill=LINE), text(190, 181, "?", size=20, bold=True, fill=LINE),
             text(330, 181, ":best before", size=20, bold=True, fill=LINE), text(500, 181, ":best after", size=20, bold=True, fill=LINE)]
    for i, (p, q, b0, b1, changed) in enumerate(rows):
        y = 194 + i * 46
        body += [f'<rect x="20" y="{y}" width="600" height="46" fill="{"#ffffff" if i % 2 else "#f8fafc"}" stroke="#cbd5e1" stroke-width="2"/>', text(80, y + 32, p, size=22, bold=True), text(190, y + 32, q, size=22, mono=True, bold=True),
                 text(330, y + 32, b0, size=22, mono=True, bold=True), text(500, y + 32, b1, size=22, mono=True, bold=True, fill=GREEN[1] if changed else LINE)]
    body += [text(320, 458, "Pass 4: 17 is not more than 21, so :best stays 21.", size=20, bold=True, fill=LINE)]
    write("logo2-find-highest.svg", svg("Finding the highest value in a list. :best starts at 0. For each item, if the item is more than :best, :best is changed to the item. For the list 14 18 21 17 25, :best becomes 14, 18, 21, stays 21, then becomes 25", body))
    body = [text(320, 34, "Plan the weather chart", size=27, bold=True)]
    jobs = [("1  Data", "two lists: temps and days", BLUE), ("2  Bars", "FOREACH and BAR", GREEN), ("3  Labels", "CAPTION ITEM # :days", AMBER), ("4  Highest", "find :best, bar in red", RED)]
    for i, (h, d, col) in enumerate(jobs):
        y = 62 + i * 92
        body += [box(30, y, 580, 70, col, rx=12), text(52, y + 31, h, size=24, bold=True, anchor="start", fill=col[1]), text(52, y + 58, d, size=21, anchor="start", mono=True)]
        if i < 3:
            body.append(arrow(f"M320 {y + 72}V{y + 90}", width=3))
    body.append(text(320, 450, "Four small jobs. Do them one at a time.", size=22, bold=True))
    write("logo2-weather-plan.svg", svg("A plan for the weather chart. Job 1: store the temperatures and the day names in two lists. Job 2: draw a bar for each temperature with FOREACH and BAR. Job 3: write each day name under its bar. Job 4: find the highest temperature and draw its bar in red", body))
    temps = [14, 18, 21, 17, 25, 22, 16]
    dn = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    body = [text(320, 34, "The finished weather chart", size=27, bold=True), *bars(100, 360, temps, 10.5, bw=38, gap=70, cols=[RED[1] if v == 25 else BLUE[1] for v in temps])]
    body += [text(100 + i * 70, 392, d, size=21, bold=True) for i, d in enumerate(dn)] + [text(100 + 4 * 70, 360 - 25 * 10.5 - 10, "25", size=22, bold=True, fill=RED[1])]
    body += [text(320, 440, "Hottest day: Fri", size=26, bold=True, fill=RED[1]), text(320, 470, "the highest bar is red", size=20, fill=LINE)]
    write("logo2-weather-chart.svg", svg("The finished weather chart. Seven blue bars show the temperatures from Monday to Sunday, with the day names written under them. The highest bar, Friday at 25, is red, and the Output panel says Hottest day: Fri", body))


def circ(cx, cy, r, col=GREY[1], w=4, fill="none", dash=False):
    d = ' stroke-dasharray="8 6"' if dash else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="{w}"{d}/>'


def dline(x1, y1, x2, y2, col=GREY[1], w=3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="8 6"/>'


def dotc(x, y, col=RED[1], r=8):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>'


def on_circle(cx, cy, r, a):   # the screen point at heading a degrees (clockwise from the top) on a circle
    return cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))


def section_6():
    # ---- Lesson 1: POS, DISTANCE, TOWARDS (grid: home at (140, 330), 3 px per step)
    ox, oy, k = 150, 340, 3.0
    def g(x, y):
        return ox + x * k, oy - y * k
    def axes_grid():
        return [line(40, oy, 600, oy, color="#94a3b8", width=3), line(ox, 60, ox, 440, color="#94a3b8", width=3), text(ox - 14, oy + 24, "0 0", size=19, fill=LINE, anchor="end")]
    px, py = g(40, 60)
    write("logo2-pos-grid.svg", svg("The turtle after FD 60, RT 90 and FD 40 stands 40 steps right of home and 60 steps up. POS gives the list 40 60", [
        text(320, 34, "POS: where is the turtle?", size=27, bold=True), *axes_grid(),
        path([(ox, oy), (ox, py), (px, py)], color=BLUE[1], width=6), turtle(px, py, 90, s=1.6),
        dline(px, py, px, oy), dline(ox, py, px, py),
        text(px + 18, py - 14, "turtle", size=20, bold=True, anchor="start", fill=BLUE[1]),
        text(px, oy + 26, "x = 40", size=21, bold=True, fill=GREEN[1]), text(ox - 14, py + 7, "y = 60", size=21, bold=True, fill=RED[1], anchor="end"),
        *code_panel(340, 330, 260, 52, ["SHOW POS"], size=21, pad=12), box(340, 394, 260, 52, GREEN, rx=8), text(470, 429, "[40 60]", size=24, mono=True, bold=True, fill=GREEN[1])]))
    fx, fy = g(30, 40)
    write("logo2-distance.svg", svg("Home is at 0 0 and a flag is at 30 40. The straight line from home to the flag is the longest side of a right-angled triangle with sides of 30 and 40. DISTANCE [30 40] gives 50", [
        text(320, 34, "DISTANCE: a straight line", size=27, bold=True), *axes_grid(),
        path([(ox, oy), (fx, oy), (fx, fy)], color=GREY[1], width=4), path([(ox, oy), (fx, fy)], color=BLUE[1], width=7),
        text((ox + fx) / 2, oy + 28, "30", size=22, bold=True, fill=LINE), text(fx + 26, (oy + fy) / 2 + 7, "40", size=22, bold=True, fill=LINE),
        text((ox + fx) / 2 - 22, (oy + fy) / 2 - 12, "50", size=26, bold=True, fill=BLUE[1]),
        f'<path d="M{fx} {fy} v-30" stroke="{RED[1]}" stroke-width="5"/><path d="M{fx} {fy - 30} l34 8 l-34 8 z" fill="{RED[1]}"/>', text(fx + 44, fy - 14, "flag [30 40]", size=20, bold=True, anchor="start", fill=RED[1]),
        *code_panel(310, 250, 290, 52, ["PRINT DISTANCE [30 40]"], size=19, pad=12), box(310, 314, 290, 52, GREEN, rx=8), text(455, 349, "50", size=26, mono=True, bold=True, fill=GREEN[1]),
        text(455, 410, "Not 30 + 40 = 70.", size=21, bold=True, fill=RED[1]), text(455, 440, "A straight line is shorter.", size=20, fill=LINE)]))
    ox2, oy2, k2 = 120, 410, 3.0
    hx, hy = ox2 + 60 * k2, oy2 - 80 * k2
    write("logo2-towards.svg", svg("The turtle is at home and a flag is at 60 80. TOWARDS [60 80] gives the heading 36.87 degrees, measured clockwise from straight up. DISTANCE [60 80] gives 100. SETH TOWARDS then FD DISTANCE walks straight to the flag", [
        text(320, 34, "TOWARDS: which way?", size=27, bold=True),
        dline(ox2, oy2, ox2, 90, col="#94a3b8", w=3), text(ox2, 80, "0 degrees (up)", size=19, fill=LINE),
        path([(ox2, oy2), (hx, hy)], color=BLUE[1], width=7), turtle(ox2, oy2, 36.87, s=1.7),
        f'<path d="M{ox2} {oy2 - 56} A56 56 0 0 1 {ox2 + 56 * math.sin(math.radians(36.87)):.1f} {oy2 - 56 * math.cos(math.radians(36.87)):.1f}" fill="none" stroke="{RED[1]}" stroke-width="5"/>',
        text(ox2 - 14, oy2 - 76, "36.87", size=21, bold=True, fill=RED[1], anchor="end"),
        f'<path d="M{hx} {hy} v-30" stroke="{RED[1]}" stroke-width="5"/><path d="M{hx} {hy - 30} l34 8 l-34 8 z" fill="{RED[1]}"/>', text(hx + 44, hy - 14, "[60 80]", size=21, bold=True, anchor="start", fill=RED[1]),
        text(ox2 + 78, oy2 - 120, "100 steps", size=22, bold=True, fill=BLUE[1], anchor="end"),
        *code_panel(330, 270, 280, 150, ["PRINT TOWARDS [60 80]", "SETH TOWARDS [60 80]", "FD DISTANCE [60 80]"], size=18, pad=12),
        text(470, 448, "TOWARDS turns. DISTANCE walks.", size=19, bold=True, fill=LINE)]))
    # ---- Lesson 2: SIN and COS
    cx, cy, r = 320, 262, 150
    px2, py2 = on_circle(cx, cy, r, 30)
    write("logo2-sin-cos-circle.svg", svg("A circle of radius 100 with its centre at home. The point at the heading 30 degrees is at x = 100 times SIN 30, which is 50, and y = 100 times COS 30, which is 86.6. A right-angled triangle joins the centre, the point and the point's x position on the horizontal line", [
        text(320, 32, "SIN and COS give the place", size=27, bold=True), circ(cx, cy, r), line(cx - 190, cy, cx + 190, cy, color="#94a3b8", width=3), line(cx, cy - 170, cx, cy + 170, color="#94a3b8", width=3),
        path([(cx, cy), (px2, py2)], color=BLUE[1], width=6), dline(px2, py2, px2, cy, col=RED[1], w=4), dline(cx, py2, px2, py2, col=GREEN[1], w=4), dotc(px2, py2),
        f'<path d="M{cx} {cy - 50} A50 50 0 0 1 {cx + 50 * math.sin(math.radians(30)):.1f} {cy - 50 * math.cos(math.radians(30)):.1f}" fill="none" stroke="{AMBER[1]}" stroke-width="5"/>', text(cx + 4, cy - 62, "30", size=19, bold=True, fill=AMBER[1], anchor="start"),
        text(cx + 82, cy - 62, "radius 100", size=20, bold=True, fill=BLUE[1], anchor="start"),
        text(px2 + 4, cy + 44, "x = 100 * SIN 30", size=19, bold=True, fill=RED[1], anchor="start"), text(px2 + 4, cy + 68, "= 50", size=19, bold=True, fill=RED[1], anchor="start"), text(208, py2 - 4, "y = 100 * COS 30", size=19, bold=True, fill=GREEN[1], anchor="end"), text(208, py2 + 20, "= 86.6", size=19, bold=True, fill=GREEN[1], anchor="end"),
        text(320, 464, "x uses SIN. y uses COS.", size=23, bold=True)]))
    body = [text(320, 32, "Twelve dots, 30 degrees apart", size=27, bold=True), circ(320, 250, 135, col="#e2e8f0", w=3)]
    for i in range(12):
        a = i * 30
        dx, dy = on_circle(320, 250, 135, a)
        lx, ly = on_circle(320, 250, 172, a)
        body += [dotc(dx, dy, col=RED[1] if i % 3 == 0 else BLUE[1], r=9), text(lx, ly + 7, str(a), size=19 if i not in (0,) else 19, bold=True, fill=LINE)]
    body += [text(320, 245, "FOR [a 0 330 30]", size=21, mono=True, bold=True), text(320, 274, "12 angles", size=20, fill=LINE), text(320, 470, "330 is the last. 360 is the same place as 0.", size=20, bold=True, fill=LINE)]
    write("logo2-clock-dots.svg", svg("Twelve dots on a circle, one every 30 degrees. The dot at the top is angle 0, the dot on the right is angle 90, the one at the bottom is 180 and the one on the left is 270. The last dot is at 330, so the loop stops at 330 and not 360", body))
    # ---- Lesson 3: polygons
    def poly_pts(n, cx, cy, r):
        return [on_circle(cx, cy, r, i * 360 / n) for i in range(n)]
    cx, cy, r = 320, 248, 150
    pts = poly_pts(6, cx, cy, r)
    body = [text(320, 32, "Corners on a circle", size=27, bold=True), circ(cx, cy, r, col=GREY[1]), path(pts, color=BLUE[1], width=6, close=True)]
    for i, (x, y) in enumerate(pts):
        lx, ly = on_circle(cx, cy, r + 30, i * 60)
        body += [dotc(x, y, r=8), text(lx, ly + 7, f"{i * 60}", size=20, bold=True, fill=RED[1])]
    body += [text(cx, cy - 6, "360 / 6", size=26, bold=True, fill=BLUE[1]), text(cx, cy + 28, "= 60 degrees", size=22, bold=True, fill=BLUE[1]), text(320, 468, "Every corner is one radius from the centre.", size=21, bold=True)]
    write("logo2-polygon-circle.svg", svg("A hexagon drawn inside a circle. All six corners touch the circle. The corners are at the angles 0, 60, 120, 180, 240 and 300 degrees, and 360 divided by 6 is 60, so each corner is 60 degrees round from the last", body))
    cx, cy, r = 165, 262, 105
    pts = poly_pts(5, cx, cy, r)
    body = [text(320, 32, "REPCOUNT picks each corner", size=27, bold=True), circ(cx, cy, r, col=GREY[1]), path(pts, color=BLUE[1], width=6, close=True)]
    for i in range(5):
        x, y = on_circle(cx, cy, r, (i + 1) * 72)
        lx, ly = on_circle(cx, cy, r + 32, (i + 1) * 72)
        body += [dotc(x, y, r=14, col=RED[1]), text(x, y + 7, str(i + 1), size=19, bold=True, fill="#ffffff"), text(lx, ly + 7, f"{(i + 1) * 72}", size=19, bold=True, fill=LINE)]
    body += [text(340, 100, "POLY 5 100", size=22, mono=True, bold=True, anchor="start"), *code_panel(330, 118, 290, 56, ["REPCOUNT * 360 / :n"], size=19, pad=10)]
    for i in range(5):
        body += [text(340, 222 + i * 40, f"pass {i + 1}:  {i + 1} * 72 = {(i + 1) * 72}", size=19, mono=True, anchor="start", fill=INK if i < 4 else RED[1], bold=(i == 4))]
    body += [text(340, 440, "Pass 5 is 360: the top.", size=19, bold=True, anchor="start", fill=LINE)]
    write("logo2-poly-loop.svg", svg("A pentagon with five numbered corners. For POLY 5 100, REPCOUNT goes 1, 2, 3, 4, 5 and the angle REPCOUNT times 360 divided by 5 goes 72, 144, 216, 288 and 360. The fifth corner is at 360 degrees, back at the top", body))
    cx, cy, r = 320, 262, 165
    body = [text(320, 32, "More corners, nearer to a circle", size=27, bold=True), circ(cx, cy, r, col=GREY[1], w=4)]
    for n, col in ((3, RED[1]), (4, AMBER[1]), (6, GREEN[1]), (12, BLUE[1])):
        body.append(path(poly_pts(n, cx, cy, r), color=col, width=5, close=True))
    body += [text(60, 120, "3", size=26, bold=True, fill=RED[1]), text(60, 160, "4", size=26, bold=True, fill=AMBER[1]), text(60, 200, "6", size=26, bold=True, fill=GREEN[1]), text(60, 240, "12", size=26, bold=True, fill=BLUE[1]), text(60, 84, "corners", size=20, bold=True, fill=LINE),
             text(320, 468, "The 12-corner shape looks almost round.", size=21, bold=True)]
    write("logo2-poly-nested.svg", svg("Four polygons inside one circle: a triangle, a square, a hexagon and a polygon with 12 corners. All their corners touch the circle. The more corners, the more the shape looks like the circle", body))
    # ---- Lesson 4: graphs
    ox, oy, sx, sy = 320, 270, 40, 14
    def gp(x, y):
        return ox + x * sx, oy - y * sy
    def axis_body(title, ymax=16):
        b = [text(320, 32, title, size=27, bold=True), line(ox - 180, oy, ox + 190, oy, color="#475569", width=4), line(ox, oy + 90, ox, 60, color="#475569", width=4)]
        for x in range(-4, 5):
            b.append(line(ox + x * sx, oy - 5, ox + x * sx, oy + 5, color="#475569", width=3))
            if x:
                b.append(text(ox + x * sx, oy + 26, str(x), size=17, fill=LINE))
        b += [text(ox + 202, oy + 7, "x", size=21, bold=True, anchor="start"), text(ox + 12, 70, "y", size=21, bold=True, anchor="start")]
        return b
    body = axis_body("Plotting a point", 8)
    qx, qy = gp(2, 6)
    body += [dline(qx, qy, qx, oy, col=GREEN[1], w=4), dline(ox, qy, qx, qy, col=RED[1], w=4), dotc(qx, qy), text(qx + 12, qy - 12, "x = 2, y = 6", size=20, bold=True, anchor="start", fill=RED[1]),
             *code_panel(40, 330, 250, 120, ["MAKE \"sx 25", "MAKE \"sy 10", "SETXY 2 * :sx 6 * :sy"], size=17, pad=10),
             text(450, 340, "= SETXY 50 60", size=21, mono=True, bold=True, anchor="middle", fill=BLUE[1]),
             text(450, 372, "2 * 25 = 50 across", size=19, fill=LINE), text(450, 398, "6 * 10 = 60 up", size=19, fill=LINE), text(450, 440, "Scale factors make it fit.", size=20, bold=True)]
    write("logo2-axes-scale.svg", svg("Axes with tick marks one step of x apart, 25 screen steps. The point x = 2, y = 6 is plotted with dashed lines to each axis. On the screen it is at SETXY 2 times sx and 6 times sy, which is 50 and 60. The scale factors sx is 25 and sy is 10", body))
    rows = [(-2, -4), (-1, -2), (0, 0), (1, 2), (2, 4), (3, 6), (4, 8)]
    body = [text(320, 32, "Table of values: y = 2x", size=27, bold=True), box(70, 56, 120, 44, BLUE, rx=4), text(130, 86, "x", size=24, bold=True, fill=BLUE[1]), box(190, 56, 120, 44, GREEN, rx=4), text(250, 86, "y", size=24, bold=True, fill=GREEN[1])]
    for i, (x, y) in enumerate(rows):
        yy = 100 + i * 46
        body += [rect_path(70, yy, 120, 46, color="#94a3b8", width=2), rect_path(190, yy, 120, 46, color="#94a3b8", width=2), text(130, yy + 32, str(x), size=24, mono=True, bold=True), text(250, yy + 32, str(y), size=24, mono=True, bold=True)]
    body += [*code_panel(350, 120, 260, 120, ["FOR [x -2 4 1] [", "  MAKE \"y 2 * :x", "  PRINT SE :x :y]"], size=17, pad=10), text(480, 290, "y is double x", size=23, bold=True, fill=BLUE[1]), arrow("M330 120H346", width=3),
             text(480, 340, "The rule becomes", size=20, fill=LINE), text(480, 366, "one line of Logo:", size=20, fill=LINE), text(480, 408, "MAKE \"y 2 * :x", size=21, mono=True, bold=True, fill=GREEN[1])]
    write("logo2-graph-table.svg", svg("A table of values for the rule y = 2x. When x is -2, y is -4. When x is -1, y is -2. When x is 0, y is 0. When x is 1, y is 2. When x is 2, y is 4, when x is 3, y is 6 and when x is 4, y is 8", body))
    body = axis_body("The graph of y = 2x")
    body += [path([gp(-4, -8), gp(4, 8)], color=BLUE[1], width=6)]
    body += [dotc(*gp(x, 2 * x), col=BLUE[1], r=7) for x in (-4, -2, 0, 2, 4)]
    body += [text(gp(4, 8)[0] + 8, gp(4, 8)[1] - 10, "(4, 8)", size=20, bold=True, anchor="start", fill=BLUE[1]), text(70, 120, "1 across,", size=21, bold=True, anchor="start", fill=LINE), text(70, 148, "2 up", size=21, bold=True, anchor="start", fill=LINE), text(320, 468, "A straight line: y goes up 2 for each 1 of x.", size=20, bold=True)]
    write("logo2-graph-2x.svg", svg("The graph of y = 2x on axes. The line goes up to the right through home. For every step across it goes up two steps. At x = 4 the line is at y = 8. Points are marked at x = -4, -2, 0, 2 and 4", body))
    body = axis_body("The graph of y = x * x", 16)
    cur = [gp(i / 4, (i / 4) ** 2) for i in range(-16, 17)]
    cur = [(x, max(y, 60)) for x, y in cur]
    body += [path([gp(-4, -8), gp(4, 8)], color=BLUE[1], width=5)]
    body += [path([gp(i / 4, (i / 4) ** 2) for i in range(-16, 17)], color=RED[1], width=6)]
    body += [dotc(*gp(2, 4), col=AMBER[1], r=9), text(gp(2, 4)[0] + 14, gp(2, 4)[1] + 22, "(2, 4)", size=20, bold=True, anchor="start", fill=AMBER[1]),
             text(gp(4, 16)[0] + 10, 78, "(4, 16)", size=20, bold=True, anchor="start", fill=RED[1]), text(gp(-4, 16)[0] - 8, 78, "(-4, 16)", size=20, bold=True, anchor="end", fill=RED[1]),
             text(100, 440, "y = x * x", size=22, bold=True, fill=RED[1]), text(220, 440, "y = 2x", size=22, bold=True, fill=BLUE[1]), text(450, 440, "a U shape", size=22, bold=True)]
    write("logo2-graph-xsquared.svg", svg("The graph of y = x * x as a red U-shaped curve with the blue line y = 2x. The curve is lowest at home. At x = 4 it reaches y = 16. At x = -4 it also reaches y = 16. The curve and the line cross twice, at home and at x = 2, y = 4", body))
    # ---- Lesson 5: MOD
    body = [text(320, 32, "MOD 17 5: what is left over?", size=27, bold=True), line(40, 190, 590, 190, color="#475569", width=4)]
    for n in range(0, 18):
        x = 40 + n * 32
        body += [line(x, 182, x, 198, color="#475569", width=3)]
        if n % 5 == 0 or n == 17:
            body.append(text(x, 224, str(n), size=21, bold=True))
    for j in range(3):
        a, b = 40 + j * 160, 40 + (j + 1) * 160
        body.append(f'<path d="M{a} 180 Q{(a + b) / 2} 100 {b} 180" fill="none" stroke="{BLUE[1]}" stroke-width="5"/>')
        body.append(text((a + b) / 2, 118, "5", size=23, bold=True, fill=BLUE[1]))
    body += [f'<path d="M520 180 Q537 140 554 180" fill="none" stroke="{RED[1]}" stroke-width="5"/>', text(537, 134, "2", size=23, bold=True, fill=RED[1]),
             text(320, 290, "3 jumps of 5 reach 15.", size=23, bold=True, fill=BLUE[1]), text(320, 326, "2 steps are left over to reach 17.", size=23, bold=True, fill=RED[1]),
             *code_panel(150, 356, 340, 52, ["PRINT MOD 17 5"], size=22, pad=12), box(270, 418, 100, 46, GREEN, rx=8), text(320, 450, "2", size=26, mono=True, bold=True, fill=GREEN[1])]
    write("logo2-mod-jumps.svg", svg("A number line from 0 to 17 with jumps of 5 landing on 5, 10 and 15. There are 3 jumps, and 2 steps are left over to reach 17. MOD 17 5 is the leftover, 2", body))
    body = [text(320, 32, "MOD :n 3 and every third tile", size=27, bold=True)]
    for n in range(1, 10):
        x = 22 + (n - 1) * 62
        red = n % 3 == 0
        body += [box(x, 110, 54, 54, RED if red else BLUE, rx=6), text(x + 27, 146, str(n), size=24, bold=True, fill=RED[1] if red else BLUE[1]),
                 text(x + 27, 214, str(n % 3), size=26, mono=True, bold=True, fill=RED[1] if red else INK)]
    body += [text(320, 84, "tile number n", size=20, bold=True, fill=LINE), text(320, 252, "MOD :n 3", size=20, bold=True, fill=LINE),
             text(320, 304, "When MOD :n 3 = 0, the tile is red.", size=23, bold=True), *code_panel(60, 330, 520, 56, ["IFELSE MOD :n 3 = 0 [SETPC red] [SETPC blue]"], size=18, pad=12),
             text(320, 430, "The pattern 1, 2, 0 repeats.", size=22, bold=True, fill=LINE)]
    write("logo2-mod-cycle.svg", svg("A row of nine tiles numbered 1 to 9. Under each tile is the value of MOD n 3: 1, 2, 0, 1, 2, 0, 1, 2, 0. The tiles where MOD is 0, which are tiles 3, 6 and 9, are red. The other tiles are blue", body))
    cl = [("red", RED), ("green", GREEN), ("blue", BLUE)]
    body = [text(320, 32, "Go round a list with MOD", size=27, bold=True), text(40, 80, ":colours", size=21, mono=True, bold=True, anchor="start")]
    for i, (nm, c) in enumerate(cl):
        body += [box(170 + i * 100, 56, 92, 46, c, rx=6), text(216 + i * 100, 87, nm, size=19, bold=True, fill=c[1]), text(216 + i * 100, 122, f"item {i + 1}", size=16, fill=LINE)]
    body += [text(40, 184, "n", size=22, mono=True, bold=True, anchor="start"), text(40, 232, "pick", size=21, mono=True, bold=True, anchor="start"), text(40, 280, "colour", size=21, mono=True, bold=True, anchor="start")]
    for n in range(9):
        nm, c = cl[n % 3]
        x = 150 + n * 52
        body += [text(x, 184, str(n), size=22, mono=True, bold=True), text(x, 232, str(1 + n % 3), size=22, mono=True, bold=True, fill=c[1]), box(x - 22, 256, 44, 36, c, rx=6)]
    body += [*code_panel(50, 330, 540, 52, ["MAKE \"pick 1 + MOD :n 3"], size=22, pad=12), text(320, 424, "pick is always 1, 2 or 3.", size=22, bold=True), text(320, 454, "Just right for a list of three.", size=20, fill=LINE)]
    write("logo2-mod-list-cycle.svg", svg("The list colours holds red, green and blue as items 1, 2 and 3. For n = 0 to 8, the pick 1 + MOD n 3 goes 1, 2, 3, 1, 2, 3, 1, 2, 3, so the colours go red, green, blue, red, green, blue, red, green, blue", body))
    # ---- Lesson 6: Clock project
    body = [text(320, 32, "Plan the clock", size=27, bold=True)]
    jobs = [("1  Dots", "FOR, SIN, COS, MOD", GREEN), ("2  Numbers", "LABEL :h", BLUE), ("3  HAND", "draws one hand", AMBER), ("4  CLOCK", "angles, two hands", PURPLE)]
    for i, (a, b, c) in enumerate(jobs):
        y = 62 + i * 98
        body += [box(120, y, 400, 70, c, rx=10), text(320, y + 32, a, size=25, bold=True, fill=c[1]), text(320, y + 58, b, size=20, mono=True, fill=c[1])]
        if i < 3:
            body.append(arrow(f"M320 {y + 72}V{y + 96}", width=3))
    body.append(text(320, 462, "Four small jobs. Do them one at a time.", size=22, bold=True))
    write("logo2-clock-plan.svg", svg("A plan for the clock in four boxes with arrows. 1 Dots: FOR, SIN, COS and MOD for the red dots. 2 Numbers: LABEL. 3 HAND: one procedure that draws a hand. 4 CLOCK: works out the angles from the hour and minute, then draws two hands. Four small jobs, one at a time", body))
    cx, cy = 190, 255
    def face(cx, cy, r, hh, mm):
        b = [circ(cx, cy, r + 14, col=GREY[1], w=4)]
        for h in range(1, 13):
            x, y = on_circle(cx, cy, r, h * 30)
            b.append(dotc(x, y, col=RED[1] if h % 3 == 0 else INK, r=7))
        ha, ma = hh * 30 + mm / 2, mm * 6
        hx, hy = on_circle(cx, cy, 70, ha)
        mx, my = on_circle(cx, cy, 108, ma)
        b += [f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{BLUE[1]}" stroke-width="9" stroke-linecap="round"/>', f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{RED[1]}" stroke-width="5" stroke-linecap="round"/>', dotc(cx, cy, col=INK, r=7)]
        return b
    body = [text(320, 32, "Where do the hands point? 4:20", size=26, bold=True), *face(cx, cy, 110, 4, 20)]
    body += [text(400, 100, "Minute hand", size=22, bold=True, fill=RED[1], anchor="start"), text(400, 130, "20 * 6 = 120", size=22, mono=True, anchor="start"),
             text(400, 190, "Hour hand", size=22, bold=True, fill=BLUE[1], anchor="start"), text(400, 220, "4 * 30 = 120", size=22, mono=True, anchor="start"), text(400, 250, "+ 20 / 2 = 10", size=22, mono=True, anchor="start"), text(400, 280, "= 130", size=22, mono=True, bold=True, anchor="start"),
             *code_panel(360, 322, 260, 112, ["SETH :minute * 6", "SETH :hour * 30", "     + :minute / 2"], size=17, pad=10), text(320, 466, "Minute: 6 degrees each minute. Hour: 30 degrees each hour.", size=18, fill=LINE, bold=True)]
    write("logo2-clock-angles.svg", svg("A clock face showing 4:20. The minute hand points to 120 degrees because 20 minutes times 6 is 120. The hour hand points to 130 degrees because 4 hours times 30 is 120, plus 20 minutes divided by 2 is 10. A table lists the rules: minute hand is minute times 6, hour hand is hour times 30 plus minute divided by 2", body))
    body = [text(320, 32, "The finished clock", size=27, bold=True), *face(320, 250, 140, 10, 10), text(320, 460, "CLOCK 10 10  draws a clock for 10:10", size=21, mono=True, bold=True)]
    write("logo2-clock-finished.svg", svg("The finished clock face with twelve dots, red at 3, 6, 9 and 12, and two hands showing 10:10. The thick blue hour hand points just past 10 and the thinner red minute hand points at 2", body))


# ---------------------------------------------------------------- Section 7: Recursion and Fractals
def _alts():
    """The long alt text of each picture, read from section-7.json and section-8.json (run make_logo2_section7.py and make_logo2_section8.py first), used as the SVG title."""
    alts = {}
    for f in [OUT.parent.parent / "content" / "logo-course-2" / n for n in ("section-7.json", "section-8.json")]:
      if f.exists():
        def walk(o):
            if isinstance(o, dict):
                if "src" in o and "alt" in o:
                    alts[o["src"].split("/")[-1]] = o["alt"]
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(json.loads(f.read_text(encoding="utf-8")))
    return alts


def _turtle_pts(start, heading, cmds):
    """Walks the turtle in screen coordinates (y down). heading is clockwise from the top. cmds: ("F", n), ("L", a), ("R", a)."""
    x, y = start
    h = heading
    pts = [(x, y)]
    for c, v in cmds:
        if c == "F":
            x += v * math.sin(math.radians(h))
            y -= v * math.cos(math.radians(h))
            pts.append((x, y))
        elif c == "L":
            h -= v
        else:
            h += v
    return pts


def koch_cmds(length, level, out=None):
    out = [] if out is None else out
    if level == 0:
        out.append(("F", length))
        return out
    koch_cmds(length / 3, level - 1, out)
    out.append(("L", 60))
    koch_cmds(length / 3, level - 1, out)
    out.append(("R", 120))
    koch_cmds(length / 3, level - 1, out)
    out.append(("L", 60))
    koch_cmds(length / 3, level - 1, out)
    return out


def sierp_tris(x, y, size, level, out=None):
    """Triangles pointing up, bottom-left corner (x, y) in screen coordinates."""
    out = [] if out is None else out
    if level == 0:
        out.append([(x, y), (x + size, y), (x + size / 2, y - size * math.sqrt(3) / 2)])
        return out
    h = size / 2
    sierp_tris(x, y, h, level - 1, out)
    sierp_tris(x + h, y, h, level - 1, out)
    sierp_tris(x + h / 2, y - h * math.sqrt(3) / 2, h, level - 1, out)
    return out


def tree_segs(x, y, heading, size, a, scale, stop, out=None):
    out = [] if out is None else out
    if size < stop:
        return out
    x2, y2 = x + size * scale * math.sin(math.radians(heading)), y - size * scale * math.cos(math.radians(heading))
    out.append((x, y, x2, y2, size))
    tree_segs(x2, y2, heading - a, size * 0.7, a, scale, stop, out)
    tree_segs(x2, y2, heading + a, size * 0.7, a, scale, stop, out)
    return out


TRUNK = "#92400e"
LEAF = "#15803d"


def tree_svg(segs, leaf_below=12, wscale=0.05, scale=1.0):
    body = []
    for x1, y1, x2, y2, size in sorted(segs, key=lambda s: -s[4]):
        col = LEAF if size < leaf_below else TRUNK
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{max(1.6, size * scale * wscale):.1f}" stroke-linecap="round"/>')
    return body


def unfold(title_text, left, right, alt, name, down_label="Going down", up_label="Coming back up"):
    """Rows of calls going down on the left, and the answers coming back up on the right."""
    body = [text(320, 34, title_text, size=27, bold=True), text(160, 70, down_label, size=21, bold=True, fill=BLUE[1]), text(480, 70, up_label, size=21, bold=True, fill=GREEN[1])]
    n = len(left)
    for i in range(n):
        y = 84 + i * 72
        base = i == n - 1
        body += [box(20, y, 300, 52, AMBER if base else BLUE, rx=8), text(170, y + 34, left[i], size=21, mono=True, bold=True, fill=AMBER[1] if base else BLUE[1]),
                 box(380, y, 240, 52, GREEN, rx=8), text(500, y + 34, right[i], size=22, mono=True, bold=True, fill=GREEN[1]),
                 f'<path d="M322 {y + 26}H378" stroke="{LINE}" stroke-width="3" stroke-dasharray="6 6" fill="none"/>']
        if i < n - 1:
            body.append(arrow(f"M170 {y + 54}V{y + 70}", width=4, marker="b", color=BLUE[1]))
            body.append(arrow(f"M500 {y + 70}V{y + 54}", width=4, marker="g", color=GREEN[1]))
    body.append(text(320, 462, "The base case turns the calls around.", size=21, bold=True, fill=LINE))
    write(name, svg(alt, body))


def section_7():
    alts = _alts()

    def A(name, fallback):
        return alts.get(name, fallback)

    # 1. Base case and recursive case as a flow chart
    n = "logo2-base-case.svg"
    body = [text(320, 34, "The two parts of recursion", size=27, bold=True),
            *term(40, 56, 200, 44, "COUNTDOWN :n", BLUE, size=20), arrow("M140 102V128", width=4),
            *diamond(140, 178, 220, 100, ":n = 0 ?", AMBER, size=22),
            arrow("M250 178H300", width=4, marker="r", color=RED[1]), text(275, 166, "yes", size=19, bold=True, fill=RED[1]),
            *term(302, 156, 96, 44, "STOP", RED, size=22),
            arrow("M140 228V262", width=4), text(158, 252, "no", size=19, bold=True, anchor="start", fill=GREEN[1]),
            *proc_box(40, 264, 200, 46, "PRINT :n", GREEN, size=21, mono=True), arrow("M140 312V338", width=4),
            *proc_box(40, 340, 200, 46, "COUNTDOWN :n - 1", GREEN, size=19, mono=True),
            f'<path d="M40 363H18V178H30" fill="none" stroke="{LINE}" stroke-width="4" marker-end="url(#a)"/>',
            box(24, 404, 214, 46, AMBER, rx=8), text(131, 434, "Base case: stop", size=20, bold=True, fill=AMBER[1]),
            box(262, 404, 214, 46, GREEN, rx=8), text(369, 434, "Recursive case: go on", size=19, bold=True, fill=GREEN[1]),
            *code_panel(414, 56, 210, 226, ["TO COUNTDOWN :n", " IF :n = 0 [", "  PRINT [Go!]", "  STOP]", " PRINT :n", " COUNTDOWN", "   :n - 1", "END"], size=17, pad=10)]
    body += [text(520, 306, "Each call is closer", size=19, bold=True, fill=LINE), text(520, 330, "to the base case.", size=19, bold=True, fill=LINE)]
    write(n, svg(A(n, "A flow chart for a recursive procedure"), body))

    # 2. Call stack for DOWN 3
    n = "logo2-call-stack.svg"
    body = [text(320, 34, "The call stack for DOWN 3", size=27, bold=True), text(130, 74, "Call stack", size=22, bold=True, fill=LINE)]
    names = ["DOWN 0", "DOWN 1", "DOWN 2", "DOWN 3"]
    for i, nm in enumerate(names):
        y = 100 + i * 70
        top = i == 0
        body += [box(30, y, 200, 56, AMBER if top else BLUE, rx=8), text(130, y + 37, nm, size=24, mono=True, bold=True, fill=AMBER[1] if top else BLUE[1])]
    body += [text(130, 392, "oldest, finishes last", size=19, fill=LINE), text(130, 442, "newest on top", size=19, bold=True, fill=AMBER[1]),
             f'<path d="M258 130H238" stroke="{AMBER[1]}" stroke-width="4" marker-end="url(#a)" fill="none"/>', text(262, 108, "finishes", size=18, bold=True, anchor="start", fill=AMBER[1]), text(262, 128, "first", size=18, bold=True, anchor="start", fill=AMBER[1])]
    body += [box(380, 70, 240, 330, GREY, rx=8), text(392, 96, "Output", size=20, anchor="start", bold=True, fill=LINE)]
    rows = [("3", BLUE), ("2", BLUE), ("1", BLUE), ("bottom", AMBER), ("1", GREEN), ("2", GREEN), ("3", GREEN)]
    for i, (r, c) in enumerate(rows):
        body.append(text(404, 136 + i * 38, r, size=26, mono=True, bold=True, anchor="start", fill=c[1]))
    body += [text(492, 132, "going down", size=19, bold=True, anchor="start", fill=BLUE[1]), text(492, 290, "coming back,", size=19, bold=True, anchor="start", fill=GREEN[1]), text(492, 312, "top call first", size=19, bold=True, anchor="start", fill=GREEN[1])]
    body += [text(500, 428, "Each call waits for", size=19, bold=True, fill=LINE), text(500, 452, "the call above it.", size=19, bold=True, fill=LINE)]
    write(n, svg(A(n, "The call stack for DOWN 3"), body))

    # 3 and 4. Unfolding FACT and SUMTO
    n = "logo2-fact-unfold.svg"
    unfold("FACT 4 unfolding", ["FACT 4 = 4 * FACT 3", "FACT 3 = 3 * FACT 2", "FACT 2 = 2 * FACT 1", "FACT 1 = 1 * FACT 0", "FACT 0 = 1  (base)"],
           ["4 * 6 = 24", "3 * 2 = 6", "2 * 1 = 2", "1 * 1 = 1", "1"], A(n, "FACT 4 unfolding"), n)
    n = "logo2-sumto-unfold.svg"
    unfold("SUMTO 4 unfolding", ["SUMTO 4 = 4 + SUMTO 3", "SUMTO 3 = 3 + SUMTO 2", "SUMTO 2 = 2 + SUMTO 1", "SUMTO 1 = 1 + SUMTO 0", "SUMTO 0 = 0  (base)"],
           ["4 + 6 = 10", "3 + 3 = 6", "2 + 1 = 3", "1 + 0 = 1", "0"], A(n, "SUMTO 4 unfolding"), n)

    # 5. Loop or recursion
    n = "logo2-loop-vs-recursion.svg"
    body = [text(320, 34, "Two ways to add 1 + 2 + 3 + 4", size=27, bold=True), text(160, 74, "Loop (iteration)", size=23, bold=True, fill=BLUE[1]), text(480, 74, "Recursion", size=23, bold=True, fill=GREEN[1]),
            *code_panel(20, 92, 280, 80, ["FOR [i 1 4 1] [", " MAKE \"total", "  :total + :i]"], size=16, pad=8)]
    vals = [0, 1, 3, 6, 10]
    for i, v in enumerate(vals):
        x = 22 + i * 56
        last = i == len(vals) - 1
        body += [box(x, 214, 48, 50, GREEN if last else GREY, rx=6), text(x + 24, 248, str(v), size=24, mono=True, bold=True, fill=GREEN[1] if last else INK)]
        if i < 4:
            body.append(arrow(f"M{x + 49} 239H{x + 55}", width=3))
    body += [text(160, 296, "one box called total,", size=20, fill=LINE), text(160, 322, "its value changes", size=20, fill=LINE), text(160, 366, "total: 0, 1, 3, 6, 10", size=21, mono=True, bold=True, fill=BLUE[1]),
             text(160, 410, "Short. Fast. No pile of calls.", size=20, bold=True)]
    for i in range(5):
        y = 92 + i * 56
        body += [box(342, y, 140, 44, AMBER if i == 4 else GREY, rx=6), text(412, y + 30, f"SUMTO {4 - i}", size=21, mono=True, bold=True, fill=AMBER[1] if i == 4 else INK),
                 text(556, y + 30, f"gives {[10, 6, 3, 1, 0][i]}", size=21, mono=True, bold=True, fill=GREEN[1])]
    body += [text(480, 388, "a pile of waiting calls,", size=20, fill=LINE), text(480, 414, "answers come back up", size=20, fill=LINE), text(480, 450, "Good for shapes made of copies.", size=19, bold=True)]
    write(n, svg(A(n, "Two ways to add 1 + 2 + 3 + 4"), body))

    # 6. The Koch rule
    n = "logo2-koch-rule.svg"
    body = [text(320, 34, "The Koch rule", size=27, bold=True), path([(80, 100), (560, 100)], color=BLUE[1], width=7), text(320, 76, "one line, len long", size=21, bold=True, fill=BLUE[1]),
            arrow("M320 118V168", width=5), text(344, 150, "replace it with four lines", size=21, bold=True, anchor="start", fill=LINE)]
    pts = _turtle_pts((80, 396), 90, [("F", 160), ("L", 60), ("F", 160), ("R", 120), ("F", 160), ("L", 60), ("F", 160)])
    body += [path(pts, color=GREEN[1], width=7)]
    for (x, y) in pts:
        body.append(dotc(x, y, col=INK, r=6))
    body += [text(160, 424, "len / 3", size=20, bold=True), text(236, 322, "len / 3", size=20, bold=True, anchor="end"), text(404, 322, "len / 3", size=20, bold=True, anchor="start"), text(480, 424, "len / 3", size=20, bold=True),
             text(pts[1][0], pts[1][1] + 34, "LT 60", size=21, bold=True, fill=RED[1]), text(pts[2][0], pts[2][1] - 14, "RT 120", size=21, bold=True, fill=RED[1]), text(pts[3][0], pts[3][1] + 34, "LT 60", size=21, bold=True, fill=RED[1]),
             text(320, 462, "The turns add up to 0: 60 - 120 + 60.", size=20, fill=LINE)]
    write(n, svg(A(n, "The Koch rule"), body))

    # 7. Koch curve level by level (2 x 2)
    n = "logo2-koch-levels.svg"
    body = [text(320, 32, "The Koch curve, level by level", size=26, bold=True)]
    for lv in range(4):
        cx0 = 20 + (lv % 2) * 310
        cy0 = 56 + (lv // 2) * 210
        body += [box(cx0, cy0, 300, 196, GREY, rx=10), text(cx0 + 150, cy0 + 30, f"Level {lv}: {4 ** lv} line{'s' if lv else ''}", size=22, bold=True)]
        pts = _turtle_pts((cx0 + 20, cy0 + 150), 90, koch_cmds(260, lv))
        body.append(path(pts, color=BLUE[1] if lv < 3 else GREEN[1], width=4 if lv < 2 else (3 if lv == 2 else 2.2)))
    write(n, svg(A(n, "The Koch curve at levels 0, 1, 2 and 3"), body))

    # 8. Snowflake
    n = "logo2-koch-snowflake.svg"
    body = [text(320, 34, "Three curves make a snowflake", size=26, bold=True), text(150, 86, "1. A triangle", size=22, bold=True, fill=BLUE[1]), text(485, 86, "2. A curve on every side", size=22, bold=True, fill=GREEN[1])]
    tri = _turtle_pts((50, 150), 90, [("F", 190), ("R", 120), ("F", 190), ("R", 120), ("F", 190)])
    body += [path(tri, color=BLUE[1], width=6)]
    for (a, b, lab) in ((0, 1, "1"), (1, 2, "2"), (2, 3, "3")):
        mx, my = (tri[a][0] + tri[b][0]) / 2, (tri[a][1] + tri[b][1]) / 2
        off = {"1": (0, -16), "2": (30, 12), "3": (-30, 12)}[lab]
        body.append(text(mx + off[0], my + off[1], lab, size=22, bold=True, fill=BLUE[1]))
    body += [text(tri[1][0] + 8, tri[1][1] + 42, "RT 120", size=21, bold=True, fill=RED[1], anchor="start"), text(tri[2][0], tri[2][1] + 36, "RT 120", size=21, bold=True, fill=RED[1])]
    snow = _turtle_pts((385, 175), 90, koch_cmds(190, 3) + [("R", 120)] + koch_cmds(190, 3) + [("R", 120)] + koch_cmds(190, 3))
    body += [path(snow, color=GREEN[1], width=2.4, close=True), arrow("M268 230H312", width=5)]
    body += [*code_panel(70, 392, 500, 52, ["REPEAT 3 [KOCH :len :level RT 120]"], size=21, pad=12), text(320, 470, "Three level 3 curves: 3 x 64 = 192 tiny lines.", size=20, fill=LINE)]
    write(n, svg(A(n, "Three Koch curves joined in a triangle make a snowflake"), body))

    # 9. Sierpinski levels (2 x 2)
    n = "logo2-sierp-levels.svg"
    body = [text(320, 32, "The Sierpinski triangle, level by level", size=26, bold=True)]
    for lv in range(4):
        cx0 = 20 + (lv % 2) * 310
        cy0 = 54 + (lv // 2) * 212
        body += [box(cx0, cy0, 300, 198, GREY, rx=10), text(cx0 + 150, cy0 + 30, f"Level {lv}: {3 ** lv} triangle{'s' if lv else ''}", size=22, bold=True)]
        for tri in sierp_tris(cx0 + 80, cy0 + 186, 140, lv):
            pts = " ".join(f"{px:.1f},{py:.1f}" for px, py in tri)
            body.append(f'<polygon points="{pts}" fill="{BLUE[0]}" stroke="{BLUE[1] if lv < 3 else GREEN[1]}" stroke-width="{[3, 2.4, 1.8, 1.2][lv]}" stroke-linejoin="round"/>')
    write(n, svg(A(n, "The Sierpinski triangle at levels 0, 1, 2 and 3"), body))

    # 10. A fractal tree
    n = "logo2-tree-branching.svg"
    body = [text(320, 32, "A fractal tree", size=27, bold=True)]
    segs = tree_segs(200, 452, 0, 50, 30, 2.2, 12)
    body += tree_svg(segs, leaf_below=17, wscale=0.07, scale=2.2)
    body += [text(222, 404, "trunk 50", size=20, bold=True, anchor="start", fill=TRUNK), text(146, 318, "35", size=21, bold=True, fill=TRUNK), text(254, 318, "35", size=21, bold=True, fill=TRUNK), text(72, 292, "24.5", size=20, bold=True, fill=TRUNK),
             box(396, 76, 232, 128, GREEN, rx=10), text(512, 108, "Each branch is", size=21, bold=True, fill=GREEN[1]), text(512, 136, "0.7 times as long", size=21, bold=True, fill=GREEN[1]), text(512, 164, "as the one before.", size=21, bold=True, fill=GREEN[1]),
             box(396, 226, 232, 98, AMBER, rx=10), text(512, 258, "Base case:", size=21, bold=True, fill=AMBER[1]), text(512, 288, "shorter than 5?", size=21, bold=True, fill=AMBER[1]), text(512, 314, "STOP", size=21, bold=True, mono=True, fill=AMBER[1]),
             *code_panel(396, 346, 232, 104, ["TREE :size * 0.7", "RT 60", "TREE :size * 0.7"], size=16, pad=10)]
    write(n, svg(A(n, "A fractal tree"), body))

    # 11. The turtle walks out and back
    n = "logo2-tree-return.svg"
    base, top = (150, 430), (150, 270)
    left = (150 - 110 * math.sin(math.radians(30)), 270 - 110 * math.cos(math.radians(30)))
    right = (150 + 110 * math.sin(math.radians(30)), 270 - 110 * math.cos(math.radians(30)))
    body = [text(320, 32, "One branch: out and back", size=27, bold=True), path([base, top], color=TRUNK, width=10), path([top, left], color=LEAF, width=8), path([top, right], color=LEAF, width=8),
            *term(8, left[1] - 62, 104, 40, "next TREE", GREEN, size=17), *term(196, right[1] - 62, 104, 40, "next TREE", GREEN, size=17),
            f'<path d="M176 262V424" fill="none" stroke="{RED[1]}" stroke-width="4" stroke-dasharray="8 7" marker-end="url(#r)"/>',
            dotc(base[0], base[1], col=INK, r=9), text(base[0] - 30, base[1] + 30, "start", size=19, bold=True, anchor="end"), text(base[0] - 24, 360, "1", size=24, bold=True, anchor="end", fill=TRUNK), text(60, 262, "2", size=24, bold=True, fill=GREEN[1]), text(246, 262, "3", size=24, bold=True, fill=GREEN[1]),
            text(204, 362, "5", size=24, bold=True, anchor="start", fill=RED[1])]
    steps = [("1", "FD :size", TRUNK), ("2", "LT 30, smaller TREE", LEAF), ("3", "RT 60, smaller TREE", LEAF), ("4", "LT 30 (face up)", INK), ("5", "BK :size (walk back)", RED[1])]
    for i, (num, label, col) in enumerate(steps):
        y = 86 + i * 62
        body += [box(330, y, 292, 50, GREY, rx=8), text(352, y + 34, num, size=24, bold=True, fill=col, anchor="middle"), text(376, y + 34, label, size=20, mono=True, bold=True, anchor="start")]
    body += [text(476, 424, "Every call ends where it began.", size=20, bold=True, fill=LINE), text(476, 450, "Then the waiting call carries on.", size=19, fill=LINE)]
    write(n, svg(A(n, "The path of the turtle for one branch of the tree"), body))

    # 12. Plan the forest
    n = "logo2-forest-plan.svg"
    body = [text(320, 32, "Plan the forest", size=27, bold=True)]
    jobs = [("1  TREE :size", "recursion + RANDOM angle", GREEN), ("2  Colours", "brown trunk, green leaves", BLUE), ("3  Place", "a random x on the ground", AMBER), ("4  FOREST :count", "FOR plants many trees", PURPLE)]
    for i, (a, b, c) in enumerate(jobs):
        y = 62 + i * 98
        body += [box(120, y, 400, 70, c, rx=10), text(320, y + 32, a, size=25, bold=True, fill=c[1]), text(320, y + 58, b, size=20, mono=True, fill=c[1])]
        if i < 3:
            body.append(arrow(f"M320 {y + 72}V{y + 96}", width=3))
    body.append(text(320, 462, "Four small jobs. Do them one at a time.", size=22, bold=True))
    write(n, svg(A(n, "A plan for the forest in four boxes"), body))

    # 13. The finished forest
    n = "logo2-forest-finished.svg"
    body = [text(320, 30, "The finished forest", size=27, bold=True), f'<line x1="20" y1="440" x2="620" y2="440" stroke="{LEAF}" stroke-width="6" stroke-linecap="round"/>']
    for x, size, a in ((90, 30, 24), (185, 34, 32), (280, 28, 20), (375, 33, 28), (470, 29, 36), (555, 31, 26)):
        body += tree_svg(tree_segs(x, 440, 0, size, a, 1.9, 5), leaf_below=10, wscale=0.07, scale=1.9)
    body.append(text(320, 470, "FOREST 6  plants six random trees", size=20, mono=True, bold=True, fill=LINE))
    write(n, svg(A(n, "A finished forest"), body))


def section_8():
    alts = _alts()

    def A(name, fallback):
        return alts.get(name, fallback)

    GR, OR, GN, BL = "#94a3b8", "#f97316", GREEN[1], BLUE[1]
    RAIN = ["#dc2626", "#f97316", "#eab308", "#16a34a", "#06b6d4", "#2563eb", "#7c3aed", "#db2777"]
    DATA = [100, 40, 140, 20, 120, 60, 80]

    def keybox(x, y, w, label, col=GREY, size=22, h=54):
        return [box(x, y, w, h, col, rx=8), text(x + w / 2, y + h / 2 + size * 0.36, label, size=size, bold=True, fill=col[1])]

    # random wiggle helper (fixed seed so the picture never changes)
    import random as _r

    def walk_path(seed, x, y, count, step, col_count=5, c=(320, 250), lim=(250, 170)):
        rnd = _r.Random(seed)
        h = rnd.uniform(0, 360)
        segs = []
        for k in range(count):
            h += rnd.uniform(-45, 45)
            d = step * rnd.uniform(0.5, 1.6)
            nx, ny = x + d * math.sin(math.radians(h)), y - d * math.cos(math.radians(h))
            if abs(nx - c[0]) > lim[0] or abs(ny - c[1]) > lim[1]:
                h = math.degrees(math.atan2(c[0] - x, y - c[1]))
                nx, ny = x + d * math.sin(math.radians(h)), y - d * math.cos(math.radians(h))
            segs.append((x, y, nx, ny, rnd.randrange(col_count)))
            x, y = nx, ny
        return segs

    # 1. Linear search
    n = "logo2-linear-search.svg"
    fills = ["#e2e8f0"] * 4 + [GREEN[0]] + [BLUE[0]] * 2
    body = [text(320, 40, "Linear search for 120", size=28, bold=True)]
    body += cells(40, 200, DATA, cw=80, size=24, fills=fills, col=BLUE)
    for i in range(5):
        cx = 80 + i * 80
        body += [arrow(f"M{cx} 150V192", width=4, marker="g" if i == 4 else "a", color=GN if i == 4 else LINE), text(cx, 134, f"{i + 1}", size=24, bold=True, fill=GN if i == 4 else LINE)]
    body += [text(320, 100, "check the items in order", size=22, fill=LINE),
             text(320, 360, "Found it! 120 is item 5.", size=26, bold=True, fill=GN),
             text(320, 402, "The last two items were never checked.", size=22, fill=LINE)]
    write(n, svg(A(n, "Linear search"), body))

    # 2. Bar colours
    n = "logo2-bar-colours.svg"
    cs = [GR] * 4 + [GN] + [BL] * 2
    body = [text(320, 36, "Bars show a linear search", size=28, bold=True)] + bars(70, 330, DATA, 1.55, bw=44, gap=62, cols=cs)
    key = [(GR, "grey: checked"), (OR, "orange: checking now"), (GN, "green: found"), (BL, "blue: waiting")]
    for i, (c, t) in enumerate(key):
        x = 40 + (i % 2) * 300
        y = 366 + (i // 2) * 44
        body += [f'<rect x="{x}" y="{y}" width="26" height="26" fill="{c}"/>', text(x + 38, y + 22, t, size=22, anchor="start")]
    write(n, svg(A(n, "Bar colours"), body))

    # 3. Binary halving
    n = "logo2-binary-halving.svg"
    vals = [3, 8, 12, 19, 25, 31, 38, 44, 52, 59, 67, 73, 81, 88, 95]
    cw = 40
    body = [text(320, 36, "Binary search for 59", size=28, bold=True)]
    rounds = [(1, 15, 8, "Round 1: middle is 44"), (9, 15, 12, "Round 2: middle is 73"), (9, 11, 10, "Round 3: middle is 59")]
    for r, (lo, hi, mid, label) in enumerate(rounds):
        y = 90 + r * 120
        body.append(text(20, y - 8, label, size=22, anchor="start", bold=True, fill=LINE))
        for i, v in enumerate(vals):
            k = i + 1
            f = GREEN[0] if (k == mid and r == 2) else (AMBER[0] if k == mid else (BLUE[0] if lo <= k <= hi else "#e2e8f0"))
            c = GN if (k == mid and r == 2) else (AMBER[1] if k == mid else (BL if lo <= k <= hi else GR))
            body.append(f'<rect x="{20 + i * cw}" y="{y}" width="{cw}" height="52" fill="{f}" stroke="{c}" stroke-width="3"/>')
            body.append(text(20 + i * cw + cw / 2, y + 34, str(v), size=20, mono=True, bold=True, fill=INK if lo <= k <= hi else GR))
    body += [text(320, 452, "Each round the list left to search is about half as long.", size=22, fill=LINE)]
    write(n, svg(A(n, "Binary halving"), body))

    # 4. low, high, mid
    n = "logo2-low-high-mid.svg"
    body = [text(320, 36, "low, high and mid", size=28, bold=True)]
    rows = [(1, 15, 8), (9, 15, 12), (9, 11, 10)]
    for r, (lo, hi, mid) in enumerate(rows):
        y = 100 + r * 130
        body.append(text(14, y - 34, f"Round {r + 1}:  low {lo}   high {hi}   mid {mid}", size=22, anchor="start", bold=True, fill=LINE))
        for k in range(1, 16):
            x = 20 + (k - 1) * 40
            f = GREEN[0] if (k == mid and r == 2) else (AMBER[0] if k == mid else (BLUE[0] if lo <= k <= hi else "#e2e8f0"))
            col = GN if (k == mid and r == 2) else (AMBER[1] if k == mid else (BL if lo <= k <= hi else GR))
            body.append(f'<rect x="{x}" y="{y}" width="40" height="46" fill="{f}" stroke="{col}" stroke-width="3"/>')
            body.append(text(x + 20, y + 31, str(k), size=20, bold=True, fill=INK))
    body += [text(320, 452, "Shaded boxes are still possible. The shading shrinks.", size=22, fill=LINE)]
    write(n, svg(A(n, "low high mid"), body))

    # 5. Swap
    n = "logo2-swap.svg"
    body = [text(320, 36, "A swap needs a helper", size=28, bold=True)]
    steps = [("1  Save item 1 in t", [(50, BLUE), (20, GREEN)], "t = 50", ("t", None)),
             ("2  Copy item 2 into item 1", [(20, GREEN), (20, GREEN)], "t = 50", ("a", None)),
             ("3  Copy t into item 2", [(20, GREEN), (50, BLUE)], "t = 50", ("b", None))]
    for i, (lab, items, tv, _) in enumerate(steps):
        y = 80 + i * 130
        body.append(text(20, y + 12, lab, size=24, anchor="start", bold=True))
        for j, (v, c) in enumerate(items):
            x = 60 + j * 130
            body += [box(x, y + 28, 110, 56, c, rx=8), text(x + 55, y + 65, str(v), size=28, mono=True, bold=True, fill=c[1])]
        body += [box(420, y + 28, 150, 56, AMBER, rx=8), text(495, y + 65, tv, size=26, mono=True, bold=True, fill=AMBER[1])]
    body += [text(320, 466, "Without t, one value would be lost.", size=22, fill=LINE)]
    write(n, svg(A(n, "A swap"), body))

    # 6. One bubble pass
    n = "logo2-bubble-pass.svg"
    start = [50, 30, 90, 20, 70]
    states = [[50, 30, 90, 20, 70], [30, 50, 90, 20, 70], [30, 50, 90, 20, 70], [30, 50, 20, 90, 70], [30, 50, 20, 70, 90]]
    labels = ["Start", "50 > 30: swap", "50 < 90: stay", "90 > 20: swap", "90 > 70: swap"]
    body = [text(320, 36, "One pass of bubble sort", size=28, bold=True)]
    for i, st in enumerate(states):
        y = 70 + i * 78
        body.append(text(14, y + 34, labels[i], size=21, anchor="start", bold=True, fill=LINE))
        for j, v in enumerate(st):
            done = i == 4 and j == 4
            c = GREEN if done else (AMBER if (i > 0 and j in (i - 1, i)) else BLUE)
            body += [box(300 + j * 66, y, 60, 52, c, rx=6, sw=3), text(300 + j * 66 + 30, y + 35, str(v), size=22, mono=True, bold=True, fill=INK)]
    body += [text(320, 470, "90 bubbled to the end.", size=22, bold=True, fill=GN)]
    write(n, svg(A(n, "One pass"), body))

    # 7. All the passes
    n = "logo2-bubble-passes.svg"
    tab = [("Start", [50, 30, 90, 20, 70], 0), ("After pass 1", [30, 50, 20, 70, 90], 1), ("After pass 2", [30, 20, 50, 70, 90], 2), ("After pass 3", [20, 30, 50, 70, 90], 3), ("After pass 4", [20, 30, 50, 70, 90], 4)]
    body = [text(320, 36, "The passes of a bubble sort", size=28, bold=True)]
    for i, (lab, vs, k) in enumerate(tab):
        y = 70 + i * 78
        body.append(text(14, y + 34, lab, size=22, anchor="start", bold=True, fill=LINE))
        for j, v in enumerate(vs):
            c = GREEN if j >= 5 - min(k, 4) and k > 0 else BLUE
            body += [box(300 + j * 66, y, 60, 52, c, rx=6, sw=3), text(300 + j * 66 + 30, y + 35, str(v), size=22, mono=True, bold=True, fill=INK)]
    body += [text(320, 470, "Green: already in its final place.", size=22, bold=True, fill=GN)]
    write(n, svg(A(n, "Passes"), body))

    # 8. Frames of an animation
    n = "logo2-frames.svg"
    body = [text(320, 36, "An animation is many frames", size=28, bold=True)]
    for i in range(4):
        x = 20 + i * 154
        body += [box(x, 90, 140, 200, GREY, rx=8), f'<rect x="{x + 16 + i * 26}" y="170" width="34" height="34" fill="{BL}"/>', text(x + 70, 326, f"Frame {i + 1}", size=24, bold=True)]
        if i < 3:
            body.append(arrow(f"M{x + 142} 190H{x + 152}", width=4))
    body += [text(320, 392, "Each frame: CLEAN, draw, WAIT", size=26, bold=True, fill=LINE), text(320, 430, "The box moves a little each time.", size=22, fill=LINE)]
    write(n, svg(A(n, "Frames"), body))

    # 9. Sort frames
    n = "logo2-sort-frames.svg"
    sets = [[3, 1, 4, 2], [1, 3, 4, 2], [1, 2, 3, 4]]
    capt = ["A jumble", "After a swap", "In order"]
    body = [text(320, 36, "A sorting show in frames", size=28, bold=True)]
    for i, st in enumerate(sets):
        x = 20 + i * 206
        body.append(box(x, 70, 190, 270, GREY, rx=8))
        for j, v in enumerate(st):
            body.append(f'<rect x="{x + 18 + j * 42}" y="{320 - v * 52}" width="32" height="{v * 52}" fill="{RAIN[(v * 2 - 2) % 8]}"/>')
        body.append(text(x + 95, 372, capt[i], size=21, bold=True))
        if i < 2:
            body.append(arrow(f"M{x + 192} 200H{x + 204}", width=4))
    body.append(text(320, 430, "SORT calls FRAME after every swap.", size=24, bold=True, fill=LINE))
    write(n, svg(A(n, "Sort frames"), body))

    # 10. Key names
    n = "logo2-key-names.svg"
    body = [text(320, 36, "What READCHAR gives back", size=28, bold=True)]
    body += keybox(250, 80, 140, "up", BLUE, 28, 70) + keybox(100, 170, 140, "left", BLUE, 28, 70) + keybox(250, 170, 140, "down", BLUE, 28, 70) + keybox(400, 170, 140, "right", BLUE, 28, 70)
    body += [text(320, 276, "the arrow keys", size=22, fill=LINE)]
    body += keybox(60, 320, 140, "r", GREEN, 28, 66) + keybox(250, 320, 140, "space", GREEN, 28, 66) + keybox(440, 320, 140, "enter", GREEN, 28, 66)
    body += [text(130, 420, "letters: small", size=22, fill=LINE), text(320, 420, "the space bar", size=22, fill=LINE), text(510, 420, "the Enter key", size=22, fill=LINE),
             text(320, 462, "The name is a word, like \"left.", size=22, bold=True)]
    write(n, svg(A(n, "Key names"), body))

    # 11. Game loop
    n = "logo2-game-loop.svg"
    body = [text(320, 36, "A game loop", size=28, bold=True)]
    body += [*diamond(320, 120, 300, 100, "KEYP: key waiting?", AMBER, size=21), arrow("M470 120H508", width=4, marker="g", color=GN), text(489, 104, "yes", size=20, bold=True, fill=GN),
             *proc_box_(510, 92, 124, 56, "READCHAR", 19), arrow("M572 150V240H452", width=4),
             arrow("M320 172V212", width=4), text(338, 200, "no", size=20, bold=True, anchor="start", fill=RED[1]),
             *proc_box_(190, 214, 260, 52, "turn, FD 3, check", 22), arrow("M320 268V304", width=4),
             *proc_box_(190, 306, 260, 52, "WAIT 2", 24),
             f'<path d="M190 332H40V120H168" fill="none" stroke="{LINE}" stroke-width="4" marker-end="url(#a)"/>',
             text(320, 408, "FOREVER repeats this for ever.", size=24, bold=True, fill=LINE), text(320, 444, "Press Stop (or Esc) to end it.", size=22, fill=LINE)]
    write(n, svg(A(n, "Game loop"), body))

    # 12. Counting steps
    n = "logo2-count-steps.svg"
    body = [text(320, 36, "Counting steps for 8 items", size=28, bold=True)]
    body += [text(20, 90, "Linear search", size=24, anchor="start", bold=True)]
    body += cells(20, 106, [1, 2, 3, 4, 5, 6, 7, 8], cw=76, h=50, size=22, fills=["#e2e8f0"] * 8, col=BLUE, index=False)
    for i in range(8):
        body.append(f'<path d="M{58 + i * 76} 164l6 8l10 -14" fill="none" stroke="{GN}" stroke-width="4"/>')
    body += [text(620, 90, "8 steps", size=24, anchor="end", bold=True, fill=BL)]
    body += [text(20, 250, "Binary search", size=24, anchor="start", bold=True)]
    body += cells(20, 266, [1, 2, 3, 4, 5, 6, 7, 8], cw=76, h=50, size=22, fills=[BLUE[0]] * 3 + [AMBER[0], BLUE[0], AMBER[0], AMBER[0], AMBER[0]], col=BLUE, index=False)
    for i in (3, 5, 6, 7):
        body.append(f'<path d="M{58 + i * 76} 324l6 8l10 -14" fill="none" stroke="{GN}" stroke-width="4"/>')
    body += [text(620, 250, "4 steps", size=24, anchor="end", bold=True, fill=BL),
             text(320, 420, "Fewer steps means more efficient.", size=26, bold=True, fill=LINE), text(320, 456, "A tick is one step.", size=22, fill=LINE)]
    write(n, svg(A(n, "Counting steps"), body))

    # 13. Growth table
    n = "logo2-growth.svg"
    body = [text(320, 36, "Steps when the list doubles", size=28, bold=True)]
    cols_x = [90, 230, 390, 550]
    heads = ["items", "linear", "binary", "bubble"]
    for x, h in zip(cols_x, heads):
        body.append(text(x, 90, h, size=24, bold=True, fill=LINE))
    body.append(line(20, 104, 620, 104, color=LINE, width=3))
    rows = [("10", "10", "4", "45"), ("20", "20", "5", "190"), ("40", "40", "6", "780"), ("80", "80", "7", "3160")]
    for r, row in enumerate(rows):
        y = 150 + r * 56
        for x, v, c in zip(cols_x, row, [INK, BL, GN, RED[1]]):
            body.append(text(x, y, v, size=28, bold=True, mono=True, fill=c))
    body += [text(230, 392, "doubles", size=21, fill=BL, bold=True), text(390, 392, "adds one", size=21, fill=GN, bold=True), text(550, 392, "about 4 times", size=21, fill=RED[1], bold=True),
             text(320, 450, "The shape of the growth matters most.", size=24, fill=LINE, bold=True)]
    write(n, svg(A(n, "Growth"), body))

    # 14. Projects
    n = "logo2-projects.svg"
    body = [text(320, 36, "Choose one final project", size=28, bold=True)]
    for i, (lab, col) in enumerate([("A  Sorting Show", BLUE), ("B  Generative Art", PURPLE), ("C  Mine Run", GREEN)]):
        x = 16 + i * 210
        body += [box(x, 70, 198, 330, col, rx=12), text(x + 99, 108, lab, size=22, bold=True, fill=col[1])]
        body.append(f'<rect x="{x + 14}" y="124" width="170" height="220" fill="#ffffff" stroke="{col[1]}" stroke-width="2"/>')
    for j, v in enumerate([3, 1, 4, 2, 5, 6]):
        body.append(f'<rect x="{38 + j * 26}" y="{330 - v * 28}" width="20" height="{v * 28}" fill="{RAIN[j]}"/>')
    for x1, y1, x2, y2, k in walk_path(5, 325, 234, 90, 7, 5, c=(325, 234), lim=(70, 95)):
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RAIN[k]}" stroke-width="3" stroke-linecap="round"/>')
    body += [f'<circle cx="{490 + 74}" cy="160" r="14" fill="{GREEN[0]}" stroke="{GN}" stroke-width="4"/>'] + [f'<circle cx="{x}" cy="{y}" r="12" fill="{RED[0]}" stroke="{RED[1]}" stroke-width="4"/>' for x, y in ((520, 230), (570, 200), (540, 280))]
    body += [f'<path d="M450 330H560V176" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="8 7"/>', f'<circle cx="450" cy="330" r="9" fill="{INK}"/>']
    body += [text(320, 440, "Each project has two parts and a certificate.", size=24, bold=True, fill=LINE)]
    write(n, svg(A(n, "Projects"), body))

    # 15. Sorting show plan
    n = "logo2-show-plan.svg"
    body = [text(320, 36, "Plan the sorting show", size=28, bold=True)]
    jobs = [("1  ROW", "draw the bars,", "each in its colour", BLUE, 20, 80), ("2  SWAP", "change two items", "over", GREEN, 330, 80), ("3  SORT", "bubble sort,", "calls SWAP", AMBER, 20, 270), ("4  FRAME", "CLEAN, ROW,", "WAIT", PURPLE, 330, 270)]
    for t, a, b, c, x, y in jobs:
        body += [box(x, y, 290, 150, c, rx=12), text(x + 145, y + 46, t, size=28, bold=True, mono=True, fill=c[1]), text(x + 145, y + 90, a, size=22), text(x + 145, y + 120, b, size=22)]
    body += [arrow("M310 345H330", width=4), arrow("M200 270V232H500V230", width=4, dash=True), text(320, 462, "SORT calls SWAP and FRAME.", size=24, bold=True, fill=LINE)]
    write(n, svg(A(n, "Show plan"), body))

    # 16. Show finished
    n = "logo2-show-finished.svg"
    vs = [1, 2, 3, 4, 5, 6, 7, 8]
    body = [text(320, 36, "The finished sorting show", size=28, bold=True), box(40, 60, 560, 370, GREY, rx=8)]
    for j, v in enumerate(vs):
        body.append(f'<rect x="{80 + j * 62}" y="{400 - v * 38}" width="44" height="{v * 38}" fill="{RAIN[j]}"/>')
    body += [text(320, 462, "Shortest on the left, tallest on the right.", size=22, fill=LINE)]
    write(n, svg(A(n, "Show finished"), body))

    # 17. Random walk
    n = "logo2-s8-random-walk.svg"
    col5 = ["#dc2626", "#f97316", "#db2777", "#2563eb", "#16a34a"]
    body = [text(320, 36, "A random walk", size=28, bold=True), box(20, 56, 400, 400, GREY, rx=8)]
    for x1, y1, x2, y2, k in walk_path(3, 220, 256, 220, 12, 5, c=(220, 256), lim=(175, 185)):
        body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col5[k]}" stroke-width="3" stroke-linecap="round"/>')
    body += [box(436, 90, 190, 300, PURPLE, rx=10), text(531, 124, "Each step:", size=22, bold=True, fill=PURPLE[1])]
    for i, t in enumerate(["random colour", "random turn", "random distance", "too far? face", "the middle"]):
        body.append(text(531, 166 + i * 44 if i < 4 else 166 + 3 * 44 + 28, t, size=21))
    write(n, svg(A(n, "Random walk"), body))

    # 18. Art finished
    n = "logo2-art-finished.svg"
    col6 = ["#dc2626", "#f97316", "#eab308", "#16a34a", "#2563eb", "#7c3aed"]
    body = [text(320, 36, "Generative art", size=28, bold=True), box(20, 56, 600, 400, GREY, rx=8)]
    for seed, sx, sy, cnt, w in ((11, 150, 170, 120, 3), (12, 470, 190, 100, 5), (13, 320, 380, 80, 7)):
        for x1, y1, x2, y2, k in walk_path(seed, sx, sy, cnt, 14, 6, c=(320, 256), lim=(270, 185)):
            body.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col6[k]}" stroke-width="{w}" stroke-linecap="round"/>')
    write(n, svg(A(n, "Art finished"), body))

    # 19. Mine run plan
    n = "logo2-mine-run.svg"
    body = [text(320, 36, "Plan the Turtle Mine Run", size=28, bold=True), box(20, 56, 420, 400, GREY, rx=8)]
    body += [f'<circle cx="390" cy="104" r="20" fill="{GREEN[0]}" stroke="{GN}" stroke-width="5"/>'] + [f'<circle cx="{x}" cy="{y}" r="18" fill="{RED[0]}" stroke="{RED[1]}" stroke-width="5"/>' for x, y in ((170, 330), (260, 240), (340, 300))]
    body += [f'<path d="M60 420H390V130" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="9 8" marker-end="url(#a)"/>', f'<polygon points="60,404 48,430 72,430" fill="{INK}"/>']
    body += [text(60, 456, "", size=1), text(340, 96, "flag", size=20, bold=True, fill=GN, anchor="end")]
    for i, (t1, t2, c) in enumerate([("Steer with", "the arrow keys", BLUE), ("Near a mine:", "Boom!", RED), ("Near the flag:", "You win!", GREEN)]):
        y = 80 + i * 124
        body += [box(452, y, 176, 104, c, rx=10), text(540, y + 42, t1, size=20, bold=True, fill=c[1]), text(540, y + 76, t2, size=22, bold=True, fill=INK)]
    write(n, svg(A(n, "Mine run plan"), body))

    # 20. Mine run finished
    n = "logo2-mine-finished.svg"
    body = [text(320, 36, "The finished Mine Run", size=28, bold=True), box(40, 56, 560, 400, GREY, rx=8)]
    body += [f'<circle cx="540" cy="110" r="22" fill="{GREEN[0]}" stroke="{GN}" stroke-width="5"/>'] + [f'<circle cx="{x}" cy="{y}" r="18" fill="{RED[0]}" stroke="{RED[1]}" stroke-width="5"/>' for x, y in ((190, 350), (310, 260), (430, 330))]
    body += [f'<path d="M80 420H540V134" fill="none" stroke="{INK}" stroke-width="5"/>', f'<polygon points="80,404 68,430 92,430" fill="{INK}"/>', text(540, 80, "You win!", size=22, bold=True, fill=GN)]
    write(n, svg(A(n, "Mine run finished"), body))


def proc_box_(x, y, w, h, label, size=21):
    return proc_box(x, y, w, h, label, GREEN, size=size, mono=True)


if __name__ == "__main__":
    for fn in (section_1, section_2, section_3, section_4, section_5, section_6, section_7, section_8):
        if len(sys.argv) < 2 or fn.__name__ == sys.argv[1]:
            fn()
