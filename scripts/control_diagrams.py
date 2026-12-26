"""Draws the Control and Monitoring Systems lesson's pictures (our own artwork, no brand names or logos).
Uses the shared Unit 2 drawings. Run: python3 scripts/control_diagrams.py"""
from unit_2_drawings import *
save = saver("control")
BG, DB = "#f0f7fc", "#38bdf8"

# ---------- Flowcharts ----------
def fbox(x, y, w, ls, fill, size=28):
    h = len(ls)*size*1.22 + 26; return R(x - w/2, y, w, h, fill, 3, INK, 4) + para(x, y + size + 8, [f"*{t}*" for t in ls], size, size*1.22), y + h
def column(x, y, w, boxes, size=28, gap=20):
    out = ""
    for i, (ls, fill) in enumerate(boxes):
        a, y2 = fbox(x, y, w, ls, fill, size); out += a
        if i < len(boxes) - 1: out += P(f"M{x} {y2 + 1} V{y2 + gap - 1}", s=INK, sw=8)
        y = y2 + gap
    return out, y - gap
PINK, LILAC, G1, Y1 = "#fbcfe8", "#c7c9f5", "#dcfce7", "#fde68a"
def loop(name, word, ls3, ls4, fill, art):
    boxes = [(["Sensors detect _environmental_ data"], PINK), (["Analogue data from the sensor is", "_converted_ into digital (ADC) and", "input to the microprocessor"], "#ffffff"), (["The microprocessor checks the", "data against a _pre-set value_"], LILAC), (["If the data is _within_ the pre-set", "range, _nothing_ happens"], fill), (ls3, fill), (ls4, fill)]
    b, y = column(400, 14, 560, boxes, 28, 18); h = y + 70
    b += mid(400, y + 48, word, 40, "#b91c1c", True) + P(f"M400 {y} V{y + 12}", s=INK, sw=8)
    for s in (-1, 1): b += P(f"M{400 + s*140} {y + 36} H{400 + s*360} V42", s=INK, sw=8) + ar(400 + s*360, 42, 400 + s*286, 42, INK, 8, 24) + turn(-90 if s < 0 else 90, mid(400 + s*324, y/2 + 20, "Feedback loop", 30), 400 + s*324, y/2 + 10)
    save(name, 800, round(h), b, BG)
def both():
    b, y = column(400, 10, 470, [(["Sensors detect _environmental_ data"], PINK), (["Analogue data from the sensor is", "_converted_ into digital (ADC)", "and input to the computer"], "#ffffff"), (["The computer checks the data", "against a _pre-set value_"], LILAC)], 25, 16)
    m = [(["If the data is _within_ the", "pre-set range, _nothing_ happens"], G1), (["If the data is _outside_ the range,", "a _warning message_ is shown", "or an _alarm_ is sounded"], G1), (["The computer just _monitors_.", "The output has _no direct effect_", "on the next data input"], G1)]
    c = [(["If the data is _within_ the", "pre-set range, _nothing_ happens"], Y1), (["If the data is _outside_ the range,", "the computer starts", "a _physical output_"], Y1), (["The computer's output", "_can affect_ the _next set_", "of data input"], Y1)]
    for x, bx, t in ((228, m, "MONITORING"), (572, c, "CONTROL")):
        a, y2 = column(x, y + 18, 330, bx, 20.5, 14); b += P(f"M{x} {y} V{y + 17}", s=INK, sw=7) + a + mid(x, y2 + 36, t, 31, "#b91c1c", True)
        s = -1 if x < 400 else 1; e = 400 + s*376
        b += P(f"M{x + s*118} {y2 + 26} H{e} V{y - 40}", s=INK, sw=7) + P(f"M{e} {y - 40} L{400 + s*262} 56", s=INK, sw=7) + ar(400 + s*268, 62, 400 + s*240, 32, INK, 7, 20) + turn(s*63, mid(400 + s*346, 166, "Feedback loop", 26), 400 + s*346, 158)
    save("monitoring-and-control", 800, round(y2 + 56), b, BG)

