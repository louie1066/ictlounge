"""Draws the Audience Appreciation lesson's own pictures (our own artwork; the websites, names and characters are invented).
Uses the shared drawings in unit_7_drawings.py. Run: python3 scripts/audience_appreciation_diagrams.py"""
from unit_7_drawings import *
save = saver("audience")
W = "#ffffff"

# ---------- Parts of a web page ----------
def site(inside, bg=W):   # a web browser window, 800 x 600: the page is x 0 to 800, y 56 to 600
    return (B(0, 0, 800, 600, bg) + inside + B(0, 0, 800, 56, "#cbd5e1") + "".join(C(30 + i*30, 28, 9, c, "none", 0) for i, c in enumerate(("#ef4444", "#f59e0b", "#22c55e")))
            + R(120, 11, 650, 34, W, 17, "#94a3b8", 2) + P("M0 56 H800", s=INK, sw=4) + R(2, 2, 796, 596, "none", 0, INK, 4))
def pill(x, y, w, h, text, col, size=36, ink=W): return R(x, y, w, h, col, h/2, INK, 4) + mid(x + w/2, y + h/2 + size*.35, text, size, ink, True)
def tile(x, y, w, h, art, text, col, s=1, size=36, bg="#dcfce7", ink=W, dy=0):   # picture tile with its name along the bottom
    return R(x, y, w, h, bg, 18, INK, 5) + G(x + w/2, y + (h - 54)/2 + dy, s, art) + P(f"M{x} {y + h - 54} H{x + w} V{y + h - 18} Q{x + w} {y + h} {x + w - 18} {y + h} H{x + 18} Q{x} {y + h} {x} {y + h - 18} Z", col, INK, 5) + mid(x + w/2, y + h - 27 + size*.35, text, size, ink, True)
def smile(s=1): return G(0, 0, s, C(-14, -6, 6, INK) + C(14, -6, 6, INK) + P("M-16 10 Q0 28 16 10", s=INK, sw=5))
def star(r=60, col="#fde047", face=True):
    pts = " L".join(f"{(r if i % 2 == 0 else r*.52)*sin(i*pi/5):.1f} {-(r if i % 2 == 0 else r*.52)*cos(i*pi/5):.1f}" for i in range(10))
    return P(f"M{pts} Z", col, INK, 5) + (smile(r/62) if face else "")

