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


def turtle_path(cmds, x0, y0, scale=1.0, h0=0):
    """Walks a list of ("FD", n) / ("RT", n) moves from (x0, y0) and returns the corner points (SVG y goes down)."""
    x, y, h, pts = x0, y0, h0, [(x0, y0)]
    for c, n in cmds:
        if c == "FD":
            x, y = pt(x, y, n * scale, h)
            pts.append((round(x, 1), round(y, 1)))
        else:
            h += n
    return pts


def polygon_pts(sides, size, x0, y0, scale=1.0, h0=0):
    return turtle_path([("FD", size), ("RT", 360 / sides)] * sides, x0, y0, scale, h0)


def centred(pts, cx, cy):
    """Moves a list of points so the middle of their bounding box is at (cx, cy)."""
    xs, ys = [a for a, b in pts], [b for a, b in pts]
    dx, dy = cx - (min(xs) + max(xs)) / 2, cy - (min(ys) + max(ys)) / 2
    return [(round(a + dx, 1), round(b + dy, 1)) for a, b in pts]


def section_4():
    # 1. The long way and the short way
    long_code = ["FD 100", "RT 90"] * 4
    sq = polygon_pts(4, 100, 350, 390, 1.6)
    write("logo-repeat-long-short.svg", svg("Eight lines of code, FD 100 and RT 90 four times, draw the same square as one line: REPEAT 4 [FD 100 RT 90]", [
        text(320, 40, "The long way and the short way", size=28, bold=True),
        text(105, 78, "The long way", size=22, bold=True, fill=RED[1]),
        *code_panel(20, 90, 170, 300, long_code, size=20, pad=12),
        text(105, 424, "8 lines", size=24, bold=True, fill=RED[1]),
        text(430, 78, "The short way", size=22, bold=True, fill=GREEN[1]),
        *code_panel(230, 90, 400, 50, [[("REPEAT ", C_KW), ("4 ", C_NUM), ("[", C_TEXT), ("FD ", C_KW), ("100 ", C_NUM), ("RT ", C_KW), ("90", C_NUM), ("]", C_TEXT)]], size=22, pad=11),
        text(430, 172, "1 line", size=24, bold=True, fill=GREEN[1]),
        paper(300, 190, 260, 240),
        poly(sq, color=BLUE[1], width=7, close=True),
        turtle(350, 390, 0, s=1.4),
        text(430, 466, "Both draw the same square!", size=22, bold=True),
    ]))

    # 2. The parts of REPEAT, and what happens each time round
    parts = [text(320, 40, "How REPEAT works", size=28, bold=True),
             box(30, 66, 150, 60, BLUE), text(105, 106, "REPEAT", size=28, bold=True, mono=True, fill=BLUE[1]),
             box(196, 66, 64, 60, AMBER), text(228, 106, "4", size=30, bold=True, mono=True, fill=AMBER[1]),
             box(276, 66, 334, 60, GREEN), text(443, 106, "[FD 100 RT 90]", size=28, bold=True, mono=True, fill=GREEN[1]),
             text(105, 156, "do again", size=20, fill=BLUE[1], bold=True),
             text(228, 156, "4 times", size=20, fill=AMBER[1], bold=True),
             text(443, 156, "the part to do again", size=20, fill=GREEN[1], bold=True)]
    for k in range(4):
        px = 20 + k * 155
        parts += [paper(px, 186, 140, 200), text(px + 70, 418, ["1st", "2nd", "3rd", "4th"][k] + " time", size=21, bold=True)]
        x0, y0 = px + 30, 350
        sqk = polygon_pts(4, 80, x0, y0)
        parts.append(f'<path d="M{sqk[0][0]} {sqk[0][1]}' + "".join(f"L{a} {b}" for a, b in sqk[1:]) + '" fill="none" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="4 6"/>')
        parts.append(poly(sqk[:k + 2], color=GREEN[1], width=6))
        tx, ty = sqk[k + 1]
        parts.append(turtle(tx, ty, (k + 1) * 90 % 360, s=1.1))
    parts.append(text(320, 462, "Each time round: FD 100, then RT 90.", size=22, bold=True))
    write("logo-repeat-parts.svg", svg("REPEAT 4 [FD 100 RT 90]. REPEAT means do again, 4 is how many times, and the commands in the square brackets are the part to do again. Each time round draws one more side of the square", parts))

    # 3. Inside or outside the brackets
    sq2 = polygon_pts(4, 50, 120, 330, 2.0)
    parts = [text(320, 40, "Inside or outside the [ ]?", size=28, bold=True),
             *code_panel(20, 66, 290, 46, [[("REPEAT ", C_KW), ("4 ", C_NUM), ("[FD ", C_TEXT), ("50 ", C_NUM), ("RT ", C_KW), ("90", C_NUM), ("]", C_TEXT)]], size=19, pad=11),
             *code_panel(330, 66, 290, 46, [[("REPEAT ", C_KW), ("4 ", C_NUM), ("[FD ", C_TEXT), ("50", C_NUM), ("] ", C_TEXT), ("RT ", C_KW), ("90", C_NUM)]], size=19, pad=11),
             paper(20, 126, 290, 270), paper(330, 126, 290, 270),
             poly(sq2, color=GREEN[1], width=7, close=True), turtle(120, 330, 0, s=1.3),
             poly([(475, 380), (475, 140)], color=RED[1], width=7), turtle(475, 160, 90, s=1.3),
             text(165, 428, "RT 90 inside: a square", size=21, bold=True, fill=GREEN[1]),
             text(475, 428, "RT 90 outside: one long line", size=21, bold=True, fill=RED[1]),
             text(320, 466, "Only the commands inside the [ ] are repeated.", size=21)]
    write("logo-repeat-inside-outside.svg", svg("REPEAT 4 [FD 50 RT 90] has the turn inside the brackets and draws a square. REPEAT 4 [FD 50] RT 90 has the turn outside, so the turtle walks 4 times in a straight line and turns only once at the end", parts))

    # 4. The turn rule: all the turns add up to 360
    hx = centred(polygon_pts(6, 60, 0, 0, 1.75), 185, 256)
    parts = [text(320, 40, "The turn rule", size=28, bold=True), paper(20, 66, 330, 380),
             poly(hx, color=BLUE[1], width=7, close=True)]
    head = 0
    for k in range(6):
        cx, cy = hx[k + 1]
        ex, ey = pt(cx, cy, 44, head)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#94a3b8" stroke-width="3" stroke-dasharray="5 5"/>')
        parts.append(arc_arrow(cx, cy, 34, head + 6, head + 60, color=RED[1], marker="r", width=4))
        head += 60
    parts += [turtle(hx[0][0], hx[0][1], 0, s=1.2),
              box(370, 80, 250, 150, AMBER), text(495, 118, "6 corners", size=24, bold=True, fill=AMBER[1]),
              text(495, 158, "6 turns of 60", size=24, bold=True), text(495, 200, "6 × 60 = 360", size=26, bold=True, mono=True, fill=RED[1]),
              box(370, 250, 250, 170, GREEN), text(495, 288, "One trip round =", size=22, bold=True, fill=GREEN[1]),
              text(495, 318, "one full turn, 360.", size=22, bold=True, fill=GREEN[1]),
              text(495, 362, "turn = 360 ÷ sides", size=20, bold=True, mono=True), text(495, 398, "360 ÷ 6 = 60", size=22, mono=True, fill=LINE),
              text(320, 470, "The turns are the turtle's outside turns.", size=20, fill=LINE)]
    write("logo-turn-rule.svg", svg("A hexagon has 6 corners. The turtle turns 60 at each one, and 6 times 60 is 360, one full turn. So the turn for any shape with equal sides is 360 divided by the number of sides", parts))

    # 5. Table of polygons
    rows = [("triangle", 3, 120, RED[1]), ("square", 4, 90, "#c2410c"), ("pentagon", 5, 72, GREEN[1]), ("hexagon", 6, 60, BLUE[1]), ("octagon", 8, 45, PURPLE[1])]
    parts = [text(320, 40, "Shapes with equal sides", size=28, bold=True),
             text(14, 300, "sides", size=21, anchor="start", bold=True, fill=LINE), text(14, 346, "turn", size=21, anchor="start", bold=True, fill=LINE)]
    for k, (nm, n, t, col) in enumerate(rows):
        cx = 112 + k * 118
        size = {3: 88, 4: 74, 5: 60, 6: 50, 8: 34}[n]
        pts = centred(polygon_pts(n, size, 0, 0, 1.0), cx, 150)
        parts += [poly(pts, color=col, width=6, close=True),
                  text(cx, 250, nm, size=19, bold=True, fill=col), text(cx, 300, str(n), size=26, bold=True),
                  text(cx, 346, f"RT {t}", size=22, bold=True, mono=True, fill=RED[1])]
    parts += [f'<line x1="14" y1="270" x2="626" y2="270" stroke="#cbd5e1" stroke-width="2"/>', f'<line x1="14" y1="316" x2="626" y2="316" stroke="#cbd5e1" stroke-width="2"/>',
              text(320, 412, "REPEAT 5 [FD 80 RT 72]", size=24, bold=True, mono=True, fill=GREEN[1]),
              text(320, 452, "The REPEAT number is the number of sides.", size=21)]
    write("logo-polygon-table.svg", svg("Shapes with equal sides: a triangle has 3 sides and turns of 120, a square 4 and 90, a pentagon 5 and 72, a hexagon 6 and 60, and an octagon 8 and 45", parts))

    # 6. A circle is many tiny steps
    parts = [text(320, 40, "More, smaller steps = rounder", size=28, bold=True)]
    for k, (n, lab) in enumerate([(6, "REPEAT 6"), (12, "REPEAT 12"), (36, "REPEAT 36")]):
        px = 20 + k * 205
        r = 70
        side = 2 * r * math.sin(math.pi / n)
        pts = centred(polygon_pts(n, side, 0, 0, 1.0), px + 95, 215)
        parts += [paper(px, 70, 190, 290), poly(pts, color=BLUE[1], width=5, close=True),
                  text(px + 95, 392, lab, size=21, bold=True, mono=True, fill=BLUE[1]), text(px + 95, 420, f"{n} sides, RT {360 // n}", size=19, fill=LINE)]
    parts.append(text(320, 464, "REPEAT 36 [FD 10 RT 10] looks like a circle.", size=22, bold=True))
    write("logo-circle-steps.svg", svg("A shape with 6 sides looks like a hexagon, 12 sides looks rounder, and 36 tiny sides with turns of 10 looks like a circle", parts))

    # 7. ARC
    parts = [text(320, 40, "ARC angle radius", size=28, bold=True)]
    for k, ang in enumerate([90, 180, 360]):
        px = 20 + k * 205
        cx, cy, r = px + 95, 210, 70
        if ang == 360:
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLUE[1]}" stroke-width="6"/>')
        else:
            x1, y1 = pt(cx, cy, r, ang)
            parts.append(f'<path d="M{cx} {cy - r}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{BLUE[1]}" stroke-width="6" stroke-linecap="round"/>')
        parts.insert(1, paper(px, 70, 190, 280))   # paper goes under the arcs
        parts += [turtle(cx, cy, 0, s=1.2), text(px + 95, 384, f"ARC {ang} 70", size=24, bold=True, mono=True, fill=BLUE[1])]
        if ang == 360:
            parts += [f'<line x1="{cx}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="6 5"/>',
                      text(cx + 35, cy + 30, "70", size=20, bold=True, fill=RED[1])]
    parts += [text(320, 426, "The first number is how far round. The second is the radius.", size=20),
              text(320, 460, "The turtle stays in the middle.", size=22, bold=True)]
    write("logo-arc.svg", svg("ARC 90 70 draws a quarter of a circle, ARC 180 70 draws half a circle and ARC 360 70 draws a whole circle, all round the turtle, which stays in the middle. 70 is the radius", parts))

    # 8. A REPEAT inside a REPEAT
    O = (490, 270)
    parts = [text(320, 40, "A REPEAT inside a REPEAT", size=28, bold=True),
             *code_panel(16, 70, 330, 170, [[("REPEAT ", PURPLE[0]), ("8 ", C_NUM), ("[", PURPLE[0])],
                                            [("  REPEAT ", "#86efac"), ("4 ", C_NUM), ("[FD ", "#86efac"), ("50 ", C_NUM), ("RT ", "#86efac"), ("90", C_NUM), ("]", "#86efac")],
                                            [("  RT ", PURPLE[0]), ("45", C_NUM)], [("]", PURPLE[0])]], size=21),
             box(16, 262, 330, 82, GREEN), text(181, 296, "Inside: REPEAT 4", size=22, bold=True, fill=GREEN[1]), text(181, 326, "draws one square.", size=21),
             box(16, 360, 330, 104, PURPLE), text(181, 394, "Outside: REPEAT 8", size=22, bold=True, fill=PURPLE[1]),
             text(181, 424, "draws 8 squares,", size=21), text(181, 450, "with RT 45 after each one.", size=21),
             paper(362, 70, 262, 394)]
    for k in range(8):
        pts = polygon_pts(4, 50, O[0], O[1], 1.5, h0=45 * k)
        parts.append(poly(pts, color=GREEN[1] if k == 0 else "#a78bfa", width=6 if k == 0 else 4, close=True))
    parts.append(turtle(O[0], O[1], 0, s=1.1))
    write("logo-nested-repeat.svg", svg("REPEAT 8 [REPEAT 4 [FD 50 RT 90] RT 45]. The inner REPEAT 4 draws one square. The outer REPEAT 8 draws 8 squares, turning 45 after each one, to make a ring of squares", parts))

    # 9. The polygon family (project)
    fam = [(3, "#dc2626", "red"), (4, "#ea580c", "orange"), (5, "#15803d", "green"), (6, "#1d4ed8", "blue"), (7, "#7e22ce", "purple"), (8, "#92400e", "brown")]
    parts = [text(320, 40, "The polygon family", size=28, bold=True), paper(20, 66, 360, 400)]
    for k, (n, col, nm) in enumerate(fam):
        parts.append(poly(polygon_pts(n, 50, 104, 300, 2.3), color=col, width=5, close=True))
        y = 100 + k * 52
        parts += [f'<rect x="400" y="{y}" width="30" height="30" rx="6" fill="{col}"/>',
                  text(442, y + 23, f"{n} sides", size=21, anchor="start", bold=True),
                  text(540, y + 23, nm, size=20, anchor="start", fill=LINE)]
    parts += [turtle(104, 300, 0, s=1.1), text(510, 430, "All start at the", size=20, fill=LINE), text(510, 456, "same place.", size=20, fill=LINE)]
    write("logo-polygon-family.svg", svg("Six shapes drawn from the same starting place: 3, 4, 5, 6, 7 and 8 sides, each in a different colour. Each new shape is bigger and rounder than the last", parts))


C_TO, C_NAME, C_BODY, C_END = "#7dd3fc", "#fcd34d", "#86efac", "#fca5a5"


def tick(x, y, col=GREEN[1]):
    return f'<path d="M{x - 9} {y} L{x - 3} {y + 7} L{x + 9} {y - 8}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'


def cross(x, y, col=RED[1]):
    return f'<path d="M{x - 8} {y - 8} L{x + 8} {y + 8} M{x + 8} {y - 8} L{x - 8} {y + 8}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'


def house_pts(size, x0, y0, scale=1.0):
    """The corner points of the course house: a square, then FD, RT 30 and a triangle roof (the same drawing as HOUSE in Section 5)."""
    cmds = [("FD", size), ("RT", 90)] * 4 + [("FD", size), ("RT", 30)] + [("FD", size), ("RT", 120)] * 3
    return turtle_path(cmds, x0, y0, scale)


def label_box(x, y, w, h, col, head, sub, head_mono=False):
    return [box(x, y, w, h, col), text(x + w / 2, y + 27, head, size=22, bold=True, fill=col[1], mono=head_mono), text(x + w / 2, y + 52, sub, size=20)]


