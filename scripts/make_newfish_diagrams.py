"""add-new-fish-to-aquarium diagrams (v123)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aqualib import *

MAPS = {
    "add-new-fish-to-aquarium": ("newfish_alts.json", {0: [0], 5: [6], 8: [8], 17: [10]}),
    "drip-acclimate-sensitive-fish": ("drip_alts.json", {20: [4], 10: [5], 11: [6], 13: [8], 15: [10, 0], 17: [12]}),
}
WRITERS = {g: writer(g) for g in MAPS}
RES = {g: {} for g in MAPS}


def emit(key, title, desc, body):
    for g, (_, m) in MAPS.items():
        for n in m.get(key, []):
            RES[g][n] = WRITERS[g](n, title if n else desc[:0] + title, desc, body)
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)

# 0 main: a new fish joins the tank
b = [tank(60, 70, 400, 180, 100), plant(100, 232, 60), plant(420, 232, 50), fish(190, 160, 0.9, "#f59e0b"), fish(300, 200, 0.9, "#ef4444", True), fish(250, 130, 0.8, "#f59e0b", True),
     fish(372, 150, 1.0, "#a855f7", True), lab(372, 132, 440, 70, ["New fish"], "start") if False else T(372, 118, "New fish", 14, "middle", True, "#7e22ce"),
     CAP("Add only a few new fish at a time")]
emit(0, "Add new fish to an aquarium", "A tank with three fish and a new purple fish that has just been added, marked New fish.", b)

# 5 float the sealed bag
b = [tank(40, 80, 300, 170, 126), plant(80, 232, 56), bag(130, 96, 120, 100, 1, 0.16, "#a855f7"), 
     T(190, 66, "Sealed bag floats", 13, "middle", True, MUTE),
     clock(440, 130, 38, 17, "15–20 minutes"), T(440, 208, "Water in the bag warms", 12, "middle", False, MUTE), T(440, 224, "or cools to match", 12, "middle", False, MUTE),
     CAP("Float the sealed bag in the tank")]
emit(5, "Float the sealed bag in the tank", "A sealed bag holding a fish floating on the surface of the aquarium, next to a clock showing 15 to 20 minutes. This lets the water in the bag reach the same temperature as the tank.", b)

# 10 loose knot in the airline controls the drip
import math
def knot_path(cx, cy, s, tail=62):
    t0 = 0.55
    pts = []
    n = 90
    for i in range(n + 1):
        t = (2 * math.pi - t0) - (2 * math.pi - 2 * t0) * i / n
        pts.append((cx + s * (math.sin(t) + 2 * math.sin(2 * t)), cy + s * (math.cos(t) - 2 * math.cos(2 * t)) * 0.8))
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    d = f"M{x0 - tail:.1f} {y0:.1f} L" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f" L{x1 + tail:.1f} {y1:.1f}"
    return d, (x1 + tail, y1)
def segs_cross(p1, p2, p3, p4):
    d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
    if abs(d) < 1e-9: return False
    t = ((p3[0] - p1[0]) * (p4[1] - p3[1]) - (p3[1] - p1[1]) * (p4[0] - p3[0])) / d
    u = ((p3[0] - p1[0]) * (p2[1] - p1[1]) - (p3[1] - p1[1]) * (p2[0] - p1[0])) / d
    return 0 < t < 1 and 0 < u < 1
def knot_tube(cx, cy, s, tail=62, dark="#1f2937", light="#cbd5e1"):
    t0 = 0.55; n = 120; pts = []
    for i in range(n + 1):
        t = (2 * math.pi - t0) - (2 * math.pi - 2 * t0) * i / n
        pts.append((cx + s * (math.sin(t) + 2 * math.sin(2 * t)), cy + s * (math.cos(t) - 2 * math.cos(2 * t)) * 0.8))
    full = [(pts[0][0] - tail, pts[0][1])] + pts + [(pts[-1][0] + tail, pts[-1][1])]
    off = 1
    path = lambda a_, b_: "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in full[a_:b_ + 1])
    enc = []
    for i in range(len(full) - 1):
        for j in range(i + 3, len(full) - 1):
            if segs_cross(full[i], full[i + 1], full[j], full[j + 1]): enc += [i, j]
    enc.sort()
    o = P(path(0, len(full) - 1), "none", dark, 11) + P(path(0, len(full) - 1), "none", light, 4.5)
    for k, i in enumerate(enc):
        if k % 2 == 0:
            a_, b_ = max(0, i - 5), min(len(full) - 1, i + 6)
            o += P(path(a_, b_), "none", "#ffffff", 16) + P(path(a_, b_), "none", dark, 11) + P(path(a_, b_), "none", light, 4.5)
    return o, (full[-1][0], full[-1][1])
k1, e1 = knot_tube(135, 142, 22); k2, e2 = knot_tube(395, 142, 12)
b = [L(260, 62, 260, 262, "#cbd5e1", 2, "6 5"), k1, k2,
     drop(e1[0], e1[1] + 22, 1.0, "#60a5fa"), drop(e1[0], e1[1] + 46, 0.9, "#60a5fa"), drop(e1[0], e1[1] + 68, 0.8, "#60a5fa"),
     drop(e2[0], e2[1] + 24, 1.0, "#60a5fa"),
     T(135, 248, "Loose knot:", 15, "middle", True, GREEN), T(135, 266, "water drips faster", 13, "middle", False, MUTE),
     T(395, 248, "Pulled tighter:", 15, "middle", True, "#0369a1"), T(395, 266, "water drips slower", 13, "middle", False, MUTE),
     T(135, 62, "Rubber airline with", 13, "middle", True, INK), T(135, 77, "one loose knot", 13, "middle", True, INK)]
emit(10, "Tie a loose knot in the airline", "Two pieces of thin rubber airline tubing, each with one knot. On the left the knot is loose and several drops fall from the end of the tube, so the water drips faster. On the right the knot is pulled tight and only one drop falls, so the water drips slowly.", b)

# 8 hardy fish: small cups of tank water
cupg = '<g transform="translate(292 108) rotate(-38)">' + R(0, 0, 42, 48, "#e0f2fe", "#0369a1", 3, 6) + P("M42 10 Q60 10 60 26 Q60 40 42 38", "none", "#0369a1", 4) + R(2, 22, 38, 24, WATER, "none", 0, 5) + "</g>"
b = [tank(24, 120, 170, 112, 144), plant(50, 220, 40), fish(110, 190, 0.7, "#f59e0b"),
     arrow(198, 146, 252, 126, TEAL, 3.5), T(110, 92, "Scoop one small cup", 13, "middle", True, INK), T(110, 107, "of tank water", 13, "middle", True, INK),
     bucket2(250, 184, 110, 82, 0.5), fish(304, 244, 0.6, "#a855f7"), cupg, P("M286 134 Q282 170 292 216", "none", "#38bdf8", 5),
     T(305, 284, "Pour it in gently", 13, "middle", True, INK),
     clock(444, 140, 36, 10), T(444, 196, "Wait 10 minutes", 13, "middle", True, TEAL), T(444, 213, "Repeat 3 or 4 times", 13, "middle", True, INK)]
emit(8, "Add a small cup of tank water", "Hardy fish method. A small cup scoops water from the aquarium and pours it gently into a bucket holding the new fish. A clock shows a 10 minute wait, and a note says to repeat this three or four times.", b)

# 11 fill the airline with water in the tank
tubein = "M130 70 L130 120 C130 206 214 206 232 172 C250 140 312 146 332 188 C342 206 364 198 360 178"
b = [tank(80, 96, 360, 150, 124), plant(110, 230, 46), fish(380, 150, 0.7, "#f59e0b", True),
     P(tubein, "none", "#1f2937", 9), P(tubein, "none", "#cbd5e1", 3.5),
     "".join(circ(x, y, r, "#f0f9ff", "#0369a1", 1.6) for x, y, r in [(364, 164, 4), (370, 148, 3), (362, 134, 4.5), (368, 116, 3.5), (230, 160, 3.5), (236, 140, 3), (130, 108, 3)]),
     ]
# Scale the scene up 1.2x so it fills the card; the labels stay outside the group at normal size.
b = ['<g transform="translate(-52 -35) scale(1.2)">' + "".join(b) + "</g>",
     T(330, 56, "Sink it until no more", 14, "middle", True, TEAL), T(330, 72, "air bubbles come out", 14, "middle", True, TEAL),
     T(260, 288, "The airline fills with tank water", 13, "middle", True, INK)]
emit(11, "Fill the airline with water", "A thin airline tube lying under the water in an aquarium, with small air bubbles escaping from its open end. A note says to sink it until no more air bubbles come out, so the tube is full of tank water.", b)

# 13 start the flow: pinch, lower, let go
SKIN = "#fcd9b6"; SKS = "#b45309"
pinch = (R(24, 142, 190, 22, "#bfdbfe", "#1f2937", 4, 11) + R(110, 140, 24, 26, "#1f2937", "#1f2937", 1, 6)
         + E(122, 118, 20, 14, SKIN, SKS, 2.5, 0) + E(122, 188, 20, 14, SKIN, SKS, 2.5, 0)
         + arrow(122, 96, 122, 128, "#0f766e", 3.5) + arrow(122, 210, 122, 174, "#0f766e", 3.5))
flowtube = "M306 156 L316 118 C326 96 376 92 398 120 C430 154 452 178 456 214"
b = [L(250, 62, 250, 270, "#cbd5e1", 2, "6 5"), pinch,
     T(120, 76, "Pinch the end shut", 14, "middle", True, INK), T(120, 250, "so the water stays inside", 13, "middle", False, MUTE),
     R(270, 124, 120, 66, "#f0f9ff", "#64748b", 5, 5) + R(273, 136, 114, 51, WATER, "none", 0), plant(284, 186, 28),
     P(flowtube, "none", "#1f2937", 7), P(flowtube, "none", "#cbd5e1", 2.5),
     R(380, 118, 14, 16, "#9ca3af", "#475569", 1.5, 3),
     T(408, 104, "Airline clip", 13, "start", True, INK), L(406, 107, 393, 118, "#475569", 1.5),
     bucket2(420, 214, 76, 52, 0.4), drop(456, 232, 0.7, "#60a5fa"),
     arrow(418, 158, 434, 182, "#0369a1", 4),
     T(390, 58, "Lower it into the bucket,", 13, "middle", True, TEAL), T(390, 74, "then let go", 13, "middle", True, TEAL),
     T(350, 262, "Water now flows down", 13, "middle", True, INK) if False else T(340, 262, "Water flows down", 13, "middle", True, INK)]
emit(13, "Pinch, lower and let go", "Left: an airline tube full of water with its end pinched shut between a finger and a thumb. Right: the other end sits under the water of a tank with a clip on the rim, and the pinched end is lowered into a bucket below the tank. When let go, water flows down the tube into the bucket.", b)

# 20 bucket on the floor, lower than the tank (drip guide step 4). Same tank drawing as the old float-the-bag diagram, scaled 0.7.
tank_old = tank(40, 80, 300, 170, 126) + plant(80, 232, 56) + fish(210, 190, 0.9, "#f59e0b")
b = [R(38, 204, 10, 68, "#d6b88a", "#92400e", 2.5, 2), R(242, 204, 10, 68, "#d6b88a", "#92400e", 2.5, 2),
     R(20, 192, 250, 12, "#d6b88a", "#92400e", 2.5, 3), L(0, 272, 520, 272, "#78716c", 3),
     '<g transform="translate(12 17) scale(0.7)">' + tank_old + "</g>",
     L(250, 105, 492, 105, "#3b82f6", 2, "7 5"), L(426, 234, 492, 234, "#3b82f6", 2, "7 5"),
     arrow(478, 168, 478, 109, TEAL, 3.5), arrow(478, 172, 478, 231, TEAL, 3.5),
     bucket2(296, 198, 130, 72, 0.5), fish(361, 252, 0.85, "#a855f7"),
     T(145, 64, "Tank (higher)", 14, "middle", True, INK),
     T(360, 134, "Bucket must be lower", 13, "middle", True, TEAL), T(360, 150, "than the tank", 13, "middle", True, TEAL),
     T(361, 292, "Bucket (lower) with the new fish", 14, "middle", True, INK)]
emit(20, "Put the new fish in a low bucket", "A fish tank on a table with a clean bucket on the floor below it. The bucket holds the new purple fish and their shop water. Two dashed lines mark the water level in the tank and in the bucket, with arrows showing the bucket water must be lower than the tank water.", b)

# 15 drip acclimation set-up
airline = "M196 150 L214 86 C226 58 270 54 294 82 C330 122 362 150 368 198"
b = [R(38, 204, 10, 68, "#d6b88a", "#92400e", 2.5, 2), R(242, 204, 10, 68, "#d6b88a", "#92400e", 2.5, 2),
     R(20, 192, 250, 12, "#d6b88a", "#92400e", 2.5, 3), L(0, 272, 520, 272, "#78716c", 3),
     tank(30, 84, 230, 108, 112), plant(60, 176, 40), fish(110, 150, 0.7, "#f59e0b"), fish(220, 160, 0.6, "#ef4444", True),
     P(airline, "none", "#111827", 7), P(airline, "none", "#94a3b8", 2.5),
     circ(300, 95, 9, "none", "#111827", 5),
     bucket2(320, 202, 100, 68, 0.5), fish(372, 244, 0.55, "#a855f7"),
     drop(368, 214, 0.7, "#60a5fa"),
     T(146, 62, "Tank (higher)", 14, "middle", True, INK), T(372, 292, "Bucket (lower)", 14, "middle", True, INK),
     T(384, 118, "Loose knot sets", 14, "start", True, INK), T(384, 135, "the drip speed", 14, "start", True, INK),
     T(388, 164, "Aim for 2 to 4", 14, "start", True, TEAL), T(388, 181, "drips per second", 14, "start", True, TEAL),
     clock(454, 50, 37, 10), T(412, 44, "About", 14, "end", True, TEAL), T(412, 62, "1 to 2 hours", 14, "end", True, TEAL)]
emit(15, "Drip the tank water into the bucket", "A fish tank on a table with a thin airline running over its rim and down to a bucket on the floor that holds the new fish. A loose knot in the airline controls the speed, and drops of tank water fall into the bucket. A clock shows the drip takes about 1 to 2 hours. A note says to aim for 2 to 4 drips per second.", b)

# 17 net the fish across, throw the bucket water away
b = [tank(190, 172, 290, 90, 196), plant(230, 248, 44), fish(400, 228, 0.8, "#f59e0b", True),
     net(326, 92, 160, 1.0, "#e9d5ff88"), fish(332, 114, 0.5, "#a855f7"), arrow(332, 144, 332, 200, TEAL, 3.5),
     bucket2(36, 130, 96, 74, 0.45), arrow(136, 196, 186, 206, "#64748b", 3), cross(160, 178),
     T(84, 232, "Throw the bucket water", 13, "middle", True, RED), T(84, 248, "away. Do not tip it in.", 13, "middle", True, RED)]
emit(17, "Net the fish into the tank", "A net carrying a fish down towards the aquarium water. On the left the bucket of water is marked with a red cross: the bucket water should be thrown away and not tipped into the tank.", b)

for g, (fn, _) in MAPS.items():
    save_alts(fn, RES[g])
