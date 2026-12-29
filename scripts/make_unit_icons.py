#!/usr/bin/env python3
"""Draws the unit icons for the course pages: images/units/<unit slug>.svg (43 units, plus document.svg).

Same style as the category icons: a 16 x 16 pixel grid on the teal tile, flat shaded colours, no outlines,
shape-rendering="crispEdges". It reuses the Icon class and the palette from make_icons.py, so every file has the
same format as images/categories/*.svg. The icons are decorative (the card shows alt="").

Run from the project folder:  python3 scripts/make_unit_icons.py
To change an icon, edit its block below and run the script again. The file name is the unit slug.
"""
from pathlib import Path

from make_icons import Icon, TILE, W, L, G, D, K, S, B, A, a, O, R, r, N, n, M, P

ROOT = Path(__file__).resolve().parent.parent
UNIT = {}


def unit(slug):
    """Decorator: draw one icon and file it under its unit slug."""
    def wrap(fn):
        i = Icon()
        fn(i)
        UNIT[slug] = i
        return fn
    return wrap


# ------------------------------------------------------------ IGCSE ICT, Theory

@unit("types-of-computers")          # desktop monitor and a phone
def _(i):
    i.rect(1, 2, 10, 7, L); i.rect(2, 3, 8, 5, K)                            # monitor and screen
    i.rect(3, 4, 4, 1, S); i.rect(3, 6, 5, 1, A)                             # lines on the screen
    i.rect(5, 9, 2, 2, G); i.rect(3, 11, 6, 1, G)                            # stand and base
    i.rect(11, 6, 4, 8, D); i.rect(12, 7, 2, 5, K); i.dot(12, 8, S)          # phone
    i.dot(12, 10, N); i.rect(12, 13, 2, 1, L)


@unit("input-and-output")            # printer
def _(i):
    i.rect(4, 1, 8, 9, W)                                                    # paper going in
    i.rect(5, 2, 4, 1, B); i.rect(5, 4, 6, 1, G); i.rect(5, 6, 6, 1, G); i.rect(5, 8, 3, 1, G)
    i.rect(1, 9, 14, 5, D); i.rect(1, 9, 14, 1, G)                           # printer body
    i.rect(3, 11, 10, 1, K); i.dot(13, 12, N); i.dot(12, 12, A)
    i.rect(4, 12, 8, 3, W); i.rect(5, 13, 6, 1, G)                           # printed page


@unit("storage-devices")             # hard disk drive, seen from above
def _(i):
    i.rect(1, 2, 14, 12, D); i.rect(2, 3, 12, 10, L)                         # case and lid
    i.disc(6.5, 8.5, 4.4, G); i.ring(6.5, 8.5, 4.4, W, 0.9); i.disc(6.5, 8.5, 1.5, D)   # platter and spindle
    i.line(12, 4, 9, 7, K); i.rect(12, 3, 2, 2, K)                           # read arm and pivot
    i.rect(10, 13, 4, 1, A)                                                  # connector


@unit("computer-networks")           # server joined to two computers
def _(i):
    i.rect(4, 1, 8, 4, L); i.rect(5, 2, 6, 2, K); i.dot(6, 3, N); i.dot(7, 3, A)
    i.rect(7, 5, 2, 2, W); i.rect(2, 7, 12, 1, W); i.rect(2, 8, 2, 2, W); i.rect(12, 8, 2, 2, W)
    i.rect(0, 10, 6, 4, L); i.rect(1, 11, 4, 2, K); i.rect(2, 14, 2, 1, G)
    i.rect(10, 10, 6, 4, L); i.rect(11, 11, 4, 2, K); i.rect(12, 14, 2, 1, G)
    i.dot(2, 12, S); i.dot(12, 12, S)


@unit("effects-of-using-ict")        # balance scales: good and bad effects
def _(i):
    i.rect(7, 1, 2, 2, O); i.rect(7, 3, 2, 9, A); i.rect(1, 3, 14, 1, A)     # pivot, pole and beam
    i.rect(4, 12, 8, 1, O); i.rect(5, 11, 6, 1, O)                           # base
    for x in (1, 5, 10, 14):                                                 # strings
        i.rect(x, 4, 1, 4, L)
    i.rect(0, 8, 6, 1, N); i.rect(1, 9, 4, 1, N)                             # left pan (good)
    i.rect(10, 8, 6, 1, R); i.rect(11, 9, 4, 1, R)                           # right pan (bad)


