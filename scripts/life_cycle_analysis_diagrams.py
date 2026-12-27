"""Draws the Stage 1 Systems Analysis lesson's own pictures (our own artwork, no brand names or logos).
Run: python3 scripts/life_cycle_analysis_diagrams.py"""
from unit_7_drawings import *
save = saver("analysis")

save("system-error", 800, 600, message("System error", ("The file could", "not be saved", "Error code 504"), ("OK",), error, 40, "#334155"))
def scales():
    b = B(0, 0, 800, 600, "#fefce8") + R(250, 540, 300, 34, "#78716c", 12, INK, 4) + R(384, 140, 32, 404, "#a8a29e", 6, INK, 4)
    b += P("M140 214 L660 106", s=INK, sw=26) + P("M140 214 L660 106", s="#a8a29e", sw=18) + C(400, 160, 24, "#78716c", INK, 4)
    for x, y, py, col, t in ((150, 212, 450, "#2563eb", ("Benefits",)), (650, 108, 330, "#dc2626", ("Costs",))):
        b += P(f"M{x} {y} L{x - 110} {py} M{x} {y} L{x + 110} {py}", s="#57534e", sw=5) + C(x, py - 66, 80, col, INK, 5) + mid(x, py - 53, t[0], 36, "#ffffff", True) + P(f"M{x - 124} {py} H{x + 124} L{x + 94} {py + 26} H{x - 94} Z", "#a8a29e", INK, 4)
    save("cost-and-benefit-scales", 800, 600, b)
def talk():
    b = B(0, 0, 800, 600, "#f0f9ff") + floor_line()
    b += G(200, 330, 1.45, bust("#0f766e", "#1f2937")) + G(600, 330, 1.45, bust("#b45309", "#5b3a1e")) + R(40, 468, 720, 34, WOOD, 6, INK, 4) + R(90, 502, 24, 58, "#a47a4d", 2, INK, 4) + R(686, 502, 24, 58, "#a47a4d", 2, INK, 4)
    b += bubble(40, 40, 320, 120, (200, 214), ("What do you", "need?"), 38) + bubble(440, 40, 320, 120, (600, 214), ("A faster", "system!"), 38)
    save("fact-finding-talk", 800, 600, b)
def questionnaire():
    b = B(0, 0, 800, 600, "#e0ecf7") + R(60, 30, 680, 540, "#ffffff", 8, INK, 5) + mid(400, 110, "QUESTIONNAIRE", 52, INK, True) + mid(400, 176, "How often do you use it?", 40)
    for i, t in enumerate(("Very often", "Often", "Sometimes", "Rarely")): b += T(150, 264 + i*82, t, 42) + check(560, 228 + i*82, i == 2, 50)
    b += G(668, 388, 1, turn(38, R(-16, -190, 32, 170, "#1d4ed8", 6, INK, 4) + P("M-16 -20 H16 L0 24 Z", "#fde68a", INK, 4)))
    save("questionnaire", 800, 600, b)
def tables():
    def t(x, y, w, title, fields):
        return R(x, y, w, 56 + len(fields)*46 + 10, "#ffffff", 8, INK, 4) + R(x, y, w, 56, BLUE_D, 8, INK, 4) + mid(x + w/2, y + 39, title, 32, "#ffffff", True) + "".join(T(x + 16, y + 92 + i*46, f, 30, INK, i == 0) for i, f in enumerate(fields))
    b = B(0, 0, 800, 600, "#eff6ff") + P("M250 130 H300 V216 H310 M490 216 H510 V100 H550", s=INK, sw=6)
    b += t(20, 40, 230, "Customer", ("Customer ID", "Name", "City", "Phone")) + t(285, 150, 225, "Sales", ("Sale ID", "Customer ID", "Product ID", "Staff ID", "Quantity", "Date")) + t(550, 40, 230, "Product", ("Product ID", "Name", "Price")) + t(550, 350, 230, "Staff", ("Staff ID", "Name")) + P("M510 394 H530 V436 H550", s=INK, sw=6)
    save("database-design", 800, 600, b)
def manual():
    b = B(0, 0, 800, 600, "#f8fafc") + P("M190 60 L250 30 H640 L580 60 Z", "#cbd5e1", INK, 4) + P("M580 60 L640 30 V520 L580 570 Z", "#1e3a8a", INK, 4) + R(190, 60, 390, 510, "#2563eb", 8, INK, 5)
    b += R(190, 60, 62, 510, "#1d4ed8", 8, INK, 5) + "".join(C(221, y, 14, "#e5e7eb", INK, 4) for y in (140, 315, 490)) + R(286, 130, 270, 190, "#ffffff", 8, INK, 4) + mid(421, 190, "Operations", 44, INK, True) + mid(421, 248, "manual", 44, INK, True) + mid(421, 298, "Payroll system", 30) + text_lines(290, 390, 250, 4, 30, "#bfdbfe", 10)
    save("operations-manual", 800, 600, b)

scales(); talk(); questionnaire(); tables(); manual()
