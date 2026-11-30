"""Diagrams for eight Life Hacks guides (drafts).

Run from the project folder:  python3 -I scripts/make_lifehacks8_diagrams.py
Writes the SVGs to images/ and the alt text to scripts/lifehacks8_alts.json.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa: E402,F401,F403

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}
W, H = 520, 300

BUTTER, BUTTERD = "#fde68a", "#b45309"
PLATE = "#f8fafc"
GLASS = "#bae6fd"
SKIN = "#fde2c8"
PAD, PADD = "#fb923c", "#9a3412"
CARD = "#e2e8f0"
STEEL = "#cbd5e1"
LEMON, LEMOND = "#fde047", "#a16207"
CREAM = "#fef3c7"
WATER = "#7dd3fc"


def save(name, title, desc, body, w=W, h=H):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def E(cx, cy, rx, ry, fill="none", stroke=INK, sw=3, rot=0):
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{t}/>')


def leader(x1, y1, x2, y2):
    return [L(x1, y1, x2, y2, GREY, 1.5), C(x2, y2, 3, fill=GREY, stroke=GREY, sw=1)]


def title(s):
    return T(260, 34, s, 16, bold=True, fill=TEAL)


def phone(x, y, w=100, h=190, screen="#e0f2fe"):
    return [R(x, y, w, h, "#f1f5f9", INK, 4, 14),
            R(x + 8, y + 18, w - 16, h - 40, screen, GREY, 2, 4),
            C(x + w / 2, y + h - 11, 4, fill=GREY, stroke=GREY, sw=1)]


# ============================================================ 1 SOFTEN BUTTER
def butter_block(x, y, w, h):
    return R(x, y, w, h, BUTTER, BUTTERD, 3, 6)


b = [title("Small cubes soften fast"), E(260, 190, 190, 62, PLATE, GREY, 3)]
for i, (cx, cy) in enumerate([(190, 175), (235, 160), (285, 165), (330, 180), (215, 205), (265, 210), (315, 212)]):
    b.append(R(cx - 14, cy - 14, 28, 28, BUTTER, BUTTERD, 3, 3))
b += [T(260, 275, "10 to 15 minutes at room temperature", 14)]
save("soften-butter-quickly.svg", "Butter cut into cubes on a plate",
     "Seven small cubes of butter spread out on a plate. Text says small cubes soften fast, in 10 to 15 minutes at room temperature.", b)

b = [title("Cut the butter into small cubes"), butter_block(60, 120, 170, 70)]
for x in (102, 145, 188):
    b.append(L(x, 108, x, 202, RED, 2, "6 5"))
b += [L(60, 155, 230, 155, RED, 2, "6 5"),
      arrow(250, 155, 295, 155), T(145, 232, "One block", 14)]
for r in range(2):
    for c in range(4):
        b.append(R(320 + c * 46, 128 + r * 46, 38, 38, BUTTER, BUTTERD, 3, 4))
b += [T(412, 232, "Cubes about 1 cm across", 14)]
save("soften-butter-quickly-step2.svg", "Cutting a block of butter into cubes",
     "A block of butter with red dashed cut lines, an arrow, and eight small cubes. Text says cut into cubes about 1 cm across.", b)

b = [title("Warm glass over the butter"), E(200, 225, 150, 38, PLATE, GREY, 3), butter_block(150, 185, 100, 38),
     '<rect x="135" y="70" width="130" height="152" rx="8" fill="#bae6fd" fill-opacity="0.45" stroke="#334155" stroke-width="4"/>',
     L(135, 70, 265, 70, INK, 7)]
b += leader(265, 120, 330, 110) + [T(335, 100, "Glass warmed with hot tap", 13, "start"), T(335, 116, "water, then emptied", 13, "start"),
                                    T(335, 132, "and dried", 13, "start")]
b += [T(200, 285, "Wait 5 minutes", 14, bold=True)]
save("soften-butter-quickly-step5.svg", "A warm glass upside down over a block of butter",
     "A glass turned upside down over a block of butter on a plate. Text says the glass was warmed with hot tap water, then emptied and dried. Wait 5 minutes.", b)


# ============================================================ 2 THREAD A NEEDLE
def needle(x1, x2, y):
    return [P(f"M{x1} {y} L{x2} {y}", stroke=INK, sw=4), E(x2 - 14, y, 10, 5, "#ffffff", INK, 3)]


b = [title("The thread goes through the eye")]
b += [R(80, 70, 360, 190, CARD, GREY, 2, 8)]
b += needle(130, 400, 165)
b += [P("M60 235 C130 235 200 160 386 165", stroke=RED, sw=3)]
b += leader(386, 165, 440, 130) + [T(440, 120, "Eye", 14)]
b += leader(132, 165, 100, 120) + [T(100, 110, "Point", 14)]
b += [T(260, 285, "Thread, needle and a plain background", 14)]
save("thread-a-needle-easily.svg", "A needle with thread passing through its eye",
     "A needle lying on a plain grey card, with a red thread passing through the eye at one end. Labels mark the eye and the point.", b)

b = [title("Cut the thread end cleanly")]
# frayed
b += [T(150, 80, "Frayed end", 15, bold=True), '<polygon points="60,155 140,155 140,165 60,165" fill="#b91c1c"/>']
for dy in (-12, -4, 4, 12):
    b.append(L(140, 160, 170, 160 + dy, "#b91c1c", 2))
b += [cross(150, 215), T(150, 262, "Hard to thread", 14)]
# clean cut
b += [T(380, 80, "Clean angled cut", 15, bold=True), '<polygon points="290,155 392,155 408,165 290,165" fill="#b91c1c"/>']
b += [tick(380, 215), T(380, 262, "Easy to thread", 14)]
save("thread-a-needle-easily-step1.svg", "Frayed thread end compared with a clean cut end",
     "Two thread ends side by side. On the left a frayed end with a cross and the words hard to thread. On the right a clean angled cut with a tick and the words easy to thread.", b)

b = [title("Push the thread through the eye"), R(150, 60, 220, 215, CARD, GREY, 2, 8),
     L(260, 100, 260, 250, INK, 4), E(260, 112, 5, 14, "#ffffff", INK, 3),
     P("M470 112 L280 112", stroke=RED, sw=4), arrow(400, 112, 275, 112, RED, 4),
     C(244, 218, 15, SKIN, "#c2410c", 2), C(276, 218, 15, SKIN, "#c2410c", 2)]
b += [T(260, 292, "Hold near the eye, plain card behind it", 14)]
b += leader(255, 108, 200, 90) + [T(196, 94, "Eye", 14, "end")]
save("thread-a-needle-easily-step4.svg", "Thread being pushed through the eye of a needle held in two fingers",
     "A needle held upright between a finger and thumb in front of a plain grey card. A red thread with an arrow is pushed through the eye at the top of the needle.", b)


# ============================================================ 3 STOP A DOOR SLAMMING
def frame_front(pads=True):
    g = [R(150, 50, 220, 215, "#ffffff", INK, 5), R(166, 66, 188, 199, "#cbd5e1", GREY, 2),
         C(332, 175, 7, "#94a3b8", INK, 2)]
    return g


b = [title("Soft pads on the door frame")]
b += frame_front()
for y in (90, 150, 220):
    b.append(R(352, y, 14, 22, PAD, PADD, 2, 2))
b += leader(366, 161, 410, 161) + [T(418, 156, "Felt or", 14, "start"), T(418, 172, "rubber pad", 14, "start")]
b += [T(260, 292, "The door stops softly instead of banging", 14)]
save("stop-a-door-slamming.svg", "A door with three soft pads on the frame",
     "Front view of a closed door in its frame with three small orange felt pads stuck on the frame edge. A label points to a felt or rubber pad.", b)

b = [title("Three pads, evenly spaced")]
b += [R(220, 50, 50, 230, "#e2e8f0", INK, 4, 4)]
for y, lab in ((80, "Near the top"), (150, "Middle"), (225, "Near the bottom")):
    b.append(R(228, y, 34, 24, PAD, PADD, 2, 3))
    b.append(T(300, y + 17, lab, 14, "start"))
b += [T(85, 165, "Frame edge", 14), arrow(130, 160, 214, 160, GREY, 3)]
save("stop-a-door-slamming-step3.svg", "Three felt pads stuck down the door frame edge",
     "A tall strip showing the edge of a door frame with three orange pads: near the top, in the middle, and near the bottom.", b)

b = [title("Check the door still latches"), R(110, 110, 22, 90, "#e2e8f0", INK, 4, 2),
     R(132, 125, 8, 60, PAD, PADD, 2, 2), R(140, 120, 200, 70, "#cbd5e1", INK, 3, 3),
     R(340, 140, 16, 30, STEEL, INK, 2, 2), arrow(430, 155, 360, 155, TEAL, 4)]
b += leader(136, 125, 130, 80) + [T(130, 70, "Thin pad", 14)]
b += [T(400, 125, "Door closes", 14), tick(180, 245), T(210, 252, "Latch still clicks shut", 14, "start")]
save("stop-a-door-slamming-step5.svg", "Top view of a door closing against a thin pad",
     "Top view of a door closing against a thin orange pad on the frame, with an arrow showing the door moving. A tick says the latch still clicks shut.", b)


# ============================================================ 4 DRY A WET PHONE
b = [title("A wet phone: stop and dry it")]
b += phone(210, 50, 100, 190)
for cx, cy in ((235, 100), (275, 130), (250, 165), (285, 190), (230, 210)):
    b.append(E(cx, cy, 6, 9, WATER, "#0369a1", 1.5))
b += [L(260, 240, 260, 268, GREY, 4), R(244, 268, 32, 14, "#475569", INK, 2, 2),
      cross(330, 262), T(260, 296, "No charging while wet", 14)]
save("dry-a-wet-phone-safely.svg", "A phone covered in water drops with a charging cable crossed out",
     "A phone with water drops on its screen. A charging cable at the bottom has a red cross next to it, with the text no charging while wet.", b)

b = [title("Power off, then take the case off")]
b += phone(90, 60, 90, 180)
b += [R(210, 50, 120, 200, "none", GREY, 4, 18), arrow(340, 150, 400, 150, TEAL, 4),
      T(135, 262, "Power off", 14, bold=True), T(270, 270, "Case off", 14, bold=True)]
b += [T(440, 195, "Then open", 13), T(440, 211, "the SIM tray", 13)]
save("dry-a-wet-phone-safely-step2.svg", "A phone powered off with its case being removed",
     "A phone on the left and an empty case outline on the right with an arrow between them. Labels say power off and case off, and also open the SIM tray.", b)

b = [title("Tap gently, port facing down")]
b += phone(210, 40, 100, 190)
b += [R(160, 238, 200, 26, "#c7d2fe", INK, 3, 5), T(260, 285, "Fold a soft cloth underneath", 14)]
b += [arrow(350, 120, 350, 170, TEAL, 4), arrow(170, 170, 170, 120, TEAL, 4), T(440, 140, "Small gentle taps", 14)]
save("dry-a-wet-phone-safely-step4.svg", "A phone resting its charging end on a soft cloth with arrows for gentle taps",
     "A phone standing upright with its charging port at the bottom resting on a folded soft cloth. Arrows show small gentle taps. Text says fold a soft cloth underneath.", b)

b = [title("Dry in open air, not in rice")]
b += [P("M70 160 Q70 230 140 230 Q210 230 210 160 Z", fill="#fef3c7", stroke=INK, sw=3)]
for cx, cy in ((100, 200), (130, 190), (160, 205), (120, 215), (180, 195)):
    b.append(E(cx, cy, 7, 3, "#ffffff", GREY, 1.5, 20))
b += [cross(140, 120), T(140, 268, "Rice does not help", 14)]
b += phone(340, 90, 70, 130)
b += [tick(375, 55), T(375, 268, "Dry, airy place", 14), T(375, 286, "at least 24 hours", 14)]
save("dry-a-wet-phone-safely-step5.svg", "A bowl of rice crossed out and a phone left in open air with a tick",
     "On the left a bowl of rice with a red cross and the words rice does not help. On the right a phone standing in open air with a tick and the words dry, airy place, at least 24 hours.", b)


# ============================================================ 5 ICE CREAM
def tub(x, y, w, h):
    return [R(x, y, w, h, "#ffffff", INK, 4, 8)]


b = [title("Press paper onto the surface")]
b += tub(170, 110, 180, 140)
b += [R(176, 150, 168, 94, CREAM, "#d4a373", 2, 4), R(166, 100, 188, 12, STEEL, INK, 3, 3),
      L(176, 150, 344, 150, GREEN, 5)]
b += leader(300, 150, 410, 120) + [T(440, 112, "Baking paper or", 13), T(440, 128, "cling film", 13)]
b += [T(260, 285, "No air touching the ice cream", 14)]
save("stop-ice-cream-going-icy.svg", "A tub of ice cream with paper pressed onto the surface",
     "Side view of an ice cream tub with a lid on top and a green sheet of baking paper pressed flat onto the ice cream surface. A label says baking paper or cling film.", b)

b = [title("No gap between paper and ice cream")]
b += tub(40, 100, 180, 140)
b += [R(46, 160, 168, 74, CREAM, "#d4a373", 2, 4)]
for x in (80, 120, 160, 195):
    b.append(C(x, 148, 3, "#bae6fd", "#0369a1", 1))
b += [cross(130, 95), T(130, 268, "Air gap: ice crystals", 14)]
b += tub(300, 100, 180, 140)
b += [R(306, 160, 168, 74, CREAM, "#d4a373", 2, 4), L(306, 158, 474, 158, GREEN, 5), arrow(390, 110, 390, 150, TEAL, 3),
      tick(390, 95), T(390, 268, "Paper pressed flat", 14)]
save("stop-ice-cream-going-icy-step1.svg", "Ice cream tub with an air gap compared with paper pressed flat",
     "Two ice cream tubs. On the left a gap of air above the ice cream with ice crystals and a cross. On the right paper pressed flat on the surface with a down arrow and a tick.", b)

b = [title("Store it at the back, not in the door")]
b += [R(60, 55, 290, 205, "#f1f5f9", INK, 4, 6), R(350, 55, 110, 205, "#e2e8f0", INK, 4, 6)]
for y in (150, 215):
    b.append(L(66, y, 344, y, GREY, 3))
b += [R(90, 105, 56, 42, CREAM, "#d4a373", 3, 4), tick(118, 92)]
b += [T(205, 130, "Back: coldest", 13, "start")]
b += [R(375, 130, 60, 44, CREAM, "#d4a373", 3, 4), cross(405, 118), T(405, 205, "Door:", 13), T(405, 220, "warmest", 13)]
b += [T(260, 292, "Keep the tub lid shut, and the door closed", 14)]
save("stop-ice-cream-going-icy-step2.svg", "A freezer with a tub at the back and another in the door",
     "A freezer with shelves. A tub at the back of the top shelf has a tick and the label back, coldest. A tub in the door has a cross and the label door, warmest.", b)


# ============================================================ 6 STOP A RUG SLIPPING
b = [title("A non-slip pad under the rug")]
b += [L(50, 220, 470, 220, INK, 5), R(70, 200, 380, 10, "#fb7185", "#9f1239", 2, 3), R(60, 170, 400, 30, "#a5b4fc", INK, 3, 8)]
b += leader(440, 170, 470, 120) + [T(470, 110, "Rug", 14)]
b += leader(440, 205, 470, 250) + [T(470, 266, "Pad", 14)]
b += [T(260, 252, "Floor", 14)]
b += [tick(250, 130), T(300, 138, "The rug stays put", 14, "start")]
save("stop-a-rug-slipping.svg", "Side view of a rug on a non-slip pad on a floor",
     "Side view of a floor with a thin pink non-slip pad on it and a thicker blue rug on top. Labels say rug, pad, floor, and the rug stays put.", b)

b = [title("Cut the pad a little smaller")]
b += [R(80, 60, 360, 200, "#c7d2fe", INK, 4, 6), R(115, 90, 290, 140, "#fda4af", "#9f1239", 3, 3)]
b += [T(260, 165, "Pad", 18, bold=True, fill="#9f1239"), T(260, 80, "Rug", 14, bold=True)]
b += [arrow(97, 160, 80, 160, TEAL, 3), arrow(98, 160, 115, 160, TEAL, 3), T(75, 285, "2.5 cm (1 inch) in", 14, "start")]
b += [T(440, 285, "on every side", 14, "end")]
save("stop-a-rug-slipping-step2.svg", "Top view of a rug with a smaller pad underneath",
     "Top view of a blue rug with a smaller pink pad underneath it. Arrows show the pad is 2.5 centimetres or 1 inch in from every rug edge.", b)

b = [title("Smooth the pad flat first")]
b += [R(110, 70, 300, 170, "#fda4af", "#9f1239", 3, 3)]
for dx, dy in ((0, -60), (0, 60), (-110, 0), (110, 0), (-90, -50), (90, 50), (-90, 50), (90, -50)):
    b.append(arrow(260 + dx * 0.25, 155 + dy * 0.25, 260 + dx * 0.85, 155 + dy * 0.85, TEAL, 3))
b += [C(260, 155, 6, TEAL, TEAL, 1), T(260, 285, "Smooth from the middle out. No wrinkles or curled corners.", 14)]
save("stop-a-rug-slipping-step3.svg", "A pad on the floor with arrows pointing from the centre outwards",
     "A pink pad lying flat with arrows pointing from its centre to its edges. Text says smooth from the middle out, with no wrinkles or curled corners.", b)


# ============================================================ 7 LEMON JUICE
def lemon(cx, cy, rx=70, ry=48, rot=0):
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return (f'<g{t}><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{LEMON}" stroke="{LEMOND}" stroke-width="4"/>'
            f'<polygon points="{cx-rx-10},{cy} {cx-rx+8},{cy-9} {cx-rx+8},{cy+9}" fill="{LEMON}" stroke="{LEMOND}" stroke-width="3"/>'
            f'<polygon points="{cx+rx+10},{cy} {cx+rx-8},{cy-9} {cx+rx-8},{cy+9}" fill="{LEMON}" stroke="{LEMOND}" stroke-width="3"/></g>')


b = [title("Roll first, then squeeze")]
b += [lemon(260, 150), P("M180 215 Q260 245 340 215", stroke=TEAL, sw=4)]
b += [T(260, 270, "Warm and rolled lemons give more juice", 14)]
save("get-more-juice-from-a-lemon.svg", "A whole lemon with a rolling arrow beneath it",
     "A whole yellow lemon with a curved teal arrow beneath it showing it being rolled. Text says warm and rolled lemons give more juice.", b)

b = [title("Roll it firmly on the worktop")]
b += [L(60, 215, 460, 215, INK, 5), lemon(260, 190, 62, 24), R(190, 110, 150, 40, SKIN, "#c2410c", 3, 18),
      arrow(260, 100, 260, 145, TEAL, 4)]
b += [arrow(130, 240, 190, 240, TEAL, 3), arrow(390, 240, 330, 240, TEAL, 3), T(260, 262, "Back and forth for about 15 seconds", 14),
      T(260, 285, "Press down with your palm", 14)]
save("get-more-juice-from-a-lemon-step1.svg", "A palm pressing and rolling a lemon on a worktop",
     "A lemon on a worktop with a flat palm pressing down on it. A down arrow shows pressure and left and right arrows show rolling. Text says back and forth for about 15 seconds.", b)

b = [title("Cut it across the middle")]
b += [lemon(260, 150, 120, 62), L(262, 70, 262, 232, RED, 3, "8 6"), T(262, 62, "Cut here", 14, bold=True, fill=RED)]
b += [R(110, 250, 300, 20, "#e2c799", "#92400e", 2, 3), T(260, 292, "Use a board, with your fingers curled back", 14)]
save("get-more-juice-from-a-lemon-step3.svg", "A lemon with a red dashed cut line across its middle",
     "A whole lemon on a chopping board with a red dashed line across the middle. Text says cut here, use a board, and keep your fingers curled back.", b)


# ============================================================ 8 WRINKLES WITHOUT AN IRON
def shirt(cx, top, wrinkled=False, fill="#bfdbfe"):
    d = (f"M{cx-30} {top} L{cx-80} {top+30} L{cx-62} {top+60} L{cx-45} {top+48} L{cx-45} {top+150} "
         f"L{cx+45} {top+150} L{cx+45} {top+48} L{cx+62} {top+60} L{cx+80} {top+30} L{cx+30} {top} "
         f"Q{cx} {top+22} {cx-30} {top} Z")
    g = [P(d, fill=fill, stroke=INK, sw=3)]
    if wrinkled:
        for y in (top + 70, top + 95, top + 120):
            g.append(P(f"M{cx-32} {y} q8 -8 16 0 t16 0 t16 0 t16 0", stroke=GREY, sw=2))
    return g


b = [title("Steam relaxes the creases")]
b += [L(260, 52, 260, 62, INK, 4)]
b += [P("M260 62 q-9 -10 -22 -4 M260 62 q9 -10 22 -4", stroke=INK, sw=3)]
b += shirt(260, 70, False)
b += [T(260, 270, "Smooth shirt, no iron", 14)]
save("remove-wrinkles-without-an-iron.svg", "A smooth shirt hanging on a hanger",
     "A smooth blue shirt on a hanger. Text says smooth shirt, no iron.", b)

b = [title("Hang it away from the water")]
b += [R(40, 55, 90, 12, STEEL, INK, 2, 3), R(70, 67, 12, 32, STEEL, INK, 2, 2)]
for x in (55, 80, 105):
    b.append(L(x, 105, x - 6, 175, WATER, 3, "6 6"))
for cx, cy in ((70, 215), (125, 205), (180, 220), (235, 200)):
    b.append(P(f"M{cx-24} {cy} q8 -14 16 0 q8 -14 16 0 q8 -14 16 0", stroke=GREY, sw=3))
b += [T(85, 262, "Hot shower running", 14)]
b += [L(380, 70, 380, 82, INK, 4)]
b += shirt(380, 82, False)
b += [arrow(240, 160, 310, 160, TEAL, 3), T(260, 135, "1 m or more", 13), T(400, 275, "Hang on a hook, keep dry", 14),
      T(260, 292, "Bathroom door shut for 10 to 15 minutes", 14)]
save("remove-wrinkles-without-an-iron-step1.svg", "A shirt hanging in a steamy bathroom away from the shower spray",
     "A shower head spraying water on the left with steam waves below it. A shirt hangs on a hook on the right, about one metre or more away from the water. Text says bathroom door shut for 10 to 15 minutes.", b)

b = [title("Smooth it with your hands")]
b += [P("M180 80 L180 230 L340 230 L340 80 Z", fill="#bfdbfe", stroke=INK, sw=3)]
b += [C(180, 232, 15, SKIN, "#c2410c", 2), C(340, 232, 15, SKIN, "#c2410c", 2),
      arrow(180, 255, 180, 285, TEAL, 4), arrow(340, 255, 340, 285, TEAL, 4)]
b += [P("M215 120 q8 -8 16 0 t16 0 t16 0", stroke=GREY, sw=2), P("M215 150 q8 -8 16 0 t16 0 t16 0", stroke=GREY, sw=2)]
b += [T(440, 160, "Pull gently", 14), T(440, 178, "down on the hem", 14), T(440, 196, "while it is damp", 14)]
save("remove-wrinkles-without-an-iron-step3.svg", "Two hands pulling the hem of a damp shirt down",
     "A damp blue shirt with a hand at each bottom corner and downward arrows. Text says pull gently down on the hem while it is damp.", b)


if __name__ == "__main__":
    (Path(__file__).resolve().parent / "lifehacks8_alts.json").write_text(
        json.dumps(ALTS, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {len(ALTS)} diagrams")
