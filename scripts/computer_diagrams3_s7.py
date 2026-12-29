"""Pictures of Section 7 of Computer Basics Advanced (Automate and Final Project): the lesson pictures and the section picture.
Drawn by make_computer_diagrams3.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *


def head(x, y, t, tone, size=28):
    return T(x, y, t, size, True, TONES[tone][3])


def code(x, y, t, size=28, fill=INK, a="middle"):
    return T(x, y, t, size, True, fill, a, True)


def folder(x, y, s=1, col=("#ffd56b", "#e8a82c")):
    art = SH(P("M-52 -30Q-52 -40 -42 -40H-16L-4 -28H42Q52 -28 52 -18V32Q52 42 42 42H-42Q-52 42 -52 32Z", v(*col), "#9a6a12", 2.5))
    return G(x, y, s, art + P("M-52 -14H52", "none", "#ffffff", 3))


def page(x, y, s=1, name_col="#2360d8"):
    art = SH(P("M-28 -38H12L28 -22V38H-28Z", "#ffffff", "#51607a", 2.5)) + P("M12 -38V-22H28", "none", "#51607a", 2.5)
    return G(x, y, s, art + lines(-18, -12, (34, 26, 36), 14, name_col, 5))


def usb(x, y, s=1):
    art = R(-14, -52, 28, 22, v(*METAL), 3, "#64748b", 2) + SH(R(-24, -32, 48, 80, v("#4fb8a8", "#0f766e"), 10)) + C(0, 8, 8, "#d9fffa")
    return G(x, y, s, art)


def calendar(x, y, s=1, mark="#c92a2a"):
    art = SH(R(-54, -46, 108, 96, "#ffffff", 10, "#51607a", 2.5)) + R(-54, -46, 108, 26, v("#ff7a70", "#c92a2a"), 8)
    art += "".join(R(-44 + i * 24, -10 + j * 18, 16, 12, "#dbe2ec", 2) for i in range(4) for j in range(3))
    art += R(28, 8, 16, 12, mark, 2) + "".join(R(a, -54, 8, 18, "#334155", 4) for a in (-30, 22))
    return G(x, y, s, art)


# ---------- 1. Source and destination ----------
def copy_folder():
    s = Sheet("A practice folder on the PC copied to a backup folder on a USB drive, source first", "blue", (640, 420))
    s.add(panel(20, 30, 250, 300, "blue", 22), panel(370, 30, 250, 300, "teal", 22))
    s.add(head(145, 78, "Source", "blue", 32), head(495, 78, "Destination", "teal", 32))
    s.add(folder(145, 190, 1.5), usb(550, 188, 1.15), folder(455, 196, 1.15, ("#8fe3d5", "#2aa393")))
    s.add(code(145, 300, "C:\\Practice", 26), code(495, 300, "E:\\Backup", 26))
    s.add(arrow(282, 185, 358, 185, "green", 12))
    s.add(label_(320, 378, "Source comes first", "green", 300))
    return s


def label_(x, y, t, tone, w, size=28):
    return tag(x, y, t, size, w, tone, True, size * 1.9)


# ---------- 2. Mirror deletes ----------
def mirror_deletes():
    s = Sheet("Mirror copying removes an extra file from the destination because the source does not have it", "red", (640, 440))
    s.add(panel(20, 24, 250, 300, "blue", 22), panel(370, 24, 250, 300, "red", 22))
    s.add(head(145, 70, "Source", "blue", 30), head(495, 70, "Destination", "red", 30))
    s.add(page(145, 130, .95), head(145, 196, "rota", "blue", 24))
    s.add(page(495, 130, .95), head(495, 196, "rota", "red", 24))
    s.add(page(495, 250, .95, "#c92a2a"), L("M462 218L528 284M528 218L462 284", "#c92a2a", 10), head(495, 314, "old photo", "red", 24))
    s.add(arrow(282, 130, 358, 130, "grey", 10))
    s.add(label_(320, 386, "/MIR deletes the extra file", "red", 420))
    return s


# ---------- 3. Exit codes ----------
def exit_codes():
    s = Sheet("Robocopy exit codes: 0 to 7 mean no copy failed, and 8 or more means a failure", "grey", (640, 380))
    s.add(panel(20, 30, 290, 250, "green", 24), panel(330, 30, 290, 250, "red", 24))
    s.add(T(165, 120, "0 to 7", 60, True, TONES["green"][3]), T(475, 120, "8 or more", 52, True, TONES["red"][3]))
    s.add(L("M128 180l28 28l52 -52", "#15803d", 16), L("M448 156l54 54M502 156l-54 54", "#c92a2a", 16))
    s.add(head(165, 256, "No copy failed", "green"), head(475, 256, "A copy failed", "red"))
    s.add(label_(320, 336, "Read the log", "blue", 230))
    return s


# ---------- 4. Trigger and action ----------
def trigger_action():
    s = Sheet("A trigger, shown as a calendar, leads to an action, shown as a script window", "purple", (640, 400))
    s.add(panel(20, 40, 260, 320, "amber", 24), panel(360, 40, 260, 320, "purple", 24))
    s.add(head(150, 92, "Trigger", "amber", 34), head(490, 92, "Action", "purple", 34))
    s.add(calendar(150, 204, 1.35))
    s.add(SH(R(400, 140, 180, 130, v("#2a364b", "#0f172a"), 10)) + R(400, 140, 180, 24, "#51607a", 8)
          + code(490, 222, ".bat", 40, "#7cf29a"))
    s.add(head(150, 326, "Every Friday", "amber"), head(490, 326, "Run a script", "purple"))
    s.add(arrow(292, 205, 348, 205, "green", 12))
    return s


# ---------- 5. Power and timing ----------
def battery(x, y):
    return (SH(R(x - 56, y - 28, 104, 56, "#ffffff", 8, "#334155", 5)) + R(x + 48, y - 12, 10, 24, "#334155", 3)
            + R(x - 46, y - 18, 30, 36, "#e0a21c", 4))


def moon(x, y):
    return (SH(P(f"M{x + 8} {y - 46}A48 48 0 1 0 {x + 46} {y + 26}A40 40 0 0 1 {x + 8} {y - 46}Z", v("#8c7ae6", "#4a1fa3")))
            + T(x + 38, y - 22, "z", 34, True, "#4a1fa3") + T(x + 58, y - 44, "z", 26, True, "#4a1fa3"))


def power_conditions():
    s = Sheet("A laptop on battery, a sleeping PC and a calendar with a missed day", "amber", (640, 360))
    for x, tone in ((20, "amber"), (227, "purple"), (434, "red")):
        s.add(panel(x, 30, 186, 290, tone, 22))
    s.add(battery(113, 150), moon(316, 150), calendar(527, 154, 1.1, "#ffffff"), L("M545 160l20 20M565 160l-20 20", "#c92a2a", 6))
    for x, a, b, tone in ((113, "On", "battery", "amber"), (320, "PC", "asleep", "purple"), (527, "Missed", "start", "red")):
        s.add(head(x, 254, a, tone, 30), head(x, 292, b, tone, 30))
    return s


# ---------- 6. Spaces in a path ----------
def path_quotes():
    s = Sheet("A path with a space splits in two without quotation marks and stays whole with them", "grey", (640, 430))
    s.add(panel(20, 20, 600, 190, "red", 22), panel(20, 225, 600, 185, "green", 22))
    s.add(head(320, 66, "No quotes: two pieces", "red", 30), head(320, 272, "Quotes: one path", "green", 30))
    s.add(card(50, 100, 270, 70), code(185, 144, "C:\\Garden", 30), card(390, 100, 200, 70), code(490, 144, "Records", 30))
    s.add(card(70, 305, 500, 76), code(320, 353, "\"C:\\Garden Records\"", 34))
    return s


# ---------- 7. The order of a visit ----------
def visit_order():
    s = Sheet("Five steps in order: check, back up, repair, secure, automate", "teal", (640, 480))
    steps_ = (("Check", "blue"), ("Back up", "green"), ("Repair", "amber"), ("Secure", "purple"), ("Automate", "teal"))
    for i, (name, tone) in enumerate(steps_):
        x, y = 20 + i * 75, 20 + i * 90
        s.add(panel(x, y, 300, 76, tone, 20), num(x + 44, y + 38, i + 1, tone, 24), head(x + 90, y + 49, name, tone, 34).replace('text-anchor="middle"', 'text-anchor="start"'))
    return s


LESSON = {
    "copy-folder.svg": copy_folder,
    "mirror-deletes.svg": mirror_deletes,
    "exit-codes.svg": exit_codes,
    "trigger-action.svg": trigger_action,
    "power-conditions.svg": power_conditions,
    "path-quotes.svg": path_quotes,
    "visit-order.svg": visit_order,
}


def section():
    s = Sheet("A laptop on a shed desk beside a calendar, a backup drive and a plant", "teal", (480, 340))
    s.add(planks(0, 0, 480, 250), window(30, 34, 150, 100), calendar(385, 82, 1.0))
    s.add(desk_front(16, 250, 448, 18, 72), laptop_open(210, 250, 210), usb(368, 204, .95), pot_plant(428, 250, 1.1))
    s.add(G(210, 100, 1, C(0, 0, 30, v("#ffffff", "#dbe2ec"), "#0f766e", 5) + L("M0 -17V0L12 8", INK, 5)))
    return s
