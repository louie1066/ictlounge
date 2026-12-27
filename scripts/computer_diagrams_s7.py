"""The pictures of Computer Basics, Section 7: Apps (images/computer-course/).
Run by make_computer_diagrams.py: python3 scripts/make_computer_diagrams.py 7"""
from computer_art_lib import *

RED = "#c92a2a"


def tile(x, y, s, col, art):
    """A made-up app tile, 100 x 100 at s = 1, centred on x, y."""
    return G(x, y, s, E(0, 54, 46, 6, "#1e2f55", e=' opacity=".18"') + SH(R(-50, -50, 100, 100, v(*col), 22)) + R(-46, -46, 92, 40, "#ffffff", 18, e=' opacity=".16"') + art)


def calc_art():
    out = R(-28, -34, 56, 68, "#ffffff", 8) + R(-21, -27, 42, 16, "#cfe9d8", 3)
    return out + "".join(R(-21 + i * 15, -5 + k * 12, 12, 9, "#f5a90b" if i == 2 else "#51607a", 2.5) for i in range(3) for k in range(3))


def photo_art():
    return (R(-33, -27, 66, 54, "#ffffff", 7) + R(-28, -22, 56, 44, v("#8fd0ff", "#e3f4ff"), 3) + C(13, -9, 7, "#ffd21f")
            + P("M-28 22V8L-12 -6L4 12L14 3L28 15V22Z", v("#5cbf6b", "#24803a")))


def note_art():
    out = R(-28, -34, 56, 68, "#ffffff", 6) + R(-28, -34, 56, 13, "#f5a90b", 4) + "".join(C(-18 + i * 12, -34, 3, "#51607a") for i in range(4))
    return out + "".join(L(f"M-19 {-9 + k * 11}h38", "#8c99ad", 3.5) for k in range(4))


def leaf_art(col="#ffffff"):
    return P("M-24 24Q-34 -26 30 -30Q28 30 -24 24Z", col) + L("M-28 30Q-6 4 14 -14", "#2f9348", 4)


def bird_art():
    return (E(-2, 6, 24, 19, "#ffffff") + C(15, -10, 14, "#ffffff") + P("M27 -13L42 -8L27 -3Z", "#f5a90b") + P("M-22 2L-40 -10L-32 14Z", "#ffffff") + C(18, -13, 3, INK)
            + P("M-12 2Q2 -4 10 8Q-2 18 -12 2Z", "#b9d8f5") + L("M-6 24v10M6 24v10", "#85390a", 3))


def brush_art():
    out = P("M-6 -30C-32 -30 -40 -4 -30 14C-20 34 4 34 4 20C4 10 14 8 24 10C38 12 36 -30 -6 -30Z", "#ffffff")
    out += "".join(C(x, y, 6, c) for x, y, c in ((-24, -6, "#e4572e"), (-13, -19, "#f5a90b"), (4, -20, "#2f9348"), (-19, 11, "#2360d8")))
    return out + G(18, 8, 1, R(-4, -44, 8, 40, h("#d9a066", "#8a5a30"), 4) + R(-6, -5, 12, 12, v(*METAL), 2) + P("M-6 7H6Q10 22 -2 32Q-9 18 -6 7Z", "#6d35d9"), 42)


BLUE, GREEN, AMBER, TEAL, PURPLE, PINK = ("#4f8ef0", "#1f55b5"), ("#3ecf63", "#15803d"), ("#ffc23c", "#c97a08"), ("#2fbfb0", "#0f766e"), ("#9b6cf0", "#5b2bbd"), ("#f06aa8", "#b02468")


def three_apps():
    s = Sheet("Three apps and their jobs: Calculator does sums, Photos shows pictures and Notepad holds words", "grey", (640, 300))
    for i, (tone, col, art, name, job) in enumerate((("green", GREEN, calc_art(), "Calculator", "Does sums"), ("blue", BLUE, photo_art(), "Photos", "Shows pictures"),
                                                     ("amber", AMBER, note_art(), "Notepad", "Holds words"))):
        x = 12 + i * 209
        s.add(panel(x, 14, 198, 272, tone, 22), tile(x + 99, 100, 1.3, col, art))
        s.add(T(x + 99, 218, name, 28, True, TONES[tone][3]), T(x + 99, 258, job, 23, False))
    return s


