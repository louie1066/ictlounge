"""Draws the SVG diagrams for Logic Gates Basic into images/logic-course/. Run: python3 scripts/make_logic_diagrams.py
Same look and helpers as the other courses: white background, Arial, 640 x 480, text 18px or larger. The alt text and the <title> come from
ALT in the section script. Add a function for each new section. New file names only (browser cache). gate(), switch() and lamp() are also
used by the section pictures and the worksheets."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, GREY, BLUE, PURPLE, GREEN, AMBER, RED, WHITE, svg, text as _text, box, arrow   # noqa: E402
from make_logic_section1 import ALT, tree, values   # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "logic-course"
ON, OFF = "#16a34a", "#94a3b8"
LAMP = ("#facc15", "#a16207")
# The shapes in js/logic-gates.js and js/logic-course.js, in a 74 x 50 box: body, where the inputs meet it, where the output leaves, the small circle
SHAPES = {"AND": ("M12 5H40A20 20 0 0 1 40 45H12Z", 12, 60, None), "OR": ("M10 5Q24 25 10 45Q42 45 62 25Q42 5 10 5Z", 14.5, 62, None), "NOT": ("M14 6L52 25L14 44Z", 14, 60, 56)}


def text(x, y, s, **more):
    return _text(x, y, str(s), **more)   # numbers such as 0 and 1 are drawn too


def gate(kind, x, y, s=2.4, name=True, sw=3, fill="#ffffff", ink=INK, lead=14):
    """A gate with the left end of its input wires at x, its middle at height y, and size s. Returns (parts, output x, input heights)."""
    body, inx, outx, bub = SHAPES[kind]
    ys = [25] if kind == "NOT" else [15, 35]
    ty = y - 25 * s
    line = lambda a, b, h: f'<path d="M{a:.1f} {h:.1f}H{b:.1f}" stroke="{ink}" stroke-width="{sw}" fill="none"/>'
    parts = [line(x, x + (inx - 12 + lead) * s, ty + k * s) for k in ys]
    ox = x + (lead - 12) * s
    parts.append(line(ox + outx * s, ox + (74 + lead - 12) * s, y))
    parts.append(f'<path d="{body}" transform="translate({ox:.1f} {ty:.1f}) scale({s})" fill="{fill}" stroke="{ink}" stroke-width="{sw / s:.2f}" stroke-linejoin="round"/>')
    if bub:
        parts.append(f'<circle cx="{ox + bub * s:.1f}" cy="{y}" r="{4 * s:.1f}" fill="{fill}" stroke="{ink}" stroke-width="{sw}"/>')
    if name:
        parts.append(text(ox + {"AND": 34, "OR": 35, "NOT": 27}[kind] * s, y + 3.4 * s, kind, size=round(9.5 * s), bold=True))
    return parts, ox + (74 + lead - 12) * s, [ty + k * s for k in ys]


def wire(d, on=False, w=5):
    return f'<path d="{d}" fill="none" stroke="{ON if on else OFF}" stroke-width="{w + 1 if on else w}" stroke-linejoin="round"/>'


def switch(x, y, on, w=74, h=110):
    """A wall switch: the top half pressed for on, the bottom half for off."""
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#f8fafc" stroke="{INK}" stroke-width="3"/>',
            f'<rect x="{x + w * .24:.0f}" y="{y + h * (.16 if on else .5):.0f}" width="{w * .52:.0f}" height="{h * .34:.0f}" rx="5" fill="{ON if on else "#64748b"}"/>',
            f'<rect x="{x + w * .24:.0f}" y="{y + h * .16:.0f}" width="{w * .52:.0f}" height="{h * .68:.0f}" rx="5" fill="none" stroke="{INK}" stroke-width="2.5"/>']


def lamp(x, y, on, r=36):
    """A light bulb with its middle at x, y."""
    c = LAMP if on else ("#e5e7eb", "#6b7280")
    rays = "".join(f'<path d="M{x + (r + 8) * a:.1f} {y + (r + 8) * b:.1f}L{x + (r + 21) * a:.1f} {y + (r + 21) * b:.1f}" stroke="#ca8a04" stroke-width="5" stroke-linecap="round"/>'
                   for a, b in ((0, -1), (.71, -.71), (-.71, -.71), (1, 0))) if on else ""   # no ray on the left, where the wire comes in
    return [rays, f'<rect x="{x - r * .36:.1f}" y="{y + r * .82:.1f}" width="{r * .72:.1f}" height="{r * .62:.1f}" rx="4" fill="#94a3b8" stroke="{INK}" stroke-width="2.5"/>',
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c[0]}" stroke="{c[1]}" stroke-width="3.5"/>',
            f'<path d="M{x - r * .3:.1f} {y + r * .5:.1f}L{x - r * .3:.1f} {y}L{x} {y + r * .25:.1f}L{x + r * .3:.1f} {y}L{x + r * .3:.1f} {y + r * .5:.1f}" fill="none" stroke="{c[1]}" stroke-width="3" stroke-linejoin="round"/>']


def bit(x, y, v, r=20):
    c = GREEN[1] if v else "#475569"
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' + text(x, y + r * .38, v, size=round(r * 1.15), bold=True, fill="#ffffff")


def tt(expr, x, y, cw=62, rh=44, size=24, marks=(), blank=False, work=()):
    """A truth table with its top left corner at x, y. marks: rows to colour. work: the expressions of working columns P, Q, R."""
    rows = values(expr)
    mid = [[int(bool(eval(re.sub(r"\b(AND|OR|NOT)\b", lambda m: m.group(1).lower(), w), {}, v))) for w in work] for v, _ in rows]
    names = list(rows[0][0]) + list("PQR"[:len(work)]) + ["X"]
    is_work = lambda k: len(rows[0][0]) <= k < len(names) - 1
    out = []
    for k, n in enumerate(names):
        last = k == len(names) - 1
        out.append(f'<rect x="{x + k * cw}" y="{y}" width="{cw}" height="{rh}" fill="{"#bfdbfe" if last else "#ddd6fe" if is_work(k) else "#e2e8f0"}" stroke="{LINE}" stroke-width="2"/>')
        out.append(text(x + (k + .5) * cw, y + rh * .68, n, size=size, bold=True))
    for r, (v, o) in enumerate(rows):
        for k, val in enumerate(list(v.values()) + mid[r] + [o]):
            last = k == len(names) - 1
            fill = "#fef3c7" if r in marks else "#dbeafe" if last else "#ede9fe" if is_work(k) else "#ffffff"
            out.append(f'<rect x="{x + k * cw}" y="{y + (r + 1) * rh}" width="{cw}" height="{rh}" fill="{fill}" stroke="{LINE}" stroke-width="2"/>')
            if not (blank and (last or is_work(k))):
                out.append(text(x + (k + .5) * cw, y + (r + 1.68) * rh, val, size=size, bold=last or is_work(k)))
    return out


def circuit(expr, x, y, s=1.5, row=None, gap=34, name=True, sw=3, tags=(), size=None, ins=None, ink=INK, out="X"):
    """A whole circuit drawn from its expression, as in an exam paper: letters on the left, right-angled wires, X on the right.
    x, y: the top left letter. row: the height between two letters. tags: ["A AND B"] writes P at that gate's output. ins: the order of the letters.
    Each letter is used once. Returns (parts, right edge, {expression: (output x, y)})."""
    row, size, parts, where = row or 34 * s, size or round(15 * s), [], {}
    t = tree(expr)
    letters = ins or re.findall(r"\b[A-Z]\b", expr)
    line = lambda d: parts.append(f'<path d="{d}" stroke="{ink}" stroke-width="{sw}" fill="none" stroke-linejoin="round"/>')
    depth = lambda t: 0 if isinstance(t, str) else 1 + max(depth(k) for k in t[1:])
    said = lambda t, inside=False: t if isinstance(t, str) else (("(%s)" if inside else "%s") % (f"NOT {said(t[1], True)}" if t[0] == "NOT" else f"{said(t[1], True)} {t[0]} {said(t[2], True)}"))
    wide = 76 * s
    col = lambda d: x + size * .7 + gap + (d - 1) * (wide + gap)

    def place(t):   # the point where the signal of this part leaves
        if isinstance(t, str):
            py = y + letters.index(t) * row
            parts.append(text(x, py + size * .36, t, size=size, bold=True))
            return x + size * .7, py
        kids = [place(k) for k in t[1:]]
        gy = sum(k[1] for k in kids) / len(kids)
        g, ox, pins = gate(t[0], col(depth(t)), gy, s, name=name, sw=sw, ink=ink)
        for (kx, ky), py in zip(kids, pins):
            mid = col(depth(t)) - gap * .5
            line(f"M{kx - .5:.1f} {ky:.1f}" + (f"H{mid:.1f}V{py:.1f}" if abs(ky - py) > .5 else "") + f"H{col(depth(t)) + 1:.1f}")
        parts.extend(g)
        where[said(t)] = (ox, gy)
        return ox, gy
    ox, gy = place(t)
    parts.append(text(ox + size * .65, gy + size * .36, out, size=size, bold=True))
    for letter, expr2 in zip("PQR", tags):
        px, py = where[expr2]
        parts.append(text(px + gap * .2, py - size * .4, letter, size=size, bold=True, fill=PURPLE[1]))
    return parts, ox + size * 1.1, where


def head(s):
    return text(320, 42, s, size=27, bold=True)


def write(name, title, parts):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.svg").write_text(svg(title, [p for p in parts if p]), encoding="utf-8")
    print("wrote", name)


def fridge(x, y, is_open):
    p = [f'<rect x="{x}" y="{y}" width="130" height="210" rx="10" fill="{"#fef9c3" if is_open else "#e2e8f0"}" stroke="{INK}" stroke-width="3"/>']
    if is_open:
        p += [f'<path d="M{x + 8} {y + k}H{x + 122}" stroke="#94a3b8" stroke-width="4"/>' for k in (80, 140)]
        p += [f'<rect x="{x + 22}" y="{y + 52}" width="18" height="26" rx="3" fill="#60a5fa"/><circle cx="{x + 84}" cy="{y + 126}" r="12" fill="#ef4444"/><rect x="{x + 28}" y="{y + 170}" width="60" height="28" rx="4" fill="#86efac"/>',
              f'<circle cx="{x + 65}" cy="{y + 22}" r="13" fill="#facc15" stroke="#a16207" stroke-width="3"/>',
              f'<path d="M{x + 130} {y}L{x + 184} {y + 24}V{y + 234}L{x + 130} {y + 210}Z" fill="#cbd5e1" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>']
    else:
        p += [f'<path d="M{x} {y + 70}H{x + 130}" stroke="{INK}" stroke-width="3"/><path d="M{x + 16} {y + 26}V{y + 54}M{x + 16} {y + 88}V{y + 136}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>']
    return p


def section_1():
    # 1. On and off
    parts = [head("Off is 0, on is 1")]
    for x, on, col in ((20, 0, GREY), (330, 1, GREEN)):
        parts += [box(x, 66, 290, 392, col), text(x + 145, 108, "On" if on else "Off", size=28, bold=True, fill=col[1]),
                  *switch(x + 36, 142, on), wire(f"M{x + 110} 197H{x + 172}", on), *lamp(x + 210, 197, on), text(x + 145, 414, on, size=130, bold=True, fill=GREEN[1] if on else "#475569")]
    write("switch-on-off", ALT["on-off"], parts)

    # 2. Input, circuit, output
    write("input-circuit-output", ALT["in-out"], [
        head("A signal goes in, and a signal comes out"),
        box(16, 90, 170, 280, BLUE), text(101, 128, "Input", size=27, bold=True, fill=BLUE[1]), *switch(64, 160, 1), text(101, 312, "A switch", size=22), text(101, 346, "A = 1", size=24, bold=True, mono=True),
        arrow("M192 215H238", width=6),
        box(246, 130, 148, 170, PURPLE), text(320, 208, "Circuit", size=27, bold=True, fill=PURPLE[1]), text(320, 242, "the signal", size=19), text(320, 266, "moves along", size=19),
        arrow("M400 215H446", width=6),
        box(454, 90, 170, 280, AMBER), text(539, 128, "Output", size=27, bold=True, fill=AMBER[1]), *lamp(539, 220, 1, 34), text(539, 312, "A lamp", size=22), text(539, 346, "X = 1", size=24, bold=True, mono=True),
        text(320, 424, "The input is what you change.", size=22, bold=True, fill=BLUE[1]), text(320, 456, "The output is what happens.", size=22, bold=True, fill=AMBER[1])])

    # 3. What a gate does
    parts = [head("What a logic gate does"), box(170, 76, 300, 316, PURPLE), text(320, 114, "Logic gate", size=26, bold=True, fill=PURPLE[1])]
    for k, (a, b) in enumerate((("1. Check", "the inputs"), ("2. Follow", "one rule"), ("3. Give", "the output"))):
        y = 134 + k * 84
        parts += [box(196, y, 248, 68, WHITE, rx=8, sw=2), text(320, y + 30, a, size=23, bold=True), text(320, y + 56, b, size=20)]
    parts += [arrow("M66 180H160", width=6), arrow("M66 290H160", width=6), text(38, 190, "A", size=32, bold=True), text(38, 300, "B", size=32, bold=True), arrow("M476 235H560", width=6), text(592, 246, "X", size=34, bold=True),
              text(320, 438, "X is always 1 or 0. Nothing else is possible.", size=22, bold=True, fill=PURPLE[1])]
    write("logic-gate-steps", ALT["gate-box"], parts)

    # 4. The fridge
    parts = [head("The light does the opposite of the door")]
    for x, is_open in ((20, 0), (330, 1)):
        parts += [box(x, 64, 290, 396, BLUE if is_open else GREY), *fridge(x + (50 if is_open else 80), 84, is_open),
                  text(x + 18, 362, "Door closed?", size=21, anchor="start"), text(x + 206, 362, "No" if is_open else "Yes", size=21, bold=True), bit(x + 256, 355, 1 - is_open),
                  text(x + 18, 424, "Light on?", size=21, anchor="start"), text(x + 206, 424, "Yes" if is_open else "No", size=21, bold=True), bit(x + 256, 417, is_open)]
    write("not-fridge", ALT["not-story"], parts)

    # 5. The NOT symbol
    g, ox, _ = gate("NOT", 130, 210, 4.6, sw=5)
    write("not-gate-symbol", ALT["not-symbol"], [
        head("The NOT gate symbol"), *g, text(100, 224, "A", size=42, bold=True), text(ox + 30, 224, "X", size=42, bold=True),
        text(70, 128, "Input", size=24, bold=True, fill=BLUE[1]), arrow("M78 138L96 176", color=BLUE[1], width=3),
        text(556, 128, "Output", size=24, bold=True, fill=AMBER[1]), arrow(f"M548 138L{ox + 32:.0f} 176", color=AMBER[1], width=3),
        text(240, 352, "A triangle", size=24, bold=True, fill=PURPLE[1]), arrow("M250 326L262 288", color=PURPLE[1], width=3),
        text(470, 330, "A small circle:", size=22, bold=True, fill=RED[1]), text(470, 358, "\u201cthe opposite\u201d", size=22, bold=True, fill=RED[1]), arrow("M438 306L400 240", color=RED[1], width=3),
        box(180, 392, 280, 62, GREY), text(320, 433, "X = NOT A", size=32, bold=True, mono=True)])

    # 6. Parts of a truth table
    write("truth-table-parts", ALT["table-parts"], [
        head("The truth table for X = NOT A"), *tt("NOT A", 220, 130, cw=100, rh=74, size=38),
        text(250, 84, "Input", size=24, bold=True, fill=BLUE[1]), arrow("M258 94L266 122", color=BLUE[1], width=3), text(392, 84, "Output", size=24, bold=True, fill=AMBER[1]), arrow("M384 94L376 122", color=AMBER[1], width=3),
        text(530, 234, "When A is 0,", size=22), text(530, 262, "X is 1", size=22, bold=True), text(530, 308, "When A is 1,", size=22), text(530, 336, "X is 0", size=22, bold=True),
        text(110, 250, "Row 1", size=24, bold=True, fill=PURPLE[1]), arrow("M154 242H208", color=PURPLE[1], width=3), text(110, 324, "Row 2", size=24, bold=True, fill=PURPLE[1]), arrow("M154 316H208", color=PURPLE[1], width=3),
        text(320, 408, "Each row is one possible input.", size=23, bold=True, fill=PURPLE[1]), text(320, 442, "A can only be 0 or 1, so there are 2 rows.", size=22)])

    # 7. The microwave
    write("and-microwave", ALT["and-story"], [
        head("Both checks must be true"),
        f'<rect x="150" y="68" width="340" height="180" rx="14" fill="#334155" stroke="{INK}" stroke-width="3"/><rect x="170" y="88" width="216" height="140" rx="8" fill="#fef3c7" stroke="#94a3b8" stroke-width="3"/>'
        '<ellipse cx="278" cy="200" rx="66" ry="10" fill="#cbd5e1"/><path d="M238 196a40 34 0 0 0 80 0z" fill="#fb923c" stroke="#9a3412" stroke-width="3"/><path d="M262 178q-9 -13 0 -26t0 -26M292 178q-9 -13 0 -26t0 -26" fill="none" stroke="#b45309" stroke-width="4"/>'
        f'<rect x="404" y="90" width="68" height="34" rx="4" fill="#0f172a"/>' + text(438, 114, "1:30", size=20, bold=True, mono=True, fill="#86efac") +
        f'<rect x="404" y="182" width="68" height="42" rx="6" fill="{ON}"/>' + text(438, 210, "Start", size=21, bold=True, fill="#ffffff"),
        box(20, 272, 290, 74, BLUE), text(36, 318, "Door closed?", size=22, bold=True, anchor="start"), text(224, 318, "D =", size=22, bold=True, mono=True), bit(276, 310, 1),
        box(330, 272, 290, 74, BLUE), text(346, 318, "Start pressed?", size=22, bold=True, anchor="start"), text(540, 318, "S =", size=22, bold=True, mono=True), bit(590, 310, 1),
        arrow("M165 350V374H270V392", width=4), arrow("M475 350V374H370V392", width=4),
        box(150, 398, 340, 66, GREEN), text(170, 439, "The microwave starts", size=21, bold=True, anchor="start"), text(424, 439, "X =", size=22, bold=True, mono=True), bit(471, 431, 1, 16)])

    # 8. Four rows
    parts = [head("Two inputs, four rows")]
    cols = (("A", 200), ("B", 300))
    for n, x in cols:
        parts += [f'<rect x="{x}" y="70" width="100" height="60" fill="#e2e8f0" stroke="{LINE}" stroke-width="2.5"/>', text(x + 50, 112, n, size=34, bold=True)]
    for r in range(4):
        y = 130 + r * 66
        for k, (n, x) in enumerate(cols):
            v = r >> (1 - k) & 1
            parts += [f'<rect x="{x}" y="{y}" width="100" height="66" fill="{"#dcfce7" if v else "#ffffff"}" stroke="{LINE}" stroke-width="2.5"/>', text(x + 50, y + 46, v, size=36, bold=True)]
        parts += [text(110, y + 42, f"Row {r + 1}", size=23, bold=True, fill=PURPLE[1]), arrow(f"M412 {y + 33}H458", width=4), text(530, y + 43, f"{r >> 1 & 1}{r & 1} is {r}", size=28, bold=True, mono=True)]
    parts += [text(320, 432, "Count up in binary: 0, 1, 2, 3.", size=24, bold=True, fill=PURPLE[1]), text(320, 463, "Then you never miss a row.", size=22)]
    write("four-rows", ALT["four-rows"], parts)

    # 9. The doorbells
    hand = lambda x, y: f'<path d="M{x} {y}l-26 -9a7 7 0 0 0 -4 13l22 9M{x} {y}v34h40v-40q-14 -14 -40 6z" fill="#fcd9b6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
    write("or-doorbell", ALT["or-story"], [
        head("One press is enough"),
        f'<path d="M210 142L320 70L430 142" fill="#fca5a5" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><rect x="228" y="142" width="184" height="128" fill="#fef3c7" stroke="{INK}" stroke-width="3"/>',
        f'<path d="M320 160a28 28 0 0 1 28 28v22l9 13H283l9 -13v-22a28 28 0 0 1 28 -28z" fill="#facc15" stroke="#a16207" stroke-width="3.5" stroke-linejoin="round"/><circle cx="320" cy="231" r="7" fill="#a16207"/>'
        '<path d="M268 168q-11 20 0 40M372 168q11 20 0 40" fill="none" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>',
        f'<rect x="74" y="150" width="50" height="76" rx="8" fill="#e2e8f0" stroke="{INK}" stroke-width="3"/><circle cx="99" cy="188" r="14" fill="{ON}" stroke="{INK}" stroke-width="3"/>', hand(146, 190), wire("M124 164H226", True, 4),
        f'<rect x="516" y="150" width="50" height="76" rx="8" fill="#e2e8f0" stroke="{INK}" stroke-width="3"/><circle cx="541" cy="188" r="14" fill="#94a3b8" stroke="{INK}" stroke-width="3"/>', wire("M514 164H414", False, 4),
        box(20, 290, 290, 70, BLUE), text(36, 333, "Front pressed?", size=21, bold=True, anchor="start"), text(226, 333, "F =", size=22, bold=True, mono=True), bit(278, 325, 1),
        box(330, 290, 290, 70, GREY), text(346, 333, "Back pressed?", size=21, bold=True, anchor="start"), text(536, 333, "B =", size=22, bold=True, mono=True), bit(588, 325, 0),
        arrow("M165 364V384H280V400", width=4), arrow("M475 364V384H360V400", width=4),
        box(180, 406, 280, 62, GREEN), text(200, 445, "The bell rings", size=22, bold=True, anchor="start"), text(388, 445, "X =", size=22, bold=True, mono=True), bit(438, 437, 1, 17)])

    # 10. AND and OR tables
    parts = [head("AND and OR: two rows are different")]
    for x, k, rule in ((40, "AND", "both must be 1"), (350, "OR", "one is enough")):
        parts += [text(x + 125, 98, f"A {k} B", size=28, bold=True, mono=True), text(x + 125, 128, rule, size=21, fill=LINE), *tt(f"A {k} B", x + 5, 146, cw=80, rh=50, size=27, marks=(1, 2))]
    parts += [box(60, 414, 40, 32, ("#fef3c7", LINE), rx=4, sw=2), text(116, 438, "Only rows 01 and 10 are different.", size=23, bold=True, anchor="start")]
    write("and-or-tables", ALT["and-or"], parts)

    # 11. Three symbols
    parts = [head("Three gates, three shapes")]
    for k, (n, a, b, col) in enumerate((("AND", "Flat back", "Round front", BLUE), ("OR", "Curved back", "Pointed front", GREEN), ("NOT", "Triangle", "Small circle", PURPLE))):
        y = 66 + k * 134
        g, _, _ = gate(n, 60, y + 60, 2.3, name=False, sw=4)
        parts += [box(20, y, 600, 120, (col[0], col[1])), *g, text(290, y + 74, n, size=36, bold=True, fill=col[1]), text(390, y + 52, a, size=25, bold=True, anchor="start"), text(390, y + 88, b, size=25, bold=True, anchor="start")]
    write("three-symbols", ALT["symbols"], parts)

    # 12. From a story to a circuit
    g, ox, ys = gate("AND", 340, 408, 1.9, sw=3.5)
    write("story-to-circuit", ALT["read-story"], [
        head("From a story to a circuit"),
        box(20, 64, 600, 108, AMBER), text(40, 98, "1. Underline the key word", size=23, bold=True, anchor="start", fill=AMBER[1]),
        text(40, 144, "The light is on when it is dark", size=23, anchor="start"), text(388, 144, "and", size=25, bold=True, fill=RED[1]), '<path d="M364 153H412" stroke="#b91c1c" stroke-width="4"/>', text(424, 144, "someone moves.", size=23, anchor="start"),
        box(20, 186, 600, 128, BLUE), text(40, 220, "2. Give each input a letter", size=23, bold=True, anchor="start", fill=BLUE[1]),
        text(40, 260, "D = 1 when it is dark", size=23, anchor="start"), text(40, 294, "M = 1 when someone moves", size=23, anchor="start"),
        box(20, 328, 600, 138, GREEN), text(40, 362, "3. Pick the gate", size=23, bold=True, anchor="start", fill=GREEN[1]), text(40, 404, "\u201cand\u201d means AND", size=23, anchor="start"), text(40, 444, "X = D AND M", size=25, bold=True, mono=True, anchor="start"),
        *g, text(322, ys[0] + 9, "D", size=26, bold=True), text(322, ys[1] + 9, "M", size=26, bold=True), text(ox + 18, 417, "X", size=26, bold=True)])


def section_2():
    import make_logic_section2   # noqa: F401  (adds its alt text to ALT)
    mono = lambda x, y, t, size=26, **m: text(x, y, t, size=size, bold=True, mono=True, **m)

    # 1. The car: L closed, R open
    def car(x, y):
        door = lambda dx, is_open: (f'<path d="M{x + dx} {y + 74}l{"-46 34" if dx < 60 else "46 34"}" stroke="{RED[1]}" stroke-width="9" stroke-linecap="round"/>' if is_open else
                                    f'<path d="M{x + dx} {y + 74}v56" stroke="{ON}" stroke-width="9" stroke-linecap="round"/>')
        return [f'<rect x="{x}" y="{y}" width="120" height="206" rx="34" fill="#bfdbfe" stroke="{INK}" stroke-width="3.5"/>',
                f'<path d="M{x + 18} {y + 62}q42 -20 84 0l-9 26h-66zM{x + 26} {y + 160}h68l6 20q-40 12 -80 0z" fill="#475569"/><rect x="{x + 28}" y="{y + 92}" width="64" height="64" rx="8" fill="#93c5fd" stroke="{INK}" stroke-width="2.5"/>',
                f'<circle cx="{x + 24}" cy="{y + 14}" r="8" fill="#facc15"/><circle cx="{x + 96}" cy="{y + 14}" r="8" fill="#facc15"/>', door(2, False), door(118, True)]
    g1, o1, y1 = gate("AND", 250, 372, 2.0, sw=3.5)
    g2, o2, _ = gate("NOT", o1 + 10, 372, 2.0, sw=3.5)
    write("car-door-beep", ALT["car-doors"], [
        head("Not both closed, so the car beeps"), *car(260, 70),
        box(20, 110, 190, 96, GREEN), text(115, 146, "Left door closed", size=21, bold=True), mono(88, 186, "L ="), bit(144, 177, 1),
        box(430, 110, 190, 96, RED), text(525, 146, "Right door open", size=21, bold=True), mono(498, 186, "R ="), bit(554, 177, 0),
        mono(170, y1[0] - 2, "L"), bit(208, y1[0] - 10, 1, 17), wire(f"M225 {y1[0] - 10:.0f}H238V{y1[0]:.0f}H252", True, 3), mono(170, y1[1] + 20, "R"), bit(208, y1[1] + 11, 0, 17), wire(f"M225 {y1[1] + 11:.0f}H238V{y1[1]:.0f}H252", False, 3),
        *g1, f'<path d="M{o1 - 1:.0f} 372H{o1 + 12:.0f}" stroke="{INK}" stroke-width="3.5"/>', bit(o1 + 5, 346, 0, 14), *g2, bit(o2 + 20, 372, 1), text(o2 + 20, 418, "Beep!", size=22, bold=True, fill=RED[1]),
        text(320, 460, "AND gives 0. NOT changes it to 1.", size=23, bold=True, fill=PURPLE[1])])

    # 2. Two gates and P
    c, _, at = circuit("NOT (A AND B)", 62, 164, 2.7, row=64, gap=40, sw=4, size=36)
    px, py = at["A AND B"]
    write("join-two-gates", ALT["two-gates"], [
        head("The output of AND is the input of NOT"), *c, f'<circle cx="{px + 20:.0f}" cy="{py:.0f}" r="7" fill="{PURPLE[1]}"/>', text(px + 20, py - 74, "P", size=40, bold=True, fill=PURPLE[1]), arrow(f"M{px + 20:.0f} {py - 64:.0f}V{py - 16:.0f}", color=PURPLE[1], width=4),
        box(20, 300, 290, 70, PURPLE), mono(165, 344, "P = A AND B"), box(330, 300, 290, 70, BLUE), mono(475, 344, "X = NOT P"),
        text(165, 404, "First gate", size=23, bold=True, fill=PURPLE[1]), text(475, 404, "Second gate", size=23, bold=True, fill=BLUE[1]), mono(320, 454, "X = NOT (A AND B)", 30)])

    # 3. The working column
    write("working-column", ALT["work-column"], [
        head("Fill in P first, then X"), *tt("NOT (A AND B)", 176, 142, cw=72, rh=52, size=28, work=["A AND B"]),
        text(270, 92, "Step 1", size=24, bold=True, fill=PURPLE[1]), arrow("M290 102L346 134", color=PURPLE[1], width=4), text(508, 92, "Step 2", size=24, bold=True, fill=BLUE[1]), arrow("M488 102L440 134", color=BLUE[1], width=4),
        box(20, 416, 290, 50, PURPLE), mono(165, 450, "P = A AND B", 25), box(330, 416, 290, 50, BLUE), mono(475, 450, "X = NOT P", 25)])

    # 4. Brackets first
    parts = [head("Work out the brackets first")]
    for y, before, mid, after, first, then in ((66, "NOT ", "(A AND B)", "", "A AND B", "NOT"), (270, "", "(NOT A)", " AND B", "NOT A", "AND")):
        whole, cw = before + mid + after, 24.2
        x0 = 320 - len(whole) * cw / 2
        bx = x0 + len(before) * cw
        parts += [box(20, y, 600, 186, GREY), f'<rect x="{bx - 5:.0f}" y="{y + 18}" width="{len(mid) * cw + 10:.0f}" height="58" rx="8" fill="{PURPLE[0]}" stroke="{PURPLE[1]}" stroke-width="3.5"/>',
                  text(f"{x0:.1f}", y + 62, whole, size=44, bold=True, mono=True, anchor="start").replace(" xml:space", f' textLength="{len(whole) * cw:.0f}" xml:space'),
                  box(60, y + 104, 240, 62, PURPLE), text(180, y + 144, f"1. {first}", size=26, bold=True, fill=PURPLE[1]), arrow(f"M308 {y + 135}H352", width=5), box(362, y + 104, 218, 62, BLUE), text(471, y + 144, f"2. {then}", size=26, bold=True, fill=BLUE[1])]
    write("brackets-first", ALT["brackets"], parts)

    # 5. NOT in two places
    parts = [head("Same gates, different output")]
    for x, e in ((14, "NOT (A AND B)"), (326, "(NOT A) AND B")):
        c, _, _ = circuit(e, x + 26, 146, 1.25, row=44, gap=18, sw=3, size=24, name=False)
        parts += [box(x, 62, 300, 400, WHITE), mono(x + 150, 102, e, 24), *c, *tt(e, x + 66, 232, cw=56, rh=43, size=24)]
    write("not-in-two-places", ALT["not-place"], parts)

    # 6. The hotel sign
    parts = [head("Nobody inside, so the sign is on")]
    for x, g, col in ((20, 0, GREEN), (330, 1, GREY)):
        x_on = 1 - g
        parts += [box(x, 62, 290, 398, col), f'<rect x="{x + 90}" y="128" width="110" height="170" rx="4" fill="#d6b48a" stroke="{INK}" stroke-width="3.5"/><circle cx="{x + 182}" cy="216" r="7" fill="#a16207" stroke="{INK}" stroke-width="2"/>',
                  f'<rect x="{x + 85}" y="76" width="120" height="42" rx="6" fill="{ON if x_on else "#475569"}" stroke="{INK}" stroke-width="3"/>', text(x + 145, 106, "Free", size=26, bold=True, fill="#ffffff" if x_on else "#cbd5e1")]
        if g:
            parts.append(f'<circle cx="{x + 138}" cy="174" r="17" fill="#fcd9b6" stroke="{INK}" stroke-width="3"/><path d="M{x + 106} 298v-60q0 -42 32 -42t32 42v60z" fill="#60a5fa" stroke="{INK}" stroke-width="3"/>')
        for k, (label, v) in enumerate((("Guest inside?  G", g), ("Cleaner inside?  C", 0), ("Sign on?  X", x_on))):
            parts += [text(x + 226, 340 + k * 46, label, size=22, bold=k == 2, anchor="end"), bit(x + 256, 332 + k * 46, v, 18)]
    write("hotel-free-sign", ALT["hotel-sign"], parts)

    # 7. NOT on one input
    c, _, at = circuit("A OR (NOT B)", 60, 150, 2.6, row=118, gap=42, sw=4, size=36)
    nx, ny = at["NOT B"]
    write("not-on-one-input", ALT["not-one"], [
        head("The NOT gate changes B only"), *c, text(nx + 6, ny + 38, "P", size=32, bold=True, fill=PURPLE[1]),
        text(176, 128, "A does not change", size=22, bold=True, fill=GREEN[1]), text(176, 354, "B becomes the opposite", size=22, bold=True, fill=PURPLE[1]),
        box(20, 384, 290, 62, PURPLE), mono(165, 424, "P = NOT B"), box(330, 384, 290, 62, BLUE), mono(475, 424, "X = A OR P")])

    # 8. The roller coaster
    cart = "".join(f'<g transform="translate({x} {y}) rotate({r})"><rect x="-34" y="-34" width="68" height="28" rx="9" fill="{c}" stroke="{INK}" stroke-width="3"/><circle cx="-16" cy="-46" r="11" fill="#fcd9b6" stroke="{INK}" stroke-width="2.5"/><circle cx="16" cy="-46" r="11" fill="#fcd9b6" stroke="{INK}" stroke-width="2.5"/><circle cx="-20" cy="-3" r="6" fill="{INK}"/><circle cx="20" cy="-3" r="6" fill="{INK}"/></g>' for x, y, r, c in ((92, 232, 0, "#ef4444"), (168, 232, 0, "#f59e0b")))
    parts = [head("All three checks must be true"), f'<path d="M30 236H210C290 236 300 92 372 92S450 236 520 236S580 160 612 150" fill="none" stroke="{RED[1]}" stroke-width="8"/>',
             "".join(f'<path d="M{x} {y}V262" stroke="{LINE}" stroke-width="5"/>' for x, y in ((60, 240), (130, 240), (200, 240), (310, 154), (372, 98), (430, 156), (520, 240), (590, 166))), cart]
    for k, (t, n) in enumerate((("Belt closed", "B"), ("Bar down", "D"), ("Start pressed", "S"))):
        parts += [box(20 + k * 204, 276, 192, 92, BLUE), text(116 + k * 204, 310, t, size=22, bold=True), mono(92 + k * 204, 350, n + " ="), bit(144 + k * 204, 342, 1, 18)]
    parts += [arrow("M320 372V392", width=5), box(170, 400, 300, 64, GREEN), text(188, 441, "The ride starts", size=24, bold=True, anchor="start"), mono(396, 441, "X ="), bit(444, 432, 1, 18)]
    write("coaster-three-checks", ALT["coaster"], parts)

    # 9. Eight rows
    parts = [head("Three inputs, eight rows")]
    for k, n in enumerate("ABC"):
        parts += [f'<rect x="{180 + k * 84}" y="62" width="84" height="42" fill="#e2e8f0" stroke="{LINE}" stroke-width="2.5"/>', text(222 + k * 84, 93, n, size=28, bold=True)]
        for r in range(8):
            v = r >> (2 - k) & 1
            parts += [f'<rect x="{180 + k * 84}" y="{104 + r * 40}" width="84" height="40" fill="{"#bbf7d0" if v else "#ffffff"}" stroke="{LINE}" stroke-width="2.5"/>', text(222 + k * 84, 134 + r * 40, v, size=27, bold=True)]
    for r in range(8):
        parts += [text(110, 133 + r * 40, f"Row {r + 1}", size=22, bold=True, fill=PURPLE[1]), mono(532, 134 + r * 40, f"{r:03b} is {r}", 25)]
    write("eight-rows", ALT["eight-rows"], parts + [text(320, 460, "Count up in binary, from 0 to 7.", size=24, bold=True, fill=PURPLE[1])])

    # 10. Doubling
    parts = [head("One more input, two times the rows")]
    for x, k, w in ((24, 1, 150), (226, 2, 160), (438, 3, 178)):
        n, rh = 2 ** k, 37
        cw = {1: 60, 2: 52, 3: 46}[k]
        x0 = x + w / 2 - k * cw / 2
        parts += [text(x + w / 2, 88, f"{k} input{'s' if k > 1 else ''}", size=24, bold=True, fill=BLUE[1])]
        for r in range(n):
            for j in range(k):
                v = r >> (k - 1 - j) & 1
                parts += [f'<rect x="{x0 + j * cw:.0f}" y="{104 + r * rh}" width="{cw}" height="{rh}" fill="{"#bbf7d0" if v else "#ffffff"}" stroke="{LINE}" stroke-width="2.5"/>', text(x0 + (j + .5) * cw, 131 + r * rh, v, size=24, bold=True)]
        parts += [text(x + w / 2, 440, f"{n} rows", size=27, bold=True, fill=PURPLE[1])]
    for x in (184, 398):
        parts += [text(x + 14, 166, "\u00d7 2", size=26, bold=True, fill=AMBER[1]), arrow(f"M{x - 8} 184H{x + 34}", color=AMBER[1], width=5)]
    write("rows-double", ALT["doubling"], parts)

    # 11. Moving the brackets
    parts = [head("Same gates, different brackets")]
    for y, e, first in ((62, "(A AND B) OR C", "AND first"), (268, "A AND (B OR C)", "OR first")):
        c, _, _ = circuit(e, 46, y + 78, 1.75, row=40, gap=26, sw=3.2, size=26)
        out = [o for _, o in values(e)]
        parts += [box(16, y, 608, 196, WHITE), mono(36, y + 38, e, 27, anchor="start"), text(400, y + 38, first, size=24, bold=True, fill=PURPLE[1], anchor="start"), *c,
                  *(p for k, v in enumerate(out) for p in (f'<rect x="{442 + k % 4 * 42}" y="{y + 86 + k // 4 * 40}" width="42" height="40" fill="{"#bbf7d0" if v else "#ffffff"}" stroke="{LINE}" stroke-width="2"/>', text(463 + k % 4 * 42, y + 115 + k // 4 * 40, v, size=25, bold=True))),
                  text(526, y + 74, "X, row by row", size=20, bold=True), text(526, y + 187, f"{sum(out)} rows give 1", size=20, bold=True, fill=GREEN[1])]
    write("move-the-brackets", ALT["move"], parts)

    # 12. A story with brackets
    c, _, _ = circuit("(K OR C) AND G", 330, 368, 1.15, row=36, gap=18, sw=3, size=24, name=False)
    write("story-with-brackets", ALT["story-brackets"], [
        head("Find the part that belongs together"),
        box(20, 62, 600, 128, AMBER), text(40, 98, "The chest opens with", size=24, anchor="start"), f'<rect x="276" y="70" width="252" height="40" rx="8" fill="#ffffff" stroke="{PURPLE[1]}" stroke-width="4"/>',
        text(402, 98, "the key or the code,", size=24, bold=True, fill=PURPLE[1]), text(40, 138, "but only if the guard is away.", size=24, anchor="start"), text(40, 174, "K = key, C = code, G = guard away", size=21, bold=True, anchor="start"),
        box(20, 206, 600, 56, PURPLE), text(40, 243, "1. The marked part goes in brackets:", size=22, bold=True, anchor="start"), mono(530, 243, "(K OR C)", 24, fill=PURPLE[1]),
        box(20, 276, 600, 56, BLUE), text(40, 313, "2. \u201conly if\u201d means both, so add:", size=22, bold=True, anchor="start"), mono(510, 313, "AND G", 24, fill=BLUE[1]),
        box(20, 346, 600, 116, GREEN), mono(40, 414, "(K OR C) AND G", 26, anchor="start"), *c])


if __name__ == "__main__":
    section_1()
    section_2()
