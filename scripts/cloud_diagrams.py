"""Draws the Cloud Computing lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/cloud_diagrams.py"""
from unit_4_drawings import *
save = saver("cloudcomputing")

def services():
    b = B(0, 0, 800, 600, "#f0f9ff") + "".join(ar(x, 480, x + (400 - x)*.12, 416, WIFI, 8, 20) for x in (110, 300, 500, 690)) + G(400, 220, 1, cloud(690, (), "#e0f2fe")) + name(400, 146, "The cloud", size=44)
    for t, a, x, y in (("Documents", page(), 200, 222), ("Photos", R(-46, -36, 92, 72, "#7dd3fc", 5, INK, 3) + P("M-44 34 L-14 -8 L8 18 L20 4 L44 34 Z", "#22c55e", INK, 2) + C(24, -16, 9, "#facc15"), 335, 222), ("Programs", R(-40, -40, 80, 80, "#a855f7", 16, INK, 3) + P("M-14 -20 L20 0 L-14 20 Z", "#ffffff", "none", 0), 475, 222), ("Storage", hdd(), 605, 222)): b += G(x, y, .95, a) + name(x, y + 88, t, size=28)
    save("what-is-the-cloud", 800, 600, b + G(110, 530, .85, phone()) + G(300, 530, 1, laptop()) + G(500, 530, 1, client()) + G(690, 530, 1, tablet()))
def exabyte():
    person_ = C(200, 210, 52, SKIN, INK, 5) + P("M150 200 C140 130 260 130 252 200 C230 176 170 176 150 200 Z", "#3f2a14", INK, 4) + P("M158 236 C170 300 236 300 246 236 C220 250 180 250 158 236 Z", "#3f2a14", INK, 4) + C(216, 208, 5, INK) + P("M150 280 L250 280 L270 440 H130 Z", "#d97706", INK, 5) + "".join(C(x, y, 9, "#78350f", "none", 0) for x, y in ((176, 320), (222, 340), (190, 380), (236, 400), (160, 420))) + P("M244 310 L330 330", s=INK, sw=30) + P("M244 310 L330 330", s=SKIN, sw=22) + P("M170 440 V530 M230 440 V530", s=INK, sw=34) + P("M170 440 V530 M230 440 V530", s=SKIN, sw=26)
    rock = P("M320 540 L336 360 H470 L488 540 Z", "#78716c", INK, 5) + P("M340 356 L350 226 L456 220 L468 356 Z", "#a8a29e", INK, 5) + P("M364 340 L372 246 L438 242 L446 340 Z", "#7dd3fc", INK, 3) + G(404, 292, .5, person("#dc2626"))
    b = B(0, 0, 800, 600, "#fef3c7") + B(0, 530, 800, 70, "#d6b98c") + person_ + rock + name(400, 70, "1 exabyte is huge", size=54)
    save("one-exabyte-video-call", 800, 600, b + para(645, 220, ["To fill it with one", "video call, you", "would have to talk", "for *more than*", "*100,000 years*"], 36, 52))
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
