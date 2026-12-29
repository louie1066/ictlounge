"""Draws the pictures for the Optical Storage Media lesson (our own artwork, no brand names or logos).
Uses the shared Unit 2 and Unit 3 drawings. Run: python3 scripts/optical_media_diagrams.py"""
import base64, random
from unit_3_drawings import *
save = saver("optical")
BITS = "0001000100000100100100001000000001010000"

def dots(x, y, w, h, track, pit, wide, col="#334155", seed=4, clip="p"):   # rows of data dots of different lengths, cut off at the edges of the square
    rnd, out = random.Random(seed), ""
    for r in range(int(h/track) + 2):
        cy, cx = y + track*(r + .4), x - rnd.random()*pit*3
        while cx < x + w:
            n = pit*rnd.choice((1, 1.6, 2.2, 3)); out += f'<rect x="{cx:.1f}" y="{cy - wide/2:.1f}" width="{n:.1f}" height="{wide}" rx="{wide/2}"/>'; cx += n + pit*rnd.choice((1, 1.5, 2.2))
    return f'<clipPath id="{clip}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{clip})" fill="{col}">{out}</g>'
def labelled_drive():       # a licensed photo (image library: optical-drive-4) with our labels on it
    photo = base64.b64encode((OUT.parents[1] / "image-library/optical-drive-4.jpg").read_bytes()).decode()
    save("drive-and-disc", 960, 720, f'<image width="960" height="720" href="data:image/jpeg;base64,{photo}"/>' + lead(790, 190, 650, 290) + tag(790, 120, 310, ["*Optical disc*", "(where the data", "is stored)"], 38) + lead(250, 610, 512, 484) + tag(210, 620, 380, ["*Disc drive* (reads", "and writes the data)"], 38))
def pits():
    st = 34; path, ps = pit_row(BITS, 20, 130, st, 70); edges = [20] + [v for p in ps for v in p] + [20 + st*len(BITS)]
    b = P(path + " V260 H20 Z", "#cbd5e1", "none", 0) + P(path, s=INK, sw=8) + "".join(mid(20 + (i + .5)*st, 306, d, 33, "#b91c1c" if d == "1" else INK, d == "1") for i, d in enumerate(BITS))
    b += "".join(mid((a + c)/2, 48, "Land", 34, INK, True) + ar((a + c)/2, 60, (a + c)/2, 118, "#15803d", 8, 22) for a, c in zip(edges[::2], edges[1::2]))
    b += "".join(R(p0, 330, p1 - p0, 22, "#1d4ed8", 0, INK, 2) + ar((p0 + p1)/2, 420, (p0 + p1)/2, 360, "#1d4ed8", 8, 22) + mid((p0 + p1)/2, 456, "Pit", 34, "#1d4ed8", True) for p0, p1 in ps)
    save("pits-and-lands", 1400, 480, b)
def rw(name, bits):          # the recording layer of an RW disc from above: dark data dots, or none
    st = 34; _, ps = pit_row(bits, 20, 0, st); b = mid(700, 50, "Data dots on the disc" if ps else "The data dots have been erased", 40, INK, True) + R(20, 86, 1360, 110, "#c7d2fe", 4, INK, 5)
    b += "".join(R(p0, 112, p1 - p0, 58, "#312e81", 29, "none", 0) for p0, p1 in ps) + "".join(mid(20 + (i + .5)*st, 252, d, 33, "#b91c1c" if d == "1" else INK, d == "1") for i, d in enumerate(bits))
    save(name, 1400, 280, b)
def surface():
    b = R(330, 150, 560, 400, "#cbd5e1", 4, INK, 5) + dots(333, 153, 554, 394, 36, 26, 17)
    b += lead(180, 190, 400, 246) + tag(196, 180, 350, ["*Different patterns*", "of dots store", "different data"], 34) + lead(1050, 320, 836, 320) + tag(1090, 330, 380, ["The data is stored", "as *pits* and *lands*.", "A low-power laser", "beam reads them"], 34)
    b += tag(610, 634, 900, ["Some discs let a disc burner *erase* the data and add", "new data. This is called *re-writing*"], 34)
    save("disc-surface-100", 1300, 710, b + tag(1010, 78, 520, ["*Up to 100GB capacity*", "(about 50 million pages of text)"], 34, "#bbf7d0"))
