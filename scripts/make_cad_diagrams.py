"""Draws the diagrams of 3D Design Basic (images/cad-course/*.svg) and the four section pictures, and puts the section pictures in
content/cad-course/course.json. Run it after make_cad_course.py. Never edit the SVG files: change this script and run it again."""
import math

import section_pics_lib as L
from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, ROOT, WHITE, Course, Pic

OUT = ROOT / "images" / "cad-course"
FACES = {"blue": ("#a5d8ff", "#4dabf7", "#1c7ed6", "#0b3a66"), "yellow": ("#fff3bf", "#ffd43b", "#e0a800", "#7a5200"), "green": ("#c3fae8", "#51cf66", "#2f9e44", "#14532d"),
         "red": ("#ffe3e3", "#ff8787", "#e03131", "#7f1d1d"), "grey": ("#f1f5f9", "#cbd5e1", "#94a3b8", "#334155"), "orange": ("#ffe8cc", "#ffa94d", "#e8790b", "#7c2d12"), "teal": ("#c5f6fa", "#3bc9db", "#0c8599", "#083344")}


class Art(Pic):
    """640 x 480, with solid shapes seen from the front left and above. p(x, y, z) turns a place in 3D into a place on the picture."""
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
        self.circle(x, y, r, RED, 2)
        self.path(f"M{x - r * .4} {y - r * .4}L{x + r * .4} {y + r * .4}M{x + r * .4} {y - r * .4}L{x - r * .4} {y + r * .4}", RED[1], sw=3.5)

    def save(self, name):
        w, h = self.size
        s = self.svg().replace(f'viewBox="0 0 {L.W} {L.H}" width="{L.W}" height="{L.H}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"')
        (OUT / name).write_text(s, encoding="utf-8")

    def both(self, x1, y1, x2, y2, text, tx, ty, size=20):
        self.line(f"M{x1} {y1}L{x2} {y2}", both=True)
        self.text(tx, ty, text, size, True)

    def side_stand(self, x, y, k, phone=False, colors=None):
        """The phone stand from the side: the front is on the left."""
        def at(v, z):
            return x + v * k, y - z * k
        a = math.radians(20)
        c = colors or {"base": BLUE, "back": AMBER, "lip": GREEN}
        mid, zc = 0, 3 + 40 * math.cos(a) + 2.5 * math.sin(a)

        def wall(u, t):      # u along the wall, t through it (minus is the front)
            return at(mid + u * math.sin(a) + t * math.cos(a), zc + u * math.cos(a) - t * math.sin(a))
        self.poly([wall(-40, -2.5), wall(40, -2.5), wall(40, 2.5), wall(-40, 2.5)], c["back"])
        self.poly([at(-40, 0), at(40, 0), at(40, 5), at(-40, 5)], c["base"])
        self.poly([at(-40, 0), at(-35, 0), at(-35, 15), at(-40, 15)], c["lip"])
        if phone:
            self.poly([wall(u, t) for u, t in ((-36.5, -3.4), (92, -3.4), (92, -11.5), (-39.5, -11.5))], ("#334155", "#0f172a"))
        return at, wall


