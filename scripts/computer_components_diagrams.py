"""Draws the Computer Components lesson's own pictures (no brand names, logos or third-party art).
Reuses the small device drawings in the other three scripts. Run: python3 scripts/computer_components_diagrams.py"""
from computer_hardware_diagram import R, C, P, rep, keyboard, mouse, monitor, speakers, microphone, cpu, ram, hdd, stick, motherboard, graphics, sound
from computer_system_types_diagram import webcam, scanner, printer, tower, arrow
from software_examples import T, B, G, OUT, FONT, INK

def save(name, w, h, body):
    (OUT / f"computer-components-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n{body}\n</svg>\n', encoding="utf-8")
def mid(x, y, text, size=24, fill=INK, bold=False):
    return T(x, y, text, size, fill, bold, "middle")
def big(x1, y1, x2, y2, col="#1f2933"):   # thick arrow, straight across or straight down
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1); bx, by = x2 - dx*20, y2 - dy*20
    return P(f"M{x1} {y1} L{bx} {by}", s=col, sw=9) + P(f"M{x2} {y2} L{bx - dy*15} {by - dx*15} L{bx + dy*15} {by + dx*15} Z", col, "none", 0)

# ---------- Small drawings the other scripts do not have ----------
def rom():      # a chip with metal legs on both sides
    legs = rep(7, lambda i: R(-55 + i*17, -40, 8, 80, "#d1d5db", 1, "#6b7280", 1))
    return legs + R(-66, -27, 132, 54, "#111827", 4) + C(-54, 0, 6, "#4b5563", "none", 0) + mid(8, 9, "ROM", 26, "#ffffff", True)
def gamepad():
    body = P("M-40 -32 H40 C66 -32 78 6 74 32 C70 52 50 48 38 24 H-38 C-50 48 -70 52 -74 32 C-78 6 -66 -32 -40 -32 Z", "#374151")
    return body + P("M-40 -20 V8 M-54 -6 H-26", s="#d1d5db", sw=9) + C(30, -6, 6, "#60a5fa") + C(54, -6, 6, "#ef4444") + C(42, -18, 6, "#facc15") + C(42, 6, 6, "#22c55e")
def screen(inside=""):
    return R(-120, -92, 240, 152, "#1f2933", 8) + R(-110, -82, 220, 132, "#0b1220" if not inside else "#e2e8f0", 2) + inside + R(-14, 60, 28, 22, "#6b7280") + R(-56, 80, 112, 12, "#6b7280", 3)

# ---------- 1. System bus ----------
def system_bus():
    tile = lambda x, y, art, s, label, fill: B(x - 118, y, 236, 176, fill, 14) + G(x, y + 74, s, art()) + mid(x, y + 164, label, 28, INK, True)
    body = B(0, 0, 800, 600, "#ffffff")
    for x, art, s, label in ((136, ram, 1.1, "RAM"), (400, cpu, 1.15, "CPU"), (664, rom, 1.1, "ROM")): body += tile(x, 12, art, s, label, "#cde8c4")
    for x, art, s, label in ((136, hdd, 1, "Hard disk"), (400, graphics, 1.1, "Graphics card"), (664, sound, 1.1, "Sound card")): body += tile(x, 412, art, s, label, "#dbe7f7")
    body += B(18, 264, 764, 72, "#1d4ed8", 12) + mid(400, 312, "SYSTEM BUS", 38, "#ffffff", True)
    for x in (136, 400, 664):
        body += arrow(x - 16, 194, x - 16, 258) + arrow(x + 16, 258, x + 16, 194) + arrow(x - 16, 342, x - 16, 406) + arrow(x + 16, 406, x + 16, 342)
    save("system-bus", 800, 600, body)

