"""Linux course, Section 3: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("mkdir -p makes the folders on the way too")
    a.term(20, 30, 600, 72, ["$ mkdir -p trips/north/day1"], 28, 0)
    a.folder(40, 150, 180, 100, GREEN, "trips", 28)
    a.folder(230, 250, 180, 100, GREEN, "north", 28)
    a.folder(420, 350, 180, 100, GREEN, "day1", 28)
    a.arrow("M228 210H320V244")
    a.arrow("M418 310H510V344")
    a.text(436, 168, "one command,", 26, True)
    a.text(436, 202, "three folders", 26, True)
    a.text(170, 408, "each one inside", 24)
    a.text(170, 440, "the one before", 24)
    a.save("mkdir-p.svg")

    a = Art("cat shows the whole file, and less shows one page at a time")
    a.text(160, 44, "cat", 32, True, mono=True); a.text(480, 44, "less", 32, True, mono=True)
    a.file(90, 66, 140, 300, lines=False)
    for i in range(11):
        a.path(f"M108 {118 + i * 22}H212", "#94a3b8", sw=4)
    a.lwin(370, 66, 220, 190)
    for i in range(5):
        a.path(f"M392 {122 + i * 22}H568", "#94a3b8", sw=4)
    a.text(392, 244, ":", 26, True, mono=True, anchor="start")
    a.rect(420, 280, 120, 52, GREY, 8); a.text(480, 314, "Space", 24, True)
    a.text(480, 362, "next page", 22)
    a.text(160, 410, "all at once", 24, True); a.text(160, 442, "good for short files", 22)
    a.text(480, 410, "page by page", 24, True); a.text(480, 442, "press q to leave", 22)
    a.save("cat-and-less.svg")

    a = Art("head shows the top of a file, and tail shows the bottom")
    a.rect(30, 24, 330, 432, WHITE, 8)
    for i in range(12):
        y = 40 + i * 34
        if i < 3:
            a.rect(44, y, 302, 28, BLUE, 4, 2)
        elif i > 8:
            a.rect(44, y, 302, 28, GREEN, 4, 2)
        a.text(60, y + 21, f"line {i + 1}", 20, mono=True, anchor="start")
    a.arrow("M440 91H368", "#1d4ed8"); a.arrow("M440 397H368", "#15803d")
    a.text(530, 84, "head -n 3", 26, True, mono=True, fill="#1d4ed8")
    a.text(530, 118, "the start", 23)
    a.text(530, 390, "tail -n 3", 26, True, mono=True, fill="#15803d")
    a.text(530, 424, "the end", 23)
    a.text(500, 230, "a log grows", 23, True); a.text(500, 262, "at the bottom", 23, True)
    a.arrow("M500 280V336")
    a.save("head-and-tail.svg")

    a = Art("The parts of the nano screen")
    a.rect(20, 16, 600, 448, (DARK, "#475569"), 10, 3)
    a.rect(34, 30, 572, 46, ("#e6e1e8", "#e6e1e8"), 4, 0)
    a.text(52, 61, "GNU nano", 24, True, mono=True, anchor="start")
    a.text(420, 61, "plan.txt", 24, True, mono=True)
    for i, t in enumerate(("Check the nests", "Charge the camera")):
        a.text(52, 128 + i * 38, t, 26, mono=True, anchor="start", fill="#ffffff")
    a.rect(330, 140, 14, 28, ("#e6e1e8", "#e6e1e8"), 0, 0)
    a.text(320, 250, "your text goes here", 24, True, fill="#fcd34d")
    for x, y, key, word in ((40, 300, "^O", "Save"), (330, 300, "^X", "Exit"), (40, 364, "^W", "Find"), (330, 364, "^K", "Cut line")):
        a.rect(x, y, 66, 46, ("#e6e1e8", "#e6e1e8"), 4, 0)
        a.text(x + 33, y + 32, key, 26, True, mono=True)
        a.text(x + 82, y + 32, word, 26, anchor="start", fill="#ffffff")
    a.text(320, 446, "^ means the Ctrl key", 24, True, fill="#fcd34d")
    a.save("nano-screen.svg")


def section(s):
    """Make and Read Files: a folder, and a file with text in front of it."""
    s.folder(30, 60, 240, 220, AMBER)
    s.file(190, 30, 170, 230, lines=False)
    for i in range(6):
        s.path(f"M212 {100 + i * 24}H{338 if i % 3 != 2 else 296}", "#64748b", sw=5)
    s.poly([(352, 276), (432, 150), (458, 166), (378, 292), (348, 308)], ("#fde68a", "#b45309"), 3)
    s.path("M352 276L378 292", "#b45309", sw=3)
    s.term(40, 266, 240, 58, ["$ nano plan.txt"], 22, 0)


TITLE = "A folder, a text file and a pencil, with the command nano plan.txt"
NAME = "section-3-make-and-read-files.svg"
