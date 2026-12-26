"""Draws the pictures for the Solid-State Storage Media lesson (our own artwork, no brand names or logos).
Uses the shared Unit 2 and Unit 3 drawings. Run: python3 scripts/solid_state_diagrams.py"""
from unit_3_drawings import *
save = saver("solid")
size = lambda x, y, w, t, books: tag(x, y, w, [f"*{t}*", books], 34, "#bbf7d0")
plug = lambda x, y: R(x, y, 170, 150, "#d1d5db", 4, INK, 5) + R(x + 84, y + 28, 44, 34, "#4b5563", 2) + R(x + 84, y + 88, 44, 34, "#4b5563", 2)

def inside():                # a memory stick without its case
    b = R(310, 270, 480, 170, "#15803d", 8, INK, 5) + plug(790, 280) + R(440, 292, 170, 126, "#111827", 5, INK, 5) + "".join(P(f"M{432} {304 + i*20} h-14 M618 {304 + i*20} h14", s="#cbd5e1", sw=6) for i in range(6)) + R(676, 306, 70, 70, "#111827", 4, INK, 4) + "".join(R(x, y, 26, 14, "#facc15", 2, INK, 2) for x, y in ((340, 300), (340, 340), (340, 390), (676, 400), (720, 400))) + C(526, 316, 7, "#94a3b8", "none", 0) + mid(526, 366, "Memory", 34, "#ffffff", True)
    b += lead(240, 110, 500, 306) + tag(256, 92, 480, ["*Microchip*: its transistors", "store the data as 1s and 0s"], 34) + lead(230, 580, 360, 430) + tag(270, 610, 500, ["*Small*: much smaller than hard", "disks, magnetic tape and discs"], 34) + lead(960, 590, 730, 350) + tag(985, 610, 540, ["*No moving parts*: needs less", "power and is hard to damage"], 34)
    save("inside-a-memory-stick", 1300, 700, b + tag(1040, 104, 470, ["*Up to 8TB capacity*", "(solid-state drives", "for home computers)"], 34, "#bbf7d0"))
def compare():
    board = R(-60, -84, 120, 168, "#15803d", 5, INK, 3) + "".join(R(-48 + c*52, -56 + r*44, 44, 34, "#111827", 3, INK, 2) for r in range(3) for c in range(2)) + R(-34, 76, 68, 12, "#facc15", 1, INK, 2) + "".join(R(-46 + i*24, -76, 14, 10, "#facc15", 1, INK, 1) for i in range(4))
    b = B(0, 0, 400, 600, "#dcfce7") + B(400, 0, 400, 600, "#dbeafe") + G(200, 200, 2, board) + G(600, 200, 3, hdd()) + mid(200, 432, "Solid-state drive", 40, INK, True) + mid(600, 432, "Magnetic hard disk", 40, INK, True)
    save("ssd-and-hard-disk-inside", 800, 600, b + para(200, 480, ["Data is stored in", "electrical circuits.", "No moving parts"], 35) + para(600, 480, ["Data is stored on a", "spinning platter. A", "head moves over it"], 35))
def memory_stick():
    b = P("M330 290 H770 L800 320 V440 L770 470 H330 C290 470 270 440 270 380 C270 320 290 290 330 290 Z", "#1f2933", INK, 6) + C(318, 380, 22, "#ffffff", INK, 5) + R(430, 330, 240, 100, "#dc2626", 12, INK, 4) + mid(550, 395, "1TB", 48, "#ffffff", True) + plug(800, 305)
    b += lead(230, 120, 420, 308) + tag(256, 92, 460, ["*Protective casing*: helps", "protect the parts inside"], 34) + lead(280, 620, 360, 452) + tag(270, 640, 400, ["*Small size*: easy", "to carry around"], 34) + lead(980, 620, 900, 420) + tag(985, 640, 460, ["*USB plug*: easy to connect", "to almost any computer"], 34)
    save("memory-stick-parts-32", 1300, 730, b + size(1040, 92, 470, "Up to 4TB capacity", "(4 million thick books)"))
def sd():
    b = P("M470 170 H700 L780 250 V580 H470 Z", "#1f2933", INK, 6) + R(446, 270, 26, 70, "#f8fafc", 4, INK, 5) + R(500, 270, 250, 280, "#1d4ed8", 8) + mid(625, 400, "SD", 96, "#ffffff", True) + mid(625, 484, "2TB", 60, "#ffffff", True)
    b += lead(270, 200, 456, 300) + tag(216, 178, 380, ["*Lock switch*: stops you", "from overwriting", "data by accident"], 34) + lead(1000, 330, 760, 300) + tag(1064, 340, 410, ["*Fits SD slots*: in digital", "cameras, laptops", "and other devices"], 34) + lead(960, 590, 772, 560) + tag(1040, 600, 380, ["*Very small*: easy to", "carry around"], 34)
    save("sd-card-parts", 1300, 690, b + size(1050, 84, 460, "Up to 2TB capacity", "(2 million thick books)"))

if __name__ == "__main__":
    for f in (inside, compare, memory_stick, sd): f()
