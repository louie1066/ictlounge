"""Pictures of the AI course, Section 2: Types of AI. Run through make_ai_diagrams.py."""
from ai_art_lib import *


def fork(name, title, top, ask1, ask2, yes, no, foot, mono=False):
    """A message, a question sign and a path to each of the two answers. yes, no: (small line, big line)."""
    s = Sheet(title)
    s.add(G(76, 62, .72, face(learner(), 62, "grey")), bubble(146, 26, 400, 66, [top], "left", size=24, bold=True), arrow(320, 96, 320, 124))
    s.add(L("M212 192H122V268", TONES["green"][2], 9), head_at(122, 288, 90, "green"), L("M428 192H518V268", TONES["blue"][2], 9), head_at(518, 288, 90, "blue"))
    s.add(SH(P("M320 128L452 192L320 256L188 192Z", v("#fff3cf", "#ffd06a"), TONES["amber"][2], 4)))
    if mono:
        s.add(T(320, 199, ask1, 20, True, INK, "middle", True))
    else:
        s.add(T(320, 187, ask1, 21), T(320, 212, ask2, 21))
    s.add(pill(122, 222, "yes", "green", 20), pill(518, 222, "no", "blue", 20))
    s.add(panel(20, 294, 290, 128, "green"), panel(330, 294, 290, 128, "blue"), G(68, 356, .95, clock(32, 9, 0)), G(380, 356, .62, face(imani(), 62, "blue")))
    s.add(T(204, 340, yes[0], 20, mono, TONES["green"][3], "middle", mono), T(204, 374, yes[1], 21), T(520, 340, no[0], 20, mono, TONES["blue"][3], "middle", mono), T(520, 374, no[1], 21), T(320, 456, foot, 20, False))
    s.save(name)


def rules():
    fork("s2-rules-2.svg", "A rule bot checks a message for the word open and picks one of two answers", "When do you open?", "IF it has the", "word open", ("THEN say:", "We open at 9."), ("ELSE say:", "Ask at the desk."), "A person wrote every rule")


def ways():
    s = Sheet("Three ways to learn: labelled examples, finding groups and earning rewards")
    for i, (tone, a, b, c) in enumerate((("blue", "Supervised", "Examples come", "with labels"), ("green", "Unsupervised", "No labels:", "find the groups"), ("amber", "Reinforcement", "Try things,", "earn rewards"))):
        y = 14 + i * 154
        s.add(panel(16, y, 608, 144, tone), num(48, y + 34, i + 1, tone, 18), T(76, y + 42, a, 25, True, TONES[tone][3], "start"), T(36, y + 82, b, 21, False, INK, "start"), T(36, y + 110, c, 21, False, INK, "start"))
    dvd = SH(C(0, 0, 33, d("#f5f9ff", "#b9d2f7", "#e5d4ff", "#c5f0d3"), "#7c8aa2", 2) + C(0, 0, 10, "#ffffff", "#7c8aa2", 2))
    for x, art, name, tone in ((330, book("#c92a2a"), "Book", "red"), (438, dvd, "DVD", "purple"), (546, book("#15803d"), "Book", "green")):
        s.add(card(x - 47, 26, 94, 120), G(x, 70, .95, art), pill(x, 124, name, "blue", 18, 76, 30))
    for x, cols, tone in ((348, ("#ff8a7a", "#c92a2a"), "red"), (454, ("#86b6ff", "#2360d8"), "blue"), (560, ("#ffdc82", "#e09112"), "amber")):
        s.add(C(x, 240, 48, "#ffffff", TONES[tone][2], 4, ' stroke-dasharray="9 7"'))
        for k, (dx, dy) in enumerate(((-17, -15), (16, -18), (-18, 16), (17, 15), (0, 0))):
            sh = {"red": C(0, 0, 10, rad(*cols)), "blue": R(-9, -9, 18, 18, v(*cols), 4), "amber": P("M0 -11L11 9H-11Z", v(*cols))}[tone]
            s.add(G(x + dx, 240 + dy, 1, sh))
    s.add(L("M320 432H420V368H520V412", "#ffffff", 26), L("M320 432H420V368H520V392", "#b45309", 5, ' stroke-dasharray="2 12"'), G(316, 404, .62, nibble()), G(536, 412, 1.15, star(28)), pill(470, 346, "+1", "green", 17, 48, 28), pill(578, 374, "+10", "green", 18, 60, 30))
    s.save("s2-three-ways-2.svg")


