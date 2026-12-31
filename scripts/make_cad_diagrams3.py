"""Draws the diagrams and the four section pictures of 3D Design Advanced (images/cad-course-3/*.svg).
Never edit the SVG files: change this script and run it again. The section pictures are named in make_cad_course3.py."""
import math

import section_pics_lib as L
from section_pics_lib import GREY, INK, LINE, ROOT, Pic

OUT = ROOT / "images" / "cad-course-3"
FACES = {"blue": ("#a5d8ff", "#4dabf7", "#1c7ed6", "#0b3a66"), "teal": ("#c5f6fa", "#3bc9db", "#0c8599", "#083344"), "purple": ("#d0bfff", "#9775fa", "#7048e8", "#3b1d8f"), "orange": ("#ffe8cc", "#ffa94d", "#e8790b", "#7c2d12")}
ORANGE, YELLOW, TEAL, BLUE, RED = ("#ffa94d", "#7c2d12"), ("#ffd43b", "#7a5200"), ("#66d9e8", "#083344"), ("#74c0fc", "#0b3a66"), ("#ff8787", "#7f1d1d")
PURPLE, PALE = ("#b197fc", "#3b1d8f"), ("#e2e8f0", "#475569")
BAD, GOOD = "#b91c1c", "#15803d"


class Art(Pic):
    """640 x 480. p(x, y, z) turns a place in 3D into a place on the picture, seen from the front left and above (as in Basic)."""
    size = (640, 480)

    def eye(self, ox, oy, k):
        self.ox, self.oy, self.k = ox, oy, k

    def p(self, x, y, z):
        return self.ox + (x - y) * 0.866 * self.k, self.oy - (z + (x + y) * 0.5) * self.k

    def face(self, pts, fill, edge, sw=2):
        self.poly([self.p(*q) for q in pts], (fill, edge), sw)

    def block(self, x, y, z, w, d, h, col="blue", sw=2):
        t, f, s, e = FACES[col]
        self.face([(x, y, z), (x, y + d, z), (x, y + d, z + h), (x, y, z + h)], s, e, sw)
        self.face([(x, y, z), (x + w, y, z), (x + w, y, z + h), (x, y, z + h)], f, e, sw)
        self.face([(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)], t, e, sw)

    def cross(self, x, y, r=15):
        self.circle(x, y, r, ("#fee2e2", BAD), 2)
        self.path(f"M{x - r * .4} {y - r * .4}L{x + r * .4} {y + r * .4}M{x + r * .4} {y - r * .4}L{x - r * .4} {y + r * .4}", BAD, sw=3.5)

    def both(self, x1, y1, x2, y2, text, tx, ty, size=20, anchor="middle"):
        """A dimension line with an arrow head at each end."""
        self.line(f"M{x1} {y1}L{x2} {y2}", both=True)
        self.text(tx, ty, text, size, True, anchor=anchor)

    def ext(self, d):
        self.path(d, "#64748b", sw=1.5, dash="5 5")

    def lead(self, d):
        self.path(d, LINE, sw=2)

    def dot(self, x, y):
        self.circle(x, y, 4, (INK, INK), 1)

    def save(self, name):
        w, h = self.size
        s = self.svg().replace(f'viewBox="0 0 {L.W} {L.H}" width="{L.W}" height="{L.H}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"')
        (OUT / name).write_text(s, encoding="utf-8")


def star(a, cx, cy, ro, ri, turn, col, n=12, sw=3):
    pts = []
    for i in range(2 * n):
        t = math.radians(turn + i * 180 / n)
        r = ro if i % 2 == 0 else ri
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    a.poly(pts, col, sw)


def shape(a, at, pts, col, sw=3):
    """A flat outline in millimetres. at(x, z) gives the place on the picture. A point may be ("A", r, x, z, sweep): an arc to (x, z)."""
    d = ""
    for q in pts:
        if q[0] == "A":
            _, r, x, z, sweep = q
            d += "A%.1f %.1f 0 0 %d %.1f %.1f" % (r, r, sweep, *at(x, z))
        else:
            d += ("L" if d else "M") + "%.1f %.1f" % at(*q)
    a.path(d + "Z", col[1], col[0], sw)


