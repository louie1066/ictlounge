"""Pictures of the AI course, Section 9: Privacy, Honesty and the Law. Run through make_ai_diagrams.py."""
from make_ai_diagrams import Art, H, W, AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, WHITE


def remove_first():
    a = Art("A letter with the name and address covered by black bars before it is pasted into an AI")
    a.rect(30, 30, 370, 420, WHITE, 12)
    a.text(56, 76, "Dear club,", 23, anchor="start")
    a.text(56, 130, "My name is", 21, anchor="start"); a.rect(180, 110, 150, 28, (INK, INK), 4)
    a.text(56, 176, "I live at", 21, anchor="start"); a.rect(146, 156, 200, 28, (INK, INK), 4)
    a.text(56, 238, "I would like to join", 21, anchor="start")
    a.text(56, 270, "your drawing club.", 21, anchor="start")
    a.text(56, 332, "I can come once", 21, anchor="start")
    a.text(56, 364, "a week.", 21, anchor="start")
    a.line("M410 220H466")
    a.nibble(494, 158, 1.15)
    a.text(552, 310, "Private bits", 20, True); a.text(552, 336, "stay out", 20, True)
    a.save("s9-remove-first.svg")


def own_words():
    a = Art("Four steps: read, hide the text, say it your way, then check facts and say where you got help")
    a.text(320, 40, "In your own words", 26, True)
    rows = (("1. Read", "until you understand it", BLUE), ("2. Hide", "close or cover the text", PURPLE),
            ("3. Say it", "the way you would to a friend", GREEN), ("4. Check", "facts, and say what helped", AMBER))
    for i, (head, more, col) in enumerate(rows):
        y = 66 + i * 100
        a.rect(40, y, 560, 76, col, 14)
        a.text(70, y + 47, head, 25, True, anchor="start")
        a.text(230, y + 46, more, 21, anchor="start")
        if i < 3:
            a.line(f"M320 {y + 78}V{y + 96}")
    a.save("s9-own-words.svg")


def get_help():
    a = Art("Three steps if something bad happens: tell an adult, keep evidence and report it")
    a.text(320, 44, "It is not your fault", 28, True)
    for i, (head, l1, l2, col) in enumerate((("Tell", "an adult", "you trust", GREEN), ("Keep", "messages", "and dates", BLUE), ("Report", "to the app", "or website", AMBER))):
        x = 24 + i * 202
        a.rect(x, 76, 188, 368, col, 16)
        a.text(x + 94, 290, head, 28, True)
        a.text(x + 94, 340, l1, 22); a.text(x + 94, 372, l2, 22)
    for cx, r, top in ((96, 22, 138), (146, 16, 160)):
        a.circle(cx, top, r, WHITE, 4)
        a.path(f"M{cx - r - 8} 238v-20q0 -28 {r + 8} -28t{r + 8} 28v20Z", GREEN[1], "#ffffff", 4)
    a.rect(276, 132, 88, 110, WHITE, 8)
    a.path("M292 160h56M292 184h56M292 208h36", BLUE[1], sw=6)
    a.path("M490 120V244", LINE, sw=7)
    a.poly([(494, 126), (568, 142), (494, 178)], WHITE, 4)
    a.save("s9-get-help.svg")


def draw():
    remove_first(); own_words(); get_help()


def section_picture(add):
    s = Art("A shield with a padlock, beside a page marked with the copyright sign and a set of scales", (W, H))
    s.poly([(52, 56), (222, 56), (222, 178), (137, 286), (52, 178)], BLUE, 6)
    s.rect(98, 142, 78, 64, AMBER, 10); s.path("M113 142v-20a24 24 0 0 1 48 0v20", AMBER[1], sw=10); s.circle(137, 172, 9, (INK, INK), 1)
    s.rect(262, 38, 112, 140, WHITE, 10)
    s.circle(318, 108, 34, ("none", PURPLE[1]), 7); s.path("M332 96a18 18 0 1 0 0 24", PURPLE[1], sw=7)
    s.path("M368 196V296M326 298h84M304 212h128", LINE, sw=7)
    s.path("M304 212l-24 46M304 212l24 46M432 212l-24 46M432 212l24 46", LINE)
    s.path("M276 258h56q-8 24 -28 24t-28 -24Z", GREEN[1], GREEN[0]); s.path("M404 258h56q-8 24 -28 24t-28 -24Z", GREEN[1], GREEN[0])
    add(9, "section-9-privacy-law.svg", s)
