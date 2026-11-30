"""make-crispy-roast-potatoes diagrams (v136). Writes images/make-crispy-roast-potatoes*.svg and scripts/roastpotato_alts.json.
Step numbers match the 18-step list in rows_batch9.py: 1 oven, 2 peel, 4 cut, 7 fork test, 9 drain, 11 rough edges, 12 tin (side + top), 16 colour.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cooklib import *  # noqa
import math

_W = writer("make-crispy-roast-potatoes")
W = lambda n, t, d, b, *_: _W(n, t, d, b)
res = {}
GOLD = "#e0a030"

# ---- 0 main ----
def pot_potatoes(x, y):
    items = "".join(blob(x + 26 + i * 30, y + 60 - (i % 2) * 8, 16, 12, 20 + i, "url(#k-potato)", "#a16207", 1.5) for i in range(3))
    return (R(x - 38, y + 14, 40, 12, "url(#k-dark)", "#0f172a", 1.5, 6)
            + hobpot(x, y, 120, 84, .65, "url(#k-water)", items, False, 2, 14, 0, False) + bubbles(x + 14, x + 106, y + 34, 6, 4, 4))

colander = lambda cx, cy: (
    steam(cx, cy - 30, 3, 40)
    + P(f"M{cx - 58} {cy - 14} Q{cx - 56} {cy + 46} {cx} {cy + 46} Q{cx + 56} {cy + 46} {cx + 58} {cy - 14}Z", "url(#k-steel)", "#475569", 2.5)
    + "".join(blob(cx - 34 + i * 23, cy - 14 - (i % 2) * 4, 15, 11, 30 + i, "url(#k-potato)", "#a16207", 1.5) for i in range(4))
    + R(cx - 62, cy - 18, 124, 8, "url(#k-steel)", "#475569", 2, 3)
    + "".join(E(cx - 32 + i * 16, cy + 18 + (i % 2) * 8, 2.8, 2.8, "#475569", "none", 0) for i in range(5))
    + R(cx - 24, cy + 46, 48, 6, "url(#k-steel)", "#475569", 1.5, 2))

b = ['<g transform="translate(0 -34)">', worktop(), pot_potatoes(58, 128),
     arrow(200, 168, 232, 168, TEAL, 3.5),
     colander(296, 168),
     arrow(372, 168, 392, 168, TEAL, 3.5),
     oven(396, 96, 108, 122, 190, None, False),
     tin(408, 166, 84, 22, "", 5, "#fff1c2"),
     "".join(blob(424 + i * 20, 168, 11, 9, 40 + i, "url(#k-roast)", "#9a4b12", 1.5) for i in range(4)),
     badge(70, 96, 1), badge(296, 78, 2), badge(450, 78, 3),
     T(110, 268, "Par-boil", 15, "middle", True, INK), T(296, 268, "Steam dry, shake", 15, "middle", True, INK), T(450, 268, "Roast in hot oil", 15, "middle", True, INK), '</g>',
     cap("Par-boil, rough up, then roast in hot oil", 286)]
res[0] = W(0, "Crispy roast potatoes", "Three stages from left to right. A pan of potatoes simmering on a hob, then a colander of boiled potatoes with steam rising, then a roasting tin of golden potatoes on the shelf of an oven.", b)

# ---- 1 oven ----
res[1] = W(1, "Heat the oven", "A cut-away oven with the shelf in the middle highlighted. On the right a panel says 220 degrees Celsius, 425 degrees Fahrenheit, or 200 degrees Celsius for a fan oven.",
           oven_card("220 °C", "(425 °F)", "Fan oven: 200 °C", "Shelf in the middle, then heat the oven"), 1)

# ---- 2 peel ----
skin = "#b88a4a"
b = [worktop(), R(90, 211, 270, 11, "url(#k-fabric)", "#3b82f6", 1.5, 3), board(100, 195, 250, 16),
     blob(225, 164, 74, 34, 5, skin, "#7c5a2a", 2, .08, 9), E(190, 166, 36, 20, "url(#k-potato)", "none", 0),
     P("M212 140 q-16 -14 -34 -4 q-12 8 0 18", "none", "#d9a84a", 4),
     peeler(236, 134, -66),
     arrow(268, 118, 340, 118, TEAL, 4),
     T(430, 104, "Peel away", 16, "middle", True, TEAL), T(430, 124, "from your body", 16, "middle", True, TEAL),
     lab(352, 216, 372, 262, ["Damp cloth stops", "the board sliding"], "start")]
res[2] = W(2, "Peel away from you", "A potato on a chopping board that sits on a damp blue cloth. A peeler moves across the potato and takes off a strip of skin. A teal arrow points away from the cook and says to peel away from your body.", b, 2)

# ---- 4 cut pieces ----
b = [R(30, 56, 460, 196, "url(#k-woodh)", "#8a5a25", 2.5, 14)]
pos = [(110, 102), (255, 98), (400, 104), (120, 210), (262, 212), (396, 206)]
for i, (cx, cy) in enumerate(pos):
    b.append(piece(cx, cy, 46, 31, 50 + i, True, "url(#k-potato)", .08, 8))
b += [hdim(64, 156, 146), T(110, 166, "about 5 cm (2 in)", 13, "middle", True, TEAL), cap("Same-size pieces cook in the same time", 281)]
res[4] = W(4, "Cut equal pieces", "A wooden board seen from above with six pieces of potato of about the same size. A double-headed arrow under the first piece is labelled about 5 centimetres, 2 inches.", b, 4)

# ---- 7 fork test ----
core = "#fffdf0"
b = [blob(150, 160, 104, 82, 7, "#f0d07a", "#a16207", 3, .05, 9),
     blob(150, 160, 56, 40, 8, core, "#d6b45a", 2, .06, 8),
     fork(214, 128, 35, 124),
     lab(70, 114, 76, 62, ["Soft edge"]), lab(150, 176, 150, 270, ["Firm middle"], below=True),
     T(318, 120, "Ready when:", 15, "start", True, INK), tick(330, 152, GREEN), T(352, 158, "Fork slides into the edge", 14, "start", False, INK),
     tick(330, 190, GREEN), T(352, 196, "The middle is still firm", 14, "start", False, INK),
     cross(330, 236, RED), T(352, 240, "Slides in all the way:", 14, "start", False, INK), T(352, 258, "too soft, it will fall apart", 13, "start", False, MUTE)]
res[7] = W(7, "Test with a fork", "A cut-through potato piece with a soft yellow edge and a paler firm middle. A fork pushes into the edge. On the right, two ticks say the fork slides into the edge and the middle is still firm, and a cross says a fork that slides in all the way means too soft.", b, 7)

# ---- 9 drain ----
slabs = (R(20, 200, 246, 18, "url(#k-steel)", "#475569", 2.5, 3) + R(414, 200, 86, 18, "url(#k-steel)", "#475569", 2.5, 3)
         + R(266, 204, 148, 56, "#cbd5e1", "#64748b", 2.5, 2) + R(276, 214, 128, 40, "#e2e8f0", "none", 0, 3))
cl = ("".join(blob(298 + i * 26, 194, 15, 10, 60 + i, "url(#k-potato)", "#a16207", 1.5) for i in range(5)))
cx = 340
colander2 = (P(f"M{cx - 66} 200 Q{cx - 62} 246 {cx} 248 Q{cx + 62} 246 {cx + 66} 200Z", "url(#k-steel)", "#475569", 2.5)
             + cl + R(cx - 82, 190, 164, 10, "url(#k-steel)", "#475569", 2, 3)
             + "".join(E(cx - 36 + i * 18, 220 + (i % 2) * 9, 2.8, 2.8, "#475569", "none", 0) for i in range(5)))
pan = ('<g transform="translate(164 94) rotate(38) translate(0 -20)">'
       + R(-40, 14, 44, 12, "url(#k-dark)", "#0f172a", 1.5, 6)
       + pot(0, 0, 100, 64, 0, None, False, False, 9, "".join(blob(70 + i * 12, 44 - i * 2, 12, 9, 70 + i, "url(#k-potato)", "#a16207", 1.5) for i in range(2))) + "</g>")
b = [slabs, pan, colander2,
     P("M256 140 Q282 148 292 184", "none", "#7cc8f0", 6), P("M254 144 Q276 150 284 176", "none", "#bfe9fd", 3),
     blob(276, 164, 12, 9, 75, "url(#k-potato)", "#a16207", 1.5),
     steam(330, 160, 3, 44), steam(372, 164, 2, 36),
     T(452, 118, "Hot steam:", 14, "middle", True, RED), T(452, 136, "keep your", 14, "middle", True, RED), T(452, 154, "face back", 14, "middle", True, RED),
     cap("Pour away from your face, in oven gloves", 284)]
res[9] = W(9, "Drain over the sink", "A saucepan tipped to pour boiled potatoes and water into a colander that rests across a sink. Steam rises from the colander. A red note says hot steam, keep your face back, and a caption says to pour away from your face wearing oven gloves.", b, 9)

# ---- 11 rough edges ----
import random as _r
_rn = _r.Random(11)
fz = ""
for i in range(26):
    ang = _rn.uniform(0, 6.283); rr = _rn.uniform(0.2, 0.82)
    fz += E(388 + 94 * rr * math.cos(ang), 150 + 66 * rr * math.sin(ang), _rn.uniform(2.2, 4), _rn.uniform(2, 3.4), "#fff7d6", "#d8bd68", 1)
b = [blob(130, 150, 92, 66, 3, "url(#k-potato)", "#a16207", 3, .03, 9), E(104, 120, 30, 12, "#ffffff", "none", 0, -20, .5), cross(130, 236),
     blob(388, 150, 94, 68, 12, "url(#k-potato)", "#a16207", 3, .17, 15), fz,
     tick(388, 236), L(258, 62, 258, 262, "#cbd5e1", 2, "6 6"),
     T(130, 266, "Smooth: goes soft", 14, "middle", True, INK), T(388, 266, "Rough edges: go crisp", 14, "middle", True, GREEN),
     T(260, 288, "Shake the colander firmly a few times", 13, "middle", False, MUTE)]
res[11] = W(11, "Rough up the edges", "Two potato pieces. The left one has a smooth edge and a cross, marked smooth, goes soft. The right one has a rough fluffy edge with a tick, marked rough edges go crisp. A dashed line divides them.", b, 11)

# ---- 12 tin side + top ----
ty, th = 150, 58
oil_items = (f"<rect x='40' y='{ty + th - 26}' width='360' height='26' fill='{OIL}'/>"
             + "".join(blob(120 + i * 60, ty + th - 18, 22, 13, 80 + i, "url(#k-roast)", "#9a4b12", 1.5) for i in range(4)))
b = [R(30, ty + th, 372, 16, "url(#k-dark)", "#0f172a", 2, 4), tin(62, ty, 308, th, oil_items, 6, "#fff1c2"),
     steel_spoon(276, 52, 70, 56), blob(206, 102, 17, 12, 90, "url(#k-potato)", "#a16207", 1.5),
     arrow(206, 124, 206, ty - 8, TEAL, 3.5),
     "".join(P(f"M{x} {ty - 6} q-5 -9 0 -16 q5 -8 0 -16", "none", "#d97706", 3) for x in (110, 300, 340)),
     R(398, 92, 112, 112, "#fef2f2", RED, 2.5, 12),
     T(454, 118, "Hot oil spits:", 14, "middle", True, RED), T(454, 138, "lower pieces", 13, "middle", False, INK), T(454, 156, "in slowly and", 13, "middle", False, INK),
     T(454, 174, "keep your", 13, "middle", False, INK), T(454, 192, "face back", 13, "middle", True, RED),
     cap("Tin on a firm heatproof surface", 276)]
res[12] = W(12, "Lower them in", "A roasting tin with hot oil on a firm dark heatproof surface. A metal spoon lowers a potato piece into the oil, and short wavy lines show the oil spitting. A red note says hot oil spits, lower pieces in slowly and keep your face back.", b, 12)
top = [R(30, 60, 460, 200, "url(#k-steel)", "#475569", 3, 16), R(46, 74, 428, 172, "#fff1c2", "#94a3b8", 2, 8)]
gp = [(100, 120), (205, 122), (310, 118), (415, 122), (152, 204), (258, 202), (362, 206)]
for i, (cx, cy) in enumerate(gp):
    top.append(blob(cx, cy, 32, 25, 100 + i, "url(#k-roast)", "#9a4b12", 2, .07, 8) + E(cx - 5, cy - 6, 18, 11, "#f7c06b", "none", 0, 0, .7))
top += [T(152, 104, "gap", 13, "middle", True, TEAL), hdim(137, 168, 122), cap("Turn each piece in the oil, with a gap between pieces", 284, INK, 14)]
res["12b"] = W("12b", "Space them out", "A roasting tin seen from above, coated in oil, with seven golden-coated potato pieces spread out. A double-headed arrow between two pieces is labelled gap, to show a gap between pieces.", top, 12)

# ---- 16 colour ----
def spud(cx, col, rim, seed):
    return blob(cx, 140, 62, 46, seed, col, rim, 3, .08, 9)
b = [spud(100, "#f8e7a8", "#a16207", 5), spud(260, "#d98a2b", "#7c3d0e", 6), spud(420, "#5a2d12", "#2e1608", 7),
     E(236, 128, 14, 8, "#f6b95a", "none", 0, 0, .6), E(262, 150, 18, 10, "#f2a24a", "none", 0, 0, .5),
     cross(100, 234), tick(260, 234), cross(420, 234),
     T(100, 266, "Too pale", 14, "middle", True, INK), T(100, 283, "roast longer", 13, "middle", False, MUTE),
     T(260, 266, "Deep golden", 14, "middle", True, GREEN), T(260, 283, "crisp when tapped", 13, "middle", False, MUTE),
     T(420, 266, "Too dark", 14, "middle", True, INK), T(420, 283, "burnt: too long", 13, "middle", False, MUTE)]
res[16] = W(16, "Check the colour", "Three roast potato pieces. The left one is pale yellow with a cross, marked too pale. The middle one is deep golden brown with a tick, marked deep golden and crisp when tapped. The right one is very dark brown with a cross, marked too dark.", b, 16)

save_alts("roastpotato_alts.json", res)
