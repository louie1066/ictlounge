"""Patch-nail-hole diagrams (v120). Writes images/patch-nail-hole*.svg and scripts/nailhole_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("patch-nail-hole")
res = {}

# 0 main
b = [wall_section(40, 360, 140, (180, 220), "flush", 70, painted=True, bottom=235), putty_knife(470, 200, -20, 0.9) if False else "",
     lab(200, 138, 330, 92, ["Patch level with the wall,", "covered by paint"], "middle"),
     tick(440, 205), T(440, 244, "Hole gone", 15, "middle", True, GREEN),
     caption("Fill, dry, sand smooth and paint", 288)]
res[0] = W(0, "Patch a nail hole", "A slice through a plaster wall showing a nail hole filled level with the wall surface and covered with a coat of blue paint, with a green tick.", b)

# 2 press filler in
b = [wall_section(40, 480, 170, (230, 290), "proud", 45, bottom=235), putty_knife(262, 176, 28, 1.0)
     , dim(500, 161, 500, 170, TEAL) if False else "",
     lab(262, 158, 400, 108, ["Filler slightly above", "the wall surface"], "middle"),
     T(110, 214, "Wall", 15, "middle", True, "#6b5a3e"),
     caption("Press the filler in, smooth it and leave it very slightly proud", 288)]
res[2] = W(2, "Press the filler in", "A slice through a plaster wall with a putty knife pressing wall filler into a nail hole. The filler is smoothed to stand very slightly above the wall surface, because it shrinks as it dries.", b)

# 5 sunk or not
b = [divider(), panel_title(135, 66, "Sunk below the wall"), wall_section(25, 245, 170, (110, 160), "sunk", 38, bottom=225),
     lab(135, 184, 135, 118, ["Dip in the patch"], "middle", color=RED), cross(135, 100) if False else "",
     T(135, 252, "Add a thin second layer", 14, "middle", True, RED), T(135, 270, "and let it dry again", 14, "middle", True, RED),
     panel_title(390, 66, "Level or just proud"), wall_section(280, 500, 170, (365, 415), "proud", 38, bottom=225),
     T(390, 252, "Good: ready to sand", 14, "middle", True, GREEN), tick(390, 110)]
res[5] = W(5, "Sunk or level?", "Two slices through a plaster wall. On the left the dry filler has sunk below the wall surface, so a thin second layer is needed. On the right the dry filler is level or very slightly above the wall, so it is ready to sand.", b)

save_alts("nailhole_alts.json", res)
