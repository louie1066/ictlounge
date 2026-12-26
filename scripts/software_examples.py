"""Draws the Hardware and Software lesson's own pictures (no brand names, logos or third-party art):
11 square software examples, the input and output device sets, and the computer system diagram.
Reuses the small device drawings in computer_hardware_diagram.py and computer_system_types_diagram.py."""
from pathlib import Path
from computer_hardware_diagram import R, C, P, rep, keyboard, mouse, monitor, speakers, microphone, cpu, ram, hdd
from computer_system_types_diagram import webcam, scanner, printer, arrow

OUT = Path(__file__).resolve().parent.parent / "content/lessons/images"
FONT = 'font-family="Arial, Helvetica, sans-serif"'   # narrower than Verdana, so every label fits on all computers
INK = "#1f2937"
def T(x, y, text, size=24, fill=INK, bold=False, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{" font-weight=\"bold\"" if bold else ""}>{text}</text>'
def B(x, y, w, h, fill, r=0):   # plain block, no outline
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"/>'
def G(x, y, s, art):
    return f'<g transform="translate({x} {y}) scale({s})">{art}</g>'
def save(name, w, h, body):
    (OUT / f"hardware-and-software-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n{body}\n</svg>', encoding="utf-8")
def window(name, title, colour, body):
    """A square program window, 400 x 400: coloured title bar, then the picture (x 12 to 388, y 68 to 388)."""
    clip = '<clipPath id="w"><rect x="12" y="12" width="376" height="376" rx="16"/></clipPath>'
    dots = "".join(C(342 + i*17, 40, 5, "#ffffff", colour, 0) for i in range(3))
    save(name, 400, 400, f'{clip}<g clip-path="url(#w)">{B(12, 12, 376, 376, "#ffffff")}{B(12, 12, 376, 56, colour)}{T(28, 48, title, 23, "#ffffff", True)}{dots}{body}</g>'
         f'<rect x="12" y="12" width="376" height="376" rx="16" fill="none" stroke="{colour}" stroke-width="5"/>')

# ---------- Application software: one colour each ----------
def word():
    c = "#1d5f8a"
    tools = B(12, 68, 376, 46, "#dfe7ef") + T(34, 100, "B", 26, INK, True) + f'<text x="78" y="100" font-size="26" font-style="italic">I</text><text x="112" y="100" font-size="26" text-decoration="underline">U</text>'
    tools += "".join(P(f"M{180 + g*60} {82 + i*9} H{216 + g*60 - (i % 2)*10}", s=INK, sw=3) for g in range(3) for i in range(3))
    page = B(12, 114, 376, 280, "#cbd5e1") + B(52, 134, 296, 270, "#ffffff") + T(76, 182, "Dear Sam,", 27, INK, True)
    lines = "".join(P(f"M76 {216 + i*27} H{x}", s="#94a3b8", sw=7) for i, x in enumerate((322, 310, 326, 226)))
    window("word-processor", "Word processor", c, tools + page + lines + P("M240 284 V312", s=c, sw=4) + T(76, 358, "From Ali", 25))
def spreadsheet():
    c, x0, y0 = "#0f766e", 12, 122
    rows = [("Item", "Cost"), ("Pens", "3"), ("Books", "12"), ("Bag", "20"), ("Total", "35")]
    body = B(12, 68, 376, 54, "#e2e8f0") + B(24, 78, 352, 34, "#ffffff", 4) + T(36, 104, "= SUM(B2:B4)", 23)
    body += B(x0, y0, 376, 38, "#cbd5e1") + B(x0, y0, 44, 270, "#cbd5e1") + T(134, 150, "A", 22, INK, True, "middle") + T(299, 150, "B", 22, INK, True, "middle")
    body += B(56, 160, 332, 46, "#ccfbf1")
    for i, (a, b) in enumerate(rows):
        y = 160 + i*46
        body += T(34, y + 32, i + 1, 21, INK, True, "middle") + T(70, y + 32, a, 24, INK, i in (0, 4)) + T(374, y + 32, b, 24, INK, i in (0, 4), "end")
    body += "".join(P(f"M12 {160 + i*46} H388", s="#94a3b8") for i in range(6)) + P("M56 122 V390 M212 122 V390", s="#94a3b8")
    window("spreadsheet", "Spreadsheet", c, body + f'<rect x="213" y="344" width="174" height="43" fill="none" stroke="{c}" stroke-width="5"/>')
def image_editor():
    c = "#6d28d9"
    tools = B(12, 68, 62, 320, "#ddd6fe") + P("M30 92 L54 116 M30 116 L54 92", s=INK, sw=4) + P("M32 172 L52 146 L58 152 L38 176 L30 180 Z", "#ffffff", INK, 3)
    tools += f'<rect x="30" y="204" width="28" height="24" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="6 4"/>' + T(44, 278, "T", 30, INK, True, "middle") + C(44, 318, 13, "#ef4444") + C(44, 354, 13, "#facc15")
    pic = '<clipPath id="p"><rect x="98" y="96" width="266" height="206"/></clipPath><g clip-path="url(#p)">' + B(98, 96, 266, 206, "#7dd3fc") + C(306, 146, 26, "#facc15", "none", 0)
    pic += P("M70 310 L170 170 L250 310 Z", "#64748b", "none", 0) + P("M145 205 L170 170 L190 205 L178 200 L168 212 L158 200 Z", "#ffffff", "none", 0) + P("M190 310 L280 210 L390 310 Z", "#475569", "none", 0) + P("M90 290 Q180 250 370 286 V310 H90 Z", "#22c55e", "none", 0) + "</g>"
    frame = f'<rect x="98" y="96" width="266" height="206" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="10 6"/>' + "".join(R(x - 7, y - 7, 14, 14, "#ffffff", 0, INK, 3) for x in (98, 364) for y in (96, 302))
    sliders = "".join(P(f"M98 {334 + i*28} H364", s="#94a3b8", sw=6) + C(x, 334 + i*28, 11, c, "#ffffff", 3) for i, x in enumerate((270, 180)))
    window("image-editor", "Image editor", c, B(74, 68, 314, 320, "#f1f5f9") + tools + pic + frame + sliders)
def presentation():
    c = "#9d174d"
    thumb = lambda i: R(26, 84 + i*76, 78, 58, "#ffffff", 3, c if i == 0 else "#94a3b8", 5 if i == 0 else 2) + P(f"M36 {100 + i*76} H{80 - i*8}", s=INK, sw=5) + P(f"M36 {116 + i*76} H70 M36 {128 + i*76} H64", s="#94a3b8", sw=4)
    slide = R(134, 92, 238, 190, "#ffffff", 4, "#94a3b8", 2) + B(134, 92, 238, 50, "#fbcfe8") + T(253, 126, "Our planet", 25, INK, True, "middle")
    globe = C(312, 212, 44, "#38bdf8") + P("M284 190 Q300 172 316 182 Q322 200 304 206 Q296 222 284 214 Z", "#22c55e", "none", 0) + P("M322 214 Q344 206 348 222 Q340 246 326 244 Q314 230 322 214 Z", "#22c55e", "none", 0)
    points = "".join(C(154, 174 + i*32, 5, c, "none", 0) + P(f"M170 {174 + i*32} H{250 - i*10}", s="#64748b", sw=6) for i in range(3))
    play = B(134, 304, 238, 60, "#fce7f3", 8) + P("M170 318 L194 334 L170 350 Z", c, "none", 0) + T(212, 343, "Slide 1 of 4", 22)
    window("presentation", "Presentation", c, B(12, 68, 106, 320, "#e2e8f0") + "".join(thumb(i) for i in range(4)) + slide + globe + points + play)
def database():
    c = "#4338ca"
    body = B(12, 68, 376, 66, "#e0e7ff") + R(28, 82, 344, 38, "#ffffff", 19, c, 3) + C(52, 99, 8, "none", INK, 3) + P("M58 105 L65 112", s=INK, sw=4) + T(78, 110, "Class = 9A", 23)
    body += B(12, 134, 376, 48, c) + T(30, 167, "ID", 23, "#ffffff", True) + T(98, 167, "Name", 23, "#ffffff", True) + T(262, 167, "Class", 23, "#ffffff", True)
    for i, (n, k) in enumerate((("Amy", "9A"), ("Ben", "9B"), ("Cara", "9A"), ("Dev", "9C"))):
        y = 182 + i*52
        body += (B(12, y, 376, 52, "#fef08a") if k == "9A" else "") + T(34, y + 35, i + 1, 24) + T(98, y + 35, n, 24, INK, k == "9A") + T(262, y + 35, k, 24, INK, k == "9A") + P(f"M12 {y + 52} H388", s="#94a3b8")
    window("database", "Database", c, body + P("M82 182 V390 M246 182 V390", s="#94a3b8"))

# ---------- System software: all navy, so the two sets are easy to tell apart ----------
NAVY = "#1e3a5f"
def operating_system():
    folder = lambda x, y: P(f"M{x} {y} h16 l7 8 h25 v32 h-48 Z", "#fbbf24", "#92400e", 2)
    body = B(12, 68, 376, 320, "#7dd3fc") + P("M12 300 Q110 220 210 290 T388 260 V390 H12 Z", "#38bdf8", "none", 0) + folder(34, 88) + folder(34, 154) + P("M38 222 h26 l14 14 v36 h-40 Z", "#ffffff", INK, 2)
    body += R(120, 92, 244, 196, "#ffffff", 8, NAVY, 3) + B(121.5, 93.5, 241, 32, "#cbd5e1", 6) + P("M338 102 L350 116 M350 102 L338 116", s=INK, sw=3) + T(134, 117, "My files", 20, INK, True)
    body += "".join(folder(144 + i*72, 150) for i in range(3)) + "".join(P(f"M{146 + i*72} 206 H{190 + i*72}", s="#94a3b8", sw=5) for i in range(3)) + "".join(P(f"M144 {236 + i*24} H{330 - i*60}", s="#94a3b8", sw=6) for i in range(2))
    bar = B(12, 334, 376, 56, "#0f2740") + C(44, 361, 16, "#38bdf8", "#ffffff", 3) + "".join(R(80 + i*46, 345, 32, 32, f, 6, "#ffffff", 2) for i, f in enumerate(("#fbbf24", "#22c55e", "#f472b6"))) + T(372, 369, "09:41", 22, "#ffffff", True, "end")
    window("operating-system", "Operating system", NAVY, body + bar + P("M250 176 L250 212 L259 204 L266 219 L273 216 L266 201 L278 200 Z", "#ffffff", INK, 2.5))
def junk_cleaner():
    body = ""
    for i, (n, s) in enumerate((("Temporary files", "0.9 GB"), ("Old web pages", "1.1 GB"), ("Deleted files", "0.4 GB"))):
        y = 84 + i*66
        body += B(26, y, 348, 56, "#f1f5f9", 8) + R(38, y + 15, 26, 26, "#22c55e", 5, "#166534", 2) + P(f"M44 {y + 28} L50 {y + 34} L59 {y + 21}", s="#ffffff", sw=4) + T(76, y + 25, n, 19, INK, True) + T(76, y + 47, s, 18)
    body += P("M286 100 h40 l-5 32 h-30 Z M280 100 h52 M298 94 h16", "#cbd5e1", INK, 3)
    window("junk-cleaner", "Junk cleaner", NAVY, body + B(26, 296, 348, 72, "#15803d", 12) + T(200, 341, "Clean up 2.4 GB", 26, "#ffffff", True, "middle"))
def defragment():
    # The same blocks in both halves: 9 blue, 8 orange, 7 green and 6 free (30 in all).
    before = "bogf bgob fogb obfg obgb fogb ofbo gf".replace(" ", "")
    before = before[:30]
    after = "".join(sorted(before, key="bogf".index))
    col = {"b": "#2563eb", "o": "#f97316", "g": "#16a34a", "f": "#e2e8f0"}
    grid = lambda s, y: "".join(R(30 + (i % 10)*34.4, y + (i // 10)*30, 30, 26, col[k], 4, "#64748b", 1) for i, k in enumerate(s))
    body = T(30, 100, "Before", 23, INK, True) + grid(before, 110) + T(30, 266, "After", 23, INK, True) + grid(after, 276) + arrow(200, 206, 200, 246)
    window("defragment", "Defragment software", NAVY, body)
def antivirus():
    shield = P("M200 84 C230 106 262 112 290 112 C292 196 262 250 200 280 C138 250 108 196 110 112 C138 112 170 106 200 84 Z", "#16a34a", "#14532d", 6) + P("M158 180 L188 212 L246 146", s="#ffffff", sw=18)
    bug = '<g transform="translate({} {})">' + P("M-22 -14 L-34 -22 M-24 0 H-38 M-22 14 L-34 22 M22 -14 L34 -22 M24 0 H38 M22 14 L34 22 M-8 -22 L-14 -34 M8 -22 L14 -34", s=INK, sw=4) + '<ellipse rx="22" ry="26" fill="#ef4444" stroke="#1f2937" stroke-width="3"/>' + C(-8, -8, 4, INK, "none", 0) + C(8, -8, 4, INK, "none", 0) + P("M-36 -36 L36 36", s="#b91c1c", sw=8) + "</g>"
    window("antivirus", "Antivirus", NAVY, B(12, 68, 376, 320, "#f0fdf4") + shield + bug.format(62, 236) + bug.format(338, 236) + B(26, 306, 348, 64, "#dcfce7", 12) + T(200, 346, "No viruses found", 25, "#14532d", True, "middle"))
def firewall():
    bricks = "".join(R(168 + (0 if r % 2 else -16) + c*34, 84 + r*28, 32, 26, "#dc2626", 2, "#7f1d1d", 2) for r in range(8) for c in range(2 if r % 2 else 3))
    wall = '<clipPath id="b"><rect x="164" y="84" width="72" height="224"/></clipPath><g clip-path="url(#b)">' + bricks + "</g>"
    globe = C(72, 194, 42, "#bae6fd", INK, 3) + P("M30 194 H114 M72 152 V236 M72 152 Q34 194 72 236 M72 152 Q110 194 72 236", s=INK, sw=2.5)
    red = P("M96 118 H140", s="#b91c1c", sw=8) + P("M140 102 L164 118 L140 134 Z", "#b91c1c", "none", 0)
    green = B(160, 262, 80, 26, "#ffffff") + P("M96 275 H272", s="#15803d", sw=8) + P("M270 259 L296 275 L270 291 Z", "#15803d", "none", 0)
    cross = C(66, 112, 21, "#fee2e2", "#b91c1c", 4) + P("M57 103 L75 121 M75 103 L57 121", s="#b91c1c", sw=6)
    tick = C(66, 276, 21, "#dcfce7", "#15803d", 4) + P("M56 276 L64 284 L77 267", s="#15803d", sw=6)
    window("firewall", "Firewall", NAVY, wall + globe + red + green + cross + tick + G(312, 186, .82, monitor()) + T(76, 354, "Internet", 22, INK, True, "middle") + T(312, 354, "Computer", 22, INK, True, "middle"))
def device_drivers():
    box = lambda y, t, f, s: R(60, y, 280, 54, f, 10, s, 4) + T(200, y + 36, t, 24, INK, True, "middle")
    pair = lambda y: arrow(170, y, 170, y + 34) + arrow(230, y + 34, 230, y)
    body = box(84, "Operating system", "#dbe7f7", "#2b5797") + pair(142) + box(180, "Device driver", "#fde68a", "#b45309") + pair(238)
    window("device-drivers", "Device drivers", NAVY, body + B(26, 278, 348, 100, "#f1f5f9", 10) + G(86, 328, .62, printer()) + G(200, 328, .66, mouse()) + G(314, 328, .62, keyboard()))

# ---------- Device sets and the computer system diagram ----------
def joystick():
    return R(-46, 20, 92, 30, "#1f2933", 9) + P("M0 22 V-20", s="#6b7280", sw=11) + C(0, -32, 18, "#dc2626") + C(28, 32, 6, "#facc15") + C(-28, 32, 6, "#60a5fa")
def headphones():
    return P("M-42 8 C-42 -62 42 -62 42 8", s="#374151", sw=10) + R(-56, 0, 26, 46, "#1f2933", 10) + R(30, 0, 26, 46, "#1f2933", 10)
def projector():
    return R(-70, -24, 140, 54, "#6b7280", 9) + C(34, 3, 22, "#1f2933") + C(34, 3, 12, "#93c5fd") + rep(4, lambda i: P(f"M-54 {-10 + i*9} H-14", s="#1f2933", sw=3)) + R(-56, 30, 18, 9, "#1f2933", 2) + R(38, 30, 18, 9, "#1f2933", 2)
def device_set(name, fill, items):
    body = B(0, 0, 800, 600, fill)
    for i, (art, label) in enumerate(items):
        row, n = i // 3, len(items)
        x = 140 + (i % 3)*260 + (130 if row == 1 and n == 5 else 0)
        body += B(x - 122, 16 + row*290, 244, 278, "#ffffff", 16) + G(x, 132 + row*290, 1.4, art()) + T(x, 264 + row*290, label, 33, INK, True, "middle")
    save(name, 800, 600, body)
def system_diagram():
    box = lambda x, y, t, f, s: R(x, y, 300, 236, f, 14, s, 4) + T(x + 150, y + 42, t, 27, INK, True, "middle")
    body = B(0, 0, 1060, 580, "#ffffff")
    body += box(12, 14, "INPUT", "#dbe7f7", "#2b5797") + G(96, 150, .86, keyboard()) + G(238, 150, 1.05, mouse())
    body += box(380, 14, "PROCESSING", "#cde8c4", "#2e7d32") + G(530, 140, 1.25, cpu()) + T(530, 238, "CPU", 22, INK, False, "middle")
    body += box(748, 14, "OUTPUT", "#f8cda4", "#b45309") + G(828, 150, .9, monitor()) + G(970, 150, .95, speakers())
    body += box(380, 330, "MEMORY / STORAGE", "#fde68a", "#b45309") + G(462, 448, .92, ram()) + G(614, 448, 1.05, hdd()) + T(462, 540, "RAM", 22, INK, False, "middle") + T(614, 540, "Hard disk", 22, INK, False, "middle")
    labels = [(162, 278, "Keyboard and mouse"), (898, 278, "Monitor and speakers")]
    body += "".join(T(x, y, t, 22, INK, False, "middle") for x, y, t in labels)
    save("system-diagram", 1060, 580, body + arrow(318, 132, 376, 132) + arrow(686, 132, 744, 132) + arrow(500, 256, 500, 324) + arrow(560, 324, 560, 256))

if __name__ == "__main__":
    for draw in (word, spreadsheet, image_editor, presentation, database, operating_system, junk_cleaner, defragment, antivirus, firewall, device_drivers, system_diagram):
        draw()
    device_set("input-devices", "#dbe7f7", [(keyboard, "Keyboard"), (mouse, "Mouse"), (joystick, "Joystick"), (scanner, "Scanner"), (webcam, "Webcam"), (microphone, "Microphone")])
    device_set("output-devices", "#f8cda4", [(monitor, "Monitor"), (printer, "Printer"), (speakers, "Speakers"), (headphones, "Headphones"), (projector, "Projector")])
