"""Reusable drawings of the Computer Basics pictures (images/computer-course/*.svg): monitor, PC tower, keyboard, mouse, laptop,
tablet, phone, plant, watering can, window and a person sitting at a desk. All our own artwork, no brand names or logos.
Built on ai_art_lib.py. Unless a comment says otherwise a drawing is centred on the x it is given and stands on the y it is given."""
from ai_art_lib import *

METAL = ("#f4f7fb", "#c3ccda", "#8c99ad")
DARK = ("#46566f", "#2a364b", "#19202f")


def monitor(x, y, w=150, hh=96, inside=None):
    """A monitor on its stand; x is the middle, y the foot of the stand. It is hh + 34 high."""
    top = y - hh - 34
    wall = R(x - w / 2 + 8, top + 8, w - 16, hh - 16, v("#7cc3ff", "#d9f0ff"), 4)
    art = C(x + w * .24, top + hh * .3, hh * .09, "#ffe27a") + P(f"M{x - w / 2 + 8} {top + hh - 8}V{top + hh * .68}Q{x - w * .2} {top + hh * .45} {x + w * .08} {top + hh * .7}Q{x + w * .3} {top + hh * .52} {x + w / 2 - 8} {top + hh * .66}V{top + hh - 8}Z", v("#7fd389", "#2f9348"))
    return (E(x, y, w * .3, 6, "#1e2f55", e=' opacity=".18"') + P(f"M{x - 10} {top + hh - 2}H{x + 10}L{x + 14} {y - 7}H{x - 14}Z", v(*METAL))
            + SH(R(x - w * .23, y - 9, w * .46, 9, v(*METAL), 4.5))
            + SH(R(x - w / 2, top, w, hh, v(*DARK), 9)) + wall + (art if inside is None else inside)
            + P(f"M{x - w / 2 + 8} {top + 8}H{x + w * .12}L{x - w * .22} {top + hh - 8}H{x - w / 2 + 8}Z", "#ffffff", e=' opacity=".13"') + C(x, top + hh - 4, 1.8, "#7cf29a"))


def tower(x, y, w=58, hh=124, side=20, glow=False):
    """A tall PC case: front face w wide, a side face going back to the right. x is the middle of the front, y the floor."""
    a, b, top = x - w / 2, x + w / 2, y - hh
    out = (E(x + side / 2, y, w * .75, 7, "#1e2f55", e=' opacity=".2"')
           + SH(P(f"M{b - 2} {top + 3}L{b + side} {top - side * .45}V{y - side * .45 - 4}L{b - 2} {y - 3}Z", v("#2b374c", "#141b29"))
                + P(f"M{a + 3} {top + 2}L{a + side + 4} {top - side * .45}H{b + side}L{b - 2} {top + 3}Z", v("#8796ae", "#596781"))
                + R(a, top, w, hh - 3, h("#5a6b86", "#35425a", "#2a364b"), 6))
           + R(a + 8, y - 8, 10, 8, "#141b29", 2) + R(b - 18, y - 8, 10, 8, "#141b29", 2))
    out += R(a + 9, top + 10, w - 18, 7, "#1b2334", 3) + R(a + 9, top + 22, w - 18, 4, "#1b2334", 2)
    out += "".join(R(a + 11, y - 46 + i * 7, w - 22, 3.2, "#161d2c", 1.6) for i in range(5))
    out += "".join(L(f"M{b + 5} {y - 58 + i * 7}l{side - 9} {-(side - 9) * .45:.1f}", "#0d121d", 2.6) for i in range(5))
    cy = top + 46
    out += (C(x, cy, 21, halo("#59e8ff", .95)) if glow else "") + C(x, cy, 9, v(*METAL), "#1b2334", 2) + L(f"M{x} {cy - 4.5}V{cy - 1}M{x - 3.2} {cy - 2.5}a4.4 4.4 0 1 0 6.4 0", "#0a7d96" if glow else "#48566e", 1.6)
    return out


