"""Draws the SVG diagrams for Logic Gates Basic into images/logic-course/. Run: python3 scripts/make_logic_diagrams.py
Same look and helpers as the other courses: white background, Arial, 640 x 480, text 18px or larger. The alt text and the <title> come from
ALT in the section script. Add a function for each new section. New file names only (browser cache). gate(), switch() and lamp() are also
used by the section pictures and the worksheets."""
import atexit
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, GREY, BLUE, PURPLE, GREEN, AMBER, RED, WHITE, svg, text as _text, box, arrow   # noqa: E402
from make_logic_section1 import ALT, run, tree, values   # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "logic-course"
ON, OFF = "#16a34a", "#94a3b8"
LAMP = ("#facc15", "#a16207")
# The shapes in js/logic-gates.js and js/logic-course.js, in a 74 x 50 box: body, where the inputs meet it, where the output leaves, the small circle
SHAPES = {"AND": ("M12 5H40A20 20 0 0 1 40 45H12Z", 12, 60, None), "OR": ("M10 5Q24 25 10 45Q42 45 62 25Q42 5 10 5Z", 14.5, 62, None), "NOT": ("M14 6L52 25L14 44Z", 14, 60, 56),
          "NAND": ("M10 5H36A20 20 0 0 1 36 45H10Z", 10, 64, 60), "NOR": ("M9 5C17 16 17 34 9 45H24C39 45 50 37 56 25C50 13 39 5 24 5Z", 13.5, 64, 60),
          "XOR": ("M17 5C25 16 25 34 17 45H32C47 45 58 37 64 25C58 13 47 5 32 5ZM10 5C18 16 18 34 10 45C18 34 18 16 10 5Z", 14.5, 64, None)}   # XOR: the last part is the extra line at its back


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
        mid, big = {"AND": (35, 12.5), "OR": (36, 13), "NOT": (27, 9.8), "NAND": (32, 11.5), "NOR": (34, 11.5), "XOR": (40, 11.5)}[kind]
        parts.append(text(f"{ox + mid * s:.1f}", f"{y + big * .36 * s:.1f}", kind, size=round(big * s, 1), bold=True))
    return parts, ox + (74 + lead - 12) * s, [ty + k * s for k in ys]


def wire(d, on=False, w=5):
    return f'<path d="{d}" fill="none" stroke="{ON if on else OFF}" stroke-width="{w + 1 if on else w}" stroke-linejoin="round"/>'


def switch(x, y, on, w=74, h=110):
    """A wall switch: the top half pressed for on, the bottom half for off."""
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#e2e8f0" stroke="{INK}" stroke-width="3"/><circle cx="{x + w / 2}" cy="{y + h * .08:.1f}" r="2.6" fill="#64748b"/><circle cx="{x + w / 2}" cy="{y + h * .92:.1f}" r="2.6" fill="#64748b"/><rect x="{x + w * .24:.0f}" y="{y + h * .16:.0f}" width="{w * .52:.0f}" height="{h * .68:.0f}" rx="5" fill="#ffffff"/>',
            f'<rect x="{x + w * .24:.0f}" y="{y + h * (.16 if on else .5):.0f}" width="{w * .52:.0f}" height="{h * .34:.0f}" rx="5" fill="{ON if on else "#64748b"}"/>',
            f'<rect x="{x + w * .24:.0f}" y="{y + h * .16:.0f}" width="{w * .52:.0f}" height="{h * .68:.0f}" rx="5" fill="none" stroke="{INK}" stroke-width="2.5"/>']


def lamp(x, y, on, r=36):
    """A light bulb with its middle at x, y."""
    c = LAMP if on else ("#e5e7eb", "#6b7280")
    rays = "".join(f'<path d="M{x + (r + 8) * a:.1f} {y + (r + 8) * b:.1f}L{x + (r + 21) * a:.1f} {y + (r + 21) * b:.1f}" stroke="#ca8a04" stroke-width="5" stroke-linecap="round"/>'
                   for a, b in ((0, -1), (.71, -.71), (-.71, -.71), (1, 0))) if on else ""   # no ray on the left, where the wire comes in
    glow = f'<circle cx="{x}" cy="{y}" r="{r + 9}" fill="#fde047" opacity=".35"/>' if on else ""
    k = r * .62   # where the glass meets the cap
    return [glow, rays, f'<rect x="{x - r * .38:.1f}" y="{y + r * .95:.1f}" width="{r * .76:.1f}" height="{r * .5:.1f}" rx="{r * .1:.1f}" fill="#94a3b8" stroke="{INK}" stroke-width="2.5"/><path d="M{x - r * .38:.1f} {y + r * 1.12:.1f}h{r * .76:.1f}M{x - r * .38:.1f} {y + r * 1.28:.1f}h{r * .76:.1f}" stroke="{INK}" stroke-width="1.8"/>',
            f'<path d="M{x - r * .4:.1f} {y + r:.1f}Q{x - r * .42:.1f} {y + r * .84:.1f} {x - k:.1f} {y + r * .66:.1f}A{r * .92:.1f} {r * .92:.1f} 0 1 1 {x + k:.1f} {y + r * .66:.1f}Q{x + r * .42:.1f} {y + r * .84:.1f} {x + r * .4:.1f} {y + r:.1f}Z" fill="{c[0]}" stroke="{c[1]}" stroke-width="3" stroke-linejoin="round"/><path d="M{x - r * .6:.1f} {y - r * .1:.1f}A{r * .6:.1f} {r * .6:.1f} 0 0 1 {x - r * .15:.1f} {y - r * .6:.1f}" fill="none" stroke="#ffffff" stroke-width="{max(2, r * .11):.1f}" stroke-linecap="round" opacity=".8"/>',
            f'<path d="M{x - r * .3:.1f} {y + r * .5:.1f}L{x - r * .3:.1f} {y}L{x} {y + r * .25:.1f}L{x + r * .3:.1f} {y}L{x + r * .3:.1f} {y + r * .5:.1f}" fill="none" stroke="{c[1]}" stroke-width="3" stroke-linejoin="round"/>']


def bit(x, y, v, r=20):
    c = GREEN[1] if v else "#475569"
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' + text(x, y + r * .38, v, size=round(r * 1.15), bold=True, fill="#ffffff")


GRID = 'stroke="#94a3b8" stroke-width="1.5"'   # the lines between the cells of a table


def frame(x, y, w, h, top):
    """The edge of a table, and a stronger line under its headings."""
    return (f'<path d="M{x} {y + top}H{x + w}" stroke="{LINE}" stroke-width="2.5"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="none" stroke="{LINE}" stroke-width="3"/>')


def tt(expr, x, y, cw=62, rh=44, size=24, marks=(), blank=False, work=(), outs=("X",)):
    """A truth table with its top left corner at x, y. marks: rows to colour. work: the expressions of working columns P, Q, R.
    outs: ("C", "S") when expr is a list with one expression for each output."""
    exprs = [expr] if isinstance(expr, str) else expr
    rows = [(v, [run(tree(e), v) for e in exprs]) for v, _ in values(" ".join(exprs) if len(exprs) == 1 else "(" + ") AND (".join(exprs) + ")")]
    mid = [[run(tree(w), v) for w in work] for v, _ in rows]
    names = list(rows[0][0]) + list("PQR"[:len(work)]) + list(outs)
    is_work = lambda k: len(rows[0][0]) <= k < len(names) - len(outs)
    out = []
    for k, n in enumerate(names):
        last = k >= len(names) - len(outs)
        out.append(f'<rect x="{x + k * cw}" y="{y}" width="{cw}" height="{rh}" fill="{"#bfdbfe" if last else "#ddd6fe" if is_work(k) else "#e2e8f0"}" stroke="{LINE}" stroke-width="2"/>')
        out.append(text(x + (k + .5) * cw, y + rh * .68, n, size=size, bold=True))
    for r, (v, o) in enumerate(rows):
        for k, val in enumerate(list(v.values()) + mid[r] + o):
            last = k >= len(names) - len(outs)
            fill = "#fef3c7" if r in marks else "#dbeafe" if last else "#ede9fe" if is_work(k) else "#ffffff"
            out.append(f'<rect x="{x + k * cw}" y="{y + (r + 1) * rh}" width="{cw}" height="{rh}" fill="{fill}" stroke="{LINE}" stroke-width="2"/>')
            if not (blank and (last or is_work(k))):
                out.append(text(x + (k + .5) * cw, y + (r + 1.68) * rh, val, size=size, bold=last or is_work(k)))
    out = [c.replace(f'stroke="{LINE}" stroke-width="2"', GRID) for c in out]
    return out[:-1] + [out[-1] + frame(x, y, len(names) * cw, (len(rows) + 1) * rh, rh)]   # still two shapes for each cell, for table_stages()


HALO = '<text stroke="#ffffff" stroke-width="6" stroke-linejoin="round" paint-order="stroke"'   # a white edge, so a letter on a wire is easy to read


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
        pair = len(t) == 3 and all(isinstance(k, str) for k in t[1:]) and abs(letters.index(t[1]) - letters.index(t[2])) == 1
        if pair:   # two letters of one gate stand in front of its two pins, so the wires are straight
            gy = y + (letters.index(t[1]) + letters.index(t[2])) / 2 * row
            kids = [(x + size * .7, gy + (10 if letters.index(k) > letters.index(o) else -10) * s) for k, o in ((t[1], t[2]), (t[2], t[1]))]
            parts.extend(text(x, round(ky + size * .36, 1), k, size=min(size, round(19 * s)), bold=True) for (_, ky), k in zip(kids, t[1:]))
        else:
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
        parts.append(text(px + gap * .2, py - size * .4, letter, size=size, bold=True, fill=PURPLE[1]).replace("<text", HALO))
    return parts, ox + size * 1.1, where


