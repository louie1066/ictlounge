"""decorate-a-christmas-tree diagrams (v143). Writes images/decorate-a-christmas-tree*.svg and scripts/xmastree_alts.json.
Diagram steps (see rows_xmastree.py): 3 fluff, 5 check lights for damage, 9 wind the lights, 10 join strings, 11 dark patches, 13 hook a bauble, 14 big baubles first, 17 topper, 20 finished tree in a dim room. 0 = main."""
import sys
import math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from xmaslib import *  # noqa

W = writer("decorate-a-christmas-tree")
res = {}


def zig(tree, y0, y1, n, spread=0.82, first=1):
    """Zig-zag points down the front of the tree from y0 to y1: x alternates left/right across the tree."""
    pts = []
    for i in range(n):
        y = y0 + (y1 - y0) * i / (n - 1)
        pts.append((tree.cx + (first if i % 2 == 0 else -first) * tree.hw(y) * spread * (1 if i else 0), y))
    return pts


# ---- 0 main: the finished tree, parts in the order they go on -------------------------------------------------
t = Tree(262, 50, 196, 224)
b = [t.svg(), stand(262, 246, 56), skirt(262, 268, 180, 24)]
pts = zig(t, 74, 226, 7, 0.9)
b.append(string(pts, 2))
for y0 in (122, 168, 212):
    h = t.hw(y0) * 0.85
    b.append(P(f"M{262 - h:.1f} {y0} Q262 {y0 + 24} {262 + h:.1f} {y0}", "none", "#92400e", 7) + P(f"M{262 - h:.1f} {y0} Q262 {y0 + 24} {262 + h:.1f} {y0}", "none", "#fbbf24", 4.5))
for x, y, r, c in [(240, 140, 9, "red"), (288, 150, 9, "blue"), (240, 184, 10, "gold"), (300, 190, 10, "red"), (216, 214, 10, "blue"), (268, 214, 10, "gold"), (322, 224, 10, "red")]:
    b.append(bauble(x, y, r, c, cap=False))
b.append(star(262, 32, 19))
b += [present(366, 250, 44, 34, "#3b82f6"), present(418, 258, 34, 26, "#a855f7"), present(98, 254, 44, 30, "#16a34a", "#fca5a5")]
b += [lab(pts[1][0], pts[1][1], 120, 74, ["1  Lights first"], "end", INK, 14),
      lab(t.cx + t.hw(122) * .95, 122, 380, 112, ["2  Garland", "or ribbon"], "start", INK, 14),
      lab(240, 184, 132, 178, ["3  Baubles:", "big to small"], "end", INK, 14),
      lab(281, 32, 334, 36, ["4  Topper last"], "start", INK, 14),
      lab(182, 270, 118, 232, ["5  Tree skirt"], "end", INK, 14)]
res[0] = W(0, "Decorate a Christmas tree", "A green Christmas tree with warm lights zig-zagging down it, gold garland swags, red, blue and gold baubles, a star on top and a red tree skirt at the base, with presents beside it. Labels give the order: 1 lights, 2 garland or ribbon, 3 baubles from big to small, 4 topper, 5 tree skirt.", b)

# ---- 3 fluff the branches ----------------------------------------------------------------------------------
def folded_tree(cx, top, h):
    """A tree as it comes out of the box: every branch folded down against the pole."""
    o = L(cx, top, cx, top + h, BROWN_S, 11) + L(cx, top, cx, top + h, BROWN, 7)
    y = top + 14
    while y < top + h - 18:
        spread = 10 + (y - top) * 0.07
        for sgn in (-1, 1):
            o += L(cx, y, cx + sgn * spread, y + 46, LEAF_S, 10) + L(cx, y, cx + sgn * spread, y + 46, LEAF, 6.5)
        y += 15
    return o


