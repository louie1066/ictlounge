"""Draws the Protection of Data lesson's own pictures (our own artwork, no brand names or logos; web addresses use .example).
Uses the shared drawings in unit_7_drawings.py. Run: python3 scripts/safety_protect_diagrams.py"""
from unit_7_drawings import *
save = saver("safety-protect")

def bg(c="#e0ecf7", w=800, h=600): return B(0, 0, w, h, c)
def title(t, x=400, y=66, col="#1e3a8a", size=48): return name(x, y, t, size=size, col=col)
def finger(x, y, s=1, col="#67e8f9"):
    r = "".join(P(f"M{-20*k} {36 + 17*k} V0 C{-20*k} {-37*k} {20*k} {-37*k} {20*k} 0 V{30 + 19*k}", s=col, sw=9) for k in range(1, 8))
    return G(x, y, s, P("M0 -4 V56", s=col, sw=9) + r)
def print_(): save("fingerprint", 800, 600, bg("#0f172a") + finger(400, 270, 1.25))
def body():
    b = bg("#1d4ed8") + title("Body parts as a password", col="#ffffff")
    b += C(400, 185, 70, "#bfdbfe", INK, 5) + P("M290 570 V350 q0 -70 75 -75 h70 q75 5 75 75 V570 Z", "#bfdbfe", INK, 5) + finger(400, 440, .5, "#1e3a8a")
    for x, y, w, h, tx, ty, t in ((322, 108, 156, 156, 140, 190, "Face"), (368, 158, 64, 26, 660, 171, "Eyes"), (320, 360, 160, 170, 660, 445, "Finger")):
        b += R(x, y, w, h, "none", 10, "#fde047", 6) + lead(tx, ty, x if tx < 400 else x + w, y + h/2 if t != "Eyes" else 171) + tag(tx, ty, 180, (t,), 40)
    save("body-parts-as-a-password", 800, 600, b)
def certificate():
    b = bg("#e2e8f0") + window(40, 30, 720, 540, "Certificate viewer", "#334155")
    for i, (h, v) in enumerate((("Issued to", "www.mybank.example"), ("Issued by", "Trusted CA"), ("Valid from", "1 January"), ("Valid until", "31 December"), ("Public key", "3F 9A 0C 7B ..."))):
        y = 150 + i*88
        b += T(80, y, h, 34, "#475569") + T(300, y, v, 34, INK, True) + P(f"M70 {y + 30} H730", s="#cbd5e1", sw=3)
    save("certificate-viewer", 800, 600, b + G(680, 480, 1.1, C(0, 0, 56, "#fbbf24", INK, 5) + good(0, 0, 1.1)))
def server(x, y, col): return R(x - 60, y - 90, 120, 180, col, 14, INK, 5) + "".join(R(x - 38, y - 62 + i*44, 76, 16, "#ffffff", 4, "none", 0) for i in range(3))
def arrow(x1, x2, y, col): d = 22 if x2 > x1 else -22; return P(f"M{x1} {y} H{x2} M{x2 - d} {y - 16} L{x2} {y} L{x2 - d} {y + 16}", s=col, sw=8)
def http():
    b = bg("#ffffff", 800, 700)
    for y, lab, col, out, back in ((0, "HTTP", "#c2410c", "password: cat123", "Hello John"), (350, "HTTPS", "#0f766e", "x7#Qp9!vT2", "9$kLm4@zR")):
        b += G(110, y + 165, .75, globe(100)) + name(110, y + 300, "Browser", size=36) + server(690, y + 160, col) + name(690, y + 300, "Server", size=36)
        b += name(400, y + 75, out, size=38) + arrow(215, 605, y + 105, col) + name(400, y + 175, lab, size=54, col=col) + arrow(605, 215, y + 215, col) + name(400, y + 275, back, size=38)
    save("http-and-https", 800, 700, b + P("M30 350 H770", s="#cbd5e1", sw=4))
