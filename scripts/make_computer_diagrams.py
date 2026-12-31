"""Draws the pictures of the Computer Basics course (images/computer-course/), copies its photos there from content/image-library and
puts the section pictures into content/computer-course/course.json (run make_computer_course.py first).
Sections 1 and 2 are drawn here. Sections 3 to 11 each have a script of their own, computer_diagrams_s3.py to _s11.py, with LESSON (file: drawing)
and section() (the section picture); this script runs them all. Give section numbers to draw only those: make_computer_diagrams.py 3 4
Then: python3 scripts/fix_arrows.py --fix images/computer-course/*.svg"""
import importlib
import json
import sys

from PIL import Image

import ai_art_lib
from computer_art_lib import *

PICS = ROOT / "images" / "computer-course"
ai_art_lib.OUT = PICS   # Sheet.save writes here
RED = "#c92a2a"


# ---------- Section 1 ----------
def section_1():
    s = Sheet("A laptop, a tablet and a phone on a desk in a garden shed office, with a plant, a watering can and a window onto garden beds", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(150, 30, 180, 130))
    s.add(SH(R(356, 72, 100, 10, v("#c08a55", "#8a5a30"), 3)), pot_plant(384, 72, .9), R(418, 40, 24, 32, v("#ffffff", "#e3e9f2"), 3, "#8a5a30", 2), C(430, 52, 6, "#e4572e"), L("M423 65h14", "#2f9348", 3))
    s.add(R(0, 312, 480, 28, v("#c99a6b", "#a5774c")))
    s.add(desk_front(14, 232, 452, 18, 70), laptop_open(204, 238, 168), tablet_dev(342, 234, 74, 100), phone_dev(414, 238, 40, 76), pot_plant(62, 234, 1.15))
    s.add(watering_can(392, 325, .8), pot_plant(92, 326, .85))
    return s


def desktops():
    s = Sheet("A desktop computer with a separate case, and an all-in-one computer", "blue", (640, 248))
    for x, tone in ((14, "blue"), (326, "purple")):
        s.add(panel(x, 14, 300, 220, tone, 20))
    s.add(monitor(118, 156, 144, 92), tower(244, 176, 50, 122, 18), keyboard(108, 188, 130, 30), mouse_dev(194, 172, .85), T(164, 219, "Desktop", 24))
    # all-in-one: a thick screen with a chin, on a sloping stand
    s.add(E(462, 162, 62, 7, "#1e2f55", e=' opacity=".18"'), P("M448 130H476L486 160H438Z", v(*METAL)), SH(R(428, 154, 68, 9, v(*METAL), 4)))
    s.add(SH(R(376, 30, 172, 114, v(*DARK), 11)), R(385, 39, 154, 84, v("#7cc3ff", "#d9f0ff"), 4), P("M385 123V100Q420 72 468 102Q500 80 539 96V123Z", v("#7fd389", "#2f9348")), C(510, 60, 9, "#ffe27a"),
          P("M376 124H548V133Q548 144 537 144H387Q376 144 376 133Z", v(*METAL)), C(462, 134, 3, "#64748b"))
    s.add(keyboard(456, 190, 140, 24), mouse_dev(555, 176, .85), T(476, 219, "All-in-one", 24))
    return s


def laptop():
    s = Sheet("A laptop computer, open", "teal", (640, 360))
    s.add(panel(14, 14, 612, 332, "teal", 20))
    s.add(laptop_open(320, 265, 320), T(320, 325, "Laptop", 28))
    return s


def tablet_and_phone():
    s = Sheet("A tablet and a phone", "amber", (640, 248))
    for x, tone in ((14, "amber"), (326, "green")):
        s.add(panel(x, 14, 300, 220, tone, 20))
    s.add(tablet_dev(164, 174, 106, 142), T(164, 219, "Tablet", 24))
    s.add(phone_dev(476, 170, 66, 128), T(476, 219, "Phone", 24))
    return s


