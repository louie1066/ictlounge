"""Draws the Effects of ICT on Health lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_5_drawings.py. Run: python3 scripts/effects_health_diagrams.py"""
from unit_5_drawings import *
save = saver("health")

def put(x, y, w, ls, a, p, size=34): return lead(*a, *p) + tag(x, y, w, ls, size)   # a label centred on x, y with a line from a to the part at p
def labelled():
    b = B(0, 0, 800, 600, "#ffffff") + B(0, 562, 800, 38, FLOOR) + G(40, 80, .86, sit_well())
    b += put(96, 150, 170, ("Straight", "back"), (130, 200), (246, 320)) + put(392, 56, 340, ("Eyes level with the", "top of the screen"), (350, 106), (314, 202)) + put(692, 110, 200, ("Screen at", "arm's length"), (680, 160), (606, 250))
    b += put(100, 440, 180, ("Seat at the", "right height"), (186, 450), (212, 448)) + put(650, 456, 160, ("Straight", "wrists"), (574, 440), (430, 362)) + put(600, 566, 170, ("Feet flat",), (516, 566), (446, 556))
    save("sitting-at-a-computer", 800, 600, b)
def chair_parts():
    b = B(0, 0, 800, 600, "#ffffff") + G(400, 330, 1, P("M0 60 V190", s=INK, sw=30) + P("M0 60 V190", s="#94a3b8", sw=20) + P("M-130 232 L0 196 L130 232 M0 196 V226", s=INK, sw=26) + P("M-130 232 L0 196 L130 232 M0 196 V226", s="#475569", sw=17) + "".join(C(x, y, 15, INK) for x, y in ((-130, 244), (0, 244), (130, 244)))
        + P("M-84 20 Q-120 20 -116 -40", s=INK, sw=20) + turn(-4, R(-146, -300, 54, 270, "#475569", 26, INK, 5) + P("M-119 -270 V-60", s="#64748b", sw=12)) + R(-120, 14, 240, 50, "#475569", 24, INK, 5)
        + P("M-20 20 V-60", s=INK, sw=17) + R(-60, -84, 130, 28, "#334155", 13, INK, 5) + P("M30 74 H124", s=INK, sw=17) + P("M34 74 H120", s="#f59e0b", sw=9) + P("M-30 78 H-112", s=INK, sw=17) + P("M-34 78 H-108", s="#f59e0b", sw=9))
    b += lead(210, 130, 290, 160) + tag(120, 90, 210, ("Backrest", "tilts"), 34) + lead(570, 214, 466, 256) + tag(660, 170, 230, ("Armrest goes", "up and down"), 34) + lead(576, 424, 518, 406) + tag(676, 390, 230, ("Lever: seat", "up and down"), 34) + lead(200, 420, 296, 409) + tag(120, 390, 210, ("Lever:", "tilt back"), 34)
    save("adjustable-chair", 800, 600, b)
def headache():
    b = B(0, 0, 800, 600, "#e0ecf7") + R(-10, 470, 820, 140, WOOD, 0, INK, 4) + G(270, 232, 2, bust("#7c3aed", "#1f2937", "sad"))
    b += limb([(120, 470), (110, 330), (196, 226)], 34, "#7c3aed") + C(200, 220, 25, SKIN, INK, 4) + glow(330, 164, 50, 42) + ouch(330, 164, 1.2)
    save("headache-at-a-screen", 800, 600, b + G(620, 380, 2, laptop("".join(P(f"M-42 {-40 + i*13} H{(40, 22, 34, 12)[i]}", s="#475569", sw=5) for i in range(4)))))
