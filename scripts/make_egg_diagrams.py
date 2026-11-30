"""fry-an-egg-sunny-side-up diagrams (v136). Writes images/fry-an-egg-sunny-side-up*.svg and scripts/egg_alts.json.
Diagram steps (14-step list in rows_batch9.py): 2 tap, 3 open over bowl, 6 hob and handle, 7 butter, 8 slide in, 9 white sets, 13 lift."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cooklib import *  # noqa
import math

_W = writer("fry-an-egg-sunny-side-up")
W = lambda n, t, d, b, *_: _W(n, t, d, b)
res = {}
SHELL = "#f3e3c8"
YOLK = "#fbbf24"


def egg_side(cx, cy, rx=40, ry=7, yolk=14):
    """Side view of a fried egg: thin white and a shiny dome of yolk."""
    return (E(cx, cy, rx, ry, "#ffffff", "#cbd5e1", 2)
            + P(f"M{cx - yolk} {cy - 2} Q{cx - yolk} {cy - yolk - 4} {cx} {cy - yolk - 4} Q{cx + yolk} {cy - yolk - 4} {cx + yolk} {cy - 2}Z", YOLK, "#d97706", 2)
            + E(cx - yolk * .35, cy - yolk * .75, yolk * .3, yolk * .18, "#fffbeb", "none", 0))


# ---- 0 main: pan from above then plate ----
pan = (E(200, 150, 104, 104, "url(#k-dark)", "#0f172a", 3) + E(200, 150, 90, 90, "#475569", "#1e293b", 2)
       + '<g transform="rotate(172 200 150)">' + R(298, 143, 90, 14, "url(#k-dark)", "#0f172a", 2, 7) + "</g>")
plate = (E(440, 150, 70, 70, "#ffffff", "#94a3b8", 3) + E(440, 150, 52, 52, "#f8fafc", "#cbd5e1", 2)
         + '<g transform="rotate(-8 440 150)">' + R(404, 124, 72, 52, "url(#k-pastry)", "#a16207", 2.5, 10) + "</g>")
b = [pan, fried_egg(168, 128, 44, 36, "set", 3), fried_egg(230, 176, 44, 36, "set", 5), plate, fried_egg(440, 150, 33, 27, "set", 8),
     arrow(318, 150, 358, 150, TEAL, 4),
     T(200, 275, "Medium-low heat, 2 to 3 minutes", 14, "middle", True, INK), T(440, 275, "Serve at once", 14, "middle", True, INK)]
res[0] = W(0, "Fry an egg, sunny side up", "A frying pan seen from above with two fried eggs with set white and shiny yellow yolks. A teal arrow points to a plate with an egg on toast. Captions say medium-low heat for 2 to 3 minutes, and serve at once.", b)

# ---- 2 tap on a flat surface ----
egg = lambda cx, cy, a: f'<g transform="rotate({a} {cx} {cy})">' + E(cx, cy, 34, 44, SHELL, "#a16207", 3) + "</g>"
crack = lambda cx, cy: P(f"M{cx - 14} {cy + 28} l8 -10 l-6 -10 l9 -10 l-4 -9", "none", "#7c5a2a", 2.5)
bowl_edge = bowl(330, 160, 150, 52, "url(#k-glassg)", .12)
b = [L(268, 60, 268, 262, "#cbd5e1", 2, "6 6"),
     R(30, 196, 220, 12, "url(#k-wood)", "#8a5a25", 1.5, 3), R(30, 208, 220, 6, "#c8d0db", "#94a3b8", 1),
     egg(140, 150, -6), crack(140, 148),
     arrow(140, 58, 140, 98, TEAL, 4), L(112, 198, 102, 190, "#64748b", 2.5), L(168, 198, 178, 190, "#64748b", 2.5),
     tick(140, 236), T(140, 266, "Tap on a flat worktop", 14, "middle", True, GREEN), T(140, 283, "clean crack, no shell pushed in", 12, "middle", False, MUTE),
     bowl_edge, egg(362, 136, 40),
     L(346, 162, 366, 150, "#a16207", 2.5),
     cross(405, 236), T(405, 266, "Not on the bowl edge", 14, "middle", True, RED), T(405, 283, "shell can fall into the egg", 12, "middle", False, MUTE)]
res[2] = W(2, "Tap the egg", "Two pictures. On the left an egg is tapped on a flat worktop and gets a clean crack, marked with a tick. On the right an egg is cracked on the rim of a bowl, marked with a cross, because shell can be pushed into the egg.", b)

# ---- 3 open over the bowl ----
half = lambda cx, cy, a: (f'<g transform="rotate({a} {cx} {cy})">'
                          + P(f"M{cx - 26} {cy} Q{cx - 26} {cy - 40} {cx} {cy - 42} Q{cx + 26} {cy - 40} {cx + 26} {cy}Z", SHELL, "#a16207", 3) + "</g>")
b = [bowl(150, 190, 220, 62, "url(#k-glassg)", .15, "#94a3b8",
          E(260, 214, 64, 9, "#ffffff", "#cbd5e1", 1.5) + E(260, 208, 20, 12, YOLK, "#d97706", 2)),
     half(206, 100, -38), half(314, 100, 38),
     P("M260 100 C228 130 232 176 260 190 C288 176 292 130 260 100Z", "#ffffffee", "#cbd5e1", 2), E(260, 156, 17, 17, YOLK, "#d97706", 2), E(254, 150, 5, 3.5, "#fffbeb", "none", 0),
     arrow(176, 60, 142, 76, TEAL, 3.5), arrow(344, 60, 378, 76, TEAL, 3.5),
     T(130, 120, "Pull the", 14, "middle", True, TEAL), T(130, 137, "halves apart", 14, "middle", True, TEAL),
     lab(360, 160, 392, 176, ["Keep the", "yolk whole"], "start"),
     cap("Open the egg over the small bowl", 282)]
res[3] = W(3, "Open it over the bowl", "An egg held over a clear bowl with the two shell halves pulled apart by teal arrows. The white and a whole yellow yolk drop down into the bowl. A label says to keep the yolk whole.", b)

# ---- 6 hob: pan with handle turned inward, medium-low dial ----
rings = "".join(E(cx, cy, 34, 34, "#334155", "#64748b", 2) + E(cx, cy, 24, 24, "#1e293b", "#475569", 1.5) for cx, cy in [(96, 110), (232, 110), (96, 182), (232, 182)])
pan6 = (E(232, 110, 50, 50, "url(#k-dark)", "#0f172a", 3) + E(232, 110, 40, 40, "#475569", "#1e293b", 2)
        + '<g transform="rotate(151 232 110)">' + R(280, 103, 70, 14, "url(#k-dark)", "#0f172a", 2, 7) + "</g>")
ticks = "".join(L(430 + 56 * math.cos(math.radians(a)), 150 + 56 * math.sin(math.radians(a)), 430 + 64 * math.cos(math.radians(a)), 150 + 64 * math.sin(math.radians(a)), "#64748b", 2.5)
                for a in range(-225, 46, 45))
dial = (E(430, 150, 46, 46, "url(#k-steel)", "#475569", 3) + ticks
        + L(430, 150, 430 + 34 * math.cos(math.radians(-125)), 150 + 34 * math.sin(math.radians(-125)), TEAL, 5)
        + E(430, 150, 6, 6, TEAL, "none", 0)
        + T(388, 226, "Low", 12, "middle", False, MUTE) + T(474, 226, "High", 12, "middle", False, MUTE))
b = [R(24, 60, 296, 170, "#1e293b", "#0f172a", 3, 14), rings, pan6,
     T(172, 254, "Handle turned inward:", 14, "middle", True, INK), T(172, 272, "not over the edge or another ring", 13, "middle", False, MUTE),
     dial, T(430, 252, "Medium-low", 16, "middle", True, TEAL), T(430, 270, "a little below the middle", 12, "middle", False, MUTE)]
res[6] = W(6, "Pan on the hob", "A hob seen from above with four rings. A frying pan sits on the back right ring with its handle turned inward towards the middle of the hob, not over the edge or another ring. On the right a dial points to medium-low, a little below the middle.", b)

# ---- 7 butter: foaming vs brown ----
foam = bubbles(60, 150, 140, 7, 7, 4)
left = hobpot(30, 100, 150, 40, .6, "url(#k-butter)", foam, False, 2, 14, 0, True)
right = hobpot(290, 100, 150, 40, .6, "#92400e", "", False, 4, 18, 0, True)
smoke = "".join(P(f"M{x} 90 q-8 -14 0 -26 q8 -12 0 -24", "none", "#64748b", 3, .7) for x in (330, 365, 400))
b = [left, right, smoke,
     tick(105, 214), T(105, 244, "Gently foaming", 15, "middle", True, GREEN), T(105, 262, "butter is ready", 13, "middle", False, MUTE),
     cross(365, 214), T(365, 244, "Turning brown", 15, "middle", True, RED), T(365, 262, "too hot: take it off the heat", 13, "middle", False, MUTE)]
res[7] = W(7, "Check the butter", "Two frying pans on flames. The left pan has melted butter with gentle foam and a tick, meaning ready. The right pan has dark brown butter with smoke rising and a cross, meaning too hot, so take it off the heat.", b)

# ---- 8 slide the egg in ----
pan8 = pot(150, 196, 350, 40, .3, "url(#k-butter)", False, False, 9, "")
bw = ('<g transform="translate(336 192) rotate(55) translate(-130 0)">'
      + noshadow(bowl(0, 0, 130, 60, "url(#k-ceramic)", .0, "#94a3b8", E(100, 44, 24, 8, "#ffffff", "#cbd5e1", 1.5) + E(96, 36, 11, 9, YOLK, "#d97706", 1.5))) + "</g>")
b = [pan8, egg_side(452, 216, 38, 6, 13), bw,
     egg_side(358, 218, 28, 5, 9), arrow(352, 112, 352, 160, TEAL, 3.5), T(366, 130, "slide it", 13, "start", True, TEAL), T(366, 146, "in gently", 13, "start", True, TEAL),
     R(24, 60, 150, 80, "#fef2f2", RED, 2.5, 12),
     T(99, 86, "Keep your face", 14, "middle", True, RED), T(99, 104, "back: hot fat", 14, "middle", True, RED), T(99, 122, "can spit", 14, "middle", True, RED),
     T(437, 186, "small gap", 13, "middle", True, TEAL), hdim(388, 414, 200),
     cap("Lip of the bowl low, touching the pan", 284)]
res[8] = W(8, "Slide the egg in", "A small bowl tipped so its lip touches the edge of a frying pan, with an egg sliding from the bowl into the butter. A first egg is already in the pan with a small gap. A red note says to keep your face back because hot fat can spit.", b)

# ---- 9 the white sets ----
def potop(cx):
    return E(cx, 140, 72, 72, "url(#k-dark)", "#0f172a", 3) + E(cx, 140, 61, 61, "#475569", "#1e293b", 2)
b = [potop(88), fried_egg(88, 140, 50, 42, "raw", 4), potop(260), fried_egg(260, 140, 50, 42, "setting", 4), potop(432), fried_egg(432, 140, 50, 42, "set", 4),
     arrow(164, 140, 188, 140, TEAL, 3.5), arrow(336, 140, 360, 140, TEAL, 3.5),
     T(88, 242, "Just in", 14, "middle", True, INK), T(88, 260, "white is clear", 13, "middle", False, MUTE),
     T(260, 242, "After 1 minute", 14, "middle", True, INK), T(260, 260, "edges turn white", 13, "middle", False, MUTE),
     T(432, 242, "After 2 to 3 minutes", 14, "middle", True, GREEN), T(432, 260, "all white, yolk shiny", 13, "middle", False, MUTE),
     tick(432, 284, GREEN) if False else ""]
res[9] = W(9, "Watch the white set", "Three frying pans seen from above. First an egg with clear white just put in. Second after one minute, the edges have turned white. Third after two to three minutes, all the white is set and the yolk is shiny.", [x for x in b if x])

# ---- 13 lift with the spatula ----
lift = ('<g transform="rotate(-24 90 202)">' + R(90, 198, 118, 8, "url(#k-steel)", "#475569", 2, 3) + R(204, 200, 100, 6, "url(#k-steelh)", "#475569", 1.5, 3)
        + egg_side(150, 191, 46, 7, 17) + "</g>")
b = [R(30, 232, 470, 12, "url(#k-wood)", "#8a5a25", 1.5, 3),
     pot(30, 172, 200, 46, .2, "url(#k-butter)", False, False, 9, ""), egg_side(190, 205, 30, 5, 10),
     lift,
     E(430, 224, 74, 11, "#ffffff", "#94a3b8", 2.5), E(430, 222, 56, 6, "#f8fafc", "#cbd5e1", 1.5),
     arrow(290, 150, 376, 196, TEAL, 4),
     T(260, 266, "Spatula under the middle,", 14, "middle", True, INK), T(260, 283, "so the yolk is held, not broken", 13, "middle", False, MUTE)]
res[13] = W(13, "Lift it out", "A spatula slid under the middle of a fried egg in a pan, lifting the egg with its yolk held on top. A teal arrow points to a plate on the right where the egg will be served.", b)

save_alts("egg_alts.json", res)
