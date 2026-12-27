"""Pictures of Section 8 of Computer Basics (stay safe): the lesson pictures and the section picture.
Drawn by make_computer_diagrams.py; all our own artwork, no brand names or logos.
tess(), ivan(), arm(), open_hand() and grip() are used by Sections 9 and 10 too."""
from computer_art_lib import *

# the two people of the course: skin, hair, style and top
TESS = ("a", "red", "long", "#2a7de1")
IVAN = ("d", "grey", "short", "#2f8f55")


def tess(x, y, s=1, mood="smile"):
    """Tess's head and shoulders, head on x, y; the shoulders end 100 * s below."""
    return G(x, y, s, bust(*TESS, mood))


def ivan(x, y, s=1, mood="smile"):
    return G(x, y, s, bust(*IVAN, mood))


def torso(x, y, s, foot, who=TESS):
    """The rest of the body under tess() or ivan() (head on x, y), down to foot."""
    top, dark = y + 97 * s, "#%02x%02x%02x" % tuple(int(int(who[3][i:i + 2], 16) * .84) for i in (1, 3, 5))
    return P(f"M{x - 66 * s:.1f} {top:.1f}H{x + 66 * s:.1f}L{x + 54 * s:.1f} {foot}H{x - 54 * s:.1f}Z", dark)


def arm(dd, who=TESS, w=25):
    """A sleeved arm along the path dd."""
    return SH(L(dd, who[3], w)) + L(dd, "#ffffff", w * .3, ' opacity=".12"')


def open_hand(x, y, who=TESS, s=1, rot=0):
    """A flat hand held up, palm towards us, thumb to the right; x, y is the wrist."""
    s0, s1 = SKINS[who[0]]
    fingers = "".join(R(a, t, 11, -t - 14, s0, 5.5, s1, 1.6) for a, t in ((-23, -55), (-11, -63), (1, -61), (13, -51)))
    thumb = G(17, -10, 1, R(-6, -27, 12, 33, s0, 6, s1, 1.6), 44)
    palm = P("M-23 -28H24V-10Q22 8 8 9H-9Q-23 8 -23 -10Z", s0)
    return G(x, y, s, SH(thumb + fingers + palm) + L("M-23 -27V-10Q-22 8 -9 9H8Q21 8 24 -10", s1, 1.6) + L("M-12 -18Q0 -10 13 -19", s1, 1.8), rot)


def grip(x, y, who=TESS, s=1, side=1):
    """The fingers and thumb of a hand holding the edge of something; side 1 for a left edge, -1 for a right one."""
    s0, s1 = SKINS[who[0]]
    art = "".join(R(-13, -18 + i * 10.5, 25, 10, s0, 5, s1, 1.4) for i in range(4))
    return f'<g transform="translate({x} {y}) scale({s * side} {s})">{SH(art)}</g>'


def bug(x, y, s=1, rot=0, col=("#9be15d", "#3f8f1f")):
    legs = L("M-13 -6L-22 -12M-14 3H-24M-13 11L-21 18M13 -6L22 -12M14 3H24M13 11L21 18M-4 -18Q-8 -26 -13 -27M4 -18Q8 -26 13 -27", "#1f3d12", 2.8)
    return G(x, y, s, SH(legs + E(0, 3, 14, 17, v(*col), "#1f3d12", 2) + C(0, -14, 8, "#1f3d12")) + L("M0 -5V19", "#1f3d12", 2) + C(-3, -16, 1.8, "#ffffff") + C(3, -16, 1.8, "#ffffff"), rot)


def page(x, y, w=30, hh=38):
    a, b, top = x - w / 2, x + w / 2, y - hh / 2
    return (P(f"M{a} {top}H{b - 9}L{b} {top + 9}V{top + hh}H{a}Z", "#ffffff", "#5b6b86", 1.6) + P(f"M{b - 9} {top}V{top + 9}H{b}Z", "#c3cede")
            + lines(a + 6, top + 16, (w - 12, w - 15, w - 12), 7, "#9fb0c8", 2.6))


