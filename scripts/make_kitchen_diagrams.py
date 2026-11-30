"""Draw two explanatory diagrams for the kitchen guides.

Run from the project root:  python3 -I scripts/make_kitchen_diagrams.py
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "images"
TEAL = "#0f6b6b"
F = 'font-family="sans-serif"'


def t(x, y, s, size=13, anchor="middle", bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {F} font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'


def svg(slug, title, desc, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 {height}" role="img" '
            f'aria-labelledby="{slug}-t {slug}-d">\n  <title id="{slug}-t">{escape(title)}</title>\n'
            f'  <desc id="{slug}-d">{escape(desc)}</desc>\n'
            f'  <rect width="520" height="{height}" fill="#ffffff"/>\n  {body}\n</svg>\n')


def card(x, w, top, h, head, fill, stroke, lines, head2=None):
    p = [f'<rect x="{x}" y="{top}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="3"/>',
         t(x + w // 2, top + 26, head, 15, bold=True)]
    y = top + 50
    if head2:
        p.append(t(x + w // 2, y, head2, 12, bold=True, fill=stroke))
        y += 22
    for line in lines:
        p.append(t(x + w // 2, y, line, 13))
        y += 21
    return p


def veg_map():
    p = [t(260, 30, "Where each vegetable keeps best", 16)]
    p += card(14, 154, 46, 190, "Fridge", "#e8f1fb", "#1d6fa5",
              ["Salad leaves", "Broccoli", "Carrots", "Cucumber", "Peppers", "Mushrooms", "(in a paper bag)"])
    p += card(183, 154, 46, 190, "Cool, dark place", "#f5ede3", "#7a5a3a",
              ["Potatoes", "(in a paper bag)", "Sweet potatoes", "Pumpkin and squash", "", "Never in the fridge"])
    p += card(352, 154, 46, 190, "Dry, airy place", "#fdf6df", "#a16207",
              ["Onions", "Garlic", "(in a basket,", "not in a bag)", "", "Keep them away", "from potatoes"])
    p.append(t(260, 268, "Bananas, apples and ripe tomatoes give off a gas that spoils vegetables faster.", 12))
    p.append(t(260, 286, "Keep them in a separate bowl.", 12))
    return svg("store-vegetables-longer-step1", "Where to keep each vegetable",
               "Three boxes. Fridge: salad leaves, broccoli, carrots, cucumber, peppers and mushrooms in a paper bag. Cool dark place: potatoes in a paper bag, sweet potatoes, pumpkin and squash, never in the fridge. Dry airy place: onions and garlic in a basket, away from potatoes. A note says bananas, apples and ripe tomatoes should be kept in a separate bowl.",
               304, "\n  ".join(p))


def thaw_methods():
    p = [t(260, 30, "Three safe ways to thaw food", 16)]
    p += card(14, 154, 46, 200, "In the fridge", "#e8f1fb", "#1d6fa5",
              ["On a plate, on the", "bottom shelf", "", "About 12 to 24 hours", "Cook within a day"], head2="Safest, slowest")
    p += card(183, 154, 46, 200, "In cold water", "#e6f2f2", TEAL,
              ["Sealed, leak-proof bag", "in a bowl of cold water", "Change the water", "every 30 minutes", "Cook straight away"], head2="Faster: 1 to 3 hours")
    p += card(352, 154, 46, 200, "In the microwave", "#fdf6df", "#a16207",
              ["Use the defrost setting", "Turn the food over", "halfway through", "", "Cook straight away"], head2="Fastest: minutes")
    p.append(t(260, 274, "Never thaw raw meat or fish on the worktop or in hot water.", 13, bold=True, fill="#b91c1c"))
    return svg("defrost-food-safely-step1", "Three safe ways to thaw food",
               "Three boxes. In the fridge: on a plate on the bottom shelf, about 12 to 24 hours, safest but slowest. In cold water: in a sealed bag in a bowl, change the water every 30 minutes, 1 to 3 hours. In the microwave: defrost setting, fastest, cook straight away. A warning says never thaw raw meat or fish on the worktop or in hot water.",
               292, "\n  ".join(p))


def main():
    for name, fn in [("store-vegetables-longer-step1.svg", veg_map), ("defrost-food-safely-step1.svg", thaw_methods)]:
        (OUT / name).write_text(fn(), encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    sys.exit(main())
