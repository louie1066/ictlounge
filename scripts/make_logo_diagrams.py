"""Draws the SVG diagrams for the Logo Course "Draw with Logo" into images/logo-course/.

Run:  python3 scripts/make_logo_diagrams.py
Same look as the HTML and Python Course diagrams: white background, Arial text, thick lines, 640 wide, text 20px or larger.
The turtle is drawn the same way as in the course editor (js/logo-course.js): a green turtle with a pen dot in its shell.
Every diagram gets a <title> for screen readers; the lesson JSON carries the longer alt text.
Add the diagrams for each new section as a new function, and call it at the bottom.
"""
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
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial, Helvetica, sans-serif">\n'
            f'  <title>{escape(title)}</title>\n'
            '  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{LINE}"/></marker>'
            '<marker id="r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{RED[1]}"/></marker>'
            '<marker id="g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M0 0L10 5L0 10z" fill="{GREEN[1]}"/></marker></defs>\n'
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


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


if __name__ == "__main__":
    section_1()