def split_circuit(expr, x, y, s=1.0, ins=None, room=0, name=True, sw=3, size=None, tags=(), ink=INK, out="X"):
    """circuit() for an expression that uses an input more than once (Section 4 on). One letter, one wire that splits, and a dot at every join.
    The places come from the build board (scripts/logic_layout.js). x, y: the top left corner. room: the width to fill, in board pixels.
    Returns (parts, right edge, {expression: (output x, y)}, bottom edge, the dots, {letter: (x, y)})."""
    order = list(ins or sorted(set(re.findall(r"\b[A-Z]\b", expr))))
    m = json.loads(subprocess.run(["node", str(Path(__file__).with_name("logic_layout.js")), json.dumps([expr, order, room])], capture_output=True, text=True, check=True).stdout)
    edges = [p["y"] + k * (12 if p["type"] in ("in", "out") else 26) for p in m["parts"] for k in (-1, 1)] + [float(v) for w in m["wires"] for v in re.findall(r"V([\d.]+)", w["d"])]
    X, Y, size = lambda v: x + (v - 8) * s, lambda v: y + (v - min(edges)) * s, size or round(20 * s)
    parts, where, letters = [], {}, {}
    for w in m["wires"]:   # the board's path, moved and made bigger. A gate's two pins are 10 * 1.2 * s from its middle in both drawings
        d = re.sub(r"([MHV])([\d.]+)(?: ([\d.]+))?", lambda k: f"M{X(float(k[2])):.1f} {Y(float(k[3])):.1f}" if k[1] == "M" else f"H{X(float(k[2])):.1f}" if k[1] == "H" else f"V{Y(float(k[2])):.1f}", w["d"])
        parts.append(f'<path d="{d}" stroke="{ink}" stroke-width="{sw}" fill="none" stroke-linejoin="round"/>')
    dots = [(X(d["x"]), Y(d["y"])) for d in m["dots"]]
    parts += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{sw * 1.9:.1f}" fill="{ink}"/>' for a, b in dots]
    right = 0
    for p in m["parts"]:
        px, py = X(p["x"]), Y(p["y"])
        if p["type"] == "in":
            parts.append(text(round(px + 34 * s, 1), round(py + size * .36, 1), p["id"], size=size, bold=True))
            letters[p["id"]] = (px + 34 * s, py)
        elif p["type"] == "out":
            parts.append(text(round(px + size * .65, 1), round(py + size * .36, 1), out, size=size, bold=True))
            right = px + size * 1.1
        else:
            parts += gate(p["type"], px, py, 1.2 * s, name=name, sw=sw, ink=ink, lead=6)[0]
            where[p["says"]] = (px + 74 * s, py)
    for letter, part in zip("PQR", tags):
        px, py = where[part]
        turn = next((float(v[1]) for w in parts if (v := re.match(rf'<path d="M{px:.1f} {py:.1f}H[\d.]+V([\d.]+)', w))), py - 1)
        if turn > py + 1:   # the wire goes down here, so the letter stands above it
            parts.append(text(round(px + size * .1, 1), round(py - size * .36, 1), letter, size=size, bold=True, fill=PURPLE[1]).replace("<text", HALO))
            continue
        parts.append(text(round(px + size * .1, 1), round(py + size * 1.02, 1), letter, size=size, bold=True, fill=PURPLE[1]).replace("<text", HALO))
    return parts, right, where, Y(max(edges)), dots, letters


def head(s):
    return text(320, 42, s, size=27, bold=True)


def write(name, title, parts, folder=OUT):
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{name}.svg").write_text(svg(title, [p for p in parts if p]), encoding="utf-8")
    print("wrote", name)
    WRITTEN.append(str(folder / f"{name}.svg"))


FINISH = Path(__file__).resolve().with_name("finish_diagrams.js")
WRITTEN = []   # light, shade and arrow heads are added to all of them at the end (scripts/finish_diagrams.js)
atexit.register(lambda: WRITTEN and subprocess.run(["node", str(FINISH), *WRITTEN], check=True))


def panel(x, y, w, h, sky, floor=None, level=0, more=""):
    """A picture with round corners: a sky or a wall, and a floor whose top is at height level. more: what stands behind."""
    n = f"p{x}-{y}"
    return [f'<defs><clipPath id="{n}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath><linearGradient id="{n}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
            f'<g clip-path="url(#{n})"><path d="M{x} {y}h{w}v{h}h-{w}z" fill="url(#{n}s)"/>{more}' + (f'<path d="M{x} {level}h{w}V{y + h}h-{w}z" fill="{floor}"/>' if floor else "") + "</g>"]


def cloud(x, y, s=1.0):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 0a17 17 0 0 1 6 -33a25 25 0 0 1 46 -5a19 19 0 0 1 17 38z" fill="#ffffff" opacity=".85"/>'


def hills(x, w, y, a="#86efac", b="#4ade80"):
    return f'<path d="M{x} {y}V{y - 26}Q{x + w * .16:.0f} {y - 62} {x + w * .36:.0f} {y - 20}Q{x + w * .6:.0f} {y - 70} {x + w * .8:.0f} {y - 22}Q{x + w * .92:.0f} {y - 48} {x + w} {y - 30}V{y}Z" fill="{a}" opacity=".7"/><path d="M{x} {y}V{y - 8}Q{x + w * .3:.0f} {y - 34} {x + w * .55:.0f} {y - 8}Q{x + w * .78:.0f} {y - 36} {x + w} {y - 8}V{y}Z" fill="{b}" opacity=".7"/>'


def sun(x, y, r=26):
    rays = "".join(f'<path d="M{x + (r + 6) * a:.1f} {y + (r + 6) * b:.1f}L{x + (r + 15) * a:.1f} {y + (r + 15) * b:.1f}" stroke="#eab308" stroke-width="4" stroke-linecap="round"/>' for a, b in ((1, 0), (.71, .71), (0, 1), (-.71, .71), (-1, 0), (-.71, -.71), (0, -1), (.71, -.71)))
    return rays + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#facc15" stroke="#a16207" stroke-width="3"/>'


def face(x, y, r=16, hair="#7c2d12", happy=True):
    """A head with its middle at x, y."""
    ear = lambda k: f'<circle cx="{x + k * (r - .5):.1f}" cy="{y + 2}" r="{r * .23:.1f}" fill="#fcd9b6" stroke="#8a5a3a" stroke-width="2"/>'
    mouth = f'M{x - r * .32:.1f} {y + r * .45:.1f}' + (f'q{r * .32:.1f} {r * .34:.1f} {r * .64:.1f} 0' if happy else f'h{r * .64:.1f}')
    return (ear(-1) + ear(1) + f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fcd9b6" stroke="{INK}" stroke-width="2.5"/><g fill="#f87171" opacity=".35"><circle cx="{x - r * .56:.1f}" cy="{y + r * .4:.1f}" r="{r * .2:.1f}"/><circle cx="{x + r * .56:.1f}" cy="{y + r * .4:.1f}" r="{r * .2:.1f}"/></g>'
            f'<path d="M{x - r} {y + 1}A{r} {r} 0 0 1 {x + r} {y + 1}Q{x + r * .62:.1f} {y - r * .2:.1f} {x + r * .3:.1f} {y - r * .52:.1f}Q{x - r * .3:.1f} {y - r * .1:.1f} {x - r} {y + 1}Z" fill="{hair}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'<circle cx="{x - r * .36:.1f}" cy="{y + r * .12:.1f}" r="{r * .12:.1f}" fill="{INK}"/><circle cx="{x + r * .36:.1f}" cy="{y + r * .12:.1f}" r="{r * .12:.1f}" fill="{INK}"/><path d="{mouth}" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>')


def car_top(x, y, colour, w=70, h=112):
    """A car from above with its top left corner at x, y: tyres, mirrors, glass and lights."""
    X, Y = lambda k: f"{x + w * k:.1f}", lambda k: f"{y + h * k:.1f}"
    tyre = "".join(f'<rect x="{x + dx:.1f}" y="{Y(k)}" width="{w * .09:.1f}" height="{h * .17:.1f}" rx="3" fill="#0f172a"/>' for dx in (-w * .045, w * .955) for k in (.13, .7))
    return (tyre + f'<path d="M{X(0)} {Y(.36)}l-{w * .1:.1f} -{h * .035:.1f}v-{h * .05:.1f}l{w * .1:.1f} {h * .02:.1f}zM{X(1)} {Y(.36)}l{w * .1:.1f} -{h * .035:.1f}v-{h * .05:.1f}l-{w * .1:.1f} {h * .02:.1f}z" fill="{colour}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * .28:.1f}" fill="{colour}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{X(.22)} {Y(.05)}Q{X(.26)} {Y(.18)} {X(.2)} {Y(.27)}M{X(.78)} {Y(.05)}Q{X(.74)} {Y(.18)} {X(.8)} {Y(.27)}" fill="none" stroke="{INK}" stroke-width="1.5" opacity=".35"/>'
            f'<path d="M{X(.14)} {Y(.31)}Q{X(.5)} {Y(.2)} {X(.86)} {Y(.31)}L{X(.77)} {Y(.44)}Q{X(.5)} {Y(.39)} {X(.23)} {Y(.44)}ZM{X(.23)} {Y(.78)}Q{X(.5)} {Y(.82)} {X(.77)} {Y(.78)}L{X(.84)} {Y(.88)}Q{X(.5)} {Y(.95)} {X(.16)} {Y(.88)}Z" fill="#334155" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M{X(.12)} {Y(.37)}L{X(.19)} {Y(.47)}V{Y(.58)}L{X(.12)} {Y(.58)}ZM{X(.88)} {Y(.37)}L{X(.81)} {Y(.47)}V{Y(.58)}L{X(.88)} {Y(.58)}ZM{X(.12)} {Y(.61)}H{X(.19)}V{Y(.74)}L{X(.12)} {Y(.82)}ZM{X(.88)} {Y(.61)}H{X(.81)}V{Y(.74)}L{X(.88)} {Y(.82)}Z" fill="#475569"/>'
            f'<path d="M{X(.3)} {Y(.3)}l{w * .1:.1f} -{h * .015:.1f}l-{w * .07:.1f} {h * .12:.1f}l-{w * .06:.1f} {h * .01:.1f}z" fill="#ffffff" opacity=".45"/>'
            f'<ellipse cx="{X(.2)}" cy="{Y(.055)}" rx="{w * .1:.1f}" ry="{h * .03:.1f}" fill="#fef08a" stroke="{INK}" stroke-width="1.5"/><ellipse cx="{X(.8)}" cy="{Y(.055)}" rx="{w * .1:.1f}" ry="{h * .03:.1f}" fill="#fef08a" stroke="{INK}" stroke-width="1.5"/>'
            f'<rect x="{X(.12)}" y="{Y(.955)}" width="{w * .18:.1f}" height="{h * .03:.1f}" rx="2" fill="#dc2626"/><rect x="{X(.7)}" y="{Y(.955)}" width="{w * .18:.1f}" height="{h * .03:.1f}" rx="2" fill="#dc2626"/>')


def siren(x, y, on, s=1.0):
    """An alarm light: x, y is the left end of its base."""
    ray = '<path d="M-8 -34l-13 -8M34 -50v-16M76 -34l13 -8" stroke="#dc2626" stroke-width="5" stroke-linecap="round"/>' if on else ""
    return (f'<g transform="translate({x} {y}) scale({s})">{ray}<path d="M8 0V-6a26 26 0 0 1 52 0V0z" fill="{"#ef4444" if on else "#94a3b8"}" stroke="{INK}" stroke-width="3"/><path d="M19 -8a16 16 0 0 1 10 -14" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M22 0V-10q12 -8 24 0V0z" fill="{"#fde047" if on else "#cbd5e1"}" opacity=".8"/><rect x="0" y="0" width="68" height="13" rx="4" fill="#334155" stroke="{INK}" stroke-width="2.5"/></g>')


def lever(x, y, w=66, h=100):
    """A lever that is pulled down, on its box with the top left corner at x, y."""
    a, b, tx, ty = x + w / 2, y + h * .4, x + w * 1.5, y + h * .94
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#64748b" stroke="{INK}" stroke-width="3"/><rect x="{x + w * .36:.1f}" y="{y + h * .12:.1f}" width="{w * .28:.1f}" height="{h * .76:.1f}" rx="7" fill="#1e293b"/>'
            + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="2.6" fill="#cbd5e1"/>' for dx in (8, w - 8) for dy in (8, h - 8)) +
            f'<path d="M{a} {b}L{tx} {ty}" stroke="{INK}" stroke-width="13" stroke-linecap="round"/><path d="M{a} {b}L{tx} {ty}" stroke="#cbd5e1" stroke-width="7" stroke-linecap="round"/><circle cx="{a}" cy="{b}" r="9" fill="#94a3b8" stroke="{INK}" stroke-width="2.5"/><circle cx="{tx}" cy="{ty}" r="{w * .22:.1f}" fill="#ef4444" stroke="{INK}" stroke-width="3"/>')


