"""Linux course, Section 4: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("cp makes a second file with the same text")
    a.term(40, 30, 560, 78, ["$ cp notes.txt backup.txt"], 28, 0)
    a.file(110, 160, 110, 140); a.file(420, 160, 110, 140, GREEN)
    a.arrow("M245 230H395", "#15803d", "copy", 320, 212, 24)
    a.text(165, 340, "notes.txt", 24, True, mono=True); a.text(475, 340, "backup.txt", 24, True, mono=True)
    a.text(165, 378, "the source", 23); a.text(475, 378, "the destination", 23)
    a.text(165, 410, "stays here", 23); a.text(475, 410, "is new", 23)
    a.text(320, 456, "The source is first, the destination is last", 23, True)
    a.save("copy-with-cp.svg")

    a = Art("mv renames a file, or moves it")
    a.rect(20, 20, 600, 190, BLUE, 16); a.text(320, 56, "Rename: same folder, new name", 25, True)
    a.file(110, 80, 60, 74); a.file(470, 80, 60, 74)
    a.arrow("M215 118H425")
    a.text(140, 188, "draft.txt", 22, mono=True); a.text(500, 188, "final.txt", 22, mono=True)
    a.rect(20, 230, 600, 230, GREEN, 16); a.text(320, 268, "Move: new folder", 25, True)
    a.folder(60, 290, 180, 120, AMBER); a.folder(400, 290, 180, 120, AMBER)
    a.file(120, 320, 54, 70, edge="#b91c1c", dash="7 6", lines=False); a.file(466, 320, 54, 70)
    a.arrow("M265 355H375", "#15803d")
    a.text(150, 440, "old notes", 22, True); a.text(490, 440, "reports", 22, True)
    a.save("move-and-rename.svg")

    a = Art("Deleting with the mouse and with rm")
    a.text(320, 42, "Delete with the mouse", 26, True)
    a.file(90, 72, 70, 90); a.arrow("M190 116H410"); a.bin(450, 78)
    a.arrow("M440 166Q300 230 170 172", "#15803d"); a.text(310, 236, "can come back", 23, True, fill="#15803d")
    a.text(482, 188, "Trash", 22)
    a.path("M30 260H610", "#94a3b8", sw=3, dash="8 8")
    a.text(320, 300, "Delete with rm", 26, True)
    a.file(90, 328, 70, 90); a.arrow("M190 372H410", "#b91c1c")
    a.file(450, 328, 70, 90, edge="#b91c1c", dash="7 6", lines=False); a.cross(485, 373, 22)
    a.text(485, 450, "gone for good", 23, True, fill="#b91c1c"); a.text(190, 450, "no Trash, no undo", 23)
    a.save("rm-no-trash.svg")

    a = Art("One space makes two targets for rm")
    a.term(60, 26, 520, 82, ["$ rm -rf station /old"], 32, 0)
    a.arrow("M300 118L190 190", "#b91c1c"); a.arrow("M440 118L460 190", "#b91c1c")
    a.folder(100, 200, 180, 130, RED, "station", 28)
    a.folder(370, 200, 180, 130, GREY, "/old", 28, dash="8 6")
    a.text(190, 370, "all your work", 23, True); a.text(190, 402, "is deleted", 23, True, fill="#b91c1c")
    a.text(460, 370, "does not exist,", 23); a.text(460, 402, "and -f is silent", 23)
    a.text(320, 456, "You meant station/old, with no space", 25, True)
    a.save("rm-stray-space.svg")

    a = Art("Three steps before you delete: pwd, ls, rm")
    for i, (cmd, t, col) in enumerate((("pwd", "Where am I?", BLUE), ("ls", "What is there?", AMBER), ("rm", "Delete it", RED))):
        y = 30 + i * 150
        a.rect(60, y, 520, 108, col, 14)
        a.circle(112, y + 54, 26, WHITE); a.text(112, y + 64, str(i + 1), 28, True)
        a.term(160, y + 24, 130, 60, [cmd], 28, 0)
        a.text(435, y + 63, t, 28, True)
        if i < 2:
            a.arrow(f"M320 {y + 112}V{y + 144}")
    a.save("check-before-you-delete.svg")


def section(s):
    """Copy, Move and Delete: a file is copied into a folder, and a bin crossed out."""
    s.file(40, 70, 100, 130)
    s.arrow("M160 135H250", "#15803d")
    s.folder(270, 70, 180, 140, AMBER)
    s.file(325, 105, 70, 90)
    s.term(40, 234, 230, 80, ["$ cp a b"], 28, 0)
    s.bin(355, 238, 60, 72); s.cross(428, 250, 22)


TITLE = "A file being copied into a folder, a terminal with the command cp, and a crossed out bin"
NAME = "section-4-copy-move-and-delete.svg"
