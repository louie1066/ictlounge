"""Fix-running-toilet diagrams (v120). Writes images/fix-running-toilet*.svg and scripts/toilet_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("fix-running-toilet")
res = {}
TOP, BOT = 64, 250
OVER_X, OVER_TOP = 330, 118


def cistern(level=143, ball_dy=-8, chain_slack=True, flapper="closed", x0=100, x1=420, ball=True, leak_colour=False):
    """Side-on cutaway of a toilet cistern."""
    o = R(x0, TOP, x1 - x0, BOT - TOP + 8, "#e5e7eb", "#64748b", 2.5, 6)
    o += R(x0 + 8, TOP + 8, x1 - x0 - 16, BOT - TOP - 8, "#f8fafc", "none", 0)
    o += R(x0 + 8, level, x1 - x0 - 16, BOT - level, "url(#k-water)", "none", 0)
    o += L(x0 + 8, level, x1 - 8, level, "#0ea5e9", 2)
    # overflow pipe
    o += R(OVER_X - 10, OVER_TOP, 20, BOT - OVER_TOP, "#e2e8f0", "#64748b", 2.2, 3) + E(OVER_X, OVER_TOP, 10, 3.5, "#94a3b8", "#64748b", 1.8)
    # fill valve column + ball float on arm
    o += R(150, 128, 14, BOT - 128, "#cbd5e1", "#475569", 2, 2) + R(146, 120, 22, 10, "#94a3b8", "#475569", 2, 3)
    if ball:
        by = level + ball_dy
        o += L(164, 124, 214, by, "#64748b", 4) + f'<circle cx="214" cy="{by}" r="16" fill="#fde047" stroke="#a16207" stroke-width="2.5"/>'
    # flush lever and chain
    o += R(x0 - 6, 82, 70, 10, "#94a3b8", "#475569", 2, 4) + R(x0 + 46, 84, 100, 6, "#94a3b8", "#475569", 1.8, 2)
    cx_ = 260
    if flapper == "closed":
        o += P(f"M{cx_ - 36} {BOT} Q{cx_} {BOT - 22} {cx_ + 36} {BOT}Z", "#ef4444", "#7f1d1d", 2.2)
        ch_end = (cx_, BOT - 11)
    else:
        o += P(f"M{cx_ - 36} {BOT} L{cx_ - 44} {BOT - 40} L{cx_ - 6} {BOT - 14}Z", "#ef4444", "#7f1d1d", 2.2, 0.9)
        ch_end = (cx_ - 26, BOT - 30)
    sx, sy = 252, 88
    if chain_slack:
        o += P(f"M{sx} {sy} C{sx - 26} {sy + 40} {cx_ + 30} {ch_end[1] - 40} {ch_end[0]} {ch_end[1]}", "none", "#475569", 2.6)
    else:
        o += L(sx, sy, ch_end[0], ch_end[1], "#475569", 2.6)
    return o


# 0 main
b = [cistern(), lab(214, 128, 214, 86, ["Float"], "middle", color=INK) if False else "",
     lab(214, 143, 214, 196, ["Float"], "middle", below=True), lab(330, 118, 440, 90, ["Overflow", "pipe"], "middle"),
     lab(260, 236, 250, 280, ["Flapper"], "middle", below=True) if False else "",
     caption("Find where the water is escaping, then adjust or replace the part", 288)]
res[0] = W(0, "Fix a running toilet", "A cutaway side view of a toilet cistern showing the water level, a yellow float on an arm, the tall overflow pipe, a flush lever with a chain, and a red flapper sealing the outlet at the bottom.", b)

# 1 where is the water going: two panels
bowl = lambda cx, drip: (P(f"M{cx - 60} 170 Q{cx - 60} 250 {cx} 250 Q{cx + 60} 250 {cx + 60} 170Z", "#f8fafc", "#64748b", 2.5) + R(cx - 60, 162, 120, 10, "#e2e8f0", "#64748b", 2, 4)
                         + P(f"M{cx - 44} 220 Q{cx} 244 {cx + 44} 220Z", "url(#k-water)", "#0ea5e9", 1.5) + drip)
cis = lambda cx, over: (R(cx - 70, 74, 140, 80, "#e5e7eb", "#64748b", 2.5, 6) + R(cx - 62, 84 if over else 100, 124, 62 if over else 46, "url(#k-water)", "none", 0)
                        + R(cx - 6, 92, 12, 60, "#e2e8f0", "#64748b", 2, 2))
b = [divider(), panel_title(135, 66, "Trickle in the bowl"), cis(135, False), bowl(135, "".join(f'<path d="M{135} {y} q-3 5 0 8 q3 -3 0 -8z" fill="#0ea5e9"/>' for y in (178, 196))),
     T(135, 270, "Flapper not sealing", 14, "middle", True, RED),
     panel_title(390, 66, "Spilling into overflow"), cis(390, True), bowl(390, ""),
     arrow(390, 98, 390, 120, TEAL, 3) if False else "",
     T(390, 270, "Water level too high", 14, "middle", True, RED)]
res[1] = W(1, "Where is the water going?", "Two toilets side by side. On the left water trickles from the cistern into the bowl, which points to a leaking flapper. On the right the cistern is so full that water spills down the overflow pipe, which points to a water level that is too high.", b)

# 3 water level
b = [cistern(level=143), vdim(366, 118, 143), T(378, 134, "2 to 3 cm", 14, "start", True, TEAL),
     lab(334, 116, 455, 84, ["Top of overflow", "pipe"], "middle"),
     lab(110, 143, 70, 190, ["Water level"], "middle") if False else lab(130, 143, 70, 205, ["Water level"], "middle", below=True),
     caption("The water should stop 2 to 3 cm below the top of the overflow pipe", 288)]
res[3] = W(3, "Check the water level", "A cutaway side view of a toilet cistern. A measurement mark shows that the water surface should sit two to three centimetres below the top of the overflow pipe.", b)

# 4 lower the float
b = [divider(), panel_title(135, 66, "Too high"), R(20, 76, 230, 10, "#e5e7eb", "none", 0) if False else "",
     R(30, 120, 210, 132, "#f8fafc", "#64748b", 2.5, 6), R(30, 168, 210, 84, "url(#k-water)", "none", 0), L(30, 168, 240, 168, "#0ea5e9", 2),
     R(48, 132, 14, 120, "#cbd5e1", "#475569", 2, 2), L(62, 136, 150, 118, "#64748b", 4), f'<circle cx="150" cy="118" r="16" fill="#fde047" stroke="#a16207" stroke-width="2.5"/>',
     R(190, 120, 20, 132, "#e2e8f0", "#64748b", 2, 3), E(200, 120, 10, 3.5, "#94a3b8", "#64748b", 1.8),
     T(135, 276, "Water reaches the overflow top", 13, "middle", True, RED),
     panel_title(390, 66, "Bend the arm down a little"), R(290, 120, 210, 132, "#f8fafc", "#64748b", 2.5, 6), R(290, 188, 210, 64, "url(#k-water)", "none", 0), L(290, 188, 500, 188, "#0ea5e9", 2),
     R(308, 132, 14, 120, "#cbd5e1", "#475569", 2, 2), L(322, 136, 410, 170, "#64748b", 4), f'<circle cx="410" cy="170" r="16" fill="#fde047" stroke="#a16207" stroke-width="2.5"/>',
     arrow(420, 124, 420, 150, TEAL, 3.5),
     R(450, 120, 20, 132, "#e2e8f0", "#64748b", 2, 3), E(460, 120, 10, 3.5, "#94a3b8", "#64748b", 1.8),
     T(390, 276, "Level now below the top", 13, "middle", True, GREEN)]
res[4] = W(4, "Lower the float", "Two cutaway views of a cistern. On the left the float arm is high, so the water reaches the top of the overflow pipe. On the right the float arm is bent a little lower, shown by a down arrow, and the water level sits below the top of the overflow pipe.", b)

# 7 chain slack
def flap_panel(cx, slack):
    o = R(cx - 90, 100, 180, 150, "#f8fafc", "#64748b", 2.5, 6) + R(cx - 90, 150, 180, 100, "url(#k-water)", "none", 0)
    o += R(cx - 80, 108, 80, 8, "#94a3b8", "#475569", 1.8, 3)
    sx, sy = cx - 36, 118
    ex, ey = (cx - 6, 222) if slack else (cx - 25, 225)
    if slack:
        o += P(f"M{sx} {sy} C{sx - 14} {sy + 60} {ex + 30} {ey - 60} {ex} {ey}", "none", "#475569", 2.6)
    else:
        o += L(sx, sy, ex, ey, "#475569", 2.6)
    o += P(f"M{cx - 36} 250 Q{cx - 6 + 0} {250 - 30 if slack else 250 - 44} {cx + 28} 250Z", "#ef4444", "#7f1d1d", 2.2) if False else ""
    if slack:
        o += P(f"M{cx - 38} 250 Q{cx - 6} 226 {cx + 26} 250Z", "#ef4444", "#7f1d1d", 2.2)
    else:
        o += P(f"M{cx - 38} 250 L{cx - 44} 214 L{cx - 6} 236 L{cx + 26} 250Z", "#ef4444", "#7f1d1d", 2.2)
    return o
b = [divider(), panel_title(135, 66, "Slack about 1 cm: right"), flap_panel(135, True), hdim(100, 124, 90) if False else "", T(135, 276, "Flapper sits flat and seals", 13, "middle", True, GREEN),
     panel_title(390, 66, "Too tight: stays open"), flap_panel(390, False), T(390, 276, "Chain pulls the flapper open", 13, "middle", True, RED)]
res[7] = W(7, "Check the chain slack", "Two views of the bottom of a cistern. On the left the chain from the flush lever has about one centimetre of slack and the red flapper sits flat on the outlet. On the right the chain is too tight and lifts the flapper so water leaks past.", b)

# 8 isolation valve redrawn
def valve(cx, on):
    o = R(20 if cx < 262 else 280, 146, 224, 20, "#d97706", "#92400e", 2.2, 3) + R(cx - 30, 124, 60, 64, "url(#gl-brass)", "#92400e", 2.5, 8)
    o += f'<circle cx="{cx}" cy="156" r="20" fill="url(#gl-steel)" stroke="#334155" stroke-width="2.5"/>'
    if on:
        o += L(cx - 15, 156, cx + 15, 156, "#1e293b", 5)
    else:
        o += L(cx, 141, cx, 171, "#1e293b", 5)
    return o
b = [divider(), panel_title(135, 66, "OFF: slot across the pipe"), valve(135, False), T(135, 214, "Water is shut off", 14, "middle", True, RED),
     panel_title(390, 66, "ON: slot along the pipe"), valve(390, True), T(390, 214, "Water can flow", 14, "middle", True, GREEN),
     T(262, 262, "", 1), T(135, 250, "Quarter turn with a flat screwdriver", 13, "middle", True, INK) if False else "",
     caption("Turn the slot a quarter turn so it sits across the pipe", 288)]
res[8] = W(8, "Turn off the water", "Two views of a small water isolation valve on a copper pipe. On the left the screwdriver slot sits across the pipe, so the water is off. On the right the slot lies along the pipe, so the water is on. A curved arrow shows a quarter turn.", b)

save_alts("toilet_alts.json", res)
