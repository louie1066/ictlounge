"""Small drawings shared by the IGCSE ICT Unit 5 (Effects of using ICT) picture scripts (our own artwork, no brand names or logos).
People, chairs and desks that can be put in different positions. The lesson scripts import what they need; this file writes nothing itself."""
from unit_4_drawings import *

PAIN, WOOD, FLOOR = "#dc2626", "#c89b6a", "#e7e5e4"

# ---------- People ----------
def limb(pts, w, col, curve=False):   # a rounded arm, leg or body through the given points, with a dark edge
    d = "M" + " L".join(f"{x} {y}" for x, y in pts) if not curve else f"M{pts[0][0]} {pts[0][1]} Q{pts[1][0]} {pts[1][1]} {pts[2][0]} {pts[2][1]}"
    return P(d, s=INK, sw=w + 7) + P(d, s=col, sw=w)
def side_head(mood="happy", hair="#5b3a1e", skin=SKIN):   # head seen from the side, facing right, centred on 0,0
    mouth = {"happy": "M20 21 Q31 24 36 14", "sad": "M20 25 Q28 15 36 21", "flat": "M22 20 H37"}[mood]
    return (P("M-44 0 A44 44 0 0 1 38 -22 L42 -6 L54 8 L42 13 C44 36 24 46 0 44 A44 44 0 0 1 -44 0 Z", skin, INK, 4) + P("M-44 14 C-58 -34 -28 -58 6 -54 C32 -52 42 -36 40 -22 C16 -30 -2 -22 -6 -4 C-14 -10 -22 0 -16 12 C-22 26 -38 30 -44 14 Z", hair, INK, 3)
            + (C(25, -5, 5, INK, "none", 0) if mood != "sad" else P("M18 -4 Q25 1 32 -4", s=INK, sw=4)) + P(mouth, s=INK, sw=4))
def sitter(head, neck, waist, hip, elbow, hand, knee, ankle, shirt="#2563eb", legs="#334155", mood="happy", tilt=0, hair="#5b3a1e"):   # person sitting, seen from the side, facing right
    ax, ay = ankle; sx, sy = neck[0] - 2, neck[1] + 34
    return (limb([hip, knee, ankle], 44, legs) + P(f"M{ax - 24} {ay + 26} V{ay + 2} H{ax + 18} Q{ax + 52} {ay + 6} {ax + 54} {ay + 26} Z", "#111827", INK, 3) + limb([neck, (neck[0] + (head[0] - neck[0])*.3, neck[1] - 16)], 26, SKIN)
            + limb([(neck[0], neck[1] + 26), waist, (hip[0], hip[1] - 14)], 72, shirt, True) + G(*head, 1, turn(tilt, side_head(mood, hair)))
            + limb([elbow, hand], 22, SKIN) + C(*hand, 15, SKIN, INK, 3) + limb([(sx, sy), elbow], 30, shirt) + C(*elbow, 15, shirt, "none", 0))
def bust(col="#0f766e", hair="#5b3a1e", mood="happy", skin=SKIN):   # head and shoulders from the front, about 156 x 190
    cap = P("M-46 -4 C-54 -68 54 -68 46 -4 C40 -30 -30 -34 -46 -4 Z", hair, INK, 2)
    eyes = {"happy": C(-15, 2, 5, INK, "none", 0) + C(15, 2, 5, INK, "none", 0), "sad": C(-15, 4, 5, INK, "none", 0) + C(15, 4, 5, INK, "none", 0) + P("M-24 -8 L-9 -13 M24 -8 L9 -13", s=INK, sw=4), "down": P("M-22 4 Q-15 9 -8 4 M22 4 Q15 9 8 4", s=INK, sw=4.5), "closed": P("M-23 2 Q-15 10 -7 2 M23 2 Q15 10 7 2", s=INK, sw=5)}[mood]
    mouth = P({"happy": "M-14 19 Q0 32 14 19", "sad": "M-13 27 Q0 16 13 27", "down": "M-9 23 H9", "closed": "M-9 24 Q0 20 9 24"}[mood], s=INK, sw=4)
    return P("M-78 118 C-78 62 -40 54 0 54 C40 54 78 62 78 118 Z", col, INK, 3) + R(-13, 36, 26, 28, skin, 6, "none", 0) + C(0, 0, 44, skin, INK, 3) + cap + eyes + mouth
def ouch(x, y, s=1, col=PAIN):   # short red lines round a painful place
    return G(x, y, s, "".join(P(f"M{34*cos(a):.0f} {34*sin(a):.0f} L{56*cos(a):.0f} {56*sin(a):.0f}", s=col, sw=9) for a in [i*pi/4 for i in range(8)]))
