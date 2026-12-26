"""Draws the pictures for the two Output Devices lessons (our own artwork, no brand names or logos).
Uses the shared Unit 2 drawings. Run: python3 scripts/output_devices_diagrams.py"""
from unit_2_drawings import *
save = saver("output")

def devices():
    items = [(printer3d(), 1.0, 300, 96, ["3D printer"], 158, 60, (340, 178), (412, 250)), (dotp(), .95, 520, 104, ["Dot matrix printer"], 520, 26, (512, 156), (506, 244)), (speakers(), 1.05, 734, 100, ["Speakers"], 734, 34, (676, 150), (584, 246)), (plotter(), .95, 900, 172, ["Plotter"], 900, 106, (812, 204), (622, 276)),
             (projector(), .95, 884, 352, ["Multimedia projector"], 868, 436, (774, 346), (640, 330)), (crt(), 1.05, 848, 536, ["CRT screen"], 848, 636, (772, 500), (616, 386)), (monitor(), 1.15, 512, 548, ["TFT screen"], 512, 642, (508, 480), (504, 424)), (laserp(), 1.0, 190, 536, ["Laser printer"], 190, 622, (264, 486), (396, 402)), (inkjet(), 1.0, 104, 316, ["Inkjet printer"], 110, 412, (188, 318), (380, 322))]
    save("devices", 1000, 660, spokes(items, inward=False))
def labels(x, y0, w, items, gap=12, size=27):
    out, y = "", y0
    for n, ls in items:
        h = len(ls)*size*1.24 + 24; out += R(x, y, w, h, CREAM, 6, INK, 2) + para(x + w/2 + 8, y + size + 8, ls, size) + num(x, y + h/2, n, 24); y += h + gap
    return out
def projector_parts():
    b = P("M70 190 L230 110 H590 L690 180 V350 L600 420 H210 L70 330 Z", "#e5e7eb", INK, 6) + P("M70 190 H210 L230 110 M210 190 V420 M210 190 L690 190", s="#9ca3af", sw=0) + P("M70 190 L200 220 L690 184 M200 220 V418", s=INK, sw=5)
    b += "".join(P(f"M{88 + i*16} {216 + i*4} V{318 + i*7}", s=INK, sw=6) for i in range(7)) + R(236, 252, 96, 124, "#cbd5e1", 8, INK, 4) + "".join(P(f"M250 {270 + i*18} H318", s=INK, sw=6) for i in range(6))
    b += E(376, 156, 96, 27, "#9ca3af", INK, 4) + "".join(C(x, y, 9, "#1f2933", "none", 0) for x, y in ((376, 142), (376, 170), (342, 156), (410, 156), (376, 156))) + C(310, 158, 9, "#22c55e", INK, 2) + C(442, 156, 9, "#dc2626", INK, 2)
    b += C(520, 296, 86, "#94a3b8", INK, 5) + C(520, 296, 72, "#cbd5e1", INK, 4) + "".join(turn(a, P("M520 230 V220", s=INK, sw=5), 520, 296) for a in range(0, 360, 20)) + C(520, 296, 52, "#1f2933", INK, 4) + C(520, 296, 36, "#38bdf8", INK, 4) + C(508, 284, 10, "#ffffff", "none", 0) + C(650, 262, 15, "#7f1d1d", INK, 4)
    b += R(150, 418, 36, 20, INK, 3) + R(560, 420, 40, 20, INK, 3) + E(520, 508, 66, 30, "#4b5563", INK, 5) + E(520, 500, 66, 30, "#6b7280", INK, 5) + P("M456 500 C400 500 392 440 424 420", s=INK, sw=5)
    lab = lambda n, x, y, x2, y2: P(f"M{x} {y} L{x2} {y2}", s="#b91c1c", sw=5) + C(x2, y2, 6, "#b91c1c", "none", 0) + num(x, y, n, 27)
    b += lab(1, 640, 540, 572, 508) + lab(2, 420, 250, 458, 266) + lab(3, 440, 408, 496, 344) + lab(4, 60, 420, 120, 312) + lab(5, 376, 60, 376, 134) + lab(6, 726, 230, 662, 260)
    b += labels(810, 14, 376, [(1, ["*Lens cap*: protects the lens", "from dust or damage"]), (2, ["*Zoom ring*: makes the", "image larger or smaller"]), (3, ["*Focus ring*: makes the", "image sharp or blurred"]), (4, ["*Vents*: let hot air out", "of the projector"]), (5, ["*Control panel*: changes", "the projector settings"]), (6, ["*Remote control sensor*:", "picks up the signal"])], 9, 25)
    save("projector-parts", 1200, 600, b)
