"""Pictures of Section 6 of Computer Basics Intermediate (Home Network and Privacy): the lesson pictures and the section picture.
Drawn by make_computer_diagrams2.py; all our own artwork, no brand names or logos."""
from computer_art_lib import *
from computer_diagrams_s11 import pulled_plug

BOXCOL = ("#56647c", "#262f41")


def waves(x, y, col="#2360d8", s=1):
    """Radio arcs above a point."""
    return G(x, y, s, L("M-13 -8Q0 -20 13 -8M-24 -19Q0 -42 24 -19", col, 5))


def modem(x, y, w=130, on=True):
    """A modem box, x its middle, y its foot. About 56 high."""
    out = E(x, y + 2, w * .55, 6, "#1e2f55", e=' opacity=".18"') + SH(R(x - w / 2, y - 52, w, 52, v(*BOXCOL), 10, "#141b29", 2))
    out += "".join(C(x - w * .3 + i * w * .2, y - 25, 5, "#4ade80" if on else "#64748b") for i in range(4))
    return out


def router(x, y, w=150, on=True, col="#2360d8"):
    """A router with two aerials, x its middle, y its foot. About 100 high without waves."""
    out = L(f"M{x - w * .36} {y - 40}V{y - 92}M{x + w * .36} {y - 40}V{y - 92}", "#334155", 8)
    out += modem(x, y, w, on)
    return out + (waves(x, y - 62, col) if on else "")


def printer_(x, y, s=1):
    return G(x, y, s, E(0, 2, 48, 6, "#1e2f55", e=' opacity=".18"') + R(-26, -70, 52, 30, "#ffffff", 3, "#64748b", 2) + SH(R(-44, -46, 88, 46, v("#dfe6f0", "#9aa7bb"), 8, "#475569", 2))
             + R(-28, -18, 56, 24, "#ffffff", 3, "#64748b", 2) + lines(-18, -8, (36, 26), 8, "#b6c2d4", 4) + C(30, -34, 4, "#4ade80"))


def cloud(x, y, s=1):
    return G(x, y, s, SH(P("M-66 24Q-92 22 -88 0Q-86 -20 -60 -18Q-58 -44 -28 -46Q-6 -52 8 -32Q22 -46 44 -36Q62 -28 60 -10Q90 -12 88 10Q88 26 66 24Z", v("#ffffff", "#cfe1ff"), "#2360d8", 3)))


def person(x, y, skin, hair, top, s=1):
    """Head and shoulders, y is the foot."""
    s0, s1 = SKINS[skin]
    body = SH(P("M-48 0V-30Q-46 -62 0 -62Q46 -62 48 -30V0Z", v(*top)))
    head = R(-9, -76, 18, 18, s1) + C(0, -94, 27, rad(s0, s0, s1)) + P("M-28 -96Q-30 -126 0 -124Q30 -126 28 -96Q14 -108 0 -108Q-16 -108 -28 -96Z", v(*HAIR[hair]))
    face = C(-9, -92, 2.8, INK) + C(9, -92, 2.8, INK) + L("M-9 -81Q0 -74 9 -81", "#6b2f28", 2.6)
    return G(x, y, s, body + head + face)


def name(x, y, t, tone="blue", size=26, w=None):
    return tag(x, y, t, size, w, tone, True, size * 1.8)


# ---------- 1. How a home network works ----------
def home_network():
    s = Sheet("The internet connects to a modem, then a router, which links to a laptop, a phone and a printer", "blue")
    s.add(cloud(250, 64), name(460, 58, "Internet", "blue", 26, 150))
    s.add(arrow(250, 96, 250, 135, "grey", 8))
    s.add(modem(250, 194, 150), name(460, 168, "Modem", "amber", 26, 150))
    s.add(arrow(250, 196, 250, 222, "grey", 8))
    s.add(router(250, 334, 150), name(460, 306, "Router", "green", 26, 150))
    for d_ in ("M182 338L130 354", "M250 342V362", "M320 338L514 368"):
        s.add(L(d_, "#2360d8", 6, ' stroke-dasharray="3 13"'))
    s.add(laptop_open(105, 450, 130), phone_dev(250, 456, 48, 84), printer_(525, 450, 1))
    return s


