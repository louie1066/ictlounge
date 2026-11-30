"""Richer drawing helpers for the Christmas and Life Hacks diagrams (plain SVG strings, 520 x 300).

Everything is drawn as a shaded cross-section or side view with gradients, soft shadows and a
numbered step badge. Use scene() to wrap a list of pieces into a finished SVG.
"""
import math
import random
from xml.sax.saxutils import escape

INK = "#1e293b"
MUTE = "#475569"
TEAL = "#0f6b6b"
RED = "#b91c1c"
GREEN = "#15803d"
AMBER = "#b45309"
LINE = "#334155"

_clip = [0]


def _stops(*cols):
    n = len(cols) - 1
    return "".join(f'<stop offset="{i / n:.2f}" stop-color="{c}"/>' for i, c in enumerate(cols))


def _lin(name, *cols, vertical=True):
    d = 'x1="0" y1="0" x2="0" y2="1"' if vertical else 'x1="0" y1="0" x2="1" y2="0"'
    return f'<linearGradient id="k-{name}" {d}>{_stops(*cols)}</linearGradient>'


def _rad(name, *cols):
    return f'<radialGradient id="k-{name}" cx=".4" cy=".35" r=".75">{_stops(*cols)}</radialGradient>'


DEFS = "<defs>" + "".join([
    _lin("steel", "#f1f5f9", "#aab6c8", "#64748b"),
    _lin("steelh", "#64748b", "#cbd5e1", "#64748b", vertical=False),
    _lin("dark", "#64748b", "#334155", "#1e293b"),
    _lin("ceramic", "#ffffff", "#e8edf3"),
    _lin("wood", "#e0b57a", "#b9843f"),
    _lin("woodh", "#c9975a", "#e6bf86", "#c9975a", vertical=False),
    _lin("gold", "#f6b95a", "#d9822b", "#a9521a"),
    _lin("water", "#bfe9fd", "#7cc8f0"),
    _lin("gravy", "#8a5a2b", "#4a2a12"),
    _lin("butter", "#fff1a8", "#f2c94c"),
    _lin("batter", "#fff6cf", "#f3dc93"),
    _lin("pastry", "#f4d9a0", "#d9a85c"),
    _lin("potato", "#f8e7a8", "#e9c46a"),
    _lin("roast", "#f3b35a", "#c26a1c"),
    _lin("cranb", "#ef4444", "#991b1b"),
    _lin("fruit", "#6b3a1f", "#2e1608"),
    _lin("pink", "#fecdd3", "#fb9aa5"),
    _lin("bacon", "#e58b73", "#b4513a"),
    _lin("sausage", "#f0b9a0", "#d08a6c"),
    _lin("fabric", "#bfdbfe", "#93c5fd"),
    _lin("glassg", "#ffffff", "#dbeafe"),
    _lin("flame", "#fde047", "#f97316"),
    _lin("lemon", "#fde68a", "#f5c518"),
    _lin("foil", "#ffffff", "#c3ccd8", "#f1f5f9", vertical=False),
    _lin("floor", "#e2e8f0", "#cbd5e1"),
    _rad("ball", "#ffffff", "#cbd5e1"),
    '<filter id="k-blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3"/></filter>',
]) + "</defs>"


# ---- text, lines and shapes -------------------------------------------------------------------

def T(x, y, s, size=14, anchor="middle", bold=False, fill=INK):
    w = ' font-weight="700"' if bold else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial, Helvetica, sans-serif" '
            f'font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>')