full = Tree(392, 86, 146, 190)
b = [R(14, 48, 236, 238, "#f8fafc", "#cbd5e1", 2, 12), R(268, 48, 238, 238, "#f0fdf4", "#86efac", 2, 12),
     folded_tree(132, 98, 132), stand(132, 234, 46), full.svg(), stand(392, 236, 56),
     T(132, 72, "Branches folded down", 14, "middle", True, MUTE), T(392, 72, "Fluffed out", 15, "middle", True, GREEN),
     T(392, 279, "Branches and tips spread out", 13, "middle", False, MUTE), T(132, 279, "Looks thin and bare", 13, "middle", False, MUTE),
     arrow(214, 166, 262, 166, TEAL, 4.5)]
res[3] = W(3, "Fluff out the branches", "Two trees side by side. On the left a tree as it comes out of the box, with every branch folded down against the pole so it looks thin and bare. On the right the same tree fluffed out, with the branches and tips pulled apart so it looks full. An arrow between them shows the change.", b)

# ---- 9 wind the lights down the tree -----------------------------------------------------------------------
t = Tree(116, 54, 196, 190)
pts = zig(t, 70, 232, 8, 0.9)
end_pt = pts[-1]
plug = (R(206, 236, 26, 15, "#1f2937", "#0f172a", 1.5, 3) + L(232, 240, 241, 240, "#475569", 3) + L(232, 247, 241, 247, "#475569", 3))
b = [t.svg(), stand(116, 252, 56), string(pts, 2), P(f"M{end_pt[0]:.1f} {end_pt[1]:.1f} Q{end_pt[0] + 30:.1f} {end_pt[1] + 18:.1f} 206 244", "none", "#1f2937", 1.8), plug,
     T(150, 72, "Start at the top with the end", 13, "start", True, INK), T(150, 89, "furthest from the plug", 13, "start", True, INK)]
needles = "".join(L(344 + i * 24, 150 - i * 7.6, 344 + i * 24 + 22 * math.cos(math.radians(a)), 150 - i * 7.6 + 22 * math.sin(math.radians(a)), LEAF, 6)
                  for i in range(6) for a in (-70, -40, 40, 70))
inner = (needles + L(336, 154, 486, 112, BROWN_S, 13) + L(336, 154, 486, 112, BROWN, 9)
         + P("M338 100 C380 92 440 92 478 100 C494 106 494 116 478 122 C440 134 380 140 338 134", "none", "#111827", 2.6)
         + "".join(bulb(x, y, 6.5) for x, y in [(364, 95), (400, 92), (434, 93), (456, 100), (456, 122), (434, 130), (400, 135), (364, 137)]))
b += [zoom_ring(410, 142, 76, inner, "Weave along each branch"), lab(222, 246, 262, 276, ["Plug end finishes at the bottom,", "by the socket"], "start", INK, 13)]
res[9] = W(9, "Wind the lights down the tree", "A Christmas tree with a string of warm lights zig-zagging down from the top to the bottom, with the plug end resting by the base. A note says to start at the top with the end furthest from the plug. A magnified circle shows the wire weaving along one branch from the trunk to the tip and back.", b)

# ---- 13 hook a bauble onto a branch ---------------------------------------------------------------------------
sy = lambda x: 120 + (x - 24) * 0.09                       # centre line of the branch
needles = "".join(L(x, sy(x), x + 16, sy(x) + sg * 26, LEAF_S, 8) + L(x, sy(x), x + 16, sy(x) + sg * 26, LEAF, 5) for x in range(60, 292, 22) for sg in (-1, 1))
branch = P(f"M24 {sy(24) - 10} L300 {sy(300) - 3} L300 {sy(300) + 3} L24 {sy(24) + 10}Z", BROWN, BROWN_S, 2.5)
hx = 112
b = [needles, branch,
     P(f"M{hx} 188 L{hx} {sy(hx) - 18} C{hx} {sy(hx) - 36} {hx - 20} {sy(hx) - 36} {hx - 20} {sy(hx) - 14}", "none", "#334155", 4),
     bauble(hx, 214, 26, "red", cap=True),
     lab(hx - 20, sy(hx) - 30, 196, 56, ["Hang it on a thick, sturdy", "part of the branch"], "middle", INK, 13),
     L(262, sy(262) + 3, 262, 196, "#334155", 2.5), bauble(262, 222, 17, "blue", cap=True),
     L(286, 194, 238, 250, RED, 5), L(238, 194, 286, 250, RED, 5), T(206, 280, "Not on the thin tip: it bends", 13, "middle", True, RED)]
