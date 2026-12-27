"""Draws the Threats to Data lesson's own pictures (our own artwork, no brand names or logos; web addresses use .example).
Uses the shared drawings in unit_7_drawings.py. Run: python3 scripts/safety_threats_diagrams.py"""
from unit_7_drawings import *
save = saver("safety-threats")

def thief(x, y, s=1): return G(x, y, s, bust("#111827", "#111827") + R(-48, -16, 96, 32, "#111827", 15, INK, 2) + C(-15, 0, 8, "#ffffff", "none", 0) + C(15, 0, 8, "#ffffff", "none", 0))
def bg(c="#e0ecf7", w=800, h=600): return B(0, 0, w, h, c)
def title(t, x=400, y=66, col="#1e3a8a", size=48): return name(x, y, t, size=size, col=col)
def keys(x, y, cols=10, rows=4, k=52): return "".join(R(x + c*(k + 8) + r*10, y + r*(k + 8), k, k, "#f8fafc", 8, INK, 3) for r in range(rows) for c in range(cols))
def card_(x, y, s=1, col="#dc2626"): return G(x, y, s, R(-110, -70, 220, 140, col, 14, INK, 5) + B(-108, -48, 216, 30, "#1f2937") + R(-86, 0, 46, 34, "#fbbf24", 6, INK, 3) + mid(30, 46, "1234 5678", 28, "#ffffff", True))

def phishing_rod():
    b = bg("#bae6fd") + desk(30, 470, 740) + big_laptop(90, 210, 220, 160, thief(200, 300, .8), "#dc2626") + big_laptop(490, 210, 220, 160, "", "#dc2626")
    b += P("M270 270 Q390 40 600 80", s="#92400e", sw=14) + P("M600 80 V240", s=INK, sw=5) + P("M600 240 q0 34 -28 26", s="#64748b", sw=9) + R(535, 250, 130, 88, "#fde047", 8, INK, 4) + name(600, 288, "Your", "data", size=30)
    save("phishing-for-your-data", 800, 600, b)
def key_logger():
    b = bg("#164e63") + R(70, 200, 660, 290, "#334155", 24, INK, 6) + keys(105, 225) + limb([(170, 620), (300, 420)], 66, SKIN) + limb([(630, 620), (500, 420)], 66, SKIN)
    b += R(270, 50, 260, 100, "#111827", 16, "#e5e7eb", 4) + C(330, 100, 30, "#ef4444", INK, 4) + mid(440, 120, "REC", 58, "#ffffff", True)
    save("key-logger-recording", 800, 600, b)
def wall():
    b = bg("#1e3a8a") + G(120, 320, 1.8, client()) + G(400, 320, 1, firewall(170, 330)) + G(670, 320, 1, globe(105))
    for y in (220, 320, 420): b += P(f"M555 {y} H505 M525 {y - 18} L505 {y} L525 {y + 18}", s="#f87171", sw=12) + bad(520, y - 44, .45)
    save("firewall-blocks-a-hacker", 800, 600, b + name(400, 90, "Firewall", size=54, col="#ffffff") + name(670, 500, "Internet", size=40, col="#ffffff"))
def scrambled():
    b = bg("#0f172a") + name(400, 80, "What the hacker sees", size=46, col="#ffffff")
    for i, t in enumerate(("7Gq#x9Lm2@vT4pZs", "k0R!fW8n^D3uJ6hY", "Qe5$aB1c%N9iX2oM", "4tV%yH7jK0lP8sGd", "zU3mE6rC9wF1qA5b")):
        b += code(90, 170 + i*76, t, 58, "#4ade80")
    save("encrypted-data-is-unreadable", 800, 600, b + G(700, 530, 1.1, lock()))
def bank_email():
    b = bg("#f1f5f9") + window(30, 30, 740, 540, "Inbox") + T(60, 140, "From: Your Bank", 38, INK, True) + T(60, 190, "Subject: Account problem", 34)
    b += B(34, 214, 732, 90, "#1e3a8a") + T(60, 273, "MY BANK", 46, "#ffffff", True) + para(400, 356, ("Dear customer, confirm your", "password using the link below."), 34, 46)
    b += T(80, 470, "http://my-bank.security-check.example", 30, "#1d4ed8") + P("M80 482 H640", s="#1d4ed8", sw=3) + warning(690, 510, 1.1)
    save("fake-bank-email", 800, 600, b)
