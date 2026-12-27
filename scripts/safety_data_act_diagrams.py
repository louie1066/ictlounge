"""Draws the Personal Data and the Data Protection Act lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_5_drawings.py. Run: python3 scripts/safety_data_act_diagrams.py"""
from unit_5_drawings import *
save = saver("safety-data")

def lines_(x, y, w, n, gap=30): return "".join(P(f"M{x} {y + i*gap} H{x + w*(1, .7, .86)[i % 3]:.0f}", s="#94a3b8", sw=10) for i in range(n))
def act():
    b = B(0, 0, 800, 600, "#e0ecf7") + B(0, 500, 800, 100, WOOD) + P("M0 500 H800", s=INK, sw=5)
    b += R(150, 60, 380, 450, "#1e3a8a", 14, INK, 6) + R(150, 60, 52, 450, "#172554", 14, INK, 6) + R(232, 100, 266, 190, "#ffffff", 10, INK, 4)
    b += name(365, 156, "Data", "Protection", "Act", size=50, col="#1e3a8a") + G(365, 400, 1.3, shield("#16a34a")) + G(640, 350, 2.2, lock()) 
    save("data-protection-act", 800, 600, b)
def card(x, y, w, h, face=""): return R(x, y, w, h, "#ffffff", 22, INK, 6) + B(x + 3, y + 22, w - 6, 56, "#0f766e") + face
def identity():
    b = B(0, 0, 800, 600, "#e2e8f0") + card(70, 110, 500, 330, T(100, 164, "ID CARD", 40, "#ffffff", True) + G(195, 290, 1.15, bust("#2563eb")) + lines_(300, 240, 220, 4, 40))
    b += G(640, 300, 1.45, bust("#111827", "#111827")) + R(574, 280, 132, 44, "#111827", 20, INK, 3) + C(618, 302, 11, "#ffffff", "none", 0) + C(662, 302, 11, "#ffffff", "none", 0)
    b += limb([(600, 470), (500, 500), (430, 410)], 34, "#111827") + C(430, 402, 28, SKIN, INK, 5)
    save("identity-theft", 800, 600, b + name(400, 562, "Someone steals your identity", size=44, col="#991b1b"))
def form():
    b = B(0, 0, 800, 600, "#e0ecf7") + R(110, 30, 520, 540, "#ffffff", 14, INK, 6) + name(370, 100, "Personal information", size=42, col="#1e3a8a")
    for i, t in enumerate(("Name", "Address", "Date of birth", "Phone number")):
        b += T(145, 168 + i*104, t, 36, INK, True) + field(145, 182 + i*104, 450, 52, ("Sam Lee", "12 Park Road", "4 May 2010", "")[i], 34)
    b += turn(35, R(652, 190, 44, 260, "#dc2626", 10, INK, 5) + P("M652 450 L674 510 L696 450 Z", "#fde68a", INK, 5), 674, 340)
    save("personal-information-form", 800, 600, b)
def wrong():
    b = B(0, 0, 800, 600, "#cbd5e1") + G(250, 300, 2.2, bust("#f97316", "#5b3a1e", "sad")) + "".join(P(f"M{x} 40 V560", s=INK, sw=28) + P(f"M{x} 40 V560", s="#6b7280", sw=18) for x in (60, 155, 345, 440))
    b += P("M30 60 H470 M30 540 H470", s=INK, sw=30) + C(155, 420, 24, SKIN, INK, 5) + C(345, 420, 24, SKIN, INK, 5)
    b += R(500, 130, 270, 340, "#ffffff", 14, INK, 6) + name(635, 190, "Police", "record", size=40) + G(635, 318, 1, P("M-40 20 C-44 -50 44 -50 40 20 M-24 34 C-28 -26 28 -26 24 34 M-8 40 C-12 0 12 0 8 40", s="#475569", sw=7)) + name(635, 402, "WRONG", "person!", size=38, col="#b91c1c")
    save("wrong-police-record", 800, 600, b)
def principles():
    items = (("Collected", "lawfully"), ("Used for the", "stated purpose"), ("Not more than", "is needed"), ("Accurate and", "up to date"), ("Not kept longer", "than needed"), ("Your rights", "respected"), ("Kept", "secure"), ("Only sent to", "protected countries"))
    cols = ("#1d4ed8", "#7c3aed", "#be185d", "#b45309", "#047857", "#0e7490", "#b91c1c", "#4338ca")
    b = B(0, 0, 1000, 640, "#ffffff")
    for i, ((a, c), col) in enumerate(zip(items, cols)):
        x, y = 20 + (i//4)*490, 20 + (i % 4)*155
        b += R(x, y, 470, 135, "#f8fafc", 16, col, 6) + C(x + 60, y + 67, 40, col, "none", 0) + mid(x + 60, y + 83, str(i + 1), 46, "#ffffff", True) + T(x + 112, y + 58, a, 36, INK, True) + T(x + 112, y + 104, c, 36, INK, True)
    save("eight-principles", 1000, 640, b)

for f in (act, identity, form, wrong, principles): f()
