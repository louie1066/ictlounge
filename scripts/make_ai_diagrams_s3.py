"""Pictures of the AI course, Section 3: How Generative AI Works. Run through make_ai_diagrams.py."""
from ai_art_lib import *


def die(cx, cy, s, top, left, right):
    """A cube seen from above, with a picture on each of three faces."""
    a = SH(P("M0 -60L66 -28L0 6L-66 -28Z", v("#ffffff", "#eef2fa")) + P("M-66 -28L0 6V84L-66 48Z", h("#dfe7f4", "#c3cfe2")) + P("M66 -28L0 6V84L66 48Z", h("#cfd9ea", "#aab8d0"))) + L("M-66 -28L0 6L66 -28M0 6V84", "#ffffff", 3)
    a += f'<g transform="matrix(.8 .39 -.8 .39 0 -27)">{G(0, 0, .85, top, -45)}</g><g transform="matrix(.84 .43 0 1 -33 28)">{G(0, 0, .72, left)}</g><g transform="matrix(.84 -.43 0 1 33 28)">{G(0, 0, .72, right)}</g>'
    return floor(cx, cy + 74 * s, 76 * s) + G(cx, cy, s, a)


def dice():
    s = Sheet("After the word the: cat 50%, dog 33% and mouse 17%, shown as bars and as a word dice")
    s.add(pill(320, 36, 'What comes after "the"?', "blue", 24))
    for k, (w, pc, tone, art) in enumerate((("cat", 50, "blue", cat()), ("dog", 33, "green", dog()), ("mouse", 17, "amber", mouse()))):
        y = 102 + k * 64; c = TONES[tone]
        s.add(G(48, y, .82, art), T(86, y + 8, w, 23, True, INK, "start"), R(180, y - 20, 364, 40, "#ffffff", 20), SH(R(180, y - 20, pc * 6.9, 40, h(c[2], c[3]), 20)), T(180 + pc * 6.9 + 14, y + 8, f"{pc}%", 24, True, c[3], "start"))
    s.add(panel(16, 284, 608, 182, "purple"), die(112, 366, 1, cat(), dog(), mouse()), T(408, 318, "Six faces of a word dice", 22))
    for k, art in enumerate((cat(), cat(), cat(), dog(), dog(), mouse())):
        s.add(card(208 + k * 67, 336, 60, 60, 12), G(238 + k * 67, 368, .68, art))
    for x, w, t, tone in ((208, 194, "3 of 6", "blue"), (409, 127, "2 of 6", "green"), (543, 60, "1 of 6", "amber")):
        s.add(L(f"M{x} 408v8h{w}v-8", TONES[tone][2], 3.5), T(x + w / 2, 442, t, 19, True, TONES[tone][3]))
    s.save("s3-dice-2.svg")


def thermo(x, y, level, tone):   # level 0 to 1; the tube is 210 high
    c = TONES[tone]; hh = 20 + 170 * level
    return G(x, y, 1, SH(R(-19, -112, 38, 226, v("#ffffff", "#e3eaf4"), 19) + C(0, 124, 36, v("#ffffff", "#e3eaf4"))) + R(-9, 110 - hh, 18, hh + 10, h(c[2], c[3]), 9) + C(0, 124, 26, rad("#ffffff", c[2], c[3])) + "".join(L(f"M24 {-88 + i * 40}h12", "#64748b", 3) for i in range(5)))


def temperature():
    s = Sheet("A low temperature picks the same word each time, a high temperature gives many different words")
    s.add(panel(16, 16, 298, 448, "blue"), panel(326, 16, 298, 448, "red"), pill(165, 48, "Low", "blue", 24), pill(475, 48, "High", "red", 24), thermo(72, 208, .08, "blue"), thermo(382, 208, .95, "red"))
    dragon = P("M-24 14Q-30 -12 -8 -20L-10 -32L4 -22Q26 -18 26 0Q26 8 14 8Q18 20 0 22Q-16 24 -24 14Z", v("#6fd08a", "#1f8a45")) + C(6, -8, 3.6, INK) + L("M14 2h8", INK, 2.4) + P("M28 2Q44 -4 48 6Q38 6 42 14Q32 12 28 2Z", v("#ffc23c", "#e0461f"))
    comet = P("M-30 -26L14 2L2 14Z", h("#ffffff", "#ffc23c")) + C(12, 10, 15, rad("#fff8d0", "#ffc23c", "#e0761f"))
    teapot = P("M-20 -8H20Q26 20 12 22H-12Q-26 20 -20 -8Z", v("#8fb8ff", "#2360d8")) + P("M-14 -8Q0 -22 14 -8Z", v("#8fb8ff", "#2360d8")) + C(0, -18, 4, "#17409c") + L("M20 -2Q34 0 30 12Q26 18 20 14M-21 2L-34 -8", "#2360d8", 5)
    for k in range(4):
        y = 104 + k * 60
        s.add(card(128, y - 25, 166, 50, 25), G(160, y, .62, cat()), T(192, y + 7, "cat", 22, True, INK, "start"))
    for k, (w, art) in enumerate((("cat", cat()), ("comet", comet), ("teapot", teapot), ("dragon", dragon))):
        y = 104 + k * 60
        s.add(card(438, y - 25, 170, 50, 25), G(470, y, .62, art), T(506, y + 7, w, 22, True, INK, "start"))
    s.add(T(165, 414, "Much the same", 22), T(165, 442, "each time", 22), T(475, 414, "More surprising", 22), T(475, 442, "each time", 22))
    s.save("s3-temperature-2.svg")


