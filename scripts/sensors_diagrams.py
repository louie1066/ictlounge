"""Draws the Sensors as Input Devices lesson's pictures (our own artwork, no brand names or logos).
Uses the shared Unit 2 drawings. Run: python3 scripts/sensors_diagrams.py"""
from unit_2_drawings import *
from computer_system_types_diagram import tower
save = saver("sensors")
BG = "#f0f7fc"

# Every sensor picture has the same layout: what is measured, the sensor, the CPU, then the two results.
def two_way(name, source, src_label, yes, no, art_yes, art_no, cpu=True):
    b = G(150, 130, 1, source) + "".join(mid(150, 252 + i*34, t, 29, INK, True) for i, t in enumerate(src_label)) + ar(268, 130, 322, 130, INK, 8, 22) + G(404, 130, 1.05, sensor()) + mid(404, 252, "Sensor", 29, INK, True)
    if cpu: b += ar(486, 130, 546, 130, INK, 8, 22) + G(640, 130, 1.12, chip())
    x0 = 640 if cpu else 404; fx, fy = (596, 226) if cpu else (380, 270)
    b += ar(fx, fy, 330, 336, INK, 8, 22) + ar(664 if cpu else 440, 226 if cpu else 270, 632 if cpu else 560, 328, INK, 8, 22)
    for x, ls, a, col in ((210, yes, art_yes, "#fee2e2" if cpu else "#dbeafe"), (590, no, art_no, "#dcfce7" if cpu else "#dbeafe")):
        b += R(x - 182, 344, 364, 244, col, 16, INK, 3) + mid(x, 386, ls[0], 33, INK, True) + mid(x, 422, f"({ls[1]})", 29) + G(x, 510, 1, a)
    save(name, 800, 600, b, BG)

def temperature_graph():
    data = [0, 1, 1, 2, 2, 3, 3, 2, 2, 3, 4, 4, 5, 5, 6, 7, 7, 8, 9, 8, 10, 10, 11, 11, 12, 13, 13, 14, 14, 14]; X = lambda i: 110 + i*22.6; Y = lambda v: 480 - v*25
    b = R(4, 4, 792, 592, "#ffffff", 10, "#94a3b8", 3) + mid(430, 48, "Temperature changes smoothly", 38, INK, True) + "".join(P(f"M110 {Y(v)} H770", s="#cbd5e1", sw=2) + T(98, Y(v) + 10, v, 28, INK, False, "end") for v in range(0, 17, 4))
    b += "".join(mid(X(i), 516, i + 1, 28) for i in range(0, 30, 5)) + P("M" + " L".join(f"{X(i):.0f} {Y(v)}" for i, v in enumerate(data)), s="#c2410c", sw=8) + P("M110 72 V480 H770", s=INK, sw=4) + mid(440, 570, "Hour", 34, INK, True) + turn(-90, mid(38, 280, "Temperature (°C)", 32, INK, True), 38, 280)
    save("temperature-graph", 800, 600, b + G(230, 190, 1.35, thermometer("#dc2626", .7)))
def to_digital():
    src = (("Moisture", drop(-26, 8, 1.1) + drop(26, 8, 1.1) + drop(0, -28, .9)), ("Sound", "".join(P(f"M{-36 + k*24} {-22 - k*6} Q{-16 + k*28} 0 {-36 + k*24} {22 + k*6}", s="#16a34a", sw=9) for k in range(3))), ("Temperature", mid(-22, 20, "°C", 46, "#dc2626", True) + mid(30, -10, "°C", 40, "#1d4ed8", True)))
    b = "".join(R(20 + i*260, 14, 240, 210, "#ffffff", 14, INK, 3) + mid(140 + i*260, 48, t, 31, INK, True) + G(140 + i*260, 100, .85, a) + G(140 + i*260, 178, .95, sensor()) + (ar(140 + i*260, 230, 300 + i*100, 284, INK, 7, 20)) for i, (t, a) in enumerate(src))
    b += box(400, 322, 220, 72, "ADC", 48) + mid(140, 318, "Analogue data", 30, "#b45309", True) + mid(660, 318, "Analogue to", 28) + mid(660, 350, "digital converter", 28) + block(400, 392, 58, 74, "#fbbf24", a=90)
    scr = R(258, 428, 284, 144, "#1f2933", 10, INK, 3) + B(270, 440, 260, 120, "#ffffff") + "".join(f'<text x="400" y="{474 + i*36}" font-family="Consolas, Menlo, monospace" font-size="33" font-weight="bold" fill="#1d4ed8" text-anchor="middle" textLength="220" lengthAdjust="spacingAndGlyphs">{t}</text>' for i, t in enumerate(("1011 0011", "1110 0110", "1110 0101"))) + R(380, 572, 40, 10, "#6b7280") + R(340, 582, 120, 10, "#6b7280") + G(196, 508, 1.1, tower())
    save("analogue-to-digital", 800, 600, b + scr + mid(652, 496, "Digital data", 30, "#1d4ed8", True) + mid(652, 532, "(binary)", 30), BG)