def cage_wall(a, cx, base, k, col=PURPLE, rounded=True, sw=3):
    """The wall of the cage, cut through the middle: four pieces between the windows."""
    R, r, h, w = 33, 23.5, 45, 16

    def arc(rad, x, z, sweep):
        return ("A", rad * k, x, z, sweep)
    side = math.sqrt(R * R - 25 * 25)        # where the big ball meets the flat sides
    q = math.sqrt(r * r - w * w)             # where a window meets the room
    for s in (1, -1):
        def at(x, z, s=s):
            return cx + s * x * k, base - z * k
        sweep = 1 if s == 1 else 0
        top = [(w, h), (side, h), arc(R * k / k, 25, 20 + side, sweep)] if rounded else [(w, h), (25, h)]
        shape(a, at, top + [(25, 36), (q, 36), arc(r, w, 20 + q, 1 - sweep)], col, sw)
        shape(a, at, [(25, 4), (25, 0), (w, 0), (w, 20 - q), arc(r, q, 4, 1 - sweep)], col, sw)


# ---------- Section 1 ----------
a = Art("A dimensioned drawing of the lantern, cut in half")
k, cx, base = 4, 300, 390


def at(x, z):
    return cx + x * k, base - z * k


a.rect(*at(-32, 80), 256, 308, ("#ffe8cc", "#ffe8cc"), 0, 1)                  # the back wall, seen from inside
for x, w in ((0, 8), (-16, 7), (16, 7), (-27.7, 4), (27.7, 4)):
    a.rect(cx + x * k - w * k / 2, base - 60 * k, w * k, 40 * k, ("#ffffff", "#7c2d12"), 2, 2)
for s in (-1, 1):
    for z0, z1 in ((0, 20), (60, 80)):
        a.rect(min(cx + s * 35 * k, cx + s * 32 * k), base - z1 * k, 3 * k, (z1 - z0) * k, ORANGE, 0, 2)
a.rect(*at(-35, 3), 70 * k, 3 * k, ORANGE, 0, 2)
for s in (-1, 1):
    a.ext(f"M{cx + s * 35 * k} {base + 6}V440"); a.ext(f"M{cx + s * 32 * k} {base - 80 * k - 6}V36")
a.both(162, 430, 438, 430, "70 wide outside", 300, 462); a.both(174, 44, 426, 44, "64 wide inside", 300, 30)
a.ext("M154 70H76"); a.ext("M154 390H76")
a.both(86, 72, 86, 388, "80 high", 76, 236, anchor="end")
a.ext("M446 150H500"); a.ext("M446 310H500"); a.ext("M446 390H500")
a.both(490, 152, 490, 308, "slot 40", 502, 236, anchor="start"); a.both(490, 312, 490, 388, "20", 502, 357, anchor="start")
a.lead("M502 414L402 385"); a.text(510, 420, "floor 3", 20, True, anchor="start")
a.dot(300, 190); a.lead("M300 190L232 108"); a.text(236, 100, "slot 8 wide", 20, True)
a.save("lantern-plan.svg")

a = Art("How many slots each cutter makes")
for i, (angles, name, sub) in enumerate((((0,), "1 bar", "2 slots"), ((0, 90), "A cross", "4 slots"), ((0, 30, 60, 90, 120, 150), "3 crosses", "12 slots"))):
    x, y = 110 + i * 210, 220
    a.circle(x, y, 80, ORANGE); a.circle(x, y, 68, ("#ffffff", "#7c2d12"), 2)
    for t in angles:
        a.raw(f'<rect x="{x - 96}" y="{y - 9}" width="192" height="18" fill="#94a3b8" fill-opacity="0.45" stroke="#334155" stroke-width="2" transform="rotate({-t} {x} {y})"/>')
    a.text(x, 368, name, 23, True); a.text(x, 398, sub, 23)
