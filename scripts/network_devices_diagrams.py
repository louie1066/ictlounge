"""Draws the Network Devices lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/network_devices_diagrams.py"""
from unit_4_drawings import *
from analogue_digital_diagrams import wave
save = saver("netdevices")

def hardware():              # a router joins a hub network and a switch network
    b = P("M400 90 H180 V230 M400 90 H620 V230", s=WIRE, sw=7) + "".join(link(cx, 270, cx + dx, 440) for cx in (180, 620) for dx in (-115, 0, 115))
    b += G(400, 100, 1.2, router()) + G(180, 250, 1.1, hub()) + G(620, 250, 1.1, switch()) + "".join(G(cx + dx, 460, .85, client()) for cx in (180, 620) for dx in (-115, 0, 115))
    save("router-hub-and-switch", 800, 600, b + name(400, 196, "Router", size=40) + lab(180, 330, "Hub", size=40) + lab(620, 330, "Switch", size=40) + name(180, 556, "Network 1", size=38) + name(620, 556, "Network 2", size=38))
def back():                  # the back of a router with its parts named
    b = P("M110 300 V60 M690 300 V60", s=INK, sw=34) + P("M110 300 V60 M690 300 V60", s="#4b5563", sw=24) + R(70, 270, 660, 180, "#1f2937", 18, INK, 6) + C(160, 370, 13, "#0b1220", "#cbd5e1", 4) + G(262, 366, 3, port(0, 0)) + R(338, 324, 280, 84, "#1d4ed8", 6, "#93c5fd", 4) + "".join(G(377 + i*67, 366, 2.5, port(0, 0)) for i in range(4)) + C(672, 366, 20, "#0b1220", "#cbd5e1", 5)
    for x, y, w, ls, x2, y2 in ((160, 60, 150, ("Reset", "button"), 160, 352), (330, 170, 190, ("WAN port",), 262, 334), (490, 60, 200, ("LAN ports",), 478, 322), (640, 170, 150, ("Power",), 672, 344)):
        b += lead(x, y, x2, y2) + tag(x, y, w, [f"*{t}*" for t in ls], 36)
    save("router-back", 800, 600, b + name(400, 520, "The back of a router", size=42))
def share():
    b = "".join(link(x, y, 330, 400) for x, y in ((100, 330), (190, 130), (400, 120), (600, 180))) + link(330, 400, 640, 470) + "".join(G(x, y, 1.1, a) for x, y, a in ((100, 330, client()), (190, 130, client()), (400, 110, client()), (610, 170, laptop())))
    save("sharing-the-internet", 800, 600, b + G(330, 400, 1.3, router()) + name(330, 510, "Router", size=40) + G(650, 460, 1, cloud(260, ("Internet",), "#e0f2fe", 42)))
def two_lans():
    def side(x, t): return C(x, 250, 222, "#dcfce7", OK, 5) + tag(x, 34, 330, [f"*{t}*"], 34, "#fef9c3") + "".join(link(x, 256, x + dx, y) for dx, y in ((-70, 130), (70, 130), (-150, 270), (110, 380))) + G(x, 250, .95, switch()) + G(x - 75, 130, .85, client()) + G(x + 75, 130, .85, client()) + G(x - 140, 290, .8, printer()) + G(x + 105, 380, .72, server()) + lab(x - 30, 322, "Switch", size=30, halo="#dcfce7") + name(x - 138, 368, "Printer", size=28)
    b = link(250, 256, 580, 520) + link(910, 256, 580, 520) + link(580, 520, 210, 570) + side(250, "LAN 1: Sales") + side(910, "LAN 2: Accounts") + G(580, 500, 1.3, router()) + name(580, 606, "Router", size=38) + G(190, 580, 1, cloud(240, ("Internet",), "#e0f2fe", 40))
    save("router-joins-two-lans", 1160, 690, b + tag(925, 590, 440, ["The router *joins both LANs*", "and lets them share *one*", "*internet connection*."], 31))
