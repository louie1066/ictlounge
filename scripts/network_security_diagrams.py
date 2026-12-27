"""Draws the Network Security Issues lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/network_security_diagrams.py"""
from unit_4_drawings import *
save = saver("netsecurity")

def rod(x1, y1, x2, y2, drop): return P(f"M{x1} {y1} Q{(x1 + x2)/2 - 60:.0f} {min(y1, y2) - 60} {x2} {y2}", s="#92400e", sw=11) + P(f"M{x2} {y2} V{drop}", s=INK, sw=4) + P(f"M{x2} {drop} v26 a14 14 0 0 1 -28 0", s=INK, sw=6)
def horse(): return P("M-60 40 V4 C-60 -14 -40 -18 -20 -16 H20 L34 -56 L62 -46 L74 -26 L54 -20 L46 10 V40 H30 V14 H-42 V40 Z", "#b45309", INK, 5) + P("M34 -56 L26 -22", s="#78350f", sw=7) + R(-68, 40, 126, 10, "#78350f", 3, INK, 3) + C(-44, 58, 11, "#fbbf24", INK, 3) + C(36, 58, 11, "#fbbf24", INK, 3) + C(54, -38, 4, INK)
def worm(): return P("M-56 30 C-40 -40 -14 -30 -4 10 C6 46 34 40 40 -14", s=INK, sw=36) + P("M-56 30 C-40 -40 -14 -30 -4 10 C6 46 34 40 40 -14", s="#fb923c", sw=27) + C(41, -22, 21, "#fb923c", INK, 4) + C(34, -26, 4, INK) + C(48, -26, 4, INK)
def spy(): return P("M-46 60 C-46 22 -24 14 0 14 C24 14 46 22 46 60 Z", "#374151", INK, 4) + C(0, -8, 28, SKIN, INK, 3) + P("M-52 -24 H52", s=INK, sw=11) + P("M-28 -24 L-20 -58 H20 L28 -24 Z", "#1f2933", INK, 4) + R(-24, -16, 20, 13, INK, 4) + R(4, -16, 20, 13, INK, 4) + P("M-6 -10 H6", s=INK, sw=4)
def money(): return P("M-20 -34 C-58 0 -50 48 0 48 C50 48 58 0 20 -34 Z", "#d6a96a", INK, 5) + P("M-24 -52 L-16 -34 H16 L24 -52 Z", "#d6a96a", INK, 4) + P("M-22 -34 H22", s="#7f5539", sw=7) + G(0, 14, .55, lock())
def advert(): return R(-52, -38, 104, 76, "#fef08a", 5, INK, 4) + B(-50, -36, 100, 17, "#dc2626") + mid(0, 8, "YOU", 27, INK, True) + mid(0, 32, "WIN!", 27, "#dc2626", True)
def kinds():
    b = G(400, 300, 1.7, client(G(0, -18, .45, siren())))
    for t, a, x, y in (("Virus", G(0, 0, 1, virus()), 130, 100), ("Worm", worm(), 400, 80), ("Trojan horse", horse(), 660, 100), ("Spyware", G(0, 0, 1.05, spy()), 120, 400), ("Ransomware", money(), 400, 480), ("Adware", advert(), 680, 420)):
        b += G(x, y, 1, a) + lab(x, y + (100 if t in ("Virus", "Spyware", "Trojan horse") else 90 if t == "Ransomware" else 82), t, size=36)
    save("types-of-malware", 800, 600, b)
def sticky():
    keys = "".join(R(-20 + c*96 - (r % 2)*40, 14 + r*96, 84, 84, "#374151", 10, "#111827", 3) for r in range(7) for c in range(10))
    note_ = turn(-6, P("M170 150 H640 V400 L590 450 H170 Z", "#fde047", "#a16207", 4) + P("M640 400 H590 V450 Z", "#eab308", "#a16207", 4) + name(400, 250, "My password", size=64) + name(400, 360, "12345678", size=84), 400, 300)
    save("password-on-a-note", 800, 600, B(0, 0, 800, 600, "#1f2937") + keys + note_)
def phishing():
    b = B(0, 0, 800, 600, "#7dd3fc") + G(200, 420, 2, laptop("", "#fecaca")) + G(600, 420, 2, laptop("", "#fecaca")) + G(600, 330, 1.55, hacker())
    b += rod(560, 380, 230, 130, 260) + G(212, 372, 1.15, mail("#fef08a")) + G(212, 372, .62, key()) + name(400, 72, "Phishing", size=62)
    save("phishing", 800, 600, b + name(200, 574, "You", size=40) + name(600, 574, "Hacker", size=40))
def spread():
    b = "".join(ar(*a, *c, BAD, 9, 24) for a, c in (((250, 130), (540, 130)), ((210, 220), (330, 380)), ((590, 220), (470, 380)))) + G(140, 130, 1.5, client(G(0, -18, .42, virus()))) + G(660, 130, 1.5, client(G(0, -18, .42, virus()))) + G(400, 440, 1.5, client(G(0, -18, .42, virus())))
    b += G(400, 90, .62, virus()) + G(262, 320, .62, virus()) + G(540, 320, .62, virus())
    save("virus-spreading", 800, 600, b + lab(140, 250, "First infected", size=36) + lab(660, 250, "Now infected", size=36) + name(400, 566, "Now infected", size=36))
def spyware():
    b = B(0, 0, 800, 600, "#0f766e") + G(200, 400, 2.1, laptop("", "#b91c1c")) + G(600, 400, 2.1, laptop("", "#fecaca")) + G(200, 330, 1.5, spy()) + rod(260, 330, 620, 110, 250)
    b += R(520, 296, 160, 130, "#fef08a", 4, INK, 4) + name(600, 348, "Personal", "data", size=36) + name(200, 70, "Spyware", size=62, col="#ffffff")
    save("spyware-steals-data", 800, 600, b)
def intruder():
    s = B(110, 40, 580, 380, "#1e3a5f") + "".join(G(180 + (i % 5)*110, 96 + (i//5)*110, 1.1, folder(0, 0)) for i in range(15)) + G(400, 300, 2.3, hacker())
    save("hacker-in-the-computer", 800, 600, big_screen(110, 40, 580, 380, s))
if __name__ == "__main__":
    for f in (kinds, sticky, phishing, spread, spyware, intruder): f()
