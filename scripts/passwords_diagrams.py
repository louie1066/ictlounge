"""Draws the Using Passwords lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/passwords_diagrams.py"""
from unit_4_drawings import *
save = saver("passwords")
stop = lambda: C(0, 0, 62, "#ffffff", BAD, 13) + '<clipPath id="stop"><circle r="58"/></clipPath><g clip-path="url(#stop)">' + G(0, -4, .66, person("#475569")) + "</g>" + P("M-44 -44 L44 44", s=BAD, sw=13)

def denied(): save("access-denied-2", 800, 600, big_laptop(140, 80, 520, 320, B(140, 80, 520, 320, "#ffffff") + G(260, 240, 1.45, stop()) + name(500, 226, "Access", "denied", size=64, col="#b91c1c")), "#fecaca")
def log_on():
    b = B(0, 0, 800, 600, "#155e75") + C(400, 150, 98, "#e0f2fe", INK, 6) + '<clipPath id="c"><circle cx="400" cy="150" r="95"/></clipPath><g clip-path="url(#c)">' + G(400, 150, 1, person()) + "</g>"
    save("log-on-screen", 800, 600, b + T(190, 304, "Username", 36, "#ffffff", True) + field(190, 318, 420, 62, "sam.lee", 38) + T(190, 424, "Password", 36, "#ffffff", True) + field(190, 438, 420, 62, 9, dots=True) + button(300, 522, 200, 60, "Log on", OK, 36))
def masked():
    b = T(70, 70, "What you type", 46, INK, True) + field(70, 92, 660, 110, "Blu3-Kite!", 60) + T(70, 336, "What the screen shows", 46, INK, True) + R(70, 358, 660, 110, "#ffffff", 5, "#64748b", 3) + "".join(C(120 + i*46, 413, 14, INK) for i in range(10)) + ar(400, 214, 400, 280, WIFI, 11, 26)
    save("masked-password", 800, 600, b + name(400, 540, "Nobody can read it over your shoulder", size=38, col="#166534"), "#e0f2fe")
def cracking():
    rows = [("123456", "Cracked", "under 1 second"), ("sunshine", "Cracked", "under 1 second"), ("sam2012", "Cracked", "a few seconds"), ("qwerty", "Cracked", "under 1 second"), ("Gx7!pLq2#vR9", "Trying...", "years")]
    b = B(0, 0, 800, 600, "#0b1220") + name(400, 64, "Password cracking software", size=48, col="#4ade80") + P("M30 92 H770", s="#4ade80", sw=4)
    for i, (p, st, t) in enumerate(rows): b += code(36, 160 + i*96, p, 44, "#ffffff") + T(400, 158 + i*96, st, 38, "#fca5a5" if st == "Cracked" else "#4ade80", True) + T(764, 158 + i*96, t, 30, "#cbd5e1", False, "end") + P(f"M30 {188 + i*96} H770", s="#334155", sw=3)
    save("cracking-weak-passwords", 800, 600, b)
def weak_strong():
    rows = [("rose", "R0semary!1033@"), ("football", "F00t-ba11_Kick$7"), ("jellyfish", "Je11y%22Fi$hTank"), ("abc123", "aBc!97_Zebra+3")]
    b = B(0, 0, 340, 600, "#fee2e2") + B(340, 0, 460, 600, "#dcfce7") + B(0, 0, 340, 100, "#b91c1c") + B(340, 0, 460, 100, "#15803d") + name(170, 68, "Weak", size=54, col="#ffffff") + name(570, 68, "Strong", size=54, col="#ffffff")
    save("weak-and-strong-passwords", 800, 600, b + "".join(P(f"M0 {225 + i*125} H800", s="#94a3b8", sw=3) for i in range(3)) + "".join(T(36, 178 + i*125, a, 46) + T(366, 178 + i*125, c, 46) for i, (a, c) in enumerate(rows)))
def strength():
    rows = [("Very weak", "#dc2626", "#fee2e2", "Seconds or minutes", ("Tq7", "m4Kz9")), ("Weak", "#ea580c", "#ffedd5", "Hours or days", ("hT8qLm2", "9rVx3Gk7")), ("Good", "#ca8a04", "#fef9c3", "Months or years", ("w5R!kP9zT2", "Zu8$Lq4@xN6")), ("Strong", "#16a34a", "#dcfce7", "Hundreds of years or more", ("B7#nV2!yK9@pQ4", "g8T$zL3%mX6!rW5^"))]
    b = name(550, 52, "How strong is your password?", size=44)
    for i, (t, c, pale, tm, pw) in enumerate(rows):
        y = 84 + i*140; b += R(20, y, 1060, 128, pale, 12, c, 5) + "".join(R(40, y + 14 + k*52, 70 + len(p)*35, 46, c, 23, INK, 2) + T(60, y + 47 + k*52, p, 30, "#ffffff", True) + C(74 + len(p)*35, y + 37 + k*52, 21, "#ffffff", INK, 2) + mid(74 + len(p)*35, y + 47 + k*52, len(p), 26, INK, True) for k, p in enumerate(pw)) + T(720, y + 54, t, 40, INK, True) + T(720, y + 98, tm, 29)
    save("password-strength-chart", 1100, 700, b + name(550, 684, "The number in the circle = how many characters", size=32))
def cracker():
    b = B(0, 0, 800, 600, "#1e293b") + win(40, 40, 720, 520, "Password cracker", "#7f1d1d") + G(190, 230, 1.7, hacker()) + "".join(P(f"M330 {150 + i*62} H720", s="#cbd5e1", sw=2) + code(344, 138 + i*62, t, 38, c) for i, (t, c) in enumerate((("password", "#64748b"), ("letmein", "#64748b"), ("abc123", "#b91c1c"))))
    b += R(330, 292, 390, 70, "#fee2e2", 6, BAD, 4) + name(525, 340, "Match: abc123", size=40, col="#991b1b") + bar(80, 410, 640, 44, 1, BAD) + name(400, 520, "Weak password found", size=46)
    save("password-cracker", 800, 600, b)
def protected():
    s = B(90, 40, 620, 420, "#1e1b4b") + G(400, 140, 1.15, shield()) + name(400, 262, "You are protected", size=52, col="#ffffff")
    for i, (t, st) in enumerate((("Spyware", "0 found"), ("Last scan", "Today"), ("Updates", "On"))): s += R(108 + i*200, 296, 184, 146, "#312e81", 10, "#a5b4fc", 3) + name(200 + i*200, 352, t, size=34, col="#c7d2fe") + name(200 + i*200, 408, st, size=36, col="#ffffff")
    save("anti-spyware-protection", 800, 600, big_screen(90, 40, 620, 420, s))
if __name__ == "__main__":
    for f in (denied, log_on, masked, cracking, weak_strong, strength, cracker, protected): f()
