"""Pictures of Section 2 of Computer Basics Advanced (Repair by Command): the lesson pictures and the section picture.
Drawn by make_computer_diagrams3.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *

SCREEN = ("#2a364b", "#131a28")


def mono(x, y, t, size=26, fill="#e8f0fc", a="start"):
    return T(x, y, t, size, True, fill, a, True)


def window_box(x, y, w, hh, title, bar="#51607a", size=24):
    """A dark command window with a coloured title bar, top left at x, y."""
    out = SH(R(x, y, w, hh, v(*SCREEN), 14))
    out += P(f"M{x} {y + 46}V{y + 14}Q{x} {y} {x + 14} {y}H{x + w - 14}Q{x + w} {y} {x + w} {y + 14}V{y + 46}Z", bar)
    return out + T(x + 18, y + 31, title, size, True, "#ffffff", "start")


def button_(x, y, w, t, strong):
    face = v("#2360d8", "#17409c") if strong else v("#ffffff", "#dbe2ec")
    return SH(R(x, y, w, 66, face, 10, "#17409c", 2.5)) + T(x + w / 2, y + 43, t, 30, True, "#ffffff" if strong else INK)


def uac_question():
    s = Sheet("A Windows question asking whether an app may make changes to your device, with Yes and No buttons", "grey", (640, 480))
    s.add(SH(R(50, 34, 540, 412, "#ffffff", 20)), P("M50 116V54Q50 34 70 34H570Q590 34 590 54V116Z", v("#2360d8", "#17409c")))
    s.add(G(104, 76, .5, shield()), T(152, 87, "User Account Control", 30, True, "#ffffff", "start"))
    for i, line in enumerate(("Do you want to allow this", "app to make changes to", "your device?")):
        s.add(T(320, 170 + i * 42, line, 32))
    s.add(T(320, 316, "App: Terminal", 28, False, SOFT))
    s.add(button_(98, 352, 210, "Yes", True), button_(332, 352, 210, "No", False))
    return s


def two_windows():
    s = Sheet("A normal command window and an administrator command window, which differ in title and starting folder", "blue", (640, 480))
    for y, title, bar, folder, tone, note in ((20, "Command Prompt", "#51607a", "C:\\Users\\Tess>", "grey", "Normal"),
                                              (250, "Administrator: Command Prompt", "#b91c1c", "C:\\Windows\\System32>", "red", "Elevated")):
        s.add(window_box(34, y, 572, 208, title, bar, 28))
        s.add(mono(62, y + 98, folder, 30))
        s.add(pill(130, y + 160, note, tone, 28, 160))
    return s


def chkdsk_switches():
    s = Sheet("Four chkdsk commands: no switch looks only, /scan checks while Windows runs, /f fixes errors and /r finds bad sectors", "grey", (640, 500))
    rows_ = (("chkdsk C:", "Look only", "green"), ("chkdsk C: /scan", "Check while running", "blue"),
             ("chkdsk C: /f", "Fix errors", "amber"), ("chkdsk C: /r", "Find bad sectors", "red"))
    for i, (cmd, say, tone) in enumerate(rows_):
        y = 16 + i * 120
        s.add(panel(18, y, 604, 108, tone, 18))
        s.add(SH(R(36, y + 26, 276, 56, v(*SCREEN), 10)), mono(50, y + 63, cmd, 27))
        s.add(T(330, y + 63, say, 27 if len(say) < 17 else 25, True, TONES[tone][3], "start"))
    return s


def repair_order():
    s = Sheet("Repair order: first DISM mends the store of good copies, then sfc mends the Windows files", "grey", (640, 500))
    s.add(panel(18, 14, 604, 204, "blue", 22), panel(18, 282, 604, 204, "green", 22))
    s.add(num(70, 74, 1, "blue", 30), T(118, 86, "DISM", 38, True, TONES["blue"][3], "start"))
    s.add(T(48, 148, "Mends the store", 30, True, INK, "start"), T(48, 188, "of good copies", 30, True, INK, "start"))
    s.add(G(500, 138, 2, folder()), G(530, 172, 1.2, tick()))
    s.add(arrow(320, 224, 320, 278, "grey", 12))
    s.add(num(70, 330, 2, "green", 30), T(118, 342, "sfc", 38, True, TONES["green"][3], "start"))
    s.add(T(48, 404, "Mends the", 30, True, INK, "start"), T(48, 444, "Windows files", 30, True, INK, "start"))
    s.add(G(500, 378, 1.7, paper()), G(542, 434, 1.2, tick()))
    return s


def winget_steps():
    s = Sheet("Three winget steps: search for the name, check the ID, then install by ID", "grey", (640, 500))
    for i, (tone, title, cmd) in enumerate((("blue", "Search by name", "winget search"), ("purple", "Check the ID", "Microsoft.PowerToys"),
                                            ("green", "Install by ID", "winget install --id"))):
        y = 16 + i * 162
        s.add(panel(18, y, 604, 146, tone, 22), num(68, y + 46, i + 1, tone, 28))
        s.add(T(112, y + 57, title, 32, True, TONES[tone][3], "start"))
        s.add(SH(R(44, y + 80, 420, 50, v(*SCREEN), 10)), mono(60, y + 114, cmd, 28))
    s.add(G(540, 80, 1.25, magnifier(24)), G(540, 242, 1.5, key()), G(540, 404, 1.2, up(), 180))
    return s


def read_the_message():
    s = Sheet("A magnifying glass over an error message, with three questions: typing, rights and in use", "amber", (640, 480))
    s.add(window_box(30, 24, 580, 180, "Command window", "#51607a", 28))
    s.add(mono(56, 120, "Error: 740", 32, "#ffb3b3"), mono(56, 166, "Elevated ...", 32, "#ffb3b3"))
    s.add(G(440, 122, 1, magnifier(54)))
    for i, (tone, t) in enumerate((("blue", "Typed right?"), ("red", "Enough rights?"), ("purple", "In use?"))):
        y = 232 + i * 80
        s.add(panel(120, y, 400, 68, tone, 16), num(162, y + 34, i + 1, tone, 22), T(204, y + 45, t, 32, True, TONES[tone][3], "start"))
    return s


def section():
    s = Sheet("A shed desk with a laptop showing a command window, a wrench, a shield and a potted plant", "teal", (W, H))
    s.add(planks(0, 0, 480, 340), window(30, 28, 118, 92))
    s.add(desk_front(20, 262, 440, 18, 60))
    s.add(laptop_open(240, 262, 250, R(147, 96, 186, 117, v(*SCREEN), 3) + mono(160, 128, "> sfc /scannow", 20)
                      + lines(160, 150, (130, 96, 148), 18, "#8fa0bb", 6) + G(310, 192, .8, tick())))
    s.add(G(408, 215, 1.4, wrench()))
    s.add(G(410, 100, .8, shield(G(0, -2, 1.3, tick()))))
    s.add(pot_plant(70, 262, 1.1))
    return s


LESSON = {"uac-question.svg": uac_question, "two-windows.svg": two_windows, "chkdsk-switches.svg": chkdsk_switches,
          "repair-order.svg": repair_order, "winget-steps.svg": winget_steps, "read-the-message.svg": read_the_message}