def tile(art, s=1): return C(0, 0, 50, "#ffffff", "#0e7490", 5) + G(0, 0, s, art)
def devices():
    wavy = P("M-28 -12 q9 -14 18 0 t18 0 t18 0 M-28 14 q9 -14 18 0 t18 0 t18 0", s="#1d4ed8", sw=6)
    A = {"Motion": P("M4 -22 L-6 0 L10 14 L4 32 M-6 0 L-22 24 M0 -14 L18 -4 L28 -14 M0 -14 L-16 -4", s=INK, sw=7) + C(8, -34, 8, INK, "none", 0), "Light": G(0, 4, .55, bulb()), "Temperature": G(-4, 4, .6, thermometer()), "Pressure": R(-30, -2, 60, 30, "#cbd5e1", 5, INK, 4) + ar(0, -38, 0, -6, "#dc2626", 9, 18),
         "Magnetism": P("M-24 -26 V4 A24 24 0 0 0 24 4 V-26 H8 V4 A8 8 0 0 1 -8 4 V-26 Z", "#dc2626", INK, 3) + B(-23, -26, 14, 12, "#e5e7eb") + B(9, -26, 14, 12, "#e5e7eb"), "Moisture": drop(0, 4, 1.15), "pH (acidity)": mid(0, 14, "pH", 42, "#15803d", True), "Acoustic (sound)": P("M-28 -9 H-14 L2 -24 V24 L-14 9 H-28 Z", INK, "none", 0) + P("M12 -12 Q22 0 12 12 M22 -22 Q38 0 22 22", s="#b45309", sw=5),
         "Gas": P("M-26 18 C-44 16 -40 -10 -22 -8 C-20 -34 18 -34 18 -10 C40 -14 42 18 24 18 Z", "#cbd5e1", INK, 3) + mid(0, 11, "CO2", 19, INK, True), "Accelerometer": ar(0, 6, 0, -36, "#16a34a", 6, 14) + ar(0, 6, 32, 24, "#dc2626", 6, 14) + ar(0, 6, -32, 24, "#1d4ed8", 6, 14), "Proximity": C(-18, 0, 11, INK, "none", 0) + "".join(P(f"M{-2 + k*12} {-10 - k*6} Q{8 + k*14} 0 {-2 + k*12} {10 + k*6}", s="#b45309", sw=5) for k in range(3)), "Flow": wavy, "Level": R(-24, -28, 48, 58, "#ffffff", 4, INK, 4) + B(-22, 4, 44, 24, "#38bdf8") + P("M30 -24 V26 M30 -24 h-6 M30 2 h-6", s=INK, sw=3)}
    pos = {"Gas": (70, 330), "Level": (114, 484), "Acoustic (sound)": (262, 562), "Proximity": (112, 172), "Accelerometer": (280, 78), "Magnetism": (500, 66), "Motion": (720, 78), "Temperature": (888, 172), "Pressure": (930, 330), "pH (acidity)": (886, 484), "Moisture": (710, 562), "Flow": (436, 590), "Light": (570, 590)}
    b = ""
    for n, (x, y) in pos.items():
        dx, dy = 500 - x, 330 - y; d = (dx*dx + dy*dy)**.5; a = 64; e = d - (128 if abs(dy) < 100 or abs(dx) > 330 else 116)
        if y < 90: a = 134 if n == "Accelerometer" else 96
        b += ar(x + dx*a/d, y + dy*a/d, x + dx*e/d, y + dy*e/d, "#b91c1c", 6, 17) + G(x, y, 1, tile(A[n])) + mid(max(74, min(918, x)), y + 80, n, 24, INK, True)
    save("devices", 1000, 690, b + G(500, 330, 1, computer()), BG)
