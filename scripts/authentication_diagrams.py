"""Draws the Authentication Techniques lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/authentication_diagrams.py"""
from unit_4_drawings import *
from passwords_diagrams import stop
save = saver("authentication")

def box_():
    b = B(0, 0, 800, 600, "#1d4ed8") + T(60, 190, "Password", 100, "#ffffff", True) + R(60, 230, 680, 130, "#ffffff", 8, INK, 6) + "".join(C(120 + i*56, 296, 17, INK) for i in range(11)) + T(60, 440, "Forgot your password?", 52, "#bfdbfe") + pointer(560, 450, 2)
    save("password-box", 800, 600, b)
def zero():
    s = R(230, 70, 340, 440, "#f8fafc", 0, "none", 0) + G(400, 140, .75, lock("#60a5fa")) + name(400, 222, "Is it you", "logging in?", size=44) + R(246, 296, 308, 84, "#e0f2fe", 8, "#94a3b8", 2) + name(400, 330, "Laptop", size=30) + name(400, 366, "My Shop website", size=30) + button(246, 410, 144, 80, "No", "#b91c1c", 44) + button(410, 410, 144, 80, "Yes", OK, 44)
    save("zero-login-phone", 800, 600, B(0, 0, 800, 600, "#e0f2fe") + big_phone(216, 20, 368, 562, s) + G(90, 300, 1.05, laptop()) + ar(170, 300, 208, 300, WIFI, 8, 18) + G(700, 300, 1.1, tick()))
def face():
    b = B(0, 0, 800, 600, "#0b1220") + P("M250 210 C240 60 560 60 550 210 C556 340 520 470 400 520 C280 470 244 340 250 210 Z", "#d9b08c", "#4ade80", 6)
    b += "".join(E(x, 246, 38, 20, "#ffffff", INK, 4) + C(x, 246, 15, "#1f2937") + P(f"M{x - 44} 204 Q{x} 184 {x + 44} 204", s=INK, sw=10) for x in (328, 472)) + P("M400 250 L380 344 H420", s="#7c4a2d", sw=7) + P("M340 416 Q400 446 460 416", s="#9f1239", sw=11)
    pts = {"a": (290, 130), "b": (400, 104), "c": (510, 130), "d": (262, 246), "e": (366, 246), "f": (434, 246), "g": (538, 246), "h": (400, 344), "i": (278, 356), "j": (522, 356), "k": (340, 416), "l": (460, 416), "m": (400, 516), "n": (400, 190)}
    net = "ab bc ad cg an bn cn de ef fg ne nf eh fh dh gh di gj ih jh ik jl kh lh kl km lm im jm".split()
    b += "".join(link(*pts[p], *pts[q], "#22c55e", 3) for p, q in net) + "".join(C(x, y, 7, "#ffffff", "#15803d", 3) for x, y in pts.values())
    b += P("M170 120 V50 H250 M550 50 H630 V120 M630 480 V550 H550 M250 550 H170 V480", s="#38bdf8", sw=12)
    save("face-scan", 800, 600, b)
def swipe():
    b = B(0, 0, 800, 600, "#e0f2fe") + R(230, 90, 430, 270, "#ffffff", 20, INK, 6) + B(233, 116, 424, 58, "#111827") + G(330, 262, .95, people("#1d4ed8")) + T(404, 236, "Sam Lee", 42, INK, True) + T(404, 286, "Staff ID 0417", 34)
    b += P("M110 330 H690 L720 500 H80 Z", "#374151", INK, 6) + P("M130 345 H670", s="#0b1220", sw=20) + C(640, 440, 16, "#22c55e", INK, 3) + ar(300, 430, 520, 430, "#ffffff", 14, 32)
    save("swiping-a-card", 800, 600, b + tag(600, 50, 330, ["*Magnetic stripe*"], 36) + lead(520, 76, 470, 144) + name(400, 564, "Magnetic stripe reader", size=44))
def rejected():
    s = B(140, 60, 520, 300, "#ffffff") + G(260, 210, 1.4, stop()) + name(500, 190, "Card not", "accepted", size=54, col="#b91c1c")
    save("card-not-accepted-2", 800, 600, big_screen(140, 60, 520, 300, s) + R(40, 480, 250, 90, "#374151", 8, INK, 4) + C(262, 525, 11, BAD, INK, 2) + turn(-10, R(80, 430, 150, 80, "#ffffff", 8, INK, 4) + B(82, 442, 146, 18, "#111827"), 155, 470), "#fecaca")
def copier():
    b = B(0, 0, 800, 600, "#e0f2fe") + B(0, 540, 800, 60, "#cbd5e1") + R(60, 200, 420, 350, "#e5e7eb", 10, INK, 6) + P("M40 200 L70 110 H470 L500 200 Z", "#94a3b8", INK, 6) + "".join(R(90, 320 + i*76, 360, 62, "#cbd5e1", 4, INK, 4) + R(230, 340 + i*76, 80, 14, "#475569", 5) for i in range(3)) + P("M480 210 H740 L720 300 H480 Z", "#1f2937", INK, 6) + P("M500 222 H620 L612 288 H500 Z", "#38bdf8", INK, 3) + R(636, 226, 80, 56, "#374151", 5, "#94a3b8", 3) + waves(676, 232, -90, 3, 1)
    b += turn(-14, R(560, 66, 210, 130, "#ffffff", 12, INK, 5) + R(580, 100, 44, 36, "#fbbf24", 5, INK, 3) + G(706, 118, .62, people("#1d4ed8")) + P("M580 164 H670 M580 180 H640", s="#94a3b8", sw=7), 665, 130)
    save("smart-card-at-a-copier", 800, 600, b + lead(400, 60, 566, 124) + tag(290, 50, 330, ["*Microchip*"], 38) + name(270, 268, "Copier", size=46))
def app():
    s = R(230, 80, 340, 60, "#1d4ed8", 0, "none", 0) + mid(400, 123, "My codes", 38, "#ffffff", True)
    for i, (t, c) in enumerate((("Email", "032 511"), ("Bank", "115 639"), ("Shop", "712 988"))): s += T(250, 188 + i*118, t, 34, "#475569", True) + T(250, 242 + i*118, c, 58, "#1d4ed8", True) + C(530, 222 + i*118, 20, "#dbeafe", "#1d4ed8", 3) + P(f"M530 {222 + i*118} V{202 + i*118} A20 20 0 0 1 {547} {232 + i*118} Z", "#1d4ed8", "none", 0) + P(f"M244 {264 + i*118} H556", s="#cbd5e1", sw=3)
    save("one-time-codes", 800, 600, B(0, 0, 800, 600, "#e0f2fe") + big_phone(216, 20, 368, 562, s) + G(105, 300, 1.2, lock()) + G(695, 300, 1.2, key()))
if __name__ == "__main__":
    for f in (box_, zero, face, swipe, rejected, copier, app): f()
