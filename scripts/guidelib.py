"""Shared helpers for the guide-upgrade diagram scripts (v117 onwards). 520 x 300 SVGs, house style from kitchenlib.

Usage in a script:  from guidelib import *;  W = writer("my-guide-id");  results[3] = W(3, "Title", "Alt text", [body...])
Captions: keep text at 13 units or more (14 for labels) so it stays readable when the picture is small.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
SCRIPTS = Path(__file__).resolve().parent

XDEFS = ('<defs>'
         '<linearGradient id="gl-steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f5f9"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
         '<linearGradient id="gl-brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d365"/><stop offset="1" stop-color="#c98b1a"/></linearGradient>'
         '<linearGradient id="gl-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8fafc"/><stop offset="1" stop-color="#e2e8f0"/></linearGradient>'
         '<linearGradient id="gl-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9a566"/><stop offset="1" stop-color="#a8702f"/></linearGradient>'
         '<linearGradient id="gl-door" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e7c38f"/><stop offset="1" stop-color="#c99a5b"/></linearGradient>'
         '<linearGradient id="gl-tile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0f2fe"/><stop offset="1" stop-color="#bae6fd"/></linearGradient>'
         '<linearGradient id="gl-bath" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dbe4ee"/></linearGradient>'
         '</defs>')


def lab(px, py, tx, ty, lines, anchor="middle", color=INK, size=14, below=False):
    """Dot at (px, py), leader line to a label whose first baseline is at (tx, ty)."""
    if isinstance(lines, str):
        lines = [lines]
    ends = ty - size - 2 if below else ty + 7 + (len(lines) - 1) * (size + 3)
    lx = tx
    if anchor == "start":
        lx, ends = tx - 6, ty - 4
    elif anchor == "end":
        lx, ends = tx + 6, ty - 4
    out = (f'<circle cx="{px}" cy="{py}" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>' + L(px, py, lx, ends, "#64748b", 1.5))
    for i, t in enumerate(lines):
        out += T(tx, ty + i * (size + 3), t, size, anchor, i == 0, color)
    return out


def badge(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{TEAL}"/>' + T(x, y + 5, str(n), 13, "middle", True, "#ffffff")


def poly(pts, fill, stroke="#475569", sw=2, op=1):
    return P("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z", fill, stroke, sw, op)


def dashed(x1, y1, x2, y2, col="#64748b", w=1.8):
    return L(x1, y1, x2, y2, col, w, "6 5")


def dim(x1, y1, x2, y2, col=TEAL, w=2.5):
    """A double-headed dimension arrow."""
    return arrow(x1, y1, x2, y2, col, w) + arrow(x2, y2, x1, y1, col, w)


def hdim(x1, x2, y, col=TEAL):
    return dim(x1, y, x2, y, col)


def vdim(x, y1, y2, col=TEAL):
    return dim(x, y1, x, y2, col)


def writer(slug):
    def write(n, title, desc, body):
        name = slug if n == 0 else f"{slug}-step{n}"
        num = None if n == 0 else int("".join(c for c in str(n) if c.isdigit()))
        (OUT / f"{name}.svg").write_text(scene(name, title, desc, [XDEFS] + body, num), encoding="utf-8")
        return name + ".svg", desc
    return write


def save_alts(filename, results):
    (SCRIPTS / filename).write_text(json.dumps({str(k): list(v) for k, v in results.items()}, indent=1, ensure_ascii=False), encoding="utf-8")
    print("wrote", sorted(map(str, results)))
