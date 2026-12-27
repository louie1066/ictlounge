"""Pictures of the AI course, Section 8: Bias and Misinformation. Run through make_ai_diagrams.py."""
from ai_art_lib import *

GREENA = ("#b6ec96", "#3d9a35")


def belt(x, y, w): return SH(R(x, y, w, 24, v("#5b6b86", "#263247"), 12)) + "".join(C(x + 14 + i * 30, y + 12, 7, "#aab8cc") for i in range(int((w - 10) / 30)))


def unequal():
    s = Sheet("A sorter trained only on red apples marks a red apple as good but a good green apple as bruised")
    s.add(panel(16, 14, 608, 148, "red"), pill(320, 40, "Learned from red apples only", "red", 22), belt(40, 124, 560), *(G(92 + k * 91, 94, .84, apple()) for k in range(6)))
    s.add(arrow(320, 166, 320, 190, "grey"), SH(R(206, 196, 228, 84, v("#6ba3ea", "#244f8c"), 18, "#ffffff", 4)), R(222, 212, 74, 52, "#0f1f3d", 10), C(243, 238, 8, "#7fe0ff"), C(275, 238, 8, "#7fe0ff"), T(364, 232, "The", 22, True, "#fff"), T(364, 258, "sorter", 22, True, "#fff"))
    s.add(L("M206 240H164V268", TONES["green"][2], 8), head_at(164, 288, 90, "green"), L("M434 240H476V268", TONES["red"][2], 8), head_at(476, 288, 90, "red"))
    for x, col, t, tone, art in ((164, None, "Good", "green", tick(21)), (476, GREENA, "Bruised?", "red", cross(21))):
        s.add(panel(x - 132, 294, 264, 172, tone), G(x, 350, 1.3, apple(*([col] if col else []))), pill(x, 432, " ", tone, 25, 216, 48), T(x + 20, 441, t, 26, True, "#ffffff"), G(x - 80, 432, .85, art))
    s.save("s8-unequal-data-2.svg")


def sources():
    s = Sheet("Four ways bias gets into AI: missing examples, old unfairness, unfair labels and the wrong goal")
    for x, y, tone, a, b, c in ((16, 16, "blue", "Missing examples", "Some groups", "are not there"), (326, 16, "amber", "Old unfairness", "Past choices", "get copied"), (16, 246, "purple", "Unfair labels", "People's views", "slip in"), (326, 246, "red", "Wrong goal", "Clicks matter", "more than truth")):
        s.add(panel(x, y, 298, 218, tone), pill(x + 149, y + 28, a, tone, 21), T(x + 149, y + 176, b, 20, False), T(x + 149, y + 202, c, 20, False))
    for i, (t, sk, hr) in enumerate((("#2a7de1", "a", "brown"), ("#0f8a80", "a", "fair"), ("#e8772e", "a", "red"))):
        s.add(G(62 + i * 58, 122, 1.35, peep(t, sk, hr)))
    s.add(P("M224 162Q224 126 252 126Q280 126 280 162Z", "#ffffff", "#2360d8", 3, ' stroke-dasharray="7 6"'), C(252, 107, 18, "#ffffff", "#2360d8", 3, ' stroke-dasharray="7 6"'), T(252, 116, "?", 26, True, "#2360d8"))
    s.add(G(422, 120, .92, openbook()), G(552, 122, .94, clock(34, 10, 10)), L("M516 92A48 48 0 0 1 586 90", "#b45309", 6), head_at(511, 99, 125, "amber", .8))
    for x, y, t, rot, tone in ((106, 326, "neat", -10, "green"), (224, 336, "messy", 9, "red")):
        s.add(G(x, y, 1, SH(P("M-56 -24H34L58 0L34 24H-56Q-62 24 -62 18V-18Q-62 -24 -56 -24Z", v("#ffffff", "#e9ddff"), TONES[tone][2], 3)) + C(36, 0, 6, "#6d35d9") + T(-14, 8, t, 23, True, TONES[tone][3]), rot))
    s.add(SH(C(446, 344, 44, v("#ffffff", "#e3eaf4"))), *(C(446, 344, r, c) for r, c in ((39, "#e0454a"), (29, "#ffffff"), (19, "#e0454a"), (8, "#ffffff"))), L("M446 344L508 310", "#5f3a1c", 6), P("M502 305L532 291L524 310L514 322Z", "#2360d8"), pill(556, 352, "+1 click", "red", 17, 96, 32))
    s.save("s8-where-bias-2.svg")


def check_share():
    s = Sheet("Four checks before you share, in order: stop, source, other sources and date")
    s.add(pill(320, 32, "Check before you share", "blue", 25))
    items = ((stop_(), .92, "Stop", "Am I being rushed or upset?", "red"), (face(theo(), 32, "blue") + G(18, 18, .5, magnifier()), .82, "Source", "Who made it? How do they know?", "blue"),
             (G(-16, 0, .74, book("#6d35d9")) + G(12, 4, .74, book("#0f766e")), .88, "Other sources", "Do trusted places agree?", "purple"), (calendar("17"), .86, "Date", "When is it from?", "amber"))
    rows(s, items, 58, 90, 14)
    s.save("s8-check-share-2.svg")


def draw():
    unequal(); sources(); check_share()


def balance(k=0, l="", r=""):   # a small balance; k: how far the left side is down, in pixels
    return floor(0, 104, 60) + SH(R(-6, -84, 12, 176, h("#dfe6f0", "#7c8aa2"), 4) + P("M-44 104Q-40 88 0 86Q40 88 44 104Z", v("#8391a8", "#475569")) + L(f"M-82 {-76 + k}L82 {-76 - k}", "#8391a8", 9) + C(0, -76, 12, rad("#fff3b0", "#f5b431", "#b86a04"))) + "".join(L(f"M{x} {y}l-30 62M{x} {y}l30 62", "#64748b", 3) + SH(P(f"M{x - 38} {y + 62}H{x + 38}Q{x + 28} {y + 88} {x} {y + 88}Q{x - 28} {y + 88} {x - 38} {y + 62}Z", v("#ffd76a", "#c9780a"))) + G(x, y + 44, 1, a) for x, y, a in ((-82, -76 + k, l), (82, -76 - k, r)))


def section_picture(add):
    s = Sheet("A magnifying glass checks a post with a warning sign, beside a balance that leans to one side", "red", (W, H))
    warn = SH(P("M0 -30L34 28H-34Z", v("#ffe27a", "#f5a90b"), "#b86a04", 3)) + L("M0 -10V9", "#5b3504", 6) + C(0, 19, 3.6, "#5b3504")
    s.add(G(134, 166, 1, card(-106, -136, 212, 272, 18) + G(-66, -96, .56, face(theo(), 40, "blue")) + lines(-30, -106, (100, 66), 20, "#b6c2d4", 9) + G(0, -8, 1.85, scene(98, 60)) + lines(-84, 76, (168, 132, 96), 20, "#b6c2d4", 9), -3), G(62, 188, .8, warn), G(204, 230, 1.7, magnifier()),
          G(368, 190, .88, balance(20, G(0, 0, .5, apple()) + G(-20, 4, .5, apple()) + G(20, 4, .5, apple()), G(0, 2, .5, apple(GREENA)))))
    add(8, "section-8-bias-misinformation-2.svg", s)
