"""Unstick-a-window diagrams (v119). Writes images/unstick-window*.svg and scripts/unstickwindow_alts.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("unstick-window")
res = {}
PAINT, GLASS = "#f1f5f9", "#bae6fd"


def pane(x, y, w, h, bars=True):
    o = R(x, y, w, h, PAINT, "#475569", 2.2, 2) + R(x + 7, y + 7, w - 14, h - 14, GLASS, "#0369a1", 1.5, 1)
    if bars:
        o += L(x + w / 2, y + 7, x + w / 2, y + h - 7, "#e2e8f0", 3)
    return o


def sash_window(x, y, w, h, lift=0):
    """Sash window from the front: outer frame, upper sash, lower sash (raised by `lift`)."""
    o = R(x, y, w, h, "#e2e8f0", "#475569", 2.5, 3)
    ih = (h - 20) / 2
    o += pane(x + 10, y + 10, w - 20, ih)
    o += pane(x + 10, y + 10 + ih - lift, w - 20, ih)
    return o


def slide_window(x, y, w, h, shift=0):
    o = R(x, y, w, h, "#e2e8f0", "#475569", 2.5, 3)
    pw = (w - 20) / 2 + 4
    o += pane(x + 10, y + 10, pw, h - 20, False)
    o += pane(x + w - 10 - pw + shift, y + 10, pw, h - 20, False)
    return o


def hand(cx, cy, k=1.0):
    return (E(cx, cy, 15 * k, 11 * k, "#fcd9b6", "#b45309", 2) + E(cx - 13 * k, cy - 8 * k, 6 * k, 9 * k, "#fcd9b6", "#b45309", 1.8, -20))


def scraper(x, y, rot=0):
    g = P(f"M{x} {y} L{x + 52} {y} L{x + 52} {y + 36} L{x} {y + 36}Z", "#cbd5e1", "#475569", 2.2) + R(x + 52, y + 8, 60, 20, "#0f6b6b", "#064e3b", 2, 6)
    return f'<g transform="rotate({rot} {x} {y + 18})">{g}</g>' if rot else g


def track(x, y, w, grit=False):
    o = R(x, y, w, 34, "#94a3b8", "#475569", 2.5, 3) + R(x + 8, y + 8, w - 16, 18, "#64748b", "#334155", 1.5, 2)
    if grit:
        for gx in range(int(x + 24), int(x + w - 16), 38):
            o += f'<ellipse cx="{gx}" cy="{y + 20}" rx="{6 + gx % 5}" ry="4" fill="#d6d3d1" stroke="#a8a29e" stroke-width="1.4"/>'
    return o


# 0 main
b = [sash_window(150, 40, 220, 220, 36), arrow(410, 150, 410, 100, TEAL, 5), tick(80, 150), T(80, 190, "Slides", 15, "middle", True, GREEN), T(80, 208, "freely", 15, "middle", True, GREEN)]
res[0] = W(0, "Unstick a window", "A sash window with its lower sash raised part way and an upward arrow beside it, with a green tick and the words slides freely.", b)

# 1 window types
b = [divider(), panel_title(130, 66, "Sash window"), sash_window(54, 78, 152, 150, 20), arrow(228, 150, 228, 110, TEAL, 4),
     T(130, 250, "Slides up and down", 14, "middle", True, INK),
     panel_title(390, 66, "Sliding window"), slide_window(304, 98, 172, 110, -14), arrow(330, 224, 400, 224, TEAL, 4) if False else arrow(340, 226, 400, 226, TEAL, 4),
     T(390, 250, "Slides sideways", 14, "middle", True, INK),
     caption("This guide is for these two kinds. Hinged windows are different", 288, MUTE)]
res[1] = W(1, "Which kind of window?", "Two windows side by side. On the left a sash window with an upward arrow, which slides up and down. On the right a sliding window with a sideways arrow, which slides across.", b)

# 2 catches and locks
rail = lambda cx, cy: R(cx - 90, cy - 18, 180, 36, "#e2e8f0", "#475569", 2.5, 3) + L(cx - 90, cy, cx + 90, cy, "#94a3b8", 1.8, "5 4")
locked = rail(135, 150) + R(120, 130, 50, 18, "url(#gl-steel)", "#475569", 2.2, 9) + f'<circle cx="170" cy="139" r="9" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2"/>' + R(160, 148, 30, 26, "#94a3b8", "#475569", 2, 3)
free = rail(135, 150) + R(80, 100, 50, 18, "url(#gl-steel)", "#475569", 2.2, 9) + f'<circle cx="130" cy="109" r="9" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2"/>' + R(120, 118, 30, 26, "#94a3b8", "#475569", 2, 3)
locked2 = rail(395, 150) + R(380, 130, 50, 18, "url(#gl-steel)", "#475569", 2.2, 9) + f'<circle cx="430" cy="139" r="9" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2"/>'
b = [divider(), zoom_ring(130, 140, 78, rail(130, 150) + R(112, 130, 50, 18, "url(#gl-steel)", "#475569", 2.2, 9) + f'<circle cx="162" cy="139" r="9" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2"/>' + R(150, 148, 24, 24, "#94a3b8", "#475569", 2, 3)),
     zoom_ring(390, 140, 78, rail(390, 150) + R(330, 98, 50, 18, "url(#gl-steel)", "#475569", 2.2, 9) + f'<circle cx="380" cy="107" r="9" fill="url(#gl-brass)" stroke="#92400e" stroke-width="2"/>' + R(366, 116, 24, 24, "#94a3b8", "#475569", 2, 3)),
     T(130, 246, "Latch across the gap:", 14, "middle", True, RED), T(130, 264, "window is locked", 14, "middle", True, RED), T(390, 246, "Latch turned away:", 14, "middle", True, GREEN), T(390, 264, "window is free", 14, "middle", True, GREEN),
     caption("Turn the latch until it clears the gap between the sashes", 288, INK) if False else ""]
res[2] = W(2, "Check the catches and locks", "Two magnified views of a window latch on the middle rail. On the left the latch lies across the gap between the sashes, so the window is locked. On the right it is turned away so the window is free.", b)

# 3 two hands
b = [sash_window(130, 40, 260, 220, 0), hand(146, 190, 1.2), hand(374, 190, 1.2), arrow(100, 188, 100, 130, TEAL, 5), arrow(420, 188, 420, 130, TEAL, 5),
     caption("Use both hands, one on each side, and lift evenly", 286)]
res[3] = W(3, "Try it gently", "A sash window with a hand on each side of the lower sash and an upward arrow beside each hand, showing the sash being lifted evenly with both hands.", b)

# 4 what makes it stick
b = [sash_window(130, 44, 260, 200, 0),
     f'<circle cx="136" cy="150" r="22" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="5 4"/>', f'<circle cx="260" cy="238" r="22" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="5 4"/>', f'<circle cx="384" cy="150" r="22" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="5 4"/>',
     lab(112, 150, 66, 100, ["Paint on", "the edge"], "middle"), lab(260, 260, 260, 281 if False else 276, [""], "middle") if False else "", lab(408, 150, 454, 100, ["Latch or", "catch"], "middle"),
     lab(282, 242, 410, 262, ["Dirt in the", "bottom track"], "middle", below=True) if False else lab(238, 238, 100, 268, ["Dirt in the track"], "middle", below=True),
     ]
b.append(T(260, 22, "", 1))
res[4] = W(4, "Spot the cause", "A window frame seen from the front with three red dashed rings: paint on a side edge, dirt in the bottom track and a latch or catch on the other side.", b)

# 5 clear loose dirt
brush = R(300, 80, 80, 18, "#fbbf24", "#92400e", 2.5, 5) + "".join(L(310 + i * 8, 98, 308 + i * 8, 118, "#44403c", 3) for i in range(9)) + R(380, 84, 60, 10, "#fbbf24", "#92400e", 2, 4)
b = [track(50, 180, 420, True), '<g transform="rotate(-6 340 120)">' + brush + "</g>", arrow(330, 150, 250, 168, TEAL, 4),
     lab(146, 196, 120, 130, ["Grit and dust", "in the track"], "middle", color=RED),
     T(390, 252, "Brush or vacuum nozzle", 14, "middle", True, TEAL),
     caption("Brush or vacuum out the loose dirt along the whole track", 286)]
res[5] = W(5, "Clear loose dirt", "A window track seen from the front with specks of grit and dust in it. A small brush is sweeping along the track to clear them.", b)

# 6 wipe damp then dry
cl = lambda x, y, c, s: P(f"M{x} {y + 30} C{x - 8} {y - 8} {x + 90} {y - 8} {x + 80} {y + 30}Z", c, s, 2.5) + P(f"M{x + 14} {y + 26} Q{x + 40} {y + 4} {x + 66} {y + 26}", "none", "#ffffff", 2, .7)
b = [divider(), panel_title(130, 66, "1. Damp cloth"), track(36, 170, 190), cl(90, 130, "url(#k-fabric)", "#2563eb"), arrow(60, 150, 36 + 30, 150, TEAL, 4) if False else arrow(110, 122, 190, 122, TEAL, 4),
     panel_title(390, 66, "2. Dry cloth"), track(296, 170, 190), cl(350, 130, "#fef9c3", "#a16207"), arrow(370, 122, 450, 122, TEAL, 4),
     T(130, 238, "Wipe the track and runners", 14, "middle", True, INK), T(390, 238, "Then dry them completely", 14, "middle", True, INK),
     caption("Clean first, then dry, before you lubricate", 286)]
res[6] = W(6, "Wipe and dry the tracks", "Two stages of cleaning a window track. First a damp blue cloth is wiped along the track. Then a dry yellow cloth is wiped along it to dry it completely.", b)

# 7 break the paint seal
seam = ""
b = [R(130, 50, 90, 210, "#e2e8f0", "#475569", 2.5, 2), R(250, 50, 140, 210, "#f1f5f9", "#475569", 2.5, 2), R(220, 50, 30, 210, "#94a3b8", "#64748b", 1.5, 0),
     "".join(f'<path d="M216 {y} Q235 {y - 12} 254 {y} Q235 {y + 12} 216 {y}Z" fill="#ffffff" stroke="#94a3b8" stroke-width="1.8"/>' for y in (90, 150, 210)),
     '<g transform="rotate(90 235 150)">' + scraper(205, 110) + "</g>" if False else R(226, 112, 18, 40, "#cbd5e1", "#475569", 2.2, 2) + R(226, 150, 18, 60, "#0f6b6b", "#064e3b", 2, 6),
     arrow(300, 90, 300, 220, TEAL, 5), T(110, 100, "Frame", 14, "middle", True, MUTE) if False else T(150, 40, "", 1),
     T(446, 130, "Run it", 14, "middle", True, TEAL), T(446, 148, "along the", 14, "middle", True, TEAL), T(446, 166, "whole edge", 14, "middle", True, TEAL),
     lab(235, 90, 64, 70, ["Paint across", "the gap"], "middle", color=RED),
     caption("Slide the plastic scraper into the gap to break the paint seal", 286)]
res[7] = W(7, "Break the paint seal", "A close-up of the narrow gap between a window frame on the left and a sash on the right. Blobs of paint bridge the gap. A plastic scraper stands in the gap with a downward arrow showing it run along the whole edge.", b)

# 8 scrape lumps
b = [R(40, 170, 440, 40, "#e2e8f0", "#475569", 2.5, 3),
     "".join(f'<path d="M{x} 170 Q{x + 12} {150 - (x % 3) * 4} {x + 28} 170Z" fill="#ffffff" stroke="#94a3b8" stroke-width="1.8"/>' for x in (80, 190, 300, 400)),
     '<g transform="rotate(-24 170 168)">' + scraper(110, 150) + "</g>", arrow(230, 130, 330, 130, TEAL, 4),
     lab(214, 160, 130, 250, ["Lumps of old paint"], "middle", color=RED, below=True) if False else lab(304, 162, 400, 250, ["Lumps of old paint"], "middle", color=RED, below=True),
     T(150, 250, "Plastic scraper only:", 14, "middle", True, TEAL), T(150, 268, "metal can gouge the frame", 14, "middle", True, RED),
     ]
res[8] = W(8, "Scrape off paint lumps", "The sliding edge of a window frame with white lumps of old paint on it. A plastic scraper is tilted against the edge and pushed along to remove them. A note says to use plastic only, because metal can gouge the frame.", b)

# 9 lubricate: spray onto cloth then wipe
can = R(0, 0, 44, 90, "#38bdf8", "#075985", 2.5, 8) + R(10, -16, 24, 18, "#334155", "#1e293b", 2, 3) + T(22, 52, "SILICONE", 9, "middle", True, "#ffffff")
spray = "".join(f'<line x1="{x}" y1="64" x2="{x + dx}" y2="108" stroke="#7dd3fc" stroke-width="2.5" stroke-linecap="round"/>' for x, dx in ((118, -10), (126, 0), (134, 10)))
spray = "".join(f'<line x1="132" y1="132" x2="{x}" y2="168" stroke="#7dd3fc" stroke-width="2.5" stroke-linecap="round"/>' for x in (140, 160, 180))
b = [divider(), panel_title(130, 66, "1. Spray onto a cloth"), '<g transform="translate(40,96) rotate(90 22 45)">' + can + "</g>", spray, cl(120, 172, "#fef9c3", "#a16207"),
     panel_title(390, 66, "2. Wipe it along the track"), track(296, 190, 190), cl(350, 150, "#fef9c3", "#a16207"), arrow(370, 142, 450, 142, TEAL, 4),
     T(130, 244, "Not directly on the glass", 14, "middle", True, RED), T(390, 244, "A candle also works on wood", 14, "middle", True, INK),
     caption("Use silicone spray, not oil, which attracts dust", 286)]
res[9] = W(9, "Lubricate the tracks", "Two stages. On the left a can of silicone spray is sprayed onto a cloth, not onto the glass. On the right the cloth is wiped along the window track to coat it.", b)

# 10 open and close
b = [sash_window(150, 40, 220, 220, 24), arrow(410, 160, 410, 100, TEAL, 5), arrow(440, 100, 440, 160, TEAL, 5),
     T(80, 140, "Up and down", 14, "middle", True, TEAL), T(80, 158, "several times", 14, "middle", True, TEAL), T(80, 176, "to spread it", 14, "middle", True, TEAL),
     caption("Open and close the window several times", 286)]
res[10] = W(10, "Work the lubricant in", "A sash window with arrows pointing both up and down beside it, to show opening and closing the window several times to spread the lubricant.", b)

# 11 test several positions
def mini(x, lift, label, ok=True):
    return sash_window(x, 90, 120, 120, lift) + T(x + 60, 236, label, 14, "middle", True, INK) + tick(x + 60, 62)
b = [mini(30, 0, "Closed"), mini(200, 24, "Half open"), mini(370, 50, "Fully open"),
     caption("It should move smoothly at every height", 276)]
res[11] = W(11, "Test every position", "Three windows side by side: closed, half open and fully open, each with a green tick, showing the window should move smoothly at every position.", b)

# 12 out of square
sq = R(60, 80, 140, 140, "#e2e8f0", "#475569", 3, 3) + R(72, 92, 116, 116, GLASS, "#0369a1", 2, 1)
rack = poly([(320, 220), (440, 220), (470, 82), (350, 82)], "#e2e8f0", "#475569", 3) + poly([(334, 206), (433, 206), (454, 96), (356, 96)], GLASS, "#0369a1", 2)
b = [divider(), panel_title(130, 66, "Square frame"), sq, tick(130, 246), panel_title(390, 66, "Out of square"), rack, cross(390, 246),
     T(130, 272, "Sash fits all the way round", 13, "middle", True, GREEN), T(390, 272, "Frame has twisted: sash jams", 13, "middle", True, RED)]
res[12] = W(12, "Frame swollen or twisted", "Two window frames. On the left a square frame with a green tick. On the right a frame that has twisted into a slanted shape with a red cross, so the sash jams in it.", b)

save_alts("unstickwindow_alts.json", res)
