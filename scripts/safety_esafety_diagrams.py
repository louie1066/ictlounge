"""Draws the eSafety and Personal Data lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_7_drawings.py. Run: python3 scripts/safety_esafety_diagrams.py"""
from unit_7_drawings import *
save = saver("safety-esafety")
def thief(x, y, s=1): return G(x, y, s, bust("#111827", "#111827") + R(-48, -16, 96, 32, "#111827", 15, INK, 2) + C(-15, 0, 8, "#ffffff", "none", 0) + C(15, 0, 8, "#ffffff", "none", 0))
def smart():
    b = B(0, 0, 800, 600, "#eff6ff") + name(400, 66, "Be SMART online", size=52, col="#1e3a8a")
    rows = (("S", "Safe", "keep details private", "#1d4ed8"), ("M", "Meeting", "can be dangerous", "#7c3aed"), ("A", "Accepting", "files is risky", "#be185d"), ("R", "Reliable?", "check the facts", "#b45309"), ("T", "Tell", "an adult you trust", "#047857"))
    for i, (l, a, t, c) in enumerate(rows):
        y = 100 + i*96
        b += R(40, y, 720, 82, "#ffffff", 16, c, 6) + C(92, y + 41, 32, c, "none", 0) + mid(92, y + 55, l, 42, "#ffffff", True) + T(144, y + 54, a, 38, c, True) + T(356, y + 54, t, 36, INK)
    save("be-smart-online", 800, 600, b)
def hurtful():
    b = B(0, 0, 800, 600, "#1f2937") + big_phone(180, 20, 440, 560, "")
    for x, y, w, ls, c in ((210, 80, 290, ("Nobody likes you.",), "#e5e7eb"), (210, 180, 290, ("You are a loser!",), "#e5e7eb"), (330, 300, 260, ("Please stop.",), "#93c5fd"), (210, 420, 290, ("Are you crying?",), "#e5e7eb")):
        b += R(x, y, w, 76, c, 26, INK, 3) + mid(x + w/2, y + 50, ls[0], 32)
    save("hurtful-messages", 800, 600, b + name(90, 200, "Sender", "unknown", size=34, col="#ffffff") + mid(90, 340, "?", 120, "#fde047", True))
def anonymous():
    b = B(0, 0, 800, 600, "#0f172a") + G(400, 250, 2.3, P("M-78 118 C-78 62 -60 30 -52 0 C-52 -80 52 -80 52 0 C60 30 78 62 78 118 Z", "#334155", INK, 3) + E(0, 0, 36, 44, "#020617") + mid(0, 22, "?", 62, "#38bdf8", True))
    save("anonymous-user", 800, 600, b + P("M210 560 L250 430 H550 L590 560 Z", "#475569", INK, 6) + C(400, 496, 20, "#94a3b8", INK, 3))
def personal():
    b = B(0, 0, 800, 600, "#fef9c3") + G(170, 340, 2, bust("#16a34a")) + P("M250 382 L360 300 V470 Z", "#dc2626", INK, 6) + R(218, 366, 40, 36, "#f8fafc", 8, INK, 5)
    for i, (t, c) in enumerate((("Full name", "#b91c1c"), ("School", "#15803d"), ("Address", "#7c3aed"), ("Phone number", "#1d4ed8"), ("Photo", "#c2410c"))):
        b += R(410, 60 + i*100, 350, 76, "#ffffff", 14, c, 6) + mid(585, 111 + i*100, t, 40, c, True)
    save("do-not-share-personal-details", 800, 600, b + G(330, 100, 1.4, P("M-40 -40 L40 40 M40 -40 L-40 40", s=BAD, sw=16)))
def bank():
    b = B(0, 0, 800, 600, "#dbeafe") + desk(60, 440, 680) + big_screen(100, 90, 300, 260, thief(250, 230, 1.25)) + G(660, 290, 1.7, bust("#0f766e", "#5b3a1e", "sad"))
    b += limb([(360, 330), (440, 350)], 32, "#111827") + limb([(610, 400), (540, 360)], 32, "#0f766e")
    b += R(420, 310, 140, 90, "#dc2626", 10, INK, 4) + B(420, 330, 140, 18, "#1f2937") + mid(490, 382, "CARD", 30, "#ffffff", True) + C(440, 352, 20, SKIN, INK, 4) + C(544, 358, 20, SKIN, INK, 4)
    save("stolen-bank-card", 800, 600, b)