inner = (circle(415, 224, 66, "#ef4444", "#991b1b", 3) + E(396, 198, 18, 12, "#ffffff", "none", 0, -35, .6) + R(399, 152, 32, 11, "#fbbf24", "#92400e", 2, 2)
         + circle(415, 142, 11, "none", "#92400e", 4) + P("M415 60 L415 134 C415 156 395 156 395 136", "none", "#334155", 5))
b.append(zoom_ring(415, 146, 74, inner, "Hook through the loop"))
res[13] = W(13, "Hang a bauble on a branch", "A red bauble hanging from a metal hook over the thick, sturdy part of a tree branch. A second blue bauble on the thin tip of the branch is crossed out in red because the tip bends. A magnified circle shows the hook passing through the loop on top of a bauble.", b)

# ---- 14 hang the biggest baubles first, evenly spread --------------------------------------------------------------
t = Tree(135, 48, 226, 214)
big = [(135, 100, "red"), (112, 142, "gold"), (160, 142, "red"), (92, 186, "red"), (136, 184, "gold"), (180, 186, "red"), (78, 232, "gold"), (118, 236, "red"), (158, 236, "gold"), (194, 232, "red")]
b = [t.svg(), stand(135, 262, 60)] + [bauble(x, y, 13, c, cap=False) for x, y, c in big]
cx, cy, R0 = 392, 172, 78
rings = [(18, [30, 210]), (40, [100, 190, 300]), (60, [10, 75, 150, 250, 330])]
cols = ["red", "gold", "blue", "red", "gold"]
top_view = circle(cx, cy, R0, LEAF, LEAF_S, 3) + circle(cx, cy, 50, "none", LEAF_D, 2) + circle(cx, cy, 29, "none", LEAF_D, 2) + circle(cx, cy, 6, BROWN, BROWN_S, 2)
k = 0
for r_, angs in rings:
    for a in angs:
        top_view += bauble(cx + r_ * math.cos(math.radians(a)), cy + r_ * math.sin(math.radians(a)), 10, cols[k % 5], cap=False)
        k += 1
b += [top_view, T(cx, 60, "Some near the trunk,", 14, "middle", True, INK), T(cx, 77, "some near the tips", 14, "middle", True, INK),
      T(cx, 276, "The tree seen from above", 13, "middle", True, TEAL)]
res[14] = W(14, "Hang the biggest baubles first", "On the left, a Christmas tree with ten large red and gold baubles spread evenly from top to bottom. On the right, the same tree seen from above as circles, with baubles placed near the trunk, in the middle and near the branch tips, so some sit deep inside the tree and some at the edge.", b)

# ---- 17 fit the topper last ----------------------------------------------------------------------------------------
t = Tree(335, 120, 150, 170)
b = [L(0, 286, 520, 286, "#78716c", 3), step_ladder(46, 286, 152, 96), t.svg(), stand(335, 262, 48),
     P("M335 122 L335 92", "none", LEAF_D, 5),
     star(335, 42, 22), P("M321 62 L349 62 L354 84 L316 84Z", "#fbbf24", "#92400e", 2.2),
     arrow(388, 48, 388, 96, TEAL, 4), T(404, 58, "Slide it down", 14, "start", True, TEAL), T(404, 75, "onto the top", 14, "start", True, TEAL), T(404, 92, "branch", 14, "start", True, TEAL),
     lab(94, 130, 120, 78, ["Sturdy steps on a flat", "floor, with someone", "holding them"], "middle", INK, 13)]
b += [bauble(322, 176, 9, "red", cap=False), bauble(356, 200, 9, "gold", cap=False), bauble(310, 228, 9, "blue", cap=False), bauble(366, 240, 9, "red", cap=False)]
res[17] = W(17, "Fit the topper last", "The top of a Christmas tree with a gold star topper held just above the thin top branch, and an arrow showing it slides down onto that branch. A step ladder stands on a flat floor beside the tree, with a note that someone should hold the steps.", b)

