"""Simmer vs boil diagram. Run from project root: python3 -I scripts/make_cooking_diagrams.py"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape
OUT = Path(__file__).resolve().parent.parent / "images"
def t(x, y, s, size=13, bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'
def pot(cx, bubbles, col, head, l1, l2, flame):
    p = [f'<rect x="{cx-58}" y="70" width="116" height="84" rx="6" fill="#e6f2f2" stroke="#475569" stroke-width="3"/>',
         f'<rect x="{cx-58}" y="88" width="116" height="66" fill="#bfe3ee" opacity="0.7"/>',
         f'<line x1="{cx-58}" y1="88" x2="{cx+58}" y2="88" stroke="#1d6fa5" stroke-width="2"/>']
    for bx, by, r in bubbles:
        p.append(f'<circle cx="{cx+bx}" cy="{by}" r="{r}" fill="#ffffff" stroke="#1d6fa5" stroke-width="2"/>')
    for i in range(flame):
        x = cx - 40 + i * (80 / max(flame - 1, 1))
        p.append(f'<path d="M{x-6} 176 Q{x} 156 {x+6} 176 Z" fill="#f59e0b" stroke="#b45309" stroke-width="1.5"/>')
    p += [t(cx, 52, head, 15, True, col), t(cx, 206, l1, 13), t(cx, 225, l2, 13)]
    return p
def main():
    p = [t(260, 24, "How hot is the water? Look at the bubbles", 16)]
    p += pot(90, [(-20, 100, 4), (20, 112, 4)], "#1d6fa5", "Simmer", "A few small bubbles", "rise now and then", 2)
    p += pot(260, [(-30, 98, 6), (0, 112, 6), (28, 100, 6), (-10, 80, 5)], "#a16207", "Gentle boil", "Steady bubbles break", "the surface", 3)
    p += pot(430, [(-38, 98, 8), (-14, 80, 9), (14, 110, 8), (38, 82, 9), (0, 96, 8), (-30, 120, 7), (30, 124, 7)], "#b91c1c", "Rolling boil", "Big bubbles, and they", "keep going when stirred", 5)
    p += [t(260, 262, "Turn the heat down until you see the bubbles you want.", 13)]
    desc = "Three pans of water. Simmer: a few small bubbles rise now and then, low flame. Gentle boil: steady bubbles break the surface, medium flame. Rolling boil: big bubbles that keep going when stirred, high flame. A note says to turn the heat down until you see the bubbles you want."
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 280" role="img" aria-labelledby="sb-t sb-d">\n  <title id="sb-t">Simmer, gentle boil and rolling boil</title>\n  <desc id="sb-d">{escape(desc)}</desc>\n  <rect width="520" height="280" fill="#ffffff"/>\n  ' + "\n  ".join(p) + "\n</svg>\n")
    (OUT / "simmer-vs-boil.svg").write_text(s, encoding="utf-8"); print("wrote")
if __name__ == "__main__": sys.exit(main())
