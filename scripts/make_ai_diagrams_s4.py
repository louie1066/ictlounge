"""Pictures of the AI course, Section 4: Good Prompts. Run through make_ai_diagrams.py."""
from ai_art_lib import *


def weak_strong():
    s = Sheet("A one-word prompt gets a question back, but a clear prompt with details gets a useful list")
    s.add(panel(16, 16, 298, 448, "red"), panel(326, 16, 298, 448, "green"), pill(165, 46, "Weak prompt", "red", 22), pill(475, 46, "Strong prompt", "green", 22))
    s.add(G(66, 148, .6, face(theo("worry"), 62, "red")), bubble(118, 96, 176, 100, ["bees"], "left", size=26, bold=True), arrow(165, 208, 165, 236, "red"), G(165, 296, .84, nibble("oops")), C(222, 262, 5, "#c92a2a"), C(236, 248, 8, "#c92a2a"), bubble(38, 364, 254, 82, ["What would you", "like to know?"], "none", "red", 21))
    s.add(G(372, 148, .6, face(theo(), 62, "green")), bubble(422, 84, 188, 124, ["3 facts about", "bees for a", "9 year old,", "as a list"], "left", size=20, bold=True), arrow(475, 214, 475, 238, "green"), G(475, 296, .84, nibble()), spark(412, 272), spark(540, 262, 1.2), card(346, 354, 258, 98))
    for k, w in enumerate((130, 104, 118)):
        s.add(G(368, 376 + k * 27, .5, tick(20)), lines(390, 376 + k * 27, (w,), 14, "#9fb0c8", 8))
    s.add(G(564, 406, .9, bee()))
    s.save("s4-weak-strong-2.svg")


def recipe():
    s = Sheet("Six parts of a prompt, like a recipe card: task, topic, audience, format, length and tone", "amber")
    s.add(card(24, 16, 592, 448, 22), pill(320, 44, "The prompt recipe", "amber", 24), G(76, 46, .5, nibble("happy", P("M-26 -48Q-44 -52 -38 -70Q-32 -82 -18 -78Q-8 -94 8 -82Q24 -92 32 -76Q46 -66 28 -48Z", v("#ffffff", "#dfe6f0"), "#8391a8", 3))))
    items = (("Task", "Explain", pencil(), "blue"), ("Topic", "the water cycle", drop(), "green"), ("Audience", "for a 10 year old", face(girl(), 30, "amber"), "amber"), ("Format", "as a list", clipboard(), "purple"), ("Length", "with 4 facts", SH(R(-34, -11, 68, 22, v("#ffd76a", "#e09112"), 3)) + L("M-24 -10v9M-12 -10v13M0 -10v9M12 -10v13M24 -10v9", "#5b3504", 2.6), "red"), ("Tone", "in a friendly way", L("M-14 -4v0M14 -4v0", INK, 1) + SH(C(0, 0, 29, rad("#fff3b0", "#ffd34d", "#f0a412"))) + C(-10, -7, 4, INK) + C(10, -7, 4, INK) + L("M-14 7Q0 21 14 7", INK, 4), "teal"))
    for i, (a, b, art, tone) in enumerate(items):
        y = 82 + i * 63; c = TONES[tone]
        s.add(SH(R(42, y, 556, 55, h(c[1], c[0]), 16)), P(f"M42 {y + 16}Q42 {y} 58 {y}H64V{y + 55}H58Q42 {y + 55} 42 {y + 39}Z", c[2]), G(100, y + 27, .66, art), T(138, y + 36, a, 24, True, c[3], "start"), card(286, y + 7, 300, 41, 20), T(436, y + 35, b, 21, False))
    s.save("s4-prompt-recipe-2.svg")


def turns():
    s = Sheet("A loop: send a prompt, read the reply, say what to change and get a better reply", "blue")
    ring(s, ((G(0, 0, 1, bubble(-32, -22, 64, 40, ["Hi"], "left", size=22, bold=True, f="#dbe8ff")), 1, "Send a prompt", "blue"), (paper((46, 38, 44, 28)) + G(16, 14, .62, magnifier()), .82, "Read the reply", "green"),
             (paper() + G(12, 8, .82, pencil()), .82, "Say what to change", "amber"), (star(32), 1.05, "Get a better reply", "purple")), 208, 146, 320, 222, 54, G(320, 222, .98, nibble()) + spark(254, 176) + spark(386, 262))
    s.save("s4-improve-in-turns-2.svg")


def draw():
    weak_strong(); recipe(); turns()


def section_picture(add):
    s = Sheet("A prompt card with five ticked parts and an arrow to Nibble", "green", (W, H))
    s.add(G(136, 172, 1, card(-112, -150, 224, 300, 18), -2), G(136, 172, 1, T(0, -108, "My prompt", 27) + L("M-86 -90H86", "#15803d", 4) + "".join(G(-76, -58 + k * 44, .8, tick(18)) + T(-48, -50 + k * 44, t, 24, False, INK, "start") for k, t in enumerate(("Task", "Topic", "Audience", "Format", "Length"))), -2),
          G(232, 292, 1.35, pencil()), arrow(262, 164, 308, 164, "green", 10), G(388, 176, 1.35, nibble()), spark(322, 82, 1.2), spark(450, 74), spark(448, 268, .8))
    add(4, "section-4-good-prompts-2.svg", s)
