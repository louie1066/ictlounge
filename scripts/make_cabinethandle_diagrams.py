"""Replace-a-cabinet-handle diagrams (v119). Writes images/replace-cabinet-handle*.svg and scripts/cabinethandle_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("replace-cabinet-handle")
res = {}
DOOR = "url(#gl-door)"


def door_face(x=150, y=50, w=220, h=210):
    return R(x, y, w, h, DOOR, "#8a5a25", 2.5, 4)


def bar_handle(x1, x2, y, k=1.0):
    """Bar handle seen from the front: bar with a post at each end (posts hidden behind it)."""
    return R(x1 - 10, y - 8 * k, x2 - x1 + 20, 16 * k, STEEL, "#475569", 2.2, 8 * k)


def holes(x1, x2, y, r=6):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#3b2a1a" stroke="#2e1608" stroke-width="1.5"/>' for x in (x1, x2))


def screw_back(cx, cy, r=8):
    return screw_head(cx, cy, r, "cross")


def side(screw="ok", handle=True, hold=False, thick=60):
    """Door in side section. Front is on the left. thick = door thickness in drawing units. Screws come from the back (right)."""
    x0 = 230
    o = R(x0, 50, thick, 210, "url(#gl-wood)", WOODS, 2.5, 2)
    if handle:
        o += R(x0 - 70, 100, 22, 110, STEEL, "#475569", 2.2, 8)           # handle bar (side)
        for py in (112, 190):
            o += R(x0 - 48, py, 48, 12, "#cbd5e1", "#475569", 2, 2)       # posts
    xb = x0 + thick
    for sy, ok in ((118, True), (196, True)):
        ln = {"ok": 82, "short": 50, "long": 124}[screw] + (thick - 60)
        col = "#ef4444" if screw == "long" else "#475569"
        o += R(xb - ln + 0, sy + 4, ln, 4, "#94a3b8", col, 1.4, 1) + R(xb, sy - 2, 8, 16, "#94a3b8", "#475569", 1.8, 2)
    return o


# 0 main
b = [door_face(), bar_handle(210, 310, 150), holes(210, 310, 150) if False else "", tick(430, 130), T(430, 170, "Handle firm", 14, "middle", True, GREEN), T(430, 188, "and straight", 14, "middle", True, GREEN)]
res[0] = W(0, "Replace a cabinet handle", "A cabinet door seen from the front with a new bar handle fixed across the middle and a green tick, showing the handle is firm and straight.", b)

# 1 how is it fixed
b = [divider(), panel_title(130, 66, "Front of the door"), R(50, 84, 160, 150, DOOR, "#8a5a25", 2.5, 4), bar_handle(90, 170, 160), T(130, 262, "You see only the handle", 14, "middle", True, INK),
     panel_title(390, 66, "Back of the door"), R(310, 84, 160, 150, "#c99a5b", "#8a5a25", 2.5, 4), screw_back(350, 160, 10), screw_back(430, 160, 10),
     lab(430, 160, 440, 214 if False else 214, [""], "middle") if False else "", T(390, 262, "Screw heads fix it", 14, "middle", True, TEAL),
     caption("Open the door or drawer and look at the back", 288) if False else ""]
res[1] = W(1, "See how it is fixed", "Two views of the same door. On the left the front shows only the handle. On the right the back shows two screw heads that hold the handle on.", b)

# 2 measure centre to centre
b = [divider(), panel_title(130, 66, "Centre to centre"), R(30, 84, 200, 130, "#c99a5b", "#8a5a25", 2.5, 4), f'<circle cx="70" cy="150" r="14" fill="#3b2a1a"/>', f'<circle cx="190" cy="150" r="14" fill="#3b2a1a"/>',
     hdim(70, 190, 188), L(70, 150, 70, 196, "#94a3b8", 1.4, "4 3"), L(190, 150, 190, 196, "#94a3b8", 1.4, "4 3"), tick(130, 240),
     panel_title(390, 66, "Not edge to edge"), R(290, 84, 200, 130, "#c99a5b", "#8a5a25", 2.5, 4), f'<circle cx="330" cy="150" r="14" fill="#3b2a1a"/>', f'<circle cx="450" cy="150" r="14" fill="#3b2a1a"/>',
     hdim(316, 464, 188, RED), cross(390, 240),
     caption("Measure from the middle of one hole to the middle of the other", 288) if False else ""]
b.append(T(130, 274, "Correct", 14, "middle", True, GREEN)); b.append(T(390, 274, "Wrong", 14, "middle", True, RED))
res[2] = W(2, "Measure the hole spacing", "Two doors with two screw holes. On the left a double arrow runs from the middle of one hole to the middle of the other, which is correct. On the right the arrow runs from the outer edge of one hole to the outer edge of the other, which is wrong.", b)

# 3 door thickness
b = [side(handle=False), vdim(0, 0, 0) if False else "", hdim(230, 290, 36) , T(260, 24, "", 1),
     L(230, 40, 230, 54, "#94a3b8", 1.4), L(290, 40, 290, 54, "#94a3b8", 1.4),
     lab(260, 150, 400, 130, ["Door thickness:", "measure it with a", "tape measure or ruler"], "start") if False else T(400, 130, "Door thickness:", 14, "middle", True, TEAL), T(400, 148, "measure across the", 14, "middle", True, INK), T(400, 166, "edge in millimetres", 14, "middle", True, INK),
     T(110, 150, "Front", 15, "middle", True, MUTE), caption("You need this to choose screws that are the right length", 286)]
b = [x for x in b if x]
b[2] = hdim(230, 290, 36)
res[3] = W(3, "Door thickness", "The door seen from its edge, with a double arrow across its thickness. A note says to measure the thickness in millimetres, because it decides the screw length.", b)

# 4 handle or knob
knob = f'<circle cx="390" cy="150" r="26" fill="url(#gl-steel)" stroke="#475569" stroke-width="2.5"/><circle cx="390" cy="150" r="10" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5"/>'
b = [divider(), panel_title(130, 66, "Two holes"), R(30, 84, 200, 130, DOOR, "#8a5a25", 2.5, 4), bar_handle(70, 190, 150), T(130, 250, "Buy a handle with", 14, "middle", True, INK), T(130, 268, "the same spacing", 14, "middle", True, INK),
     panel_title(390, 66, "One hole"), R(290, 84, 200, 130, DOOR, "#8a5a25", 2.5, 4), knob, T(390, 250, "Buy a knob", 14, "middle", True, INK)]
res[4] = W(4, "Choose the replacement", "Two doors. On the left a door with two screw holes carries a bar handle, so buy a handle with the same spacing. On the right a door with one hole carries a round knob, so buy a knob.", b)

# 5 take the old handle off: side + back
b = [side(), arrow(110, 150, 170, 150, TEAL, 4) if False else "", T(106, 150, "Hold the", 14, "middle", True, TEAL), T(106, 168, "handle", 14, "middle", True, TEAL), T(106, 186, "steady", 14, "middle", True, TEAL),
     '<g transform="rotate(90 330 124)">' + R(325, 118, 10, 70, "#94a3b8", "#475569", 1.5, 2) + R(319, 188, 22, 40, "#ef4444", "#7f1d1d", 2, 7) + "</g>" if False else "",
     R(300, 112, 70, 12, "#94a3b8", "#475569", 1.5, 2), R(370, 106, 40, 24, "#ef4444", "#7f1d1d", 2, 8), curve_arrow(325, 160, 20, 200, 480, TEAL, 3) if False else "",
     T(350, 160, "Unscrew from", 14, "middle", True, TEAL), T(350, 178, "the back", 14, "middle", True, TEAL),
     caption("One hand holds the handle at the front, the other unscrews at the back", 286)]
res[5] = W(5, "Undo the screws", "The door seen from its edge with the handle on the front. The handle is held steady at the front while a screwdriver turns a screw from the back.", b)

b = [R(110, 50, 300, 190, "#c99a5b", "#8a5a25", 2.5, 4), screw_back(190, 145, 12), screw_back(330, 145, 12),
     '<g transform="rotate(25 190 145)">' + R(185, 60, 10, 78, "#94a3b8", "#475569", 1.5, 2) + R(179, 26, 22, 40, "#ef4444", "#7f1d1d", 2, 7) + "</g>",
     curve_arrow(190, 145, 26, 120, -150, TEAL, 3),
     T(260, 214, "Turn anticlockwise", 14, "middle", True, TEAL) if False else T(260, 220, "Turn anticlockwise to loosen", 14, "middle", True, TEAL),
     caption("Keep the handle held from the front so it cannot drop and scratch the door", 286, INK) if False else caption("Undo one screw, then the other. Keep hold of the handle", 286)]
res[6] = W(6, "Screws on the back", "The back of a cabinet door with two screw heads. A screwdriver sits on the left one and a curved arrow shows it being turned anticlockwise to loosen it.", b)

# 7 screw length
def mini_side(x, kind, label, ok):
    o = ""
    o += R(x, 80, 44, 120, "url(#gl-wood)", WOODS, 2.2, 2) + R(x - 46, 100, 16, 80, STEEL, "#475569", 2, 6) + R(x - 30, 118, 30, 10, "#cbd5e1", "#475569", 1.8, 2) + R(x - 30, 152, 30, 10, "#cbd5e1", "#475569", 1.8, 2)
    ln = {"short": 28, "ok": 64, "long": 104}[kind]
    col = "#ef4444" if kind != "ok" else "#475569"
    o += R(x + 44 - ln, 120, ln, 5, "#94a3b8", col, 1.5, 1) + R(x + 44, 114, 7, 17, "#94a3b8", "#475569", 1.6, 2)
    o += T(x - 6, 226, label, 14, "middle", True, GREEN if ok else RED)
    return o
b = [mini_side(80, "short", "Too short", False), mini_side(260, "ok", "Right length", True), mini_side(440, "long", "Too long", False),
     tick(254, 60) if False else tick(262, 62), cross(82, 62), cross(442, 62), caption("The screw should reach well into the handle, without poking out", 270, INK) if False else T(260, 262, "It must grip the handle without poking out", 14, "middle", True, INK)]
res[7] = W(7, "Check the screw length", "Three side views of a door with a handle screw. The first screw is too short and does not reach the handle. The second reaches into the handle correctly. The third is too long and pokes out through the handle.", b)

# 8 hold and start by hand
b = [side(handle=True), hand(150, 150, 1.4), T(110, 232, "Hold the handle", 14, "middle", True, TEAL), T(110, 250, "against the front", 14, "middle", True, TEAL),
     R(330, 104, 60, 6, "#94a3b8", "#475569", 1.5, 1), R(390, 98, 8, 18, "#94a3b8", "#475569", 1.6, 2), arrow(430, 108, 400, 108, TEAL, 3) if False else "",
     curve_arrow(404, 150, 18, 200, 480, TEAL, 3), T(380, 188, "Start each screw", 14, "middle", True, TEAL), T(380, 206, "by turning it by hand", 14, "middle", True, TEAL),
     caption("A few turns by hand first, so the screw goes in straight", 286)]
res[8] = W(8, "Fit the new handle", "The door seen from its edge with the new handle held against the front by one hand. A screw is being started by hand from the back with a curved arrow showing the turn.", b)

# 9 tighten alternately
b = [R(110, 50, 300, 190, "#c99a5b", "#8a5a25", 2.5, 4), screw_back(190, 145, 12), screw_back(330, 145, 12), badge(190, 112, 1), badge(330, 112, 2),
     curve_arrow(190, 145, 26, 200, 480, TEAL, 3), curve_arrow(330, 145, 26, 200, 480, TEAL, 3),
     T(260, 214, "A little on 1, a little on 2, and repeat", 14, "middle", True, TEAL), caption("Tighten in turns so the handle pulls down evenly", 286)]
res[9] = W(9, "Tighten in turns", "The back of a cabinet door with two screws numbered one and two, each with a clockwise arrow, showing they are tightened a little at a time in turns.", b)

# 10 straight?
b = [divider(), panel_title(130, 66, "Straight"), R(40, 84, 180, 130, DOOR, "#8a5a25", 2.5, 4), bar_handle(80, 180, 150), L(30, 150, 230, 150, "#94a3b8", 1.5, "5 4"), tick(130, 244),
     panel_title(390, 66, "Crooked"), R(300, 84, 180, 130, DOOR, "#8a5a25", 2.5, 4), '<g transform="rotate(-9 390 150)">' + bar_handle(340, 440, 150) + "</g>", L(290, 150, 490, 150, "#94a3b8", 1.5, "5 4"), cross(390, 244),
     caption("Look from the front: the handle should be level with the door edge", 288) if False else ""]
res[10] = W(10, "Check it is straight", "Two doors with bar handles. On the left the handle is level with a dashed guide line, with a green tick. On the right the handle is tilted against the line, with a red cross.", b)

save_alts("cabinethandle_alts.json", res)
