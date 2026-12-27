"""Draws the Electronic Conferencing lesson's own pictures (our own artwork, no brand names or logos).
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/conferencing_diagrams.py"""
from unit_4_drawings import *
from analogue_digital_diagrams import mic
save = saver("conferencing")
N = [0]
def tile(x, y, w, h, col, bg, cans=False):   # one person on a video call
    N[0] += 1; k = f"t{N[0]}"; s = h/190
    return f'<clipPath id="{k}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{k})">' + B(x, y, w, h, bg) + G(x + w/2, y + h*.42, s, person(col, cans)) + "</g>" + R(x, y, w, h, "none", 0, INK, 4)
def in_circle(r, col):   # one person inside a circle; the clip keeps the shoulders inside the edge
    N[0] += 1; k = f"t{N[0]}"
    return C(0, 0, r, "#ffffff", "none", 0) + f'<clipPath id="{k}"><circle r="{r}"/></clipPath><g clip-path="url(#{k})">' + G(0, -r*.1, r/88, person(col)) + "</g>" + C(0, 0, r, "none", INK, 6)
on_client = lambda col, bg="#bfdbfe": client(tile(-47, -47, 94, 58, col, bg))   # person fills the screen of a computer
on_laptop = lambda col, bg="#bfdbfe": laptop(tile(-52, -52, 104, 68, col, bg))   # person fills the screen of a laptop
def globe_links():
    arcs = "".join(P(d, s="#fde047", sw=8) for d in ("M150 300 C100 20 420 -10 540 150", "M150 300 C220 90 420 90 540 150", "M150 300 C240 420 460 440 610 330", "M150 300 C60 560 420 640 470 470", "M540 150 C720 120 740 300 610 330", "M610 330 C720 480 600 570 470 470"))
    save("meeting-across-the-world-2", 800, 600, B(0, 0, 800, 600, "#0f2a4a") + G(390, 305, 1, globe(235, 10, 20, "#2563eb")) + arcs + "".join(G(x, y, .95, in_circle(58, c)) for x, y, c in ((150, 300, "#dc2626"), (540, 150, "#7c3aed"), (610, 330, "#0f766e"), (470, 470, "#ea580c"))))
def on_phone():
    s = tile(244, 54, 312, 236, "#dc2626", "#fef3c7") + tile(244, 290, 156, 150, "#1d4ed8", "#dcfce7") + tile(400, 290, 156, 150, "#7c3aed", "#fce7f3") + "".join(C(286 + i*76, 490, 30, c, INK, 3) for i, c in enumerate(("#475569", "#475569", "#475569", "#dc2626"))) + G(286, 494, .28, mic()) + R(346, 480, 22, 20, "#ffffff", 3) + P("M370 490 L380 482 V498 Z", "#ffffff", "none", 0) + G(438, 486, .34, people("#ffffff")) + turn(135, P("M500 482 q14 -14 28 0", s="#ffffff", sw=9), 514, 488)
    save("video-call-on-a-phone", 800, 600, B(0, 0, 800, 600, "#e7d3b8") + big_phone(230, 20, 340, 562, s))
def kit():
    box = G(560, 320, 1.7, client(tile(-47, -47, 47, 58, "#dc2626", "#fde68a") + tile(0, -47, 47, 58, "#0f766e", "#bbf7d0")))
    items = [("Webcam", webcam(), 150, 110, "sends your picture"), ("Microphone", G(0, 0, .8, mic()), 150, 400, "sends your voice"), ("Speakers", speakers(), 970, 400, "let you hear"), ("Router", router(True), 970, 130, "joins the internet"), ("Headset", headset(), 560, 540, "hear and speak")]
    b = "".join(ar(*((x + (100 if x < 500 else -100 if x > 600 else 0), y - (70 if x == 560 else 0)) if t not in ("Speakers",) else (690, 350)), *((430 if x < 500 else 690 if x > 600 else 560, 290 if y < 200 else 350 if x != 560 else 412) if t != "Speakers" else (x - 100, y)), WIFI, 8, 20) for t, a, x, y, d in items)
    b += "".join(G(x, y - (14 if x == 560 else 0), 1.15, a) + name(x, y + 92, t, size=36) + mid(x, y + 128, d, 29, INK) for t, a, x, y, d in items)
    save("video-conference-hardware-2", 1120, 690, b + box + name(560, 200, "Computer and screen", size=36))
def audio():
    b = G(400, 300, 1, globe(150, 20, 20)) + C(400, 300, 72, WIFI, INK, 6) + G(400, 300, .82, telephone("#ffffff"))
    for x, y, a in ((130, 110, phone()), (400, 70, laptop()), (670, 110, phone()), (120, 480, headset()), (400, 530, telephone("#dc2626")), (680, 480, tablet())): b += ar(400 + (x - 400)*.64, 300 + (y - 300)*.62, 400 + (x - 400)*.42, 300 + (y - 300)*.56, OK, 8, 18) if x != 400 else "" ; b += G(x, y, 1.05 if a else 1, a)
    save("audio-conference", 800, 600, b, "#eff6ff")
def app():
    s = "".join(R(248, 60 + i*88, 304, 78, "#f1f5f9", 10, "#94a3b8", 2) + C(294, 99 + i*88, 31, c, INK, 3) + mid(294, 111 + i*88, n[0], 34, "#ffffff", True) + T(342, 112 + i*88, n, 36, INK, True) + waves(478, 99 + i*88, 0, 3, .7, OK) for i, (n, c) in enumerate((("Sam", "#dc2626"), ("Mei", "#1d4ed8"), ("Ana", "#7c3aed"), ("Tom", "#0f766e"))))
    s += name(400, 448, "Video off", size=34) + C(326, 496, 34, "#475569", INK, 3) + G(326, 500, .32, mic()) + C(474, 496, 34, "#dc2626", INK, 3) + turn(135, P("M458 492 q16 -16 32 0", s="#ffffff", sw=10), 474, 494)
    save("audio-call-app", 800, 600, B(0, 0, 800, 600, "#dcfce7") + big_phone(230, 20, 340, 562, s) + G(110, 300, 1.2, headset()) + G(690, 300, 1.1, telephone("#16a34a")))
def web():
    b = B(0, 0, 800, 600, "#eff6ff") + G(190, 280, 2.1, on_laptop("#ea580c", "#fef3c7")) + name(190, 450, "Presenter", size=44)
    for i, y in enumerate((78, 204, 330, 456)): b += ar(346, 206 + i*34, 586, y - 14, WIFI, 9, 22) + G(676, y, 1.08, on_client("#ea580c"))
    save("web-conference-2", 800, 600, b + name(676, 568, "Viewers", size=44))
def watchers():
    b = B(0, 0, 800, 600, "#f0f9ff") + G(400, 290, 1, globe(170, 100, 25))
    for x, y, c in ((400, 66, "#dc2626"), (660, 150, "#7c3aed"), (690, 400, "#0f766e"), (400, 500, "#1d4ed8"), (110, 400, "#ea580c"), (140, 150, "#be185d")): b += G(x + 32, y - 8, .5, person(c, True)) + G(x - 44, y + 26, .72, on_laptop("#ea580c"))
    save("watching-around-the-world-2", 800, 600, b)
if __name__ == "__main__":
    for f in (globe_links, on_phone, kit, audio, app, web, watchers): N[0] = 0; f()