x, y, r = 530, 220, 112
c, s = math.cos(math.radians(60)), math.sin(math.radians(60))
a.path(f"M{x} {y - r}A{r} {r} 0 0 1 {x + r * c:.1f} {y - r * s:.1f}", BAD, sw=4)
a.text(566, 92, "30°", 24, True, fill=BAD)
a.text(320, 46, "Seen from above", 23, True); a.text(320, 448, "360 ÷ 12 = 30 degrees", 23, True)
a.save("angles.svg")

a = Art("The gear with its sizes")
cx, cy, k = 300, 222, 6.6
star(a, cx, cy, 24 * k, 16.8 * k, 0, YELLOW)
a.circle(cx, cy, round(16.8 * k, 1), ("none", "#7a5200"), 1.5)
a.circle(cx, cy, round(4.3 * k, 1), ("#ffffff", "#7a5200"))
a.circle(round(cx + 11 * k, 1), cy, 3 * k, RED)
for s in (-1, 1): a.ext(f"M{cx + s * 24 * k:.1f} {cy + 6}V424")
a.both(143, 414, 457, 414, "48 across the points", 300, 448)
a.dot(cx - 20, cy); a.lead(f"M{cx - 20} {cy}L130 110"); a.text(16, 74, "hole", 20, True, anchor="start"); a.text(16, 100, "8.6 wide", 20, True, anchor="start")
a.dot(380, 210); a.lead("M380 210L488 100"); a.text(468, 66, "handle, 11 from", 20, True, anchor="start"); a.text(468, 92, "the middle", 20, True, anchor="start")
px, py = cx + 16.8 * k * math.cos(math.radians(-45)), cy - 16.8 * k * math.sin(math.radians(-45))
a.dot(round(px, 1), round(py, 1)); a.lead(f"M{px:.0f} {py:.0f}L486 344"); a.text(490, 352, "33.6 across", 20, True, anchor="start"); a.text(490, 378, "the gaps", 20, True, anchor="start")
a.save("gear-plan.svg")

a = Art("Two gears crash, then mesh")
k = 3.5
ro, ri, apart = 24 * k, 16.8 * k, 42 * k
for i, turn in enumerate((0, 15)):
    y = 10 + i * 235
    a.rect(8, y, 624, 225, ("#ffffff", "#94a3b8"), 10, 2)
    cy, x1 = y + 100, 130
    star(a, x1, cy, ro, ri, 0, YELLOW, sw=2.5)
    star(a, x1 + apart, cy, ro, ri, turn, TEAL, sw=2.5)
    for x in (x1, x1 + apart): a.circle(x, cy, round(4.3 * k, 1), ("#ffffff", INK), 2)
    if i == 0:
        a.circle(x1 + apart / 2, cy, 24, ("none", BAD), 4)
        a.cross(410, y + 80, 18); a.text(440, y + 87, "Tips crash", 23, True, anchor="start")
        a.text(390, y + 140, "Both gears are", 21, anchor="start"); a.text(390, y + 168, "turned the same way.", 21, anchor="start")
    else:
        for x in (x1, x1 + apart): a.ext(f"M{x} {cy + 16}V{y + 216}")
        a.both(x1 + 2, y + 208, x1 + apart - 2, y + 208, "42 apart", x1 + apart + 14, y + 215, anchor="start")
        a.tick(410, y + 80, 18); a.text(440, y + 87, "Teeth mesh", 23, True, anchor="start")
        a.text(390, y + 140, "The second gear is", 21, anchor="start"); a.text(390, y + 168, "turned 15 degrees.", 21, anchor="start")
a.save("gears-mesh.svg")

