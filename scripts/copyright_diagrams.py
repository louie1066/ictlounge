"""Draws the Copyright lesson's own pictures (our own artwork; the program and company names are invented).
Uses the shared drawings in unit_7_drawings.py. Run: python3 scripts/copyright_diagrams.py"""
from unit_7_drawings import *
from audience_appreciation_diagrams import star
save = saver("copyright")
W, GOLD = "#ffffff", "#fbbf24"

def badge():   # an official looking anti-piracy badge
    pts = " L".join(f"{(272 if i % 2 == 0 else 244)*sin(i*pi/24):.1f} {-(272 if i % 2 == 0 else 244)*cos(i*pi/24):.1f}" for i in range(48))
    b = B(0, 0, 800, 600, "#eff6ff") + G(400, 300, 1, P(f"M{pts} Z", GOLD, "#92400e", 5) + C(0, 0, 228, "#1e3a8a", "#92400e", 6) + C(0, 0, 210, "none", GOLD, 5))
    b += C(400, 164, 58, W, INK, 5) + mid(400, 191, "C", 76, "#1e3a8a", True) + "".join(G(x, y, .42, star(60, GOLD, False)) for x, y in ((290, 190), (510, 190), (262, 420), (538, 420)))
    b += R(70, 242, 660, 126, W, 10, "#1e3a8a", 8) + mid(400, 298, "ANTI-PIRACY", 58, "#1e3a8a", True) + mid(400, 354, "WARNING", 56, "#b91c1c", True)
    save("anti-piracy-badge", 800, 600, b + name(400, 432, "Protected", "by law", size=42, col=W))
def download():
    b = B(0, 0, 800, 600, "#020617") + mid(400, 110, "Downloading...", 64, "#4ade80", True)
    b += R(70, 160, 660, 110, "#0f172a", 14, "#e5e7eb", 6) + "".join(B(84 + i*42.4, 174, 34, 82, "#4ade80", 3) for i in range(9)) + mid(400, 336, "61%", 60, "#4ade80", True)
    b += R(70, 400, 660, 140, "#fee2e2", 16, BAD, 7) + G(150, 470, 1.15, lock("#ef4444")) + T(226, 460, "No permission", 48, "#991b1b", True) + T(226, 512, "from the owner", 44, "#991b1b")
    save("illegal-download", 800, 600, b)
def game():   # a big adventure game world on a monitor
    land = B(76, 46, 648, 390, "#fbcfa0") + C(590, 130, 40, "#fff7ed", "none", 0) + P("M76 300 L170 170 L230 230 L330 110 L430 240 L510 160 L640 290 L724 220 V436 H76 Z", "#64748b", "none", 0)
    land += "".join(P(d, "#f8fafc", "none", 0) for d in ("M330 110 L292 160 L316 154 L334 174 L352 152 L374 168 Z", "M170 170 L142 208 L164 202 L178 214 L196 196 Z", "M510 160 L478 192 L502 190 L516 204 L532 188 L552 198 Z"))
    land += P("M76 330 C200 260 360 350 500 300 S660 280 724 310 V436 H76 Z", "#3f7d4e", "none", 0) + P("M420 436 C470 390 580 380 724 372 V436 Z", "#38bdf8", "none", 0) + P("M76 390 C170 340 300 350 420 436 H76 Z", "#14532d", "none", 0)
    land += "".join(P(f"M{x} {y} l-22 44 h12 l-18 34 h56 l-18 -34 h12 Z", "#166534", "#052e16", 3) for x, y in ((520, 268), (572, 262), (628, 276)))
    hero = limb([(-10, 60), (-20, 108)], 17, "#334155") + limb([(10, 60), (22, 108)], 17, "#475569") + limb([(0, 6), (0, 54)], 36, "#b91c1c") + R(-40, -8, 32, 58, "#92400e", 9, INK, 4) + limb([(12, 4), (40, 30)], 13, "#b91c1c") + P("M42 -40 V110", s="#78350f", sw=7) + C(2, -32, 20, SKIN, INK, 4) + P("M-26 -40 H32 L18 -48 C16 -66 -12 -66 -12 -48 Z", "#1d4ed8", INK, 4)
    hud = R(92, 60, 200, 26, "#111827", 13, W, 3) + R(95, 63, 140, 20, "#ef4444", 10, "none", 0) + C(672, 384, 38, "#111827", W, 4) + P("M672 360 L684 394 L672 386 L660 394 Z", "#fde047", "none", 0)
    b = B(0, 0, 800, 600, "#312e81") + B(0, 520, 800, 80, WOOD) + P("M0 520 H800", s=INK, sw=5) + big_screen(76, 46, 648, 390, land + G(230, 290, 1.12, hero) + hud)
    save("adventure-game-on-a-screen", 800, 600, b + G(640, 540, .95, gamepad()))
def serial():   # the label from a box of software
    b = B(0, 0, 800, 600, "#1e3a8a") + turn(-3, R(50, 60, 700, 480, "#f8fafc", 14, INK, 5) + T(90, 132, "SERIAL NUMBER", 48, INK, True) + T(90, 206, "A0C-17158-21", 62, "#1d4ed8", True) + G(90, 228, 1, bars(600, 66, 39, (3, 1, 2, 1, 4, 1, 1, 3, 2, 1, 3, 1, 2)*3)) + P("M56 322 H744", s="#94a3b8", sw=5)
        + T(90, 384, "PRODUCT KEY", 48, INK, True) + R(86, 408, 628, 84, "#fef9c3", 8, INK, 4) + mid(400, 470, "K7QX-4MRT-9WPD-2HJB", 50, INK, True), 400, 300)
    save("serial-number-label", 800, 600, b)
def licence():
    b = B(0, 0, 800, 600, "#dbeafe") + window(30, 24, 740, 552, "PhotoStar Setup", "#1e3a8a", 36) + T(60, 134, "Licence agreement", 44, INK, True)
    b += R(60, 156, 680, 214, "#f8fafc", 4, "#64748b", 3) + R(700, 156, 40, 214, GREY, 4, "#64748b", 3) + R(704, 160, 32, 74, LINE, 4, "#64748b", 2)
    for i, t in enumerate(("1. Use on one computer only.", "2. Do not copy or sell it.", "3. Do not rent it to others.", "4. Do not change the code.")): b += T(82, 204 + i*48, t, 38)
    b += radio(88, 414, True) + T(124, 428, "I accept the agreement", 38, INK, True) + radio(88, 464) + T(124, 478, "I do not accept", 38)
    save("licence-agreement-window", 800, 600, b + button(340, 500, 190, 60, "Next", "#1d5f8a", 36) + button(548, 500, 190, 60, "Cancel", "#64748b", 36))

if __name__ == "__main__":
    for f in (badge, download, game, serial, licence): f()
