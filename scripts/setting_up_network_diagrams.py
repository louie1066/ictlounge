"""Draws the Setting up a Small Network lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/setting_up_network_diagrams.py"""
from unit_4_drawings import *
save = saver("setupnetwork")

def home_net():
    b = link(130, 240, 460, 240, WIRE, 8) + link(460, 240, 460, 440, WIRE, 8) + G(120, 230, 1, cloud(230, ("Internet",), "#e0f2fe", 38)) + R(252, 185, 110, 110, "#fde68a", 10, INK, 5) + name(307, 254, "ISP", size=42)
    b += G(460, 230, 1.2, router()) + G(460, 460, 1.2, client()) + waves(562, 196, -20, 3, 1.3) + waves(562, 270, 24, 3, 1.3) + G(712, 120, 1, laptop()) + G(712, 360, .95, phone())
    save("small-home-network", 800, 600, b + name(460, 118, "Router", size=38) + name(460, 562, "Desktop PC", size=36) + name(712, 210, "Laptop") + name(712, 466, "Phone"))
def cables():                # what plugs into the back of the router
    b = P("M80 210 V40 M720 210 V40", s=INK, sw=30) + P("M80 210 V40 M720 210 V40", s="#4b5563", sw=20) + R(40, 180, 720, 130, "#1f2937", 16, INK, 6)
    x = [120, 260, 440, 640]; col = ["#2563eb", "#2563eb", "#ea580c", "#111827"]
    b += "".join(P(f"M{a} 250 V{430 if i else 430}", s=INK, sw=17) + P(f"M{a} 250 V430", s=c, sw=11) + G(a, 238, 2.6, port(0, 0)) for i, (a, c) in enumerate(zip(x, col)))
    b += G(120, 450, .95, client()) + G(262, 450, 1, printer()) + R(396, 400, 88, 100, "#f8fafc", 6, INK, 4) + R(424, 432, 32, 32, "#0b1220", 3) + R(596, 400, 88, 100, "#f8fafc", 6, INK, 4) + "".join(C(cx, cy, 6, INK) for cx, cy in ((640, 430), (624, 462), (656, 462)))
    for i, (a, t) in enumerate(zip(x, ("PC", "Printer", "Phone line", "Power"))): b += num(a, 350, i + 1, 24) + name(a, 556, t, size=36)
    save("plugging-in-the-router", 800, 600, b + name(400, 126, "Back of the router", size=42))
def wall():
    b = B(0, 0, 800, 600, "#dbeafe") + G(130, 300, 1.6, client()) + G(690, 300, 1.7, globe(54, -20, 25)) + G(300, 70, 1, bricks(130, 440)) + P("M225 220 H300", s=OK, sw=14) + ar(430, 220, 582, 220, OK, 14, 30) + ar(582, 380, 440, 380, BAD, 14, 30) + G(365, 380, 1.1, cross())
    save("firewall", 800, 600, b + name(130, 450, "Your", "computer", size=38) + name(690, 450, "Internet", size=38) + name(365, 564, "Firewall", size=46) + name(515, 190, "Safe data", size=34, col="#166534") + name(515, 440, "Threats", size=34, col="#991b1b"))
def antivirus():
    b = B(0, 0, 800, 600, "#dcfce7") + G(200, 300, 1.9, client()) + G(420, 300, 2.1, shield()) + G(650, 130, 1, virus()) + G(710, 310, .9, virus()) + G(640, 480, 1, virus()) + name(200, 460, "Safe", size=44, col="#166534") + name(420, 500, "Antivirus", size=46)
    save("antivirus-shield", 800, 600, b)
def isp():
    b = G(400, 80, 1.15, client()) + ar(400, 148, 400, 206, "#be185d", 9, 22) + R(210, 214, 380, 130, "#fce7f3", 22, "#be185d", 7) + name(400, 300, "ISP", size=62, col="#9d174d") + P("M400 348 V390 M130 430 V390 H670 V430 M400 390 V430", s="#be185d", sw=8)
    b += G(130, 480, .8, world_wide()) + G(400, 480, 1, mail()) + G(670, 484, .9, telephone("#be185d"))
    save("what-an-isp-provides", 800, 600, b + name(130, 574, "Websites", size=38) + name(400, 574, "Email", size=38) + name(670, 574, "Calls", size=38))
def settings():
    s = B(90, 40, 620, 420, "#ffffff") + B(90, 40, 620, 66, "#4c1d95") + T(114, 87, "Router set-up", 40, "#ffffff", True) + B(90, 106, 176, 354, "#ede9fe") + "".join(T(106, 156 + i*56, t, 32, INK, i == 0) for i, t in enumerate(("Internet", "Wi-Fi", "Security", "Devices")))
    s += T(290, 160, "ISP login", 34, INK, True) + field(290, 174, 392, 56, "sam@my-isp", 34) + T(290, 276, "ISP password", 34, INK, True) + field(290, 290, 392, 56, 10, dots=True) + button(522, 378, 160, 60, "Save", OK, 36)
    save("router-set-up-page", 800, 600, big_screen(90, 40, 620, 420, s))
def browser():
    bar_ = R(140, 68, 440, 44, "#ffffff", 22, "#64748b", 3) + G(166, 92, .32, lock()) + T(188, 101, "www.example.com", 30)
    s = B(90, 40, 620, 420, "#ffffff") + B(90, 40, 620, 98, "#cbd5e1") + P("M124 78 L108 90 L124 102", s=INK, sw=5) + bar_ + G(640, 90, .55, magnifier(34)) + G(200, 260, 1.5, world_wide()) + name(490, 220, "Web browser", size=48) + "".join(P(f"M330 {262 + i*36} H{650 - i*60}", s="#94a3b8", sw=9) for i in range(3)) + button(330, 376, 190, 60, "Search", "#1d5f8a", 34)
    save("web-browser", 800, 600, big_screen(90, 40, 620, 420, s))
def complete():
    b = link(130, 280, 780, 280, WIRE, 8) + link(780, 280, 680, 500, WIRE, 8) + link(780, 280, 920, 500, WIRE, 8) + G(150, 270, 1.15, cloud(240, ("Internet",), "#e0f2fe", 40)) + G(430, 270, 1.35, server()) + G(780, 262, 1.6, router()) + G(670, 500, 1.2, client()) + G(930, 500, 1.2, printer())
    b += waves(900, 190, -26, 4, 1.4) + waves(910, 290, 14, 4, 1.4) + G(1110, 120, 1.25, laptop()) + G(1090, 350, 1.05, phone())
    save("completed-network", 1240, 640, b + name(420, 408, "Internet service", "provider (ISP)", size=34) + name(780, 118, "Router", size=40) + name(670, 610, "Desktop PC", size=36) + name(930, 610, "Printer", size=36) + name(1110, 226, "Laptop", size=36) + name(1090, 464, "Phone", size=36))
if __name__ == "__main__":
    for f in (home_net, cables, wall, antivirus, isp, settings, browser, complete): f()