# ---------- Small pictures for the tiles ----------
def lion(): return "".join(C(40*cos(i*pi/5), 40*sin(i*pi/5), 17, "#c2410c", INK, 3) for i in range(10)) + C(0, 0, 40, "#fbbf24", INK, 4) + C(-14, -8, 5, INK) + C(14, -8, 5, INK) + P("M-8 4 H8 L0 13 Z", INK) + P("M0 13 Q-8 25 -16 17 M0 13 Q8 25 16 17", s=INK, sw=4)
def barn(): return R(-56, -10, 112, 66, "#dc2626", 2, INK, 4) + P("M-66 -8 L-40 -48 H40 L66 -8 Z", "#7f1d1d", INK, 4) + R(-20, 12, 40, 44, W, 1, INK, 4) + P("M-20 12 L20 56 M20 12 L-20 56", s="#dc2626", sw=5)
def treasure(): return P("M-66 -42 L-22 -52 L22 -42 L66 -52 V42 L22 52 L-22 42 L-66 52 Z", "#fde68a", INK, 4) + P("M-22 -52 V42 M22 -42 V52", s="#d97706", sw=3) + P("M-50 26 Q-20 -30 6 8 T40 -12", s="#dc2626", sw=6) + P("M34 -30 l20 20 m0 -20 l-20 20", s="#dc2626", sw=7)
def bed(): return R(-64, -30, 12, 80, "#92400e", 3, INK, 3) + R(52, -8, 12, 58, "#92400e", 3, INK, 3) + R(-54, 6, 108, 30, "#38bdf8", 6, INK, 4) + R(-50, -12, 38, 22, W, 8, INK, 3)
def book(): return P("M0 -30 C-20 -44 -48 -42 -62 -34 V38 C-48 30 -20 28 0 42 C20 28 48 30 62 38 V-34 C48 -42 20 -44 0 -30 Z", W, INK, 5) + P("M0 -30 V42 M-48 -16 Q-30 -22 -14 -12 M-48 4 Q-30 -2 -14 8 M48 -16 Q30 -22 14 -12 M48 4 Q30 -2 14 8", s="#1d4ed8", sw=5)
def tune(col="#7c3aed"): return P("M-20 34 V-36 L32 -48 V22", s=INK, sw=8) + P("M-20 -26 L32 -38", s=INK, sw=14) + E(-32, 36, 17, 13, col, INK, 4) + E(20, 24, 17, 13, col, INK, 4)
def ball(): return C(0, 0, 44, "#ef4444", INK, 5) + P("M-44 0 Q0 -30 44 0 Q0 30 -44 0 Z", "#fde047", INK, 4)
def paint(): return P("M-62 4 C-62 -52 52 -60 62 -8 C66 20 34 10 28 24 C22 44 -10 52 -34 40 C-52 32 -62 22 -62 4 Z", "#e7d8b9", INK, 5) + "".join(C(x, y, 10, c, INK, 3) for x, y, c in ((-38, -4, "#dc2626"), (-18, -28, "#f59e0b"), (12, -32, "#16a34a"), (38, -14, "#1d4ed8"), (-26, 20, "#7c3aed")))
def xylophone(): return "".join(R(-66 + i*22, -46 + i*5, 19, 92 - i*10, c, 5, INK, 3) for i, c in enumerate(("#dc2626", "#f97316", "#facc15", "#22c55e", "#0ea5e9", "#7c3aed")))
def piggy(): return P("M-34 24 V46 M28 24 V46", s=INK, sw=22) + P("M-34 24 V44 M28 24 V44", s="#f9a8d4", sw=15) + E(0, 0, 58, 40, "#f9a8d4", INK, 5) + E(56, 2, 13, 17, "#f472b6", INK, 4) + P("M16 -34 L34 -56 L42 -28 Z", "#f472b6", INK, 4) + C(34, -10, 5, INK) + P("M-16 -38 H10", s=INK, sw=8) + C(-4, -62, 17, "#fbbf24", INK, 4)
def percent(): return C(0, 0, 44, "#0f766e", INK, 5) + mid(0, 19, "%", 54, W, True)
def coins(): return "".join(E(x, 40 - i*13, 28, 10, "#fbbf24", INK, 3) for x, n in ((-34, 3), (32, 6)) for i in range(n))
def dress(): return P("M-16 -52 L-8 -40 H8 L16 -52 L26 -46 L16 -4 L48 50 H-48 L-16 -4 L-26 -46 Z", "#c026d3", INK, 4) + P("M-16 -4 H16", s="#fde047", sw=8)
def lipstick(): return R(-16, 8, 32, 48, "#1f2937", 4, INK, 4) + R(-13, -14, 26, 24, "#fbbf24", 2, INK, 4) + P("M-10 -14 V-40 L10 -54 V-14 Z", "#e11d48", INK, 4)
def bike(): return "".join(C(x, 18, 27, W, INK, 6) for x in (-42, 42)) + P("M-42 18 L-18 -22 H24 L42 18 M-18 -22 L0 18 L24 -22 M-42 18 H0", s="#db2777", sw=8) + P("M24 -22 L18 -44 H36 M-28 -34 H-8 M-18 -22 V-34", s=INK, sw=7)
def doll(): return (P("M-46 0 C-60 -80 60 -80 46 0 C54 40 44 66 34 70 H-34 C-44 66 -54 40 -46 0 Z", "#f59e0b", INK, 4) + limb([(-24, 86), (-52, 150)], 16, SKIN) + limb([(24, 86), (52, 150)], 16, SKIN) + limb([(-18, 210), (-20, 280)], 18, SKIN) + limb([(18, 210), (20, 280)], 18, SKIN)
    + P("M-28 70 H28 L22 130 L66 222 H-66 L-22 130 Z", "#ec4899", INK, 5) + P("M-22 130 H22", s=W, sw=9) + R(-11, 44, 22, 28, SKIN, 5, "none", 0) + C(0, 4, 42, SKIN, INK, 4) + P("M-42 2 C-38 -48 38 -48 42 2 C24 -10 10 -24 4 -30 C-8 -14 -26 -4 -42 2 Z", "#f59e0b", INK, 3) + C(-15, 8, 5, INK) + C(15, 8, 5, INK) + P("M-11 24 Q0 34 11 24", s="#be185d", sw=5) + P("M-2 -50 L-28 -66 V-34 Z M2 -50 L28 -66 V-34 Z", "#db2777", INK, 4))