def spot():
    b = bg("#ffffff", 1000, 700) + name(500, 60, "How to spot a phishing email", size=46, col="#1e3a8a") + R(30, 100, 600, 570, "#f8fafc", 16, INK, 5)
    b += T(55, 160, "From: help@paymnt-team.example", 30, INK, True) + T(55, 245, "URGENT: act today!", 36, BAD, True) + T(55, 340, "Dear custommer,", 34) + T(55, 388, "you acount is lock.", 34)
    b += button(55, 470, 330, 72, "Click here", "#1d4ed8", 36) + T(55, 600, "http://pay.example.win", 30, "#1d4ed8")
    for y, ls in ((125, ("Strange", "sender")), (245, ("False", "urgency")), (365, ("Bad spelling", "and grammar")), (545, ("Link goes", "somewhere odd"))):
        b += lead(670, y, 590 if y != 545 else 420, y if y != 545 else 590) + tag(830, y, 290, ls, 36)
    save("how-to-spot-phishing", 1000, 700, b)
def envelope():
    b = bg("#0f766e") + big_laptop(150, 160, 500, 300, "", "#134e4a") + R(270, 100, 260, 220, "#ffffff", 8, INK, 5) + text_lines(300, 140, 200, 3, 30)
    b += P("M220 230 L400 340 L580 230 V420 H220 Z", "#fbbf24", INK, 6) + name(400, 450, "Phishing email", size=34, col="#ffffff") + thief(690, 300, 1.2) + G(400, 62, .7, C(0, 0, 40, "#f8fafc", INK, 5) + C(-14, -4, 10, INK) + C(14, -4, 10, INK) + P("M-14 24 H14", s=INK, sw=6))
    save("phishing-email-hides-a-thief", 800, 600, b)
def pharming():
    b = bg("#fdf2f8") + name(400, 60, "Pharming", size=52, col="#9d174d") + G(120, 250, 1.3, bust("#7c3aed")) + name(120, 440, "You", size=36)
    b += window(380, 110, 370, 180, "Real website", "#15803d", 30) + name(565, 240, "You never", "get there", size=32)
    b += window(380, 370, 370, 180, "Fake website", "#b91c1c", 30) + thief(470, 490, .6) + name(635, 480, "Looks the", "same!", size=34)
    b += P("M220 260 H340", s="#64748b", sw=12) + P("M290 270 C310 330 290 440 365 460 M338 436 L365 460 L332 474", s=BAD, sw=12) + bad(340, 250, .8)
    save("pharming-sends-you-to-a-fake-site", 800, 600, b)
def address(y, url, col, secure):
    return R(40, y, 720, 100, "#ffffff", 50, col, 7) + G(100, y + 54, .75, lock("#22c55e" if secure else "#94a3b8", secure)) + T(150, y + 63, url, 36, INK, True)
def secure():
    b = bg("#f0fdf4") + title("Is the website secure?") + address(120, "https://www.mybank.example", OK, True) + R(100, 260, 600, 120, "#dcfce7", 16, OK, 5) + name(400, 334, "Connection is secure", size=44, col="#166534")
    save("secure-web-address", 800, 600, b + address(430, "http://www.mybank.example", BAD, False) + bad(726, 540, .9) + good(726, 250, .9))
def bogus():
    b = bg("#dbeafe") + window(30, 30, 740, 540, "Log in", "#334155") + address(100, "http://mybnak.example", BAD, False)
    b += name(400, 270, "MY BANK", size=56, col="#1e3a8a") + field(200, 300, 400, 66, "Email", 34) + field(200, 386, 400, 66, "Password", 34) + button(280, 476, 240, 66, "Log in", "#1d4ed8", 36)
    save("fake-log-in-page", 800, 600, b + warning(700, 260, 1.2))
def prize_text():
    b = bg("#e2e8f0") + big_phone(170, 20, 460, 560, "") + name(400, 110, "Unknown number", size=38)
    b += R(210, 160, 380, 250, "#e5e7eb", 28, INK, 3) + para(400, 214, ("You have WON", "a free gift card!", "Claim it now:"), 40, 52) + T(245, 385, "http://win.example", 34, "#1d4ed8", True)
    save("prize-text-message", 800, 600, b + field(210, 470, 300, 60, "Message", 30) + warning(700, 300, 1.4))
