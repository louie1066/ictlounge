#!/usr/bin/env python3
"""Draws the icons for the PDF tool cards: images/pdf-tools/<tool id>.svg (one for each PDF tool).

Same style as the unit icons (scripts/make_unit_icons.py): a 16 x 16 pixel grid on the teal tile, flat shaded colours, no outlines,
shape-rendering="crispEdges". It reuses the Icon class and the palette from make_icons.py. The icons are decorative (alt="").

Run from the project folder:  python3 scripts/make_pdf_tool_icons.py
To change an icon, edit its block below and run the script again. The file name is the tool id in content/tools/tools.json.
"""
from pathlib import Path

from make_icons import Icon, W, L, G, D, K, S, B, A, a, O, R, r, N, n, M, P

ROOT = Path(__file__).resolve().parent.parent
TOOLS = {}


def tool(tool_id):
    def wrap(fn):
        i = Icon()
        fn(i)
        TOOLS[tool_id] = i
        return fn
    return wrap


def page(i, x, y, w, h, lines=0, fold=True, c=W):
    """A white page with a folded top-right corner and (optionally) grey text lines."""
    i.rect(x, y, w, h, c)
    if fold:
        i.rect(x + w - 2, y, 2, 2, G); i.dot(x + w - 2, y + 1, D)
    for k in range(lines):
        ly = y + 3 + 2 * k
        if ly < y + h - 1:
            i.rect(x + 1, ly, w - 3 if k % 2 == 0 else w - 5, 1, G)


LEGEND = {"W": W, "L": L, "G": G, "D": D, "K": K, "S": S, "B": B, "A": A, "a": a, "O": O, "R": R, "r": r, "N": N, "n": n, "M": M, "P": P}


def art(i, rows, y0=0):
    """Draws rows of 16 letters (the palette names of make_icons.py); a dot leaves the pixel as it is."""
    for dy, row in enumerate(rows):
        assert len(row) == 16, row
        for x, ch in enumerate(row):
            if ch != ".":
                i.dot(x, y0 + dy, LEGEND[ch])


@tool("merge-pdf")                    # two pages join into one
def _(i):
    art(i, [
        "................",
        ".WWWWWW..WWWWWW.",
        ".WGGGGW..WGGGGW.",
        ".WWWWWW..WWWWWW.",
        ".WGGGWW..WWGGGW.",
        ".WWWWWW..WWWWWW.",
        "...AA......AA...",
        "...AA......AA...",
        "..AAAA....AAAA..",
        "...AA......AA...",
        "..WWWWWWWWWWWW..",
        "..WBBBBBBGGGGW..",
        "..WWWWWWWWWWWW..",
        "..WGGGGGGGGGGW..",
        "..WWWWWWWWWWWW..",
        "..WWWWWWWWWWWW..",
    ])


@tool("split-pdf")                    # one page cut into two
def _(i):
    for y in range(1, 15):
        i.rect(1, y, 6, 1, W); i.rect(9, y, 6, 1, W)                                  # the two halves
    for y in (3, 6, 9, 12):
        i.rect(2, y, 4, 1, G); i.rect(10, y, 4, 1, G)                                 # text lines
    for y in (1, 4, 7, 10, 13):
        i.rect(7, y, 2, 2, R)                                                         # dashed cut line
    i.rect(13, 1, 2, 2, G); i.dot(13, 2, D)                                           # folded corner on the right half


@tool("organise-pdf")                 # four page thumbnails, one being moved
def _(i):
    art(i, [
        "................",
        ".WWWWWW..aaaaaa.",
        ".WGGGGW..aOOOOa.",
        ".WWWWWW..aaaaaa.",
        ".WGGGWW.AAaOOOa.",
        ".WWWWWW..aaaaaa.",
        ".WWWWWW..aaaaaa.",
        "................",
        "................",
        ".WWWWWW..WWWWWW.",
        ".WGGGGW..WGGGGW.",
        ".WWWWWW..WWWWWW.",
        ".WGGGWW..WGGGWW.",
        ".WWWWWW..WWWWWW.",
        ".WWWWWW..WWWWWW.",
    ])
    i.rect(7, 3, 2, 3, A); i.dot(6, 4, A)


