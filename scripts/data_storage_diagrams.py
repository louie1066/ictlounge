"""Draws the pictures for the Data Storage and Backing Up Data lesson (our own artwork, no brand names or logos).
Uses the shared Unit 2 and Unit 3 drawings. Run: python3 scripts/data_storage_diagrams.py"""
from unit_3_drawings import *
save = saver("storage")

def read_write():            # saving to and opening from a hard disk
    b = G(690, 280, 4.4, turn(12, hdd())) + block(270, 160, 480, 200, "#fde047") + block(270, 400, 480, 200, "#7dd3fc", a=180)
    b += rich(230, 154, "*Write / Save*", 42, "middle") + rich(230, 200, "(add files to disk)", 36, "middle") + rich(310, 394, "*Read / Open*", 42, "middle") + rich(310, 440, "(access files)", 36, "middle")
    save("read-write", 1000, 560, b)
def ram_stick():
    b = B(0, 0, 500, 560, "#fef3c7") + B(500, 0, 500, 560, "#dcfce7") + G(250, 220, 2.8, ram()) + G(750, 220, 2.8, stick())
    b += rich(250, 400, "*RAM*", 44, "middle") + para(250, 450, ["Temporary (volatile)"], 36) + rich(750, 400, "*USB memory stick*", 44, "middle") + para(750, 450, ["Permanent (non-volatile)"], 36)
    save("ram-and-memory-stick", 1000, 560, b)
def load():                  # a program goes from the hard disk to RAM, then to the CPU, then to the screen
    code = R(-56, -78, 112, 156, "#ffffff", 4, INK, 4) + "".join(mid(0, -46 + i*29, t, 26, "#1d4ed8", True) for i, t in enumerate(("101101", "010011", "110100", "001011", "100110")))
    paint = G(0, 0, 1.9, monitor()) + R(-110, -76, 220, 116, "#ffffff", 2) + R(-110, -76, 220, 18, "#1e3a5f", 2) + C(-30, 0, 28, "#facc15", INK, 4) + P("M20 26 L52 -36 L86 26 Z", "#22c55e", INK, 4)
    b = mid(150, 44, "Software", 34, INK, True) + G(150, 140, 1, code) + G(150, 440, 1.7, hdd()) + G(560, 440, 2.1, ram()) + G(560, 150, 1.5, chip()) + G(1050, 160, 1.25, paint)
    b += ar(150, 226, 150, 336, "#b91c1c", 11, 28) + ar(242, 440, 396, 440, "#b91c1c", 11, 28) + ar(560, 380, 560, 272, "#b91c1c", 11, 28) + ar(682, 150, 850, 150, "#b91c1c", 11, 28)
    b += step(30, 566, 320, 1, ["Software is installed on", "a hard disk drive and", "stored until it is needed"]) + step(390, 566, 340, 2, ["We double-click its icon,", "and the software is copied", "into RAM"]) + step(706, 290, 286, 3, ["The CPU fetches the", "software from RAM", "and runs it"]) + step(1010, 330, 270, 4, ["The software is", "loaded, and we", "can use it"])
    save("cpu-loads-software", 1300, 704, b)
def no_disk():               # what a computer shows when it has no permanent storage to start from
    ls = [("Starting the computer...", "#ffffff"), ("CPU ................ found", "#86efac"), ("RAM ................ 8 GB OK", "#86efac"), ("Hard disk .......... not found", "#fca5a5"), ("No operating system", "#fca5a5"), ("The computer cannot start", "#fca5a5"), ("_", "#ffffff")]
    save("no-hard-disk", 800, 600, B(0, 0, 800, 600, "#1f2933", 18) + B(26, 26, 748, 548, "#0b1220", 6) + "".join(f'<text x="42" y="{98 + i*72}" font-family="Consolas, Menlo, \'Courier New\', monospace" font-size="38" textLength="{len(t)*23.6:.0f}" lengthAdjust="spacingAndGlyphs" fill="{c}" xml:space="preserve">{t}</text>' for i, (t, c) in enumerate(ls)))
def copies():                # original on the left, two copies on the right
    b = mid(170, 50, "Original", 42, INK, True) + G(170, 240, 2, doc()) + block(470, 240, 270, 130, "#fde047", "Copy", 44) + mid(810, 50, "Backups", 42, INK, True) + G(870, 218, 2, doc()) + G(770, 262, 2, doc())
    save("backup-copy", 1000, 420, b)
def recover():
    b = f'<rect x="40" y="96" width="300" height="250" rx="10" fill="#fef2f2" stroke="#b91c1c" stroke-width="7" stroke-dasharray="18 14"/>' + para(190, 190, ["*Original data*", "*lost or*", "*damaged*"], 40)
    b += block(510, 222, 290, 130, "#86efac", a=180) + mid(526, 236, "Recover", 42, INK, True) + mid(810, 50, "Backup", 42, INK, True) + G(810, 230, 2, doc())
    save("backup-recover", 1000, 420, b)
def disc_drive():            # which part is the device and which part is the medium
    b = G(330, 270, 1.75, drive()) + G(655, 430, 2.1, disc("DVD", "4.7 GB"))
    b += lead(560, 92, 380, 160) + tag(600, 70, 360, ["The disc drive is the", "*storage device*"], 36) + lead(250, 520, 545, 450) + tag(210, 535, 390, ["The DVD disc is the", "*storage medium*"], 36)
    save("disc-drive-and-disc", 800, 600, b)
def loss():                  # virus, fire and hacker
    b = ""
    for x, art, s, name, col in ((170, virus(), 1.45, "Virus", "#f3e8ff"), (500, flame(), 1.5, "Fire", "#ffedd5"), (830, hacker(), 1.4, "Hacker", "#e2e8f0")):
        b += B(x - 155, 10, 310, 540, col, 16) + G(x - 42, 190, 2.05, doc()) + G(x + 50, 290, s, art) + mid(x, 500, name, 44, INK, True)
    save("ways-to-lose-data", 1000, 560, b)
def two_places():            # the original burns with the building, but the backup is somewhere else
    b = B(0, 500, 1100, 120, "#d9f99d") + G(270, 340, 1.5, house("#e7e5e4", "#57534e")) + G(270, 430, .95, doc("bad")) + G(140, 400, 1.7, flame()) + G(400, 400, 1.7, flame()) + G(270, 170, 1.7, flame())
    b += G(830, 340, 1.5, house()) + G(830, 430, .95, doc()) + G(930, 300, .8, tick())
    b += mid(270, 572, "Original: destroyed by fire", 38, "#991b1b", True) + mid(830, 572, "Backup: safe", 38, "#14532d", True)
    save("backup-in-another-place", 1100, 616, B(0, 0, 1100, 500, "#eff6ff") + b)

if __name__ == "__main__":
    save("storage-device", 1200, 390, io_flow("st"))
    for f in (read_write, ram_stick, load, no_disk, copies, recover, disc_drive, loss, two_places): f()