def routes():                # many possible paths
    n = [(230, 300), (330, 130), (500, 110), (400, 300), (330, 470), (500, 490), (580, 300)]
    e = [(0, 1), (0, 3), (0, 4), (1, 2), (1, 3), (2, 3), (2, 6), (3, 6), (3, 5), (4, 3), (4, 5), (5, 6)]; best = [(0, 3), (3, 6)]
    b = "".join(link(*n[a], *n[c], OK if (a, c) in best else "#94a3b8", 13 if (a, c) in best else 6) for a, c in e) + link(80, 300, 230, 300, OK, 13) + link(580, 300, 720, 300, OK, 13)
    b += "".join(C(x, y, 58, "#fef3c7", INK, 5) + mid(x, y + 10, "Router", 29, INK, True) for x, y in n) + G(80, 300, 1.05, laptop()) + G(720, 300, .95, server())
    save("packets-choose-a-route", 800, 600, b + name(82, 400, "You") + name(722, 410, "Website") + name(400, 586, "Green = the fastest route", size=38, col="#166534"))
def packets():               # split, send, put back together
    b = name(300, 44, "Sending device", size=40, col="#991b1b") + G(300, 128, 1.3, file(0, 0)) + T(360, 140, "The file", 34, INK, True)
    b += "".join(ar(300, 184, 90 + i*140, 262, WIFI, 6, 18) + R(28 + i*140, 270, 124, 104, ("#fecaca", "#fde68a", "#bbf7d0", "#bfdbfe")[i], 8, INK, 4) + name(90 + i*140, 314, "Packet", str(i + 1), size=28) for i in range(4))
    b += "".join(ar(90 + i*140, 378, 90 + i*140, 420, WIFI, 6, 16) for i in range(4)) + R(40, 428, 520, 84, "#e0f2fe", 12, INK, 4) + name(300, 483, "Network (such as the internet)", size=33) + ar(300, 516, 300, 570, WIFI, 9, 22)
    save("data-packets", 600, 780, b + G(300, 622, 1.3, file(0, 0)) + name(300, 700, "The file, put back together", size=36) + name(300, 752, "Receiving device", size=40, col="#991b1b"))
def packet():                # the parts of one packet
    b = name(400, 56, "One data packet", size=44) + R(50, 90, 230, 130, "#bfdbfe", 0, INK, 5) + R(280, 90, 340, 130, "#bbf7d0", 0, INK, 5) + R(620, 90, 130, 130, "#e5e7eb", 0, INK, 5) + name(165, 168, "Header", size=40) + name(450, 168, "Payload", size=40) + name(685, 166, "Trailer", size=32)
    b += ar(165, 224, 165, 290, INK, 7, 20) + ar(500, 224, 560, 290, INK, 7, 20) + R(24, 296, 372, 270, "#eff6ff", 10, "#1d4ed8", 5) + R(420, 296, 356, 270, "#f0fdf4", 10, OK, 5)
    b += para(210, 346, ["Where it is from", "*Where it is going*", "*(the IP address)*", "Packet number"], 35, 58) + para(598, 382, ["*The data that*", "*is being sent*"], 38, 50) + G(598, 492, 1.1, file(0, 0))
    save("packet-parts", 800, 600, b)
def hops():
    w = 1200; m, h = world(w, "#e0f2fe", "#a7d3b3"); us, uk, au = at(w, -98, 40), at(w, -1, 53), at(w, 140, -28)
    def stop(p, n, ip, dx=0, dy=-128): return tag(p[0] + dx, p[1] + dy, 290, [f"*{n}*", ip], 34, "#ffffff")
    b = m + ar(us[0] + 40, us[1] - 8, uk[0] - 56, uk[1] + 6, BAD, 14, 34) + ar(uk[0] + 42, uk[1] + 22, au[0] - 56, au[1] - 22, BAD, 14, 34) + G(*us, .95, client()) + G(*uk, .95, client()) + G(*au, .95, client())
    save("three-hops", w, round(h) + 66, b + stop(us, "Hop 1: USA", "168.99.0.0", -20, 128) + stop(uk, "Hop 2: UK", "80.247.16.0", 245, -36) + stop(au, "Hop 3: Australia", "110.33.122.75", -20, 112), "#e0f2fe")
