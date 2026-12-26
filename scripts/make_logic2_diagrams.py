"""Draws the SVG diagrams for Logic Gates Advanced into images/logic-course-2/. Run: python3 scripts/make_logic2_diagrams.py
The helpers and the look come from make_logic_diagrams.py (Logic Gates Basic). The alt text is ALT2 in make_logic2_section1.py.
Add a function for each new section. New file names only (browser cache)."""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_logic_diagrams as D   # noqa: E402
from make_logic_diagrams import AMBER, BLUE, GREEN, GREY, INK, LINE, ON, PURPLE, RED, WHITE, arrow, bit, box, circuit, gate, head, lamp, split_circuit, switch, table_stages, text, tt, wire   # noqa: E402,F401
from make_logic2_section5 import ALT2   # noqa: E402   (the list of Section 1, with the lines of Sections 2 to 5 added)

OUT2 = Path(__file__).resolve().parent.parent / "images" / "logic-course-2"
D.ALT.update(ALT2)


def write(name, key, parts):
    D.write(name, ALT2[key], parts, folder=OUT2)


def mono(x, y, t, size=26, **more):
    return text(x, y, t, size=size, bold=True, mono=True, **more)


def ring(x, y, r=22):
    """A red ring around the part of a symbol to look at."""
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="none" stroke="{RED[1]}" stroke-width="4" stroke-dasharray="7 5"/>'


def car(x, y, colour):
    """A car from above, 70 x 112, with its top left corner at x, y."""
    return D.car_top(x, y, colour)


def bus(x, y, front_open):
    """A bus from the side, 270 x 130. The front door is on the right."""
    def door(dx, is_open):
        leaf = f'<rect x="{x + dx}" y="{y + 34}" width="40" height="80" rx="3" fill="{"#1e293b" if is_open else "#7dd3fc"}" stroke="{INK}" stroke-width="3"/>'
        return leaf + (f'<path d="M{x + dx + 3} {y + 62}h34M{x + dx + 28} {y + 62}v34" stroke="#facc15" stroke-width="3"/><path d="M{x + dx} {y + 114}h40v10h-40z" fill="#facc15" stroke="{INK}" stroke-width="2"/>' if is_open else f'<path d="M{x + dx + 20} {y + 34}v80" stroke="{INK}" stroke-width="3"/><path d="M{x + dx + 5} {y + 60}l9 -18M{x + dx + 26} {y + 60}l9 -18" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round" opacity=".8"/>')
    windows = "".join(f'<rect x="{x + dx}" y="{y + 26}" width="35" height="36" rx="5" fill="#bae6fd" stroke="{INK}" stroke-width="2.5"/><path d="M{x + dx + 7} {y + 54}l10 -20" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".8"/>' for dx in (72, 114, 156))
    wheel = lambda a: f'<circle cx="{x + a}" cy="{y + 118}" r="19" fill="#1e293b" stroke="#0f172a" stroke-width="3"/><circle cx="{x + a}" cy="{y + 118}" r="9" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/><circle cx="{x + a}" cy="{y + 118}" r="3" fill="#475569"/>'
    return [f'<ellipse cx="{x + 135}" cy="{y + 137}" rx="132" ry="6" fill="#0f172a" opacity=".18"/><rect x="{x}" y="{y}" width="270" height="118" rx="16" fill="#ef4444" stroke="{INK}" stroke-width="3.5"/><path d="M{x + 12} {y + 11}H{x + 258}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity=".45"/><path d="M{x + 64} {y + 80}H{x + 204}" stroke="#fef3c7" stroke-width="7"/>', windows, door(20, False), door(208, front_open),
            f'<path d="M{x + 254} {y + 84}h14v12h-14a6 6 0 0 1 0 -12z" fill="#fde047" stroke="{INK}" stroke-width="2"/><path d="M{x + 2} {y + 84}h8v14h-8z" fill="#7f1d1d"/>', wheel(90), wheel(180)]


def cup(x, y, liquid, on=True):
    return (f'<path d="M{x} {y}h70v34q0 26 -35 26t-35 -26z" fill="#ffffff" stroke="{INK}" stroke-width="3"/><path d="M{x + 70} {y + 8}q22 0 18 18t-22 12" fill="none" stroke="{INK}" stroke-width="4"/>'
            f'<ellipse cx="{x + 35}" cy="{y}" rx="35" ry="9" fill="{liquid}" stroke="{INK}" stroke-width="3"/>' + (f'<path d="M{x + 24} {y - 16}q-7 -9 0 -18M{x + 46} {y - 16}q-7 -9 0 -18" fill="none" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>' if on else ""))


def symbol_page(name, key, title, kind, back, front, tip, foot):
    """One big symbol with labels: back, front and tip are label lines. The tip label is red when the gate has a small circle."""
    s = 4.0
    g, ox, ys = gate(kind, 150, 226, s, sw=5, name=False)
    left = 150 + 2 * s
    tip_x = left + ({"NAND": 60, "NOR": 60, "XOR": 66}[kind]) * s
    circle = kind != "XOR"
    parts = [head(title), *g, text(120, ys[0] + 13, "A", size=38, bold=True), text(120, ys[1] + 13, "B", size=38, bold=True), text(ox + 28, 239, "X", size=38, bold=True)]
    parts += [text(150, 90 + k * 27, t, size=23, bold=True, fill=BLUE[1]) for k, t in enumerate(back)] + [arrow(f"M160 {98 + 27 * (len(back) - 1)}L{left + 14 * s - 4:.0f} 152", color=BLUE[1], width=3)]
    parts += [text(424, 90 + k * 27, t, size=23, bold=True, fill=GREEN[1]) for k, t in enumerate(front)] + [arrow(f"M400 {98 + 27 * (len(front) - 1)}L{left + 46 * s:.0f} 160", color=GREEN[1], width=3)]
    colour = RED[1] if circle else PURPLE[1]
    parts += [text(478, 336 + k * 28, t, size=22, bold=True, fill=colour) for k, t in enumerate(tip)] + [arrow(f"M462 312L{tip_x + 8:.0f} {250 if circle else 240}", color=colour, width=3)]
    if circle:
        parts.append(ring(tip_x, 226, 25))
    parts += [box(40, 394, 560, 66, PURPLE), text(320, 436, foot, size=27, bold=True)]
    write(name, key, parts)


def section_1():
    # 1. Invert
    parts = [head("To invert is to change to the opposite")]
    for y, v in ((64, 0), (226, 1)):
        g, ox, _ = gate("NOT", 200, y + 72, 3.0, sw=4)
        parts += [box(20, y, 600, 146, GREY), bit(90, y + 72, v, 34), wire(f"M126 {y + 72}H206", v), *g, wire(f"M{ox - 6:.0f} {y + 72}H510", 1 - v), bit(550, y + 72, 1 - v, 34)]
    write("invert-a-signal", "invert", parts + [box(120, 392, 400, 66, PURPLE), text(320, 434, "0 becomes 1, and 1 becomes 0", size=25, bold=True)])

    # 2. The small circle
    parts = [head("The small circle inverts the output")]
    for x, kind, a, b in ((20, "NOT", "A triangle", "and a circle"), (330, "NAND", "The AND shape", "and a circle")):
        s = 2.4
        g, ox, _ = gate(kind, x + 50, 214, s, sw=4, name=False)
        tip = x + 50 + 2 * s + {"NOT": 56, "NAND": 60}[kind] * s
        parts += [box(x, 66, 290, 300, WHITE), text(x + 145, 104, a, size=24, bold=True), text(x + 145, 134, b, size=24, bold=True, fill=RED[1]), *g, ring(tip, 214, 20), arrow(f"M{tip:.0f} 300V242", color=RED[1], width=4),
                  text(x + 145, 336, "opposite of A" if kind == "NOT" else "AND, then NOT", size=24, bold=True, fill=PURPLE[1])]
    write("small-circle", "circle", parts + [box(60, 386, 520, 72, RED), text(320, 431, "Small circle = the output is inverted", size=26, bold=True)])

    # 2b. Two gates: the parts, circuit to expression, expression to circuit (asked for by Mark, 24 Dec 2026)
    D.expression_parts("expression-parts-not-and", "parts-two", "An expression with two gates", [("X", AMBER, ["Output"], "up"), ("=", GREY, ["\u201cis\u201d"], "down"), ("NOT", BLUE, ["Second gate"], "up"), ("(A AND B)", PURPLE, ["First gate"], "down")],
                       [("1. Brackets first: P = A AND B", PURPLE), ("2. Then invert P: X = NOT P", BLUE)], 48, folder=OUT2)
    drawing, right, where = circuit("NOT (A AND B)", 70, 126, 2.1, gap=58, sw=4, size=32, name=False)
    number = lambda x, y, n, col: [f'<circle cx="{x}" cy="{y}" r="17" fill="{col[1]}"/>', text(x, y + 8, n, size=22, bold=True, fill="#ffffff")]
    parts = [head("From circuit to expression"), box(16, 58, 608, 190, WHITE), *drawing]
    for part, n, col, back in (("A AND B", 1, PURPLE, 68), ("NOT (A AND B)", 2, BLUE, 64)):
        parts += number(round(where[part][0] - back), 84, n, col)
    for k, (say, expr, col) in enumerate((("Write gate 1", "A AND B", PURPLE), ("Put it in brackets", "(A AND B)", PURPLE), ("Write gate 2 in front", "NOT (A AND B)", BLUE))):
        y = 262 + k * 68
        parts += [box(16, y, 608, 60, col), text(36, y + 38, f"{k + 1}. {say}", size=23, bold=True, anchor="start"), mono(604, y + 38, expr, 25, anchor="end")]
    write("circuit-to-expression", "to-expression", parts)
    line = lambda d: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/>'
    parts = [head("Build X = A AND (NOT B)")]
    for k, (title, more, col) in enumerate((("1. Brackets first", "NOT gate, joined to B", PURPLE), ("2. The last gate", "AND gate, joined to both", BLUE), ("3. The output", "Join AND to X", GREEN))):
        y = 58 + k * 137
        first, ox, _ = gate("NOT", 330, y + 92, 1.25, sw=3.5)
        last, ax, ys = gate("AND", 465, y + 80, 1.25, sw=3.5)
        parts += [box(16, y, 608, 128, col), text(34, y + 56, title, size=24, bold=True, anchor="start"), text(34, y + 88, more, size=21, anchor="start"), text(300, y + 100, "B", size=26, bold=True), line(f"M314 {y + 92}H334"), *first]
        parts += [text(300, y + 48, "A", size=26, bold=True)]
        if k:
            parts += [line(f"M314 {y + 40}H440V{ys[0]:.0f}H470"), line(f"M{ox - 4:.0f} {y + 92}H440V{ys[1]:.0f}H470"), *last]
        if k == 2:
            parts += [line(f"M{ax - 4:.0f} {y + 80}H584"), text(604, y + 89, "X", size=26, bold=True)]
    write("expression-to-circuit", "to-circuit", parts)

    # 3. The car park
    parts = [head("The sign is on unless both spaces are full")]
    for x, b, col in ((20, 0, GREEN), (330, 1, GREY)):
        out = 1 - b
        parts += [box(x, 62, 290, 398, col), f'<rect x="{x + 45}" y="78" width="200" height="52" rx="8" fill="{ON if out else "#475569"}" stroke="{INK}" stroke-width="3.5"/>', text(x + 145, 115, "SPACE", size=31, bold=True, fill="#ffffff" if out else "#94a3b8"),
                  f'<rect x="{x + 30}" y="146" width="230" height="142" fill="#64748b"/><path d="M{x + 34} 288V150M{x + 145} 288V150M{x + 256} 288V150" stroke="#ffffff" stroke-width="6"/>', car(x + 54, 164, "#60a5fa"), car(x + 166, 164, "#f97316") if b else ""]
        for k, (label, v) in enumerate((("Car in space A?", 1), ("Car in space B?", b), ("Sign on?  X", out))):
            parts += [text(x + 226, 332 + k * 46, label, size=22, bold=k == 2, anchor="end"), bit(x + 256, 324 + k * 46, v, 18)]
    write("nand-car-park", "car-park", parts)

    # 4, 8 and 12. The three new symbols
    symbol_page("nand-symbol", "nand-symbol", "The NAND symbol", "NAND", ["Flat back,", "like AND"], ["Round front,", "like AND"], ["Small circle:", "inverts"], "NAND = AND, then NOT")
    symbol_page("nor-symbol", "nor-symbol", "The NOR symbol", "NOR", ["Curved back,", "like OR"], ["Pointed front,", "like OR"], ["Small circle:", "inverts"], "NOR = OR, then NOT")
    symbol_page("xor-symbol", "xor-symbol", "The XOR symbol", "XOR", ["Extra line", "at the back"], ["Pointed front,", "like OR"], ["No circle:", "not inverted"], "XOR = are the inputs different?")

    # 5, 9 and 13. The parts of each expression
    for kind, foot in (("NAND", "X is 0 only when A and B are both 1."), ("NOR", "X is 1 only when A and B are both 0."), ("XOR", "X is 1 only when A and B are different.")):
        D.expression_parts(f"expression-parts-{kind.lower()}", f"parts-{kind.lower()}", "The gate goes between two inputs", [("X", AMBER, ["Output"], "up"), ("=", GREY, ["\u201cis\u201d"], "down"), ("A", BLUE, ["Input 1"], "up"), (kind, PURPLE, ["Gate"], "down"), ("B", BLUE, ["Input 2"], "up")],
                           [(foot, GREEN)], 58, folder=OUT2)

    # 6, 10 and 14. The truth tables, step by step
    note = lambda y, *lines: [text(320, y + k * 29, t, size=22, bold=k == 0, fill=PURPLE[1] if k == 0 else INK) for k, t in enumerate(lines)]
    for kind, first, one in (("NAND", "AND", "A AND B"), ("NOR", "OR", "A OR B")):
        p, low = table_stages("", "", f"X = A {kind} B, step by step", f"NOT ({one})", [one], rows_first="head")
        write(f"write-a-table-{kind.lower()}", f"write-{kind.lower()}", p + note(low + 36, "Yellow boxes show what you write in each step.", f"3. P is a helper. It is {one}.", "4. X is the opposite of P."))
    p, low = table_stages("", "", "X = A XOR B, step by step", "A XOR B", rows_first="head")
    write("write-a-table-xor", "write-xor", p + note(min(low + 44, 390), "Yellow boxes show what you write in each step.", "3. Are A and B different?", "Yes: write 1. No: write 0."))

    # 7. The bus
    parts = [head("One open door is enough to stop the bus")]
    for y, f, col in ((60, 0, GREEN), (264, 1, GREY)):
        parts += [box(16, y, 608, 194, col), *bus(34, y + 26, f)]
        for k, (label, v) in enumerate((("Front door open?  F", f), ("Back door open?  B", 0), ("Can it leave?  X", 1 - f))):
            parts += [text(560, y + 54 + k * 52, label, size=22, bold=k == 2, anchor="end"), bit(592, y + 46 + k * 52, v, 19)]
    write("nor-bus", "bus", parts)

    # 11. Four gates or one
    four, right, *_ = split_circuit("(A OR B) AND (NOT (A AND B))", 40, 108, 1.1, room=430, sw=3.2, size=27)
    one, ox, ys = gate("XOR", 90, 396, 1.9, sw=3.5)
    parts = [head("Four gates, or only one"), box(16, 60, 608, 220, GREY), text(36, 94, "Logic Gates Basic: four gates", size=23, bold=True, anchor="start"), *four,
             box(16, 296, 430, 160, GREEN), text(36, 330, "Now: one XOR gate", size=23, bold=True, anchor="start"), *one, text(72, ys[0] + 9, "A", size=26, bold=True), text(72, ys[1] + 9, "B", size=26, bold=True), text(ox + 20, 405, "X", size=26, bold=True),
             box(462, 296, 162, 160, PURPLE), text(543, 334, "Both give", size=22, bold=True), text(543, 378, "0, 1, 1, 0", size=27, bold=True), text(543, 420, "in column X", size=22)]
    write("four-gates-or-one", "one-gate", parts)

    # 15. Drinks
    sugar = lambda x, y: "".join(f'<rect x="{x + dx}" y="{y + dy}" width="28" height="28" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="3"/>' for dx, dy in ((0, 32), (32, 32), (16, 2)))
    jug = lambda x, y: f'<path d="M{x} {y}h48l6 60h-60zM{x + 48} {y + 10}q24 4 6 36" fill="#93c5fd" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"/><ellipse cx="{x + 24}" cy="{y + 2}" rx="22" ry="6" fill="#ffffff" stroke="{INK}" stroke-width="2.5"/>'
    write("tea-or-coffee", "drinks", [
        head("Two kinds of \u201cor\u201d"),
        box(16, 60, 298, 400, GREEN), text(165, 100, "Milk or sugar?", size=27, bold=True), jug(66, 146), sugar(188, 144), text(165, 262, "Milk only: yes", size=23), text(165, 294, "Sugar only: yes", size=23), text(165, 326, "Both: yes", size=25, bold=True, fill=GREEN[1]),
        box(36, 356, 258, 84, WHITE), text(165, 392, "This is OR", size=27, bold=True, fill=GREEN[1]), text(165, 424, "one, or both", size=22),
        box(326, 60, 298, 400, PURPLE), text(475, 100, "Tea or coffee?", size=27, bold=True), cup(362, 158, "#d97706"), cup(494, 158, "#451a03"), text(475, 262, "Tea only: yes", size=23), text(475, 294, "Coffee only: yes", size=23), text(475, 326, "Both: no", size=25, bold=True, fill=RED[1]),
        box(346, 356, 258, 84, WHITE), text(475, 392, "This is XOR", size=27, bold=True, fill=PURPLE[1]), text(475, 424, "one, but not both", size=22)])

    # 16. OR and XOR tables
    parts = [head("OR and XOR: one row is different")]
    for x, k, rule in ((40, "OR", "one, or both"), (350, "XOR", "one, but not both")):
        parts += [mono(x + 125, 98, f"A {k} B", 28), text(x + 125, 128, rule, size=21, fill=LINE), *tt(f"A {k} B", x + 5, 146, cw=80, rh=50, size=27, marks=(3,))]
    write("or-and-xor-tables", "or-xor", parts + [box(90, 414, 40, 32, ("#fef3c7", LINE), rx=4, sw=2), text(146, 438, "Only row 11 is different.", size=24, bold=True, anchor="start")])

    # 17. Six symbols
    parts = [head("Six gates, six symbols")]
    for k, (kind, a, b, col) in enumerate((("AND", "Flat back", "No circle", BLUE), ("NAND", "Flat back", "Small circle", BLUE), ("OR", "Curved back", "No circle", GREEN), ("NOR", "Curved back", "Small circle", GREEN), ("XOR", "Curved back", "Extra line", PURPLE), ("NOT", "Triangle", "Small circle", AMBER))):
        x, y = 16 + k % 2 * 308, 60 + k // 2 * 136
        g, _, _ = gate(kind, x + 8, y + 62, 1.75, name=False, sw=3.5)
        parts += [box(x, y, 300, 126, col), *g, text(x + 218, y + 40, kind, size=28, bold=True, fill=col[1]), text(x + 218, y + 73, a, size=21), text(x + 218, y + 101, b, size=21, bold=True, fill=RED[1] if "Small" in b else INK)]
    write("six-gate-symbols", "six", parts)

    # 18. Name a symbol in two steps
    parts = [head("Name a symbol in two steps"), box(16, 58, 196, 40, GREY, rx=8), text(114, 86, "1. The back", size=22, bold=True), box(226, 58, 398, 40, GREY, rx=8), text(425, 86, "2. The output", size=22, bold=True)]
    for k, (label, col, plain, circle) in enumerate((("Flat", BLUE, "AND", "NAND"), ("Curved", GREEN, "OR", "NOR"), ("Extra line", PURPLE, "XOR", ""), ("Triangle", AMBER, "", "NOT"))):
        y = 108 + k * 90
        parts += [box(16, y, 196, 80, col), text(114, y + 49, label, size=26, bold=True, fill=col[1])]
        for x, kind, words in ((226, plain, "no circle"), (430, circle, "small circle")):
            if kind:
                g, _, _ = gate(kind, x + 4, y + 40, 1.0, name=False, sw=3)
                parts += [box(x, y, 194, 80, col if kind != "NOT" else AMBER, sw=2), *g, text(x + 137, y + 37, kind, size=25, bold=True), text(x + 137, y + 63, words, size=18)]
    write("name-a-symbol", "name-steps", parts)

    # 19. The six boxes, with Glitch on top
    art = (D.OUT / "glitch-loose.svg").read_text(encoding="utf-8")
    art = art[art.index("</title>") + 8:art.rindex("</svg>")]
    parts = [head("What is in the six boxes?"), f'<g transform="translate(270 58) scale(1.05)">{art}</g>']
    for k in range(6):
        x, y = 40 + k % 3 * 196, 156 + k // 3 * 156
        parts += [f'<rect x="{x}" y="{y}" width="168" height="126" rx="10" fill="#475569" stroke="{INK}" stroke-width="3.5"/>', text(x + 84, y + 60, "?", size=52, bold=True, fill="#fde047"), text(x + 24, y + 32, k + 1, size=24, bold=True, fill="#ffffff"), *lamp(x + 142, y + 28, 0, 12)]
        for j in range(1 if k == 0 else 2):
            sx = x + (63 if k == 0 else 34 + j * 58)
            parts += [f'<rect x="{sx}" y="{y + 82}" width="42" height="30" rx="5" fill="#f8fafc" stroke="{INK}" stroke-width="2.5"/>', text(sx + 21, y + 105, "AB"[j], size=22, bold=True)]
    write("six-hidden-gates", "boxes", parts)


