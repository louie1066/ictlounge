"""Draws the Communicating with Email lesson's own pictures (our own artwork; names and addresses are invented).
Uses the shared drawings in unit_7_drawings.py. Run: python3 scripts/communication_email_diagrams.py"""
from unit_7_drawings import *
from audience_appreciation_diagrams import star
save = saver("communication-email")
W, GOLD, RED_D, BG = "#ffffff", "#fbbf24", "#991b1b", "#eff6ff"

def envelope(w, h, col=W, sw=5, edge=INK):   # centred on 0,0
    return R(-w/2, -h/2, w, h, col, 10, edge, sw) + P(f"M{-w/2 + 5} {-h/2 + 5} L0 {h*.12:.0f} L{w/2 - 5} {-h/2 + 5}", s=edge, sw=sw)
def clip_icon(col="#475569", sw=10):   # paperclip, about 50 x 130
    return P("M20 -30 V40 A20 20 0 0 1 -20 40 V-45 A14 14 0 0 1 8 -45 V30 A5 5 0 0 1 -4 30 V-30", s=col, sw=sw)

def software():
    def inbox(x, y, w):
        return "".join(G(x + 36, y + i*54, .5, mail()) + P(f"M{x + 74} {y - 7 + i*54} H{x + w - 20} M{x + 74} {y + 10 + i*54} H{x + w - 70}", s="#94a3b8", sw=8) for i in range(3))
    b = B(0, 0, 800, 600, BG)
    b += window(20, 40, 370, 360, "Mail program", "#1d5f8a", 34) + inbox(28, 156, 362) + button(48, 316, 180, 62, "New", "#1d5f8a", 34)
    b += window(410, 40, 370, 360, "Web browser", "#0f766e", 34) + R(424, 110, 342, 56, "#f1f5f9", 28, "#64748b", 3) + mid(595, 150, "mail.example.com", 34) + inbox(418, 210, 362)
    b += name(205, 466, "Dedicated", "software", size=44) + name(595, 466, "Web browser", "email", size=44)
    b += name(205, 566, "installed", size=34) + name(595, 566, "on a website", size=34)
    save("dedicated-and-web-email", 800, 600, b)
def attach():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "New message", "#1d5f8a", 36)
    b += button(44, 98, 150, 64, "Send", "#1d5f8a", 36) + R(490, 98, 266, 64, "#fef9c3", 8, BAD, 7) + G(522, 131, .42, clip_icon(INK, 12)) + T(550, 142, "Attach file", 36, INK, True)
    for i, (k, v) in enumerate((("To", "sam@example.com"), ("CC", ""), ("Subject", "Trip photos"))):
        y = 186 + i*74; b += T(44, y + 41, k, 36, "#475569", True) + field(200, y, 556, 60, v, 36)
    b += T(44, 454, "Attached", 34, "#475569", True) + R(220, 408, 370, 130, "#f8fafc", 10, "#64748b", 4) + G(274, 472, .95, file(0, 0, col="#b91c1c")) + T(318, 462, "Photos.pdf", 36, INK, True) + T(318, 508, "87 KB", 34)
    b += ar(712, 376, 606, 446, BAD, 14, 34)
    save("attaching-a-file", 800, 600, b)
def address_book():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "Address book", "#1d5f8a", 38)
    rows = [("Name", "Email address"), ("Aisha Khan", "aisha@example.com"), ("Ben Cole", "ben@example.com"), ("Lisa Wong", "lisa@example.com"), ("Omar Ali", "omar@example.com"), ("Priya Shah", "priya@example.com")]
    b += table(40, 96, (290, 430), rows, 58, 34)
    b += R(40, 462, 720, 100, "#dcfce7", 14, OK, 5) + "".join(G(x, 498, .42, person(c)) for x, c in ((84, "#dc2626"), (136, "#1d4ed8"), (188, "#7c3aed")))
    b += T(240, 505, "Group: Project team", 36, INK, True) + T(240, 547, "Ben, Lisa and Omar", 34)
    save("address-book", 800, 600, b)
def cc_bcc():
    b = B(0, 0, 800, 600, "#f0f9ff")
    b += turn(-9, G(340, 170, .94, envelope(430, 260, W, 8) + R(-80, 24, 160, 90, W, 10, "none", 0) + mid(0, 102, "CC", 90, INK, True)), 340, 170)
    dash = R(-215, -130, 430, 260, "#e2e8f0", 10, "#475569", 8) + P("M-210 -125 L0 31 L210 -125", s="#475569", sw=8)
    b += turn(-5, G(465, 440, .94, dash.replace('stroke-width="8"', 'stroke-width="8" stroke-dasharray="26 18"') + R(-110, 26, 220, 90, "#e2e8f0", 10, "none", 0) + mid(0, 102, "BCC", 90, "#475569", True)), 465, 440)
    save("cc-and-bcc-envelopes", 800, 600, b)