def section_5():
    SQ = [("REPEAT ", C_BODY), ("4 ", C_NUM), ("[FD ", C_BODY), ("50 ", C_NUM), ("RT ", C_BODY), ("90", C_NUM), ("]", C_BODY)]

    # 1. The parts of a procedure
    parts = [text(320, 38, "The parts of a procedure", size=28, bold=True),
             *code_panel(20, 56, 600, 160, [[("TO ", C_TO), ("SQUARE", C_NAME)], [("  ", C_TEXT)] + SQ, [("END", C_END)]], size=30, pad=16),
             *label_box(20, 236, 290, 64, BLUE, "TO", "Starts the new word."),
             *label_box(330, 236, 290, 64, AMBER, "SQUARE", "The name of the new word."),
             *label_box(20, 312, 290, 64, GREEN, "The commands", "What the new word does."),
             *label_box(330, 312, 290, 64, RED, "END", "Finishes the procedure."),
             text(320, 428, "TO, a name, the commands, then END.", size=24, bold=True),
             text(320, 462, "Write TO first. Write END last.", size=21, fill=LINE)]
    write("logo-procedure-parts.svg", svg("A procedure written in four parts. TO starts the new word, SQUARE is its name, REPEAT 4 [FD 50 RT 90] is the commands, and END finishes it", parts))

    # 2. Teach the word, then use the word
    sqp = centred(polygon_pts(4, 90, 0, 0, 1.0), 476, 322)
    parts = [text(164, 66, "1. Teach the word", size=24, bold=True, fill=BLUE[1]), text(476, 66, "2. Use the word", size=24, bold=True, fill=GREEN[1]),
             *code_panel(14, 82, 300, 112, [[("TO ", C_TO), ("SQUARE", C_NAME)], [(" ", C_TEXT)] + SQ, [("END", C_END)]], size=19, pad=12),
             *code_panel(326, 82, 300, 112, [[("SQUARE", C_NAME)]], size=30, pad=14),
             paper(14, 210, 300, 180), paper(326, 210, 300, 180),
             text(164, 246, "Nothing is drawn yet.", size=20, fill=LINE), turtle(164, 326, 0, s=1.3),
             poly(sqp, color=BLUE[1], width=7, close=True), turtle(sqp[0][0], sqp[0][1], 0, s=1.3),
             text(164, 420, "The turtle learns the word.", size=21), text(476, 420, "The turtle uses the word.", size=21),
             text(320, 464, "Teach first. Then use.", size=26, bold=True)]
    write("logo-procedure-learn-use.svg", svg("Step 1: TO SQUARE ... END teaches the turtle the word SQUARE, and nothing is drawn yet. Step 2: writing SQUARE makes the turtle draw a square", parts))

    # 3. Names for procedures
    parts = [text(320, 38, "Choose a name", size=28, bold=True), box(16, 58, 296, 340, GREEN), box(328, 58, 296, 340, RED),
             text(164, 98, "These work", size=26, bold=True, fill=GREEN[1]), text(476, 98, "These do not work", size=26, bold=True, fill=RED[1])]
    for k, (nm, why) in enumerate([("SQUARE", "letters only"), ("BIGBOX", "one word"), ("HOUSE2", "numbers go last")]):
        y = 150 + k * 80
        parts += [tick(52, y - 6), text(86, y, nm, size=26, bold=True, mono=True, anchor="start"), text(86, y + 30, why, size=20, anchor="start", fill=LINE)]
    for k, (nm, why) in enumerate([("FD", "Logo knows it already"), ("MY HOUSE", "no spaces"), ("HOUSE!", "no signs")]):
        y = 150 + k * 80
        parts += [cross(364, y - 6), text(398, y, nm, size=26, bold=True, mono=True, anchor="start"), text(398, y + 30, why, size=20, anchor="start", fill=LINE)]
    parts += [text(320, 440, "A good name says what the procedure draws.", size=22, bold=True)]
    write("logo-procedure-names.svg", svg("Good procedure names such as SQUARE, BIGBOX and HOUSE2 use letters, one word, and numbers only at the end. FD is already a Logo word, MY HOUSE has a space and HOUSE! has a sign, so they do not work", parts))

    # 4. Squares in a row, with HOP between them
    parts = [text(320, 38, "Words can do anything", size=28, bold=True),
             *code_panel(16, 60, 150, 236, [[("SQUARE", C_NAME)], [("HOP", C_END)], [("SQUARE", C_NAME)], [("HOP", C_END)], [("SQUARE", C_NAME)]], size=26, pad=14),
             paper(186, 60, 438, 236)]
    for k in range(3):
        x0 = 226 + k * 140
        parts.append(poly(polygon_pts(4, 76, x0, 216, 1.0), color=BLUE[1], width=7, close=True))
    for k in range(2):
        x0 = 226 + k * 140
        parts += [arrow(f"M{x0} 224C{x0 + 20} 262 {x0 + 120} 262 {x0 + 140} 226", color=RED[1], width=4, marker="r", dash=True), text(x0 + 70, 284, "HOP", size=22, bold=True, fill=RED[1])]
    parts += [turtle(226, 216, 0, s=1.2),
              box(16, 314, 608, 70, RED), text(320, 346, "HOP is another procedure.", size=24, bold=True, fill=RED[1]), text(320, 372, "It lifts the pen, jumps to the right and puts the pen down.", size=20),
              text(320, 428, "Your own words work like Logo's words.", size=24, bold=True), text(320, 460, "You can use them again and again.", size=21, fill=LINE)]
    write("logo-squares-in-row.svg", svg("The code SQUARE, HOP, SQUARE, HOP, SQUARE draws three squares in a row. HOP is a procedure that lifts the pen, jumps to the right and puts the pen down, so the turtle does not draw between the squares", parts))

    # 5. A procedure inside a REPEAT
    O = (320, 366)
    parts = [text(320, 36, "Same drawing, easier to read", size=28, bold=True),
             *code_panel(12, 52, 304, 140, [[("REPEAT ", PURPLE[0]), ("8 ", C_NUM), ("[", PURPLE[0])], [("  REPEAT ", C_BODY), ("4 ", C_NUM), ("[FD ", C_BODY), ("50 ", C_NUM), ("RT ", C_BODY), ("90", C_NUM), ("]", C_BODY)],
                                           [("  RT ", PURPLE[0]), ("45", C_NUM)], [("]", PURPLE[0])]], size=19, pad=12),
             *code_panel(324, 52, 304, 140, [[("REPEAT ", PURPLE[0]), ("8 ", C_NUM), ("[", PURPLE[0])], [("  SQUARE", C_NAME)], [("  RT ", PURPLE[0]), ("45", C_NUM)], [("]", PURPLE[0])]], size=19, pad=12),
             text(164, 222, "Hard to read", size=22, bold=True, fill=RED[1]), text(476, 222, "Easy to read", size=22, bold=True, fill=GREEN[1]),
             paper(190, 236, 260, 234), text(320, 268, "The same ring!", size=22, bold=True)]
    for k in range(8):
        parts.append(poly(polygon_pts(4, 50, O[0], O[1], 1.0, h0=45 * k), color=GREEN[1] if k == 0 else "#a78bfa", width=5 if k == 0 else 4, close=True))
    parts.append(turtle(O[0], O[1], 0, s=1.0))
    write("logo-procedure-in-repeat.svg", svg("Two ways to draw a ring of 8 squares. On the left, a REPEAT 4 inside a REPEAT 8 is hard to read. On the right, REPEAT 8 [SQUARE RT 45] is easy to read. Both draw the same ring", parts))

    # 6. Change it once
    parts = [text(320, 38, "Change it in one place", size=28, bold=True)]
    for row, (n, col, lab, y) in enumerate([(50, BLUE[1], "Before", 58), (30, GREEN[1], "After", 262)]):
        parts += [*code_panel(14, y, 232, 168, [[("TO ", C_TO), ("SQUARE", C_NAME)], [(" REPEAT ", C_BODY), ("4 ", C_NUM), ("[", C_BODY)], [("  FD ", C_BODY), (str(n), "#fca5a5" if row else C_NUM), (" RT ", C_BODY), ("90", C_NUM)], [(" ]", C_BODY)], [("END", C_END)]], size=19, pad=12),
                  paper(262, y, 362, 168), text(280, y + 28, lab, size=21, bold=True, anchor="start", fill=col)]
        for k in range(3):
            px = 296 + k * 108
            parts.append(poly(polygon_pts(4, n, px, y + 130, 1.2), color=col, width=6, close=True))
    parts += [arrow("M130 232L130 258", color=RED[1], width=5, marker="r"), text(144, 252, "change 50 to 30", size=20, anchor="start", bold=True, fill=RED[1]),
              text(320, 466, "One change. Every SQUARE changes.", size=24, bold=True)]
    write("logo-change-once.svg", svg("Changing FD 50 to FD 30 once inside TO SQUARE makes all three squares smaller, because every SQUARE uses the same procedure", parts))

    # 7. HOUSE uses two helpers
    hp = centred(house_pts(60, 0, 0, 1.0), 133, 396)
    parts = [text(320, 38, "HOUSE uses two helpers", size=28, bold=True),
             *code_panel(16, 56, 234, 216, [[("TO ", C_TO), ("HOUSE", C_NAME)], [("  SQUARE", C_BODY)], [("  FD ", C_BODY), ("60", C_NUM)], [("  RT ", C_BODY), ("30", C_NUM)], [("  TRIANGLE", C_BODY)], [("END", C_END)]], size=22, pad=12),
             paper(16, 286, 234, 184), poly(hp, color=BLUE[1], width=6),
             box(290, 56, 334, 190, GREEN), text(457, 92, "TO SQUARE", size=24, bold=True, mono=True, fill=GREEN[1]), text(457, 118, "draws the walls", size=20),
             poly(centred(polygon_pts(4, 70, 0, 0, 1.0), 457, 184), color=GREEN[1], width=6, close=True),
             box(290, 270, 334, 200, BLUE), text(457, 306, "TO TRIANGLE", size=24, bold=True, mono=True, fill=BLUE[1]), text(457, 332, "draws the roof", size=20),
             poly(centred(polygon_pts(3, 80, 0, 0, 1.0), 457, 404), color=BLUE[1], width=6, close=True),
             arrow("M250 108C268 108 270 126 288 126", color=GREEN[1], width=4, marker="g"),
             arrow("M250 224C268 224 270 330 288 350", color=BLUE[1], width=4, marker="b")]
    write("logo-house-parts.svg", svg("The procedure HOUSE uses two helper procedures. SQUARE draws the walls and TRIANGLE draws the roof, with FD 60 and RT 30 in between. Together they draw a house", parts))

    # 8. HOUSE, line by line
    steps = [("SQUARE", "the walls", 0, 0, 0), ("FD 60", "up to the top", 1, 0, 0), ("RT 30", "tilt", 2, 0, 30), ("TRIANGLE", "the roof", 3, 0, 30)]
    parts = [text(320, 36, "HOUSE, one line at a time", size=28, bold=True)]
    for k, (cmd, why, upto, _, hd) in enumerate(steps):
        px = 8 + k * 156
        bx, by = px + 36, 292
        parts.append(paper(px, 54, 148, 262))
        full = house_pts(60, bx, by, 1.0)
        n_pts = {0: 5, 1: 6, 2: 6, 3: 9}[k]
        wall = full[:n_pts] if k < 3 else full
        parts.append(poly(wall, color=BLUE[1] if k < 3 else GREEN[1], width=5))
        if k == 3:
            parts.append(poly(full[:5], color=BLUE[1], width=5))
        ty = by if k == 0 else by - 60
        parts.append(turtle(bx, ty, hd, s=1.0))
        parts += [text(px + 74, 350, cmd, size=22, bold=True, mono=True, fill=RED[1]), text(px + 74, 380, why, size=20), badge(px + 22, 78, str(k + 1), col=AMBER, r=17, size=19)]
    parts += [text(320, 432, "Each line of HOUSE does one job.", size=24, bold=True), text(320, 462, "SQUARE and TRIANGLE do the hard work.", size=21, fill=LINE)]
    write("logo-house-steps.svg", svg("The four lines of HOUSE. 1: SQUARE draws the walls. 2: FD 60 moves the turtle up to the top of the left wall. 3: RT 30 tilts the turtle. 4: TRIANGLE draws the roof", parts))

    # 9. Tidy up: put the turtle back
    sc = 1.15
    parts = [text(320, 36, "Tidy up: put the turtle back", size=28, bold=True), paper(16, 56, 296, 290), paper(328, 56, 296, 290)]
    for k, (px, ok) in enumerate([(16, False), (328, True)]):
        bx, by = px + 98, 316
        hp = house_pts(60, bx, by, sc)
        parts.append(poly(hp[:5], color=BLUE[1], width=6))
        parts.append(poly(hp[4:], color=BLUE[1], width=6))
        top = by - 60 * sc
        if ok:
            parts += [arrow(f"M{bx - 16} {top + 4}L{bx - 16} {by - 6}", color=RED[1], width=4, marker="r", dash=True), turtle(bx, by, 0, s=1.2),
                      text(px + 150, 100, "LT 30, then BK 60", size=21, bold=True, fill=GREEN[1]), text(px + 150, 128, "back to the start", size=21, fill=GREEN[1])]
        else:
            parts += [turtle(bx, top, 30, s=1.2), text(px + 150, 100, "The turtle is left", size=21, bold=True, fill=RED[1]), text(px + 150, 128, "on the roof", size=21, fill=RED[1])]
    parts += [text(164, 380, "Without tidy up", size=24, bold=True, fill=RED[1]), text(476, 380, "With tidy up", size=24, bold=True, fill=GREEN[1]),
              text(164, 408, "The next house", size=20), text(164, 432, "starts in the wrong place.", size=20),
              text(476, 408, "The next house", size=20), text(476, 432, "starts in the right place.", size=20),
              text(320, 466, "End a procedure where it began.", size=26, bold=True)]
    write("logo-tidy-up.svg", svg("Without tidy up, the turtle is left on the roof, facing a tilted way. With tidy up, LT 30 and BK 60 at the end of HOUSE put the turtle back at the start of the house, facing up, ready for the next one", parts))

    # 10. An input is a slot
    parts = [text(320, 36, "An input changes the size", size=28, bold=True),
             box(150, 52, 340, 66, AMBER), text(246, 96, "TO SQUARE", size=28, bold=True, mono=True, fill=AMBER[1]),
             '<rect x="388" y="66" width="90" height="38" rx="8" fill="#ffffff" stroke="#b45309" stroke-width="3" stroke-dasharray="6 4"/>', text(433, 94, ":size", size=24, bold=True, mono=True, fill=RED[1])]
    for k, n in enumerate([30, 60, 90]):
        px = 14 + k * 208
        cx = px + 97
        parts += [arrow(f"M433 118C433 150 {cx} 140 {cx} 178", color=AMBER[1], width=4, marker="a"),
                  *code_panel(px + 16, 182, 162, 46, [[("SQUARE ", C_NAME), (str(n), C_NUM)]], size=24, pad=10),
                  paper(px, 244, 194, 186), poly(polygon_pts(4, n, px + 30, 396, 1.45), color=[BLUE[1], GREEN[1], PURPLE[1]][k], width=6, close=True),
                  turtle(px + 30, 396, 0, s=1.1)]
    parts.append(text(320, 462, "Same procedure. A different size each time.", size=24, bold=True))
    write("logo-input-slot.svg", svg("TO SQUARE :size has a slot for a number. SQUARE 30 draws a small square, SQUARE 60 a medium one and SQUARE 90 a big one, all with the same procedure", parts))

    # 11. The parts of an input
    parts = [text(320, 36, "Using an input", size=28, bold=True),
             *code_panel(20, 52, 600, 196, [[("TO ", C_TO), ("SQUARE ", C_NAME), (":size", "#fca5a5")], [("  REPEAT ", C_BODY), ("4 ", C_NUM), ("[FD ", C_BODY), (":size", "#fca5a5"), (" RT ", C_BODY), ("90", C_NUM), ("]", C_BODY)],
                                            [("END", C_END)], [("SQUARE ", C_NAME), ("70", "#93c5fd")]], size=26, pad=14),
             *label_box(20, 262, 600, 62, AMBER, ":size is the name of the input", "It starts with a colon. Write it on the TO line."),
             *label_box(20, 332, 600, 62, GREEN, ":size is used inside the procedure", "Logo swaps it for your number."),
             *label_box(20, 402, 600, 62, BLUE, "70 is the number you give", "Write it after the name when you use the word.")]
    write("logo-input-parts.svg", svg("A procedure with an input. TO SQUARE :size gives the input a name that starts with a colon. FD :size uses the input inside the procedure. SQUARE 70 gives the number when the word is used", parts))

    # 12. Two inputs, in order
    pent = centred(polygon_pts(5, 50, 0, 0, 1.2), 133, 392)
    parts = [text(320, 36, "Two inputs, in order", size=28, bold=True),
             *code_panel(40, 52, 560, 62, [[("TO ", C_TO), ("POLYGON ", C_NAME), (":sides", "#fcd34d"), (" ", C_TEXT), (":size", C_BODY)]], size=30, pad=12),
             *code_panel(40, 176, 560, 62, [[("POLYGON ", C_NAME), ("5", "#fcd34d"), (" ", C_TEXT), ("50", C_BODY)]], size=30, pad=12),
             arrow("M205 172C205 146 304 148 304 120", color=AMBER[1], width=4, marker="a"), arrow("M250 172C250 146 421 148 421 120", color=GREEN[1], width=4, marker="g"),
             paper(16, 268, 234, 202), poly(pent, color=BLUE[1], width=6, close=True),
             *label_box(270, 276, 354, 62, AMBER, ":sides gets the 1st number", "5 sides"),
             *label_box(270, 352, 354, 62, GREEN, ":size gets the 2nd number", "Each side is 50 steps"),
             text(447, 450, "Inputs are filled in order.", size=22, bold=True)]
    write("logo-two-inputs.svg", svg("TO POLYGON :sides :size has two inputs. In POLYGON 5 50, the first number, 5, goes to :sides and the second number, 50, goes to :size. Inputs are filled in the order they are written. The result is a pentagon", parts))

    # 13. The order matters
    hexa = centred(polygon_pts(6, 50, 0, 0, 1.0), 164, 300)
    circ = centred(polygon_pts(50, 6, 0, 0, 1.0), 476, 300)
    parts = [text(320, 36, "The order matters!", size=28, bold=True),
             *code_panel(16, 56, 296, 54, [[("POLYGON ", C_NAME), ("6 50", C_NUM)]], size=28, pad=12), *code_panel(328, 56, 296, 54, [[("POLYGON ", C_NAME), ("50 6", C_NUM)]], size=28, pad=12),
             paper(16, 124, 296, 230), paper(328, 124, 296, 230), poly(hexa, color=GREEN[1], width=6, close=True), poly(circ, color=RED[1], width=5, close=True),
             tick(40, 392), text(66, 400, "6 sides of 50", size=22, bold=True, anchor="start", fill=GREEN[1]), cross(352, 392), text(378, 400, "50 sides of 6", size=22, bold=True, anchor="start", fill=RED[1]),
             text(164, 432, "A hexagon.", size=21), text(476, 432, "Like a circle. Oops!", size=21),
             text(320, 468, "Check the order of your numbers.", size=24, bold=True)]
    write("logo-input-order.svg", svg("The order of inputs matters. POLYGON 6 50 draws a hexagon with 6 sides of 50. POLYGON 50 6 draws a shape like a circle, with 50 sides of 6", parts))

    # 14. My street (project)
    sc, gy = 1.45, 318
    parts = [text(320, 36, "My street", size=28, bold=True), paper(14, 52, 612, 360), f'<line x1="14" y1="{gy}" x2="626" y2="{gy}" stroke="#94a3b8" stroke-width="3"/>']
    x = 146
    for k, (n, col) in enumerate([(40, RED[1]), (60, GREEN[1]), (80, BLUE[1])]):
        apex = gy - (n + n * 0.866) * sc
        parts += [poly(house_pts(n, x, gy, sc), color=col, width=6), text(x + n * sc / 2, apex - 12, f"HOUSE {n}", size=21, bold=True, mono=True, fill=col)]
        if k < 2:
            hop = [70, 90][k]
            x1 = x + hop * sc
            parts += [arrow(f"M{x} {gy + 12}C{x + 26} {gy + 48} {x1 - 26} {gy + 48} {x1} {gy + 12}", color="#475569", width=3, marker="a", dash=True),
                      text((x + x1) / 2, gy + 74, f"HOP {hop}", size=20, bold=True, fill=LINE)]
            x = x1
    parts += [turtle(146, gy, 0, s=1.0), text(320, 444, "One word, HOUSE, draws a house of any size.", size=23, bold=True),
              text(320, 470, "HOP jumps the turtle to the next place.", size=21, fill=LINE)]
    write("logo-street.svg", svg("A street of three houses made with the procedure HOUSE. HOUSE 40 is a small red house, HOUSE 60 a medium green one and HOUSE 80 a big blue one. HOP 70 and HOP 90 move the turtle between the houses without drawing", parts))


