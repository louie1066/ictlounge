"""Pictures of Section 2 of Computer Basics Intermediate (Upgrade Safely): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos. The PC inside follows js/pc-lab-upgrade.js:
green board, memory slots with clips, drive bays, M.2 slot and a closed power supply. An open case never has a cable in it."""
from computer_art_lib import *
from computer_diagrams_s11 import pulled_plug, wall_socket

BOARD = ("#23806a", "#12463a")
GOLD = ("#ffe27a", "#c99a2c")
CHIP = ("#39435a", "#141a27")
TESS, IVAN = ("a", "#2a7de1", "#1c57a8"), ("d", "#2f9a55", "#17663a")   # skin, sleeve, sleeve shade


# ---------- Parts ----------
def stick(x, y, w, hh, notch, chips=8, pmic=False):
    """A memory stick seen flat, top left at x, y, gold contacts along the bottom. notch: how far along the gap is (0 to 1)."""
    nx, nw, g = x + w * notch, max(5, w * .022), hh * .2
    edge = (f"M{x + 4} {y}H{x + w - 4}Q{x + w} {y} {x + w} {y + 4}V{y + hh * .42}a{hh * .07} {hh * .07} 0 0 0 0 {hh * .14}V{y + hh}"
            f"H{nx + nw / 2}V{y + hh - g * .55}a{nw / 2} {nw / 2} 0 0 0 {-nw} 0V{y + hh}H{x}V{y + hh * .56}a{hh * .07} {hh * .07} 0 0 0 0 {-hh * .14}V{y + 4}Q{x} {y} {x + 4} {y}Z")
    out = SH(P(edge, v("#2f9e68", "#166b45"), "#0e4a30", 2))
    step = max(4.6, w / 80)
    px = x + 7
    while px < x + w - 9:
        if px + step * .65 < nx - nw / 2 - 1 or px > nx + nw / 2 + 1:
            out += R(px, y + hh - g, step * .65, g - 1.5, v(*GOLD), 1)
        px += step
    each, mid = chips // 2, w * (.09 if pmic else .045)
    cw = (w / 2 - mid - w * .045) / each
    for side in (0, 1):
        for i in range(each):
            cx = x + (w * .045 if side == 0 else w / 2 + mid) + i * cw
            out += R(cx + 2, y + hh * .17, cw - 4, hh * .46, v(*CHIP), 3) + R(cx + 6, y + hh * .23, cw * .35, max(2, hh * .03), "#77839b", 1)
    if pmic:
        out += R(x + w / 2 - w * .035, y + hh * .26, w * .07, hh * .27, v("#56647c", "#232c3d"), 2) + "".join(R(x + w / 2 - w * .05 + i * w * .026, y + hh * .6, w * .016, hh * .08, "#e8c873", 1) for i in range(4))
    return out


