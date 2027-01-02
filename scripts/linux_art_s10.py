"""Linux course, Section 10: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("Three processes, each with its number, its owner and its program")
    a.text(320, 60, "Each process has a number and an owner", 27, True)
    for x, t in ((115, "PID"), (295, "owner"), (500, "program")):
        a.text(x, 122, t, 25, True)
    for y, col, pid, who, prog in ((144, BLUE, "801", "nestcam", "nestcam"), (232, GREEN, "2415", "robin", "camera-sync"), (320, AMBER, "2731", "robin", "thumbnailer")):
        a.rect(30, y, 580, 74, col, 12)
        a.text(115, y + 47, pid, 30, True, mono=True); a.text(295, y + 46, who, 25, mono=True); a.text(500, y + 46, prog, 24, True, mono=True)
    a.text(320, 446, "PID means process ID", 25, True)
    a.save("processes-pid.svg")

    a = Art("kill asks a program to stop, and kill -9 forces it")
    for x, col, cmd, sig, l1, l2, l3 in ((20, GREEN, "kill 2415", "TERM: please stop", "The program", "can save,", "then it stops"), (330, RED, "kill -9 2415", "KILL: stop now", "The system ends", "it at once.", "Nothing is saved")):
        a.term(x, 30, 290, 74, ["$ " + cmd], 24, 0)
        a.arrow(f"M{x + 145} 112V160")
        a.rect(x, 168, 290, 66, col, 12); a.text(x + 145, 210, sig, 24, True)
        a.arrow(f"M{x + 145} 242V290")
        a.rect(x, 298, 290, 120, col, 12)
        for i, t in enumerate((l1, l2, l3)):
            a.text(x + 145, 332 + i * 33, t, 23, i == 2)
    a.text(320, 458, "Try the gentle way first", 25, True)
    a.save("term-or-kill.svg")

    a = Art("A job can be in front, paused or in the background")
    a.rect(30, 40, 250, 100, BLUE, 14); a.text(155, 82, "In front", 27, True); a.text(155, 116, "you wait for it", 22)
    a.rect(360, 40, 250, 100, AMBER, 14); a.text(485, 82, "Paused", 27, True); a.text(485, 116, "it waits for you", 22)
    a.rect(195, 330, 250, 100, GREEN, 14); a.text(320, 372, "Background", 27, True); a.text(320, 406, "it works, you type", 22)
    a.arrow("M288 90H352"); a.text(320, 172, "Ctrl + Z pauses", 23, True)
    a.arrow("M500 148L410 322"); a.text(478, 260, "bg", 30, True, mono=True, anchor="start")
    a.arrow("M230 322L140 148"); a.text(160, 260, "fg", 30, True, mono=True, anchor="end")
    a.text(320, 468, "sleep 60 & starts here at once", 22, True)
    a.save("jobs-front-back.svg")

    a = Art("A service has two settings: running now, and starting with the computer")
    a.text(320, 62, "A service: two separate settings", 28, True)
    for x, col, t, l1, c1, c2 in ((20, GREEN, "active", "Does it run now?", "start", "stop"), (330, PURPLE, "enabled", "At every start?", "enable", "disable")):
        a.rect(x, 96, 290, 150, col, 16); a.text(x + 145, 152, t, 34, True); a.text(x + 145, 208, l1, 24)
        a.arrow(f"M{x + 145} 326V258")
        a.term(x + 25, 332, 240, 108, [c1, c2], 24, 0, lh=40)
    a.text(320, 296, "change with", 23, True)
    a.save("service-now-or-boot.svg")


def section(s):
    """Programs and Services: a terminal with a process list and two gears."""
    s.term(36, 24, 300, 200, ["$ pgrep -l cam", "801 nestcam", "2415 camera-sync"], 21, 32, lh=42)
    for cx, cy, r, col in ((380, 210, 56, GREEN), (300, 270, 38, AMBER)):
        for k in range(8):
            s.raw(f'<rect x="{cx - 9}" y="{cy - r - 14}" width="18" height="22" rx="4" fill="{col[1]}" transform="rotate({k * 45} {cx} {cy})"/>')
        s.circle(cx, cy, r, col) if hasattr(s, "circle") else s.rect(cx - r, cy - r, 2 * r, 2 * r, col, r)
        s.rect(cx - r / 3, cy - r / 3, 2 * r / 3, 2 * r / 3, WHITE, r / 3)


TITLE = "A terminal with a list of processes, and two gears that stand for services"
NAME = "section-10-programs-and-services.svg"
