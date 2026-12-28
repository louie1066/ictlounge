"""Pictures of Section 1 of Computer Basics Intermediate (what is inside your PC): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *

PCB = ("#2a8a6e", "#14533f")
GOLD = ("#ffe08a", "#d69e2e")


# ---------- Parts ----------
def cpu(x, y, size):
    """A processor seen from above, x, y its middle: green base, gold contacts round it and a metal lid."""
    a = size / 2
    pins = "".join(R(x - a + size * (.09 + i * .095), y + dy, size * .045, size * .07, v(*GOLD), 1) for i in range(9) for dy in (-a - size * .045, a - size * .025))
    pins += "".join(R(x + dx, y - a + size * (.09 + i * .095), size * .07, size * .045, v(*GOLD), 1) for i in range(9) for dx in (-a - size * .045, a - size * .025))
    return pins + SH(R(x - a, y - a, size, size, v(*PCB), size * .07, "#0f3d2e", 2)) + SH(R(x - a * .76, y - a * .76, size * .76, size * .76, d("#f4f7fb", "#c3ccda", "#a3afc3"), size * .05, "#7c8aa2", 1.5))


def ram(x, y, w, hh):
    """A memory stick seen flat, x, y its middle: black chips, gold edge with a gap, a notch in each end."""
    a, b = x - w / 2, y - hh / 2
    out = SH(R(a, b, w, hh, v(*PCB), 3, "#0f3d2e", 1.5))
    cw = (w - 12) / 4
    out += "".join(R(a + 7 + i * cw, b + hh * .16, cw - 4, hh * .44, v(*DARK), 2) for i in range(4))
    out += R(a + 3, b + hh * .72, w - 6, hh * .28, v(*GOLD))
    out += "".join(L(f"M{a + 3 + i * (w - 6) / 24:.1f} {b + hh * .74:.1f}v{hh * .24:.1f}", "#a8741a", 1) for i in range(1, 24))
    out += R(a + w * .56, b + hh * .7, w * .035, hh * .32, "#ffffff", 1)
    out += C(a, y, hh * .09, "#ffffff") + C(a + w, y, hh * .09, "#ffffff")
    return out


def flat_drive(x, y, w, hh):
    """A closed 2.5-inch drive seen from above, x, y its middle: a flat metal box with screws and a blank label."""
    a, b = x - w / 2, y - hh / 2
    out = SH(R(a, b, w, hh, d("#64748b", "#3a475e", "#2a364b"), w * .05, "#19202f", 2))
    out += R(a + w * .11, b + hh * .17, w * .7, hh * .66, v("#ffffff", "#dfe6f0"), w * .03)
    out += lines(a + w * .18, b + hh * .34, (w * .46, w * .36, w * .5), hh * .15, "#8c99ad", max(2, hh * .05))
    out += "".join(C(px, py, max(1.6, w * .018), "#dfe6f0", "#475569", 1) for px in (a + w * .055, a + w * .945) for py in (b + w * .055, b + hh - w * .055))
    return out


def win_pane(x, y, s=1):
    """A plain four-pane window, not a logo."""
    return G(x, y, s, SH(R(-22, -20, 44, 40, "#ffffff", 4, "#51607a", 3.5)) + R(-18, -16, 36, 32, v("#9ed8ff", "#d9f0ff")) + L("M0 -18V18M-20 0H20", "#51607a", 3.5))


# ---------- 1 ----------
def what_specs_are():
    s = Sheet("A desktop PC beside a list of its specs: processor, memory, storage and Windows", "blue")
    s.add(R(0, 396, 640, 84, v("#e0ac72", "#b47c46")), R(0, 396, 640, 5, "#ffffff", e=' opacity=".35"'))
    s.add(G(120, 420, 2.45, tower(0, 0)))
    s.add(T(442, 60, "My PC specs", 36, True, TONES["blue"][3]))
    s.add(card(268, 82, 348, 376, 20))
    icons = (cpu(0, 0, 50), ram(0, 0, 72, 32), flat_drive(0, 0, 66, 46), win_pane(0, 0, 1.15))
    for i, (art, name) in enumerate(zip(icons, ("Processor", "Memory", "Storage", "Windows"))):
        y = 129 + i * 94
        s.add(G(334, y, 1, art), T(394, y + 11, name, 31, True, INK, "start"))
        if i < 3:
            s.add(L(f"M290 {y + 47}H594", "#dbe2ec", 2.5))
    return s


# ---------- 2 ----------
def processor_cores():
    s = Sheet("A processor chip drawn with four cores inside it", "teal")
    x, y, size = 320, 218, 364
    a = size / 2
    n = 15
    for i in range(n):
        p = -a + 22 + i * (size - 44 - 12) / (n - 1)
        for bx, by, bw, bh in ((p, -a - 17, 12, 24), (p, a - 7, 12, 24), (-a - 17, p, 24, 12), (a - 7, p, 24, 12)):
            s.add(R(x + bx, y + by, bw, bh, v(*GOLD), 3, "#a8741a", 1))
    s.add(SH(R(x - a, y - a, size, size, v(*PCB), 24, "#0f3d2e", 3)))
    s.add(SH(R(x - 150, y - 150, 300, 300, d("#f4f7fb", "#c3ccda", "#a3afc3"), 18, "#7c8aa2", 2)))
    for dx in (-134, 6):
        for dy in (-134, 6):
            cx, cy = x + dx, y + dy
            s.add(SH(R(cx, cy, 128, 128, v("#3f8cf0", "#1c4fae"), 12, "#17409c", 2)), R(cx + 9, cy + 9, 110, 110, "none", 8, "#8fc0ff", 2))
            s.add(T(cx + 64, cy + 76, "Core", 34, True, "#ffffff"))
    s.add(T(320, 454, "One chip, 4 cores", 34, True, TONES["teal"][3]))
    return s


# ---------- 3 ----------
def desk_and_cupboard():
    s = Sheet("A desk with open papers stands for memory, and a cupboard of folders stands for storage", "amber")
    s.add(panel(10, 12, 372, 456, "blue", 22), panel(394, 12, 236, 456, "green", 22))
    # Tess behind the desk
    s.add(SH(R(130, 120, 132, 190, v("#7a8cab", "#46566f"), 34)))
    s.add(G(196, 164, 1.3, girl()))
    s.add(SH(R(24, 292, 344, 20, v("#e0ac72", "#a8713d"), 4)), R(38, 312, 316, 58, v("#c08a55", "#8a5a30")))
    s.add(R(42, 370, 16, 30, "#80522a"), R(334, 370, 16, 30, "#80522a"))
    # open papers lying on the desk
    for x, y, rot in ((84, 292, -8), (196, 296, 2), (308, 292, 9)):
        s.add(G(x, y, 1, SH(P("M-44 -16H38L48 16H-52Z", "#ffffff", "#8c99ad", 1.5)) + L("M-32 -8H26M-35 0H30M-38 8H14", "#8c99ad", 2.5), rot))
    # her arms reach down to the papers
    skin, edge = SKINS["a"]
    sleeve = lambda dd: L(dd, "#1c5cb0", 27) + L(dd, "#2a7de1", 23)
    s.add(sleeve("M134 236Q112 250 108 280"), sleeve("M258 236Q280 250 284 280"))
    for x, flip in ((112, 1), (280, -1)):
        hand = P("M-13 -8Q0 -14 13 -8L15 4Q16 12 10 12L8 6L7 17Q5 21 2 17L1 8L-1 19Q-4 23 -6 18L-6 8L-9 15Q-12 18 -14 13L-14 0Z", skin, edge, 1.6)
        s.add(G(x, 286, 1, f'<g transform="scale({flip} 1)">{hand}</g>'))
    s.add(tag(196, 432, "Memory", 34, 210, "blue", True, 54))
    # cupboard of closed folders
    s.add(E(512, 400, 108, 8, "#1e2f55", e=' opacity=".18"'))
    s.add(SH(R(416, 34, 192, 362, v("#c99a6b", "#8a5a30"), 8)), R(428, 46, 168, 334, "#5b3a1e", 4))
    cols = (("#ffd76a", "#e09112"), ("#7cc3ff", "#2f6fc0"), ("#8fe0a8", "#2f9a55"), ("#f4a3a3", "#c93a3a"), ("#c9b0ff", "#7c3aed"))
    for row in range(4):
        foot = 122 + row * 84
        for i in range(5):
            x = 434 + i * 32
            s.add(SH(R(x, foot - 62 + (i + row) % 2 * 4, 27, 62 - (i + row) % 2 * 4, v(*cols[(i + row * 2) % 5]), 3, "#3f2a16", 1.2)),
                  R(x + 6, foot - 45, 15, 22, "#ffffff", 2), C(x + 13.5, foot - 12, 4, "#3f2a16"))
        s.add(R(424, foot, 176, 10, v("#e0ac72", "#a8713d"), 2))
    s.add(R(428, 396, 14, 8, "#5b3a1e"), R(582, 396, 14, 8, "#5b3a1e"))
    s.add(tag(512, 432, "Storage", 34, 200, "green", True, 54))
    return s


# ---------- 4 ----------
def hard_disk_open():
    """A hard disk with its lid off, 250 x 350, top left at 0,0."""
    out = SH(R(0, 0, 250, 350, v("#dfe6f0", "#8c99ad"), 18, "#475569", 2.5)) + R(12, 12, 226, 326, v("#56647c", "#2a364b"), 12)
    out += "".join(C(x, y, 5, "#dfe6f0", "#475569", 1.5) for x, y in ((12, 12), (238, 12), (12, 338), (238, 338), (12, 175), (238, 175)))
    cx, cy = 123, 130
    out += C(cx, cy, 108, "#1b2334") + SH(C(cx, cy, 102, d("#ffffff", "#aebbd0", "#f4f7fb", "#8c99ad", "#dfe6f0")))
    out += "".join(C(cx, cy, r, "none", "#ffffff", 1, ' opacity=".6"') for r in (52, 70, 88))
    out += P(f"M{cx} {cy}L{cx - 92} {cy - 44}A102 102 0 0 1 {cx - 44} {cy - 92}Z", "#ffffff", e=' opacity=".55"')
    out += C(cx, cy, 33, v(*METAL), "#64748b", 2) + C(cx, cy, 13, v("#8c99ad", "#475569"))
    out += "".join(C(cx + dx, cy + dy, 3.5, "#475569") for dx, dy in ((0, -23), (20, 12), (-20, 12)))
    # actuator: magnet, pivot, arm and head over the disc
    out += SH(P("M140 338Q146 268 196 252Q232 262 236 300V322Q236 338 220 338Z", v("#aab6c9", "#64748b"), "#475569", 2))
    out += SH(P("M188 262L130 180L124 165L134 160L143 172L222 244Q232 270 214 286Q190 292 188 262Z", v("#f4f7fb", "#aab6c9"), "#475569", 2.5))
    out += P("M193 250L146 186L198 232Z", "#56647c")
    out += R(121, 154, 17, 14, v(*DARK), 3, "#0f172a", 1)
    out += SH(C(206, 265, 19, v(*METAL), "#475569", 2)) + C(206, 265, 7, "#475569")
    out += L("M214 284Q206 322 120 320H62", "#e8a23c", 9) + R(30, 308, 36, 24, v(*DARK), 3)
    return out


def ssd_open():
    """An SSD with its lid off: the lower half of the case with a small board in it, 250 x 350."""
    out = SH(R(0, 0, 250, 350, v("#56647c", "#2a364b"), 18, "#19202f", 2.5)) + R(12, 12, 226, 326, "#1b2334", 12)
    out += "".join(C(x, y, 6, "#dfe6f0", "#475569", 1.5) for x, y in ((24, 24), (226, 24), (24, 326), (226, 326)))
    out += SH(R(40, 46, 170, 270, v(*PCB), 8, "#5fc29f", 2))
    out += L("M60 70V150l20 20M190 70V120l-24 24M66 290h50l14 -14M184 290V240", "#5fc29f", 2.5)

    def black(x, y, w, hh):
        pins = "".join(R(x - 6, y + 8 + i * 12, 7, 5, "#dfe6f0") + R(x + w - 1, y + 8 + i * 12, 7, 5, "#dfe6f0") for i in range(int((hh - 12) // 12)))
        return pins + SH(R(x, y, w, hh, d("#46566f", "#19202f"), 5)) + C(x + 10, y + 10, 3, "#8c99ad")

    out += black(58, 66, 58, 68) + black(134, 66, 58, 68) + black(58, 148, 58, 68) + black(134, 148, 58, 68) + black(90, 232, 70, 52)
    out += "".join(R(x, y, 14, 7, "#c98a4a", 1) for x, y in ((60, 232), (60, 248), (176, 232), (176, 248), (62, 268), (174, 268)))
    # connector at the foot
    out += R(62, 316, 126, 20, "#0f172a", 2) + "".join(R(68 + i * 8, 318, 5, 16, v(*GOLD)) for i in range(15) if i != 5)
    return out


def hdd_and_ssd():
    s = Sheet("A hard disk with a spinning disc and arm beside an SSD with chips and no moving parts", "grey")
    s.add(T(167, 46, "Hard disk", 34, True, TONES["blue"][3]), T(473, 46, "SSD", 34, True, TONES["green"][3]))
    s.add(G(42, 66, 1, hard_disk_open()), G(348, 66, 1, ssd_open()))
    s.add(T(473, 460, "No moving parts", 30, True, TONES["green"][3]))
    return s


# ---------- 5 ----------
def drive_shapes():
    """Both drives at 3.2 units to the millimetre: 100 x 70 mm and 80 x 22 mm."""
    s = Sheet("A flat 2.5-inch drive beside a small thin M.2 drive", "purple", (640, 390))
    s.add(flat_drive(180, 190, 320, 224))
    x, y, w, hh = 362, 155, 256, 70
    # stick: gold edge with its notch on the left end, half round screw notch on the right end
    s.add(SH(P(f"M{x + 16} {y}H{x + w}V{y + hh / 2 - 9}A9 9 0 0 0 {x + w} {y + hh / 2 + 9}V{y + hh}H{x + 16}Z", v(*PCB), "#0f3d2e", 2)))
    s.add(P(f"M{x} {y + 4}H{x + 17}V{y + hh - 4}H{x}V{y + 27}H{x + 11}V{y + 18}H{x}Z", v(*GOLD), "#a8741a", 1.2))
    s.add("".join(L(f"M{x + 2} {y + i}h13", "#a8741a", 1.4) for i in (10, 33, 39, 45, 51, 57)))
    s.add(L(f"M{x + w} {y + hh / 2 - 9}A9 9 0 0 0 {x + w} {y + hh / 2 + 9}", "#e2b84a", 6))
    for bx, bw in ((32, 52), (96, 70), (176, 58)):
        s.add(SH(R(x + bx, y + 11, bw, hh - 22, d("#46566f", "#19202f"), 4)), C(x + bx + 9, y + 20, 2.5, "#8c99ad"))
    s.add("".join(R(x + 24, y + 12 + i * 11, 5, 6, "#c98a4a") for i in range(5)))
    s.add(T(180, 58, "2.5-inch", 34, True, TONES["blue"][3]), T(490, 132, "M.2", 34, True, TONES["purple"][3]))
    # ruler with no numbers
    s.add(SH(R(16, 326, 608, 46, v("#ffe9a8", "#f2c04a"), 6, "#b9861c", 1.5)))
    s.add("".join(L(f"M{28 + i * 16} 327v{22 if i % 5 == 0 else 12}", "#7a5410", 2) for i in range(37)))
    return s


# ---------- 6 ----------
def tortoise(x, y):
    """A tortoise walking to the right, its feet on y."""
    skin = v("#b7d97a", "#6f9a3c")
    foot = lambda fx: SH(P(f"M{fx - 13} -26H{fx + 11}L{fx + 15} -4Q{fx + 15} 0 {fx + 10} 0H{fx - 11}Q{fx - 15} 0 {fx - 15} -4Z", skin, "#4c7228", 2))
    art = E(4, 0, 90, 8, "#1e2f55", e=' opacity=".18"') + foot(-38) + foot(42) + P("M-62 -30L-84 -20L-58 -18Z", skin, "#4c7228", 2)
    art += SH(P("M48 -34Q60 -62 80 -66Q102 -68 104 -50Q105 -36 88 -34Q74 -34 66 -18L48 -16Z", skin, "#4c7228", 2)) + C(86, -54, 4.5, INK) + C(87.5, -55.5, 1.5, "#fff") + L("M90 -42Q97 -41 101 -46", "#3f5f20", 2.2)
    art += SH(P("M-66 -24Q-62 -92 -2 -94Q56 -92 62 -24Q0 -10 -66 -24Z", v("#c98a4a", "#7a4a22"), "#4d2b14", 2.5))
    art += L("M-24 -76L2 -84L28 -74L32 -52L4 -42L-24 -52ZM-24 -76L-44 -64M28 -74L46 -62M-24 -52L-46 -34M32 -52L48 -32M4 -42V-20", "#4d2b14", 2.5)
    art += P("M-66 -24Q0 -10 62 -24Q60 -14 50 -13Q0 -2 -54 -13Q-64 -15 -66 -24Z", v("#e8bd86", "#b47c46"), "#4d2b14", 2)
    return G(x, y, 1, art)


def walker(x, y):
    """Tess walking briskly to the right, the lower foot on y."""
    skin, edge = SKINS["a"]
    trousers, far = v("#47608c", "#2c3f63"), "#24344f"
    shoe = lambda sx, sy, rot, col: G(sx, sy, 1, SH(P("M-12 -12H6Q26 -9 27 0Q28 6 20 6H-12Q-16 6 -16 0V-8Q-16 -12 -12 -12Z", col)), rot)
    leg = lambda dd, col: L(dd, col, 25)
    arm = lambda dd, hx, hy, col: L(dd, col, 17) + C(hx, hy, 9, skin, edge, 1.5)
    art = E(0, 0, 64, 7, "#1e2f55", e=' opacity=".18"')
    art += arm("M2 -150L-30 -122L-48 -100", -50, -96, "#1c5cb0")
    art += leg("M0 -92L-24 -52L-50 -20", far) + shoe(-50, -14, 34, "#19202f")
    art += leg("M4 -92L32 -58L38 -12", "#3d5680") + shoe(40, -6, -6, v("#3b4a63", "#19202f"))
    art += SH(P("M-18 -90Q-20 -140 -6 -162Q10 -172 24 -160Q28 -130 20 -88Q0 -80 -18 -90Z", v("#2a7de1", "#1c5cb0")))
    art += P("M1 -176H17V-160Q9 -154 1 -160Z", edge)
    art += C(10, -190, 22, rad(skin, skin, edge)) + P("M28 -196L37 -185L29 -182Z", skin)
    art += P("M-12 -186Q-20 -218 10 -214Q34 -214 33 -196Q22 -204 14 -204Q6 -188 2 -176Q-4 -162 -22 -156Q-36 -158 -42 -150Q-36 -170 -22 -176Q-14 -180 -12 -186Z", v(*HAIR["red"]))
    art += E(5, -188, 3.5, 5, edge) + E(22, -193, 2.6, 3.4, INK) + L("M18 -201Q23 -204 28 -200", HAIR["red"][1], 2.4) + L("M20 -177Q26 -175 29 -179", "#8a3b34", 2.4)
    art += arm("M6 -150L18 -116L48 -122", 52, -123, "#2a7de1")
    return G(x, y, 1, art)


def minimum_and_recommended():
    s = Sheet("A low step marked Minimum and a higher, more comfortable step marked Recommended", "green")
    s.add(R(0, 440, 640, 40, v("#8fd477", "#4ea84f")))
    for x, y, w, c1, c2, edge in ((22, 340, 288, "#ffe3a6", "#e9a63a", "#85390a"), (310, 250, 308, "#c5f0d3", "#45b56c", "#0f5c2c")):
        s.add(SH(R(x, y, w, 452 - y, v(c1, c2), 8, edge, 2.5)), R(x + 3, y + 3, w - 6, 12, "#ffffff", 5, e=' opacity=".55"'))
    s.add(tag(166, 396, "Minimum", 32, 220, "amber", True, 56), tag(464, 396, "Recommended", 32, 260, "green", True, 56))
    s.add(tortoise(150, 340))
    s.add(walker(474, 250))
    for i, (y, n) in enumerate(((100, 36), (132, 52), (176, 30))):
        s.add(L(f"M{404 - n} {y}h{n}", "#15803d", 5, ' opacity=".55"'))
    return s


# ---------- 7 ----------
def reading_an_advert():
    s = Sheet("A magnifying glass over a PC advert that lists processor, memory, SSD, Windows and condition", "blue", (640, 520))
    s.add(R(0, 0, 640, 520, v("#f4dfbf", "#e2bd8a")), "".join(L(f"M0 {y}H640", "#c9a372", 2, ' opacity=".5"') for y in range(62, 520, 62)))
    s.add(SH(R(52, 20, 520, 460, v("#ffffff", "#f2f5fa"), 16)), R(64, 32, 496, 436, "none", 10, "#2360d8", 3))
    # the PC in the advert
    s.add(R(80, 48, 220, 404, v("#e8f2ff", "#c4dcff"), 12), R(80, 370, 220, 82, v("#d5b28a", "#b48a5c"), 0))
    s.add(G(128, 388, 1.6, tower(0, 0)), monitor(232, 388, 112, 82))
    s.add(keyboard(216, 430, 140, 28))
    for i, name in enumerate(("Processor", "Memory", "SSD", "Windows", "Used or new")):
        y = 92 + i * 76
        s.add(C(336, y, 8, "#2360d8"), T(358, y + 11, name, 31, True, INK, "start"))
        if i < 4:
            s.add(L(f"M326 {y + 38}H540", "#dbe2ec", 2.5))
    s.add(G(560, 446, 1, magnifier(30)))
    return s


# ---------- Section picture ----------
def section():
    s = Sheet("A shed desk with a desktop PC showing its chip, memory and drive, a notebook and pencil and a plant pot", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(28, 32, 124, 108))
    s.add(P("M28 140H152L260 318H70Z", "#fff6c4", e=' opacity=".25"'))
    s.add(R(0, 318, 480, 22, v("#c99a6b", "#a5774c")), desk_front(14, 254, 452, 17, 62))
    # the PC, its side panel wide enough for the three parts
    s.add(E(318, 260, 112, 7, "#1e2f55", e=' opacity=".2"'))
    s.add(SH(P("M366 46L408 34V240L366 256Z", v("#2b374c", "#141b29")) + P("M222 46L264 34H408L366 46Z", v("#8796ae", "#596781"))))
    s.add(SH(R(222, 46, 144, 210, h("#5a6b86", "#35425a", "#2a364b"), 8)), R(232, 58, 124, 186, v("#eef5ff", "#cfe1ff"), 8, "#8fa0bb", 2))
    s.add(cpu(294, 94, 44), ram(294, 152, 92, 34), flat_drive(294, 208, 76, 52))
    s.add("".join(L(f"M{374} {190 + i * 9}l26 -8", "#0d121d", 3) for i in range(5)), C(387, 70, 8, v(*METAL), "#1b2334", 2))
    s.add(R(232, 254, 16, 7, "#141b29", 2), R(340, 254, 16, 7, "#141b29", 2))
    # notebook and pencil on the desk
    s.add(SH(P("M70 224H176L188 254H56Z", v("#ffffff", "#e6ebf3"), "#2360d8", 2.5)), L("M84 233H166M80 240H170M76 247H140", "#8c99ad", 2))
    s.add("".join(C(78 + i * 12, 224, 3, "none", "#475569", 2) for i in range(9)))
    s.add(G(178, 241, .72, pencil(), -8))
    s.add(pot_plant(437, 254, 1.05))
    return s


LESSON = {"what-specs-are.svg": what_specs_are, "processor-cores.svg": processor_cores, "desk-and-cupboard.svg": desk_and_cupboard,
          "hdd-and-ssd.svg": hdd_and_ssd, "drive-shapes.svg": drive_shapes, "minimum-and-recommended.svg": minimum_and_recommended,
          "reading-an-advert.svg": reading_an_advert}