def guitar(): return turn(35, R(-9, -150, 18, 130, "#78350f", 2, INK, 4) + P("M-16 -184 L18 -190 L14 -146 H-12 Z", "#1f2937", INK, 4) + P("M-30 -40 L-12 -18 H12 L30 -40 L44 -26 C28 0 34 14 48 34 C64 70 34 92 0 90 C-34 92 -64 70 -48 34 C-34 14 -28 0 -44 -26 Z", "#dc2626", INK, 5) + P("M-24 8 H24 M-24 34 H24", s=INK, sw=10) + R(-20, 58, 40, 12, "#e5e7eb", 2, INK, 3) + P("M-4 -182 V62 M4 -182 V62", s="#e5e7eb", sw=2))
def drums(): return P("M-92 -62 L-70 78 M92 -62 L70 78", s="#94a3b8", sw=7) + E(-92, -64, 44, 9, "#fbbf24", INK, 4) + E(92, -64, 44, 9, "#fbbf24", INK, 4) + R(-58, -44, 48, 40, "#1d4ed8", 5, INK, 4) + R(10, -44, 48, 40, "#1d4ed8", 5, INK, 4) + C(0, 38, 48, "#1d4ed8", INK, 6) + C(0, 38, 36, W, INK, 4)
def frog(): return (E(0, 120, 86, 100, "#22c55e", INK, 6) + E(0, 136, 54, 74, "#bbf7d0", INK, 4) + limb([(-70, 90), (-122, 40), (-136, -14)], 30, "#22c55e") + limb([(70, 90), (116, 130)], 30, "#22c55e") + E(-66, 210, 52, 20, "#16a34a", INK, 5) + E(66, 210, 52, 20, "#16a34a", INK, 5)
    + C(-44, -62, 32, "#22c55e", INK, 6) + C(44, -62, 32, "#22c55e", INK, 6) + E(0, -4, 94, 66, "#22c55e", INK, 6) + "".join(C(x, -64, 20, W, INK, 4) + C(x + 3, -62, 9, INK) for x in (-44, 44)) + P("M-52 8 Q0 54 52 8", s=INK, sw=7) + C(-64, 0, 11, "#f9a8d4", "none", 0) + C(64, 0, 11, "#f9a8d4", "none", 0))
def bear():
    return (E(0, 120, 92, 104, "#b45309", INK, 6) + E(0, 136, 56, 74, "#fde68a", INK, 4) + limb([(-74, 80), (-124, 40), (-140, -14)], 36, "#b45309") + limb([(74, 80), (124, 40), (140, -14)], 36, "#b45309") + "".join(E(x, 210, 50, 24, "#92400e", INK, 5) + C(x*1.05, -72, 30, "#b45309", INK, 6) + C(x*1.05, -72, 14, "#fde68a", "none", 0) for x in (-62, 62))
    + E(0, -14, 96, 82, "#b45309", INK, 6) + E(0, 14, 48, 38, "#fde68a", INK, 4) + "".join(C(x, -34, 10, INK) + C(x + 3, -38, 3, W, "none", 0) for x in (-38, 38)) + E(0, -2, 17, 12, INK) + P("M0 8 V20 M-22 20 Q0 44 22 20", s=INK, sw=6))