def three(fname, heads, caps, cols, arts, arrows):
    b = bg("#ffffff", 1000, 560)
    for i in range(3):
        x = 170 + i*330
        b += C(x, 200, 130, cols[i], "none", 0) + arts[i](x, 200) + name(x, 390, *heads[i], size=40) + name(x, 450 if len(heads[i]) == 1 else 500, *caps[i], size=32)
        if arrows and i < 2: b += P(f"M{x + 140} 200 H{x + 185} M{x + 168} 182 L{x + 188} 200 L{x + 168} 218", s=INK, sw=10)
    save(fname, 1000, 560, b)
def phone(x, y, inside): return R(x - 62, y - 105, 124, 210, "#111827", 20, INK, 4) + R(x - 52, y - 88, 104, 176, "#ffffff", 6, "none", 0) + inside
def smishing_steps():
    three("smishing-attack-steps", (("1. Text",), ("2. Click",), ("3. Theft",)), (("A message with", "a bad link"), ("The victim opens", "it and types details"), ("The data is used", "to steal money")), ("#bfdbfe", "#fde68a", "#fecaca"),
          (lambda x, y: phone(x, y, G(x, y, 1, mail("#fbbf24"))), lambda x, y: G(x, y - 16, 1.1, bust("#7c3aed")), lambda x, y: thief(x, y - 16, 1.1)), True)
def three_kinds():
    three("phishing-smishing-vishing", (("Phishing",), ("Vishing",), ("Smishing",)), (("by email",), ("by voice call",), ("by text message",)), ("#f9a8d4", "#7dd3fc", "#86efac"),
          (lambda x, y: phone(x, y, G(x, y, 1, mail())), lambda x, y: phone(x, y, G(x, y - 10, .8, telephone("#16a34a"))), lambda x, y: phone(x, y, "".join(R(x - 42 + (i % 2)*16, y - 60 + i*46, 68, 34, "#cbd5e1", 14, INK, 3) for i in range(3)))), False)
def caller():
    b = bg("#1e3a8a") + big_phone(200, 20, 400, 560, "") + name(400, 110, "Unknown", "caller", size=46) + C(400, 290, 100, "#fecaca", INK, 4) + thief(400, 275, 1.25)
    save("unknown-caller", 800, 600, b + C(310, 480, 50, BAD, INK, 4) + C(490, 480, 50, OK, INK, 4) + G(310, 484, .5, telephone("#ffffff")) + G(490, 484, .5, telephone("#ffffff")))
