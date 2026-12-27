"""Draws the What is the Systems Life Cycle lesson's own pictures (our own artwork, no brand names or logos).
Run: python3 scripts/life_cycle_intro_diagrams.py"""
from unit_7_drawings import *
save = saver("lifecycle")

def software_error():
    b = message("Sales system", ("Something went wrong", "Unknown error"), ("Close",), error, 42, "#334155")
    save("error-message", 800, 600, b)
def growth():
    b = B(0, 0, 800, 600, "#ffffff") + P("M80 60 V500 H760", s=INK, sw=7)
    for i, h in enumerate((90, 150, 215, 290, 370)): b += R(130 + i*125, 500 - h, 80, h, "#60a5fa", 5, INK, 4)
    b += P("M120 420 L250 340 L320 370 L460 230 L530 260 L690 90", s=OK, sw=16) + P("M730 50 L712 122 L662 76 Z", OK, "none", 0) + name(415, 562, "More work gets done", size=44)
    save("productivity-graph", 800, 600, b)
def payroll_plan():   # the data flow diagram: same boxes and flows as the original
    def proc(x, y, n, t): return R(x, y, 170, 128, PALE, 18, INK, 4) + P(f"M{x} {y + 38} H{x + 170}", s=INK, sw=3) + mid(x + 85, y + 30, n, 26, INK, True) + "".join(mid(x + 85, y + 68 + i*28, s, 24) for i, s in enumerate(t))
    def out_(x, y, w, t): return R(x, y, w, 66, "#dcfce7", 0, INK, 4) + mid(x + w/2, y + 43, t, 26, INK, True)
    def flow(x1, y1, x2, y2): return ar(x1, y1, x2, y2, INK, 4, 14)
    def t(x, y, *s): return lab(x, y, *s, size=22)
    b = B(0, 0, 1000, 730, "#ffffff")
    b += flow(150, 250, 228, 150) + flow(400, 100, 778, 100) + flow(340, 170, 460, 288) + flow(806, 168, 612, 288) + flow(455, 395, 300, 500) + flow(720, 500, 605, 390) + P("M860 168 V500", s=INK, sw=4) + P("M860 500 L852 478 L868 478 Z", INK, INK, 2) + flow(265, 632, 420, 664) + flow(880, 600, 920, 640)
    b += out_(14, 250, 150, "Payroll") + proc(230, 40, "1", ("Get valid", "transaction")) + proc(780, 40, "2", ("Get master",)) + proc(445, 290, "3", ("Calculate", "employee pay")) + proc(190, 504, "4", ("Make account", "entries")) + proc(690, 504, "5", ("Make pay", "cheque")) + out_(820, 640, 160, "Employee") + out_(422, 632, 250, "General ledger")
    b += t(108, 160, "Payroll", "transactions") + t(590, 86, "Employee ID") + t(318, 236, "Valid payroll", "transactions") + t(744, 230, "Employee", "pay data") + t(940, 330, "Name and", "address") + t(322, 434, "Employee pay") + t(700, 430, "Employee pay") + t(300, 682, "Account entries") + t(940, 596, "Pay cheque")
    save("payroll-system-plan", 1000, 730, b)

software_error(); growth(); payroll_plan()
save("cycle", 1000, 800, life_cycle())
