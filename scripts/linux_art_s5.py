"""Linux course, Section 5: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("Which names the pattern puffin*.jpg matches")
    a.term(140, 24, 360, 76, ["puffin*.jpg"], 38, 0)
    for i, (name, ok) in enumerate((("puffin-01.jpg", True), ("puffin-02.jpg", True), ("gull-01.jpg", False), ("seal-01.jpg", False))):
        y = 130 + i * 76
        a.rect(100, y, 300, 60, GREEN if ok else GREY, 10)
        a.text(250, y + 39, name, 26, True, mono=True)
        if ok:
            a.tick(450, y + 30, 18)
        else:
            a.cross(450, y + 30, 18)
        a.text(535, y + 38, "yes" if ok else "no", 26, True)
    a.text(320, 456, "* stands for any characters", 24, True)
    a.save("wildcard-match-linux.svg")

    a = Art("The shell fills in the names before ls starts")
    a.text(320, 38, "You type", 24, True)
    a.term(130, 52, 380, 70, ["$ ls puffin-*.jpg"], 28, 0)
    a.arrow("M320 132V168")
    a.rect(170, 178, 300, 64, GREEN, 14); a.text(320, 219, "The shell fills in", 25, True)
    a.arrow("M320 252V288")
    a.text(320, 320, "ls receives", 24, True)
    a.term(160, 338, 320, 128, ["puffin-01.jpg", "puffin-02.jpg", "puffin-03.jpg"], 26, 0, lh=34)
    a.save("shell-fills-in-names.svg")

    a = Art("Braces make three names, and mkdir makes three folders")
    a.term(110, 28, 420, 76, ["$ mkdir week-{1..3}"], 30, 0)
    a.arrow("M320 112V150")
    a.text(320, 188, "the shell makes three names", 24, True)
    a.term(50, 206, 540, 70, ["week-1 week-2 week-3"], 30, 0)
    for i in range(3):
        x = 50 + i * 200
        a.arrow(f"M{x + 70} 284V326")
        a.folder(x, 336, 140, 100, AMBER, f"week-{i + 1}", 24)
    a.save("braces-make-names.svg")

    a = Art("The parts of the command find . -name \"*.csv\"")
    a.text(320, 52, "Where to look, then what to look for", 26, True)
    a.term(30, 88, 580, 100, bar=0)
    size, cw = 40, CHAR * 40
    x0 = 320 - 19 * cw / 2
    for i, word, col, l1, l2, cx in ((0, "find", BLUE, "the", "command", 95), (5, ".", GREEN, "start", "here", 240), (7, "-name", AMBER, "test the", "name", 390), (13, '"*.csv"', PURPLE, "the", "pattern", 540)):
        x = x0 + i * cw
        a.rect(x - 4, 112, len(word) * cw + 8, 54, col, 6)
        a.text(x, 153, word, size, True, mono=True, anchor="start")
        a.arrow(f"M{x + len(word) * cw / 2:.0f} 196L{cx} 288")
        a.rect(cx - 66, 296, 132, 84, col, 10); a.text(cx, 330, l1, 22, True); a.text(cx, 362, l2, 22, True)
    a.text(320, 440, "Quotes keep the star for find", 25, True)
    a.save("find-command-parts.svg")

    a = Art("find runs ls -l once for each file that it finds")
    a.term(40, 24, 560, 112, ["find . -name \"*.csv\"", "     -exec ls -l {} \\;"], 28, 0, lh=40)
    a.text(320, 176, "{} becomes one file name each time", 24, True)
    for i, f in enumerate(("january.csv", "february.csv", "march.csv")):
        y = 206 + i * 84
        a.file(60, y, 50, 64)
        a.arrow(f"M130 {y + 32}H190")
        a.term(200, y + 4, 400, 56, [f"ls -l ./sightings/{f}"], 20, 0)
    a.save("find-exec-linux.svg")


def section(s):
    """Many Files at Once: a star pattern that picks up a pile of files."""
    s.term(100, 20, 280, 90, ["$ ls *.jpg"], 32, 0)
    for i in range(4):
        x = 40 + i * 108
        s.arrow(f"M240 118L{x + 38} 178")
        s.file(x, 190, 76, 100, GREEN)
    s.rect(30, 304, 420, 20, AMBER, 6)


TITLE = "A terminal with the pattern star dot jpg, with arrows to four files"
NAME = "section-5-many-files-at-once.svg"
