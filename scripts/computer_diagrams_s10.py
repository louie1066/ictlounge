"""Pictures of Section 10 of Computer Basics (print, scan and create): the lesson pictures and the section picture.
Drawn by make_computer_diagrams.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *
from computer_diagrams_s8 import IVAN, TESS, arm, grip, ivan, tess, torso

BODY = ("#f7f9fc", "#c6cfdd")
CMY = ("#14a3d6", "#d6337f", "#f2b01e", "#222c3d")


def sunflower(r=30):
    petals = "".join(G(0, 0, 1, E(0, -r * .7, r * .19, r * .36, v("#ffe05a", "#f5a90b")), i * 30) for i in range(12))
    return petals + C(0, 0, r * .42, rad("#a8692f", "#7a4a22", "#4d2b14")) + "".join(C(r * .2 * math.cos(i * 1.26), r * .2 * math.sin(i * 1.26), r * .055, "#d9a05a") for i in range(5))


def flower_page(x, y, w=80, hh=100):
    """A printed page with a sunflower; x, y is its middle."""
    return (SH(R(x - w / 2, y - hh / 2, w, hh, "#ffffff", 3, "#a9b6ca", 1.5)) + L(f"M{x} {y - hh * .1}V{y + hh * .22}", "#2f7d3c", w * .05)
            + E(x + w * .13, y + hh * .1, w * .13, hh * .045, "#4ea84f", e=f' transform="rotate(-28 {x + w * .13} {y + hh * .1})"') + G(x, y - hh * .18, 1, sunflower(w * .25))
            + lines(x - w * .34, y + hh * .31, (w * .68, w * .5), hh * .09, "#a9b6ca", 3))


def printers():
    s = Sheet("An inkjet printer spraying drops of ink beside a laser printer that uses toner powder", "grey", (640, 440))
    s.add(panel(10, 12, 302, 416, "blue", 22), panel(328, 12, 302, 416, "purple", 22))
    # inkjet: low and rounded, a sheet standing at the back
    s.add(SH(R(92, 44, 138, 76, "#ffffff", 4, "#a9b6ca", 1.5)), floor(161, 290, 142))
    s.add(SH(P("M50 112H272Q290 112 292 130L298 264Q298 282 280 282H42Q24 282 24 264L30 130Q32 112 50 112Z", v(*BODY), "#8c99ad", 2)))
    # the cut-away: print head with coloured inks, drops, paper
    s.add(R(46, 130, 230, 130, v("#2f3d55", "#1b2334"), 12), L("M56 154H266", "#8391a8", 6))
    s.add(SH(R(106, 138, 110, 50, v("#56647c", "#313d52"), 8)), "".join(R(114 + i * 25, 144, 19, 34, c, 4) + R(119 + i * 25, 188, 9, 8, "#c3ccda", 2) for i, c in enumerate(CMY[:3] + ("#0b0f18",))))
    for i, c in enumerate(CMY[:3] + ("#e8edf5",)):
        x = 123.5 + i * 25
        s.add(C(x, 204, 3.6, c), C(x - 1, 214, 3.2, c), C(x + 1, 224, 2.8, c))
    s.add(SH(R(62, 232, 198, 22, "#ffffff", 3)), "".join(E(118 + i * 25 + k * 8, 238 + (k % 2) * 6, 4, 2.6, c) for i, c in enumerate(CMY) for k in range(2)))
    s.add(C(66, 122, 4, "#3ecf63"), R(236, 119, 34, 6, "#8c99ad", 3))
    # laser: a taller box
    s.add(floor(479, 290, 140), SH(R(350, 68, 258, 214, v("#e9edf4", "#a9b4c6"), 10, "#64748b", 2)), P("M392 68L404 50H554L566 68Z", "#8c99ad"), R(350, 92, 258, 4, "#8c99ad"))
    s.add(R(524, 75, 46, 12, "#1b2536", 3), C(586, 81, 4, "#3ecf63"))
    s.add(R(366, 108, 226, 162, v("#2f3d55", "#1b2334"), 12))
    # toner cartridge full of fine black powder
    s.add(SH(P("M380 120H470Q478 120 478 128V184Q478 196 466 196H396Q380 196 380 180Z", v("#dfe6f0", "#aab6c9"), "#64748b", 2)), R(390, 130, 78, 56, "#f4f7fb", 6))
    s.add(P("M390 158Q408 148 424 156Q444 164 468 152V180Q468 186 462 186H396Q390 186 390 180Z", "#10151f"))
    s.add("".join(C(398 + (i * 37) % 68, 138 + (i * 11) % 16, 1.6, "#10151f") for i in range(16)))
    # the drum, the warm roller and the paper between
    s.add(C(440, 214, 17, v("#6fe0a8", "#1c8a63")), C(440, 214, 5, "#0f5c3f"))
    s.add(C(530, 206, 42, halo("#ff7a2e", .9)), SH(C(530, 208, 25, rad("#ffb08a", "#ef5b3a", "#a82a12"))), C(530, 208, 8, "#7a1f0c"))
    s.add(L("M514 172q-7 -9 0 -18t0 -18M532 170q-7 -9 0 -18t0 -18M550 172q-7 -9 0 -18t0 -18", "#ffb43c", 4))
    s.add(R(376, 234, 208, 10, "#ffffff", 3), L("M424 232H456", "#10151f", 4, ' stroke-dasharray="2 4"'), C(530, 260, 15, v(*METAL), "#64748b", 2))
    for x, a, b, tone in ((161, "Inkjet", "Liquid ink", "blue"), (479, "Laser", "Toner powder", "purple")):
        s.add(pill(x, 336, a, tone, 30, 180, 54), T(x, 396, b, 28, True, TONES[tone][3]))
    return s


def print_window():
    s = Sheet("A print window with printer, copies, pages and orientation choices beside a preview of the page", "blue", (640, 480))
    s.add(SH(R(8, 8, 624, 464, v(*DARK), 16)), R(18, 18, 604, 444, v("#7cc3ff", "#cfeaff"), 8))
    s.add(R(18, 432, 604, 30, "#1e2f55"), "".join(C(262 + dx, 443 + dy, 3.4, "#7cc3ff") for dx in (0, 9) for dy in (0, 9)), "".join(R(290 + i * 24, 440, 15, 15, c, 4) for i, c in enumerate(("#ffc23c", "#3ecf63", "#ffffff"))))
    s.add(SH(R(36, 30, 568, 390, "#ffffff", 12)), P("M36 66V42Q36 30 48 30H592Q604 30 604 42V66Z", v("#e8eef8", "#cfd9ea")))
    s.add(L("M512 48h16", INK, 2.6), R(546, 40, 15, 15, "none", 2, INK, 2.6), L("M578 40l15 15M593 40l-15 15", INK, 2.6))
    # the printer mark in the title bar
    s.add(G(66, 49, 1, R(-9, -12, 18, 9, "#ffffff", 1, "#475569", 2) + R(-15, -5, 30, 14, "#475569", 3) + R(-9, 3, 18, 10, "#ffffff", 1, "#475569", 2)))
    for i, name in enumerate(("Printer", "Copies", "Pages", "Orientation")):
        y = 80 + i * 70
        s.add(T(60, y + 18, name, 24, True, INK, "start"), R(60, y + 28, 220, 34, "#f6f8fb", 7, "#8c99ad", 2))
        if i == 0:
            s.add(R(72, y + 40, 26, 13, "#475569", 2), R(77, y + 35, 16, 7, "#ffffff", 1, "#475569", 1.5), lines(108, y + 45, (100,), 1, "#64748b", 6))
        elif i == 1:
            s.add(T(74, y + 54, "1", 24, False, INK, "start"))
        elif i == 2:
            s.add(lines(74, y + 45, (84,), 1, "#64748b", 6))
        else:
            s.add(R(74, y + 34, 16, 22, "#ffffff", 2, "#475569", 2), lines(102, y + 45, (80,), 1, "#64748b", 6))
        if i == 1:
            s.add(L(f"M256 {y + 42}l7 -7l7 7M256 {y + 49}l7 7l7 -7", "#475569", 3))
        else:
            s.add(L(f"M254 {y + 41}l9 9l9 -9", "#475569", 3))
    s.add(R(312, 76, 272, 292, "#e2e8f2", 8))
    s.add(SH(R(356, 88, 184, 234, "#ffffff", 3)), R(374, 104, 148, 24, v("#2fae5b", "#15803d"), 5), lines(392, 116, (112,), 1, "#ffffff", 6))
    s.add(G(448, 178, 1, sunflower(38)), lines(380, 236, (136, 120, 136, 96), 17, "#8c99ad", 6), R(404, 298, 88, 14, "#ffd76a", 4))
    s.add(T(448, 354, "Preview", 24, True, INK))
    s.add(pill(518, 394, "Print", "blue", 26, 130, 42))
    return s


def on_the_glass():
    s = Sheet("Tess putting a form face down on the scanner glass, against the corner mark", "teal", (640, 480))
    s.add(torso(522, 176, 1.3, 392) + tess(522, 176, 1.3))
    s.add(SH(R(8, 392, 624, 22, v("#e0ac72", "#a8713d"), 5)))
    # open lid standing up behind
    s.add(SH(P("M78 292L94 100Q95 88 108 88H390Q403 88 404 100L418 292Z", v("#e9edf4", "#b6c0d0"), "#64748b", 2)), P("M102 278L114 112H384L394 278Z", v("#ffffff", "#e3e9f2")))
    # scanner body and glass
    s.add(floor(244, 418, 226))
    s.add(SH(P("M74 288H422L470 384H26Z", v("#dfe6f0", "#aab6c9"), "#64748b", 2)), P("M88 296H410L450 374H48Z", v("#bfe6f4", "#7fc0da"), "#475569", 2))
    s.add(SH(P("M26 384H470V406Q470 416 458 416H38Q26 416 26 406Z", v("#8c99ad", "#5f6a7d"))), C(428, 401, 6, "#3ecf63"), R(376, 397, 34, 8, "#dfe6f0", 4))
    s.add(L("M106 302L96 366", "#ffffff", 8, ' opacity=".5"'))
    # the corner mark, glowing
    s.add(C(54, 372, 34, halo("#ffd21f", 1)), P("M40 380L76 380L52 350Z", v("#ffe27a", "#f5a90b"), "#8a5a06", 2.5))
    # the page, blank side up, one corner still lifted to show the print underneath
    s.add(SH(P("M112 314H322L338 340Q322 344 296 372H86Z", "#ffffff", "#8c99ad", 2)))
    s.add(SH(P("M338 340Q318 330 318 306L372 300Q380 326 338 340Z", v("#f4f6fa", "#dbe2ec"), "#8c99ad", 2)), L("M330 312L362 309M332 320L364 317M336 328L354 326", "#334155", 3.4))
    # her arm reaching to the lifted corner
    s.add(arm("M462 276L442 352L398 324", w=34), grip(384, 316, TESS, 1.25, -1))
    s.add(tag(300, 448, "Face down", 26, 170, "blue", True, 46), L("M262 425L222 362", "#2360d8", 4), C(220, 358, 6, "#2360d8", "#ffffff", 2))
    s.add(tag(98, 448, "Corner mark", 26, 176, "amber", True, 46), L("M56 425L53 384", "#b45309", 4), C(52, 378, 6, "#b45309", "#ffffff", 2))
    return s


def hold_phone():
    s = Sheet("Two hands holding a phone flat above a page on a table, with the whole page on its screen", "amber", (640, 480))
    s.add(R(0, 196, 640, 284, v("#d9a066", "#a96f3b")), "".join(L(f"M0 {y}Q200 {y - 8} 640 {y + 3}", "#8f5a2b", 2, ' opacity=".35"') for y in (236, 290, 352, 420)))
    s.add(window(30, 26, 124, 130))
    s.add(P("M154 40L330 260L170 330L40 170Z", "#fff6c8", e=' opacity=".45"'))
    # the sheet on the table
    s.add(P("M184 288H462L530 458H104Z", "#1e2f55", e=' opacity=".18"'), SH(P("M178 280H458L524 450H112Z", "#ffffff", "#a9b6ca", 2)))
    s.add(lines(196, 380, (250, 232, 254), 20, "#a9b6ca", 6), lines(190, 440, (180,), 1, "#a9b6ca", 6))
    # arms coming in from the person holding the phone
    s0, s1 = SKINS["d"]
    for dd, sleeve in (("M70 510Q92 390 168 298", "M62 530Q70 458 100 402"), ("M570 510Q548 390 472 298", "M578 530Q570 458 540 402")):
        s.add(SH(L(dd, s0, 40)), SH(L(sleeve, IVAN[3], 58)))
    # the phone, held flat
    s.add(SH(P("M226 92H414Q428 92 431 104L464 272Q466 288 450 288H190Q174 288 176 272L209 104Q212 92 226 92Z", v(*DARK))))
    s.add(P("M224 108H416L446 272H194Z", "#8a5a30"), C(320, 100, 3, "#8fa0bb"))
    s.add(P("M258 126H382L406 256H234Z", "#ffffff"), P("M258 126H382L406 256H234Z", "none", "#ffd21f", 7))
    s.add(G(320, 164, 1, sunflower(19)), lines(270, 198, (100,), 1, "#8c99ad", 5), lines(265, 216, (110,), 1, "#8c99ad", 5), lines(261, 234, (92,), 1, "#8c99ad", 5))
    # each hand: the palm beside the phone, finger tips under its near edge and the thumb lying on its side
    for side, x in ((1, 178), (-1, 462)):
        tips = "".join(R(8 + i * 17, 20 - i * 1.5, 15, 30, s0, 7.5, s1, 1.6) for i in range(3))
        palm = P("M-28 40Q-36 2 -14 -22Q0 -30 12 -18L18 8Q30 14 28 28Q14 46 -6 48Z", s0, s1, 1.6)
        thumb = G(4, -20, 1, R(-11, -40, 22, 56, s0, 11, s1, 1.6) + R(-6, -36, 12, 15, "#f4cdb8", 6, s1, 1), 16)
        s.add(f'<g transform="translate({x} 272) scale({side} 1)">{SH(tips + palm + thumb)}</g>')
    s.add(tag(94, 200, "Good light", 26, 164, "amber", True, 48))
    s.add(tag(538, 60, "Hold it flat", 26, 178, "blue", True, 48), L("M494 86L424 128", "#2360d8", 4), C(420, 130, 6, "#2360d8", "#ffffff", 2))
    s.add(tag(546, 188, "Whole page", 26, 170, "green", True, 48), L("M461 196L398 210", "#15803d", 4), C(394, 211, 6, "#15803d", "#ffffff", 2))
    return s


def letter():
    s = Sheet("A letter with its parts labelled: address, date, greeting, message, closing and name", "blue", (640, 520))
    s.add(SH(R(250, 16, 366, 488, v("#ffffff", "#fbfaf5"), 8)))
    grey = "#8c99ad"
    s.add(lines(466, 52, (116, 100, 108), 20, grey, 7))
    s.add(lines(492, 134, (90,), 1, grey, 7))
    s.add(T(286, 204, "Dear Sam,", 28, False, INK, "start"))
    s.add(lines(286, 240, (290, 268, 296, 250, 280, 170), 24, grey, 7))
    s.add(T(286, 420, "Kind regards", 28, False, INK, "start"))
    s.add(L("M288 468q10 -22 18 -6t18 -4q10 -14 16 4t22 -8", "#2360d8", 4), lines(286, 485, (90,), 1, grey, 7))
    for name, y, to, tone in (("Your address", 72, 452, "blue"), ("Date", 134, 478, "purple"), ("Greeting", 195, 274, "green"), ("Message", 300, 274, "amber"),
                              ("Closing", 412, 274, "teal"), ("Your name", 478, 274, "pink")):
        col = TONES[tone][2]
        s.add(L(f"M196 {y}H{to}", col, 4), C(to, y, 6, col, "#ffffff", 2), tag(108, y, name, 26, 188, tone, True, 46))
    return s


def printer(x, y, s=1):
    """A home printer seen from the front, standing on y: paper in the back, a page coming out."""
    art = (floor(0, 2, 112) + SH(R(-62, -176, 124, 80, "#ffffff", 3, "#a9b6ca", 1.5)) + SH(R(-98, -116, 196, 116, v("#eef2f8", "#aab6c9"), 18, "#64748b", 2))
           + R(-80, -122, 160, 14, "#56647c", 6) + R(-72, -66, 144, 20, "#1b2334", 8) + R(32, -100, 46, 22, "#1b2334", 4) + R(37, -95, 24, 12, "#8fd0ff", 2) + C(71, -89, 3.6, "#3ecf63")
           + SH(P("M-58 -56H58L68 10H-68Z", "#ffffff", "#a9b6ca", 1.5)) + lines(-42, -34, (84, 70, 84), 13, "#a9b6ca", 4))
    return G(x, y, s, art)


def cartridge(x, y, col):
    return G(x, y, 1, SH(R(-17, -28, 34, 52, v("#56647c", "#232c3d"), 6)) + R(-12, -18, 24, 30, col, 3) + R(-10, 24, 20, 8, "#d9a32e", 2) + R(-12, -36, 24, 10, "#8391a8", 3))


def first_checks():
    s = Sheet("A printer with four things to check: power, paper, ink and cable", "grey", (640, 500))
    s.add(printer(320, 330, .98))
    spots = ((106, 106, "blue"), (534, 106, "green"), (106, 362, "purple"), (534, 362, "amber"))
    for x, y, tone in spots:
        s.add(SH(C(x, y, 88, v("#ffffff", TONES[tone][1]), TONES[tone][2], 5)))
    # power: a UK plug seen from the front of its pins, and a lit light
    brass = v("#ffe7a0", "#c99a2c")
    s.add(G(90, 108, 1, L("M0 30Q0 60 40 56", "#2a364b", 10) + SH(P("M-18 -42H18L40 -16V26Q40 36 30 36H-30Q-40 36 -40 26V-16Z", v("#ffffff", "#d5dde9"), "#8c99ad", 2.5))
                        + "".join(R(a, b, w, hh, brass, 2, "#8a6a1c", 1.5) for a, b, w, hh in ((-5, -34, 10, 24), (-30, 2, 20, 11), (10, 2, 20, 11)))))
    s.add(C(152, 74, 26, halo("#4cff85", 1)), C(152, 74, 11, "#3ecf63", "#15803d", 3), L("M152 52v-9M172 62l8 -6M132 62l-8 -6", "#15803d", 4))
    # paper: a neat stack in the tray
    s.add("".join(R(482 + i * 1.2, 112 - i * 7, 104, 8, "#ffffff", 2, "#8c99ad", 1.5) for i in range(7)), P("M487 70L507 46H604L589 70Z", "#ffffff", "#8c99ad", 2))
    s.add(SH(P("M462 104H482V122H592V104H608V140H462Z", v("#56647c", "#2a364b"))))
    # ink
    s.add(cartridge(64, 362, CMY[0]), cartridge(106, 362, CMY[1]), cartridge(148, 362, CMY[2]))
    # cable: a USB plug and a Wi-Fi fan
    s.add(L("M468 408Q446 372 492 368", "#2a364b", 10), SH(R(488, 352, 42, 32, v(*DARK), 7)), SH(R(530, 356, 30, 24, v(*METAL), 3, "#64748b", 2)), R(539, 361, 8, 5, "#475569"), R(539, 370, 8, 5, "#475569"))
    s.add(C(560, 340, 6, "#2360d8"), "".join(L(f"M{560 - r * .72:.0f} {340 - r * .72:.0f}Q560 {340 - r * 1.45:.0f} {560 + r * .72:.0f} {340 - r * .72:.0f}", "#2360d8", 6) for r in (16, 30, 44)))
    for (x, y, tone), name in zip(spots, ("Power", "Paper", "Ink", "Cable")):
        s.add(pill(x, y + 100, name, tone, 27, 140, 48))
    return s


def speaker(x, y):
    return G(x, y, 1, SH(P("M-30 -16H-14L12 -40V40L-14 16H-30Z", v("#8b5cf6", "#4a1fa3"), "#ffffff", 4)) + L("M24 -18Q36 0 24 18M36 -32Q58 0 36 32", "#6d35d9", 7))


def bigger():
    s = Sheet("Ivan at a PC with large words, a magnifying glass over one line and a sound symbol", "green", (640, 440))
    s.add(torso(100, 196, 1.3, 384, IVAN) + ivan(100, 196, 1.3))
    s.add(SH(P("M322 300H362L370 366H314Z", v(*METAL))), SH(R(290, 362, 104, 14, v(*METAL), 7)))
    s.add(SH(R(174, 40, 368, 266, v(*DARK), 16)), R(188, 54, 340, 238, "#ffffff", 7))
    s.add(T(352, 122, "Seed list", 60, True, INK))
    s.add(lines(228, 164, (200,), 1, "#8c99ad", 12), lines(228, 206, (230,), 1, "#8c99ad", 12), lines(228, 248, (180,), 1, "#8c99ad", 12))
    glass = R(330, 146, 130, 130, "#ffffff") + "".join(R(a, 194, w, 26, INK, 8) for a, w in ((324, 30), (362, 58), (428, 40))) + lines(322, 160, (60,), 1, "#c3cede", 10)
    s.add(L("M440 254L500 318", "#5f3a1c", 28), L("M446 260L496 313", "#c98a4a", 14))
    s.add(clip("", C(394, 208, 62, "#fff"), glass), C(394, 208, 62, "none", "#334155", 11), L("M352 196A44 44 0 0 1 384 165", "#9fd0ff", 8))
    s.add(speaker(580, 130))
    s.add(SH(R(8, 376, 624, 20, v("#e0ac72", "#a8713d"), 5)), R(30, 396, 20, 44, h("#b47c46", "#80522a")), R(590, 396, 20, 44, h("#b47c46", "#80522a")))
    s.add(keyboard(306, 384, 150, 30), mouse_dev(420, 368, .8), pot_plant(580, 378, 1.1))
    return s


def section():
    s = Sheet("A shed office desk with a printer printing a sunflower, an open scanner, a laptop with a letter and a seed tray on a shelf", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(28, 26, 110, 90))
    # seed tray on a shelf
    s.add(SH(R(280, 92, 170, 11, v("#c08a55", "#8a5a30"), 3)), L("M294 103v16l16 -16M436 103v16l-16 -16", "#8a5a30", 5))
    s.add("".join(L(f"M{312 + i * 27} 72V62M{312 + i * 27} 68q-9 -1 -10 -10q9 0 10 10q1 -12 11 -12q-1 11 -11 12", "#2f9348", 3.4) for i in range(5)))
    s.add(SH(P("M294 70H434L424 92H304Z", v("#56647c", "#2a364b"))), R(294, 68, 140, 7, "#7a4a22", 3))
    s.add(SH(R(0, 240, 480, 100, v("#e0ac72", "#b57f49"))), R(0, 240, 480, 6, "#ffffff", e=' opacity=".3"'))
    # laptop with a letter
    letter_ = (R(183, 155, 102, 65, "#e3edfb", 2) + R(203, 158, 62, 62, "#ffffff", 2) + lines(236, 165, (22, 22), 5, "#8c99ad", 2.2)
               + lines(209, 177, (22,), 1, "#475569", 2.6) + lines(209, 186, (50, 46, 50, 34), 6, "#8c99ad", 2.2) + lines(209, 213, (28,), 1, "#475569", 2.6))
    s.add(laptop_open(234, 244, 136, inside=letter_))
    # printer
    s.add(printer(82, 292, .66), G(82, 292, .66, flower_page(0, -4, 92, 96)))
    # scanner with its lid open
    s.add(floor(384, 306, 78), SH(P("M326 244L336 168H434L444 244Z", v("#e9edf4", "#b6c0d0"), "#64748b", 2)), P("M340 236L347 178H423L430 236Z", "#ffffff"))
    s.add(SH(P("M324 242H446L464 286H306Z", v("#dfe6f0", "#aab6c9"), "#64748b", 2)), P("M334 248H436L448 278H322Z", v("#bfe6f4", "#7fc0da"), "#475569", 1.5), SH(R(306, 286, 158, 18, v("#8c99ad", "#5f6a7d"), 6)), C(444, 295, 4, "#3ecf63"))
    s.add(pot_plant(246, 318, .75), mouse_dev(184, 304, .9))
    return s


LESSON = {"inkjet-and-laser.svg": printers, "print-window-parts.svg": print_window, "page-on-the-glass.svg": on_the_glass, "phone-scanning-a-page.svg": hold_phone,
          "parts-of-a-letter.svg": letter, "printer-first-checks.svg": first_checks, "bigger-and-clearer.svg": bigger}