def hidden():
    s = Sheet("A washing machine, a microwave, a car and a watering timer, each with a small computer chip inside", "grey")
    s.add(T(320, 40, "A computer hides inside", 30))
    for x, y, tone in ((14, 58, "blue"), (326, 58, "amber"), (14, 268, "green"), (326, 268, "teal")):
        s.add(panel(x, y, 300, 200, tone, 20))
    # washing machine
    s.add(floor(150, 221, 70), SH(R(92, 74, 118, 146, v("#ffffff", "#d5dde9"), 10, "#8c99ad", 2)), L("M94 108H208", "#8c99ad", 2), R(102, 84, 34, 15, "#c3ccda", 4), C(160, 91, 10, v(*METAL), "#64748b", 2), L("M160 91l5 -6", "#334155", 2.5),
          R(178, 84, 24, 15, "#1b2536", 3), R(182, 89, 14, 4, "#59e8ff", 2))
    s.add(C(151, 162, 45, v(*METAL), "#7c8aa2", 3), C(151, 162, 32, rad("#cfeaff", "#5ba7e8", "#1f5f9f")), P("M121 170Q136 158 151 170Q166 182 181 168Q176 193 151 194Q126 193 121 170Z", "#2b79c2"),
          C(140, 150, 7, "#ffffff", e=' opacity=".75"'), C(166, 176, 4, "#ffffff", e=' opacity=".8"'), chip(240, 100, .95), L("M222 97L206 93", "#d69e2e", 2.5, ' stroke-dasharray="2 5"'), T(164, 244, "Washing machine", 22))
    # microwave
    s.add(floor(462, 208, 112), SH(R(358, 98, 210, 108, v("#eef2f8", "#aab6c9"), 11, "#64748b", 2)), R(370, 110, 134, 84, v("#2a364b", "#19202f"), 7), R(380, 119, 114, 66, v("#ffe9a8", "#f5a93b"), 5),
          E(437, 172, 38, 8, "#ffffff"), P("M414 170Q418 146 437 146Q456 146 460 170Z", v("#e8b07a", "#b56a34")), L("M430 140q-6 -8 0 -16M446 140q-6 -8 0 -16", "#ffffff", 3),
          R(508, 116, 4, 70, "#64748b", 2), R(519, 112, 40, 20, "#19202f", 4), T(539, 127, "2:30", 13, True, "#59e8ff"))
    s.add("".join(C(528 + i * 20, 146 + k * 18, 6.5, "#ffffff", "#64748b", 1.5) for i in range(2) for k in range(3)), chip(582, 100, .95), T(476, 244, "Microwave", 22))
    # car, with a glowing chip at the dashboard
    s.add(floor(160, 420, 128), SH(P("M42 396V372Q42 358 62 354L92 350L128 308Q136 299 150 299H206Q222 299 232 310L254 344Q286 348 286 372V396Q286 406 274 406H54Q42 406 42 396Z", v("#ff7b6b", "#b92727"))))
    s.add(P("M106 349L137 313Q141 309 148 309H170V349Z", v("#e8f6ff", "#9ccdf5")), P("M179 309H205Q214 309 220 317L240 349H179Z", v("#e8f6ff", "#9ccdf5")), L("M174 352V398", "#8f1919", 2), R(150, 362, 16, 5, "#ffd0d0", 2), E(282, 368, 5, 8, "#ffe27a"), R(43, 370, 8, 13, "#ffd76a", 3))
    s.add("".join(C(x, 405, 22, "#1f2937") + C(x, 405, 11, v(*METAL)) + C(x, 405, 3, "#475569") for x in (92, 236)))
    s.add(P("M219 349Q215 337 199 339L197 349Z", "#334155"), chip(214, 334, .8), T(164, 456, "Car", 22))
    # watering timer on a garden tap
    s.add(R(346, 284, 40, 148, v("#c9825a", "#9b5433"), 4), "".join(L(f"M346 {300 + i * 22}h40", "#f0d9c8", 2) for i in range(6)))
    s.add(R(384, 298, 44, 22, v("#ffdf8a", "#c8901f"), 4), SH(R(420, 290, 40, 38, v("#ffdf8a", "#b97d12"), 9)), R(434, 278, 12, 14, "#b97d12", 2), R(416, 270, 48, 10, v("#ef5b5b", "#b91c1c"), 5), R(429, 326, 22, 22, v("#d9a32e", "#a8700f"), 3))
    s.add(SH(R(400, 344, 80, 72, v("#5fd0a0", "#1c8a63"), 14, "#0f5c3f", 2)), R(412, 355, 56, 24, "#19202f", 4), T(440, 373, "07:00", 16, True, "#7cf2c0"), C(426, 398, 7, "#ffffff", "#0f5c3f", 2), C(454, 398, 7, "#ffffff", "#0f5c3f", 2),
          R(429, 416, 22, 10, "#0f5c3f", 3), L("M440 426Q440 442 480 438Q530 432 548 420Q566 408 590 420", "#2f8f3c", 11), L("M440 426Q440 442 480 438Q530 432 548 420Q566 408 590 420", "#8be07f", 3, ' opacity=".7"'),
          chip(516, 372, .95), L("M497 373L483 375", "#d69e2e", 2.5, ' stroke-dasharray="2 5"'), T(476, 459, "Watering timer", 22))
    return s