def url(fname, pre, col, secure):
    b = bg("#dbeafe") + R(30, 190, 740, 180, "#ffffff", 90, col, 10) + G(125, 290, 1.3, lock("#22c55e" if secure else "#94a3b8", secure)) + T(200, 303, pre + "www", 76, INK, True)
    b += P("M560 340 l0 170 l44 -40 l34 72 l44 -20 l-34 -70 l60 -4 Z", "#111827", "#ffffff", 7)
    save(fname, 800, 600, b + name(280, 500, "Secure" if secure else "Not secure", size=60, col="#166534" if secure else "#b91c1c"))
def key_(x, y, s=1, col="#facc15"): return G(x, y, s, C(0, 0, 62, col, INK, 7) + C(-18, 0, 17, "#ffffff", INK, 6) + P("M58 -17 H230 V17 H200 V48 H170 V17 H145 V40 H118 V17 H58 Z", col, INK, 7))
def locked_key():
    b = bg("#0f172a") + binary_wall(760, 560, 40, "#155e75") + key_(200, 210, 1.4, "#67e8f9") + G(540, 400, 2.6, lock())
    save("encryption-key-and-lock", 800, 600, b)
def cipher():
    b = bg("#ffffff") + name(205, 66, "Plaintext", size=46, col="#166534") + name(595, 66, "Ciphertext", size=46, col="#b91c1c") + P("M400 30 V570", s="#94a3b8", sw=5)
    for i, (a, c) in enumerate(zip(("Dear Tim,", "here is the", "profit report", "for last year.", "Please keep", "it private."), ("0stKgNGa9fv", "w1JDkv4PV+L", "FhSmZgQ2hcj", "ZvkoFu+y3fA", "N/q6TrR8YSn", "idsi16CrN7n"))):
        b += T(50, 150 + i*76, a, 44) + code(430, 150 + i*76, c, 44, "#1f2937")
    save("plaintext-and-ciphertext", 800, 600, b)
def files():
    b = bg("#f0fdf4") + P("M90 130 H300 L350 190 H710 V520 H90 Z", "#f59e0b", INK, 7) + R(130, 160, 540, 300, "#ffffff", 8, INK, 4) + text_lines(170, 210, 420, 5, 46)
    save("locked-personal-files", 800, 600, b + P("M90 260 H710 V520 H90 Z", "#fbbf24", INK, 7) + G(400, 400, 1.8, lock("#22c55e")))
def records():
    b = bg("#fef2f2") + P("M310 170 V110 H490 V170", s="#64748b", sw=30) + R(150, 160, 500, 360, "#ffffff", 40, INK, 7) + P("M360 230 H440 V300 H510 V380 H440 V450 H360 V380 H290 V300 H360 Z", "#dc2626")
    save("locked-medical-records", 800, 600, b + G(200, 480, 1.8, lock()))
def email():
    b = bg("#eff6ff") + R(190, 70, 420, 330, "#ffffff", 8, INK, 5) + mid(400, 260, "@", 190, "#64748b", True)
    b += P("M130 230 L400 410 L670 230 V520 H130 Z", "#fbbf24", INK, 7)
    save("locked-email", 800, 600, b + G(400, 460, 1.7, lock("#22c55e")))
def computer():
    b = bg("#f5f3ff") + big_screen(140, 60, 520, 350, code(180, 150, "a9#Kd0!qLm2x", 40, "#4ade80") + code(180, 220, "7Rt%yU8#pZ4s", 40, "#4ade80"), "#0f172a") + R(160, 490, 480, 80, "#cbd5e1", 14, INK, 5) + keys_(196, 505)
    save("locked-computer", 800, 600, b + G(400, 370, 1.9, lock()))
