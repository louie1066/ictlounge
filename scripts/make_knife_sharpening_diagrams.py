"""Knife-sharpening diagrams (v108). Writes images/sharpen-kitchen-knives*.svg and prints the CSV cells.

Views used: END-ON (looking along the blade from the handle end, so the blade shows as a thin wedge and the
sharpening angle is visible), BLADE-FACE (side of the knife) and close-up cross-sections in magnifier rings.
Run:  python3 scripts/make_knife_sharpening_diagrams.py
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
SLUG = "sharpen-kitchen-knives"

STEEL = "#cfd8e3"
STEEL_D = "#475569"
STONE_TOP = "#d6cfc4"
STONE_FRONT = "#b9b0a2"
STONE_SIDE = "#a39a8c"
SKIN = "#f2c29b"
SKIN_D = "#b9835c"
INKBLUE = "#1d3a8a"
MARK = "#d97706"

XDEFS = ('<defs>'
         '<linearGradient id="ks-stone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfc7ba"/><stop offset="1" stop-color="#a99f90"/></linearGradient>'
         '<linearGradient id="ks-cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfdbfe"/><stop offset="1" stop-color="#8fb8f0"/></linearGradient>'
         '<linearGradient id="ks-blade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef2f7"/><stop offset="1" stop-color="#aab6c8"/></linearGradient>'
         '<linearGradient id="ks-handle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7c4a21"/><stop offset="1" stop-color="#4a2a12"/></linearGradient>'
         '<linearGradient id="ks-paper" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e5ebf3"/></linearGradient>'
         '</defs>')


def rot(x, y, cx, cy, deg):
    a = math.radians(deg)
    dx, dy = x - cx, y - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


def poly(pts, fill, stroke=STEEL_D, sw=2, op=1):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    return P(d, fill, stroke, sw, op)


# ---- END-ON view: the blade as a thin wedge, edge at (ex, ey), rising at `ang` degrees --------------------
def wedge(ex, ey, ang, length, thick=8, bevel=0.14, flip=False, fill="url(#ks-blade)", stroke=STEEL_D, sw=2, op=1):
    """flip=False: blade rises up and to the right; flip=True: up and to the left."""
    a = math.radians(ang)
    ux, uy = (math.cos(a), -math.sin(a)) if not flip else (-math.cos(a), -math.sin(a))
    nx, ny = -uy, ux
    b = length * bevel
    pts = [(ex, ey), (ex + ux * b + nx * thick / 2, ey + uy * b + ny * thick / 2),
           (ex + ux * length + nx * thick / 2, ey + uy * length + ny * thick / 2),
           (ex + ux * length - nx * thick / 2, ey + uy * length - ny * thick / 2),
           (ex + ux * b - nx * thick / 2, ey + uy * b - ny * thick / 2)]
    return poly(pts, fill, stroke, sw, op)


def end_stone(x0, x1, ytop, h=34, dep=16):
    """Whetstone seen end-on in a slight oblique view: front face, top face and right side."""
    return (shadow((x0 + x1) / 2, ytop + h + 3, (x1 - x0) / 2, 4, .2)
            + poly([(x0, ytop), (x1, ytop), (x1, ytop + h), (x0, ytop + h)], "url(#ks-stone)", "#6b6256", 2)
            + poly([(x0, ytop), (x1, ytop), (x1 + dep, ytop - dep * .6), (x0 + dep, ytop - dep * .6)], STONE_TOP, "#6b6256", 2)
            + poly([(x1, ytop), (x1 + dep, ytop - dep * .6), (x1 + dep, ytop + h - dep * .6), (x1, ytop + h)], STONE_SIDE, "#6b6256", 2)
            + L(x0 + 10, ytop + 9, x0 + 90, ytop + 9, "#ffffff55", 3))


def stone_line(x0, x1, y, w=3):
    return L(x0, y, x1, y, "#6b6256", w)


def angle_arc(ex, ey, ang, r, label, lab_dx=8, lab_dy=-6, color=MARK, size=14):
    a = math.radians(ang)
    ax, ay = ex + r * math.cos(a), ey - r * math.sin(a)
    out = L(ex, ey, ex + r + 16, ey, "#64748b", 1.5, "4 3")
    out += P(f"M{ex + r} {ey} A{r} {r} 0 0 0 {ax:.1f} {ay:.1f}", stroke=color, sw=3)
    out += T(ex + r + lab_dx + 6, ey + lab_dy - 4, label, size, "start", True, color)
    return out


def lab(px, py, tx, ty, text, anchor="middle", color=INK, size=13, below=False, lines=None):
    """Dot at (px, py), leader line to a label whose first baseline is at ty. below=True when the text sits under the point."""
    ends = ty - size - 2 if below else ty + 7 + ((len(lines) - 1) * (size + 3) if lines else 0)
    lx = tx
    out = (f'<circle cx="{px}" cy="{py}" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>'
           + L(px, py, lx, ends, "#64748b", 1.5))
    for i, t in enumerate(lines or [text]):
        out += T(tx, ty + i * (size + 3), t, size, anchor, True, color)
    return out


def edge_pts(t0, t1, n=14):
    """Points (unscaled knife_face coordinates) along the cutting edge between fractions t0 and t1 of its length."""
    def pt(t):
        if t <= .51:
            u = t / .51
            return 134 + 156 * u, 68 + 4 * u
        u = (t - .51) / .49
        x = (1 - u) ** 2 * 290 + 2 * (1 - u) * u * 372 + u ** 2 * 430
        y = (1 - u) ** 2 * 72 + 2 * (1 - u) * u * 72 + u ** 2 * 40
        return x, y
    return [pt(t0 + (t1 - t0) * i / n) for i in range(n + 1)]


def finger(x, y, deg=0, w=16, h=34):
    """A fingertip pressing down from above: rounded capsule, tip at (x, y)."""
    return (f'<g transform="rotate({deg} {x} {y})"><rect x="{x - w / 2}" y="{y - 6}" width="{w}" height="{h}" rx="{w / 2}" '
            f'fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/></g>')


# ---- BLADE-FACE view of a chef's knife ------------------------------------------------------------------
def knife_face(x, y, s=1.0, handle=True, edge_col=None):
    """Blade-face view. (x, y) = top-left of the handle. Handle on the left, tip on the right. Edge is the lower curve."""
    def X(v): return x + v * s
    def Y(v): return y + v * s
    out = ""
    if handle:
        out += (f'<rect x="{X(0)}" y="{Y(4)}" width="{130 * s}" height="{30 * s}" rx="{12 * s}" fill="url(#ks-handle)" stroke="#2b1708" stroke-width="2"/>'
                + "".join(f'<circle cx="{X(30 + i * 40)}" cy="{Y(19)}" r="{3.2 * s}" fill="#e2e8f0" stroke="#475569" stroke-width="1"/>' for i in range(3)))
    d = (f"M{X(128)} {Y(0)} L{X(372)} {Y(0)} Q{X(418)} {Y(4)} {X(430)} {Y(40)} "
         f"Q{X(372)} {Y(72)} {X(290)} {Y(72)} L{X(134)} {Y(68)} Z")
    out += P(d, "url(#ks-blade)", STEEL_D, 2.2)
    out += L(X(140), Y(14), X(360), Y(14), "#ffffff", 2.2)
    if edge_col:
        out += P(f"M{X(134)} {Y(68)} L{X(290)} {Y(72)} Q{X(372)} {Y(72)} {X(430)} {Y(40)}", stroke=edge_col, sw=4)
    return out


def write(name, title, desc, body, n=None, cap=None, sub=None):
    svg = scene(name, title, desc, [XDEFS] + body, n, cap, sub)
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    return name + ".svg", desc


results = {}   # step number (0 = main) -> (file, alt)

# =========================================================================================================
# MAIN: knife on the stone seen from the handle end, with a magnified edge
# =========================================================================================================
ex, ey = 270, 200
RX, RY, RR = 112, 110, 66          # magnifier ring
zin = (R(RX - RR, RY + 24, 2 * RR, 60, "url(#ks-stone)", "none", 0) + L(RX - RR, RY + 24, RX + RR, RY + 24, "#6b6256", 3)
       + wedge(RX - 50, RY + 24, 17, 230, 62, .36, False, "url(#ks-blade)", STEEL_D, 3)
       + P(f"M{RX - 50} {RY + 24} L{RX + 25} {RY - 2}", stroke="#ef4444", sw=4))
body = [end_stone(60, 410, 200, 38, 20),
        '<ellipse cx="250" cy="196" rx="150" ry="5" fill="#bfe9fd" opacity=".55"/>',
        wedge(ex, ey - 2, 18, 170, 7, .14),
        f'<rect x="{ex + 138}" y="{ey - 78}" width="46" height="34" rx="13" fill="url(#ks-handle)" stroke="#2b1708" stroke-width="2" transform="rotate(-18 {ex + 161} {ey - 61})"/>',
        angle_arc(ex, ey - 2, 18, 66, "", 0, 0),
        T(ex + 14, ey - 30, "15 to 20°", 14, "start", True, MARK),
        lab(ex + 110, ey - 2 - 110 * math.tan(math.radians(18)) - 4, 372, 106, "Spine is lifted", "middle", INK, 13),
        zoom_ring(RX, RY, RR, zin, None),
        T(RX, 30, "The edge, magnified", 13, "middle", True, TEAL)]
results[0] = write(SLUG, "Knife sharpening angle",
                   "A knife seen from the handle end resting on a wet whetstone. Only the edge touches the stone and the spine is lifted so the blade makes an angle of 15 to 20 degrees with the stone. A magnified circle shows the edge.",
                   body, None, "Edge on the stone, spine lifted", "Knife seen from the handle end")

# =========================================================================================================
# 1 Set up the stone
# =========================================================================================================
cloth = (poly([(200, 206), (488, 206), (488, 222), (200, 222)], "url(#ks-cloth)", "#5b8bd0", 2)
         + L(344, 206, 344, 222, "#5b8bd0", 1.5) + L(205, 214, 483, 214, "#ffffff88", 1.5))
stone1 = (poly([(224, 168), (464, 168), (464, 206), (224, 206)], "url(#ks-stone)", "#6b6256", 2)
          + poly([(224, 168), (464, 168), (486, 154), (246, 154)], STONE_TOP, "#6b6256", 2)
          + poly([(464, 168), (486, 154), (486, 192), (464, 206)], STONE_SIDE, "#6b6256", 2)
          + '<ellipse cx="360" cy="161" rx="90" ry="4" fill="#bfe9fd" opacity=".7"/>'
          + "".join(E(250 + i * 52, 188, 3, 4.5, "#bfe9fd", "#7cc8f0", 1) for i in range(4)))
soak = bowl(28, 176, 130, 46, "url(#k-water)", .8,
            items=poly([(52, 184), (134, 184), (134, 204), (52, 204)], "url(#ks-stone)", "#6b6256", 1.5)
            + bubbles(60, 128, 180, 6, 5, 3))
body = [worktop(), soak, cloth, stone1,
        L(300, 120, 430, 120, "#dc2626", 3.5), P("M300 120 l12 -8 M300 120 l12 8 M430 120 l-12 -8 M430 120 l-12 8", stroke="#dc2626", sw=3.5),
        cross(365, 120),
        T(365, 96, "It must not slide or rock", 14, "middle", True, "#b91c1c"),
        T(93, 250, "Soak about 10 minutes", 13, "middle", True), T(93, 266, "only if the stone says so", 12, "middle", False, MUTE),
        T(344, 250, "Stone on a damp cloth", 13, "middle", True), T(344, 266, "(or non-slip mat)", 12, "middle", False, MUTE)]
results[1] = write(f"{SLUG}-step1", "Set up the stone",
                   "A whetstone sitting on a folded damp cloth on a worktop, with red arrows and a cross showing it must not slide. A bowl of water on the left holds a soaking stone with bubbles.",
                   body, 1)

# =========================================================================================================
# 2 Parts of the knife
# =========================================================================================================
kx, ky = 30, 112
body = [knife_face(kx, ky, 1.0, True, "#dc2626"),
        P(f"M{kx + 128} {ky} L{kx + 372} {ky}", stroke="#2563eb", sw=5),
        lab(kx + 250, ky, 250, 70, "", "middle", "#1d4ed8", 14, False, ["SPINE", "the thick, blunt back"]),
        lab(kx + 330, ky + 68, 345, 234, "", "middle", "#b91c1c", 14, True, ["EDGE", "the sharp side"]),
        lab(kx + 140, ky + 50, 150, 234, "", "middle", INK, 14, True, ["HEEL", "end nearest the handle"]),
        lab(kx + 427, ky + 38, 472, 214, "TIP", "middle", INK, 14, True),
        lab(kx + 60, ky + 19, 70, 84, "HANDLE", "middle", INK, 14, False)]
results[2] = write(f"{SLUG}-step2", "Learn the parts of the knife",
                   "Side view of a chef's knife with labels: the handle on the left, the heel where the blade meets the handle, the thick blunt spine along the top, the sharp edge along the bottom in red, and the pointed tip on the right.",
                   body, 2)

# =========================================================================================================
# 4 Find the angle: halve 90 -> 45 -> about 22 -> a little lower
# =========================================================================================================
def panel(x, label, ang, note):
    out = R(x, 46, 150, 176, "#f8fafc", "#cbd5e1", 1.5, 10)
    sy = 196
    out += poly([(x + 12, sy), (x + 138, sy), (x + 138, sy + 20), (x + 12, sy + 20)], "url(#ks-stone)", "#6b6256", 2)
    out += wedge(x + 30, sy, ang, 100, 7, .14)
    out += T(x + 75, 68, label, 14, "middle", True, INK)
    out += T(x + 75, 246, note, 14, "middle", True, MARK)
    return out
body = [panel(12, "1. Upright", 90, "90°"), panel(185, "2. Halfway down", 45, "45°"), panel(358, "3. Halfway again", 22, "about 22°"),
        arrow(163, 134, 183, 134, TEAL, 3), arrow(336, 134, 356, 134, TEAL, 3),
        T(260, 282, "Then lower it a little more: 15 to 20°", 14, "middle", True, TEAL)]
results[4] = write(f"{SLUG}-step4", "Halve the angle twice",
                   "Three end-on views of a knife blade on a whetstone. First it stands upright at 90 degrees, then it is lowered halfway to 45 degrees, then halfway again to about 22 degrees. A note says to lower it a little more to 15 to 20 degrees.",
                   body, 4)

# =========================================================================================================
# 5 Colour the bevel with a marker
# =========================================================================================================
KS = .8
kx0, ky0 = 24, 58
mx, my = kx0 + 250 * KS, ky0 + 72 * KS          # middle of the cutting edge
pen = (f'<g transform="rotate(42 {mx} {my})">'
       + P(f"M{mx} {my} l24 -6 l0 12 Z", "#1d3a8a", "#0f1f55", 2)
       + R(mx + 24, my - 9, 92, 18, "#1d3a8a", "#0f1f55", 2, 4) + R(mx + 108, my - 8, 24, 16, "#475569", "#1e293b", 1.5, 3) + '</g>')
ring_c = (402, 196)
zi = (R(ring_c[0] - 66, ring_c[1] - 66, 132, 132, "#ffffff", "none", 0)
      + poly([(ring_c[0] - 56, ring_c[1]), (ring_c[0] + 70, ring_c[1] - 34), (ring_c[0] + 70, ring_c[1] + 34)], "url(#ks-blade)", STEEL_D, 3)
      + L(ring_c[0] - 56, ring_c[1], ring_c[0] - 6, ring_c[1] - 14, INKBLUE, 7) + L(ring_c[0] - 56, ring_c[1], ring_c[0] - 6, ring_c[1] + 14, INKBLUE, 7))
body = [f'<g transform="translate({kx0} {ky0}) scale({KS})">{knife_face(0, 0, 1.0, True)}'
        + "".join("") + P("M" + " L".join(f"{x:.1f} {y - 5:.1f}" for x, y in edge_pts(0.0, 1.0, 20)), stroke=INKBLUE, sw=8) + '</g>',
        pen,
        zoom_ring(ring_c[0], ring_c[1], 66, zi, None),
        T(ring_c[0], ring_c[1] + 86, "Ink on both sloping sides", 12, "middle", True, INKBLUE),
        T(150, 232, "Colour the sloping strip", 14, "middle", True, INKBLUE), T(150, 250, "along the whole edge,", 14, "middle", True, INKBLUE),
        T(150, 268, "on both sides of the blade", 14, "middle", True, INKBLUE)]
results[5] = write(f"{SLUG}-step5", "Colour the edge with a marker",
                   "A knife with a felt-tip marker drawing a blue stripe along the sloping strip beside its edge. A magnified circle shows the wedge-shaped edge with ink on both sloping sides.",
                   body, 5)

# =========================================================================================================
# 6 Read the ink after two test strokes (three close-ups of the sloping strip)
# =========================================================================================================
def ink_panel(x, scraped, good, top_label=False):
    out = R(x, 42, 150, 172, "#f8fafc", "#cbd5e1", 1.5, 10)
    sx, sy0, sw_, sh = x + 35, 66, 80, 110
    out += R(sx, sy0, sw_, sh, INKBLUE, "#0f1f55", 2, 4)
    a, b = scraped
    out += R(sx, sy0 + sh * a, sw_, sh * (b - a), "url(#ks-blade)", "none", 0)
    out += R(sx, sy0, sw_, sh, "none", "#0f1f55", 2, 4)
    out += L(sx - 4, sy0 + sh, sx + sw_ + 4, sy0 + sh, "#dc2626", 4)
    out += T(sx + sw_ / 2, sy0 - 6, "top of strip", 11, "middle", True, MUTE)
    out += T(sx + sw_ / 2, sy0 + sh + 16, "very edge", 11, "middle", True, "#b91c1c")
    out += (tick(x + 130, 62) if good else cross(x + 130, 62)).replace("stroke-width=\"5\"", "stroke-width=\"4\"")
    return out
body = [ink_panel(12, (0.84, 1.0), False), ink_panel(185, (0.0, 1.0), True), ink_panel(358, (0.0, 0.2), False)]
for cx_, l1, l2, l3, col in [(87, "Only the very edge", "is clean", "Too high: lower the spine", "#b91c1c"),
                              (260, "Clean all the way", "across the strip", "Angle just right", GREEN),
                              (433, "Only the top of", "the strip is clean", "Too low: raise it a little", "#b91c1c")]:
    body += [T(cx_, 234, l1, 13, "middle", True), T(cx_, 250, l2, 13, "middle", True), T(cx_, 270, l3, 12, "middle", True, col)]
results[8] = write(f"{SLUG}-step8", "Read the marker after two strokes",
                   "Three close-ups of the inked sloping strip beside the edge. Left: only a thin line at the very edge is clean, so the angle is too high. Middle: ink is gone across the whole strip, so the angle is right. Right: only the top of the strip is clean, so the angle is too low.",
                   body, 6)

# =========================================================================================================
# 7 Grip: end-on view with fingertips on the flat of the blade, away from the edge
# =========================================================================================================
ex, ey = 190, 214
body = [end_stone(60, 370, 214, 36, 18),
        '<ellipse cx="215" cy="211" rx="130" ry="4" fill="#bfe9fd" opacity=".55"/>',
        wedge(ex, ey - 2, 18, 190, 7, .14),
        finger(ex + 84, ey - 37, -8, 17, 46), finger(ex + 112, ey - 46, -8, 17, 46),
        f'<rect x="{ex + 158}" y="{ey - 84}" width="48" height="36" rx="14" fill="url(#ks-handle)" stroke="#2b1708" stroke-width="2" transform="rotate(-18 {ex + 182} {ey - 66})"/>',
        lab(ex + 100, ey - 60, 380, 74, "", "middle", INK, 13, False, ["2 or 3 fingertips", "flat on the blade"]),
        lab(ex + 6, ey - 6, 96, 158, "", "middle", "#b91c1c", 13, False, ["Only the edge", "touches the stone"]),
        T(260, 284, "Fingers stay on the flat of the blade, never over the edge", 13, "middle", True, GREEN)]
results[6] = write(f"{SLUG}-step6", "Hold the knife and the blade",
                   "End-on view of a knife on a whetstone. Two fingertips of the other hand rest flat on the side of the blade, well back from the edge, pressing lightly. The handle end is above at the right and only the edge touches the stone.",
                   body, 7)

# =========================================================================================================
# 8 Heel to tip: which part of the edge is being sharpened as the stroke goes on
# =========================================================================================================
rows = [(54, 0.00, 0.34, "Start of the stroke:", "the heel is on the stone"),
        (120, 0.33, 0.67, "Middle of the stroke:", "the middle of the edge"),
        (186, 0.66, 1.00, "End of the stroke:", "the tip slides off")]
body = []
S8 = .6
for y, a, b, l1, l2 in rows:
    pts = edge_pts(a, b, 12)
    body.append(f'<g transform="translate(30 {y}) scale({S8})">{knife_face(0, 0, 1.0, True)}'
                + P("M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts), stroke="#f59e0b", sw=9) + '</g>')
    body.append(T(322, y + 22, l1, 13, "start", True, INK)); body.append(T(322, y + 39, l2, 13, "start", False, MUTE))
body += [arrow(70, 262, 270, 262, TEAL, 4), T(70, 284, "heel", 13, "middle", True, TEAL), T(270, 284, "tip", 13, "middle", True, TEAL),
         T(170, 252, "", 1), T(400, 266, "Amber = the part being sharpened", 12, "middle", True, "#b45309")]
results[7] = write(f"{SLUG}-step7", "Sharpen from heel to tip",
                   "Three views of the same knife, one above the other. An amber stripe along the edge shows the part being sharpened: first the heel near the handle, then the middle, then the tip, with an arrow from heel to tip below.",
                   body, 8)

# =========================================================================================================
# 9 Feel for the burr: close-up cross-section before and after
# =========================================================================================================
def burr_panel(x, title, burr):
    out = R(x, 46, 236, 186, "#f8fafc", "#cbd5e1", 1.5, 10) + T(x + 118, 70, title, 14, "middle", True, INK)
    bx = x + 118
    out += poly([(bx - 36, 92), (bx + 36, 92), (bx + 6, 184), (bx - 6, 184)], "url(#ks-blade)", STEEL_D, 2.5)
    out += P(f"M{bx - 6} 184 L{bx + 6} 184", stroke="#dc2626", sw=3)
    if burr:
        out += P(f"M{bx + 6} 184 Q{bx + 26} 190 {bx + 34} 200", stroke="#dc2626", sw=4)
        out += lab(bx + 28, 194, bx + 82, 206, "burr", "middle", "#b91c1c", 13, False)
    return out
body = [burr_panel(14, "Before: smooth edge", False), burr_panel(270, "After: a burr forms", True),
        arrow(254, 140, 268, 140, TEAL, 3),
        T(260, 254, "The burr is a thin curl of metal on the side you have NOT been sharpening", 12, "middle", True, INK),
        T(260, 274, "Move a fingertip across the blade toward the edge. Never along it.", 12, "middle", True, "#b91c1c")]
results[10] = write(f"{SLUG}-step10", "Check for a burr",
                   "Two magnified cross-sections of the knife edge. On the left the edge is smooth. On the right, after sharpening, a thin curl of metal called a burr has formed on the side that was not being sharpened.",
                   body, 9)

# =========================================================================================================
# 10 Flip the knife: end-on views of side one and side two, mirrored (the edge leads in both)
# =========================================================================================================
def side_view(x0, flip, lab_, ax_from, ax_to):
    ex = x0 + (60 if not flip else 160)
    out = end_stone(x0, x0 + 220, 178, 30, 14)
    out += wedge(ex, 176, 18, 130, 7, .14, flip)
    out += T(x0 + 110, 76, lab_, 14, "middle", True, INK)
    out += arrow(ax_from, 128, ax_to, 128, TEAL, 4)
    out += T((ax_from + ax_to) / 2, 116, "edge leads", 13, "middle", True, TEAL)
    return out
body = [side_view(14, False, "Side one", 200, 130), side_view(276, True, "Side two: turn the knife over", 350, 420),
        T(260, 252, "Same angle, same pressure, same number of strokes", 13, "middle", True, INK),
        T(260, 272, "The edge always goes first, so push on side one and pull on side two", 12, "middle", False, MUTE)]
results[11] = write(f"{SLUG}-step11", "Now the other side",
                   "Two end-on views side by side. On the left the blade leans one way. On the right the knife is turned over so the blade leans the other way. An arrow in each shows the edge leading.",
                   body, 10)

# =========================================================================================================
# 12 Paper test
# =========================================================================================================
body = [R(150, 130, 150, 120, "url(#ks-paper)", "#94a3b8", 2, 2),
        L(262, 130, 262, 200, "#64748b", 2, "5 4"),
        E(166, 128, 10, 16, SKIN, SKIN_D, 2), E(182, 124, 10, 16, SKIN, SKIN_D, 2),
        f'<g transform="translate(150 92) scale(.5)">{knife_face(0, 0, 1.0, True)}</g>',
        arrow(410, 106, 410, 170, TEAL, 4), T(410, 96, "Slice down", 13, "middle", True, TEAL),
        tick(60, 150), T(60, 180, "Cuts cleanly", 13, "middle", True, GREEN), T(60, 196, "= sharp", 13, "middle", True, GREEN),
        cross(450, 200), T(450, 230, "Tears or drags", 13, "middle", True, "#b91c1c"), T(450, 246, "= sharpen more", 13, "middle", True, "#b91c1c"),
        T(225, 278, "Hold the paper by its top corner, away from the blade", 12, "middle", True, INK)]
results[13] = write(f"{SLUG}-step13", "Test the edge on paper",
                   "A sheet of paper held by its top corner with two fingers while a knife is lowered onto its top edge to slice downward. A tick marks a clean cut meaning the knife is sharp, and a cross marks a torn or dragged cut meaning it needs more sharpening.",
                   body, 12)

# =========================================================================================================
# 13 Honing steel
# =========================================================================================================
sx = 170
body = [board(70, 240, 240, 14),
        R(sx - 8, 78, 16, 162, "url(#k-steel)", "#475569", 2, 7), R(sx - 11, 52, 22, 28, "url(#ks-handle)", "#2b1708", 2, 6),
        wedge(sx + 8, 176, 72, 120, 7, .14, False),
        P(f"M{sx + 8} {176 - 74} A74 74 0 0 1 {sx + 8 + 74 * math.cos(math.radians(72)):.1f} {176 - 74 * math.sin(math.radians(72)):.1f}", stroke=MARK, sw=3),
        T(sx + 52, 92, "15 to 20°", 14, "start", True, MARK),
        arrow(sx + 150, 90, sx + 150, 190, TEAL, 4),
        T(sx + 164, 120, "Draw the blade", 13, "start", True, TEAL), T(sx + 164, 136, "down the steel,", 13, "start", True, TEAL), T(sx + 164, 152, "heel to tip", 13, "start", True, TEAL),
        T(260, 280, "Steel tip rests on a board. Light strokes, alternate sides", 12, "middle", True, INK)]
results[14] = write(f"{SLUG}-step14", "Straighten the edge with a steel",
                   "A honing steel standing upright with its tip on a chopping board. A knife blade seen end-on touches the steel at about 15 to 20 degrees, with an arrow showing the blade drawn down the steel from heel to tip.",
                   body, 13)

import json
(Path(__file__).resolve().parent / "knife_alts.json").write_text(json.dumps({str(k): list(v) for k, v in results.items()}, indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", sorted(results))
