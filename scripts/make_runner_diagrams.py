"""Fix-a-squeaky-drawer-runner diagrams (v118). Writes images/fix-squeaky-drawer-runner*.svg and scripts/runner_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from furnlib import *

W = writer("fix-squeaky-drawer-runner")
res = {}


def cabinet_side(x, y, w, h):
    """Cabinet side panel (side view) with a wooden runner rail on it."""
    return wood(x, y, 14, h, 2) + wood(x, y + h - 14, w, 14, 2)


def metal_slide(x, y, ln=240, screws=True, lever=True):
    o = R(x, y, ln, 12, "#cbd5e1", "#475569", 2, 2) + R(x + 30, y + 12, ln - 60, 10, "#94a3b8", "#475569", 2, 2)
    o += "".join(f'<circle cx="{x + 24 + i * 24}" cy="{y + 6}" r="3" fill="#475569"/>' for i in range(0)) if False else ""
    if screws:
        for sx in (x + 14, x + ln / 2, x + ln - 14):
            o += f'<circle cx="{sx}" cy="{y + 6}" r="4.5" fill="#475569" stroke="#1e293b" stroke-width="1.5"/>' + L(sx - 3, y + 3, sx + 3, y + 9, "#e2e8f0", 1.4)
    if lever:
        o += R(x + ln - 50, y + 22, 40, 8, "#ef4444", "#7f1d1d", 1.5, 2)
    return o


# 1 how to take the drawer out (two kinds)
b = [L(262, 56, 262, 276, "#94a3b8", 2, "5 5"),
     wood(40, 190, 190, 16, 2), R(60, 140, 150, 50, "#e0b57a", "#7c4a14", 2.5, 3), arrow(135, 130, 135, 92, TEAL, 5), T(135, 78, "Wooden runner:", 14, "middle", True, INK) if False else "",
     T(135, 70, "Wooden runners:", 15, "middle", True, TEAL), T(135, 232, "Lift the drawer up", 13, "middle", True, INK), T(135, 250, "and out", 13, "middle", True, INK),
     R(290, 150, 200, 12, "#cbd5e1", "#475569", 2, 2), R(320, 162, 140, 10, "#94a3b8", "#475569", 2, 2), R(430, 172, 40, 8, "#ef4444", "#7f1d1d", 1.5, 2),
     arrow(450, 210, 450, 186, TEAL, 4), R(300, 100, 190, 46, "#e0b57a", "#7c4a14", 2.5, 3),
     T(390, 70, "Metal slides:", 15, "middle", True, TEAL), T(390, 232, "Press the small lever", 13, "middle", True, INK), T(390, 250, "on each side", 13, "middle", True, INK),
     T(260, 286, "Pull the drawer fully out first", 14, "middle", True, INK)]
res[1] = W(1, "Take the drawer out", "Two ways to free a drawer. Left: a wooden-runner drawer lifted up and out. Right: a metal slide with a small lever on each side that is pressed to release the drawer.", b)

# 2 listen
b = [wood(60, 190, 200, 14, 2), R(90, 140, 160, 50, "#e0b57a", "#7c4a14", 2.5, 3), arrow(270, 150, 340, 150, TEAL, 4), arrow(340, 180, 270, 180, TEAL, 4),
     T(420, 140, "Slide it in", 14, "middle", True, TEAL), T(420, 158, "and out slowly", 14, "middle", True, TEAL),
     T(420, 192, "Listen for the", 14, "middle", True, INK), T(420, 210, "squeak", 14, "middle", True, RED),
     T(260, 286, "Note which runner or slide makes the noise", 14, "middle", True, INK)]
res[2] = W(2, "Find the noisy runner", "A drawer being slid in and out with arrows in both directions, while you listen to find which runner or slide squeaks.", b)

# 3 clean
b = [wood(60, 150, 400, 16, 3), "".join(f'<ellipse cx="{x}" cy="146" rx="{r}" ry="4" fill="#d4d4d8" stroke="#a1a1aa" stroke-width="1.2"/>' for x, r in ((100, 9), (160, 12), (230, 8), (300, 14), (370, 10), (430, 8))),
     '<g transform="rotate(-10 200 100)">' + R(150, 90, 100, 44, "#ffffff", "#94a3b8", 2.5, 14) + '</g>', arrow(200, 70, 270, 74, TEAL, 3) if False else "",
     lab(300, 146, 400, 90, ["Dust and grit"], "middle", color=RED),
     P("M360 240 L440 240 L460 210 L420 210Z", "#475569", "#1e293b", 2) if False else "",
     T(260, 224, "Wipe along the runner with a dry cloth", 14, "middle", True, INK), T(260, 244, "Use a vacuum in the corners", 14, "middle", True, INK) if False else "",
     T(260, 286, "A vacuum nozzle clears dust from the corners", 14, "middle", True, TEAL)]
res[3] = W(3, "Clean the runner", "A long wooden drawer runner with patches of dust and grit on it and a dry cloth wiping along it, with a note to vacuum the corners.", b)

# 4 screws
b = [wood(40, 130, 440, 18, 3), metal_slide(70, 98, 380, True, False),
     '<g transform="rotate(-25 255 104)">' + R(250, 30, 10, 70, "#94a3b8", "#475569", 1.5, 2) + R(244, 12, 22, 24, "#ef4444", "#7f1d1d", 2, 7) + '</g>',
     curve_arrow(264, 104, 20, -120, 90, TEAL, 3) if False else "", T(390, 190, "Loose screw?", 14, "middle", True, RED), T(390, 208, "Turn clockwise", 14, "middle", True, TEAL), T(390, 226, "until snug", 14, "middle", True, TEAL),
     T(260, 286, "Tighten any screws holding the runner to the cabinet", 14, "middle", True, INK)]
res[4] = W(4, "Check the screws", "A metal drawer slide fixed to a cabinet side with three screws, and a screwdriver turning one of them clockwise until snug.", b)

# 5 candle on wood
b = [wood(50, 170, 420, 18, 3), R(300, 100, 36, 76, "#fef9c3", "#a16207", 2.5, 3), L(318, 100, 318, 90, "#475569", 2), P("M312 92 Q318 76 324 92Z", "#f97316", "#b91c1c", 1.5) if False else "",
     arrow(290, 150, 190, 150, TEAL, 4) if False else arrow(280, 120, 200, 120, TEAL, 4), L(200, 172, 318, 172, "#fde68a", 3),
     T(215, 104, "Rub along", 14, "middle", True, TEAL), T(425, 130, "Candle wax", 14, "middle", True, INK), T(425, 148, "makes wood glide", 14, "middle", True, INK),
     T(260, 286, "Rub the candle along the runner, then slide the drawer to spread it", 14, "middle", True, TEAL) if False else T(260, 286, "Wooden runners: rub a candle along them", 14, "middle", True, TEAL)]
res[5] = W(5, "Wax a wooden runner", "A candle being rubbed along a wooden drawer runner, leaving a thin line of wax so the drawer glides smoothly.", b)

# 6 silicone on metal, no oil on wood
b = [L(262, 56, 262, 276, "#94a3b8", 2, "5 5"),
     metal_slide(40, 170, 190, False, False), R(70, 90, 40, 70, "#e2e8f0", "#475569", 2.5, 6), R(82, 78, 16, 14, "#475569", "#1e293b", 1.5, 2),
     "".join(f'<line x1="{104 + i * 10}" y1="{86 + i * 12}" x2="{116 + i * 10}" y2="{98 + i * 12}" stroke="#38bdf8" stroke-width="3"/>' for i in range(4)),
     T(135, 54, "Metal slides", 15, "middle", True, GREEN), T(135, 240, "Small amount of silicone spray,", 13, "middle", True, INK), T(135, 258, "then wipe off the excess", 13, "middle", True, INK),
     wood(290, 170, 190, 16, 2), P("M360 98 C346 122 346 134 360 134 C374 134 374 122 360 98Z", "#f59e0b", "#92400e", 2), L(334, 90, 392, 146, RED, 7), L(334, 146, 392, 90, RED, 7),
     T(390, 54, "Wooden runners", 15, "middle", True, RED), T(390, 218, "No oily sprays:", 13, "middle", True, RED), T(390, 236, "they attract dust", 13, "middle", True, RED),
     T(260, 286, "Use the right treatment for each kind of runner", 14, "middle", True, INK)]
res[6] = W(6, "Treat each kind correctly", "Left: silicone spray applied to a metal drawer slide. Right: a wooden runner with an oil drop crossed out, because oily sprays attract dust on wood.", b)

# 7 refit and click
b = [wood(300, 56, 180, 14, 2) if False else R(300, 60, 190, 190, "#f1e4cc", "#7c4a14", 3, 4), R(316, 180, 160, 12, "#cbd5e1", "#475569", 2, 2),
     R(40, 130, 230, 50, "#e0b57a", "#7c4a14", 2.5, 3), arrow(280, 156, 330, 156, TEAL, 5),
     R(120, 180, 140, 10, "#94a3b8", "#475569", 2, 2),
     T(400, 100, "Line up the runners", 14, "middle", True, INK), T(400, 118, "then push in", 14, "middle", True, INK) if False else T(400, 118, "then push in until", 14, "middle", True, INK), T(400, 136, "the slides click", 14, "middle", True, GREEN),
     T(260, 286, "Check the drawer is straight before you push it fully in", 14, "middle", True, TEAL)]
res[7] = W(7, "Put the drawer back", "A drawer being pushed back into a cabinet along its slides, with an arrow showing the direction and a note to line up the runners and push until the slides click.", b)

# main
b = [R(110, 50, 300, 210, "#f1e4cc", "#7c4a14", 3, 6), R(130, 70, 260, 80, "#e0b57a", "#7c4a14", 2.5, 4), R(130, 160, 260, 80, "#e0b57a", "#7c4a14", 2.5, 4),
     R(240, 102, 40, 8, "#475569", "#1e293b", 1.5, 3), R(240, 192, 40, 8, "#475569", "#1e293b", 1.5, 3), tick(450, 150), T(450, 190, "Quiet", 15, "middle", True, GREEN)]
res[0] = W(0, "Fix a squeaky drawer runner", "A chest of drawers with two closed drawers and a tick, showing the drawers now glide quietly.", b)

save_alts("runner_alts.json", res)
