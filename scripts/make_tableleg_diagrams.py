"""Fix-a-loose-table-leg diagrams (v118). Writes images/fix-loose-table-leg*.svg and scripts/tableleg_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from furnlib import *

W = writer("fix-loose-table-leg")
res = {}

# 1 wobble test: standing table, hands pushing a corner
b = [R(20, 252, 480, 10, "#a8a29e", "#78716c", 1.5, 2), table_side(260, 252, 280, 150),
     ring(382, 140, 32, RED), arrow(210, 92, 270, 92, TEAL, 4) if False else arrow(150, 98, 205, 98, TEAL, 4), arrow(400, 98, 345, 98, TEAL, 4),
     T(100, 92, "Push on", 14, "middle", True, TEAL) if False else "",
     T(95, 76, "Push and rock", 14, "middle", True, TEAL), T(95, 94, "the table top", 14, "middle", True, TEAL),
     lab(382, 236, 440, 200, ["The leg that", "moves is the one"], "start", color=RED) if False else lab(400, 150, 430, 196, ["Loose leg"], "start", color=RED),
     T(260, 286, "Find the leg that moves at the joint", 14, "middle", True, INK)]
res[1] = W(1, "Find the loose leg", "A table standing on the floor with arrows showing it being pushed and rocked on the top, and one leg ringed in red as the loose one.", b)

# 2 upside down on blanket
b = [blanket(60, 250, 400, 18), wood(100, 200, 320, 36, 3)]
for lx in (118, 382):
    b.append(wood(lx, 88, 24, 112, 2))
b += [curve_arrow(260, 150, 80, -170, -110, TEAL, 5) if False else "", T(260, 74, "Table top is on the blanket", 14, "middle", True, INK),
      T(260, 286, "Turn it upside down on a blanket", 14, "middle", True, TEAL)]
res[2] = W(2, "Turn the table over", "A table upside down on a blanket with its top flat on the floor and its legs pointing up, so the leg joints can be reached.", b)

# 3 two kinds of fixing
bracket = (wood(60, 120, 36, 120, 2) if False else "")
left = (wood(30, 130, 40, 110, 2) + wood(30, 96, 130, 34, 3) + P("M70 130 L150 130 L150 140 L80 140 L80 214 L70 214Z", "#94a3b8", "#334155", 2)
        + '<circle cx="132" cy="135" r="4" fill="#475569"/><circle cx="76" cy="196" r="4" fill="#475569"/>')
left = (wood(60, 150, 40, 100, 2) + wood(60, 116, 140, 34, 3) + P("M100 150 L190 150 L190 160 L110 160 L110 236 L100 236Z", "#94a3b8", "#334155", 2)
        + '<circle cx="178" cy="155" r="4" fill="#475569"/><circle cx="105" cy="222" r="4" fill="#475569"/>')
b = [L(260, 56, 260, 276, "#94a3b8", 2, "5 5"), left, T(130, 84, "Bracket or bolt", 15, "middle", True, TEAL),
     leg_joint(390, 150, dowel=True).replace('width="260"', 'width="170"').replace(f'x="{390-130}"', 'x="285"') if False else wood(300, 116, 180, 34, 3) + wood(356, 150, 68, 100, 3) + R(381, 140, 18, 24, "#f1d9b0", "#7c4a14", 2, 2) + R(381, 150, 18, 22, "#f1d9b0", "#7c4a14", 2, 2),
     T(390, 84, "Glued dowel joint", 15, "middle", True, TEAL), T(130, 276, "You can see metal", 13, "middle", True, INK), T(390, 276, "Leg meets table directly", 13, "middle", True, INK)]
res[3] = W(3, "What holds the leg?", "Two views of a table leg joint. Left: a leg held by a metal bracket with screws. Right: a leg joined straight to the table top with a wooden dowel.", b)

# 4 tighten bracket
b = [wood(60, 150, 40, 100, 2), wood(60, 116, 280, 34, 3), P("M100 150 L190 150 L190 160 L110 160 L110 236 L100 236Z", "#94a3b8", "#334155", 2),
     f'<circle cx="178" cy="155" r="7" fill="#475569" stroke="#1e293b" stroke-width="2"/>', f'<circle cx="105" cy="222" r="5" fill="#475569"/>',
     screwdriver(178, 30, 0, 90) if False else "", '<g transform="rotate(-30 178 155)">' + R(173, 54, 10, 94, "#94a3b8", "#475569", 1.5, 2) + R(168, 36, 20, 24, "#ef4444", "#7f1d1d", 2, 7) + '</g>',
     curve_arrow(178, 155, 22, -130, 100, TEAL, 4), T(345, 150, "Clockwise", 14, "start", True, TEAL), T(345, 168, "until snug", 14, "start", True, TEAL),
     T(260, 286, "Snug, not forced: too much force strips the wood", 14, "middle", True, RED)]
res[4] = W(4, "Tighten the bracket screws", "A table leg held by a metal bracket with a screwdriver turning a bracket screw clockwise until it is snug.", b)

# 5 repair worn screw hole with dowel
b = [wood(80, 100, 160, 130, 3, grain=True), R(142, 100, 36, 84, "#6b3f12", "#3b2208", 2, 2),
     R(150, 120, 20, 64, "#f1d9b0", "#7c4a14", 2, 2), R(172, 112, 10, 10, "#fde68a", "none", 0, 3) if False else "",
     arrow(160, 62, 160, 96, TEAL, 4),
     R(310, 100, 150, 130, "#fffbeb", AMBER, 2.5, 8), T(385, 126, "Hole filled with", 13, "middle", True, AMBER), T(385, 144, "glued wooden", 13, "middle", True, AMBER),
     T(385, 162, "pegs or a dowel", 13, "middle", True, AMBER), T(385, 190, "Leave to dry,", 13, "middle", False, INK), T(385, 208, "then trim flush", 13, "middle", False, INK),
     T(160, 252, "Worn hole (side view)", 13, "middle", True, INK), T(260, 286, "Refit the screw into the new solid wood", 14, "middle", True, TEAL)]
res[5] = W(5, "Repair a worn screw hole", "A cross-section of wood with a worn screw hole being filled with a glued wooden dowel, with a note to let it dry and trim it flush before refitting the screw.", b)

# 6 mark with pencil
b = [wood(70, 110, 380, 34, 3), wood(228, 144, 64, 100, 3), L(260, 144, 260, 110, RED, 3), pencil(300, 54, 20) if False else "",
     L(200, 110, 200, 144 + 0, "#334155", 0), P("M244 134 L276 134", stroke="#0f172a", sw=0),
     f'<line x1="228" y1="150" x2="228" y2="132" stroke="{RED}" stroke-width="4"/><line x1="228" y1="132" x2="228" y2="132" stroke="{RED}"/>',
     L(228, 128, 228, 158, RED, 4), L(292, 128, 292, 158, RED, 4) if False else "",
     lab(228, 142, 120, 82, ["Pencil mark across", "the leg and the table"], "end", color=RED) if False else lab(228, 128, 300, 72, ["Matching pencil marks", "on leg and table"], "start", color=RED),
     pencil(330, 170, -30), T(260, 286, "Marks show how the leg goes back", 14, "middle", True, INK)]
res[6] = W(6, "Mark how it fits", "A table leg joined to the underside of a table top with a pencil line drawn across both, so the leg can be put back the same way round.", b)

# 7 pull out
b = [wood(70, 70, 380, 34, 3), wood(228, 160, 64, 100, 3), R(251, 104, 18, 56, "#f1d9b0", "#7c4a14", 2, 2),
     arrow(260, 270, 260, 285, TEAL, 0) if False else "", arrow(340, 190, 340, 235, TEAL, 4), curve_arrow(260, 210, 56, -30, 40, TEAL, 3) if False else "",
     T(400, 200, "Twist and ease", 14, "middle", True, TEAL), T(400, 218, "it out gently", 14, "middle", True, TEAL),
     T(260, 286, "If it will not move, look for a hidden bolt or bracket", 14, "middle", True, RED)]
res[7] = W(7, "Ease the leg out", "A table leg being eased out of the table top with its wooden dowel showing, with an arrow pointing down and a note to twist gently and not force it.", b)

# 8 scrape old glue
b = [wood(100, 100, 320, 40, 3), '<g transform="rotate(-15 270 100)">' + R(250, 76, 90, 14, "#94a3b8", "#475569", 2, 2) + R(320, 68, 48, 30, "#475569", "#1e293b", 2, 6) + '</g>',
     "".join(f'<ellipse cx="{150 + i * 38}" cy="102" rx="12" ry="5" fill="#fde68a" stroke="#ca8a04" stroke-width="1.5"/>' for i in range(5)),
     lab(150, 102, 100, 196, ["Old dried glue"], "start", color=RED) if False else lab(150, 102, 120, 186, ["Old dried glue"], "middle", color=RED),
     T(260, 262, "Scrape both surfaces back to clean wood", 14, "middle", True, INK), T(260, 282, "Then brush off the dust", 13, "middle", False, MUTE)]
res[8] = W(8, "Scrape off the old glue", "A flat piece of wood with patches of old dried glue and a scraper removing it, with a note to scrape both surfaces back to clean wood and brush off dust.", b)

# 9 glue both surfaces
b = [wood(80, 110, 160, 36, 3), wood(310, 110, 100, 36, 3) if False else wood(300, 160, 120, 36, 3),
     R(140, 142, 40, 6, "#fde68a", "#ca8a04", 1.5, 3), R(330, 156, 60, 6, "#fde68a", "#ca8a04", 1.5, 3),
     glue_bottle(250, 60, 0.9) if False else "", glue_bottle(400, 64, 0.95),
     T(160, 186, "Table underside", 13, "middle", True, INK), T(360, 226, "Top of leg", 13, "middle", True, INK),
     T(260, 286, "A thin, even layer on both surfaces", 14, "middle", True, TEAL)]
res[9] = W(9, "Glue both surfaces", "A bottle of wood glue above two pieces of wood, the table underside and the top of the leg, each with a thin even layer of glue on its surface.", b)

# 10 clamp
b = [wood(70, 70, 380, 34, 3), wood(228, 104, 64, 100, 3), R(251, 90, 18, 26, "#f1d9b0", "#7c4a14", 2, 2) if False else "",
     clamp(228, 84, 64, 100) if False else clamp(228, 100, 64, 90),
     R(200, 62, 120, 6, "#fde68a", "#ca8a04", 1.5, 3) if False else "",
     lab(260, 135, 420, 150, ["Scrap of wood or", "card stops dents"], "start") if False else T(404, 162, "Place a scrap of wood", 13, "middle", True, INK) if False else "",
     T(260, 262, "Clamp until a little glue squeezes out", 14, "middle", True, TEAL), T(260, 282, "Wipe it off with a damp cloth", 13, "middle", False, INK)]
res[10] = W(10, "Clamp it", "A table leg held tightly against the table top by a G-clamp, with a note to tighten until a little glue squeezes out and wipe it off with a damp cloth.", b)

# 11 corner brace
b = [wood(60, 90, 400, 32, 3), wood(60, 122, 36, 120, 3) if False else wood(150, 122, 40, 130, 3),
     P("M190 122 L270 122 L270 134 L202 134 L202 205 L190 205Z", "#94a3b8", "#334155", 2.5),
     '<circle cx="254" cy="128" r="4.5" fill="#475569"/><circle cx="196" cy="190" r="4.5" fill="#475569"/>',
     lab(236, 128, 360, 180, ["Metal corner brace", "gives extra strength"], "start"),
     T(260, 286, "Optional: screw a brace across the joint", 14, "middle", True, INK)]
res[11] = W(11, "Add a corner brace", "A table leg with a metal corner brace screwed across the joint between the leg and the table top for extra strength.", b)

# main
b = [R(20, 238, 480, 12, "#a8a29e", "#78716c", 1.5, 2), table_side(260, 238, 300, 160), tick(260, 150), T(260, 280, "A firm table", 16, "middle", True, GREEN)]
res[0] = W(0, "Fix a loose table leg", "A table standing firmly on the floor with a tick, showing all its legs are tight.", b)

save_alts("tableleg_alts.json", res)