def cd_dvd():
    b = ""
    for x, name, tr, pit, wide, gap, small, tint, words in ((0, "CD", 48, 25, 15, "1.6 µm", "0.83 µm", "#fecaca", ("Bigger dots,", "further apart")), (630, "DVD", 22.2, 12, 9, "0.74 µm", "0.4 µm", "#fef3c7", ("Smaller dots,", "closer together"))):
        b += P(f"M{x + 196} 110 L{x + 270} 80 M{x + 170} 226 L{x + 270} 420", s="#64748b", sw=4) + G(x + 126, 150, 1.8, disc(name, "120 mm", tint)) + R(x + 270, 80, 330, 340, "#e2e8f0", 0, INK, 5) + dots(x + 273, 83, 324, 334, tr, pit, wide, "#334155", 7, "c" + name)
        b += mid(x + 435, 56, name, 46, INK, True) + mid(x + 310, 468, " ".join(words), 38, INK, True) + mid(x + 310, 514, f"Gap between rows: {gap}", 34) + mid(x + 310, 556, f"Smallest dot: {small}", 34)
    save("cd-and-dvd-dots", 1240, 580, b)
def three():
    b = ""
    for i, (name, tr, pit, wide, gap, wl, laser, col, tint, cap) in enumerate((("CD", 80, 41, 25, "1.6 µm", 780, "Infrared", "#7f1d1d", "#fecaca", "700MB"), ("DVD", 37, 20, 16, "0.74 µm", 650, "Red", "#dc2626", "#fef3c7", "4.7GB"), ("Blu-ray", 16, 7.5, 6.5, "0.32 µm", 405, "Blue-violet", "#4f46e5", "#bfdbfe", "25GB"))):
        x = 20 + i*460; n = 3120/wl; w = 340/n
        wave = f"M{x + 40} 580 " + "".join(f"q{w/4:.1f} {-60 if k % 2 == 0 else 60} {w/2:.1f} 0 " for k in range(int(n*2)))
        b += B(x, 10, 440, 730, tint, 14) + mid(x + 220, 66, name, 48, INK, True) + mid(x + 220, 112, f"{cap} on one layer", 34) + R(x + 60, 136, 320, 320, "#f1f5f9", 0, INK, 5) + dots(x + 63, 139, 314, 314, tr, pit, wide, "#334155", 5 + i, f"t{i}") + mid(x + 220, 500, f"Gap between rows: {gap}", 33) + P(wave, s=col, sw=7) + mid(x + 220, 670, f"{laser} laser", 36, col, True) + mid(x + 220, 714, f"Wavelength: {wl} nm", 33)
    save("cd-dvd-blu-ray-dots", 1380, 750, b)
def erased():
    b = ""
    for x, t in ((20, "Before"), (620, "After")):
        b += mid(x + 210, 54, t, 44, INK, True) + R(x, 80, 420, 300, "#c7d2fe", 4, INK, 5) + (dots(x + 3, 83, 414, 294, 48, 32, 25, "#312e81", 9, "e") if t == "Before" else "".join(P(f"M{x + 12} {103 + i*48} H{x + 408}", s="#a5b4fc", sw=4) for i in range(6)))
    save("data-dots-erased", 1060, 440, b + block(530, 230, 150, 120, "#facc15") + mid(230, 424, "Data dots", 34) + mid(830, 424, "No data dots: every bit is 0", 34))
