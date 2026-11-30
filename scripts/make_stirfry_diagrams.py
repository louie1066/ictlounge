"""make-a-vegetable-stir-fry diagrams (v136). Writes images/make-a-vegetable-stir-fry*.svg and scripts/stirfry_alts.json.
Diagram steps (16-step list in rows_batch9.py): 3 carrot slices, 5 pepper, 10 layout, 11 oil shimmer, 12 stir, 15 sauce."""
import sys
import math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cooklib import *  # noqa

_W = writer("make-a-vegetable-stir-fry")
W = lambda n, t, d, b, *_: _W(n, t, d, b)
res = {}
SAUCE = "#7c4a1a"

# ---- 0 main ----
glaze = lambda cx, cy: E(cx - 3, cy - 3, 3, 2, "#ffffff", "none", 0, 0, .7)
pan_veg = ("".join(carrot_slice(cx, cy, 11) + glaze(cx, cy) for cx, cy in [(150, 112), (214, 100), (236, 150), (176, 186), (130, 150)])
           + broccoli(180, 130, 15) + broccoli(214, 196, 14) + broccoli(120, 112, 13) + broccoli(246, 112, 13)
           + "".join(pepper_strip(cx, cy, 9, 30, a) for cx, cy, a in [(158, 156, 70), (206, 150, -30), (190, 90, 20), (250, 176, 60)])
           + "".join(mushroom(cx, cy, 11) for cx, cy in [(130, 184), (228, 128), (160, 205)]))
bowl_veg = ("".join(carrot_slice(cx, cy, 8) for cx, cy in [(420, 128), (452, 136), (430, 168)]) + broccoli(440, 150, 12) + broccoli(410, 150, 10)
            + "".join(pepper_strip(cx, cy, 7, 22, a) for cx, cy, a in [(462, 162, 60), (448, 118, 20)]))
b = [E(190, 150, 104, 104, "url(#k-dark)", "#0f172a", 3), E(190, 150, 92, 92, "#475569", "#1e293b", 2), R(14, 143, 90, 14, "url(#k-dark)", "#0f172a", 2, 7),
     pan_veg, spoon(262, 70, 56, 50),
     E(436, 148, 76, 76, "url(#k-ceramic)", "#94a3b8", 3), E(436, 148, 62, 62, "#ffffff", "#cbd5e1", 1.5),
     "".join(E(396 + (i * 29) % 80, 112 + (i * 37) % 74, 3, 2, "#e2e8f0", "none", 0) for i in range(24)), bowl_veg,
     arrow(304, 150, 352, 150, TEAL, 4),
     T(190, 278, "Hot pan, keep it moving", 14, "middle", True, INK), T(436, 278, "Serve at once", 14, "middle", True, INK)]
res[0] = W(0, "A quick vegetable stir-fry", "A frying pan seen from above full of stir-fried carrot slices, broccoli, red pepper strips and mushrooms with a wooden spoon. A teal arrow points to a bowl of rice topped with the stir-fry.", b)

# ---- 3 carrot slices ----
carrot = (P("M72 100 Q50 124 72 148 L262 128 Q276 124 262 120Z", "#f97316", "#c2410c", 2.5) + E(54, 124, 9, 12, "#16a34a", "#166534", 1.5)
          + "".join(L(110 + i * 38, 112 + i * (-1), 114 + i * 38, 120, "#c2410c", 1.5) for i in range(4)))
slices = "".join(carrot_slice(58 + i * 50, 200, 21) for i in range(6))
ring = zoom_ring(430, 140, 70,
                 R(374, 112, 84, 26, "#f97316", "#c2410c", 2.5, 6) + R(374, 138, 84, 26, "#fb923c", "#c2410c", 2.5, 6)
                 + vdim(476, 112, 138), "3 mm thick (1/8 inch)")
b = [R(24, 58, 322, 202, "url(#k-woodh)", "#8a5a25", 2.5, 14), carrot, slices, ring,
     T(430, 254, "", 1), cap("Thin slices cook quickly and evenly", 284)]
res[3] = W(3, "Slice the carrot thinly", "A chopping board seen from above with a peeled carrot and a row of round orange slices. A magnifier circle on the right shows two slices side-on with an arrow marking a thickness of about 3 millimetres, one eighth of an inch.", b)