def wrist():
    fingers = "".join(limb([(470 + dx, 250 + dy), (580 + ex, 190 + ey)], 40, SKIN) for dx, dy, ex, ey in ((0, -30, 40, -60), (24, 4, 90, -10), (24, 40, 92, 46), (6, 74, 60, 100)))
    b = B(0, 0, 800, 600, "#eff6ff") + fingers + limb([(400, 190), (450, 90)], 42, SKIN) + P("M20 250 L290 250 C340 190 420 170 480 200 C540 240 540 340 490 370 C420 400 340 390 290 350 L20 370 Z", SKIN, INK, 6) + P("M0 236 H150 V384 H0 Z", "#2563eb", INK, 6)
    b += "".join(P(d, s="#fff7ed", sw=11) for d in ("M170 300 H330", "M340 300 L470 230", "M344 304 L490 276", "M344 310 L490 312", "M338 316 L470 348")) + glow(312, 302, 92, 84) + ouch(312, 302, 2)
    save("painful-wrist", 800, 600, b + name(312, 510, "Swollen, painful wrist", size=42, col="#991b1b"))
def walker(x, y, s=1, col="#0f766e"):   # person walking to the right, feet at y 0
    return G(x, y, s, limb([(0, -170), (-26, -92), (-66, -22)], 34, "#334155") + P("M-88 -4 L-78 -26 L-52 -14 L-30 0 Z", "#111827", INK, 3) + limb([(-6, -282), (-40, -220), (-70, -170)], 24, col) + limb([(0, -170), (36, -96), (40, -20)], 38, "#475569") + P("M18 0 V-20 H52 Q82 -14 84 0 Z", "#111827", INK, 3)
             + limb([(0, -330), (0, -312)], 24, SKIN) + limb([(0, -276), (0, -230), (0, -190)], 66, col) + G(6, -374, 1, side_head()) + limb([(4, -278), (34, -220), (80, -206)], 26, col) + C(88, -204, 14, SKIN, INK, 3))
def take_break():
    b = B(0, 0, 800, 600, "#fefce8") + floor_line() + desk(30, 352, 290) + R(48, 362, 18, 198, "#a47a4d", 2, INK, 4) + G(150, 296, 1.05, laptop("", "#bfdbfe")) + chair(330, 424, 408) + walker(600, 562, 1.12) + ar(690, 130, 776, 130, OK, 11, 26) + name(230, 90, "Break time", size=52) + C(230, 176, 48, "#ffffff", INK, 6) + P("M230 176 V144 M230 176 H252", s=INK, sw=7)
    save("take-a-break", 800, 600, b)
def backache():
    b = B(0, 0, 800, 600, "#ffedd5") + P("M210 600 C210 420 250 300 300 250 H500 C550 300 590 420 590 600 Z", "#60a5fa", INK, 6) + R(362, 176, 76, 90, SKIN, 14, INK, 5) + C(400, 122, 82, "#5b3a1e", INK, 6)
    b += "".join(R(380, 236 + i*36, 40, 25, "#fff7ed", 8, INK, 3) for i in range(9)) + glow(400, 452, 92, 108) + ouch(400, 456, 1.9)
    b += limb([(296, 292), (178, 440), (322, 500)], 54, "#3b82f6") + C(334, 502, 32, SKIN, INK, 5)
    save("back-pain", 800, 600, b + tag(660, 100, 220, ("Lower", "back pain"), 40) + lead(650, 150, 470, 420))
def postures():
    b = B(0, 0, 1000, 750, "#ffffff") + B(6, 6, 486, 738, "#fee2e2", 16) + B(508, 6, 486, 738, "#dcfce7", 16) + P("M20 514 H478 M522 514 H980", s="#78716c", sw=6)
    b += G(-66, 122, .7, sit_badly()) + G(420, 122, .7, sit_well()) + T(28, 78, "Incorrect", 60, "#991b1b", True) + T(530, 78, "Correct", 60, "#166534", True) + bad(438, 60, .95) + good(940, 60, .95)
    for i, (l, r) in enumerate((("Curved back", "Straight back"), ("Screen too low", "Screen just below eyes"), ("Feet off the floor", "Feet flat on the floor"))): b += T(34, 580 + i*62, l, 43, INK, True) + T(526, 580 + i*62, r, 40, INK, True)
    save("incorrect-and-correct-posture-2", 1000, 750, b)