def network():
    s = Sheet("A neural network: a picture goes in, two middle layers work on it and an answer comes out", "purple")
    ys = [[112 + k * 78 for k in range(4)], [82 + k * 70 for k in range(5)], [82 + k * 70 for k in range(5)], [150, 296]]; xs = (196, 312, 428, 536)
    hot = [(0, 1), (0, 2), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0)]
    for k in range(3):
        for i, a in enumerate(ys[k]):
            for j, b in enumerate(ys[k + 1]):
                on = (k, i) in hot and (k + 1, j) in hot
                s.add(L(f"M{xs[k]} {a}L{xs[k + 1]} {b}", "#f59e0b" if on else "#a99ad0", 5 if on else 1.6, "" if on else ' opacity=".6"'))
    for k, col in enumerate((("#a8cdff", "#2360d8"), ("#cdb8ff", "#6d35d9"), ("#cdb8ff", "#6d35d9"), ("#a5e8bd", "#15803d"))):
        for i, y in enumerate(ys[k]):
            lit = (k, i) in hot
            s.add((C(xs[k], y, 34, halo("#ffc23c", .9)) if lit else "") + SH(C(xs[k], y, 20, rad("#ffffff", *col), "#ffffff", 3)))
    s.add(G(82, 224, 1.45, photo(G(0, -4, .78, cat()), 86, 80, -5)), arrow(150, 224, 172, 224, "blue"))
    s.add(pill(92, 36, "Picture in", "blue", 20), pill(370, 36, "Middle layers", "purple", 20), pill(566, 36, "Answer", "green", 20), G(592, 150, .85, cat()), T(592, 196, "cat", 22), O(.45, G(592, 296, .85, dog())), T(592, 342, "dog", 22, False, SOFT))
    s.add(card(60, 404, 520, 52), T(320, 437, "Training nudges the number on each link", 22))
    s.save("s2-network-2.svg")


def sort_or_make():
    s = Sheet("One AI sorts an email as junk or not junk, and generative AI turns a short request into a new story")
    s.add(panel(16, 16, 608, 218, "blue"), panel(16, 246, 608, 218, "purple"), pill(320, 46, "Sorts or predicts", "blue", 22), pill(320, 276, "Generative: makes something new", "purple", 22))
    s.add(G(104, 142, 1.35, envelope("blue")), arrow(180, 142, 224, 142, "blue"), G(290, 148, 1.02, nibble("think")), arrow(356, 124, 410, 100, "green"), arrow(356, 162, 410, 186, "red"), G(456, 98, .88, tray()), G(456, 180, .84, bin_()), T(508, 106, "not junk", 22, True, TONES["green"][3], "start"), T(508, 190, "junk", 22, True, TONES["red"][3], "start"))
    s.add(bubble(34, 330, 164, 84, ["A story about", "a lost owl"], "none", "purple", 21), arrow(208, 372, 240, 372, "purple"), G(300, 380, 1.02, nibble()), arrow(362, 372, 398, 372, "purple"))
    s.add(G(508, 376, 1.24, openbook(G(-38, -2, .44, owl()))), spark(410, 324), spark(602, 316, 1.2), spark(596, 440, .8))
    s.save("s2-sort-or-make-2.svg")


def draw():
    rules(); ways(); network(); sort_or_make()


def section_picture(add):
    s = Sheet("Rule cards with IF, THEN and ELSE beside a glowing network of linked dots", "purple", (W, H))
    for k, (t, tone) in enumerate((("IF open", "blue"), ("THEN 9", "green"), ("ELSE ask", "amber"))):
        s.add(G(112, 84 + k * 86, 1, card(-84, -34, 168, 68, 16) + pill(0, 0, t, tone, 25, 146, 48), (-3, 2, -2)[k]))
    xs, ys = (262, 344, 426), ([96, 170, 244], [60, 134, 208, 282], [130, 212])
    for a, b in ((0, 1), (1, 2)):
        for i, y in enumerate(ys[a]):
            for j, z in enumerate(ys[b]):
                on = (a, i, j) in ((0, 1, 1), (1, 1, 0)); s.add(L(f"M{xs[a]} {y}L{xs[b]} {z}", "#f59e0b" if on else "#a99ad0", 6 if on else 2))
    for k, col in enumerate((("#a8cdff", "#2360d8"), ("#cdb8ff", "#6d35d9"), ("#a5e8bd", "#15803d"))):
        for i, y in enumerate(ys[k]):
            s.add((C(xs[k], y, 38, halo("#ffc23c", .9)) if (k, i) in ((0, 1), (1, 1), (2, 0)) else "") + SH(C(xs[k], y, 22, rad("#ffffff", *col), "#ffffff", 3)))
    add(2, "section-2-types-of-ai-2.svg", s)
