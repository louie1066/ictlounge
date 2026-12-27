"""Draws the Stage 2 Design lesson's own pictures (our own artwork, no brand names or logos).
Run: python3 scripts/life_cycle_design_diagrams.py"""
from unit_7_drawings import *
save = saver("design")

def bank_plan():   # data flow diagram of a bank, keeping the boxes and flows of the original
    def proc(x, y, *t): return R(x, y, 210, 80, PALE, 18, INK, 4) + "".join(mid(x + 105, y + 50 + (i - (len(t) - 1)/2)*30, s, 28, INK, True) for i, s in enumerate(t))
    def ent(x, y, t, h=80): return R(x, y, 170, h, "#dcfce7", 0, INK, 4) + "".join(mid(x + 85, y + h/2 + 10 + (i - (len(t) - 1)/2)*30, s, 28, INK, True) for i, s in enumerate(t))
    def store(x, y, t): return B(x, y, 190, 84, "#fef9c3") + P(f"M{x} {y} H{x + 190} M{x} {y + 84} H{x + 190}", s=INK, sw=5) + "".join(mid(x + 95, y + 36 + i*32, s, 28, INK, True) for i, s in enumerate(t))
    def flow(d, hx, hy, a): return P(d, s=INK, sw=4) + G(hx, hy, 1, turn(a, P("M0 0 L-18 -9 V9 Z", INK, INK, 2)))
    def t(x, y, s): return lab(x, y, s, size=23)
    b = B(0, 0, 1000, 800, "#ffffff")
    b += flow("M815 70 H615", 615, 70, 180) + flow("M400 70 H214", 214, 70, 180) + flow("M400 90 H110 V196", 110, 196, 90) + flow("M915 540 V190 H615", 615, 190, 180)
    b += flow("M610 320 H860 V536", 860, 536, 90) + flow("M820 580 H730 V450 H615", 615, 450, 180) + flow("M400 320 H330 V240 H214", 214, 240, 180) + flow("M400 450 H290 V270 H214", 214, 270, 180) + flow("M190 580 H300 V470 H396", 396, 470, 0) + flow("M400 690 H194", 194, 690, 180) + flow("M400 430 H130 V284", 130, 284, -90) + flow("M905 640 V720 H615", 615, 720, 180)
    b += ent(820, 30, ("Bank", "manager"), 110) + ent(820, 540, ("Customer",), 100) + ent(20, 540, ("Third party",)) + ent(20, 650, ("Other bank",)) + store(20, 30, ("Customer", "database")) + store(20, 200, ("Account", "database"))
    b += proc(405, 40, "Open account") + proc(405, 150, "Online", "banking login") + proc(405, 290, "Withdraw") + proc(405, 420, "Deposit") + proc(405, 680, "Transfer funds")
    b += t(716, 56, "New account details") + t(307, 56, "Customer details") + t(268, 118, "Account details") + t(764, 176, "Login details") + t(736, 306, "Money amount") + t(730, 436, "Money amount") + t(248, 556, "Money amount") + t(298, 676, "Money amount") + t(760, 706, "Account and amount") + t(228, 420, "Balance update")
    save("bank-data-flow-diagram", 1000, 800, b)
def closed():
    b = B(0, 0, 800, 600, "#d6a37a") + "".join(P(f"M0 {y} H800", s="#b9825a", sw=5) for y in range(40, 600, 40)) + R(90, 70, 620, 530, "#57331f", 6, INK, 5) + R(118, 96, 564, 470, "#cbe8f7", 3, INK, 4)
    b += R(160, 130, 480, 330, "#fef08a", 10, INK, 6) + mid(400, 216, "GOING", 80, "#b91c1c", True) + mid(400, 306, "OUT OF", 80, "#b91c1c", True) + mid(400, 406, "BUSINESS", 80, "#b91c1c", True) + P("M140 540 L250 470 M600 540 L680 490", s="#ffffff", sw=10)
    save("going-out-of-business", 800, 600, b)
def entry_screen():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "Employee details")
    for i, (l, v) in enumerate((("First name", "Bob"), ("Surname", "Smith"), ("Home phone", "555 1234"))): b += T(50, 144 + i*82, l, 34) + box(270, 108 + i*82, 470, 56, v)
    b += T(50, 390, "Department", 34) + drop(270, 354, 470, 56, "Sales") + T(50, 472, "Manager", 34) + check(270, 438, True, 44) + button(270, 500, 220, 62, "Save", size=34) + button(520, 500, 220, 62, "Cancel", "#64748b", 34)
    save("data-entry-screen", 800, 600, b)
def report():
    b = B(0, 0, 800, 600, "#e2e8f0") + R(60, 16, 680, 568, "#ffffff", 4, INK, 4) + mid(400, 76, "Employee report", 46, INK, True) + mid(400, 118, "Green Hill Company", 28)
    b += R(96, 140, 140, 160, "#bfdbfe", 4, INK, 3) + G(166, 222, .66, bust("#0f766e", "#1f2937"))
    for i, (l, v) in enumerate((("Name", "Tom Allen"), ("Staff ID", "090234"), ("Phone", "555 1213"), ("Department", "Sales"))): b += T(262, 176 + i*40, l, 28, INK, True) + T(450, 176 + i*40, v, 28)
    b += P("M96 326 H704", s=INK, sw=4) + table(96, 346, (200, 200, 208), (("Month", "Hours", "Pay"), ("January", "160", "$2,400"), ("February", "152", "$2,280"), ("March", "168", "$2,520")), 46, 27) + T(96, 562, "Date: 4 April", 24) + T(600, 562, "Page 1", 24)
    save("printed-report", 800, 600, b)
def rule():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "Product table")
    b += table(44, 100, (360, 352), (("Field name", "Data type"), ("ProductID", "Number"), ("ProductName", "Short text"), ("ProductPrice", "Currency")), 62, 34)
    b += R(36, 392, 728, 168, "#fef2f2", 8, "#dc2626", 7) + T(58, 446, "Validation rule", 34, INK, True) + box(360, 412, 386, 52, ">= 0") + T(58, 524, "Error message", 34, INK, True) + box(360, 490, 386, 52, "Price cannot be negative", 29)
    save("validation-rule", 800, 600, b)
save("message-too-young", 800, 600, message("Driving school", ("You must be 17", "or older to", "book lessons!"), ("OK", "Help"), warning, 46))
save("message-male-or-female", 800, 600, message("Student form", ("You can only", "enter male", "or female!"), ("OK", "Help"), warning, 46))
def password():
    b = B(0, 0, 800, 600, "#e0ecf7") + window(30, 50, 740, 500, "Create an account") + G(130, 210, 1.2, lock())
    b += T(230, 170, "Password", 36, INK, True) + field(230, 188, 490, 70, 8, dots=True) + T(230, 320, "Type it again", 36, INK, True) + field(230, 338, 490, 70, 8, dots=True)
    b += button(230, 450, 230, 68, "OK", size=36) + button(490, 450, 230, 68, "Cancel", "#64748b", 36)
    save("password-typed-twice", 800, 600, b)
bank_plan(); closed(); entry_screen(); report(); rule(); password()
