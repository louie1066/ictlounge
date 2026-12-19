#!/usr/bin/env python3
"""Section pictures for Logo Basic (images/logo-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
import math
from section_pics_lib import *

c = Course("logo-course")

# 1 Meet the Turtle
p = Pic("The turtle moves forward in a straight line with FD 150 and leaves a line behind it; the commands FD, BK, CS and HOME are listed")
for k, t in enumerate(["FD 100", "BK 50", "CS", "HOME"]):
    p.rect(20, 40 + k * 66, 130, 48, BLUE); p.text(85, 73 + k * 66, t, 22, True, mono=True)
p.path("M320 280V130", BLUE[1], sw=5); p.circle(320, 280, 6, GREY, 2); p.turtle(320, 116, 0, 20)
p.text(342, 210, "FD 150", 22, True, mono=True, anchor="start"); p.text(320, 312, "home", 18, fill=LINE)
c.add(1, "section-1-meet-turtle.svg", p)

# 2 Turning
p = Pic("A square drawn by going forward 150 and turning right 90 degrees at each corner, with the 90 degree turn marked at one corner")
p.path("M190 220V70H340V220H190", BLUE[1], sw=5)
p.path("M340 70H410", LINE, sw=3, dash="6 5"); p.arc_arrow(340, 70, 38, 90, 180)
p.text(384, 118, "90°", 22, True, anchor="start")
p.turtle(190, 236, 0, 16)
for k, t in enumerate(["FD 150", "RT 90"]):
    p.rect(14, 80 + k * 66, 120, 46, BLUE); p.text(74, 111 + k * 66, t, 20, True, mono=True)
p.text(240, 302, "RT turns right, LT turns left", 19, True)
c.add(2, "section-2-turning.svg", p)

# 3 The Pen
p = Pic("A line with a gap in it: the pen is down and draws, then lifted with PU so the turtle moves without drawing, then put down again with PD; three pen colours are shown")
p.path("M50 140H170", BLUE[1], sw=6); p.path("M170 140H310", "#94a3b8", sw=4, dash="4 10"); p.path("M310 140H410", BLUE[1], sw=6)
p.turtle(428, 140, 90, 14)
for x, t, w in [(110, "PD", "draws"), (240, "PU", "moves"), (360, "PD", "draws")]:
    p.text(x, 100, t, 24, True, mono=True); p.text(x, 182, w, 18, fill=LINE)
for k, col in enumerate(["#ef4444", "#3b82f6", "#22c55e"]):
    p.parts.append(f'<circle cx="{150 + k * 90}" cy="246" r="22" fill="{col}" stroke="{INK}" stroke-width="3"/>')
p.text(240, 306, "SETPC picks the pen colour", 19, True)
c.add(3, "section-3-pen.svg", p)

# 4 REPEAT
p = Pic("A five-sided shape drawn with REPEAT 5 [FD 80 RT 72]: five equal sides and five turns of 72 degrees")
cx, cy, R = 150, 178, 104
pts = [(cx + R * math.cos(math.radians(-90 + 72 * k)), cy + R * math.sin(math.radians(-90 + 72 * k))) for k in range(5)]
p.poly(pts, ("none", BLUE[1]), sw=5)
p.turtle(pts[0][0], pts[0][1], 126, 13)
p.code(290, 50, 176, ["REPEAT 5 [", "  FD 80", "  RT 72", "]"], 18)
p.text(378, 232, "5 sides", 19, True); p.text(378, 262, "5 × 72° = 360°", 19, True)
c.add(4, "section-4-repeat.svg", p)

# 5 Procedures
p = Pic("A procedure called SQUARE with an input called SIZE, used three times to draw squares of size 30, 60 and 90")
p.code(14, 30, 296, ["TO SQUARE :SIZE", "REPEAT 4 [FD :SIZE RT 90]", "END"], 16)
for k, (t, col) in enumerate([("SQUARE 30", BLUE), ("SQUARE 60", AMBER), ("SQUARE 90", GREEN)]):
    p.rect(334, 30 + k * 52, 134, 42, col); p.text(401, 58 + k * 52, t, 17, True, mono=True)
for (x, s, col) in [(40, 30, BLUE), (100, 60, AMBER), (200, 90, GREEN)]:
    p.rect(x, 304 - s, s, s, ("none", col[1]), 0, 5)
c.add(5, "section-5-procedures.svg", p)

# 6 Moving Around the Screen
p = Pic("The turtle screen with an x axis and a y axis crossing at the middle; the command SETXY 110 90 sends the turtle to the point 110 across and 90 up")
p.line("M30 190H450"); p.line("M240 330V20")
p.text(462, 196, "x", 21, True, mono=True, anchor="middle"); p.text(254, 30, "y", 21, True, mono=True, anchor="start")
p.text(226, 210, "0", 18, True, anchor="end", fill=LINE)
p.path("M350 190V100", GREEN[1], sw=3, dash="6 5"); p.path("M240 100H350", AMBER[1], sw=3, dash="6 5")
p.circle(350, 100, 6, BLUE, 2); p.turtle(350, 100, 30, 14)
p.text(350, 220, "x = 110", 19, True, mono=True); p.text(232, 106, "y = 90", 19, True, mono=True, anchor="end")
p.code(14, 18, 190, ["SETXY 110 90"], 18)
c.add(6, "section-6-screen.svg", p)

# 7 Numbers, Variables and Random
p = Pic("A frame of shapes scattered at random places in random colours, with the commands MAKE SIZE 50, FD SIZE and SETPC RANDOM 15")
p.code(14, 34, 206, ['MAKE "SIZE 50', "FD :SIZE", "SETPC RANDOM 15"], 17)
p.text(14, 164, "MAKE keeps a number", 18, anchor="start", fill=LINE); p.text(14, 192, "RANDOM surprises you", 18, anchor="start", fill=LINE)
p.rect(236, 34, 230, 220, WHITE, 8, 2)
cols = ["#ef4444", "#3b82f6", "#22c55e", "#f59e0b", "#8b5cf6", "#ec4899"]
spots = [(262, 64, 10), (322, 110, 16), (290, 190, 12), (380, 60, 14), (420, 130, 10), (360, 168, 18), (270, 230, 9), (430, 220, 14), (340, 232, 11), (400, 90, 8)]
for k, (x, y, r) in enumerate(spots):
    if k % 2:
        p.raw(f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" fill="{cols[k % 6]}" stroke="{INK}" stroke-width="2"/>')
    else:
        p.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cols[k % 6]}" stroke="{INK}" stroke-width="2"/>')
p.rect(14, 280, 452, 44, AMBER); p.text(240, 310, "REPCOUNT counts the repeats", 19, True)
c.add(7, "section-7-numbers-random.svg", p)

# 8 Fancy Shapes Studio
p = Pic("Fancy shapes drawn with Logo: a five-pointed star and a flower made of eight overlapping circles")
cx, cy, R = 128, 150, 100
star = [(cx + R * math.cos(math.radians(-90 + 144 * k)), cy + R * math.sin(math.radians(-90 + 144 * k))) for k in range(5)]
p.poly(star, AMBER, sw=4)
cols = ["#ef4444", "#f59e0b", "#22c55e", "#3b82f6", "#8b5cf6", "#ec4899", "#14b8a6", "#f97316"]
for k in range(8):
    a = math.radians(45 * k)
    p.raw(f'<circle cx="{352 + 46 * math.cos(a):.1f}" cy="{150 + 46 * math.sin(a):.1f}" r="40" fill="{cols[k]}" fill-opacity="0.18" stroke="{cols[k]}" stroke-width="3.5"/>')
p.text(240, 296, "stars, flowers and spirals", 21, True)
c.add(8, "section-8-fancy-shapes.svg", p)

c.patch()
