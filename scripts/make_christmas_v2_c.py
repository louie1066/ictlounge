"""Mince pies and Christmas pudding (v2)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from xmas_common import *  # noqa


def dried_fruit(x0, x1, y0, y1, n=18, seed=4):
    import random
    r = random.Random(seed)
    return "".join(E(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(4, 6.5), r.uniform(3, 5), r.choice(["#6b3a1f", "#3b1f0e", "#a16207", "#7c2d12"]), "#2e1608", 1) for _ in range(n))


def pie(cx, y, r=24, lid=True, star=False, dust=False):
    out = [P(f"M{cx - r} {y} Q{cx - r - 2} {y - r * .9} {cx} {y - r * 1.05} Q{cx + r + 2} {y - r * .9} {cx + r} {y}Z", "url(#k-pastry)", "#8a5a25", 2)]
    out.append(E(cx, y - r * .95, r * .75, 6, "#f4d9a0", "#8a5a25", 1.5))
    if dust:
        out.append(E(cx, y - r * .95, r * .6, 4, "#ffffff", "none", 0))
    if star:
        out.append(P(f"M{cx} {y - r - 6} l3 5 l6 0 l-5 4 l2 6 l-6 -4 l-6 4 l2 -6 l-5 -4 l6 0z", "#fde68a", "#a16207", 1))
    return "".join(out)


# =============================== mince pies =============================================================
G = Guide("christmas-mince-pies")
G.main("Mince pies", "A wire rack of golden mince pies dusted with icing sugar, some topped with pastry stars.",
       [worktop(), R(70, 208, 330, 14, "url(#k-steel)", "#475569", 2, 5)] + [pie(110 + i * 62, 208, 24, True, i % 2 == 0, True) for i in range(5)],
       cap="Golden homemade mince pies", sub="Makes 12 | about 1 hour, plus cooling")

G.step(1, "Soften the pastry and heat the oven", "A block of pastry resting on the worktop beside a timer showing 5 to 10 minutes and an oven setting of 180 degrees Celsius.",
       "Take the pastry out of the fridge 5 to 10 minutes before you roll it. Heat the oven to 180°C (160°C fan).",
       [worktop(), R(60, 190, 120, 32, "url(#k-pastry)", "#8a5a25", 2.5, 5), T(120, 244, "Shortcrust pastry", 13, "middle", True),
        clock(290, 120, 36, 8, "5 to 10 minutes"), pill(420, 120, "180°C (160°C fan)", "#fff7ed", AMBER, AMBER, 13), arrow(180, 190, 250, 150, "#64748b", 3)],
       "Not too cold, or it cracks")

G.step(2, "Roll out the pastry", "A rolling pin rolling a block of pastry flat on a floured worktop.",
       "Roll the pastry out thinly on a floured surface.",
       [worktop(), "".join(E(80 + i * 22, 218 + (i % 2) * 2, 2, 1.5, "#ffffff", "#e2e8f0", 1) for i in range(18)),
        R(80, 208, 320, 10, "url(#k-pastry)", "#8a5a25", 2, 4), R(150, 160, 190, 28, "url(#k-woodh)", "#8a5a25", 2, 12), R(122, 168, 28, 12, "#8a5a25", "#5b3a14", 1.5, 5), R(340, 168, 28, 12, "#8a5a25", "#5b3a14", 1.5, 5),
        arrow(160, 130, 340, 130, TEAL, 3), arrow(340, 130, 160, 130, TEAL, 3), T(245, 112, "Roll in all directions", 13, "middle", True, TEAL), T(240, 256, "Thin and even", 13, "middle", True)],
       "Dust the surface with flour")

sheet = R(40, 70, 300, 150, "url(#k-pastry)", "#8a5a25", 2.5, 8)
holes = "".join(E(86 + c * 72, 106 + r * 56, 26, 26, "#ffffff", "#8a5a25", 2) for c in range(4) for r in range(2))
G.step(3, "Cut the circles", "Pastry seen from above with large circles cut out for the bases and a cutter pressing out smaller circles for the lids.",
       "Cut 12 circles to line the holes in the tin, and 12 smaller circles or stars for the lids.",
       [sheet, holes, E(430, 130, 30, 30, "#e2e8f0", "#475569", 3), E(430, 130, 22, 22, "#f8fafc", "#94a3b8", 1.5), R(424, 84, 12, 16, "url(#k-dark)", "#0f172a", 1, 4),
        T(430, 186, "Base: 12", 13, "middle", True), T(430, 204, "Lid: 12 smaller", 13, "middle", True), T(190, 246, "Use a pastry cutter or a glass", 13, "middle", True)],
       "Bases big, lids smaller")

G.step(4, "Line the tin", "A muffin tin with a round of pastry pressed into each hole, with a finger pressing one down.",
       "Press the bases into the tin so they sit snugly in each hole.",
       [worktop(), muffin_tin(70, 176, 300, 40, 6, fills=["url(#k-pastry)"] * 6), R(404, 150, 20, 52, "#f1c9a5", "#a8715b", 2, 10), arrow(414, 110, 414, 146, TEAL, 3) if False else "",
        arrow(400, 150, 360, 186, TEAL, 3), T(220, 256, "Press into each hole", 13, "middle", True)],
       "Even and snug")

fill_ring = (R(0, 0, 400, 400, "#fff", "none", 0) + P("M300 60 L320 200 Q330 230 380 230 L480 230 Q530 230 540 200 L560 60Z", "url(#k-pastry)", "#8a5a25", 4)
             + P("M312 130 L324 200 Q332 222 380 222 L480 222 Q526 222 536 200 L548 130Z", "#4a2a12", "none", 0))
G.step(5, "Add the mincemeat", "A teaspoon of mincemeat being spooned into a pastry case, with a magnified case filled about two thirds full.",
       "Spoon mincemeat into each case until it is about two-thirds full.",
       [worktop(), muffin_tin(60, 176, 220, 40, 4, fills=["url(#k-pastry)"] * 4, items="".join(R(60 + 4 + i * 54 + 8, 196, 34, 12, "#4a2a12", "none", 0) for i in range(4))),
        spoon(220, 90, 50, 40), E(250, 150, 7, 5, "#4a2a12", "none", 0),
        zoom_ring(410, 130, 66, P("M370 90 L380 150 Q384 176 410 176 Q436 176 440 150 L450 90Z", "url(#k-pastry)", "#8a5a25", 3) + P("M377 123 L380 150 Q384 172 410 172 Q436 172 440 150 L443 123Z", "#4a2a12", "none", 0) + L(366, 123, 454, 123, "#ffffff", 2, "5 4"), None),
        T(410, 214, "About two-thirds full", 13, "middle", True, GREEN), T(160, 256, "Jar of mincemeat (about 400 g)", 13, "middle", True)],
       "Do not overfill, it bubbles up")

G.step(6, "Seal on the lids", "A pastry lid being pressed onto a filled case after the edge has been brushed with water, with the edges pinched together.",
       "Brush the edges with water, press on the lids and pinch the edges to seal.",
       [worktop(), muffin_tin(70, 176, 160, 40, 3, fills=["url(#k-pastry)"] * 3, items="".join(R(70 + 4 + i * 50 + 8, 196, 34, 12, "#4a2a12", "none", 0) for i in range(3))),
        P("M240 180 L240 160 l8 -26", stroke="#8a5a25", sw=5), R(232, 112, 22, 28, "#e2e8f0", "#475569", 2, 6) if False else "",
        E(310, 150, 34, 7, "url(#k-pastry)", "#8a5a25", 2), arrow(310, 120, 310, 142, TEAL, 3), 
        R(360, 112, 12, 60, "url(#k-woodh)", "#8a5a25", 1.5, 5), L(354, 112, 378, 112, "#475569", 5),
        T(110, 256, "Water on the rim", 13, "middle", True), T(310, 204, "Press and pinch", 13, "middle", True, TEAL), T(420, 190, "Pastry brush", 13, "middle", True)],
       "Seal well so no filling leaks")

G.step(7, "Glaze and snip", "Pies seen from above with beaten egg brushed on top and a small snip cut into each lid with scissors.",
       "Brush the tops with beaten egg and snip a small hole in each lid to let the steam escape.",
       [R(40, 80, 300, 140, "#e2e8f0", "#94a3b8", 2.5, 12)] + [E(86 + c * 72, 120 + r * 60, 27, 27, "url(#k-pastry)", "#8a5a25", 2) for c in range(4) for r in range(2)]
       + [L(78 + c * 72, 120 + r * 60, 94 + c * 72, 120 + r * 60, "#5b3a14", 3) for c in range(4) for r in range(2)] + [E(86, 120, 22, 22, "#f6c453", "none", 0, op=.5),
        R(400, 90, 14, 70, "url(#k-woodh)", "#8a5a25", 1.5, 5), L(394, 90, 420, 90, "#475569", 5), T(407, 182, "Beaten egg", 13, "middle", True),
        T(190, 246, "Small snip in each lid", 13, "middle", True, TEAL)], "Egg gives the golden shine")

G.step(8, "Bake until golden", "A tray of mince pies on the shelf of an oven at 180 degrees Celsius with a timer showing 15 to 20 minutes.",
       "Bake for 15 to 20 minutes, until golden.",
       [oven(40, 56, 320, 170, 188, "180°C (160°C fan)"), muffin_tin(80, 166, 240, 22, 6)] + [pie(104 + i * 38, 168, 14, True) for i in range(6)] + [clock(435, 100, 34, 18, "15 to 20 minutes")],
       "Golden brown tops")

G.step(9, "Cool in the tin, then on a rack", "A tin of baked mince pies resting for five minutes, then pies moved onto a wire cooling rack.",
       "Leave the pies in the tin for 5 minutes, then move them to a wire rack to cool.",
       [worktop(), muffin_tin(40, 176, 170, 40, 3), pie(70, 176, 20, True), pie(125, 176, 20, True), pie(180, 176, 20, True), clock(236, 100, 28, 5, "5 minutes"),
        arrow(250, 190, 300, 190, TEAL, 3), R(310, 200, 170, 8, "url(#k-steel)", "#475569", 2, 3), L(320, 208, 320, 222, "#475569", 3), L(470, 208, 470, 222, "#475569", 3)]
       + [pie(340 + i * 55, 200, 20, True) for i in range(3)] + [T(395, 256, "Wire rack", 13, "middle", True), T(125, 256, "In the tin", 13, "middle", True)],
       "Wait before lifting them out")

G.step(10, "Dust and store", "A sieve dusting icing sugar over mince pies, and an airtight tin holding the pies for up to 3 days.",
       "Dust with icing sugar before serving. Store in an airtight tin for up to 3 days.",
       [worktop(), R(50, 208, 220, 8, "url(#k-steel)", "#475569", 2, 3)] + [pie(90 + i * 60, 208, 22, True, False, True) for i in range(3)]
       + [P("M100 110 Q150 140 200 110Z", "url(#k-steel)", "#475569", 2), "".join(E(120 + i * 12, 130 + (i % 3) * 14, 1.5, 1.5, "#cbd5e1", "none", 0) for i in range(8)),
          R(340, 150, 130, 72, "#b91c1c", "#7f1d1d", 3, 8), R(334, 140, 142, 16, "#dc2626", "#7f1d1d", 2.5, 6), T(405, 192, "Airtight tin", 13, "middle", True, "#ffffff"),
          T(405, 256, "Up to 3 days", 13, "middle", True), T(150, 256, "Icing sugar just before serving", 13, "middle", True)],
       "Dust at the last minute")

if __name__ == "__main__":
    G.write()

# =============================== Christmas pudding ======================================================
G = Guide("christmas-pudding-steamed")
G.main("Christmas pudding", "A dark steamed Christmas pudding on a plate topped with a sprig of holly and a drizzle of white sauce.",
       [worktop(), E(240, 214, 110, 10, "url(#k-ceramic)", "#94a3b8", 2.5), P("M160 208 Q160 120 240 118 Q320 120 320 208Z", "url(#k-fruit)", "#1f0d04", 2.5),
        P("M170 150 Q240 112 310 150 Q300 178 285 160 Q270 186 255 162 Q240 188 225 160 Q205 184 190 160 Q178 176 170 150Z", "#ffffff", "#e2e8f0", 2),
        E(240, 120, 6, 6, "#dc2626", "#7f1d1d", 1.5), P("M228 118 q-14 -16 -26 -4 q10 14 26 4 M252 118 q14 -16 26 -4 q-10 14 -26 4", "#15803d", "#14532d", 2)],
       cap="Traditional steamed Christmas pudding", sub="Serves 8 | make ahead and steam again on the day")

G.step(1, "Soak the fruit overnight", "A mixing bowl of dried fruit soaking in brandy or orange juice with a moon icon showing it is left overnight.",
       "Soak 500 g mixed dried fruit overnight in 100 ml brandy or orange juice.",
       [worktop(), bowl(80, 160, 190, 62, "url(#k-fruit)", .75, items=dried_fruit(100, 250, 184, 214, 22)), 
        P("M360 80 a34 34 0 1 0 22 52 a28 28 0 1 1 -22 -52z", "#fde68a", "#a16207", 2.5), P("M410 96 l3 7 l7 0 l-6 5 l2 7 l-6 -4 l-6 4 l2 -7 l-6 -5 l7 0z", "#fde68a", "#a16207", 1),
        T(380, 168, "Overnight", 14, "middle", True, TEAL), T(175, 256, "500 g mixed dried fruit", 13, "middle", True), T(380, 190, "100 ml brandy or", 13, "middle", True), T(380, 206, "orange juice", 13, "middle", True)],
       "Plump, juicy fruit")

G.step(2, "Add the dry ingredients", "A large bowl with soaked fruit and the other ingredients listed around it: suet, breadcrumbs, flour, sugar, mixed spice, grated apple and orange zest.",
       "Mix the fruit with 100 g suet, 100 g breadcrumbs, 100 g flour, 100 g dark brown sugar, 1 teaspoon mixed spice, 1 grated apple and the zest of 1 orange.",
       [worktop(), bowl(160, 150, 190, 72, "url(#k-fruit)", .75, items=dried_fruit(180, 330, 180, 214, 22)),
        T(70, 100, "100 g suet", 13, "middle", True), T(70, 120, "100 g breadcrumbs", 13, "middle", True), T(70, 140, "100 g plain flour", 13, "middle", True),
        T(500, 84, "100 g dark brown sugar", 13, "end", True), T(500, 102, "1 tsp mixed spice", 13, "end", True), T(500, 120, "1 apple, grated", 13, "end", True), T(500, 138, "Zest of 1 orange", 13, "end", True),
        spoon(255, 70, 60, 10)],
       "Stir everything together")

G.step(3, "Beat in the eggs", "Two eggs cracked into the pudding mixture while a wooden spoon beats them in.",
       "Beat in the 2 eggs and stir well until everything is evenly mixed.",
       [worktop(), bowl(120, 156, 220, 66, "url(#k-fruit)", .8, items=dried_fruit(140, 320, 184, 214, 22)), E(380, 120, 18, 24, "#fff7ed", "#a8896a", 2), E(420, 140, 18, 24, "#fff7ed", "#a8896a", 2),
        P("M366 138 q14 12 28 0", stroke="#a8896a", sw=2), spoon(240, 70, 60, 14), curve_arrow(235, 174, 40, 200, 340, TEAL, 3),
        T(400, 190, "2 eggs", 13, "middle", True), T(230, 256, "Stir until evenly mixed", 13, "middle", True)],
       "Even and glossy")

G.step(4, "Butter the basin", "A pudding basin with butter being brushed or rubbed around the inside.",
       "Butter the inside of the 1.2 litre pudding basin well so the pudding turns out.",
       [worktop(), basin(150, 130, 160, 86, "none", 0, "#94a3b8"), P("M162 140 Q164 204 230 206 Q296 204 298 140", stroke="#fde047", sw=8, op=.75),
        P("M380 120 L400 160", stroke="#8a5a25", sw=5), E(412, 178, 28, 12, "url(#k-butter)", "#ca8a04", 2), T(412, 214, "Butter", 13, "middle", True), 
        arrow(370, 150, 300, 160, TEAL, 3), T(230, 256, "Butter all over the inside", 13, "middle", True)],
       "No gaps, or it sticks")

G.step(5, "Fill the basin", "A spoon filling the buttered pudding basin with the dark pudding mixture and levelling the top.",
       "Spoon the mixture into the basin and level the top.",
       [worktop(), basin(150, 120, 170, 96, "url(#k-fruit)", .86, "#94a3b8"), spoon(380, 70, 60, 40), arrow(380, 130, 330, 140, TEAL, 3) if False else "",
        L(165, 144, 305, 144, "#ffffff", 3, "6 5"), T(235, 112, "Level the top", 13, "middle", True, TEAL), T(235, 256, "Fill to just below the rim", 13, "middle", True)],
       "Press the mixture down gently")

G.step(6, "Cover with paper and foil", "The basin shown in layers: a disc of baking parchment on top, then foil with a pleat folded across the middle.",
       "Cover with a disc of baking parchment, then a sheet of foil. Fold a pleat across the middle to leave room for the pudding to rise.",
       [worktop(), basin(150, 148, 160, 68, "url(#k-fruit)", .85, "#94a3b8"), E(230, 140, 80, 10, "#fff7d6", "#d6b66e", 2),
        P("M130 128 Q230 70 330 128 Q230 112 130 128Z", "url(#k-foil)", "#94a3b8", 2.5), P("M220 90 Q230 76 240 90", "none", "#64748b", 3),
        callout(200, 138, 330, 160, "baking parchment disc", "start"), callout(280, 104, 330, 90, "foil with a pleat", "start"), T(235, 256, "Pleat = room to rise", 13, "middle", True, GREEN)],
       "Leave room for it to rise")

G.step(7, "Tie it tight", "String tied tightly around the foil under the rim of the basin, with a loop of string made into a handle.",
       "Tie the foil tightly under the rim of the basin with string. Make a loop of string over the top as a handle for lifting.",
       [worktop(), basin(150, 148, 170, 68, "url(#k-fruit)", .85, "#94a3b8"), P("M140 130 Q235 80 330 130 Q235 114 140 130Z", "url(#k-foil)", "#94a3b8", 2.5),
        P("M156 150 Q235 164 314 150", stroke="#a16207", sw=4), P("M156 150 Q235 40 314 150", stroke="#a16207", sw=3, op=.85) if False else P("M160 146 Q235 34 310 146", stroke="#a16207", sw=3),
        callout(300, 156, 340, 190, "String under the rim", "start"), callout(235, 70, 300, 70, "Loop handle", "start")],
       "Tight, so no water gets in")

G.step(8, "Set up the pan", "The basin standing on an upturned saucer inside a large pan, with boiling water reaching halfway up the basin and the lid on.",
       "Stand the basin on a steamer or upturned saucer in a large pan. Pour in boiling water until it reaches halfway up the basin, then put the lid on and bring to a gentle simmer.",
       [worktop(), hob(60, 208, 280), flame(200, 232, 4, 28, 10),
        pot(80, 100, 240, 108, .5, "url(#k-water)", False, True, items=E(200, 196, 40, 5, "url(#k-ceramic)", "#94a3b8", 2)),
        basin(160, 130, 80, 66, "url(#k-fruit)", .85, "#94a3b8") if False else "", callout(200, 190, 360, 130, "Saucer under the basin", "start"), callout(300, 160, 360, 160, "Water halfway up", "start", TEAL), pill(420, 210, "Gentle simmer", "#fff7ed", AMBER, AMBER, 12)],
       "Never let the pan boil dry")

G.step(9, "Steam for about 5 hours", "A pan with the lid on and a timer for about 5 hours, with a kettle topping up the boiling water each hour.",
       "Steam gently for about 5 hours, topping up with boiling water every hour.",
       [worktop(), hob(40, 208, 220), flame(150, 232, 3, 28, 10), pot(60, 120, 180, 88, .5, "url(#k-water)", True, True), steam(150, 90, 3),
        clock(380, 84, 32, 15, "About 5 hours"), P("M336 218 Q336 178 376 178 Q416 178 416 218Z", "url(#k-steel)", "#475569", 2.5), P("M416 192 q26 -6 32 -22", stroke="#475569", sw=6),
        T(376, 256, "Top up with boiling water every hour", 13, "middle", True, TEAL)],
       "Top up with boiling water, not cold")

G.step(10, "Cool and store", "A cooled pudding re-wrapped in fresh paper and foil standing on a shelf in a cool dark cupboard for up to 6 weeks.",
       "Cool, remove the foil and paper, then cover with fresh paper and foil. Store in a cool, dark place for up to 6 weeks.",
       [R(60, 60, 400, 170, "#1e293b", "#0f172a", 3, 10), R(70, 70, 380, 150, "#334155", "none", 0, 6), R(70, 160, 380, 8, "url(#k-wood)", "#8a5a25", 2, 2),
        basin(160, 104, 100, 56, "url(#k-fruit)", .85, "#94a3b8"), P("M150 96 Q210 60 270 96Z", "url(#k-foil)", "#94a3b8", 2),
        T(310, 110, "Cool, dark cupboard", 14, "start", True, "#ffffff"), T(310, 130, "Up to 6 weeks", 14, "start", True, "#fde68a")], "Fresh paper and foil, then store")

G.step(11, "Steam again and serve", "A pan steaming the pudding for two hours on Christmas Day, then the hot pudding turned out onto a warm plate with brandy butter.",
       "On Christmas Day, cover again and steam for about 2 hours until hot right through. Turn out onto a warm plate and serve with brandy butter or custard.",
       [worktop(), hob(30, 208, 170), flame(115, 232, 3, 24, 9), pot(48, 130, 134, 78, .5, "url(#k-water)", False, True), steam(115, 100, 2), clock(115, 76, 0, None) if False else "",
        T(115, 256, "Steam about 2 hours", 13, "middle", True), arrow(210, 170, 258, 170, TEAL, 3),
        E(370, 214, 100, 10, "url(#k-ceramic)", "#94a3b8", 2.5), P("M310 208 Q310 130 370 128 Q430 130 430 208Z", "url(#k-fruit)", "#1f0d04", 2.5),
        P("M318 158 Q370 124 422 158 Q412 182 400 164 Q388 188 376 166 Q362 190 350 166 Q334 186 326 166Z", "#ffffff", "#e2e8f0", 2),
        P("M358 128 q-14 -16 -26 -4 q10 14 26 4 M382 128 q14 -16 26 -4 q-10 14 -26 4", "#15803d", "#14532d", 2), E(370, 130, 5, 5, "#dc2626", "#7f1d1d", 1.5),
        T(370, 256, "Serve with brandy butter or custard", 13, "middle", True)],
       "Hot right through")

if __name__ == "__main__":
    G.write()