def look_before():
    s = Sheet("An app page with four things to check: who made it, reviews, permissions, and adverts or payments", "grey")
    s.add(SH(R(282, 16, 342, 448, "#ffffff", 16)), P("M282 54V32Q282 16 298 16H608Q624 16 624 32V54Z", v("#e8eef8", "#cfd9ea")))
    s.add("".join(C(304 + i * 20, 35, 6, "#97a5bb") for i in range(3)))
    s.add(tile(344, 108, .84, TEAL, leaf_art()), T(400, 100, "Seed Diary", 30, True, INK, "start"))
    s.add(SH(R(400, 114, 132, 40, v("#3a7be8", "#17409c"), 20)), T(466, 142, "Install", 24, True, "#ffffff"))
    rows_ = (200, 266, 332, 410)
    for y in (168, 232, 298, 370):
        s.add(L(f"M302 {y}H604", "#dbe2ec", 2))
    # 1 the maker line
    y = rows_[0]
    s.add(C(336, y, 21, "#e6ecf5"), C(336, y - 6, 7, "#51607a"), P(f"M323 {y + 16}Q323 {y + 3} 336 {y + 3}Q349 {y + 3} 349 {y + 16}Z", "#51607a"), lines(374, y - 8, (170,), 1, "#64748b", 9), lines(374, y + 10, (110,), 1, "#c3ccda", 8))
    # 2 stars
    y = rows_[1]
    star = lambda x, col: P(f"M{x} {y - 19}L{x + 5} {y - 6}L{x + 19} {y - 5}L{x + 8} {y + 4}L{x + 12} {y + 18}L{x} {y + 10}L{x - 12} {y + 18}L{x - 8} {y + 4}L{x - 19} {y - 5}L{x - 5} {y - 6}Z", col, "#a86a06", 1.5)
    s.add("".join(star(336 + i * 44, v("#ffe27a", "#f5a90b") if i < 4 else "#e6ecf5") for i in range(5)))
    # 3 permissions: a padlock and what it asks for
    y = rows_[2]
    s.add(L(f"M325 {y - 4}V{y - 13}A11 11 0 0 1 347 {y - 13}V{y - 4}", "#64748b", 6), SH(R(317, y - 6, 38, 30, v("#ffd76a", "#c97a08"), 6)), C(336, y + 7, 4.5, "#5b3a04"), L(f"M336 {y + 8}v7", "#5b3a04", 3))
    s.add(R(378, y - 14, 56, 36, v(*DARK), 7), R(390, y - 20, 18, 8, "#2a364b", 2), C(406, y + 4, 12, v(*METAL), "#19202f", 2), C(406, y + 4, 5, "#2360d8"))
    s.add(R(462, y - 18, 22, 32, v(*DARK), 11), L(f"M454 {y + 2}Q454 {y + 22} 473 {y + 22}Q492 {y + 22} 492 {y + 2}M473 {y + 22}v5", "#2a364b", 4))
    # 4 coins and an advert box
    y = rows_[3]
    for x, dy in ((332, 10), (332, -2), (332, -14), (362, 10)):
        s.add(E(x, y + dy + 6, 20, 9, "#a86a06"), E(x, y + dy, 20, 9, v("#ffe27a", "#f5a90b"), "#a86a06", 1.5))
    s.add(R(416, y - 26, 180, 54, "#fff1cc", 9, "#b45309", 2), P(f"M436 {y - 8}H446L464 {y - 18}V{y + 20}L446 {y + 10}H436Z", "#b45309"), L(f"M473 {y - 9}q9 10 0 20M483 {y - 16}q15 17 0 34", "#b45309", 3), lines(510, y - 6, (66, 48), 15, "#c99a5a", 6))
    for i, (tone, y, words) in enumerate((("blue", rows_[0], ("Who made it",)), ("amber", rows_[1], ("Reviews",)), ("purple", rows_[2], ("Permissions",)), ("green", rows_[3], ("Adverts or", "payments")))):
        s.add(num(248, y, i + 1, tone, 22))
        for k, word in enumerate(words):
            s.add(T(214, y + 8 + (k - (len(words) - 1) / 2) * 30, word, 25, True, TONES[tone][3], "end"))
    return s


