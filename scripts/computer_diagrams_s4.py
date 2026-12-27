"""The pictures of Computer Basics, Section 4: the Windows desktop, Start and windows (images/computer-course/).
Run by make_computer_diagrams.py: python3 scripts/make_computer_diagrams.py 4"""
from computer_art_lib import *
from computer_diagrams_s3 import arrow_pointer, pointing_hand

BAR = ("#f2f5fa", "#d8e0ec")


def bin_icon(x, y, s=1):
    return G(x, y, s, SH(P("M-13 -10H13L10 18Q9 20 6 20H-6Q-9 20 -10 18Z", v("#e8eef8", "#9fb0c8"), "#475569", 1.8) + R(-16, -17, 32, 7, v("#f4f7fb", "#aab6c9"), 3, "#475569", 1.8)) + L("M-5 -5L-4 14M0 -5V14M5 -5L4 14", "#475569", 1.8))


def folder_icon(x, y, s=1):
    return G(x, y, s, SH(P("M-18 -12Q-18 -16 -14 -16H-4L1 -11H15Q18 -11 18 -8V14Q18 17 15 17H-15Q-18 17 -18 14Z", v("#f5b942", "#cf8410"))) + P("M-19 -4H19L17 15Q17 17 14 17H-14Q-17 17 -17 15Z", v("#ffdc82", "#f2ac2c")))


def page_icon(x, y, s=1):
    return G(x, y, s, SH(P("M-13 -18H5L14 -9V18H-13Z", v("#ffffff", "#e6ecf5"), "#64748b", 1.6)) + P("M5 -18V-9H14Z", "#c3cede", "#64748b", 1.2) + lines(-8, -4, (16, 16, 11), 6.5, "#7c93c4", 2.6))


def start_dots(x, y, r=4.5, col="#2360d8"):
    return "".join(C(x + dx * r * 1.3, y + dy * r * 1.3, r, v("#5b9bf0", col)) for dx in (-1, 1) for dy in (-1, 1))


def square(x, y, col, side=30):
    c = TONES[col]
    return R(x - side / 2, y - side / 2, side, side, v(c[2], c[3]), side * .26) + R(x - side * .25, y - side * .24, side * .5, side * .13, "#ffffff", 2, e=' opacity=".8"')


def wifi(x, y, s=1, col=INK):   # y is the dot at the bottom
    return G(x, y, s, C(0, 0, 3.6, col) + "".join(L(f"M{-r * .72:.1f} {-r * .7:.1f}Q0 {-r * 1.32:.1f} {r * .72:.1f} {-r * .7:.1f}", col, 3.4) for r in (9, 17, 25)))


def speaker(x, y, s=1, col=INK):
    return G(x, y, s, P("M-15 -6H-8L3 -15V15L-8 6H-15Z", col, col, 2) + L("M9 -7Q14 0 9 7M14 -13Q24 0 14 13", col, 3.2))


def battery(x, y, s=1, col=INK):
    return G(x, y, s, R(-18, -10, 33, 20, "none", 4, col, 3) + R(16, -4, 4, 8, col, 1.5) + R(-13.500, -5.500, 19, 11, col, 1.5))


def leader(x1, y1, x2, y2):
    """A label's line: white underneath so that it shows on any colour, with a dot on the thing."""
    return L(f"M{x1} {y1}L{x2} {y2}", "#ffffff", 7) + L(f"M{x1} {y1}L{x2} {y2}", INK, 2.8) + C(x2, y2, 5.5, INK, "#ffffff", 2)


def label(x, y, text, w, size=23):
    return tag(x, y, text, size, w, "blue", True, 44)


def taskbar(x, y, w, hh, apps=("green", "amber", "purple"), tray=True):
    """The bar along the bottom of a screen; top left at x, y."""
    m, mid = x + w / 2, y + hh / 2
    art = R(x, y, w, hh, v(*BAR)) + R(x, y, w, 1.5, "#ffffff")
    start = m - len(apps) * 20
    art += start_dots(start, mid) + "".join(square(start + 42 * (i + 1), mid, c, hh * .62) for i, c in enumerate(apps))
    if tray:
        art += wifi(x + w - 98, mid + 9, .75) + speaker(x + w - 66, mid, .75) + battery(x + w - 30, mid, .78)
    return art


