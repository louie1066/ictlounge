"""check-tyre-pressure-bike diagrams (v122). Writes images/check-tyre-pressure-bike*.svg and scripts/tyrepressure_alts.json."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("check-tyre-pressure-bike")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)
METAL = "#cbd5e1"


def dial(cx, cy, r, target=None, maxv=160, needle=None):
    o = P(f"M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy} Z", "#ffffff", "#334155", 4)
    for v in range(0, maxv + 1, 20):
        a = math.radians(180 - 180 * v / maxv)
        o += L(cx + (r - 12) * math.cos(a), cy - (r - 12) * math.sin(a), cx + (r - 4) * math.cos(a), cy - (r - 4) * math.sin(a), "#334155", 2.5)
        if v in (40, 80, 120):
            o += T(cx + (r - 28) * math.cos(a), cy - (r - 28) * math.sin(a) + 4, str(v), 12, "middle", False, MUTE)
    if target is not None:
        a = math.radians(180 - 180 * target / maxv)
        o += L(cx + (r - 18) * math.cos(a), cy - (r - 18) * math.sin(a), cx + (r + 5) * math.cos(a), cy - (r + 5) * math.sin(a), "#16a34a", 7)
    n = needle if needle is not None else target
    if n is not None:
        a = math.radians(180 - 180 * n / maxv)
        o += L(cx, cy, cx + (r - 22) * math.cos(a), cy - (r - 22) * math.sin(a), TEAL, 4) 
    return o + circ(cx, cy, 8, "#334155", "#0f172a", 1.5)


# 0 main
wx, wy, wr = 150, 176, 88
b = [wheel_side(wx, wy, wr, 32),
     R(wx - 5, wy - wr - 2, 10, 16, "#cbd5e1", "#475569", 1.5, 2),
     lab(wx, wy - wr - 2, 60, 40, ["Valve"], "start") if False else "",
     lab(wx + 62, wy - 62, 246, 48, ["Pressure is printed", "on the tyre side"], "start"),
     R(330, 74, 160, 152, "#f8fafc", "#94a3b8", 2, 10), dial(410, 176, 62, 100, 160),
     T(410, 206, "100 PSI", 15, "middle", True, GREEN), T(410, 222, "(example)", 12, "middle", False, MUTE),
     T(410, 98, "Gauge on the pump", 13, "middle", True, MUTE),
     CAP("Pump the tyre to the pressure printed on its side")]
res[0] = W(0, "Check bike tyre pressure", "A bike wheel seen from the side with an arrow pointing to the tyre where its recommended pressure is printed. To the right is a dial pressure gauge from a pump with its needle at 100 PSI, marked with a green target line.", b)

# 2 reading the tyre side
arc = "M70 200 Q260 60 450 200"
b = [P(arc, "none", "#0f172a", 66), P(arc, "none", TYRE, 60),
     R(170, 103, 180, 54, "#e2e8f0", "#94a3b8", 2, 8),
     T(260, 123, "700 x 25c", 16, "middle", True, INK), T(260, 139, "Min 80 – Max 110 PSI", 12, "middle", True, INK), T(260, 153, "(5.5 – 7.5 bar)", 12, "middle", True, INK),
     lab(190, 106, 190, 78, ["Tyre size"]), lab(336, 128, 376, 72, ["Pressure range", "in PSI and bar"], "start"),
     R(150, 222, 220, 10, "#e2e8f0", "#475569", 1.5, 5), R(150, 222, 110, 10, "#bae6fd", "none", 0, 5), R(260, 222, 110, 10, "#fdba74", "none", 0, 5),
     arrow(260, 206, 190, 206, TEAL, 3) if False else "", 
     T(130, 252, "Lower end:", 13, "middle", True, TEAL), T(130, 268, "light rider, rough ground", 12, "middle", False, MUTE),
     T(390, 252, "Higher end:", 13, "middle", True, AMBER), T(390, 268, "heavier, smooth road", 12, "middle", False, MUTE),
     T(260, 276, "", 1),
     CAP("Example only. Read the numbers on your own tyre")]
res[2] = W(2, "Find the pressure on the tyre", "The side of a bike tyre shown as a dark curved band with a grey label reading 700 x 25c and Min 80 to Max 110 PSI. Arrows point to the tyre size and the pressure range. Below it a bar shows the lower end of the range for light riders and rough ground and the higher end for heavier riders and smooth roads.", b)

# 4 valve types
def rimbar(cx):
    return R(cx - 56, 236, 112, 22, "url(#gl-steel)", "#475569", 2, 4)
presta = (R(123, 128, 14, 108, "url(#gl-steel)", "#475569", 2, 3) + R(125, 98, 10, 32, "#0f766e", "#134e4a", 1.5, 2) + R(128, 86, 4, 14, "#94a3b8", "#475569", 1, 1)
          + "".join(L(127, 104 + 6 * k, 133, 104 + 6 * k, "#5eead4", 1) for k in range(5)))
schr = (R(378, 150, 24, 86, "url(#gl-steel)", "#475569", 2, 3) + R(381, 124, 18, 28, "#e2e8f0", "#475569", 2, 3) + R(388, 112, 4, 14, "#334155", "#0f172a", 1, 1)
        + R(383, 150, 14, 4, "#94a3b8", "none", 0))
b = [divider(), rimbar(130), presta, rimbar(390), schr,
     panel_title(130, 72, "Presta (thin)"), panel_title(390, 72, "Schrader (wide)"),
     lab(135, 110, 170, 112, ["Small nut", "at the tip"], "start"),
     lab(390, 112, 408, 100, ["Pin in", "the centre"], "start"),
     lab(133, 190, 170, 186, ["Thin"], "start") if False else "",
     T(130, 292, "Like a thin pencil", 12, "middle", False, MUTE) if False else "",
     CAP("Make sure the pump head fits your valve")]
res[4] = W(4, "Which valve does your bike have?", "Two bike tyre valves side by side. On the left a thin Presta valve with a small metal nut at the tip. On the right a wider Schrader valve like a car tyre valve, with a pin in the centre of its end.", b)

# 5 Presta nut open / closed
def presta2(cx, open_):
    body = R(cx - 8, 120, 16, 116, "url(#gl-steel)", "#475569", 2, 3)
    thr = "".join(L(cx - 4, 104 + 6 * k, cx + 4, 104 + 6 * k, "#64748b", 1.2) for k in range(7))
    rod = R(cx - 2.5, 86, 5, 30, "#94a3b8", "#475569", 1, 1)
    ny = 90 if open_ else 124
    nut = R(cx - 8, ny, 16, 12, "#0f766e", "#134e4a", 1.5, 2)
    return R(cx - 50, 236, 100, 18, "url(#gl-steel)", "#475569", 2, 4) + body + thr + rod + nut
b = [divider(), presta2(130, True), presta2(390, False),
     panel_title(130, 64, "To pump: open the nut"), panel_title(390, 64, "After pumping: close it"),
     curve_arrow(130, 92, 22, 200, 340, TEAL, 3) if False else arrow(112, 96, 112, 76, TEAL, 3) if False else "",
     arrow(166, 124, 166, 96, TEAL, 3), arrow(424, 100, 424, 128, TEAL, 3),
     T(176, 112, "Nut goes up", 12, "start", True, TEAL) if False else "", T(190, 110, "Nut goes", 12, "start", True, TEAL), T(190, 124, "up", 12, "start", True, TEAL),
     T(438, 112, "Nut goes", 12, "start", True, TEAL), T(438, 126, "down", 12, "start", True, TEAL),
     R(60, 160, 8, 1, "none", "none", 0) if False else "",
     T(130, 276, "Unscrew until it stops,", 13, "middle", False, MUTE), T(130, 291, "then press the tip briefly", 13, "middle", False, MUTE),
     T(390, 276, "Tighten by hand, lightly,", 13, "middle", False, MUTE), T(390, 291, "then put the cap on", 13, "middle", False, MUTE)]
res[5] = W(5, "Open and close the Presta nut", "Two Presta valves. On the left the small nut is unscrewed up near the tip, ready for pumping. On the right the nut is screwed down tight against the valve after pumping.", b)

# 7 pump head on the valve
spokes = "".join(L(260 + (k - 5) * 22, 118, 260 + (k - 5) * 8, 232, "#cbd5e1", 1) for k in range(11))
b = [R(30, 62, 460, 34, TYRE, "#0f172a", 2, 17), R(30, 96, 460, 16, "url(#gl-steel)", "#475569", 2, 4), spokes,
     R(255, 112, 10, 44, "url(#gl-steel)", "#475569", 1.5, 2),
     R(238, 150, 44, 52, "#dc2626", "#7f1d1d", 2, 6), R(282, 160, 34, 10, "#7f1d1d", "#450a0a", 1, 3), arrow(299, 190, 299, 168, TEAL, 3),
     P("M260 202 Q260 250 330 250 L430 250", "none", "#111827", 8), R(430, 236, 54, 28, "#e2e8f0", "#475569", 2, 6),
     lab(260, 130, 360, 128, ["Valve"], "start") if False else lab(262, 130, 338, 126, ["Valve, pointing", "towards the hub"], "start"),
     lab(240, 176, 204, 172, ["Pump head", "pushed on", "straight"], "end"),
     lab(299, 160, 338, 164, ["Flip the lever to", "lock it on"], "start") if False else lab(316, 168, 340, 190, ["Flip the lever", "to lock it on"], "start"),
     CAP("Push the head on, then flip the lever so it is airtight")]
res[7] = W(7, "Fit the pump head to the valve", "The top of a bike wheel with a dark tyre and silver rim. A valve points down from the rim and a red pump head is pushed onto it. A small lever on the pump head is shown flipping to lock it, and a hose runs away to the right.", b)

# 8 pump slowly and stop at the target
pump = (R(356, 108, 34, 118, "#e2e8f0", "#475569", 2, 5) + R(368, 70, 10, 40, "#64748b", "#334155", 1, 2) + R(336, 62, 74, 12, "#1f2937", "#0f172a", 1.5, 6)
        + R(326, 226, 94, 14, "#475569", "#1e293b", 1.5, 3) + R(360, 190, 26, 20, "#fff", "#94a3b8", 1, 3))
b = [dial(150, 190, 100, 100, 160), T(150, 240, "100 PSI", 16, "middle", True, GREEN), pump,
     arrow(430, 100, 430, 150, TEAL, 3.5), arrow(444, 150, 444, 100, TEAL, 3.5),
     T(24, 54, "Stop pumping when the needle", 14, "start", True, INK), T(24, 71, "reaches the green mark", 14, "start", True, GREEN),
     T(405, 262, "Pump slowly", 13, "middle", True, MUTE),
     CAP("Watch the gauge and stop at your chosen pressure")]
res[8] = W(8, "Pump to the pressure you chose", "A large round pressure gauge with its needle pointing to a green target mark at 100 PSI, and a floor pump beside it with arrows showing the handle going slowly up and down.", b)

save_alts("tyrepressure_alts.json", res)
