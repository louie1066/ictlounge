"""Parallel-park-a-car diagrams (v120). Writes images/parallel-park-a-car*.svg and scripts/parallelpark_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from carlib import *

W = writer("parallel-park-a-car")
res = {}
YEL = "#facc15"
P0 = (360, OUT_Y, 0)
P1 = (289, 140, 45)
P2 = (276, 127, 45)
PM = (270, 116, 20)
P3 = (255, PARK_Y, 0)
sw = lambda t, label: steering(450, 236, t) + T(450, 284 if False else 280, label, 13, "middle", True, TEAL) if False else steering(466, 238, t)

# 0 main
b = [street(), car(255, PARK_Y, 0, YEL), tick(450, 200), T(450, 240, "Parked", 15, "middle", True, GREEN),
     caption("Parallel to the kerb, in the middle of the space", 286)]
res[0] = W(0, "Parallel park a car", "A street seen from above with the kerb along the top. A yellow car is parked neatly between two grey parked cars, parallel to the kerb, with a green tick.", b)

# 1 space size
b = [street(), car(300, OUT_Y, 0, YEL, ghost=False) if False else car(430, OUT_Y, 0, YEL),
     hdim(190, 320, 128), T(255, 150, "Space", 14, "middle", True, TEAL),
     hdim(390, 470, 196), T(430, 214, "Your car", 13, "middle", True, INK),
     T(255, 176, "at least 1.5 times", 14, "middle", True, TEAL), T(255, 194, "your car's length", 14, "middle", True, TEAL),
     caption("Pick a space at least one and a half car lengths long", 286)]
res[1] = W(1, "Choose a big enough space", "A street seen from above. A gap between two parked cars is marked with a double arrow, and a yellow car further along has its own length marked, with a note that the gap must be at least one and a half times your car's length.", b)

# 2 alongside the front car
b = [street(), car(*P0, color=YEL), L(320, 82, 320, 200, "#ef4444", 2.5, "6 5"),
     f'<circle cx="404" cy="128" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>', L(408, 128, 418, 128, "#64748b", 1.5), T(422, 133, "about 1 metre", 14, "start", True, INK),
     T(312, 196, "Rear bumpers", 14, "end", True, RED), T(312, 214, "level", 14, "end", True, RED),
     caption("Stop beside the front car, about one metre out, bumpers level", 286)]
res[2] = W(2, "Line up beside the front car", "A street seen from above. A yellow car is stopped beside the parked car in front of the space, about one metre out from it, with a dashed red line showing the two rear bumpers level.", b)

# 3 phase 1: reverse, steer to kerb, 45 degrees
b = [street(), car(*P0, color=YEL, ghost=True), car(*P1, color=YEL), arrow(340, 172, 298, 168, TEAL, 3) if False else "",
     P(f"M{P0[0]} {P0[1]} Q{P0[0] - 40} {P0[1]} {P1[0]} {P1[1]}", "none", "#64748b", 2.5, 1).replace('stroke-linecap="round"', 'stroke-dasharray="6 5" stroke-linecap="round"'),
     steering(466, 200, "left"), T(466, 246, "Steering wheel:", 13, "middle", True, TEAL), T(466, 262, "fully to the kerb", 13, "middle", True, TEAL),
     T(140, 190, "Stop at about", 14, "middle", True, INK), T(140, 208, "45 degrees", 14, "middle", True, INK),
     caption("Reverse slowly with the wheel turned fully towards the kerb", 286)]
res[3] = W(3, "Reverse in at 45 degrees", "A street seen from above. A yellow car has reversed from beside the front car into the space, turning towards the kerb until it sits at about 45 degrees, with a dashed path and a steering wheel icon turned fully towards the kerb.", b)

# 4 phase 2: straight back until front clears the car in front
b = [street(), car(*P1, color=YEL, ghost=True), car(*P2, color=YEL), L(320, 82, 320, 200, "#ef4444", 2.5, "6 5"),
     steering(466, 200, "straight"), T(466, 246, "Steering wheel:", 13, "middle", True, TEAL), T(466, 262, "straight", 13, "middle", True, TEAL),
     T(312, 196, "Front corner has passed", 14, "end", True, RED), T(312, 214, "the car in front", 14, "end", True, RED),
     caption("Straighten the wheel and reverse until your front clears the car in front", 286)]
res[4] = W(4, "Reverse straight back", "A street seen from above. The yellow car, still at 45 degrees, has reversed a little further in a straight line until its front corner is level with the back of the parked car in front, shown by a dashed red line. A steering wheel icon is straight.", b)

# 5 phase 3: steer away, front swings in
b = [street(), car(*P2, color=YEL, ghost=True), car(*PM, color=YEL, ghost=True), car(*P3, color=YEL),
     arrow(300, 128, 296, 112, TEAL, 3) if False else "", steering(466, 200, "right"), T(466, 246, "Steering wheel:", 13, "middle", True, TEAL), T(466, 262, "fully away", 13, "middle", True, TEAL),
     arrow(318, 150, 290, 128, TEAL, 4), T(420, 196, "Front swings in", 14, "end", True, INK),
     caption("Turn the wheel fully away and keep reversing slowly. Watch the car behind", 286)]
res[5] = W(5, "Swing the front in", "A street seen from above. The yellow car reverses further with the steering turned fully away from the kerb. Faint copies show its earlier positions and an arrow shows the front swinging in towards the kerb until the car is parallel to it.", b)

# 6 finished: straighten, centre
b = [street(), car(*P3, color=YEL), vdim(200, 82, 82) if False else "", hdim(190, 215, 140), hdim(295, 320, 140), T(255, 160, "Equal gaps each end", 14, "middle", True, TEAL),
     vdim(255, 80, 82) if False else "", tick(450, 200), T(450, 238, "Wheels straight", 13, "middle", True, GREEN), T(450, 254, "and close to kerb", 13, "middle", True, GREEN),
     caption("Stop, straighten the wheel, then adjust to sit in the middle of the space", 286)]
res[6] = W(6, "Finish in the middle", "A street seen from above. The yellow car sits parallel to the kerb and close to it, with equal gaps marked at its front and rear to the parked cars.", b)

save_alts("parallelpark_alts.json", res)
