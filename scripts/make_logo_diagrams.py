"""Draws the SVG diagrams for the Logo Course "Draw with Logo" into images/logo-course/.

Run:  python3 scripts/make_logo_diagrams.py
Same look as the HTML and Python Course diagrams: white background, Arial text, thick lines, 640 wide, text 20px or larger.
The turtle is drawn the same way as in the course editor (js/logo-course.js): a green turtle with a pen dot in its shell.
Every diagram gets a <title> for screen readers; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom.
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "images" / "logo-course"
OUT.mkdir(parents=True, exist_ok=True)

INK = "#1e293b"
LINE = "#475569"
BLUE = ("#dbeafe", "#1d4ed8")
GREEN = ("#dcfce7", "#15803d")
AMBER = ("#fef3c7", "#b45309")
RED = ("#fee2e2", "#b91c1c")
PURPLE = ("#ede9fe", "#6d28d9")
GREY = ("#f1f5f9", "#475569")
CODE_BG = "#0b1220"
MONO = "Consolas, 'DejaVu Sans Mono', monospace"
C_KW, C_NUM, C_TEXT, C_COM = "#7dd3fc", "#fbbf24", "#f8fafc", "#94a3b8"


def svg(title, body, h=480, w=640):
    extra = "".join(
        f'<marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
        f'<path d="M0 0L10 5L0 10z" fill="{col}"/></marker>'
        for mid, col in (("b", BLUE[1]), ("p", PURPLE[1])) if f'url(#{mid})' in "".join(body))   # blue and purple heads: Section 2 on
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, Helvetica, sans-serif">\n'
            f'  <title>{escape(title)}</title>\n'
            '  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{LINE}"/></marker>'
            '<marker id="r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{RED[1]}"/></marker>'
            '<marker id="g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{GREEN[1]}"/></marker>' + extra + '</defs>\n'
            f'  <rect width="{w}" height="{h}" fill="#ffffff"/>\n' + "\n".join("  " + b for b in body) + "\n</svg>\n")


def text(x, y, s, size=24, anchor="middle", fill=INK, bold=False, mono=False):
    fam = f' font-family="{MONO}"' if mono else ""
    wt = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{wt}{fam} xml:space="preserve">{escape(s)}</text>'


def box(x, y, w, h, col, rx=12, sw=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col[0]}" stroke="{col[1]}" stroke-width="{sw}"/>'


def arrow(d, color=LINE, width=4, marker="a", dash=False):
    da = ' stroke-dasharray="8 7"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{da} marker-end="url(#{marker})"/>'


def line(x1, y1, x2, y2, color=INK, width=5):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'


def code_panel(x, y, w, h, lines, size=22, pad=14):
    """A dark code box. Each line is a list of (text, colour) pieces, or a plain string split into a command and a number."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{CODE_BG}"/>']
    lh = size * 1.5
    for n, ln in enumerate(lines):
        ty = y + pad + size + n * lh
        if isinstance(ln, str):
            parts = ln.split(" ")
            ln = [(p + (" " if k < len(parts) - 1 else ""), C_NUM if p.replace(".", "").isdigit() else C_KW) for k, p in enumerate(parts)]
        spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in ln)
        out.append(f'<text x="{x + pad}" y="{ty}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>')
    return out


def turtle(x, y, heading=0, s=2.2, pen="#000000", pen_down=True):
    """The course turtle, centred on (x, y), facing heading degrees (0 = up, 90 = right)."""
    st = 'stroke="#14532d" stroke-width="1.4"'
    legs = "".join(f'<ellipse cx="{lx}" cy="{ly}" rx="3" ry="2.2" fill="#4d9a4f" {st}/>' for lx, ly in ((-7, -5), (7, -5), (-7, 6), (7, 6)))
    dot = (f'<circle r="3.4" fill="{pen}" stroke="#ffffff" stroke-width="1.4"/>' if pen_down
           else '<circle r="3.4" fill="none" stroke="#ffffff" stroke-width="1.6"/>')
    return (f'<g transform="translate({x} {y}) rotate({heading}) scale({s})">{legs}'
            f'<path d="M-1.4 9L0 11.2L1.4 9z" fill="#4d9a4f" {st}/><circle cy="-12.5" r="4.4" fill="#4d9a4f" {st}/>'
            '<circle cx="-1.6" cy="-13.6" r="0.9" fill="#14532d"/><circle cx="1.6" cy="-13.6" r="0.9" fill="#14532d"/>'
            f'<ellipse rx="7.5" ry="9.5" fill="#2f7d32" {st}/>{dot}</g>')