def L(x1, y1, x2, y2, stroke=LINE, w=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linecap="round"{d}/>')


def R(x, y, w, h, fill="url(#k-ceramic)", stroke=LINE, sw=2, rx=0):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def E(cx, cy, rx, ry, fill="url(#k-ceramic)", stroke=LINE, sw=2, rot=0, op=1):
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{t}{o}/>')


def P(d, fill="none", stroke=LINE, sw=2.5, op=1):
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round"{o}/>')


def shadow(cx, cy, rx, ry=7, op=0.22):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#0f172a" opacity="{op}" filter="url(#k-blur)"/>'


def arrow(x1, y1, x2, y2, color=TEAL, w=4):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - 11 * math.cos(ang), y2 - 11 * math.sin(ang)
    px, py = -math.sin(ang) * 6.5, math.cos(ang) * 6.5
    return (L(x1, y1, bx, by, color, w) +
            f'<polygon points="{x2},{y2} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')


def curve_arrow(cx, cy, r, a0, a1, color=TEAL, w=4):
    r0, r1 = math.radians(a0), math.radians(a1)
    x0, y0 = cx + r * math.cos(r0), cy + r * math.sin(r0)
    x1, y1 = cx + r * math.cos(r1), cy + r * math.sin(r1)
    sweep = 1 if a1 > a0 else 0
    large = 1 if abs(a1 - a0) > 180 else 0
    arc = P(f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} {sweep} {x1:.1f} {y1:.1f}", stroke=color, sw=w)
    tang = r1 + (math.pi / 2 if sweep else -math.pi / 2)
    bx, by = x1 - 11 * math.cos(tang), y1 - 11 * math.sin(tang)
    px, py = -math.sin(tang) * 6.5, math.cos(tang) * 6.5
    head = (f'<polygon points="{x1 + 3 * math.cos(tang):.1f},{y1 + 3 * math.sin(tang):.1f} '
            f'{bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')
    return arc + head


def tick(x, y, color=GREEN):
    return P(f"M{x - 12} {y} L{x - 3} {y + 10} L{x + 14} {y - 12}", stroke=color, sw=5)


def cross(x, y, color=RED):
    return L(x - 10, y - 10, x + 10, y + 10, color, 5) + L(x - 10, y + 10, x + 10, y - 10, color, 5)


def callout(px, py, tx, ty, text, anchor="start", color=INK, size=13):
    """Dot on the object at (px, py), a leader line to the label at (tx, ty)."""
    lx = tx - 4 if anchor == "start" else tx + 4 if anchor == "end" else tx
    ly = ty - 4
    return (f'<circle cx="{px}" cy="{py}" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>'
            + L(px, py, lx, ly + 1, "#64748b", 1.5)
            + T(tx, ty + 4, text, size, anchor, True, color))


def pill(x, y, text, fill="#fff7ed", stroke=AMBER, color=AMBER, size=14):
    w = 9 * len(text) * size / 14 + 18
    return (f'<rect x="{x - w / 2:.0f}" y="{y - 14}" width="{w:.0f}" height="26" rx="13" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="1.8"/>' + T(x, y + 5, text, size, "middle", True, color))


# ---- scene wrapper -------------------------------------------------------------------------------

def scene(slug, title, desc, body, n=None, cap=None, sub=None, w=520, h=300):
    out = [DEFS, f'<rect id="k-bg" width="{w}" height="{h}" fill="#ffffff"/>']
    if n is not None:  # step diagrams keep a short title; the top picture of a guide does not repeat the page heading
        out.append(T(14, 32, title, 18, "start", True, TEAL))
    out += body
    if cap:
        out.append(T(w / 2, h - (30 if sub else 16), cap, 15, "middle", True, INK))
    if sub:
        out.append(T(w / 2, h - 12, sub, 13, "middle", False, MUTE))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="{slug}-t {slug}-d">\n  <title id="{slug}-t">{escape(title)}</title>\n'
            f'  <desc id="{slug}-d">{escape(desc)}</desc>\n  ' + "\n  ".join(out) + "\n</svg>\n")


# ---- surfaces and heat ---------------------------------------------------------------------------

WT = 222  # top of the worktop: stand things so their bottoms are at WT


def worktop(y=WT, x0=20, x1=500):
    return (R(x0, y, x1 - x0, 12, "url(#k-wood)", "#8a5a25", 1.5, 3) + R(x0, y + 12, x1 - x0, 6, "#c8d0db", "#94a3b8", 1)
            + shadow((x0 + x1) / 2, y + 2, (x1 - x0) / 2 - 20, 4, 0.12))


