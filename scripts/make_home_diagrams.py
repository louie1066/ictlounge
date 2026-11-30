"""Isolation valve diagram. Run from project root: python3 -I scripts/make_home_diagrams.py"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape
OUT = Path(__file__).resolve().parent.parent / "images"
TEAL = "#0f6b6b"
def t(x, y, s, size=13, bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'
def valve(cx, state):
    col = "#1d6fa5" if state == "open" else "#b91c1c"
    p = [f'<rect x="{cx-100}" y="120" width="200" height="26" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>',
         f'<rect x="{cx-26}" y="96" width="52" height="74" rx="6" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>',
         f'<circle cx="{cx}" cy="133" r="16" fill="#f8fafc" stroke="#475569" stroke-width="2"/>']
    if state == "open":
        p.append(f'<line x1="{cx-12}" y1="133" x2="{cx+12}" y2="133" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
    else:
        p.append(f'<line x1="{cx}" y1="121" x2="{cx}" y2="145" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
    return p
def main():
    p = [t(260, 28, "Turning off the water at an isolation valve", 16),
         t(130, 62, "ON (open)", 15, True, "#1d6fa5"), t(390, 62, "OFF (closed)", 15, True, "#b91c1c")]
    p += valve(130, "open") + valve(390, "closed")
    p += [t(130, 205, "Slot runs along the pipe", 13), t(390, 205, "Slot runs across the pipe", 13),
          t(130, 90, "water flows", 12, fill="#1d6fa5"), t(390, 90, "water stopped", 12, fill="#b91c1c"),
          t(260, 250, "Use a flat screwdriver and turn a quarter turn (90 degrees).", 13),
          t(260, 272, "Then flush or run the tap to check the water has really stopped.", 13)]
    body = "\n  ".join(p)
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 292" role="img" aria-labelledby="iso-t iso-d">\n'
         f'  <title id="iso-t">Isolation valve open and closed</title>\n'
         f'  <desc id="iso-d">Two pipes with a small valve on each. On the left the screwdriver slot runs along the pipe, so the water is on. On the right the slot runs across the pipe, so the water is off. A note says to turn a quarter turn with a flat screwdriver.</desc>\n'
         f'  <rect width="520" height="292" fill="#ffffff"/>\n  {body}\n</svg>\n')
    (OUT / "isolation-valve-on-off.svg").write_text(s, encoding="utf-8"); print("wrote")
if __name__ == "__main__": sys.exit(main())