@unit("ict-applications")            # four uses of ICT: medicine, banking, shopping, education
def _(i):
    for x, y, c in ((0, 0, R), (8, 0, A), (0, 8, N), (8, 8, B)):
        i.rect(x + 1, y, 5, 7, c); i.rect(x, y + 1, 7, 5, c)                 # rounded tile
    i.rect(3, 1, 1, 5, W); i.rect(1, 3, 5, 1, W)                             # medical cross
    i.disc(11.5, 3.5, 2.6, W); i.disc(11.5, 3.5, 1.0, A)                     # coin
    i.rect(1, 11, 5, 4, W); i.dots([(2, 10), (4, 10), (3, 9)], W)            # shopping bag
    i.rect(9, 10, 2, 4, W); i.rect(12, 10, 2, 4, W)                          # open book
    i.dots([(9, 9), (10, 9), (12, 9), (13, 9)], W)


@unit("systems-life-cycle")          # a loop of two arrows around a hub
def _(i):
    import math
    i.ring(8, 8, 6.4, A, 1.8)
    for y in range(16):                                                      # open two gaps in the ring
        for x in range(16):
            ang = math.degrees(math.atan2(y + 0.5 - 8, x + 0.5 - 8)) % 360
            if 300 <= ang <= 345 or 120 <= ang <= 165:
                i.px.pop((x, y), None)
    i.dots([(13, 3), (14, 4), (14, 5), (12, 4), (13, 4)], W)                 # arrow head, top right
    i.dots([(2, 12), (1, 11), (1, 10), (3, 11), (2, 11)], W)                 # arrow head, bottom left
    i.disc(8, 8, 1.6, N)                                                     # hub


@unit("safety-and-security")         # shield with a tick
def _(i):
    i.rect(3, 1, 10, 1, B)
    i.rect(2, 2, 12, 7, B); i.rect(3, 9, 10, 2, B); i.rect(4, 11, 8, 1, B)
    i.rect(5, 12, 6, 1, B); i.rect(6, 13, 4, 1, B); i.rect(7, 14, 2, 1, B)
    i.rect(2, 2, 2, 6, S); i.rect(3, 1, 8, 1, S)                             # light edge
    i.line(5, 7, 7, 10, W); i.line(6, 7, 8, 10, W)                           # tick, short stroke
    i.line(7, 10, 11, 4, W); i.line(8, 10, 12, 4, W)                         # tick, long stroke


@unit("audience")                    # three people
def _(i):
    i.disc(3.5, 5.5, 1.7, a); i.rect(2, 3, 3, 1, O)                          # left: head and hair
    i.rect(2, 8, 3, 1, R); i.rect(1, 9, 5, 6, R)
    i.disc(12.5, 5.5, 1.7, P); i.rect(11, 3, 3, 1, K)                        # right
    i.rect(11, 8, 3, 1, N); i.rect(10, 9, 5, 6, N)
    i.disc(8, 5, 2.3, a); i.rect(6, 2, 4, 1, K); i.rect(5, 3, 1, 1, K)       # front
    i.rect(6, 8, 4, 1, B); i.rect(4, 9, 8, 6, B); i.rect(4, 9, 8, 1, S)


@unit("communication")               # email: envelope with an @ sign
def _(i):
    i.rect(1, 1, 11, 8, W); i.rect(1, 8, 11, 1, L); i.rect(1, 1, 11, 1, L)
    i.line(1, 1, 6, 5, G); i.line(11, 1, 6, 5, G)                            # flap
    i.rect(8, 8, 8, 8, TILE)                                                 # clear space round the @
    for dy, row in enumerate((".XXXXX.", "X.....X", "X.XXX.X", "X.X.X.X", "X.XXXX.", "X......", ".XXXXX.")):
        for dx, bit in enumerate(row):
            if bit == "X":
                i.dot(8 + dx, 8 + dy, A)                                     # the @


# ---------------------------------------------------------- IGCSE ICT, Practical

