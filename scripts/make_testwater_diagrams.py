"""test-aquarium-water diagrams (v123). Writes images/test-aquarium-water*.svg and scripts/testwater_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aqualib import *

W = writer("test-aquarium-water")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)

# API-style test colours (approximate; the card in your kit is the reference)
AMM = ["#f1e55a", "#d6dd54", "#aec94a", "#7fb23f", "#4c9a3a"]
NIT = ["#7cc4ee", "#8f9ae0", "#9b6bc9", "#b0409f", "#c71f77"]
NAT = ["#f3d94a", "#f2b53c", "#ef9334", "#e96f2e", "#dd4b2b", "#c42a2a"]


def kbottle(cx, ny, name, stripe):
    g = (R(-12, -100, 24, 14, "#374151", "#111827", 2, 4) + R(-8, -88, 16, 14, "#cbd5e1", "#475569", 2, 3)
         + R(-32, -76, 64, 60, "#f1f5f9", "#475569", 2.5, 12) + R(-29, -66, 58, 38, "#ffffff", "#94a3b8", 1.5, 4) + R(-29, -66, 58, 8, stripe, "none", 0, 3)
         + T(0, -42, name, 11, "middle", True, INK)
         + P("M-12 -16 L12 -16 L5 -3 L-5 -3Z", "#e5e7eb", "#475569", 2) + R(-3, -3, 6, 6, "#e5e7eb", "#475569", 1.5, 2))
    return f'<g transform="translate({cx} {ny})">{g}</g>'


# 0 main: the kit (three tests, each with its own bottle and its own colour)
b = []
for cx, nm, stripe, col, rd in [(110, "Ammonia", AMM[0], AMM[0], "0 ppm"), (260, "Nitrite", NIT[0], NIT[0], "0 ppm"), (410, "Nitrate", NAT[2], NAT[2], "below 40 ppm")]:
    b += [kbottle(cx, 150, nm, stripe), drop(cx, 168, 1.0, col), test_tube(cx, 186, 76, col, 36), T(cx, 284, nm + ": " + rd, 13, "middle", True, INK)]
b += [R(40, 262, 440, 8, "#d6b88a", "#92400e", 2, 3)]
res[0] = W(0, "Test aquarium water", "Three aquarium test bottles labelled Ammonia, Nitrite and Nitrate, each dropping liquid into a test tube. The ammonia tube is yellow, the nitrite tube is light blue and the nitrate tube is orange, which are the colours for a healthy tank.", b)

# 3 take the sample from the middle of the tank (tank with a stick filter on the side)
sstick = (R(436, 108, 18, 100, "#e5e7eb", "#475569", 2.5, 4) + R(434, 96, 22, 14, "#374151", "#111827", 2, 5) + R(398, 112, 38, 9, "#9ca3af", "#475569", 1.5, 3)
          + "".join(L(441, 124 + 10 * k, 451, 124 + 10 * k, "#94a3b8", 2) for k in range(8)))
swaves = P("M320 122 q7 -9 14 0 t14 0 t14 0 t14 0 t14 0 t14 0", "none", "#0369a1", 4) + "".join(circ(x, y, r, "#f0f9ff", "#0369a1", 1.8) for x, y, r in [(336, 136, 4), (356, 146, 5), (376, 138, 3.5), (346, 160, 4), (368, 164, 3.5), (390, 150, 3)])
b = [tank(60, 90, 400, 170, 122), plant(100, 244, 60), fish(190, 190, 0.9), fish(290, 232, 0.8, "#f59e0b", True), sstick, swaves,
     test_tube(240, 100, 110, "#bfdbfe"),
     R(57, 87, 406, 6, GLASS, "none", 0),  # the front top rim is drawn over the tube, so the tube sits behind it
     E(366, 144, 62, 38, "none", RED, 2.5, 0).replace('/>', ' stroke-dasharray="6 4"/>'),
     T(366, 208, "Keep away from", 12, "middle", True, RED), T(366, 223, "the filter outflow", 12, "middle", True, RED)]
# Scale the scene up 1.15x so it fills the card; the top label and caption stay outside the group at normal size.
b = ['<g transform="translate(-44 -27.5) scale(1.15)">' + "".join(b) + "</g>",
     T(232, 52, "Middle of the tank", 13, "middle", True, TEAL),
     CAP("Fill the tube to the line from the middle of the tank")]
res[3] = W(3, "Take the water sample", "A fish tank with a stick filter on the right-hand side whose outflow makes waves and bubbles at the surface. A test tube dips into the water in the middle of the tank, and the area around the filter outflow is circled in red as the place to keep away from.", b)

# 4 dropper: straight up and down
b = [divider(), dropper(130, 150, 0), drop(130, 178, 1.2, "#60a5fa"), tick(200, 100),
     dropper(390, 150, 40), drop(386, 176, 0.7, "#60a5fa"), cross(482, 130),
     L(130, 60, 130, 148, "#94a3b8", 1.5, "5 4"),
     T(130, 236, "Straight up and down:", 14, "middle", True, GREEN), T(130, 254, "every drop is the same size", 13, "middle", False, MUTE),
     T(390, 236, "Tilted: drops are", 14, "middle", True, RED), T(390, 254, "the wrong size", 13, "middle", False, MUTE)]
res[4] = W(4, "Hold the bottle straight", "Two test bottles held upside down. On the left the bottle is held straight up and down and a round drop falls from it, which is correct. On the right the bottle is tilted, which gives drops of the wrong size.", b)

# 5 add the drops
b = [dropper(260, 108, 0, "#f1f5f9"), drop(260, 130, 1.0, "#60a5fa"), drop(260, 148, 0.9, "#60a5fa"), drop(260, 164, 0.8, "#60a5fa"),
     T(222, 136, "1", 16, "middle", True, MUTE), T(222, 154, "2", 16, "middle", True, MUTE), T(222, 170, "3", 16, "middle", True, MUTE),
     test_tube(260, 178, 92, "#bfdbfe", 56), E(260, 220, 20, 5, "none", "#0369a1", 2), E(260, 220, 11, 2.5, "none", "#0369a1", 2),
     T(400, 104, "Count every drop.", 14, "middle", True, INK), T(400, 122, "The kit tells you", 13, "middle", False, MUTE), T(400, 138, "how many to add.", 13, "middle", False, MUTE),
     T(120, 112, "Bottle held", 13, "middle", True, GREEN), T(120, 128, "straight up", 13, "middle", True, GREEN), tick(150, 150),
     CAP("Drops go straight into the water in the tube")]
res[5] = W(5, "Add the drops", "A test bottle held upside down above a test tube of aquarium water, with three numbered drops falling into the water and ripples where they land.", b)

# 6 cap, shake and wait
import math
SK = "#fcd9b6"; SKS = "#b45309"
def arc_arrows(cx, cy, r, a0, a1, col="#0f766e", w=5):
    def pt(a): return cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
    (x0, y0), (x1, y1) = pt(a0), pt(a1)
    sweep = 1 if a1 > a0 else 0
    o = P(f"M{x0:.1f} {y0:.1f} A{r} {r} 0 0 {sweep} {x1:.1f} {y1:.1f}", "none", col, w)
    for ang, d in ((a0, -1 if a1 > a0 else 1), (a1, 1 if a1 > a0 else -1)):
        px_, py_ = pt(ang)
        t = math.radians(ang + 90 * d)   # tangent direction pointing outwards along the arc
        tx, ty = math.cos(t), math.sin(t); nx, ny = -ty, tx
        hl, hw = 15, 9
        o += P(f"M{px_ + tx * hl:.1f} {py_ + ty * hl:.1f} L{px_ + nx * hw:.1f} {py_ + ny * hw:.1f} L{px_ - nx * hw:.1f} {py_ - ny * hw:.1f}Z", col, col, 1)
    return o
grip = ('<g transform="translate(150 140) rotate(12)">' + test_tube(0, -10, 124, "#d9f99d", 44) + R(-26, -28, 52, 22, "#374151", "#111827", 2.5, 5)
        + R(-22, -20, 44, 6, "#4b5563", "none", 0, 2) + '</g>')
b = [grip, arc_arrows(150, 160, 84, 140, 220), arc_arrows(150, 160, 84, -40, 40),
     T(62, 70, "Cap on,", 14, "middle", True, TEAL), T(62, 88, "then shake", 14, "middle", True, TEAL), T(150, 280, "Mix as the kit says", 13, "middle", True, INK),
     L(268, 60, 268, 250, "#cbd5e1", 2, "6 5"),
     clock(390, 150, 52, 5), T(390, 72, "Then wait the", 14, "middle", True, TEAL), T(390, 88, "exact time", 14, "middle", True, TEAL),
     T(390, 232, "Use the time in the kit", 13, "middle", True, INK), T(390, 250, "instructions", 13, "middle", True, INK)]
res[6] = W(6, "Cap, shake and wait", "Left: a capped test tube with curved double-headed arrows on both sides to show it being shaken. Right: a timer dial, showing that you then wait for the exact time given in the kit instructions.", b)

# 7 compare with the chart: colours and how harmful each reading is
def swrow(y, name, cols, nums, h=38, w=66, x0=108):
    o = T(18, y + h / 2 + 5, name, 15, "start", True, INK)
    for i, (c, n) in enumerate(zip(cols, nums)):
        o += R(x0 + i * w + 3, y, w - 6, h, c, "#475569", 1.5, 5) + T(x0 + i * w + w / 2, y - 6, n, 12, "middle", True, MUTE)
    return o
def tox(i0, i1, txt, col, x0=108, w=66, y=174, h=36, two=None):
    o = R(x0 + i0 * w + 3, y, (i1 - i0 + 1) * w - 6, h, col, "none", 0, 5)
    cx = x0 + (i0 + i1 + 1) * w / 2
    if two: return o + T(cx, y + 15, two[0], 12, "middle", True, "#ffffff") + T(cx, y + 29, two[1], 12, "middle", True, "#ffffff")
    return o + T(cx, y + 23, txt, 12, "middle", True, "#ffffff")
AIM = lambda y, t: T(273, y, t, 13, "middle", True, GREEN)
b = [swrow(70, "Ammonia", AMM, ["0", "0.25", "0.5", "1", "2"], h=34), AIM(124, "Aim for 0"),
     swrow(152, "Nitrite", NIT, ["0", "0.25", "0.5", "1", "2"], h=34), AIM(206, "Aim for 0"),
     swrow(236, "Nitrate", NAT, ["0", "5", "10", "20", "40", "80"], h=28, w=54, x0=108),
     T(273, 286, "Aim for below about 40 ppm", 13, "middle", True, GREEN)]
res[7] = W(7, "Match the colour to the chart", "A colour chart for three tests. Ammonia goes from yellow at 0 through greens to dark green at 2 parts per million, and nitrite goes from blue at 0 through purples to magenta at 2. Under ammonia and nitrite a note says to aim for 0. Nitrate goes from yellow at 0 to red at 80, and you should aim for below about 40.", b)

# 9 what the results should be
def row(y, name, val, col=GREEN):
    return R(60, y, 400, 40, "#f8fafc", "#cbd5e1", 2, 8) + T(80, y + 26, name, 16, "start", True, INK) + T(330, y + 26, val, 15, "end", True, col) + tick(432, y + 8) if False else (R(60, y, 400, 40, "#f8fafc", "#cbd5e1", 2, 8) + T(80, y + 26, name, 16, "start", True, INK) + T(430, y + 26, val, 15, "end", True, col))
b = [row(60, "Ammonia", "0"), row(110, "Nitrite", "0"), row(160, "Nitrate", "below about 40 ppm"), row(210, "pH", "steady, to suit your fish", TEAL),
     CAP("What a healthy, cycled tank usually reads")]
res[9] = W(9, "What your results should be", "A card with four rows. Ammonia should read 0. Nitrite should read 0. Nitrate should be below about 40 ppm. The pH should stay steady at a level that suits your fish.", b)

# 10 pH scale
phcols = ["#e5532d", "#f08a2b", "#f3d33a", "#7fc241", "#2fa59a", "#3b6fc8", "#6b4fb0"]
grad = '<defs><linearGradient id="phg" x1="0" x2="1" y1="0" y2="0">' + "".join(f'<stop offset="{k / 6:.3f}" stop-color="{c}"/>' for k, c in enumerate(phcols)) + '</linearGradient></defs>'
px = lambda v: 50 + (v - 5) * 105
b = [grad, R(50, 112, 420, 40, "url(#phg)", "#475569", 2.5, 8)]
for v in range(5, 10):
    b += [L(px(v), 152, px(v), 160, "#475569", 2), T(px(v), 176, str(v), 15, "middle", True, INK)]
b += [R(px(7) - 18, 106, 36, 52, "none", "#15803d", 5, 10), P(f"M{px(7)} 98 L{px(7) - 9} 82 L{px(7) + 9} 82Z", "#15803d", "none", 0),
      T(px(5), 204, "Acidic", 14, "middle", True, MUTE), T(px(7), 204, "Neutral", 14, "middle", True, MUTE), T(px(9), 204, "Alkaline", 14, "middle", True, MUTE),
      T(px(7), 66, "pH 7 suits most freshwater", 15, "middle", True, GREEN) if False else T(260, 58, "pH 7 suits most freshwater fish and plants", 15, "middle", True, "#15803d"),
      fish(120, 252, 0.9), plant(404, 270, 44), plant(420, 270, 30, "#15803d"), T(260, 262, "Keep the pH steady", 14, "middle", True, INK), T(260, 280, "Sudden changes stress fish", 12, "middle", False, MUTE)]
res[10] = W(10, "Check the pH", "A pH scale from 5 to 9 as a colour bar running from red through yellow and green to blue and purple. The point at pH 7, neutral, is outlined in green, with a note that pH 7 suits most freshwater fish and plants. Below it, a fish, plants and a reminder to keep the pH steady.", b)

save_alts("testwater_alts.json", res)
