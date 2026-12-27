"""Draws the Wi-Fi and Bluetooth lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/wifi_bluetooth_diagrams.py"""
from unit_4_drawings import *
save = saver("wifibluetooth")

def no_wires():
    b = G(400, 300, 1.5, router()) + "".join(toward(400, 290, x, y, 122, 2 if y < 200 else 3, 1.5) for x, y in ((150, 130), (650, 130), (150, 470), (650, 470)))
    save("connecting-without-wires", 800, 600, b + G(130, 120, 1.4, laptop()) + G(670, 130, 1.5, client()) + G(130, 470, 1.3, phone()) + G(670, 470, 1.4, tablet()))
def hotspot():
    on = G(0, -18, .55, tick())
    b = C(400, 290, 108, "#1d4ed8", INK, 6) + G(400, 278, 1.5, wifi(1, "#ffffff")) + name(400, 446, "Wi-Fi hotspot", size=42)
    b += "" + toward(400, 290, 100, 290, 124, 3, 1.5) + toward(400, 290, 700, 290, 124, 3, 1.5) + G(400, 84, .95, phone(on)) + G(110, 290, 1.4, laptop(on)) + G(690, 290, 1.35, tablet(on))
    save("devices-at-a-hotspot", 800, 600, b + name(110, 416, "Connected", size=34, col="#166534") + name(690, 416, "Connected", size=34, col="#166534") + name(546, 90, "Connected", size=34, col="#166534"))
def bands():
    b = B(0, 0, 400, 600, "#fef3c7") + B(400, 0, 400, 600, "#dbeafe") + G(400, 270, 1.6, router()) + "".join(P(f"M{400 + s*(130 + k*42)} {180 - k*10} Q{400 + s*(162 + k*46)} 240 {400 + s*(130 + k*42)} {300 + k*10}", s=c, sw=9) for s, n, c in ((-1, 6, "#b45309"), (1, 3, WIFI)) for k in range(n))
    b += name(200, 84, "2.4 GHz", size=66, col="#92400e") + name(600, 84, "5 GHz", size=66, col="#1e40af") + name(200, 440, "Slower", size=48) + name(200, 500, "Longer range", size=48) + name(600, 440, "Faster", size=48) + name(600, 500, "Shorter range", size=48)
    save("two-wi-fi-frequencies", 800, 600, b)
def networks():
    s = B(90, 40, 620, 420, "#f8fafc") + B(90, 40, 620, 74, "#1e3a5f") + T(116, 92, "Wi-Fi networks", 42, "#ffffff", True) + on_switch(614, 57)
    for i, (n, sub) in enumerate((("Home_5G", "Connected, secured"), ("Home_2.4G", "Secured"), ("Cafe_Guest", "Open"))):
        y = 124 + i*110; s += R(104, y, 592, 102, "#dbeafe" if not i else "#ffffff", 8, "#94a3b8", 3) + G(162, y + 50, .9, wifi()) + T(226, y + 46, n, 40, INK, True) + T(226, y + 86, sub, 34, "#166534" if not i else "#475569") + (G(650, y + 50, .7, lock()) if i < 2 else "")
    save("wi-fi-network-names", 800, 600, big_screen(90, 40, 620, 420, s))
def key_entry():
    s = B(90, 40, 620, 420, "#f8fafc") + G(162, 112, 1.1, wifi()) + T(230, 110, "Home_5G", 44, INK, True) + T(230, 156, "Secured", 36, "#475569") + T(120, 236, "Enter the network password", 38, INK, True) + field(120, 256, 560, 70, 12, dots=True) + button(120, 356, 260, 72, "Join", OK, 40) + button(420, 356, 260, 72, "Cancel", "#cbd5e1", 40, INK) + G(640, 110, 1, lock())
    save("wi-fi-password", 800, 600, big_screen(90, 40, 620, 420, s))
def dead(): save("dead-zone", 800, 600, home(), "#fef9c3")
def personal():             # Bluetooth reaches about 10 metres
    b = "".join(E(400, 300, rx, ry, c, "#60a5fa", 4) for rx, ry, c in ((392, 288, "#eff6ff"), (290, 208, "#dbeafe"), (185, 130, "#bfdbfe"))) + C(400, 300, 74, WIFI, INK, 5) + name(400, 294, "Blue-", "tooth", size=36, col="#ffffff")
    b += "".join(G(x, y, s, a) for x, y, s, a in ((400, 86, 1, client()), (640, 160, 1, laptop()), (160, 160, 1, printer()), (170, 440, .85, phone()), (636, 446, .95, mouse()), (400, 500, 1, headset())))
    b += ar(330, 300, 30, 300, INK, 6, 18) + ar(470, 300, 770, 300, INK, 6, 18) + lab(170, 290, "10 metres", size=36, halo="#dbeafe") + lab(630, 290, "10 metres", size=36, halo="#dbeafe")
    save("bluetooth-range", 800, 600, b)
def snail():
    body = P("M-150 60 C-60 60 80 60 118 44 C150 26 150 -30 126 -50 C108 -62 88 -46 92 -26 C96 6 60 22 20 20 L-150 48 Z", "#fcd34d", INK, 6) + P("M118 -50 L108 -100 M134 -46 L148 -92", s=INK, sw=6) + C(108, -102, 7, INK) + C(149, -94, 7, INK) + C(128, -26, 5, INK) + P("M122 -8 Q134 -2 142 -12", s=INK, sw=4)
    shell = C(-20, -24, 72, "#d97706", INK, 7) + P("M-20 -24 C-2 -34 -2 -58 -24 -58 C-62 -54 -62 4 -20 10 C30 10 36 -48 6 -72", s="#78350f", sw=8)
    save("slow-loading", 800, 600, B(0, 0, 800, 600, "#f0f9ff") + G(360, 230, 1.4, body + shell) + bar(80, 330, 640, 100, .6, "#facc15") + name(400, 520, "Loading...", size=64))
def aes():
    b = B(0, 0, 800, 600, "#0f2a4a") + G(150, 300, 1.7, phone()) + G(650, 310, 1.7, laptop()) + P("M226 270 H400 M400 270 H530", s="#7dd3fc", sw=8) + P("M226 340 H530", s="#7dd3fc", sw=8) + G(370, 300, 2.1, lock())
    save("secure-bluetooth", 800, 600, b + name(400, 90, "Bluetooth with AES", size=50, col="#ffffff") + name(400, 540, "Data is scrambled as it travels", size=44, col="#ffffff"))
def scan():
    s = R(230, 80, 340, 60, "#e0f2fe", 0, "none", 0) + mid(400, 122, "Bluetooth", 38, INK, True) + T(250, 200, "Bluetooth", 34) + on_switch(476, 168) + P("M244 226 H556", s="#94a3b8", sw=3) + T(250, 272, "Devices found:", 32, "#475569", True)
    for i, (n, st) in enumerate((("Headset", "Connected"), ("Speaker", "Not paired"), ("Keyboard", "Not paired"))): s += T(250, 326 + i*78, n, 36, INK, True) + T(250, 360 + i*78, st, 30, "#166534" if not i else "#475569") + P(f"M244 {374 + i*78} H556", s="#cbd5e1", sw=3)
    save("bluetooth-settings", 800, 600, B(0, 0, 800, 600, "#e0f2fe") + big_phone(216, 20, 368, 562, s) + waves(620, 300, 0, 4, 2) + waves(180, 300, 180, 4, 2))
if __name__ == "__main__":
    for f in (no_wires, hotspot, bands, networks, key_entry, dead, personal, snail, aes, scan): f()