def paper(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#ffffff" stroke="#94a3b8" stroke-width="3"/>'


def section_1():
    # 1. The parts of the screen: code box, Run, drawing with the turtle
    write("logo-screen-parts.svg", svg("The code box, the Run button and the drawing with the turtle", [
        text(320, 44, "How Logo works", size=28, bold=True),
        text(150, 92, "1. Type commands", size=22, bold=True, fill=BLUE[1]),
        *code_panel(30, 110, 240, 110, ["FD 100", "BK 50"]),
        box(78, 250, 144, 52, ("#ffedd5", "#c2410c"), rx=10),
        text(150, 285, "▶ Run", size=24, bold=True, fill="#9a3412"),
        text(150, 340, "2. Press Run", size=22, bold=True, fill="#9a3412"),
        arrow("M226 276H346"),
        text(480, 92, "3. The turtle draws", size=22, bold=True, fill=GREEN[1]),
        paper(360, 110, 240, 300),
        line(480, 330, 480, 180),
        turtle(480, 255, 0),
        text(480, 450, "The drawing area is like paper", size=20, fill=LINE),
    ]))

    # 2. Where the turtle starts: the middle, facing up
    write("logo-turtle-start.svg", svg("The turtle starts in the middle of the drawing area, facing up", [
        text(320, 44, "Where the turtle starts", size=28, bold=True),
        paper(170, 80, 300, 300),
        f'<path d="M320 90V370M180 230H460" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="6 6"/>',
        turtle(320, 230, 0, s=2.2),
        arrow("M320 196V128", color=GREEN[1], marker="g"),
        text(352, 124, "facing up", size=22, anchor="start", fill=GREEN[1], bold=True),
        text(338, 268, "the middle", size=22, anchor="start", fill=BLUE[1], bold=True),
        text(320, 420, "This place is called HOME.", size=24, bold=True),
        text(320, 455, "The pen is down, so the turtle draws as it moves.", size=20, fill=LINE),
    ]))

    # 3. FORWARD and BACK
    write("logo-forward-back.svg", svg("FD moves the turtle forward the way it faces, and BK moves it back without turning round", [
        text(320, 44, "Forward and back", size=28, bold=True),
        text(160, 92, "FD 100", size=30, bold=True, mono=True, fill=BLUE[1]),
        paper(60, 110, 200, 300),
        line(160, 370, 160, 200),
        turtle(160, 182, 0),
        arrow("M206 362V212", color=BLUE[1]),
        text(214, 300, "100", size=22, anchor="start", fill=BLUE[1], bold=True),
        text(160, 445, "moves forward", size=22),
        text(480, 92, "BK 50", size=30, bold=True, mono=True, fill=PURPLE[1]),
        paper(380, 110, 200, 300),
        line(480, 180, 480, 290),
        turtle(480, 300, 0),
        arrow("M526 192V284", color=PURPLE[1]),
        text(534, 250, "50", size=22, anchor="start", fill=PURPLE[1], bold=True),
        text(480, 445, "moves back, still facing up", size=22),
    ]))

    # 4. Steps: bigger numbers make longer lines
    rows = [("FD 25", 25), ("FD 50", 50), ("FD 100", 100), ("FD 200", 200)]
    parts = [text(320, 44, "The number is how many steps", size=28, bold=True)]
    for k, (cmd, n) in enumerate(rows):
        y = 110 + k * 82
        parts += [text(40, y + 8, cmd, size=26, anchor="start", mono=True, bold=True, fill=BLUE[1]),
                  line(190, y, 190 + n * 1.5, y, width=7),
                  text(190 + n * 1.5 + 16, y + 8, f"{n} steps", size=20, anchor="start", fill=LINE)]
    parts.append(text(320, 440, "Bigger number, longer line.", size=24, bold=True))
    write("logo-steps.svg", svg("FD 25, FD 50, FD 100 and FD 200 draw longer and longer lines", parts))

    # 5. A space between the command and the number
    write("logo-spaces.svg", svg("FD 50 has a space between the command and the number. FD50 has no space, so Logo does not understand it", [
        text(320, 44, "Put a space before the number", size=28, bold=True),
        box(60, 90, 240, 250, GREEN),
        text(180, 140, "Right", size=26, bold=True, fill=GREEN[1]),
        *code_panel(100, 170, 160, 60, ["FD 50"], size=28),
        text(180, 290, "command, space,", size=20),
        text(180, 318, "number", size=20),
        box(340, 90, 240, 250, RED),
        text(460, 140, "Wrong", size=26, bold=True, fill=RED[1]),
        *code_panel(380, 170, 160, 60, [[("FD50", C_TEXT)]], size=28),
        text(460, 290, "Logo reads FD50", size=20),
        text(460, 318, "as one word", size=20),
        text(320, 400, "Logo needs a space to see where", size=22),
        text(320, 432, "the command ends and the number starts.", size=22),
    ]))

    # 6. CS and HOME
    write("logo-clear-home.svg", svg("CS wipes the drawing and sends the turtle home. HOME sends the turtle home and keeps the drawing", [
        text(320, 44, "Starting again", size=28, bold=True),
        text(160, 92, "CS", size=30, bold=True, mono=True, fill=RED[1]),
        paper(60, 110, 200, 260),
        turtle(160, 240, 0),
        text(160, 405, "wipes the drawing", size=21),
        text(160, 433, "and goes home", size=21),
        text(480, 92, "HOME", size=30, bold=True, mono=True, fill=GREEN[1]),
        paper(380, 110, 200, 260),
        line(480, 240, 480, 140),
        turtle(480, 240, 0),
        arrow("M530 150V228", color=GREEN[1], marker="g", dash=True),
        text(480, 405, "keeps the drawing", size=21),
        text(480, 433, "and goes home", size=21),
    ]))

    # 7. Commands run in order, from the top
    write("logo-in-order.svg", svg("Logo runs the commands one at a time, from the top line to the bottom line", [
        text(320, 44, "One command at a time, in order", size=28, bold=True),
        *code_panel(40, 90, 230, 160, ["FD 100", "BK 40", "FD 80"], size=26),
        text(30, 126, "1", size=22, anchor="end", fill=LINE, bold=True),
        text(30, 165, "2", size=22, anchor="end", fill=LINE, bold=True),
        text(30, 204, "3", size=22, anchor="end", fill=LINE, bold=True),
        arrow("M150 268V330", color=LINE),
        text(150, 362, "top to bottom", size=22, bold=True),
        paper(330, 80, 270, 360),
        line(440, 420, 440, 182),
        turtle(440, 182, 0),
        arrow("M486 420V256", color=BLUE[1]),
        text(476, 340, "1", size=22, anchor="end", fill=BLUE[1], bold=True),
        arrow("M516 250V312", color=PURPLE[1]),
        text(528, 290, "2", size=22, anchor="start", fill=PURPLE[1], bold=True),
        arrow("M546 318V188", color=BLUE[1]),
        text(558, 258, "3", size=22, anchor="start", fill=BLUE[1], bold=True),
    ]))

    # 8. Long and short names
    rows = [("FORWARD", "FD"), ("BACK", "BK"), ("CLEARSCREEN", "CS"), ("HOME", "HOME")]
    parts = [text(320, 44, "Long names and short names", size=28, bold=True),
             text(190, 96, "Long name", size=22, bold=True, fill=LINE), text(470, 96, "Short name", size=22, bold=True, fill=LINE)]
    for k, (long, short) in enumerate(rows):
        y = 140 + k * 66
        parts += [box(60, y - 34, 260, 50, BLUE, rx=10, sw=2), text(190, y, long, size=24, mono=True, bold=True, fill=BLUE[1]),
                  text(380, y, "=", size=28, bold=True),
                  box(400, y - 34, 140, 50, GREEN, rx=10, sw=2), text(470, y, short, size=24, mono=True, bold=True, fill=GREEN[1])]
    parts += [text(320, 420, "Both names do the same thing.", size=24, bold=True),
              text(320, 452, "Small or capital letters both work: fd 50 = FD 50", size=20, fill=LINE)]
    write("logo-names.svg", svg("FORWARD is FD, BACK is BK and CLEARSCREEN is CS. HOME has no short name", parts))


def pt(cx, cy, r, bearing):
    """The point r away from (cx, cy) in the direction bearing (0 = up, 90 = right), as the turtle's heading works."""
    a = math.radians(bearing)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def arc_arrow(cx, cy, r, b0, b1, color=BLUE[1], marker="b", width=5):
    """A curved arrow round (cx, cy) from heading b0 to heading b1. A bigger b1 turns right (clockwise)."""
    x0, y0 = pt(cx, cy, r, b0)
    x1, y1 = pt(cx, cy, r, b1)
    large = 1 if abs(b1 - b0) > 180 else 0
    sweep = 1 if b1 > b0 else 0
    return arrow(f"M{x0:.1f} {y0:.1f}A{r} {r} 0 {large} {sweep} {x1:.1f} {y1:.1f}", color=color, width=width, marker=marker)


def arc_line(cx, cy, r, b0, b1, color=GREY[1], width=4):
    """A curved line (no arrow head) between two headings, to mark an angle."""
    x0, y0 = pt(cx, cy, r, b0)
    x1, y1 = pt(cx, cy, r, b1)
    return (f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {1 if abs(b1 - b0) > 180 else 0} {1 if b1 > b0 else 0} {x1:.1f} {y1:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="{width}"/>')


def ghost(x, y, heading=0, s=2.2):
    """A faded turtle: where the turtle was facing before it turned."""
    return f'<g opacity="0.3">{turtle(x, y, heading, s)}</g>'


def poly(points, color=INK, width=7, close=False):
    d = "M" + "L".join(f"{x} {y}" for x, y in points) + ("z" if close else "")
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def badge(x, y, label, col=RED, r=24, size=20):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>'
            + text(x, y + size * 0.35, label, size=size, bold=True, fill=col[1]))


def section_2():
    # 1. RT and LT turn the turtle on the spot
    write("logo-turn-arrows.svg", svg("RT 90 turns the turtle right, a quarter of the way round. LT 90 turns it left", [
        text(320, 44, "Turning on the spot", size=28, bold=True),
        text(160, 92, "RT 90", size=30, bold=True, mono=True, fill=BLUE[1]),
        paper(60, 110, 200, 300),
        ghost(160, 270, 0), turtle(160, 270, 90), arc_arrow(160, 270, 72, 0, 90),
        text(160, 445, "turns right, like a clock", size=21),
        text(480, 92, "LT 90", size=30, bold=True, mono=True, fill=PURPLE[1]),
        paper(380, 110, 200, 300),
        ghost(480, 270, 0), turtle(480, 270, 270), arc_arrow(480, 270, 72, 0, -90, color=PURPLE[1], marker="p"),
        text(480, 445, "turns left, the other way", size=21),
    ]))

    # 2. Turn first, then walk
    write("logo-turn-then-walk.svg", svg("The turtle walks up with FD 80, turns right with RT 90 on the spot, then walks to the right with FD 80", [
        text(320, 44, "Turn first, then walk", size=28, bold=True),
        *code_panel(20, 90, 190, 146, ["FD 80", "RT 90", "FD 80"], size=26),
        text(30, 290, "1  walk up", size=22, anchor="start", fill=BLUE[1], bold=True),
        text(30, 330, "2  turn right", size=22, anchor="start", fill=RED[1], bold=True),
        text(30, 370, "3  walk right", size=22, anchor="start", fill=GREEN[1], bold=True),
        paper(250, 70, 370, 370),
        line(330, 380, 330, 228, color=BLUE[1], width=7),
        line(330, 228, 482, 228, color=GREEN[1], width=7),
        arc_arrow(330, 228, 38, 0, 90, color=RED[1], marker="r"),
        turtle(482, 228, 90, s=2),
        badge(298, 306, "1", BLUE, r=18), badge(290, 200, "2", RED, r=18), badge(406, 256, "3", GREEN, r=18),
    ]))

    # 3. Degrees: a whole circle is 360
    cx, cy, r = 320, 262, 128
    ticks = []
    for b, lab, lx, ly, anc in ((0, "0 or 360", 320, 100, "middle"), (90, "90", 482, 270, "start"), (180, "180", 320, 436, "middle"), (270, "270", 158, 270, "end")):
        x0, y0 = pt(cx, cy, r - 14, b)
        x1, y1 = pt(cx, cy, r + 14, b)
        ticks += [line(round(x0), round(y0), round(x1), round(y1), color=INK, width=6), text(lx, ly, lab, size=26, anchor=anc, bold=True, fill=INK)]
    write("logo-degree-circle.svg", svg("A whole circle is 360 degrees. Going round clockwise from up: 90 degrees is right, 180 is down, 270 is left, 360 is back at the start", [
        text(320, 44, "A whole circle is 360 degrees", size=28, bold=True),
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f8fafc" stroke="{LINE}" stroke-width="5"/>',
        *ticks,
        turtle(cx, cy, 0, s=2.2),
        arc_arrow(cx, cy, 80, 12, 78),
        arc_arrow(cx, cy, 80, 102, 168),
        arc_arrow(cx, cy, 80, 192, 258),
        arc_arrow(cx, cy, 80, 282, 348),
        text(320, 470, "Turn right: the number gets bigger as you go round.", size=20, fill=LINE),
    ]))

    # 4. Quarter, half and full turns
    parts = [text(320, 44, "Three turns you will use a lot", size=28, bold=True)]
    for x, title, cmd, new_heading, cap1, cap2, big in ((20, "Quarter turn", "RT 90", 90, "a corner,", "like a book", False),
                                                       (225, "Half turn", "RT 180", 180, "face the", "opposite way", False),
                                                       (430, "Full turn", "RT 360", 0, "all the way round,", "back to the start", True)):
        mid = x + 95
        parts += [box(x, 76, 190, 380, GREY, rx=12, sw=2), text(mid, 114, title, size=24, bold=True),
                  text(mid, 154, cmd, size=28, bold=True, mono=True, fill=BLUE[1]),
                  ghost(mid, 275, 0, s=2), turtle(mid, 275, new_heading, s=2),
                  arc_arrow(mid, 275, 66, 0, 355 if big else new_heading),
                  text(mid, 396, cap1, size=20, fill=LINE), text(mid, 422, cap2, size=20, fill=LINE)]
    write("logo-quarter-half-full.svg", svg("A quarter turn is RT 90, a half turn is RT 180 and a full turn is RT 360", parts))

    # 5. Small turns
    ox, oy = 210, 410
    rays = [(0, "start", GREY[1]), (30, "RT 30", GREEN[1]), (45, "RT 45", AMBER[1]), (90, "RT 90", BLUE[1])]
    parts = [text(320, 44, "A small number is a small turn", size=28, bold=True)]
    for b, lab, col in rays:
        ex, ey = pt(ox, oy, 250, b)
        dash = ' stroke-dasharray="10 8"' if b == 0 else ""
        parts.append(f'<line x1="{ox}" y1="{oy}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{col}" stroke-width="6" stroke-linecap="round"{dash}/>')
        parts.append(text(round(ex) + 14, round(ey) + 8 if b else round(ey) + 4, lab if b else "facing up", size=24, anchor="start", bold=True, fill=col, mono=bool(b)))
    parts += [turtle(ox, oy, 0, s=1.8), arc_line(ox, oy, 70, 0, 90, color=LINE),
              text(320, 470, "You can turn any number of degrees.", size=22, bold=True)]
    write("logo-small-turns.svg", svg("RT 30, RT 45 and RT 90 turn the turtle from facing up by a small, a medium and a quarter turn", parts))

    # 6. A square: four sides, four turns of 90
    s0 = (300, 390)
    pts = [s0, (300, 190), (500, 190), (500, 390), s0]
    cols = [BLUE[1], GREEN[1], AMBER[1], PURPLE[1]]
    parts = [text(320, 44, "A square: 4 sides and 4 turns of 90", size=28, bold=True),
             *code_panel(20, 80, 160, 300, ["FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90"], size=22),
             paper(200, 76, 420, 396)]
    for k in range(4):
        parts.append(line(*pts[k], *pts[k + 1], color=cols[k], width=8))
    parts += [turtle(300, 390, 0, s=1.7),
              text(278, 296, "1", size=26, anchor="end", bold=True, fill=cols[0]), text(400, 170, "2", size=26, bold=True, fill=cols[1]),
              text(522, 296, "3", size=26, anchor="start", bold=True, fill=cols[2]), text(400, 424, "4", size=26, bold=True, fill=cols[3]),
              badge(268, 168, "90"), badge(532, 168, "90"), badge(532, 414, "90"), badge(268, 440, "90"),
              text(400, 288, "turn 90", size=20, fill=LINE), text(400, 314, "at every corner", size=20, fill=LINE)]
    write("logo-square-steps.svg", svg("A square is four sides of FD 100, each followed by RT 90. The four turns are all 90 degrees", parts))

    # 7. A square and a rectangle side by side
    parts = [text(320, 44, "Square and rectangle", size=28, bold=True),
             paper(20, 70, 280, 330), paper(340, 70, 280, 330),
             text(160, 102, "Square", size=24, bold=True), text(480, 102, "Rectangle", size=24, bold=True),
             poly([(100, 190), (220, 190), (220, 310), (100, 310)], color=BLUE[1], close=True),
             text(160, 176, "100", size=22, bold=True, fill=BLUE[1]), text(160, 342, "100", size=22, bold=True, fill=BLUE[1]),
             text(88, 258, "100", size=22, anchor="end", bold=True, fill=BLUE[1]), text(232, 258, "100", size=22, anchor="start", bold=True, fill=BLUE[1]),
             poly([(424, 140), (536, 140), (536, 350), (424, 350)], color=GREEN[1], close=True),
             text(480, 128, "80", size=22, bold=True, fill=GREEN[1]), text(480, 380, "80", size=22, bold=True, fill=GREEN[1]),
             text(412, 252, "150", size=22, anchor="end", bold=True, fill=GREEN[1]), text(548, 252, "150", size=22, anchor="start", bold=True, fill=GREEN[1]),
             text(160, 430, "4 sides the same", size=20, fill=LINE), text(480, 430, "2 long sides, 2 short sides", size=20, fill=LINE),
             text(320, 464, "Every corner is a turn of 90.", size=22, bold=True)]
    write("logo-rectangle.svg", svg("A square has four sides of 100. A rectangle has two long sides of 150 and two short sides of 80. Every corner is a turn of 90", parts))

    # 8. The triangle trick: turn 120, not 60
    A, B, C = (170, 390), (170, 220), (317, 305)
    parts = [text(320, 44, "The triangle trick", size=28, bold=True),
             paper(30, 70, 380, 390),
             f'<line x1="{B[0]}" y1="{B[1]}" x2="{B[0]}" y2="130" stroke="#94a3b8" stroke-width="4" stroke-dasharray="8 8"/>',
             text(B[0] + 12, 140, "straight on", size=20, anchor="start", fill=LINE),
             poly([A, B, C, A], color=INK, width=7),
             arc_arrow(B[0], B[1], 52, 0, 120),
             text(246, 178, "turn 120", size=24, anchor="start", bold=True, fill=BLUE[1]),
             arc_line(B[0], B[1], 36, 120, 180, color=RED[1]),
             text(200, 286, "60", size=22, anchor="start", bold=True, fill=RED[1]),
             turtle(B[0], B[1], 0, s=1.4),
             box(425, 100, 195, 150, RED), text(522, 138, "Not 60", size=26, bold=True, fill=RED[1]),
             text(522, 176, "60 is the angle", size=20), text(522, 202, "inside the corner.", size=20), text(522, 228, "Do not turn it.", size=20),
             box(425, 280, 195, 150, GREEN), text(522, 318, "Turn 120", size=26, bold=True, fill=GREEN[1]),
             text(522, 356, "Use RT 120 at", size=20), text(522, 382, "every corner of", size=20), text(522, 408, "an equal triangle.", size=20)]
    write("logo-triangle-trick.svg", svg("A triangle with three equal sides. The inside of each corner is 60 degrees, but the turtle turns 120 degrees to face along the next side", parts))

    # 9. The turns add up to 360
    parts = [text(320, 44, "The turns add up", size=28, bold=True),
             poly([(70, 200), (70, 110), (148, 155), (70, 200)], color=BLUE[1], width=7),
             text(220, 168, "120 + 120 + 120 = 360", size=28, anchor="start", bold=True, mono=True, fill=BLUE[1]),
             poly([(70, 390), (70, 300), (160, 300), (160, 390), (70, 390)], color=GREEN[1], width=7),
             text(220, 358, "90 + 90 + 90 + 90 = 360", size=28, anchor="start", bold=True, mono=True, fill=GREEN[1]),
             f'<line x1="30" y1="244" x2="610" y2="244" stroke="#cbd5e1" stroke-width="3"/>',
             text(320, 436, "All the turns make one full turn:", size=24, bold=True),
             text(320, 468, "360 degrees.", size=24, bold=True, fill=RED[1])]
    write("logo-turns-add-up.svg", svg("A triangle has three turns of 120, a square has four turns of 90. Each set of turns adds up to 360", parts))

    # 10. Heading
    parts = [text(320, 34, "Heading: which way the turtle faces", size=26, bold=True),
             turtle(320, 262, 0, s=2.2),
             arrow("M320 196V130", color=GREEN[1], marker="g"), text(320, 90, "0  up", size=26, bold=True, fill=GREEN[1]), text(320, 118, "the start", size=20, fill=LINE),
             arrow("M386 262H452", color=BLUE[1], marker="b"), text(466, 258, "90  right", size=26, anchor="start", bold=True, fill=BLUE[1]), text(466, 288, "RT 90", size=20, anchor="start", fill=LINE, mono=True),
             arrow("M320 328V394", color=AMBER[1]), text(320, 430, "180  down", size=26, bold=True, fill=AMBER[1]), text(320, 458, "RT 180", size=20, fill=LINE, mono=True),
             arrow("M254 262H188", color=PURPLE[1], marker="p"), text(174, 258, "270  left", size=26, anchor="end", bold=True, fill=PURPLE[1]), text(174, 288, "LT 90", size=20, anchor="end", fill=LINE, mono=True)]
    write("logo-heading-compass.svg", svg("Heading 0 is up, 90 is right, 180 is down and 270 is left. The turtle starts with heading 0", parts))

    # 11. RT adds to the heading, LT takes away
    parts = [text(320, 44, "Turns change the heading", size=28, bold=True)]
    steps = [(0, None), (90, "RT 90"), (180, "RT 90"), (90, "LT 90")]
    for k, (h, cmd) in enumerate(steps):
        x = 15 + k * 170
        parts += [box(x, 110, 90, 170, GREY, rx=12, sw=2), turtle(x + 45, 195, h, s=1.7),
                  text(x + 45, 318, f"heading {h}", size=21, bold=True)]
        if cmd:
            col, mk = (BLUE[1], "b") if cmd.startswith("RT") else (PURPLE[1], "p")
            parts += [arrow(f"M{x - 74} 200H{x - 6}", color=col, marker=mk), text(x - 40, 176, cmd, size=20, bold=True, mono=True, fill=col)]
    parts += [text(320, 380, "RT adds to the heading. LT takes away.", size=24, bold=True),
              text(320, 416, "Past 360, the count starts again at 0.", size=22, fill=LINE)]
    write("logo-heading-adds.svg", svg("The heading starts at 0. RT 90 makes it 90, another RT 90 makes it 180, then LT 90 takes it back to 90", parts))

    # 12. The house plan
    S = 140
    bl, tl, tr, br = (150, 400), (150, 260), (290, 260), (290, 400)
    apex = (220, round(260 - S * 0.866))
    parts = [text(320, 44, "The house plan", size=28, bold=True), paper(30, 70, 330, 390),
             poly([bl, tl, tr, br, bl], color=BLUE[1], width=8),
             poly([tl, apex, tr], color=RED[1], width=8),
             f'<line x1="{tl[0]}" y1="{tl[1]}" x2="{tl[0]}" y2="196" stroke="#94a3b8" stroke-width="4" stroke-dasharray="8 8"/>',
             arc_arrow(tl[0], tl[1], 46, 0, 30, color=RED[1], marker="r"),
             text(tl[0] - 14, 214, "RT 30", size=22, anchor="end", bold=True, mono=True, fill=RED[1]),
             turtle(bl[0], bl[1], 0, s=1.5),
             box(385, 100, 235, 150, BLUE), text(502, 138, "1  The walls", size=24, bold=True, fill=BLUE[1]),
             text(502, 174, "A square.", size=20), text(502, 200, "4 sides of 100,", size=20), text(502, 226, "4 turns of 90.", size=20),
             box(385, 275, 235, 170, RED), text(502, 313, "2  The roof", size=24, bold=True, fill=RED[1]),
             text(502, 349, "Walk up the wall,", size=20), text(502, 375, "turn RT 30, then", size=20), text(502, 401, "draw a triangle", size=20), text(502, 427, "with turns of 120.", size=20)]
    write("logo-house-plan.svg", svg("A house is a square for the walls and a triangle for the roof. After the square, walk up the left wall, turn right 30 degrees, then draw the triangle with turns of 120", parts))


def swatch(x, y, w, h, col, label=None, lc=INK, size=22):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{col}" stroke="#475569" stroke-width="2.5"/>']
    if label:
        out.append(text(x + w / 2, y + h + 28, label, size=size, bold=True, fill=lc))
    return out


def section_3():
    # 1. Pen down and pen up
    write("logo-pen-up-down.svg", svg("With the pen down the turtle draws a line as it walks. With the pen up it walks without drawing", [
        text(320, 44, "The pen: down or up", size=28, bold=True),
        text(160, 92, "PD  pen down", size=24, bold=True, mono=True, fill=GREEN[1]),
        text(480, 92, "PU  pen up", size=24, bold=True, mono=True, fill=AMBER[1]),
        paper(30, 110, 260, 290), paper(350, 110, 260, 290),
        line(160, 360, 160, 230, color=INK, width=7),
        turtle(160, 220, 0, s=2, pen=INK, pen_down=True),
        f'<path d="M480 360V230" stroke="#94a3b8" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round" fill="none"/>',
        turtle(480, 220, 0, s=2, pen_down=False),
        text(160, 436, "The turtle draws a line.", size=21), text(160, 462, "The dot in its shell is filled.", size=19, fill=LINE),
        text(480, 436, "The turtle moves. No line!", size=21), text(480, 462, "The dot in its shell is empty.", size=19, fill=LINE)]))

    # 2. A dashed line
    parts = [text(320, 44, "Draw, gap, draw", size=28, bold=True),
             *code_panel(24, 84, 190, 250, ["FD 30", "PU", "FD 20", "PD", "FD 30"], size=24),
             paper(300, 70, 320, 396),
             line(460, 420, 460, 340, color=BLUE[1], width=9),
             '<path d="M460 340V280" stroke="#94a3b8" stroke-width="4" stroke-dasharray="3 9" stroke-linecap="round" fill="none"/>',
             line(460, 280, 460, 200, color=BLUE[1], width=9),
             turtle(460, 190, 0, s=1.7),
             text(440, 386, "draw", size=22, anchor="end", bold=True, fill=BLUE[1]),
             text(440, 316, "gap", size=22, anchor="end", bold=True, fill=LINE),
             text(440, 246, "draw", size=22, anchor="end", bold=True, fill=BLUE[1]),
             text(120, 372, "PU makes the gap.", size=21, bold=True), text(120, 402, "PD starts drawing", size=21), text(120, 430, "again.", size=21)]
    write("logo-dashed-line.svg", svg("FD 30, PU, FD 20, PD, FD 30 draws a line, then a gap, then a line", parts))

    # 3. Colour names
    names = [("red", "#ff0000"), ("orange", "#ffa500"), ("yellow", "#ffff00"), ("green", "#008000"),
             ("blue", "#0000ff"), ("purple", "#800080"), ("pink", "#ffc0cb"), ("brown", "#a52a2a")]
    parts = [text(320, 44, "Colour names", size=28, bold=True), text(320, 80, "SETPC red    SETPC blue    SETPC pink", size=22, mono=True, fill=BLUE[1], bold=True)]
    for k, (nm, hx) in enumerate(names):
        cx, cy = 28 + (k % 4) * 152, 120 + (k // 4) * 160
        parts += swatch(cx, cy, 130, 90, hx, nm)
    parts.append(text(320, 462, "Write the name in small letters or capitals.", size=20, fill=LINE))
    write("logo-colour-names.svg", svg("Colour names you can use after SETPC: red, orange, yellow, green, blue, purple, pink and brown", parts))

    # 4. Colour numbers 0 to 15
    pal = ["#000000", "#0000ff", "#00ff00", "#00ffff", "#ff0000", "#ff00ff", "#ffff00", "#ffffff",
           "#9b603b", "#c58812", "#64a240", "#78bbbb", "#ff9577", "#9071d0", "#ffa300", "#b7b7b7"]
    parts = [text(320, 44, "Colour numbers: 0 to 15", size=28, bold=True)]
    for k, hx in enumerate(pal):
        cx, cy = 28 + (k % 4) * 152, 66 + (k // 4) * 90
        r, g, b = int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16)
        tc = "#ffffff" if (r * 0.3 + g * 0.59 + b * 0.11) < 110 else INK
        parts += [f'<rect x="{cx}" y="{cy}" width="130" height="76" rx="10" fill="{hx}" stroke="#475569" stroke-width="2.5"/>',
                  text(cx + 65, cy + 50, str(k), size=34, bold=True, fill=tc)]
    parts.append(text(320, 446, "SETPC 4 gives a red pen.  SETPC 1 gives a blue pen.", size=21, bold=True))
    parts.append(text(320, 472, "Only 0 to 15 work. SETPC 16 gives a mistake.", size=20, fill=RED[1], bold=True))
    write("logo-colour-numbers.svg", svg("The colour numbers 0 to 15: 0 black, 1 blue, 2 green, 3 cyan, 4 red, 5 magenta, 6 yellow, 7 white and more", parts))

    # 5. Mix your own colour: [r g b]
    parts = [text(320, 44, "Mix your own colour", size=28, bold=True),
             text(320, 90, "SETPC [255 128 0]", size=30, bold=True, mono=True, fill=BLUE[1])]
    for k, (nm, num, col, bar) in enumerate([("red", 255, RED, 1.0), ("green", 128, GREEN, 0.5), ("blue", 0, BLUE, 0.0)]):
        bx = 40 + k * 190
        parts += [box(bx, 120, 170, 160, col), text(bx + 85, 158, nm, size=24, bold=True, fill=col[1]),
                  text(bx + 85, 214, str(num), size=44, bold=True, fill=INK),
                  f'<rect x="{bx + 20}" y="238" width="130" height="16" rx="8" fill="#ffffff" stroke="{col[1]}" stroke-width="2"/>',
                  f'<rect x="{bx + 20}" y="238" width="{130 * bar:.0f}" height="16" rx="8" fill="{col[1]}"/>']
    parts += [arrow("M320 292V338"), *swatch(220, 346, 200, 66, "#ff8000", "orange"),
              text(320, 468, "Each number is from 0 (none) to 255 (the most).", size=20, fill=LINE)]
    write("logo-colour-rgb.svg", svg("A list of three numbers in square brackets mixes red, green and blue. Red 255, green 128 and blue 0 make orange", parts))

    # 6. Pen sizes
    parts = [text(320, 44, "Pen size", size=28, bold=True)]
    for k, (sz, wd) in enumerate([(1, 2), (3, 5), (6, 9), (10, 15), (20, 24)]):
        y = 104 + k * 70
        parts += [text(30, y + 8, f"SETPENSIZE {sz}", size=22, anchor="start", mono=True, bold=True, fill=BLUE[1]),
                  line(330, y, 600, y, color=INK, width=wd)]
    parts.append(text(320, 462, "A bigger number makes a thicker line. The pen starts at size 1.", size=20, fill=LINE))
    write("logo-pen-size.svg", svg("SETPENSIZE changes how thick the lines are: sizes 1, 3, 6, 10 and 20", parts))

    # 7. Hide and show the turtle
    ell = [(150, 360), (150, 220), (230, 220)]
    parts = [text(320, 44, "Hide and show the turtle", size=28, bold=True),
             paper(30, 80, 280, 330), paper(330, 80, 280, 330),
             text(170, 112, "Turtle shown", size=22, bold=True, fill=GREEN[1]), text(470, 112, "HT  Turtle hidden", size=22, bold=True, mono=True, fill=AMBER[1]),
             poly(ell, color=INK, width=7), turtle(230, 220, 90, s=1.8),
             poly([(x + 300, y) for x, y in ell], color=INK, width=7),
             text(470, 440, "The lines are still drawn!", size=22, bold=True),
             text(170, 440, "ST brings the turtle back.", size=22, bold=True, fill=GREEN[1])]
    write("logo-hide-show.svg", svg("With the turtle shown you can see it. After HT the turtle is hidden but the lines are still drawn. ST shows it again", parts))

    # 8. Fill steps
    def sq(x0, y0, size=100, col=INK, fill=None, w=7):
        f = f'fill="{fill}"' if fill else 'fill="none"'
        return f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" {f} stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>'
    parts = [text(320, 44, "How to fill a shape", size=28, bold=True)]
    for k, (head, sub) in enumerate([("1  Close it", "Draw every side"), ("2  Step inside", "PU RT 45 FD 50"), ("3  FILL", "SETFC yellow")]):
        px = 15 + k * 210
        parts += [paper(px, 70, 190, 270), text(px + 95, 372, head, size=24, bold=True, fill=BLUE[1]), text(px + 95, 404, sub, size=19, mono=(k > 0), fill=LINE)]
    parts += [sq(60, 160), turtle(60, 260, 0, s=1.5),
              text(105, 128, "turtle on the line", size=17, fill=RED[1], bold=True),
              sq(270, 160), turtle(320, 210, 45, s=1.5, pen_down=False),
              sq(480, 160, fill="#ffff00"), turtle(530, 210, 45, s=1.5, pen_down=False)]
    parts.append(text(320, 452, "FILL colours the space round the turtle, up to the lines.", size=21, bold=True))
    write("logo-fill-steps.svg", svg("To fill a shape, draw all its sides, step inside it with the pen up, then use FILL", parts))

    # 9. A gap lets the colour leak
    parts = [text(320, 44, "Close the shape!", size=28, bold=True),
             paper(30, 80, 280, 330), paper(330, 80, 280, 330),
             sq(90, 150, 160, fill="#ffff00", w=7),
             f'<rect x="331" y="81" width="278" height="328" rx="5" fill="#ffd9a0"/>',
             f'<path d="M390 150H550V310M390 150V310" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
             f'<rect x="395" y="154" width="150" height="150" fill="#ffd9a0"/>',
             text(170, 120, "Closed", size=24, bold=True, fill=GREEN[1]), text(470, 120, "A gap!", size=24, bold=True, fill=RED[1]),
             text(170, 440, "The colour stays inside.", size=21), text(470, 440, "The colour leaks out", size=21), text(470, 466, "over the whole screen.", size=21)]
    write("logo-fill-leak.svg", svg("A closed shape keeps the fill colour inside. A shape with a gap lets the colour spread over the whole drawing area", parts))


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


if __name__ == "__main__":
    import sys
    for fn in (section_1, section_2, section_3):
        if len(sys.argv) < 2 or fn.__name__ == sys.argv[1]:
            fn()