def motion():
    # two types of sensor: a beam that the burglar breaks, and one that only picks up body heat (it sends nothing out)
    beam = G(-24, 6, .86, burglar()) + G(86, -74, .7, sensor(False)) + P("M70 -66 L18 -52 M70 -62 L24 -30 M74 -56 L30 -8", s="#dc2626", sw=6)
    heat = G(-24, 6, .86, burglar()) + G(100, -88, .7, sensor(False)) + "".join(P(f"M{42 + i*15} {-22 - i*10} q10 -8 4 -18 t4 -18", s="#ea580c", sw=6) for i in range(3))
    b = G(95, 122, .7, beam) + G(256, 122, .7, heat) + mid(84, 246, "Breaks", 26, INK, True) + mid(84, 276, "a beam", 26, INK, True) + mid(168, 262, "or", 26) + mid(254, 246, "Gives off", 26, INK, True) + mid(254, 276, "body heat", 26, INK, True) + block(440, 130, 180, 90, "#38bdf8", "Sensor data", 23) + G(650, 130, 1.12, chip()) + ar(596, 226, 330, 336, INK, 8, 22) + ar(664, 226, 632, 328, INK, 8, 22)
    for x, ls, a, col in ((210, ("Intruder present", "sound the alarm"), siren(), "#fee2e2"), (590, ("Nobody present", "keep the alarm off"), siren(False), "#dcfce7")): b += R(x - 182, 344, 364, 244, col, 16, INK, 3) + mid(x, 386, ls[0], 33, INK, True) + mid(x, 422, f"({ls[1]})", 29) + G(x, 518, 1, a)
    save("motion", 800, 600, b, BG)
def burglar_steps():
    w = P("M-44 0 q11 -28 22 0 t22 0 t22 0", s=INK, sw=4)
    b = G(130, 280, 1.12, burglar()) + G(270, 110, 1, sensor(False)) + P("M250 118 L186 150 M250 124 L190 186 M256 134 L206 220", s="#dc2626", sw=8)
    b += block(300, 262, 124, 84) + G(286, 262, 1, w) + box(416, 262, 92, 76, "ADC", 36) + block(530, 262, 124, 84, text="1000 0010", size=17) + G(684, 262, 1.15, chip()) + block(836, 262, 124, 84, text="1000 0010", size=17) + box(950, 262, 92, 76, "DAC", 36) + block(1060, 262, 112, 84) + G(1048, 262, .9, w) + G(1212, 270, 1.02, bell(True))
    b += step(26, 26, 204, 1, ["Breaks a beam or", "gives off heat."], 22) + step(236, 392, 366, 2, ["The motion sensor data is", "made digital and sent to the", "computer in the alarm."], 24) + step(520, 26, 340, 3, ["The computer processes the", "data and sends a signal to", "turn on the alarm."], 24) + step(790, 392, 330, 4, ["The digital signal from the", "computer is converted", "to analogue."], 24) + step(1070, 26, 230, 5, ["The alarm", "is sounded."], 24)
    save("burglar-alarm-steps", 1318, 520, b, BG)
def robot(hit=False):
    return E(0, 12, 84, 42, "#94a3b8", INK, 4) + E(0, 0, 84, 42, "#e5e7eb", INK, 4) + E(0, -4, 34, 15, "#1f2933") + C(0, -4, 5, "#22c55e", "none", 0) + (P("M94 -20 L112 -34 M100 0 H122 M94 22 L112 36", s="#dc2626", sw=7) if hit else "")
def pressure():
    b = f'<g transform="translate(640 0)">{bricks(150, 600)}</g>' + G(130, 150, 1.05, robot()) + G(516, 300, 1.05, robot(True)) + G(130, 470, 1.05, robot()) + ar(230, 178, 420, 264, "#1d4ed8", 12, 32) + ar(420, 340, 234, 442, "#1d4ed8", 12, 32)
    save("pressure", 800, 600, b + T(40, 62, "1. The vacuum moves forward", 34, INK, True) + mid(490, 164, "2. It hits the wall", 34, INK, True) + mid(490, 202, "(pressure sensor)", 30) + T(40, 574, "3. It turns and moves away", 34, INK, True), BG)
