"""cycle-a-new-aquarium diagrams (v123). Writes images/cycle-a-new-aquarium*.svg and scripts/cycle_alts.json."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aqualib import *
from guidelib import OUT, XDEFS
from kitchenlib import scene

W = writer("cycle-a-new-aquarium")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)


def smooth(pts):
    d = f"M{pts[0][0]} {pts[0][1]}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]} {p2[1]}"
    return d


def box(x, y, w, h, fill, stroke, t1, t2):
    return R(x, y, w, h, fill, stroke, 3, 12) + T(x + w / 2, y + 30, t1, 17, "middle", True, INK) + T(x + w / 2, y + 50, t2, 12, "middle", False, MUTE)


# 0 main: nitrogen cycle
# Label above an arrow: three short lines of teal text with a stem down to the arrow.
def BL(cx, lines):
    return "".join(T(cx, 20 + 16 * i, t, 13, "middle", True, TEAL) for i, t in enumerate(lines)) + L(cx, 62, cx, 107, TEAL, 2)

b = [fish(48, 104, 1.0), circ(28, 128, 4, "#92400e"), circ(40, 136, 3.5, "#92400e"), circ(18, 138, 3, "#92400e"), T(40, 164, "Fish waste", 12, "middle", True, MUTE),
     arrow(74, 108, 92, 108, TEAL, 3),
     box(94, 70, 92, 76, "#fee2e2", RED, "Ammonia", "harmful"), arrow(190, 108, 252, 108, TEAL, 3), BL(221, ["Good bacteria", "break down ammonia", "into nitrite"]),
     box(256, 70, 92, 76, "#ffedd5", AMBER, "Nitrite", "still harmful"), arrow(352, 108, 414, 108, TEAL, 3), BL(383, ["Good bacteria", "break down nitrite into", "less harmful nitrate"]),
     box(418, 70, 92, 76, "#dcfce7", GREEN, "Nitrate", "much safer"),
     R(40, 178, 440, 62, "#f0fdfa", TEAL, 2.5, 10), T(260, 202, "The tank is ready when ammonia and nitrite both read 0", 14, "middle", True, INK), T(260, 224, "and nitrate is present. This takes about 4 to 6 weeks.", 14, "middle", False, INK),
     CAP("Do not add fish until the tank is cycled")]
res[0] = W(0, "Cycle a new aquarium", "A diagram of the nitrogen cycle. Fish waste turns into ammonia, which is harmful. Labels say that good bacteria break down ammonia into nitrite, which is still harmful, and then break down nitrite into less harmful nitrate, which is much safer. A box says the tank is ready when ammonia and nitrite read 0 and nitrate is present, which takes about 4 to 6 weeks.", b)

# 1 strong level stand
b = [L(0, 266, 520, 266, "#78716c", 3), R(120, 196, 280, 14, "#d6b88a", "#92400e", 2.5, 3), R(140, 210, 14, 56, "#92400e", "none", 0), R(366, 210, 14, 56, "#92400e", "none", 0), L(154, 236, 366, 236, "#92400e", 5),
     tank(140, 90, 240, 106, 118), 
     R(210, 70, 100, 18, "#fde047", "#a16207", 2.5, 6), R(240, 74, 40, 10, "#fff7ed", "#a16207", 1.5, 5), circ(260, 79, 4, "#16a34a"),
     lab(310, 79, 364, 62, ["Spirit level:", "bubble in the middle"], "start") if False else T(330, 80, "Spirit level", 13, "start", True, MUTE),
     T(260, 150, "1 litre of water", 14, "middle", True, INK), T(260, 168, "weighs about 1 kg", 14, "middle", True, INK),
     CAP("Use a strong, level stand away from direct sunlight")]
res[1] = W(1, "Use a strong, level stand", "An aquarium sitting on a sturdy wooden stand with a spirit level on top of the tank showing the bubble in the middle. Text in the tank says one litre of water weighs about one kilogram.", b)

# 3 assemble and fill the tank
def lgrav(x0, x1, y):
    d = f"M{x0} {y + 6} Q{x0 + 50} {y - 6} {(x0 + x1) / 2} {y} T{x1} {y - 4} L{x1} {y + 24} L{x0} {y + 24}Z"
    return P(d, GRAVEL, "none", 0) + "".join(circ(x0 + 10 + 17 * k, y + 8 + (k * 7) % 14, 1.8, GRAVEL_S) for k in range(int((x1 - x0) / 17)))
def rock(x, y, k=1.0):
    return P(f"M{x - 30 * k} {y} Q{x - 28 * k} {y - 28 * k} {x} {y - 30 * k} Q{x + 26 * k} {y - 30 * k} {x + 30 * k} {y}Z", "#94a3b8", "#475569", 2.5) + P(f"M{x - 12 * k} {y - 18 * k} Q{x} {y - 26 * k} {x + 10 * k} {y - 20 * k}", "none", "#cbd5e1", 3)
glass = lambda x: P(f"M{x} 98 L{x + 16} 86 L{x + 210} 86 L{x + 226} 98Z", "#dbeafe", "#64748b", 4) + R(x, 98, 226, 150, "#f0f9ff", "#64748b", 6, 6)
LP = glass(22) + lgrav(28, 242, 218) + rock(84, 222) + P("M158 222 Q188 194 218 222Z", GRAVEL, GRAVEL_S, 1.5) + plant(218, 222, 60) + plant(232, 222, 40, "#15803d")
scoop = ('<g transform="translate(168 34) rotate(104)">' + P("M-30 -28 L30 -28 L23 32 L-23 32Z", "#64748b", "#334155", 3) + R(-33, -33, 66, 9, "#94a3b8", "#334155", 2.5, 3)
         + P("M-27 -30 Q0 -50 27 -30Z", GRAVEL, GRAVEL_S, 2) + P("M30 -16 Q56 -16 56 6 Q56 26 28 22", "none", "#334155", 5) + L(-24, 4, 24, 4, "#94a3b8", 3) + L(-22, 18, 22, 18, "#94a3b8", 3) + "</g>")
import math as _m
gr = ""
for k in range(34):
    t = k / 33
    x = 200 - t * 14 + ((k * 37) % 9 - 4) * (0.5 + 1.6 * t) ; y = 62 + t * 154 + ((k * 13) % 7 - 3)
    gr += circ(round(x, 1), round(y, 1), 2.6 + (k % 3) * 0.5, "#c2b280", GRAVEL_S, 1)
grains = gr
RP = glass(274) + R(280, 150, 214, 92, WATER, "none", 0) + L(280, 150, 494, 150, "#3b82f6", 2.5, "7 4") + lgrav(280, 494, 218) + rock(338, 222) + plant(448, 222, 66) + plant(470, 222, 40, "#15803d")
plate = E(392, 226, 40, 7, "#ffffff", "#64748b", 2.5) + E(392, 223, 28, 3.5, "#f1f5f9", "none", 0)
jug = ('<g transform="translate(412 66) rotate(-32)">' + R(-26, -26, 52, 52, "#e0f2fe", "#0369a1", 3, 10) + P("M26 -14 Q46 -12 46 4 Q46 18 26 16", "none", "#0369a1", 4) + R(-26, -30, 28, 6, "#bae6fd", "#0369a1", 2, 2) + "</g>")
stream = P("M378 78 Q374 150 390 218", "none", "#38bdf8", 6) + "".join(circ(x, y, 2.4, "#38bdf8") for x, y in [(370, 214), (412, 212), (364, 204), (418, 202)])
b = [LP, scoop, grains, L(260, 70, 260, 250, "#cbd5e1", 2, "6 5"), RP, plate, jug, stream,
     T(386, 124, "Leave a gap", 12, "middle", True, MUTE) if False else T(454, 122, "Stop a little", 12, "middle", True, "#0369a1"), T(454, 137, "below the rim", 12, "middle", True, "#0369a1"),
     arrow(484, 214, 484, 162, TEAL, 3.5),
     T(135, 272, "Add the rinsed gravel,", 13, "middle", True, INK), T(135, 288, "then the decorations", 13, "middle", True, INK),
     T(385, 272, "Pour water slowly", 13, "middle", True, INK), T(385, 288, "onto a plate", 13, "middle", True, INK)]
res[3] = W(3, "Fill the tank", "Two panels. On the left, rinsed gravel is poured from a scoop into an empty tank with a rock and plants. On the right, water is poured from a jug onto a small plate lying on the gravel, so the gravel stays in place, and the water is stopped a little below the rim of the tank.", b)

# 5 heater and stick filter on the side
stick = (R(398, 84, 22, 24, "#374151", "#111827", 2, 5) + R(400, 108, 18, 118, "#e5e7eb", "#475569", 2.5, 4)
         + "".join(L(404, 118 + 11 * k, 414, 118 + 11 * k, "#94a3b8", 2) for k in range(9))
         + R(380, 96, 20, 8, "#9ca3af", "#475569", 1.5, 3) + circ(430, 130, 5, "#cbd5e1", "#475569", 2) + circ(430, 170, 5, "#cbd5e1", "#475569", 2))
waves = P("M246 97 q7 -9 14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0 t14 0", "none", "#0369a1", 4.5)
foam = "".join(circ(x, 90, r, "#ffffff", "#0369a1", 1.5) for x, r in [(253, 3.5), (281, 4), (309, 3.5), (337, 4)])
spray = "".join(circ(x, y, r, "#e0f2fe", "#0369a1", 1.5) for x, y, r in [(262, 76, 2.5), (272, 68, 2), (292, 74, 2.5), (302, 66, 2), (322, 76, 2.5), (332, 69, 2), (346, 78, 2)])
plume = P("M356 98 Q330 100 318 120 Q306 142 312 166 Q300 140 296 118 Q310 100 356 98Z", "#ffffff", "none", 0).replace('/>', ' opacity="0.45"/>')
def bub(x, y, r):
    return circ(x, y, r, "#f0f9ff", "#0369a1", 2) + circ(x - r * .3, y - r * .3, max(r * .3, 1), "#ffffff")
small = "".join(bub(x, y, r) for x, y, r in [(258, 108, 3), (272, 114, 3.5), (286, 108, 3), (300, 116, 4), (314, 108, 3), (328, 114, 3.5), (342, 108, 3), (264, 124, 3), (292, 126, 3.5), (322, 126, 3), (336, 124, 3)])
big = "".join(bub(x, y, r) for x, y, r in [(280, 142, 7), (306, 152, 8), (330, 138, 6), (290, 168, 6), (316, 170, 5), (270, 160, 5), (342, 162, 5)])
b = [tank(80, 70, 360, 170, 96), plant(120, 222, 54), heater(190, 112, 96), stick, plume, small, big, waves, foam, spray, fish(200, 204, 0.9),
     circ(190, 100, 20, "#ffffff", "#334155", 3), T(190, 106, "25", 15, "middle", True, INK),
     R(360, 91, 40, 10, "#9ca3af", "#475569", 1.5, 3),
     T(318, 200, "Outflow ruffles the surface", 12, "middle", True, "#0369a1"), T(318, 215, "and adds oxygen", 12, "middle", True, "#0369a1")]
# Scale the scene up 1.2x so it fills the card; the labels and caption stay outside the group at normal size.
b = ['<g transform="translate(-52 -24) scale(1.2)">' + "".join(b) + "</g>",
     T(176, 50, "Heater: about 25 °C", 13, "middle", True, INK),
     T(470, 50, "Stick filter on the side", 13, "end", True, INK),
     CAP("Leave the filter running all the time")]
res[5] = W(5, "Fit the filter and heater", "A fish tank with a heater showing 25 degrees Celsius and a slim stick filter clipped to the inside of the right-hand glass. The filter outflow sits at the water surface, making waves, foam and spray on top and bubbles below, which adds oxygen.", b)

# 5b sockets away from the tank, drip loop
cable = "M340 176 L340 160 C300 148 214 168 172 228 C150 262 100 222 92 150"
drops = "".join(drop(x, y, 0.8, "#60a5fa") for x, y in [(150, 252)])
b = [R(14, 60, 28, 240, "#e7e5e4", "none", 0), R(42, 100, 26, 62, "#e7e5e4", "#78716c", 3, 4), R(68, 118, 24, 26, "#fff", "#334155", 3, 5), L(0, 298, 520, 298, "#78716c", 3),
     R(300, 250, 200, 46, "#d6b88a", "#92400e", 3, 3), tank(300, 158, 200, 92, 184), heater(340, 178, 56), L(340, 176, 340, 160, "#111827", 4),
     P(cable, "none", "#111827", 6), P(cable, "none", "#64748b", 3),
     drops, drop(150, 268, 0.8, "#60a5fa"),
     L(0, 0, 0, 0, "#fff", 0),
     L(112, 84, 288, 84, "#0369a1", 2.5, "6 4"), arrow(112, 84, 100, 84, "#0369a1", 3), arrow(288, 84, 300, 84, "#0369a1", 3),
     T(200, 76, "Away from the tank", 13, "middle", True, "#0369a1"),
     T(54, 88, "Socket", 13, "middle", True, INK), T(54, 176, "above the", 12, "middle", True, MUTE) if False else "",
     L(106, 130, 296, 130, "#16a34a", 2, "3 4"), T(230, 124, "Ideally, the socket is higher than the water", 12, "middle", True, GREEN),
     T(112, 288, "Drip loop: water drips off the bottom,", 12, "middle", True, INK) if False else T(186, 256, "Drip loop: water", 12, "start", True, INK), T(186, 270, "drips off here,", 12, "start", True, INK), T(186, 284, "not into the socket", 12, "start", True, INK)]
b = [x for x in b if x]
res["5b"] = W("5b", "Sockets high and away, cables in a loop", "A wall socket mounted high on the left, away from a fish tank on the right. The heater cable runs from the tank down into a low U-shaped loop and then up to the plug, so water running along the cable drips off the bottom of the loop onto the floor instead of reaching the socket. A dotted green line shows the socket is higher than the water.", b)

# 6 nitrogen cycle in a tank (front view)
DK = "#3f3f46"; TEAL_W = "#9ad8df"
def tri(x, y, col, s=13):
    return P(f"M{x} {y - s} L{x + s} {y + s * 0.8} L{x - s} {y + s * 0.8}Z", col, "#1f2937", 2) + T(x, y + s * 0.55, "!", 15, "middle", True, "#ffffff" if col != "#f59e0b" else "#1f2937")
def blob(x, y, ang):
    g = E(0, 0, 17, 10, "#3b82f6", "#1d4ed8", 2) + "".join(L(math.cos(math.radians(t)) * 17, math.sin(math.radians(t)) * 10, math.cos(math.radians(t)) * 23, math.sin(math.radians(t)) * 14, "#1d4ed8", 1.8) for t in range(0, 360, 40)) + circ(-5, -2, 2.4, "#93c5fd") + circ(5, 3, 2.4, "#93c5fd")
    return f'<g transform="translate({x} {y}) rotate({ang})">{g}</g>'
def flake(x, y, r=1):
    return P(f"M{x} {y} q4 -7 11 -3 q4 6 -2 10 q-8 4 -9 -7Z", "#92400e", "#451a03", 1.2)
def sq(x, y):
    return P(f"M{x} {y} q-6 6 0 12 q6 6 0 12", "none", "#78350f", 4.5)
food = ('<g transform="translate(84 80) rotate(40) scale(0.8)">' + R(-46, -17, 74, 34, "#facc15", "#a16207", 3, 5) + R(28, -19, 14, 38, "#92400e", "#451a03", 2.5, 4)
        + '<text x="-8" y="4" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="700" fill="#713f12">FISH FOOD</text></g>')
def pill(x, y, w, t, good=False):
    return R(x - 4, y - 12, w, 18, "#ecfdf5" if good else "#f0fdff", "#16a34a" if good else "#64748b", 1.5 if good else 1, 6) + T(x + 2, y + 1, t, 11.5 if good else 12, "start", True, "#166534" if good else "#0f172a")
side = R(474, 112, 20, 100, "#e5e7eb", "#475569", 2.5, 4) + R(472, 100, 24, 14, "#374151", "#111827", 2, 5) + "".join(L(478, 124 + 10 * k, 490, 124 + 10 * k, "#94a3b8", 2) for k in range(8)) + circ(466, 128, 3.5, "#bfdbfe", "#0369a1", 1.5) + circ(458, 142, 2.5, "#bfdbfe", "#0369a1", 1.5) + circ(462, 118, 2.5, "#bfdbfe", "#0369a1", 1.5)
bucket = ('<g transform="translate(468 74) rotate(228) scale(0.7)">' + P("M-28 -26 L28 -26 L22 30 L-22 30Z", "#38bdf8", "#0369a1", 3) + R(-31, -31, 62, 9, "#bae6fd", "#0369a1", 2.5, 3) + P("M28 -14 Q54 -14 54 6 Q54 24 26 20", "none", "#0369a1", 5) + L(-22, 2, 22, 2, "#7dd3fc", 3) + L(-20, 16, 20, 16, "#7dd3fc", 3) + "</g>")
def ar(x1, y1, x2, y2):
    return arrow(x1, y1, x2, y2, "#ffffff", 9) + arrow(x1, y1, x2, y2, "#0f172a", 5)
# The bucket pours at the top right, left of the filter.
bucket = bucket.replace("translate(468 74)", "translate(420 72)")
def pill2(x, y, w, l1, l2):
    """Two-line green bacteria label (narrower than a one-line one, so the filter fits at the right of the tank)."""
    return R(x, y, w, 34, "#ecfdf5", "#16a34a", 1.5, 6) + T(x + w / 2, y + 15, l1, 12, "middle", True, "#166534") + T(x + w / 2, y + 28, l2, 11.5, "middle", True, "#166534")
TOPFACE = P("M14 94 L34 78 L486 78 L506 94Z", "#cfeef2", DK, 3)
# Stick filter inside the right-hand glass, like step 5. The helpful bacteria grow in it.
filt = (R(449, 113, 15, 8, "#9ca3af", "#475569", 1.5, 3) + R(463, 110, 30, 12, "#374151", "#111827", 2, 4) + R(468, 122, 20, 122, "#e5e7eb", "#475569", 2.5, 4)
        + "".join(L(472, 132 + 10 * k, 484, 132 + 10 * k, "#94a3b8", 2) for k in range(10))
        + "".join(circ(x, y, 2.2, "#22c55e", "#166534", 1) for x, y in [(478, 127), (478, 147), (478, 167), (478, 187), (478, 207), (478, 227)])
        + circ(442, 112, 3, "#bfdbfe", "#0369a1", 1.5) + circ(434, 120, 2.4, "#bfdbfe", "#0369a1", 1.5) + circ(444, 126, 2.2, "#bfdbfe", "#0369a1", 1.5))
# Food flakes that are passing behind the front rim: the rim (y 94 to 108) is drawn AFTER them, so it hides the part that is behind it.
flakes_behind = [flake(88, 80), flake(98, 92), flake(108, 106)]
tank_back = [TOPFACE, R(18, 106, 484, 172, TEAL_W, "none", 0), R(18, 258, 484, 20, "#c28f2c", "none", 0)] + flakes_behind
tank_front = [R(14, 94, 492, 14, DK, "#27272a", 2, 3), R(14, 278, 492, 14, DK, "#27272a", 2, 3),
     R(14, 94, 8, 198, DK, "none", 0), R(498, 94, 8, 198, DK, "none", 0),
     plant(38, 258, 38), plant(50, 258, 26, "#15803d"), plant(424, 258, 40), plant(436, 258, 28, "#15803d"),
     flake(114, 122), flake(98, 138), flake(128, 132), flake(112, 154), flake(136, 150),
     fish(236, 134, 1.2, "#facc15", True), fish(176, 168, 1.0, "#f97316"),
     sq(214, 160), sq(150, 196),
     T(50, 192, "Fish", 19, "middle", True, INK), T(50, 212, "waste", 19, "middle", True, INK),
     ar(34, 112, 40, 164), ar(84, 220, 100, 234),
     tri(80, 246, "#dc2626"), T(100, 250, "Ammonia", 17, "start", True, INK), pill(100, 268, 112, "Extremely toxic"),
     ar(172, 230, 214, 204), pill2(210, 222, 98, "Nitrosomonas", "(bacteria)"),
     tri(238, 186, "#f59e0b"), T(258, 190, "Nitrite", 17, "start", True, INK), pill(258, 208, 78, "Very toxic"),
     ar(312, 186, 331, 167), pill2(346, 176, 88, "Nitrobacter", "(bacteria)"),
     tri(347, 150, "#16a34a"), T(372, 142, "Nitrate", 17, "start", True, INK), pill(372, 160, 76, "Mildly toxic"),
     filt]
# the tank is drawn at 90% so the food bottle and the water jug fit ABOVE its open top
S6, TX6, TY6 = 0.9, 26, 36
G6 = f'<g transform="translate({TX6} {TY6}) scale({S6})">'
# Order: back of the tank, then the water stream, then the front rim on top. The stream is hidden where it passes behind the rim.
stream = P("M403 90 Q405 112 406 144", "none", "#38bdf8", 6) + circ(406, 146, 3, "#38bdf8") + circ(414, 141, 2.2, "#38bdf8")
b = [G6 + "".join(tank_back) + "</g>", stream, G6 + "".join(tank_front) + "</g>", food, bucket,
     ar(338, 156, 338, 98), T(338, 66, "Water", 16, "middle", True, INK), T(338, 84, "changes", 16, "middle", True, INK),
     ar(308, 70, 290, 65), T(246, 66, "Repeat!", 20, "middle", True, INK), ar(206, 64, 152, 76),
     # label under the tank for the filter, with a leader line up to it
     circ(456, 252, 3.5, TEAL, "#ffffff", 1.5), L(456, 254, 456, 309, TEAL, 2),
     T(505, 324, "The filter is where the", 14, "end", True, TEAL), T(505, 341, "good bacteria grow", 14, "end", True, TEAL)]
DESC6 = ("A fish tank showing the nitrogen cycle, with a stick filter on the right-hand side inside the tank. A label under the tank says the filter is where the good bacteria grow. "
         "Fish food and fish waste break down into ammonia, which is extremely toxic. Nitrosomonas bacteria turn the ammonia into nitrite, which is very toxic, and Nitrobacter bacteria turn the nitrite into nitrate, "
         "which is mildly toxic. Water changes remove the nitrate, and then the cycle repeats with more food and waste. The food and the new water pass behind the front rim of the tank.")
(OUT / "cycle-a-new-aquarium-step6.svg").write_text(scene("cycle-a-new-aquarium-step6", "The nitrogen cycle", DESC6, [XDEFS] + b, 6, h=350), encoding="utf-8")
res[6] = ("cycle-a-new-aquarium-step6.svg", DESC6)

# 7 add an ammonia source: a product, or fish food (two small tanks with open tops)
# A small tank is drawn in two parts so things can fall BETWEEN them: the back (open top, water, sand) first, then the falling
# drops and flakes, then the front rim and posts on top, which hides the part of each drop that is passing behind the rim.
def mini_back(x, w=212):
    return P(f"M{x} 132 L{x + 14} 120 L{x + w - 14} 120 L{x + w} 132Z", "#cfeef2", DK, 3) + R(x + 4, 138, w - 8, 82, TEAL_W, "none", 0) + R(x + 4, 206, w - 8, 14, "#c28f2c", "none", 0)
def mini_front(x, w=212):
    return (R(x, 132, w, 10, DK, "#27272a", 2, 3) + R(x, 216, w, 10, DK, "#27272a", 2, 3) + R(x, 132, 6, 94, DK, "none", 0) + R(x + w - 6, 132, 6, 94, DK, "none", 0)
            + plant(x + 26, 206, 32) + plant(x + w - 26, 206, 28, "#15803d"))
dropper = ('<g transform="translate(126 70) scale(0.82)">' + R(-20, -24, 40, 46, "#f1f5f9", "#475569", 3, 7) + R(-14, -12, 28, 20, "#16a34a", "#166534", 2, 3)
           + P("M-20 22 L-8 34 L8 34 L20 22Z", "#cbd5e1", "#475569", 3) + R(-4, 34, 8, 16, "#94a3b8", "#475569", 2, 2) + "</g>")
# the second drop is cut by the front rim (y 132 to 142), so it reads as passing behind it
drops = "".join(circ(126, y, r, "#e0f2fe", "#0369a1", 1.6) for y, r in [(114, 4), (130, 3.8), (156, 3.4), (176, 3)])
shaker = ('<g transform="translate(372 72) rotate(40) scale(0.8)">' + R(-46, -17, 74, 34, "#facc15", "#a16207", 3, 5) + R(28, -19, 14, 38, "#92400e", "#451a03", 2.5, 4)
          + '<text x="-8" y="4" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="700" fill="#713f12">FISH FOOD</text></g>')
b = [mini_back(20), mini_back(288), dropper, drops, shaker, flake(392, 104), flake(404, 122), flake(398, 132), flake(404, 148), flake(392, 168), flake(408, 186),
     mini_front(20), mini_front(288), fish(96, 188, 0.8, "#f97316"), fish(334, 192, 0.8, "#facc15", True),
     circ(260, 176, 22, "#ffffff", INK, 2.5), T(260, 183, "or", 20, "middle", True, INK),
     T(126, 248, "Ammonia product made", 13, "middle", True, INK), T(126, 264, "for fishless cycling", 13, "middle", True, INK),
     T(394, 248, "Fish food", 13, "middle", True, INK), T(394, 264, "(it rots and releases ammonia)", 13, "middle", True, INK),
     T(260, 290, "Add until the test kit reads about 2 ppm", 14, "middle", True, TEAL)]
res[7] = W(7, "Add an ammonia source", "Two small fish tanks side by side with a circle between them that says or. On the left, drops fall from a bottle of ammonia product made for fishless cycling into the open top of the tank. On the right, flakes of fish food fall from a container into the open top of the tank, with a note that the food rots and releases ammonia. A line at the bottom says to add until the test kit reads about 2 ppm.", b)

# 9 typical readings graph
X = lambda w: 80 + 64 * w
Y = lambda v: 240 - v
amm = [(X(0), Y(140)), (X(1), Y(138)), (X(2), Y(104)), (X(3), Y(40)), (X(4), Y(4)), (X(6), Y(0))]
nit = [(X(0), Y(2)), (X(1), Y(10)), (X(2), Y(80)), (X(3), Y(140)), (X(4), Y(80)), (X(4.6), Y(24)), (X(5), Y(6)), (X(5.5), Y(0)), (X(6), Y(0))]
nat = [(X(0), Y(0)), (X(2), Y(4)), (X(3), Y(30)), (X(4), Y(78)), (X(5), Y(110)), (X(6), Y(128))]
axes = L(80, 240, 470, 240, "#334155", 3) + L(80, 240, 80, 86, "#334155", 3) + "".join(T(X(w), 258, str(w), 13, "middle", False, MUTE) for w in range(7)) + T(275, 276, "Weeks", 13, "middle", True, MUTE)
b = [axes, P(smooth(amm), "none", RED, 4), P(smooth(nit), "none", AMBER, 4), P(smooth(nat), "none", GREEN, 4),
     L(X(4.6), 90, X(4.6), 240, TEAL, 2.5, "6 4"), T(X(4.6) + 6, 100, "Cycled", 13, "start", True, TEAL),
     T(96, 78, "Ammonia", 14, "start", True, RED) if False else T(92, 92, "Ammonia", 14, "start", True, RED),
     T(X(3), 84, "Nitrite", 14, "middle", True, AMBER), T(462, 122, "Nitrate", 14, "end", True, GREEN) if False else T(436, 150, "Nitrate", 14, "middle", True, GREEN),
     T(260, 298, "Typical readings. Yours may differ", 12, "middle", False, MUTE)]
res[9] = W(9, "Typical readings while a tank cycles", "A line graph over six weeks. Ammonia starts high and falls to zero by about week four. Nitrite rises to a peak around week three and then falls to zero. Nitrate stays low at first and then climbs steadily. A dashed line marks the point where the tank is cycled.", b)

# 9log step 9: a notebook page with the test results written down over time (an example)
INKPEN = "#1d4ed8"
LOG_ROWS = [("Day 1", "2", "0", "0"), ("Day 3", "2", "0", "0"), ("Day 6", "1", "0.5", "5"), ("Day 8", "0.5", "2", "10"), ("Day 11", "0", "2", "20")]
CX = [140, 226, 318, 410]
page = R(74, 46, 396, 244, "#fffef7", "#94a3b8", 2.5, 8)
rings = "".join(circ(74, 64 + 34 * k, 6, "#e2e8f0", "#64748b", 2) for k in range(7))
head = (T(CX[0], 76, "Day", 15, "middle", True, INK) + T(CX[1], 76, "Ammonia", 15, "middle", True, RED) + T(CX[2], 76, "Nitrite", 15, "middle", True, AMBER) + T(CX[3], 76, "Nitrate", 15, "middle", True, GREEN)
        + "".join(T(x, 91, "ppm", 11, "middle", True, MUTE) for x in CX[1:]) + L(92, 100, 452, 100, "#64748b", 2.5))
rows = ""
for i, r in enumerate(LOG_ROWS):
    y = 124 + 28 * i
    rows += "".join(T(x, y, v, 16, "middle", True, INKPEN) for x, v in zip(CX, r))
    if i < len(LOG_ROWS) - 1:
        rows += L(92, y + 11, 452, y + 11, "#cbd5e1", 1.5)
pencil = ('<g transform="translate(498 180) rotate(-14)">' + R(-6, -62, 12, 96, "#facc15", "#a16207", 2, 2) + R(-6, -70, 12, 9, "#94a3b8", "#475569", 1.5, 2) + R(-6, -80, 12, 11, "#f9a8d4", "#9d174d", 2, 4)
          + P("M-6 34 L0 56 L6 34Z", "#fde7c0", "#a16207", 2) + P("M-2 48 L0 56 L2 48Z", "#334155", "#334155", 1) + "</g>")
time_arrow = arrow(40, 104, 40, 258, TEAL, 3.5) + f'<g transform="translate(22 181) rotate(-90)">' + T(0, 0, "Time", 13, "middle", True, TEAL) + "</g>"
b = [page, rings, head, rows, time_arrow, pencil, T(272, 272, "Write the day and all three readings each time", 12.5, "middle", True, MUTE)]
res["9log"] = W("9log", "Write your results down", "A notebook page with a table of test results written in pen, one row for each test, from top to bottom over time. The columns are the day and then ammonia, nitrite and nitrate in parts per million. "
                "Day 1 reads ammonia 2, nitrite 0, nitrate 0. Day 3 reads 2, 0, 0. Day 6 reads 1, 0.5, 5. Day 8 reads 0.5, 2, 10. Day 11 reads 0, 2, 20. An arrow beside the page points down and is labelled time, and a pencil lies beside the page. "
                "These numbers are only an example.", b)

# 11 cycled: tubes
b = [test_tube(110, 80, 110, "#d9f99d"), T(110, 250, "Ammonia", 16, "middle", True, INK), T(110, 268, "0", 15, "middle", True, GREEN),
     test_tube(260, 80, 110, "#fbcfe8"), T(260, 250, "Nitrite", 16, "middle", True, INK), T(260, 268, "0", 15, "middle", True, GREEN),
     test_tube(410, 80, 110, "#fdba74"), T(410, 250, "Nitrate", 16, "middle", True, INK), T(410, 268, "present", 15, "middle", True, GREEN),
     T(260, 292, "Colours differ between kits: use the chart that came with yours", 12, "middle", False, MUTE)]
res[11] = W(11, "The tank is cycled", "Three test tubes with coloured liquid labelled ammonia, nitrite and nitrate. Ammonia reads 0, nitrite reads 0 and nitrate is present, which means the tank is cycled.", b)

save_alts("cycle_alts.json", res)
