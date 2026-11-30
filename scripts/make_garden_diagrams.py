"""Seedling stages diagram. Run from project root: python3 -I scripts/make_garden_diagrams.py"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape
OUT = Path(__file__).resolve().parent.parent / "images"
def t(x, y, s, size=13, bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'
def soil(cx):
    return [f'<rect x="{cx-70}" y="215" width="140" height="32" rx="4" fill="#a16f4a"/>']
def seedleaves(cx, top):
    return [f'<ellipse cx="{cx-24}" cy="{top}" rx="24" ry="9" fill="#86c27a" stroke="#2f6b2f" stroke-width="2" transform="rotate(-12 {cx-24} {top})"/>',
            f'<ellipse cx="{cx+24}" cy="{top}" rx="24" ry="9" fill="#86c27a" stroke="#2f6b2f" stroke-width="2" transform="rotate(12 {cx+24} {top})"/>']
def trueleaf(cx, y, side):
    d = -1 if side == "l" else 1
    pts = f"{cx},{y} {cx+d*14},{y-26} {cx+d*30},{y-14} {cx+d*40},{y-34} {cx+d*50},{y-8} {cx+d*30},{y+8}"
    return f'<polygon points="{pts}" fill="#4caf50" stroke="#1b5e20" stroke-width="2" stroke-linejoin="round"/>'
def main():
    p = [t(260, 26, "When is a seedling ready to move?", 16)]
    # stage 1
    cx = 130
    p += soil(cx) + [f'<line x1="{cx}" y1="215" x2="{cx}" y2="150" stroke="#2f6b2f" stroke-width="5" stroke-linecap="round"/>'] + seedleaves(cx, 148)
    p += [t(cx, 70, "Too early", 15, True, "#b91c1c"), t(cx, 92, "Only the first pair of", 13), t(cx, 110, "rounded seed leaves", 13)]
    # stage 2
    cx = 390
    p += soil(cx) + [f'<line x1="{cx}" y1="215" x2="{cx}" y2="130" stroke="#2f6b2f" stroke-width="5" stroke-linecap="round"/>'] + seedleaves(cx, 188)
    p += [trueleaf(cx, 140, "l"), trueleaf(cx, 140, "r")]
    p += [t(cx, 52, "Ready", 15, True, "#1d6f3a"), t(cx, 72, "True leaves have appeared above", 13), t(cx, 90, "(shaped like the adult plant)", 13)]
    p += [t(cx - 86, 200, "seed leaves", 12, fill="#2f6b2f"), t(cx + 82, 130, "true leaves", 12, fill="#1b5e20")]
    p += [t(260, 275, "Hold a seedling by a leaf, never by the stem.", 13, True)]
    desc = ("Two seedlings in soil. Left, too early: only the first pair of rounded seed leaves. Right, ready to move: true leaves with jagged edges have appeared above the seed leaves. A note says to hold a seedling by a leaf, never by the stem.")
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 292" role="img" aria-labelledby="sl-t sl-d">\n  <title id="sl-t">Seed leaves and true leaves</title>\n  <desc id="sl-d">{escape(desc)}</desc>\n  <rect width="520" height="292" fill="#ffffff"/>\n  ' + "\n  ".join(p) + "\n</svg>\n")
    (OUT / "seedling-true-leaves.svg").write_text(s, encoding="utf-8"); print("wrote")
if __name__ == "__main__": sys.exit(main())
