"""Home-repair drawing helpers for the v119 upgrade scripts (sink, hinge, drawer, window, handle)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from furnlib import *

RUBBER, RUBBER2 = "#dc2626", "#7f1d1d"
STEEL = "url(#gl-steel)"
BRASS = "url(#gl-brass)"


def caption(s, y=286, col=INK):
    return T(260, y, s, 14, "middle", True, col)


def panel_title(x, y, s, col=TEAL):
    return T(x, y, s, 15, "middle", True, col)


def divider(x=262):
    return L(x, 56, x, 270, "#94a3b8", 2, "5 5")


def screw_head(cx, cy, r=8, kind="cross", ang=0):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#gl-steel)" stroke="#334155" stroke-width="1.8"/>'
    d = r * 0.62
    if kind == "cross":
        o += L(cx - d, cy, cx + d, cy, "#1e293b", 2) + L(cx, cy - d, cx, cy + d, "#1e293b", 2)
    else:
        o += L(cx - d, cy, cx + d, cy, "#1e293b", 2.4)
    if ang:
        return f'<g transform="rotate({ang} {cx} {cy})">{o}</g>'
    return o


def plunger(cx, base_y, k=1.0, handle_len=86, flange=False, tilt=0, sq=1.0):
    """Cup-type plunger standing on its rim at (cx, base_y). Handle goes up."""
    hw, ch = 46 * k, 46 * k * sq
    o = ""
    top = base_y - ch
    o += R(cx - 5 * k, top - handle_len * k, 10 * k, handle_len * k + 8 * k, "#c58f4a", WOODS, 2, 3)
    o += E(cx, top - handle_len * k, 7 * k, 3.5 * k, "#e0b57a", WOODS, 1.5)
    if flange:
        o += P(f"M{cx - 30 * k} {base_y} L{cx - 14 * k} {base_y + 34 * k} L{cx + 14 * k} {base_y + 34 * k} L{cx + 30 * k} {base_y}Z", "#991b1b", RUBBER2, 2.2)
    o += P(f"M{cx - hw} {base_y} C{cx - hw} {top - 8 * k} {cx + hw} {top - 8 * k} {cx + hw} {base_y}Z", RUBBER, RUBBER2, 2.5)
    o += L(cx - hw, base_y, cx + hw, base_y, RUBBER2, 4)
    o += P(f"M{cx - hw * .6} {base_y - 8 * k} C{cx - hw * .55} {base_y - 26 * k} {cx - hw * .3} {top + 2} {cx - 4 * k} {top + 4 * k}", "none", "#fca5a5", 2.2, .8)
    if tilt:
        return f'<g transform="rotate({tilt} {cx} {base_y})">{o}</g>'
    return o


def tube(pts, w=11):
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    return P(d, "none", "#475569", w) + P(d, "none", "#e2e8f0", w - 4)


def glove(x, y, k=1.0, rot=0):
    c, s = "#facc15", "#a16207"
    o = R(x, y, 44 * k, 44 * k, c, s, 2, 10 * k)
    for i in range(4):
        fx = x + 2 * k + i * 10.5 * k
        fh = (34 - abs(1.5 - i) * 4) * k
        o += R(fx, y - fh + 4 * k, 9 * k, fh, c, s, 2, 4 * k)
    o += P(f"M{x} {y + 18 * k} C{x - 18 * k} {y + 10 * k} {x - 20 * k} {y - 2 * k} {x - 10 * k} {y - 12 * k} C{x - 4 * k} {y - 8 * k} {x} {y} {x + 4 * k} {y + 8 * k}Z", c, s, 2)
    o += R(x - 2 * k, y + 40 * k, 48 * k, 12 * k, "#fde047", s, 2, 4 * k)
    return f'<g transform="rotate({rot} {x + 22 * k} {y + 22 * k})">{o}</g>' if rot else o


def bucket(x, y, w=70, h=64):
    return (P(f"M{x} {y} L{x + w} {y} L{x + w - 9} {y + h} L{x + 9} {y + h}Z", "#bfdbfe", "#1d4ed8", 2.5)
            + E(x + w / 2, y, w / 2, 7, "#dbeafe", "#1d4ed8", 2.2) + P(f"M{x + 2} {y - 2} Q{x + w / 2} {y - 44} {x + w - 2} {y - 2}", "none", "#475569", 2.5))


def towel(x, y, w=110, h=14):
    o = R(x, y, w, h, "#fde68a", "#a16207", 2, 5)
    for i in range(int((w - 14) // 14)):
        o += L(x + 10 + i * 14, y + 3, x + 10 + i * 14, y + h - 3, "#fef3c7", 3)
    return o


def basin_top(x, y, w=300, h=170, plug=True, slot=True, hair=False):
    """Sink basin from above. Plughole at the centre, overflow slot near the back edge."""
    cx, cy = x + w / 2, y + h / 2 + 8
    o = R(x, y, w, h, "url(#gl-bath)", "#475569", 3, 26) + R(x + 16, y + 16, w - 32, h - 32, "#f1f5f9", "#94a3b8", 2, 18)
    if plug:
        o += f'<circle cx="{cx}" cy="{cy}" r="17" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>'
        o += "".join(L(cx + d, cy - 10, cx + d, cy + 10, "#475569", 2) for d in (-8, -3, 2, 7))
    if slot:
        o += E(cx, y + 28, 18, 5.5, "#475569", "#1e293b", 1.5)
    if hair:
        o += P(f"M{cx - 14} {cy + 2} C{cx - 4} {cy - 12} {cx + 6} {cy + 10} {cx + 14} {cy - 4}", "none", "#44403c", 2.5)
        o += P(f"M{cx - 12} {cy + 7} C{cx - 2} {cy - 2} {cx + 8} {cy + 14} {cx + 16} {cy + 4}", "none", "#78716c", 2)
    return o


def cloth(cx, cy, w=60, h=26):
    return (P(f"M{cx - w / 2} {cy + h / 2} C{cx - w / 2 - 6} {cy - h} {cx + w / 2 + 6} {cy - h} {cx + w / 2} {cy + h / 2}Z", "url(#k-fabric)", "#2563eb", 2.2)
            + P(f"M{cx - w / 4} {cy + h / 2 - 4} Q{cx} {cy - h / 2} {cx + w / 4} {cy + h / 2 - 4}", "none", "#60a5fa", 1.6))


def sink_section(water=None, drain_open=True, cloth_on=False, blockage=True, k=1.0):
    """Cross-section of a basin: rim y=96, cavity bottom y=190, drain at x=260, overflow slot + channel on the right.
    water = y of the water line (or None)."""
    o = ""
    o += poly([(56, 96), (100, 202), (420, 202), (464, 96)], "url(#gl-bath)", "#475569", 2.5)
    o += poly([(70, 96), (108, 190), (412, 190), (450, 96)], "#f8fafc", "#94a3b8", 1.5)
    if water:
        lx = 70 + (water - 96) * 0.404
        rx = 450 - (water - 96) * 0.404
        o += poly([(lx, water), (rx, water), (412, 190), (108, 190)], "url(#k-water)", "#38bdf8", 1.5, .95)
    # overflow channel (outside the right wall) and slot (inside)
    o += tube([(458, 112), (480, 112), (480, 224), (272, 224)], 11)
    o += E(445, 112, 5.5, 9, "#334155", "#1e293b", 1.5)
    # drain: strainer and pipe
    o += tube([(260, 204), (260, 250), (470, 250)], 28)
    o += R(244, 186, 32, 8, "#94a3b8", "#475569", 2, 2)
    if blockage:
        o += E(260, 232, 16, 9, "#78350f", "#451a03", 2) + P("M246 230 q6 -8 12 0 M262 236 q6 -8 12 0", "none", "#a8a29e", 2)
    if cloth_on:
        o += cloth(445, 106, 30, 18)
    return o


def hand(cx, cy, k=1.0):
    return (E(cx, cy, 15 * k, 11 * k, "#fcd9b6", "#b45309", 2) + E(cx - 13 * k, cy - 8 * k, 6 * k, 9 * k, "#fcd9b6", "#b45309", 1.8, -20))


# ---- v120 helpers -------------------------------------------------------
def putty_knife(cx, cy, ang=0, k=1.0):
    """Putty knife, blade pointing right with its tip at (cx, cy) when ang=0. Rotates about the tip."""
    g = poly([(-80 * k, -12 * k), (0, -10 * k), (0, 10 * k), (-80 * k, 12 * k)], "url(#gl-steel)", "#334155", 2)
    g += R(-150 * k, -9 * k, 70 * k, 18 * k, "#f59e0b", "#92400e", 2, 8 * k)
    return f'<g transform="translate({cx} {cy}) rotate({ang})">{g}</g>'


def wall_section(x0, x1, surf=150, hole=None, filler=None, depth=70, painted=False, bottom=272):
    """Side-on slice of a plaster wall. Surface is the horizontal line at y=surf.
    hole=(x_left, x_right) is a hole going down `depth`. filler: None, 'proud', 'flush', 'sunk'."""
    o = R(x0, surf, x1 - x0, bottom - surf, "#e7d9c3", "#8b7355", 2.2, 0)
    if hole:
        hl, hr = hole
        o += R(hl, surf - 1, hr - hl, depth + 1, "#f1f5f9", "none", 0)
        o += L(hl, surf, hl, surf + depth, "#8b7355", 2.2) + L(hr, surf, hr, surf + depth, "#8b7355", 2.2)
        o += L(hl, surf + depth, hr, surf + depth, "#8b7355", 2.2)
        if filler:
            top = {"proud": surf - 9, "flush": surf, "sunk": surf + 14}[filler]
            mid = (hl + hr) / 2
            o += P(f"M{hl} {surf + depth} L{hl} {top + (4 if filler == 'proud' else 0)} Q{mid} {top - (6 if filler == 'proud' else 0)} {hr} {top + (4 if filler == 'proud' else 0)} L{hr} {surf + depth}Z", "#fafaf9", "#a8a29e", 2)
    if painted:
        o += L(x0, surf - 2, x1, surf - 2, "#38bdf8", 4)
    return o
