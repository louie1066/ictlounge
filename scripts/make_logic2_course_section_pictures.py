#!/usr/bin/env python3
"""Section pictures for Logic Gates Advanced (images/logic-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *
from make_logic_diagrams import circuit, gate, lamp, OUT as BASIC
from make_logic2_diagrams import cookie, monster, numbered, safe_key, stripes, thief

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

# 3 Threes, the Exam Skills: a circuit with three gates, with the two-key safe of the project below
p = Pic("A circuit with three gates: XOR and NOT join to an AND gate, with the inputs A, B and S and a lamp. Below, Glitch the gremlin wears a mask and holds a key next to a safe with two keys")
p.rect(14, 12, 452, 176, PURPLE, 12)
for s in circuit("(A XOR B) AND (NOT S)", 34, 46, 1.5, row=48, gap=36, sw=4, size=30, out="")[0]:
    p.raw(s)
p.raw(f'<path d="M352 {46 + 48 * 1.25:.0f}H416V96" fill="none" stroke="{INK}" stroke-width="4"/>')
for s in lamp(416, 80, 1, 18):
    p.raw(s)
p.rect(14, 202, 452, 126, AMBER, 12)
p.raw(thief(40, 206, 1.35))
p.rect(236, 212, 200, 104, GREY, 8, sw=4)
p.text(292, 240, "A", 21, True)
p.text(376, 240, "B", 21, True)
p.raw(safe_key(292, 262, 90, .85) + safe_key(376, 262, 0, .85))
c.add(3, "section-3-threes.svg", p)

# 4 Bigger Circuits: the half adder, with the cookie shop of the project below
p = Pic("A circuit with two gates and two lamps: AND goes to lamp C and XOR goes to lamp S. Below, two monsters bring cookies to a red till, and Glitch the gremlin sits on it")
p.rect(14, 12, 452, 176, PURPLE, 12)
half = ["A AND B", "A XOR B"]
for s in numbered(half, 60, -4, 1.04, [(e, 1) for e in half], numbers=False, size=30, outs=("C", "S"))[0]:
    p.raw(s)
p.text(372, 86, "1 + 1", 34, True)
p.text(372, 136, "= 10", 34, True)
p.rect(14, 202, 452, 126, AMBER, 12)
for x, col in ((66, "#38bdf8"), (156, "#f472b6")):
    p.raw(monster(x, 318, col, 1.45) + cookie(x + 30, 304, 1.3))
p.raw(f'<rect x="222" y="244" width="150" height="74" rx="10" fill="#dc2626" stroke="{INK}" stroke-width="4"/>')
for x, v in ((242, "1"), (304, "0")):
    p.raw(f'<rect x="{x}" y="254" width="48" height="54" rx="6" fill="{"#fde047" if v == "1" else "#0f172a"}" stroke="{INK}" stroke-width="3"/>')
    p.text(x + 24, 294, v, 36, True, fill=INK if v == "1" else "#ffffff")
p.raw(f'<g transform="translate(376 226) scale(.98)">{art[art.index("</title>") + 8:art.rindex("</svg>")]}</g>')
c.add(4, "section-4-bigger-circuits.svg", p)

# 5 Exam Practice: an exam paper with a circuit and ticks, the certificate, and Glitch with his own mark
p = Pic("An exam paper with a circuit of two gates, a truth table and a tick. Beside it, a certificate with a gold star, and Glitch the gremlin holds a paper with the mark 3 of 4")
p.rect(14, 12, 270, 316, WHITE, 8, sw=4)
p.text(34, 46, "Question 1", 23, True, anchor="start", fill=PURPLE[1])
p.text(264, 46, "4 marks", 19, True, anchor="end", fill=LINE)
for s in circuit("NOT (A XOR B)", 38, 88, 1.02, row=48, gap=16, sw=3.5, size=24)[0]:
    p.raw(s)
for r, row in enumerate((("A", "B", "X"), "001", "010", "100", "111")):
    for k, v in enumerate(row):
        p.rect(34 + k * 44, 188 + r * 25, 44, 25, GREY if not r else BLUE if k == 2 else WHITE, 0, sw=2)
        p.text(56 + k * 44, 207 + r * 25, v, 18, not r or k == 2)
p.path("M200 254l20 24l44 -62", stroke=GREEN[1], sw=11)
p.rect(300, 12, 166, 142, AMBER, 8, sw=4)
p.rect(309, 21, 148, 124, WHITE, 4, sw=2)
p.text(383, 50, "Certificate", 23, True, fill=PURPLE[1])
p.path("M334 64H432M346 76H420", stroke=LINE, sw=3)
p.poly([(383 + (24 if k % 2 == 0 else 11) * math.sin(math.pi * k / 5), 111 - (24 if k % 2 == 0 else 11) * math.cos(math.pi * k / 5)) for k in range(10)], ("#facc15", "#a16207"))
p.rect(300, 168, 166, 160, PURPLE, 8, sw=4)
p.raw(f'<g transform="translate(308 182) scale(1.3)">{art[art.index("</title>") + 8:art.rindex("</svg>")]}</g>')
p.raw(f'<g transform="rotate(8 430 200)"><rect x="400" y="176" width="56" height="66" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="3"/><text x="428" y="217" font-size="25" font-weight="700" text-anchor="middle" fill="{RED[1]}">3/4</text></g>')
c.add(5, "section-5-exam-practice.svg", p)

c.patch()
