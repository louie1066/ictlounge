"""Pictures of the AI course, Section 5: Pictures, Pages and Sound. Run through make_ai_diagrams.py."""
from ai_art_lib import *


def night(w, hh, k=1):
    """An owl on a pile of books in a library at night, w x hh, centred on 0,0."""
    r = random.Random(8)
    a = R(-w / 2, -hh / 2, w, hh, v("#0f1f4d", "#27408b")) + "".join(shelf(-w / 2 - 4, -hh / 2 + y * k, w + 8, y, 46) for y in (70, 146)) + R(-w / 2, -hh / 2, w, hh, "#0d1a42", e=' opacity=".58"')
    a += R(-46 * k, -hh / 2 + 14 * k, 92 * k, 104 * k, v("#1a2f73", "#4465c4"), 46 * k, "#c08a55", 6) + "".join(C(r.uniform(-34, 34) * k, -hh / 2 + r.uniform(30, 100) * k, 1.6, "#ffffff") for _ in range(12)) + G(16 * k, -hh / 2 + 48 * k, .72 * k, moon())
    a += E(0, hh / 2 - 66 * k, 120 * k, 74 * k, halo("#ffd98a", .55)) + R(-w / 2, hh / 2 - 26 * k, w, 26 * k, v("#a06d3c", "#6d4522"))
    a += G(0, hh / 2 - 34 * k, k, SH(R(-52, -8, 104, 15, v("#ef7b6b", "#b9382a"), 3) + R(-44, -22, 90, 14, v("#5fc9c0", "#14867c"), 3))) + G(0, hh / 2 - 122 * k, k, owl())
    return clip("", R(-w / 2, -hh / 2, w, hh, "#fff", 14), a)


def picture_parts():
    s = Sheet("An owl picture with labels for subject, place, light, style, mood and view")
    s.add(pill(320, 32, "One picture, six choices", "blue", 23), G(320, 230, 1, card(-134, -166, 268, 332, 20) + night(248, 312, 1.12)))
    for x, y, a, b, tone, tx, ty in ((94, 104, "Light", "night", "blue", 318, 112), (94, 230, "Place", "library", "green", 222, 214), (94, 356, "Subject", "an owl", "amber", 286, 306), (546, 104, "Style", "cartoon", "purple", 362, 196), (546, 230, "Mood", "calm", "red", 374, 262), (546, 356, "View", "close up", "teal", 366, 340)):
        side = 1 if x < 320 else -1
        s.add(L(f"M{x + side * 74} {y}L{tx} {ty}", "#ffffff", 7), L(f"M{x + side * 74} {y}L{tx} {ty}", TONES[tone][2], 3.5), C(tx, ty, 7, TONES[tone][2], "#ffffff", 3), panel(x - 78, y - 44, 156, 88, tone, 16), T(x, y - 6, a, 23, True, TONES[tone][3]), T(x, y + 24, b, 21, False))
    s.add(card(96, 418, 448, 46, 23), T(320, 448, '"Draw an owl in a library at night"', 21))
    s.save("s5-picture-parts-2.svg")


def web_page():
    s = Sheet("A simple web page: a big title at the top, a list of facts and a button")
    comb = "".join(P(f"M{x} {y - 22}l19 11v22l-19 11l-19 -11v-22Z", c, "#ffffff", 2.5) for x, y, c in ((60, 92, "#ffd34d"), (98, 92, "#f5b431"), (79, 125, "#ffe28a"), (117, 125, "#ffd34d"), (136, 92, "#ffe28a")))
    s.add(browser(24, 24, 412, 432, clip("", P("M24 54H436V444Q436 456 424 456H36Q24 456 24 444Z", "#fff"), R(24, 54, 412, 112, h("#ffe9a8", "#fff6da")) + comb)))
    s.add(T(232, 126, "Bees", 46, True, "#85390a"), G(364, 112, 1.25, bee()), L("M404 82q14 -14 24 -6", "#b45309", 3, ' stroke-dasharray="2 8"'))
    for k, t in enumerate(("They visit flowers.", "They live in a hive.", "They make honey.")):
        s.add(C(60, 206 + k * 44, 7, "#b45309"), T(80, 213 + k * 44, t, 22, False, INK, "start"))
    s.add(pill(160, 396, "Join us", "blue", 25, 210, 58), G(368, 318, .95, SH(P("M-24 26Q-42 -26 0 -40Q42 -26 24 26Z", v("#ffd76a", "#dd8d10"))) + L("M-29 -8H29M-30 8H30M-20 -24H20", "#9a5a06", 3.5) + E(0, 14, 8, 10, "#5b3504") + R(-34, 24, 68, 9, "#8a5a30", 3)))
    for y, t, b, tone, x in ((116, "Title", "Says the topic", "amber", 300), (250, "Facts", "In a list", "green", 304), (396, "Button", "Something to do", "purple", 272)):
        s.add(panel(456, y - 42, 170, 84, tone, 16), T(541, y - 4, t, 24, True, TONES[tone][3]), T(541, y + 24, b, 20, False), arrow(456, y, x + 116 if y == 116 else x, y, tone) if y != 116 else arrow(456, y, 418, y, tone))
    s.save("s5-web-page-2.svg")


def choose_output():
    s = Sheet("Four jobs matched to four results: picture, table, tune and flash cards")
    s.add(pill(158, 34, "The job", "blue", 23), pill(474, 34, "The result", "green", 23))
    for i, (a, b, l, r, k, tone) in enumerate((("Show a scene", "Picture", eyeoff().split('<path d="M-28 24')[0], scene(88, 60), .95, "blue"), ("Compare things", "Table", G(-15, 3, .55, apple()) + G(16, 3, .55, apple(("#a9e58f", "#3d9a35"))), grid(), 1.02, "green"),
                                             ("Set a mood", "Tune", SH(C(0, 0, 29, rad("#fff3b0", "#ffd34d", "#f0a412"))) + C(-10, -7, 4, INK) + C(10, -7, 4, INK) + L("M-14 7Q0 21 14 7", INK, 4), note(), .95, "purple"), ("Practise words", "Flash cards", bulb(), cards(), 1.05, "amber"))):
        y = 66 + i * 101
        s.add(panel(16, y, 284, 90, tone, 18), G(64, y + 46, .84, l), T(104, y + 53, a, 23, True, TONES[tone][3], "start"), arrow(308, y + 45, 344, y + 45, tone), card(352, y, 272, 90, 18), G(410, y + 45, k, r), T(470, y + 53, b, 23, True, INK, "start"))
    s.save("s5-choose-output-2.svg")


def draw():
    picture_parts(); web_page(); choose_output()


def section_picture(add):
    s = Sheet("An owl picture, a web page and a music note with Nibble in front", "purple", (W, H))
    s.add(G(122, 132, 1, card(-98, -112, 196, 224, 16) + night(180, 208, .82), -3), G(346, 92, 1, browser(-108, -72, 216, 144, R(-92, -28, 86, 60, "#ffe9a8", 6) + G(-50, 2, .8, bee()) + R(6, -28, 84, 12, "#2360d8", 6) + lines(10, 0, (76, 60, 70), 16, "#b6c2d4", 7) + pill(-50, 52, "Join", "green", 15, 70, 24)), 2),
          G(286, 252, 1.45, note()), G(400, 246, 1.25, nibble()), spark(236, 196, 1.2), spark(462, 178), spark(204, 296))
    add(5, "section-5-pictures-pages-sound-2.svg", s)
