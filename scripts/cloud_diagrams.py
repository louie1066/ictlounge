"""Draws the Cloud Computing lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/cloud_diagrams.py"""
from unit_4_drawings import *
save = saver("cloudcomputing")

def services():
    b = B(0, 0, 800, 600, "#f0f9ff") + "".join(ar(x, 480, x + (400 - x)*.12, 416, WIFI, 8, 20) for x in (110, 300, 500, 690)) + G(400, 220, 1, cloud(690, (), "#e0f2fe")) + name(400, 146, "The cloud", size=44)
    for t, a, x, y in (("Documents", page(), 200, 222), ("Photos", R(-46, -36, 92, 72, "#7dd3fc", 5, INK, 3) + P("M-44 34 L-14 -8 L8 18 L20 4 L44 34 Z", "#22c55e", INK, 2) + C(24, -16, 9, "#facc15"), 335, 222), ("Programs", R(-40, -40, 80, 80, "#a855f7", 16, INK, 3) + P("M-14 -20 L20 0 L-14 20 Z", "#ffffff", "none", 0), 475, 222), ("Storage", hdd(), 605, 222)): b += G(x, y, .95, a) + name(x, y + 88, t, size=28)
    save("what-is-the-cloud", 800, 600, b + G(110, 530, .85, phone()) + G(300, 530, 1, laptop()) + G(500, 530, 1, client()) + G(690, 530, 1, tablet()))
def exabyte():   # one video call that starts in the Stone Age and is still going today
    hair, fur, stone = "#4a2c17", "#e08a1e", "#a8a29e"
    face = lambda beard: C(-17, -8, 6, INK, "none", 0) + C(17, -8, 6, INK, "none", 0) + C(-15, -10, 2, "#ffffff", "none", 0) + C(19, -10, 2, "#ffffff", "none", 0) + P("M0 -4 Q9 8 0 10", s="#a8683f", sw=4) + beard
    bubble = lambda x, y, w, tail, t: P(tail, "#ffffff", INK, 4) + R(x, y, w, 58, "#ffffff", 22, INK, 4) + P(tail.replace("Z", ""), "#ffffff", "#ffffff", 1) + mid(x + w/2, y + 41, t, 36, INK, True)
    # cave man, with 0,0 in the middle of his face; the raised arm holds a stone phone
    man = P("M-52 74 C-86 84 -92 130 -92 200 H92 C92 130 86 84 52 74 Z", SKIN, INK, 5) + P("M-60 76 L-24 66 L62 118 C82 130 88 160 88 200 H-90 C-90 150 -84 100 -60 76 Z", fur, INK, 5)
    man += "".join(E(x, y, 11, 8, "#7c3f0c", "none", 0) for x, y in ((-54, 112), (-18, 128), (-60, 160), (22, 146), (-22, 178), (56, 176)))
    man += P("M-60 20 C-84 -34 -62 -84 -26 -76 C-10 -98 24 -92 32 -76 C66 -82 82 -32 60 20 Z", hair, INK, 5) + E(0, 2, 47, 52, SKIN, INK, 4)
    man += P("M-48 -14 C-44 -52 -26 -40 -16 -50 C-4 -36 12 -52 22 -42 C36 -46 46 -34 48 -14 C56 -60 24 -78 0 -74 C-28 -78 -56 -56 -48 -14 Z", hair) + P("M-28 -24 L-8 -21 M28 -24 L8 -21", s=hair, sw=8)
    man += face(P("M-48 6 C-56 60 -30 84 -14 78 L0 94 L14 78 C30 84 56 60 48 6 C38 24 22 18 0 20 C-22 18 -38 24 -48 6 Z", hair, INK, 4) + P("M-17 34 Q0 58 17 34 Z", "#ffffff", INK, 3))
    arm = P("M70 182 L122 176 L142 104", s=INK, sw=38) + P("M70 182 L122 176 L142 104", s=SKIN, sw=28)
    fingers = "".join(P(f"M112 {y} H132", s=INK, sw=17) + P(f"M112 {y} H132", s=SKIN, sw=10) for y in (72, 88, 104))
    # today: a woman at a laptop
    girl = P("M-62 -8 C-66 -96 66 -96 62 -8 C62 40 74 70 60 92 H-60 C-74 70 -62 40 -62 -8 Z", "#1f2937", INK, 5) + P("M-14 40 H14 V84 H-14 Z", SKIN, INK, 4) + P("M-86 200 C-86 110 -62 84 -20 78 Q0 96 20 78 C62 84 86 110 86 200 Z", "#0f766e", INK, 5)
    girl += E(0, 2, 45, 50, SKIN, INK, 4) + P("M-46 0 C-44 -40 -10 -34 14 -52 C22 -36 44 -32 46 0 C54 -62 20 -72 0 -70 C-24 -72 -54 -58 -46 0 Z", "#1f2937") + P("M-26 -24 Q-17 -29 -9 -24 M26 -24 Q17 -29 9 -24", s="#1f2937", sw=5) + face(P("M-17 22 Q0 44 17 22 Z", "#ffffff", INK, 3))
    phone_ = P("M-36 -58 L30 -62 L38 52 L28 62 L-32 58 L-40 -20 Z", stone, INK, 5) + R(-25, -44, 50, 84, "#7dd3fc", 4, INK, 3) + G(0, -9, .24, girl) + P("M-34 50 L-20 56 M28 -54 L32 -40", s="#78716c", sw=4)
    laptop_ = P("M-70 -92 H70 L78 6 H-78 Z", "#cbd5e1", INK, 5) + C(0, -42, 11, "#64748b", "none", 0) + R(-98, 4, 196, 16, "#94a3b8", 6, INK, 4)
    left = B(20, 90, 372, 336, "#8b6f5a") + P("M52 426 C40 250 76 118 206 112 C330 114 372 240 362 426 Z", "#fde68a", "none", 0) + C(318, 214, 24, "#fb923c", "none", 0) + P("M56 378 L112 316 L160 360 L236 300 L300 356 L360 330 V426 H54 Z", "#d9a066", "none", 0)
    right = B(408, 90, 372, 336, "#dbeafe") + R(650, 176, 104, 116, "#7dd3fc", 4, "#ffffff", 8) + P("M702 180 V288 M654 234 H750", s="#ffffff", sw=6) + B(408, 398, 372, 28, "#b45309")
    b = B(0, 0, 800, 600, "#fef9ec") + name(400, 66, "1 exabyte is huge", size=54) + left + G(160, 246, .92, man + arm + G(150, 52, 1, phone_) + fingers) + right + G(528, 246, .92, girl) + G(658, 392, .86, laptop_)
    b += B(0, 426, 800, 174, "#fef9ec") + R(20, 90, 372, 336, "none", 14, INK, 5) + R(408, 90, 372, 336, "none", 14, INK, 5)
    b += bubble(222, 104, 152, "M244 156 L222 196 L284 156 Z", "Hello!") + bubble(552, 104, 214, "M590 156 L578 196 L630 156 Z", "Still here!")
    b += P("M60 456 H716", s=BAD, sw=12) + P("M708 434 L748 456 L708 478 Z", BAD, BAD, 4) + C(60, 456, 13, "#ffffff", BAD, 7)
    b += mid(206, 514, "100,000 years ago", 36, INK, True) + mid(700, 514, "Today", 36, INK, True) + mid(400, 574, "1 exabyte holds a video call this long", 38, INK)
    save("one-exabyte-video-call-2", 800, 600, b)