def harm():
    s = Sheet("Three kinds of harm: a virus copying itself, spyware watching and ransomware locking files", "grey", (640, 310))
    for x, tone, name in ((10, "green", "Virus"), (222, "purple", "Spyware"), (434, "red", "Ransomware")):
        s.add(panel(x, 12, 196, 286, tone, 20), pill(x + 98, 265, name, tone, 25, 176, 46))
    screen_ = lambda x: R(x - 68, 82, 136, 94, v("#f4f9ff", "#d9e8ff"), 4)
    # virus: bugs spreading from file to file
    s.add(monitor(108, 222, 152, 110, inside=""), screen_(108))
    s.add(page(68, 116), page(108, 144), page(148, 116))
    s.add(L("M74 138Q82 154 96 152M120 140Q138 140 142 130", "#2f8f1f", 3, ' stroke-dasharray="3 6"'))
    s.add(bug(72, 122, .72, -25), bug(112, 148, .72, 20), bug(150, 118, .72, -15), bug(160, 56, .95, 35), L("M150 104Q136 82 150 70", "#2f8f1f", 3, ' stroke-dasharray="3 7"'))
    # spyware: a big eye looking over the back of the screen
    s.add(E(320, 84, 68, 48, v("#4a3b70", "#2a2046")))
    s.add(SH(P("M262 62Q320 14 378 62Q320 106 262 62Z", "#ffffff", "#2a2046", 4)), C(320, 66, 19, rad("#c4a8ff", "#7a4be0", "#3d1f8f")), C(320, 71, 9, "#16213a"), C(313, 60, 5, "#ffffff"),
          L("M262 40Q318 2 378 40", "#2a2046", 8))
    s.add(monitor(320, 222, 152, 110, inside=""), screen_(320), lines(268, 104, (64, 100, 82, 96, 56), 14, "#9fb0c8", 5))
    # ransomware: files locked, and a note asking for money
    s.add(monitor(532, 222, 152, 110, inside=""), screen_(532))
    s.add(G(508, 122, 1.35, folder()), SH(G(522, 146, .85, lock())))
    s.add(G(585, 160, 1, SH(R(-27, -34, 54, 68, v("#fff7c9", "#ffe58a"), 4, "#a9782c", 2)) + lines(-17, -22, (34, 28, 32), 9, "#8a6a1c", 3)
            + C(0, 16, 14, v("#ffd76a", "#dd8d10"), "#8a5a06", 2) + C(0, 16, 8, "none", "#fff1b8", 2.5), 8))
    return s