def window():
    s = Sheet("Older messages fall outside the context window, newer ones are inside it", "blue")
    s.add(G(212, 244, 1, phone("", 316, 452, ("#f3f7fd", "#dde8f8"))))
    old, new = ((66, "Story time is Saturday.", 0), (116, "Got it!", 1)), ((196, "Tell me about bees.", 0), (246, "Bees live in hives...", 1), (296, "Make it shorter.", 0), (346, "Bees make honey.", 1), (396, "Now add one fact.", 0))
    def msg(y, t, ai, o=1):
        w = tw(t, 20, False) + 30; x = 78 if ai else 346 - w
        return O(o, SH(R(x, y - 19, w, 38, "#ffffff" if ai else v("#3f7be8", "#2360d8"), 17)) + T(x + w / 2, y + 7, t, 20, False, INK if ai else "#ffffff"))
    s.add(*(msg(y, t, a, .5) for y, t, a in old), L("M74 152H350", "#8391a8", 3, ' stroke-dasharray="3 9"'))
    s.add(R(62, 166, 300, 262, "#8b5cf6", 18, "#6d35d9", 6, ' fill-opacity=".12"'), *(msg(y, t, a) for y, t, a in new))
    s.add(T(506, 82, "Older text", 24, True, SOFT), T(506, 112, "may be left out", 21, False, SOFT), arrow(424, 90, 376, 90, "grey"), panel(396, 190, 228, 220, "purple"), G(510, 260, .95, nibble()), pill(510, 336, "Context window", "purple", 21, 200), T(510, 386, "Nibble sees this", 20))
    s.save("s3-window-2.svg")


def noise():
    s = Sheet("A picture made by removing noise in four steps, from random dots to a clear house")
    s.add(pill(320, 30, "Noise is removed step by step", "purple", 23))
    w, hh = 268, 172
    art = (R(-w / 2, -hh / 2, w, hh, v("#6fbdf5", "#e4f5ff")) + C(92, -52, 34, halo("#ffe07a", 1)) + C(92, -52, 19, rad("#fff8d0", "#ffd34d", "#f5a90b")) + "".join(E(x, y, r, r * .55, "#ffffff", e=' opacity=".9"') for x, y, r in ((-94, -56, 22), (-76, -62, 20), (-60, -54, 18)))
           + E(-70, 78, 130, 44, v("#8be07f", "#3da352")) + E(80, 84, 130, 44, v("#6fd07a", "#2f9348")) + G(-6, 20, 1.75, house()) + R(-104, 18, 9, 40, "#7b4b22") + C(-100, 4, 24, rad("#a5ec95", "#4fb862", "#2f8f45")) + G(84, 52, .8, plant()))
    for i, (x, y, n, o) in enumerate(((163, 160, 1500, .06), (477, 160, 640, .4), (163, 366, 170, .85), (477, 366, 0, 1))):
        inner = clip("", R(-w / 2, -hh / 2, w, hh, "#fff", 10), R(-w / 2, -hh / 2, w, hh, "#eef2f8") + O(o, art) + (dots(w, hh, n, 5 + i, 7) if n else ""))
        s.add(G(x, y, 1, card(-w / 2 - 9, -hh / 2 - 9, w + 18, hh + 18, 16) + inner), num(x - w / 2 + 6, y - hh / 2 + 6, i + 1, "purple", 21))
    s.add(arrow(308, 160, 334, 160, "purple"), arrow(308, 366, 334, 366, "purple"))
    s.save("s3-noise-2.svg")


def check():
    s = Sheet("Three checking steps: find the claims, check elsewhere, fix or remove")
    found = paper(art=lines(-23, -16, (46, 38), 14) + R(-26, 6, 40, 13, "#ffe27a", 3) + lines(-23, 12, (34, 42), 15)) + G(16, 14, .6, magnifier())
    two = G(-15, 0, .86, book("#0f766e")) + G(17, 8, .4, laptop(lines(-54, -30, (108, 80, 96), 22, "#6ba3ea", 10)))
    fix = paper(art=lines(-23, -16, (46, 38), 14) + L("M-24 14h36", "#c92a2a", 5) + lines(-23, 28, (42,), 14)) + G(14, 8, .8, pencil())
    rows(s, ((found, .78, "Find the claims", "Names, numbers and dates", "blue"), (two, .95, "Check elsewhere", "A book or a trusted website", "amber"), (fix, .78, "Fix or remove", "Keep only what holds up", "green")), 18, 138, 15)
    s.save("s3-check-2.svg")


def draw():
    dice(); temperature(); window(); noise(); check()


def section_picture(add):
    s = Sheet("Nibble chooses the next word after the cat sat, with a chance bar for each word", "blue", (W, H))
    x = 24
    for t, tone, w in (("the", "grey", 88), ("cat", "blue", 88), ("sat", "blue", 88)):
        s.add(pill(x + w / 2, 56, t, tone, 28, w, 54)); x += w + 12
    s.add(R(x, 29, 132, 54, "#ffffff", 27, "#6d35d9", 4, ' stroke-dasharray="9 8"'), T(x + 66, 67, "?", 32, True, "#6d35d9"))
    s.add(card(22, 112, 286, 206, 20))
    for k, (t, w, tone) in enumerate((("on", 176, "green"), ("by", 104, "amber"), ("up", 54, "purple"))):
        c = TONES[tone]; s.add(T(58, 164 + k * 58, t, 26), R(94, 138 + k * 58, 192, 36, "#eef2f8", 18), R(94, 138 + k * 58, w, 36, h(c[2], c[3]), 18))
    s.add(G(392, 214, 1.4, nibble("think")), spark(330, 132, 1.1), spark(456, 122))
    add(3, "section-3-how-generative-ai-works-2.svg", s)
