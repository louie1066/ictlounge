"""Lesson pictures and section picture for AI course, Section 2. See make_ai_diagrams.py."""
from make_ai_diagrams import AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE, Art, H, W


def rules():
    a = Art("A rule bot checks for the word open: yes gives the opening time, no gives the ask at the desk answer")
    a.rect(120, 20, 400, 66, GREY, 14); a.text(320, 60, "\"When do you open?\"", 24, True)
    a.line("M320 92V128")
    a.diamond(320, 196, 150, 62, AMBER); a.text(320, 190, "IF it has the", 20, True); a.text(320, 218, "word open", 20, True)
    a.line("M170 196H150V300"); a.line("M470 196H490V300")
    a.text(118, 246, "yes", 22, True); a.text(522, 246, "no", 22, True)
    a.rect(30, 306, 260, 100, GREEN, 14); a.text(160, 346, "THEN say:", 20); a.text(160, 380, "We open at 9.", 24, True)
    a.rect(350, 306, 260, 100, BLUE, 14); a.text(480, 346, "ELSE say:", 20); a.text(480, 380, "Ask at the desk.", 24, True)
    a.text(320, 452, "A person wrote every rule", 21)
    a.save("s2-rules.svg")


def three_ways():
    a = Art("Three ways to learn: from labelled examples, by grouping things without labels and by earning rewards")
    for y, col, head, sub in ((14, BLUE, "Supervised", "labelled examples"), (170, GREEN, "Unsupervised", "no labels, find groups"), (326, AMBER, "Reinforcement", "try, then get points")):
        a.rect(14, y, 612, 140, col, 14, 3)
        a.text(170, y + 62, head, 25, True); a.text(170, y + 98, sub, 20)
    for x, t in ((350, "Book"), (480, "DVD")):
        a.rect(x, 30, 110, 76, WHITE, 8); a.rect(x + 20, 114, 70, 30, WHITE, 6); a.text(x + 55, 136, t, 19, True)
    a.rect(385, 42, 40, 52, AMBER, 4); a.circle(535, 68, 27, GREY); a.circle(535, 68, 7, WHITE)
    for x, y, col in ((380, 215, RED), (410, 250, RED), (370, 265, RED), (530, 210, PURPLE), (560, 250, PURPLE), (515, 262, PURPLE)):
        a.circle(x, y, 15, col)
    a.circle(387, 243, 55, ("none", LINE), 3); a.circle(535, 241, 55, ("none", LINE), 3)
    a.rect(350, 390, 60, 46, WHITE, 8); a.circle(368, 408, 5, (INK, INK), 1); a.circle(392, 408, 5, (INK, INK), 1); a.line("M425 414H500")
    a.poly([(550, 370), (562, 398), (592, 401), (569, 421), (576, 450), (550, 434), (524, 450), (531, 421), (508, 401), (538, 398)], AMBER)
    a.save("s2-three-ways.svg")


def network():
    a = Art("A neural network: inputs on the left, two middle layers of linked nodes and an answer, cat or dog, on the right")
    cols = ((80, (120, 210, 300, 390)), (240, (90, 170, 250, 330, 410)), (400, (90, 170, 250, 330, 410)), (545, (200, 300)))
    for (x1, ys1), (x2, ys2) in zip(cols, cols[1:]):
        for y1 in ys1:
            for y2 in ys2:
                a.path(f"M{x1} {y1}L{x2} {y2}", "#94a3b8", sw=1.5)
    for (x, ys), col in zip(cols, (BLUE, PURPLE, PURPLE, GREEN)):
        for y in ys:
            a.circle(x, y, 22, col)
    a.text(80, 45, "Picture in", 21, True); a.text(320, 45, "Layers", 21, True); a.text(545, 45, "Answer", 21, True)
    a.text(545, 156, "cat", 22, True); a.text(545, 352, "dog", 22, True)
    a.text(320, 464, "Training nudges the number on each link", 20)
    a.save("s2-network.svg")


def sort_or_make():
    a = Art("Sorting AI puts an email into junk or not junk, while generative AI turns a short request into a new story")
    a.rect(14, 14, 612, 220, BLUE, 14, 3); a.rect(14, 246, 612, 220, PURPLE, 14, 3)
    a.text(320, 48, "Sorts or predicts", 24, True); a.text(320, 280, "Generative: makes something new", 24, True)
    a.rect(50, 90, 130, 90, WHITE, 8); a.path("M50 96l65 44l65 -44", "#94a3b8")
    a.line("M196 135H270"); a.nibble(280, 85, 1.0); a.line("M390 135H436")
    a.rect(446, 76, 160, 52, RED, 10); a.text(526, 109, "junk", 22, True)
    a.rect(446, 146, 160, 52, GREEN, 10); a.text(526, 179, "not junk", 22, True)
    a.rect(34, 322, 210, 80, WHITE, 12); a.text(139, 356, "\"A story about", 20); a.text(139, 384, "a lost owl\"", 20)
    a.line("M250 362H286"); a.nibble(296, 312, 1.0); a.line("M406 362H442")
    a.rect(454, 296, 140, 150, WHITE, 10)
    for k in range(5):
        a.path(f"M472 {322 + k * 24}H{576 - (k % 2) * 30}", "#94a3b8", sw=6)
    a.save("s2-sort-or-make.svg")


def draw():
    rules()
    three_ways()
    network()
    sort_or_make()


def section_picture(add):
    s = Art("A rule list with IF and THEN beside a small network of linked dots", (W, H))
    s.rect(30, 50, 210, 240, WHITE, 14)
    for k, col in enumerate((BLUE, GREEN, AMBER)):
        y = 72 + k * 72
        s.rect(48, y, 174, 56, col, 10); s.text(135, y + 36, ("IF open", "THEN 9", "ELSE ask")[k], 24, True)
    cols = ((290, (90, 170, 250)), (365, (70, 135, 205, 270)), (440, (130, 210)))
    for (x1, ys1), (x2, ys2) in zip(cols, cols[1:]):
        for y1 in ys1:
            for y2 in ys2:
                s.path(f"M{x1} {y1}L{x2} {y2}", LINE, sw=2)
    for x, ys in cols:
        for y in ys:
            s.circle(x, y, 18, PURPLE)
    add(2, "section-2-types-of-ai.svg", s)
