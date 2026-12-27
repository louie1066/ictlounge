"""Draws the Stage 6 Evaluation lesson's own pictures (our own artwork, no brand names or logos).
Run: python3 scripts/life_cycle_evaluation_diagrams.py  (the life cycle diagram comes from unit_7_drawings.py)"""
from unit_7_drawings import *
save = saver("evaluation")

def checklist():
    b = B(0, 0, 800, 600, "#e0ecf7") + R(90, 40, 620, 540, "#ffffff", 8, INK, 5) + R(300, 16, 200, 54, "#94a3b8", 10, INK, 4) + mid(400, 130, "Requirements", 48, INK, True)
    for i, (t, on) in enumerate((("Prints pay slips", True), ("Easy to use", True), ("Works quickly", True), ("Keeps data safe", True), ("Sends reports", False))): b += check(140, 170 + i*78, on, 56) + T(224, 212 + i*78, t, 42)
    save("requirements-checklist", 800, 600, b)
def extra_features():
    b = B(0, 0, 800, 600, "#ffffff") + window(20, 20, 760, 560, "Shop system", "#334155")
    items = (("Sales", "#1d4ed8"), ("Stock", "#b45309"), ("Staff", "#047857"), ("Reports", "#7c3aed"), ("Orders", "#be185d"))
    for i, (t, col) in enumerate(items + (("New: online", "#dc2626"),)):
        x, y = 56 + (i % 3)*236, 110 + (i//3)*230; b += R(x, y, 210, 200, col, 22, INK, 5) + (P(f"M{x + 105} {y + 40} V{y + 112} M{x + 69} {y + 76} H{x + 141}", s="#ffffff", sw=18) if i == 5 else R(x + 65, y + 36, 80, 88, "#ffffff", 8, "none", 0) + text_lines(x + 78, y + 58, 54, 3, 22, col)) + mid(x + 105, y + 172, "Online" if i == 5 else t, 36, "#ffffff", True)
    save("extra-functions", 800, 600, b)
checklist(); extra_features()
save("life-cycle", 1000, 800, life_cycle())
