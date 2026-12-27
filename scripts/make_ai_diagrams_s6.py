"""AI course, Section 6 pictures: study partner or ghostwriter, and testing yourself. See make_ai_diagrams.py."""
from make_ai_diagrams import Art, H, W, AMBER, BLUE, GREEN, GREY, INK, PURPLE, RED, WHITE


def person(a, x, y, col):
    a.circle(x, y, 24, col)
    a.path(f"M{x - 38} {y + 76}q0 -46 38 -46t38 46z", col[1], col[0], 3)


def partner():
    a = Art("A study partner helps a learner who does the writing, but a ghostwriter writes and the learner only hands it in")
    a.rect(14, 14, 300, 452, GREEN, 14, 3); a.rect(326, 14, 300, 452, RED, 14, 3)
    a.text(164, 52, "Study partner", 25, True); a.text(476, 52, "Ghostwriter", 25, True)
    person(a, 86, 108, BLUE); a.nibble(188, 92, 0.9)
    person(a, 388, 108, BLUE); a.nibble(500, 92, 0.9)
    for x, lines in ((164, ("The AI explains", "and asks questions")), (476, ("The AI writes", "all of it"))):
        a.rect(x - 130, 212, 260, 80, WHITE, 12)
        for i, t in enumerate(lines):
            a.text(x, 245 + i * 28, t, 21)
        a.line(f"M{x} 300V332")
    for x, lines, col in ((164, ("You think and", "you write"), GREEN), (476, ("You only hand", "it in"), RED)):
        a.rect(x - 130, 340, 260, 110, WHITE, 12)
        for i, t in enumerate(lines):
            a.text(x, 390 + i * 30, t, 23, True)
    a.save("s6-study-partner.svg")


def test_yourself():
    a = Art("A loop for revision: read, cover, answer from memory, check and come back another day")
    a.text(320, 40, "Test yourself", 25, True)
    boxes = ((220, 62, "1. Read a little", BLUE), (420, 170, "2. Cover it", PURPLE), (350, 340, "3. Answer", AMBER),
             (90, 340, "4. Check", GREEN), (20, 170, "5. Another day", RED))
    for x, y, t, col in boxes:
        a.rect(x, y, 200, 80, col, 16); a.text(x + 100, y + 49, t, 23, True)
    a.line("M426 104Q508 110 516 162")
    a.line("M532 258Q540 320 490 334")
    a.line("M344 380H298")
    a.line("M160 334Q120 310 118 258")
    a.line("M122 162Q130 110 212 104")
    a.text(320, 232, "from", 21); a.text(320, 260, "memory", 21)
    a.save("s6-test-yourself.svg")


def draw():
    partner(); test_yourself()


def section_picture(add):
    s = Art("An open book and a flash card with a question mark beside Nibble", (W, H))
    s.path("M36 92Q120 62 196 100V292Q120 256 36 286Z", BLUE[1], BLUE[0], 4)
    s.path("M356 92Q272 62 196 100V292Q272 256 356 286Z", BLUE[1], WHITE[0], 4)
    for k in range(4):
        s.path(f"M62 {128 + k * 34}q52 -12 108 8", GREY[1], sw=5)
        s.path(f"M222 {136 + k * 34}q56 -20 108 -8", GREY[1], sw=5)
    s.nibble(356, 180, 1.05)
    s.rect(362, 44, 90, 110, AMBER, 12)
    s.text(407, 122, "?", 64, True)
    add(6, "section-6-ai-for-study.svg", s)