def cook(x, y):
    """A cook standing behind a worktop whose top is y. x is the middle."""
    jacket = v("#ffffff", "#dbe4f0")
    body = SH(P(f"M{x - 66} {y + 6}Q{x - 70} {y - 90} {x - 26} {y - 102}H{x + 26}Q{x + 70} {y - 90} {x + 66} {y + 6}Z", jacket))
    body += P(f"M{x - 25} {y - 100}L{x} {y - 74}L{x + 25} {y - 100}Q{x} {y - 88} {x - 25} {y - 100}Z", "#e4572e") + "".join(C(x + dx, y - 52 + k * 24, 4, "#51607a") for dx in (-13, 13) for k in range(3))
    head = G(x, y - 142, 1.12, C(-31, 0, 7, SKINS["b"][1]) + C(31, 0, 7, SKINS["b"][1]) + E(0, 26, 13, 16, SKINS["b"][1]) + E(0, 0, 30.5, 35, rad(SKINS["b"][0], SKINS["b"][0], SKINS["b"][1]))
             + P("M-31 -8Q-30 -28 -20 -30H20Q30 -28 31 -8Q24 -20 20 -21Q0 -16 -20 -21Q-24 -20 -31 -8Z", v(*HAIR["black"])) + "".join(E(e, -3, 3.6, 4.4, INK) + C(e + 1.2, -4.6, 1.3, "#fff") for e in (-12, 12))
             + L("M-19 -12Q-13 -16 -7 -13M19 -12Q13 -16 7 -13", HAIR["black"][1], 2.6) + L("M0 0Q-4 8 1 9", SKINS["b"][1], 2.4) + P("M-11 17Q0 29 11 17Q0 21 -11 17Z", "#ffffff", "#8a3b34", 2))
    hat = SH(C(x - 26, y - 200, 19, "#ffffff") + C(x + 26, y - 200, 19, "#ffffff") + C(x, y - 209, 25, "#ffffff") + R(x - 30, y - 201, 60, 28, "#ffffff", 3)) + R(x - 32, y - 181, 64, 13, jacket, 3, "#aab6c9", 1.5)
    return body + head + hat


def kitchen():
    s = Sheet("A kitchen: the cook is the processor, the worktop is the memory and the cupboard is the storage", "amber")
    s.add(R(0, 0, 640, 480, v("#fff6e3", "#ffe8bd")), "".join(L(f"M0 {y}H640", "#f3d9a4", 2) for y in (150, 190, 230, 270)), "".join(L(f"M{x} 150V310", "#f3d9a4", 2) for x in range(30, 640, 60)))
    s.add(R(0, 440, 640, 40, v("#c99a6b", "#a5764a")))
    # cupboard, one door open
    s.add(SH(R(420, 74, 204, 374, v("#c4874f", "#8f5a2b"), 8)), R(430, 86, 92, 350, v("#6b4322", "#8a5a30"), 4))
    for k in range(4):
        yy = 162 + k * 80
        s.add(R(430, yy, 92, 9, v("#e0ac72", "#a8713d"), 2))
    jar = lambda x, y, c: R(x, y - 40, 24, 40, v("#ffffff", "#dbeefc"), 6, "#64748b", 1.5) + R(x + 3, y - 28, 18, 25, c, 4) + R(x + 2, y - 47, 20, 9, "#c92a2a", 3)
    box = lambda x, y, c1, c2: R(x, y - 52, 28, 52, v(c1, c2), 3) + R(x + 5, y - 40, 18, 16, "#ffffff", 3)
    tin = lambda x, y, c: R(x, y - 32, 26, 32, v("#eef2f8", "#9aa7bb"), 4) + R(x, y - 25, 26, 17, c)
    s.add(jar(437, 162, "#f5a90b"), jar(464, 162, "#2f9348"), jar(491, 162, "#e4572e"), box(437, 242, "#6ba3ea", "#2a5fb5"), box(468, 242, "#ffd06a", "#d98c14"), box(498, 242, "#b79af0", "#6d3fc9"),
          tin(436, 322, "#e4572e"), tin(465, 322, "#2f9348"), tin(494, 322, "#2360d8"), jar(437, 402, "#8a5a30"), box(466, 402, "#ef7b6b", "#c1392b"), jar(497, 402, "#f5a90b"))
    s.add(SH(R(524, 80, 96, 362, v("#d9a066", "#a96f3b"), 6)), R(536, 96, 72, 150, "none", 5, "#8f5a2b", 3), R(536, 264, 72, 160, "none", 5, "#8f5a2b", 3), C(537, 255, 6, v(*METAL), "#64748b", 1.5))
    # cook, worktop and the things on it
    s.add(cook(178, 316))
    s.add(SH(R(16, 322, 388, 124, v("#8fc7bd", "#4f968c"), 4)), "".join(R(28 + i * 126, 338, 112, 96, "none", 6, "#ffffff", 2, ' opacity=".55"') for i in range(3)), SH(R(8, 310, 404, 20, v("#f1e5d2", "#c9b594"), 5)))
    # recipe card on a stand
    s.add(SH(G(70, 262, 1, R(-36, -44, 72, 92, "#ffffff", 5, "#b45309", 2) + P("M-22 -30Q-14 -40 -6 -32Q4 -42 8 -28Q14 -22 6 -18H-18Q-30 -22 -22 -30Z", "#e4572e") + lines(-24, -4, (48, 40, 46, 30), 12, "#8c99ad", 4), -6)), R(48, 304, 48, 8, "#8a5a30", 3))
    # arms reaching to the card and the bowl
    for dd in ("M126 246Q100 266 106 292", "M232 246Q262 268 262 298"):
        s.add(L(dd, "#c3cede", 30), L(dd, "#f4f7fb", 25))
    s.add(E(107, 293, 12, 11, rad(*SKINS["b"])))
    s.add(SH(P("M232 280H314Q312 310 290 312H256Q234 310 232 280Z", v("#6ba3ea", "#2a5fb5"))), E(273, 280, 41, 8, "#dbeafe", "#2a5fb5", 2.5), L("M262 296L296 252", "#a8713d", 7), E(263, 298, 12, 11, rad(*SKINS["b"])))
    s.add(E(336, 300, 13, 15, rad("#fff6e2", "#f4d6a4", "#d9a86a")), E(358, 303, 11, 13, rad("#fff6e2", "#f4d6a4", "#d9a86a")), G(388, 296, .55, apple()), E(142, 301, 13, 12, rad("#ff9a7a", "#e4572e", "#a82a12")), L("M142 290l0 -5", "#2f7d3c", 4))
    s.add(tag(178, 36, "Cook = processor", 24, 232, "red"), tag(208, 386, "Worktop = memory", 24, 240, "teal"), tag(500, 40, "Cupboard = storage", 24, 256, "amber"))
    return s


