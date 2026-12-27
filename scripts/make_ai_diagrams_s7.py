"""Pictures of the AI course, Section 7: AI in the Wider World. Run through make_ai_diagrams.py."""
from ai_art_lib import *


def xray(): return SH(R(-62, -74, 124, 148, v("#1d3557", "#0b1a30"), 10, "#dfe6f0", 5)) + L("M0 -56V58", "#d9ecff", 9, ' opacity=".9"') + "".join(L(f"M-4 {-38 + i * 19}Q{-44 - i} {-44 + i * 19} {-42 + i} {-14 + i * 18}M4 {-38 + i * 19}Q{44 + i} {-44 + i * 19} {42 - i} {-14 + i * 18}", "#a9d2f7", 5, ' opacity=".85"') for i in range(4)) + C(26, 8, 17, "#ffd34d", "#ffc23c", 4, ' fill-opacity=".25"')
def crops(w=250): return "".join(P(f"M{-w / 2 + i * 6} {-14 + i * 20}Q0 {-26 + i * 20} {w / 2 - i * 6} {-14 + i * 20}V{6 + i * 20}H{-w / 2 + i * 6}Z", v("#b98250", "#8a5a30")) + "".join(G(-w / 2 + 22 + k * 34, -26 + i * 20, .5, plant()) for k in range(int(w / 34) - 0)) for i in range(3))


def wider():
    s = Sheet("Four places AI is used: a hospital X-ray, a car on a road, a video with captions and a field of crops")
    for x, y, tone, name in ((16, 16, "blue", "Health"), (326, 16, "amber", "Transport"), (16, 246, "purple", "Captions"), (326, 246, "green", "Farming")):
        s.add(panel(x, y, 298, 218, tone), pill(x + 149, y + 192, name, tone, 21))
    s.add(G(106, 104, 1, xray()), G(228, 116, .72, clip("", R(-80, -80, 160, 165, "#fff"), bust("b", "black", "long", "#ffffff") + L("M-20 58Q-22 84 -4 86M20 58Q22 80 12 84", "#334155", 4) + C(12, 87, 6, "#7c8aa2"))))
    s.add(clip("", R(330, 20, 290, 160, "#fff", 18), R(330, 20, 290, 160, v("#bfe3ff", "#eef8ff")) + C(580, 52, 16, "#ffd34d") + E(400, 132, 110, 34, "#8fd694") + E(560, 134, 120, 40, "#74c67d") + R(330, 128, 290, 60, v("#66738a", "#47536a")) + L("M340 160H620", "#ffffff", 4, ' stroke-dasharray="22 16"')), G(440, 112, 1.05, car()))
    s.add("".join(L(f"M{526 + i * 16} {94 - i * 7}q12 {16 + i * 7} 0 {32 + i * 14}", "#b45309", 5, f' opacity="{1 - i * .25}"') for i in range(3)), G(590, 116, .74, peep("#c92a2a")))
    s.add(G(165, 326, .98, tv(clip("", R(-91, -53, 182, 106, "#fff", 5), R(-91, -53, 182, 106, v("#d9ccff", "#b79af0")) + G(0, -4, .74, bust("d", "black", "short", "#0f766e", "talk"))) + R(-74, 24, 148, 26, "#0f172a", 6, e=' opacity=".88"') + T(0, 43, "Welcome, all", 18, True, "#ffffff"), 206, 122)))
    s.add(clip("", R(330, 250, 290, 158, "#fff", 18), R(330, 250, 290, 158, v("#bfe3ff", "#f3fbff")) + C(368, 284, 17, "#ffd34d") + E(430, 352, 130, 30, "#9bdc9f") + E(580, 352, 110, 34, "#7fcf88") + G(475, 358, 1.12, crops(270))), G(520, 294, 1, SH(R(-22, -8, 44, 17, v("#5b6b86", "#1f2937"), 8) + L("M-20 -4L-42 -12M20 -4L42 -12", "#334155", 4) + C(0, 9, 6, "#5b9bf0", "#ffffff", 2)) + E(-42, -15, 18, 3.5, "#7c8aa2") + E(42, -15, 18, 3.5, "#7c8aa2") + P("M-6 14L-26 48H26L6 14Z", "#5b9bf0", e=' opacity=".22"')))
    s.save("s7-wider-world-2.svg")


