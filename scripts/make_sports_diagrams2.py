"""Diagrams for five more Sports guides (all drafts):
pump-up-a-sports-ball, lace-running-shoes-with-a-heel-lock, hold-a-tennis-racket-eastern-grip,
set-up-a-badminton-net, fit-football-shin-pads.

Run from the project folder:  python3 -I scripts/make_sports_diagrams2.py
Writes the SVGs to images/ and the alt text (same as each SVG's <desc>) to scripts/sports_alts2.json.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sports_diagrams as m  # noqa  (shares the helpers and the save() function)
from make_sports_diagrams import *  # noqa

good, bad, lines = m.good, m.bad, m.lines
AMBER_L = "#f59e0b"
BALL_C = "#fdba74"
SEAM = "#9a3412"
GREY_T = "#475569"


def ellipse(cx, cy, rx, ry, fill="none", stroke=INK, sw=3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def ring_dash(cx, cy, r, color="#15803d"):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="6 5"/>'


def ball_parts(cx, cy, r):
    """A plain ball with four seams (no brand marks)."""
    return [C(cx, cy, r, fill=BALL_C, stroke=INK, sw=4),
            L(cx, cy - r, cx, cy + r, SEAM, 3),
            P(f"M{cx - r} {cy} Q{cx} {cy + r * 0.45} {cx + r} {cy}", stroke=SEAM, sw=3),
            P(f"M{cx - r * 0.64} {cy - r * 0.77} Q{cx - r * 0.36} {cy} {cx - r * 0.64} {cy + r * 0.77}", stroke=SEAM, sw=3),
            P(f"M{cx + r * 0.64} {cy - r * 0.77} Q{cx + r * 0.36} {cy} {cx + r * 0.64} {cy + r * 0.77}", stroke=SEAM, sw=3)]


# ====================================================================== 1. PUMP UP A BALL
def pump_hero():
    floor = 272
    body = [T(260, 22, "Pumping up a ball with a hand pump", 14, bold=True, fill=TEAL), L(20, floor, 500, floor, GREY, 2)]
    body += [R(70, 128, 36, 130, "#cbd5e1", INK, 3, 4), R(50, 258, 76, 14, "#94a3b8", INK, 3, 3)]
    body += [L(88, 128, 88, 78, "#94a3b8", 7), R(60, 62, 56, 14, AMBER_L, "#92400e", 3, 4)]
    body += [C(88, 178, 17, fill="#ffffff", stroke=INK, sw=3), L(88, 178, 99, 168, RED, 3), C(88, 178, 2.5, fill=INK, stroke=INK, sw=1)]
    body += [P("M106 244 Q160 272 230 246", stroke=INK, sw=6)]
    body += [L(230, 246, 308, 214, "#94a3b8", 5)]
    body += ball_parts(372, 206, 66)
    body += [C(308, 214, 5, fill="#111827", stroke="#111827", sw=1)]
    body += [T(200, 122, "Pressure gauge", 13, bold=True)] + leader(150, 128, 104, 172)
    body += [T(176, 44, "Pump handle", 13, bold=True)] + leader(136, 50, 118, 68)
    body += [T(170, 296, "Hose", 13, bold=True)] + leader(170, 284, 165, 259)
    body += [T(420, 66, "Needle: wet it and push it", 13, bold=True), T(420, 82, "straight into the valve", 13, bold=True)] + leader(366, 92, 312, 210)
    body += [T(372, 128, "Ball", 13, bold=True)]
    m.save("pump-up-a-sports-ball.svg", "Pumping up a ball with a hand pump",
           "A hand pump with a handle and a round pressure gauge on its barrel. A hose runs from the pump to a needle that goes straight into the valve of a ball standing on the floor. Labels say pump handle, pressure gauge, hose, ball, and needle: wet it and push it straight into the valve.",
           520, 306, body)


def pump_step1():
    body = [T(260, 24, "Find the pressure on the ball", 15, bold=True, fill=TEAL)]
    body += ball_parts(140, 132, 84)
    body += [C(184, 80, 6, fill="#111827", stroke="#111827", sw=1)]
    body += [R(154, 96, 70, 26, "#fff7ed", SEAM, 2, 6), T(189, 114, "7-9 PSI", 13, bold=True, fill=SEAM)]
    body += leader(300, 70, 190, 100) if False else []
    body += [T(140, 238, "Example label only: yours may differ", 12, fill=GREY_T)]
    body += lines(300, 86, ["The pressure is printed on", "the ball, usually next to", "the valve."], 14, 22, anchor="start", bold=True)
    body += lines(300, 170, ["It is shown in psi or bar.", "Pump to that number, not more."], 13, 20, anchor="start", fill=GREY_T)
    body += [L(296, 138, 232, 108, GREY, 1.5), C(232, 108, 3, fill=GREY, stroke=GREY, sw=1)] if False else []
    m.save("pump-up-a-sports-ball-step1.svg", "Finding the pressure on the ball",
           "A plain ball with a small dark valve near its top. Next to the valve is a printed label reading 7-9 PSI, shown as an example only. Text says the pressure is printed on the ball, usually next to the valve, that it is shown in psi or bar, and to pump to that number, not more.",
           520, 252, body)


def pump_step4():
    body = [T(260, 22, "Push the needle in straight", 15, bold=True, fill=TEAL)]
    body += [R(14, 40, 240, 176, "#f0fdf4", GREEN, 2, 10), R(266, 40, 240, 176, "#fef2f2", RED, 2, 10)]
    body += good(40, 66) + bad(292, 66)
    # straight
    body += [C(196, 132, 52, fill=BALL_C, stroke=INK, sw=4), C(144, 132, 5, fill="#111827", stroke="#111827", sw=1)]
    body += [L(34, 132, 142, 132, "#94a3b8", 6), L(30, 132, 52, 132, INK, 8)]
    body += [T(134, 70, "Straight in", 14, bold=True, fill=GREEN)]
    body += [T(134, 206, "Slowly, with no twisting", 12, bold=True, fill=GREEN)]
    # angled
    body += [C(448, 132, 52, fill=BALL_C, stroke=INK, sw=4), C(396, 132, 5, fill="#111827", stroke="#111827", sw=1)]
    body += [L(292, 92, 394, 128, "#94a3b8", 6), L(288, 90, 308, 97, INK, 8)]
    body += [T(386, 70, "At an angle", 14, bold=True, fill=RED)]
    body += [T(386, 206, "Can damage the valve", 12, bold=True, fill=RED)]
    body += [T(260, 244, "Wet the needle first: it slides in more easily.", 13, bold=True)]
    m.save("pump-up-a-sports-ball-step4.svg", "A needle pushed in straight compared with one at an angle",
           "Two panels. In the left panel, marked as good, a pump needle goes straight into the valve of a ball, with the text straight in, slowly, with no twisting. In the right panel, marked as wrong, the needle comes in at an angle, with the text at an angle: can damage the valve. Text underneath says to wet the needle first because it slides in more easily.",
           520, 262, body)


def pump_step6():
    cx, cy = 140, 140
    body = [T(260, 24, "Stop when the needle reaches the right pressure", 15, bold=True, fill=TEAL)]
    body += [C(cx, cy, 90, fill="#ffffff", stroke=INK, sw=4)]

    def pt(f, r):
        a = math.radians(150 + 240 * f)
        return cx + r * math.cos(a), cy + r * math.sin(a)

    for k in range(11):
        x1, y1 = pt(k / 10, 80)
        x2, y2 = pt(k / 10, 70 if k % 5 else 64)
        body += [L(x1, y1, x2, y2, INK, 3 if k % 5 == 0 else 2)]
    a0, a1 = pt(0.55, 54), pt(0.68, 54)
    body += [P(f"M{a0[0]:.1f} {a0[1]:.1f} A54 54 0 0 1 {a1[0]:.1f} {a1[1]:.1f}", stroke="#16a34a", sw=12, cap="butt")]
    px, py = pt(0.615, 46)
    body += [L(cx, cy, px, py, RED, 4), C(cx, cy, 6, fill=INK, stroke=INK, sw=1)]
    body += [T(58, 232, "Low", 13, bold=True), T(222, 232, "High", 13, bold=True)]
    body += [T(cx, 264, "Green: the pressure printed on the ball", 12, bold=True, fill=GREEN)]
    body += lines(268, 92, ["Pump slowly. Stop every", "few strokes and read", "the gauge."], 14, 22, anchor="start", bold=True)
    body += lines(268, 186, ["No gauge? The ball should", "feel firm when you press it", "with your thumb."], 13, 20, anchor="start", fill=GREY_T)
    m.save("pump-up-a-sports-ball-step6.svg", "Stopping at the right pressure",
           "A round pressure gauge with a scale from low to high. A green zone marks the pressure printed on the ball and the needle points into it. Text says pump slowly and stop every few strokes to read the gauge, and that with no gauge the ball should feel firm when pressed with a thumb.",
           520, 280, body)


# ====================================================================== 2. HEEL LOCK LACING
def lace_panel(cx, stage, top=96):
    """Top view of a shoe's laces. stage 0 = normal criss-cross, 1 = a loop on each side, 2 = laces through the opposite loops."""
    xl, xr = cx - 58, cx + 58
    ys = [top + 34 * i for i in range(6)]
    ye = top - 34
    exl, exr = cx - 68, cx + 68
    lace = AMBER_L
    g = [R(cx - 96, top - 62, 192, 262, "#94a3b8", INK, 3, 28), R(cx - 34, top - 50, 68, 238, "#e2e8f0", "#64748b", 2, 10)]
    for y in ys:
        g += [C(xl, y, 6.5, fill="#f8fafc", stroke=INK, sw=2), C(xr, y, 6.5, fill="#f8fafc", stroke=INK, sw=2)]
    g += [C(exl, ye, 6.5, fill="#f8fafc", stroke=INK, sw=2), C(exr, ye, 6.5, fill="#f8fafc", stroke=INK, sw=2)]
    g += [L(xl, ys[5], xr, ys[5], lace, 5)]
    for i in range(5):
        g += [L(xl, ys[i], xr, ys[i + 1], lace, 5), L(xr, ys[i], xl, ys[i + 1], lace, 5)]
    if stage == 0:
        g += [L(xl, ys[0], xl + 8, ys[0] - 22, lace, 5), L(xr, ys[0], xr - 8, ys[0] - 22, lace, 5)]
        g += [ring_dash(exl, ye, 15), ring_dash(exr, ye, 15)]
    elif stage == 1:
        g += [L(xl, ys[0], exl, ye, lace, 5), L(xr, ys[0], exr, ye, lace, 5)]
        g += [ellipse(exl - 16, ye + 2, 17, 24, stroke=lace, sw=5), ellipse(exr + 16, ye + 2, 17, 24, stroke=lace, sw=5)]
        g += [L(exl, ye, cx - 12, ye - 22, lace, 5), L(exr, ye, cx + 12, ye - 22, lace, 5)]
    else:
        g += [L(xl, ys[0], exl, ye, lace, 5), L(xr, ys[0], exr, ye, lace, 5)]
        g += [ellipse(exl - 16, ye + 2, 17, 24, stroke=lace, sw=5), ellipse(exr + 16, ye + 2, 17, 24, stroke=lace, sw=5)]
        g += [L(exl, ye, exr + 6, ye + 6, "#d97706", 5), L(exr, ye, exl - 6, ye + 6, "#d97706", 5)]
        g += [C(exr + 6, ye + 6, 3, fill=INK, stroke=INK, sw=1), C(exl - 6, ye + 6, 3, fill=INK, stroke=INK, sw=1)]
        g += [arrow(exl - 22, ye + 34, exl - 22, ye + 84, TEAL, 4), arrow(exr + 22, ye + 34, exr + 22, ye + 84, TEAL, 4)]
    return g, (xl, xr, ys, ye, exl, exr)


