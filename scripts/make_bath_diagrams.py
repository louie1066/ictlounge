"""Seal-a-bath-with-silicone diagrams (v117). Writes images/seal-bath-with-silicone*.svg and scripts/bath_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *

W = writer("seal-bath-with-silicone")
res = {}
SIL = "#e5e7eb"


def tiles(x, y, w, h, step=40):
    o = R(x, y, w, h, "url(#gl-tile)", "#7dd3fc", 1.5)
    for i in range(1, int(w // step) + 1):
        o += L(x + i * step, y, x + i * step, y + h, "#7dd3fc", 1.5)
    for j in range(1, int(h // step) + 1):
        o += L(x, y + j * step, x + w, y + j * step, "#7dd3fc", 1.5)
    return o


def section(cx=250, cy=190, bead=None, tape=False, gap=True, bw=230):
    """Cross-section: tiled wall to the left of x=cx, bath rim top at y=cy to the right."""
    o = tiles(cx - 190, cy - 130, 190, 190, 38) + R(cx, cy, bw, 60, "url(#gl-bath)", "#94a3b8", 2.5)
    o += L(cx, cy, cx + bw, cy, "#64748b", 2.5)
    if gap:
        o += R(cx - 3, cy - 2, 6, 62, "#0f172a", "#0f172a", 0.5)
    if tape:
        o += R(cx - 5, cy - 120, 5, 80, "#f5deb3", "#b45309", 1.5) + R(cx + 40, cy - 5, 120, 5, "#f5deb3", "#b45309", 1.5)
    if bead == "old":
        o += P(f"M{cx - 4} {cy - 50} Q{cx + 2} {cy - 6} {cx + 52} {cy} L{cx - 4} {cy}Z", "#a3a3a3", "#525252", 2)
        o += "".join(f'<circle cx="{cx + dx}" cy="{cy - dy}" r="3" fill="#3f3f46"/>' for dx, dy in [(6, 8), (14, 4), (4, 22), (20, 8), (8, 34)])
    elif bead == "new":
        o += P(f"M{cx - 4} {cy - 46} Q{cx + 2} {cy - 6} {cx + 46} {cy} L{cx - 4} {cy}Z", "#f1f5f9", "#475569", 2)
    elif bead == "wet":  # fat round bead before smoothing
        o += P(f"M{cx - 4} {cy - 56} Q{cx + 40} {cy - 40} {cx + 56} {cy} L{cx - 4} {cy}Z", "#f1f5f9", "#475569", 2)
    return o


# 2 fill the bath
b = [tiles(20, 52, 480, 100, 40), R(40, 148, 440, 100, "url(#gl-bath)", "#94a3b8", 2.5, 16), R(62, 168, 396, 62, "#7dd3fc", "#0284c7", 2, 8),
     T(260, 204, "Bath filled with water", 15, "middle", True, "#075985"),
     arrow(120, 120, 120, 146, TEAL, 4), arrow(400, 120, 400, 146, TEAL, 4),
     T(260, 276, "Leave it full until the sealant has set", 14, "middle", True, TEAL),
     T(130, 92, "The weight opens", 14, "start", True, INK) if False else T(260, 104, "The weight opens the gap to its widest", 14, "middle", True, INK)]
res[2] = W(2, "Fill the bath", "A bath full of water below a tiled wall, with arrows pushing down on the rim, showing the weight opens the gap between bath and wall to its widest.", b)

# 3 cut out old sealant
b = [section(250, 190, "old"),
     '<g transform="rotate(-55 232 140)">' + R(224, 50, 20, 80, "#fbbf24", "#92400e", 2, 3) + P("M224 130 L244 130 L234 166Z", "#e2e8f0", "#475569", 2) + '</g>',
     dashed(232, 150, 232, 195, RED, 2) if False else "",
     lab(262, 178, 380, 110, ["Old sealant, grey", "and mouldy"], "start"),
     T(260, 286, "Cut along BOTH edges, blade away from you", 14, "middle", True, RED)]
res[3] = W(3, "Cut the old sealant out", "Cross-section of the corner between a tiled wall and a bath with old grey, mouldy sealant, and a craft knife cutting along the edge. A warning says to cut away from your body.", b)

# 5 clean with meths
b = [R(60, 170, 90, 90, "#fef9c3", "#a16207", 2.5, 12), R(84, 138, 42, 36, "#a16207", "#78350f", 2, 4), R(72, 192, 66, 40, "#ffffff", "#a16207", 1.5, 2), T(105, 218, "Methylated", 11, "middle", True, "#a16207"), T(105, 230, "spirits", 11, "middle", True, "#a16207"),
     '<g transform="rotate(-10 250 190)">' + R(190, 160, 120, 60, "#ffffff", "#94a3b8", 2.5, 18) + L(204, 190, 296, 190, "#cbd5e1", 1.5) + '</g>',
     arrow(330, 178, 360, 178, TEAL, 4) if False else "",
     R(350, 120, 140, 110, "#fef2f2", RED, 2.5, 10), P("M420 138 C405 158 408 172 416 176 C412 164 424 160 420 138Z M420 146 C432 160 436 176 424 186 C412 192 402 182 404 172 C410 190 428 182 420 146Z", "#f97316", "#b91c1c", 1.5),
     L(382, 140, 458, 220, RED, 7), L(382, 220, 458, 140, RED, 7), T(420, 250, "No flames, heaters,", 13, "middle", True, RED), T(420, 267, "or cigarettes", 13, "middle", True, RED),
     T(150, 285, "Wipe the joint, then let it dry fully", 14, "middle", True, INK)]
res[5] = W(5, "Clean the joint", "A bottle of methylated spirits and a cloth for wiping the joint clean, beside a box showing a flame crossed out, warning against flames, heaters and cigarettes.", b)

# 6 masking tape
b = [section(250, 190, None, tape=True), hdim(250, 290, 178) if False else "",
     lab(250, 150, 140, 70, ["Tape on wall"], "middle", below=True) if False else "",
     T(130, 62, "Tape on the wall", 14, "middle", True, "#92400e"), L(130, 70, 245, 90, "#92400e", 1.5),
     T(400, 150, "Tape on the bath", 14, "middle", True, "#92400e"), L(400, 157, 340, 186, "#92400e", 1.5),
     dim(250, 160, 290, 160, TEAL, 2.5), T(270, 146, "5 mm", 14, "middle", True, TEAL),
     vdim(230, 150, 190), T(222, 175, "5 mm", 14, "end", True, TEAL)]
res[6] = W(6, "Tape either side of the joint", "Cross-section of the corner between a tiled wall and a bath with masking tape on the wall and on the bath rim, each about five millimetres from the corner.", b)

# 7 cut the nozzle
b = [P("M120 150 L250 130 L250 200 L120 180Z", "#f1f5f9", "#475569", 2.5), P("M250 134 L330 156 L330 176 L250 196Z", "#94a3b8", "#475569", 2.5),
     L(296, 160, 340, 240, RED, 4, "6 5") if False else "", dashed(312, 134, 352, 192, RED, 2.5), P("M330 156 L344 166 L344 176 L330 176Z", "#cbd5e1", "#475569", 2),
     f'<g transform="translate(0,0)">{pill(250, 270, "Cut at an angle, small hole", "#ecfeff", TEAL, TEAL, 14)}</g>',
     lab(334, 160, 330, 100, ["Dashed line = cut", "(you can always cut more)"], "start", color=RED),
     lab(190, 170, 110, 90, ["Cartridge"], "middle")]
res[7] = W(7, "Cut the nozzle", "A silicone cartridge with a cone nozzle, and a red dashed line across the tip showing where to cut at an angle to make a small hole.", b)

# 8 squeeze the bead (elevation)
b = [tiles(20, 52, 480, 110, 40), R(20, 162, 480, 90, "url(#gl-bath)", "#94a3b8", 2.5), R(20, 110, 480, 6, "#f5deb3", "#b45309", 1.2), R(20, 170, 480, 6, "#f5deb3", "#b45309", 1.2),
     R(20, 126, 300, 36, "#ffffff", "#94a3b8", 1.5, 8), R(20, 130, 296, 28, "#f1f5f9", "none", 0, 12),
     '<g transform="translate(300,0)">' + R(0, 0, 0, 0) + '</g>',
     P("M316 128 L380 108 L440 70 L470 82 L396 134 L330 158Z", "#fbbf24", "#92400e", 2), P("M330 144 L316 160", stroke="#94a3b8", sw=7),
     arrow(300, 100, 240, 100, TEAL, 4), T(200, 92, "Move along steadily", 14, "end", True, TEAL) if False else T(270, 84, "Move steadily this way", 14, "middle", True, TEAL),
     T(260, 276, "One pass, no stopping, bead fills the gap", 14, "middle", True, INK)]
res[8] = W(8, "Squeeze the bead", "A sealant gun running along the joint between wall tiles and bath, leaving a continuous white bead of silicone between two strips of masking tape.", b)

# 9 smooth (section, bigger) with finger
b = [section(240, 190, "wet", tape=True),
     f'<ellipse cx="318" cy="142" rx="30" ry="40" fill="#fbcfe8" stroke="#9d174d" stroke-width="2.5" transform="rotate(35 318 142)"/>',
     arrow(330, 190, 380, 130, TEAL, 3) if False else "",
     lab(334, 130, 372, 84, ["Wet gloved finger", "or smoothing tool"], "start"),
     curve_arrow(0, 0, 0, 0, 0) if False else "",
     T(250, 286, "Press lightly and wipe once along the bead", 14, "middle", True, INK)]
res[9] = W(9, "Smooth the bead", "Cross-section of a fat sealant bead in the corner between wall and bath, with a gloved finger pressing and smoothing it into a neat concave shape between the tape strips.", b)

# 10 peel tape
b = [tiles(20, 52, 480, 110, 40), R(20, 162, 480, 90, "url(#gl-bath)", "#94a3b8", 2.5), R(20, 128, 480, 30, "#f1f5f9", "#475569", 2, 14),
     P("M20 118 L300 118 Q340 118 360 70 L372 76 Q350 134 300 128 L20 128Z", "#f5deb3", "#b45309", 2),
     P("M20 172 L300 172 Q340 172 360 216 L372 210 Q350 160 300 164 L20 164Z", "#f5deb3", "#b45309", 2),
     arrow(380, 66, 440, 50, TEAL, 4), arrow(380, 220, 440, 236, TEAL, 4), T(260, 276, "Pull the tape away from the bead, slowly, straight away", 14, "middle", True, INK)]
res[10] = W(10, "Peel off the tape", "Two strips of masking tape peeled back away from a smooth white sealant bead, with arrows showing the direction to pull before the silicone skins over.", b)

# 11 cure
b = [R(40, 150, 220, 100, "url(#gl-bath)", "#94a3b8", 2.5, 14), R(56, 166, 188, 62, "#7dd3fc", "#0284c7", 2, 8), T(150, 204, "Keep it full", 14, "middle", True, "#075985"),
     clock(370, 150, 60, minutes=None), T(370, 190, "24 h", 20, "middle", True, TEAL), T(370, 242, "Leave it for the time on the", 13, "middle", True, TEAL), T(370, 260, "cartridge, often 24 hours", 13, "middle", True, TEAL),
     T(150, 276, "No showers, no touching", 14, "middle", True, RED)]
res[11] = W(11, "Wait for it to set", "A full bath beside a clock marked 24 hours, showing the sealant must be left untouched and the bath kept full for the time printed on the cartridge.", b)

# 12 check result
def panel(x0, bad=False, sc=0.68):
    cx = cy = 200
    inner = section(cx, cy, "new", gap=False, bw=120)
    if bad:
        inner += R(cx - 5, cy - 46, 5, 40, "#0f172a") + f'<circle cx="{cx + 26}" cy="{cy - 8}" r="6" fill="#0f172a"/>'
    return f'<g transform="translate({x0 - sc * cx:.1f},{180 - sc * cy:.1f}) scale({sc})">{inner}</g>'
b = [panel(130), panel(390, True), L(262, 56, 262, 280, "#94a3b8", 2, "5 5"), T(130, 54, "Good", 16, "middle", True, GREEN), T(390, 54, "Bad", 16, "middle", True, RED),
     tick(130, 252), cross(390, 252), T(130, 282, "Smooth, joined to both sides", 13, "middle", True, GREEN), T(390, 282, "Gaps or bubbles: redo it", 13, "middle", True, RED)]
res[12] = W(12, "Check the finished seal", "Left: a smooth sealant bead sticking to both bath and wall, with a tick. Right: a bead with a gap and an air bubble, with a cross meaning it should be redone.", b)

# main: finished elevation
b = [tiles(20, 20, 480, 150, 40), R(20, 170, 480, 100, "url(#gl-bath)", "#94a3b8", 2.5), R(20, 160, 480, 14, "#f1f5f9", "#475569", 2, 7),
     L(20, 167, 500, 167, "#ffffff", 4), tick(260, 222) if False else tick(250, 218), T(260, 262, "A neat, continuous seal", 16, "middle", True, GREEN)]
res[0] = W(0, "Seal a bath with silicone", "A bath meeting a tiled wall with a neat, continuous white line of silicone sealant along the joint.", b)

save_alts("bath_alts.json", res)
