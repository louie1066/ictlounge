"""Squeaky door hinge diagrams (v117). Writes images/fix-a-squeaky-door-hinge*.svg and scripts/hinge_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *

W = writer("fix-a-squeaky-door-hinge")
res = {}
BR = "url(#gl-brass)"


def hinge(cx, cy, lift=0, pin=True, door_side=True):
    """Hinge seen from the front: two leaves, three knuckles, pin with a head. lift moves the pin up (pixels)."""
    o = R(cx - 120, cy - 70, 70, 140, "url(#gl-door)", "#8a5a25", 2) + R(cx + 50, cy - 70, 70, 140, "url(#gl-door)", "#8a5a25", 2)
    o += R(cx - 62, cy - 46, 52, 92, BR, "#92400e", 2.5, 3) + R(cx + 10, cy - 46, 52, 92, BR, "#92400e", 2.5, 3)
    for sx in (cx - 44, cx + 44):
        for sy in (cy - 28, cy + 28):
            o += f'<circle cx="{sx}" cy="{sy}" r="5" fill="#475569" stroke="#1e293b" stroke-width="1.5"/>' + L(sx - 3, sy - 3, sx + 3, sy + 3, "#cbd5e1", 1.3)
    if pin:
        o += R(cx - 4, cy - 50 - lift, 8, 100, "url(#gl-steel)", "#475569", 1.5) + R(cx - 11, cy - 58 - lift, 22, 9, "url(#gl-steel)", "#475569", 2, 2)
    for i, ky in enumerate((cy - 46, cy - 15, cy + 16)):
        o += R(cx - 11, ky, 22, 30, BR, "#92400e", 2.5, 4) if (not pin) or True else ""
    if pin:
        o += R(cx - 4, cy - 50 - lift, 8, 100, "url(#gl-steel)", "#475569", 1.5) if lift else R(cx - 11, cy - 58, 22, 9, "url(#gl-steel)", "#475569", 2, 2)
        if lift:
            o += R(cx - 11, cy - 58 - lift, 22, 9, "url(#gl-steel)", "#475569", 2, 2)
    return o


# 1 find the squeaky hinge
b = [R(40, 52, 24, 220, "#c9a26b", "#8a5a25", 2), R(64, 52, 200, 216, "url(#gl-door)", "#8a5a25", 3), R(88, 76, 152, 78, "none", "#b6803f", 2, 3), R(88, 172, 152, 78, "none", "#b6803f", 2, 3),
     R(236, 150, 10, 30, "url(#gl-steel)", "#475569", 1.5, 3), R(200, 160, 40, 10, "url(#gl-steel)", "#475569", 1.5, 4)]
for y in (84, 154, 232):
    b.append(R(56, y, 18, 26, BR, "#92400e", 2, 3))
b += [f'<circle cx="65" cy="167" r="22" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="5 4"/>', T(112, 142, "Eeek!", 20, "start", True, RED) if False else "",
      curve_arrow(264, 240, 90, -40, -12, TEAL, 4) if False else "", arrow(270, 160, 330, 160, TEAL, 4), arrow(330, 190, 270, 190, TEAL, 4),
      T(400, 150, "Open and close", 14, "middle", True, TEAL), T(400, 168, "slowly. Listen", 14, "middle", True, TEAL), T(400, 186, "at each hinge.", 14, "middle", True, TEAL),
      lab(65, 167, 20, 238, ["The noisy one"], "start", color=RED) if False else T(130, 290, "The hinge that squeaks is the one to oil", 14, "middle", True, RED) if False else ""]
b.append(T(260, 290, "Find the hinge where the noise comes from", 14, "middle", True, RED))
res[1] = W(1, "Find the noisy hinge", "A door with three hinges on its left edge. One hinge is ringed in red as the noisy one, and arrows show the door being opened and closed slowly while you listen.", b)

# 4 wedge the door open
b = [R(20, 262, 480, 10, "#a8a29e", "#78716c", 1.5, 2), R(40, 52, 24, 210, "#c9a26b", "#8a5a25", 2), R(64, 52, 230, 200, "url(#gl-door)", "#8a5a25", 3),
     R(88, 76, 182, 70, "none", "#b6803f", 2, 3), R(88, 166, 182, 70, "none", "#b6803f", 2, 3),
     poly([(254, 262), (346, 262), (346, 246), (330, 246)], "#e4b27a", "#7c4a14", 2.5), arrow(390, 230, 352, 252, TEAL, 4),
     lab(300, 255, 372, 205, ["Wedge: folded card", "works too"], "start"),
     T(360, 100, "Door cannot", 14, "start", True, GREEN), T(360, 118, "swing or drop", 14, "start", True, GREEN),
     T(260, 290, "Push the wedge under the door, away from the hinge", 14, "middle", True, INK)]
res[4] = W(4, "Wedge the door", "A door seen from the front with a wooden wedge pushed under its bottom edge on the side away from the hinges, holding the door steady.", b)

# 5 push the pin out
b = [hinge(200, 125, lift=24), R(192, 176, 16, 62, "#94a3b8", "#475569", 2, 2), R(188, 234, 24, 36, "#ef4444", "#7f1d1d", 2, 6),
     '<g transform="rotate(-20 290 240)">' + R(248, 234, 90, 10, "url(#gl-wood)", "#7c4a14", 1.5, 2) + R(236, 222, 26, 36, "url(#gl-steel)", "#334155", 2, 4) + '</g>',
     lab(200, 70, 320, 62, ["Pin lifts out of", "the hinge"], "start"),
     lab(200, 205, 168, 212, ["Screwdriver under", "the pin"], "end"),
     T(260, 292, "Tap upwards with the hammer in short taps", 14, "middle", True, INK)]
res[5] = W(5, "Tap the pin up and out", "Close-up of a door hinge with its metal pin lifted out of the top, pushed up by a screwdriver held under it and tapped with a hammer.", b)

# 7 oil the pin and the hinge
pin = lambda x, y: R(x, y, 150, 10, "url(#gl-steel)", "#475569", 1.5, 3) + R(x - 8, y - 6, 8, 22, "url(#gl-steel)", "#475569", 1.5, 2)
can = lambda x, y: R(x, y + 24, 70, 50, "#cbd5e1", "#475569", 2, 8) + P(f"M{x + 70} {y + 36} L{x + 112} {y + 12} L{x + 116} {y + 22} L{x + 72} {y + 56}Z", "#94a3b8", "#475569", 2) + R(x + 10, y + 12, 36, 12, "#94a3b8", "#475569", 1.5, 3)
drops = lambda x, y: "".join(f'<path d="M{x + i * 12} {y + (i % 2) * 10} c-5 8 -5 12 0 12 c5 0 5 -4 0 -12Z" fill="#f59e0b" stroke="#92400e" stroke-width="1.5"/>' for i in range(3))
b = [R(20, 244, 260, 26, "#f1f5f9", "#cbd5e1", 1.5, 3), T(150, 262, "Old newspaper", 13, "middle", True, MUTE),
     pin(60, 220), can(40, 90), drops(135, 160) if False else drops(120, 175),
     hinge(375, 170, pin=False), can(330, 60) if False else "", can(340, 40) if False else "",
     drops(367, 98),
     T(130, 290, "A few drops on the pin", 14, "middle", True, INK), T(400, 280, "and in the hinge", 14, "middle", True, INK) if False else T(375, 262, "and inside the hinge", 14, "middle", True, INK)]
res[7] = W(7, "Oil the pin and hinge", "Left: an oil can dripping a few drops on a metal hinge pin lying on newspaper. Right: drops falling into an empty hinge where the pin was.", b)

# 8 push the pin back
b = [hinge(160, 160, lift=60), arrow(160, 56, 160, 82, TEAL, 5), '<g transform="rotate(-30 290 80)">' + R(250, 72, 90, 12, "url(#gl-wood)", "#7c4a14", 1.5, 2) + R(234, 60, 28, 36, "url(#gl-steel)", "#334155", 2, 4) + '</g>',
     lab(220, 97, 380, 190, ["Pin slides back down", "through all three knuckles"], "start") if False else "",
     T(395, 170, "Slide the pin back in", 14, "middle", True, INK), T(395, 188, "from the top, then tap", 14, "middle", True, INK), T(395, 206, "it down gently", 14, "middle", True, INK),
     T(260, 290, "Stop when the pin head sits flat on the hinge", 14, "middle", True, TEAL)]
res[8] = W(8, "Put the pin back", "A hinge with its pin partly lifted above it and an arrow pointing down, with a hammer tapping the pin head so it slides back through all three knuckles.", b)

# 9 swing to spread the oil
b = [R(40, 100, 20, 150, "#c9a26b", "#8a5a25", 2), R(60, 100, 4, 150, "#8a5a25"), P("M60 110 L190 124 L190 240 L60 250Z", "url(#gl-door)", "#8a5a25", 2.5),
     P("M60 110 L300 100 L300 262 L60 250Z", "none", "#94a3b8", 2) if False else "", dashed(60, 110, 300, 100, "#94a3b8", 2), dashed(300, 100, 300, 262, "#94a3b8", 2), dashed(300, 262, 60, 250, "#94a3b8", 2),
     curve_arrow(60, 180, 190, -10, -48, TEAL, 4) if False else arrow(210, 160, 290, 160, TEAL, 4), arrow(290, 200, 210, 200, TEAL, 4),
     T(400, 160, "Open and close", 14, "middle", True, TEAL), T(400, 178, "the door several", 14, "middle", True, TEAL), T(400, 196, "times", 14, "middle", True, TEAL),
     T(260, 290, "Movement spreads the oil through the hinge", 14, "middle", True, INK)]
res[9] = W(9, "Work the oil in", "A door shown closed and open with dashed outline, and arrows showing it swinging to and fro to spread the oil through the hinge.", b)

# main
b = [hinge(200, 170, lift=0), can(280, 50), drops(320, 130) if False else drops(296, 122), tick(420, 200), T(260, 282, "Quiet hinge", 16, "middle", True, GREEN)]
res[0] = W(0, "Fix a squeaky door hinge", "A door hinge with an oil can dripping a few drops of oil onto the top of the hinge pin.", b)

save_alts("hinge_alts.json", res)
