"""Draws the Physical Safety Issues lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_5_drawings.py. Run: python3 scripts/safety_physical_diagrams.py"""
from unit_5_drawings import *
save = saver("safety-physical")

def cable(d, col="#1f2937", w=16): return P(d, s=INK, sw=w + 6) + P(d, s=col, sw=w)
def zap(x, y, s=1, a=0): return G(x, y, s, turn(a, P("M-8 -54 L26 -54 L6 -12 L32 -14 L-20 58 L-4 6 L-30 8 Z", "#fde047", "#b45309", 4)))
def flame(x, y, s=1): return G(x, y, s, P("M0 -130 C10 -80 70 -70 64 0 C60 50 30 66 0 66 C-36 66 -66 44 -62 0 C-58 -30 -38 -38 -36 -66 C-20 -50 -18 -36 -16 -30 C-28 -70 -6 -96 0 -130 Z", "#f97316", "#9a3412", 5) + P("M0 -54 C10 -20 36 -10 32 22 C30 48 14 58 0 58 C-20 58 -34 44 -32 20 C-30 0 -14 -4 -12 -26 C-4 -10 0 -6 2 0 C-4 -26 -2 -40 0 -54 Z", "#fde047", "none", 0))
def socket(x, y, w=150, h=150): return R(x, y, w, h, "#f8fafc", 14, INK, 5)
def plug3(x, y, col="#1f2937"): return R(x - 30, y - 24, 60, 48, col, 10, INK, 4) + R(x - 10, y + 24, 20, 16, col, 3, INK, 3)

def messy_desk():
    b = B(0, 0, 800, 600, "#e0ecf7") + floor_line() + desk(90, 370, 620)
    b += G(440, 290, 1.5, client("".join(P(f"M-36 {-34 + i*14} H{(30, 10, 36)[i]}", s="#475569", sw=5) for i in range(3))))
    b += R(620, 308, 62, 62, "#94a3b8", 6, INK, 4) + R(626, 240, 50, 68, "#cbd5e1", 6, INK, 4) + R(110, 300, 90, 70, "#d6d3d1", 6, INK, 4) + R(122, 254, 66, 46, "#e7e5e4", 6, INK, 4)
    b += G(250, 190, 1.05, bust("#2563eb", "#5b3a1e", "sad")) + limb([(210, 290), (190, 360), (280, 366)], 30, "#2563eb")
    for d, c in (("M160 380 C120 520 300 430 330 556", "#1f2937"), ("M300 380 C420 520 180 500 230 556", "#dc2626"), ("M470 385 C380 470 620 440 520 556", "#1f2937"), ("M650 375 C760 450 460 500 600 556", "#2563eb"), ("M330 390 C560 520 700 420 700 556", "#16a34a"), ("M140 390 C300 440 520 540 420 556", "#f59e0b")):
        b += cable(d, c, 10)
    save("messy-desk", 800, 600, b + zap(180, 488, .8, -20) + zap(520, 480, .9, 18) + zap(690, 200, .7, 20))
def shock():
    b = B(0, 0, 800, 600, "#eff6ff") + floor_line() + socket(640, 360, 120, 120) + plug3(700, 414, "#2563eb")
    b += cable("M700 450 C690 560 470 520 455 340", "#2563eb") + cable("M40 560 C60 420 200 300 345 340", "#2563eb")
    b += limb([(360, 390), (330, 470), (270, 552)], 46, "#334155") + limb([(420, 390), (460, 470), (530, 550)], 46, "#334155")
    b += limb([(392, 250), (390, 390)], 100, "#16a34a")
    b += C(392, 160, 66, SKIN, INK, 5) + P("M326 150 L300 100 L346 112 L346 56 L380 96 L406 46 L424 98 L466 66 L450 116 L496 118 L458 154 C440 110 350 104 326 150 Z", "#5b3a1e", INK, 5)
    b += "".join(C(x, 158, 15, "#ffffff", INK, 4) + C(x, 158, 6, INK, "none", 0) for x in (368, 416)) + R(366, 188, 52, 28, "#ffffff", 9, INK, 4) + P("M366 202 H418 M384 188 V216 M400 188 V216", s=INK, sw=3)
    b += limb([(355, 270), (300, 340), (350, 340)], 34, "#16a34a") + limb([(430, 270), (500, 340), (450, 340)], 34, "#16a34a") + C(352, 340, 22, SKIN, INK, 4) + C(450, 340, 22, SKIN, INK, 4)
    b += zap(400, 340, 1.2, 10) + zap(230, 240, 1, -35) + zap(570, 240, 1, 35) + zap(300, 440, .8, -60) + zap(510, 430, .8, 60)
    save("electric-shock", 800, 600, b)