def balloons(): return "".join(P(f"M{x} {y + 34} Q{x/2} 70 0 110", s=INK, sw=4) + E(x, y, 27, 34, c, INK, 4) for x, y, c in ((-44, 0, "#38bdf8"), (44, 0, "#fde047"), (0, -26, "#f472b6")))
def kite(): return P("M0 90 C-30 120 30 140 0 176", s=INK, sw=5) + P("M0 -80 L56 0 L0 90 L-56 0 Z", "#ef4444", INK, 5) + P("M0 -80 L56 0 H0 Z M0 90 L-56 0 H0 Z", "#fde047", INK, 4)
def tablet_film(): return R(-54, -38, 108, 76, "#1f2937", 8, INK, 4) + P("M-16 -22 L26 0 L-16 22 Z", W, "none", 0)
def pad(): return gamepad()
def pencil(): return turn(40, R(-13, -58, 26, 84, "#facc15", 2, INK, 4) + P("M-13 26 L0 56 L13 26 Z", "#fde68a", INK, 4) + R(-13, -72, 26, 18, "#f472b6", 4, INK, 4))
def heart(): return P("M0 44 C-70 0 -46 -50 -14 -40 C-4 -38 0 -26 0 -20 C0 -26 4 -38 14 -40 C46 -50 70 0 0 44 Z", "#dc2626", INK, 5)
def calendar(): return R(-44, -38, 88, 84, W, 8, INK, 5) + B(-41, -35, 82, 24, "#1d4ed8") + "".join(R(-32 + c*24, -2 + r*21, 15, 13, "#94a3b8" if (r, c) != (1, 1) else "#dc2626", 2, "none", 0) for r in range(2) for c in range(3)) + P("M-22 -48 V-30 M22 -48 V-30", s=INK, sw=8)
def helper(): return telephone("#1d4ed8")
def modern_house():   # large glass house with a pool, 800 wide
    b = B(0, 56, 800, 544, "#1e3a5f") + C(724, 186, 30, "#fef3c7", "none", 0) + P("M0 360 L150 250 L300 340 L520 230 L800 350 V460 H0 Z", "#16324f", "none", 0)
    b += R(220, 190, 420, 116, "#e2e8f0", 2, INK, 5) + R(120, 306, 560, 120, "#cbd5e1", 2, INK, 5) + B(200, 178, 460, 18, "#334155") + B(100, 298, 600, 16, "#334155")
    b += "".join(R(x, 212, 86, 76, "#fde68a", 1, INK, 4) for x in (240, 340, 440, 540)) + "".join(R(x, 330, 112, 96, "#fcd34d", 1, INK, 4) for x in (150, 280, 410, 540))
    b += B(0, 426, 800, 174, "#475569") + P("M150 446 H650 L720 500 H80 Z", "#38bdf8", "#e2e8f0", 8) + P("M220 466 H400 M340 484 H590", s="#bae6fd", sw=6)
    return b + G(60, 400, 1.1, pic_tree(0, 0)) + G(745, 390, 1.2, pic_tree(0, 0))

# ---------- The pictures ----------
def learning():
    b = B(0, 56, 800, 544, "#fde047") + pill(170, 76, 460, 78, "Learn and play", "#1d4ed8", 48) + G(90, 118, .75, star(60, "#f97316")) + G(710, 118, .75, star(60, "#22c55e"))
    for x, y, a, t, c, bg in ((50, 180, lion(), "Zoo", "#ea580c", "#bae6fd"), (420, 180, treasure(), "Map", "#1d4ed8", "#dcfce7"), (50, 390, barn(), "Farm", "#15803d", "#bae6fd"), (420, 390, bed(), "My room", "#be185d", "#fce7f3")):
        b += tile(x, y, 330, 192, a, t, c, 1.05, 38, bg)
    save("learning-site-for-children", 800, 600, site(b))
def money():
    b = B(0, 56, 800, 90, "#1e3a5f") + T(30, 116, "The Money Guide", 44, W, True) + B(0, 146, 800, 54, "#e2e8f0") + "".join(T(x, 184, t, 30, "#1e3a5f", True) for x, t in ((30, "Savings"), (210, "Pensions"), (400, "Mortgages"), (610, "Tax")))
    b += R(30, 224, 350, 346, "#1d5f8a", 6, INK, 3) + G(200, 330, 1.35, piggy()) + para(50, 476, ("*Compare bank*", "*accounts*"), 40, 48, "start").replace(f'fill="{INK}"', f'fill="{W}"')
    for i, (a, t, d) in enumerate(((percent(), "Best rates", "Updated today"), (coins(), "Pay off debt", "In six steps"), (house(), "Buying a home", "What it costs"))):
        y = 224 + i*118
        b += R(400, y, 370, 110, "#f8fafc", 6, "#94a3b8", 3) + G(454, y + (55, 48, 55)[i], (.8, .62, .28)[i], a) + T(510, y + 48, t, 34, "#1e3a5f", True) + T(510, y + 88, d, 30, "#475569")
    save("money-site-for-adults", 800, 600, site(b))
