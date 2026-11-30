"""cook-spaghetti-perfectly diagrams (v136). Writes images/cook-spaghetti-perfectly*.svg and scripts/spaghetti_alts.json.
Diagram steps (13-step list in rows_batch9.py): 1 water, 2 boil, 4 lower in, 7 taste (al dente), 10 drain."""
import sys
import math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cooklib import *  # noqa

_W = writer("cook-spaghetti-perfectly")
W = lambda n, t, d, b, *_: _W(n, t, d, b)
res = {}
PASTA = "#f0cf72"
PASTA_D = "#b8902c"


def strand(x0, y0, x1, y1, bend=10, col=PASTA, w=3.2):
    mx = (x0 + x1) / 2 + bend
    return P(f"M{x0} {y0} Q{mx} {(y0 + y1) / 2} {x1} {y1}", "none", PASTA_D, w + 1.4) + P(f"M{x0} {y0} Q{mx} {(y0 + y1) / 2} {x1} {y1}", "none", col, w)


def nest(cx, cy, rx, ry, n=9, seed=1):
    import random
    r = random.Random(seed)
    out = ""
    for i in range(n):
        a = r.uniform(0, 6.28)
        x0, y0 = cx + rx * math.cos(a), cy + ry * math.sin(a)
        b = a + r.uniform(1.6, 3.0)
        x1, y1 = cx + rx * math.cos(b), cy + ry * math.sin(b)
        out += strand(x0, y0, x1, y1, r.uniform(-18, 18))
    return out


# ---- 0 main ----
steamy = hobpot(40, 96, 150, 100, .62, "url(#k-water)", "", True, 4, 16, 0, True)
dish = (E(420, 200, 74, 18, "#ffffff", "#94a3b8", 2.5) + E(420, 196, 56, 11, "#f8fafc", "#cbd5e1", 1.5)
        + nest(420, 176, 36, 14, 12, 3) + E(420, 168, 24, 11, "#dc2626", "#991b1b", 1.5) + E(414, 164, 7, 3, "#fca5a5", "none", 0))
b = [steamy, steam(100, 90, 3, 34), arrow(262, 170, 330, 170, TEAL, 4), dish,
     T(115, 252, "Rolling boil, salted water", 14, "middle", True, INK), T(420, 252, "Serve at once with sauce", 14, "middle", True, INK),
     cap("Taste it 1 minute early: tender with a small firm dot", 284, GREEN, 14)]
res[0] = W(0, "Cook spaghetti", "A large pan of boiling water on a hob with the lid on and steam rising. A teal arrow points to a plate of spaghetti with red tomato sauce. Captions say rolling boil in salted water, serve at once, and taste it one minute early: tender with a small firm dot.", b)

# ---- 1 water ----
jg = jug(30, 120, 56, 90, "url(#k-water)", .8)
b = [jg, T(58, 232, "2 litres", 14, "middle", True, TEAL), T(58, 248, "(2 quarts)", 13, "middle", False, MUTE),
     arrow(104, 150, 146, 150, TEAL, 3.5),
     pot(160, 78, 170, 132, .6, "url(#k-water)", True, False, 9, ""),
     dashed(160, 118, 330, 118, RED, 2.5),
     T(436, 128, "Never more than", 13, "middle", True, RED), T(436, 146, "three-quarters full", 13, "middle", True, RED),
     cap("Cold water in a large pan", 284)]
res[1] = W(1, "Fill the pan", "A measuring jug with 2 litres of water being poured into a large saucepan. A red dashed line across the pan marks three-quarters full, with a note that the pan should never be more than three-quarters full.", b)

# ---- 2 rolling boil ----
smallb = bubbles(36, 160, 134, 4, 2, 3)
bigb = bubbles(282, 408, 128, 8, 5, 8)
b = [hobpot(24, 92, 150, 80, .62, "url(#k-water)", smallb, False, 2, 14, 0, True),
     hobpot(270, 92, 150, 80, .62, "url(#k-water)", bigb, False, 5, 18, 3, True), spoon(392, 56, 70, 20),
     cross(100, 224), T(100, 252, "Not yet", 14, "middle", True, INK), T(100, 270, "small bubbles", 13, "middle", False, MUTE),
     tick(345, 224), T(345, 252, "Rolling boil", 14, "middle", True, GREEN), T(345, 270, "big bubbles that keep going", 13, "middle", False, MUTE), T(345, 286, "even when you stir", 13, "middle", False, MUTE)]
res[2] = W(2, "Wait for a rolling boil", "Two pans of water on flames. The left pan has a few small bubbles and a cross, marked not yet. The right pan has big bubbles all over, steam, and a wooden spoon in it, with a tick, marked rolling boil, big bubbles that keep going even when you stir.", b)