def bare_wire():
    b = B(0, 0, 800, 600, "#f8fafc") + cable("M-20 330 H260", "#1f2937", 96) + cable("M540 330 H820", "#1f2937", 96)
    for dy, col in ((-30, "#92400e"), (0, "#1d4ed8"), (30, "#65a30d")):
        b += cable(f"M250 {330 + dy} C340 {330 + dy*3.4} 460 {330 + dy*3.4} 550 {330 + dy}", col, 20)
    b += P("M368 232 L400 228 M374 222 L396 214 M380 240 L404 244", s="#d97706", sw=7)
    b += P("M262 278 L250 310 L278 318 L252 352 L272 384", s="#6b7280", sw=8) + P("M538 278 L552 308 L524 326 L548 356 L530 384", s="#6b7280", sw=8)
    b += lead(400, 100, 400, 226) + tag(400, 80, 330, ("Bare metal wire",), 40) + lead(170, 478, 190, 348) + tag(190, 500, 290, ("Torn cover",), 40)
    save("damaged-cable", 800, 600, b + warning_sign(660, 140, 1.3))
def warning_sign(x, y, s=1): return G(x, y, s, P("M0 -46 L52 42 H-52 Z", "#fbbf24", INK, 5) + P("M0 -16 V12", s=INK, sw=11) + C(0, 28, 6.5, INK, "none", 0))
def spilled_drink():
    b = B(0, 0, 800, 600, "#e0ecf7") + B(0, 430, 800, 170, WOOD) + P("M0 430 H800", s=INK, sw=5) + big_laptop(180, 90, 400, 250, "".join(P(f"M220 {140 + i*44} H{520 - (i % 2)*90}", s="#94a3b8", sw=10) for i in range(4)))
    b += P("M668 452 C640 430 560 420 520 400 C470 376 360 372 330 396 C290 424 360 456 420 446 C480 470 620 486 668 452 Z", "#a16207", "#713f12", 4)
    b += turn(-68, R(628, 372, 100, 140, "#f8fafc", 12, INK, 5) + P("M730 400 C778 400 778 474 730 474", s=INK, sw=16) + P("M730 400 C778 400 778 474 730 474", s="#f8fafc", sw=8), 680, 440)
    save("drink-spilled-on-a-laptop", 800, 600, b + zap(280, 340, .9, -25) + zap(450, 330, .8, 25) + warning_sign(712, 130, 1.3))
def strip(x, y, w): return R(x, y, w, 76, "#f1f5f9", 16, INK, 5) + R(x + w - 52, y + 22, 30, 32, "#ef4444", 6, INK, 3)
def fire():
    b = B(0, 0, 800, 600, "#1f2937") + B(0, 470, 800, 130, "#57534e") + flame(250, 330, 1.35) + flame(540, 320, 1.5) + flame(390, 280, 2) + strip(120, 390, 560)
    for i, x in enumerate((200, 310, 420, 530)):
        b += cable(f"M{x} 370 C{x - 60} 300 {x - 190 + i*120} 520 {x - 220 + i*150} 620", "#0b0f19", 16) + plug3(x, 370, "#374151")
    save("overloaded-power-strip-fire", 800, 600, b + flame(150, 430, .55) + flame(660, 400, .6) + flame(365, 420, .45))
def overload():
    b = B(0, 0, 800, 600, "#dbeafe") + socket(270, 90, 260, 210) + R(220, 170, 360, 100, "#e7d8b9", 14, INK, 5) + R(250, 300, 300, 96, "#e7d8b9", 14, INK, 5) + R(352, 268, 96, 34, "#d6c29a", 4, INK, 4)
    cols = ("#f8fafc", "#1f2937", "#f8fafc", "#92400e", "#92400e", "#1f2937")
    for i, (x, y) in enumerate(((268, 190), (400, 190), (532, 190), (292, 318), (400, 318), (508, 318))):
        b += cable(f"M{x} {y + 36} C{x} {y + 180} {x + (x - 400)*1.6} 480 {x + (x - 400)*1.3} 620", cols[i], 15) + plug3(x, y + 4, cols[i])
    save("overloaded-wall-socket", 800, 600, b + zap(150, 200, 1, -30) + zap(650, 200, 1, 30) + warning_sign(700, 90, 1.1) + warning_sign(100, 90, 1.1))
