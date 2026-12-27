"""Lesson pictures and section picture for AI course, Section 10. See make_ai_diagrams.py."""
from make_ai_diagrams import AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE, Art, H, W


def plan():
    a = Art("A project cycle: find the problem, plan, build, test, then improve and go round again")
    boxes = ((220, 20, "Problem", BLUE), (430, 150, "Plan", PURPLE), (350, 370, "Build", AMBER), (90, 370, "Test", GREEN), (10, 150, "Improve", RED))
    for x, y, t, col in boxes:
        a.rect(x, y, 200, 80, col, 16); a.text(x + 100, y + 50, t, 27, True)
    a.line("M424 76L500 144")
    a.line("M524 236L472 364")
    a.line("M344 410H298")
    a.line("M168 366L116 236")
    a.line("M140 144L216 76")
    a.nibble(270, 170, 1.0)
    a.text(320, 310, "Then go round again", 20)
    a.save("s10-plan.svg")


def if_flow():
    a = Art("Python checks whether open is in the message: yes prints the opening time, no says ask at the desk")
    a.rect(100, 18, 440, 62, GREY, 12); a.text(320, 57, 'msg = "When do you open?"', 23, mono=True)
    a.line("M320 86V122")
    a.diamond(320, 190, 190, 62, AMBER); a.text(320, 198, 'if "open" in msg:', 21, True, mono=True)
    a.line("M130 190H110V292"); a.line("M510 190H530V292")
    a.text(76, 240, "yes", 23, True); a.text(568, 240, "no", 23, True)
    a.rect(20, 298, 290, 110, GREEN, 14); a.text(165, 340, "print", 22, True, mono=True); a.text(165, 378, "We open at 9.", 24)
    a.rect(330, 298, 290, 110, BLUE, 14); a.text(475, 340, "else: print", 22, True, mono=True); a.text(475, 378, "Ask at the desk.", 24)
    a.text(320, 452, "Only one of the two answers runs", 21)
    a.save("s10-if.svg")


def dictionary():
    a = Art("A dictionary of followers: the leads to cat or dog, cat leads to sat or ran, dog leads to ran")
    a.text(150, 50, "Look up", 25, True); a.text(460, 50, "Possible next words", 25, True)
    for k, (word, after) in enumerate((("the", ("cat", "dog")), ("cat", ("sat", "ran")), ("dog", ("ran",)))):
        y = 90 + k * 118
        a.rect(60, y, 180, 80, BLUE, 16); a.text(150, y + 51, word, 30, True)
        a.line(f"M250 {y + 40}H316")
        for n, t in enumerate(after):
            a.rect(326 + n * 142, y + 8, 126, 64, GREEN, 12); a.text(389 + n * 142, y + 50, t, 28)
    a.text(320, 456, "Pick one, add it, then look that up", 22)
    a.save("s10-dictionary.svg")


def code_loop():
    a = Art("Four steps for code from AI: ask, read, test and fix, then test again")
    for x, y, n, t, col in ((30, 40, 1, "Ask", BLUE), (380, 40, 2, "Read", PURPLE), (380, 310, 3, "Test", AMBER), (30, 310, 4, "Fix", GREEN)):
        a.rect(x, y, 230, 130, col, 18); a.text(x + 115, y + 62, str(n), 30, True); a.text(x + 115, y + 104, t, 30, True)
    a.line("M268 105H372"); a.line("M495 178V302"); a.line("M372 375H268")
    a.line("M200 302L392 182", dash="10 8")
    a.text(232, 222, "read again", 20)
    a.save("s10-code-loop.svg")


def draw():
    plan()
    if_flow()
    dictionary()
    code_loop()


def section_picture(add):
    s = Art("A code window beside Nibble and a magnifying glass", (W, H))
    s.window(30, 50, 290, 240, 30)
    for k, (wd, col) in enumerate(((150, PURPLE), (210, BLUE), (180, GREEN), (120, AMBER), (200, BLUE), (90, GREEN))):
        s.rect(52 + (28 if k in (2, 4) else 0), 104 + k * 28, wd, 14, col, 6, 2)
    s.nibble(340, 70, 1.15)
    s.circle(396, 228, 34, GREY); s.circle(396, 228, 13, WHITE); s.path("M420 252L452 290", "#475569", sw=16)
    add(10, "section-10-build-with-ai.svg", s)
