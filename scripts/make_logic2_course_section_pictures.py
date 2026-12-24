#!/usr/bin/env python3
"""Section pictures for Logic Gates Advanced (images/logic-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *
from make_logic_diagrams import gate, OUT as BASIC

c = Course("logic-course-2")

# 1 Six Gates, One at a Time: the six symbols, with Glitch looking over the top
p = Pic("Glitch the gremlin looks over a board with the symbols of the six gates: AND, OR, NOT, NAND, NOR and XOR")
art = (BASIC / "glitch-loose.svg").read_text(encoding="utf-8")
p.raw(f'<g transform="translate(190 4) scale(1.05)">{art[art.index("</title>") + 8:art.rindex("</svg>")]}</g>')
for k, kind in enumerate(("AND", "OR", "NOT", "NAND", "NOR", "XOR")):
    x, y, col = 14 + k % 3 * 154, 98 + k // 3 * 122, (BLUE, GREEN, AMBER, BLUE, GREEN, PURPLE)[k]
    p.rect(x, y, 144, 112, col, 10)
    for s in gate(kind, x + 14, y + 44, 1.5, name=False, sw=3.2)[0]:
        p.raw(s)
    p.text(x + 72, y + 102, kind, 21, True, fill=col[1])
c.add(1, "section-1-six-gates.svg", p)

c.patch()