def printer_parts():
    b = R(560, 552, 520, 74, "#1f2933", 8, INK, 5) + R(876, 526, 190, 104, "#374151", 8, INK, 5) + R(892, 540, 112, 60, "#38bdf8", 4, INK, 3) + T(904, 566, "42%", 25, INK, True) + T(904, 590, "1 h 20 m", 20, INK, True) + C(1034, 570, 17, "#9ca3af", INK, 4)
    b += R(620, 70, 34, 482, "#4b5563", 3, INK, 5) + R(986, 70, 34, 456, "#4b5563", 3, INK, 5) + R(610, 46, 420, 34, "#4b5563", 3, INK, 5) + R(606, 236, 430, 26, "#6b7280", 3, INK, 5) + R(1026, 300, 60, 200, "#d1d5db", 4, INK, 5) + C(1056, 350, 20, "#6b7280", INK, 3)
    b += P("M790 214 C760 120 700 110 690 160 V240", s="#f97316", sw=7) + R(752, 196, 116, 104, "#1f2933", 8, INK, 5) + C(836, 256, 26, "#6b7280", INK, 4) + "".join(turn(a, P("M836 256 Q850 246 846 234", s=INK, sw=4), 836, 256) for a in range(0, 360, 60)) + C(836, 256, 6, INK) + R(764, 206, 44, 44, "#9ca3af", 4, INK, 4) + P("M776 300 H812 L798 330 H790 Z", "#d97706", INK, 4)
    b += R(660, 474, 300, 20, "#9ca3af", 3, INK, 5) + P("M700 494 L690 552 M850 494 L840 552", s=INK, sw=12) + P("M742 474 V400 H770 V376 H806 V338 H782 V376 H846 V432 H880 V474 Z", "#f97316", INK, 5)
    lab = lambda t, x, y, x2, y2, a="middle", dx=0: P(f"M{x} {y} L{x2} {y2}", s="#b91c1c", sw=5) + C(x2, y2, 6, "#b91c1c", "none", 0) + "".join(T(x + dx, y - 10 + i*30 if a == "middle" else y + 9 + (i - (len(t) - 1)/2)*30, s, 27, INK, True, a) for i, s in enumerate(t))
    b += lab(["Frame"], 566, 60, 626, 64, "end", -10) + lab(["Cooling fan"], 1076, 180, 846, 244, "start", 10) + lab(["Nozzle"], 566, 330, 784, 318, "end", -10) + lab(["Extruder"], 566, 160, 772, 216, "end", -10) + lab(["Printer bed"], 566, 440, 676, 482, "end", -10) + lab(["Power", "supply"], 1130, 400, 1066, 420, "start", 10) + lab(["Display", "screen"], 1130, 560, 990, 566, "start", 10) + lab(["Motherboard"], 566, 520, 620, 584, "end", -10)
    b += num(1034, 620, 1, 25) + num(728, 510, 2, 25) + num(736, 222, 3, 25) + num(836, 322, 4, 25) + num(884, 282, 5, 25)
    b += labels(34, 14, 350, [(1, ["*Display screen*: change", "settings and see how long", "the print job will take"]), (2, ["*Printer bed*: where the 3D", "object is printed"]), (3, ["*Extruder*: the plastic is", "fed through and heated", "until it is partly melted"]), (4, ["*Nozzle*: puts the melted", "plastic onto the printer bed"]), (5, ["*Fan*: cools the plastic so", "it hardens quickly once it", "is on the printer bed"])], 14, 25)
    save("3d-printer-parts", 1260, 660, b)
def dot_text():              # letters made of dots, as a dot matrix printer prints them
    F = {"D": "11110 10001 10001 10001 10001 10001 11110", "o": "00000 00000 01110 10001 10001 10001 01110", "t": "00100 00100 01110 00100 00100 00100 00011"}
    b = B(0, 0, 800, 600, "#fdfcf5") + "".join(C(34, 40 + i*65, 13, "#cbd5e1", "#94a3b8", 3) + C(766, 40 + i*65, 13, "#cbd5e1", "#94a3b8", 3) for i in range(9)) + P("M66 0 V600 M734 0 V600", s="#cbd5e1", sw=3)
    for k, ch in enumerate("Dot"):
        for r, row in enumerate(F[ch].split()):
            for c, v in enumerate(row):
                if v == "1": b += C(118 + k*208 + c*38, 116 + r*54, 20, "#1f2937", "none", 0)
    save("dot-letters", 800, 600, b + mid(400, 552, "Every letter is made of small dots", 36, INK, True))