def plants():
    leaf = lambda x, a, c: turn(a, P(f"M{x} 40 C{x - 34} 10 {x - 24} -40 {x} -64 C{x + 24} -40 {x + 34} 10 {x} 40 Z", c, "#14532d", 3), x, 40)
    return "".join(leaf(x, a, c) for x, a, c in ((-40, -32, "#22c55e"), (40, 32, "#22c55e"), (-16, -12, "#16a34a"), (18, 12, "#16a34a"), (0, 0, "#4ade80"))) + P("M-96 44 Q0 26 96 44 V72 H-96 Z", "#78350f", INK, 3)
def sprinkler(on): return R(-14, -56, 28, 30, "#9ca3af", 2, INK, 3) + P("M-26 -26 H26 L16 -8 H-16 Z", "#dc2626", INK, 3) + ("".join(drop(-54 + i*27, 14 + abs(2 - i)*7, .6) + drop(-40 + i*27, 46, .6) for i in range(5)) if on else P("M-50 40 L50 -52", s="#b91c1c", sw=9))
def leak(): return P("M-90 -46 H20 Q52 -46 52 -14 V0", s=INK, sw=46) + P("M-90 -46 H20 Q52 -46 52 -14 V0", s="#9ca3af", sw=36) + R(-44, -72, 16, 52, "#6b7280", 2, INK, 3) + drop(-10, 8, .8) + drop(-12, 44, .7) + E(-12, 76, 54, 10, "#38bdf8", INK, 3)
def led(col): return C(0, 0, 44, "#374151", INK, 4) + C(0, 0, 32, col, INK, 3) + P("M-14 -14 Q-6 -22 6 -20", s="#ffffff", sw=6)
def factory(): return P("M-80 56 V-6 L-42 -32 V-6 L-4 -32 V-6 L34 -32 V56 Z", "#94a3b8", INK, 4) + R(44, -34, 22, 90, "#64748b", 0, INK, 4) + "".join(R(-66 + i*34, 12, 20, 20, "#fde68a", 0, INK, 3) for i in range(3)) + "".join(C(58 + k*14, -58 - k*13, 13 + k*4, "#cbd5e1", "#475569", 3) for k in range(3))
def shake(): return turn(14, G(0, 0, .95, phone())) + P("M-68 -42 Q-84 0 -64 40 M-90 -52 Q-110 0 -86 52 M70 -44 Q86 -4 72 38 M92 -56 Q112 -4 96 50", s="#1d4ed8", sw=7)
def campic(): return P("M-20 -22 H-8 M-20 -22 V-10 M20 -22 H8 M20 -22 V-10 M-20 18 H-8 M-20 18 V6 M20 18 H8 M20 18 V6", s="#ffffff", sw=5)
def beep(on): return P("M-66 -14 H-44 L-16 -40 V40 L-44 14 H-66 Z", INK, "none", 0) + (P("M0 -20 Q14 0 0 20 M16 -34 Q40 0 16 34", s="#b45309", sw=8) + mid(84, 14, "BEEP", 38, "#b91c1c", True) if on else P("M4 -22 L48 22 M48 -22 L4 22", s="#6b7280", sw=10))
def flow():
    air = "".join(P(f"M20 {80 + i*36} H{120 + (i % 2)*24} q26 0 26 -18 q0 -16 -18 -14", s="#38bdf8", sw=9) for i in range(3))
    eng = G(664, 128, 1.25, R(-60, -26, 120, 74, "#64748b", 8, INK, 4) + R(-44, -62, 34, 38, "#94a3b8", 4, INK, 4) + R(10, -62, 34, 38, "#94a3b8", 4, INK, 4) + P("M-38 -52 H-16 M-38 -42 H-16 M16 -52 H38 M16 -42 H38", s=INK, sw=3) + C(0, 12, 22, "#374151", INK, 4) + C(0, 12, 8, "#d1d5db", "none", 0))
    b = air + ar(210, 128, 290, 128, INK, 8, 22) + G(390, 128, 1.15, sensor()) + ar(486, 128, 566, 128, INK, 8, 22) + eng + mid(100, 238, "Air", 34, INK, True) + mid(390, 238, "Flow sensor", 34, INK, True) + mid(664, 238, "Engine", 34, INK, True)
    pump = G(150, 420, 1.15, P("M-50 -36 H18 L46 -14 L80 18 L70 28 L36 4 L20 14 H-6 L-14 52 H-44 L-38 6 Z", "#0d9488", INK, 4) + drop(86, 56, .55, "#f59e0b"))
    save("flow", 800, 600, b + ar(620, 262, 620, 334, INK, 8, 22) + pump + ar(262, 420, 330, 420, INK, 8, 22) + G(590, 420, 1.35, car("#dc2626")) + P("M336 392 H416 M352 420 H412 M336 448 H416", s="#94a3b8", sw=8) + mid(400, 544, "The computer works out how much", 32, INK, True) + mid(400, 582, "fuel to mix with the air", 32, INK, True), BG)
