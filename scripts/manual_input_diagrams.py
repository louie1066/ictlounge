"""Draws the pictures for the two Manual Input Devices lessons (our own artwork, no brand names, logos or known characters).
Uses the shared Unit 2 drawings. Run: python3 scripts/manual_input_diagrams.py"""
from unit_2_drawings import *
from operating_systems_diagrams import folder, pointer
save = saver("manual-input")

# ---------- Lesson 1 ----------
def burglar_sensor():        # a wall sensor sends out waves and finds a burglar
    room = B(0, 0, 800, 600, "#bfdbfe") + P("M0 500 L800 440 V600 H0 Z", "#93a8c4", "none", 0) + B(0, 0, 70, 600, "#a5c5f0")
    unit = R(40, 40, 78, 112, "#ffffff", 12, INK, 4) + E(79, 78, 25, 20, "#fecaca", "#dc2626", 4) + P("M58 118 H100 M58 130 H100", s="#94a3b8", sw=4)
    waves = "".join(P(f"M{150 + k*52} {52 - k*6} Q{196 + k*62} {120 + k*22} {128 + k*30} {182 + k*42}", s="#dc2626", sw=11 + k) for k in range(4))
    save("burglar-sensor", 800, 600, room + unit + waves + G(556, 356, 1.62, turn(0, f'<g transform="scale(-1 1)">{burglar(True)}</g>')))
def devices():
    items = [(keyboard(), 1.15, 118, 96, ["Keyboard"], 118, 34, (212, 130), (386, 256)), (keypad(), .95, 344, 92, ["Numeric keypad"], 344, 24, (372, 156), (436, 246)), (touchscreen(), .92, 560, 96, ["Touch screen"], 560, 24, (548, 162), (532, 244)),
             (G(0, 0, 1, __import__("computer_system_types_diagram").scanner()), 1.0, 856, 96, ["2D scanner"], 856, 34, (764, 126), (622, 256)), (joystick(), 1.0, 884, 262, ["Joystick"], 884, 186, (812, 276), (640, 300)), (wheel(), .95, 884, 432, ["Driving wheel"], 884, 512, (820, 420), (634, 350)),
             (remote(), .92, 744, 520, ["Remote control"], 744, 622, (716, 466), (606, 406)), (handmic(), .92, 520, 528, ["Microphone"], 508, 622, (514, 462), (508, 424)), (camera(), .95, 296, 526, ["Digital camera"], 296, 610, (344, 470), (416, 412)),
             (mouse(), .95, 96, 268, ["Pointing devices"], 112, 354, (146, 276), (380, 310)), (lightpen(), .95, 104, 456, ["Light pen"], 104, 558, (176, 430), (384, 362))]
    save("devices", 1000, 640, spokes(items))
def hand_rsi():
    skin, edge = "#f2b8a0", "#7c2d12"
    fingers = "".join(P(d, s=edge, sw=62) for d in F) + "".join(P(d, s=skin, sw=54) for d in F)
    palm = P("M286 292 C276 372 292 430 306 470 L300 600 H452 L454 470 C486 420 500 350 486 286 Z", edge, edge, 8) + P("M288 292 C278 372 294 430 308 470 L304 604 H448 L450 470 C482 420 496 350 482 286 Z", skin, "none", 0) + P("M304 300 H470", s=skin, sw=40)
    tendons = "".join(P(d, s="#ffffff", sw=15) + P(d, s="#3f8f8a", sw=9) for d in ("M366 520 C362 440 330 380 318 250", "M374 520 C372 430 368 370 368 226", "M384 520 C390 430 408 370 416 238", "M394 520 C404 440 442 380 460 268"))
    nerve = P("M380 600 V470 C380 430 366 410 340 372 M380 470 C384 420 392 400 392 330", s="#ffffff", sw=15) + P("M380 600 V470 C380 430 366 410 340 372 M380 470 C384 420 392 400 392 330", s="#facc15", sw=9)
    tunnel = R(310, 452, 138, 44, "#fb923c", 14, edge, 4)
    lab = lambda x, y, ls, a: "".join(mid(x, y + i*38, t, 33, INK, True) for i, t in enumerate(ls)) + "".join(ar(*q, INK, 5, 16) for q in a)
    save("hand-rsi", 800, 600, fingers + palm + tendons + nerve + tunnel + lab(650, 60, ["Finger tendons"], [(620, 76, 428, 262), (640, 76, 470, 290)]) + lab(120, 440, ["The carpal", "tunnel"], [(206, 470, 302, 474)]) + lab(650, 530, ["The median", "nerve"], [(548, 548, 392, 556)]))