@unit("file-management")             # folder with a document
def _(i):
    i.rect(1, 3, 6, 2, O)                                                    # tab
    i.rect(3, 2, 10, 6, W); i.rect(4, 3, 6, 1, G); i.rect(4, 5, 8, 1, G)     # document
    i.rect(1, 6, 14, 8, A); i.rect(1, 6, 14, 1, a); i.rect(1, 13, 14, 1, O)  # folder front


@unit("images")                      # picture: sky, sun and hills
def _(i):
    i.rect(1, 2, 14, 12, W); i.rect(2, 3, 12, 10, S)
    i.disc(11, 5.5, 1.7, A)
    for k, (x0, x1) in enumerate([(5, 5), (4, 6), (3, 7), (2, 8), (2, 9)]):  # left hill
        i.rect(x0, 6 + k, x1 - x0 + 1, 1, n)
    for k, (x0, x1) in enumerate([(10, 10), (9, 11), (8, 12), (8, 13)]):     # right hill
        i.rect(x0, 8 + k, x1 - x0 + 1, 1, N)
    i.rect(2, 11, 12, 2, N)                                                  # grass


@unit("layout")                      # page with header, sidebar and content
def _(i):
    i.rect(2, 1, 12, 14, W)
    i.rect(3, 2, 10, 3, B)                                                   # header
    i.rect(3, 6, 3, 8, S)                                                    # sidebar
    i.rect(7, 6, 6, 4, a); i.rect(7, 11, 6, 1, G); i.rect(7, 13, 4, 1, G)    # content


@unit("styles")                      # a big A and colour swatches
def _(i):
    for dy, row in enumerate(("..XXX..", ".XX.XX.", ".X...X.", "XX...XX", "XXXXXXX", "XX...XX", "XX...XX", "XX...XX")):
        for dx, bit in enumerate(row):
            if bit == "X":
                i.dot(1 + dx, 2 + dy, W)                                     # the big A
    i.rect(9, 2, 5, 3, R); i.rect(9, 6, 5, 3, A); i.rect(9, 10, 5, 3, B)     # swatches
    i.rect(1, 11, 7, 2, a)                                                   # highlighted text


@unit("proofing")                    # text with a red wavy line and a tick badge
def _(i):
    i.rect(2, 1, 10, 14, W)
    i.rect(4, 3, 6, 1, G); i.rect(4, 5, 6, 1, G); i.rect(4, 7, 4, 1, G)
    i.dots([(4, 10), (5, 11), (6, 10), (7, 11), (8, 10)], R)                 # wavy underline
    i.disc(11.5, 11.5, 3.5, N)
    i.dots([(13, 9), (12, 10), (13, 10), (9, 11), (11, 11), (12, 11), (10, 12), (11, 12)], W)   # tick


@unit("graphs-and-charts")           # bar chart
def _(i):
    i.rect(1, 1, 14, 14, W)
    i.rect(3, 3, 1, 10, G); i.rect(3, 12, 11, 1, G)                          # axes
    i.rect(5, 8, 2, 4, R); i.rect(8, 4, 2, 8, B); i.rect(11, 6, 2, 6, N)     # bars


@unit("document-production")         # Word document: blue W badge on a page
def _(i):
    i.rect(6, 1, 9, 14, W); i.rect(6, 14, 9, 1, L)                           # page
    for y in (3, 5, 7, 9, 11, 13):
        i.rect(11, y, 3, 1, G)
    i.rect(1, 4, 9, 8, B); i.rect(1, 4, 9, 1, S)                             # blue badge
    for dy, row in enumerate(("X.....X", "X.....X", "X..X..X", "X.X.X.X", ".X...X.")):
        for dx, bit in enumerate(row):
            if bit == "X":
                i.dot(2 + dx, 6 + dy, W)                                     # the W


@unit("data-manipulation")           # database stack: three layers, each with a line and an orange dot
def _(i):
    i.rect(3, 0, 10, 1, L); i.rect(1, 1, 14, 2, S); i.rect(4, 1, 4, 1, W)    # top face and its shine
    for y in (3, 7, 11):                                                     # three layers
        i.rect(1, y, 14, 3, L); i.rect(14, y, 1, 3, G)                       # body, darker right edge
        i.rect(3, y + 1, 6, 1, D)                                            # data line
        i.rect(10, y, 2, 2, A)                                               # orange dot
        if y < 11:
            i.rect(1, y + 3, 14, 1, G)                                       # divider
    i.rect(2, 14, 12, 1, G); i.rect(4, 15, 8, 1, D)                          # rounded bottom