def glow(x, y, rx, ry, col=PAIN, a=0): return turn(a, "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx*k}" ry="{ry*k}" fill="{col}" fill-opacity=".28"/>' for k in (1, .72, .45)), x, y)

# ---------- Desk and chair ----------
def chair(x, seat, back=None, floor=560, col="#475569", tall=210):   # office chair facing right: x is the middle of the seat, back is where its backrest stands
    b = x - 78 if back is None else back
    base = P(f"M{x - 70} {floor - 14} L{x} {floor - 40} L{x + 70} {floor - 14} M{x} {seat + 16} V{floor - 16}", s=INK, sw=16) + P(f"M{x - 70} {floor - 14} L{x} {floor - 40} L{x + 70} {floor - 14} M{x} {seat + 16} V{floor - 16}", s="#94a3b8", sw=9) + "".join(C(x + d, floor - 9, 10, INK) for d in (-70, 0, 70))
    return base + P(f"M{b + 4} {seat - 24} Q{b} {seat + 14} {x - 30} {seat + 14}", s=INK, sw=13) + R(b - 14, seat - tall, 26, tall - 26, col, 13, INK, 4) + R(x - 78, seat - 8, 160, 28, col, 14, INK, 4)
def desk(x, y, w, floor=560, leg=True): return (R(x + w - 34, y + 10, 18, floor - y - 10, "#a47a4d", 2, INK, 4) if leg else "") + R(x, y, w, 20, WOOD, 4, INK, 4)
def side_screen(x, y, h=150, a=-6, base=60):   # monitor seen from the side, facing left: x, y = middle of its foot
    return R(x - 40, y - 12, 96, 12, "#6b7280", 4, INK, 3) + R(x + 12, y - base - h/2, 14, base + h/2 - 8, "#6b7280", 2, INK, 3) + turn(a, R(x - 16, y - base - h, 24, h, "#1f2933", 5, INK, 4) + B(x - 17, y - base - h + 10, 7, h - 20, "#38bdf8"), x, y - base - h/2)
def side_laptop(x, y): return P(f"M{x} {y - 6} H{x + 120}", s=INK, sw=14) + P(f"M{x + 118} {y - 8} L{x + 158} {y - 92}", s=INK, sw=14) + P(f"M{x + 111} {y - 18} L{x + 146} {y - 90}", s="#38bdf8", sw=5)
def side_keys(x, y, w=86): return P(f"M{x} {y} V{y - 10} L{x + w} {y - 17} V{y} Z", "#374151", INK, 3)
def floor_line(w=800, y=560): return B(0, y, w, 600 - y, FLOOR) + P(f"M0 {y} H{w}", s="#a8a29e", sw=4)

# ---------- The two ways to sit ----------
def sit_well(dx=0, foot=560, screen=True, back=True, top=0):   # upright, with a straight back, level arms and flat feet
    a = foot - 560
    body = (chair(272, 414) if back else "") + desk(396, 352, 380) + (side_screen(640, 352, 150, -5, 56) if screen else "") + side_keys(430, 352) + sitter((292, 146), (278, 206), (264, 300), (270, 384), (306, 326), (446, 326), (428, 386), (424, 520 + a))
    return G(dx, 0, 1, body) if dx else body
def sit_badly():   # slouching over a low screen, with the feet off the floor
    return chair(232, 414, 142) + desk(396, 352, 300) + side_laptop(470, 352) + sitter((404, 206), (356, 226), (232, 228), (250, 384), (358, 356), (484, 336), (398, 392), (336, 500), "#b45309", "#334155", "sad", 24, "#1f2937")
# ---------- Marks ----------
def good(x, y, s=1.2): return G(x, y, s, C(0, 0, 40, OK, INK, 4) + P("M-20 2 L-6 18 L22 -16", s="#ffffff", sw=12))
def bad(x, y, s=1.2): return G(x, y, s, C(0, 0, 40, BAD, INK, 4) + P("M-16 -16 L16 16 M16 -16 L-16 16", s="#ffffff", sw=12))
def pic_tree(x, y, s=1): return G(x, y, s, R(-12, 0, 24, 70, "#92400e", 3, INK, 4) + C(-34, -20, 42, "#22c55e", INK, 4) + C(34, -20, 42, "#22c55e", INK, 4) + C(0, -54, 46, "#4ade80", INK, 4))
def sun(x, y, r=46): return "".join(P(f"M{x + (r + 14)*cos(a):.0f} {y + (r + 14)*sin(a):.0f} L{x + (r + 38)*cos(a):.0f} {y + (r + 38)*sin(a):.0f}", s="#f59e0b", sw=9) for a in [i*pi/6 for i in range(12)]) + C(x, y, r, "#fde047", "#b45309", 5)
def frame(x, y, w, h, inside=""):   # window with a view
    return R(x, y, w, h, "#bae6fd", 3, INK, 4) + inside + P(f"M{x + w/2} {y} V{y + h}", s="#ffffff", sw=12) + R(x, y, w, h, "none", 3, "#ffffff", 16) + R(x - 8, y - 8, w + 16, h + 16, "none", 4, INK, 4)
def bubble(x, y, w, h, tip, text=(), size=36, fill="#ffffff"):   # speech bubble with its point at tip
    cx = x + w/2; return P(f"M{cx - 26} {y + h - 6} L{tip[0]} {tip[1]} L{cx + 22} {y + h - 6} Z", fill, INK, 4) + R(x, y, w, h, fill, 26, INK, 4) + P(f"M{cx - 23} {y + h - 2} H{cx + 19}", s=fill, sw=9) + "".join(mid(cx, y + h/2 + (i - (len(text) - 1)/2)*size*1.12 + size*.35, t, size, INK, True) for i, t in enumerate(text))