F = ("M306 320 C240 290 186 250 160 196", "M318 300 L296 96", "M368 290 L368 52", "M418 296 L440 84", "M464 312 L514 146")
def key_types():
    W = {"c": "#a5d8f0", "m": "#f5a3a3", "e": "#fdf08a", "s": "#fbc47c", "n": "#a7e0b0", "f": "#fbb6dc", "p": "#b9c0f2", "l": "#d9a5e8"}
    u = 50; k = lambda x, y, w, t, col, h=1, size=None: R(18 + x*u, 20 + y*u + (12 if y > 0 else 0), w*u - 5, h*u - 5, W[col], 6, "#475569", 1.5) + keytext(18 + x*u + (w*u - 5)/2, 20 + y*u + (12 if y > 0 else 0) + (h*u - 5)/2, t, size)
    def keytext(cx, cy, t, size):
        ls = t.split("|"); s = size or (24 if len(t) == 1 else 15 if max(map(len, ls)) < 6 else 13)
        return "".join(mid(round(cx, 1), round(cy + (i - (len(ls) - 1)/2)*s*1.05 + s*.35, 1), x.replace("&", "&amp;").replace("<", "&lt;"), s, INK, True) for i, x in enumerate(ls))
    b = R(4, 4, 1156, 354, "#f1f5f9", 16, "#94a3b8", 3) + k(0, 0, 1, "Esc", "s") + "".join(k(2 + i + (i//4)*.5, 0, 1, f"F{i + 1}", "f") for i in range(12))
    b += k(15.3, 0, 1, "Print|Scrn", "s") + k(16.3, 0, 1, "Scroll|Lock", "l") + k(17.3, 0, 1, "Pause", "s", size=13)
    b += "".join(k(i, 1, 1, c, "c") for i, c in enumerate("`1234567890-=")) + k(13, 1, 2, "← Backspace", "e", size=12.5)
    b += k(0, 2, 1.5, "Tab", "n") + "".join(k(1.5 + i, 2, 1, c, "c") for i, c in enumerate("QWERTYUIOP[]")) + k(13.75, 2, 1.25, "Enter|↵", "e", 2, 17)
    b += k(0, 3, 1.75, "Caps|Lock", "l") + "".join(k(1.75 + i, 3, 1, c, "c") for i, c in enumerate("ASDFGHJKL;'#"))
    b += k(0, 4, 1.25, "Shift", "m") + "".join(k(1.25 + i, 4, 1, c, "c") for i, c in enumerate("\\ZXCVBNM,./")) + k(12.25, 4, 2.75, "Shift", "m", size=18)
    b += k(0, 5, 1.5, "Ctrl", "m", size=18) + k(1.5, 5, 1.25, "System", "s") + k(2.75, 5, 1.25, "Alt", "m", size=18) + k(4, 5, 6, "Space bar", "c", size=19) + k(10, 5, 1.25, "Alt Gr", "m") + k(11.25, 5, 1.1, "System", "s") + k(12.35, 5, 1.1, "Menu", "s") + k(13.45, 5, 1.55, "Ctrl", "m", size=18)
    for i, (a, c, d) in enumerate((("Insert", "e", 1), ("Home", "n", 1), ("Page|Up", "n", 1), ("Delete", "e", 2), ("End", "n", 2), ("Page|Down", "n", 2))): b += k(15.3 + i % 3, d, 1, a, c)
    b += k(16.3, 4, 1, "↑", "n") + "".join(k(15.3 + i, 5, 1, c, "n") for i, c in enumerate("←↓→"))
    b += k(18.6, 1, 1, "Num|Lock", "l") + "".join(k(19.6 + i, 1, 1, c, "p") for i, c in enumerate("/*-")) + "".join(k(18.6 + i % 3, 2 + i//3, 1, c, "p") for i, c in enumerate("789456123")) + k(21.6, 2, 1, "+", "p", 2) + k(21.6, 4, 1, "Enter", "e", 2) + k(18.6, 5, 2, "0", "p") + k(20.6, 5, 1, ".", "p")
    for i, (c, t) in enumerate((("c", "Character keys"), ("e", "Enter and editing keys"), ("n", "Navigation keys"), ("p", "Numeric keypad"), ("m", "Modifier keys"), ("s", "System and menu keys"), ("f", "Function keys"), ("l", "Lock keys"))):
        x, y = 12 + (0, 258, 612, 890)[i % 4], 380 + (i//4)*54; b += R(x, y, 40, 40, W[c], 6, "#475569", 1.5) + T(x + 52, y + 30, t, 26, INK, True)
    save("key-types", 1164, 480, b)
def app_icon(i, col, art): return R(-50, -50, 100, 100, col, 20, INK, 3) + art
GEAR = C(0, 0, 25, "none", "#ffffff", 13) + "".join(turn(a, P("M0 -28 V-38", s="#ffffff", sw=12)) for a in range(0, 360, 45))
def hand_pointer(): return P("M-16 78 L-52 20 C-62 4 -42 -8 -30 8 L-16 26 V-62 C-16 -84 12 -84 12 -62 V-12 C12 -28 36 -26 36 -8 C38 -20 58 -18 58 0 C62 -8 80 -6 80 10 V48 C80 64 70 70 68 90 H-8 Z", "#ffffff", INK, 7)
def pointers():
    save("pointers", 800, 600, B(0, 0, 800, 600, "#e0f2fe") + G(232, 270, 2.1, hand_pointer()) + pointer(520, 140, 3.4) + mid(248, 550, "Link pointer", 40, INK, True) + mid(576, 550, "Arrow pointer", 40, INK, True))
def click_icon():
    rows = "".join(G(410, 150 + i*120, .72, app_icon(0, c, a)) + T(470, 164 + i*120, t, 38) for i, (c, a, t) in enumerate((("#16a34a", P("M-26 4 L-8 22 L28 -20", s="#ffffff", sw=12), "Programs"), ("#7c3aed", R(-26, -22, 52, 38, "#ffffff", 3, "none", 0), "Display"), ("#ea580c", P("M-24 12 V-12 H-10 L10 -28 V28 L-10 12 Z", "#ffffff", "none", 0), "Sound"))))
    save("click-icon", 800, 600, B(0, 0, 800, 600, "#cbd5e1") + R(40, 40, 720, 470, "#ffffff", 14, INK, 4) + R(76, 86, 236, 320, "#bfdbfe", 10, "#1d4ed8", 5) + G(194, 210, 1.7, app_icon(0, "#1d4ed8", GEAR)) + mid(194, 384, "Settings", 42, INK, True) + rows + pointer(232, 222, 1.9))
def mouse_buttons():
    body = P("M306 60 C300 20 240 10 226 0", s=INK, sw=12) + P("M400 60 C520 60 566 190 560 330 C552 480 490 560 400 560 C310 560 248 480 240 330 C234 190 280 60 400 60 Z", "#2563eb", INK, 6) + P("M306 60 Q340 40 400 60", s=INK, sw=12)
    body += P("M400 62 V268 M243 268 Q400 320 557 268", s=INK, sw=6) + P("M246 262 C246 160 292 66 396 65 V282 Q318 284 246 262 Z", "#60a5fa", "none", 0) + P("M554 262 C554 160 508 66 404 65 V282 Q482 284 554 262 Z", "#93c5fd", "none", 0) + R(376, 116, 48, 104, "#1f2933", 22, "#e5e7eb", 5) + P("M382 142 H418 M382 160 H418 M382 178 H418 M382 196 H418", s="#9ca3af", sw=4)
    body += P("M244 322 Q236 366 252 420 L276 412 Q264 366 270 326 Z", "#1f2933", INK, 4)
    lab = lambda x, y, a, b, q: mid(x, y, a, 36, INK, True) + mid(x, y + 40, b, 36, INK, True) + ar(*q, "#b91c1c", 7, 20)
    save("mouse-buttons", 800, 600, body + lab(104, 150, "Left", "button", (170, 160, 282, 170)) + lab(696, 150, "Right", "button", (628, 160, 516, 170)) + lab(636, 44, "Scroll", "wheel", (578, 50, 430, 126)) + lab(100, 380, "Side", "button", (162, 380, 238, 372)))
def window(x, y, w, h, title, inside=""):
    return R(x, y, w, h, "#ffffff", 10, INK, 5) + R(x, y, w, 58, "#1d4ed8", 10, INK, 5) + T(x + 20, y + 41, title, 34, "#ffffff", True) + P(f"M{x + w - 44} {y + 18} l22 22 m0 -22 l-22 22", s="#ffffff", sw=6) + R(x + w - 92, y + 18, 24, 22, "none", 0, "#ffffff", 5) + P(f"M{x + w - 140} {y + 38} h24", s="#ffffff", sw=6) + inside
def open_close():
    lines = "".join(P(f"M100 {190 + i*44} H{560 - (i % 3)*70}", s="#94a3b8", sw=11) for i in range(6))
    save("open-close", 800, 600, B(0, 0, 800, 600, "#bae6fd") + window(60, 60, 680, 420, "My letter", lines) + pointer(704, 94, 2.0))
def move_files():
    page = lambda x, y, c: R(x, y, 110, 140, "#ffffff", 6, INK, 4) + B(x + 14, y + 20, 82, 18, c) + "".join(P(f"M{x + 16} {y + 62 + i*22} H{x + 92 - (i % 2)*20}", s="#94a3b8", sw=7) for i in range(3))
    fold = P("M452 210 H552 L580 246 H740 V470 H452 Z", "#f59e0b", INK, 5) + P("M452 470 L478 290 H768 L740 470 Z", "#fcd34d", INK, 5)
    save("move-files", 800, 600, B(0, 0, 800, 600, "#e0f2fe") + page(60, 100, "#f87171") + page(150, 300, "#34d399") + fold + ar(290, 330, 434, 370, "#1d4ed8", 12, 32) + pointer(212, 376, 2.8) + mid(606, 540, "School work", 42, INK, True))
def edit_image():
    pic = B(150, 90, 500, 360, "#7dd3fc") + C(540, 170, 42, "#facc15", "none", 0) + '<clipPath id="i"><rect x="150" y="90" width="500" height="360"/></clipPath><g clip-path="url(#i)">' + P("M80 470 L300 190 L470 470 Z", "#64748b", "none", 0) + P("M340 470 L520 270 L720 470 Z", "#475569", "none", 0) + P("M264 236 L300 190 L330 240 L312 232 L298 250 L284 232 Z", "#ffffff", "none", 0) + '</g>'
    save("edit-image", 800, 600, B(0, 0, 800, 600, "#f1f5f9") + pic + f'<rect x="150" y="90" width="500" height="360" fill="none" stroke="#1d4ed8" stroke-width="6" stroke-dasharray="18 10"/>' + "".join(R(x - 14, y - 14, 28, 28, "#ffffff", 0, "#1d4ed8", 6) for x in (150, 400, 650) for y in (90, 270, 450) if (x, y) != (400, 270)) + ar(706, 462, 770, 520, "#b91c1c", 9, 26) + pointer(648, 448, 1.8) + mid(330, 540, "Drag to change the size", 38, INK, True))
def remote_signals():        # press a button -> an infrared pattern travels to the TV -> the volume changes
    def num(x, y, n): return C(x, y, 24, "#1d4ed8", "none", 0) + mid(x, y + 11, n, 30, "#ffffff", True)
    room = B(0, 0, 800, 600, "#eff6ff") + B(0, 330, 800, 40, "#e2e8f0")
    tv = R(400, 40, 370, 240, "#111827", 14) + B(414, 54, 342, 206, "#0ea5e9") + mid(585, 120, "Volume 6", 40, "#ffffff", True)
    tv += "".join(R(446 + i*36, 222 - (18 + i*10), 24, 18 + i*10, "#facc15" if i < 6 else "#075985", 4, "none", 0) for i in range(8))
    tv += B(560, 280, 50, 28, "#374151") + R(505, 304, 160, 16, "#111827", 6) + R(466, 262, 42, 14, "#7f1d1d", 4, "none", 0) + C(487, 269, 5, "#f87171", "none", 0)
    waves = "".join(P(f"M{x} 232 Q{x + 30} 270 {x} 308", s="#dc2626", sw=9) for x in (312, 350, 388))
    hold = P("M10 396 L86 322 L170 348 L84 396 Z", SKIN, INK, 4) + turn(80, G(175, 290, 1.55, remote()), 175, 290)
    thumb = R(96, 304, 104, 56, SKIN, 26, INK, 4) + P("M122 306 V332 M148 306 V332 M174 306 V332", s="#a16207", sw=3)
    def patt(y, name, code):
        x, out = 330, ""
        for i, c in enumerate(code):
            if i % 2 == 0: out += R(x, y + 18, c*20, 40, "#dc2626", 3, "none", 0)
            x += c*20
        return R(40, y, 720, 76, "#ffffff", 12, "#94a3b8", 3) + T(64, y + 49, name, 32, INK, True) + P(f"M330 {y + 58} H740", s=INK, sw=3) + out
    body = room + tv + thumb + hold + waves + num(52, 196, "1") + T(86, 206, "Press a button", 30, INK, True) + num(52, 52, "2") + T(86, 62, "Infrared signal", 30, INK, True) + T(86, 100, "reaches the TV", 30)
    body += patt(412, "Volume up", (2, 1, 1, 1, 3, 1, 1, 1, 3, 1, 2)) + patt(506, "Volume down", (1, 1, 3, 1, 1, 1, 2, 2, 1, 1, 3))
    save("remote-signals-2", 800, 600, body)

def driving_wheel_uses():    # the view from the driver's seat for each use
    def wheel_view(x, y, s=1):
        return G(x, y, s, C(0, 0, 62, "none", INK, 20) + P("M-60 0 H60 M0 0 V60", s="#374151", sw=16) + C(0, 0, 19, "#dc2626", INK, 3)
                 + C(-58, 14, 15, SKIN, INK, 3) + C(58, 14, 15, SKIN, INK, 3))
    def scene(i, x, y, w, h, extra):
        cx = x + w/2
        g = B(x, y, w, h, "#bfdbfe") + B(x, y + h*.42, w, h*.58, "#86efac")
        g += P(f"M{cx - 16} {y + h*.42} H{cx + 16} L{cx + w*.42} {y + h} H{cx - w*.42} Z", "#64748b", "none", 0)
        g += P(f"M{cx} {y + h*.48} v14 M{cx} {y + h*.62} v20", s="#fde68a", sw=7) + extra
        return f'<clipPath id="s{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath><g clip-path="url(#s{i})">{g}</g>' + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{INK}" stroke-width="5"/>'
    def small_car(x, y, col): return R(x - 30, y - 14, 60, 26, col, 7) + R(x - 20, y - 30, 40, 20, col, 7) + B(x - 14, y - 25, 28, 10, "#e0f2fe") + B(x - 27, y + 10, 12, 12, INK) + B(x + 15, y + 10, 12, 12, INK)
    game = small_car(350, 138, "#dc2626") + small_car(262, 112, "#facc15") + R(30, 30, 118, 38, "#111827", 8, "none", 0) + mid(89, 57, "LAP 2/3", 24, "#ffffff", True) + wheel_view(300, 212, .9)
    learn = R(34, 320, 52, 52, "#ffffff", 6) + P("M50 330 V362 H74", s="#dc2626", sw=11) + B(245, 362, 8, 80, "#374151") + R(230, 318, 38, 80, "#111827", 8) + "".join(C(249, 334 + k*24, 9, c, "none", 0) for k, c in enumerate(("#ef4444", "#78350f", "#14532d"))) + wheel_view(154, 452, .66)
    big = (R(322, 342, 72, 52, "#94a3b8", 5) + P("M394 356 H418 L432 374 V394 H394 Z", "#1d4ed8", INK, 3) + C(342, 398, 11, INK) + C(372, 398, 11, INK) + C(414, 398, 11, INK)
           + R(446, 336, 74, 62, "#f97316", 10) + "".join(B(454 + k*21, 346, 15, 18, "#fef3c7") for k in range(3)) + C(462, 402, 11, INK) + C(504, 402, 11, INK)
           + R(536, 330, 40, 72, "#dc2626", 14) + R(543, 340, 26, 22, "#fecaca", 5) + C(547, 386, 5, "#fde68a", "none", 0) + C(565, 386, 5, "#fde68a", "none", 0) + wheel_view(446, 452, .66))
    cap = lambda x, y, t: mid(x, y, t, 27, INK, True)
    body = scene(1, 14, 14, 572, 236, game) + cap(300, 284, "Racing games")
    body += scene(2, 14, 304, 279, 196, learn) + scene(3, 307, 304, 279, 196, big)
    body += cap(153, 532, "Learner drivers") + cap(153, 564, "in simulators") + cap(447, 532, "Lorry, bus and") + cap(447, 564, "train drivers")
    save("driving-wheel-uses-2", 600, 580, body)

def game_screen():           # our own game: a robot collects stars
    plat = "".join(R(x, y, w, 26, "#22c55e", 4, "#14532d", 4) for x, y, w in ((70, 470, 300), (300, 350, 250), (80, 230, 210), (430, 470, 300), (560, 220, 170)))
    lad = lambda x, a, b: P(f"M{x} {a} V{b} M{x + 34} {a} V{b}", s="#facc15", sw=7) + "".join(P(f"M{x} {y} H{x + 34}", s="#facc15", sw=6) for y in range(a + 14, b, 24))
    star = lambda x, y: P("M" + " L".join(f"{x + (24 if i % 2 == 0 else 10)*sin(i*pi/5):.1f} {y - (24 if i % 2 == 0 else 10)*cos(i*pi/5):.1f}" for i in range(10)) + " Z", "#fde047", "#a16207", 3)
    bot = R(-26, -36, 52, 46, "#a855f7", 8, "#ffffff", 3) + R(-20, -72, 40, 32, "#c4b5fd", 8, "#ffffff", 3) + C(-8, -57, 5, INK, "none", 0) + C(9, -57, 5, INK, "none", 0) + P("M0 -72 V-86 M-14 12 V28 M14 12 V28", s="#ffffff", sw=8) + C(0, -90, 6, "#f87171", "none", 0)
    save("game-screen", 800, 600, R(10, 10, 780, 580, "#1f2933", 22, INK, 5) + B(38, 38, 724, 524, "#0b1026", 8) + "".join(C(60 + (i*137) % 690, 60 + (i*89) % 480, 2.4, "#94a3b8", "none", 0) for i in range(40)) + mid(170, 92, "SCORE 450", 38, "#ffffff", True) + mid(630, 92, "LIVES 3", 38, "#ffffff", True) + lad(318, 350, 470) + lad(490, 350, 470) + lad(214, 230, 350).replace("350", "350") + plat + star(130, 196) + star(250, 196) + star(640, 180) + star(520, 316) + star(690, 436) + G(420, 320, 1.05, bot))

# ---------- Lesson 2 ----------
def touch_layers():
    body = B(0, 0, 800, 600, "#f8fafc") + R(520, 60, 60, 500, "#bae6fd", 0, INK, 4) + R(496, 60, 22, 500, "#5eead4", 0, INK, 4)
    film = P("M400 60 V230 Q400 270 470 296 Q486 304 470 312 Q400 340 400 380 V560 H424 V384 Q424 350 492 316 V292 Q424 262 424 226 V60 Z", "#c4b5fd", INK, 4)
    dots = "".join(C(460, y, 13, "#fb923c", INK, 3) for y in (90, 150, 210, 400, 460, 520))
    finger = P("M20 236 H330 C400 240 474 280 474 304 C474 330 400 366 330 370 H20 Z", SKIN, INK, 5) + P("M452 286 C420 268 400 268 380 272 V336 C410 340 440 330 456 318 Z", "#f6d3b0", "#a16207", 3)
    lab = lambda x, y, ls, q, a="middle": "".join(T(x, y + i*36, t, 32, INK, True, a) for i, t in enumerate(ls)) + ar(*q, "#b91c1c", 6, 18)
    save("touch-layers", 800, 600, body + film + dots + finger + lab(180, 60, ["Bendy film"], (276, 56, 396, 96)) + lab(180, 146, ["Spacer dot"], (276, 142, 446, 152)) + lab(700, 200, ["Glass"], (650, 192, 586, 192)) + lab(700, 330, ["See-through", "electrode", "film"], (606, 336, 520, 360)).replace('x="700" y="330"', 'x="694" y="330"') + mid(170, 460, "Pressing makes", 32, INK, True) + mid(170, 498, "the layers touch", 32, INK, True))
def dimensions():
    a = "#1d4ed8"; two = lambda x1, y1, x2, y2: ar((x1 + x2)/2, (y1 + y2)/2, x2, y2, a, 5, 15) + ar((x1 + x2)/2, (y1 + y2)/2, x1, y1, a, 5, 15)
    b = "".join(B(x, 10, 320, 420, "#eff6ff", 14) + mid(x + 160, 66, t, 50, a, True) for x, t in ((10, "1D"), (340, "2D"), (670, "3D")))
    b += P("M70 240 H270", s=INK, sw=9) + two(70, 290, 270, 290) + mid(170, 334, "width", 34) + R(400, 130, 170, 170, "#fde68a", 0, INK, 7) + two(400, 336, 570, 336) + mid(485, 380, "width", 34) + two(596, 130, 596, 300) + turn(90, mid(630, 226, "height", 34), 630, 214)
    b += '<g transform="translate(-24 0)">' + P("M716 176 L772 116 H914 V256 L858 316 H716 Z", "#bbf7d0", INK, 7) + P("M716 176 H858 V316 M858 176 L914 116", s=INK, sw=7) + two(716, 346, 858, 346) + mid(787, 388, "width", 34) + two(884, 330, 936, 274) + T(908, 348, "depth", 32) + two(940, 116, 940, 252) + turn(90, mid(972, 196, "height", 32), 972, 184) + "</g>"
    save("dimensions", 1000, 440, b)
def map_2d():
    b = B(0, 0, 800, 600, "#93c5fd") + P("M120 60 C240 10 420 30 560 120 C700 210 760 340 690 450 C620 560 420 580 280 500 C140 420 20 160 120 60 Z", "#bbf0b0", "#15803d", 5)
    b += P("M170 110 C300 90 460 150 560 260 C640 350 600 440 500 450 M330 130 L420 330 M300 300 C360 260 400 280 440 330", s="#ffffff", sw=20) + P("".join(("M" if i == 0 else "L") + f"{500 + (92 if i % 2 == 0 else 62)*cos(i*pi/11):.0f} {350 + (92 if i % 2 == 0 else 62)*sin(i*pi/11):.0f} " for i in range(22)) + "Z", "#e2e8f0", "#64748b", 4)
    pin = lambda x, y, c: P(f"M{x} {y} C{x - 34} {y - 40} {x - 30} {y - 76} {x} {y - 78} C{x + 30} {y - 76} {x + 34} {y - 40} {x} {y} Z", c, INK, 4) + C(x, y - 48, 11, "#ffffff", "none", 0)
    b += pin(500, 360, "#dc2626") + pin(230, 170, "#1d4ed8") + mid(500, 408, "Statue of Liberty", 34, INK, True) + mid(300, 214, "Museum", 34, INK, True) + mid(300, 366, "Liberty Island", 36, "#14532d", True) + mid(110, 560, "Water", 36, "#1e3a8a", True)
    save("map-2d", 800, 600, b + R(570, 24, 206, 76, "#fef3c7", 8, INK, 4) + mid(673, 76, "2D - flat", 40, INK, True))
def cartoon_2d():            # our own cartoon robot in three animation frames
    def bot(leg, arm):
        limb = lambda d: P(d, s=INK, sw=22) + P(d, s="#94a3b8", sw=14)
        return limb(f"M-24 78 L{-24 - leg} 158") + limb(f"M24 78 L{24 + leg} 158") + E(-30 - leg, 164, 26, 12, "#1f2933") + E(34 + leg, 164, 26, 12, "#1f2933") + limb(f"M-54 0 L{-86} {60 - arm}") + limb(f"M54 0 L{86} {60 + arm - 40}") + R(-56, -30, 112, 112, "#f97316", 16, INK, 5) + R(-34, -8, 68, 40, "#fef3c7", 6, INK, 3) + C(-16, 56, 8, "#22c55e", INK, 2) + C(10, 56, 8, "#3b82f6", INK, 2) + P("M0 -122 V-150", s=INK, sw=7) + C(0, -156, 11, "#facc15", INK, 4) + R(-48, -122, 96, 84, "#7dd3fc", 18, INK, 5) + C(-18, -86, 14, "#ffffff", INK, 4) + C(20, -86, 14, "#ffffff", INK, 4) + C(-14, -85, 5, INK) + C(24, -85, 5, INK) + P("M-18 -60 Q0 -48 20 -60", s=INK, sw=5)
    b = B(0, 0, 800, 600, "#dcfce7") + B(0, 470, 800, 130, "#86efac") + "".join(G(140 + i*260, 306, 1, bot(l, a)) for i, (l, a) in enumerate(((0, 0), (22, 30), (8, 62)))) + "".join(mid(140 + i*260, 64, f"Frame {i + 1}", 38, INK, True) for i in range(3))
    save("cartoon-2d", 800, 600, b + R(24, 500, 206, 76, "#fef3c7", 8, INK, 4) + mid(127, 552, "2D - flat", 40, INK, True))
def scan_photo():            # old photo -> flatbed scanner -> computer; one wide drawing and one tall one for phones
    def person(x, y, k, hair, top):
        return G(x, y, k, P("M-46 70 C-44 14 44 14 46 70 Z", top, INK, 3) + C(0, -12, 27, "#e8c39e", INK, 3) + P("M-28 -14 C-32 -50 32 -50 28 -14 C18 -30 -16 -34 -28 -14 Z", hair, "none", 0) + C(-9, -12, 3, INK, "none", 0) + C(9, -12, 3, INK, "none", 0) + P("M-10 1 Q0 10 10 1", s=INK, sw=3))
    family = person(-44, 6, 1, "#3f2a1a", "#8b6b45") + person(44, 6, 1, "#5b3a1e", "#a0815a") + person(0, 30, .72, "#4a2f17", "#6b4f31")
    old = R(-118, -96, 236, 192, "#fdf6e3", 4, INK, 4) + B(-102, -80, 204, 160, "#d9bc92") + family + "".join(P(d, "#3f3427", "none", 0) for d in ("M-118 -96 H-84 L-118 -62 Z", "M118 -96 H84 L118 -62 Z", "M-118 96 H-84 L-118 62 Z", "M118 96 H84 L118 62 Z"))
    lid = P("M-132 -4 L-112 -138 H112 L132 -4 Z", "#cbd5e1", INK, 4) + P("M-112 -18 L-98 -122 H98 L112 -18 Z", "#94a3b8", "none", 0)
    glass = P("M-134 -4 H134 L158 62 H-158 Z", "#e0f2fe", INK, 4) + f'<g transform="translate(0 28) scale(.5 .3)">{old}</g>' + P("M-146 40 H146", s="#22d3ee", sw=11) + P("M-146 40 H146", s="#ffffff", sw=4)
    scan = lid + glass + R(-166, 62, 332, 46, "#374151", 10, INK, 4) + C(130, 85, 9, "#22c55e", INK, 2) + R(-134, 78, 70, 14, "#94a3b8", 5, "none", 0)
    pc = R(-146, -118, 292, 200, "#1f2937", 12, INK, 4) + B(-132, -104, 264, 172, "#60a5fa") + G(0, -22, .65, old) + "".join(R(-90 + i*64, 42, 52, 20, "#ffffff", 5, INK, 2) for i in range(3)) + R(-16, 82, 32, 28, "#94a3b8", 0, INK, 3) + R(-70, 108, 140, 14, "#94a3b8", 6, INK, 3) + P("M-132 134 H112 L134 170 H-154 Z", "#cbd5e1", INK, 4) + P("M-124 144 H110 M-132 156 H118", s="#64748b", sw=5) + E(170, 154, 16, 24, "#374151", INK, 3)
    step = lambda x, y, n: C(x, y, 28, "#f97316", INK, 3) + mid(x, y + 12, str(n), 34, "#ffffff", True)
    words = lambda x, y, ls, s: "".join(mid(x, y + i*s*1.2, t, s, INK, True) for i, t in enumerate(ls))
    wave_ = lambda x, y: G(x, y, 1, P("M-52 0 q13 -34 26 0 t26 0 t26 0 t26 0", s=INK, sw=6))
    titles = (("Old photograph", "(analogue)"), ("Scanner turns it into", "digital data"), ("Stored, edited and", "copied on a computer"))
    b = "".join(step(x, 40, i + 1) + words(x, 108, titles[i], 32) for i, x in enumerate((190, 640, 1110)))
    b += G(190, 330, 1, old) + G(640, 340, 1, scan) + G(1102, 308, 1, pc)
    b += block(390, 336, 116, 96, "#7dd3fc") + wave_(382, 336) + block(880, 336, 130, 96, "#7dd3fc", "0110", 32) + words(390, 448, ("Analogue",), 30) + words(880, 448, ("Digital",), 30)
    save("scan-steps", 1300, 510, b)
    t = "".join(step(68, y, i + 1) + words(430, y - 8, titles[i], 40) for i, y in enumerate((60, 520, 1048)))
    t += G(400, 260, 1.15, old) + G(400, 762, 1.2, scan) + G(392, 1276, 1.2, pc)
    t += block(290, 435, 110, 100, "#7dd3fc", a=90) + words(510, 448, ("Analogue data",), 38) + block(290, 942, 110, 100, "#7dd3fc", a=90) + words(510, 955, ("Digital data",), 38)
    save("scan-steps-phone", 800, 1500, t)
def face_match():
    def face(x, tint):
        pts = [(-46, -66), (46, -66), (-66, -8), (66, -8), (-28, -10), (28, -10), (0, 24), (-26, 52), (26, 52), (0, 88)]; J = ((0, 1), (0, 2), (1, 3), (0, 4), (1, 5), (4, 5), (4, 6), (5, 6), (6, 7), (6, 8), (7, 8), (7, 9), (8, 9), (2, 7), (3, 8), (2, 4), (3, 5))
        f = P("M-120 176 C-118 122 -60 112 0 112 C60 112 118 122 120 176 Z", tint, INK, 4) + R(-24, 76, 48, 50, SKIN, 8, "none", 0) + P("M-70 -30 C-74 -130 74 -130 70 -30 C74 50 40 100 0 100 C-40 100 -74 50 -70 -30 Z", SKIN, INK, 4) + P("M-74 -24 C-96 -152 96 -152 74 -24 C62 -70 40 -80 0 -80 C-40 -80 -62 -70 -74 -24 Z", "#3f2a1a", INK, 3) + E(-28, -10, 11, 7, "#ffffff") + E(28, -10, 11, 7, "#ffffff") + C(-28, -10, 5, INK) + C(28, -10, 5, INK) + P("M-26 52 Q0 68 26 52", s="#9f1239", sw=6) + P("M0 -4 L-8 26 H6", s="#a16207", sw=3)
        return G(x, 236, 1.18, f + "".join(P(f"M{pts[a][0]} {pts[a][1]} L{pts[b][0]} {pts[b][1]}", s="#1d4ed8", sw=3) for a, b in J) + "".join(R(a - 5, b - 5, 10, 10, "#facc15", 0, "#1e3a8a", 2) for a, b in pts))
    b = B(0, 0, 800, 600, "#eef4fb") + R(24, 74, 330, 380, "#ffffff", 8, INK, 5) + R(446, 74, 330, 380, "#ffffff", 8, INK, 5) + face(189, "#0f766e") + face(611, "#7c3aed") + mid(189, 50, "Passport photo", 36, INK, True) + mid(611, 50, "Photo at airport", 36, INK, True) + C(400, 262, 38, "#ffffff", INK, 5) + mid(400, 280, "=", 56, INK, True)
    save("face-match", 800, 600, b + R(190, 484, 420, 88, "#bbf7d0", 14, "#15803d", 5) + mid(360, 542, "The faces match", 38, INK, True) + G(560, 528, .52, tick()))
def crt_flat():
    crt_ = P("M80 120 L128 104 V414 L80 398 Z", "#57534e", INK, 5) + P("M128 104 H190 L350 172 V352 L190 414 H128 Z", "#a8a29e", INK, 5) + "".join(P(f"M{214 + i*34} {168 + i*12} V{352 - i*12}", s="#57534e", sw=7) for i in range(4)) + P("M170 414 H250 L270 456 H150 Z", "#78716c", INK, 5)
    flat = P("M560 110 H590 V404 H560 Z", "#374151", INK, 5) + B(552, 116, 8, 282, "#38bdf8") + P("M590 250 L640 270 L650 440", s=INK, sw=20) + R(560, 436, 140, 20, "#374151", 6, INK, 4)
    dim = lambda a, b, t: ar((a + b)/2, 496, a, 496, "#b91c1c", 7, 20) + ar((a + b)/2, 496, b, 496, "#b91c1c", 7, 20) + mid((a + b)/2, 556, t, 40, INK, True)
    save("crt-and-flat", 800, 600, crt_ + flat + mid(214, 60, "CRT screen", 42, INK, True) + mid(610, 60, "Flat screen", 42, INK, True) + dim(76, 354, "Deep").replace("Deep", "Deep and heavy") + dim(546, 702, "Slim").replace("Slim", "Slim and light"))
def optical_mouse():         # the underside of an optical mouse, with its red light
    body = P("M400 40 C520 40 560 160 556 300 C552 450 500 540 400 540 C300 540 248 450 244 300 C240 160 280 40 400 40 Z", "#374151", INK, 7) + P("M400 40 C400 20 380 10 380 0", s=INK, sw=14)
    pads = "".join(E(x, y, 46, 13, "#9ca3af", INK, 3) for x, y in ((400, 86), (330, 490), (470, 490)))
    glow = "".join(C(400, 282, r, "#ef4444", "none", 0).replace("/>", f' opacity="{o}"/>') for r, o in ((112, .18), (88, .28), (66, .45)))
    lens = R(362, 226, 76, 112, "#1f2933", 34, INK, 5) + E(400, 272, 25, 32, "#fca5a5", "#dc2626", 6) + E(394, 262, 8, 12, "#ffffff", "none", 0)
    lab = T(20, 250, "Red light", 40, INK, True) + ar(206, 246, 352, 272, "#b91c1c", 8, 22) + T(604, 340, "Sensor", 40, INK, True) + T(604, 384, "sees the", 34) + T(604, 424, "reflection", 34) + C(400, 326, 7, "#93c5fd", "#ffffff", 2) + ar(596, 332, 418, 327, "#b91c1c", 8, 22)
    save("optical-mouse", 800, 600, body + pads + glow + lens + lab + mid(400, 584, "Underneath an optical mouse", 34, INK, True), "#f8fafc")

def photo_edit():            # the same photo before and after editing
    def view(i, x, sky, sea, sand, sun, dull):
        c = f'<clipPath id="e{i}"><rect x="{x}" y="110" width="356" height="300"/></clipPath><g clip-path="url(#e{i})">' + B(x, 110, 356, 300, sky) + C(x + 270, 180, 34, sun, "none", 0) + B(x, 270, 356, 70, sea) + P(f"M{x} 340 Q{x + 180} 310 {x + 356} 344 V410 H{x} Z", sand, "none", 0) + P(f"M{x + 60} 280 H{x + 170} L{x + 150} 306 H{x + 80} Z", dull[0], INK, 3) + P(f"M{x + 112} 280 V180 L{x + 164} 262 H{x + 112}", dull[1], INK, 3) + '</g>'
        return c + f'<rect x="{x}" y="110" width="356" height="300" fill="none" stroke="{INK}" stroke-width="5"/>'
    b = R(6, 6, 788, 588, "#e2e8f0", 14, INK, 5) + B(9, 9, 782, 56, "#6d28d9", 10) + T(30, 50, "Photo editor", 34, "#ffffff", True) + view(1, 30, "#8b98a5", "#66757f", "#a39c8c", "#b8b7a8", ("#6e5a52", "#b9bcc0")) + view(2, 414, "#38bdf8", "#0284c7", "#fcd34d", "#fef08a", ("#dc2626", "#ffffff"))
    b += mid(208, 98, "Before", 34, INK, True) + mid(592, 98, "After", 34, INK, True)
    for y, t, v in ((462, "Brightness", .7), (532, "Colour", .85)): b += T(40, y + 12, t, 34, INK, True) + P(f"M260 {y} H740", s="#94a3b8", sw=11) + P(f"M260 {y} H{260 + 480*v:.0f}", s="#6d28d9", sw=11) + C(round(260 + 480*v), y, 20, "#ffffff", "#6d28d9", 7)
    save("photo-edit", 800, 600, b)

if __name__ == "__main__":
    save("input-device", 1200, 390, io_flow("in"))
    for f in (burglar_sensor, devices, hand_rsi, key_types, pointers, click_icon, mouse_buttons, open_close, move_files, edit_image, remote_signals, driving_wheel_uses, game_screen, touch_layers, dimensions, map_2d, cartoon_2d, scan_photo, face_match, crt_flat, optical_mouse, photo_edit): f()