def lace_hero():
    body = [T(260, 22, "A running shoe laced with a heel lock", 14, bold=True, fill=TEAL)]
    body += [R(66, 246, 394, 16, "#334155", INK, 2, 6)]
    body += [P("M70 252 L70 176 Q72 132 104 120 L150 112 L214 156 L372 190 Q448 196 456 234 L456 252 Z", fill="#e2e8f0", stroke=INK, sw=3)]
    body += [R(96, 30, 52, 94, SKIN, "#92400e", 2.5, 10)]
    body += [P("M96 122 Q122 102 150 114", stroke=INK, sw=3)]
    body += [P("M150 112 L172 92 L226 140 L214 156 Z", fill="#cbd5e1", stroke="#64748b", sw=2)]
    nx, ny = -0.36, 0.93
    base = lambda t: (172 + 168 * t, 114 + 66 * t)
    pts = []
    for i in range(5):
        bx, by = base(i / 4)
        pts.append(((bx + 11 * nx, by + 11 * ny), (bx - 11 * nx, by - 11 * ny)))
    for i in range(4):
        (a0, b0), (a1, b1) = pts[i], pts[i + 1]
        body += [L(a0[0], a0[1], b1[0], b1[1], AMBER_L, 4), L(b0[0], b0[1], a1[0], a1[1], AMBER_L, 4)]
    for a, b in pts:
        body += [C(a[0], a[1], 4, fill="#f8fafc", stroke=INK, sw=1.5), C(b[0], b[1], 4, fill="#f8fafc", stroke=INK, sw=1.5)]
    body += [ellipse(150, 96, 15, 10, stroke="#d97706", sw=4), C(158, 108, 4, fill="#f8fafc", stroke=INK, sw=1.5)]
    body += [T(330, 76, "Heel lock loops at the top", 13, bold=True)] + leader(278, 84, 158, 94)
    body += [T(380, 138, "Normal criss-cross lacing", 13, bold=True)] + leader(330, 146, 262, 160)
    body += [T(150, 288, "Heel held in place", 13, bold=True)] + leader(120, 276, 84, 214)
    m.save("lace-running-shoes-with-a-heel-lock.svg", "A running shoe laced with a heel lock",
           "Side view of a running shoe with a leg in it. The laces cross in the usual criss-cross pattern up the front, and a small loop sits at the top eyelet beside the ankle. Labels say heel lock loops at the top, normal criss-cross lacing, and heel held in place.",
           520, 306, body)


