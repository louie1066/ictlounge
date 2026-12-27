"""Pictures of the AI course, Section 9: Privacy, Law and Honesty. Run through make_ai_diagrams.py."""
from ai_art_lib import *


def remove_first():
    s = Sheet("A letter with the name and address covered by black bars before it goes to an AI", "green")
    s.add(G(212, 240, 1, card(-188, -218, 376, 436, 14) + P("M-188 -204Q-188 -218 -174 -218H174Q188 -218 188 -204V-196H-188Z", v("#5b9bf0", "#1f55b5")), -1))
    for y, t in ((82, "Dear club,"), (130, "My name is"), (176, "I live at"), (240, "I would like to join"), (272, "your drawing club."), (336, "I can come once"), (368, "a week.")):
        s.add(T(54, y, t, 24, False, INK, "start"))
    s.add(SH(R(184, 106, 178, 34, v("#2b3850", "#0f172a"), 5)), SH(R(150, 152, 220, 34, v("#2b3850", "#0f172a"), 5)), G(382, 196, 1.2, G(0, 0, 1, SH(R(-14, -16, 28, 66, v("#3b4a63", "#141c2b"), 6) + P("M-9 -16L-5 -32H5L9 -16Z", "#8391a8") + R(-14, 0, 28, 10, "#5b9bf0")), -38)), L("M54 412q14 -22 26 -4t24 -4t22 2", "#8391a8", 3.5))
    s.add(arrow(412, 288, 452, 288, "green", 10), G(536, 288, 1.36, nibble()), G(536, 98, .92, shield(G(0, -2, .86, lock()))), card(436, 374, 196, 78), T(534, 406, "Private bits", 22), T(534, 434, "stay out", 22))
    s.save("s9-remove-first-2.svg")


def own_words():
    s = Sheet("Four steps to use your own words: read, hide, say it and check")
    s.add(pill(320, 32, "In your own words", "purple", 25))
    say = G(-16, 6, .62, face(learner(), 46, "green")) + G(0, 0, 1, bubble(6, -34, 34, 28, [], "left", f="#15803d")) + lines(13, -25, (20, 14), 9, "#ffffff", 4)
    say = G(-2, 2, .8, say)
    rows(s, ((openbook(), .5, "Read", "until you understand it", "blue"), (book("#6d35d9", G(2, -8, .55, eyeoff())), .9, "Hide", "close or cover the text", "purple"), (say, .94, "Say it", "the way you would to a friend", "green"), (clipboard(), .8, "Check", "facts, and say what helped", "amber")), 58, 90, 14)
    s.save("s9-own-words-2.svg")


def get_help():
    s = Sheet("Three things to do: tell an adult you trust, keep the messages and report it", "blue")
    s.add(pill(320, 38, "It is not your fault", "blue", 26))
    shot = G(0, 0, .8, phone(R(-34, -52, 52, 26, "#ffcfcf", 8) + R(-14, -18, 50, 22, "#cfe1ff", 8) + R(-34, 12, 58, 26, "#ffcfcf", 8) + lines(-28, -39, (38,), 9, "#c92a2a", 4) + lines(-8, -7, (36,), 9, "#2360d8", 4) + lines(-28, 25, (44,), 9, "#c92a2a", 4), 88, 150))
    for i, (tone, a, b, c, art) in enumerate((("green", "Tell", "an adult", "you trust", clip("", R(-94, -92, 188, 164, "#fff"), G(-34, -10, .84, bust("b", "grey", "short", "#0f766e")) + G(42, 20, .66, learner("worry")))), ("blue", "Keep", "messages", "and dates", G(-24, -6, 1, shot) + G(44, 34, .98, folder())), ("amber", "Report", "to the app", "or website", G(-6, 14, 1, laptop(lines(-56, -36, (60, 44), 16, "#b6c2d4", 7) + pill(0, 22, "Report", "red", 17, 84, 30))) + G(50, -46, 1.05, flag())))):
        x = 16 + i * 206
        s.add(panel(x, 72, 196, 392, tone), G(x + 98, 194, .86 if i == 2 else 1, art), num(x + 26, 98, i + 1, tone, 18), pill(x + 98, 322, a, tone, 27, 150, 50), T(x + 98, 390, b, 22, False), T(x + 98, 420, c, 22, False))
    s.save("s9-get-help-2.svg")


def draw():
    remove_first(); own_words(); get_help()


def section_picture(add):
    from make_ai_diagrams_s8 import balance
    s = Sheet("A shield with a lock, a page with a copyright sign and a level balance", "amber", (W, H))
    s.add(C(140, 170, 150, halo("#ffffff", 1)), G(140, 176, 2.15, shield(G(0, -4, .98, lock()))), G(306, 90, 1.3, paper(art=C(0, 2, 23, "none", "#6d35d9", 5) + T(0, 13, "C", 32, True, "#6d35d9")), 5), G(366, 224, .88, balance(0, G(0, 0, .5, book("#2360d8")), G(0, 0, .5, paper()))), spark(248, 40), spark(442, 74, 1.2), spark(40, 60))
    add(9, "section-9-privacy-law-2.svg", s)
