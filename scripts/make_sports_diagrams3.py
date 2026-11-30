"""Diagrams for five more Sports guides (all drafts):
do-a-push-up-with-good-form, hold-a-forearm-plank, do-a-bodyweight-squat,
fit-swimming-goggles, shoot-a-basketball-free-throw.

Run from the project folder:  python3 -I scripts/make_sports_diagrams3.py
Writes the SVGs to images/ and the alt text (same as each SVG's <desc>) to scripts/sports_alts3.json.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sports_diagrams as m  # noqa
from make_sports_diagrams import *  # noqa

good, bad, lines = m.good, m.bad, m.lines
GREY_T = "#475569"
TOP = "#0f6b6b"      # shirt
LEGC = "#334155"     # trousers
SK = "#fcd9b6"       # skin
SKS = "#92400e"
FLOOR = "#cbd5e1"


def seg(p, q, col, w):
    return L(p[0], p[1], q[0], q[1], col, w)


def head(x, y, r=14):
    return C(x, y, r, fill=SK, stroke=SKS, sw=2.5)


def figure_side(sh, hip, kn, an, toe, hand, elbow=None, head_pt=None, head_r=14):
    """Side-view person. Points are (x, y). Draws legs, torso, arm and head."""
    g = [seg(hip, kn, LEGC, 13), seg(kn, an, LEGC, 12), seg(an, toe, "#1e293b", 8)]
    g += [seg(hip, sh, TOP, 17)]
    if elbow:
        g += [seg(sh, elbow, SK, 8), seg(elbow, hand, SK, 8)]
    else:
        g += [seg(sh, hand, SK, 8)]
    if head_pt is None:
        dx, dy = sh[0] - hip[0], sh[1] - hip[1]
        n = math.hypot(dx, dy) or 1
        head_pt = (sh[0] + dx / n * 24, sh[1] + dy / n * 24)
    g += [head(head_pt[0], head_pt[1], head_r)]
    return g


def prone_body(sh, hip, an, toe, hand, elbow, fore=None, head_pt=None):
    """Push-up or plank position, facing right. fore = forearm-on-floor hand (x, y)."""
    g = [seg(hip, an, LEGC, 13), seg(an, toe, "#1e293b", 8), seg(sh, hip, TOP, 17)]
    g += [seg(sh, elbow, SK, 8), seg(elbow, hand, SK, 8)]
    if head_pt is None:
        dx, dy = sh[0] - hip[0], sh[1] - hip[1]
        n = math.hypot(dx, dy)
        head_pt = (sh[0] + dx / n * 24, sh[1] + dy / n * 24 - 2)
    g += [head(head_pt[0], head_pt[1], 13)]
    return g


# ====================================================================== 1. PUSH-UP
def pushup_pose(x0, floor, hip_dy=0, w=1.0):
    """High push-up position. x0 = x of the hands. hip_dy: +ve sags, -ve piked."""
    sh = (x0, floor - 84)
    an = (x0 - 300 * w, floor - 14)
    mid = ((sh[0] + an[0]) / 2, (sh[1] + an[1]) / 2 + hip_dy)
    toe = (an[0] - 8, floor - 3)
    g = prone_body(sh, mid, an, toe, (x0 + 3, floor - 4), (x0 + 1, floor - 44))
    g += [L(x0 - 14, floor - 2, x0 + 22, floor - 2, "#1e293b", 6)]
    return g, sh, mid, an


def pushup_hero():
    floor = 232
    body = [T(260, 22, "Push-up: the up position (side view)", 14, bold=True, fill=TEAL)]
    body += [L(20, floor, 500, floor, FLOOR, 3)]
    g, sh, mid, an = pushup_pose(410, floor)
    body += g
    body += [L(an[0] - 14, an[1] + 2, sh[0] + 30, sh[1] - 18, "#16a34a", 2, "6 5")]
    body += [T(120, 70, "Body in one straight line", 13, bold=True, fill=GREEN), T(120, 88, "from heels to shoulders", 13, bold=True, fill=GREEN)]
    body += [T(430, 62, "Hands under", 13, bold=True), T(430, 78, "your shoulders", 13, bold=True)] + leader(430, 86, 411, 148)
    body += [T(110, 276, "Toes on the floor", 13, bold=True)] + leader(120, 262, 108, 232)
    body += [T(420, 276, "Fingers point forward", 13, bold=True)] + leader(430, 262, 420, 232)
    m.save("do-a-push-up-with-good-form.svg", "The push-up up position from the side",
           "Side view of a person in the up position of a push-up, arms straight, hands flat on the floor under the shoulders and toes on the floor. A green dashed line shows the body in one straight line from the heels to the shoulders. Labels say body in one straight line from heels to shoulders, hands under your shoulders, toes on the floor, and fingers point forward.",
           520, 296, body)


def pushup_lines():
    body = [T(260, 22, "Check your body line", 15, bold=True, fill=TEAL)]
    panels = [(10, "Straight", 0, True), (180, "Hips sag", 26, False), (350, "Hips too high", -34, False)]
    for x, label, dy, ok in panels:
        body += [R(x, 40, 160, 214, "#f0fdf4" if ok else "#fef2f2", GREEN if ok else RED, 2, 10)]
        body += (good(x + 26, 66) if ok else bad(x + 26, 66))
        body += [T(x + 100, 71, label, 14, bold=True, fill=GREEN if ok else RED)]
        sh = (x + 124, 148)
        an = (x + 16, 196)
        mid = ((sh[0] + an[0]) / 2, (sh[1] + an[1]) / 2 + dy * 0.6)
        body += prone_body(sh, mid, an, (an[0] - 6, 206), (x + 126, 208), (x + 125, 178))
        body += [L(x + 6, 208, x + 154, 208, FLOOR, 3)]
        body += [L(an[0], an[1], sh[0], sh[1], "#16a34a" if ok else "#94a3b8", 2, "5 4")]
    body += [T(90, 232, "Hips on the line", 12, bold=True, fill=GREEN), T(260, 232, "Hips drop below it", 12, bold=True, fill=RED), T(430, 232, "Hips rise above it", 12, bold=True, fill=RED)]
    body += [T(260, 282, "Squeeze your tummy and bottom to keep the line.", 13, bold=True)]
    m.save("do-a-push-up-with-good-form-step3.svg", "Three body lines in a push-up",
           "Three side-view drawings of a push-up position. In the first, marked as good, the body is a straight line and the hips sit on a dashed guide line. In the second, marked as wrong, the hips sag below the line. In the third, marked as wrong, the hips rise above the line. Text says to squeeze your tummy and bottom to keep the line.",
           520, 300, body)


def pushup_low():
    floor = 232
    x0 = 410
    body = [T(260, 22, "Lower until your chest nearly touches the floor", 14, bold=True, fill=TEAL)]
    body += [L(20, floor, 500, floor, FLOOR, 3)]
    sh = (x0 - 4, floor - 40)
    an = (x0 - 300, floor - 14)
    mid = ((sh[0] + an[0]) / 2, (sh[1] + an[1]) / 2 + 2)
    body += prone_body(sh, mid, an, (an[0] - 8, floor - 3), (x0 + 3, floor - 4), (x0 - 50, floor - 70), head_pt=(x0 + 24, floor - 54))
    body += [L(x0 - 14, floor - 2, x0 + 22, floor - 2, "#1e293b", 6)]
    body += [arrow(x0 + 70, floor - 120, x0 + 70, floor - 56, TEAL, 4)]
    body += [T(150, 110, "Elbows bend and point back,", 13, bold=True), T(150, 128, "not out to the sides", 13, bold=True)] + leader(250, 134, x0 - 50, floor - 70)
    body += [T(430, 88, "Go slowly", 13, bold=True, fill=TEAL), T(430, 104, "and under control", 13, bold=True, fill=TEAL)]
    body += [T(260, 276, "Pause for a moment, then push the floor away until your arms are straight.", 13, bold=True)]
    m.save("do-a-push-up-with-good-form-step4.svg", "The bottom of a push-up",
           "Side view of a person at the bottom of a push-up, with the chest just above the floor, elbows bent and pointing back, and the body still in a straight line. A teal arrow shows the downward direction. Text says elbows bend and point back, not out to the sides, go slowly and under control, and pause for a moment, then push the floor away until your arms are straight.",
           520, 296, body)


# ====================================================================== 2. PLANK
def plank_pose(x0, floor, hip_dy=0):
    """Forearm plank facing right. x0 = x of the elbow."""
    sh = (x0, floor - 66)
    an = (x0 - 296, floor - 12)
    mid = ((sh[0] + an[0]) / 2, (sh[1] + an[1]) / 2 + hip_dy)
    g = [seg(mid, an, LEGC, 13), seg(an, (an[0] - 8, floor - 3), "#1e293b", 8), seg(sh, mid, TOP, 17)]
    g += [seg(sh, (x0, floor - 6), SK, 8), seg((x0, floor - 6), (x0 + 50, floor - 6), SK, 8)]
    g += [head(x0 + 26, floor - 86, 13)]
    return g, sh, mid, an


def plank_hero():
    floor = 232
    body = [T(260, 22, "The forearm plank (side view)", 14, bold=True, fill=TEAL)]
    body += [L(20, floor, 500, floor, FLOOR, 3), R(40, floor, 440, 8, "#e2e8f0", "#cbd5e1", 1, 3)]
    g, sh, mid, an = plank_pose(390, floor)
    body += g
    body += [L(an[0] - 12, an[1] + 2, sh[0] + 20, sh[1] - 12, "#16a34a", 2, "6 5")]
    body += [T(150, 80, "One straight line", 13, bold=True, fill=GREEN), T(150, 98, "from head to heels", 13, bold=True, fill=GREEN)]
    body += [T(410, 66, "Elbows directly", 13, bold=True), T(410, 82, "under shoulders", 13, bold=True)] + leader(410, 90, 391, 168)
    body += [T(420, 272, "Forearms flat, side by side", 13, bold=True)] + leader(430, 260, 420, 228)
    body += [T(110, 272, "Rest on your toes", 13, bold=True)] + leader(120, 260, 98, 228)
    m.save("hold-a-forearm-plank.svg", "A forearm plank from the side",
           "Side view of a person holding a forearm plank on a mat, resting on the forearms and toes. A green dashed line shows one straight line from the head to the heels. Labels say one straight line from head to heels, elbows directly under shoulders, forearms flat side by side, and rest on your toes.",
           520, 296, body)


def plank_lines():
    body = [T(260, 22, "Check your hips", 15, bold=True, fill=TEAL)]
    panels = [(10, "Straight", 0, True), (180, "Hips sag", 22, False), (350, "Hips too high", -30, False)]
    for x, label, dy, ok in panels:
        body += [R(x, 40, 160, 214, "#f0fdf4" if ok else "#fef2f2", GREEN if ok else RED, 2, 10)]
        body += (good(x + 26, 66) if ok else bad(x + 26, 66))
        body += [T(x + 100, 71, label, 14, bold=True, fill=GREEN if ok else RED)]
        g = [seg((x + 122, 154), (x + 72, 178 + dy * 0.6), TOP, 15), seg((x + 72, 178 + dy * 0.6), (x + 18, 200), LEGC, 12)]
        g += [seg((x + 18, 200), (x + 12, 208), "#1e293b", 7), seg((x + 122, 154), (x + 122, 206), SK, 7), seg((x + 122, 206), (x + 142, 206), SK, 7)]
        g += [head(x + 134, 138, 11)]
        body += g
        body += [L(x + 6, 210, x + 154, 210, FLOOR, 3)]
        body += [L(x + 18, 200, x + 122, 154, "#16a34a" if ok else "#94a3b8", 2, "5 4")]
    body += [T(90, 232, "Hips on the line", 12, bold=True, fill=GREEN), T(260, 232, "Back sags: strain", 12, bold=True, fill=RED), T(430, 232, "Bottom pushed up", 12, bold=True, fill=RED)]
    body += [T(260, 282, "Squeeze your tummy and bottom. Look at the floor between your hands.", 13, bold=True)]
    m.save("hold-a-forearm-plank-step4.svg", "A straight plank compared with sagging or raised hips",
           "Three small side views of a forearm plank. The first, marked as good, has hips on a dashed straight line from head to heels. The second, marked as wrong, has hips sagging below the line, which strains the back. The third, marked as wrong, has the bottom pushed up above the line. Text says to squeeze your tummy and bottom and look at the floor between your hands.",
           520, 300, body)


def plank_knees():
    floor = 222
    body = [T(260, 22, "Too hard? Rest on your knees instead", 14, bold=True, fill=TEAL)]
    body += [L(20, floor, 500, floor, FLOOR, 3), R(60, floor, 400, 8, "#e2e8f0", "#cbd5e1", 1, 3)]
    x0 = 380
    sh = (x0, floor - 66)
    kn = (x0 - 170, floor - 10)
    mid = ((sh[0] + kn[0]) / 2, (sh[1] + kn[1]) / 2)
    g = [seg(mid, kn, LEGC, 13), seg(kn, (kn[0] - 60, floor - 9), LEGC, 11), seg(sh, mid, TOP, 17)]
    g += [seg(sh, (x0, floor - 6), SK, 8), seg((x0, floor - 6), (x0 + 50, floor - 6), SK, 8), head(x0 + 26, floor - 86, 13)]
    body += g
    body += [L(kn[0] - 6, kn[1] + 2, sh[0] + 20, sh[1] - 12, "#16a34a", 2, "6 5")]
    body += [T(190, 84, "Still one straight line,", 13, bold=True, fill=GREEN), T(190, 102, "from head to knees", 13, bold=True, fill=GREEN)]
    body += [T(150, 266, "Knees on the mat", 13, bold=True)] + leader(190, 252, kn[0], floor - 4)
    body += [T(260, 296, "Build up to the full plank over a few weeks.", 13, bold=True)]
    m.save("hold-a-forearm-plank-step5.svg", "A plank on the knees",
           "Side view of a person holding an easier plank on the forearms and knees on a mat. A green dashed line shows one straight line from the head to the knees. Text says to keep one straight line from head to knees and to build up to the full plank over a few weeks.",
           520, 312, body)


# ====================================================================== 3. SQUAT
def squat_pose(x, floor, kind):
    if kind == "stand":
        an, kn, hip, sh, hand = (x, floor - 4), (x, floor - 62), (x, floor - 120), (x, floor - 170), (x + 8, floor - 112)
    elif kind == "mid":
        an, kn, hip, sh, hand = (x, floor - 4), (x + 20, floor - 56), (x - 20, floor - 90), (x - 6, floor - 140), (x + 36, floor - 140)
    else:
        an, kn, hip, sh, hand = (x, floor - 4), (x + 30, floor - 50), (x - 28, floor - 48), (x - 6, floor - 92), (x + 38, floor - 92)
    toe = (x + 26, floor - 4)
    g = figure_side(sh, hip, kn, an, toe, hand)
    return g


def squat_hero():
    floor = 262
    body = [T(260, 22, "The squat in three steps (side view)", 14, bold=True, fill=TEAL)]
    body += [L(20, floor, 500, floor, FLOOR, 3)]
    for x, kind in ((90, "stand"), (260, "mid"), (430, "low")):
        body += squat_pose(x, floor, kind)
    for x, n in ((90, 1), (260, 2), (430, 3)):
        body += [C(x - 66, 54, 13, fill=TEAL, stroke=TEAL), T(x - 66, 59, str(n), 14, bold=True, fill="#ffffff")]
    body += [T(90, 292, "Stand tall", 13, bold=True)]
    body += [T(260, 292, "Hips back, knees bend", 13, bold=True)]
    body += [T(430, 292, "Thighs about level", 13, bold=True), T(430, 308, "with the floor", 13, bold=True)]
    body += [L(396, floor - 52, 470, floor - 52, "#16a34a", 2, "6 5")]
    m.save("do-a-bodyweight-squat.svg", "The three positions of a bodyweight squat",
           "Three side views of the same person. In the first, numbered 1, they stand tall. In the second, numbered 2, the hips move back and the knees bend. In the third, numbered 3, the thighs are about level with the floor, shown by a green dashed line. Text under the pictures says stand tall, hips back and knees bend, and thighs about level with the floor.",
           520, 320, body)


def squat_stance():
    body = [T(260, 22, "Your feet: shoulder-width apart, toes slightly out", 14, bold=True, fill=TEAL)]
    body += [T(260, 52, "Seen from above", 12, fill=GREY_T)]
    cx = 260
    body += [R(cx - 62, 70, 124, 18, TOP, TOP, 1, 9), C(cx - 62, 79, 12, fill=TOP, stroke=TOP, sw=1), C(cx + 62, 79, 12, fill=TOP, stroke=TOP, sw=1)]
    body += [L(cx - 62, 96, cx - 62, 214, "#16a34a", 2, "6 5"), L(cx + 62, 96, cx + 62, 214, "#16a34a", 2, "6 5")]
    for sx, ang in ((cx - 62, -14), (cx + 62, 14)):
        body += [f'<g transform="translate({sx},176) rotate({ang})">' + R(-17, -34, 34, 78, "#475569", "#1e293b", 2, 14) + "</g>"]
    body += [arrow(cx - 60, 252, cx + 60, 252, TEAL, 3), arrow(cx + 60, 252, cx - 60, 252, TEAL, 3)]
    body += [T(cx, 276, "About shoulder-width", 13, bold=True, fill=TEAL)]
    body += lines(430, 150, ["Turn your toes out a", "little, about 11 and 1", "o'clock on a clock face."], 13, 18, bold=True)
    body += [T(100, 140, "Shoulders", 13, bold=True, fill=GREEN), T(100, 156, "line up", 13, bold=True, fill=GREEN), T(100, 172, "with feet", 13, bold=True, fill=GREEN)]
    m.save("do-a-bodyweight-squat-step1.svg", "Foot position for a squat",
           "A view from above of two shoes standing about shoulder-width apart, with the toes turned out a little. Green dashed lines run from the shoulders down to the feet. A double arrow underneath is labelled about shoulder-width. Text says to turn your toes out a little, about 11 and 1 o'clock on a clock face.",
           520, 290, body)


def knee_panel(x, ok):
    cx = x + 120
    hips = [(cx - 24, 118), (cx + 24, 118)]
    if ok:
        kn = [(cx - 46, 184), (cx + 46, 184)]
    else:
        kn = [(cx - 12, 184), (cx + 12, 184)]
    an = [(cx - 38, 246), (cx + 38, 246)]
    g = [seg((cx - 24, 104), (cx + 24, 104), TOP, 22)]
    for h, k, a, s in zip(hips, kn, an, (-1, 1)):
        g += [seg(h, k, LEGC, 15), seg(k, a, LEGC, 13), seg(a, (a[0] + s * 18, 252), "#1e293b", 9)]
        g += [L(a[0] + s * 18, 140, a[0] + s * 18, 252, "#16a34a" if ok else "#94a3b8", 2, "5 4")]
    return g


def squat_knees():
    body = [T(260, 22, "Keep your knees over your toes", 15, bold=True, fill=TEAL)]
    body += [R(14, 40, 240, 266, "#f0fdf4", GREEN, 2, 10), R(266, 40, 240, 266, "#fef2f2", RED, 2, 10)]
    body += good(40, 66) + bad(292, 66)
    body += knee_panel(14, True) + knee_panel(266, False)
    body += [T(150, 71, "Knees track out", 14, bold=True, fill=GREEN), T(402, 71, "Knees cave in", 14, bold=True, fill=RED)]
    body += lines(134, 280, ["Push your knees out", "over your toes."], 12, 15, fill=GREEN, bold=True)
    body += lines(386, 280, ["Knees falling inwards", "strain the joints."], 12, 15, fill=RED, bold=True)
    m.save("do-a-bodyweight-squat-step3.svg", "Knees tracking over the toes compared with knees caving in",
           "Two views of the legs from the front. On the left, marked as good, the knees point out over the toes, shown by green dashed lines. On the right, marked as wrong, the knees fall inwards towards each other. Text says to push your knees out over your toes, and that knees falling inwards strain the joints.",
           520, 320, body)


# ====================================================================== 4. GOGGLES
def goggles(cx, cy, scale=1.0, strap=True, gasket="#1e293b"):
    s = scale
    rx, ry = 54 * s, 40 * s
    g = []
    if strap:
        g += [L(cx - 66 * s - rx, cy, cx - 66 * s - rx - 70 * s, cy - 6 * s, "#475569", 8 * s), L(cx + 66 * s + rx, cy, cx + 66 * s + rx + 70 * s, cy - 6 * s, "#475569", 8 * s)]
    g += [R(cx - 14 * s, cy - 5 * s, 28 * s, 10 * s, "#fcd34d", "#92400e", 2, 4)]
    for sx in (-1, 1):
        ex = cx + sx * 66 * s
        g += [ellipse(ex, cy, rx, ry, fill="#bae6fd", stroke=gasket, sw=6 * s)]
        g += [ellipse(ex - sx * 12 * s, cy - 10 * s, 16 * s, 8 * s, fill="#ffffff", stroke="none", sw=0)]
    return g


def ellipse(cx, cy, rx, ry, fill="none", stroke="#334155", sw=3):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def goggles_hero():
    body = [T(260, 22, "Parts of a pair of swimming goggles", 14, bold=True, fill=TEAL)]
    body += goggles(260, 150, 1.0)
    body += [T(90, 66, "Strap: holds them on", 13, bold=True)] + leader(100, 74, 118, 147)
    body += [T(430, 66, "Lens", 13, bold=True)] + leader(430, 74, 330, 136)
    body += [T(430, 250, "Soft rim (gasket):", 13, bold=True), T(430, 266, "makes the seal", 13, bold=True)] + leader(420, 236, 304, 178)
    body += [T(260, 236, "Nose bridge", 13, bold=True)] + leader(260, 222, 260, 156)
    m.save("fit-swimming-goggles.svg", "The parts of swimming goggles",
           "Front view of a pair of swimming goggles with two lenses, a soft dark rim around each lens, a nose bridge joining them in the middle and a strap going out from each side. Labels say strap holds them on, lens, soft rim (gasket) makes the seal, and nose bridge.",
           520, 284, body)


def face(cx, cy):
    g = [ellipse(cx, cy, 92, 112, fill=SK, stroke=SKS, sw=3)]
    g += [P(f"M{cx - 4} {cy - 4} Q{cx - 12} {cy + 26} {cx + 2} {cy + 28}", stroke=SKS, sw=2.5)]
    g += [P(f"M{cx - 26} {cy + 62} Q{cx} {cy + 76} {cx + 26} {cy + 62}", stroke=SKS, sw=3)]
    return g


def goggles_suction():
    cx, cy = 150, 150
    body = [T(260, 22, "The suction test: no strap", 15, bold=True, fill=TEAL)]
    body += face(cx, cy)
    body += goggles(cx, cy - 22, 0.62, strap=False)
    body += [P(f"M{cx - 100} {cy - 22} Q{cx - 132} {cy + 40} {cx - 120} {cy + 110}", stroke="#475569", sw=5)]
    body += [P(f"M{cx + 100} {cy - 22} Q{cx + 132} {cy + 40} {cx + 120} {cy + 110}", stroke="#475569", sw=5)]
    body += lines(300, 80, ["1  Hold the goggles over your", "    eyes. Leave the strap hanging."], 13, 19, anchor="start", bold=True)
    body += lines(300, 142, ["2  Press them on gently,", "    then let go."], 13, 19, anchor="start", bold=True)
    body += lines(300, 204, ["3  They should stay on by", "    themselves for a second", "    or two."], 13, 19, anchor="start", bold=True)
    body += good(312, 272) + [T(336, 277, "Stays on: a good fit", 13, anchor="start", bold=True, fill=GREEN)]
    m.save("fit-swimming-goggles-step1.svg", "The goggle suction test",
           "A face with swimming goggles held over the eyes and the strap hanging loose at each side. Text gives three steps: hold the goggles over your eyes and leave the strap hanging, press them on gently and then let go, and they should stay on by themselves for a second or two. A green tick marks that staying on is a good fit.",
           520, 296, body)


def goggles_bridge():
    body = [T(260, 22, "If they hurt or leak near the nose, adjust the bridge", 14, bold=True, fill=TEAL)]
    body += [R(14, 40, 240, 226, "#fff7ed", "#c2410c", 2, 10), R(266, 40, 240, 226, "#eff6ff", "#1d4ed8", 2, 10)]
    body += goggles(134, 128, 0.5, strap=False) + goggles(386, 128, 0.5, strap=False)
    body += [arrow(134, 176, 134, 150, "#c2410c", 3), arrow(386, 176, 386, 150, "#1d4ed8", 3)]
    body += [T(134, 70, "Pinches the nose", 14, bold=True, fill="#c2410c")]
    body += lines(134, 204, ["Make the bridge longer,", "or try a bigger frame."], 13, 18, bold=True)
    body += [T(386, 70, "Leaks near the nose", 14, bold=True, fill="#1d4ed8")]
    body += lines(386, 204, ["Make the bridge shorter,", "or try a smaller frame."], 13, 18, bold=True)
    body += [T(260, 292, "Some goggles have a bridge you can swap or adjust.", 12, fill=GREY_T)]
    m.save("fit-swimming-goggles-step3.svg", "Adjusting the nose bridge",
           "Two panels, each with a pair of goggles seen from the front. In the left panel, headed pinches the nose, text says to make the bridge longer or try a bigger frame. In the right panel, headed leaks near the nose, text says to make the bridge shorter or try a smaller frame. Text underneath says some goggles have a bridge you can swap or adjust.",
           520, 306, body)


# ====================================================================== 5. FREE THROW
def freethrow_hero():
    sc = 9.0
    bx = 150    # backboard x
    body = [T(260, 22, "The free-throw line (court seen from above)", 14, bold=True, fill=TEAL)]
    base = bx - 4 * sc
    line = bx + 15 * sc
    top, bot = 60, 200
    body += [R(base, top, line - base, bot - top, "#fde68a", "#92400e", 2.5, 2)]
    body += [P(f"M{line} {top + 24} A{(bot - top) / 2 - 24} {(bot - top) / 2 - 24} 0 0 1 {line} {bot - 24}", stroke="#92400e", sw=2.5)]
    body += [L(line, top, line, bot, "#92400e", 4)]
    body += [L(bx, 100, bx, 160, INK, 6), C(bx + 14, 130, 9, fill="none", stroke="#b45309", sw=3)]
    body += [C(line + 16, 130, 11, fill=TOP, stroke=TOP, sw=1)]
    body += [arrow(line + 4, 224, bx + 2, 224, GREY_T, 2), arrow(bx + 2, 224, line + 4, 224, GREY_T, 2)]
    body += [T((bx + line) / 2, 246, "15 ft (4.6 m) from the backboard", 13, bold=True)]
    body += [T(bx, 184, "Backboard", 13, bold=True)] + leader(bx, 170, bx, 156)
    body += [T(bx + 66, 106, "Basket", 13, bold=True)] + leader(bx + 46, 110, bx + 20, 125)
    body += [T(line + 70, 76, "Free-throw line", 13, bold=True)] + leader(line + 70, 84, line, 100)
    body += [T(line + 60, 176, "You stand just behind", 13, anchor="start", bold=True), T(line + 60, 192, "the line, in the middle", 13, anchor="start", bold=True)] + leader(line + 58, 170, line + 20, 136)
    body += [T(bx + 100, 50, "Basket", 13, bold=True)] + leader(bx + 100, 56, bx + 20, 124) if False else []
    body += [T(bx + 34, 270, "Basket", 13, bold=True)] if False else []
    m.save("shoot-a-basketball-free-throw.svg", "A free-throw line on a basketball court from above",
           "A basketball court seen from above, showing the lane in front of the backboard and basket. The free-throw line crosses the end of the lane, and a double arrow shows it is 15 feet, 4.6 metres, from the backboard. A player stands just behind the line, in the middle. Labels say backboard, free-throw line, and you stand just behind the line, in the middle.",
           520, 262, body)


def freethrow_stance():
    body = [T(260, 22, "Your feet at the line (seen from above)", 14, bold=True, fill=TEAL)]
    body += [R(14, 80, 492, 12, "#e2e8f0", "#92400e", 2, 2), T(260, 74, "Free-throw line", 12, bold=True, fill="#92400e")]
    body += [arrow(260, 66, 260, 46, TEAL, 3)] if False else []
    body += [T(430, 48, "Basket this way", 12, bold=True, fill=TEAL), arrow(480, 76, 480, 52, TEAL, 3)] if False else []
    body += [T(70, 48, "Towards the basket", 12, bold=True, fill=TEAL), arrow(40, 76, 40, 54, TEAL, 3)] if False else []
    body += [R(204, 100, 34, 78, "#475569", "#1e293b", 2, 14)]
    body += [R(282, 130, 34, 78, "#475569", "#1e293b", 2, 14)]
    body += lines(190, 126, ["Shooting-side foot:", "at the line,", "not touching it"], 12, 16, anchor="end", bold=True)
    body += lines(330, 176, ["Other foot:", "a little further back"], 12, 16, anchor="start", bold=True)
    body += [T(260, 238, "Keep both feet behind the line. Put the middle of your body", 13, bold=True, fill=GREEN), T(260, 256, "on the middle of the line, facing the rim.", 13, bold=True, fill=GREEN)]
    m.save("shoot-a-basketball-free-throw-step2.svg", "Where to put your feet at the free-throw line",
           "A view from above of the free-throw line with two shoes behind it. The shooting-side foot is right at the line but not touching it, and the other foot is a little further back. Text says to keep both feet behind the line and to stand with the middle of your body on the middle of the line, facing the rim.",
           520, 268, body)


def freethrow_form():
    floor = 300
    body = [T(330, 22, "The shot: B.E.E.F.", 15, bold=True, fill=TEAL)]
    body += [L(20, floor, 500, floor, FLOOR, 3)]
    x = 90
    an, kn, hip, sh = (x, floor - 4), (x + 16, floor - 58), (x - 2, floor - 110), (x + 2, floor - 160)
    elbow, hand = (x + 22, floor - 168), (x + 40, floor - 214)
    g = figure_side(sh, hip, kn, an, (x + 26, floor - 4), hand, elbow=elbow, head_pt=(x + 2, floor - 188))
    g += [seg(sh, (x + 30, floor - 120), SK, 8)] if False else []
    body += g
    body += [C(hand[0] + 4, hand[1] - 20, 22, fill="#fdba74", stroke=INK, sw=3), L(hand[0] + 4, hand[1] - 42, hand[0] + 4, hand[1] + 2, SEAM_C, 2)]
    body += [L(20, 20, 20, 20, INK, 1)] if False else []
    rows = [("B", "Balance", ["Feet about shoulder-width apart,", "facing the basket."]),
            ("E", "Eyes", ["Look at the rim,", "not at the ball."]),
            ("E", "Elbow", ["Keep your shooting elbow in,", "under the ball."]),
            ("F", "Follow through", ["Reach towards the basket", "and hold the pose."])]
    y = 70
    for letter, word, text in rows:
        body += [C(230, y - 5, 14, fill=TEAL, stroke=TEAL), T(230, y, letter, 15, bold=True, fill="#ffffff")]
        body += [T(256, y - 2, word, 14, anchor="start", bold=True, fill=TEAL)]
        body += [T(256, y + 16, text[0], 12, anchor="start", fill=INK), T(256, y + 31, text[1], 12, anchor="start", fill=INK)]
        y += 62
    m.save("shoot-a-basketball-free-throw-step4.svg", "The shooting position, B.E.E.F.",
           "Side view of a player holding a basketball above the head with the shooting elbow bent under the ball. A list beside the player spells B.E.E.F.: Balance, with feet about shoulder-width apart facing the basket; Eyes, looking at the rim, not at the ball; Elbow, keeping the shooting elbow in under the ball; and Follow through, reaching towards the basket and holding it.",
           520, 320, body)


SEAM_C = "#9a3412"


def build():
    pushup_hero(); pushup_lines(); pushup_low()
    plank_hero(); plank_lines(); plank_knees()
    squat_hero(); squat_stance(); squat_knees()
    goggles_hero(); goggles_suction(); goggles_bridge()
    freethrow_hero(); freethrow_stance(); freethrow_form()


if __name__ == "__main__":
    build()
    path = Path(__file__).resolve().parent / "sports_alts3.json"
    path.write_text(json.dumps(m.ALTS, indent=1, ensure_ascii=False), encoding="utf-8")
    print("Wrote", len(m.ALTS), "diagrams")
