#!/usr/bin/env python3
"""Section pictures for Logic Gates Basic (images/logic-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *
from make_logic_diagrams import chest, circuit, cloud, gate, lamp, lever, rocket, siren, split_circuit, sun, wire, ON, OFF

c = Course("logic-course")

# 1 One Gate at a Time: the three gates, each with its inputs and a lamp
p = Pic("Three small circuits. An AND gate with inputs 1 and 1 turns its lamp on. An OR gate with inputs 1 and 0 turns its lamp on. A NOT gate with input 1 turns its lamp off")
for k, (kind, ins, out) in enumerate((("AND", (1, 1), 1), ("OR", (1, 0), 1), ("NOT", (1,), 0))):
    y = 62 + k * 108
    parts, ox, ys = gate(kind, 128, y, 1.9, sw=3)
    for v, h in zip(ins, ys):
        yy = h
        p.raw(wire(f"M74 {h:.0f}H130", v, 4))
        p.circle(60, round(yy), 15, (GREEN[1], GREEN[1]) if v else ("#475569", "#475569"), 1)
        p.text(60, round(yy) + 6, v, 18, True, fill="#ffffff")
    p.raw(wire(f"M{ox - 2:.0f} {y}H352", out, 4))
    for s in parts + lamp(386, y - 4, out, 25):
        p.raw(s)
    p.text(446, y + 8, out, 30, True, fill=GREEN[1] if out else "#475569")
c.add(1, "section-1-one-gate.svg", p)

# 2 Pairs: the lock of the treasure chest, two gates
p = Pic("An open treasure chest full of gold coins. Below it is its lock: K and C go into an OR gate, and the result and G go into an AND gate that gives X")
p.raw(chest(150, 92))
for s in circuit("(K OR C) AND G", 52, 206, 1.75, row=46, gap=30, sw=3.2, size=28)[0]:
    p.raw(s)
c.add(2, "section-2-treasure-chest.svg", p)

# 3 Threes: the rocket and its launch circuit, three gates
p = Pic("A rocket lifting off. Below it is its launch circuit: C and W go into an AND gate, L goes into a NOT gate, and a second AND gate joins them to give X")
p.raw(sun(92, 62, 22) + cloud(358, 88, 1.05).replace('opacity=".85"', 'stroke="#0369a1" stroke-width="3" stroke-linejoin="round"').replace("#ffffff", "#e0f2fe"))
for s in rocket(240, 12, .86) + circuit("(C AND W) AND (NOT L)", 60, 206, 1.55, row=45, gap=30, sw=3.2, size=28)[0]:
    p.raw(s)
c.add(3, "section-3-rocket.svg", p)

# 4 Bigger Circuits: the escape room door and its lock, four gates
p = Pic("A lab door that swings open to a sunny garden, with a red alarm light and a lever. Below it is its lock: L and NOT A go into an AND gate, A and C go into another AND gate, and an OR gate joins them to give X")
p.raw(f'<rect x="180" y="4" width="124" height="152" rx="4" fill="#64748b" stroke="{INK}" stroke-width="3"/><rect x="188" y="12" width="108" height="142" fill="#7dd3fc" stroke="{INK}" stroke-width="2.5" data-solid=""/>')
p.raw(cloud(238, 58, .5) + sun(272, 36, 10))
p.raw(f'<path d="M190 118q26 -20 52 -6q28 -18 53 2v38H190z" fill="#86efac"/><path d="M190 128q50 -14 105 0v25H190z" fill="#4ade80"/><path d="M226 134V92" stroke="#92400e" stroke-width="7"/><path d="M226 104a17 17 0 0 1 -17 -17a14 14 0 0 1 7 -15a13 13 0 0 1 22 0a14 14 0 0 1 6 15a17 17 0 0 1 -18 17z" fill="#22c55e" stroke="#14532d" stroke-width="2.5"/>'
      '<circle cx="258" cy="136" r="4" fill="#f472b6"/><circle cx="276" cy="142" r="4" fill="#facc15"/><circle cx="204" cy="143" r="4" fill="#ffffff"/>')
p.path("M186 8L150 24V170L186 154Z", INK, "#94a3b8", 3)
p.raw(f'<path d="M179 28L158 38V82L179 74Z" fill="#cbd5e1" stroke="{INK}" stroke-width="2"/><path d="M179 88L158 97V146L179 136Z" fill="#7c8ba1" stroke="{INK}" stroke-width="1.5" opacity=".8"/><circle cx="155" cy="98" r="4.5" fill="#facc15" stroke="{INK}" stroke-width="2"/>')
p.raw(siren(64, 72, True, .82))
p.raw(lever(352, 58, 40, 66))
for s in split_circuit("(L AND (NOT A)) OR (A AND C)", 50, 184, 0.84, ins=["L", "A", "C"], room=440, sw=3.2, size=26)[0]:
    p.raw(s)
c.add(4, "section-4-escape-door.svg", p)

c.patch()
