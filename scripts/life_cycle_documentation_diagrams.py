"""Draws the Stage 5 Documentation lesson's own pictures (our own artwork, no brand names or logos).
Run: python3 scripts/life_cycle_documentation_diagrams.py  (run life_cycle_development_diagrams.py first: it draws the linked tables used here)"""
from unit_7_drawings import *
from computer_hardware_diagram import hdd, ram, keyboard, mouse, monitor, speakers, computer
from computer_system_types_diagram import printer
save = saver("documentation")

def flow():   # system flowchart of a parts system, keeping the original's idea
    def lines(x, y, t, size=25): return "".join(mid(x, y + 9 + (i - (len(t) - 1)/2)*29, s, size, INK, True) for i, s in enumerate(t))
    def proc(x, y, *t): return R(x - 120, y - 46, 240, 92, PALE, 4, INK, 4) + lines(x, y, t)
    def manual(x, y, *t): return P(f"M{x - 120} {y - 46} H{x + 120} L{x + 88} {y + 46} H{x - 88} Z", "#fef9c3", INK, 4) + lines(x, y, t, 24)
    def paper(x, y, *t): return P(f"M{x - 110} {y - 46} H{x + 110} V{y + 36} Q{x + 55} {y + 14} {x} {y + 36} Q{x - 55} {y + 60} {x - 110} {y + 36} Z", "#dcfce7", INK, 4) + lines(x, y - 6, t, 24)
    def store(x, y, t): return P(f"M{x - 90} {y - 34} V{y + 34} C{x - 90} {y + 60} {x + 90} {y + 60} {x + 90} {y + 34} V{y - 34}", "#ede9fe", INK, 4) + E(x, y - 34, 90, 20, "#ddd6fe", INK, 4) + mid(x, y + 22, t, 26, INK, True)
    def a(x1, y1, x2, y2): return ar(x1, y1, x2, y2, INK, 5, 15)
    b = B(0, 0, 900, 820, "#ffffff")
    b += a(140, 116, 140, 184) + a(260, 230, 330, 230) + a(590, 200, 660, 120) + a(590, 250, 660, 290) + a(450, 280, 450, 350) + a(450, 450, 450, 540) + a(140, 486, 140, 544) + a(260, 590, 326, 590) + a(330, 620, 240, 700) + a(570, 590, 640, 590) + a(760, 544, 760, 490) + a(760, 636, 760, 690) + a(640, 720, 550, 630) + a(660, 560, 540, 420)
    b += manual(140, 70, "Mechanic notes", "parts used") + proc(140, 230, "Operator types", "parts list") + proc(450, 230, "Check parts", "against stock") + paper(770, 90, "Invoice for", "customer") + paper(770, 300, "Error report:", "wrong parts")
    b += store(450, 400, "Stock file") + paper(760, 450, "Order to", "supplier") + manual(140, 440, "Delivery note", "arrives") + proc(140, 590, "Operator types", "delivery") + proc(450, 590, "Check order and", "add to stock") + proc(760, 590, "Reorder low", "stock") + paper(140, 750, "Error report:", "not ordered") + store(760, 750, "Orders file")
    save("system-flowchart", 900, 820, b)
def code():
    k, t, n, c = "#f472b6", "#e2e8f0", "#fde047", "#4ade80"
    ls = ((0, "# ask the user to set a password", c), (0, 'password = input("New password: ")', t), (0, "tries = 0", n), (0, "# allow three tries to log in", c), (0, "while tries &lt; 3:", k), (1, 'guess = input("Password: ")', t), (1, "if guess == password:", k), (2, 'print("Logged in")', t), (2, "break", k), (1, "tries = tries + 1", n))
    save("annotated-code", 800, 600, code_window(ls, "Login program", 30, 44))
def manual():
    b = B(0, 0, 800, 600, "#e7e5e4") + R(150, 30, 500, 540, "#1e3a8a", 10, INK, 5) + "".join(C(166, y, 13, "#cbd5e1", INK, 3) for y in range(70, 560, 48))
    b += mid(415, 112, "User guide", 64, "#ffffff", True) + mid(415, 164, "Home computer, model 1", 30, "#bfdbfe")
    b += G(415, 330, 1, R(-140, -110, 280, 180, "#d6d3d1", 10, INK, 4) + R(-112, -88, 160, 126, "#14532d", 8, INK, 3) + P("M-96 -64 H-20 M-96 -40 H10 M-96 -16 H-40", s="#4ade80", sw=8) + P("M70 -80 H118 M70 -56 H118", s=INK, sw=8) + P("M-160 80 H160 L184 134 H-184 Z", "#a8a29e", INK, 4) + P("M-140 98 H140 M-152 116 H152", s=INK, sw=8))
    b += mid(415, 530, "How to start and save your work", 28, "#ffffff")
    save("old-user-manual", 800, 600, b)
def requirements():
    b = B(0, 0, 800, 600, "#ffffff") + mid(400, 60, "What this program needs", 44, INK, True)
    b += table(20, 90, (190, 275, 295), (("Part", "Minimum", "Recommended"), ("System", "Windows 11", "Windows 11"), ("Processor", "2 cores, 1 GHz", "4 cores, 3 GHz"), ("Memory", "4 GB RAM", "8 GB RAM"), ("Storage", "64 GB free", "128 GB SSD"), ("Screen", "1280 × 720", "1920 × 1080"), ("Internet", "For updates", "Fast broadband")), 70, 30)
    save("program-requirements", 800, 600, b)