# ---- 5 check each string of lights for damage ---------------------------------------------------------------------
def cross_badge(x, y):
    return circle(x, y, 13, RED, "#ffffff", 2) + L(x - 5, y - 5, x + 5, y + 5, "#ffffff", 3.5) + L(x + 5, y - 5, x - 5, y + 5, "#ffffff", 3.5)


CARD_BG = "#f8fafc"
c1, c2, c3 = 94, 260, 426
holder = (L(c1, 168, c1, 196, "#111827", 5) + circle(c1, 106, 25, WARM, WARM_S, 2.5) + E(c1 - 8, 96, 7, 5, "#ffffff", "none", 0, -30, .7)
          + R(c1 - 19, 128, 38, 40, "#94a3b8", "#475569", 2.5, 5) + L(c1 - 19, 140, c1 + 19, 140, "#64748b", 2) + L(c1 - 19, 152, c1 + 19, 152, "#64748b", 2)
          + P(f"M{c1 - 6} 128 L{c1 + 4} 140 L{c1 - 4} 150 L{c1 + 6} 160 L{c1 - 2} 168", "none", "#111827", 3)
          + poly([(c1 + 12, 128), (c1 + 21, 128), (c1 + 21, 138)], CARD_BG, "none", 0))
wire = (L(c2 - 58, 150, c2 - 14, 150, "#111827", 11) + L(c2 + 14, 150, c2 + 58, 150, "#111827", 11)
        + P(f"M{c2 - 14} 144 L{c2 - 8} 150 L{c2 - 14} 156", CARD_BG, "none", 0) + "".join(
            P(f"M{c2 - 16} {150 + dy} Q{c2} {150 + dy * 2.6} {c2 + 16} {150 + dy * 0.6}", "none", col, 2.6)
            for dy, col in [(-4, "#c2410c"), (-2, "#ea580c"), (0, "#b45309"), (2, "#ea580c"), (4, "#c2410c")])
        + L(c2 - 58, 150, c2 - 14, 150, "#475569", 2) * 0)
plug = (L(c3, 96, c3, 122, "#111827", 5) + R(c3 - 27, 122, 54, 54, "#e2e8f0", "#475569", 2.5, 8) + R(c3 - 17, 176, 8, 24, "#94a3b8", "#475569", 1.5, 1)
        + f'<g transform="rotate(24 {c3 + 13} 176)">' + R(c3 + 9, 176, 8, 24, "#94a3b8", "#475569", 1.5, 1) + "</g>"
        + P(f"M{c3 - 12} 122 L{c3 - 2} 138 L{c3 - 10} 150 L{c3 + 4} 164 L{c3 - 4} 176", "none", "#111827", 3))
b = [R(14, 50, 160, 214, CARD_BG, "#cbd5e1", 2, 12), R(180, 50, 160, 214, CARD_BG, "#cbd5e1", 2, 12), R(346, 50, 160, 214, CARD_BG, "#cbd5e1", 2, 12),
     holder, wire, plug, cross_badge(c1 + 54, 72), cross_badge(c2 + 54, 72), cross_badge(c3 + 54, 72)]
for cx_, l1, l2 in [(c1, "Cracked", "bulb holder"), (c2, "Bare or", "frayed wire"), (c3, "Damaged", "plug")]:
    b += [T(cx_, 228, l1, 14, "middle", True, INK), T(cx_, 245, l2, 14, "middle", True, INK)]
b.append(T(260, 286, "If you see any of these: do not use the string. Throw it away.", 14, "middle", True, RED))
res[5] = W(5, "Check the lights for damage", "Three cards showing damage to look for on a string of lights, each marked with a red cross. A bulb holder with a crack and a chipped corner, a wire with torn insulation and bare copper strands showing, and a plug with a cracked body and a bent pin. A note says that if you see any of these you should not use the string and should throw it away.", b)

