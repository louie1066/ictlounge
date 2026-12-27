"""Pictures of the AI course, Section 7: AI in the Wider World. Run through make_ai_diagrams.py."""
from make_ai_diagrams import Art, H, W, AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE


def wider():
    a = Art("Four places AI is used: a hospital X-ray, a car on a road, a video with captions and a field of crops")
    for x, y, col in ((14, 14, BLUE), (326, 14, AMBER), (14, 246, PURPLE), (326, 246, GREEN)):
        a.rect(x, y, 300, 220, col, 14, 3)
    # X-ray
    a.rect(100, 30, 128, 148, GREY, 8)
    a.path("M164 46V164", "#475569", sw=9)
    for k in range(4):
        y = 62 + k * 24
        a.path(f"M164 {y}q-34 -4 -46 18M164 {y}q34 -4 46 18", "#475569", sw=5)
    a.circle(192, 108, 18, ("none", RED[1]), 4)
    a.text(164, 216, "Health", 22, True)
    # car
    a.path("M350 160H600", LINE, sw=6)
    a.poly([(392, 132), (420, 132), (444, 96), (510, 96), (540, 132), (568, 138), (568, 156), (392, 156)], WHITE, 4)
    a.circle(424, 156, 16, GREY, 5); a.circle(534, 156, 16, GREY, 5)
    a.path("M522 80q20 -10 34 6M532 62q34 -14 56 16", AMBER[1], sw=5)
    a.text(476, 216, "Transport", 22, True)
    # captions
    a.rect(54, 262, 220, 142, WHITE, 10)
    a.poly([(144, 292), (144, 342), (190, 317)], PURPLE, 3)
    a.rect(70, 364, 188, 30, GREY, 6); a.text(164, 386, "Welcome, all", 19)
    a.text(164, 448, "Captions", 22, True)
    # field
    for k in range(3):
        y = 300 + k * 44
        a.path(f"M346 {y + 14}H606", AMBER[1], sw=5)
        for i in range(6):
            x = 366 + i * 44
            a.path(f"M{x} {y + 12}v-20M{x} {y - 2}q-12 -2 -14 -14M{x} {y - 2}q12 -2 14 -14", GREEN[1], sw=4)
    a.text(476, 448, "Farming", 22, True)
    a.save("s7-wider-world.svg")


def recommend():
    a = Art("What you and many others watched goes into software that finds patterns, and a suggestion comes out")
    for y, col, t in ((30, BLUE, "What you watched"), (130, PURPLE, "What many others watched")):
        a.rect(40, y, 560, 70, col, 12)
        a.text(320, y + 43, t, 23, True)
    a.line("M230 206V236"); a.line("M410 206V236")
    a.rect(170, 246, 300, 70, AMBER, 35); a.text(320, 289, "Finds patterns", 23, True)
    a.line("M320 322V360")
    a.rect(90, 370, 460, 84, GREEN, 14)
    a.text(320, 404, "You might also like:", 21)
    a.text(320, 436, "a film about bees", 23, True)
    a.save("s7-recommend.svg")


def balance():
    a = Art("A balance scale: benefits such as time saved and wider access, and costs such as electricity, water and mistakes")
    a.text(320, 46, "Is this use worth it?", 26, True)
    a.path("M320 110V400", LINE, sw=10); a.rect(240, 400, 160, 24, GREY, 8)
    a.path("M130 110H510", LINE, sw=8); a.circle(320, 110, 14, AMBER)
    for cx, col, head, items in ((150, GREEN, "Benefits", ("Time saved", "Easier access", "New ideas")),
                                 (490, RED, "Costs and risks", ("Electricity", "Water", "Mistakes"))):
        a.path(f"M{cx - 20} 110L{cx - 116} 170M{cx - 20} 110L{cx + 76} 170", LINE, sw=3)
        a.rect(cx - 124, 170, 248, 204, col, 14)
        a.text(cx, 206, head, 23, True)
        for i, t in enumerate(items):
            a.rect(cx - 104, 224 + i * 48, 208, 38, WHITE, 8)
            a.text(cx, 250 + i * 48, t, 20)
    a.text(320, 456, "Weigh both sides", 20)
    a.save("s7-benefit-risk.svg")


def draw():
    wider(); recommend(); balance()


def section_picture(add):
    s = Art("A globe with a heart, a bus and a leaf around it, showing AI used in many places", (W, H))
    s.circle(240, 170, 92, BLUE, 5)
    s.path("M148 170H332M240 78V262M164 118q76 34 152 0M164 222q76 -34 152 0", BLUE[1], sw=3)
    s.path("M240 78q-80 92 0 184q80 -92 0 -184", BLUE[1], sw=3)
    s.rect(26, 30, 100, 90, RED, 16); s.path("M76 100q-34 -22 -34 -42a17 17 0 0 1 34 -6a17 17 0 0 1 34 6q0 20 -34 42Z", RED[1], "#ffffff", 4)
    s.rect(354, 30, 100, 90, AMBER, 16); s.rect(370, 50, 68, 44, WHITE, 8); s.path("M370 70h68M404 50v20", AMBER[1]); s.circle(386, 98, 7, GREY); s.circle(422, 98, 7, GREY)
    s.rect(26, 220, 100, 90, GREEN, 16); s.path("M48 292q0 -54 58 -56q4 56 -58 56ZM48 292l34 -32", GREEN[1], "none", 5)
    s.nibble(362, 214, 0.95)
    add(7, "section-7-wider-world.svg", s)