@unit("presentations")               # slide on a stand with a chart
def _(i):
    i.rect(1, 1, 14, 10, L); i.rect(2, 2, 12, 8, W)
    i.rect(4, 6, 2, 3, R); i.rect(7, 4, 2, 5, B); i.rect(10, 5, 2, 4, N)     # bars
    i.rect(7, 11, 2, 2, G)
    i.dots([(6, 13), (5, 14), (4, 15), (9, 13), (10, 14), (11, 15)], G)      # legs


@unit("data-analysis")               # spreadsheet
def _(i):
    i.rect(1, 2, 14, 12, W)
    i.rect(1, 2, 14, 2, N); i.rect(1, 4, 3, 10, L)                           # column and row headers
    for y in (6, 8, 10, 12):
        i.rect(1, y, 14, 1, L)
    for x in (7, 11):
        i.rect(x, 4, 1, 10, L)
    i.rect(8, 7, 3, 1, a); i.rect(8, 9, 3, 1, a)                             # selected cells
    i.rect(12, 5, 2, 1, B); i.rect(12, 9, 2, 1, B)                           # numbers


@unit("website-authoring")           # HTML5 shield
def _(i):
    OR, DK = "#f97316", "#c2410c"
    rows = [(3, 12), (3, 12), (3, 12), (3, 12), (3, 12), (3, 12), (3, 12), (3, 12), (3, 12), (4, 11), (4, 11), (5, 10), (6, 9), (7, 8)]
    for k, (x0, x1) in enumerate(rows):
        for x in range(x0, x1 + 1):
            i.dot(x, 1 + k, OR if x <= 7 else DK)
    for dy, row in enumerate(("XXX", "X..", "XXX", "..X", "XXX")):
        for dx, bit in enumerate(row):
            if bit == "X":
                i.dot(6 + dx, 4 + dy, W)                                     # the 5
    i.rect(5, 10, 6, 1, W)


# ----------------------------------------------------------------------- KS3

@unit("esafety-presentation")        # padlock
def _(i):
    i.rect(5, 1, 6, 1, G); i.rect(4, 2, 2, 4, G); i.rect(10, 2, 2, 4, G)     # shackle
    i.rect(3, 6, 10, 8, A); i.rect(3, 6, 10, 1, a); i.rect(3, 13, 10, 1, O)  # body
    i.rect(7, 8, 2, 2, K); i.rect(7, 10, 2, 2, K)                            # keyhole


@unit("spreadsheet-modelling")       # calculator
def _(i):
    i.rect(3, 1, 10, 14, D); i.rect(4, 2, 8, 3, M)                           # body and display
    i.rect(5, 3, 3, 1, n)
    for y in (7, 9, 11):
        for x in (4, 6, 8):
            i.rect(x, y, 1, 1, L)
        i.rect(10, y, 2, 1, A)
    i.rect(4, 13, 6, 1, L); i.rect(11, 13, 1, 1, N)


@unit("desktop-publishing")          # magazine page: headline, picture, columns
def _(i):
    i.rect(2, 1, 12, 14, W)
    i.rect(3, 2, 10, 2, R)                                                   # headline
    i.rect(3, 5, 5, 4, S); i.rect(3, 8, 5, 1, N); i.dot(6, 6, A)             # picture
    i.rect(9, 5, 4, 1, G); i.rect(9, 7, 4, 1, G); i.rect(9, 9, 4, 1, G)      # column 1
    i.rect(3, 11, 4, 1, G); i.rect(3, 13, 4, 1, G)                           # column 2
    i.rect(8, 11, 5, 1, G); i.rect(8, 13, 5, 1, G)


