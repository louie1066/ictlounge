"""Tighten-a-loose-door-handle diagrams (v117). Writes images/tighten-a-loose-door-handle*.svg and scripts/handle_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guidelib import *

W = writer("tighten-a-loose-door-handle")
res = {}
ST = "url(#gl-steel)"


def door(x=20, y=48, w=480, h=212):
    return R(x, y, w, h, "#f3deb8", "#8a5a25", 2.5, 4)


def lever(cx, cy, k=1.0, rot=0, rose=True):
    o = ""
    if rose:
        o += f'<circle cx="{cx}" cy="{cy}" r="{34*k:.0f}" fill="{"url(#gl-steel)"}" stroke="#475569" stroke-width="2.5"/><circle cx="{cx}" cy="{cy}" r="{22*k:.0f}" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5"/>'
    o += R(cx - 10 * k, cy - 10 * k, 130 * k, 20 * k, ST, "#475569", 2.5, 10 * k)
    o += f'<circle cx="{cx}" cy="{cy}" r="{13*k:.0f}" fill="url(#gl-steel)" stroke="#475569" stroke-width="2"/>'
    return f'<g transform="rotate({rot} {cx} {cy})">{o}</g>' if rot else o


# 1 wobble
b = [door(), lever(150, 170, 1.4), curve_arrow(150, 170, 56, -60, -150, TEAL, 3) if False else "",
     arrow(250, 140, 250, 108, TEAL, 4), arrow(250, 202, 250, 234, TEAL, 4),
     T(400, 112, "Which way does", 14, "middle", True, INK), T(400, 130, "it wobble?", 14, "middle", True, INK),
     T(300, 286, "Wiggle the handle and see how it moves", 14, "middle", True, INK), T(380, 190, "Up and down?", 14, "middle", True, TEAL), T(380, 212, "Loose on the door?", 14, "middle", True, TEAL)]
res[1] = W(1, "Check the wobble", "A door with a lever handle and arrows showing it moving up and down, with notes asking which way it wobbles and whether it is loose on the door.", b)

# 2 find the fixing: three clues
b = [door(), lever(140, 150, 1.5),
     lab(204, 168, 260, 232, ["Tiny hole under the neck:", "grub screw (needs an Allen key)"], "start", color=TEAL),
     lab(140, 108, 120, 70, ["Cover plate (rose):", "it may twist or pull off"], "start", color=TEAL) if False else lab(140, 104, 250, 78, ["Round cover plate (rose):", "may hide two screws"], "start", color=TEAL),
     T(260, 286, "Look for a hole, a notch or visible screws", 14, "middle", True, INK)]
b.insert(3, f'<circle cx="204" cy="168" r="9" fill="none" stroke="{TEAL}" stroke-width="3"/>')
res[2] = W(2, "Find the fixing", "A door handle with a round cover plate behind the lever. Labels point to the cover plate that may hide screws and to a tiny hole under the handle neck holding a grub screw.", b)

# 3 grub screw zoom
inner = (R(270, 120, 200, 60, ST, "#475569", 3, 8) + f'<circle cx="400" cy="160" r="30" fill="url(#gl-brass)" stroke="#92400e" stroke-width="3"/>'
         + '<polygon points="400,142 415.6,151 415.6,169 400,178 384.4,169 384.4,151" fill="#0f172a"/>'
         + curve_arrow(400, 160, 50, -175, -85, TEAL, 5) + '<g transform="rotate(-28 400 160)">' + R(398, 160, 8, 90, "#475569", "#1e293b", 1.5, 2) + R(398, 242, 60, 8, "#475569", "#1e293b", 1.5, 2) + '</g>')
b = [door(), lever(100, 150, 1.5), f'<circle cx="162" cy="168" r="9" fill="none" stroke="{TEAL}" stroke-width="3"/>',
     zoom_ring(380, 150, 92, inner + curve_arrow(400, 160, 52, -30, 120, TEAL, 5) if False else inner),
     curve_arrow(380, 150, 64, -150, -60, TEAL, 5) if False else "", L(168, 160, 296, 112, "#64748b", 1.5, "6 5"),
     T(380, 286, "Turn the key clockwise = tighter", 14, "middle", True, TEAL)]
res[3] = W(3, "Tighten the grub screw", "A door lever handle with a tiny grub screw circled under its neck. A magnified circle shows an Allen key in the screw's hexagon socket, to be turned clockwise to tighten it.", b)

# 6 cover plate off
rose = lambda cx, cy: f'<circle cx="{cx}" cy="{cy}" r="46" fill="url(#gl-steel)" stroke="#475569" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="32" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5"/>'
b = [door(), L(262, 56, 262, 276, "#c99a5b", 2, "5 5"),
     rose(135, 150), R(118, 100, 34, 8, "#0f172a", "#0f172a", 1, 2) if False else '<path d="M125 106 l20 0" stroke="#0f172a" stroke-width="5" stroke-linecap="round"/>',
     '<g transform="rotate(-50 150 70)">' + R(144, 30, 12, 60, "#fbbf24", "#92400e", 1.5, 2) + P("M144 90 L156 90 L152 112 L148 112Z", "#e2e8f0", "#475569", 1.5) + '</g>',
     T(135, 228, "Gently lever or twist the", 13, "middle", True, INK), T(135, 245, "rose off at its notch", 13, "middle", True, INK),
     f'<circle cx="390" cy="150" r="46" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2.5"/><circle cx="390" cy="150" r="14" fill="#475569"/>',
     f'<circle cx="360" cy="134" r="7" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2"/><circle cx="420" cy="166" r="7" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2"/>',
     L(354, 130, 366, 138, "#0f172a", 2), L(414, 162, 426, 170, "#0f172a", 2),
     T(390, 228, "Two fixing screws show", 13, "middle", True, INK), T(390, 245, "on the plate behind", 13, "middle", True, INK),
     T(135, 66, "Cover plate", 14, "middle", True, MUTE) if False else "", T(260, 286, "Do not force it, or you may scratch the metal", 14, "middle", True, RED)]
res[6] = W(6, "Take the cover plate off", "Left: a round cover plate with a notch being gently levered with a small screwdriver. Right: the plate removed, showing two brass fixing screws on the plate behind.", b)

# 7 tighten both screws alternately
b = [door(), f'<circle cx="190" cy="150" r="64" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2.5"/><circle cx="190" cy="150" r="18" fill="#475569"/>',
     f'<circle cx="150" cy="128" r="9" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2.5"/><circle cx="230" cy="172" r="9" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2.5"/>',
     L(143, 123, 157, 133, "#0f172a", 2.5), L(223, 167, 237, 177, "#0f172a", 2.5),
     badge(120, 108, 1), badge(262, 190, 2), curve_arrow(150, 128, 26, -140, 40, TEAL, 3) if False else "",
     '<g transform="rotate(-60 230 120)">' + R(224, 40, 12, 70, "#fbbf24", "#92400e", 1.5, 2) + '</g>',
     T(380, 130, "Tighten one a little,", 14, "middle", True, INK), T(380, 148, "then the other.", 14, "middle", True, INK), T(380, 166, "Repeat until firm.", 14, "middle", True, INK),
     T(260, 286, "Turn clockwise. Stop when the handle stops moving.", 14, "middle", True, TEAL)]
res[7] = W(7, "Tighten the fixing screws", "A round plate with two brass fixing screws numbered one and two and a screwdriver on one of them, with a note to tighten each screw a little at a time until firm.", b)

# main
b = [door(20, 20, 480, 260), lever(170, 150, 1.6), tick(390, 150), T(390, 200, "Firm, no wobble", 15, "middle", True, GREEN)]
res[0] = W(0, "Tighten a loose door handle", "A firm lever door handle on a wooden door with a tick showing it no longer wobbles.", b)

save_alts("handle_alts.json", res)