def printer_error():
    b = B(0, 0, 800, 600, "#dbeafe") + window(30, 40, 740, 520, "Printer error", "#334155") + error(120, 190, 1.1)
    b += T(208, 180, "The printer is not", 40, INK, True) + T(208, 230, "answering.", 40, INK, True) + "".join(T(72, 316 + i*50, t, 34) for i, t in enumerate(("1. Check the printer is switched on.", "2. Check the cable at both ends.", "3. Try to print again."))) + button(300, 466, 200, 68, "OK", size=36)
    save("printer-error", 800, 600, b)
def drive_picture(name_, size):
    b = B(0, 0, 800, 600, "#f8fafc") + R(170, 60, 460, 480, "#1f2933", 24, INK, 5) + R(204, 94, 392, 380, "#2563eb", 14, INK, 3) + mid(400, 180, "Solid-state drive", 44, "#ffffff", True) + R(240, 224, 320, 130, "#ffffff", 14, "#dc2626", 9) + mid(400, 316, size, 80, INK, True) + mid(400, 424, "SSD", 50, "#ffffff", True) + R(260, 492, 280, 30, "#fbbf24", 3, INK, 3) + "".join(C(x, y, 9, "#cbd5e1", INK, 2) for x in (188, 612) for y in (78, 522))
    save(name_, 800, 600, b)
def parts():
    def cell(x, y, t, art): return R(x - 120, y - 130, 240, 270, "#f1f5f9", 14, "#64748b", 3) + art + mid(x, y + 116, t, 34, INK, True)
    cpu = R(-52, -52, 104, 104, "#334155", 8, INK, 4) + "".join(P(f"M{d} -72 V-54 M{d} 54 V72 M-72 {d} H-54 M54 {d} H72", s=INK, sw=7) for d in (-30, 0, 30)) + mid(0, 11, "CPU", 32, "#ffffff", True)
    stick_ = R(-90, -30, 180, 60, "#15803d", 4, INK, 4) + "".join(R(-74 + i*40, -18, 28, 34, "#111827", 2, INK, 2) for i in range(4)) + P("M-84 36 H84", s="#fbbf24", sw=10)
    disk = R(-66, -52, 132, 104, "#1f2933", 10, INK, 4) + R(-50, -36, 100, 60, "#2563eb", 5, INK, 2) + mid(0, 5, "SSD", 34, "#ffffff", True)
    keys = R(-92, -38, 184, 76, "#e5e7eb", 8, INK, 4) + "".join(R(-80 + c*24, -26 + r*22, 18, 16, "#ffffff", 2, INK, 2) for r in range(3) for c in range(7))
    screen = R(-80, -62, 160, 100, "#1f2933", 8, INK, 4) + R(-70, -52, 140, 80, "#7dd3fc", 2, "none", 0) + P("M-14 38 H14 L22 62 H-22 Z", "#6b7280", INK, 3) + P("M-44 66 H44", s=INK, sw=8)
    prn = R(-56, -66, 112, 50, "#ffffff", 3, INK, 3) + R(-84, -22, 168, 70, "#475569", 10, INK, 4) + R(-56, 24, 112, 46, "#ffffff", 2, INK, 3) + C(60, 0, 7, "#22c55e", "none", 0)
    b = B(0, 0, 800, 600, "#ffffff")
    for i, (t, a) in enumerate((("Processor", cpu), ("Memory", stick_), ("Storage", disk), ("Keyboard", keys), ("Screen", screen), ("Printer", prn))):
        x, y = 135 + (i % 3)*265, 150 + (i//3)*290; b += cell(x, y, t, G(x, y - 24, 1, a))
    save("hardware-needed", 800, 600, b)
def choose_os():
    b = B(0, 0, 800, 600, "#ffffff")
    for x, col, t in ((30, "#2563eb", "A"), (470, "#7c3aed", "B")):
        b += R(x, 110, 300, 250, "#1f2933", 14, INK, 5) + R(x + 16, 126, 268, 218, col, 3, "none", 0) + "".join(R(x + 40 + c*80, 150 + r*70, 52, 48, "#ffffff", 9, INK, 2) for r in range(2) for c in range(3)) + B(x + 16, 310, 268, 34, "#e5e7eb") + P(f"M{x + 120} 360 H{x + 180} L{x + 196} 420 H{x + 104} Z", "#6b7280", INK, 4) + mid(x + 150, 480, "System " + t, 42, INK, True)
    save("which-operating-system", 800, 600, b + C(400, 240, 58, "#fde047", INK, 5) + mid(400, 260, "or", 56, INK, True))
def game_requirements():
    k = (("Part", "Minimum", "Recommended"), ("System", "Windows 11", "Windows 11"), ("Processor", "4 cores", "8 cores"), ("Memory", "8 GB RAM", "16 GB RAM"), ("Graphics", "6 GB card", "8 GB card"), ("Storage", "60 GB free", "60 GB on SSD"), ("Sound", "Any sound card", "Any sound card"))
    b = B(0, 0, 1000, 620, "#0f172a") + T(40, 66, "Star Racer game: system requirements", 42, "#ffffff", True) + table(30, 96, (220, 340, 380), k, 72, 34)
    save("game-requirements", 1000, 620, b)
flow(); code(); manual(); requirements(); printer_error(); parts(); choose_os(); game_requirements()
drive_picture("storage-500gb", "500 GB"); drive_picture("storage-2tb", "2 TB")

save("database-error", 800, 600, message("Database program", ("The database format", "is not recognised."), ("OK", "Help"), icon=error))
