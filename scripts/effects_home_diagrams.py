"""Draws the Effects of ICT in the Home lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_5_drawings.py. Run: python3 scripts/effects_home_diagrams.py"""
from unit_5_drawings import *
save = saver("homeict")

def washer(): return R(-50, -62, 100, 124, "#f8fafc", 6, INK, 4) + P("M-50 -36 H50", s=INK, sw=3) + C(-32, -49, 6, "#1d4ed8", INK, 2) + R(4, -55, 36, 12, "#0b1220", 2) + C(0, 12, 34, "#94a3b8", INK, 4) + C(0, 12, 24, "#7dd3fc", INK, 3) + P("M-20 18 Q-8 8 2 16 T20 14", s="#ffffff", sw=5)
def fridge(): return R(-46, -92, 92, 184, "#cbd5e1", 7, INK, 4) + P("M-46 -20 H46", s=INK, sw=4) + R(-22, -76, 48, 40, "#0b1220", 3, INK, 3) + G(2, -56, .34, wifi(1, "#38bdf8")) + P("M-34 -8 V34 M-34 -66 V-34", s=INK, sw=6)
def vacuum(): return P("M-46 14 V0 Q-46 -14 -30 -14 H30 Q46 -14 46 0 V14 Z", "#1f2937", INK, 3) + R(-12, -24, 24, 11, "#475569", 4, INK, 2) + C(26, 0, 4, "#22c55e", "none", 0) + C(-24, 15, 6, "#6b7280") + C(24, 15, 6, "#6b7280")
def wall_dial(): return R(-34, -34, 68, 68, "#ffffff", 12, INK, 4) + mid(0, 11, "21°", 32, INK, True)
def smart_home():
    b = B(0, 0, 800, 600, "#e0f2fe") + P("M60 262 L400 40 L740 262 Z", "#b45309", INK, 7) + R(96, 262, 608, 310, "#fffbeb", 0, INK, 7) + P("M96 416 H704 M400 262 V572", s=INK, sw=6) + R(330, 130, 140, 92, "#fef3c7", 4, INK, 4)
    b += G(400, 178, .9, wifi(.8)) + G(180, 346, .95, wall_dial()) + G(310, 312, .8, turn(180, bulb())) + G(500, 350, .62, client(play())) + G(630, 348, .9, camera_eye()) + G(190, 500, .92, washer()) + G(322, 490, .8, fridge()) + G(560, 548, 1.1, vacuum()) + G(630, 466, .7, speaker())
    save("smart-home", 800, 600, b + B(0, 575, 800, 25, "#86efac"))
