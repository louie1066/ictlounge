"""Hang-a-picture-straight diagrams (v117). Writes images/hang-picture-straight*.svg and scripts/picture_alts.json.
Run: python3 scripts/make_picture_diagrams.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *

SLUG = "hang-picture-straight"
W = writer(SLUG)
res = {}
WALL = "url(#gl-wall)"


def wall(x=20, y=48, w=480, h=232):
    return R(x, y, w, h, WALL, "#cbd5e1", 1.5, 6)


def frame(x, y, w, h, art="#bae6fd", tilt=0):
    g = (R(x, y, w, h, "url(#gl-wood)", "#7c4a14", 2, 3) + R(x + 9, y + 9, w - 18, h - 18, art, "#64748b", 1.5)
         + P(f"M{x+9} {y+h-9} L{x+w*0.38} {y+h*0.45} L{x+w*0.55} {y+h*0.68} L{x+w*0.7} {y+h*0.5} L{x+w-9} {y+h-9}Z", "#4ade80", "#15803d", 1.5)
         + f'<circle cx="{x+w*0.78}" cy="{y+h*0.28}" r="{min(w,h)*0.07:.0f}" fill="#fde047" stroke="#ca8a04"/>')
    if tilt:
        return f'<g transform="rotate({tilt} {x+w/2} {y+h/2})">{g}</g>'
    return g


# ---- step 1: weigh the picture --------------------------------------------------------------------
b = [R(60, 232, 220, 30, "url(#gl-steel)", "#475569", 2, 8), R(150, 238, 60, 18, "#0f172a", "#0f172a", 1, 3),
     T(180, 252, "4 kg", 14, "middle", True, "#4ade80"),
     frame(95, 130, 150, 100), L(95, 232, 245, 232, "#475569", 2),
     T(180, 288, "Bathroom scales show the weight", 14, "middle", True, INK),
     R(330, 100, 160, 110, "#fffbeb", AMBER, 2.5, 8), T(410, 126, "Picture hook pack", 14, "middle", True, AMBER),
     T(410, 156, "holds up to", 14, "middle", False, INK), T(410, 182, "10 kg", 26, "middle", True, INK),
     tick(300, 160), T(410, 232, "Hook rating must be", 14, "middle", True, GREEN), T(410, 250, "MORE than the weight", 14, "middle", True, GREEN)]
res[1] = W(1, "Weigh the picture", "A framed picture standing on bathroom scales that read 4 kilograms, next to a picture hook pack marked as holding up to 10 kilograms, with a tick.", b)

# ---- step 2: check the wall -----------------------------------------------------------------------
sock = lambda x, y: R(x - 18, y - 18, 36, 36, "#f8fafc", "#475569", 2, 5) + R(x - 9, y - 9, 18, 18, "#e2e8f0", "#64748b", 1.5, 3) + L(x - 4, y - 2, x - 4, y + 3, "#0f172a", 2.5) + L(x + 4, y - 2, x + 4, y + 3, "#0f172a", 2.5)
b = [wall(),
     R(100, 56, 40, 200, "#ef4444", "none", 0, 4, 0.14) if False else f'<rect x="96" y="54" width="48" height="190" rx="6" fill="#ef4444" fill-opacity=".15" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 5"/>',
     f'<rect x="376" y="54" width="48" height="150" rx="6" fill="#ef4444" fill-opacity=".15" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 5"/>',
     sock(120, 224),
     R(386, 160, 28, 40, "#f8fafc", "#475569", 2, 4) + R(393, 170, 14, 20, "#e2e8f0", "#64748b", 1.5, 3),
     tick(262, 120) , f'<circle cx="262" cy="120" r="30" fill="none" stroke="{GREEN}" stroke-width="3" stroke-dasharray="5 4"/>',
     lab(120, 224, 215, 232, ["Socket"], "start"), lab(400, 180, 345, 226, ["Switch"], "end"),
     T(262, 176, "Safe spot", 15, "middle", True, GREEN),
     T(120, 270, "Red = cables and pipes", 13, "middle", True, RED), T(120, 272 - 0, "", 1),
     T(372, 270, "may run straight up or down", 13, "middle", True, RED)]
res[2] = W(2, "Check the wall", "A wall with a socket and a light switch. Red dashed strips straight above and below each show where hidden cables may run. A green circle between them marks a safe spot.", b)

# ---- step 3: height -------------------------------------------------------------------------------
fl = 268
b = [wall(), R(20, fl, 480, 12, "#cbd5e1", "#94a3b8", 1.5, 3),
     dashed(110, 130, 410, 130, "#64748b"), T(180, 122, "Eye level", 13, "start", True, MUTE),
     f'<circle cx="150" cy="134" r="16" fill="#fcd9b6" stroke="#78350f" stroke-width="2"/>',
     L(150, 150, 150, 215, "#334155", 7), L(150, 215, 136, fl, "#334155", 7), L(150, 215, 164, fl, "#334155", 7), L(150, 165, 132, 200, "#334155", 6), L(150, 165, 168, 200, "#334155", 6),
     frame(250, 86, 130, 88), f'<circle cx="315" cy="130" r="4" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>',
     T(315, 76, "Centre of picture", 14, "middle", True, TEAL),
     vdim(430, 130, fl), T(442, 206, "145 to", 14, "start", True, TEAL), T(442, 224, "150 cm", 14, "start", True, TEAL), dashed(380, 130, 430, 130, TEAL, 1.5), dashed(400, fl, 430, fl, TEAL, 1.5)]
res[3] = W(3, "Choose the height", "A person stands beside a wall. A dashed line at their eye level runs through the centre of a framed picture. An arrow shows the centre is 145 to 150 centimetres above the floor.", b)

# ---- step 4: wire and measurement A ----------------------------------------------------------------
b = [R(100, 58, 300, 200, "#c9a26b", "#7c4a14", 3, 4), R(112, 70, 276, 176, "#e8d4b0", "#a8702f", 1.5),
     R(140, 140, 14, 22, "url(#gl-steel)", "#475569", 1.5, 3), R(346, 140, 14, 22, "url(#gl-steel)", "#475569", 1.5, 3),
     L(147, 148, 250, 98, "#334155", 2.5), L(353, 148, 250, 98, "#334155", 2.5),
     arrow(250, 112, 250, 84, TEAL, 4), T(262, 94, "Pull wire tight", 14, "start", True, TEAL),
     dashed(100, 58, 430, 58, TEAL, 1.5), dashed(250, 98, 430, 98, TEAL, 1.5), vdim(420, 58, 98),
     f'<circle cx="452" cy="78" r="13" fill="{TEAL}"/>', T(452, 84, "A", 16, "middle", True, "#fff"),
     lab(147, 152, 190, 215, ["Wire fixing"], "middle", below=True), T(250, 282, "Back of the picture", 14, "middle", True, MUTE)]
res[4] = W(4, "Measure the wire", "The back of a picture frame with a wire between two fixings, pulled tight upwards. A double arrow labelled A measures from the top edge of the frame down to the highest point of the wire.", b)

# ---- step 5: top-of-frame line ---------------------------------------------------------------------
b = [wall(), L(190, 100, 350, 100, "#475569", 2.5), '<g transform="rotate(35 365 90)">' + R(352, 70, 12, 56, "#fbbf24", "#92400e", 1.5, 2) + P("M352 126 L358 142 L364 126Z", "#fde68a", "#92400e", 1.5) + '</g>',
     f'<rect x="190" y="100" width="160" height="118" fill="#bae6fd" fill-opacity=".25" stroke="#64748b" stroke-width="2" stroke-dasharray="7 5"/>',
     T(270, 168, "Picture will hang", 14, "middle", True, MUTE), T(270, 186, "down from here", 14, "middle", True, MUTE),
     lab(270, 100, 230, 76, "Pencil line = TOP of the frame", "middle", color=TEAL)]
res[5] = W(5, "Mark the top edge", "A wall with a short light pencil line and a pencil beside it. A dashed outline below the line shows where the picture will hang.", b)

# ---- step 6: measure down A ------------------------------------------------------------------------
b = [wall(), L(130, 90, 390, 90, "#475569", 2.5),
     f'<rect x="130" y="90" width="260" height="130" fill="#bae6fd" fill-opacity=".2" stroke="#64748b" stroke-width="2" stroke-dasharray="7 5"/>',
     R(262, 90, 24, 78, "#fde047", "#a16207", 1.5, 2)] + [L(262, 90 + i * 10, 270 if i % 2 else 275, 90 + i * 10, "#78350f", 1.5) for i in range(1, 8)] + [
     cross(274, 136, RED), vdim(318, 90, 136), f'<circle cx="348" cy="113" r="13" fill="{TEAL}"/>', T(348, 119, "A", 16, "middle", True, "#fff"),
     dashed(286, 136, 318, 136, TEAL, 1.5),
     lab(274, 136, 236, 142, ["Hook goes here"], "end", color=RED),
     T(270, 256, "Tape measure: same distance A as step 4", 14, "middle", True, INK)]
res[6] = W(6, "Measure down", "A tape measure hangs from the pencil line. A double arrow labelled A shows the same distance as the wire measurement, ending at a red cross where the hook will go.", b)

# ---- step 7: tape and cross -------------------------------------------------------------------------
b = [wall(), '<g transform="rotate(-4 260 150)">' + R(150, 100, 220, 100, "#f5deb3", "#b45309", 2, 3) + '</g>',
     L(235, 150, 285, 150, RED, 5), L(260, 125, 260, 175, RED, 5), 
     '<g transform="rotate(35 420 120)">' + R(408, 80, 14, 70, "#fbbf24", "#92400e", 1.5, 2) + P("M408 150 L415 168 L422 150Z", "#fde68a", "#92400e", 1.5) + '</g>',
     lab(172, 120, 90, 100, ["Masking tape"], "middle"), T(260, 240, "Pencil cross = where the hook goes", 15, "middle", True, RED)]
res[7] = W(7, "Tape and cross", "A strip of masking tape stuck on the wall with a large red pencil cross drawn in the middle and a pencil beside it.", b)

# ---- step 8: hammer the nail (side view) -------------------------------------------------------------
b = [R(340, 52, 150, 228, "#d6d3d1", "#78716c", 2.5, 4), T(415, 270, "Wall (side view)", 13, "middle", True, MUTE),
     R(326, 112, 14, 60, "url(#gl-brass)", "#92400e", 2, 2), P("M328 126 L330 126", stroke="#475569", sw=0),
     L(333, 126, 384, 160, "#475569", 5), R(326, 120, 12, 12, "#475569", "#334155", 1, 2),
     L(205, 38, 306, 100, "#a8702f", 9), '<g transform="rotate(35 318 106)">' + R(298, 92, 40, 26, "url(#gl-steel)", "#334155", 2, 4) + '</g>',
     L(238, 190, 322, 136, "#ef4444", 8), L(252, 204, 332, 142, "#b91c1c", 8),
     lab(285, 165, 215, 228, ["Pliers hold the nail,", "so your fingers are safe"], "end"),
     lab(370, 150, 415, 110, ["Nail goes in", "at a slant"], "middle"), T(110, 76, "Gentle taps", 15, "start", True, TEAL)]
res[8] = W(8, "Tap in the nail", "Side view of a wall with a brass picture hook against it and its nail angled downwards into the wall. A hammer taps the nail while pliers hold it.", b)

# ---- step 9: tug test --------------------------------------------------------------------------------
hook = lambda x, y, gap: (P(f"M{x-10} {y-24} L{x+10} {y-24} L{x+10} {y+12} L{x-10} {y+12}Z", "url(#gl-brass)", "#92400e", 2) + P(f"M{x-16} {y-2} Q{x} {y+34} {x+16} {y-2}", stroke="#92400e", sw=4)
                         + (L(x - 14, y - 2 + gap, x + 14, y - 2 + gap, "#334155", 3) if False else ""))
b = [wall(), L(260, 56, 260, 276, "#94a3b8", 2, "5 5"),
     hook(140, 130, 0), arrow(140, 150, 140, 215, TEAL, 5), tick(140, 245), T(140, 70, "Firm", 16, "middle", True, GREEN),
     f'<g transform="rotate(-8 400 130)">{hook(400, 130, 0)}</g>', R(386, 150, 28, 6, "#78716c", "#57534e", 1, 2),
     arrow(400, 160, 404, 215, TEAL, 5), cross(400, 245), T(400, 70, "Loose", 16, "middle", True, RED),
     T(140, 276, "Hardly moves", 14, "middle", True, GREEN), T(400, 276, "Wobbles or tilts", 14, "middle", True, RED)]
res[9] = W(9, "Tug test", "Two walls side by side. On the left a hook is tugged downwards and stays firm, with a tick. On the right a hook wobbles and tilts when tugged, with a cross.", b)

# ---- step 10: hang it (with zoom) --------------------------------------------------------------------
b = [wall(), frame(120, 132, 190, 126), P("M135 160 L215 106 L295 160", stroke="#334155", sw=2.5), hook(215, 84, 0),
     T(215, 270, "Lift the picture on, let the wire settle", 14, "middle", True, TEAL),
     zoom_ring(405, 118, 70, R(390, 50, 30, 62, "url(#gl-brass)", "#92400e", 2, 2) + P("M390 112 Q405 134 420 112", stroke="#92400e", sw=5) + P("M330 190 L405 128 L480 190", stroke="#334155", sw=5), "Wire sits on the hook")]
res[10] = W(10, "Hang the picture", "A framed picture being hung with its wire resting over a brass hook. A magnified circle shows the wire sitting in the curve of the hook.", b)

# ---- step 11: level ----------------------------------------------------------------------------------
lv = lambda x, y, bub: (R(x - 70, y - 10, 140, 20, "#fbbf24", "#92400e", 2, 4) + R(x - 22, y - 6, 44, 12, "#fef9c3", "#92400e", 1.2, 6) + f'<ellipse cx="{x + bub}" cy="{y}" rx="7" ry="4" fill="#4ade80" stroke="#15803d" stroke-width="1.2"/>' + L(x - 8, y - 6, x - 8, y + 6, "#92400e", 1.2) + L(x + 8, y - 6, x + 8, y + 6, "#92400e", 1.2))
b = [wall(), L(260, 56, 260, 276, "#94a3b8", 2, "5 5"),
     '<g transform="rotate(5 140 150)">' + frame(75, 108, 130, 90) + lv(140, 98, -16) + '</g>', cross(140, 242), T(140, 276, "Bubble is off to one side", 13, "middle", True, RED),
     arrow(60, 100, 60, 128, TEAL, 4) if False else "",
     frame(335, 108, 130, 90) + lv(400, 98, 0), tick(400, 242), T(400, 276, "Bubble between the lines", 13, "middle", True, GREEN),
     T(140, 64, "Tilted", 16, "middle", True, RED), T(400, 64, "Straight", 16, "middle", True, GREEN)]
res[11] = W(11, "Check with a level", "Left: a tilted picture with a spirit level on top and the bubble off to one side. Right: a straight picture with the bubble between the lines, with a tick.", b)

# ---- main picture --------------------------------------------------------------------------------------
b = [wall(20, 20, 480, 260), R(20, 232, 480, 48, "#cbd5e1", "#94a3b8", 1.5, 3), frame(185, 44, 150, 96),
     R(110, 178, 300, 54, "#7dd3fc", "#0369a1", 2.5, 14), R(110, 168, 300, 24, "#38bdf8", "#0369a1", 2, 10),
     vdim(365, 140, 168), T(377, 160, "15–25 cm", 14, "start", True, TEAL)]
res[0] = W(0, "Hang a picture straight", "A framed picture hanging straight on a wall above a sofa with a small gap between the sofa and the frame.", b)

save_alts("picture_alts.json", res)
