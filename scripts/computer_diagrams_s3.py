"""The pictures of Computer Basics, Section 3: Mouse, Touchpad and Keyboard (images/computer-course/).
Run by make_computer_diagrams.py: python3 scripts/make_computer_diagrams.py 3"""
from computer_art_lib import *

SKIN = ("#fbdcbc", "#f2c29a", "#dc9d70")   # Tess's hands
LINE = "#b87a50"
TOP = ("#2a7de1", "#1c5cb0")


# ---------- Hands ----------
def nail(x, y, w=15, hh=20, rot=0):
    return G(x, y, 1, R(-w / 2, -hh / 2, w, hh, v("#fff0ea", "#f2bfae"), w / 2, "#d9947a", 1.4) + E(-w * .14, -hh * .2, w * .14, hh * .16, "#ffffff", e=' opacity=".7"'), rot)


def finger(x, y, length, w=36, rot=0, tap=False):
    """One finger pointing up, its tip at x, y, running down for length."""
    a = w / 2
    shape = f"M{-a} {a}C{-a} {-a * .35} {a} {-a * .35} {a} {a}L{a + 3} {length}H{-a - 3}Z"
    art = SH(P(shape, h(SKIN[1], SKIN[0], SKIN[2]), LINE, 1.6)) + nail(0, a * .85, w * .52, w * .66)
    art += L(f"M{-a * .55} {w * 1.55}q{a * .55} 5 {a * 1.1} 0M{-a * .45} {w * 1.75}q{a * .45} 4 {a * .9} 0", LINE, 1.6)
    ripple = E(0, 6, a + 10, a + 3, "none", "#2360d8", 3.5) if tap else ""
    return G(x, y, 1, ripple + art, rot)


def pointing_hand(x, y, s=1, sleeve=True):
    """A right hand seen from above, first finger out; the tip is at x, y. About 140 wide and 270 long."""
    shape = ("M-15 130V14C-15 -5 15 -5 15 14L16 92C18 76 44 76 45 94C48 82 68 84 68 104C73 96 87 101 87 118L85 152C83 176 68 186 66 204L68 250H-4L-4 206"
             "C-12 190 -40 168 -50 140C-57 120 -36 110 -24 128L-15 140Z")
    art = SH(P(shape, d(*SKIN), LINE, 1.8)) + nail(0, 15, 17, 23)
    art += L("M16 92V118M45 94L44 122M68 104L66 126M-9 62q9 5 18 0M-9 70q9 4 18 0M-15 140Q-12 150 -6 156", LINE, 1.8)
    if sleeve:
        art += SH(P("M-14 232H76L84 300H-22Z", v(*TOP))) + R(-15, 228, 92, 16, v("#5b9bf0", TOP[0]), 7)
    return G(x, y, s, art)


