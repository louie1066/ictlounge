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


def penguin(p, x, y):
    p.circle(x, y, 23, ("#1f2937", "#0f2a44"), 3); p.circle(x, y + 5, 13, ("#ffffff", "#ffffff"), 1)
    for k in (-6, 6):
        p.circle(x + k, y - 5, 4, ("#ffffff", "#ffffff"), 1); p.circle(x + k, y - 5, 1.8, ("#1f2937", "#1f2937"), 1)
    p.poly([(x - 5, y), (x + 5, y), (x, y + 7)], ("#f59e0b", "#f59e0b"), 1)


def seal(p, x, y, r=25):
    u = r / 25
    p.poly([(x - 14 * u, y + 16 * u), (x - 32 * u, y + 25 * u), (x - 10 * u, y + 25 * u)], ("#475569", "#334155"), 1)
    p.poly([(x + 14 * u, y + 16 * u), (x + 32 * u, y + 25 * u), (x + 10 * u, y + 25 * u)], ("#475569", "#334155"), 1)
    p.circle(x, y, r, ("#64748b", "#334155"), 3); p.circle(x, y + 9 * u, 11 * u, ("#e2e8f0", "#e2e8f0"), 1)
    for k in (-9, 9):
        p.circle(x + k * u, y - 6 * u, 3.6 * u, ("#0f172a", "#0f172a"), 1)
    p.circle(x, y + 4 * u, 3.6 * u, ("#0f172a", "#0f172a"), 1)


# 2 Everybody Moves
p = Pic("The seal's card, Each beat: right, then left. The seal walks to the next square and back while Tobbo waits on the row below. A second card, When we meet, sends Tobbo back to the start")
for y, word in ((14, "Each beat"), (94, "When we meet")):
    p.rect(14, y, 452, 70, PURPLE, 14)
    p.text(80 if y == 14 else 28, y + 45, word, 28, True, anchor="start")
seal(p, 48, 48, 20)
for x, word in ((246, "Right"), (352, "Left")):
    p.rect(x, 23, 100, 52, BLUE, 10); p.text(x + 50, 60, word, 28, True)
p.rect(246, 103, 206, 52, RED, 10); p.text(349, 139, "Back to start", 28, True)
board(p, X, Y, 6, 2, S)
(sx, sy), (ex, ey) = at(2, 0), at(3, 0)
seal(p, sx, sy)
p.line(f"M{sx + 40} {sy - 9}H{ex + 18}", stroke=BLUE[1]); p.line(f"M{ex + 18} {sy + 11}H{sx + 40}", stroke=BLUE[1])
penguin(p, *at(0, 1))
c.add(2, "section-2-seal.svg", p)

# 3 Keep the Score
p = Pic("The card When I get a fish: the score goes up by 1, and if the score is more than 2, the player wins. Above the snow, the score is 2 and the player has 3 lives. Tobbo is one square from a fish")
p.rect(14, 14, 452, 150, PURPLE, 14)
p.text(28, 50, "When I get a fish", 28, True, anchor="start")
p.rect(28, 78, 130, 68, GREEN, 10); p.text(93, 121, "Score +1", 26, True)
p.rect(170, 66, 284, 88, ("#cffafe", "#0e7490"), 12)
p.text(182, 101, "If score is", 22, True, anchor="start"); p.text(182, 134, "more than 2", 22, True, anchor="start")
p.rect(330, 82, 112, 56, AMBER, 10); p.text(386, 118, "You win", 24, True)
p.rect(14, 180, 188, 62, WHITE, 12); p.text(108, 221, "Score 2", 30, True)
p.rect(214, 180, 252, 62, WHITE, 12); p.text(230, 221, "Lives", 30, True, anchor="start")
for x in (344, 388, 432):
    p.path(f"M{x} 228Q{x - 20} 213 {x - 20} 202Q{x - 20} 192 {x - 10} 192Q{x - 3} 192 {x} 199Q{x + 3} 192 {x + 10} 192Q{x + 20} 192 {x + 20} 202Q{x + 20} 213 {x} 228Z", "#b91c1c", "#ef4444")
board(p, X, 254, 6, 1, S)
ex, ey = X + 1.5 * S, 254 + S / 2
penguin(p, ex, ey)
tx = X + 3.5 * S
p.line(f"M{ex + 32} {ey}H{tx - 40}", stroke=BLUE[1])
p.path(f"M{tx - 26} {ey}Q{tx - 6} {ey - 22} {tx + 12} {ey}Q{tx - 6} {ey + 22} {tx - 26} {ey}Z", "#c2410c", "#f97316")
p.path(f"M{tx + 10} {ey}L{tx + 27} {ey - 13}V{ey + 13}Z", "#c2410c", "#fb923c"); p.circle(tx - 15, ey - 3, 2.5, ("#1f2937", "#1f2937"), 1)
c.add(3, "section-3-score.svg", p)


def fish(p, x, y):
    p.path(f"M{x - 26} {y}Q{x - 6} {y - 22} {x + 12} {y}Q{x - 6} {y + 22} {x - 26} {y}Z", "#c2410c", "#f97316")
    p.path(f"M{x + 10} {y}L{x + 27} {y - 13}V{y + 13}Z", "#c2410c", "#fb923c"); p.circle(x - 15, y - 3, 2.5, ("#1f2937", "#1f2937"), 1)


