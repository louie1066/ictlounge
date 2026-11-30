"""Christmas tree drawing helpers (v143) for decorate-a-christmas-tree. 520x300, house style from guidelib/kitchenlib.
tree() draws a layered tree and returns its geometry so baubles and lights can be placed inside it.
"""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *  # noqa

LEAF, LEAF_D, LEAF_S = "#22a455", "#15803d", "#14532d"
WARM, WARM_S = "#fde047", "#b45309"
BAUBLE = {"red": ("#ef4444", "#991b1b"), "blue": ("#3b82f6", "#1e3a8a"), "gold": ("#fbbf24", "#92400e"),
          "silver": ("#e2e8f0", "#64748b"), "purple": ("#a855f7", "#6b21a8")}
BROWN, BROWN_S = "#a8702f", "#6b4218"


def circle(cx, cy, r, fill="none", stroke="none", sw=2, op=1):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"/>'


class Tree:
    """Cone-shaped tree: apex (cx, top), height h, base width w, drawn as n scalloped tiers."""
    def __init__(self, cx, top, h, w, n=4, dim=False):
        self.cx, self.top, self.h, self.w, self.n, self.dim = cx, top, h, w, n, dim
        self.bottom = top + h

    def hw(self, y):
        """Half width of the tree at height y, a little inside the edge so lights and baubles sit on the branches."""
        return max(0.0, (self.w / 2) * (y - self.top) / self.h * 0.80)

    def svg(self, trunk=True, shade=True):
        cx, top, h, w, n = self.cx, self.top, self.h, self.w, self.n
        out = ""
        if trunk:
            out += R(cx - 9, self.bottom - 8, 18, 22, BROWN, BROWN_S, 2, 2)
        tier_h = h * 0.46
        for k in range(n - 1, -1, -1):
            ya = top + (h - tier_h) * k / (n - 1)          # apex of this tier
            yb = ya + tier_h                               # base of this tier
            half = (w / 2) * (0.42 + 0.58 * k / (n - 1))
            m = 4 + k                                      # scallops along the base
            pts = [(cx, ya), (cx + half, yb)]
            for i in range(m):
                xr = cx + half - 2 * half * i / m
                xl = cx + half - 2 * half * (i + 1) / m
                pts.append(((xr + xl) / 2, yb - 11))
                pts.append((xl, yb))
            d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
            c1, c2, cs, cd = ("#166534", "#14532d", "#052e16", "#052e16") if self.dim else (LEAF, "#1fa04f", LEAF_S, LEAF_D)
            out += P(d, c1 if k % 2 == 0 else c2, cs, 2.2)
            if shade:
                out += P(f"M{cx - half * .08:.1f} {ya + 10:.1f} L{cx - half * .6:.1f} {yb - 14:.1f}", "none", cd, 2.5)
        return out


def stand(cx, y, w=70, water=False):
    """Tree stand: a bowl and three feet, top at y."""
    o = R(cx - w / 2, y, w, 12, "#7f1d1d", "#450a0a", 2, 4)
    o += P(f"M{cx - w / 2 + 6:.1f} {y + 12} L{cx - w / 2 - 6:.1f} {y + 22} M{cx + w / 2 - 6:.1f} {y + 12} L{cx + w / 2 + 6:.1f} {y + 22}", "none", "#450a0a", 4)
    return o


def skirt(cx, y, w=150, h=22):
    """Tree skirt seen from the side: a flat ellipse of cloth on the floor."""
    return (E(cx, y, w / 2, h / 2, "#ef4444", "#7f1d1d", 2.5) + E(cx, y - 2, w / 2 - 16, h / 2 - 6, "#fef2f2", "none", 0, 0, .55)
            + circle(cx - w * .3, y + 1, 3.5, "#ffffff") + circle(cx + w * .3, y + 1, 3.5, "#ffffff") + circle(cx, y + 6, 3.5, "#ffffff"))


def bauble(cx, cy, r, colour="red", cap=True, hang=0):
    """Round bauble. `hang` draws a short thread/hook of that length above it."""
    f, s = BAUBLE[colour]
    o = ""
    if hang:
        o += L(cx, cy - r - 4 - hang, cx, cy - r - 2, "#92400e", 1.8)
    o += circle(cx, cy, r, f, s, 2)
    o += E(cx - r * .35, cy - r * .35, r * .28, r * .18, "#ffffff", "none", 0, -35, .65)
    if cap:
        o += R(cx - r * .28, cy - r - 4, r * .56, 5, "#fbbf24", "#92400e", 1.3, 1)
    return o


def bulb(x, y, r=4.2, on=True):
    return circle(x, y, r, WARM if on else "#e2e8f0", WARM_S, 1.3)


def string(points, bulbs_every=1, wire="#1f2937", r=4.2):
    """A string of lights along a polyline: thin wire, then a bulb at each point (and mid points if bulbs_every=2)."""
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    o = P(d, "none", wire, 1.8)
    pts = list(points)
    if bulbs_every == 2:
        mids = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(points, points[1:])]
        pts = pts + mids
    for x, y in pts:
        o += bulb(x, y, r)
    return o


def present(x, y, w, h, col="#3b82f6", ribbon="#fde047"):
    """Gift box with ribbon, bottom-left at (x, y+h)."""
    return (R(x, y, w, h, col, "#1e293b", 2, 2) + R(x + w / 2 - 3, y, 6, h, ribbon, "none", 0) + R(x, y + h / 2 - 3, w, 6, ribbon, "none", 0)
            + P(f"M{x + w / 2:.1f} {y} q-9 -10 -12 -2 M{x + w / 2:.1f} {y} q9 -10 12 -2", "none", "#1e293b", 2))


def star(cx, cy, r, fill="#fbbf24", stroke="#92400e", sw=2.2):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, fill, stroke, sw)


def step_ladder(x, floor, h=150, w=100):
    """A-frame step ladder, front view: two rails leaning in, four rungs and a top platform. Left foot at x, feet on `floor`."""
    top = floor - h
    o = P(f"M{x} {floor} L{x + 12} {top} M{x + w} {floor} L{x + w - 12} {top}", "none", "#1d4ed8", 7)
    for i in range(1, 5):
        y = floor - (h - 14) * i / 4.4
        t = (floor - y) / h
        o += L(x + 12 * t, y, x + w - 12 * t, y, "#93c5fd", 6)
    o += R(x + 2, top - 8, w - 4, 9, "#2563eb", "#1e3a8a", 2, 2)
    return o


def glow(x, y, col="#fde047", r=5.0):
    """A lit bulb with a soft halo (for pictures of lights switched on)."""
    return circle(x, y, r * 2.8, col, "none", 0, .16) + circle(x, y, r * 1.7, col, "none", 0, .30) + circle(x, y, r, col, "#ffffff", 1.2)


def sparkle(x, y, r=7, col="#ffffff"):
    """A four-point twinkle."""
    return poly([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)], col, "none", 0)
