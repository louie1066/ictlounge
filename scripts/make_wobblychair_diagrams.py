"""Tighten-a-wobbly-chair diagrams (v118). Writes images/tighten-wobbly-chair*.svg and scripts/wobblychair_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from furnlib import *

W = writer("tighten-wobbly-chair")
res = {}


def underside(cx, cy, k=1.0, braces=True):
    h = 92 * k
    o = wood(cx - h, cy - h, 2 * h, 2 * h, 4, grain=False, fill="#e0b57a")
    o += R(cx - h + 18 * k, cy - h + 18 * k, 2 * h - 36 * k, 2 * h - 36 * k, "none", "#7c4a14", 12 * k, 2)
    if braces:
        for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            x0, y0 = cx + sx * (h - 24 * k), cy + sy * (h - 24 * k)
            o += P(f"M{x0} {y0} L{x0 - sx * 40 * k} {y0} L{x0} {y0 - sy * 40 * k}Z", "#c58f4a", "#7c4a14", 2)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        o += f'<rect x="{cx + sx * (h - 22 * k) - 14 * k:.0f}" y="{cy + sy * (h - 22 * k) - 14 * k:.0f}" width="{28 * k:.0f}" height="{28 * k:.0f}" fill="#a8702f" stroke="#5a3410" stroke-width="2.5"/>'
    return o


def chair_front(cx, by, short=6, k=1.0):
    o = wood(cx - 58 * k, by - 190 * k, 12 * k, 100 * k, 2) + wood(cx + 46 * k, by - 190 * k, 12 * k, 100 * k, 2)
    o += wood(cx - 52 * k, by - 176 * k, 104 * k, 12 * k, 2) + wood(cx - 52 * k, by - 148 * k, 104 * k, 12 * k, 2)
    o += wood(cx - 70 * k, by - 100 * k, 140 * k, 14 * k, 3)
    o += wood(cx - 62 * k, by - 86 * k, 14 * k, 86 * k, 2) + wood(cx + 48 * k, by - 86 * k, 14 * k, (86 - short) * k, 2)
    return o


# 1 turn over
b = [blanket(60, 252, 400, 18), wood(110, 196, 300, 28, 3)]
b += [wood(130, 84, 18, 112, 2), wood(372, 84, 18, 112, 2), wood(130, 84, 0, 0) if False else "",
      curve_arrow(260, 150, 70, -170, -60, TEAL, 4) if False else "",
      T(260, 74, "Legs point up", 14, "middle", True, INK), T(260, 286, "Turn it upside down on a soft blanket", 14, "middle", True, TEAL)]
res[1] = W(1, "Turn the chair over", "A chair upside down on a blanket with its seat on the floor and its legs pointing up, so all the joints can be reached.", b)

# 2 push and twist each joint
b = [underside(240, 160, 1.15, braces=True),
     arrow(120, 58, 120, 80, TEAL, 0) if False else "",
     curve_arrow(120, 62, 22, -150, 20, TEAL, 3) if False else "",
     T(440, 120, "Push and twist", 14, "middle", True, TEAL), T(440, 138, "each joint", 14, "middle", True, TEAL),
     R(404, 178, 70, 26, "#fef08a", "#a16207", 2, 3), T(440, 196, "Tape", 13, "middle", True, "#a16207"), T(440, 224, "Mark any joint", 13, "middle", True, INK), T(440, 241, "that moves", 13, "middle", True, INK),
     T(260, 286, "Chair seen from underneath", 13, "middle", False, MUTE)]
for x, y in ((136, 56), (344, 56), (344, 264), (136, 264)): pass
b += [curve_arrow(x, y, 34, -150, -30, TEAL, 3) for x, y in ((160, 80), (320, 80), (320, 240), (160, 240))]
res[2] = W(2, "Test every joint", "A chair seen from underneath with its four legs and corner braces, and arrows showing each joint being pushed and twisted, with a piece of tape to mark any joint that moves.", b)

# 3 tighten screws and bolts
b = [wood(70, 120, 290, 40, 3), wood(130, 160, 44, 100, 3),
     f'<circle cx="152" cy="190" r="9" fill="#475569" stroke="#1e293b" stroke-width="2"/>', L(146, 184, 158, 196, "#cbd5e1", 2),
     '<g transform="rotate(-30 152 190)">' + R(147, 96, 10, 88, "#94a3b8", "#475569", 1.5, 2) + R(141, 76, 22, 24, "#ef4444", "#7f1d1d", 2, 7) + '</g>',
     curve_arrow(152, 190, 24, -140, 90, TEAL, 4),
     P("M300 190 L350 190 L350 202 L312 202 L312 244 L300 244Z", "#94a3b8", "#475569", 2) if False else "",
     R(300, 200, 56, 10, "#475569", "#1e293b", 1.5, 2), R(350, 188, 10, 34, "#475569", "#1e293b", 1.5, 2), R(296, 196, 8, 18, "#94a3b8", "#475569", 1.5, 2),
     T(330, 244, "Allen key", 13, "middle", True, INK), T(260, 286, "Clockwise until snug. Stop when it feels firm", 14, "middle", True, RED)]
res[3] = W(3, "Tighten screws and bolts", "A chair leg with a screw being turned clockwise with a screwdriver, and an Allen key shown for hexagon-socket bolts. A warning says to stop when snug.", b)

# 4 braces zoom
inner = (P("M340 70 L440 70 L440 170 Z", "#c58f4a", "#7c4a14", 3) + R(390, 126, 12, 12, "#475569", "#1e293b", 1.5, 2) + R(420, 84, 12, 12, "#94a3b8", "#475569", 1.5, 2)
         + R(404, 132, 4, 22, "#cbd5e1", "#64748b", 1) + L(346, 70, 346, 180, "#7c4a14", 14))
b = [underside(150, 160, 0.95), ring(150 + 66, 160 - 66 - 0, 26, TEAL) if False else "",
     f'<circle cx="214" cy="96" r="24" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="5 4"/>',
     zoom_ring(390, 150, 80, P("M330 100 L440 100 L440 210Z", "#c58f4a", "#7c4a14", 3) + R(396, 144, 10, 10, "#475569", "#1e293b", 1.5, 2) + R(420, 120, 10, 10, "#475569", "#1e293b", 1.5, 2) + R(300, 96, 40, 120, "#a8702f", "#5a3410", 2), "Corner brace: screws tight?"),
     T(150, 286, "Corner braces under the seat", 13, "middle", True, INK) if False else T(150, 282, "Check each corner brace", 14, "middle", True, INK)]
res[4] = W(4, "Check the corner braces", "A chair seen from underneath with a corner brace ringed, and a magnified circle showing a triangular wooden brace in the corner with two screws that should be tight.", b)

# 5 rock test
b = [R(20, 252, 480, 10, "#a8a29e", "#78716c", 1.5, 2), chair_front(250, 252, 6, 1.0), dim(300, 246, 300, 252, TEAL, 0) if False else "",
     arrow(180, 120, 180, 148, TEAL, 4), arrow(320, 120, 320, 148, TEAL, 4) if False else "",
     T(130, 100, "Press down on", 14, "middle", True, TEAL), T(130, 118, "each corner", 14, "middle", True, TEAL),
     ring(310, 250, 22, RED), lab(332, 244, 380, 214, ["Short leg:", "small gap"], "start", color=RED),
     T(260, 286, "If the chair rocks, one leg is shorter", 14, "middle", True, INK)]
res[5] = W(5, "Check for a short leg", "A chair standing on a floor, with arrows showing downward pressure on its seat and one leg ringed in red because it is slightly shorter and leaves a small gap under it.", b)

# 6 felt pad
b = [R(20, 252, 480, 10, "#a8a29e", "#78716c", 1.5, 2), wood(220, 120, 30, 118, 2), felt(235, 244, 18),
     lab(235, 244, 200, 170, ["Felt pad stuck", "under the short leg"], "end", color=TEAL),
     zoom_ring(380, 150, 70, wood(364, 80, 32, 56, 2) + R(352, 136, 56, 12, "#9ca3af", "#4b5563", 2, 4), "Felt pad"),
     T(260, 286, "Stick it on, then test the chair on the floor again", 14, "middle", True, INK)]
res[6] = W(6, "Fix a short leg", "The bottom of a chair leg with a round felt pad stuck under it to raise a short leg, with a magnified circle showing the pad under the leg.", b)

# main
b = [R(20, 258, 480, 10, "#a8a29e", "#78716c", 1.5, 2), chair_front(250, 258, 0, 1.15), tick(120, 190), T(120, 232, "No wobble", 15, "middle", True, GREEN)]
res[0] = W(0, "Tighten a wobbly chair", "A sturdy wooden chair standing level on the floor with a tick, showing it no longer wobbles.", b)

save_alts("wobblychair_alts.json", res)