# 4 Surprise!
p = Pic("A star button with its card: roll the dice, and if the dice is more than 3, go right. The dice shows 5. On the snow, Tobbo looks at one fish and four question marks: nobody knows where the next fish will come")
p.rect(14, 14, 346, 150, PURPLE, 14)
p.text(28, 50, "When I tap the star", 26, True, anchor="start")
p.rect(28, 78, 84, 68, ("#ddd6fe", "#6d28d9"), 10); p.text(70, 121, "Roll", 26, True)
p.rect(122, 66, 226, 88, ("#cffafe", "#0e7490"), 12)
p.text(134, 101, "If dice is", 22, True, anchor="start"); p.text(134, 134, "more than 3", 22, True, anchor="start")
p.rect(268, 82, 70, 56, BLUE, 10); p.text(303, 118, "Right", 22, True)
p.rect(376, 44, 90, 90, ("#ffffff", "#6d28d9"), 18, 5)
for x, y in ((398, 66), (444, 66), (421, 89), (398, 112), (444, 112)):
    p.circle(x, y, 8, ("#4c1d95", "#4c1d95"), 1)
board(p, X, Y, 6, 2, S)
penguin(p, *at(1, 1)); fish(p, *at(3, 1))
for k, r in ((0, 0), (2, 0), (4, 0), (5, 1)):
    x, y = at(k, r); p.text(x, y + 15, "?", 44, True, fill="#6d28d9")
c.add(4, "section-4-surprise.svg", p)

# 5 And, Or, Not
p = Pic("An if block with two questions and the word and between them: is the score more than 2, and is the dice more than 3? The score is 4, so the first answer is yes. The dice shows 2, so the second answer is no. Tobbo waits, two squares from a fish")
p.rect(14, 14, 452, 172, ("#cffafe", "#0e7490"), 16)
for y, q, ans, col in ((26, "score more than 2 ?", "Yes", "#15803d"), (124, "dice more than 3 ?", "No", "#475569")):
    p.rect(90, y, 268, 50, ("#ffffff", "#0e7490"), 10, 3); p.text(106, y + 34, q, 25, True, anchor="start")
    p.rect(372, y + 3, 80, 44, (col, col), 14); p.text(412, y + 34, ans, 25, True, fill="#ffffff")
p.text(52, 60, "If", 32, True)
p.rect(90, 82, 84, 36, ("#0e7490", "#155e75"), 18); p.text(132, 109, "and", 26, True, fill="#ffffff")
board(p, X, 200, 3, 1, 90)
penguin(p, X + 45, 245); fish(p, X + 225, 245)
p.poly([(330, 208), (337, 224), (354, 226), (341, 237), (345, 254), (330, 245), (315, 254), (319, 237), (306, 226), (323, 224)], ("#fbbf24", "#b45309"), 3)
p.text(366, 243, "4", 34, True, anchor="start")
p.rect(396, 202, 62, 62, ("#ffffff", "#6d28d9"), 13, 5)
for x, y in ((412, 218), (442, 248)):
    p.circle(x, y, 7, ("#4c1d95", "#4c1d95"), 1)
p.text(240, 325, "Only one yes, so Tobbo waits", 26, True)
c.add(5, "section-5-and-or-not.svg", p)

# 6 Build Your Own Game
p = Pic("A child's own game called My game. On the snow are Tobbo, a seal, a snowman and two fish. Beside it is a list with three steps: snow, parts and name, each with a tick. Under it is a line of real code: score = score + 1")
p.text(159, 42, "My game", 30, True)
board(p, 14, 56, 4, 3, S)
at = lambda k, r: (14 + k * S + S / 2, 56 + r * S + S / 2)
penguin(p, *at(0, 2)); seal(p, *at(1, 0), 22); fish(p, *at(3, 0)); fish(p, *at(2, 2))
sx, sy = at(2, 1)
p.circle(sx, sy + 12, 17, ("#ffffff", "#5b8fc9"), 3); p.circle(sx, sy - 13, 12, ("#ffffff", "#5b8fc9"), 3)
p.poly([(sx, sy - 14), (sx + 12, sy - 11), (sx, sy - 8)], ("#f97316", "#f97316"), 1)
for k in (-5, 5):
    p.circle(sx + k, sy - 17, 1.8, ("#1f2937", "#1f2937"), 1)
for n, word in enumerate(("Snow", "Parts", "Name")):
    y = 62 + n * 72
    p.rect(322, y, 144, 60, ("#dcfce7", "#15803d"), 14)
    p.text(338, y + 40, word, 28, True, anchor="start"); p.line(f"M426 {y + 31}L436 {y + 42}L453 {y + 18}", stroke="#15803d")
p.rect(14, 284, 452, 46, ("#0f2a44", "#0f2a44"), 10); p.text(240, 317, "score = score + 1", 30, True, fill="#ffffff")
c.add(6, "section-6-build-your-own.svg", p)

c.patch()