# ---------- 2. Binary into characters ----------
def binary_text():
    body = B(0, 0, 800, 600, "#ffffff")
    for i, ch in enumerate("cat"):
        x = 140 + i*260
        body += B(x - 118, 14, 236, 104, "#dbe7f7", 12) + mid(x, 54, "Binary", 26) + mid(x, 100, f"{ord(ch):08b}", 40, "#1d4ed8", True)
        body += big(x, 126, x, 196) + big(x, 378, x, 436)
        body += B(x - 118, 444, 236, 142, "#cde8c4", 12) + mid(x, 480, "Character", 26) + mid(x, 562, ch, 84, "#14532d", True)
    body += B(22, 204, 756, 166, "#f1f5f9", 14) + G(120, 287, 1.35, cpu()) + T(214, 276, "The CPU works out", 36, INK, True) + T(214, 322, "which character each", 32) + T(214, 358, "binary number stands for", 32)
    save("binary-to-text", 800, 600, body)

# ---------- 3. Pixels ----------
ROCKET = ["......RR......", ".....RRRR.....", "....WWWWWW....", "....WWBBWW....", "....WWBBWW....", "....WWWWWW....", "..RRWWWWWWRR..", ".RRRWWWWWWRRR.", ".RR.GGGGGG.RR.", ".....YYYY.....", "......YY......"]
COL = {"R": "#ef4444", "W": "#f1f5f9", "B": "#38bdf8", "G": "#94a3b8", "Y": "#facc15", ".": "#0f172a"}
def pixels():
    px = lambda x, y, s, gap: "".join(B(x + c*s, y + r*s, s - gap, s - gap, COL[v]) for r, row in enumerate(ROCKET) for c, v in enumerate(row))
    body = B(0, 0, 800, 600, "#ffffff") + R(12, 150, 236, 180, "#1f2933", 8) + B(24, 162, 212, 156, "#0f172a") + px(74, 184, 8, 0) + R(116, 330, 28, 30, "#6b7280") + R(72, 358, 116, 12, "#6b7280", 3)
    body += mid(130, 412, "Picture on", 28, INK, True) + mid(130, 446, "the screen", 28, INK, True)
    body += P("M186 184 L292 40 M186 272 L292 434", s="#1d4ed8", sw=3) + B(290, 38, 502, 398, "#334155") + px(297, 45, 35, 2)
    save("pixels", 800, 600, body + mid(539, 490, "Zoomed in: each square is one pixel.", 28, INK, True) + mid(539, 532, "The CPU works out its colour.", 28))

