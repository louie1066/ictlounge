"""Draws the diagrams of 3D Design Intermediate (images/cad-course-2/*.svg) and its four section pictures.
The names and alt texts are in make_cad_course2.py. Never edit the SVG files: change this script and run it again."""
import math

import section_pics_lib as L
from make_cad_course2 import COURSE, FOLDER
from section_pics_lib import LINE, ROOT, Pic

OUT = ROOT / "images" / FOLDER
WHITE_EDGE, INK = ("#ffffff", "#94a3b8"), L.INK
# (fill, edge)
BLUE, TEAL, NAVY = ("#74c0fc", "#0b3a66"), ("#3bc9db", "#083344"), ("#3b5bdb", "#1e2a6b")
YELLOW, RED, ORANGE = ("#ffd43b", "#7a5200"), ("#ff8787", "#7f1d1d"), ("#ffa94d", "#7c2d12")
PURPLE, GREY, HOLE, GREEN = ("#b197fc", "#3b1d8f"), ("#cbd5e1", "#475569"), ("#ffffff", "#334155"), ("#69db7c", "#14532d")


class Art(Pic):
    """640 x 480, as in the diagrams of 3D Design Basic."""
    size = (640, 480)

    def cross(self, x, y, r=15):
        self.circle(x, y, r, L.RED, 2)
        self.path(f"M{x - r * .4} {y - r * .4}L{x + r * .4} {y + r * .4}M{x + r * .4} {y - r * .4}L{x - r * .4} {y + r * .4}", L.RED[1], sw=3.5)

    def panel(self, x, y, w, h):
        self.rect(x, y, w, h, WHITE_EDGE, 10, 2)

    def both(self, x1, y1, x2, y2):
        self.line(f"M{x1} {y1}L{x2} {y2}", both=True)

    def tic(self, *xys):          # thin helper lines from a part to its measurement
        for x1, y1, x2, y2 in xys:
            self.path(f"M{x1} {y1}L{x2} {y2}", LINE, sw=1.5, dash="5 5")

    def save(self, name):
        w, h = self.size
        s = self.svg().replace(f'viewBox="0 0 {L.W} {L.H}" width="{L.W}" height="{L.H}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"')
        (OUT / name).write_text(s, encoding="utf-8")


# ---------- Spacing ----------
a = Art("Equal spacing: width plus gap")
a.rect(20, 150, 600, 170, TEAL, 14)
xs = [95, 245, 395, 545]                 # 22 mm = 150 px
r = 41                                   # 12 mm = 82 px
for x in xs:
    a.circle(x, 235, r, HOLE)
    a.circle(x, 235, 4, ("#b91c1c", "#b91c1c"), 1)
a.tic((95, 231, 95, 88), (245, 231, 245, 88), (54, 240, 54, 362), (136, 240, 136, 362), (204, 240, 204, 362))
a.both(97, 98, 243, 98); a.text(170, 62, "22 mm", 24, True); a.text(170, 86, "middle to middle", 19)
a.both(56, 352, 134, 352); a.text(90, 388, "12 mm", 22, True); a.text(90, 414, "hole", 19)
a.both(138, 352, 202, 352); a.text(178, 388, "10 mm", 22, True); a.text(178, 414, "gap", 19)
a.text(450, 100, "12 + 10 = 22", 26, True)
a.text(320, 456, "Seen from above", 19)
a.save("spacing.svg")

# ---------- Line up ----------
a = Art("Line up: Front")
for k, name in enumerate(("Before", "After pressing Front")):
    x = 8 + k * 316
    a.panel(x, 50, 308, 380)
    a.rect(x + 34, 110, 240, 220, NAVY, 2)
    a.rect(x + 34, 210 if k == 0 else 308, 240, 22, YELLOW, 1)
    a.text(x + 154, 90, name, 24, True)
    a.text(x + 154, 362, "front", 19)
    a.text(x + 154, 402, "Strip in the middle" if k == 0 else "Strip on the front edge", 20)
