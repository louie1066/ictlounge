#!/usr/bin/env python3
"""Section pictures for Tobbo's Coding Quest (images/blocks-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from blocks_pics_lib import *

c = Course("blocks-course-2")

# 1 Bigger Board
p = Pic("Tobbo crosses a big snowy map in two long walks to reach a present")
at = board(p, 8, 6, 54)
(ax, ay), (bx, by) = at(0, 5), at(7, 0)
trail(p, (ax + 26, ay), (bx, ay), (bx, by + 30))
pip(p, ax, ay, 62); gift(p, bx, by, 42); snowman(p, *at(3, 2), 1.1); tree(p, *at(1, 1), .7)
c.add(1, "section-1-bigger-board.svg", p)

# 2 Loops Inside Loops
p = Pic("A small repeat symbol inside a big repeat symbol")
p.circle(240, 170, 158, ("#dcfce7", "#15803d"), 3)
loop(p, 240, 170, 128); p.circle(240, 170, 80, ("#ede9fe", "#6d28d9"), 3)
loop(p, 240, 170, 52, PURPLE[1]); pip(p, 240, 170, 58)
c.add(2, "section-2-loops.svg", p)

# 3 Make a Move
p = Pic("Three arrow blocks packed into one new star block, a move of your own")
for k, way in enumerate(("up", "right", "up")):
    tile(p, 26, 22 + k * 104, 88, BLUE, way)
p.path("M136 34q28 4 28 40v60q0 34 26 36q-26 2 -26 36v60q0 36 -28 40", "#475569", sw=8)
trail(p, (204, 170), (258, 170))
p.rect(280, 76, 184, 188, PURPLE, 30, 6); star(p, 372, 170, 70)
c.add(3, "section-3-my-move.svg", p)

# 4 Choose Your Path: if
p = Pic("A signpost with a question mark: one way has a snowman and the other has a present")
p.rect(226, 120, 28, 200, ("#b45309", "#78350f"), 4)
p.poly([(226, 50), (90, 50), (50, 90), (90, 130), (226, 130)], AMBER, 5)
p.poly([(254, 140), (390, 140), (430, 180), (390, 220), (254, 220)], GREEN, 5)
p.circle(240, 42, 34, BLUE, 5); p.text(240, 58, "?", 48, True)
snowman(p, 108, 232, 2); gift(p, 380, 278, 76)
c.add(4, "section-4-choose.svg", p)

# 5 Count the Presents
p = Pic("Three presents and a counter box showing the number 3")
for k, col in enumerate((("#fecaca", "#b91c1c"), GREEN, BLUE)):
    gift(p, 70 + k * 108, 82, 84, col)
p.rect(130, 152, 220, 170, AMBER, 30, 6); p.text(240, 285, "3", 140, True)
pip(p, 62, 246, 126)
c.add(5, "section-5-count.svg", p)

# 6 Santa's Sleigh Run
p = Pic("Tobbo riding a red sleigh full of presents under a starry sky")
gift(p, 150, 170, 90, GREEN); gift(p, 228, 186, 66, BLUE); pip(p, 318, 138, 150)
p.path("M84 178H390Q396 262 300 262H146Q84 262 84 178Z", "#7f1d1d", "#dc2626", 6)
p.path("M60 310H360Q430 310 434 254Q434 232 414 236M150 262V310M300 262V310", "#475569", sw=12)
for x, y, r in ((62, 62, 24), (232, 46, 16), (420, 92, 22)):
    star(p, x, y, r)
c.add(6, "section-6-sleigh.svg", p)

c.patch()
