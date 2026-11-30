"""Roast turkey diagrams (v2)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from xmas_common import *  # noqa

G = Guide("roast-a-christmas-turkey")

G.main("Roast turkey", "A golden roast turkey on a carving board with roast potatoes and a sprig of rosemary beside it.",
       [worktop(), board(70, 206, 300, 16), turkey(220, 168, 1.15), E(430, 196, 28, 22, "url(#k-potato)", "#a16207", 2),
        E(400, 206, 22, 16, "url(#k-potato)", "#a16207", 2), P("M440 150 L452 126 M446 142 L458 140 M444 134 L434 130", stroke="#15803d", sw=3)],
       cap="Roast turkey with a golden crisp skin", sub="Serves 8 | the thickest part of the thigh must reach 75°C")

# 1 defrost
fr = [shadow(250, 252, 120, 5), R(150, 60, 220, 188, "url(#k-steel)", "#475569", 3, 10), R(162, 72, 196, 164, "#eef6ff", "#94a3b8", 2, 6),
      L(162, 125, 358, 125, "#94a3b8", 3), L(162, 180, 358, 180, "#94a3b8", 3),
      R(190, 190, 140, 38, "#ffffff", "#64748b", 2.5, 5), E(260, 206, 56, 22, "#f6c9b6", "#a8715b", 2),
      callout(300, 216, 396, 200, "Tray catches drips", "start"), callout(170, 215, 20, 258, "Bottom shelf", "start"),
      T(260, 108, "Salad, milk and ready-to-eat food", 12, "middle", False, MUTE)]
G.step(1, "Defrost in the fridge", "The inside of a fridge with a frozen turkey in its packaging sitting on a tray on the bottom shelf, below the other food.",
       "Defrost the turkey fully in the fridge, in its packaging, on a tray on the bottom shelf. An average turkey can take up to 4 days, so start early.",
       fr + [clock(450, 90, 28, 15, None), T(450, 142, "Up to 4 days", 13, "middle", True, TEAL)],
       "Bottom shelf, on a tray, up to 4 days")

# 2 oven
G.step(2, "Heat the oven", "The inside of an oven with an empty shelf in the lower half and a label showing 200 degrees Celsius.",
       "Heat the oven to 200°C (180°C fan). Put the shelf in the lower half of the oven.",
       [oven(110, 56, 300, 160, 160, "200°C (180°C fan)"), callout(150, 160, 330, 100, "Shelf in the lower half", "start", GREEN)], "Shelf low, so the turkey fits")

# 3 pat dry
G.step(3, "Unwrap and pat dry", "A raw turkey on a board being patted dry with kitchen paper, with a crossed-out tap to show it should not be washed.",
       "Take the turkey out of the packaging and pat it dry with kitchen paper. Do not wash it, because washing spreads germs.",
       [worktop(), board(60, 206, 260, 16), turkey(190, 172, 1.0, RAW, "#a8715b", False), kpaper(150, 120, 70, 14),
        arrow(260, 120, 230, 150, TEAL, 3),
        # tap
        P("M400 90 L400 120 Q400 134 414 134 L440 134", stroke="#64748b", sw=8), R(432, 130, 16, 10, "#64748b", "#475569", 1, 2),
        P("M440 146 q-4 10 0 16 M440 170 q-4 10 0 16", stroke="#7dd3fc", sw=3), cross(440, 166, RED),
        T(420, 188, "Do not wash raw turkey", 13, "middle", True, RED), T(420, 204, "It spreads germs", 12, "middle", False, MUTE)],
       "Pat dry with kitchen paper")

# 4 hands
G.step(4, "Wash hands and surfaces", "A tap running over a bar of soap and a cloth, next to a chopping board and knife marked as washed.",
       "Wash your hands with soap and warm water, then clean the board, knife and anything else the raw turkey touched.",
       [worktop(), P("M120 80 L120 116 Q120 130 134 130 L170 130", stroke="#64748b", sw=9), R(160, 124, 18, 10, "#64748b", "#475569", 1, 2),
        P("M169 140 q-4 10 0 16 M169 164 q-4 10 0 16 M169 188 q-4 10 0 16", stroke="#7dd3fc", sw=3),
        R(130, 190, 60, 32, "#e0f2fe", "#64748b", 2.5, 6), E(160, 208, 20, 8, "#ffffff", "#94a3b8", 1.5), bubbles(140, 180, 202, 6, 7, 5),
        board(250, 206, 130, 14), knife(260, 196, 70, 0), R(400, 196, 50, 26, "#ffffff", "#94a3b8", 2, 5),
        T(160, 258, "Soap and warm water", 13, "middle", True), T(330, 258, "Clean board, knife, worktop", 13, "middle", True), tick(430, 150)],
       "Wash hands after touching raw turkey")

# 5 butter
G.step(5, "Rub with butter and season", "A turkey with a pat of softened butter being rubbed over the skin and salt and pepper sprinkled on top.",
       "Rub 50 g softened butter over the skin and season well with salt and pepper.",
       [worktop(), board(70, 206, 320, 16), turkey(215, 170, 1.15, "#f3d2bf", "#a8715b", False),
        P("M180 130 q20 -14 50 -4 q18 8 36 -2", stroke="#facc15", sw=11), P("M180 130 q20 -14 50 -4 q18 8 36 -2", stroke="#fde68a", sw=5),
        E(430, 126, 28, 14, "url(#k-butter)", "#ca8a04", 2), T(430, 160, "50 g soft butter", 13, "middle", True),
        "".join(E(150 + i * 18, 100 + (i % 3) * 8, 1.8, 1.8, "#334155", "none", 0) for i in range(10)),
        T(215, 90, "Salt and pepper", 13, "middle", True)],
       "Butter first, then season")

# 6 tin
G.step(6, "Fill the roasting tin", "A roasting tin with chopped onion, carrot and celery on the base, the turkey sitting on top breast side up, and stock being poured around it.",
       "Put the chopped onions, carrots and celery in the roasting tin. Sit the turkey on top, breast side up, and pour in 300 ml stock.",
       [worktop(), tin(70, 178, 320, 44, veg(100, 360, 212)), turkey(230, 148, 1.1, "#f3d2bf", "#a8715b", False),
        jug(420, 122, 44, 56, "url(#k-gravy)", .6), arrow(418, 140, 372, 192, TEAL, 3),
        callout(140, 212, 30, 258, "Onion, carrot, celery", "start"), T(443, 204, "300 ml stock", 13, "middle", True),
        pill(425, 96, "Breast side up", "#f0fdf4", GREEN, GREEN, 13)], "Vegetables, then turkey, then stock")

# 7 foil + oven
G.step(7, "Cover loosely with foil", "A turkey in a roasting tin on the lower shelf of the oven, tented loosely with foil.",
       "Cover the turkey loosely with foil. Roast for the time on the packaging.",
       [oven(80, 56, 360, 170, 186, "200°C (180°C fan)"),
        tin(150, 166, 220, 20, veg(180, 340, 180)), turkey(260, 138, .8, "#f3d2bf", "#a8715b", False), foil_tent(160, 156, 200, 62),
        callout(260, 104, 300, 80, "Loose foil tent", "start")],
       "Follow the time on the packaging")

# 8 remove foil
G.step(8, "Remove the foil to brown", "A golden brown turkey in the roasting tin in the oven with the foil taken off and a timer showing the last 30 minutes.",
       "Remove the foil for the last 30 minutes so the skin turns golden and crisp.",
       [oven(50, 56, 320, 170, 186, "200°C (180°C fan)"), tin(100, 166, 220, 20, veg(130, 290, 180)), turkey(210, 136, .85),
        clock(445, 96, 34, 30, "Last 30 min"),
        P("M410 206 q30 -34 66 -16 q8 8 -4 20Z", "url(#k-foil)", "#94a3b8", 2), T(443, 238, "Foil off", 13, "middle", True)],
       "Golden and crisp")

# 9 thermometer
G.step(9, "Check the temperature", "A meat thermometer pushed into the thickest part of a turkey thigh, with a dial reading 75 degrees and clear juices running out.",
       "Push a meat thermometer into the thickest part of the thigh, without touching bone. It must reach 75°C, with no pink meat and clear juices.",
       [worktop(), board(60, 206, 300, 16), turkey(200, 160, 1.2), thermometer(256, 190, "75°C", 74),
        P("M262 196 q4 14 0 22", stroke="#bfe9fd", sw=4), 
        pill(420, 100, "Must reach 75°C", "#f0fdf4", GREEN, GREEN, 14), T(420, 150, "Clear juices", 13, "middle", True, GREEN),
        T(420, 168, "No pink meat", 13, "middle", True, GREEN), tick(420, 196)],
       "Thickest part of the thigh")

# 10 rest
G.step(10, "Rest the turkey", "The roast turkey on a carving board covered loosely with foil, with a clock showing 30 minutes.",
       "Lift the turkey onto a board, cover with foil and let it rest for 30 minutes before carving.",
       [worktop(), board(50, 206, 320, 16), turkey(210, 168, 1.1), foil_tent(110, 206, 200, 20) if False else "",
        P("M96 192 Q210 80 330 192Z", "url(#k-foil)", "#94a3b8", 2.5, .85), clock(440, 130, 38, 30, "Rest 30 minutes")],
       "Resting keeps the meat juicy")

# 11 carve
G.step(11, "Carve the turkey", "A carving knife slicing across a roast turkey breast while a fork holds the bird steady, with fingers kept clear of the blade.",
       "Hold the turkey steady with a carving fork. Slice the breast across the grain, keeping your fingers behind the blade.",
       [worktop(), board(50, 206, 340, 16), turkey(210, 168, 1.15), knife(210, 130, 120, 28),
        R(118, 128, 6, 56, "url(#k-steel)", "#475569", 1.5, 3), L(106, 126, 136, 126, "#475569", 5),
        P("M300 196 L340 188 L336 204 L296 208Z", "#fff1e6", "#a8715b", 2), P("M310 190 L350 182 L346 198 L306 202Z", "#fff1e6", "#a8715b", 2),
        callout(121, 150, 26, 96, "Fork holds it steady", "start"), callout(300, 160, 330, 96, "Slice across the grain", "start"),
        T(150, 256, "Keep fingers behind the blade", 13, "middle", True, RED)],
       "Slice thinly")

if __name__ == "__main__":
    G.write()
