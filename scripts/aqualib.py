"""Aquarium drawing helpers for the v123 upgrade (water change, cycling, testing, fish, glass, filter). 520x300, house style."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

WATER, WATER_S = "#bfdbfe", "#60a5fa"
GRAVEL, GRAVEL_S = "#d6c9a8", "#a8a07f"
GLASS = "#64748b"
HOSE = "#0f766e"


def circ(cx, cy, r, fill="none", stroke="none", sw=2):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def tank(x, y, w, h, wt=None, gravel=14, glass=6, water=True):
    """Tank outer rectangle (x,y,w,h). wt = y of water surface."""
    wt = wt if wt is not None else y + h * 0.2
    o = ""
    if water:
        o += R(x, wt, w, y + h - wt, WATER, "none", 0) + L(x + 2, wt, x + w - 2, wt, "#3b82f6", 2, "7 4")
    if gravel:
        o += R(x + 3, y + h - gravel - 3, w - 6, gravel, GRAVEL, "none", 0)
        n = max(int(w / 22), 3)
        o += "".join(circ(x + 14 + i * (w - 28) / (n - 1), y + h - gravel / 2 - 3 + (3 if i % 2 else -2), 2.6, GRAVEL_S) for i in range(n))
    o += R(x, y, w, h, "none", GLASS, glass)
    return o


def fish(cx, cy, k=1.0, col="#f97316", flip=False):
    sx = -k if flip else k
    g = (P("M-14 0 L-30 -11 L-30 11 Z", col, "#9a3412", 1.5) + E(0, 0, 17, 10, col, "#9a3412", 1.5) + P("M-2 -9 Q4 -18 10 -8 Z", "#fdba74", "#9a3412", 1.2)
         + circ(9, -2, 2.6, "#111827") + circ(9.8, -2.6, 0.9, "#fff"))
    return f'<g transform="translate({cx} {cy}) scale({sx} {k})">{g}</g>'


def plant(x, y, h=50, col="#16a34a"):
    return (P(f"M{x} {y} Q{x - 10} {y - h * .5} {x} {y - h}", "none", col, 5) + P(f"M{x + 7} {y} Q{x + 17} {y - h * .45} {x + 8} {y - h * .85}", "none", "#22c55e", 4)
            + P(f"M{x - 7} {y} Q{x - 17} {y - h * .4} {x - 9} {y - h * .7}", "none", "#15803d", 4))


def heater(x, y, h=100):
    return (L(x, y - 40, x, y - 6, "#111827", 3) + R(x - 9, y - 10, 18, 14, "#9ca3af", "#475569", 1.5, 3)
            + R(x - 6, y + 2, 12, h, "#374151", "#111827", 1.5, 5) + circ(x, y - 3, 3.2, "#fde047", "#a16207", 1))


def internal_filter(x, y, w=56, h=80):
    o = R(x, y, w, h, "#e5e7eb", "#475569", 2, 6)
    for i in range(1, 6):
        o += L(x + 8, y + 10 + i * (h - 22) / 6, x + w - 8, y + 10 + i * (h - 22) / 6, "#94a3b8", 1.8)
    return o + R(x + 6, y - 8, w - 12, 10, "#475569", "#1e293b", 1.5, 3)


def hose_path(d, w=8):
    return P(d, "none", "#0f172a", w + 3) + P(d, "none", HOSE, w)


def gravel_tube(x, y, h, w=20):
    return R(x - w / 2, y, w, h, "#f8fafc", "#64748b", 2.5, 3) + R(x - w / 2 - 6, y + h - 10, w + 12, 10, "#e2e8f0", "#64748b", 2, 3)


def bucket2(x, y, w=84, h=64, level=0.0, wcol=None, scol="#dbeafe", sline="#3b82f6"):
    """Tapered bucket with a handle and an elliptical opening. The water sits inside the walls (never over the outline) and has an elliptical surface."""
    taper = 8
    wall = f"M{x} {y} L{x + w} {y} L{x + w - taper} {y + h} L{x + taper} {y + h}Z"
    o = P(f"M{x + 4} {y} Q{x + w / 2} {y - h * 0.32} {x + w - 4} {y}", "none", "#64748b", 3)        # handle, behind the bucket
    o += P(wall, "#e2e8f0", "none", 0)
    if level:
        ly = y + h * (1 - level)
        inset = taper * (ly - y) / h + 2.5          # where the wall is at the water line, plus half the stroke
        bottom = y + h - 2.5
        rx = w / 2 - inset
        o += P(f"M{x + inset} {ly} L{x + w - inset} {ly} L{x + w - taper - 1.5} {bottom} L{x + taper + 1.5} {bottom}Z", wcol or WATER, "none", 0)
        o += E(x + w / 2, ly, rx, 4.5, scol, sline, 1.8)
    o += P(wall, "none", "#334155", 3)
    return o + E(x + w / 2, y, w / 2, 6, "#f1f5f9", "#334155", 2.5) if not level else o + E(x + w / 2, y, w / 2, 6, "none", "#334155", 2.5)


def socket(x, y, w=72, h=84):
    return R(x, y, w, h, "#e7e5e4", "#78716c", 3, 10) + R(x + 18, y + 24, 8, 18, "#44403c", "none", 0, 2) + R(x + w - 26, y + 24, 8, 18, "#44403c", "none", 0, 2) + R(x + w / 2 - 4, y + 52, 8, 14, "#44403c", "none", 0, 2)


def plug(x, y, w=64, h=56):
    return R(x - 14, y + 12, 14, 8, "#94a3b8", "#475569", 1, 1) + R(x - 14, y + h - 20, 14, 8, "#94a3b8", "#475569", 1, 1) + R(x, y, w, h, "#fff", "#334155", 3, 12)


def therm(x, y, h=90, col="#dc2626", level=0.55):
    o = R(x - 7, y, 14, h, "#f8fafc", "#475569", 2.5, 7) + circ(x, y + h + 6, 12, col, "#7f1d1d", 2)
    o += R(x - 3, y + h * (1 - level), 6, h * level + 4, col, "none", 0, 3)
    for i in range(5):
        o += L(x + 7, y + 12 + i * (h - 24) / 4, x + 14, y + 12 + i * (h - 24) / 4, "#64748b", 1.5)
    return o


def test_tube(cx, top, h, col, w=24):
    o = R(cx - w / 2, top, w, h, "#ffffff", "#475569", 2.5, w / 2)
    ly = top + h * 0.45
    return o + R(cx - w / 2 + 2, ly, w - 4, top + h - ly - 2, col, "none", 0, w / 2 - 2) + R(cx - w / 2 - 3, top - 3, w + 6, 6, "#94a3b8", "#475569", 1.5, 3)


def net(x, y, ang=0, k=1.0, fill="#fecaca88"):
    g = L(0, 0, 0, 90 * k, "#92400e", 5) + E(0, -22 * k, 26 * k, 24 * k, fill, "#475569", 3)
    return f'<g transform="translate({x} {y}) rotate({ang})">{g}</g>'


_BAG_IDS = [0]


def bag(x, y, w=110, h=90, fish_n=1, wl=0.35, fish_col=None):
    """Clear plastic bag with a twisted neck. The water is clipped to the bag's shape, so it can never overlap the outline;
    the outline is drawn on top. wl = depth of the water line below the bag's top edge, as a fraction of h."""
    _BAG_IDS[0] += 1
    cid = f"bagclip{_BAG_IDS[0]}"
    y0 = y + 14
    body = (f"M{x} {y0} L{x + w} {y0} L{x + w - 10} {y + h - 8} Q{x + w - 12} {y + h} {x + w - 26} {y + h} "
            f"L{x + 26} {y + h} Q{x + 12} {y + h} {x + 10} {y + h - 8}Z")
    wy = y0 + h * wl
    o = f'<clipPath id="{cid}"><path d="{body}"/></clipPath>'
    o += P(body, "#f8fbff", "none", 0)
    o += f'<g clip-path="url(#{cid})">' + R(x - 2, wy, w + 4, y + h - wy + 4, "#a9d1fb", "none", 0) + L(x, wy, x + w, wy, "#3b82f6", 1.8) + "</g>"
    o += P(body, "none", "#64748b", 2.5)
    # twisted neck on top, with a tie
    o += P(f"M{x + w / 2 - 14} {y0} L{x + w / 2 - 5} {y + 2} L{x + w / 2 + 5} {y + 2} L{x + w / 2 + 14} {y0}", "#f1f5f9", "#64748b", 2)
    o += R(x + w / 2 - 8, y - 2, 16, 6, "#94a3b8", "#475569", 1.5, 2)
    for i in range(fish_n):
        o += fish(x + w / 2 + (i - (fish_n - 1) / 2) * 30, wy + 28, 0.7, [fish_col or "#f97316", "#f59e0b", "#ef4444"][i % 3] if fish_col else ["#f97316", "#f59e0b", "#ef4444"][i % 3])
    return o


