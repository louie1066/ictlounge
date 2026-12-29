"""Pictures of Section 5 of Computer Basics Intermediate (Hardware Care): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


def label(x, y, t, tone, size=26, w=None):
    return tag(x, y, t, size, w, tone, True, size * 1.9)


def words(x, y, t, tone, size=28):
    return T(x, y, t, size, True, TONES[tone][3])


def side_laptop(x, y, bulge=False, lid=True):
    """A laptop seen from the side, 300 wide, its base standing on y. bulge: a swollen base and raised touchpad."""
    if bulge:
        base = P(f"M{x} {y - 26}H{x + 90}Q{x + 150} {y - 66} {x + 215} {y - 26}H{x + 300}V{y - 6}Q{x + 150} {y + 34} {x} {y - 6}Z", v("#5a6b86", "#2a364b"), "#141b29", 3)
        pad = P(f"M{x + 118} {y - 49}Q{x + 152} {y - 62} {x + 186} {y - 47}", "none", "#d62f2f", 9)
        screen_ = L(f"M{x + 296} {y - 28}L{x + 62} {y - 118}", "#2a364b", 17) + L(f"M{x + 290} {y - 37}L{x + 68} {y - 122}", "#7cc3ff", 5)
    else:
        base = R(x, y - 26, 300, 26, v("#5a6b86", "#2a364b"), 9, "#141b29", 3)
        pad = ""
        screen_ = L(f"M{x + 292} {y - 24}L{x + 346} {y - 170}", "#2a364b", 17) + L(f"M{x + 287} {y - 32}L{x + 338} {y - 169}", "#7cc3ff", 5)
    return (screen_ if lid else "") + SH(base) + pad


def air(x, y, a=0, tone="blue", length=70):
    return G(x, y, 1, L(f"M0 0H{length - 14}", TONES[tone][2], 8) + head_at(length, 0, 0, tone), a)


# ---------- 1. Hard surface or soft ----------
def hard_surface():
    s = Sheet("A laptop on a hard table with air flowing freely, beside a laptop sinking into a soft bed", "grey", (640, 440))
    s.add(panel(12, 12, 302, 416, "green", 22), panel(326, 12, 302, 416, "red", 22))
    s.add(laptop_open(163, 214, 190), R(36, 230, 254, 20, v("#d6a06a", "#a06d3c"), 5), R(58, 250, 16, 74, "#80522a"), R(252, 250, 16, 74, "#80522a"))
    s.add(air(58, 222, 180, "green", 40), air(268, 222, 0, "green", 40))
    s.add(laptop_open(477, 244, 190))
    s.add(SH(P("M338 238Q380 214 410 244Q477 262 544 244Q576 214 616 238V312Q616 326 602 326H352Q338 326 338 312Z", v("#b9a7f2", "#7d66c8"))))
    s.add(G(163, 374, 1, tick(30)), G(477, 374, 1, cross(30)))
    s.add(words(163, 62, "Hard table", "green"), words(477, 62, "Soft bed", "red"))
    return s


# ---------- 2. Air from a short distance ----------
def air_can(x, y):
    """A can of air held upright; x, y is the middle of its foot. The straw points right from the top."""
    return (SH(R(x - 45, y - 190, 90, 190, v("#ef5b5b", "#b91c1c"), 16, "#7f1d1d", 3)) + R(x - 45, y - 130, 90, 70, "#ffffff", 0) + R(x - 20, y - 222, 40, 34, v(*METAL), 6, "#475569", 2.5)
            + R(x + 16, y - 216, 70, 9, "#b91c1c", 3))


def air_distance():
    s = Sheet("A can of air held upright, a short distance from the vents of a laptop", "blue", (640, 440))
    s.add(air_can(112, 362))
    s.add(SH(R(430, 110, 180, 220, v("#5a6b86", "#2a364b"), 18, "#141b29", 3)), "".join(R(446, 128 + i * 26, 92, 11, "#0c111d", 5) for i in range(7)))
    s.add("".join(air(222, y, a, "blue", 90) for y, a in ((142, -9), (151, 0), (160, 9))))
    s.add(L("M200 250H426M200 232V268M426 232V268", "#334155", 5), label(313, 292, "15 to 20 cm", "blue", 30, 220))
    s.add(label(120, 406, "Upright", "green", 28, 170), label(344, 66, "Short bursts", "blue", 28, 230), words(520, 380, "Vents", "grey"))
    return s


# ---------- 3. A swollen battery ----------
def swollen_battery():
    s = Sheet("A side view of a laptop with a bulging base, a raised touchpad and a lid that will not close", "red", (640, 440))
    s.add(G(84, 100, 1.5, side_laptop(0, 140, True)))
    s.add(label(180, 66, "Lid will not close", "red", 26, 270), label(470, 122, "Raised pad", "red", 26, 190), L("M430 148L346 218", "#8f1919", 4))
    s.add(label(232, 390, "Bulging base", "red", 26, 210))
    s.add(SH(R(402, 362, 206, 56, v("#ef5b5b", "#b91c1c"), 14)), T(505, 400, "Stop and unplug", 24, True, "#ffffff"))
    return s


# ---------- 4. Two capacities ----------
def cell(x, y, filled, tone):
    body = SH(R(x, y, 390, 96, "#ffffff", 16, "#334155", 5)) + R(x + 390, y + 28, 20, 40, "#334155", 6)
    return body + R(x + 12, y + 12, 366 * filled, 72, v(TONES[tone][2], TONES[tone][3]), 9)


def battery_capacity():
    s = Sheet("Two batteries compared: a new one that fills completely and a worn one that holds less", "grey", (640, 440))
    s.add(words(320, 60, "Design capacity: when new", "green"), cell(115, 84, 1, "green"))
    s.add(words(320, 262, "Full charge capacity: now", "amber"), cell(115, 286, .62, "amber"))
    s.add(R(354, 298, 139, 72, "none", 9, "#b45309", 4, ' stroke-dasharray="10 8"'), words(423, 420, "Lost to wear", "amber", 24))
    return s


# ---------- 5. Nozzle check ----------
def sheet_of_lines(x, y, gaps):
    out = SH(R(x, y, 240, 270, "#ffffff", 8, "#9aa7bb", 2))
    for i, col in enumerate(("#1f2937", "#0891b2", "#db2777", "#eab308")):
        for k in range(5):
            if gaps and i == 2 and k in (1, 2, 3):
                continue
            out += L(f"M{x + 26} {y + 28 + i * 60 + k * 9}H{x + 214}", col, 5)
    return out


def nozzle_check():
    s = Sheet("Two printed test patterns: one with missing lines and one with every line complete", "grey", (640, 440))
    s.add(sheet_of_lines(52, 90, True), sheet_of_lines(348, 90, False))
    s.add(words(172, 58, "Gaps: clean", "red"), words(468, 58, "Complete: stop", "green"))
    s.add(G(172, 396, 1, cross(26)), G(468, 396, 1, tick(26)))
    return s


# ---------- 6. Back up first ----------
def drive_box(x, y, tone):
    return SH(R(x - 80, y - 58, 160, 116, v(*TONES[tone][:2]), 16, TONES[tone][2], 5)) + C(x + 50, y + 32, 8, TONES[tone][2]) + L(f"M{x - 54} {y + 32}H{x + 12}", TONES[tone][3], 7)


def backup_first():
    s = Sheet("Files being copied from a PC drive with a warning sign to a second, separate drive", "amber", (640, 400))
    s.add(drive_box(122, 210, "red"), drive_box(518, 210, "green"))
    s.add(G(122, 188, 1, P("M0 -34L36 28H-36Z", "#ffd84d", "#2a2320", 5) + T(0, 20, "!", 38, True, "#2a2320")))
    s.add(G(518, 192, 1, tick(28)))
    s.add(G(320, 140, 1.3, folder()), L("M222 214H398", "#17409c", 10), head_at(422, 214, 0, "blue", 1.5))
    s.add(words(122, 310, "Weak drive", "red"), words(518, 310, "Second drive", "green"), label(320, 70, "Copy first", "blue", 32, 220))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A shed workbench with a laptop, a can of air, a soft brush, a small printer and a plant", "teal", (W, H))
    s.add(planks(0, 0, 480, 340), window(30, 30, 118, 94), pot_plant(420, 112, .9), SH(R(372, 112, 96, 10, v("#c08a55", "#8a5a30"), 3)))
    s.add(SH(R(8, 250, 464, 20, v("#d89c60", "#b47c46"), 5)), R(30, 270, 16, 70, "#80522a"), R(434, 270, 16, 70, "#80522a"))
    s.add(laptop_open(166, 246, 160))
    s.add(G(52, 250, .62, air_can(0, 0)))
    # printer with a sheet coming out
    s.add(R(346, 156, 76, 46, "#ffffff", 3, "#9aa7bb", 2), lines(358, 170, (52, 40), 12, "#b6c2d4", 5))
    s.add(SH(R(318, 194, 132, 56, v("#5a6b86", "#2a364b"), 10)), R(336, 204, 96, 8, "#141b29", 3), C(430, 232, 5, "#4ade80"))
    s.add(G(314, 238, 1, L("M0 0L-34 8", "#a16207", 8) + P("M-34 -2L-56 6L-50 22L-32 18Z", "#475569")))
    return s


LESSON = {"hard-surface.svg": hard_surface, "air-distance.svg": air_distance, "swollen-battery.svg": swollen_battery, "battery-capacity.svg": battery_capacity,
          "nozzle-check.svg": nozzle_check, "backup-first.svg": backup_first}
