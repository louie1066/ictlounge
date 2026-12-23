#!/usr/bin/env python3
"""Section pictures for Tobbo's Polar Expedition (images/blocks-course-3/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("blocks-course-3")
SNOW, SNOW2 = ("#eaf5ff", "#93c5fd"), ("#dcecfb", "#93c5fd")


def board(p, x, y, cols, rows, s):
    for r in range(rows):
        for k in range(cols):
            p.rect(x + k * s, y + r * s, s, s, SNOW if (r + k) % 2 == 0 else SNOW2, 0, 2)


# 1 Which Way, Tobbo?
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
p = Pic("A program that says repeat until snowman ahead, forward. It works on a short path and on a long path, because Tobbo stops at the snowman each time")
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

# 3 This or That
p = Pic("A program that says if snowman ahead, turn right, else forward. With a snowman Tobbo turns, and with a clear path Tobbo walks on")
p.rect(14, 14, 452, 160, AMBER, 14); p.text(34, 52, "If snowman ahead", 30, True, anchor="start")
p.rect(60, 66, 210, 40, GREEN, 10); p.text(165, 96, "Turn right", 28, True)
p.text(34, 132, "else", 28, True, anchor="start")
p.rect(110, 126, 160, 40, BLUE, 10); p.text(190, 156, "Forward", 28, True)
S = 62
for y, snow in ((190, True), (264, False)):          # a snowman ahead means turn; a clear path means walk
    board(p, 14, y, 4, 1, S)
    cy, x0 = y + S / 2, 14 + S + S / 2
    p.circle(x0, cy, 21, ("#1f2937", "#0f2a44"), 3); p.poly([(x0 + 12, cy), (x0 - 7, cy - 11), (x0 - 7, cy + 11)], ("#facc15", "#facc15"), 1)
    if snow:
        snowman(x0 + S, cy); p.rect(294, y + 4, 172, 54, GREEN, 12); p.text(380, y + 41, "Turn", 30, True)
    else:
        p.line(f"M{x0 + 26} {cy}H{x0 + 2 * S - 8}", stroke=BLUE[1]); p.rect(294, y + 4, 172, 54, BLUE, 12); p.text(380, y + 41, "Walk", 30, True)
c.add(3, "section-3-this-or-that.svg", p)

# 4 Moves with a Number
p = Pic("A move that says repeat number, forward, then turn right. My move 2 walks two squares and my move 5 walks five squares")
PINK = ("#fce7f3", "#be185d")
p.rect(14, 14, 452, 122, PINK, 14); p.text(34, 52, "My move (number)", 30, True, anchor="start")
p.rect(34, 68, 262, 56, AMBER, 10); p.text(165, 105, "Repeat number", 30, True)
p.rect(308, 68, 146, 56, GREEN, 10); p.text(381, 105, "Turn right", 28, True)
S = 62
for y, n in ((156, 2), (252, 5)):                    # the same move with two different numbers
    p.rect(14, y, 72, 62, PINK, 12); p.text(50, y + 45, str(n), 40, True)
    board(p, 94, y, 6, 1, S)
    cy, x0, x1 = y + S / 2, 94 + S / 2, 94 + n * S + S / 2
    p.line(f"M{x0 + 26} {cy}H{x1 - 24}", stroke=BLUE[1])
    p.circle(x0, cy, 21, ("#1f2937", "#0f2a44"), 3); p.poly([(x0 + 12, cy), (x0 - 7, cy - 11), (x0 - 7, cy + 11)], ("#facc15", "#facc15"), 1)
    p.tick(x1, cy, 19)
c.add(4, "section-4-number.svg", p)

# 5 Tobbo's Snow Power
p = Pic("A program that says repeat until power is 0, forward, power down. Tobbo starts with power 3 and walks three squares while the power goes down to 0")
VIOLET = ("#ede9fe", "#6d28d9")
p.rect(14, 14, 452, 126, AMBER, 14); p.text(34, 54, "Repeat until power is 0", 30, True, anchor="start")
p.rect(34, 72, 186, 56, BLUE, 10); p.text(127, 109, "Forward", 30, True)
p.rect(234, 72, 214, 56, VIOLET, 10); p.text(341, 109, "Power down", 30, True)
S = 113
board(p, 14, 216, 4, 1, S)
for k in range(4):                                   # the power on each square of the walk: 3, 2, 1, 0
    cx = 14 + k * S + S / 2
    p.rect(cx - 32, 154, 64, 54, VIOLET if k < 3 else GREEN, 12); p.text(cx, 195, str(3 - k), 40, True)
cy, x0, x1 = 216 + S / 2, 14 + S / 2, 14 + 3.5 * S
p.line(f"M{x0 + 38} {cy}H{x1 - 36}", stroke=BLUE[1])
p.circle(x0, cy, 32, ("#1f2937", "#0f2a44"), 3); p.poly([(x0 + 18, cy), (x0 - 11, cy - 17), (x0 - 11, cy + 17)], ("#facc15", "#facc15"), 1)
p.tick(x1, cy, 28)
c.add(5, "section-5-power.svg", p)

# 6 The Great Expedition
p = Pic("A maze with walls of snowmen. Tobbo keeps the wall on the right and follows it all the way to the flag at the end")
S, X, Y = 66, 9, 5
MAZE = ("####...", "o..###.", "##...#.", ".###.#.", "...#.F#")
board(p, X, Y, 7, 5, S)
at = lambda k, r: (X + k * S + S / 2, Y + r * S + S / 2)
for r, row in enumerate(MAZE):
    for k, ch in enumerate(row):
        if ch == "#":
            snowman(*at(k, r))
(ax, ay), (bx, by), (cx, cy), (fx, fy) = at(0, 1), at(2, 1), at(4, 2), at(5, 4)
p.line(f"M{ax + 28} {ay}H{bx}V{cy}H{cx}V{fy}H{fx - 26}", stroke=BLUE[1])
p.circle(ax, ay, 23, ("#1f2937", "#0f2a44"), 3); p.poly([(ax + 13, ay), (ax - 8, ay - 12), (ax - 8, ay + 12)], ("#facc15", "#facc15"), 1)
p.path(f"M{fx - 12} {fy + 24}V{fy - 24}", "#92400e", sw=5); p.poly([(fx - 9, fy - 24), (fx + 22, fy - 12), (fx - 9, fy)], ("#d93636", "#7f1d1d"), 2)
c.add(6, "section-6-expedition.svg", p)

c.patch()
