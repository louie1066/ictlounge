#!/usr/bin/env python3
"""Section pictures for PHP and SQL (images/php-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs. Add one for each new section."""
from section_pics_lib import *

c = Course("php-course-2")


def drum(p, x, y, w, h, col, e=14):
    r = w / 2
    p.path(f"M{x} {y + e}V{y + h - e}A{r} {e} 0 0 0 {x + w} {y + h - e}V{y + e}", col[1], col[0], 3)
    p.raw(f'<ellipse cx="{x + r}" cy="{y + e}" rx="{r}" ry="{e}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>')


# 1 PHP Meets the Database
p = Pic("A database file, shop.db, is joined to a box with the word PHP. An arrow goes from PHP to a browser page that shows Space Racer.")
drum(p, 16, 74, 130, 160, GREEN); p.text(81, 160, "shop.db", 24, True, True); p.text(81, 192, "40 games", 20)
p.line("M154 134H194"); p.line("M194 176H154")
p.rect(202, 104, 90, 100, PURPLE, 12); p.text(247, 164, "PHP", 30, True)
p.line("M298 155H324")
top = p.window(332, 74, 134, 160); p.text(399, top + 66, "Space", 28, True); p.text(399, top + 100, "Racer", 28, True)
p.text(240, 304, "From the database to the page", 24, True, fill=LINE)
c.add(1, "section-1-php-meets-the-database.svg", p)

# 2 Rows on a Page
p = Pic("A page with a table of four games and their prices. An arrow goes from the row Frost Dash to a second page that shows only Frost Dash.")
top = p.window(14, 22, 276, 240)
p.rect(26, top + 12, 252, 40, BLUE, 4, 2); p.text(38, top + 39, "Game", 20, True, anchor="start"); p.text(266, top + 39, "Price", 20, True, anchor="end")
for k, (name, price) in enumerate((("Drum Planet", "$29.99"), ("Frost Dash", "$12.99"), ("Lava Maze", "$24.99"), ("Neon Dash", "$29.99"))):
    y = top + 52 + k * 40
    p.rect(26, y, 252, 40, AMBER if k == 1 else WHITE, 4, 2); p.text(38, y + 27, name, 20, k == 1, anchor="start"); p.text(266, y + 27, price, 20, anchor="end")
p.line("M282 156H322")
top = p.window(330, 74, 138, 164); p.text(399, top + 50, "Frost", 26, True); p.text(399, top + 80, "Dash", 26, True); p.text(399, top + 118, "$12.99", 22)
p.text(240, 304, "Many rows, and one page each", 24, True, fill=LINE)
c.add(2, "section-2-rows-on-a-page.svg", p)

# 3 Safe Searching
p = Pic("A search box with the word dash. The word goes through a shield with a question mark, and then to a database. It gives 6 games.")
top = p.window(14, 40, 170, 196); p.rect(28, top + 18, 142, 42, WHITE, 6); p.text(42, top + 47, "dash", 24, anchor="start"); p.rect(28, top + 76, 142, 42, BLUE, 6); p.text(99, top + 105, "Search", 22, True)
p.line("M190 138H212")
p.path("M264 74L310 92V144Q310 184 264 206Q218 184 218 144V92Z", GREEN[1], GREEN[0], 4); p.text(264, 158, "?", 50, True, fill=GREEN[1])
p.line("M316 138H338")
drum(p, 346, 64, 120, 150, PURPLE); p.text(406, 148, "6 games", 24, True)
p.text(240, 304, "Any word is safe in a search", 24, True, fill=LINE)
c.add(3, "section-3-safe-searching.svg", p)

# 4 Add, Change, Delete
p = Pic("A table of games in the middle. Three buttons beside it say Add, Change and Delete, with a plus sign, an equals sign and a cross.")
for k, (col, sign, words) in enumerate(((GREEN, "+", "Add"), (AMBER, "=", "Change"), (RED, "x", "Delete"))):
    y = 32 + k * 80
    p.rect(14, y, 172, 62, col, 10); p.text(42, y + 43, sign, 36, True, True, fill=col[1]); p.text(68, y + 40, words, 25, True, anchor="start"); p.line(f"M192 {y + 31}H226")
p.rect(236, 32, 230, 44, PURPLE, 4); p.text(351, 62, "games", 24, True, True)
for k, name in enumerate(("Star Farm", "Frost Dash", "Lava Maze", "Moon Quest")):
    y = 76 + k * 44.5
    p.rect(236, y, 230, 44.5, (GREEN, AMBER, WHITE, RED)[k], 4, 2); p.text(250, y + 30, name, 22, k != 2, anchor="start")
p.text(240, 304, "Your page changes the data", 24, True, fill=LINE)
c.add(4, "section-4-add-change-delete.svg", p)

# 5 Staff Login
p = Pic("A login form with a name and dots for the password. An arrow goes to a door with a padlock and the words Staff room.")
top = p.window(14, 30, 200, 236); p.text(28, top + 30, "Name", 20, True, anchor="start"); p.rect(28, top + 40, 172, 38, WHITE, 4); p.text(40, top + 67, "ana", 22, anchor="start")
p.text(28, top + 106, "Password", 20, True, anchor="start"); p.rect(28, top + 116, 172, 38, WHITE, 4)
for k in range(8):
    p.circle(44 + k * 18, top + 135, 5, (INK, INK), 1)
p.line("M222 150H262")
p.rect(272, 30, 194, 236, AMBER, 8); p.text(369, 78, "Staff room", 26, True)
p.path("M342 150V130A27 27 0 0 1 396 130V150", GREEN[1], "none", 9); p.rect(326, 150, 86, 70, GREEN, 10); p.circle(369, 180, 8, (GREEN[1], GREEN[1]), 1); p.path("M369 182V202", GREEN[1], "none", 6)
p.text(240, 304, "Only the staff can come in", 24, True, fill=LINE)
c.add(5, "section-5-staff-login.svg", p)

# 6 Final Project: Hotel Message Board
p = Pic("A browser page called Hotel board with three messages: Food, Pool and Trips. One message has a red Delete button beside it.")
top = p.window(60, 16, 360, 254); p.text(240, top + 34, "Hotel board", 26, True)
for k, (col, topic, words) in enumerate(((AMBER, "Food", "Try the soup!"), (BLUE, "Pool", "It is warm."), (GREEN, "Trips", "We saw fish!"))):
    y = top + 50 + k * 54
    p.rect(76, y, 328, 46, col, 8); p.text(92, y + 31, topic, 21, True, anchor="start"); p.text(160, y + 31, words, 20, anchor="start")
p.rect(316, top + 109, 80, 36, RED, 6); p.text(356, top + 134, "Delete", 19, True)
p.text(240, 304, "Your own site, with a login", 24, True, fill=LINE)
c.add(6, "section-6-final-project.svg", p)

c.patch()
