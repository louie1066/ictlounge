"""Diagrams for four more Cars guides: jump-start, key fob battery, hand car wash, brake fluid level.

Run from the project folder:  python3 -I scripts/make_car_diagrams2.py
Writes the SVGs to images/ and the alt text (same as each SVG's <desc>) to scripts/car_alts2.json.
Uses the helpers in bikelib.py and a few small ones from make_car_diagrams.py.
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa
from make_car_diagrams import num, lines, grp, good, bad  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}
RED_C = "#dc2626"     # red jump lead clamp
BLK_C = "#111827"     # black jump lead clamp
AMBER_F = "#f59e0b"   # brake fluid colour in the drawings (real fluid is clear to dark amber)
SOAP = "#93c5fd"


def save(name, title, desc, w, h, body):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def clamp(x, y, color):
    """Small crocodile clip centred on (x, y)."""
    return [R(x - 11, y - 8, 22, 16, color, INK, 2, 3), L(x - 7, y + 8, x - 7, y + 13, INK, 3), L(x, y + 8, x, y + 13, INK, 3), L(x + 7, y + 8, x + 7, y + 13, INK, 3)]


def terminal(x, y, sign):
    fill = RED_C if sign == "+" else BLK_C
    return [C(x, y, 11, fill=fill, stroke=INK, sw=2), T(x, y + 5, "+" if sign == "+" else "−", 16, bold=True, fill="#ffffff")]


def battery(x, y, w=110, h=60, plus_right=True):
    """Battery seen from above. Returns (shapes, (plus x, plus y), (minus x, minus y))."""
    px, mx = (x + w - 24, x + 24) if plus_right else (x + 24, x + w - 24)
    ty = y + 22
    return ([R(x, y, w, h, "#e2e8f0", INK, 3, 8)] + terminal(px, ty, "+") + terminal(mx, ty, "-"), (px, ty), (mx, ty))


def car_top(x, y, w, h, label=None):
    p = [R(x, y, w, h, "#f1f5f9", GREY, 3, 30), R(x + 16, y + h * 0.42, w - 32, h * 0.16, "#bfdbfe", GREY, 2, 8)]
    p += [R(x + 16, y + h * 0.62, w - 32, h * 0.22, "#e2e8f0", GREY, 2, 8)]
    if label:
        p.append(T(x + w / 2, y - 10, label, 14, bold=True))
    return p


# ------------------------------------------------------------------ 1. jump-start
def jump_main():
    body = car_top(30, 50, 210, 210) + car_top(280, 50, 210, 210)
    body += [T(80, 38, "Flat car", 14, bold=True), T(440, 38, "Working car", 14, bold=True)]
    body += [R(50, 66, 90, 70, "#cbd5e1", GREY, 2, 6), T(95, 110, "Engine", 13, fill="#64748b")]
    body += [R(380, 66, 90, 70, "#cbd5e1", GREY, 2, 6), T(425, 110, "Engine", 13, fill="#64748b")]
    b1, fp, fm = battery(150, 66, 80, 40, plus_right=True)
    b2, dp, dm = battery(290, 66, 80, 40, plus_right=False)
    body += b1 + b2
    # red lead: flat + to working +
    body += [P(f"M{fp[0]} {fp[1]-11} C{fp[0]} 30 {dp[0]} 30 {dp[0]} {dp[1]-11}", stroke=RED_C, sw=5)]
    body += clamp(fp[0], fp[1] - 16, RED_C)[:1] + clamp(dp[0], dp[1] - 16, RED_C)[:1]
    # black lead: working - to a bolt on the flat car's engine
    body += [P(f"M{dm[0]} {dm[1]+11} L{dm[0]} 232 L95 232 L95 150", stroke=BLK_C, sw=5)]
    body += [C(95, 136, 9, fill="#94a3b8", stroke=INK, sw=2)] + clamp(95, 146, BLK_C)[:1]
    body += num(fp[0] - 30, 52, 1) + num(dp[0] + 30, 52, 2) + num(dm[0] + 24, 124, 3) + num(66, 150, 4)
    body += [T(150, 250, "Bare metal bolt", 12, fill="#475569")]
    body += lines(260, 278, ["1 and 2: red to + on each battery.   3: black to − on the working car.", "4: black to bare metal on the flat car, away from its battery."], 12, 15, fill="#475569")
    save("jump-start-a-car-safely.svg", "Jump leads: where the four clamps go",
         "A top view of two cars side by side, a flat car on the left and a working car on the right. A red jump lead joins the plus terminals of the two batteries, marked 1 and 2. A black lead runs from the minus terminal of the working car's battery, marked 3, to a bare metal bolt on the engine of the flat car, marked 4. Text says red goes to plus on each battery, black goes to minus on the working car, and the last black clamp goes to bare metal on the flat car, away from its battery.",
         520, 300, body)


def jump_step2():
    body = car_top(50, 40, 150, 150, "Flat car") + car_top(320, 40, 150, 150, "Working car")
    body += [arrow(208, 115, 312, 115, TEAL, 4), arrow(312, 115, 208, 115, TEAL, 4)]
    body += [T(260, 90, "Leads must", 12, bold=True, fill=TEAL), T(260, 104, "reach", 12, bold=True, fill=TEAL), T(260, 140, "but cars must", 12, bold=True, fill=TEAL), T(260, 154, "not touch", 12, bold=True, fill=TEAL)]
    body += lines(260, 220, ["Both engines off, handbrake on, key out", "Manual: neutral. Automatic: P", "Lights, radio and heater off. Doors closed."], 13, 18, bold=False)
    save("jump-start-a-car-safely-step2.svg", "Park the two cars ready for the leads",
         "A top view of two cars parked side by side with a small gap between them, close enough for the jump leads to reach but not touching. Text says both engines off, handbrake on, key out, manual cars in neutral and automatics in P, with lights, radio and heater off and doors closed.",
         520, 280, body)


def jump_step3():
    body = []
    b, pp, mm = battery(40, 70, 200, 110, plus_right=False)
    body += [R(40, 70, 200, 110, "#e2e8f0", INK, 4, 10)] + terminal(85, 100, "+") + terminal(185, 100, "-")
    body += [T(85, 125, "Plus (+)", 14, bold=True, fill=RED_C), T(85, 142, "red cover", 12), T(85, 157, "or red mark", 12)]
    body += [T(185, 125, "Minus (−)", 14, bold=True), T(185, 142, "black cover", 12), T(185, 157, "or black mark", 12)]
    body += [T(140, 55, "Top of a car battery", 14, bold=True)]
    body += [R(300, 70, 190, 110, "#cbd5e1", GREY, 3, 10), T(395, 118, "Plastic cover", 14, bold=True, fill="#475569"), T(395, 138, "Unclip or lift it off", 12, fill="#475569")]
    body += [T(395, 55, "Sometimes hidden", 14, bold=True)]
    body += lines(260, 215, ["Some cars have a red-capped jump terminal instead.", "Your handbook shows where."], 13, 18, fill="#475569")
    save("jump-start-a-car-safely-step3.svg", "Finding the plus and minus terminals",
         "On the left, the top of a car battery with a red plus terminal and a black minus terminal, labelled red cover or red mark and black cover or black mark. On the right, a plastic cover that can hide the battery, with a note to unclip or lift it off. Text says some cars have a red-capped jump terminal instead and the handbook shows where.",
         520, 250, body)


def jump_step4():
    body = [T(260, 22, "Always in this order", 15, bold=True)]
    panels = [
        (15, 35, "1  Red to + on the flat battery", "bat", "+", RED_C, "Flat battery"),
        (265, 35, "2  Other red to + on the working battery", "bat", "+", RED_C, "Working battery"),
        (15, 190, "3  Black to − on the working battery", "bat", "-", BLK_C, "Working battery"),
        (265, 190, "4  Last black to bare metal on the flat car", "eng", "", BLK_C, "Engine of the flat car"),
    ]
    for px, py, title, kind, sign, col, foot in panels:
        body += [R(px, py, 240, 145, "#f8fafc", GREY, 2, 10), T(px + 120, py + 22, title, 12, bold=True)]
        if kind == "bat":
            b, pp, mm = battery(px + 75, py + 60, 90, 44, plus_right=True)
            body += b
            tx, ty = pp if sign == "+" else mm
            body += [L(tx, ty - 24, tx, py + 34, col, 5)] + clamp(tx, ty - 18, col)
        else:
            body += [R(px + 55, py + 62, 130, 44, "#cbd5e1", GREY, 2, 6), C(px + 120, py + 84, 9, fill="#94a3b8", stroke=INK, sw=2)]
            body += [L(px + 120, py + 64, px + 120, py + 34, col, 5)] + clamp(px + 120, py + 66, col)[:1]
        body += [T(px + 120, py + 135, foot, 11, fill="#64748b")]
    save("jump-start-a-car-safely-step4.svg", "The four connections in order",
         "Four small pictures in a grid, numbered in order. 1: a red clamp on the plus terminal of the flat battery. 2: the other red clamp on the plus terminal of the working battery. 3: a black clamp on the minus terminal of the working battery. 4: the last black clamp on a bare metal bolt on the engine of the flat car.",
         520, 345, body)


def jump_step8():
    body = []
    body += [R(20, 30, 230, 230, "#f0fdf4", GREEN, 3, 12), R(270, 30, 230, 230, "#fef2f2", RED, 3, 12)]
    body += [R(55, 70, 160, 70, "#cbd5e1", GREY, 2, 6), C(135, 116, 10, fill="#94a3b8", stroke=INK, sw=2), L(135, 96, 135, 56, BLK_C, 5)] + clamp(135, 102, BLK_C)[:1]
    body += good(40, 50)
    body += lines(135, 168, ["Bare, unpainted metal"], 14, 17, bold=True)
    body += lines(135, 192, ["such as an engine bolt or bracket,", "away from the battery,", "fans and belts"], 12, 16)
    b, pp, mm = battery(310, 80, 150, 70, plus_right=True)
    body += b
    body += [L(mm[0], mm[1] - 12, mm[0], 50, BLK_C, 5)] + clamp(mm[0], mm[1] - 18, BLK_C)[:1]
    for dx, dy in ((14, -18), (-14, -22), (22, -6)):
        body += [P(f"M{mm[0]+dx} {mm[1]+dy-8} l5 -10 l-4 0 l6 -12", stroke="#f59e0b", sw=3)]
    body += bad(290, 50)
    body += lines(385, 168, ["Not the flat battery's − terminal"], 13, 17, bold=True, fill=RED)
    body += lines(385, 192, ["A spark right beside the", "battery could ignite the gas", "it gives off"], 12, 16)
    save("jump-start-a-car-safely-step8.svg", "Where the last black clamp goes",
         "Two pictures side by side. On the left, marked as correct, a black clamp on a bare unpainted metal bolt on an engine, away from the battery, fans and belts. On the right, marked as wrong, a black clamp on the minus terminal of the flat battery with sparks around it. Text says a spark right beside the battery could ignite the gas it gives off.",
         520, 280, body)


def jump_step10():
    body = [T(260, 26, "Take the leads off in the reverse order", 15, bold=True)]
    rows = [(BLK_C, "Black clamp off the bare metal on the car that was flat"), (BLK_C, "Black clamp off the working car's − terminal"),
            (RED_C, "Red clamp off the working car's + terminal"), (RED_C, "Red clamp off the + terminal of the car that was flat")]
    for i, (col, txt) in enumerate(rows):
        y = 70 + i * 48
        body += num(36, y, i + 1) + clamp(84, y - 2, col)[:1] + [T(112, y + 5, txt, 13, anchor="start")]
    body += [T(260, 262, "Never let the clamps touch each other", 14, bold=True, fill=RED)]
    save("jump-start-a-car-safely-step10.svg", "Removing the jump leads in reverse order",
         "A numbered list of four lines, each with a clamp picture. 1: black clamp off the bare metal on the car that was flat. 2: black clamp off the working car's minus terminal. 3: red clamp off the working car's plus terminal. 4: red clamp off the plus terminal of the car that was flat. Red text at the bottom says never let the clamps touch each other.",
         520, 285, body)


# ------------------------------------------------------------------ 2. key fob
def fob(x, y, w=130, h=180, open_=False):
    p = [R(x, y, w, h, "#e2e8f0", INK, 4, 40)]
    p += [C(x + w / 2 - 22, y + 44, 14, fill="#f8fafc", stroke=GREY, sw=2), C(x + w / 2 + 22, y + 44, 14, fill="#f8fafc", stroke=GREY, sw=2), C(x + w / 2, y + 86, 14, fill="#f8fafc", stroke=GREY, sw=2)]
    p += [L(x + 6, y + h * 0.66, x + w - 6, y + h * 0.66, GREY, 2, dash="6 5")]
    return p


def coin(x, y, r=34, label="+"):
    return [C(x, y, r, fill="#e5e7eb", stroke=INK, sw=3), C(x, y, r * 0.7, fill="none", stroke=GREY, sw=2), T(x, y + 7, label, 22, bold=True)]


def fob_main():
    body = fob(60, 40, 130, 180)
    body += [T(125, 245, "Car key fob", 14, bold=True), T(200, 164, "← Seam: where it splits", 12, anchor="start", fill="#475569")]
    body += [arrow(215, 100, 285, 100, TEAL, 4)]
    body += coin(380, 110, 40)
    body += lines(380, 175, ["Coin battery", "The code is printed on it,", "for example CR2032.", "Buy the same code."], 12, 17, bold=False)
    body += [T(380, 70, "", 12)]
    save("replace-car-key-fob-battery.svg", "A car key fob and its coin battery",
         "A car key fob with three buttons and a dashed line across it marking the seam where it splits open. An arrow points to a round coin battery with a plus sign on it. Text says the battery code is printed on it, for example CR2032, and to buy the same code.",
         520, 260, body)


def fob_step4():
    body = fob(70, 30, 130, 180)
    body += [f'<polygon points="70,143 78,136 78,150" fill="{INK}"/>']  # the notch in the seam
    body += [L(72, 143, 34, 196, GREY, 6), L(34, 196, 14, 228, INK, 14), L(34, 196, 14, 228, "#fbbf24", 9)]
    body += [curve_arrow(70, 143, 26, 200, 260, TEAL, 4)]
    body += [T(135, 232, "Notch in the seam", 12, fill="#475569")]
    body += lines(360, 70, ["1  Put the tip in the notch", "2  Twist gently to pop the", "    halves apart", "3  Work along the seam"], 14, 22, anchor="middle")[:0]
    for i, s in enumerate(["1  Put the tip in the notch.", "2  Twist the screwdriver gently.", "3  Work along the seam."]):
        body += [T(250, 80 + i * 28, s, 14, anchor="start")]
    body += [T(250, 185, "Do not lever against the circuit", 12, anchor="start", fill=RED), T(250, 201, "board inside. If you see a tiny screw,", 12, anchor="start", fill=RED), T(250, 217, "remove it first.", 12, anchor="start", fill=RED)]
    save("replace-car-key-fob-battery-step4.svg", "Opening the fob at the notch",
         "A car key fob with a flat screwdriver tip in the notch on its seam and a curved arrow showing a gentle twist. Text says put the tip in the notch, twist the screwdriver gently and work along the seam. A red note says not to lever against the circuit board inside and to remove any tiny screw first.",
         520, 250, body)


def fob_step6():
    body = [T(130, 24, "Same way round as the old one", 14, bold=True), T(390, 24, "Not upside down", 14, bold=True)]
    body += [R(30, 50, 200, 120, "#f8fafc", GREY, 2, 10)]
    body += [R(60, 100, 140, 14, "#cbd5e1", INK, 2, 3), R(70, 84, 120, 16, "#e5e7eb", INK, 3, 8), T(130, 96, "+ side up", 12, bold=True)]
    body += [R(75, 112, 18, 10, "#94a3b8", INK, 1), R(167, 112, 18, 10, "#94a3b8", INK, 1)][:0]
    body += good(210, 62)
    body += [R(290, 50, 200, 120, "#f8fafc", GREY, 2, 10)]
    body += [R(320, 100, 140, 14, "#cbd5e1", INK, 2, 3), R(330, 84, 120, 16, "#e5e7eb", INK, 3, 8), T(390, 96, "− side up", 12, bold=True, fill=RED)]
    body += bad(470, 62)
    body += lines(260, 205, ["Before you lift the old one out, look at which side faces up", "(usually the + side with the writing). A quick photo helps."], 13, 18)
    save("replace-car-key-fob-battery-step6.svg", "Fitting the battery the right way round",
         "Two side views of a coin battery sitting in an open key fob. On the left, marked as correct, the battery sits the same way round as the old one with the plus side up. On the right, marked as wrong, the battery is upside down, with the minus side facing up. Text says to look at which side faces up before lifting the old one out, usually the plus side with the writing, and that a quick photo helps.",
         520, 240, body)


# ------------------------------------------------------------------ 3. hand wash
def bucket(x, y, w, h, fill, bubbles=False):
    p = [P(f"M{x} {y} L{x + w} {y} L{x + w - 14} {y + h} L{x + 14} {y + h} Z", fill="#e2e8f0", stroke=INK, sw=3)]
    p += [P(f"M{x + 3} {y + 16} L{x + w - 3} {y + 16} L{x + w - 16} {y + h - 3} L{x + 16} {y + h - 3} Z", fill=fill, stroke="none", sw=0)]
    p += [P(f"M{x + 6} {y} C{x + 6} {y - 40} {x + w - 6} {y - 40} {x + w - 6} {y}", stroke=INK, sw=3)]
    if bubbles:
        for bx, by, r in ((x + 30, y + 8, 9), (x + 58, y + 4, 12), (x + 86, y + 10, 8), (x + 46, y - 2, 7), (x + 72, y - 4, 6)):
            p.append(C(bx, by, r, fill="#ffffff", stroke="#60a5fa", sw=2))
    return p


def mitt(x, y):
    return [R(x - 26, y - 14, 52, 28, "#fde68a", INK, 3, 12), L(x - 18, y - 4, x + 18, y - 4, "#f59e0b", 2), L(x - 18, y + 4, x + 18, y + 4, "#f59e0b", 2)]


def wash_main():
    body = bucket(40, 100, 150, 120, SOAP, bubbles=True) + bucket(330, 100, 150, 120, "#dbeafe")
    body += [R(344, 196, 122, 8, "#94a3b8", INK, 2, 2)]
    body += [T(115, 26, "Bucket 1: soapy water", 14, bold=True), T(115, 44, "car shampoo and water", 12, fill="#475569")]
    body += [T(405, 26, "Bucket 2: clean water", 14, bold=True), T(405, 44, "only for rinsing the mitt", 12, fill="#475569")]
    body += mitt(260, 90)
    body += [arrow(236, 104, 200, 128, TEAL, 4), arrow(290, 104, 326, 128, TEAL, 4)]
    body += [T(260, 250, "Soap, wash one panel, rinse the mitt, soap again", 14, bold=True), T(260, 270, "Dirt stays in bucket 2 and out of your paint.", 12, fill="#475569")]
    save("wash-a-car-without-scratching-paint.svg", "The two bucket car wash",
         "Two buckets side by side. The left bucket holds soapy water with bubbles and is labelled car shampoo and water. The right bucket holds clean water with a grit trap in the bottom and is labelled only for rinsing the mitt. A wash mitt sits between them with arrows to both. Text says soap, wash one panel, rinse the mitt and soap again, so dirt stays in bucket 2 and out of the paint.",
         520, 285, body)


def car_side(cx, cy, s=1.0):
    p = [P(f"M{cx-190*s} {cy} L{cx-190*s} {cy-30*s} Q{cx-190*s} {cy-48*s} {cx-170*s} {cy-48*s} L{cx-110*s} {cy-48*s} L{cx-70*s} {cy-100*s} L{cx+80*s} {cy-100*s} L{cx+135*s} {cy-48*s} L{cx+172*s} {cy-48*s} Q{cx+190*s} {cy-48*s} {cx+190*s} {cy-30*s} L{cx+190*s} {cy} Z", fill="#e2e8f0", stroke=INK, sw=3)]
    p += [P(f"M{cx-98*s} {cy-52*s} L{cx-64*s} {cy-92*s} L{cx+72*s} {cy-92*s} L{cx+112*s} {cy-52*s} Z", fill="#bfdbfe", stroke=INK, sw=2)]
    for wx in (-115, 115):
        p += [C(cx + wx * s, cy + 2 * s, 30 * s, fill="#334155", stroke=INK, sw=3), C(cx + wx * s, cy + 2 * s, 17 * s, fill="#cbd5e1", stroke=GREY, sw=2)]
    return p


def wash_step6():
    body = car_side(280, 170, 1.0)
    body += num(280, 52, 1) + num(280, 108, 2) + num(280, 152, 3) + num(280, 188, 4)
    body += [arrow(36, 60, 36, 190, TEAL, 5), T(36, 215, "Top", 12, bold=True, fill=TEAL)][:1] + [T(36, 48, "Top", 12, bold=True, fill=TEAL), T(36, 212, "Bottom", 12, bold=True, fill=TEAL)]
    body += lines(260, 252, ["1 Roof  ·  2 Glass, bonnet and boot  ·  3 Upper doors  ·  4 Lower doors and bumpers","Wheels were done first, with their own brush. Dirtiest parts last."], 12, 17, fill="#475569")
    save("wash-a-car-without-scratching-paint-step6.svg", "Washing from the top down",
         "A side view of a car with four numbered zones and a long arrow beside it pointing from top to bottom. 1 is the roof, 2 is the glass, bonnet and boot, 3 is the upper doors and 4 is the lower doors and bumpers. Text says the wheels were done first with their own brush and the dirtiest parts come last.",
         520, 285, body)


def wash_step7():
    body = []
    boxes = [(30, 40, "Dip the mitt in", "the soapy bucket"), (300, 40, "Wash one panel", "with light, straight strokes"),
             (300, 170, "Rinse the mitt in", "the clean water bucket"), (30, 170, "Squeeze it out", "then back to the soap")]
    for x, y, a, b in boxes:
        body += [R(x, y, 190, 70, "#f1f5f9", INK, 3, 12), T(x + 95, y + 30, a, 14, bold=True), T(x + 95, y + 50, b, 13)]
    body += num(40, 36, 1) + num(310, 36, 2) + num(310, 166, 3) + num(40, 166, 4)
    body += [arrow(224, 75, 296, 75, TEAL, 5), arrow(395, 114, 395, 166, TEAL, 5), arrow(296, 205, 224, 205, TEAL, 5), arrow(125, 166, 125, 114, TEAL, 5)]
    body += [T(260, 275, "Repeat for every panel. Change both buckets if the water turns muddy.", 13, fill="#475569")]
    save("wash-a-car-without-scratching-paint-step7.svg", "The wash and rinse loop",
         "Four boxes joined by arrows in a loop. 1: dip the mitt in the soapy bucket. 2: wash one panel with light, straight strokes. 3: rinse the mitt in the clean water bucket. 4: squeeze it out and go back to the soap. Text says to repeat for every panel and to change both buckets if the water turns muddy.",
         520, 290, body)


def wash_step9():
    body = [T(130, 24, "Lay it flat and pull or blot", 14, bold=True), T(390, 24, "Do not rub hard in circles", 14, bold=True)]
    body += [R(30, 50, 200, 120, "#dbeafe", GREY, 2, 10), R(60, 80, 100, 60, "#fde68a", INK, 3, 6), arrow(166, 110, 216, 110, TEAL, 5), good(210, 62)[0], good(210, 62)[1]]
    body += [R(290, 50, 200, 120, "#dbeafe", GREY, 2, 10)]
    for r in (10, 20, 30):
        body += [C(390, 110, r, stroke=RED, sw=3)]
    body += bad(470, 62)
    body += lines(260, 205, ["Use a clean, soft microfibre drying towel.", "Dry the glass, mirrors and door edges as well."], 13, 18)
    save("wash-a-car-without-scratching-paint-step9.svg", "Drying the paint safely",
         "Two pictures of a car panel. On the left, marked as correct, a soft towel lying flat and being pulled straight across the panel. On the right, marked as wrong, circles drawn on the panel to show hard rubbing in circles. Text says to use a clean, soft microfibre drying towel and to dry the glass, mirrors and door edges as well.",
         520, 240, body)


# ------------------------------------------------------------------ 4. brake fluid
def res_tank(x, y, w, h, level, fluid, cap=True, label_cap=True):
    """Brake fluid reservoir with MAX and MIN lines; level 0 to 1."""
    p = [R(x, y, w, h, "#f8fafc", INK, 3, 8)]
    ly = y + h - h * level
    p += [R(x + 2, ly, w - 4, y + h - ly - 2, fluid, "none", 0, 4)]
    p += [L(x, y + h * 0.18, x + w, y + h * 0.18, RED, 3), L(x, y + h * 0.78, x + w, y + h * 0.78, RED, 3)]
    p += [T(x + w + 6, y + h * 0.18 + 4, "MAX", 11, anchor="start", bold=True, fill=RED), T(x + w + 6, y + h * 0.78 + 4, "MIN", 11, anchor="start", bold=True, fill=RED)]
    if cap:
        p += [R(x + w * 0.2, y - 18, w * 0.6, 18, "#1f2937", INK, 2, 4)]
        if label_cap:
            cx, cy = x + w / 2, y - 9
            p += [C(cx, cy, 6, stroke="#ffffff", sw=1.5), L(cx, cy - 3, cx, cy + 1, "#ffffff", 1.5), L(cx, cy + 3, cx, cy + 3, "#ffffff", 1.5)]
    return p


def brake_main():
    body = res_tank(60, 80, 130, 150, 0.52, AMBER_F)
    body += [T(125, 255, "Brake fluid tank", 14, bold=True), T(125, 273, "Level between MIN and MAX", 12)]
    body += [R(290, 70, 200, 70, "#f1f5f9", INK, 3, 8), C(340, 105, 22, stroke=RED, sw=4), T(340, 112, "!", 22, bold=True, fill=RED), P("M312 85 q-10 20 0 40", stroke=RED, sw=4), P("M368 85 q10 20 0 40", stroke=RED, sw=4)]
    body += lines(420, 98, ["Brake warning", "light on the", "dashboard"], 12, 15, bold=True, fill=RED)
    body += lines(390, 175, ["Red light on, or the pedal feels", "soft or sinks? Do not drive."], 13, 18, bold=True)
    body += [T(390, 225, "Brake fluid is a safety item.", 12, fill="#475569"), T(390, 241, "Low fluid is a warning sign.", 12, fill="#475569")]
    save("check-car-brake-fluid-level.svg", "The brake fluid tank and the brake warning light",
         "On the left, a see-through brake fluid tank with a dark cap marked with the brake symbol, amber fluid, and MAX and MIN lines, with the fluid between the lines. On the right, a dashboard brake warning light, a red circle with an exclamation mark between brackets. Text says if the red light is on or the pedal feels soft or sinks, do not drive, and that low fluid is a warning sign.",
         520, 290, body)


def brake_step3():
    body = [R(20, 40, 480, 210, "#f8fafc", GREY, 2, 14), R(20, 40, 480, 22, "#bfdbfe", GREY, 2, 8), T(260, 56, "Windscreen", 12, fill="#475569")]
    body += [R(60, 100, 230, 110, "#e2e8f0", GREY, 2, 8), T(175, 160, "Engine", 14, fill="#64748b")]
    body += res_tank(370, 82, 70, 70, 0.52, AMBER_F)[:0]
    body += [R(380, 80, 56, 56, "#f8fafc", INK, 3, 6), R(384, 108, 48, 24, AMBER_F, "none", 0, 3), R(390, 68, 44, 14, "#1f2937", INK, 2, 3)]
    body += [arrow(340, 150, 378, 118, TEAL, 5)]
    body += lines(405, 165, ["Small see-through tank,", "at the back, on the", "driver's side"], 12, 16, bold=True)
    body += [T(260, 235, "Cars differ. Look for the brake symbol on the cap, or check the handbook.", 12, fill="#475569")]
    body += [T(260, 28, "Engine bay from above", 14, bold=True)]
    save("check-car-brake-fluid-level-step3.svg", "Finding the brake fluid tank",
         "A top view of an engine bay with the windscreen along the top edge, an engine in grey, and a small see-through tank with amber fluid and a dark cap at the back on the driver's side. An arrow points at the tank. Text says cars differ and to look for the brake symbol on the cap or check the handbook.",
         520, 262, body)


def brake_step5():
    body = []
    levels = [(0.55, "Between the marks", "Fine", True), (0.12, "Below MIN", "Needs attention", False), (0.97, "Above MAX", "Do not add more", False)]
    for i, (lv, a, b, ok) in enumerate(levels):
        x = 36 + i * 168
        body += res_tank(x, 70, 76, 120, lv, AMBER_F)
        body += [T(x + 38, 218, a, 13, bold=True), T(x + 38, 236, b, 12, fill=GREEN if ok else RED, bold=True)]
        body += (good(x + 38, 28) if ok else bad(x + 38, 28))
    body += [T(260, 270, "Read it from the outside. A torch helps. Do not open the cap if you can see.", 12, fill="#475569")]
    save("check-car-brake-fluid-level-step5.svg", "Reading the brake fluid level",
         "Three brake fluid tanks side by side with MAX and MIN lines. The first has the fluid between the lines and is marked fine. The second has the fluid below the MIN line and is marked needs attention. The third has the fluid above the MAX line and is marked do not add more. Text says to read the level from the outside, that a torch helps, and not to open the cap if you can see the level.",
         520, 285, body)


def vial(x, y, fill, w=70, h=110):
    return [R(x, y, w, h, "#f8fafc", INK, 3, 10), R(x + 3, y + 22, w - 6, h - 25, fill, "none", 0, 8)]


def brake_step6():
    body = vial(70, 50, "#fde68a") + vial(330, 50, "#4b3621")
    body += good(105, 30) + bad(365, 30)
    body += lines(105, 190, ["Clear to light amber", "Fluid is fine"], 13, 18, bold=True)
    body += lines(365, 190, ["Dark brown or black", "Old fluid: ask a garage", "to change it"], 13, 18, bold=True)
    body += [T(260, 252, "Dark fluid needs changing even when the level is right.", 12, fill="#475569")]
    save("check-car-brake-fluid-level-step6.svg", "Checking the colour of the brake fluid",
         "Two glass vials of brake fluid. The left one is clear to light amber, marked as fine. The right one is dark brown or black, marked as old fluid that a garage should change. Text says dark fluid needs changing even when the level is right.",
         520, 270, body)


def main():
    jump_main(); jump_step2(); jump_step3(); jump_step4(); jump_step8(); jump_step10()
    fob_main(); fob_step4(); fob_step6()
    wash_main(); wash_step6(); wash_step7(); wash_step9()
    brake_main(); brake_step3(); brake_step5(); brake_step6()
    (Path(__file__).resolve().parent / "car_alts2.json").write_text(json.dumps(ALTS, indent=1), encoding="utf-8")
    print(len(ALTS), "diagrams written")


if __name__ == "__main__":
    main()