def chest(x, y, w=180):
    """An open treasure chest full of gold, w wide. x, y: the left end of the edge of the box."""
    s = w / 180
    coins = "".join(f'<circle cx="{a}" cy="{b}" r="13" fill="#facc15" stroke="#a16207" stroke-width="2.5"/><circle cx="{a}" cy="{b}" r="8" fill="none" stroke="#ca8a04" stroke-width="1.6"/>' for a, b in ((36, -8), (64, -16), (92, -22), (120, -16), (146, -8), (50, -4), (78, -5), (108, -5), (132, -3)))
    planks = '<path d="M20 24H160M20 48H160" stroke="#7c2d12" stroke-width="2" opacity=".7"/>'
    band = lambda a: f'<rect x="{a}" y="0" width="18" height="72" rx="2" fill="#facc15" stroke="{INK}" stroke-width="3"/><circle cx="{a + 9}" cy="12" r="2.6" fill="#854d0e"/><circle cx="{a + 9}" cy="60" r="2.6" fill="#854d0e"/>'
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><ellipse cx="90" cy="74" rx="104" ry="8" fill="#0f172a" opacity=".16"/><path d="M0 0L22 -64Q90 -76 158 -64L180 0Z" fill="#a16207" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M16 0L34 -48Q90 -58 146 -48L164 0Z" fill="#5b2a0c" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M22 -64L0 0M158 -64L180 0" stroke="#facc15" stroke-width="7"/><path d="M90 -4L40 -92H140Z" fill="#fde047" opacity=".28"/>{coins}<path d="M66 -30l5 -9l5 9l9 5l-9 5l-5 9l-5 -9l-9 -5z" fill="#ffffff"/>'
            f'<rect x="0" y="0" width="180" height="72" rx="6" fill="#b45309" stroke="{INK}" stroke-width="3"/>{planks}{band(6)}{band(156)}<rect x="72" y="-3" width="36" height="40" rx="6" fill="#facc15" stroke="{INK}" stroke-width="3"/><circle cx="90" cy="13" r="6" fill="{INK}"/><path d="M90 14V27" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>')


def fridge(x, y, is_open):
    p = [f'<path d="M{x + 14} {y + 208}v9h14v-9M{x + 102} {y + 208}v9h14v-9" fill="#475569"/><rect x="{x}" y="{y}" width="130" height="210" rx="12" fill="#cbd5e1" stroke="{INK}" stroke-width="3"/>']
    if is_open:
        shelf = lambda k: f'<path d="M{x + 10} {y + k}H{x + 120}" stroke="#94a3b8" stroke-width="5"/><path d="M{x + 10} {y + k - 1.5}H{x + 120}" stroke="#ffffff" stroke-width="1.5"/>'
        p += [f'<rect x="{x + 9}" y="{y + 9}" width="112" height="192" rx="7" fill="#fef9c3" stroke="#94a3b8" stroke-width="2.5"/>', f'<path d="M{x + 65} {y + 18}L{x + 12} {y + 150}H{x + 118}Z" fill="#fde047" opacity=".4"/>', shelf(80), shelf(140),
              f'<path d="M{x + 22} {y + 78}V{y + 52}l9 -9l9 9V{y + 78}Z" fill="#60a5fa" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M{x + 22} {y + 60}h18v10h-18z" fill="#ffffff"/>',
              f'<path d="M{x + 60} {y + 78}V{y + 58}h22v20z" fill="#fb923c" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M{x + 58} {y + 58}h26v-6h-26z" fill="#ffffff" stroke="{INK}" stroke-width="2"/>',
              f'<path d="M{x + 92} {y + 78}V{y + 58}q0 -4 4 -6v-8h6v8q4 2 4 6V{y + 78}Z" fill="#4ade80" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>',
              f'<circle cx="{x + 84}" cy="{y + 125}" r="12" fill="#ef4444" stroke="{INK}" stroke-width="2"/><path d="M{x + 84} {y + 114}q1 -6 6 -8" fill="none" stroke="#15803d" stroke-width="3" stroke-linecap="round"/><path d="M{x + 24} {y + 137}q2 -20 22 -20t22 20z" fill="#facc15" stroke="{INK}" stroke-width="2"/><circle cx="{x + 40}" cy="{y + 128}" r="3" fill="#ca8a04"/><circle cx="{x + 52}" cy="{y + 126}" r="2.6" fill="#ca8a04"/>',
              f'<rect x="{x + 18}" y="{y + 158}" width="94" height="38" rx="5" fill="#bbf7d0" stroke="#15803d" stroke-width="2"/><circle cx="{x + 40}" cy="{y + 180}" r="9" fill="#22c55e"/><circle cx="{x + 58}" cy="{y + 182}" r="8" fill="#16a34a"/><path d="M{x + 72} {y + 188}l26 -12" stroke="#f97316" stroke-width="7" stroke-linecap="round"/><path d="M{x + 50} {y + 164}h30" stroke="#15803d" stroke-width="3" stroke-linecap="round"/>',
              f'<circle cx="{x + 65}" cy="{y + 24}" r="21" fill="#fde047" opacity=".5"/><circle cx="{x + 65}" cy="{y + 22}" r="12" fill="#facc15" stroke="#a16207" stroke-width="2.5"/>',
              f'<path d="M{x + 130} {y + 2}L{x + 184} {y + 24}V{y + 234}L{x + 130} {y + 210}Z" fill="#e2e8f0" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
              *(f'<path d="M{x + 137} {y + k}l38 15v22l-38 -15z" fill="#bae6fd" stroke="#64748b" stroke-width="2" stroke-linejoin="round"/>' for k in (58, 112, 166)), f'<path d="M{x + 144} {y + 61}v-14l7 -4v21zM{x + 158} {y + 67}v-18l8 3v18z" fill="#f87171" stroke="{INK}" stroke-width="1.5"/>']
    else:
        p += [f'<path d="M{x + 2} {y + 70}H{x + 128}" stroke="{INK}" stroke-width="3"/><path d="M{x + 10} {y + 12}V{y + 62}M{x + 10} {y + 80}V{y + 196}" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity=".7"/>',
              *(f'<path d="M{x + 24} {y + a}V{y + b}" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M{x + 24} {y + a}V{y + b}" stroke="#94a3b8" stroke-width="4.5" stroke-linecap="round"/>' for a, b in ((26, 54), (88, 136))),
              f'<path d="M{x + 76} {y + 96}h30v26h-30z" fill="#fef08a" stroke="#a16207" stroke-width="1.5" transform="rotate(5 {x + 90} {y + 108})"/><path d="M{x + 82} {y + 106}h18M{x + 82} {y + 113}h12" stroke="#a16207" stroke-width="2" transform="rotate(5 {x + 90} {y + 108})"/><circle cx="{x + 92}" cy="{y + 96}" r="4" fill="#ef4444"/>']
    return p


def expression_parts(name, key, title, words, foot, size=52, folder=OUT):
    """A big expression with a coloured box and a label for each part. words: [(text, colour, label lines, "up" or "down")]; a colour of None has no label.
    foot: [(text, colour)] lines under it."""
    cw, gap = size * .6, size * .34
    total = sum(len(w[0]) * cw for w in words) + gap * (len(words) - 1)
    ups, downs = (max([len(w[2]) for w in words if w[1] and w[3] == side] or [0]) for side in ("up", "down"))
    above, below = size + (56 + 25 * ups if ups else 0), size * .4 + (52 + 25 * downs if downs else 0)
    pad = min(6, gap * .36)
    x, y, parts = 320 - total / 2, round((58 + 474 - len(foot) * 66 + above - below) / 2), [head(title)]
    for t, col, label, side in words:
        w = len(t) * cw
        if col:
            up, mid = side == "up", x + w / 2
            parts.append(f'<rect x="{x - pad:.1f}" y="{y - size:.0f}" width="{w + 2 * pad:.1f}" height="{size * 1.4:.0f}" rx="8" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>')
            parts.append(arrow(f"M{mid:.0f} {y - size - 46 if up else y + size * .4 + 46:.0f}V{y - size - 8 if up else y + size * .4 + 8:.0f}", color=col[1], width=3))
            for k, line in enumerate(label):
                parts.append(text(round(mid), round((y - size - 56 - (len(label) - 1 - k) * 25) if up else y + size * .4 + 70 + k * 25), line, size=22, bold=k == 0, fill=col[1] if k == 0 else INK))
        parts.append(text(f"{x:.1f}", y, t, size=size, bold=True, mono=True, anchor="start").replace(" xml:space", f' textLength="{w:.0f}" xml:space'))
        x += w + gap
    for k, (t, col) in enumerate(foot):
        h = 58
        yy = 474 - (len(foot) - k) * (h + 8)
        parts += [box(40, yy, 560, h, col), text(320, yy + 38, t, size=25, bold=True)]
    write(name, ALT[key], parts, folder=folder)