def malware():
    b = bg("#fff7ed") + name(400, 62, "Types of malware", size=52, col="#9a3412")
    for i, (t, c) in enumerate((("Virus", "Copies itself"), ("Spyware", "Steals data"), ("Trojan horse", "Pretends to be safe"), ("Key logger", "Records typing"))):
        x, y = 30 + (i % 2)*380, 100 + (i//2)*250
        art = (bug("#7e22ce"), magnifier(34), bug("#b45309"), R(-44, -26, 88, 52, "#334155", 8, INK, 3) + "".join(R(-34 + k*18, -14 + r*16, 12, 10, "#ffffff", 2, "none", 0) for r in range(2) for k in range(4)))[i]
        b += R(x, y, 360, 230, "#ffffff", 18, INK, 5) + G(x + 180, y + 74, 1.05, art) + name(x + 180, y + 168, t, size=40) + mid(x + 180, y + 208, c, 30, "#475569")
    save("types-of-malware", 800, 600, b)
def spyware():
    b = bg("#111827") + binary_wall(760, 560, 40, "#166534") + C(380, 280, 200, "#450a0a", "none", 0) + name(380, 300, "spyware", size=88, col="#4ade80") + G(380, 280, 1, magnifier(200))
    save("spyware-found-in-data", 800, 600, b)
def antivirus():
    b = bg("#e0ecf7") + window(30, 30, 740, 540, "Antivirus scan", "#1e3a8a") + T(70, 150, "Scanning files...", 40) + bar(70, 180, 660, 44, .7)
    for i, (t, ok) in enumerate((("homework.docx", True), ("photo.jpg", True), ("free-game.exe", False))):
        y = 270 + i*92
        b += R(70, y, 660, 76, "#ffffff" if ok else "#fee2e2", 12, OK if ok else BAD, 4) + T(100, y + 50, t, 38, INK, True) + (good if ok else bad)(690, y + 38, .7)
    save("antivirus-finds-a-threat", 800, 600, b + G(520, 450, .9, bug()))
def updating():
    b = bg("#60a5fa") + big_laptop(140, 80, 520, 340, "", "#1d4ed8") + "".join(C(400 + 70*cos(i*pi/4), 190 + 70*sin(i*pi/4), 14 - i, "#ffffff", "none", 0) for i in range(8))
    save("antivirus-updating", 800, 600, b + name(400, 320, "Updating...", size=52, col="#ffffff") + bar(220, 350, 360, 34, .65))
def card_theft():
    b = bg("#dbeafe") + desk(40, 440, 720) + big_screen(80, 80, 320, 270, thief(240, 230, 1.3)) + G(660, 300, 1.6, bust("#f59e0b", "#5b3a1e", "sad"))
    b += limb([(330, 340), (420, 340)], 34, "#111827") + limb([(610, 400), (560, 350)], 34, "#f59e0b") + card_(490, 330, .8) + C(420, 344, 22, SKIN, INK, 4) + C(568, 350, 22, SKIN, INK, 4)
    save("card-details-stolen", 800, 600, b)
def logged_card():
    b = bg("#0f172a") + window(40, 30, 720, 250, "Online shop", "#1d4ed8") + T(70, 140, "Card number", 36, INK, True) + field(70, 160, 660, 74, "1234 5678 9012", 40)
    b += P("M400 300 V370 M376 346 L400 372 L424 346", s="#f87171", sw=14) + R(40, 390, 720, 180, "#1f2937", 14, BAD, 6) + T(70, 450, "Key logger record:", 36, "#fca5a5", True) + code(70, 530, "1234 5678 9012", 52, "#4ade80") + thief(690, 480, .8)
    save("key-logger-copies-a-card-number", 800, 600, b)
def atm(x, y, inside): return R(x, y, 330, 540, "#64748b", 18, INK, 6) + R(x + 30, y + 30, 270, 190, "#bfdbfe", 8, INK, 5) + inside
def surfing():
    b = bg("#e2e8f0") + atm(420, 60, name(585, 180, "Enter PIN", "* * * *", size=38)) + "".join(R(495 + c*66, 330 + r*54, 52, 40, "#e5e7eb", 6, INK, 3) for r in range(4) for c in range(3))
    b += thief(120, 200, 1.5) + G(290, 270, 1.6, bust("#2563eb")) + limb([(340, 420), (500, 410)], 36, "#2563eb") + C(505, 408, 22, SKIN, INK, 4) + P("M180 185 L440 160", s=BAD, sw=7) + P("M410 143 L442 160 L414 182", s=BAD, sw=7)
    save("shoulder-surfing-at-a-cash-machine", 800, 600, b)
def skimmer():
    b = bg("#e2e8f0") + R(40, 40, 720, 520, "#64748b", 22, INK, 6) + R(300, 210, 250, 170, "#94a3b8", 20, INK, 6) + R(340, 284, 170, 22, "#0f172a", 8, INK, 3)
    b += G(230, 440, 1, turn(-14, R(-135, -70, 270, 140, "#16a34a", 24, INK, 6) + R(-85, -11, 170, 22, "#052e16", 8, INK, 3))) + limb([(20, 600), (130, 490)], 60, SKIN) + C(140, 480, 30, SKIN, INK, 5)
    b += lead(590, 140, 440, 230) + tag(580, 120, 310, ("Real card slot",), 40) + lead(590, 490, 340, 440) + tag(600, 500, 290, ("Fake cover:", "a skimmer"), 40)
    save("card-skimmer", 800, 600, b + P("M230 360 C250 310 290 300 320 296 M294 276 L322 296 L296 318", s="#f59e0b", sw=12))
for f in (phishing_rod, key_logger, wall, scrambled, bank_email, spot, envelope, pharming, secure, bogus, prize_text, smishing_steps, caller, three_kinds, malware, spyware, antivirus, updating, card_theft, logged_card, surfing, skimmer): f()