@unit("movie-making")                # clapperboard
def _(i):
    i.rect(1, 6, 14, 8, K)
    i.rect(1, 2, 14, 3, W); i.rect(3, 2, 2, 3, K); i.rect(7, 2, 2, 3, K); i.rect(11, 2, 2, 3, K)
    i.rect(1, 5, 14, 1, G)
    i.rect(3, 8, 4, 1, W); i.rect(9, 8, 4, 1, W); i.rect(3, 10, 10, 1, G); i.rect(3, 12, 6, 1, A)


@unit("web-design")                  # page wireframe with colour blocks
def _(i):
    i.rect(0, 2, 16, 12, L); i.rect(0, 2, 16, 3, S)
    i.dot(1, 3, R); i.dot(3, 3, A); i.dot(5, 3, N)
    i.rect(1, 5, 14, 8, W)
    i.rect(2, 6, 12, 3, A)                                                   # banner
    i.rect(2, 10, 4, 2, B); i.rect(7, 10, 3, 2, M); i.rect(11, 10, 3, 2, P)  # blocks


@unit("history-of-computers")        # early computer with floppy drive
def _(i):
    i.rect(1, 1, 14, 10, L); i.rect(3, 2, 10, 7, K)
    i.rect(4, 3, 4, 1, N); i.rect(4, 5, 6, 1, N); i.rect(4, 7, 2, 1, N)
    i.rect(1, 11, 14, 4, G); i.rect(3, 12, 8, 1, K); i.rect(3, 13, 3, 1, D)  # floppy drive
    i.dot(12, 12, N); i.dot(13, 12, A)


@unit("computer-components")         # memory module
def _(i):
    i.rect(0, 3, 16, 8, n); i.rect(0, 3, 16, 1, N)
    for x in (2, 6, 10):
        i.rect(x, 5, 3, 4, K); i.dot(x, 5, G)                                # chips
    i.dots([(14, 5), (14, 7), (14, 9)], A)
    for x in range(0, 16):
        if x not in (7, 8):
            i.rect(x, 11, 1, 2, A if x % 2 == 0 else O)                      # gold contacts


@unit("ev3-robotics")                # friendly robot
def _(i):
    i.rect(8, 1, 1, 2, G); i.rect(7, 0, 3, 1, R)                             # antenna
    i.rect(3, 3, 10, 7, L); i.rect(3, 9, 10, 1, G)                           # head
    i.rect(5, 5, 2, 2, B); i.rect(9, 5, 2, 2, B)                             # eyes
    i.rect(6, 8, 4, 1, D)
    i.rect(4, 10, 8, 5, G); i.rect(6, 11, 4, 2, A)                           # body and panel
    i.rect(2, 10, 2, 4, D); i.rect(12, 10, 2, 4, D)                          # arms


@unit("blogging")                    # blog post with a pencil
def _(i):
    i.rect(1, 2, 10, 11, W); i.rect(1, 2, 10, 3, R)                          # post and title bar
    i.rect(2, 6, 7, 1, G); i.rect(2, 8, 5, 1, G); i.rect(2, 10, 6, 1, G)
    i.rect(8, 8, 7, 5, B); i.rect(8, 8, 7, 1, S); i.dots([(9, 13), (9, 14)], B)   # comment bubble
    i.dots([(10, 10), (12, 10), (14, 10)], W)


@unit("whodunit-database")           # database searched with a magnifying glass
def _(i):
    i.rect(3, 1, 6, 1, S); i.rect(1, 2, 10, 2, S)                            # cylinder top
    i.rect(1, 4, 10, 8, B); i.rect(1, 7, 10, 1, S); i.rect(2, 12, 8, 1, B)
    i.rect(3, 13, 6, 1, D)
    i.disc(10.5, 10.5, 3.6, A); i.disc(10.5, 10.5, 2.4, W)                   # lens
    i.rect(13, 13, 2, 2, O); i.dot(15, 15, O)                                # handle


@unit("vlogging")                    # video camera, recording
def _(i):
    i.rect(1, 4, 11, 9, G); i.rect(1, 4, 11, 1, L)
    i.rect(12, 5, 3, 7, K); i.rect(13, 6, 1, 5, S)                           # lens
    i.rect(2, 6, 2, 2, R)                                                    # record light
    i.rect(5, 6, 5, 5, K); i.rect(6, 7, 2, 1, S); i.rect(6, 9, 3, 1, A)      # flip-out screen
    i.rect(2, 2, 4, 2, D)                                                    # microphone