def lace_step2():
    cx = 170
    g, (xl, xr, ys, ye, exl, exr) = lace_panel(cx, 0)
    body = [T(260, 22, "Lace as normal, but leave the top eyelet empty", 14, bold=True, fill=TEAL)] + g
    body += [T(400, 110, "Criss-cross as usual,", 13, bold=True), T(400, 128, "up to the last eyelet", 13, bold=True), T(400, 146, "in the main row", 13, bold=True)] + leader(340, 156, cx + 10, ys[2] + 14)
    body += [T(400, 56, "Leave the extra top", 13, bold=True), T(400, 74, "eyelets empty", 13, bold=True)] + leader(344, 66, exr + 10, ye)
    m.save("lace-running-shoes-with-a-heel-lock-step2.svg", "Lacing as normal, with the top eyelet empty",
           "A view from above of a shoe with the laces criss-crossed up to the last eyelet of the main row. Two extra eyelets sit slightly above and outside the top pair, circled with dashed green rings and left empty. Text says to criss-cross as usual up to the last eyelet in the main row and to leave the extra top eyelets empty.",
           520, 310, body)


def lace_step3():
    cx = 170
    g, (xl, xr, ys, ye, exl, exr) = lace_panel(cx, 1)
    body = [T(260, 22, "Make a small loop on each side", 14, bold=True, fill=TEAL)] + g
    body += [T(400, 60, "Thread each lace through", 13, bold=True), T(400, 78, "the top eyelet on its own", 13, bold=True), T(400, 96, "side to make a small loop", 13, bold=True)] + leader(346, 104, exr + 26, ye + 6)
    body += [T(400, 168, "Keep the free ends", 13, bold=True), T(400, 186, "pointing up", 13, bold=True)] + leader(346, 176, cx + 10, ye - 18)
    m.save("lace-running-shoes-with-a-heel-lock-step3.svg", "A small loop on each side",
           "A view from above of a shoe. Each lace goes through the top extra eyelet on its own side and forms a small loop outside the shoe. The free lace ends point up towards the middle. Text says to thread each lace through the top eyelet on its own side to make a small loop, and to keep the free ends pointing up.",
           520, 310, body)


