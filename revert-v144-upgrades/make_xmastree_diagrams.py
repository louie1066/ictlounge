"""decorate-a-christmas-tree diagrams (v143). Writes images/decorate-a-christmas-tree*.svg and scripts/xmastree_alts.json.
Diagram steps (see rows_xmastree.py): 3 fluff the branches, 9 wind the lights, 13 hook a bauble, 14 big baubles first, 17 topper. 0 = main."""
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

save_alts("xmastree_alts.json", res)
