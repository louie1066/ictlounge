"""Pictures of Section 1 of Computer Basics Advanced (System Tools): the lesson pictures and the section picture.
Drawn by make_computer_diagrams3.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *

W, H = 480, 340
WHITE = "#ffffff"


def block(x, y, w, hh, tone, *words, size=26):
    """A strong coloured block with white words; top left at x, y."""
    c = TONES[tone]
    out = SH(R(x, y, w, hh, v(c[2], c[3]), 12))
    y0 = y + hh / 2 - (len(words) - 1) * size * .6 + size * .35
    return out + "".join(T(x + w / 2, y0 + i * size * 1.2, t, size, True, WHITE) for i, t in enumerate(words))


def folder(x, y, tone="amber"):
    c = TONES[tone]
    return SH(P(f"M{x} {y + 6}Q{x} {y} {x + 6} {y}H{x + 20}L{x + 27} {y + 8}H{x + 52}Q{x + 58} {y + 8} {x + 58} {y + 14}V{y + 40}Q{x + 58} {y + 46} {x + 52} {y + 46}H{x + 6}Q{x} {y + 46} {x} {y + 40}Z",
                v("#ffd56b", c[2])))


def event_log_times():
    s = Sheet("A list of logged events with the one at 10:15 picked out as the time of the fault", "blue")
    s.add(T(320, 60, "Match the time", 34))
    rows = (("08:02", "Started", "grey"), ("10:15", "Service stopped", "red"), ("11:40", "Update failed", "grey"))
    for i, (when, what, tone) in enumerate(rows):
        y = 100 + i * 90
        hot = tone == "red"
        s.add(card(70, y, 500, 72, 16, "#fff0f0" if hot else WHITE))
        if hot:
            s.add(R(70, y, 500, 72, "none", 16, TONES["red"][2], 5))
        s.add(T(150, y + 46, when, 30), T(240, y + 45, what, 28, hot, INK, "start"))
    s.add(pill(320, 414, "Ivan printed at 10:15", "red", 28))
    return s


def scam_caller():
    s = Sheet("A stranger on the phone says your PC has errors, and a sign says hang up", "red")
    s.add(G(150, 250, 1.6, boxed(bust("d", "grey", "short", "#51607a", "talk"), 140, 160, 20, .9, -6)))
    s.add(bubble(285, 90, 300, 130, ["\"Your PC is full", "of errors. Pay me!\""], "left", "red", 28, True))
    s.add(G(435, 305, 2, stop_()))
    s.add(pill(320, 420, "Hang up", "red", 34))
    return s


def quiet_helpers():
    s = Sheet("A PC screen with services for sound, printing and the firewall working behind it", "purple")
    s.add(T(320, 58, "Quiet background work", 34))
    s.add(monitor(190, 360, 260, 180))
    for i, (word, tone) in enumerate((("Sound", "blue"), ("Printing", "green"), ("Firewall", "amber"))):
        y = 120 + i * 90
        s.add(block(420, y, 190, 66, tone, word, size=30), G(385, y + 33, .75, gear()))
    s.add(tag(190, 420, "What you see", 26))
    return s


def shrink_then_new():
    s = Sheet("A disk with one large volume, then the same disk with a smaller volume and a new green one", "green")
    s.add(T(320, 56, "Before", 30), block(50, 76, 540, 80, "blue", "D: Photos", size=30))
    s.add(P("M300 180H340V200H360L320 232L280 200H300Z", TONES["green"][2]))
    s.add(T(320, 274, "After", 30), block(50, 294, 372, 80, "blue", "D: Photos", size=30), block(432, 294, 158, 80, "green", "New E:", size=30))
    s.add(T(320, 432, "Shrink, then make a new volume", 27, False))
    return s


def power_firmware_windows():
    s = Sheet("Three steps in order: the power button, then UEFI firmware, then Windows", "teal")
    s.add(T(320, 58, "What runs first?", 34))
    items = (("1", "Power", "blue"), ("2", "UEFI", "purple"), ("3", "Windows", "green"))
    for i, (n, word, tone) in enumerate(items):
        x = 40 + i * 200
        s.add(block(x, 160, 160, 160, tone, n, word, size=32))
        if i < 2:
            s.add(P(f"M{x + 166} 222L{x + 194} 240L{x + 166} 258Z", TONES["grey"][2]))
    s.add(tag(320, 396, "Settings live in step 2", 28))
    return s


def registry_tree():
    s = Sheet("Registry keys drawn as folders inside folders, ending in one value", "amber")
    s.add(T(320, 54, "Keys inside keys", 34))
    s.add(L("M89 132V188H130M159 224V280H200M229 316V382H270", "#8c99ad", 5))
    for x, y, word in ((60, 90, "HKEY_CURRENT_USER"), (130, 166, "Software"), (200, 258, "PracticeKey")):
        s.add(folder(x, y), T(x + 74, y + 33, word, 28, True, INK, "start"))
    s.add(card(270, 350, 300, 70, 14), R(270, 350, 300, 70, "none", 14, TONES["blue"][2], 3), T(420, 395, "Value: a setting", 28))
    return s


def section():
    s = Sheet("A shed desk with a monitor showing a gear and a list, a toolbox and a plant", "blue", (W, H))
    s.add(planks(0, 0, 480, 340), window(30, 28, 120, 96))
    inside = (R(158, 116, 164, 96, "#eef5ff", 4) + G(198, 164, .85, gear()) + "".join(R(232, 138 + i * 22, 74, 10, c, 5) for i, c in enumerate(("#5b9bf0", "#3ecf63", "#ffc23c"))))
    s.add(R(0, 262, 480, 78, v("#c99a6b", "#a5774c")))
    s.add(monitor(240, 260, 190, 120, inside))
    s.add(keyboard(240, 310, 170, 34), mouse_dev(362, 292, 1.1))
    s.add(SH(R(36, 222, 92, 52, v("#ef5b5b", "#b91c1c"), 8)) + L("M62 222V210H102V222", "#8f1919", 7) + R(36, 238, 92, 6, "#8f1919"))
    s.add(pot_plant(424, 272, 1.3))
    return s


LESSON = {"event-log-times.svg": event_log_times, "scam-caller.svg": scam_caller, "quiet-helpers.svg": quiet_helpers,
          "shrink-then-new.svg": shrink_then_new, "power-firmware-windows.svg": power_firmware_windows, "registry-tree.svg": registry_tree}
