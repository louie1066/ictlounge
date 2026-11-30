"""check-bike-before-ride diagrams (v122). Writes images/check-bike-before-ride*.svg and scripts/preride_alts.json."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("check-bike-before-ride")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)

# 0 main: the seven check points
ox, oy = 88, 186
b = [ground(oy + 58), bike_side(ox, oy, 0.95),
     lab(167, 82, 167, 52, ["Saddle"]), lab(278, 81, 282, 52, ["Handlebars"]),
     lab(335, 134, 400, 106, ["Brakes"], "start"), lab(326, 160, 404, 150, ["Fork and", "frame"], "start"),
     lab(389, 188, 412, 212, ["Tyres"], "start"),
     lab(50, 224, 56, 274, ["Wheels"], "middle", below=True), lab(192, 196, 196, 274, ["Chain and pedals"], "middle", below=True),
     CAP("Seven quick checks before every ride") if False else ""]
b = [x for x in b if x]
res[0] = W(0, "Check a bike before a ride", "A bike seen from the side with labelled dots on the saddle, the handlebars, the brakes, the fork and frame, the tyres, the wheels, and the chain and pedals, the seven things to check before a ride.", b)

# 5 quick-release lever open / closed
def fork(cx, closed):
    o = R(cx - 8, 66, 16, 144, "url(#gl-steel)", "#475569", 2, 3) + R(cx + 8, 192, 66, 34, "#94a3b8", "#475569", 2, 5) + circ(cx, 209, 11, "#64748b", "#334155", 2)
    if closed:
        o += P(f"M{cx - 2} 205 Q{cx - 34} 196 {cx - 32} 132", "none", "#0f172a", 13) + P(f"M{cx - 2} 205 Q{cx - 34} 196 {cx - 32} 132", "none", "#0f766e", 9)
    else:
        o += L(cx - 6, 209, cx - 84, 209, "#0f172a", 13) + L(cx - 6, 209, cx - 84, 209, "#0f766e", 9)
    return o
b = [divider(), fork(150, False), fork(400, True),
     panel_title(130, 56, "Open (loose)", RED), panel_title(390, 56, "Closed (firm)", GREEN),
     cross(30, 96) if False else cross(46, 96), tick(280, 96) if False else tick(296, 96),
     T(130, 262, "Lever sticks out:", 13, "middle", True, RED), T(130, 278, "the wheel is not held", 13, "middle", False, MUTE),
     T(390, 262, "Lever flat and close", 13, "middle", True, GREEN), T(390, 278, "to the fork", 13, "middle", False, MUTE)]
res[5] = W(5, "Quick-release lever: open and closed", "Two views of a bike fork leg and wheel axle. On the left a quick-release lever sticks straight out sideways, meaning it is open and the wheel is loose. On the right the lever is pressed flat and close to the fork, meaning it is closed and the wheel is held firmly.", b)

# 6 brake lever should stop before the bar
def lever(cx, tipx, tipy, good):
    o = R(cx - 90, 112, 170, 36, "#1f2937", "#0f172a", 2, 18)
    o += L(cx + 70, 150, tipx, tipy, "#0f172a", 16) + L(cx + 70, 150, tipx, tipy, "#64748b", 11) + circ(cx + 70, 150, 6, "#334155", "none")
    return o
b = [divider(), lever(130, 96, 206, True), lever(390, 330, 160, False),
     vdim(120, 150, 202) if False else "", arrow(112, 174, 112, 152, TEAL, 2.5), arrow(112, 174, 112, 194, TEAL, 2.5),
     T(130, 64, "Squeeze the lever hard", 13, "middle", True, MUTE) if False else "",
     panel_title(130, 70, "Good", GREEN), panel_title(390, 70, "Bad", RED), tick(214, 100), cross(474, 100),
     lab(104, 176, 70, 244, ["Gap left"], "start") if False else T(120, 236, "Gap left", 14, "middle", True, GREEN),
     T(380, 232, "Lever touches the bar", 14, "middle", True, RED),
     T(130, 262, "Squeeze each lever hard.", 13, "middle", False, MUTE) if False else "",
     CAP("Squeeze each lever hard: it must stop before the handlebar")]
b = [x for x in b if x]
res[6] = W(6, "The brake lever must not touch the handlebar", "Two brake levers pulled in hard under a handlebar grip. On the left the lever stops with a clear gap before the grip, which is good. On the right the lever touches the grip, which is bad and means the brake needs adjusting.", b)

# 8 twist test
cx = 260
b = [R(cx - 9, 150, 18, 110, TYRE, "#0f172a", 2, 9), L(cx, 118, cx, 152, "#475569", 8), R(cx - 70, 110, 140, 14, "#1f2937", "#0f172a", 2, 7),
     E(cx - 32, 216, 17, 30, "#93c5fd", "#1d4ed8", 2.5), E(cx + 32, 216, 17, 30, "#93c5fd", "#1d4ed8", 2.5),
     arrow(cx - 70, 104, cx - 70, 76, RED, 3.5), arrow(cx + 70, 130, cx + 70, 158, RED, 3.5),
     curve_arrow(cx, 118, 84, 200, 250, RED, 3.5) if False else "",
     lab(cx + 76, 117, 360, 96, ["Try to twist the bars.", "They must not move."], "start"),
     lab(cx + 49, 216, 336, 240, ["Hold the front wheel", "between your knees"], "start"),
     L(cx - 70, 95, cx - 70, 78, RED, 3.5) if False else "",
     CAP("Twist test: seen from above")]
b = [x for x in b if x]
res[8] = W(8, "The twist test", "A front wheel seen from above held between two knees, with a handlebar across the top. Red arrows beside the handlebar show an attempt to twist it, which should not move.", b)

# 9 rock test
ox, oy = 76, 192
b = [ground(oy + 58), bike_side(ox, oy, 0.9),
     f'<circle cx="{ox + 0.9 * 226}" cy="{oy - 0.9 * 70}" r="20" fill="none" stroke="{RED}" stroke-width="3.5" stroke-dasharray="6 4"/>',
     arrow(150, 60, 218, 60, TEAL, 3.5), arrow(218, 76, 150, 76, TEAL, 3.5),
     lab(ox + 0.9 * 226 + 14, oy - 0.9 * 70 - 14, 340, 64, ["Feel for a knock", "at the circled joint"], "start"),
     CAP("Rock test: hold the front brake on and rock the bike back and forth")]
res[9] = W(9, "The rock test", "A bike seen from the side with a red dashed ring around the joint at the top of the fork. Two arrows above the bike show it being rocked forwards and backwards with the front brake on, to feel for a knock at the ring.", b)

save_alts("preride_alts.json", res)