def ways_in():
    s = Sheet("Harm can reach a PC through an attachment, a link, a download or old software", "grey", (640, 480))
    for x, y, tone in ((10, 10, "blue"), (434, 10, "purple"), (10, 250, "amber"), (434, 250, "red")):
        s.add(panel(x, y, 196, 220, tone, 20))
    # the PC on its desk
    s.add(desk_front(222, 288, 196, 16, 110), monitor(297, 276, 134, 90), tower(388, 288, 34, 92, 12), keyboard(292, 288, 112, 14))
    s.add(E(320, 404, 100, 8, "#1e2f55", e=' opacity=".1"'))
    # attachment: envelope and paper clip
    s.add(G(108, 90, 1.5, envelope("blue")))
    clip_ = "M-6 14V-18A9 9 0 0 1 12 -18V20A13 13 0 0 1 -14 20V-12"
    s.add(G(152, 74, 1.35, SH(L(clip_, "#475569", 7)) + L(clip_, "#dbe4f2", 3), 18))
    s.add(pill(108, 196, "Attachment", "blue", 25, 176, 46))
    # link with a pointer
    ring_ = lambda x, y: R(x - 38, y - 19, 76, 38, "none", 19, "#5b3aa8", 13) + R(x - 38, y - 19, 76, 38, "none", 19, "#c9b4ff", 6)
    s.add(G(522, 92, 1, ring_(-24, 8) + ring_(24, -8), -20))
    s.add(G(540, 100, 1.3, SH(P("M0 0V38L9 30L15 45L23 42L17 27H29Z", "#ffffff", INK, 2.8))))
    s.add(pill(532, 196, "Link", "purple", 25, 120, 46))
    # download: a parcel with a down arrow
    s.add(SH(P("M56 322L108 304L162 322L110 342Z", v("#f4cf94", "#dca860")) + P("M56 322L110 342V402L56 380Z", v("#d9a066", "#b27838")) + P("M110 342L162 322V380L110 402Z", v("#c4874f", "#96602e"))))
    s.add(P("M80 313L134 332V352L124 348V336L71 316Z", "#fff1d6", e=' opacity=".8"'))
    s.add(SH(P("M96 258H122V282H136L109 312L82 282H96Z", v("#ffb43c", "#c76a06"), "#ffffff", 3)))
    s.add(pill(108, 436, "Download", "amber", 25, 156, 46))
    # old software: a yellowed calendar with a cobweb
    s.add(SH(R(476, 286, 108, 106, v("#f6ecd0", "#dcc995"), 8, "#8a6a3c", 2)), P("M476 310V294Q476 286 484 286H576Q584 286 584 294V310Z", v("#b98a5a", "#8a5a30")))
    s.add(L("M500 276V296M560 276V296", "#475569", 7))
    s.add("".join(R(488 + i * 23, 320 + k * 22, 16, 15, "#fffaf0", 3, "#b39a68", 1.2) for i in range(4) for k in range(3)))
    s.add(P("M571 376l13 16v-22Z", "#cbb477"))
    web = "M586 284L528 284M586 284L546 318M586 284L568 334M586 284L594 340M548 284Q560 296 558 308Q574 312 573 322Q584 320 592 326M566 284Q572 290 571 297Q579 298 579 304Q585 302 589 306"
    s.add(L(web, "#ffffff", 4.5), L(web, "#64748b", 1.8))
    s.add(L("M546 318V342", "#475569", 1.5), C(546, 346, 6, "#334155"), L("M541 342l-6 -4M541 348l-6 4M551 342l6 -4M551 348l6 4", "#334155", 1.8))
    s.add(pill(532, 436, "Old software", "red", 24, 180, 46))
    # all heading for the PC
    s.add(arrow(206, 160, 236, 184, "blue", 9), arrow(434, 160, 404, 184, "purple", 9))
    s.add(arrow(204, 362, 250, 350, "amber", 9), arrow(436, 362, 390, 350, "red", 9))
    return s


def kettle(x, y):
    body = SH(P("M-44 0Q-52 -56 -26 -74H26Q52 -56 44 0Z", v("#ff8a7a", "#b92727")))
    return G(x, y, 1, E(0, 2, 56, 7, "#1e2f55", e=' opacity=".18"') + L("M-28 -72C-30 -120 30 -120 28 -72", "#2a364b", 10) + P("M36 -40L64 -68L72 -60L44 -20Z", v("#e8584a", "#a81f1f"))
             + body + R(-24, -82, 48, 12, v(*METAL), 6) + C(0, -87, 7, "#2a364b") + R(-30, -58, 10, 42, "#ffffff", 5, e=' opacity=".3"'))


