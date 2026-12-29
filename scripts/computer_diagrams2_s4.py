"""Pictures of Section 4 of Computer Basics Intermediate (A Faster PC): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *

W, H = 480, 340


def three_busy_meters():
    s = Sheet("Three bars for CPU, memory and disk, with the CPU bar nearly full", "blue")
    s.add(T(320, 56, "Which one is full?", 30))
    for x, name, level, tone in ((150, "CPU", .95, "amber"), (320, "Memory", .45, "blue"), (490, "Disk", .2, "green")):
        c = TONES[tone]
        s.add(card(x - 50, 100, 100, 270, 16), R(x - 36, 114, 72, 242, "#e5ebf4", 10))
        hh = 242 * level
        s.add(R(x - 36, 356 - hh, 72, hh, v(c[2], c[3]), 10), tag(x, 410, name, 24, 130, tone))
    s.add(G(228, 140, 1, spark(0, 0, 1.6)))
    return s


def startup_queue():
    s = Sheet("A queue of four apps waiting beside a PC that is starting", "purple")
    s.add(T(320, 56, "Too many at the start", 30))
    s.add(monitor(520, 340, 170, 120, C(520, 246, 24, "none", "#2360d8", 8, ' stroke-dasharray="100 60"')))
    s.add(R(20, 346, 600, 8, "#c4cddb", 4))
    for i, (art, tone) in enumerate(((note(), "purple"), (play(), "green"), (envelope(), "blue"), (gear(), "amber"))):
        x = 75 + i * 100
        c = TONES[tone]
        s.add(card(x - 40, 240, 80, 88, 16), R(x - 40, 240, 80, 88, "none", 16, c[2], 3), G(x, 284, .7 if i != 2 else .6, art))
    s.add(arrow(90, 394, 420, 394, "grey", 10))
    s.add(tag(320, 440, "Each one takes a turn", 24))
    return s


def downloads_trap():
    s = Sheet("An open Downloads folder holding a seed order and a photo, with a sign that says look first", "amber")
    s.add(T(320, 58, "Downloads", 32))
    s.add(SH(P("M90 130H260L285 160H550V390H90Z", v("#f5b942", "#cf8410"))))
    s.add(G(230, 240, 1.7, paper((46, 38, 44, 28)), -6))
    s.add(G(400, 240, 1.7, photo(G(0, -4, .5, scene()), 80, 70), 7))
    s.add(SH(P("M75 290H565L545 400H95Z", v("#ffdc82", "#f2ac2c"))))
    s.add(tag(230, 345, "Seed order", 22), tag(410, 345, "Bench photo", 22))
    s.add(G(320, 438, 1, pill(0, 0, "Look before you delete", "amber", 24)))
    return s


def scary_popup():
    s = Sheet("A red pop-up shouting about errors and asking for money, with a cross over it", "red")
    s.add(card(90, 60, 460, 300, 18), R(90, 60, 460, 64, v("#ef5b5b", "#b91c1c"), 18))
    s.add(T(320, 103, "WARNING!", 34, True, "#ffffff"))
    s.add(T(320, 182, "999 problems found", 30), T(320, 228, "Pay now to fix them", 24, False))
    s.add(R(220, 262, 200, 60, v("#3fc06b", "#15803d"), 14), T(320, 301, "Pay", 28, True, "#ffffff"))
    s.add(G(540, 74, 1, cross(34)))
    s.add(tag(320, 420, "Do not trust it", 28, tone="red"))
    return s


def scattered_and_tidy():
    s = Sheet("On a hard disk, one file is in scattered blocks, then its blocks sit side by side", "green")
    used = v("#5b9bf0", "#1f55b5")

    def grid(y, filled):
        out = card(60, y, 520, 116, 14)
        n = 0
        for r in range(2):
            for c in range(10):
                i = r * 10 + c
                x, yy = 75 + c * 50, y + 13 + r * 48
                out += R(x, yy, 40, 40, used if i in filled else "#e5ebf4", 6)
                if i in filled:
                    n += 1
                    out += T(x + 20, yy + 28, str(filled.index(i) + 1), 22, True, "#ffffff")
        return out

    s.add(T(320, 52, "Scattered", 30), grid(70, [1, 7, 4, 15, 12, 18]))
    s.add(P("M300 204H340V224H358L320 252L282 224H300Z", TONES["green"][2]))
    s.add(T(320, 296, "Tidy", 30), grid(314, [0, 1, 2, 3, 4, 5]))
    s.add(T(320, 464, "One file, six pieces", 22, False))
    return s


def failing_drive():
    s = Sheet("A drive with a warning sign, an arrow to a second drive that holds the backup", "red")
    def drive(x, y):
        return (card(x - 85, y - 110, 170, 220, 18) + R(x - 68, y - 93, 136, 186, v("#e6ecf5", "#aab6c9"), 12)
                + C(x, y - 20, 52, v("#f4f7fb", "#8c99ad"), "#56647c", 2) + C(x, y - 20, 12, "#56647c") + L(f"M{x + 48} {y + 68}L{x + 12} {y + 4}", "#475569", 9))
    s.add(T(320, 60, "Back up at once", 32))
    s.add(drive(150, 250), drive(490, 250))
    warn_sign = P("M0 -38L42 34H-42Z", v("#ffe27a", "#f5a90b"), "#b86a04", 4) + T(0, 24, "!", 44)
    s.add(G(222, 148, 1, SH(warn_sign)), G(560, 148, 1.5, tick(26)))
    s.add(arrow(250, 252, 390, 252, "blue", 14))
    s.add(tag(150, 410, "Old drive", 24, tone="red"), tag(490, 410, "Safe copy", 24, tone="green"))
    return s


def section():
    s = Sheet("A garden shed desk with a monitor showing a speed dial, a stopwatch and a plant pot", "green", (W, H))
    s.add(planks(0, 0, 480, 340), window(30, 28, 120, 96))
    gauge = (R(146, 116, 188, 104, "#eef5ff", 4) + L("M190 196A50 50 0 0 1 290 196", "#c3ccda", 14) + L("M190 196A50 50 0 0 1 275 161", "#15803d", 14)
             + L("M240 196L268 166", "#141c2b", 6) + C(240, 196, 9, "#141c2b"))
    s.add(R(0, 270, 480, 70, v("#c99a6b", "#a5774c")), desk_front(40, 262, 400, 18, 60))
    s.add(monitor(240, 262, 210, 124, gauge))
    s.add(keyboard(240, 300, 150, 28), pot_plant(400, 262, 1.1))
    s.add(G(92, 228, 1, clock(32, 10, 10)), R(86, 186, 12, 10, "#475569", 2))
    return s


LESSON = {"three-busy-meters.svg": three_busy_meters, "startup-queue.svg": startup_queue, "downloads-trap.svg": downloads_trap,
          "scary-popup.svg": scary_popup, "scattered-and-tidy.svg": scattered_and_tidy, "failing-drive-back-up.svg": failing_drive}