def playtime():
    b = B(0, 56, 800, 544, "#7dd3fc") + "".join(C(x, y, r, W, "none", 0) for x, y, r in ((90, 250, 40), (130, 230, 50), (180, 255, 36), (640, 240, 40), (690, 222, 48), (735, 248, 34)))
    b += P("M0 470 Q200 390 420 470 T800 450 V600 H0 Z", "#4ade80", INK, 5) + name(400, 140, "Playtime!", size=84, col="#be185d")
    b += "".join(G(x, y, s, star(74, c)) for x, y, s, c in ((90, 130, .85, "#fde047"), (710, 130, .85, "#fb923c")))
    for x, a, t, c in ((40, tablet_film(), "Watch", "#ea580c"), (290, ball(), "Games", "#1d4ed8"), (540, tune(), "Songs", "#7c3aed")):
        b += tile(x, 190, 220, 220, a, t, c, 1.35, 42, "#fef9c3")
    b += tile(170, 432, 220, 154, book(), "Stories", "#be185d", .8, 38, "#fef9c3") + tile(420, 432, 220, 154, paint(), "Colour in", "#15803d", .8, 38, "#fef9c3")
    save("site-for-children-under-six", 800, 600, site(b))
def dolls():
    b = B(0, 56, 800, 544, "#fce7f3") + B(0, 56, 800, 100, "#db2777") + name(420, 126, "Doll World", size=60, col=W) + "".join(G(x, 106, .62, heart()) for x in (170, 670))
    b += "".join(C(x, y, 12, "#fbcfe8", "none", 0) for x, y in ((40, 200), (250, 230), (30, 420), (260, 540), (240, 360))) + G(145, 268, 1.06, doll())
    for x, y, a, t, c in ((290, 180, dress(), "Dress up", "#a21caf"), (540, 180, lipstick(), "Make-up", "#be123c"), (290, 390, bike(), "Outdoors", "#7e22ce"), (540, 390, house("#fbcfe8", "#db2777"), "Doll house", "#be185d")):
        b += tile(x, y, 230, 192, a, t, c, .5 if t == "Doll house" else 1.1, 36, W)
    save("doll-site", 800, 600, site(b))
def houses():
    b = modern_house() + B(0, 56, 800, 76, "#0f172a") + T(30, 110, "Grand Estates", 44, "#fcd34d", True) + T(770, 108, "Homes for sale", 32, W, False, "end")
    b += R(30, 462, 480, 118, "#0f172a", 8, "#fcd34d", 4) + T(54, 514, "$32,500,000", 46, W, True) + T(54, 560, "7 bedrooms, 9 bathrooms", 32, "#e2e8f0") + R(536, 490, 234, 72, "#fcd34d", 8, INK, 4) + mid(653, 538, "Book a visit", 34, INK, True)
    save("expensive-house-site", 800, 600, site(b))
def rock():
    b = B(0, 56, 800, 544, "#111827") + T(30, 124, "ROCK LEGENDS", 52, "#fbbf24", True) + B(0, 146, 800, 52, "#b91c1c") + "".join(T(x, 183, t, 32, W, True) for x, t in ((30, "News"), (180, "Songs"), (350, "Videos"), (530, "Reviews")))
    b += R(30, 218, 360, 250, "#312e81", 4, "#e5e7eb", 3) + P("M60 221 L200 465 H300 L120 221 Z M370 221 L170 465 H90 L320 221 Z", "#6366f1", "none", 0) + G(180, 372, .86, guitar())
    b += R(410, 218, 360, 250, "#4c1d95", 4, "#e5e7eb", 3) + P("M430 221 L550 465 H650 L490 221 Z M750 221 L640 465 H530 L690 221 Z", "#8b5cf6", "none", 0) + G(590, 362, 1.12, drums())
    b += para(210, 516, ("*Top ten guitar*", "*solos of all time*"), 36, 44).replace(f'fill="{INK}"', f'fill="{W}"') + para(590, 516, ("*Drum lessons from*", "*the 1970s*"), 36, 44).replace(f'fill="{INK}"', f'fill="{W}"')
    save("classic-rock-site", 800, 600, site(b))
def contrast():
    b = B(0, 56, 800, 544, "#0b1a5c") + T(40, 132, "Easy to see news", 58, W, True) + P("M40 156 H760", s=W, sw=5)
    for i, t in enumerate(("Today's weather", "Local buses", "Audio books")):
        b += T(76, 226 + i*74, f'<tspan text-decoration="underline">{t}</tspan>', 50, "#fde047", True) + C(50, 210 + i*74, 9, "#fde047", "none", 0)
    b += R(40, 418, 340, 80, "#fde047", 10, W, 4) + mid(210, 474, "Bigger text", 46, "#0b1a5c", True) + R(420, 418, 340, 80, "#fde047", 10, W, 4) + mid(590, 474, "Read aloud", 46, "#0b1a5c", True)
    save("high-contrast-site", 800, 600, site(b + T(40, 560, "Call us for help: 555 0142", 44, W, True)))