def table_stages(name, key, title, expr, work=(), rows_first="", cols=None):
    """A truth table written in steps, side by side: the headings and inputs, then the working columns, then X. rows_first: "head" shows an empty first step.
    Eight rows: step 1, the inputs, has its own diagram, so the steps start at 2 and the numbers can be bigger."""
    n, rows = len(values(expr)[0][0]), len(values(expr))
    stages = ([("Headings", 0)] if rows_first else []) + ([("Inputs", 1)] if rows < 8 else []) + ([("P" if len(work) == 1 else "P, Q" if len(work) == 2 else "P, Q, R", 2)] if work else []) + [("X", 3)]
    across, wide = n + len(work) + 1, 640 / len(stages)
    cw = min(50, (wide - 22) / across)
    rh = min(46, 300 / (rows + 1))
    size = round(min(cw * .72, rh * .62, 26))
    parts = [head(title)]
    for k, (label, stage) in enumerate(stages):
        x, y = wide * k + (wide - cw * across) / 2, 128
        if len(work) > 1:   # the lesson has a step for each column, so no step numbers here
            parts.append(text(round(wide * k + wide / 2), 96, {1: "Inputs", 2: "Then " + label, 3: "Last, X"}[stage] if rows < 8 or stage > 2 else "First " + label, size=24, bold=True, fill=PURPLE[1]))
        else:
            parts += [f'<circle cx="{wide * k + wide / 2 - 58:.0f}" cy="88" r="18" fill="{PURPLE[1]}"/>', text(round(wide * k + wide / 2 - 58), 96, k + (2 if rows == 8 else 1), size=22, bold=True, fill="#ffffff"), text(round(wide * k + wide / 2 - 32), 96, label, size=24, bold=True, anchor="start", fill=PURPLE[1])]
        done = tt(expr, x, y, cw=cw, rh=rh, size=size, work=work)   # two shapes for each heading and each cell, row by row
        for r in range(rows + 1):
            for c in range(across):
                cell, value = done[2 * (r * across + c)], done[2 * (r * across + c) + 1]
                kind = 1 if c < n else 2 if c < across - 1 else 3
                shown = r == 0 or kind <= stage
                if shown and r and kind == stage:   # the part that this step fills in
                    cell = re.sub(r'fill="[^"]+"', 'fill="#fef3c7"', cell, count=1)
                elif not r and not stage:
                    cell = re.sub(r'fill="[^"]+"', 'fill="#fef3c7"', cell, count=1)
                elif r and not shown:
                    cell = re.sub(r'fill="[^"]+"', 'fill="#ffffff"', cell, count=1)
                parts += [cell, re.sub("<path.*", "", value) if shown else ""]
        parts.append(frame(x, y, cw * across, rh * (rows + 1), rh))
    low = 128 + rh * (rows + 1)
    return parts, low


def section_1_expressions():
    """Expressions and truth tables, step by step (23 Dec 2026)."""
    note = lambda y, *lines: [text(320, y + k * 30, t, size=22, bold=k == 0, fill=PURPLE[1] if k == 0 else INK) for k, t in enumerate(lines)]
    expression_parts("expression-parts-not", "parts-not", "The parts of an expression", [("X", AMBER, ["Output", "comes first"], "up"), ("=", GREY, ["Equals", "say \u201cis\u201d"], "down"), ("NOT", PURPLE, ["Gate", "the rule"], "up"), ("A", BLUE, ["Input", "1 or 0"], "down")],
                     [("X is the opposite of A.", GREEN)], 64)
    expression_parts("expression-parts-and", "parts-and", "The gate goes between two inputs", [("X", AMBER, ["Output"], "up"), ("=", GREY, ["\u201cis\u201d"], "down"), ("A", BLUE, ["Input 1"], "up"), ("AND", PURPLE, ["Gate"], "down"), ("B", BLUE, ["Input 2"], "up")],
                     [("X is 1 only when A and B are both 1.", GREEN)], 60)
    p, low = table_stages("", "", "Write a truth table in three steps", "NOT A", rows_first="head")
    write("write-a-table-not", ALT["write-not"], p + note(low + 62, "Yellow boxes show what you write in each step.", "1. The letters: input first, output last.", "2. Every input: 0 and 1.", "3. The output: the opposite of A."))
    p, low = table_stages("", "", "Write a truth table in three steps", "A AND B", rows_first="head")
    write("write-a-table-and", ALT["write-and"], p + note(min(low + 44, 390), "Yellow boxes show what you write in each step.", "2. All the inputs: 00, 01, 10, 11.", "3. The output: work out A AND B in each row."))

    # Three ways to show one circuit
    g, ox, ys = gate("AND", 96, 176, 2.0, sw=3.5)
    write("three-ways", ALT["three-ways"], [
        head("Three ways to show one circuit"), box(20, 64, 310, 200, BLUE), text(175, 98, "1. A drawing", size=24, bold=True, fill=BLUE[1]), *g, text(78, ys[0] + 9, "A", size=26, bold=True), text(78, ys[1] + 9, "B", size=26, bold=True), text(ox + 18, 185, "X", size=26, bold=True),
        box(20, 280, 310, 180, PURPLE), text(175, 314, "2. An expression", size=24, bold=True, fill=PURPLE[1]), text(175, 392, "X = A AND B", size=34, bold=True, mono=True),
        box(346, 64, 274, 396, GREEN), text(483, 98, "3. A truth table", size=24, bold=True, fill=GREEN[1]), *tt("A AND B", 378, 124, cw=70, rh=56, size=28), text(483, 440, "Every input is there.", size=21)])

    # The parts of a truth table with two inputs
    x, y, cw, rh = 176, 142, 96, 50
    write("truth-table-map", ALT["table-map"], [
        head("The truth table for X = A OR B"), *tt("A OR B", x, y, cw=cw, rh=rh, size=30, marks=(2,)),
        text(x + cw, 92, "Input columns", size=23, bold=True, fill=BLUE[1]), f'<path d="M{x + 6} 128V112H{x + 2 * cw - 6}V128" fill="none" stroke="{BLUE[1]}" stroke-width="3.5"/>',
        text(x + 2.5 * cw + 26, 92, "Output column", size=23, bold=True, fill=AMBER[1]), f'<path d="M{x + 2 * cw + 6} 128V112H{x + 3 * cw - 6}V128" fill="none" stroke="{AMBER[1]}" stroke-width="3.5"/>',
        text(84, y + 34, "Headings", size=23, bold=True, fill=PURPLE[1]), arrow(f"M140 {y + 26}H168", color=PURPLE[1], width=3), text(88, y + 3 * rh + 34, "One row", size=23, bold=True, fill=PURPLE[1]), arrow(f"M140 {y + 3 * rh + 26}H168", color=PURPLE[1], width=3),
        box(60, 410, 520, 56, AMBER), text(320, 446, "When A is 1 and B is 0, X is 1.", size=25, bold=True)])


def section_2_expressions():
    note = lambda y, *lines: [text(320, y + k * 28, t, size=22, bold=k == 0, fill=PURPLE[1] if k == 0 else INK) for k, t in enumerate(lines)]
    expression_parts("expression-parts-two-gates", "parts-two", "An expression with two gates", [("X", AMBER, ["Output"], "up"), ("=", None, [], ""), ("NOT", BLUE, ["Second gate"], "down"), ("(A AND B)", PURPLE, ["First gate", "in brackets"], "up")],
                     [("1. Do the brackets: A AND B", PURPLE), ("2. Then do NOT", BLUE)], 46)
    p, low = table_stages("", "", "Finish one column, then start the next", "NOT (A AND B)", ["A AND B"])
    write("write-a-table-p", ALT["write-p"], p + note(low + 44, "Yellow boxes show what you write in each step.", "2. P = A AND B. Look at A and B.", "3. X = NOT P. Look at P only."))

    # Eight rows, one column at a time
    parts, x, y, cw, rh = [head("Eight rows, one column at a time")], 60, 70, 82, 38
    for c, letter in enumerate("ABC"):
        parts += [f'<rect x="{x + c * cw}" y="{y}" width="{cw}" height="{rh}" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>', text(x + (c + .5) * cw, y + 28, letter, size=25, bold=True)]
        for r in range(8):
            v = r >> (2 - c) & 1
            parts += [f'<rect x="{x + c * cw}" y="{y + (r + 1) * rh}" width="{cw}" height="{rh}" fill="{"#dcfce7" if v else "#ffffff"}" stroke="{LINE}" stroke-width="2"/>', text(x + (c + .5) * cw, y + (r + 1) * rh + 28, v, size=24, bold=True)]
    for k, (a, b) in enumerate((("Column A", "four 0s, four 1s"), ("Column B", "two 0s, two 1s, again"), ("Column C", "0, 1, 0, 1, to the end"))):
        parts += [box(340, 74 + k * 116, 280, 100, (BLUE, GREEN, AMBER)[k]), text(480, 114 + k * 116, a, size=25, bold=True), text(480, 148 + k * 116, b, size=22)]
    parts.append(text(320, 454, "Check: the first row is 000. The last row is 111.", size=23, bold=True, fill=PURPLE[1]))
    write("write-eight-rows", ALT["write-eight"], parts)
    p, low = table_stages("", "", "X = (A AND B) OR C, step by step", "(A AND B) OR C", ["A AND B"])
    write("write-a-table-eight", ALT["write-eight-x"], p + note(min(low + 26, 454), "2. P = A AND B.  3. X = P OR C."))


def section_3_expressions():
    expression_parts("expression-parts-three-gates", "parts-three", "An expression with three gates", [("X =", AMBER, ["Output"], "down"), ("(A OR B)", PURPLE, ["Part 1", "column P"], "up"), ("AND", BLUE, ["Last gate"], "down"), ("(NOT C)", PURPLE, ["Part 2", "column Q"], "up")],
                     [("The last gate is AND: both parts must be 1.", GREEN)], 38)
    p, low = table_stages("", "", "X = (A OR B) AND (NOT C), step by step", "(A OR B) AND (NOT C)", ["A OR B", "NOT C"])
    write("write-a-table-p-q", ALT["write-pq"], p + [text(320, min(low + 26, 456), "P = A OR B, and Q = NOT C. Then X = P AND Q.", size=22, bold=True, fill=PURPLE[1])])