# ---- 10 join strings of lights (only if the box says you can) -------------------------------------------------------------
sock = R(14, 70, 36, 52, "#f1f5f9", "#475569", 2.5, 6) + circle(32, 88, 4, "#1f2937") + circle(32, 104, 4, "#1f2937")
plugA = R(54, 86, 26, 22, "#1f2937", "#0f172a", 2, 4) + L(50, 91, 56, 91, "#cbd5e1", 3) + L(50, 103, 56, 103, "#cbd5e1", 3)
wireA = L(80, 97, 238, 97, "#1f2937", 2.5) + "".join(bulb(x, 107, 5.5) for x in range(98, 238, 28))
endsock = R(238, 83, 34, 28, "#334155", "#0f172a", 2.5, 6) + R(262, 90, 8, 5, "#e2e8f0", "none", 0) + R(262, 99, 8, 5, "#e2e8f0", "none", 0)
plugB = R(268, 86, 26, 22, "#1f2937", "#0f172a", 2, 4)
wireB = L(294, 97, 506, 97, "#1f2937", 2.5) + "".join(bulb(x, 107, 5.5) for x in range(312, 506, 28))
inner = (R(188, 170, 62, 70, "#334155", "#0f172a", 3, 10) + R(228, 184, 20, 8, "#e2e8f0", "none", 0, 2) + R(228, 208, 20, 8, "#e2e8f0", "none", 0, 2)
         + R(286, 172, 56, 66, "#1f2937", "#0f172a", 3, 10) + R(252, 185, 36, 6, "#cbd5e1", "#64748b", 1.5, 1) + R(252, 209, 36, 6, "#cbd5e1", "#64748b", 1.5, 1)
         + arrow(330, 160, 296, 160, TEAL, 4))
b = [sock, plugA, wireA, endsock, plugB, wireB, zoom_ring(262, 198, 68, inner, "Push the plug in the socket on the end"),
     T(14, 172, "Only if the box", 14, "start", True, TEAL), T(14, 190, "says you can join", 14, "start", True, TEAL), T(14, 208, "strings together", 14, "start", True, TEAL),
     T(346, 172, "Never join more", 14, "start", True, RED), T(346, 190, "strings than the", 14, "start", True, RED), T(346, 208, "box allows", 14, "start", True, RED)]
res[10] = W(10, "Joining strings of lights", "A plug in a wall socket feeds a first string of lights, which ends in a small socket. A second string's plug is joined into that socket, and a magnified circle shows the plug being pushed into the socket on the end. Notes say to join strings only if the box says you can, and never to join more strings than the box allows.", b)

# ---- 11 find the dark patches (the squint test) -------------------------------------------------------------------------------
PANEL = "#0b1226"
t = Tree(330, 62, 212, 196, dim=True)
pts = zig(t, 78, 250, 9, 0.9)
patches = []
for i in (2, 6):                                          # dark patches sit part way along two of the wire runs
    (xa, ya), (xb, yb) = pts[i], pts[i + 1]
    patches.append((xa + (xb - xa) * 0.5, ya + (yb - ya) * 0.5))
cols = ["#fde047", "#f87171", "#60a5fa", "#4ade80"]
wire_ = P("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", "#020617", 1.8)
lights = ""
k = 0
for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
    for j in range(5):
        x, y = xa + (xb - xa) * j / 5, ya + (yb - ya) * j / 5
        if any(math.hypot(x - px, y - py) < 36 for px, py in patches):
            continue
        lights += glow(x, y, cols[k % 4], 4.2); k += 1
b = [R(150, 46, 356, 246, PANEL, "#1e293b", 2, 14), t.svg(), stand(330, 258, 56), wire_, lights]
for (px, py), tx, ty, anc in [(patches[0], 446, 118, "start"), (patches[1], 158, 150, "start")]:
    b.append(E(px, py, 32, 26, "none", "#fbbf24", 2.5) .replace("<ellipse", '<ellipse stroke-dasharray="6 4"', 1))
b += [T(420, 118, "Dark patch", 13, "start", True, "#fbbf24"), L(patches[0][0] + 32, patches[0][1], 414, 114, "#fbbf24", 1.6),
      T(158, 118, "Dark patch", 13, "start", True, "#fbbf24"), L(patches[1][0] - 32, patches[1][1], 218, 122, "#fbbf24", 1.6)]