# ---------- 2. Two bands ----------
def wifi_bands():
    s = Sheet("A router with a wide ring for 2.4 GHz that reaches far and a small ring for 5 GHz that is faster", "grey")
    s.add(C(320, 240, 224, v("#fff8e6", "#ffe3a6"), "#b45309", 4), C(320, 240, 126, v("#eef5ff", "#cfe1ff"), "#2360d8", 4))
    s.add(router(320, 258, 130))
    s.add(T(320, 304, "5 GHz", 30, True, TONES["blue"][3]), T(320, 336, "faster", 24, False, INK))
    s.add(T(320, 408, "2.4 GHz", 30, True, TONES["amber"][3]), T(320, 440, "reaches further", 24, False, INK))
    return s


# ---------- 3. A network for visitors ----------
def guest_network():
    s = Sheet("A router with two separate Wi-Fi networks, one for home devices and one for visitors", "grey")
    s.add(router(320, 130, 160))
    s.add(L("M234 108H165V196", "#2360d8", 7), head_at(165, 214, 90, "blue", 1.3))
    s.add(L("M406 108H475V196", "#15803d", 7), head_at(475, 214, 90, "green", 1.3))
    s.add(panel(18, 224, 288, 238, "blue", 22), panel(334, 224, 288, 238, "green", 22))
    s.add(T(162, 266, "Home", 30, True, TONES["blue"][3]), T(478, 266, "Guest", 30, True, TONES["green"][3]))
    s.add(laptop_open(105, 420, 134), printer_(241, 420, .95))
    s.add(person(432, 440, "c", "black", ("#9b6cf0", "#6d35d9"), 1.05), phone_dev(534, 420, 52, 96))
    return s


# ---------- 4. Public or Private ----------
def public_private():
    s = Sheet("A PC hidden from strangers on a public network, and found by trusted devices on a private one", "grey")
    s.add(panel(14, 14, 298, 452, "red", 22), panel(328, 14, 298, 452, "green", 22))
    s.add(T(163, 62, "Public", 34, True, TONES["red"][3]), T(477, 62, "Private", 34, True, TONES["green"][3]))
    for x, sk, hr in ((78, "b", "brown"), (248, "d", "black")):
        s.add(person(x, 208, sk, hr, ("#8c99ad", "#56647c"), .85), T(x, 236, "?", 30, True, TONES["red"][3]))
    s.add(SH(P("M163 252L253 282V346Q246 408 163 438Q80 408 73 346V282Z", v("#ffffff", "#ffd9d9"), "#c92a2a", 5)))
    s.add(laptop_open(163, 376, 110), T(163, 410, "Hidden", 26, True, TONES["red"][3]))
    s.add(phone_dev(396, 188, 50, 90), printer_(558, 188, .95))
    s.add(L("M396 200L446 262M552 200L508 262", "#15803d", 7))
    s.add(laptop_open(477, 376, 170), T(477, 426, "Can be found", 28, True, TONES["green"][3]))
    return s


# ---------- 5. Agree the rules ----------
def family_rules():
    s = Sheet("An adult and a child at a table agreeing a list of screen rules", "amber")
    s.add(person(92, 372, "c", "brown", ("#2fb3a5", "#127267"), 1.55), person(556, 372, "c", "black", ("#ff8a5c", "#d0532a"), 1.15))
    s.add(SH(R(178, 34, 290, 290, "#ffffff", 16, "#b45309", 4)))
    s.add(T(323, 84, "Our rules", 34, True, TONES["amber"][3]))
    for i, words in enumerate(("Screen time", "Apps and games", "Ask first")):
        y = 146 + i * 62
        s.add(C(212, y - 9, 16, v("#4ade80", "#15803d")), L(f"M204 {y - 9}l6 7l11 -13", "#ffffff", 4), T(240, y, words, 28, False, INK, "start"))
    s.add(desk_front(20, 372, 600, 22, 74))
    return s


