"""Draws the pictures for the How Data is Stored and Read lesson (our own artwork, no brand names or logos).
Uses the shared Unit 2 and Unit 3 drawings. Run: python3 scripts/data_access_diagrams.py"""
from unit_3_drawings import *
save = saver("access")

def binary():                # a book, a photo and a sound are all 1s and 0s inside the computer
    b = B(0, 0, 800, 600, "#e0f2fe") + R(236, 40, 540, 440, "#1f2933", 18, INK, 5) + R(258, 62, 496, 396, "#ffffff", 4) + R(460, 480, 92, 48, "#6b7280", 0, INK, 5) + R(370, 526, 272, 26, "#6b7280", 6, INK, 5)
    book = P("M-50 -44 H36 Q50 -44 50 -30 V44 H-36 Q-50 44 -50 30 Z", "#dc2626", INK, 4) + P("M-50 32 Q-50 20 -36 20 H50 V44 H-36 Q-50 44 -50 32 Z", "#ffffff", INK, 4) + P("M-26 -20 H26 M-26 -4 H10", s="#ffffff", sw=6)
    photo = R(-54, -44, 108, 88, "#ffffff", 3, INK, 4) + R(-44, -34, 88, 68, "#7dd3fc", 1) + C(22, -14, 11, "#fde047", INK, 2) + P("M-44 34 L-14 -12 L8 16 L20 2 L44 34 Z", "#22c55e", INK, 2)
    sound = C(0, 0, 50, "#374151", INK, 4) + C(0, 0, 34, "none", "#6b7280", 3) + C(0, 0, 18, "#fbbf24", INK, 3) + C(0, 0, 4, INK)
    for i, (art, t, code) in enumerate(((book, "Text", "01100101"), (photo, "Pictures", "10110100"), (sound, "Sound", "01000010"))):
        y = 128 + i*132
        b += C(88, y, 61, "#ffffff", "#0369a1", 5) + G(88, y, .76, art) + ar(158, y, 246, y, "#b91c1c", 10, 26) + (P(f"M268 {y + 66} H744", s="#cbd5e1", sw=4) if i < 2 else "") + T(282, y - 12, t, 36, INK, True) + T(282, y + 42, code, 52, "#1d4ed8", True)
    save("all-data-is-binary", 800, 600, b)
def cells(y=170, on=7):
    return mid(400, 60, "Bits of data", 44, INK, True) + "".join(R(16 + i*96, y, 96, 100, "#1d4ed8" if i + 1 == on else "#ffffff", 0, INK, 5) + mid(64 + i*96, y + 66, str(i + 1), 46, "#ffffff" if i + 1 == on else INK, True) for i in range(8))
def serial():
    hops = "".join(P(f"M{64 + i*96} 280 C{70 + i*96} 334 {138 + i*96} 336 {154 + i*96} 304", s="#15803d", sw=9) + P(f"M{160 + i*96} 280 L{140 + i*96} 306 L{168 + i*96} 312 Z", "#15803d", "#15803d", 3) for i in range(6))
    save("serial-access", 800, 540, cells() + ar(64, 96, 64, 162, "#b91c1c", 11, 28) + T(88, 132, "Start", 36, "#b91c1c", True) + hops + tag(400, 440, 720, ["The computer reads every bit in order,", "from the start, until it finds bit 7."], 36))
def direct():
    save("direct-access", 800, 540, cells() + block(640, 326, 104, 92, "#86efac", a=-90) + tag(400, 456, 740, ["The computer works out where bit 7 is", "and goes straight to it.", "It does not read the other bits."], 36))
def payslip():
    b = B(0, 0, 800, 600, "#d6b98c") + turn(-3, R(50, 40, 480, 540, "#ffffff", 4, INK, 4) + B(52, 42, 476, 78, "#dbeafe") + T(74, 96, "Payslip", 46, INK, True) + T(508, 94, "June", 36, INK, False, "end")
        + "".join(T(74, 178 + i*56, a, 35, INK, i == 5) + T(506, 178 + i*56, v, 35, INK, i == 5, "end") for i, (a, v) in enumerate((("Name", "A. Lee"), ("Employee", "00217"), ("Pay", "2,400.00"), ("Tax", "320.00"), ("Pension", "120.00")))) + P("M74 426 H506", s=INK, sw=4) + T(74, 482, "Paid to bank", 37, INK, True) + T(506, 482, "1,960.00", 37, "#15803d", True, "end"), 290, 310)
    keys = "".join(R(-90 + c*62, -40 + r*58, 52, 46, "#f97316" if (r, c) == (3, 2) else "#f8fafc", 7, INK, 3) + mid(-64 + c*62, -6 + r*58, k, 31, INK, True) for r, row in enumerate(("789", "456", "123", "0.=")) for c, k in enumerate(row))
    calc = R(-112, -170, 224, 372, "#1f2933", 18, INK, 5) + R(-92, -146, 184, 78, "#c7e0c0", 5, INK, 3) + T(82, -92, "1960.00", 42, INK, True, "end") + keys
    save("payslip", 800, 600, b + turn(6, G(658, 310, 1.05, calc), 658, 310))
