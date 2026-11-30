"""adjust-bike-brakes diagrams (v121). Writes images/adjust-bike-brakes*.svg and scripts/brakes_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("adjust-bike-brakes")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)

# 0 main: parts of a rim brake (front view)
b = [caliper_front(150, 84),
     lab(150, 108, 300, 96, ["Tyre"], "start"),
     lab(152, 214, 300, 212, ["Rim: the metal ring", "of the wheel"], "start"),
     lab(172, 174, 300, 160, ["Brake pad: rubber block", "that squeezes the rim"], "start"),
     lab(98, 174, 36, 226, ["Pad bolt"], "start"),
     lab(206, 40, 300, 36, ["Brake cable"], "start") if False else lab(212, 26, 300, 36, ["Brake cable"], "start"),
     CAP("Rim brakes: two rubber pads squeeze the metal rim of the wheel")]
res[0] = W(0, "How rim brakes work", "A rim brake seen from the front of the bike. Two orange rubber brake pads on a pair of arms sit either side of the metal rim of the wheel, with the tyre above and the brake cable coming in from the top.", b)


# 1 rim brake or disc brake
def side_wheel_with(cx, cy, r, kind):
    o = wheel_side(cx, cy, r, 20)
    if kind == "rim":
        # caliper hugging the rim at the top, orange pad on the rim edge
        o += P(f"M{cx - 20} {cy - r - 12} L{cx + 20} {cy - r - 12} L{cx + 20} {cy - r + 20} L{cx - 20} {cy - r + 20}Z", "#cbd5e1", "#334155", 2.5)
        o += R(cx - 17, cy - r + 6, 34, 12, PAD, PAD_S, 2, 2)
    else:
        o += circ(cx, cy, r * 0.42, "#cbd5e1aa", "#475569", 2.5) + circ(cx, cy, r * 0.42 - 6, "none", "#64748b", 1.2)
        o += R(cx - 8, cy - r * 0.42 - 8, 22, 30, "#334155", "#0f172a", 2, 4) + circ(cx, cy, 5, "#64748b", "#334155", 1.5)
    return o
b = [divider(), panel_title(135, 66, "Rim brake", TEAL), side_wheel_with(135, 168, 62, "rim"),
     lab(135, 116, 135, 90, ["Pads squeeze the rim"], "middle", color=TEAL) if False else "",
     T(135, 262, "Pads squeeze the wheel rim", 14, "middle", True, GREEN),
     panel_title(390, 66, "Disc brake", RED), side_wheel_with(390, 168, 62, "disc"),
     T(390, 262, "Disc at the wheel centre", 14, "middle", True, RED), T(390, 280, "Take it to a bike shop", 14, "middle", True, RED)]
res[1] = W(1, "Rim brake or disc brake?", "Two bike wheels seen from the side. On the left a rim brake has a small caliper with an orange pad pressing on the metal rim at the edge of the wheel. On the right a disc brake has a metal disc near the centre of the wheel with a caliper around it. These steps are for the rim brake only.", b)

# 3 wear grooves
b = [divider(), panel_title(135, 66, "Grooves visible: OK", GREEN), pad_side(55, 110, 160, 56, 5, False),
     lab(95, 120, 60, 92, ["Wear groove"], "start") if False else "", tick(135, 238),
     panel_title(390, 66, "Grooves gone: replace", RED), pad_side(310, 110, 160, 56, 5, True), cross(390, 238),
     T(262, 290, "Also replace pads that are hard, cracked or have grit stuck in them", 14, "middle", True, INK)]
b.append(lab(95, 138, 60, 96, [""], "start") if False else "")
res[3] = W(3, "Check the wear grooves", "Two brake pads seen from the side. The left pad still has deep grooves cut in the rubber, so it is fine. The right pad is smooth with no grooves, so it is worn out and must be replaced.", b)

# 6 where the pad meets the rim (side view)
def rim_strip(x, label, pad_y, ok, colour):
    o = R(x, 92, 130, 36, TYRE, TYRE_S, 2.5, 12) + R(x, 128, 130, 54, RIM, "#475569", 2.2, 0)
    for k in range(5):
        o += L(x + 14 + k * 26, 182, x + 8 + k * 26 + (k - 2) * 4, 218, "#cbd5e1", 1.2)
    o += T(x + 65, 114, "Tyre", 13, "middle", True, "#e2e8f0") + T(x + 65, 160, "Rim", 13, "middle", True, "#1e293b")
    o += R(x + 38, pad_y, 54, 24, PAD, PAD_S, 2.5, 3)
    return o + T(x + 65, 250, label, 15, "middle", True, colour)
b = [rim_strip(10, "Good", 142, True, GREEN), rim_strip(195, "Too high", 106, False, RED), rim_strip(380, "Too low", 170, False, RED),
     tick(75, 72), cross(260, 72), cross(445, 72),
     T(75, 268, "Pad on the rim", 13, "middle", False, MUTE), T(260, 268, "Pad rubs the tyre", 13, "middle", False, MUTE), T(445, 268, "Pad below the rim", 13, "middle", False, MUTE)]
b = b[:-3] + [T(75, 270, "Whole pad on rim", 13, "middle", False, MUTE), T(260, 270, "Rubs the tyre", 13, "middle", False, MUTE), T(445, 270, "Misses the rim", 13, "middle", False, MUTE)]
res[6] = W(6, "Where the pad meets the rim", "Three side views of a wheel with the tyre above the metal rim. In the first the orange brake pad sits fully on the rim, which is good. In the second it sits too high and touches the tyre. In the third it sits too low and misses the rim.", b)


# 7 barrel adjuster on the lever (top view of a handlebar lever)
barrel = lambda x, y, ext: (R(x, y, 26, 44 + ext, "url(#gl-steel)", "#334155", 2.2, 4) + "".join(L(x + 5 + k * 6, y + 5, x + 5 + k * 6, y + 39 + ext, "#64748b", 1.5) for k in range(3)))
lever = (R(30, 236, 310, 22, "url(#gl-steel)", "#475569", 2.2, 10)                       # handlebar
         + P("M226 204 L72 212", "none", "#334155", 15) + P("M226 204 L72 212", "none", "#94a3b8", 10)   # lever blade
         + R(212, 176, 94, 66, "#1f2937", "#0f172a", 2.5, 10) + circ(226, 204, 7, "#94a3b8", "#334155", 2)
         + barrel(246, 126, 0) + P("M259 126 L259 78 Q259 60 236 60", "none", CABLE, 7))
inset = (R(370, 70, 140, 156, "#f8fafc", "#94a3b8", 2, 10) + T(440, 92, "Close-up", 13, "middle", True, MUTE)
         + barrel(388, 112, 0) + barrel(458, 112, 14)
         + T(401, 196, "Now", 13, "middle", True, INK) + T(471, 196, "After", 13, "middle", True, TEAL) + T(471, 212, "(longer)", 13, "middle", True, TEAL)
         + curve_arrow(430, 150, 20, 200, 340, TEAL, 3))
b = [lever, inset, lab(246, 146, 236, 104, ["Barrel adjuster"], "end"),
     lab(110, 210, 40, 170, ["Brake lever"], "start"),
     T(260, 290, "Turn it a quarter turn anticlockwise: it unscrews a little", 14, "middle", True, INK)]
res[7] = W(7, "Take up the slack at the lever", "A brake lever clamped on a handlebar, seen from above. A ribbed barrel adjuster sits where the brake cable leaves the lever. A close-up shows the barrel before and after turning it anticlockwise, when it unscrews and becomes slightly longer, which tightens the cable.", b)

# 9 pads centred either side of the rim
b = [divider(), caliper_front(135, 94, 6, 6, show_cable=False, spokes=False), caliper_front(390, 94, 0, 13, show_cable=False, spokes=False),
     T(135, 262, "Even gaps: good", 14, "middle", True, GREEN), T(390, 262, "One pad rubs: adjust", 14, "middle", True, RED),
     T(390, 244, "Rubs", 13, "end", True, RED) if False else "",
     T(260, 290, "Turn the small centring screw a quarter turn at a time", 14, "middle", True, INK)]
res[9] = W(9, "Centre the pads", "Two rim brakes seen from the front. On the left both orange pads sit a small, equal distance from the metal rim, which is correct. On the right the left pad is touching the rim and the right pad is far away, so the brake needs centring.", b)

# 11 set the pad: toe-in (top view)
pad = f'<g transform="rotate(7 256 160)">' + R(248, 105, 16, 110, PAD, PAD_S, 2.5, 3) + '</g>'
b = [R(300, 62, 30, 192, RIM, "#475569", 2.2, 2), T(315, 54, "Rim", 14, "middle", True, INK), pad,
     R(150, 148, 98, 24, "#cbd5e1", "#334155", 2.5, 4) + hexbolt(176, 160, 8) if False else R(130, 148, 112, 24, "#cbd5e1", "#334155", 2.5, 4) + hexbolt(160, 160, 8),
     arrow(70, 250, 70, 80, TEAL, 4), T(70, 270, "Front of bike", 13, "middle", True, TEAL),
     lab(266, 108, 345, 100, ["Front edge touches the", "rim first"], "start"),
     lab(258, 212, 345, 220, ["Gap of 1 to 2 mm", "at the back"], "start") if False else lab(252, 212, 345, 222, ["1 to 2 mm gap", "at the back"], "start"),
     T(160, 128, "Pad bolt", 13, "middle", True, MUTE) if False else "",
     T(260, 290, "Pad seen from above: set it slightly toed in", 14, "middle", True, INK)]
res[11] = W(11, "Set the pad against the rim", "The rim and one brake pad seen from above, with the front of the bike at the top. The pad is angled so its front edge is almost touching the rim and a small gap of one to two millimetres is left at the back. This is called toe-in.", b)

# 13 cable clamp bolt: pull the cable through
pliers = (P("M430 150 L492 128", "none", "#b91c1c", 12) + P("M430 160 L492 188", "none", "#b91c1c", 12) + R(396, 148, 44, 24, "#94a3b8", "#334155", 2.5, 6))
b = [R(150, 130, 130, 70, "#cbd5e1", "#334155", 2.5, 8), L(30, 165, 396, 165, "#94a3b8", 3),
     circ(215, 165, 22, "url(#gl-steel)", "#334155", 3) + hexbolt(215, 165, 11), pliers,
     arrow(330, 238, 430, 238, TEAL, 4),
     lab(215, 165, 130, 90, ["Cable clamp bolt"], "middle"),
     lab(414, 160, 410, 110, ["Pliers"], "middle"),
     T(380, 262, "Pull the cable through", 14, "middle", True, TEAL),
     T(260, 290, "Loosen the bolt, pull the cable taut, then tighten the bolt firmly", 14, "middle", True, INK)]
res[13] = W(13, "Pull the cable through the clamp", "The brake cable passes under the cable clamp bolt on the brake arm. After loosening the bolt, pliers grip the end of the cable and pull it through to the right, then the bolt is tightened again.", b)

save_alts("brakes_alts.json", res)