def keyboard(x, y, w=150, hh=36):
    """A keyboard seen from the front and a little above; y is its front edge."""
    a, top, inset = x - w / 2, y - hh, w * .045
    out = E(x, y + 2, w * .52, 5, "#1e2f55", e=' opacity=".16"') + SH(P(f"M{a + inset} {top}H{a + w - inset}L{a + w} {y - 5}Q{a + w} {y} {a + w - 6} {y}H{a + 6}Q{a} {y} {a} {y - 5}Z", v("#dfe6f0", "#9ca9bd")))
    rows, gap = (12, 12, 11, 7), (hh - 9) / 4
    for i, n in enumerate(rows):
        yy, sh = top + 4 + i * gap, inset * (1 - i / 4) + 5
        kw = (w - 2 * sh) / n
        for k in range(n):
            if i == 3 and k in (3, 4):
                continue
            wide = 3 if (i == 3 and k == 2) else 1
            out += R(a + sh + k * kw + .7, yy, kw * wide - 1.4, gap - 1.6, "#ffffff", 1.6, "#8a98ae", .6)
    return out


def mouse_dev(x, y, s=1, col=("#f4f7fb", "#b9c4d6")):
    """A computer mouse seen from above; x, y is its middle. About 26 x 38."""
    return G(x, y, s, E(2, 3, 14, 19, "#1e2f55", e=' opacity=".18"') + SH(P("M0 -19C10 -19 13 -9 13 1C13 13 8 19 0 19C-8 19 -13 13 -13 1C-13 -9 -10 -19 0 -19Z", v(*col), "#64748b", 1.6))
             + L("M0 -18V-3M-12 -3Q0 1 12 -3", "#64748b", 1.4) + R(-2.5, -15, 5, 9, "#475569", 2.5))


def laptop_open(x, y, w=140, inside=None):
    """An open laptop; y is the front edge. About .72 * w high."""
    sw, shh = w * .84, w * .55
    base = y - w * .15
    top = base - shh
    wall = R(x - sw / 2 + 6, top + 6, sw - 12, shh - 10, v("#8fd0ff", "#e3f4ff"), 3)
    art = (C(x + sw * .2, top + shh * .28, shh * .1, "#ffe27a") + P(f"M{x - sw / 2 + 6} {base - 4}V{top + shh * .68}Q{x - sw * .16} {top + shh * .42} {x + sw * .08} {top + shh * .7}Q{x + sw * .28} {top + shh * .54} {x + sw / 2 - 6} {top + shh * .66}V{base - 4}Z", v("#7fd389", "#2f9348")))
    out = E(x, y + 2, w * .58, 7, "#1e2f55", e=' opacity=".18"') + SH(R(x - sw / 2, top, sw, shh + 3, v(*DARK), 8)) + wall + (art if inside is None else inside) + C(x, top + 3.4, 1.4, "#8fa0bb")
    out += SH(P(f"M{x - sw / 2} {base}H{x + sw / 2}L{x + w / 2 + 4} {y - 4}H{x - w / 2 - 4}Z", v("#dfe6f0", "#aab6c9")))
    out += P(f"M{x - w / 2 - 4} {y - 4}H{x + w / 2 + 4}Q{x + w / 2 + 3} {y + 2} {x + w / 2 - 6} {y + 2}H{x - w / 2 + 6}Q{x - w / 2 - 3} {y + 2} {x - w / 2 - 4} {y - 4}Z", "#7c8aa2")
    for i in range(3):   # key rows, then the touchpad
        half = sw / 2 - 7 + i * 2
        out += L(f"M{x - half} {base + 3 + i * 4.6 * w / 160:.1f}H{x + half}", "#4a586f", 3.2 * w / 160, f' stroke-dasharray="{5.4 * w / 160:.1f} {2.6 * w / 160:.1f}"')
    out += R(x - w * .11, base + 16.5 * w / 160, w * .22, y - 6 - base - 16.5 * w / 160, "#c3ccda", 2, "#7c8aa2", 1)
    return out