def flow():
    s = Sheet("Input goes to processing and then to output, with storage joined to processing both ways", "grey")
    for i, (tone, name) in enumerate((("blue", "Input"), ("purple", "Processing"), ("green", "Output"))):
        x = 10 + i * 222
        s.add(panel(x, 38, 176, 204, tone, 20), pill(x + 88, 208, name, tone, 24, 156, 44))
    s.add(arrow(190, 140, 228, 140, "grey", 9), arrow(412, 140, 450, 140, "grey", 9))
    s.add(keyboard(98, 152, 154, 58))
    s.add(G(320, 112, 2.7, chip(0, 0)))
    s.add(monitor(542, 172, 140, 90))
    s.add(panel(232, 302, 176, 164, "amber", 20))
    s.add(arrow(320, 272, 320, 246, "grey", 9), arrow(320, 272, 320, 298, "grey", 9))
    s.add(SH(R(272, 320, 96, 80, v(*METAL), 10, "#64748b", 2)), C(312, 358, 30, rad("#ffffff", "#d5dde9", "#8c99ad"), "#64748b", 1.5), C(312, 358, 7, "#475569"), L("M352 384L330 352", "#334155", 6), C(352, 384, 7, "#334155"),
          "".join(C(x, y, 2.5, "#475569") for x in (280, 360) for y in (328, 392)), pill(320, 434, "Storage", "amber", 24, 156, 44))
    return s


# ---------- Section 2 ----------
def safe_desk():
    s = Sheet("A person sitting well at a computer desk, with the top of the screen just below eye level, straight wrists and flat feet", "blue")
    s.add(R(0, 0, 640, 452, v("#f7fbff", "#dcebff")), R(0, 452, 640, 28, v("#c99a6b", "#a5774c")))
    s.add(window(500, 40, 112, 130), pot_plant(594, 178, .75))
    # chair behind the person
    s.add(floor(150, 452, 74), R(146, 350, 14, 82, v(*DARK)), L("M153 428L98 444M153 428L208 444M153 428V444", "#2a364b", 9), "".join(C(x, 446, 7, "#19202f") for x in (98, 153, 208)))
    s.add(L("M140 345H116Q102 345 102 330V300", "#2a364b", 10), SH(R(96, 206, 30, 128, v("#7a8cab", "#46566f"), 14)), SH(R(112, 340, 112, 18, v("#7a8cab", "#46566f"), 9)))
    # desk, seen from the side
    s.add(R(462, 312, 14, 140, h("#b47c46", "#80522a"), 2), SH(R(244, 300, 242, 14, v("#e0ac72", "#a8713d"), 4)))
    # monitor side on, keyboard and mouse
    s.add(SH(P("M446 292L454 236H466L462 292Z", v(*METAL))), SH(R(428, 290, 56, 10, v(*METAL), 4)), SH(P("M420 164L431 162Q452 210 438 268L427 268Q436 214 420 164Z", v(*DARK))), L("M422 168Q436 214 428 263", "#7cc3ff", 4))
    s.add(SH(P("M262 297L268 290H340L346 297Q346 300 342 300H264Z", v("#dfe6f0", "#9ca9bd"))), L("M272 290H336", "#475569", 2, ' stroke-dasharray="7 3"'))
    s.add(sitter("c", "black"))
    # sight line and arm's length
    s.add(L("M204 164H416", "#2360d8", 3, ' stroke-dasharray="3 9"'))
    s.add(L("M218 190H408", "#51607a", 3), head_at(210, 190, 180, "grey", .7), head_at(420, 190, 0, "grey", .7))
    s.add(tag(316, 120, "Top of screen just below eye level", 19, 330, "blue"), L("M316 139V158", "#2360d8", 2.5))
    s.add(tag(316, 213, "An arm's length", 20, 180, "grey"))
    s.add(tag(340, 255, "Straight wrists", 20, 166, "teal"), L("M270 273L262 284", "#0f766e", 3), C(260, 287, 4.5, "#0f766e"))
    s.add(tag(394, 416, "Feet flat", 20, 118, "amber"), L("M334 420L320 436", "#b45309", 3), C(318, 439, 4.5, "#b45309"))
    # the case, with room round it
    s.add(tower(544, 452, 58, 128, 20))
    for y in (384, 400, 416):
        s.add(L(f"M594 {y}q8 -6 15 0t15 0", "#2f9bd6", 3))
    s.add(tag(552, 276, "Space for air", 20, 150, "green"), L("M552 295V304", "#15803d", 3))
    return s


