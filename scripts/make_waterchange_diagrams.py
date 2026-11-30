"""do-an-aquarium-water-change diagrams (v123). Writes images/do-an-aquarium-water-change*.svg and scripts/waterchange_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aqualib import *

W = writer("do-an-aquarium-water-change")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)


def table_tank(x=30, y=100, w=230, h=108, wt=122):
    return [R(x - 10, y + h, w + 20, 10, "#d6b88a", "#92400e", 2, 2), L(x + 4, y + h + 10, x + 4, 270, "#92400e", 5), L(x + w - 4, y + h + 10, x + w - 4, 270, "#92400e", 5),
            L(0, 270, 520, 270, "#78716c", 3), tank(x, y, w, h, wt), plant(x + 40, y + h - 16, 44), fish(x + 180, y + 52, 0.9, "#f97316", True), fish(x + 100, y + 64, 0.7, "#f59e0b")]


# 0 main: siphon from tank to bucket
b = table_tank() + [gravel_tube(150, 66, 128), hose_path("M150 70 L150 56 Q150 50 160 50 L350 50 Q360 50 360 60 L360 222"),
     bucket2(312, 210, 96, 58, 0.4), hose_path("M360 196 L360 236"), arrow(360, 150, 360, 194, TEAL, 3.5), arrow(150, 150, 150, 176, TEAL, 3.5) if False else "",
     T(164, 88, "Gravel tube", 13, "start", True, MUTE),
     T(416, 240, "Bucket lower", 13, "start", True, MUTE), T(416, 256, "than the tank", 13, "start", True, MUTE),
     CAP("Siphon out 10 to 25 percent of the water")]
b = [x for x in b if x]
res[0] = W(0, "Do an aquarium water change", "An aquarium on a table with a gravel tube standing in the water. A hose runs from the top of the tube over the tank wall and down into a bucket on the floor, lower than the tank. An arrow shows water flowing down into the bucket.", b)

# 2 unplug the heater and filter
b = [socket(50, 90), plug(176, 112), arrow(170, 140, 140, 140, AMBER, 4) if False else arrow(168, 100, 138, 100, AMBER, 4),
     P("M240 140 Q300 140 300 190 Q300 230 350 230 L376 230", "none", "#111827", 5),
     P("M240 150 Q290 160 300 130 Q312 96 352 96 L376 96", "none", "#111827", 5),
     R(376, 76, 110, 40, "#e5e7eb", "#475569", 2.5, 8), T(431, 101, "Filter", 15, "middle", True, INK),
     R(376, 210, 110, 40, "#e5e7eb", "#475569", 2.5, 8), T(431, 235, "Heater", 15, "middle", True, INK),
     T(86, 214, "Dry your hands first.", 14, "middle", True, RED), T(86, 232, "Hold the plug, not", 13, "middle", False, MUTE), T(86, 248, "the cable, to pull it out", 13, "middle", False, MUTE),
     CAP("Unplug the heater and filter at the socket")]
res[2] = W(2, "Unplug the heater and filter", "A wall socket with a plug pulled out of it and an arrow showing the direction. Two cables lead from the plug to a filter box and a heater box on the right. A note says to dry your hands first and to hold the plug, not the cable.", b)

# 4 match the water temperature
b = [bucket2(60, 150, 130, 100, 0.65), therm(126, 70, 96, "#dc2626", 0.6), T(125, 272, "New water", 14, "middle", True, INK),
     R(310, 110, 160, 140, WATER, "#64748b", 6), therm(390, 70, 96, "#dc2626", 0.6), T(390, 272, "Tank water", 14, "middle", True, INK),
     T(250, 190, "=", 44, "middle", True, TEAL), T(250, 218, "within 1–2 °C", 13, "middle", True, TEAL)]
res[4] = W(4, "Match the new water to the tank", "A bucket of new tap water on the left and the aquarium on the right, each with a thermometer showing the same level. An equals sign between them says the temperatures should be within 1 to 2 degrees Celsius.", b)

# 6 start the siphon with a bulb
b = table_tank() + [gravel_tube(150, 66, 128), hose_path("M150 70 L150 56 Q150 50 160 50 L350 50 Q360 50 360 60 L360 222"),
     E(296, 50, 22, 15, "#fecaca", "#b91c1c", 3), arrow(296, 18, 296, 32, RED, 3) if False else "",
     T(286, 86, "Squeeze the bulb", 13, "middle", True, RED),
     bucket2(312, 210, 96, 58, 0.3), hose_path("M360 196 L360 236"), arrow(360, 140, 360, 194, TEAL, 3.5),
     T(416, 240, "Bucket lower", 13, "start", True, MUTE), T(416, 256, "than the tank", 13, "start", True, MUTE),
     CAP("Squeeze the bulb several times until water flows")]
b = [x for x in b if x]
res[6] = W(6, "Start the siphon with a squeeze bulb", "The same siphon set-up with a red squeeze bulb on the hose above the tank. An arrow shows water flowing down the hose into a bucket on the floor once the bulb has been squeezed several times.", b)

# 7 no bulb: fill the tube and hose with water first
def mini(x0, n, body, l1, l2):
    return R(x0, 52, 160, 190, "#f8fafc", "#cbd5e1", 2, 8) + badge(x0 + 16, 70, n) + body + T(x0 + 80, 262, l1, 13, "middle", True, INK) + T(x0 + 80, 278, l2, 13, "middle", False, MUTE)
p1 = (R(26, 100, 128, 90, WATER, "#64748b", 3) + P("M64 100 L64 170 L130 170", "none", "#0f172a", 11) + P("M64 100 L64 170 L130 170", "none", HOSE, 8)
      + circ(120, 130, 3, "none", "#64748b", 1.5) + circ(132, 118, 4, "none", "#64748b", 1.5) + circ(110, 112, 2.5, "none", "#64748b", 1.5))
p2 = (hose_path("M210 90 Q210 170 250 190") + E(262, 192, 20, 13, "#fcd9b6", "#b45309", 2.5))
p3 = (hose_path("M388 84 L388 76 Q388 70 396 70 L440 70 Q452 70 452 82 L452 150") + bucket2(408, 178, 88, 56, 0.3) + hose_path("M452 150 L452 212"))
b = [mini(10, 1, p1, "Sink the tube and hose", "until no air is left"), mini(180, 2, p2, "Cover the hose end", "with your thumb"), mini(350, 3, p3, "Lower the end into", "the bucket, let go")]
res[7] = W(7, "No bulb? Fill the tube with water first", "Three small pictures. First the gravel tube and hose are sunk in the tank until all the air is out. Second a thumb covers the end of the hose. Third the end is lowered into a bucket below the tank and the thumb is lifted so the water flows.", b)

# 8 push the tube into the gravel
rows = ""
import random
rr = random.Random(4)
for i in range(70):
    rows += circ(rr.uniform(20, 500), rr.uniform(182, 268), rr.uniform(4, 7), rr.choice([GRAVEL_S, "#c2b48a", "#e7dcc0"]), "#a8a07f", 1)
b = [R(0, 70, 520, 112, WATER, "none", 0), R(0, 182, 520, 92, GRAVEL, "none", 0), rows,
     R(235, 66, 50, 150, "#f8fafc", "#64748b", 3, 4), R(240, 190, 40, 24, "#fffbe8", "none", 0),
     arrow(260, 190, 260, 100, "#92400e", 4), dirt(260, 150, 6),
     arrow(150, 124, 150, 172, TEAL, 3.5),
     T(150, 92, "Clean gravel", 14, "middle", True, TEAL), T(150, 108, "falls back", 14, "middle", True, TEAL),
     T(400, 108, "Gravel falls back", 14, "middle", True, TEAL) if False else "",
     T(130, 258, "Dirt is lifted up the tube", 14, "middle", True, AMBER) if False else "",
     lab(285, 130, 326, 96, ["Dirt is lifted", "up the tube"], "start", color=AMBER),
     T(375, 116, "the tube", 14, "middle", True, AMBER) if False else "",
     CAP("Push the tube into the gravel. Keep it away from the fish")]
b = [x for x in b if x]
res[8] = W(8, "Dirt goes up the tube, gravel falls back", "A cross-section of aquarium gravel with a clear gravel tube pushed into it. Brown specks of dirt travel up inside the tube with an arrow, while the cleaner gravel falls back down beside it.", b)

# 10 pour the new water slowly onto a plate
b = [R(30, 170, 460, 90, WATER, "none", 0), L(30, 170, 490, 170, "#3b82f6", 2, "7 4"), R(30, 234, 460, 26, GRAVEL, "none", 0), plant(110, 234, 56), plant(420, 234, 50), fish(300, 210, 0.9),
     R(30, 110, 460, 150, "none", GLASS, 6),
     R(190, 164, 110, 9, "#ffffff", "#64748b", 2.5, 4),
     f'<g transform="translate(112 64) rotate(-35)">' + R(0, 0, 50, 56, "#f1f5f9", "#92400e", 3, 8) + P("M50 10 Q70 10 70 30 Q70 44 50 44", "none", "#92400e", 4) + "</g>",
     P("M158 100 Q215 112 240 160", "none", "#38bdf8", 5),
     T(390, 140, "Pour slowly", 14, "middle", True, INK), T(390, 156, "onto a plate", 14, "middle", True, INK),
     CAP("So the gravel and plants are not blown around")]
res[10] = W(10, "Pour the new water slowly onto a plate", "A jug pouring a gentle stream of water onto a small white plate that rests on the water surface of an aquarium, so the stream is spread out and does not disturb the gravel and plants below.", b)

save_alts("waterchange_alts.json", res)
