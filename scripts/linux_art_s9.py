"""Linux course, Section 9: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("tar packs a folder into one archive, lists it and extracts it into another folder")
    a.folder(30, 60, 170, 120, AMBER, "sightings", 24)
    a.arrow("M215 125H385")
    a.text(300, 105, "tar -czf", 24, True, mono=True)
    a.rect(400, 50, 210, 140, PURPLE, 14); a.text(505, 112, "sightings", 26, True); a.text(505, 146, ".tar.gz", 26, True)
    a.arrow("M505 198V296")
    a.text(490, 255, "tar -xzf -C test", 22, True, mono=True, anchor="end")
    a.folder(400, 306, 210, 140, GREEN, "test", 28)
    a.rect(30, 270, 250, 150, WHITE, 12); a.text(155, 310, "tar -tzf", 24, True, mono=True)
    a.text(155, 352, "lists the names,", 22); a.text(155, 386, "takes nothing out", 22)
    a.save("tar-pack-unpack.svg")

    a = Art("gzip replaces one file with a .gz file; zip puts many files in one file and keeps them")
    a.text(320, 46, "gzip: one file", 28, True)
    a.file(70, 70, 90, 110); a.text(115, 212, "a.log", 22, mono=True)
    a.arrow("M190 125H420"); a.text(305, 108, "gzip", 24, True, mono=True)
    a.file(450, 70, 90, 110, BLUE); a.text(495, 212, "a.log.gz", 22, mono=True)
    a.text(305, 162, "a.log is gone", 22)
    a.text(320, 270, "zip: many files", 28, True)
    for x in (36, 96, 156):
        a.file(x, 294, 50, 70)
    a.arrow("M230 330H420"); a.text(325, 312, "zip -r", 24, True, mono=True)
    a.rect(450, 290, 100, 90, AMBER, 12); a.text(500, 344, "zip", 28, True)
    a.text(325, 372, "the files stay", 22)
    a.text(320, 444, "Windows and Mac open zip files", 24, True)
    a.save("gzip-and-zip.svg")

    a = Art("A symbolic link holds a path to a file")
    a.rect(30, 60, 220, 90, PURPLE, 12); a.text(140, 98, "latest.log", 24, True, mono=True); a.text(140, 130, "the link", 22)
    a.arrow("M262 105H378"); a.text(320, 88, "path", 22, True)
    a.rect(390, 60, 230, 90, BLUE, 12); a.text(505, 98, "wednesday.log", 22, True, mono=True); a.text(505, 130, "the real file", 22)
    a.rect(30, 200, 280, 220, GREEN, 14); a.text(170, 240, "Delete the link", 25, True)
    a.tick(170, 310, 38); a.text(170, 390, "the file stays", 24)
    a.rect(340, 200, 280, 220, RED, 14); a.text(480, 240, "Delete the file", 25, True)
    a.cross(480, 310, 38); a.text(480, 390, "the link is broken", 24)
    a.save("link-points-to-path.svg")

    a = Art("Test a backup: pack, unpack somewhere else and compare")
    a.folder(30, 50, 170, 120, AMBER, "station", 26)
    a.arrow("M215 110H400"); a.text(307, 92, "1. pack", 24, True)
    a.rect(415, 50, 195, 120, PURPLE, 14); a.text(512, 102, "backup", 26, True); a.text(512, 138, ".tar.gz", 26, True)
    a.arrow("M512 180V268"); a.text(495, 232, "2. unpack", 24, True, anchor="end")
    a.folder(415, 278, 195, 120, GREEN, "check", 26)
    a.arrow("M400 338H215", both=True); a.text(307, 320, "3. diff -r", 24, True)
    a.folder(30, 278, 170, 120, AMBER, "station", 26)
    a.tick(160, 444, 18); a.text(190, 452, "no output means: the same", 24, True, anchor="start")
    a.save("tested-backup.svg")


def section(s):
    """Archives and Disk Space: folders going into a box, and a disk bar."""
    for i, x in enumerate((30, 60, 90)):
        s.folder(x, 30 + i * 36, 130, 90, (AMBER, BLUE, GREEN)[i])
    s.path("M240 130h70m-18 -16l18 16l-18 16", LINE, sw=8)
    s.rect(330, 70, 120, 130, PURPLE, 12); s.rect(376, 70, 28, 130, GREY, 2, 3)
    s.rect(40, 260, 400, 46, WHITE, 10); s.rect(40, 260, 300, 46, BLUE, 10)


TITLE = "Folders packed into one box, above a bar that shows how full a disk is"
NAME = "section-9-archives-and-disk-space.svg"
