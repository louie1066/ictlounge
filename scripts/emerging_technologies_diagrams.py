"""Draws the Emerging Technologies lesson's own pictures (no brand names, game characters, logos or third-party art).
Reuses the small drawings in the other scripts. Run: python3 scripts/emerging_technologies_diagrams.py"""
from math import cos, sin, pi
from computer_hardware_diagram import R, C, P, rep
from computer_components_diagrams import mid
from analogue_digital_diagrams import person, bits
from operating_systems_diagrams import pointer, lines
from software_examples import T, B, G, OUT, FONT, INK

SKIN = "#e0ac7e"
def save(name, w, h, body, bg="#ffffff"):
    (OUT / f"emerging-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n{B(0, 0, w, h, bg)}\n{body}\n</svg>\n', encoding="utf-8")
def E(x, y, rx, ry, fill, s=INK, sw=2):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{s}" stroke-width="{sw}"/>'
def clip(i, x, y, w, h, inside, r=0):
    return f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath><g clip-path="url(#{i})">{inside}</g>'
def star(x, y, r, col="#facc15", sw=3):
    pts = [(x + (r if i % 2 == 0 else r*.42)*sin(i*pi/5), y - (r if i % 2 == 0 else r*.42)*cos(i*pi/5)) for i in range(10)]
    return P("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + " Z", col, INK, sw)
def vr(col="#1d4ed8"):      # head and shoulders wearing a VR headset and headphones
    return person(col, True) + R(-46, -20, 92, 44, "#1f2933", 14, INK, 2) + R(-34, -10, 68, 24, "#38bdf8", 8, "none", 0)
def phone(x, y, w, h, inside, i, turn=False):   # a phone; its screen shows `inside` in screen units 0..w, 0..h
    return R(x - 16, y - 16, w + 32, h + 32, "#1f2933", 26, INK, 3) + f'<g transform="translate({x} {y})">{clip(i, 0, 0, w, h, inside, 8)}</g>'
def thumb(x, y, flip=1):
    return G(x, y, 1, f'<g transform="scale({flip} 1)">' + P("M-80 70 C-90 10 -50 -22 -10 -26 C16 -28 22 6 -2 12 C-20 18 -24 44 -30 90 Z", SKIN, INK, 3) + '</g>')
def tag(x, y, text, size=30, fill="#ffffff", col=INK, edge="#1d4ed8"):
    w = len(text)*size*.58 + 26
    return R(x - w/2, y - size*.95, w, size*1.5, fill, 9, edge, 3) + mid(x, y + size*.16, text, size, col, True)
def monster():      # our own friendly creature, standing on 0,0
    return (P("M-52 -6 C-70 -90 -34 -132 0 -132 C34 -132 70 -90 52 -6 C30 6 -30 6 -52 -6 Z", "#a855f7", INK, 4) + E(-24, 0, 20, 10, "#7e22ce") + E(24, 0, 20, 10, "#7e22ce") + P("M-26 -122 L-40 -156 L-8 -132 M26 -122 L40 -156 L8 -132", "#facc15", INK, 4)
            + C(0, -88, 25, "#ffffff", INK, 3) + C(3, -86, 11, "#1f2933") + P("M-22 -46 Q0 -26 22 -46", s=INK, sw=5) + P("M-56 -54 Q-86 -66 -80 -90 M56 -54 Q86 -66 80 -90", s="#a855f7", sw=12))
def armchair(col="#dc2626"):
    return R(-60, 20, 12, 40, "#78350f", 2) + R(48, 20, 12, 40, "#78350f", 2) + R(-62, -78, 124, 84, col, 22, INK, 4) + R(-56, -16, 112, 44, col, 10, INK, 4) + R(-80, -36, 28, 64, col, 13, INK, 4) + R(52, -36, 28, 64, col, 13, INK, 4)
def room(w, h, fl=.68):
    f = h*fl
    return B(0, 0, w, h, "#fef3c7") + B(0, f, w, h - f, "#d6a56b") + "".join(P(f"M{w*i/8 - (4 - i)*w*.02:.0f} {f} L{w*i/8 - (4 - i)*w*.12:.0f} {h}", s="#b98549", sw=2) for i in range(9)) + P(f"M0 {f} H{w}", s="#92643a", sw=5)
def window_(x, y, w, h):
    return R(x, y, w, h, "#7dd3fc", 2, "#ffffff", 12) + P(f"M{x} {y + h} Q{x + w*.3} {y + h*.5} {x + w*.6} {y + h*.8} T{x + w} {y + h*.7} V{y + h} Z", "#22c55e", "none", 0) + P(f"M{x + w/2} {y} V{y + h} M{x} {y + h/2} H{x + w}", s="#ffffff", sw=9) + R(x - 6, y - 6, w + 12, h + 12, "none", 2, "#92643a", 3)
def street(w, h):
    b = B(0, 0, w, h, "#bae6fd")
    for i, (x, bw, bh, c) in enumerate(((0, .17, .5, "#94a3b8"), (.17, .12, .36, "#cbd5e1"), (.71, .12, .4, "#cbd5e1"), (.83, .17, .56, "#94a3b8"))):
        b += B(x*w, h*(.62 - bh), bw*w, bh*h, c) + "".join(B(x*w + bw*w*(.16 + .28*k), h*(.62 - bh) + 16 + r*34, bw*w*.16, 18, "#e0f2fe") for k in range(3) for r in range(int(bh*h/36)))
    return b + B(0, h*.62, w, h*.38, "#86a873") + P(f"M{w*.43} {h*.62} H{w*.57} L{w*.86} {h} H{w*.14} Z", "#475569", "none", 0) + "".join(P(f"M{w/2} {h*(.66 + i*.11)} v{h*.055}", s="#ffffff", sw=5 + i*3) for i in range(3))

# ---------- 1. The three technologies ----------
def brain(r=60):
    pts = [(0, -r), (r*.8, -r*.5), (r*.9, r*.35), (r*.25, r*.85), (-r*.6, r*.7), (-r, 0), (-r*.62, -r*.75), (0, 0)]
    return "".join(P(f"M{pts[a][0]:.0f} {pts[a][1]:.0f} L{pts[b][0]:.0f} {pts[b][1]:.0f}", s="#1d4ed8", sw=5) for a in range(8) for b in range(a + 1, 8) if b == 7 or b - a in (1, 3)) + "".join(C(a, b, 11 if i < 7 else 17, "#38bdf8" if i < 7 else "#facc15", INK, 3) for i, (a, b) in enumerate(pts))
def three():
    ar = phone(-44, -74, 88, 148, B(0, 0, 88, 148, "#bbf7d0") + P("M30 60 L58 60 L88 148 H0 Z", "#94a3b8", "none", 0) + G(44, 118, .52, monster()), "a1")
    body = ""
    for x, fill, art, a, b in ((136, "#dbe7f7", brain(68), "Artificial", "intelligence"), (400, "#fde68a", G(0, -8, 1.15, vr()), "Virtual", "reality"), (664, "#cde8c4", G(0, 0, 1.12, ar), "Augmented", "reality")):
        body += B(x - 126, 12, 252, 440, fill, 18) + G(x, 156, 1.18, art) + mid(x, 372, a, 40, INK, True) + mid(x, 420, b, 40, INK, True)
    save("three-technologies", 800, 464, body)

# ---------- 2. A computer that behaves like a human ----------
def ai_head():
    head = P("M330 560 V478 C262 486 232 470 236 420 L238 384 L204 372 C194 366 196 354 204 342 L240 284 C226 150 318 66 440 66 C574 66 652 160 640 284 C634 352 590 398 586 450 V560 Z", "#1e3a8a", "#7dd3fc", 7)
    body = B(0, 0, 800, 600, "#0b1220") + "".join(bits(x, 60 + i*76, ("1001 0110", "0110 1001", "1100 0101")[(i + int(x > 400)) % 3], 32, "#1f4f7a", "start") for i in range(7) for x in (14, 636)) + head
    body += G(462, 226, 1.75, brain(68)) + E(282, 282, 24, 14, "#e0f2fe") + C(276, 282, 9, "#0b1220")
    save("ai-head", 800, 600, body)

# ---------- 3. A quiz made by AI ----------
def quiz():
    c = "#4338ca"
    body = B(10, 10, 780, 580, "#f8fafc", 16) + R(10, 10, 780, 86, c, 16, "none", 0) + B(10, 60, 780, 36, c) + T(40, 68, "Science quiz", 44, "#ffffff", True) + T(760, 66, "2 of 5", 36, "#ffffff", False, "end")
    body += T(44, 160, "Which planet is closest to the Sun?", 40, INK, True)
    for i, (t, ok) in enumerate((("Venus", 0), ("Mercury", 1), ("Mars", 0))):
        y = 192 + i*94
        body += R(44, y, 712, 78, "#dcfce7" if ok else "#ffffff", 12, "#15803d" if ok else "#94a3b8", 5 if ok else 3) + C(86, y + 39, 17, "#15803d" if ok else "#ffffff", "#15803d" if ok else "#64748b", 4) + T(124, y + 53, t, 40, INK, bool(ok)) + (P(f"M690 {y + 40} l14 16 l28 -34", s="#15803d", sw=9) if ok else "")
    save("quiz", 800, 600, body + R(44, 484, 440, 82, "#dcfce7", 12, "#15803d", 0) + T(66, 538, "Correct! Well done.", 40, "#14532d", True) + R(546, 484, 210, 82, c, 12, "none", 0) + mid(651, 540, "Next", 42, "#ffffff", True) + R(10, 10, 780, 580, "none", 16, c, 5))

# ---------- 4. VR and AR compared ----------
def vr_ar():
    space = B(0, 0, 370, 300, "#1e1b4b") + "".join(C(20 + (i*83) % 340, 16 + (i*47) % 270, 2.5, "#ffffff", "none", 0) for i in range(22)) + C(70, 78, 42, "#fb923c") + P("M20 92 Q70 60 124 66", s="#fde68a", sw=7) + C(300, 74, 28, "#38bdf8") + G(322, 226, .6, star(0, 0, 44)) + G(56, 220, .6, star(0, 0, 38))
    real = room(370, 300, .72) + window_(30, 36, 104, 104) + G(280, 220, .95, armchair("#0f766e"))
    view = phone(120, 90, 130, 176, B(0, 0, 130, 176, "#fef3c7") + B(0, 126, 130, 50, "#d6a56b") + G(65, 160, .74, monster()), "v3")
    body = B(8, 8, 386, 584, "#dbe7f7", 16) + B(406, 8, 386, 584, "#cde8c4", 16) + mid(201, 62, "Virtual reality", 44, INK, True) + mid(599, 62, "Augmented reality", 42, INK, True)
    body += f'<g transform="translate(16 86)">{clip("v1", 0, 0, 370, 300, space + G(185, 176, 1.35, vr()), 10)}</g><g transform="translate(414 86)">{clip("v2", 0, 0, 370, 300, real + view + thumb(100, 262) + thumb(272, 262, -1), 10)}</g>'
    for x, ls in ((201, ("Everything you see", "is made by the", "computer")), (599, ("You see the real world", "with virtual things", "added on top"))):
        body += "".join(mid(x, 446 + i*48, t, 36, INK, i == -1) for i, t in enumerate(ls))
    save("vr-and-ar", 800, 600, body)

# ---------- 5. VR scenes: a person in a headset and what they see ----------
def scene(name, view, colour="#1d4ed8", fill="#0f172a"):
    body = B(0, 0, 800, 600, "#e2e8f0") + G(150, 410, 1.75, vr(colour)) + P("M196 390 L262 60 M196 440 L262 540", s="#1d4ed8", sw=4) + R(258, 40, 528, 520, fill, 18, "#1d4ed8", 7) + f'<g transform="translate(262 44)">{clip("s", 0, 0, 520, 512, view, 14)}</g>'
    save(name, 800, 600, body)
def solar():
    sky = B(0, 0, 520, 512, "#0b1026") + "".join(C(14 + (i*97) % 500, 12 + (i*61) % 490, 2.4, "#ffffff", "none", 0) for i in range(34)) + C(-30, 256, 130, "#f59e0b", "#fbbf24", 8)
    for r, a, size, col, name in ((178, -34, 13, "#a8a29e", "Mercury"), (252, 24, 20, "#fcd34d", "Venus"), (344, -22, 22, "#38bdf8", "Earth"), (444, 14, 17, "#ef4444", "Mars")):
        x, y = -30 + r*cos(a*pi/180), 256 + r*sin(a*pi/180)
        sky += C(-30, 256, r, "none", "#64748b", 2) + C(x, y, size, col) + mid(x + 4, y + size + 34, name, 30, "#ffffff", True)
    scene("vr-solar-system", sky + mid(260, 490, "Not to scale", 26, "#cbd5e1"), "#0f766e")
def volcano():
    v = B(0, 0, 520, 512, "#bae6fd") + B(0, 330, 520, 182, "#a16207") + P("M40 330 L210 110 H310 L480 330 Z", "#78716c", INK, 4)
    v += P("M242 110 L250 390 H270 L278 110 Z", "#f97316", "none", 0) + E(260, 420, 130, 52, "#f97316", "#b91c1c", 6) + P("M242 112 C200 150 190 210 150 260 M278 112 C320 150 330 210 372 262", s="#ef4444", sw=16)
    v += C(260, 66, 34, "#9ca3af", "none", 0) + C(222, 46, 28, "#9ca3af", "none", 0) + C(300, 42, 32, "#9ca3af", "none", 0) + tag(408, 130, "Lava", 34, edge="#b91c1c") + P("M372 136 L322 156", s="#b91c1c", sw=5) + tag(260, 424, "Magma", 34, edge="#b91c1c")
    scene("vr-volcano", v, "#b45309", "#bae6fd")
def building():
    v = B(0, 0, 520, 512, "#bae6fd") + B(0, 380, 520, 132, "#86a873") + R(70, 60, 220, 330, "#e2e8f0", 2, INK, 4) + R(290, 170, 170, 220, "#cbd5e1", 2, INK, 4)
    v += "".join(R(92 + c*66, 84 + r*68, 44, 46, "#38bdf8", 2, INK, 3) for r in range(4) for c in range(3)) + "".join(R(312 + c*66, 194 + r*68, 44, 46, "#38bdf8", 2, INK, 3) for r in range(2) for c in range(2)) + R(350, 330, 50, 60, "#78350f", 2, INK, 3)
    v += P("M70 36 H290 M70 26 V46 M290 26 V46", s="#b91c1c", sw=5) + tag(180, 42, "20 m", 28, edge="#b91c1c") + P("M40 60 V390 M30 60 H50 M30 390 H50", s="#b91c1c", sw=5) + tag(54, 230, "30 m", 28, edge="#b91c1c")
    scene("vr-building", v + P("M196 390 L232 512 H420 L390 390 Z", "#cbd5e1", INK, 3) + tag(260, 470, "Virtual building", 34), "#7c3aed", "#bae6fd")
def spider():
    legs = "".join(P(f"M{s*30} {-10 + i*16} Q{s*(92 + i*4)} {-74 + i*34} {s*(124 - i*6)} {30 + i*22}", s="#4a2c17", sw=11) for s in (-1, 1) for i in range(4))
    sp = legs + E(0, 40, 56, 50, "#6b4226", INK, 4) + C(0, -22, 36, "#8a5a33", INK, 4) + C(-14, -30, 10, "#ffffff") + C(14, -30, 10, "#ffffff") + C(-13, -28, 4.5, INK) + C(15, -28, 4.5, INK) + P("M-12 -8 Q0 2 12 -8", s=INK, sw=4)
    v = B(0, 0, 520, 512, "#fef3c7") + B(0, 340, 520, 172, "#d6a56b") + E(260, 356, 160, 22, "#b98549", "none", 0) + G(260, 250, 1.3, sp) + tag(260, 66, "Virtual spider", 40) + mid(260, 440, "It looks real,", 40, INK, True) + mid(260, 486, "but it cannot hurt you.", 40, INK, True)
    scene("vr-spider", v, "#be123c", "#fef3c7")

# ---------- 6. AR seen through a phone or tablet ----------
def held(name, inside, bg):   # a phone held sideways in two hands, in front of a real place
    body = bg + phone(120, 84, 560, 400, inside, "h") + thumb(112, 430) + thumb(688, 430, -1)
    save(name, 800, 600, body)
def ar_table():   # the real table is empty; the creature appears only on the phone screen
    top = P("M170 300 H630 L730 400 H70 Z", "#b45309", INK, 4) + R(70, 398, 660, 26, "#92400e", 4, INK, 4) + R(96, 424, 30, 140, "#92400e", 3, INK, 4) + R(674, 424, 30, 140, "#92400e", 3, INK, 4)
    mug = lambda x, y: E(x + 27, y + 62, 40, 9, "#7c2d12", "none", 0) + P(f"M{x + 50} {y + 16} Q{x + 82} {y + 20} {x + 50} {y + 48}", s=INK, sw=13) + P(f"M{x + 50} {y + 16} Q{x + 82} {y + 20} {x + 50} {y + 48}", s="#38bdf8", sw=6) + R(x, y, 54, 60, "#38bdf8", 9, INK, 4)
    plant = R(132, 298, 56, 58, "#dc2626", 8, INK, 4) + "".join(E(x, y, 17, 34, "#16a34a", INK, 4).replace("/>", f' transform="rotate({t} {x} {y})"/>') for x, y, t in ((138, 272, -35), (182, 272, 35), (160, 256, 0)))
    real = room(800, 600, .55) + top + plant + mug(566, 302)
    creature = E(372, 372, 92, 20, "#7c2d12", "none", 0) + E(372, 372, 112, 30, "none", "#ffffff", 5).replace("/>", ' stroke-dasharray="14 10"/>') + G(372, 368, 1.4, monster()) + star(268, 180, 17) + star(490, 218, 13)
    screen = f'<g transform="translate(-190 -114)">{real}{creature}</g>'
    arms = "".join(P(f"M{a} 488 L{b} 512 L{c} 600 H{d} Z", "#1d4ed8", INK, 4) for a, b, c, d in ((98, 156, 140, 46), (702, 644, 660, 754)))
    body = real + arms + phone(190, 114, 420, 326, screen, "h") + thumb(182, 420) + thumb(618, 420, -1)
    body += tag(400, 52, "The creature is only on the screen", 34) + tag(400, 420, "Virtual creature", 32) + tag(400, 530, "Real table", 40, edge="#92400e")
    save("ar-overlay-2", 800, 600, body)
def ar_game():
    park = B(0, 0, 330, 480, "#bae6fd") + B(0, 170, 330, 310, "#86a873") + P("M140 170 H190 L300 480 H30 Z", "#d6c7a1", "none", 0) + "".join(R(x - 9, 120, 18, 70, "#78350f", 2) + C(x, 90, 46, "#15803d", INK, 3) for x in (52, 284))
    ui = G(165, 330, 1.05, monster()) + E(165, 396, 84, 20, "none", "#ffffff", 6) + tag(165, 50, "Found one!", 34) + C(165, 440, 28, "#ffffff", INK, 4) + C(165, 440, 16, "#38bdf8", INK, 3)
    body = B(0, 0, 800, 600, "#bae6fd") + B(0, 230, 800, 370, "#86a873") + P("M350 230 H450 L700 600 H100 Z", "#d6c7a1", "none", 0) + "".join(R(x - 13, 160, 26, 96, "#78350f", 2) + C(x, 116, 68, "#15803d", INK, 3) for x in (90, 710)) + phone(235, 52, 330, 480, park + ui, "g")
    save("ar-game", 800, 600, body + thumb(232, 520) + thumb(568, 520, -1))
def ar_measure():   # after Mark's original: a phone measuring a window and the floor under it
    wall = room(800, 600, .66) + window_(230, 160, 330, 210)
    def line(x1, y1, x2, y2): return P(f"M{x1} {y1} L{x2} {y2}", s=INK, sw=13) + P(f"M{x1} {y1} L{x2} {y2}", s="#ffffff", sw=6) + C(x1, y1, 11, "#ffffff", INK, 4) + C(x2, y2, 11, "#ffffff", INK, 4)
    size = lambda x, y, t: tag(x, y, t, 36, "#1f2933", "#ffffff", "#ffffff")
    ui = line(230, 138, 560, 138) + size(395, 142, "1.3 m") + line(590, 160, 590, 370) + size(590, 268, "1.0 m") + line(180, 428, 600, 428) + size(390, 432, "2.0 m")
    ui += C(668, 300, 30, "#ffffff", INK, 4) + C(668, 300, 20, "#dc2626", "none", 0) + tag(186, 100, "Measure", 30, "#15803d", "#ffffff", "#15803d")
    screen = f'<g transform="translate(-92 -68)">{wall}{ui}</g>'
    arms = "".join(P(f"M{a} 518 L{b} 542 L{c} 600 H{d} Z", "#1d4ed8", INK, 4) for a, b, c, d in ((14, 72, 70, 0), (786, 728, 730, 800)))
    save("ar-measure-2", 800, 600, wall + arms + phone(92, 68, 616, 400, screen, "h") + thumb(88, 450) + thumb(712, 450, -1) + tag(400, 540, "The sizes appear on the screen", 34))
def ar_furniture():   # after Mark's original: a red armchair in a 3D box with its sizes, shown in a real room
    plant = R(712, 318, 62, 76, "#b45309", 8, INK, 4) + "".join(E(x, y, 16, 44, "#16a34a", INK, 4).replace("/>", f' transform="rotate({t} {x} {y})"/>') for x, y, t in ((716, 282, -36), (770, 282, 36), (743, 262, 0)))
    sofa = R(56, 268, 230, 96, "#1d5f8a", 26, INK, 4) + R(40, 322, 262, 66, "#2b76a6", 18, INK, 4) + R(28, 298, 44, 98, "#1d5f8a", 18, INK, 4) + R(270, 298, 44, 98, "#1d5f8a", 18, INK, 4) + P("M171 326 V386", s=INK, sw=4) + R(52, 394, 18, 26, "#78350f", 3, INK, 3) + R(272, 394, 18, 26, "#78350f", 3, INK, 3)
    real = room(800, 600, .58) + window_(330, 90, 170, 160) + sofa + plant
    legs = P("M446 364 L430 420 M556 364 L572 420 M478 364 L472 400 M524 364 L530 400", s="#111827", sw=12)
    chair = E(501, 420, 96, 14, "#8a5a33", "none", 0) + legs + P("M444 318 L432 222 Q432 196 462 196 H540 Q570 196 570 222 L558 318 Z", "#dc2626", INK, 4) + "".join(C(x, y, 5, "#991b1b") for x in (474, 501, 528) for y in (228, 260)) + R(430, 316, 142, 54, "#ef4444", 14, INK, 4) + R(404, 276, 40, 94, "#dc2626", 17, INK, 4) + R(558, 276, 40, 94, "#dc2626", 17, INK, 4)
    box = P("M390 182 H596 V426 H390 Z M426 152 H632 V390 M390 182 L426 152 M596 182 L632 152 M596 426 L632 390", s="#ffffff", sw=11) + P("M390 182 H596 V426 H390 Z M426 152 H632 V390 M390 182 L426 152 M596 182 L632 152 M596 426 L632 390", s="#1d4ed8", sw=5)
    ui = chair + box + tag(528, 150, "80 cm", 30) + tag(626, 290, "90 cm", 30) + tag(500, 446, "Virtual chair", 32)
    screen = f'<g transform="translate(-190 -108)">{real}{ui}</g>'
    arms = "".join(P(f"M{a} 512 L{b} 536 L{c} 600 H{d} Z", "#7c3aed", INK, 4) for a, b, c, d in ((112, 170, 166, 70), (770, 712, 716, 800)))
    save("ar-furniture-2", 800, 600, real + arms + phone(190, 108, 500, 370, screen, "h") + thumb(186, 444) + thumb(694, 444, -1) + tag(400, 548, "The chair is not really there", 34))

def ar_filter():   # after Mark's original: the same selfie before and after a filter, in a photo app
    skin, hair = "#e0ac7e", "#4a2c17"
    def selfie(on):   # the picture area is 290 wide and 310 tall
        face = B(0, 0, 290, 310, "#99d5c9") + P("M58 250 C30 150 42 34 145 34 C248 34 260 150 232 250 Q200 270 190 220 H100 Q90 270 58 250 Z", hair, INK, 4)
        face += P("M40 310 C44 252 92 236 145 236 C198 236 246 252 250 310 Z", "#dc2626", INK, 4) + R(124, 200, 42, 46, skin, 10, INK, 4) + E(145, 144, 70, 82, skin, INK, 4)
        face += P("M74 130 C78 58 130 52 150 66 C172 50 214 74 216 130 C190 106 170 92 150 70 C130 100 104 116 74 130 Z", hair, INK, 3) + E(117, 142, 9, 11 , INK, "none", 0) + E(173, 142, 9, 11, INK, "none", 0) + C(120, 138, 3, "#ffffff") + C(176, 138, 3, "#ffffff")
        face += P("M102 122 Q117 113 132 121 M158 121 Q173 113 188 122", s=hair, sw=6) + P("M146 150 Q156 172 143 176", s="#a5633f", sw=4)
        if on:
            face += E(103, 176, 16, 10, "#f08a7a", "none", 0) + E(187, 176, 16, 10, "#f08a7a", "none", 0) + P("M120 194 Q145 182 170 194 Q145 220 120 194 Z", "#dc2626", INK, 3)
            face += "".join(star(x, y, r, c) for x, y, r, c in ((40, 48, 24, "#facc15"), (252, 58, 20, "#facc15"), (34, 190, 15, "#f472b6"), (258, 178, 22, "#f472b6"), (210, 22, 13, "#ffffff"), (92, 40, 11, "#ffffff")))
        else:
            face += P("M122 195 Q145 212 168 195", s=INK, sw=5) + "".join(C(x, y, r, "#c2413b") for x, y, r in ((100, 168, 6), (112, 184, 4), (186, 170, 6), (176, 186, 4), (130, 96, 5), (196, 158, 4), (150, 224, 4))) + "".join(C(x, y, 2.5, "#a5633f") for x, y in ((92, 180), (104, 156), (120, 172), (170, 170), (182, 156), (196, 180), (139, 164), (154, 158)))
        return face
    def app(on):
        choose = "".join(C(x, 408, 25, c, "#1d4ed8" if (i == 2) == on and i in (0, 2) else "#94a3b8", 6 if (i == 2) == on and i in (0, 2) else 3) for i, (x, c) in enumerate(((48, "#e2e8f0"), (113, "#93c5fd"), (178, "#f472b6"), (243, "#facc15"))))
        return B(0, 0, 290, 450, "#ffffff") + P("M18 18 L38 38 M38 18 L18 38", s=INK, sw=5) + R(196, 10, 80, 36, "#be185d", 18, "none", 0) + mid(236, 36, "Save", 24, "#ffffff", True) + f'<g transform="translate(0 56)">{selfie(on)}</g>' + choose + star(178, 408, 13, "#ffffff", 2)
    body = B(0, 0, 800, 600, "#fce7f3") + phone(48, 40, 290, 450, app(False), "f1") + phone(462, 40, 290, 450, app(True), "f2") + P("M360 266 H412", s="#be123c", sw=16) + P("M448 266 L404 236 V296 Z", "#be123c", "none", 0)
    save("ar-filter-2", 800, 600, body + mid(193, 540, "Before", 40, INK, True) + mid(193, 580, "spots on the skin", 34, INK) + mid(607, 540, "After", 40, INK, True) + mid(607, 580, "clear skin and stars", 34, INK))
def ar_match():
    pitch = B(0, 0, 560, 400, "#334155") + "".join(C(10 + (i*37) % 550, 14 + (i*23) % 80, 8, ("#fbbf24", "#f87171", "#93c5fd", "#e2e8f0")[i % 4], "none", 0) for i in range(60)) + B(0, 104, 560, 296, "#22c55e") + "".join(B(i*112, 104, 56, 296, "#16a34a") for i in range(5)) + P("M280 104 V400 M0 112 H560", s="#ffffff", sw=5) + E(280, 262, 74, 52, "none", "#ffffff", 5)
    man = lambda x, y, c, n: P(f"M{x - 8} {y} V{y + 34} M{x + 8} {y} V{y + 34}", s=INK, sw=9) + R(x - 19, y - 44, 38, 48, c, 9, INK, 3) + C(x, y - 60, 15, SKIN, INK, 3) + mid(x, y - 10, n, 26, "#ffffff", True)
    card = R(16, 124, 204, 126, "#ffffff", 10, "#1d4ed8", 4) + T(32, 160, "Player 7", 32, INK, True) + T(32, 198, "Ran 8.4 km", 29) + T(32, 234, "3 shots", 29)
    stat = R(352, 14, 194, 66, "#1e3a8a", 10, "#ffffff", 3) + mid(449, 59, "Red 1 - 2 Blue", 27, "#ffffff", True)
    stadium = B(0, 0, 800, 600, "#475569") + B(0, 260, 800, 340, "#16a34a") + "".join(C(12 + (i*41) % 790, 20 + (i*29) % 220, 9, ("#fbbf24", "#f87171", "#93c5fd", "#e2e8f0")[i % 4], "none", 0) for i in range(120))
    held("ar-match", pitch + man(270, 300, "#dc2626", "7") + P("M222 200 L252 236", s="#1d4ed8", sw=5) + man(440, 220, "#1d4ed8", "4") + man(490, 330, "#dc2626", "9") + C(330, 346, 11, "#ffffff", INK, 3) + card + stat, stadium)
def ar_mirror():   # after Mark's original: the shopper (seen from behind) sees herself in the mirror wearing other clothes
    skin, hair = "#c68a5e", "#2b1d16"
    body_ = "M-62 56 L-100 150 L-78 158 L-48 100 L-52 196 H52 L48 100 L78 158 L100 150 L62 56 Q30 42 0 42 Q-30 42 -62 56 Z"
    flowers = lambda pts: "".join(C(x, y, 9, "#f472b6", "none", 0) + C(x, y, 3.5, "#facc15", "none", 0) + C(x + 14, y + 11, 5, "#16a34a", "none", 0) for x, y in pts)
    shirt = P(body_, "#be123c", INK, 4) + P("M-14 44 L0 70 L14 44 M0 70 V196", s="#ffffff", sw=3) + flowers(((-36, 72), (26, 82), (-24, 118), (32, 132), (-34, 164), (14, 170), (-70, 116), (66, 118)))
    legs = P("M-24 196 L-28 300 M24 196 L28 300", s=INK, sw=34) + P("M-24 196 L-28 300 M24 196 L28 300", s="#7c5a3c", sw=26) + E(-30, 310, 24, 11, "#1f2933") + E(30, 310, 24, 11, "#1f2933")
    hands = C(-90, 160, 12, skin, INK, 3) + C(90, 160, 12, skin, INK, 3)
    front = legs + hands + shirt + R(-11, 24, 22, 24, skin, 5, "none", 0) + C(0, -40, 17, hair, INK, 3) + C(0, 0, 33, skin, INK, 3) + P("M-34 0 C-38 -44 38 -44 34 0 C20 -24 -20 -24 -34 0 Z", hair, "none", 0) + C(-11, 3, 4, INK, "none", 0) + C(11, 3, 4, INK, "none", 0) + P("M-11 15 Q0 25 11 15", s=INK, sw=4)
    top = "M-50 54 L-80 80 L-64 110 L-48 100 V196 H48 V100 L64 110 L80 80 L50 54 Q0 76 -50 54 Z"
    choose = "".join(R(418, 110 + i*104, 92, 90, "#ffffff", 10, "#1d4ed8" if i == 0 else "#94a3b8", 6 if i == 0 else 3) + G(464, 100 + i*104, .47, P(top, c, INK, 6)) + (flowers(((450, 160), (470, 178))) if i == 0 else "") for i, c in enumerate(("#be123c", "#38bdf8", "#22c55e")))
    mirror = R(70, 26, 466, 548, "#e0f2fe", 14, "#1f2933", 18) + B(80, 470, 446, 94, "#cbd5e1") + P("M96 170 L190 44 M96 250 L240 44", s="#ffffff", sw=10) + G(250, 172, 1.02, front) + choose
    back_arms = "".join(P(d, s=INK, sw=36) + P(d, s=skin, sw=28) for d in ("M-86 90 L-118 250", "M86 90 L118 250"))
    back = back_arms + P("M-96 330 L-84 80 Q-70 46 -24 40 H24 Q70 46 84 80 L96 330 Z", "#f8fafc", INK, 4) + flowers(((-52, 100), (30, 120), (-20, 180), (46, 220), (-56, 250), (6, 280))) + R(-19, 8, 38, 40, skin, 8, INK, 3) + C(0, -92, 34, hair, INK, 3) + C(0, -20, 58, hair, INK, 3)
    body = B(0, 0, 800, 600, "#fef3c7") + B(0, 520, 800, 80, "#d6a56b") + mirror + G(660, 296, 1.05, back)
    body += tag(250, 535, "Virtual top", 36) + tag(670, 74, "Smart mirror", 32) + tag(670, 552, "Real shopper", 32, edge="#92400e")
    save("ar-clothes-2", 800, 600, body)
def ar_glasses():
    base = street(800, 600)
    lens = lambda x, i, inside: f'<g>{clip(i, x, 190, 270, 210, B(x, 190, 270, 210, "#ffffff").replace("/>", " opacity=\".3\"/>") + inside, 56)}</g>' + R(x, 190, 270, 210, "none", 56, INK, 16)
    left = P("M170 336 L236 270 L302 336", s="#1d4ed8", sw=16) + mid(236, 244, "100 m", 42, "#1e3a8a", True) + mid(236, 384, "Go ahead", 34, "#1e3a8a", True)
    right = mid(565, 256, "10:05", 52, "#1e3a8a", True) + C(518, 316, 20, "#f59e0b", INK, 3) + T(550, 330, "24°C", 42, "#1e3a8a", True) + mid(565, 382, "Sunny", 34, "#1e3a8a", True)
    save("ar-glasses", 800, 600, base + lens(100, "l1", left) + lens(430, "l2", right) + P("M370 262 Q400 234 430 262", s=INK, sw=16) + P("M100 250 L16 226 M700 250 L784 226", s=INK, sw=18))
def ar_car():
    road = street(800, 430) + R(366, 204, 68, 40, "#dc2626", 9, INK, 3) + R(352, 228, 96, 36, "#dc2626", 7, INK, 3) + R(374, 210, 52, 18, "#bae6fd", 3, INK, 2) + R(360, 258, 16, 14, INK, 2) + R(424, 258, 16, 14, INK, 2)
    hud = P("M360 288 H440 L452 306 H348 Z M340 318 H460 L474 338 H326 Z M318 350 H482 L500 374 H300 Z", "#4ade80", "none", 0).replace("/>", ' opacity=".8"/>') + tag(400, 186, "Car ahead: 30 m", 32, "#052e16", "#4ade80", "#4ade80") + tag(180, 330, "50 km/h", 42, "#052e16", "#4ade80", "#4ade80") + tag(622, 330, "Turn in 200 m", 34, "#052e16", "#4ade80", "#4ade80")
    dash = P("M0 420 Q400 372 800 420 V600 H0 Z", "#1f2933", INK, 4) + R(420, 456, 250, 110, "#0f172a", 14, "#64748b", 4) + mid(545, 526, "50 km/h", 42, "#e2e8f0", True)
    wheel = C(230, 610, 168, "none", "#0b0f14", 34) + C(230, 610, 46, "#374151", INK, 4) + P("M80 590 H184 M276 590 H380", s="#374151", sw=26)
    save("ar-windscreen", 800, 600, road + P("M0 0 H60 L0 130 Z M800 0 H740 L800 130 Z", "#1f2933", "none", 0) + hud + dash + wheel)

def vr_kit():   # headset and headphones, with sound waves
    wave_ = lambda s: "".join(P(f"M{400 + s*(214 + k*36)} {232 - k*16} Q{400 + s*(240 + k*44)} 282 {400 + s*(214 + k*36)} {332 + k*16}", s="#1d4ed8", sw=9) for k in range(3))
    body = B(0, 0, 800, 600, "#ccfbf1") + G(400, 290, 3.1, vr("#0f766e")) + wave_(-1) + wave_(1)
    save("vr-headphones", 800, 600, body + tag(400, 60, "VR headset: what you see", 36) + tag(400, 566, "Headphones: what you hear", 36))

if __name__ == "__main__":
    for draw in (three, ai_head, quiz, vr_ar, solar, volcano, building, spider, ar_table, ar_game, ar_measure, ar_furniture, ar_filter, ar_match, ar_mirror, ar_glasses, ar_car, vr_kit): draw()