def ssd25(x, y, w, hh, words=True):
    """A 2.5-inch SSD seen from above, top left at x, y; along the foot a small data connector and a wider power connector."""
    tongue = lambda a, b: (R(a, y + hh - 2, b, hh * .09, "#141b29", 2) + "".join(R(a + 4 + i * 6, y + hh + 1, 3, hh * .09 - 6, v(*GOLD), .8) for i in range(int((b - 6) // 6))))
    out = tongue(x + w * .13, w * .2) + tongue(x + w * .39, w * .46)
    out += SH(R(x, y, w, hh, v("#56647c", "#262f41"), w * .06, "#141b29", 2)) + R(x + w * .1, y + hh * .12, w * .8, hh * .7, v("#e6ecf5", "#aab6c9"), w * .04)
    out += "".join(C(x + a * w, y + b * hh, w * .022, "#aab6c9", "#141b29", 1.2) for a in (.055, .945) for b in (.045, .955))
    return out + (T(x + w / 2, y + hh * .52, "SSD", max(22, round(w * .2)), True, "#1e2a40") if words else "")


def m2(x, y, w, hh, keys):
    """An M.2 drive standing on its contacts, top left at x, y. keys: notch places across the gold edge (0 to 1)."""
    foot, g, nw = y + hh, hh * .085, w * .11
    path = f"M{x} {y + 4}Q{x} {y} {x + 4} {y}H{x + w / 2 - w * .14}a{w * .14} {w * .14} 0 0 0 {w * .28} 0H{x + w - 4}Q{x + w} {y} {x + w} {y + 4}V{foot}"
    for k in sorted(keys, reverse=True):
        path += f"H{x + w * k + nw / 2}V{foot - g * .55}a{nw / 2} {nw / 2} 0 0 0 {-nw} 0V{foot}"
    out = SH(P(path + f"H{x}Z", v("#263449", "#121a28"), "#0b111c", 2))
    out += P(f"M{x + w / 2 - w * .14} {y}a{w * .14} {w * .14} 0 0 0 {w * .28} 0", "none", v(*GOLD), 4)
    px = x + 4
    while px < x + w - 6:
        if all(px + 3 < x + w * k - nw / 2 or px > x + w * k + nw / 2 for k in keys):
            out += R(px, foot - g, 3, g - 2, v(*GOLD), .8)
        px += 5
    out += "".join(R(x + w * .14, y + hh * a, w * .72, hh * .17, v("#56647c", "#2a364b"), 4) for a in (.14, .36))
    out += R(x + w * .2, y + hh * .6, w * .6, hh * .14, v("#8c99ad", "#56647c"), 3) + "".join(R(x + w * .14 + i * w * .16, y + hh * .8, w * .08, hh * .035, "#c9a372", 1) for i in range(5))
    return out


def clip_(x, y, hh, lean):
    """A white memory slot clip standing on x, y."""
    return G(x, y, 1, SH(R(-7, -hh, 14, hh, v("#ffffff", "#c3ccda"), 5, "#64748b", 2)) + R(-7, -hh, 14, 7, "#aab6c9", 3), lean)


def fan(x, y, r):
    blades = "".join(G(x, y, 1, P(f"M0 0Q{r * .1} {-r * .75} {r * .62} {-r * .62}Q{r * .74} {-r * .2} 0 0Z", "#aab6c9"), i * 51.4) for i in range(7))
    return SH(R(x - r - 6, y - r - 6, 2 * r + 12, 2 * r + 12, v("#2a364b", "#0f172a"), 10, "#64748b", 2)) + C(x, y, r, "#1e293b", "#94a3b8", 2.5) + blades + C(x, y, r * .26, v(*METAL))


def supply(x, y, w, hh):
    """The power supply: a closed metal box with its fan grille."""
    cx, cy, r = x + w * .3, y + hh / 2, hh * .36
    out = SH(R(x, y, w, hh, v("#eef2f8", "#9aa7bb"), 8, "#475569", 2.5))
    out += C(cx, cy, r, v("#4b5872", "#253044"), "#64748b", 2) + "".join(C(cx, cy, r * k, "none", "#aab6c9", 2) for k in (.78, .52, .26))
    out += L(f"M{cx - r} {cy}H{cx + r}M{cx} {cy - r}V{cy + r}", "#aab6c9", 2)
    out += "".join(C(x + a, y + b, 3.4, "#e8edf4", "#475569", 1.2) for a in (9, w - 9) for b in (9, hh - 9))
    return out


def interior(psu_extra=""):
    """An open desktop case seen from the side, cover off, nothing plugged in. 380 x 420, top left at 0, 0; the back is on the right."""
    out = SH(R(0, 0, 380, 420, v("#46566f", "#232c3d"), 16)) + R(10, 10, 360, 400, v("#eef2f8", "#aab6c9"), 9, "#7c8aa2", 2) + R(26, 26, 328, 368, v("#8c99ad", "#66738b"), 6)
    out += "".join(C(a, b, 4, "#eef2f8", "#56647c", 1.4) for a, b in ((18, 18), (362, 18), (18, 402), (362, 402)))
    # board
    out += SH(R(132, 36, 208, 244, v(*BOARD), 6, "#0b3b2e", 2)) + L("M146 264h52l14 -14M330 160v70l-14 14M150 48h44M244 176h60l12 12", "#5cc0a0", 2)
    out += R(340, 48, 26, 40, v(*METAL), 3, "#64748b", 1.5) + R(340, 96, 26, 26, v(*METAL), 3, "#64748b", 1.5) + R(348, 56, 12, 9, "#2a364b", 1) + R(348, 72, 12, 9, "#2a364b", 1) + R(348, 103, 12, 12, "#2a364b", 1)
    out += fan(270, 100, 38)
    for i, x in enumerate((162, 190)):
        out += R(x - 9, 48, 18, 134, "#0f172a", 3, "#64748b", 1.5) + R(x - 2.5, 54, 5, 122, "#475569")
        if i == 0:
            out += R(x - 6, 56, 12, 118, v("#2f9e68", "#166b45"), 2, "#0e4a30", 1.5) + "".join(R(x - 4, 62 + k * 18, 8, 12, "#141a27", 1) for k in range(6))
        out += clip_(x, 56, 16, 0 if i == 0 else -20) + clip_(x, 186, 16, 0 if i == 0 else 20)
    out += R(172, 200, 110, 14, "#0f172a", 3, "#64748b", 1.5) + R(148, 232, 168, 12, "#e8edf4", 3, "#64748b", 1.5) + R(148, 254, 168, 12, "#0f172a", 3, "#64748b", 1.5) + C(300, 207, 5, v(*GOLD), "#8a6a1c", 1.2)
    # drive bays
    for y, full in ((44, True), (128, False)):
        out += SH(R(34, y, 84, 70, v("#d5dde9", "#8c99ad"), 6, "#475569", 2)) + R(40, y + 6, 72, 58, "#2a364b", 4)
        if full:
            out += R(44, y + 10, 64, 50, v("#eef2f8", "#9aa7bb"), 4) + C(70, y + 35, 17, "#dfe6f0", "#7c8aa2", 1.5) + C(70, y + 35, 4, "#64748b") + L(f"M98 {y + 50}L80 {y + 36}", "#475569", 4)
    # tidy cables from the supply
    for dd, col in (("M222 326C200 290 160 300 118 290C80 282 76 250 76 200", "#1b2334"), ("M232 326C226 300 210 292 196 280", "#e0a21c"), ("M214 330C170 322 60 340 50 250V114", "#1b2334")):
        out += L(dd, col, 7)
    return out + supply(198, 306, 156, 88) + psu_extra


def bolt(x, y, s=1):
    """A yellow warning triangle with a lightning flash, centred."""
    return G(x, y, s, SH(P("M0 -30L32 24Q34 29 28 29H-28Q-34 29 -32 24Z", v("#ffe05a", "#f5b50b"), "#2a2320", 4)) + P("M3 -15L-11 8H-1L-5 24L12 0H2L8 -15Z", "#2a2320"))


def hand(x, y, who, rot=0, flip=False, s=1):
    """A hand with one finger out; its tip is at x, y and it points right before turning. The arm goes back to the left."""
    skin, top, shade = who
    c, edge = v(*SKINS[skin]), SKINS[skin][1]
    body = (SH(P("M-190 -20H-98V36H-190Z", v(top, shade))) + R(-108, -22, 16, 60, v(top, shade), 5, shade, 2)
            + SH(P("M-96 -14Q-74 -24 -52 -12H-10Q1 -12 1 -2Q1 8 -10 8H-46L-46 36Q-60 44 -96 32Z", c, edge, 2.2))
            + "".join(R(-66, 8 + i * 11, 30 - i * 4, 12, c, 6, edge, 2) for i in range(3))
            + P("M-84 -4Q-64 -10 -42 2Q-36 10 -46 10Q-62 6 -78 12Z", c, edge, 2) + L("M-14 -6H-5", edge, 1.8))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s} {-s if flip else s})">{body}</g>'


def label(x, y, t, tone, size=26, w=None):
    return tag(x, y, t, size, w, tone, True, size * 1.9)


# ---------- 1. Find the slow part first ----------
def windows_():
    out = ""
    for x, y, col in ((-52, -44, "#3a7be8"), (-26, -26, "#9b6cf0"), (0, -8, "#e8772e")):
        out += SH(R(x, y, 66, 50, "#ffffff", 6, col, 2.5)) + P(f"M{x} {y + 14}V{y + 6}Q{x} {y} {x + 6} {y}H{x + 60}Q{x + 66} {y} {x + 66} {y + 6}V{y + 14}Z", col)
        out += lines(x + 9, y + 26, (44, 34), 11, "#c3ccda", 5)
    return out


def slow_part_first():
    s = Sheet("A magnifying glass over a PC, with cards for memory, drive and too many open apps", "blue", (640, 500))
    s.add(panel(12, 56, 178, 214, "green"), stick(28, 118, 146, 52, .57, 6), label(101, 232, "Memory", "green", 26, 148))
    s.add(panel(450, 56, 178, 214, "amber"), ssd25(500, 82, 78, 108), label(539, 232, "Drive", "amber", 26, 148))
    s.add(G(298, 272, 1.9, tower(0, 0)))
    s.add(G(320, 122, .86, magnifier(68)))
    s.add(label(320, 314, "Look first", "blue", 30, 190))
    s.add(panel(160, 350, 320, 140, "purple"), G(232, 420, 1.15, windows_()), T(400, 414, "Too many", 28, True, TONES["purple"][3]), T(400, 448, "apps", 28, True, TONES["purple"][3]))
    return s


# ---------- 2. Long and short memory ----------
def memory_shapes():
    s = Sheet("A long desktop memory stick beside a much shorter laptop memory stick", "grey", (640, 430))
    # drawn to scale: 133 mm and 68 mm long, both about 31 mm high
    s.add(panel(14, 14, 612, 194, "blue", 22), T(40, 54, "DIMM", 34, True, TONES["blue"][3], "start"), T(600, 54, "Desktop PC", 28, True, INK, "end"))
    s.add(stick(54, 70, 532, 124, .55, 8))
    s.add(panel(14, 222, 612, 194, "teal", 22), T(40, 262, "SO-DIMM", 34, True, TONES["teal"][3], "start"), T(600, 262, "Laptop", 28, True, INK, "end"))
    s.add(stick(54, 278, 272, 120, .47, 4))
    return s


# ---------- 3. The DDR number ----------
def memory_notches():
    s = Sheet("DDR3, DDR4 and DDR5 memory with the notch in a different place on each", "grey", (640, 500))
    for i, (name, notch, pmic, tone) in enumerate((("DDR3", .39, False, "amber"), ("DDR4", .58, False, "blue"), ("DDR5", .49, True, "purple"))):
        y = 14 + i * 142
        s.add(panel(14, y, 612, 132, tone, 20), T(78, y + 72, name, 32, True, TONES[tone][3]))
        x, w = 144, 462
        s.add(stick(x, y + 20, w, 90, notch, 8, pmic))
        s.add(C(x + w * notch, y + 106, 17, "none", "#ffffff", 8), C(x + w * notch, y + 106, 17, "none", "#d62f2f", 4.5))
    s.add(label(320, 466, "They do not mix", "red", 28, 270))
    return s


# ---------- 4. Three drive shapes ----------
def sata_and_m2():
    s = Sheet("A flat 2.5-inch drive and two thin M.2 drives, one SATA and one NVMe", "grey", (640, 440))
    # to scale: 70 x 100 mm for the flat drive, 22 x 80 mm for the M.2 sticks
    s.add(panel(10, 14, 268, 412, "amber", 22), panel(286, 14, 168, 412, "teal", 22), panel(462, 14, 168, 412, "blue", 22))
    s.add(ssd25(39, 40, 210, 282))
    s.add(m2(334, 52, 72, 270, (.19, .79)), m2(510, 52, 72, 270, (.19,)))
    for x, a, b, tone in ((144, "2.5-inch", "SATA", "amber"), (370, "M.2", "SATA", "teal"), (546, "M.2", "NVMe", "blue")):
        s.add(T(x, 385, a, 28, True, TONES[tone][3]), T(x, 415, b, 28, True, TONES[tone][3]))
    return s


# ---------- 5. Power off properly ----------
def off_screen():
    sym = L("M0 -24V-4M-13 -18a23 23 0 1 0 26 0", "#ffffff", 7)
    return (E(0, 78, 62, 7, "#1e2f55", e=' opacity=".18"') + P("M-13 40H13L18 72H-18Z", v(*METAL)) + SH(R(-44, 68, 88, 10, v(*METAL), 5))
            + SH(R(-96, -62, 192, 112, v(*DARK), 11)) + R(-87, -53, 174, 94, v("#3a63b8", "#1d3470"), 5) + G(0, -2, 1.15, sym))


def button_press():
    """The top front of a PC with its round power button."""
    case = SH(R(62, -52, 82, 132, v("#5a6b86", "#2a364b"), 12)) + R(74, 36, 58, 6, "#161d2c", 3) + R(74, 50, 58, 6, "#161d2c", 3) + R(74, 64, 58, 6, "#161d2c", 3)
    button = C(103, -12, 30, v("#dfe6f0", "#8c99ad")) + C(103, -12, 22, v(*METAL), "#48566e", 2) + L("M103 -25V-13M95 -20a11.5 11.5 0 1 0 16 0", "#0a7d96", 3.4)
    return case + button


def power_off_order():
    s = Sheet("Four safety steps: shut down, unplug, hold the power button, then touch bare metal", "grey", (640, 520))
    for x, y, tone in ((10, 10, "blue"), (325, 10, "amber"), (10, 265, "purple"), (325, 265, "green")):
        s.add(panel(x, y, 305, 245, tone, 22))
    s.add(G(162, 100, 1, off_screen()))
    s.add(wall_socket(394, 98, 104, 104), pulled_plug(550, 92, 1.15))
    s.add(G(66, 350, 1, button_press()), hand(160, 340, TESS, 0, False, .78))
    s.add(C(250, 420, 33, v("#ffffff", "#e3eaf4"), "#334155", 5), R(244, 376, 12, 9, "#334155", 2), T(250, 431, "15", 30, True, INK))
    # open case, unplugged; the finger rests on the bare metal of the rim, far from the power supply
    s.add(G(345, 274, .43, interior()))
    s.add(hand(501, 360, TESS, 180, True, .66))
    for x, y, t, tone in ((162, 228, "1 Shut down", "blue"), (477, 228, "2 Unplug", "amber"), (162, 483, "3 Hold the button", "purple"), (477, 483, "4 Touch metal", "green")):
        s.add(T(x, y, t, 27, True, TONES[tone][3]))
    return s


# ---------- 6. The power supply stays shut ----------
def screwdriver():
    return SH(R(-62, -15, 58, 30, v("#ffb03c", "#dd6b08"), 11, "#8a4206", 2)) + L("M-50 -6H-16M-50 6H-16", "#8a4206", 3) + R(-6, -9, 12, 18, v(*METAL), 3, "#475569", 1.5) + R(6, -5, 52, 10, v(*METAL), 3, "#475569", 1.5) + P("M56 -5L70 -2V2L56 5Z", "#475569")


def power_supply_never():
    s = Sheet("An open PC with a warning on the power supply box: never open it", "grey", (640, 460))
    warn = R(192, 300, 168, 100, "none", 12, "#ffffff", 11) + R(192, 300, 168, 100, "none", 12, "#d62f2f", 7) + bolt(316, 348, 1.05)
    s.add(G(18, 20, 1, interior(warn)))
    s.add(SH(R(414, 200, 214, 114, v("#fff0f0", "#ffcfcf"), 18, "#c92a2a", 4)), T(521, 250, "Never open", 32, True, TONES["red"][3]), T(521, 290, "this", 32, True, TONES["red"][3]))
    s.add(G(521, 390, 1.1, screwdriver(), -20))
    s.add(L("M476 345L566 435M566 345L476 435", "#ffffff", 19), L("M476 345L566 435M566 345L476 435", "#d62f2f", 11))
    return s


# ---------- 7. Line up, press, click ----------
def memory_click():
    s = Sheet("Pressing a memory stick into its slot: line up the notch and press both ends until it clicks", "blue", (640, 500))
    x, y, w, hh, notch = 100, 186, 440, 104, .57
    nx = x + w * notch
    s.add(SH(R(26, 390, 588, 26, v(*BOARD), 6, "#0b3b2e", 2)), "".join(R(42 + i * 40, 416, 12, 7, "#c9d2e0", 2) for i in range(15)))
    # open clips, then the slot with the bump that fits the notch
    s.add(clip_(84, 392, 86, -24), clip_(556, 392, 86, 24))
    s.add(SH(R(94, 356, 452, 34, v("#3b4a63", "#141c2b"), 4, "#0f172a", 2)), R(102, 356, 436, 9, "#070b12", 2), R(nx - 4.5, 340, 9, 26, v("#8c99ad", "#475569"), 2, "#0f172a", 1.5))
    s.add(stick(x, y, w, hh, notch, 8))
    s.add(L(f"M{nx} {y + hh + 4}V336", "#d62f2f", 4, ' stroke-dasharray="7 7"'))
    s.add(label(217, 323, "Line up the notch", "red", 24, 240), L(f"M337 323H{nx - 9}", "#d62f2f", 3.5))
    # both hands press down on the top edge at the two ends
    s.add(hand(132, y + 2, IVAN, 90, False, 1), hand(508, y + 2, IVAN, 90, True, 1))
    for ax in (208, 432):
        s.add(L(f"M{ax} 96V140", "#17663a", 10), head_at(ax, 164, 90, "green", 1.2))
    s.add(label(320, 54, "Press both ends", "green", 28, 260))
    s.add(label(468, 462, "Click", "blue", 30, 130))
    s.add("".join(L(d_, "#2360d8", 5) for d_ in ("M584 318l14 -14", "M592 344h20", "M56 318l-14 -14", "M48 344h-20")))
    return s


# ---------- 8. An M.2 SSD ----------
def m2_side(y, flat):
    """Side view of the board: the M.2 slot on the left, the little post for the screw at the far end. y is the top of the board."""
    out = SH(R(60, y, 500, 24, v(*BOARD), 5, "#0b3b2e", 2)) + "".join(R(90 + i * 46, y + 24, 12, 6, "#c9d2e0", 2) for i in range(10))
    out += R(466, y - 21, 22, 21, v("#ffe7a0", "#c99a2c"), 2, "#8a6a1c", 1.5)
    drive = (R(0, -6, 340, 12, v("#263449", "#121a28"), 2, "#0b111c", 1.5) + R(2, -5, 30, 10, v(*GOLD), 1)
             + "".join(R(a, -20, b, 14, v("#56647c", "#2a364b"), 2) for a, b in ((60, 70), (146, 70), (232, 44))))
    out += G(140, y - 27, 1, drive, 0 if flat else -17)
    out += SH(P(f"M104 {y - 44}H158V{y - 33}H140V{y - 21}H158V{y}H104Z", v("#39435a", "#141a27"), "#0b111c", 2))
    return out


def m2_screw():
    s = Sheet("Fitting an M.2 drive: slide it in at a slant, press it flat and fit the small screw", "grey", (640, 500))
    s.add(panel(12, 12, 616, 232, "blue", 22), panel(12, 256, 616, 232, "green", 22))
    s.add(m2_side(200, False))
    # the arrow runs beside the drive, along its slant, towards the slot
    s.add(L("M424 33L283 76", "#17409c", 9), head_at(260, 83, 163, "blue", 1.2), label(130, 62, "Slide in", "blue", 30, 170))
    s.add(m2_side(444, True))
    # the tiny screw and the screwdriver over the far end
    s.add(R(470, 411, 14, 6, v(*METAL), 2, "#475569", 1.5), R(474, 417, 6, 12, "#8c99ad", 1))
    s.add(SH(R(465, 276, 24, 62, v("#ffb03c", "#dd6b08"), 9, "#8a4206", 2)), R(473, 338, 8, 66, v(*METAL), 2, "#475569", 1.5), P("M473 404H481L479 411H475Z", "#475569"))
    s.add(label(150, 306, "Press flat", "green", 30, 190), L("M296 306V366", "#17663a", 10), head_at(296, 392, 90, "green", 1.3))
    s.add(label(566, 334, "Screw", "green", 28, 108))
    return s


# ---------- The section picture ----------
def lying_pc():
    """An open desktop case lying on its side, seen from the front and a little above. About 270 x 150, x 0 is the middle, y 0 the foot."""
    out = E(0, 0, 144, 10, "#1e2f55", e=' opacity=".22"')
    out += SH(P("M-136 -30H136V-4Q136 0 130 0H-130Q-136 0 -136 -4Z", v("#46566f", "#232c3d")) + P("M-108 -148H108L136 -30H-136Z", v("#eef2f8", "#aab6c9"), "#56647c", 2.5))
    out += P("M-99 -140H99L122 -39H-122Z", v("#66738b", "#8c99ad"), "#7c8aa2", 1.5)
    out += P("M-34 -135H92L108 -60H-38Z", v(*BOARD), "#0b3b2e", 2)
    out += E(44, -108, 25, 17, "#1e293b", "#94a3b8", 2.5) + "".join(L(f"M44 -108l{18 * math.cos(i * 1.047):.0f} {11 * math.sin(i * 1.047):.0f}", "#aab6c9", 4) for i in range(6)) + C(44, -108, 5, "#e8edf4")
    for x in (-18, -2):
        out += L(f"M{x} -128L{x - 4} -76", "#0f172a", 8) + C(x, -129, 3.5, "#f4f7fb") + C(x - 4, -75, 3.5, "#f4f7fb")
    out += L("M-18 -126L-22 -78", "#3ecf8a", 4) + L("M16 -76H74", "#e8edf4", 5) + L("M16 -66H84", "#0f172a", 5)
    out += SH(R(-96, -130, 42, 30, v("#d5dde9", "#8c99ad"), 3, "#475569", 1.5)) + R(-91, -126, 32, 22, v("#eef2f8", "#9aa7bb"), 2) + C(-75, -115, 7, "#dfe6f0", "#7c8aa2", 1.2)
    out += R(-101, -94, 44, 28, "#2a364b", 3, "#d5dde9", 2)
    out += L("M36 -52C0 -50 -40 -56 -66 -66", "#1b2334", 4) + L("M42 -56C30 -68 20 -62 6 -70", "#e0a21c", 4)
    out += SH(R(36, -66, 76, 24, v("#eef2f8", "#9aa7bb"), 4, "#475569", 2)) + E(60, -54, 14, 8, "#39435a", "#aab6c9", 1.5) + E(60, -54, 7, 4, "none", "#aab6c9", 1.5)
    return out


def section():
    s = Sheet("A shed workbench with an open desktop PC lying on its side, a memory stick and a flat SSD on a cloth, a small screwdriver, a pot of screws and a plant", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(28, 28, 120, 96))
    s.add(SH(R(330, 92, 128, 10, v("#c08a55", "#8a5a30"), 3)), L("M344 102v14l15 -14M444 102v14l-15 -14", "#8a5a30", 5))
    s.add(pot_plant(394, 92, 1.05))
    s.add(R(0, 318, 480, 22, v("#c99a6b", "#a5774c")))
    # bench top seen a little from above
    s.add(R(30, 262, 16, 66, h("#b47c46", "#80522a")), R(434, 262, 16, 66, h("#b47c46", "#80522a")))
    s.add(SH(P("M34 160H446L472 266H8Z", v("#d89c60", "#e6b478"))), R(8, 266, 464, 16, v("#b47c46", "#80522a"), 4))
    s.add(G(160, 252, 1, lying_pc()))
    s.add(SH(P("M314 172H450L466 240H300Z", v("#5fd6cb", "#14948a"))), P("M321 178H444L456 234H310Z", "none", "#d6fbf7", 1.8, ' stroke-dasharray="6 5"'))
    s.add(stick(322, 182, 92, 27, .57, 8))
    s.add(f'<g transform="translate(378 224) rotate(90)">{ssd25(-18, -28, 36, 52, False)}</g>')
    s.add(G(350, 252, .66, screwdriver(), -6))
    # pot of screws
    s.add(E(435, 260, 26, 6, "#1e2f55", e=' opacity=".2"'), SH(P("M413 238H457L452 258Q451 262 446 262H424Q419 262 418 258Z", v("#dfe6f0", "#8c99ad"), "#56647c", 1.5)), E(435, 238, 22, 8, "#56647c", "#e8edf4", 2.5))
    s.add("".join(C(x, y, 3.4, "#eef2f8", "#334155", 1) + L(f"M{x - 2} {y}h4", "#334155", 1) for x, y in ((424, 238), (433, 235), (442, 239), (431, 241), (447, 236))))
    return s


LESSON = {"slow-part-first.svg": slow_part_first, "memory-shapes.svg": memory_shapes, "memory-notches.svg": memory_notches, "sata-and-m2-drives.svg": sata_and_m2,
          "power-off-order.svg": power_off_order, "power-supply-never.svg": power_supply_never, "memory-click.svg": memory_click, "m2-screw.svg": m2_screw}
