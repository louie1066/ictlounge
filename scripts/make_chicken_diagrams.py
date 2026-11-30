"""bake-juicy-chicken-breasts diagrams (v136). Writes images/bake-juicy-chicken-breasts*.svg and scripts/chicken_alts.json.
Diagram steps (17-step list in rows_batch9.py): 1 oven, 3 pat dry (do not wash), 9 tin and timer, 12 thermometer, 14 cut open."""
import sys
import math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cooklib import *  # noqa

_W = writer("bake-juicy-chicken-breasts")
W = lambda n, t, d, b, *_: _W(n, t, d, b)
res = {}
RAW = "url(#k-pink)"
RAWS = "#d6807f"


def breast(cx, cy, rx=80, ry=34, seed=1, kind="raw", rot=0):
    fill = {"raw": RAW, "baked": "#e8b56a", "pale": "#f3d9a8"}[kind]
    st = {"raw": RAWS, "baked": "#a0612a", "pale": "#b98a4e"}[kind]
    out = blob(cx, cy, rx, ry, seed, fill, st, 2.5, .07, 9)
    if kind == "baked":
        out += E(cx - rx * .15, cy - ry * .2, rx * .55, ry * .3, "#f2cf94", "none", 0, 0, .7)
    out += E(cx - rx * .25, cy - ry * .3, rx * .3, ry * .18, "#ffffff", "none", 0, 0, .35)
    return f'<g transform="rotate({rot} {cx} {cy})">' + out + "</g>" if rot else out


def probe_thermo(tx, ty, ang, length=96, reading="74 °C"):
    """Probe thermometer: tip at (tx, ty); the shaft leaves up and to the right at angle `ang` from vertical."""
    dx, dy = math.sin(math.radians(ang)), -math.cos(math.radians(ang))
    ex, ey = tx + dx * length, ty + dy * length
    cx, cy = ex + dx * 22, ey + dy * 22
    return (L(tx, ty, ex, ey, "#64748b", 5) + E(cx, cy, 26, 26, "#ffffff", LINE, 3)
            + P(f"M{cx - 18} {cy + 6} A19 19 0 0 1 {cx + 18} {cy + 6}", "none", "#cbd5e1", 5) + P(f"M{cx + 4} {cy - 18} A19 19 0 0 1 {cx + 18} {cy + 6}", "none", "#22c55e", 5)
            + L(cx, cy, cx + 12, cy - 8, RED, 3) + E(cx, cy, 3, 3, LINE, "none", 0)
            + T(cx + 36, cy + 6, reading, 16, "start", True, GREEN))


# ---- 0 main ----
shelf = oven(300, 62, 200, 150, 176, None, False)
tinm = tin(322, 154, 156, 22, "", 5, "#f8fafc")
b = [R(14, 200, 250, 14, "url(#k-woodh)", "#8a5a25", 2, 4), breast(120, 168, 92, 36, 2, "raw"),
     "".join(E(70 + (i * 23) % 100, 150 + (i * 11) % 30, 2.4, 1.8, "#c2410c", "none", 0, 0, .9) for i in range(18)),
     arrow(236, 150, 292, 150, TEAL, 4),
     shelf, tinm, breast(376, 152, 36, 16, 3, "baked"), breast(432, 154, 36, 16, 4, "baked"),
     T(135, 242, "Season both sides", 14, "middle", True, INK), T(400, 242, "200 °C (400 °F)", 14, "middle", True, INK),
     clock(70, 96, 0, None) if False else "",
     T(260, 284, "Bake until 74 °C (165 °F) in the middle", 15, "middle", True, GREEN)]
res[0] = W(0, "Baked juicy chicken breasts", "A seasoned raw chicken breast on a chopping board on the left. A teal arrow leads to an oven on the right with a baking tin on the shelf holding two golden baked chicken breasts. A caption says bake until 74 degrees Celsius, 165 degrees Fahrenheit, in the middle.", [x for x in b if x])

# ---- 1 oven ----
res[1] = W(1, "Heat the oven", "A cut-away oven with the shelf in the middle highlighted. On the right a panel says 200 degrees Celsius, 400 degrees Fahrenheit, or 180 degrees Celsius for a fan oven.",
           oven_card("200 °C", "(400 °F)", "Fan oven: 180 °C", "Shelf in the middle, then heat the oven"))

# ---- 3 pat dry, do not wash ----
paper = ('<g transform="rotate(-8 150 150)">' + R(112, 126, 76, 56, "#ffffff", "#cbd5e1", 2, 4) + L(122, 140, 178, 140, "#e2e8f0", 2) + L(122, 154, 178, 154, "#e2e8f0", 2) + "</g>")
tap = (P("M330 70 H392 Q414 70 414 92 V104 H398 V94 Q398 86 390 86 H330Z", "url(#k-steel)", "#475569", 2.5)
       + "".join(P(f"M{404 + d} 112 L{404 + d * 1.6} 150", "none", "#7cc8f0", 3) for d in (-6, 0, 6)))