def tablet_dev(x, y, w=88, hh=118):
    top = y - hh
    icons = "".join(R(x - w / 2 + 14 + (i % 3) * (w - 28 - 14) / 2, top + 18 + (i // 3) * 24, 14, 14, c, 4) for i, c in enumerate(("#ff6b61", "#ffc23c", "#3ecf63", "#3a7be8", "#9b6cf0", "#14b8a6")))
    return E(x, y + 2, w * .55, 6, "#1e2f55", e=' opacity=".18"') + SH(R(x - w / 2, top, w, hh, v(*DARK), 11)) + R(x - w / 2 + 7, top + 9, w - 14, hh - 18, v("#a9dcff", "#e9f6ff"), 4) + icons + C(x, top + 4.5, 1.8, "#8fa0bb")


def phone_dev(x, y, w=44, hh=84):
    top = y - hh
    icons = "".join(R(x - w / 2 + 7 + (i % 2) * (w - 25), top + 16 + (i // 2) * 16, 11, 11, c, 3.5) for i, c in enumerate(("#ff6b61", "#3ecf63", "#3a7be8", "#ffc23c", "#9b6cf0", "#14b8a6")))
    return E(x, y + 2, w * .6, 5, "#1e2f55", e=' opacity=".18"') + SH(R(x - w / 2, top, w, hh, v(*DARK), 9)) + R(x - w / 2 + 4, top + 6, w - 8, hh - 12, v("#a9dcff", "#e9f6ff"), 5) + icons + R(x - 8, top + 8, 16, 4, "#19202f", 2)


def pot_plant(x, y, s=1):
    """A plant in a clay pot standing on y."""
    leaf = lambda dx, dy, a: G(dx, dy, 1, P("M0 0Q-13 -16 0 -36Q13 -16 0 0Z", v("#8be07f", "#2f9348")) + L("M0 -3V-28", "#2f7d3c", 1.4), a)
    return G(x, y, s, E(0, 0, 24, 5, "#1e2f55", e=' opacity=".18"') + leaf(-4, -30, -58) + leaf(5, -30, 55) + leaf(-3, -32, -26) + leaf(3, -32, 28) + leaf(0, -34, 0)
             + SH(P("M-18 -28H18L13 0H-13Z", v("#e08a5b", "#a9522a"))) + R(-21, -34, 42, 9, v("#eea376", "#c2663a"), 3))


def watering_can(x, y, s=1, col=("#5fd0a0", "#1c8a63")):
    """A watering can standing on y, spout to the right. About 100 x 66."""
    return G(x, y, s, E(2, 0, 34, 5, "#1e2f55", e=' opacity=".18"') + L("M-20 -46Q-4 -74 20 -46", col[1], 6) + L("M-26 -40Q-50 -36 -44 -14Q-40 -6 -28 -8", col[1], 6)
             + P("M22 -20L50 -50L56 -44L26 -6Z", v(*col)) + SH(P("M-30 -46H28L24 -2Q23 0 20 0H-22Q-25 0 -26 -2Z", v(*col))) + R(-31, -50, 60, 8, v(*col), 4, col[1], 1.5)
             + E(55, -49, 5, 11, v(*col), col[1], 2, ' transform="rotate(42 55 -49)"') + R(-18, -36, 8, 28, "#ffffff", 4, e=' opacity=".25"'))


def window(x, y, w, hh):
    """A window in a wall, top left at x, y, with garden beds outside."""
    inner = R(x, y, w, hh, v("#9ed8ff", "#e6f6ff"))
    inner += E(x + w * .25, y + hh * .24, w * .13, hh * .07, "#ffffff") + E(x + w * .34, y + hh * .2, w * .1, hh * .08, "#ffffff") + C(x + w * .8, y + hh * .2, hh * .09, "#ffdc5e")
    inner += E(x + w * .2, y + hh * .68, w * .5, hh * .2, v("#8fd477", "#4ea84f")) + E(x + w * .85, y + hh * .7, w * .55, hh * .22, v("#7cc96b", "#3f9446")) + R(x, y + hh * .66, w, hh * .34, v("#6fbd5c", "#3c8b40"))
    for k, (dx, dy, bw) in enumerate(((.06, .72, .4), (.54, .72, .4), (.12, .87, .34), (.56, .87, .36))):
        bx, by = x + w * dx, y + hh * dy
        inner += R(bx, by, w * bw, hh * .09, v("#b0763f", "#7a4a22"), 2)
        inner += "".join(C(bx + w * bw * (i + .5) / 4, by - 1, hh * .032, "#2f7d3c" if k % 3 else "#e4572e" if i % 2 else "#2f9348") for i in range(4))
    return (SH(R(x - 8, y - 8, w + 16, hh + 16, v("#ffffff", "#e6e0d4"), 4)) + clip("", R(x, y, w, hh, "#fff"), inner)
            + R(x + w / 2 - 3, y, 6, hh, "#f7f4ec") + R(x, y + hh * .44, w, 5, "#f7f4ec") + SH(R(x - 14, y + hh + 6, w + 28, 9, v("#ffffff", "#d8d0c0"), 3)))


def planks(x, y, w, hh, step=38, cols=("#f4dfbf", "#e7c79a")):
    """A wooden shed wall."""
    return R(x, y, w, hh, v(*cols)) + "".join(L(f"M{x + i * step} {y}V{y + hh}", "#c9a372", 2, ' opacity=".55"') for i in range(1, int(w // step) + 1))


def desk_front(x, y, w, depth=16, legs=60):
    """A desk seen from the front; top left of the desk top at x, y."""
    leg = lambda lx: R(lx, y + depth, 14, legs, h("#b47c46", "#80522a"), 2)
    return leg(x + 16) + leg(x + w - 30) + SH(R(x, y, w, depth, v("#e0ac72", "#a8713d"), 4)) + R(x + 3, y + 2, w - 6, 3, "#ffffff", 1.5, e=' opacity=".35"')


def chip(x, y, s=1):
    """A small glowing computer chip, centred."""
    pins = "".join(R(px, -19, 3, 7, "#d69e2e", 1) + R(px, 12, 3, 7, "#d69e2e", 1) + R(-19, px, 7, 3, "#d69e2e", 1) + R(12, px, 7, 3, "#d69e2e", 1) for px in (-8, -1.5, 5))
    return G(x, y, s, C(0, 0, 36, halo("#ffd21f", 1)) + pins + SH(R(-13, -13, 26, 26, v("#3b4a63", "#141c2b"), 4, "#ffd21f", 2)) + R(-6, -6, 12, 12, v("#ffe27a", "#f5a90b"), 2))


def sitter(skin="c", hair="black"):
    """An adult sitting side on, facing right, in absolute places for the safe desk picture: seat y 340, floor y 452, eye at (196, 164)."""
    s0, s1 = SKINS[skin]; hc = v(*HAIR[hair])
    trousers, shirt = v("#47608c", "#2c3f63"), v("#2fb3a5", "#127267")
    shoe = lambda x, col: SH(P(f"M{x - 14} 432H{x + 12}Q{x + 40} 436 {x + 40} 447Q{x + 40} 452 {x + 34} 452H{x - 14}Q{x - 18} 452 {x - 18} 446V437Q{x - 18} 432 {x - 14} 432Z", col))
    far_leg = L("M150 325L258 328L262 434", "#24344f", 29) + shoe(262, "#1b2334")
    leg = SH(P("M135 306Q140 300 160 308L262 316Q292 318 292 342L288 436H262L260 358Q258 352 248 352L162 350Q130 346 135 306Z", trousers)) + shoe(274, v("#3b4a63", "#19202f"))
    torso = SH(P("M140 218Q150 202 172 204Q194 208 197 232Q199 262 190 290L188 328Q164 338 134 330Q128 262 140 218Z", shirt))
    neck = P("M160 184H180L182 212Q170 222 158 212Z", s1)
    head = (C(170, 163, 29, rad(s0, s0, s1)) + P("M194 155Q203 171 207 175Q203 180 195 179L190 196Q176 196 168 186Z", s0)
            + P("M141 172Q132 128 172 132Q204 134 199 156Q188 146 176 146Q170 156 170 168Q164 160 157 164Q156 180 162 190Q146 188 141 172Z", hc)
            + C(143, 146, 15, hc) + E(163, 171, 5, 7.5, s1) + E(190, 162, 2.6, 3.4, INK) + L("M185 154Q190 151 196 154", HAIR[hair][1], 2.4) + L("M187 184Q192 187 196 184", "#6b2f28", 2.6))
    arm = (SH(P("M152 220Q170 208 184 224L204 274Q209 290 193 295Q180 299 174 286L150 240Q145 228 152 220Z", shirt))
           + SH(P("M190 275L262 282V296L194 296Q184 292 184 284Z", v(s0, s1))) + SH(P("M260 282Q272 280 282 285L293 291Q296 296 289 297L268 297L260 296Z", s0)) + L("M270 291H284", s1, 1.6))
    return far_leg + torso + neck + head + leg + arm
