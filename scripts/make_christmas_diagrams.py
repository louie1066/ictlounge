"""Diagrams for eight Christmas cooking guides (drafts).

Run from the project folder:  python3 -I scripts/make_christmas_diagrams.py
Writes the SVGs to images/ and the alt text to scripts/christmas_alts.json.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa: E402,F401,F403

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}

TIN, TINS = "#cbd5e1", "#475569"
MEAT, MEATD, GOLD = "#d97706", "#92400e", "#f59e0b"
POT, POTD = "#fde68a", "#b45309"
MINCE = "#7c2d12"
PASTRY, PASTRYD = "#fde68a", "#b45309"
BERRY, BERRYD = "#dc2626", "#7f1d1d"
WATER = "#bae6fd"
SAUS, SAUSD = "#9a3412", "#7c2d12"
BAC, BACD = "#fecaca", "#b91c1c"
CREAM = "#fef3c7"
HOLE = "#94a3b8"
FIRE = "#f97316"
JUICE = "#7c2d12"
OIL = "#f59e0b"


def save(name, title, desc, w, h, body):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def E(cx, cy, rx, ry, fill="none", stroke=INK, sw=3, rot=0):
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{t}/>')


def dashed_circle(cx, cy, r, color):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" '
            f'stroke-width="2" stroke-dasharray="5 4"/>')


def leader(x1, y1, x2, y2):
    return [L(x1, y1, x2, y2, GREY, 1.5), C(x2, y2, 3, fill=GREY, stroke=GREY, sw=1)]


def tin(x, y, w, h):
    return [R(x, y, w, h, TIN, TINS, 3, 10),
            R(x - 14, y + 10, 14, 12, TIN, TINS, 2, 3),
            R(x + w, y + 10, 14, 12, TIN, TINS, 2, 3)]


def muffin_tin(x, y, fill_hole):
    """12-hole tin, 4 across and 3 down. fill_hole(cx, cy) returns the shapes for one hole."""
    g = [R(x, y, 290, 220, TIN, TINS, 3, 10)]
    for row in range(3):
        for col in range(4):
            cx, cy = x + 40 + col * 70, y + 40 + row * 70
            g.append(C(cx, cy, 27, fill=HOLE, stroke=TINS, sw=2))
            g += fill_hole(cx, cy)
    return g


def potato(cx, cy, r):
    return [C(cx, cy, r, fill=POT, stroke=POTD, sw=2),
            L(cx - r * 0.5, cy - r * 0.3, cx + r * 0.1, cy - r * 0.6, POTD, 2),
            L(cx - r * 0.1, cy + r * 0.4, cx + r * 0.5, cy + r * 0.1, POTD, 2)]


def bacon(x, y, w, h):
    g = [R(x, y, w, h, BAC, BACD, 2, 4)]
    for k in range(4):
        g.append(L(x + 4 + k * 9, y + h - 2, x + 12 + k * 9, y + 2, BACD, 2))
    return g


def cranberry(cx, cy, split=False):
    g = [C(cx, cy, 9, fill=BERRY, stroke=BERRYD, sw=2)]
    if split:
        g.append(L(cx - 6, cy - 6, cx + 6, cy + 6, "#fef2f2", 2))
    return g


# ============================================================ 1. ROAST TURKEY
def turkey_hero():
    body = [T(260, 26, "Roast turkey in a roasting tin", 14, bold=True, fill=TEAL)]
    body += tin(50, 214, 420, 40)
    body += [E(260, 170, 130, 66, MEAT, MEATD, 4),
             E(246, 152, 80, 30, GOLD, "none", 0),
             E(384, 186, 42, 22, MEAT, MEATD, 3, -22),
             E(136, 178, 32, 20, MEAT, MEATD, 3, 18)]
    body += [T(420, 96, "Golden and fully cooked", 13, bold=True)] + leader(400, 104, 350, 140)
    body += [T(96, 292, "Roasting tin", 13, bold=True)] + leader(96, 282, 96, 256)
    save("roast-a-christmas-turkey.svg", "A roast turkey in a roasting tin",
         "A golden roast turkey sits in a roasting tin, with a drumstick at each end. The skin is browned. "
         "Labels say golden and fully cooked, and roasting tin.", 520, 300, body)


def turkey_step2():
    body = [T(260, 24, "Lay it breast side up on vegetables", 14, bold=True, fill=TEAL)]
    body += tin(50, 80, 420, 190)
    for k in range(7):
        body.append(C(110 + k * 55, 236, 15, fill=POT, stroke=POTD, sw=2))
    body += [E(260, 176, 120, 60, MEAT, MEATD, 4), E(252, 160, 70, 26, GOLD, "none", 0)]
    body += [T(260, 292, "Rub with butter, season, cover loosely with foil", 12, bold=True)]
    body += [T(430, 64, "Breast side up", 13, bold=True)] + leader(430, 72, 340, 132)
    save("roast-a-christmas-turkey-step2.svg", "Turkey set on vegetables in the tin",
         "A roasting tin seen from the side. A row of onion slices lies across the base and the turkey sits on top, "
         "breast side up. Text says to rub the turkey with butter, season it and cover it loosely with foil.",
         520, 300, body)


def turkey_step7():
    body = [T(260, 24, "Check the thickest part of the thigh", 14, bold=True, fill=TEAL)]
    body += [E(190, 170, 150, 84, MEAT, MEATD, 4), E(92, 178, 50, 30, MEAT, MEATD, 3)]
    body += [L(236, 70, 290, 150, "#334155", 6), C(236, 70, 10, fill="#e5e7eb", stroke=INK, sw=3)]
    body += [C(290, 150, 5, fill=INK, stroke=INK, sw=1)]
    body += [T(300, 58, "Probe reads 75°C", 12, bold=True, fill=GREEN)] + leader(300, 66, 250, 100)
    body += [T(420, 96, "Check all three:", 13, bold=True)]
    body += [tick(400, 130, GREEN), T(420, 134, "Steaming hot", 13, anchor="start")]
    body += [tick(400, 166, GREEN), T(420, 170, "No pink meat", 13, anchor="start")]
    body += [tick(400, 202, GREEN), T(420, 206, "Clear juices", 13, anchor="start")]
    save("roast-a-christmas-turkey-step7.svg", "Checking the turkey is cooked",
         "A turkey with a meat thermometer pushed into the thickest part of the thigh. The thermometer reads 75 "
         "degrees Celsius. Three ticks list what to check: steaming hot, no pink meat and clear juices.",
         520, 260, body)


# ============================================================ 2. ROAST POTATOES
def potatoes_hero():
    body = [T(260, 24, "Crispy outside, fluffy inside", 14, bold=True, fill=TEAL)]
    body += tin(50, 150, 420, 110)
    body += [R(70, 176, 380, 14, "#fdba74", "none", 0, 6)]
    for x, y, r in [(120, 206, 24), (180, 210, 24), (240, 206, 26), (300, 212, 24), (360, 206, 24), (420, 210, 22)]:
        body += potato(x, y, r)
    body += [T(260, 292, "Parboiled, roughed up, roasted in hot fat", 13, bold=True)]
    body += [T(430, 110, "Hot fat", 13, bold=True)] + leader(410, 118, 390, 176)
    save("christmas-roast-potatoes.svg", "Roast potatoes in a tin of hot fat",
         "Golden roast potatoes sit in a roasting tin of hot fat. Text says they are crispy outside and fluffy "
         "inside, and that they are parboiled, roughed up and roasted in hot fat.", 520, 300, body)


def potatoes_step4():
    body = [T(260, 24, "Shake the colander to rough up the edges", 13, bold=True, fill=TEAL)]
    body += [R(110, 130, 300, 56, "#e5e7eb", INK, 3, 12)]
    for k in range(6):
        body.append(C(140 + k * 50, 158, 4, fill=HOLE, stroke="none", sw=0))
    for x in (170, 235, 300):
        body += potato(x, 118, 20)
    body += [arrow(150, 96, 112, 96, TEAL, 4), arrow(370, 96, 408, 96, TEAL, 4)]
    body += [T(260, 214, "Shake side to side. Edges go fluffy and rough.", 12, bold=True)]
    body += [T(260, 236, "Optional: dust with 2 tbsp semolina for extra crunch.", 12, fill=GREY_T if False else INK)]
    save("christmas-roast-potatoes-step4.svg", "Shaking potatoes in a colander",
         "Potato pieces in a colander with arrows showing a side-to-side shake. The pieces have rough, scuffed edges. "
         "Text says to shake them until the edges look rough and to optionally dust them with semolina.",
         520, 260, body)


def potatoes_step6():
    body = [T(260, 24, "Tip them into the smoking hot fat", 14, bold=True, fill=TEAL)]
    body += tin(50, 150, 420, 110)
    body += [R(70, 206, 380, 42, OIL, "none", 0, 4)]
    for x, y, r in [(180, 92, 20), (260, 80, 22), (330, 96, 18)]:
        body += potato(x, y, r)
    body += [arrow(180, 116, 180, 156, TEAL, 4), arrow(260, 106, 260, 146, TEAL, 4),
             arrow(330, 118, 330, 156, TEAL, 4)]
    body += [T(430, 120, "Fat is smoking hot", 13, bold=True)] + leader(410, 128, 390, 200)
    body += [T(260, 286, "Turn to coat. Fat can spit: use long oven gloves.", 12, bold=True, fill=RED)]
    save("christmas-roast-potatoes-step6.svg", "Potatoes going into hot fat",
         "Three potato pieces falling into a roasting tin of hot oil, shown in orange. Arrows point down into the fat. "
         "Text says the fat should be smoking hot, to turn the potatoes to coat them and that the fat can spit.",
         520, 300, body)


# ============================================================ 3. YORKSHIRE PUDDINGS
def yorkshire_hero():
    body = [T(260, 22, "A 12-hole tin of risen Yorkshire puddings", 14, bold=True, fill=TEAL)]

    def hole(cx, cy):
        return [E(cx, cy - 4, 22, 14, "#f8d28a", POTD, 2)]

    body += muffin_tin(115, 46, hole)
    body += [T(260, 294, "Risen, crisp and golden", 13, bold=True)]
    save("christmas-yorkshire-puddings.svg", "A 12-hole tin of Yorkshire puddings",
         "Overhead view of a 12-hole baking tin. Each hole holds a risen, golden Yorkshire pudding with a crisp top. "
         "Text says they are risen, crisp and golden.", 520, 300, body)


def yorkshire_step4():
    body = [T(260, 22, "Pour the batter into the hot oil quickly", 13, bold=True, fill=TEAL)]
    body += [R(120, 56, 130, 66, "#ffffff", INK, 3, 12)]
    body += [P("M250 66 L270 52 L270 80 L250 70", fill="#ffffff", stroke=INK, sw=3)]
    body += [L(190, 122, 190, 150, "#fef3c7", 8)]
    body += [T(160, 46, "Batter", 12, bold=True)] if False else []
    for x in (150, 260, 370):
        body += [R(x - 60, 176, 120, 22, OIL, "none", 0, 4)] if False else []
        body += [E(x, 178, 46, 14, OIL, POTD, 2)]
        body += [E(x, 170, 24, 9, "#fffbeb", INK, 2)]
    body += [T(260, 218, "Fill each hole about halfway", 13, bold=True)]
    body += [T(260, 240, "The fat should sizzle. Close the oven door straight away.", 12)]
    body += [T(400, 96, "Hot oil", 12, bold=True)] + leader(380, 104, 370, 166)
    save("christmas-yorkshire-puddings-step4.svg", "Pouring batter into hot oil",
         "A jug pouring batter into three holes of a tin that hold hot oil. Text says to pour the batter in quickly, "
         "fill each hole about halfway and close the oven door straight away.", 520, 260, body)


# ============================================================ 4. PIGS IN BLANKETS
def pigs_hero():
    body = [T(260, 22, "Bacon-wrapped sausages ready to roast", 14, bold=True, fill=TEAL)]
    body += [R(50, 210, 420, 22, TIN, TINS, 3, 6)]
    for k in range(3):
        x = 80 + k * 135
        body += [R(x, 172, 120, 28, SAUS, SAUSD, 2, 14)]
        body += bacon(x + 40, 164, 34, 44)
    body += [T(260, 280, "Roast until the bacon is crisp", 13, bold=True)]
    save("christmas-pigs-in-blankets.svg", "Bacon-wrapped sausages on a tray",
         "Three sausages wrapped in streaky bacon lie on a baking tray. Text says to roast them until the bacon is crisp.",
         520, 300, body)


def pigs_step2():
    body = [T(260, 22, "Wrap a half rasher round each sausage", 14, bold=True, fill=TEAL)]
    body += [R(110, 170, 300, 40, SAUS, SAUSD, 2, 20)]
    body += bacon(170, 160, 60, 60)
    for k in range(5):
        body.append(L(176 + k * 11, 214, 186 + k * 11, 164, BACD, 2))
    body += [arrow(200, 96, 200, 150, TEAL, 3)]
    body += [T(250, 84, "Tuck the ends underneath", 13, bold=True)] + leader(260, 92, 230, 136)
    body += [T(260, 256, "Join underneath, so the bacon stays closed.", 12, bold=True)]
    save("christmas-pigs-in-blankets-step2.svg", "Wrapping a sausage in bacon",
         "A sausage lies horizontally with a half rasher of bacon wrapped partly round it. An arrow points to the bacon. "
         "Text says to tuck the ends underneath and to join the bacon underneath.", 520, 270, body)


def pigs_step3():
    body = [T(260, 22, "Space them out on the tray", 14, bold=True, fill=TEAL)]
    body += [R(50, 60, 420, 190, "#f1f5f9", TINS, 3, 8)]
    for k in range(3):
        for j in range(2):
            x, y = 90 + k * 130, 96 + j * 84
            body += [R(x, y, 100, 24, SAUS, SAUSD, 2, 12)]
            body += bacon(x + 30, y - 6, 30, 36)
    body += [L(90, 230, 430, 230, TEAL, 2, "6 5")]
    body += [T(260, 268, "Leave a gap between each one", 13, bold=True)]
    save("christmas-pigs-in-blankets-step3.svg", "Spacing the sausages on the tray",
         "A baking tray seen from above with six bacon-wrapped sausages in two rows, spaced apart. A dashed line "
         "shows the gap. Text says to leave a gap between each one.", 520, 290, body)


# ============================================================ 5. GRAVY
def gravy_hero():
    body = [T(260, 22, "The roasting tin after roasting", 14, bold=True, fill=TEAL)]
    body += tin(50, 120, 420, 130)
    body += [R(70, 150, 380, 90, JUICE, "none", 0, 4)]
    body += [R(70, 150, 380, 22, "#fde68a", "none", 0, 4)]
    body += [T(260, 230, "Brown juices: the base of your gravy", 13, bold=True, fill=CREAM)]
    body += [T(430, 96, "Fat floats on top", 13, bold=True)] + leader(420, 104, 400, 158)
    body += [T(260, 280, "Keep the brown bits on the base", 13, bold=True)]
    save("christmas-gravy-from-the-roasting-tin.svg", "A roasting tin with pan juices",
         "A roasting tin seen from the side, with dark brown juices in the base and a layer of yellow fat on top. "
         "Labels say the fat floats on top and that the brown juices are the base of the gravy.", 520, 300, body)


def gravy_step1():
    body = [T(260, 40, "Spoon off most of the fat", 14, bold=True, fill=TEAL)]
    body += [R(100, 120, 320, 100, TIN, TINS, 3, 10)]
    body += [R(108, 150, 304, 62, JUICE, "none", 0, 6)]
    body += [R(108, 130, 304, 20, "#fde68a", "none", 0, 6)]
    body += [L(330, 70, 352, 120, INK, 5), E(354, 128, 22, 11, "#e5e7eb", INK, 3)]
    body += [T(260, 252, "Leave about 3 tablespoons of fat and juices", 12, bold=True)]
    save("christmas-gravy-from-the-roasting-tin-step1.svg", "Spooning off the fat",
         "A roasting tin with a layer of fat on top of the juices, and a spoon lifting most of the fat off. Text says "
         "to leave about three tablespoons of fat and juices in the tin.", 520, 270, body)


def gravy_step3():
    body = [T(260, 22, "Stir in flour and cook for 2 minutes", 14, bold=True, fill=TEAL)]
    body += [R(60, 120, 400, 110, TIN, TINS, 3, 10)]
    body += [R(110, 150, 300, 50, "#d6a25b", "none", 0, 10)]
    body += [T(260, 180, "Smooth brown paste", 13, bold=True)]
    body += [L(440, 40, 420, 116, INK, 6), E(432, 30, 14, 11, "#e5e7eb", INK, 3)]
    body += [T(260, 258, "Then add stock a splash at a time, whisking", 12, bold=True)]
    save("christmas-gravy-from-the-roasting-tin-step3.svg", "Stirring flour into the fat",
         "A roasting tin on the hob with flour stirred into the fat to make a smooth brown paste. A whisk sits above it. "
         "Text says to cook the flour for two minutes and to add stock a splash at a time.", 520, 270, body)


# ============================================================ 6. MINCE PIES
def mince_hero():
    body = [T(260, 22, "Mince pies in a 12-hole tin", 14, bold=True, fill=TEAL)]

    def hole(cx, cy):
        return [C(cx, cy, 25, fill=PASTRY, stroke=PASTRYD, sw=2), C(cx, cy + 2, 14, fill=MINCE, stroke="none", sw=0)]

    body += muffin_tin(115, 46, hole)
    body += [T(260, 294, "Golden pastry, sticky mincemeat inside", 13, bold=True)]
    save("christmas-mince-pies.svg", "A tin of mince pies",
         "Overhead view of a 12-hole tin with mince pie cases full of dark mincemeat. Text says they have pastry "
         "and mincemeat inside.", 520, 300, body)


def mince_step4():
    body = [T(260, 22, "Cut a circle for every hole", 14, bold=True, fill=TEAL)]
    body += [R(50, 60, 300, 200, PASTRY, PASTRYD, 3, 6)]
    for i in range(4):
        for j in range(3):
            body.append(dashed_circle(90 + i * 66, 100 + j * 60, 24, PASTRYD))
    body += [L(430, 62, 430, 92, INK, 5), C(430, 116, 26, fill="#e5e7eb", stroke=INK, sw=3)]
    body += [T(430, 170, "Pastry cutter", 12, bold=True)]
    body += [T(260, 282, "Re-roll the trimmings to make the lids", 12, bold=True)]
    save("christmas-mince-pies-step4.svg", "Cutting pastry circles",
         "A sheet of pastry with dashed circles marking where to cut. A round pastry cutter sits at the right. Text says "
         "to cut a circle for every hole and re-roll the trimmings for the lids.", 520, 296, body)


def mince_step5():
    body = [T(260, 22, "Fill, press on a lid, make a small hole", 13, bold=True, fill=TEAL)]
    # step 1: cup with filling
    body += [P("M70 110 L80 150 L160 150 L170 110 Z", PASTRY, PASTRYD, 3)]
    body += [E(120, 112, 46, 10, MINCE, "none", 0)]
    body += [T(120, 180, "1. Fill to two-thirds", 12, bold=True)]
    # step 2: lid pressed on
    body += [P("M290 110 L300 150 L380 150 L390 110 Z", PASTRY, PASTRYD, 3)]
    body += [arrow(340, 56, 340, 78, TEAL, 3)]
    body += [E(340, 92, 50, 12, PASTRY, PASTRYD, 3)]
    body += [T(340, 180, "2. Press on the lid", 12, bold=True)]
    body += [T(260, 230, "Pinch the edges so the lid stays on.", 12, bold=True)]
    body += [T(260, 252, "Brush with beaten egg, then snip a small hole.", 12)]
    save("christmas-mince-pies-step5.svg", "Filling and sealing mince pies",
         "Two steps. In the first, a pastry case is filled with mincemeat to about two-thirds full. In the second, a "
         "pastry lid is pressed on top. Text says to pinch the edges, brush with egg and snip a small hole.", 520, 270, body)


# ============================================================ 7. CHRISTMAS PUDDING
def pudding_hero():
    body = [T(260, 22, "Steaming the pudding in a pan of water", 14, bold=True, fill=TEAL)]
    body += [R(110, 220, 300, 50, TIN, TINS, 3, 8), R(90, 230, 22, 12, TIN, TINS, 2, 3),
             R(398, 230, 22, 12, TIN, TINS, 2, 3)]
    body += [R(116, 190, 288, 30, WATER, "none", 0, 4)]
    body += [P("M170 118 L350 118 L330 226 L190 226 Z", CREAM, MEATD, 3)]
    body += [E(260, 118, 92, 12, "#f5f5f4", MEATD, 2)]
    body += [T(440, 176, "Water halfway up", 13, bold=True)] + leader(430, 184, 398, 204)
    body += [T(90, 100, "Foil and paper lid", 13, bold=True)] + leader(130, 108, 170, 116)
    body += [T(260, 292, "Keep it simmering and top up the water", 12)]
    save("christmas-pudding-steamed.svg", "A pudding basin in a pan of water",
         "A pudding basin with a cream-coloured pudding sits in a large pan of water. The water comes halfway up the "
         "sides of the basin. Labels say water halfway up the basin, and foil and paper lid.", 520, 300, body)


def pudding_step2():
    body = [T(260, 22, "Cover, make a pleat, tie it tightly", 14, bold=True, fill=TEAL)]
    body += [E(260, 150, 130, 86, "#f5f5f4", MEATD, 4), E(260, 150, 110, 70, CREAM, MEATD, 3)]
    body += [P("M150 150 Q260 120 370 150", stroke=INK, sw=3)]
    body += [f'<ellipse cx="260" cy="150" rx="130" ry="86" fill="none" stroke="{POTD}" '
             f'stroke-width="5" stroke-dasharray="14 6"/>']
    body += [T(430, 84, "Make a pleat in the middle", 13, bold=True)] + leader(420, 92, 300, 128)
    body += [T(440, 240, "String tied tight", 13, bold=True)] + leader(420, 232, 370, 200)
    body += [T(260, 272, "The pleat gives the pudding room to rise.", 12)]
    save("christmas-pudding-steamed-step2.svg", "Covering the pudding basin",
         "A pudding basin seen from above with a paper and foil cover and a pleat across the middle. A dashed ring marks "
         "the string tied tightly around the rim. Text says the pleat gives the pudding room to rise.", 520, 290, body)


def pudding_step4():
    body = [T(260, 22, "Simmer gently, do not boil hard", 14, bold=True, fill=TEAL)]
    body += [R(120, 150, 280, 60, "#94a3b8", INK, 3, 8)]
    body += [R(120, 150, 280, 16, WATER, "none", 0, 4)]
    for x in (160, 260, 360):
        body.append(P(f"M{x} 128 Q{x + 10} 108 {x} 90", stroke="#9ca3af", sw=4))
    for x in (210, 270, 330):
        body.append(P(f"M{x} 226 l10 -14 l10 14 z", fill=FIRE, stroke="none", sw=0))
    body += [T(400, 76, "Small bubbles, steady steam", 13, bold=True)] + leader(400, 84, 372, 122)
    body += [T(260, 270, "Top up with boiling water every hour.", 12, bold=True)]
    save("christmas-pudding-steamed-step4.svg", "Steaming the pudding gently",
         "A pan on a hob with a gentle flame underneath and steam rising. Text says to simmer gently rather than boil "
         "hard, and to top up with boiling water every hour.", 520, 290, body)


# ============================================================ 8. CRANBERRY SAUCE
def cranberry_hero():
    body = [T(260, 22, "Cranberries simmering in a saucepan", 14, bold=True, fill=TEAL)]
    body += [R(410, 150, 60, 14, "#94a3b8", INK, 3, 6), R(110, 120, 300, 110, "#94a3b8", INK, 3, 14)]
    body += [R(130, 150, 260, 66, "#fca5a5", "none", 0, 4)]
    for k in range(14):
        body += cranberry(150 + (k * 37) % 230, 162 + (k * 23) % 40)
    body += [T(260, 262, "Stir until most of the berries have burst", 13, bold=True)]
    body += [T(430, 96, "Berries burst as they cook", 13, bold=True)] + leader(410, 104, 380, 150)
    save("christmas-cranberry-sauce.svg", "Cranberries in a saucepan",
         "A saucepan with red cranberries in it. Text says the berries burst as they cook and to stir until most of them "
         "have burst.", 520, 290, body)


def cranberry_step3():
    body = [T(260, 22, "Simmer until most berries have split", 14, bold=True, fill=TEAL)]
    body += [R(120, 90, 280, 120, "#94a3b8", INK, 3, 14), R(400, 124, 60, 14, "#94a3b8", INK, 3, 6)]
    body += [R(140, 110, 240, 80, "#fecaca", "none", 0, 6)]
    for k in range(12):
        body += cranberry(165 + (k * 41) % 200, 125 + (k * 29) % 50, split=(k % 3 == 0))
    body += [T(400, 52, "Split skins: ready", 13, bold=True)] + leader(400, 60, 360, 128)
    body += [T(260, 240, "Simmer gently for 5 to 10 minutes, stirring now and then.", 12, bold=True)]
    body += [T(260, 262, "The sauce thickens as it cools.", 12)]
    save("christmas-cranberry-sauce-step3.svg", "Cranberries splitting as they simmer",
         "A saucepan of cranberries simmering. Some berries have split open, marked with a small cross. Text says to "
         "simmer gently for 5 to 10 minutes and that the sauce thickens as it cools.", 520, 280, body)


def build():
    turkey_hero(); turkey_step2(); turkey_step7()
    potatoes_hero(); potatoes_step4(); potatoes_step6()
    yorkshire_hero(); yorkshire_step4()
    pigs_hero(); pigs_step2(); pigs_step3()
    gravy_hero(); gravy_step1(); gravy_step3()
    mince_hero(); mince_step4(); mince_step5()
    pudding_hero(); pudding_step2(); pudding_step4()
    cranberry_hero(); cranberry_step3()


if __name__ == "__main__":
    build()
    path = Path(__file__).resolve().parent / "christmas_alts.json"
    path.write_text(json.dumps(ALTS, indent=1, ensure_ascii=False), encoding="utf-8")
    print("Wrote", len(ALTS), "diagrams")
