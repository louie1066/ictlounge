"""Linux course, Section 6: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("A command has one input and two outputs: output and errors")
    a.text(320, 52, "Three ways in and out", 28, True)
    a.rect(232, 170, 176, 120, GREEN, 14); a.text(320, 240, "command", 30, True)
    a.rect(16, 190, 160, 80, BLUE, 12); a.text(96, 240, "keyboard", 24, True)
    a.arrow("M180 230H226")
    a.text(124, 150, "0  input", 24, True)
    a.term(464, 90, 160, 80, ["result"], 20, 26, title="Screen")
    a.term(464, 300, 160, 80, ["error"], 20, 26, title="Screen")
    a.arrow("M412 200L458 140", "#1d4ed8"); a.arrow("M412 260L458 330", "#b91c1c")
    a.text(390, 120, "1  output", 24, True, fill="#1d4ed8")
    a.text(390, 360, "2  errors", 24, True, fill="#b91c1c")
    a.text(320, 440, "Redirect 1 with >  and 2 with 2>", 24, True)
    a.save("three-streams.svg")

    a = Art("The sign > replaces the text of a file, and >> adds to it")
    a.text(320, 46, "diary.txt holds Day 1", 26, True)
    for x, sign, col, lines, l1, l2 in ((20, ">", RED, ["Day 2"], "replaces:", "Day 1 is lost"), (330, ">>", GREEN, ["Day 1", "Day 2"], "adds:", "both lines stay")):
        a.term(x, 76, 290, 60, bar=0)
        a.text(x + 145, 114, f"echo Day 2 {sign} diary.txt", 20, mono=True, fill="#ffffff")
        a.arrow(f"M{x + 145} 142V180")
        a.rect(x + 85, 188, 120, 130, WHITE, 8)
        for i, ln in enumerate(lines):
            a.text(x + 145, 248 + i * 34, ln, 24, True, mono=True)
        a.rect(x + 25, 340, 240, 90, col, 12); a.text(x + 145, 376, l1, 25, True); a.text(x + 145, 410, l2, 24)
    a.save("redirect-add.svg")

    a = Art("A pipe passes the lines from one command to the next")
    a.text(320, 52, "Each pipe passes the lines on", 28, True)
    for x, cmd, col, l1, l2 in ((20, "cat", BLUE, "reads all", "three logs"), (240, "grep WARN", AMBER, "keeps the", "warnings"), (460, "wc -l", GREEN, "counts the", "lines")):
        a.rect(x, 110, 160, 90, col, 12); a.text(x + 80, 164, cmd, 24, True, mono=True)
        a.text(x + 80, 244, l1, 23); a.text(x + 80, 274, l2, 23)
    for x in (190, 410):
        a.text(x + 20, 138, "|", 28, True, mono=True); a.arrow(f"M{x - 4} 166H{x + 44}")
    a.arrow("M540 292V336")
    a.term(440, 344, 180, 60, bar=0); a.text(530, 384, "4", 30, True, mono=True, fill="#ffffff")
    a.text(220, 384, "cat logs/*.log | grep WARN | wc -l", 20, True, mono=True)
    a.text(220, 420, "is one line of typing", 22)
    a.save("pipe-line.svg")

    a = Art("Four signs of a regular expression, each with an example")
    a.text(320, 46, "Signs in a pattern", 28, True)
    for y, sign, col, say, eg in ((72, "^09", BLUE, "starts with 09", "09:12 ERROR"), (164, "off$", GREEN, "ends with off", "camera off"), (256, "c.t", AMBER, "any one character", "cat, cut, c9t"), (348, "[0-9]", PURPLE, "one digit", "0, 1, 2 ... 9")):
        a.rect(20, y, 150, 76, col, 10); a.text(95, y + 49, sign, 30, True, mono=True)
        a.text(192, y + 34, say, 24, True, anchor="start"); a.text(192, y + 66, eg, 22, mono=True, anchor="start")
    a.save("pattern-signs.svg")


def section(s):
    """Search and Connect: a magnifying glass over lines of text, and two boxes joined by a pipe."""
    s.file(50, 24, 150, 190)
    for i, w in enumerate((100, 80, 104, 70, 96)):
        s.rect(72, 58 + i * 28, w, 12, AMBER if i == 2 else GREY, 4, 2)
    s.raw('<circle cx="270" cy="100" r="62" fill="#dbeafe" stroke="#1d4ed8" stroke-width="10"/><path d="M314 146L372 204" stroke="#1d4ed8" stroke-width="16" stroke-linecap="round"/>')
    s.rect(236, 92, 70, 16, AMBER, 5, 2)
    s.rect(60, 246, 130, 64, GREEN, 12); s.rect(290, 246, 130, 64, BLUE, 12)
    s.arrow("M196 278H282")
    s.rect(230, 232, 14, 44, (DARK, "#475569"), 3, 2)


TITLE = "A magnifying glass beside a file with one line marked, and two boxes joined by a pipe and an arrow"
NAME = "section-6-search-and-connect.svg"
