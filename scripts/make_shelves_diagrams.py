"""Assemble-flat-pack-shelves diagrams (v118). Writes images/assemble-flat-pack-shelves*.svg and scripts/shelves_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from furnlib import *

W = writer("assemble-flat-pack-shelves")
res = {}
PAN = "#f1e4cc"


def panel(x, y, w, h, n=None, fill=PAN):
    o = R(x, y, w, h, fill, "#a8702f", 2.2, 2)
    if n is not None:
        o += f'<circle cx="{x + w / 2}" cy="{y + h / 2}" r="11" fill="{TEAL}"/>' + T(x + w / 2, y + h / 2 + 5, str(n), 13, "middle", True, "#fff")
    return o


def bowl(x, y, label, items):
    o = P(f"M{x} {y} L{x + 90} {y} Q{x + 86} {y + 34} {x + 45} {y + 34} Q{x + 4} {y + 34} {x} {y}Z", "#e2e8f0", "#475569", 2)
    o += items
    o += T(x + 45, y + 54, label, 13, "middle", True, INK)
    return o


# 1 clear space and blanket
b = [R(30, 230, 460, 34, "#e7e5e4", "#a8a29e", 2, 6), blanket(60, 200, 400, 20),
     panel(90, 130, 250, 60), panel(110, 80, 60, 40), panel(180, 80, 60, 40), panel(250, 80, 60, 40),
     T(400, 150, "Blanket or", 14, "middle", True, TEAL), T(400, 168, "cardboard", 14, "middle", True, TEAL),
     T(260, 286, "Clear floor space and protect the parts and the floor", 14, "middle", True, INK)]
res[1] = W(1, "Clear a space", "Flat-pack panels lying on a blanket on a clear floor, to protect both the parts and the floor.", b)

# 2 sort the parts
b = [panel(30, 70, 180, 40, 1), panel(30, 120, 180, 40, 2), panel(30, 170, 100, 40, 3), panel(140, 170, 70, 40, 4),
     bowl(250, 90, "Screws", "".join(f'<circle cx="{262 + i * 14}" cy="{98 + (i % 2) * 7}" r="4" fill="#475569"/>' for i in range(5))),
     bowl(370, 90, "Dowels", "".join(R(380 + i * 15, 92 + (i % 2) * 6, 10, 20, "#f1d9b0", "#7c4a14", 1.5, 2) for i in range(5))),
     bowl(250, 190, "Cam locks", "".join(f'<circle cx="{268 + i * 24}" cy="{200 + (i % 2) * 5}" r="8" fill="#94a3b8" stroke="#475569" stroke-width="1.5"/>' for i in range(3))),
     bowl(370, 190, "Other fixings", "".join(R(382 + i * 16, 196, 9, 14, "#cbd5e1", "#475569", 1.5, 2) for i in range(4))),
     T(260, 286, "Check every part against the list, and count the fixings", 14, "middle", True, TEAL)]
res[2] = W(2, "Check and sort the parts", "Numbered flat-pack panels laid out on the left and four bowls on the right holding screws, dowels, cam locks and other fixings, sorted and ready to count.", b)

# 3 dowels into panel edge
b = [panel(60, 170, 300, 40, None), panel(120, 60, 40, 100, None), P("M0 0", stroke="none", sw=0),
     R(134, 150, 12, 28, "#f1d9b0", "#7c4a14", 2, 2), R(134, 130, 12, 28, "#f1d9b0", "#7c4a14", 2, 2) if False else "",
     arrow(140, 62, 140, 120, TEAL, 0) if False else "", arrow(220, 100, 220, 148, TEAL, 4) if False else "",
     arrow(300, 80, 300, 128, TEAL, 4) if False else "",
     lab(140, 164, 300, 104, ["Dowel: a small wooden peg", "that lines up two panels"], "start"),
     T(260, 286, "Tap dowels in lightly. Leave screws loose for now", 14, "middle", True, TEAL)]
res[3] = W(3, "Fit the dowels", "A small panel standing on its edge above a flat panel with a wooden dowel peg between them, which lines the two parts up, with a note to leave screws loose at first.", b)

# 4 cam lock loose and locked
def camlock(x, cy, locked):
    gap = 0 if locked else 14
    o = panel(x - 100, cy - 60, 40, 120, None) + R(x - 62, cy - 4, 62 + gap, 8, "#475569", "#1e293b", 1.5, 2) + f'<circle cx="{x + gap - 2}" cy="{cy}" r="8" fill="#475569"/>'
    o += panel(x - 60 + gap + 24, cy - 60, 100, 120, None) if False else panel(x + gap, cy - 60, 100, 120, None)
    o += f'<circle cx="{x + 62 + gap}" cy="{cy}" r="26" fill="url(#gl-steel)" stroke="#475569" stroke-width="3"/><circle cx="{x + 62 + gap}" cy="{cy}" r="10" fill="#475569"/>'
    if locked:  # arrow pointing at bolt (left)
        o += P(f"M{x + 62 + gap - 16} {cy} L{x + 62 + gap - 2} {cy - 9} L{x + 62 + gap - 2} {cy + 9}Z", RED, "#7f1d1d", 1.5)
    else:  # arrow pointing away (up)
        o += P(f"M{x + 62 + gap} {cy - 24} L{x + 62 + gap - 9} {cy - 8} L{x + 62 + gap + 9} {cy - 8}Z", RED, "#7f1d1d", 1.5)
    return o
b = [L(262, 56, 262, 276, "#94a3b8", 2, "5 5"), '<g transform="translate(-4,0)">' + camlock(150, 150, False) + '</g>', '<g transform="translate(250,0)">' + camlock(140, 150, True) + '</g>',
     T(130, 54, "Loose: gap", 15, "middle", True, RED), T(390, 54, "Locked: no gap", 15, "middle", True, GREEN),
     T(130, 250, "Cam arrow points away", 13, "middle", True, INK), T(390, 250, "Arrow points at the bolt", 13, "middle", True, INK),
     T(260, 286, "Turn with a screwdriver until the arrow points at the bolt", 14, "middle", True, TEAL)]
res[4] = W(4, "Cam locks", "Left: two panels with a small gap between them and the round cam arrow pointing away from the bolt. Right: the panels closed together with the cam arrow pointing at the bolt.", b)

# 5 check square with diagonals
b = [R(150, 70, 220, 170, "none", "#a8702f", 14, 3), dashed(150, 70, 370, 240, RED, 2), dashed(370, 70, 150, 240, RED, 2),
     T(382, 130, "Both diagonals", 14, "start", True, RED), T(382, 148, "the same length", 14, "start", True, RED), T(382, 170, "= frame is square", 14, "start", True, GREEN),
     hdim(150, 370, 262, TEAL) if False else "", T(260, 286, "Measure corner to corner both ways with a tape measure", 14, "middle", True, INK)]
res[5] = W(5, "Check the frame is square", "A rectangular shelf frame seen from the front with two red dashed diagonals; if both diagonals are the same length the frame is square.", b)

# 6 back panel nails
b = [R(120, 62, 280, 200, "#e8d4b0", "#a8702f", 3, 2)] + [f'<circle cx="{x}" cy="{y}" r="4" fill="#475569"/>' for x in range(136, 400, 32) for y in (74, 250)] + [f'<circle cx="{x}" cy="{y}" r="4" fill="#475569"/>' for y in range(106, 250, 32) for x in (132, 388)]
b += [dim(136, 66, 168, 66, TEAL, 2.5) if False else "", T(260, 160, "Back panel", 15, "middle", True, MUTE), T(260, 180, "even spacing round the edge", 13, "middle", False, MUTE),
      T(260, 286, "Nails or screws at even spacing keep the unit square", 14, "middle", True, TEAL)]
res[6] = W(6, "Fit the back panel", "The back panel of a shelf unit fixed round its edge with nails or screws at even spacing, which helps keep the whole unit square.", b)

# 7 level
b = [R(60, 180, 400, 22, "url(#gl-wood)", "#7c4a14", 2.5, 3), wood(90, 202, 22, 52, 2) if False else R(90, 202, 22, 50, "#c58f4a", "#7c4a14", 2, 2), R(408, 202, 22, 50, "#c58f4a", "#7c4a14", 2, 2),
     R(150, 150, 140, 22, "#fbbf24", "#92400e", 2, 4), R(204, 154, 32, 14, "#fef9c3", "#92400e", 1.2, 7), '<ellipse cx="220" cy="161" rx="6" ry="4" fill="#4ade80" stroke="#15803d" stroke-width="1.2"/>',
     R(84, 252, 34, 8, "#64748b", "#334155", 1.5, 2), R(402, 252, 34, 8, "#64748b", "#334155", 1.5, 2),
     arrow(360, 280, 360, 262, TEAL, 3) if False else "", lab(101, 256, 60, 228, ["Adjustable", "foot"], "middle") if False else "",
     lab(101, 256, 44, 222, ["Adjustable", "foot or shim"], "middle"),
     T(260, 286, "Bubble between the lines = level", 14, "middle", True, GREEN)]
res[7] = W(7, "Level the unit", "A shelf unit standing on adjustable feet with a spirit level on a shelf and the bubble between the lines, showing it is level.", b)

# 8 check wall with detector
b = [R(20, 52, 480, 208, "url(#gl-wall)", "#cbd5e1", 1.5, 6), f'<rect x="96" y="60" width="48" height="190" rx="6" fill="#ef4444" fill-opacity=".13" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 5"/>',
     R(100, 190, 40, 40, "#f8fafc", "#475569", 2, 5), R(111, 200, 18, 18, "#e2e8f0", "#64748b", 1.5, 3),
     R(260, 120, 90, 120, "#334155", "#0f172a", 3, 12), R(274, 134, 62, 28, "#bbf7d0", "#14532d", 2, 3), T(305, 154, "Scan", 12, "middle", True, "#14532d"), '<circle cx="305" cy="200" r="14" fill="#64748b" stroke="#0f172a" stroke-width="2"/>',
     arrow(240, 100, 200, 100, TEAL, 4), arrow(370, 100, 410, 100, TEAL, 4), T(305, 92, "Slide it over the wall", 13, "middle", True, TEAL),
     T(260, 286, "If it beeps or flashes, do not drill there", 14, "middle", True, RED)]
res[8] = W(8, "Check the wall first", "A wall with a socket and a red dashed strip above it showing hidden cables, and a hand-held cable and pipe detector sliding across the wall.", b)

# 9 anti-tip bracket
b = [R(40, 52, 130, 200, "url(#gl-wall)", "#cbd5e1", 2, 4), R(170, 52, 8, 200, "#94a3b8", "#475569", 2),
     wood(190, 80, 200, 172, 3, grain=False, fill="#f1e4cc"), L(190, 126, 390, 126, "#a8702f", 3), L(190, 168, 390, 168, "#a8702f", 3), L(190, 210, 390, 210, "#a8702f", 3),
     P("M170 90 L250 90 L250 100 L180 100 L180 130 L170 130Z", "#94a3b8", "#334155", 2.5), '<circle cx="240" cy="95" r="4" fill="#475569"/>',
     R(120, 90, 50, 8, "#475569", "#1e293b", 1.5, 2) if False else '<line x1="135" y1="92" x2="172" y2="92" stroke="#475569" stroke-width="6"/>', R(112, 82, 24, 20, "none", "#b45309", 1.5, 2, ) if False else '<rect x="128" y="84" width="30" height="16" fill="#fcd34d" fill-opacity=".5" stroke="#b45309" stroke-width="1.5" stroke-dasharray="3 3"/>',
     lab(143, 92, 60, 72, ["Wall plug and screw"], "start"), lab(228, 96, 330, 62, ["Anti-tip bracket"], "start"),
     T(260, 286, "Fix tall shelves to the wall so they cannot tip over", 14, "middle", True, RED)]
res[9] = W(9, "Fix it to the wall", "A shelf unit against a wall with an anti-tip bracket at the top screwed to the unit and into the wall with a wall plug and screw, so the unit cannot tip forwards.", b)

# main
b = [R(20, 244, 480, 10, "#a8a29e", "#78716c", 1.5, 2), wood(150, 50, 220, 194, 3, grain=False, fill="#f1e4cc"), R(150, 50, 12, 194, "#c58f4a", "#7c4a14", 2), R(358, 50, 12, 194, "#c58f4a", "#7c4a14", 2),
     R(162, 108, 196, 8, "#c58f4a", "#7c4a14", 1.5), R(162, 166, 196, 8, "#c58f4a", "#7c4a14", 1.5), R(162, 224, 196, 8, "#c58f4a", "#7c4a14", 1.5), tick(430, 150), T(260, 282, "Square, level, fixed to the wall", 15, "middle", True, GREEN)]
res[0] = W(0, "Assemble flat-pack shelves", "A finished shelf unit with four shelves standing on the floor with a tick.", b)

save_alts("shelves_alts.json", res)
