"""clean-bike diagrams (v122). Writes images/clean-bike*.svg and scripts/cleanbike_alts.json."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("clean-bike")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)


def bubbles2(pts):
    return "".join(circ(x, y, r, "#e0f2fe", "#38bdf8", 1.8) for x, y, r in pts)


# 0 main
ox, oy = 66, 196
b = [ground(oy + 58), bike_side(ox, oy, 0.95),
     bubbles2([(140, 62, 9), (160, 48, 6), (215, 70, 8), (295, 56, 7), (310, 74, 5), (380, 118, 6)]),
     bucket(410, 190, 76, 58), bubbles2([(432, 186, 9), (452, 180, 11), (470, 186, 8)]),
     lab(452, 160, 300, 40, ["Warm soapy water", "and a soft brush"], "start") if False else "",
     T(448, 270, "Soapy water", 13, "middle", True, MUTE),
     CAP("Wash a bike from the top down, then dry and oil the chain")]
res[0] = W(0, "Clean a bike", "A bike seen from the side with soap bubbles floating around it and a bucket of soapy water standing beside the front wheel.", b)

# 4 scrub the chain
brush = (R(250, 140, 112, 14, "#92400e", "#451a03", 1.5, 7) + R(150, 152, 104, 14, "#a16207", "#451a03", 1.5, 3)
         + "".join(L(156 + 8 * k, 166, 156 + 8 * k, 183, "#d6a96a", 2.5) for k in range(13)))
b = [chain_close(40, 204, 9), brush, drop(110, 134), drop(150, 124), drop(188, 132),
     glove(430, 118, 0.9), T(452, 196, "Wear gloves", 13, "middle", True, MUTE),
     lab(236, 152, 236, 80, ["Brush and", "degreaser"]),
     arrow(330, 242, 80, 242, TEAL, 3.5), T(205, 262, "Turn the pedals backwards so the whole chain is cleaned", 13, "middle", False, MUTE),
     CAP("Scrub the chain with a brush and degreaser")]
res[4] = W(4, "Scrub the chain", "A bike chain with a brush resting on top of it and orange drops of degreaser falling onto the brush. An arrow below the chain shows it moving backwards as the pedals are turned backwards. A yellow rubber glove is drawn to the right as a reminder to wear gloves.", b)

# 5 keep degreaser off brakes
b = [divider(), caliper_front(135, 90, 6, 6, show_cable=False, spokes=False), cross(250, 92) if False else cross(60, 90),
     chain_close(300, 176, 5), drop(372, 118, 1.4), tick(456, 90),
     panel_title(135, 54, "Not on the brakes", RED) if False else "",
     T(135, 262, "Keep it off the rim", 14, "middle", True, RED), T(135, 278, "and the brake pads", 14, "middle", True, RED),
     T(390, 262, "Degreaser goes on", 14, "middle", True, GREEN), T(390, 278, "the chain only", 14, "middle", True, GREEN)]
b = [x for x in b if x]
res[5] = W(5, "Keep degreaser off the brakes", "On the left a rim brake with its two pads either side of the wheel rim and a red cross, showing that degreaser must stay off the rim and pads. On the right a section of chain with an orange drop above it and a green tick, showing that degreaser goes on the chain only.", b)

# 6 wash order
ox, oy = 80, 188
b = [ground(oy + 58), bike_side(ox, oy, 0.95),
     badge(163, 64, 1), badge(275, 64, 1), badge(236, 140, 2), badge(342, 112, 2), badge(ox - 38, oy - 54, 3), badge(ox + 285, oy - 54, 3),
     arrow(300, 64, 322, 64, MUTE, 2.5) if False else "",
     T(24, 262, "1 Handlebars and saddle", 12, "start", True, INK), T(190, 262, "2 Frame and fork", 12, "start", True, INK), T(330, 262, "3 Wheels (own brush)", 12, "start", True, INK),
     CAP("Work from the top down so dirty water runs off")]
b = [x for x in b if x]
res[6] = W(6, "Wash from the top down", "A bike seen from the side with numbered circles showing the washing order. Number 1 marks the handlebars and saddle, number 2 marks the frame and fork, and number 3 marks the wheels, which need their own brush.", b)

# 8 keep strong spray off bearings
ox, oy = 90, 184
spots = [(ox, oy), (ox + 247, oy), (ox + 104, oy + 5), (ox + 220, oy - 59), (ox + 80, oy - 74)]
rings = "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>' for x, y in spots)
b = [ground(oy + 58), bike_side(ox, oy, 0.95), rings,
     T(260, 52, "Red rings: keep strong spray away", 14, "middle", True, RED) if False else "",
     lab(ox + 80, oy - 74 - 18, 30, 54, ["Seat post"], "start") if False else "",
     arrow(20, 118, 60, 118, "#38bdf8", 4) if False else "",
     T(260, 62, "Red rings: hubs, pedal axle, steering head and seat post", 13, "middle", False, MUTE),
     CAP("Rinse gently. Strong water washes out the grease")]
b = [x for x in b if x]
res[8] = W(8, "Keep strong water away from the grease points", "A bike seen from the side with red dashed rings around the front and rear wheel hubs, the pedal axle, the steering head and the seat post, the places where grease must stay in.", b)

save_alts("cleanbike_alts.json", res)
