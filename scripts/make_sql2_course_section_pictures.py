#!/usr/bin/env python3
"""Section pictures for SQL Intermediate (images/sql-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
One picture is added with each new section."""
from section_pics_lib import *

c = Course("sql-course-2")

# 1 Grouping
p = Pic("Six games in three colours are sorted into three groups. A result table shows one row for each group: Puzzle 1, Racing 3 and Sport 2")
cols = {"R": BLUE, "S": GREEN, "P": AMBER}
for k, g in enumerate("RSRPSR"):
    p.rect(20, 24 + k * 38, 60, 30, cols[g])
p.line("M92 136H124")
y = 24
for g, n in (("P", 1), ("R", 3), ("S", 2)):
    h = 10 + n * 30
    p.rect(136, y, 88, h, WHITE)
    for k in range(n):
        p.rect(150, y + 8 + k * 30, 60, 24, cols[g])
    y += h + 8
p.line("M236 136H268")
for r, (a, b, g) in enumerate((("genre", "games", None), ("Puzzle", "1", "P"), ("Racing", "3", "R"), ("Sport", "2", "S"))):
    for k, v in enumerate((a, b)):
        p.rect(280 + k * 96, 56 + r * 40, 96, 40, cols[g] if g and k == 0 else GREY if r == 0 else WHITE, 0, 2)
        p.text(328 + k * 96, 83 + r * 40, v, 19, bold=(r == 0))
p.rect(14, 276, 452, 46, BLUE); p.text(240, 308, "GROUP BY: one row for each group", 21, True)
c.add(1, "section-1-grouping.svg", p)

c.patch()