# ---------- System pictures: input, ADC, microprocessor, DAC, output, then three text cards ----------
def system(name, art, data, presets, out, cards, adc=430, h=690):
    b = art + block(330, 220, 150, 104, DB, data, 24) + box(462, 220, 96, 92, "ADC", 36) + block(554, 220, 76, 76) + G(696, 220, 1.28, chip("Microprocessor")) + block(836, 220, 76, 76) + box(926, 220, 96, 92, "DAC", 36) + out
    if presets: b += rich(560, 28, "*_Pre-set values:_*", 26) + "".join(rich(560, 56 + i*27, f"*{a}*", 24) + rich(748, 56 + i*27, v, 24) for i, (a, v) in enumerate(presets))
    for (x, w), (t, ls, an) in zip(((14, 366), (398, 440), (856, 530)), cards): b += card(x, 408, w, h - 422, t, ls, 24.5, an)
    save(name, 1400, h, b.replace("   ", "&#160;"*4).replace("§L", "&lt;").replace("§G", "&gt;"), BG)
LT, GT = "§L", "§G"   # changed to &lt; and &gt; when the picture is saved
branch = lambda x, y, t, a, fill, w=190: block(x, y, w, 94, fill, t, 21, a)
OK, BAD, MID = "#bbf7d0", "#fca5a5", "#fbbf24"
PROC = ("PROCESSING", ["The microprocessor checks the", "sensor data against the _pre-set_", "_values_ stored in memory.", "_Instructions_ are sent to the", "output device through the _DAC_", "(if the output device is analogue)."], "middle")
def vitals():
    man = P("M-20 -96 V-70 M20 -96 V-70", s="#93a5e0", sw=16) + C(0, -124, 38, "#93a5e0", "none", 0) + P("M-44 -72 C-84 -70 -96 -40 -98 0 L-112 104 H-84 L-66 10 L-60 126 H60 L66 10 L84 104 H112 L98 0 C96 -40 84 -70 44 -72 Z", "#93a5e0", "none", 0)
    art = G(150, 220, 1.05, man) + "".join(P(f"M{a} {b} L{c} {d}", s=INK, sw=5) + C(c, d, 9, "#ffffff", INK, 4) + G(a, b, .72, sensor(False)) for a, b, c, d in ((34, 74, 148, 104), (262, 64, 172, 178), (34, 250, 134, 246))) + T(6, 36, "Breathing", 24, INK, True) + T(204, 28, "Heart rate", 24, INK, True) + mid(74, 300, "", 1) + T(4, 306, "Temperature", 24, INK, True)
    out = branch(1064, 118, "In range", -16, OK) + branch(1064, 318, "Out of range", 16, BAD) + G(1260, 92, 1.02, patient_monitor()) + G(1220, 318, .82, patient_monitor()) + G(1336, 316, .82, siren())
    system("vital-signs", art, "Data", [("Heart rate", "= 60 - 100 bpm"), ("Breathing", "= 12 - 20 bpm"), ("Temperature", "= 36.1 - 37.2 °C")], out, [("INPUT", ["Data from _health_", "_monitoring sensors_ is sent", "to the microprocessor", "through the _ADC_."], "middle"), PROC, ("OUTPUT", ["IF _all_ sensor data is in range:", "   *display the data on the screen*", "IF _any_ sensor data is out of range:", "   *display the data AND*", "   *sound the alarm*"], "start")])
def alarm():
    art = G(120, 236, 1.12, burglar()) + G(56, 64, .8, sensor(False)) + mid(60, 26, "Pressure", 24, INK, True) + G(236, 74, .9, sensor(False)) + mid(236, 28, "Infra-red", 24, INK, True) + G(268, 330, .8, sensor(False)) + mid(268, 386, "Acoustic", 24, INK, True) + P("M222 80 L182 118 M224 88 L186 142", s="#dc2626", sw=7)
    out = branch(1078, 128, "No intruder", -16, OK, 200) + branch(1078, 312, "Intruder", 16, BAD, 200) + G(1286, 96, 1.05, bell()) + G(1286, 312, 1.05, bell(True))
    system("burglar-alarm", art, "Sensor|data", [("Infra-red", "= not used"), ("Pressure", f"{GT}= 18 kg"), ("Acoustic", f"{GT}= 30 decibels")], out, [("INPUT", ["Data from _burglar alarm_", "_sensors_ is sent to the", "microprocessor through", "the _ADC_."], "middle"), PROC, ("OUTPUT", ["IF *motion* is detected: sound alarm", "IF *sound* is detected: sound alarm", "IF *pressure* is detected: sound alarm", "IF *nothing* is detected: _do not_", "   sound the alarm"], "start")])
