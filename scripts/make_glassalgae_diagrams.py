"""clean-aquarium-glass-algae diagrams (v123)."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aqualib import *

W = writer("clean-aquarium-glass-algae")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)
ALG = "#16a34a99"

# 0 main
b = [tank(60, 70, 400, 180, 90), E(120, 150, 36, 26, ALG, "none", 0), E(200, 210, 24, 16, ALG, "none", 0), E(410, 130, 28, 36, ALG, "none", 0), E(340, 200, 30, 18, ALG, "none", 0),
     R(250, 130, 44, 40, "#475569", "#1e293b", 2.5, 8), R(260, 140, 24, 20, "#94a3b8", "#475569", 1.5, 4), arrow(240, 150, 190, 150, AMBER, 3.5), arrow(304, 150, 354, 150, AMBER, 3.5),
     CAP("Wipe the algae off in overlapping strokes")]
res[0] = W(0, "Clean aquarium glass", "A fish tank with patches of green algae on the glass and a magnetic cleaner in the middle with arrows pointing left and right to show it wiping across the glass.", b)

# 1 glass or acrylic
def pane(x, label, tool, ok_text, col):
    return (R(x, 84, 190, 104, "#dbeafe99", "#64748b", 4, 6) + T(x + 95, 140, label, 20, "middle", True, INK) + tool + T(x + 95, 270, ok_text[0], 13, "middle", True, col) + T(x + 95, 288, ok_text[1], 12, "middle", False, MUTE))
scraper = L(98, 226, 160, 226, "#374151", 7) + R(160, 218, 22, 16, "#cbd5e1", "#475569", 2, 2)
pad = sponge(358, 206, 66, 38)
b = [divider(), pane(34, "Glass", scraper, ["A scraper can be used", ""], GREEN), pane(296, "Acrylic", pad, ["Soft pad only:", "it scratches easily"], AMBER),
     tick(244, 100)]
b = [x for x in b if x]
res[1] = W(1, "Is your tank glass or acrylic?", "Two tank panels side by side. On the left a glass panel with a metal scraper, which glass can take. On the right an acrylic panel with a soft sponge pad, because acrylic scratches easily.", b)

# 5 magnetic cleaner above the gravel
def wall(x, bad):
    o = R(x, 60, 210, 200, WATER, "none", 0) + R(x, 216, 210, 44, GRAVEL, "none", 0) + "".join(circ(x + 14 + 20 * i, 222 + (i % 3) * 9, 5, GRAVEL_S, "#8a7f5c", 1) for i in range(10))
    o += L(x, 60, x, 260, GLASS, 8)
    cy = 196 if bad else 120
    o += R(x + 10, cy - 20, 44, 40, "#475569", "#1e293b", 2.5, 8) + R(x + 20, cy - 10, 24, 20, "#94a3b8", "#475569", 1.5, 4)
    if bad:
        o += circ(x + 32, 220, 5, "#5b5234", "#3b341f", 1.5) + "".join(L(x - 4, 188 + 8 * k, x + 4, 196 + 8 * k, RED, 2.5) for k in range(3))
        o += P(f"M{x + 60} 206 L{x + 130} 206", "none", RED, 4, 1) if False else ""
    return o
b = [divider(), wall(34, False), wall(298, True), tick(200, 92), cross(470, 92),
     arrow(160, 160, 160, 130, TEAL, 3) if False else "",
     T(130, 40, "Keep it above the gravel", 13, "middle", True, GREEN) if False else "",
     T(150, 276, "Above the gravel: safe", 13, "middle", True, GREEN), T(410, 276, "Near the gravel: a grain", 13, "middle", True, RED), T(410, 292, "can scratch the glass", 13, "middle", True, RED)]
b = [x for x in b if x]
res[5] = W(5, "Keep the magnetic cleaner above the gravel", "Two side views of a tank wall with gravel at the bottom. On the left a magnetic cleaner stays high above the gravel, which is safe. On the right the cleaner is near the gravel where a grain could get trapped under it and scratch the glass.", b)

# 6 razor at a shallow angle, glass only
blade = f'<g transform="translate(120 192) rotate(-28)">' + R(0, -9, 86, 18, "#374151", "#111827", 2, 4) + P("M-30 -3 L0 -9 L0 9 L-30 3Z", "#e5e7eb", "#475569", 1.5) + "</g>"
b = [divider(), R(30, 200, 210, 14, "#bae6fd", "#64748b", 2.5, 2), blade,
     P("M168 200 A48 48 0 0 0 150 178", "none", TEAL, 3) if False else "", T(88, 168, "Shallow angle", 13, "middle", True, TEAL), tick(220, 150),
     T(130, 250, "Glass only", 15, "middle", True, GREEN),
     R(300, 120, 170, 90, "#dbeafe99", "#64748b", 4, 4), P("M300 210 L470 210", "none", "#f8fafc", 10), P("M300 212 L470 212", "none", "#94a3b8", 3), cross(385, 160),
     T(385, 98, "Acrylic and", 14, "middle", True, RED), T(385, 116, "silicone seals", 14, "middle", True, RED),
     T(385, 250, "Never use a blade here", 15, "middle", True, RED),
     CAP("") if False else ""]
b = [x for x in b if x]
res[6] = W(6, "Use a razor scraper on glass only", "On the left a razor scraper held at a shallow angle against a glass pane, which is correct. On the right an acrylic panel with a silicone seal along its edge is marked with a red cross, because a blade must never be used on acrylic or on silicone seals.", b)

# 10 slow the algae down
def bulb(cx, cy):
    o = circ(cx, cy, 20, "#fde047", "#ca8a04", 3)
    for a in range(8):
        o += L(cx + 28 * math.cos(a * .785), cy + 28 * math.sin(a * .785), cx + 38 * math.cos(a * .785), cy + 38 * math.sin(a * .785), "#ca8a04", 3)
    return o
sunic = circ(260, 130, 22, "#fde047", "#ca8a04", 3) + "".join(L(260 + 30 * math.cos(a * .785), 130 + 30 * math.sin(a * .785), 260 + 40 * math.cos(a * .785), 130 + 40 * math.sin(a * .785), "#ca8a04", 3) for a in range(8))
b = [bulb(90, 130), T(90, 200, "Light on for", 14, "middle", True, INK), T(90, 218, "6 to 8 hours a day", 14, "middle", True, INK), T(90, 238, "(use a timer)", 12, "middle", False, MUTE),
     sunic, circ(260, 130, 54, "none", RED, 5), L(222, 168, 298, 92, RED, 5), T(260, 200, "No direct", 14, "middle", True, INK), T(260, 218, "sunlight", 14, "middle", True, INK),
     tin(400, 120, 58, 40, "", 6), T(430, 106, "Feed", 13, "middle", True, MUTE) if False else "", T(430, 200, "Feed less and do", 14, "middle", True, INK), T(430, 218, "regular water changes", 14, "middle", True, INK),
     CAP("Slow the algae down") if False else ""]
b = [x for x in b if x]
res[10] = W(10, "Slow the algae down", "Three ideas shown as pictures. A lamp for 6 to 8 hours a day with a timer. A sun crossed out for no direct sunlight. A food tin for feeding less and doing regular water changes.", b)

save_alts("glassalgae_alts.json", res)
