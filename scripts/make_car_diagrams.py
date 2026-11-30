"""Car diagrams for four Cars guides: tyre pressure, washer fluid, wiper blades, coolant level.

Run from the project folder:  python3 -I scripts/make_car_diagrams.py
Writes the SVGs to images/ and the alt text (same as each SVG's <desc>) to scripts/car_alts.json.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}
PINK = "#f472b6"      # coolant colour in the drawings (real colours vary)
WASH = "#60a5fa"      # screen wash blue
GLASS = "#bfdbfe"
CAP = "#fbbf24"


def save(name, title, desc, w, h, body):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def num(x, y, n):
    return [C(x, y, 13, fill=TEAL, stroke=TEAL), T(x, y + 5, str(n), 14, bold=True, fill="#ffffff")]


def lines(x, y, rows, size=13, gap=17, anchor="middle", bold=False, fill=INK):
    return [T(x, y + i * gap, s, size, anchor=anchor, bold=bold, fill=fill) for i, s in enumerate(rows)]


def grp(transform, items):
    return [f'<g transform="{transform}">'] + items + ["</g>"]


def good(x, y):
    return [C(x, y, 15, fill="#dcfce7", stroke=GREEN, sw=2), tick(x, y + 1, GREEN).replace('stroke-width="5"', 'stroke-width="3.5"')]


def bad(x, y):
    return [C(x, y, 15, fill="#fee2e2", stroke=RED, sw=2), L(x - 7, y - 7, x + 7, y + 7, RED, 3.5), L(x - 7, y + 7, x + 7, y - 7, RED, 3.5)]


def car_wheel(cx, cy, r):
    p = [C(cx, cy, r, fill="#334155", stroke="#1e293b", sw=3), C(cx, cy, r * 0.68, fill="#e2e8f0", stroke="#94a3b8", sw=3)]
    for a in range(5):
        q = math.radians(a * 72 - 90)
        p.append(C(cx + r * 0.3 * math.cos(q), cy + r * 0.3 * math.sin(q), r * 0.05, fill="#94a3b8", stroke="#64748b", sw=1.5))
    p.append(C(cx, cy, r * 0.12, fill="#cbd5e1", stroke="#64748b", sw=2))
    return p


def dial(cx, cy, r, f, target=None, ring="#94a3b8"):
    """Round gauge. f (0 to 1) places the needle; target marks the right value with a teal triangle."""
    p = [C(cx, cy, r, fill="#ffffff", stroke=INK, sw=3), C(cx, cy, r * 0.88, fill="none", stroke=ring, sw=1.5)]
    for i in range(11):
        a = math.radians(135 + 270 * i / 10)
        p.append(L(cx + r * 0.72 * math.cos(a), cy + r * 0.72 * math.sin(a), cx + r * 0.84 * math.cos(a), cy + r * 0.84 * math.sin(a), INK, 2))
    if target is not None:
        a = math.radians(135 + 270 * target)
        tx, ty = cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a)
        p.append(f'<polygon points="{tx:.1f},{ty:.1f} {tx + 7 * math.cos(a + 2.5):.1f},{ty + 7 * math.sin(a + 2.5):.1f} {tx + 7 * math.cos(a - 2.5):.1f},{ty + 7 * math.sin(a - 2.5):.1f}" fill="{TEAL}"/>')
    a = math.radians(135 + 270 * f)
    p.append(L(cx, cy, cx + r * 0.62 * math.cos(a), cy + r * 0.62 * math.sin(a), RED, 4))
    p.append(C(cx, cy, 5, fill=INK, stroke=INK, sw=1))
    return p


def funnel(x, y, s=1.0):
    """Funnel with its spout pointing down at (x, y)."""
    return [f'<polygon points="{x - 30 * s},{y - 38 * s} {x + 30 * s},{y - 38 * s} {x + 5 * s},{y - 6 * s} {x - 5 * s},{y - 6 * s}" fill="#f1f5f9" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>',
            R(x - 4 * s, y - 8 * s, 8 * s, 14 * s, "#f1f5f9", INK, 3)]


def jug(x, y, tilt, fill=PINK, label=None):
    """Bottle tipped to pour; (x, y) is the middle of its neck."""
    g = grp(f"rotate({tilt} {x} {y})", [
        R(x - 20, y - 4, 40, 70, "#ffffff", INK, 3, 8), R(x - 20, y - 4, 40, 44, fill, INK, 3, 8),
        R(x - 9, y - 18, 18, 16, CAP, INK, 3, 3)])
    return g


def bonnet_panel_lever(ox, oy):
    p = [R(ox, oy, 150, 150, "#f8fafc", GREY, 2, 8),
         P(f"M{ox + 20} {oy + 130} L{ox + 20} {oy + 70} L{ox + 70} {oy + 50} L{ox + 130} {oy + 50}", stroke=GREY, sw=3),  # door sill / footwell edge
         R(ox + 55, oy + 74, 62, 16, "#e2e8f0", INK, 3, 5), C(ox + 64, oy + 82, 5, fill=INK, stroke=INK, sw=1)]
    p += [P(f"M{ox + 60} {oy + 98} q15 10 33 0", stroke=INK, sw=2), L(ox + 76, oy + 66, ox + 100, oy + 66, INK, 3)]
    p += [arrow(ox + 98, oy + 82, ox + 98, oy + 118, TEAL, 5)]
    p += lines(ox + 75, oy + 24, ["Lever inside the car,", "low by the driver's door"], 12, 15)
    return p


# ---------------------------------------------------------------- shared: opening the bonnet
def make_bonnet():
    body = []
    # panel 1: lever inside
    body += bonnet_panel_lever(10, 40)
    # panel 2: catch under the front edge
    ox, oy = 185, 40
    body += [R(ox, oy, 150, 150, "#f8fafc", GREY, 2, 8),
             R(ox + 15, oy + 55, 120, 34, "#cbd5e1", INK, 3, 6),            # raised bonnet edge
             L(ox + 15, oy + 92, ox + 135, oy + 92, GREY, 3),
             R(ox + 62, oy + 80, 26, 14, AMBER, INK, 2, 3),                   # catch
             arrow(ox + 75, oy + 125, ox + 75, oy + 100, TEAL, 5)]
    body += lines(ox + 75, oy + 24, ["Catch under the", "front edge of the bonnet"], 12, 15)
    body += lines(ox + 75, oy + 142, ["Push or slide it"], 12, 15)
    # panel 3: prop rod
    ox, oy = 360, 40
    body += [R(ox, oy, 150, 150, "#f8fafc", GREY, 2, 8),
             R(ox + 12, oy + 112, 100, 22, "#cbd5e1", INK, 3, 5),               # car body
             P(f"M{ox + 112} {oy + 112} L{ox + 138} {oy + 52}", stroke=INK, sw=8),   # raised bonnet
             L(ox + 80, oy + 112, ox + 124, oy + 80, TEAL, 5), C(ox + 80, oy + 112, 4, fill=TEAL, stroke=TEAL, sw=1)]
    body += lines(ox + 75, oy + 24, ["Lift it and fit the", "prop rod in its slot"], 12, 15)
    body += [T(260, 212, "Gas struts instead of a rod? Check they hold the bonnet up.", 12, fill="#475569")]
    body += num(22, 30, 1) + num(197, 30, 2) + num(372, 30, 3)
    body += [T(260, 232, "Check the bonnet is held up firmly before you reach in.", 14, bold=True, fill=RED)]
    save("open-car-bonnet.svg", "Opening a car bonnet in three steps",
         "Three small pictures in a row. 1: a lever low down inside the car by the driver's door, with an arrow pulling it. 2: the catch under the front edge of the raised bonnet, with an arrow pushing it. 3: the bonnet lifted up and a prop rod fitted in its slot. A red line says to check the bonnet is held up firmly before you reach in.",
         520, 250, body)


# ---------------------------------------------------------------- tyre pressure
def tyre_main():
    body = []
    cx, cy, r = 150, 170, 100
    body += car_wheel(cx, cy, r)
    vx, vy = cx + 62, cy + 62
    body += [C(vx, vy, 8, fill=CAP, stroke=INK, sw=2.5)]
    # hose and gauge
    body += [P(f"M{vx + 8} {vy + 6} Q{vx + 70} {vy + 40} 340 200", stroke=INK, sw=5)]
    body += dial(380, 150, 62, 0.55, target=0.55)
    body += [R(354, 207, 52, 18, "#94a3b8", INK, 2, 4)]
    body += num(vx + 25, vy - 22, 1) + [L(vx + 14, vy - 12, vx + 8, vy - 4, INK, 2)]
    body += num(300, 232, 2) + num(458, 95, 3)
    body += lines(258, 262, ["1 Valve, cap off    2 Gauge pressed on    3 Read the number"], 13, 16)[:0]
    body += [T(150, 296, "Check the tyres when they are cold", 15, bold=True, fill=TEAL)]
    body += [T(150, 282, "", 1)]
    body += lines(405, 262, ["Then compare it with", "the number on your car's sticker"], 13, 17)
    body += [R(14, 12, 492, 38, "#f0fdfa", TEAL, 2, 8)]
    body += [T(260, 36, "1 Valve (cap off)    2 Gauge pressed on    3 Read the number", 14, bold=True)]
    save("check-car-tyre-pressure.svg", "Checking a car tyre with a pressure gauge",
         "A car wheel seen from the side with a small valve at the lower right of the rim, marked 1. A hose runs from the valve to a pressure gauge, marked 2, with a round dial and a red needle, marked 3. A caption says to check the tyres when they are cold and to compare the reading with the sticker on the car.",
         520, 310, body)


def tyre_step2():
    body = []
    # door frame
    body += [R(22, 60, 88, 190, "#e2e8f0", INK, 3, 6), R(110, 60, 14, 190, "#94a3b8", INK, 3, 3),
             R(40, 110, 52, 68, "#ffffff", TEAL, 4, 4), L(48, 125, 84, 125, GREY, 3), L(48, 140, 84, 140, GREY, 3), L(48, 155, 84, 155, GREY, 3)]
    body += lines(125, 30, ["Open the driver's door.", "The sticker is on the frame."], 13, 16)
    body += [arrow(150, 144, 100, 144, TEAL, 4)]
    body += lines(125, 272, ["Not there? Look inside the fuel", "flap, or in the car handbook."], 12, 15, fill="#475569")
    # sticker
    sx, sy = 255, 55
    body += [R(sx, sy, 250, 180, "#ffffff", INK, 3, 8), T(sx + 125, sy + 28, "TYRE PRESSURES", 14, bold=True),
             L(sx + 12, sy + 38, sx + 238, sy + 38, GREY, 2),
             T(sx + 150, sy + 58, "Normal load", 12, bold=True), T(sx + 212, sy + 58, "Full load", 12, bold=True),
             T(sx + 16, sy + 98, "Front", 14, anchor="start", bold=True), T(sx + 150, sy + 92, "2.2 bar", 13), T(sx + 150, sy + 109, "32 PSI", 13),
             T(sx + 212, sy + 92, "2.6 bar", 13), T(sx + 212, sy + 109, "38 PSI", 13),
             L(sx + 12, sy + 122, sx + 238, sy + 122, "#e2e8f0", 2),
             T(sx + 16, sy + 158, "Rear", 14, anchor="start", bold=True), T(sx + 150, sy + 152, "2.2 bar", 13), T(sx + 150, sy + 169, "32 PSI", 13),
             T(sx + 212, sy + 152, "2.8 bar", 13), T(sx + 212, sy + 169, "40 PSI", 13)]
    body += [R(255, 252, 250, 34, "#fef3c7", AMBER, 2, 6), T(380, 274, "Example only. Use your own car's numbers.", 13, bold=True, fill="#7c2d12")]
    save("check-car-tyre-pressure-step2.svg", "Where to find the right tyre pressure",
         "On the left, a car door frame with a sticker on it and an arrow pointing at the sticker. A note says to look inside the fuel flap or the handbook if it is not there. On the right, a drawing of the sticker: a table of front and rear tyre pressures for a normal load and a full load, in bar and PSI. A note says these numbers are an example only.",
         520, 300, body)


def tyre_step4():
    body = []
    # side view
    body += [R(20, 170, 190, 54, "#cbd5e1", INK, 3, 6), R(95, 120, 22, 50, "#94a3b8", INK, 3, 3), R(92, 78, 28, 44, CAP, INK, 3, 5)]
    body += [L(98, 92, 114, 92, INK, 2), L(98, 102, 114, 102, INK, 2), L(98, 112, 114, 112, INK, 2)]
    body += lines(106, 40, ["Valve with its", "little cap"], 13, 16)
    body += [T(106, 250, "Side view", 12, fill="#475569")]
    # end-on view with anticlockwise arrow
    body += [C(330, 150, 34, fill=CAP, stroke=INK, sw=3), C(330, 150, 18, fill="none", stroke=INK, sw=2)]
    body += [curve_arrow(330, 150, 56, -30, -230, TEAL, 5)]
    body += lines(330, 40, ["Turn the cap", "anticlockwise"], 14, 17, bold=True)
    body += [T(330, 250, "Looking straight at the valve", 12, fill="#475569")]
    # pocket
    body += [R(420, 120, 80, 100, "#e2e8f0", INK, 3, 8), P("M420 138 L500 138", stroke=INK, sw=3), C(460, 158, 11, fill=CAP, stroke=INK, sw=2.5)]
    body += lines(460, 40, ["Keep the cap", "safe in a pocket"], 13, 16)
    body += [arrow(402, 100, 440, 128, TEAL, 4)]
    save("check-car-tyre-pressure-step4.svg", "Taking the valve cap off",
         "Three small pictures. On the left, a side view of the tyre valve with a little cap on top. In the middle, the cap seen end-on with a curved arrow showing it turns anticlockwise. On the right, a pocket with the cap inside it and a note to keep the cap safe.",
         520, 270, body)


def valve_gauge(ox, oy, tilt, ok):
    p = [R(ox, oy + 100, 90, 40, "#cbd5e1", INK, 3, 4)]
    p += [R(ox + 24, oy + 70, 22, 32, "#94a3b8", INK, 3, 3)]
    gauge = [R(ox + 14, oy + 22, 44, 26, "#475569", INK, 2, 4), R(ox + 22, oy + 46, 28, 28, "#94a3b8", INK, 3, 3),
             R(ox + 20, oy - 70, 32, 94, "#e2e8f0", INK, 3, 6), C(ox + 36, oy - 100, 34, fill="#ffffff", stroke=INK, sw=3),
             L(ox + 36, oy - 100, ox + 52, oy - 118, RED, 3)]
    # gauge is drawn above the valve, nozzle pointing down
    p += grp(f"rotate({tilt} {ox + 35} {oy + 74})", [R(ox + 21, oy + 20, 30, 56, "#94a3b8", INK, 3, 4),
                                                    R(ox + 28, oy - 40, 16, 60, "#e2e8f0", INK, 3, 4),
                                                    C(ox + 36, oy - 70, 32, fill="#ffffff", stroke=INK, sw=3), L(ox + 36, oy - 70, ox + 52, oy - 88, RED, 3)])
    return p


def tyre_step5():
    body = []
    body += valve_gauge(40, 200, 22, False)
    body += valve_gauge(300, 200, 0, True)
    body += [T(150, 40, "Wrong", 18, bold=True, fill=RED), T(410, 40, "Right", 18, bold=True, fill=GREEN)]
    body += lines(150, 68, ["Tilted: air keeps hissing out"], 13, 16)
    body += lines(410, 68, ["Straight on and firm:", "one short hiss, then it stops"], 13, 16)
    body += [T(190, 242, "ssssss", 15, bold=True, fill=RED), T(222, 226, "ssss", 12, bold=True, fill=RED)]
    body += bad(150, 328) + good(410, 328)
    save("check-car-tyre-pressure-step5.svg", "Pressing the gauge onto the valve",
         "Two pictures side by side. On the left, labelled wrong, a pressure gauge pushed onto the valve at a slant, with red hissing marks showing air escaping and a cross. On the right, labelled right, the gauge pushed straight onto the valve, with a note that there is one short hiss and then it stops, and a tick.",
         520, 350, body)


def tyre_step6():
    body = []
    xs = [95, 260, 425]
    fs = [0.28, 0.55, 0.82]
    heads = ["Too low", "Just right", "Too high"]
    notes = [["Add air"], ["Leave it"], ["Let a little", "air out"]]
    for x, f, h, n in zip(xs, fs, heads, notes):
        body += dial(x, 120, 58, f, target=0.55)
        body += [T(x, 218, h, 16, bold=True)] + lines(x, 238, n, 14, 16)
    body += bad(95, 290) + good(260, 290) + bad(425, 290)
    body += [T(260, 24, "Teal triangle = the number on your sticker", 14, bold=True, fill=TEAL)]
    save("check-car-tyre-pressure-step6.svg", "Comparing the reading with the sticker",
         "Three round pressure gauges, each with a teal triangle marking the number on the car's sticker. On the left the red needle is below the triangle: too low, add air, with a cross. In the middle the needle is on the triangle: just right, leave it, with a tick. On the right the needle is above the triangle: too high, let a little air out, with a cross.",
         520, 320, body)


# ---------------------------------------------------------------- washer fluid
def tank(x, y, w, h, level, liquid, cap=True, marks=False, cap_fill=WASH):
    """See-through tank. level is how full it is, 0 to 1."""
    p = [R(x, y, w, h, "#f8fafc", INK, 3, 10)]
    ly = y + h - (h - 8) * level
    p.append(R(x + 3, ly, w - 6, y + h - ly - 3, liquid, liquid, 1, 8))
    if cap:
        p.append(R(x + w * 0.25, y - 18, w * 0.5, 18, cap_fill, INK, 3, 4))
    if marks:
        p += [L(x + w - 22, y + 14, x + w - 3, y + 14, RED, 3), T(x + w + 6, y + 19, "MAX", 12, anchor="start", bold=True),
              L(x + w - 22, y + h - 18, x + w - 3, y + h - 18, RED, 3), T(x + w + 6, y + h - 13, "MIN", 12, anchor="start", bold=True)]
    return p


def wash_symbol(cx, cy, s=1.0):
    """Windscreen with a wiper and spray: the symbol on a washer cap."""
    p = [P(f"M{cx - 20 * s} {cy + 12 * s} L{cx - 12 * s} {cy - 14 * s} L{cx + 12 * s} {cy - 14 * s} L{cx + 20 * s} {cy + 12 * s} Z", stroke=INK, sw=2.2 * s),
         P(f"M{cx - 11 * s} {cy + 6 * s} Q{cx} {cy - 12 * s} {cx + 11 * s} {cy + 6 * s}", stroke=INK, sw=2 * s)]
    for dx in (-9, 0, 9):
        p.append(L(cx + dx * s, cy + 18 * s, cx + (dx + 2) * s, cy + 25 * s, INK, 2 * s))
    return p


def washer_main():
    inner = []
    inner += [R(120, 150, 170, 120, "#f8fafc", INK, 3, 12), R(123, 195, 164, 72, WASH, WASH, 1, 10),
              R(185, 128, 50, 24, "#f8fafc", INK, 3, 4)]
    inner += funnel(210, 128, 1.3)
    inner += jug(252, 76, -135, WASH)
    # the cap, taken off and laid beside the bottle
    inner += [C(55, 200, 34, fill=WASH, stroke=INK, sw=3), C(55, 200, 27, fill="none", stroke=INK, sw=1.5)] + wash_symbol(55, 198, 0.85)
    inner += num(55, 150, 1) + num(330, 130, 2) + num(330, 250, 3)
    inner += [L(330, 143, 236, 150, GREY, 2), L(316, 250, 292, 230, GREY, 2)]
    inner += [T(55, 252, "Cap", 13, bold=True)]
    body = grp("translate(0 40)", inner)
    body += [T(260, 340, "1 Cap with the windscreen symbol   2 Funnel   3 Fill nearly to the top", 13, bold=True)]
    save("top-up-car-washer-fluid.svg", "Topping up the windscreen washer bottle",
         "A see-through washer bottle with blue screen wash in it and its cap taken off and laid beside it. The cap is blue with a small windscreen-and-spray symbol and is labelled 1. A funnel, labelled 2, sits in the neck of the bottle and a bottle of screen wash is tipped to pour into it. A third label says to fill nearly to the top.",
         520, 360, body)


def washer_step4():
    body = []
    caps = [("Windscreen", "washer", WASH, "wash"), ("Coolant", "tank", "#fca5a5", "cool"), ("Engine oil", "filler", "#fcd34d", "oil"), ("Brake", "fluid", "#e2e8f0", "brake")]
    for i, (a, b, col, kind) in enumerate(caps):
        cx = 70 + i * 127
        body += [C(cx, 110, 46, fill=col, stroke=INK, sw=3), C(cx, 110, 38, fill="none", stroke=INK, sw=1.5)]
        if kind == "wash":
            body += wash_symbol(cx, 108, 1.15)
        elif kind == "cool":
            body += [R(cx - 4, 82, 8, 28, "#ffffff", INK, 2.5, 4), C(cx, 116, 8, fill="#ffffff", stroke=INK, sw=2.5),
                     P(f"M{cx - 22} 124 q6 -8 11 0 q6 8 11 0 q6 -8 11 0", stroke=INK, sw=2.5)]
        elif kind == "oil":
            body += [P(f"M{cx - 20} 100 L{cx + 8} 100 L{cx + 20} 92 L{cx + 8} 124 L{cx - 18} 124 Z", stroke=INK, sw=2.5, fill="#ffffff"),
                     C(cx + 24, 130, 3, fill=INK, stroke=INK, sw=1)]
        else:
            body += [C(cx, 110, 18, fill="#ffffff", stroke=INK, sw=2.5), L(cx, 102, cx, 112, INK, 3), C(cx, 118, 1.8, fill=INK, stroke=INK, sw=1),
                     P(f"M{cx - 28} 96 q-7 14 0 28", stroke=INK, sw=2.5), P(f"M{cx + 28} 96 q7 14 0 28", stroke=INK, sw=2.5)]
        body += lines(cx, 184, [a, b], 14, 16, bold=(i == 0))
        body += (good(cx, 236) if i == 0 else bad(cx, 236))
    body += [T(260, 30, "Look for the cap with the windscreen symbol", 15, bold=True, fill=TEAL)]
    body += [T(260, 276, "Colours differ between cars. The symbol is what matters.", 12, fill="#475569")]
    save("top-up-car-washer-fluid-step4.svg", "Finding the washer bottle cap",
         "Four round caps in a row, each with a symbol. The first is a blue cap with a windscreen, wiper and spray symbol, labelled windscreen washer, with a tick. The others are the coolant tank, the engine oil filler and the brake fluid, each with its own symbol and a cross. A note says colours differ between cars and the symbol is what matters.",
         520, 290, body)


def washer_step6():
    body = []
    body += [P("M150 250 L150 190 Q150 170 180 168 L330 168 Q360 170 360 190 L360 250", stroke=INK, sw=3, fill="#f8fafc")]
    body += [R(215, 140, 80, 30, "#f8fafc", INK, 3, 4)]       # neck
    body += funnel(255, 140, 1.5)
    body += jug(287, 80, -135, WASH)
    body += [R(153, 205, 204, 45, WASH, WASH, 1, 4)]
    body += [L(215, 150, 295, 150, RED, 3, dash="5 4")]
    body += [T(255, 232, "", 1)]
    body += [arrow(375, 160, 300, 140, GREY, 2)][:0]
    body += lines(150, 105, ["Pour slowly, in", "small amounts"], 14, 17, bold=True)
    body += lines(430, 175, ["Stop when the fluid", "is near the top of", "the neck"], 13, 16)
    body += [arrow(425, 158, 300, 150, RED, 3)]
    body += [T(255, 285, "Do not overfill. Wipe up any spills.", 14, bold=True, fill=RED)]
    save("top-up-car-washer-fluid-step6.svg", "Pouring in screen wash with a funnel",
         "A washer bottle with a funnel in its neck and a bottle of blue screen wash tipped over the funnel. The bottle is partly full of blue liquid. A dashed red line near the top of the neck shows where to stop. Notes say to pour slowly in small amounts, to stop when the fluid is near the top of the neck, and not to overfill.",
         520, 300, body)


def washer_step9():
    body = []
    # steering wheel with stalk
    body += [C(110, 140, 62, fill="none", stroke=INK, sw=14), C(110, 140, 20, fill="#e2e8f0", stroke=INK, sw=3),
             L(48, 140, 90, 140, INK, 6), L(130, 140, 172, 140, INK, 6)]
    body += [P("M172 128 L240 118", stroke=TEAL, sw=7), C(240, 118, 6, fill=TEAL, stroke=TEAL, sw=1)]
    body += [arrow(238, 150, 176, 160, TEAL, 5)]
    body += lines(120, 40, ["Pull the washer stalk", "towards you"], 14, 17, bold=True)
    body += lines(110, 232, ["It is usually on the right or", "left of the steering wheel."], 11, 14, fill="#475569")
    # windscreen
    body += [P("M290 250 L305 70 L500 70 L500 250 Z", fill=GLASS, stroke=INK, sw=3)]
    for x in (370, 430):
        body += [C(x, 245, 4, fill=INK, stroke=INK, sw=1)]
        for k, dx in enumerate((-10, 0, 10)):
            body += [L(x, 240, x + dx, 190, WASH, 3, dash="3 5")]
    body += [P("M330 250 Q400 150 470 250", stroke=INK, sw=5)]
    body += lines(400, 290, ["Fluid sprays on the glass", "and the wipers sweep"], 13, 16)
    body += good(500, 52)
    save("top-up-car-washer-fluid-step9.svg", "Testing the washers",
         "On the left, a steering wheel with a stalk lever beside it and an arrow showing the stalk is pulled towards you. On the right, a windscreen with two jets spraying fluid up onto the glass and a wiper sweeping across it, with a tick. A note says the stalk is usually on the right or left of the steering wheel.",
         520, 320, body)


# ---------------------------------------------------------------- wiper blades
def arm_blade(ox, oy, tab=True, hook=True):
    """Arm standing up from the bottom, with the blade lying across its tip like a letter T."""
    p = [L(ox, oy + 130, ox, oy + 8, "#64748b", 10),
         R(ox - 24, oy - 14, 48, 30, TEAL, INK, 3, 5),
         R(ox - 190, oy + 2, 380, 12, "#475569", INK, 2, 6),
         L(ox - 190, oy + 17, ox + 190, oy + 17, "#0f172a", 5)]
    if hook:
        p.append(P(f"M{ox} {oy + 6} Q{ox + 16} {oy - 4} {ox + 14} {oy + 26}", stroke="#64748b", sw=6))
    if tab:
        p += [R(ox - 8, oy + 14, 16, 8, AMBER, INK, 2, 2)]
    return p


def wiper_main():
    body = []
    ox, oy = 260, 110
    body += arm_blade(ox, oy)
    body += [L(ox, oy + 130, ox, oy + 150, "#64748b", 10)]
    body += num(100, 60, 1) + num(430, 70, 2) + num(105, 175, 3) + num(405, 175, 4)
    body += [L(ox - 140, oy - 0, 112, 70, GREY, 2)][:0]
    body += [T(100, 38, "Blade", 14, bold=True), T(430, 48, "Connector", 14, bold=True)]
    body += [L(108, 70, 150, 112, GREY, 2), L(424, 82, 290, 108, GREY, 2)]
    body += [T(105, 205, "Rubber edge", 14, bold=True), L(112, 188, 150, 126, GREY, 2)]
    body += [T(405, 205, "Arm", 14, bold=True), L(400, 188, 268, 200, GREY, 2)]
    body += [T(260, 290, "The blade clips onto the end of the arm. You replace the whole blade.", 13, bold=True)]
    save("change-car-wiper-blades.svg", "The parts of a windscreen wiper",
         "A windscreen wiper drawn as a letter T. A long grey blade lies across the top with a black rubber edge along its lower side. In the middle is a teal connector with a small amber tab, where the arm hooks in. A grey arm runs down from the connector. The blade, connector, rubber edge and arm are labelled and numbered. A note says the blade clips onto the end of the arm and the whole blade is replaced.",
         520, 310, body)


def wiper_step4():
    body = []
    body += [P("M30 250 L170 250", stroke=INK, sw=6), P("M170 250 L330 85", stroke=GLASS, sw=14), P("M170 250 L330 85", stroke=INK, sw=2)]
    body += [f'<polygon points="236,178 262,205 285,183 259,156" fill="#93c5fd" stroke="{INK}" stroke-width="2.5"/>']   # folded towel
    body += [P("M175 244 L95 130", stroke="#64748b", sw=9), L(95, 130, 70, 100, "#64748b", 9)]
    body += [R(40, 78, 60, 12, "#0f172a", "#0f172a", 1, 4)]
    body += [C(140, 190, 16, fill="#fde7d6", stroke=INK, sw=2.5)]
    body += [arrow(205, 200, 150, 160, TEAL, 4)][:0]
    body += [curve_arrow(190, 245, 70, -80, -140, TEAL, 5)]
    body += lines(330, 40, ["Hold the arm, not the blade.", "Lift it until it stands up by itself."], 13, 17, bold=True)
    body += lines(405, 200, ["Folded towel on", "the glass. It stops", "the arm from", "hitting the glass"], 13, 16)
    body += [L(298, 190, 335, 188, GREY, 2)]
    body += [T(70, 270, "Bonnet", 12, fill="#475569"), T(300, 128, "Windscreen", 12, fill="#475569", anchor="start")][:1]
    save("change-car-wiper-blades-step4.svg", "Lifting the wiper arm",
         "A side view of a windscreen sloping up from the bonnet. A wiper arm is lifted away from the glass and stands up on its own, held by a hand gripping the arm, with a curved arrow showing it lifting. A folded towel lies on the glass below it. Notes say to hold the arm and not the blade, and that the towel stops the arm from hitting the glass.",
         520, 290, body)


def wiper_step6():
    body = []
    ox, oy = 260, 100
    body += arm_blade(ox, oy)
    body += [L(ox, oy + 130, ox, oy + 150, "#64748b", 10)]
    body += [P(f"M{ox + 26} {oy + 22} L{ox + 26} {oy + 48} L{ox + 6} {oy + 48}", stroke=RED, sw=2.5)]
    body += lines(430, 40, ["Blade at right angles", "to the arm, like a T"], 13, 16, bold=True)
    body += [L(440, 62, 330, 105, GREY, 2)]
    body += lines(80, 40, ["Hook at the", "tip of the arm"], 13, 16)
    body += [L(100, 64, 244, 112, GREY, 2)]
    body += lines(410, 240, ["Arm leads back", "to the car"], 13, 16)
    body += [L(370, 232, 270, 214, GREY, 2)]
    body += [arrow(420, 252, 280, 262, GREY, 3)][:0]
    body += [T(95, 215, "Small tab", 13, bold=True), L(100, 200, 252, 126, GREY, 2)]
    body += [T(260, 290, "Schematic. Your blade may look a little different.", 12, fill="#475569")]
    save("change-car-wiper-blades-step6.svg", "The blade at right angles to the arm",
         "A letter T made by a wiper. The arm stands up from the bottom and the blade lies across its tip, at right angles to the arm. The hook at the tip of the arm, the small amber tab on the connector and the arm leading back to the car are labelled. A note says the picture is a simple sketch and real blades may look a little different.",
         520, 310, body)


def wiper_step7():
    body = []
    # left panel: press tab
    body += [R(70, 90, 100, 60, "#e2e8f0", INK, 3, 8), R(100, 120, 40, 34, TEAL, INK, 3, 5), R(112, 106, 16, 10, AMBER, INK, 2, 2),
             arrow(120, 40, 120, 98, TEAL, 5), C(120, 34, 12, fill="#fde7d6", stroke=INK, sw=2.5)]
    body += num(40, 60, 1) + lines(120, 190, ["Press the small tab", "with your finger"], 14, 17, bold=True)
    # right panel: slide off
    ox, oy = 360, 80
    body += [L(ox, oy + 140, ox, oy + 6, "#64748b", 10), R(ox - 24, oy - 14, 48, 30, TEAL, INK, 3, 5),
             R(ox - 80, oy + 2, 160, 12, "#475569", INK, 2, 6)]
    body += [arrow(ox + 30, oy + 22, ox + 30, oy + 100, TEAL, 5)]
    body += num(290, 60, 2) + lines(ox, 250, ["Keep pressing and slide the", "blade down the arm until it comes free"], 14, 17, bold=True)
    body += lines(ox, 295, ["Do not pull it straight off the glass side."], 12, 15, fill=RED)[:0]
    save("change-car-wiper-blades-step7.svg", "Taking the old blade off",
         "Two pictures. On the left, a finger pressing a small amber tab on the blade's connector, marked 1. On the right, the blade on the end of the arm with an arrow pointing down along the arm, marked 2, showing the blade slides down the arm until it comes free while the tab stays pressed.",
         520, 290, body)


def wiper_step9():
    body = []
    ox, oy = 200, 110
    body += [L(ox, oy + 140, ox, oy + 20, "#64748b", 10), P(f"M{ox} {oy + 18} Q{ox + 16} {oy + 8} {ox + 14} {oy + 40}", stroke="#64748b", sw=6)]
    body += [R(ox - 70, oy + 100, 140, 26, "#475569", INK, 2, 6)][:0]
    # new blade below the arm tip, with arrow up
    body += [R(ox - 24, oy + 62, 48, 30, TEAL, INK, 3, 5), R(ox - 100, oy + 80, 200, 12, "#475569", INK, 2, 6), R(ox - 8, oy + 90, 16, 8, AMBER, INK, 2, 2)]
    body += [arrow(ox + 56, oy + 110, ox + 56, oy + 40, TEAL, 5)]
    body += lines(ox + 100, 70, ["Slide the new blade up", "the arm onto the hook"], 14, 17, anchor="start", bold=True)
    for k in range(3):
        a = math.radians(-60 + k * 30)
        body += [L(ox + 36 * math.cos(a) - 50, oy + 20 + 36 * math.sin(a), ox + 52 * math.cos(a) - 50, oy + 20 + 52 * math.sin(a), AMBER, 3)]
    body += [T(ox - 90, oy + 4, "CLICK", 16, bold=True, fill=AMBER)]
    body += lines(ox + 100, 190, ["Tug it gently. It should", "not come off."], 13, 16, anchor="start")
    body += good(470, 215)
    body += [T(260, 285, "Do not touch the rubber edge with your fingers.", 13, bold=True, fill=RED)][:0]
    save("change-car-wiper-blades-step9.svg", "Clicking the new blade on",
         "A new wiper blade sliding up the arm onto the hook at the arm's tip. An arrow points up along the arm, small amber lines and the word CLICK show it locking on, and a note says to tug it gently and it should not come off. A tick confirms it is fitted.",
         520, 270, body)


# ---------------------------------------------------------------- coolant
def coolant_main():
    body = []
    body += tank(60, 80, 130, 150, 0.6, PINK, cap=True, marks=True, cap_fill="#e2e8f0")
    body += [T(125, 255, "Coolant tank", 14, bold=True), T(125, 273, "Level between MIN and MAX", 12)]
    body += [R(270, 80, 190, 120, "#f1f5f9", INK, 3, 8), L(300, 80, 300, 200, GREY, 2), L(330, 80, 330, 200, GREY, 2)]
    for x in (320, 360, 400):
        body += [P(f"M{x} 70 q-12 -16 0 -30 q12 -14 0 -28", stroke=GREY, sw=3)]
    body += [C(365, 140, 44, fill="none", stroke=RED, sw=6), L(335, 110, 395, 170, RED, 6)]
    body += lines(365, 232, ["Hot engine?", "Do not open the cap"], 14, 17, bold=True, fill=RED)
    body += [T(365, 273, "Check only when it is cold", 13, fill="#475569")]
    save("check-car-coolant-level.svg", "Checking the coolant level on a cold engine",
         "On the left, a see-through coolant tank with pink coolant and a MAX line near the top and a MIN line near the bottom, with the liquid between the two lines. On the right, a hot engine with steam rising and a red circle and slash over it. Red text says do not open the cap on a hot engine. A note says to check only when the engine is cold.",
         520, 290, body)


def coolant_step3():
    body = []
    body += [R(20, 40, 480, 220, "#f8fafc", GREY, 2, 14)]
    body += [R(40, 60, 200, 100, "#e2e8f0", GREY, 2, 8), T(140, 115, "Engine", 14, fill="#64748b")]
    body += [R(40, 190, 100, 50, "#e2e8f0", GREY, 2, 8), T(90, 220, "Battery", 12, fill="#64748b")]
    body += tank(330, 100, 110, 130, 0.6, PINK, cap=True, marks=True, cap_fill="#e2e8f0")
    body += [C(385, 95, 14, fill="none", stroke="none")]
    body += [C(385, 70, 0.1, fill="none", stroke="none")]
    body += [P("M300 120 L300 90 L330 90", stroke=GREY, sw=3)][:0]
    body += [arrow(290, 150, 326, 150, TEAL, 5)]
    body += lines(150, 28, ["Look for a see-through plastic tank"], 14, 17, bold=True)[:0]
    body += lines(260, 26, ["A see-through tank with MIN and MAX marks"], 14, 17, bold=True)
    body += lines(150, 275, ["Its cap often warns you not", "to open it when hot"], 12, 15)[:0]
    body += [T(260, 282, "Cars differ. Your handbook shows where it is.", 12, fill="#475569")]
    body += [P("M375 70 q-8 -10 0 -18", stroke=RED, sw=3), P("M385 70 q-8 -10 0 -18", stroke=RED, sw=3)]
    body += [T(385, 250, "Cap warns: never open hot", 12, bold=True, fill=RED)]
    save("check-car-coolant-level-step3.svg", "Finding the coolant tank",
         "A top view of an engine bay with an engine and a battery drawn in grey, and a see-through coolant tank at the right with pink liquid and MAX and MIN marks. An arrow points at the tank. A small red warning at its cap says the cap must not be opened when the engine is hot. A note says cars differ and the handbook shows where it is.",
         520, 300, body)


def coolant_step4():
    body = []
    levels = [(0.12, "Too low", "Top up needed"), (0.6, "Between the marks", "Correct"), (0.97, "Above MAX", "Do not add more")]
    for i, (lv, a, b) in enumerate(levels):
        x = 40 + i * 160
        body += tank(x, 70, 90, 130, lv, PINK, cap=True, marks=True, cap_fill="#e2e8f0")
        body += [T(x + 55, 228, a, 14, bold=True), T(x + 55, 246, b, 12)]
        body += (good(x + 45, 268) if i == 1 else bad(x + 45, 268))
    body += [T(260, 30, "Look at the level from the side, at eye height", 14, bold=True, fill=TEAL)]
    save("check-car-coolant-level-step4.svg", "Reading the coolant level",
         "Three see-through coolant tanks, each with a MAX line near the top and a MIN line near the bottom. The first has the pink coolant below MIN, labelled too low, with a cross. The second has the coolant between the marks, labelled correct, with a tick. The third has the coolant above MAX, labelled do not add more, with a cross. A note says to look from the side at eye height.",
         520, 300, body)


def coolant_step8():
    inner = []
    inner += tank(60, 120, 130, 130, 0.35, PINK, cap=False, marks=True)
    inner += [R(90, 100, 70, 22, "#f8fafc", INK, 3, 4)]
    inner += funnel(125, 100, 1.4)
    inner += jug(150, 44, -135, PINK)
    body = grp("translate(0 40)", inner)
    # rising level
    body += [arrow(262, 240, 262, 150, TEAL, 5)]
    body += lines(390, 150, ["Pour slowly until the", "coolant reaches MAX,", "then stop"], 14, 17, bold=True)
    body += [T(390, 232, "Do not go above MAX. The coolant", 12, fill="#475569"), T(390, 247, "needs room to expand as it warms.", 12, fill="#475569")]
    save("check-car-coolant-level-step8.svg", "Topping up the coolant",
         "A see-through coolant tank with its cap off and a funnel in the neck. A bottle of pink coolant is tipped over the funnel. An arrow beside the tank shows the level rising towards the MAX line. Notes say to pour slowly until the coolant reaches MAX and then stop, because the coolant needs room to expand as it warms.",
         520, 320, body)


def main():
    make_bonnet()
    tyre_main(); tyre_step2(); tyre_step4(); tyre_step5(); tyre_step6()
    washer_main(); washer_step4(); washer_step6(); washer_step9()
    wiper_main(); wiper_step4(); wiper_step6(); wiper_step7(); wiper_step9()
    coolant_main(); coolant_step3(); coolant_step4(); coolant_step8()
    (Path(__file__).resolve().parent / "car_alts.json").write_text(json.dumps(ALTS, indent=1), encoding="utf-8")
    print(len(ALTS), "diagrams written")


if __name__ == "__main__":
    main()
