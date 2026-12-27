"""Draws the pictures of the IGCSE ICT Unit 10 lesson "Effective use of the internet" (our own artwork, no logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/communication_internet_diagrams.py"""
from unit_4_drawings import *

save = saver("communication-internet")
W = "#ffffff"
STEEL, DEEP, PANEL = "#4f7ba3", "#2f5676", "#eaf1f8"
RED, DRED, PINK = "#c00000", "#991b1b", "#fdecec"
GRN, DGRN, MINT = "#4d8b2f", "#2f5a1c", "#e6f2dc"
PUR, GOLD, GREY, PALE, LINK = "#6d4fa0", "#a16207", "#64748b", "#dbe7f3", "#0b5cad"
MONO = "Consolas, Menlo, 'Courier New', monospace"

# ---------- Parts ----------
def panel(w, h, title="", size=44, fill=PANEL):
    return R(8, 8, w - 16, h - 16, fill, 26, STEEL, 4) + (T(32, 30 + size, title, size, DEEP, True) if title else "")
def card(x, y, w, h, s=STEEL, fill=W, sw=3, r=14): return R(x, y, w, h, fill, r, s, sw)
def dashed(x, y, w, h, s=STEEL, fill=W):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{s}" stroke-width="4" stroke-dasharray="16 11"/>'
def lines_(x, y, texts, size=34, col=INK, bold=False, gap=None, anchor="start"):
    return "".join(T(x, y + i*(gap or round(size*1.22)), t, size, col, bold, anchor) for i, t in enumerate(texts))
def cen(x, y, texts, size=34, col=INK, bold=False, gap=None): return lines_(x, y, texts, size, col, bold, gap, "middle")
def arrow(x1, y1, x2, y2, col=STEEL, t=16, head=26, double=False):   # flat block arrow from x1, y1 to x2, y2
    a = degrees(atan2(y2 - y1, x2 - x1)); n = ((x2 - x1)**2 + (y2 - y1)**2)**.5; h, k = t/2, t*1.15
    if double: d = f"M0 0 L{head} {-k} V{-h} H{n - head} V{-k} L{n} 0 L{n - head} {k} V{h} H{head} V{k} Z"
    else: d = f"M0 {-h} H{n - head} V{-k} L{n} 0 L{n - head} {k} V{h} H0 Z"
    return f'<g transform="translate({x1} {y1}) rotate({a:.1f})">{P(d, col, "none", 0)}</g>'
def who(x, y, col=STEEL, s=1, ring=True):   # a person in a circle, radius 40
    art = C(0, -12, 13, col, "none", 0) + P("M-25 26 C-25 -2 25 -2 25 26 Z", col, "none", 0)
    return G(x, y, s, (C(0, 0, 40, W, col, 4) if ring else "") + art)
def tick(x, y, r=26, col=GRN): return C(x, y, r, col, "none", 0) + P(f"M{x - r*.5} {y} L{x - r*.12} {y + r*.4} L{x + r*.52} {y - r*.36}", s=W, sw=r*.24)
def cross(x, y, r=26, col=RED): return C(x, y, r, col, "none", 0) + P(f"M{x - r*.4} {y - r*.4} L{x + r*.4} {y + r*.4} M{x + r*.4} {y - r*.4} L{x - r*.4} {y + r*.4}", s=W, sw=r*.24)
def padlock(x, y, s=1, col=GRN, closed=True, hole=W):
    arc = "M-13 0 V-12 A13 13 0 0 1 13 -12 V0" if closed else "M-13 0 V-22 A13 13 0 0 1 13 -22 V-15"
    return G(x, y, s, P(arc, s=col, sw=7) + R(-21, -2, 42, 34, col, 6, "none", 0) + C(0, 12, 5, hole, "none", 0) + P("M0 12 V22", s=hole, sw=4))
def stack(x, y, s=1, col=STEEL):   # a server drawn as three units
    return G(x, y, s, "".join(R(-62, -62 + i*44, 124, 36, W, 7, col, 5) + C(-40, -44 + i*44, 7, GRN, "none", 0) + P(f"M-18 {-44 + i*44} H40", s="#b6c4d4", sw=8) for i in range(3)))
def doc(x, y, s=1, col=STEEL):   # a small web page
    return G(x, y, s, R(-36, -44, 72, 88, W, 6, col, 4) + B(-34, -42, 68, 18, col) + B(-26, -14, 52, 22, PALE) + P("M-26 20 H26 M-26 32 H12", s="#9fb0c4", sw=6))
def laptop_(x, y, s=1, face=""):
    return G(x, y, s, R(-70, -52, 140, 92, W, 8, "#374151", 9) + face + P("M-92 50 H92", s="#9ca3af", sw=13))
def hand(x, y, s=1):   # pointing-hand pointer; x, y = finger tip
    return G(x, y, s, P("M-7 6 C-7 -3 7 -3 7 6 V30 C9 24 19 25 19 33 C21 28 31 29 31 37 C33 33 42 34 42 42 V58 C42 74 34 80 32 90 H4 C0 78 -20 62 -22 54 C-23 46 -14 44 -7 53 Z", W, INK, 4))