# ---- 5 pepper ----
half = (blob(124, 130, 78, 62, 5, "url(#k-cranb)", "#7f1d1d", 3, .05, 9) + blob(124, 132, 60, 46, 6, "#fff6d5", "#e8d9a0", 2, .05, 9)
        + "".join(L(124, 132, 124 + 56 * math.cos(math.radians(a)), 132 + 42 * math.sin(math.radians(a)), "#ffffff", 3) for a in (20, 140, 260))
        + "".join(E(108 + (i * 17) % 40, 118 + (i * 13) % 34, 4, 3, "#fde68a", "#d6b45a", 1) for i in range(9)))
strips = "".join(R(272 + i * 34, 80, 24, 110, "url(#k-cranb)", "#7f1d1d", 2, 5) for i in range(6))
b = [R(24, 56, 472, 198, "url(#k-woodh)", "#8a5a25", 2.5, 14), half, strips,
     T(124, 226, "Pull out the seeds", 14, "middle", True, INK), T(124, 243, "and the white inside", 14, "middle", True, INK),
     hdim(272, 296, 206), T(284, 226, "1 cm", 13, "middle", True, TEAL), T(284, 242, "(1/2 inch)", 13, "middle", True, TEAL),
     arrow(214, 130, 262, 130, TEAL, 3.5)]
res[5] = W(5, "Prepare the pepper", "A chopping board seen from above. On the left half a red pepper with the seeds and white inside, marked to be pulled out. On the right six red strips about 1 centimetre wide, half an inch, with a double-headed arrow marking the width.", b)

# ---- 10 layout ----
def bowl_top(cx, cy, r, inner):
    return E(cx, cy, r, r, "url(#k-ceramic)", "#94a3b8", 3) + E(cx, cy, r - 8, r - 8, "#f8fafc", "#cbd5e1", 1.5) + inner

b1 = bowl_top(80, 92, 40, "".join(carrot_slice(64 + i * 16, 86 + (i % 2) * 8, 8) for i in range(3)) + broccoli(70, 104, 10) + broccoli(94, 100, 10))
b2 = bowl_top(80, 202, 40, "".join(pepper_strip(62 + i * 11, 198, 7, 26, 15) for i in range(4)) + "".join(mushroom(66 + i * 18, 214, 8) for i in range(3)))
b3 = bowl_top(440, 92, 40, "".join(E(425 + i * 12, 88 + (i % 2) * 10, 6, 5, "#fff7e6", "#d6b45a", 1.5) for i in range(4)) + blob(452, 108, 9, 6, 3, "#e7c58d", "#a16207", 1.5))
b4 = bowl_top(440, 202, 40, E(440, 202, 28, 28, SAUCE, "#5a3512", 1.5) + E(430, 192, 8, 4, "#a8703a", "none", 0))
panw = (E(260, 150, 70, 70, "url(#k-dark)", "#0f172a", 3) + E(260, 150, 58, 58, "#475569", "#1e293b", 2)
        + R(246, 218, 28, 44, "url(#k-dark)", "#0f172a", 2, 8))
b = [panw, b1, b2, b3, b4, badge(34, 56, 1), badge(34, 166, 2), badge(398, 56, 3), badge(398, 166, 4),
     T(80, 152, "Carrot, broccoli", 13, "middle", True, INK), T(80, 262, "Pepper, mushrooms", 13, "middle", True, INK),
     T(440, 152, "Garlic, ginger", 13, "middle", True, INK), T(440, 262, "Sauce", 13, "middle", True, INK),
     T(260, 150, "Pan", 15, "middle", True, "#ffffff"), T(260, 288, "In the order they go in", 13, "middle", False, MUTE),
     arrow(126, 100, 190, 128, TEAL, 3), arrow(126, 194, 190, 172, TEAL, 3), arrow(394, 100, 330, 128, TEAL, 3), arrow(394, 194, 330, 172, TEAL, 3)]
res[10] = W(10, "Line everything up", "A pan on the hob seen from above, in the middle, with four bowls around it, each with an arrow towards the pan. Bowl 1 has carrot and broccoli, bowl 2 pepper and mushrooms, bowl 3 garlic and ginger, bowl 4 the sauce. They are numbered in the order they go in.", b)