@tool("edit-pdf")                     # page with a pencil
def _(i):
    page(i, 2, 1, 10, 14, 4)
    i.line(14, 6, 7, 13, A); i.line(13, 6, 7, 12, A); i.line(14, 7, 8, 13, A)        # pencil body
    i.line(15, 5, 14, 6, r); i.dot(15, 6, r)
    i.dots([(6, 13), (6, 14), (7, 14)], K)                                            # pencil point


@tool("page-numbers")                 # page with a number at the foot
def _(i):
    page(i, 3, 1, 10, 15, 3)
    art(i, [
        ".......B........",
        "......BB........",
        ".......B........",
        ".......B........",
        "......BBB.......",
    ], 10)


@tool("header-footer")                # page with a band at the top and at the foot
def _(i):
    page(i, 3, 1, 10, 14, 0)
    i.rect(4, 2, 5, 1, B); i.rect(11, 2, 1, 1, B)
    i.rect(4, 4, 8, 1, L); i.rect(4, 6, 8, 1, G); i.rect(4, 8, 6, 1, G); i.rect(4, 10, 8, 1, G)
    i.rect(4, 12, 3, 1, B); i.rect(7, 12, 2, 1, B); i.rect(10, 12, 2, 1, B)


@tool("add-watermark")                # page with a diagonal stamp
def _(i):
    page(i, 2, 1, 12, 14, 5)
    i.line(4, 12, 12, 4, R); i.line(4, 13, 12, 5, R); i.line(5, 12, 13, 4, r)


@tool("crop-pdf")                     # page with crop corners
def _(i):
    page(i, 4, 3, 8, 10, 3, fold=False)
    i.rect(4, 1, 1, 12, A); i.rect(4, 12, 11, 1, A)                                   # crop mark
    i.rect(11, 3, 1, 12, A); i.rect(1, 3, 11, 1, A)                                   # crop mark


@tool("pdf-properties")               # page with an information badge
def _(i):
    page(i, 2, 1, 10, 14, 4)
    i.disc(11.5, 11.5, 3.5, B); i.rect(11, 9, 1, 1, W); i.rect(11, 11, 1, 3, W)     # round "i" badge


@tool("compress-pdf")                 # page squeezed from both sides
def _(i):
    page(i, 5, 1, 6, 14, 5)
    art(i, [
        "................",
        "................",
        "................",
        "................",
        "................",
        "..A.............",
        "..AA........AA..",
        "AAAAA......AAAAA",
        "AAAAA......AAAAA",
        "..AA........AA..",
        "..A..........A..",
    ], 3)


@tool("images-to-pdf")                # picture becomes a page
def _(i):
    i.rect(0, 3, 7, 10, S); i.rect(0, 10, 7, 3, N); i.rect(1, 9, 3, 1, N); i.rect(2, 8, 1, 1, n)
    i.rect(4, 5, 2, 2, A)                                                              # sun
    art(i, [
        "................",
        "................",
        "................",
        "................",
        "................",
        ".......A........",
        ".......AA.......",
        ".......AAA......",
        ".......AA.......",
        ".......A........",
    ], 3)
    page(i, 10, 2, 5, 12, 4)
    i.rect(11, 3, 2, 1, R)


@tool("pdf-to-images")                # page becomes a picture
def _(i):
    page(i, 1, 2, 5, 12, 4)
    i.rect(2, 3, 2, 1, R)
    art(i, [
        "................",
        "................",
        "................",
        "................",
        "................",
        ".......A........",
        ".......AA.......",
        ".......AAA......",
        ".......AA.......",
        ".......A........",
    ], 3)
    i.rect(9, 3, 7, 10, S); i.rect(9, 10, 7, 3, N); i.rect(10, 9, 3, 1, N); i.rect(11, 8, 1, 1, n)
    i.rect(13, 5, 2, 2, A)


@tool("protect-pdf")                  # page with a closed padlock
def _(i):
    page(i, 2, 1, 12, 15, 2)
    art(i, [
        "......GGGG......",
        ".....GG..GG.....",
        ".....GG..GG.....",
        ".....GG..GG.....",
        "....AAAAAAAA....",
        "....AAAKKAAA....",
        "....AAAKKAAA....",
        "....AAAAKAAA....",
        "....AAAAAAAA....",
        "....OOOOOOOO....",
    ], 6)


