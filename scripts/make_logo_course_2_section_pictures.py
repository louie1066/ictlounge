#!/usr/bin/env python3
"""Section pictures for Logo Intermediate (images/logo-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
import math
from section_pics_lib import *

c = Course("logo-course-2")

# 1 Plan Before You Draw
p = Pic("A picture of a house broken into parts to plan the drawing: a square for the walls, a triangle for the roof and a door")
p.text(240, 36, "Break it into parts", 22, True)
for k, (t, col, w) in enumerate([("1 SQUARE", BLUE, 150), ("2 TRIANGLE", AMBER, 170), ("3 DOOR", GREY, 130)]):
    p.rect(14, 80 + k * 66, w, 46, col); p.text(14 + w / 2, 111 + k * 66, t, 19, True, mono=True)
p.rect(240, 170, 160, 110, BLUE, 2, 4)
p.poly([(240, 170), (320, 98), (400, 170)], AMBER, sw=4)
p.rect(300, 222, 36, 58, ("#ffffff", GREY[1]), 2, 3)
c.add(1, "section-1-plan.svg", p)

# 2 Functions That Give Answers
p = Pic("A procedure called double takes 4 and gives back 8 using OUTPUT, and the answer is then used in the command FD 8")
p.text(240, 42, "FD double 4", 24, True, mono=True)
p.rect(14, 134, 70, 48, AMBER); p.text(49, 168, "4", 26, True, mono=True)
p.line("M86 158H120")
p.rect(122, 100, 170, 116, BLUE); p.text(207, 146, "double", 24, True, mono=True); p.text(207, 180, "OUTPUT :N * 2", 16, mono=True)
p.line("M294 158H340")
p.rect(342, 134, 70, 48, GREEN); p.text(377, 168, "8", 26, True, mono=True)
p.line("M377 184V234"); p.rect(312, 236, 130, 46, BLUE); p.text(377, 267, "FD 8", 22, True, mono=True)
c.add(2, "section-2-functions.svg", p)

# 3 Decisions and Logic
p = Pic("The turtle screen with a red edge zone on the right: the turtle walks to the edge, the program tests its position with IF, and it turns back")
p.rect(24, 20, 432, 220, WHITE, 6, 3)
p.raw('<rect x="400" y="21.5" width="54" height="217" fill="#fecaca"/>'); p.text(427, 136, "edge", 17, True, fill=RED[1])
p.path("M64 212L394 84", BLUE[1], sw=5); p.line("M394 84L300 204", stroke=BLUE[1])
p.turtle(292, 212, 219, 15)
p.code(100, 262, 280, ["IF :X > 150 [RT 180]"], 19)
c.add(3, "section-3-decisions.svg", p)

# 4 Loops That Stop When You Say
p = Pic("A guess my number game as a chat: the player guesses 50 and is told too high, guesses 25 and is told too low, then guesses 37 and is told correct")
for k, (who, t, col) in enumerate([("u", "50", BLUE), ("c", "Too high", RED), ("u", "25", BLUE), ("c", "Too low", AMBER), ("u", "37", BLUE), ("c", "Correct!", GREEN)]):
    y = 22 + k * 52
    if who == "u":
        p.rect(330, y, 130, 42, col, 20); p.text(395, y + 29, t, 21, True, mono=True)
    else:
        p.rect(20, y, 180, 42, col, 20); p.text(110, y + 29, t, 21, True)
c.add(4, "section-4-guess-game.svg", p)

# 5 Lists and Data
p = Pic("The list 5, 8, 3, 6 turned into a bar chart with four horizontal bars of matching lengths")
p.text(240, 40, "[5 8 3 6]", 26, True, mono=True)
for k, (v, col) in enumerate(zip([5, 8, 3, 6], [BLUE, GREEN, AMBER, RED])):
    y = 70 + k * 58
    p.text(92, y + 29, str(k + 1), 21, True, anchor="end", fill=LINE)
    p.rect(104, y, v * 40, 42, col, 4, 3); p.text(104 + v * 40 + 12, y + 30, str(v), 22, True, mono=True, anchor="start")
p.text(240, 318, "FOREACH goes through every item", 19, True)
c.add(5, "section-5-lists-data.svg", p)

# 6 Turtle Geometry and Maths
p = Pic("A circle with a point on it at 40 degrees; the distance across from the centre is found with COS and the distance up with SIN")
cx, cy, r = 190, 175, 112
px, py = cx + r * math.cos(math.radians(40)), cy - r * math.sin(math.radians(40))
p.path(f"M{cx - r - 14} {cy}H{cx + r + 14}M{cx} {cy + r + 14}V{cy - r - 14}", LINE, sw=2)
p.raw(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLUE[1]}" stroke-width="4"/>')
p.path(f"M{cx} {cy}L{px:.1f} {py:.1f}", BLUE[1], sw=4)
p.path(f"M{cx} {cy}H{px:.1f}", AMBER[1], sw=5); p.path(f"M{px:.1f} {cy}V{py:.1f}", GREEN[1], sw=5)
p.circle(px, py, 7, BLUE, 3)
p.path(f"M{cx + 34} {cy}A34 34 0 0 0 {cx + 34 * math.cos(math.radians(40)):.1f} {cy - 34 * math.sin(math.radians(40)):.1f}", LINE, sw=2.5)
p.text(cx + 56, cy - 12, "40°", 17, True, anchor="start")
p.text((cx + px) / 2, cy + 26, "COS", 19, True, mono=True, fill=AMBER[1]); p.text(cx + r + 10, (cy + py) / 2 + 6, "SIN", 19, True, mono=True, anchor="start", fill=GREEN[1])
p.rect(358, 100, 112, 52, AMBER); p.text(414, 122, "COS", 17, True, mono=True); p.text(414, 142, "across", 17)
p.rect(358, 170, 112, 52, GREEN); p.text(414, 192, "SIN", 17, True, mono=True); p.text(414, 212, "up", 17)
c.add(6, "section-6-geometry.svg", p)

# 7 Recursion and Fractals
p = Pic("A fractal tree: each branch splits into two smaller branches, the same pattern repeated, with the code of a procedure that calls itself")
p.code(14, 20, 150, ["TO TREE :N", "  ...", "  TREE :N - 1", "END"], 16)
lines = []
def branch(x, y, ang, length, depth):
    x2, y2 = x + length * math.sin(math.radians(ang)), y - length * math.cos(math.radians(ang))
    lines.append((x, y, x2, y2, depth))
    if depth < 7:
        branch(x2, y2, ang - 24, length * 0.74, depth + 1); branch(x2, y2, ang + 24, length * 0.74, depth + 1)
branch(335, 326, 0, 62, 0)
shades = ["#78350f", "#92400e", "#a16207", "#65a30d", "#4d9a1d", "#22a03a", "#16a34a", "#15803d"]
for x1, y1, x2, y2, d in lines:
    p.raw(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{shades[d]}" stroke-width="{max(1.6, 9 - d * 1.1):.1f}" stroke-linecap="round" fill="none"/>')
c.add(7, "section-7-fractals.svg", p)

# 8 Algorithms You Can See
p = Pic("Seven bars of different heights being sorted: two neighbouring bars are compared and swapped, and the sorted bars end up in order from short to tall")
vals = [4, 7, 2, 6, 3, 5, 1]
for k, v in enumerate(vals):
    p.rect(40 + k * 52, 172 - v * 15, 38, v * 15, AMBER if k in (1, 2) else BLUE, 3, 3)
p.line("M130 44H182", both=True); p.text(156, 28, "swap?", 18, True)
for k, v in enumerate(sorted(vals)):
    p.rect(40 + k * 52, 322 - v * 15, 38, v * 15, GREEN, 3, 3)
p.line("M440 120V230"); p.text(440, 106, "sort", 18, True)
p.text(40, 196, "before", 17, True, anchor="start", fill=LINE); p.text(40, 340 - 2, "", 1)
c.add(8, "section-8-algorithms.svg", p)

c.patch()