def pushy_download():
    s = Sheet("A crowded web page with huge Download Now buttons and a countdown. The calm advice is to close the page", "grey")
    s.add(SH(R(14, 16, 428, 448, "#fff7d6", 14, "#b45309", 2)), P("M14 56V30Q14 16 28 16H428Q442 16 442 30V56Z", v("#e8eef8", "#cfd9ea")))
    s.add("".join(C(38 + i * 20, 36, 6, "#97a5bb") for i in range(3)))
    # warning triangle, flashing
    s.add(SH(P("M92 76L142 160H42Z", v("#ffe27a", "#f5a90b"), "#8f1919", 5)), L("M92 106V132", "#8f1919", 10), C(92, 147, 6, "#8f1919"))
    s.add(L("M40 92L24 82M36 122H18M144 92L160 82M148 122H166", RED, 5))
    s.add(SH(R(208, 78, 208, 84, v("#2a364b", "#19202f"), 12, "#ff5a4d", 4)), T(312, 137, "00:59", 50, True, "#ff6b61", mono=True))
    for y, col, rot in ((218, ("#3ecf63", "#15803d"), -2), (306, ("#ff6b61", "#b91c1c"), 2), (394, ("#4f8ef0", "#1f55b5"), -2)):
        s.add(G(228, y, 1, SH(R(-170, -34, 340, 68, v(*col), 34, "#ffffff", 4)) + T(0, 10, "DOWNLOAD NOW", 29, True, "#ffffff"), rot))
    s.add(spark(36, 262, 1.1, "#ff8a3c"), spark(422, 262, 1.3, "#e0559a"), spark(34, 350, 1.2, "#9b6cf0"), spark(423, 350, 1.1, "#2360d8"), spark(176, 120, 1.2, "#e0559a"))
    s.add(bubble(470, 190, 154, 100, ["Close the", "page"], "left", "green", 27, True))
    s.add(R(470, 190, 154, 100, "none", 16, TONES["green"][2], 3))
    return s


def app_updates():
    s = Sheet("An app with an update waiting, and then the same app marked up to date", "grey", (640, 300))
    s.add(panel(14, 14, 244, 272, "amber", 22), panel(382, 14, 244, 272, "green", 22))
    s.add(tile(136, 122, 1.3, TEAL, leaf_art()), tile(504, 122, 1.3, TEAL, leaf_art()))
    s.add(SH(C(198, 62, 29, v("#ffc23c", "#c97a08"), "#ffffff", 4)), L("M198 48A14 14 0 1 0 212 62", "#ffffff", 5), P("M203 60H221L212 73Z", "#ffffff"))
    s.add(SH(C(566, 62, 29, v(*GREEN), "#ffffff", 4)), L("M552 62L562 73L581 51", "#ffffff", 7))
    s.add(arrow(282, 122, 360, 122, "grey", 11))
    s.add(T(136, 252, "Update waiting", 26, True, TONES["amber"][3]), T(504, 252, "Up to date", 26, True, TONES["green"][3]))
    return s


def document(x, y, rot=0):
    return G(x, y, 1, SH(P("M-32 -44H14L32 -26V44H-32Z", "#ffffff", "#64748b", 2)) + P("M14 -44V-26H32Z", "#cfd9ea", "#64748b", 2) + lines(-20, -14, (40, 40, 30, 36), 13, "#8c99ad", 4.5), rot)


