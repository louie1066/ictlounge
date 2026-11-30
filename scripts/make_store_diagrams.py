"""store-bike-indoors diagrams (v122). Writes images/store-bike-indoors*.svg and scripts/store_alts.json."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("store-bike-indoors")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)
WALL = "#f5f0e8"


def wall(x0, y0, x1, y1):
    o = R(x0, y0, x1 - x0, y1 - y0, WALL, "none", 0)
    for y in range(int(y0) + 24, int(y1), 24):
        o += L(x0, y, x1, y, "#e7dfd0", 1.5)
    return o


def hung_bike(ox, oy, s, wr=58):
    """Bike hanging nose-up (front wheel high), seen from the side, saddle pointing left."""
    return f'<g transform="rotate(-80 {ox} {oy})">{bike_side(ox, oy, s, wr)}</g>'


# 0 main
b = [wall(0, 0, 520, 250), ground(250), R(294, 248, 72, 6, "#94a3b8", "#64748b", 1.5, 3), hung_bike(330, 214, 0.55, 58),
     R(426, 24, 14, 28, "#78716c", "#44403c", 2, 3), P("M430 36 L372 36 Q360 36 360 48", "none", "#44403c", 9), P("M430 36 L372 36 Q360 36 360 48", "none", "#f97316", 5),
     lab(392, 36, 396, 92, ["Hook holds", "the front wheel"], "start") if False else lab(392, 36, 396, 90, ["Hook holds", "the front wheel"], "start"),
     lab(330, 250, 352, 276, ["Rear wheel rests on the floor"], "start") if False else lab(330, 250, 298, 276, ["Rear wheel stays on the floor"], "end"),
     CAP("") if False else ""]
b = [x for x in b if x]
res[0] = W(0, "Store a bike indoors", "A bike hanging nose-up against a wall. The front wheel hangs on an orange wall hook and the back wheel rests on the floor on a small mat.", b)

# 2 choose a spot: room plan from above
def mini_bike(x, y):
    return (R(x - 38, y - 7, 76, 14, "#e2e8f0", "none", 0, 0) if False else
            circ(x - 30, y, 11, "none", TYRE, 4) + circ(x + 30, y, 11, "none", TYRE, 4) + L(x - 30, y, x + 30, y, FRAME, 4) + L(x + 26, y - 9, x + 34, y + 9, "#475569", 3))
stairs = R(400, 52, 92, 96, "#f1f5f9", "#94a3b8", 2) + "".join(L(400, 52 + 12 * k, 492, 52 + 12 * k, "#94a3b8", 1.5) for k in range(1, 8))
b = [R(24, 44, 472, 212, "#fafaf9", "#78716c", 3), stairs, T(446, 172, "Stairs", 14, "middle", True, MUTE),
     R(24, 244, 56, 14, "#fafaf9", "none", 0), P("M36 256 L36 200 A56 56 0 0 1 92 256", "none", "#94a3b8", 2.5, ) if False else P("M38 256 L38 208 A48 48 0 0 1 86 256", "#fee2e2", RED, 2),
     T(100, 246, "Door swing", 12, "start", True, RED),
     arrow(110, 236, 392, 168, RED, 4),
     T(250, 224, "Walkway", 14, "middle", True, RED),
     R(36, 56, 160, 78, "#dcfce7", GREEN, 2.5, 8), mini_bike(116, 90), T(116, 122, "Dry corner out of the way", 12, "middle", True, GREEN),
     tick(210, 70),
     T(440, 280, "Keep clear: door swing, walkway, stairs", 12, "end", True, RED) if False else "",
     CAP("Choose a dry spot away from doors, stairs and walkways")]
b = [x for x in b if x]
res[2] = W(2, "Choose a spot out of the way", "A room seen from above. A green box in a dry corner marks a good spot for the bike. A door swing arc, a red walkway arrow and a set of stairs are marked as places to keep clear.", b)

# 3 two ways to store it
b = [divider(), wall(30, 56, 60, 250), ground(250),
     R(28, 56, 14, 194, "#a8a29e", "#78716c", 2, 2), P("M42 68 L170 68 Q182 68 182 80", "none", "#44403c", 8), P("M42 68 L170 68 Q182 68 182 80", "none", "#f97316", 4),
     hung_bike(150, 222, 0.48, 58),
     panel_title(130, 270, "On a wall hook"),
     bike_side(300, 224, 0.55, 58), P("M262 250 L300 224 L338 250", "none", "#475569", 6), R(250, 246, 100, 6, "#475569", "none", 0, 3),
     panel_title(390, 270, "On a floor stand"),
     T(130, 288, "Needs a strong wall", 13, "middle", False, MUTE), T(390, 288, "Easiest to start with", 13, "middle", False, MUTE)]
res[3] = W(3, "Two ways to store a bike", "Two ways to store a bike indoors. On the left a bike hangs nose-up by its front wheel from a wall hook with its rear wheel on the floor. On the right a bike stands upright on its wheels with the rear wheel held in a small floor stand.", b)

# 5 lift with your legs
def person(hip, knee, foot, shoulder, head, hand, back_pts=None, col="#1e3a8a"):
    o = L(hip[0], hip[1], knee[0], knee[1], col, 13) + L(knee[0], knee[1], foot[0], foot[1], col, 12) + R(foot[0] - 6, foot[1] - 4, 24, 8, "#334155", "none", 0, 3)
    if back_pts:
        o += P(back_pts, "none", "#16a34a", 16)
    else:
        o += L(hip[0], hip[1], shoulder[0], shoulder[1], "#16a34a", 16)
    o += circ(head[0], head[1], 12, "#fbbf24", "#92400e", 2) + L(shoulder[0], shoulder[1], hand[0], hand[1], "#16a34a", 7)
    return o
b = [ground(250), divider(),
     person((86, 196), (112, 224), (92, 248), (108, 140), (116, 122), (170, 192)), bike_side(150, 230, 0.34, 58),
     person((346, 184), (344, 218), (338, 248), (380, 158), (402, 166), (428, 196), "M346 184 Q362 150 380 158"), bike_side(400, 230, 0.34, 58),
     tick(40, 80), cross(300, 80),
     panel_title(140, 62, "Good", GREEN) if False else "", panel_title(130, 62, "Good", GREEN), panel_title(390, 62, "Bad", RED),
     T(130, 272, "Knees bent, back straight,", 12, "middle", False, MUTE), T(130, 287, "bike close to your body", 12, "middle", False, MUTE),
     T(390, 272, "Legs straight, back bent:", 12, "middle", False, MUTE), T(390, 287, "risks a sore back", 12, "middle", False, MUTE)]
b = [x for x in b if x]
res[5] = W(5, "Lift with your legs, not your back", "Two people lifting a bike. On the left the person has bent knees and a straight back, which is correct. On the right the person has straight legs and a back bent forward, which risks a sore back.", b)

# 8 lock it to a fixed point
ox, oy = 100, 188
b = [wall(0, 0, 520, 246), ground(246), post(ox + 40, oy - 70, 246, 10), bike_side(ox, oy, 0.95), d_lock(ox + 38, oy - 40, 34, 38),
     lab(ox + 38, oy - 58, 30, 56, ["Lock through the", "frame, back wheel", "and fixed point"], "start"),
     lab(ox + 40, 232, 250, 276, ["Fixed point: ground anchor", "or strong rail"], "start") if False else lab(ox + 40, 232, 176, 278, ["Fixed point"], "start"),
     CAP("Lock the bike to a fixed point, even indoors") if False else ""]
b = [x for x in b if x]
res[8] = W(8, "Lock the bike to a fixed point", "A bike standing in front of a wall beside a fixed metal post. An orange D-lock passes through the bike frame, the back wheel and around the post.", b)

save_alts("store_alts.json", res)