@unit("advanced-powerpoint")         # slide with animation sparkle
def _(i):
    i.rect(1, 2, 14, 10, W)
    i.rect(3, 4, 6, 2, O); i.rect(3, 7, 5, 1, G); i.rect(3, 9, 4, 1, G)
    i.rect(12, 4, 1, 5, A); i.rect(10, 6, 5, 1, A); i.dots([(11, 5), (13, 5), (11, 7), (13, 7)], a)  # sparkle
    i.rect(7, 12, 2, 2, G); i.rect(5, 14, 6, 1, G)                           # stand


# ----------------------------------------------------------- IGCSE Computer Science

DIGITS = {
    "1": ["010", "110", "010", "010", "111"],
    "0": ["111", "101", "101", "101", "111"],
}


@unit("data-representation")         # rows of binary
def _(i):
    for row, (text, c) in enumerate((("101", W), ("011", N))):
        for k, ch in enumerate(text):
            for dy, line in enumerate(DIGITS[ch]):
                for dx, bit in enumerate(line):
                    if bit == "1":
                        i.dot(1 + k * 5 + dx, 2 + row * 7 + dy, c)


@unit("data-transmission")           # data travelling both ways between two devices
def _(i):
    i.rect(0, 4, 4, 8, L); i.rect(1, 5, 2, 4, K); i.dot(2, 10, N)
    i.rect(12, 4, 4, 8, L); i.rect(13, 5, 2, 4, K); i.dot(13, 10, N)
    i.rect(5, 5, 6, 1, A); i.dots([(9, 4), (9, 6), (8, 3), (8, 7)], A)       # to the right
    i.rect(5, 10, 6, 1, S); i.dots([(6, 9), (6, 11), (7, 8), (7, 12)], S)    # to the left


@unit("hardware")                    # processor chip
def _(i):
    for p in (4, 6, 9, 11):
        i.rect(p, 1, 1, 2, L); i.rect(p, 13, 1, 2, L)
        i.rect(1, p, 2, 1, L); i.rect(13, p, 2, 1, L)
    i.rect(3, 3, 10, 10, D); i.rect(5, 5, 6, 6, K); i.rect(7, 7, 2, 2, A)
    i.dot(4, 4, W)


@unit("software")                    # disc
def _(i):
    import math
    i.disc(8, 8, 6.8, L)
    for y in range(16):                                                      # reflections on the disc
        for x in range(16):
            dx, dy = x + 0.5 - 8, y + 0.5 - 8
            if 3.2 < (dx * dx + dy * dy) ** 0.5 <= 6.8:
                ang = math.degrees(math.atan2(dy, dx)) % 360
                if 200 <= ang < 260:
                    i.dot(x, y, W)
                elif 20 <= ang < 80:
                    i.dot(x, y, S)
                elif 110 <= ang < 160:
                    i.dot(x, y, M)
    i.disc(8, 8, 3.0, G); i.disc(8, 8, 1.4, TILE)                            # hub and centre hole


@unit("the-internet-and-its-uses")   # globe
def _(i):
    i.disc(8, 8, 6.8, B)
    i.rect(4, 3, 4, 2, N); i.rect(3, 5, 4, 3, N); i.rect(5, 8, 2, 2, N)
    i.rect(9, 5, 3, 3, N); i.rect(10, 8, 3, 2, N); i.rect(9, 11, 2, 2, N)
    i.dots([(4, 2), (5, 2)], W)


@unit("automated-and-emerging-technologies")   # robot arm with a spark
def _(i):
    i.rect(1, 13, 8, 2, D)                                                   # base
    i.rect(3, 5, 2, 8, A)                                                    # upright
    i.rect(4, 3, 9, 2, A); i.rect(4, 3, 9, 1, a)                             # arm
    i.disc(4, 4, 1.8, O); i.disc(12, 4, 1.6, O)                              # joints
    i.rect(11, 6, 3, 1, G); i.rect(11, 7, 1, 3, G); i.rect(13, 7, 1, 3, G)   # gripper
    i.dots([(12, 13), (11, 14), (13, 14), (12, 15)], W); i.dot(12, 14, A)    # spark


