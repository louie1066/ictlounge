#!/usr/bin/env python3
"""Section pictures for Code with Tobbo (images/blocks-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from blocks_pics_lib import *

c = Course("blocks-course")

# 1 Meet Tobbo: one arrow, one step
p = Pic("Tobbo the Penguin and one arrow block pointing to a present: one arrow means one step")
at = board(p, 3, 2, 150)
pip(p, *at(0, 1), 130); gift(p, *at(2, 1), 82)
trail(p, (at(0, 1)[0] + 60, at(0, 1)[1]), (at(2, 1)[0] - 56, at(2, 1)[1]))
tile(p, at(1, 0)[0] - 62, at(1, 0)[1] - 62, 124, BLUE, "right")
c.add(1, "section-1-meet-tobbo.svg", p)

# 2 Step by Step: go round the snowman
p = Pic("Tobbo's path goes up, across and down to get round a snowman and reach a present")
at = board(p, 3, 2, 150)
pip(p, *at(0, 1), 120); snowman(p, *at(1, 1), 2.4); gift(p, *at(2, 1), 80)
(ax, ay), (bx, by) = at(0, 0), at(2, 0)
trail(p, (ax, ay + 70), (ax, ay), (bx, by), (bx, by + 92))
c.add(2, "section-2-step-by-step.svg", p)

# 3 Oops! Fix It: find the wrong block
p = Pic("A row of three arrow blocks under a magnifying glass, with the one wrong block shown in red")
for k, (col, way) in enumerate(((BLUE, "right"), (RED, "down"), (BLUE, "right"))):
    tile(p, 24 + k * 150, 40, 130, col, way)
p.path("M284 270L366 328", "#475569", sw=22)
p.raw('<circle cx="239" cy="222" r="74" fill="#ffffff" fill-opacity="0.85" stroke="#475569" stroke-width="12"/>')
tile(p, 193, 176, 92, GREEN, "right")
c.add(3, "section-3-fix-it.svg", p)

# 4 Do It Again: repeat
p = Pic("A repeat symbol with the number 3 beside one arrow block, and Tobbo walking past three presents")
loop(p, 110, 96, 70); p.text(110, 122, "3", 76, True)
tile(p, 270, 36, 124, BLUE, "right")
pip(p, 62, 254, 130)
for k in range(3):
    gift(p, 184 + k * 104, 264, 76)
c.add(4, "section-4-do-it-again.svg", p)

# 5 When This Happens: events
p = Pic("A ringing bell with an arrow to Tobbo, who jumps when it rings")
p.path("M60 228C60 214 84 206 84 150C84 100 108 76 136 76C164 76 188 100 188 150C188 206 212 214 212 228Z", "#b45309", "#fbbf24", 6)
p.circle(136, 250, 20, ("#fbbf24", "#b45309"), 6); p.circle(136, 62, 14, ("#fbbf24", "#b45309"), 6)
p.path("M40 118Q24 140 30 170M232 118Q248 140 242 170", "#1d4ed8", sw=8)
trail(p, (240, 222), (310, 222))
pip(p, 394, 162, 180)
p.path("M346 284h96M364 308h60", "#475569", sw=8)
c.add(5, "section-5-events.svg", p)

# 6 Tobbo's Big Christmas Delivery
p = Pic("Tobbo beside a Christmas tree with a pile of presents")
pip(p, 92, 212, 190); tree(p, 262, 182, 4)
gift(p, 392, 268, 92); gift(p, 396, 186, 66, BLUE)
c.add(6, "section-6-delivery.svg", p)

c.patch()
