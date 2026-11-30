"""Draws the 18 category icons (images/categories/) and the extra tool icons (images/tools/).

Same style as the existing tool icons: a 16 x 16 pixel grid on the teal tile, flat colours, no outlines.
Run from the project folder:  python3 scripts/make_icons.py
Each icon is written as an SVG of plain <rect> pixels (side by side pixels of one colour are merged).
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TILE = "#0f6b6b"

# Palette (the same colours the existing tool icons use, plus a few for the new subjects).
W, L, G, D = "#ffffff", "#cbd5e1", "#94a3b8", "#64748b"   # white, light grey, grey, slate
K = "#0b2e33"                                              # ink (dark teal)
S, B = "#7dd3fc", "#3b82f6"                                # sky, blue
A, a, O = "#fbbf24", "#fde68a", "#c27c0e"                  # amber, pale amber, brown
R, r = "#ef4444", "#b91c1c"                                # red, dark red
N, n, M = "#4ade80", "#15803d", "#bbf7d0"                  # green, dark green, mint
P = "#f9a8d4"                                              # pink


class Icon:
    def __init__(self):
        self.px = {}

    def dot(self, x, y, c):
        if 0 <= x < 16 and 0 <= y < 16:
            self.px[(x, y)] = c

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.dot(xx, yy, c)

    def dots(self, points, c):
        for x, y in points:
            self.dot(x, y, c)

    def line(self, x0, y0, x1, y1, c):
        """Pixel line between two points (Bresenham)."""
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
        err = dx + dy
        while True:
            self.dot(x0, y0, c)
            if (x0, y0) == (x1, y1):
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy; x0 += sx
            if e2 <= dx:
                err += dx; y0 += sy

    def disc(self, cx, cy, rad, c):
        """Filled pixel circle centred on (cx, cy); cx and cy may be halves for even sizes."""
        for y in range(16):
            for x in range(16):
                if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= rad ** 2:
                    self.dot(x, y, c)

    def ring(self, cx, cy, rad, c, width=1.0):
        for y in range(16):
            for x in range(16):
                d = ((x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2) ** 0.5
                if rad - width < d <= rad:
                    self.dot(x, y, c)

    def svg(self):
        parts = [f'<rect width="16" height="16" fill="{TILE}"/>']
        for y in range(16):
            x = 0
            while x < 16:
                c = self.px.get((x, y))
                if c is None:
                    x += 1
                    continue
                x2 = x
                while x2 + 1 < 16 and self.px.get((x2 + 1, y)) == c:
                    x2 += 1
                parts.append(f'<rect x="{x}" y="{y}" width="{x2 - x + 1}" height="1" fill="{c}"/>')
                x = x2 + 1
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="32" height="32" '
                'shape-rendering="crispEdges" aria-hidden="true">' + "".join(parts) + "</svg>\n")


CATEGORY = {}
TOOL = {}


def category(name):
    def wrap(fn):
        i = Icon()
        fn(i)
        CATEGORY[name] = i
        return fn
    return wrap


def tool(name):
    def wrap(fn):
        i = Icon()
        fn(i)
        TOOL[name] = i
        return fn
    return wrap


# ---------------------------------------------------------------- categories

@category("home-repairs")      # toolbox
def _(i):
    i.rect(5, 2, 6, 1, G); i.rect(4, 3, 1, 3, G); i.rect(11, 3, 1, 3, G)     # handle
    i.rect(2, 6, 12, 7, R)
    i.rect(2, 12, 12, 1, r)
    i.rect(2, 8, 12, 1, r)                                                   # lid line
    i.rect(7, 7, 2, 3, A)                                                    # latch


@category("garden")            # plant in a pot
def _(i):
    i.rect(7, 6, 2, 4, n)                                                    # stem
    i.rect(2, 3, 5, 3, N); i.rect(3, 6, 4, 1, N)                             # left leaf
    i.rect(9, 2, 5, 3, N); i.rect(9, 5, 4, 1, N)                             # right leaf
    i.dots([(6, 5), (7, 4), (9, 4), (10, 3)], n)
    i.rect(3, 10, 10, 2, O)                                                  # pot rim
    i.rect(4, 12, 8, 3, O)
    i.rect(3, 10, 10, 1, A)


@category("aquarium")          # fish
def _(i):
    i.rect(5, 6, 7, 6, A); i.rect(4, 7, 9, 4, A); i.rect(6, 5, 4, 1, A); i.rect(6, 12, 4, 1, A)
    i.dots([(2, 6), (3, 7), (3, 8), (2, 10), (3, 10), (3, 9)], O)             # tail
    i.rect(1, 6, 2, 1, O); i.rect(1, 11, 2, 1, O); i.rect(2, 7, 2, 4, O)
    i.rect(7, 6, 1, 6, O)                                                    # stripe
    i.dot(10, 8, W); i.dot(11, 8, K)                                         # eye
    i.dot(12, 10, O)                                                         # mouth
    i.dots([(13, 3), (12, 2), (14, 5)], W)                                   # bubbles


@category("kitchen")           # tap with a drop
def _(i):
    i.rect(5, 1, 4, 1, L)                                                    # handle
    i.rect(6, 2, 2, 3, G)                                                    # stem
    i.rect(3, 5, 10, 2, G); i.rect(3, 5, 10, 1, L)                           # body
    i.rect(11, 7, 2, 2, G)                                                   # spout
    i.dot(12, 10, S); i.dot(12, 11, S); i.disc(12, 13, 1.9, S)               # drop


@category("cooking")           # pot with steam
def _(i):
    i.dots([(4, 1), (5, 2), (4, 3), (10, 1), (11, 2), (10, 3)], W)           # steam
    i.rect(7, 5, 2, 1, A)                                                    # lid knob
    i.rect(2, 6, 12, 1, L)                                                   # lid
    i.rect(2, 7, 12, 6, R); i.rect(2, 12, 12, 1, r)
    i.rect(0, 8, 2, 2, L); i.rect(14, 8, 2, 2, L)                            # handles


@category("cleaning")          # bucket with suds
def _(i):
    i.rect(4, 1, 8, 1, G); i.rect(3, 2, 1, 5, G); i.rect(12, 2, 1, 5, G)     # handle
    i.rect(3, 5, 10, 2, W); i.rect(4, 4, 3, 1, W); i.rect(8, 3, 3, 2, W); i.dot(6, 3, W)
    i.rect(2, 7, 12, 1, L)                                                   # rim
    i.rect(3, 8, 10, 3, S); i.rect(4, 11, 8, 3, S)
    i.rect(3, 10, 10, 1, B); i.rect(4, 13, 8, 1, B)


@category("bikes")             # bicycle
def _(i):
    i.ring(3.5, 11.5, 3.2, L); i.ring(12.5, 11.5, 3.2, L)                    # wheels
    i.dot(3, 11, G); i.dot(12, 11, G)                                        # hubs
    i.line(3, 11, 6, 6, A)                                                   # seat stay
    i.line(7, 11, 6, 6, A)                                                   # seat tube
    i.line(3, 11, 7, 11, A)                                                  # chain stay
    i.line(6, 6, 11, 6, A)                                                   # top tube
    i.line(7, 11, 11, 7, A)                                                  # down tube
    i.line(11, 6, 12, 11, A)                                                 # head tube and fork
    i.rect(5, 5, 3, 1, L)                                                    # saddle
    i.rect(11, 4, 3, 1, G); i.dot(11, 5, G)                                  # handlebar


@category("phones")            # smartphone
def _(i):
    i.rect(4, 1, 8, 14, L)
    i.rect(5, 2, 6, 11, K)
    i.rect(6, 3, 2, 2, A); i.rect(9, 3, 2, 2, N)
    i.rect(6, 6, 2, 2, S); i.rect(9, 6, 2, 2, R)
    i.rect(6, 9, 2, 2, P); i.rect(9, 9, 2, 2, W)
    i.rect(7, 13, 2, 1, G)


@category("computers")         # laptop
def _(i):
    i.rect(2, 2, 12, 9, L)
    i.rect(3, 3, 10, 7, K)
    i.rect(4, 4, 5, 1, S); i.rect(4, 6, 7, 1, S); i.rect(4, 8, 4, 1, A)      # lines on the screen
    i.rect(0, 11, 16, 2, G); i.rect(0, 11, 16, 1, L)
    i.rect(6, 12, 4, 1, D)


@category("cloud")             # cloud with an up arrow
def _(i):
    i.rect(3, 6, 11, 6, W); i.rect(5, 4, 4, 2, W); i.rect(8, 3, 4, 3, W); i.rect(2, 8, 13, 3, W)
    i.rect(2, 11, 13, 1, L)
    i.rect(7, 4, 2, 1, B); i.rect(6, 5, 4, 1, B); i.rect(5, 6, 6, 1, B)      # arrow head
    i.rect(7, 7, 2, 5, B)                                                    # arrow shaft


@category("online-safety")     # shield with a tick
def _(i):
    i.rect(3, 2, 10, 7, N); i.rect(4, 9, 8, 2, N); i.rect(5, 11, 6, 1, N); i.rect(6, 12, 4, 1, N); i.rect(7, 13, 2, 1, N)
    i.rect(3, 2, 10, 1, M)
    i.dots([(5, 7), (6, 8), (7, 9), (8, 8), (9, 7), (10, 6), (11, 5)], W)    # tick
    i.dots([(5, 6), (6, 7), (7, 8), (8, 7), (9, 6), (10, 5), (11, 4)], W)


@category("furniture")         # armchair
def _(i):
    i.rect(3, 2, 10, 7, O); i.rect(4, 3, 8, 5, A)                            # back
    i.rect(1, 7, 3, 6, O); i.rect(12, 7, 3, 6, O)                            # arms
    i.rect(3, 9, 10, 3, A); i.rect(3, 11, 10, 1, O)                          # seat
    i.rect(2, 13, 2, 2, O); i.rect(12, 13, 2, 2, O)                          # feet


@category("cars")              # car, side on
def _(i):
    i.rect(5, 3, 6, 1, R); i.rect(4, 4, 8, 1, R)                             # roof
    i.rect(5, 4, 2, 3, S); i.rect(8, 4, 3, 3, S)                             # windows
    i.rect(1, 7, 14, 4, R); i.rect(1, 10, 14, 1, r)                          # body
    i.rect(1, 8, 2, 1, A); i.rect(13, 8, 2, 1, A)                            # lights
    i.disc(4.5, 11.5, 2.3, K); i.disc(11.5, 11.5, 2.3, K)                    # wheels
    i.dot(4, 11, G); i.dot(11, 11, G)


@category("study")             # open book and a pencil
def _(i):
    i.rect(1, 3, 6, 9, W); i.rect(9, 3, 6, 9, W); i.rect(7, 3, 2, 9, L)      # pages
    i.rect(1, 12, 14, 1, S)                                                  # cover edge
    i.rect(2, 5, 4, 1, G); i.rect(2, 7, 4, 1, G); i.rect(2, 9, 4, 1, G)
    i.rect(10, 5, 4, 1, G); i.rect(10, 7, 4, 1, G); i.rect(10, 9, 3, 1, G)
    i.rect(1, 3, 14, 1, L)


@category("laundry")           # t-shirt
def _(i):
    i.rect(5, 2, 6, 12, A); i.rect(1, 3, 4, 4, A); i.rect(11, 3, 4, 4, A)    # body and sleeves
    i.rect(5, 2, 6, 1, O); i.rect(6, 3, 4, 1, O)                             # neck
    i.rect(1, 6, 4, 1, O); i.rect(11, 6, 4, 1, O)                            # sleeve hems
    i.rect(5, 13, 6, 1, O)
    i.rect(2, 4, 3, 1, a); i.rect(11, 4, 3, 1, a)


@category("money")             # stack of coins
def _(i):
    for y in (11, 7, 3):
        i.rect(3, y, 10, 3, A); i.rect(3, y + 2, 10, 1, O); i.rect(3, y, 10, 1, a)
    i.rect(2, 4, 1, 8, O); i.rect(13, 4, 1, 8, O)


@category("life-hacks")        # light bulb
def _(i):
    i.rect(5, 2, 6, 7, A); i.rect(4, 3, 8, 4, A); i.rect(6, 9, 4, 1, A)
    i.rect(6, 3, 2, 2, a)
    i.rect(6, 10, 4, 1, L); i.rect(6, 12, 4, 1, L); i.rect(7, 13, 2, 2, G); i.rect(6, 11, 4, 1, G)
    i.dots([(1, 4), (2, 4), (13, 4), (14, 4), (2, 1), (13, 1), (1, 8), (14, 8)], A)


@category("sports")            # basketball
def _(i):
    i.disc(8, 8, 6.4, "#f59e0b")
    lines = Icon()
    lines.rect(7, 2, 2, 12, K); lines.rect(2, 7, 12, 2, K)                   # centre lines
    lines.ring(-1.5, 8, 6.6, K, 1.3); lines.ring(17.5, 8, 6.6, K, 1.3)       # side curves
    for (x, y), c in lines.px.items():
        if (x + 0.5 - 8) ** 2 + (y + 0.5 - 8) ** 2 <= 6.4 ** 2:
            i.px[(x, y)] = c


# ---------------------------------------------------------------- tools

@tool("table")                 # "Flat surface", "Clean, flat surface such as a bed or table"
def _(i):
    i.rect(1, 5, 14, 2, L); i.rect(1, 5, 14, 1, W)                           # table top
    i.rect(2, 7, 1, 7, G); i.rect(13, 7, 1, 7, G)                            # legs
    i.rect(3, 7, 10, 1, D)                                                   # shadow under the top
    i.rect(5, 2, 4, 3, S)                                                    # something folded on it
    i.rect(5, 2, 4, 1, W)


@tool("address")               # "The recipient's name and address"
def _(i):
    i.rect(1, 3, 14, 10, W)
    i.dots([(2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (9, 8), (10, 7), (11, 6), (12, 5), (13, 4)], L)
    i.rect(2, 9, 6, 1, D); i.rect(2, 11, 8, 1, D)                            # name and address lines
    i.rect(11, 9, 3, 3, R)                                                   # stamp
    i.rect(12, 10, 1, 1, W)


@tool("shade")                 # "A cool, shaded spot"
def _(i):
    i.rect(5, 1, 6, 3, N); i.rect(3, 3, 10, 3, N); i.rect(4, 6, 8, 1, n); i.rect(2, 4, 12, 1, N)
    i.rect(7, 7, 2, 6, O)                                                    # trunk
    i.rect(2, 13, 12, 2, n)                                                  # shadow on the ground
    i.rect(4, 13, 8, 1, M)


@tool("airy-room")             # "Warm airy room": a window with the sun and moving air
def _(i):
    i.rect(1, 1, 14, 14, L)
    i.rect(2, 2, 12, 12, S)
    i.rect(7, 2, 2, 12, L); i.rect(2, 7, 12, 2, L)                           # frame
    i.disc(4.5, 4.5, 1.6, A)                                                 # sun
    i.dots([(10, 4), (11, 3), (12, 4), (13, 3)], W)                          # air
    i.dots([(10, 11), (11, 10), (12, 11), (13, 10)], W)


@tool("football-socks")        # "Football socks"
def _(i):
    i.rect(4, 1, 5, 9, W); i.rect(4, 3, 5, 1, R); i.rect(4, 6, 5, 1, R)      # leg with stripes
    i.rect(4, 9, 9, 4, W); i.rect(11, 10, 2, 3, W)                           # foot
    i.rect(4, 12, 9, 1, L); i.rect(4, 1, 5, 1, L)
    i.rect(5, 9, 2, 1, L)


@tool("exercise-mat")          # "An exercise mat (optional)": a rolled-up mat
def _(i):
    i.rect(5, 4, 10, 8, P); i.rect(5, 4, 10, 1, "#fbcfe8"); i.rect(5, 11, 10, 1, "#be185d")   # the roll, side on
    i.disc(5, 8, 4, "#f472b6")                                                                # rolled end
    i.ring(5, 8, 3, "#be185d"); i.ring(5, 8, 1.4, "#be185d")                                  # spiral
    i.rect(11, 4, 1, 8, "#be185d")                                                            # strap


@tool("hoop")                  # "A hoop with a free-throw line"
def _(i):
    i.rect(2, 1, 12, 6, W); i.rect(5, 3, 6, 3, r)                            # backboard and target square
    i.rect(6, 4, 4, 1, W)
    i.rect(4, 7, 8, 1, A)                                                    # rim
    i.dots([(5, 8), (7, 8), (9, 8), (11, 8), (6, 9), (8, 9), (10, 9), (7, 10), (9, 10)], W)   # net
    i.dots([(6, 8), (8, 8), (10, 8), (5, 9), (7, 9), (9, 9), (11, 9), (8, 10)], L)
    i.rect(2, 13, 12, 1, O); i.rect(2, 14, 12, 1, A)                         # floor and free-throw line


def main():
    out = ROOT / "images" / "categories"
    out.mkdir(parents=True, exist_ok=True)
    for name, icon in CATEGORY.items():
        (out / f"{name}.svg").write_text(icon.svg(), encoding="utf-8")
    for name, icon in TOOL.items():
        (ROOT / "images" / "tools" / f"{name}.svg").write_text(icon.svg(), encoding="utf-8")
    print(f"Wrote {len(CATEGORY)} category icons and {len(TOOL)} tool icons.")


if __name__ == "__main__":
    main()