def violin(x, y):
    """Standing upright on y."""
    body = "M0 -108C24 -108 34 -94 29 -80Q14 -70 16 -60Q18 -50 30 -46C46 -30 40 0 0 0C-40 0 -46 -30 -30 -46Q-18 -50 -16 -60Q-14 -70 -29 -80C-34 -94 -24 -108 0 -108Z"
    scroll = C(0, -181, 9, v("#c4762f", "#7a3f10")) + C(0, -181, 3, "#5a2e0c")
    return G(x, y, 1, E(0, 2, 40, 6, "#1e2f55", e=' opacity=".18"') + R(-6, -174, 12, 80, "#2a1a10", 3) + scroll + L("M-14 -168H14M-14 -156H14", "#2a1a10", 5)
             + SH(P(body, d("#e89a4a", "#b4611f", "#7a3a0c"), "#5a2e0c", 2.5)) + R(-6, -118, 12, 66, "#1d120a", 3) + L("M-2.5 -172V-28M2.5 -172V-28", "#f3ead2", 1.2)
             + R(-13, -40, 26, 6, "#f4d6a4", 2) + P("M-6 -30H6L3 -8H-3Z", "#1d120a") + L("M-19 -52Q-26 -42 -19 -30M19 -52Q26 -42 19 -30", "#3a1d06", 3))


def pebble(x, y):
    return G(x, y, 1, E(2, 2, 52, 7, "#1e2f55", e=' opacity=".2"') + SH(P("M-48 -14C-52 -42 -18 -56 14 -52C44 -48 56 -26 44 -10C30 6 -44 8 -48 -14Z", rad("#d6dbe4", "#9aa4b5", "#5f6a7d")))
             + "".join(C(a, b, r, "#5f6a7d", e=' opacity=".55"') for a, b, r in ((-20, -22, 3), (6, -14, 2), (22, -32, 3.5), (-2, -38, 2))) + E(-18, -38, 14, 6, "#ffffff", e=' opacity=".5" transform="rotate(-18 -18 -38)"'))


def orange(x, y):
    return G(x, y, 1, E(2, 2, 40, 7, "#1e2f55", e=' opacity=".2"') + SH(C(0, -40, 41, rad("#ffd27a", "#f5921e", "#c96406")))
             + "".join(C(a, b, 1.5, "#c96406", e=' opacity=".6"') for a, b in ((-18, -30), (4, -20), (20, -44), (-8, -12), (14, -28), (-24, -48), (26, -24)))
             + L("M0 -80V-90", "#6b4020", 5) + P("M2 -85Q18 -104 40 -92Q26 -74 2 -85Z", v("#7bd36f", "#2f9348")) + E(-15, -56, 9, 6, "#ffffff", e=' opacity=".45"'))


def password():
    s = Sheet("Four unrelated things above a long hidden password: it should be long and random", "amber", (640, 440))
    s.add("".join(R(x, 244, 18, 26, h("#b47c46", "#80522a"), 2) for x in (44, 578)))
    s.add(R(24, 222, 592, 20, v("#e0ac72", "#a8713d"), 5), R(32, 242, 576, 8, "#80522a", 2))
    s.add(kettle(96, 224), violin(258, 224), pebble(398, 224), orange(540, 224))
    s.add(card(40, 272, 560, 80, 40), R(40, 272, 560, 80, "none", 40, "#2360d8", 4))
    s.add("".join(C(82 + i * 27, 312, 8.5, INK) for i in range(16)), R(510, 288, 3, 48, "#2360d8", 1.5), G(554, 312, .9, lock()))
    s.add(pill(190, 397, "Long", "blue", 30, 170, 58), pill(450, 397, "Random", "green", 30, 190, 58))
    return s


