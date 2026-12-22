#!/usr/bin/env python3
"""Section pictures for Pip's Polar Expedition (images/blocks-course-3/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("blocks-course-3")
SNOW, SNOW2 = ("#eaf5ff", "#93c5fd"), ("#dcecfb", "#93c5fd")


def board(p, x, y, cols, rows, s):
    for r in range(rows):
        for k in range(cols):
            p.rect(x + k * s, y + r * s, s, s, SNOW if (r + k) % 2 == 0 else SNOW2, 0, 2)


# 1 Which Way, Pip?
p = Pic("A path across a snowy grid: forward two squares, turn left on the spot, then forward two squares up to a fish")
S, X, Y = 66, 14, 38
board(p, X, Y, 4, 4, S)
at = lambda k, r: (X + k * S + S / 2, Y + r * S + S / 2)
(ax, ay), (bx, by), (tx, ty) = at(0, 3), at(2, 3), at(2, 1)
p.line(f"M{ax + 26} {ay}H{bx - 26}", stroke=BLUE[1]); p.line(f"M{bx} {by - 28}V{ty + 34}", stroke=BLUE[1])
for (cx, cy), way in (((ax, ay), "right"), ((bx, by), "up")):          # a round marker with an arrowhead showing the way
    p.circle(cx, cy, 22, ("#1f2937", "#0f2a44"), 3)
    pts = [(cx + 12, cy), (cx - 7, cy - 11), (cx - 7, cy + 11)] if way == "right" else [(cx, cy - 12), (cx - 11, cy + 7), (cx + 11, cy + 7)]
    p.poly(pts, ("#facc15", "#facc15"), 1)
p.path(f"M{tx - 26} {ty}Q{tx - 6} {ty - 22} {tx + 12} {ty}Q{tx - 6} {ty + 22} {tx - 26} {ty}Z", "#c2410c", "#f97316")
p.path(f"M{tx + 10} {ty}L{tx + 27} {ty - 13}V{ty + 13}Z", "#c2410c", "#fb923c"); p.circle(tx - 15, ty - 3, 2.5, ("#1f2937", "#1f2937"), 1)
for k, (t, col) in enumerate([("Forward 2", BLUE), ("Turn left", GREEN), ("Forward 2", BLUE)]):
    p.rect(294, 52 + k * 86, 176, 66, col, 12); p.text(382, 95 + k * 86, t, 30, True)
c.add(1, "section-1-which-way.svg", p)

# 2 Keep Going Until
p = Pic("A program that says repeat until snowman ahead, forward. It works on a short path and on a long path, because Pip stops at the snowman each time")
p.rect(14, 14, 452, 112, AMBER, 14); p.text(34, 56, "Repeat until snowman ahead", 30, True, anchor="start")
p.rect(60, 70, 170, 44, BLUE, 10); p.text(145, 102, "Forward", 30, True)


def snowman(cx, cy):
    p.circle(cx, cy + 9, 15, ("#ffffff", "#5b8fc9"), 3); p.circle(cx, cy - 13, 10, ("#ffffff", "#5b8fc9"), 3)
    p.poly([(cx, cy - 14), (cx + 9, cy - 11), (cx, cy - 9)], ("#f97316", "#f97316"), 1)


for y, n in ((150, 3), (246, 6)):                    # the same program on a short path and on a long path
    S = 62
    board(p, 14, y, 7, 1, S)
    cy, x0, x1 = y + S / 2, 14 + S / 2, 14 + (n - 1) * S + S / 2
    p.line(f"M{x0 + 26} {cy}H{x1 - 24}", stroke=BLUE[1])
    p.circle(x0, cy, 21, ("#1f2937", "#0f2a44"), 3); p.poly([(x0 + 12, cy), (x0 - 7, cy - 11), (x0 - 7, cy + 11)], ("#facc15", "#facc15"), 1)
    p.tick(x1, cy, 19); snowman(14 + n * S + S / 2, cy)
c.add(2, "section-2-until.svg", p)

c.patch()