def measured():
    b = B(0, 0, 800, 600, "#f0f9ff") + floor_line() + sit_well(20)
    b += P("M372 146 V70 M634 150 V70", s="#64748b", sw=3) + ar(500, 92, 378, 92, WIFI, 6, 17) + ar(500, 92, 628, 92, WIFI, 6, 17) + tag(503, 40, 250, ("45 to 75 cm",), 38)
    b += put(654, 440, 250, ("Knees at a", "right angle"), (620, 480), (462, 400), 36) + put(110, 100, 200, ("Sit back in", "the chair"), (130, 152), (262, 280))
    save("correct-sitting-position", 800, 600, b)
def screen_adjust():
    m = R(-200, -140, 400, 262, "#1f2933", 14, INK, 5) + R(-184, -124, 368, 230, "#bfdbfe", 3, "none", 0) + P("M-184 60 Q-80 -30 30 40 T184 20 V106 H-184 Z", "#4ade80", "none", 0) + C(110, -74, 28, "#fde047", "none", 0)
    b = B(0, 0, 800, 600, "#ffffff") + R(286, 536, 230, 24, "#6b7280", 10, INK, 4) + R(382, 330, 38, 210, "#9ca3af", 4, INK, 4) + G(400, 216, 1.05, m)
    b += ar(690, 250, 690, 130, OK, 13, 30) + ar(690, 270, 690, 390, OK, 13, 30) + name(690, 90, "Height", size=42) + P("M120 118 Q62 216 120 314", s=WIFI, sw=13) + P("M134 96 L132 142 L98 120 Z M134 336 L132 290 L98 312 Z", WIFI, "none", 0) + name(100, 400, "Tilt", size=42)
    save("adjustable-screen", 800, 600, b)
def footrest():
    legs = limb([(120, 176), (420, 190), (452, 408)], 92, "#334155") + turn(-14, P("M410 470 V410 H498 Q590 424 594 470 Z", "#ffffff", INK, 5) + P("M410 470 H594", s=PAIN, sw=12), 452, 450)
    b = B(0, 0, 800, 600, "#ecfeff") + floor_line() + R(-20, 232, 360, 50, "#475569", 22, INK, 5) + R(118, 282, 34, 210, "#94a3b8", 3, INK, 4) + P("M20 540 L135 498 L250 540", s=INK, sw=24) + "".join(C(x, 546, 14, INK) for x in (20, 250)) + R(560, 60, 260, 26, WOOD, 4, INK, 5) + R(740, 86, 26, 474, "#a47a4d", 2, INK, 4)
    b += P("M388 556 L412 487 L640 430 L640 556 Z", "#64748b", INK, 5) + legs
    save("footrest", 800, 600, b + lead(690, 300, 616, 500) + tag(660, 270, 200, ("Footrest",), 42))
def tired_eye():
    b = B(0, 0, 800, 600, "#fde8d7") + P("M90 300 C220 120 580 120 710 300 C580 470 220 470 90 300 Z", "#ffffff", INK, 9) + '<clipPath id="e"><path d="M90 300 C220 120 580 120 710 300 C580 470 220 470 90 300 Z"/></clipPath><g clip-path="url(#e)">' + "".join(P(d, s="#ef4444", sw=5) for d in ("M100 300 L170 284 L206 296 M170 284 L200 256", "M130 340 L200 336 L232 356 M200 336 L236 320", "M160 250 L214 230", "M700 300 L630 284 L596 296 M630 284 L602 254", "M670 344 L600 338 L566 360 M600 338 L566 322", "M640 246 L588 226")) + C(400, 296, 128, "#3b82f6", INK, 7) + C(400, 296, 60, "#0b1220") + G(432, 262, .34, R(-60, -45, 120, 90, "#e0f2fe", 4, "none", 0) + "".join(P(f"M-44 {-24 + i*22} H{(44, 20, 34)[i]}", s="#0369a1", sw=9) for i in range(3))) + P("M90 300 C220 176 580 176 710 300 L710 100 H90 Z", "#f3c9a5", INK, 7) + "</g>"
    b += P("M90 300 C220 120 580 120 710 300 C580 470 220 470 90 300 Z", s=INK, sw=9) + "".join(P(f"M{x} {y} L{x2} {y2}", s=INK, sw=8) for x, y, x2, y2 in ((180, 210, 140, 160), (280, 172, 256, 112), (400, 160, 400, 96), (520, 172, 544, 112), (620, 210, 660, 160))) + P("M200 480 Q400 560 600 480", s="#b45309", sw=8)
    save("tired-eye", 800, 600, b)
