"""Shared drawing helpers for the bike diagrams (plain SVG strings)."""
import math
from xml.sax.saxutils import escape

INK = "#334155"
GREY = "#94a3b8"
LIGHT = "#e2e8f0"
TEAL = "#0f6b6b"
RED = "#b91c1c"
GREEN = "#1d6f3a"
AMBER = "#b45309"


def T(x, y, s, size=13, anchor="middle", bold=False, fill=INK):
    w = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="sans-serif" '
            f'font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>')


def L(x1, y1, x2, y2, stroke=INK, w=3, dash=None, cap="round"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{w}" '
            f'stroke-linecap="{cap}"{d}/>')


def R(x, y, w, h, fill="#f1f5f9", stroke=INK, sw=2, rx=0):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


def C(x, y, r, fill="none", stroke=INK, sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def P(d, fill="none", stroke=INK, sw=3, cap="round"):
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round"/>')


def arrow(x1, y1, x2, y2, color=TEAL, w=4):
    ang = math.atan2(y2 - y1, x2 - x1)
    hx, hy = 10, 6
    bx, by = x2 - hx * math.cos(ang), y2 - hx * math.sin(ang)
    px, py = -math.sin(ang) * hy, math.cos(ang) * hy
    return (L(x1, y1, bx, by, color, w) +
            f'<polygon points="{x2},{y2} {bx+px},{by+py} {bx-px},{by-py}" fill="{color}"/>')


def curve_arrow(cx, cy, r, a0, a1, color=TEAL, w=4):
    """Arc from angle a0 to a1 (degrees, SVG orientation) with an arrow head at a1."""
    r0, r1 = math.radians(a0), math.radians(a1)
    x0, y0 = cx + r * math.cos(r0), cy + r * math.sin(r0)
    x1, y1 = cx + r * math.cos(r1), cy + r * math.sin(r1)
    sweep = 1 if a1 > a0 else 0
    large = 1 if abs(a1 - a0) > 180 else 0
    arc = P(f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} {sweep} {x1:.1f} {y1:.1f}", stroke=color, sw=w)
    tang = r1 + (math.pi / 2 if sweep else -math.pi / 2)
    hx, hy = 10, 6
    bx, by = x1 - hx * math.cos(tang), y1 - hx * math.sin(tang)
    px, py = -math.sin(tang) * hy, math.cos(tang) * hy
    head = f'<polygon points="{x1+4*math.cos(tang):.1f},{y1+4*math.sin(tang):.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{color}"/>'
    return arc + head


def tick(x, y, color=GREEN):
    return P(f"M{x-12} {y} L{x-3} {y+10} L{x+14} {y-12}", stroke=color, sw=5)


def cross(x, y, color=RED):
    return L(x - 10, y - 10, x + 10, y + 10, color, 5) + L(x - 10, y + 10, x + 10, y - 10, color, 5)


def doc(slug, title, desc, w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="{slug}-t {slug}-d">\n  <title id="{slug}-t">{escape(title)}</title>\n'
            f'  <desc id="{slug}-d">{escape(desc)}</desc>\n  <rect width="{w}" height="{h}" fill="#ffffff"/>\n  '
            + "\n  ".join(body) + "\n</svg>\n")


def wheel(cx, cy, r=58, spokes=True, tyre="#334155", rim=GREY):
    p = [C(cx, cy, r, stroke=tyre, sw=max(r * 0.14, 3)), C(cx, cy, r * 0.83, stroke=rim, sw=max(r * 0.05, 1.5))]
    if spokes:
        for a in range(0, 180, 30):
            q = math.radians(a)
            p.append(L(cx + r * 0.8 * math.cos(q), cy + r * 0.8 * math.sin(q),
                       cx - r * 0.8 * math.cos(q), cy - r * 0.8 * math.sin(q), "#cbd5e1", 1))
    p.append(C(cx, cy, max(r * 0.09, 2), fill="#475569", stroke="#475569", sw=1))
    return p


def bike(ox, oy, s=1.0, rot=0, mirror=False, post=True):
    """Side view. Local origin = rear axle; front axle at (260, 0). Wheel radius 58."""
    tr = f"translate({ox} {oy})"
    if mirror:
        tr += " scale(-1 1)"
    if rot:
        tr += f" rotate({rot})"
    tr += f" scale({s})"
    fr = f'stroke="{TEAL}" stroke-width="5" stroke-linecap="round" fill="none"'
    g = [f'<g transform="{tr}">']
    g += wheel(0, 0) + wheel(260, 0)
    for a, b in [((0, 0), (110, 5)), ((0, 0), (85, -78)), ((110, 5), (85, -78)), ((85, -76), (220, -82)),
                 ((110, 5), (230, -66)), ((220, -86), (232, -62)), ((228, -68), (260, 0))]:
        g.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" {fr}/>')
    g += [L(85, -78, 82, -102, "#64748b", 5), R(60, -111, 46, 9, "#1e293b", "#1e293b", 1, 4),
          L(220, -84, 215, -106, "#64748b", 5), L(215, -106, 192, -110, "#1e293b", 6),
          R(254, -62, 12, 7, RED, RED, 1),
          C(0, 0, 14, stroke="#475569", sw=3), C(110, 5, 17, stroke="#475569", sw=3),
          L(0, -14, 110, -12, "#1e293b", 3), L(0, 14, 110, 22, "#1e293b", 3),
          L(110, 5, 122, 36, "#475569", 5), R(114, 36, 20, 6, "#1e293b", "#1e293b", 1),
          R(-7, 16, 14, 26, GREY, "#475569", 2, 4)]
    g.append("</g>")
    return g


def cassette(cx, top, n=5, highlight=None, w0=24, step=9, h=14):
    """Rear sprockets seen from behind: smallest at the top. highlight = index (0 = smallest)."""
    p = []
    for i in range(n):
        w = w0 + i * step
        y = top + i * (h + 2)
        fill = "#fde68a" if i == highlight else "#e2e8f0"
        p.append(R(cx - w, y, 2 * w, h, fill, INK, 2, 4))
    return p


def person(pts, head, color=INK, w=9):
    """pts: dict with foot, knee, hip, shoulder, hand. head: (x, y)."""
    p = [P(f"M{pts['foot'][0]} {pts['foot'][1]} L{pts['knee'][0]} {pts['knee'][1]} L{pts['hip'][0]} {pts['hip'][1]}", stroke=color, sw=w),
         P(f"M{pts['hip'][0]} {pts['hip'][1]} L{pts['shoulder'][0]} {pts['shoulder'][1]}", stroke=color, sw=w),
         P(f"M{pts['shoulder'][0]} {pts['shoulder'][1]} L{pts['hand'][0]} {pts['hand'][1]}", stroke=color, sw=w - 2),
         C(head[0], head[1], 13, fill="#f1f5f9", stroke=color, sw=3),
         L(pts['foot'][0], pts['foot'][1], pts['foot'][0] + 20, pts['foot'][1], color, w)]
    return p
