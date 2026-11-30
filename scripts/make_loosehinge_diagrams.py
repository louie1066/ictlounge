"""Tighten-a-loose-cabinet-hinge diagrams (v119). Writes images/loose-hinge*.svg and scripts/loosehinge_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("loose-hinge")
res = {}
DOOR = "url(#gl-door)"
FRAME = "#a8702f"


def cabinet(x=132, y=48, w=266, h=210, gap=9):
    """Closed cabinet door seen from the front: frame behind, door in front, hinge side on the left."""
    return R(x, y, w, h, "#b98547", WOODS, 2.5, 4) + R(x + gap, y + gap, w - 2 * gap, h - 2 * gap, DOOR, "#8a5a25", 2.5, 3) + E(x + w - 34, y + h / 2, 7, 7, "url(#gl-steel)", "#475569", 2)


def flat_hinge(cx, y, h=60, lw=34, screws=2, kn=11):
    """Flat (butt) hinge: knuckle in the middle, a leaf on each side with screws."""
    o = R(cx - lw - kn / 2, y + 3, lw, h - 6, STEEL, "#475569", 2, 3) + R(cx + kn / 2, y + 3, lw, h - 6, STEEL, "#475569", 2, 3) + R(cx - kn / 2, y, kn, h, "#94a3b8", "#334155", 2, 5)
    ys = [y + h * (i + 1) / (screws + 1) for i in range(screws)]
    for sy in ys:
        o += screw_head(cx - lw / 2 - kn / 2, sy, 6) + screw_head(cx + lw / 2 + kn / 2, sy, 6)
    return o


def cup_hinge(x, y):
    """Concealed (cup) hinge seen from the front: round cup in the door, arm, plate on the cabinet."""
    o = R(x + 34, y + 30, 130, 24, "url(#gl-steel)", "#475569", 2, 4)
    o += R(x + 150, y + 6, 30, 72, STEEL, "#475569", 2, 4) + screw_head(x + 165, y + 20, 6) + screw_head(x + 165, y + 64, 6)
    o += R(x - 8, y + 4, 56, 76, STEEL, "#475569", 2, 8) + f'<circle cx="{x + 20}" cy="{y + 42}" r="22" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>'
    o += screw_head(x - 1, y + 14, 6) + screw_head(x - 1, y + 70, 6)
    o += f'<circle cx="{x + 84}" cy="{y + 42}" r="6" fill="#64748b" stroke="#1e293b" stroke-width="1.8"/><circle cx="{x + 118}" cy="{y + 42}" r="6" fill="#64748b" stroke="#1e293b" stroke-width="1.8"/>'
    return o


def wood_block(x, y, w, h):
    return wood(x, y, w, h, 3)


def hole(x, y, w, h):
    return R(x, y, w, h, "#4a2a12", "#2e1608", 1.5, 1)


def stick(x, y1, y2, col="#f1d9b0"):
    return R(x, y1, 5, y2 - y1, col, "#7c4a14", 1.2, 2)


# 0 main
b = [cabinet(132, 40, 266, 218), flat_hinge(150, 70, 56, 12, 2, 9), flat_hinge(150, 192, 56, 12, 2, 9),
     curve_arrow(262, 150, 70, 200, 310, TEAL, 4) if False else "", arrow(300, 150, 360, 150, TEAL, 3) if False else "",
     lab(150, 98, 70, 76, ["Hinge"], "middle"), lab(150, 222, 70, 270, ["Hinge"], "middle", below=True), tick(450, 150), T(450, 190, "Door sits", 14, "middle", True, GREEN), T(450, 208, "level", 14, "middle", True, GREEN)]
res[0] = W(0, "Tighten a loose cabinet hinge", "A closed cabinet door seen from the front with a hinge at the top and bottom of its left edge and a green tick, showing the door sits level.", b)

# 1 where the hinges are
b = [cabinet(132, 52, 266, 200), flat_hinge(150, 78, 52, 12, 2, 9), flat_hinge(150, 172, 52, 12, 2, 9),
     f'<circle cx="150" cy="104" r="30" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="5 4"/>', f'<circle cx="150" cy="198" r="30" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="5 4"/>',
     lab(120, 104, 70, 150, ["Hinges are on", "the edge that", "swings"], "middle") if False else T(66, 148, "Hinges are on", 14, "middle", True, TEAL) + T(66, 166, "the edge that", 14, "middle", True, TEAL) + T(66, 184, "swings open", 14, "middle", True, TEAL),
     caption("Open the door and look at the edge where it is joined to the cabinet")]
res[1] = W(1, "Find the hinges", "A cabinet door seen from the front with a dashed ring round the hinge at the top and the hinge at the bottom of the left edge, the side that swings open.", b)

# 1b types
b = [divider(), panel_title(130, 66, "Flat hinge"), flat_hinge(130, 90, 120, 52, 3, 18), T(130, 232, "Metal leaves and a", 14, "middle", True, INK), T(130, 250, "pin you can see", 14, "middle", True, INK),
     panel_title(390, 66, "Concealed hinge"), cup_hinge(300, 110), T(390, 232, "Round cup set into the door", 14, "middle", True, INK), T(390, 250, "and an arm to the cabinet", 14, "middle", True, INK),
     caption("Hinges come in two common kinds", 288)]
res[2] = W(2, "Two kinds of hinge", "Two hinges side by side. Left: a flat hinge with two metal leaves with screws and a pin between them. Right: a concealed hinge with a round cup that sits in the door, an arm and a plate on the cabinet.", b)

# 2 find the loose hinge
b = [cabinet(132, 54, 266, 190), flat_hinge(150, 80, 52, 12, 2, 9), flat_hinge(150, 168, 52, 12, 2, 9),
     arrow(352, 228, 352, 186, TEAL, 5), arrow(412, 134, 412, 178, TEAL, 5) if False else "",
     T(448, 120, "Lift the", 14, "middle", True, TEAL), T(448, 138, "free edge", 14, "middle", True, TEAL), T(448, 156, "gently", 14, "middle", True, TEAL),
     T(66, 130, "Watch and feel", 14, "middle", True, INK), T(66, 148, "which hinge", 14, "middle", True, INK), T(66, 166, "moves", 14, "middle", True, RED),
     caption("The loose hinge shifts or clicks when you lift")]
res[3] = W(3, "Find the loose hinge", "A cabinet door seen from the front with an upward arrow on its free edge, showing you gently lift it and watch which of the two hinges on the other edge moves.", b)

# 3 support
b = [R(120, 246, 290, 14, "url(#gl-wood)", WOODS, 2, 2), R(150, 56, 230, 162, DOOR, "#8a5a25", 2.5, 3), E(352, 130, 7, 7, STEEL, "#475569", 2),
     flat_hinge(150, 70, 50, 12, 2, 9), flat_hinge(150, 160, 50, 12, 2, 9),
     poly([(222, 246), (342, 246), (342, 218)], "#e0b57a", "#7c4a14", 2.5),
     f'<circle cx="336" cy="238" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>', L(340, 238, 396, 238, "#64748b", 1.5), T(402, 243, "Wooden wedge", 14, "start", True, INK),
     T(66, 120, "Or ask a", 14, "middle", True, TEAL), T(66, 138, "helper to", 14, "middle", True, TEAL), T(66, 156, "hold it", 14, "middle", True, TEAL),
     caption("Hold the door up so it cannot sag or drop while you work", 284)]
res[4] = W(4, "Support the door", "A cabinet door with a small wooden wedge pushed under its bottom edge to hold its weight. A note says a helper can hold the door instead.", b)

# 4 screwdriver fit
head = lambda cx, cy: f'<circle cx="{cx}" cy="{cy}" r="58" fill="url(#gl-steel)" stroke="#334155" stroke-width="3"/>' + L(cx - 38, cy, cx + 38, cy, "#1e293b", 12) + L(cx, cy - 38, cx, cy + 38, "#1e293b", 12)
tip_ok = L(130 - 36, 140, 130 + 36, 140, "#e11d48", 11) + L(130, 140 - 36, 130, 140 + 36, "#e11d48", 11)
tip_bad = L(390 - 14, 140, 390 + 14, 140, "#e11d48", 4) + L(390, 140 - 14, 390, 140 + 14, "#e11d48", 4)
b = [divider(), zoom_ring(130, 140, 74, head(130, 140) + tip_ok), zoom_ring(390, 140, 74, head(390, 140) + tip_bad),
     T(130, 244, "Tip fills the slot: good", 14, "middle", True, GREEN), T(390, 244, "Tip too small: it will slip", 14, "middle", True, RED),
     caption("Pick a screwdriver that fits the screw head snugly", 286)]
res[5] = W(5, "Choose the right screwdriver", "Two magnified screw heads with cross slots. On the left the red screwdriver tip fills the slot, which is good. On the right the tip is much smaller than the slot and would slip.", b)

# 5 door-side screws
def big_hinge(leaf_hi=None):
    o = R(40, 80, 150, 140, "url(#gl-door)", "#8a5a25", 2.5, 3) + R(330, 80, 150, 140, "#b98547", WOODS, 2.5, 3)
    o += R(190, 70, 140, 14, "#e2e8f0") if False else ""
    o += flat_hinge(260, 80, 140, 70, 3, 22)
    return o
def hl(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{TEAL}" stroke-width="3.5" stroke-dasharray="6 5"/>'
b = [big_hinge(), hl(177, 76, 76, 148), curve_arrow(214, 150, 22, 200, 480, TEAL, 3),
     T(100, 150, "Door", 15, "middle", True, MUTE), T(405, 150, "Cabinet", 15, "middle", True, MUTE),
     T(222, 252, "Door-side leaf", 14, "middle", True, TEAL),
     caption("Tighten each screw on the door-side leaf, one at a time", 286)]
res[6] = W(6, "Tighten the door-side screws", "A close-up of a flat hinge between the door on the left and the cabinet on the right. A dashed box marks the leaf fixed to the door and a clockwise arrow shows its screws being tightened.", b)

b = [big_hinge(), hl(269, 76, 76, 148), curve_arrow(306, 150, 22, 200, 480, TEAL, 3),
     T(100, 150, "Door", 15, "middle", True, MUTE), T(405, 150, "Cabinet", 15, "middle", True, MUTE),
     T(300, 252, "Cabinet-side leaf", 14, "middle", True, TEAL),
     caption("Then tighten the screws on the cabinet-side leaf", 286)]
res[7] = W(7, "Tighten the cabinet-side screws", "A close-up of a flat hinge between the door on the left and the cabinet on the right. A dashed box marks the leaf fixed to the cabinet and a clockwise arrow shows its screws being tightened.", b)

# 7 snug
ok_in = R(40, 150, 200, 80, "url(#gl-wood)", WOODS, 3) + R(70, 120, 140, 34, STEEL, "#475569", 3, 3) + R(130, 100, 20, 24, "#94a3b8", "#475569", 2, 3)
bad_in = (R(300, 150, 200, 80, "url(#gl-wood)", WOODS, 3) + R(330, 138, 140, 22, STEEL, "#475569", 3, 3) + R(390, 120, 20, 22, "#94a3b8", "#475569", 2, 3)
          + P("M400 160 L380 200 L388 230 M400 160 L426 196 L420 230 M400 160 L400 230", "none", "#2e1608", 2.5))
b = [divider(), zoom_ring(135, 150, 76, ok_in), zoom_ring(390, 150, 76, bad_in), tick(34, 150), cross(290, 150),
     T(135, 250, "Snug: stop turning", 14, "middle", True, GREEN), T(390, 250, "Too tight: wood splits", 14, "middle", True, RED),
     caption("Stop as soon as the screw feels firm", 286)]
res[8] = W(8, "Do not overtighten", "Two magnified cross-sections of a screw in wood. On the left the screw sits firmly in the hinge leaf, which is snug. On the right the screw has been turned too far and cracks radiate through the wood.", b)

# 8 check the door
def gapdoor(cx, ang=0, big=False):
    o = R(cx - 100, 80, 200, 150, "#b98547", WOODS, 2.5, 3)
    o += f'<g transform="rotate({ang} {cx} 155)">' + R(cx - 90, 90, 180, 130, DOOR, "#8a5a25", 2.5, 3) + "</g>"
    return o
b = [divider(), gapdoor(135, 0), gapdoor(390, -4), T(135, 56, "Even gap all round", 15, "middle", True, GREEN), T(390, 56, "Uneven gap: door is tilted", 15, "middle", True, RED),
     tick(135, 252), cross(390, 252), caption("Open and close the door, then check how it sits", 288) if False else ""]
res[9] = W(9, "Check the door", "Two cabinet doors seen from the front. The left door sits square with an even gap all round, with a green tick. The right door is tilted with an uneven gap and a red cross.", b)

# 9 worn hole
wornhole = (R(60, 120, 200, 110, "url(#gl-wood)", WOODS, 3) + P("M140 120 L134 150 L142 176 L136 200 L146 230 L186 230 L196 200 L188 176 L198 150 L190 120Z", "#4a2a12", "#2e1608", 2)
            + R(154, 104, 22, 90, "url(#gl-steel)", "#475569", 2, 2) + R(144, 94, 42, 12, "#94a3b8", "#475569", 2, 3)
            + "".join(L(154, 114 + i * 10, 176, 120 + i * 10, "#64748b", 1.6) for i in range(8)) + curve_arrow(165, 90, 30, 200, 470, TEAL, 3))
b = [wornhole, lab(190, 188, 300, 150, ["Worn hole: the", "screw thread has", "nothing to grip"], "start"), T(165, 262, "", 1),
     caption("If the screw just spins, the hole has worn out", 286)]
res[10] = W(10, "A worn screw hole", "Cross-section of wood with a wide, ragged screw hole. A screw sits loosely inside with gaps either side, and a curved arrow shows it spinning without gripping.", b)

# 10 fill with glued sticks
b = [wood_block(60, 150, 240, 100), hole(150, 150, 40, 80), stick(156, 90, 170), stick(165, 82, 176), stick(174, 90, 170), stick(183, 98, 168),
     arrow(170, 62, 170, 80, TEAL, 4) if False else "", glue_bottle(420, 110, 1.0),
     lab(168, 130, 270, 112, ["Cocktail sticks", "dipped in wood glue"], "start") if False else "", T(300, 96, "", 1),
          caption("Dip wooden cocktail sticks in wood glue and push them in", 288) if False else ""]
b.append(lab(186, 120, 250, 112, ["Wooden cocktail", "sticks dipped in glue"], "start"))
b.append(caption("Push the glued sticks in until the hole is packed full", 288))
res[11] = W(11, "Fill the worn hole", "Cross-section of a block of wood with a worn hole. Four wooden cocktail sticks dipped in wood glue are being pushed into the hole to pack it full. A glue bottle stands to the right.", b)

# 11 trim
b = [wood_block(60, 170, 300, 80), hole(160, 170, 40, 80), stick(160, 130, 190), stick(169, 126, 190), stick(178, 132, 190), stick(187, 128, 190),
     '<g transform="rotate(-8 280 150)">' + P("M210 146 L290 146 L290 158 L210 158Z", "#e2e8f0", "#475569", 2) + R(290, 142, 80, 22, "#f97316", "#7c2d12", 2, 8) + "</g>",
     arrow(250, 120, 340, 110, TEAL, 4) if False else "",
     lab(200, 150, 392, 90, ["Cut flush with the", "wood surface"], "end") if False else "",
     T(420, 120, "Craft knife:", 14, "middle", True, TEAL), T(420, 138, "cut the ends", 14, "middle", True, INK), T(420, 156, "level with", 14, "middle", True, INK), T(420, 174, "the wood", 14, "middle", True, INK),
     caption("Cut away from your fingers and keep them clear of the blade", 286, RED)]
res[12] = W(12, "Trim the sticks flush", "Cross-section of a block of wood with four dry cocktail sticks standing out of the filled hole. A craft knife lies flat against the surface, ready to cut the ends level with the wood.", b)

# 12 pilot hole
goggles = (E(430, 90, 18, 12, "#e0f2fe", "#0369a1", 2.5) + E(466, 90, 18, 12, "#e0f2fe", "#0369a1", 2.5) + L(448, 90, 448, 90, "#0369a1", 2) + P("M412 90 Q404 90 402 98 M484 90 Q492 90 494 98", "none", "#0369a1", 3))
b = [wood_block(60, 170, 300, 80), R(160, 170, 40, 80, "#f1d9b0", "#7c4a14", 1.5, 1), R(176, 170, 8, 56, "#4a2a12", "#2e1608", 1, 1),
     R(176, 110, 8, 70, "#94a3b8", "#475569", 1.6, 1), R(166, 70, 28, 44, "#334155", "#1e293b", 2, 6), arrow(180, 56, 180, 96, TEAL, 4) if False else "",
     f'<g transform="translate(0,-36)">{goggles}</g>', T(448, 86, "Wear eye", 14, "middle", True, TEAL), T(448, 104, "protection", 14, "middle", True, TEAL),
     lab(184, 200, 280, 150, ["Pilot hole: narrower", "than the screw"], "start"),
     caption("Drill a thin starter hole in the middle of the filled hole", 288)]
res[13] = W(13, "Drill a pilot hole", "Cross-section of wood where the filled hole has a thin pilot hole being drilled down its middle by a drill bit. Safety glasses are drawn to the right as a reminder to wear eye protection.", b)

# 14 refit
b = [R(40, 80, 150, 140, DOOR, "#8a5a25", 2.5, 3), R(330, 80, 150, 140, "#b98547", WOODS, 2.5, 3), flat_hinge(260, 80, 140, 70, 3, 22),
     '<g transform="rotate(-35 214 120)">' + R(209, 20, 10, 66, "#94a3b8", "#475569", 1.5, 2) + R(203, 0, 22, 24, "#ef4444", "#7f1d1d", 2, 7) + "</g>" if False else "",
     curve_arrow(214, 150, 22, 200, 480, TEAL, 3), T(100, 150, "Door", 15, "middle", True, MUTE), T(405, 150, "Cabinet", 15, "middle", True, MUTE),
     caption("Line the hinge up, start the screw by hand, then tighten until snug", 286)]
res[14] = W(14, "Refit the hinge", "A close-up of a flat hinge between a door and a cabinet with a clockwise arrow on a screw, showing the hinge refitted and the screw tightened until snug.", b)

# 15 final check
b = [cabinet(132, 48, 266, 200), flat_hinge(150, 74, 52, 12, 2, 9), flat_hinge(150, 170, 52, 12, 2, 9),
     curve_arrow(262, 150, 60, 0, -50, TEAL, 4) if False else "", tick(450, 120), T(450, 160, "Opens freely", 14, "middle", True, GREEN), T(450, 178, "Even gap", 14, "middle", True, GREEN),
     caption("The door should swing freely, sit level and close with an even gap", 286)]
res[15] = W(15, "Check the result", "A closed cabinet door with a hinge at the top and bottom of its left edge and a green tick, with notes that it opens freely and has an even gap.", b)

save_alts("loosehinge_alts.json", res)