def ip_types():
    b = R(20, 20, 560, 220, "#ffedd5", 14, "#c2410c", 5) + name(300, 70, "Public IP address", size=42) + G(130, 160, 1.1, router(True)) + T(270, 172, "202.86.188.147", 38, "#9a3412", True) + R(20, 264, 560, 516, "#ede9fe", 14, "#6d28d9", 5) + name(300, 318, "Private IP addresses", size=42)
    for i, (a, t, ip) in enumerate(((client(), "Desktop PC", "2"), (laptop(), "Laptop", "3"), (printer(), "Printer", "4"))): b += G(120, 402 + i*140, 1, a) + T(230, 388 + i*140, t, 34) + T(230, 432 + i*140, f"192.168.0.{ip}", 40, "#5b21b6", True)
    save("public-private-addresses", 600, 800, b)
def ip_devices():
    p = lambda x, y, t, pub=False: R(x - 132, y - 25, 264, 50, "#ffedd5" if pub else "#ede9fe", 8, "#c2410c" if pub else "#6d28d9", 4) + mid(x, y + 12, t, 34, INK, True)
    b = "".join(link(x, y, 560, 370) for x, y in ((210, 340), (900, 130), (930, 370), (820, 610))) + waves(545, 262, -90, 3, 1.4) + waves(450, 440, 125, 4, 1.4)
    b += G(170, 340, 1, cloud(280, ("Internet",), "#e0f2fe", 42)) + G(560, 360, 1.4, router()) + G(540, 74, 1, laptop()) + G(900, 84, 1, client()) + G(960, 350, 1.05, printer()) + G(330, 570, .9, phone()) + G(820, 590, 1, client())
    b += p(600, 460, "202.86.188.84", True) + p(540, 160, "192.168.0.101") + p(900, 172, "192.168.0.104") + p(960, 444, "192.168.0.11") + p(330, 675, "192.168.0.100") + p(820, 678, "192.168.0.10") + p(150, 60, "Public IP", True) + p(150, 130, "Private IP")
    save("ip-addresses-on-a-network", 1110, 720, b)
def table():
    b = B(0, 0, 800, 600, "#e2e8f0") + G(120, 90, 1.05, router()) + name(470, 84, "Routing table", size=54) + name(470, 130, "(inside the router)", size=32)
    rows = [("To this network", "Send it to"), ("80.247.16.0", "Router A"), ("110.33.122.0", "Router B"), ("168.99.0.0", "Router C"), ("192.168.0.0", "This network"), ("All others", "The ISP")]
    for i, (a, c) in enumerate(rows): b += R(30, 162 + i*68, 400, 68, "#1e3a5f" if not i else "#ffffff", 0, INK, 3) + R(430, 162 + i*68, 340, 68, "#1e3a5f" if not i else "#ffffff", 0, INK, 3) + T(50, 209 + i*68, a, 38, "#ffffff" if not i else INK, not i) + T(450, 209 + i*68, c, 38, "#ffffff" if not i else INK, not i)
    save("routing-table", 800, 600, b)
def wired():
    b = G(480, 330, 2.1, nic()) + G(170, 334 - 8, 1.05, plug()) + lead(330, 150, 290, 312) + tag(330, 120, 270, ["*Network port*"], 36) + lead(130, 480, 110, 340) + tag(150, 510, 270, ["*Network cable*"], 36)
    save("wired-network-card", 800, 600, b)
def unwired():
    b = G(420, 390, 2.1, nic(True)) + waves(255, 170, 0, 4, 1.8) + waves(180, 170, 180, 3, 1.8) + lead(520, 120, 232, 190) + tag(590, 90, 380, ["*The antenna* sends and", "receives Wi-Fi signals"], 34)
    save("wireless-network-card", 800, 600, b)