def two_locks():
    s = Sheet("A shed door with two locks, one for a password and one for a code on Tess's phone", "green", (640, 500))
    s.add(R(0, 452, 640, 48, v("#8fd477", "#4ea84f")))
    # frame and door
    s.add(SH(R(28, 32, 308, 424, v("#a8713d", "#7a4a22"), 6)), planks(44, 48, 276, 408, 46, ("#d9a066", "#b98048")))
    s.add("".join(SH(R(44, y, 126, 18, v("#5b6b86", "#2a364b"), 4)) + C(56, y + 9, 4, "#c3ccda") + C(150, y + 9, 4, "#c3ccda") for y in (80, 420)))
    for y in (162, 332):   # hasp over the frame, and a padlock
        s.add(SH(R(266, y - 22, 66, 24, v(*METAL), 5, "#64748b", 2)), C(280, y - 10, 4, "#64748b"), G(312, y + 16, 1.25, lock()))
    # password card pinned beside the first lock
    s.add(SH(R(70, 126, 164, 82, "#ffffff", 8, "#8c99ad", 2)), C(152, 133, 7, "#c92a2a"), "".join(C(97 + i * 22, 172, 7.5, INK) for i in range(6)), L("M246 166H272", "#475569", 3, ' stroke-dasharray="3 6"'))
    s.add(tag(152, 250, "Password", 27, 164, "blue", True, 52))
    s.add(tag(394, 420, "Code", 27, 104, "green", True, 52), L("M336 348H348", "#15803d", 4, ' stroke-dasharray="2 7"'))
    # Tess, holding the phone towards the second lock
    s.add(floor(498, 468, 92))
    s.add(SH(P("M452 318H544L540 462H508L499 364L488 462H456Z", v("#47608c", "#2c3f63"))))
    s.add(SH(P("M452 456H490V468Q490 472 484 472H444Q436 472 438 466Q440 458 452 456Z", "#2a364b")), SH(P("M506 456H542L550 462Q556 472 546 472H510Q506 472 506 468Z", "#2a364b")))
    s.add(tess(498, 188, 1.12), torso(498, 188, 1.12, 328))
    s.add(arm("M558 262Q580 306 564 348", w=28), C(562, 362, 14, SKINS["a"][0]))
    s.add(arm("M440 262Q430 318 398 328", w=28))
    s.add(SH(R(350, 268, 56, 108, v(*DARK), 11)), R(355, 278, 46, 88, "#ffffff", 5), R(368, 271, 20, 4, "#0d121d", 2))
    s.add("".join(C(362 + i * 11, 322, 4.5, INK) for i in range(3)) + L("M361 340H395", "#9fb0c8", 4), grip(400, 334, TESS, 1, -1))
    return s


def link_icon(x, y, s=1):
    ring_ = lambda a: R(a - 17, -9, 34, 18, "none", 9, "#2360d8", 6)
    return G(x, y, s, ring_(-11) + ring_(11), -30)


def stranger(x, y, r=26):
    return (C(x, y, r, v("#c3cede", "#8c99ad")) + clip("", C(x, y, r, "#fff"), E(x, y + r * 1.02, r * .82, r * .62, "#475569")) + C(x, y - r * .16, r * .4, "#475569") + C(x, y, r, "none", "#475569", 3)
            + C(x + r * .78, y - r * .72, 13, "#6d35d9", "#ffffff", 2.5) + T(x + r * .78, y - r * .72 + 8, "?", 22, True, "#ffffff"))


def pause():
    s = Sheet("Tess holds up a hand: stop, think and check a message before doing anything", "amber", (640, 480))
    s.add(window(24, 108, 124, 136))
    for x, name, tone in ((112, "Stop", "red"), (320, "Think", "purple"), (528, "Check", "green")):
        s.add(pill(x, 50, name, tone, 32, 170, 60))
    s.add(tess(226, 236, 1.35, "calm"))
    # the hand held up
    s.add(arm("M294 338Q352 372 344 296", w=32), open_hand(344, 298, TESS, 1.3, 4))
    s.add(SH(R(20, 394, 600, 24, v("#e0ac72", "#a8713d"), 5)), R(44, 418, 20, 62, h("#b47c46", "#80522a")), R(576, 418, 20, 62, h("#b47c46", "#80522a")))
    s.add(arm("M158 344Q124 390 178 388", w=32), E(192, 388, 20, 11, SKINS["a"][0], SKINS["a"][1], 1.6))
    # the phone standing on the table
    s.add(E(504, 396, 104, 8, "#1e2f55", e=' opacity=".18"'), SH(R(414, 96, 180, 298, v(*DARK), 24)), R(424, 112, 160, 266, "#ffffff", 12), R(478, 101, 52, 6, "#0d121d", 3))
    s.add(stranger(468, 148, 25), lines(508, 142, (54, 38), 14, "#9fb0c8", 6))
    s.add(R(436, 188, 136, 176, "#edf3fd", 14))
    s.add(G(504, 232, 1, C(0, 0, 40, halo("#ff5a5a", .7)) + clock(27, 11, 55) + L("M-30 -20Q-36 -34 -22 -36M30 -20Q36 -34 22 -36M-18 24L-24 32M18 24L24 32", "#c92a2a", 6)))
    s.add(lines(456, 284, (96, 80), 15, "#9fb0c8", 6))
    s.add(R(448, 316, 112, 34, "#dbe8ff", 8), link_icon(474, 333, .75), L("M498 334H546", "#2360d8", 5))
    return s