def sponge(x, y, w=60, h=44):
    o = R(x, y, w, h, "#fde047", "#a16207", 2.5, 10)
    for cx, cy in ((x + 14, y + 12), (x + 32, y + 18), (x + 46, y + 10), (x + 20, y + 30), (x + 42, y + 32)):
        o += circ(cx, cy, 3.2, "#fef9c3", "#ca8a04", 1)
    return o


def dirt(x, y, n=6, seed=1):
    import random
    r = random.Random(seed)
    return "".join(circ(x + r.uniform(-7, 7), y + r.uniform(-22, 22), r.uniform(2, 3.4), "#92400e") for _ in range(n))


def dropper(x, y, ang=0, col="#f59e0b", up=False):
    """Dropper bottle with the nozzle at (x, y). ang=0 -> upside down, nozzle at the bottom."""
    g = (R(-18, -76, 36, 58, col, "#92400e", 2.5, 8) + P("M-9 -18 L9 -18 L4 -2 L-4 -2Z", "#e5e7eb", "#475569", 2) + R(-3, -2, 6, 8, "#e5e7eb", "#475569", 1.5, 2)
         + R(-18, -88, 36, 12, "#374151", "#111827", 2, 4))
    return f'<g transform="translate({x} {y}) rotate({ang})">{g}</g>'


def colour_chart(x, y, w, h, cols, labels):
    o = R(x, y, w, h, "#ffffff", "#94a3b8", 2.5, 8)
    n = len(cols); cw = (w - 20) / n
    for i, (c, l) in enumerate(zip(cols, labels)):
        o += R(x + 10 + i * cw + 3, y + 12, cw - 6, h - 44, c, "#64748b", 1.5, 4) + T(x + 10 + i * cw + cw / 2, y + h - 14, l, 12, "middle", True, INK)
    return o


def drop(x, y, k=1.0, fill="#f59e0b"):
    return P(f"M{x} {y - 14 * k} C{x + 9 * k} {y - 2 * k} {x + 9 * k} {y + 8 * k} {x} {y + 8 * k} C{x - 9 * k} {y + 8 * k} {x - 9 * k} {y - 2 * k} {x} {y - 14 * k}Z", fill, "#1e3a8a" if fill.startswith("#60") else "#92400e", 1.8)