@tool("unlock-pdf")                   # page with an open padlock
def _(i):
    page(i, 2, 1, 12, 15, 0)
    art(i, [
        ".....GGGGG......",
        "....GG...GG.....",
        "....GG...GG.....",
        "....GG..........",
        "....GG..........",
        "....NNNNNNNN....",
        "....NNNKKNNN....",
        "....NNNKKNNN....",
        "....NNNNKNNN....",
        "....NNNNNNNN....",
        "....nnnnnnnn....",
    ], 4)


@tool("number-base-converter")        # a blue binary box, an arrow, and a green hex box
def _(i):
    art(i, [
        "................",
        "...BBBBBBBBBB...",
        "...BWBWWBWBWB...",
        "...BWBWWBWBWB...",
        "...BBBBBBBBBB...",
        ".......AA.......",
        ".......AA.......",
        "......AAAA......",
        ".......AA.......",
        "................",
        "...NNNNNNNNNN...",
        "...NWWNNWWNNN...",
        "...NWWNNWWNNN...",
        "...NNNNNNNNNN...",
        "................",
        "................",
    ])


@tool("twos-complement-converter")    # a minus box and a plus box
def _(i):
    art(i, [
        "................",
        "................",
        ".WWWWWW..WWWWWW.",
        ".WWWWWW..WWBWWW.",
        ".WWWWWW..WWBWWW.",
        ".WBBBBW..WBBBBW.",
        ".WWWWWW..WWBWWW.",
        ".WWWWWW..WWBWWW.",
        ".WWWWWW..WWWWWW.",
        "................",
        ".RRRRRR..NNNNNN.",
        "................",
        "................",
        "................",
        "................",
        "................",
    ])


@tool("text-to-binary-converter")     # the letter A turning into bits
def _(i):
    art(i, [
        "................",
        ".WWWWWW.........",
        ".WWBBWW.........",
        ".WBWWBW.........",
        ".WBBBBW.........",
        ".WBWWBW.........",
        ".WWWWWW.........",
        "......AAAA......",
        ".......AAA......",
        "........A.......",
        ".WWWWWWWWWWWWWW.",
        ".WKWWKWKWWKWWKW.",
        ".WWKWKWWKWKWWKW.",
        ".WWWWWWWWWWWWWW.",
        "................",
        "................",
    ])


@tool("html-css-js-editor")           # a code window with a "</>" on a dark screen
def _(i):
    art(i, [
        "................",
        ".LLLLLLLLLLLLLL.",
        ".LRLALNLLLLLLLL.",
        ".KKKKKKKKKKKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".KKKKSKKKANKKKK.",
        ".KKKSKKKAKKNKKK.",
        ".KKSKKKKAKKKNKK.",
        ".KKKSKKAKKKNKKK.",
        ".KKKKSKAKKNKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".LLLLLLLLLLLLLL.",
        "................",
        "................",
        "................",
    ])


@tool("markdown-editor")              # a code window with "M" and a down arrow, the usual Markdown sign
def _(i):
    art(i, [
        "................",
        ".LLLLLLLLLLLLLL.",
        ".LRLALNLLLLLLLL.",
        ".KKKKKKKKKKKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".KSKKKSKKKAKKKK.",
        ".KSSKSSKKKAKKKK.",
        ".KSKSKSKKKAKKKK.",
        ".KSKKKSKAKAKAKK.",
        ".KSKKKSKKAAAKKK.",
        ".KSKKKSKKKAKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".LLLLLLLLLLLLLL.",
        "................",
        "................",
        "................",
    ])


@tool("colour-converter")             # four colour swatches in a 2 x 2 grid
def _(i):
    art(i, [
        "................",
        "................",
        ".RRRRRR..AAAAAA.",
        ".RRRRRR..AAAAAA.",
        ".RRRRRR..AAAAAA.",
        ".RRRRRR..AAAAAA.",
        ".RRRRRR..AAAAAA.",
        ".RRRRRR..AAAAAA.",
        "................",
        "................",
        ".BBBBBB..NNNNNN.",
        ".BBBBBB..NNNNNN.",
        ".BBBBBB..NNNNNN.",
        ".BBBBBB..NNNNNN.",
        ".BBBBBB..NNNNNN.",
        ".BBBBBB..NNNNNN.",
    ])