# ---------- Section 2 ----------
a = Art("The ball cage cut in half")
k, cx, base = 7, 320, 400
cage_wall(a, cx, base, k)
half = math.sqrt(21 ** 2 - 20 ** 2)
shape(a, lambda x, z: (cx + x * k, base - z * k), [(-half, 0), ("A", 21 * k, 0, 41, 1), ("A", 21 * k, half, 0, 1)], YELLOW)
a.text(320, 242, "ball 42", 23, True); a.line(f"M{cx - 145} {base - 140}H{cx + 145}", both=True)
for s in (-1, 1):
    a.ext(f"M{cx + s * 16 * k} {base - 45 * k - 6}V46"); a.ext(f"M{cx + s * 25 * k} {base + 6}V448")
a.both(210, 54, 430, 54, "window 32", 320, 40); a.both(147, 438, 493, 438, "50 wide", 320, 470)
a.ext("M165 85H92"); a.ext("M139 400H92")
a.both(102, 87, 102, 398, "45 high", 92, 248, anchor="end")
a.dot(cx - 118, base - 254); a.lead(f"M{cx - 118} {base - 254}L150 62"); a.text(16, 36, "room 47 wide", 20, True, anchor="start")
gx, gy = cx + 22.25 * k * math.cos(math.radians(32)), base - 20 * k - 22.25 * k * math.sin(math.radians(32))
a.dot(round(gx, 1), round(gy, 1)); a.lead(f"M{gx:.0f} {gy:.0f}L520 128"); a.text(524, 122, "gap 2.5", 20, True, anchor="start")
a.dot(352, 398); a.lead("M352 398L512 422"); a.text(518, 428, "flat foot", 20, True, anchor="start")
a.save("cage-cutaway.svg")

a = Art("The inside-out cutter")
k = 2
for i, (n, name) in enumerate((("1", "The cutter"), ("2", "Over the cage"), ("3", "Rounded cage"))):
    x = 8 + i * 212; m, base = x + 100, 250
    a.rect(x, 60, 200, 360, ("#ffffff", "#94a3b8"), 10, 2)
    if i == 1: a.rect(m - 25 * k, base - 45 * k, 50 * k, 45 * k, PURPLE, 0)
    if i < 2:
        r, cy = 33 * k, base - 20 * k
        a.raw(f'<path fill-rule="evenodd" d="M{m - 90} {cy - 90}h180v180h-180zM{m - r} {cy}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 {-2 * r} 0z" fill="#94a3b8" fill-opacity="0.45" stroke="#334155" stroke-width="3"/>')
    else:
        side = math.sqrt(33 ** 2 - 25 ** 2)
        shape(a, lambda px, pz, m=m: (m + px * k, base - pz * k), [(-25, 0), (25, 0), (25, 20 + side), ("A", 66, side, 45, 0), (-side, 45), ("A", 66, -25, 20 + side, 0)], PURPLE)
    a.text(m, 366, n, 26, True); a.text(m, 398, name, 22, True)
a.text(320, 36, "Seen from the front", 23, True); a.text(320, 456, "Only what is inside the ball is left", 22, True)
a.save("inside-out.svg")

# ---------- Section 3 ----------
a = Art("The hinge from the side, with the box open")
k, cx, base = 11, 320, 400


def at(y, z):
    return cx + y * k, base - z * k