def compare():
    b = B(0, 0, 1000, 1000, W)
    def column(x, title, col, pale, copy, rows):
        s = R(x, 20, 475, 840, pale, 18, col, 5) + B(x + 3, 23, 469, 76, col, 15) + mid(x + 237, 75, title, 40, W, True)
        s += R(x + 20, 120, 435, 178, W, 10, "#64748b", 3) + T(x + 36, 164, "Alex sends an email", 34, INK, True)
        s += T(x + 36, 220, "To: Lisa", 36) + T(x + 36, 272, f"{copy}: Ben, Mei", 36)
        s += mid(x + 237, 350, "What each one sees", 36, INK, True)
        for i, (who, c, lines) in enumerate(rows):
            y = 372 + i*160
            s += R(x + 20, y, 435, 146, W, 10, "#64748b", 3) + G(x + 80, y + 46, .5, person(c)) + mid(x + 80, y + 137, who, 30, INK, True)
            s += "".join(T(x + 148, y + 57 + j*48, t, 34, fc, bold) for j, (t, fc, bold) in enumerate(lines))
        return s
    seen = [("To: Lisa", INK, False), ("CC: Ben, Mei", INK, False)]
    b += column(15, "CC (Carbon Copy)", "#1d4ed8", BG, "CC", [("Lisa", "#dc2626", seen), ("Ben", "#0f766e", seen), ("Mei", "#7c3aed", seen)])
    b += column(510, "BCC (Blind CC)", "#b45309", "#fff7ed", "BCC", [("Lisa", "#dc2626", [("To: Lisa", INK, False), ("Ben, Mei hidden", RED_D, True)]),
        ("Ben", "#0f766e", [("To: Lisa", INK, False), ("Mei hidden", RED_D, True)]), ("Mei", "#7c3aed", [("To: Lisa", INK, False), ("Ben hidden", RED_D, True)])])
    b += R(15, 878, 970, 108, "#fef9c3", 14, "#a16207", 4) + mid(500, 922, "Everyone can see the To and CC addresses.", 36, INK, True) + mid(500, 968, "BCC addresses are hidden from the others.", 36, INK, True)
    save("cc-and-bcc-compared", 1000, 1000, b)
def forward():
    b = B(0, 0, 800, 600, "#f0f9ff") + G(340, 265, 1, envelope(580, 390, "#fde047", 14) + P("M-70 -140 H70 M-45 -105 H45", s=INK, sw=14))
    b += C(595, 420, 150, "#ccfbf1", INK, 14) + P("M500 480 C505 420 545 385 610 385 V335 L710 420 L610 505 V455 C570 452 535 458 500 480 Z", "#4ade80", INK, 11)
    save("forwarding-an-email", 800, 600, b)
def add_file():
    sheet_ = R(-105, -135, 210, 270, "#15803d", 16, INK, 6) + R(-78, -70, 156, 180, W, 4, INK, 4) + P("M-78 -25 H78 M-78 20 H78 M-78 65 H78 M-26 -70 V110 M26 -70 V110", s="#15803d", sw=5) + P("M-70 -102 H40", s=W, sw=16)
    env = R(-145, -110, 290, 220, "#f59e0b", 16, INK, 6) + P("M-130 -88 L0 22 L130 -88", s=W, sw=20)
    b = B(0, 0, 800, 600, W) + G(160, 370, 1.05, sheet_) + G(605, 380, 1.15, env) + G(472, 280, 1.45, clip_icon("#64748b", 11))
    b += P("M180 190 Q330 40 505 160", s="#0369a1", sw=14).replace('stroke-linejoin', 'stroke-dasharray="34 26" stroke-linejoin') + P("M548 190 L478 172 L518 122 Z", "#0369a1", "none", 0)
    b += name(160, 562, "File", size=44) + name(605, 562, "Email", size=44)
    save("adding-a-file-to-an-email", 800, 600, b)