@tool("accessible-colour-finder")     # a light tile and a dark tile, each with a letter A that is easy to read
def _(i):
    art(i, [
        "................",
        ".WWWWWWW.KKKKKKK",
        ".WWWKWWW.KKKWKKK",
        ".WWKWKWW.KKWKWKK",
        ".WWKWKWW.KKWKWKK",
        ".WKKKKKW.KWWWWWK",
        ".WKWWWKW.KWKKKWK",
        ".WKWWWKW.KWKKKWK",
        ".WWWWWWW.KKKKKKK",
        "................",
        ".NNNNNNNNNNNNNN.",
        "................",
        ".WW.SS.BB.AA.RR.",
        ".WW.SS.BB.AA.RR.",
        "................",
        "................",
    ])


@tool("name-picker")                  # a list of names with one line lit up in blue
def _(i):
    art(i, [
        "................",
        "................",
        "................",
        ".WWWWWWWWWWWWWW.",
        ".WGGGGGGGGWWWWW.",
        ".WWWWWWWWWWWWWW.",
        ".WAWBBBBBBBBBBW.",
        ".WWWWWWWWWWWWWW.",
        ".WGGGGGGGGWWWWW.",
        ".WWWWWWWWWWWWWW.",
        "................",
        "................",
        "................",
        "................",
        "................",
        "................",
    ])


@tool("group-maker")                  # four group cards, each with a coloured title bar and name lines
def _(i):
    art(i, [
        "................",
        ".SSSSSS..AAAAAA.",
        ".WGGGGW..WGGGGW.",
        ".WWWWWW..WWWWWW.",
        ".WGGGWW..WGGGWW.",
        ".WWWWWW..WWWWWW.",
        ".WGGGGW..WGGGGW.",
        "................",
        "................",
        ".NNNNNN..PPPPPP.",
        ".WGGGGW..WGGGGW.",
        ".WWWWWW..WWWWWW.",
        ".WGGGWW..WGGGWW.",
        ".WWWWWW..WWWWWW.",
        ".WGGGGW..WGGGGW.",
        "................",
    ])


@tool("blast-off-quiz")               # a rocket with a flame, flying between stars
def _(i):
    art(i, [
        "................",
        ".A.....WW.......",
        "......WWWW....A.",
        "......WGGW......",
        ".....WWWWWW.....",
        "..A..WNNNNW.....",
        ".....WNSSNW...A.",
        ".....WNNNNW.....",
        ".....WWWWWW.....",
        "....RWWWWWWR....",
        "...RRWWWWWWRR...",
        "...RRWGGGGWRR...",
        "...R..OOOO..R...",
        ".A....OAAO......",
        ".......AA....A..",
        "................",
    ])


@tool("python-editor")                # a code window with a ">>>" prompt, text lines and a green Run arrow
def _(i):
    art(i, [
        "................",
        ".LLLLLLLLLLLLLL.",
        ".LRLALNLLLLLLLL.",
        ".KKKKKKKKKKKKKK.",
        ".KSKKSKKSKKKKKK.",
        ".KKSKKSKKSKKKKK.",
        ".KSKKSKKSKAAAKK.",
        ".KKKKKKKKKKKKKK.",
        ".KAAAAAKKKKKKKK.",
        ".KKKKKKKKKNKKKK.",
        ".KMMMMKKKKNNKKK.",
        ".KKKKKKKKKNNNKK.",
        ".KAAAKKKKKNNKKK.",
        ".KKKKKKKKKNKKKK.",
        ".LLLLLLLLLLLLLL.",
        "................",
    ])


@tool("cpp-editor")                   # a code window with a big "C++" and a text line
def _(i):
    art(i, [
        "................",
        ".LLLLLLLLLLLLLL.",
        ".LRLALNLLLLLLLL.",
        ".KKKKKKKKKKKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".KKSSSKKKKKKKKK.",
        ".KSKKKKKAKKKAKK.",
        ".KSKKKKAAAKAAAK.",
        ".KSKKKKKAKKKAKK.",
        ".KKSSSKKKKKKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".KMMMMKAAAAKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".KKKKKKKKKKKKKK.",
        ".LLLLLLLLLLLLLL.",
        "................",
    ])


@tool("file-size-calculator")         # three green bars that grow, on a white baseline (sizes going up)
def _(i):
    rows = [["."] * 16 for _ in range(16)]
    for x, top in [(2, 9), (6, 6), (10, 3)]:
        for y in range(top, 13):
            for dx in range(3):
                rows[y][x + dx] = "G"
    for x in range(1, 15):
        rows[13][x] = "W"
    art(i, ["".join(r) for r in rows])


