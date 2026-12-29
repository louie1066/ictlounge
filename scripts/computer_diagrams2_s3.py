"""Pictures of Section 3 of Computer Basics Intermediate (File Care): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


# ---------- Parts ----------
def folder(x, y, s=1, col=("#ffd86b", "#e9a81f")):
    """A folder, x in the middle, y at the foot. About 90 x 66."""
    return G(x, y, s, SH(P("M-45 -62H-14L-6 -53H45V0H-45Z", v("#e9a81f", "#c98b10"))) + SH(P("M-45 -46H45V0H-45Z", v(*col), "#b7791f", 1.5)))


def usb(x, y, s=1, tone=("#3a7be8", "#1c57a8")):
    """A USB drive lying flat, plug to the left; x, y is its middle. About 110 x 44."""
    return G(x, y, s, R(-55, -12, 30, 24, v(*METAL), 3, "#475569", 2) + R(-49, -7, 7, 5, "#475569") + R(-49, 3, 7, 5, "#475569")
             + SH(R(-28, -22, 84, 44, v(*tone), 11, "#14326b", 2)) + R(2, -10, 40, 20, "#ffffff", 5, None, 2, ' opacity=".35"'))


def sheet_(x, y, s=1):
    """A page with a folded corner, centred. About 44 x 56."""
    return G(x, y, s, SH(P("M-22 -28H10L22 -16V28H-22Z", "#ffffff", "#475569", 2)) + P("M10 -28V-16H22Z", "#c3ccda", "#475569", 2) + lines(-13, -6, (26, 26, 18), 10, "#8c99ad", 4))


def bin_(x, y, s=1):
    return G(x, y, s, P("M-26 -30H26L20 34H-20Z", v("#dfe6f0", "#8c99ad"), "#475569", 2.5) + R(-31, -40, 62, 10, v(*METAL), 4, "#475569", 2.5)
             + R(-10, -48, 20, 8, "none", 3, "#475569", 3) + L("M-10 -18V22M0 -18V22M10 -18V22", "#64748b", 3))


def cloud(x, y, s=1):
    return G(x, y, s, SH(P("M-46 24C-70 24 -68 -12 -40 -12C-38 -40 4 -46 14 -20C38 -34 64 -10 46 4C66 8 60 24 44 24Z", v("#ffffff", "#cfe1ff"), "#2360d8", 3)))


def house(x, y, s=1):
    return G(x, y, s, SH(R(-48, -40, 96, 66, v("#ffffff", "#e6e0d4"), 3, "#475569", 2)) + SH(P("M-60 -38L0 -82L60 -38Z", v("#e4724e", "#a9422a"), "#7a2f1c", 2))
             + R(-12, -10, 24, 36, v("#c08a55", "#8a5a30"), 2) + R(20, -24, 18, 18, "#a9dcff", 2, "#475569", 2))


# ---------- 1. Names that sort ----------
def names_sort():
    s = Sheet("A muddled list of file names beside a tidy list where the dates put the files in order", "blue", (640, 440))
    s.add(panel(12, 14, 290, 412, "amber", 22), panel(338, 14, 290, 412, "green", 22))
    s.add(T(157, 58, "Muddled", 32, True, TONES["amber"][3]), T(483, 58, "By date", 32, True, TONES["green"][3]))
    for i, name in enumerate(("list FINAL", "new stuff", "notes", "plan 2")):
        y = 118 + i * 82
        s.add(card(28, y - 34, 258, 68), sheet_(62, y, .85), T(96, y + 9, name, 26, False, INK, "start"))
    for i, (date, what) in enumerate((("2026-09-28", "Seeds"), ("2026-10-02", "Meeting"), ("2026-10-09", "Stall"), ("2026-11-04", "Rota"))):
        y = 118 + i * 82
        s.add(card(354, y - 34, 258, 68), sheet_(388, y, .85), T(420, y - 4, date, 26, True, INK, "start"), T(420, y + 26, what, 22, False, INK, "start"))
    return s


# ---------- 2. Same name ----------
def photo(x, y, w, hh, grown):
    """A small photo, top left at x, y: tall bean plants, or a tray of seedlings."""
    art = R(x, y, w, hh, v("#bfe6ff", "#eef9ff"))
    if grown:
        for k in range(3):
            px = x + w * (.22 + .28 * k)
            art += L(f"M{px} {y + hh - 14}V{y + 16}", "#a5774c", 5)
            art += "".join(E(px + (9 if i % 2 else -9), y + 30 + i * 18, 11, 6, "#3f9446") for i in range(5))
            art += C(px + 6, y + 40 + k * 14, 4, "#e4572e") + C(px - 7, y + 82 - k * 9, 4, "#e4572e")
        art += R(x, y + hh - 18, w, 18, "#8a5a30")
    else:
        art += SH(P(f"M{x + 22} {y + hh - 56}H{x + w - 22}L{x + w - 36} {y + hh - 18}H{x + 36}Z", v("#c2663a", "#8a4220")))
        art += R(x + 30, y + hh - 58, w - 60, 10, "#5a3a1e", 3)
        for k in range(5):
            px = x + 48 + k * (w - 96) / 4
            art += L(f"M{px} {y + hh - 56}v-16", "#3f9446", 3) + E(px - 7, y + hh - 74, 7, 4, "#5cb85c") + E(px + 7, y + hh - 74, 7, 4, "#5cb85c")
    return clip("", R(x, y, w, hh, "#fff", 10), art) + R(x, y, w, hh, "none", 10, "#475569", 2)


def same_name():
    s = Sheet("Two photos both called Beans that show different things, with different sizes", "grey", (640, 400))
    for x, grown, size, tone in ((14, True, "2,400 KB", "blue"), (336, False, "1,100 KB", "purple")):
        s.add(panel(x, 14, 290, 372, tone, 22), photo(x + 25, 34, 240, 200, grown))
        s.add(T(x + 145, 282, "Beans.jpg", 30, True, INK), T(x + 145, 322, size, 26, False, INK))
    s.add(T(159, 366, "Grown plants", 24, True, TONES["blue"][3]), T(481, 366, "Seedlings", 24, True, TONES["purple"][3]))
    return s


# ---------- 3. Storage bar ----------
def storage_bar():
    s = Sheet("A nearly full drive shown as one bar split into videos, pictures, apps and other files, with a little free space", "grey", (640, 400))
    s.add(T(320, 56, "Drive C: nearly full", 32, True, INK))
    parts = (("Videos", 250, "#7c5ce0"), ("Pictures", 130, "#2f9a55"), ("Apps", 100, "#2a7de1"), ("Other", 74, "#dd7a1a"), ("Free", 38, "#e8edf4"))
    x = 24
    for name, w, col in parts:
        s.add(R(x, 96, w, 90, col, 0, "#ffffff", 3))
        x += w
    s.add(R(24, 96, 592, 90, "none", 8, "#334155", 3))
    for i, (name, _, col) in enumerate(parts):
        cx, cy = 60 + (i % 3) * 200, 250 + (i // 3) * 76
        s.add(R(cx, cy - 20, 40, 40, col, 8, "#334155", 2), T(cx + 54, cy + 9, name, 28, True, INK, "start"))
    return s


# ---------- 4. Three, two, one ----------
def three_two_one():
    s = Sheet("Three copies of a folder on a PC, on a USB drive and in another building", "grey", (640, 420))
    for x, tone in ((12, "blue"), (222, "teal"), (432, "green")):
        s.add(panel(x, 14, 196, 310, tone, 22))
    s.add(monitor(110, 188, 150, 104, folder(110, 122, .8)))
    s.add(usb(320, 110, 1.3), folder(320, 204, .9))
    s.add(house(530, 122, 1.05), folder(530, 210, .9))
    for x, a, b, tone in ((110, "Copy 1", "Your PC", "blue"), (320, "Copy 2", "USB drive", "teal"), (530, "Copy 3", "Elsewhere", "green")):
        s.add(T(x, 262, a, 28, True, TONES[tone][3]), T(x, 298, b, 24, False, INK))
    s.add(tag(320, 374, "3 copies, 2 kinds, 1 away", 28, 430, "blue"))
    return s


# ---------- 5. Unplugged ----------
def unplugged_drive():
    s = Sheet("A USB drive unplugged from a PC and put away in a drawer", "amber", (640, 420))
    s.add(laptop_open(150, 270, 240))
    # the open drawer of a small cabinet
    s.add(SH(R(364, 112, 248, 210, v("#d89c60", "#a8713d"), 10, "#80522a", 2)), R(382, 130, 212, 70, v("#c08a55", "#8a5a30"), 6), R(458, 160, 60, 10, "#5a3a1e", 5))
    s.add(R(382, 218, 212, 86, "#5a3a1e", 6), usb(488, 248, 1.2), SH(R(372, 270, 232, 54, v("#e0ac72", "#b47c46"), 6, "#80522a", 2)), R(458, 292, 60, 10, "#5a3a1e", 5))
    s.add(L("M262 96C330 30 440 36 478 92", "#17663a", 9), head_at(484, 104, 62, "green", 1.3))
    s.add(tag(150, 340, "Back up", 28, 180, "blue"), tag(488, 372, "Then unplug", 28, 230, "green"))
    return s


# ---------- 6. Four places ----------
def four_places():
    s = Sheet("Four places to look for a lost file, numbered in order", "blue", (640, 500))
    cells = ((14, 14, "green", bin_(0, 0, 1.1), "Recycle Bin"), (327, 14, "blue", cloud(0, 0, 1.1), "OneDrive bin"),
             (14, 255, "purple", sheet_(-14, -6, 1.2) + sheet_(12, 8, 1.2), "Old versions"), (327, 255, "amber", magnifier_(), "Recovery"))
    for i, (x, y, tone, art, name) in enumerate(cells):
        s.add(panel(x, y, 299, 231, tone, 22), G(x + 150, y + 106, 1, art), num(x + 44, y + 44, i + 1, tone, 26), T(x + 150, y + 204, name, 30, True, TONES[tone][3]))
    return s


def magnifier_():
    return L("M18 18L48 48", "#85390a", 16) + C(-8, -8, 40, v("#e9f6ff", "#b9dcff"), "#b45309", 9) + L("M-30 -18q8 -14 24 -14", "#ffffff", 6)


# ---------- 7. New over old ----------
def new_over_old():
    s = Sheet("A new file being written into the space where a deleted file still lies", "grey", (640, 420))
    s.add(T(320, 52, "The drive", 30, True, INK))
    s.add(SH(R(24, 190, 592, 150, v("#46566f", "#2a364b"), 14)))
    for i in range(6):
        x = 40 + i * 95
        if i in (2, 3):
            s.add(R(x, 210, 85, 110, v("#fff4cf", "#ffe3a6"), 8, "#b45309", 3, ' stroke-dasharray="9 6"'), O(.55, sheet_(x + 42, 265, 1.1)))
        else:
            s.add(R(x, 210, 85, 110, v("#dfe6f0", "#aab6c9"), 8), sheet_(x + 42, 265, 1))
    s.add(sheet_(277, 112, 1.3), L("M277 154V180", "#d62f2f", 10), head_at(277, 204, 90, "red", 1.2))
    s.add(tag(128, 116, "New file", 28, 170, "red"))
    s.add(tag(320, 382, "Deleted file, still there", 28, 380, "amber"))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A shed desk with labelled folders, a laptop, a USB drive and a plant", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(28, 28, 120, 96))
    s.add(SH(R(300, 100, 158, 10, v("#c08a55", "#8a5a30"), 3)), L("M316 110v14l15 -14M442 110v14l-15 -14", "#8a5a30", 5))
    for i, col in enumerate((("#ffd86b", "#e9a81f"), ("#8fd0ff", "#3a86d8"), ("#a5e59a", "#3f9446"))):
        s.add(folder(328 + i * 50, 100, .5, col))
    s.add(desk_front(20, 262, 440, 18, 62))
    s.add(laptop_open(178, 260, 180, folder(178, 208, .8)))
    s.add(usb(330, 246, .9), pot_plant(420, 262, 1.2))
    return s


LESSON = {"names-sort.svg": names_sort, "same-name.svg": same_name, "storage-bar.svg": storage_bar, "three-two-one.svg": three_two_one,
          "unplugged-drive.svg": unplugged_drive, "four-places.svg": four_places, "new-over-old.svg": new_over_old}