def removing_an_app():
    s = Sheet("An app being removed while the folder of your own documents and photos stays", "grey", (640, 390))
    s.add(panel(14, 14, 300, 312, "amber", 22), panel(326, 14, 300, 312, "green", 22))
    # an open door, the tile going through it
    s.add(floor(196, 244, 96), R(130, 44, 134, 200, v("#c08a55", "#8a5a30"), 6), R(142, 56, 110, 188, v("#cfeaff", "#f4fbff")), P("M142 206Q196 180 252 200V244H142Z", v("#8fd477", "#4ea84f")))
    s.add(SH(P("M252 56L292 40V264L252 244Z", v("#e0ac72", "#a8713d"), "#7a4a22", 2)), C(282, 156, 6, v(*METAL), "#64748b", 1.5))
    s.add(L("M46 122h42M36 150h50M46 178h42", "#b45309", 5), tile(166, 154, .9, TEAL, leaf_art()))
    s.add(T(164, 297, "App removed", 27, True, TONES["amber"][3]))
    # the folder, with a document and a photo
    s.add(floor(476, 244, 110), SH(P("M376 236V84Q376 74 386 74H434L450 92H566Q576 92 576 102V236Z", v("#f5b945", "#d9951f"))))
    s.add(document(434, 134, -6), G(516, 134, 1.05, SH(R(-40, -34, 80, 68, "#ffffff", 4, "#64748b", 1.5)) + R(-33, -27, 66, 54, v("#8fd0ff", "#e3f4ff"), 2) + C(16, -12, 8, "#ffd21f") + P("M-33 27V10L-13 -8L7 14L17 5L33 18V27Z", v("#5cbf6b", "#24803a")), 7))
    s.add(SH(P("M366 156H586L572 236Q570 244 562 244H390Q382 244 380 236Z", v("#ffe08a", "#f0ad2b"))), L("M376 164H576", "#ffffff", 3, ' opacity=".6"'))
    s.add(T(476, 297, "Your files stay", 27, True, TONES["green"][3]))
    s.add(T(320, 366, "Check first", 24))
    return s


def hourglass(x, y):
    glass = "M-36 -58H36C36 -26 8 -12 8 0C8 12 36 26 36 58H-36C-36 26 -8 12 -8 0C-8 -12 -36 -26 -36 -58Z"
    return G(x, y, 1, SH(P(glass, v("#f4fbff", "#cfe6fa"), "#4b6584", 3)) + P("M-25 -36H25Q18 -20 4 -9H-4Q-18 -20 -25 -36Z", "#f5b13b") + L("M0 -6V36", "#f5b13b", 3)
             + P("M-30 55Q-26 32 0 28Q26 32 30 55Z", "#f5b13b") + R(-46, -70, 92, 14, v("#c08a55", "#8a5a30"), 5) + R(-46, 56, 92, 14, v("#c08a55", "#8a5a30"), 5))


def frozen_steps():
    s = Sheet("Three steps for a frozen app: wait, try to close it, then End task, which loses unsaved work", "grey", (640, 400))
    for i, (tone, name) in enumerate((("blue", "1 Wait"), ("amber", "2 Close it"), ("red", "3 End task"))):
        x = 10 + i * 210
        s.add(panel(x, 12, 200, 376, tone, 22), T(x + 100, 260, name, 27, True, TONES[tone][3]))
    s.add(hourglass(110, 130))
    # 2: a window, its cross ringed
    s.add(SH(R(238, 68, 164, 124, "#ffffff", 10, "#64748b", 2)), P("M238 102V78Q238 68 248 68H392Q402 68 402 78V102Z", v("#e8eef8", "#cfd9ea")), lines(256, 126, (126, 100, 114), 20, "#c3ccda", 8))
    s.add(R(368, 72, 30, 26, RED, 5), L("M376 78L390 92M390 78L376 92", "#ffffff", 4), C(383, 85, 25, "none", "#b45309", 4))
    # 3: a list of running apps with one row picked
    s.add(SH(R(448, 62, 164, 148, "#ffffff", 10, "#64748b", 2)), P("M448 90V72Q448 62 458 62H602Q612 62 612 72V90Z", v("#e8eef8", "#cfd9ea")))
    for k, col in enumerate(("#3a7be8", "#2fae5b", "#9b6cf0", "#f5a90b")):
        y = 98 + k * 27
        if k == 2:
            s.add(R(452, y - 3, 156, 27, "#ffd9d9", 5, RED, 2.5))
        s.add(R(462, y + 3, 15, 15, col, 4), lines(488, y + 11, (100 if k % 2 else 82,), 1, "#64748b" if k == 2 else "#b6c2d4", 7))
    for k, word in enumerate(("Unsaved work", "lost")):
        s.add(T(530, 316 + k * 30, word, 23, True, RED))
    return s


