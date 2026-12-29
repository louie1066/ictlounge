"""Pictures of Section 3 of Computer Basics Advanced (Lock It Down): the lesson pictures and the section picture.
Drawn by make_computer_diagrams3.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


def label(x, y, t, tone, size=28, w=None):
    return tag(x, y, t, size, w, tone, True, size * 1.8)


def heading(x, y, t, tone, size=30):
    return T(x, y, t, size, True, TONES[tone][3])


def folder(x, y, s=1):
    return G(x, y, s, SH(P("M-60 -40Q-60 -46 -54 -46H-18L-6 -34H54Q60 -34 60 -28V40Q60 46 54 46H-54Q-60 46 -60 40Z", v("#ffd76a", "#e09112"), "#9a5a06", 2.5))
             + P("M-60 -18H60V40Q60 46 54 46H-54Q-60 46 -60 40Z", v("#ffe6a0", "#f3b42c"), "#9a5a06", 2.5))


def sheet_of_paper(x, y, s=1):
    return G(x, y, s, SH(P("M-34 -44H18L34 -28V44H-34Z", "#ffffff", "#475569", 2.5)) + P("M18 -44V-28H34Z", "#c3ccda", "#475569", 2) + lines(-22, -16, (44, 44, 30), 16, "#8c99ad", 5))


def tick(x, y, s=1):
    return G(x, y, s, SH(C(0, 0, 28, v("#3fbf6a", "#15803d"), "#ffffff", 4)) + L("M-13 1L-3 11L14 -9", "#ffffff", 7))


def cross(x, y, s=1):
    return G(x, y, s, SH(C(0, 0, 28, v("#ef6a6a", "#b91c1c"), "#ffffff", 4)) + L("M-10 -10L10 10M10 -10L-10 10", "#ffffff", 7))


# ---------- 1. Two kinds of account ----------
def two_account_keys():
    s = Sheet("A standard account with one small key and an administrator account with a bunch of keys")
    s.add(panel(14, 14, 299, 452, "blue", 22), panel(327, 14, 299, 452, "amber", 22))
    s.add(heading(163, 62, "Standard user", "blue"), heading(476, 62, "Administrator", "amber"))
    s.add(face(bust("b", "black", "curls", "#2a7de1"), 76, "blue").join((f'<g transform="translate(163 170)">', "</g>")))
    s.add(face(bust("d", "brown", "short", "#e8772e"), 76, "amber").join((f'<g transform="translate(476 170)">', "</g>")))
    s.add(G(160, 308, 1.5, key()))
    s.add(G(455, 290, 1.2, key(), -30), G(482, 320, 1.2, key()), G(455, 350, 1.2, key(), 30), C(424, 320, 17, "none", "#7a879c", 6))
    s.add(label(163, 420, "Every day", "blue", 30, 220), label(476, 420, "Big changes", "amber", 30, 220))
    return s


# ---------- 2. Encryption ----------
def scrambled_drive():
    s = Sheet("A drive shows scrambled symbols to a thief and readable files to its owner")
    s.add(panel(14, 14, 299, 452, "red", 22), panel(327, 14, 299, 452, "green", 22))
    s.add(heading(163, 62, "Without the key", "red"), heading(476, 62, "With the key", "green"))
    s.add(G(163, 200, 1, screen(240, 188, "".join(T(0, y, t, 34, True, "#8f1919", mono=True) for y, t in ((-42, "#9%k&2"), (4, "q?7$@x"), (50, "m&0^!z"))))))
    s.add(G(476, 200, 1, screen(240, 188, folder(-52, -24, .7) + sheet_of_paper(52, -24, .8) + lines(-78, 46, (156, 112), 18, "#8c99ad", 7))))
    s.add(G(163, 366, 1.35, lock("amber")))
    s.add(G(466, 356, 1.8, key()))
    s.add(label(163, 432, "Nonsense", "red", 28, 210), label(476, 432, "Your files", "green", 28, 210))
    return s


# ---------- 3. Where the recovery key goes ----------
def drawer():
    return (SH(R(-70, -50, 140, 110, v("#d89c60", "#a8713d"), 8, "#6b4420", 2.5)) + R(-58, 6, 116, 40, v("#e8b478", "#c08a55"), 5, "#6b4420", 2) + R(-14, 20, 28, 9, "#6b4420", 4)
            + G(0, -30, .8, sheet_of_paper(0, 0)))


def cloud():
    return SH(P("M-52 34Q-76 34 -76 10Q-76 -12 -52 -14Q-46 -46 -12 -46Q18 -46 28 -22Q68 -24 70 8Q70 34 44 34Z", v("#ffffff", "#cfe1ff"), "#2360d8", 3)) + G(-4, 4, .9, key())


def recovery_key_places():
    s = Sheet("A recovery key kept in a drawer or an online account, but not on the laptop that it unlocks")
    s.add(panel(14, 14, 299, 452, "green", 22), panel(327, 14, 299, 452, "red", 22))
    s.add(heading(163, 62, "Keep it here", "green"), heading(476, 62, "Not here", "red"))
    s.add(G(163, 148, 1.05, drawer()), label(163, 236, "A drawer", "green", 28, 200))
    s.add(G(163, 328, 1.1, cloud()), label(163, 420, "Your account", "green", 28, 220))
    s.add(G(476, 200, 1.35, laptop(G(-8, -6, 1.1, key()))), cross(560, 118, 1.3))
    s.add(label(476, 360, "Same laptop", "red", 28, 230))
    return s


# ---------- 4. The firewall ----------
def wall(x, y, hh):
    out = R(x, y, 70, hh, "#f6e3d3", 4, "#7c2d12", 2.5)
    rows_ = int(hh // 28)
    for i in range(rows_):
        yy = y + i * hh / rows_
        for k, (a, w) in enumerate(((0, 35), (35, 35)) if i % 2 == 0 else ((0, 18), (18, 35), (53, 17))):
            out += R(x + a + 2, yy + 2, w - 4, hh / rows_ - 4, v("#e8834e", "#b4532a"), 3)
    return SH(out)


def firewall_wall():
    s = Sheet("A wall between the internet and a PC, with one gate open for one app", "blue")
    s.add(G(92, 240, 1, C(0, 0, 62, v("#8fd0ff", "#2a7de1"), "#17409c", 3) + L("M-62 0H62M0 -62C-32 -28 -32 28 0 62C32 28 32 -28 0 -62", "#ffffff", 3.5)))
    s.add(label(94, 346, "Internet", "blue", 28, 156))
    s.add(wall(285, 30, 170), wall(285, 282, 170))
    # blocked arrows stop short of the wall; the green one goes through the gap
    s.add(arrow(150, 170, 262, 110, "red", 9), cross(262, 66, .9), arrow(150, 310, 262, 378, "red", 9), cross(262, 428, .9))
    s.add(arrow(178, 240, 446, 240, "green", 12))
    s.add(G(532, 258, 1, monitor(0, 70, 150, 100)), label(532, 362, "Your PC", "blue", 28, 160))
    s.add(label(482, 66, "Blocked", "red", 28, 160), label(482, 148, "Allowed app", "green", 28, 200))
    return s


# ---------- 5. Inheritance ----------
def inherited_permissions():
    s = Sheet("A folder passes its permissions down to two files inside it", "amber")
    s.add(folder(320, 100, 1.35))
    s.add(label(518, 100, "Ivan: Read", "green", 30, 200))
    s.add(label(122, 100, "Folder", "amber", 30, 160))
    s.add(arrow(276, 174, 190, 262, "amber", 10), arrow(364, 174, 450, 262, "amber", 10))
    s.add(sheet_of_paper(170, 326, 1.25), sheet_of_paper(470, 326, 1.25))
    s.add(label(170, 424, "Ivan: Read", "green", 30, 200), label(470, 424, "Ivan: Read", "green", 30, 200))
    s.add(T(320, 336, "Passed", 30, True, TONES["amber"][3]), T(320, 374, "down", 30, True, TONES["amber"][3]))
    return s


# ---------- 6. Who called? ----------
def who_called_whom():
    s = Sheet("A call that you made to a friend is safe, and a call from a stranger should be ended")
    s.add(panel(14, 14, 612, 219, "green", 22), panel(14, 247, 612, 219, "red", 22))
    s.add(T(40, 62, "You called them", 32, True, TONES["green"][3], "start"), T(40, 295, "They called you", 32, True, TONES["red"][3], "start"))
    s.add(f'<g transform="translate(102 146)">' + face(bust("d", "brown", "short", "#2f9a55"), 56, "green") + "</g>")
    s.add(G(228, 146, 1.4, handset()), arrow(268, 146, 356, 146, "green", 10))
    s.add(f'<g transform="translate(424 146)">' + face(bust("a", "red", "long", "#2a7de1"), 56, "green") + "</g>")
    s.add(tick(556, 122, 1.3), T(556, 202, "Go on", 30, True, TONES["green"][3]))
    s.add(G(102, 379, 1.9, ask("red")))   # a caller nobody knows: no face
    s.add(G(228, 379, 1.4, handset()), arrow(268, 379, 356, 379, "red", 10))
    s.add(f'<g transform="translate(424 379)">' + face(bust("d", "brown", "short", "#2f9a55", "worry"), 56, "red") + "</g>")
    s.add(cross(556, 355, 1.3), T(556, 435, "Hang up", 30, True, TONES["red"][3]))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A laptop on a garden shed desk with a shield, a padlock and a key beside it", "teal", (W, H))
    s.add(planks(0, 0, 480, 340), window(30, 30, 110, 92))
    s.add(R(0, 318, 480, 22, v("#c99a6b", "#a5774c")), desk_front(24, 244, 432, 18, 68))
    s.add(G(232, 242, 1, laptop_open(0, 0, 210, G(0, -72, .62, shield(L("M-22 0L-6 16L24 -18", "#ffffff", 11))))))
    s.add(G(392, 212, 1.45, lock("amber")))
    s.add(G(84, 222, 1.35, key(), -15))
    s.add(pot_plant(416, 114, 1.0), SH(R(354, 114, 118, 10, v("#c08a55", "#8a5a30"), 3)))
    return s


LESSON = {"two-account-keys.svg": two_account_keys, "scrambled-drive.svg": scrambled_drive, "recovery-key-places.svg": recovery_key_places,
          "firewall-wall.svg": firewall_wall, "inherited-permissions.svg": inherited_permissions, "who-called-whom.svg": who_called_whom}
