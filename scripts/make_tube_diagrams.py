"""change-bike-inner-tube diagrams (v121). Writes images/change-bike-inner-tube*.svg and scripts/tube_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("change-bike-inner-tube")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)

# 0 main: what you need
tube = circ(130, 150, 46, "none", "#374151", 22) + circ(130, 150, 46, "none", "#6b7280", 14) + R(124, 84, 12, 24, "url(#gl-steel)", "#334155", 2, 2)
lev = lambda x, y, rot: f'<g transform="translate({x} {y}) rotate({rot})">' + R(-48, -6, 96, 12, "#5eead4", "#0f766e", 2.5, 6) + P("M48 0 q10 0 10 -10", "none", "#0f766e", 7) + '</g>'
pump = R(398, 90, 20, 130, "#e2e8f0", "#475569", 2.5, 6) + R(380, 80, 56, 12, "#334155", "#1e293b", 2, 5) + L(408, 220, 408, 244, "#475569", 4) + P("M418 130 Q470 130 470 170", "none", "#334155", 5)
b = [tube, lev(280, 130, -18), lev(285, 170, 12), pump,
     lab(130, 196, 130, 238, ["New inner tube"], "middle", below=True) if False else T(130, 236, "New tube", 14, "middle", True, INK),
     T(282, 214, "Tyre levers", 14, "middle", True, INK), T(408, 262, "Pump", 14, "middle", True, INK),
     CAP("Change an inner tube: new tube, tyre levers and a pump")]
res[0] = W(0, "Change a bike inner tube", "Three things laid out: a round grey inner tube with a metal valve, two teal tyre levers with hooked ends, and a bike pump.", b)

# 1 tyre size and valve type
side = R(16, 80, 238, 70, TYRE, TYRE_S, 2.5, 30) + T(135, 126, "700 x 25c", 24, "middle", True, "#ffffff")
presta = R(332, 110, 8, 80, "url(#gl-steel)", "#334155", 1.8, 2) + R(331, 104, 10, 12, "#94a3b8", "#334155", 1.8, 2) + R(322, 190, 28, 22, "#374151", "#111827", 1.8, 4)
schr = R(418, 126, 16, 66, "url(#gl-steel)", "#334155", 1.8, 2) + R(414, 120, 24, 10, "#94a3b8", "#334155", 1.8, 2) + R(408, 192, 36, 22, "#374151", "#111827", 1.8, 4)
b = [side, lab(135, 150, 135, 190, ["Size is printed on the side of the tyre"], "middle", below=True) if False else T(135, 190, "Size is printed on", 14, "middle", True, INK), T(135, 208, "the side of the tyre", 14, "middle", True, INK),
     L(268, 70, 268, 250, "#94a3b8", 2, "5 5"),
     presta, schr, T(336, 236, "Presta", 14, "middle", True, TEAL), T(336, 254, "thin, small nut", 13, "middle", False, MUTE),
     T(426, 236, "Schrader", 14, "middle", True, TEAL), T(426, 254, "wide, like a car", 13, "middle", False, MUTE),
     T(380, 80, "Match the valve too", 14, "middle", True, INK),
     CAP("Buy a tube that matches the tyre size and the valve type")]
res[1] = W(1, "Check the tyre size and valve type", "On the left a black tyre sidewall with the size 700 x 25c printed on it. On the right two valve types: a thin Presta valve with a small nut at the tip and a wider Schrader valve like a car tyre valve.", b)

# 4 brake release
def lever_rel(cx, y0, open_):
    if open_:
        return P(f"M{cx - 34} {y0 - 36} L{cx - 56} {y0 - 70}", "none", "#0f766e", 9) + P(f"M{cx - 34} {y0 - 36} L{cx - 56} {y0 - 70}", "none", "#5eead4", 5)
    return P(f"M{cx - 34} {y0 - 36} L{cx - 10} {y0 - 36}", "none", "#0f766e", 9) + P(f"M{cx - 34} {y0 - 36} L{cx - 10} {y0 - 36}", "none", "#5eead4", 5)
b = [divider(), caliper_front(135, 100, 6, 6, show_cable=False, spokes=False), lever_rel(135, 100, False),
     caliper_front(390, 100, 24, 24, show_cable=False, spokes=False), lever_rel(390, 100, True),
     T(135, 272, "Closed: brake works", 14, "middle", True, GREEN) if False else T(135, 268, "Closed: pads grip", 14, "middle", True, INK),
     T(390, 268, "Open: pads move apart", 14, "middle", True, TEAL),
     lab(125, 64, 30, 56, ["Release lever"], "start") if False else "",
     CAP("Flip the small release lever so the tyre can pass between the pads")]
res[4] = W(4, "Release the brake", "Two rim brakes seen from the front. On the left the release lever is flat and the pads grip the rim. On the right the release lever is flipped up, so the arms and pads move wide apart and the tyre can pass between them.", b)

# 6 quick-release lever: closed vs open (front view of the fork end)
def qr(cx, open_):
    o = R(cx - 8, 70, 16, 118, "url(#gl-steel)", "#475569", 2.2, 4)                              # fork blade
    o += R(cx + 8, 150, 62, 56, "#475569", "#1e293b", 2.2, 6) + R(cx + 70, 168, 14, 20, "#94a3b8", "#334155", 2, 3)  # hub and nut
    o += circ(cx - 8, 178, 10, "url(#gl-steel)", "#334155", 2.2)
    if open_:
        o += P(f"M{cx - 14} 178 L{cx - 100} 178", "none", "#0f766e", 14) + P(f"M{cx - 14} 178 L{cx - 100} 178", "none", "#5eead4", 8)
    else:
        o += P(f"M{cx - 20} 168 L{cx - 20} 100", "none", "#0f766e", 14) + P(f"M{cx - 20} 168 L{cx - 20} 100", "none", "#5eead4", 8)
    return o
b = [divider(), qr(150, False), qr(405, True), T(135, 244, "Closed: lever folded", 14, "middle", True, INK), T(135, 262, "against the fork", 14, "middle", True, INK),
     T(390, 244, "Open: lever swung out", 14, "middle", True, TEAL), T(390, 262, "wheel is loose", 14, "middle", True, TEAL),
     CAP("No lever? Loosen the nuts with a spanner instead")]
res[6] = W(6, "Open the quick-release lever", "A bike fork end seen from the front with the wheel hub. On the left the teal quick-release lever is folded flat against the fork, which holds the wheel tight. On the right the lever is swung out sideways, which loosens the wheel so it can be lifted out.", b)

# helper for labels inside a tyre_section drawn at (cx, cy) with scale k
def at(cx, cy, k, x, y):
    return cx + k * x, cy + k * y

# 9 lever the tyre off the rim (cross-section)
cx, cy, k = 215, 160, 1.5
b = [tyre_section(cx, cy, k, tube=False, tape=True, valve=False, bead_out=True, lever=True),
     lab(*at(cx, cy, k, -41, -50), 130, 62, ["Tyre"], "end"),
     lab(*at(cx, cy, k, -35, 28), 130, 262, ["Metal rim"], "end"),
     lab(*at(cx, cy, k, 46, -18), 392, 112, ["Edge of the tyre,", "lifted over the rim"], "start"),
     lab(*at(cx, cy, k, 50, 34), 392, 232, ["Tyre lever"], "start"),
     CAP("Hook the lever under the tyre edge and push its handle down")]
res[9] = W(9, "Lever the tyre over the rim", "A slice through a wheel showing the metal rim and the tyre. A teal tyre lever is hooked under the edge of the tyre on one side and is levering it up and over the edge of the rim.", b)

# 12 look inside the tyre and the rim tape
cx, cy, k = 215, 170, 1.5
b = [tyre_section(cx, cy, k, tube=False, tape=True, valve=False, thorn=True),
     lab(*at(cx, cy, k, 0, -52), 340, 96, ["Thorn or glass poking", "through the tyre"], "start", color=RED),
     lab(*at(cx, cy, k, -18, 43), 30, 262, ["Rim tape: must cover", "every spoke hole"], "start", color=TEAL) if False else lab(*at(cx, cy, k, 18, 43), 340, 246, ["Rim tape: must cover", "every spoke hole"], "start", color=TEAL),
     CAP("Check inside the tyre with your fingers, and check the rim tape")]
res[12] = W(12, "Look for what caused the puncture", "A slice through a bare wheel with the tube removed. A thorn pokes through the tyre into the inside, and a strip of amber rim tape covers the bottom of the rim. The thorn and any gap in the rim tape are the things to look for.", b)

# 14 valve through the hole and tuck the tube in
cx, cy, k = 215, 150, 1.5
b = [tyre_section(cx, cy, k, tube=True, tape=True, valve=True, bead_out=True),
     lab(*at(cx, cy, k, 0, 62), 340, 252, ["Valve goes through", "the hole in the rim"], "start"),
     lab(*at(cx, cy, k, 0, -20), 360, 96, ["Tube tucked inside", "the tyre"], "start"),
     CAP("Push the valve through the hole, then tuck the tube inside the tyre")]
res[14] = W(14, "Valve in, tube tucked inside", "A slice through a wheel with the new grey tube inside the tyre and its metal valve pushed down through the hole in the rim. One edge of the tyre is still outside the rim while the tube is tucked in.", b)

# 16 check for a trapped tube
b = [divider(), tyre_section(135, 150, 1.2, tube=True, tape=True, valve=False), tyre_section(390, 150, 1.2, tube=True, tape=True, valve=False, pinched=True),
     T(135, 262, "Tube inside the tyre: OK", 14, "middle", True, GREEN), T(390, 262, "Tube trapped under the", 14, "middle", True, RED), T(390, 278, "tyre edge: fix it", 14, "middle", True, RED),
     lab(390 + 1.2 * 33, 150, 446, 112, ["Trapped", "tube"], "start", color=RED)]
res[16] = W(16, "Check the tube is not trapped", "Two slices through a wheel. On the left the grey tube sits fully inside the tyre, which is correct. On the right a red part of the tube is squeezed out under the edge of the tyre against the rim, which is wrong and must be fixed before pumping up.", b)

save_alts("tube_alts.json", res)
