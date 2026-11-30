"""Cam lock diagram. Run from project root: python3 -I scripts/make_furniture_diagrams.py"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape
OUT = Path(__file__).resolve().parent.parent / "images"
TEAL = "#0f6b6b"
def t(x, y, s, size=13, bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'
def state(cx, locked, head, col):
    gap = 0 if locked else 22
    ax, ay = cx - 60, 125
    bx = cx - 10 + gap
    p = [t(cx, 58, head, 15, True, col),
         f'<rect x="{cx-110}" y="80" width="100" height="90" fill="#e7d3b5" stroke="#7a5a3a" stroke-width="2"/>',
         f'<rect x="{bx}" y="80" width="100" height="90" fill="#e7d3b5" stroke="#7a5a3a" stroke-width="2"/>',
         f'<line x1="{bx}" y1="125" x2="{ax+10}" y2="125" stroke="#64748b" stroke-width="6" stroke-linecap="round"/>',
         f'<circle cx="{ax+10}" cy="125" r="6" fill="#64748b"/>',
         f'<circle cx="{ax}" cy="{ay}" r="22" fill="#f8fafc" stroke="#475569" stroke-width="3"/>']
    if locked:
        p.append(f'<line x1="{ax-10}" y1="{ay}" x2="{ax+14}" y2="{ay}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
        p.append(f'<polygon points="{ax+18},{ay} {ax+9},{ay-7} {ax+9},{ay+7}" fill="{col}"/>')
    else:
        p.append(f'<line x1="{ax}" y1="{ay+10}" x2="{ax}" y2="{ay-14}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
        p.append(f'<polygon points="{ax},{ay-18} {ax-7},{ay-9} {ax+7},{ay-9}" fill="{col}"/>')
    return p
def main():
    p = [t(260, 26, "How a cam lock pulls two panels together", 16, True)]
    p += state(130, False, "Loose", "#b91c1c") + state(390, True, "Locked", "#1d6f3a")
    p += [t(130, 196, "Arrow points away from the bolt", 13), t(390, 196, "Arrow points at the bolt", 13),
          t(260, 240, "Push the bolt into the cam hole, then turn the cam with a screwdriver", 13),
          t(260, 260, "until the arrow points at the bolt. Do not turn it further.", 13)]
    desc = ("Two views of a cam lock joining two wooden panels. Loose: the arrow on the round cam points away from the bolt and there is a gap between the panels. Locked: the arrow points at the bolt and the panels are pulled together. A note says to turn the cam with a screwdriver until the arrow points at the bolt, and not to turn it further.")
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 280" role="img" aria-labelledby="cl-t cl-d">\n  <title id="cl-t">How a cam lock works</title>\n  <desc id="cl-d">{escape(desc)}</desc>\n  <rect width="520" height="280" fill="#ffffff"/>\n  ' + "\n  ".join(p) + "\n</svg>\n")
    (OUT / "cam-lock-loose-locked.svg").write_text(s, encoding="utf-8"); print("wrote")
if __name__ == "__main__": sys.exit(main())
