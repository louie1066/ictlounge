"""Roast potatoes, Yorkshire puddings, pigs in blankets, gravy (v2)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from xmas_common import *  # noqa

OV = "220°C (200°C fan)"


def chunks(x0, x1, y, n, seed=1, s=1.0, fill="url(#k-potato)", stroke="#a16207"):
    step = (x1 - x0) / max(n - 1, 1)
    return "".join(potato_chunk(x0 + i * step, y - (i % 2) * 7 * s, s, seed + i, fill, stroke) for i in range(n))


def colander(x, y, w=120, h=56):
    holes = "".join(E(x + 14 + i * 16, y + 14 + j * 14, 2, 2, "#475569", "none", 0) for i in range(int((w - 20) // 16)) for j in range(3))
    return (shadow(x + w / 2, y + h + 8, w / 2, 4)
            + P(f"M{x} {y} Q{x + 6} {y + h} {x + w / 2} {y + h} Q{x + w - 6} {y + h} {x + w} {y}Z", "url(#k-steel)", "#475569", 2.5) + holes
            + L(x - 14, y + 4, x, y + 4, "#475569", 6) + L(x + w, y + 4, x + w + 14, y + 4, "#475569", 6))


# ============================== roast potatoes ===========================================================
G = Guide("christmas-roast-potatoes")
G.main("Roast potatoes", "A roasting tin of golden, crisp roast potatoes with a sprinkle of salt on the worktop.",
       [worktop(), tin(90, 176, 300, 46, chunks(120, 370, 206, 9, 3, 1.15, "url(#k-roast)", "#92400e")),
        chunks(130, 330, 168, 6, 11, 1.2, "url(#k-roast)", "#92400e"), steam(240, 130, 3)],
       cap="Golden, crisp roast potatoes", sub="Serves 6 | about 1 hour 15 minutes")

G.step(1, "Peel and chop", "Potato chunks on a chopping board with a bracket showing each chunk is about 5 centimetres across, beside a peeled potato.",
       "Peel the potatoes and cut them into large chunks, about 5 cm across. A floury variety such as Maris Piper or King Edward gives the crispest result.",
       [worktop(), board(60, 206, 300, 16), chunks(110, 310, 198, 5, 20, 1.5), knife(330, 160, 80, 0), 
        P("M156 160 L156 152 L196 152 L196 160", stroke=TEAL, sw=3), T(176, 142, "about 5 cm", 13, "middle", True, TEAL),
        T(400, 120, "Maris Piper or", 13, "middle", True), T(400, 136, "King Edward", 13, "middle", True), T(400, 152, "(floury)", 12, "middle", False, MUTE)],
       "Large, even chunks")

G.step(2, "Start in cold salted water", "A large saucepan on a hob holding potato chunks covered with cold water, with a pinch of salt going in.",
       "Put the potatoes in a large pan of cold, salted water.",
       [worktop(), hobpot(120, 120, 220, 96, .8, "url(#k-water)", chunks(150, 310, 190, 6, 5, 1.0), flames=0, lid=False),
        R(236, 62, 26, 34, "#ffffff", "#94a3b8", 2, 6), R(236, 62, 26, 8, "#94a3b8", "#64748b", 1, 3), "".join(E(246 + i * 4, 104 + i * 5, 1.6, 1.6, "#475569", "none", 0) for i in range(4)),
        T(300, 84, "Pinch of salt", 13, "start", True), pill(440, 190, "COLD water", "#eff6ff", "#1d4ed8", "#1d4ed8", 13)],
       "Cold water, not hot")

G.step(3, "Boil, then simmer 7 minutes", "A saucepan of potatoes simmering over a flame, with a timer showing seven minutes.",
       "Bring to the boil, then simmer for 7 minutes.",
       [worktop(), hobpot(70, 120, 220, 96, .8, "url(#k-water)", chunks(100, 260, 190, 6, 5, 1.0) + bubbles(90, 270, 148, 8, 4, 5), flames=3, steam_n=3),
        clock(410, 120, 38, 7, "7 minutes"), T(410, 200, "Edges just starting", 12, "middle", False, MUTE), T(410, 214, "to soften", 12, "middle", False, MUTE)],
       "Simmer, then drain")

G.step(4, "Drain well", "A pan of potatoes being tipped into a colander in the sink with water running out of the holes.",
       "Drain well into a colander. Take care with the hot steam.",
       [worktop(), '<g transform="rotate(-30 150 150)">' + pot(60, 112, 130, 66, .45, "url(#k-water)", True, items=chunks(80, 170, 150, 3, 9, .8)) + "</g>", arrow(205, 150, 262, 142, TEAL, 3),
        colander(250, 150, 140, 60), chunks(270, 370, 156, 4, 8, 1.1), P("M300 214 v26 M330 214 v26 M360 214 v26", stroke="#7dd3fc", sw=4),
        steam(320, 136, 3), R(235, 238, 170, 6, "#cbd5e1", "#94a3b8", 1, 2),
        T(110, 256, "Tip away from you", 13, "middle", True), T(340, 256, "Keep your face back from the steam", 13, "middle", True, RED)],
       "Drain into a colander")

G.step(5, "Steam dry for 3 minutes", "A colander of drained potatoes with steam rising and a timer showing three minutes.",
       "Leave the potatoes in the colander for 3 minutes to steam dry. Dry potatoes roast crisper.",
       [worktop(), colander(110, 150, 170, 62), chunks(130, 260, 156, 5, 12, 1.2), steam(160, 136, 3, 40), steam(230, 136, 3, 40),
        clock(400, 120, 38, 3, "3 minutes"), T(400, 200, "Dry = crisp", 13, "middle", True, GREEN)],
       "Let the steam escape")

G.step(6, "Shake to rough up the edges", "A colander of potatoes being shaken, with a magnified potato showing fluffy rough edges that will crisp up.",
       "Shake the colander to rough up the edges of the potatoes. The fluffy edges become the crispy bits.",
       [worktop(), colander(70, 150, 170, 62), chunks(90, 220, 156, 5, 12, 1.2), 
        curve_arrow(155, 150, 90, 200, 340, TEAL, 3) if False else arrow(60, 120, 100, 120, TEAL, 3), arrow(250, 120, 210, 120, TEAL, 3),
        zoom_ring(390, 130, 62, blob(390, 135, 46, 36, 7, "url(#k-potato)", "#a16207", 2, .22, 10)
                  + "".join(L(350 + i * 8, 112 + (i % 3) * 18, 346 + i * 8, 118 + (i % 3) * 18, "#fff7ed", 3) for i in range(9)), None),
        T(390, 214, "Fluffy edges = crispy bits", 13, "middle", True, GREEN)],
       "Shake it a few times")

G.step(7, "Heat the fat in the oven", "A roasting tin holding fat on the shelf of a hot oven, shimmering, with a timer showing 10 minutes.",
       "Put 4 to 5 tablespoons of oil or goose fat into the roasting tin. Heat it in the oven at 220°C (200°C fan) for 10 minutes, until very hot.",
       [oven(50, 56, 320, 170, 190, OV), tin(100, 168, 220, 22, E(210, 182, 100, 3, "#fde68a", "none", 0)), 
        P("M150 160 q6 -10 0 -20 M210 160 q6 -10 0 -20 M270 160 q6 -10 0 -20", stroke="#f59e0b", sw=3, op=.7),
        clock(445, 106, 34, 10, "10 minutes"), T(445, 180, "Very hot fat", 13, "middle", True, RED)],
       "The fat must be very hot")

G.step(8, "Tip the potatoes into the hot fat", "A long handled spoon lowering potatoes into hot fat in a tin, with oven gloves and a warning that fat can spit.",
       "Carefully lower the potatoes into the hot fat with a long-handled spoon, away from your face. Turn them to coat.",
       [worktop(), tin(90, 176, 300, 46, E(240, 214, 130, 5, "#fde68a", "none", 0) + chunks(130, 340, 206, 7, 6, 1.1)),
        spoon(150, 70, 70, -30), chunks(160, 200, 150, 2, 30, 1.0), gloves(410, 150, 1.0),
        P("M130 168 q-4 -12 0 -18 M330 168 q4 -12 0 -18", stroke="#f59e0b", sw=3, op=.8), T(140, 256, "Fat can spit: lower in slowly", 13, "middle", True, RED),
        T(400, 256, "Oven gloves on", 13, "middle", True)],
       "Lower in slowly, away from your face")

G.step(9, "Roast for 40 to 50 minutes", "A tin of potatoes roasting in a hot oven with an arrow showing them being turned once halfway, and a timer showing 40 to 50 minutes.",
       "Roast for 40 to 50 minutes, turning once halfway, until golden and crisp.",
       [oven(50, 56, 320, 170, 190, OV), tin(100, 164, 220, 26, chunks(125, 295, 182, 7, 40, 1.0, "url(#k-roast)", "#92400e")),
        curve_arrow(210, 140, 30, 200, 340, TEAL, 3), T(210, 100, "Turn once halfway", 13, "middle", True, TEAL),
        clock(445, 106, 34, 45, "40 to 50 minutes")],
       "Golden and crisp all over")

G.step(10, "Drain and season", "Golden roast potatoes lifted onto kitchen paper on a plate with salt sprinkled over them.",
       "Lift the potatoes onto kitchen paper for a minute, sprinkle with salt and serve straight away.",
       [worktop(), R(60, 196, 300, 26, "url(#k-ceramic)", "#94a3b8", 2.5, 8), kpaper(100, 188, 220, 10),
        chunks(120, 300, 184, 7, 50, 1.25, "url(#k-roast)", "#92400e"), 
        "".join(E(150 + i * 17, 120 + (i * 5) % 20, 1.8, 1.8, "#475569", "none", 0) for i in range(12)), T(215, 106, "Pinch of salt", 13, "middle", True),
        pill(410, 110, "Serve straight away", "#f0fdf4", GREEN, GREEN, 13)],
       "Crisp outside, fluffy inside")

if __name__ == "__main__":
    G.write()

# ============================== yorkshire puddings =======================================================
G = Guide("christmas-yorkshire-puddings")


def puddings(x, y, n, cw, risen=True):
    out = []
    for i in range(n):
        cx = x + 4 + i * cw + cw / 2
        out.append(P(f"M{cx - cw * .32:.1f} {y + 26} Q{cx - cw * .54:.1f} {y} {cx - cw * .46:.1f} {y - 18} L{cx + cw * .46:.1f} {y - 18} Q{cx + cw * .54:.1f} {y} {cx + cw * .32:.1f} {y + 26}Z",
                     "url(#k-roast)", "#92400e", 2))
        out.append(E(cx, y - 18, cw * .46, 8, "#e8a55a", "#92400e", 2))
        out.append(E(cx, y - 17, cw * .3, 5, "#c4762f", "none", 0))
    return "".join(out)


G.main("Yorkshire puddings", "A twelve-hole tin of tall, golden, well-risen Yorkshire puddings with hollow centres.",
       [worktop(), muffin_tin(60, 188, 380, 34, 6, items=puddings(60, 190, 6, 62)), steam(250, 120, 3)],
       cap="Tall, crisp Yorkshire puddings", sub="Makes 12 | about 1 hour with resting")

G.step(1, "Whisk the batter", "A mixing bowl with flour, eggs and milk being whisked until smooth, with the amounts labelled.",
       "Whisk 140 g plain flour, 2 large eggs, 200 ml milk and a pinch of salt together until smooth.",
       [worktop(), bowl(150, 150, 190, 72, "url(#k-batter)", .55, items=""), whisk(250, 70, 8),
        T(70, 120, "140 g plain flour", 13, "middle", True), T(70, 138, "2 large eggs", 13, "middle", True), T(70, 156, "200 ml milk", 13, "middle", True), T(70, 174, "pinch of salt", 13, "middle", True),
        curve_arrow(250, 188, 40, 200, 340, TEAL, 3), callout(200, 196, 400, 130, "Smooth, no lumps", "start", GREEN)],
       "Whisk until smooth")

G.step(2, "Pour into a jug and rest", "A jug of pale batter beside a timer showing 30 minutes or longer.",
       "Pour the batter into a jug and let it rest for at least 30 minutes. Longer is better.",
       [worktop(), jug(120, 140, 70, 82, "url(#k-batter)", .7), clock(330, 120, 40, 30, "At least 30 minutes"), T(330, 198, "Longer is better", 13, "middle", True, GREEN),
        arrow(206, 160, 280, 130, "#64748b", 3)],
       "Resting gives lighter puddings")

G.step(3, "Add the fat", "A twelve-hole muffin tin with a teaspoon of oil or dripping in the bottom of each hole.",
       "Heat the oven to 220°C (200°C fan). Put 1 teaspoon of sunflower oil or beef dripping into each hole of the tin.",
       [worktop(), muffin_tin(70, 180, 300, 38, 6, items="".join(E(70 + 4 + i * 49 + 24, 212, 15, 3.5, "#fde68a", "none", 0) for i in range(6))),
        spoon(430, 90, 60, 20) if False else "", R(410, 120, 14, 40, "url(#k-steel)", "#475569", 2, 5), E(417, 164, 12, 8, "url(#k-steel)", "#475569", 2),
        T(417, 190, "1 tsp per hole", 13, "middle", True), pill(220, 130, "220°C (200°C fan)", "#fff7ed", AMBER, AMBER, 13)],
       "Fat in every hole")

G.step(4, "Heat the tin until smoking hot", "A muffin tin with fat in each hole heating on the shelf of a hot oven, with a timer showing 10 to 15 minutes.",
       "Heat the tin in the oven for 10 to 15 minutes, until the fat is smoking hot.",
       [oven(40, 56, 320, 170, 186, OV), muffin_tin(80, 164, 240, 22, 6, items="".join(E(80 + 4 + i * 39 + 19, 184, 11, 3, "#fde68a", "none", 0) for i in range(6))),
        P("M100 150 q6 -10 0 -20 M200 150 q6 -10 0 -20 M300 150 q6 -10 0 -20", stroke="#94a3b8", sw=3, op=.7),
        clock(435, 100, 34, 12, "10 to 15 minutes"), T(435, 176, "Fat must be smoking", 12, "middle", True, RED), T(435, 192, "hot", 12, "middle", True, RED)],
       "Very hot tin = good rise")

G.step(5, "Take out the tin", "A hot muffin tin standing on a heatproof board on the worktop with oven gloves beside it.",
       "Use oven gloves to take the tin out and stand it on a heatproof board.",
       [worktop(), R(60, 208, 280, 14, "url(#k-wood)", "#8a5a25", 2, 4), muffin_tin(80, 176, 240, 32, 6, items="".join(E(80 + 4 + i * 39 + 19, 206, 11, 3, "#fde68a", "none", 0) for i in range(6))),
        gloves(370, 150, 1.2), steam(200, 160, 3, 24, .4), callout(220, 215, 330, 110, "Heatproof board", "start"), T(400, 256, "Oven gloves on", 13, "middle", True)],
       "Never put it on bare worktop")

G.step(6, "Pour in the batter", "Batter being poured quickly from a jug into the hot tin, filling each hole about halfway.",
       "Pour the batter quickly into each hole, filling them about halfway.",
       [worktop(), R(50, 208, 300, 14, "url(#k-wood)", "#8a5a25", 2, 4),
        muffin_tin(70, 176, 260, 32, 6, fills=["#fff6cf"] * 6, items="".join(R(70 + 4 + i * 42 + 8, 192, 26, 12, "url(#k-batter)", "none", 0) for i in range(6))),
        jug(360, 70, 56, 64, "url(#k-batter)", .5), arrow(372, 100, 300, 160, TEAL, 3), 
        callout(300, 198, 340, 258, "About half full", "start", GREEN)],
       "Pour quickly, then straight back in")

G.step(7, "Straight back in the oven", "The tin in the oven with the Yorkshire puddings risen and golden, a timer showing 15 to 20 minutes and a no entry sign on the oven door.",
       "Put the tin straight back into the oven. Bake for 15 to 20 minutes and do not open the oven door.",
       [oven(40, 56, 320, 170, 186, OV), muffin_tin(80, 168, 240, 18, 6, items=puddings(80, 170, 6, 40)),
        clock(435, 100, 34, 18, "15 to 20 minutes"), E(435, 188, 18, 18, "#fee2e2", RED, 3), L(423, 200, 447, 176, RED, 3), T(435, 226, "Do not open", 12, "middle", True, RED)],
       "Door stays shut")

G.step(8, "Serve straight away", "Golden risen Yorkshire puddings on a plate, ready to serve.",
       "Serve straight away, because they sink if they stand.",
       [worktop(), R(70, 196, 280, 26, "url(#k-ceramic)", "#94a3b8", 2.5, 8), puddings(86, 194, 4, 64), pill(420, 150, "Serve at once", "#f0fdf4", GREEN, GREEN, 14),
        T(420, 190, "They sink if they stand", 13, "middle", True)],
       "Crisp edges, soft middle")

if __name__ == "__main__":
    G.write()

# ============================== pigs in blankets =========================================================
G = Guide("christmas-pigs-in-blankets")


_pig = [0]


def pig(x, y, w=64, h=16, bacon=True, spiral=True):
    _pig[0] += 1
    cid = f"pg{_pig[0]}"
    out = [f'<clipPath id="{cid}"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}"/></clipPath>',
           R(x - w / 2, y - h / 2, w, h, "url(#k-sausage)", "#9a5a3d", 1.8, h / 2)]
    if bacon:
        n = max(3, int(w / 13))
        gap = (w - 18) / n
        bands = ""
        for i in range(n):
            sx = x - w / 2 + 9 + i * gap
            bands += P(f"M{sx:.1f} {y - h / 2 - 1} L{sx + gap * .62:.1f} {y - h / 2 - 1} L{sx + gap * .62 - h * .4:.1f} {y + h / 2 + 1} L{sx - h * .4:.1f} {y + h / 2 + 1}Z", "url(#k-bacon)", "#8a3b25", 1.2)
        out.append(f'<g clip-path="url(#{cid})">{bands}</g>')
        out.append(R(x - w / 2, y - h / 2, w, h, "none", "#9a5a3d", 1.8, h / 2))
    return "".join(out)


G.main("Pigs in blankets", "A platter of crisp bacon-wrapped sausages arranged in rows.",
       [worktop(), R(60, 196, 340, 18, "url(#k-ceramic)", "#94a3b8", 2.5, 8)] + [pig(120 + (i % 3) * 90, 180 - (i // 3) * 24, 70, 18) for i in range(6)],
       cap="Crisp bacon-wrapped sausages", sub="Makes 12 | about 30 minutes")

G.step(1, "Heat the oven and line the tray", "A baking tray lined with baking parchment on the worktop beside an oven set to 200 degrees Celsius.",
       "Heat the oven to 200°C (180°C fan). Line a baking tray with baking parchment.",
       [worktop(), tray(70, 206, 260, ""), R(76, 200, 248, 6, "#fef3c7", "#d6b66e", 1.5, 2), pill(400, 120, "200°C (180°C fan)", "#fff7ed", AMBER, AMBER, 13),
        callout(200, 203, 330, 250, "Baking parchment", "start")],
       "Parchment stops sticking")

G.step(2, "Cut the bacon in half", "A bacon rasher on a chopping board with a dashed line across the middle showing where to cut with a knife.",
       "Cut each streaky bacon rasher in half.",
       [worktop(), board(60, 206, 320, 16), P("M100 190 Q140 176 180 190 T260 190 T340 190 L340 204 Q300 214 260 204 T180 204 T100 204Z", "url(#k-bacon)", "#8a3b25", 2),
        L(220, 160, 220, 214, TEAL, 3, "6 6"), knife(228, 150, 80, 80) if False else knife(232, 120, 80, 60),
        T(400, 150, "1 rasher", 13, "middle", True), T(400, 168, "= 2 halves", 13, "middle", True)],
       "Sharp knife, steady board")

G.step(3, "Wrap each sausage", "A bacon half being wrapped in a spiral around a chipolata sausage with the join on the underside.",
       "Wrap a half rasher around each sausage, with the join underneath.",
       [worktop(), pig(150, 190, 120, 28), pig(150, 190, 120, 28), pig(150, 190, 120, 28), curve_arrow(150, 190, 40, 240, 40, TEAL, 3),
        pig(360, 200, 100, 26), T(150, 250, "Bacon round the sausage", 13, "middle", True), T(360, 250, "Join underneath", 13, "middle", True, GREEN),
        callout(360, 214, 440, 160, "Join faces down", "end")],
       "Join underneath so it stays wrapped")

G.step(4, "Arrange on the tray", "A lined baking tray seen from the side with wrapped sausages in a row, each with a gap around it.",
       "Place them on the tray, join side down, with a gap between each one.",
       [worktop(), tray(60, 208, 330, "".join(pig(100 + i * 66, 196, 56, 22) for i in range(5))), R(66, 202, 318, 6, "#fef3c7", "#d6b66e", 1, 2),
        L(128, 150, 160, 150, TEAL, 3), T(144, 140, "gap", 13, "middle", True, TEAL), T(225, 256, "Join side down", 13, "middle", True)],
       "Leave space so they crisp")

G.step(5, "Roast for 20 to 25 minutes", "The tray of pigs in blankets on the shelf of a hot oven with an arrow showing them turned once and a timer for 20 to 25 minutes.",
       "Roast for 20 to 25 minutes, turning once, until the bacon is crisp and golden.",
       [oven(40, 56, 320, 170, 188, "200°C (180°C fan)"), tray(80, 180, 240, "".join(pig(110 + i * 52, 172, 44, 18) for i in range(4))),
        curve_arrow(200, 150, 26, 200, 340, TEAL, 3), T(200, 120, "Turn once", 13, "middle", True, TEAL), clock(435, 100, 34, 22, "20 to 25 minutes")],
       "Crisp and golden")

G.step(6, "Check they are cooked", "A meat thermometer in the middle of a sausage with the dial reading 75 degrees.",
       "Check that the middle of a sausage reaches 75°C, with no pink meat.",
       [worktop(), R(70, 200, 280, 22, "url(#k-ceramic)", "#94a3b8", 2, 6), pig(190, 192, 160, 34), thermometer(190, 190, "75°C", 66),
        pill(420, 130, "Must reach 75°C", "#f0fdf4", GREEN, GREEN, 14), T(420, 170, "No pink meat", 13, "middle", True, GREEN)],
       "Pork must be cooked through")

G.step(7, "Drain and serve", "Cooked pigs in blankets on kitchen paper on a plate, ready to serve hot.",
       "Drain on kitchen paper and serve hot.",
       [worktop(), R(60, 196, 340, 22, "url(#k-ceramic)", "#94a3b8", 2.5, 8), kpaper(100, 188, 260, 10)] + [pig(130 + (i % 3) * 80, 180 - (i // 3) * 22, 66, 18) for i in range(6)] + [pill(440, 150, "Serve hot", "#f0fdf4", GREEN, GREEN, 14)],
       "Wash hands after handling raw sausages")

if __name__ == "__main__":
    G.write()

# ============================== gravy ====================================================================
G = Guide("christmas-gravy")
G.main("Turkey gravy", "A white jug pouring dark glossy gravy over a plate of roast dinner.",
       [worktop(), jug(150, 120, 60, 80, "url(#k-gravy)", .75), E(330, 210, 90, 12, "url(#k-ceramic)", "#94a3b8", 2.5), arrow(214, 140, 300, 196, "#4a2a12", 4) if False else "",
        P("M240 132 q40 20 40 70", stroke="#4a2a12", sw=6), steam(180, 108, 2, 24, .4)],
       cap="Smooth turkey gravy", sub="About 20 minutes | uses the roasting tin juices")

G.step(1, "Rest the turkey", "A roast turkey on a board covered loosely with foil, with the empty roasting tin beside it.",
       "Lift the turkey out onto a board and cover loosely with foil to rest.",
       [worktop(), board(40, 206, 260, 16), turkey(160, 166, .95), P("M60 192 Q160 90 262 192Z", "url(#k-foil)", "#94a3b8", 2.5, .85),
        tin(330, 190, 150, 32, "".join(E(350 + i * 22, 214, 8, 3, "#8a5a2b", "none", 0) for i in range(5)))], "Resting turkey, juices left in the tin")

G.step(2, "Spoon off most of the fat", "A roasting tin tilted so fat floats to one side and is spooned off, leaving about three tablespoons of fat and juices.",
       "Tilt the tin and spoon off most of the fat, leaving about 3 tablespoons of fat and juices in the tin.",
       [worktop(), '<g transform="rotate(-8 190 200)">' + tin(80, 170, 220, 40, R(86, 196, 208, 14, "url(#k-gravy)", "none", 0) + R(86, 188, 208, 8, "#fde68a", "none", 0)) + "</g>",
        spoon(200, 100, 60, 30), callout(240, 190, 330, 100, "Fat floats on top", "start"), callout(200, 202, 330, 128, "Dark juices underneath", "start"),
        T(260, 256, "Leave about 3 tablespoons in the tin", 13, "middle", True, GREEN)],
       "Spoon off the pale fat")

G.step(3, "Let the fat set, then bin it", "A bowl of spooned off fat beside a bin, with a crossed-out sink to show fat must not be poured down the drain.",
       "Let the spooned-off fat set, then put it in the bin. Do not pour fat down the sink.",
       [worktop(), bowl(70, 176, 120, 46, "#fde68a", .7), T(130, 256, "Let it set", 13, "middle", True),
        R(300, 140, 70, 82, "#94a3b8", "#475569", 2.5, 6), R(294, 132, 82, 12, "#64748b", "#475569", 2, 4), tick(335, 190, GREEN) if False else "", T(335, 256, "Bin", 13, "middle", True, GREEN),
        P("M410 150 L410 176 Q410 186 420 186 L450 186", stroke="#64748b", sw=7), cross(440, 210, RED), T(430, 256, "Not down the sink", 13, "middle", True, RED), arrow(200, 190, 290, 190, TEAL, 3)],
       "Bin it, never the drain")

G.step(4, "Scrape up the brown bits", "The roasting tin on a hob over a low flame with a wooden spoon scraping the brown sticky bits from the base.",
       "Put the tin over a low to medium heat on the hob. Scrape up the brown bits from the base with a wooden spoon. They are full of flavour.",
       [worktop(), hob(70, 208, 270), flame(205, 232, 4, 28, 12), tin(90, 168, 230, 40, R(96, 196, 218, 12, "url(#k-gravy)", "none", 0)),
        spoon(210, 100, 70, -35), callout(240, 200, 380, 140, "Brown bits = flavour", "start", GREEN), pill(420, 190, "Low to medium", "#fff7ed", AMBER, AMBER, 13)],
       "Tin must be hob-safe")

G.step(5, "Stir in the flour", "Plain flour being sprinkled into the tin and stirred with a spoon to make a smooth brown paste.",
       "Sprinkle in 3 tablespoons of plain flour and stir for 2 minutes, until it forms a smooth brown paste.",
       [worktop(), hob(70, 208, 270), flame(205, 232, 3, 28, 10), tin(90, 168, 230, 40, E(205, 200, 90, 8, "#b8864a", "#7c5527", 1.5)),
        spoon(210, 110, 60, -30), P("M380 100 L420 100 L416 140 L384 140Z", "#ffffff", "#94a3b8", 2), P("M385 140 q15 25 30 0", "#fff", "#94a3b8", 1.5), 
        P("M400 142 v22", stroke="#e2e8f0", sw=4), T(400, 90, "3 tbsp plain flour", 13, "middle", True), clock(455, 190, 22, 2, None), T(455, 150, "2 minutes", 13, "middle", True, TEAL)],
       "Stir to a smooth paste")

G.step(6, "Add the stock slowly", "Hot stock being poured from a jug a splash at a time into the tin while a whisk beats it smooth.",
       "Add about 600 ml of hot stock a splash at a time, whisking until smooth after each addition.",
       [worktop(), hob(70, 208, 270), flame(205, 232, 3, 28, 10), tin(90, 168, 230, 40, R(96, 190, 218, 18, "url(#k-gravy)", "none", 0)),
        whisk(190, 100, 20), jug(370, 100, 50, 60, "url(#k-gravy)", .7), P("M372 132 q-50 4 -60 34", stroke="#4a2a12", sw=5), 
        T(395, 188, "600 ml hot stock", 13, "middle", True), T(395, 204, "a splash at a time", 13, "middle", True, TEAL)],
       "Whisk after every splash")

G.step(7, "Simmer until thick", "The tin of gravy simmering gently with a timer for 3 to 5 minutes and a spoon coated with gravy.",
       "Simmer for 3 to 5 minutes, stirring, until thick. Add any juices from the resting turkey.",
       [worktop(), hob(70, 208, 270), flame(205, 232, 2, 28, 8), tin(90, 168, 230, 40, R(96, 188, 218, 20, "url(#k-gravy)", "none", 0) + bubbles(110, 300, 190, 6, 3, 4)),
        spoon(210, 100, 66, -20), clock(450, 84, 32, 5, "3 to 5 minutes"), callout(215, 168, 290, 126, "Coats the spoon", "start", GREEN)],
       "Thick enough to coat a spoon")

G.step(8, "Season and strain", "Gravy being poured through a sieve into a warm jug, catching any lumps.",
       "Season with salt and pepper, then strain into a warm jug and serve.",
       [worktop(), jug(200, 150, 70, 72, "url(#k-gravy)", .55), P("M180 120 Q235 160 290 120Z", "url(#k-steel)", "#475569", 2.5), 
        "".join(E(205 + i * 14, 132, 2, 2, "#334155", "none", 0) for i in range(6)), P("M240 100 q10 14 0 30", stroke="#4a2a12", sw=5),
        T(120, 150, "Salt and pepper", 13, "middle", True), pill(430, 200, "Warm jug", "#fff7ed", AMBER, AMBER, 13), callout(290, 122, 340, 96, "Sieve catches lumps", "start")],
       "Smooth and ready to serve")

if __name__ == "__main__":
    G.write()