def nic_lan(): save("wired-cards-on-a-lan", 800, 600, star(switch, "Switch", False, True, key=T(275, 564, "Wired card + cable", 33, INK, True)))
def nic_wlan(): save("wireless-cards-on-a-wlan", 800, 600, star(router, "Wireless router", True, True, key=T(275, 564, "Wireless card + Wi-Fi", 30, INK, True)))
def flow(name_, box, label, targets, notes, mac=False):   # where the data goes when the server sends it
    pos = {"Server": (150, 200), "Printer": (170, 540), "Client 1": (560, 110), "Client 2": (950, 170), "Client 3": (960, 450)}; art = {"Server": server, "Printer": printer}; cx, cy = 560, 390
    b = "".join(link(*p, cx, cy, "#94a3b8", 6) for p in pos.values())
    for t in ["Server"] + targets:
        (x1, y1), (x2, y2) = (pos[t], (cx, cy)) if t == "Server" else ((cx, cy), pos[t]); d = ((x2 - x1)**2 + (y2 - y1)**2)**.5; ux, uy = (x2 - x1)/d, (y2 - y1)/d; f, g = (95, 118) if t == "Server" else (118 if t != "Client 1" else 78, 90 if t != "Client 1" else 92)
        L = d - f - g; a = degrees(atan2(uy, ux)); mx, my = x1 + ux*(f + L/2), y1 + uy*(f + L/2); flip = abs(a) > 90
        b += block(round(mx), round(my), round(L), 74, "#86efac", a=round(a, 1)) + (f'<g transform="translate({mx:.0f} {my:.0f}) rotate({a - 180 if flip else a:.1f})">' + mid(10 if flip else -10, 12, "Data" if t != "Server" or not mac else "Data for 003", 34 if L > 200 or t != "Server" else 30, INK, True) + "</g>" if L > 95 else "")
    for i, (t, (x, y)) in enumerate(pos.items()):
        b += G(x, y, 1.15, art.get(t, client)()) + lab(x + (150 if t == "Client 1" else 0), y + (20 if t == "Client 1" else 112 if t == "Server" else 104), t, size=36)
        if mac: b += C(x - (0 if t == "Server" else 86), y - (112 if t == "Server" else 52), 34, "#fbbf24", INK, 4) + mid(x - (0 if t == "Server" else 86), y - (100 if t == "Server" else 40), ("001", "005", "002", "003", "004")[i], 32, INK, True)
    save(name_, 1100, 760, b + G(cx, cy, 1.35, box()) + lab(cx, cy + 96, label, size=40) + notes)
def hub_net(): flow("hub-sends-to-everyone", hub, "Hub", ["Printer", "Client 1", "Client 2", "Client 3"], tag(720, 655, 700, ["A hub is *not intelligent*. It sends the data", "to *every device*, not just the right one."], 33))
def switch_net(): flow("switch-sends-to-one-device", switch, "Switch", ["Client 2"], tag(720, 655, 700, ["A switch is *intelligent*. It checks the MAC", "address and sends the data to *one device*."], 33) + C(80, 700, 28, "#fbbf24", INK, 4) + T(120, 712, "= MAC address", 32, INK, True), True)
def bridge_box():
    b = link(130, 290, 380, 290, WIRE, 10) + G(370, 290, 1.75, bridge()) + G(110, 290, 1.25, client()) + waves(515, 285, 0, 4, 1.4) + G(695, 290, 1.15, laptop())
    save("bridge", 800, 600, b + name(370, 170, "Bridge", size=54) + name(120, 410, "Wired", "network", size=40) + name(680, 410, "Wireless", "network", size=40), "#f5f3ff")
def bridged():
    b = R(20, 20, 1120, 520, "#ede9fe", 30, "#6d28d9", 6) + tag(580, 66, 300, ["*One single LAN*"], 36, "#fef9c3")
    b += C(260, 290, 210, "#dcfce7", OK, 5) + C(900, 290, 210, "#dcfce7", OK, 5) + "".join(link(270, 300, x, y) for x, y in ((180, 170), (330, 160), (130, 330), (330, 420))) + P("M270 300 H480 V440 H680 V300 H890", s=WIRE, sw=7)
    b += G(180, 170, .85, client()) + G(335, 160, .85, client()) + G(130, 320, .8, printer()) + G(345, 410, .62, server()) + G(290, 300, .95, switch()) + G(870, 340, 1.05, router(True)) + G(790, 200, .85, client()) + G(910, 160, .85, laptop()) + G(1030, 240, .85, client()) + G(580, 440, 1.3, bridge()) + lab(580, 380, "Bridge", size=40, halo="#ede9fe")
    save("bridge-joins-two-networks", 1160, 680, b + name(215, 440, "Wired LAN", size=34) + name(900, 466, "Wireless LAN", size=34) + note(580, 610, 1100, ["A bridge *joins* a wired LAN and a wireless LAN to make *one single LAN*,", "so all the devices can share files, printers and other resources."], 31))
