"""Small drawings and helpers shared by the IGCSE ICT Unit 2 picture scripts (our own artwork, no brand names or logos).
Each drawing is centred on 0,0. The lesson scripts import what they need; this file writes nothing itself."""
import re
from math import sin, cos, pi
from computer_hardware_diagram import R, C, P, rep, keyboard, mouse, monitor, speakers, computer
from computer_components_diagrams import mid
from software_examples import T, B, G, OUT, FONT, INK

SKIN, CREAM, BLUE, GREEN, RED, AMBER = "#e0ac7e", "#fffbeb", "#7dd3fc", "#bbf7d0", "#fecaca", "#fde68a"

# ---------- Helpers ----------
def saver(prefix):
    def save(name, w, h, body, bg="#ffffff"):
        (OUT / f"{prefix}-{name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n{B(0, 0, w, h, bg)}\n{body}\n</svg>\n', encoding="utf-8")
    return save
def E(x, y, rx, ry, fill, s=INK, sw=2):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{s}" stroke-width="{sw}"/>'
def turn(a, art, x=0, y=0):
    return f'<g transform="rotate({a} {x} {y})">{art}</g>'
def rich(x, y, text, size=24, anchor="start", fill=INK):   # *bold* and _underlined_ words
    t = re.sub(r"\*(.+?)\*", r'<tspan font-weight="bold">\1</tspan>', text)
    t = re.sub(r"_(.+?)_", r'<tspan text-decoration="underline">\1</tspan>', t)
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{t}</text>'
def para(x, y, lines, size=24, gap=None, anchor="middle"):
    return "".join(rich(x, y + i*(gap or size*1.25), t, size, anchor) for i, t in enumerate(lines))
def ar(x1, y1, x2, y2, col=INK, sw=6, head=17):   # straight arrow in any direction
    d = ((x2 - x1)**2 + (y2 - y1)**2)**.5; ux, uy = (x2 - x1)/d, (y2 - y1)/d; bx, by = x2 - ux*head*1.3, y2 - uy*head*1.3
    return P(f"M{x1} {y1} L{bx:.1f} {by:.1f}", s=col, sw=sw) + P(f"M{x2} {y2} L{bx - uy*head*.75:.1f} {by + ux*head*.75:.1f} L{bx + uy*head*.75:.1f} {by - ux*head*.75:.1f} Z", col, "none", 0)
def block(x, y, w=80, h=60, fill="#38bdf8", text="", size=24, a=0, col=INK):   # block arrow centred on x, y
    n = w/2 - min(34, w*.45); t = h*.3; lines = text.split("|") if text else []
    words = "".join(mid(-w*.06 - 4, (i - (len(lines) - 1)/2)*size*1.08 + size*.35, s, size, col, True) for i, s in enumerate(lines))
    return f'<g transform="translate({x} {y}) rotate({a})">{P(f"M{-w/2} {-t} H{n} V{-h/2} L{w/2} 0 L{n} {h/2} V{t} H{-w/2} Z", fill, INK, 3)}{words}</g>'
def box(x, y, w, h, text, size=34, fill="#ffffff"):   # named box centred on x, y
    return R(x - w/2, y - h/2, w, h, fill, 4, INK, 4) + mid(x, y + size*.35, text, size, INK, True)
def card(x, y, w, h, title, lines, size=24, anchor="middle"):   # cream text card, top left corner at x, y
    tx = x + w/2 if anchor == "middle" else x + 18
    return R(x, y, w, h, CREAM, 6, INK, 2) + rich(x + w/2, y + size*1.35, f"_*{title}*_", size + 1, "middle") + para(tx, y + size*2.75, lines, size, size*1.24, anchor)
def step(x, y, w, n, lines, size=26):   # cream label with its number on the top left corner; x, y = top left
    h = len(lines)*size*1.24 + 24
    return R(x, y, w, h, CREAM, 6, INK, 2) + para(x + w/2 + 6, y + size + 8, lines, size) + num(x, y, n)
def num(x, y, n, r=21):
    return C(x, y, r, "#fbbf24", INK, 3) + mid(x, y + r*.42, n, r*1.25, INK, True)

# ---------- Electronics ----------
def sensor(waves=True):      # the sensor symbol used through the unit
    w = "".join(P(f"M{s*(40 + k*13)} {-20 - k*7} Q{s*(54 + k*15)} 0 {s*(40 + k*13)} {20 + k*7}", s="#b45309", sw=5) for s in (-1, 1) for k in range(2)) if waves else ""
    return w + R(-32, -32, 64, 64, "#67e8f9", 14, INK, 4) + C(0, 0, 21, "#a5f3fc", INK, 4) + C(0, 0, 11, "#fbbf24", INK, 3)
def chip(label="CPU"):
    legs = "".join(P(f"M{-36 + i*18} {s*58} V{s*74} M{s*58} {-36 + i*18} H{s*74}", s="#c2410c", sw=9) for i in range(5) for s in (-1, 1))
    t = mid(0, 12, label, 33, INK, True) if len(label) < 5 else mid(0, -2, "Micro-", 17, INK, True) + mid(0, 19, "processor", 17, INK, True)
    s = 42 if len(label) < 5 else 49
    return legs + R(-60, -60, 120, 120, "#374151", 16, INK, 3) + R(-s, -s, 2*s, 2*s, "#bbf7d0", 8, "#15803d", 6) + t
def bell(ring=False):
    w = "".join(P(f"M{s*(62 + k*16)} {-52 - k*8} Q{s*(80 + k*17)} -30 {s*(76 + k*15)} {-2 + k*4}", s="#b45309", sw=5) for s in (-1, 1) for k in range(2)) if ring else ""
    return w + R(-32, 34, 64, 42, "#b91c1c", 4, INK, 4) + P("M34 60 Q62 56 62 34", s=INK, sw=6) + C(62, 24, 11, "#dc2626", INK, 4) + C(0, 0, 48, "#dc2626", INK, 5) + C(0, 0, 9, "#1f2933") + P("M-30 -14 Q-24 -32 -6 -36", s="#ffffff", sw=6)
def siren(on=True):
    rays = "".join(P(f"M{56*sin(a):.0f} {-4 - 56*cos(a):.0f} L{74*sin(a):.0f} {-4 - 74*cos(a):.0f}", s="#dc2626", sw=6) for a in (-1.35, -.8, -.27, .27, .8, 1.35)) if on else ""
    return rays + P("M-34 34 V-8 C-34 -52 34 -52 34 -8 V34 Z", "#ef4444" if on else "#cbd5e1", INK, 4) + P("M-16 -16 Q-12 -28 0 -30", s="#ffffff", sw=5) + R(-46, 34, 92, 20, "#374151", 4, INK, 3) + ("" if on else P("M-52 52 L52 -44", s="#b91c1c", sw=9))
def bulb(on=True):
    rays = "".join(P(f"M{58*sin(a):.0f} {-14 - 58*cos(a):.0f} L{76*sin(a):.0f} {-14 - 76*cos(a):.0f}", s="#d97706", sw=6) for a in (-1.7, -1.1, -.55, 0, .55, 1.1, 1.7)) if on else ""
    return rays + P("M-22 34 C-22 14 -46 6 -46 -20 C-46 -74 46 -74 46 -20 C46 6 22 14 22 34 Z", "#fde047" if on else "#e5e7eb", INK, 4) + P("M-10 32 L-14 -8 L0 4 L14 -8 L10 32", s="#b45309" if on else "#6b7280", sw=3) + R(-22, 34, 44, 26, "#6b7280", 4, INK, 3) + P("M-22 43 H22 M-22 52 H22", s=INK, sw=2)
def heater(on=True):
    bars = "".join(P(f"M{-44 + i*22} -30 V26", s="#ef4444" if on else "#9ca3af", sw=9) for i in range(5))
    heat = "".join(P(f"M{-36 + i*36} -58 q-9 -10 0 -19 q9 -10 0 -19", s="#dc2626", sw=5) for i in range(3)) if on else ""
    return heat + R(-66, -48, 132, 92, "#1f2933", 10, INK, 3) + R(-56, -38, 112, 72, "#fed7aa" if on else "#e5e7eb", 4) + bars + R(-54, 44, 20, 12, "#1f2933", 2) + R(34, 44, 20, 12, "#1f2933", 2)
def radiator(on=True):
    heat = "".join(P(f"M{-44 + i*29} -52 q-9 -9 0 -18 q9 -9 0 -18", s="#dc2626", sw=5) for i in range(4)) if on else ""
    return heat + rep(7, lambda i: R(-62 + i*18, -40, 15, 76, "#fecaca" if on else "#f8fafc", 7, INK, 3)) + P("M-74 26 H-62 M61 26 H74", s=INK, sw=6)
def phone(inside="", dark=False):   # screen is x -29 to 29, y -56 to 52
    return R(-36, -72, 72, 144, "#111827", 12, INK, 3) + R(-30, -58, 60, 112, "#0b1220" if dark else "#e0f2fe", 3) + inside + C(0, 63, 4, "#6b7280", "none", 0)
def drop(x=0, y=0, s=1, col="#38bdf8"):
    return G(x, y, s, P("M0 -26 C16 -4 20 6 20 14 A20 20 0 0 1 -20 14 C-20 6 -16 -4 0 -26 Z", col, INK, 3))
def thermometer(col="#dc2626", level=.6):
    top = 34 - 84*level
    return R(-12, -66, 24, 104, "#ffffff", 12, INK, 4) + C(0, 46, 23, "#ffffff", INK, 4) + C(0, 46, 15, col, "none", 0) + P(f"M0 46 V{top:.0f}", s=col, sw=9) + "".join(P(f"M16 {-46 + i*16} H28", s=INK, sw=3) for i in range(5))
def cross(s=1):
    return G(0, 0, s, P("M-40 -40 L40 40 M40 -40 L-40 40", s="#ffffff", sw=26) + P("M-40 -40 L40 40 M40 -40 L-40 40", s="#dc2626", sw=16))
def tick(s=1):
    return G(0, 0, s, P("M-42 2 L-12 34 L44 -36", s="#ffffff", sw=26) + P("M-42 2 L-12 34 L44 -36", s="#16a34a", sw=16))
def patient_monitor(alarm=False):
    line = P("M-52 -18 H-30 L-24 -34 L-16 0 L-9 -18 H8 L14 -34 L22 0 L28 -18 H34", s="#4ade80", sw=4) + P("M-52 14 q11 -14 22 0 t22 0 t22 0 t20 0", s="#38bdf8", sw=4)
    return P("M-30 -56 V-72 H30 V-56", s="#0e7490", sw=9) + R(-74, -56, 148, 112, "#e5e7eb", 12, INK, 4) + R(-60, -44, 104, 78, "#0b1220", 4) + line + "".join(R(52, -42 + i*22, 14, 14, c, 3, INK, 2) for i, c in enumerate(("#0ea5e9", "#22c55e", "#facc15", "#ef4444"))) + C(-46, 45, 5, "#ef4444", "none", 0)

# ---------- People and vehicles ----------
def burglar(torch=False):    # sneaking to the right, about 170 wide and 250 high, feet at y 125
    leg = P("M-14 44 L18 78 L-6 118 M10 40 L46 72 L52 118", s=INK, sw=30)
    boots = P("M-18 122 H16 M42 122 H76", s="#111827", sw=20)
    body = P("M-34 50 C-50 0 -26 -52 14 -54 C50 -50 46 10 34 54 Z", "#e5e7eb", INK, 4) + "".join(P(f"M{a} {y} Q{(a + b)/2} {y + 9} {b} {y}", s="#1f2937", sw=11) for a, b, y in ((-26, 42, -30), (-37, 42, -8), (-41, 40, 14), (-38, 36, 36)))
    sack = P("M-20 -46 C-60 -84 -122 -52 -112 4 C-104 44 -50 40 -34 6 Z", "#b08968", INK, 4) + P("M-88 -40 Q-98 -20 -94 4", s="#7f5539", sw=4)
    head = C(38, -80, 32, SKIN, INK, 4) + P("M6 -88 C8 -126 66 -128 70 -90 Q40 -100 6 -88 Z", "#111827", INK, 3) + P("M10 -84 H70 V-68 Q40 -60 10 -68 Z", "#111827", "none", 0) + C(42, -76, 5, "#ffffff", "none", 0) + C(60, -76, 5, "#ffffff", "none", 0) + P("M44 -56 Q54 -60 62 -55", s=INK, sw=4)
    arm = P("M22 -28 L54 4 L86 -2", s=INK, sw=26) + P("M22 -28 L54 4 L80 -1", s="#9ca3af", sw=18) + C(92, -4, 11, SKIN, INK, 3)
    t = P("M116 -16 L190 -44 V42 L116 8 Z", "#fef08a", "none", 0) + R(88, -13, 30, 18, "#dc2626", 4, INK, 3) if torch else ""
    return sack + leg + boots + body + head + arm + t
def car(col="#b91c1c"):      # side view facing right, wheels at y 40
    return (P("M-110 34 C-114 0 -100 -10 -72 -14 L-46 -50 Q-40 -58 -28 -58 H22 Q34 -58 42 -48 L66 -14 L98 -6 Q112 0 110 34 Z", col, INK, 4) + P("M-54 -16 L-34 -46 H-8 V-16 Z M4 -16 V-46 H20 Q28 -46 34 -38 L50 -16 Z", "#bae6fd", INK, 3)
            + "".join(C(x, 36, 22, "#111827", INK, 3) + C(x, 36, 11, "#d1d5db", INK, 2) for x in (-64, 64)) + R(98, 2, 12, 9, "#fde047", 3) + R(-110, 2, 10, 10, "#fca5a5", 3) + P("M-2 -12 V28 M8 -2 H20", s=INK, sw=3))
def bricks(w, h, col="#c2410c"):   # brick wall, top left at 0,0
    rows = int(h//22); out = B(0, 0, w, h, "#fde2cf")
    for r in range(rows):
        x = -24 if r % 2 else 0
        while x < w:
            a, b = max(x, 0), min(x + 44, w)
            if b - a > 6: out += B(a + 1.5, r*22 + 1.5, b - a - 3, 19, col, 2)
            x += 48
    return out + f'<rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="4"/>'
def hand(col=SKIN):          # pointing finger; the fingertip is at 0,0 and the arm goes down to the right
    return P("M-11 6 C-11 -9 13 -9 13 6 L16 54 C22 46 36 48 37 60 C45 52 58 56 57 70 C66 64 78 70 76 84 C74 130 66 142 64 170 H6 C2 140 -36 110 -38 92 C-36 78 -22 80 -9 98 Z", col, INK, 3) + P("M37 62 V80 M57 72 V86", s="#a16207", sw=2.5)
def fist(col=SKIN):          # hand holding something upright through 0,0
    return R(-26, -34, 58, 70, col, 18, INK, 3) + "".join(P(f"M-24 {-16 + i*17} H14", s="#a16207", sw=2.5) for i in range(3))

# ---------- Input and output devices the other scripts do not have ----------
def keypad(cols=("#ffffff",)*4):
    keys = "7894561230."
    return R(-46, -62, 92, 124, "#1f2933", 9, INK, 3) + R(-36, -54, 72, 16, "#a7f3d0", 2) + "".join(R(-37 + (i % 3)*26, -32 + (i//3)*23, 22, 19, "#e5e7eb", 3, INK, 1) + mid(-26 + (i % 3)*26, -17 + (i//3)*23, k, 15, INK, True) for i, k in enumerate(keys)) + R(15, 37, 22, 19, "#fbbf24", 3, INK, 1)
def remote():
    return R(-24, -74, 48, 148, "#1f2933", 12, INK, 3) + C(0, -58, 7, "#ef4444") + C(0, -30, 16, "#4b5563") + C(0, -30, 7, "#9ca3af") + "".join(C(-12 + (i % 3)*12, 2 + (i//3)*14, 4.6, "#d1d5db", "none", 0) for i in range(12)) + "".join(R(-16 + i*9, 58, 6, 6, c, 1, "none", 0) for i, c in enumerate(("#ef4444", "#22c55e", "#facc15", "#3b82f6")))
def joystick():
    return P("M-62 56 L-46 18 H46 L62 56 Z", "#374151", INK, 3) + E(0, 18, 24, 9, "#111827") + P("M0 16 V-34", s="#9ca3af", sw=11) + C(0, -46, 19, "#dc2626", INK, 3) + E(-34, 36, 11, 6, "#dc2626") + E(34, 36, 11, 6, "#dc2626")
def handmic():
    return turn(35, P("M-14 -10 L-9 70 Q0 78 9 70 L14 -10 Z", "#374151", INK, 3) + C(0, -32, 27, "#9ca3af", INK, 3) + P("M-24 -44 H24 M-27 -32 H27 M-24 -20 H24 M-12 -56 V-9 M0 -59 V-6 M12 -56 V-9", s="#4b5563", sw=2) + R(-19, -14, 38, 10, "#1f2933", 3))
def camera():
    return R(-24, -52, 48, 18, "#374151", 4, INK, 3) + R(-64, -38, 128, 84, "#1f2933", 11, INK, 3) + R(-64, -20, 128, 44, "#4b5563", 0, "none", 0) + C(0, 4, 36, "#111827", "#d1d5db", 5) + C(0, 4, 21, "#1d4ed8", INK, 3) + C(-8, -4, 6, "#bfdbfe", "none", 0) + R(38, -32, 17, 9, "#fef9c3", 2) + R(-56, -46, 20, 8, "#9ca3af", 2)
def wheel():
    return P("M-46 58 L-28 26 H28 L46 58 Z", "#374151", INK, 3) + C(0, -8, 46, "none", INK, 17) + C(0, -8, 46, "none", "#374151", 12) + P("M-40 -8 H40 M0 -8 V34", s="#4b5563", sw=12) + C(0, -8, 13, "#dc2626", INK, 3)
def lightpen():
    scr = R(-66, -54, 108, 92, "#d6d3d1", 9, INK, 3) + R(-56, -44, 88, 68, "#0b1220", 9) + P("M-44 4 Q-24 -36 -6 -10", s="#4ade80", sw=4) + R(-46, 38, 68, 13, "#a8a29e", 3)
    return scr + P("M-4 -8 L10 -2 L64 48 L54 58 L-2 6 Z", "#f59e0b", INK, 3) + P("M60 54 Q80 72 62 84", s=INK, sw=4)
def touchscreen():
    apps = "".join(R(-32 + (i % 3)*23, -48 + (i//3)*24, 17, 17, c, 4, "none", 0) for i, c in enumerate(("#ef4444", "#22c55e", "#facc15", "#3b82f6", "#a855f7", "#f97316", "#14b8a6", "#ec4899", "#64748b")))
    return R(-46, -64, 92, 128, "#111827", 10, INK, 3) + R(-39, -54, 78, 104, "#e0f2fe", 3) + apps + G(6, 6, .55, hand())
def cardreader(kind="stripe"):
    c = R(-52, -34, 104, 62, "#1d4ed8", 7, INK, 3)
    if kind == "stripe": return turn(-10, G(6, -26, .92, c + B(-50, -22, 100, 14, "#111827") + R(-42, 2, 52, 12, "#f8fafc", 2, "none", 0))) + P("M-72 6 H72 L78 46 H-78 Z", "#374151", INK, 3) + P("M-66 10 H66", s="#111827", sw=8) + C(56, 34, 5, "#22c55e")
    top = R(-26, -78, 52, 44, "#1d4ed8", 5, INK, 3) + R(-12, -66, 22, 16, "#fbbf24", 3)
    keys = "".join(R(-28 + (i % 3)*20, 2 + (i//3)*17, 16, 12, ("#e5e7eb" if i < 9 else ("#ef4444", "#facc15", "#22c55e")[i - 9]), 2, INK, 1) for i in range(12))
    return top + R(-42, -40, 84, 118, "#374151", 11, INK, 3) + R(-32, -31, 64, 26, "#bbf7d0", 3) + mid(0, -12, "****", 24, INK, True) + keys
def bars(w, h, n=13, seed=(3, 1, 2, 1, 4, 1, 1, 3, 2, 1, 3, 1, 2)):
    u = w/(sum(seed[:n])*2); x = 0; out = ""
    for s in seed[:n]: out += B(round(x, 1), 0, round(s*u, 1), h, "#111827"); x += s*u*2
    return out
def barcodegun(beam=True):
    b = P("M-74 -52 L-34 -30 L-34 -12 L-74 24 Z", "#fca5a5", "none", 0) if beam else ""
    return b + P("M8 0 L30 66 Q32 76 22 78 H2 Q-6 78 -8 68 L-16 4 Z", "#374151", INK, 3) + P("M-36 -40 L22 -48 Q50 -46 50 -22 Q50 0 24 4 L-36 4 Z", "#1f2933", INK, 3) + R(-42, -42, 12, 48, "#dc2626", 3) + P("M-14 10 L-22 30", s="#f59e0b", sw=8) + (G(-112, -46, 1, B(-4, -6, 44, 78, "#ffffff") + turn(0, "".join(B(0, i*7, 34, (2, 5, 3, 4, 2, 5)[i % 6], "#111827") for i in range(10)))) if beam else "")
def rfidreader():
    return P("M8 14 L22 74 Q24 80 14 80 H-6 Q-14 80 -16 72 L-22 14 Z", "#374151", INK, 3) + R(-44, -56, 84, 74, "#1f2933", 10, INK, 3) + R(-34, -47, 64, 32, "#bae6fd", 3) + "".join(R(-33 + i*17, -9, 13, 8, "#9ca3af", 2, "none", 0) for i in range(4)) + "".join(R(-33 + i*17, 3, 13, 8, "#9ca3af", 2, "none", 0) for i in range(4)) + "".join(P(f"M{54 + k*13} {-40 - k*6} Q{66 + k*14} -20 {54 + k*13} {0 + k*6}", s="#1d4ed8", sw=5) for k in range(3))
def qr(data="ComputeLounge", size=100, quiet=2, error="l", version=None):   # a real QR code, top left at 0,0
    import segno
    q = segno.make(data, error=error, version=version, micro=False, boost_error=False); m = [list(r) for r in q.matrix]; n = len(m); u = size/(n + 2*quiet); d = ""
    for r, row in enumerate(m):
        c = 0
        while c < n:
            if row[c]:
                k = c
                while k < n and row[k]: k += 1
                d += f"M{(c + quiet)*u:.2f} {(r + quiet)*u:.2f}h{(k - c)*u:.2f}v{u:.2f}h-{(k - c)*u:.2f}z"; c = k
            else: c += 1
    return B(0, 0, size, size, "#ffffff") + f'<path d="{d}" fill="#111827" shape-rendering="crispEdges"/>', n, u
def qrphone():
    return G(-74, -52, 1, qr("https://computelounge.com", 74)[0]) + turn(8, R(-26, -56, 66, 124, "#111827", 11, INK, 3) + R(-19, -44, 52, 98, "#e0f2fe", 3) + G(-16, -20, 1, qr("https://computelounge.com", 46)[0]) + P("M-14 -26 V-36 H-4 M20 -36 H30 V-26 M30 26 V36 H20 M-4 36 H-14 V26", s="#dc2626", sw=4))
def omr():
    dots = lambda x, y: "".join(C(x + c*9, y + r*9, 2.8, "#1f2937" if (r*3 + c) % 4 == 1 else "#ffffff", "#db2777", 1) for r in range(4) for c in range(5))
    return P("M-34 -66 H34 L28 -18 H-28 Z", "#ffffff", INK, 3) + dots(-18, -56) + P("M-66 -22 H66 L74 30 H-74 Z", "#374151", INK, 3) + R(-46, -14, 92, 9, "#111827", 3) + C(56, 14, 5, "#22c55e") + P("M-40 30 H40 L50 70 H-50 Z", "#ffffff", INK, 3) + dots(-18, 37)
def ocrpen():
    page = R(-72, -34, 112, 92, "#ffffff", 3, INK, 3) + "".join(P(f"M-60 {-18 + i*14} H{26 - (i % 3)*12}", s="#64748b", sw=5) for i in range(5)) + B(-62, 3, 60, 14, "#fde047")
    return page + P("M-6 14 L8 -10 L46 -64 L66 -50 L28 4 L6 20 Z", "#1f2933", INK, 3) + P("M34 -34 L48 -54 L56 -48 L42 -28 Z", "#bae6fd", INK, 2) + P("M-8 18 L4 14 L-2 8 Z", "#dc2626", "none", 0)
def crt():
    return P("M34 -50 L74 -34 V26 L34 42 Z", "#a8a29e", INK, 3) + R(-64, -60, 104, 106, "#d6d3d1", 10, INK, 3) + R(-54, -50, 84, 74, "#1f2933", 12) + P("M-44 -26 Q-40 -42 -22 -42", s="#94a3b8", sw=5) + "".join(C(-14 + i*12, 35, 3.5, "#57534e", "none", 0) for i in range(4)) + P("M-34 46 H12 L26 62 H-48 Z", "#a8a29e", INK, 3)
def inkjet():
    return P("M-34 -28 L-26 -68 H26 L34 -28 Z", "#ffffff", INK, 3) + R(-72, -28, 144, 52, "#9ca3af", 12, INK, 3) + R(-54, -2, 108, 16, "#1f2933", 3) + P("M-44 8 H44 L56 60 H-56 Z", "#bae6fd", INK, 3) + C(-12, 32, 11, "#facc15", "none", 0) + P("M-50 56 L-20 38 L4 54 L26 34 L52 56 Z", "#22c55e", "none", 0) + "".join(C(38 + i*11, -15, 4, c, "none", 0) for i, c in enumerate(("#06b6d4", "#ec4899", "#facc15")))
def laserp():
    return P("M-40 -46 L-32 -64 H32 L40 -46 Z", "#ffffff", INK, 3) + R(-66, -48, 132, 98, "#e5e7eb", 9, INK, 3) + R(-48, -42, 96, 15, "#1f2933", 4) + R(-66, 14, 132, 7, "#9ca3af", 0, "none", 0) + R(-30, 27, 60, 9, "#6b7280", 4) + R(40, -18, 17, 12, "#bbf7d0", 2)
def dotp():
    return P("M-40 -20 V-68 H40 V-20 Z", "#ffffff", INK, 3) + "".join(C(x, -62 + i*9, 2.2, "#ffffff", INK, 1.2) for x in (-35, 35) for i in range(5)) + "".join(P(f"M-24 {-58 + i*10} H{20 - (i % 2)*14}", s="#64748b", sw=4) for i in range(4)) + P("M-70 -20 H70 L78 42 H-78 Z", "#d6d3d1", INK, 3) + P("M-58 -10 H58 L61 8 H-61 Z", "#57534e", INK, 2) + "".join(R(24 + i*13, 20, 9, 8, "#1d4ed8", 1, "none", 0) for i in range(3)) + E(82, 2, 6, 13, "#57534e")
def plotter():
    return P("M-52 -20 H52 V38 H-52 Z", "#ffffff", INK, 3) + P("M-42 -8 H-6 V18 H-42 Z M-6 4 H40 M14 4 V28 H40", s="#1d4ed8", sw=3) + R(-80, -50, 160, 32, "#374151", 8, INK, 3) + R(46, -44, 24, 13, "#bae6fd", 2) + P("M-66 -18 V62 M66 -18 V62 M-80 64 H-50 M50 64 H80 M-66 46 H66", s=INK, sw=6)
def projector(beam=True):
    b = P("M-50 -4 L-104 -50 V52 L-50 22 Z", "#fef08a", "none", 0) if beam else ""
    return b + R(-56, -30, 124, 68, "#e5e7eb", 10, INK, 3) + C(-32, 6, 20, "#1f2933", INK, 3) + C(-32, 6, 11, "#38bdf8", INK, 2) + "".join(P(f"M26 {-6 + i*9} H58", s="#6b7280", sw=4) for i in range(4)) + "".join(C(6 + i*13, -20, 4, "#6b7280", "none", 0) for i in range(4)) + R(-44, 38, 14, 8, INK, 1) + R(44, 38, 14, 8, INK, 1)
def printer3d():
    return P("M-58 62 V-64 H58 V62", s="#374151", sw=10) + P("M-58 -22 H58", s="#6b7280", sw=8) + R(-16, -38, 32, 30, "#1f2933", 4, INK, 2) + P("M-6 -8 H6 L0 4 Z", "#d97706", INK, 2) + P("M-22 42 V22 H-12 V12 H-4 V22 H4 V8 H12 V22 H22 V42 Z", "#f97316", INK, 3) + R(-46, 42, 92, 8, "#9ca3af", 2) + R(-70, 54, 140, 18, "#1f2933", 4) + R(34, 58, 26, 10, "#38bdf8", 1)
def buzzer():
    return C(0, 0, 40, "#374151", INK, 4) + C(0, 0, 28, "#4b5563", INK, 2) + C(0, 0, 6, "#111827") + "".join(P(f"M{52 + k*13} {-20 - k*8} Q{66 + k*15} 0 {52 + k*13} {20 + k*8}", s="#b45309", sw=5) for k in range(2))

# ---------- Whole pictures used by more than one lesson ----------
def io_flow(on):             # input, processor, storage, output; `on` is the highlighted box
    b = lambda x, y, t, k: R(x - 150, y - 56, 300, 112, "#fde047" if k == on else "#ffffff", 4, INK, 6) + mid(x, y + 14, t[0], 38, INK, k == on) if len(t) == 1 else R(x - 150, y - 56, 300, 112, "#fde047" if k == on else "#ffffff", 4, INK, 6) + mid(x, y - 6, t[0], 38, INK, k == on) + mid(x, y + 38, t[1], 38, INK, k == on)
    a = lambda x, y, r: block(x, y, 100, 76, "#b91c1c", a=r)
    return b(166, 74, ["Input device"], "in") + b(600, 74, ["Processor"], "cpu") + b(1034, 74, ["Output device"], "out") + b(600, 326, ["Storage", "device"], "st") + a(383, 74, 0) + a(817, 74, 0) + a(540, 200, -90) + a(660, 200, 90)
def spokes(items, w=1000, h=640, inward=True, cx=500, cy=330):   # devices round a computer: (art, scale, x, y, label lines, label x, label y, line start, line end)
    body = ""
    for art, s, x, y, label, lx, ly, a, b in items:
        body += (ar(*a, *b, "#b91c1c", 6, 17) if inward else ar(*b, *a, "#b91c1c", 6, 17)) + G(x, y, s, art) + "".join(mid(lx, ly + i*27, t, 24, INK, True) for i, t in enumerate(label))
    return body + G(cx, cy, 1.0, computer())