# ---------- Lesson pictures ----------
def desktop_parts():
    s = Sheet("A desktop with a garden-green background picture, three small icons at the top left and the taskbar along the bottom", "grey", (640, 480))
    s.add(SH(R(20, 74, 600, 322, v(*DARK), 16)))
    wall = R(32, 86, 576, 298, v("#d6f0c2", "#8fd08a"))
    wall += P("M32 270Q170 180 330 262Q470 190 608 240V384H32Z", v("#7cc96b", "#3f9446")) + P("M32 318Q220 260 400 326Q520 290 608 310V384H32Z", v("#57ab55", "#2f7d3c"))
    wall += "".join(G(x, y, sc, L("M0 24V0", "#2f7d3c", 3) + P("M0 14Q-14 12 -16 2Q-3 2 0 14Z", "#2f9348") + "".join(G(0, -4, 1, E(0, -9, 5, 9, "#ffd21f"), a) for a in range(0, 360, 60)) + C(0, -4, 6, "#8a5a30"))
                    for x, y, sc in ((400, 282, 1), (448, 296, 1.3), (500, 278, .9), (548, 300, 1.15)))
    s.add(clip("", R(32, 86, 576, 298, "#fff", 6), wall + bin_icon(72, 122, 1.15) + folder_icon(72, 182, 1.15) + page_icon(72, 242, 1.15) + taskbar(32, 340, 576, 44)))
    s.add(P("M290 396H350L362 414H278Z", v(*METAL)))
    s.add(leader(166, 182, 100, 182), label(206, 182, "Icons", 96))
    s.add(leader(400, 58, 400, 150), label(430, 40, "Background picture", 260))
    s.add(leader(212, 424, 212, 364), label(212, 446, "Taskbar", 130))
    return s


def taskbar_corner():
    s = Sheet("The right end of the taskbar with icons for Wi-Fi, sound and battery, then the time and date", "grey", (640, 330))
    s.add(SH(P("M-20 104H592Q614 104 614 126V290H-20Z", v(*DARK))))
    wall = R(-20, 116, 622, 164, v("#d6f0c2", "#8fd08a")) + P("M-20 190Q180 130 380 186Q500 140 602 160V280H-20Z", v("#7cc96b", "#3f9446"))
    s.add(clip("", R(0, 116, 602, 164, "#fff"), wall), R(0, 176, 602, 104, v(*BAR)), R(0, 176, 602, 2, "#ffffff"))
    s.add(R(58, 190, 270, 76, "#ffffff", 14, "#c3cede", 2))
    s.add(wifi(106, 246, 1.55), speaker(196, 228, 1.55), battery(282, 228, 1.6))
    s.add(T(470, 222, "10:30", 36, True), T(470, 259, "28/12/2026", 28, False))
    for text, x, w, ty in (("Wi-Fi", 106, 88, 196), ("Sound", 196, 92, 196), ("Battery", 298, 112, 198), ("Time and date", 470, 200, 190)):
        s.add(leader(x if text != "Battery" else 282, 66, x if text != "Battery" else 282, ty), label(x if text != "Battery" else 300, 46, text, w))
    return s


def start_menu_areas():
    s = Sheet("The Start menu with a search box, pinned apps, a list of all apps, the account and the power button", "grey", (640, 520))
    s.add(R(14, 450, 612, 56, v(*BAR), 12, "#aab6c9", 2), start_dots(320, 478, 7), square(372, 478, "green", 34), square(268, 478, "amber", 34))
    s.add(SH(R(194, 18, 252, 420, v("#ffffff", "#eef2f9"), 18, "#8c99ad", 2)))
    s.add(R(212, 36, 216, 40, "#ffffff", 20, "#8c99ad", 2), C(236, 54, 8, "none", "#475569", 3), L("M242 60l8 8", "#475569", 3.5), L("M262 56h120", "#c3cede", 7))
    for i, c in enumerate(("red", "amber", "green", "blue", "purple", "teal")):
        x, y = 244 + i % 3 * 76, 118 + i // 3 * 68
        s.add(square(x, y, c, 42), L(f"M{x - 16} {y + 32}h32", "#aab6c9", 5))
    s.add(L("M212 228H428", "#d5dde9", 2))
    for i, c in enumerate(("pink", "blue", "green", "amber")):
        y = 252 + i * 36
        s.add(square(232, y, c, 24), L(f"M258 {y}h{(128, 96, 150, 112)[i]}", "#aab6c9", 7))
    s.add(P("M194 386H446V420Q446 438 428 438H212Q194 438 194 420Z", "#dfe6f1"))
    s.add(C(232, 412, 18, v("#5b9bf0", "#1f55b5")), C(232, 406, 6, "#ffffff"), P("M221 422Q221 413 232 413Q243 413 243 422Q232 431 221 422Z", "#ffffff"))
    s.add(L("M402 403A13 13 0 1 0 416 403M409 397V411", INK, 4))
    s.add(leader(504, 56, 420, 56), label(550, 56, "Search box", 150))
    s.add(leader(502, 150, 420, 150), label(550, 150, "Pinned apps", 158))
    s.add(leader(504, 308, 420, 308), label(548, 308, "All apps", 122))
    s.add(leader(172, 412, 214, 412), label(95, 412, "Your account", 164))
    s.add(leader(512, 412, 428, 412), label(554, 412, "Power", 100))
    return s


