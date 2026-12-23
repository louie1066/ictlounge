#!/usr/bin/env python3
"""Section pictures for Tobbo's Game Workshop (images/blocks-course-4/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("blocks-course-4")
SNOW, SNOW2 = ("#eaf5ff", "#93c5fd"), ("#dcecfb", "#93c5fd")


def board(p, x, y, cols, rows, s):
    for r in range(rows):
        for k in range(cols):
            p.rect(x + k * s, y + r * s, s, s, SNOW if (r + k) % 2 == 0 else SNOW2, 0, 2)


def key(p, x, y, s, way):
    """A game button with an arrow ("up" or "right")."""
    p.rect(x, y, s, s, ("#5b21b6", "#a78bfa"), 14, 4)
    u, m = s / 60, {"up": [(30, 12), (48, 34), (37, 34), (37, 48), (23, 48), (23, 34), (12, 34)],
                    "right": [(48, 30), (26, 12), (26, 23), (12, 23), (12, 37), (26, 37), (26, 48)]}[way]
    p.poly([(x + a * u, y + b * u) for a, b in m], ("#ffffff", "#ffffff"), 1)


# 1 You Are in Control
p = Pic("Two game buttons with their code. When I tap the up button, Tobbo goes up. When I tap the right button, Tobbo goes right. Two taps take Tobbo to a fish")
for y, way, word in ((14, "up", "Up"), (94, "right", "Right")):
    p.rect(14, y, 452, 70, PURPLE, 14)
    p.text(34, y + 45, "When I tap", 30, True, anchor="start")
    key(p, 212, y + 7, 56, way)
    p.rect(290, y + 9, 160, 52, BLUE, 10); p.text(370, y + 46, word, 30, True)
S, X, Y = 72, 14, 182
board(p, X, Y, 4, 2, S)
at = lambda k, r: (X + k * S + S / 2, Y + r * S + S / 2)
(ax, ay), (bx, by), (tx, ty) = at(0, 1), at(0, 0), at(1, 0)
p.line(f"M{ax} {ay - 26}V{by + 6}", stroke=BLUE[1]); p.line(f"M{bx + 6} {by}H{tx - 34}", stroke=BLUE[1])
p.circle(ax, ay, 23, ("#1f2937", "#0f2a44"), 3); p.circle(ax, ay + 5, 13, ("#ffffff", "#ffffff"), 1)
p.circle(ax - 6, ay - 5, 4, ("#ffffff", "#ffffff"), 1); p.circle(ax + 6, ay - 5, 4, ("#ffffff", "#ffffff"), 1)
p.circle(ax - 6, ay - 5, 1.8, ("#1f2937", "#1f2937"), 1); p.circle(ax + 6, ay - 5, 1.8, ("#1f2937", "#1f2937"), 1)
p.poly([(ax - 5, ay), (ax + 5, ay), (ax, ay + 7)], ("#f59e0b", "#f59e0b"), 1)
p.path(f"M{tx - 26} {ty}Q{tx - 6} {ty - 22} {tx + 12} {ty}Q{tx - 6} {ty + 22} {tx - 26} {ty}Z", "#c2410c", "#f97316")
p.path(f"M{tx + 10} {ty}L{tx + 27} {ty - 13}V{ty + 13}Z", "#c2410c", "#fb923c"); p.circle(tx - 15, ty - 3, 2.5, ("#1f2937", "#1f2937"), 1)
key(p, 322, 222, 64, "up"); key(p, 402, 222, 64, "right")
c.add(1, "section-1-control.svg", p)

c.patch()