# ---- 4 lower in and push down ----
strands = "".join(strand(238 + i * 4, 30, 214 + i * 9, 160 + (i % 3) * 8, (i - 4) * 3) for i in range(9))
pan4 = pot(150, 92, 170, 118, .6, "url(#k-water)", True, False, 9, "".join(strand(190 + i * 8, 150, 176 + i * 12, 196, -6) for i in range(7)))
b = [pan4, strands, spoon(322, 30, 40, 38), arrow(272, 44, 272, 84, TEAL, 3.5) if False else "",
     T(432, 164, "Push the rest", 14, "middle", True, TEAL), T(432, 182, "down gently with", 14, "middle", True, TEAL), T(432, 200, "a wooden spoon", 14, "middle", True, TEAL),
     lab(190, 190, 70, 252, ["Ends go in first"], "middle", INK, 14, True), cap("Until all of it is under the water", 284)]
res[4] = W(4, "Lower it in", "A bundle of dry spaghetti held upright with its ends lowered into a pan of boiling water. The ends have softened and curved round the bottom of the pan. A wooden spoon pushes the rest down gently.", [x for x in b if x])

# ---- 7 taste: al dente ----
def cross_sec(cx, core, fill="#f0d98a"):
    out = E(cx, 128, 50, 50, fill, "#a16207", 3)
    if core:
        out += E(cx, 128, core, core, "#fffef5", "#e6d9a8", 1.5)
    return out + E(cx - 16, 106, 10, 5, "#ffffff", "none", 0, 0, .35)

b = [cross_sec(88, 38), cross_sec(260, 9), cross_sec(432, 0, "#e5cb6a"),
     cross(88, 214), T(88, 244, "Hard in the middle", 14, "middle", True, INK), T(88, 262, "cook 1 minute more", 13, "middle", False, MUTE),
     tick(260, 214), T(260, 244, "Small firm dot", 14, "middle", True, GREEN), T(260, 262, "al dente: drain it now", 13, "middle", False, MUTE),
     cross(432, 214), T(432, 244, "No dot, floppy", 14, "middle", True, INK), T(432, 262, "cooked too long", 13, "middle", False, MUTE),
     T(260, 286, "Bite one strand: cut-through view", 12, "middle", False, MUTE)]
res[7] = W(7, "Taste a strand", "Three spaghetti strands cut through. The left one has a big white hard middle with a cross, cook one minute more. The middle one has a small white firm dot with a tick, called al dente, drain it now. The right one has no dot and is floppy, with a cross, cooked too long.", b)

# ---- 10 drain ----
slabs = (R(20, 200, 246, 18, "url(#k-steel)", "#475569", 2.5, 3) + R(414, 200, 86, 18, "url(#k-steel)", "#475569", 2.5, 3)
         + R(266, 204, 148, 56, "#cbd5e1", "#64748b", 2.5, 2) + R(276, 214, 128, 40, "#e2e8f0", "none", 0, 3))
cx = 340
cl = nest(340, 190, 52, 8, 16, 4)
colander2 = (P(f"M{cx - 66} 200 Q{cx - 62} 246 {cx} 248 Q{cx + 62} 246 {cx + 66} 200Z", "url(#k-steel)", "#475569", 2.5)
             + cl + R(cx - 82, 190, 164, 10, "url(#k-steel)", "#475569", 2, 3)
             + "".join(E(cx - 36 + i * 18, 220 + (i % 2) * 9, 2.8, 2.8, "#475569", "none", 0) for i in range(5)))
pan = ('<g transform="translate(164 94) rotate(38) translate(0 -20)">'
       + R(-40, 14, 44, 12, "url(#k-dark)", "#0f172a", 1.5, 6)
       + pot(0, 0, 100, 64, 0, None, False, False, 9, nest(74, 46, 20, 6, 6, 9)) + "</g>")
b = [slabs, pan, colander2,
     P("M256 140 Q282 148 292 184", "none", "#7cc8f0", 6), P("M254 144 Q276 150 284 176", "none", "#bfe9fd", 3),
     steam(330, 160, 3, 44), steam(372, 164, 2, 36),
     T(452, 118, "Hot steam:", 14, "middle", True, RED), T(452, 136, "keep your", 14, "middle", True, RED), T(452, 154, "face back", 14, "middle", True, RED),
     cap("Pour away from your face, in oven gloves", 284)]
res[10] = W(10, "Drain it carefully", "A saucepan tipped to pour cooked spaghetti and water into a colander that rests across a sink. Steam rises from the colander. A red note says hot steam, keep your face back, and a caption says to pour away from your face wearing oven gloves.", b)

save_alts("spaghetti_alts.json", res)
