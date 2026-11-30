"""Bug hotel diagrams (v109). Writes images/make-a-bug-hotel*.svg and scripts/bug_alts.json.

Views: garden side view (spot), cut-away side view (frame), cane close-up, labelled front view, side view with straps,
and close-ups of plugged cane ends.  Run:  python3 scripts/make_bug_hotel_diagrams.py
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
SLUG = "make-a-bug-hotel"
WOOD_D = "#8a4b1e"
CREAM = "#fdf3d0"
CANE = "#d9b26a"

XDEFS = ('<defs>'
         '<linearGradient id="bh-roof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8672a"/><stop offset="1" stop-color="#8a4b1e"/></linearGradient>'
         '<linearGradient id="bh-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9a566"/><stop offset="1" stop-color="#b57d3f"/></linearGradient>'
         '<linearGradient id="bh-brick" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9775a"/><stop offset="1" stop-color="#b4513a"/></linearGradient>'
         '<linearGradient id="bh-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0f2fe"/><stop offset="1" stop-color="#f8fafc"/></linearGradient>'
         '<linearGradient id="bh-grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#86c46b"/><stop offset="1" stop-color="#5fa04a"/></linearGradient>'
         '<linearGradient id="bh-bamboo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9d58a"/><stop offset="1" stop-color="#b8a04c"/></linearGradient>'
         '</defs>')


def poly(pts, fill, stroke="#475569", sw=2, op=1):
    return P("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z", fill, stroke, sw, op)


def lab(px, py, tx, ty, lines, anchor="middle", color=INK, size=13, below=False):
    if isinstance(lines, str):
        lines = [lines]
    ends = ty - size - 2 if below else ty + 7 + (len(lines) - 1) * (size + 3)
    lx = tx
    if anchor == "start":
        lx, ends = tx - 6, ty - 4
    elif anchor == "end":
        lx, ends = tx + 6, ty - 4
    out = (f'<circle cx="{px}" cy="{py}" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>' + L(px, py, lx, ends, "#64748b", 1.5))
    for i, t in enumerate(lines):
        out += T(tx, ty + i * (size + 3), t, size, anchor, i == 0, color)
    return out


def write(name, title, desc, body, n=None, cap=None, sub=None):
    (OUT / f"{name}.svg").write_text(scene(name, title, desc, [XDEFS] + body, n, cap, sub), encoding="utf-8")
    return name + ".svg", desc


def brick(x, y, w=44, h=22):
    return R(x, y, w, h, "url(#bh-brick)", "#7c2d12", 2, 2) + L(x + w * .5, y, x + w * .5, y + h, "#7c2d12", 1.2)


def sun(cx, cy, r=24, rays=10):
    out = "".join(L(cx + (r + 6) * math.cos(a), cy + (r + 6) * math.sin(a), cx + (r + 16) * math.cos(a), cy + (r + 16) * math.sin(a), "#f59e0b", 3)
                  for a in [i * 2 * math.pi / rays for i in range(rays)])
    return out + E(cx, cy, r, r, "#fde047", "#f59e0b", 3)


def ladybird(cx, cy, s=1.0):
    return (E(cx, cy, 11 * s, 9 * s, "#dc2626", "#7f1d1d", 1.6) + E(cx - 10 * s, cy, 5 * s, 5 * s, "#1e293b", "#1e293b", 1)
            + L(cx, cy - 9 * s, cx, cy + 9 * s, "#7f1d1d", 1.4)
            + "".join(E(cx + dx * s, cy + dy * s, 1.8 * s, 1.8 * s, "#1e293b", "none", 0) for dx, dy in [(-3, -4), (-3, 4), (5, -4), (5, 4)]))


def bee(cx, cy, s=1.0):
    return (E(cx - 4 * s, cy - 8 * s, 9 * s, 5 * s, "#e0f2fe", "#7dd3fc", 1.4, -25) + E(cx + 4 * s, cy - 9 * s, 9 * s, 5 * s, "#e0f2fe", "#7dd3fc", 1.4, 25)
            + E(cx, cy, 14 * s, 8 * s, "#fcd34d", "#78350f", 1.8)
            + L(cx - 3 * s, cy - 8 * s, cx - 3 * s, cy + 8 * s, "#78350f", 3) + L(cx + 5 * s, cy - 7 * s, cx + 5 * s, cy + 7 * s, "#78350f", 3))


# ---- the six fillings, each drawn inside a box (x, y, w, h) ----------------------------------------
def fill_canes(x, y, w, h):
    out = R(x, y, w, h, CREAM, "none", 0)
    cols, rows = int(w // 22), int(h // 22)
    sizes = [7, 10, 5, 9, 6, 8, 4, 10]
    k = 0
    for r in range(rows):
        for c in range(cols):
            cx, cy = x + 12 + c * 22 + (11 if r % 2 else 0), y + 12 + r * 20
            if cx + 11 > x + w:
                continue
            ro = sizes[k % len(sizes)] + 3
            out += E(cx, cy, ro + 2, ro + 2, "url(#bh-bamboo)", "#7c6a2a", 1.4) + E(cx, cy, ro - 2, ro - 2, "#5b3a1a", "none", 0)
            k += 1
    return out


def fill_tubes(x, y, w, h):
    out = R(x, y, w, h, CREAM, "none", 0)
    for r in range(int(h // 34)):
        for c in range(int(w // 34)):
            cx, cy = x + 20 + c * 34, y + 20 + r * 34
            out += E(cx, cy, 14, 14, "#d9b88a", "#8a6a3a", 1.6)
            for rr in (10, 6):
                out += E(cx, cy, rr, rr, "none", "#8a6a3a", 1.2)
            out += E(cx, cy, 2.5, 2.5, "#5b3a1a", "none", 0)
    return out


def fill_cones(x, y, w, h):
    out = R(x, y, w, h, CREAM, "none", 0)
    for cx, cy in [(x + w * .28, y + h * .32), (x + w * .72, y + h * .3), (x + w * .5, y + h * .68), (x + w * .15, y + h * .72), (x + w * .86, y + h * .72)]:
        out += E(cx, cy, 15, 20, "#8a5a2b", "#4a2a12", 1.6)
        out += "".join(P(f"M{cx - 13 + i * 0} {cy - 10 + i * 8} Q{cx} {cy - 4 + i * 8} {cx + 13} {cy - 10 + i * 8}", stroke="#4a2a12", sw=1.4) for i in range(4))
    return out


def fill_leaves(x, y, w, h):
    out = R(x, y, w, h, "#fbf0cf", "none", 0)
    for i in range(26):
        sx, sy = x + 8 + (i * 37) % int(w - 16), y + 8 + (i * 23) % int(h - 16)
        ang = (i * 47) % 180
        col = "#c2933a" if i % 3 else "#a86a2a"
        out += f'<g transform="rotate({ang} {sx} {sy})">' + L(sx - 11, sy, sx + 11, sy, col, 3) + '</g>'
    for i in range(5):
        lx, ly = x + 18 + (i * 53) % int(w - 36), y + 16 + (i * 31) % int(h - 32)
        out += E(lx, ly, 11, 6, "#b7791f", "#78350f", 1.2, (i * 40) % 90)
    return out


def fill_bark(x, y, w, h):
    out = R(x, y, w, h, "#f3e4c0", "none", 0)
    for i, (bx, by, bw, bh) in enumerate([(.06, .1, .5, .32), (.4, .22, .52, .3), (.08, .55, .45, .34), (.5, .6, .42, .3)]):
        out += R(x + w * bx, y + h * by, w * bw, h * bh, "#7a5230" if i % 2 else "#6b4423", "#3b2410", 1.6, 3)
        out += L(x + w * bx + 6, y + h * by + 8, x + w * (bx + bw) - 6, y + h * by + 8, "#a47a4a", 1.4)
    out += L(x + w * .1, y + h * .46, x + w * .6, y + h * .5, "#5b3a1a", 3) + L(x + w * .55, y + h * .92, x + w * .95, y + h * .55, "#5b3a1a", 3)
    return out


def fill_log(x, y, w, h):
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) / 2 - 5
    out = R(x, y, w, h, CREAM, "none", 0) + E(cx, cy, r, r, "#d9a566", "#6b4423", 2.5) + E(cx, cy, r * .66, r * .66, "none", "#b57d3f", 1.4)
    for k, (dx, dy, rr) in enumerate([(-.5, -.35, 4), (.1, -.55, 5), (.5, -.1, 3.5), (-.3, .25, 5), (.25, .45, 4), (0, 0, 3)]):
        out += E(cx + dx * r, cy + dy * r, rr, rr, "#3b2410", "none", 0)
    return out


FILLS = [fill_canes, fill_tubes, fill_cones, fill_leaves, fill_bark, fill_log]


def hotel_front(x0, y0, w, h, labels=None):
    """Front of the finished hotel: sloping roof, 3 x 2 sections, bricks underneath. (x0, y0) = top-left of the frame."""
    out = poly([(x0 - 16, y0), (x0 + w + 16, y0), (x0 + w - 2, y0 - 24), (x0 + 2, y0 - 24)], "url(#bh-roof)", "#4a2a12", 2.5)
    out += R(x0, y0, w, h, "url(#bh-wood)", "#6b4423", 3, 3)
    cw, ch = (w - 16) / 3, (h - 16) / 2
    for i, f in enumerate(FILLS):
        c, r = i % 3, i // 3
        bx, by = x0 + 8 + c * cw + (3 if c else 0), y0 + 8 + r * ch + (3 if r else 0)
        bw, bh = cw - (3 if c else 0) - (3 if c < 2 else 0) + (3 if c == 1 else 0), ch - 3
        out += f'<clipPath id="bhc{x0:.0f}{i}"><rect x="{bx:.1f}" y="{by:.1f}" width="{cw - 3:.1f}" height="{ch - 3:.1f}" rx="2"/></clipPath>'
        out += f'<g clip-path="url(#bhc{x0:.0f}{i})">{f(bx, by, cw - 3, ch - 3)}</g>'
        if labels:
            out += R(bx, by + ch - 3 - 30, cw - 3, 30, "#ffffffe6", "none", 0)
            out += T(bx + (cw - 3) / 2, by + ch - 3 - 17, labels[i][0], 12, "middle", True, INK) + T(bx + (cw - 3) / 2, by + ch - 3 - 4, labels[i][1], 11, "middle", False, "#475569")
    out += L(x0 + 8 + cw, y0 + 8, x0 + 8 + cw, y0 + h - 8, "#6b4423", 3) + L(x0 + 8 + 2 * cw, y0 + 8, x0 + 8 + 2 * cw, y0 + h - 8, "#6b4423", 3)
    out += L(x0 + 8, y0 + 8 + ch, x0 + w - 8, y0 + 8 + ch, "#6b4423", 3)
    return out


results = {}

# ======== MAIN ========
body = [R(20, 236, 480, 8, "url(#bh-grass)", "#3f7d2f", 1.5, 3),
        brick(110, 214, 54), brick(356, 214, 54),
        hotel_front(72, 66, 376, 148),
        ladybird(486, 150, 1.0), bee(34, 150, 1.0)]
results[0] = write(SLUG, "Bug hotel",
                   "The front of a finished bug hotel: a wooden frame with a sloping roof, standing on two bricks, divided into six sections filled with bamboo canes, rolled cardboard, pinecones, dry leaves and straw, bark and twigs, and a drilled log. A bee and a ladybird fly beside it.",
                   body, None, "A finished bug hotel", "A different material in every section")

# ======== 1 choose the spot ========
body = [R(0, 0, 520, 240, "url(#bh-sky)", "none", 0), R(0, 240, 520, 16, "url(#bh-grass)", "none", 0), L(0, 240, 520, 240, "#3f7d2f", 3),
        sun(70, 92, 24),
        # wall
        R(392, 70, 44, 170, "#cbd5e1", "#64748b", 2.5, 2), "".join(L(392, 70 + i * 28, 436, 70 + i * 28, "#94a3b8", 1.5) for i in range(1, 6)),
        # hotel on bricks, mounted against the wall, open front facing the sun
        brick(318, 214, 40, 20), brick(318, 194, 40, 20) if False else "",
        R(312, 140, 80, 76, "url(#bh-wood)", "#6b4423", 3, 2), R(318, 148, 68, 60, CREAM, "#6b4423", 1.5, 1), L(318, 178, 386, 178, "#6b4423", 2), L(352, 148, 352, 208, "#6b4423", 2),
        poly([(300, 140), (392, 140), (392, 122), (306, 126)], "url(#bh-roof)", "#4a2a12", 2),
        # sun rays to the hotel
        L(100, 106, 300, 168, "#f59e0b", 2.5, "7 6"), L(96, 96, 300, 150, "#f59e0b", 2.5, "7 6"),
        # wind blocked by the wall
        arrow(500, 120, 442, 120, "#64748b", 3), arrow(500, 150, 442, 150, "#64748b", 3), T(480, 106, "wind", 12, "middle", True, "#475569"),
        # flowers
        "".join(L(x, 240, x, 216, "#3f7d2f", 3) + E(x, 212, 6, 6, c, "#7f1d1d", 1.2) for x, c in [(150, "#f472b6"), (176, "#fbbf24"), (204, "#f472b6"), (232, "#fbbf24")]),
        bee(246, 190, .8),
        lab(345, 160, 190, 262, ["Faces the sun", "south or south-east in the northern hemisphere"], "middle", "#b45309", 12) if False else "",
        T(150, 276, "Open front faces the sun", 13, "middle", True, "#b45309"), T(150, 292, "(south or south-east, in the northern hemisphere)", 11, "middle", False, "#475569"),
        T(400, 276, "Raised off the ground,", 13, "middle", True, INK), T(400, 292, "with a wall as a wind shelter", 12, "middle", False, "#475569"),
        T(190, 232, "", 1)]
results[1] = write(f"{SLUG}-step1", "Choose the spot",
                   "A garden scene. A bug hotel on two bricks stands against a wall, its open front facing the sun, with flowers nearby. Grey arrows show the wind being stopped by the wall.",
                   body, 1)

# ======== 2 the frame (cut-away side view) ========
fx0, fx1, fy0, fy1 = 150, 400, 108, 226
body = [R(20, 238, 480, 8, "url(#bh-grass)", "#3f7d2f", 1.5, 3), brick(180, 226, 44, 12) if False else "",
        # cut-away interior
        R(fx0, fy0, fx1 - fx0, fy1 - fy0, "#fffbea", "#6b4423", 2.5, 1),
        L(fx0, 168, fx1, 168, "#6b4423", 2.5),  # divider
        # back panel and floor
        R(fx1 - 8, 92, 10, fy1 - 92 + 6, "url(#bh-wood)", "#6b4423", 2.5, 1), R(fx0 - 4, fy1, fx1 - fx0 + 14, 8, "url(#bh-wood)", "#6b4423", 2.5, 1),
        # sloping roof that hangs over the front
        poly([(fx0 - 36, 118), (fx1 + 4, 84), (fx1 + 4, 98), (fx0 - 36, 132)], "url(#bh-roof)", "#4a2a12", 2.5),
        # rain running off
        "".join(P(f"M{x} {y} q3 7 0 11", stroke="#38bdf8", sw=3) for x, y in [(210, 58), (270, 52), (330, 46)]),
        arrow(176, 106, 128, 112, "#38bdf8", 2.5) if False else "",
        # feet
        brick(174, 234, 44, 8) if False else "",
        T(fx0 + 6, fy1 - 8, "", 1),
        # labels
        lab(fx0 - 28, 126, 70, 74, ["Roof slopes forward", "and hangs over the front"], "middle", "#8a4b1e", 12),
        lab(fx1 + 2, 150, 418, 154, ["Solid back:", "nothing falls", "out of it"], "start", INK, 12),
        lab(fx0, 190, 138, 194, ["Open front:", "bugs go in here"], "end", TEAL, 12),
        # depth dimension
        L(fx0, 258, fx1, 258, "#475569", 2), P(f"M{fx0} 252 v12 M{fx1} 252 v12", stroke="#475569", sw=2),
        T((fx0 + fx1) / 2, 276, "Inside depth about 15 to 20 cm", 13, "middle", True, INK)]
results[2] = write(f"{SLUG}-step2", "Pick a box with a roof and back",
                   "A cut-away side view of an empty bug hotel frame. A sloping roof hangs over the open front and rain runs off it. A solid back panel is on the right, one shelf divides the inside, and a bracket underneath shows the inside depth is about 15 to 20 centimetres.",
                   body, 2)

# ======== 4 cut canes just after a joint ========
def cane(x, y, w, h=22, nodes=()):
    out = R(x, y, w, h, "url(#bh-bamboo)", "#7c6a2a", 2.5, 4)
    for nx in nodes:
        out += R(nx - 3, y - 2, 6, h + 4, "#8a7326", "#5b4b14", 1.5, 2)
    return out
body = [cane(30, 80, 260, 22, (130, 230)),
        L(180, 62, 180, 124, "#dc2626", 3, "7 5"), T(180, 52, "Cut here", 13, "middle", True, "#b91c1c"),
        T(155, 142, "just after a joint", 12, "middle", True, "#475569"),
        arrow(300, 92, 340, 92, TEAL, 3),
        # result: piece cut-away showing the sealed back and open front
        R(360, 62, 130, 60, "url(#bh-bamboo)", "#7c6a2a", 2.5, 8),
        R(372, 74, 118, 36, "#5b3a1a", "none", 0), R(360, 62, 14, 60, "#8a7326", "#5b4b14", 2, 4),
        poly([(490, 62), (490, 122), (498, 116), (498, 68)], "#d9c27a", "#7c6a2a", 2),
        lab(367, 119, 367, 164, ["Joint at the back", "seals the hole"], "middle", "#8a6a14", 12, True),
        lab(493, 92, 462, 206, ["Open end faces out:", "this is the door"], "middle", TEAL, 12) if False else "",
        lab(494, 92, 436, 48, ["Open end faces out"], "middle", TEAL, 12, False),
        L(360, 190, 490, 190, "#475569", 2), P("M360 184 v12 M490 184 v12", stroke="#475569", sw=2), T(425, 208, "15 to 20 cm", 13, "middle", True, INK),
        R(30, 226, 200, 40, "#fff7ed", "#b45309", 2, 10), T(130, 244, "Wear gloves and eye protection", 12, "middle", True, "#b45309"),
        T(130, 259, "when you saw or cut", 12, "middle", True, "#b45309")]
results[4] = write(f"{SLUG}-step4", "Cut the canes",
                   "A bamboo cane with a red dashed cut line just after a joint. An arrow leads to a cut piece shown in section: a joint seals the back end, the front end is open and faces out, and the piece is 15 to 20 centimetres long. A note reminds you to wear gloves and eye protection.",
                   body, 4)

# ======== 6 fill each section (front view with labels) ========
LBL = [("Canes", "solitary bees"), ("Rolled cardboard", "lacewings"), ("Pinecones", "ladybirds"),
       ("Leaves and straw", "beetles"), ("Bark and twigs", "woodlice"), ("Drilled log", "solitary bees")]
body = [hotel_front(40, 62, 440, 212, LBL)]
results[6] = write(f"{SLUG}-step6", "Fill every section differently",
                   "The front of a bug hotel with six labelled sections: canes for solitary bees, rolled cardboard for lacewings, pinecones for ladybirds, dry leaves and straw for beetles, bark and twigs for woodlice, and a drilled log for solitary bees.",
                   body, 6, None, None)

# ======== 9 fix it firmly ========
body = [R(0, 0, 520, 236, "url(#bh-sky)", "none", 0), R(0, 236, 520, 16, "url(#bh-grass)", "none", 0), L(0, 236, 520, 236, "#3f7d2f", 3),
        # fence post and panel
        R(400, 56, 22, 180, "#a8a29e", "#57534e", 2.5, 2), R(422, 70, 70, 150, "#d6b98a", "#8a6a3a", 2, 2),
        "".join(L(422, 90 + i * 30, 492, 90 + i * 30, "#8a6a3a", 1.5) for i in range(4)),
        # hotel (side view) on bricks
        brick(250, 214, 44, 22), brick(300, 214, 44, 22),
        R(246, 134, 150, 80, "#fffbea", "#6b4423", 3, 2), L(246, 174, 396, 174, "#6b4423", 2.5), R(388, 124, 12, 96, "url(#bh-wood)", "#6b4423", 2.5, 1),
        poly([(222, 142), (402, 120), (402, 134), (222, 156)], "url(#bh-roof)", "#4a2a12", 2.5),
        # twine around the post (two straps)
        P("M396 150 H424 M396 198 H424", stroke="#a16207", sw=4), E(410, 150, 7, 7, "#fde68a", "#a16207", 2), E(410, 198, 7, 7, "#fde68a", "#a16207", 2),
        # shake test
        P("M230 112 l-22 0 M230 112 l8 -6 M230 112 l8 6", stroke="#dc2626", sw=3) if False else "",
        arrow(236, 100, 206, 100, "#64748b", 3), arrow(206, 116, 236, 116, "#64748b", 3), T(176, 112, "shake", 12, "middle", True, "#475569"),
        lab(408, 150, 394, 76, ["Tie it to a post, fence or wall", "with strong twine or brackets"], "end", INK, 13),
        T(150, 276, "On bricks: off wet ground", 13, "middle", True, INK), T(150, 292, "so it stays dry", 12, "middle", False, "#475569"),
        T(400, 276, "Give it a gentle shake:", 13, "middle", True, GREEN), T(400, 292, "it must not move", 13, "middle", True, GREEN)]
results[9] = write(f"{SLUG}-step9", "Fix it firmly",
                   "A side view of a bug hotel standing on two bricks and tied to a fence post with two loops of twine. Two grey arrows show a gentle shake test, and text says it must not move.",
                   body, 9)

# ======== 10 signs of life ========
def cane_end(cx, cy, kind):
    out = E(cx, cy, 46, 46, "url(#bh-bamboo)", "#7c6a2a", 3) + E(cx, cy, 33, 33, "none", "#a8932f", 1.5)
    if kind == "empty":
        out += E(cx, cy, 26, 26, "#3b2410", "none", 0)
    elif kind == "mud":
        out += E(cx, cy, 26, 26, "#7a5a3a", "#4a3220", 2)
        out += "".join(E(cx + dx, cy + dy, 3, 2.5, "#9a7a56", "none", 0) for dx, dy in [(-10, -8), (6, -12), (11, 4), (-6, 9), (0, 0), (-14, 3)])
    else:
        out += E(cx, cy, 26, 26, "#3b2410", "none", 0)
        for k, r in enumerate((24, 19, 14, 9)):
            out += E(cx, cy, r, r, "#4d9a3f" if k % 2 == 0 else "#6bb85a", "#2f6b27", 1.5)
    return out
body = [cane_end(100, 120, "empty"), cane_end(260, 120, "mud"), cane_end(420, 120, "leaf"),
        T(100, 196, "Empty hole", 14, "middle", True, INK), T(100, 213, "nothing yet", 12, "middle", False, "#475569"),
        T(260, 196, "Mud plug", 14, "middle", True, GREEN), T(260, 213, "a mason bee has laid eggs", 12, "middle", False, "#475569"),
        T(420, 196, "Leaf plug", 14, "middle", True, GREEN), T(420, 213, "a leafcutter bee has laid eggs", 12, "middle", False, "#475569"),
        tick(260, 242), tick(420, 242),
        T(260, 276, "Plugged holes are a good sign. Do not open them.", 13, "middle", True, INK) if False else "",
        T(260, 284, "Plugged holes are a good sign: look from a distance and leave them alone", 12, "middle", True, INK)]
results[10] = write(f"{SLUG}-step10", "Signs that someone has moved in",
                   "Three close-ups of the ends of bamboo canes. The first is an empty dark hole. The second is sealed with a mud plug, and the third with a plug of green leaf pieces. Ticks on the plugged ones show these are good signs that bees have laid eggs.",
                   body, 10)

(Path(__file__).resolve().parent / "bug_alts.json").write_text(json.dumps({str(k): list(v) for k, v in results.items()}, indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", sorted(results))