def glare():
    face = "".join(P(f"M200 {190 + i*42} H{(520, 440, 500, 380, 470)[i]}", s="#475569", sw=11) for i in range(5))
    b = B(0, 0, 800, 600, "#fef9c3") + sun(692, 98, 46) + big_laptop(160, 130, 400, 270, G(0, 0, 1, face) + P("M360 130 H560 V330 Z", "#ffffff", "none", 0) + P("M250 130 H320 L560 370 V400 H520 Z", "#ffffff", "none", 0), "#bfdbfe")
    b += "".join(P(f"M{x} {y} L{x2} {y2}", s="#f59e0b", sw=10) for x, y, x2, y2 in ((606, 150, 540, 190), (640, 196, 566, 270))) + name(360, 546, "Sunlight hides the words", size=44)
    save("screen-glare", 800, 600, b)
def flicker():
    text = lambda dx, dy, o: f'<g opacity="{o}">' + "".join(P(f"M{230 + dx} {150 + dy + i*44} H{(560, 480, 540, 420)[i] + dx}", s="#e2e8f0", sw=14) for i in range(4)) + "</g>"
    s = text(0, 0, 1) + text(16, 15, .45) + text(-14, 26, .3) + "".join(f'<rect x="190" y="{y}" width="420" height="{h}" fill="#e0f2fe" opacity="{o}"/>' for y, h, o in ((120, 14, .5), (196, 40, .28), (288, 20, .55), (332, 12, .4)))
    b = B(0, 0, 800, 600, "#f1f5f9") + big_screen(190, 100, 420, 270, s, "#1e3a8a") + "".join(P(f"M{x} {y} L{x + d*30} {y + 34} L{x + d*4} {y + 48} L{x + d*36} {y + 88}", s="#f59e0b", sw=9) for x, y, d in ((120, 130, -1), (100, 250, -1), (680, 130, 1), (700, 250, 1))) + name(400, 556, "A flickering screen", size=44)
    save("screen-flicker", 800, 600, b)
def rest_eyes():
    b = B(0, 0, 800, 600, "#fef3c7") + frame(420, 60, 330, 320, B(424, 280, 322, 96, "#86efac") + pic_tree(500, 270, .8) + pic_tree(670, 250, .55) + C(690, 124, 28, "#fde047", "#b45309", 4)) + floor_line() + G(250, 562, 1.12, limb([(-14, -170), (-16, -90), (-18, -20)], 36, "#334155") + limb([(16, -170), (18, -90), (18, -20)], 36, "#475569") + "".join(P(f"M{x} 0 V-22 H{x + 34} Q{x + 60} -14 {x + 62} 0 Z", "#111827", INK, 3) for x in (-38, -2)) + limb([(0, -330), (0, -312)], 24, SKIN) + limb([(0, -276), (0, -230), (0, -190)], 66, "#be185d") + G(6, -374, 1, side_head("happy", "#1f2937")) + limb([(0, -278), (-6, -220), (24, -168)], 26, "#be185d") + C(28, -160, 14, SKIN, INK, 3))
    b += P("M316 140 H404", s=WIFI, sw=6) + P("M424 140 L398 126 V154 Z", WIFI, "none", 0)
    save("rest-your-eyes", 800, 600, b + name(585, 450, "Look at something", "far away", size=36))
