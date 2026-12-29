"""Pictures of Section 7 of Computer Basics Intermediate (Beat Malware): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


def words(x, y, rows, size=26, tone=None, gap=1.25):
    col = TONES[tone][3] if tone else INK
    return "".join(T(x, y + i * size * gap, t, size, True, col) for i, t in enumerate(rows))


def usb_drive(x, y, s=1):
    return G(x, y, s, SH(R(-46, -22, 70, 44, v("#5fd0a0", "#1c8a63"), 8, "#0f5c2c", 2.5)) + R(24, -14, 26, 28, v(*METAL), 2, "#475569", 2)
             + R(32, -8, 6, 6, "#475569") + R(32, 3, 6, 6, "#475569") + C(-28, 0, 5, "#ffffff"))


def cloud(x, y, s=1):
    return G(x, y, s, SH(P("M-52 24Q-78 22 -74 0Q-70 -20 -46 -16Q-40 -44 -8 -42Q20 -42 28 -18Q58 -24 68 0Q74 24 46 24Z", v("#ffffff", "#cfe1ff"), "#2360d8", 3)))


# ---------- 1. The paste trap ----------
def fake_human_check():
    s = Sheet("A fake human check box that asks you to press Win and R, paste and press Enter, marked with a red cross", "amber", (640, 480))
    s.add(SH(R(60, 30, 520, 340, "#ffffff", 18, "#475569", 3)), R(60, 30, 520, 62, v("#dfe6f0", "#c3ccda"), 18))
    s.add("".join(C(92 + i * 26, 61, 8, c) for i, c in enumerate(("#ef5b5b", "#ffc23c", "#3fc06b"))))
    s.add(T(340, 70, "Are you human?", 28, True))
    for i, t in enumerate(("Press Win and R", "Press Ctrl and V", "Press Enter")):
        y = 118 + i * 78
        s.add(R(100, y, 440, 60, "#f1f5f9", 12, "#94a3b8", 2), num(136, y + 30, i + 1, "grey", 19), T(354, y + 39, t, 28, True))
    s.add(G(556, 350, 1.7, cross(30)))
    s.add(pill(300, 424, "Close the tab", "red", 32, 300, 64))
    return s


# ---------- 2. Three scans ----------
def three_scans():
    s = Sheet("Three kinds of scan: a quick scan, a full scan and an offline scan that restarts the PC", "grey", (640, 480))
    for i, (tone, a, b) in enumerate((("blue", "Quick", "Shorter"), ("purple", "Full", "Longer"), ("green", "Offline", "Restarts"))):
        x = 14 + i * 208
        s.add(panel(x, 20, 196, 440, tone, 22), words(x + 98, 72, [a], 34, tone), words(x + 98, 420, [b], 28, tone))
    s.add(G(98, 225, 1.5, folder()), G(130, 268, 1.1, magnifier(28)))
    for dx, dy in ((-34, -50), (30, -20), (-24, 40)):
        s.add(G(320 + dx, 240 + dy, 1.15, folder()))
    s.add(G(348, 302, 1.1, magnifier(28)))
    s.add(G(528, 232, 1.05, shield(G(0, 0, 1, L("M0 -26V2M-16 -18a28 28 0 1 0 32 0", "#ffffff", 8)))))
    s.add(arc(528, 232, 82, 92, 30, 150, "green", 8), arc(528, 232, 82, 92, 210, 330, "green", 8))
    return s


# ---------- 3. Quarantine ----------
def quarantine_box():
    s = Sheet("A suspect file locked inside a box, separate from the other files, with the word Quarantine", "blue", (640, 440))
    for x, y in ((92, 140), (200, 140), (92, 272), (200, 272)):
        s.add(G(x, y, 1.1, paper()))
    s.add(words(146, 386, ["Your files"], 30, "blue"))
    s.add(panel(330, 40, 280, 300, "red", 24), R(352, 62, 236, 256, "none", 16, "#b91c1c", 5, ' stroke-dasharray="16 10"'))
    s.add(G(470, 190, 1.6, paper(art=G(0, 6, .8, cross(24)))), G(548, 284, 1.3, lock()))
    s.add(pill(470, 386, "Quarantine", "red", 30, 230, 60))
    return s


# ---------- 4. Two copies ----------
def two_backup_copies():
    s = Sheet("A PC with one copy of its files in the cloud and another on a drive that has been unplugged", "grey", (640, 480))
    s.add(panel(14, 130, 250, 260, "blue", 22), monitor(139, 300, 190, 122), words(139, 358, ["Your PC"], 30, "blue"))
    s.add(panel(380, 14, 246, 208, "teal", 22), cloud(503, 108, 1.15), words(503, 194, ["Cloud copy"], 28, "teal"))
    s.add(panel(380, 250, 246, 216, "green", 22), usb_drive(512, 330, 1.35), words(503, 408, ["Drive copy,", "unplugged"], 27, "green"))
    s.add(arrow(272, 190, 368, 130, "teal", 10))
    # the broken link to the unplugged drive
    s.add(L("M272 340H290M348 340H368", "#15803d", 10), G(319, 340, 1, cross(20)))
    return s


# ---------- 5. Clean-up order ----------
def key_art():
    return G(2, 0, 1.35, key())


def clean_up_order():
    s = Sheet("Four clean-up steps in order: disconnect, find the key, scan offline and check the history", "grey", (640, 500))
    cut = L("M-44 -8Q0 -48 44 -8M-28 10Q0 -18 28 10", "#2360d8", 9) + C(0, 30, 8, "#2360d8") + L("M-38 36L38 -36", "#c92a2a", 10)
    spots = ((12, 12, "blue", "1 Disconnect", cut), (326, 12, "amber", "2 Find the key", key_art()),
             (12, 256, "purple", "3 Scan offline", G(0, 4, .8, shield(G(-6, -8, 1.1, magnifier(22))))),
             (326, 256, "green", "4 Read history", G(0, 4, 1.4, clipboard())))
    for x, y, tone, t, art in spots:
        s.add(panel(x, y, 302, 232, tone, 22), G(x + 151, y + 96, 1.15, art), words(x + 151, y + 208, [t], 30, tone))
    return s


# ---------- 6. Passwords on a clean device ----------
def clean_device_passwords():
    s = Sheet("A clean phone used to change passwords, beside an infected PC that is crossed out", "grey", (640, 460))
    s.add(panel(14, 14, 300, 432, "red", 22), monitor(164, 260, 220, 140, R(62, 94, 204, 124, "#ffe4e4", 4) + G(164, 156, 1.6, ask("red"))),
          G(164, 156, 2.4, cross(26)), words(164, 340, ["Infected PC:", "no passwords"], 28, "red"))
    s.add(panel(326, 14, 300, 432, "green", 22), G(476, 170, 1.45, phone(G(0, -20, 1.1, lock("green")) + T(0, 46, "•••••", 28, True))),
          G(556, 76, 1.2, tick(24)), words(476, 340, ["Clean phone:", "change them"], 28, "green"))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A shed desk with a laptop behind a large shield with a tick, a padlock and a backup drive beside it", "blue", (W, H))
    s.add(planks(0, 0, 480, 340), window(28, 28, 110, 90))
    s.add(R(0, 266, 480, 74, v("#d89c60", "#a8713d")))
    s.add(laptop_open(210, 280, 250))
    s.add(G(330, 172, 1.35, shield(G(0, 0, 1.6, tick(20)))))
    s.add(G(424, 262, 1.1, lock()), usb_drive(76, 296, .9), pot_plant(440, 120, .9))
    s.add(SH(R(402, 120, 76, 8, v("#c08a55", "#8a5a30"), 3)))
    return s


LESSON = {"fake-human-check.svg": fake_human_check, "three-scans.svg": three_scans, "quarantine-box.svg": quarantine_box,
          "two-backup-copies.svg": two_backup_copies, "clean-up-order.svg": clean_up_order, "clean-device-passwords.svg": clean_device_passwords}