shape(a, at, [(-24, 0), (-4.6, 0), (-4.6, 16), (-7.6, 16), (-7.6, 3), (-24, 3)], BLUE)
shape(a, at, [(24, 0), (4.6, 0), (4.6, 16), (7.6, 16), (7.6, 3), (24, 3)], TEAL)
shape(a, at, [(4.6, 4.4), (4.6, 12), (-2.4, 12), (-2.4, 12.4)], TEAL, 2)
a.rect(*at(0, 16), round(4.6 * k, 1), 4 * k, TEAL, 0, 2)
a.circle(cx, base - 16 * k, 4 * k, TEAL); a.circle(cx, base - 16 * k, 2.5 * k, ("#ffffff", "#083344"), 2); a.circle(cx, base - 16 * k, 2 * k, BLUE, 2)
a.path(f"M36 {base + 2}H604", LINE, sw=4)
a.ext("M56 224H270"); a.ext("M370 224H604")
a.both(44, 226, 44, 396, "16", 34, 318, anchor="end")
for y in (-4.6, 0, 4.6): a.ext(f"M{cx + y * k:.1f} {224 if y else 222}V128")
a.both(271, 140, 318, 140, "4.6", 292, 118); a.both(322, 140, 369, 140, "4.6", 348, 118)
a.dot(350, 254); a.lead("M350 254L474 172"); a.text(478, 166, "knuckle 8", 20, True, anchor="start")
a.dot(303, 241); a.lead("M303 241L188 268"); a.text(146, 276, "hole 5", 20, True)
a.dot(309, 224); a.lead("M309 224L160 170"); a.text(130, 160, "rod 4", 20, True)
a.dot(346, 325); a.lead("M346 325L470 302"); a.text(474, 296, "45° slope", 20, True, anchor="start")
a.text(320, 34, "The hinge line is in the middle of the rod", 22, True)
a.text(150, 440, "blue half", 22, True); a.text(490, 440, "teal half", 22, True)
a.save("hinge-side.svg")

a = Art("The hinge from above, with the gaps")
k, cx = 10, 320
a.rect(cx - 210, 220, 420, 40, BLUE, 4, 2)
for x0, w, col in ((-26, 12, BLUE), (-13.5, 27, TEAL), (14, 12, BLUE)):
    a.rect(cx + x0 * k, 200, w * k, 80, col, 6, 2)
for x0, x1 in ((-21, -14), (-13.5, 13.5), (14, 21)):
    a.rect(cx + x0 * k, 220, (x1 - x0) * k, 40, ("none", INK), 0, 1.5, dash="7 6")
for x in (-26, -14, 14, 26): a.ext(f"M{cx + x * k} 194V150")
a.both(62, 158, 178, 158, "12", 120, 142); a.both(462, 158, 578, 158, "12", 520, 142)
a.ext("M185 194V100"); a.ext("M455 194V100"); a.both(187, 108, 453, 108, "teal knuckle 27", 320, 92)
a.ext("M180 286V324"); a.ext("M460 286V324"); a.both(182, 316, 458, 316, "28 between the blue knuckles", 320, 344)
a.ext("M110 266V386"); a.ext("M530 266V386"); a.both(112, 378, 528, 378, "rod 42", 320, 406)
for x, tx in ((182.5, 72), (457.5, 568)):
    a.dot(x, 272); a.lead(f"M{x} 272L{tx} 342"); a.text(tx, 366, "gap 0.5", 20, True)
a.text(320, 44, "Seen from above", 23, True); a.text(320, 456, "The rod is dashed where it is inside a knuckle", 20)
a.save("hinge-gaps.svg")

# ---------- Section 4 ----------
a = Art("The spinner cut in half")
k, cx, base = 11, 320, 300


def at(x, z):
    return cx + x * k, base - z * k


for s in (-1, 1):
    def side(x, z, s=s):
        return at(s * x, z)
    shape(a, side, [(23, 0), (12.8, 0), (16, 5), (12.8, 10), (23, 10)], RED)
    shape(a, side, [(6, 0), (12.4, 0), (15.5, 5), (12.4, 10), (6, 10)], PALE)
for x, y in ((-15.5, 114), (15.5, 114)): a.ext(f"M{cx + x * k} 243V{y}")
a.both(151, 122, 489, 122, "wheel: 31 in the middle", 320, 108)
for s in (-1, 1): a.ext(f"M{cx + s * 12.4 * k:.1f} 188V158")
a.both(185, 166, 455, 166, "wheel: 24.8 at the faces", 320, 153)
for s in (-1, 1): a.ext(f"M{cx + s * 12.8 * k:.1f} 304V342")
a.both(181, 334, 459, 334, "room: 25.6 at the openings", 320, 362)
for s in (-1, 1): a.ext(f"M{cx + s * 16 * k} 247V390")
a.both(146, 382, 494, 382, "room: 32 in the middle", 320, 410)
for s in (-1, 1): a.ext(f"M{cx + s * 23 * k} 304V440")
a.both(69, 432, 571, 432, "ring: 46 wide", 320, 462)
a.both(48, 192, 48, 298, "10", 38, 252, anchor="end")
a.text(320, 46, "Seen from the front, cut through the middle", 22, True)
a.save("spinner-cutaway.svg")