def loupe(x, y, r=22, col=INK, sw=7): return C(x, y, r, "none", col, sw) + P(f"M{x + r*.72} {y + r*.72} L{x + r*1.75} {y + r*1.75}", s=col, sw=sw*1.25)
def picture(x, y, s=1): return G(x, y, s, B(-40, -40, 80, 80, PALE, 6) + C(16, -16, 11, "#fbbf24", "none", 0) + P("M-32 28 L-8 -6 L18 28 Z", GRN, "none", 0))
def nav(x, y): return P(f"M{x + 26} {y} H{x} m12 -11 l-12 11 l12 11 M{x + 40} {y} H{x + 66} m-12 -11 l12 11 l-12 11", s=GREY, sw=6)
def underlined(x, y, text, size=34, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{LINK}" text-anchor="{anchor}" text-decoration="underline">{text}</text>'
def mono(x, y, text, size=30, col=W, bold=False):   # text is plain; every letter has the same width
    t = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{col}"{' font-weight="bold"' if bold else ''} textLength="{len(text)*size*.56:.0f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{t}</text>'

# ---------- Pictures ----------
def browser_server():
    b = panel(800, 700, fill="#f4f8fc") + card(30, 30, 740, 230, fill=PANEL)
    face = B(-60, -42, 120, 16, PALE) + B(-58, -16, 58, 9, STEEL) + P("M-58 4 H6 M-58 20 H-6", s="#9fb0c4", sw=7) + picture(38, 12, .5)
    b += laptop_(190, 140, 1.5, face)
    b += T(380, 106, "Web browser", 56, DEEP, True) + T(380, 160, "On your device", 38) + T(380, 216, "3. Renders the page", 38, RED, True)
    b += arrow(90, 272, 90, 428, RED, 30, 46) + lines_(150, 314, ("1. Request",), 40, RED, True) + lines_(150, 362, ("asks for the", "page (URL)"), 36)
    b += arrow(450, 428, 450, 272, STEEL, 30, 46) + T(510, 314, "2. Response", 40, DEEP, True) + lines_(510, 362, ("page code and", "files sent back"), 36)
    b += card(30, 440, 740, 230, fill=PANEL) + stack(150, 555, 1.35)
    b += T(280, 525, "Web server", 56, DEEP, True) + lines_(280, 580, ("A computer that stores", "the website’s pages and files"), 36)
    save("browser-and-web-server", 800, 700, b)
def html_page():
    b = B(0, 0, 1000, 720, "#f4f8fc") + T(300, 52, "HTML code", 40, RED, True, "middle") + T(800, 52, "Rendered web page", 36, RED, True, "middle")
    b += R(14, 76, 570, 626, "#242a33", 14, INK, 3)
    orange, white = "#fdba74", W
    code_ = (("<html>", orange), ("<head>", orange), ("<title>A Simple Web Page</title>", orange), ("</head>", orange), ("<body>", orange),
             ("<h1>My first page</h1>", orange), ("This is my first page :)", white), ("<br>", orange), ('<a href=', orange),
             ('"http://example.com/cv.pdf">', orange), ("Click here to see my CV.", white), ("</a>", orange), ("</body>", orange), ("</html>", orange))
    b += "".join(mono(34 if i != 9 else 68, 122 + i*43, t, 30, c) for i, (t, c) in enumerate(code_))
    b += arrow(594, 330, 642, 330, RED, 18, 24)
    b += card(652, 76, 334, 626, GREY) + B(654, 78, 330, 62, "#e5e7eb", 10) + T(670, 119, "A Simple Web Page", 30, INK, True)
    serif = 'font-family="Times New Roman, Liberation Serif, serif"'
    b += f'<g {serif}>' + T(670, 208, "My first page", 50, INK, True) + T(670, 266, "This is my first page :)", 32) + underlined(670, 318, "Click here to see my CV.", 30) + "</g>"
    b += P("M670 420 H968", s="#cbd5e1", sw=3)
    b += lines_(670, 474, ("&lt;h1&gt; becomes a", "large heading."), 32, DRED) + lines_(670, 578, ("&lt;a href&gt; becomes a", "clickable hyperlink."), 32, DRED)
    save("html-code-and-web-page", 1000, 720, b)
def browser_search():
    def icon(x, y, col, art): return G(x, y, 1, R(-62, -62, 124, 124, col, 26, "none", 0) + art)
    compass = C(0, 0, 42, "none", W, 8) + P("M22 -22 L7 7 L-22 22 L-7 -7 Z", W, "none", 0)
    orbit = C(0, 0, 26, W, "none", 0) + f'<ellipse cx="0" cy="0" rx="50" ry="18" fill="none" stroke="#fde68a" stroke-width="7" transform="rotate(-25)"/>'
    frame = R(-42, -34, 84, 68, "none", 8, W, 8) + P("M-42 -14 H42", s=W, sw=8) + C(-27, -24, 4, W, "none", 0)
    b = B(0, 0, 800, 700, W) + card(14, 14, 772, 362, fill=PANEL) + T(400, 76, "Web browsers", 50, DEEP, True, "middle")
    b += icon(200, 180, STEEL, compass) + icon(400, 180, PUR, orbit) + icon(600, 180, "#0f766e", frame)
    b += cen(400, 300, ("Software on your device", "e.g. Google Chrome"), 38, gap=50)
    b += card(14, 394, 772, 292, GRN, MINT) + T(400, 456, "Search engines", 50, DGRN, True, "middle") + loupe(130, 556, 52, DEEP, 16)
    b += lines_(280, 530, ("A website that finds pages", "from your key words"), 36) + T(280, 640, "e.g. Google, Yahoo, Bing", 36, DGRN, True)
    save("browsers-and-search-engines", 800, 700, b)
def protocol():
    b = panel(800, 700, "Protocol: a set of rules")
    screen = P("M-48 -28 H40 M-48 -8 H12 M-48 12 H40", s=STEEL, sw=9)
    for x, t in ((165, "Computer A"), (635, "Computer B")):
        b += card(x - 130, 100, 260, 200) + laptop_(x, 175, 1, screen) + T(x, 278, t, 36, INK, True, "middle")
    b += arrow(308, 190, 492, 190, STEEL, 62, 50, True) + T(400, 203, "Data", 38, W, True, "middle")
    b += arrow(165, 364, 165, 310, RED, 22, 28) + arrow(635, 364, 635, 310, RED, 22, 28)
    b += card(30, 374, 740, 296, RED, W, 5) + T(60, 432, "The rules cover:", 40, RED, True)
    for i, t in enumerate(("how data is formatted", "how data is sent", "how data is received and checked")):
        y = 492 + i*52; b += P(f"M62 {y - 14} l10 11 l20 -26", s=RED, sw=7) + T(112, y, t, 36)
    b += T(60, 648, "Both computers follow the same rules", 36, DEEP, True)
    save("protocol-set-of-rules", 800, 700, b)
def secure():
    b = panel(800, 700)
    for top, proto, col, closed, word, note_ in ((30, "https://", GRN, True, "Secure", "Data is encrypted"), (364, "http://", RED, False, "Not secure", "Data is not encrypted")):
        b += card(30, top, 740, 210, "#b6c4d4") + B(32, top + 2, 736, 56, "#dde3ea", 12) + R(52, top + 16, 220, 42, W, 8, "none", 0) + P(f"M72 {top + 38} H200", s=GREY, sw=7)
        b += nav(56, top + 126) + R(150, top + 82, 596, 90, "#f8fafc", 45, col, 6) + padlock(206, top + 122, 1.15, col, closed)
        dark = DGRN if closed else RED
        b += f'<text x="248" y="{top + 141}" font-size="42" fill="{INK}"><tspan font-weight="bold" fill="{dark}">{proto}</tspan>www.example.com</text>'
        b += R(30, top + 228, 262, 72, dark, 14, "none", 0) + T(161, top + 277, word, 40, W, True, "middle") + T(316, top + 277, note_, 38)
    save("secure-and-not-secure-websites", 800, 700, b)
def ftp_url():
    b = B(0, 0, 800, 700, "#f4f8fc") + card(10, 10, 780, 350, fill=PANEL, sw=4) + T(36, 72, "FTP: moves files", 44, DEEP, True)
    folder_ = P("M-36 -22 h24 l10 10 h38 v36 h-72 Z", "#fbbf24", "#92400e", 3)
    b += card(30, 98, 240, 244) + laptop_(150, 182, 1.15, folder_) + cen(150, 318, ("Your computer",), 30, INK, True)
    b += card(530, 98, 240, 244) + stack(650, 188, 1) + cen(650, 318, ("Web server",), 34, INK, True)
    b += arrow(282, 160, 518, 160, RED, 58, 44) + T(390, 172, "Upload", 34, W, True, "middle")
    b += arrow(518, 260, 282, 260, STEEL, 58, 44) + T(410, 272, "Download", 34, W, True, "middle")
    b += card(10, 378, 780, 312, fill=PANEL, sw=4) + T(36, 440, "URL: a web address", 44, DEEP, True)
    b += R(56, 466, 688, 96, W, 48, STEEL, 5) + R(78, 478, 210, 72, PINK, 18, "none", 0) + R(298, 478, 424, 72, PALE, 18, "none", 0)
    b += T(183, 528, "https://", 42, RED, False, "middle") + T(510, 528, "www.google.com", 42, DEEP, False, "middle")
    b += arrow(183, 604, 183, 568, RED, 20, 22) + arrow(510, 604, 510, 568, STEEL, 20, 22)
    b += T(183, 636, "Protocol", 36, RED, True, "middle") + T(183, 674, "how to connect", 32, INK, False, "middle")
    b += T(510, 636, "Domain name", 36, DEEP, True, "middle") + T(510, 674, "which server to visit", 32, INK, False, "middle")
    save("ftp-and-url", 800, 700, b)
def hyperlink():
    b = panel(800, 750, "A typical hyperlink")
    b += card(30, 100, 740, 150) + underlined(60, 185, "Visit our school website", 46) + hand(640, 140, 1)
    b += arrow(230, 300, 230, 258, RED, 22, 24) + arrow(640, 300, 640, 258, RED, 22, 24)
    b += T(230, 340, "Blue and underlined", 34, RED, True, "middle") + cen(605, 340, ("Pointer becomes", "a hand"), 34, RED, True)
    b += T(32, 446, "Clicking a link can:", 40, DEEP, True)
    for i, (a, c) in enumerate((("School website", "Open a web page"), ("Back to top of page", "Jump up the page"), ("Download notes", "Download a file"), ("Email the teacher", "Start a new email"))):
        y = 468 + i*66
        b += card(30, y, 360, 58) + underlined(48, y + 41, a, 34) + arrow(402, y + 29, 448, y + 29, STEEL, 18, 22) + T(462, y + 41, c, 34)
    save("typical-hyperlink", 800, 750, b)
def isp():
    b = panel(800, 750, "How an ISP connects you")
    b += card(30, 98, 740, 150) + laptop_(116, 174, .8) + G(250, 190, .65, router())
    b += T(320, 160, "Your home or business", 38, INK, True) + T(320, 212, "laptop, phone and router", 34)
    b += arrow(122, 256, 122, 326, STEEL, 28, 30, True) + T(180, 303, "Connection (fibre or mobile data)", 34, DEEP, True)
    b += card(30, 334, 740, 180, RED, W, 6) + stack(130, 424, .95, RED)
    b += T(240, 392, "ISP", 46, RED, True) + R(510, 352, 238, 60, PINK, 30, RED, 3) + T(629, 393, "Monthly fee", 34, DRED, True, "middle")
    b += T(240, 444, "Internet Service Provider", 36) + T(240, 490, "e.g. CTM, China Telecom", 36)
    b += arrow(122, 522, 122, 592, STEEL, 28, 30, True) + T(180, 569, "Links you to the internet", 34, DEEP, True)
    b += card(30, 600, 740, 126) + G(128, 663, .95, world_wide(54))
    b += T(240, 653, "The internet", 40, DEEP, True) + T(240, 702, "web servers, websites, email", 34)
    save("how-an-isp-connects-you", 800, 750, b)
def network_of_networks():
    b = panel(800, 620, "A global network of networks", 42)
    m, h = world(740, "#1e3a55", "#5d87a8", 84, -56)
    pts = {n: at(740, lon, lat) for n, lon, lat in (("sf", -122, 37), ("ny", -74, 41), ("br", -47, -20), ("uk", -1, 52), ("ru", 37, 58), ("ng", 4, 7), ("za", 24, -30), ("ae", 54, 24), ("in", 78, 20), ("sg", 104, 2), ("jp", 139, 36), ("au", 149, -34), ("mo", 113.5, 22.2))}
    for p, q in (("sf", "ny"), ("ny", "uk"), ("ny", "br"), ("br", "ng"), ("uk", "ng"), ("uk", "ru"), ("uk", "ae"), ("ru", "mo"), ("ng", "za"), ("ae", "in"), ("ae", "mo"), ("in", "sg"), ("sg", "au"), ("mo", "jp"), ("mo", "au"), ("sg", "mo")):
        (x1, y1), (x2, y2) = pts[p], pts[q]; lift = ((x2 - x1)**2 + (y2 - y1)**2)**.5*.22
        m += P(f"M{x1} {y1} Q{(x1 + x2)/2} {(y1 + y2)/2 - lift:.0f} {x2} {y2}", s="#fde68a", sw=3.5)
    m += "".join(C(x, y, 8, "#fef9c3", "#a16207", 2) for n, (x, y) in pts.items() if n != "mo")
    mx, my = pts["mo"]; m += C(mx, my, 13, RED, W, 4) + lab(mx + 75, my + 12, "Macau", size=34, col=W, halo="#1e3a55")
    b += G(30, 104, 1, m)
    y = round(104 + h) + 56
    for i, (art, t) in enumerate(((C(68, 0, 11, "#fef9c3", "#a16207", 3), "Network: computers, routers, servers"), (P("M46 10 Q68 -20 90 10", s="#fde68a", sw=5), "Connection between networks"), (C(68, 0, 13, RED, W, 4), "Macau"))):
        yy = y + i*62; b += R(32, yy - 24, 72, 48, "#1e3a55", 10, "none", 0) + G(0, yy, 1, art) + T(124, yy + 12, t, 34)
    save("global-network-of-networks", 800, 620, b)
def intranet():
    b = panel(800, 800, "A school intranet")
    b += card(30, 96, 362, 142) + who(86, 167, STEEL, 1.05, False) + lines_(146, 146, ("Student or", "teacher"), 34, INK, True) + T(146, 222, "has a password", 30, DEEP)
    b += card(408, 96, 362, 142, "#8a8f98") + who(470, 167, "#8a8f98", 1.05, False) + T(470, 164, "?", 30, W, True, "middle") + T(530, 156, "Stranger", 34, INK, True) + T(530, 204, "no password", 32, RED)
    b += arrow(211, 244, 211, 296, GRN, 26, 26) + cross(589, 272, 24)
    b += card(30, 304, 740, 170, RED, W, 5) + padlock(68, 342, .9, RED) + T(104, 362, "Log in: username and password", 36, DRED, True)
    b += card(50, 392, 270, 62, "#9fb0c4", "#f8fafc") + T(68, 434, "Username", 32, GREY) + card(336, 392, 260, 62, "#9fb0c4", "#f8fafc")
    b += "".join(C(366 + i*28, 423, 8, INK, "none", 0) for i in range(8)) + R(612, 392, 140, 62, STEEL, 12, "none", 0) + T(682, 434, "Log in", 34, W, True, "middle")
    b += arrow(211, 482, 211, 534, GRN, 26, 26)
    b += dashed(30, 542, 740, 232) + T(52, 588, "Private network (school only)", 34, DEEP, True) + stack(130, 682, 1.05)
    for i, t in enumerate(("Timetables", "Homework", "Notices")):
        y = 604 + i*54; b += R(228, y, 222, 48, PALE, 14, STEEL, 3) + T(339, y + 36, t, 34, INK, False, "middle")
    b += lines_(474, 654, ("Only logged-in", "users can see", "this"), 34)
    save("school-intranet-login", 800, 800, b)
def extranet():
    b = panel(800, 750, "A school extranet")
    b += dashed(28, 96, 468, 630) + T(48, 146, "School intranet (private)", 34, DEEP, True)
    b += card(46, 168, 432, 260, GRN, MINT, 4) + T(62, 218, "Shared with parents", 34, DGRN, True)
    for i, t in enumerate(("Reports", "Attendance")): b += card(72, 242 + i*88, 380, 72, GRN) + T(262, 290 + i*88, t, 36, INK, False, "middle")
    b += card(46, 448, 432, 260, "#8a8f98", "#f1f2f4", 4) + padlock(84, 484, .85, RED) + T(118, 502, "Staff only", 36, DRED, True)
    for i, t in enumerate(("Staff emails", "Exam files")): b += card(72, 522 + i*88, 380, 72, "#8a8f98") + T(262, 570 + i*88, t, 36, INK, False, "middle")
    b += card(580, 168, 192, 290) + who(676, 234, STEEL, 1.1, False) + cen(676, 318, ("Parents",), 36, INK, True) + cen(676, 366, ("trusted", "outsiders"), 34, DEEP)
    b += padlock(538, 250, 1) + arrow(572, 318, 486, 318, GRN, 24, 30) + T(538, 376, "Login", 30, DGRN, True, "middle")
    b += f'<path d="M676 458 V580 H566" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>' + cross(538, 580, 24) + T(610, 640, "Blocked", 38, RED, True, "middle")
    save("school-extranet-parents", 800, 750, b)
def compare():
    b = panel(1000, 720, "Internet vs intranet")
    for x, col, t, closed in ((600, RED, "Internet", False), (790, DGRN, "Intranet", True)):
        b += R(x, 100, 180, 130, col, 16, "none", 0) + padlock(x + 90, 148, 1, W, closed, col) + T(x + 90, 215, t, 38, W, True, "middle")
    for i, ls in enumerate((("Private: only authorised", "users can log in"), ("Content is about the", "organisation"), ("Information comes from", "the organisation itself"), ("Unsuitable content is", "controlled"))):
        y = 244 + i*114
        b += card(30, y, 552, 104) + lines_(52, y + 44, ls, 36)
        b += card(600, y, 180, 104, RED, PINK) + cross(690, y + 52, 32) + card(790, y, 180, 104, GRN, MINT) + tick(880, y + 52, 32)
    save("internet-and-intranet-compared", 1000, 720, b)
def www():
    b = panel(800, 750, "The world wide web")
    b += dashed(30, 92, 740, 450) + T(50, 136, "Pages on web servers worldwide", 34, DEEP, True)
    xs, ys = (150, 400, 650), (250, 420)
    links = [((0, 0), (1, 0)), ((1, 0), (2, 0)), ((0, 1), (1, 1)), ((1, 1), (2, 1)), ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((2, 0), (2, 1)), ((0, 0), (1, 1)), ((1, 0), (0, 1)), ((1, 0), (2, 1)), ((2, 0), (1, 1))]
    b += "".join(link(xs[a], ys[c], xs[d], ys[e], STEEL, 4) for (a, c), (d, e) in links)
    for j, row in enumerate((("Search engine", "News site", "Video site"), ("Online shop", "School site", "Blog"))):
        for i, t in enumerate(row): b += doc(xs[i], ys[j]) + T(xs[i], 184 if j == 0 else 512, t, 34, INK, True, "middle")
    b += R(196, 229, 158, 46, W, 23, STEEL, 3) + underlined(275, 263, "hyperlink", 32, anchor="middle")
    b += arrow(230, 550, 230, 626, STEEL, 30, 30, True) + T(290, 585, "HTTP / HTTPS", 36, DEEP, True) + T(290, 621, "transfers web pages", 34)
    b += card(100, 636, 600, 92) + nav(124, 682) + R(214, 654, 466, 56, "#f1f5f9", 28, STEEL, 3) + T(238, 693, "https://www.example.com", 34)
    save("world-wide-web-linked-pages", 800, 750, b)
def two_ways():
    b = panel(1000, 800, "Two ways to find a web page")
    for x, col, t, s in ((30, STEEL, "1. Enter the URL", "You know the web address"), (515, PUR, "2. Use a search engine", "Not sure of the address")):
        b += R(x, 96, 455, 112, col, 16, "none", 0) + T(x + 227, 143, t, 40, W, True, "middle") + T(x + 227, 188, s, 32, W, False, "middle")
    b += card(30, 224, 455, 170) + T(257, 272, "Type it in the address bar", 34, INK, False, "middle")
    b += R(48, 300, 420, 68, "#f8fafc", 34, STEEL, 4) + padlock(86, 330, .8) + T(114, 344, "https://www.example.com", 30)
    b += card(515, 224, 455, 170, PUR) + T(742, 272, "Type key words", 34, INK, False, "middle")
    b += R(532, 300, 280, 68, "#f8fafc", 34, PUR, 4) + loupe(566, 330, 13, PUR, 5) + T(600, 345, "internet safety", 32) + R(824, 300, 132, 68, PUR, 16, "none", 0) + T(890, 345, "Search", 32, W, True, "middle")
    b += arrow(257, 402, 257, 446, STEEL, 24, 24) + arrow(742, 402, 742, 446, PUR, 24, 24)
    b += card(30, 454, 455, 188) + cen(257, 525, ("The browser goes", "straight to the page"), 36, INK, True) + T(257, 618, "No searching needed", 34, DEEP, False, "middle")
    b += card(515, 454, 455, 188, PUR) + T(742, 500, "Click a link in the results", 34, INK, False, "middle")
    b += "".join(underlined(545, 545 + i*40, t, 32) for i, t in enumerate(("Internet safety tips", "Staying safe online", "Safe passwords guide")))
    b += arrow(257, 650, 257, 694, STEEL, 24, 24) + arrow(742, 650, 742, 694, PUR, 24, 24)
    b += card(30, 702, 940, 76, GRN, MINT, 5) + doc(305, 740, .65, GRN) + T(350, 754, "The web page you need", 40, DGRN, True)
    save("two-ways-to-find-a-web-page", 1000, 800, b)
def url_or_search():
    b = B(0, 0, 1000, 850, "#f4f8fc") + R(10, 10, 482, 830, "#dbe5f5", 26, STEEL, 3) + R(508, 10, 482, 830, MINT, 26, GRN, 3)
    b += G(62, 60, .62, world_wide(54)) + T(112, 73, "Using a URL", 40, DEEP, True)
    b += loupe(550, 52, 20, DEEP, 7) + T(600, 73, "Using a search engine", 36, DGRN, True)
    def bar_(x, y, text, col=STEEL, icon=False, w=360):
        return R(x, y, w, 52, W, 26, col, 3) + (loupe(x + 30, y + 23, 10, col, 4) if icon else "") + T(x + (58 if icon else 24), y + 37, text, 30)
    steps = ((("Every web page has", "its own unique URL."), ("Type the URL into", "the address bar."), ("The browser goes", "straight to that page."), ("e.g. this URL opens", "Google’s homepage.")),
             (("Type key words into", "the search box."), ("It looks for pages that", "match the key words."), ("It lists the most", "relevant pages as links."), ("Click a hyperlink to", "open that web page.")))
    for c, (x, col) in enumerate(((22, STEEL), (520, GRN))):
        for i, ls in enumerate(steps[c]):
            y = 104 + i*182
            b += card(x, y, 458, 170, col) + C(x + 34, y + 40, 24, col, "none", 0) + T(x + 34, y + 51, str(i + 1), 30, W, True, "middle") + lines_(x + 72, y + 40, ls, 32)
    b += bar_(94, 208, "www.school.com") + bar_(94, 390, "www.example.com|") + T(120, 599, "www.example.com", 30) + R(108, 564, 270, 50, "none", 25, STEEL, 3) + arrow(392, 589, 424, 589, STEEL, 14, 18) + doc(452, 589, .62)
    b += bar_(94, 754, "https://www.google.com", w=374)
    b += bar_(592, 208, "key words", GRN, True)
    b += doc(640, 417, .66, GRN) + doc(720, 417, .66, GRN) + doc(800, 417, .66, GRN) + loupe(720, 411, 24, INK, 6)
    b += underlined(592, 588, "Online safety tips", 30) + underlined(592, 624, "Safe passwords", 30)
    b += underlined(610, 790, "Safety tips", 32) + hand(748, 782, .5) + arrow(792, 780, 832, 780, GRN, 14, 20) + doc(875, 776, .64, GRN)
    save("using-a-url-or-a-search-engine", 1000, 850, b)
def url_parts():
    b = B(0, 0, 1000, 944, "#f4f8fc")
    parts = (("https://", "#dbe5f5", STEEL, 30, 270), ("www.", "#d5e8c6", GRN, 312, 190), ("google", "#f8c9a5", "#c2632b", 514, 250), (".com", "#fde8a0", GOLD, 776, 194))
    for t, fill, col, x, w in parts:
        b += R(x, 20, w, 100, fill, 14, col, 4) + mono(x + w/2 - len(t)*48*.28, 87, t, 48, INK, True)
    info = ((("The protocol: HyperText Transfer Protocol", "Secure. It brings the page from the server.", "http = not secure, https = secure"), 186),
            (("World Wide Web: shows that the resource", "is a web page on the world wide web."), 144),
            (("The registered name of the website.",), 100),
            (("The domain type: what kind of website it is.", ".com = commercial (.mo is a country code)"), 144))
    y = 140
    for (t, fill, col, x, w), (ls, h) in zip(parts, info):
        b += R(20, y, 960, h - 12, W, 14, col, 4) + R(34, y + 12, 176, h - 36, fill, 10, "none", 0) + mono(122 - len(t)*32*.28, y + h/2 + 8, t, 32, INK, True)
        step = 44; top = y + (h - 12)/2 - (len(ls) - 1)*step/2 + 12
        b += "".join(T(232, top + i*step, s, 34, INK) for i, s in enumerate(ls))
        y += h
    b += R(20, 724, 960, 204, W, 14, DEEP, 4) + T(44, 770, "Longer URLs: country code and path / file name", 34, RED, True)
    b += f'<text x="500" y="826" font-size="42" text-anchor="middle" fill="{INK}">https://www.school.edu<tspan font-weight="bold" fill="{RED}">.mo</tspan><tspan font-weight="bold" fill="{LINK}">/ict/notes.pdf</tspan></text>'
    b += T(44, 874, ".mo = country code (Macau)", 34, DRED, True) + T(44, 912, "/ict/notes.pdf = folder and file on the web server", 34, LINK, True)
    save("parts-of-a-web-address", 1000, 944, b)
def site_types():
    b = B(0, 0, 1000, 520, "#f4f8fc")
    diary = R(-42, -56, 84, 112, PUR, 8, INK, 3) + B(-30, -56, 8, 112, "#4c3575") + B(-8, -34, 38, 30, W, 4) + P("M-2 -26 H24 M-2 -14 H16", s=PUR, sw=5)
    books = "".join(G(x, y, 1, R(-22, -52, 44, 104, c, 5, INK, 3) + P("M-22 -32 H22 M-22 32 H22", s=W, sw=6)) for x, y, c in ((-34, 0, GRN), (14, 0, "#be185d")))
    books += P("M34 40 L62 -38 L74 -34 L46 44 L34 52 Z", "#fbbf24", INK, 3)
    threads = R(-58, -52, 92, 48, W, 12, INK, 4) + P("M-42 -36 H18 M-42 -20 H0", s="#c2632b", sw=6) + R(-30, 8, 92, 48, W, 12, INK, 4) + P("M-14 24 H46 M-14 40 H28", s="#c2632b", sw=6)
    group = link(-40, 30, 0, -30, INK, 5) + link(40, 30, 0, -30, INK, 5) + link(-40, 30, 40, 30, INK, 5) + who(0, -32, GOLD, .75) + who(-42, 32, STEEL, .75) + who(42, 32, RED, .75)
    data = (("Blogs", "#dbe5f5", diary, ("Online diaries", "written by one", "author")), ("Wikis", "#d5e8c6", books, ("Information", "pages that", "readers can edit")),
            ("Forums", "#f8d3b6", threads, ("Online", "discussion boards", "with threads")), ("Social networks", "#fde8a0", group, ("Online", "communities", "of people")))
    for i, (t, col, art, ls) in enumerate(data):
        x = 125 + i*248
        b += C(x, 140, 110, col, "none", 0) + G(x, 140, 1, art) + T(x, 312, t, 32, DEEP, True, "middle") + cen(x, 368, ls, 30, gap=42)
    save("four-types-of-website", 1000, 520, b)
def blog():
    b = panel(800, 750) + R(30, 30, 740, 86, STEEL, 16, "none", 0) + T(56, 89, "My Travel Blog", 48, W, True)
    b += who(70, 168, STEEL, .85) + T(120, 180, "Written by one blogger", 34) + T(690, 180, "Newest first", 34, RED, True, "end") + arrow(734, 140, 734, 198, RED, 16, 22)
    for i, (t, d) in enumerate((("Visiting the old town", "Today"), ("Trying local food", "Yesterday"), ("Our journey begins", "Last week"))):
        y = 212 + i*136
        b += card(30, y, 740, 122, RED if i == 0 else STEEL, W, 6 if i == 0 else 3) + picture(100, y + 61, 1.15) + T(172, y + 54, t, 40, INK, True) + T(172, y + 99, d, 34, GREY)
    b += who(70, 670, PUR, .9) + P("M140 636 H360 Q376 636 376 652 V692 Q376 708 360 708 H140 Q126 708 126 692 V682 L110 672 L126 662 V652 Q126 636 140 636 Z", W, PUR, 4)
    b += T(251, 684, "Great photos!", 34, INK, False, "middle") + T(404, 684, "Readers can comment", 34, GREY)
    save("travel-blog-newest-first", 800, 750, b)
def wiki():
    b = panel(800, 750, "Anyone can edit")
    for x, col, t in ((140, DGRN, "Add"), (400, STEEL, "Change"), (660, RED, "Delete")):
        b += who(x, 134, col) + R(x - 94, 184, 188, 56, col, 28, "none", 0) + T(x, 224, t, 36, W, True, "middle") + arrow(x, 248, x, 296, col, 20, 24)
    b += card(30, 306, 740, 320) + B(33, 309, 734, 72, "#f1f5f9", 12) + P("M30 382 H770", s=STEEL, sw=3)
    b += G(76, 346, 1, P("M0 -16 C-10 -24 -22 -24 -30 -20 V18 C-22 14 -10 14 0 22 C10 14 22 14 30 18 V-20 C22 -24 10 -24 0 -16 V22", W, INK, 4)) + T(122, 358, "Moon", 40, INK, True)
    b += R(440, 320, 154, 52, "#d9dde3", 12, "none", 0) + T(517, 357, "History", 32, INK, False, "middle") + R(608, 320, 144, 52, STEEL, 12, "none", 0) + T(680, 357, "Edit", 32, W, True, "middle")
    b += f'<text x="56" y="434" font-size="36" fill="{INK}">The Moon orbits the <tspan fill="{LINK}" text-decoration="underline">Earth</tspan>.</text>'
    for i, (t, fill) in enumerate((("It takes about 27 days to orbit.", "#c9e4b4"), ("It is 384,000 km from Earth.", "#bcd7f0"), ("It is made of cheese.", "#f8cbab"))):
        y = 452 + i*55; b += B(48, y, 704, 50, fill) + T(56, y + 37, t, 36)
    b += P("M56 587 H388", s=INK, sw=4)
    b += card(30, 650, 360, 74, DGRN, MINT, 4, 37) + tick(72, 687) + T(112, 699, "Kept up to date", 34, DGRN, True)
    b += card(410, 650, 360, 74, RED, PINK, 4, 37) + cross(452, 687) + T(492, 699, "May have mistakes", 30, DRED, True)
    save("wiki-anyone-can-edit", 800, 750, b)
def forum():
    b = panel(800, 800) + R(30, 28, 740, 76, STEEL, 16, "none", 0) + T(56, 80, "Thread: Homework help", 42, W, True)
    for i, (x, n, col, fill, t) in enumerate(((120, "Sam", STEEL, "#dbe5f5", "How do I make a pie chart?"), (176, "Priya", DGRN, W, "Select your data, then Insert."), (176, "Alex", PUR, W, "Great answer, thanks!"))):
        y = 118 + i*122
        b += who(x - 54, y + 55, col, .9) + card(x, y, 770 - x, 110, col, fill) + T(x + 20, y + 45, n, 34, col, True) + T(x + 20, y + 91, t, 34)
    for x, col, fill, t in ((30, DGRN, MINT, "Moderated"), (410, RED, PINK, "Unmoderated")):
        b += card(x, 492, 360, 282, col, fill, 4) + T(x + 20, 540, t, 38, col, True) + card(x + 20, 566, 202, 72, RED) + T(x + 121, 614, "Rude post", 34, RED, False, "middle")
    b += cross(290, 602, 32) + arrow(640, 602, 670, 602, RED, 16, 18) + R(678, 566, 80, 72, RED, 14, "none", 0) + T(718, 614, "Live", 32, W, True, "middle")
    b += who(84, 704, GOLD, 1) + lines_(136, 672, ("Moderator", "checks and", "removes it"), 32)
    b += who(464, 704, "#737373", 1) + lines_(520, 695, ("Nobody", "checks it"), 34)
    save("forum-thread-and-moderation", 800, 800, b)
def social():
    b = B(0, 0, 800, 750, "#f4f8fc") + card(10, 10, 780, 730, "#cbd5e1", W, 3, 34)
    spots = ((150, 110, STEEL), (650, 110, DGRN), (150, 330, PUR), (650, 330, GOLD))
    b += "".join(link(400, 220, x, y, "#9db4cc", 7) for x, y, c in spots) + "".join(who(x, y, c, 1.25) for x, y, c in spots) + who(400, 220, RED, 1.7)
    b += lab(400, 330, "Your profile", size=38, col=RED)
    b += P("M222 40 H368 Q384 40 384 56 V92 Q384 108 368 108 H262 L232 128 L238 108 H222 Q206 108 206 92 V56 Q206 40 222 40 Z", W, STEEL, 4) + T(295, 87, "Nice!", 36, INK, False, "middle")
    b += G(550, 78, 1, P("M0 30 C-50 -2 -40 -38 -18 -38 C-8 -38 -2 -30 0 -22 C2 -30 8 -38 18 -38 C40 -38 50 -2 0 30 Z", RED, "none", 0))
    b += cen(400, 436, ("An online community of", "connected people"), 38, GREY)
    b += T(400, 552, "Examples include:", 46, DEEP, True, "middle")
    for i, t in enumerate(("Facebook", "Twitter (now X)", "Instagram", "Snapchat")):
        x, y = 40 + (i % 2)*370, 580 + (i//2)*76
        b += R(x, y, 350, 64, PANEL, 32, STEEL, 3) + T(x + 175, y + 44, t, 36, INK, True, "middle")
    save("social-network-profile", 800, 750, b)

if __name__ == "__main__":
    for f in (browser_server, html_page, browser_search, protocol, secure, ftp_url, hyperlink, isp, network_of_networks, intranet, extranet, compare, www, two_ways, url_or_search, url_parts, site_types, blog, wiki, forum, social): f()
