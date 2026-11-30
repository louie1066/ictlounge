"""Bleed-a-radiator diagrams (v115). Writes images/bleed-a-radiator*.svg and scripts/radiator_alts.json.

Views: whole radiator with trapped air, hot/cold comparison, boiler pressure gauge, finding the bleed valve (with close-up),
key on the valve (side view and straight-on view), quarter turn (right way and wrong way), hiss / drops / close in three stages,
before and after.  Run:  python3 scripts/make_radiator_diagrams.py
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
SLUG = "bleed-a-radiator"
BRASS_D = "#7c5a10"

XDEFS = ('<defs>'
         '<linearGradient id="rd-coldtop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7dd3fc"/><stop offset=".38" stop-color="#bae6fd"/>'
         '<stop offset=".55" stop-color="#fdba74"/><stop offset="1" stop-color="#ef4444"/></linearGradient>'
         '<linearGradient id="rd-hot" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fb923c"/><stop offset="1" stop-color="#ef4444"/></linearGradient>'
         '<linearGradient id="rd-cold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfdbfe"/><stop offset="1" stop-color="#7dd3fc"/></linearGradient>'
         '<linearGradient id="rd-brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d365"/><stop offset="1" stop-color="#c98b1a"/></linearGradient>'
         '<linearGradient id="rd-steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f5f9"/><stop offset="1" stop-color="#94a3b8"/></linearGradient>'
         '</defs>')


def lab(px, py, tx, ty, lines, anchor="middle", color=INK, size=13, below=False):
    if isinstance(lines, str):
        lines = [lines]
    ends = ty - size - 2 if below else ty + 7 + (len(lines) - 1) * (size + 3)
    lx = tx
    if anchor == "start":
        lx, ends = tx - 6, ty - 4
    elif anchor == "end":
        lx, ends = tx + 6, ty - 4
    out = (f'<circle cx="{px}" cy="{py}" r="3.5" fill="{TEAL}" stroke="#fff" stroke-width="1.5"/>' + L(px, py, lx, ends, "#64748b", 1.5))
    for i, t in enumerate(lines):
        out += T(tx, ty + i * (size + 3), t, size, anchor, i == 0, color)
    return out


def write(name, title, desc, body, n=None, cap=None, sub=None):
    (OUT / f"{name}.svg").write_text(scene(name, title, desc, [XDEFS] + body, n, cap, sub), encoding="utf-8")
    return name + ".svg", desc


def bleed_valve(x, y):
    """The bleed valve on the end of a radiator: brass body with a small square screw. (x, y) is its top-left corner."""
    return (R(x, y, 16, 18, "url(#rd-brass)", BRASS_D, 1.8, 2) + R(x + 16, y + 4, 9, 10, "#a16207", BRASS_D, 1.5, 1))


def radiator(x, y, w, h, mode="plain", valve=True):
    fill = {"plain": "url(#k-ceramic)", "coldtop": "url(#rd-coldtop)", "hot": "url(#rd-hot)", "cold": "url(#rd-cold)"}[mode]
    out = R(x, y, w, h, fill, "#475569", 2.5, 6)
    n = max(3, int((w - 24) // 16))
    for i in range(n + 1):
        xx = x + 12 + i * (w - 24) / n
        out += L(f"{xx:.1f}", y + 10, f"{xx:.1f}", y + h - 10, "#ffffff", 2, None).replace('/>', ' opacity=".55"/>')
    out += R(x + 4, y - 8, w - 8, 10, "#e2e8f0", "#475569", 2, 3)
    for vx in (x + 18, x + w - 18):
        out += R(vx - 9, y + h, 18, 14, "url(#rd-brass)", BRASS_D, 1.8, 2) + R(vx - 4, y + h + 14, 8, 18, "url(#rd-steel)", "#64748b", 1.5)
    if valve:
        out += bleed_valve(x + w, y + 8)
    return out


def air(cx, cy, n=3, gap=34):
    return "".join(E(cx + i * gap, cy + (6 if i % 2 else 0), 11 - 2 * (i % 2), 7, "#ffffff", "#2563eb", 1.8, 0, .95) for i in range(n))


def key(x, y, rot=0, s=1.0):
    """The radiator key: a steel block with a square hole, and a short handle. (x, y) is the centre of the square hole."""
    g = (R(-14, -14, 28, 28, "url(#rd-steel)", "#475569", 2, 3) + R(-6, -6, 12, 12, "#1e293b", "none", 0, 1)
         + R(14, -7, 52, 14, "url(#rd-steel)", "#475569", 2, 3))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{g}</g>'


def drop(x, y, s=1.0, fill="#38bdf8"):
    return P(f"M{x} {y - 9 * s} C{x + 8 * s} {y} {x + 8 * s} {y + 8 * s} {x} {y + 8 * s} C{x - 8 * s} {y + 8 * s} {x - 8 * s} {y} {x} {y - 9 * s}Z", fill, "#0369a1", 1.5)


def cloth(x, y, w=70, h=26):
    return (P(f"M{x} {y} L{x + w} {y} L{x + w + 8} {y + h} L{x - 8} {y + h}Z", "#ffffff", "#64748b", 2)
            + L(x - 2, y + 9, x + w + 2, y + 9, "#cbd5e1", 1.5) + L(x - 5, y + 18, x + w + 5, y + 18, "#cbd5e1", 1.5))


def wavy(x, y, h=40, color="#94a3b8"):
    return P(f"M{x} {y} q 7 -{h / 4:.0f} 0 -{h / 2:.0f} t 0 -{h / 2:.0f}", "none", color, 2.5)


results = {}

# ======== main picture ========
body = [radiator(50, 78, 290, 124, "coldtop"), air(110, 100, 4, 54),
        key(425, 150, 0, 1.0),
        lab(348, 87, 392, 52, "Bleed valve", "start"),
        lab(120, 98, 120, 52, "Trapped air: cold at the top"),
        lab(425, 162, 425, 214, "Radiator key", "middle", below=True),
        lab(195, 190, 195, 262, "Hot at the bottom", "middle", below=True, color="#b91c1c")]
results[0] = write(SLUG, "Bleed a radiator",
                   "A radiator drawn from the front, blue at the top where air is trapped and red at the bottom where it is hot. White air bubbles sit in the top. Labels point to the small bleed valve at the top corner and show the radiator key beside it.",
                   body)

# ======== 2 find the cold-top radiators ========
body = [radiator(26, 84, 206, 106, "coldtop"), air(66, 104, 3, 44),
        radiator(288, 84, 190, 106, "cold", valve=False),
        tick(34, 60), cross(296, 60),
        T(130, 252, "Cold top, hot bottom", 14, "middle", True, INK), T(130, 270, "Air is trapped: bleed this one", 12, "middle", True, GREEN),
        T(383, 252, "Cold all over", 14, "middle", True, INK), T(383, 270, "A different fault: ask an engineer", 12, "middle", True, RED)]
results[2] = write(f"{SLUG}-step2", "Find the cold-top radiators",
                   "Two radiators side by side. The left one is blue at the top and red at the bottom with air bubbles in the top and a tick, and is labelled cold top and hot bottom, so bleed it. The right one is cold all over with a cross and is labelled a different fault, so ask an engineer.",
                   body, 2)

# ======== 4 pressure gauge ========
cx, cy, r = 150, 160, 80


def pt(v, rad):
    a = math.radians(150 + v / 3 * 240)
    return cx + rad * math.cos(a), cy + rad * math.sin(a)


def arc(v0, v1, rad, col, w):
    x0, y0 = pt(v0, rad)
    x1, y1 = pt(v1, rad)
    return P(f"M{x0:.1f} {y0:.1f} A{rad} {rad} 0 0 1 {x1:.1f} {y1:.1f}", "none", col, w)


g = E(cx, cy, r + 8, r + 8, "url(#k-ceramic)", "#475569", 3) + E(cx, cy, r, r, "#ffffff", "#94a3b8", 1.5)
g += arc(0, 3, r - 8, "#cbd5e1", 8) + arc(1, 1.5, r - 8, "#16a34a", 10)
for v in [i / 2 for i in range(7)]:
    x0, y0 = pt(v, r - 2)
    x1, y1 = pt(v, r - 14 if v % 1 == 0 else r - 10)
    g += L(f"{x0:.1f}", f"{y0:.1f}", f"{x1:.1f}", f"{y1:.1f}", "#334155", 2)
for v in range(4):
    x, y = pt(v, r - 30)
    g += T(f"{x:.1f}", f"{y + 5:.1f}", str(v), 15, "middle", True, INK)
nx, ny = pt(1.2, r - 18)
g += L(cx, cy, f"{nx:.1f}", f"{ny:.1f}", "#b91c1c", 4) + E(cx, cy, 7, 7, "#334155", "#1e293b", 1.5) + T(cx, cy + 36, "bar", 13, "middle", True, MUTE)
body = [g,
        L(285, 96, 305, 96, "#b91c1c", 4) + T(318, 92, "Needle", 14, "start", True, INK), T(318, 109, "Write the number down", 13, "start", False, MUTE),
        R(285, 150, 20, 12, "#16a34a", "#166534", 1.5, 2) + T(318, 152, "Green band", 14, "start", True, INK),
        T(318, 169, "Usual range when cold,", 13, "start", False, MUTE), T(318, 185, "about 1 to 1.5 bar", 13, "start", False, MUTE),
        T(318, 205, "(your boiler manual", 13, "start", False, MUTE), T(318, 221, "gives the right range)", 13, "start", False, MUTE)]
results[4] = write(f"{SLUG}-step4", "Read the boiler pressure",
                   "A round boiler pressure gauge numbered 0 to 3 bar with a green band between 1 and 1.5 bar and a red needle pointing inside the green band. Notes on the right say to write the number down and that the green band is the usual range when the system is cold, but the boiler manual gives the right range.",
                   body, 4)

# ======== 5 find the bleed valve ========
inner = (R(296, 96, 40, 100, "#ffffff", "#475569", 3, 4) + L(312, 104, 312, 188, "#e2e8f0", 3)
         + R(336, 118, 52, 46, "url(#rd-brass)", BRASS_D, 3, 4) + R(388, 126, 28, 30, "#a16207", BRASS_D, 3, 2)
         + R(394, 132, 16, 18, "#78350f", "none", 0, 1))
body = [T(30, 62, "Bleed valve: top corner, at one end", 14, "start", True, TEAL),
        radiator(30, 76, 230, 118, "plain"),
        L(286, 86, 336, 112, TEAL, 2.5, "5 4"),
        zoom_ring(405, 146, 74, inner, "Close-up of the bleed valve"),
        cross(30, 258), T(48, 263, "Not these big valves at the bottom", 13, "start", True, RED)]
results[5] = write(f"{SLUG}-step5", "Find the bleed valve",
                   "A radiator seen from the front with a dashed line from a small brass valve at its top corner to a magnified close-up of the valve showing a brass body and a small square screw. A cross and a note say not to use the big valves at the bottom.",
                   body, 5)

# ======== 6 key on the valve: side view and straight-on view ========
left = (T(130, 58, "Side view", 14, "middle", True, MUTE)
        + R(40, 74, 48, 126, "#ffffff", "#475569", 3, 4)
        + R(88, 100, 34, 36, "url(#rd-brass)", BRASS_D, 2, 3) + R(122, 108, 18, 20, "#a16207", BRASS_D, 2, 2)
        + R(168, 96, 26, 44, "url(#rd-steel)", "#475569", 2, 4) + R(194, 110, 54, 16, "url(#rd-steel)", "#475569", 2, 4)
        + T(178, 76, "Push on straight", 12, "middle", True, TEAL) + arrow(196, 86, 150, 86)
        + cloth(92, 150, 64, 24) + T(128, 222, "Hold a cloth under the valve", 12, "middle", True, INK)
        + L(124, 208, 124, 180, "#64748b", 1.5))
right = (T(390, 58, "Looking straight at it", 14, "middle", True, MUTE)
         + L(260, 52, 260, 232, "#e2e8f0", 2)
         + E(360, 140, 52, 52, "url(#rd-brass)", BRASS_D, 3)
         + R(318, 96, 84, 84, "url(#rd-steel)", "#475569", 3, 6) + R(334, 112, 52, 52, "#a16207", BRASS_D, 2, 2)
         + R(400, 128, 72, 24, "url(#rd-steel)", "#475569", 3, 5)
         + T(390, 210, "The square hole fits snugly", 13, "middle", True, INK) + T(390, 227, "over the square screw", 13, "middle", True, INK))
results[6] = write(f"{SLUG}-step6", "Fit the key and hold a cloth",
                   "Two views of fitting the radiator key. On the left, a side view shows the key about to be pushed straight on to the small square screw of the brass valve, with a folded cloth held underneath to catch drips. On the right, a view straight on shows the key's square hole fitting snugly over the square screw.",
                   [left, right], 6)

# ======== 7 quarter turn: right way and wrong way ========
cx0, cy0 = 120, 150
ghost = f'<g opacity=".35">{key(cx0, cy0, -90, 1.0)}</g>'
left = (E(cx0, cy0, 50, 50, "url(#rd-brass)", BRASS_D, 3) + R(cx0 - 15, cy0 - 15, 30, 30, "#a16207", BRASS_D, 2, 2)
        + ghost + key(cx0, cy0, 180, 1.0)
        + curve_arrow(cx0, cy0, 96, -90, -180, TEAL, 5)
        + tick(36, 70)
        + T(150, 252, "Turn slowly, anticlockwise (left)", 13, "middle", True, INK) + T(150, 269, "about a quarter turn", 13, "middle", True, INK))
right = (L(270, 52, 270, 240, "#e2e8f0", 2)
         + R(340, 150, 52, 46, "url(#rd-brass)", BRASS_D, 2, 3) + E(366, 150, 12, 5, "#1e293b", "none", 0)
         + P("M356 146 Q 320 128 304 96", "none", "#38bdf8", 4) + P("M360 144 Q 336 120 340 88", "none", "#38bdf8", 4) + P("M352 148 Q 308 148 288 126", "none", "#38bdf8", 4)
         + drop(304, 100) + drop(342, 92, .8) + drop(290, 130, .8)
         + P("M376 142 Q 410 120 424 100", "none", "#94a3b8", 3, 1).replace('/>', ' stroke-dasharray="5 4"/>')
         + R(414, 76, 22, 26, "#a16207", BRASS_D, 2, 2)
         + cross(480, 70)
         + T(395, 252, "Never unscrew it all the way:", 13, "middle", True, RED) + T(395, 269, "the screw comes out, water sprays", 13, "middle", True, RED))
results[7] = write(f"{SLUG}-step7", "Open the valve a little",
                   "Two views of the radiator valve straight on. On the left, a faded key shows the start position and a solid key a quarter turn to the left, with a curved arrow marking the anticlockwise turn and a tick. On the right, a crossed picture shows the screw unscrewed completely and water spraying out, with a note never to unscrew it all the way.",
                   [left, right], 7)

# ======== 8 hiss, drops, close ========
panels = []
for i, cxp in enumerate((87, 260, 433)):
    x = cxp - 50
    p = (R(x - 24, 96, 24, 80, "#ffffff", "#475569", 2.5, 3) + R(x, 114, 30, 34, "url(#rd-brass)", BRASS_D, 2, 3) + R(x + 30, 121, 14, 20, "#a16207", BRASS_D, 2, 2)
         + R(x + 38, 112, 24, 38, "url(#rd-steel)", "#475569", 2, 4) + R(x + 62, 124, 36, 14, "url(#rd-steel)", "#475569", 2, 4)
         + cloth(x - 8, 168, 70, 22))
    if i == 0:
        p += wavy(x + 46, 106, 44) + wavy(x + 58, 106, 36) + wavy(x + 70, 106, 44) + T(x + 58, 52, "sssss", 14, "middle", True, MUTE)
    elif i == 1:
        p += drop(x + 36, 160) + drop(x + 22, 176, .8)
    else:
        p += curve_arrow(x + 50, 132, 40, -150, -30, TEAL, 4) + tick(cxp, 76)
    panels.append(p)
caps = [("1  Hissing", "Air escapes. Hold still."), ("2  Hissing stops", "A few drops of water appear."), ("3  Close it now", "Turn clockwise until snug.")]
txt = "".join(T(c, 226, a, 14, "middle", True, INK) + T(c, 244, b, 12, "middle", False, MUTE) for c, (a, b) in zip((87, 260, 433), caps))
results[8] = write(f"{SLUG}-step8", "Let the air out, then close",
                   "Three panels showing the valve with the key on it and a cloth underneath. In the first, wavy lines show air hissing out. In the second, the hissing has stopped and a few drops of water appear. In the third, a curved arrow shows turning the key clockwise to close the valve, with a tick.",
                   panels + [L(173, 56, 173, 214, "#e2e8f0", 2), L(347, 56, 347, 214, "#e2e8f0", 2), txt], 8)

# ======== 11 before and after ========
body = [radiator(24, 88, 190, 100, "coldtop"), air(62, 108, 3, 40),
        radiator(290, 88, 186, 100, "hot"),
        arrow(240, 140, 284, 140, TEAL, 4),
        T(119, 250, "Before: cold at the top", 14, "middle", True, INK),
        T(383, 250, "After: hot all over", 14, "middle", True, INK), tick(383, 272, GREEN),
        T(262, 128, "bleed", 12, "middle", True, TEAL)]
results[11] = write(f"{SLUG}-step11", "Check the heat",
                    "Two radiators side by side. On the left, labelled before, the top is blue and cold with air bubbles. On the right, labelled after, the whole radiator is red and hot, with a tick. An arrow between them is labelled bleed.",
                    body, 11)

(Path(__file__).resolve().parent / "radiator_alts.json").write_text(json.dumps({str(k): list(v) for k, v in results.items()}, indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", sorted(results))