def quality():
    def scene(x, y, w, h, n):   # the same view with large or small squares
        c = n*3//4; out = ""
        for r in range(c):
            for k in range(n):
                u, v = (k + .5)/n, (r + .5)/c
                col = "#fde047" if (u - .76)**2 + ((v - .26)*.75)**2 < .0125 else "#f8fafc" if v > .3 and v < .46 and abs(u - .36) < (v - .28)*.62 else "#64748b" if abs(u - .36) < (v - .28)*.62 else "#22c55e" if v > .8 - .06*sin(u*7) else "#7dd3fc"
                out += B(round(x + k*w/n, 1), round(y + r*h/c, 1), round(w/n + .4, 1), round(h/c + .4, 1), col)
        return out
    def smooth(x, y, w, h): return B(x, y, w, h, "#7dd3fc") + C(x + w*.76, y + h*.26, w*.11, "#fde047", "none", 0) + P(f"M{x + w*.05} {y + h*.86} L{x + w*.36} {y + h*.26} L{x + w*.67} {y + h*.86} Z", "#64748b", "none", 0) + P(f"M{x + w*.257} {y + h*.46} L{x + w*.36} {y + h*.26} L{x + w*.463} {y + h*.46} L{x + w*.41} {y + h*.42} L{x + w*.36} {y + h*.48} L{x + w*.31} {y + h*.42} Z", "#f8fafc", "none", 0) + P(f"M{x} {y + h*.8} Q{x + w*.3} {y + h*.68} {x + w*.6} {y + h*.8} T{x + w} {y + h*.78} V{y + h} H{x} Z", "#22c55e", "none", 0)
    b = B(0, 0, 800, 600, "#ffffff") + big_screen(38, 90, 320, 240, scene(38, 90, 320, 240, 20), "#7dd3fc") + big_screen(442, 90, 320, 240, smooth(442, 90, 320, 240), "#7dd3fc")
    save("low-and-high-quality-screens", 800, 600, b + name(198, 460, "Low quality", size=44) + name(602, 460, "High quality", size=44) + bad(198, 528, 1) + good(602, 528, 1))
def anti_glare():
    pic = P("M150 330 Q270 220 400 300 T650 270 V400 H150 Z", "#4ade80", "none", 0) + "".join(P(f"M180 {150 + i*38} H{(420, 360, 400)[i]}", s="#475569", sw=11) for i in range(3))
    b = B(0, 0, 800, 600, "#f8fafc") + big_screen(150, 100, 500, 300, pic + P("M150 100 H300 L150 250 Z M150 330 V280 L330 100 H380 Z", "#ffffff", "none", 0), "#bfdbfe")
    b += f'<rect x="410" y="76" width="280" height="350" rx="8" fill="#334155" fill-opacity=".32" stroke="{INK}" stroke-width="12"/>' + R(440, 56, 40, 34, "#1f2933", 5, INK, 3) + R(610, 56, 40, 34, "#1f2933", 5, INK, 3)
    save("anti-glare-screen-cover", 800, 600, b + name(210, 560, "Glare", size=44, col="#991b1b") + name(560, 560, "No glare", size=44, col="#166534"))
def clean():
    dirt = "".join(E(x, y, r, r*.7, "#a16207", "none", 0) for x, y, r in ((200, 140, 14), (250, 220, 9), (180, 300, 17), (290, 330, 11), (330, 160, 8), (230, 370, 8), (310, 260, 13)))
    b = B(0, 0, 800, 600, "#ecfeff") + big_screen(150, 100, 500, 300, dirt + P("M440 180 Q560 120 610 190 M430 330 Q520 400 600 330", s="#ffffff", sw=12) + "".join(P(f"M{x} {y - 18} L{x + 6} {y - 6} L{x + 18} {y} L{x + 6} {y + 6} L{x} {y + 18} L{x - 6} {y + 6} L{x - 18} {y} L{x - 6} {y - 6} Z", "#ffffff", "none", 0) for x, y in ((600, 140), (560, 360), (480, 140))), "#7dd3fc")
    b += limb([(820, 480), (640, 330), (520, 270)], 70, "#0f766e") + limb([(600, 305), (500, 262)], 46, SKIN) + P("M400 200 L500 176 L540 260 L486 330 L396 318 L416 262 Z", "#fde047", INK, 5) + "".join(limb([(500, 236 + i*24), (456, 226 + i*24)], 20, SKIN) for i in range(4))
    save("clean-the-screen", 800, 600, b)
if __name__ == "__main__":
    for f in (labelled, chair_parts, headache, wrist, take_break, backache, postures, measured, screen_adjust, footrest, tired_eye, glare, flicker, rest_eyes, quality, anti_glare, clean): f()