def sync():
    b = R(30, 380, 740, 200, "#e0f2fe", 20, "#0369a1", 5) + G(290, 470, 1, cloud(190)) + G(510, 470, 1, cloud(190)) + G(290, 478, .6, page()) + G(510, 478, .6, page()) + name(400, 566, "Cloud storage", size=38)
    for x, t, a in ((140, "Office", client()), (400, "Moving", phone()), (660, "Home", laptop())): b += R(x - 112, 20, 224, 220, "#ffffff", 16, INK, 4) + G(x, 104, 1, a) + name(x, 226, t, size=38) + ar(x - 18, 252, x - 18, 366, OK, 9, 22) + ar(x + 18, 368, x + 18, 254, OK, 9, 22)
    save("files-kept-the-same", 800, 600, b + lab(270, 322, "Sync", size=38) + lab(530, 322, "Sync", size=38))
def private():
    b = name(400, 58, "Private cloud", size=54) + G(400, 190, 1, cloud(330, (), "#dbeafe")) + G(400, 206, 1.05, server()) + P("M230 210 C130 230 120 280 120 330 M570 210 C670 230 680 280 680 330", s=INK, sw=8)
    b += G(120, 420, 1.25, building()) + G(680, 410, 1.4, shield()) + G(400, 440, 1.5, lock()) + name(120, 556, "One company", size=36) + name(400, 556, "Members only", size=36) + name(680, 556, "Security", size=36)
    save("private-cloud", 800, 600, b)
def apps():
    items = [("Video streaming", play()), ("Music", C(0, 0, 44, "#16a34a", INK, 4) + P("M-10 20 V-22 L20 -28 V12", s="#ffffff", sw=7) + C(-18, 20, 9, "#ffffff", "none", 0) + C(12, 12, 9, "#ffffff", "none", 0)), ("Documents", page()), ("Spreadsheets", sheet()), ("Slideshows", slide()), ("Email", mail())]
    b = "".join(R(20 + (i % 2)*390, 16 + (i//2)*194, 370, 180, ("#fee2e2", "#dcfce7", "#dbeafe", "#ccfbf1", "#ffedd5", "#fef9c3")[i], 16, "#64748b", 3) + G(205 + (i % 2)*390, 82 + (i//2)*194, 1.05, a) + name(205 + (i % 2)*390, 176 + (i//2)*194, t, size=38) for i, (t, a) in enumerate(items))
    save("cloud-services", 800, 600, b)
def storage():
    b = B(0, 0, 800, 600, "#f0f9ff") + G(400, 200, 1, cloud(560, (), "#dbeafe")) + name(400, 150, "My online files", size=42) + "".join(G(x, 236, 1.35, folder(0, 0)) + name(x, 306, t, size=32) for x, t in ((250, "School"), (400, "Photos"), (550, "Music")))
    b += name(400, 442, "5 GB of 15 GB used", size=44) + bar(100, 470, 600, 56, 1/3, WIFI)
    save("online-storage", 800, 600, b)
if __name__ == "__main__":
    for f in (services, exabyte, sync, private, apps, storage): f()