# ---------- The section pictures (480 x 340) ----------
class Small(Art):
    size = (480, 340)


s = Small("A lantern with tall slots beside two gears")
s.path("M36 74V268A70 20 0 0 0 176 268V74", "#7c2d12", "#ffa94d")
s.raw('<ellipse cx="106" cy="74" rx="70" ry="20" fill="#e8790b" stroke="#7c2d12" stroke-width="3"/>')
for x, w, y in ((48, 8, 128), (70, 13, 138), (99, 16, 142), (131, 13, 138), (156, 8, 128)):
    s.rect(x, y, w, 104, ("#fff3bf", "#7c2d12"), 3, 2)
star(s, 260, 180, 66, 46, 0, YELLOW); star(s, 376, 180, 66, 46, 15, TEAL)
for x in (260, 376): s.circle(x, 180, 12, ("#ffffff", INK), 2)
s.save("section-1-patterns.svg")

s = Small("A yellow ball inside a purple cage with round windows")
s.eye(240, 306, 3.7)
s.block(0, 0, 0, 40, 40, 40, "purple", 3)


def window(put, fill):
    s.poly([s.p(*put(20 + 14 * math.cos(math.radians(t)), 20 + 14 * math.sin(math.radians(t)))) for t in range(0, 360, 6)], (fill, "#3b1d8f"), 3)


window(lambda u, v: (u, 0, v), "#ffd43b")
window(lambda u, v: (0, u, v), "#f08c00")
window(lambda u, v: (u, v, 40), "#ffe066")
s.save("section-2-ball-cage.svg")

s = Small("An open box with a hinge, and an arrow that folds the lid over")
s.eye(246, 228, 3.1)


def tray(y, col):
    s.block(-28, y, 0, 56, 32, 13, col)
    t, f, side, e = FACES[col]
    s.face([(-25, y + 3, 13), (25, y + 3, 13), (25, y + 29, 13), (-25, y + 29, 13)], side, e)
    s.face([(-25, y + 29, 13), (25, y + 29, 13), (25, y + 29, 6), (-25, y + 29, 6)], f, e)


tray(4, "teal")
for x0, x1, col in ((14, 24, "#4dabf7"), (-12, 12, "#3bc9db"), (-24, -14, "#4dabf7")):
    (ax, ay), (bx, by) = s.p(x0, 0, 13), s.p(x1, 0, 13)
    s.path(f"M{ax:.1f} {ay:.1f}L{bx:.1f} {by:.1f}", "#0b3a66", sw=24)
    s.path(f"M{ax:.1f} {ay:.1f}L{bx:.1f} {by:.1f}", col, sw=18)
tray(-36, "blue")
s.line("M150 66C190 4 320 14 366 190", stroke="#b91c1c", arrow=False)
s.poly([(372, 214), (353, 193), (379, 187)], ("#b91c1c", "#b91c1c"), 2)
s.save("section-3-hinged-box.svg")

s = Small("A round spinner with arrows that show it turning")
s.circle(240, 170, 112, RED); s.circle(240, 170, 68, ("#7f1d1d", "#7f1d1d")); s.circle(240, 170, 62, ("#f1f3f5", "#475569")); s.circle(240, 170, 26, ("#cbd5e1", "#475569"))
s.arc_arrow(240, 170, 140, 40, 140); s.arc_arrow(240, 170, 140, 220, 320)
s.save("section-4-moving-design.svg")