# ---------- Section 1 ----------
a = Art("1D, 2D and 3D")
for k, (name, sub) in enumerate((("Point", "no size"), ("1D: line", "length"), ("2D: square", "length, width"), ("3D: cube", "length, width, height"))):
    x, y = (k % 2) * 310 + 14, (k // 2) * 234 + 10
    a.rect(x, y, 302, 224, ("#ffffff", "#94a3b8"), 10, 2)
    a.text(x + 151, y + 178, name, 23, True)
    a.text(x + 151, y + 206, sub, 19)
a.circle(165, 98, 8, ("#e03131", "#7f1d1d"))
a.line("M388 98H562", arrow=False, stroke="#1864ab"); a.circle(388, 98, 6, ("#e03131", "#7f1d1d")); a.circle(562, 98, 6, ("#e03131", "#7f1d1d"))
a.rect(112, 264, 106, 106, ("#74c0fc", "#0b3a66"), 0, 3)
a.eye(475, 392, 68); a.block(0, 0, 0, 1, 1, 1)
a.save("dimensions.svg")

a = Art("Images in 1D, 2D and 3D")
for k, (name, sub) in enumerate((("1D", "one line"), ("2D", "flat"), ("3D", "solid"))):
    a.rect(8 + k * 212, 60, 200, 330, ("#ffffff", "#94a3b8"), 10, 2)
    a.text(108 + k * 212, 338, name, 28, True); a.text(108 + k * 212, 368, sub, 20)
x = 34
for w, g in zip((4, 2, 7, 3, 2, 6, 3, 5, 2, 4, 7, 2, 3, 5), (4, 6, 3, 5, 8, 3, 6, 4, 5, 7, 3, 6, 4, 0)):
    a.raw(f'<rect x="{x}" y="110" width="{w}" height="118" fill="{INK}"/>'); x += w + g
a.line("M34 254H176", stroke="#b91c1c"); a.text(106, 284, "read this way", 18)


def mug(x, y, s, solid):
    c = FACES["red"]
    if solid:
        a.path(f"M{x + 38 * s} {y - 22 * s}c{34 * s} {-6 * s} {34 * s} {52 * s} 0 {44 * s}", "#b91c1c", sw=9 * s)
        a.path(f"M{x - 38 * s} {y - 40 * s}V{y + 36 * s}a{38 * s} {13 * s} 0 0 0 {76 * s} 0V{y - 40 * s}", c[3], c[1], 3)
        a.raw(f'<ellipse cx="{x}" cy="{y - 40 * s}" rx="{38 * s}" ry="{13 * s}" fill="{c[0]}" stroke="{c[3]}" stroke-width="3"/>')
        a.raw(f'<ellipse cx="{x}" cy="{y - 38 * s}" rx="{29 * s}" ry="{8 * s}" fill="{c[2]}"/>')
    else:
        a.path(f"M{x + 32 * s} {y - 20 * s}h{12 * s}a{10 * s} {10 * s} 0 0 1 {10 * s} {10 * s}v{16 * s}a{10 * s} {10 * s} 0 0 1 {-10 * s} {10 * s}h{-12 * s}", "#b91c1c", sw=7 * s)
        a.rect(x - 34 * s, y - 42 * s, 68 * s, 82 * s, (c[1], c[3]), 4, 3)


a.rect(240, 96, 160, 172, ("#e0f2fe", "#475569"), 2, 3); mug(312, 184, 1, False)
a.text(320, 296, "a photo", 18)
mug(520, 168, 1.05, True)
a.line("M462 232C478 266 566 268 586 236", stroke="#1d4ed8"); a.text(532, 296, "turns round", 18)
a.save("images-1d-2d-3d.svg")

a = Art("From an idea to a real object")
for k, (n, name) in enumerate((("1", "Design"), ("2", "Export"), ("3", "Slice"), ("4", "Print"))):
    x, y = (0, 332)[k % 2] + 8, (k // 2) * 238 + 8
    a.rect(x, y, 292, 218, ("#ffffff", "#94a3b8"), 10, 2)
    a.circle(x + 28, y + 28, 18, ("#1d4ed8", "#1e3a8a")); a.text(x + 28, y + 35, n, 21, True, fill="#ffffff")
    a.text(x + 58, y + 36, name, 24, True, anchor="start")
a.window(66, 58, 176, 124, fill="#f8fafc"); a.side_stand(150, 172, 0.98)
a.rect(436, 64, 100, 124, WHITE, 6); a.path("M506 64l30 30h-30z", GREY[1], GREY[0]); a.text(486, 142, "STL", 30, True)
for i in range(14):
    y = 434 - i * 11
    if i == 0: a.rect(74, y, 156, 9, BLUE, 2, 2); continue
    a.rect(120 + i * 4, y, 18, 9, AMBER, 2, 2)
    if i < 3: a.rect(74, y, 14, 9, GREEN, 2, 2)
a.rect(382, 294, 220, 9, GREY, 3); a.rect(392, 294, 10, 138, GREY, 2); a.rect(584, 294, 10, 138, GREY, 2); a.rect(376, 432, 234, 12, GREY, 3)
a.rect(474, 286, 34, 34, ("#64748b", "#334155"), 3); a.poly([(482, 320), (500, 320), (491, 336)], ("#fb923c", "#9a3412")); a.side_stand(492, 431, 0.98)
a.line("M302 118H336"); a.line("M486 228V236H154V244")
a.line("M302 356H336")
a.save("idea-to-object.svg")

# ---------- Section 2 ----------
a = Art("The three directions in the tool")
a.eye(320, 268, 30)
g = [(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)]
a.face(g, "#e2e8f0", "#64748b")
for i in range(-4, 6, 2):
    for p, q in (((i, -6, 0), (i, 6, 0)), ((-6, i, 0), (6, i, 0))):
        (x1, y1), (x2, y2) = a.p(*p), a.p(*q); a.path(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", "#94a3b8", sw=1.2)


def axis(p, q, col, both=True):
    (x1, y1), (x2, y2) = a.p(*p), a.p(*q)
    a.defs.append(f'<marker id="m{col[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{col}"/></marker>')
    a.raw(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{col}" stroke-width="5" fill="none" marker-end="url(#m{col[1:]})"' + (f' marker-start="url(#m{col[1:]})"' if both else "") + "/>")


axis((-5.4, 0, 0), (5.4, 0, 0), "#c92a2a"); axis((0, -5.4, 0), (0, 5.4, 0), "#1f7a35"); axis((0, 0, 0), (0, 0, 7.4), "#1864ab", False)
a.circle(320, 268, 7, ("#ffffff", INK))
a.text(320, 34, "Z: up", 24, True, fill="#1864ab")
a.text(500, 150, "X: right", 24, True, anchor="start", fill="#c92a2a"); a.text(116, 400, "X: left", 24, True, fill="#c92a2a")
a.text(140, 150, "Y: back", 24, True, anchor="end", fill="#1f7a35"); a.text(532, 400, "Y: front", 24, True, fill="#1f7a35")
a.save("axes.svg")

a = Art("Shapes must overlap")
for k in (0, 1):
    x = 8 + k * 316
    a.rect(x, 40, 308, 380, ("#ffffff", "#94a3b8"), 10, 2)
    a.rect(x + 44, 280, 220, 44, BLUE, 2)
    a.rect(x + 134, 100, 40, 154 if k == 0 else 198, AMBER, 2)
    if k: a.raw(f'<rect x="{x + 134}" y="280" width="40" height="18" fill="#f59e0b" stroke="#b45309" stroke-width="3"/>')
a.text(172, 274, "gap", 21, True, anchor="start", fill="#b91c1c"); a.text(570, 252, "overlap", 21, True, fill="#15803d"); a.line("M556 260L506 286", stroke=LINE)
a.cross(40, 74, 18); a.tick(356, 74, 18); a.text(162, 372, "2 loose pieces", 23, True); a.text(478, 372, "1 solid piece", 23, True)
a.save("overlap.svg")

a = Art("Square and diamond windows")
for k in (0, 1):
    x = 8 + k * 316
    a.rect(x, 24, 308, 432, ("#ffffff", "#94a3b8"), 10, 2)
    a.rect(x + 54, 60, 200, 290, ("#ffd43b", "#7a5200"), 0)
    for y in range(70, 350, 10): a.path(f"M{x + 56} {y}H{x + 252}", "#e0a800", sw=1.2)
    cx, cy = x + 154, 212
    if k == 0:
        a.poly([(cx - 60, cy - 56), (cx + 60, cy - 56), (cx + 60, cy + 64), (cx - 60, cy + 64)], ("#ffffff", "#7a5200"))
        a.path(f"M{cx - 60} {cy - 57}Q{cx} {cy - 30} {cx + 60} {cy - 57}", "#b91c1c", "#ffd43b", 4)
    else:
        a.poly([(cx, cy - 84), (cx + 84, cy), (cx, cy + 84), (cx - 84, cy)], ("#ffffff", "#7a5200"))
a.cross(162, 212, 18); a.tick(478, 212, 18)
a.text(162, 388, "Flat top", 23, True); a.text(162, 418, "it can sag", 21); a.text(478, 388, "Sloping top", 23, True); a.text(478, 418, "each layer has support", 21)
a.save("window-shapes.svg")

a = Art("The stand from the side")
at, wall = a.side_stand(270, 440, 3.05, phone=True)
b = wall(-40, 2.5); t = wall(40, 2.5)
a.path(f"M{b[0] + 8:.0f} {b[1] - 14:.0f}V{t[1]:.0f}", LINE, sw=3, dash="8 7")
r = 160; ax, ay = b[0] + 8, b[1] - 14
a.path(f"M{ax:.0f} {ay - r:.0f}A{r} {r} 0 0 1 {ax + r * math.sin(math.radians(17)):.0f} {ay - r * math.cos(math.radians(17)):.0f}", "#b91c1c", sw=4)
a.text(ax + 100, ay - 104, "20 degrees", 24, True, anchor="start", fill="#b91c1c"); a.line(f"M{ax + 96:.0f} {ay - 112:.0f}L{ax + 32:.0f} {ay - r + 8:.0f}", stroke="#b91c1c", arrow=False)
a.text(96, 350, "Lip", 24, True); a.line("M104 360L140 392"); a.text(500, 430, "Base", 24, True); a.line("M464 424L404 430")
a.text(480, 214, "Back", 24, True); a.line("M446 208L320 226"); a.text(96, 128, "Phone", 24, True); a.line("M138 124L298 146")
a.save("lean-side-view.svg")

a = Art("Raised letters and cut letters")
for k, name in enumerate(("Raised", "Cut")):
    y = 40 + k * 222
    a.rect(60, y + 74, 520, 88, BLUE, 2)
    for i in range(3):
        x = 130 + i * 150
        if k == 0: a.rect(x, y + 18, 80, 74, ("#ffffff", INK), 0); a.raw(f'<path d="M{x} {y + 74}h80" stroke="#1d4ed8" stroke-width="3" stroke-dasharray="7 6"/>')
        else: a.raw(f'<path d="M{x} {y + 73}v44h80v-44" fill="#ffffff" stroke="#1d4ed8" stroke-width="3"/>')
    a.text(320, y + 196, ("Raised: the bottom is sunk in, so it is joined" if k == 0 else "Cut: the letters are holes"), 22, True)
a.save("raised-letters.svg")

# ---------- Section 3 ----------
a = Art("A pencil pot cut in half")
a.raw('<path d="M190 110V390H450V110H426V366H214V110Z" fill="#3bc9db" stroke="#083344" stroke-width="3" stroke-linejoin="round"/>')
a.path("M214 110H426", "#083344", sw=2, dash="7 6")
a.both(192, 430, 448, 430, "70 mm outside", 320, 462, 22); a.both(218, 196, 422, 196, "62 mm inside", 320, 182, 22)
a.line("M540 236L444 236"); a.text(546, 230, "Wall", 22, True, anchor="start"); a.text(546, 256, "4 mm", 22, anchor="start")
a.line("M540 380L444 379"); a.text(546, 374, "Floor", 22, True, anchor="start"); a.text(546, 400, "4 mm", 22, anchor="start")
a.text(320, 76, "Open at the top", 22, True)
a.save("pot-cutaway.svg")

a = Art("From a flat drawing to a solid shape")
fish = [(-86, -10), (-60, -44), (-12, -60), (36, -50), (62, -20), (104, -52), (94, 0), (108, 50), (62, 22), (28, 52), (-20, 58), (-60, 40)]
a.poly([(150 + x, 210 + y) for x, y in fish], ("#74c0fc", "#0b3a66")); a.circle(102, 196, 6, (INK, INK))
a.poly([(486 + x, 236 + y) for x, y in fish], ("#1c7ed6", "#0b3a66"), 6)
for i in range(26, -1, -2): a.poly([(486 + x, 210 + y + i) for x, y in fish], ("#1c7ed6", "#1c7ed6"))
a.poly([(486 + x, 210 + y) for x, y in fish], ("#a5d8ff", "#0b3a66")); a.circle(438, 196, 6, (INK, INK))
a.line("M276 210H374"); a.text(325, 192, "extrude", 22, True); a.text(150, 340, "2D: flat", 24, True); a.text(486, 340, "3D: 3 mm high", 24, True)
a.save("extrude.svg")

a = Art("A plan on squared paper")
a.rect(20, 14, 600, 452, ("#ffffff", "#94a3b8"), 6)
for x in range(40, 620, 20): a.path(f"M{x} 16V464", "#dbeafe", sw=1)
for y in range(34, 464, 20): a.path(f"M22 {y}H618", "#dbeafe", sw=1)
a.rect(100, 214, 160, 120, ("#ffffff", INK), 0); a.poly([(100, 214), (260, 214), (180, 134)], ("#ffffff", INK)); a.rect(160, 270, 40, 64, ("#e2e8f0", INK), 0)
a.rect(400, 214, 120, 120, ("#ffffff", INK), 0); a.rect(400, 134, 120, 80, ("#ffffff", INK), 0)
a.both(102, 360, 258, 360, "40 mm", 180, 390, 22); a.both(402, 360, 518, 360, "30 mm", 460, 390, 22)
a.line("M76 216V332", both=True); a.text(66, 282, "30", 22, True, anchor="end"); a.line("M546 136V332", both=True); a.text(556, 242, "50", 22, True, anchor="start")
a.text(180, 92, "From the front", 23, True); a.text(460, 92, "From the side", 23, True)
a.save("plan-sketch.svg")

# ---------- Section 4 ----------
a = Art("The parts of a 3D printer")
a.rect(120, 420, 330, 26, GREY, 4); a.rect(132, 110, 22, 310, GREY, 3); a.rect(416, 110, 22, 310, GREY, 3); a.rect(120, 96, 330, 22, GREY, 4); a.rect(154, 208, 262, 14, ("#cbd5e1", "#475569"), 2)
a.circle(210, 52, 38, ("#ffd8a8", "#9a3412")); a.circle(210, 52, 24, ("#fb923c", "#9a3412")); a.circle(210, 52, 9, WHITE)
a.path("M247 46C300 50 292 130 286 190", "#c2410c", sw=5)
a.rect(256, 190, 60, 62, ("#64748b", "#334155"), 4); a.poly([(268, 252), (304, 252), (286, 280)], ("#fb923c", "#9a3412"))
a.rect(180, 400, 210, 14, ("#1e293b", "#0f172a"), 2)
for i in range(11): a.rect(222 if i < 3 else 252, 390 - i * 10, 128 if i < 3 else 60, 9, ("#74c0fc", "#1864ab"), 3, 1.5)
a.line("M470 52H256"); a.text(478, 46, "Filament", 24, True, anchor="start"); a.text(478, 72, "plastic string", 20, anchor="start")
a.line("M470 268H308"); a.text(478, 262, "Nozzle", 24, True, anchor="start"); a.text(478, 288, "hot tip", 20, anchor="start")
a.line("M470 346H320"); a.text(478, 340, "Layers", 24, True, anchor="start")
a.line("M470 407H396"); a.text(478, 402, "Bed", 24, True, anchor="start"); a.text(478, 428, "flat plate", 20, anchor="start")
a.save("printer-parts.svg")

a = Art("Four checks before you print")
for k, name in enumerate(("Flat", "Joined", "Thick", "Supported")):
    x, y = (k % 2) * 316 + 8, (k // 2) * 234 + 8
    a.rect(x, y, 308, 226, ("#ffffff", "#94a3b8"), 10, 2); a.text(x + 154, y + 212, name, 23, True)
    for j in (0, 1):
        m = x + 78 + j * 152; g = y + 158
        a.path(f"M{m - 62} {g + 2}H{m + 62}", LINE, sw=4)
        if k == 0: a.rect(m - 34, g - (76 if j == 0 else 54), 68, 54, BLUE, 2)
        if k == 1: a.rect(m - 40, g - 34, 80, 34, BLUE, 2); a.rect(m - 14, g - (98 if j == 0 else 92), 28, 54 if j == 0 else 66, AMBER, 2)
        if k == 2: a.rect(m - 34, g - 22, 68, 22, BLUE, 2); a.raw(f'<rect x="{m - 1 if j == 0 else m - 11}" y="{g - 98}" width="{2 if j == 0 else 22}" height="78" fill="#f59e0b" stroke="#b45309" stroke-width="{1 if j == 0 else 3}"/>')
        if k == 3 and j == 0: a.poly([(m - 12, g), (m + 12, g), (m + 12, g - 66), (m + 52, g - 66), (m + 52, g - 88), (m - 52, g - 88), (m - 52, g - 66), (m - 12, g - 66)], BLUE)
        if k == 3 and j == 1: a.poly([(m - 12, g), (m + 12, g), (m + 12, g - 32), (m + 52, g - 72), (m + 52, g - 88), (m - 52, g - 88), (m - 52, g - 72), (m - 12, g - 32)], BLUE)
        (a.tick if j else a.cross)(m - 46, y + 28, 15)
a.save("four-checks.svg")

a = Art("Overhangs and supports")
for k, (name, sub) in enumerate((("Slopes: 45°", "prints well"), ("Flat arms", "they droop"), ("Flat arms", "with supports"))):
    x = 8 + k * 212; m = x + 100
    a.rect(x, 50, 200, 370, ("#ffffff", "#94a3b8"), 10, 2); a.path(f"M{m - 86} 302H{m + 86}", LINE, sw=4)
    if k == 0: a.poly([(m - 14, 300), (m + 14, 300), (m + 14, 214), (m + 76, 152), (m + 76, 124), (m - 76, 124), (m - 76, 152), (m - 14, 214)], BLUE)
    if k == 1: a.path(f"M{m - 14} 300H{m + 14}V166C{m + 40} 168 {m + 62} 196 {m + 78} 200C{m + 82} 160 {m + 74} 128 {m + 66} 124H{m - 66}C{m - 74} 128 {m - 82} 160 {m - 78} 200C{m - 62} 196 {m - 40} 168 {m - 14} 166Z", BLUE[1], BLUE[0])
    if k == 2:
        a.poly([(m - 14, 300), (m + 14, 300), (m + 14, 156), (m + 76, 156), (m + 76, 124), (m - 76, 124), (m - 76, 156), (m - 14, 156)], BLUE)
        for s in (-1, 1):
            a.path("".join(f"M{m + s * v} 300V160" for v in (30, 46, 62)) + "".join(f"M{m + s * 26} {y}H{m + s * 66}" for y in (190, 226, 262)), "#b45309", sw=3)
    (a.cross if k == 1 else a.tick)(x + 28, 80, 16)
    a.text(m, 352, name, 22, True); a.text(m, 384, sub, 21)
a.save("overhangs.svg")

a = Art("A ball as an STL file")
a.defs.append('<radialGradient id="ball" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#d0ebff"/><stop offset="1" stop-color="#1c7ed6"/></radialGradient>')
a.raw('<circle cx="160" cy="210" r="124" fill="url(#ball)" stroke="#0b3a66" stroke-width="3"/>')
R, cx, cy, rows, cols = 124, 480, 210, 8, 14


def ball(i, j):
    v, u = math.pi * i / rows, 2 * math.pi * j / cols
    x, y, z = math.sin(v) * math.cos(u), math.sin(v) * math.sin(u), math.cos(v)
    tilt = 0.45
    return x, y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)


for i in range(rows):
    for j in range(cols):
        q = [ball(i, j), ball(i + 1, j), ball(i + 1, j + 1), ball(i, j + 1)]
        for tri in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
            u, v = [tri[1][n] - tri[0][n] for n in range(3)], [tri[2][n] - tri[0][n] for n in range(3)]
            n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]); size = math.hypot(*n)
            if size < 1e-9: continue
            mid = [sum(p[m] for p in tri) for m in range(3)]
            if sum(n[m] * mid[m] for m in range(3)) < 0: n = tuple(-m for m in n)
            if n[1] / size > 0.02: continue      # it faces away from us
            light = max(0, (-0.45 * n[0] - 0.6 * n[1] + 0.65 * n[2]) / size)
            col = "#%02x%02x%02x" % tuple(round(lo + (hi - lo) * light) for lo, hi in zip((24, 100, 171), (208, 235, 255)))
            a.poly([(cx + p[0] * R, cy - p[2] * R) for p in tri], (col, "#0b3a66"), 1.5)
a.text(160, 382, "The shape you see", 23, True); a.text(480, 382, "Triangles in the STL file", 23, True)
a.save("stl-triangles.svg")

a = Art("Infill: how full the inside is")
for k, pc in enumerate((0, 15, 100)):
    x = 8 + k * 212
    a.rect(x, 70, 200, 320, ("#ffffff", "#94a3b8"), 10, 2)
    a.rect(x + 28, 120, 144, 144, ("#ffffff" if pc < 100 else "#4dabf7", "#1864ab"), 2, 11)
    if pc == 15:
        a.defs.append(f'<clipPath id="in"><rect x="{x + 34}" y="126" width="132" height="132"/></clipPath>')
        a.raw('<g clip-path="url(#in)">' + "".join(f'<path d="M{x + 34 + d} 126l132 132M{x + 166 - d} 126l-132 132" stroke="#4dabf7" stroke-width="4"/>' for d in range(-132, 133, 33)) + "</g>")
    a.text(x + 100, 318, f"{pc}%", 28, True); a.text(x + 100, 352, ("empty inside", "a light grid", "solid")[k], 21)
a.save("infill.svg")

a = Art("The first layer, from above")
for k, name in enumerate(("Good", "Bad")):
    x = 8 + k * 316
    a.rect(x, 40, 308, 380, ("#ffffff", "#94a3b8"), 10, 2); a.rect(x + 34, 96, 240, 220, ("#334155", "#0f172a"), 4)
    ys = [118 + i * 16 for i in range(12)] if k == 0 else [120, 146, 172, 224, 250, 276, 296]
    for i, y in enumerate(ys):
        d = f"M{x + 54} {y}H{x + 254}" if k == 0 or i != 3 else f"M{x + 54} {y}H{x + 120}C{x + 160} {y} {x + 150} {y - 46} {x + 186} {y - 34}S{x + 220} {y + 20} {x + 262} {y - 20}"
        a.path(d, "#74c0fc" if k == 0 or i != 3 else "#ff8787", sw=15 if k == 0 else 9)
    (a.cross if k else a.tick)(x + 34, 70, 16); a.text(x + 154, 78, name, 24, True)
    a.text(x + 154, 354, ("The lines touch", "Gaps, and one line", )[k], 22); a.text(x + 154, 384, ("and stick to the bed", "has come loose")[k], 22)
a.save("first-layer.svg")


# ---------- The section pictures (480 x 340) ----------
class Small(Art):
    size = (480, 340)


course = Course("cad-course")
s = Small("A line, a flat square and a solid cube, with arrows between them")
s.circle(36, 170, 6, ("#e03131", "#7f1d1d"), 2); s.line("M36 170H112", arrow=False, stroke="#1864ab"); s.circle(112, 170, 6, ("#e03131", "#7f1d1d"), 2)
s.line("M134 170H168"); s.rect(184, 126, 88, 88, ("#74c0fc", "#0b3a66"), 0); s.line("M288 170H322")
s.eye(398, 232, 72); s.block(0, 0, 0, 1, 1, 1)
for x, t in ((74, "1D"), (228, "2D"), (398, "3D")): s.text(x, 292, t, 28, True)
course.add(1, "section-1-flat-or-solid.svg", s)
s = Small("A phone stand from the side: a blue base, a yellow back that leans, and a green lip. A phone rests on it")
s.side_stand(206, 312, 2.05, phone=True)
course.add(2, "section-2-phone-stand.svg", s)
s = Small("A key ring tag with the name SAM, a hexagon pencil pot and a yellow medal with a star")
s.rect(26, 52, 196, 76, ("#4dabf7", "#0b3a66"), 12); s.circle(54, 90, 11, WHITE); s.text(142, 104, "SAM", 40, True, fill="#ffffff")
s.circle(132, 238, 72, ("#ffd43b", "#7a5200")); s.circle(132, 184, 7, WHITE)
s.poly([(132 + (40 if i % 2 == 0 else 17) * math.sin(i * math.pi / 5), 248 - (40 if i % 2 == 0 else 17) * math.cos(i * math.pi / 5)) for i in range(10)], ("#ff8787", "#7f1d1d"))
for x1, c in ((286, "#0c8599"), (330, "#3bc9db"), (400, "#0c8599")): s.poly([(x1, 150 if x1 == 330 else 128 if x1 == 286 else 150), (x1 + (44 if x1 != 330 else 70), 150 if x1 != 400 else 128), (x1 + (44 if x1 != 330 else 70), 306 if x1 != 400 else 284), (x1, 306 if x1 != 286 else 284)], (c, "#083344"))
s.poly([(286, 128), (330, 106), (400, 106), (444, 128), (400, 150), (330, 150)], ("#c5f6fa", "#083344")); s.poly([(300, 128), (336, 113), (394, 113), (430, 128), (394, 143), (336, 143)], ("#164e63", "#083344"), 2)
for x, y, c in ((330, 24, "#f59e0b"), (366, 14, "#e03131"), (398, 34, "#2f9e44")): s.poly([(x - 8, 132), (x - 8, y + 20), (x, y), (x + 8, y + 20), (x + 8, 132)], (c, INK), 2)
course.add(3, "section-3-small-projects.svg", s)
s = Small("A 3D printer builds a blue object, one layer on top of another")
s.rect(70, 296, 340, 24, GREY, 4); s.rect(84, 56, 20, 240, GREY, 3); s.rect(376, 56, 20, 240, GREY, 3); s.rect(70, 40, 340, 20, GREY, 4); s.rect(104, 98, 272, 12, ("#cbd5e1", "#475569"), 2)
s.rect(214, 82, 54, 54, ("#64748b", "#334155"), 4); s.poly([(226, 136), (256, 136), (241, 160)], ("#fb923c", "#9a3412"))
for i in range(12): s.rect(150 if i < 4 else 196, 284 - i * 11, 180 if i < 4 else 90, 10, ("#74c0fc", "#1864ab") if i < 11 else ("#ffd43b", "#b45309"), 3, 1.5)
course.add(4, "section-4-screen-to-printer.svg", s)
course.patch()
