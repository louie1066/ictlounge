"""Pictures of Section 6 of Computer Basics Advanced (Re-encode Video): the lesson pictures and the section picture.
Drawn by make_computer_diagrams3.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *

SCREEN = ("#2a364b", "#131a28")


def mono(x, y, t, size=28, fill="#e8f0fc", a="middle"):
    return T(x, y, t, size, True, fill, a, True)


def film(x, y, w=110, hh=80, tone="blue"):
    """A strip of film with a small garden picture, centred on x, y."""
    a, b = x - w / 2, y - hh / 2
    out = SH(R(a, b, w, hh, v(*DARK), 10))
    n = int(w // 18)
    for i in range(n):
        xx = a + 6 + i * (w - 12) / n
        out += R(xx, b + 5, 8, 7, "#e8f0fc", 2) + R(xx, b + hh - 12, 8, 7, "#e8f0fc", 2)
    top, ih = b + 17, hh - 34
    out += R(a + 8, top, w - 16, ih, v("#8fd0ff", "#e3f4ff"), 3) + C(x + w * .2, top + ih * .34, ih * .17, "#ffd93b")
    out += P(f"M{a + 8} {top + ih}V{top + ih * .7}Q{x - w * .15} {top + ih * .35} {x + w * .05} {top + ih * .75}Q{x + w * .28} {top + ih * .5} {a + w - 8} {top + ih * .68}V{top + ih}Z", v("#7fd389", "#2f9348"))
    return out


def speaker(x, y, s=1, col="#7c3aed"):
    return G(x, y, s, P("M-26 -12H-12L8 -30V30L-12 12H-26Z", col) + L("M18 -14Q28 0 18 14M28 -25Q46 0 28 25", col, 6))


def box_and_contents():
    s = Sheet("A parcel labelled MP4 holding a picture packed by H.264 and sound packed by AAC", "grey", (640, 480))
    s.add(SH(P("M40 130L90 66H550L600 130Z", v("#e9b97c", "#d39a55"), "#8a5a2b", 3)))
    s.add(SH(R(40, 130, 560, 320, v("#f4cf9a", "#d9a461"), 16, "#8a5a2b", 3)))
    s.add(T(320, 110, "Container: MP4", 34, True, "#4a2c10"))
    s.add(SH(R(68, 160, 244, 260, "#ffffff", 16, "#2360d8", 3)), SH(R(328, 160, 244, 260, "#ffffff", 16, "#7c3aed", 3)))
    s.add(T(190, 204, "Picture", 32, True, TONES["blue"][3]), film(190, 280, 190, 112))
    s.add(T(190, 368, "Codec:", 28, False, INK), T(190, 402, "H.264", 34, True, TONES["blue"][3]))
    s.add(T(450, 204, "Sound", 32, True, "#5b21b6"), speaker(442, 280, 1.7))
    s.add(T(450, 368, "Codec:", 28, False, INK), T(450, 402, "AAC", 34, True, "#5b21b6"))
    return s


def size_recipe():
    s = Sheet("A worked sum: 8 megabits a second times 60 seconds, divided by 8, gives 60 megabytes", "blue", (640, 480))
    for x, big, small, tone in ((20, "8", "Mb/s", "blue"), (240, "60", "seconds", "green"), (460, "8", "bits a byte", "amber")):
        s.add(panel(x, 50, 160, 160, tone, 20), T(x + 80, 134, big, 68, True, TONES[tone][3]), T(x + 80, 182, small, 26, True, INK))
    s.add(T(210, 150, "x", 46), T(430, 150, "÷", 54))
    s.add(arrow(320, 228, 320, 292, "grey", 12))
    s.add(panel(150, 306, 340, 150, "purple", 24), T(320, 388, "60 MB", 72, True, "#5b21b6"), T(320, 432, "file size", 30, True, INK))
    return s


def keep_the_original():
    s = Sheet("The original video makes two fresh copies; making a copy from a copy is crossed out", "grey", (640, 480))
    s.add(panel(20, 160, 210, 170, "amber", 20), film(125, 228, 160, 100), T(125, 310, "Original", 30, True, TONES["amber"][3]))
    for y, name in ((24, "Copy 1"), (210, "Copy 2")):
        s.add(panel(370, y, 250, 150, "green", 20), film(495, y + 60, 140, 90), T(495, y + 135, name, 30, True, TONES["green"][3]))
    s.add(arrow(240, 205, 360, 105, "green", 10), arrow(240, 270, 360, 285, "green", 10))
    s.add(panel(90, 385, 210, 80, "grey", 16), T(195, 435, "Copy 1", 30, True, INK))
    s.add(panel(400, 385, 220, 80, "grey", 16), T(510, 435, "Copy of it", 30, True, INK))
    s.add(arrow(308, 425, 392, 425, "red", 10))
    s.add(L("M332 403L372 447M372 403L332 447", "#d62f2f", 10))
    return s


def copy_or_encode():
    s = Sheet("Two routes from MOV to MP4: copy moves the contents unchanged, re-encode unpacks and packs them again", "grey", (640, 500))
    for y, tone, head in ((14, "green", "-c copy: move"), (258, "purple", "Re-encode: pack again")):
        s.add(panel(16, y, 608, 228, tone, 22), T(320, y + 46, head, 34, True, TONES[tone][3]))
    for y in (130, 374):
        s.add(film(100, y, 130, 92), film(540, y, 130, 92))
        s.add(T(100, y + 82, "MOV", 30), T(540, y + 82, "MP4", 30))
    s.add(arrow(182, 130, 458, 130, "green", 12), T(320, 104, "same contents", 28, True, INK), T(320, 178, "quick", 28, True, TONES["green"][3]))
    s.add(arrow(182, 374, 222, 374, "purple", 10), arrow(418, 374, 458, 374, "purple", 10))
    s.add(SH(R(232, 330, 176, 88, "#ffffff", 14, "#7c3aed", 3)), T(320, 366, "unpack,", 28), T(320, 400, "then pack", 28))
    s.add(T(320, 456, "slower", 28, True, "#5b21b6"))
    return s


def cut_the_clip():
    s = Sheet("A video timeline with the part from 10 seconds to 40 seconds kept as a new clip", "blue", (640, 480))
    px = lambda sec: 50 + sec * 9          # 0 to 60 seconds across
    s.add(T(320, 58, "open-day.mov", 32, True, INK))
    s.add(SH(R(50, 130, 540, 86, v("#9aa7bb", "#66738b"), 10)), R(px(10), 130, px(40) - px(10), 86, v("#5b9bf0", "#2360d8")))
    s.add("".join(L(f"M{px(t)} 138V208", "#ffffff", 2, ' opacity=".5"') for t in range(5, 60, 5)))
    for sec, word in ((10, "-ss 10s"), (40, "-to 40s")):
        s.add(L(f"M{px(sec)} 108V238", INK, 5), T(px(sec), 96, word, 30, True, INK))
    s.add(T(px(0), 252, "0s", 28), T(px(60), 252, "60s", 28))
    s.add(arrow(px(25), 232, px(25), 300, "blue", 12))
    s.add(panel(130, 310, 380, 150, "green", 22), film(230, 385, 150, 100), T(410, 374, "clip.mp4", 32, True, TONES["green"][3]), T(410, 418, "30 seconds", 30))
    return s


def loop_folder():
    s = Sheet("Three MOV files go through FFmpeg one at a time and arrive as MP4 files in a folder called small", "grey", (640, 500))
    ys = (124, 260, 396)
    for name, y in zip(("bees", "compost", "pond"), ys):
        s.add(film(104, y - 18, 130, 84), T(104, y + 56, name + ".mov", 24))
    s.add(SH(R(256, 196, 128, 108, v(*SCREEN), 16)), mono(320, 260, "ffmpeg", 28))
    for y, to in zip(ys, (220, 252, 286)):
        s.add(arrow(180, y - 18, 248, to, "blue", 9))
    s.add(arrow(392, 250, 426, 250, "green", 10))
    s.add(panel(434, 24, 190, 452, "amber", 22), T(529, 62, "small", 34, True, TONES["amber"][3]))
    for name, y in zip(("bees", "compost", "pond"), ys):
        s.add(film(529, y - 4, 120, 80), T(529, y + 68, name + ".mp4", 24))
    return s


def section():
    s = Sheet("A film clip going through a command window and coming out as a smaller clip, beside a plant and a watering can", "blue", (W, H))
    s.add(R(0, 282, 480, 58, v("#c99a6b", "#a5774c")))
    s.add(film(86, 150, 138, 108))
    s.add(arrow(164, 150, 190, 150, "blue", 9))
    s.add(SH(R(196, 88, 150, 124, v(*SCREEN), 14)), R(196, 88, 150, 28, "#51607a", 12))
    s.add("".join(C(214 + i * 18, 102, 5, c) for i, c in enumerate(("#ff6b61", "#ffc23c", "#3ecf63"))))
    s.add(mono(212, 148, ">_", 30, "#7cf29a", "start"), lines(212, 172, (110, 80), 18, "#8c99ad", 7))
    s.add(arrow(354, 150, 380, 150, "green", 9))
    s.add(film(426, 150, 82, 66))
    s.add(pot_plant(70, 300, 1.2), watering_can(370, 306, 1.1), spark(426, 90, 1.2), spark(290, 50, .9))
    return s


LESSON = {"box-and-contents.svg": box_and_contents, "size-recipe.svg": size_recipe, "keep-the-original.svg": keep_the_original,
          "copy-or-encode.svg": copy_or_encode, "cut-the-clip.svg": cut_the_clip, "loop-folder.svg": loop_folder}