def stripes(x, y, striped, s=1.0):
    """A sock, 48 x 74 at size 1, with its top left corner at x, y."""
    lines = '<path d="M2 11h22M2 22h22M2 33h22M7 46l21 -8M15 59l22 -10" stroke="#dc2626" stroke-width="5"/>' if striped else ""
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0h26v34l20 14q6 14 -8 16h-18q-20 -6 -20 -22z" fill="{"#fef3c7" if striped else "#60a5fa"}" stroke="{INK}" stroke-width="{2.6 / s:.1f}" stroke-linejoin="round"/>{lines}</g>'


def glitch_art():
    art = (D.OUT / "glitch-loose.svg").read_text(encoding="utf-8")
    return art[art.index("</title>") + 8:art.rindex("</svg>")]


def parts_page(n, short, expr, first, second):
    """The parts of an expression with two gates. first: the gate in the brackets. second: the name of the last gate."""
    inner = f"({first})"
    words = expr.split(inner)
    before, after = words[0].strip(), words[1].strip()
    label = [("X", AMBER, ["Output"], "up"), ("=", None, [], "")]
    label += [(w, BLUE, ["Last gate"] if w == second else ["Input"], "down" if w == second else "up") for w in before.split()] + [(inner, PURPLE, ["First gate"], "up")] + [(w, BLUE, ["Last gate"] if w == second else ["Input"], "down" if w == second else "up") for w in after.split()]
    last = expr.replace(inner, "P")
    size = 48 if len(expr) < 15 else 41 if len(expr) < 17 else 38
    D.expression_parts(f"pairs-parts-{short}", f"s2-parts-{n}", "Brackets first, last gate last", label, [(f"1. Brackets first: P = {first}", PURPLE), (f"2. Last gate: X = {last}", BLUE)], size, folder=OUT2)


def table_page(n, short, expr, first, last):
    p, low = table_stages("", "", f"X = {expr}, step by step", expr, [first])
    rows = 8 if low > 380 else 4
    lines = ["Yellow boxes show what you write in each step."] if rows == 4 else []
    lines += [f"P = {first}. Then X = {last}."]
    write(f"pairs-table-{short}", f"s2-table-{n}", p + [text(320, (low + 44 if rows == 4 else min(low + 28, 456)) + k * 32, t, size=23, bold=True, fill=PURPLE[1] if t.startswith("P") else INK) for k, t in enumerate(lines)])


def to_expression_page(n, short, expr, first, says):
    three = len(set(re.findall(r"\b[A-Z]\b", expr))) == 3
    opts = dict(gap=50, sw=4, size=30, name=False)
    s, row = (1.7, 46) if three else (2.0, None)
    inner = f"({first})" if first in expr and expr != first else first
    drawing, right, where = circuit(expr, 0, 0, s, row=row, **opts)
    x, y = round((640 - right) / 2), 158 - (46 if three else 0) - (0 if three else (34 * s / 2))
    drawing, right, where = circuit(expr, x, y, s, row=row, **opts)
    parts = [head("From circuit to expression"), box(16, 58, 608, 194, WHITE), *drawing]
    for part, k, col in ((first, 1, PURPLE), (expr, 2, BLUE)):
        gx, gy = where[part]
        cx, cy = round(gx - (49 if part.startswith("NOT") else 40 if " XOR " in part.replace(inner, "P") else 45) * s), round(gy)   # inside the gate, where its name would be
        parts += [f'<circle cx="{cx}" cy="{cy}" r="16" fill="{col[1]}"/>', text(cx, cy + 8, k, size=21, bold=True, fill="#ffffff")]
    for k, (say, e, col) in enumerate(says):
        yy = 264 + k * 68
        parts += [box(16, yy, 608, 60, col), text(36, yy + 38, f"{k + 1}. {say}", size=22, bold=True, anchor="start"), mono(604, yy + 38, e, 23, anchor="end")]
    write(f"pairs-to-expression-{short}", f"s2-expr-{n}", parts)


def to_circuit_page(n, short, expr, first, one, two, last):
    """The same circuit three times: the gate in the brackets, then the last gate, then X."""
    letters = re.findall(r"\b[A-Z]\b", expr)
    three = len(letters) == 3
    row, s = (32, 1.35) if three else (48, 1.35)
    parts = [head(f"Build X = {expr}")]
    line = lambda d: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    for k, (title, more, col) in enumerate((("1. Brackets first", one, PURPLE), ("2. The last gate", two, BLUE), ("3. The output", f"Join {last} to X", GREEN))):
        y = 58 + k * 137
        top = y + (32 if three else 41)
        opts = dict(row=row, gap=20, sw=3, size=24)
        draw, _, _ = circuit(expr if k else first, 306, top, s, ins=letters, out="X" if k == 2 else "", **opts)
        parts += [box(16, y, 608, 128, col), text(34, y + 56, title, size=24, bold=True, anchor="start"), *[text(34, y + 88 + j * 25, t, size=20, anchor="start") for j, t in enumerate(more.split("|"))], *draw]
        if not k:   # the letter that is not in the brackets waits for its gate
            parts += [text(306, top + letters.index(c) * row + 24 * .36, c, size=24, bold=True) for c in letters if not re.search(rf"\b{c}\b", first)]
    write(f"pairs-to-circuit-{short}", f"s2-circuit-{n}", parts)