def buttons(x, y, gap, size=18):
    """Minimise, maximise and close, centred on x, x + gap and x + 2 gap."""
    a = size / 2
    return (L(f"M{x - a} {y}h{size}", INK, 3.6) + R(x + gap - a, y - a, size, size, "none", 2, INK, 3.6)
            + L(f"M{x + 2 * gap - a} {y - a}l{size} {size}M{x + 2 * gap + a} {y - a}l{-size} {size}", INK, 3.6))


def window_box(x, y, w, hh, inside="", bar=("#e8eef8", "#cfd9ea"), edge="#8c99ad", sw=2):
    return (SH(R(x, y, w, hh, "#ffffff", 12)) + P(f"M{x} {y + 52}V{y + 12}Q{x} {y} {x + 12} {y}H{x + w - 12}Q{x + w} {y} {x + w} {y + 12}V{y + 52}Z", v(*bar))
            + inside + R(x, y, w, hh, "none", 12, edge, sw))


def window_buttons():
    s = Sheet("A window with its title bar and the minimise, maximise and close buttons at the top right", "blue", (640, 430))
    s.add(window_box(24, 130, 592, 276))
    for x in (399, 464, 529):
        s.add(R(x, 135, 62, 42, "#ffffff", 8, "#aab6c9", 1.5))
    s.add(page_icon(54, 156, .85), T(78, 165, "Seed list", 25, True, INK, "start"), buttons(430, 156, 65))
    s.add(leader(232, 86, 232, 150), label(232, 62, "Title bar", 132))
    s.add(leader(384, 66, 430, 138), label(370, 46, "Minimise", 128))
    s.add(leader(495, 100, 495, 138), label(495, 94, "Maximise", 134))
    s.add(leader(588, 66, 564, 140), label(580, 46, "Close", 92))
    return s


def front_and_back():
    s = Sheet("Two overlapping windows: one in front, fully seen, and one partly hidden behind it", "teal", (640, 460))
    s.add(window_box(214, 92, 396, 236, lines(470, 174, (112, 96, 118, 80, 104), 26, "#c3cede", 7) + buttons(532, 118, 28, 13)))
    plant = E(240, 344, 84, 10, "#1e2f55", e=' opacity=".12"') + pot_plant(240, 340, 2.3)
    s.add(window_box(34, 148, 408, 214, plant + page_icon(64, 174, .85) + buttons(344, 174, 34, 15), ("#bcd3ff", "#8fb2f5"), "#2360d8", 7))
    s.add(R(14, 388, 612, 56, v(*BAR), 12, "#aab6c9", 2))
    s.add(start_dots(246, 416, 6.5), R(284, 393, 50, 46, "#ffffff", 9, "#2360d8", 2), square(309, 414, "blue", 30), R(297, 433, 24, 4, "#2360d8", 2), square(369, 414, "grey", 30), R(363, 433, 12, 4, "#8c99ad", 2))
    s.add(leader(138, 70, 138, 168), label(138, 48, "In front", 128))
    s.add(leader(474, 60, 474, 114), label(474, 40, "Behind", 116))
    return s


