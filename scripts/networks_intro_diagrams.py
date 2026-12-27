"""Draws the Introduction to Computer Networks lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/networks_intro_diagrams.py"""
from unit_4_drawings import *
save = saver("netintro")

def devices():               # different devices joined to one network
    items = [("Server", server, 130, 130, .95), ("Desktop PC", client, 400, 80, 1.05), ("Laptop", laptop, 670, 130, 1), ("Phone", phone, 130, 430, .95), ("Tablet", tablet, 400, 470, 1), ("Printer", printer, 670, 450, 1.05)]
    b = "".join(link(x, y, 400, 285) for _, _, x, y, _ in items)
    b += "".join(G(x, y, s, a()) + lab(x, y + (106 if a is server else 104 if a is phone else 96 if y > 200 else 86), t) for t, a, x, y, s in items)
    save("devices-on-a-network", 800, 600, b + G(400, 285, 1, cloud(250, ("Network",), "#e0f2fe", 38)))
def phones():                # two phones share files without cables
    b = B(0, 0, 800, 600, "#e0f2fe") + big_phone(60, 90, 230, 430, G(175, 290, 1.5, file(0, 0))) + big_phone(510, 90, 230, 430, G(625, 290, 1.5, file(0, 0)))
    b += waves(312, 210, 0, 3, 1.3) + waves(488, 210, 180, 3, 1.3) + ar(320, 330, 478, 330, OK, 11, 24) + ar(478, 390, 320, 390, OK, 11, 24)
    save("two-phones-share-files", 800, 600, b + name(400, 70, "Bluetooth", size=44))
def shared():                # one printer and one internet connection for everybody
    b = link(110, 120, 270, 250) + link(110, 420, 270, 280) + link(400, 90, 280, 250) + link(270, 265, 620, 265) + link(650, 300, 650, 440) + link(450, 265, 450, 440) + ar(620, 170, 620, 140, "#0369a1", 8, 18)
    b += G(110, 125, 1, client()) + G(110, 430, 1, client()) + G(400, 90, 1, client()) + G(270, 265, 1.05, switch()) + G(620, 265, 1.05, router()) + G(450, 455, 1.1, printer()) + G(650, 460, .9, server()) + G(620, 80, 1, cloud(230, ("Internet",), "#e0f2fe", 38))
    save("sharing-a-printer", 800, 600, b + lab(300, 345, "Switch") + lab(744, 262, "Router") + lab(400, 560, "Shared printer") + lab(650, 565, "Server") + lab(110, 210, "PC") + lab(110, 520, "PC"))
def cut():                   # a damaged network cable
    cols = ("#f97316", "#16a34a", "#2563eb", "#92400e")
    side = lambda s: P(f"M{s*400} 0 H{s*78}", s=INK, sw=92) + P(f"M{s*400} 0 H{s*78}", s="#9ca3af", sw=82) + P(f"M{s*400} -22 H{s*90}", s="#d1d5db", sw=10)
    wires = "".join(P(f"M{s*84} {-27 + i*18} Q{s*56} {-34 + i*20} {s*(30 - (i % 2)*10)} {-46 + i*30}", s=INK, sw=13) + P(f"M{s*84} {-27 + i*18} Q{s*56} {-34 + i*20} {s*(30 - (i % 2)*10)} {-46 + i*30}", s=c, sw=8) for s in (-1, 1) for i, c in enumerate(cols))
    b = B(0, 0, 800, 600, "#fef3c7") + G(400, 250, 1, wires + side(-1) + side(1)) + C(400, 250, 148, "none", BAD, 11)
    save("damaged-cable", 800, 600, b + G(130, 490, 1.1, client()) + G(670, 490, 1.1, client()) + name(400, 480, "No data", "gets through", size=46, col="#991b1b"))
def virus_found():
    s = B(150, 60, 500, 320, "#0b1220") + G(270, 218, 1.7, virus()) + name(498, 200, "Virus", "detected!", size=54, col="#fca5a5")
    save("virus-detected", 800, 600, B(0, 0, 800, 600, "#fee2e2") + big_screen(150, 60, 500, 320, s) + R(170, 490, 460, 66, "#374151", 8, INK, 4) + "".join(P(f"M190 {508 + i*15} H610", s="#9ca3af", sw=6) for i in range(3)))
if __name__ == "__main__":
    for f in (devices, phones, shared, cut, virus_found): f()
