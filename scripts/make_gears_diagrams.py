"""adjust-bike-gears diagrams (v121). Writes images/adjust-bike-gears*.svg and scripts/gears_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("adjust-bike-gears")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)

# 0 main: parts (drive side)
b = [drive_side(200, 110),
     lab(238, 80, 300, 62, ["Cassette: the stack of", "rear sprockets (gears)"], "start"),
     lab(70, 63, 92, 40, ["Chain"], "start"),
     lab(240, 138, 300, 134, ["Rear derailleur: moves", "the chain between", "the sprockets"], "start"),
     lab(204, 225, 300, 222, ["Cage with two", "small wheels"], "start"),
     CAP("The rear derailleur moves the chain across the sprockets")]
res[0] = W(0, "Parts of the rear gear system", "The back wheel's gear parts seen from the right side of a bike. A stack of round sprockets called a cassette sits on the wheel axle, a chain runs over one of them, and a derailleur with a cage and two small wheels hangs below to move the chain between sprockets.", b)


# 4 smallest sprocket (seen from behind)
b = [R(46, 56, 12, 190, "#e2e8f0", "#475569", 2, 3), T(52, 262, "Spokes", 13, "middle", True, MUTE),
     cassette_back(70, 0, 5, 6, 150, 22, 24, 6, 150), 
     R(70 + 5 * 30 - 4, 150 - 48 / 2 - 8 if False else 124, 32, 7, "#1f2937", "#1f2937", 1, 2) if False else "",
     R(70 + 5 * 30 - 2, 118, 28, 8, "#1f2937", "#0f172a", 1.5, 3) + R(70 + 5 * 30 - 2, 174, 28, 8, "#1f2937", "#0f172a", 1.5, 3),
     lab(70 + 5 * 30 + 12, 150, 270, 142, ["Smallest sprocket", "(on the outside)", "Chain goes here"], "start", color=TEAL),
     lab(82, 150, 270, 222, ["Biggest sprocket", "(next to the spokes)"], "start") if False else lab(82, 232, 200, 262, ["Biggest sprocket"], "start") if False else "",
     lab(82, 90, 270, 70, ["Biggest sprocket", "(next to the spokes)"], "start"),
     T(260, 290, "Seen from behind the bike. Shift until the chain is on the smallest sprocket", 14, "middle", True, INK)]
res[4] = W(4, "Find the smallest sprocket", "The rear sprockets seen from behind the bike, as a row of plates that get smaller towards the outside. The biggest plate is next to the spokes. The chain sits on the smallest plate on the outside, shown highlighted.", b)

# 6 barrel adjuster at the derailleur
zoom = (R(-46, -16, 70, 32, "url(#gl-steel)", "#334155", 2.5, 6) + "".join(L(-38 + k * 11, -12, -38 + k * 11, 12, "#64748b", 1.8) for k in range(6))
        + L(24, 0, 70, 0, "#94a3b8", 4) + L(-80, 0, -46, 0, "#94a3b8", 4))
zoom = f'<g transform="translate(392 138)">{zoom}</g>' + curve_arrow(392, 138, 36, 200, 340, TEAL, 4)
b = [drive_side(120, 120, rs=40, adjuster=True, chain_len=100),
     L(180, 138, 330, 118, "#94a3b8", 1.8, "5 4"),
     zoom_ring(392, 138, 78, zoom),
     T(392, 238, "Quarter turn at a time", 14, "middle", True, TEAL), T(392, 256, "anticlockwise = tighter cable", 13, "middle", True, TEAL),
     lab(170, 138, 40, 232, ["Barrel adjuster"], "start") if False else "",
     T(260, 290, "Turn the barrel adjuster, then test the gears after each turn", 14, "middle", True, INK)]
res[6] = W(6, "Turn the barrel adjuster", "The rear derailleur seen from the right with a close-up circle on the barrel adjuster, a small ribbed barrel where the gear cable enters. A curved arrow shows turning it a quarter turn anticlockwise, which tightens the cable.", b)


# 9 limit screws H and L
scr = lambda x, y, ch: circ(x, y, 17, "url(#gl-steel)", "#334155", 2.5) + L(x - 9, y, x + 9, y, "#1e293b", 3) + circ(x - 30, y, 13, TEAL, "none") + T(x - 30, y + 5, ch, 15, "middle", True, "#ffffff")
b = [R(150, 60, 12, 104, "#e2e8f0", "#475569", 2, 3), T(156, 180, "Spokes", 13, "middle", True, MUTE),
     cassette_back(172, 0, 5, 6, 100, 14, 24, 6, 112),
     R(172 + 5 * 30 - 2, 90, 28, 7, "#1f2937", "#0f172a", 1.5, 3) + R(172 + 5 * 30 - 2, 128, 28, 7, "#1f2937", "#0f172a", 1.5, 3),
     arrow(142, 112, 108, 112, RED, 4), cross(88, 112), T(98, 82, "Into the spokes", 13, "middle", True, RED), T(98, 98, "spokes", 13, "middle", True, RED) if False else "",
     arrow(358, 112, 392, 112, RED, 4), cross(412, 112), T(412, 82, "Off the outside", 13, "middle", True, RED),
     T(412, 138, "outside", 13, "middle", True, RED) if False else "",
     R(24, 196, 230, 70, "#f8fafc", "#94a3b8", 2, 10), scr(80, 231, "L"), T(112, 226, "Low: stops chain going", 13, "start", True, INK), T(112, 244, "into the spokes", 13, "start", True, INK),
     R(266, 196, 230, 70, "#f8fafc", "#94a3b8", 2, 10), scr(322, 231, "H"), T(354, 226, "High: stops chain going", 13, "start", True, INK), T(354, 244, "off the outside", 13, "start", True, INK),
     T(260, 290, "Turn a limit screw clockwise, a quarter turn at a time, to limit the chain", 14, "middle", True, INK)]
b = [x.replace("Off the\"", "Off the\"") for x in b]
res[9] = W(9, "Set the H and L limit screws", "The rear sprockets seen from behind with the spokes on the left. Red arrows and crosses show the two places the chain must never fall: into the spokes beyond the biggest sprocket and off the outside beyond the smallest. Below, the two limit screws on the derailleur are marked L for low and H for high.", b)

# 12 cable clamp bolt on the derailleur
pl = (P("M222 196 L196 226", "none", "#b91c1c", 12) + P("M268 196 L294 226", "none", "#b91c1c", 12) + R(224, 184, 42, 26, "#94a3b8", "#334155", 2.5, 6))
b = [R(180, 66, 130, 62, "#475569", "#1e293b", 2.5, 10), circ(245, 100, 18, "url(#gl-steel)", "#334155", 3) + hexbolt(245, 100, 10),
     L(245, 118, 245, 250, "#94a3b8", 3.5), L(245, 70, 245, 82, "#94a3b8", 3.5) if False else "", pl,
     arrow(330, 190, 330, 248, TEAL, 4), lab(245, 198, 150, 160, ["Pliers"], "start") if False else T(180, 244, "Pliers", 14, "middle", True, RED), T(346, 218, "Pull the cable", 14, "start", True, TEAL), T(346, 236, "tight", 14, "start", True, TEAL),
     lab(245, 100, 360, 78, ["Cable clamp bolt"], "start"),
     lab(245, 140, 70, 150, ["Cable"], "start") if False else "",
     T(260, 290, "Loosen the bolt, pull the cable tight, then tighten the bolt firmly", 14, "middle", True, INK)]
res[12] = W(12, "Pull the cable tight at the clamp", "A close-up of the derailleur's cable clamp bolt. The gear cable runs under the bolt and down to a pair of pliers that grip it, with an arrow showing the cable being pulled tight before the bolt is tightened again.", b)

save_alts("gears_alts.json", res)