def gpanel(x0, y0, size, ox, oy, sc, half, step=50, nums=True, fill="#ffffff", grid="#e2e8f0", axis="#94a3b8", numcol=LINE):
    """A square drawing screen with a grid. (ox, oy) is where 0 0 sits on the page, sc is page pixels per turtle unit, half is how far the grid goes."""
    out = [f'<rect x="{x0}" y="{y0}" width="{size}" height="{size}" rx="6" fill="{fill}" stroke="#94a3b8" stroke-width="3"/>']
    v = -half
    while v <= half:
        col = axis if v == 0 else grid
        w = 3 if v == 0 else 1.5
        if x0 + 3 < ox + v * sc < x0 + size - 3:
            out.append(f'<line x1="{ox + v * sc:.1f}" y1="{y0 + 3}" x2="{ox + v * sc:.1f}" y2="{y0 + size - 3}" stroke="{col}" stroke-width="{w}"/>')
        if y0 + 3 < oy - v * sc < y0 + size - 3:
            out.append(f'<line x1="{x0 + 3}" y1="{oy - v * sc:.1f}" x2="{x0 + size - 3}" y2="{oy - v * sc:.1f}" stroke="{col}" stroke-width="{w}"/>')
        v += step
    if nums:
        for v in (-100, 100):
            if abs(v) <= half:
                out.append(text(ox + v * sc, oy + 22, str(v), size=20, fill=numcol))
                out.append(text(ox - 8, oy - v * sc + 7, str(v), size=20, fill=numcol, anchor="end"))
    return out


def dot(x, y, col=RED[1], r=7):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="#ffffff" stroke-width="2"/>'


