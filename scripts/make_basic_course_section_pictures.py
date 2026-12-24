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

c.patch()