# ---------- Lesson pictures ----------
def mouse_in_a_hand():
    s = Sheet("A right hand resting on a mouse, seen from above, with the left button, right button and wheel labelled", "teal")
    s.add(SH(R(118, 66, 404, 400, v("#4b6b8a", "#2f4963"), 30)), R(128, 76, 384, 380, "none", 24, "#ffffff", 2, ' opacity=".25" stroke-dasharray="6 7"'))
    s.add(L("M320 90C320 66 300 74 296 58S306 30 290 -6", "#2a364b", 9))
    body = "M320 84C385 84 424 122 428 190C432 250 436 300 420 345C402 392 362 404 320 404C278 404 238 392 220 345C204 300 208 250 212 190C216 122 255 84 320 84Z"
    s.add(E(330, 262, 120, 160, "#10203a", e=' opacity=".3"'), SH(P(body, d("#ffffff", "#dde4ee", "#aab6ca"), "#5b6b86", 2.5)))
    s.add(L("M320 86V218M214 196Q265 232 320 218Q375 232 426 196", "#7c8aa2", 2.5))
    s.add(R(308, 108, 24, 66, "#1b2536", 12), R(312, 112, 16, 58, h("#475569", "#8d9bb3", "#475569"), 8), "".join(L(f"M314 {y}h12", "#1b2536", 2.4) for y in range(123, 166, 9)))
    # the hand: thumb on the left side, first and middle finger on the buttons, last two on the right side
    hand = ("M272 482L270 420C258 398 236 385 214 362C194 340 188 300 194 268C198 245 227 244 232 266C236 288 236 310 250 330"
            "C258 306 258 280 260 250L264 144C265 116 303 116 304 144L305 252C308 268 331 268 336 250L338 134C339 105 377 105 378 134L378 248"
            "C379 262 386 266 390 258L399 214C404 192 434 196 432 222L424 292C432 286 434 270 438 266C447 250 470 258 464 282"
            "C456 320 444 352 420 380C398 405 384 420 380 440L378 482Z")
    s.add(SH(P(hand, rad(*SKIN), LINE, 2)))
    s.add(nail(284, 141, 19, 27), nail(358, 131, 20, 28), nail(215, 271, 19, 27, -12), nail(415, 218, 17, 24, 9), nail(449, 275, 14, 21, 22))
    s.add(L("M270 205q14 7 28 0M271 214q13 6 26 0M344 199q14 7 28 0M345 208q13 6 26 0M262 292Q272 272 286 268M338 286Q352 266 368 270M386 298Q396 282 408 282"
            "M398 318Q412 300 424 296M250 332Q262 350 266 372", "#c98d63", 2.2))
    s.add(SH(P("M262 452H388L396 482H254Z", v(*TOP))), R(260, 444, 130, 15, v("#5b9bf0", TOP[0]), 7))
    for text, tx, ty, w, to in (("Left button", 82, 150, 144, (250, 150)), ("Right button", 556, 150, 156, (394, 150)), ("Wheel", 468, 42, 106, (324, 112))):
        start = (tx + w / 2, ty) if tx < 320 else (tx - w / 2, ty)
        s.add(L(f"M{start[0]} {start[1]}L{to[0]} {to[1]}", "#ffffff", 7), L(f"M{start[0]} {start[1]}L{to[0]} {to[1]}", INK, 2.8), C(to[0], to[1], 5.5, INK, "#ffffff", 2), tag(tx, ty, text, 23, w, "blue", True, 44))
    return s


def lift_and_move():
    s = Sheet("Three steps: the mouse slides to the right edge of the mat, is lifted and carried back to the left, then set down", "grey", (640, 350))
    for i, (tone, name) in enumerate((("blue", "1 Slide"), ("purple", "2 Lift back"), ("green", "3 Set down"))):
        x = 10 + i * 214
        s.add(panel(x, 12, 192, 326, tone, 20))
        # the screen, where the pointer is
        s.add(SH(R(x + 16, 26, 160, 100, v(*DARK), 9)), R(x + 23, 33, 146, 86, v("#e8f4ff", "#bfe0ff"), 4), R(x + 86, 126, 20, 12, v(*METAL)), R(x + 66, 137, 60, 7, v(*METAL), 3.5))
        if i == 0:
            s.add(L(f"M{x + 44} 66H{x + 118}", "#2360d8", 4, ' stroke-dasharray="3 10"'))
        s.add(arrow_pointer(x + 128, 52, 1.05))
        # the mat
        s.add(SH(P(f"M{x + 30} 170H{x + 162}L{x + 180} 282H{x + 12}Z", v("#4b6b8a", "#2f4963"))), R(x + 12, 280, 168, 7, "#243a52", 3))
        if i == 0:
            s.add(L(f"M{x + 40} 204h56M{x + 30} 226h70M{x + 40} 248h56", "#ffffff", 4, ' opacity=".75"'), mouse_dev(x + 136, 226, 2))
        elif i == 1:
            s.add(E(x + 100, 254, 27, 12, "#0b1626", e=' opacity=".45"'), mouse_dev(x + 96, 200, 2.05))
            s.add(L(f"M{x + 68} 188H{x + 40}", "#ffd34d", 6), head_at(x + 28, 188, 180, "amber", 1.1))
        else:
            s.add(E(x + 66, 232, 40, 50, "none", "#ffffff", 3, ' opacity=".8" stroke-dasharray="4 9"'), mouse_dev(x + 66, 229, 2))
        s.add(pill(x + 96, 312, name, tone, 24, 170, 40))
    return s