def which_app():
    s = Sheet("A picture file that could open in Paint or in Photos, with Photos chosen", "grey", (640, 350))
    s.add(panel(14, 56, 196, 240, "blue", 22), panel(430, 56, 196, 240, "green", 22))
    s.add(tile(112, 140, 1.15, PINK, brush_art()), T(112, 246, "Paint", 28, True, TONES["blue"][3]))
    s.add(tile(528, 140, 1.15, BLUE, photo_art()), T(528, 246, "Photos", 28, True, TONES["green"][3]))
    s.add(SH(C(600, 70, 30, v(*GREEN), "#ffffff", 4)), L("M586 70L596 81L615 59", "#ffffff", 7))
    s.add(T(528, 332, "Your choice", 26, True, TONES["green"][3]))
    # the picture file between them
    s.add(floor(320, 270, 72), SH(P("M262 84H348L382 118V264H262Z", "#ffffff", "#64748b", 2.5)), P("M348 84V118H382Z", "#cfd9ea", "#64748b", 2.5))
    s.add(R(276, 136, 92, 108, v("#8fd0ff", "#e3f4ff"), 4), C(346, 160, 12, "#ffd21f"), P("M276 244V216L302 186L330 220L344 206L368 228V244Z", v("#5cbf6b", "#24803a")))
    s.add(SH(C(266, 86, 34, v(*PURPLE), "#ffffff", 4)), T(266, 100, "?", 40, True, "#ffffff"))
    return s


def pot(x, y, s=1, sprout=True):
    art = E(0, 0, 25, 5, "#1e2f55", e=' opacity=".18"') + SH(P("M-20 -32H20L14 0H-14Z", v("#e08a5b", "#a9522a"))) + R(-23, -38, 46, 9, v("#eea376", "#c2663a"), 3) + E(0, -37, 18, 3.5, "#5b3a1e")
    if sprout:
        art += L("M0 -38V-54", "#2f7d3c", 3.5) + P("M0 -52Q-18 -50 -20 -66Q-2 -68 0 -52ZM0 -52Q18 -50 20 -66Q2 -68 0 -52Z", v("#8be07f", "#2f9348"))
    return G(x, y, s, art)


def trowel(x, y, rot):
    return G(x, y, 1, SH(P("M0 -8H40Q70 -8 78 0Q70 8 40 8H0Q-6 0 0 -8Z", v(*METAL), "#64748b", 1.8)) + L("M4 0H60", "#8c99ad", 2) + R(-14, -4, 18, 8, "#8c99ad", 2) + SH(R(-58, -9, 46, 18, v("#e0ac72", "#8a5a30"), 9)), rot)


def section():
    s = Sheet("A laptop on a potting bench in a garden shed, showing a tidy grid of app tiles, with seed pots and a trowel", "green", (480, 340))
    s.add(planks(0, 0, 480, 340), window(318, 34, 124, 104))
    s.add(SH(R(24, 72, 100, 10, v("#c08a55", "#8a5a30"), 3)), pot(52, 72, .85, False), pot(96, 72, .85, False))
    s.add(desk_front(14, 270, 452, 20, 50), R(30, 312, 420, 10, v("#b47c46", "#80522a"), 3))
    grid = R(98, 80, 244, 152, v("#1f55b5", "#3a7be8"), 4)
    for (gx, gy), col, art in zip(((150, 122), (220, 122), (290, 122), (185, 190), (255, 190)), (GREEN, BLUE, AMBER, TEAL, PURPLE), (calc_art(), photo_art(), note_art(), leaf_art(), bird_art())):
        grid += tile(gx, gy, .54, col, art)
    s.add(laptop_open(220, 270, 290, grid))
    s.add(pot(48, 270, 1), pot(400, 270, 1.05), C(446, 160, 4, "#64748b"), L("M446 163V176", "#5b3a1e", 2.5), G(446, 220, .72, trowel(0, 0, 90)))
    return s


LESSON = {"three-apps-three-jobs.svg": three_apps, "look-before-you-install.svg": look_before, "pushy-download-page.svg": pushy_download,
          "apps-get-updates.svg": app_updates, "removing-an-app.svg": removing_an_app, "frozen-app-steps.svg": frozen_steps, "which-app-opens-it.svg": which_app}