# ---- 11 oil ----
def oilpan(x, kind):
    pan = hobpot(x, 104, 132, 36, .3, "url(#k-butter)", "", False, {"cold": 1, "ok": 3, "hot": 5}[kind], 14, 0, False)
    wave = ""
    if kind == "ok":
        wave = P(f"M{x + 14} 133 q9 -6 18 0 t18 0 t18 0 t18 0 t18 0", "none", "#d97706", 2.5)
        wave += "".join(P(f"M{x + 30 + i * 36} 98 q-6 -9 0 -17 q6 -9 0 -17", "none", "#f59e0b", 2.5, .8) for i in range(3))
    if kind == "hot":
        wave = "".join(P(f"M{x + 26 + i * 40} 98 q-9 -16 0 -30 q9 -14 0 -28", "none", "#475569", 4, .75) for i in range(3))
    return wave and (pan + wave) or pan

b = [oilpan(24, "cold"), oilpan(194, "ok"), oilpan(364, "hot"),
     cross(90, 206), T(90, 240, "Flat and still", 14, "middle", True, INK), T(90, 258, "too cold: wait", 13, "middle", False, MUTE),
     tick(260, 206), T(260, 240, "Shimmering", 14, "middle", True, GREEN), T(260, 258, "wavy, moves easily: ready", 13, "middle", False, MUTE),
     cross(430, 206), T(430, 240, "Smoking", 14, "middle", True, INK), T(430, 258, "too hot: take it off", 13, "middle", False, MUTE)]
res[11] = W(11, "Is the oil ready?", "Three pans of oil on flames. The left pan has flat still oil on a small flame, marked too cold. The middle pan has rippling shimmering oil, marked with a tick as ready. The right pan has dark smoke rising from the oil on a large flame, marked too hot.", b)

# ---- 12 stir ----
items = ("".join(carrot_slice(cx, cy, 10) for cx, cy in [(150, 118), (196, 104), (236, 128), (170, 168), (222, 178), (258, 160)])
         + broccoli(140, 150, 13) + broccoli(206, 144, 13) + broccoli(246, 112, 12) + broccoli(186, 196, 12))
b = [R(20, 138, 86, 14, "url(#k-dark)", "#0f172a", 2, 7), E(196, 150, 100, 100, "url(#k-dark)", "#0f172a", 3), E(196, 150, 88, 88, "#475569", "#1e293b", 2), items,
     curve_arrow(196, 150, 62, 200, 340, TEAL, 5), spoon(250, 90, 60, -30),
     clock(420, 120, 46, 2, None), T(420, 196, "2 minutes", 16, "middle", True, TEAL),
     T(420, 222, "Keep stirring:", 14, "middle", True, INK), T(420, 240, "move it all the time", 13, "middle", False, MUTE)]
res[12] = W(12, "Keep it moving", "A frying pan seen from above with carrot slices and broccoli. A curved teal arrow shows the vegetables being stirred round with a wooden spoon. A timer dial on the right shows 2 minutes, with the note keep stirring.", b)

# ---- 15 sauce ----
def veg_group(x, coat):
    out = ""
    pts = [(x + 36, 142), (x + 64, 140), (x + 92, 142), (x + 120, 140), (x + 50, 114), (x + 78, 112), (x + 106, 114), (x + 134, 116)]
    for i, (cx, cy) in enumerate(pts):
        if i % 3 == 0:
            out += carrot_slice(cx, cy, 15)
        elif i % 3 == 1:
            out += broccoli(cx, cy, 15)
        else:
            out += pepper_strip(cx, cy, 11, 30, 30)
        if coat:
            out += E(cx, cy, 16, 14, "none", "#7c4a1a", 3) + E(cx - 5, cy - 5, 4, 2.5, "#ffffff", "none", 0, 0, .85)
    return out

pl = pot(10, 66, 170, 112, .2, SAUCE, True, False, 9, veg_group(10, False))
pr = pot(262, 66, 170, 112, .04, SAUCE, True, False, 9, veg_group(262, True))
b = [pl, pr,
     cross(95, 218), T(95, 246, "Just poured", 14, "middle", True, INK), T(95, 264, "thin: runs to the bottom", 13, "middle", False, MUTE),
     tick(347, 218), T(347, 246, "After 1 minute", 14, "middle", True, GREEN), T(347, 264, "thick and shiny: coats the vegetables", 13, "middle", False, MUTE)]
res[15] = W(15, "Watch the sauce thicken", "Two pans of vegetables. On the left the sauce has just been poured in and is thin, running to the bottom of the pan. On the right after one minute the sauce is thick and shiny and coats the vegetables.", b)

save_alts("stirfry_alts.json", res)
