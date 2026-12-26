#!/usr/bin/env python3
"""Section pictures for Code Like It's 1982 (images/basic-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *

c = Course("basic-course")

# 1 Meet BASIC: a program on the left, the screen of a 1980s home computer on the right
p = Pic("A BASIC program with the lines 10 REM Hi, 20 CLS, 30 PRINT \"Hello\" and 40 PRINT 2+2, and a TV above a 1980s home computer that shows Hello and 4")
p.rect(14, 60, 212, 170, ("#0b1220", "#334155"), 8, 2)
for y, n, word, rest, col in ((98, "10", "REM Hi", "", "#94a3b8"), (134, "20", "CLS", "", "#f0abfc"), (170, "30", "PRINT", ' "Hello"', "#f0abfc"), (206, "40", "PRINT", " 2+2", "#f0abfc")):
    p.text(26, y, n, 19, mono=True, anchor="start", fill="#93c5fd")
    p.text(26 + 3 * 11.2, y, word, 19, mono=True, anchor="start", fill=col)
    p.text(26 + (3 + len(word)) * 11.2, y, rest, 19, mono=True, anchor="start", fill="#86efac")
p.line("M232 145H262")
p.rect(272, 28, 194, 158, ("#1e293b", "#0f172a"), 12, 2)
p.rect(284, 40, 170, 134, ("#ffffff", "#ffffff"), 4, 1)
p.text(296, 78, "Hello", 28, True, mono=True, anchor="start")
p.text(296, 116, "4", 28, True, mono=True, anchor="start")
p.rect(262, 212, 214, 104, ("#334155", "#0f172a"), 10, 3)
for r in range(4):
    for k in range(10):
        p.rect(272 + k * 19.6, 222 + r * 21.5, 15, 16, ("#cbd5e1", "#cbd5e1"), 3, 1)
p.line("M369 210V190", arrow=False)
c.add(1, "section-1-meet-basic.svg", p)

# 2 Talk to the Computer: the game from the project, and the secret number in a box
p = Pic("A TV screen that shows I chose 1 to 10, Too low, Too high, Yes! and the question Guess 3? with the answer 7, beside a box labelled n that holds 7 and a dice")
p.rect(14, 40, 262, 236, ("#1e293b", "#0f172a"), 12, 2)
p.rect(26, 52, 238, 212, ("#ffffff", "#ffffff"), 4, 1)
for k, (s, col) in enumerate((("I chose 1 to 10.", "#1e293b"), ("Too low", "#b91c1c"), ("Too high", "#b91c1c"), ("Yes!", "#15803d"), ("Guess 3? 7", "#6d28d9"))):
    p.text(38, 88 + k * 38, s, 22, True, mono=True, anchor="start", fill=col)
p.rect(322, 62, 130, 104, BLUE, 10, 4)
p.rect(362, 42, 50, 38, ("#ffffff", "#1d4ed8"), 8, 3)
p.text(387, 69, "n", 24, True, mono=True, fill="#1d4ed8")
p.text(387, 140, "7", 50, True, mono=True)
p.rect(338, 206, 98, 98, ("#ffffff", "#475569"), 16, 4)
for x, y in ((362, 230), (412, 230), (387, 255), (362, 280), (412, 280)):
    p.circle(x, y, 8, ("#b45309", "#b45309"), 1)
c.add(2, "section-2-talk-to-the-computer.svg", p)

# 3 Repeat, Colour and Sound: the title screen from the project, a loop and notes
p = Pic("A TV with a blue edge and a black screen full of stars, with STAR RESCUE in yellow and GET READY in light blue. Under it, the lines FOR and NEXT with an arrow back, and piano keys with a note")
p.rect(70, 14, 340, 190, ("#1e293b", "#0f172a"), 12, 2)
p.rect(80, 24, 320, 170, ("#0000cd", "#0000cd"), 4, 1)
p.rect(98, 40, 284, 138, ("#000000", "#000000"), 1, 1)
for x, y in ((112, 54), (150, 66), (204, 52), (262, 62), (318, 50), (364, 70), (120, 116), (164, 132), (330, 128), (368, 112), (110, 164), (168, 158), (236, 166), (310, 160), (356, 168)):
    p.circle(x, y, 1.8, ("#ffffff", "#ffffff"), 1)
p.text(240, 100, "STAR RESCUE", 32, True, mono=True, fill="#ffff00")
p.text(240, 144, "GET READY", 22, True, mono=True, fill="#00ffff")
p.rect(50, 222, 200, 94, ("#0b1220", "#334155"), 8, 2)
for y, n, word, rest in ((250, "10", "FOR", " c=0 TO 10"), (278, "20", "BEEP", " 0.1,c"), (306, "30", "NEXT", " c")):
    p.text(62, y, n, 18, mono=True, anchor="start", fill="#93c5fd")
    p.text(62 + 3 * 10.6, y, word, 18, mono=True, anchor="start", fill="#f0abfc")
    p.text(62 + (3 + len(word)) * 10.6, y, rest, 18, mono=True, anchor="start", fill="#f1f5f9")
p.line("M48 300H26V244H44", stroke="#6d28d9")
for k in range(6):
    p.rect(290 + k * 26, 226, 26, 90, ("#ffffff", "#1e293b"), 3, 2)
for k in (1, 2, 4, 5):
    p.rect(290 + k * 26 - 8, 226, 16, 54, ("#0f172a", "#0f172a"), 2, 1)
c.add(3, "section-3-repeat-colour-and-sound.svg", p)

# 4 Draw Your Ship: the ship on squared paper, one row as DATA, and the four pictures on a black screen
from make_basic_section4 import METEOR, ALIEN, ASTRONAUT, SHIP   # the same numbers as in the game
p = Pic("The Star Rescue ship on a grid of 16 x 16 pixels, with the line DATA 1,1,3,3 under it, and a black TV screen with a red meteor, a green alien, a yellow astronaut and a white ship")


def pixels(rows, x, y, cell, col):
    """A big picture from its 32 numbers: two squares on top, two below."""
    p.parts.append(f'<path fill="{col}" d="' + "".join(f"M{x + (q % 2 * 8 + k) * cell:g} {y + (q // 2 * 8 + r) * cell:g}h{cell:g}v{cell:g}h-{cell:g}z"
                                                       for q in range(4) for r in range(8) for k in range(8) if rows[q * 8 + r] >> (7 - k) & 1) + '"/>')


p.rect(18, 26, 224, 224, ("#ffffff", "#94a3b8"), 1, 2)
pixels(SHIP, 18, 26, 14, "#1d4ed8")
p.parts.append('<path d="' + "".join(f"M{18 + k * 14} 26v224M18 {26 + k * 14}h224" for k in range(1, 16)) + '" stroke="#94a3b8" stroke-width="1" fill="none"/>')
p.parts.append('<path d="M130 26v224M18 138h224" stroke="#6d28d9" stroke-width="3" fill="none"/>')
p.rect(28, 270, 204, 44, ("#0b1220", "#334155"), 8, 2)
p.text(44, 299, "DATA", 20, True, mono=True, anchor="start", fill="#f0abfc")
p.text(104, 299, "1,1,3,3", 20, True, mono=True, anchor="start", fill="#f1f5f9")
p.line("M252 138H278")
p.rect(290, 40, 176, 196, ("#1e293b", "#0f172a"), 12, 2)
p.rect(300, 50, 156, 176, ("#000000", "#000000"), 4, 1)
for rows, x, y, col in ((METEOR, 316, 64, "#ff0000"), (ALIEN, 392, 64, "#00ff00"), (ASTRONAUT, 316, 142, "#ffff00"), (SHIP, 392, 142, "#ffffff")):
    pixels(rows, x, y, 3, col)
p.text(378, 274, "4 pictures", 22, True, fill="#15803d")
c.add(4, "section-4-draw-your-ship.svg", p)

# 5 Move and Fire: the three keys, and the ship with its laser
from make_basic_section4 import SMALL
p = Pic("The keys o, p and space, with arrows for left, right and up, and a black TV screen where a white ship moves left and right and fires a laser")
for x, k, d in ((24, "o", "M88 60H30"), (130, "p", "M136 60H194")):
    p.line(d)
    p.rect(x, 82, 80, 74, ("#e2e8f0", "#1e293b"), 10, 4)
    p.text(x + 40, 132, k, 40, True, mono=True)
p.rect(24, 212, 186, 58, ("#e2e8f0", "#1e293b"), 10, 4)
p.text(117, 249, "space", 26, True, mono=True)
p.text(117, 304, "Fire!", 24, True, fill="#b91c1c")
p.line("M222 170H250")
p.rect(262, 24, 204, 292, ("#1e293b", "#0f172a"), 12, 2)
p.rect(272, 34, 184, 272, ("#000000", "#000000"), 4, 1)
p.parts.append('<path fill="#ffffff" d="' + "".join(f"M{340 + c * 6} {242 + r * 6}h6v6h-6z" for r in range(8) for c in range(8) if SMALL[r] >> (7 - c) & 1) + '"/>')
p.path("M364 120V160", "#22d3ee", sw=6)
for d in ("M364 106V56M354 68L364 56L374 68", "M328 268H288M300 258L288 268L300 278", "M400 268H440M428 258L440 268L428 278"):
    p.path(d, "#94a3b8")
c.add(5, "section-5-move-and-fire.svg", p)

# 6 Things That Fall: an array as a row of boxes, and the falling things above the ship
p = Pic("The line DIM y(6) with an arrow to six boxes in a row that hold 3, 9, 1, 6, 2 and 8, and a black TV screen with two red meteors, a green alien and two yellow astronauts falling towards a white ship")
p.rect(18, 40, 190, 50, ("#0b1220", "#334155"), 8, 2)
p.text(36, 73, "DIM", 24, True, mono=True, anchor="start", fill="#f0abfc")
p.text(90, 73, "y(6)", 24, True, mono=True, anchor="start", fill="#f1f5f9")
p.line("M113 96V130")
for k, v in enumerate("391628"):
    p.rect(18 + k % 3 * 64, 140 + k // 3 * 88, 64, 54, BLUE, 4, 3)
    p.text(50 + k % 3 * 64, 176 + k // 3 * 88, v, 28, True, mono=True)
    p.text(50 + k % 3 * 64, 214 + k // 3 * 88, f"y({k + 1})", 18, True, mono=True, fill="#1d4ed8")
p.line("M222 184H250")
p.rect(262, 24, 204, 292, ("#1e293b", "#0f172a"), 12, 2)
p.rect(272, 34, 184, 272, ("#000000", "#000000"), 4, 1)
for rows, x, y, col in ((METEOR, 286, 46, "#ff0000"), (ALIEN, 390, 72, "#00ff00"), (ASTRONAUT, 336, 118, "#ffff00"), (METEOR, 398, 162, "#ff0000"), (ASTRONAUT, 284, 184, "#ffff00"), (SHIP, 340, 252, "#ffffff")):
    pixels(rows, x, y, 3, col)
c.add(6, "section-6-things-that-fall.svg", p)

# 7 Hit or Catch: a hit, a catch and a crash on the screen, and the three counters
p = Pic("A black TV screen where a laser hits a red meteor and a yellow astronaut lands on a white ship. Beside it, three boxes: HITS 7 with a meteor, SAVED 2 with an astronaut and LIVES 3 with a ship")
p.rect(18, 24, 224, 292, ("#1e293b", "#0f172a"), 12, 2)
p.rect(28, 34, 204, 272, ("#000000", "#000000"), 4, 1)
pixels(METEOR, 46, 70, 3.6, "#ff0000")
p.path("M66 134V166M78 134V166", "#22d3ee", sw=5)
for d in ("M36 62L44 72M110 62L102 72", "M36 136L46 126M112 136L102 126"):
    p.path(d, "#fde047", sw=4)
pixels(ASTRONAUT, 150, 190, 3.6, "#ffff00")
pixels(SHIP, 150, 246, 3.6, "#ffffff")
for k, (word, n, rows, col, edge) in enumerate((("HITS", "7", METEOR, "#ff0000", RED), ("SAVED", "2", ASTRONAUT, "#ffff00", GREEN), ("LIVES", "3", SHIP, "#ffffff", BLUE))):
    y = 28 + k * 98
    p.rect(264, y, 202, 86, edge, 10, 3)
    p.rect(276, y + 14, 58, 58, ("#000000", "#000000"), 6, 1)
    pixels(rows, 281, y + 19, 3, col)
    p.text(388, y + 35, word, 20, True)
    p.text(388, y + 70, n, 32, True, mono=True)
c.add(7, "section-7-hit-or-catch.svg", p)

# 8 Score, Sound and Power-ups: the score, an explosion, the double laser and the shield
from make_basic_section4 import GAME
p = Pic("A black TV screen with SCORE 320, a yellow explosion and a light blue ship that fires two lasers. Beside it, the lines GO SUB 1600 and RETURN with an arrow between them, and three notes that go up")
p.rect(18, 24, 224, 292, ("#1e293b", "#0f172a"), 12, 2)
p.rect(28, 34, 204, 272, ("#000000", "#000000"), 4, 1)
p.text(38, 60, "SCORE 320", 20, True, mono=True, anchor="start", fill="#ffffff")
pixels(GAME[128:144] + GAME[136:144] + GAME[128:136], 100, 78, 4, "#ffff00")
p.path("M108 162V212M124 162V212M140 162V212M156 162V212", "#22d3ee", sw=5)
pixels(SHIP, 100, 232, 4, "#00ffff")
for y, word, rest in ((52, "GO SUB", " 1600"), (160, "RETURN", "")):
    p.rect(270, y - 28, 196, 46, ("#0b1220", "#334155"), 8, 2)
    p.text(286, y + 2, word, 23, True, mono=True, anchor="start", fill="#f0abfc")
    p.text(382, y + 2, rest.strip(), 23, True, mono=True, anchor="start", fill="#f1f5f9")
p.line("M368 76V126")
for k in range(3):
    p.rect(286 + k * 60, 278 - k * 32, 48, 30, PURPLE, 6, 3)
c.add(8, "section-8-score-sound-and-power-ups.svg", p)

# 9 Waves and the Boss: the boss, a falling meteor, two lasers and the ship, beside three waves and the best score
from make_basic_section9 import BOSS_ROWS
p = Pic("A black TV screen with a big pink boss ship that drops a red meteor while a white ship fires at it. Beside it, three steps that go up with the words WAVE 1, WAVE 2 and BOSS, and a box with BEST 2450")
p.rect(18, 24, 224, 292, ("#1e293b", "#0f172a"), 12, 2)
p.rect(28, 34, 204, 272, ("#000000", "#000000"), 4, 1)
p.text(130, 60, "BOSS 4", 20, True, mono=True, fill="#fde047")
p.parts.append('<path fill="#ff00ff" d="' + "".join(f"M{66 + c * 4} {76 + r * 4}h4v4h-4z" for r in range(16) for c in range(32) if BOSS_ROWS[(r >> 3) * 32 + (c >> 3) * 8 + (r & 7)] >> (7 - (c & 7)) & 1) + '"/>')
pixels(METEOR, 52, 168, 3.4, "#ff0000")
p.path("M128 154V178M146 154V178", "#22d3ee", sw=5)
pixels(SHIP, 108, 240, 3.6, "#ffffff")
for k, (word, col) in enumerate((("WAVE 1", GREEN), ("WAVE 2", BLUE), ("BOSS", PURPLE))):
    p.rect(262 + k * 34, 196 - k * 66, 204 - k * 34, 56, col, 8, 3)
    p.text(364 + k * 17, 233 - k * 66, word, 24, True, mono=True)
p.rect(262, 264, 204, 50, ("#fef3c7", "#b45309"), 8, 3)
p.text(364, 297, "BEST 2450", 24, True, mono=True)
c.add(9, "section-9-waves-and-the-boss.svg", p)

c.patch()
