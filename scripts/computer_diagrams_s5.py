"""Pictures of Section 5 of Computer Basics (files and folders): the lesson pictures and the section picture.
Drawn by make_computer_diagrams.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *

AMBER_F = ("#ffdc82", "#f2ac2c")
BACK_F = ("#f5b942", "#cf8410")


def sheet_art(x, y, w, hh, label=None, rows_=True):
    """A sheet of paper with a folded corner; x is the middle, y the top. label: two colours of a coloured strip."""
    a, b, c = x - w / 2, x + w / 2, w * .22
    out = SH(P(f"M{a + 6} {y}H{b - c}L{b} {y + c}V{y + hh - 6}Q{b} {y + hh} {b - 6} {y + hh}H{a + 6}Q{a} {y + hh} {a} {y + hh - 6}V{y + 6}Q{a} {y} {a + 6} {y}Z", v("#ffffff", "#e9eef6"), "#94a3b8", 2))
    out += P(f"M{b - c} {y}V{y + c - 4}Q{b - c} {y + c} {b - c + 4} {y + c}H{b}Z", v("#dbe3ef", "#b3c0d4"), "#94a3b8", 2)
    top = y + hh * .16
    if label:
        out += R(a + w * .12, top, w * .5, hh * .11, v(*label), 4)
        top += hh * .2
    if rows_:
        out += "".join(L(f"M{a + w * .14} {top + i * hh * .11}h{w * f:.0f}", "#a9b6ca", max(3, w * .035)) for i, f in enumerate((.66, .56, .7, .46)))
    return out


def folder_back(x, y, w, hh):
    """Back of an open folder; x is the middle, y the bottom."""
    a, top = x - w / 2, y - hh
    return E(x, y + 3, w * .56, hh * .07, "#1e2f55", e=' opacity=".16"') + SH(P(f"M{a} {top + 14}Q{a} {top} {a + 14} {top}H{a + w * .34}L{a + w * .42} {top + hh * .11}H{a + w - 14}Q{a + w} {top + hh * .11} {a + w} {top + hh * .11 + 14}V{y - 10}Q{a + w} {y} {a + w - 10} {y}H{a + 10}Q{a} {y} {a} {y - 10}Z", v(*BACK_F)))


def folder_front(x, y, w, hh):
    """Front flap of the same folder, a little wider at the top."""
    a, b = x - w / 2, x + w / 2
    return SH(P(f"M{a - 8} {y - hh}H{b + 8}Q{b + 16} {y - hh} {b + 14} {y - hh + 10}L{b - 1} {y - 9}Q{b - 3} {y} {b - 12} {y}H{a + 12}Q{a + 3} {y} {a + 1} {y - 9}L{a - 14} {y - hh + 10}Q{a - 16} {y - hh} {a - 8} {y - hh}Z", v(*AMBER_F))) + L(f"M{a - 2} {y - hh + 6}H{b + 2}", "#fff0bf", 4)


def luggage_label(x, y, w, t, hole="left"):
    """A buff luggage label with a pointed end and a hole; x, y is its middle."""
    a, b = x - w / 2, x + w / 2
    if hole == "left":
        shape, hx, tx = f"M{a} {y - 8}L{a + 22} {y - 26}H{b}V{y + 26}H{a + 22}L{a} {y + 8}Z", a + 20, x + 14
    else:
        shape, hx, tx = f"M{b} {y - 8}L{b - 22} {y - 26}H{a}V{y + 26}H{b - 22}L{b} {y + 8}Z", b - 20, x - 14
    return SH(P(shape, v("#fff1c9", "#f3d28a"), "#a9782c", 2.5)) + C(hx, y, 6, "#ffffff", "#a9782c", 3) + T(tx, y + 9, t, 25)


def file_name_and_place():
    s = Sheet("A sheet of notes with a name label, standing in a folder with a place label", "blue")
    s.add(folder_back(320, 440, 270, 220))
    s.add(sheet_art(320, 64, 190, 320))
    s.add(folder_front(320, 440, 270, 140))
    # name label hanging from the sheet
    s.add(L("M392 130C432 128 434 170 462 176", "#8a5a30", 3), C(392, 130, 5, "#ffffff", "#8a5a30", 2.5))
    s.add(luggage_label(538, 176, 172, "Seed notes"))
    s.add(tag(548, 82, "Its name", 24, 150, "blue", True, 46), L("M548 106V148", "#2360d8", 3.5))
    # place label beside the folder
    s.add(L("M183 334C170 336 180 372 165 380", "#8a5a30", 3))
    s.add(luggage_label(88, 380, 164, "", "right"), T(77, 389, "Documents", 22))
    s.add(tag(90, 282, "Its place", 24, 136, "amber", True, 46), L("M90 306V352", "#b45309", 3.5))
    return s


def save_or_save_as():
    s = Sheet("Save updates the same file. Save as keeps the old file and makes a new one", "grey", (640, 420))
    s.add(panel(10, 12, 252, 396, "blue", 22), panel(274, 12, 356, 396, "green", 22))
    s.add(pill(136, 52, "Save", "blue", 26, 160, 48), pill(452, 52, "Save as", "green", 26, 180, 48))
    s.add(sheet_art(108, 116, 136, 180, ("#5b9bf0", "#1f55b5"), False))
    s.add("".join(L(f"M60 {186 + i * 22}h{n}", "#a9b6ca", 5) for i, n in enumerate((92, 78, 96))))
    s.add(L("M62 262q8 -10 16 0t16 0", "#1f55b5", 4), G(122, 256, .9, pencil()))
    # circle arrow out of the sheet and back into it
    s.add(L("M183 164C262 140 262 282 195 254", "#2360d8", 9), head_at(182, 248, 204, "blue", 1.15))
    s.add(tag(136, 358, "Same file", 24, 170, "blue", True, 46))
    s.add(sheet_art(366, 116, 128, 180, ("#5b9bf0", "#1f55b5")))
    s.add(sheet_art(536, 116, 128, 180, ("#ffb43c", "#d97706")))
    s.add(G(590, 108, 1.5, spark(0, 0, 1, "#f5a90b")))
    s.add(tag(366, 358, "Old file stays", 22, 172, "green", True, 46), tag(540, 358, "New file", 22, 130, "amber", True, 46))
    return s


def folders_inside_folders():
    s = Sheet("The Documents folder holding a Garden folder and a Letters folder, each with files inside", "amber")
    line = lambda dd: L(dd, "#8a6a3c", 4.5)
    s.add(line("M320 150V180M170 208V180H480V208"), line("M170 326V350M88 376V350H252V376"), line("M480 326V376"))
    s.add(G(320, 64, 1.7, folder()), tag(320, 134, "Documents", 24, 170, None, True, 40))
    for x, name in ((170, "Garden"), (480, "Letters")):
        s.add(G(x, 252, 1.5, folder()), tag(x, 312, name, 23, 130, None, True, 38))
    for x, name in ((88, "Plant list"), (252, "Open day"), (480, "Thank you")):
        s.add(sheet_art(x, 376, 56, 62), tag(x, 456, name, 22, 140, None, True, 36))
    return s


def move_or_copy():
    s = Sheet("Moving leaves one file in the new folder. Copying leaves a file in both folders", "grey", (640, 540))
    for y0, tone, head, cap in ((10, "blue", "Move", "One file"), (276, "green", "Copy", "Two files")):
        s.add(panel(10, y0, 620, 254, tone, 22), pill(88, y0 + 38, head, tone, 26, 120, 48))
        for x, left in ((205, True), (435, False)):
            s.add(folder_back(x, y0 + 206, 144, 112))
            if left and head == "Move":
                s.add(P(f"M{x - 40} {y0 + 70}H{x + 22}L{x + 40} {y0 + 88}V{y0 + 182}H{x - 40}Z", "#ffffff", None, e=' fill-opacity=".45"'))
                s.add(L(f"M{x - 40} {y0 + 70}H{x + 22}L{x + 40} {y0 + 88}V{y0 + 182}H{x - 40}Z", "#475569", 3, ' stroke-dasharray="8 7"'))
            else:
                s.add(sheet_art(x, y0 + 70, 80, 112, ("#5b9bf0", "#1f55b5")))
            s.add(folder_front(x, y0 + 206, 144, 66))
        col = TONES[tone][2]
        s.add(L(f"M236 {y0 + 58}Q320 {y0 + 8} 397 {y0 + 54}", col, 9), head_at(410, y0 + 62, 31, tone, 1.1))
        s.add(tag(320, y0 + 231, cap, 24, 150, tone, True, 38))
    return s


def torn(x, y):
    """A torn-up sheet: two halves pulled apart and some scraps."""
    paper_ = v("#ffffff", "#e3e9f3")
    left = SH(P("M-52 -62H6L-8 -40L8 -20L-10 2L6 24L-8 44L2 62H-52Z", paper_, "#94a3b8", 2)) + "".join(L(f"M-42 {-38 + i * 20}h{n}", "#a9b6ca", 4.5) for i, n in enumerate((24, 30, 22, 28)))
    right = SH(P("M10 -62H34L54 -42V62H4L-6 44L8 24L-8 2L10 -20L-6 -40Z", paper_, "#94a3b8", 2)) + P("M34 -62V-42H54Z", "#c3cede") + "".join(L(f"M18 {-24 + i * 20}h{n}", "#a9b6ca", 4.5) for i, n in enumerate((26, 22, 28)))
    scraps = "".join(G(dx, dy, 1, P("M-9 -6L8 -9L4 8Z", "#ffffff", "#94a3b8", 2), a) for dx, dy, a in ((-44, 84, 10), (-6, 92, 70), (34, 82, 150), (54, 96, 35)))
    return G(x, y, 1, G(-9, 2, 1, left, -9) + G(9, -2, 1, right, 8) + scraps)


def bin_and_back():
    s = Sheet("Delete sends a file to the bin, Restore brings it back, and emptying the bin removes it", "grey", (640, 440))
    s.add(panel(10, 12, 430, 416, "blue", 22), panel(454, 12, 176, 416, "red", 22))
    s.add(folder_back(104, 282, 128, 108), sheet_art(104, 152, 74, 106, ("#5b9bf0", "#1f55b5")), folder_front(104, 282, 128, 64))
    s.add(floor(338, 284, 62), G(338, 234, 1.95, bin_()))
    s.add(L("M118 138C156 62 282 60 325 136", "#c92a2a", 10), head_at(332, 150, 62, "red", 1.25))
    s.add(pill(224, 46, "Delete", "red", 26, 140, 46))
    s.add(L("M326 304C290 372 160 374 119 309", "#15803d", 10), head_at(110, 294, 240, "green", 1.25))
    s.add(pill(220, 394, "Restore", "green", 26, 150, 46))
    s.add(torn(542, 190))
    s.add(T(542, 352, "Emptied:", 25, True, TONES["red"][3]), T(542, 384, "gone", 25, True, TONES["red"][3]))
    return s


def sunflower(r=30):
    petals = "".join(G(0, 0, 1, E(0, -r * .7, r * .19, r * .36, v("#ffe05a", "#f5a90b")), i * 30) for i in range(12))
    return petals + C(0, 0, r * .42, rad("#a8692f", "#7a4a22", "#4d2b14")) + "".join(C(r * .2 * math.cos(i * 1.26), r * .2 * math.sin(i * 1.26), r * .055, "#d9a05a") for i in range(5))


def sunflower_photo(w, hh):
    """A sunflower photo with no frame, centred."""
    return (R(-w / 2, -hh / 2, w, hh, v("#9ed8ff", "#e3f4ff"), 3) + R(-w / 2, hh * .22, w, hh * .28, v("#7fd389", "#2f9348"))
            + L(f"M0 0Q{w * .03} {hh * .25} 0 {hh * .46}", "#2f7d3c", max(3, w * .06)) + E(w * .16, hh * .22, w * .15, hh * .055, "#4ea84f", e=f' transform="rotate(-28 {w * .16} {hh * .22})"')
            + G(0, -hh * .12, 1, sunflower(min(w, hh) * .34)))


def phone_to_pc():
    s = Sheet("Photos going from a phone to a laptop either through the cloud or along a cable", "blue")
    cloud = "M262 134Q222 134 224 104Q226 80 254 78Q256 44 296 42Q322 20 352 44Q392 40 394 76Q424 82 420 108Q418 134 384 134Z"
    s.add(L("M170 138C170 98 190 90 207 90", "#2360d8", 9), head_at(224, 90, 0, "blue", 1.2))
    s.add(L("M420 98C468 98 492 122 494 154", "#2360d8", 9), head_at(495, 172, 88, "blue", 1.2))
    s.add(SH(P(cloud, v("#ffffff", "#d3e6ff"), "#2360d8", 4)), T(322, 106, "Cloud", 27, True, TONES["blue"][3]))
    # cable under the two devices
    lead = "M170 366C170 436 240 418 290 412C350 404 330 330 376 326"
    s.add(L(lead, "#2a364b", 9), L(lead, "#8391a8", 2.5))
    s.add(SH(R(158, 355, 24, 28, v("#56647c", "#232c3d"), 6)), R(162, 350, 16, 8, "#c3ccda", 2))
    s.add(pill(286, 448, "Cable", "teal", 26, 130, 44))
    s.add(laptop_open(496, 344, 232))
    base = 344 - 232 * .15
    s.add(R(403, base - 20, 186, 16, "#1e2f55", 2), "".join(C(486 + dx, base - 15 + dy, 2.6, "#7cc3ff") for dx in (0, 7) for dy in (0, 7)), "".join(R(504 + i * 14, base - 16, 9, 9, c, 2) for i, c in enumerate(("#ffc23c", "#3ecf63", "#ffffff"))))
    s.add(SH(R(370, 317, 18, 18, v("#56647c", "#232c3d"), 4)), R(386, 320, 10, 12, "#c3ccda", 2))
    s.add(SH(R(112, 148, 116, 208, v(*DARK), 18)), R(119, 162, 102, 180, "#ffffff", 8), G(170, 252, 1, sunflower_photo(94, 164)), R(154, 151, 32, 6, "#0d121d", 3))
    # open padlock beside the phone
    s.add(G(52, 236, 1, SH(L("M-15 -10V-30A15 15 0 0 1 15 -30V-28", "#7a879c", 8) + R(-27, -12, 54, 44, v("#ffd76a", "#e09112"), 8, "#9a5a06", 2.5)) + C(0, 6, 6, "#5b3504") + R(-2.5, 7, 5, 13, "#5b3504", 2)))
    s.add(T(55, 304, "Unlock it", 22))
    return s


def section():
    s = Sheet("An open drawer of coloured folders on a potting bench, with a sunflower photo, a seed packet, notes being filed and a small waste bin", "amber", (W, H))
    s.add(planks(0, 0, 480, 340), window(330, 26, 120, 100), R(0, 312, 480, 28, v("#c99a6b", "#a5774c")))
    # shelf with pots
    s.add(SH(R(24, 70, 130, 10, v("#c08a55", "#8a5a30"), 3)), L("M36 80v14l14 -14M142 80v14l-14 -14", "#8a5a30", 5), pot_plant(64, 70, .7), pot_plant(116, 70, .55))
    # potting bench
    for x in (26, 350):
        s.add(R(x, 250, 18, 68, h("#b47c46", "#80522a"), 2))
    s.add(R(30, 288, 334, 10, v("#c08a55", "#8a5a30"), 3), SH(R(14, 236, 372, 18, v("#e0ac72", "#a8713d"), 4)))
    # open drawer: inside, folders, then its front
    s.add(SH(P("M122 150H304L322 196H104Z", v("#8a5a30", "#6b4322"))), P("M122 150H304V162H122Z", "#5a3718"))
    folder_ = lambda x, y, c1, c2, tx: SH(P(f"M{x} {y + 70}V{y}Q{x} {y - 6} {x + 6} {y - 6}H{x + tx}Q{x + tx + 4} {y - 18} {x + tx + 10} {y - 18}H{x + tx + 40}Q{x + tx + 46} {y - 18} {x + tx + 50} {y - 6}H{x + 160}Q{x + 166} {y - 6} {x + 166} {y}V{y + 70}Z", v(c1, c2)))
    inside = (folder_(130, 132, "#7fb6ff", "#2360d8", 14) + folder_(128, 147, "#7fdc9a", "#15803d", 62) + G(214, 130, 1, sheet_art(0, -52, 82, 110), -7) + folder_(126, 164, "#ffd76a", "#d97706", 104) + folder_(124, 180, "#f59a9a", "#c92a2a", 30))
    s.add(clip("", R(90, 60, 250, 146, "#fff"), inside))
    s.add(SH(R(100, 194, 226, 44, v("#d89c60", "#a86d38"), 5)), R(108, 200, 210, 32, "none", 4, "#8a5a30", 2.5), SH(R(188, 208, 50, 14, v(*METAL), 7)))
    # photo and seed packet
    s.add(G(60, 201, 1, SH(R(-31, -38, 62, 74, "#ffffff", 3)) + G(0, -4, 1, sunflower_photo(52, 56)), -7))
    s.add(G(354, 202, 1, SH(R(-24, -34, 48, 68, v("#fffdf5", "#f3ead2"), 3)) + R(-24, -34, 48, 14, "#2f9348", 3) + G(0, 6, .55, sunflower(30)), 6))
    s.add(floor(428, 314, 40), G(428, 278, .95, bin_()))
    return s


LESSON = {"file-name-and-place.svg": file_name_and_place, "save-or-save-as.svg": save_or_save_as, "folders-inside-folders.svg": folders_inside_folders,
          "move-or-copy.svg": move_or_copy, "bin-and-back.svg": bin_and_back, "phone-to-pc.svg": phone_to_pc}
