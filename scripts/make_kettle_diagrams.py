"""Descale-a-kettle diagrams (v117). Writes images/descale-kettle*.svg and scripts/kettle_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *

W = writer("descale-kettle")
res = {}
ST = "url(#gl-steel)"


def kettle(cx, by, w=130, h=120, cut=False, level=0.0, liquid="#bae6fd", scale=0.0, lid_open=False, base=True, bubbles_n=0, rot=0):
    """Kettle standing on its base. cut=True shows the inside. level = fraction full. scale = 0..1 thickness of limescale."""
    tl, tr = cx - w * 0.33, cx + w * 0.33
    o = ""
    if base:
        o += R(cx - w / 2 - 8, by, w + 16, 10, "#334155", "#0f172a", 1.5, 3)
    # spout and handle
    o += poly([(tl, by - h + 2), (tl - 34, by - h - 8), (tl - 30, by - h + 8), (tl + 2, by - h + 26)], ST, "#475569", 2)
    o += P(f"M{tr - 2} {by - h + 14} C{tr + 46} {by - h + 4} {tr + 52} {by - 26} {cx + w * 0.44} {by - 22}", "none", "#1e293b", 9)
    # body
    body = [(cx - w / 2, by), (cx + w / 2, by), (tr, by - h), (tl, by - h)]
    if cut:
        o += poly(body, "#f8fafc", "#475569", 2.5)
        ins = [(cx - w / 2 + 9, by - 9), (cx + w / 2 - 9, by - 9), (tr - 6, by - h + 6), (tl + 6, by - h + 6)]
        o += poly(ins, "#ffffff", "#cbd5e1", 1.5)
        if level:
            ly = by - 9 - (h - 15) * level
            f = (ly - (by - h + 6)) / (h - 15)  # not exact; widen with interpolation
            lw = (w / 2 - 9) - (w / 2 - 9 - (w * 0.33 - 6)) * ((by - 9 - ly) / (h - 15))
            o += poly([(cx - w / 2 + 9, by - 9), (cx + w / 2 - 9, by - 9), (cx + lw, ly), (cx - lw, ly)], liquid, "#38bdf8", 1.5, 0.85)
        if scale:
            t = 5 + 12 * scale
            o += R(cx - w / 2 + 9, by - 9 - t, w - 18, t, "#e7e5e4", "#a8a29e", 1.5, 3)
            for i in range(6):
                o += f'<circle cx="{cx - w / 2 + 22 + i * (w - 44) / 5:.0f}" cy="{by - 9 - t + 4 + (i % 2) * 3}" r="{3 + (i % 3)}" fill="#d6d3d1" stroke="#a8a29e" stroke-width="1"/>'
    else:
        o += poly(body, ST, "#475569", 2.5)
        o += f'<path d="M{cx - w * 0.3} {by - 12} L{cx - w * 0.22} {by - h + 22}" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity=".6"/>'
    # lid
    if lid_open:
        o += f'<g transform="rotate(-24 {tl + 4} {by - h - 4})">' + R(tl - 2, by - h - 12, tr - tl + 4, 10, ST, "#475569", 2, 3) + '</g>'
    else:
        o += R(tl - 3, by - h - 10, tr - tl + 6, 10, ST, "#475569", 2, 3) + f'<circle cx="{cx}" cy="{by - h - 14}" r="5" fill="#1e293b"/>'
    for i in range(bubbles_n):
        o += f'<circle cx="{cx - 30 + i * 22}" cy="{by - 30 - (i % 2) * 26}" r="{4 + i % 3}" fill="#fff" stroke="#38bdf8" stroke-width="1.5"/>'
    if rot:
        o = f'<g transform="rotate({rot} {cx} {by})">{o}</g>'
    return o


def plug_socket(x, y):
    return R(x, y - 24, 44, 48, "#f8fafc", "#475569", 2.5, 6) + R(x + 11, y - 12, 8, 8, "#0f172a") + R(x + 25, y - 12, 8, 8, "#0f172a") + R(x + 18, y + 2, 8, 8, "#0f172a")


# 1 unplug and cool
b = [R(20, 238, 480, 10, "url(#k-wood)", "#8a5a25", 1.5, 3),
     kettle(130, 232, 120, 110), P("M130 242 C130 262 250 262 300 236", "none", "#1e293b", 4),
     R(300, 222, 44, 28, "#1e293b", "#0f172a", 2, 4), R(344, 230, 18, 4, "#94a3b8"), R(344, 240, 18, 4, "#94a3b8"),
     arrow(360, 236, 330, 236, TEAL, 4) if False else arrow(372, 150, 410, 150, TEAL, 4) if False else "",
     plug_socket(440, 150), arrow(335, 190, 395, 190, TEAL, 4), T(365, 175, "Pull out", 14, "middle", True, TEAL),
     cross(462, 214, RED) if False else "",
     T(130, 275, "Cold to the touch", 14, "middle", True, GREEN), tick(60, 266) if False else "",
     lab(322, 236, 322, 212, "Plug", "middle") if False else T(322, 214, "Plug", 14, "middle", True, INK),
     T(462, 128, "Wall socket", 13, "middle", True, MUTE)]
res[1] = W(1, "Unplug and let it cool", "A kettle on its base with the cord leading to a plug. An arrow shows the plug being pulled out of the wall socket. A note says the kettle must be cold to the touch.", b)

# 2 look for limescale
b = [kettle(330, 250, 190, 150, cut=True, scale=1, lid_open=True),
     lab(290, 234, 170, 190, ["Limescale: white or", "grey crust, thickest", "on the bottom"], "end", color=TEAL),
     lab(120, 242, 100, 280, ["Heating element is under here"], "start") if False else ""]
res[2] = W(2, "Look for limescale", "A cut-open kettle with its lid lifted. A thick white and grey crust of limescale covers the bottom inside, labelled as limescale.", b)

# 4 mix and fill
b = [kettle(290, 252, 170, 150, cut=True, level=0.5), dashed(215, 118, 450, 118, RED, 2), T(456, 123, "MAX", 14, "start", True, RED),
     dashed(215, 176, 450, 176, TEAL, 2), T(456, 181, "Half", 14, "start", True, TEAL),
     # two jugs
     R(40, 108, 56, 90, "#fde68a", "#a16207", 2.5, 10), R(48, 134, 40, 30, "#fff", "#a16207", 1.5, 2), T(68, 154, "Vinegar", 10, "middle", True, "#a16207"),
     R(60, 98, 16, 12, "#a16207", "#78350f", 1.5, 2), T(68, 224, "1 part", 14, "middle", True, INK), T(68, 242, "white vinegar", 13, "middle", False, INK),
     R(120, 120, 60, 78, "#bae6fd", "#0369a1", 2.5, 10), T(150, 224, "1 part", 14, "middle", True, INK), T(150, 242, "water", 13, "middle", False, INK),
     T(104, 168, "+", 30, "middle", True, TEAL)]
res[4] = W(4, "Mix and fill", "Left: a bottle of white vinegar and a jug of water, labelled one part each. Right: a cut-open kettle filled half way with the mixture, well below the MAX line.", b)

# 5 boil
b = [kettle(210, 250, 170, 150, cut=True, level=0.5, bubbles_n=3), steam(230, 82, 3, 34, 0.7),
     arrow(370, 120, 370, 150, TEAL, 4) if False else "",
     R(340, 140, 140, 70, "#f0fdf4", GREEN, 2.5, 10), T(410, 166, "Click! Switch it", 14, "middle", True, GREEN), T(410, 188, "off at the wall", 14, "middle", True, GREEN),
     T(410, 250, "Vinegar smells strong:", 13, "middle", False, MUTE), T(410, 268, "open a window", 13, "middle", False, MUTE)]
res[5] = W(5, "Boil, then switch off", "A cut-open kettle with a half-full mixture bubbling and steam rising. A note says to switch it off at the wall when it clicks off, and to open a window because of the vinegar smell.", b)

# 6 wait an hour
b = [kettle(160, 250, 150, 130, cut=True, level=0.5, scale=0.6), clock(370, 150, 66, 60, "1 hour", 0) if False else clock(370, 150, 60, minutes=60),
     T(370, 240, "Leave it for 1 hour", 15, "middle", True, TEAL), T(370, 262, "The acid softens the scale", 13, "middle", False, MUTE)]
res[6] = W(6, "Leave it for an hour", "A kettle full of vinegar mixture with limescale on the bottom and a clock showing one hour passing, with a note that the acid softens the scale.", b)

# 7 pour away
b = [R(30, 205, 170, 60, "#e2e8f0", "#64748b", 2.5, 8), R(42, 217, 146, 42, "#cbd5e1", "#94a3b8", 1.5, 6),
     kettle(360, 198, 120, 110, level=0.0, base=False, rot=-38),
     '<path d="M228 154 Q196 156 170 232" fill="none" stroke="#38bdf8" stroke-width="7" stroke-linecap="round"/>',
     T(115, 196, "Sink", 15, "middle", True, MUTE), T(330, 262, "Still hot: pour slowly,", 14, "middle", True, RED), T(330, 280, "spout pointing away from you", 14, "middle", True, RED)]
res[7] = W(7, "Pour it away", "A kettle tilted to pour the used mixture slowly down a sink, with a warning that the liquid is still hot and to point the spout away from yourself.", b)

# 8 scrub the scale
b = [E(220, 170, 150, 70, "#cbd5e1", "#475569", 3), E(220, 170, 130, 56, "#94a3b8", "#475569", 2)]
for i, (dx, dy, r) in enumerate([(-70, 8, 14), (-30, -20, 11), (30, 18, 15), (60, -12, 10), (0, 30, 12), (-40, 34, 9)]):
    b.append(f'<circle cx="{220 + dx}" cy="{170 + dy}" r="{r}" fill="#e7e5e4" stroke="#a8a29e" stroke-width="1.5"/>')
b += ['<g transform="rotate(-18 250 150)">' + R(210, 120, 90, 46, "#ffffff", "#94a3b8", 2.5, 14) + L(222, 148, 288, 148, "#cbd5e1", 1.5) + '</g>',
      arrow(190, 195, 160, 205, TEAL, 3) if False else "",
      T(220, 262, "Inside bottom: wipe gently with a soft cloth", 14, "middle", True, INK),
      R(390, 100, 100, 100, "#fef2f2", RED, 2.5, 10), L(410, 118, 470, 182, "#475569", 6), L(404, 130, 424, 112, "#94a3b8", 8), cross(440, 150, RED),
      T(440, 222, "Nothing metal", 14, "middle", True, RED), T(440, 240, "on the element", 14, "middle", True, RED)]
res[8] = W(8, "Loosen what is left", "Looking down into the bottom of the kettle, a soft cloth wipes the heating element and remaining flakes of limescale. A box on the right shows a metal tool crossed out.", b)

# 9 spout filter
b = [kettle(150, 250, 140, 120, cut=False), L(60, 160, 60, 160, "#000", 0),
     R(16, 150, 40, 36, "#e5e7eb", "#475569", 2, 5),
     arrow(60, 166, 40, 166, TEAL, 4) if False else "",
     arrow(120, 140, 80, 168, TEAL, 3),
     zoom_ring(375, 150, 78, R(300, 70, 150, 160, "#cbd5e1") + "".join(L(310, 90 + i * 14, 440, 90 + i * 14, "#475569", 2) for i in range(10)) + "".join(L(318 + i * 14, 80, 318 + i * 14, 222, "#475569", 2) for i in range(10)) + ''.join(f'<circle cx="{340 + i * 24}" cy="{120 + (i % 2) * 40}" r="9" fill="#e7e5e4" stroke="#a8a29e" stroke-width="2"/>' for i in range(5)), "Mesh filter with scale"),
     T(150, 286, "Lift the filter out of the spout", 14, "middle", True, INK)]
res[9] = W(9, "Clean the spout filter", "A kettle with its spout filter being lifted out. A magnified circle shows the mesh filter with white flakes of limescale trapped in it.", b)

# 10 rinse twice
b = [kettle(130, 232, 110, 100, cut=True, level=0.7, bubbles_n=2), steam(100, 108, 2, 30, 0.7),
     kettle(330, 232, 110, 100, cut=True, level=0.7, bubbles_n=2), steam(300, 108, 2, 30, 0.7),
     badge(130, 262, 1), badge(330, 262, 2), T(130, 285, "Fresh water, boil, pour away", 13, "middle", True, INK), T(330, 285, "Then do it once more", 13, "middle", True, INK),
     arrow(200, 150, 260, 150, TEAL, 4)]
res[10] = W(10, "Rinse out the vinegar", "Two cut-open kettles of fresh water boiling, marked one and two, showing that fresh water is boiled and poured away twice to clear the vinegar taste.", b)

# 11 wipe outside
b = [R(20, 238, 480, 10, "url(#k-wood)", "#8a5a25", 1.5, 3), kettle(170, 232, 130, 120, lid_open=False),
     '<g transform="rotate(-8 170 150)">' + R(120, 128, 90, 50, "#ffffff", "#94a3b8", 2.5, 16) + '</g>',
     R(322, 138, 170, 90, "#fef2f2", RED, 2.5, 10), '<path d="M407 160 C395 180 395 192 407 192 C419 192 419 180 407 160Z" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>', cross(407, 176, RED) if False else "",
     L(385, 150, 430, 200, RED, 6), L(385, 200, 430, 150, RED, 6),
     T(407, 218, "Keep base and plug dry", 13, "middle", True, RED), arrow(212, 262, 212, 262, TEAL, 0) if False else "",
     T(170, 276, "Wipe only the kettle body", 14, "middle", True, INK)]
res[11] = W(11, "Wipe the outside", "A damp cloth wiping the outside of a kettle on its base. A red box on the right shows a water drop crossed out with a note to keep the base and plug dry.", b)

# main: before and after
b = [kettle(135, 262, 150, 150, cut=True, level=0, scale=1, lid_open=True), kettle(385, 262, 150, 150, cut=True, level=0, scale=0, lid_open=True),
     T(135, 288, "Before: limescale", 15, "middle", True, RED), T(385, 288, "After: clean", 15, "middle", True, GREEN), tick(385, 40) if False else "",
     T(260, 150, "→", 40, "middle", True, TEAL)]
res[0] = W(0, "Descale a kettle", "Two cut-open kettles side by side. On the left the bottom is covered in thick limescale. On the right the inside is clean and shiny.", b)

save_alts("kettle_alts.json", res)
