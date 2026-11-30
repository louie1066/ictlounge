"""Check-car-tyre-tread-depth diagrams (v120). Writes images/check-car-tyre-tread-depth*.svg and scripts/treaddepth_alts.json."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from repairlib import *

W = writer("check-car-tyre-tread-depth")
res = {}
RUB = "#1f2937"


def wheel(cx, cy, r=96):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{RUB}" stroke="#0f172a" stroke-width="3"/>'
    for a in range(0, 360, 12):  # tread blocks on the outer edge
        x1, y1 = cx + (r - 2) * math.cos(math.radians(a)), cy + (r - 2) * math.sin(math.radians(a))
        x2, y2 = cx + (r - 9) * math.cos(math.radians(a)), cy + (r - 9) * math.sin(math.radians(a))
        o += L(x1, y1, x2, y2, "#4b5563", 3)
    o += f'<circle cx="{cx}" cy="{cy}" r="{r - 40}" fill="url(#gl-steel)" stroke="#475569" stroke-width="3"/>'
    for a in range(0, 360, 72):
        o += L(cx, cy, cx + (r - 46) * math.cos(math.radians(a - 90)), cy + (r - 46) * math.sin(math.radians(a - 90)), "#64748b", 7)
    o += f'<circle cx="{cx}" cy="{cy}" r="12" fill="#94a3b8" stroke="#475569" stroke-width="2.5"/>'
    return o


def hept(cx, cy, r, fill, stroke):
    pts = [(cx + r * math.cos(math.radians(-90 + 360 * k / 7)), cy + r * math.sin(math.radians(-90 + 360 * k / 7))) for k in range(7)]
    return poly(pts, fill, stroke, 2.5)


def coin(cx, cy):
    return hept(cx, cy, 56, "#f59e0b", "#92400e") + hept(cx, cy, 44, "#e5e7eb", "#9ca3af") + T(cx, cy + 8, "20p", 22, "middle", True, "#475569")


def slab(x, y, w, h=70):
    return R(x, y, w, h, RUB, "#0f172a", 2.5, 4) + T(x + w / 2, y + 30, "Tread", 15, "middle", True, "#e5e7eb")


# 0 main
b = [wheel(170, 158, 100), coin(390, 130), tick(390, 220), T(390, 258, "Check the depth", 14, "middle", True, INK) if False else "",
     T(390, 250, "20p coin or gauge", 14, "middle", True, GREEN)]
res[0] = W(0, "Check car tyre tread depth", "A car wheel seen from the side beside a 20p coin, with a green tick and the words 20p coin or gauge, the two ways to check tread depth.", b)

# 1 look over the tyre
b = [wheel(150, 168, 96),
     E(214, 123, 13, 8, "#6b7280", "#d1d5db", 2, -35), P("M214 190 L232 202", "none", "#ef4444", 4),
     R(128, 62, 5, 18, "#e5e7eb", "#6b7280", 1.5, 1) + f'<circle cx="130" cy="60" r="5" fill="#e5e7eb" stroke="#6b7280" stroke-width="1.5"/>',
     lab(222, 118, 300, 108, ["Bulge in the side"], "start", color=RED), lab(232, 200, 300, 206, ["Cut or crack"], "start", color=RED),
     lab(133, 66, 250, 62, ["Nail or stone", "stuck in the tread"], "start", color=RED),
     caption("Look all round each tyre. A bulge or deep cut needs a tyre fitter", 288)]
res[1] = W(1, "Look over each tyre", "A car wheel seen from the side with three problems marked in red: a bulge in the side of the tyre, a cut or crack in the side, and a nail or stone stuck in the tread.", b)

# 2 the 20p test
b = [divider(), panel_title(130, 66, "Good: band hidden"), coin(130, 130), slab(30, 156, 200, 56),
     T(130, 258, "Outer band of the coin", 14, "middle", True, GREEN), T(130, 276, "is hidden: above 1.6 mm", 14, "middle", True, GREEN),
     panel_title(390, 66, "Worn: band visible"), coin(390, 130), slab(290, 190, 200, 40),
     T(390, 258, "Band still shows: at or", 14, "middle", True, RED), T(390, 276, "near the limit, replace soon", 14, "middle", True, RED)]
res[2] = W(2, "The 20p test", "Two 20p coins standing in a tyre groove, with the dark tread covering the lower part of the coin. On the left the tread hides the coin's outer gold band, so the tread is above the legal limit. On the right the band is still visible, so the tyre is at or near the limit.", b)

# 3 where to test
strip = R(50, 88, 420, 130, RUB, "#0f172a", 3, 10) + "".join(R(x, 88, 12, 130, "#0b1220", "none", 0) for x in (150, 250, 350))
pts = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#5eead4" stroke="#0f6b6b" stroke-width="2.5"/>' for y in (120, 190) for x in (156, 256, 356))
b = [strip, pts, hdim(105, 415, 70), T(260, 58, "", 1), T(260, 242, "Central three-quarters of the tyre", 14, "middle", True, TEAL),
     caption("Test 3 places across the middle band and at 3 points round the tyre", 288)]
res[3] = W(3, "Where to test", "The tread of a tyre seen from the front with three main grooves. A double arrow marks the central three-quarters of its width, and teal circles mark three test points across the groove tops in two rows, showing you test at several places around the tyre too.", b)

# 4 tread depth gauge
blocks = R(120, 190, 120, 70, RUB, "#0f172a", 2.5, 3) + R(280, 190, 120, 70, RUB, "#0f172a", 2.5, 3) + R(240, 236, 40, 24, "#111827", "#0f172a", 1.5, 1)
gauge = R(150, 100, 220, 44, "#e2e8f0", "#475569", 2.5, 8) + R(250, 112, 70, 22, "#bbf7d0", "#166534", 1.8, 3) + T(285, 130, "4.5 mm", 14, "middle", True, "#14532d") + R(165, 144, 70, 8, "#94a3b8", "#475569", 1.8, 2) + R(305, 144, 70, 8, "#94a3b8", "#475569", 1.8, 2) + R(256, 144, 8, 100, "#cbd5e1", "#475569", 1.8, 1)
gauge = R(150, 100, 220, 44, "#e2e8f0", "#475569", 2.5, 8) + R(250, 108, 80, 28, "#bbf7d0", "#166534", 1.8, 3) + T(290, 128, "4.5 mm", 15, "middle", True, "#14532d") + R(125, 144, 107, 46, "#94a3b8", "#475569", 1.8, 2) + R(256, 144, 8, 92, "#cbd5e1", "#475569", 1.8, 1)
shift = lambda g: f'<g transform="translate(0 -14)">{g}</g>'
inner = (blocks + gauge + lab(150, 190, 60, 160, ["Foot rests", "on the tread"], "middle") + lab(330, 122, 440, 84, ["Read the depth", "in millimetres"], "middle")
         + arrow(260, 270, 260, 250, TEAL, 3) + T(260, 288, "Pin touches the groove floor", 14, "middle", True, INK))
b = [shift(inner), caption("Press the gauge foot on the tread and push the pin to the groove floor", 292) if False else ""]
b = [shift(blocks + gauge + lab(150, 190, 60, 160, ["Foot rests", "on the tread"], "middle") + lab(330, 122, 440, 84, ["Read the depth", "in millimetres"], "middle")),
     arrow(260, 268, 260, 248, TEAL, 3), T(260, 284, "Pin touches the groove floor", 14, "middle", True, INK)]
res[4] = W(4, "Use a depth gauge", "A tread depth gauge seen from the side over a tyre groove. Its flat foot rests on the top of the tread blocks and its thin pin reaches down to the bottom of the groove, and the display shows the depth in millimetres.", b)

# 5 wear indicators
def groove(cx, h, bump=22):
    o = R(cx - 110, 250 - h, 80, h, RUB, "#0f172a", 2.5, 3) + R(cx + 30, 250 - h, 80, h, RUB, "#0f172a", 2.5, 3) + R(cx - 30, 250 - 4, 60, 4, "#111827", "none", 0)
    o += R(cx - 30, 250 - bump, 60, bump - 4, "#f59e0b", "#92400e", 2, 2)
    return o
b = [divider(), panel_title(130, 66, "Tread above the bar"), groove(130, 70), tick(130, 100) if False else "",
     T(130, 280, "Fine: keep checking", 14, "middle", True, GREEN),
     panel_title(390, 66, "Tread level with the bar"), groove(390, 22),
     T(390, 280, "About 1.6 mm: replace now", 14, "middle", True, RED),
     lab(130, 236, 130, 140, ["Wear bar at the", "bottom of the groove"], "middle") if False else lab(130, 236, 130, 128, ["Wear bar in the", "groove floor"], "middle")]
res[5] = W(5, "Wear indicator bars", "Two cross-sections of a tyre groove with a small raised amber wear bar on the groove floor. On the left the tread blocks stand well above the bar, which is fine. On the right the tread is worn level with the bar, so the tyre is at about 1.6 millimetres and must be replaced.", b)

save_alts("treaddepth_alts.json", res)