def section_2():
    g1, g2, g3 = "Write gate 1", "Put it in brackets", "Write gate 2"
    for n, short, expr, first, second, last in ((1, "not-nand", "NOT (A NAND B)", "A NAND B", "NOT", "NOT P"), (2, "not-a-nand", "(NOT A) NAND B", "NOT A", "NAND", "P NAND B"), (3, "nand-xor", "(A NAND B) XOR C", "A NAND B", "XOR", "P XOR C"),
                                                (4, "nor-xor", "(A NOR B) XOR C", "A NOR B", "XOR", "P XOR C"), (5, "or-nand", "(A OR B) NAND C", "A OR B", "NAND", "P NAND C"), (6, "nand-nand", "A NAND (B NAND C)", "B NAND C", "NAND", "A NAND P"), (7, "not-xor", "NOT (A XOR B)", "A XOR B", "NOT", "NOT P")):
        parts_page(n, short, expr, first, second)
        if n < 7:
            table_page(n, short, expr, first, last)
            to_expression_page(n, short, expr, first, ((g1, first, PURPLE), (g2, f"({first})", PURPLE), (g3, expr, BLUE)))
    for n, short, expr, first, one, two, last in ((1, "not-nor", "NOT (A NOR B)", "A NOR B", "NOR gate, joined|to A and B", "NOT gate, joined|to the NOR gate", "NOT"), (2, "not-a-nor", "(NOT A) NOR B", "NOT A", "NOT gate,|joined to A", "NOR gate, joined|to NOT and B", "NOR"),
                                                  (3, "xor-nand", "(A XOR B) NAND C", "A XOR B", "XOR gate, joined|to A and B", "NAND gate, joined|to XOR and C", "NAND"), (4, "xor-nor", "(A XOR B) NOR C", "A XOR B", "XOR gate, joined|to A and B", "NOR gate, joined|to XOR and C", "NOR"),
                                                  (5, "and-nor", "(A AND B) NOR C", "A AND B", "AND gate, joined|to A and B", "NOR gate, joined|to AND and C", "NOR"), (6, "nand-nand", "(A NAND B) NAND C", "A NAND B", "NAND gate, joined|to A and B", "Another NAND gate,|joined to C too", "gate 2")):
        to_circuit_page(n, short, expr, first, one, two, last)

    # The FULL sign
    parts = [head("Add NOT, and SPACE becomes FULL")]
    for x, expr, sign, on, col in ((16, "A NAND B", "SPACE", 0, GREY), (326, "NOT (A NAND B)", "FULL", 1, GREEN)):
        parts += [box(x, 60, 298, 400, col), car(x + 66, 78, "#60a5fa"), car(x + 160, 78, "#f97316"), text(x + 149, 222, "Both spaces are full", size=22, bold=True)]
        draw, right, _ = circuit(expr, x + 14, 262, .95 if on else 1.2, row=34, gap=10 if on else 22, sw=3, size=23, name=False)
        parts += [*draw, f'<rect x="{x + 49}" y="342" width="200" height="52" rx="8" fill="{ON if on else "#475569"}" stroke="{INK}" stroke-width="3.5"/>', text(x + 149, 379, sign, size=31, bold=True, fill="#ffffff" if on else "#94a3b8"), text(x + 149, 436, f"The sign is {'on' if on else 'off'}: X = {on}", size=23, bold=True)]
    write("not-after-nand-sign", "full-sign", parts)

    # NOT after, NOT before
    parts = [head("The same gates in a different place")]
    for y, expr, label, col in ((58, "NOT (A NAND B)", "NOT after NAND", PURPLE), (262, "(NOT A) NAND B", "NOT before NAND", BLUE)):
        draw, _, _ = circuit(expr, 40, y + 92, 1.35, row=48, gap=26, sw=3.5, size=26)
        parts += [box(16, y, 608, 196, col), text(34, y + 36, label, size=24, bold=True, anchor="start", fill=col[1]), *draw, *tt(expr, 472, y + 14, cw=44, rh=33, size=20)]
    write("not-before-or-after", "not-places", parts)

    # The flip switch
    parts = [head("XOR can keep a signal or invert it")]
    for x, v, label, col in ((16, 0, "Switch = 0: keep", GREEN), (326, 1, "Switch = 1: invert", PURPLE)):
        parts += [box(x, 58, 298, 402, col), text(x + 149, 96, label, size=25, bold=True, fill=col[1])]
        for k, a in enumerate((0, 1)):
            y = 176 + k * 150
            g, ox, ys = gate("XOR", x + 78, y, 1.7, sw=3.5)
            parts += [bit(x + 50, ys[0] - 14, a, 20), wire(f"M{x + 70} {ys[0] - 14}H{x + 82}V{ys[0]}", a, 4), bit(x + 50, ys[1] + 14, v, 20), wire(f"M{x + 70} {ys[1] + 14}H{x + 82}V{ys[1]}", v, 4), *g, bit(ox + 20, y, a ^ v, 20), text(x + 149, y + 66, f"{a} {'stays' if not v else 'becomes'} {a ^ v}", size=23, bold=True)]
    write("xor-flip-switch", "flip", parts)

    # The ninja
    ninja = ('<g transform="translate(60 78)"><path d="M10 150V96q0 -22 26 -22t26 22v54z" fill="#1e293b" stroke="#0f172a" stroke-width="3"/><circle cx="36" cy="44" r="34" fill="#1e293b" stroke="#0f172a" stroke-width="3"/><path d="M8 38h56v16H8z" fill="#fcd9b6"/><circle cx="25" cy="46" r="4" fill="#0f172a"/><circle cx="47" cy="46" r="4" fill="#0f172a"/>'
             '<path d="M68 34l26 -12l-6 16l12 10z" fill="#dc2626"/><path d="M10 116h52" stroke="#dc2626" stroke-width="8"/><path d="M60 100L104 112" stroke="#1e293b" stroke-width="14" stroke-linecap="round"/></g>')
    biscuits = "".join(f'<circle cx="{x}" cy="{y}" r="19" fill="#d97706" stroke="{INK}" stroke-width="3"/><circle cx="{x - 6}" cy="{y - 4}" r="3" fill="#451a03"/><circle cx="{x + 6}" cy="{y + 2}" r="3" fill="#451a03"/><circle cx="{x - 1}" cy="{y + 9}" r="3" fill="#451a03"/>' for x, y in ((222, 196), (258, 196), (240, 170)))
    parts = [head("Is it safe to take a biscuit?"), box(16, 58, 608, 190, WHITE), ninja, f'<ellipse cx="240" cy="218" rx="58" ry="10" fill="#e2e8f0" stroke="{INK}" stroke-width="3"/>', biscuits]
    for k, (letter, name) in enumerate((("D", "the dog is there"), ("G", "the guard is there"), ("L", "the light is on"))):
        parts += [box(340, 74 + k * 54, 268, 46, GREY, sw=2), mono(364, 106 + k * 54, letter, 28), text(388, 105 + k * 54, f"= 1: {name}", size=21, anchor="start")]
    for k, (d, g, l, say) in enumerate(((0, 0, 1, "Nobody sees you"), (1, 0, 0, "Too dark to see"), (1, 0, 1, "The dog sees you!"))):
        y = 260 + k * 68
        x = 1 - ((d | g) & l)
        parts += [box(16, y, 608, 60, GREEN if x else RED), *[t for j, (n, v) in enumerate((("D", d), ("G", g), ("L", l))) for t in (text(46 + j * 74, y + 39, n, size=24, bold=True), bit(74 + j * 74, y + 30, v, 17))], text(256, y + 38, say, size=21, anchor="start"), text(568, y + 38, "Safe: X =" if x else "Not safe: X =", size=21, bold=True, anchor="end"), bit(594, y + 30, x, 17)]
    write("ninja-biscuits", "ninja", parts)

    # Two NAND gates: brackets matter
    parts = [head("NAND twice: the brackets matter")]
    for x, expr, work in ((24, "(A NAND B) NAND C", "A NAND B"), (334, "A NAND (B NAND C)", "B NAND C")):
        parts += [mono(x + 141, 84, expr, 24), *tt(expr, x + 1, 100, cw=56, rh=35, size=21, marks=(1, 3, 4, 6), work=[work])]
    write("nand-brackets-matter", "two-nands", parts + [box(70, 428, 36, 28, ("#fef3c7", LINE), rx=4, sw=2), text(118, 450, "These four rows are different in column X.", size=22, bold=True, anchor="start")])

    # The odd sock factory
    parts = [head("Do the socks match?")]
    for y, a, b, col in ((62, 1, 1, GREEN), (196, 0, 0, GREEN), (330, 1, 0, RED)):
        parts += [box(16, y, 390, 124, col), stripes(44, y + 26, a, 1.05), stripes(136, y + 26, b, 1.05), text(308, y + 50, "Match" if a == b else "No match", size=25, bold=True, fill=col[1]), text(290, y + 92, "X =", size=25, bold=True), bit(336, y + 83, int(a == b), 20)]
    parts += [box(422, 62, 202, 392, PURPLE), f'<g transform="translate(464 118) scale(1.25)">{glitch_art()}</g>', *[stripes(x, y, v, .8) for x, y, v in ((440, 316, 0), (492, 300, 1), (548, 318, 0), (462, 366, 1), (518, 362, 0), (568, 372, 1), (434, 390, 1), (490, 392, 0), (542, 394, 1))]]
    write("odd-sock-factory", "socks", parts)


def number(x, y, n, col, r=16):
    return [f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col[1]}"/>', text(round(x), round(y + r * .5), n, size=round(r * 1.3), bold=True, fill="#ffffff")]


def staged(expr, x, y, s, stage=3, numbers=False, tags=False, size=30, steps=None):
    """A circuit with three gates (gate 1 and gate 2, then the last gate), also when an input goes to two gates. The places come from the build board.
    stage 1: only gates 1 and 2. 2: the last gate too. 3: X too. numbers: 1, 2, 3 in the gates, not their names. tags: P and Q at their outputs.
    steps: {"NOT": 1, "AND": 2, "OR": 3} gives the stage of each kind of gate, for a circuit with more than three gates. X comes with the last gate.
    x, y: the letters' left edge and the height of the first letter. Returns (parts, right edge, {id: (x, y)} for each part)."""
    order = sorted(set(re.findall(r"\b[A-Z]\b", expr)))
    m = json.loads(subprocess.run(["node", str(Path(__file__).with_name("logic_layout.js")), json.dumps([expr, order, 0])], capture_output=True, text=True, check=True).stdout)
    X, Y = lambda v: x + (v - 46) * s, lambda v: y + (v - 38) * s
    gates = [p for p in m["parts"] if p["type"] not in ("in", "out")]
    level = {gates[-1]["id"]: 2, "X": 3}
    if steps:
        gates.sort(key=lambda p: (steps[p["type"]], p["y"]))
        level = {**{p["id"]: steps[p["type"]] for p in gates}, "X": 3}
    parts, where, right = [], {}, 0
    for w in m["wires"]:
        if level.get(w["to"], 1) <= stage:
            d = re.sub(r"([MHV])([\d.]+)(?: ([\d.]+))?", lambda k: f"M{X(float(k[2])):.1f} {Y(float(k[3])):.1f}" if k[1] == "M" else f"H{X(float(k[2])):.1f}" if k[1] == "H" else f"V{Y(float(k[2])):.1f}", w["d"])
            parts.append(f'<path d="{d}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linejoin="round"/>')
    parts += [f'<circle cx="{X(d["x"]):.1f}" cy="{Y(d["y"]):.1f}" r="7" fill="{INK}"/>' for d in m["dots"] if not steps or stage > 1]
    for p in m["parts"]:
        px, py = X(p["x"]), Y(p["y"])
        where[p["id"]] = (px, py)
        if p["type"] == "in":
            parts.append(text(round(X(39)), round(py + size * .36), p["id"], size=size, bold=True))
        elif p["type"] == "out":
            right = px + size * 1.1
            parts += [text(round(px + size * .6), round(py + size * .36), "X", size=size, bold=True)] if stage > 2 else []
        elif level.get(p["id"], 1) <= stage:
            k = gates.index(p)
            parts += gate(p["type"], px, py, 1.2 * s, name=not numbers, sw=3.5, lead=6)[0]
            if numbers:
                parts += number(px + {"NOT": 24, "XOR": 41, "OR": 34, "NOR": 32, "AND": 31, "NAND": 30}[p["type"]] * s, py, k + 1, BLUE if k == len(gates) - 1 else PURPLE, max(11, min(15, round(13 * s))) if p["type"] == "NOT" else 15)
            if tags and k < 2:
                parts.append(text(round(px + 79 * s), round(py - 12), "PQ"[k], size=28, bold=True, fill=PURPLE[1]))
    where["dots"] = [(X(d["x"]), Y(d["y"])) for d in m["dots"]]
    return parts, right, where


def three_pages(n, short, p, last, q):
    """The four diagrams of a circuit with three gates (p) last (q): the parts, the table column by column, to the expression, to the circuit."""
    expr, a, b = f"({p}) {last} ({q})", f"P = {p}", f"Q = {q}"
    D.expression_parts(f"threes-parts-{short}", f"s3-parts-{n}", "Two brackets and a last gate", [("X =", AMBER, ["Output"], "down"), (f"({p})", PURPLE, ["Gate 1", "column P"], "up"), (last, BLUE, ["Last gate"], "down"), (f"({q})", PURPLE, ["Gate 2", "column Q"], "up")],
                       [(f"First: {a} and {b}", PURPLE), (f"Last: X = P {last} Q", BLUE)], 38 if len(expr) < 23 else 37, folder=OUT2)

    parts = [head(f"X = {expr}")]
    cw, rh = 33, 34
    for k, (label, how) in enumerate((("Column P", p), ("Column Q", q), ("Column X", f"P {last} Q"))):
        x, y = 213 * k + 8, 146
        parts += [*number(x + 26, 80, k + 1, PURPLE, 17), text(x + 52, 89, label, size=24, bold=True, anchor="start", fill=PURPLE[1]), text(x + 99, 126, how, size=22, bold=True)]
        done = tt(expr, x, y, cw=cw, rh=rh, size=22, work=[p, q])
        for r in range(9):
            for c in range(6):
                cell, value = done[2 * (r * 6 + c)], done[2 * (r * 6 + c) + 1]
                if r and c >= 3:
                    cell = re.sub(r'fill="[^"]+"', f'fill="{"#fef3c7" if c == 3 + k else "#ffffff" if c > 3 + k else "#ede9fe"}"', cell, count=1)
                parts += [cell, value.split("<path")[0] if not r or c <= 3 + k else ""]
        parts.append(D.frame(x, y, 6 * cw, 9 * rh, rh))
    write(f"threes-table-{short}", f"s3-table-{n}", parts + [text(320, 473, "Yellow boxes show what you write in each step.", size=21, bold=True, fill=PURPLE[1])])

    s, drop = 1.06, 12 if p.startswith("NOT") else 0   # a gate in the top row needs more room above it
    _, right, _ = staged(expr, 0, 0, s)
    draw, _, _ = staged(expr, (640 - right) / 2, 82 + drop, s, numbers=True)
    parts = [head("From circuit to expression"), box(16, 56, 608, 218, WHITE), *draw]
    for k, (say, e, col) in enumerate((("Gate 1", f"({p})", PURPLE), ("Gate 2", f"({q})", PURPLE), ("Join", expr, BLUE))):
        y = 284 + k * 63
        parts += [box(16, y, 608, 57, col), *number(46, y + 29, k + 1, col, 15), text(72, y + 37, say if k < 2 else f"Gate 3, {last}", size=22, bold=True, anchor="start"), mono(608, y + 37, e, 22, anchor="end")]
    write(f"threes-to-expression-{short}", f"s3-expr-{n}", parts)

    parts = [head(f"Build X = {expr}")]
    for k, (title, lines, col) in enumerate((("1. Brackets first", [f"Gate 1: {p}", f"Gate 2: {q}"], PURPLE), ("2. The last gate", [f"Join gates 1 and 2", f"to {last}. Then join", f"{last} to X."], BLUE))):
        y = 56 + k * 208
        parts += [box(16, y, 608, 200, col), text(34, y + 44, title, size=24, bold=True, anchor="start"), *[text(34, y + 82 + j * 31, t, size=22, anchor="start") for j, t in enumerate(lines)], *staged(expr, 290, y + 26 + drop, .95, 1 if k == 0 else 3, size=27)[0]]
    write(f"threes-to-circuit-{short}", f"s3-circuit-{n}", parts)


def cross(x, y, good):
    c = GREEN[1] if good else RED[1]
    return f'<circle cx="{x}" cy="{y}" r="20" fill="{c}"/>' + (f'<path d="M{x - 9} {y}l7 8l12 -15" fill="none" stroke="#ffffff" stroke-width="5"/>' if good else f'<path d="M{x - 8} {y - 8}l16 16m0 -16l-16 16" stroke="#ffffff" stroke-width="5"/>')