# ---------- 6. The VPN tunnel ----------
def vpn_path():
    s = Sheet("Data travels in a tunnel from a laptop past the Wi-Fi owner to a VPN company, then on to a website", "blue")
    s.add(person(285, 150, "b", "grey", ("#8c99ad", "#56647c"), 1), name(285, 180, "Wi-Fi owner", "grey", 24, 180))
    s.add(SH(R(164, 228, 262, 70, v("#b9a5ff", "#6d35d9"), 35)), R(180, 246, 230, 34, "#2a1b57", 17))
    for x in (202, 254, 306, 358):
        s.add(R(x, 255, 30, 16, "#ffe27a", 4))
    s.add(T(295, 338, "Scrambled tunnel", 26, True, TONES["purple"][3]))
    s.add(laptop_open(78, 300, 126), T(78, 338, "You", 28, True, INK))
    # the VPN company's computer
    s.add(SH(R(466, 176, 110, 138, v(*BOXCOL), 12, "#141b29", 2)))
    for y in (192, 232, 272):
        s.add(R(478, y, 86, 28, "#1b2334", 6), C(494, y + 14, 5, "#4ade80"), L(f"M510 {y + 14}h40", "#64748b", 5))
    s.add(arrow(430, 263, 463, 263, "purple", 8))
    s.add(name(521, 138, "VPN company", "purple", 24, 196))
    s.add(arrow(521, 322, 521, 364, "purple", 8))
    s.add(SH(R(452, 374, 138, 90, "#ffffff", 10, "#2360d8", 3)), R(452, 374, 138, 22, "#2360d8", 8), lines(470, 414, (100, 76, 90), 16, "#b6c2d4", 6))
    s.add(name(350, 418, "Website", "blue", 26, 140))
    return s


# ---------- 7. Restart in order ----------
def restart_order():
    s = Sheet("Four steps: unplug the router and modem, wait 30 seconds, start the modem, then start the router", "grey", (640, 520))
    for x, y, tone in ((10, 10, "amber"), (325, 10, "purple"), (10, 265, "blue"), (325, 265, "green")):
        s.add(panel(x, y, 305, 245, tone, 22))
    s.add(router(84, 160, 100, False), modem(218, 160, 90, False), pulled_plug(250, 58, .75))
    s.add(SH(C(477, 112, 72, v("#ffffff", "#e3eaf4"), "#334155", 7)), L("M477 58v10M531 112h-10M477 166v-10M423 112h10", "#334155", 4), T(477, 126, "30 s", 40, True, INK))
    s.add(modem(162, 415, 170, True), T(162, 342, "Lights steady", 26, True, INK))
    s.add(router(477, 415, 170, True, "#15803d"))
    for x, y, t, tone in ((162, 228, "1 Unplug both", "amber"), (477, 228, "2 Wait", "purple"), (162, 483, "3 Modem first", "blue"), (477, 483, "4 Then router", "green")):
        s.add(T(x, y, t, 28, True, TONES[tone][3]))
    return s


# ---------- The section picture ----------
def section():
    s = Sheet("A table at home with a router, a laptop, a phone and a plant beside a window", "teal", (W, H))
    s.add(R(0, 0, 480, 340, v("#eafbfa", "#c9ece8")), window(38, 34, 128, 100))
    s.add(desk_front(24, 262, 432, 18, 60))
    s.add(laptop_open(196, 260, 168), router(354, 258, 112), phone_dev(62, 260, 40, 76), pot_plant(434, 262, .9))
    return s


LESSON = {"home-network.svg": home_network, "wifi-bands.svg": wifi_bands, "guest-network.svg": guest_network, "public-private.svg": public_private,
          "family-rules.svg": family_rules, "vpn-path.svg": vpn_path, "restart-order.svg": restart_order}
