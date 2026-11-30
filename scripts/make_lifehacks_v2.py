"""Life Hacks diagrams (v2): only on steps where a picture helps, with zoom close-ups."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from xmas_common import *  # noqa
from kitchenlib import _clip  # noqa

SKIN = "#f3cdb0"
SKINE = "#a8715b"


def finger(x, y, w=18, h=54, rot=0):
    return E(x, y, w / 2, h / 2, SKIN, SKINE, 2, rot)


def hand_pinch(x, y, rot=0):
    """Thumb and finger pinching something at (x, y)."""
    return (f'<g transform="rotate({rot} {x} {y})">' + E(x - 7, y + 26, 8, 28, SKIN, SKINE, 2, 12) + E(x + 7, y + 26, 8, 28, SKIN, SKINE, 2, -12) + "</g>")


def butter_cube(x, y, s=22):
    return (R(x, y, s, s, "url(#k-butter)", "#ca8a04", 1.5, 2) + P(f"M{x} {y} L{x + 8} {y - 8} L{x + s + 8} {y - 8} L{x + s} {y}Z", "#fff7c2", "#ca8a04", 1.5)
            + P(f"M{x + s} {y} L{x + s + 8} {y - 8} L{x + s + 8} {y + s - 8} L{x + s} {y + s}Z", "#f2c94c", "#ca8a04", 1.5))


def glass_up(x, y, w=60, h=84, warm=True, inverted=False):
    if inverted:
        d = f"M{x} {y} L{x + w} {y} L{x + w - 6} {y + h} L{x + 6} {y + h}Z"
    else:
        d = f"M{x} {y} L{x + w} {y} L{x + w - 6} {y + h} L{x + 6} {y + h}Z"
    return f'<path d="{d}" fill="url(#k-glassg)" stroke="#64748b" stroke-width="2.5" opacity=".95"/>'


def lemon(cx, cy, r=34, rot=0):
    return (f'<g transform="rotate({rot} {cx} {cy})">' + E(cx - r * 1.12, cy, 6, 5, "url(#k-lemon)", "#ca8a04", 2) + E(cx + r * 1.12, cy, 6, 5, "url(#k-lemon)", "#ca8a04", 2)
            + E(cx, cy, r * 1.15, r * .85, "url(#k-lemon)", "#ca8a04", 2.5) + E(cx - r * .3, cy - r * .35, r * .35, r * .18, "#ffffff88", "none", 0) + "</g>")


def lemon_half(cx, cy, r=36):
    out = [E(cx, cy, r, r, "#fde047", "#ca8a04", 3), E(cx, cy, r - 6, r - 6, "#fef9c3", "none", 0)]
    import math
    for i in range(8):
        a = i * math.pi / 4
        out.append(L(cx + 4 * math.cos(a), cy + 4 * math.sin(a), cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a), "#fde68a", 3))
    return "".join(out)


def shirt(cx, cy, s=1.0, fill="url(#k-fabric)", wrinkles=False, hang=False):
    d = (f"M{cx - 14 * s} {cy - 58 * s} L{cx - 46 * s} {cy - 44 * s} L{cx - 84 * s} {cy - 4 * s} L{cx - 64 * s} {cy + 12 * s} L{cx - 44 * s} {cy - 14 * s} "
         f"L{cx - 46 * s} {cy + 62 * s} L{cx + 46 * s} {cy + 62 * s} L{cx + 44 * s} {cy - 14 * s} L{cx + 64 * s} {cy + 12 * s} L{cx + 84 * s} {cy - 4 * s} "
         f"L{cx + 46 * s} {cy - 44 * s} L{cx + 14 * s} {cy - 58 * s} Q{cx} {cy - 40 * s} {cx - 14 * s} {cy - 58 * s}Z")
    out = [P(d, fill, "#3b6cb5", 2.5)]
    out.append(P(f"M{cx - 14 * s} {cy - 58 * s} L{cx - 2 * s} {cy - 38 * s} L{cx - 18 * s} {cy - 36 * s}Z M{cx + 14 * s} {cy - 58 * s} L{cx + 2 * s} {cy - 38 * s} L{cx + 18 * s} {cy - 36 * s}Z", "#ffffff", "#3b6cb5", 1.5))
    out += [L(cx, cy - 36 * s, cx, cy + 60 * s, "#3b6cb5", 1.2, "3 4")]
    if wrinkles:
        for dx, dy in ((-30, 0), (20, 20), (-14, 38), (30, -20), (0, 8)):
            out.append(P(f"M{cx + dx * s} {cy + dy * s} l8 -6 l8 6 l8 -6", stroke="#3b6cb5", sw=1.6, op=.8))
    return "".join(out)


def hanger(cx, y, s=1.0):
    return (P(f"M{cx} {y} q0 -10 8 -12 q8 -2 8 -10", stroke="#64748b", sw=3) + P(f"M{cx - 56 * s} {y + 24 * s} L{cx} {y} L{cx + 56 * s} {y + 24 * s}Z", "none", "#64748b", 3))


def phone(x, y, w=62, h=116, back=False, screen=True):
    out = [shadow(x + w / 2, y + h + 5, w / 2, 4), R(x, y, w, h, "#1e293b", "#0f172a", 2.5, 10)]
    if back:
        out += [R(x + 5, y + 5, w - 10, h - 10, "#475569", "none", 0, 7), E(x + 17, y + 18, 8, 8, "#0f172a", "#94a3b8", 1.5)]
    elif screen:
        out.append(R(x + 5, y + 9, w - 10, h - 20, "#7dd3fc", "none", 0, 4))
    return "".join(out)


def tub(x, y, w=110, h=84, fill="#fbcfe8", level=.8, lid=False):
    d = f"M{x} {y} L{x + 8} {y + h} L{x + w - 8} {y + h} L{x + w} {y}Z"
    _clip[0] += 1
    cid = f"c{_clip[0]}"
    out = [shadow(x + w / 2, y + h + 5, w / 2, 4), f'<path d="{d}" fill="#dbeafe" stroke="#475569" stroke-width="2.5"/>',
           f'<clipPath id="{cid}"><path d="{d}"/></clipPath>',
           f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y + h * (1 - level):.1f}" width="{w}" height="{h}" fill="{fill}"/></g>',
           R(x + w * .25, y + h * .35, w * .5, h * .35, "#ffffffaa", "none", 0, 4) if lid else ""]
    out.append(R(x - 4, y - 5, w + 8, 8, "#ffffff", "#475569", 2, 3) if lid else "")
    return "".join(out)


def pad_top(x, y, w, h, fill="#cbd5e1"):
    return R(x, y, w, h, fill, "#64748b", 2, 3) + "".join(L(x + 6, y + 6 + i * 10, x + w - 6, y + 6 + i * 10, "#94a3b8", 1.5) for i in range(max(1, int((h - 8) // 10))))


def bottle(x, y, w=44, h=70):
    return (shadow(x + w / 2, y + h + 5, w / 2, 3) + R(x, y + 14, w, h - 14, "#e0f2fe", "#64748b", 2.5, 8) + R(x + 10, y - 2, w - 20, 18, "url(#k-steel)", "#475569", 2, 3)
            + R(x + w - 6, y + 2, 22, 8, "url(#k-steel)", "#475569", 2, 3) + R(x + 4, y + 36, w - 8, h - 46, "#7cc8f0", "none", 0, 4))


# =============================== soften butter ==========================================================
G = Guide("soften-butter-quickly")
G.main("Soften butter quickly", "A plate of small butter cubes with a warm drinking glass turned upside down over some of them.",
       [worktop(), R(70, 206, 280, 14, "url(#k-ceramic)", "#94a3b8", 2.5, 7)] + [butter_cube(100 + i * 36, 184) for i in range(6)] + [glass_up(370, 138, 56, 84, True, True), steam(398, 124, 2, 24, .4)],
       cap="Soft butter in minutes", sub="Cubes, warm glass, or just a little patience")

G.step(2, "Cut into cubes", "Butter cut into small cubes on a chopping board, with a bracket showing each cube is about 1 centimetre across.",
       "Cut it into cubes about 1 cm across and spread them out on a plate.",
       [worktop(), board(60, 206, 300, 16), butter_cube(100, 176), butter_cube(140, 176), butter_cube(180, 176), butter_cube(220, 176), knife(300, 150, 80, 8),
        P("M96 160 L96 154 L124 154 L124 160", stroke=TEAL, sw=3), T(110, 144, "about 1 cm", 13, "middle", True, TEAL), T(420, 140, "Small cubes soften", 13, "middle", True), T(420, 158, "much faster", 13, "middle", True)],
       "Small cubes soften faster")

G.step(6, "Use a warm glass", "A glass filled with hot tap water for two minutes, then emptied and dried and turned upside down over butter cubes on a plate for five minutes.",
       "Put the warm, dry glass upside down over the butter for 5 minutes.",
       [worktop(), R(90, 206, 240, 14, "url(#k-ceramic)", "#94a3b8", 2.5, 7)] + [butter_cube(130 + i * 36, 184) for i in range(4)] + [glass_up(112, 130, 190, 88, True, True) if False else P("M112 218 L124 120 L296 120 L308 218Z", "#fde7d055", "#64748b", 3), steam(210, 110, 3, 26, .4),
        clock(410, 90, 32, 5, "5 minutes"), pill(410, 168, "Hot tap water, not boiling", "#fff7ed", AMBER, AMBER, 12), T(410, 196, "Dry the glass first", 13, "middle", True)],
       "Warm glass traps the heat")

G.step(7, "Press to test", "A finger pressing a butter cube, with a magnified view of a cube that dents but holds its shape and another that has melted.",
       "Press a cube with your finger. It is ready when it dents easily but still holds its shape.",
       [worktop(), R(60, 206, 150, 14, "url(#k-ceramic)", "#94a3b8", 2.5, 7), butter_cube(110, 184, 26), finger(122, 140, 20, 60, 8), arrow(150, 120, 140, 160, TEAL, 3) if False else "",
        zoom_ring(290, 126, 56, R(250, 122, 80, 40, "url(#k-butter)", "#ca8a04", 2, 6) + E(290, 122, 26, 8, "#e8b930", "#ca8a04", 2) + E(290, 104, 12, 30, SKIN, SKINE, 2), None),
        tick(290, 206, GREEN), T(290, 250, "Dents, holds shape", 12, "middle", True, GREEN),
        zoom_ring(430, 126, 56, E(430, 150, 56, 14, "#fde68a", "#ca8a04", 2) + E(430, 140, 40, 10, "#fef3b0", "none", 0), None),
        cross(430, 206, RED), T(430, 250, "Too soft: melting", 12, "middle", True, RED)],
       "Dent, don't squash")
if __name__ == "__main__":
    pass

# =============================== thread a needle ========================================================
GT = Guide("thread-a-needle-easily")
GT.main("Thread a needle", "A needle held up against a pale card with a thread about to pass through the eye, lit from above.",
        [E(250, 200, 160, 12, "#e2e8f0", "#cbd5e1", 0, 0, .0), R(160, 70, 200, 130, "#ffffff", "#cbd5e1", 2.5, 8), L(260, 92, 260, 184, "#94a3b8", 4), E(260, 100, 4, 9, "#ffffff", "#64748b", 2),
         P("M360 120 Q330 108 266 100", stroke="#dc2626", sw=3), hand_pinch(256, 150, 0)], cap="Needle in front of pale card", sub="Good light, pale background")

GT.step(2, "Cut at an angle", "A close-up comparing a frayed thread end that is hard to thread with a clean angled cut that goes through easily.",
        "Cut at an angle so the end is clean, not frayed.",
        [zoom_ring(150, 130, 62, P("M60 130 L170 130", stroke="#dc2626", sw=10) + P("M170 126 l12 -8 M170 130 l16 -2 M170 134 l12 8 M168 130 l10 -14", stroke="#dc2626", sw=2), None),
         cross(150, 214, RED), T(150, 240, "Frayed: hard to thread", 13, "middle", True, RED),
         zoom_ring(370, 130, 62, P("M280 130 L390 130", stroke="#dc2626", sw=10) + P("M388 122 L410 134 L388 138Z", "#dc2626", "#dc2626", 1), None),
         tick(370, 214, GREEN), T(370, 240, "Clean angled cut", 13, "middle", True, GREEN),
         ],
        "Sharp scissors give a clean end")

GT.step(4, "Light behind, pale card", "A needle held between a thumb and finger with the eye facing a lamp and a plain pale card behind it so the eye stands out.",
        "Hold the needle between your thumb and finger with the eye facing the light. Put a plain pale card behind it.",
        [R(280, 70, 160, 130, "#ffffff", "#cbd5e1", 2.5, 8), T(360, 222, "Plain pale card", 13, "middle", True), L(220, 80, 220, 170, "#64748b", 4), E(220, 90, 3.5, 8, "#ffffff", "#64748b", 2),
         E(205, 190, 8, 28, SKIN, SKINE, 2, 12), E(235, 190, 8, 28, SKIN, SKINE, 2, -12),
         P("M90 80 Q112 60 134 80 L130 100 L94 100Z", "#fde68a", "#ca8a04", 2.5), L(112, 100, 112, 112, "#64748b", 3),
         L(150, 84, 190, 86, "#fbbf24", 3), L(150, 96, 190, 96, "#fbbf24", 3), L(148, 108, 188, 106, "#fbbf24", 3), T(112, 140, "Good light", 13, "middle", True),
         T(220, 250, "Eye faces the light", 13, "middle", True)],
        "Eye facing the light")

GT.step(5, "Push the thread through", "A close-up of the thread being pushed through the eye of the needle while held close to its end.",
        "Hold the thread close to its end and push it through the eye.",
        [zoom_ring(160, 140, 76, L(130, 70, 130, 230, "#94a3b8", 18) + E(130, 100, 5, 20, "#ffffff", "#64748b", 3) + P("M240 112 L136 100", stroke="#dc2626", sw=5) + P("M240 112 L236 120", stroke="#dc2626", sw=5), "Needle eye, close up"),
         P("M470 150 Q380 150 300 124", stroke="#dc2626", sw=5), arrow(330, 130, 262, 112, TEAL, 4), T(390, 200, "Hold the thread near its end", 13, "middle", True), T(390, 218, "and push it through", 13, "middle", True)],
        "Short length is easier to control")

# =============================== door slamming ==========================================================
GD = Guide("stop-a-door-slamming")
GD.main("Stop a door slamming", "A door frame seen from the side with three small self-adhesive pads stuck down the edge where the door closes.",
        [R(90, 50, 24, 186, "#cbd5e1", "#64748b", 2.5, 3), R(114, 50, 90, 186, "url(#k-woodh)", "#8a5a25", 3, 3), R(174, 140, 10, 28, "#94a3b8", "#475569", 2, 5)]
        + [R(96, y, 12, 14, "#1e293b", "#0f172a", 1.5, 3) for y in (64, 136, 208)], cap="Three pads quieten the door", sub="Top, middle and bottom of the frame edge")

GD.step(1, "Find the contact point", "A view from above showing the closing door edge touching the door frame stop at the contact point.",
        "Close the door slowly and see where it touches the frame. This is where the pads go.",
        [R(60, 150, 150, 26, "#cbd5e1", "#64748b", 2.5, 3), T(135, 196, "Door frame", 13, "middle", True), R(230, 90, 26, 130, "url(#k-woodh)", "#8a5a25", 3, 3), P("M243 220 q-70 -10 -110 -70", stroke="#64748b", sw=3, op=.0),
         arrow(330, 150, 262, 150, TEAL, 4), T(360, 144, "Door closing", 13, "start", True),
         zoom_ring(400, 214, 40, R(360, 190, 40, 50, "#cbd5e1", "#64748b", 2, 2) + R(400, 190, 40, 50, "url(#k-woodh)", "#8a5a25", 2, 2) + E(400, 215, 6, 6, "#dc2626", "none", 0), None),
         callout(214, 163, 120, 118, "Contact point", "start", "#dc2626")],
        "Watch where wood meets wood")

GD.step(4, "Stick the pads on", "The edge of a door frame with one pad near the top, one in the middle and one near the bottom.",
        "Peel the backing off and stick one pad near the top, one in the middle and one near the bottom of the frame edge.",
        [R(160, 60, 36, 190, "#cbd5e1", "#64748b", 2.5, 3), R(196, 60, 120, 190, "#ffffffaa", "#e2e8f0", 1.5, 3)] + [R(168, y, 20, 18, "#1e293b", "#0f172a", 1.5, 4) for y in (76, 146, 216)]
        + [callout(178, 85, 270, 90, "Near the top", "start"), callout(178, 155, 270, 160, "In the middle", "start"), callout(178, 225, 270, 230, "Near the bottom", "start"),
           T(420, 130, "2 to 3 mm thick", 13, "middle", True), T(420, 148, "felt or rubber", 13, "middle", True)],
        "Space them evenly")

GD.step(6, "Test the door", "A view from above of the closed door resting on the pad with a small gap, and a tick showing the latch still clicks.",
        "Close the door. It should shut quietly and the latch should still click. If it does not latch, use thinner pads.",
        [R(60, 150, 150, 26, "#cbd5e1", "#64748b", 2.5, 3), R(214, 150, 8, 26, "#1e293b", "#0f172a", 1.5, 2), R(222, 90, 26, 130, "url(#k-woodh)", "#8a5a25", 3, 3),
         zoom_ring(400, 130, 62, R(340, 100, 60, 60, "#cbd5e1", "#64748b", 3, 2) + R(400, 100, 12, 60, "#1e293b", "#0f172a", 2, 3) + R(412, 100, 60, 60, "url(#k-woodh)", "#8a5a25", 3, 2) + R(396, 132, 30, 10, "#94a3b8", "#475569", 2, 3), None),
         tick(150, 226), T(150, 250, "Shuts quietly, latch clicks", 13, "middle", True, GREEN), T(400, 222, "Too thick? Use thinner pads", 13, "middle", True, RED)],
        "Quiet, but still latches")

# =============================== wet phone ==============================================================
GP = Guide("dry-a-wet-phone-safely")
GP.main("Dry a wet phone", "A phone resting upright beside a window in dry air, with a clock showing 24 hours.",
        [worktop(), phone(200, 100, 70, 122), R(330, 50, 100, 120, "#e0f2fe", "#64748b", 3, 4), L(380, 50, 380, 170, "#64748b", 3), L(330, 110, 430, 110, "#64748b", 3), clock(130, 150, 32, 60, None)],
        cap="Dry slowly and safely", sub="Let it dry for at least 24 hours")

GP.step(3, "Case off, open the SIM tray", "The back of a phone with its case being taken off and a SIM tray pulled out with an ejector pin.",
        "Switch it off, take off the case and open the SIM tray if your phone has one.",
        [phone(170, 80, 74, 136, True), R(160, 70, 94, 156, "none", "#94a3b8", 2.5, 14), arrow(280, 90, 340, 70, TEAL, 3), T(380, 76, "Case off", 13, "middle", True),
         R(240, 150, 16, 6, "#e2e8f0", "#475569", 1, 2) if False else "", R(244, 160, 24, 8, "#e2e8f0", "#475569", 1.5, 2), L(300, 164, 268, 164, "#64748b", 3), T(380, 168, "Ejector pin opens", 13, "middle", True), T(380, 186, "the SIM tray", 13, "middle", True),
         T(207, 250, "Power off first", 13, "middle", True, RED)],
        "Power off, then open up")

GP.step(5, "Tap the water out", "A phone held with the charging port facing down and tapped gently onto a folded soft cloth so water runs out.",
        "Hold the phone with the charging port facing down and tap it gently against a folded soft cloth to let water out.",
        [worktop(), R(160, 206, 170, 16, "#bfdbfe", "#3b6cb5", 2.5, 6), P("M170 214 H320", stroke="#93c5fd", sw=2), phone(210, 60, 66, 122, False, True), R(232, 178, 22, 6, "#94a3b8", "#475569", 1.5, 2),
         arrow(243, 128, 243, 168, TEAL, 3) if False else "", P("M243 186 q-4 8 0 14 M254 186 q-4 8 0 14", stroke="#7cc8f0", sw=3), arrow(340, 120, 340, 170, TEAL, 4), T(400, 140, "Gently", 14, "middle", True, TEAL),
         callout(243, 181, 196, 120, "Charging port faces down", "end"), T(245, 256, "Folded soft cloth", 13, "middle", True)],
        "Gentle taps, never shake")

def cross_label(x, y, text):
    return cross(x, y, RED) + T(x, y + 30, text, 13, "middle", True, RED)


GP.step(6, "Leave it to dry", "A phone standing in a dry airy place with a clock showing at least 24 hours, beside a bowl of rice and a heater that are both crossed out.",
        "Leave the phone in a dry, airy place for at least 24 hours, or 48 hours if it was in a drink. Do not put it in rice or near heat.",
        [worktop(), phone(36, 100, 66, 122), clock(200, 110, 36, 60, "24 hours or more"), T(200, 180, "48 hours if it fell in a drink", 12, "middle", False, MUTE),
         bowl(290, 160, 90, 62, "#ffffff", .8, items="".join(E(300 + (i * 13) % 70, 190 + (i * 7) % 24, 1.8, 1.4, "#cbd5e1", "none", 0) for i in range(18))), cross(335, 178, RED), T(335, 256, "No rice", 13, "middle", True, RED),
         R(410, 150, 70, 72, "#94a3b8", "#475569", 2.5, 6)] + [L(420 + i * 14, 158, 420 + i * 14, 214, "#475569", 3) for i in range(4)] + [cross(445, 186, RED), T(445, 256, "No heat", 13, "middle", True, RED)],
        "Airy, dry and cool")

# =============================== ice cream ==============================================================
GI = Guide("stop-ice-cream-going-icy")
GI.main("Ice cream that stays smooth", "An open tub of pink ice cream with a layer of paper pressed flat on top and the lid beside it.",
        [worktop(), tub(130, 120, 150, 102, "#fbcfe8", .85), P("M134 150 L274 150", stroke="#ffffff", sw=5), R(300, 190, 90, 12, "#ffffff", "#475569", 2, 4), T(345, 180, "Lid", 13, "middle", True),
         callout(204, 150, 330, 120, "Paper pressed on", "start")], cap="No ice crystals", sub="Cover the surface, then close the lid")

GI.step(3, "Press paper onto the surface", "Two magnified views of the top of the ice cream: with a gap under the paper where ice crystals form, and with the paper pressed flat with no gap.",
        "Press the paper or cling film onto the surface so there is no gap.",
        [zoom_ring(140, 130, 64, R(60, 100, 160, 50, "#fbcfe8", "none", 0) + P("M60 100 Q140 70 220 100", "#ffffff", "#94a3b8", 3) + "".join(E(90 + i * 22, 90, 4, 4, "#bfe9fd", "#7cc8f0", 1.5) for i in range(6)), None),
         cross(140, 214, RED), T(140, 240, "Gap: ice crystals form", 13, "middle", True, RED),
         zoom_ring(380, 130, 64, R(300, 100, 160, 50, "#fbcfe8", "none", 0) + R(300, 96, 160, 5, "#ffffff", "#94a3b8", 2, 0), None),
         tick(380, 214, GREEN), T(380, 240, "Pressed flat: no gap", 13, "middle", True, GREEN)],
        "No air, no ice crystals")

GI.step(5, "Store it at the back", "A freezer with the tub at the back of the shelf where it stays coldest, and the door shelf marked as warmer.",
        "Store the tub at the back of the freezer, not in the door.",
        [R(100, 50, 250, 180, "url(#k-steel)", "#475569", 3, 10), R(112, 62, 226, 156, "#eef6ff", "#94a3b8", 2, 6), L(112, 140, 338, 140, "#94a3b8", 3), tub(180, 96, 70, 44, "#fbcfe8", .8, True),
         R(352, 62, 60, 156, "#e2e8f0", "#475569", 2.5, 6), T(382, 130, "Door", 12, "middle", True, RED), T(382, 146, "is warmer", 12, "middle", True, RED),
         cross(382, 176, RED), callout(215, 118, 262, 88, "Coldest spot", "start", GREEN), tick(215, 186, GREEN)],
        "Back of the freezer stays coldest")

# =============================== rug slipping ===========================================================
GR = Guide("stop-a-rug-slipping")
GR.main("Stop a rug slipping", "A rug from above with a non-slip pad underneath showing at the edges.",
        [R(100, 56, 320, 180, "#e2e8f0", "#94a3b8", 2.5, 6), pad_top(112, 68, 296, 156, "#cbd5e1"), R(130, 80, 260, 132, "#fb7185", "#9f1239", 3, 6)] + [L(140, 94 + i * 24, 380, 94 + i * 24, "#fecdd3", 3) for i in range(5)],
        cap="Rug and pad from above", sub="The pad sits just inside the rug")

GR.step(4, "Cut the pad smaller", "A rug from above with the pad underneath marked 2.5 centimetres smaller than the rug on every side.",
        "Cut the pad about 2.5 cm (1 inch) smaller than the rug on every side so it does not show.",
        [R(80, 60, 300, 170, "#fb7185", "#9f1239", 3, 6), R(104, 84, 252, 122, "#cbd5e1", "#475569", 2.5, 4, ), T(230, 150, "Pad", 16, "middle", True, "#334155"), arrow(104, 150, 82, 150, TEAL, 3), arrow(356, 150, 378, 150, TEAL, 3), arrow(230, 84, 230, 62, TEAL, 3), arrow(230, 206, 230, 228, TEAL, 3),
         T(430, 126, "2.5 cm (1 inch)", 13, "middle", True, TEAL), T(430, 144, "smaller on", 13, "middle", True), T(430, 162, "every side", 13, "middle", True)],
        "Pad stays hidden under the rug")

GR.step(5, "Smooth from the middle out", "A non-slip pad lying on the floor with arrows pointing from the middle outwards to the edges to flatten wrinkles.",
        "Lay the pad flat on the floor. Smooth it from the middle out so there are no wrinkles.",
        [pad_top(60, 62, 320, 160, "#cbd5e1"), arrow(220, 142, 110, 142, TEAL, 4), arrow(220, 142, 330, 142, TEAL, 4), arrow(220, 142, 220, 84, TEAL, 4), arrow(220, 142, 220, 200, TEAL, 4), E(220, 142, 8, 8, TEAL, "#ffffff", 2),
         T(445, 140, "Middle", 13, "middle", True, TEAL), T(445, 158, "to the edges", 13, "middle", True, TEAL)],
        "No wrinkles or air pockets")

GR.step(6, "Place the rug on top", "A side view of the corner of the rug lying over the pad, with the pad stopping about 2.5 centimetres short of the rug edge.",
        "Put the rug on top of the pad. Centre it and straighten the edges.",
        [R(60, 200, 400, 10, "#d1d5db", "#9ca3af", 2, 0), R(80, 190, 330, 10, "#cbd5e1", "#475569", 2, 2), R(70, 174, 380, 16, "#fb7185", "#9f1239", 2.5, 5),
         callout(120, 182, 120, 110, "Rug on top", "start", "#9f1239"), callout(250, 195, 300, 140, "Pad: just inside the edge", "start"), callout(75, 214, 60, 252, "Floor", "start")],
        "Pad sits just inside the edge")

# =============================== lemon juice ============================================================
GL = Guide("get-more-juice-from-a-lemon")
GL.main("More juice from a lemon", "A whole lemon beside a halved lemon with juice running out and a small bowl of juice.",
        [worktop(), lemon(130, 190, 36), lemon_half(260, 188, 36), bowl(340, 170, 110, 52, "#fef08a", .6)], cap="Roll, warm, then squeeze", sub="A few seconds makes a big difference")

GL.step(1, "Roll the lemon", "A lemon being rolled firmly under the palm of a hand on the worktop, with a timer showing 15 seconds.",
        "Roll the lemon firmly on the worktop under your palm for about 15 seconds.",
        [worktop(), lemon(190, 196, 32), E(190, 150, 60, 26, SKIN, SKINE, 2.5), arrow(120, 130, 250, 130, TEAL, 3), arrow(250, 130, 120, 130, TEAL, 3), T(190, 108, "Press firmly and roll", 13, "middle", True, TEAL),
         clock(390, 130, 38, 15, "15 seconds")],
        "Breaks the juice sacs inside")

GL.step(3, "Warm it in the microwave", "A microwave oven with a lemon on a plate and a setting of 10 to 15 seconds.",
        "Microwave on a microwave-safe plate for 10 to 15 seconds. Leave it for 1 minute to cool.",
        [worktop(), R(70, 70, 280, 152, "url(#k-steel)", "#475569", 3, 10), R(86, 86, 190, 120, "#0f172a", "#334155", 2.5, 6), E(180, 192, 50, 7, "#ffffff", "#94a3b8", 2), lemon(180, 176, 24),
         R(290, 90, 44, 20, "#0f172a", "#334155", 1.5, 3), T(312, 105, "0:15", 13, "middle", True, "#4ade80"), E(312, 150, 16, 16, "#e2e8f0", "#475569", 2), E(312, 150, 3, 3, "#475569", "none", 0), R(298, 184, 28, 12, "#cbd5e1", "#475569", 1.5, 3),
         pill(430, 116, "10 to 15 seconds", "#fff7ed", AMBER, AMBER, 13), T(430, 160, "Then leave to cool", 13, "middle", True), T(430, 178, "for 1 minute", 13, "middle", True), T(180, 256, "Microwave-safe plate only", 13, "middle", True, RED)],
        "Short bursts only")

GL.step(5, "Cut across the middle", "A lemon on a chopping board cut in half across the middle with a knife, with a magnified view of fingertips curled back behind the knuckles.",
        "Cut the lemon in half across the middle on a chopping board, with your fingers curled back.",
        [worktop(), board(50, 206, 260, 16), lemon(150, 186, 34), knife(160, 120, 100, 78), 
         zoom_ring(390, 110, 62, R(330, 100, 130, 20, "url(#k-steel)", "#475569", 2, 4) + E(380, 130, 30, 22, SKIN, SKINE, 3) + E(370, 146, 8, 6, SKIN, SKINE, 2) + E(392, 146, 8, 6, SKIN, SKINE, 2) + E(414, 146, 8, 6, SKIN, SKINE, 2), None),
         T(390, 196, "Fingertips curled back,", 13, "middle", True, GREEN), T(390, 212, "knuckles guide the knife", 13, "middle", True, GREEN)],
        "Claw grip keeps fingers safe")

GL.step(6, "Squeeze out the juice", "A fork twisted in the cut face of a lemon half to release more juice into a bowl.",
        "Squeeze each half by hand, with a juicer, or twist a fork in the cut surface.",
        [worktop(), bowl(250, 170, 160, 52, "#fef08a", .5), lemon_half(210, 130, 40), L(206, 66, 206, 108, "#64748b", 5), L(194, 108, 218, 108, "#64748b", 4), L(196, 108, 196, 128, "#64748b", 3), L(206, 108, 206, 128, "#64748b", 3), L(216, 108, 216, 128, "#64748b", 3),
         curve_arrow(206, 130, 28, 200, 340, TEAL, 3), P("M200 170 q4 12 0 24", stroke="#fde047", sw=4), T(210, 256, "Twist the fork in the cut face", 13, "middle", True)],
        "Twist to break the pulp")

# =============================== wrinkles ===============================================================
GW = Guide("remove-wrinkles-without-an-iron")
GW.main("Remove wrinkles without an iron", "A shirt on a hanger in a steamy bathroom with the shower running.",
        [R(30, 50, 460, 180, "#e0f2fe", "#bae6fd", 2, 6), R(30, 222, 460, 10, "#cbd5e1", "#94a3b8", 2, 0), L(300, 60, 300, 80, "#64748b", 5), hanger(300, 100, 1.0), shirt(300, 150, 0.8),
         P("M80 70 L80 100 L110 100", stroke="#64748b", sw=6), R(104, 96, 26, 14, "url(#k-steel)", "#475569", 2, 3), steam(180, 190, 3, 50, .5)],
        cap="Steam relaxes the creases", sub="No iron needed")

GW.step(2, "Hang it away from the water", "A bathroom with a shirt on a hanger hooked on the wall at least one metre from a running hot shower, with a timer for 10 to 15 minutes and the door closed.",
        "Hang the hanger on a hook in the bathroom, at least 1 metre (3 feet) away from the shower water. Close the door and run a hot shower for 10 to 15 minutes.",
        [R(30, 50, 460, 180, "#e0f2fe", "#bae6fd", 2, 6), R(30, 222, 460, 10, "#cbd5e1", "#94a3b8", 2, 0), P("M70 60 L70 96 L104 96", stroke="#64748b", sw=6), R(98, 90, 30, 14, "url(#k-steel)", "#475569", 2, 3),
         "".join(P(f"M{108 + i * 8} 108 L{100 + i * 8} 150", stroke="#7cc8f0", sw=3) for i in range(4)), steam(120, 170, 3, 50, .5),
         P("M310 50 L310 84", stroke="#64748b", sw=5), hanger(310, 100, 1.0), shirt(310, 150, 0.78), L(130, 214, 300, 214, TEAL, 3), P("M130 206 v16 M300 206 v16", stroke=TEAL, sw=3),
         T(215, 206, "At least 1 metre", 13, "middle", True, TEAL), clock(440, 100, 28, 12, "10 to 15 min"), pill(110, 252, "Hot shower, door closed", "#fff7ed", AMBER, AMBER, 12)],
        "Steam, not splashes")

GW.step(5, "Smooth and pull flat", "A damp shirt with hands smoothing the fabric and pulling the hem and sleeves flat, with a magnified view of creases flattening out.",
        "Take the shirt out while it is still slightly damp. Smooth it with your hands and gently pull the hem and sleeves flat.",
        [shirt(170, 140, 0.95, "url(#k-fabric)", True), arrow(170, 232, 170, 250, TEAL, 3) if False else "", arrow(100, 140, 60, 168, TEAL, 3), arrow(240, 140, 280, 168, TEAL, 3), arrow(170, 214, 170, 240, TEAL, 3),
         zoom_ring(400, 130, 62, P("M340 150 l16 -16 l16 16 l16 -16 l16 16 l16 -16", stroke="#3b6cb5", sw=3) + P("M340 116 L460 116", stroke="#3b6cb5", sw=3), None), T(400, 214, "Creases flatten", 13, "middle", True, GREEN), T(400, 232, "as you pull", 13, "middle", True, GREEN)],
        "Smooth while it is still damp")

GW.step(7, "Still creased? Spray lightly", "A spray bottle of clean water giving a light mist over a creased shirt hanging on a hanger.",
        "Still creased? Spray lightly with clean water, pull the fabric flat and hang it again.",
        [hanger(330, 70, 1.0), shirt(330, 120, 0.9, "url(#k-fabric)", True), bottle(100, 130, 48, 80), P("M152 142 q30 -4 56 -4", stroke="#bfe9fd", sw=2) , "".join(E(170 + i * 16, 138 + (i % 3) * 6, 2.5, 2.5, "#7cc8f0", "none", 0) for i in range(8)),
         arrow(210, 140, 250, 140, TEAL, 3), T(124, 236, "Clean water", 13, "middle", True), T(330, 236, "Light mist, then pull flat", 13, "middle", True)],
        "A light mist is enough")

if __name__ == "__main__":
    for g in (G, GT, GD, GP, GI, GR, GL, GW):
        g.write_sparse()
