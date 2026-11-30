"""adjust-bike-saddle-height diagrams (v122). Writes images/adjust-bike-saddle-height*.svg and scripts/saddle_alts.json."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("adjust-bike-saddle-height")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)
SADDLE = "#1f2937"


def saddle_side(cx, cy, ang=0, k=1.0):
    d = "M-46 0 Q-46 -14 -30 -14 L30 -14 Q52 -14 52 -4 Q52 4 40 4 L-30 4 Q-46 4 -46 0 Z"
    return f'<g transform="translate({cx} {cy}) rotate({ang}) scale({k})"><path d="{d}" fill="{SADDLE}" stroke="#0f172a" stroke-width="2"/></g>'


# 0 main
ox, oy = 80, 196
b = [ground(oy + 58), bike_side(ox, oy, 1.0),
     arrow(104, 100, 104, 62, TEAL, 3.5), arrow(120, 62, 120, 100, TEAL, 3.5),
     lab(ox + 83, oy - 109, 232, 54, ["Saddle: raise or lower it", "to fit your leg"], "start"),
     CAP("Set the saddle height with the seat clamp")]
res[0] = W(0, "Adjust the height of a bike saddle", "A bike seen from the side with two arrows beside the saddle showing it can be raised or lowered on its seat post.", b)

# 2 heel on the lowest pedal, leg almost straight
hip = (180, 74); knee = (204, 152); ankle = (206, 236)
b = [L(160, 94, 196, 204, FRAME, 8), circ(196, 204, 22, "none", "#475569", 4), L(196, 204, 196, 260, "#475569", 7), R(176, 258, 64, 9, "#1f2937", "#0f172a", 1.5, 3),
     R(122, 86, 84, 12, SADDLE, "#0f172a", 1.5, 6),
     L(hip[0], hip[1], 170, 54, "#16a34a", 26),
     L(hip[0], hip[1], knee[0], knee[1], "#1e3a8a", 24), L(knee[0], knee[1], ankle[0], ankle[1], "#2563eb", 19),
     circ(hip[0], hip[1], 12, "#1e3a8a", "none"), circ(knee[0], knee[1], 10, "#1e3a8a", "none"),
     P("M196 236 L216 236 L240 252 Q246 258 238 258 L194 258 Z", "#0f766e", "#134e4a", 2),
     lab(240, 262, 300, 244, ["Pedal at its lowest point,", "heel on the pedal"], "start"),
     lab(205, 152, 268, 130, ["Leg almost straight", "(a tiny bend is fine)"], "start"),
     CAP("Sit on the saddle with your heel on the lowest pedal")]
res[2] = W(2, "Check the saddle height with your heel", "A rider sitting on a bike saddle seen from the side. One heel rests on a pedal at its lowest point and the leg above it is almost straight.", b)

# 4 loosen the clamp: bolt or quick-release
def tube_clamp(cx):
    return (R(cx - 18, 78, 36, 110, "url(#gl-steel)", "#475569", 2, 3) + R(cx - 32, 176, 64, 80, "#cbd5e1", "#475569", 2, 3)
            + R(cx - 36, 168, 72, 16, "#475569", "#1e293b", 2, 3) + R(cx - 22, 66, 44, 12, SADDLE, "#0f172a", 1.5, 5))
bolt = (R(cx0 := 166, 169, 22, 10, "#94a3b8", "#475569", 1.5, 2) + hexbolt(192, 174, 8) + L(192, 174, 232, 174, "#334155", 6) + L(232, 174, 232, 126, "#334155", 6)
        + curve_arrow(232, 150, 22, 330, 240, TEAL, 3.5))
lever = (circ(426, 174, 9, "#0f766e", "#134e4a", 2) + L(426, 174, 472, 134, "#0f766e", 9) + L(426, 174, 426, 222, "#94a3b8", 3, "5 4")
         + R(362, 169, 20, 10, "#94a3b8", "#475569", 1.5, 2) if False else "")
lever = (L(390, 174, 426, 174, "#94a3b8", 6) + circ(428, 174, 9, "#0f766e", "#134e4a", 2) + L(428, 174, 474, 134, "#0f766e", 9)
         + L(428, 174, 428, 224, "#94a3b8", 3, "5 4"))
b = [divider(), tube_clamp(130), bolt, tube_clamp(390), lever,
     panel_title(130, 56, "Bolt clamp") if False else "", panel_title(130, 60, "Bolt clamp"), panel_title(390, 60, "Lever clamp"),
     T(130, 278, "Allen key: turn anticlockwise", 13, "middle", True, INK) if False else "",
     T(130, 276, "Turn the Allen key anticlockwise", 13, "middle", False, MUTE), T(130, 291, "one or two turns", 13, "middle", False, MUTE),
     T(390, 276, "Flip the lever out to open it", 13, "middle", False, MUTE), T(390, 291, "(dotted = closed)", 13, "middle", False, MUTE)]
res[4] = W(4, "Loosen the seat clamp", "Two seat clamps on the top of a seat tube. On the left a bolt clamp with an Allen key and an arrow showing it turns anticlockwise to loosen. On the right a quick-release lever flipped out to open, with a dotted line showing where it sits when closed.", b)

# 5 minimum insert mark
def post_panel(cx, bottom, title, good):
    mark = bottom - 40
    post = R(cx - 15, bottom - 150, 30, 150, "url(#gl-steel)", "#475569", 2, 3) + R(cx - 15, mark - 3, 30, 6, RED, "none", 0)
    tube = R(cx - 30, 200, 60, 72, "#cbd5e1cc", "#475569", 2, 3)
    sad = R(cx - 34, bottom - 162, 68, 14, SADDLE, "#0f172a", 1.5, 6)
    return post + sad + tube + panel_title(cx, 60, title, GREEN if good else RED), mark
g, gm = post_panel(120, 270, "Good", True)
bd, bm = post_panel(370, 230, "Bad", False)
b = [divider(), g, bd, tick(56, 110), cross(300, 110),
     lab(135, gm, 164, gm + 2, ["Mark hidden", "in the frame"], "start"),
     lab(385, bm, 414, bm - 6, ["Mark showing", "= too high"], "start"),
     CAP("The red minimum insert mark must stay inside the frame")]
res[5] = W(5, "The minimum insert mark", "Two seat posts shown inside a seat tube. On the left the red minimum insert mark is hidden inside the frame, which is good. On the right the post has been pulled too high so the red mark shows above the frame, which is bad.", b)

# 7 saddle straight along the frame (top view)
def top(cx, ang):
    o = L(cx, 74, cx, 244, FRAME, 8) + L(cx - 34, 84, cx + 34, 84, "#1f2937", 6) + R(cx - 4, 56, 8, 28, TYRE, "none", 0, 3) + R(cx - 4, 238, 8, 34, TYRE, "none", 0, 3)
    o += L(cx, 70, cx, 258, "#94a3b8", 1.5, "6 5")
    sh = "M0 -34 Q-8 -34 -9 -18 L-18 18 Q-20 34 0 34 Q20 34 18 18 L9 -18 Q8 -34 0 -34 Z"
    return o + f'<g transform="translate({cx} 176) rotate({ang})"><path d="{sh}" fill="{SADDLE}" stroke="#0f172a" stroke-width="2"/></g>'
b = [divider(), top(130, 0), top(390, 24), tick(196, 150), cross(456, 150),
     arrow(76, 124, 76, 98, MUTE, 2.5), T(76, 138, "Front", 12, "middle", True, MUTE),
     panel_title(130, 290, "Straight: correct", GREEN), panel_title(390, 290, "Twisted: wrong", RED)]
res[7] = W(7, "Point the saddle straight ahead", "Two bikes seen from above, each with a saddle. On the left the saddle points straight along the frame, which is correct. On the right the saddle is twisted to one side, which is wrong.", b)

# 8 level saddle
def lvl(cx, ang, title, col, good):
    o = L(cx - 62, 150, cx + 62, 150, "#94a3b8", 1.5, "5 5") + R(cx - 6, 150, 12, 96, "url(#gl-steel)", "#475569", 2, 3) + saddle_side(cx, 146, ang, 1.15)
    o += panel_title(cx, 78, title, col)
    return o
b = [lvl(90, -14, "Nose up", RED, False), lvl(260, 0, "Level", GREEN, True), lvl(430, 14, "Nose down", RED, False),
     R(222, 113, 76, 14, "#fde047", "#a16207", 2, 4), R(250, 116, 20, 8, "#fff7ed", "#a16207", 1, 4), circ(260, 120, 3.5, "#16a34a", "none"),
     cross(90, 262), tick(260, 262), cross(430, 262),
     T(260, 100, "", 1), lab(298, 115, 330, 100, ["Spirit level:", "bubble in the middle"], "start") if False else "",
     CAP("Check that the saddle is level (a spirit level helps)")]
b = [x for x in b if x]
res[8] = W(8, "Set the saddle level", "Three saddles seen from the side on seat posts. The first tilts nose up and is wrong. The middle one is level with a spirit level on top and is correct. The third tilts nose down and is wrong.", b)

save_alts("saddle_alts.json", res)
