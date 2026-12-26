"""Small drawings shared by the IGCSE ICT Unit 3 (Storage devices) picture scripts (our own artwork, no brand names or logos).
Each drawing is centred on 0,0 and fits about 150 x 110. The lesson scripts import what they need; this file writes nothing itself."""
from unit_2_drawings import *
from computer_hardware_diagram import hdd, ram, stick

def disc(text="", sub="", tint="#dbeafe", text_col=INK):   # optical disc, label side or shiny side, 110 wide
    if text:
        face = C(0, 0, 55, tint, INK, 3) + mid(0, -25, text, 17, text_col, True) + (mid(0, 39, sub, 14, text_col, True) if sub else "")
    else:
        wedge = lambda a, w, col: P(f"M0 0 L{54*sin(a):.1f} {-54*cos(a):.1f} A54 54 0 0 1 {54*sin(a + w):.1f} {-54*cos(a + w):.1f} Z", col, "none", 0)
        face = C(0, 0, 55, "#d9e2ec", INK, 3) + "".join(wedge(a, .16, c) + wedge(a + pi, .16, c) for a, c in ((.35, "#fca5a5"), (.51, "#fde68a"), (.67, "#a7f3d0"), (.83, "#93c5fd"), (.99, "#c4b5fd")))
    return face + C(0, 0, 18, "#f8fafc", INK, 2) + C(0, 0, 8, "#ffffff", INK, 2)
def drive():      # disc drive with its tray open and a disc in it, about 300 x 230
    top = P("M-120 -110 L70 -110 L140 -30 L-60 -30 Z", "#cbd5e1", INK, 4) + E(12, -72, 58, 22, "#b6c2cf", "#94a3b8", 3)
    body = P("M-120 -110 L-60 -30 L-60 40 L-120 -44 Z", "#94a3b8", INK, 4) + R(-60, -30, 200, 70, "#1f2933", 3, INK, 4) + R(96, 14, 30, 10, "#94a3b8", 3) + C(82, 19, 5, "#22c55e", "none", 0)
    tray = P("M-46 6 H86 L118 92 H-20 Z", "#374151", INK, 4) + E(36, 48, 60, 31, "#d9e2ec", INK, 3) + P("M36 48 L62 20 A60 31 0 0 1 88 33 Z", "#93c5fd", "none", 0) + P("M36 48 L10 76 A60 31 0 0 1 -16 63 Z", "#fde68a", "none", 0) + E(36, 48, 15, 8, "#f8fafc", INK, 3) + R(-22, 92, 142, 24, "#1f2933", 3, INK, 4)
    return top + body + tray
def cassette(col="#374151"):
    reel = lambda x: C(x, 0, 12, "#f8fafc", INK, 2) + "".join(turn(a, R(x - 2, -12, 4, 6, INK, 0, "none", 0), x, 0) for a in range(0, 360, 60))
    return R(-72, -46, 144, 92, col, 8, INK, 3) + R(-60, -36, 120, 56, "#fef3c7", 5, INK, 2) + P("M-52 -26 H52", s="#94a3b8", sw=3) + R(-42, -15, 84, 30, "#4b5563", 15, INK, 2) + reel(-25) + reel(25) + P("M-44 46 L-36 26 H36 L44 46 Z", "#6b7280", INK, 2)
def ssd(text="SSD", col="#1e3a8a"):
    return R(-60, -46, 120, 92, "#334155", 6, INK, 3) + R(-46, -34, 92, 62, col, 4) + mid(0, 8, text, 28, "#ffffff", True) + R(-34, 38, 68, 11, "#fbbf24", 1, INK, 2) + "".join(C(x, y, 3, "#cbd5e1", "none", 0) for x in (-53, 53) for y in (-39, 39))
def sdcard(text="SD", sub="", col="#1d4ed8"):   # 88 x 112, cut corner at the top right, lock switch on the left
    return P("M-44 -56 H22 L44 -34 V56 H-44 Z", "#1f2933", INK, 3) + R(-50, -30, 9, 20, "#f8fafc", 2, INK, 2) + R(-34, -30, 68, 74, col, 4) + mid(0, 8 if sub else 18, text, 34, "#ffffff", True) + (mid(0, 34, sub, 17, "#ffffff", True) if sub else "")
def microsd(text="micro"):   # 50 x 66
    return P("M-25 -33 H13 V-14 L20 -8 V-2 L25 4 V33 H-25 Z", "#1f2933", INK, 3) + R(-19, -8, 34, 32, "#dc2626", 3) + mid(-2, 12, text, 11.5, "#ffffff", True)