def section_3a():
    """Section 3, lessons 1 to 4 (24 Dec 2026)."""
    for n, short, p, last, q in ((1, "nand-xor-not", "A NAND B", "XOR", "NOT C"), (2, "nor-xor-not", "A NOR B", "XOR", "NOT C"), (3, "xor-nand-not", "A XOR B", "NAND", "NOT C"), (4, "nor-nand-xor", "A NOR B", "NAND", "A XOR C")):
        three_pages(n, short, p, last, q)

    # 1. A column for each gate
    expr = "(A NAND B) XOR (NOT C)"
    draw, _, _ = staged(expr, 90, 86, 1.2, tags=True, size=32)
    parts = [head("Each gate gets a column"), box(16, 58, 608, 250, WHITE), *draw]
    cw = 92
    for k, (t, a, col) in enumerate((("A", "input", GREY), ("B", "input", GREY), ("C", "input", GREY), ("P", "NAND gate", PURPLE), ("Q", "NOT gate", PURPLE), ("X", "XOR gate", BLUE))):
        x = 44 + k * cw
        parts += [f'<rect x="{x}" y="326" width="{cw}" height="56" fill="{col[0]}" stroke="{LINE}" stroke-width="2.5"/>', text(x + cw / 2, 364, t, size=30, bold=True), text(x + cw / 2, 408, a, size=17 if k > 2 else 19, bold=k > 2, fill=INK if k < 3 else col[1])]
    write("threes-gate-columns", "gate-columns", parts + [text(320, 454, "First gates: P and Q. Last gate: X.", size=25, bold=True, fill=PURPLE[1])])

    # 2. Substitute
    parts = [head("Put P and Q in place of the brackets"), mono(320, 110, "X = (A NOR B) XOR (NOT C)", 34)]
    cw = 34 * .6
    left = 320 - 25 * cw / 2
    for a, b, letter, y in ((4, 13, "P", 0), (18, 25, "Q", 0)):
        x1, x2 = left + a * cw, left + b * cw
        mid = (x1 + x2) / 2
        parts += [f'<rect x="{x1 - 3:.0f}" y="76" width="{x2 - x1 + 6:.0f}" height="48" rx="8" fill="none" stroke="{PURPLE[1]}" stroke-width="4"/>', arrow(f"M{mid:.0f} 130V190", color=PURPLE[1], width=4), box(round(mid - 40), 198, 80, 66, PURPLE), text(round(mid), 243, letter, size=36, bold=True, fill=PURPLE[1])]
    mid = left + 15.5 * cw
    parts += [text(round(mid), 243, "XOR", size=32, bold=True, fill=BLUE[1]), box(110, 296, 420, 70, BLUE), mono(320, 342, "X = P XOR Q", 36), box(40, 388, 560, 72, GREEN), text(320, 420, "For column X, look at P and Q only.", size=24, bold=True), text(320, 448, "Do not look at A, B or C again.", size=22)]
    write("threes-substitute", "substitute", parts)

    # 3. As given, and not as given
    parts = [head("X = (A XOR B) NAND (NOT C)")]
    good, _, _ = staged("(A XOR B) NAND (NOT C)", 80, 82, .9, size=26)
    bad, _, _ = split_circuit("NOT ((A XOR B) AND (NOT C))", 48, 288, .9, sw=3.2, size=26)[:3]
    for y, col, label, more, ok_, d in ((56, GREEN, "As given", ["3 gate words,", "3 gates"], True, good), (264, RED, "Not as given", ["Same output,", "but 4 gates"], False, bad)):
        parts += [box(16, y, 608, 200, col), *d, cross(596, y + 28, ok_), text(530, y + 78, label, size=24, bold=True, fill=col[1]), *[text(530, y + 112 + k * 28, t, size=21) for k, t in enumerate(more)]]
    write("threes-as-given", "as-given", parts)

    # 4. A junction, and wires that only cross
    draw, _, where = staged("(A NOR B) NAND (A XOR C)", 70, 96, 1.2, size=32)
    jx, jy = where["dots"][0]
    parts = [head("One input, two gates"), box(16, 56, 608, 240, WHITE), *draw, ring(jx, jy, 17), text(548, 96, "Junction", size=25, bold=True, fill=RED[1]), text(548, 124, "A goes to", size=20), text(548, 148, "both gates", size=20)]
    line = lambda d: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="5"/>'
    for x, col, dot_, a, b in ((16, GREEN, True, "Dot: joined", "The signal goes both ways."), (326, GREY, False, "No dot: not joined", "The wires only cross.")):
        parts += [box(x, 310, 298, 150, col), line(f"M{x + 40} 360H{x + 258}"), line(f"M{x + 149} {360 if dot_ else 326}V400"), f'<circle cx="{x + 149}" cy="360" r="10" fill="{INK}"/>' if dot_ else "", text(x + 149, 425, a, size=23, bold=True, fill=col[1] if dot_ else INK), text(x + 149, 450, b, size=20)]
    write("threes-junction", "junction", parts)


def thief(x, y, s=1.0):
    """Glitch with a mask and a key, as in the live picture "safe". About 105 x 90 at s = 1."""
    key_ = lambda c, w: f'<circle cx="97" cy="40" r="6" fill="none" stroke="{c}" stroke-width="{w}"/><path d="M97 47V62M97 60h6M97 54h6" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M20 78Q14 40 28 34L30 20L38 30L46 14L54 30L64 20L64 34Q78 42 72 78Q66 84 60 79Q53 86 46 79Q39 86 32 79Q26 84 20 78Z" fill="#a855f7" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<rect x="26" y="42" width="40" height="12" fill="#1e293b"/><circle cx="37" cy="48" r="5.5" fill="#ffffff"/><circle cx="55" cy="48" r="5.5" fill="#ffffff"/><circle cx="39" cy="48" r="2" fill="{INK}"/><circle cx="57" cy="48" r="2" fill="{INK}"/><path d="M38 64q9 7 18 0" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
            f'<path d="M72 60L92 48" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M72 60L92 48" stroke="#a855f7" stroke-width="4" stroke-linecap="round"/>{key_(INK, 6)}{key_("#facc15", 3)}</g>')


def safe_key(x, y, turn, s=1.0):
    k = lambda c, w1, w2: f'<path d="M0 0V26" stroke="{c}" stroke-width="{w1}" stroke-linecap="round"/><circle cx="0" cy="37" r="11" fill="none" stroke="{c}" stroke-width="{w2}"/>'
    return f'<circle cx="{x}" cy="{y}" r="{17 * s}" fill="#e2e8f0" stroke="{INK}" stroke-width="3"/><g transform="translate({x} {y}) rotate({turn}) scale({s})">{k(INK, 11, 11)}{k("#facc15", 6, 5.5)}</g>'


def section_3b():
    """Section 3, lessons 5 to 8 (24 Dec 2026)."""
    for n, short, p, last, q in ((6, "not-or-and", "NOT F", "OR", "L AND T"), (7, "nor-or-not", "C NOR D", "OR", "NOT H"), (8, "xor-and-not", "A XOR B", "AND", "NOT S")):
        three_pages(n, short, p, last, q)

    # 5. The method: rows that give 1, one AND for each, OR
    line = lambda d, c=PURPLE[1]: arrow(d, color=c, width=4)
    parts = [head("From a truth table to an expression"), *tt("A XOR B", 24, 74, cw=54, rh=46, size=26, marks=(1, 2))]
    for y, row, e, d in ((66, "Row 0, 1", "(NOT A) AND B", "M192 189H214V112H240"), (196, "Row 1, 0", "A AND (NOT B)", "M192 235H240")):
        parts += [box(250, y, 374, 94, PURPLE), text(270, y + 34, row, size=22, bold=True, anchor="start", fill=PURPLE[1]), mono(437, y + 74, e, 30), line(d)]
    parts += [box(392, 163, 90, 30, BLUE), text(437, 186, "OR", size=24, bold=True, fill=BLUE[1]), box(16, 322, 608, 138, BLUE), text(320, 352, "Join the two rows with OR:", size=22, bold=True), mono(320, 394, "X = ((NOT A) AND B)", 32), mono(320, 438, "OR (A AND (NOT B))", 32)]
    write("threes-rows-to-expression", "s3-rows-5", parts)

    parts = [head("Three inputs: the same method"), *tt("(((NOT A) AND (NOT B)) AND C) OR ((A AND B) AND C)", 16, 62, cw=40, rh=39, size=24, marks=(1, 7))]
    for y, row, one, two, d in ((62, "Row 0, 0, 1", "((NOT A) AND (NOT B))", "AND C", "M176 160H214"), (268, "Row 1, 1, 1", "(A AND B)", "AND C", "M176 394H200V336H214")):
        parts += [box(222, y, 402, 140, PURPLE), text(242, y + 36, row, size=23, bold=True, anchor="start", fill=PURPLE[1]), mono(423, y + 80, one, 28), mono(423, y + 118, two, 28), line(d)]
    write("threes-rows-three-inputs", "s3-rows-three", parts + [box(368, 215, 110, 40, BLUE), text(423, 244, "OR", size=28, bold=True, fill=BLUE[1]), text(320, 455, "Yellow rows give 1. Write one expression for each.", size=22, bold=True)])

    # 5. The four diagrams of its main circuit, which has five gates
    P, Q = "(NOT A) AND B", "A AND (NOT B)"
    expr, steps = f"({P}) OR ({Q})", {"NOT": 1, "AND": 2, "OR": 3}
    D.expression_parts("threes-parts-rows", "s3-parts-5", "Two big brackets and a last gate", [("X =", AMBER, ["Output"], "down"), (f"({P})", PURPLE, ["Column P", "1 in row 0, 1"], "up"), ("OR", BLUE, ["Last gate"], "down"), (f"({Q})", PURPLE, ["Column Q", "1 in row 1, 0"], "up")],
                       [("Small brackets first: NOT A and NOT B", PURPLE), ("Last: X = P OR Q", BLUE)], 26, folder=OUT2)
    parts = [head("One column at a time"), mono(320, 78, f"X = {expr}", 25)]
    for k, (label, how) in enumerate((("Column P", P), ("Column Q", Q), ("Column X", "P OR Q"))):
        x, y = 213 * k + 7, 190
        parts += [*number(x + 26, 122, k + 1, PURPLE, 17), text(x + 52, 131, label, size=24, bold=True, anchor="start", fill=PURPLE[1]), text(x + 99, 170, how, size=22, bold=True)]
        done = tt(expr, x, y, cw=40, rh=46, size=26, work=[P, Q])
        for r in range(5):
            for c in range(5):
                cell, value = done[2 * (r * 5 + c)], done[2 * (r * 5 + c) + 1]
                if r and c >= 2:
                    cell = re.sub(r'fill="[^"]+"', f'fill="{"#fef3c7" if c == 2 + k else "#ffffff" if c > 2 + k else "#ede9fe"}"', cell, count=1)
                parts += [cell, value.split("<path")[0] if not r or c <= 2 + k else ""]
        parts.append(D.frame(x, y, 5 * 40, 5 * 46, 46))
    write("threes-table-rows", "s3-table-5", parts + [text(320, 458, "Yellow boxes show what you write in each step.", size=21, bold=True, fill=PURPLE[1])])

    s = 1.16
    _, right, _ = staged(expr, 0, 0, s, steps=steps)
    parts = [head("From circuit to expression"), box(16, 56, 608, 212, WHITE), *staged(expr, (640 - right) / 2, 92 - 36 * s, s, numbers=True, steps=steps)[0]]
    for k, (nums, lines, col) in enumerate((((1, 2), [("(NOT A) and (NOT B)", 23)], PURPLE), ((3, 4), [("((NOT A) AND B) and (A AND (NOT B))", 23)], PURPLE), ((5,), [(f"X = {expr}", 23)], BLUE))):
        y = 278 + k * 65
        parts += [box(16, y, 608, 58, col), *[t for j, n in enumerate(nums) for t in number(42 + j * 34, y + 29, n, col, 15)], *[mono(612, y + 37, t, z, anchor="end") for t, z in lines]]
    write("threes-to-expression-rows", "s3-expr-5", parts)

    parts = []
    for k, (title, lines, col) in enumerate((("1. Small brackets", ["Two NOT gates"], PURPLE), ("2. Big brackets", ["Two AND gates.", "A and B split."], PURPLE), ("3. The last gate", ["OR joins both", "AND gates."], BLUE))):
        y = 6 + k * 157
        parts += [box(8, y, 624, 151, col), text(24, y + 42, title, size=24, bold=True, anchor="start"), *[text(24, y + 78 + j * 30, t, size=22, anchor="start") for j, t in enumerate(lines)], *staged(expr, 262, y + 7 - 6 * .82, .82, k + 1, size=26, steps=steps)[0]]
    write("threes-to-circuit-rows", "s3-circuit-5", parts)

    # 6. From the story to the expression
    parts = [head("From a story to an expression"), box(16, 58, 608, 142, GREY), text(34, 90, "1. Letters", size=24, bold=True, anchor="start", fill=PURPLE[1])]
    for k, (letter, what) in enumerate((("F", "the filter is on"), ("L", "the lid is closed"), ("T", "the water is too warm"))):
        parts += [mono(40, 122 + k * 31, f"{letter} = 1", 24, anchor="start"), text(134, 122 + k * 31, what, size=23, anchor="start")]
    parts += [f'<rect x="438" y="84" width="160" height="96" rx="6" fill="#bae6fd" stroke="{INK}" stroke-width="4"/><path d="M432 84h172" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M440 178q40 -12 80 0t76 0v2h-156z" fill="#fde68a"/><path d="M462 176q-10 -20 2 -40q10 -20 0 -34" fill="none" stroke="#15803d" stroke-width="6" stroke-linecap="round"/>'
              f'<path d="M500 132l-20 -13v26z" fill="#f97316" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/><ellipse cx="520" cy="132" rx="25" ry="16" fill="#f97316" stroke="{INK}" stroke-width="2.5"/><circle cx="533" cy="128" r="3.5" fill="{INK}"/><circle cx="562" cy="118" r="5" fill="none" stroke="#ffffff" stroke-width="3"/><circle cx="572" cy="102" r="4" fill="none" stroke="#ffffff" stroke-width="3"/>',
              box(16, 210, 608, 152, PURPLE), text(34, 242, "2. Change each part", size=24, bold=True, anchor="start", fill=PURPLE[1]),
              text(34, 282, "The filter is not on", size=23, anchor="start"), line("M396 275H444"), mono(604, 283, "NOT F", 28, anchor="end"),
              text(34, 322, "The lid is closed", size=23, anchor="start"), text(34, 349, "and the water is too warm", size=23, anchor="start"), line("M396 332H444"), mono(604, 341, "L AND T", 28, anchor="end"),
              box(16, 372, 608, 96, BLUE), text(34, 404, "3. Join the parts. The story says \u201cor\u201d.", size=24, bold=True, anchor="start", fill=BLUE[1]), mono(320, 448, "X = (NOT F) OR (L AND T)", 32)]
    write("threes-story-to-expression", "story-letters", parts)

    # 7. Signal words
    parts = [head("Which gate do the words mean?")]
    for k, (words, kind, col) in enumerate((("both A and B", "AND", BLUE), ("A or B, or both", "OR", GREEN), ("not A", "NOT", AMBER), ("not both A and B", "NAND", BLUE), ("neither A nor B", "NOR", GREEN), ("only one of A and B", "XOR", PURPLE))):
        y = 58 + k * 69
        g = gate(kind, 392, y + 32, 1.15, name=False, sw=3)[0]
        parts += [box(16, y, 608, 63, col), text(36, y + 41, words, size=26, bold=True, anchor="start"), arrow(f"M318 {y + 32}H372", color=col[1], width=4), *g, text(606, y + 41, kind, size=27, bold=True, anchor="end", fill=col[1])]
    write("threes-signal-words", "signal-words", parts)

    # 8. The two-key safe
    parts = [head("The two-key safe"), f'<rect x="16" y="62" width="608" height="332" rx="10" fill="#e0f2fe"/><path d="M16 350H624V384a10 10 0 0 1 -10 10H26a10 10 0 0 1 -10 -10Z" fill="#64748b"/>',
             f'<circle cx="430" cy="100" r="36" fill="#ef4444" opacity=".25"/><circle cx="430" cy="100" r="19" fill="#ef4444" stroke="{INK}" stroke-width="3"/><rect x="408" y="112" width="44" height="16" rx="3" fill="{INK}"/><path d="M394 80l-12 -8M466 80l12 -8M388 104h-14M472 104h14" stroke="#b91c1c" stroke-width="5" stroke-linecap="round"/>',
             f'<rect x="276" y="128" width="308" height="226" rx="14" fill="#475569" stroke="{INK}" stroke-width="4"/><rect x="294" y="146" width="272" height="190" rx="8" fill="#cbd5e1" stroke="{INK}" stroke-width="3"/><rect x="300" y="354" width="34" height="14" fill="{INK}"/><rect x="526" y="354" width="34" height="14" fill="{INK}"/>',
             text(350, 184, "A", size=30, bold=True), text(510, 184, "B", size=30, bold=True), safe_key(350, 212, 90), safe_key(510, 212, 0),
             f'<rect x="346" y="286" width="84" height="38" rx="19" fill="#ffffff" stroke="{INK}" stroke-width="3"/><circle cx="366" cy="305" r="14" fill="#64748b" stroke="{INK}" stroke-width="2.5"/>', text(448, 315, "S is off", size=24, bold=True, anchor="start"),
             thief(24, 170, 2.2), box(16, 404, 608, 64, AMBER), text(320, 432, "Warn when only one key is turned", size=24, bold=True), text(320, 459, "and the safety switch is off.", size=24, bold=True)]
    write("two-key-safe", "two-key-safe", parts)