def lace_step4():
    cx = 170
    g, (xl, xr, ys, ye, exl, exr) = lace_panel(cx, 2)
    body = [T(260, 22, "Cross the laces through the loops, then pull down", 14, bold=True, fill=TEAL)] + g
    body += [T(400, 70, "Each lace end goes", 13, bold=True), T(400, 88, "through the loop on", 13, bold=True), T(400, 106, "the opposite side", 13, bold=True)] + leader(346, 114, cx + 4, ye + 4)
    body += [T(400, 190, "Pull both ends down", 13, bold=True), T(400, 208, "until the loops are snug", 13, bold=True)] + leader(346, 196, exr + 24, ye + 60)
    m.save("lace-running-shoes-with-a-heel-lock-step4.svg", "Laces crossed through the opposite loops",
           "A view from above of a shoe. The left lace end crosses over and goes through the loop on the right side, and the right lace end goes through the loop on the left side. Two arrows beside the loops point down. Text says each lace end goes through the loop on the opposite side, and to pull both ends down until the loops are snug.",
           520, 310, body)


# ====================================================================== 3. TENNIS GRIP
def octagon_pts(cx, cy, ap):
    rr = ap / math.cos(math.radians(22.5))
    return [(cx + rr * math.cos(math.radians(-112.5 + 45 * k)), cy + rr * math.sin(math.radians(-112.5 + 45 * k))) for k in range(8)]


