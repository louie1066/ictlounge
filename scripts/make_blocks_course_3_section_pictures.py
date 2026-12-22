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

c.patch()
