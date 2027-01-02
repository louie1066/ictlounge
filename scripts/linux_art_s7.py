"""Linux course, Section 7: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("sort brings equal lines together, then uniq -c counts them")
    a.text(320, 46, "Sort first, then count", 28, True)
    for x, t, col, lines in ((20, "the list", GREY, ["puffin", "gull", "puffin"]), (235, "sort", BLUE, ["gull", "puffin", "puffin"]), (450, "uniq -c", GREEN, ["1 gull", "2 puffin"])):
        a.rect(x, 84, 170, 66, col, 10); a.text(x + 85, 126, t, 24, True)
        a.rect(x + 10, 172, 150, 180, WHITE, 8)
        for i, ln in enumerate(lines):
            a.text(x + 28, 236 + i * 38, ln, 23, mono=True, anchor="start")
    a.arrow("M188 262H242"); a.arrow("M403 262H457")
    a.text(320, 400, "uniq only joins lines that are", 24, True)
    a.text(320, 432, "next to each other", 24, True)
    a.save("sort-then-uniq.svg")

    a = Art("cut -d, -f2 keeps only the second field of a line")
    a.text(320, 50, "cut -d, -f2", 30, True, mono=True)
    for x, w, n, word, col in ((20, 200, "f1", "2027-01-04", GREY), (232, 140, "f2", "puffin", GREEN), (384, 100, "f3", "12", GREY), (496, 124, "f4", "Mei", GREY)):
        a.text(x + w / 2, 110, n, 24, True, mono=True)
        a.rect(x, 124, w, 70, col, 8); a.text(x + w / 2, 168, word, 24, True, mono=True)
    a.text(320, 238, "The commas separate the fields", 24)
    a.arrow("M302 252V316", "#1d4ed8")
    a.term(202, 326, 200, 60, bar=0); a.text(302, 366, "puffin", 28, True, mono=True, fill="#ffffff")
    a.text(320, 436, "Only field 2 comes out", 24, True)
    a.save("cut-one-column.svg")

    a = Art("The parts of the sed script s/gull/Gull/g")
    a.text(320, 52, "sed 's/gull/Gull/g'", 32, True, mono=True)
    for x, w, part, col, l1, l2, cx in ((110, 60, "s", BLUE, "substitute", "(replace)", 92), (200, 130, "gull", RED, "the old", "text", 248), (360, 130, "Gull", GREEN, "the new", "text", 404), (520, 60, "g", PURPLE, "every one", "in a line", 556)):
        a.rect(x, 100, w, 70, col, 8); a.text(x + w / 2, 146, part, 32, True, mono=True)
        a.arrow(f"M{x + w / 2:.0f} 176L{cx} 262")
        a.rect(cx - 72, 270, 144, 96, col, 10); a.text(cx, 310, l1, 22, True); a.text(cx, 344, l2, 22, True)
    for x in (185, 345, 505):
        a.text(x, 146, "/", 32, True, mono=True)
    a.text(320, 430, "The slashes separate the parts", 24, True)
    a.save("sed-substitute.svg")

    a = Art("awk splits the line puffin,12,Mei into the fields $1, $2 and $3")
    a.text(320, 52, "awk -F,  splits at commas", 28, True)
    a.term(150, 84, 340, 66, bar=0); a.text(320, 127, "puffin,12,Mei", 30, True, mono=True, fill="#ffffff")
    for cx, name, word, col, mx in ((110, "$1", "puffin", BLUE, 215), (320, "$2", "12", GREEN, 320), (530, "$3", "Mei", AMBER, 425)):
        a.arrow(f"M{mx} 156L{cx} 236")
        a.rect(cx - 90, 246, 180, 130, col, 12); a.text(cx, 296, name, 34, True, mono=True); a.text(cx, 350, word, 28, mono=True)
    a.text(320, 432, "Each part is one field", 24, True)
    a.save("awk-columns.svg")

    a = Art("tee sends one copy to the screen and one copy into a file")
    a.text(320, 48, "tee makes two ways out", 28, True)
    a.rect(20, 110, 160, 80, BLUE, 12); a.text(100, 160, "grep", 30, True, mono=True)
    a.arrow("M186 150H260")
    a.rect(268, 110, 110, 80, AMBER, 12); a.text(323, 160, "tee", 30, True, mono=True)
    a.arrow("M384 150H436")
    a.term(444, 100, 180, 100, ["ERROR ..."], 22, 28, title="Screen")
    a.arrow("M323 196V262")
    a.file(263, 270, 120, 130); a.text(323, 436, "errors.txt", 24, True, mono=True)
    a.save("tee-splits.svg")


def section(s):
    """Work on Text: a page of text, a pair of scissors over a column, and bars of totals."""
    s.file(40, 26, 180, 236)
    for r in range(6):
        for c, (x, w) in enumerate(((60, 46), (116, 34), (160, 36))):
            s.rect(x, 66 + r * 28, w, 12, GREEN if c == 1 else GREY, 4, 2)
    s.arrow("M232 144H268")
    for i, h in enumerate((190, 140, 96, 52)):
        s.rect(282 + i * 46, 262 - h, 34, h, (BLUE, GREEN, AMBER, PURPLE)[i], 5)
    s.raw('<path d="M270 264H462" stroke="#475569" stroke-width="5" stroke-linecap="round"/>')
    s.term(40, 280, 420, 48, ["$ sort | uniq -c"], 22, 0)


TITLE = "A page of text with one column marked, an arrow to a bar chart, and the command sort, uniq -c below"
NAME = "section-7-work-on-text.svg"
