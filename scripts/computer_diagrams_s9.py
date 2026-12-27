"""Pictures of Section 9 of Computer Basics (everyday life online): the lesson pictures and the section picture.
Drawn by make_computer_diagrams.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *
from computer_diagrams_s8 import IVAN

GREEN, RED = TONES["green"][2], TONES["red"][2]


def glove(x, y, s=1, rot=0, col=("#7fd39a", "#2f8f55")):
    """A garden glove, fingers up, centred; the thumb is on the right."""
    edge, f = "#14502a", v(*col)
    fingers = "".join(R(a, t, 12, -t + 2, f, 6, edge, 2) for a, t in ((-25, -44), (-12, -52), (1, -50), (14, -40)))
    thumb = G(21, 4, 1, R(-7, -30, 14, 36, f, 7, edge, 2), 42)
    palm = P("M-25 -12H26V14Q24 28 18 32H-18Q-25 28 -25 14Z", col[1]) + P("M-23.5 -14H24.5V14Q22 28 16 31H-17Q-23 28 -23.5 14Z", f)
    cuff = R(-21, 29, 42, 19, v("#ffd76a", "#e09112"), 5, "#8a5a06", 2) + L("M-13 33v11M-4 33v11M5 33v11M14 33v11", "#8a5a06", 2)
    return G(x, y, s, SH(thumb + fingers + palm + cuff) + P("M-16 2Q0 -8 16 2V18Q0 26 -16 18Z", "#ffffff", e=' opacity=".25"'), rot)


def seed_packet(x, y, s=1, rot=0, col="#2f9348", bloom="#e4572e"):
    """A packet of seeds, centred, 44 x 62."""
    flower = "".join(G(0, 4, 1, E(0, -10, 4.5, 8, bloom), i * 60) for i in range(6)) + C(0, 4, 5, "#ffd34d")
    return G(x, y, s, SH(R(-22, -31, 44, 62, v("#fffdf5", "#f3ead2"), 3)) + R(-22, -31, 44, 13, col, 3) + flower + L("M-12 24h24", "#8c99ad", 3), rot)


def form():
    s = Sheet("A web form with two required boxes, one optional box, a box already ticked and an empty box", "blue", (640, 480))
    s.add(SH(R(36, 18, 568, 444, v("#fffef9", "#f7f2e4"), 14)), R(36, 18, 568, 16, v("#5b9bf0", "#2360d8"), 8))
    for i, (name, need, star) in enumerate((("Name", "Required", True), ("Email", "Required", True), ("Phone", "Optional", False))):
        y = 58 + i * 76
        s.add(T(66, y + 35, name, 28, True, INK, "start"))
        if star:
            s.add(T(150, y + 38, "*", 34, True, RED))
        s.add(R(184, y, 250, 52, "#ffffff", 8, "#8c99ad", 2.5), T(456, y + 34, need, 25, True, TONES["red"][3] if star else SOFT, "start"))
    s.add(L("M66 290H574", "#d9cfb4", 2.5))
    s.add(R(66, 312, 40, 40, "#ffffff", 8, "#2360d8", 3.5), L("M74 332L83 343L99 320", "#2360d8", 6), T(124, 341, "Send me offers", 26, False, INK, "start"))
    s.add(tag(492, 332, "Already ticked", 24, 190, "amber", True, 50), L("M392 332H318", "#b45309", 4), head_at(306, 332, 180, "amber", .9))
    s.add(R(66, 388, 40, 40, "#ffffff", 8, "#64748b", 3.5), T(124, 417, "I agree", 26, False, INK, "start"))
    return s


def van(x, y, s=1):
    """A small delivery van facing right, centred on its body."""
    return G(x, y, s, SH(R(-46, -30, 58, 46, v("#7cc3ff", "#2360d8"), 6) + P("M14 -18H32Q38 -18 42 -11L48 0V16H14Z", v("#ffd76a", "#e09112")))
             + P("M21 -12H31L39 0H21Z", "#e6f4ff") + R(-36, -18, 28, 20, "#ffffff", 3, e=' opacity=".8"') + L("M-22 -18V2", "#2360d8", 3)
             + "".join(C(a, 18, 11, "#1f2937") + C(a, 18, 4.5, "#cbd5e1") for a in (-28, 29)) + L("M-66 -16H-52M-70 -2H-52M-64 12H-52", "#8c99ad", 4))


def receipt():
    s = Sheet("A short receipt with a packet of seeds, garden gloves, a delivery line and the total circled", "green", (640, 480))
    zig = "".join(f"L{500 - i * 24 - 12} 464L{500 - i * 24 - 24} 452" for i in range(15))
    s.add(SH(P(f"M140 20H500V452{zig}Z", v("#ffffff", "#f4f6fa"), "#a9b6ca", 2)))
    s.add(seed_packet(196, 82, 1.2, -6), lines(250, 82, (120,), 1, "#a9b6ca", 10), lines(420, 82, (44,), 1, "#64748b", 10))
    s.add(L("M166 130H474", "#c3cede", 2, ' stroke-dasharray="6 6"'))
    s.add(glove(182, 183, .78, -12), glove(218, 185, .78, 12), lines(262, 184, (108,), 1, "#a9b6ca", 10), lines(420, 184, (44,), 1, "#64748b", 10))
    s.add(L("M166 236H474", "#c3cede", 2, ' stroke-dasharray="6 6"'))
    s.add(van(210, 276, .95), T(262, 286, "Delivery", 28, False, INK, "start"), lines(420, 277, (44,), 1, "#64748b", 10))
    s.add(R(166, 322, 308, 9, INK, 4))
    s.add(T(226, 394, "Total", 40, True, INK), lines(384, 381, (80,), 1, INK, 15))
    s.add(L("M300 368C286 336 196 334 168 362C142 394 172 428 232 428C290 428 320 404 302 374C292 358 268 346 240 344", "#c92a2a", 6))
    return s


def pay_card(x, y):
    return G(x, y, 1, SH(R(-62, -40, 124, 80, v("#5b9bf0", "#1f55b5"), 10)) + R(-62, -26, 124, 15, "#14305c") + R(-48, 6, 27, 20, v("#ffe27a", "#dd9d10"), 4) + lines(-8, 16, (54,), 1, "#cfe1ff", 7))


def bank(x, y, s=1):
    """A small bank building standing on y, about 150 x 130."""
    stone_ = v("#ffffff", "#cfd8e6")
    cols = "".join(R(a, -78, 16, 62, h("#ffffff", "#dbe2ec", "#aab6c9"), 3) for a in (-58, -26, 10, 42))
    return G(x, y, s, E(0, 2, 88, 8, "#1e2f55", e=' opacity=".18"') + SH(R(-66, -82, 132, 70, "#8c99ad", 2) + cols + P("M-76 -84L0 -132L76 -84Z", stone_, "#64748b", 2.5)
             + R(-72, -86, 144, 10, stone_, 3, "#64748b", 2) + R(-72, -16, 144, 9, stone_, 2, "#64748b", 2) + R(-80, -8, 160, 10, stone_, 3, "#64748b", 2)) + C(0, -102, 11, v("#ffd76a", "#dd8d10"), "#9a5a06", 2))


def warning(x, y, s=1):
    return G(x, y, s, SH(P("M0 -32L34 26H-34Z", v("#ef5b5b", "#b91c1c"), "#ffffff", 4)) + L("M0 -12V8", "#ffffff", 7) + C(0, 18, 4, "#ffffff"))


def ways_to_pay():
    s = Sheet("A card and a payment service with ticks, and a bank transfer with a warning sign", "grey", (640, 340))
    for x, tone in ((10, "blue"), (220, "purple"), (430, "amber")):
        s.add(panel(x, 14, 200, 312, tone, 20))
    s.add(pay_card(110, 108), G(110, 208, 1, tick(33)), T(110, 296, "Card", 27, True, TONES["blue"][3]))
    s.add(G(290, 108, .78, shield(L("M-22 0L-6 16L24 -20", "#ffffff", 12))), SH(R(342, 62, 52, 96, v(*DARK), 10)), R(347, 71, 42, 78, "#e8f4ff", 5), R(358, 65, 20, 3, "#0d121d", 1.5),
          C(368, 100, 13, "#c9b4ff"), lines(355, 124, (26,), 1, "#8c99ad", 5), lines(357, 136, (22,), 1, "#8c99ad", 5))
    s.add(G(320, 208, 1, tick(33)), T(320, 278, "Payment", 27, True, TONES["purple"][3]), T(320, 310, "service", 27, True, TONES["purple"][3]))
    s.add(bank(530, 164, .9), warning(530, 210), T(530, 278, "Bank", 27, True, TONES["amber"][3]), T(530, 310, "transfer", 27, True, TONES["amber"][3]))
    return s


def own_way():
    s = Sheet("Reach the bank by its official app or by typing the address, not by a link in a message", "teal", (640, 480))
    # the three paths
    for dd in ("M104 262C104 180 170 120 236 112", "M320 318V166"):
        s.add(L(dd, "#ffffff", 26), L(dd, GREEN, 16))
    red = "M536 254C536 180 478 120 406 112"
    s.add(L(red, "#ffffff", 26), L(red, RED, 14, ' stroke-dasharray="20 22"'))
    s.add(G(465, 138, 1, cross(24)))
    s.add(bank(320, 158, 1.05))
    # official app
    s.add(SH(R(52, 262, 104, 150, v(*DARK), 17)), R(59, 274, 90, 126, v("#d9ebff", "#a9d0ff"), 8), R(88, 266, 32, 4, "#0d121d", 2))
    s.add(SH(R(74, 300, 60, 60, v("#3fc06b", "#15803d"), 14)), G(104, 346, .3, bank(0, 0)), lines(84, 378, (40,), 1, "#64748b", 6))
    # address bar
    s.add(SH(R(214, 318, 212, 94, "#ffffff", 12)), P("M214 346V330Q214 318 226 318H414Q426 318 426 330V346Z", v("#5b6b86", "#3a475e")))
    s.add("".join(C(232 + i * 16, 332, 4.5, c) for i, c in enumerate(("#ff6b61", "#ffc23c", "#3ecf63"))))
    s.add(R(226, 360, 188, 38, "#eef2f8", 19, GREEN, 3.5), R(242, 373, 13, 11, GREEN, 2.5), L("M244.5 373V370A4 4 0 0 1 252.5 370V373", GREEN, 2.6), lines(266, 379, (104,), 1, INK, 6), R(376, 367, 3.5, 24, "#2360d8", 1.5))
    # text message with a link
    s.add(SH(R(484, 254, 104, 158, v(*DARK), 17)), R(491, 266, 90, 134, "#ffffff", 8), R(520, 258, 32, 4, "#0d121d", 2))
    s.add(R(497, 286, 78, 90, "#e8edf5", 12), lines(507, 304, (56, 46), 14, "#8c99ad", 6), L("M507 344H563M507 358H545", "#2360d8", 5))
    s.add(T(104, 450, "Official app", 24, True, TONES["green"][3]), T(320, 450, "Type the address", 24, True, TONES["green"][3]), T(532, 450, "Link in a message", 22, True, TONES["red"][3]))
    return s


def gardener(x, y, s=1):
    """Ivan in a straw hat, head on x, y."""
    straw = v("#ffe59a", "#d9a93a")
    hat = SH(E(0, -28, 52, 12, straw, "#a8781c", 2) + P("M-30 -30Q-28 -60 0 -60Q28 -60 30 -30Q0 -20 -30 -30Z", straw, "#a8781c", 2)) + P("M-29 -38Q0 -29 29 -38L30 -31Q0 -21 -30 -31Z", "#2f8f55")
    return G(x, y, s, bust(*IVAN, "smile") + L("M-30 52L-26 100M30 52L26 100", "#1d5c38", 9) + hat)


def mic(x, y):
    return G(x, y, 1, R(-10, -23, 20, 32, "#ffffff", 10) + L("M-18 -3A18 18 0 0 0 18 -3M0 15V24M-11 24H11", "#ffffff", 5))


def video_call():
    s = Sheet("A video call on a laptop with buttons for mute, camera, blur and leave", "purple", (640, 480))
    s.add(SH(R(106, 14, 428, 296, v(*DARK), 16)), C(320, 24, 3, "#8fa0bb"))
    garden = (R(120, 34, 400, 262, v("#a9dcff", "#e9f6ff")) + C(470, 82, 24, "#ffdc5e") + E(170, 242, 140, 50, v("#8fd477", "#4ea84f")) + E(470, 252, 160, 56, v("#7cc96b", "#3f9446")) + R(120, 250, 400, 46, v("#6fbd5c", "#3c8b40"))
              + pot_plant(172, 282, 1.3) + pot_plant(470, 282, 1.05) + gardener(320, 150, 1.5))
    s.add(clip("", R(120, 34, 400, 262, "#fff", 6), garden))
    s.add(SH(P("M106 308H534L566 334Q568 342 556 342H84Q72 342 74 334Z", v("#eef2f8", "#aab6c9"))), R(280, 310, 80, 8, "#8c99ad", 4))
    camera = G(250, 396, 1, R(-24, -15, 32, 30, "#ffffff", 6) + P("M10 -4L25 -15V15L10 4Z", "#ffffff"))
    blur = G(390, 396, 1, R(-25, -25, 50, 50, halo("#ffffff", 1), 16) + "".join(C(a, b, r, "#ffffff", e=f' opacity="{o}"') for a, b, r, o in ((-8, 4, 12, .85), (9, 6, 10, .8), (2, -7, 12, .9), (-16, -11, 4, .5), (17, -10, 3.5, .5), (-13, 18, 3, .45), (16, 19, 4, .45))))
    phone_ = G(530, 398, 1.15, P("M-22 -6Q0 -22 22 -6L25 3Q22 9 14 6L11 -3Q0 -7 -11 -3L-14 6Q-22 9 -25 3Z", "#ffffff"))
    for x, tone, art, name in ((110, "blue", mic(110, 396), "Mute"), (250, "teal", camera, "Camera"), (390, "purple", blur, "Blur"), (530, "red", phone_, "Leave")):
        s.add(SH(C(x, 396, 40, v(TONES[tone][2], TONES[tone][3]), "#ffffff", 4)), art, T(x, 464, name, 25, True, TONES[tone][3]))
    return s


def sun_head(x, y, r):
    petals = "".join(G(0, 0, 1, E(0, -r * .7, r * .2, r * .38, v("#ffe05a", "#f5a90b")), i * 30) for i in range(12))
    return G(x, y, 1, petals + C(0, 0, r * .44, rad("#a8692f", "#7a4a22", "#4d2b14")) + "".join(C(r * .2 * math.cos(i * 1.26), r * .2 * math.sin(i * 1.26), r * .055, "#d9a05a") for i in range(5)))


def sunflower_stem(x, y, r, foot):
    leaf = P(f"M{x} {(y + foot) / 2 + 8}q{r} -{r * .5} {r * 1.2} {r * .1}q-{r * .7} {r * .6} -{r * 1.2} -{r * .1}Z", v("#6fc66a", "#2f8f3c"))
    return L(f"M{x} {y}Q{x + 6} {(y + foot) / 2} {x} {foot}", "#2f7d3c", r * .16) + leaf + sun_head(x, y, r)


def credit():
    s = Sheet("A picture of sunflowers with a credit line under it naming its maker", "amber", (640, 480))
    s.add(SH(R(30, 20, 440, 440, v("#c4874f", "#8f5a2b"), 10)), R(46, 36, 408, 408, "#ffffff", 4))
    field = R(56, 46, 388, 282, v("#8fd0ff", "#e3f4ff")) + C(400, 86, 24, "#fff1a8") + E(120, 96, 40, 16, "#ffffff") + E(150, 86, 30, 18, "#ffffff") + E(250, 240, 260, 60, v("#8fd477", "#4ea84f")) + R(56, 250, 388, 80, v("#6fbd5c", "#3c8b40"))
    field += "".join(sunflower_stem(x, y, r, 334) for x, y, r in ((82, 210, 18), (136, 196, 20), (198, 214, 17), (312, 200, 20), (370, 216, 17), (424, 196, 19), (110, 270, 30), (252, 232, 40), (392, 268, 32), (178, 292, 25), (330, 296, 24)))
    s.add(clip("", R(56, 46, 388, 282, "#fff", 4), field))
    s.add(R(56, 340, 388, 94, v("#f6f8fb", "#e6ecf5"), 6), T(250, 382, "Photo: Ana Reyes", 30, True, INK), T(250, 418, "Free to use", 24, False, SOFT))
    s.add(tag(558, 380, "Credit", 28, 120, "blue", True, 56), L("M496 380H482", "#2360d8", 5), head_at(466, 380, 180, "blue", .9))
    return s


def pair(x, y):
    one = lambda a, col, hair: G(a, 0, 1, peep(col, "a" if hair == "brown" else "c", hair))
    return G(x, y, .9, one(-13, "#2a7de1", "brown") + one(14, "#e8772e", "black"))


def think_post():
    s = Sheet("A message waiting to be sent, with three questions: is it kind, is it true, do they mind", "green", (640, 480))
    s.add(SH(R(36, 18, 236, 444, v(*DARK), 30)), R(48, 38, 212, 404, v("#ffffff", "#eef3fb"), 14), R(124, 24, 60, 7, "#0d121d", 3.5))
    s.add(C(82, 74, 18, v("#c3cede", "#8c99ad")), lines(112, 74, (86,), 1, "#8c99ad", 8), L("M48 104H260", "#dbe2ec", 2))
    s.add(R(62, 126, 144, 60, "#e8edf5", 16), lines(78, 146, (108, 78), 18, "#a9b6ca", 7))
    # the message still in its box, not sent
    s.add(R(58, 300, 192, 122, "#ffffff", 16, "#2360d8", 3.5), lines(74, 326, (150, 136, 156, 80), 19, "#475569", 7), R(162, 373, 4, 22, "#2360d8", 2))
    s.add(SH(C(224, 396, 19, v("#5b9bf0", "#1f55b5"))), P("M214 387L237 396L214 405L219 396Z", "#ffffff"))
    for y, tone, words, art in ((86, "purple", "Is it kind?", T(336, 103, "?", 50, True, TONES["purple"][2])),
                                (240, "blue", "Is it true?", L("M319 241L332 255L355 226", GREEN, 10)),
                                (394, "amber", "Do they mind?", pair(336, 394))):
        s.add(panel(292, y - 64, 328, 128, tone, 22), SH(C(336, y, 36, "#ffffff", TONES[tone][2], 3.5)), art, T(388, y + 10, words, 29, True, TONES[tone][3], "start"))
    return s


def section():
    s = Sheet("A garden office desk with a video call on a laptop, seed packets, a payment card, garden gloves and a sunflower", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(320, 26, 130, 94))
    s.add(SH(R(22, 64, 116, 10, v("#c08a55", "#8a5a30"), 3)), pot_plant(52, 64, .68), pot_plant(104, 64, .55))
    s.add(SH(R(0, 226, 480, 114, v("#e0ac72", "#b57f49"))), R(0, 226, 480, 6, "#ffffff", e=' opacity=".3"'))
    # laptop with a friendly call
    s.add(laptop_open(206, 272, 214, inside=""))
    sw, shh = 214 * .84, 214 * .55
    top = 272 - 214 * .15 - shh
    call = R(206 - sw / 2 + 6, top + 6, sw - 12, shh - 10, v("#a9dcff", "#e9f6ff")) + E(150, top + 112, 80, 30, v("#8fd477", "#4ea84f")) + E(266, top + 116, 80, 34, v("#7cc96b", "#3f9446")) + gardener(206, top + 56, .72)
    call += "".join(C(182 + i * 24, top + shh - 16, 9, c, "#ffffff", 2) for i, c in enumerate(("#2360d8", "#0f766e", "#c92a2a")))
    s.add(clip("", R(206 - sw / 2 + 6, top + 6, sw - 12, shh - 10, "#fff", 3), call))
    # sunflower in a jar
    s.add(sunflower_stem(400, 152, 34, 250), SH(R(378, 204, 44, 62, "#dbeefc", 10, "#5b7fa6", 2, ' fill-opacity=".65"')), R(382, 226, 36, 36, "#7cc3ff", 7, e=' opacity=".55"'),
          L("M400 208V258", "#2f7d3c", 5), R(381, 199, 38, 9, "#c3ccda", 3, "#64748b", 1.5), R(384, 212, 6, 46, "#ffffff", 3, e=' opacity=".6"'))
    # parcel of seed packets
    s.add(E(66, 314, 52, 8, "#1e2f55", e=' opacity=".18"'), seed_packet(44, 262, 1, -14, "#2360d8", "#f5a90b"), seed_packet(72, 258, 1, 3), seed_packet(96, 266, 1, 16, "#c92a2a", "#9b6cf0"))
    s.add(SH(P("M20 272H116L110 318H26Z", v("#d9a066", "#a96f3b"))), R(20, 268, 96, 9, v("#f4cf94", "#dca860"), 3), L("M68 277V318", "#fff1d6", 9, ' opacity=".7"'))
    # a payment card, face down
    s.add(G(220, 308, 1, SH(R(-44, -20, 88, 42, v("#5b9bf0", "#1f55b5"), 7)) + R(-44, -12, 88, 10, "#14305c") + R(-34, 5, 48, 9, "#ffffff", 2), -5))
    s.add(glove(336, 296, .78, 62), glove(400, 300, .78, 104))
    return s


LESSON = {"needed-or-optional.svg": form, "total-with-delivery.svg": receipt, "ways-to-pay.svg": ways_to_pay, "your-own-way-in.svg": own_way,
          "video-call-buttons.svg": video_call, "credit-under-a-picture.svg": credit, "think-before-you-post.svg": think_post}