def floppy(col="#374151", text=""):
    return P("M-50 -50 H42 L50 -42 V50 H-50 Z", col, INK, 3) + R(-28, 10, 56, 40, "#cbd5e1", 1, INK, 2) + R(8, 16, 13, 28, col, 1, INK, 2) + R(-36, -50, 72, 46, "#ffffff", 1, INK, 2) + (mid(0, -20, text, 18, INK, True) if text else P("M-26 -36 H26 M-26 -24 H26 M-26 -12 H10", s="#94a3b8", sw=3))
def doc(state=""):   # a document with a picture on it, 100 x 128
    tone = "#fee2e2" if state == "bad" else "#ffffff"
    return P("M-50 -64 H26 L50 -40 V64 H-50 Z", tone, INK, 4) + P("M26 -64 V-40 H50", "#e2e8f0", INK, 4) + R(-36, -46, 46, 34, "#7dd3fc", 2, INK, 2) + P("M-36 -12 L-20 -32 L-8 -20 L0 -28 L10 -12 Z", "#22c55e", INK, 2) + "".join(P(f"M-36 {4 + i*13} H{36 - (i % 2)*16}", s="#64748b", sw=5) for i in range(4))
def flame():      # 100 wide, 130 high, base at y 60
    return P("M0 -76 C10 -44 52 -26 50 16 C49 46 26 62 0 62 C-26 62 -49 46 -50 16 C-50 -8 -34 -18 -30 -44 C-18 -36 -12 -26 -12 -14 C-2 -30 6 -50 0 -76 Z", "#f97316", "#b91c1c", 4) + P("M2 -22 C8 -4 28 6 26 30 C25 48 12 56 0 56 C-14 56 -26 46 -26 30 C-26 14 -14 10 -12 -4 C-4 2 2 -8 2 -22 Z", "#fde047", "none", 0)
def virus():
    legs = "".join(turn(a, P("M0 -34 V-54", s="#6b21a8", sw=6) + C(0, -58, 7, "#a855f7", "#6b21a8", 3)) for a in range(0, 360, 45))
    return legs + C(0, 0, 38, "#a855f7", "#6b21a8", 5) + P("M-24 -20 L-6 -10 M24 -20 L6 -10", s=INK, sw=6) + C(-13, -4, 6, "#ffffff", INK, 2) + C(13, -4, 6, "#ffffff", INK, 2) + P("M-17 19 Q0 6 17 19", s=INK, sw=5)
def hacker():
    return P("M-62 62 C-62 6 -42 -4 -36 -26 C-34 -72 34 -72 36 -26 C42 -4 62 6 62 62 Z", "#334155", INK, 4) + P("M-24 -20 C-24 -54 24 -54 24 -20 C24 6 -24 6 -24 -20 Z", "#0b1220", INK, 3) + C(-9, -22, 5, "#f8fafc", "none", 0) + C(9, -22, 5, "#f8fafc", "none", 0) + P("M-44 66 L-36 22 H36 L44 66 Z", "#cbd5e1", INK, 4) + C(0, 44, 7, "#dc2626", INK, 2)
def house(wall="#fef3c7", roof="#b45309"):   # 260 wide, 260 high, floor at y 130
    return R(-108, -20, 216, 150, wall, 2, INK, 5) + P("M-134 -14 L0 -130 L134 -14 Z", roof, INK, 5)
def tag(x, y, w, lines, size=30, fill=CREAM):   # text label centred on x, y
    h = len(lines)*size*1.22 + 22
    return R(x - w/2, y - h/2, w, h, fill, 6, INK, 3) + para(x, y - h/2 + size + 7, lines, size, size*1.22)
def lead(x1, y1, x2, y2):   # red line from a label to a part, with a dot on the part
    return P(f"M{x1} {y1} L{x2} {y2}", s="#b91c1c", sw=5) + C(x2, y2, 8, "#b91c1c", "#ffffff", 2)
def pit_row(bits, x, y, step, depth=54):   # disc surface seen from the side: the height changes at every 1 (a pit edge), and stays the same at every 0
    d, up, path, pits, start = "", True, f"M{x} {y}", [], None
    for i, b in enumerate(bits):
        cx = x + (i + .5)*step
        if b == "1":
            path += f" H{cx} V{y + depth if up else y}"
            if up: start = cx
            else: pits.append((start, cx))
            up = not up
    return path + f" H{x + len(bits)*step}", pits