def handset_shape(col):
    return P("M-22 -6Q0 -22 22 -6L25 3Q22 9 14 6L11 -3Q0 -7 -11 -3L-14 6Q-22 9 -25 3Z", col)


def hang_up():
    s = Sheet("Ivan hangs up a call, and a warning window is closed on a laptop", "grey", (640, 420))
    s.add(panel(10, 12, 300, 396, "blue", 22), panel(330, 12, 300, 396, "amber", 22))
    s.add(clip("", R(10, 12, 300, 396, "#fff", 22), torso(108, 150, 1.25, 318, IVAN) + ivan(108, 150, 1.25, "calm") + arm("M180 240Q236 312 236 270", IVAN, 30)))
    s.add(SH(R(184, 86, 104, 194, v(*DARK), 18)), R(191, 98, 90, 170, v("#eef5ff", "#cfe1ff"), 8), R(218, 90, 36, 4, "#0d121d", 2))
    s.add(stranger(236, 136, 22), lines(212, 176, (48,), 1, "#9fb0c8", 6))
    s.add(SH(C(236, 228, 30, v("#ef5b5b", "#b91c1c"), "#ffffff", 3)), G(236, 230, 1, handset_shape("#ffffff")))
    s.add(grip(188, 250, IVAN, 1.2, 1), pill(160, 365, "Hang up", "red", 30, 200, 56))
    art = []
    # the laptop with a loud warning window
    art.append(laptop_open(480, 296, 300))
    art.append(SH(R(380, 108, 196, 128, "#ffffff", 8, "#c92a2a", 4)) + P("M382 134V116Q382 110 388 110H568Q574 110 574 116V134Z", "#c92a2a"))
    art.append(R(550, 112, 22, 20, "#ffffff", 4) + L("M555 116l12 12M567 116l-12 12", "#8f1919", 3.5))
    art.append(SH(P("M430 148L466 208H394Z", v("#ffd34d", "#f0a412"), "#8a5a06", 3)) + L("M430 168V188", "#3a2606", 7) + C(430, 199, 4, "#3a2606") + lines(480, 158, (78, 62, 72), 18, "#e08a8a", 7))
    art.append(L("M504 52Q504 76 494 82M560 52V76M612 100L594 108", "#c92a2a", 5))
    art.append(G(561, 123, 1.35, SH(P("M0 0V38L9 30L15 45L23 42L17 27H29Z", "#ffffff", INK, 2.6))))
    s.add(G(48, 30, .9, "".join(art)))
    s.add(pill(480, 365, "Close it", "blue", 30, 200, 56))
    return s