def two_layers():            # a dual-layer disc cut open: the laser can focus on either layer
    b = R(60, 120, 680, 50, "#e2e8f0", 0, INK, 5) + R(60, 170, 680, 40, "#94a3b8", 0, INK, 5) + R(60, 210, 680, 44, "#e2e8f0", 0, INK, 5) + R(60, 254, 680, 40, "#fbbf24", 0, INK, 5) + R(60, 294, 680, 60, "#e2e8f0", 0, INK, 5)
    b += "".join(R(80 + i*66, 178, (44, 26, 34)[i % 3], 24, "#1f2933", 12, "none", 0) + R(84 + i*66, 262, (28, 44, 24)[i % 3], 24, "#7c2d12", 12, "none", 0) for i in range(10))
    b += P("M300 456 L262 192 L224 456 Z", "#f87171", "none", 0).replace("/>", ' opacity=".55"/>') + P("M576 456 L538 276 L500 456 Z", "#f87171", "none", 0).replace("/>", ' opacity=".55"/>') + E(262, 460, 58, 16, "#bae6fd", INK, 4) + E(538, 460, 58, 16, "#bae6fd", INK, 4)
    save("dual-layer", 800, 600, mid(400, 56, "Inside a dual-layer DVD", 42, INK, True) + b + mid(262, 520, "Laser reads", 36, INK, True) + mid(262, 562, "layer 2", 36, INK, True) + mid(538, 520, "Laser reads", 36, INK, True) + mid(538, 562, "layer 1", 36, INK, True))
def blue_laser():            # a disc from below, with a blue laser beam reading it
    b = B(0, 0, 800, 600, "#0b1530") + E(400, 190, 370, 130, "#c7d2fe", "#e0e7ff", 5) + "".join(E(400, 190, 370 - i*42, 130 - i*15, "none", "#818cf8", 2) for i in range(1, 6)) + E(400, 190, 96, 34, "#1e293b", "#e0e7ff", 5) + E(400, 190, 40, 14, "#0b1530", "#e0e7ff", 4)
    b += P("M596 424 L604 236 L612 236 L660 424 Z", "#60a5fa", "none", 0).replace("/>", ' opacity=".45"/>') + P("M628 424 L608 236", s="#3b82f6", sw=9) + E(608, 236, 26, 11, "#bfdbfe", "none", 0) + E(608, 236, 11, 5, "#ffffff", "none", 0)
    b += R(546, 444, 164, 84, "#475569", 8, "#cbd5e1", 4) + E(628, 440, 50, 17, "#bae6fd", "#e0e7ff", 4) + P("M40 548 H760", s="#94a3b8", sw=14) + R(566, 526, 124, 22, "#334155", 3, "#cbd5e1", 3)
    save("blue-laser", 800, 600, b + "".join(f'<text x="50" y="{420 + i*46}" font-size="38" font-weight="bold" fill="#ffffff">{t}</text>' for i, t in enumerate(("A blue-violet laser", "reads the disc"))))
def old_game():              # our own blocky platform game
    b, s = B(0, 0, 800, 600, "#111827"), 20
    put = lambda c, r, w, h, col: B(c*s, r*s, w*s, h*s, col)
    b += put(0, 24, 40, 6, "#92400e") + put(0, 24, 40, 1, "#22c55e") + put(3, 17, 9, 2, "#92400e") + put(3, 17, 9, 1, "#22c55e") + put(16, 13, 9, 2, "#92400e") + put(16, 13, 9, 1, "#22c55e") + put(29, 9, 8, 2, "#92400e") + put(29, 9, 8, 1, "#22c55e")
    for c, r in ((6, 14), (18, 10), (21, 10), (31, 6), (34, 6)): b += put(c, r, 1, 2, "#facc15")
    man = lambda c, r: put(c, r, 2, 1, "#dc2626") + put(c, r + 1, 2, 1, "#fcd34d") + put(c - .5, r + 2, 3, 1, "#2563eb") + put(c, r + 3, .8, 1, "#e5e7eb") + put(c + 1.2, r + 3, .8, 1, "#e5e7eb")
    b += man(9, 13) + man(12, 20) + put(26, 22, 2, 2, "#a855f7") + put(26, 21, .6, 1, "#a855f7") + put(27.4, 21, .6, 1, "#a855f7") + "".join(f'<text x="{x}" y="46" font-family="Consolas, Menlo, monospace" font-size="38" font-weight="bold" fill="{c}">{t}</text>' for x, t, c in ((24, "SCORE 0120", "#ffffff"), (560, "TIME 39", "#facc15")))
    save("old-game", 800, 600, b)