def extrude(path, side, edge, n=18, dx=1.6, dy=-1.25):
    """A plug shell going back from its face: the face shape drawn again and again up and to the right."""
    return "".join(G(k * dx, k * dy, 1, P(path, edge if k in (n, 1) else side)) for k in range(n, 0, -1))


def boot(x, y, w, hh, col=("#56647c", "#232c3d")):
    """The moulded grip behind a plug, with its cable."""
    return (L(f"M{x + 26} {y - 20}C{x + 50} {y - 40} {x + 52} {y - 8} {x + 78} {y - 22}", "#2a364b", 13) + L(f"M{x + 26} {y - 20}C{x + 50} {y - 40} {x + 52} {y - 8} {x + 78} {y - 22}", "#8391a8", 3, ' opacity=".6"')
            + "".join(R(x - w / 2 + k * 1.6, y - hh / 2 - k * 1.25, w, hh, col[1], 12) for k in range(14, 0, -1)) + SH(R(x - w / 2, y - hh / 2, w, hh, v(*col), 12)))


def plugs():
    s = Sheet("Six cable plugs: USB-A, USB-C, HDMI, DisplayPort, network and sound", "grey")
    cells = [(14 + i % 3 * 208, 14 + i // 3 * 232) for i in range(6)]
    for (x, y), tone, name in zip(cells, ("blue", "teal", "purple", "amber", "green", "pink"), ("USB-A", "USB-C", "HDMI", "DisplayPort", "Network", "Sound")):
        s.add(panel(x, y, 196, 220, tone, 20), pill(x + 98, y + 186, name, tone, 24, 168, 44))
    metal = v("#ffffff", "#cbd5e1", "#97a5bb")
    face_ = lambda x, y, art: G(x, y, 1, art)
    # USB-A: flat rectangle
    x, y = 90, 112
    a = "M-52 -23H52V23H-52Z"
    s.add(boot(x + 26, y - 20, 122, 70), face_(x, y, extrude(a, "#aab6c9", "#64748b") + SH(P(a, metal, "#64748b", 2.5)) + R(-44, -16, 88, 32, "#1b2334", 2) + R(-42, -14, 84, 14, v("#ffffff", "#dbe2ec"), 1)
                                     + "".join(R(-33 + i * 19, -4, 9, 4, "#e0a92c", 1) for i in range(4))))
    # USB-C: small oval
    x = 298
    c = "M-30 -17H30A17 17 0 0 1 30 17H-30A17 17 0 0 1 -30 -17Z"
    s.add(boot(x + 26, y - 20, 108, 58), face_(x, y, extrude(c, "#aab6c9", "#64748b") + SH(P(c, metal, "#64748b", 2.5)) + R(-40, -10, 80, 20, "#1b2334", 10) + R(-28, -3, 56, 6, "#8391a8", 3) + L("M-22 0H22", "#e0a92c", 2.5, ' stroke-dasharray="3 3"')))
    # HDMI: wide, both lower corners slanted
    x = 506
    hd = "M-55 -21H55V3L39 21H-39L-55 3Z"
    s.add(boot(x + 24, y - 20, 124, 68), face_(x, y, extrude(hd, "#aab6c9", "#64748b") + SH(P(hd, metal, "#64748b", 2.5)) + P("M-47 -14H47V0L35 14H-35L-47 0Z", "#1b2334") + R(-36, -7, 72, 9, "#8391a8", 2) + L("M-33 -3H33", "#e0a92c", 3, ' stroke-dasharray="3 3"')))
    # DisplayPort: one lower corner slanted
    x, y = 90, 344
    dp = "M-54 -21H54V3L36 21H-54Z"
    s.add(boot(x + 26, y - 20, 122, 68), face_(x, y, extrude(dp, "#aab6c9", "#64748b") + SH(P(dp, metal, "#64748b", 2.5)) + P("M-46 -14H46V0L32 14H-46Z", "#1b2334") + R(-38, -7, 68, 9, "#8391a8", 2) + L("M-35 -3H27", "#e0a92c", 3, ' stroke-dasharray="3 3"')))
    # network: clear block with its clip
    x = 298
    n = "M-33 -28H33V28H-33Z"
    s.add(boot(x + 26, y - 20, 86, 72, ("#6ba3ea", "#24528f")),
          face_(x, y, extrude(n, "#b7cbe0", "#64748b", 22) + SH(P(n, v("#ffffff", "#e3f0fb", "#b9d3ea"), "#4b6584", 2.5)) + "".join(R(-27 + i * 7, -22, 4, 20, v("#ffdc6e", "#c58a12"), 1) for i in range(8))
                + R(-27, 4, 54, 18, "#cfe2f3", 3, "#7c93ad", 1.5) + "".join(C(-21 + i * 6, 13, 2.2, c) for i, c in enumerate(("#f08a24", "#ffffff", "#2f9348", "#2360d8", "#ffffff", "#2f9348", "#8a5a30", "#ffffff")))
                + P("M-13 -28L-7 -48L32 -76H50L13 -28Z", v("#f4faff", "#a9c6e3"), "#4b6584", 2.5) + L("M3 -46L29 -65", "#4b6584", 2)))
    # sound: thin round pin with a green grip
    j = (L("M52 0C76 2 64 -30 88 -28", "#2a364b", 9)
         + SH(P("M-4 -19H44L54 -10V10L44 19H-4Z", v("#c8f77a", "#63c32b", "#2f7d14"), "#2f7d14", 2)) + "".join(L(f"M{12 + i * 9} -15V15", "#2f7d14", 2.5) for i in range(4))
         + R(-12, -13, 10, 26, v(*METAL), 2, "#64748b", 1.5) + R(-70, -8, 60, 16, v("#ffffff", "#cbd5e1", "#7c8aa2"), 2, "#64748b", 1.5) + R(-52, -8.5, 6, 17, "#19202f") + R(-34, -8.5, 6, 17, "#19202f")
         + P("M-70 -8Q-80 -10 -84 -3Q-88 0 -84 3Q-80 10 -70 8L-66 4V-4Z", v("#ffffff", "#8c99ad"), "#64748b", 1.5))
    s.add(G(514, 340, 1, j, -24))
    return s


def first_start():
    s = Sheet("The usual first start screens in order: language and country, keyboard, Wi-Fi, account, then PIN and privacy", "blue")
    spots = [(108, 14), (320, 14), (532, 14), (214, 226), (426, 226)]
    symbols = [G(0, 0, 1, globe(42)), keyboard(0, 26, 130, 52),
               "".join(L(f"M{-r * .72:.0f} {28 - r * .7:.0f}A{r} {r} 0 0 1 {r * .72:.0f} {28 - r * .7:.0f}", "#2360d8", 9) for r in (26, 46, 66)) + C(0, 26, 8, "#2360d8"),
               C(0, -18, 20, rad("#d9c6ff", "#8b5cf6", "#5b21b6")) + P("M-38 40Q-38 6 0 6Q38 6 38 40Z", v("#a78bfa", "#5b21b6")), G(0, -2, 1.15, lock())]
    names = [("Language", "and country"), ("Keyboard",), ("Wi-Fi",), ("Account",), ("PIN and", "privacy")]
    for i, ((x, y), art, name) in enumerate(zip(spots, symbols, names)):
        s.add(SH(R(x - 92, y, 184, 128, v(*DARK), 11)), R(x - 84, y + 8, 168, 112, v("#ffffff", "#d9e9ff"), 5), G(x, y + 64, 1, art))
        s.add(P(f"M{x - 12} {y + 128}H{x + 12}L{x + 16} {y + 139}H{x - 16}Z", v(*METAL)), R(x - 34, y + 137, 68, 7, v(*METAL), 3.5), num(x - 82, y + 12, i + 1, "blue", 19))
        for k, line in enumerate(name):
            s.add(T(x, y + 172 + k * 26, line, 22))
    s.add(pill(148, 448, "The order can vary", "teal", 22, 260, 42))
    return s


def power_symbol(r, col, sw):
    return L(f"M0 {-r * 1.15:.0f}V{-r * .25:.0f}M{-r * .62:.1f} {-r * .72:.1f}A{r} {r} 0 1 0 {r * .62:.1f} {-r * .72:.1f}", col, sw)


def ways_to_stop():
    s = Sheet("Four ways to stop: sleep, shut down, restart and holding the button only when frozen", "grey")
    moon_ = P("M10 -34A36 36 0 1 0 34 18A29 29 0 0 1 10 -34Z", "#ffffff") + spark(22, -16, .7, "#ffe27a") + spark(34, 0, .45, "#ffe27a")
    again = L("M24 -17A29 29 0 1 0 28 8", "#ffffff", 9) + P("M10 -16L38 -38L40 -3Z", "#ffffff")
    finger = (E(0, 24, 34, 13, v("#ffffff", "#cbd5e1")) + E(0, 19, 25, 9, v("#ef5b5b", "#b91c1c")) + SH(P("M-9 14V-26Q-9 -36 0 -36Q9 -36 9 -26V14Q0 21 -9 14Z", rad("#ffe0c2", "#f6cfa8", "#dfa376")))
              + E(0, 10, 5.5, 7, "#fbe6d6") + R(-15, -46, 30, 17, v("#5b9bf0", "#1f55b5"), 5))
    cards_ = [(14, 14, "blue", "Sleep", "Short break", moon_), (326, 14, "green", "Shut down", "Finished for now", power_symbol(27, "#ffffff", 9)),
              (14, 246, "purple", "Restart", "Something odd", again), (326, 246, "red", "Hold the button", "Only when frozen", finger)]
    for x, y, tone, head, line, art in cards_:
        c = TONES[tone]
        s.add(panel(x, y, 300, 220, tone, 22))
        if tone == "red":
            s.add(R(x + 3, y + 3, 294, 214, "none", 20, RED, 6))
        s.add(SH(C(x + 150, y + 72, 55, v(c[2], c[3]), "#ffffff", 4)), G(x + 150, y + 74, 1, art), T(x + 150, y + 166, head, 28, True, c[3]), T(x + 150, y + 198, line, 22, False))
    return s


def calm():
    s = Sheet("Seven checks in order: power, cables, screen, sound, wait, hold the power button, ask for help", "green")
    plug_art = R(-12, -6, 24, 18, "#ffffff", 5) + R(-8, -19, 5, 14, "#ffffff", 2) + R(3, -19, 5, 14, "#ffffff", 2) + L("M0 12V22", "#ffffff", 5)
    conn = R(-15, -20, 30, 16, "#ffffff", 2) + R(-9, -15, 6, 6, "#475569") + R(3, -15, 6, 6, "#475569") + R(-19, -5, 38, 18, "#ffffff", 6) + L("M0 13V22", "#ffffff", 6)
    screen_ = R(-23, -19, 46, 31, "#ffffff", 4) + R(-18, -14, 36, 21, "#60a5fa", 2) + R(-4, 12, 8, 7, "#ffffff") + R(-13, 18, 26, 4, "#ffffff", 2)
    speaker = P("M-19 -8H-9L5 -20V20L-9 8H-19Z", "#ffffff") + L("M11 -9Q17 0 11 9M17 -16Q29 0 17 16", "#ffffff", 3.6)
    hour = R(-16, -22, 32, 5, "#ffffff", 2) + R(-16, 17, 32, 5, "#ffffff", 2) + P("M-12 -17H12Q12 -7 3 0Q12 7 12 17H-12Q-12 7 -3 0Q-12 -7 -12 -17Z", "#ffffff") + P("M-7 14Q0 3 7 14Z", "#f5a90b")
    hold = G(0, 2, 1, power_symbol(15, "#ffffff", 5.5))
    people = "".join(C(x, -9, 8, "#ffffff") + P(f"M{x - 12} 18Q{x - 12} 2 {x} 2Q{x + 12} 2 {x + 12} 18Z", "#ffffff") for x in (-11, 11))
    steps_ = [("Power", "blue", plug_art), ("Cables", "teal", conn), ("Screen", "purple", screen_), ("Sound", "pink", speaker), ("Wait", "amber", hour), ("Hold the button", "red", hold), ("Ask for help", "green", people)]
    at = [(272 if i % 2 == 0 else 346, 42 + i * 66) for i in range(7)]
    path = f"M{at[0][0]} {at[0][1]}" + "".join(f"C{a[0]} {a[1] + 40} {b[0]} {b[1] - 40} {b[0]} {b[1]}" for a, b in zip(at, at[1:]))
    s.add(L(path, "#c9a87a", 22, ' opacity=".55"'), L(path, "#ffffff", 4, ' stroke-dasharray="2 12"'))
    for i, ((x, y), (name, tone, art)) in enumerate(zip(at, steps_)):
        c = TONES[tone]; left = i % 2 == 0
        s.add(E(x, y + 7, 38, 29, "#8c7a5c", e=' opacity=".45"'), SH(E(x, y, 37, 30, v(c[2], c[3]), "#ffffff", 3)), G(x, y, 1, art))
        label = f"{i + 1} {name}"; w = tw(label, 24) + 32; lx = x - 48 - w / 2 if left else x + 48 + w / 2
        s.add(tag(round(lx), y, label, 24, round(w), tone, True, 44))
    return s


def section_2():
    s = Sheet("A tidy desk by a window with a monitor, computer case, keyboard, mouse and speakers, and a shelf with seed packets", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(28, 30, 130, 116))
    # shelf with seed packets and a watering can
    s.add(SH(R(300, 86, 164, 10, v("#c08a55", "#8a5a30"), 3)), L("M316 96v16l16 -16M448 96v16l-16 -16", "#8a5a30", 5))
    for i, (col, dot) in enumerate((("#2f9348", "#e4572e"), ("#2360d8", "#f5a90b"), ("#b45309", "#8b5cf6"))):
        x = 310 + i * 27
        s.add(SH(R(x, 48, 23, 38, "#fffdf5", 2)), R(x, 48, 23, 10, col, 2), C(x + 11.5, 70, 6.5, dot), L(f"M{x + 11.5} 76v6", "#2f7d3c", 2.5))
    s.add(watering_can(424, 86, .68))
    s.add(R(0, 318, 480, 22, v("#c99a6b", "#a5774c")), desk_front(14, 236, 372, 17, 76))

    def speaker_(x):
        return SH(R(x - 17, 176, 34, 60, v(*DARK), 6)) + C(x, 192, 6, "#0d121d", "#8fa0bb", 2) + C(x, 215, 11, "#0d121d", "#8fa0bb", 2.5) + C(x, 215, 4, "#8fa0bb")
    for dd, col in (("M238 234C300 228 330 236 390 244S478 254 468 266", "#2a364b"), ("M300 232C350 250 380 280 420 286S478 272 468 282", "#51607a"),
                    ("M62 230C70 252 110 244 190 244S330 250 370 270S478 310 468 298", "#19202f")):
        s.add(L(dd, col, 4.5))
    s.add(speaker_(62), speaker_(294), monitor(178, 238, 170, 108))
    s.add(tower(418, 320, 54, 134, 20, True))
    for y, col in ((260, "#2a364b"), (276, "#2360d8"), (292, "#2f9348")):
        s.add(R(456, y, 14, 12, col, 3, "#ffffff", 1.5))
    s.add(keyboard(176, 268, 154, 30), mouse_dev(280, 253, .75))
    return s


# (file, drawing) for every lesson picture, and the section pictures
LESSON = {"desktop-computers.svg": desktops, "laptop.svg": laptop, "tablet-and-phone.svg": tablet_and_phone, "hidden-computers.svg": hidden, "kitchen-comparison.svg": kitchen, "input-process-output.svg": flow,
          "safe-desk-2.svg": safe_desk, "plugs-side-by-side.svg": plugs, "first-start-screens.svg": first_start, "four-ways-to-stop.svg": ways_to_stop, "calm-checks.svg": calm}
SECTION = {1: section_1, 2: section_2}
ONLY = {int(a) for a in sys.argv[1:]}      # section numbers asked for; none = all


def add_sections():
    """The pictures of Sections 3 to 11, from their own scripts. With ONLY, the others are left as they are."""
    if ONLY:
        LESSON.clear()
        SECTION.clear()
    for n in range(3, 12):
        if (ONLY and n not in ONLY) or not (ROOT / "scripts" / f"computer_diagrams_s{n}.py").exists():
            continue
        module = importlib.import_module(f"computer_diagrams_s{n}")
        LESSON.update(module.LESSON)
        SECTION[n] = module.section


def photos(stem="make_computer_course_s", pics=PICS):
    """The library photos that the section scripts name in PHOTOS, 640 wide."""
    for n in range(1, 12):
        if not (ROOT / "scripts" / f"{stem}{n}.py").exists():
            continue
        for name, source in importlib.import_module(f"{stem}{n}").__dict__.get("PHOTOS", {}).items():
            source, box, turn = source if isinstance(source, tuple) else (source, None, 0)
            im = Image.open(ROOT / "content" / "image-library" / source).convert("RGB")
            if box:   # fractions of the width and height: left, top, right, bottom
                im = im.crop(tuple(int(f * im.size[k % 2]) for k, f in enumerate(box))).rotate(turn, expand=True)
            im.resize((640, round(im.height * 640 / im.width)), Image.LANCZOS).save(pics / name, quality=85)


if __name__ == "__main__":
    PICS.mkdir(parents=True, exist_ok=True)
    add_sections()
    for name, draw in LESSON.items():
        draw().save(name)
    entries = {}
    for number, draw in SECTION.items():
        sheet = draw()
        sheet.save(f"section-{number}.svg")
        entries[number] = {"src": f"computer-course/section-{number}.svg", "width": W, "height": H, "alt": sheet.title}
    photos()
    path = ROOT / "content" / "computer-course" / "course.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    for section in data["sections"]:
        if section["number"] in entries:
            section["picture"] = entries[section["number"]]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{PICS}: {len(LESSON)} lesson pictures and {len(entries)} section pictures written")
