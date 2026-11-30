"""Diagrams for the first two Sports guides: strike a snooker ball straight, bench press safely.

Run from the project folder:  python3 -I scripts/make_sports_diagrams.py
Writes the SVGs to images/ and the alt text (same as each SVG's <desc>) to scripts/sports_alts.json.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa
from make_car_diagrams import num, lines, grp, good, bad  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}

CLOTH = "#bbf7d0"     # snooker cloth (light, so labels stay readable)
RAIL = "#15803d"      # cushion
WOOD = "#b45309"      # cue shaft
WOOD_L = "#fcd34d"    # cue butt
BLUE = "#2563eb"      # cue chalk
BALL_RED = "#dc2626"
SKIN = "#fcd9b6"
SKY = "#e0f2fe"


def save(name, title, desc, w, h, body):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def ball(x, y, r, color="#ffffff", shine=True):
    out = [C(x, y, r, fill=color, stroke=INK, sw=2.5)]
    if shine:
        out.append(C(x - r * 0.3, y - r * 0.35, r * 0.18, fill="#ffffff", stroke="#ffffff", sw=0.5))
    return out


def leader(x1, y1, x2, y2):
    """Thin line from a label to the thing it names, with a dot on the thing."""
    return [L(x1, y1, x2, y2, GREY, 1.5), C(x2, y2, 3, fill=GREY, stroke=GREY, sw=1)]


def cue_poly(x1, y1, x2, y2, width_butt=8, width_tip=4):
    """A cue as a tapered shape from the butt (x1, y1) to the tip (x2, y2)."""
    a = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(a), math.cos(a)
    pts = [(x1 + nx * width_butt / 2, y1 + ny * width_butt / 2), (x2 + nx * width_tip / 2, y2 + ny * width_tip / 2),
           (x2 - nx * width_tip / 2, y2 - ny * width_tip / 2), (x1 - nx * width_butt / 2, y1 - ny * width_butt / 2)]
    s = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    # the last 6 px is the blue tip
    tx, ty = x2 - math.cos(a) * 6, y2 - math.sin(a) * 6
    tip = [(tx + nx * width_tip / 2, ty + ny * width_tip / 2), (x2 + nx * width_tip / 2, y2 + ny * width_tip / 2),
           (x2 - nx * width_tip / 2, y2 - ny * width_tip / 2), (tx - nx * width_tip / 2, ty - ny * width_tip / 2)]
    st = " ".join(f"{px:.1f},{py:.1f}" for px, py in tip)
    return [f'<polygon points="{s}" fill="{WOOD}" stroke="#78350f" stroke-width="1.5" stroke-linejoin="round"/>',
            f'<polygon points="{st}" fill="{BLUE}" stroke="#1e3a8a" stroke-width="1"/>']


# ====================================================================== SNOOKER
def snooker_main():
    floor = 282
    body = [R(0, floor, 520, 28, "#f1f5f9", "#f1f5f9", 0), L(10, floor, 510, floor, GREY, 2)]
    # table: legs, frame, cloth, near cushion
    body += [R(190, 215, 14, floor - 215, "#a8a29e", "#78716c", 2), R(480, 215, 14, floor - 215, "#a8a29e", "#78716c", 2)]
    body += [R(165, 190, 335, 26, "#d6c3a0", "#a16207", 2.5, 3), R(165, 184, 335, 8, CLOTH, "#15803d", 2)]
    body += [R(165, 176, 14, 16, RAIL, "#14532d", 2, 3)]
    # balls
    body += ball(300, 175, 9) + ball(372, 175, 9, BALL_RED)
    # bridge hand (mound on the cloth)
    body += [P("M226 184 Q238 160 258 161 Q278 160 290 184 Z", fill=SKIN, stroke="#92400e", sw=2.5)]
    # player (right-handed, facing right)
    ink = INK
    body += [P("M62 172 L40 282", stroke=ink, sw=9),                       # back leg, straight
             P("M62 172 L112 228 L100 282", stroke=ink, sw=9),             # front leg, bent
             L(100, 282, 122, 282, ink, 9), L(40, 282, 62, 282, ink, 9),
             P("M62 172 L152 126", stroke=ink, sw=11),                     # torso leaning forward
             P("M152 126 L206 160 L250 183", stroke=ink, sw=7),            # bridge arm to the cloth
             P("M152 126 L108 132 L108 172", stroke=ink, sw=7)]            # cue arm: forearm hangs straight down
    body += cue_poly(30, 169, 291, 175, 9, 4)
    body += [C(108, 172, 7, fill=SKIN, stroke="#92400e", sw=2)]            # grip hand on the cue
    body += [P("M152 126 L168 140", stroke=ink, sw=7)]                     # neck
    body += [C(176, 150, 14, fill="#f1f5f9", stroke=ink, sw=3)]            # head, chin just above the cue
    # labels
    body += [T(260, 24, "What a good shot position looks like", 15, bold=True, fill=TEAL)]
    body += [T(88, 60, "Forearm hangs", 13, bold=True), T(88, 76, "straight down", 13, bold=True)] + leader(88, 84, 108, 150)
    body += [T(238, 60, "Chin just above", 13, bold=True), T(238, 76, "the cue", 13, bold=True)] + leader(214, 84, 183, 138)
    body += [T(360, 100, "Firm bridge hand", 13, bold=True), T(360, 116, "on the cloth", 13, bold=True)] + leader(330, 124, 276, 174)
    body += [T(34, 112, "Cue as", 13, bold=True), T(34, 128, "level as", 13, bold=True), T(34, 144, "possible", 13, bold=True)] + leader(34, 152, 44, 169)
    body += [T(310, 155, "White", 12), T(380, 155, "Red", 12)]
    body += [T(122, 302, "Back leg straight, front leg bent", 13, bold=True)]
    save("strike-a-snooker-ball-straight.svg", "A good snooker shot position, side view",
         "Side view of a right-handed player bent over a snooker table. The cue is nearly level and points at the middle of the white ball. The chin is just above the cue, the cue forearm hangs straight down from the elbow, the bridge hand rests firmly on the cloth, the back leg is straight and the front leg is bent. A red ball sits beyond the white.",
         520, 312, body)


def snooker_step1():
    body = [T(260, 26, "Chalk the tip before the shot", 15, bold=True, fill=TEAL)]
    body += cue_poly(20, 118, 238, 118, 11, 6)
    body += [R(246, 78, 84, 84, BLUE, "#1e3a8a", 3, 10), R(258, 90, 60, 60, "#3b82f6", "#1e3a8a", 2, 8)]
    body += [C(288, 120, 15, fill="#1d4ed8", stroke="#1e3a8a", sw=2), T(288, 183, "Chalk cube", 13, bold=True)]
    body += [T(170, 170, "Cue tip", 13, bold=True)] + leader(196, 160, 236, 122)
    body += [curve_arrow(120, 118, 30, 200, 320, TEAL, 4), T(120, 68, "twist", 12, fill="#475569")]
    body += lines(260, 216, ["Twist the cue gently as you chalk.", "Cover the tip with a thin, even layer."], 14, 20, fill="#475569")
    save("strike-a-snooker-ball-straight-step1.svg", "Chalking the cue tip",
         "A cue with its tip resting on a blue chalk cube. A curved arrow around the cue shows it being twisted. Labels say cue tip and chalk cube. Text underneath says to twist the cue gently as you chalk and to cover the tip with a thin, even layer.",
         520, 252, body)


def snooker_step2():
    body = [R(10, 10, 500, 290, RAIL, "#14532d", 2, 12), R(26, 26, 468, 258, CLOTH, "#14532d", 2, 6), C(488, 32, 24, fill="#1f2937", stroke="#111827", sw=2)]
    ux, uy = 0.8734, -0.4866
    wx, wy = 140, 225
    rx, ry = 343, 112
    # dashed line of aim from the cue ball through the red to the pocket
    body += [L(wx, wy, 486, 34, TEAL, 3, "9 7")]
    tipx, tipy = wx - 17 * ux, wy + 17 * (-uy)
    buttx, butty = tipx - 120 * ux, tipy + 120 * (-uy)
    body += cue_poly(buttx, butty, tipx, tipy, 9, 5)
    body += ball(wx, wy, 13, shine=False) + ball(rx, ry, 13, BALL_RED, shine=False)
    body += [L(rx - 7, ry, rx + 7, ry, "#ffffff", 2), L(rx, ry - 7, rx, ry + 7, "#ffffff", 2)]
    body += [T(176, 258, "White", 13, bold=True), T(343, 148, "Red", 13, bold=True), T(445, 92, "Pocket", 13, bold=True)]
    body += [T(95, 270, "Cue", 13, bold=True)]
    body += [T(238, 70, "Cue, white, red and pocket", 13, bold=True, fill=TEAL), T(238, 87, "all sit on one straight line", 13, bold=True, fill=TEAL)]
    save("strike-a-snooker-ball-straight-step2.svg", "The line of aim, seen from above",
         "A snooker table seen from above, showing a corner. A dashed line runs from the white ball through the middle of a red ball to a corner pocket. The cue sits on the same line behind the white ball. Text says the cue, white, red and pocket all sit on one straight line.",
         520, 310, body)


def snooker_step3():
    body = [T(260, 24, "Where your feet go (right-handed player, seen from above)", 14, bold=True, fill=TEAL)]
    body += [R(10, 40, 500, 220, CLOTH, "#14532d", 2, 6)]
    y = 175
    body += [L(20, y, 450, y, TEAL, 3, "9 7"), T(70, y + 22, "Line of the shot", 12, bold=True, fill=TEAL)]
    body += ball(400, y, 13)

    def foot(cx, cy, ang):
        # heel on the left, toes on the right, then turned by ang degrees
        return [f'<g transform="translate({cx} {cy}) rotate({ang})">', R(-28, -12, 56, 24, "#cbd5e1", INK, 3, 11), L(-8, 0, 16, 0, GREY, 2.5), "</g>"]

    body += foot(150, y, 70)         # back foot: on the line, toes turned out to the right
    body += foot(235, y - 52, -15)   # front foot: a step ahead and to the left of the line
    body += [L(188, y, 188, y - 52, GREY, 1.5, "3 3"), arrow(188, y - 6, 188, y - 46, GREY, 2), arrow(188, y - 46, 188, y - 6, GREY, 2)]
    body += [T(112, 98, "Feet about", 13, bold=True), T(112, 114, "shoulder-width", 13, bold=True), T(112, 130, "apart", 13, bold=True)]
    body += leader(150, 134, 182, 148)
    body += [T(150, y + 62, "Back foot on", 13, bold=True), T(150, y + 78, "the line", 13, bold=True)]
    body += [T(330, 86, "Front foot a step ahead,", 13, bold=True), T(330, 102, "a little to the left of the line", 13, bold=True)] + leader(300, 110, 262, y - 58)
    save("strike-a-snooker-ball-straight-step3.svg", "Where your feet go",
         "A view from above of a dashed line of aim leading to the white ball. The right foot is on the line, turned outwards. The left foot is a step further forward and a little to the left of the line. An arrow between the feet and text say the feet are about shoulder-width apart.",
         520, 270, body)


def snooker_step4():
    body = [T(260, 24, "Make the bridge", 15, bold=True, fill=TEAL)]

    def digit(x1, y1, x2, y2, w=14):
        return [L(x1, y1, x2, y2, "#92400e", w + 4), L(x1, y1, x2, y2, SKIN, w)]

    # ---- panel 1: from above ---------------------------------------------------------
    cy = 140
    body += [R(10, 40, 500, 204, CLOTH, "#14532d", 2, 6), T(24, 62, "From above", 13, bold=True, anchor="start", fill=TEAL)]
    body += [R(184, 82, 86, 118, SKIN, "#92400e", 2.5, 30)]                                   # palm
    body += digit(224, 94, 244, 52) + digit(244, 90, 284, 62) + digit(258, 98, 312, 86)         # three spread fingers
    body += cue_poly(14, cy, 386, cy, 9, 5)                                                    # cue lies across the palm
    body += digit(262, 110, 318, 124) + digit(262, 186, 318, 158)                              # first finger and thumb close in on the cue
    body += ball(402, cy, 14)
    body += ['<ellipse cx="300" cy="141" rx="40" ry="34" fill="none" stroke="#15803d" stroke-width="3" stroke-dasharray="6 5"/>']
    body += [T(430, 70, "Fingers spread,", 13, bold=True), T(430, 86, "pads on the cloth", 13, bold=True)] + leader(396, 90, 316, 88)
    body += [T(92, 96, "The cue slides", 13, bold=True, fill=GREEN), T(92, 112, "in the V", 13, bold=True, fill=GREEN)] + leader(100, 120, 290, 141)
    body += [L(300, 212, 388, 212, GREY, 2), L(300, 205, 300, 219, GREY, 2), L(388, 205, 388, 219, GREY, 2)]
    body += [arrow(344, 212, 300, 212, GREY, 2), arrow(344, 212, 388, 212, GREY, 2)]
    body += [T(344, 236, "About a hand's length (15 to 20 cm)", 12, bold=True)]

    # ---- panel 2: looking along the cue, from behind -------------------------------------
    b = 424
    body += [R(10, 256, 500, 200, "#f8fafc", GREY, 2, 10), T(24, 278, "Looking along the cue, from behind", 13, bold=True, anchor="start", fill=TEAL)]
    body += [R(12, b, 496, 30, CLOTH, CLOTH, 0), L(12, b, 508, b, "#14532d", 2)]
    body += [P(f"M96 {b} Q100 {b-16} 134 {b-20} Q170 {b-24} 206 {b-20} Q240 {b-16} 244 {b} Z", fill=SKIN, stroke="#92400e", sw=2.5)]
    body += digit(158, b - 14, 132, b - 66) + digit(182, b - 14, 208, b - 66)                  # first finger and thumb make a V
    body += [C(170, b - 30, 9, fill=WOOD, stroke="#78350f", sw=2)]                              # the cue, end on
    body += [f'<circle cx="170" cy="{b-34}" r="30" fill="none" stroke="#15803d" stroke-width="3" stroke-dasharray="6 5"/>']
    body += lines(300, 306, ["The cue rests in the V,", "between your raised thumb", "and first finger."], 13, 17, anchor="start", bold=True, fill=GREEN)
    body += leader(296, 330, 182, b - 34)
    body += lines(300, 380, ["Palm and finger pads", "stay flat on the cloth."], 13, 17, anchor="start", bold=True)
    body += leader(296, 400, 236, b - 8)
    save("strike-a-snooker-ball-straight-step4.svg", "The bridge hand",
         "Two views of a bridge hand. The top view is from above: the palm is flat on the cloth, three fingers are spread with their pads on the cloth, and the first finger and thumb close in towards each other to make a V. The cue lies in the V, with a dashed green ring around it and the text the cue slides in the V. The bridge sits about a hand's length, 15 to 20 centimetres, behind the white ball. The lower view looks along the cue from behind: the raised thumb and first finger make a V above the palm, and the end of the cue rests in the V. Text says the cue rests in the V between your raised thumb and first finger, and the palm and finger pads stay flat on the cloth.",
         520, 468, body)


def snooker_step5():
    body = [T(260, 24, "Hit the middle of the white", 15, bold=True, fill=TEAL)]
    cx, cy, r = 130, 135, 78
    body += [C(cx, cy, r, fill="#ffffff", stroke=INK, sw=4), L(cx - r, cy, cx + r, cy, GREY, 1.5, "5 4"), L(cx, cy - r, cx, cy + r, GREY, 1.5, "5 4")]
    body += [C(cx, cy, 11, fill="#16a34a", stroke="#14532d", sw=2)]
    for (dx, dy) in [(-46, 0), (46, 0), (0, -46), (0, 46)]:
        body += [C(cx + dx, cy + dy, 7, fill="#fecaca", stroke=RED, sw=2)]
    body += [T(cx, cy + 108, "The white, seen from behind", 12, fill="#475569")]
    body += [C(262, 60, 9, fill="#16a34a", stroke="#14532d", sw=2), T(282, 58, "Middle", 14, bold=True, anchor="start", fill=GREEN), T(282, 76, "The white rolls straight.", 13, anchor="start")]
    body += [C(262, 128, 7, fill="#fecaca", stroke=RED, sw=2), T(282, 126, "Left or right", 14, bold=True, anchor="start", fill=RED)]
    body += lines(282, 144, ["Adds sideways spin and can", "pull the white off line."], 13, 17, anchor="start")
    body += [C(262, 208, 7, fill="#fecaca", stroke=RED, sw=2), T(282, 206, "High or low", 14, bold=True, anchor="start", fill=RED)]
    body += lines(282, 224, ["Changes how the white rolls", "after it hits the red."], 13, 17, anchor="start")
    save("strike-a-snooker-ball-straight-step5.svg", "Aim for the middle of the white",
         "The white ball seen from behind, with a green dot at its centre and four red dots to the left, right, above and below. Text says that hitting the middle makes the white roll straight, hitting left or right adds sideways spin and can pull the white off line, and hitting high or low changes how the white rolls after it hits the red.",
         520, 270, body)


def snooker_step6():
    body = [T(260, 24, "The cue moves in a straight line", 15, bold=True, fill=TEAL)]
    body += [R(14, 44, 240, 190, "#f0fdf4", GREEN, 2, 10), R(266, 44, 240, 190, "#fef2f2", RED, 2, 10)]
    body += good(40, 66) + bad(292, 66)
    body += [T(134, 70, "Straight", 14, bold=True, fill=GREEN), T(386, 70, "Swings across", 14, bold=True, fill=RED)]
    # good: cue on the line, elbow stays still
    body += [L(32, 140, 224, 140, TEAL, 2, "6 5")]
    body += cue_poly(32, 140, 200, 140, 8, 4) + ball(224, 140, 14)
    body += [arrow(70, 108, 40, 108, GREY, 2), arrow(100, 108, 190, 108, TEAL, 3)]
    body += [T(52, 96, "back", 12), T(146, 96, "through", 12, bold=True)]
    body += lines(134, 188, ["Elbow still: only the", "forearm swings back and forth."], 13, 17, fill="#475569")
    # bad: the cue comes in at an angle, crosses the line and clips the white off centre
    body += [L(280, 140, 496, 140, GREY, 1.5, "6 5")]
    body += cue_poly(290, 196, 462, 152, 8, 4) + ball(480, 140, 14)
    body += [P("M300 214 Q380 218 440 184", stroke=RED, sw=3), f'<polygon points="446,178 428,182 440,192" fill="{RED}"/>']
    body += [T(386, 112, "The cue swings sideways", 13, bold=True, fill=RED), T(386, 128, "and clips the white.", 13, bold=True, fill=RED)]
    body += [T(260, 262, "Back slowly, pause, then speed up smoothly through the ball.", 14, bold=True)]
    save("strike-a-snooker-ball-straight-step6.svg", "A straight cue action compared with a cue that swings across",
         "Two panels seen from above. In the left panel marked as good, a cue runs along a straight dashed line to the white ball, with arrows for back and through, and text saying the elbow stays still and only the forearm swings. In the right panel marked as wrong, the cue comes in at an angle across the line and clips the white off centre. Text underneath says to go back slowly, pause, then speed up smoothly through the ball.",
         520, 280, body)


def snooker_bend():
    floor = 282
    body = [R(0, floor, 520, 28, "#f1f5f9", "#f1f5f9", 0), L(10, floor, 510, floor, GREY, 2)]
    body += [R(190, 215, 14, floor - 215, "#a8a29e", "#78716c", 2), R(480, 215, 14, floor - 215, "#a8a29e", "#78716c", 2)]
    body += [R(165, 190, 335, 26, "#d6c3a0", "#a16207", 2.5, 3), R(165, 184, 335, 8, CLOTH, "#15803d", 2)]
    body += [R(165, 176, 14, 16, RAIL, "#14532d", 2, 3)]
    body += ball(300, 175, 9) + ball(372, 175, 9, BALL_RED)
    # ghost of the player standing up straight (where you start)
    body += [L(62, 172, 70, 74, GREY, 9, "7 6"), '<circle cx="74" cy="52" r="14" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="5 4"/>']
    # the player once down on the shot (same drawing as the first diagram)
    body += [P("M226 184 Q238 160 258 161 Q278 160 290 184 Z", fill=SKIN, stroke="#92400e", sw=2.5)]
    ink = INK
    body += [P("M62 172 L40 282", stroke=ink, sw=9), P("M62 172 L112 228 L100 282", stroke=ink, sw=9),
             L(100, 282, 122, 282, ink, 9), L(40, 282, 62, 282, ink, 9),
             P("M62 172 L152 126", stroke=ink, sw=11), P("M152 126 L206 160 L250 183", stroke=ink, sw=7),
             P("M152 126 L108 132 L108 172", stroke=ink, sw=7)]
    body += cue_poly(30, 169, 291, 175, 9, 4)
    body += [C(108, 172, 7, fill=SKIN, stroke="#92400e", sw=2)]
    body += [P("M152 126 L168 140", stroke=ink, sw=7), C(176, 150, 14, fill="#f1f5f9", stroke=ink, sw=3)]
    # the movement: bend at the hips
    body += [curve_arrow(62, 172, 110, -68, -32, TEAL, 4)]
    body += [T(34, 24, "Bend from the waist", 15, bold=True, anchor="start", fill=TEAL)]
    body += [T(98, 50, "Start: standing", 12, anchor="start", fill="#475569"), T(98, 64, "up straight", 12, anchor="start", fill="#475569")]
    body += [T(330, 96, "Lower until your chin", 13, bold=True), T(330, 112, "is just above the cue", 13, bold=True)] + leader(290, 120, 190, 142)
    body += [T(260, 302, "Keep the cue as level as you can.", 13, bold=True)]
    save("strike-a-snooker-ball-straight-bend.svg", "Bending down over the table",
         "Side view of a right-handed player bending over a snooker table. A dashed grey outline shows the player standing up straight. A curved arrow around the hips shows the body bending forward from the waist until the chin is just above the cue, which is nearly level and points at the white ball. The bridge hand rests on the cloth. Text says bend from the waist, start standing up straight, lower until your chin is just above the cue, and keep the cue as level as you can.",
         520, 312, body)


def build_snooker():
    snooker_main()
    snooker_step1()
    snooker_step2()
    snooker_step3()
    snooker_step4()
    snooker_bend()
    snooker_step5()
    snooker_step6()


# ====================================================================== BENCH PRESS
STEEL = "#cbd5e1"
ARM_C = "#f59e0b"     # safety arms
BENCH_C = "#64748b"


def plate_f(x, y, h, w=14):
    """A weight plate seen from the side of the bar (front view): tall thin rectangle centred on y."""
    return R(x, y - h / 2, w, h, "#475569", "#1e293b", 2, 3)


def barbell_front(x1, x2, y, plates_left, plates_right, collars=True, tilt=0):
    """Front view of a barbell. plates_* are lists of heights, the biggest nearest the middle."""
    g = [f'<g transform="rotate({tilt} {(x1 + x2) / 2} {y})">', L(x1, y, x2, y, "#94a3b8", 8), L(x1, y, x2, y, STEEL, 4)]
    # Plates are drawn from the outside in, smallest first, so the biggest plate sits nearest the middle.
    # The collar goes on the outside: between the outer plate and the end of the bar.
    x = x1 + 30
    for h in sorted(plates_left):
        g.append(plate_f(x, y, h)); x += 15
    if collars and plates_left:
        g.append(R(x1 + 30 - 11, y - 12, 10, 24, ARM_C, "#92400e", 2, 3))
    x = x2 - 30
    for h in sorted(plates_right):
        x -= 15
        g.append(plate_f(x, y, h))
    if collars and plates_right:
        g.append(R(x2 - 30 + 1, y - 12, 10, 24, ARM_C, "#92400e", 2, 3))
    g.append("</g>")
    return g


def rack_front(left=130, right=390, top=66, floor=292, hooks_y=118, arms_y=206, arm_len=50):
    """Two uprights with hooks and safety arms, seen from the head end of the bench."""
    g = []
    for ux, sign in ((left, 1), (right, -1)):
        g += [R(ux - 7, top, 14, floor - top, "#a8a29e", "#57534e", 2, 2), R(ux - 30, floor - 6, 60, 6, "#a8a29e", "#57534e", 2, 2)]
        inner = ux + sign * 7
        g += [R(min(inner, inner + sign * 24), hooks_y - 3, 24, 6, "#78716c", "#44403c", 1.5, 2)]
        g += [R(min(inner, inner + sign * arm_len), arms_y - 4, arm_len, 8, ARM_C, "#92400e", 2, 2)]
    return g


def lifter_front(cx=260, bench_y=226, floor=292, arms_up=True, hand_dx=75, hand_y=110, chest_y=190):
    """Head-end view: bench, torso, head, legs, and arms up to the bar."""
    g = [R(cx - 36, bench_y, 72, 12, BENCH_C, "#334155", 2, 3), R(cx - 30, bench_y + 12, 8, floor - bench_y - 12, BENCH_C, "#334155", 1.5), R(cx + 22, bench_y + 12, 8, floor - bench_y - 12, BENCH_C, "#334155", 1.5)]
    g += [P(f"M{cx - 20} {bench_y - 2} L{cx - 72} {floor - 6}", stroke=INK, sw=10), P(f"M{cx + 20} {bench_y - 2} L{cx + 72} {floor - 6}", stroke=INK, sw=10)]
    g += [L(cx - 92, floor - 4, cx - 58, floor - 4, INK, 8), L(cx + 58, floor - 4, cx + 92, floor - 4, INK, 8)]
    g += [R(cx - 56, chest_y, 112, bench_y - chest_y + 2, "#94a3b8", INK, 3, 22)]
    if arms_up:
        g += [P(f"M{cx - 50} {chest_y + 12} L{cx - hand_dx} {hand_y}", stroke=INK, sw=9), P(f"M{cx + 50} {chest_y + 12} L{cx + hand_dx} {hand_y}", stroke=INK, sw=9)]
    g += [C(cx, chest_y + 18, 15, fill="#f1f5f9", stroke=INK, sw=3)]
    return g


def bench_main():
    body = [T(260, 22, "Bench press set-up, seen from the head of the bench", 14, bold=True, fill=TEAL)]
    body += [L(20, 292, 500, 292, GREY, 2)]
    body += rack_front()
    body += lifter_front()
    body += barbell_front(60, 460, 106, [100, 80], [100, 80], True)
    body += [C(185, 110, 8, fill=SKIN, stroke="#92400e", sw=2), C(335, 110, 8, fill=SKIN, stroke="#92400e", sw=2)]
    body += [T(260, 50, "Bar over your shoulders, arms straight", 13, bold=True), T(110, 252, "Safety arms", 13, bold=True, fill="#b45309")]
    body += leader(110, 238, 150, 208)
    body += [T(66, 184, "Same weight", 12, bold=True), T(66, 199, "on both ends", 12, bold=True)] + leader(66, 170, 98, 154)
    body += [T(466, 252, "Feet flat on", 12, bold=True), T(466, 267, "the floor", 12, bold=True)] + leader(440, 244, 352, 284)
    body += [T(466, 184, "Hands slightly", 12, bold=True), T(466, 199, "wider than", 12, bold=True), T(466, 214, "your shoulders", 12, bold=True)] + leader(430, 176, 342, 116)
    save("bench-press-safely.svg", "A bench press set-up from the head of the bench",
         "A lifter lying on a flat bench seen from the head end, inside a rack with two uprights. The bar is held over the chest with straight arms and hands slightly wider than the shoulders. Equal plates sit on both ends of the bar. Orange safety arms stick out from the uprights beside the bench. Both feet are flat on the floor. Text says bar over your shoulders with arms straight, safety arms, same weight on both ends, feet flat on the floor and hands slightly wider than your shoulders.",
         520, 306, body)


def bench_step_arms():
    body = [T(260, 22, "Set the hooks and the safety arms", 14, bold=True, fill=TEAL)]
    body += [L(20, 292, 500, 292, GREY, 2)]
    body += rack_front(arms_y=204, hooks_y=104)
    body += lifter_front(arms_up=False, chest_y=176)
    # bar resting on the chest at its lowest point
    body += barbell_front(60, 460, 168, [100, 80], [100, 80], True)
    body += [C(260, 168, 4, fill=RED, stroke=RED, sw=1)]
    # ghost bar on the hooks
    body += [L(150, 104, 370, 104, "#94a3b8", 3, "6 5")]
    body += [T(260, 64, "Hooks: the bar starts here", 13, bold=True)] + leader(260, 72, 260, 100)
    body += [T(260, 124, "Lowest point: bar on your chest", 12, bold=True, fill=RED)] + [L(260, 130, 260, 160, RED, 1.5)]
    body += [T(120, 250, "Safety arms: just below", 13, bold=True, fill="#b45309"), T(120, 266, "the bar's lowest point", 13, bold=True, fill="#b45309")] + leader(120, 234, 168, 208)
    save("bench-press-safely-step2.svg", "Hooks and safety arms",
         "A rack seen from the head end of the bench with a lifter lying under a bar that rests on the chest. A dashed line at the top marks the hooks where the bar starts. Orange safety arms stick out from the uprights just below the height of the bar at the chest. Text says hooks: the bar starts here, lowest point: bar on your chest, and safety arms: just below the bar's lowest point.",
         520, 306, body)


def bench_step_load():
    body = [T(260, 22, "Load both ends the same", 14, bold=True, fill=TEAL)]
    body += [R(14, 40, 492, 120, "#f0fdf4", GREEN, 2, 10), R(14, 172, 492, 124, "#fef2f2", RED, 2, 10)]
    body += good(44, 64) + bad(44, 196)
    body += barbell_front(60, 460, 98, [76, 60], [76, 60], True)
    body += [T(260, 148, "Same plates on both ends, collars fitted", 13, bold=True, fill=GREEN)]
    body += barbell_front(60, 460, 224, [76, 60], [76], False, tilt=3)
    body += [T(260, 286, "Uneven plates, no collars: the bar tips and plates slide off", 13, bold=True, fill=RED)]
    save("bench-press-safely-step3.svg", "Loading the bar evenly",
         "Two drawings of a barbell from the front. The top one has two matching plates on each end and a collar on each end, marked as correct, with the text same plates on both ends, collars fitted. The bottom one has two plates on the left and one on the right, no collars, and is tilted, marked as wrong, with the text uneven plates, no collars: the bar tips and plates slide off.",
         520, 310, body)


def side_lifter(ox=0, bar_arms="up"):
    """Side view of the lifter lying with the head to the left. Returns drawing parts."""
    g = [L(20, 262, 500, 262, GREY, 2)]
    g += [R(90, 186, 320, 12, BENCH_C, "#334155", 2, 3), R(140, 198, 8, 64, BENCH_C, "#334155", 1.5), R(350, 198, 8, 64, BENCH_C, "#334155", 1.5)]
    g += [P("M262 174 L350 140 L346 254", stroke=INK, sw=15), L(346, 254, 374, 254, INK, 10)]
    g += [P("M168 173 L262 173", stroke=INK, sw=24), C(120, 169, 15, fill="#f1f5f9", stroke=INK, sw=3)]
    return g


def bench_step_points():
    body = [T(260, 22, "Five points stay in place all through the lift", 14, bold=True, fill=TEAL)]
    body += side_lifter()
    def dot(x, y, n):
        return [C(x, y, 12, fill=TEAL, stroke="#ffffff", sw=2), T(x, y + 5, str(n), 13, bold=True, fill="#ffffff")]
    body += dot(120, 146, 1) + dot(185, 146, 2) + dot(256, 146, 3) + dot(346, 228, 4)
    body += lines(40, 56, ["1  Head on the bench", "2  Shoulders and upper back on the bench", "3  Hips on the bench", "4  Both feet flat on the floor (two points)"], 13, 20, anchor="start", bold=True)
    body += [T(260, 296, "Do not lift your head, hips or heels while you press.", 13, fill="#475569")]
    save("bench-press-safely-step4.svg", "Five points of contact",
         "A lifter lying on a flat bench seen from the side, with numbered dots marking four of the five points of contact: 1 head on the bench, 2 shoulders and upper back on the bench, 3 hips on the bench, and 4 both feet flat on the floor. Text underneath says do not lift your head, hips or heels while you press.",
         520, 306, body)


def ring(cx, cy, closed):
    """Cross-section of a bar with the hand around it. closed = thumb wraps round the bar."""
    g = [C(cx, cy, 15, fill=STEEL, stroke=INK, sw=3)]
    def arc(a0, a1, color, w):
        r = 25
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        large = 1 if (a1 - a0) % 360 > 180 else 0
        return P(f"M{x0:.1f} {y0:.1f} A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}", stroke=color, sw=w, cap="round")
    if closed:
        g += [arc(120, 330, "#92400e", 17), arc(120, 330, SKIN, 12), arc(300, 130, "#92400e", 17), arc(300, 130, "#fdba74", 12)]
    else:
        g += [arc(120, 330, "#92400e", 17), arc(120, 330, SKIN, 12)]
        # thumb lies along the fingers instead of closing the ring
        g += [L(cx + 36, cy + 22, cx + 36, cy - 8, "#92400e", 17), L(cx + 36, cy + 22, cx + 36, cy - 8, "#fdba74", 12)]
    return g


def bench_step_grip():
    body = [T(260, 22, "Wrap your thumbs around the bar", 14, bold=True, fill=TEAL)]
    body += [R(14, 40, 240, 190, "#f0fdf4", GREEN, 2, 10), R(266, 40, 240, 190, "#fef2f2", RED, 2, 10)]
    body += good(40, 64) + bad(292, 64)
    body += ring(134, 135, True) + ring(386, 135, False)
    body += [T(134, 76, "Thumbs around", 14, bold=True, fill=GREEN), T(386, 76, "Thumbs on top", 14, bold=True, fill=RED)]
    body += lines(134, 188, ["Fingers and thumb close", "a ring around the bar."], 13, 17, fill="#475569")
    body += lines(386, 188, ["The ring is open, so the bar", "can slip out of your hands."], 13, 17, fill=RED)
    body += [T(260, 256, "Bar in the heel of the palm, wrists straight, grip firm.", 13, bold=True)]
    save("bench-press-safely-step5.svg", "Thumbs around the bar",
         "Two drawings of the end of a bar with a hand around it. On the left, marked as correct, the fingers and thumb close a ring around the bar. On the right, marked as wrong, the thumb lies along the fingers so the ring is open and the bar can slip out. Text underneath says to hold the bar in the heel of the palm with straight wrists and a firm grip.",
         520, 270, body)


def arm_top(cx, ys, hand_dx, hand_dy, color):
    """Top view: torso axis is vertical. Shoulders at cx +/- 24, hands (and elbows) at cx +/- hand_dx, hand_dy below the shoulders."""
    sh = 24
    g = [R(cx - 28, ys - 6, 56, 84, "#e2e8f0", INK, 3, 20), C(cx, ys - 30, 16, fill="#f1f5f9", stroke=INK, sw=3)]
    for s in (-1, 1):
        g += [L(cx + s * sh, ys, cx + s * hand_dx, ys + hand_dy, INK, 9), C(cx + s * hand_dx, ys + hand_dy, 8, fill=SKIN, stroke="#92400e", sw=2)]
    g += [L(cx + (-1) * hand_dx - 14, ys + hand_dy, cx + hand_dx + 14, ys + hand_dy, "#475569", 5)]
    return g


def bench_step_elbows():
    body = [T(260, 22, "Lower with your elbows tucked, seen from above", 14, bold=True, fill=TEAL)]
    body += [R(14, 36, 240, 220, "#f0fdf4", GREEN, 2, 10), R(266, 36, 240, 220, "#fef2f2", RED, 2, 10)]
    body += good(40, 58) + bad(292, 58)
    body += arm_top(134, 120, 62, 36, GREEN) + arm_top(386, 120, 80, 0, RED)
    body += [T(150, 58, "Tucked", 14, bold=True, fill=GREEN), T(402, 58, "Flared out", 14, bold=True, fill=RED)]
    body += lines(134, 228, ["Upper arms about", "45 to 60 degrees from your body"], 12, 16, fill=GREEN, bold=True)
    body += lines(386, 228, ["Upper arms at about 90 degrees", "can strain the shoulders"], 12, 16, fill=RED, bold=True)
    save("bench-press-safely-step8.svg", "Elbows tucked compared with elbows flared out",
         "Two drawings of a lifter seen from above lying on a bench, with the head at the top and the bar held across the chest. On the left, marked as correct, the elbows are tucked so the upper arms are about 45 to 60 degrees from the body. On the right, marked as wrong, the elbows are flared out to about 90 degrees from the body, which can strain the shoulders.",
         520, 266, body)


def bench_step_path():
    body = [T(260, 22, "The bar goes down to mid-chest and back up", 14, bold=True, fill=TEAL)]
    body += [R(14, 36, 240, 214, "#f8fafc", GREY, 2, 10), R(266, 36, 240, 214, "#f8fafc", GREY, 2, 10)]
    body += [T(134, 58, "1  Start: arms straight,", 13, bold=True), T(134, 74, "bar over your shoulders", 13, bold=True)]
    body += [T(386, 58, "2  Bottom: bar on mid-chest,", 13, bold=True), T(386, 74, "forearm upright", 13, bold=True)]
    # frame 1
    f1 = side_lifter()[1:]  # skip the floor line, drawn per frame below
    f1 += [P("M160 178 L160 98", stroke=TEAL, sw=8), C(160, 98, 24, fill="#e2e8f0", stroke=INK, sw=3), C(160, 98, 4, fill=INK, stroke=INK, sw=1)]
    body += [L(24, 218, 244, 218, GREY, 2)] + grp("translate(-40 34) scale(0.7)", f1)
    # frame 2
    f2 = side_lifter()[1:]
    f2 += [P("M160 178 L204 216 L204 170", stroke=TEAL, sw=8), C(204, 170, 24, fill="#e2e8f0", stroke=INK, sw=3), C(204, 170, 4, fill=INK, stroke=INK, sw=1)]
    body += [L(276, 218, 496, 218, GREY, 2)] + grp("translate(212 34) scale(0.7)", f2)
    body += [T(386, 240, "Elbow is below the bench", 12, fill="#475569")]
    body += [T(134, 240, "Lock out the arms", 12, fill="#475569")]
    body += lines(260, 272, ["Lower slowly. Press up and slightly back until your", "arms are straight again over your shoulders."], 13, 17, bold=True)
    save("bench-press-safely-step9.svg", "The path of the bar",
         "Two side views of a lifter on a bench, side by side. In the first, marked start, the arms are straight and the bar is over the shoulders. In the second, marked bottom, the bar is on the middle of the chest, the forearm is upright and the elbow is below the level of the bench. Text underneath says to lower slowly, then press up and slightly back until the arms are straight again over the shoulders.",
         520, 310, body)


def build_bench():
    bench_main()
    bench_step_arms()
    bench_step_load()
    bench_step_points()
    bench_step_grip()
    bench_step_elbows()
    bench_step_path()


if __name__ == "__main__":
    which = sys.argv[1:] or ["snooker"]
    if "snooker" in which:
        build_snooker()
    if "bench" in which:
        build_bench()
    path = Path(__file__).resolve().parent / "sports_alts.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    old.update(ALTS)
    path.write_text(json.dumps(old, indent=1, ensure_ascii=False), encoding="utf-8")
    print("Wrote", ", ".join(sorted(ALTS)))