# ---------- 4. Single-core and multi-core ----------
def cores():
    chip = lambda x, n: R(x - 150, 84, 300, 300, "#15803d", 10, INK, 3) + rep(9, lambda i: C(x - 128 + i*32, 98, 5, "#d4a017", "none", 0) + C(x - 128 + i*32, 370, 5, "#d4a017", "none", 0)) + (
        R(x - 110, 124, 220, 220, "#111827", 8) + mid(x, 246, "Core 1", 40, "#ffffff", True) if n == 1 else
        "".join(R(x - 120 + (i % 2)*124, 114 + (i//2)*124, 116, 116, "#111827", 8) + mid(x - 62 + (i % 2)*124, 181 + (i//2)*124, f"Core {i+1}", 28, "#ffffff", True) for i in range(4)))
    body = B(0, 0, 1000, 500, "#ffffff") + B(10, 10, 480, 480, "#dbe7f7", 16) + B(510, 10, 480, 480, "#cde8c4", 16)
    body += mid(250, 60, "Single-core CPU", 36, INK, True) + mid(750, 60, "Multi-core CPU (4 cores)", 36, INK, True) + chip(250, 1) + chip(750, 4)
    save("single-multi-core", 1000, 500, body + mid(250, 430, "One core works on", 30) + mid(250, 466, "one instruction at a time", 30) + mid(750, 430, "Four cores can work on", 30) + mid(750, 466, "four instructions at a time", 30))

# ---------- 5. CPU speeds: chips running a race ----------
def runner(face):
    legs = P("M-14 44 L-34 66 L-58 60 M16 44 L34 62 L24 88 L40 88", s=INK, sw=8) + P("M-44 0 L-66 16 L-58 34 M44 0 L66 -8 L74 -26", s=INK, sw=7)
    return legs + R(-46, -46, 92, 92, "#15803d", 6) + R(-34, -34, 68, 68, face, 5) + C(-8, -8, 6, INK, "none", 0) + C(16, -8, 6, INK, "none", 0) + P("M-10 10 Q6 24 20 10", s=INK, sw=5)
def speeds():
    body = B(0, 0, 1000, 480, "#ffffff")
    for i, (ghz, x, face) in enumerate(((1, 360, "#fca5a5"), (2, 560, "#fde68a"), (3, 760, "#86efac"))):
        y = 12 + i*154
        body += B(10, y, 980, 146, "#c2410c", 6) + B(10, y, 170, 146, "#7c2d12", 6) + mid(95, y + 88, f"{ghz} GHz", 38, "#ffffff", True)
        body += "".join(P(f"M{x - 180 - k*14} {y + 44 + k*28} H{x - 96}", s="#ffffff", sw=5) for k in range(i + 1)) + G(x, y + 60, .86, runner(face))
    flag = "".join(B(908 + c*18, 12 + r*18.17, 18, 18.2, INK if (r + c) % 2 else "#ffffff") for r in range(25) for c in range(2))
    save("cpu-speeds", 1000, 480, body + flag)

# ---------- 6. RAM is volatile ----------
def volatile():
    page = B(-54, -76, 108, 122, "#ffffff") + rep(6, lambda i: P(f"M-42 {-60 + i*18} H{40 - (i % 3)*14}", s="#64748b", sw=5))
    plug = R(-70, -84, 90, 112, "#f1f5f9", 8, INK, 3) + C(-38, -30, 6, INK) + C(-12, -30, 6, INK) + R(46, -8, 52, 48, INK, 8) + P("M46 4 H30 M46 28 H30", s="#9ca3af", sw=7) + P("M98 16 C130 16 128 66 80 70 H-40", s=INK, sw=8)
    body = B(0, 0, 1000, 460, "#ffffff")
    for x, fill, art, lines in ((165, "#cde8c4", screen(page), ("The unsaved", "document is", "held in RAM")), (500, "#fde68a", plug, ("The computer is", "turned off or", "loses power")), (835, "#fecaca", screen(), ("RAM is wiped,", "so the document", "is gone"))):
        body += B(x - 155, 10, 310, 440, fill, 16) + G(x, 168, 1.1, art) + "".join(mid(x, 332 + j*42, t, 34, INK, True) for j, t in enumerate(lines))
    save("volatile-ram", 1000, 460, body + "".join(P(f"M{x} 150 L{x+30} 176 L{x} 202 Z", INK, "#ffffff", 4) for x in (318, 653)))

# ---------- 7. Boot program ----------
def boot():
    lines = [("Starting the computer...", "#ffffff"), ("CPU ................ found", "#86efac"), ("RAM ................ 8 GB OK", "#86efac"), ("Keyboard ........... found", "#86efac"), ("Hard disk .......... found", "#86efac"), ("Loading the operating system", "#fde68a"), ("Please wait _", "#ffffff")]
    body = B(0, 0, 800, 600, "#1f2933", 18) + B(26, 26, 748, 548, "#0b1220", 6)
    save("boot-screen", 800, 600, body + "".join(f'<text x="54" y="{98 + i*72}" font-family="Consolas, Menlo, \'Courier New\', monospace" font-size="38" textLength="{len(t)*24}" lengthAdjust="spacingAndGlyphs" fill="{c}" xml:space="preserve">{t}</text>' for i, (t, c) in enumerate(lines)))

# ---------- 8. Graphics settings ----------
def settings():
    c = "#6d28d9"
    body = B(12, 12, 776, 576, "#f8fafc", 14) + R(12, 12, 776, 74, c, 14, "none", 0) + B(12, 60, 776, 26, c) + T(40, 62, "Graphics settings", 38, "#ffffff", True)
    for i, (name, v) in enumerate((("Brightness", .7), ("Contrast", .5), ("Colour", .85))):
        y = 140 + i*96
        body += T(44, y + 12, name, 34, INK, True) + P(f"M270 {y} H640", s="#94a3b8", sw=12) + P(f"M270 {y} H{270 + 370*v}", s=c, sw=12) + C(270 + 370*v, y, 21, "#ffffff", c, 7) + T(756, y + 12, f"{v:.0%}", 32, INK, False, "end")
    body += T(44, 440, "Resolution", 34, INK, True) + R(270, 398, 486, 62, "#ffffff", 8, "#64748b", 3) + T(292, 440, "1920 x 1080 pixels", 34) + P("M706 420 L722 438 L738 420", s=INK, sw=6)
    save("graphics-settings", 800, 600, body + B(560, 496, 196, 66, c, 10) + mid(658, 541, "Apply", 34, "#ffffff", True) + R(12, 12, 776, 576, "none", 14, c, 5))

# ---------- 9. Display plugs, seen from the front ----------
def plugs():
    pins = lambda n, x, y, gap, col="#d4a017", r=4: rep(n, lambda i: C(x + i*gap, y, r, col, INK, 1))
    screw = lambda x: C(x, 0, 14, "#9ca3af", INK, 2) + P(f"M{x-8} 0 H{x+8}", s=INK, sw=3)
    vga = R(-150, -52, 300, 104, "#1d4ed8", 14, INK, 3) + P("M-84 -34 H84 Q98 -34 94 -20 L82 24 Q78 34 66 34 H-66 Q-78 34 -82 24 L-94 -20 Q-98 -34 -84 -34 Z", "#e5e7eb", INK, 3) + pins(5, -60, -18, 28) + pins(5, -52, 1, 26) + pins(5, -60, 20, 28) + screw(-122) + screw(122)
    dvi = R(-164, -52, 328, 104, "#f1f5f9", 14, INK, 3) + R(-112, -34, 224, 68, "#d1d5db", 9, INK, 3) + "".join(pins(8, -92, y, 18) for y in (-18, 0, 18)) + R(64, -5, 34, 8, "#d4a017", 1, INK, 1) + screw(-138) + screw(138)
    hdmi = R(-110, -50, 220, 100, "#1f2933", 16, INK, 3) + P("M-76 -28 H76 V6 L56 26 H-56 L-76 6 Z", "#e5e7eb", "#ffffff", 3) + R(-54, -9, 108, 12, "#111827", 1) + rep(9, lambda i: R(-47 + i*11, -9, 5, 4, "#d4a017", 0, "none", 0))
    dp = R(-110, -50, 220, 100, "#1f2933", 16, INK, 3) + P("M-76 -28 H76 V26 H-56 L-76 6 Z", "#e5e7eb", "#ffffff", 3) + R(-56, -7, 112, 12, "#111827", 1) + rep(10, lambda i: R(-50 + i*10.5, -7, 5, 4, "#d4a017", 0, "none", 0))
    body = B(0, 0, 800, 600, "#ffffff")
    for x, y, art, name in ((205, 14, vga, "VGA"), (595, 14, dvi, "DVI"), (205, 308, hdmi, "HDMI"), (595, 308, dp, "DisplayPort")):
        body += B(x - 187, y, 374, 278, "#f1f5f9", 14) + G(x, y + 112, 1.08, art) + mid(x, y + 242, name, 42, INK, True)
    save("display-plugs", 800, 600, body)

# ---------- 10. Speakers plugged into a sound card ----------
def sound_speakers():
    body = B(0, 0, 800, 600, "#ffffff") + B(12, 12, 776, 576, "#f8fafc", 16) + G(505, 180, 2.7, sound()) + G(190, 420, 2, speakers())
    # the green socket of the sound card is at 505 - 62*2.7, 180 + 14*2.7
    x, y = 337.6, 217.8
    body += P(f"M306 470 C390 470 376 372 316 330 C250 290 200 {y + 20} 236 {y} H{x - 52}", s=INK, sw=8) + R(x - 56, y - 13, 40, 26, "#4ade80", 5, INK, 3) + R(x - 16, y - 6, 18, 12, "#d1d5db", 1)
    body += mid(560, 330, "Sound card", 38, INK, True) + mid(190, 572, "Speakers", 38, INK, True)
    save("speakers-plugged-in", 800, 600, body + mid(592, 450, "The speaker plug goes", 30) + mid(592, 490, "into the green socket", 30))

# ---------- 11. Peripherals around the essential system ----------
def peripherals():
    body = B(0, 0, 1000, 600, "#ffffff") + B(10, 10, 320, 580, "#dbe7f7", 16) + B(400, 150, 220, 300, "#cde8c4", 16) + B(690, 10, 300, 580, "#f8cda4", 16)
    body += mid(170, 54, "INPUT DEVICES", 30, INK, True) + mid(840, 54, "OUTPUT DEVICES", 30, INK, True)
    for i, (art, name) in enumerate(((microphone, "Microphone"), (scanner, "Scanner"), (gamepad, "Game pad"), (webcam, "Webcam"))):
        y = 124 + i*128; body += G(82, y, .8, art()) + T(158, y + 10, name, 29, INK, True)
    for i, (art, name) in enumerate(((speakers, "Speakers"), (printer, "Printer"))):
        y = 200 + i*200; body += G(768, y, 1.0, art()) + T(852, y + 10, name, 29, INK, True)
    body += mid(510, 200, "The essential", 31, INK, True) + mid(510, 236, "system", 31, INK, True) + G(442, 338, .95, tower()) + G(545, 342, .95, monitor())
    save("peripherals-diagram", 1000, 600, body + big(334, 300, 396, 300) + big(624, 300, 686, 300))

# ---------- 12 to 14. Sets of parts ----------
def part_set(name, fill, items, cols=3):
    rows = (len(items) + cols - 1)//cols; h = 14 + rows*290; body = B(0, 0, 800, h, fill, 12)
    for i, (art, label, s) in enumerate(items):
        r = i//cols; n = min(cols, len(items) - r*cols); x = 400 + (i % cols - (n - 1)/2)*260
        body += B(x - 122, 14 + r*290, 244, 276, "#ffffff", 16) + G(x, 128 + r*290, s, art())
        for j, t in enumerate(label): body += mid(x, 264 + r*290 - (len(label) - 1 - j)*34, t, 31, INK, True)
    save(name, 800, h, body)

def part_set_wide(name, fill, items):   # seven or eight parts, four in the top row, in the 4:3 shape used for picture rows
    body = B(0, 0, 1060, 795, fill, 12)
    for i, (art, label, s) in enumerate(items):
        r = i//4; n = min(4, len(items) - r*4); x = 530 + (i % 4 - (n - 1)/2)*260; y = 14 + r*390
        body += B(x - 122, y, 244, 376, "#ffffff", 16) + G(x, y + 150, s, art())
        for j, t in enumerate(label): body += mid(x, y + 344 - (len(label) - 1 - j)*38, t, 33, INK, True)
    save(name, 1060, 795, body)

if __name__ == "__main__":
    for draw in (system_bus, binary_text, pixels, cores, speeds, volatile, boot, settings, plugs, sound_speakers, peripherals): draw()
    part_set("peripherals", "#dbe7f7", [(keyboard, ["Keyboard"], 1.4), (mouse, ["Mouse"], 1.4), (webcam, ["Webcam"], 1.4), (scanner, ["Scanner"], 1.4), (printer, ["Printer"], 1.4), (speakers, ["Speakers"], 1.4)])
    part_set_wide("essential-hardware-2", "#cde8c4", [(motherboard, ["Motherboard"], 1.4), (cpu, ["CPU"], 1.5), (ram, ["RAM"], 1.4), (rom, ["ROM"], 1.4), (hdd, ["Secondary", "storage"], 1.1), (monitor, ["Screen"], 1.4), (graphics, ["Graphics card"], 1.4)])
    part_set("non-essential-hardware", "#f8cda4", [(sound, ["Sound card"], 1.4), (stick, ["Memory stick"], 1.4), (speakers, ["Speakers"], 1.4), (printer, ["Printer"], 1.4), (microphone, ["Microphone"], 1.4), (scanner, ["Scanner"], 1.4)])