def octagon(cx, cy, ap, numbers=True, num_r=13, mark=None, mark_color="#16a34a"):
    pts = octagon_pts(cx, cy, ap)
    g = [f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="#fcd34d" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>']
    if mark:
        k = mark - 1
        (x1, y1), (x2, y2) = pts[(k - 1) % 8 + 0 if False else (k) % 8], pts[(k + 1) % 8]
        g += [L(x1, y1, x2, y2, mark_color, 9)]
    if numbers:
        for k in range(8):
            a = math.radians(-90 + 45 * k)
            nx, ny = cx + (ap - 22) * math.cos(a), cy + (ap - 22) * math.sin(a)
            g += [C(nx, ny, num_r, fill="#ffffff", stroke=INK, sw=2), T(nx, ny + 5, str(k + 1), 14 if num_r > 11 else 11, bold=True)]
    return g


def tennis_hero():
    cx, cy, ap = 190, 178, 96
    body = [T(260, 22, "The 8 sides (bevels) of a racket handle", 14, bold=True, fill=TEAL)]
    body += [T(cx, 54, "Seen from the end of the handle, racket head pointing up", 12, fill=GREY_T)]
    pts = octagon_pts(cx, cy, ap)
    body += octagon(cx, cy, ap)
    # bevel 3 is the right-hand face: pts[3] -> pts[4]? vertex k sits at -112.5+45k, so face 3 (angle 0) lies between vertex 2 and 3
    (x1, y1), (x2, y2) = pts[2], pts[3]
    body += [L(x1, y1, x2, y2, "#16a34a", 10)]
    body += [C(cx + ap - 54, cy, 14, fill=SKIN, stroke="#92400e", sw=3)]
    body += [T(400, 126, "Right-handed:", 13, bold=True, fill=GREEN), T(400, 144, "the base knuckle of", 13, bold=True, fill=GREEN), T(400, 162, "your index finger", 13, bold=True, fill=GREEN), T(400, 180, "goes on bevel 3", 13, bold=True, fill=GREEN)]
    body += leader(342, 190, cx + ap - 42, cy + 6)
    body += [T(400, 236, "Left-handed: bevel 7", 13, bold=True, fill=GREY_T), T(400, 254, "(the opposite side)", 12, fill=GREY_T)]
    body += [T(cx, 304, "Bevel 1 is the flat top.", 12, fill=GREY_T)] if False else []
    m.save("hold-a-tennis-racket-eastern-grip.svg", "The eight bevels of a tennis racket handle",
           "The end of a tennis racket handle drawn as an octagon with its eight sides numbered 1 to 8 clockwise, bevel 1 being the flat side at the top when the racket head points up. The right-hand side, bevel 3, is highlighted in green with a dot for the base knuckle of the index finger. Text says right-handed players put the base knuckle of the index finger on bevel 3, and left-handed players use bevel 7, the mirror image.",
           520, 300, body)


def racket_face(cx, cy, rx=56, ry=72):
    g = [ellipse(cx, cy, rx, ry, fill="#f8fafc", stroke=INK, sw=7)]
    for dx in range(-42, 43, 14):
        h = (ry - 6) * math.sqrt(max(0, 1 - (dx / (rx - 4)) ** 2))
        g += [L(cx + dx, cy - h, cx + dx, cy + h, GREY, 1.5)]
    for dy in range(-56, 57, 14):
        w = (rx - 6) * math.sqrt(max(0, 1 - (dy / (ry - 4)) ** 2))
        g += [L(cx - w, cy + dy, cx + w, cy + dy, GREY, 1.5)]
    return g


def tennis_slide():
    cx = 130
    body = [T(260, 22, "Palm on the strings, then slide down to the handle", 14, bold=True, fill=TEAL)]
    body += racket_face(cx, 112)
    body += [R(cx - 6, 184, 12, 32, "#94a3b8", INK, 2, 3), R(cx - 12, 214, 24, 74, "#b45309", INK, 3, 6), R(cx - 14, 286, 28, 8, "#78350f", INK, 2, 3)]
    # hand flat on the strings
    for i, fx in enumerate((cx - 26, cx - 13, cx, cx + 13)):
        body += [R(fx - 6, 52 + (0 if i in (1, 2) else 8), 12, 44, SKIN, "#92400e", 2, 6)]
    body += [R(cx - 32, 88, 64, 72, SKIN, "#92400e", 2.5, 16), R(cx + 28, 112, 30, 12, SKIN, "#92400e", 2, 6)]
    body += [arrow(cx + 74, 140, cx + 74, 244, TEAL, 4)]
    body += [f'<rect x="{cx - 24}" y="226" width="48" height="56" rx="12" fill="none" stroke="#15803d" stroke-width="3" stroke-dasharray="6 5"/>']
    body += lines(250, 84, ["1  Hold the racket with the", "    strings facing sideways.", "    Lay your playing hand flat", "    on the strings."], 13, 20, anchor="start", bold=True)
    body += lines(250, 190, ["2  Slide your hand down the", "    shaft to the handle."], 13, 20, anchor="start", bold=True)
    body += lines(250, 252, ["3  Close your fingers round it,", "    as if shaking hands."], 13, 20, anchor="start", bold=True)
    m.save("hold-a-tennis-racket-eastern-grip-step3.svg", "Sliding your hand from the strings to the handle",
           "A tennis racket seen face on, held upright, with an open hand flat on the strings. A teal arrow beside the shaft points down to a dashed green box around the handle, where the hand ends up. Text gives three steps: hold the racket with the strings facing sideways and lay your playing hand flat on the strings, slide your hand down the shaft to the handle, and close your fingers round it as if shaking hands.",
           520, 306, body)


def tennis_compare():
    body = [T(260, 22, "Which bevel is your knuckle on?", 14, bold=True, fill=TEAL)]
    body += [R(14, 40, 152, 204, "#f8fafc", GREY, 2, 10), R(184, 40, 152, 204, "#f0fdf4", GREEN, 2.5, 10), R(354, 40, 152, 204, "#f8fafc", GREY, 2, 10)]
    for cx, k, name, col in ((90, 2, "Bevel 2", INK), (260, 3, "Bevel 3", GREEN), (430, 4, "Bevel 4", INK)):
        pts = octagon_pts(cx, 120, 50)
        body += octagon(cx, 120, 50, numbers=False)
        (x1, y1), (x2, y2) = pts[k - 1], pts[k]
        body += [L(x1, y1, x2, y2, "#16a34a" if k == 3 else "#475569", 9)]
        a = math.radians(-90 + 45 * (k - 1))
        body += [C(cx + 30 * math.cos(a), 120 + 30 * math.sin(a), 8, fill=SKIN, stroke="#92400e", sw=2.5)]
        body += [T(cx, 200, name, 14, bold=True, fill=col)]
    body += [T(90, 222, "Continental", 13), T(260, 222, "Eastern (this guide)", 13, bold=True, fill=GREEN), T(430, 222, "Semi-Western", 13)]
    body += [T(260, 270, "Right-handed players. Left-handed players mirror it:", 13, bold=True), T(260, 288, "bevels 8, 7 and 6.", 13, bold=True)]
    m.save("hold-a-tennis-racket-eastern-grip-step5.svg", "Different bevels give different grips",
           "Three octagon drawings of a racket handle end, each with a dot for the base knuckle of the index finger. In the first the dot is on bevel 2, the Continental grip. In the middle one, highlighted in green, it is on bevel 3, the Eastern grip used in this guide. In the third it is on bevel 4, the Semi-Western grip. Text says these are for right-handed players and left-handed players mirror them, using bevels 8, 7 and 6.",
           520, 300, body)


# ====================================================================== 4. BADMINTON NET
def net_hero():
    floor = 270
    body = [T(260, 22, "A badminton net, seen from the end of the court", 14, bold=True, fill=TEAL), L(20, floor, 500, floor, GREY, 2)]
    x0, x1, ytop, yc = 100, 420, 122, 134
    cxm = (x0 + x1) / 2

    def yt(t):
        return (1 - t) ** 2 * ytop + 2 * t * (1 - t) * (2 * yc - ytop) + t * t * ytop

    def xt(t):
        return x0 + (x1 - x0) * t

    depth = 72
    top_pts = [(xt(i / 40), yt(i / 40)) for i in range(41)]
    poly = top_pts + [(x, y + depth) for x, y in reversed(top_pts)]
    body += [f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in poly)}" fill="#e0f2fe" stroke="{INK}" stroke-width="2"/>']
    for i in range(1, 32):
        t = i / 32
        body += [L(xt(t), yt(t), xt(t), yt(t) + depth, "#7dd3fc", 1)]
    for d in range(14, depth, 14):
        body += [P("M" + " L".join(f"{x:.1f} {y + d:.1f}" for x, y in top_pts[::2]), stroke="#7dd3fc", sw=1)]
    body += [P("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in top_pts), stroke="#ffffff", sw=5), P("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in top_pts), stroke=INK, sw=2)]
    for px in (x0, x1):
        body += [R(px - 7, ytop - 2, 14, floor - ytop + 2, "#a8a29e", "#57534e", 2, 2), R(px - 30, floor - 8, 60, 8, "#a8a29e", "#57534e", 2, 2)]
    # height marks
    body += [arrow(52, floor, 52, ytop, GREY_T, 2), arrow(52, ytop, 52, floor, GREY_T, 2)]
    body += [T(52, 104, "1.55 m", 13, bold=True)]
    body += [arrow(cxm, floor, cxm, yc, GREY_T, 2), arrow(cxm, yc, cxm, floor, GREY_T, 2)]
    body += [R(cxm + 8, 214, 110, 24, "#ffffff", "#ffffff", 0), T(cxm + 62, 232, "1.524 m (5 ft)", 13, bold=True)]
    body += [T(cxm, 52, "Top cord pulled tight", 13, bold=True)] + leader(cxm, 60, cxm, yc - 2)
    body += [T(466, 150, "Post on the", 13, bold=True), T(466, 166, "side line", 13, bold=True)] + leader(466, 176, x1 + 8, 214)
    body += [T(cxm, 298, "The middle sits a little lower than the posts (drawn exaggerated here).", 12, fill=GREY_T)]
    m.save("set-up-a-badminton-net.svg", "A badminton net with its heights marked",
           "Front view of a badminton net hung between two posts standing on the floor. An arrow beside the left post is marked 1.55 m. An arrow in the middle of the net is marked 1.524 m, 5 feet. The top cord is pulled tight and sags very slightly in the middle, drawn exaggerated. Labels say top cord pulled tight and post on the side line. Text underneath says the middle sits a little lower than the posts.",
           520, 310, body)


def net_step1():
    sc = 30
    x0, y0 = 59, 74
    w, h = 13.4 * sc, 6.1 * sc
    body = [T(260, 22, "Where the posts go (court seen from above)", 14, bold=True, fill=TEAL)]
    body += [R(x0, y0, w, h, "#dbeafe", "#475569", 3, 2)]
    sing = (6.1 - 5.18) / 2 * sc
    body += [L(x0, y0 + sing, x0 + w, y0 + sing, "#475569", 2), L(x0, y0 + h - sing, x0 + w, y0 + h - sing, "#475569", 2)]
    nx = x0 + w / 2
    body += [L(nx, y0 - 14, nx, y0 + h + 14, TEAL, 5)]
    body += [C(nx, y0, 9, fill=AMBER_L, stroke="#92400e", sw=2.5), C(nx, y0 + h, 9, fill=AMBER_L, stroke="#92400e", sw=2.5)]
    body += [T(nx, 54, "Net line: the middle of the court", 13, bold=True, fill=TEAL)]
    body += [T(122, 292, "Post on the outer side line", 13, bold=True)] + leader(190, 282, nx - 6, y0 + h + 6)
    body += [T(400, 292, "Post on the outer side line", 13, bold=True)] + leader(344, 282, nx + 6, y0 + h + 6)
    body += [T(150, 112, "Inner line (singles)", 12, bold=True, fill=GREY_T)]
    body += [T(150, 232, "Outer line (doubles)", 12, bold=True, fill=GREY_T)]
    body += [T(260, 322, "For singles too: the posts still go on the outer lines.", 13, bold=True)]
    m.save("set-up-a-badminton-net-step1.svg", "Where the badminton net posts go",
           "A badminton court seen from above, with an outer side line and a slightly inner singles line on each long side. A teal net line runs across the middle of the court. A post, drawn as an amber dot, stands on the outer side line at each end of the net line. Text says the net line is the middle of the court, that the posts go on the outer side lines, and that for singles the posts still go on the outer lines.",
           520, 336, body)


def net_step4():
    body = [T(260, 22, "No gaps between the net and the posts", 14, bold=True, fill=TEAL)]
    body += [R(14, 40, 240, 196, "#f0fdf4", GREEN, 2, 10), R(266, 40, 240, 196, "#fef2f2", RED, 2, 10)]
    body += good(40, 66) + bad(292, 66)
    # good: net edge tied to the post along its full depth
    body += [R(90, 84, 14, 106, "#a8a29e", "#57534e", 2, 2), R(104, 90, 130, 100, "#e0f2fe", INK, 2)]
    for yy in (100, 140, 180):
        body += [L(104, yy, 94, yy, "#0f6b6b", 4)]
    body += [T(150, 232, "Tied to the post along its full depth", 12, bold=True, fill=GREEN)] if False else []
    body += [T(134, 70, "Tied to the post", 14, bold=True, fill=GREEN)]
    # bad: a gap
    body += [R(342, 84, 14, 106, "#a8a29e", "#57534e", 2, 2), R(396, 90, 100, 100, "#e0f2fe", INK, 2)]
    body += [L(358, 140, 394, 140, RED, 2, "4 4"), arrow(376, 118, 376, 134, RED, 2)]
    body += [T(430, 70, "A gap", 14, bold=True, fill=RED), T(376, 108, "gap", 12, bold=True, fill=RED)]
    body += lines(134, 212, ["Tie the full depth of the net", "to each post if you need to."], 12, 16, fill=GREEN, bold=True)
    body += lines(386, 212, ["A shuttle can slip through", "or catch in the gap."], 12, 16, fill=RED, bold=True)
    m.save("set-up-a-badminton-net-step4.svg", "A net tied to the post compared with a gap",
           "Two close-up drawings of the end of a net beside a post. On the left, marked as good, the net edge is tied to the post in three places along its full depth. On the right, marked as wrong, there is a gap between the post and the net edge. Text says to tie the full depth of the net to each post if you need to, and that a shuttle can slip through or catch in a gap.",
           520, 250, body)


# ====================================================================== 5. SHIN PADS
def leg(cx, top=40, bottom=262, w=52):
    """Front view of a lower leg: thigh, knee, shin, ankle bone and a boot."""
    g = [R(cx - w / 2 - 6, top, w + 12, 76, SKIN, "#92400e", 2.5, 24), R(cx - w / 2, top + 60, w, bottom - top - 50, SKIN, "#92400e", 2.5, 18)]
    g += [C(cx, top + 48, 20, fill="#fde7cc", stroke="#92400e", sw=2.5)]
    g += [C(cx + w / 2 - 2, bottom - 14, 8, fill="#fde7cc", stroke="#92400e", sw=2.5)]
    g += [P(f"M{cx - w / 2 - 12} {bottom - 4} L{cx - w / 2 - 12} {bottom + 28} L{cx + 70} {bottom + 28} Q{cx + 84} {bottom + 14} {cx + 56} {bottom + 6} L{cx + w / 2 + 2} {bottom - 4} Z", fill="#334155", stroke=INK, sw=3)]
    return g


def shin_hero():
    cx = 190
    body = [T(260, 22, "A well-fitting shin pad", 14, bold=True, fill=TEAL)]
    body += [L(20, 298, 500, 298, GREY, 2)]
    body += leg(cx, 40, 270)
    knee_b, pad_t, pad_b, ankle = 108, 132, 236, 256
    body += [R(cx - 22, pad_t, 44, pad_b - pad_t, "#f1f5f9", "#475569", 3, 14), L(cx - 8, pad_t + 8, cx - 8, pad_t + 90, "#cbd5e1", 3)]
    body += [L(cx - 42, knee_b, cx - 42, pad_t, TEAL, 2), L(cx - 48, knee_b, cx - 36, knee_b, TEAL, 2), L(cx - 48, pad_t, cx - 36, pad_t, TEAL, 2)]
    body += lines(cx - 54, 116, ["About 5 cm", "below the knee"], 13, 16, anchor="end", bold=True, fill=TEAL)
    body += [L(cx + 42, pad_b, cx + 42, ankle, TEAL, 2), L(cx + 36, pad_b, cx + 48, pad_b, TEAL, 2), L(cx + 36, ankle, cx + 48, ankle, TEAL, 2)]
    body += lines(cx + 58, 240, ["About 2.5 cm above", "the ankle bone"], 13, 16, anchor="start", bold=True, fill=TEAL)
    body += [T(380, 130, "Pad sits on the shin bone,", 13, bold=True), T(380, 146, "at the front of the leg", 13, bold=True)] + leader(330, 154, cx + 20, 168)
    body += [T(260, 326, "Your socks then go over the top of the pad.", 13, bold=True)]
    m.save("fit-football-shin-pads.svg", "A shin pad fitted on the front of the leg",
           "Front view of a leg with a boot on. A shin pad covers the shin bone at the front of the leg. A double arrow at the top shows a gap of about 5 centimetres between the bottom of the knee and the top of the pad. A double arrow at the bottom shows a gap of about 2.5 centimetres between the bottom of the pad and the ankle bone. Text underneath says your socks then go over the top of the pad.",
           520, 340, body)


def shin_step1():
    cx = 150
    body = [T(260, 22, "Measure your shin", 15, bold=True, fill=TEAL)]
    body += [L(20, 298, 500, 298, GREY, 2)]
    body += leg(cx, 40, 270)
    pad_t, pad_b = 132, 236
    body += [R(cx + 34, pad_t, 16, pad_b - pad_t, AMBER_L, "#92400e", 2, 2)]
    for yy in range(pad_t + 8, pad_b, 12):
        body += [L(cx + 34, yy, cx + 42, yy, "#92400e", 1.5)]
    body += [L(cx - 40, pad_t, cx + 54, pad_t, GREY_T, 2, "5 4"), L(cx - 40, pad_b, cx + 54, pad_b, GREY_T, 2, "5 4")]
    body += [T(386, 112, "Start about 5 cm below", 13, bold=True), T(386, 128, "the bottom of the knee", 13, bold=True)] + leader(300, 124, cx + 56, pad_t)
    body += [T(386, 226, "Stop about 2.5 cm above", 13, bold=True), T(386, 242, "the ankle bone", 13, bold=True)] + leader(300, 236, cx + 56, pad_b)
    body += lines(386, 150, ["Read the length on", "the tape: it is the", "most a pad can be."], 13, 18, bold=True, fill=TEAL)
    m.save("fit-football-shin-pads-step1.svg", "Measuring the shin",
           "Front view of a leg with a tape measure running down the shin. Dashed lines mark the start, about 5 centimetres below the bottom of the knee, and the end, about 2.5 centimetres above the ankle bone. Text says to read the length on the tape, which is the most a pad can be.",
           520, 340, body)


def shin_step5():
    body = [T(260, 22, "Socks go over the pads", 15, bold=True, fill=TEAL)]
    body += [R(14, 40, 240, 262, "#fef2f2", RED, 2, 10), R(266, 40, 240, 262, "#f0fdf4", GREEN, 2, 10)]
    body += bad(40, 66) + good(292, 66)

    def leg_panel(x, sock_top):
        g = [R(x - 28, 80, 56, 170, SKIN, "#92400e", 2.5, 14)]
        g += [R(x - 22, 112, 44, 100, "#f1f5f9", "#475569", 3, 12)]
        g += [R(x - 31, sock_top, 62, 258 - sock_top, "#2563eb", "#1e3a8a", 2.5, 10), L(x - 31, sock_top + 12, x + 31, sock_top + 12, "#ffffff", 3)]
        return g

    body += leg_panel(134, 190)
    body += leg_panel(386, 100)
    body += [T(134, 70, "Pad sticking out", 14, bold=True, fill=RED), T(386, 70, "Pad fully covered", 14, bold=True, fill=GREEN)]
    body += lines(134, 286, ["The sock stops below the pad."], 12, 16, fill=RED, bold=True)
    body += lines(386, 286, ["The sock is pulled up over it."], 12, 16, fill=GREEN, bold=True)
    m.save("fit-football-shin-pads-step5.svg", "A pad sticking out of the sock compared with a covered pad",
           "Two drawings of a leg. On the left, marked as wrong, the sock stops below the shin pad so the top of the pad sticks out. On the right, marked as good, the sock is pulled up over the whole pad. Text says the pad is sticking out on the left and fully covered on the right.",
           520, 312, body)


def build():
    pump_hero(); pump_step1(); pump_step4(); pump_step6()
    lace_hero(); lace_step2(); lace_step3(); lace_step4()
    tennis_hero(); tennis_slide(); tennis_compare()
    net_hero(); net_step1(); net_step4()
    shin_hero(); shin_step1(); shin_step5()


if __name__ == "__main__":
    build()
    path = Path(__file__).resolve().parent / "sports_alts2.json"
    path.write_text(json.dumps(m.ALTS, indent=1, ensure_ascii=False), encoding="utf-8")
    print("Wrote", len(m.ALTS), "diagrams:", ", ".join(sorted(m.ALTS)))