@tool("image-converter")              # a picture frame with a mountain and a sun
def _(i):
    rows = [["."] * 16 for _ in range(16)]
    for x in range(2, 14):
        rows[2][x] = rows[13][x] = "W"
    for y in range(2, 14):
        rows[y][2] = rows[y][13] = "W"
        for x in range(3, 13):
            if rows[y][x] == ".":
                rows[y][x] = "B"
    for y, (a, b) in {6: (7, 8), 7: (6, 9), 8: (5, 10), 9: (4, 11), 10: (3, 12), 11: (3, 12)}.items():
        for x in range(a, b + 1):
            rows[y][x] = "G"
    for y in (4, 5):
        for x in (10, 11):
            rows[y][x] = "A"
    art(i, ["".join(r) for r in rows])


@tool("video-converter")              # a strip of film with sprocket holes and a green play button in the middle frame
def _(i):
    art(i, [
        "................",
        "................",
        "..KKKKKKKKKKKK..",
        "..KWKWKWKWKWKK..",
        "..KKKKKKKKKKKK..",
        "..KBBBBBBBBBBK..",
        "..KBBBBNBBBBBK..",
        "..KBBBBNNBBBBK..",
        "..KBBBBNNNBBBK..",
        "..KBBBBNNBBBBK..",
        "..KBBBBNBBBBBK..",
        "..KBBBBBBBBBBK..",
        "..KKKKKKKKKKKK..",
        "..KWKWKWKWKWKK..",
        "..KKKKKKKKKKKK..",
        "................",
    ])


@tool("ebook-converter")              # an e-reader with lines of text and a green arrow going into it
def _(i):
    art(i, [
        "................",
        "......KKKKKKKKK.",
        "......KWWWWWWWK.",
        "......KWGGGGGWK.",
        "......KWWWWWWWK.",
        "...N..KWGGGGWWK.",
        "...NN.KWWWWWWWK.",
        ".NNNNNKWGGGGGWK.",
        ".NNNNNKWWWWWWWK.",
        "...NN.KWGGGWWWK.",
        "...N..KWWWWWWWK.",
        "......KWWWWWWWK.",
        "......KKKKKKKKK.",
        "......KKKKDKKKK.",
        "......KKKKKKKKK.",
        "................",
    ])


@tool("cv-maker")                     # a CV: a small photo, a name, and lines of text with a green tick
def _(i):
    art(i, [
        "................",
        "..WWWWWWWWWWWW..",
        "..WBBBBWWWWWWW..",
        "..WBAABWKKKKKW..",
        "..WBAABWWWWWWW..",
        "..WBKKBWGGGGWW..",
        "..WWWWWWWWWWWW..",
        "..WGGGGGGGGGGW..",
        "..WWWWWWWWWWWW..",
        "..WGGGGGGGGGWW..",
        "..WWWWWWWWWWNW..",
        "..WGGGGGWWWNNW..",
        "..WWWWWWNWNNWW..",
        "..WGGGGWNNNWWW..",
        "..WWWWWWWNWWWW..",
        "................",
    ])


@tool("3d-designer")                  # a cube with a lit top, a blue side, a dark side and a hole in the front
def _(i):
    art(i, [
        "................",
        ".......SS.......",
        ".....SSSSSS.....",
        "...SSSSSSSSSS...",
        ".SSSSSSSSSSSSSS.",
        ".AASSSSSSSSSSBB.",
        ".AAAASSSSSSBBBB.",
        ".AAAAAASSBBBBBB.",
        ".AAAAAAABBBBBBB.",
        ".AAKKAAABBBBBBB.",
        ".AAKKKAABBBBBBB.",
        ".AAAKKAABBBBBBB.",
        "...AAAAABBBBB...",
        ".....AAABBB.....",
        ".......AB.......",
        "................",
    ])


@tool("flowchart-creator")            # a small flowchart: a green start, a yellow decision, two white steps
def _(i):
    art(i, [
        "................",
        "....NNNNNNNN....",
        "...NNNNNNNNNN...",
        "....NNNNNNNN....",
        ".......KK.......",
        ".......AA.......",
        ".....AAAAAA.....",
        "...AAAAAAAAAAKK.",
        ".....AAAAAA...K.",
        ".......AA.....K.",
        ".......KK.....K.",
        ".......KK.....K.",
        ".WWWWWWWW..WWWWW",
        ".WGGGGGGW..WGGGW",
        ".WWWWWWWW..WWWWW",
        "................",
    ])


