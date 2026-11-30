"""clean-aquarium-filter-sponge diagrams (v123)."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aqualib import *

W = writer("clean-aquarium-filter-sponge")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)
OLD = "#d9c9a3"


def impeller(cx, cy, r=26):
    o = circ(cx, cy, r + 8, "#e5e7eb", "#475569", 3)
    for k in range(4):
        a = math.radians(k * 90 + 20)
        o += E(cx + r * 0.55 * math.cos(a), cy + r * 0.55 * math.sin(a), r * 0.55, r * 0.22, "#94a3b8", "#475569", 1.5, k * 90 + 20)
    return o + circ(cx, cy, 5, "#374151", "#111827", 1.5)


# 0 main: parts of a sponge/internal filter
b = [R(50, 70, 100, 44, "#374151", "#111827", 2.5, 8), R(50, 114, 100, 120, "#e5e7eb", "#475569", 2.5, 6), "".join(L(62, 128 + 12 * k, 138, 128 + 12 * k, "#94a3b8", 2) for k in range(8)),
     R(104, 74, 38, 14, "#9ca3af", "#475569", 1.5, 3),
     sponge(220, 150, 90, 66), arrow(214, 184, 156, 184, TEAL, 3) if False else arrow(212, 184, 158, 184, TEAL, 3.5),
     impeller(400, 170, 30),
     lab(100, 80, 40, 50, ["Motor: never open it"], "start") if False else T(100, 58, "Motor: never open it", 13, "middle", True, RED),
     T(265, 236, "Sponge", 14, "middle", True, INK), T(400, 236, "Impeller", 14, "middle", True, INK), T(400, 254, "(the small spinning part)", 12, "middle", False, MUTE),
     T(100, 256, "Intake", 14, "middle", True, INK),
     CAP("The parts of a simple filter") if False else ""]
b = [x for x in b if x]
res[0] = W(0, "Clean an aquarium filter sponge", "The parts of a simple internal aquarium filter: a body with a dark motor on top that must never be opened, a yellow sponge that slides out, and a small round impeller with blades that spins inside.", b)

# 4 squeeze the sponge in old tank water
b = [bucket2(150, 150, 220, 100, 0.6, OLD, "#d6b98c", "#92400e"),
     sponge(224, 96, 72, 50), P("M246 146 L244 190", "none", "#92400e", 3, 0.6), P("M274 146 L276 190", "none", "#92400e", 3, 0.6), drop(244, 170, 0.9, "#a16207"), drop(276, 176, 0.9, "#a16207"),
     arrow(180, 118, 218, 118, TEAL, 3.5), arrow(340, 118, 302, 118, TEAL, 3.5),
     T(260, 226, "Old tank water", 14, "middle", True, INK),
     T(260, 66, "Squeeze gently until the water", 14, "middle", True, TEAL), T(260, 84, "coming out looks cleaner", 14, "middle", True, TEAL),
     CAP("") if False else ""]
b = [x for x in b if x]
res[4] = W(4, "Squeeze the sponge in old tank water", "A yellow sponge held over a bucket of old tank water and squeezed from both sides by arrows. Brown dirty water drips from the sponge into the bucket.", b)

# 5 never under the tap
tap = R(70, 50, 120, 22, "url(#gl-steel)", "#475569", 2.5, 8) + R(160, 50, 30, 60, "url(#gl-steel)", "#475569", 2.5, 6) + R(90, 36, 30, 16, "#dc2626", "#7f1d1d", 2, 4)
b = [tap, P("M175 112 Q175 150 175 178", "none", "#38bdf8", 8), sponge(140, 178, 72, 52),
     circ(175, 168, 90, "none", RED, 7), L(112, 105, 238, 231, RED, 7),
     T(390, 130, "Never rinse the sponge", 15, "middle", True, RED), T(390, 150, "under the tap", 15, "middle", True, RED),
     T(390, 182, "Chlorine in tap water kills", 13, "middle", False, MUTE), T(390, 198, "the helpful bacteria", 13, "middle", False, MUTE)]
res[5] = W(5, "Never rinse the sponge under the tap", "A tap running water onto a yellow sponge inside a red crossed-out circle. A note says never to rinse the sponge under the tap, because chlorine in tap water kills the helpful bacteria.", b)

# 6 clean the impeller with a soft brush
brush = f'<g transform="translate(262 136) rotate(35)">' + R(0, 0, 100, 14, "#92400e", "#451a03", 1.5, 7) + R(-26, -3, 32, 20, "#a16207", "#451a03", 1.5, 3) + "".join(L(-24 + 5 * k, 17, -24 + 5 * k, 28, "#d6a96a", 2) for k in range(6)) + "</g>"
b = [bucket2(110, 120, 200, 110, 0.64, OLD, "#d6b98c", "#92400e"),
     impeller(210, 170, 32), brush, T(210, 252, "Clean it in the bucket water", 14, "middle", True, INK),
     lab(190, 150, 80, 80, ["Impeller or intake:", "use a soft brush"], "start") if False else T(130, 90, "Soft brush", 14, "middle", True, MUTE) if False else T(350, 212, "Soft brush", 13, "start", True, MUTE)]
res[6] = W(6, "Clean the impeller and intake", "A small round impeller with blades sitting in a bucket of old tank water while a soft brush cleans it.", b)

save_alts("filtersponge_alts.json", res)
