"""lubricate-bike-chain diagrams (v121). Writes images/lubricate-bike-chain*.svg and scripts/chain_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cyclelib import *

W = writer("lubricate-bike-chain")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)

# 0 main: one drop on each roller, with a bottle
bottle = (R(396, 130, 54, 84, "#fef3c7", "#a16207", 2.5, 8) + R(412, 100, 22, 32, "#fbbf24", "#a16207", 2.5, 4) + R(419, 80, 8, 22, "#fbbf24", "#a16207", 2, 2) + T(423, 178, "Chain", 12, "middle", True, "#92400e") + T(423, 194, "lube", 12, "middle", True, "#92400e"))
b = [chain_close(40, 190, 9), drop(148, 130), drop(220, 130), bottle,
     lab(131, 190, 80, 130, ["Chain"], "start") if False else "",
     lab(250, 190, 250, 236, ["Roller"], "middle", below=True) if False else lab(292, 176, 292, 236, ["Roller: the small wheel", "inside each link"], "middle", below=True),
     lab(188, 140, 90, 100, ["One drop of lube", "on each roller"], "start") if False else lab(148, 124, 40, 84, ["One drop of lube", "on each roller"], "start"),
     CAP("Lubricate a bike chain: one drop on each roller")]
res[0] = W(0, "Lubricate a bike chain", "A close-up of a bike chain with silver side plates and round rollers. Orange drops of lubricant fall on two of the rollers from above, and a bottle of chain lube stands to the right.", b)

# 2 smallest sprocket (reuse the idea from the gears guide)
b = [R(46, 56, 12, 190, "#e2e8f0", "#475569", 2, 3), T(52, 262, "Spokes", 13, "middle", True, MUTE),
     cassette_back(70, 0, 5, 6, 150, 22, 24, 6, 150),
     R(70 + 5 * 30 - 2, 118, 28, 8, "#1f2937", "#0f172a", 1.5, 3) + R(70 + 5 * 30 - 2, 174, 28, 8, "#1f2937", "#0f172a", 1.5, 3),
     lab(70 + 5 * 30 + 12, 150, 270, 142, ["Smallest sprocket", "(on the outside)", "Chain goes here"], "start", color=TEAL),
     lab(82, 90, 270, 70, ["Biggest sprocket", "(next to the spokes)"], "start"),
     T(260, 290, "Seen from behind the bike. Shift with the right-hand lever while you pedal", 14, "middle", True, INK)]
res[2] = W(2, "Shift to the smallest sprocket", "The rear sprockets seen from behind the bike as a row of plates that get smaller towards the outside. The biggest plate is next to the spokes. The chain sits on the smallest plate on the outside, shown highlighted.", b)

# 3 rag around the chain
b = [chain_close(-10, 170, 16), rag(260, 170, 120, 78),
     chain_close(10, 170, 8, 62) if False else "",
     T(260, 236, "Turn the pedals backwards while you hold the rag", 14, "middle", True, TEAL),
     lab(260, 140, 330, 96, ["Hold a clean rag", "round the chain"], "start"),
     CAP("Hold the rag around the chain and pedal backwards to wipe off dirt")]
res[3] = W(3, "Wipe the chain", "A bike chain with a yellow cloth wrapped around it. An arrow shows the pedals turning backwards so the chain slides through the cloth and wipes off dirt.", b)

# 6 where the oil goes: chain parts
b = [chain_close(70, 175, 7, 1.9), drop(207, 100, 1.4), arrow(207, 118, 207, 134, TEAL, 3),
     lab(120, 170, 40, 236, ["Side plate"], "start") if False else "",
     lab(200, 187, 330, 236, ["Roller (this is where", "the drop goes)"], "start") if False else lab(280, 170, 340, 110, ["Roller:", "put one drop", "on each"], "start") if False else "",
     lab(207, 148, 300, 96, ["Roller: put one drop", "on each one"], "start"),
     lab(290, 188, 300, 240, ["Side plates"], "start"),
     CAP("A chain is made of links. Each link has a roller")]
res[6] = W(6, "Where the lubricant goes", "A large close-up of four bike chain links with silver side plates and round rollers. An orange drop falls onto one roller and an arrow shows where it lands.", b)

# 10 keep lube off brakes: tick on chain, cross on rim and disc
b = [wheel_side(120, 160, 70, 24), chain_close(10, 262, 0, 0) if False else "",
     L(250, 70, 250, 250, "#94a3b8", 2, "5 5"),
     T(120, 262, "Rim and pads", 14, "middle", True, RED), T(120, 278, "keep lube off", 14, "middle", True, RED),
     cross(120, 70),
     R(300, 125, 190, 70, "#f1f5f9", "#94a3b8", 2, 8), chain_close(318, 160, 2, 56) if False else chain_close(316, 160, 5),
     tick(395, 82), T(395, 232, "Chain only", 14, "middle", True, GREEN), T(395, 250, "one drop per roller", 13, "middle", False, MUTE)]
res[10] = W(10, "Keep lube off the brakes", "A bike wheel with a red cross showing that the rim and brake pads must be kept free of lubricant, beside a section of chain with a green tick showing that the chain is the only place for lubricant.", b)

save_alts("chain_alts.json", res)
