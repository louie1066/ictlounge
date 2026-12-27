"""Draws the Stage 4 Implementation lesson's own pictures (our own artwork, no brand names or logos).
The changeover arrows keep the ideas and colours of the original diagrams. Run: python3 scripts/life_cycle_implementation_diagrams.py"""
from unit_7_drawings import *
save = saver("implementation")

def arrow(x, y, w, h, fill, text="", size=40):   # block arrow pointing right: x, y is the middle of its left end
    head = min(h*.55, w*.45); b = h*.3
    return P(f"M{x} {y - b} H{x + w - head} V{y - h/2} L{x + w} {y} L{x + w - head} {y + h/2} V{y + b} H{x} Z", fill, INK, 4) + (mid(x + (w - head*.6)/2, y + size*.36, text, size, INK, True) if text else "")
def when(x, h): return P(f"M{x} 40 V{h - 20}", s="#dc2626", sw=6).replace('stroke-width="6"', 'stroke-width="6" stroke-dasharray="4 16"')
def base(h): return B(0, 0, 800, h, "#ffffff")

save("direct-changeover", 800, 400, base(400) + when(400, 400) + arrow(20, 200, 360, 240, OLD, "Old system") + arrow(420, 200, 360, 240, NEW, "New system"))
save("parallel-running", 800, 400, base(400) + when(260, 400) + when(540, 400) + arrow(20, 120, 520, 180, OLD, "Old system") + arrow(260, 290, 520, 180, NEW, "New system"))
b = base(540) + when(250, 500) + when(555, 500) + arrow(14, 200, 228, 260, OLD) + name(100, 190, "Old", "system", size=40) + arrow(262, 130, 280, 170, OLD, "Old system", 34) + arrow(262, 350, 280, 110, NEW, "Pilot", 36) + arrow(564, 200, 226, 260, NEW) + name(652, 190, "New", "system", size=40)
save("pilot-running", 800, 540, b + B(0, 500, 800, 40, "#ffffff") + name(400, 522, "Pilot in one part only", size=34))
b = base(400) + when(280, 400) + when(510, 400) + arrow(16, 120, 250, 190, OLD) + name(112, 110, "Old", "system", size=40) + arrow(290, 120, 120, 120, OLD) + arrow(420, 120, 84, 70, OLD) + arrow(288, 290, 84, 70, NEW) + arrow(384, 290, 120, 120, NEW) + arrow(526, 290, 258, 190, NEW) + name(620, 280, "New", "system", size=40)
save("phased-implementation", 800, 400, b)
b = base(400)
for i, (t, n) in enumerate((("Start", 0), ("Step 1", 1), ("Step 2", 2), ("Finish", 3))):
    x = 130 + i*172; b += mid(x + 70, 50, t, 34, INK, True)
    for k in range(3):
        y = 120 + k*94; new = k < n; b += R(x, y - 34, 140, 68, NEW if new else OLD, 10, INK, 4) + mid(x + 70, y + 11, "New" if new else "Old", 32, INK, True)
for k in range(3): b += T(16, 132 + k*94, f"Part {k + 1}", 34, INK, True)
save("phase-by-phase", 800, 400, b)
def two_computers():
    b = B(0, 0, 800, 600, "#f0f9ff") + floor_line() + desk(20, 392, 760, leg=True) + R(34, 402, 18, 158, "#a47a4d", 2, INK, 4)
    for x, col, t in ((90, OLD, "Old system"), (490, NEW, "New system")): b += big_screen(x, 130, 220, 170, "".join(P(f"M{x + 24} {168 + i*30} H{x + 24 + (170, 120, 150, 100)[i]}", s="#475569", sw=9) for i in range(4)), col) + name(x + 110, 90, t, size=42)
    b += ar(400, 190, 450, 190, OK, 10, 24) + ar(400, 240, 350, 240, OK, 10, 24) + name(400, 480, "Both run at the same time,", "then the results are compared", size=36)
    save("both-systems-running", 800, 600, b)
two_computers()
