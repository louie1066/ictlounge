"""Draw three explanatory diagrams for the cleaning guides.

Run from the project root:  python3 -I scripts/make_cleaning_diagrams.py
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "images"
TEAL = "#0f6b6b"
F = 'font-family="sans-serif"'
MARKER = ('<defs><marker id="arrow" markerWidth="18" markerHeight="18" refX="14" refY="9" orient="auto" '
          'markerUnits="userSpaceOnUse"><path d="M2 2 L15 9 L2 16" fill="none" stroke="#0f6b6b" '
          'stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>')


def t(x, y, s, size=13, anchor="middle", bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {F} font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'


def svg(slug, title, desc, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 {height}" role="img" '
            f'aria-labelledby="{slug}-t {slug}-d">\n  <title id="{slug}-t">{escape(title)}</title>\n'
            f'  <desc id="{slug}-d">{escape(desc)}</desc>\n  {MARKER}\n'
            f'  <rect width="520" height="{height}" fill="#ffffff"/>\n  {body}\n</svg>\n')


def water_drop_test():
    p = [t(260, 32, "Water-drop test on a hidden patch of floor", 16)]
    # sealed floor: bead sits on top
    p.append('<rect x="40" y="170" width="190" height="44" fill="#c9a27a" stroke="#7a5a3a" stroke-width="3"/>')
    p.append('<path d="M111 170 A24 26 0 0 1 159 170 Z" fill="#9ad1f5" stroke="#1d6fa5" stroke-width="3"/>')
    p.append(t(135, 90, "Sealed floor", 15, bold=True))
    p.append(t(135, 112, "The drop stays as a bead", 13))
    p.append(t(135, 242, "Safe to damp mop", 14, bold=True, fill="#065f46"))
    p.append(t(135, 262, "with a wood floor cleaner", 12))
    # oiled floor: puddle flattens and wood darkens
    p.append('<rect x="290" y="170" width="190" height="44" fill="#c9a27a" stroke="#7a5a3a" stroke-width="3"/>')
    p.append('<ellipse cx="385" cy="196" rx="38" ry="14" fill="#8a6240" opacity="0.75"/>')
    p.append('<path d="M355 170 Q385 160 415 170" fill="none" stroke="#1d6fa5" stroke-width="3"/>')
    p.append(t(385, 90, "Oiled or waxed floor", 15, bold=True))
    p.append(t(385, 112, "The drop soaks in and darkens the wood", 13))
    p.append(t(385, 242, "Do not use a wet mop", 14, bold=True, fill="#b91c1c"))
    p.append(t(385, 262, "use a cleaner made for oiled wood", 12))
    return svg("clean-hard-wood-floors-step3", "Water-drop test for a wood floor",
               "Two floorboards seen from the side. On the left a sealed floor where a drop of water stays as a bead on top, so a damp mop is safe. On the right an oiled or waxed floor where the drop soaks in and the wood darkens, so do not use a wet mop.",
               284, "\n  ".join(p))


def tape_wrap():
    p = [t(260, 32, "Wind the tape the way the head will tighten", 16)]
    # side view of the threaded end of the shower arm
    p.append('<rect x="40" y="110" width="190" height="70" rx="6" fill="#e5e7eb" stroke="#374151" stroke-width="3"/>')
    for x in range(60, 220, 16):
        p.append(f'<line x1="{x}" y1="110" x2="{x + 10}" y2="180" stroke="#9ca3af" stroke-width="2"/>')
    for x in (70, 96, 122, 148):
        p.append(f'<polygon points="{x},106 {x + 18},106 {x + 30},184 {x + 12},184" fill="#ffffff" fill-opacity="0.9" stroke="{TEAL}" stroke-width="2.5"/>')
    p.append(t(135, 214, "Thin white tape,", 13))
    p.append(t(135, 232, "3 or 4 turns round the thread", 13))
    # end-on view with a clockwise arrow
    p.append('<circle cx="385" cy="145" r="46" fill="#e5e7eb" stroke="#374151" stroke-width="3"/>')
    p.append('<circle cx="385" cy="145" r="24" fill="#ffffff" stroke="#9ca3af" stroke-width="2"/>')
    p.append(f'<path d="M385 75 A70 70 0 0 1 455 145" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" marker-end="url(#arrow)"/>')
    p.append(t(385, 232, "Looking at the end of the pipe,", 13))
    p.append(t(385, 250, "wind the tape clockwise", 13, bold=True))
    return svg("remove-limescale-shower-head-step7", "How to wind plumber's tape",
               "On the left the threaded end of a shower arm with thin white tape wound round it three or four times. On the right the end of the pipe seen head on, with an arrow showing the tape is wound clockwise.",
               270, "\n  ".join(p))


def diamond(cx, cy, icon):
    return (f'<polygon points="{cx},{cy - 46} {cx + 46},{cy} {cx},{cy + 46} {cx - 46},{cy}" fill="#ffffff" stroke="#dc2626" stroke-width="6"/>' + icon)


def hazard_symbols():
    p = [t(260, 32, "Hazard symbols on cleaning product labels", 16)]
    y = 110
    flame = (f'<path d="M80 {y + 22} C64 {y + 14} 66 {y - 2} 78 {y - 18} C78 {y - 6} 86 {y - 6} 88 {y - 12} '
             f'C98 {y - 2} 98 {y + 16} 80 {y + 22} Z" fill="#111827"/>'
             f'<path d="M80 {y + 20} C73 {y + 16} 74 {y + 8} 80 {y + 2} C86 {y + 8} 87 {y + 16} 80 {y + 20} Z" fill="#ffffff"/>')
    corr = (f'<line x1="182" y1="{y - 22}" x2="196" y2="{y - 8}" stroke="#111827" stroke-width="9" stroke-linecap="round"/>'
            f'<line x1="218" y1="{y - 22}" x2="204" y2="{y - 8}" stroke="#111827" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="198" cy="{y + 2}" r="3.5" fill="#111827"/><circle cx="202" cy="{y + 12}" r="3.5" fill="#111827"/>'
            f'<polygon points="178,{y + 20} 222,{y + 20} 222,{y + 30} 178,{y + 30}" fill="#111827"/>'
            f'<polygon points="193,{y + 20} 207,{y + 20} 200,{y + 27}" fill="#ffffff"/>')
    excl = (f'<rect x="316" y="{y - 22}" width="8" height="28" rx="3" fill="#111827"/><circle cx="320" cy="{y + 16}" r="5" fill="#111827"/>')
    skull = (f'<circle cx="440" cy="{y - 6}" r="13" fill="#111827"/><circle cx="435" cy="{y - 8}" r="3.5" fill="#fff"/><circle cx="445" cy="{y - 8}" r="3.5" fill="#fff"/>'
             f'<line x1="424" y1="{y + 14}" x2="456" y2="{y + 26}" stroke="#111827" stroke-width="5" stroke-linecap="round"/>'
             f'<line x1="456" y1="{y + 14}" x2="424" y2="{y + 26}" stroke="#111827" stroke-width="5" stroke-linecap="round"/>')
    p += [diamond(80, y, flame), diamond(200, y, corr), diamond(320, y, excl), diamond(440, y, skull)]
    labels = [(80, "Flammable", "catches fire easily"), (200, "Corrosive", "burns skin and eyes"),
              (320, "Harmful or irritant", "irritates skin or eyes"), (440, "Toxic", "poisonous if swallowed")]
    for x, a, b in labels:
        p.append(t(x, 190, a, 13, bold=True))
        p.append(t(x, 208, b, 11))
    p.append(t(260, 250, "Symbols can look a little different in your country.", 13))
    p.append(t(260, 268, "Always read the words on the label too.", 13))
    return svg("store-and-mix-cleaning-products-safely-step1", "Common hazard symbols on labels",
               "Four red-bordered diamond warning signs: a flame for flammable, two test tubes dripping for corrosive, an exclamation mark for harmful or irritant, and a skull and crossbones for toxic.",
               286, "\n  ".join(p))


def main():
    for name, fn in [("clean-hard-wood-floors-step3.svg", water_drop_test),
                     ("remove-limescale-shower-head-step7.svg", tape_wrap),
                     ("store-and-mix-cleaning-products-safely-step1.svg", hazard_symbols)]:
        (OUT / name).write_text(fn(), encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    sys.exit(main())