@tool("qr-code-generator")            # a small QR code: three finder squares and a scatter of data squares
def _(i):
    art(i, [
        "................",
        ".WWWWWWWWWWWWWW.",
        ".WKKKKKWWKKKKKW.",
        ".WKWWWKWKKWWWKW.",
        ".WKWKWKWWKWKWKW.",
        ".WKWWWKWKKWWWKW.",
        ".WKKKKKWWKKKKKW.",
        ".WWWWWWWKWWWWWW.",
        ".WKWKKWKKWKWKKW.",
        ".WKKKKKWWKWKKWW.",
        ".WKWWWKWKKKWWKW.",
        ".WKWKWKWWKWKKKW.",
        ".WKWWWKWKWKWWKW.",
        ".WKKKKKWKKWKWKW.",
        ".WWWWWWWWWWWWWW.",
        "................",
    ])


@tool("past-paper-finder")            # an exam paper with text lines and a yellow magnifying glass over one line
def _(i):
    art(i, [
        "................",
        "..WWWWWWWWGG....",
        "..WWWWWWWWWGG...",
        "..WGGGGGGWWWW...",
        "..WWWWWWWWWWW...",
        "..WGGGGWWWWWW...",
        "..WWWWWWWAAAW...",
        "..WGGGGGWA..A...",
        "..WWWWWWA.BB.A..",
        "..WGGGGWA.BB.A..",
        "..WWWWWWWA..A...",
        "..WWWWWWWWAAAA..",
        "..............A.",
        "...............A",
        "................",
        "................",
    ])


@tool("booklet-pdf")                  # an open booklet: two pages joined by a stapled spine
def _(i):
    art(i, [
        "................",
        "................",
        ".WWWWWWDDWWWWWW.",
        ".WGGGGWDDWGGGGW.",
        ".WWWWAAAAAAWWWW.",
        ".WGGGGWDDWGGGGW.",
        ".WWWWWWDDWWWWWW.",
        ".WGGGWWDDWGGGGW.",
        ".WWWWWWDDWWWWWW.",
        ".WGGGGWDDWGGWWW.",
        ".WWWWWWDDWWWWWW.",
        ".WWWWAAAAAAWWWW.",
        ".WGGGGWDDWGGGGW.",
        ".WWWWWWDDWWWWWW.",
        "................",
        "................",
    ])


@tool("random-data-generator")        # a table of data with an amber die on its corner
def _(i):
    art(i, [
        "................",
        ".SSSSSSSSSSSS...",
        ".SSSSSSSSSSSS...",
        ".WWWWLWWWLWWW...",
        ".WGGWLWGWLGGW...",
        ".WWWWLWWWLWWW...",
        ".LLLLLLLLLLLL...",
        ".WWWWLWAAAAAAAA.",
        ".WGGWLWAKAAAAKA.",
        ".WWWWLWAAAAAAAA.",
        ".LLLLLLAAAKKAAA.",
        ".WWWWLWAAAKKAAA.",
        ".WGGWLWAAAAAAAA.",
        ".WWWWLWAKAAAAKA.",
        ".......OOOOOOOO.",
        "................",
    ])


@tool("clackety")                     # three snapped blocks: a hat block with two blocks under it, each with its notch
def _(i):
    art(i, [
        "................",
        "..OOOOOO........",
        ".OOOOOOOOOOOO...",
        ".OOOOOOOOOOOO...",
        ".OOOOOOOOOOOO...",
        ".NNOOONNNNNNN...",
        ".NNNNNNNNNNNNNN.",
        ".NNNNNNNNNNNNNN.",
        ".NNNNNNNNNNNNNN.",
        ".AANNNAAAAAANNN.",
        ".AAAAAAAAAAA....",
        ".AAAAAAAAAAA....",
        ".AAAAAAAAAAA....",
        "...AAA..........",
        "................",
        "................",
    ])


def main():
    out = ROOT / "images" / "pdf-tools"
    out.mkdir(exist_ok=True)
    for name, icon in TOOLS.items():
        (out / f"{name}.svg").write_text(icon.svg(), encoding="utf-8")
    print(f"{len(TOOLS)} icons written to {out}")


if __name__ == "__main__":
    main()