def bullying():
    b = B(0, 0, 800, 600, "#f0fdfa") + C(400, 330, 340, "#ccfbf1", "none", 0)
    b += G(240, 330, 1.9, bust("#f472b6", "#3f2a1d", "sad"))
    b += limb([(118, 520), (92, 420), (180, 296)], 40, "#f472b6") + C(188, 286, 30, SKIN, INK, 4)
    b += bubble(20, 30, 250, 100, (232, 195), ("#%&amp;@!",), 46)
    b += bubble(310, 30, 300, 100, (350, 225), ("Go away!",), 46)
    b += bubble(430, 180, 350, 130, (374, 320), ("You are", "useless"), 44)
    b += big_laptop(488, 372, 236, 150, G(606, 447, 1, envelope(150, 100, "#fbbf24", 5) + C(0, -8, 30, W, INK, 3) + mid(0, 5, "@", 40, "#1d4ed8", True)))
    save("upset-by-a-bullying-email", 800, 600, b)
def stamp():
    def arc(text, r, mid_deg, step, inward):
        out = ""
        for i, ch in enumerate(text):
            a = mid_deg + (i - (len(text) - 1)/2)*step*(-1 if inward else 1)
            x, y = 400 + r*sin(a*pi/180), 300 - r*cos(a*pi/180)
            out += f'<g transform="translate({x:.1f} {y:.1f}) rotate({a - (180 if inward else 0):.1f})">{mid(0, 14, ch, 38, "#8f1d1d", True)}</g>'
        return out
    b = B(0, 0, 800, 600, W) + C(400, 300, 280, "none", "#8f1d1d", 14) + C(400, 300, 195, "none", "#8f1d1d", 8)
    b += arc("ALL RIGHTS RESERVED", 236, 0, 6.5, False) + arc("ALL RIGHTS RESERVED", 236, 180, 6.5, True)
    b += "".join(G(x, y, .36, star(70, "#8f1d1d", False)) for x, y in ((330, 180), (400, 165), (470, 180), (330, 425), (400, 440), (470, 425)))
    b += turn(-14, R(62, 238, 676, 124, W, 12, "#8f1d1d", 12) + mid(400, 335, "COPYRIGHT", 96, "#8f1d1d", True), 400, 300)
    save("copyright-stamp", 800, 600, b)
def do_dont():
    b = B(0, 0, 800, 600, W) + C(210, 260, 165, "none", OK, 30) + P("M135 265 L190 325 L295 185", s=OK, sw=46) + C(590, 260, 165, "none", BAD, 30) + P("M525 195 L655 325 M655 195 L525 325", s=BAD, sw=46)
    save("do-and-do-not", 800, 600, b + name(210, 530, "Do", size=72, col="#166534") + name(590, 530, "Don’t", size=72, col=RED_D))
def subject():
    b = B(0, 0, 800, 600, "#e2e8f0") + R(30, 50, 740, 500, W, 18, INK, 5) + "".join(C(70 + i*44, 96, 15, c, INK, 2) for i, c in enumerate(("#ef4444", "#fbbf24", "#22c55e")))
    b += button(560, 68, 180, 58, "Send", "#1d5f8a", 34) + P("M30 144 H770", s=INK, sw=4)
    b += T(60, 204, "To:", 40, "#475569") + T(150, 204, "team@example.com", 40) + P("M60 232 H740", s="#94a3b8", sw=3) + T(60, 292, "CC:", 40, "#475569") + P("M60 320 H740", s="#94a3b8", sw=3)
    b += R(46, 346, 708, 140, "#fef9c3", 12, "#a16207", 4) + T(66, 394, "Subject:", 40, "#475569") + T(66, 458, "Trip forms due on Friday", 50, INK, True)
    save("clear-subject-line", 800, 600, b + pointer(684, 466, 1.8))
