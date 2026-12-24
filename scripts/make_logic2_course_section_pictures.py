#!/usr/bin/env python3
"""Section pictures for Logic Gates Advanced (images/logic-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *
from make_logic_diagrams import circuit, gate, lamp, OUT as BASIC
from make_logic2_diagrams import stripes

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

# 2 Pairs: a NAND gate joined to an XOR gate, with the matching socks of the project below
p = Pic("A NAND gate joined to an XOR gate, with the inputs A, B and C and a lamp. Below, two striped socks match, and Glitch the gremlin has a plain sock with no partner")
p.rect(14, 12, 452, 176, PURPLE, 12)
for s in circuit("(A NAND B) XOR C", 34, 46, 1.6, row=46, gap=36, sw=4, size=30, out="")[0]:
    p.raw(s)
p.raw(f'<path d="M370 {46 + 46 * 1.25:.0f}H416V96" fill="none" stroke="{INK}" stroke-width="4"/>')
for s in lamp(416, 80, 1, 18):
    p.raw(s)
p.rect(14, 202, 214, 126, GREEN, 12)
p.raw(stripes(44, 226, 1, 1.05) + stripes(118, 226, 1, 1.05))
p.text(200, 276, "=", 34, True, fill=GREEN[1])
p.rect(242, 202, 224, 126, AMBER, 12)
p.raw(stripes(264, 226, 0, 1.05) + f'<g transform="translate(340 210) scale(1.18)">{art[art.index("</title>") + 8:art.rindex("</svg>")]}</g>')
c.add(2, "section-2-pairs.svg", p)

c.patch()