def numbered(expr, x, y, s, gates, stage=9, numbers=True, size=28, outs=("X",), room=0, ins=None, r=15):
    """A circuit of any size from the build board, drawn in stages (Section 4). gates: [(expression of the gate, stage)], in the order P, Q, R, X.
    A gate that is written twice in the expression is drawn once. X is drawn with the gate that feeds it. outs: ("C", "S") when expr is a list. room: a wider circuit, so that dots are not close together. ins: the letters from top to bottom, so that wires do not cross (default: A to Z). r: the size of the numbers. numbers: 1, 2, 3 in the gates, not their names.
    x, y: the letters' left edge and the height of row 0. Returns (parts, right edge, {expression: (x, y)}, dots)."""
    order = list(ins or sorted(set(re.findall(r"\b[A-Z]\b", expr if isinstance(expr, str) else " ".join(expr)))))
    m = json.loads(subprocess.run(["node", str(Path(__file__).with_name("logic_layout.js")), json.dumps([expr, order, room, list(outs)])], capture_output=True, text=True, check=True).stdout)
    X, Y = lambda v: x + (v - 46) * s, lambda v: y + (v - 38) * s
    level = {e: k for e, k in gates}
    when = {p["id"]: 0 if p["type"] == "in" else level[p["says"]] for p in m["parts"]}
    seen = [w for w in m["wires"] if when[w["to"]] <= stage]
    step = lambda k: f"M{X(float(k[2])):.1f} {Y(float(k[3])):.1f}" if k[1] == "M" else f"H{X(float(k[2])):.1f}" if k[1] == "H" else f"V{Y(float(k[2])):.1f}"
    parts = [f'<path d="{re.sub(r"([MHV])([0-9.]+)(?: ([0-9.]+))?", step, w["d"])}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-linejoin="round"/>' for w in seen]
    dots = [(X(d["x"]), Y(d["y"]), d["from"]) for d in m["dots"] if sum(w["from"] == d["from"] for w in seen) > 1]   # a dot needs two wires
    parts += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="7" fill="{INK}"/>' for a, b, _ in dots]
    where, right = {}, 0
    for p in m["parts"]:
        px, py = X(p["x"]), Y(p["y"])
        if p["type"] == "in":
            parts.append(text(round(X(39)), round(py + size * .36), p["id"], size=size, bold=True))
        elif p["type"] == "out":
            right = px + size * 1.1
            parts += [text(round(px + size * .6), round(py + size * .36), p["id"], size=size, bold=True)] if stage >= when[p["id"]] else []
        elif when[p["id"]] <= stage:
            where[p["says"]] = (px, py)
            k = [e for e, _ in gates].index(p["says"])
            parts += gate(p["type"], px, py, 1.2 * s, name=not numbers, sw=3.5, lead=6)[0]
            if numbers:
                parts += number(px + {"NOT": 24, "XOR": 41, "OR": 34, "NOR": 32, "AND": 31, "NAND": 30}[p["type"]] * s, py, k + 1, BLUE if any(w["from"] == p["id"] and w["to"] in outs for w in m["wires"]) else PURPLE, max(11, min(r, round(12.5 * s))) if p["type"] == "NOT" else r)
    return parts, right, where, dots


def middle(expr, outs=("X",)):
    """The height of the middle of numbered(expr, 0, 0, 1): multiply it by the scale."""
    order = sorted(set(re.findall(r"\b[A-Z]\b", expr if isinstance(expr, str) else " ".join(expr))))
    m = json.loads(subprocess.run(["node", str(Path(__file__).with_name("logic_layout.js")), json.dumps([expr, order, 0, list(outs)])], capture_output=True, text=True, check=True).stdout)
    ends = [p["y"] + k * (12 if p["type"] in ("in", "out") else 26) for p in m["parts"] for k in (-1, 1)]
    return (min(ends) + max(ends)) / 2 - 38


TINTS = (PURPLE, AMBER, GREEN)   # columns P, Q and R. X is blue