def pump(col): return R(-34, -52, 54, 98, col, 6, INK, 4) + R(-24, -42, 34, 26, "#ffffff", 3, INK, 3) + R(-42, 46, 70, 12, INK, 2) + P("M20 -20 H34 Q42 -20 42 -10 V24 Q42 36 52 34 Q60 32 58 20 V-22 L44 -38", s=INK, sw=6)
def gauge(v=.12):
    a = pi*(1 - v); return P("M-84 40 A84 84 0 0 1 84 40 Z", "#1f2933", INK, 4) + "".join(P(f"M{70*cos(pi*i/6):.0f} {36 - 70*sin(pi*i/6):.0f} L{58*cos(pi*i/6):.0f} {36 - 58*sin(pi*i/6):.0f}", s="#ffffff", sw=5) for i in range(7)) + mid(-66, 68, "E", 26, "#b91c1c", True) + mid(66, 68, "F", 26, INK, True) + P(f"M0 34 L{56*cos(a):.0f} {34 - 56*sin(a):.0f}", s="#ef4444", sw=7) + C(0, 34, 9, "#ef4444", "none", 0)

def light_flow():            # laid out like Mark's slide: sensor, CPU, then a lit and an unlit bulb, top to bottom
    def waves(side): return "".join(P(f"M{220+side*r*.79:.0f} {100-r*.6:.0f} Q{220+side*(r+16):.0f} 100 {220+side*r*.79:.0f} {100+r*.6:.0f}", s="#b4860b", sw=8) for r in (74, 95, 116))
    def lamp(x, on):
        glass = "#fbf15a" if on else "#d1d5db"
        neck = P(f"M{x-30} 648 C{x-32} 622 {x-58} 610 {x-58} 572 C{x-58} 538 {x-32} 514 {x} 514 C{x+32} 514 {x+58} 538 {x+58} 572 C{x+58} 610 {x+32} 622 {x+30} 648 Z", glass, "#a16207" if on else "#6b7280", 3)
        shine = P(f"M{x-40} 568 C{x-40} 548 {x-26} 534 {x-10} 531", s="#ffffff", sw=10)
        cap = "".join(R(x-28, 650+i*13, 56, 11, "#4b5563", 5) for i in range(3)) + R(x-16, 689, 32, 12, "#1f2933", 5)
        return neck + shine + cap
    b = R(163, 43, 114, 114, "#90e9e9", 24, "#000000", 7) + waves(-1) + waves(1)
    b += C(220, 100, 34, "none", "#000000", 8) + C(220, 100, 18, "none", "#000000", 7) + C(220, 100, 11, "#f5c451", "none", 0)
    b += ar(220, 164, 220, 207, "#000000", 8, 22)
    for i in range(7): b += R(177+i*13, 214, 8, 26, "#e67e22", 4) + R(177+i*13, 334, 8, 26, "#e67e22", 4)
    for i in range(6): b += R(147, 248+i*16, 26, 8, "#e67e22", 4) + R(267, 248+i*16, 26, 8, "#e67e22", 4)
    b += R(163, 230, 114, 114, "#4a4a4a", 22) + R(187, 254, 66, 66, "#b7e4c7", 12, "#15803d", 8) + mid(220, 298, "CPU", 29, INK, True)
    b += ar(164, 362, 108, 410, "#000000", 9, 24) + ar(276, 362, 318, 414, "#000000", 9, 24)
    for x, t, on in ((95, "Too dark", True), (335, "Not too dark", False)):
        b += mid(x, 448, t, 30, INK) + ar(x, 462, x, 504, "#000000", 8, 22) + lamp(x, on)
    save("light-flow", 440, 712, b, BG)

