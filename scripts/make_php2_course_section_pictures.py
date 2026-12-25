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

c.patch()