def bright():
    b = B(0, 56, 800, 544, "#facc15") + "".join(C(60 + i*80, 98, 27, c, INK, 4) for i, c in enumerate(("#0ea5e9", "#f97316", "#a21caf", "#dc2626"))) + G(60, 98, .28, pad()) + G(140, 98, .34, tablet_film()) + G(220, 98, .3, pencil()) + G(300, 98, .34, heart().replace("#dc2626", "#ffffff")) + T(376, 114, "Fun Time", 50, "#1e3a8a", True)
    b += tile(30, 144, 440, 430, "", "Feed the frog", "#c2410c", 1, 46, "#fb923c") + G(250, 296, .84, frog()) + "".join(G(x, y, 1, E(-9, -7, 11, 7, "#e0f2fe", INK, 2) + E(9, -7, 11, 7, "#e0f2fe", INK, 2) + E(0, 2, 11, 8, INK)) for x, y in ((90, 200), (400, 190), (420, 330)))
    b += tile(495, 144, 275, 205, paint(), "Paint", "#7e22ce", 1.15, 44, "#f0abfc") + tile(495, 369, 275, 205, xylophone(), "Music", "#15803d", 1.1, 44, "#86efac")
    save("bright-site-for-children", 800, 600, site(b))
def funday():
    b = B(0, 56, 800, 544, "#a855f7") + P("M0 56 H260 L0 330 Z", "#f97316", "none", 0) + P("M800 56 H520 L800 360 Z", "#dc2626", "none", 0) + P("M0 480 Q200 420 400 470 T800 440 V600 H0 Z", "#4ade80", "none", 0)
    b += G(380, 316, 1.1, bear()) + C(130, 170, 92, "#fde047", INK, 6) + para(130, 160, ("*Fun*", "*Day!*"), 56, 56)
    b += G(716, 196, .72, kite()) + G(105, 400, 1.15, tune("#38bdf8")) + G(680, 446, .72, balloons())
    for x, y, t, c in ((470, 74, "Videos", "#1d4ed8"), (570, 330, "Games", "#c2410c"), (24, 478, "Songs", "#7e22ce"), (560, 520, "Parties", "#be185d")):
        b += pill(x, y, 210, 66, t, c, 42)
    save("site-for-young-children", 800, 600, site(b))
def teens():
    b = B(0, 56, 800, 544, "#1f2937") + T(30, 122, "Teen Zone", 52, W, True) + R(510, 76, 260, 54, W, 8, "#94a3b8", 3) + T(528, 114, "Search", 32, "#64748b") + G(738, 98, .32, magnifier())
    b += "".join(T(x, 184, t, 32, "#7dd3fc", True) for x, t in ((30, "Study"), (170, "Music"), (310, "Gaming"), (470, "Sport"), (610, "Clubs")))
    b += R(30, 212, 360, 174, "#0f766e", 8, INK, 3) + G(104, 300, .82, book()) + para(180, 288, ("*Homework*", "*help*"), 38, 46, "start").replace(f'fill="{INK}"', f'fill="{W}"')
    b += R(410, 212, 360, 174, "#4338ca", 8, INK, 3) + G(490, 300, .85, pad()) + para(582, 288, ("*Game*", "*reviews*"), 38, 46, "start").replace(f'fill="{INK}"', f'fill="{W}"')
    b += R(30, 406, 740, 168, "#f8fafc", 8, INK, 3) + T(56, 448, "Three exam tips", 38, INK, True) + "".join(C(70, 477 + i*37, 6, "#0f766e", "none", 0) + T(90, 488 + i*37, t, 32) for i, t in enumerate(("Plan your week", "Take short breaks", "Test yourself"))) + G(630, 494, 1.15, pencil())
    save("site-for-teenagers", 800, 600, site(b))
