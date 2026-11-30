"""Parts-of-a-bike diagram. Run from project root: python3 -I scripts/make_bike_diagrams.py"""
import sys, math
from pathlib import Path
from xml.sax.saxutils import escape
OUT = Path(__file__).resolve().parent.parent / "images"
TEAL = "#0f6b6b"
def t(x, y, s, size=12, anchor="start", bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="sans-serif" font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'
def mark(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="10" fill="{TEAL}" stroke="#ffffff" stroke-width="1.5"/>'
            f'<text x="{x}" y="{y+4}" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="bold" fill="#ffffff">{n}</text>')
def wheel(cx, cy):
    p = [f'<circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="#334155" stroke-width="8"/>',
         f'<circle cx="{cx}" cy="{cy}" r="48" fill="none" stroke="#94a3b8" stroke-width="3"/>']
    for a in range(0, 180, 30):
        r = math.radians(a)
        p.append(f'<line x1="{cx+46*math.cos(r):.1f}" y1="{cy+46*math.sin(r):.1f}" x2="{cx-46*math.cos(r):.1f}" y2="{cy-46*math.sin(r):.1f}" stroke="#cbd5e1" stroke-width="1"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#475569"/>')
    return p
def main():
    p = [t(260, 24, "The parts of a bike used in these guides", 16, "middle")]
    p += wheel(130, 200) + wheel(390, 200)
    fr = f'stroke="{TEAL}" stroke-width="5" stroke-linecap="round" fill="none"'
    for a, b in [((130, 200), (240, 205)), ((130, 200), (215, 122)), ((240, 205), (215, 122)),
                 ((215, 124), (350, 118)), ((240, 205), (360, 134)), ((350, 114), (362, 138)), ((358, 132), (390, 200))]:
        p.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" {fr}/>')
    p += [f'<line x1="215" y1="122" x2="212" y2="98" stroke="#64748b" stroke-width="5"/>',
          '<rect x="190" y="90" width="46" height="9" rx="4" fill="#1e293b"/>',
          f'<line x1="350" y1="116" x2="345" y2="94" stroke="#64748b" stroke-width="5"/>',
          '<line x1="345" y1="94" x2="322" y2="90" stroke="#1e293b" stroke-width="6" stroke-linecap="round"/>',
          '<rect x="384" y="139" width="12" height="7" fill="#b91c1c"/>',
          '<rect x="364" y="196" width="22" height="7" rx="3" fill="#f59e0b" stroke="#b45309"/>',
          '<circle cx="130" cy="200" r="14" fill="none" stroke="#475569" stroke-width="3"/>',
          '<circle cx="240" cy="205" r="17" fill="none" stroke="#475569" stroke-width="3"/>',
          '<line x1="130" y1="186" x2="240" y2="188" stroke="#1e293b" stroke-width="3"/>',
          '<line x1="130" y1="214" x2="240" y2="222" stroke="#1e293b" stroke-width="3"/>',
          '<line x1="240" y1="205" x2="252" y2="236" stroke="#475569" stroke-width="5" stroke-linecap="round"/>',
          '<rect x="244" y="236" width="20" height="6" fill="#1e293b"/>',
          '<rect x="123" y="216" width="14" height="26" rx="4" fill="#94a3b8" stroke="#475569" stroke-width="2"/>']
    for x, y, n in [(212, 76, 1), (240, 112, 2), (318, 76, 3), (416, 128, 4), (434, 221, 5), (410, 254, 6), (372, 182, 7),
                    (185, 174, 8), (222, 232, 9), (108, 188, 10), (158, 232, 11)]:
        p.append(mark(x, y, n))
    items = ["Saddle", "Seat post (min. insert mark)", "Handlebars and brake levers", "Brake pads (squeeze the rim)",
             "Rim (metal ring of the wheel)", "Tyre", "Quick-release lever (holds the wheel)", "Chain",
             "Chainring and crank (pedals fit here)", "Sprockets (gears on the back wheel)", "Derailleur (moves the chain across)"]
    for i, s in enumerate(items):
        col, row = divmod(i, 6)
        x = 20 + col * 260; y = 312 + row * 22
        p.append(f'<circle cx="{x+9}" cy="{y-4}" r="9" fill="{TEAL}"/>')
        p.append(f'<text x="{x+9}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#ffffff">{i+1}</text>')
        p.append(t(x + 24, y, s))
    desc = ("A side view of a bike with 11 numbered parts: 1 saddle, 2 seat post with a minimum insert mark, 3 handlebars and brake levers, "
            "4 brake pads that squeeze the rim, 5 rim, 6 tyre, 7 quick-release lever that holds the wheel, 8 chain, 9 chainring and crank where the pedals fit, "
            "10 sprockets, the gears on the back wheel, 11 derailleur that moves the chain across the sprockets.")
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 448" role="img" aria-labelledby="bp-t bp-d">\n  <title id="bp-t">Parts of a bike</title>\n  <desc id="bp-d">{escape(desc)}</desc>\n  <rect width="520" height="448" fill="#ffffff"/>\n  '
         + "\n  ".join(p) + "\n</svg>\n")
    (OUT / "bike-parts.svg").write_text(s, encoding="utf-8"); print("wrote")
if __name__ == "__main__": sys.exit(main())