def arrow_pointer(x, y, s=1):
    """The arrow pointer, its tip at x, y. About 30 x 46."""
    return G(x, y, s, SH(P("M0 0V38L9 30L15 45L23 42L17 27H29Z", "#ffffff", INK, 2.8)))


def pointer_shapes():
    s = Sheet("Four pointer shapes: an arrow, a pointing hand, a text line and a turning ring", "grey")
    for (x, y), tone, name in zip(((14, 14), (326, 14), (14, 246), (326, 246)), ("blue", "green", "purple", "amber"), ("Point", "A link", "Text", "Wait")):
        s.add(panel(x, y, 300, 220, tone, 22), pill(x + 150, y + 186, name, tone, 26, 160, 46))
    s.add(arrow_pointer(130, 40, 2.6))
    hand = "M-9 6C-9 -6 9 -6 9 6V34C11 28 22 28 23 37C25 31 36 32 36 41C39 36 48 38 48 47V70C48 82 42 88 40 96V106H-2V96C-8 88 -22 72 -26 62C-28 52 -18 50 -12 58L-9 62Z"
    s.add(G(462, 42, 1.2, SH(P(hand, "#ffffff", INK, 3.4)) + L("M9 34V56M23 37V58M36 41V60", INK, 2.8)))
    ibeam = "M-22 0Q-6 0 0 8Q6 0 22 0M0 8V104M-22 112Q-6 112 0 104Q6 112 22 112M-9 60H9"
    s.add(G(164, 278, 1, L(ibeam, "#ffffff", 13) + L(ibeam, INK, 7)))
    s.add(C(476, 334, 46, "none", "#cbd8ee", 17))
    s.add(SH(L("M476 288A46 46 0 1 1 431 343", h("#7cc3ff", "#2360d8"), 17)), C(431, 343, 8.5, "#2360d8"))
    return s


def touchpad(x, y, w, hh):
    return (SH(R(x, y, w, hh, v("#f4f7fb", "#c3ccda"), 16, "#64748b", 2.5)) + R(x + 8, y + 8, w - 16, hh - 16, "none", 10, "#ffffff", 2)
            + L(f"M{x + w / 2} {y + hh - 22}V{y + hh - 3}", "#8c99ad", 2))


def touchpad_finger_moves():
    s = Sheet("Four touchpads: one-finger tap, two-finger tap, two-finger scroll and zoom in with two fingers moving apart", "grey", (640, 500))
    cells = ((14, 12, "blue", "One-finger tap"), (326, 12, "green", "Two-finger tap"), (14, 258, "purple", "Two-finger scroll"), (326, 258, "amber", "Zoom in"))
    for x, y, tone, name in cells:
        s.add(panel(x, y, 300, 230, tone, 22))
    both = []
    for k, (x, y, tone, name) in enumerate(cells):
        art = touchpad(x + 28, y + 54, 244, 142)
        if k == 0:
            art += finger(x + 150, y + 96, 150, 40, -8, True)
        elif k == 1:
            art += finger(x + 122, y + 100, 150, 38, -5, True) + finger(x + 178, y + 92, 160, 38, 5, True)
        elif k == 2:
            art += finger(x + 104, y + 100, 150, 38, -4) + finger(x + 154, y + 94, 156, 38, 4)
            art += L(f"M{x + 230} {y + 90}V{y + 154}", "#6d35d9", 9) + head_at(x + 230, y + 74, -90, "purple", 1.1) + head_at(x + 230, y + 170, 90, "purple", 1.1)
        else:
            art += finger(x + 110, y + 108, 160, 38, -14) + finger(x + 190, y + 108, 160, 38, 14)
            art += L(f"M{x + 128} {y + 82}H{x + 74}", "#b45309", 9) + head_at(x + 56, y + 82, 180, "amber", 1.1) + L(f"M{x + 172} {y + 82}H{x + 226}", "#b45309", 9) + head_at(x + 244, y + 82, 0, "amber", 1.1)
        both.append(clip("", R(x, y, 300, 230, "#fff", 22), art) + pill(x + 150, y + 28, name, tone, 24, 230, 40))
    s.add(*both)
    return s


