"""Pictures of Section 11 of Computer Basics (looking after your PC): the lesson pictures and the section picture.
Drawn by make_computer_diagrams.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *

CLOTH = ("#5fd6cb", "#14948a")


def cloth(x, y, s=1):
    """A folded microfibre cloth, about 170 x 100, centred."""
    top = "M-82 -20Q-80 -30 -68 -34L34 -46Q48 -46 56 -38L82 -4Q84 6 74 10L-42 30Q-54 30 -62 22Z"
    dots = "".join(C(-48 + i * 17 + (j % 2) * 8, -24 + j * 11 - i * 1.6, 1.7, "#ffffff", e=' opacity=".45"') for i in range(7) for j in range(4))
    return G(x, y, s, E(4, 38, 84, 9, "#1e2f55", e=' opacity=".16"') + SH(P("M-62 14L-62 34Q-52 46 -40 44L74 24Q86 18 82 -4L74 10L-42 30Z", v("#19a99d", "#0f7a72")))
             + L("M-58 33Q-50 39 -40 37L76 17", "#8fe8df", 2.5) + SH(P(top, v(*CLOTH))) + dots + P("M-68 -28L32 -40Q44 -40 50 -34L72 -5L-44 21L-70 -12Z", "none", "#d6fbf7", 2, ' stroke-dasharray="6 5"'))


def brush(x, y, s=1):
    """A small soft brush with a wooden handle, bristles down to the left, centred."""
    hairs = "".join(L(f"M{-58 + i * 2.6:.1f} 2Q{-60 + i * 2.6:.1f} 19 {-65 + i * 2.9:.1f} {34 + (i % 3) * 2}", ("#6b5a4a", "#9a8670", "#bca78c")[i % 3], 3) for i in range(23))
    body = (hairs + SH(R(-62, -12, 66, 17, v(*METAL), 4, "#64748b", 1.5)) + L("M-48 -12V5M-10 -12V5", "#8c99ad", 2)
            + SH(P("M2 -12Q22 -12 34 -8L80 -10Q92 -8 92 -2Q92 6 80 7L34 3Q22 7 2 5Z", v("#e8a85c", "#a8642a"))) + C(80, -1.5, 3.5, "#6b3f18") + L("M10 -8Q34 -5 78 -7", "#ffd9a8", 2.5))
    return G(x, y, 1, G(0, 0, s, body, -28))


def air_can(x, y, s=1):
    """A can of air standing on y, with its nozzle and thin straw to the right and a short puff."""
    puff = "".join(L(f"M{a} {b}q10 {c} 20 {c}", "#38a6d8", 3.6) for a, b, c in ((84, -122, -7), (88, -112, 0), (84, -102, 7)))
    return G(x, y, s, E(0, 0, 34, 6, "#1e2f55", e=' opacity=".2"') + SH(R(-30, -100, 60, 100, h("#8fd0ff", "#2f86d8", "#1c5ea8"), 9)) + R(-30, -74, 60, 46, h("#ffffff", "#e3edfb", "#b9c8e0"))
             + P("M-12 -40Q-2 -62 8 -52Q20 -52 14 -40Z", "#7cc3ff") + R(-22, -96, 8, 90, "#ffffff", 4, e=' opacity=".35"') + SH(P("M-28 -100Q-26 -112 0 -112Q26 -112 28 -100Z", v(*METAL), "#64748b", 1.5))
             + R(-8, -124, 16, 13, v("#56647c", "#232c3d"), 3) + SH(R(-12, -134, 26, 11, v("#ef5b5b", "#b91c1c"), 4)) + L("M14 -116L78 -112", "#c92a2a", 4.5) + R(6, -121, 12, 9, "#2a364b", 2) + puff)


def wall_socket(x, y, w=92, hh=92):
    """A UK wall socket plate seen from the front, centred: a switch and three rectangular holes."""
    a, b = x - w / 2, y - hh / 2
    return (SH(R(a, b, w, hh, v("#ffffff", "#dfe5ee"), 10, "#9aa7bb", 2)) + R(x + w * .16, b + hh * .1, w * .2, hh * .24, v("#eef2f8", "#c3ccda"), 3, "#7c8aa2", 1.5)
            + R(x - w * .065, y - hh * .12, w * .13, hh * .2, "#2a364b", 1.5) + R(x - w * .27, y + hh * .2, w * .18, hh * .1, "#2a364b", 1.5) + R(x + w * .09, y + hh * .2, w * .18, hh * .1, "#2a364b", 1.5)
            + C(a + 9, y, 2.6, "#8391a8") + C(a + w - 9, y, 2.6, "#8391a8"))


def pulled_plug(x, y, s=1):
    """A UK three pin plug seen from the side, pins to the left, cable out of the bottom; x, y is the middle of its body."""
    brass = v("#ffe7a0", "#c99a2c")
    pins = R(-44, -30, 32, 9, brass, 2, "#8a6a1c", 1.2) + R(-38, 14, 26, 10, brass, 2, "#8a6a1c", 1.2) + R(-24, 14, 12, 10, "#2a364b")
    lead = L("M8 34C8 66 24 62 40 70", "#2a364b", 11) + L("M8 34C8 66 24 62 40 70", "#8391a8", 2.5)
    body = SH(P("M-14 -38H6Q22 -36 26 -18L28 8Q28 22 18 28L16 40H-2L-4 34H-14Z", v("#56647c", "#232c3d"))) + L("M-6 -30V26", "#8391a8", 2.5)
    return G(x, y, s, pins + lead + body)


def cleaning_kit():
    s = Sheet("Cleaning tools: a soft cloth, a soft brush, a can of air held upright and an unplugged power plug", "grey", (640, 500))
    for x, y, tone in ((12, 12, "teal"), (326, 12, "amber"), (12, 256, "blue"), (326, 256, "red")):
        s.add(panel(x, y, 302, 232, tone, 22))
    s.add(R(329, 259, 296, 226, "none", 20, TONES["red"][2], 6))
    s.add(cloth(163, 106, 1.15), brush(474, 106, 1.25), air_can(148, 424, .92))
    s.add(wall_socket(384, 354, 86, 86), pulled_plug(528, 340, 1.05))
    s.add("".join(L(f"M{436 + i * 4} {y}h20", "#c92a2a", 4) for i, y in enumerate((334, 356, 378))))
    for x, y, t, tone in ((163, 216, "Soft cloth", "teal"), (477, 216, "Soft brush", "amber"), (163, 462, "Air can", "blue"), (477, 462, "Unplug first", "red")):
        s.add(T(x, y, t, 27, True, TONES[tone][3]))
    return s


def taskbar(x, y, w):
    """A Windows-like task bar (Start is four round dots) along the foot of the screen of laptop_open(x, y, w)."""
    sw, foot = w * .84, y - w * .15 - 4
    return (R(x - sw / 2 + 6, foot - 12, sw - 12, 12, "#1e2f55") + "".join(C(x - 14 + dx, foot - 8 + dy, 1.5, "#7cc3ff") for dx in (0, 4) for dy in (0, 4))
            + "".join(R(x - 2 + i * 9, foot - 8.5, 5, 5, c, 1) for i, c in enumerate(("#ffc23c", "#3ecf63"))))


def sunflower(r=30):
    petals = "".join(G(0, 0, 1, E(0, -r * .7, r * .19, r * .36, v("#ffe05a", "#f5a90b")), i * 30) for i in range(12))
    return petals + C(0, 0, r * .42, rad("#a8692f", "#7a4a22", "#4d2b14")) + "".join(C(r * .2 * math.cos(i * 1.26), r * .2 * math.sin(i * 1.26), r * .055, "#d9a05a") for i in range(5))


def sun_photo(w=84, hh=92):
    return (SH(R(-w / 2, -hh / 2, w, hh, "#ffffff", 4)) + R(-w / 2 + 6, -hh / 2 + 6, w - 12, hh - 20, v("#9ed8ff", "#e3f4ff"), 2) + R(-w / 2 + 6, hh * .1, w - 12, hh / 2 - 14 - hh * .1, v("#7fd389", "#2f9348"))
            + L(f"M0 -4V{hh / 2 - 18}", "#2f7d3c", 4) + G(0, -hh * .14, 1, sunflower(w * .3)))


def sun_folder(x, y, s=1):
    """A folder with a sunflower on the front, centred."""
    return G(x, y, s, folder() + G(0, 12, 1, sunflower(17)))


def keep_or_remove():
    s = Sheet("Files being sorted into two boxes, one to keep and one to remove, after a careful look", "amber", (640, 500))
    s.add(R(0, 0, 640, 500, v("#f4dfbf", "#e2bd8a")), "".join(L(f"M0 {y}H640", "#c9a372", 2, ' opacity=".5"') for y in range(60, 500, 62)))
    # tray with mixed file shapes
    s.add(SH(P("M150 52H410L432 150H128Z", v("#aab8cf", "#7f8ea8"))))
    s.add(G(184, 92, 1, paper(w=56, hh=72), -12), G(244, 90, .8, sun_photo()), G(308, 96, 1.15, folder()), G(372, 90, 1.15, note()), G(346, 62, .5, envelope("teal")))
    s.add(SH(P("M128 128H432L424 168Q422 176 412 176H148Q138 176 136 168Z", v("#dfe6f0", "#96a3b8"))), R(230, 144, 100, 13, "#64748b", 6.5))
    # magnifier beside the tray
    s.add(G(520, 68, 1, magnifier(38)), tag(540, 164, "Look first", 25, 160, "blue", True, 46))
    for dd, ang, hx, hy, tone in (("M190 186Q160 200 160 220", 93, 160, 236, "green"), ("M392 188Q444 192 450 218", 80, 453, 236, "red")):
        s.add(L(dd, TONES[tone][2], 9), head_at(hx, hy, ang, tone, 1.1))
    # the two boxes: back, contents, then front
    for x, c_in, c1, c2, edge in ((24, "#2f7d4c", "#8fe0a8", "#2f9a55", "#0f5c2c"), (344, "#9c3a3a", "#f4a3a3", "#c93a3a", "#8f1919")):
        s.add(SH(P(f"M{x + 20} 302H{x + 252}L{x + 272} 362H{x}Z", c_in, edge, 2)))
        if x < 300:
            s.add(G(x + 90, 320, 1.15, G(0, 0, 1, sun_photo(), -7)), G(x + 188, 322, 1.1, paper(w=72, hh=92), 8))
        else:
            leaflet = (SH(P("M-42 -46L-12 -38L6 -52L22 -40L46 -44L36 -18L48 4L34 16L44 44L12 36L-2 48L-20 34L-44 40L-34 14L-48 -6L-36 -20Z", v("#f3ead2", "#d2c29c"), "#8a7a52", 2))
                       + L("M-32 -28L-8 -16L-20 4L2 18L-6 40M-8 -16L20 -24L14 2L38 10", "#a8966a", 2) + L("M-24 22h22M8 -34h18", "#8a7a52", 4))
            parcel = (SH(P("M-36 -22L-22 -36H42L36 -22Z", v("#e8bd86", "#c8975c")) + P("M36 -22L42 -36V26L36 40Z", "#a8713d") + R(-36, -22, 72, 62, v("#dca870", "#b47c46"), 3))
                      + R(-9, -22, 18, 62, "#f1d9ad") + P("M-9 -22L5 -36H23L9 -22Z", "#f6e6c4") + L("M-28 30h14M-28 22h10", "#7a4a22", 3) + L("M-9 -2l6 -5l6 6l6 -5", "#7a4a22", 2.5))
            s.add(G(x + 84, 318, 1, leaflet, -10), G(x + 194, 322, 1.05, parcel, 7))
        s.add(SH(P(f"M{x} 362H{x + 272}L{x + 260} 470Q{x + 259} 480 {x + 248} 480H{x + 24}Q{x + 13} 480 {x + 12} 470Z", v(c1, c2), edge, 2.5)), R(x - 4, 356, 280, 14, v(c1, c2), 6, edge, 2))
    s.add(tag(160, 424, "Keep", 30, 150, "green", True, 54), tag(480, 424, "Remove", 30, 170, "red", True, 54))
    return s


def three_copies():
    s = Sheet("The same folder kept three times: on a PC, on a USB stick in a drawer and online in the cloud", "blue", (640, 390))
    for x in (12, 222, 432):
        s.add(panel(x, 14, 196, 268, "grey" if x == 222 else "blue", 20))
    # laptop
    screen_ = R(56.6, 116, 106.8, 68, "#e3f4ff", 3) + sun_folder(110, 148, 1.05)
    s.add(laptop_open(110, 214, 164, screen_))
    # USB stick lying in an open drawer
    s.add(SH(P("M252 134H388L406 196H234Z", v("#8a5a30", "#6b4322"))))
    stick = SH(R(-62, -26, 98, 52, v("#5b9bf0", "#1f55b5"), 12)) + SH(R(34, -17, 30, 34, v(*METAL), 3, "#64748b", 1.5)) + R(44, -10, 7, 7, "#475569") + R(44, 3, 7, 7, "#475569") + C(-52, 0, 4, "#ffffff")
    s.add(G(320, 164, 1, stick), sun_folder(304, 163, .62))
    s.add(SH(R(230, 196, 180, 50, v("#d89c60", "#a86d38"), 5)), R(238, 203, 164, 36, "none", 4, "#8a5a30", 2.5), SH(R(296, 214, 48, 13, v(*METAL), 6.5)))
    # cloud
    cloud = "M486 208Q446 208 448 172Q450 142 478 140Q478 96 524 94Q552 70 578 100Q614 100 612 144Q636 154 630 182Q626 208 592 208Z"
    s.add(SH(P(cloud, v("#ffffff", "#d3e6ff"), "#2360d8", 4)), sun_folder(536, 156, 1.1))
    for x, t in ((110, "Your PC"), (320, "USB stick"), (530, "Online")):
        s.add(T(x, 268, t, 25, True, TONES["blue"][3]))
    s.add(L("M46 298V310Q46 320 58 320H582Q594 320 594 310V298", "#2360d8", 4), tag(320, 354, "Three copies", 26, 210, "blue", True, 48))
    return s


def slow_pc_steps():
    s = Sheet("Steps for a slow PC: save work, close apps, restart, update and free up space", "grey")
    disk = (SH(P("M-26 -28H18L28 -18V24Q28 28 24 28H-26Q-30 28 -30 24V-24Q-30 -28 -26 -28Z", v("#5b9bf0", "#1f55b5"))) + R(-16, -28, 28, 18, v(*METAL), 2) + R(2, -25, 6, 12, "#1f55b5")
            + R(-20, 2, 40, 26, "#ffffff", 3) + L("M-13 11h26M-13 19h18", "#8c99ad", 3))
    window_ = (SH(R(-30, -26, 60, 52, "#ffffff", 6, "#51607a", 2.5)) + P("M-30 -12V-20Q-30 -26 -24 -26H24Q30 -26 30 -20V-12Z", "#51607a")
               + SH(C(0, 7, 14, v("#ef5b5b", "#b91c1c"))) + L("M-5 2L5 12M5 2L-5 12", "#ffffff", 3.6))
    again = L("M17 -18A25 25 0 1 0 25 2", "#15803d", 9) + P("M6 -17L32 -34L32 -3Z", "#15803d")
    update = (SH(P("M-32 4H-17Q-15 13 0 13Q15 13 17 4H32V24Q32 29 27 29H-27Q-32 29 -32 24Z", v("#c9b0ff", "#7c3aed"), "#4a1fa3", 2))
              + P("M-7 -30H7V-12H17L0 5L-17 -12H-7Z", v("#8b5cf6", "#5b21b6")))
    room = (SH(P("M-30 -6H30V26Q30 29 27 29H-27Q-30 29 -30 26Z", v("#e8bd86", "#b47c46"))) + P("M-30 -6L-20 -20H20L30 -6Z", "#6b4322")
            + R(-18, -16, 14, 12, "#5b9bf0", 2) + P("M-30 -6L-44 -18L-33 -28L-20 -20Z", "#dca870") + P("M30 -6L44 -18L33 -28L20 -20Z", "#dca870") + P("M2 -16H18V-9H2Z", "none", "#d9a86a", 1.6, ' stroke-dasharray="3 3"'))
    steps_ = [(disk, "blue", "1 Save work"), (window_, "grey", "2 Close apps"), (again, "green", "3 Restart"), (update, "purple", "4 Update"), (room, "amber", "5 Free space")]
    for i in range(4):   # risers joining each step to the one above
        s.add(R(148 + i * 70, 370 - i * 90, 18, 74, h("#c08a55", "#8a5a30"), 2))
    for i, (art, tone, name) in enumerate(steps_):
        x, y = 42 + i * 70, 442 - i * 90
        s.add(SH(R(x, y, 124, 18, v("#e8b77a", "#a8713d"), 5)), R(x + 4, y + 2, 116, 4, "#ffffff", 2, e=' opacity=".35"'))
        s.add(disc(x + 48, y - 40, 36, tone, art, .82), T(x + 130, y - 25, name, 25, True, TONES[tone][3], "start"))
    return s


def spanner():
    return G(0, 0, 1, SH(P("M-9 -10V30Q-9 40 0 40Q9 40 9 30V-10Q24 -18 22 -34Q20 -42 14 -45V-27L0 -20L-14 -27V-45Q-20 -42 -22 -34Q-24 -18 -9 -10Z", v("#e8eef7", "#7c8aa2"), "#475569", 2.5)) + C(0, 29, 4, "#475569"), 40)


def giving():
    """Two hands passing a small box: one holds it from underneath, the other takes its side."""
    skin, edge = v(*SKINS["a"]), "#b9784f"
    box = SH(R(-22, -30, 34, 34, v("#e8bd86", "#b47c46"), 3)) + R(-10, -30, 10, 34, "#f1d9ad")
    under = (P("M-62 -2H-44V24H-62Z", v("#5b9bf0", "#1f55b5"))
             + P("M-45 0Q-34 -4 -26 1L-22 4H12Q21 5 20 10Q19 15 10 15L-4 16Q-10 25 -24 23L-45 20Z", skin, edge, 1.8) + L("M-4 9H11", edge, 1.6))
    taking = (P("M44 -24H62V4H44Z", v("#2fb3a5", "#127267"))
              + P("M45 -22Q34 -25 26 -23L12 -30Q4 -33 3 -28Q3 -24 16 -17L8 -16Q2 -14 4 -10Q6 -7 13 -8Q7 -5 9 -1Q11 2 18 0Q28 7 45 3Z", skin, edge, 1.8) + L("M13 -8L24 -9", edge, 1.6))
    return box + under + taking


def recycle_bin():
    body = SH(P("M-30 -26H30L25 34Q24 40 18 40H-18Q-24 40 -25 34Z", v("#5fc27f", "#15803d"), "#0f5c2c", 2.5) + R(-35, -37, 70, 12, v("#8fe0a8", "#2f9a55"), 5, "#0f5c2c", 2.5))
    arrows = "".join(G(0, 7, 1, L("M-9 -14.5A17 17 0 0 1 11 -13", "#ffffff", 5) + P("M7 -20L20 -7L3 -4Z", "#ffffff"), a) for a in (0, 120, 240))
    return body + arrows


def house_bin():
    body = (SH(P("M-28 -24H28L23 34Q22 40 16 40H-16Q-22 40 -23 34Z", v("#8a97ac", "#3f4b62"), "#2a364b", 2.5) + R(-33, -36, 66, 13, v("#a9b7cd", "#56647c"), 5, "#2a364b", 2.5))
            + R(-9, -43, 18, 8, "#2a364b", 3) + L("M-13 -12L-11 28M0 -12V28M13 -12L11 28", "#c3ccda", 4) + C(-17, 42, 5, "#19202f") + C(17, 42, 5, "#19202f"))
    return body + L("M-40 -38L40 40M40 -38L-40 40", "#ffffff", 15) + L("M-40 -38L40 40M40 -38L-40 40", "#d62f2f", 9)


def crt():
    """An old deep monitor with a small glass screen, centred on 0,0."""
    return (E(0, 92, 90, 9, "#1e2f55", e=' opacity=".18"') + SH(P("M-58 -74L-40 -92H62L78 -74Z", v("#f0e6cc", "#d8caa6")) + P("M68 -70L84 -84V26L68 44Z", v("#c9bb96", "#a8996f")))
            + SH(P("M-30 56H30L42 76H-42Z", v("#d8caa6", "#b3a47c"))) + SH(R(-58, 74, 116, 17, v("#f0e6cc", "#c9bb96"), 7))
            + SH(R(-80, -76, 160, 134, v("#f6eed8", "#d3c49e"), 12)) + R(-66, -64, 132, 98, "#8a7d5c", 14) + R(-60, -58, 120, 86, v("#7f9fa8", "#3f5f6c"), 16)
            + P("M-52 -40Q-50 -50 -38 -50H-4Q-36 -34 -52 2Z", "#ffffff", e=' opacity=".22"') + "".join(L(f"M{-58 + i * 9} 42v9", "#a8996f", 3) for i in range(5)) + C(46, 46, 5, "#7c8aa2") + C(60, 46, 3, "#7cf29a"))


def old_pc_choices():
    s = Sheet("Choices for an old PC: repair, give away or take to a recycling point, but never the household rubbish", "grey")
    for x, y, tone, art, sc, t in ((12, 12, "blue", spanner(), 1.2, "Repair"), (420, 12, "green", giving(), 1.3, "Give away"),
                                   (12, 262, "teal", recycle_bin(), 1.2, "Recycle point"), (420, 262, "red", house_bin(), 1.1, "Not the rubbish")):
        s.add(panel(x, y, 208, 206, tone, 22), G(x + 104, y + (90 if tone == "green" else 80), sc, art), T(x + 104, y + 184, t, 24, True, TONES[tone][3]))
    s.add(G(318, 238, 1, crt()))
    return s


def uk_plug_in(x, y):
    """A square plug sitting in a socket, seen from the front, cable out of the bottom."""
    return SH(R(x - 25, y - 22, 50, 50, v("#56647c", "#232c3d"), 9)) + R(x - 16, y - 14, 32, 6, "#8391a8", 3) + R(x - 8, y + 24, 16, 14, "#232c3d", 3)


def before_you_give_away():
    s = Sheet("A checklist before passing on a PC: back up, sign out, wipe and pass it on", "blue")
    s.add(SH(R(14, 34, 344, 434, v("#c99a6b", "#8a5a30"), 18)), SH(R(30, 62, 312, 390, v("#ffffff", "#f2f5fa"), 8)))
    s.add(SH(R(122, 16, 128, 52, v(*METAL), 12, "#64748b", 2)), C(186, 34, 9, "#ffffff", "#64748b", 3), R(140, 50, 92, 8, "#8c99ad", 4))
    door = (R(-20, -28, 34, 56, "#6b4322", 3) + SH(P("M-18 -26L8 -18V34L-18 26Z", v("#e0ac72", "#a8713d"))) + C(2, 6, 3, "#ffd76a")
            + L("M14 2H32", "#15803d", 6) + P("M28 -8L42 2L28 12Z", "#15803d"))
    clean = spark(-4, 4, 1.8, "#38a6d8") + spark(20, -18, .85, "#8b5cf6") + spark(19, 20, .65, "#f5a90b")
    box = (SH(P("M-28 -10L-16 -24H32L28 -10Z", "#e8bd86") + P("M28 -10L32 -24V20L28 30Z", "#a8713d") + R(-28, -10, 56, 40, v("#dca870", "#b47c46"), 3)) + R(-7, -10, 14, 40, "#f1d9ad") + P("M-7 -10L5 -24H19L7 -10Z", "#f6e6c4"))
    for i, (art, sc, t) in enumerate(((G(0, 0, 1, folder()), .9, "1 Back up"), (door, .95, "2 Sign out"), (clean, 1, "3 Wipe"), (box, .95, "4 Pass it on"))):
        y = 116 + i * 94
        s.add(G(64, y, 1, tick(19)), G(130, y, sc, art), T(178, y + 9, t, 25, True, INK, "start"))
        if i < 3:
            s.add(L(f"M46 {y + 47}H326", "#dbe2ec", 2.5))
    # laptop on a small table, plugged into the wall
    s.add(floor(496, 466, 100), R(412, 368, 14, 96, h("#b47c46", "#80522a"), 2), R(574, 368, 14, 96, h("#b47c46", "#80522a"), 2), SH(R(378, 354, 244, 18, v("#e0ac72", "#a8713d"), 4)))
    s.add(wall_socket(566, 130, 92, 92))
    lead = "M566 168C566 212 624 214 618 280C614 330 612 344 566 342"
    s.add(uk_plug_in(566, 136), L(lead, "#2a364b", 8), L(lead, "#8391a8", 2))
    s.add(laptop_open(478, 354, 180), R(556, 336, 14, 11, v("#56647c", "#232c3d"), 3))
    s.add(taskbar(478, 354, 180))
    return s


def section():
    s = Sheet("A shed office desk with a laptop, a folded cloth, a small brush and a USB stick, a plant and watering can on a shelf, and light from a window", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(30, 34, 130, 112))
    s.add(P("M30 146L160 146L300 318H90Z", "#fff6c4", e=' opacity=".28"'))
    s.add(SH(R(286, 100, 172, 10, v("#c08a55", "#8a5a30"), 3)), L("M302 110v16l16 -16M442 110v16l-16 -16", "#8a5a30", 5))
    s.add(pot_plant(326, 100, .9), watering_can(410, 100, .72))
    s.add(R(0, 318, 480, 22, v("#c99a6b", "#a5774c")), desk_front(18, 238, 444, 17, 74))
    s.add(laptop_open(212, 250, 168))
    s.add(taskbar(212, 250, 168))
    s.add(cloth(74, 234, .5), brush(352, 222, .68))
    stick = SH(R(-22, -9, 34, 18, v("#5b9bf0", "#1f55b5"), 5)) + R(11, -6, 14, 12, v(*METAL), 1, "#64748b", 1) + C(-16, 0, 2, "#ffffff")
    s.add(E(424, 244, 28, 4, "#1e2f55", e=' opacity=".18"'), G(422, 236, 1.05, stick))
    return s


LESSON = {"cleaning-kit.svg": cleaning_kit, "keep-or-remove.svg": keep_or_remove, "three-copies.svg": three_copies, "slow-pc-steps.svg": slow_pc_steps,
          "old-pc-choices.svg": old_pc_choices, "before-you-give-away.svg": before_you_give_away}