def lamp(on=None, s=1):
    light = "".join(P(f"M{-64 + 26*sin(a):.0f} {-26 + 26*cos(a):.0f} L{-64 + 58*sin(a):.0f} {-26 + 58*cos(a):.0f}", s="#d97706", sw=6) for a in (-1, -.5, 0, .5, 1)) if on else ""
    return P("M40 110 V-60 Q40 -104 -4 -104 Q-64 -104 -64 -72", s=INK, sw=11) + (C(-64, -40, 15, "#fde047" if on else "#cbd5e1", INK, 3) if on is not None else "") + P("M-112 -40 C-108 -84 -20 -84 -16 -40 Z", INK, INK, 3) + light
def street():
    art = f'<g transform="translate(120 190) scale(-1.5 1.5)">{lamp()}</g>' + B(20, 352, 70, 8, INK) + G(214, 220, .8, sensor(False)) + mid(190, 296, "Light sensor", 24, INK, True)
    out = branch(1080, 120, f"{GT}=35 lux: off", -14, OK, 214) + branch(1080, 316, f"{LT}35 lux: on", 14, BAD, 214) + G(1318, 116, .9, lamp(False)) + G(1318, 306, .9, lamp(True))
    system("street-lamps", art, "Light data", [("Too dark", f"{LT} 35 lux"), ("Light enough", f"{GT}= 35 lux")], out, [("INPUT", ["Data from _light sensors_", "is sent to the processor at", "_regular intervals_ (for", "example, every 30 minutes)."], "middle"), PROC, ("OUTPUT", [f"IF light level is _{GT}= 35 lux_,", "it is light enough:", "   *switch the lamp off*", f"IF light level is _{LT} 35 lux_, it is too dark:", "   *switch the lamp on*"], "start")])
def valve():
    return P("M-76 24 V6 Q-76 -12 -56 -12 H56 Q76 -12 76 6 V24", s=INK, sw=34) + P("M-76 24 V6 Q-76 -12 -56 -12 H56 Q76 -12 76 6 V24", s="#fbbf24", sw=26) + R(-9, -52, 18, 34, "#d97706", 2, INK, 3) + R(-40, -62, 80, 14, "#dc2626", 6, INK, 3) + R(-34, -28, 68, 32, "#1f2933", 5) + mid(0, -4, "GAS", 23, "#ffffff", True)
def wpump():
    return R(-26, -34, 100, 66, "#2563eb", 10, INK, 4) + "".join(P(f"M{-4 + i*18} -26 V24", s="#1e3a8a", sw=5) for i in range(4)) + C(-46, 0, 34, "#1d4ed8", INK, 4) + C(-46, 0, 14, "#93c5fd", INK, 3) + R(-58, -58, 24, 26, "#1d4ed8", 2, INK, 4) + R(-70, 34, 140, 12, INK, 3)