def keys_(x, y): return "".join(R(x + c*42, y + r*28, 32, 20, "#ffffff", 4, INK, 2) for r in range(2) for c in range(10))
def wall():
    b = bg("#1e3a8a") + name(400, 80, "Firewall", size=54, col="#ffffff") + G(120, 340, 1.8, client()) + G(400, 340, 1, firewall(170, 340)) + G(670, 340, 1, globe(105))
    b += arrow(555, 505, 250, "#f87171") + bad(520, 205, .5) + arrow(555, 505, 430, "#f87171") + bad(520, 475, .5) + arrow(565, 225, 340, "#4ade80") + good(400, 340, .7)
    save("firewall-protects-a-computer", 800, 600, b + name(670, 520, "Internet", size=40, col="#ffffff") + name(120, 520, "Device", size=40, col="#ffffff"))
def alert():
    b = bg("#e2e8f0") + window(40, 40, 720, 520, "Firewall alert", "#0f766e") + warning(130, 180, 1.2) + T(220, 165, "The firewall has", 40, INK, True) + T(220, 215, "blocked a program", 40, INK, True)
    b += T(80, 310, "Name: Free Game", 36) + T(80, 362, "Publisher: Unknown", 36) + T(80, 430, "Allow it to use the network?", 34)
    save("firewall-alert", 800, 600, b + button(330, 462, 190, 66, "Allow", "#64748b", 34) + button(545, 462, 190, 66, "Block", "#1d4ed8", 34))
def two_step():
    b = bg("#60a5fa") + name(250, 80, "1. Password", size=46, col="#ffffff") + name(645, 80, "2. Verify", size=46, col="#ffffff")
    b += big_laptop(50, 130, 400, 300, field(110, 210, 280, 60, "Username", 32) + field(110, 285, 280, 60, "* * * * *", 32) + button(170, 362, 160, 52, "Log in", "#1d4ed8", 30), "#eff6ff")
    b += R(540, 120, 210, 420, "#111827", 30, INK, 4) + R(555, 150, 180, 350, "#ffffff", 10, "none", 0) + name(645, 230, "Code", size=42) + name(645, 300, "4 8 1 6", size=46, col="#1d4ed8") + good(645, 400, 1.6)
    save("password-then-verify", 800, 600, b)
def otp():
    b = bg("#f1f5f9") + big_phone(160, 20, 480, 560, "") + R(200, 70, 400, 130, "#e5e7eb", 24, INK, 3) + name(400, 125, "Your code is 6752.", "Do not share it.", size=34)
    b += name(400, 270, "Enter your code", size=42, col="#be123c") + "".join(R(230 + i*90, 310, 70, 90, "#ffffff", 12, INK, 4) + name(265 + i*90, 374, t, size=52) for i, t in enumerate(("6", "7", "5", "_")))
    save("one-time-passcode", 800, 600, b + button(270, 450, 260, 72, "Verify", "#be123c", 38))
def authenticator():
    b = bg("#ecfeff") + big_phone(150, 20, 500, 560, "") + name(400, 105, "Authenticator", size=46, col="#1e3a8a")
    for i, (t, n) in enumerate((("School", "032 511"), ("Email", "115 639"), ("Bank", "712 988"))):
        y = 140 + i*130
        b += R(190, y, 420, 115, "#ffffff", 14, "#94a3b8", 3) + T(215, y + 40, t, 30, "#475569") + T(215, y + 93, n, 52, "#1d4ed8", True) + C(560, y + 58, 26, "none", "#cbd5e1", 10) + P(f"M560 {y + 32} a26 26 0 0 1 26 26", s="#1d4ed8", sw=10)
    save("authenticator-app", 800, 600, b)
def login():
    b = bg("#1e4e6e") + R(300, 40, 200, 200, "#93c5fd", 24, "#ffffff", 8) + G(400, 160, 1.6, bust("#2563eb"))
    b += field(170, 290, 460, 80, "User name", 40) + field(170, 395, 460, 80, "Password", 40) + button(280, 500, 240, 70, "Log in", "#16a34a", 38)
    save("log-in-screen", 800, 600, b)
for f in (print_, body, certificate, http, locked_key, cipher, files, records, email, computer, wall, alert, two_step, otp, authenticator, login): f()
url("http-web-address", "http://", "#b91c1c", False); url("https-web-address", "https://", "#16a34a", True)