def big_pages(n, short, lines, gates, stages, brackets, sec=4, name="bigger", letters=None):
    """The four diagrams of a circuit in Section 4 (or sec, with name at the start of the file names): the parts, the table, to the expression, to the circuit.
    lines: the expression on two lines. gates: [(expression, short form, stage)] for P, Q, R and X. stages: [(title, lines of text)].
    brackets: [(line, text to mark, which one, label, height 1 or 2, number of the gate)]. letters: the inputs from top to bottom in the circuits, when A to Z makes wires cross."""
    expr = " ".join(lines)
    names, cols = "PQR"[:len(gates) - 1] + "X", TINTS[:len(gates) - 1] + (BLUE,)
    order = [(e, k) for e, _, k in gates]

    # The parts, with a line under each pair of brackets
    size = 38 if len(lines[1]) < 22 else 35
    cw = size * .6
    left = 320 - max(len("X = " + lines[0]), len("    " + lines[1])) * cw / 2
    rows = ("X = " + lines[0], "    " + lines[1])
    parts = [head("What each pair of brackets does")]
    for k, t in enumerate(rows):
        body = t.strip()
        x0 = left + (len(t) - len(t.lstrip())) * cw
        parts.append(text(f"{x0:.1f}", (100, 238)[k], body, size=size, bold=True, mono=True, anchor="start").replace(" xml:space", f' textLength="{len(body) * cw:.0f}" xml:space'))
    for ln, t, nth, label, high, g in brackets:
        at = -1
        for _ in range(nth):
            at = rows[ln].index(t, at + 1)
        x1, x2, y = left + at * cw + 2, left + (at + len(t)) * cw - 2, (100, 238)[ln] + (14 if high == 1 else 54)
        parts += [f'<path d="M{x1:.0f} {y}v9H{x2:.0f}v-9" fill="none" stroke="{cols[g][1]}" stroke-width="4" stroke-linejoin="round"/>', text(round((x1 + x2) / 2), y + 32, label, size=22, bold=True, fill=cols[g][1])]
    two = len(gates) == 4
    for k, (_, how, _) in enumerate(gates):
        x, y, w = (16 + 308 * (k % 2), 340 + 64 * (k // 2), 300) if two else (90, 334 + 47 * k, 460)
        h = 56 if two else 42
        parts += [box(x, y, w, h, cols[k]), *number(x + 28, y + h / 2, k + 1, cols[k], 15), text(x + 54, y + h / 2 + 8, f"{names[k]} = {how}", size=24, bold=True, anchor="start")]
    write(f"{name}-parts-{short}", f"s{sec}-parts-{n}", parts)

    # The table. Each column has the number and the colour of its gate
    work = [e for e, _, _ in gates[:-1]]
    many = len(values_of(expr))
    ins = len(set(re.findall(r"\b[A-Z]\b", expr)))
    across, cw, rh = ins + len(gates), 47 if ins == 3 else 54, 40 if many == 8 else 58
    top = 106
    done = tt(expr, 14, top, cw=cw, rh=rh, size=24, work=work)
    parts = [head("Fill in one column at a time")]
    for r in range(many + 1):
        for c in range(across):
            cell, value = done[2 * (r * across + c)], done[2 * (r * across + c) + 1]
            if c >= ins:
                cell = re.sub(r'fill="[^"]+"', f'fill="{cols[c - ins][0]}"', cell, count=1)
            parts += [cell, value]
    x = 14 + across * cw + 14
    for k, (_, how, _) in enumerate(gates):
        parts += number(14 + (ins + k + .5) * cw, 82, k + 1, cols[k], 16)
        y, h = top + k * 88, 80
        parts += [box(x, y, 626 - x, h, cols[k]), *number(x + 26, y + h / 2, k + 1, cols[k], 16), text(x + 50, y + 34, f"Column {names[k]}", size=21, bold=True, anchor="start", fill=cols[k][1]), text(x + 50, y + 62, how, size=23, bold=True, anchor="start")]
    write(f"{name}-table-{short}", f"s{sec}-table-{n}", parts)

    # From the circuit to the expression
    s = 1.0 if sec == 5 and two else 1.12   # its lowest gate is one row lower
    lift = 0 if ins == 3 else 36 * s   # with two inputs, row 0 is empty
    _, right, _, _ = numbered(expr, 0, 0, s, order, ins=letters)
    parts = [head("From circuit to expression"), box(16, 54, 608, 212, WHITE), *numbered(expr, (640 - right) / 2, 82 - lift + (0 if ins == 3 else 26) + 6 * bool(letters), s, order, ins=letters)[0]]
    h = 50 if two else 66
    for k, (e, _, _) in enumerate(gates):
        y = 274 + k * h
        full = k == len(gates) - 1
        t = f"X = {e}" if full else f"({e})"
        parts += [box(16, y, 608, h - 6, BLUE if full else PURPLE), *number(44, y + (h - 6) / 2, k + 1, BLUE if full else PURPLE, 15), mono(612, y + (h - 6) / 2 + 8, t, 21 if len(t) < 40 else 19, anchor="end")]
        if not full:
            parts.append(text(70, y + (h - 6) / 2 + 8, f"Gate {k + 1}", size=22, bold=True, anchor="start"))
    write(f"{name}-to-expression-{short}", f"s{sec}-expr-{n}", parts)

    # From the expression to the circuit, in stages
    parts = []
    tall = 462 / len(stages)
    for k, (title, more) in enumerate(stages):
        y, col = 8 + k * (tall + 4), BLUE if k == len(stages) - 1 else PURPLE
        s = .82 if ins == 2 else .7 if sec == 5 and two else .78
        drop = (tall - 144 * s) / 2 if ins == 3 else (tall - 72 * s) / 2 - 36 * s
        if n == 4 and sec == 4:
            drop -= 14   # its lowest gate is one row lower
        parts += [box(8, y, 624, tall - 2, col), text(24, y + 40, title, size=23, bold=True, anchor="start"), *[text(24, y + 74 + j * 28, t, size=21, anchor="start") for j, t in enumerate(more)], *numbered(expr, 264, y + drop, s, order, k + 1, size=26, ins=letters, r=12 if letters else 15)[0]]
    write(f"{name}-to-circuit-{short}", f"s{sec}-circuit-{n}", parts)


def values_of(expr):
    from make_logic_section1 import values
    return values(expr)


def section_4a():
    """Section 4, lessons 1 to 4 (24 Dec 2026)."""
    big_pages(1, "xor-nand-xor-not", ("((A XOR B) NAND C)", "XOR (NOT B)"), [("A XOR B", "A XOR B", 1), ("(A XOR B) NAND C", "P NAND C", 2), ("NOT B", "NOT B", 1), ("((A XOR B) NAND C) XOR (NOT B)", "Q XOR R", 3)],
              [("1. First gates", ["XOR takes A and B.", "NOT takes B."]), ("2. Middle gate", ["NAND takes gate 1", "and C."]), ("3. Last gate", ["XOR takes gates", "2 and 3. Join it to X."])],
              [(0, "(A XOR B)", 1, "P", 1, 0), (0, "((A XOR B) NAND C)", 1, "Q", 2, 1), (1, "(NOT B)", 1, "R", 1, 2), (1, "XOR", 1, "Last gate", 1, 3)])
    big_pages(2, "xor-or-nand-not", ("((A XOR B) OR C)", "NAND (NOT A)"), [("A XOR B", "A XOR B", 1), ("(A XOR B) OR C", "P OR C", 2), ("NOT A", "NOT A", 1), ("((A XOR B) OR C) NAND (NOT A)", "Q NAND R", 3)],
              [("1. First gates", ["XOR takes A and B.", "NOT takes A."]), ("2. Middle gate", ["OR takes gate 1", "and C."]), ("3. Last gate", ["NAND takes gates", "2 and 3. Join it to X."])],
              [(0, "(A XOR B)", 1, "P", 1, 0), (0, "((A XOR B) OR C)", 1, "Q", 2, 1), (1, "(NOT A)", 1, "R", 1, 2), (1, "NAND", 1, "Last gate", 1, 3)])
    big_pages(3, "or-from-nand", ("(A NAND A)", "NAND (B NAND B)"), [("A NAND A", "A NAND A", 1), ("B NAND B", "B NAND B", 1), ("(A NAND A) NAND (B NAND B)", "P NAND Q", 2)],
              [("1. Brackets first", ["Join A to both dots of", "gate 1. Join B to both", "dots of gate 2."]), ("2. The last gate", ["Join gates 1 and 2 to", "a third NAND gate.", "Then join it to X."])],
              [(0, "(A NAND A)", 1, "P", 1, 0), (1, "(B NAND B)", 1, "Q", 1, 1), (1, "NAND", 1, "Last gate", 1, 2)])
    big_pages(4, "xor-from-nand", ("(A NAND (A NAND B))", "NAND (B NAND (A NAND B))"), [("A NAND B", "A NAND B", 1), ("A NAND (A NAND B)", "A NAND P", 2), ("B NAND (A NAND B)", "B NAND P", 2), ("(A NAND (A NAND B)) NAND (B NAND (A NAND B))", "Q NAND R", 3)],
              [("1. Shared gate", ["Gate 1 takes A and B."]), ("2. Middle gates", ["Gate 2 takes A and", "gate 1. Gate 3 takes", "B and gate 1."]), ("3. Last gate", ["Gate 4 takes gates", "2 and 3. Join it to X."])],
              [(0, "(A NAND B)", 1, "P", 1, 0), (0, "(A NAND (A NAND B))", 1, "Q", 2, 1), (1, "(A NAND B)", 1, "P again", 1, 0), (1, "(B NAND (A NAND B))", 1, "R", 2, 2)])

    # 1. First, middle and last gates
    expr = "((A XOR B) NAND C) XOR (NOT B)"
    order = [("A XOR B", 1), ("(A XOR B) NAND C", 2), ("NOT B", 1), (expr, 3)]
    draw, right, where, _ = numbered(expr, 70, 100, 1.22, order, numbers=False, size=32)
    mx, my = where["(A XOR B) NAND C"]
    parts = [head("Where does each gate get its inputs?"), box(16, 58, 608, 252, WHITE), f'<rect x="{mx + 4:.0f}" y="{my - 38:.0f}" width="{90 * 1.0:.0f}" height="76" rx="12" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="4" stroke-dasharray="8 6"/>', *draw]
    for k, (t, a, col) in enumerate((("First gates: XOR and NOT", "Only from the letters", PURPLE), ("Middle gate: NAND", "From another gate, and C", AMBER), ("Last gate: XOR", "From gates. It gives X", BLUE))):
        parts += [box(16, 320 + k * 50, 608, 44, col), text(34, 350 + k * 50, t, size=22, bold=True, anchor="start"), text(608, 350 + k * 50, a, size=21, anchor="end")]
    write("bigger-middle-gate", "s4-middle", parts)

    # 2. Trace a wrong row
    expr = "((A NOR B) OR C) NAND (NOT A)"
    order = [("A NOR B", 1), ("(A NOR B) OR C", 2), ("NOT A", 1), (expr, 3)]
    parts = [head("Trace row A = 0, B = 0, C = 0"), box(16, 56, 608, 206, WHITE), *numbered(expr, 110, 86, 1.05, order)[0]]
    right_, wrong = "((A XOR B) OR C) NAND (NOT A)", expr
    zero = lambda e: D.run(D.tree(e), {"A": 0, "B": 0, "C": 0})
    good = [zero(e) for e in ("A XOR B", "(A XOR B) OR C", "NOT A", right_)]
    bad = [zero(e) for e in ("A NOR B", "(A NOR B) OR C", "NOT A", wrong)]
    for r, (label, vals) in enumerate((("", "PQRX"), ("Must be", good), ("Glitch has", bad))):
        y = 274 + r * 46
        parts.append(text(196, y + 32, label, size=23, bold=True, anchor="end"))
        for c, v in enumerate(vals):
            fill = "#e2e8f0" if not r else RED[0] if good[c] != bad[c] and r == 2 else "#ffffff"
            parts += [f'<rect x="{212 + c * 96}" y="{y}" width="96" height="46" fill="{fill}" stroke="{LINE}" stroke-width="2"/>', text(260 + c * 96, y + 33, v, size=26, bold=True)]
    parts += [f'<rect x="214" y="322" width="92" height="88" rx="6" fill="none" stroke="{RED[1]}" stroke-width="5"/>', text(320, 450, "P is the first wrong column. So look at gate 1.", size=24, bold=True, fill=RED[1])]
    write("bigger-trace-a-row", "s4-trace", parts)

    # 3. NOT from one NAND gate
    parts = [head("Join both inputs to A"), box(16, 56, 608, 150, WHITE)]
    g, ox, ys = gate("NAND", 250, 131, 2.6, sw=4, name=True)
    parts += [*g, text(120, 141, "A", size=36, bold=True), f'<path d="M144 131H200M250 {ys[0]:.0f}H200V{ys[1]:.0f}H250" stroke="{INK}" stroke-width="4" fill="none" stroke-linejoin="round"/><circle cx="200" cy="131" r="8" fill="{INK}"/>', text(ox + 28, 143, "X", size=36, bold=True)]
    rows = (("0", "0", "1"), ("0", "1", "1"), ("1", "0", "1"), ("1", "1", "0"))
    for c, t in enumerate(("in 1", "in 2", "X")):
        parts += [f'<rect x="{30 + c * 76}" y="222" width="76" height="44" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>', text(68 + c * 76, 252, t, size=23, bold=True)]
    for r, row in enumerate(rows):
        on = r in (0, 3)
        for c, v in enumerate(row):
            parts += [f'<rect x="{30 + c * 76}" y="{266 + r * 44}" width="76" height="44" fill="{"#fef3c7" if on else "#f1f5f9"}" stroke="{LINE}" stroke-width="2"/>', text(68 + c * 76, 297 + r * 44, v, size=25, bold=on, fill=INK if on else "#64748b")]
    for r in (1, 2):
        parts.append(f'<path d="M36 {288 + r * 44}H252" stroke="{RED[1]}" stroke-width="4"/>')
    parts += [box(284, 222, 340, 98, RED), text(454, 262, "These two rows", size=23, bold=True), text(454, 294, "cannot happen now.", size=23, bold=True), box(284, 330, 340, 112, GREEN), text(454, 370, "A = 0 gives 1. A = 1 gives 0.", size=22, bold=True), text(454, 412, "So it is NOT A!", size=28, bold=True, fill=GREEN[1])]
    write("bigger-not-from-nand", "s4-not", parts)

    # 3. NOT, AND and OR from NAND
    parts = [head("Three gates from a box of NAND gates")]
    for k, (name, expr, order, col) in enumerate((("NOT", "A NAND A", [("A NAND A", 1)], AMBER), ("AND", "(A NAND B) NAND (A NAND B)", [("A NAND B", 1), ("(A NAND B) NAND (A NAND B)", 2)], BLUE), ("OR", "(A NAND A) NAND (B NAND B)", [("A NAND A", 1), ("B NAND B", 1), ("(A NAND A) NAND (B NAND B)", 2)], GREEN))):
        y, h = (58, 172, 312)[k], (106, 132, 150)[k]
        s = 1.06
        cy = y + h / 2 - 72 * s   # the middle of the circuit is at height 110 on the build board
        many = f"{len(order)} NAND gate{'s' if len(order) > 1 else ''}"
        parts += [box(16, y, 608, h, col), text(74, y + h / 2 + 10, name, size=30, bold=True, fill=col[1]), *numbered(expr, 140, cy, s, order, numbers=False, size=28)[0], text(612, y + h / 2 + 8, many, size=21, bold=True, anchor="end")]
    write("bigger-three-from-nand", "s4-three", parts)

    # 4. A shared gate: written twice, drawn once
    expr = "(A NAND (A NAND B)) NAND (B NAND (A NAND B))"
    order = [("A NAND B", 1), ("A NAND (A NAND B)", 2), ("B NAND (A NAND B)", 2), (expr, 3)]
    draw, _, where, dots = numbered(expr, 90, 60, 1.18, order, numbers=False, size=32)
    gx, gy = where["A NAND B"]
    jx, jy = next((a, b) for a, b, f in dots if f.startswith("g"))
    parts = [head("Written twice, drawn once"), box(16, 56, 608, 244, WHITE), f'<rect x="{gx + 2:.0f}" y="{gy - 37:.0f}" width="88" height="74" rx="12" fill="{PURPLE[0]}" stroke="{PURPLE[1]}" stroke-width="4" stroke-dasharray="8 6"/>', *draw, ring(jx, jy, 17)]
    size, cw = 34, 34 * .6
    for k, t in enumerate(("X = (A NAND (A NAND B))", "    NAND (B NAND (A NAND B))")):
        x0, y = 320 - 28 * cw / 2, 350 + k * 54
        a = t.index("(A NAND B)")
        parts += [f'<rect x="{x0 + a * cw - 3:.0f}" y="{y - 34}" width="{10 * cw + 6:.0f}" height="46" rx="8" fill="{PURPLE[0]}" stroke="{PURPLE[1]}" stroke-width="3"/>', text(f"{x0 + (len(t) - len(t.lstrip())) * cw:.1f}", y, t.strip(), size=size, bold=True, mono=True, anchor="start").replace(" xml:space", f' textLength="{len(t.strip()) * cw:.0f}" xml:space')]
    write("bigger-shared-gate", "s4-shared", parts + [text(320, 456, "Both purple parts are the same gate.", size=24, bold=True, fill=PURPLE[1])])


def cookie(x, y, s=1.0):
    chips = "".join(f'<circle cx="{a}" cy="{b}" r="2.4" fill="#451a03"/>' for a, b in ((-4, -4), (4, -3), (-2, 4), (5, 5)))
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="11" fill="#d97706" stroke="{INK}" stroke-width="2"/>{chips}</g>'


def monster(x, y, colour, s=1.0):
    """The furry monster of the live pictures (js/logic-scenes.js), standing on y."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-12 -48l-7 -13M12 -48l7 -13" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="-20" cy="-62" r="4" fill="#facc15" stroke="{INK}" stroke-width="2"/><circle cx="20" cy="-62" r="4" fill="#facc15" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M-24 0Q-30 -26 -22 -40L-16 -46L-9 -45L-3 -52L4 -46L12 -49L17 -42L23 -38Q30 -24 24 0L15 -5L8 0L0 -5L-8 0L-15 -5Z" fill="{colour}" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<circle cx="-8" cy="-32" r="7" fill="#ffffff" stroke="{INK}" stroke-width="2"/><circle cx="8" cy="-32" r="7" fill="#ffffff" stroke="{INK}" stroke-width="2"/><circle cx="-7" cy="-31" r="2.4" fill="{INK}"/><circle cx="7" cy="-31" r="2.4" fill="{INK}"/><path d="M-9 -20q9 10 18 0z" fill="#7f1d1d" stroke="{INK}" stroke-width="2"/></g>')


def cells(x, y, rows, cw, rh, size, fills, bold=2):
    """A small table. bold: how many of the last columns are bold. rows: lists of text. fills: a colour for each column; the first row is the headings."""
    out = []
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            out += [f'<rect x="{x + c * cw}" y="{y + r * rh}" width="{cw}" height="{rh}" fill="{fills[c]}" stroke="{LINE}" stroke-width="2"/>', text(round(x + (c + .5) * cw), round(y + (r + .5) * rh + size * .36), v, size=size, bold=not r or c >= len(row) - bold)]
    return out


def section_4b():
    """Section 4, lessons 5 and 6: the half adder and the full adder (24 Dec 2026). C is amber and S is blue in all of them."""
    CS, half, w = ("C", "S"), ["A AND B", "A XOR B"], "#ffffff"
    code = lambda x, y, t, size=30: text(x, y, t, size=size, bold=True, mono=True, anchor="start")
    one = [("A AND B", 1), ("A XOR B", 2)]

    # 5. Four sums
    parts = [head("Add two bits in binary")]
    for k, (a, b) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))):
        x, y, c, s_ = 16 + 156 * k, 62, a & b, a ^ b
        parts += [box(x, y, 140, 288, PURPLE if k == 3 else GREY), f'<rect x="{x + 14}" y="{y + 12}" width="54" height="232" rx="6" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="2"/><rect x="{x + 72}" y="{y + 12}" width="54" height="232" rx="6" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="2"/>',
                  text(x + 41, y + 44, "C", size=26, bold=True, fill=AMBER[1]), text(x + 99, y + 44, "S", size=26, bold=True, fill=BLUE[1]), mono(x + 99, y + 100, a, 40), mono(x + 99, y + 152, b, 40), mono(x + 41, y + 152, "+", 34),
                  f'<path d="M{x + 16} {y + 176}H{x + 124}" stroke="{INK}" stroke-width="4"/>', mono(x + 41, y + 228, c, 44), mono(x + 99, y + 228, s_, 44), text(x + 70, y + 273, f"is {a + b}", size=24, bold=True)]
    write("adder-four-sums", "s4-columns", parts + [box(16, 364, 300, 104, AMBER), text(166, 404, "C is the carry", size=26, bold=True), text(166, 442, "It moves to the left", size=23), box(328, 364, 296, 104, BLUE), text(476, 404, "S is the sum", size=26, bold=True), text(476, 442, "It stays in this column", size=23)])

    # 5. Match each column with a gate
    rows = [["A", "B", "C", "S"], [0, 0, 0, 0], [0, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 0]]
    parts = [head("Which gate makes each column?"), *cells(24, 74, rows, 62, 62, 30, [w, w, AMBER[0], BLUE[0]])]
    for y, kind, col, name, why in ((74, "AND", AMBER, "C = A AND B", "1 only when both are 1"), (236, "XOR", BLUE, "S = A XOR B", "1 when they are different")):
        g, ox, ys = gate(kind, 320, y + 50, 1.5, name=False, sw=3.2)
        parts += [box(292, y, 332, 148, col), *g, text(ox + 40, y + 60, kind, size=30, bold=True, fill=col[1], anchor="start"), text(458, y + 110, name, size=25, bold=True, mono=True), text(458, y + 137, why, size=21)]
    write("adder-match-the-gates", "s4-match", parts + [box(16, 400, 608, 66, PURPLE), text(320, 442, "Row 1, 1 reads 10. That is 2 in binary.", size=26, bold=True)])

    # 5. The parts of both expressions
    parts = [head("Two outputs, two expressions")]
    for y, out, kind, col, says in ((62, "C", "AND", AMBER, "C is the carry"), (264, "S", "XOR", BLUE, "S is the sum")):
        size, cw = 50, 30
        t = f"{out} = A {kind} B"
        x0 = 320 - len(t) * cw / 2
        parts += [box(16, y, 608, 190, col), f'<rect x="{x0 - 6}" y="{y + 46}" width="{cw + 12}" height="62" rx="8" fill="#ffffff" stroke="{col[1]}" stroke-width="3"/><rect x="{x0 + 6 * cw - 6}" y="{y + 46}" width="{3 * cw + 12}" height="62" rx="8" fill="#ffffff" stroke="{col[1]}" stroke-width="3"/>',
                  text(f"{x0:.0f}", y + 95, t, size=size, bold=True, mono=True, anchor="start").replace(" xml:space", f' textLength="{len(t) * cw}" xml:space'),
                  text(round(x0 + cw / 2), y + 34, "Lamp", size=22, bold=True, fill=col[1]), text(round(x0 + 7.5 * cw), y + 34, "Gate", size=22, bold=True, fill=col[1]),
                  f'<path d="M{x0 + 4.5 * cw} {y + 112}v14H{x0 + 10.5 * cw}v-14" fill="none" stroke="{INK}" stroke-width="3"/>', text(round(x0 + 7.5 * cw), y + 150, "The same two inputs", size=22), text(320, y + 179, says, size=23, bold=True)]
    write("adder-half-parts", "s4-parts-5", parts)

    # 5. The table in two steps
    parts = [head("One column for each lamp")]
    for k, (label, how, col) in enumerate((("Column C", "A AND B", AMBER), ("Column S", "A XOR B", BLUE))):
        x = 24 + 312 * k
        shown = [r[:3 + k] + [""] * (1 - k) if n else r for n, r in enumerate(rows)]
        parts += [box(x - 8, 60, 296, 88, col), *number(x + 22, 104, k + 1, col, 18), text(x + 52, 96, label, size=25, bold=True, anchor="start", fill=col[1]), text(x + 52, 130, how, size=25, bold=True, anchor="start"),
                  *cells(x, 162, shown, 70, 48, 28, [w, w, AMBER[0], BLUE[0] if k else w])]
    write("adder-half-table", "s4-table-5", parts + [box(16, 414, 608, 54, PURPLE), text(320, 449, "Read C, then S: 00, 01, 01, 10", size=26, bold=True)])

    # 5. Circuit to expression, and expression to circuit
    draw = lambda *a, **k: numbered(half, *a, outs=CS, **k)
    s = 1.6
    right, mid = draw(0, 0, s, one)[1], middle(half, CS)
    parts = [head("From circuit to expression"), box(16, 56, 608, 268, WHITE), *draw((640 - right) / 2, 190 - mid * s, s, one, size=34)[0]]
    for k, (t, col, why) in enumerate((("C = A AND B", AMBER, "goes to lamp C"), ("S = A XOR B", BLUE, "goes to lamp S"))):
        y = 334 + k * 68
        parts += [box(16, y, 608, 62, col), *number(48, y + 31, k + 1, BLUE, 18), text(78, y + 40, why, size=24, bold=True, anchor="start"), mono(604, y + 41, t, 32, anchor="end")]
    write("adder-half-to-expression", "s4-expr-5", parts)
    parts, s = [], 1.36
    for k, (title, more, col) in enumerate((("1. Lamp C", ["Join A and B to AND.", "Join AND to C."], AMBER), ("2. Lamp S", ["A and B split.", "Join them to XOR too.", "Join XOR to S."], BLUE))):
        y = 6 + k * 236
        parts += [box(8, y, 624, 230, col), text(24, y + 46, title, size=27, bold=True, anchor="start"), *[text(24, y + 88 + j * 32, t, size=22, anchor="start") for j, t in enumerate(more)], *draw(292, y + 115 - mid * s, s, one, stage=k + 1, size=32)[0]]
    write("adder-half-to-circuit", "s4-circuit-5", parts)

    # 6. The shop
    lamp_ = lambda x, y, n: f'<rect x="{x}" y="{y}" width="62" height="72" rx="8" fill="#0f172a" stroke="#64748b" stroke-width="4"/>' + text(x + 31, y + 52, "?", size=46, bold=True, fill="#fde047") + text(x + 31, y - 12, n, size=28, bold=True, fill="#ffffff")
    parts = [head("The monster cookie shop"), f'<rect x="16" y="62" width="608" height="334" rx="10" fill="#ede9fe"/><path d="M16 336H624V386a10 10 0 0 1 -10 10H26a10 10 0 0 1 -10 -10Z" fill="#7c2d12"/>']
    for x, n, col in ((78, "A", "#38bdf8"), (186, "B", "#f472b6"), (294, "E", "#a3e635")):
        parts += [monster(x, 338, col, 1.85), cookie(x + 34, 322, 1.6), f'<circle cx="{x}" cy="368" r="20" fill="#ffffff" stroke="{INK}" stroke-width="3"/>', text(x, 377, n, size=26, bold=True)]
    parts += [f'<rect x="372" y="288" width="238" height="50" rx="8" fill="#64748b" stroke="{INK}" stroke-width="4"/><rect x="394" y="158" width="194" height="134" rx="14" fill="#dc2626" stroke="{INK}" stroke-width="4"/>', lamp_(416, 206, "C"), lamp_(504, 206, "S"),
              f'<g transform="translate(436 52) scale(1.24)">{glitch_art()}</g>', box(16, 406, 608, 62, AMBER), text(320, 446, "0 or 1 cookie each. How many in all?", size=27, bold=True)]
    write("adder-cookie-shop", "s4-shop", parts)

    # 6. Three bits
    parts = [head("Count the 1s, then write it in binary")]
    for k, (a, c, s_) in enumerate((("0 + 0 + 0", 0, 0), ("1 + 0 + 0", 0, 1), ("1 + 1 + 0", 1, 0), ("1 + 1 + 1", 1, 1))):
        y = 104 + k * 76
        parts += [box(16, y, 608, 68, PURPLE if k == 3 else GREY), *[cookie(48 + j * 36, y + 34, 1.35) for j in range(k)], mono(272, y + 46, a, 32), text(384, y + 45, "=", size=32, bold=True),
                  f'<rect x="410" y="{y + 8}" width="52" height="52" rx="6" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/><rect x="468" y="{y + 8}" width="52" height="52" rx="6" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="3"/>', mono(436, y + 46, c, 34), mono(494, y + 46, s_, 34), text(570, y + 45, f"is {k}", size=28, bold=True)]
    write("adder-three-bits", "s4-three-bits", parts + [text(436, 92, "C", size=28, bold=True, fill=AMBER[1]), text(494, 92, "S", size=28, bold=True, fill=BLUE[1]), text(272, 92, "A + B + E", size=26, bold=True), text(320, 442, "The order does not matter: 0 + 1 + 1 is 10 too.", size=24, bold=True)])

    # 6. The full adder: the parts, with a line under each pair of brackets
    P, Q, R = PURPLE, GREEN, ("#ffe4e6", "#be123c")
    size, cw = 34, 34 * .6
    parts = [head("What each pair of brackets does"), box(16, 56, 608, 100, BLUE), box(16, 164, 608, 190, AMBER)]
    for x0, y, t, marks in ((90, 96, "S = (A XOR B) XOR E", [("(A XOR B)", "P", P, 14)]), (90, 202, "C = (A AND B)", []), (90, 300, "OR (E AND (A XOR B))", [("(A XOR B)", "P", P, 14)])):
        parts.append(text(x0, y, t, size=size, bold=True, mono=True, anchor="start").replace(" xml:space", f' textLength="{len(t) * cw:.0f}" xml:space'))
        for m, label, col, dy in marks:
            a, b = x0 + t.index(m) * cw + 3, x0 + (t.index(m) + len(m)) * cw - 3
            parts += [f'<path d="M{a:.0f} {y + dy}v8H{b:.0f}v-8" fill="none" stroke="{col[1]}" stroke-width="4"/>', text(round((a + b) / 2), y + dy + 34, label, size=26, bold=True, fill=col[1])]
    a, b = 90 + 4 * cw + 3, 90 + 13 * cw - 3
    parts += [f'<path d="M{a:.0f} 214v8H{b:.0f}v-8" fill="none" stroke="{Q[1]}" stroke-width="4"/>', text(round(b) + 24, 226, "Q", size=26, bold=True, fill=Q[1])]
    a, b = 90 + 3 * cw + 3, 90 + 20 * cw - 3   # all of (E AND (A XOR B)): the line is above it
    parts += [f'<path d="M{a:.0f} 270v-8H{b:.0f}v8" fill="none" stroke="{R[1]}" stroke-width="4"/>', text(round(b) + 24, 274, "R", size=26, bold=True, fill=R[1])]
    for x, y, t, col, wide in ((16, 364, "P = A XOR B", P, 200), (220, 364, "Q = A AND B", Q, 200), (424, 364, "R = E AND P", R, 200), (16, 420, "C = Q OR R", AMBER, 302), (322, 420, "S = P XOR E", BLUE, 302)):
        parts += [box(x, y, wide, 48, col), text(x + wide / 2, y + 33, t, size=24, bold=True)]
    write("adder-full-parts", "s4-parts-6", parts)

    # 6. The table
    C, S = "(A AND B) OR (E AND (A XOR B))", "(A XOR B) XOR E"
    full, work = [C, S], ["A XOR B", "A AND B", "E AND (A XOR B)"]
    cols = (P, Q, R, AMBER, BLUE)
    done, parts = tt(full, 12, 104, cw=47, rh=40, size=24, work=work, outs=CS), [head("Fill in one column at a time")]
    for k in range(0, len(done), 2):
        c, col = k // 2 % 8, None
        parts += [re.sub(r'fill="[^"]+"', f'fill="{cols[c - 3][0]}"', done[k], count=1) if c >= 3 else done[k], done[k + 1]]
    for k, (n, how) in enumerate((("P", "A XOR B"), ("Q", "A AND B"), ("R", "E AND P"), ("C", "Q OR R"), ("S", "P XOR E"))):
        parts += [*number(12 + (3.5 + k) * 47, 80, k + 1, cols[k], 16), box(400, 104 + k * 72, 226, 66, cols[k]), *number(426, 137 + k * 72, k + 1, cols[k], 16), text(450, 131 + k * 72, f"Column {n}", size=21, bold=True, anchor="start", fill=cols[k][1]), text(450, 159 + k * 72, how, size=23, bold=True, anchor="start")]
    write("adder-full-table", "s4-table-6", parts)

    # 6. Circuit to expression, and expression to circuit
    order = [("A XOR B", 1), ("A AND B", 3), ("E AND (A XOR B)", 3), (C, 3), (S, 2)]
    draw = lambda *a, **k: numbered(full, *a, outs=CS, room=600, **k)
    s, mid = .88, middle(full, CS)
    parts = [head("From circuit to expression"), box(16, 54, 608, 230, WHITE), *draw((640 - draw(0, 0, s, order)[1]) / 2, 169 - mid * s, s, order)[0]]
    for k, (t, col) in enumerate((("(A XOR B)", PURPLE), ("(A AND B)", PURPLE), ("(E AND (A XOR B))", PURPLE), (f"C = {C}", AMBER), (f"S = {S}", BLUE))):
        y = 291 + k * 37
        parts += [box(16, y, 608, 34, col), *number(40, y + 17, k + 1, BLUE if k > 2 else PURPLE, 14), text(64, y + 25, f"Gate {k + 1}", size=21, bold=True, anchor="start"), mono(612, y + 25, t, 22, anchor="end")]
    write("adder-full-to-expression", "s4-expr-6", parts)
    parts, y = [], 5   # each step shows only its own part of the circuit, so the gates stay big
    for k, (title, more, col, tall, e, outs, stage) in enumerate((("1. Shared gate", ["XOR takes A and B."], PURPLE, 96, S, ("S",), 1), ("2. Lamp S", ["XOR takes gate 1", "and E. Join it to S."], BLUE, 150, S, ("S",), 2), ("3. Lamp C", ["Two AND gates.", "Then OR. Join", "it to C."], AMBER, 216, full, CS, 3))):
        s = (.86, .82, .84)[k]
        at = y + tall / 2 - middle(e if k else "A XOR B", outs if k else ("X",)) * s
        drawn = numbered(e if k else "A XOR B", 268 if k < 2 else 198, at + 3 * (k == 2), s, order, stage=stage, size=26, outs=outs if k else ("X",), room=(0, 0, 560)[k])[0]
        parts += [box(8, y, 624, tall, col), text(24, y + 38, title, size=24, bold=True, anchor="start"), *[text(24, y + 72 + j * 28, t, size=21, anchor="start") for j, t in enumerate(more)], *(drawn if k else [p.replace(BLUE[1], PURPLE[1]) for p in drawn if ">X<" not in p])]
        y += tall + 5
    write("adder-full-to-circuit", "s4-circuit-6", parts)

    # 6. One full adder for each column: 3 + 3 = 6
    parts = [head("One full adder for each column")]
    for k, (a, b, e, c, s_, name) in enumerate(((0, 0, 1, 0, 1, "Left"), (1, 1, 1, 1, 1, "Middle"), (1, 1, 0, 1, 0, "Right"))):
        x = 68 + k * 192
        parts += [mono(x + 38, 92, a, 36), mono(x + 98, 92, b, 36), arrow(f"M{x + 38} 104V146", color=INK, width=4), arrow(f"M{x + 98} 104V146", color=INK, width=4),
                  box(x, 152, 136, 118, PURPLE), text(x + 38, 180, "A", size=22, bold=True, fill=PURPLE[1]), text(x + 98, 180, "B", size=22, bold=True, fill=PURPLE[1]), text(x + 68, 218, "Full adder", size=23, bold=True), text(x + 68, 258, "S", size=22, bold=True, fill=BLUE[1]), text(x + 14, 246, "C", size=22, bold=True, fill=AMBER[1]), text(x + 122, 246, "E", size=22, bold=True, fill=INK),
                  arrow(f"M{x + 68} 272V318", color=BLUE[1], width=4), f'<rect x="{x + 38}" y="324" width="60" height="58" rx="8" fill="{BLUE[0]}" stroke="{BLUE[1]}" stroke-width="3"/>', mono(x + 68, 367, s_, 40)]
        if k:   # the carry goes to E of the next column on the left
            parts += [arrow(f"M{x} 236H{x - 50}", color=AMBER[1], width=5), text(x - 26, 220, c, size=27, bold=True, fill=AMBER[1])]
        else:
            parts += [text(30, 245, c, size=27, bold=True, fill=AMBER[1]), f'<path d="M{x} 236H42" stroke="{AMBER[1]}" stroke-width="5"/>']
    parts += [text(606, 245, 0, size=27, bold=True), f'<path d="M596 236H588" stroke="{INK}" stroke-width="4"/>', box(16, 400, 608, 68, GREEN), mono(320, 444, "011 + 011 = 110", 32), ]
    write("adder-row-of-adders", "s4-ripple", parts)


def over(x1, x2, y, col=INK):
    """The line above a part that means NOT."""
    return f'<path d="M{x1} {y}H{x2}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'


def section_5a():
    """Section 5, lessons 1 to 3 (24 Dec 2026)."""
    big_pages(1, "xor-not-and", ("(NOT (A XOR B))", "AND C"), [("A XOR B", "A XOR B", 1), ("NOT (A XOR B)", "NOT P", 2), ("(NOT (A XOR B)) AND C", "Q AND C", 3)],
              [("1. First gate", ["XOR takes A and B."]), ("2. Middle gate", ["NOT takes gate 1."]), ("3. Last gate", ["AND takes gate 2", "and C. Join it to X."])],
              [(0, "(A XOR B)", 1, "P", 1, 0), (0, "(NOT (A XOR B))", 1, "Q", 2, 1), (1, "AND", 1, "Last gate", 1, 2)], sec=5, name="exam")
    big_pages(2, "xor-and-or", ("(A XOR B)", "AND (B OR C)"), [("A XOR B", "A XOR B", 1), ("B OR C", "B OR C", 1), ("(A XOR B) AND (B OR C)", "P AND Q", 2)],
              [("1. Brackets first", ["XOR takes A and B.", "OR takes B and C."]), ("2. The last gate", ["AND takes gates 1", "and 2. Join it to X."])],
              [(0, "(A XOR B)", 1, "P", 1, 0), (1, "(B OR C)", 1, "Q", 1, 1), (1, "AND", 1, "Last gate", 1, 2)], sec=5, name="exam")
    big_pages(3, "nand-not-xor-or", ("(A NAND (NOT B))", "XOR (B OR C)"), [("NOT B", "NOT B", 1), ("A NAND (NOT B)", "A NAND P", 2), ("B OR C", "B OR C", 1), ("(A NAND (NOT B)) XOR (B OR C)", "Q XOR R", 3)],
              [("1. First gates", ["NOT takes B.", "OR takes B and C."]), ("2. Middle gate", ["NAND takes A", "and gate 1."]), ("3. Last gate", ["XOR takes gates", "2 and 3. Join it to X."])],
              [(0, "(NOT B)", 1, "P", 1, 0), (0, "(A NAND (NOT B))", 1, "Q", 2, 1), (1, "(B OR C)", 1, "R", 1, 2), (1, "XOR", 1, "Last gate", 1, 3)], sec=5, name="exam")

    # 1. The same logic in words and in signs
    parts = [head("Three ways to write the same logic")]
    for x, t in ((122, "Words"), (328, "Signs"), (524, "Other signs")):
        parts.append(text(x, 88, t, size=25, bold=True))
    for k, (a, b, c, col) in enumerate((("A AND B", "A . B", "A \u2227 B", BLUE), ("A OR B", "A + B", "A \u2228 B", GREEN), ("NOT A", "A", "\u00acA", AMBER), ("A XOR B", "A \u2295 B", "\u2013", PURPLE))):
        y = 102 + k * 92
        parts += [box(16, y, 608, 84, col), mono(122, y + 53, a, 32), text(328, y + 55, b, size=38, bold=True), text(524, y + 55, c, size=38, bold=True)]
        if k == 2:
            parts.append(over(313, 343, y + 19))
    write("exam-notation", "s5-notation", parts)

    # 1. One long line, or two short lines
    parts = [head("How long is the line?")]
    for k, (title, words, expr, col) in enumerate((("One long line", "NOT (A AND B)", "NOT (A AND B)", BLUE), ("Two short lines", "(NOT A) AND (NOT B)", "(NOT A) AND (NOT B)", AMBER))):
        x = 16 + 312 * k
        mid = x + 148
        parts += [box(x, 58, 296, 172, col), text(mid, 90, title, size=25, bold=True, fill=col[1]), text(mid - 40, 158, "A", size=46, bold=True), text(mid, 156, ".", size=46, bold=True), text(mid + 40, 158, "B", size=46, bold=True), mono(mid, 210, words, 23)]
        parts += [over(mid - 58, mid + 58, 114)] if not k else [over(mid - 58, mid - 22, 114), over(mid + 22, mid + 58, 114)]
        rows = [["A", "B", "X"]] + [[v["A"], v["B"], r] for v, r in values_of(expr)]
        parts += cells(x + 43, 240, rows, 70, 36, 24, ["#ffffff", "#ffffff", col[0]], bold=1)
    parts += [f'<rect x="{16 + 312 * k + 41}" y="310" width="214" height="76" rx="6" fill="none" stroke="{RED[1]}" stroke-width="5"/>' for k in (0, 1)]
    write("exam-long-and-short-lines", "s5-bars", parts + [text(320, 458, "Rows 01 and 10 are different.", size=27, bold=True, fill=RED[1])])

    # 2. How marks work
    parts = [head("How marks work"), box(16, 58, 608, 116, BLUE), text(34, 94, "Circuit", size=27, bold=True, anchor="start", fill=BLUE[1]), text(34, 130, "1 mark for each correct gate", size=25, bold=True, anchor="start"), text(34, 160, "with the correct inputs", size=23, anchor="start")]
    g, ox, ys = gate("NAND", 440, 116, 1.8, sw=3.5, name=False)
    parts += [*g, box(16, 184, 608, 284, GREEN), text(34, 222, "Truth table with 8 rows", size=27, bold=True, anchor="start", fill=GREEN[1])]
    for k, (a, m) in enumerate((("8 correct outputs", 4), ("6 or 7 correct outputs", 3), ("4 or 5 correct outputs", 2), ("2 or 3 correct outputs", 1))):
        y = 238 + k * 56
        parts += [f'<rect x="34" y="{y}" width="572" height="50" rx="8" fill="#ffffff" stroke="{GREEN[1]}" stroke-width="2"/>', text(52, y + 34, a, size=25, bold=True, anchor="start"), text(590, y + 34, f"{m} mark{'s' if m > 1 else ''}", size=25, bold=True, anchor="end")]
    write("exam-how-marks-work", "s5-marks", parts)

    # 2. Mistakes with symbols
    tick = lambda x, y: f'<path d="M{x} {y}l10 12l20 -26" fill="none" stroke="{GREEN[1]}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    cross = lambda x, y: f'<path d="M{x} {y - 12}l24 24M{x + 24} {y - 12}l-24 24" stroke="{RED[1]}" stroke-width="7" stroke-linecap="round"/>'
    parts = [head("Three mistakes in circuits")]
    for k, (want, got, why) in enumerate((("NAND", "AND", "No small circle: this is AND"), ("XOR", "OR", "No extra line: this is OR"))):
        y = 58 + k * 138
        a, b = gate(want, 40, y + 54, 1.7, sw=3.5, name=False), gate(got, 340, y + 54, 1.7, sw=3.5, name=False)
        parts += [box(16, y, 294, 130, GREEN), *a[0], text(246, y + 48, want, size=25, bold=True), tick(232, y + 80), box(322, y, 302, 130, RED), *b[0], cross(552, y + 52), text(473, y + 118, why, size=20, bold=True)]
    y = 334
    g, ox, ys = gate("AND", 340, y + 56, 1.7, sw=3.5, name=False)
    two, _, _, _ = numbered("(A AND B) AND C", 44, y + 19, .66, [("A AND B", 1), ("(A AND B) AND C", 2)], size=24)
    write("exam-symbol-mistakes", "s5-symbols", parts + [box(16, y, 294, 134, GREEN), *two, tick(262, y + 104), box(322, y, 302, 134, RED), *g, f'<path d="M340 {y + 56}H372" stroke="{INK}" stroke-width="3.5"/>', cross(552, y + 54), text(473, y + 120, "Three inputs: use two gates", size=20, bold=True)])

    # 3. The working columns of an exam table
    expr = "(A NAND (NOT B)) XOR (B OR C)"
    work = ["NOT B", "A NAND (NOT B)", "B OR C"]
    parts = [head("What gets the marks?")]
    names = list("ABCPQRX")
    rows = [names] + [[v["A"], v["B"], v["C"], *[D.run(D.tree(w), v) for w in work], r] for v, r in values_of(expr)]
    parts += cells(54, 134, rows, 76, 32, 22, ["#ffffff"] * 3 + ["#f1f5f9"] * 3 + [BLUE[0]], bold=1)
    parts += [f'<path d="M286 126v-10H506v10" fill="none" stroke="{PURPLE[1]}" stroke-width="4"/>', text(396, 78, "Working", size=25, bold=True, fill=PURPLE[1]), text(396, 104, "It helps you", size=21), text(548, 78, "Answer", size=25, bold=True, fill=BLUE[1]), text(548, 104, "4 marks", size=21, bold=True), arrow("M548 110V130", color=BLUE[1], width=4),
              text(168, 104, "Inputs", size=25, bold=True), f'<path d="M58 126v-10H278v10" fill="none" stroke="{INK}" stroke-width="4"/>', text(320, 458, "Fill in P, Q and R first. Then X is easy.", size=25, bold=True)]
    write("exam-working-columns", "s5-working", parts)


def section_5b():
    """Section 5, lesson 4 (24 Dec 2026). The final quiz has no new diagrams."""
    big_pages(4, "and-not-or-nor", ("(K AND (NOT E))", "OR (E NOR N)"), [("NOT E", "NOT E", 1), ("K AND (NOT E)", "K AND P", 2), ("E NOR N", "E NOR N", 1), ("(K AND (NOT E)) OR (E NOR N)", "Q OR R", 3)],
              [("1. First gates", ["NOT takes E.", "NOR takes E and N."]), ("2. Middle gate", ["AND takes K", "and gate 1."]), ("3. Last gate", ["OR takes gates", "2 and 3. Join it to X."])],
              [(0, "(NOT E)", 1, "P", 1, 0), (0, "(K AND (NOT E))", 1, "Q", 2, 1), (1, "(E NOR N)", 1, "R", 1, 2), (1, "OR", 1, "Last gate", 1, 3)], sec=5, name="exam", letters="KEN")

    # 4. Three command words
    parts = [head("What must you do?")]
    for k, (word, what, col) in enumerate((("Draw", "a circuit", BLUE), ("Write", "an expression", GREEN), ("Complete", "a truth table", PURPLE))):
        y = 58 + k * 138
        parts += [box(16, y, 608, 130, col), text(38, y + 60, word, size=34, bold=True, anchor="start", fill=col[1]), text(38, y + 96, what, size=25, anchor="start"), arrow(f"M244 {y + 65}H298", color=col[1], width=5)]
    parts += numbered("A NAND B", 346, 58 + 65 - middle("A NAND B") * 1.15, 1.15, [("A NAND B", 1)], numbers=False, size=30)[0]
    parts.append(mono(462, 58 + 138 + 76, "X = A NAND B", 32))
    parts += cells(372, 58 + 276 + 11, [["A", "B", "X"], [1, 0, 1], [1, 1, "?"]], 60, 36, 25, ["#ffffff", "#ffffff", col[0]], bold=2)
    write("exam-command-words", "s5-commands", parts)

    # 4. From the drawbridge story to the expression
    parts = [head("From a story to an expression"), box(16, 58, 608, 142, GREY), text(34, 90, "1. Letters", size=24, bold=True, anchor="start", fill=PURPLE[1])]
    for k, (letter, what) in enumerate((("E", "an enemy is near"), ("K", "a knight waits"), ("N", "it is night"))):
        parts += [mono(40, 122 + k * 31, f"{letter} = 1", 24, anchor="start"), text(134, 122 + k * 31, what, size=23, anchor="start")]
    stone = f'fill="#a8a29e" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"'
    brick = '<path d="M506 112h12M528 112h12M544 96h14M566 90h16M590 104h12M548 118h16M578 122h14M504 128h8M550 142h14M574 150h18M592 134h10M550 166h16M582 172h18" stroke="#78716c" stroke-width="2.5" stroke-linecap="round"/>'
    parts.append(f'<rect x="396" y="170" width="210" height="18" rx="3" fill="#0284c7"/><path d="M404 176q7 -5 14 0t14 0M446 181q7 -5 14 0t14 0" fill="none" stroke="#bae6fd" stroke-width="2.5" stroke-linecap="round"/><path d="M574 66V48" stroke="{INK}" stroke-width="3"/><path d="M574 47l-22 6l22 7z" fill="#dc2626" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
                 f'<path d="M500 188V98h14v-12h16v12h14v-24h14v-10h16v10h16v-10h16V188z" {stone}/>{brick}<path d="M568 100v-8q0 -7 7 -7t7 7v8z" fill="#292524"/><path d="M509 170v-26q0 -18 18 -18t18 18v26z" fill="#d6d3d1" stroke="{INK}" stroke-width="2"/><path d="M513 170v-25q0 -15 14 -15t14 15v25z" fill="#292524"/><path d="M520 133v37M527 130v40M534 133v37M514 146h26M514 158h26" stroke="#78716c" stroke-width="1.8"/>'
                 f'<path d="M500 168H408" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M500 168H408" stroke="#b45309" stroke-width="8" stroke-linecap="round"/><path d="M426 164v8M444 164v8M462 164v8M480 164v8" stroke="#7c2d12" stroke-width="2"/><path d="M414 162L506 126" stroke="{INK}" stroke-width="3" stroke-dasharray="5 3"/>')
    parts += [box(16, 210, 608, 152, PURPLE), text(34, 242, "2. Change each part", size=24, bold=True, anchor="start", fill=PURPLE[1]),
              text(34, 274, "A knight waits", size=23, anchor="start"), text(34, 300, "and no enemy is near", size=23, anchor="start"), arrow("M286 280H326", color=PURPLE[1], width=4), mono(606, 289, "K AND (NOT E)", 27, anchor="end"),
              text(34, 342, "Neither an enemy nor night", size=23, anchor="start"), arrow("M338 334H378", color=PURPLE[1], width=4), mono(606, 343, "E NOR N", 27, anchor="end"),
              box(16, 372, 608, 96, BLUE), text(34, 404, "3. Join the parts. The story says \u201cor\u201d.", size=24, bold=True, anchor="start", fill=BLUE[1]), mono(320, 448, "X = (K AND (NOT E)) OR (E NOR N)", 29)]
    write("exam-story-drawbridge", "s5-story", parts)


PARTS = {"3a": section_3a, "3b": section_3b, "4a": section_4a, "4b": section_4b, "5a": section_5a, "5b": section_5b}   # "python3 scripts/make_logic2_diagrams.py 4a" draws only Section 4, lessons 1 to 4

if __name__ == "__main__":
    wanted = [k for k in PARTS if k in sys.argv]
    if not wanted:
        section_1()
        section_2()
    for k in wanted or PARTS:
        PARTS[k]()
