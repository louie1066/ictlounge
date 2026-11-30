"""Shared helpers for the batch 9 cooking diagrams (v136): oven card, tin, fork, peeler, eggs, pan top view.
Builds on guidelib / kitchenlib. All pictures are 520 x 300, no hands.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *  # noqa

SKIN = "#b88a4a"
PALE = "#fff7d6"
OIL = "#f6c453"


def cap(s, y=288, fill=INK, size=14):
    return T(260, y, s, size, "middle", True, fill)


def oven_card(temp, temp_f, fan, note):
    """Oven cut-away with the shelf in the middle, plus a big temperature panel."""
    x, y, w, h = 34, 58, 250, 172
    sy = y + h * 0.5
    out = [oven(x, y, w, h, sy, None, False), L(x + 12, sy, x + w - 12, sy, TEAL, 5)]
    out.append(R(310, 70, 190, 96, "#fff7ed", AMBER, 2.5, 14))
    out.append(T(405, 118, temp, 36, "middle", True, AMBER))
    out.append(T(405, 144, temp_f, 15, "middle", False, MUTE))
    out.append(T(405, 192, fan, 14, "middle", True, INK))
    out.append(lab(x + w - 50, sy, 316, 226, ["Middle shelf"], "start"))
    out.append(cap(note))
    return out


def piece(cx, cy, rx, ry, seed=1, face=True, fill="url(#k-potato)", rough=0.12, n=8, stroke="#a16207"):
    """A cut potato piece (top view): irregular outline with a lighter cut face."""
    out = blob(cx, cy, rx, ry, seed, fill, stroke, 2, rough, n)
    if face:
        out += E(cx - rx * 0.05, cy - ry * 0.05, rx * 0.62, ry * 0.58, PALE, "none", 0)
    return out


def fork(x, y, angle=0, length=96):
    """Table fork, tines pointing down at (x, y) = tip end of the middle tine."""
    out = [f'<g transform="rotate({angle} {x} {y})">']
    for dx in (-8, 0, 8):
        out.append(L(x + dx, y, x + dx, y - 30, "#64748b", 3.5))
    out.append(P(f"M{x - 11} {y - 30} H{x + 11} L{x + 5} {y - 44} H{x - 5} Z", "url(#k-steel)", "#475569", 2))
    out.append(R(x - 4, y - length, 8, length - 42, "url(#k-steelh)", "#475569", 1.5, 4))
    out.append("</g>")
    return "".join(out)


def peeler(x, y, angle=0):
    """Y-shaped swivel peeler, blade end at (x, y), handle going up."""
    return (f'<g transform="rotate({angle} {x} {y})">'
            + R(x - 4, y - 84, 8, 70, "url(#k-steelh)", "#475569", 1.5, 4)
            + P(f"M{x - 4} {y - 16} L{x - 18} {y - 3} L{x - 18} {y + 3} L{x + 18} {y + 3} L{x + 18} {y - 3} L{x + 4} {y - 16}Z", "url(#k-steel)", "#475569", 2)
            + E(x, y - 1, 10, 2.5, "#1e293b", "none", 0) + "</g>")


def steel_spoon(x, y, length=84, angle=0):
    return spoon(x, y, length, angle, wood=False)


def fried_egg(cx, cy, rx=46, ry=38, state="set", seed=2):
    """Top view of a fried egg. state: raw (clear white), setting (white at edge only), set (all white)."""
    rnd = random.Random(seed)
    n = 9
    pts = [(cx + rx * (1 + rnd.uniform(-.1, .1)) * math.cos(i * 2 * math.pi / n),
            cy + ry * (1 + rnd.uniform(-.1, .1)) * math.sin(i * 2 * math.pi / n)) for i in range(n)]
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f"M{mids[-1][0]:.1f} {mids[-1][1]:.1f} " + " ".join(
        f"Q{pts[i][0]:.1f} {pts[i][1]:.1f} {mids[i][0]:.1f} {mids[i][1]:.1f}" for i in range(n)) + "Z"
    if state == "raw":
        fill, st = "#e0f2fe", "#7dd3fc"
    else:
        fill, st = "#ffffff", "#cbd5e1"
    out = f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="2.5"/>'
    if state == "setting":
        out += f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="9" opacity=".95"/>'
        out += f'<path d="{d}" fill="none" stroke="#cbd5e1" stroke-width="2"/>'
    yr = ry * 0.42
    out += E(cx, cy, yr, yr, "#fbbf24", "#d97706", 2) + E(cx - yr * .3, cy - yr * .3, yr * .3, yr * .22, "#fffbeb", "none", 0)
    return out


# ---- vegetables (top or loose view) ------------------------------------------------------------
def carrot_slice(cx, cy, r=9):
    return E(cx, cy, r, r, "#f97316", "#c2410c", 1.5) + E(cx, cy, r * .5, r * .5, "none", "#fdba74", 1.3)


def broccoli(cx, cy, r=12):
    out = R(cx - 3, cy + r * .4, 6, r * .8, "#bbf7d0", "#15803d", 1.2, 2)
    for dx, dy, rr in ((-.6, 0, .6), (.6, 0, .6), (0, -.5, .65), (-.3, .3, .55), (.35, .3, .55)):
        out += E(cx + dx * r, cy + dy * r, r * rr, r * rr, "#16a34a", "#166534", 1.3)
    return out


def pepper_strip(cx, cy, w=8, h=28, a=0):
    return f'<g transform="rotate({a} {cx} {cy})">' + R(cx - w / 2, cy - h / 2, w, h, "#dc2626", "#991b1b", 1.3, 3) + "</g>"


def mushroom(cx, cy, r=10):
    return (R(cx - r * .3, cy - 1, r * .6, r * .8, "#f5ead3", "#a8956a", 1.2, 2)
            + P(f"M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}Z", "#e7d5b5", "#a8956a", 1.4))


def noshadow(svg):
    """Strip the blurred shadow ellipses a helper adds (they smear when the piece is rotated)."""
    import re
    return re.sub(r'<ellipse[^>]*filter="url\(#k-blur\)"/>', "", svg)