def modem_router():
    b = G(210, 330, 2.6, modem()) + G(540, 380, 2.1, router(True)) + P("M288 480 C330 540 420 540 440 478", s=WIFI, sw=10) + name(210, 90, "Modem", size=52) + name(540, 90, "Router", size=52)
    save("modem-and-router", 800, 600, b + name(210, 140, "joins the internet", size=32) + name(550, 140, "shares it with devices", size=32))
def line(name_, end, middle, words, mark, note_, tint):   # two devices joined by an old phone line
    b = G(120, 120, 1.5, end()) + G(780, 120, 1.5, end()) + link(220, 136, 680, 136, INK, 8) + middle + name(450, 200, words, size=38)
    save(name_, 900, 330, b + R(150, 236, 600, 76, tint, 10, INK, 3) + G(205, 274, .5, mark()) + name(480, 287, note_, size=36))
def voice(): line("voice-on-a-phone-line", telephone, wave(240, 82, 420, 30, 8, WIFI, 7), "Voice (analogue)", tick, "Phone lines carry this", "#dcfce7")
def no_digital(): line("digital-data-on-a-phone-line", client, name(450, 108, "011011 110011", size=46, col=WIFI) + G(262, 136, .6, cross()) + G(638, 136, .6, cross()), "Computer data (digital)", cross, "Phone lines cannot", "#fee2e2")
def between():
    b = P("M110 210 C110 420 220 430 330 420", s="#64748b", sw=12) + P("M430 430 C540 490 620 440 650 360", s=WIFI, sw=12) + R(50, 100, 120, 130, "#f8fafc", 8, INK, 5) + R(88, 150, 44, 44, "#0b1220", 3) + G(380, 400, 1.7, switch(3, "#374151")) + G(660, 230, 2, client())
    save("modem-between-phone-line-and-computer", 800, 600, b + name(130, 70, "Phone socket", size=38) + name(380, 506, "Modem", size=44) + name(120, 480, "Phone line", size=34) + name(120, 520, "(analogue)", size=34) + name(660, 510, "Network cable", size=34) + name(660, 550, "(digital)", size=34) + name(660, 80, "Computer", size=38))
def modems():
    def row(y, r):
        b = link(110, y, 340, y, WIRE, 7) + link(400, y, 820, y, WIRE, 7) + link(880, y, 1110, y, WIRE, 7) + G(90, y, 1.05, client()) + G(1130, y, 1.05, client())
        for x, a, c in ((370, "DAC", "ADC"), (850, "ADC", "DAC")): b += R(x - 62, y - 52, 124, 104, "#374151", 10, INK, 4) + C(x - 28, y - 14, 0, "#facc15") + R(x - 54, y - 42, 108, 40, "#facc15" if a == "DAC" else "#f87171", 5, INK, 3) + mid(x, y - 11, a, 32, INK, True) + R(x - 54, y + 4, 108, 40, "#f87171" if c == "ADC" else "#facc15", 5, INK, 3) + mid(x, y + 35, c, 32, INK, True) + name(x, y + 88, "Modem", size=34)
        return b + name(235, y - 22, "011011", size=36, col=WIFI) + name(985, y - 22, "011011", size=36, col=WIFI) + wave(450, y - 34, 320, 24, 7, WIFI, 6) + name(235, y + 46, "Digital", size=34) + name(985, y + 46, "Digital", size=34) + name(610, y + 46, "Analogue phone line", size=34)
    b = row(110, 0) + tag(610, 330, 1160, ["*DAC*: the sending modem changes *digital data into an analogue signal*, so it can go down the phone line.", "*ADC*: the receiving modem changes the *analogue signal back into digital data* for the computer."], 23)
    b = row(110, 0) + tag(310, 330, 580, ["*DAC*: changes digital data", "into an analogue signal, so it", "can go down the phone line."], 34, "#fef9c3") + tag(915, 330, 590, ["*ADC*: changes the analogue", "signal back into digital data", "for the computer to use."], 34, "#fee2e2")
    save("how-modems-work", 1220, 420, b)
if __name__ == "__main__":
    for f in (hardware, back, share, two_lans, routes, packets, packet, hops, ip_types, ip_devices, table, wired, unwired, nic_lan, nic_wlan, hub_net, switch_net, bridge_box, bridged, modem_router, voice, no_digital, between, modems): f()
