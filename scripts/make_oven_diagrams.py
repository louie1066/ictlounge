"""Clean-an-oven: new diagrams added in v115. Writes images/clean-oven.svg and images/clean-oven-step{3,6,7,7b,8,10,11}.svg and scripts/oven_alts.json.
The older racks, vinegar and main diagrams were redrawn here to match.

Run:  python3 scripts/make_oven_diagrams.py
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
SLUG = "clean-oven"
GREEN_Z = "#4ade80"
XDEFS = ('<defs>'
         '<linearGradient id="ov-steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f5f9"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
         '<linearGradient id="ov-glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e0f2fe"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
         '</defs>')


def write(name, title, desc, body, n=None):
    (OUT / f"{name}.svg").write_text(scene(name, title, desc, [XDEFS] + body, n), encoding="utf-8")
    return name + ".svg", desc


def element(x, y, w, col="#dc2626", sw=5):
    """A heating element: a looped metal bar (x, y) = left end, w = width."""
    n = max(2, int(w // 24))
    step = w / n
    d = f"M{x} {y}"
    for i in range(n):
        d += f" l{step / 2:.1f} -9 l{step / 2:.1f} 9"
    return P(d, "none", col, sw)


def oven_inner(x, y, w, h, zones=True):
    out = R(x, y, w, h, "url(#ov-steel)", "#475569", 3, 6) + R(x + 10, y + 10, w - 20, h - 20, "#f8fafc", "#475569", 2, 3)
    for fy in (0.42, 0.62):
        out += L(x + 10, y + h * fy, x + 36, y + h * fy, "#94a3b8", 3) + L(x + w - 36, y + h * fy, x + w - 10, y + h * fy, "#94a3b8", 3)
    floor_y = y + h - 40
    if zones:
        out += R(x + 10, floor_y, w - 20, 30, GREEN_Z, "none", 0).replace('/>', ' opacity=".35"/>')
        out += R(x + 10, y + 10, 26, h - 50, GREEN_Z, "none", 0).replace('/>', ' opacity=".35"/>')
        out += R(x + w - 36, y + 10, 26, h - 50, GREEN_Z, "none", 0).replace('/>', ' opacity=".35"/>')
    for gx, gw in ((x + 50, 40), (x + w * .45, 56), (x + w - 100, 40)):
        out += E(gx + gw / 2, floor_y + 16, gw / 2, 7, "#92400e", "none", 0, 0, .55)
    out += element(x + 46, y + 28, w - 92)
    cx, cy = x + w / 2, y + h / 2 - 2
    out += E(cx, cy, 28, 28, "#e2e8f0", "#475569", 2.5) + E(cx, cy, 14, 14, "none", "#64748b", 2) + "".join(
        E(cx + 21 * math.cos(math.radians(a)), cy + 21 * math.sin(math.radians(a)), 2, 2, "#64748b", "none", 0) for a in range(0, 360, 45))
    out += "".join(R(x + w - 80 + i * 14, y + 14, 8, 5, "#475569", "none", 0, 1) for i in range(4))
    return out


results = {}

# ======== 6 paste consistency ========
def bowl(cx, kind):
    out = P(f"M{cx - 62} 130 Q {cx - 62} 196 {cx} 196 Q {cx + 62} 196 {cx + 62} 130Z", "#e2e8f0", "#475569", 3)
    if kind == "dry":
        out += E(cx, 130, 56, 12, "#f1f5f9", "#94a3b8", 2)
        out += "".join(E(cx + dx, 126 + dy, 4, 3, "#e2e8f0", "#94a3b8", 1) for dx, dy in [(-34, 2), (-20, -4), (-8, 4), (6, -3), (20, 3), (34, -2), (-26, 8), (14, 8), (0, -8)])
    elif kind == "ok":
        out += E(cx, 132, 56, 12, "#f8fafc", "#94a3b8", 2) + P(f"M{cx - 48} 132 Q {cx - 30} 100 {cx} 104 Q {cx + 30} 100 {cx + 48} 132Z", "#f8fafc", "#94a3b8", 2)
        out += P(f"M{cx - 20} 118 Q {cx} 108 {cx + 22} 120", "none", "#cbd5e1", 2)
    else:
        out += E(cx, 136, 56, 10, "#e2e8f0", "#94a3b8", 2) + P(f"M{cx - 56} 138 q 6 22 0 30", "none", "#e2e8f0", 6) + E(cx - 24, 138, 4, 6, "#ffffff", "#94a3b8", 1)
    return out


body = [bowl(100, "dry"), bowl(260, "ok"), bowl(420, "wet"),
        T(100, 226, "Too dry", 14, "middle", True, INK), T(100, 243, "crumbly: add a drop of water", 12, "middle", False, MUTE), cross(100, 266),
        T(260, 226, "Just right", 14, "middle", True, GREEN), T(260, 243, "thick, holds its shape", 12, "middle", False, MUTE), tick(260, 268, GREEN),
        T(420, 226, "Too runny", 14, "middle", True, INK), T(420, 243, "drips: add more bicarbonate", 12, "middle", False, MUTE), cross(420, 266)]
results[6] = write(f"{SLUG}-step6", "Make the paste",
                   "Three bowls of bicarbonate of soda paste. The first is crumbly and dry with a cross and a note to add a drop of water. The middle one is a thick smooth mound that holds its shape, with a tick, marked just right. The third is runny and dripping with a cross and a note to add more bicarbonate.",
                   body, 6)

# ======== 7 where the paste goes ========
chip = lambda y, col, a, b: R(318, y - 11, 22, 14, col, "#475569", 1.5, 3) + T(350, y, a, 13, "start", True, INK) + T(350, y + 16, b, 12, "start", False, MUTE)
body = [oven_inner(24, 56, 272, 196),
        chip(100, "#86efac", "Spread paste here", "floor, side walls and back"),
        chip(158, "#fca5a5", "Keep paste off", "element, fan cover, vents"),
        chip(216, "#f8fafc", "Special lining?", "check the handbook first")]
results[7] = write(f"{SLUG}-step7", "Where the paste goes",
                   "The inside of an oven seen from the front. Green areas on the floor and side walls show where to spread paste. A red looped heating element along the top, a round fan cover at the back and small vent slots at the top right are the parts to keep paste off. A key on the right also says to check the handbook for a special lining.",
                   body, 7)

# ======== 7b the parts to keep clear ========
rings = [(90, element(46, 150, 90) + L(46, 120, 134, 120, "#cbd5e1", 8) + L(46, 180, 134, 180, "#cbd5e1", 8), "Heating element", "the metal bar"),
         (260, E(260, 150, 34, 34, "#e2e8f0", "#475569", 3) + E(260, 150, 18, 18, "none", "#64748b", 2.5) + "".join(E(260 + 26 * math.cos(math.radians(a)), 150 + 26 * math.sin(math.radians(a)), 2.4, 2.4, "#64748b", "none", 0) for a in range(0, 360, 45)), "Fan cover", "round cover at the back"),
         (430, "".join(R(398 + i * 16, 128, 9, 44, "#475569", "none", 0, 2) for i in range(4)), "Vent slots", "small openings in the walls")]
body = []
for cx, inner, name, sub in rings:
    body.append(zoom_ring(cx, 150, 56, inner))
    body += [T(cx, 232, name, 14, "middle", True, INK), T(cx, 249, sub, 12, "middle", False, MUTE)]
body.append(T(260, 276, "Keep paste off all three", 14, "middle", True, RED))
results["7b"] = write(f"{SLUG}-step7b", "Parts to keep paste off",
                      "Three magnified circles. The first shows a looped metal heating element, the second a round fan cover with small holes, and the third a set of small vent slots. A red note says to keep paste off all three.",
                      body, 7)

# ======== 8 the door ========
body = [R(70, 60, 380, 190, "url(#ov-steel)", "#475569", 4, 10),
        R(100, 84, 320, 142, "#1e293b", "#0f172a", 3, 6) + R(108, 92, 304, 126, "url(#ov-glass)", "none", 0, 4).replace('/>', ' opacity=".55"/>'),
        "".join(E(150 + i * 55, 150 + (i % 2) * 24, 22, 9, "#92400e", "none", 0, 0, .4) for i in range(5)),
        P("M96 80 L424 80 L424 230 L96 230Z", "none", "#0f172a", 5).replace('stroke-linejoin="round"', 'stroke-linejoin="round" stroke-dasharray="10 6"'),
        tick(160, 262, GREEN) + T(180, 267, "Paste on the glass", 13, "start", True, INK),
        cross(330, 262) + T(350, 267, "Not on the seal", 13, "start", True, RED)]
body.append(f'<circle cx="440" cy="150" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>' + L(440, 150, 486, 120, "#64748b", 1.5) + T(486, 112, "Rubber", 12, "middle", True, INK) + T(486, 126, "seal", 12, "middle", True, INK))
results[8] = write(f"{SLUG}-step8", "Clean the door glass",
                   "The front of an oven door with a large dark glass window with greasy brown patches. A dashed line around the glass marks the rubber seal. A tick says paste goes on the glass and a cross says not on the seal.",
                   body, 8)

# ======== 10 scraper: right way and wrong way ========
slab = lambda x, w: R(x, 196, w, 24, "#64748b", "#334155", 2, 3) + R(x, 190, w, 8, "#e2e8f0", "#94a3b8", 1.5, 2)
crust = lambda x: "".join(E(x + i * 28, 186, 15, 8, "#d6c7a8", "#a8957a", 1.5) for i in range(4))
left = (T(125, 70, "Plastic scraper, low angle", 14, "middle", True, GREEN) + slab(20, 210) + crust(70)
        + '<g transform="translate(52 190) rotate(-22)">' + R(0, -5, 70, 7, "#7dd3fc", "#0369a1", 2, 2) + R(70, -9, 48, 16, "#0f6b6b", "#064e4e", 2, 6) + '</g>'
        + arrow(36, 232, 80, 232, TEAL, 4) + T(124, 237, "push gently along", 12, "start", False, MUTE) + tick(125, 260, GREEN))
right = (L(260, 52, 260, 244, "#e2e8f0", 2) + T(395, 70, "Metal knife, steep angle", 14, "middle", True, RED) + slab(290, 210) + crust(340)
         + '<g transform="translate(372 190) rotate(-72)">' + R(0, -3, 76, 5, "url(#ov-steel)", "#475569", 2, 1) + R(76, -8, 44, 15, "#334155", "#0f172a", 2, 6) + '</g>'
         + "".join(L(300 + i * 40, 204, 316 + i * 40, 212, "#b91c1c", 2.5) for i in range(5))
         + T(395, 237, "scratches the enamel", 12, "middle", True, RED) + cross(395, 258))
results[10] = write(f"{SLUG}-step10", "Scrape gently",
                    "Two side views of scraping softened paste off an oven floor. On the left, a plastic scraper held at a low angle and pushed gently along the surface, with a tick. On the right, a metal knife held at a steep angle with red scratch marks on the surface, with a cross and a note that it scratches the enamel.",
                    [left, right], 10)


# ======== main picture ========
body = [oven_inner(60, 50, 300, 200), T(210, 38, "", 12),
        R(386, 90, 22, 14, "#86efac", "#475569", 1.5, 3) + T(416, 102, "Paste", 13, "start", True, INK) + T(386, 124, "on floor and walls,", 12, "start", False, MUTE) + T(386, 140, "left overnight", 12, "start", False, MUTE),
        R(386, 176, 22, 14, "#fca5a5", "#475569", 1.5, 3) + T(416, 188, "Keep clear", 13, "start", True, INK) + T(386, 210, "heating element,", 12, "start", False, MUTE) + T(386, 226, "fan cover, vents", 12, "start", False, MUTE)]
results[0] = write(SLUG, "Clean an oven",
                   "The inside of an oven seen from the front. Green areas on the floor and side walls show where bicarbonate of soda paste goes and is left overnight. A red heating element at the top, a round fan cover and vent slots are marked as parts to keep clear.",
                   body)

# ======== 3 soak the racks ========
sink = P("M60 120 L70 220 Q 72 236 90 236 L430 236 Q 448 236 450 220 L460 120", "#e2e8f0", "#475569", 4)
water = R(66, 150, 388, 82, "#bfe9fd", "none", 0, 6).replace('/>', ' opacity=".8"/>')
rack = "".join(L(120 + i * 38, 176, 120 + i * 38, 218, "#475569", 3) for i in range(9)) + "".join(L(112, y, 420, y, "#475569", 3) for y in (178, 196, 216))
foam = "".join(E(100 + i * 36, 150 + (i % 2) * 3, 14, 8, "#ffffff", "#bae6fd", 1.5) for i in range(11))
bub = "".join(E(x, y, 4, 4, "#ffffff", "#38bdf8", 1.5) for x, y in [(150, 132), (260, 126), (330, 138), (390, 128), (210, 140)])
body = [sink, water, rack, foam, bub,
        R(40, 112, 12, 36, "url(#ov-steel)", "#475569", 2, 3) + R(36, 104, 36, 10, "url(#ov-steel)", "#475569", 2, 3),
        T(260, 70, "Warm soapy water covers the racks", 14, "middle", True, INK), T(260, 88, "Leave them while the paste works", 12, "middle", False, MUTE),
        arrow(260, 96, 260, 138, TEAL, 4), T(260, 262, "A sink or bath works", 12, "middle", False, MUTE)]
results[3] = write(f"{SLUG}-step3", "Soak the racks",
                   "A side view of a sink filled with warm soapy water. An oven rack lies under the water with foam and bubbles on top. A note says the water covers the racks and to leave them while the paste works.",
                   body, 3)

# ======== 11 vinegar ========
floor = R(40, 200, 440, 24, "#64748b", "#334155", 2, 3) + R(40, 192, 440, 10, "#e2e8f0", "#94a3b8", 1.5, 2)
paste = P("M70 192 Q 90 164 130 170 Q 190 150 250 168 Q 330 152 400 172 Q 440 176 450 192Z", "#f8fafc", "#94a3b8", 2.5)
fizz = "".join(E(x, y, r, r, "#ffffff", "#2563eb", 1.6) for x, y, r in [(110, 160, 5), (150, 150, 4), (200, 144, 6), (250, 150, 4), (300, 146, 5), (350, 152, 4), (400, 160, 5), (170, 134, 3), (280, 132, 3)])
bottle = ('<g transform="translate(110 40) rotate(20)">' + R(0, 28, 44, 60, "#bae6fd", "#0369a1", 3, 8) + R(10, 8, 26, 22, "#0f6b6b", "#064e4e", 2.5, 4)
          + R(30, 10, 22, 8, "#0f6b6b", "#064e4e", 2, 3) + '</g>')
spray = "".join(L(172 + i * 6, 76 + i * 14, 206 + i * 22, 150 - i * 4, "#7dd3fc", 3) for i in range(3))
body = [floor, paste, fizz, bottle, spray,
        T(330, 80, "Spray a little white vinegar", 14, "middle", True, INK), T(330, 98, "onto the paste that is left", 12, "middle", False, MUTE),
        lab_ := (f'<circle cx="250" cy="150" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>' + L(250, 150, 330, 118, "#64748b", 1.5)),
        T(330, 262, "It fizzes and loosens the residue", 13, "middle", True, TEAL)]
results[11] = write(f"{SLUG}-step11", "Fizz the stubborn spots",
                    "A side view of an oven floor with a layer of white paste. A spray bottle of white vinegar sprays down onto it and bubbles fizz on the surface. A note says the fizzing loosens the leftover residue.",
                    body, 11)

(Path(__file__).resolve().parent / "oven_alts.json").write_text(json.dumps({str(k): list(v) for k, v in results.items()}, indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", sorted(map(str, results)))
