"""Draws the pictures for the Magnetic Storage Media lesson (our own artwork, no brand names or logos).
Uses the shared Unit 2 and Unit 3 drawings. Run: python3 scripts/magnetic_media_diagrams.py"""
from unit_3_drawings import *
save = saver("magnetic")
size = lambda x, y, w, t, books: tag(x, y, w, [f"*{t}*", books], 34, "#bbf7d0")

def platters():
    plate = lambda y: E(520, y + 24, 330, 104, "#94a3b8", INK, 4) + E(520, y, 330, 104, "#e2e8f0", INK, 4) + E(520, y, 230, 72, "none", "#cbd5e1", 3) + E(520, y, 290, 91, "none", "#cbd5e1", 3)
    arm = lambda y, hx: P(f"M{hx} {y} L900 {y + 14} V{y + 40} L{hx} {y + 16} Z", "#6b7280", INK, 4) + R(hx - 30, y - 8, 44, 30, "#f97316", 4, INK, 4)
    b = plate(500) + arm(488, 690) + plate(330) + arm(312, 690) + R(488, 240, 64, 96, "#6b7280", 4, INK, 4) + E(520, 336, 32, 11, "#6b7280", INK, 4) + E(520, 240, 32, 11, "#9ca3af", INK, 4) + R(886, 290, 66, 290, "#4b5563", 10, INK, 4)
    b += P("M452 196 C470 160 570 160 588 196", s="#b91c1c", sw=9) + P("M592 206 L604 178 L574 184 Z", "#b91c1c", "#b91c1c", 3)
    b += lead(300, 110, 500, 262) + tag(230, 80, 400, ["*Spindle*: spins the", "platters"], 34) + lead(170, 610, 260, 516) + lead(170, 610, 236, 350) + tag(210, 650, 390, ["*Platters*: magnetic disks", "that store the data"], 34)
    b += lead(1050, 270, 840, 336) + tag(1090, 240, 390, ["*Arms*: move the heads", "over the platters"], 34) + lead(880, 660, 684, 500) + tag(930, 672, 640, ["*Read/write heads*: read data from", "the platters and add data to them"], 34)
    save("hard-disk-parts-32", 1300, 740, b + size(1040, 74, 480, "Up to 32TB capacity", "(32 million thick books)"))
def portable():
    b = P("M330 330 L680 210 L960 350 L610 500 Z", "#334155", INK, 6) + P("M330 330 L610 500 V556 L330 384 Z", "#1f2933", INK, 6) + P("M610 500 L960 350 V404 L610 556 Z", "#111827", INK, 6) + P("M420 330 L680 242 L870 350 L612 456 Z", "#475569", "none", 0) + C(890, 354, 9, "#38bdf8", INK, 2)
    b += P("M786 440 C860 520 1010 420 1080 470 C1140 512 1090 566 1050 580", s=INK, sw=20) + P("M786 440 C860 520 1010 420 1080 470 C1140 512 1090 566 1050 580", s="#4b5563", sw=12)
    b += turn(-22, R(950, 558, 100, 56, "#1f2933", 8, INK, 4) + R(886, 566, 66, 40, "#d1d5db", 2, INK, 4) + R(898, 574, 14, 9, "#4b5563", 1) + R(898, 590, 14, 9, "#4b5563", 1), 1000, 586)
    b += lead(260, 130, 560, 300) + tag(230, 100, 400, ["*Small and light*:", "easy to carry around"], 34) + lead(260, 610, 440, 442) + tag(240, 640, 400, ["*Protective casing*:", "stops minor damage"], 34) + lead(1120, 690, 940, 612) + tag(1090, 700, 370, ["*USB cable*: connects", "to a computer"], 34)
    save("portable-hard-disk-parts", 1300, 780, b + size(1050, 78, 460, "Up to 6TB capacity", "(6 million thick books)"))
def reel():
    hole = "".join(turn(a, P("M440 214 A176 176 0 0 1 560 268 L512 318 A108 108 0 0 0 440 286 Z", "#7c2d12", INK, 4), 440, 390) for a in (0, 120, 240))
    b = P("M620 470 C690 520 700 600 660 650 H850 C880 600 850 530 800 500 C750 470 690 440 636 430 Z", "#7c2d12", INK, 5) + C(440, 390, 220, "#d1d5db", INK, 6) + hole + C(440, 390, 64, "#6b7280", INK, 5) + C(440, 390, 16, "#ffffff", INK, 4)
    b += lead(160, 160, 290, 256) + tag(200, 120, 370, ["*Reel*: strong, and", "not easily damaged"], 34) + lead(980, 330, 520, 276) + tag(1040, 330, 460, ["*Lots of tape* on one reel:", "stores a huge amount", "of data"], 34) + lead(1000, 560, 822, 570) + tag(1055, 584, 440, ["Tape is read *in sequence*", "from beginning to end,", "so it is slow"], 34)
    save("tape-reel-parts", 1300, 700, b + size(1050, 88, 460, "Up to 40TB capacity", "(40 million thick books)"))

if __name__ == "__main__":
    for f in (platters, portable, reel): f()
