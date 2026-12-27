"""Small drawings shared by the IGCSE ICT Unit 7 (Systems Life Cycle) picture scripts (our own artwork, no brand names or logos).
Windows, message boxes, tables and form parts, plus the systems life cycle and changeover arrows. This file writes nothing itself."""
from unit_5_drawings import *

BLUE_D, PALE, GREY, LINE = "#1d4ed8", "#eff6ff", "#e5e7eb", "#94a3b8"
OLD, NEW = "#d6c8a0", "#93c5fd"

# ---------- Screen parts ----------
def window(x, y, w, h, title, col="#1d4ed8", size=34):   # a program window with a title bar
    return (R(x, y, w, h, "#ffffff", 10, INK, 4) + R(x, y, w, 58, col, 10, INK, 4) + T(x + 18, y + 41, title, size, "#ffffff", True)
            + R(x + w - 52, y + 11, 38, 36, "#dc2626", 5, "#ffffff", 2) + P(f"M{x + w - 41} {y + 21} l16 16 m0 -16 l-16 16", s="#ffffff", sw=4))
def warning(x, y, s=1): return G(x, y, s, P("M0 -46 L52 42 H-52 Z", "#fbbf24", INK, 5) + P("M0 -16 V12", s=INK, sw=11) + C(0, 28, 6.5, INK, "none", 0))
def error(x, y, s=1): return G(x, y, s, C(0, 0, 46, "#dc2626", INK, 5) + P("M-18 -18 L18 18 M18 -18 L-18 18", s="#ffffff", sw=13))
def message(title, lines, buttons=("OK",), icon=warning, size=38, title_col="#1d4ed8"):   # a whole 800 x 600 picture of a message box
    b = B(0, 0, 800, 600, "#dbeafe") + window(40, 80, 720, 440, title, title_col) + icon(130, 252, 1.1)
    b += "".join(T(214, 238 + i*size*1.3 - (len(lines) - 2)*size*.4, t, size, INK, i == 0) for i, t in enumerate(lines))
    w, gap = 190, 40; x = 400 - (len(buttons)*w + (len(buttons) - 1)*gap)/2
    return b + "".join(button(x + i*(w + gap), 406, w, 70, t, "#1d5f8a" if i == 0 else "#64748b", 36) for i, t in enumerate(buttons))
def table(x, y, widths, rows, rh=56, size=30, head="#bfdbfe", marked=()):   # rows[0] is the heading row
    out, cy = "", y
    for r, row in enumerate(rows):
        cx = x
        for c, (w, t) in enumerate(zip(widths, row)):
            out += R(cx, cy, w, rh, head if r == 0 else ("#fef08a" if (r, c) in marked else "#ffffff"), 0, LINE, 2) + T(cx + 12, cy + rh/2 + size*.36, t, size, INK, r == 0)
            cx += w
        cy += rh
    return out + R(x, y, sum(widths), rh*len(rows), "none", 0, INK, 4)
def box(x, y, w, h, text="", size=32, fill="#ffffff"): return R(x, y, w, h, fill, 6, "#64748b", 3) + T(x + 14, y + h/2 + size*.36, text, size)
def drop(x, y, w, h, text="", size=32): return box(x, y, w, h, text, size) + R(x + w - h, y, h, h, GREY, 6, "#64748b", 3) + P(f"M{x + w - h*.72} {y + h*.4} H{x + w - h*.28} L{x + w - h/2} {y + h*.68} Z", INK, "none", 0)
def check(x, y, on=False, s=40): return R(x, y, s, s, "#ffffff", 5, INK, 4) + (P(f"M{x + s*.18} {y + s*.52} L{x + s*.42} {y + s*.76} L{x + s*.84} {y + s*.22}", s=OK, sw=8) if on else "")
def radio(x, y, on=False, r=20): return C(x, y, r, "#ffffff", INK, 4) + (C(x, y, r*.5, BLUE_D, "none", 0) if on else "")
def text_lines(x, y, w, n, gap=22, col=LINE, sw=7): return "".join(P(f"M{x} {y + i*gap} H{x + w*(1, .82, .93, .7)[i % 4]:.0f}", s=col, sw=sw) for i in range(n))
def code_window(lines, title="Program code", size=30, gap=44):   # lines: (indent, text, colour)
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 30, 760, 540, title, "#334155") + B(24, 90, 752, 476, "#0f172a")
    return b + "".join(f'<text x="{46 + i*30}" y="{140 + n*gap}" font-family="DejaVu Sans Mono, Consolas, monospace" font-size="{size}" fill="{c}">{t}</text>' for n, (i, t, c) in enumerate(lines))

# ---------- The systems life cycle ----------
STAGES = (("Analysis",), ("Design",), ("Development", "and testing"), ("Implementation",), ("Documentation",), ("Evaluation",))
HUES = ("#1d4ed8", "#7c3aed", "#be185d", "#b45309", "#047857", "#0e7490")
def life_cycle():   # 1000 x 800: the six numbered stages in a ring, with an arrow from each to the next
    cx, cy, rx, ry = 500, 410, 350, 328
    at_ = lambda a, k=1: (cx + rx*k*sin(a), cy - ry*k*cos(a))
    b = B(0, 0, 1000, 800, "#ffffff")
    boxes = [at_(i*pi/3) for i in range(6)]
    def clear(q):   # more than a small gap away from every box and its number
        return all(not (x - 160 < q[0] < x + 140 and y - 90 < q[1] < y + 62) for x, y in boxes)
    for i in range(6):   # the part of the ring between two boxes, ending in an arrowhead
        p = [q for q in (at_((i + k/300)*pi/3) for k in range(301)) if clear(q)]
        (x0, y0), (x1, y1) = p[-12], p[-1]; d = ((x1 - x0)**2 + (y1 - y0)**2)**.5; ux, uy = (x1 - x0)/d, (y1 - y0)/d
        body = [q for q in p if ((q[0] - x1)**2 + (q[1] - y1)**2)**.5 > 22]
        b += P("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in body), s="#475569", sw=12) + P(f"M{x1:.1f} {y1:.1f} L{x1 - ux*30 - uy*20:.1f} {y1 - uy*30 + ux*20:.1f} L{x1 - ux*30 + uy*20:.1f} {y1 - uy*30 - ux*20:.1f} Z", "#475569", "#475569", 3)
    for i, (t, col) in enumerate(zip(STAGES, HUES)):
        x, y = at_(i*pi/3); w, h = 256, 100
        b += R(x - w/2, y - h/2, w, h, col, 18, INK, 4) + "".join(mid(x, y + 12 + (k - (len(t) - 1)/2)*39, s, 33, "#ffffff", True) for k, s in enumerate(t))
        b += C(x - w/2 + 6, y - h/2 + 2, 28, "#ffffff", col, 6) + mid(x - w/2 + 6, y - h/2 + 15, str(i + 1), 36, INK, True)
    return b
