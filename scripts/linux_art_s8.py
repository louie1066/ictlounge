"""Linux course, Section 8: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("The ten permission signs -rw-r----- in four parts")
    a.text(320, 60, "Ten signs, four parts", 28, True)
    for i, ch in enumerate("-rw-r-----"):
        col = (GREY, BLUE, BLUE, BLUE, GREEN, GREEN, GREEN, AMBER, AMBER, AMBER)[i]
        x = 30 + i * 58
        a.rect(x, 100, 52, 72, col, 6); a.text(x + 26, 150, ch, 40, True, mono=True)
    for x, w, sx, col, l1, l2 in ((14, 128, 56, GREY, "kind", "of thing"), (162, 148, 172, BLUE, "owner", "read, write"), (330, 140, 346, GREEN, "group", "read only"), (490, 136, 520, AMBER, "others", "nothing")):
        a.arrow(f"M{sx} 180L{x + w // 2} 258")
        a.rect(x, 268, w, 90, col, 12)
        a.text(x + w // 2, 303, l1, 26, True); a.text(x + w // 2, 338, l2, 22)
    a.text(320, 420, "A dash means: this right is missing", 24, True)
    a.save("permission-letters.svg")

    a = Art("r is 4, w is 2, x is 1, so rw-r----- is 640")
    for x, col, t in ((100, BLUE, "r = 4"), (245, GREEN, "w = 2"), (390, AMBER, "x = 1")):
        a.rect(x, 30, 140, 66, col, 12); a.text(x + 70, 74, t, 30, True)
    for x, col, who, letters, sum_, num in ((30, BLUE, "owner", "rw-", "4 + 2", "6"), (230, GREEN, "group", "r--", "4", "4"), (430, AMBER, "others", "---", "nothing", "0")):
        a.rect(x, 130, 180, 250, col, 14)
        a.text(x + 90, 170, who, 26, True); a.text(x + 90, 224, letters, 40, True, mono=True)
        a.text(x + 90, 278, sum_, 26); a.text(x + 90, 358, num, 60, True)
    a.text(320, 440, "So the number is 640", 28, True)
    a.save("permission-numbers.svg")

    a = Art("Without sudo the file stays closed; sudo runs one command as root")
    a.text(320, 46, "Without sudo", 26, True)
    a.term(30, 66, 330, 56, ["$ cat /etc/shadow"], 22, 0)
    a.arrow("M372 94H422", "#b91c1c")
    a.rect(434, 66, 180, 56, RED, 10); a.text(524, 102, "denied", 26, True)
    a.text(320, 196, "With sudo", 26, True)
    a.term(30, 216, 580, 56, ["$ sudo cat /etc/shadow"], 22, 0)
    a.arrow("M150 280V316")
    a.rect(40, 326, 230, 76, AMBER, 12); a.text(155, 372, "your password", 25, True)
    a.arrow("M282 364H348")
    a.rect(360, 326, 240, 76, GREEN, 12); a.text(480, 360, "this one command", 23, True); a.text(480, 390, "runs as root", 23, True)
    a.text(320, 448, "The next command runs as you again", 24, True)
    a.save("sudo-one-command.svg")

    a = Art("A shared folder for a team: owner and group may use it, others may not")
    a.folder(200, 30, 240, 150, AMBER, "reports", 30)
    for x, col, who, name, right, num in ((30, BLUE, "owner", "robin", "rwx", "7"), (230, GREEN, "group", "rangers", "rwx", "7"), (430, RED, "others", "everyone else", "---", "0")):
        a.arrow(f"M320 190L{x + 90} 226")
        a.rect(x, 234, 180, 180, col, 14)
        a.text(x + 90, 270, who, 26, True); a.text(x + 90, 304, name, 22)
        a.text(x + 90, 352, right, 36, True, mono=True); a.text(x + 90, 398, num, 34, True)
    a.text(320, 456, "chmod 770 reports", 26, True, mono=True)
    a.save("shared-folder.svg")


def section(s):
    """Permissions and Users: a file with a big padlock, and three people."""
    s.file(40, 40, 160, 200, WHITE)
    s.rect(210, 140, 140, 110, AMBER, 14)
    s.path("M240 140V106a40 40 0 0 1 80 0V140", AMBER[1], sw=12)
    s.circle(280, 184, 14, GREY, 3); s.rect(274, 194, 12, 30, GREY, 3, 2)
    for x, col in ((90, BLUE), (210, GREEN), (330, PURPLE)):
        s.circle(x + 20, 272, 18, col, 3); s.rect(x - 8, 296, 56, 32, col, 14)


TITLE = "A file, a padlock and three users: who may open it?"
NAME = "section-8-permissions-and-users.svg"
