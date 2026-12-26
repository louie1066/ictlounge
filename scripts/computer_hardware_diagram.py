"""Draws content/lessons/images/computer-systems-hardware-diagram.svg (our own artwork, no third-party pictures)."""
from pathlib import Path

def R(x, y, w, h, fill, r=3, s="#1f2933", sw=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{s}" stroke-width="{sw}"/>'
def C(x, y, r, fill, s="#1f2933", sw=1.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{s}" stroke-width="{sw}"/>'
def P(d, fill="none", s="#1f2933", sw=1.5):
    return f'<path d="{d}" fill="{fill}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def rep(n, f):
    return "".join(f(i) for i in range(n))

# Each drawing is centred on 0,0 and fits about 150 x 110.
def keyboard():
    keys = rep(4, lambda r: rep(12, lambda c: R(-70 + c*11.6, -24 + r*11, 9.6, 9, "#4b5563", 1.5, "#111827", .8)))
    return R(-76, -30, 152, 62, "#1f2933", 6) + keys + R(-36, 21, 72, 8, "#4b5563", 1.5, "#111827", .8)
def cpu():
    pins = rep(9, lambda r: rep(9, lambda c: C(-32 + c*8, -32 + r*8, 1.8, "#d4a017", "none", 0)))
    return R(-46, -46, 92, 92, "#15803d", 4) + R(-38, -38, 76, 76, "#166534", 2, "#86efac", 1) + pins
def hdd():
    return (R(-44, -54, 88, 108, "#374151", 7) + C(0, -10, 38, "#d1d5db") + C(0, -10, 11, "#9ca3af") + C(0, -10, 3, "#374151")
            + P("M28 40 L6 6", s="#6b7280", sw=7) + C(28, 40, 9, "#9ca3af") + C(-35, -45, 3, "#9ca3af") + C(35, -45, 3, "#9ca3af") + C(-35, 45, 3, "#9ca3af"))
def monitor():
    return (R(-70, -52, 140, 86, "#1f2933", 5) + R(-64, -46, 128, 74, "#60a5fa", 1) + P("M-64 14 Q-20 -14 20 6 T64 0 L64 28 L-64 28 Z", "#22c55e", "none", 0)
            + R(-8, 34, 16, 14, "#6b7280") + R(-34, 46, 68, 8, "#6b7280"))
def motherboard():
    return (R(-64, -52, 128, 104, "#7f1d1d", 4) + R(-44, -40, 40, 40, "#d1d5db") + R(-36, -32, 24, 24, "#9ca3af")
            + rep(4, lambda i: R(10 + i*11, -44, 6, 52, "#111827", 1)) + rep(3, lambda i: R(-48, 10 + i*13, 82, 7, "#e5e7eb", 1))
            + R(42, 16, 16, 26, "#111827") + rep(4, lambda i: C(-55, -40 + i*14, 4, "#d4a017")) + R(-72, -34, 8, 40, "#9ca3af", 1))
def graphics():
    fan = C(12, -2, 26, "#374151") + rep(8, lambda i: f'<g transform="rotate({i*45} 12 -2)">{P("M12 -6 Q22 -22 12 -25 Q6 -16 12 -6Z", "#9ca3af", "none", 0)}</g>') + C(12, -2, 6, "#d1d5db")
    return (R(-72, -36, 6, 82, "#9ca3af", 1) + R(-66, -32, 138, 62, "#1d4ed8", 4) + fan + R(-56, -20, 24, 18, "#111827") + R(-56, 8, 24, 12, "#d1d5db")
            + R(-42, 30, 84, 10, "#d4a017", 1) + rep(14, lambda i: P(f"M{-38 + i*6} 31 V39", sw=1)))
def ram():
    return (R(-72, -24, 144, 46, "#15803d", 2) + rep(8, lambda i: R(-66 + i*17, -16, 12, 24, "#111827", 1))
            + R(-66, 22, 132, 8, "#d4a017", 1) + rep(26, lambda i: P(f"M{-62 + i*5} 23 V29", sw=1)) + R(-4, 20, 7, 11, "#f4f8fb", 0, "none", 0))
def sound():
    jacks = "".join(C(-62, -18 + i*16, 6, col) for i, col in enumerate(("#f472b6", "#60a5fa", "#4ade80")))
    return (R(-72, -34, 20, 66, "#9ca3af", 2) + R(-52, -30, 122, 56, "#1e3a8a", 3) + jacks + R(-30, -16, 28, 28, "#111827")
            + rep(4, lambda i: C(14 + i*13, -12, 5.5, "#d1d5db")) + rep(3, lambda i: R(12 + i*17, 4, 12, 14, "#d4a017", 1))
            + R(-30, 26, 80, 10, "#d4a017", 1) + rep(13, lambda i: P(f"M{-26 + i*6} 27 V35", sw=1)))
def mouse():
    return (P("M0 -52 C28 -52 38 -22 36 8 C34 40 20 54 0 54 C-20 54 -34 40 -36 8 C-38 -22 -28 -52 0 -52Z", "#374151")
            + P("M0 -52 V-8 M-36 -6 Q0 4 36 -6", s="#9ca3af") + R(-5, -38, 10, 20, "#d1d5db", 5))
def speakers():
    one = lambda x: R(x, -50, 38, 98, "#1f2933", 6) + C(x+19, -26, 9, "#6b7280") + C(x+19, 16, 14, "#6b7280") + C(x+19, 16, 5, "#d1d5db")
    return one(-58) + one(20) + P("M-22 48 Q0 62 20 48", sw=2.5)
def microphone():
    return (f'<ellipse cx="18" cy="46" rx="34" ry="10" fill="#d1d5db" stroke="#1f2933" stroke-width="1.5"/>'
            + P("M18 40 C20 0 6 -36 -24 -34", s="#6b7280", sw=6) + f'<g transform="rotate(-20 -34 -34)">{R(-52, -44, 34, 20, "#374151", 10)}'
            + P("M-44 -42 V-26 M-36 -43 V-25 M-28 -42 V-26", s="#9ca3af", sw=1) + '</g>')
def stick():
    return (f'<g transform="rotate(-18)">{R(-66, -16, 36, 32, "#d1d5db", 2)}{R(-58, -9, 11, 7, "#4b5563", 1)}{R(-58, 3, 11, 7, "#4b5563", 1)}'
            + R(-30, -23, 96, 46, "#1f2933", 9) + R(-8, -8, 40, 16, "#dc2626", 4) + C(52, 0, 6, "#f4f8fb") + '</g>')
def computer():
    tower = R(-92, -76, 46, 136, "#1f2933", 5) + R(-85, -66, 32, 9, "#6b7280") + R(-85, -52, 32, 9, "#6b7280") + C(-69, 34, 6, "#60a5fa")
    screen = f'<g transform="translate(26 -18) scale(.92)">{monitor()}</g>'
    board = P("M-48 52 H74 L86 76 H-60 Z", "#374151") + rep(3, lambda r: P(f"M{-46-r*3} {58+r*6} H{72+r*3}", s="#9ca3af", sw=2.5))
    return tower + screen + board + f'<ellipse cx="102" cy="68" rx="10" ry="15" fill="#374151" stroke="#1f2933"/>'

W, H = 1000, 600
# (drawing, x, y, label lines, label y, line start near the part, line end near the computer)
PARTS = [
    (keyboard, 100, 130, ["Keyboard"], 44, (172, 172), (392, 262)),
    (cpu, 300, 132, ["Central Processing", "Unit (CPU)"], 34, (340, 186), (426, 246)),
    (hdd, 500, 130, ["Hard disk drive", "(storage)"], 34, (500, 192), (500, 214)),
    (monitor, 700, 130, ["Monitor/Screen"], 44, (660, 190), (574, 244)),
    (motherboard, 900, 130, ["Motherboard"], 44, (828, 180), (610, 262)),
    (graphics, 100, 320, ["Graphics card"], 250, (184, 310), (388, 310)),
    (ram, 900, 320, ["Random Access", "Memory (RAM)"], 250, (818, 320), (616, 312)),
    (sound, 100, 480, ["Sound card"], 576, (172, 446), (392, 356)),
    (mouse, 300, 478, ["Mouse"], 576, (340, 432), (428, 376)),
    (speakers, 500, 478, ["Speakers"], 576, (500, 418), (500, 396)),
    (microphone, 700, 478, ["Microphone"], 576, (660, 432), (574, 376)),
    (stick, 900, 480, ["Memory stick", "(storage)"], 556, (826, 446), (612, 356)),
]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Verdana, Arial, sans-serif" font-size="19" font-weight="bold" text-anchor="middle">',
       f'<rect width="{W}" height="{H}" fill="#f4f8fb"/>']
for draw, x, y, label, ly, a, b in PARTS:
    out.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#111827" stroke-width="3"/>')
    out.append(f'<g transform="translate({x} {y})">{draw()}</g>')
    out += [f'<text x="{x}" y="{ly + i*21}" fill="#111827">{t}</text>' for i, t in enumerate(label)]
out.append(f'<g transform="translate(500 302)">{computer()}</g></svg>')
Path(__file__).resolve().parent.parent.joinpath("content/lessons/images/computer-systems-hardware-diagram.svg").write_text("\n".join(out), encoding="utf-8")
