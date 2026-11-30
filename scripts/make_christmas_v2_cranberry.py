"""Cranberry sauce diagrams (v2, richer style). Writes images/christmas-cranberry-sauce-v2*.svg."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa
from xmas_common import Guide, orange, sugar_bowl

G = Guide("christmas-cranberry-sauce")

# main -----------------------------------------------------------------------------------------------
G.main("Cranberry sauce", "A saucepan of glossy dark red cranberry sauce with burst berries, beside a small bowl of whole berries and an orange.",
       [worktop(), hobpot(150, 132, 170, 90, .85, "url(#k-cranb)", berries(165, 305, 160, 215, 16, 5, 8, 6), flames=0, handle=True),
        bowl(380, 176, 90, 46, "url(#k-cranb)", .8, items=berries(390, 460, 190, 215, 8, 9, 7)), orange(70, 194, 28),
        steam(235, 120, 3)], cap="Homemade cranberry sauce", sub="Ready in about 20 minutes, plus cooling")

# 1 measure
G.step(1, "Measure into the pan", "A bowl of sugar and a jug of water with arrows pointing into a medium saucepan on the worktop.",
       "Put 150 ml water and 150 g caster sugar into a medium saucepan.",
       [worktop(), sugar_bowl(44, 176), jug(168, 152, 46, 70, "url(#k-water)", .55),
        pot(296, 142, 140, 80, .18, "url(#k-water)", True, items=E(366, 212, 30, 6, "#ffffff", "none", 0)),
        arrow(134, 170, 164, 170), arrow(222, 150, 284, 150),
        T(87, 256, "150 g sugar", 13, "middle", True), T(191, 256, "150 ml water", 13, "middle", True),
        T(366, 256, "Medium saucepan", 13, "middle", True)],
       "Water and sugar go in first")

# 2 zest
peel = ('<rect x="0" y="0" width="400" height="400" fill="#fff"/>'
        '<rect x="30" y="38" width="130" height="22" fill="#f97316"/>'
        '<rect x="30" y="60" width="130" height="38" fill="#fffbeb"/>'
        '<rect x="30" y="98" width="130" height="50" fill="#fdba74"/>'
        + "".join(L(30 + i * 26, 100, 30 + i * 26, 148, "#fff7ed", 3) for i in range(1, 5)))
zest = "".join(L(305 + (i * 11) % 60, 108 + (i * 17) % 34, 310 + (i * 11) % 60, 112 + (i * 17) % 34, "#f97316", 3) for i in range(14))
G.step(2, "Grate the zest", "A magnified slice of orange peel showing the thin orange zest layer and the white pith, beside an orange being grated over the saucepan.",
       "Grate the zest of 1 orange into the pan. Take only the orange skin.",
       [worktop(), pot(270, 152, 150, 70, .3, "url(#k-water)", False),
        R(300, 60, 62, 90, "url(#k-steel)", "#475569", 2, 5), orange(332, 74, 24),
        "".join(E(311 + c * 20, 100 + r * 18, 3, 3, "#334155", "none", 0) for c in range(3) for r in range(3)),
        zest, arrow(250, 96, 292, 96, "#ea580c", 3),
        zoom_ring(112, 116, 62, peel, None),
        T(112, 84, "ZEST: take", 11, "middle", True, "#c2410c"), T(112, 128, "PITH: leave", 11, "middle", True, RED),
        T(112, 196, "Orange part only. The white", 13, "middle", True), T(112, 212, "pith is bitter.", 13, "middle", True),
        T(345, 256, "Zest falls into the pan", 13, "middle", True)],
       "Zest: orange skin only")

# 3 dissolve
G.step(3, "Dissolve the sugar", "A saucepan on a hob over a medium flame with a wooden spoon stirring the clear sugar syrup and a few grains of sugar left at the bottom.",
       "Put the pan on a medium heat. Stir until all the sugar has dissolved and the liquid is clear.",
       [worktop(), hobpot(150, 142, 180, 74, .6, "url(#k-water)", "".join(E(180 + i * 21, 205, 1.8, 1.8, "#ffffff", "none", 0) for i in range(7)), flames=3, fsize=14),
        spoon(255, 96, 90, -18), curve_arrow(250, 158, 26, 200, 330, TEAL, 3),
        callout(215, 206, 370, 100, "Sugar grains left", "start"), callout(290, 182, 345, 140, "Clear = dissolved", "start", GREEN),
        pill(86, 212, "Medium heat", "#fff7ed", AMBER, AMBER, 13)],
       "Stir until the liquid is clear")

# 4 boil
G.step(4, "Bring to the boil", "A saucepan of clear syrup with large bubbles breaking across the surface over a high flame.",
       "Turn the heat up and bring the syrup to the boil. Large bubbles break across the whole surface.",
       [worktop(), hobpot(150, 142, 180, 74, .6, "url(#k-water)", bubbles(170, 310, 158, 9, 4, 7), flames=4, fsize=18, steam_n=4),
        callout(262, 158, 370, 128, "Large bubbles", "start"), pill(86, 212, "Higher heat", "#fff7ed", AMBER, AMBER, 13)],
       "Boil for about 1 minute")

# 5 add berries
G.step(5, "Add the cranberries", "A bag of fresh cranberries being tipped into the boiling syrup in the saucepan.",
       "Add 300 g cranberries, fresh or frozen. Bring back to the boil.",
       [worktop(), hobpot(190, 150, 180, 72, .55, "url(#k-water)", bubbles(205, 355, 166, 6, 2, 6) + berries(210, 350, 170, 205, 6, 11, 8), flames=3, fsize=14),
        P("M70 90 L136 74 L150 150 L80 160Z", "#fecdd3", "#9f1239", 2.5), T(111, 125, "300 g", 14, "middle", True, "#9f1239"),
        berries(150, 215, 120, 150, 6, 3, 8), arrow(160, 150, 210, 170, TEAL, 3),
        T(110, 190, "Fresh or frozen", 13, "middle", True), pill(420, 104, "Back to the boil", "#fff7ed", AMBER, AMBER, 12)],
       "Tip the berries in carefully")

# 6 simmer
G.step(6, "Simmer until they burst", "A saucepan over a low flame with cranberries that have split open, beside a timer showing 5 to 10 minutes.",
       "Turn the heat down to a gentle simmer. Cook for 5 to 10 minutes, stirring now and then, until most berries have burst.",
       [worktop(), hobpot(60, 150, 190, 72, .6, "url(#k-cranb)", berries(75, 235, 170, 212, 11, 5, 8, 8), flames=2, fsize=9),
        spoon(160, 100, 80, -12),
        clock(415, 100, 38, 10, "5 to 10 minutes"), callout(225, 186, 232, 128, "Split berries = ready", "start", GREEN),
        pill(415, 190, "Low heat", "#fff7ed", AMBER, AMBER, 13)],
       "Stir now and then")

# 7 liqueur
G.step(7, "Take off the heat", "A saucepan of finished cranberry sauce with the heat switched off and a small glass of orange liqueur being poured in.",
       "Take the pan off the heat. If you like, stir in 1 tablespoon of orange liqueur.",
       [worktop(), pot(90, 140, 190, 82, .75, "url(#k-cranb)", True, items=berries(145, 300, 170, 212, 12, 6, 8, 12)),
        steam(185, 130, 2), P("M380 76 L430 76 L424 128 Q422 136 414 136 L396 136 Q388 136 386 128Z", "url(#k-glassg)", "#64748b", 2.5),
        P("M386 100 L424 100 L422 128 Q420 134 414 134 L396 134 Q390 134 388 128Z", "#fb923c", "none", 0),
        arrow(375, 112, 296, 146, TEAL, 3), T(405, 162, "1 tbsp", 13, "middle", True), T(405, 178, "orange liqueur", 13, "middle", True),
        T(405, 194, "(optional)", 12, "middle", False, MUTE), pill(185, 104, "Heat off", "#f0fdf4", GREEN, GREEN, 13)],
       "Stir it in and the sauce is done")

# 8 cool and store
G.step(8, "Cool and store", "A bowl of cranberry sauce cooling beside a clock showing one hour, then a covered bowl on a fridge shelf for up to 7 days.",
       "Pour into a bowl and leave to cool for 1 hour. It thickens as it cools. Cover and keep in the fridge for up to 7 days.",
       [worktop(), bowl(48, 176, 130, 46, "url(#k-cranb)", .8, items=berries(60, 165, 190, 215, 7, 8, 7)), steam(112, 168, 2, 24, .4),
        clock(232, 112, 32, 60, "1 hour"), arrow(262, 150, 330, 150, "#64748b", 3),
        fridge(340, 82, 124, 140), R(358, 150, 70, 26, "url(#k-ceramic)", "#94a3b8", 2, 4), P("M356 150 Q393 138 430 150", "url(#k-ceramic)", "#94a3b8", 2.5),
        T(112, 256, "Cool uncovered", 13, "middle", True), T(402, 256, "Up to 7 days", 13, "middle", True)],
       "Thickens as it cools")

if __name__ == "__main__":
    G.write()
