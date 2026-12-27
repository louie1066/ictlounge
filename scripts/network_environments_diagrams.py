"""Draws the Network Environments lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/network_environments_diagrams.py"""
from unit_4_drawings import *
save = saver("netenvironments")

def outside():               # an intranet behind a firewall, joined to the internet
    b = C(565, 285, 235, "#dcfce7", OK, 7) + link(110, 120, 190, 290) + link(110, 480, 190, 310) + link(200, 300, 590, 300) + "".join(link(590, 300, x, y) for x, y in ((590, 170), (510, 420), (680, 400)))
    b += G(110, 100, .95, client()) + G(110, 490, .95, client()) + G(150, 300, 1, cloud(230, ("Internet",), "#e0f2fe", 38)) + G(410, 300, .72, firewall(110, 200)) + G(590, 170, .8, server()) + G(520, 415, .85, client()) + G(680, 395, .85, client()) + G(590, 300, .8, switch())
    save("intranet-and-internet", 800, 600, b + lab(430, 212, "Firewall", halo="#dcfce7") + name(565, 575, "Intranet", size=44, col="#166534"))
def world_net():             # devices all over the world joined together
    pts = [(-150, -120), (-40, -190), (120, -150), (190, -20), (120, 120), (-60, 40), (-190, 40), (-60, 170), (40, -50)]
    pairs = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0), (5, 7), (4, 7), (8, 2), (8, 5), (8, 1), (8, 3), (0, 5)]
    net = "".join(P(f"M{pts[a][0]} {pts[a][1]} Q{(pts[a][0] + pts[c][0])*.62:.0f} {(pts[a][1] + pts[c][1])*.62:.0f} {pts[c][0]} {pts[c][1]}", s="#fef08a", sw=5) for a, c in pairs) + "".join(C(x, y, 12, "#ffffff", "#ca8a04", 5) for x, y in pts)
    b = B(0, 0, 800, 600, "#0f2a4a") + G(400, 300, 1, globe(250, -30, 25, "#2563eb", "#4ade80") + net) + G(90, 110, .95, client()) + G(710, 110, .95, laptop()) + G(80, 480, .95, phone()) + G(710, 480, .95, tablet())
    save("devices-around-the-world", 800, 600, b + P("M140 140 L250 180 M650 140 L524 144 M120 460 L210 344 M665 455 L524 424", s="#fef08a", sw=5))
def email():
    b = G(400, 300, 1, cloud(430, (), "#e0f2fe")) + name(400, 310, "Internet", size=44)
    b += G(110, 130, 1.15, laptop()) + G(690, 130, 1.15, laptop()) + G(110, 440, .95, server()) + G(690, 440, .95, server())
    b += ar(110, 212, 110, 362, OK, 10, 24) + ar(180, 440, 620, 440, BAD, 10, 24) + ar(690, 362, 690, 212, OK, 10, 24) + G(110, 285, .8, mail("#fef9c3")) + G(400, 440, 1, mail("#fef9c3")) + G(690, 285, .8, mail("#fef9c3"))
    save("sending-an-email", 800, 600, b + name(120, 40, "You", size=38) + name(690, 40, "Your friend", size=38) + name(140, 545, "Your email", "provider") + name(660, 545, "Their email", "provider"))
def connect():
    b = P("M130 200 H640", s=WIRE, sw=8) + G(110, 190, 1.2, client()) + G(330, 185, 1, router()) + R(455, 145, 130, 110, "#fde68a", 10, INK, 5) + name(520, 216, "ISP", size=46) + G(690, 200, 1.6, globe(54, -20, 25))
    b += name(110, 300, "Computer") + name(330, 270, "Router") + name(690, 330, "Internet")
    for i, (t, x) in enumerate((("1", 110), ("2", 330), ("3", 520))): b += num(x, 84 if i else 84, t, 30)
    b += tag(400, 455, 720, ["*1* A computer or device", "*2* A router or modem", "*3* An internet service provider"], 40, "#fef3c7")
    save("connecting-to-the-internet", 800, 600, b)
def isp_login():
    s = B(110, 40, 580, 400, "#ffffff") + B(110, 40, 580, 64, "#1d5f8a") + T(134, 85, "Router settings", 38, "#ffffff", True) + T(140, 156, "Username", 36, INK, True) + field(140, 172, 520, 58, "sam@my-isp", 36) + T(140, 278, "Password", 36, INK, True) + field(140, 294, 520, 58, 11, dots=True) + button(480, 370, 180, 56, "Connect", OK, 34)
    save("isp-login", 800, 600, big_screen(110, 40, 580, 400, s))