def recommend():
    s = Sheet("What you watched and what others watched go into a pattern finder, and a film about bees comes out", "purple")
    s.add(panel(16, 16, 298, 160, "blue"), panel(326, 16, 298, 160, "purple"), pill(165, 42, "What you watched", "blue", 21), pill(475, 42, "What others watched", "purple", 20))
    s.add(G(68, 116, .68, face(learner(), 56, "blue")), G(158, 118, 1, scene(82, 58, True)), G(254, 118, 1, R(-41, -29, 82, 58, v("#ffe9a8", "#ffd06a"), 6) + G(4, 0, .72, bee())))
    for i, (t, sk, hr) in enumerate((("#e8772e", "a", "brown"), ("#0f8a80", "c", "black"), ("#2a7de1", "d", "fair"), ("#c92a2a", "b", "black"), ("#6d35d9", "a", "red"))):
        s.add(G(366 + i * 54, 120, 1.15, peep(t, sk, hr)))
    s.add(arrow(200, 180, 252, 222, "blue"), arrow(440, 180, 388, 222, "purple"), SH(R(206, 218, 228, 80, v("#ffb347", "#b45309"), 40, "#ffffff", 4)), G(250, 258, .8, gear(24)), G(281, 274, .5, gear(24)), T(362, 253, "Finds", 22, True, "#ffffff"), T(362, 279, "patterns", 22, True, "#ffffff"), arrow(320, 302, 320, 330, "green"))
    s.add(panel(76, 336, 488, 128, "green"), G(172, 392, .72, tv(R(-91, -53, 182, 106, v("#9fdcff", "#e8f8ff"), 5) + E(0, 50, 90, 16, "#62c46f") + G(-14, -2, 1.15, bee()) + G(56, 28, .9, plant()), 200, 122)), T(268, 386, "You might also like:", 22, False, INK, "start"), T(268, 420, "a film about bees", 26, True, TONES["green"][3], "start"))
    s.save("s7-recommend-2.svg")


def benefit():
    s = Sheet("A balance scale with benefits on one side and costs on the other", "blue")
    s.add(pill(320, 34, "Is this use worth it?", "blue", 24), floor(320, 456, 110), SH(R(311, 92, 18, 340, h("#dfe6f0", "#7c8aa2"), 6) + P("M250 452Q254 424 320 420Q386 424 390 452Z", v("#8391a8", "#475569"))), SH(R(128, 92, 384, 13, v("#dfe6f0", "#7c8aa2"), 6)), SH(C(320, 98, 17, rad("#fff3b0", "#f5b431", "#b86a04"))))
    for x, tone, head, rows_ in ((158, "green", "Benefits", (("Time saved", clock(26)), ("Easier access", face(learner(), 28, "green")), ("New ideas", bulb()))), (482, "red", "Costs and risks", (("Electricity", bolt()), ("Water", drop()), ("Mistakes", cross(26))))):
        s.add(L(f"M{x} 104L{x - 118} 158M{x} 104L{x + 118} 158", "#64748b", 3.5), panel(x - 140, 152, 280, 250, tone, 18), pill(x, 178, head, tone, 21))
        for i, (t, art) in enumerate(rows_):
            s.add(card(x - 124, 204 + i * 62, 248, 54), G(x - 92, 231 + i * 62, .66, art), T(x - 56, 239 + i * 62, t, 22, True, INK, "start"))
        s.add(P(f"M{x - 128} 402H{x + 128}Q{x + 92} 432 {x} 432Q{x - 92} 432 {x - 128} 402Z", v("#ffd76a", "#c9780a")))
    s.save("s7-benefit-risk-2.svg")


def draw():
    wider(); recommend(); benefit()


def section_picture(add):
    s = Sheet("A globe with a heart, a bus, a leaf and Nibble around it", "green", (W, H))
    bus = SH(R(-40, -28, 80, 48, v("#ffd76a", "#e09112"), 8)) + "".join(R(-33 + i * 23, -20, 19, 17, v("#e8f6ff", "#9ccdf5"), 3) for i in range(3)) + R(-40, 4, 80, 5, "#b45309") + "".join(C(x, 21, 9, "#1f2937") + C(x, 21, 4, "#cbd5e1") for x in (-22, 22))
    heart = SH(P("M0 30Q-42 2 -34 -18Q-24 -38 0 -18Q24 -38 34 -18Q42 2 0 30Z", v("#ff8a8a", "#c92a2a"))) + L("M-26 0H-12L-5 -12L4 12L10 0H26", "#ffffff", 4)
    s.add(C(240, 168, 158, halo("#ffffff", 1)), G(240, 168, 1.75, globe()), G(72, 82, 1.2, card(-44, -42, 88, 84, 20) + heart), G(406, 82, 1.2, card(-52, -42, 104, 84, 20) + bus), G(74, 252, 1.2, card(-44, -42, 88, 84, 20) + G(0, 2, 1.1, plant())), G(404, 250, 1.12, nibble()), spark(146, 36), spark(330, 300, 1.2), spark(144, 312, .8))
    add(7, "section-7-wider-world-2.svg", s)