eye = (P("M30 152 Q70 124 110 152 Q70 172 30 152Z", "#ffffff", INK, 3) + circle(70, 151, 10, INK) + circle(66, 147, 3, "#ffffff")
       + L(44, 141, 38, 131, INK, 3) + L(70, 134, 70, 122, INK, 3) + L(96, 141, 102, 131, INK, 3))
b += [eye, T(70, 196, "Step back and", 14, "middle", True, INK), T(70, 213, "squint your eyes", 14, "middle", True, INK),
      T(70, 252, "Add more lights", 14, "middle", True, "#b45309"), T(70, 269, "to the dark patches", 14, "middle", True, "#b45309")]
res[11] = W(11, "Find the dark patches", "A pair of squinting eyes on the left and a dim tree on the right with its lights switched on. Most of the tree glows with small coloured lights, but two oval areas are marked with dashed amber outlines as dark patches where there are no bulbs. Notes say to step back, squint, and add more light to the dark patches.", b)

# ---- 20 the finished tree in a dim room, lights twinkling ------------------------------------------------------------------
t = Tree(262, 88, 172, 176, dim=True)
clip = '<clipPath id="xm-room"><rect x="10" y="46" width="500" height="246" rx="14"/></clipPath>'
pts = zig(t, 108, 238, 9, 0.92)
cols = ["#fde047", "#f87171", "#60a5fa", "#4ade80", "#fbbf24"]
lights = ""
k = 0
for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
    for j in range(3):
        lights += glow(xa + (xb - xa) * j / 3, ya + (yb - ya) * j / 3, cols[k % 5], 4.2); k += 1
spark = "".join(sparkle(x, y, r) for x, y, r in [(236, 122, 8), (296, 150, 7), (214, 176, 9), (318, 204, 8), (240, 226, 7), (276, 104, 6), (204, 214, 6), (330, 170, 6), (292, 120, 10)])
room = (R(10, 46, 500, 246, "#0b1226", "none", 0) + R(10, 262, 500, 30, "#111827", "none", 0) + L(10, 262, 510, 262, "#1e293b", 2)
        + R(34, 78, 88, 100, "#14284b", "#334155", 4, 3) + L(78, 78, 78, 178, "#334155", 3) + L(34, 128, 122, 128, "#334155", 3)
        + circle(100, 104, 11, "#fef9c3") + circle(104, 100, 9, "#14284b") + circle(52, 96, 1.6, "#e2e8f0") + circle(60, 150, 1.6, "#e2e8f0") + circle(106, 154, 1.6, "#e2e8f0")
        + R(380, 226, 124, 38, "#1f2a44", "#0f172a", 2, 8) + R(386, 192, 112, 40, "#24304f", "#0f172a", 2, 10) + R(372, 212, 18, 52, "#1f2a44", "#0f172a", 2, 8) + R(496, 212, 18, 52, "#1f2a44", "#0f172a", 2, 8)
        + E(262, 266, 160, 16, "#fde047", "none", 0, 0, .14) + E(262, 266, 100, 9, "#fde047", "none", 0, 0, .16))
b = [clip, '<g clip-path="url(#xm-room)">' + room + t.svg() + stand(262, 246, 56) + skirt(262, 268, 150, 20),
     P("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts), "none", "#020617", 1.8), lights,
     circle(262, 80, 34, "#fde68a", "none", 0, .16) + circle(262, 80, 24, "#fde68a", "none", 0, .28) + star(262, 80, 16, "#fde68a", "#f59e0b", 2), spark,
     present(150, 248, 40, 30, "#1d4ed8", "#fde047") + present(336, 252, 34, 26, "#7e22ce", "#fca5a5"),
     "</g>"]
res[20] = W(20, "The finished tree, lights twinkling", "The finished Christmas tree in a dim living room at night. The tree is covered in warm, red, blue and green lights that glow and twinkle, with a glowing star on top and presents on the floor. A window with a moon and the outline of a sofa can be seen in the dark room.", b)

save_alts("xmastree_alts.json", res)