def section_6():
    # 1. Coordinates: the screen is a map
    ox, oy, sc = 196, 244, 0.9
    px, py = ox + 100 * sc, oy - 50 * sc
    parts = [text(320, 36, "The screen is a map", size=28, bold=True),
             *gpanel(16, 64, 360, ox, oy, sc, 200),
             f'<line x1="{px}" y1="{oy}" x2="{px}" y2="{py}" stroke="{GREEN[1]}" stroke-width="4" stroke-dasharray="7 6"/>',
             f'<line x1="{ox}" y1="{py}" x2="{px}" y2="{py}" stroke="{BLUE[1]}" stroke-width="4" stroke-dasharray="7 6"/>',
             f'<line x1="{ox}" y1="{oy}" x2="{px}" y2="{oy}" stroke="{BLUE[1]}" stroke-width="5"/>',
             dot(px, py), text(px + 12, py - 12, "100 50", size=22, anchor="start", bold=True, fill=RED[1]),
             turtle(ox, oy, 0, s=0.9), text(ox - 14, oy + 40, "0 0", size=22, anchor="end", bold=True),
             text(ox + 170, oy - 10, "x", size=26, bold=True, fill=BLUE[1]), text(ox + 22, 92, "y", size=26, bold=True, fill=GREEN[1]),
             *label_box(392, 80, 232, 74, BLUE, "x", "how far across"),
             *label_box(392, 168, 232, 74, GREEN, "y", "how far up or down"),
             *label_box(392, 256, 232, 74, AMBER, "100 50", "x first, then y", head_mono=True),
             text(508, 372, "Two numbers name", size=22), text(508, 400, "one place.", size=22)]
    write("logo-coordinate-grid.svg", svg("A drawing screen shown as a map with a grid. The middle is 0 0. The x number says how far across and the y number says how far up or down. The place 100 50 is 100 across and 50 up", parts))

    # 2. Plus and minus
    ox, oy, sc = 166, 220, 1.0
    spots = [(75, 75, "75 75"), (-75, 75, "-75 75"), (-75, -75, "-75 -75"), (75, -75, "75 -75")]
    parts = [text(320, 36, "Plus and minus", size=28, bold=True), *gpanel(16, 70, 300, ox, oy, sc, 150, nums=False)]
    for x, y, lab in spots:
        parts += [dot(ox + x * sc, oy - y * sc), text(ox + x * sc, oy - y * sc + (-14 if y > 0 else 30), lab, size=20, bold=True, fill=RED[1])]
    parts += [turtle(ox, oy, 0, s=0.8),
              *label_box(336, 70, 288, 62, GREEN, "Right: x is plus", "75 75 is right and up"),
              *label_box(336, 146, 288, 62, PURPLE, "Left: x is minus", "-75 75 is left and up"),
              *label_box(336, 222, 288, 62, AMBER, "Up: y is plus", "75 75 is right and up"),
              *label_box(336, 298, 288, 62, RED, "Down: y is minus", "75 -75 is right and down"),
              text(320, 420, "A minus sign means the other way.", size=24, bold=True),
              text(320, 454, "The middle is 0 0.", size=22, fill=LINE)]
    write("logo-plus-minus.svg", svg("The four quarters of the screen. Right of the middle x is plus and left is minus. Above the middle y is plus and below is minus. The places 75 75, -75 75, -75 -75 and 75 -75 are shown", parts))

    # 3. FD and turns compared with SETXY
    def mini(x0, y0, w, h, ox_, oy_):
        return [paper(x0, y0, w, h), f'<line x1="{x0 + 6}" y1="{oy_}" x2="{x0 + w - 6}" y2="{oy_}" stroke="#cbd5e1" stroke-width="2"/>',
                f'<line x1="{ox_}" y1="{y0 + 6}" x2="{ox_}" y2="{y0 + h - 6}" stroke="#cbd5e1" stroke-width="2"/>']
    parts = [text(320, 34, "Two ways to reach 100 50", size=28, bold=True),
             *code_panel(16, 52, 296, 166, [[("RT ", C_BODY), ("90", C_NUM)], [("FD ", C_BODY), ("100", C_NUM)], [("LT ", C_BODY), ("90", C_NUM)], [("FD ", C_BODY), ("50", C_NUM)]], size=22, pad=12),
             *code_panel(328, 52, 296, 166, [[("SETXY ", C_BODY), ("100 50", C_NUM)]], size=30, pad=18),
             *mini(16, 230, 296, 170, 66, 366), *mini(328, 230, 296, 170, 378, 366),
             poly([(66, 366), (166, 366), (166, 316)], color=BLUE[1], width=7), turtle(166, 316, 0, s=1.1),
             arrow("M378 366L466 322", color=GREEN[1], width=7, marker="g"), turtle(478, 316, 0, s=1.1),
             text(164, 428, "4 commands", size=24, bold=True, fill=BLUE[1]), text(476, 428, "1 command", size=24, bold=True, fill=GREEN[1]),
             text(164, 458, "follow the turtle's way", size=20, fill=LINE), text(476, 458, "go straight to the place", size=20, fill=LINE)]
    write("logo-setxy-jump.svg", svg("Reaching the place 100 50 with FD and turns takes four commands: RT 90, FD 100, LT 90 and FD 50. SETXY 100 50 takes one command and goes straight to the place", parts))

    # 4. Join the dots
    ox, oy, sc = 300, 360, 2.2
    pts = [(100, 0), (50, 100), (0, 0)]
    P = [(ox + x * sc, oy - y * sc) for x, y in pts]
    parts = [text(320, 34, "Join the dots", size=28, bold=True),
             *code_panel(16, 52, 220, 118, [[("SETXY ", C_BODY), ("100 0", C_NUM)], [("SETXY ", C_BODY), ("50 100", C_NUM)], [("SETXY ", C_BODY), ("0 0", C_NUM)]], size=22, pad=12),
             *label_box(16, 190, 220, 74, BLUE, "Dot 1", "100 0", head_mono=False),
             *label_box(16, 278, 220, 74, GREEN, "Dot 2", "50 100"),
             *label_box(16, 366, 220, 74, AMBER, "Dot 3", "0 0 (home)"),
             paper(256, 52, 368, 400), f'<line x1="262" y1="{oy}" x2="618" y2="{oy}" stroke="#cbd5e1" stroke-width="2"/><line x1="{ox}" y1="58" x2="{ox}" y2="446" stroke="#cbd5e1" stroke-width="2"/>',
             poly([(ox, oy), P[0], P[1], P[2]], color=BLUE[1], width=7, close=True)]
    for k, ((x, y), (a, b)) in enumerate(zip(pts, P)):
        parts += [badge(a + (26 if k == 0 else (30 if k == 1 else 0)), b + (-4 if k == 1 else 38), str(k + 1), col=RED, r=20, size=22), dot(a, b)]
    parts += [turtle(ox, oy, 0, s=0.9)]
    write("logo-setxy-dots.svg", svg("Three SETXY commands join three dots: SETXY 100 0, SETXY 50 100 and SETXY 0 0. The turtle draws a line from each dot to the next and makes a triangle", parts))

    # 5. Pen up to jump
    ox, oy, sc = 457, 191, 1.2
    parts = [text(320, 34, "Pen up to jump, pen down to draw", size=26, bold=True),
             *code_panel(16, 52, 250, 290, [[("PU", C_END)], [("SETXY ", C_BODY), ("-80 60", C_NUM)], [("PD", C_TO)], [("SETXY ", C_BODY), ("-80 -60", C_NUM)], [("PU", C_END)], [("SETXY ", C_BODY), ("80 60", C_NUM)], [("PD", C_TO)], [("SETXY ", C_BODY), ("80 -60", C_NUM)]], size=22, pad=12),
             paper(286, 52, 338, 290),
             poly([(ox - 80 * sc, oy - 60 * sc), (ox - 80 * sc, oy + 60 * sc)], color=BLUE[1], width=8),
             poly([(ox + 80 * sc, oy - 60 * sc), (ox + 80 * sc, oy + 60 * sc)], color=BLUE[1], width=8),
             arrow(f"M{ox - 80 * sc + 14:.1f} {oy + 60 * sc - 6:.1f}L{ox + 80 * sc - 14:.1f} {oy - 60 * sc + 6:.1f}", color=RED[1], width=4, marker="r", dash=True),
             f'<rect x="{ox - 62}" y="{oy - 18}" width="124" height="34" rx="6" fill="#ffffff"/>', text(ox, oy + 7, "PU: no line", size=22, bold=True, fill=RED[1]),
             *label_box(16, 360, 300, 74, GREEN, "PD", "pen down: the turtle draws"),
             *label_box(324, 360, 300, 74, RED, "PU", "pen up: the turtle only jumps"),
             text(320, 466, "Two separate lines.", size=22, bold=True)]
    write("logo-setxy-pen-up.svg", svg("Code that uses PU before each SETXY jump and PD before each line. Two separate vertical lines are drawn, and the jump between them is a dashed line that shows no line is drawn", parts))

    # 6. SETX and SETY
    ox, oy, sc = 196, 296, 1.3
    parts = [text(320, 36, "SETX and SETY", size=28, bold=True), *gpanel(16, 56, 360, ox, oy, sc, 100, nums=False),
             arrow(f"M{ox + 8} {oy}H{ox + 100 * sc - 8}", color=BLUE[1], width=7, marker="b"), arrow(f"M{ox + 100 * sc} {oy - 8}V{oy - 60 * sc + 8}", color=GREEN[1], width=7, marker="g"),
             turtle(ox, oy, 0, s=0.9), dot(ox + 100 * sc, oy - 60 * sc),
             text(ox + 65 * sc, oy + 30, "SETX 100", size=22, bold=True, fill=BLUE[1], mono=True), text(ox + 100 * sc - 30, oy - 30 * sc, "SETY 60", size=22, bold=True, fill=GREEN[1], mono=True, anchor="end"),
             *label_box(392, 80, 232, 80, BLUE, "SETX", "only x changes"), *label_box(392, 176, 232, 80, GREEN, "SETY", "only y changes"),
             text(508, 320, "The other number", size=22), text(508, 348, "stays the same.", size=22), text(508, 392, "Start: 0 0", size=22, fill=LINE, bold=True), text(508, 420, "End: 100 60", size=22, fill=LINE, bold=True)]
    write("logo-setx-sety.svg", svg("SETX 100 moves the turtle across to x 100 and y stays 0. Then SETY 60 moves it up to y 60 and x stays 100", parts))

    # 7. SETXY does not turn the turtle
    ox, oy, sc = 130, 330, 1.2
    parts = [text(320, 36, "SETXY does not turn the turtle", size=26, bold=True), *gpanel(16, 56, 360, ox, oy, sc, 150, nums=False),
             ghost(ox, oy, 0, 1.0), arrow(f"M{ox + 22} {oy}H{ox + 100 * sc - 22}", color=BLUE[1], width=6, marker="b"),
             arrow(f"M{ox + 100 * sc} {oy - 30}V{oy - 50 * sc}", color=GREEN[1], width=6, marker="g"),
             turtle(ox + 100 * sc, oy, 0, s=1.0), dot(ox + 100 * sc, oy - 50 * sc),
             text(ox + 30, oy + 40, "SETXY 100 0", size=20, bold=True, fill=BLUE[1], mono=True, anchor="start"), text(ox + 100 * sc + 30, oy - 25 * sc, "FD 50", size=20, bold=True, fill=GREEN[1], mono=True, anchor="start"),
             *label_box(392, 80, 232, 74, BLUE, "SETXY", "moves the turtle"), *label_box(392, 168, 232, 74, RED, "It does not turn", "the turtle"),
             *label_box(392, 256, 232, 74, GREEN, "FD 50", "goes the way it faces"),
             text(508, 376, "Still facing up!", size=22, bold=True)]
    write("logo-setxy-no-turn.svg", svg("After SETXY 100 0 the turtle is at x 100 but it still faces up, so FD 50 goes up to 100 50", parts))

    # 8. SETHEADING compass
    cx, cy = 320, 252
    parts = [text(320, 34, "SETH points the turtle", size=28, bold=True),
             f'<circle cx="{cx}" cy="{cy}" r="120" fill="#f8fafc" stroke="#cbd5e1" stroke-width="3"/>', turtle(cx, cy, 0, s=1.8)]
    for hd, col, mk, lab, xo, yo in ((0, GREEN, "g", "0", 0, -142), (90, BLUE, "b", "90", 150, 8), (180, AMBER, "a", "180", 0, 150), (270, PURPLE, "p", "270", -150, 8)):
        ax, ay = pt(cx, cy, 52, hd)
        bx, by = pt(cx, cy, 108, hd)
        parts += [arrow(f"M{ax:.1f} {ay:.1f}L{bx:.1f} {by:.1f}", color=col[1], width=6, marker=mk),
                  text(cx + xo, cy + yo, lab, size=30, bold=True, fill=col[1])]
    parts += [text(cx, 132, "SETH 0", size=22, mono=True, fill=GREEN[1], bold=True), text(cx + 152, cy + 44, "SETH 90", size=22, mono=True, fill=BLUE[1], bold=True),
              text(cx, cy + 188, "SETH 180", size=22, mono=True, fill=AMBER[1], bold=True), text(cx - 152, cy + 44, "SETH 270", size=22, mono=True, fill=PURPLE[1], bold=True),
              text(cx, 470, "Up is 0. Right is 90. Down is 180. Left is 270.", size=21, fill=LINE)]
    write("logo-setheading-compass.svg", svg("SETH points the turtle a new way. SETH 0 points up, SETH 90 points right, SETH 180 points down and SETH 270 points left", parts))

    # 9. RT adds, SETH sets
    parts = [text(320, 34, "RT adds. SETH sets.", size=28, bold=True), box(16, 56, 296, 340, BLUE), box(328, 56, 296, 340, GREEN),
             text(164, 94, "RT 90", size=28, bold=True, fill=BLUE[1], mono=True), text(476, 94, "SETH 90", size=28, bold=True, fill=GREEN[1], mono=True),
             turtle(86, 190, 90, s=1.5), text(86, 250, "faces 90", size=20), arrow("M126 190H202", color=BLUE[1], width=5, marker="b"), turtle(242, 190, 180, s=1.5), text(242, 250, "faces 180", size=20),
             text(164, 306, "90 + 90 = 180", size=24, bold=True, fill=BLUE[1]), text(164, 340, "turns 90 more", size=22),
             turtle(398, 190, 180, s=1.5), text(398, 250, "faces 180", size=20), arrow("M438 190H514", color=GREEN[1], width=5, marker="g"), turtle(554, 190, 90, s=1.5), text(554, 250, "faces 90", size=20),
             text(476, 306, "faces 90, always", size=24, bold=True, fill=GREEN[1]), text(476, 340, "whatever it did before", size=21),
             text(320, 440, "RT turns from where the turtle is.", size=22), text(320, 468, "SETH points to a number.", size=22, bold=True)]
    write("logo-rt-vs-seth.svg", svg("RT 90 turns the turtle 90 degrees more, so a turtle facing 90 now faces 180. SETH 90 points the turtle to 90 whatever way it faced before, so a turtle facing 180 now faces 90", parts))

    # 10. Eight directions
    cx, cy = 320, 258
    parts = [text(320, 34, "Eight directions", size=28, bold=True), turtle(cx, cy, 0, s=1.2)]
    cols = [GREEN, RED, BLUE, RED, AMBER, RED, PURPLE, RED]
    for k in range(8):
        hd = k * 45
        ax, ay = pt(cx, cy, 30, hd)
        bx, by = pt(cx, cy, 128, hd)
        tx, ty = pt(cx, cy, 168, hd)
        parts += [line(f"{ax:.1f}", f"{ay:.1f}", f"{bx:.1f}", f"{by:.1f}", color=cols[k][1], width=6), text(f"{tx:.1f}", f"{ty + 9:.1f}", str(hd), size=28, bold=True, fill=cols[k][1])]
    parts += [text(320, 466, "A new spoke every 45 degrees.", size=22, fill=LINE)]
    write("logo-eight-directions.svg", svg("Eight directions the turtle can face, one every 45 degrees: 0, 45, 90, 135, 180, 225, 270 and 315", parts))

    # 11. The parts of LABEL
    parts = [text(320, 38, "Write words with LABEL", size=28, bold=True),
             *code_panel(20, 56, 600, 84, [[("LABEL ", C_TO), ("[", C_NUM), ("Hello", C_NAME), ("]", C_NUM)]], size=34, pad=16),
             *label_box(20, 160, 190, 80, BLUE, "LABEL", "writes words"), *label_box(225, 160, 190, 80, AMBER, "[ ]", "hold the words"), *label_box(430, 160, 190, 80, GREEN, "Hello", "the words"),
             paper(180, 262, 280, 130), text(260, 340, "Hello", size=32, bold=True, anchor="start"), turtle(240, 336, 0, s=0.9),
             text(320, 428, "Write the words inside square brackets.", size=24, bold=True), text(320, 460, "No brackets, no label.", size=21, fill=LINE)]
    write("logo-label-parts.svg", svg("LABEL [Hello] has three parts. LABEL writes words, the square brackets hold the words, and Hello is the words. The word Hello appears on the screen where the turtle is", parts))

    # 12. Where the words go
    ox, oy, sc = 430, 196, 1.0
    parts = [text(320, 34, "Words start at the turtle", size=28, bold=True),
             *code_panel(16, 52, 262, 190, [[("PU", C_END)], [("SETXY ", C_BODY), ("-80 60", C_NUM)], [("LABEL ", C_TO), ("[Top left]", C_NAME)], [("SETXY ", C_BODY), ("20 -60", C_NUM)], [("LABEL ", C_TO), ("[Bottom right]", C_NAME)]], size=19, pad=12),
             paper(290, 52, 334, 290),
             dot(ox - 80, oy - 60, col=BLUE[1]), text(ox - 70, oy - 66, "Top left", size=24, bold=True, anchor="start"),
             dot(ox + 20, oy + 60, col=BLUE[1]), text(ox + 30, oy + 54, "Bottom right", size=24, bold=True, anchor="start"),
             *label_box(16, 262, 262, 74, BLUE, "The blue dot", "is the turtle's place"),
             text(320, 380, "The words start at the turtle's place.", size=24, bold=True), text(320, 412, "They write to the right.", size=22),
             text(320, 450, "So move the turtle first.", size=22, bold=True, fill=RED[1])]
    write("logo-label-places.svg", svg("Labels start where the turtle is. After PU and SETXY -80 60, LABEL [Top left] is written at the upper left. After SETXY 20 -60, LABEL [Bottom right] is written lower down and to the right", parts))

    # 13. XCOR and YCOR
    ox, oy, sc = 360, 360, 1.8
    parts = [text(320, 34, "The turtle can tell you where it is", size=26, bold=True),
             *code_panel(16, 52, 250, 160, [[("SETXY ", C_BODY), ("70 40", C_NUM)], [("LABEL ", C_TO), ("XCOR", C_NAME)], [("SETXY ", C_BODY), ("70 10", C_NUM)], [("LABEL ", C_TO), ("YCOR", C_NAME)]], size=22, pad=12),
             *label_box(16, 230, 250, 74, BLUE, "XCOR", "the turtle's x"), *label_box(16, 318, 250, 74, GREEN, "YCOR", "the turtle's y"),
             paper(286, 52, 338, 400), f'<line x1="292" y1="{oy}" x2="618" y2="{oy}" stroke="#cbd5e1" stroke-width="2"/>',
             f'<line x1="{ox}" y1="58" x2="{ox}" y2="446" stroke="#cbd5e1" stroke-width="2"/>',
             text(ox - 8, oy + 24, "0 0", size=20, anchor="end", fill=LINE)]
    for (x, y, shown, col) in ((70, 40, "70", BLUE[1]), (70, 10, "10", GREEN[1])):
        tx, ty = ox + x * sc, oy - y * sc
        parts += [f'<line x1="{tx}" y1="{ty}" x2="{tx}" y2="{oy}" stroke="{col}" stroke-width="3" stroke-dasharray="6 5"/>' if y == 40 else "",
                  turtle(tx, ty, 0, s=1.0), text(tx + 24, ty + 9, shown, size=28, bold=True, anchor="start", fill=col)]
    parts += [text(150, 430, "Use them with LABEL.", size=22, bold=True), text(150, 458, "Later, use them in sums.", size=20, fill=LINE)]
    write("logo-xcor-ycor.svg", svg("After SETXY 70 40, LABEL XCOR writes 70, because XCOR is the turtle's x. After SETXY 70 10, LABEL YCOR writes 10, because YCOR is the turtle's y", parts))

    # 14. SETBG
    def screen(x0, y0, w, h, bg):
        return f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="{bg}" stroke="#94a3b8" stroke-width="3"/>'
    sqp = centred(polygon_pts(4, 80, 0, 0, 1.0), 164, 200)
    sqq = centred(polygon_pts(4, 80, 0, 0, 1.0), 476, 200)
    parts = [text(320, 34, "SETBG colours the screen", size=28, bold=True), text(164, 78, "Before", size=24, bold=True), text(476, 78, "After SETBG yellow", size=24, bold=True),
             screen(16, 94, 296, 220, "#ffffff"), screen(328, 94, 296, 220, "#ffff00"), poly(sqp, color=BLUE[1], width=7, close=True), poly(sqq, color=BLUE[1], width=7, close=True),
             *code_panel(16, 332, 296, 62, [[("REPEAT ", C_BODY), ("4 ", C_NUM), ("[FD ", C_BODY), ("80 ", C_NUM), ("RT ", C_BODY), ("90", C_NUM), ("]", C_BODY)]], size=20, pad=10),
             *code_panel(328, 332, 296, 62, [[("SETBG ", C_TO), ("yellow", C_NAME)]], size=26, pad=10),
             text(320, 436, "The whole screen changes colour.", size=24, bold=True), text(320, 466, "The lines stay where they are.", size=21, fill=LINE)]
    write("logo-background-colour.svg", svg("Before SETBG the screen is white with a blue square on it. After SETBG yellow the whole screen is yellow and the blue square is still there", parts))

    # 15. Contrast
    tiles = [("black", "white", True, "Easy to see"), ("navy", "yellow", True, "Easy to see"), ("black", "black", False, "You cannot see it!"), ("white", "yellow", False, "Hard to see")]
    hexes = {"black": "#000000", "white": "#ffffff", "navy": "#000080", "yellow": "#ffff00"}
    parts = [text(320, 34, "Pick a pen that shows", size=28, bold=True)]
    for k, (bg, pen, good, why) in enumerate(tiles):
        x0 = 16 + (k % 2) * 312
        y0 = 54 + (k // 2) * 196
        parts += [f'<rect x="{x0}" y="{y0}" width="296" height="104" rx="8" fill="{hexes[bg]}" stroke="#94a3b8" stroke-width="3"/>',
                  line(x0 + 40, y0 + 52, x0 + 256, y0 + 52, color=hexes[pen], width=12)]
        if bg == pen:
            parts.append(text(x0 + 148, y0 + 90, "Where is the line?", size=20, fill="#ffffff"))
        parts += [text(x0 + 148, y0 + 134, f"SETBG {bg}", size=20, mono=True, bold=True), text(x0 + 148, y0 + 160, f"SETPC {pen}", size=20, mono=True, bold=True),
                  tick(x0 + 262, y0 + 138) if good else cross(x0 + 262, y0 + 138)]
    parts += [text(320, 444, "Choose a pen colour that is very different", size=22, bold=True), text(320, 470, "from the background.", size=22, bold=True)]
    write("logo-contrast.svg", svg("Four pen and background pairs. White on black and yellow on navy are easy to see. Black on black cannot be seen at all, and yellow on white is hard to see", parts))

    # 16. Night sky project
    ox, oy, sc = 320, 240, 0.9
    def star(x, y, size, col="#fde047"):
        out = []
        for k in range(8):
            ax, ay = pt(ox + x * sc, oy - y * sc, 0, k * 45)
            bx, by = pt(ox + x * sc, oy - y * sc, size * sc, k * 45)
            out.append(line(f"{ax:.1f}", f"{ay:.1f}", f"{bx:.1f}", f"{by:.1f}", color=col, width=4))
        return out
    parts = [text(320, 34, "Project: Night sky", size=28, bold=True), f'<rect x="140" y="60" width="360" height="360" rx="8" fill="#000080" stroke="#94a3b8" stroke-width="3"/>',
             *star(-120, 120, 15), *star(0, 70, 25), *star(110, 130, 20),
             line(ox - 180 * sc, oy + 130 * sc, ox + 180 * sc, oy + 130 * sc, color="#00ff00", width=5),
             line(ox + 120 * sc, oy - 70 * sc, ox + 70.5 * sc, oy - 20.5 * sc, color="#ffffff", width=5),
             text(ox - 50 * sc, oy + 165 * sc, "Night sky", size=24, anchor="start", fill="#ffffff", bold=True),
             text(ox - 120 * sc, oy - 120 * sc + 40, "-120 120", size=20, fill="#fcd34d", bold=True), text(ox, oy - 70 * sc + 44, "0 70", size=20, fill="#fcd34d", bold=True),
             text(ox + 110 * sc, oy - 130 * sc + 40, "110 130", size=20, fill="#fcd34d", bold=True),
             text(320, 452, "Stars placed with SETXY on a dark sky.", size=22, bold=True)]
    write("logo-night-sky.svg", svg("The Night sky project: a navy sky with three yellow stars placed with SETXY at -120 120, 0 70 and 110 130, a green ground line, a white shooting star and the words Night sky", parts))


def section_7():
    PAL = ["#000000", "#0000ff", "#00ff00", "#00ffff", "#ff0000", "#ff00ff", "#ffff00", "#ffffff",
           "#9b603b", "#c58812", "#64a240", "#78bbbb", "#ff9577", "#9071d0", "#ffa300", "#b7b7b7"]

    # 1. The four maths signs
    cards = [("+", "plus", "FD 40 + 10", "goes 50 steps", BLUE), ("−", "minus", "FD 40 - 10", "goes 30 steps", PURPLE),
             ("*", "times", "FD 40 * 2", "goes 80 steps", GREEN), ("/", "divide", "FD 40 / 2", "goes 20 steps", AMBER)]
    parts = [text(320, 38, "Logo can do sums", size=28, bold=True)]
    for k, (sign, name, code_, result, col) in enumerate(cards):
        x, y = 20 + (k % 2) * 306, 62 + (k // 2) * 176
        parts += [box(x, y, 294, 160, col), text(x + 52, y + 92, sign, size=64, bold=True, fill=col[1], mono=True),
                  text(x + 52, y + 134, name, size=22, bold=True, fill=col[1]),
                  *code_panel(x + 100, y + 32, 178, 52, [code_], size=22, pad=14),
                  text(x + 189, y + 126, result, size=22, bold=True, fill=col[1])]
    parts += [text(320, 442, "Put a space on each side of the sign.", size=24, bold=True),
              text(320, 472, "FD 40 - 10 works. FD 40 -10 does not.", size=21, fill=LINE)]
    write("logo-maths-signs.svg", svg("The four maths signs in Logo. Plus: FD 40 + 10 goes 50 steps. Minus: FD 40 - 10 goes 30 steps. Times is a star: FD 40 * 2 goes 80 steps. Divide is a slash: FD 40 / 2 goes 20 steps", parts))

    # 2. Let Logo do the turn sum
    hep = centred(polygon_pts(7, 60, 0, 0, 1.25), 480, 276)
    parts = [text(320, 36, "Let Logo do the turn sum", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT ", C_KW), ("7 ", C_NUM), ("[FD ", C_KW), ("60 ", C_NUM), ("RT ", C_KW), ("360 ", C_NUM), ("/ ", C_KW), ("7", C_NUM), ("]", C_KW)]], size=26, pad=13),
             *label_box(20, 132, 290, 76, AMBER, "360 / 7", "is about 51.4"),
             *label_box(20, 222, 290, 76, GREEN, "7 turns of 51.4", "make one full turn"),
             text(165, 340, "Logo keeps every digit,", size=22), text(165, 370, "so the shape still closes.", size=22),
             paper(340, 124, 280, 304), poly(hep, color=BLUE[1], width=7, close=True), turtle(hep[0][0], hep[0][1], 0, s=1.3),
             text(320, 464, "Change the 7 in both places for any polygon.", size=22, bold=True)]
    write("logo-maths-turn.svg", svg("The code REPEAT 7 [FD 60 RT 360 / 7] draws a seven sided shape. 360 divided by 7 is about 51.4, and seven turns of 51.4 make one full turn, so the shape closes", parts))

    # 3. Which sum first?
    plain = [("FD ", C_KW), ("20 ", C_NUM), ("+ ", C_KW), ("10 ", C_NUM), ("* ", C_KW), ("4", C_NUM)]
    brack = [("FD ", C_KW), ("(", C_TEXT), ("20 ", C_NUM), ("+ ", C_KW), ("10", C_NUM), (") ", C_TEXT), ("* ", C_KW), ("4", C_NUM)]
    parts = [text(320, 36, "Which sum is done first?", size=28, bold=True)]
    for k, (head, cl, steps, n, col) in enumerate([("Times goes first", plain, ["1. 10 * 4 is 40", "2. 20 + 40 is 60"], 60, BLUE),
                                                   ("Brackets go first", brack, ["1. (20 + 10) is 30", "2. 30 * 4 is 120"], 120, GREEN)]):
        x = 20 + k * 306
        parts += [box(x, 60, 294, 340, col), text(x + 147, 94, head, size=24, bold=True, fill=col[1]),
                  *code_panel(x + 14, 110, 266, 54, [cl], size=24, pad=14),
                  text(x + 24, 210, steps[0], size=22, anchor="start"), text(x + 24, 246, steps[1], size=22, anchor="start"),
                  f'<rect x="{x + 24}" y="278" width="{n * 2}" height="46" rx="8" fill="{col[1]}"/>',
                  text(x + 24 + n, 309, f"FD {n}", size=24, bold=True, fill="#ffffff"),
                  text(x + 147, 366, f"the turtle goes {n} steps", size=22, bold=True, fill=col[1])]
    parts += [text(320, 438, "Times and divide go before plus and minus.", size=22, bold=True),
              text(320, 468, "Round brackets ( ) go before everything.", size=22, fill=LINE)]
    write("logo-maths-order.svg", svg("FD 20 + 10 * 4 does the times first: 10 times 4 is 40, then 20 plus 40 is 60. FD (20 + 10) * 4 does the brackets first: 30 times 4 is 120", parts))

    # 4. A variable is a box with a name
    parts = [text(320, 36, "A variable is a box with a name", size=28, bold=True),
             text(150, 80, "1. Make the box", size=22, bold=True, fill=BLUE[1]),
             *code_panel(20, 92, 260, 60, [[("MAKE ", C_KW), ("\"size ", C_TEXT), ("50", C_NUM)]], size=28, pad=14),
             arrow("M150 156V190"),
             box(70, 214, 160, 116, AMBER), text(150, 292, "50", size=60, bold=True, mono=True, fill=AMBER[1]),
             box(100, 192, 100, 40, BLUE), text(150, 220, "size", size=24, bold=True, mono=True, fill=BLUE[1]),
             text(150, 360, "a box called size", size=22),
             text(480, 80, "2. Use the box", size=22, bold=True, fill=GREEN[1]),
             *code_panel(350, 92, 260, 60, [[("FD ", C_KW), (":size", C_BODY)]], size=28, pad=14),
             arrow("M236 272H352", color=GREEN[1], marker="g"), text(294, 254, ":size", size=22, bold=True, mono=True, fill=GREEN[1]),
             paper(360, 170, 240, 210), line(480, 350, 480, 290, color=BLUE[1], width=7), turtle(480, 290, 0, s=1.2),
             text(480, 408, "goes 50 steps", size=22, bold=True),
             text(320, 446, "The colon : takes the number out of the box.", size=22, bold=True),
             text(320, 472, "The quote mark \" goes in MAKE, before the name.", size=21, fill=LINE)]
    write("logo-variable-box.svg", svg("MAKE \"size 50 makes a box called size that holds the number 50. FD :size takes the number out of the box, so the turtle goes forward 50", parts))

    # 5. Change what is in the box
    parts = [text(320, 36, "Change what is in the box", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("MAKE ", C_KW), ("\"size ", C_TEXT), (":size ", C_BODY), ("+ ", C_KW), ("10", C_NUM)]], size=28, pad=13),
             box(50, 146, 150, 112, AMBER), text(125, 224, "50", size=56, bold=True, mono=True, fill=AMBER[1]), text(125, 288, "size now", size=22, bold=True),
             box(440, 146, 150, 112, GREEN), text(515, 224, "60", size=56, bold=True, mono=True, fill=GREEN[1]), text(515, 288, "size after", size=22, bold=True),
             arrow("M208 202H432", color=GREEN[1], marker="g"), text(320, 186, "+ 10", size=30, bold=True, mono=True, fill=GREEN[1]),
             text(60, 344, "1. Take the number out of the box: 50", size=22, anchor="start"),
             text(60, 378, "2. Add 10 to it: 60", size=22, anchor="start"),
             text(60, 412, "3. Put the new number back in the box.", size=22, anchor="start"),
             text(320, 460, "The old number is gone. The box holds 60.", size=22, bold=True)]
    write("logo-variable-change.svg", svg("MAKE \"size :size + 10 takes the number 50 out of the box called size, adds 10 and puts 60 back in the box", parts))

    # 6. Two variables, two shapes
    hexa = centred(polygon_pts(6, 50, 0, 0, 1.3), 165, 282)
    octa = centred(polygon_pts(8, 36, 0, 0, 1.3), 475, 282)
    parts = [text(320, 36, "Change two numbers, change the shape", size=28, bold=True),
             *code_panel(20, 50, 600, 112, [[("MAKE ", C_KW), ("\"sides ", C_TEXT), ("6", C_NUM)], [("MAKE ", C_KW), ("\"size ", C_TEXT), ("50", C_NUM)],
                                           [("REPEAT ", C_KW), (":sides ", C_BODY), ("[FD ", C_KW), (":size ", C_BODY), ("RT ", C_KW), ("360 / ", C_NUM), (":sides", C_BODY), ("]", C_KW)]], size=21, pad=12),
             paper(20, 180, 290, 220), poly(hexa, color=BLUE[1], width=7, close=True), turtle(hexa[0][0], hexa[0][1], 0, s=1.1),
             paper(330, 180, 290, 220), poly(octa, color=GREEN[1], width=7, close=True), turtle(octa[0][0], octa[0][1], 0, s=1.1),
             text(165, 428, "sides 6, size 50", size=22, bold=True, fill=BLUE[1], mono=True), text(475, 428, "sides 8, size 36", size=22, bold=True, fill=GREEN[1], mono=True),
             text(320, 464, "The same code draws both shapes.", size=22, bold=True)]
    write("logo-two-variables.svg", svg("The same code with two variables draws a hexagon when sides is 6 and size is 50, and an octagon when sides is 8 and size is 36", parts))

    # 7. REPCOUNT counts the loops
    parts = [text(320, 36, "REPCOUNT counts the loops", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT ", C_KW), ("4 ", C_NUM), ("[LABEL ", C_KW), ("REPCOUNT ", C_BODY), ("FD ", C_KW), ("40", C_NUM), ("]", C_KW)]], size=26, pad=13)]
    cols = [BLUE, GREEN, AMBER, PURPLE]
    for i, ordn in enumerate(["1st", "2nd", "3rd", "4th"]):
        x = 20 + i * 156
        parts += [box(x, 140, 130, 164, cols[i]), text(x + 65, 174, f"{ordn} time", size=22, bold=True, fill=cols[i][1]),
                  text(x + 65, 250, str(i + 1), size=64, bold=True, mono=True, fill=cols[i][1]), text(x + 65, 286, "REPCOUNT", size=20, fill=INK)]
        if i < 3:
            parts.append(arrow(f"M{x + 134} 222H{x + 152}", width=4))
    parts += [text(320, 350, "REPCOUNT starts at 1.", size=26, bold=True), text(320, 386, "It goes up by 1 each time round the loop.", size=22),
              text(320, 438, "Use it in a sum, and every time round is different.", size=22, bold=True, fill=BLUE[1])]
    write("logo-repcount-counter.svg", svg("REPEAT 4 [LABEL REPCOUNT FD 40]: REPCOUNT is 1 the first time round, 2 the second time, 3 the third time and 4 the fourth time", parts))

    # 8. Growing steps make a spiral
    cmds = [(c, n) for k in range(1, 21) for c, n in (("FD", 8 * k), ("RT", 90))]
    sp = turtle_path(cmds, 460, 282, 1.55)
    rows = ["REPCOUNT 1: FD 8", "REPCOUNT 2: FD 16", "REPCOUNT 3: FD 24", "REPCOUNT 4: FD 32", "...", "REPCOUNT 20: FD 160"]
    parts = [text(320, 36, "Growing steps make a spiral", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT ", C_KW), ("20 ", C_NUM), ("[FD ", C_KW), ("REPCOUNT ", C_BODY), ("* ", C_KW), ("8 ", C_NUM), ("RT ", C_KW), ("90", C_NUM), ("]", C_KW)]], size=26, pad=13),
             box(20, 130, 270, 300, BLUE), text(155, 166, "Each time round", size=22, bold=True, fill=BLUE[1])]
    for k, r in enumerate(rows):
        parts.append(text(40, 214 + k * 40, r, size=20, anchor="start", mono=True, bold=(k < 4 or k == 5)))
    parts += [paper(310, 124, 310, 312), poly(sp, color=GREEN[1], width=5), turtle(sp[0][0], sp[0][1], 0, s=0.9),
              text(320, 466, "Longer steps each time make the turtle spiral out.", size=22, bold=True)]
    write("logo-repcount-spiral.svg", svg("REPEAT 20 [FD REPCOUNT * 8 RT 90]: the first step is 8, then 16, then 24 and so on up to 160, so the turtle draws a square spiral that grows", parts))

    # 9. REPCOUNT picks the colour
    names = ["blue", "green", "cyan", "red", "magenta"]
    parts = [text(320, 36, "REPCOUNT picks the colour", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT ", C_KW), ("5 ", C_NUM), ("[SETPC ", C_KW), ("REPCOUNT ", C_BODY), ("FD ", C_KW), ("100 ", C_NUM), ("BK ", C_KW), ("100 ", C_NUM), ("RT ", C_KW), ("72", C_NUM), ("]", C_KW)]], size=21, pad=14)]
    for k in range(5):
        y = 134 + k * 48
        parts += [f'<rect x="24" y="{y}" width="54" height="34" rx="8" fill="{PAL[k + 1]}" stroke="#475569" stroke-width="2.5"/>',
                  text(92, y + 26, f"time {k + 1}: colour {k + 1} ({names[k]})", size=20, anchor="start")]
    parts += [text(24, 384, "SETPC REPCOUNT uses the", size=22, anchor="start", bold=True), text(24, 412, "loop number as the", size=22, anchor="start", bold=True),
              text(24, 440, "colour number.", size=22, anchor="start", bold=True), paper(400, 126, 220, 306)]
    cx, cy = 510, 282
    for k in range(5):
        x2, y2 = pt(cx, cy, 92, k * 72)
        parts.append(line(cx, cy, round(x2, 1), round(y2, 1), color=PAL[k + 1], width=7))
    parts += [turtle(cx, cy, 0, s=0.9), text(320, 466, "Five spokes, five colours.", size=22, bold=True)]
    write("logo-repcount-colours.svg", svg("REPEAT 5 [SETPC REPCOUNT FD 100 BK 100 RT 72] draws five spokes. The first time the colour number is 1, which is blue, then 2 green, 3 cyan, 4 red and 5 magenta", parts))

    # 10. RANDOM picks for you
    parts = [text(320, 36, "RANDOM picks a number for you", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("RANDOM ", C_KW), ("10", C_NUM)]], size=30, pad=13),
             text(320, 146, "It can pick any one of these:", size=22)]
    for i in range(10):
        parts += [f'<circle cx="{48 + i * 52}" cy="196" r="22" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>', text(48 + i * 52, 205, str(i), size=24, bold=True, fill=AMBER[1])]
    parts += [f'<circle cx="568" cy="196" r="22" fill="#f1f5f9" stroke="#94a3b8" stroke-width="3" stroke-dasharray="5 4"/>', text(568, 205, "10", size=22, fill="#94a3b8"),
              cross(568, 196), text(568, 244, "never 10", size=20, fill=RED[1], bold=True),
              text(320, 292, "Each time you press Run, it picks one:", size=22),
              f'<circle cx="190" cy="360" r="44" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="4"/>', text(190, 378, "7", size=52, bold=True, fill=BLUE[1]),
              f'<circle cx="450" cy="360" r="44" fill="{GREEN[0]}" stroke="{GREEN[1]}" stroke-width="4"/>', text(450, 378, "2", size=52, bold=True, fill=GREEN[1]),
              text(190, 432, "Run 1", size=22, bold=True), text(450, 432, "Run 2", size=22, bold=True),
              text(320, 468, "A different number each time. 0 up to 9.", size=22, bold=True)]
    write("logo-random-pick.svg", svg("RANDOM 10 picks one number from 0 up to 9. It never picks 10. Each time you press Run it may pick a different number, like 7 the first time and 2 the second time", parts))

    # 11. RANDOM 16 picks a colour
    parts = [text(320, 36, "RANDOM 16 picks a colour", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("SETPC ", C_KW), ("RANDOM ", C_BODY), ("16", C_NUM)]], size=30, pad=13)]
    for i in range(16):
        x, y = 36 + (i % 8) * 72, 134 + (i // 8) * 108
        dash = ' stroke-dasharray="7 5"' if i == 7 else ""
        parts += [f'<rect x="{x}" y="{y}" width="64" height="64" rx="10" fill="{PAL[i]}" stroke="#475569" stroke-width="2.5"{dash}/>', text(x + 32, y + 92, str(i), size=22, bold=True)]
    parts += [text(320, 372, "Colour 7 is white. On a white screen,", size=22, bold=True, fill=RED[1]), text(320, 402, "a white line cannot be seen!", size=22, bold=True, fill=RED[1]),
              text(320, 448, "Colour 0 is black. It is hard to see on a dark screen.", size=21, fill=LINE)]
    write("logo-random-colours.svg", svg("The sixteen pen colours numbered 0 to 15. SETPC RANDOM 16 picks one of them. Colour 7 is white, so it cannot be seen on a white screen", parts))

    # 12. Move the range
    parts = [text(320, 36, "Move the numbers with a sum", size=28, bold=True),
             *code_panel(20, 50, 600, 96, [[("MAKE ", C_KW), ("\"x ", C_TEXT), ("RANDOM ", C_BODY), ("300", C_NUM)], [("MAKE ", C_KW), ("\"x ", C_TEXT), (":x ", C_BODY), ("- ", C_KW), ("150", C_NUM)]], size=24, pad=12),
             box(60, 176, 520, 52, BLUE), text(320, 210, "RANDOM 300 picks 0 to 299", size=24, bold=True, fill=BLUE[1]),
             text(60, 258, "0", size=22, bold=True, anchor="middle"), text(580, 258, "299", size=22, bold=True, anchor="middle"),
             arrow("M320 270V326", color=GREEN[1], marker="g"), text(336, 306, "take away 150", size=22, bold=True, fill=GREEN[1], anchor="start"),
             box(60, 340, 520, 52, GREEN), text(320, 374, "x is now -150 to 149", size=24, bold=True, fill=GREEN[1]),
             f'<line x1="320" y1="394" x2="320" y2="406" stroke="{RED[1]}" stroke-width="4"/>',
             text(60, 430, "-150", size=22, bold=True), text(320, 430, "0", size=22, bold=True, fill=RED[1]), text(580, 424, "149", size=22, bold=True),
             text(320, 466, "Now places can be left or right of the middle.", size=22, bold=True)]
    write("logo-random-range.svg", svg("MAKE \"x RANDOM 300 picks a number from 0 to 299. MAKE \"x :x - 150 takes away 150, so x is now from -150 to 149 and places can be left or right of the middle", parts))

    # 13. Keep a random number
    parts = [text(320, 36, "Keep a random number", size=28, bold=True),
             text(165, 78, "Two RANDOMs", size=24, bold=True, fill=RED[1]), text(475, 78, "One RANDOM, kept", size=24, bold=True, fill=GREEN[1]),
             *code_panel(20, 92, 290, 96, [[("FD ", C_KW), ("RANDOM ", C_BODY), ("100", C_NUM)], [("BK ", C_KW), ("RANDOM ", C_BODY), ("100", C_NUM)]], size=24, pad=14),
             *code_panel(330, 92, 290, 126, [[("MAKE ", C_KW), ("\"len ", C_TEXT), ("RANDOM ", C_BODY), ("100", C_NUM)], [("FD ", C_KW), (":len", C_BODY)], [("BK ", C_KW), (":len", C_BODY)]], size=22, pad=14),
             paper(20, 228, 290, 180), paper(330, 228, 290, 180),
             line(150, 388, 150, 262, color=BLUE[1], width=7), line(180, 262, 180, 322, color=RED[1], width=7), cross(180, 336, col=RED[1]), dot(150, 388, col=GREEN[1], r=9),
             text(202, 342, "stops here", size=20, fill=RED[1], anchor="start", bold=True), text(176, 392, "start", size=20, anchor="start", fill=GREEN[1], bold=True),
             line(462, 388, 462, 262, color=BLUE[1], width=7), line(488, 262, 488, 388, color=GREEN[1], width=7), dot(475, 388, col=GREEN[1], r=9), tick(552, 330, col=GREEN[1]),
             text(546, 360, "home", size=20, fill=GREEN[1], bold=True),
             text(165, 438, "Not home: the numbers differ", size=20, fill=RED[1], bold=True), text(475, 438, "Back home: the same number", size=20, fill=GREEN[1], bold=True),
             text(320, 470, "Each RANDOM you write picks a new number.", size=21, fill=LINE)]
    write("logo-random-keep.svg", svg("Two separate RANDOM numbers go out and back different distances, so the turtle does not get home. One RANDOM kept in a variable called len and used twice takes the turtle out and back home", parts))

    # 14. IF asks a question
    parts = [text(320, 36, "IF asks a question", size=28, bold=True),
             *code_panel(20, 50, 600, 56, [[("IF ", C_KW), (":size ", C_BODY), ("> ", C_KW), ("50 ", C_NUM), ("[SETPC red]", C_KW)]], size=26, pad=13),
             f'<polygon points="200,150 350,220 200,290 50,220" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="4"/>',
             text(200, 214, "Is :size", size=22, bold=True, mono=True), text(200, 242, "more than 50?", size=22, bold=True),
             arrow("M356 220H430", color=GREEN[1], marker="g"), text(392, 206, "yes", size=22, bold=True, fill=GREEN[1]),
             box(436, 186, 184, 68, GREEN), text(528, 214, "SETPC red", size=22, bold=True, mono=True, fill=GREEN[1]), text(528, 240, "runs", size=20),
             arrow("M200 296V350", color=RED[1], marker="r"), text(214, 330, "no", size=22, bold=True, fill=RED[1], anchor="start"),
             box(60, 356, 280, 60, GREY), text(200, 392, "the [ ] is skipped", size=22, bold=True, fill=GREY[1]),
             text(320, 462, "The commands in [ ] run only if the answer is yes.", size=22, bold=True)]
    write("logo-if-question.svg", svg("IF asks a question. In IF :size > 50 [SETPC red], if the answer to is :size more than 50 is yes, SETPC red runs. If the answer is no, the commands in the square brackets are skipped", parts))

    # 15. IFELSE: two roads
    parts = [text(320, 36, "IFELSE chooses one of two", size=28, bold=True),
             *code_panel(20, 50, 600, 56, [[("IFELSE ", C_KW), (":size ", C_BODY), ("> ", C_KW), ("50 ", C_NUM), ("[SETPC red] [SETPC blue]", C_KW)]], size=22, pad=13),
             f'<polygon points="320,120 440,190 320,260 200,190" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="4"/>',
             text(320, 186, "Is :size", size=22, bold=True, mono=True), text(320, 216, "more than 50?", size=21, bold=True),
             arrow("M446 190H470", color=GREEN[1], marker="g"), text(548, 150, "yes", size=22, bold=True, fill=GREEN[1]),
             arrow("M194 190H170", color=RED[1], marker="r"), text(92, 150, "no", size=22, bold=True, fill=RED[1]),
             box(476, 160, 144, 64, RED), text(548, 200, "SETPC red", size=21, bold=True, mono=True, fill=RED[1]),
             box(20, 160, 144, 64, BLUE), text(92, 200, "SETPC blue", size=21, bold=True, mono=True, fill=BLUE[1]),
             arrow("M548 230V318", marker="a"), arrow("M92 230V318", marker="a"),
             box(70, 322, 500, 64, GREY), text(320, 362, "then the next command", size=24, bold=True, fill=GREY[1]),
             text(320, 432, "Only ONE of the two lists runs.", size=24, bold=True), text(320, 464, "IF has one list. IFELSE has two.", size=22, fill=LINE)]
    write("logo-ifelse-fork.svg", svg("IFELSE chooses one of two lists. If the answer to is :size more than 50 is yes, SETPC red runs. If it is no, SETPC blue runs. Then the program carries on with the next command", parts))

    # 16. Coin toss
    parts = [text(320, 36, "Toss a coin with RANDOM 2", size=28, bold=True),
             *code_panel(20, 50, 600, 56, [[("IFELSE ", C_KW), ("RANDOM ", C_BODY), ("2 ", C_NUM), ("= ", C_KW), ("0 ", C_NUM), ("[SETPC red] [SETPC blue]", C_KW)]], size=21, pad=13),
             text(320, 150, "RANDOM 2 picks 0 or 1. Each is as likely as the other.", size=22),
             f'<circle cx="170" cy="236" r="52" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="5"/>', text(170, 258, "0", size=60, bold=True, fill=AMBER[1]),
             f'<circle cx="470" cy="236" r="52" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="5"/>', text(470, 258, "1", size=60, bold=True, fill=AMBER[1]),
             text(170, 320, "yes, it is 0", size=22, bold=True, fill=GREEN[1]), text(470, 320, "no, it is not 0", size=22, bold=True, fill=RED[1]),
             arrow("M170 332V366", color=GREEN[1], marker="g"), arrow("M470 332V366", color=RED[1], marker="r"),
             box(70, 372, 200, 52, RED), text(170, 406, "SETPC red", size=22, bold=True, mono=True, fill=RED[1]),
             box(370, 372, 200, 52, BLUE), text(470, 406, "SETPC blue", size=22, bold=True, mono=True, fill=BLUE[1]),
             text(320, 462, "Press Run again and the colours change.", size=22, bold=True)]
    write("logo-coin-toss.svg", svg("A coin toss in Logo. RANDOM 2 picks 0 or 1. If it picks 0 the pen turns red. If it picks 1 the pen turns blue", parts))

    # 17. Project: Confetti
    import random as _r
    rnd = _r.Random(11)
    parts = [text(320, 34, "Project: Confetti", size=28, bold=True), '<rect x="120" y="50" width="400" height="372" rx="8" fill="#000000" stroke="#94a3b8" stroke-width="3"/>']
    for _ in range(46):
        cx, cy, ang = rnd.randint(150, 490), rnd.randint(80, 392), rnd.randint(0, 359)
        col = PAL[rnd.randint(8, 15)] if rnd.random() > 0.2 else "#ffffff"
        x2, y2 = pt(cx, cy, 22, ang)
        parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    parts += [text(320, 452, "Random places, colours and turns.", size=22, bold=True), text(320, 474, "One in five pieces is white.", size=20, fill=LINE)]
    write("logo-confetti.svg", svg("The Confetti project: many short coloured strips scattered over a black screen, each in a random place, a random colour and pointing a random way. About one in five strips is white", parts))


class Tt:
    """A tiny turtle for drawing the pictures in the diagrams. (x, y) are SVG coordinates, heading 0 is up, 90 is right."""
    def __init__(self, x=0, y=0, h=0, scale=1.0, col="#1e293b", w=4):
        self.x, self.y, self.h, self.k, self.col, self.w, self.down, self.out = x, y, h, scale, col, w, True, []
    def fd(self, n):
        nx, ny = pt(self.x, self.y, n * self.k, self.h)
        if self.down:
            self.out.append((((self.x, self.y), (nx, ny)), self.col, self.w))
        self.x, self.y = nx, ny
        return self
    def bk(self, n):
        return self.fd(-n)
    def rt(self, a):
        self.h += a
        return self
    def lt(self, a):
        self.h -= a
        return self
    def pu(self):
        self.down = False
        return self
    def pd(self):
        self.down = True
        return self
    def to(self, x, y, h=None):
        self.x, self.y = x, y
        if h is not None:
            self.h = h
        return self
    def arc(self, a, r):
        n = max(8, int(abs(a) / 4))
        pts = [pt(self.x, self.y, r * self.k, self.h + a * i / n) for i in range(n + 1)]
        if self.down:
            self.out.append((tuple(pts), self.col, self.w))
        return self
    def svg(self):
        res = []
        for pts, col, w in self.out:
            d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
            res.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
        return res


def centred_turtle(build, cx, cy, **kw):
    """Draws with build(t) on a scratch turtle, then again so that the middle of the drawing is at (cx, cy). Returns the turtle."""
    t0 = Tt(0, 0, 0, **kw)
    build(t0)
    xs = [a for seg, c, w in t0.out for a, b in seg]
    ys = [b for seg, c, w in t0.out for a, b in seg]
    t1 = Tt(cx - (min(xs) + max(xs)) / 2, cy - (min(ys) + max(ys)) / 2, 0, **kw)
    build(t1)
    return t1


def star_t(x, y, points, rounds, size, scale, col=BLUE[1], w=4):
    t = Tt(x, y, 0, scale, col, w)
    t.to(x, y, 0)
    # centre the star roughly: start at the lower part
    for _ in range(points):
        t.fd(size).rt(360 * rounds / points)
    return t


def petal_t(t, size):
    for _ in range(2):
        for _ in range(45):
            t.fd(size).rt(2)
        t.rt(90)


def section_8():
    PAL = {"red": "#dc2626", "orange": "#ea580c", "yellow": "#eab308", "green": "#16a34a", "blue": "#2563eb", "purple": "#7c3aed", "brown": "#7c4a1e", "gold": "#ca8a04", "cyan": "#0891b2", "magenta": "#c026d3"}

    # 1. Why a star has sharp points
    t = star_t(190, 350, 5, 2, 100, 1.5)
    parts = [text(320, 36, "A star is a big turn", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT ", C_KW), ("5 ", C_NUM), ("[FD ", C_KW), ("100 ", C_NUM), ("RT ", C_KW), ("144", C_NUM), ("]", C_KW)]], size=26, pad=13),
             paper(20, 124, 330, 340), *t.svg(), turtle(190, 350, 0, s=1.3),
             *label_box(370, 140, 250, 76, RED, "RT 144", "a big turn"),
             *label_box(370, 232, 250, 76, GREEN, "5 corners", "5 sharp points"),
             text(495, 352, "The turtle turns more", size=22), text(495, 382, "than half way round,", size=22), text(495, 412, "so the corner is sharp.", size=22),
             text(495, 450, "RT 72 would make a pentagon.", size=20, fill=LINE)]
    write("logo-star-turn.svg", svg("The code REPEAT 5 [FD 100 RT 144] draws a five-point star. At each of the five corners the turtle turns 144 degrees, which is a big turn, so every corner is a sharp point", parts))

    # 2. Star rule
    parts = [text(320, 36, "The star rule: RT 360 * rounds / points", size=26, bold=True)]
    specs = [(5, 2, 62, "5 points, 2 rounds", "360 * 2 / 5 = 144"), (7, 2, 58, "7 points, 2 rounds", "360 * 2 / 7 = 103"), (7, 3, 58, "7 points, 3 rounds", "360 * 3 / 7 = 154")]
    for k, (pn, rd, size, head, sub) in enumerate(specs):
        x = 107 + k * 213
        parts += [box(x - 100, 60, 200, 330, BLUE if k == 0 else GREEN if k == 1 else AMBER)]
        st = Tt(x, 240, 0, 1.0, BLUE[1], 4)
        # find a start so that the star is roughly centred: walk and centre
        tt = Tt(0, 0, 0, 1.0)
        for _ in range(pn):
            tt.fd(size).rt(360 * rd / pn)
        xs = [a for seg, c, w in tt.out for a, b in seg]
        ys = [b for seg, c, w in tt.out for a, b in seg]
        st = centred_turtle(lambda q, pn=pn, rd=rd, size=size: [q.fd(size * 1.5).rt(360 * rd / pn) for _ in range(pn)], x, 225, scale=1.0, col=INK, w=4)
        parts += st.svg() + [text(x, 100, head.split(",")[0], size=22, bold=True), text(x, 128, head.split(", ")[1], size=22, bold=True)]
        parts += [text(x, 350, sub.split(" = ")[0], size=20, mono=True), text(x, 378, "= " + sub.split(" = ")[1], size=22, bold=True, mono=True)]
    parts += [text(320, 430, "More rounds make a sharper star.", size=24, bold=True), text(320, 460, "A star only closes with whole numbers.", size=20, fill=LINE)]
    write("logo-star-rounds.svg", svg("Three stars. 5 points and 2 rounds: 360 * 2 / 5 is a turn of 144. 7 points and 2 rounds: 360 * 2 / 7 is a turn of about 103, which makes a wide star. 7 points and 3 rounds: 360 * 3 / 7 is a turn of about 154, which makes a sharp star", parts))

    # 3. STAR procedure
    parts = [text(320, 36, "A STAR procedure with three inputs", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("TO STAR ", C_KW), (":points :rounds :size", C_NUM)]], size=26, pad=13)]
    for k, (nm, col) in enumerate([("points", BLUE), ("rounds", GREEN), ("size", AMBER)]):
        parts += [box(30 + k * 200, 124, 180, 56, col), text(120 + k * 200, 160, ":" + nm, size=26, bold=True, mono=True, fill=col[1])]
    for k, (pn, rd, size, args) in enumerate([(5, 2, 52, "STAR 5 2 80"), (7, 3, 46, "STAR 7 3 70"), (8, 3, 44, "STAR 8 3 60")]):
        x = 107 + k * 213
        tt = Tt(0, 0, 0, 1.0)
        for _ in range(pn):
            tt.fd(size).rt(360 * rd / pn)
        xs = [a for seg, c, w in tt.out for a, b in seg]
        ys = [b for seg, c, w in tt.out for a, b in seg]
        st = centred_turtle(lambda q, pn=pn, rd=rd, size=size: [q.fd(size * 1.6).rt(360 * rd / pn) for _ in range(pn)], x, 293, scale=1.0, col=[BLUE, GREEN, AMBER][k][1], w=4)
        parts += [paper(x - 100, 198, 200, 190)] + st.svg() + [text(x, 424, args, size=22, bold=True, mono=True)]
    parts += [text(320, 466, "One procedure draws every star.", size=22, bold=True)]
    write("logo-star-procedure.svg", svg("The STAR procedure has three input slots: points, rounds and size. STAR 5 2 80 draws a five-point star, STAR 7 3 70 draws a sharp seven-point star and STAR 8 3 60 draws an eight-point star", parts))

    # 4. Petal
    t = Tt(230, 430, 0, 1.0, PAL["red"], 6)
    petal_t(t, 4.0)
    parts = [text(320, 36, "A petal is two quarter circles", size=28, bold=True),
             *code_panel(20, 52, 360, 56, [[("REPEAT ", C_KW), ("45 ", C_NUM), ("[FD ", C_KW), ("2 ", C_NUM), ("RT ", C_KW), ("2", C_NUM), ("]", C_KW)]], size=26, pad=13),
             text(500, 88, "= one quarter circle", size=22, bold=True, fill=BLUE[1]),
             paper(20, 124, 600, 340), *t.svg(), turtle(230, 430, 0, s=1.4),
             text(420, 300, "1. quarter circle", size=22, bold=True, fill=BLUE[1], anchor="start"), text(420, 330, "2. RT 90", size=22, bold=True, fill=AMBER[1], anchor="start"),
             text(420, 360, "3. quarter circle", size=22, bold=True, fill=BLUE[1], anchor="start"), text(420, 390, "4. RT 90", size=22, bold=True, fill=AMBER[1], anchor="start"),
             text(110, 300, "Ends where", size=22, bold=True, fill=GREEN[1]), text(110, 330, "it began,", size=22, bold=True, fill=GREEN[1]), text(110, 360, "facing up.", size=22, bold=True, fill=GREEN[1])]
    write("logo-petal.svg", svg("A petal is two quarter circles. The turtle draws a quarter circle with REPEAT 45 [FD 2 RT 2], turns right 90, draws a second quarter circle, and turns right 90 again. It finishes where it started, facing the same way", parts))

    # 5. Petal ring
    parts = [text(320, 36, "Turn the petal round the middle", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT ", C_KW), ("8 ", C_NUM), ("[PETAL ", C_KW), ("RT ", C_KW), ("360 ", C_NUM), ("/ ", C_KW), ("8", C_NUM), ("]", C_KW)]], size=26, pad=13),
             paper(20, 124, 360, 340)]
    t = Tt(200, 294, 0, 1.0, PAL["magenta"], 4)
    for _ in range(8):
        petal_t(t, 2.4)
        t.rt(45)
    parts += t.svg() + [turtle(200, 294, 0, s=1.2),
              *label_box(400, 140, 220, 76, AMBER, "8 petals", "45 degrees each"),
              text(510, 262, "8 turns of 45", size=22, bold=True), text(510, 292, "= 360", size=26, bold=True, fill=GREEN[1]),
              text(510, 340, "a full turn", size=22), text(510, 410, "Same rule as before:", size=20, fill=LINE), text(510, 436, "360 / copies", size=22, bold=True, mono=True)]
    write("logo-petal-ring.svg", svg("REPEAT 8 [PETAL RT 360 / 8] draws a flower. Eight petals are turned round the middle, 45 degrees each, and 8 turns of 45 make a full turn of 360", parts))

    # 6. Circle flower
    t = Tt(200, 294, 0, 1.0, PAL["blue"], 4)
    for _ in range(8):
        t.pu().fd(45 * 0.95).pd().arc(360, 35 * 0.95).pu().bk(45 * 0.95).rt(45)
    parts = [text(320, 36, "A flower made of circles", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT 8 [PU FD 45 PD ARC 360 35 ...", C_KW)]], size=22, pad=13),
             paper(20, 124, 360, 340), *t.svg(), turtle(200, 294, 0, s=1.2),
             text(500, 160, "Each time round:", size=22, bold=True),
             text(400, 200, "1. move out 45", size=22, anchor="start"), text(400, 236, "2. draw a circle", size=22, anchor="start"), text(400, 266, "    of radius 35", size=22, anchor="start"),
             text(400, 302, "3. go back to the", size=22, anchor="start"), text(400, 332, "    middle", size=22, anchor="start"), text(400, 368, "4. turn 45", size=22, anchor="start"),
             text(510, 430, "The pen is up to move,", size=20, fill=LINE), text(510, 454, "and down to draw.", size=20, fill=LINE)]
    write("logo-circle-flower.svg", svg("REPEAT 8 [PU FD 45 PD ARC 360 35 PU BK 45 RT 360 / 8] makes a flower of eight circles. Each time round the turtle moves out 45, draws a circle of radius 35, goes back to the middle and turns 45", parts))

    # 7. Square spiral
    def sq_spiral(q):
        n = 5
        for _ in range(24):
            q.fd(n * 1.15).rt(90)
            n += 6
    t = centred_turtle(sq_spiral, 210, 261, scale=1.0, col=BLUE[1], w=4)
    parts = [text(320, 36, "A square spiral grows", size=28, bold=True),
             paper(20, 56, 380, 410), *t.svg(),
             *code_panel(414, 56, 210, 110, [[("MAKE ", C_KW), ("\"len ", C_TEXT), ("5", C_NUM)], [("FD ", C_KW), (":len", C_TEXT)], [("MAKE ", C_KW), ("\"len ", C_TEXT), (":len + ", C_KW), ("6", C_NUM)]], size=20, pad=10),
             text(520, 206, "The lines grow:", size=22, bold=True), text(520, 242, "5", size=26, bold=True, fill=BLUE[1]), text(520, 278, "11", size=26, bold=True, fill=BLUE[1]), text(520, 314, "17", size=26, bold=True, fill=BLUE[1]),
             text(520, 350, "23", size=26, bold=True, fill=BLUE[1]), text(520, 386, "...", size=26, bold=True), text(520, 430, "+ 6 each time", size=22, bold=True, fill=GREEN[1])]
    write("logo-spiral-square.svg", svg("A square spiral. MAKE \"len 5 starts the lines at 5. Each time round, FD :len draws a line, RT 90 turns, and MAKE \"len :len + 6 makes the next line 6 longer: 5, 11, 17, 23 and so on", parts))

    # 8. Spiral angles
    parts = [text(320, 36, "The turn decides the shape", size=28, bold=True)]
    for k, (ang, steps, grow, nm, col) in enumerate([(90, 20, 4, "RT 90", BLUE), (120, 24, 3.5, "RT 120", GREEN), (72, 24, 3.5, "RT 72", AMBER)]):
        x = 107 + k * 213
        def spi(q, ang=ang, steps=steps, grow=grow):
            n = 4
            for _ in range(steps):
                q.fd(n * (1.9 if ang != 72 else 1.35)).rt(ang)
                n += grow
        st = centred_turtle(spi, x, 240, scale=1.0, col=col[1], w=4)
        parts += [box(x - 100, 60, 200, 340, col)] + st.svg() + [text(x, 100, nm, size=28, bold=True, mono=True, fill=col[1]), text(x, 380, ["square", "triangle", "pentagon"][k] + " spiral", size=22, bold=True)]
    parts += [text(320, 436, "Same code. Only the turn changes.", size=24, bold=True), text(320, 466, "A bigger turn means fewer corners.", size=20, fill=LINE)]
    write("logo-spiral-angle.svg", svg("The same code with different turns. RT 90 draws a square spiral. RT 120 draws a triangle spiral. RT 72 draws a pentagon spiral. The turn decides how many corners go round the spiral", parts))

    # 9. Round spiral
    t = Tt(300, 250, 0, 1.0, PURPLE[1], 3)
    size = 1.0
    for i in range(140):
        t.fd(size * 1.9).rt(10)
        size += 0.12
    parts = [text(320, 36, "Small turns make it round", size=28, bold=True),
             paper(20, 56, 400, 410), *t.svg(), turtle(300, 250, 0, s=1.2),
             *label_box(436, 70, 190, 76, BLUE, "RT 10", "a small turn"),
             *label_box(436, 160, 190, 76, GREEN, "start: 1", "grows 0.12"),
             text(530, 286, "1", size=24, bold=True, fill=BLUE[1]), text(530, 318, "1.12", size=24, bold=True, fill=BLUE[1]), text(530, 350, "1.24", size=24, bold=True, fill=BLUE[1]), text(530, 382, "...", size=24, bold=True),
             text(530, 430, "Tiny steps, tiny", size=20, fill=LINE), text(530, 454, "turns: no corners.", size=20, fill=LINE)]
    write("logo-spiral-round.svg", svg("A round spiral. The turn is a small 10 degrees, and the lines start at 1 and grow by 0.12 each time: 1, 1.12, 1.24 and so on. Small turns and small steps make the spiral look round", parts))

    # 10. Ring of squares
    t = Tt(200, 294, 0, 1.0, BLUE[1], 3)
    for _ in range(15):
        for _ in range(4):
            t.fd(80 * 1.15).rt(90)
        t.rt(24)
    parts = [text(320, 36, "A ring of squares", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("REPEAT ", C_KW), ("15 ", C_NUM), ("[REPEAT ", C_KW), ("4 ", C_NUM), ("[FD ", C_KW), ("80 ", C_NUM), ("RT ", C_KW), ("90", C_NUM), ("] RT ", C_KW), ("24", C_NUM), ("]", C_KW)]], size=22, pad=13),
             paper(20, 124, 360, 340), *t.svg(), turtle(200, 294, 0, s=1.2),
             *label_box(396, 140, 224, 76, BLUE, "Inside loop", "draws 1 square"),
             *label_box(396, 232, 224, 76, GREEN, "Outside loop", "turns 24, repeats"),
             text(508, 352, "15 turns of 24", size=22, bold=True), text(508, 384, "= 360", size=26, bold=True, fill=GREEN[1]), text(508, 426, "a full turn", size=22)]
    write("logo-ring-squares.svg", svg("REPEAT 15 [REPEAT 4 [FD 80 RT 90] RT 24] draws a ring of fifteen squares. The inside REPEAT draws one square. The outside REPEAT turns 24 degrees and draws the next square, and fifteen turns of 24 make a full turn", parts))

    # 11. Ring rule
    parts = [text(320, 36, "The ring rule: turn = 360 / copies", size=28, bold=True)]
    for k, (n_, a) in enumerate([(10, 36), (12, 30), (15, 24), (20, 18)]):
        y = 66 + k * 86
        col = [BLUE, GREEN, AMBER, PURPLE][k]
        parts += [box(30, y, 580, 72, col), text(70, y + 46, f"{n_} copies", size=26, bold=True, fill=col[1], anchor="start"),
                  text(270, y + 46, f"360 / {n_}", size=24, mono=True), text(400, y + 46, f"= {a}", size=28, bold=True, mono=True, fill=col[1]),
                  text(520, y + 46, f"{n_} x {a}", size=20, fill=LINE)]
    parts += [text(320, 440, "Copies times turn always make 360.", size=24, bold=True), text(320, 468, "Then the ring closes.", size=20, fill=LINE)]
    write("logo-ring-rule.svg", svg("The turn between copies is 360 divided by the number of copies. 10 copies turn 36. 12 copies turn 30. 15 copies turn 24. 20 copies turn 18. In each case the copies times the turn make 360", parts))

    # 12. Nested colours
    rc = ["#0000ff", "#00ff00", "#00ffff", "#ff0000", "#ff00ff", "#ffff00", "#9b603b", "#c58812", "#64a240", "#78bbbb", "#ff9577", "#9071d0", "#ffa300", "#b7b7b7", "#e11d48"]
    parts = [text(320, 36, "Where does SETPC REPCOUNT go?", size=28, bold=True),
             box(20, 56, 300, 366, GREEN), box(330, 56, 290, 366, RED),
             text(170, 92, "Outside loop", size=24, bold=True, fill=GREEN[1]), text(475, 92, "Inside loop", size=24, bold=True, fill=RED[1]),
             text(170, 122, "REPCOUNT: 1 to 15", size=20), text(475, 122, "REPCOUNT: 1 to 4", size=20)]
    for k in range(15):
        parts.append(f'<rect x="{38 + (k % 5) * 56}" y="{146 + (k // 5) * 62}" width="48" height="48" rx="6" fill="{rc[k]}" stroke="{INK}" stroke-width="2"/>')
    for k in range(15):
        parts.append(f'<rect x="{352 + (k % 5) * 52}" y="{146 + (k // 5) * 62}" width="44" height="48" rx="6" fill="{rc[k % 4]}" stroke="{INK}" stroke-width="2"/>')
    parts += [text(170, 360, "15 different colours", size=22, bold=True, fill=GREEN[1]), text(475, 360, "Only 4 colours,", size=22, bold=True, fill=RED[1]), text(475, 390, "again and again", size=22, bold=True, fill=RED[1]),
              text(170, 394, "one for each square", size=20), text(320, 458, "The loop that SETPC is in decides how many colours.", size=21, bold=True)]
    write("logo-ring-nested-colours.svg", svg("SETPC REPCOUNT in the outer loop gives each of the 15 squares its own colour, because REPCOUNT counts 1 to 15. SETPC REPCOUNT inside the inner loop only counts 1 to 4, so only four colours are used, again and again", parts))

    # 13. Symmetry
    t = Tt(320, 270, 0, 1.0, BLUE[1], 6)
    for _ in range(6):
        t.fd(130).bk(130).rt(60)
    parts = [text(320, 36, "Six arms that look the same", size=28, bold=True), paper(130, 56, 380, 380), *t.svg(), turtle(320, 270, 0, s=1.2)]
    for k in range(6):
        x, y = pt(320, 270, 150, k * 60 + 30)
        parts.append(text(x, y + 7, "60", size=20, bold=True, fill=RED[1]))
    parts += [arc_arrow(320, 270, 58, 4, 56, color=RED[1], marker="r", width=4),
              text(320, 464, "6 arms x 60 = 360. Turn one arm round the middle.", size=22, bold=True)]
    write("logo-symmetry.svg", svg("A snowflake has six arms that look the same. Turning the arm 60 degrees six times fills the whole snowflake, because 6 times 60 is 360. Every arm goes out from the middle and comes back to the middle", parts))

    # 14. Snowflake arm
    parts = [text(320, 36, "One arm with twigs", size=28, bold=True), paper(20, 56, 250, 410)]
    t = Tt(145, 440, 0, 3.4, BLUE[1], 4)
    def twig(tt, n):
        tt.lt(45).fd(n).bk(n).rt(90).fd(n).bk(n).lt(45)
    t.fd(35); twig(t, 25); t.fd(35); twig(t, 20); t.fd(25)
    parts += t.svg() + [turtle(145, 440, 0, s=1.1)]
    steps = [("FD 35", "go out"), ("TWIG 25", "two twigs"), ("FD 35", "go out"), ("TWIG 20", "two smaller twigs"), ("FD 25", "go out"), ("BK 95", "come back!")]
    for k, (c_, d_) in enumerate(steps):
        y = 76 + k * 58
        col = RED if k == 5 else BLUE if "TWIG" in c_ else GREY
        parts += [box(290, y, 330, 48, col), text(306, y + 33, c_, size=24, bold=True, mono=True, fill=col[1], anchor="start"), text(604, y + 33, d_, size=20, anchor="end")]
    parts += [text(455, 448, "35 + 35 + 25 = 95, so BK 95", size=20, fill=LINE), text(455, 472, "comes back to the start.", size=20, fill=LINE)]
    write("logo-snowflake-arm.svg", svg("The ARM procedure goes forward 35, draws a pair of twigs of 25, goes forward 35, draws a pair of twigs of 20, goes forward 25, and goes back 95 to the middle. TWIG turns left 45, goes out and back, turns right 90, goes out and back, and turns left 45 so that it faces the same way", parts))

    # 15. Rosette
    def hexring(tt, size, n_, turn):
        for _ in range(n_):
            for _ in range(6):
                tt.fd(size).rt(60)
            tt.rt(turn)
    t1 = Tt(200, 294, 0, 1.0, "#2563eb", 3); hexring(t1, 60 * 1.15, 12, 30)
    t2 = Tt(200, 294, 0, 1.0, "#dc2626", 3); hexring(t2, 35 * 1.15, 12, 30)
    parts = [text(320, 36, "A rosette: a ring of the same shape", size=28, bold=True),
             *code_panel(20, 52, 600, 56, [[("ROSETTE ", C_KW), ("blue ", C_TEXT), ("60", C_NUM), ("   ROSETTE ", C_KW), ("red ", C_TEXT), ("35", C_NUM)]], size=26, pad=13),
             paper(20, 124, 360, 340), *t1.svg(), *t2.svg(), turtle(200, 294, 0, s=1.2),
             *label_box(396, 140, 224, 76, BLUE, "blue, 60", "12 big hexagons"), *label_box(396, 232, 224, 76, RED, "red, 35", "12 small hexagons"),
             text(508, 352, "12 turns of 30", size=22, bold=True), text(508, 384, "= 360", size=26, bold=True, fill=GREEN[1]), text(508, 426, "Colour is an input", size=20, fill=LINE)]
    write("logo-rosette.svg", svg("ROSETTE has two inputs, a colour and a size. ROSETTE blue 60 draws a ring of 12 big blue hexagons. ROSETTE red 35 draws a ring of 12 smaller red hexagons inside it. The two rings together make one pattern", parts))

    # 16. Rainbow bands
    cols = ["red", "orange", "yellow", "green", "blue", "purple"]
    t = Tt(0, 0, 0)
    parts = [text(320, 36, "A rainbow is half circles", size=28, bold=True), paper(20, 56, 600, 300)]
    for k, c_ in enumerate(cols):
        r = (150 - 12 * k) * 1.5
        ar = Tt(320, 330, 270, 1.0, PAL[c_], 14)
        ar.x, ar.y = 320 - r, 330
        ar.h = 0
        ar.x, ar.y = 320, 330
        pts = [pt(320, 330, r, -90 + 180 * i / 40) for i in range(41)]
        pts = [(320 + r * math.cos(math.pi - math.pi * i / 40), 330 - r * math.sin(math.pi * i / 40)) for i in range(41)]
        parts.append(f'<path d="M' + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + f'" fill="none" stroke="{PAL[c_]}" stroke-width="16" stroke-linecap="butt"/>')
    parts += [turtle(320 - 225, 330, 270, s=1.3), text(140, 350, "SETH 270: point left", size=20, bold=True, anchor="start", fill=RED[1]),
              text(320, 270, "ARC 180 150", size=22, bold=True, mono=True, fill=RED[1]),
              *code_panel(20, 372, 600, 100, [[("BAND ", C_KW), ("red ", C_TEXT), ("150", C_NUM), ("   BAND ", C_KW), ("orange ", C_TEXT), ("138", C_NUM)], [("BAND ", C_KW), ("yellow ", C_TEXT), ("126", C_NUM), ("  ...  ", C_COM), ("BAND ", C_KW), ("purple ", C_TEXT), ("90", C_NUM)]], size=22, pad=14)]
    write("logo-rainbow-bands.svg", svg("A rainbow. The turtle points left with SETH 270. ARC 180 150 draws a red half circle, then ARC 180 138 draws an orange one inside it, and so on down to purple at 90. The pen is 12 thick and the radius gets 12 smaller each time, so the bands touch", parts))

    # 17. Sun
    parts = [text(320, 36, "A sun: a circle and 12 rays", size=28, bold=True), paper(20, 56, 330, 410)]
    cx, cy = 185, 260
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="50" fill="#fde047" stroke="{PAL["gold"]}" stroke-width="5"/>')
    for k in range(12):
        x0, y0 = pt(cx, cy, 64, k * 30)
        x1, y1 = pt(cx, cy, 98, k * 30)
        parts.append(line(round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1), color=PAL["gold"], width=5))
    parts += [turtle(cx, cy, 0, s=1.2),
              *label_box(366, 70, 254, 76, AMBER, "ARC 360 30", "a whole circle"), *label_box(366, 160, 254, 76, BLUE, "FILL", "colours the inside"),
              text(493, 276, "Each ray:", size=22, bold=True), text(380, 312, "PU FD 38  move out", size=20, anchor="start", mono=True), text(380, 342, "PD FD 18  draw", size=20, anchor="start", mono=True),
              text(380, 372, "PU BK 56  come back", size=20, anchor="start", mono=True), text(380, 402, "RT 30     turn", size=20, anchor="start", mono=True), text(493, 446, "12 rays x 30 = 360", size=22, bold=True, fill=GREEN[1])]
    write("logo-sun.svg", svg("A sun. ARC 360 30 draws the circle round the turtle, and FILL colours it yellow. Then twelve rays are drawn with PU FD 38 PD FD 18 PU BK 56 RT 30, which moves out 38, draws a ray of 18, comes back to the middle and turns 30", parts))

    # 18. Scene layers
    parts = [text(320, 36, "Draw the back first", size=28, bold=True)]
    layers = [("1. Sky", "SETBG skyblue", BLUE, "back"), ("2. Grass", "FILL a green rectangle", GREEN, ""), ("3. Rainbow", "BAND red 150 ...", AMBER, ""), ("4. Sun", "SUN", RED, "front")]
    for k, (nm, cd, col, tag) in enumerate(layers):
        y = 62 + k * 92
        parts += [box(30 + k * 18, y, 560 - k * 18, 78, col), text(52 + k * 18, y + 48, nm, size=28, bold=True, fill=col[1], anchor="start"), text(572, y + 48, cd, size=22, mono=True, anchor="end")]
    parts += [text(320, 454, "Later layers are drawn on top of earlier ones.", size=24, bold=True)]
    write("logo-scene-layers.svg", svg("The scene is drawn in four layers, from the back to the front. First the sky colour with SETBG, then the grass, then the rainbow, and last the sun. Each layer is drawn on top of the one before", parts))

    # 19. Recursion spiral
    parts = [text(320, 36, "A procedure that uses itself", size=28, bold=True)]
    for k, (nm, size_) in enumerate([("SPIRAL 5", 5), ("SPIRAL 10", 10), ("SPIRAL 15", 15)]):
        x = 20 + k * 150
        parts += [box(x, 70, 130, 120, BLUE), text(x + 65, 104, nm, size=22, bold=True, mono=True, fill=BLUE[1]), text(x + 65, 138, f"FD {size_}", size=22, mono=True), text(x + 65, 168, "RT 90", size=22, mono=True)]
        parts.append(arrow(f"M{x + 132} 130H{x + 148}", color=BLUE[1], marker="b"))
    parts += [text(572, 138, "...", size=40, bold=True), box(430, 210, 190, 90, RED), text(525, 246, "SPIRAL 105", size=22, bold=True, mono=True, fill=RED[1]), text(525, 280, "STOP!", size=26, bold=True, fill=RED[1]),
              *code_panel(20, 216, 390, 138, [[("TO SPIRAL ", C_KW), (":size", C_TEXT)], [("  IF ", C_KW), (":size > ", C_TEXT), ("100 ", C_NUM), ("[STOP]", C_KW)], [("  FD ", C_KW), (":size RT ", C_TEXT), ("90", C_NUM)], [("  SPIRAL ", C_KW), (":size + ", C_TEXT), ("5", C_NUM)]], size=20, pad=10),
              text(320, 392, "1. Draw a line and turn.", size=22, anchor="middle"), text(320, 424, "2. Run SPIRAL again with a bigger number.", size=22), text(320, 456, "3. When the size is over 100, STOP.", size=22, bold=True, fill=RED[1])]
    write("logo-recursion-spiral.svg", svg("SPIRAL 5 draws a line of 5, turns, and then runs SPIRAL 10. That draws a line of 10, turns, and runs SPIRAL 15, and so on. When the size is bigger than 100, the IF line runs STOP and the chain of procedures ends", parts))

    # 20. Tree branch
    parts = [text(320, 36, "A tree is a branch with two trees", size=28, bold=True), paper(20, 56, 300, 410)]
    def tree(tt, size, minsize, ang, f, colf=None):
        if size < minsize:
            return
        if colf:
            tt.col, tt.w = colf(size)
        tt.fd(size).lt(ang)
        tree(tt, size * f, minsize, ang, f, colf)
        tt.rt(2 * ang)
        tree(tt, size * f, minsize, ang, f, colf)
        tt.lt(ang)
        tt.pu().bk(size).pd() if colf else tt.bk(size)
    t = Tt(170, 448, 0, 1.0, INK, 3)
    tree(t, 60 * 1.6, 10 * 1.6, 25, 0.7)
    parts += t.svg() + [text(470, 100, "TO TREE :size", size=22, bold=True, mono=True, fill=BLUE[1])]
    for k, (c_, d_, col) in enumerate([("FD :size", "go up", GREY), ("LT 25", "lean left", BLUE), ("TREE :size * 0.7", "small tree", GREEN), ("RT 50", "lean right", BLUE), ("TREE :size * 0.7", "small tree", GREEN), ("LT 25  BK :size", "face up, go down", GREY)]):
        y = 118 + k * 56
        parts += [box(336, y, 288, 46, col), text(348, y + 32, c_, size=20, bold=True, mono=True, fill=col[1], anchor="start")]
    parts += [text(480, 470, "Smaller trees use TREE too.", size=20, fill=LINE)]
    write("logo-tree-branch.svg", svg("One branch of TREE. The turtle goes forward by the size, turns left 25 and draws a smaller tree, turns right 50 and draws another smaller tree, turns left 25 to face the way it started, and goes back by the size. Each smaller tree is 0.7 times as long, and is drawn the same way", parts))

    # 21. Tree colours
    parts = [text(320, 36, "Brown trunk, green leaves", size=28, bold=True), paper(20, 56, 330, 410)]
    t = Tt(185, 452, 0, 1.0, INK, 3)
    def colf(sz):
        return (PAL["green"] if sz < 20 else PAL["brown"]), max(1, sz / 8 + 1)
    tree(t, 50 * 1.5, 8 * 1.5, 25, 0.75, lambda sz: ((PAL["green"] if sz < 20 * 1.5 else PAL["brown"]), max(1.5, sz / 1.5 / 8 + 1)))
    parts += t.svg()
    parts += [*label_box(366, 70, 254, 80, BROWN_BOX if False else AMBER, "size 20 or more", "brown and thick"), *label_box(366, 164, 254, 80, GREEN, "smaller than 20", "green and thin"),
              text(493, 290, "IFELSE :size < 20", size=20, mono=True, bold=True), text(493, 316, "[SETPC green]", size=20, mono=True), text(493, 342, "[SETPC brown]", size=20, mono=True),
              text(493, 392, "PU BK :size PD", size=20, mono=True, bold=True, fill=RED[1]), text(493, 420, "walks back down", size=20), text(493, 446, "without painting", size=20)]
    write("logo-tree-colours.svg", svg("The coloured tree. Branches of size 20 or more are brown and thick. Smaller branches are green and thin. IFELSE picks the colour, SETPENSIZE :size / 8 + 1 picks the thickness, and PU BK :size PD walks back down without painting over the branch", parts))

    # 22. Gallery
    parts = [text(320, 36, "The Art Gallery", size=28, bold=True), '<rect x="20" y="56" width="600" height="360" rx="8" fill="#e2e8f0"/>']
    frames = [(40, 76, "Star wheel"), (240, 76, "Flower"), (440, 76, "Spiral"), (40, 76 + 0, "")]
    spots = [(50, 76), (240, 76), (430, 76)]
    names = ["Star wheel", "Flower", "Spiral"]
    for k, (x, y) in enumerate(spots):
        parts += [f'<rect x="{x}" y="{y}" width="170" height="200" rx="4" fill="#ffffff" stroke="#92400e" stroke-width="8"/>', text(x + 85, y + 232, names[k], size=22, bold=True)]
    t = Tt(135, 176, 0, 0.8, "#ca8a04", 2)
    for _ in range(12):
        for _ in range(5):
            t.fd(60).rt(144)
        t.rt(30)
    parts.append('<rect x="54" y="80" width="162" height="192" fill="#0f172a"/>')
    parts += t.svg()
    t = Tt(325, 176, 0, 1.0, PAL["red"], 2)
    for _ in range(8):
        petal_t(t, 0.8)
        t.rt(45)
    parts += t.svg()
    t = Tt(515, 176, 0, 1.0, PAL["purple"], 2)
    sz = 1.0
    for _ in range(120):
        t.fd(sz * 0.9).rt(10)
        sz += 0.1
    parts += t.svg()
    parts += [box(150, 330, 340, 70, AMBER), text(320, 360, "Your picture goes here!", size=24, bold=True, fill=AMBER[1]), text(320, 388, "REPEAT, an input, 2+ colours", size=20),
              text(320, 450, "Press Save picture to keep it.", size=22, bold=True)]
    write("logo-gallery.svg", svg("The Art Gallery project: three framed pictures on a wall, a star wheel, a flower and a spiral, and a space for your picture. Your picture goes in the gallery too. It needs REPEAT, a procedure with an input, and at least two colours", parts))


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


if __name__ == "__main__":
    import sys
    for fn in (section_1, section_2, section_3, section_4, section_5, section_6, section_7, section_8):
        if len(sys.argv) < 2 or fn.__name__ == sys.argv[1]:
            fn()