def camera_eye(): return P("M0 0 V34", s=INK, sw=12) + R(-24, 30, 48, 14, "#94a3b8", 3, INK, 3) + R(-40, -30, 80, 46, "#f8fafc", 20, INK, 4) + C(-14, -7, 15, "#0b1220", INK, 2) + C(-14, -7, 6, "#38bdf8", "none", 0) + C(22, -7, 5, BAD, "none", 0)
def speaker(): return P("M-34 34 V-24 Q-34 -40 0 -40 Q34 -40 34 -24 V34 Z", "#475569", INK, 4) + E(0, -26, 26, 8, "#38bdf8", INK, 3) + "".join(C(-18 + (i % 4)*12, -4 + i//4*13, 2.6, "#cbd5e1", "none", 0) for i in range(12)) + waves(46, 0, 0, 2, .7)
def awake():
    b = B(0, 0, 800, 600, "#1e1b4b") + frame(60, 50, 190, 190, B(64, 54, 182, 182, "#0f172a") + C(190, 104, 26, "#fef9c3", "none", 0) + C(202, 96, 24, "#0f172a", "none", 0) + "".join(C(x, y, 3, "#ffffff", "none", 0) for x, y in ((90, 90), (120, 160), (210, 190), (92, 206)))) + R(560, 90, 190, 86, "#0b1220", 10, "#64748b", 5) + mid(655, 152, "02:30", 58, "#f87171", True)
    b += R(150, 232, 500, 250, "#92400e", 16, INK, 5) + R(210, 262, 380, 180, "#e2e8f0", 40, INK, 4) + C(400, 340, 124, "#38bdf8", "none", 0).replace('fill="#38bdf8"', 'fill="#38bdf8" fill-opacity=".22"') + G(400, 318, 1.3, bust("#e11d48", "#1f2937", "down"))
    b += P("M110 600 V470 Q110 424 160 424 H640 Q690 424 690 470 V600 Z", "#6366f1", INK, 5) + P("M112 500 H688", s="#a5b4fc", sw=10)
    b += R(344, 396, 112, 150, "#111827", 14, "#64748b", 4) + C(400, 420, 5, "#475569", "none", 0) + limb([(290, 540), (346, 500)], 34, SKIN) + limb([(510, 540), (454, 500)], 34, SKIN)
    b += "".join(bubble(x, y, 74, 58, t) + a for x, y, t, a in ((236, 178, (330, 300), P("M273 224 C250 206 254 190 266 192 Q273 194 273 201 Q273 194 280 192 C292 190 296 206 273 224 Z", "#e11d48", "none", 0)), (490, 188, (474, 310), G(527, 217, .5, mail()))))
    save("awake-with-a-phone", 800, 600, b)
def checklist():
    b = B(0, 0, 800, 600, "#ede9fe") + R(170, 40, 460, 530, "#ffffff", 10, INK, 6) + R(300, 18, 200, 50, "#94a3b8", 10, INK, 5) + mid(400, 134, "To do today", 52, INK, True)
    for i, t in enumerate(("Washing", "Vacuuming", "Finish report", "Meet deadline")): b += R(214, 176 + i*94, 60, 60, "#dcfce7", 8, INK, 5) + P(f"M226 {206 + i*94} L240 {222 + i*94} L276 {172 + i*94}", s=OK, sw=12) + T(300, 222 + i*94, t, 46, INK)
    save("to-do-list", 800, 600, b + turn(32, R(700, 180, 34, 230, "#fbbf24", 3, INK, 5) + P("M700 410 H734 L717 456 Z", "#fde9cf", INK, 5) + R(700, 160, 34, 32, "#f472b6", 6, INK, 5), 700, 320))
def cafe():
    b = B(0, 0, 800, 600, "#fef3c7") + frame(300, 40, 200, 150, B(304, 130, 192, 58, "#86efac")) + G(200, 290, 1.7, bust("#1d4ed8", "#1f2937", "down")) + G(600, 290, 1.7, bust("#be185d", "#92400e", "sad")) + R(-10, 470, 820, 140, WOOD, 0, INK, 5)
    b += R(166, 400, 76, 118, "#111827", 10, INK, 4) + R(173, 410, 62, 94, "#7dd3fc", 3, "none", 0) + limb([(94, 480), (160, 476)], 34, SKIN) + limb([(312, 480), (246, 476)], 34, SKIN) + "".join(R(x, 448, 56, 58, "#ffffff", 8, INK, 4) + P(f"M{x + 56} 460 q26 0 20 20 q-4 14 -20 14", s=INK, sw=6) for x in (390, 500))
    save("talking-less", 800, 600, b + bubble(362, 210, 124, 80, (514, 316)) + "".join(C(394 + i*30, 250, 8, INK, "none", 0) for i in range(3)))
def watch():
    ring = lambda r, col, f: P(f"M400 {300 - r} A{r} {r} 0 {int(f > .5)} 1 {400 + r*sin(2*pi*f):.1f} {300 - r*cos(2*pi*f):.1f}", s=col, sw=24)
    b = B(0, 0, 800, 600, "#ecfdf5") + P("M296 -10 H504 L520 120 H280 Z M280 480 H520 L504 610 H296 Z", "#0f766e", INK, 6) + R(588, 262, 26, 76, "#475569", 6, INK, 5) + R(204, 104, 392, 392, "#1f2937", 90, INK, 7) + C(400, 300, 164, "#374151", "none", 0) + C(400, 300, 146, "#0b1220", "none", 0) + ring(155, "#22c55e", .65)
    save("step-counter", 800, 600, b + mid(400, 262, "Steps", 40, "#cbd5e1") + mid(400, 332, "5,200", 80, "#ffffff", True) + mid(400, 382, "Goal: 8,000", 36, "#86efac"))
def obesity():   # World Health Organization figures, fact sheet "Obesity and overweight" (1990 and 2024)
    b = B(0, 0, 800, 600, "#ffffff") + name(400, 54, "Young people (aged 5 to 19)", "living with obesity", size=42) + P("M130 500 H690", s=INK, sw=6)
    for x, v, y in ((270, 2, "1990"), (550, 8, "2024")): b += R(x - 80, 500 - v*37, 160, v*37, "#0369a1" if v > 2 else "#7dd3fc", 4, INK, 4) + mid(x, 484 - v*37, f"{v}%", 60, INK, True) + mid(x, 552, y, 46, INK, True)
    save("obesity-1990-and-2024", 800, 600, b + mid(400, 592, "Source: World Health Organization", 32, "#475569"))
def encryption():   # every letter moves three places along the alphabet
    b = B(0, 0, 800, 600, "#f0f9ff") + R(90, 30, 620, 130, "#ffffff", 14, INK, 5) + mid(400, 76, "Plain text", 36, "#475569") + mid(400, 136, "SEE YOU SOON", 58, INK, True) + ar(400, 168, 400, 236, OK, 12, 28) + R(180, 244, 440, 112, "#fef3c7", 14, INK, 5) + G(254, 304, .84, key()) + mid(456, 316, "Encrypted", 48, INK, True) + ar(400, 364, 400, 432, OK, 12, 28) + R(90, 440, 620, 130, "#1f2937", 14, INK, 5) + mid(400, 486, "Cipher text", 36, "#cbd5e1") + mid(400, 546, "VHH BRX VRRQ", 58, "#86efac", True)
    save("encryption", 800, 600, b)
def wheelchair(): return C(-20, 80, 92, "none", INK, 13) + C(-20, 80, 92, "none", "#94a3b8", 6) + "".join(P(f"M-20 80 L{-20 + 86*cos(i*pi/4):.0f} {80 + 86*sin(i*pi/4):.0f}", s="#94a3b8", sw=4) for i in range(8)) + C(-20, 80, 12, INK) + P("M128 100 V140", s=INK, sw=11) + C(128, 148, 24, "#475569", INK, 7) + C(128, 148, 8, "#cbd5e1")
def online_friends():
    b = B(0, 0, 800, 600, "#fdf2f8") + floor_line() + P("M170 250 H128 M174 250 V414 H330 L352 520 H402", s=INK, sw=16) + desk(396, 352, 380)
    b += sitter((262, 146), (250, 206), (236, 300), (246, 384), (296, 322), (440, 326), (372, 388), (390, 498), "#db2777", "#334155", "happy", 0, "#7c2d12") + G(250, 387, 1, wheelchair())
    tile = lambda x, y, c, h, bg: B(x, y, 100, 82, bg) + f'<svg x="{x}" y="{y}" width="100" height="82" viewBox="-60 -62 120 98">{bust(c, h)}</svg>'
    b += big_screen(510, 150, 206, 170, "".join(tile(511 + (i % 2)*104, 151 + (i//2)*86, *t) for i, t in enumerate((("#1d4ed8", "#1f2937", "#fef3c7"), ("#0f766e", "#92400e", "#dbeafe"), ("#7c3aed", "#5b3a1e", "#dcfce7"), ("#ea580c", "#111827", "#fee2e2")))), "#0b1220").replace('y="380"', 'y="336"')
    save("friends-on-a-video-call", 800, 600, b)
def lonely():
    out = B(304, 54, 442, 192, "#bae6fd") + B(304, 210, 442, 40, "#86efac") + "".join(G(x, 170, .72, bust(c, h)) for x, c, h in ((410, "#ea580c", "#1f2937"), (640, "#0f766e", "#92400e")))
    b = B(0, 0, 800, 600, "#cbd5e1") + f'<svg x="300" y="50" width="450" height="200" viewBox="300 50 450 200">{out}</svg>' + R(300, 50, 450, 200, "none", 3, "#ffffff", 16) + P("M525 50 V250", s="#ffffff", sw=12) + R(292, 42, 466, 216, "none", 4, INK, 4)
    b += G(210, 330, 1.75, bust("#475569", "#5b3a1e", "sad")) + R(-10, 500, 820, 110, WOOD, 0, INK, 5) + R(176, 424, 72, 112, "#111827", 10, INK, 4) + R(183, 434, 58, 90, "#7dd3fc", 3, "none", 0) + limb([(104, 516), (170, 498)], 34, SKIN) + limb([(320, 516), (254, 498)], 34, SKIN)
    save("feeling-lonely", 800, 600, b + R(560, 448, 60, 66, "#ffffff", 8, INK, 4) + P("M620 462 q28 0 22 22 q-4 14 -22 14", s=INK, sw=6))
if __name__ == "__main__":
    for f in (smart_home, awake, checklist, cafe, watch, obesity, encryption, online_friends, lonely): f()