def dot_picture():           # a picture made of dots of different sizes: our own drawing of a boat, moon and waves
    def shade(x, y):         # 0 white to 1 black
        if (x - 590)**2 + (y - 130)**2 < 62**2: return .12
        if y > 440: return .55 + .3*sin(x/34 + y/20)
        if 180 < x < 560 and 370 < y < 440 and x > 180 + (y - 370)*.9 and x < 560 - (y - 370)*.9: return .98
        if 354 < x < 368 and 90 < y < 370: return .95
        if x >= 376 and 110 < y < 356 and (x - 376) < (y - 110)*.64: return .3
        if x <= 346 and 140 < y < 356 and (346 - x) < (y - 140)*.6: return .5
        return .72 - y/1100
    d = "".join(f"M{x - r:.1f} {y}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 -{2*r:.1f} 0" for j, y in enumerate(range(46, 566, 10)) for x in range(70 + (j % 2)*5, 736, 10) if (r := 6.2*max(0, min(1, shade(x, y)))**.5) > .8)
    save("dot-picture", 800, 600, B(0, 0, 800, 600, "#fdfcf5") + "".join(C(28, 40 + i*65, 11, "#cbd5e1", "#94a3b8", 3) + C(772, 40 + i*65, 11, "#cbd5e1", "#94a3b8", 3) for i in range(9)) + f'<path d="{d}" fill="#1f2937"/>')
def report():                # printed pages with coloured charts
    page = lambda x, y, a, art: turn(a, R(x, y, 370, 480, "#ffffff", 4, INK, 4) + art, x + 185, y + 240)
    cols = ("#2563eb", "#f97316", "#16a34a", "#facc15", "#db2777")
    barsz = "".join(B(118 + i*56, 420 - v, 40, v, cols[i]) for i, v in enumerate((90, 150, 120, 200, 170))) + P("M104 196 V422 H402", s=INK, sw=5) + "".join(P(f"M110 {458 + i*22} H{390 - i*50}", s="#94a3b8", sw=7) for i in range(2)) + mid(250, 150, "Sales in June", 34, INK, True)
    ang = (0, 110, 190, 260, 320, 360); pie = "".join(P(f"M0 0 L{96*sin(a*pi/180):.1f} {-96*cos(a*pi/180):.1f} A96 96 0 {1 if b - a > 180 else 0} 1 {96*sin(b*pi/180):.1f} {-96*cos(b*pi/180):.1f} Z", c, "#ffffff", 4) for a, b, c in zip(ang, ang[1:], cols))
    right = G(572, 260, 1, pie) + mid(572, 130, "Favourite fruit", 34, INK, True) + "".join(B(430, 390 + i*30, 22, 22, cols[i]) + P(f"M464 {401 + i*30} H{650 - i*24}", s="#94a3b8", sw=7) for i in range(4))
    save("colour-report", 800, 600, B(0, 0, 800, 600, "#d6b98c") + page(390, 60, 5, right) + page(60, 84, -5, barsz))
def reader():                # a book read out loud by an e-reader
    txt = ("It was a dark night", "when the old clock", "began to speak. Mia", "held her breath and", "took one more step.")
    b = B(0, 0, 800, 600, "#e0f2fe") + R(60, 24, 440, 556, "#374151", 30, INK, 6) + R(96, 64, 368, 446, "#f8f5ea", 4, INK, 3) + "".join((B(110, 160 + i*0, 330, 48, "#fde047", 6) if i == 1 else "") + f'<text x="118" y="{140 + i*54}" font-family="Georgia, Times, serif" font-size="35" fill="{INK}">{t}</text>' for i, t in enumerate(txt)) + C(280, 546, 17, "#6b7280", INK, 3)
    b += R(120, 410, 320, 76, "#1f2933", 38) + P("M168 432 V464 L146 448 Z M192 432 V464 L170 448 Z", "#ffffff", "none", 0) + P("M270 430 V466 M290 430 V466", s="#ffffff", sw=11) + P("M368 432 V464 L390 448 Z M392 432 V464 L414 448 Z", "#ffffff", "none", 0)
    b += G(600, 300, 1.35, P("M-62 -22 H-36 L-2 -52 V52 L-36 22 H-62 Z", INK, "none", 0) + P("M18 -26 Q36 0 18 26 M40 -46 Q72 0 40 46 M62 -66 Q108 0 62 66", s="#b45309", sw=10))
    save("e-reader", 800, 600, b + mid(638, 130, "“...when the", 33, INK, True) + mid(638, 170, "old clock...”", 33, INK, True))