def show_desktop_icons():
    s = Sheet("An empty desktop with a menu open at View and Show desktop icons ticked", "grey", (640, 440))
    s.add(SH(R(10, 10, 620, 420, v(*DARK), 16)))
    wall = R(22, 22, 596, 396, v("#d6f0c2", "#8fd08a")) + P("M22 290Q180 200 340 282Q480 210 618 260V418H22Z", v("#7cc96b", "#3f9446")) + taskbar(22, 372, 596, 46, tray=False)
    s.add(clip("", R(22, 22, 596, 396, "#fff", 6), wall))
    s.add(SH(R(134, 76, 148, 188, "#ffffff", 12, "#8c99ad", 1.5)))
    s.add(R(141, 86, 134, 46, "#dbe8ff", 8), T(156, 117, "View", 25, True, INK, "start"), L("M250 100l10 9l-10 9", INK, 3.4))
    s.add(lines(156, 162, (90, 108, 76), 34, "#b6c2d4", 8))
    s.add(SH(R(288, 80, 316, 150, "#ffffff", 12, "#8c99ad", 1.5)))
    s.add(R(295, 90, 302, 46, "#dbe8ff", 8), L("M309 113l8 9l15 -18", "#15803d", 5), T(344, 121, "Show desktop icons", 24, True, INK, "start"))
    s.add(lines(344, 166, (170, 136), 34, "#b6c2d4", 8))
    s.add(C(84, 196, 26, "none", "#2360d8", 4), C(84, 196, 38, "none", "#2360d8", 2.5, ' opacity=".55"'))
    s.add(clip("", R(22, 22, 596, 396, "#fff", 6), pointing_hand(84, 196, 1)))
    return s


LESSON = {"desktop-parts.svg": desktop_parts, "taskbar-corner.svg": taskbar_corner, "start-menu-areas.svg": start_menu_areas,
          "window-buttons.svg": window_buttons, "front-and-back.svg": front_and_back, "show-desktop-icons.svg": show_desktop_icons}


def section():
    s = Sheet("A monitor on a wooden table in a garden shed, showing hills and sunflowers, icons, two windows and a taskbar, with a potted plant", "amber", (480, 340))
    s.add(planks(0, 0, 480, 340), window(380, 34, 80, 78))
    s.add(SH(R(0, 276, 480, 64, v("#d9a066", "#9c6a35"))), R(0, 276, 480, 6, "#ffffff", e=' opacity=".3"'), L("M0 306H480", "#8a5a30", 2, ' opacity=".6"'))
    wall = R(52, 42, 272, 178, v("#8fd0ff", "#e3f4ff")) + C(292, 68, 13, "#ffe27a")
    wall += P("M52 170Q120 112 196 160Q260 120 324 150V220H52Z", v("#8fd477", "#4ea84f")) + P("M52 194Q150 150 240 198Q290 174 324 184V220H52Z", v("#5fb457", "#2f7d3c"))
    wall += "".join(G(x, y, sc, L("M0 16V0", "#2f7d3c", 2.5) + "".join(G(0, -3, 1, E(0, -7, 3.5, 7, "#ffd21f"), a) for a in range(0, 360, 60)) + C(0, -3, 4.5, "#8a5a30")) for x, y, sc in ((266, 172, 1), (290, 182, 1.2), (312, 170, .9)))
    wall += bin_icon(72, 64, .62) + folder_icon(72, 96, .62) + page_icon(72, 128, .62)
    for x, y, w, hh, bar in ((100, 62, 116, 88, ("#e8eef8", "#cfd9ea")), (150, 98, 122, 88, ("#bcd3ff", "#8fb2f5"))):
        wall += (SH(R(x, y, w, hh, "#ffffff", 6)) + P(f"M{x} {y + 18}V{y + 6}Q{x} {y} {x + 6} {y}H{x + w - 6}Q{x + w} {y} {x + w} {y + 6}V{y + 18}Z", v(*bar))
                 + buttons(x + w - 36, y + 9, 13, 7) + lines(x + 12, y + 34, (w - 40, w - 28, w - 52), 15, "#b6c2d4", 5) + R(x, y, w, hh, "none", 6, "#64748b", 1.5))
    wall += R(52, 198, 272, 22, v(*BAR)) + start_dots(146, 209, 2.6) + "".join(square(x, 209, c, 13) for x, c in ((168, "green"), (188, "amber"), (208, "purple")))
    wall += wifi(268, 213, .45) + speaker(286, 209, .45) + battery(306, 209, .45)
    s.add(E(188, 298, 90, 8, "#1e2f55", e=' opacity=".18"'), P("M172 228H204L212 290H164Z", v(*METAL)), SH(R(132, 286, 112, 12, v(*METAL), 6)))
    s.add(SH(R(40, 30, 296, 202, v(*DARK), 12)), clip("", R(52, 42, 272, 178, "#fff", 5), wall), C(188, 226, 2, "#7cf29a"))
    s.add(pot_plant(420, 312, 1.05))
    return s
