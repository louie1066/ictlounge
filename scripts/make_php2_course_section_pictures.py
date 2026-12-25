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

c.patch()
