"""Bike drawing helpers for the v121 upgrade scripts (brakes, gears, chain, inner tube, lock). House style, 520x300."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

TYRE, TYRE_S = "#1f2937", "#0f172a"
PAD, PAD_S = "#f97316", "#9a3412"
FRAME, FRAME_S = "#0f766e", "#134e4a"
RIM = "url(#gl-steel)"
CABLE = "#111827"


def circ(cx, cy, r, fill="none", stroke="none", sw=2):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def hexbolt(cx, cy, r=6):
    pts = [(cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k))) for k in range(6)]
    return poly(pts, "url(#gl-steel)", "#334155", 1.8) + circ(cx, cy, r * 0.35, "#475569", "none")


def wheel_side(cx, cy, r=58, spokes=24, tyre_w=None):
    tw = tyre_w or max(r * 0.16, 4)
    o = circ(cx, cy, r - tw / 2, "none", TYRE, tw)
    o += circ(cx, cy, r - tw - 1.5, "none", "#94a3b8", max(r * 0.045, 2))
    for k in range(spokes):
        a = math.radians(k * 360 / spokes)
        o += L(cx + 6 * math.cos(a), cy + 6 * math.sin(a), cx + (r - tw - 3) * math.cos(a), cy + (r - tw - 3) * math.sin(a), "#cbd5e1", 0.9)
    return o + circ(cx, cy, max(r * 0.09, 3), "#64748b", "#334155", 1.5)


def bike_side(ox, oy, s=1.0, wheel_r=58):
    """Whole bike, side view, drive side. Rear axle at (ox,oy); front axle at (ox+260*s, oy)."""
    X = lambda x: ox + x * s
    Y = lambda y: oy + y * s
    o = wheel_side(ox, oy, wheel_r * s) + wheel_side(X(260), oy, wheel_r * s)
    st = f'fill="none" stroke="{FRAME}" stroke-width="{max(5 * s, 3)}" stroke-linecap="round" stroke-linejoin="round"'
    segs = [((0, 0), (110, 5)), ((0, 0), (85, -78)), ((110, 5), (85, -78)), ((85, -78), (220, -84)), ((110, 5), (225, -76)), ((220, -86), (232, -62)), ((232, -62), (260, 0))]
    for a, b in segs:
        o += f'<line x1="{X(a[0])}" y1="{Y(a[1])}" x2="{X(b[0])}" y2="{Y(b[1])}" {st}/>'
    o += L(X(85), Y(-78), X(82), Y(-104), "#64748b", 5 * s) + R(X(58), Y(-114), 50 * s, 10 * s, "#1f2937", "#0f172a", 1, 4 * s)
    o += L(X(220), Y(-86), X(214), Y(-108), "#64748b", 5 * s) + L(X(214), Y(-108), X(190), Y(-112), "#1f2937", 6 * s)
    o += circ(X(110), Y(5), 17 * s, "none", "#475569", 3 * s) + circ(X(0), oy, 12 * s, "none", "#475569", 2.5 * s)
    o += L(X(0), Y(-13), X(110), Y(-12), "#1f2937", 2.5 * s) + L(X(0), Y(13), X(110), Y(22), "#1f2937", 2.5 * s)
    o += L(X(110), Y(5), X(120), Y(36), "#475569", 5 * s) + R(X(112), Y(36), 22 * s, 6 * s, "#1f2937", "#1f2937", 1, 2)
    return o


def caliper_front(cx, y0, gl=6, gr=6, show_cable=True, pad_bolts=True, spokes=True):
    """Rim brake seen from the front of the bike. Tyre on top, rim below it, caliper arms and pads either side.
    y0 = top of the tyre. gl / gr = gap between rim and left / right pad (drawing units)."""
    rim_l, rim_r = cx - 11, cx + 11
    padw = 10
    arm_l = cx - 52 - max(gl - 6, 0)
    arm_r = cx + 52 + max(gr - 6, 0)
    yp = y0 + 90
    o = R(cx - 25, y0, 50, 60, TYRE, TYRE_S, 2.5, 20)
    o += R(rim_l, y0 + 58, 22, 86, RIM, "#475569", 2.2, 2) + L(cx, y0 + 62, cx, y0 + 144, "#cbd5e1", 1.2)
    if spokes:
        o += L(cx - 3, y0 + 144, cx - 17, y0 + 176, "#cbd5e1", 1.3) + L(cx + 3, y0 + 144, cx + 17, y0 + 176, "#cbd5e1", 1.3)
    # arms
    for sgn, ax in ((-1, arm_l), (1, arm_r)):
        d = f"M{cx} {y0 - 32} C{cx + sgn * 34} {y0 - 42} {cx + sgn * 62} {y0 - 18} {ax} {y0 + 26} L{ax} {yp}"
        o += P(d, "none", "#334155", 13) + P(d, "none", "#cbd5e1", 8)
    gl_x = rim_l - gl
    gr_x = rim_r + gr
    o += L(arm_l, yp, gl_x - padw, yp, "#334155", 9) + L(arm_r, yp, gr_x + padw, yp, "#334155", 9)
    o += R(gl_x - padw, yp - 17, padw, 34, PAD, PAD_S, 2, 2) + R(gr_x, yp - 17, padw, 34, PAD, PAD_S, 2, 2)
    o += circ(cx, y0 - 32, 10, "url(#gl-steel)", "#334155", 2.2) + L(cx - 5, y0 - 32, cx + 5, y0 - 32, "#334155", 2)
    if pad_bolts:
        o += hexbolt(arm_l, yp, 6.5) + hexbolt(arm_r, yp, 6.5)
    if show_cable:
        o += P(f"M{cx + 100} {y0 - 62} Q{cx + 64} {y0 - 58} {cx + 56} {y0 - 22}", "none", CABLE, 7)
        o += P(f"M{cx + 56} {y0 - 24} L{cx + 40} {y0 - 6}", "none", "#94a3b8", 2.4) if False else ""
        o += L(cx + 56, y0 - 22, cx - 42, y0 - 22, "#94a3b8", 2.4)
        o += R(cx - 48, y0 - 30, 14, 14, "url(#gl-steel)", "#334155", 2, 3) + L(cx - 44, y0 - 23, cx - 38, y0 - 23, "#334155", 2)
    return o


def pad_side(x, y, w=110, h=44, grooves=4, worn=False, hard=False):
    """A brake pad seen from the side: rubber block on a metal holder with a bolt stud."""
    o = R(x, y + h - 6, w, 18, "url(#gl-steel)", "#475569", 2, 4) + R(x + w - 26, y + h + 12, 12, 16, "url(#gl-steel)", "#475569", 2, 2)
    o += R(x, y, w, h, PAD, PAD_S, 2.5, 6)
    if not worn:
        for k in range(grooves):
            gx = x + 14 + k * (w - 28) / (grooves - 1)
            o += L(gx, y + 5, gx, y + h - 5, PAD_S, 3)
    return o


def sprocket(cx, cy, r, fill="#e2e8f0", teeth=True):
    o = circ(cx, cy, r, fill, "#475569", 2.2)
    if teeth:
        n = max(int(r * 0.9), 12)
        o += circ(cx, cy, r + 1.5, "none", "#475569", 2, ) if False else ""
        o += f'<circle cx="{cx}" cy="{cy}" r="{r - 1.5}" fill="none" stroke="#94a3b8" stroke-width="2.6" stroke-dasharray="2.2 2.4"/>'
    return o


def drive_side(cx=200, cy=120, show_chain=True, rs=47, adjuster=False, chain_len=160):
    """Rear derailleur, cassette and chain seen from the drive (right) side of the bike, front of the bike on the left.
    Axle at (cx, cy). The chain sits on a middle sprocket of radius rs and takes an S-shaped path through the cage."""
    o = ""
    radii = [rs + 21, rs + 10, rs, rs - 12, rs - 24, rs - 34]
    for r in radii:
        o += sprocket(cx, cy, r, "#e2e8f0" if r != radii[-1] else "#f8fafc")
    o += circ(cx, cy, 8, "#64748b", "#334155", 2)
    U = (cx - 14, cy + rs + 29)
    Lw = (cx, cy + rs + 73)
    # hanger, body, cage plates and wheels
    o += R(cx - 6, cy - 10, 30, 18, FRAME, FRAME_S, 2.2, 4)
    o += P(f"M{U[0]} {U[1]} L{Lw[0]} {Lw[1]}", "none", "#334155", 22) + P(f"M{U[0]} {U[1]} L{Lw[0]} {Lw[1]}", "none", "#94a3b8", 17)
    o += R(cx + 4, cy + 4, 38, 40, "#475569", "#1e293b", 2.5, 8)
    o += P(f"M{cx + 20} {cy + 44} L{U[0] + 4} {U[1] - 4}", "none", "#334155", 11) + P(f"M{cx + 20} {cy + 44} L{U[0] + 4} {U[1] - 4}", "none", "#94a3b8", 6.5)
    o += circ(U[0], U[1], 12, "#cbd5e1", "#334155", 2.2) + circ(U[0], U[1], 3, "#475569") + circ(Lw[0], Lw[1], 12, "#cbd5e1", "#334155", 2.2) + circ(Lw[0], Lw[1], 3, "#475569")
    if adjuster:
        o += L(cx + 42, cy + 18, cx + 120, cy + 18, "#94a3b8", 2.4) + R(cx + 42, cy + 12, 18, 12, "url(#gl-steel)", "#334155", 2, 3)
        o += "".join(L(cx + 46 + k * 4.5, cy + 14, cx + 46 + k * 4.5, cy + 22, "#64748b", 1.2) for k in range(3))
    if show_chain:
        top = cy - rs
        d = (f"M{cx - chain_len} {top} L{cx} {top} A{rs} {rs} 0 0 1 {cx} {cy + rs} "
             f"C{cx - 12} {cy + rs + 4} {U[0] - 12} {cy + rs + 12} {U[0] - 12} {U[1]} "
             f"A12 12 0 0 0 {U[0] + 12} {U[1]} L{Lw[0] + 12} {Lw[1]} A12 12 0 0 1 {Lw[0]} {Lw[1] + 12} L{cx - chain_len} {Lw[1] + 16}")
        o += P(d, "none", "#1f2937", 6) + f'<path d="{d}" fill="none" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="3.5 4.5"/>'
    return o


def cassette_back(x0, y0, sel=None, n=6, h0=150, step=22, w=22, gap=5, centre_y=None):
    """Rear sprockets seen from behind the bike: biggest next to the wheel (left), smallest on the outside (right).
    sel = index of the sprocket that carries the chain (0 = biggest)."""
    cy = centre_y if centre_y is not None else y0
    o = ""
    for i in range(n):
        h = h0 - i * step
        x = x0 + i * (w + gap)
        fill = "#fde68a" if sel == i else "#e2e8f0"
        o += R(x, cy - h / 2, w, h, fill, "#475569", 2.2, 5)
        for ty in range(int(cy - h / 2) + 5, int(cy + h / 2) - 3, 8):
            o += L(x + 3, ty, x + w - 3, ty, "#94a3b8", 1.2)
    return o


def chain_close(x, y, n=10, s=1.0):
    """Bike chain, side view, left end at (x, y). n pins; rollers poke above and below the side plates.
    Even links are outer plates (front), odd links are inner plates (behind)."""
    pitch, rr, ph = 36 * s, 14 * s, 22 * s
    xs = [x + k * pitch for k in range(n)]
    o = "".join(circ(px, y, rr, "#e2e8f0", "#475569", 2 * s) for px in xs)
    for k in range(1, n - 1, 2):
        o += R(xs[k] - 13 * s, y - ph / 2 + 1, pitch + 26 * s, ph - 2, "#8696aa", "#475569", 2 * s, ph / 2)
    for k in range(0, n - 1, 2):
        o += R(xs[k] - 13 * s, y - ph / 2, pitch + 26 * s, ph, "#cbd5e1", "#475569", 2 * s, ph / 2)
    o += "".join(circ(px, y, 4.2 * s, "#475569", "#1e293b", 1.2) for px in xs)
    return o


def drop(x, y, k=1.0, fill="#f59e0b"):
    return P(f"M{x} {y - 14 * k} C{x + 9 * k} {y - 2 * k} {x + 9 * k} {y + 8 * k} {x} {y + 8 * k} C{x - 9 * k} {y + 8 * k} {x - 9 * k} {y - 2 * k} {x} {y - 14 * k}Z", fill, "#92400e", 1.8)


def rag(x, y, w=70, h=44, rot=0):
    g = R(-w / 2, -h / 2, w, h, "#fde68a", "#a16207", 2.5, 10) + L(-w / 2 + 8, -4, w / 2 - 8, -4, "#d6a93a", 1.5) + L(-w / 2 + 8, 6, w / 2 - 8, 6, "#d6a93a", 1.5)
    return f'<g transform="translate({x} {y}) rotate({rot})">{g}</g>'


def tyre_section(cx, cy, s=1.0, tube=True, tape=True, valve=True, pinched=False, bead_out=False, thorn=False, lever=False, tube_fill="#9ca3af"):
    """Cross-section through a wheel: rim channel (U shape with hooks), tyre, optional tube and valve.
    Local origin = top of the rim walls, middle. Rim is 70 wide and 50 deep; tyre dome rises above."""
    g = ""
    # tyre dome
    rx = 46 if bead_out else 30
    ry = -18 if bead_out else -2
    g += P(f"M-30 -2 C-52 -76 {rx + 22} -76 {rx} {ry}", "none", TYRE, 13)
    g += circ(-30, -2, 8, TYRE, TYRE_S, 1.5) + circ(rx, ry, 8, TYRE, TYRE_S, 1.5)
    if thorn:
        g += poly([(-6, -62), (6, -62), (0, -42)], "#a16207", "#713f12", 1.5)
    if tube:
        g += circ(0, -20, 25, tube_fill, "#4b5563", 2) + circ(-8, -28, 6, "#e5e7eb", "none")
    # rim channel
    g += P("M-35 -8 L-35 0 L-35 50 L35 50 L35 0 L35 -8", "none", "#475569", 9) + P("M-35 -8 L-35 0 L-35 50 L35 50 L35 0 L35 -8", "none", "#e2e8f0", 5)
    g += L(-35, -2, -24, -2, "#475569", 5) + L(35, -2, 24, -2, "#475569", 5)
    if tube and pinched:
        g += circ(33, 2, 10, "#ef4444", "#7f1d1d", 2)
    if tape:
        g += L(-30, 43, -4, 43, "#f59e0b", 4) + L(4, 43, 30, 43, "#f59e0b", 4)
    if valve:
        g += R(-4, 4, 8, 62, "url(#gl-steel)", "#334155", 1.8, 2) + R(-6, 60, 12, 10, "#94a3b8", "#334155", 1.8, 2)
    if lever:
        g += P("M60 70 L40 -2", "none", "#0f766e", 11) + P("M60 70 L40 -2", "none", "#5eead4", 6) + P("M40 -2 q-6 -8 2 -14", "none", "#0f766e", 7)
    return f'<g transform="translate({cx} {cy}) scale({s})">{g}</g>'


def d_lock(cx, cy, w=46, h=56, rot=0, col="#f97316", locked=True):
    """D-lock: a U-shaped shackle with a bar (and keyhole) at the bottom. (cx, cy) = centre. Drawn upright."""
    g = (f'<path d="M{-w / 2} {h / 2} L{-w / 2} {-h / 2 + 14} Q{-w / 2} {-h / 2} {-w / 2 + 14} {-h / 2} L{w / 2 - 14} {-h / 2} Q{w / 2} {-h / 2} {w / 2} {-h / 2 + 14} L{w / 2} {h / 2}" '
         f'fill="none" stroke="#1f2937" stroke-width="10" stroke-linecap="round"/>'
         f'<path d="M{-w / 2} {h / 2} L{-w / 2} {-h / 2 + 14} Q{-w / 2} {-h / 2} {-w / 2 + 14} {-h / 2} L{w / 2 - 14} {-h / 2} Q{w / 2} {-h / 2} {w / 2} {-h / 2 + 14} L{w / 2} {h / 2}" '
         f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
    g += R(-w / 2 - 8, h / 2 - 2, w + 16, 20, "#1f2937", "#0f172a", 2, 5) + circ(0, h / 2 + 8, 3.5, "#fde047", "#a16207", 1)
    return f'<g transform="translate({cx} {cy}) rotate({rot})">{g}</g>'


def post(x, y_top, y_ground, w=10):
    return R(x - w / 2, y_top, w, y_ground - y_top, "#94a3b8", "#475569", 2, w / 2) + L(x - w / 2 + 2, y_top + 4, x - w / 2 + 2, y_ground, "#e2e8f0", 1.5)


def ground(y=248, x0=0, x1=520):
    return R(x0, y, x1 - x0, 300 - y, "#e7e5e4", "none", 0) + L(x0, y, x1, y, "#78716c", 3)
