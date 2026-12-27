"""Pictures of the AI course, Section 6: AI for Study. Run through make_ai_diagrams.py."""
from ai_art_lib import *


def partner():
    s = Sheet("A study partner explains and asks while the learner writes, a ghostwriter does all the writing")
    s.add(panel(16, 16, 298, 448, "green"), panel(326, 16, 298, 448, "red"), pill(165, 46, "Study partner", "green", 22), pill(475, 46, "Ghostwriter", "red", 22))
    s.add(clip("", R(16, 70, 298, 178, "#fff"), G(94, 158, .92, learner())), table_top(28, 246, 274), G(240, 188, .82, nibble()), bubble(166, 76, 136, 44, ["Why is that?"], "down", size=19, bold=True), G(150, 232, 1, P("M-46 14L-34 -10H40L50 14Z", "#ffffff", "#9fb0c8", 2) + L("M-28 -2H20M-32 6H10", "#2360d8", 3)), G(172, 216, .72, pencil(), 90))
    s.add(clip("", R(326, 70, 298, 178, "#fff"), G(404, 158, .92, learner("calm"))), table_top(338, 246, 274), G(550, 188, .82, nibble("think")), G(474, 214, .62, paper()), G(506, 206, .62, pencil(), 90))
    for x, tone, a, b, good in ((165, "green", ("The AI explains", "and asks questions"), ("You think", "and you write"), True), (475, "red", ("The AI writes", "all of it"), ("You only", "hand it in"), False)):
        s.add(card(x - 131, 272, 262, 74), T(x, 302, a[0], 21, False), T(x, 330, a[1], 21, False), arrow(x, 350, x, 374, tone), SH(R(x - 131, 380, 262, 74, v(*TONES[tone][2:4]), 14)), G(x - 96, 417, 1, tick(20) if good else cross(20)), T(x + 22, 411, b[0], 22, True, "#fff"), T(x + 22, 438, b[1], 22, True, "#fff"))
    s.save("s6-study-partner-2.svg")


def test_yourself():
    s = Sheet("A loop for revision: read a little, cover it, answer, check and come back another day", "green")
    ring(s, ((openbook(), .56, "Read a little", "blue"), (book("#6d35d9", eyeoff().join(('<g transform="translate(2 -8) scale(.55)">', "</g>"))), 1.02, "Cover it", "purple"), (paper((46, 38, 44, 28)) + G(14, 10, .8, pencil()), .78, "Answer", "amber"),
             (clipboard(), .88, "Check", "green"), (calendar("17"), 1, "Another day", "red")), 216, 176, 320, 238, 48, G(320, 226, 1.06, nibble()) + T(320, 308, "from memory", 21))
    s.save("s6-test-yourself-2.svg")


def draw():
    partner(); test_yourself()


def section_picture(add):
    s = Sheet("An open book on a desk with a question mark, flash cards and Nibble beside it", "green", (W, H))
    s.add(shelf(24, 78, 200, 12), table_top(0, 276, 480), R(0, 290, 480, 50, v("#c08a55", "#8a5a30")), G(170, 196, 1.72, openbook()), G(388, 208, 1.2, nibble()), G(276, 74, 1.15, ask()), G(388, 84, 1.25, cards()), G(286, 262, 1, pencil(), 45), spark(338, 128, 1.1), spark(462, 118))
    add(6, "section-6-ai-for-study-2.svg", s)
