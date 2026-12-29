"""Pictures of Section 8 of Computer Basics Intermediate (Find and Fix): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


def head(x, y, t, tone, size=28):
    return T(x, y, t, size, True, TONES[tone][3])


def printer(x, y, s=1):
    """A small printer, centred on x, y."""
    art = (SH(R(-44, -52, 88, 40, "#ffffff", 4, "#7c8aa2", 2)) + SH(R(-66, -20, 132, 58, v("#5a6b86", "#2a364b"), 10))
           + SH(R(-42, 16, 84, 40, "#ffffff", 4, "#7c8aa2", 2)) + lines(-28, 30, (56, 40), 12, "#c3ccda", 5) + C(46, -2, 5, "#7cf29a"))
    return G(x, y, s, art)


def magnifier_at(x, y, s=1):
    return G(x, y, s, L("M22 22L52 52", "#8a5a30", 14) + C(0, 0, 32, "#dff3ff", "#2a364b", 7) + L("M-18 -8a22 22 0 0 1 18 -13", "#ffffff", 5))


def speaker(x, y, s=1, crossed=False):
    art = P("M-34 -16H-14L14 -40V40L-14 16H-34Z", v("#5a6b86", "#2a364b"), "#19202f", 2.5)
    if crossed:
        art += L("M28 -16L60 16M60 -16L28 16", "#d62f2f", 9)
    else:
        art += L("M28 -18Q44 0 28 18M42 -30Q70 0 42 30", "#2360d8", 6)
    return G(x, y, s, art)


def clock(x, y, r):
    return C(x, y, r, v("#ffffff", "#e3eaf4"), "#334155", 6) + L(f"M{x} {y - r * .6}V{y}L{x + r * .45} {y + r * .3}", INK, 6)


# ---------- 1. Change one thing, then test ----------
def change_one_thing():
    s = Sheet("A loop of four steps: read the message, change one thing, test, then keep or undo", "blue", (640, 480))
    for x, y, t, tone in ((170, 80, "1 Read", "blue"), (470, 80, "2 Change one", "amber"), (470, 400, "3 Test", "green"), (170, 400, "4 Keep or undo", "purple")):
        s.add(panel(x - 125, y - 48, 250, 96, tone, 22), head(x, y + 10, t, tone))
    s.add(arrow(303, 80, 337, 80, "blue", 8), arrow(470, 140, 470, 340, "amber", 10), arrow(337, 400, 303, 400, "green", 8), arrow(170, 340, 170, 140, "purple", 10))
    s.add(magnifier_at(310, 230, 1.6))
    return s


# ---------- 2. A driver in the middle ----------
def driver_in_the_middle():
    s = Sheet("A driver standing between Windows and a printer, passing messages both ways", "grey", (640, 440))
    s.add(panel(16, 100, 176, 210, "blue", 22), panel(232, 100, 176, 210, "amber", 22), panel(448, 100, 176, 210, "green", 22))
    s.add(SH(R(46, 138, 116, 90, "#ffffff", 8, "#1f55b5", 3)), R(46, 138, 116, 22, v("#5b9bf0", "#1f55b5"), 8), lines(60, 178, (86, 62, 74), 16, "#b6c2d4", 6))
    s.add(R(286, 150, 68, 68, v("#39435a", "#141a27"), 8)
          + "".join(R(294 + i * 20, 138, 10, 12, "#c99a2c", 2) + R(294 + i * 20, 218, 10, 12, "#c99a2c", 2) for i in range(3)))
    s.add(printer(536, 184, 1))
    s.add(head(104, 284, "Windows", "blue"), head(320, 284, "Driver", "amber"), head(536, 284, "Printer", "green"))
    s.add(arrow(120, 68, 520, 68, "blue", 9), arrow(520, 348, 120, 348, "green", 9))
    s.add(T(320, 48, "Print this page", 24, True, TONES["blue"][3]), T(320, 390, "Paper is out", 24, True, TONES["green"][3]))
    return s


# ---------- 3. Safe Mode: only the basics ----------
def blocks(x, y, n):
    cols = ("#5b9bf0", "#5b9bf0", "#5b9bf0", "#ffb03c", "#9b6cf0", "#ff7a70", "#ffb03c", "#9b6cf0", "#ff7a70")
    return "".join(SH(R(x + (i % 3) * 66, y + (i // 3) * 58, 56, 48, cols[i], 8)) for i in range(n))


def safe_mode_few_parts():
    s = Sheet("A normal start loads many extra parts, while Safe Mode loads only the basic ones", "grey", (640, 440))
    s.add(panel(16, 20, 296, 400, "purple", 22), panel(328, 20, 296, 400, "green", 22))
    s.add(head(164, 72, "Normal start", "purple"), head(476, 72, "Safe Mode", "green"))
    s.add(blocks(70, 110, 9), blocks(382, 110, 3))
    s.add(G(164, 340, 1, T(0, 0, "Basics and extras", 24, True)), G(476, 340, 1, T(0, 0, "Basics only", 24, True)))
    s.add(T(164, 384, "Apps, new drivers", 22, False), T(476, 384, "Fewer suspects", 22, False))
    return s


# ---------- 4. Find the key first ----------
def key_before_trouble():
    s = Sheet("A 48-digit recovery key written on paper, beside a phone and a padlock", "amber", (640, 440))
    s.add(SH(R(40, 90, 390, 260, "#ffffff", 14, "#9a5a06", 2.5)), T(235, 140, "Recovery key", 30, True, TONES["amber"][3]))
    for row, groups in enumerate((("••••••", "••••••", "••••••"), ("••••••", "••••••", "••••••"), ("••••••", "••••••"))):
        for i, g in enumerate(groups):
            s.add(T(120 + i * 115, 192 + row * 42, g, 30, True, INK))
    s.add(T(235, 326, "48 digits", 24, False))
    s.add(G(528, 210, 1, SH(R(-62, -115, 124, 230, v(*DARK), 18)) + R(-52, -96, 104, 188, v("#ffffff", "#e3edfb"), 8) + G(0, -4, 1.1, lock())))
    s.add(T(320, 410, "Find it before trouble", 28, True, TONES["amber"][3]))
    return s


# ---------- 5. Smallest repair first ----------
def smallest_repair_first():
    s = Sheet("A staircase of repairs: restart at the bottom, then restore, reinstall and reset at the top", "blue", (640, 460))
    for i, (t, tone) in enumerate((("Restart", "green"), ("Restore", "blue"), ("Reinstall", "amber"), ("Reset", "red"))):
        x, top = 24 + i * 150, 320 - i * 70
        s.add(panel(x, top, 142, 420 - top, tone, 14), head(x + 71, top + 46, t, tone, 26))
    s.add(arrow(60, 250, 390, 76, "grey", 10))
    s.add(T(170, 80, "Start at the", 26, True), T(170, 114, "bottom step", 26, True))
    return s


# ---------- 6. Back to a restore point ----------
def restore_point_timeline():
    s = Sheet("A line of days with a flag at a restore point and an arrow going back to it from today", "green", (640, 420))
    s.add(L("M50 260H590", "#64748b", 10))
    for x in (90, 205, 320, 435, 550):
        s.add(C(x, 260, 14, "#ffffff", "#334155", 5))
    s.add(L("M205 246V140", "#17663a", 7), SH(P("M208 140L282 164L208 190Z", v("#8fe0a8", "#2f9a55"), "#0f5c2c", 2.5)))
    s.add(C(550, 260, 16, "#d62f2f", "#ffffff", 4))
    s.add(L("M550 228C520 50 320 60 280 128", "#2360d8", 9), head_at(264, 152, 120, "blue", 1.3))
    s.add(T(205, 312, "Restore point", 26, True, TONES["green"][3]), T(550, 312, "Today", 26, True, TONES["red"][3]))
    s.add(T(320, 376, "Go back to a day that worked", 26, True))
    return s


# ---------- 7. Ivan's two problems ----------
def ivans_two_problems():
    s = Sheet("Ivan's PC with two problems: it is slow to start and its speaker is faulty", "grey", (640, 440))
    s.add(panel(16, 40, 196, 250, "amber", 22), panel(428, 40, 196, 250, "red", 22))
    s.add(G(320, 270, 1, monitor(0, 0, 180, 120)))
    s.add(G(320, 352, 1.05, keyboard(0, 0)))
    s.add(clock(114, 140, 56), speaker(510, 140, 1.1, True))
    s.add(head(114, 254, "Slow start", "amber"), head(526, 254, "Bad sound", "red"))
    s.add(T(320, 408, "Two faults, one at a time", 28, True))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A garden bench with a laptop, a magnifying glass, a spanner and a notepad", "green", (W, H))
    s.add(planks(0, 250, 480, 90))
    s.add(pot_plant(424, 250, 1.3))
    s.add(G(210, 262, 1.5, laptop_open(0, 0)))
    s.add(SH(R(36, 262, 96, 62, "#ffffff", 6, "#7c8aa2", 2)), lines(48, 278, (70, 56, 64), 14, "#b6c2d4", 5))
    s.add(G(342, 252, 1.15, magnifier_at(0, 0)))
    s.add(G(350, 312, 1, SH(P("M-60 -8H20Q28 -24 48 -20L36 -8V6L48 18Q28 24 20 8H-60Q-70 0 -60 -8Z", v(*METAL), "#475569", 2)), -8))
    return s


LESSON = {"change-one-thing.svg": change_one_thing, "driver-in-the-middle.svg": driver_in_the_middle, "safe-mode-few-parts.svg": safe_mode_few_parts,
          "key-before-trouble.svg": key_before_trouble, "smallest-repair-first.svg": smallest_repair_first,
          "restore-point-timeline.svg": restore_point_timeline, "ivans-two-problems.svg": ivans_two_problems}
