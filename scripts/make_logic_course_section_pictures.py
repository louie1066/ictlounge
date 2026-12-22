#!/usr/bin/env python3
"""Section pictures for Logic Gates Basic (images/logic-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *
from make_logic_diagrams import gate, lamp, wire, ON, OFF

c = Course("logic-course")

# 1 One Gate at a Time: the three gates, each with its inputs and a lamp
p = Pic("Three small circuits. An AND gate with inputs 1 and 1 turns its lamp on. An OR gate with inputs 1 and 0 turns its lamp on. A NOT gate with input 1 turns its lamp off")
for k, (kind, ins, out) in enumerate((("AND", (1, 1), 1), ("OR", (1, 0), 1), ("NOT", (1,), 0))):
    y = 62 + k * 108
    parts, ox, ys = gate(kind, 128, y, 1.9, sw=3)
    for v, h in zip(ins, ys):
        yy = h + (0 if len(ins) == 1 else -8 if h < y else 8)
        p.raw(wire(f"M74 {yy:.0f}H104V{h:.0f}H130", v, 4))
        p.circle(60, round(yy), 15, (GREEN[1], GREEN[1]) if v else ("#475569", "#475569"), 1)
        p.text(60, round(yy) + 6, v, 18, True, fill="#ffffff")
    p.raw(wire(f"M{ox - 2:.0f} {y}H352", out, 4))
    for s in parts + lamp(386, y - 4, out, 25):
        p.raw(s)
    p.text(446, y + 8, out, 30, True, fill=GREEN[1] if out else "#475569")
c.add(1, "section-1-one-gate.svg", p)

c.patch()