def post():
    b = B(0, 0, 800, 600, "#e0ecf7") + R(50, 40, 500, 330, "#ffffff", 18, INK, 5) + G(120, 130, .6, bust("#7c3aed")) + T(190, 130, "Alex", 40, INK, True) + T(190, 172, "Public post", 30, "#64748b")
    b += para(300, 250, ("Off on holiday for", "two weeks! Our house", "will be empty."), 40, 50) + thief(670, 420, 1.45) + bubble(520, 90, 250, 120, (650, 330), ("Thank you", "for telling me!"), 30)
    save("holiday-post", 800, 600, b)
def email():
    b = B(0, 0, 800, 600, "#f1f5f9") + window(40, 40, 720, 520, "New email") + T(70, 160, "From: a stranger", 38, INK, True) + T(70, 214, "Subject: You have won a prize!", 36)
    b += P("M70 244 H730", s="#cbd5e1", sw=4) + text_lines(70, 290, 520, 3, 44) + R(70, 420, 420, 100, "#fee2e2", 14, BAD, 5) + T(100, 482, "prize.exe", 40, INK, True) + warning(650, 440, 1.4)
    save("email-from-a-stranger", 800, 600, b)
def block():
    b = B(0, 0, 800, 600, "#eff6ff") + R(130, 40, 540, 520, "#ffffff", 20, INK, 5) + G(250, 170, .9, bust("#475569", "#111827")) + T(350, 160, "player_x99", 42, INK, True) + T(350, 206, "Unknown person", 30, "#64748b")
    for i, (t, c) in enumerate((("Unfriend", "#475569"), ("Block", "#b91c1c"), ("Report", "#b45309"))):
        b += button(180, 290 + i*86, 440, 70, t, c, 40)
    save("block-and-report", 800, 600, b + G(590, 420, 1.6, pointer(0, 0) if pointer.__code__.co_argcount >= 2 else pointer()))
def who():
    b = B(0, 0, 1000, 500, "#f8fafc") + desk(40, 360, 340, 470) + desk(620, 360, 340, 470) + G(130, 230, 1.2, bust("#f59e0b")) + G(300, 320, 1.1, laptop()) + G(700, 320, 1.1, laptop())
    b += G(870, 230, 1.2, P("M-78 118 C-78 62 -40 54 0 54 C40 54 78 62 78 118 Z", "#111827", INK, 3) + C(0, 0, 44, "#111827") + mid(0, 22, "?", 62, "#ffffff", True)) + waves(390, 200, 0, 4, 1.4) + waves(610, 200, 180, 4, 1.4)
    save("who-are-you-talking-to", 1000, 500, b + name(500, 70, "Who is really there?", size=46, col="#1e3a8a"))
def game():
    b = B(0, 0, 800, 600, "#7dd3fc") + B(0, 420, 800, 180, "#4ade80") + P("M0 420 L170 260 L320 420 L520 230 L800 420", "#86efac", INK, 4)
    b += "".join(G(x, 420, 1, R(-30, -70, 60, 70, c, 14, INK, 5) + C(0, -100, 32, SKIN, INK, 5)) for x, c in ((560, "#dc2626"), (690, "#7c3aed")))
    b += R(20, 20, 250, 70, "#111827", 12, INK, 3) + T(40, 66, "Score: 2450", 34, "#fde047", True) + R(30, 330, 450, 240, "#111827", 14, "#e5e7eb", 4) + T(50, 376, "Game chat", 34, "#fde047", True)
    for i, (n, t) in enumerate((("BlueFox:", "Good game!"), ("StarCat:", "Where do you live?"), ("You:", "I don't share that."))):
        b += T(50, 428 + i*52, n, 30, "#93c5fd", True) + T(200, 428 + i*52, t, 30, "#ffffff")
    save("online-game-chat", 800, 600, b)
def nicknames():
    b = B(0, 0, 800, 600, "#1e293b") + name(400, 80, "Choose a game name", size=48, col="#ffffff")
    b += R(60, 130, 680, 120, "#fee2e2", 16, BAD, 6) + T(100, 205, "Sam_Lee_2012", 44, INK, True) + bad(670, 190) + mid(400, 306, "Real name and birth year", 32, "#fca5a5")
    b += R(60, 350, 680, 120, "#dcfce7", 16, OK, 6) + T(100, 425, "PurpleComet", 44, INK, True) + good(670, 410) + mid(400, 526, "A made-up nickname", 32, "#86efac")
    save("game-nickname", 800, 600, b)
for f in (smart, hurtful, anonymous, personal, bank, post, email, block, who, game, nicknames): f()
