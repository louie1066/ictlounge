"""Fix-a-sticking-drawer diagrams (v119). Writes images/fix-sticking-drawer*.svg and scripts/stickingdrawer_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("fix-sticking-drawer")
res = {}
BOX = "#f1e4cc"


def top_view(x=130, y=56, w=260, h=190, gl=10, gr=10, pull=0, rub=(), swell=False):
    """Drawer seen from above, inside a cabinet (side panels left and right, back at the top, front edge at the bottom)."""
    o = R(x - 22, y, 22, h, "url(#gl-wood)", WOODS, 2.2, 2) + R(x + w, y, 22, h, "url(#gl-wood)", WOODS, 2.2, 2) + R(x - 22, y, w + 44, 14, "url(#gl-wood)", WOODS, 2.2, 2)
    dx0, dx1 = x + gl, x + w - gr
    o += R(dx0, y + 26 + pull, dx1 - dx0, h - 26, "#e7c38f", "#7c4a14", 2.5, 3) + R(dx0 + 10, y + 36 + pull, dx1 - dx0 - 20, h - 62, BOX, "#a8702f", 1.6, 2)
    o += R(dx0 - 8, y + h - 14 + pull, dx1 - dx0 + 16, 18, "url(#gl-wood)", WOODS, 2.2, 3) + R(dx0 + (dx1 - dx0) / 2 - 20, y + h - 9 + pull, 40, 6, "#475569", "#1e293b", 1.5, 3)
    for ry in rub:
        o += L(dx0 - 1, y + ry, dx0 - 1, y + ry + 26, RED, 5) + L(dx1 + 1, y + ry + 8, dx1 + 1, y + ry + 34, RED, 5)
    return o


# 0 main
b = [R(120, 50, 280, 210, "#f1e4cc", "#7c4a14", 3, 6), R(136, 66, 248, 56, "#e0b57a", "#7c4a14", 2.5, 4), R(136, 130, 248, 56, "#e0b57a", "#7c4a14", 2.5, 4), R(136, 194, 248, 56, "#e0b57a", "#7c4a14", 2.5, 4),
     R(240, 90, 40, 8, "#475569", "#1e293b", 1.5, 3), R(240, 154, 40, 8, "#475569", "#1e293b", 1.5, 3), R(240, 218, 40, 8, "#475569", "#1e293b", 1.5, 3),
     arrow(300, 158, 372, 158, TEAL, 4) if False else "", tick(450, 140), T(450, 180, "Glides", 15, "middle", True, GREEN), T(450, 198, "smoothly", 15, "middle", True, GREEN)]
res[0] = W(0, "Fix a sticking drawer", "A chest of three drawers seen from the front with a green tick and the words glides smoothly, showing the drawer now slides freely.", b)

# 1 where does it stick
b = [top_view(130, 56, 260, 180, pull=8), arrow(260, 262, 260, 232, TEAL, 4) if False else "",
     "".join(badge(130 + 10 - 22 - 20, y, n) for y, n in ((90, 1), (140, 2), (190, 3))) if False else "",
     T(62, 100, "Back", 15, "middle", True, TEAL), T(62, 150, "Middle", 15, "middle", True, TEAL), T(62, 200, "Front", 15, "middle", True, TEAL),
     arrow(432, 120, 432, 200, TEAL, 4), T(470, 150, "Pull", 14, "middle", True, INK), T(470, 168, "slowly", 14, "middle", True, INK),
     caption("Slide the empty drawer slowly and notice where it catches", 284)]
res[1] = W(1, "Find where it sticks", "A drawer seen from above inside its cabinet. Labels on the left mark near the back, in the middle and near the front, and an arrow on the right shows pulling the drawer slowly towards you.", b)

# 2 pull out: two kinds
wood_run = R(30, 190, 200, 12, "url(#gl-wood)", WOODS, 2, 2) + R(48, 140, 160, 50, "#e0b57a", "#7c4a14", 2.5, 3) + arrow(128, 134, 128, 98, TEAL, 5)
metal_run = R(290, 170, 200, 12, "#cbd5e1", "#475569", 2, 2) + R(310, 182, 160, 10, "#94a3b8", "#475569", 2, 2) + R(430, 192, 38, 8, "#ef4444", "#7f1d1d", 1.5, 2) + R(300, 122, 180, 46, "#e0b57a", "#7c4a14", 2.5, 3) + arrow(448, 236, 448, 204, TEAL, 4)
b = [divider(), panel_title(130, 70, "Wooden runners"), wood_run, T(130, 232, "Lift the front edge a", 14, "middle", True, INK), T(130, 250, "little, then pull out", 14, "middle", True, INK),
     panel_title(390, 70, "Metal slides"), metal_run, T(380, 252, "Press the lever on each side", 14, "middle", True, INK) if False else T(390, 262, "Press the lever on each side", 14, "middle", True, INK),
     caption("Pull straight out as far as it goes. Do not force it", 288, RED)]
res[2] = W(2, "Take the drawer out", "Two ways to free a drawer. On the left, a drawer on wooden runners is lifted slightly at the front before pulling it out. On the right a drawer on metal slides is released by pressing the lever on each side.", b)

# 3 rub marks: top view + zoom
b = [top_view(40, 56, 250, 180, 10, 10, rub=(70,)),
     lab(48, 150, 40, 60, ["Scuffs"], "middle") if False else "",
     zoom_ring(410, 130, 74, R(330, 70, 160, 120, "url(#gl-wood)", WOODS, 3) + P("M350 130 Q410 100 470 132 Q410 160 350 130Z", "#f5deb3", "#92400e", 2.5) + "".join(L(340 + i * 8, 150 + (i % 2) * 6, 350 + i * 8, 112 + (i % 2) * 6, "#92400e", 1.6) for i in range(15))),
     T(410, 232, "Shiny or scuffed", 14, "middle", True, RED), T(410, 250, "patch = rub point", 14, "middle", True, RED),
     lab(61, 112, 61, 276 if False else 276, [""], "middle") if False else "",
     caption("Look for shiny or worn spots on the drawer sides and the frame", 286)]
res[3] = W(3, "Look for rub marks", "On the left a drawer seen from above with red marks on its sides where it touches the cabinet. On the right a magnified circle shows a shiny, scuffed patch on the wood, which is where the drawer rubs.", b)

# 4 inside cabinet
inside = (R(90, 62, 340, 180, "#3b2a1a", "#7c4a14", 3, 6) + R(104, 214, 312, 14, "url(#gl-wood)", WOODS, 2, 2)
          + R(106, 150, 14, 64, "url(#gl-wood)", WOODS, 2, 2) + R(400, 150, 14, 64, "url(#gl-wood)", WOODS, 2, 2)
          + '<g transform="rotate(-8 270 120)">' + R(210, 112, 120, 12, "#fbbf24", "#92400e", 2, 6) + R(210, 112, 16, 12, "#ef4444", "#7f1d1d", 1.5, 3) + "</g>"
          + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="#d6d3d1" stroke="#a8a29e" stroke-width="1.5"/>' for x, y, r in ((160, 196, 10), (330, 200, 13), (370, 192, 8), (220, 204, 8))))
b = [f'<g transform="translate(-60,0)">{inside}</g>', lab(240, 118, 440, 96, ["Object caught", "at the back"], "middle"), lab(270, 202, 430, 236, ["Dust and crumbs"], "middle"),
     caption("Look in the empty cabinet with a torch, and clear anything out", 288)]
res[4] = W(4, "Look inside the cabinet", "The empty inside of a cabinet seen from the front, with a pencil caught across the back and balls of dust and crumbs on the floor of the opening.", b)

# 5 runners good vs bad
good = R(30, 160, 200, 18, "url(#gl-wood)", WOODS, 2.5, 2) + "".join(screw_head(x, 169, 5) for x in (58, 130, 202))
bad = (R(290, 160, 90, 18, "url(#gl-wood)", WOODS, 2.5, 2) + R(386, 150, 100, 18, "url(#gl-wood)", WOODS, 2.5, 2) + L(380, 156, 392, 176, "#2e1608", 3) + screw_head(312, 169, 5) + screw_head(446, 159, 5, ang=20))
b = [divider(), panel_title(130, 74, "Sound runner"), good, R(40, 120, 180, 40, "#e0b57a", "#7c4a14", 2.5, 3), tick(130, 220), T(130, 262, "Straight and firmly fixed", 14, "middle", True, GREEN),
     panel_title(390, 74, "Damaged runner"), bad, R(300, 112, 180, 38, "#e0b57a", "#7c4a14", 2.5, 3) if False else "", cross(390, 220), T(390, 262, "Cracked, loose or worn", 14, "middle", True, RED),
     caption("A runner is the strip or rail the drawer slides on", 288, INK) if False else ""]
res[5] = W(5, "Check the runners", "Two drawer runners. On the left a straight runner held firmly by screws, with a green tick. On the right a runner snapped in two with one screw tilted, marked with a red cross.", b)

# 6 tighten screws
b = [R(40, 180, 440, 16, "url(#gl-wood)", WOODS, 2.5, 2), "".join(screw_head(x, 188, 7) for x in (90, 190, 290, 390)),
     '<g transform="rotate(-18 290 182)">' + R(285, 72, 10, 110, "#94a3b8", "#475569", 1.5, 2) + R(279, 38, 22, 40, "#ef4444", "#7f1d1d", 2, 7) + "</g>",
     curve_arrow(290, 168, 22, 200, 470, TEAL, 3), T(420, 120, "Turn clockwise", 14, "middle", True, TEAL), T(420, 138, "until snug", 14, "middle", True, TEAL),
     T(110, 120, "Check every screw", 14, "middle", True, INK), T(110, 138, "on the runner", 14, "middle", True, INK),
     caption("Tighten any loose screws on the runners and the drawer front", 286)]
res[6] = W(6, "Tighten loose screws", "A drawer runner fixed with four screws. A screwdriver turns one of them clockwise with a curved arrow, to tighten any screw that has worked loose.", b)

# 7 weather
b = [divider(), top_view(34, 78, 170, 164, 14, 14), top_view(294, 78, 170, 164, 4, 4, rub=(60,)),
     T(130, 62, "Dry weather", 15, "middle", True, GREEN), T(390, 62, "Damp weather", 15, "middle", True, RED), T(390, 262, "Wood swells and rubs", 14, "middle", True, RED), T(130, 262, "Small gap each side", 14, "middle", True, INK) if False else T(130, 262, "Small gap each side", 14, "middle", True, GREEN),
     caption("Wood swells in damp air, so the drawer can stick", 288) if False else ""]
res[7] = W(7, "Is the weather the cause?", "Two drawers seen from above. On the left, in dry weather, the drawer has a small gap on each side. On the right, in damp weather, the wood has swollen and the drawer rubs the cabinet sides, marked in red.", b)

# 8 wax
rail = lambda x, y, w: R(x, y, w, 16, "url(#gl-wood)", WOODS, 2.5, 2)
candle = R(0, 0, 30, 70, "#fef9c3", "#a16207", 2.5, 3) + L(15, 0, 15, -12, "#475569", 2.5)
soap = R(0, 0, 80, 48, "#bae6fd", "#0369a1", 2.5, 14) + T(40, 30, "SOAP", 14, "middle", True, "#0369a1")
b = [divider(), panel_title(130, 66, "Candle"), rail(30, 190, 200), '<g transform="translate(112,120)">' + candle + "</g>", arrow(104, 150, 50, 150, TEAL, 4), L(50, 188, 128, 188, "#fde68a", 3),
     panel_title(390, 66, "Or a bar of soap"), rail(290, 190, 200), '<g transform="translate(350,146)">' + soap + "</g>", arrow(340, 160, 310, 160, TEAL, 4) if False else arrow(430, 130, 330, 130, TEAL, 4), L(310, 188, 430, 188, "#bae6fd", 3),
     T(130, 238, "Rub along the runner", 14, "middle", True, INK), T(130, 256, "and the sides that touch", 14, "middle", True, INK),
     T(390, 238, "A thin even layer is enough", 14, "middle", True, INK),
     caption("Wax or soap helps the wood slide", 288, TEAL)]
res[8] = W(8, "Wax the runners", "Two ways to lubricate a wooden runner. On the left a candle is rubbed along the runner leaving a thin line of wax. On the right a bar of soap is rubbed along a runner leaving a thin line of soap.", b)

# 9 refit & test
b = [top_view(60, 50, 260, 180, 10, 10), arrow(392, 100, 392, 190, TEAL, 4), arrow(436, 190, 436, 100, TEAL, 4),
     T(414, 82, "In and out", 14, "middle", True, TEAL), T(414, 222, "Several times", 14, "middle", True, INK), T(414, 240, "to spread the wax", 14, "middle", True, INK),
     caption("Put the drawer back and slide it in and out several times", 286)]
res[9] = W(9, "Refit and test", "A drawer seen from above back in its cabinet, with arrows pointing in both directions to show sliding it in and out several times to spread the wax.", b)

# 10 pencil marks
side = R(40, 110, 440, 96, "url(#gl-wood)", WOODS, 3, 4) + "".join(f'<line x1="48" y1="{gy}" x2="472" y2="{gy}" stroke="#a8702f" stroke-width="1" opacity=".45"/>' for gy in range(120, 204, 10))
shine = "".join(P(f"M{x - 30} 160 Q{x} 138 {x + 30} 160 Q{x} 182 {x - 30} 160Z", "#f5deb3", "#92400e", 2, .85) for x in (150, 360))
b = [side, shine, f'<circle cx="150" cy="160" r="38" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>', f'<circle cx="360" cy="160" r="38" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>',
     pencil(392, 60, 28),
     T(150, 236, "Mark each shiny spot", 14, "middle", True, RED), T(360, 236, "with a pencil circle", 14, "middle", True, RED),
     caption("Side of the drawer: ring every patch that is shiny or scuffed", 286)]
res[10] = W(10, "Mark the rub spots", "The wooden side of a drawer with two shiny worn patches, each ringed with a red dashed circle to show where to sand.", b)

# 11 sanding
mask = P("M30 20 Q60 -4 90 20 L84 56 Q60 70 36 56Z", "#f8fafc", "#475569", 2.5) + P("M30 28 Q4 30 0 52 M90 28 Q116 30 120 52", "none", "#64748b", 2.5)
b = [side, shine, R(112, 74, 100, 40, "#fde68a", "#92400e", 2.5, 4) + R(106, 112, 112, 8, "#d6d3d1", "#78716c", 2, 2),
     arrow(236, 152, 330, 152, TEAL, 5) if False else "", arrow(112, 238, 220, 238, TEAL, 4) if False else "",
     T(90, 238, "Sand with the grain,", 14, "start", True, INK), T(90, 256, "never across it", 14, "start", True, INK),
     '<g transform="translate(336,40) scale(.7)">' + mask + "</g>", T(452, 140, "Dust mask", 14, "middle", True, TEAL) if False else "",
     caption("Fine sandpaper on a block. Only the marked spots, lightly", 286)]
b.insert(3, arrow(220, 62, 300, 62, TEAL, 4)); b.insert(3, arrow(220, 62, 130, 62, TEAL, 4))
b.append(T(424, 66, "Wear a", 14, "start", True, TEAL)); b.append(T(424, 84, "dust mask", 14, "start", True, TEAL))
res[11] = W(11, "Sand the marked spots", "A sanding block with fine sandpaper on the wooden side of a drawer, moved back and forth along the grain over a marked patch. A dust mask is shown to the right as a reminder to wear one.", b)

save_alts("stickingdrawer_alts.json", res)