def keep_private():
    s = Sheet("A locked box holding a key, a bank card, an identity card, a house and a ticket: keep these private", "teal", (640, 440))
    s.add(floor(320, 372, 300))
    s.add(SH(R(26, 92, 588, 276, v("#b57a42", "#7a4a22"), 16)), R(48, 120, 544, 220, v("#4d2b44", "#6b3d5c"), 8), R(48, 120, 544, 14, "#1d0f1a", 6, e=' opacity=".4"'))
    s.add(SH(R(14, 62, 612, 56, v("#d9a066", "#a96f3b"), 14)), L("M30 104H610", "#7a4a22", 3))
    for x in (26, 592):
        s.add(R(x, 344, 22, 24, v("#ffd76a", "#c8901f"), 4))
    # key
    s.add(G(106, 232, 1.05, key(), 90))
    # bank card, no numbers
    s.add(G(208, 230, 1, SH(R(-52, -34, 104, 68, v("#5b9bf0", "#1f55b5"), 9)) + R(-52, -22, 104, 14, "#14305c") + R(-40, 4, 22, 17, v("#ffe27a", "#dd9d10"), 4) + lines(-8, 18, (44,), 1, "#cfe1ff", 6), -5))
    # identity card with a plain face
    s.add(G(332, 230, 1, SH(R(-54, -36, 108, 72, "#ffffff", 9, "#64748b", 2)) + P("M-52 -18V-28Q-52 -34 -45 -34H45Q52 -34 52 -28V-18Z", "#15803d")
            + R(-44, -10, 34, 38, "#dbe2ec", 4) + C(-27, 4, 8.5, "#8c99ad") + P("M-41 28Q-27 8 -13 28Z", "#8c99ad") + lines(-1, -2, (42, 34, 40), 12, "#9fb0c8", 5), 4))
    s.add(G(450, 236, 1.2, house()))
    # travel ticket
    s.add(G(540, 228, 1, SH(P("M-32 -58H32V-12A10 10 0 0 0 32 8V58H-32V8A10 10 0 0 0 -32 -12Z", v("#ffe9a8", "#ffc94a"), "#a9782c", 2)) + L("M-22 -2H22", "#a9782c", 2.5, ' stroke-dasharray="4 5"')
            + P("M-18 -30Q-18 -44 -6 -44H12Q20 -42 20 -30V-22H-18Z", "#8a5a06") + R(-13, -39, 10, 8, "#ffe9a8", 2) + R(2, -39, 10, 8, "#ffe9a8", 2) + C(-9, -21, 4.5, "#3a2606") + C(11, -21, 4.5, "#3a2606")
            + lines(-20, 24, (40, 30, 40), 11, "#8a5a06", 4), 6))
    s.add(SH(R(296, 100, 48, 34, v(*METAL), 6, "#64748b", 2)), G(320, 147, 1.15, lock()))
    s.add(pill(320, 408, "Keep private", "red", 30, 280, 52))
    return s


def walker(x, y):
    """Tess walking calmly towards the right, feet on y."""
    trousers = "#3b527c"
    shoe = lambda a, b: SH(P(f"M{a - 12} {b - 14}H{a + 8}Q{a + 24} {b - 10} {a + 24} {b - 4}Q{a + 24} {b} {a + 18} {b}H{a - 12}Z", "#2a364b"))
    art = L("M-6 -92L-32 -10", "#2c3f63", 22) + shoe(-34, 0) + SH(L("M8 -92L16 -52L30 -10", trousers, 23)) + shoe(30, 0)
    art += G(0, -168, .78, bust(*TESS, "smile")) + torso(0, -168, .78, -84)
    art += arm("M-42 -124Q-56 -102 -50 -82", w=17) + C(-49, -74, 9.5, SKINS["a"][0]) + arm("M42 -124Q58 -106 62 -88", w=17) + C(65, -80, 9.5, SKINS["a"][0])
    return G(x, y, 1, art)


def stone(x, y):
    return (E(x, y + 26, 92, 22, "#ffffff", e=' opacity=".5"') + SH(P(f"M{x - 84} {y}V{y + 16}Q{x - 70} {y + 40} {x} {y + 40}Q{x + 70} {y + 40} {x + 84} {y + 16}V{y}Z", v("#8c97aa", "#5f6a7d")))
            + E(x, y, 84, 22, v("#dfe4ec", "#aab4c4"), "#7c879b", 2) + E(x - 26, y - 5, 26, 6, "#ffffff", e=' opacity=".45"'))


