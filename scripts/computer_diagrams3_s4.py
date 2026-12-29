"""Pictures of Section 4 of Computer Basics Advanced (Virtual Machines and a Clean Install): the lesson pictures and the section
picture. Drawn by make_computer_diagrams3.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


def label(x, y, t, tone, size=28, w=None):
    return tag(x, y, t, size, w, tone, True, size * 1.9)


def big(x, y, t, tone, size=32):
    return T(x, y, t, size, True, TONES[tone][3])


def app_window(x, y, w, hh, tone="#7c3aed"):
    """A window with a title bar, top left at x, y."""
    out = SH(R(x, y, w, hh, "#ffffff", 10, tone, 4))
    out += P(f"M{x} {y + 28}V{y + 10}Q{x} {y} {x + 10} {y}H{x + w - 10}Q{x + w} {y} {x + w} {y + 10}V{y + 28}Z", tone)
    return out + "".join(C(x + w - 18 - i * 20, y + 14, 5, "#ffffff") for i in range(3))


def drive(x, y, w, hh, tone):
    """A flat drive box, top left at x, y."""
    out = SH(R(x, y, w, hh, v(*tone), 16, "#2a364b", 3))
    out += R(x + 16, y + 16, w - 32, hh - 52, "#ffffff", 8, e=' opacity=".85"')
    return out + C(x + 24, y + hh - 18, 6, "#7cf29a", "#2a364b", 2) + L(f"M{x + w - 72} {y + hh - 18}h48", "#2a364b", 5)


def tick(x, y, s=1):
    return G(x, y, s, C(0, 0, 34, "#1f8a4c", "#ffffff", 5) + L("M-15 1L-4 13L17 -12", "#ffffff", 9))


def cross(x, y, s=1):
    return G(x, y, s, C(0, 0, 34, "#c92a2a", "#ffffff", 5) + L("M-13 -13L13 13M13 -13L-13 13", "#ffffff", 9))


# ---------- 1. A PC inside a PC ----------
def pc_inside_a_pc():
    s = Sheet("A monitor showing a window that holds a second, pretend PC with its own desktop", "blue", (640, 500))
    s.add(G(320, 418, 1, monitor(0, 0, 500, 318, "")))
    s.add(app_window(236, 138, 300, 208))
    s.add(G(386, 320, 1, monitor(0, 0, 150, 94)))
    s.add(label(386, 138 - 36, "Guest", "purple", 32, 150))
    s.add(label(140, 458, "Host: the real PC", "blue", 30, 270))
    return s


# ---------- 2. Sharing the memory ----------
def sharing_the_memory():
    s = Sheet("A bar of 16 GB of memory, with 4 GB lent to the guest and 12 GB kept by the host", "grey", (640, 420))
    s.add(T(320, 70, "16 GB of real memory", 36, True, INK))
    s.add(SH(R(34, 130, 572, 120, "#ffffff", 14, "#475569", 3)))
    s.add(R(40, 136, 420, 108, v("#7cc3ff", "#3a7be8"), 10), R(466, 136, 134, 108, v("#c7a8ff", "#8b5cf6"), 10))
    s.add(T(250, 204, "12 GB", 44, True, "#0f2a55"), T(533, 204, "4 GB", 40, True, "#ffffff"))
    s.add(label(250, 322, "Host keeps", "blue", 32, 240), label(520, 322, "Guest", "purple", 32, 160))
    s.add(L("M250 254V290", "#17409c", 6), L("M528 254V290", "#5b21b6", 6))
    return s


# ---------- 3. The smallest Windows 11 guest ----------
def guest_smallest_size():
    s = Sheet("The smallest Windows 11 guest: 2 processors, 4 GB of memory and a 64 GB disk", "teal", (640, 420))
    s.add(T(320, 58, "At least", 38, True, INK))
    for x, tone, a, b in ((14, "blue", "2", "processors"), (224, "purple", "4 GB", "memory"), (434, "amber", "64 GB", "disk")):
        s.add(panel(x, 84, 192, 316, tone, 22), big(x + 96, 318, a, tone, 46), big(x + 96, 366, b, tone, 30))
    s.add(G(84, 170, 2.1, chip(0, 0)), G(136, 204, 1.6, chip(0, 0)))
    stick = SH(R(0, 0, 150, 64, v("#2f9e68", "#166b45"), 6)) + "".join(R(12 + i * 34, 10, 26, 30, "#1b2334", 3) for i in range(4))
    stick += "".join(R(8 + i * 11, 48, 6, 16, "#ffd66b", 1) for i in range(13))
    s.add(G(245, 160, 1, stick))
    s.add(drive(462, 130, 136, 128, ("#f4f7fb", "#aab6c9")))
    return s


# ---------- 4. Snapshot, break, go back ----------
def snapshot_go_back():
    s = Sheet("Three steps: take a snapshot, the guest breaks, then go back to the snapshot", "grey", (640, 500))
    for i, (tone, words) in enumerate((("green", "1 Snapshot"), ("red", "2 It breaks"), ("blue", "3 Go back"))):
        y = 14 + i * 162
        s.add(panel(14, y, 612, 148, tone, 20), big(440, y + 86, words, tone, 36))
    good = lambda y: app_window(70, y, 180, 112) + "".join(R(94 + i * 48, y + 50, 34, 34, c, 8) for i, c in enumerate(("#3a7be8", "#f59e0b", "#22a35a")))
    s.add(good(32))
    s.add(app_window(70, 194, 180, 112, "#c92a2a"), cross(160, 264, .95))
    s.add(good(356))
    # the arrow from the first picture to the third runs down the left edge, clear of the middle one
    s.add(L("M62 92C24 130 24 370 46 408", "#17409c", 8), head_at(62, 418, 40, "blue", 1.2))
    return s


# ---------- 5. Doors out of the guest ----------
def doors():
    s = Sheet("Three open doors lead from the guest to the host: shared folder, clipboard and network", "amber", (640, 500))
    s.add(panel(14, 14, 612, 86, "purple", 20), big(320, 70, "Guest", "purple", 36))
    s.add(panel(14, 400, 612, 86, "blue", 20), big(320, 456, "Host", "blue", 36))
    for x, a, b in ((116, "Shared", "folder"), (320, "Shared", "clipboard"), (524, "Network", "")):
        s.add(SH(R(x - 74, 118, 148, 206, "#2a364b", 10)), R(x - 62, 130, 124, 194, v("#fff7d6", "#ffe08a"), 4))
        s.add(P(f"M{x - 62} 130L{x - 14} 154V304L{x - 62} 324Z", v("#c08a55", "#8a5a30"), "#5f3a1c", 2), C(x - 26, 232, 6, "#ffd66b"))
        s.add(T(x, 356 if b else 370, a, 28, True, INK))
        if b:
            s.add(T(x, 386, b, 28, True, INK))
    return s


# ---------- 6. Check the backup ----------
def check_the_backup():
    s = Sheet("A backup drive with a magnifying glass over its files and a tick, showing they open", "green", (640, 460))
    s.add(drive(60, 70, 380, 270, ("#8be0b0", "#2f9e68")))
    for i, c in enumerate(("#3a7be8", "#f59e0b", "#8b5cf6")):
        x = 100 + i * 108
        s.add(P(f"M{x} 112H{x + 62}L{x + 84} 134V236H{x}Z", "#ffffff", c, 4), lines(x + 16, 158, (50, 50, 36), 22, c, 7))
    s.add(G(406, 250, 1.15, magnifier(68)), tick(538, 110, 1.35))
    s.add(label(250, 404, "Open some files", "green", 32, 320))
    return s


# ---------- 7. The right drive ----------
def right_drive():
    s = Sheet("Disk 0 inside the PC is marked for installing, and the USB backup drive is marked to leave alone", "grey", (640, 460))
    s.add(panel(14, 14, 300, 432, "blue", 22), panel(326, 14, 300, 432, "green", 22))
    s.add(big(164, 68, "Disk 0", "blue", 38), big(476, 68, "Disk 1", "green", 38))
    s.add(drive(64, 100, 200, 180, ("#cfd8e6", "#8c99ad")), drive(376, 100, 200, 180, ("#8be0b0", "#2f9e68")))
    s.add(T(164, 184, "238 GB", 34, True, INK), T(476, 184, "Backup", 34, True, INK))
    s.add(tick(164, 340, 1.2), cross(476, 340, 1.2))
    s.add(big(164, 420, "Install here", "blue", 32), big(476, 420, "Leave it", "green", 32))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A shed desk with a monitor showing a PC inside a window, a USB stick and a plant", "teal", (W, H))
    s.add(planks(0, 0, W, H), window(26, 30, 96, 86))
    s.add(R(0, 318, W, 22, v("#c99a6b", "#a5774c")))
    s.add(desk_front(20, 262, 440, 18, 60))
    s.add(G(240, 262, 1, monitor(0, 0, 270, 176, "")))
    s.add(app_window(176, 90, 150, 108), G(251, 190, 1, monitor(0, 0, 70, 44)))
    s.add(G(70, 262, 1.3, pot_plant(0, 0)))
    s.add(SH(R(392, 238, 56, 24, v("#7cc3ff", "#2a67c4"), 6)), R(448, 242, 20, 16, v(*METAL), 2, "#475569", 1.5))
    return s


LESSON = {"pc-inside-a-pc.svg": pc_inside_a_pc, "sharing-the-memory.svg": sharing_the_memory, "guest-smallest-size.svg": guest_smallest_size,
          "snapshot-go-back.svg": snapshot_go_back, "doors-out-of-the-guest.svg": doors, "check-the-backup.svg": check_the_backup,
          "right-drive.svg": right_drive}
