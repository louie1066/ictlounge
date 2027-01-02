"""Linux course, Section 12: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("Double quotes fill in the value, single quotes do not")
    a.text(320, 52, "bird=tern", 30, True, mono=True)
    for y, col, name, line, out in ((82, GREEN, "Double quotes: the value goes in", '$ echo "I saw a $bird"', "I saw a tern"),
                                    (280, AMBER, "Single quotes: letters stay as they are", "$ echo 'I saw a $bird'", "I saw a $bird")):
        a.rect(30, y, 580, 172, col, 12)
        a.text(320, y + 36, name, 24, True)
        a.term(60, y + 56, 520, 100, [line, out], 26, 0, lh=40)
    a.save("two-kinds-of-quotes.svg")

    a = Art("Bash searches the folders of PATH from left to right")
    a.text(320, 50, "You type: ls", 30, True)
    a.text(320, 96, "Bash looks in the PATH folders, in order", 24)
    for x, num, name in ((20, "1", "/usr/local/bin"), (230, "2", "/usr/bin"), (440, "3", "/bin")):
        a.text(x + 90, 140, num, 26, True)
        a.folder(x, 154, 180, 100, AMBER, name, 20)
    a.arrow("M110 264V300", LINE); a.text(110, 334, "no ls here", 22)
    a.arrow("M320 264V300", "#15803d"); a.text(320, 334, "ls is here: run it", 22, True)
    a.text(530, 334, "not needed", 22)
    a.rect(60, 366, 520, 90, BLUE, 12)
    a.text(320, 402, "The folder you are in is not on the list.", 22)
    a.text(320, 436, "So you write ./hello.sh", 24, True)
    a.save("path-search.svg")

    a = Art("An alias in .bashrc comes back in each new terminal")
    a.text(320, 44, "Typed in the terminal", 26, True)
    a.term(20, 64, 270, 110, ["$ alias h=..."], 22, 30)
    a.arrow("M300 119H350")
    a.rect(360, 64, 260, 110, RED, 12); a.text(490, 112, "close it:", 24, True); a.text(490, 146, "the alias is gone", 24)
    a.text(320, 236, "Written in ~/.bashrc", 26, True)
    a.file(40, 266, 150, 170, AMBER); a.text(115, 462, ".bashrc", 22, True, mono=True)
    a.arrow("M200 350H250", "#15803d")
    for y in (262, 368):
        a.term(260, y, 360, 92, ["$ h"], 24, 30, title="New terminal")
        a.tick(580, y + 62, 18)
    a.save("bashrc-keeps-it.svg")

    a = Art("Bash runs the command inside $( ) first")
    a.text(320, 46, "You type", 24, True)
    a.term(40, 62, 560, 70, ['$ echo "I am on $(hostname)"'], 26, 0)
    a.arrow("M320 140V178")
    a.text(320, 212, "1. The inside runs first", 24, True)
    a.term(140, 228, 360, 100, ["$ hostname", "puffin"], 26, 0, lh=40)
    a.arrow("M320 336V374")
    a.text(320, 406, "2. Then echo runs with the answer in place", 24, True)
    a.term(120, 420, 400, 50, ["I am on puffin"], 22, 0)
    a.save("inside-first.svg")

    a = Art("&& runs the next command after success, || after failure")
    a.rect(160, 24, 320, 70, GREY, 12); a.text(320, 68, "first command", 28, True)
    a.arrow("M320 102V140")
    a.rect(190, 150, 260, 66, BLUE, 12); a.text(320, 192, "exit status?", 28, True)
    a.arrow("M240 224L170 296", "#15803d"); a.arrow("M400 224L470 296", "#b91c1c")
    a.text(120, 262, "0: worked", 24, True); a.text(524, 262, "not 0: failed", 24, True)
    for x, col, sign, t in ((30, GREEN, "&&", "next one runs"), (350, RED, "||", "next one runs")):
        a.rect(x, 306, 260, 120, col, 12)
        a.text(x + 130, 358, sign, 40, True, mono=True); a.text(x + 130, 404, t, 24)
    a.text(320, 462, "With ; the next one always runs", 24, True)
    a.save("and-or.svg")

    a = Art("Settings in .bashrc make the terminal yours")
    a.text(320, 52, "Your own working place", 30, True)
    for y, col, name, line in ((84, BLUE, "A variable", 'export STATION_DIR="..."'), (210, GREEN, "A shortcut", "alias st='cd ~/station'"), (336, PURPLE, "A folder of tools", 'PATH="$PATH:$HOME/bin"')):
        a.rect(30, y, 580, 108, col, 12)
        a.text(320, y + 34, name, 24, True)
        a.term(60, y + 48, 520, 48, [line], 22, 0)
    a.save("my-terminal.svg")


def section(s):
    """Make the Shell Yours: a terminal with an alias, and three settings below it."""
    s.term(40, 20, 400, 170, ["$ alias hi='echo Hi'", "$ hi", "Hi"], 24, 32, lh=38)
    for x, col, t in ((40, BLUE, "$name"), (180, GREEN, "alias"), (320, PURPLE, "PATH")):
        s.rect(x, 220, 120, 90, col, 14)
        s.text(x + 60, 274, t, 28, True, mono=True)


TITLE = "A terminal with a short name for a command, and three tiles: variables, alias and PATH"
NAME = "section-12-make-the-shell-yours.svg"
