"""Pictures of Section 5 of Computer Basics Advanced (Portable Systems on USB): the lesson pictures and the section picture.
Drawn by make_computer_diagrams3.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


def usb(x, y, s=1, tone="teal"):
    """A USB stick lying flat, metal plug to the left. About 170 x 60, centred."""
    c = TONES[tone]
    return G(x, y, s, SH(R(-85, -20, 52, 40, v(*METAL), 4, "#475569", 2)) + R(-74, -11, 10, 8, "#475569", 1) + R(-74, 4, 10, 8, "#475569", 1)
             + SH(R(-36, -30, 121, 60, v(c[2], c[3]), 12)) + R(-20, -18, 82, 8, "#ffffff", 4, e=' opacity=".35"') + C(66, 8, 7, "#ffffff", e=' opacity=".7"'))


def drive(x, y, w, hh):
    """A flat drive seen from above, centred on x, y."""
    return (SH(R(x - w / 2, y - hh / 2, w, hh, v("#eef2f8", "#9aa7bb"), 10, "#475569", 2.5)) + C(x, y - hh * .08, min(w, hh) * .28, "#dfe6f0", "#7c8aa2", 2)
            + C(x, y - hh * .08, 6, "#64748b") + L(f"M{x + w * .28} {y + hh * .3}L{x + w * .08} {y + hh * .06}", "#475569", 6))


def box(x, y, w, hh, words, tone, size=30):
    t = TONES[tone]
    return panel(x, y, w, hh, tone, 18) + T(x + w / 2, y + hh / 2 + size * .35, words, size, True, t[3])


# ---------- 1. How a PC boots ----------
def boot_chain():
    s = Sheet("Four steps in a column: power button, firmware, a drive and then Windows", "grey")
    for i, (words, tone) in enumerate((("Power button", "blue"), ("Firmware", "purple"), ("A drive", "amber"), ("Windows", "green"))):
        y = 14 + i * 118
        s.add(box(150, y, 340, 80, words, tone, 36))
        if i < 3:
            s.add(arrow(320, y + 84, 320, y + 114, "grey", 8))
    s.add(C(90, 54, 34, v("#ffffff", "#cfe1ff"), "#2360d8", 4), L("M90 36V52M76 43a20 20 0 1 0 28 0", "#17409c", 5))
    s.add(chip(90, 172, 1.6), drive(90, 290, 76, 62), G(90, 408, 1, grid()))
    return s


# ---------- 2. GPT and MBR ----------
def gpt_mbr():
    s = Sheet("Two pairs: UEFI firmware goes with GPT, and BIOS goes with MBR", "grey")
    for y, a, b, tone, when in ((20, "UEFI", "GPT", "green", "Newer"), (250, "BIOS", "MBR", "amber", "Older")):
        t = TONES[tone]
        s.add(panel(14, y, 612, 210, tone, 22), T(320, y + 46, when, 34, True, t[3]))
        s.add(tag(150, y + 106, a, 42, 210, tone, True, 84), tag(490, y + 106, b, 42, 210, tone, True, 84))
        s.add(L(f"M274 {y + 94}H366M274 {y + 118}H366", t[2], 9))
        s.add(T(150, y + 184, "firmware", 30, False, INK), T(490, y + 184, "disk layout", 30, False, INK))
    return s


# ---------- 3. The right disk ----------
def which_disk():
    s = Sheet("Three disks by size: the PC's drive, a large backup drive and a small stick marked with a tick", "grey")
    for x, tone in ((14, "blue"), (224, "amber"), (434, "green")):
        s.add(panel(x, 60, 192, 340, tone, 22))
    s.add(drive(110, 190, 130, 110), drive(320, 180, 150, 150), usb(530, 190, .95))
    for x, a, b, tone in ((110, "PC drive", "238 GB", "blue"), (320, "Backups", "931 GB", "amber"), (530, "Stick", "29 GB", "green")):
        s.add(T(x, 310, a, 32, True, TONES[tone][3]), T(x, 358, b, 34, True, INK))
    s.add(G(530, 90, 1.3, tick()), T(320, 448, "Match the size", 36, True, TONES["grey"][3]))
    return s


# ---------- 4. Splitting the big image ----------
def split():
    s = Sheet("A large image file is cut into two smaller parts that go onto a USB stick", "blue")
    s.add(panel(150, 16, 340, 118, "red", 20), T(320, 68, "install.wim", 36, True, TONES["red"][3]), T(320, 112, "Over 4 GB", 32, True, INK))
    s.add(arrow(230, 140, 170, 200, "grey", 10), arrow(410, 140, 470, 200, "grey", 10))
    s.add(box(40, 208, 250, 90, "Part 1", "teal", 36), box(350, 208, 250, 90, "Part 2", "teal", 36))
    s.add(arrow(150, 304, 196, 344, "grey", 10), arrow(490, 304, 444, 344, "grey", 10))
    s.add(usb(320, 382, 1.25), T(320, 464, "FAT32 stick", 32, True, TONES["teal"][3]))
    return s


# ---------- 5. Windows PE ----------
def pe():
    s = Sheet("A USB stick with a spanner beside a PC that needs repair", "grey")
    s.add(panel(20, 40, 280, 330, "teal", 24), usb(160, 140, 1.3), G(160, 270, 1.9, wrench()))
    s.add(panel(340, 40, 280, 330, "amber", 24), monitor(480, 310, 220, 160, G(480, 182, 1.5, ask("amber"))))
    s.add(arrow(292, 205, 352, 205, "teal", 12))
    s.add(T(160, 420, "Repair stick", 34, True, TONES["teal"][3]), T(480, 420, "Broken PC", 34, True, TONES["amber"][3]))
    return s


# ---------- 6. Comparing hashes ----------
def compare_hash():
    s = Sheet("Two long values side by side, a published one and yours, with one character different", "grey")
    for y, label, last, tone in ((30, "Published", "5A13", "blue"), (220, "Yours", "5A18", "amber")):
        s.add(panel(20, y, 600, 160, tone, 22), T(320, y + 52, label, 34, True, TONES[tone][3]))
        s.add(T(320, y + 122, f"9D41 07CE B2F8 {last}", 40, True, INK, mono=True))
    s.add(R(522, 297, 30, 58, "none", 8, "#d62f2f", 6))
    s.add(tag(320, 432, "Not the same", 34, 300, "red", True, 62))
    return s


# ---------- 7. Running from the stick ----------
def run_from_usb():
    s = Sheet("A laptop running from a USB stick while its own drive stays untouched", "green")
    s.add(G(160, 300, 1.9, laptop_open(0, 0, 140)))
    s.add(usb(368, 262, .75))
    s.add(panel(462, 160, 164, 210, "blue", 22), drive(544, 240, 100, 90), T(544, 346, "PC drive", 30, True, TONES["blue"][3]))
    s.add(T(350, 70, "Runs from here", 34, True, TONES["teal"][3]), arrow(368, 92, 368, 232, "teal", 8))
    s.add(tag(320, 424, "Drive left alone", 34, 340, "green", True, 64))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A shed workbench with a laptop, three USB sticks and a plant", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(28, 28, 140, 104))
    s.add(SH(R(310, 92, 148, 10, v("#c08a55", "#8a5a30"), 3)), pot_plant(384, 92, 1.1))
    s.add(R(30, 262, 16, 70, h("#b47c46", "#80522a")), R(434, 262, 16, 70, h("#b47c46", "#80522a")))
    s.add(SH(R(8, 250, 464, 22, v("#d89c60", "#b47c46"), 5)))
    s.add(laptop_open(150, 248, 190))
    s.add(G(304, 234, .5, usb(0, 0)), G(418, 234, .5, usb(0, 0, 1, "purple")), G(336, 82, .45, usb(0, 0, 1, "amber")))
    return s


LESSON = {"boot-chain.svg": boot_chain, "gpt-and-mbr.svg": gpt_mbr, "which-disk.svg": which_disk, "big-image-split.svg": split,
          "windows-pe.svg": pe, "compare-hash.svg": compare_hash, "run-from-usb.svg": run_from_usb}
