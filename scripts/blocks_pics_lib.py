"""Shapes shared by the block course section pictures (Tobbo, snow board, presents, snowman, tree, block tiles).
Used by make_blocks_course_section_pictures.py and make_blocks_course_2_section_pictures.py.
The pictures show at about a fifth of the card, so shapes are big and there is little or no text."""
from section_pics_lib import *

SNOW, SNOW2 = ("#eaf5ff", "#93c5fd"), ("#dcecfb", "#93c5fd")
NAVY = ("#1f2937", "#0f2a44")
TRAIL = BLUE[1]


def board(p, cols, rows, s):
    """A snow grid centred in the picture. Returns a function giving the centre of square (column, row)."""
    x, y = (W - cols * s) / 2, (H - rows * s) / 2
    for r in range(rows):
        for k in range(cols):
            p.rect(x + k * s, y + r * s, s, s, SNOW if (r + k) % 2 == 0 else SNOW2, 0, 2)
    return lambda k, r: (x + k * s + s / 2, y + r * s + s / 2)


def pip(p, cx, cy, s):
    """Tobbo the Penguin, about s high."""
    u = s / 100
    g = [f'<g transform="translate({cx:.1f} {cy:.1f}) scale({u:.3f})">',
         '<path d="M-20 44h-14l8 8h14zM20 44h14l-8 8h-14z" fill="#f97316"/>',
         '<ellipse cx="-34" cy="10" rx="9" ry="24" transform="rotate(22 -34 10)" fill="#1f2937"/>',
         '<ellipse cx="34" cy="10" rx="9" ry="24" transform="rotate(-22 34 10)" fill="#1f2937"/>',
         '<ellipse cx="0" cy="0" rx="34" ry="48" fill="#1f2937"/>',
         '<ellipse cx="0" cy="12" rx="24" ry="33" fill="#ffffff"/>',
         '<circle cx="-11" cy="-22" r="10" fill="#ffffff"/><circle cx="11" cy="-22" r="10" fill="#ffffff"/>',
         '<circle cx="-9" cy="-21" r="4.5" fill="#0f172a"/><circle cx="9" cy="-21" r="4.5" fill="#0f172a"/>',
         '<path d="M-10 -10h20L0 3z" fill="#f97316"/></g>']
    p.raw("".join(g))


def gift(p, cx, cy, s, col=("#fecaca", "#b91c1c")):
    h = s / 2
    p.rect(cx - h, cy - h * .5, s, s * .78, col, 4, 3)
    p.rect(cx - h * 1.1, cy - h * .72, s * 1.1, s * .26, col, 3, 3)
    p.path(f"M{cx} {cy - h * .72}V{cy + s * .53}", "#b45309", sw=max(4, s / 8))
    p.path(f"M{cx} {cy - h * .72}q{-h * .8} {-h * .8} {-h * .6} 0M{cx} {cy - h * .72}q{h * .8} {-h * .8} {h * .6} 0", "#b45309", sw=4)


def snowman(p, cx, cy, s=1):
    col = ("#ffffff", "#5b8fc9")
    p.circle(cx, cy + 11 * s, 18 * s, col, 3); p.circle(cx, cy - 15 * s, 12 * s, col, 3)
    p.poly([(cx, cy - 16 * s), (cx + 12 * s, cy - 13 * s), (cx, cy - 10 * s)], ("#f97316", "#f97316"), 1)
    for dx in (-5, 5):
        p.circle(cx + dx * s, cy - 19 * s, 1.8 * s, NAVY, 1)


def tree(p, cx, cy, s=1):
    col = ("#22c55e", "#15803d")
    p.rect(cx - 6 * s, cy + 18 * s, 12 * s, 14 * s, ("#b45309", "#78350f"), 2, 2)
    for top, half, base in ((-34, 17, -12), (-20, 22, 4), (-6, 27, 20)):
        p.poly([(cx, cy + top * s), (cx + half * s, cy + base * s), (cx - half * s, cy + base * s)], col, 3)
    star(p, cx, cy - 36 * s, 8 * s)


def star(p, cx, cy, r, col=("#facc15", "#b45309")):
    pts = [(cx + (r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5),
            cy - (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5)) for i in range(10)]
    p.poly(pts, col, 2)


def trail(p, *pts, dash=None):
    d = f"M{pts[0][0]} {pts[0][1]}" + "".join(f"L{x} {y}" for x, y in pts[1:])
    p.line(d, stroke=TRAIL, dash=dash)


def tile(p, x, y, s, col, way=None):
    """A square block tile, with a white arrow when way is up, down, left or right."""
    p.rect(x, y, s, s, col, s * .18, 4)
    if way:
        turn = {"up": 0, "right": 90, "down": 180, "left": 270}[way]
        p.raw(f'<path transform="translate({x + s / 2} {y + s / 2}) rotate({turn}) scale({s / 100})" '
              f'd="M0 -32L30 2H12V32H-12V2H-30Z" fill="{col[1]}"/>')


def loop(p, cx, cy, r, col=GREEN[1]):
    """Two arrows chasing each other: repeat."""
    for a0, a1 in ((20, 160), (200, 340)):
        def pt(a):
            return cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))
        (x0, y0), (x1, y1) = pt(a0), pt(a1)
        p.line(f"M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}", stroke=col)
