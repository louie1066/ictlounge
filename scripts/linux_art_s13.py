"""Linux course, Section 13: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("A script is a file of commands that Bash runs from the top")
    a.text(320, 46, "A script runs line by line", 28, True)
    a.rect(110, 72, 420, 160, GREY, 10)
    for i, t in enumerate(("#!/bin/bash", 'echo "Hello, $USER"', "date")):
        a.text(140, 118 + i * 42, t, 26, mono=True, anchor="start")
    a.arrow("M320 240V292", "#1d4ed8")
    a.text(340, 274, "bash hello.sh", 24, True, mono=True, anchor="start", fill="#1d4ed8")
    a.term(40, 302, 560, 148, ["Hello, robin", "Mon Jun 14 10:24:36 BST 2027"], 24, 30, lh=46)
    a.save("script-file-run.svg")

    a = Art("The arguments of the line ./seen.sh puffin 12")
    a.text(320, 52, "Words after the name", 28, True)
    size = 36
    cw = CHAR * size
    a.term(30, 82, 580, 100, bar=0)
    start = 320 - 19 * cw / 2
    for i, word, col, lab, sub, cx in ((0, "./seen.sh", BLUE, "script", "its name", 120), (10, "puffin", GREEN, "$1", "first", 340), (17, "12", AMBER, "$2", "second", 515)):
        x = start + i * cw
        a.rect(x - 6, 104, len(word) * cw + 12, 56, col, 8)
        a.text(x, 145, word, size, True, mono=True, anchor="start")
        a.arrow(f"M{x + len(word) * cw / 2:.0f} 166L{cx} 268")
        a.rect(cx - 82, 278, 164, 88, col, 10)
        a.text(cx, 316, lab, 28, True, mono=True)
        a.text(cx, 350, sub, 23)
    a.rect(100, 392, 440, 62, PURPLE, 10)
    a.text(320, 432, "$# is 2: two arguments", 26, True)
    a.save("script-arguments.svg")

    a = Art("The three branches of if, elif and else")
    for y, q in ((30, ('[ -z "$1" ]', "no argument?")), (184, ('[ ! -f "$1" ]', "not a file?"))):
        a.rect(30, y, 260, 100, BLUE, 12)
        a.text(160, y + 42, q[0], 24, True, mono=True)
        a.text(160, y + 78, q[1], 23)
        a.arrow(f"M296 {y + 50}H366")
        a.text(330, y + 38, "yes", 22, True)
        a.arrow(f"M160 {y + 106}V{y + 146}")
        a.text(176, y + 134, "no", 22, True, anchor="start")
    a.rect(376, 30, 240, 100, RED, 12)
    a.text(496, 72, "Give me a file", 24, True)
    a.text(496, 108, "exit 1", 22, mono=True)
    a.rect(376, 184, 240, 100, RED, 12)
    a.text(496, 226, "No such file", 24, True)
    a.text(496, 262, "exit 1", 22, mono=True)
    a.rect(30, 338, 420, 100, GREEN, 12)
    a.text(240, 380, "else: count the lines", 26, True)
    a.text(240, 416, "wc -l", 24, mono=True)
    a.save("script-if-paths.svg")

    a = Art("A for loop runs its lines once for each name")
    a.text(320, 46, "for f in *.jpg", 30, True, mono=True)
    for i, n in enumerate(("gull-01.jpg", "puffin-01.jpg", "seal-01.jpg")):
        y = 82 + i * 108
        a.rect(20, y, 240, 72, AMBER, 10)
        a.text(140, y + 45, n, 24, True, mono=True)
        a.arrow(f"M266 {y + 36}H344")
        a.rect(352, y, 268, 72, GREEN, 10)
        a.text(486, y + 45, f"round {i + 1}", 26, True)
    a.text(320, 440, "do ... done runs once per name", 25, True)
    a.save("script-for-loop.svg")

    a = Art("What an empty variable does to rm -r")
    a.text(320, 44, 'rm -r "$dir"/*', 32, True, mono=True)
    a.rect(30, 74, 580, 160, GREEN, 14)
    a.text(60, 116, "dir=old", 28, True, mono=True, anchor="start")
    a.text(60, 164, "rm -r old/*", 28, mono=True, anchor="start")
    a.text(60, 208, "only what is in old", 25, anchor="start")
    a.tick(552, 154, 30)
    a.rect(30, 262, 580, 190, RED, 14)
    a.text(60, 306, "dir=", 28, True, mono=True, anchor="start")
    a.text(60, 354, "rm -r /*", 28, mono=True, anchor="start")
    a.text(60, 398, "starts at the top of", 25, anchor="start")
    a.text(60, 430, "the whole computer", 25, anchor="start")
    a.warning(540, 356, 40)
    a.save("script-empty-variable.svg")


def section(s):
    """Shell Scripts: a script file, an arrow, and a terminal that runs it."""
    s.file(20, 40, 210, 260, lines=False)
    s.text(40, 110, "#!/bin/bash", 24, True, mono=True, anchor="start")
    for i, w in enumerate((150, 110, 140, 90)):
        s.rect(40, 140 + i * 34, w, 14, GREY, 5, 2)
    s.arrow("M240 170H272", "#1d4ed8")
    s.term(282, 100, 180, 140, ["$ ./go.sh", "Done"], 21, 30, lh=40)


TITLE = "A script file with #!/bin/bash, and a terminal that runs it"
NAME = "section-13-shell-scripts.svg"