splash = "".join(E(x, y, 3.5, 3.5, "#7cc8f0", "#ffffff", 1) for x, y in [(350, 168), (440, 164), (330, 196), (470, 192), (356, 214), (454, 214)])
germs = "".join(E(x, y, 3, 3, RED, "none", 0) for x, y in [(338, 176), (462, 178), (322, 206), (484, 204), (344, 226), (470, 228)])
b = [L(262, 60, 262, 262, "#cbd5e1", 2, "6 6"),
     R(24, 196, 220, 14, "url(#k-woodh)", "#8a5a25", 2, 4), breast(134, 178, 78, 28, 2, "raw"), paper,
     arrow(150, 80, 150, 112, TEAL, 3.5),
     tick(134, 236), T(134, 264, "Pat dry with kitchen paper", 14, "middle", True, GREEN), T(134, 281, "then put the paper in the bin", 12, "middle", False, MUTE),
     tap, breast(400, 188, 58, 22, 6, "raw"), splash, germs,
     cross(400, 236), T(400, 264, "Do not wash it", 14, "middle", True, RED), T(400, 281, "the splashes spread germs", 12, "middle", False, MUTE)]
res[3] = W(3, "Dry it, do not wash it", "Two pictures. On the left a raw chicken breast being patted dry with kitchen paper, marked with a tick. On the right a tap running over a chicken breast with water and germs splashing around, marked with a cross and the words do not wash it.", b)

# ---- 9 tin from above and timer ----
top = [R(24, 60, 300, 196, "url(#k-steel)", "#475569", 3, 16), R(40, 74, 268, 168, "#f8fafc", "#94a3b8", 2, 8),
       breast(100, 158, 52, 32, 7, "raw", -10), breast(244, 152, 52, 32, 8, "raw", 8),
       hdim(156, 190, 156), T(173, 134, "gap", 13, "middle", True, TEAL),
       clock(424, 120, 50, 20, None), T(424, 200, "20 minutes", 17, "middle", True, TEAL), T(424, 222, "then check", 14, "middle", False, INK),
       cap("Chicken in the tin with a gap between the pieces", 284)]
res[9] = W(9, "Into the tin", "A baking tin seen from above with two raw chicken breasts spaced apart, and a double-headed arrow marking the gap between them. On the right a timer dial shows 20 minutes, after which the chicken is checked.", top)

# ---- 12 thermometer ----
slab = (P("M40 252 Q50 206 140 186 Q250 156 330 186 Q372 206 360 252Z", "#e8b56a", "#a0612a", 3) + E(190, 196, 80, 14, "#f2cf94", "none", 0, 0, .7)
        + R(26, 252, 346, 14, "url(#k-steel)", "#475569", 2.5, 4))
b = [slab, probe_thermo(214, 218, 58, 88),
     lab(214, 218, 120, 112, ["Tip in the thickest part,", "not touching the tin"], "middle", INK, 14),
     T(436, 214, "At least", 14, "middle", True, INK), T(436, 234, "74 °C (165 °F)", 15, "middle", True, GREEN), T(436, 254, "for 2 minutes", 14, "middle", True, INK)]
res[12] = W(12, "Check the temperature", "A baked chicken breast on a tin with a probe thermometer pushed in from the side into the thickest part, not touching the tin. The dial reads 74 degrees Celsius. A note says it must read at least 74 degrees Celsius, 165 degrees Fahrenheit, for 2 minutes.", b)

# ---- 14 cut open ----
def cut(cx, pink):
    out = blob(cx, 140, 74, 62, 5, "#e8b56a", "#a0612a", 3, .05, 9) + blob(cx, 142, 56, 44, 6, "#fde8e8" if pink else "#fffaf0", "#e9a5a5" if pink else "#e8dcc0", 2, .05, 8)
    if pink:
        out += blob(cx, 142, 34, 24, 7, "#f7a8a8", "none", 0, .06, 8)
    else:
        out += "".join(E(cx - 30 + i * 20, 160 + (i % 2) * 6, 2.8, 2.4, "#bfe9fd", "#7cc8f0", 1) for i in range(4))
    return out

b = [cut(110, True), cut(380, False), L(245, 60, 245, 262, "#cbd5e1", 2, "6 6"),
     cross(110, 236), T(110, 266, "Pink inside", 14, "middle", True, RED), T(110, 283, "back in for 3 minutes", 12, "middle", False, MUTE),
     tick(380, 236), T(380, 266, "White, clear juices", 14, "middle", True, GREEN), T(380, 283, "and the thermometer says 74 °C", 12, "middle", False, MUTE)]
res[14] = W(14, "Cut in to check", "Two chicken breasts cut open. The left one is pink in the middle and has a cross, meaning back in the oven for 3 minutes. The right one is white all through with clear juices and a tick, meaning cooked.", b)

save_alts("chicken_alts.json", res)
