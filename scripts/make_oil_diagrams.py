"""Engine oil check: the new diagrams added in v115. Writes images/check-car-engine-oil-level-step{1,2,4,5,6,10b,11,12}.svg
and scripts/oil_alts.json. The five older diagrams were kept and renamed (see revert-v115-upgrades/README.txt).

Run:  python3 scripts/make_oil_diagrams.py
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
SLUG = "check-car-engine-oil-level"
BODY = "#94a3b8"
BODY_D = "#475569"
GLASS = "#e0f2fe"

XDEFS = ('<defs>'
         '<linearGradient id="oi-body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cbd5e1"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
         '<linearGradient id="oi-steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f5f9"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
         '<linearGradient id="oi-page" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef2f7"/></linearGradient>'
         '</defs>')


def lab(px, py, tx, ty, lines, anchor="middle", color=INK, size=13, below=False):
    if isinstance(lines, str):
        lines = [lines]
    ends = ty - size - 2 if below else ty + 7 + (len(lines) - 1) * (size + 3)
    lx = tx
    if anchor == "start":
        lx, ends = tx - 6, ty - 4
    elif anchor == "end":
        lx, ends = tx + 6, ty - 4
    out = (f'<circle cx="{px}" cy="{py}" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>' + L(px, py, lx, ends, "#64748b", 1.5))
    for i, t in enumerate(lines):
        out += T(tx, ty + i * (size + 3), t, size, anchor, i == 0, color)
    return out


def write(name, title, desc, body, n=None):
    (OUT / f"{name}.svg").write_text(scene(name, title, desc, [XDEFS] + body, n), encoding="utf-8")
    return name + ".svg", desc


def badge(x, y, n):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{TEAL}"/>' + T(x, y + 5, str(n), 13, "middle", True, "#ffffff")


def car_side(x, y, s=1.0):
    """A small car seen from the side, facing left. (x, y) is the top-left of its bounding box (about 220 x 90 at s=1)."""
    g = (P("M44 38 L74 6 L150 6 L184 38Z", "url(#oi-body)", BODY_D, 3)
         + P("M54 36 L78 12 L108 12 L108 36Z", GLASS, BODY_D, 2) + P("M114 36 L114 12 L146 12 L172 36Z", GLASS, BODY_D, 2)
         + R(6, 36, 208, 36, "url(#oi-body)", BODY_D, 3, 12)
         + E(52, 74, 20, 20, "#1e293b", "#0f172a", 2) + E(52, 74, 9, 9, "#cbd5e1", "#64748b", 2)
         + E(168, 74, 20, 20, "#1e293b", "#0f172a", 2) + E(168, 74, 9, 9, "#cbd5e1", "#64748b", 2)
         + R(6, 44, 12, 10, "#fde68a", "#92400e", 2, 3))
    return f'<g transform="translate({x} {y}) scale({s})">{g}</g>'


def oilcan(cx, cy, s=1.0, col="#0f172a"):
    g = (R(-16, -4, 26, 16, col, col, 1, 3) + P("M10 0 L26 -10", "none", col, 4) + P("M-16 2 C-26 -12 -12 -12 -12 -4", "none", col, 3)
         + P("M26 -4 q3 5 0 8 q-3 -3 0 -8Z", col, col, 1))
    return f'<g transform="translate({cx} {cy}) scale({s})">{g}</g>'


def dipstick(cx, y0, h, w=22, fill="url(#oi-steel)"):
    return E(cx, y0 - 8, 11, 11, "none", "#f59e0b", 5) + R(cx - w / 2, y0, w, h, fill, "#475569", 2.5, 3)


results = {}

# ======== 1 handbook ========
page_l = R(30, 62, 130, 170, "url(#oi-page)", "#475569", 2.5, 4)
page_r = R(160, 62, 130, 170, "url(#oi-page)", "#475569", 2.5, 4)
lines = "".join(L(42, 78 + i * 14, 148 - (i % 3) * 12, 78 + i * 14, "#cbd5e1", 3) for i in range(11))
lines += "".join(L(172, 78 + i * 14, 278 - (i % 3) * 12, 78 + i * 14, "#cbd5e1", 3) for i in range(11))
marks = (R(52, 90, 100, 14, "#fde68a", "none", 0, 3) + R(188, 132, 92, 14, "#bbf7d0", "none", 0, 3) + R(188, 188, 92, 14, "#bfdbfe", "none", 0, 3)
         + badge(42, 97, 1) + badge(176, 139, 2) + badge(176, 195, 3))
legend = (badge(322, 96, 1) + T(342, 92, "Oil type", 14, "start", True, INK) + T(342, 109, "the grade, for example 5W-30", 12, "start", False, MUTE)
          + badge(322, 148, 2) + T(342, 144, "How much to add", 14, "start", True, INK) + T(342, 161, "about, and the level range", 12, "start", False, MUTE)
          + badge(322, 200, 3) + T(342, 196, "Where things are", 14, "start", True, INK) + T(342, 213, "dipstick and oil filler cap", 12, "start", False, MUTE))
body = [page_l, page_r, lines, marks, legend, L(160, 62, 160, 232, "#94a3b8", 2)]
results[1] = write(f"{SLUG}-step1", "Read the car handbook",
                   "An open car handbook with three highlighted lines numbered 1 to 3. A legend says 1 is the oil type, the grade such as 5W-30, 2 is how much oil to add and the level range, and 3 is where the dipstick and oil filler cap are.",
                   body, 1)

# ======== 2 park ========
body = [R(20, 196, 250, 14, "url(#k-floor)", "#94a3b8", 1.5, 3), car_side(30, 112, 1.0), L(20, 196, 270, 196, "#16a34a", 2, "6 5"),
        T(150, 232, "Level ground", 13, "middle", True, GREEN),
        R(310, 80, 190, 40, "#f0fdf4", "#16a34a", 2, 8), tick(330, 100, GREEN) + T(350, 105, "Level ground", 14, "start", True, INK),
        R(310, 132, 190, 40, "#f0fdf4", "#16a34a", 2, 8), tick(330, 152, GREEN) + T(350, 157, "Engine switched off", 14, "start", True, INK),
        R(310, 184, 190, 40, "#f0fdf4", "#16a34a", 2, 8), tick(330, 204, GREEN) + T(350, 209, "Handbrake on", 14, "start", True, INK)]
results[2] = write(f"{SLUG}-step2", "Park safely",
                   "A car seen from the side on flat ground with a green dashed level line. A checklist on the right has three ticks: level ground, engine switched off, and handbrake on.",
                   body, 2)

# ======== 4 bonnet release lever ========
dash = (P("M20 70 L420 70 L500 150 L500 270 L20 270Z", "url(#oi-body)", BODY_D, 3) + R(20, 60, 400, 12, "#64748b", BODY_D, 2, 4)
        + E(448, 176, 46, 46, "none", "#334155", 11) + E(448, 176, 10, 10, "#334155", "#1e293b", 2))
plate = R(60, 178, 54, 54, "#ffffff", "#475569", 2.5, 8) + P("M70 214 L70 202 Q 70 194 78 194 L98 194 Q 106 194 106 202 L106 214Z", "none", "#0f172a", 2.5) + P("M72 192 L100 180", "none", "#0f172a", 2.5)
lever = R(120, 196, 66, 18, "url(#oi-steel)", "#475569", 2.5, 8) + E(124, 205, 7, 7, "#64748b", "#334155", 2)
body = [dash, plate, lever,
        arrow(164, 238, 164, 262, TEAL, 5) + T(184, 258, "Pull", 14, "start", True, TEAL),
        lab(150, 205, 140, 116, ["Bonnet release lever:", "look for the bonnet symbol"], "start"),
        T(164, 164, "Usually low down on the driver's side.", 12, "start", False, MUTE) + T(164, 180, "Check the handbook for your car.", 12, "start", False, MUTE)]
results[4] = write(f"{SLUG}-step4", "Pull the bonnet release lever",
                   "The lower part of a car dashboard seen from the driver's seat, with a steering wheel on the right. A small plate with a bonnet symbol sits beside a lever near the bottom left, with an arrow showing it is pulled towards you. Notes say it is usually low down on the driver's side and to see the handbook.",
                   body, 4)

# ======== 5 bonnet catch ========
front = (P("M70 120 L100 74 L260 74 L290 120Z", "url(#oi-body)", BODY_D, 3) + L(70, 120, 290, 120, "#0f172a", 3)
         + R(60, 120, 240, 70, "url(#oi-body)", BODY_D, 3, 8) + R(120, 140, 120, 34, "#475569", "#1e293b", 2, 4)
         + E(92, 150, 16, 12, "#fde68a", "#92400e", 2) + E(268, 150, 16, 12, "#fde68a", "#92400e", 2) + E(180, 156, 9, 9, "#cbd5e1", "#64748b", 2)
         + R(120, 196, 120, 14, "#64748b", BODY_D, 2, 3))
latch = (R(350, 150, 100, 26, "url(#oi-steel)", "#475569", 3, 5) + P("M370 150 L370 120 Q 370 100 392 100 L430 100", "none", "#475569", 8)
         + R(372, 176, 60, 10, "#64748b", "#334155", 2, 3))
inner = (R(310, 96, 180, 20, "url(#oi-body)", BODY_D, 3, 4) + P("M330 116 L330 150 Q 330 172 352 172 L440 172", "none", "#475569", 10)
         + R(400, 160, 70, 24, "url(#oi-steel)", "#475569", 3, 6) + arrow(450, 140, 392, 140, TEAL, 5))
body = [front, lab(180, 124, 170, 232, ["Catch: under the front", "edge, in the middle"], "middle", below=True),
        zoom_ring(400, 150, 78, inner, "Press or slide the catch")]
results[5] = write(f"{SLUG}-step5", "Find the bonnet catch",
                   "The front of a car with the bonnet lifted a little. A label points to the catch under the front edge of the bonnet in the middle, and a magnified circle shows the catch with an arrow showing that it is pressed or slid sideways.",
                   body, 5)

# ======== 6 prop the bonnet ========
car = (R(30, 160, 292, 56, "url(#oi-body)", BODY_D, 3, 10) + E(92, 218, 24, 24, "#1e293b", "#0f172a", 2) + E(92, 218, 11, 11, "#cbd5e1", "#64748b", 2)
       + P("M300 152 L316 112 L346 112 L346 216 L320 216Z", GLASS, BODY_D, 3))
hood = P("M300 152 L139 51 L146 62 L307 163Z", "url(#oi-body)", BODY_D, 3)
rod = L(202, 99, 172, 158, "#0f172a", 5) + E(172, 158, 5, 5, "#0f172a", "#0f172a", 1)
inner = (R(372, 150, 116, 60, "url(#oi-body)", BODY_D, 3, 4) + E(424, 150, 22, 7, "#0f172a", "#0f172a", 1)
         + L(462, 88, 424, 150, "#0f172a", 8) + E(462, 88, 8, 8, "#0f172a", "#0f172a", 1))
body = [car, hood, rod,
        lab(187, 128, 128, 96, ["Prop rod holds", "the bonnet up"], "end"),
        zoom_ring(430, 150, 66, inner, "Rod end sits in its slot"),
        tick(40, 262, GREEN) + T(60, 267, "Gas struts instead? Check they hold the bonnet up", 12, "start", True, INK)]
results[6] = write(f"{SLUG}-step6", "Hold the bonnet up securely",
                   "A side view of the front of a car with the bonnet raised. A thin prop rod runs from under the bonnet to the body, and a magnified circle shows the end of the rod sitting in its slot. A note with a tick says that if the car has gas struts instead, check they hold the bonnet up before reaching in.",
                   body, 6)

# ======== 10b marks on the dipstick ========
def stick(cx, kind):
    out = R(cx - 12, 64, 24, 150, "url(#oi-steel)", "#475569", 2.5, 3) + E(cx, 54, 11, 11, "none", "#f59e0b", 5)
    if kind == "holes":
        out += E(cx, 100, 4.5, 4.5, "#1e293b", "none", 0) + E(cx, 172, 4.5, 4.5, "#1e293b", "none", 0)
    elif kind == "lines":
        out += L(cx - 12, 100, cx + 12, 100, "#1e293b", 3) + L(cx - 12, 172, cx + 12, 172, "#1e293b", 3)
    else:
        out += R(cx - 12, 100, 24, 72, "#cbd5e1", "none", 0)
        out += "".join(L(cx - 12, 108 + 9 * i, cx + 12, 98 + 9 * i, "#475569", 1.5) for i in range(8))
    return out


cols = [(100, "holes", "Two holes"), (260, "lines", "Two lines"), (420, "hatch", "A hatched area")]
body = []
for cx, kind, name in cols:
    body += [stick(cx, kind), T(cx + 20, 104, "MAX", 12, "start", True, INK), T(cx + 20, 176, "MIN", 12, "start", True, INK),
             T(cx, 238, name, 14, "middle", True, INK)]
body.append(T(260, 264, "Marks differ between cars: the oil should reach between them", 13, "middle", True, TEAL))
results["10b"] = write(f"{SLUG}-step10b", "The marks on a dipstick",
                       "Three dipsticks each with a MAX and a MIN mark in a different style. The first uses two small holes, the second uses two lines, and the third uses a hatched area between the two. A note says marks differ between cars and the oil should reach between them.",
                       body, 10)

# ======== 11 oil colour ========
def tip(cx, col, smear="#00000000"):
    return (R(cx - 14, 56, 28, 120, "url(#oi-steel)", "#475569", 2.5, 3) + R(cx - 14, 120, 28, 56, col, "#475569", 2.5, 3) + E(cx, 44, 11, 11, "none", "#f59e0b", 5))


body = [tip(90, "#d9a441"), tip(260, "#2b1a0e"), tip(430, "#d8c4a4"),
        T(90, 206, "Light amber", 14, "middle", True, INK), T(90, 224, "fresh oil", 12, "middle", False, MUTE), tick(90, 252, GREEN),
        T(260, 206, "Dark brown or black", 14, "middle", True, INK), T(260, 224, "normal for oil in use", 12, "middle", False, MUTE), tick(260, 252, GREEN),
        T(430, 206, "Milky, like coffee with milk", 13, "middle", True, RED), T(430, 224, "needs a garage", 12, "middle", True, RED), cross(430, 250)]
results[11] = write(f"{SLUG}-step11", "Check the oil colour",
                    "Three dipstick tips with different oil colours. Light amber is labelled fresh oil with a tick, dark brown or black is labelled normal for oil in use with a tick, and milky oil like coffee with milk is labelled needs a garage with a cross.",
                    body, 11)

# ======== 12 filler cap ========
cap = (E(150, 160, 78, 78, "#e2e8f0", "#475569", 4) + E(150, 160, 62, 62, "url(#oi-steel)", "#475569", 3)
       + "".join(L(150 + 62 * math.cos(math.radians(a)), 160 + 62 * math.sin(math.radians(a)), 150 + 78 * math.cos(math.radians(a)), 160 + 78 * math.sin(math.radians(a)), "#475569", 4) for a in range(0, 360, 24))
       + oilcan(150, 160, 2.0) + curve_arrow(150, 160, 100, -100, -190, TEAL, 5))
body = [cap, lab(150, 160, 330, 100, ["Oil can symbol:", "this is the oil filler cap"], "start"),
        T(300, 172, "Turn anticlockwise (left)", 14, "start", True, TEAL) + T(300, 189, "to unscrew it", 13, "start", False, MUTE),
        T(300, 222, "Caps and colours differ:", 12, "start", False, MUTE) + T(300, 238, "always go by the symbol", 12, "start", True, INK)]
results[12] = write(f"{SLUG}-step12", "Open the oil filler cap",
                    "A close-up of a round engine oil filler cap marked with a black oil can symbol. A curved arrow around it shows turning anticlockwise to unscrew it. Notes say this is the oil filler cap, caps and colours differ between cars, and to always go by the symbol.",
                    body, 12)

(Path(__file__).resolve().parent / "oil_alts.json").write_text(json.dumps({str(k): list(v) for k, v in results.items()}, indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", sorted(map(str, results)))
