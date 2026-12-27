"""Pictures of the AI course, Section 8: Bias and Misinformation. Run through make_ai_diagrams.py."""
from make_ai_diagrams import Art, H, W, AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE

BROWN = "#7c4a12"


def apple(a, x, y, col, r=26):
    k = r / 26
    a.path(f"M{x} {y - 17 * k}C{x + 40 * k} {y - 38 * k} {x + 42 * k} {y + 34 * k} {x + 8 * k} {y + 27 * k}Q{x} {y + 23 * k} {x - 8 * k} {y + 27 * k}"
           f"C{x - 42 * k} {y + 34 * k} {x - 40 * k} {y - 38 * k} {x} {y - 17 * k}Z", col[1], col[0], 4)
    a.path(f"M{x} {y - 17 * k}q0 {-12 * k} {9 * k} {-18 * k}", BROWN, sw=4)


def unequal():
    a = Art("A sorter trained only on red apples marks a red apple as good but a good green apple as bruised")
    a.rect(14, 14, 612, 130, GREY, 14)
    a.text(320, 46, "Learned from red apples only", 23, True)
    for k in range(6):
        apple(a, 120 + k * 80, 102, RED, 22)
    a.line("M320 152V188")
    a.rect(220, 196, 200, 56, PURPLE, 14); a.text(320, 232, "The sorter", 23, True)
    a.line("M230 260L170 298"); a.line("M410 260L470 298")
    apple(a, 170, 340, RED, 32); apple(a, 470, 340, GREEN, 32)
    a.rect(70, 394, 200, 62, GREEN, 12); a.tick(108, 425, 16); a.text(184, 433, "Good", 24, True)
    a.rect(370, 394, 200, 62, RED, 12); a.path("M392 413l26 26M418 413l-26 26", RED[1], sw=6); a.text(490, 433, "Bruised?", 24, True)
    a.save("s8-unequal-data.svg")


def sources():
    a = Art("Four ways bias gets into AI: missing examples, old unfairness, unfair labels and the wrong goal")
    boxes = ((14, 14, BLUE, "Missing examples", "Some groups", "are not there"), (326, 14, AMBER, "Old unfairness", "Past choices", "get copied"),
             (14, 246, PURPLE, "Unfair labels", "People's views", "slip in"), (326, 246, RED, "Wrong goal", "Clicks matter", "more than truth"))
    for x, y, col, head, l1, l2 in boxes:
        a.rect(x, y, 300, 220, col, 14, 3)
        a.text(x + 150, y + 40, head, 23, True)
        a.text(x + 150, y + 180, l1, 20); a.text(x + 150, y + 206, l2, 20)
    for i in range(3):
        a.circle(100 + i * 50, 108, 18, GREEN)
    a.circle(250, 108, 18, WHITE, 3); a.text(250, 116, "?", 22, True)
    a.circle(476, 108, 40, WHITE, 4); a.path("M476 84v24l18 12", AMBER[1], sw=5)
    a.poly([(104, 314), (184, 314), (222, 344), (184, 374), (104, 374)], WHITE, 4); a.circle(182, 344, 7, PURPLE)
    for r, c in ((44, WHITE), (27, RED), (10, WHITE)):
        a.circle(476, 340, r, c, 4)
    a.save("s8-where-bias.svg")


def check_share():
    a = Art("Four checks before you share, in order: stop, source, other sources and date")
    a.text(320, 40, "Check before you share", 26, True)
    rows = (("Stop", "Am I being rushed or upset?", RED), ("Source", "Who made it? How do they know?", BLUE),
            ("Other sources", "Do trusted places agree?", PURPLE), ("Date", "When is it from?", AMBER))
    for i, (head, ask, col) in enumerate(rows):
        y = 66 + i * 100
        a.rect(40, y, 560, 76, col, 14)
        a.circle(88, y + 38, 24, WHITE); a.text(88, y + 46, str(i + 1), 23, True)
        a.text(132, y + 32, head, 23, True, anchor="start")
        a.text(132, y + 62, ask, 20, anchor="start")
        if i < 3:
            a.line(f"M320 {y + 78}V{y + 96}")
    a.save("s8-check-share.svg")


def draw():
    unequal(); sources(); check_share()


def section_picture(add):
    s = Art("A magnifying glass checking a post, beside a balance that leans to one side", (W, H))
    s.rect(34, 40, 210, 240, WHITE, 16)
    s.circle(72, 80, 20, BLUE)
    for y, w in ((72, 100), (92, 70), (130, 160), (154, 140), (178, 160), (202, 100)):
        x = 102 if y < 110 else 58
        s.path(f"M{x} {y}h{w}", "#94a3b8", sw=8)
    s.circle(178, 210, 52, ("none", INK), 8); s.path("M216 248l44 44", INK, sw=16)
    s.path("M374 90V282M328 284h92", LINE, sw=8)
    s.path("M300 62L448 118", LINE, sw=7)
    s.circle(374, 90, 10, AMBER)
    s.path("M300 62l-28 56M300 62l28 56M448 118l-28 56M448 118l28 56", LINE)
    s.path("M268 118h64q-10 28 -32 28t-32 -28Z", GREEN[1], GREEN[0]); s.path("M416 174h64q-10 28 -32 28t-32 -28Z", RED[1], RED[0])
    add(8, "section-8-bias-misinformation.svg", s)
