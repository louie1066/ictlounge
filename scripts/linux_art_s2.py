"""Linux course, Section 2: diagrams. See linux_art.py."""
from linux_art import *


def joins(a, x, y, xs, yy):
    """Lines from the bottom of a folder at (x, y) to the tops of the folders below it, at the x places xs and height yy."""
    mid = (y + yy) // 2
    a.path(f"M{x} {y}V{mid}M{min(xs + [x])} {mid}H{max(xs + [x])}" + "".join(f"M{k} {mid}V{yy}" for k in xs), LINE, sw=3)


def draw():
    a = Art("The tree of folders, from / at the top")
    a.folder(270, 14, 100, 64, AMBER, "/", 30)
    joins(a, 320, 78, [80, 240, 400, 560], 110)
    for x, name, col in ((80, "etc", AMBER), (240, "home", GREEN), (400, "tmp", AMBER), (560, "var", AMBER)):
        a.folder(x - 60, 110, 120, 62, col, name, 24)
    joins(a, 240, 172, [240], 204)
    a.folder(180, 204, 120, 62, GREEN, "robin", 24)
    a.text(320, 244, "your home folder ~", 22, True, anchor="start", fill=GREEN[1])
    joins(a, 240, 266, [160, 380], 298)
    a.folder(95, 298, 130, 62, GREEN, "station", 24)
    a.file(352, 298, 56, 66)
    a.text(420, 340, "notes.txt", 22, anchor="start")
    joins(a, 160, 360, [90, 250, 450], 400)
    for x, name, w in ((90, "logs", 130), (250, "photos", 140), (450, "sightings", 160)):
        a.folder(x - w // 2, 400, w, 62, BLUE, name, 24)
    a.save("folder-tree.svg")

    a = Art("One line of ls -l, part by part")
    a.text(320, 42, "One line of ls -l", 28, True)
    for i, (value, label, col) in enumerate((("-rw-rw-r--", "type and permissions", PURPLE), ("1", "count of links", GREY), ("robin robin", "owner and group", GREEN),
                                             ("30", "size in bytes", AMBER), ("Jun  9 09:42", "last changed", BLUE), ("ladder.txt", "name", RED))):
        y = 66 + i * 68
        a.rect(30, y, 250, 56, (DARK, "#475569"), 8, 3)
        a.text(155, y + 37, value, 26, mono=True, fill="#ffffff")
        a.arrow(f"M292 {y + 28}H332")
        a.rect(340, y, 270, 56, col, 10)
        a.text(475, y + 36, label, 23, True)
    a.save("ls-long-line.svg")

    a = Art("How cd moves between folders")
    a.folder(240, 20, 160, 78, GREEN, "robin ~", 26)
    a.folder(240, 190, 160, 78, AMBER, "station", 26)
    a.folder(30, 360, 160, 78, BLUE, "photos", 26)
    a.folder(450, 360, 160, 78, BLUE, "logs", 26)
    a.path("M320 98V190M280 268L150 360M360 268L490 360", "#94a3b8", sw=3, dash="8 8")
    a.arrow("M100 352Q100 230 232 226", "#1d4ed8"); a.text(110, 222, "cd ..", 26, True, mono=True, fill="#1d4ed8")
    a.arrow("M408 226Q540 230 540 352", "#15803d"); a.text(535, 222, "cd logs", 26, True, mono=True, fill="#15803d")
    a.arrow("M442 420H200", "#6d28d9"); a.text(320, 404, "cd -", 26, True, mono=True, fill="#6d28d9")
    a.text(320, 456, "back to where you were", 22)
    a.arrow("M232 210Q150 150 232 74", "#b91c1c"); a.text(150, 142, "cd", 28, True, mono=True, fill="#b91c1c")
    a.text(150, 174, "go home", 22)
    a.save("cd-moves.svg")

    a = Art("A full path and a short path to the same folder")
    a.folder(240, 16, 160, 74, AMBER, "station", 26)
    a.folder(50, 160, 180, 74, GREEN, "reports", 26)
    a.folder(410, 160, 180, 74, BLUE, "sightings", 26)
    a.path("M320 90V125M140 125H500M140 125V160M500 125V160", LINE, sw=3)
    a.text(140, 266, "you are here", 24, True, fill=GREEN[1])
    a.text(500, 266, "you want this", 24, True, fill=BLUE[1])
    a.rect(20, 286, 600, 82, AMBER, 12)
    a.text(320, 316, "Full path: starts at /", 23, True)
    a.text(320, 350, "/home/robin/station/sightings", 24, mono=True)
    a.rect(20, 382, 600, 82, GREEN, 12)
    a.text(320, 412, "Short path: starts where you are", 23, True)
    a.text(320, 446, "../sightings", 24, mono=True)
    a.save("full-and-short-paths.svg")

    a = Art("Quotes keep a name with a space together")
    a.term(40, 24, 560, 62, ["$ cd old notes"], 28, 0)
    a.text(320, 122, "cd gets two names:", 24, True)
    a.rect(130, 138, 130, 56, RED, 10); a.text(195, 175, "old", 28, True, mono=True)
    a.rect(290, 138, 160, 56, RED, 10); a.text(370, 175, "notes", 28, True, mono=True)
    a.cross(505, 166, 22)
    a.path("M40 226H600", "#94a3b8", sw=3, dash="8 8")
    a.term(40, 256, 560, 62, ['$ cd "old notes"'], 28, 0)
    a.text(320, 354, "cd gets one name:", 24, True)
    a.rect(170, 370, 260, 56, GREEN, 10); a.text(300, 407, "old notes", 28, True, mono=True)
    a.tick(485, 398, 22)
    a.save("names-with-spaces.svg")


def section(s):
    """Find Your Way Around: a small folder tree with the path to one folder marked."""
    s.folder(180, 14, 120, 76, AMBER, "/", 34)
    joins(s, 240, 90, [90, 390], 132)
    s.folder(30, 132, 120, 76, GREEN, "home", 24)
    s.folder(330, 132, 120, 76, AMBER, "etc", 24)
    joins(s, 90, 208, [90, 240], 250)
    s.folder(30, 250, 120, 76, GREEN, "robin", 24)
    s.folder(180, 250, 130, 76, BLUE, "station", 24)
    s.term(330, 262, 140, 56, ["$ pwd"], 22, 0)


TITLE = "A tree of folders, from / at the top down to station, with the command pwd"
NAME = "section-2-find-your-way-around.svg"