def hob(x, y, w=170):
    return (R(x, y, w, 14, "url(#k-dark)", "#0f172a", 1.5, 3)
            + "".join(R(x + 14 + i * 20, y - 5, 12, 5, "#1e293b", "#0f172a", 1, 2) for i in range(int((w - 28) // 20)))
            + shadow(x + w / 2, y + 16, w / 2, 4, 0.15))


def flame(cx, y, n=3, spread=24, size=16):
    out = []
    for i in range(n):
        x = cx + (i - (n - 1) / 2) * spread
        out.append(P(f"M{x} {y} C{x - 9} {y - size * .5} {x - 3} {y - size * .8} {x} {y - size * 1.4} "
                     f"C{x + 3} {y - size * .8} {x + 9} {y - size * .5} {x} {y}Z", "url(#k-flame)", "#ea580c", 1))
    return "".join(out)


def steam(x, y, n=3, h=34, op=0.55):
    out = []
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * 16
        out.append(P(f"M{xx} {y} q-7 -{h * .25} 0 -{h * .5} q7 -{h * .25} 0 -{h * .5}", stroke="#94a3b8", sw=3, op=op))
    return "".join(out)


def bubbles(x0, x1, y, n=5, seed=3, r=4):
    rnd = random.Random(seed)
    return "".join(E(rnd.uniform(x0, x1), y + rnd.uniform(-4, 4), rnd.uniform(r * .6, r), rnd.uniform(r * .6, r),
                     "#ffffffaa", "#ffffff", 1) for _ in range(n))


# ---- cookware (cross-sections) -------------------------------------------------------------------

def _inner(x, y, w, h, t, r):
    return (f"M{x + t} {y} V{y + h - t - r} Q{x + t} {y + h - t} {x + t + r} {y + h - t} H{x + w - t - r} "
            f"Q{x + w - t} {y + h - t} {x + w - t} {y + h - t - r} V{y} Z")


def pot(x, y, w, h, level=0.6, liquid="url(#k-water)", handle=True, lid=False, wall=9, items="", surf="#ffffffcc"):
    """Cross-section of a pan: (x, y) top-left. `items` is drawn inside, clipped to the contents."""
    _clip[0] += 1
    cid = f"c{_clip[0]}"
    inner = _inner(x, y, w, h, wall, 8)
    ytop = y + wall + (h - 2 * wall) * (1 - level)
    out = [shadow(x + w / 2, y + h + 6, w / 2 + 6, 5)]
    if handle:
        out.append(R(x + w - 2, y + 14, 66, 12, "url(#k-dark)", "#0f172a", 1.5, 6))
        out.append(R(x - 34, y + 14, 36, 12, "url(#k-dark)", "#0f172a", 1.5, 6) if handle == "both" else "")
    out.append(P(f"M{x} {y} V{y + h - 12} Q{x} {y + h} {x + 12} {y + h} H{x + w - 12} Q{x + w} {y + h} {x + w} {y + h - 12} V{y} Z",
                 "url(#k-steel)", "#475569", 2.5))
    out.append(f'<clipPath id="{cid}"><path d="{inner}"/></clipPath>')
    out.append(f'<path d="{inner}" fill="#f1f5f9"/>')
    if liquid:
        out.append(f'<g clip-path="url(#{cid})"><rect x="{x}" y="{ytop:.1f}" width="{w}" height="{h}" fill="{liquid}"/>'
                   f'<rect x="{x}" y="{ytop:.1f}" width="{w}" height="3" fill="{surf}"/></g>')
    if items:
        out.append(f'<g clip-path="url(#{cid})">{items}</g>')
    out.append(R(x - 5, y - 4, w + 10, 8, "url(#k-steel)", "#475569", 2, 3))
    if lid:
        out.append(P(f"M{x - 4} {y - 4} Q{x + w / 2} {y - 34} {x + w + 4} {y - 4}Z", "url(#k-steel)", "#475569", 2.5))
        out.append(E(x + w / 2, y - 25, 7, 5, "url(#k-dark)", "#0f172a", 1.5))
    return "".join(out)


def tin(x, y, w, h=34, items="", wall=6, fill="#f8fafc", flat=False):
    """Cross-section of a roasting tin (open top). Items sit on the floor of the tin."""
    _clip[0] += 1
    cid = f"c{_clip[0]}"
    inner = f"M{x + wall} {y} V{y + h - wall} H{x + w - wall} V{y} Z"
    return (shadow(x + w / 2, y + h + 5, w / 2 + 6, 5)
            + P(f"M{x} {y} L{x + 8} {y + h} H{x + w - 8} L{x + w} {y}Z", "url(#k-steel)", "#475569", 2.5)
            + f'<clipPath id="{cid}"><path d="M{x + 7} {y} L{x + 12} {y + h - 6} H{x + w - 12} L{x + w - 7} {y}Z"/></clipPath>'
            + f'<path d="M{x + 7} {y} L{x + 12} {y + h - 6} H{x + w - 12} L{x + w - 7} {y}Z" fill="{fill}"/>'
            + f'<g clip-path="url(#{cid})">{items}</g>'
            + R(x - 6, y - 5, w + 12, 7, "url(#k-steel)", "#475569", 2, 3))


def bowl(x, y, w, h=46, fill="url(#k-batter)", level=0.7, edge="#94a3b8", items=""):
    """Cross-section of a bowl, (x, y) top-left."""
    _clip[0] += 1
    cid = f"c{_clip[0]}"
    d = f"M{x} {y} Q{x + 4} {y + h} {x + w / 2} {y + h} Q{x + w - 4} {y + h} {x + w} {y}Z"
    yt = y + h * (1 - level)
    return (shadow(x + w / 2, y + h + 6, w / 2 - 6, 4)
            + f'<path d="{d}" fill="url(#k-ceramic)" stroke="{edge}" stroke-width="2.5"/>'
            + f'<clipPath id="{cid}"><path d="M{x + 5} {y} Q{x + 8} {y + h - 5} {x + w / 2} {y + h - 5} Q{x + w - 8} {y + h - 5} {x + w - 5} {y}Z"/></clipPath>'
            + f'<g clip-path="url(#{cid})"><rect x="{x}" y="{yt:.1f}" width="{w}" height="{h}" fill="{fill}"/>'
            + f'<rect x="{x}" y="{yt:.1f}" width="{w}" height="3" fill="#ffffff88"/>{items}</g>'
            + R(x - 3, y - 4, w + 6, 6, "url(#k-ceramic)", edge, 2, 3))


def jug(x, y, w=50, h=70, fill="url(#k-batter)", level=0.7, edge="#94a3b8"):
    _clip[0] += 1
    cid = f"c{_clip[0]}"
    d = f"M{x} {y} L{x + 3} {y + h - 6} Q{x + 4} {y + h} {x + 10} {y + h} H{x + w - 10} Q{x + w - 4} {y + h} {x + w - 3} {y + h - 6} L{x + w} {y}Z"
    yt = y + h * (1 - level)
    return (shadow(x + w / 2, y + h + 5, w / 2 + 4, 4)
            + P(f"M{x + w} {y + 12} q24 0 22 24 q-2 20 -22 18", stroke=edge, sw=6)
            + f'<path d="{d}" fill="#ffffffcc" stroke="{edge}" stroke-width="2.5"/>'
            + f'<clipPath id="{cid}"><path d="{d}"/></clipPath>'
            + f'<g clip-path="url(#{cid})"><rect x="{x}" y="{yt:.1f}" width="{w}" height="{h}" fill="{fill}"/>'
            + f'<rect x="{x}" y="{yt:.1f}" width="{w}" height="3" fill="#ffffff88"/></g>'
            + P(f"M{x - 4} {y} L{x + w + 4} {y}", stroke=edge, sw=3))


def basin(x, y, w, h=70, fill="url(#k-fruit)", level=0.8, rim="#94a3b8"):
    """Pudding basin cross-section (round-bottomed)."""
    _clip[0] += 1
    cid = f"c{_clip[0]}"
    d = f"M{x} {y} Q{x} {y + h} {x + w / 2} {y + h} Q{x + w} {y + h} {x + w} {y}Z"
    di = f"M{x + 6} {y} Q{x + 6} {y + h - 7} {x + w / 2} {y + h - 7} Q{x + w - 6} {y + h - 7} {x + w - 6} {y}Z"
    yt = y + h * (1 - level)
    return (shadow(x + w / 2, y + h + 5, w / 2, 4)
            + f'<path d="{d}" fill="url(#k-ceramic)" stroke="{rim}" stroke-width="2.5"/>'
            + f'<clipPath id="{cid}"><path d="{di}"/></clipPath>'
            + f'<g clip-path="url(#{cid})"><rect x="{x}" y="{yt:.1f}" width="{w}" height="{h}" fill="{fill}"/></g>'
            + R(x - 4, y - 5, w + 8, 8, "url(#k-ceramic)", rim, 2, 4))


def tray(x, y, w, items="", h=9):
    """Flat baking tray, side view, with items sitting on top (drawn before the tray lip)."""
    return (shadow(x + w / 2, y + h + 4, w / 2 + 4, 3)
            + items + R(x, y, w, h, "url(#k-steel)", "#475569", 2, 4))


def muffin_tin(x, y, w=240, h=30, holes=6, fills=None, items=""):
    """Side-on cross-section of a muffin tin with `holes` cups."""
    cw = (w - 8) / holes
    out = [shadow(x + w / 2, y + h + 6, w / 2, 4)]
    out.append(R(x, y, w, 8, "url(#k-steel)", "#475569", 2, 3))
    for i in range(holes):
        cx = x + 4 + i * cw
        out.append(P(f"M{cx + 3} {y + 6} L{cx + 7} {y + h} H{cx + cw - 7} L{cx + cw - 3} {y + 6}",
                     (fills[i] if fills else "#e2e8f0"), "#475569", 2))
    out.append(items)
    return "".join(out)


def oven(x, y, w, h, shelf_y=None, temp=None, fan=True):
    """Cut-away of an oven with two heating bars and one shelf. Draw items on shelf_y after this."""
    out = [shadow(x + w / 2, y + h + 8, w / 2 + 6, 5),
           R(x, y, w, h, "url(#k-steel)", "#475569", 3, 10),
           R(x + 10, y + 10, w - 20, h - 20, "#fef3e2", "#9a8f80", 2, 6),
           L(x + 14, y + 16, x + w - 14, y + 16, "#f97316", 5),
           L(x + 14, y + h - 16, x + w - 14, y + h - 16, "#f97316", 5)]
    for gy in (y + h * .34, y + h * .6, y + h * .84):
        out.append(L(x + 12, gy, x + 24, gy, "#9a8f80", 2))
        out.append(L(x + w - 24, gy, x + w - 12, gy, "#9a8f80", 2))
    if shelf_y is not None:
        out.append(L(x + 12, shelf_y, x + w - 12, shelf_y, "#64748b", 3))
        out.append(L(x + 12, shelf_y + 4, x + w - 12, shelf_y + 4, "#94a3b8", 1.5))
    if fan:
        out.append(C_dot(x + w - 30, y + h / 2, 7))
    if temp:
        out.append(pill(x + w / 2, y + h + 24, temp))
    return "".join(out)


def C_dot(cx, cy, r, fill="#94a3b8"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="#64748b" stroke-width="1.5"/>'


def clock(cx, cy, r=34, minutes=None, label=None, arc_from=0):
    """Timer dial. `minutes` shades a wedge (out of 60) and sets the hand."""
    out = [shadow(cx, cy + r + 4, r, 4),
           f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{LINE}" stroke-width="3"/>']
    for i in range(12):
        a = math.radians(i * 30 - 90)
        out.append(L(cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a),
                     cx + (r - 3) * math.cos(a), cy + (r - 3) * math.sin(a), LINE, 2))
    if minutes:
        a0 = math.radians(-90)
        a1 = math.radians(-90 + 6 * minutes)
        large = 1 if minutes > 30 else 0
        out.append(P(f"M{cx} {cy} L{cx + (r - 6) * math.cos(a0):.1f} {cy + (r - 6) * math.sin(a0):.1f} "
                     f"A{r - 6} {r - 6} 0 {large} 1 {cx + (r - 6) * math.cos(a1):.1f} {cy + (r - 6) * math.sin(a1):.1f}Z",
                     "#99f6e4", TEAL, 1.5, 0.9))
        out.append(L(cx, cy, cx + (r - 10) * math.cos(a1), cy + (r - 10) * math.sin(a1), TEAL, 3))
    out.append(f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="{TEAL}"/>')
    if label:
        out.append(T(cx, cy + r + 20, label, 14, "middle", True, TEAL))
    return "".join(out)


def thermometer(x, y, reading="75°C", length=70, angle=0):
    """Probe thermometer, tip pointing down at (x, y) tip end. Dial sits on top."""
    return (f'<g transform="rotate({angle} {x} {y})">'
            + L(x, y, x, y - length, "#64748b", 4)
            + E(x, y - length - 18, 20, 20, "#ffffff", LINE, 3)
            + P(f"M{x - 15} {y - length - 12} A16 16 0 0 1 {x + 15} {y - length - 12}", stroke="#cbd5e1", sw=5)
            + P(f"M{x + 2} {y - length - 12} A16 16 0 0 1 {x + 15} {y - length - 12}", stroke="#22c55e", sw=5)
            + L(x, y - length - 18, x + 11, y - length - 28, RED, 2.5)
            + "</g>"
            + T(x + 26, y - length - 38, reading, 14, "start", True, GREEN))


def spoon(x, y, length=90, angle=0, wood=True):
    col = "url(#k-woodh)" if wood else "url(#k-steel)"
    return (f'<g transform="rotate({angle} {x} {y})">' + R(x - 4, y, 8, length, col, "#8a5a25", 1.5, 4)
            + E(x, y + length + 10, 13, 18, col, "#8a5a25", 1.5) + "</g>")


def whisk(x, y, angle=0):
    out = [f'<g transform="rotate({angle} {x} {y})">', R(x - 4, y, 8, 44, "url(#k-steel)", "#475569", 1.5, 4)]
    for i in range(-3, 4):
        out.append(P(f"M{x} {y + 42} C{x + i * 9} {y + 62} {x + i * 9} {y + 74} {x} {y + 84}", stroke="#64748b", sw=2))
    out.append("</g>")
    return "".join(out)


def knife(x, y, length=110, angle=0):
    return (f'<g transform="rotate({angle} {x} {y})">'
            + P(f"M{x} {y} L{x + 60} {y - 6} Q{x + length} {y - 4} {x + length} {y + 6} L{x + 60} {y + 10} L{x} {y + 10}Z",
                "url(#k-steel)", "#475569", 2)
            + R(x - 56, y - 1, 58, 13, "url(#k-dark)", "#0f172a", 1.5, 6) + "</g>")


def board(x, y, w=200, h=16):
    return (shadow(x + w / 2, y + h + 4, w / 2, 3)
            + R(x, y, w, h, "url(#k-woodh)", "#8a5a25", 2, 5) + R(x + 4, y + 3, w - 8, 3, "#ffffff55", "none", 0, 2))


def blob(cx, cy, rx, ry, seed=1, fill="url(#k-potato)", stroke="#a16207", sw=1.8, rough=.18, n=9):
    """Irregular rounded shape (potato, pastry, berry cluster)."""
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = i * 2 * math.pi / n
        k = 1 + rnd.uniform(-rough, rough)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    # smooth closed curve through midpoints
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f"M{mids[-1][0]:.1f} {mids[-1][1]:.1f} " + " ".join(
        f"Q{pts[i][0]:.1f} {pts[i][1]:.1f} {mids[i][0]:.1f} {mids[i][1]:.1f}" for i in range(n))
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def berries(x0, x1, y0, y1, n=14, seed=2, r=8, split=0):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        cx, cy = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        out.append(E(cx, cy, r, r, "url(#k-cranb)", "#7f1d1d", 1.5))
        out.append(E(cx - r * .3, cy - r * .35, r * .28, r * .2, "#ffffffaa", "none", 0))
        if i < split:
            out.append(L(cx - r * .6, cy + r * .2, cx + r * .6, cy - r * .2, "#fecdd3", 2))
    return "".join(out)


def zoom_ring(cx, cy, r, inner, label=None):
    """A magnifier circle showing `inner` (already drawn at a larger scale)."""
    _clip[0] += 1
    cid = f"c{_clip[0]}"
    out = (f'<clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
           f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff"/>'
           f'<g clip-path="url(#{cid})">{inner}</g>'
           f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TEAL}" stroke-width="4"/>')
    if label:
        out += T(cx, cy + r + 18, label, 13, "middle", True, TEAL)
    return out


def hobpot(x, y, w, h, level=.6, liquid="url(#k-water)", items="", lid=False, flames=3, fsize=16, steam_n=0, handle=True):
    """A pan on a hob with flames. y is the top of the pan; its bottom sits on the hob at y + h + 6."""
    hy = y + h + 6
    out = [hob(x - 12, hy, w + 24)]
    if flames:
        out.append(flame(x + w / 2, hy + 24, flames, 26, fsize))
    out.append(pot(x, y, w, h, level, liquid, handle, lid, items=items))
    if steam_n:
        out.append(steam(x + w / 2, y - 6, steam_n))
    return "".join(out)


def fridge(x, y, w=90, h=150):
    return (shadow(x + w / 2, y + h + 4, w / 2, 4)
            + R(x, y, w, h, "url(#k-steel)", "#475569", 3, 10) + L(x + 4, y + h * .32, x + w - 4, y + h * .32, "#475569", 2.5)
            + R(x + w - 16, y + 14, 6, 30, "#475569", "#334155", 1, 3) + R(x + w - 16, y + h * .32 + 14, 6, 44, "#475569", "#334155", 1, 3))
