"""Draws the Types of Computer Networks lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/types_of_networks_diagrams.py"""
from unit_4_drawings import *
save = saver("nettypes")

def joined():
    b = link(400, 160, 180, 440, WIFI, 9) + link(400, 160, 620, 440, WIFI, 9) + link(180, 440, 620, 440, WIFI, 9)
    save("computers-joined-together", 800, 600, b + G(400, 150, 1.8, client()) + G(180, 430, 1.8, client()) + G(620, 430, 1.8, client()))
def lan(): save("lan", 800, 600, star(switch, "Switch or hub", key=link(282, 553, 352, 553) + T(370, 565, "= cable", 34, INK, True)))
def wlan(): save("wlan", 800, 600, star(router, "Router", True, key=waves(284, 553, 0, 3, .95) + T(350, 565, "= Wi-Fi signal", 34, INK, True)))
def office():                # a LAN inside one building
    b = B(0, 0, 800, 600, "#e0f2fe") + B(0, 548, 800, 52, "#86c99a") + R(90, 90, 620, 460, "#ffffff", 0, INK, 9) + P("M60 94 H740", s=INK, sw=18) + P("M90 318 H710 M400 94 V318", s=INK, sw=8)
    b += P("M250 270 V296 H560 V270 M400 296 V430 M250 430 H550", s=BAD, sw=7)
    b += "".join(G(x, y, 1.35, a) for x, y, a in ((240, 205, client()), (560, 205, client()), (200, 440, client()), (400, 436, switch()), (605, 440, server())))
    save("lan-in-one-building", 800, 600, b + name(400, 70, "One building = one LAN", size=42))
def manager():               # a network manager's screen
    s = B(110, 50, 580, 370, "#f8fafc") + B(110, 50, 580, 56, "#1e3a5f") + T(130, 90, "Network manager", 36, "#ffffff", True)
    for i, (t, ok) in enumerate((("PC 1", 1), ("PC 2", 1), ("PC 3", 0), ("Printer", 1))):
        s += C(142, 142 + i*66 + 4, 14, OK if ok else BAD, INK, 2) + T(170, 158 + i*66, t, 34) + T(300, 158 + i*66, "Working" if ok else "Problem", 34, "#166534" if ok else "#991b1b", True)
    s += "".join(B(500 + i*42, 390 - h, 30, h, c, 2) for i, (h, c) in enumerate(((90, WIFI), (150, WIFI), (210, BAD), (120, WIFI)))) + P("M490 392 H674", s=INK, sw=4) + name(580, 150, "Data used", size=32)
    save("network-manager-screen", 800, 600, big_screen(110, 50, 580, 370, s))
def dead(): save("wireless-dead-zone", 800, 600, B(0, 0, 800, 600, "#e0f2fe") + home())
def wifi_home():             # Wi-Fi devices around a home
    b = B(0, 0, 800, 600, "#e0f2fe") + P("M90 210 V560 H710 V210 L400 40 Z", "#fffbeb", INK, 9) + P("M50 236 L400 40 L750 236", s="#b45309", sw=22) + P("M90 380 H710", s=INK, sw=8)
    b += G(400, 300, 1.15, router(True)) + G(195, 292, 1.1, laptop()) + G(610, 288, 1.1, tablet()) + G(190, 478, 1, phone()) + G(610, 482, 1.1, printer())
    b += R(318, 418, 164, 100, "#1f2933", 6, INK, 3) + R(328, 428, 144, 80, "#7dd3fc", 2) + R(380, 518, 40, 14, "#6b7280", 2)
    save("wi-fi-devices-at-home", 800, 600, b)
def wan():                   # three LANs joined across the world
    m, h = world(1500, "#f1f9ff", "#cfe3d6"); a, c, d = (160, 170), (610, 140), (240, 450)
    ring = lambda x, y, n: C(x, y, 122, "#bbf7d0", OK, 5) + name(x, y - 74, n, size=36) + G(x - 56, y - 16, .75, client()) + G(x + 56, y - 16, .75, client()) + G(x, y + 60, .75, switch())
    b = G(-250, 0, 1, m) + link(*a, *c, WIFI, 9) + link(*a, *d, WIFI, 9) + link(*d, 460, 470, WIFI, 9) + link(*c, 610, 330, WIFI, 9)
    b += ring(*a, "LAN 1") + ring(*c, "LAN 2") + ring(*d, "LAN 3") + G(470, 440, 1, dish()) + G(610, 325, 1, dish()) + G(700, 480, 1.05, satellite()) + waves(520, 420, 14, 3, 1.3) + waves(648, 335, 60, 3, 1.3) + lab(680, 570, "Satellite", size=36)
    save("wan", 800, 600, b, "#f1f9ff")
def slow():
    b = B(0, 0, 800, 600, "#f3e8ff") + bar(80, 330, 640, 90, .36, "#22c55e") + name(400, 490, "36% complete", size=52)
    clock = C(0, 0, 92, "#ffffff", INK, 9) + "".join(turn(a, P("M0 -80 V-66", s=INK, sw=6)) for a in range(0, 360, 30)) + P("M0 0 V-54 M0 0 L38 22", s=BAD, sw=9) + C(0, 0, 8, INK)
    save("slow-file-transfer", 800, 600, b + G(200, 190, 1, clock) + G(400, 200, 1.4, file(0, 0)) + ar(470, 205, 560, 205, INK, 9, 22) + G(650, 200, 1.2, laptop()))
def risks():
    b = B(0, 0, 800, 600, "#0b1220") + binary_wall(800, 600)
    save("virus-and-hacker", 800, 600, b + R(70, 120, 660, 350, "#0b1220", 20, BAD, 7) + G(230, 270, 1.75, virus()) + G(565, 275, 1.6, hacker()) + name(230, 432, "Virus", size=44, col="#fca5a5") + name(565, 432, "Hacker", size=44, col="#fca5a5"))
if __name__ == "__main__":
    for f in (joined, lan, wlan, office, manager, dead, wifi_home, wan, slow, risks): f()
