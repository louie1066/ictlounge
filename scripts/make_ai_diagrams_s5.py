"""AI course, Section 5 pictures: the parts of a picture prompt, a web page and choosing a result. See make_ai_diagrams.py."""
from make_ai_diagrams import Art, H, W, AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, WHITE

NIGHT = ("#1e2a5a", "#1d4ed8")


def owl(a, x, y, s=1.0):
    a.raw(f'<g transform="translate({x} {y}) scale({s})">')
    a.poly([(-42, -52), (-44, -96), (-12, -68)], AMBER); a.poly([(42, -52), (44, -96), (12, -68)], AMBER)
    a.circle(0, -10, 56, AMBER)
    a.circle(-21, -28, 19, WHITE); a.circle(21, -28, 19, WHITE)
    a.circle(-21, -28, 8, (INK, INK), 1); a.circle(21, -28, 8, (INK, INK), 1)
    a.poly([(-9, -12), (9, -12), (0, 6)], RED)
    a.raw("</g>")


def picture_parts():
    a = Art("A picture of an owl at night with labels for subject, place, light, style, mood and view")
    a.rect(190, 90, 260, 300, NIGHT, 14, 3)
    a.circle(408, 134, 22, AMBER)
    for x, y in ((220, 118), (262, 160), (340, 112), (420, 214), (214, 230)):
        a.circle(x, y, 3, WHITE, 1)
    a.rect(192, 330, 256, 58, GREY, 4)
    for k, c in enumerate((RED, GREEN, BLUE, PURPLE, RED, GREEN, BLUE, PURPLE)):
        a.rect(204 + k * 29, 340, 22, 42, c, 3, 2)
    owl(a, 320, 276, 1.0)
    for x, y, title, eg, col in ((14, 54, "Subject", "an owl", AMBER), (14, 194, "Place", "library", GREEN), (14, 334, "Light", "night", BLUE),
                                 (476, 54, "Style", "cartoon", PURPLE), (476, 194, "Mood", "calm", RED), (476, 334, "View", "close up", GREY)):
        a.rect(x, y, 150, 86, col, 12)
        a.text(x + 75, y + 37, title, 23, True); a.text(x + 75, y + 68, eg, 20)
    a.text(320, 46, "One picture, six choices", 24, True)
    a.text(320, 440, "Draw an owl in a library at night", 21)
    a.save("s5-picture-parts.svg")


def web_page():
    a = Art("A simple web page with a title, a list of facts and a button")
    a.window(30, 30, 380, 420, 36)
    a.text(220, 116, "Bees", 34, True, fill="#1f5f9e")
    for i in range(3):
        y = 170 + i * 52
        a.circle(70, y, 7, (INK, INK), 1)
        a.path(f"M92 {y}H{370 - i * 34}", GREY[1], sw=10)
    a.rect(120, 350, 200, 58, BLUE, 12); a.text(220, 387, "Join us", 23, True)
    for y, t, col in ((100, "Title", AMBER), (222, "Facts", GREEN), (379, "Button", PURPLE)):
        a.rect(470, y - 28, 150, 56, col, 12); a.text(545, y + 8, t, 23, True)
    a.line("M466 100H274"); a.line("M466 222H388"); a.line("M466 379H330")
    a.save("s5-web-page.svg")


def choose():
    a = Art("Show a scene with a picture, compare with a table, set a mood with a tune and practise with flash cards")
    a.text(172, 38, "The job", 24, True); a.text(490, 38, "The result", 24, True)
    jobs = (("Show a scene", "Picture", BLUE), ("Compare things", "Table", GREEN), ("Set a mood", "Tune", PURPLE), ("Practise words", "Flash cards", AMBER))
    for i, (job, result, col) in enumerate(jobs):
        y = 58 + i * 102
        a.rect(20, y, 270, 86, col, 14); a.text(155, y + 51, job, 23, True)
        a.line(f"M298 {y + 43}H350")
        a.rect(360, y, 260, 86, WHITE, 14)
        a.text(504, y + 51, result, 22, True)
    a.poly([(378, 124), (400, 90), (418, 124)], GREEN); a.circle(416, 86, 8, AMBER, 2)
    for r in range(3):
        for c in range(2):
            a.rect(376 + c * 24, 176 + r * 18, 24, 18, WHITE, 0, 2)
    a.circle(384, 332, 9, PURPLE); a.circle(414, 324, 9, PURPLE); a.path("M393 332V294L423 286V324", PURPLE[1], sw=4)
    a.rect(382, 374, 40, 30, AMBER, 4, 2); a.rect(372, 386, 40, 30, WHITE, 4, 2)
    a.save("s5-choose-output.svg")


def draw():
    picture_parts(); web_page(); choose()


def section_picture(add):
    s = Art("A picture, a web page and a musical note made from prompts", (W, H))
    s.rect(24, 30, 200, 150, NIGHT, 12)
    owl(s, 124, 126, 0.75)
    y = s.window(250, 30, 206, 170, 26)
    s.path("M272 84H390", BLUE[1], sw=12)
    for k in range(3):
        s.path(f"M272 {112 + k * 20}H{430 - k * 22}", GREY[1], sw=7)
    s.rect(272, 170, 76, 18, GREEN, 5, 2)
    s.circle(74, 292, 17, PURPLE); s.circle(134, 278, 17, PURPLE); s.path("M91 292V222L151 208V278", PURPLE[1], sw=7)
    s.nibble(266, 212, 1.15)
    add(5, "section-5-pictures-pages-sound.svg", s)