def seniors():
    b = B(0, 56, 800, 544, W) + T(30, 124, "Active Over 60", 54, "#0f3d3a", True) + T(30, 176, "Click a picture to start.", 40, INK)
    for i, (a, t, s) in enumerate(((heart(), "Health", 1), (piggy(), "Money", .85), (book(), "Courses", .95), (calendar(), "Events", 1), (people("#0f766e"), "Friends", 1.2), (helper(), "Get help", 1))):
        x, y = 30 + (i % 3)*250, 202 + (i // 3)*192
        b += R(x, y, 240, 180, "#ecfdf5", 12, "#0f3d3a", 4) + G(x + 120, y + (68 if t != "Friends" else 50), s*.95, a) + mid(x + 120, y + 160, t, 42, "#0f3d3a", True)
    save("site-for-seniors", 800, 600, site(b))
def crowded():
    b = B(0, 0, 800, 600, "#d6d3d1") + B(0, 0, 800, 44, "#1e3a8a") + T(16, 32, "Records Search Manager", 28, W, True) + T(14, 76, "File  Edit  Records  View  Tools  Admin  Window  Help", 24)
    cols = ("#dc2626", "#1d4ed8", "#16a34a", "#f59e0b", "#7c3aed", "#0f766e", "#475569")
    for r in range(2):
        b += "".join(R(14 + i*41, 90 + r*42, 35, 35, "#f5f5f4", 3, "#78716c", 2) + (C(31 + i*41, 107 + r*42, 9, cols[(i*3 + r) % 7], INK, 2) if (i + r) % 3 == 0 else R(22 + i*41, 98 + r*42, 19, 19, cols[(i*2 + r) % 7], 2, INK, 2) if (i + r) % 3 == 1 else P(f"M{22 + i*41} {118 + r*42} L{31 + i*41} {97 + r*42} L{40 + i*41} {118 + r*42} Z", cols[(i + r) % 7], INK, 2)) for i in range(19))
    b += "".join(R(14 + i*128, 180, 126, 38, "#f5f5f4" if i == 0 else "#a8a29e", 5, "#57534e", 2) + mid(77 + i*128, 207, t, 22, INK, i == 0) for i, t in enumerate(("Full", "Guided", "By name", "By class", "By date", "Expert")))
    b += R(8, 216, 784, 336, "#f5f5f4", 2, "#57534e", 2) + T(24, 246, "Terms (use AND, OR, NOT, *, ?)", 22) + box(24, 254, 520, 34, "ref AND NOT closed", 22)
    b += T(24, 322, "Start", 22) + drop(84, 300, 170, 32, "01/04/2024", 22) + T(280, 322, "End", 22) + drop(330, 300, 170, 32, "31/03/2026", 22)
    b += R(24, 346, 220, 196, W, 2, "#57534e", 2) + "".join(R(34, 356 + i*26, 14, 14, W, 1, INK, 2) + P(f"M37 {363 + i*26} h8 m-4 -4 v8", s=INK, sw=2) + T(58, 371 + i*26, t, 20) for i, t in enumerate(("Age range", "Category", "Location", "Outcome", "Region", "Status", "Type")))
    b += "".join(R(256, 356 + i*46, 130, 36, "#d6d3d1", 3, INK, 2) + mid(321, 381 + i*46, t, 20) for i, t in enumerate(("Add &gt;", "&lt; Remove", "&lt;&lt; Clear all", "Invert")))
    b += R(398, 346, 220, 196, W, 2, "#57534e", 2) + "".join(P(f"M410 {362 + i*26} h{12 + 14*(i % 3)}", s="#78716c", sw=2) + T(428 + 14*(i % 3), 369 + i*26, t, 20) for i, t in enumerate(("Region", "North", "Zone 4", "Status", "Open", "Level 2", "Type")))
    b += "".join(check(640, 256 + i*32, i % 2 == 0, 22) + T(672, 274 + i*32, t, 20) for i, t in enumerate(("Exact", "Archive", "Fuzzy"))) + "".join(R(636, 366 + i*44, 146, 36, "#d6d3d1", 3, INK, 2) + mid(709, 391 + i*44, t, 20) for i, t in enumerate(("Search", "Defaults", "Export...", "Close")))
    save("complicated-program", 800, 600, b + B(0, 560, 800, 40, "#a8a29e") + T(14, 588, "For help, press F1      Record 0 of 18,204      Filter: ON", 22) + R(2, 2, 796, 596, "none", 0, INK, 4))

if __name__ == "__main__":
    for f in (learning, money, playtime, dolls, houses, rock, contrast, bright, funday, teens, seniors, crowded): f()
