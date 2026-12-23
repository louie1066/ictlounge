#!/usr/bin/env python3
"""Section pictures for Logic Gates Basic (images/logic-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *
from make_logic_diagrams import circuit, gate, lamp, rocket, split_circuit, wire, ON, OFF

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

# 2 Pairs: the lock of the treasure chest, two gates
p = Pic("An open treasure chest full of gold coins. Below it is its lock: K and C go into an OR gate, and the result and G go into an AND gate that gives X")
p.path("M150 92L172 28H308L330 92Z", INK, "#a16207", 3)
p.path("M166 92L184 44H296L314 92Z", INK, "#713f12", 3)
for x, y in ((186, 84), (214, 76), (242, 70), (270, 76), (296, 84), (228, 88), (258, 88)):
    p.circle(x, y, 13, ("#facc15", "#a16207"))
p.rect(150, 92, 180, 72, ("#b45309", INK), 6)
for x in (150, 312):
    p.rect(x, 92, 18, 72, ("#facc15", INK), 2)
p.rect(222, 92, 36, 38, ("#facc15", INK), 5)
p.circle(240, 107, 6, (INK, INK), 1)
p.path("M240 108V121", INK, sw=5)
for s in circuit("(K OR C) AND G", 52, 206, 1.75, row=46, gap=30, sw=3.2, size=28)[0]:
    p.raw(s)
c.add(2, "section-2-treasure-chest.svg", p)

# 3 Threes: the rocket and its launch circuit, three gates
p = Pic("A rocket lifting off. Below it is its launch circuit: C and W go into an AND gate, L goes into a NOT gate, and a second AND gate joins them to give X")
p.circle(92, 56, 22, ("#facc15", "#a16207"))
p.path("M350 70a18 18 0 0 1 22 -24a24 24 0 0 1 45 3a17 17 0 0 1 4 33H359a15 15 0 0 1 -9 -12z", "#0369a1", "#e0f2fe", 3)
for s in rocket(240, 12, .86) + circuit("(C AND W) AND (NOT L)", 60, 206, 1.55, row=45, gap=30, sw=3.2, size=28)[0]:
    p.raw(s)
c.add(3, "section-3-rocket.svg", p)

# 4 Bigger Circuits: the escape room door and its lock, four gates
p = Pic("A lab door that swings open to a sunny garden, with a red alarm light and a lever. Below it is its lock: L and NOT A go into an AND gate, A and C go into another AND gate, and an OR gate joins them to give X")
p.rect(186, 8, 112, 146, ("#7dd3fc", INK), 3)
p.rect(188, 118, 108, 34, ("#4ade80", "#4ade80"), 0)
p.circle(268, 36, 13, ("#facc15", "#a16207"))
p.path("M226 122V92", "#92400e", sw=6)
p.circle(226, 80, 18, ("#16a34a", INK))
p.path("M186 8L150 24V170L186 154Z", INK, "#94a3b8", 3)
p.circle(158, 98, 5, ("#facc15", INK))
p.path("M70 66a22 22 0 0 1 44 0z", INK, "#dc2626", 3)
p.rect(64, 66, 56, 10, (INK, INK), 2)
p.path("M58 40l-14 -9M92 32V16M126 40l14 -9", "#dc2626", sw=5)
p.rect(352, 62, 38, 62, ("#475569", INK), 6)
p.path("M371 86L402 116", INK, sw=9)
p.circle(405, 119, 9, ("#ef4444", INK))
for s in split_circuit("(L AND (NOT A)) OR (A AND C)", 50, 184, 0.84, ins=["L", "A", "C"], room=440, sw=3.2, size=26)[0]:
    p.raw(s)
c.add(4, "section-4-escape-door.svg", p)

c.patch()
