"""Draws the Effects of ICT on Transport lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_5_drawings.py. Run: python3 scripts/effects_transport_diagrams.py"""
from unit_5_drawings import *
save = saver("transport")

def limit(r=50, n="50"): return C(0, 0, r, "#ffffff", BAD, r*.24) + mid(0, r*.36, n, r, INK, True)
def speed_limit():
    b = B(0, 0, 800, 600, "#bae6fd") + B(0, 250, 800, 250, "#86c99a") + P("M340 250 H430 L760 520 H20 Z", "#64748b", "none", 0) + "".join(P(f"M{385 + (y - 250)*.02:.0f} {y} V{y + h}", s="#ffffff", sw=w) for y, h, w in ((268, 14, 5), (306, 26, 8), (360, 44, 12)))
    b += P("M610 330 V216", s=INK, sw=14) + P("M610 330 V216", s="#94a3b8", sw=7) + G(610, 156, 1.05, limit(56)) + "".join(P(d, s="#facc15", sw=10) for d in ("M520 116 V72 H564", "M656 72 H700 V116", "M700 200 V242 H656", "M564 242 H520 V200"))
    b += P("M0 440 Q400 390 800 440 V600 H0 Z", "#1f2937", INK, 6) + R(452, 448, 312, 134, "#0b1220", 12, "#64748b", 5) + G(526, 515, .84, limit(56)) + mid(668, 500, "Speed", 36, "#cbd5e1") + mid(668, 556, "50", 58, "#4ade80", True)
    b += C(210, 600, 150, "none", INK, 40) + C(210, 600, 150, "none", "#475569", 28) + P("M70 600 H350", s="#475569", sw=36) + R(330, 8, 140, 46, "#1f2937", 10, INK, 4) + C(400, 32, 13, "#38bdf8", "#ffffff", 4)
    save("speed-limit-camera", 800, 600, b)
def sleepy_driver():
    b = B(0, 0, 800, 600, "#1e293b") + R(190, 90, 260, 420, "#475569", 40, INK, 5) + G(320, 280, 1.9, bust("#0f766e", "#1f2937", "closed")) + P("M250 500 L394 396", s=INK, sw=30) + P("M250 500 L394 396", s="#94a3b8", sw=22)
    b += P("M-10 520 Q400 440 810 520 V610 H-10 Z", "#0f172a", INK, 5) + P("M150 610 A172 172 0 0 1 490 610", s=INK, sw=46) + P("M150 610 A172 172 0 0 1 490 610", s="#334155", sw=34) + C(188, 512, 28, SKIN, INK, 4) + C(452, 512, 28, SKIN, INK, 4)
    b += P("M620 210 L260 262 V312 Z", "#facc15", "none", 0).replace('fill="#facc15"', 'fill="#facc15" fill-opacity=".3"') + P("M270 262 H370 V306 H270 Z", s="#facc15", sw=6) + R(606, 168, 96, 70, "#e5e7eb", 10, INK, 5) + C(630, 203, 21, "#0b1220", INK, 3) + C(630, 203, 8, BAD, "none", 0) + tag(640, 110, 240, ("Eye camera",), 40)
    save("sleepy-driver-alarm", 800, 600, b + R(520, 330, 258, 128, BAD, 16, "#ffffff", 6) + mid(649, 412, "Wake up!", 54, "#ffffff", True) + "".join(P(f"M{560 + i*60} 318 V288", s="#facc15", sw=10) for i in range(4)))
def engine_stop():
    lamp = lambda: R(-34, -92, 68, 184, "#111827", 14, INK, 4) + C(0, -58, 24, "#ef4444", INK, 3) + C(0, 0, 24, "#57430b", INK, 3) + C(0, 58, 24, "#14532d", INK, 3)
    b = B(0, 0, 800, 600, "#e0f2fe") + B(0, 420, 800, 180, "#94a3b8") + P("M660 440 V240", s=INK, sw=18) + P("M660 440 V240", s="#94a3b8", sw=10) + G(660, 160, 1.15, lamp()) + B(574, 440, 18, 130, "#ffffff") + G(330, 408, 2.05, car("#0f766e"))
    b += G(60, 410, 1, "".join(C(x, y, r, "#e5e7eb", "#94a3b8", 3) for x, y, r in ((-6, 22, 30), (-34, 0, 28), (14, -6, 28), (-12, -30, 24)))) + P("M8 362 L112 466", s=BAD, sw=13) + P("M112 362 L8 466", s=BAD, sw=13)
    save("engine-stops-at-red-light", 800, 600, b + bubble(180, 60, 330, 130, (370, 268), ("Engine off:", "no fumes"), 50))
def sensors():
    b = B(0, 0, 800, 600, "#f8fafc") + B(0, 470, 800, 130, "#94a3b8") + P("M20 540 H780", s="#ffffff", sw=9).replace("/>", ' stroke-dasharray="60 40"/>') + G(400, 372, 2.6, car("#2563eb")) + R(360, 184, 66, 34, "#1f2937", 8, INK, 4) + B(366, 194, 54, 9, "#38bdf8", 3) + R(486, 222, 34, 24, "#111827", 5, INK, 3) + C(512, 234, 7, "#38bdf8") + P("M290 222 L276 184", s=INK, sw=8) + C(275, 180, 11, OK, INK, 3) + C(690, 420, 12, "#f59e0b", INK, 3) + C(112, 420, 12, "#a855f7", INK, 3)
    b += waves(706, 420, 0, 3, 1.2, "#b45309") + waves(96, 420, 180, 3, 1.2, "#7e22ce") + waves(393, 172, -90, 3, .9, "#0369a1")
    b += lead(610, 110, 520, 222) + tag(660, 80, 180, ("Camera",), 42) + tag(393, 48, 150, ("Lidar",), 42) + lead(170, 110, 268, 172) + tag(130, 80, 150, ("GPS",), 42) + lead(690, 330, 690, 408) + tag(690, 300, 170, ("Radar",), 42) + lead(108, 330, 112, 408) + tag(122, 300, 226, ("Ultrasonic",), 42)
    save("self-driving-car-sensors", 800, 600, b)
if __name__ == "__main__":
    for f in (engine_stop, speed_limit, sleepy_driver, sensors): f()