def private():               # labelled intranet
    b = C(400, 330, 292, "#dcfce7", "#1d4ed8", 16) + "".join(link(x, y, 400, 330) for x, y in ((260, 170), (190, 340), (290, 500), (520, 490))) + C(400, 330, 20, OK, INK, 4)
    b += "".join(G(x, y, 1, client()) for x, y in ((260, 170), (190, 340), (290, 500), (530, 490))) + G(560, 260, 1.7, lock("#fbbf24")) + name(560, 372, "Private", size=36)
    b += G(330, 250, .6, mail()) + G(300, 334, .55, page()) + G(345, 415, .8, folder(0, 0)) + G(462, 410, .6, mail())
    b += G(990, 150, 1.8, globe(54, 20, 25)) + name(990, 292, "Internet", size=40) + ar(880, 190, 706, 250, BAD, 14, 30) + ar(706, 330, 880, 270, BAD, 14, 30) + G(792, 220, .75, cross()) + G(792, 300, .75, cross())
    b += tag(945, 500, 430, ["The intranet can do many", "of the same jobs as the", "internet, but *people outside*", "*cannot connect to it*."], 30)
    save("private-intranet", 1180, 690, name(400, 40, "Private intranet", size=38) + G(0, 44, 1, b))
def features():
    b = B(0, 0, 800, 600, "#e0f2fe") + big_laptop(240, 270, 320, 200, B(240, 270, 320, 200, "#1d5f8a") + name(400, 384, "Intranet", size=48, col="#ffffff"))
    for x, y, c, a in ((100, 130, "#fde68a", G(0, 0, .95, mail())), (260, 90, "#fecaca", G(0, 0, 1.05, folder(0, 4))), (400, 140, "#bbf7d0", G(0, 0, .8, world_wide())), (545, 90, "#ddd6fe", G(0, 0, .75, page())), (700, 130, "#fed7aa", G(0, 6, .75, people()) + "")):
        b += C(x, y, 68, c, INK, 5) + G(x, y, 1, a)
    save("intranet-features", 800, 600, b)
def school():
    s = B(90, 40, 620, 420, "#f1f5f9") + B(90, 40, 620, 74, "#1e3a8a") + T(114, 92, "My School", 42, "#ffffff", True) + G(660, 77, .5, people("#f59e0b"))
    cards = [("Lessons", "#dbeafe", page()), ("Homework", "#dcfce7", G(0, 0, .95, sheet())), ("Courses", "#fef3c7", slide()), ("News", "#fee2e2", P("M-40 -10 L20 -36 V36 L-40 12 Z", "#dc2626", INK, 4) + R(-50, -12, 16, 28, "#f8fafc", 3, INK, 3) + P("M30 -16 Q46 0 30 18", s=INK, sw=5))]
    for i, (t, c, a) in enumerate(cards):
        x, y = 112 + (i % 2)*296, 132 + (i//2)*162; s += R(x, y, 278, 148, c, 10, "#64748b", 3) + G(x + 139, y + 54, .85, a) + mid(x + 139, y + 136, t, 36, INK, True)
    save("school-intranet", 800, 600, big_screen(90, 40, 620, 420, s))
def login():
    b = B(0, 0, 800, 600, "#7dd3fc") + win(90, 110, 620, 390, "School intranet", "#1e3a5f") + G(190, 300, 1.7, lock()) + T(310, 226, "Username", 34, INK, True) + field(310, 238, 370, 56, "sam.lee", 34) + T(310, 336, "Password", 34, INK, True) + field(310, 348, 370, 56, 8, dots=True) + button(520, 424, 160, 56, "Log in", OK, 34)
    save("intranet-login", 800, 600, b)
def circles():
    b = C(400, 300, 292, "#fee2e2", INK, 5) + C(400, 330, 208, "#fef3c7", INK, 5) + C(400, 372, 112, "#bbf7d0", INK, 5)
    b += name(400, 62, "Internet", size=46, col="#991b1b") + name(400, 102, "everyone", size=34) + name(400, 176, "Extranet", size=46, col="#92400e") + name(400, 216, "customers, suppliers", size=30) + name(400, 250, "and partners", size=30) + name(400, 362, "Intranet", size=44, col="#166534") + name(400, 402, "workers", "only", size=32)
    save("internet-extranet-intranet", 800, 600, b)
if __name__ == "__main__":
    for f in (outside, world_net, email, connect, isp_login, private, features, school, login, circles): f()