a.line("M162 240V288")
a.save("line-up.svg")

# ---------- Bridges ----------
a = Art("A cut letter O, without and with bridges")
for k in (0, 1):
    x = 8 + k * 316
    a.panel(x, 30, 308, 420)
    a.rect(x + 44, 80, 220, 250, YELLOW, 8)
    cx, cy = x + 154, 205
    a.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="72" ry="96" fill="#ffffff" stroke="#7a5200" stroke-width="3"/>')
    a.raw(f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="54" fill="#ffd43b" stroke="#7a5200" stroke-width="3"/>')
    if k:
        for y in (cy - 97, cy + 52):
            a.raw(f'<rect x="{cx - 12}" y="{y}" width="24" height="45" fill="#ffd43b"/>')
            a.path(f"M{cx - 12} {y + 2}V{y + 43}M{cx + 12} {y + 2}V{y + 43}", "#7a5200", sw=3)
    (a.tick if k else a.cross)(x + 30, 56, 16)
a.text(162, 380, "No bridge:", 23, True); a.text(162, 412, "the middle falls out", 21)
a.text(478, 380, "Two bridges:", 23, True); a.text(478, 412, "the middle stays", 21)
a.save("bridges.svg")

# ---------- The cap on the hook ----------
a = Art("A flat cap and a sloped cap, as they are printed")
for k in (0, 1):
    x = 8 + k * 316; m = x + 154
    a.panel(x, 30, 308, 420)
    a.rect(m - 110, 310, 220, 30, RED, 3)
    a.rect(m - 30, 180 if k else 160, 60, 130 if k else 150, RED, 0)
    if k == 0:
        a.rect(m - 66, 130, 132, 30, YELLOW, 2)
        for s in (-1, 1):
            a.line(f"M{m + s * 50} 170V215", stroke="#b91c1c")
    else:
        a.poly([(m - 33, 180), (m + 33, 180), (m + 66, 144), (m - 66, 144)], YELLOW)
        a.path(f"M{m - 66} 145C{m - 62} 80 {m + 62} 80 {m + 66} 145Z", YELLOW[1], YELLOW[0])
    (a.tick if k else a.cross)(x + 30, 60, 16)
a.text(162, 384, "Flat cap:", 23, True); a.text(162, 416, "nothing under the edge", 20)
a.text(478, 384, "Cone under the cap:", 23, True); a.text(478, 416, "the slope holds it up", 20)
a.save("hook-slope.svg")

# ---------- Countersink ----------
a = Art("A countersunk screw hole, cut in half")
# plate 5 mm = 110 px; hole 4.5 mm = 100 px; top 9 mm = 200 px
a.poly([(60, 200), (220, 200), (270, 255), (270, 310), (60, 310)], RED)
a.poly([(580, 200), (420, 200), (370, 255), (370, 310), (580, 310)], RED)
a.poly([(222, 202), (418, 202), (368, 256), (272, 256)], GREY)
a.rect(286, 255, 68, 140, GREY, 2)
for y in range(320, 390, 18):
    a.path(f"M288 {y + 10}L352 {y}", "#475569", sw=2)
a.path("M300 214H340M320 205V224", "#334155", sw=4)
a.tic((222, 196, 222, 112), (418, 196, 418, 112), (270, 312, 270, 420), (370, 312, 370, 420))
a.both(224, 122, 416, 122); a.text(320, 108, "9 mm", 22, True)
a.both(272, 424, 368, 424); a.text(320, 458, "4.5 mm", 22, True)
a.line("M486 160L396 198"); a.text(492, 126, "Screw head", 20, True, anchor="start"); a.text(492, 152, "is level", 20, anchor="start")
a.text(125, 265, "Plate", 22, True)
a.text(320, 56, "Cone at the top, cylinder below", 22, True)
a.save("countersink.svg")

# ---------- Box walls ----------
a = Art("The box cut in half")
# 80 mm = 400 px, 40 mm = 200 px, 3 mm = 15 px
a.poly([(120, 130), (135, 130), (135, 315), (505, 315), (505, 130), (520, 130), (520, 330), (120, 330)], PURPLE)
a.tic((120, 126, 120, 66), (520, 126, 520, 66), (135, 160, 135, 208), (505, 160, 505, 208))
a.both(122, 76, 518, 76); a.text(320, 62, "80 mm outside", 24, True)
a.both(137, 196, 503, 196); a.text(320, 182, "74 mm inside", 24, True)
a.line("M74 250L114 250"); a.text(58, 222, "Wall", 21, True); a.text(58, 290, "3 mm", 21)
a.line("M320 390V334"); a.text(320, 418, "Floor 3 mm", 22, True)
a.text(320, 456, "Open at the top. Seen from the front.", 19)
a.save("box-walls.svg")

# ---------- The lid gap ----------
a = Art("The lid on the box, cut in half")
a.poly([(100, 160), (135, 160), (135, 385), (505, 385), (505, 160), (540, 160), (540, 420), (100, 420)], PURPLE)
a.poly([(100, 122), (540, 122), (540, 158), (495, 158), (495, 235), (462, 235), (462, 158), (178, 158), (178, 235), (145, 235), (145, 158), (100, 158)], YELLOW)
a.both(147, 270, 493, 270); a.text(320, 302, "Lip 73.4 mm", 23, True)
a.tic((145, 238, 145, 278), (495, 238, 495, 278))
a.both(137, 348, 503, 348); a.text(320, 336, "Inside 74 mm", 23, True)
a.path("M96 58L140 200", LINE, sw=2.5); a.circle(140, 200, 4, (INK, INK), 1); a.text(96, 46, "Gap 0.3 mm", 22, True)
a.path("M544 58L500 200", LINE, sw=2.5); a.circle(500, 200, 4, (INK, INK), 1); a.text(544, 46, "Gap 0.3 mm", 22, True)
a.text(320, 100, "Lid", 22, True); a.text(320, 410, "Box", 22, True, fill="#2e1065")
a.text(320, 456, "The gaps are drawn larger than they are.", 19)
a.save("lid-gap.svg")

# ---------- Three fits ----------
a = Art("Tight, sliding and loose fits")
for k, (name, gap, px) in enumerate((("Tight", "0.1 mm", 4), ("Sliding", "0.3 mm", 12), ("Loose", "0.5 mm", 22))):
    x = 8 + k * 212; m = x + 100
    a.panel(x, 40, 200, 410)
    a.poly([(m - 80, 180), (m - 36 - px, 180), (m - 36 - px, 300), (m + 36 + px, 300), (m + 36 + px, 180), (m + 80, 180), (m + 80, 330), (m - 80, 330)], PURPLE)
    a.rect(m - 36, 112, 72, 186, ORANGE, 2)
    a.text(m, 82, name, 26, True)
    a.text(m, 376, gap, 24, True); a.text(m, 408, "on each side", 19)
a.text(320, 476, "The gaps are drawn larger than they are.", 18)
a.save("fits.svg")

# ---------- The coin tube plan ----------
a = Art("A plan of the coin tube and its cap")
# 1 mm = 6 px
a.poly([(80, 80), (98, 80), (98, 362), (254, 362), (254, 80), (272, 80), (272, 380), (80, 380)], GREEN)
a.tic((80, 76, 80, 50), (272, 76, 272, 50), (98, 120, 98, 146), (254, 120, 254, 146), (76, 80, 40, 80), (76, 380, 40, 380))
a.both(82, 58, 270, 58); a.text(176, 42, "32 mm", 21, True)
a.both(100, 135, 252, 135); a.text(176, 170, "26 mm inside", 20, True)
a.both(48, 82, 48, 378); a.text(44, 418, "50 mm high", 20, True, anchor="start")
a.text(176, 462, "Tube", 23, True)
# cap: 32 wide, ring 25.4 wide, 6 tall from 2 mm up
a.poly([(380, 362), (400, 362), (400, 332), (412, 332), (412, 362), (528, 362), (528, 332), (540, 332), (540, 362), (572, 362), (572, 380), (380, 380)], ORANGE)
a.tic((400, 328, 400, 290), (540, 328, 540, 290), (380, 384, 380, 408), (572, 384, 572, 408), (544, 332, 604, 332), (576, 380, 604, 380))
a.both(402, 298, 538, 298); a.text(470, 282, "Ring 25.4 mm", 20, True)
a.both(382, 402, 570, 402); a.text(476, 428, "32 mm", 20, True)
a.both(596, 334, 596, 378); a.text(600, 316, "8 mm", 19, True)
a.text(476, 462, "Cap", 23, True)
a.text(440, 180, "Cut in half,", 20); a.text(440, 208, "seen from the front", 20)
a.save("tube-plan.svg")


# ---------- The section pictures (480 x 340) ----------
class Small(Art):
    size = (480, 340)


names = [s["picture"] for s in COURSE["sections"]]


def small(n):
    s = Small(names[n]["alt"])
    s.file = names[n]["src"].split("/")[1]
    return s


s = small(0)
s.rect(40, 80, 400, 210, TEAL, 22)
for x in (100, 193, 287, 380):
    for y in (135, 235):
        s.circle(x, y, 28, ("#164e63", "#083344"))
s.text(240, 52, "Equal spacing", 24, True)
s.save(s.file)

s = small(1)
s.rect(18, 100, 270, 140, NAVY, 8)
s.rect(30, 112, 246, 116, ("#3b5bdb", "#ffd43b"), 4, 9)
for x in (50, 256):
    s.circle(x, 134, 7, HOLE, 2)
s.text(153, 192, "OPEN", 56, True, fill="#ffffff")
s.rect(330, 40, 28, 260, RED, 5)
s.rect(357, 150, 86, 34, RED, 0)
s.poly([(358, 184), (420, 184), (358, 242)], ORANGE)
s.poly([(424, 150), (444, 138), (444, 196), (424, 184)], YELLOW)
s.path("M444 133C474 137 474 197 444 201Z", YELLOW[1], YELLOW[0])
s.save(s.file)

s = small(2)
s.poly([(90, 170), (330, 170), (390, 130), (150, 130)], ("#5f3dc4", "#3b1d8f"))
s.poly([(90, 170), (330, 170), (330, 290), (90, 290)], PURPLE)
s.poly([(330, 170), (390, 130), (390, 250), (330, 290)], ("#845ef7", "#3b1d8f"))
s.path("M180 170C180 208 240 208 240 170", "#3b1d8f", "#5f3dc4")
s.poly([(90, 62), (330, 62), (390, 22), (150, 22)], ("#ffe066", "#7a5200"))
s.poly([(90, 62), (330, 62), (330, 78), (90, 78)], YELLOW)
s.poly([(330, 62), (390, 22), (390, 38), (330, 78)], ("#f08c00", "#7a5200"))
s.line("M426 56V128")
s.save(s.file)

s = small(3)
s.path("M70 110V280C70 318 210 318 210 280V110", GREEN[1], GREEN[0])
s.raw('<ellipse cx="140" cy="110" rx="70" ry="24" fill="#b2f2bb" stroke="#14532d" stroke-width="3"/><ellipse cx="140" cy="111" rx="54" ry="17" fill="#2b8a3e"/>')
s.path("M300 90V104C300 128 400 128 400 104V90", ORANGE[1], ORANGE[0])
s.raw('<ellipse cx="350" cy="90" rx="50" ry="17" fill="#ffd8a8" stroke="#7c2d12" stroke-width="3"/>')
s.path("M312 68V88C312 104 388 104 388 88V68", ORANGE[1], ORANGE[0])
s.raw('<ellipse cx="350" cy="68" rx="38" ry="13" fill="#ffd8a8" stroke="#7c2d12" stroke-width="3"/>')
s.line("M296 62C250 36 196 42 162 78")
s.save(s.file)
print("Drawn: 9 diagrams and 4 section pictures")