def mini_tablet(x, inner):
    return SH(R(x, 74, 184, 250, v(*DARK), 20)) + R(x + 10, 86, 164, 226, v("#ffffff", "#e3eefc"), 8) + C(x + 92, 80, 2.4, "#8fa0bb") + inner


def touch_screen_moves():
    s = Sheet("Three tablets with a hand on each: tap, press and hold, and swipe", "grey", (640, 420))
    xs = (14, 228, 442)
    for x, tone, name in zip(xs, ("blue", "purple", "green"), ("Tap", "Press and hold", "Swipe")):
        s.add(pill(x + 92, 38, name, tone, 24, 196 if x == 228 else 150, 44))
    # tap
    x = xs[0]
    icons = "".join(SH(R(x + 28 + i % 3 * 48, 108 + i // 3 * 48, 32, 32, c, 8)) for i, c in enumerate(("#ff6b61", "#ffc23c", "#3ecf63", "#3a7be8", "#9b6cf0", "#14b8a6")))
    burst = L("M58 162L44 150M66 150L60 132M100 162L114 150M92 150L98 132", "#2360d8", 4.5)
    s.add(mini_tablet(x, icons + G(x, 40, 1, burst)))
    s.add(pointing_hand(x + 79, 210, .9))
    # press and hold: a ring filling up, and the menu that opens
    x = xs[1]
    menu = SH(R(x + 98, 100, 68, 84, "#ffffff", 8, "#8c99ad", 1.5)) + R(x + 102, 106, 60, 20, "#dbe8ff", 4) + lines(x + 110, 116, (42, 36, 44), 25, "#64748b", 5)
    fill = C(x + 66, 216, 27, "none", "#d9ccfb", 8) + L(f"M{x + 66} 189A27 27 0 1 1 {x + 39} 216", "#6d35d9", 8)
    s.add(mini_tablet(x, menu + fill))
    s.add(pointing_hand(x + 66, 208, .9))
    # swipe: the page goes up with the finger
    x = xs[2]
    page = R(x + 26, 100, 90, 56, v("#8fd0ff", "#dff3ff"), 5) + P(f"M{x + 26} 156V142Q{x + 56} 122 {x + 82} 142Q{x + 100} 132 {x + 116} 140V156Z", "#4ea84f") + lines(x + 26, 172, (108, 92, 104, 70), 17, "#a9b4c6", 6)
    up = L(f"M{x + 156} 214V128", "#15803d", 10) + head_at(x + 156, 108, -90, "green", 1.3)
    s.add(mini_tablet(x, page + up))
    s.add(pointing_hand(x + 86, 208, .9))
    return s


def key(x, y, w, hh, legend="", size=17, fill=None, ink=INK):
    col = fill or ("#ffffff", "#e6ecf5")
    art = R(x + 1.6, y + 2, w - 3.2, hh - 3.2, v(*col), 5, "#5b6b86", 1)
    return art + (T(x + w / 2, y + hh / 2 + size * .36, legend, size, True, ink) if legend else "")


def four_dots(x, y, col="#ffffff"):   # our own sign for the Windows key, not a real logo
    return "".join(C(x + dx, y + dy, 4.2, col) for dx in (-5.5, 5.5) for dy in (-5.5, 5.5))


def keyboard_key_map():
    s = Sheet("A laptop keyboard with letters, numbers, Space, Enter and other main keys coloured and labelled", "grey", (640, 462))
    u, x0, y0 = 40, 20, 82
    ys = [y0, y0 + 32, y0 + 76, y0 + 120, y0 + 164, y0 + 208]
    at = lambda n: x0 + n * u
    red, amber, grey = ("#ef5b5b", "#b91c1c"), ("#ffd76a", "#f0a412"), ("#64748b", "#475569")
    blue, teal, purple = ("#cfe1ff", "#a9c8ff"), ("#1aa397", "#0f766e"), ("#8b5cf6", "#6d35d9")
    pink, green, sky, brown = ("#e0559a", "#be2a72"), ("#2fae5b", "#15803d"), ("#3a7be8", "#1f55b5"), ("#c4671a", "#9a4708")
    s.add(SH(R(x0 - 10, y0 - 10, 620, 272, v("#c9d2e0", "#96a3b8"), 14)))
    s.add(key(at(0), ys[0], u, 30, "Esc", 16, red, "#ffffff"))
    s.add("".join(key(at(1 + i), ys[0], u, 30, name, 13) for i, name in enumerate([f"F{n}" for n in range(1, 13)] + ["Prt", "Del"])))
    # numbers
    s.add("".join(key(at(i), ys[1], u, 44, c, 20, amber if 1 <= i <= 10 else None) for i, c in enumerate("`1234567890-=")))
    s.add(key(at(13), ys[1], 2 * u, 44, "Backspace", 14.5, grey, "#ffffff"))
    s.add(key(at(0), ys[2], 1.5 * u, 44, "Tab", 17, teal, "#ffffff"))
    s.add("".join(key(at(1.5 + i), ys[2], u, 44, c, 20, blue if i < 10 else None) for i, c in enumerate("QWERTYUIOP[]")))
    # the tall UK Enter key
    a, b, c, top = at(13.5) + 1.6, at(13.75) + 1.6, at(15) - 1.6, ys[2] + 2
    s.add(P(f"M{a} {top}H{c}V{ys[3] + 42.8}H{b}V{ys[2] + 42.8}H{a}Z", v(*green), "#5b6b86", 1), T((b + c) / 2, ys[3] + 26, "Enter", 15, True, "#ffffff"))
    s.add(key(at(0), ys[3], 1.75 * u, 44, "Caps Lock", 13.5, purple, "#ffffff"))
    s.add("".join(key(at(1.75 + i), ys[3], u, 44, c, 20, blue if i < 9 else None) for i, c in enumerate("ASDFGHJKL;'#")))
    s.add(key(at(0), ys[4], 1.25 * u, 44, "Shift", 16, pink, "#ffffff"))
    s.add("".join(key(at(1.25 + i), ys[4], u, 44, c, 20, blue if 1 <= i <= 7 else None) for i, c in enumerate("\\ZXCVBNM,./")))
    s.add(key(at(12.25), ys[4], 2.75 * u, 44, "Shift", 16, pink, "#ffffff"))
    y = ys[5]
    s.add(key(at(0), y, 1.25 * u, 44, "Ctrl", 16, brown, "#ffffff"), key(at(1.25), y, u, 44, "Fn", 15), key(at(2.25), y, 1.25 * u, 44, "", 0, sky), four_dots(at(2.875), y + 22))
    s.add(key(at(3.5), y, 1.25 * u, 44, "Alt", 15), key(at(4.75), y, 5.25 * u, 44, "", 0, red), key(at(10), y, u, 44, "Alt Gr", 11), key(at(11), y, u, 44, "Ctrl", 14, brown, "#ffffff"))
    dark = ("#2a364b", "#19202f")
    s.add(key(at(12), y, u, 44, "←", 18, dark, "#ffffff"), key(at(13), y, u, 22, "↑", 14, dark, "#ffffff"), key(at(13), y + 22, u, 22, "↓", 14, dark, "#ffffff"), key(at(14), y, u, 44, "→", 18, dark, "#ffffff"))

    def call(text, cx, cy, w, col, kx, ky):
        return L(f"M{kx} {cy}V{ky}", col, 3.5) + C(kx, ky, 4.5, col, "#ffffff", 1.5) + SH(R(cx - w / 2, cy - 20, w, 40, col, 20)) + T(cx, cy + 8, text, 23, True, "#ffffff")
    s.add(call("Esc", 46, 34, 68, "#b91c1c", at(.5), ys[0] + 3))
    s.add(call("Numbers", at(6), 34, 140, "#9a5b06", at(6), ys[1] + 3))
    s.add(call("Backspace", 552, 34, 148, "#475569", at(14), ys[1] + 4))
    low = ys[5] + 40
    s.add(call("Ctrl", 45, 374, 70, "#9a4708", at(.625), low))
    s.add(call("Windows key", 169, 374, 160, "#1f55b5", at(2.875), low))
    s.add(call("Space", 7.375 * u + x0, 374, 100, "#b91c1c", at(7.375), low))
    s.add(call("Arrows", at(13.5) - 6, 374, 110, "#19202f", at(13.5), low))
    # the keys inside the keyboard: the label has the same colour as the key
    for text, cx, w, col in (("Letters", 75, 110, None), ("Tab", 188, 82, "#0f766e"), ("Caps Lock", 318, 144, "#6d35d9"), ("Shift", 450, 86, "#be2a72"), ("Enter", 560, 92, "#15803d")):
        s.add(SH(R(cx - w / 2, 412, w, 40, v(*blue) if col is None else col, 8, "#2360d8" if col is None else "#ffffff", 2)) + T(cx, 440, text, 23, True, INK if col is None else "#ffffff"))
    return s


def cursor_in_a_note():
    s = Sheet("A note with the words Seeds to buy and a cursor after the last letter, where typing appears", "amber", (640, 400))
    s.add(SH(R(44, 34, 552, 268, "#ffffff", 14)), P("M44 84V48Q44 34 58 34H582Q596 34 596 48V84Z", v("#e8eef8", "#cfd9ea")))
    s.add(R(66, 46, 30, 28, v("#ffffff", "#dbe4f2"), 4, "#64748b", 1.5), lines(72, 54, (18, 18, 12), 7, "#2360d8", 2.6))
    s.add(L("M470 59h18", INK, 2.6), R(510, 50, 17, 17, "none", 2, INK, 2.6), L("M551 50l17 17M568 50l-17 17", INK, 2.6))
    s.add('<text x="86" y="176" font-size="46" font-weight="700" fill="%s" textLength="290" lengthAdjust="spacingAndGlyphs">Seeds to buy</text>' % INK)
    s.add(R(382, 132, 8, 58, "#2360d8", 3))
    s.add(L("M448 161H400", "#2360d8", 4), head_at(396, 161, 180, "blue"), tag(508, 161, "Cursor", 26, 122, "blue", True, 50))
    s.add(L("M230 342V214", "#b45309", 4), head_at(230, 202, -90, "amber"), tag(230, 360, "Typing appears here", 26, 290, "amber", True, 50))
    return s


def dead_mouse_checks():
    s = Sheet("Four checks: check the plug, try another port, change the battery, switch the mouse on", "grey")
    for (x, y), tone, name in zip(((14, 14), (326, 14), (14, 246), (326, 246)), ("blue", "teal", "green", "amber"), ("Check the plug", "Try another port", "Change battery", "Switch it on")):
        s.add(panel(x, y, 300, 220, tone, 22), pill(x + 150, y + 186, name, tone, 24, 232, 46))
    # USB plug
    s.add(L("M76 92C40 92 56 140 30 138", "#2a364b", 14), SH(R(74, 62, 112, 62, v(*DARK), 14)), L("M92 76v34M104 76v34", "#8fa0bb", 3))
    s.add(SH(R(184, 70, 72, 46, v("#ffffff", "#cbd5e1", "#97a5bb"), 4, "#64748b", 2)), R(204, 80, 14, 9, "#475569", 1.5), R(204, 97, 14, 9, "#475569", 1.5))
    # two sockets on the side of a computer
    s.add(SH(R(366, 60, 220, 74, v("#e8edf5", "#aab6c9"), 14, "#64748b", 2)))
    for x in (390, 488):
        s.add(R(x, 80, 74, 34, v("#97a5bb", "#eef2f8"), 4, "#475569", 2), R(x + 7, 86, 60, 22, "#141c2b", 2), R(x + 12, 97, 50, 8, "#3a7be8", 1.5))
    # battery
    s.add(SH(R(72, 302, 170, 70, h("#2fae5b", "#15803d"), 12)), R(72, 302, 46, 70, v(*DARK), 12), R(102, 302, 16, 70, "#2a364b"), SH(R(242, 322, 16, 30, v(*METAL), 4)), R(78, 312, 158, 9, "#ffffff", 4, e=' opacity=".3"'))
    s.add(L("M208 337h18M217 328v18", "#ffffff", 6), L("M84 337h18", "#ffffff", 6))
    # the underside of a mouse
    body = "M476 256C526 256 540 296 540 336C540 382 514 404 476 404C438 404 412 382 412 336C412 296 426 256 476 256Z"
    s.add(SH(P(body, d("#eef2f8", "#aab6c9"), "#5b6b86", 2.5)), R(454, 266, 44, 16, "#64748b", 8), R(444, 382, 64, 12, "#64748b", 6), C(476, 314, 13, "#1b2536"), C(476, 314, 6, "#ff5a4d"))
    s.add(R(449, 344, 54, 24, "#334155", 12), C(490, 356, 9, "#3ecf63", "#ffffff", 2))
    s.add(C(476, 356, 40, "none", "#b45309", 3.5, ' stroke-dasharray="5 7"'))
    return s


LESSON = {"mouse-in-a-hand.svg": mouse_in_a_hand, "lift-and-move.svg": lift_and_move, "pointer-shapes.svg": pointer_shapes, "touchpad-finger-moves.svg": touchpad_finger_moves,
          "touch-screen-moves.svg": touch_screen_moves, "keyboard-key-map.svg": keyboard_key_map, "cursor-in-a-note.svg": cursor_in_a_note, "dead-mouse-checks.svg": dead_mouse_checks}


def seed_packet(x, y, col, dot, rot):
    return G(x, y, 1, SH(R(-17, -50, 34, 50, "#fffdf5", 3)) + R(-17, -50, 34, 13, col, 3) + C(0, -23, 9, dot) + L("M0 -14v9M0 -8q-7 -2 -8 -8", "#2f7d3c", 2.6), rot)


def section():
    s = Sheet("A desk in a garden office with a laptop touchpad under two fingertips, a keyboard and a mouse that has moved", "teal", (480, 340))
    s.add(planks(0, 0, 480, 160), window(236, 24, 140, 92))
    s.add(SH(R(0, 160, 480, 180, v("#e0ac72", "#b57f49"))), R(0, 160, 480, 6, "#ffffff", e=' opacity=".3"'))
    s.add(pot_plant(442, 200, 1.05), seed_packet(352, 204, "#2f9348", "#e4572e", -9), seed_packet(388, 206, "#2360d8", "#f5a90b", 8))
    # laptop, seen from a little above
    s.add(SH(R(38, 58, 170, 120, v(*DARK), 10)), R(46, 66, 154, 104, v("#8fd0ff", "#e3f4ff"), 4), C(172, 90, 11, "#ffe27a"), P("M46 170V140Q84 112 128 144Q164 124 200 140V170Z", v("#7fd389", "#2f9348")))
    s.add(SH(P("M38 178H208L232 304Q233 314 222 314H24Q13 314 14 304Z", v("#eef2f8", "#aab6c9"))))
    for k in range(3):
        for i in range(11):
            s.add(R(46 - k * 3 + i * (14.2 + k * .55), 187 + k * 14, 12 + k * .5, 11, "#475569", 2.5))
    s.add(SH(P("M75 236H171L178 304H68Z", v("#dfe6f0", "#c3ccda"), "#64748b", 2)))
    s.add(finger(106, 254, 120, 26, -8, True), finger(140, 249, 126, 26, 2, True))
    s.add(keyboard(320, 252, 150, 38))
    s.add(L("M330 280h54M318 296h66M332 312h48", "#2360d8", 4.5, ' stroke-dasharray="14 7"'), mouse_dev(420, 294, 1.6))
    return s