def window_sensor():         # the two halves of a magnetism sensor on a window: together when closed, apart when open
    def half(x, y, c, wave=False): return R(x - 28, y - 62, 56, 124, "#f8fafc", 10, INK, 5) + R(x - 12, y - 40, 24, 80, c, 5, INK, 3)
    b = ""
    for x0, t, t2, gap, col in ((10, "Closed", "The two parts are together", 0, "#dcfce7"), (405, "Open", "The two parts are apart", 96, "#fee2e2")):
        b += R(x0, 10, 385, 580, col, 16, INK, 3) + mid(x0 + 192, 62, t, 42, INK, True) + mid(x0 + 192, 560, t2, 28, INK, True)
        b += R(x0 + 24, 92, 50, 420, "#94a3b8", 0, INK, 4) + R(x0 + 74 + gap, 92, 270 - gap, 420, "#94a3b8", 0, INK, 4) + R(x0 + 122 + gap, 134, 176 - gap*.6, 336, "#bae6fd", 0, INK, 4)
        b += half(x0 + 46, 300, "#1d4ed8") + half(x0 + 104 + gap, 300, "#dc2626")
        if gap: b += ar(x0 + 124, 210, x0 + 82, 210, "#b91c1c", 6, 16) + ar(x0 + 124, 210, x0 + 164, 210, "#b91c1c", 6, 16)
    save("window-sensor", 800, 600, b)

if __name__ == "__main__":
    save("input-device", 1200, 390, io_flow("in"))
    for f in (temperature_graph, to_digital, devices, motion, burglar_steps, pressure, flow, window_sensor, light_flow): f()
    two_way("temperature", G(0, 6, 1.25, thermometer("#1d4ed8", .3)), ["Room", "temperature"], ("Too cold", "heating on"), ("Too warm", "heating off"), G(0, 20, .95, heater()), G(0, 12, .95, heater(False)))
    two_way("moisture", G(0, 14, 1, plants()), ["Soil"], ("Soil too dry", "sprinkler on"), ("Soil moist enough", "sprinkler off"), G(0, 10, .95, sprinkler(True)), G(0, 10, .95, sprinkler(False)))
    two_way("ph", drop(-30, 14, 1.8, "#dc2626") + drop(38, 24, 1.3, "#dc2626") + drop(24, -46, 1, "#dc2626"), ["Blood"], ("Acidity too high", "sound the alarm"), ("Acidity fine", "keep the alarm off"), G(0, 8, 1, siren()), G(0, 8, 1, siren(False)))
    two_way("acoustic", G(0, -6, 1, leak()), ["Leaking pipe"], ("Dripping sound", "light up the LED"), ("Silence", "keep the LED off"), G(0, 12, 1, led("#4ade80")), G(0, 12, 1, led("#6b7280")))
    weather = phone(mid(0, -26, "Air", 23, INK, True) + mid(0, 0, "quality", 17, INK, True) + mid(0, 36, "42", 32, "#15803d", True))
    two_way("gas", G(-8, 18, 1, factory()), ["Air pollution"], ("Scientists", "find ways to cut it"), ("Public", "weather apps"), C(0, 4, 56, "#ffffff", "#dc2626", 10) + P("M-32 22 C-48 20 -44 -8 -26 -6 C-24 -28 16 -28 16 -6 C40 -8 42 22 26 22 Z", "#94a3b8", INK, 3) + mid(-2, 16, "CO2", 24, INK, True) + P("M-38 -36 L38 44", s="#dc2626", sw=10), G(0, 2, .95, weather), cpu=False)
    two_way("accelerometer", shake(), ["Phone"], ("Phone shaking", "open the camera app"), ("Phone not shaking", "do nothing"), G(0, 4, .95, phone(B(-29, -57, 58, 110, "#db2777") + campic())), G(0, 4, .95, phone("", True)))
    parked = G(-4, 14, .98, car()) + f'<g transform="translate(-138 -66)">{bricks(26, 124)}</g>'
    two_way("proximity", f'<g transform="translate(8 0) scale(.92)">{parked}</g>', ["Car near a wall"], ("Close to the wall", "warn the driver"), ("Not close", "no warning"), G(-20, 6, 1, beep(True)), G(0, 6, 1, beep(False)))
    two_way("level", G(-4, 0, 1.3, gauge()), ["Fuel in the tank"], ("Fuel level low", "warning light on"), ("Fuel level fine", "warning light off"), G(-6, 6, 1, pump("#ef4444")), G(-6, 6, 1, pump("#22c55e")))