@unit("algorithm-design-and-problem-solving")  # flowchart
def _(i):
    i.rect(5, 1, 6, 2, N); i.dots([(4, 1), (4, 2), (11, 1), (11, 2)], N)     # start
    i.rect(7, 3, 2, 2, W)
    i.rect(7, 5, 2, 1, A); i.rect(6, 6, 4, 1, A); i.rect(5, 7, 6, 1, A)      # decision diamond
    i.rect(6, 8, 4, 1, A); i.rect(7, 9, 2, 1, A)
    i.rect(2, 7, 3, 1, W); i.rect(2, 8, 1, 3, W)
    i.rect(11, 7, 3, 1, W); i.rect(13, 8, 1, 3, W)
    i.rect(0, 11, 5, 3, B); i.rect(11, 11, 5, 3, R)


@unit("programming")                 # </> code brackets
def _(i):
    left = [(4, 3), (3, 4), (2, 5), (1, 6), (1, 7), (2, 8), (3, 9), (4, 10)]
    i.dots(left, M); i.dots([(x + 1, y) for x, y in left], M)                # <
    right = [(15 - x, y) for x, y in left]
    i.dots(right, M); i.dots([(x - 1, y) for x, y in right], M)              # >
    i.dots([(9, 3), (9, 4), (8, 5), (8, 6), (7, 7), (7, 8), (6, 9), (6, 10)], A)   # /
    i.rect(2, 13, 4, 1, N)                                                   # cursor line


@unit("databases")                   # stack of tables
def _(i):
    for y0 in (1, 5, 9):
        i.rect(4, y0, 8, 1, S); i.rect(2, y0 + 1, 12, 1, S)
        i.rect(2, y0 + 2, 12, 1, B); i.rect(3, y0 + 3, 10, 1, D)
        i.dot(12, y0 + 2, N)


@unit("boolean-logic")               # AND gate
def _(i):
    i.rect(4, 3, 6, 10, W)
    i.rect(10, 4, 1, 8, W); i.rect(11, 5, 1, 6, W); i.rect(12, 6, 1, 4, W)
    i.rect(0, 5, 4, 1, A); i.rect(0, 10, 4, 1, A)                            # inputs
    i.rect(13, 7, 3, 2, N)                                                   # output


# ----------------------------------------------------------- fallback

@unit("past-paper-practice")         # exam paper with ticks and a pencil
def _(i):
    i.rect(2, 1, 9, 14, W)                                                   # paper
    i.rect(3, 2, 5, 1, D)                                                    # heading
    for y in (5, 8, 11):
        i.dot(3, y, N); i.rect(5, y, 5, 1, G)                                # question lines
    for k in range(6):
        i.rect(13 - k, 5 + k, 2, 1, A)                                       # pencil
    i.dot(14, 4, R); i.dot(7, 11, K)


@unit("mind-maps")                   # a centre box joined to four coloured branches
def _(i):
    i.line(3, 3, 12, 12, W); i.line(12, 3, 3, 12, W)                         # branches
    i.rect(5, 6, 6, 4, W); i.rect(6, 7, 4, 2, K)                             # centre box
    i.rect(1, 2, 4, 3, A); i.rect(11, 2, 4, 3, N)                            # branch ends
    i.rect(1, 11, 4, 3, S); i.rect(11, 11, 4, 3, R)


@unit("document")                    # generic icon, used when a unit has no icon file
def _(i):
    i.rect(3, 1, 8, 1, W); i.rect(3, 2, 9, 1, W); i.rect(3, 3, 10, 12, W)
    i.dots([(10, 2), (10, 3), (11, 3)], G)                                   # folded corner
    i.rect(5, 6, 6, 1, G); i.rect(5, 8, 6, 1, G); i.rect(5, 10, 6, 1, G); i.rect(5, 12, 4, 1, G)


def main():
    out = ROOT / "images" / "units"
    out.mkdir(parents=True, exist_ok=True)
    for slug, icon in UNIT.items():
        (out / f"{slug}.svg").write_text(icon.svg(), encoding="utf-8")
    print(f"Wrote {len(UNIT)} unit icons to images/units/ (43 units plus document.svg).")


if __name__ == "__main__":
    main()