def shoe(proto=False):
    c = ("#d1d5db", "#9ca3af", "#e5e7eb", "#9ca3af") if proto else ("#2563eb", "#facc15", "#ffffff", "#ffffff")
    b = P("M-140 40 C-150 -10 -140 -60 -120 -92 C-100 -100 -70 -100 -52 -90 C-40 -50 10 -30 70 -14 C130 0 150 14 148 40 Z", c[0], INK, 6) + P("M-146 36 H150 C158 56 150 70 130 70 H-120 C-150 70 -154 54 -146 36 Z", c[2], INK, 6) + P("M-96 20 C-60 -30 -20 -10 40 6", s=c[1], sw=15)
    return b + "".join(P(f"M{-44 + i*26} {-66 + i*13} l24 -20", s=c[3] if not proto else INK, sw=9 if not proto else 4) for i in range(4)) + ("".join(P(f"M{-140 + i*3} {-70 + i*15} H{-40 + i*30 if i < 6 else 140}", s="#9ca3af", sw=2) for i in range(7)) if proto else "")
def shoes():
    b = B(0, 0, 400, 600, "#f1f5f9") + B(400, 0, 400, 600, "#dbeafe")
    save("shoe-prototype", 800, 600, b + G(200, 300, 1.16, shoe(True)) + G(600, 300, 1.16, shoe()) + mid(200, 90, "3D printed", 40, INK, True) + mid(200, 136, "prototype", 40, INK, True) + mid(600, 90, "Finished", 40, INK, True) + mid(600, 136, "product", 40, INK, True) + block(400, 480, 130, 84, "#facc15"))

def glare():                 # sunlight from a window reflected in a CRT screen
    win = R(24, 30, 190, 230, "#ffffff", 4, INK, 5) + B(38, 44, 162, 202, "#bae6fd") + C(118, 124, 44, "#fde047", "#d97706", 4) + P("M119 44 V246 M38 145 H200", s="#ffffff", sw=9)
    scr = P("M700 176 L770 214 V450 L700 500 Z", "#a8a29e", INK, 5) + R(270, 140, 440, 368, "#d6d3d1", 26, INK, 6) + R(304, 172, 372, 280, "#1e293b", 34, INK, 5) + "".join(P(f"M340 {226 + i*46} H{620 - (i % 3)*60}", s="#64748b", sw=11) for i in range(5)) + P("M420 508 H560 L596 560 H384 Z", "#a8a29e", INK, 5)
    refl = '<clipPath id="g"><rect x="306" y="174" width="368" height="276" rx="32"/></clipPath><g clip-path="url(#g)">' + "".join(C(420, 262, r, "#ffffff", "none", 0).replace("/>", f' opacity="{o}"/>') for r, o in ((128, .22), (96, .3), (62, .6))) + P("M352 194 L420 178 L418 330 L352 352 Z M432 176 L500 172 L500 316 L430 328 Z", "#ffffff", "none", 0).replace("/>", ' opacity=".55"/>') + '</g>'
    rays = "".join(P(f"M{216} {110 + i*50} L{318 + i*6} {206 + i*46}", s="#f59e0b", sw=8) for i in range(3))
    save("screen-glare", 800, 600, B(0, 0, 800, 600, "#e2e8f0") + B(0, 548, 800, 52, "#b08968") + win + scr + refl + rays + mid(560, 80, "Glare hides the text", 40, INK, True))
def vent():                  # a 3D printed air vent for a car
    slats = "".join(P(f"M-128 {-52 + i*35} Q0 {-66 + i*35} 128 {-52 + i*35}", s="#7c2d12", sw=20) + P(f"M-128 {-52 + i*35} Q0 {-66 + i*35} 128 {-52 + i*35}", s="#f97316", sw=13) for i in range(4))
    part = R(-170, -100, 340, 200, "#fb923c", 40, INK, 6) + R(-140, -76, 280, 152, "#1f2933", 26, INK, 4) + slats + P("M0 -78 V78", s="#7c2d12", sw=20) + P("M0 -78 V78", s="#fdba74", sw=13)
    dash = P("M0 330 Q400 250 800 330 V600 H0 Z", "#374151", INK, 5) + R(300, 430, 200, 120, "#0b1220", 12, INK, 4) + mid(400, 508, "21 °C", 48, "#38bdf8", True) + C(130, 520, 104, "none", INK, 26) + C(130, 520, 104, "none", "#4b5563", 18) + R(560, 420, 190, 100, "#111827", 22, "#9ca3af", 4)
    save("car-vent", 800, 600, B(0, 0, 800, 600, "#dbeafe") + dash + G(400, 170, 1, part) + ar(560, 262, 650, 404, "#b91c1c", 9, 26) + mid(400, 48, "A 3D printed air vent", 40, INK, True))

if __name__ == "__main__":
    save("output-device", 1200, 390, io_flow("out"))
    for f in (devices, projector_parts, printer_parts, dot_text, dot_picture, reader, shoes, report, glare, vent): f()