def section_4_expressions():
    p, low = table_stages("", "", "Four gates, step by step", "(A OR B) AND (NOT (A AND B))", ["A OR B", "A AND B", "NOT (A AND B)"])
    write("write-a-table-p-q-r", ALT["write-pqr"], p + [text(320, low + 40 + k * 29, t, size=22, bold=True, fill=PURPLE[1]) for k, t in enumerate(("P = A OR B. Q = A AND B. R = NOT Q.", "Then X = P AND R."))])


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
        f'<path d="M176 246v10h34v-10M430 246v10h34v-10" fill="#0f172a"/><rect x="150" y="68" width="340" height="180" rx="14" fill="#475569" stroke="{INK}" stroke-width="3"/><rect x="162" y="80" width="232" height="156" rx="10" fill="#1e293b"/><rect x="172" y="90" width="206" height="136" rx="8" fill="#fef3c7" stroke="#0f172a" stroke-width="3"/><path d="M174 206H376V218q0 6 -6 6H180q-6 0 -6 -6z" fill="#e7c98f"/>'
        '<path d="M275 92L196 206H354Z" fill="#fde047" opacity=".35"/><circle cx="275" cy="98" r="7" fill="#facc15"/>'
        '<ellipse cx="275" cy="208" rx="72" ry="10" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="2.5"/><path d="M233 172q4 36 30 36h24q26 0 30 -36z" fill="#fb923c" stroke="#9a3412" stroke-width="3" stroke-linejoin="round"/><ellipse cx="275" cy="172" rx="42" ry="9" fill="#b45309" stroke="#9a3412" stroke-width="3"/><path d="M243 190q30 9 64 0" fill="none" stroke="#ffffff" stroke-width="4" opacity=".6"/><circle cx="262" cy="171" r="4" fill="#4ade80"/><circle cx="284" cy="173" r="5" fill="#fde047"/>'
        '<path d="M260 154q-8 -11 0 -22t0 -22M290 154q-8 -11 0 -22t0 -22" fill="none" stroke="#b45309" stroke-width="4" stroke-linecap="round"/><path d="M186 104l26 -10M186 122l52 -22" stroke="#ffffff" stroke-width="6" opacity=".5" stroke-linecap="round"/><path d="M386 100V216" stroke="#cbd5e1" stroke-width="7" stroke-linecap="round"/>'
        f'<rect x="404" y="86" width="74" height="36" rx="5" fill="#0f172a" stroke="#94a3b8" stroke-width="2"/>' + text(441, 111, "1:30", size=20, bold=True, mono=True, fill="#86efac") + "".join(f'<circle cx="{417 + a * 24}" cy="{140 + b * 20}" r="7" fill="#cbd5e1"/>' for a in range(3) for b in range(2)) +
        f'<rect x="404" y="184" width="74" height="42" rx="7" fill="{ON}" stroke="#14532d" stroke-width="2.5"/>' + text(441, 212, "Start", size=21, bold=True, fill="#ffffff"),
        box(20, 272, 290, 74, BLUE), text(36, 318, "Door closed?", size=22, bold=True, anchor="start"), text(224, 318, "D =", size=22, bold=True, mono=True), bit(276, 310, 1),
        box(330, 272, 290, 74, BLUE), text(346, 318, "Start pressed?", size=22, bold=True, anchor="start"), text(540, 318, "S =", size=22, bold=True, mono=True), bit(590, 310, 1),
        arrow("M165 350V374H270V392", width=4), arrow("M475 350V374H370V392", width=4),
        box(140, 398, 366, 66, GREEN), text(170, 439, "The microwave starts", size=21, bold=True, anchor="start"), text(424, 439, "X =", size=22, bold=True, mono=True), bit(471, 431, 1, 16)])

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
    hand = lambda x, y: f'<path d="M{x + 40} {y - 14}l34 6v36l-34 4z" fill="#3b82f6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M{x} {y - 6}h-26a6.5 6.5 0 0 0 0 13h22v14q0 10 10 10h24q10 0 12 -10v-26q-2 -10 -12 -10h-18q-10 0 -12 9z" fill="#fcd9b6" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M{x + 2} {y + 14}h14M{x + 3} {y + 22}h13" stroke="#8a5a3a" stroke-width="2.5" stroke-linecap="round"/>'
    bell = lambda x, on: f'<rect x="{x}" y="146" width="50" height="84" rx="9" fill="#cbd5e1" stroke="{INK}" stroke-width="3"/>' + "".join(f'<circle cx="{x + 25}" cy="{k}" r="3" fill="#475569"/>' for k in (155, 221)) + (f'<circle cx="{x + 25}" cy="188" r="21" fill="#4ade80" opacity=".45"/>' if on else "") + f'<circle cx="{x + 25}" cy="188" r="15" fill="{ON if on else "#94a3b8"}" stroke="{INK}" stroke-width="3"/>'
    write("or-doorbell", ALT["or-story"], [
        head("One press is enough"),
        f'<rect x="366" y="76" width="26" height="46" fill="#b45309" stroke="{INK}" stroke-width="3"/><rect x="228" y="138" width="184" height="132" fill="#fef3c7" stroke="{INK}" stroke-width="3" data-solid=""/><path d="M228 262h184v8H228z" fill="#a8a29e"/><path d="M204 146L320 66L436 146L424 154L320 84L216 154Z" fill="#b91c1c" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M228 142L320 80L412 142Z" fill="#f87171" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M262 128h116M284 112h72M306 97h28" stroke="#b91c1c" stroke-width="2.5" opacity=".6"/>',
        '<circle cx="320" cy="200" r="46" fill="#fde047" opacity=".35"/>',
        f'<path d="M320 160a28 28 0 0 1 28 28v22l9 13H283l9 -13v-22a28 28 0 0 1 28 -28z" fill="#facc15" stroke="#a16207" stroke-width="3.5" stroke-linejoin="round"/><circle cx="320" cy="231" r="7" fill="#a16207"/>'
        '<path d="M268 168q-11 20 0 40M372 168q11 20 0 40" fill="none" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>',
        bell(74, 1), wire("M124 164H226", True, 4), hand(134, 188), bell(516, 0), wire("M514 164H414", False, 4),
        box(20, 290, 290, 70, BLUE), text(36, 333, "Front pressed?", size=21, bold=True, anchor="start"), text(226, 333, "F =", size=22, bold=True, mono=True), bit(278, 325, 1),
        box(330, 290, 290, 70, GREY), text(346, 333, "Back pressed?", size=21, bold=True, anchor="start"), text(536, 333, "B =", size=22, bold=True, mono=True), bit(588, 325, 0),
        arrow("M165 364V384H280V400", width=4), arrow("M475 364V384H360V400", width=4),
        box(174, 406, 298, 62, GREEN), text(200, 445, "The bell rings", size=22, bold=True, anchor="start"), text(388, 445, "X =", size=22, bold=True, mono=True), bit(438, 437, 1, 17)])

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
        return [car_top(x, y, "#60a5fa", 120, 206), door(2, False), door(118, True)]
    g1, o1, y1 = gate("AND", 250, 372, 2.0, sw=3.5)
    g2, o2, _ = gate("NOT", o1 + 10, 372, 2.0, sw=3.5)
    write("car-door-beep", ALT["car-doors"], [
        head("Not both closed, so the car beeps"), *car(260, 70),
        box(20, 110, 190, 96, GREEN), text(115, 146, "Left door closed", size=21, bold=True), mono(88, 186, "L ="), bit(144, 177, 1),
        box(430, 110, 190, 96, RED), text(525, 146, "Right door open", size=21, bold=True), mono(498, 186, "R ="), bit(554, 177, 0),
        mono(170, y1[0] + 9, "L"), bit(208, y1[0], 1, 17), wire(f"M225 {y1[0]:.0f}H252", True, 3), mono(170, y1[1] + 9, "R"), bit(208, y1[1], 0, 17), wire(f"M225 {y1[1]:.0f}H252", False, 3),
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
        parts += [box(x, 62, 290, 398, col), f'<path d="M{x + 62} 298H{x + 228}" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/><rect x="{x + 82}" y="122" width="126" height="176" rx="4" fill="#92400e" stroke="{INK}" stroke-width="3"/><rect x="{x + 92}" y="132" width="106" height="166" fill="{"#fde68a" if g else "#d6a46a"}" stroke="{INK}" stroke-width="2.5" data-solid=""/>' + ("" if g else "".join(f'<rect x="{x + 104}" y="{k}" width="82" height="{h}" rx="3" fill="#c08a4e" stroke="#8a5a2b" stroke-width="2.5"/>' for k, h in ((144, 56), (232, 54))) + f'<circle cx="{x + 184}" cy="216" r="8" fill="#facc15" stroke="{INK}" stroke-width="2.5"/>'),
                  f'<rect x="{x + 85}" y="76" width="120" height="42" rx="6" fill="{ON if x_on else "#475569"}" stroke="{INK}" stroke-width="3"/>', text(x + 145, 106, "Free", size=26, bold=True, fill="#ffffff" if x_on else "#cbd5e1")]
        if g:
            parts += [f'<path d="M{x + 118} 298v-54q0 -30 27 -30t27 30v54z" fill="#60a5fa" stroke="{INK}" stroke-width="3"/><path d="M{x + 132} 298v-46M{x + 158} 298v-46" stroke="#1e40af" stroke-width="2.5" opacity=".6"/><path d="M{x + 137} 214l8 12l8 -12" fill="#ffffff" stroke="{INK}" stroke-width="2"/>', face(x + 145, 190, 23), f'<path d="M{x + 92} 132L{x + 74} 142V306L{x + 92} 298Z" fill="#c08a4e" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>']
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
    cart = "".join(f'<g transform="translate({x} {y})">' + face(-15, -44, 11, h1) + face(15, -44, 11, h2) + f'<path d="M-36 -36q18 9 36 0q18 9 36 0V-14q0 8 -8 8H-28q-8 0 -8 -8z" fill="{c}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M-30 -20H30" stroke="#ffffff" stroke-width="4" opacity=".7"/><path d="M-24 -31H-6M6 -31H24" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cx="-20" cy="-3" r="7" fill="#334155" stroke="{INK}" stroke-width="2"/><circle cx="20" cy="-3" r="7" fill="#334155" stroke="{INK}" stroke-width="2"/></g>' for x, y, c, h1, h2 in ((92, 228, "#ef4444", "#7c2d12", "#111827"), (170, 228, "#f59e0b", "#b45309", "#4a2c17"))) + f'<path d="M127 212h8" stroke="{INK}" stroke-width="5"/>'
    track = "M30 236H210C290 236 300 92 372 92S450 236 520 236S580 160 612 150"
    parts = [head("All three checks must be true"), *panel(20, 60, 600, 208, ("#bae6fd", "#f0f9ff"), "#4ade80", 250, cloud(60, 130) + cloud(470, 118, .8) + hills(20, 600, 250)),
             "".join(f'<path d="M{x} {y}V262" stroke="{LINE}" stroke-width="6"/><path d="M{x - 9} 262h18" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>' for x, y in ((60, 240), (130, 240), (200, 240), (310, 154), (372, 98), (430, 156), (520, 240), (590, 166))), '<path d="M310 200L372 150L430 200M310 240L372 190L430 240" fill="none" stroke="#94a3b8" stroke-width="3.5"/>',
             f'<path d="{track}" fill="none" stroke="#7f1d1d" stroke-width="11"/><path d="{track}" fill="none" stroke="#ef4444" stroke-width="7"/><path d="{track}" fill="none" stroke="#ffffff" stroke-width="1.6" stroke-dasharray="2 9" opacity=".8"/>', cart]
    for k, (t, n) in enumerate((("Belt closed", "B"), ("Bar down", "D"), ("Start pressed", "S"))):
        parts += [box(20 + k * 204, 276, 192, 92, BLUE), text(116 + k * 204, 310, t, size=22, bold=True), mono(92 + k * 204, 350, n + " ="), bit(144 + k * 204, 342, 1, 18)]
    parts += [arrow("M320 372V392", width=5), box(166, 400, 314, 64, GREEN), text(188, 441, "The ride starts", size=24, bold=True, anchor="start"), mono(396, 441, "X ="), bit(444, 432, 1, 18)]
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



def section_3():
    import make_logic_section3   # noqa: F401  (adds its alt text to ALT)
    mono = lambda x, y, t, size=26, **m: text(x, y, t, size=size, bold=True, mono=True, **m)
    e1, e2, e3 = "(A OR B) AND (NOT C)", "(A AND B) OR (NOT C)", "(NOT A) AND (NOT B)"
    cross = lambda x, y, r=11: f'<path d="M{x - r} {y - r}L{x + r} {y + r}M{x + r} {y - r}L{x - r} {y + r}" stroke="{RED[1]}" stroke-width="5" stroke-linecap="round"/>'

    # 1. Three gates, P and Q
    c, _, at = circuit(e1, 70, 106, 2.4, row=86, gap=44, sw=4, size=34, tags=["A OR B"])
    qx, qy = at["NOT C"]
    write("three-gates-p-q", ALT["three-gates"], [
        head("Two gates first, then the last gate"), *c, text(qx + 12, qy + 38, "Q", size=34, bold=True, fill=PURPLE[1]),   # under the wire, which turns up here
        box(20, 344, 290, 54, PURPLE), mono(165, 380, "P = A OR B"), box(330, 344, 290, 54, PURPLE), mono(475, 380, "Q = NOT C"), box(20, 410, 600, 54, BLUE), mono(320, 446, "X = P AND Q")])

    # 2. The table with P and Q
    parts = [head("Fill in P, then Q, then X"), *tt(e1, 104, 118, cw=72, rh=33, size=22, work=["A OR B", "NOT C"])]
    for k, (n, col) in enumerate((("Step 1", PURPLE), ("Step 2", PURPLE), ("Step 3", BLUE))):
        x = 104 + 72 * (3.5 + k)
        parts += [text(x, 84, n, size=20, bold=True, fill=col[1]), arrow(f"M{x:.0f} 92V112", color=col[1], width=4)]
    for k, (t, col, w) in enumerate((("P = A OR B", PURPLE, 196), ("Q = NOT C", PURPLE, 188), ("X = P AND Q", BLUE, 204))):
        x = (12, 216, 412)[k]
        parts += [box(x, 428, w, 42, col), mono(x + w / 2, 457, t, 23)]
    write("working-columns-p-q", ALT["two-columns"], parts)

    # 3. The last gate
    cw, x0, y = 26.5, 320 - 10.5 * 26.5, 146
    part = lambda k, t, col: f'<rect x="{x0 + k * cw - 5:.0f}" y="{y - 46}" width="{len(t) * cw + 10:.0f}" height="66" rx="9" fill="{col[0]}" stroke="{col[1]}" stroke-width="4"/>' + mono(f"{x0 + (k + len(t) / 2) * cw:.0f}", y, t, 43).replace(" xml:space", f' textLength="{len(t) * cw:.0f}" xml:space')
    write("find-the-last-gate", ALT["last-gate"], [
        head("The last gate is outside the brackets"), part(0, "(A AND B)", PURPLE), part(10, "OR", AMBER), part(13, "(NOT C)", PURPLE),
        text(x0 + 4.5 * cw, 222, "First part", size=25, bold=True, fill=PURPLE[1]), text(x0 + 16.5 * cw, 222, "Second part", size=25, bold=True, fill=PURPLE[1]),
        arrow(f"M{x0 + 11 * cw:.0f} 172V276", color=AMBER[1], width=6), box(130, 286, 380, 74, AMBER), text(320, 333, "OR is the last gate", size=30, bold=True, fill=AMBER[1]),
        arrow("M320 366V396", color=BLUE[1], width=6), box(130, 402, 380, 62, BLUE), text(320, 443, "Its output is X", size=28, bold=True, fill=BLUE[1])])

    # 4. Draw it in three steps
    parts = [head("Draw from right to left")]
    for k, (t, col) in enumerate((("1. The last gate", AMBER), ("2. The brackets", PURPLE), ("3. The inputs", BLUE))):
        y = 60 + k * 138
        full, _, at = circuit(e2, 262, y + 22, 1.2, row=38, gap=26, sw=3.2, size=24)
        ox, oy = at[e2]
        a, n = at["A AND B"], at["NOT C"]
        parts += [box(16, y, 608, 130, WHITE), text(34, y + 74, t, size=25, bold=True, fill=col[1], anchor="start")]
        if k == 2:
            parts += full
        else:
            g, _, pins = gate("OR", ox - 76 * 1.2, oy, 1.2, sw=3.2)
            parts += [*g, text(ox + 16, oy + 9, "X", size=24, bold=True)]
            if k == 1:
                for kind, (px, py), pin in (("AND", a, pins[0]), ("NOT", n, pins[1])):
                    parts += [*gate(kind, px - 76 * 1.2, py, 1.2, sw=3.2)[0], f'<path d="M{px - 1:.1f} {py:.1f}H{px + 13:.1f}V{pin:.1f}H{px + 27:.1f}" stroke="{INK}" stroke-width="3.2" fill="none"/>']
    write("draw-in-three-steps", ALT["draw-steps"], parts)

    # 5. Read from the inputs
    c, _, at = circuit(e3, 56, 122, 2.3, row=136, gap=66, sw=4, size=36)
    (nx, ny), (mx, my) = at["NOT A"], at["NOT B"]
    write("read-from-the-inputs", ALT["read-circuit"], [
        head("Write each part on its wire"), *c, mono(nx + 28, ny - 22, "NOT A", 25, fill=PURPLE[1]), mono(mx + 28, my + 40, "NOT B", 25, fill=PURPLE[1]),
        text(150, 350, "1. Start here", size=24, bold=True, fill=PURPLE[1]), arrow("M250 342H400", color=LINE, width=5), text(500, 350, "2. End here", size=24, bold=True, fill=BLUE[1]),
        box(60, 384, 520, 74, GREEN), mono(320, 431, "X = (NOT A) AND (NOT B)", 32)])

    # 6. Same output
    parts = [head("Different circuits, same output")]
    for x, e in ((14, e3), (326, "NOT (A OR B)")):
        c, _, _ = circuit(e, x + 22, 132 if e == e3 else 146, 1.2, row=62 if e == e3 else 44, gap=18, sw=3, size=24, name=False)
        parts += [box(x, 62, 300, 400, WHITE), mono(x + 150, 100, e, 21 if e == e3 else 24), *c, *tt(e, x + 66, 236, cw=56, rh=42, size=24)]
    write("same-output-two-ways", ALT["same-output"], parts)

    # 7. The sprinkler
    drop = lambda x, y, r: f'<path transform="translate({x} {y}) rotate({r}) scale(1.25)" d="M0 -8Q6 0 5 3a5 5 0 0 1 -10 0Q-6 0 0 -8Z" fill="#0ea5e9" stroke="#0369a1" stroke-width="1.2"/>'
    drops = "".join(drop(*d) for d in ((300, 106, -55), (274, 110, -75), (250, 124, -110), (231, 145, -135), (217, 171, -155), (210, 199, -170), (340, 106, 55), (366, 110, 75), (390, 124, 110), (409, 145, 135), (423, 171, 155), (430, 199, 170))) + '<path d="M306 132Q262 100 226 150M334 132Q378 100 414 150M310 130Q280 76 200 128M330 130Q360 76 440 128" fill="none" stroke="#7dd3fc" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round"/>'
    parts = [head("Dry soil and no rain, so it is on"), *panel(20, 58, 600, 206, ("#bae6fd", "#f0f9ff"), "#b45309", 222, cloud(460, 190, .7) + hills(20, 600, 222)), '<path d="M20 222h600v6H20z" fill="#d97706"/><path d="M52 234l10 7l-4 9M128 240l16 -6l10 6M206 236l10 9l12 -3M428 240l16 -5l8 7M502 234l8 11l12 2M566 243l16 -7" fill="none" stroke="#78350f" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
             sun(556, 108, 27), f'<path d="M313 224V150H327V224Z" fill="#64748b" stroke="{INK}" stroke-width="3"/><path d="M302 224h36v9h-36z" fill="#475569" stroke="{INK}" stroke-width="2.5"/><rect x="294" y="134" width="52" height="19" rx="8" fill="#94a3b8" stroke="{INK}" stroke-width="3"/><circle cx="320" cy="133" r="7" fill="#64748b" stroke="{INK}" stroke-width="2.5"/>', drops]
    for x, h, c in ((74, 50, "#f472b6"), (112, 66, "#fb7185"), (150, 46, "#c084fc")):
        petals = "".join(f'<ellipse cx="{x}" cy="{222 - h - 8}" rx="5.5" ry="8" transform="rotate({k * 60} {x} {222 - h})" fill="{c}" stroke="#9d174d" stroke-width="1.6"/>' for k in range(6))
        parts.append(f'<path d="M{x} 224V{222 - h}" stroke="#3f6212" stroke-width="4.5"/><path d="M{x} {214 - h * .2:.0f}q-20 -2 -22 -18q18 0 22 18zM{x} {206 - h * .25:.0f}q20 -2 22 -18q-18 0 -22 18z" fill="#65a30d" stroke="#3f6212" stroke-width="1.8"/>{petals}<circle cx="{x}" cy="{222 - h}" r="6" fill="#facc15" stroke="#a16207" stroke-width="1.8"/>')
    for k, (t, n, v) in enumerate((("Button pressed?", "B", 0), ("Soil dry?", "D", 1), ("Raining?", "W", 0))):
        parts += [box(20 + k * 204, 276, 192, 92, BLUE if v else GREY), text(116 + k * 204, 310, t, size=22, bold=True), mono(92 + k * 204, 350, n + " ="), bit(144 + k * 204, 342, v, 18)]
    write("garden-sprinkler", ALT["sprinkler"], parts + [arrow("M320 372V392", width=5), box(126, 400, 392, 64, GREEN), text(150, 441, "The sprinkler is on", size=24, bold=True, anchor="start"), mono(436, 441, "X ="), bit(484, 432, 1, 18)])

    # 8. Hidden gate words
    parts = [head("Words that can hide a gate"), text(140, 88, "In the story", size=23, bold=True, fill=AMBER[1]), text(330, 88, "It can mean", size=23, bold=True, fill=PURPLE[1]), text(520, 88, "Example", size=23, bold=True, fill=GREEN[1])]
    for k, (w, g, a, b) in enumerate((("no", "NOT", "no rain:", "NOT R"), ("but only if", "AND", "but only if dark:", "... AND D"), ("but not", "AND NOT", "but not at night:", "... AND (NOT N)"), ("either", "OR", "either key or code:", "K OR C"))):
        y = 102 + k * 91
        parts += [box(20, y, 240, 80, AMBER), text(140, y + 50, f"\u201c{w}\u201d", size=29, bold=True), box(272, y, 126, 80, PURPLE), mono(335, y + 49, g, 25, fill=PURPLE[1]),
                  box(410, y, 210, 80, GREEN), text(515, y + 32, a, size=20), mono(515, y + 62, b, 21)]
    write("hidden-gate-words", ALT["hidden-gates"], parts)

    # 9. Compare every row
    want, got = [o for _, o in values(e2)], [o for _, o in values("(A OR B) OR (NOT C)")]
    parts = [head("Compare every row"), text(320, 76, "This circuit must do (A AND B) OR (NOT C)", size=22)]
    for x, w, t in ((110, 110, "A B C"), (240, 130, "Expected"), (390, 130, "This circuit")):
        parts += [f'<rect x="{x}" y="92" width="{w}" height="36" fill="#e2e8f0" stroke="{LINE}" stroke-width="2"/>', text(x + w / 2, 117, t, size=20, bold=True)]
    for r in range(8):
        y, good = 128 + r * 36, want[r] == got[r]
        for x, w, t in ((110, 110, f"{r:03b}"), (240, 130, want[r]), (390, 130, got[r])):
            parts += [f'<rect x="{x}" y="{y}" width="{w}" height="36" fill="{"#ffffff" if good else "#fee2e2"}" stroke="{LINE}" stroke-width="2"/>', mono(x + w / 2, y + 26, t, 23)]
        parts.append(f'<path d="M548 {y + 18}l8 9l15 -18" fill="none" stroke="{ON}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>' if good else cross(559, y + 18))
    write("compare-every-row", ALT["expected"], parts + [text(320, 452, "Two rows are different, so there is a mistake.", size=23, bold=True, fill=RED[1])])

    # 10. Three common mistakes
    parts = [head("It must do (A AND B) OR (NOT C)")]
    ring = lambda x, y, rx, ry: f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="none" stroke="{RED[1]}" stroke-width="4" stroke-dasharray="8 6"/>'
    for k, (t, a, b, e) in enumerate((("1. Wrong gate", "OR in place", "of AND", "(A OR B) OR (NOT C)"), ("2. Missing NOT", "C is not", "changed", "(A AND B) OR C"), ("3. Swapped wires", "B and C are in the", "wrong place", "(A AND C) OR (NOT B)"))):
        y = 60 + k * 138
        c, _, at = circuit(e, 262, y + 22, 1.2, row=38, gap=26, sw=3.2, size=24)
        parts += [box(16, y, 608, 130, WHITE), text(34, y + 42, t, size=24, bold=True, fill=RED[1], anchor="start"), text(34, y + 74, a, size=20, anchor="start"), text(34, y + 100, b, size=20, anchor="start"), *c]
        if k == 0: parts.append(ring(at["A OR B"][0] - 46, at["A OR B"][1], 54, 30))
        if k == 1: parts.append(ring(at["A AND B"][0] - 46, y + 98, 50, 16))
        if k == 2: parts += [ring(262, y + 54, 16, 11), ring(262, y + 98, 18, 18)]
    write("three-common-mistakes", ALT["three-mistakes"], parts)

    # 11. The rocket
    parts = [head("All three checks are right"), *panel(20, 58, 600, 212, ("#7dd3fc", "#f0f9ff"), "#94a3b8", 254, cloud(84, 132, 1.1) + cloud(430, 176, .8) + hills(20, 600, 254, "#a7f3d0", "#6ee7b7")), sun(540, 108, 28),
             "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="2"/>' for x, y, r in ((262, 250, 15), (285, 256, 14), (378, 250, 15), (355, 256, 14), (240, 258, 10), (400, 258, 10))), *rocket(320, 62, .96), f'<path d="M190 264H450" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>']
    for k, (t, n, v) in enumerate((("Crew ready?", "C", 1), ("Fuel leak?", "L", 0), ("Good weather?", "W", 1))):
        parts += [box(20 + k * 204, 280, 192, 92, BLUE if v else GREY), text(116 + k * 204, 314, t, size=22, bold=True), mono(92 + k * 204, 354, n + " ="), bit(144 + k * 204, 346, v, 18)]
    write("rocket-three-checks", ALT["rocket"], parts + [arrow("M320 376V396", width=5), box(126, 402, 392, 64, GREEN), text(150, 443, "The rocket launches", size=24, bold=True, anchor="start"), mono(436, 443, "X ="), bit(484, 434, 1, 18)])


def section_4():
    import make_logic_section4   # noqa: F401  (adds its alt text to ALT)
    mono = lambda x, y, t, size=26, **m: text(x, y, t, size=size, bold=True, mono=True, **m)
    xor, big, two, three = "(A OR B) AND (NOT (A AND B))", "((A OR B) AND C) OR (NOT A)", "A AND (B OR C)", "(A AND B) OR (A AND C)"
    major = "((A AND B) OR (B AND C)) OR (A AND C)"

    # 1. Junction
    g1, _, p1 = gate("OR", 400, 160, 2.3, sw=4)
    g2, _, p2 = gate("AND", 400, 310, 2.3, sw=4)
    parts = [head("One wire splits at a junction"), text(48, 247, "A", size=44, bold=True), bit(104, 232, 1, 24), wire(f"M130 232H262V{p1[0]:.0f}H402", 1, 6), wire(f"M262 232V{p2[0]:.0f}H402", 1, 6), *g1, *g2,
             f'<circle cx="262" cy="232" r="13" fill="{ON}" stroke="{INK}" stroke-width="3"/>', bit(346, p1[0] - 28, 1, 18), bit(346, p2[0] - 28, 1, 18),
             text(150, 330, "Junction", size=30, bold=True, fill=PURPLE[1]), arrow("M178 302L244 250", color=PURPLE[1], width=5),
             box(20, 396, 600, 64, GREEN), text(320, 437, "The same signal goes along every branch.", size=26, bold=True)]
    write("junction-one-wire-splits", ALT["junction"], parts)

    # 2. Joined or only crossing
    parts = [head("Look for the dot")]
    for x, dot, t, a, b in ((20, 1, "Dot: joined", "One signal.", "It goes both ways."), (330, 0, "No dot: they cross", "Two signals.", "They do not mix.")):
        cx = x + 145
        parts += [box(x, 66, 290, 392, GREEN if dot else AMBER), text(cx, 110, t, size=27, bold=True, fill=(GREEN if dot else AMBER)[1]), f'<rect x="{x + 25}" y="132" width="240" height="210" rx="8" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>']
        if dot:
            parts += [wire(f"M{x + 40} 237H{x + 250}", 1, 7), wire(f"M{cx} 237V326", 1, 7), f'<circle cx="{cx}" cy="237" r="14" fill="{ON}" stroke="{INK}" stroke-width="3"/>', bit(x + 66, 206, 1, 19), bit(x + 226, 206, 1, 19), bit(cx + 34, 300, 1, 19)]
        else:
            parts += [wire(f"M{cx} 146V328", 0, 7), wire(f"M{x + 40} 237H{x + 250}", 1, 7), bit(x + 66, 206, 1, 19), bit(x + 226, 206, 1, 19), bit(cx + 34, 170, 0, 19), bit(cx + 34, 304, 0, 19)]
        parts += [text(cx, 388, a, size=25, bold=True), text(cx, 426, b, size=24)]
    write("joined-or-crossing", ALT["joined"], parts)

    # 3. Column R
    c, _, at, _, _, _ = split_circuit(xor, 66, 64, 1.02, room=490, sw=3.2, size=24, tags=["A OR B", "A AND B", "NOT (A AND B)"])
    write("column-r", ALT["column-r"], [
        head("Four gates, three working columns"), *c, *tt(xor, 20, 254, cw=54, rh=41, size=25, work=["A OR B", "A AND B", "NOT (A AND B)"]),
        f'<rect x="{20 + 4 * 54}" y="254" width="54" height="205" fill="none" stroke="{PURPLE[1]}" stroke-width="6"/>', text(263, 245, "Column R", size=22, bold=True, fill=PURPLE[1]),
        box(366, 254, 254, 205, PURPLE), *(mono(384, 294 + k * 46, t, 25, anchor="start", **({"fill": PURPLE[1]} if k == 2 else {})) for k, t in enumerate(("P = A OR B", "Q = A AND B", "R = NOT Q", "X = P AND R")))])

    # 4. Sub-circuit
    order = ["C", "B", "A"]
    c, _, at, low, _, _ = split_circuit(big, 24, 66, 1.17, ins=order, room=500, sw=3.6, size=28)
    (px, py), (qx, qy) = at["A OR B"], at["(A OR B) AND C"]
    x0, y0 = px - 74 * 1.17 - 8, min(py, qy) - 42
    write("sub-circuit-in-a-box", ALT["sub-circuit"], [
        head("A small circuit inside a bigger circuit"), f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{qx - x0 + 10:.0f}" height="{max(py, qy) - y0 + 38:.0f}" rx="14" fill="{PURPLE[0]}" stroke="{PURPLE[1]}" stroke-width="4" stroke-dasharray="12 7"/>', *c,
        text(qx + 22, y0 + 26, "Sub-circuit", size=26, bold=True, fill=PURPLE[1], anchor="start"),
        box(20, 348, 600, 50, PURPLE), mono(320, 382, "Sub-circuit: (A OR B) AND C", 26, fill=PURPLE[1]), box(20, 410, 600, 54, BLUE), mono(320, 446, "X = ((A OR B) AND C) OR (NOT A)", 28)])

    # 5. The big table
    parts = [head("Fill in P, Q and R. Then find X"), *tt(big, 68, 66, cw=72, rh=36, size=23, work=["A OR B", "(A OR B) AND C", "NOT A"])]
    for k, (t, col) in enumerate((("P = A OR B", PURPLE), ("Q = P AND C", PURPLE), ("R = NOT A", PURPLE), ("X = Q OR R", BLUE))):
        parts += [box(20 + k % 2 * 306, 400 + k // 2 * 38, 294, 34, col, rx=6, sw=2), mono(167 + k % 2 * 306, 424 + k // 2 * 38, t, 23)]
    write("big-circuit-table", ALT["big-table"], parts)

    # 6. Equivalent circuits
    c1, _, _, _, _, _ = split_circuit(three, 4, 124, .8, sw=3, size=22)
    c2, _, _ = circuit(two, 364, 138, 1.12, row=44, gap=16, sw=3, size=22)
    out = [o for _, o in values(two)]
    parts = [head("Different gates, same output"), box(10, 62, 296, 232, WHITE), box(346, 62, 284, 232, WHITE), mono(158, 98, three, 20), mono(488, 98, two, 22), *c1, *c2, text(326, 196, "=", size=44, bold=True, fill=GREEN[1]),
             text(158, 278, "3 gates", size=24, bold=True, fill=AMBER[1]), text(488, 278, "2 gates", size=24, bold=True, fill=GREEN[1]), arrow("M158 300V324", width=5), arrow("M488 300V324", width=5),
             box(10, 332, 620, 130, GREEN), text(320, 364, "The same X in every row", size=25, bold=True, fill=GREEN[1])]
    for k, v in enumerate(out):
        x = 26 + k * 74
        parts += [f'<rect x="{x}" y="376" width="70" height="74" rx="4" fill="{"#bbf7d0" if v else "#ffffff"}" stroke="{LINE}" stroke-width="2"/>', mono(x + 35, 401, f"{k:03b}", 20, fill="#475569"), text(x + 35, 440, v, size=32, bold=True)]
    write("equivalent-circuits", ALT["equivalent"], parts)

    # 7. Take the letter out
    part = lambda x, y, t, col=None: (f'<rect x="{x - 4}" y="{y - 31}" width="26" height="42" rx="5" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>' if col else "")
    parts = [head("Write A once, and save a gate")]
    for k, (t, a, col) in enumerate((("(A AND B) OR (A AND C)", "1. A is in both brackets.", WHITE), ("A AND (     )", "2. Write A one time, then AND.", WHITE), ("A AND (B OR C)", "3. Put what is left in the brackets.", GREEN))):
        y = 62 + k * 134
        x0 = 320 - len(t) * 18 / 2
        parts += [box(20, y, 600, 122, col), text(40, y + 36, a, size=24, bold=True, anchor="start", fill=PURPLE[1])]
        parts += [f'<rect x="{x0 + i * 18 - 3:.0f}" y="{y + 58}" width="24" height="42" rx="5" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3"/>' for i, ch in enumerate(t) if ch == "A" and (i == 0 or t[i - 1] in "( ") and t[i:i + 3] != "AND"]
        parts.append(mono(320, y + 91, t, 30).replace(" xml:space", f' textLength="{len(t) * 18}" xml:space'))
        parts.append(text(604, y + 36, ("3 gates", "", "2 gates")[k], size=22, bold=True, anchor="end", fill=(AMBER, AMBER, GREEN)[k][1]))
    write("write-the-letter-once", ALT["take-out"], parts)

    # 8. Majority
    parts = [head("A majority is more than half")]
    for k in range(4):
        y, yes = 62 + k * 100, k > 1
        parts += [box(20, y, 600, 90, GREEN if yes else GREY)]
        for j in range(3):
            x, v = 66 + j * 84, j < k
            parts += [f'<path d="M{x - 27} {y + 82}q0 -33 27 -33q27 0 27 33z" fill="{"#16a34a" if v else "#64748b"}" stroke="{INK}" stroke-width="3"/>' + face(x, y + 30, 17, ("#7c2d12", "#111827", "#b45309")[j], bool(v)), text(x, y + 74, v and 1 or 0, size=22, bold=True, fill="#ffffff")]
        parts += [text(300, y + 40, f"{k} of 3 say yes", size=25, bold=True, anchor="start"), text(300, y + 72, "Majority" if yes else "Not a majority", size=23, anchor="start", bold=yes, fill=GREEN[1] if yes else INK), mono(534, y + 55, "X =", 25), bit(588, y + 46, int(yes), 21)]
    write("majority-of-three", ALT["majority"], parts)

    # 9. The majority circuit
    c, _, at, _, _, _ = split_circuit(major, 30, 66, 1.28, room=470, sw=3.6, size=29, tags=["A AND B", "B AND C", "A AND C"])
    write("majority-circuit", ALT["majority-circuit"], [
        head("Check the pairs, then join them"), *c, *(p for k, t in enumerate(("P = A AND B", "Q = B AND C", "R = A AND C")) for p in (box(14 + k * 206, 366, 200, 44, PURPLE, sw=2), mono(114 + k * 206, 396, t, 24))),
        box(14, 418, 612, 48, BLUE), mono(320, 451, "X = (P OR Q) OR R", 28)])

    # 10. The plan of the lab
    parts = [head("Two ways to open the door")]
    for x, on, t, a, b in ((20, 0, "Alarm off", "Pull the lever.", "L = 1 opens the door."), (330, 1, "Alarm on", "Use the code.", "C = 1 opens the door.")):
        col = RED if on else BLUE
        parts += [box(x, 62, 290, 398, col), text(x + 172, 112, t, size=29, bold=True, fill=col[1]), mono(x + 172, 146, f"A = {on}", 26),
                  siren(x + 30, 138, on, .8), arrow(f"M{x + 145} 156V194", color=col[1], width=6)]
        if on:
            parts += [f'<rect x="{x + 85}" y="206" width="120" height="116" rx="10" fill="#1e293b" stroke="{INK}" stroke-width="3"/>', mono(x + 145, 252, "4 2 7", 28, fill="#86efac"), text(x + 145, 298, "OK", size=30, bold=True, fill="#86efac")]
        else:
            parts += [lever(x + 112, 222)]
        parts += [text(x + 145, 372, a, size=27, bold=True), text(x + 145, 416, b, size=24)]
    write("escape-room-plan", ALT["escape-plan"], parts)
    glitch_pictures()


def glitch_pictures():
    """Glitch, our own gremlin: a purple blob with three eyes, zigzag hair and a plug for a tail. Loose with a spanner, and caught in a jar."""
    def body(eyes, mouth, arms):
        return (f'<path d="M66 74q22 6 18 -16" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round"/><path d="M78 58h12v-9h-12zM81 49v-7M87 49v-7" fill="#94a3b8" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
                f'{arms}<path d="M20 78Q14 40 28 34L30 20L38 30L46 14L54 30L64 20L64 34Q78 42 72 78Q66 84 60 79Q53 86 46 79Q39 86 32 79Q26 84 20 78Z" fill="#a855f7" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>{eyes}{mouth}')
    eye = lambda x, y, r, px, py: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{INK}" stroke-width="2.2"/><circle cx="{x + px}" cy="{y + py}" r="{r * .42:.1f}" fill="{INK}"/>'
    loose = body(eye(32, 48, 7, 2, 1) + eye(46, 42, 8, 2, 1) + eye(60, 48, 7, 2, 1), f'<path d="M30 60Q46 76 62 60Q46 66 30 60Z" fill="#ffffff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>',
                 f'<path d="M20 62L9 46" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M12 50L5 26" stroke="#64748b" stroke-width="6" stroke-linecap="round"/><path d="M0 24a7 7 0 1 1 10 -3" fill="none" stroke="#64748b" stroke-width="5" stroke-linecap="round"/>')
    caught = (f'<g transform="translate(17 25) scale(.68)">{body(eye(32, 48, 9, 0, 0) + eye(46, 42, 10, 0, 0) + eye(60, 48, 9, 0, 0), f"""<ellipse cx="46" cy="66" rx="6" ry="7" fill="{INK}"/>""", "")}</g>'
              f'<path d="M22 14H74V20Q86 24 86 34V84Q86 92 78 92H18Q10 92 10 84V34Q10 24 22 20Z" fill="#bae6fd" fill-opacity=".35" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><rect x="18" y="4" width="60" height="12" rx="4" fill="#facc15" stroke="{INK}" stroke-width="3"/><path d="M20 38V74" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>')
    for name, title, art in (("glitch-loose", "Glitch the gremlin with a spanner", loose), ("glitch-caught", "Glitch the gremlin in a jar", caught)):
        (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -2 104 100" width="96" height="96" role="img"><title>{title}</title>{art}</svg>\n', encoding="utf-8")
        print("wrote", name)


def rocket(x, y, s=1.0):
    """A rocket with its tip at x, y, 200 * s high, with flames."""
    return [f'<g transform="translate({x} {y}) scale({s})" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M-24 164Q-30 188 -8 206Q-4 196 0 210Q4 196 8 206Q30 188 24 164Z" fill="#f97316" stroke="#9a3412"/><path d="M-12 164Q-14 184 0 196Q14 184 12 164Z" fill="#fde047" stroke="none"/><path d="M-18 156H18L22 168H-22Z" fill="#475569"/>'
            '<path d="M-34 96Q-60 116 -62 150V170L-26 150Z" fill="#dc2626"/><path d="M34 96Q60 116 62 150V170L26 150Z" fill="#dc2626"/><path d="M0 0Q38 44 36 104Q34 140 24 158H-24Q-34 140 -36 104Q-38 44 0 0Z" fill="#e2e8f0" data-solid=""/><path d="M-22 60Q-29 100 -16 148" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity=".9"/>'
            '<path d="M0 0Q20 22 29 50H-29Q-20 22 0 0Z" fill="#dc2626"/><path d="M-35 116H35L33 128H-33Z" fill="#dc2626"/><circle cx="0" cy="84" r="19" fill="#94a3b8"/><circle cx="0" cy="84" r="13" fill="#38bdf8" stroke-width="2.5"/><path d="M-8 82a9 9 0 0 1 7 -8" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/><path d="M0 122V166" stroke="#7f1d1d" stroke-width="8" stroke-linecap="round"/><path d="M-26 140h52" fill="none" stroke-width="1.5" opacity=".5"/></g>']


if __name__ == "__main__":
    import make_logic_section2, make_logic_section3, make_logic_section4   # noqa: E401,F401  (they add their alt text to ALT)
    for draw in (section_1_expressions, section_2_expressions, section_3_expressions, section_4_expressions):
        draw()
    if "new" in sys.argv:   # only the diagrams above
        sys.exit()
    section_1()
    section_2()
    section_3()
    section_4()
