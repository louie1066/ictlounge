"""Fix-squeaky-floorboard diagrams (v120). Writes images/fix-squeaky-floorboard*.svg and scripts/floorboard_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("fix-squeaky-floorboard")
res = {}
WOODL, WOODD = "#e9c995", "#a16207"


def joist(x, w, y0=130, y1=262):
    return R(x, y0, w, y1 - y0, "#d6a45f", WOODD, 2.2, 0) + "".join(L(x + 6, y, x + w - 6, y + 8, "#b7822f", 1.2) for y in range(y0 + 20, y1 - 10, 28))


def board(x0, x1, y=96, h=34):
    return R(x0, y, x1 - x0, h, WOODL, WOODD, 2.2, 0)


def pipe(cx, cy, r=11):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f59e0b" stroke="#92400e" stroke-width="2.5"/><circle cx="{cx}" cy="{cy}" r="{r - 5}" fill="#fff7ed" stroke="#92400e" stroke-width="1.5"/>'


def cable(cx, cy):
    return f'<circle cx="{cx}" cy="{cy}" r="7" fill="#1f2937" stroke="#0f172a" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="3" fill="#ef4444"/>'


def screw(x, top, length, head=12):
    return R(x - head / 2, top - 5, head, 6, "url(#gl-steel)", "#334155", 1.8, 2) + R(x - 2.5, top, 5, length, "url(#gl-steel)", "#334155", 1.6, 1) + L(x - 2.5, top + 8, x + 2.5, top + 12, "#334155", 1) + L(x - 2.5, top + 20, x + 2.5, top + 24, "#334155", 1) + L(x - 2.5, top + 32, x + 2.5, top + 36, "#334155", 1)


# 0 main: screw through board into joist
b = [board(40, 480), joist(210, 60), screw(240, 98, 84), tick(430, 190),
     lab(240, 104, 130, 70, ["Screw through the board", "into the joist"], "middle"), 
     T(120, 214, "Joist", 15, "middle", True, "#7c4a03"), T(430, 232, "Squeak gone", 15, "middle", True, GREEN),
     caption("Screw the loose board down into the joist below", 288)]
res[0] = W(0, "Fix a squeaky floorboard", "A slice through a floor showing a floorboard on top of a wooden joist, with a screw going down through the board into the joist to hold it tight, and a green tick.", b)

# 2 find the joist: top view
bd = "".join(R(30 + i * 48, 66, 46, 190, WOODL, WOODD, 2, 0) for i in range(8))
nails = "".join(f'<circle cx="{30 + i * 48 + 23}" cy="{cy}" r="4" fill="#475569" stroke="#1e293b" stroke-width="1"/>' for i in range(8) for cy in (118, 214))
lines = L(30, 118, 414, 118, "#0f766e", 2.4, "7 5") + L(30, 214, 414, 214, "#0f766e", 2.4, "7 5")
b = [bd, nails, lines, vdim(436, 118, 214), T(444, 162, "About", 14, "start", True, TEAL), T(444, 180, "40 cm", 14, "start", True, TEAL),
     lab(414, 118, 470, 92, ["Joist"], "middle", color=TEAL) if False else "",
     T(35, 274, "Each line of nail heads sits over a joist", 14, "start", True, INK)]
res[2] = W(2, "Find the joist", "A floor seen from above with eight boards. Two rows of nail heads, shown with dashed lines, run across the boards about forty centimetres apart. Each row sits over a hidden joist.", b)

# 3 what is under the floor
b = [board(30, 490), joist(80, 44), joist(238, 44), joist(396, 44), pipe(180, 190), cable(340, 180),
     tick(260, 66), cross(180, 66) if False else "", cross(180, 70), cross(340, 70),
     lab(181, 202, 181, 242, ["Water or", "gas pipe"], "middle", below=True),
     lab(340, 188, 340, 242, ["Electric", "cable"], "middle", below=True),
     T(260, 100, "", 1), T(260, 228, "Drill only over a joist", 14, "middle", True, GREEN) if False else "",
     caption("Drill only straight over a joist. Pipes and cables run between", 288)]
res[3] = W(3, "Pipes and cables", "A slice through a floor with three wooden joists. A water pipe and an electric cable run in the gaps between the joists. A green tick marks drilling directly over the middle joist and red crosses mark the gaps where you must not drill.", b)

# 4 screw length
b = [board(40, 300, 90, 40), joist(150, 120, 130, 250), screw(210, 90, 94, 14),
     vdim(330, 90, 130), T(342, 115, "20 mm board", 13, "start", True, INK),
     vdim(330, 130, 184), T(342, 161, "25 mm in joist", 13, "start", True, INK),
     vdim(462, 90, 184), T(462, 206, "Whole screw", 14, "middle", True, TEAL), T(462, 224, "45-50 mm", 14, "middle", True, TEAL),
     caption("Choose a screw about 25 mm longer than the board is thick", 288)]
res[4] = W(4, "Choose the screw length", "A slice through a floorboard and joist with a screw. Measurements show the board is about 20 millimetres thick, the screw goes about 25 millimetres into the joist, and the whole screw is 45 to 50 millimetres long.", b)

save_alts("floorboard_alts.json", res)
