"""Re-glue-a-chair-joint diagrams (v118). Writes images/re-glue-chair-joint*.svg and scripts/chairjoint_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from furnlib import *

W = writer("re-glue-chair-joint")
res = {}
TEN = "#f1d9b0"


def rung_joint(cx, cy, apart=0, glue=False, lumps=False, marks=False):
    """Chair leg (vertical) with a rung joining it from the right through a peg-shaped end (tenon)."""
    o = wood(cx - 30, 50, 60, 220, 3)
    if apart:
        o += R(cx, cy - 11, 30, 22, "#4a2a0a", "#2a1505", 2, 2)
    o += wood(cx + 30 + apart, cy - 22, 170, 44, 3)
    if apart:
        o += R(cx + apart - 8, cy - 11, 38, 22, TEN, "#7c4a14", 2, 2)
    else:
        o += f'<rect x="{cx}" y="{cy-11}" width="30" height="22" fill="none" stroke="#7c4a14" stroke-width="1.5" stroke-dasharray="4 3"/>'
    if glue:
        o += R(cx + apart - 6, cy - 11, 34, 22, "#fde68a", "#ca8a04", 1.5, 3, 0.9) if False else R(cx + apart - 2, cy - 14, 6, 28, "#fde68a", "#ca8a04", 1.5, 3)
    if lumps:
        o += "".join(f'<ellipse cx="{cx + apart + 6 + i * 11}" cy="{cy - 4 + (i % 2) * 8}" rx="5" ry="3.5" fill="#fde68a" stroke="#ca8a04" stroke-width="1.2"/>' for i in range(3) if False)
    if marks:
        o += L(cx + 20, cy - 40, cx + 20 + apart, cy - 40 + 0, RED, 0) if False else f'<line x1="{cx + 10}" y1="{cy - 22}" x2="{cx + 10}" y2="{cy - 40}" stroke="{RED}" stroke-width="4"/>'
    return o


# 1 find loose joint (chair side)
b = [R(20, 258, 480, 10, "#a8a29e", "#78716c", 1.5, 2), chair_side(250, 258, 1.05), ring(205, 214, 28, RED), ring(312, 200, 28, TEAL) if False else "",
     arrow(150, 96, 205, 96, TEAL, 4) if False else "", curve_arrow(250, 110, 40, -160, -20, TEAL, 3) if False else "",
     lab(205, 214, 110, 166, ["Rung loose in", "the leg"], "end", color=RED) if False else lab(177, 214, 60, 168, ["Rung loose in", "the leg"], "middle", color=RED),
     T(260, 286, "Rock each joint with your hand to find the loose one", 14, "middle", True, INK)]
res[1] = W(1, "Find the loose joint", "A side view of a wooden chair with a red ring around a loose joint where the rung meets a leg.", b)

# 2 mark
b = [rung_joint(150, 160, 0, marks=True), L(160, 118, 160, 138, RED, 4) if False else "",
     lab(160, 138, 290, 90, ["Pencil line across", "leg and rung"], "start", color=RED), pencil(345, 190, -35),
     T(260, 286, "Matching marks show how the parts line up again", 14, "middle", True, INK)]
b.insert(1, L(150, 128, 150, 192, RED, 3) if False else "")
res[2] = W(2, "Mark how it fits", "A chair leg with a rung joined to it, with a pencil line drawn across both so the parts can be lined up again.", b)

# 3 pull apart
b = [rung_joint(130, 160, 40), arrow(340, 220, 390, 220, TEAL, 4) if False else arrow(330, 120, 400, 120, TEAL, 4),
     T(370, 98, "Rock and ease apart", 14, "middle", True, TEAL),
     '<g transform="rotate(-25 360 178)">' + R(318, 186, 80, 12, "url(#gl-wood)", "#7c4a14", 1.5, 2) + R(298, 170, 36, 40, "#475569", "#1e293b", 2, 8) + '</g>',
     T(380, 262, "Rubber mallet: gentle taps", 13, "middle", True, INK), T(260, 286, "Never force it, or the wood may split", 14, "middle", True, RED)]
res[3] = W(3, "Pull the joint apart", "A chair rung being eased out of a leg with its peg-shaped end showing, an arrow for the direction to pull, and a rubber mallet for gentle taps.", b)

# 4 scrape old glue
b = [rung_joint(130, 160, 60), "".join(f'<ellipse cx="{206 + i * 0}" cy="{152 + i * 8}" rx="9" ry="5" fill="#fde68a" stroke="#ca8a04" stroke-width="1.3"/>' for i in range(3)),
     '<g transform="rotate(30 330 120)">' + R(300, 90, 70, 12, "#94a3b8", "#475569", 2, 2) + R(360, 82, 40, 28, "#475569", "#1e293b", 2, 6) + '</g>',
     lab(206, 156, 330, 214, ["Old dried glue"], "start", color=RED),
     T(260, 286, "Scrape or sand both parts back to clean wood", 14, "middle", True, INK)]
res[4] = W(4, "Scrape off old glue", "The peg-shaped end of a chair rung with patches of old dried glue and a scraper removing it, so both parts are back to clean wood.", b)

# 5 dry fit: snug vs loose
b = [L(262, 56, 262, 276, "#94a3b8", 2, "5 5"),
     '<g transform="scale(0.62) translate(-6,70)">' + rung_joint(190, 160, 0) + '</g>',
     '<g transform="scale(0.62) translate(385,70)">' + rung_joint(190, 160, 24) + '</g>',
     tick(130, 238), cross(390, 238), T(130, 54, "Snug fit: go ahead", 15, "middle", True, GREEN), T(390, 54, "Gap: do not glue yet", 15, "middle", True, RED),
     T(130, 286, "No gap, no rattle", 13, "middle", True, GREEN), T(390, 286, "Rattles or gaps", 13, "middle", True, RED)]
res[5] = W(5, "Test the fit without glue", "Left: a chair rung fitting snugly into a leg with a tick. Right: a rung with a gap at the joint and a cross, meaning do not glue it yet.", b)

# 6 glue both
b = [rung_joint(130, 150, 70, glue=True), R(130, 140, 20, 20, "none", "none") if False else "",
     glue_bottle(400, 186, 0.9), T(260, 286, "A thin, even layer on both the peg and the hole", 14, "middle", True, TEAL)]
b.insert(1, R(130, 139, 30, 22, "#fde68a", "#ca8a04", 1.5, 3, 0.9) if False else "")
res[6] = W(6, "Glue both parts", "A chair rung and leg pulled apart with a thin layer of glue shown on the peg and in the hole, beside a bottle of wood glue.", b)

# 7 clamp + square check (seat from above)
sq = [(150, 90), (370, 90), (370, 250), (150, 250)]
b = [R(150, 90, 220, 160, "none", "#a8702f", 14, 4), dashed(150, 90, 370, 250, RED, 2), dashed(370, 90, 150, 250, RED, 2),
     *[f'<circle cx="{x}" cy="{y}" r="10" fill="#c58f4a" stroke="#7c4a14" stroke-width="2"/>' for x, y in sq],
     badge(190, 130, 1), badge(332, 130, 2),
     T(60, 72, "Seat frame from above", 13, "start", True, MUTE),
     T(430, 150, "Diagonals the", 13, "middle", True, RED), T(430, 168, "same length =", 13, "middle", True, RED), T(430, 186, "chair is square", 13, "middle", True, GREEN),
     T(260, 286, "Clamp, then measure both diagonals while the glue is wet", 14, "middle", True, INK)]
res[7] = W(7, "Clamp and check it is square", "A chair seat frame seen from above with two red dashed diagonals; when they are the same length the chair is square.", b)

# 8 clamp the joint
b = [wood(70, 120, 60, 130, 3) if False else wood(130, 60, 60, 190, 3), wood(190, 120, 200, 44, 3), clamp(150, 112, 70, 56) if False else "",
     P("M120 110 L120 100 L270 100 L270 190 L260 190 L260 110Z", "#64748b", "#1e293b", 2), R(250, 176, 28, 8, "#94a3b8", "#334155", 1.5, 2),
     R(110, 112, 20, 8, "#94a3b8", "#334155", 1.5, 2),
     T(380, 210, "Scrap of wood", 13, "middle", True, INK) if False else "",
     lab(190, 142, 330, 206, ["A little glue squeezes", "out: wipe it off", "with a damp cloth"], "start"),
     T(260, 286, "Clamp firmly, with a scrap of wood to protect the chair", 14, "middle", True, TEAL)]
res[8] = W(8, "Clamp the joint", "A chair rung held tightly in a leg by a clamp, with a note that a little glue squeezing out should be wiped away with a damp cloth.", b)

# main
b = [R(20, 258, 480, 10, "#a8a29e", "#78716c", 1.5, 2), chair_side(260, 258, 1.2), tick(130, 200), T(130, 240, "Firm joint", 15, "middle", True, GREEN)]
res[0] = W(0, "Re-glue a loose chair joint", "A wooden chair viewed from the side with a tick, showing its joints are firm.", b)

save_alts("chairjoint_alts.json", res)
