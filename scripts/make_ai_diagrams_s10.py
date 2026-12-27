"""Pictures of the AI course, Section 10: Build with AI. Run through make_ai_diagrams.py."""
from ai_art_lib import *
from make_ai_diagrams_s2 import fork

CODE = R(-71, -53, 142, 96, v("#1d2b47", "#0f1a2e"), 4) + "".join(R(x, y, w, 8, c, 4) for x, y, w, c in ((-60, -42, 46, "#c49bff"), (-8, -42, 40, "#7fd3ff"), (-48, -24, 34, "#7ee2a0"), (-8, -24, 58, "#ffd06a"), (-48, -6, 72, "#7fd3ff"), (-60, 12, 54, "#c49bff"), (0, 12, 34, "#ff9d8f"), (-48, 28, 40, "#7ee2a0")))


def plan():
    s = Sheet("A project loop: problem, plan, build, test and improve, then round again", "purple")
    ring(s, ((ask("blue"), 1.12, "Problem", "blue"), (clipboard(), .88, "Plan", "purple"), (G(-11, 6, .82, gear(24)) + G(12, -4, .92, wrench()), .92, "Build", "amber"), (play("green"), 1.1, "Test", "green"), (up(), .98, "Improve", "red")), 216, 176, 320, 238, 48, G(320, 216, 1.06, nibble()) + T(320, 300, "Then go round", 20) + T(320, 324, "again", 20))
    s.save("s10-plan-2.svg")


def branch():
    fork("s10-if-2.svg", "Python checks whether open is in the message and prints one of two answers", '"When do you open?"', 'if "open" in msg:', "", ("print", "We open at 9."), ("else: print", "Ask at the desk."), "Only one of the two answers runs", True)


def dictionary():
    s = Sheet("Words and the words that can follow: the to cat or dog, cat to sat or ran, dog to ran", "blue")
    s.add(pill(116, 38, "Look up", "blue", 23), pill(432, 38, "Possible next words", "green", 23))
    sat, ran = G(0, 0, 1, cat()) + R(-26, 22, 52, 8, "#b98250", 4), G(12, 0, .86, dog()) + L("M-34 -12h9M-38 1h9M-34 14h9", "#2360d8", 4)
    for i, (w, art, nxt) in enumerate((("the", None, (("cat", cat()), ("dog", dog()))), ("cat", cat(), (("sat", sat), ("ran", G(12, 0, .86, cat()) + L("M-34 -12h9M-38 1h9M-34 14h9", "#2360d8", 4)))), ("dog", dog(), (("ran", ran),)))):
        y = 76 + i * 112
        s.add(panel(16, y, 608, 100, "grey", 20), SH(R(32, y + 16, 172, 68, v("#3f7be8", "#17409c"), 16)), (G(74, y + 52, .82, art) + T(140, y + 60, w, 28, True, "#fff")) if art else T(118, y + 60, w, 30, True, "#fff"), arrow(214, y + 50, 256, y + 50, "blue", 9))
        for k, (t, a) in enumerate(nxt):
            s.add(SH(R(268 + k * 176, y + 16, 164, 68, "#ffffff", 16, "#15803d", 3)), G(312 + k * 176, y + 50, .8, a), T(378 + k * 176, y + 59, t, 26, True, TONES["green"][3]))
    s.add(card(70, 418, 500, 46, 23), T(320, 448, "Pick one, add it, then look that up", 22))
    s.save("s10-dictionary-2.svg")


def loop():
    s = Sheet("Four steps in a loop: ask, read, test and fix", "blue")
    ring(s, ((nibble(), .72, "Ask", "blue"), (paper(art=R(-26, -18, 34, 6, "#6d35d9", 3) + R(-18, -4, 40, 6, "#2360d8", 3) + R(-18, 10, 30, 6, "#15803d", 3) + R(-26, 24, 36, 6, "#b45309", 3)) + G(14, 10, .66, magnifier()), .86, "Read", "purple"), (play("amber"), 1.15, "Test", "amber"), (wrench(), 1.12, "Fix", "green")), 212, 150, 320, 222, 54, G(320, 234, 1.02, laptop(CODE)), 22)
    s.save("s10-code-loop-2.svg")


def draw():
    plan(); branch(); dictionary(); loop()


def section_picture(add):
    s = Sheet("A laptop with coloured code, two gears, a wrench and Nibble", "blue", (W, H))
    s.add(G(166, 186, 1.48, laptop(CODE)), G(388, 108, 1.42, nibble()), G(368, 268, 1.35, gear()), G(434, 238, .86, gear(26, ("#ffd76a", "#dd8d10"))), G(306, 288, 1.15, wrench()), spark(312, 54, 1.2), spark(462, 40), spark(36, 40))
    add(10, "section-10-build-with-ai-2.svg", s)