def act_fast():
    s = Sheet("Three calm steps after a mistake: ring the bank, make a new password, scan the PC", "blue", (640, 470))
    s.add(R(0, 296, 640, 174, v("#9fdcf5", "#4aa3d8")))
    s.add("".join(L(f"M{x} {y}q14 -8 28 0t28 0", "#ffffff", 3, ' opacity=".7"') for x, y in ((30, 330), (230, 310), (420, 336), (548, 312), (90, 448), (330, 446), (540, 440))))
    for x, tone in ((110, "blue"), (320, "amber"), (530, "green")):
        s.add(C(x, 72, 62, v("#ffffff", TONES[tone][1]), TONES[tone][2], 4), stone(x, 352))
    # bank card and phone
    s.add(G(92, 80, 1, SH(R(-36, -24, 68, 46, v("#5b9bf0", "#1f55b5"), 7)) + R(-36, -15, 68, 10, "#14305c") + R(-27, 3, 16, 12, v("#ffe27a", "#dd9d10"), 3), -10))
    s.add(G(137, 72, 1, SH(R(-19, -34, 38, 68, v(*DARK), 8)) + R(-15, -27, 30, 52, "#dff3e6", 4) + C(0, 0, 13, "#15803d") + G(0, 1, .46, handset_shape("#ffffff")), 8))
    s.add(G(320, 72, 1.15, G(-4, 0, 1, key())), spark(356, 44, .9), spark(286, 104, .6))
    s.add(G(530, 72, .82, shield(L("M-24 0L-7 18L28 -22", "#ffffff", 13))))
    s.add(walker(110, 352))
    for x, name, tone in ((110, "Ring bank", "blue"), (320, "New password", "amber"), (530, "Scan", "green")):
        s.add(pill(x, 420, name, tone, 25, 194 if name == "New password" else 150, 48))
    s.add(arrow(204, 352, 228, 352, "grey", 7), arrow(412, 352, 436, 352, "grey", 7))
    return s


def section():
    s = Sheet("Tess and Ivan at a garden table with a laptop, a large shield with a tick behind it", "teal", (480, 340))
    s.add(C(424, 46, 24, "#ffdc5e"), E(70, 52, 34, 14, "#ffffff"), E(96, 44, 26, 16, "#ffffff"))
    s.add(R(0, 182, 480, 158, v("#8fd477", "#4ea84f")))
    s.add(R(0, 152, 480, 8, "#c99a6b", 3), "".join(R(x, 134, 18, 56, v("#e0ac72", "#a8713d"), 6) for x in range(8, 480, 42)))
    s.add(G(240, 118, 1.6, shield(L("M-25 -22L-9 -5L26 -44", "#ffffff", 13))))
    s.add(tess(90, 172, .95), ivan(390, 172, .95))
    s.add(R(62, 262, 16, 72, h("#b47c46", "#80522a")), R(402, 262, 16, 72, h("#b47c46", "#80522a")), SH(R(24, 254, 432, 18, v("#e0ac72", "#a8713d"), 5)))
    s.add(laptop_open(240, 254, 168))
    s.add(arm("M46 236Q42 258 92 252", w=22), E(106, 252, 14, 8, SKINS["a"][0]))
    s.add(arm("M434 236Q440 258 388 252", IVAN, 22), E(374, 252, 14, 8, SKINS["d"][0]))
    s.add(G(132, 306, .9, lock()), G(348, 308, .7, envelope("blue")))
    s.add(pot_plant(148, 254, .55))
    return s


LESSON = {"three-kinds-of-harm.svg": harm, "ways-harm-gets-in.svg": ways_in, "long-random-password.svg": password, "two-locks.svg": two_locks,
          "pause-and-check.svg": pause, "hang-up-and-close.svg": hang_up, "keep-to-yourself.svg": keep_private, "act-fast.svg": act_fast}
