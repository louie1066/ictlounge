"""Furniture drawing helpers for the v118 upgrade scripts (table, chair, tools)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *

WOOD, WOOD2, WOODS = "#d9a566", "#c58f4a", "#7c4a14"


def wood(x, y, w, h, rx=2, grain=True, fill=None):
    o = R(x, y, w, h, fill or "url(#gl-wood)", WOODS, 2.2, rx)
    if grain:
        step = 11 if h >= w else 9
        if h >= w:
            for gx in range(int(x + 8), int(x + w - 4), 11):
                o += L(gx, y + 4, gx, y + h - 4, "#a8702f", 1, op=None) if False else f'<line x1="{gx}" y1="{y+4}" x2="{gx}" y2="{y+h-4}" stroke="#a8702f" stroke-width="1" opacity=".45"/>'
        else:
            for gy in range(int(y + 7), int(y + h - 3), 9):
                o += f'<line x1="{x+4}" y1="{gy}" x2="{x+w-4}" y2="{gy}" stroke="#a8702f" stroke-width="1" opacity=".45"/>'
    return o


def leg_joint(cx, cy, dowel=True, glue=False, apart=0, glued_dowel_only=False):
    """Cross-section: table top slab (cx-130..cx+130, cy-34..cy) with a leg below (cx-34..cx+34). apart moves the leg down."""
    o = wood(cx - 130, cy - 34, 260, 34, 3)
    o += wood(cx - 34, cy + apart, 68, 120, 3)
    if dowel:
        o += R(cx - 9, cy - 22, 18, 22, "#f1d9b0", "#7c4a14", 2, 2)  # dowel end in table top
        o += R(cx - 9, cy + apart, 18, 22, "#f1d9b0", "#7c4a14", 2, 2) if apart else R(cx - 9, cy, 18, 22, "#f1d9b0", "#7c4a14", 2, 2)
    if glue:
        o += R(cx - 34, cy - 3, 68, 6, "#fde68a", "#ca8a04", 1.5, 3)
    return o


def glue_bottle(x, y, k=1.0):
    return (P(f"M{x} {y} L{x + 44*k} {y} L{x + 50*k} {y + 70*k} L{x - 6*k} {y + 70*k}Z", "#fefce8", "#a16207", 2.5)
            + R(x + 8 * k, y + 20 * k, 28 * k, 26 * k, "#f59e0b", "#a16207", 1.5, 3) + P(f"M{x + 12*k} {y} L{x + 22*k} {y - 22*k} L{x + 32*k} {y}Z", "#fef3c7", "#a16207", 2.5)
            + T(x + 22 * k, y + 38 * k, "GLUE", 9 * k + 2, "middle", True, "#7c2d12"))


def clamp(x, y, w, h):
    """A G-clamp seen from the front, closing round a block of size w x h at (x,y)."""
    o = P(f"M{x - 14} {y - 20} L{x + w + 18} {y - 20} L{x + w + 18} {y + h + 20} L{x - 14} {y + h + 20} L{x - 14} {y + h + 8} L{x + w + 6} {y + h + 8} L{x + w + 6} {y - 8} L{x - 14} {y - 8}Z", "#64748b", "#1e293b", 2)
    o += R(x - 12, y + h + 6, 28, 8, "#94a3b8", "#334155", 1.5, 2)  # fixed jaw pad
    o += L(x + w / 2, y + h + 14, x + w / 2, y + h + 44, "#334155", 6) + R(x + w / 2 - 18, y + h + 44, 36, 8, "#ef4444", "#7f1d1d", 1.5, 3)
    return o


def pencil(x, y, rot=0):
    g = R(x, y, 12, 54, "#fbbf24", "#92400e", 1.5, 2) + P(f"M{x} {y + 54} L{x + 12} {y + 54} L{x + 6} {y + 70}Z", "#fde68a", "#92400e", 1.5) + R(x, y, 12, 8, "#f87171", "#7f1d1d", 1.5, 2)
    return f'<g transform="rotate({rot} {x + 6} {y + 70})">{g}</g>' if rot else g


def screwdriver(x, y, rot=0, ln=70):
    g = R(x - 5, y, 10, ln, "#94a3b8", "#475569", 1.5, 2) + R(x - 10, y + ln - 2, 20, 40, "#ef4444", "#7f1d1d", 2, 7)
    return f'<g transform="rotate({rot} {x} {y})">{g}</g>' if rot else g


def blanket(x, y, w, h=14):
    return R(x, y, w, h, "#fca5a5", "#b91c1c", 2, 6) + "".join(L(x + 14 + i * 22, y + 3, x + 14 + i * 22, y + h - 3, "#fecaca", 3) for i in range(int((w - 20) // 22)))


def table_side(cx, by, w=260, h=130, wobble=0):
    o = wood(cx - w / 2, by - h, w, 22, 3)
    for lx in (cx - w / 2 + 18, cx + w / 2 - 18 - 20):
        o += wood(lx, by - h + 22, 20, h - 22, 2)
    return o


def chair_side(cx, by, k=1.0):
    """Side-on kitchen chair: seat, back, legs and a rung. Origin is the floor under the chair centre."""
    o = ""
    sx, sw = cx - 62 * k, 124 * k
    # back legs / back posts
    o += wood(cx + 50 * k, by - 190 * k, 14 * k, 190 * k, 2) + wood(cx - 62 * k, by - 90 * k, 14 * k, 90 * k, 2)
    o += wood(sx, by - 96 * k, sw, 14 * k, 3)
    o += wood(cx + 38 * k, by - 176 * k, 26 * k, 12 * k, 2) + wood(cx + 38 * k, by - 150 * k, 26 * k, 12 * k, 2)
    o += wood(cx - 62 * k, by - 44 * k, 112 * k, 8 * k, 2, grain=False)
    return o


def felt(x, y, r=16):
    return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.4:.0f}" fill="#9ca3af" stroke="#4b5563" stroke-width="2"/>'


def ring(x, y, r=26, col=RED):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="5 4"/>'