def heating():
    keys = "".join(R(56 + (i % 3)*38, 14 + (i//3)*36, 33, 31, "#ffffff", 5, "#1d4ed8", 3) + mid(72.5 + (i % 3)*38, 38 + (i//3)*36, k, 23, INK, True) for i, k in enumerate("123456789 0 ") if k != " ")
    art = keys + mid(112, 184, "Keypad", 24, INK, True) + G(112, 250, .9, sensor(False)) + mid(112, 316, "Temperature", 24, INK, True) + mid(112, 344, "sensor", 24, INK, True) + P("M164 250 H250", s=INK, sw=5) + P("M174 80 H214 V200 H250", s=INK, sw=5)
    out = P("M926 172 V74 H984 M926 268 V336 H976 M1140 74 H1166 V336 H1140", s=INK, sw=7) + G(1066, 82, .92, valve()) + mid(1066, 140, "Gas valve", 24, INK, True) + mid(1066, 250, "Water pump", 24, INK, True) + G(1066, 322, .95, wpump()) + block(1222, 122, 104, 84, OK, f"{GT}=20°C", 18) + block(1222, 312, 104, 84, BAD, f"{LT}20°C", 18) + G(1334, 122, .72, radiator(False)) + G(1334, 318, .72, radiator())
    system("central-heating", art, "Temp.|data", [("Wanted temp.", "20°C")], out, [("INPUT", ["The wanted temperature is", "typed on a keypad. Data from", "_heat sensors_ is sent at", "_regular intervals_ (for", "example, once a minute)."], "middle"), ("PROCESSING", ["The processor checks the sensor", "data against the _wanted_", "_temperature_ stored in memory.", "_Instructions_ are sent through the", "_DAC_ to the actuators for the gas", "valve and the water pump."], "middle"), ("OUTPUT", [f"IF temperature is _{GT}= 20°C_, it is warm enough:", "   *close the gas valve, pump off*", f"IF temperature is _{LT} 20°C_, it is too cold:", "   *open the gas valve, pump on*"], "start")])
def tyre(): return C(0, 0, 44, "#1f2933", INK, 3) + C(0, 0, 31, "#e5e7eb", INK, 3) + "".join(turn(a, P("M0 -8 V-28", s="#6b7280", sw=7)) for a in range(0, 360, 60)) + C(0, 0, 8, "#6b7280", INK, 2)
def disc(p): return C(0, 0, 44, "#d1d5db", INK, 4) + C(0, 0, 20, "#9ca3af", INK, 3) + C(0, 0, 7, INK) + "".join(turn(a, C(0, -32, 4, "#6b7280", "none", 0)) for a in range(0, 360, 45)) + (P("M-34 -36 Q0 -66 34 -36 L22 -18 Q0 -34 -22 -18 Z", "#ea580c", INK, 4) if p else P("M-34 -50 Q0 -80 34 -50 L22 -34 Q0 -50 -22 -34 Z", "#ea580c", INK, 4))
def brakes():
    body = P("M-10 300 V120 C40 96 90 110 130 170 C190 178 236 200 246 262 V300 Z", "#22c55e", INK, 5) + P("M-10 170 V134 C36 118 74 128 104 172 Z", "#bae6fd", INK, 4)
    art = body + G(166, 296, 1.35, tyre()) + G(166, 296, .72, sensor(False)) + mid(166, 384, "Magnetic sensor", 24, INK, True)
    wheels = lambda y, m: G(610, y, .78, tyre()) + G(782, y, .78, tyre()) + G(696, y, .82, m)
    out = wheels(48, tick()) + wheels(368, cross()) + "".join(block(1108, y, 214, 92, c, t, 20) + G(1290, y, .92, a) for y, c, t, a in ((64, OK, "= other|wheel speeds", tyre()), (206, BAD, f"{GT} other|wheel speeds", disc(True)), (346, MID, f"{LT} other|wheel speeds", disc(False))))
    system("anti-lock-brakes", art, "Wheel|speed", [], out, [("INPUT", ["When the driver brakes, data", "from _magnetic sensors_", "is sent to the processor", "_several times per second_."], "middle"), ("PROCESSING", ["The microprocessor _compares_ the", "speed of the wheel with the", "speed of the other 3 wheels.", "_Instructions_ are sent through the", "_DAC_ to the actuators that control", "the _brake pressure_."], "middle"), ("OUTPUT", ["IF wheel speed *=* other wheels:", "   *do nothing*", f"IF wheel speed *{GT}* other wheels:", "   *more pressure on the brake*", f"IF wheel speed *{LT}* other wheels:", "   *less pressure on the brake*"], "start")])
def tube(full):
    t = P("M-13 -46 V26 A13 13 0 0 0 13 26 V-46 Z", "#ffffff", INK, 4) + (P("M-11 -12 V26 A11 11 0 0 0 11 26 V-12 Z", "#84cc16", "none", 0) if full else "") + P("M-20 -46 H20", s=INK, sw=6)
    return turn(48, t) + (drop(48, 44, .5, "#84cc16") if full else "")
def chemical():
    art = P("M40 130 Q40 84 136 84 Q232 84 232 130 V290 Q232 356 136 356 Q40 356 40 290 Z", "#ffffff", INK, 7) + P("M44 186 H228 V290 Q228 352 136 352 Q44 352 44 290 Z", "#bae6fd", "none", 0) + R(118, 10, 36, 42, "#e5e7eb", 4, INK, 4) + P("M136 52 V318", s=INK, sw=7) + E(110, 320, 26, 8, "#ffffff", INK, 3) + E(162, 320, 26, 8, "#ffffff", INK, 3) + G(88, 220, .66, sensor(False)) + G(184, 220, .66, sensor(False)) + mid(88, 272, "Temp.", 23, INK, True) + mid(184, 272, "pH", 23, INK, True)
    out = branch(1066, 122, "Correct", -14, OK) + branch(1066, 316, "Incorrect", 14, BAD) + mid(1216, 32, "Heater off", 22, INK, True) + G(1212, 116, .92, thermometer("#38bdf8", .3)) + mid(1332, 24, "Acid valve", 22, INK, True) + mid(1332, 50, "closed", 22, INK, True) + G(1332, 118, 1, tube(False)) + mid(1216, 224, "Heater on", 22, INK, True) + G(1212, 310, .92, thermometer("#dc2626", .85)) + mid(1332, 216, "Acid valve", 22, INK, True) + mid(1332, 242, "open", 22, INK, True) + G(1328, 310, 1, tube(True))
    system("chemical-process", art, "Temp. and|pH data", [("Temperature", f"{GT}= 70°C"), ("pH", f"{LT}= 3.5")], out, [("INPUT", ["Data from _temperature_", "_and pH sensors_ is sent to", "the processor regularly", "(every few seconds)."], "middle"), ("PROCESSING", ["The microprocessor compares the", "_temperature_ and _pH_ with the", "_pre-set values_ stored in memory.", "_Instructions_ are sent through the", "_DAC_ to the actuators for the", "_heaters_ and the _acid valve_."], "middle"), ("OUTPUT", [f"IF temperature {GT}= 70°C: *turn heater _off_*", f"IF temperature {LT} 70°C: *turn heater _on_*", f"IF pH {LT}= 3.5: *_close_ the acid valve*", f"IF pH {GT} 3.5: *_open_ the acid valve*"], "start")])
def temp_display():
    b = B(0, 0, 800, 600, "#dcfce7") + P("M0 420 H800 V600 H0 Z", "#86efac", "none", 0) + "".join(P(f"M{x} 600 V0", s="#ffffff", sw=12) for x in (60, 740)) + P("M0 120 H800", s="#ffffff", sw=12)
    seg = {"2": "1101101", "8": "1111111"}
    def digit(x, ch):
        S = ((0, 0, 90, 18), (84, 10, 18, 92), (84, 118, 18, 92), (0, 202, 90, 18), (-12, 118, 18, 92), (-12, 10, 18, 92), (0, 101, 90, 18)); return "".join(B(x + a, 190 + b_, w, h, "#ef4444" if on == "1" else "#3b1212", 8) for (a, b_, w, h), on in zip(S, seg[ch]))
    save("temperature-display", 800, 600, b + R(130, 130, 540, 340, "#1f2933", 18, INK, 7) + R(156, 156, 488, 288, "#160808", 8) + digit(206, "2") + digit(346, "8") + C(492, 210, 15, "none", "#ef4444", 9) + f'<text x="516" y="{290}" font-size="110" font-weight="bold" fill="#ef4444">C</text>' + mid(400, 540, "Greenhouse temperature", 38, INK, True))

def solenoid():
    def half(x, on):
        end = 300 if on else 372   # the collar on the free end of the metal rod
        rod = R(end - 210, 244, 210, 42, "#9ca3af", 6, INK, 4)
        coil = "".join(R(50 + i*34, 190, 26, 150, "#f59e0b" if on else "#d6a15c", 10, INK, 4) for i in range(5))
        a, step = 214, (end - 214)/10   # the return spring sits between the coil and the collar
        spring = P(f"M{a} 265 " + " ".join(f"L{a + step*k:.0f} {232 if k % 2 else 298}" for k in range(1, 10)) + f" L{end} 265", s=INK, sw=5)
        collar = R(end, 226, 16, 78, "#374151", 2, INK, 3)
        field = "".join(P(f"M64 {y} Q133 {y + d} 202 {y}", s="#2563eb", sw=7) for y, d in ((172, -46), (358, 46))) if on else ""
        arrow = block(290, 138, 110, 56, "#38bdf8", "", 20, 180) if on else ""
        return G(x, 0, 1, mid(210, 62, "Current ON" if on else "Current OFF", 40, "#b91c1c" if on else INK, True) + rod + coil + spring + collar + field + arrow + para(210, 440, ["The coil is a magnet.", "It pulls the rod in."] if on else ["No magnet. The spring", "holds the rod out."], 34))
    save("solenoid-how", 860, 520, half(0, False) + R(428, 30, 4, 460, "#94a3b8") + half(440, True), BG)
if __name__ == "__main__":
    both()
    loop("monitoring-loop", "MONITORING", ["If the data is _outside_ the range,", "a _warning message_ is shown", "or an _alarm_ is sounded"], ["The microprocessor _monitors_ the", "input data. Its output has _no direct_", "_effect_ on the data input"], G1, None)
    loop("control-loop", "CONTROL", ["If the data is _outside_ the range,", "the microprocessor starts", "a _physical output_"], ["The microprocessor's output _can_", "_affect_ the _next set_ of data input"], Y1, None)
    for f in (vitals, alarm, street, heating, brakes, chemical, temp_display, solenoid): f()