def cover():
    b = B(0, 0, 800, 600, "#e7e5e4")
    for i, c in enumerate(("#f59e0b", "#dc2626", "#e5e7eb", "#1d4ed8")):
        b += cable(f"M{220 + i*110} 150 L{160 + i*150} 640", c, 26)
    b += cable("M330 150 L300 -20", "#1f2937", 26) + cable("M470 150 L520 -20", "#1f2937", 26)
    b += P("M40 420 L150 170 H650 L760 420 Z", "#374151", INK, 6) + "".join(P(f"M{150 - i*22 + 30} {200 + i*48} H{650 + i*22 - 30}", s="#6b7280", sw=12) for i in range(5)) + B(40, 420, 720, 26, "#111827")
    save("cable-cover", 800, 600, b + tag(400, 82, 300, ("Cable cover",), 40))
def trip():
    b = B(0, 0, 800, 600, "#e0ecf7") + floor_line() + R(40, 250, 170, 310, "#d6d3d1", 6, INK, 5) + cable("M205 470 C330 500 520 496 800 520", "#1f2937", 12)
    b += limb([(410, 320), (330, 390), (270, 455)], 46, "#334155") + limb([(410, 320), (500, 420), (470, 540)], 46, "#475569")
    b += P("M236 448 L282 436 L292 478 L238 486 Z", "#92400e", INK, 4) + P("M452 524 H514 Q540 540 530 556 H452 Z", "#92400e", INK, 4)
    b += limb([(410, 318), (500, 210)], 96, "#f59e0b") + G(566, 148, 1.25, turn(28, side_head("sad")))
    b += limb([(500, 220), (610, 260), (690, 230)], 32, "#f59e0b") + limb([(470, 210), (480, 120), (420, 80)], 32, "#f59e0b") + C(694, 228, 17, SKIN, INK, 4) + C(418, 78, 17, SKIN, INK, 4)
    save("tripping-over-a-cable", 800, 600, b + P("M300 250 H220 M290 300 H190 M330 200 H260", s="#64748b", sw=9) + warning_sign(110, 130, 1.4))
def wireless():
    b = B(0, 0, 800, 600, "#eff6ff") + B(0, 450, 800, 150, WOOD) + P("M0 450 H800", s=INK, sw=5) + G(140, 370, 1.3, router(True))
    b += G(520, 320, 2.1, laptop("".join(P(f"M-40 {-36 + i*15} H{(40, 20, 34, 8)[i]}", s="#475569", sw=5) for i in range(4))))
    b += waves(245, 300, -8, 4, 1.7) + E(720, 500, 26, 38, "#334155", INK, 5) + P("M720 468 V490", s="#e5e7eb", sw=7)
    save("wireless-devices", 800, 600, b + name(400, 90, "No cables to trip over", size=50, col="#1e3a8a"))
def monitor_fall():
    b = B(0, 0, 800, 600, "#e0ecf7") + floor_line() + R(540, 300, 230, 26, WOOD, 4, INK, 5) + R(720, 326, 22, 234, "#a47a4d", 2, INK, 4)
    b += turn(-34, R(360, 150, 220, 160, "#d6d3d1", 16, INK, 6) + R(380, 168, 180, 112, "#334155", 6, INK, 4) + R(430, 310, 80, 26, "#a8a29e", 4, INK, 4), 470, 240)
    b += P("M610 120 Q640 180 620 250 M660 150 Q690 200 672 262 M320 130 Q330 90 370 76", s="#64748b", sw=9)
    b += limb([(250, 470), (290, 510), (360, 540)], 40, "#334155") + limb([(230, 470), (250, 540), (320, 552)], 40, "#475569")
    b += limb([(230, 470), (180, 390)], 80, "#dc2626") + G(148, 322, 1.1, side_head("sad")) + limb([(190, 400), (280, 370), (330, 300)], 28, "#dc2626") + C(334, 294, 18, SKIN, INK, 4)
    save("monitor-falling-off-a-desk", 800, 600, b + warning_sign(700, 90, 1.3))
def safe_desk():
    b = B(0, 0, 800, 600, "#f0fdf4") + floor_line() + R(80, 360, 640, 30, WOOD, 6, INK, 5) + "".join(R(x, 390, 30, 170, "#a47a4d", 3, INK, 5) for x in (110, 660))
    b += G(400, 270, 1.6, client("".join(P(f"M-36 {-34 + i*14} H{(30, 10, 36)[i]}", s="#475569", sw=5) for i in range(3))))
    b += lead(150, 130, 130, 356) + tag(190, 100, 300, ("Strong desk",), 40) + lead(650, 190, 508, 250) + tag(620, 120, 320, ("Screen well away", "from the edge"), 38)
    save("screen-on-a-strong-desk", 800, 600, b + good(720, 500, 1.3))

for f in (messy_desk, shock, bare_wire, spilled_drink, fire, overload, cover, trip, wireless, monitor_fall, safe_desk): f()
