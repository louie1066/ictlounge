#!/usr/bin/env python3
"""Section pictures for PHP Basic (images/php-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs. Add one for each new section."""
from section_pics_lib import *

c = Course("php-course")

# 1 Meet PHP
p = Pic("A server holds a file with PHP code. It sends a finished page to a browser, which shows Hello!")
p.rect(20, 70, 200, 170, BLUE, 10); p.text(120, 54, "server", 22, True)
p.code(34, 92, 172, ["<?php", 'echo "Hello!";'], 18)
for k in range(3):
    p.circle(48 + k * 24, 212, 6, GREEN, 2)
p.line("M226 155H268")
p.text(370, 54, "browser", 22, True); top = p.window(274, 70, 190, 170); p.text(369, top + 86, "Hello!", 34, True)
p.text(240, 296, "PHP builds the page", 24, True, fill=LINE)
c.add(1, "section-1-meet-php.svg", p)

# 2 Variables and Text
p = Pic("A box with the label $game holds the words Lava Maze. An arrow goes to a game card with the heading Lava Maze and the price 24.99.")
p.rect(20, 110, 180, 110, AMBER, 10); p.rect(56, 82, 108, 40, WHITE, 6); p.text(110, 109, "$game", 22, True, True); p.text(110, 178, "Lava Maze", 26, True)
p.line("M208 165H258")
p.rect(268, 54, 192, 200, BLUE, 12); p.rect(286, 72, 156, 76, PURPLE, 8)
p.path("M306 136V96H336V118H366V88H396V124H424", LINE, sw=5)
p.text(364, 186, "Lava Maze", 24, True); p.text(364, 222, "24.99", 24)
p.text(240, 306, "One value, used on the page", 24, True, fill=LINE)
c.add(2, "section-2-variables-and-text.svg", p)

# 3 Numbers
p = Pic("A sum, 24.9 times 3, goes into a shop receipt. The receipt shows a total of $74.70.")
p.rect(20, 66, 190, 62, AMBER, 10); p.text(115, 106, "24.9 * 3", 28, True, True)
p.rect(20, 172, 190, 62, PURPLE, 10); p.text(115, 211, "number_format", 21, True, True)
p.line("M115 134V164"); p.line("M216 203H262")
p.path("M272 40H460V250L441 236L422 250L403 236L384 250L366 236L347 250L328 236L309 250L290 236L272 250Z", LINE, "#ffffff", 4)
p.text(366, 84, "Receipt", 26, True); p.path("M292 104H440M292 128H400", LINE, sw=4)
p.text(366, 194, "$74.70", 38, True)
p.text(240, 306, "Do the sum, then show the price", 24, True, fill=LINE)
c.add(3, "section-3-numbers.svg", p)

# 4 Decisions
p = Pic("A question, total 50 or more, splits into two paths. True leads to a price tag with 10% off. False leads to a tag with full price.")
p.diamond(240, 88, 150, 62, AMBER); p.text(240, 97, "$total >= 50", 24, True, True)
p.line("M90 88H74V168"); p.line("M390 88H406V168"); p.text(40, 134, "true", 22, True, fill=GREEN[1]); p.text(444, 134, "false", 22, True, fill=RED[1])
p.rect(20, 176, 206, 82, GREEN, 12); p.text(123, 228, "10% off", 32, True)
p.rect(254, 176, 206, 82, GREY, 12); p.text(357, 227, "Full price", 30, True)
p.text(240, 306, "The page chooses what to show", 24, True, fill=LINE)
c.add(4, "section-4-decisions.svg", p)

# 5 Loops
p = Pic("A for loop with one echo line has an arrow going round it. It makes a list with four rows: Level 1, Level 2, Level 3 and Level 4.")
p.code(16, 92, 226, ["for (...) {", "  echo $row;", "}"], 21)
p.path("M60 84C60 34 198 34 198 72", PURPLE[1], sw=5); p.line("M198 70V82")
p.line("M250 146H282")
for k in range(4):
    p.rect(292, 40 + k * 56, 172, 46, BLUE if k % 2 else GREEN, 8); p.text(378, 72 + k * 56, f"Level {k + 1}", 24, True)
p.text(240, 312, "Write it once, repeat it", 24, True, fill=LINE)
c.add(5, "section-5-loops.svg", p)

# 6 Arrays
p = Pic("One array with the name $games is a shelf with three game boxes: Maze, Race and Golf. Under the boxes are the numbers 0, 1 and 2.")
p.rect(16, 40, 126, 42, WHITE, 6); p.text(79, 69, "$games", 24, True, True)
for k, (name, col) in enumerate((("Maze", AMBER), ("Race", BLUE), ("Golf", GREEN))):
    p.rect(34 + k * 142, 98, 128, 120, col, 8); p.text(98 + k * 142, 169, name, 30, True)
    p.text(98 + k * 142, 268, str(k), 30, True, True, fill=PURPLE[1])
p.path("M16 226H464", LINE, sw=10)
p.text(240, 314, "Many values in one place", 24, True, fill=LINE)
c.add(6, "section-6-arrays.svg", p)

# 7 Functions
p = Pic("A function called half is a machine. The number 20 goes in on the left, and the number 10 comes out on the right.")
p.circle(66, 156, 42, AMBER); p.text(66, 169, "20", 36, True)
p.line("M114 156H146")
p.rect(154, 62, 172, 180, PURPLE, 14); p.text(240, 104, "half()", 32, True, True)
p.rect(174, 126, 132, 86, WHITE, 8); p.text(240, 180, "$p / 2", 28, True, True)
p.line("M332 156H364")
p.circle(414, 156, 42, GREEN); p.text(414, 169, "10", 36, True)
p.text(240, 306, "Your own command", 24, True, fill=LINE)
c.add(7, "section-7-functions.svg", p)

# 8 Forms
p = Pic("A form has one box with the word Maze and a Send button. An arrow takes the word to a page that answers: Yes, we have Maze!")
p.rect(20, 50, 190, 190, BLUE, 12); p.text(115, 88, "Game?", 26, True)
p.rect(36, 106, 158, 46, WHITE, 6); p.text(115, 138, "Maze", 26)
p.rect(56, 172, 118, 48, AMBER, 10); p.text(115, 204, "Send", 26, True)
p.line("M218 145H262")
top = p.window(270, 50, 192, 190); p.text(366, top + 62, "Yes, we", 28, True); p.text(366, top + 98, "have Maze!", 28, True)
p.text(240, 306, "Ask, check and answer", 24, True, fill=LINE)
c.add(8, "section-8-forms.svg", p)

# 9 Final project
p = Pic("An order form with the game Lava Maze, the number 2 and an Order button. An arrow goes to a receipt with a total of $44.50.")
p.rect(20, 40, 206, 218, BLUE, 12)
p.rect(36, 58, 174, 46, WHITE, 6); p.text(123, 90, "Lava Maze", 26)
p.rect(36, 118, 174, 46, WHITE, 6); p.text(123, 150, "2", 26)
p.rect(56, 186, 134, 50, AMBER, 10); p.text(123, 220, "Order", 28, True)
p.line("M234 149H270")
p.path("M282 40H462V262L444 248L426 262L408 248L390 262L372 248L354 262L336 248L318 262L300 248L282 262Z", LINE, "#ffffff", 4)
p.text(372, 84, "Receipt", 28, True); p.path("M302 108H442M302 134H402", LINE, sw=4)
p.text(372, 202, "$44.50", 38, True)
p.text(240, 310, "Your own order page", 24, True, fill=LINE)
c.add(9, "section-9-final-project.svg", p)

if __name__ == "__main__":
    c.patch()