def netiquette():
    def face_(): return G(0, -8, .6, bust("#0f766e", mood="happy"))
    caps = mid(0, 18, "HEY!", 56, "#1d4ed8", True) + P("M-70 34 L70 -34", s=BAD, sw=11)
    def text_(t, c="#1d4ed8", s=54): return mid(0, 18, t, s, c, True)
    tiles = (("No ALL", "CAPITALS", caps), ("Right", "greeting", text_("Dear…")), ("Right", "sign-off", text_("Bye…")),
             ("Be", "polite", face_()), ("Small", "files", G(0, 0, 1.2, file(0, 0)) + G(30, 6, .5, clip_icon(INK, 12))), ("Clear", "subject", R(-80, -30, 160, 60, "#fef9c3", 8, INK, 4) + P("M-60 -6 H60 M-60 14 H20", s=INK, sw=8)),
             ("Keep it", "short", R(-45, -55, 90, 110, W, 6, INK, 4) + text_lines(-28, -24, 56, 3, 26, "#64748b", 8)), ("No big", "images", R(-70, -50, 140, 100, "#bae6fd", 6, INK, 4) + C(30, -20, 14, GOLD, INK, 3) + P("M-68 46 L-20 -10 L12 28 L30 10 L68 46 Z", "#22c55e", INK, 3) + P("M-70 50 L70 -50", s=BAD, sw=13)),
             ("No hate", "or viruses", G(0, 0, .95, bug()) + C(0, 0, 62, "none", BAD, 11) + P("M-44 -44 L44 44", s=BAD, sw=11)))
    b = B(0, 0, 800, 990, BG) + mid(400, 68, "Email netiquette", 56, "#1e3a8a", True)
    for i, (l1, l2, art) in enumerate(tiles):
        x, y = 12 + (i % 3)*262, 96 + (i//3)*296
        b += R(x, y, 252, 284, W, 16, "#1d5f8a", 4) + G(x + 126, y + 84, 1, art) + name(x + 126, y + 212, l1, l2, size=44)
    save("netiquette-rules", 800, 990, b)
def spam():
    b = B(0, 0, 800, 600, "#bae6fd")
    b += "".join(turn(a, G(x, y, 1, envelope(190, 130)), x, y) for x, y, a in ((270, 235, -24), (420, 195, 6), (550, 245, 24)))
    b += P("M190 270 H330 L365 305 H610 V550 H190 Z", "#d97706", INK, 6) + P("M170 340 H630 L600 560 H200 Z", "#fbbf24", INK, 6)
    b += turn(-6, R(285, 390, 230, 108, W, 12, BAD, 9) + mid(400, 468, "SPAM", 70, BAD, True), 400, 444)
    b += turn(-8, R(30, 40, 300, 100, "#dc2626", 12, INK, 5) + mid(180, 108, "WINNER!!", 52, W, True), 180, 90)
    b += C(665, 140, 120, "#be123c", INK, 5) + name(665, 128, "BEST", "OFFER!", size=46, col=W)
    b += bubble(12, 210, 160, 110, (195, 385), ("Free!",), 46) + G(712, 420, 1.15, bug())
    save("spam-folder-overflowing", 800, 600, b)
def inbox_full():
    b = B(0, 0, 800, 600, "#e2e8f0") + R(40, 30, 720, 540, W, 18, INK, 5)
    for i, t in enumerate(("Inbox", "Drafts", "Sent", "Spam (372)", "Bin")):
        y = 52 + i*102
        if i == 3: b += B(46, y, 708, 100, "#93c5fd")
        b += G(130, y + 50, .8, mail("#fbbf24" if i == 3 else W)) + T(215, y + 70, t, 58, INK, i == 3)
    hand_ = P("M-14 6 Q-14 -10 0 -10 Q14 -10 14 6 V52 Q22 42 34 50 Q48 46 56 58 Q72 56 72 74 V104 Q68 140 50 154 H8 Q-10 130 -40 96 Q-46 78 -28 78 L-14 92 Z", W, INK, 6) + P("M34 56 V88 M56 62 V90", s=INK, sw=5)
    save("inbox-full-of-spam", 800, 600, b + G(590, 418, 1, hand_))
def spam_filter():
    b = B(0, 0, 800, 600, "#dbeafe")
    junk = lambda x, y, a: turn(a, G(x, y, 1, envelope(105, 72)), x, y) + bad(x + 46, y - 30, .6)
    b += turn(-10, G(330, 66, 1, envelope(120, 80)), 330, 66) + turn(12, G(465, 92, 1, envelope(120, 80)), 465, 92) + name(160, 90, "Email", size=46)
    b += junk(312, 198, -16) + junk(452, 190, 14)
    b += P("M205 225 H595 C580 300 500 345 400 345 C300 345 220 300 205 225 Z", "#cbd5e1", INK, 7) + P("M595 240 H740", s=INK, sw=22) + P("M599 240 H736", s="#f59e0b", sw=12)
    b += "".join(C(290 + i*44, 248 + (i % 2)*20, 8, "#475569", "none", 0) for i in range(6)) + name(400, 320, "Spam filter", size=40)
    b += ar(400, 356, 400, 406, OK, 14, 28) + G(400, 448, 1, envelope(105, 72)) + good(466, 424, .7)
    b += P("M295 470 H370 L390 490 H505 V580 H295 Z", "#fbbf24", INK, 6) + mid(400, 556, "Inbox", 46, INK, True)
    b += ar(218, 290, 140, 410, BAD, 14, 28) + P("M45 430 H125 L145 450 H235 V580 H45 Z", "#fca5a5", INK, 6) + mid(140, 532, "Spam", 46, INK, True)
    save("spam-filter", 800, 600, b)

if __name__ == "__main__":
    for f in (software, attach, address_book, cc_bcc, compare, forward, add_file, bullying, stamp, do_dont, subject, netiquette, spam, inbox_full, spam_filter): f()