def scenes():                # the laser can jump to any scene on the disc
    face = E(400, 400, 370, 170, "#d9e2ec", INK, 5) + '<clipPath id="d"><ellipse cx="400" cy="400" rx="366" ry="166"/></clipPath><g clip-path="url(#d)">' + "".join(P(f"M400 400 L{400 + 700*sin(a):.0f} {400 - 330*cos(a):.0f} L{400 + 700*sin(a + .24):.0f} {400 - 330*cos(a + .24):.0f} Z", c, "none", 0) for k in (0, pi) for a, c in ((.7 + k, "#fecaca"), (.94 + k, "#fde68a"), (1.18 + k, "#bbf7d0"), (1.42 + k, "#bfdbfe"), (1.66 + k, "#ddd6fe"))) + "</g>"
    face += E(400, 400, 116, 53, "#f1f5f9", INK, 4) + E(400, 400, 46, 21, "#ffffff", INK, 4)
    flag = lambda x, y, n: P(f"M{x - 82} {y - 172} H{x + 82} V{y - 106} H{x + 18} L{x} {y} L{x - 18} {y - 106} H{x - 82} Z", CREAM, INK, 4) + mid(x, y - 126, f"Scene {n}", 36, INK, True) + C(x, y, 9, "#b91c1c", "#ffffff", 3)
    save("disc-scenes", 800, 600, face + flag(400, 268, 2) + flag(168, 334, 1) + flag(640, 342, 3) + flag(262, 520, 4) + flag(540, 524, 5))
def menu():                  # a scene menu from a made-up film
    b = B(0, 0, 800, 600, "#0b1220") + mid(400, 66, "Choose a scene", 46, "#fde047", True)
    sun = lambda c: C(70, -30, 20, c, "none", 0)
    art = (B(-108, -74, 216, 148, "#fb923c") + sun("#fde047") + P("M-108 74 V20 L-40 -34 L10 30 L50 0 L108 50 V74 Z", "#7c2d12", "none", 0),
           B(-108, -74, 216, 148, "#38bdf8") + B(-108, 30, 216, 44, "#1d4ed8") + P("M-60 24 H60 L40 50 H-40 Z M0 20 V-54 L48 14 Z", "#ffffff", INK, 3),
           B(-108, -74, 216, 148, "#312e81") + sun("#f8fafc") + P("M-108 74 V44 H-60 V-10 H-20 V30 H20 V-36 H56 V44 H108 V74 Z", "#0f172a", "none", 0) + "".join(B(x, y, 8, 10, "#fde047") for x, y in ((-50, 6), (-36, 6), (28, -20), (42, -4), (28, 12))),
           B(-108, -74, 216, 148, "#bbf7d0") + B(-108, 40, 216, 34, "#16a34a") + B(-58, 0, 14, 46, "#92400e") + C(-51, -16, 36, "#15803d", "none", 0) + G(46, 24, .55, car()),
           B(-108, -74, 216, 148, "#1e1b4b") + "".join(C(x, y, 3, "#ffffff", "none", 0) for x, y in ((-80, -40), (-20, -56), (90, 40), (-90, 30), (30, 50))) + turn(35, P("M0 -56 C22 -30 22 10 16 34 H-16 C-22 10 -22 -30 0 -56 Z", "#e2e8f0", INK, 3) + C(0, -14, 9, "#38bdf8", INK, 3) + P("M-12 36 L0 66 L12 36 Z", "#f97316", "none", 0)),
           B(-108, -74, 216, 148, "#fecdd3") + G(-34, 26, .8, person("#0f766e")) + G(40, 26, .8, person("#7c3aed")))
    for i, a in enumerate(art):
        x, y = 146 + (i % 3)*254, 184 + (i//3)*220
        b += f'<g transform="translate({x} {y})">{a}{R(-108, -74, 216, 148, "none", 0, "#fde047" if i == 4 else "#ffffff", 9 if i == 4 else 4)}</g>' + mid(x, y + 114, f"Scene {i + 1}", 34, "#fde047" if i == 4 else "#ffffff", True)
    save("scene-menu", 800, 600, b + mid(400, 582, "Jump straight to any scene", 34, "#ffffff"))
def person(col):             # head and shoulders
    return P("M-46 60 C-46 8 46 8 46 60 Z", col, INK, 4) + C(0, -18, 27, SKIN, INK, 4) + P("M-28 -22 C-28 -58 28 -58 28 -22 C10 -32 -10 -32 -28 -22 Z", "#3f2a1d", INK, 3)

if __name__ == "__main__":
    for f in (binary, serial, direct, payslip, scenes, menu): f()
