#!/usr/bin/env python3
"""Section pictures for SQL Advanced (images/sql-course-3/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
One picture is added with each new section."""
from section_pics_lib import *

c = Course("sql-course-3")

# 1 Queries in Steps
p = Pic("Two named steps, totals and big, lead down to a main query. Beside them, a calendar shows November with 1 order, December with 0 and January with 3")
for k, (name, col) in enumerate((("totals", AMBER), ("big", PURPLE), ("SELECT", GREEN))):
    y = 22 + k * 82
    p.rect(20, y, 190, 54, col); p.text(115, y + 35, name, 22, True)
    if k < 2:
        p.line(f"M115 {y + 60}V{y + 74}")
for r, (a, b) in enumerate((("month", "orders"), ("Nov", "1"), ("Dec", "0"), ("Jan", "3"))):
    for k, v in enumerate((a, b)):
        p.rect(266 + k * 95, 40 + r * 46, 95, 46, GREY if r == 0 else AMBER if r == 2 else WHITE, 0, 2)
        p.text(313 + k * 95, 70 + r * 46, v, 20, bold=(r in (0, 2)))
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "WITH: one step at a time", 21, True)
c.add(1, "section-1-steps.svg", p)

c.patch()