def new_game():              # our own detailed landscape
    g = lambda i, a, c: f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
    rnd = random.Random(3)
    ridge = lambda y, amp, n, fill: P("M0 600 V%d " % y + " ".join(f"L{i*800/n:.0f} {y - rnd.random()*amp:.0f}" for i in range(n + 1)) + " V600 Z", fill, "none", 0)
    b = "<defs>" + g("s", "#1e3a8a", "#fdba74") + g("m", "#64748b", "#cbd5e1") + g("h", "#3f6212", "#1a2e05") + g("w", "#fdba74", "#1e40af") + "</defs>" + B(0, 0, 800, 600, "url(#s)") + C(560, 250, 120, "#fed7aa", "none", 0).replace("/>", ' opacity=".35"/>') + C(560, 250, 52, "#fff7ed", "none", 0)
    b += "".join(E(x, y, w, 11, "#fff7ed", "none", 0).replace("/>", ' opacity=".5"/>') for x, y, w in ((160, 96, 120), (240, 116, 90), (620, 80, 110), (420, 146, 80))) + P("M0 380 L120 210 L180 270 L290 130 L410 300 L480 240 L600 360 L700 280 L800 340 V600 H0 Z", "url(#m)", "none", 0) + P("M290 130 L252 180 L280 200 L300 176 L322 204 L332 190 Z M120 210 L96 244 L122 256 L146 238 Z", "#ffffff", "none", 0)
    b += ridge(390, 40, 40, "#365314") + B(0, 400, 800, 70, "url(#w)") + "".join(P(f"M{500 + rnd.random()*120:.0f} {406 + i*7} h{30 + rnd.random()*60:.0f}", s="#ffedd5", sw=3) for i in range(9)) + P("M0 450 Q200 420 420 468 T800 440 V600 H0 Z", "url(#h)", "none", 0)
    tree = lambda x, y, k: G(x, y, k, B(-5, 0, 10, 30, "#422006") + "".join(P(f"M0 {-110 + i*28} L{26 + i*9} {-60 + i*30} H{-26 - i*9} Z", c, "none", 0) for i, c in reversed(list(enumerate(("#4d7c0f", "#3f6212", "#365314")))))) 
    b += "".join(tree(x, y, k) for x, y, k in ((40, 440, .9), (92, 452, 1.1), (150, 446, .8), (706, 446, 1.2), (764, 440, .9), (650, 452, .7))) + "".join(P(f"M{x:.0f} {y:.0f} q{rnd.random()*8 - 4:.0f} -16 {rnd.random()*14 - 7:.0f} -{18 + rnd.random()*22:.0f}", s=rnd.choice(("#84cc16", "#65a30d", "#a3e635", "#4d7c0f")), sw=3) for x, y in ((rnd.random()*800, 500 + rnd.random()*100) for _ in range(260)))
    b += E(400, 562, 62, 11, "#0b1220", "none", 0).replace("/>", ' opacity=".45"/>') + P("M376 556 L384 480 H416 L424 556 H406 L400 506 L394 556 Z", "#1e293b", INK, 2) + P("M372 486 C368 430 384 416 400 416 C416 416 432 430 428 486 Z", "#b91c1c", INK, 2) + R(378, 424, 44, 48, "#92400e", 10, INK, 2) + C(400, 396, 18, "#7c4a2a", INK, 2) + E(400, 386, 34, 7, "#451a03", INK, 2) + P("M382 384 C384 362 416 362 418 384 Z", "#451a03", INK, 2)
    save("new-game", 800, 600, b)
def sizes():
    b = B(0, 0, 400, 600, "#fef3c7") + B(400, 0, 400, 600, "#dbeafe") + G(200, 220, 2.5, floppy()) + G(600, 220, 2.8, disc("Game", "50 GB", "#93c5fd")) + rich(200, 430, "*Floppy disk*", 44, "middle") + para(200, 482, ["1.44MB", "A small, old game"], 38) + rich(600, 430, "*Blu-ray disc*", 44, "middle") + para(600, 482, ["50GB", "A big, new game"], 38)
    save("floppy-and-blu-ray-games", 800, 600, b)

if __name__ == "__main__":
    rw("rw-data", BITS); rw("rw-erased", "0"*40)
    for f in (labelled_drive, pits, surface, two_layers, blue_laser, cd_dvd, three, erased, old_game, new_game, sizes): f()
