"""Unblock-a-sink-with-a-plunger diagrams (v119). Writes images/sink-plunger*.svg and scripts/sinkplunger_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("sink-plunger")
res = {}

# 0 main picture
b = [sink_section(water=118, cloth_on=True), plunger(260, 190, 1.0, 70),
     lab(458, 104, 420, 66, ["Overflow hole", "covered by a cloth"], "middle"),
     lab(244, 232, 170, 236, ["Blockage"], "end", color=RED),
     arrow(318, 66, 318, 104, TEAL, 4)]
res[0] = W(0, "Unblock a sink with a plunger", "Cross-section of a sink full of water. A cup plunger sits sealed over the drain, a damp cloth covers the overflow hole near the rim, and a blockage sits in the pipe below.", b)

# 1 which plunger
b = [divider(),
     plunger(135, 184, 1.1, 40), panel_title(135, 66, "Cup plunger"),
     T(135, 244, "Flat rubber cup", 14, "middle", True, INK), T(135, 262, "Use this one for sinks", 14, "middle", True, GREEN),
     plunger(390, 184, 1.1, 40, flange=True), panel_title(390, 66, "Flange plunger"),
     T(390, 244, "Extra rubber tube below", 14, "middle", True, INK), T(390, 262, "Made for toilets", 14, "middle", True, RED),
     caption("Check which kind you have before you start", 288)]
res[1] = W(1, "Pick the right plunger", "Two plungers side by side. On the left a cup plunger with a flat rubber cup, right for sinks. On the right a flange plunger with an extra rubber tube below the cup, made for toilets.", b)

# 2 chemicals
bottle = (R(66, 110, 66, 110, "#fef9c3", "#a16207", 2.5, 10) + R(84, 86, 30, 26, "#f97316", "#7c2d12", 2.5, 4) + R(78, 140, 42, 40, "#ffffff", "#a16207", 2, 3)
          + poly([(99, 146), (116, 174), (82, 174)], "#dc2626", "#7f1d1d", 2) + T(99, 171, "!", 18, "middle", True, "#ffffff"))
drops = "".join(f'<path d="M{x} {y} q5 9 0 14 q-5 -5 0 -14z" fill="#f59e0b" stroke="#92400e" stroke-width="1.5"/>' for x, y in ((150, 120), (164, 142), (146, 160)))
b = [bottle, drops, T(99, 244, "Drain cleaner", 14, "middle", True, INK),
     plunger(380, 200, 1.0, 70), cross(380, 150, RED) if False else L(330, 110, 430, 210, RED, 9) + L(330, 210, 430, 110, RED, 9),
     T(380, 244, "Do not plunge", 15, "middle", True, RED),
     caption("Used drain cleaner? The water can splash and burn skin and eyes", 280, RED)]
res[2] = W(2, "Check for drain cleaner first", "A bottle of chemical drain cleaner with a warning triangle and splashing drops on the left. On the right a plunger crossed out in red, to show you must not plunge after using drain cleaner.", b)

# 3 get ready
b = [L(30, 252, 490, 252, "#94a3b8", 2),
     R(120, 150, 280, 100, "#f1e4cc", "#7c4a14", 2.5, 3), L(260, 150, 260, 250, "#7c4a14", 2),
     R(110, 132, 300, 18, "url(#gl-wood)", WOODS, 2.5, 3), E(260, 124, 78, 11, "#f1f5f9", "#475569", 2.5),
     R(254, 78, 12, 46, "#94a3b8", "#475569", 2, 3), P("M260 82 Q260 66 282 66 L296 66 L296 74 L284 74 Q268 74 268 84", "#94a3b8", "#475569", 2.2),
     poly([(150, 262), (330, 262), (350, 246), (170, 246)], "#fde68a", "#a16207", 2.2) if False else towel(140, 258, 170, 12),
     bucket(412, 196, 66, 56), glove(36, 150, 1.0),
     lab(225, 264, 140, 296 if False else 290, ["Towel on the floor"], "start") if False else "",
     T(225, 296, "", 1) if False else "",
     lab(445, 200, 440, 150, ["Bucket"], "middle"), lab(60, 168, 76, 98, ["Rubber gloves"], "middle"),
     lab(310, 266, 400, 290 if False else 282, [""], "start") if False else ""]
b.append(T(225, 292, "Towel on the floor", 14, "middle", True, INK))
res[3] = W(3, "Get ready", "A sink unit seen from the front with a towel laid on the floor in front of it, a bucket standing beside it and a pair of yellow rubber gloves ready.", b)

# 4 stopper and debris (two views)
b = [R(90, 196, 340, 26, "url(#gl-bath)", "#475569", 2.5, 3), R(244, 190, 32, 14, "#94a3b8", "#475569", 2, 2),
     R(250, 150, 20, 40, "#cbd5e1", "#475569", 2, 3), E(260, 148, 34, 9, "#e2e8f0", "#475569", 2.5), arrow(260, 134, 260, 84, TEAL, 5),
     tube([(260, 226), (260, 246)], 28),
     lab(296, 150, 346, 120, ["Stopper:", "lift it straight out"], "start"), caption("Remove the stopper from the plughole")]
res[4] = W(4, "Take out the stopper", "Side view of the bottom of a sink with a round stopper being lifted straight up out of the plughole, with an upward arrow.", b)

inner = (E(390, 150, 64, 64, "#cbd5e1", "#475569", 4) + "".join(L(354, 150 + d, 426, 150 + d, "#475569", 3) for d in (-30, -15, 0, 15, 30))
         + P("M352 150 C372 112 396 190 428 140", "none", "#44403c", 6) + P("M356 168 C376 140 404 196 424 164", "none", "#78716c", 5) + P("M362 128 C382 106 402 150 420 122", "none", "#57534e", 4))
b = [basin_top(30, 64, 230, 150, hair=True), zoom_ring(390, 140, 82, inner), L(158, 140, 316, 140, "#64748b", 1.5, "6 5"),
     T(390, 262, "Hair and debris", 14, "middle", True, RED), caption("Pull out anything you can see, with gloves on", 286)]
b = [x for x in b]
res[5] = W(5, "Clear the plughole", "A sink seen from above with a clump of hair in the plughole. A magnified circle shows the hair and debris caught across the plughole grid.", b)

# 5 double sink
def plughole(cx, cy, r=15):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>' + "".join(L(cx + d, cy - r * .6, cx + d, cy + r * .6, "#475569", 2) for d in (-7, -2, 3, 8))
b = [basin_top(30, 62, 215, 150, plug=False), basin_top(275, 62, 215, 150, plug=False),
     plughole(137, 145), plughole(382, 145),
     f'<circle cx="137" cy="145" r="24" fill="{RUBBER}" stroke="{RUBBER2}" stroke-width="3"/><circle cx="137" cy="145" r="9" fill="#fca5a5" stroke="{RUBBER2}" stroke-width="2"/>',
     f'<circle cx="382" cy="145" r="22" fill="#a5b4fc" stroke="#3730a3" stroke-width="3"/><circle cx="382" cy="145" r="12" fill="#c7d2fe" stroke="#3730a3" stroke-width="2"/>',
     T(137, 236, "Plunge this side", 14, "middle", True, TEAL), T(382, 232, "Block this plughole", 14, "middle", True, RED), T(382, 250, "with a plug or damp cloth", 13, "middle", True, INK),
     caption("Then the pressure goes to the blocked side", 286)]
res[6] = W(6, "Block the second plughole", "A double sink seen from above. The left basin has the plunger over its plughole. The right basin's plughole is covered with a plug or damp cloth so pressure cannot escape that way.", b)

# 6 overflow: top view + section
b = [basin_top(30, 64, 300, 170), cloth(180, 94, 80, 36),
     lab(214, 98, 350, 82, ["Overflow slot:", "press a damp cloth", "over it"], "start"),
     caption("Find the small slot near the top edge of the basin")]
res[7] = W(7, "Cover the overflow hole", "A sink seen from above. A small slot, the overflow hole, sits near the back edge of the basin and a damp cloth is pressed over it.", b)

b = [sink_section(cloth_on=True, blockage=True),
     lab(445, 104, 316, 62, ["Cloth stops pressure", "escaping up this channel"], "middle"),
     lab(470, 150, 478, 176, [""], "end") if False else "",
     caption("The overflow channel joins the drain pipe below the plug")]
res[8] = W(8, "Why the overflow is blocked", "Cross-section of an empty sink. A channel runs from the overflow hole near the rim down the side of the basin and joins the drain pipe, so pressure would leak out of it unless a cloth covers the hole.", b)

# 7 water level
def mini_basin(x0, wl):
    o = R(x0, 218, 232, 24, "url(#gl-bath)", "#475569", 2.5, 3) + R(x0, 70, 14, 150, "url(#gl-bath)", "#475569", 2, 3) + R(x0 + 218, 70, 14, 150, "url(#gl-bath)", "#475569", 2, 3)
    o += R(x0 + 14, wl, 204, 218 - wl, "url(#k-water)", "#38bdf8", 1.5, 0)
    return o
b = [divider(),
     mini_basin(14, 196), plunger(130, 218, 0.9, 52), panel_title(130, 62 if False else 56, "Too little water"),
     cross(40, 118, RED) if False else "",
     T(130, 262, "Cup is not covered", 14, "middle", True, RED),
     mini_basin(274, 132), plunger(390, 218, 0.9, 52),
     panel_title(390, 56, "Enough water"), vdim(470, 132, 178), T(462, 150, "a few cm", 14, "end", True, TEAL),
     T(390, 262, "Water covers the cup", 14, "middle", True, GREEN),
     caption("Run the tap until the cup is under water", 286)]
res[9] = W(9, "Add enough water", "Two views of a plunger in a sink. On the left the water is too low and the cup sticks out of it. On the right water covers the cup by a few centimetres, marked with a dimension arrow.", b)

# 8 seal
b = [sink_section(water=118, cloth_on=True), plunger(260, 190, 1.0, 70), arrow(330, 64, 330, 108, TEAL, 5),
     lab(226, 176, 196, 140, ["Cup sits flat", "over the drain"], "end"),
     caption("Press down gently first to push the air out of the cup")]
res[10] = W(10, "Seal the cup over the drain", "Cross-section of a sink with a plunger placed over the drain under water. A downward arrow shows pressing gently, and a label says the cup sits flat over the whole drain.", b)

inn_gap = (R(250, 190, 280, 40, "url(#gl-bath)", "#475569", 3) + '<g transform="rotate(-12 330 190)">' + R(330, 150, 150, 38, RUBBER, RUBBER2, 3, 6) + '</g>'
           + arrow(300, 158, 262, 126, RED, 4) + arrow(310, 176, 270, 160, RED, 4))
inn_flat = (R(250, 190, 280, 40, "url(#gl-bath)", "#475569", 3) + R(280, 152, 140, 38, RUBBER, RUBBER2, 3, 6))
b = [divider(), zoom_ring(135, 150, 78, inn_gap if False else (R(60, 176, 160, 40, "url(#gl-bath)", "#475569", 3) + '<g transform="rotate(-14 150 176)">' + R(90, 138, 120, 38, RUBBER, RUBBER2, 3, 6) + '</g>' + arrow(96, 162, 70, 134, RED, 4))),
     zoom_ring(388, 150, 78, R(310, 176, 160, 40, "url(#gl-bath)", "#475569", 3) + R(328, 138, 120, 38, RUBBER, RUBBER2, 3, 6)),
     T(135, 250, "Rim lifted = air escapes", 14, "middle", True, RED), T(388, 250, "Rim flat = sealed", 14, "middle", True, GREEN),
     caption("Look closely at the edge of the cup", 286)]
res[11] = W(11, "Check the seal", "Two magnified circles of the rubber cup edge on the sink floor. On the left one side of the rim is lifted with red arrows for escaping air. On the right the rim is flat on the floor, which seals it.", b)

# 9 plunge
def pn(x0, plx, base, sq, wl=150):
    return (R(x0, 218, 232, 24, "url(#gl-bath)", "#475569", 2.5, 3) + R(x0 + 14, wl, 204, 218 - wl, "url(#k-water)", "#38bdf8", 1.5, 0) + plunger(plx, 218, 0.9, 52, sq=sq))
b = [divider(), pn(14, 130, 218, 0.55), arrow(180, 62, 180, 120, TEAL, 5), panel_title(130, 56, "Push down gently") if False else "",
     T(130, 258, "Push down gently", 15, "middle", True, TEAL),
     pn(274, 390, 218, 1.0), arrow(440, 120, 440, 62, TEAL, 5), T(390, 258, "Pull up sharply", 15, "middle", True, TEAL),
     caption("Repeat 10 to 15 times. Keep the cup under water", 286)]
res[12] = W(12, "Plunge up and down", "Two stages of plunging in a water-filled sink. On the left the cup is pushed down gently and flattens, with a downward arrow. On the right it is pulled up sharply with an upward arrow.", b)

# 10 check drain
sw = lambda cx, cy: (curve_arrow(cx, cy, 20, 200, 480, TEAL, 3))
b = [sink_section(water=162, blockage=False), curve_arrow(260, 168, 22, 200, 500, TEAL, 3) if False else "",
     arrow(200, 150, 238, 178, TEAL, 4), arrow(320, 150, 282, 178, TEAL, 4), tick(112, 128),
     lab(340, 162, 400, 70, ["Water level drops", "quickly"], "middle"), caption("Lift the plunger off and watch the water go down")]
res[13] = W(13, "Check the drain", "Cross-section of a sink with the plunger removed. The water level is dropping and arrows show the water flowing quickly down the clear drain, with a green tick.", b)

# 11 repeat three rounds
def rnd(x, n):
    return (R(x, 66, 140, 130, "#f8fafc", "#475569", 2.5, 14) + plunger(x + 70, 150, 0.5, 40) + T(x + 70, 92, f"Round {n}", 15, "middle", True, TEAL) + T(x + 70, 178, "Check the drain", 13, "middle", True, INK) + T(x + 70, 192, "", 12))
b = [rnd(22, 1), arrow(166, 130, 190, 130, TEAL, 4), rnd(190, 2), arrow(334, 130, 358, 130, TEAL, 4), rnd(358, 3),
     pill(260, 232, "Still blocked after round 3?", "#fef2f2", RED, RED, 15), caption("Stop there and use a drain snake or call a plumber", 280)]
res[14] = W(14, "Repeat, up to three rounds", "Three boxes in a row labelled Round 1, Round 2 and Round 3, each with a small plunger and the words check the drain, followed by a red note: still blocked after round 3, stop there.", b)

# 12 hot water flush
tap = R(176, 40, 14, 60, "#94a3b8", "#475569", 2, 3) + R(176, 40, 70, 14, "#94a3b8", "#475569", 2, 3) + R(238, 54, 8, 8, "#475569", "#1e293b", 1.5, 2)
streams = "".join(f'<line x1="{x}" y1="64" x2="{x}" y2="148" stroke="#ef4444" stroke-width="4" stroke-linecap="round" opacity=".75"/>' for x in (237, 242))
b = [sink_section(water=150, blockage=False), tap, streams, steam(320, 118, 3, 30), clock(440, 62, 26, 1), T(404, 66, "1 minute", 14, "end", True, TEAL),
     lab(242, 108, 120, 78, ["Run hot water", "from the tap"], "middle"),
     caption("Flush away leftover debris with hot water", 288)]
res[15] = W(15, "Flush with hot water", "Cross-section of a sink with a tap running hot water, drawn as red streams into the water, and steam rising. A timer dial beside it shows one minute.", b)

# 13 drain snake / plumber
drum = (E(110, 170, 52, 52, "#e2e8f0", "#475569", 3) + E(110, 170, 32, 32, "#94a3b8", "#475569", 2) + P("M110 170 m-30 0 a30 30 0 0 1 60 0", "none", "#334155", 2) + R(160, 160, 40, 10, "#334155", "#1e293b", 1.5, 3) + E(206, 165, 9, 9, "#ef4444", "#7f1d1d", 2))
wire = P("M156 190 C200 220 210 150 250 180 S320 230 350 190", "none", "#475569", 4)
b = [divider(300), drum, wire, T(110, 250, "Drain snake:", 14, "middle", True, TEAL), T(110, 268, "a long flexible wire", 13, "middle", False, INK),
     pill(410, 140, "Plumber", "#ecfeff", TEAL, TEAL, 17), T(410, 200, "Call one if it is", 14, "middle", True, INK), T(410, 218, "still blocked", 14, "middle", True, INK),
     caption("Last resorts", 288, MUTE)]
res[16] = W(16, "If it is still blocked", "On the left a drain snake: a drum of long flexible wire with a crank handle. On the right a note to call a plumber if the sink is still blocked after three rounds of plunging.", b)

save_alts("sinkplunger_alts.json", res)
