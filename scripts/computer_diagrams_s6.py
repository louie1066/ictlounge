"""The pictures of Computer Basics, Section 6: Get Online (images/computer-course/).
Run by make_computer_diagrams.py: python3 scripts/make_computer_diagrams.py 6"""
from computer_art_lib import *

LINK = "#1d4ed8"


def router(x, y, s=1):
    """A home router with two aerials and its lights on; x is the middle, y the foot. About 112 x 92 at s = 1."""
    aerial = lambda ax, a: G(ax, -34, 1, R(-4, -56, 8, 58, h("#5a6b86", "#2a364b"), 4) + R(-5, -6, 10, 10, "#19202f", 3), a)
    art = (E(0, 1, 62, 7, "#1e2f55", e=' opacity=".18"') + aerial(-40, -9) + aerial(40, 9)
           + SH(P("M-48 -36H48L56 -22H-56Z", v("#8796ae", "#596781")) + R(-56, -23, 112, 21, v(*DARK), 7))
           + R(-44, -3, 12, 4, "#141b29", 2) + R(32, -3, 12, 4, "#141b29", 2) + L("M-30 -30H30", "#3b4a63", 2.5))
    art += "".join(C(-36 + i * 18, -12.5, 9, halo("#7cf29a", .8)) + C(-36 + i * 18, -12.5, 3.6, "#7cf29a") for i in range(5))
    return G(x, y, s, art)


def waves(x, y, s=1, col="#2360d8"):
    """Radio waves travelling sideways, centred on x, y."""
    return G(x, y, s, "".join(L(f"M{dx - 7} {-r}Q{dx + 13} 0 {dx - 7} {r}", col, 4.5) for dx, r in ((-20, 12), (0, 19), (20, 26))))


def building(x, y):
    """The provider's building; x is the middle, y the foot."""
    out = E(x, y + 1, 58, 7, "#1e2f55", e=' opacity=".18"') + SH(R(x - 42, y - 118, 84, 118, h("#e9eef7", "#b9c5d8"), 5, "#64748b", 2)) + SH(R(x - 48, y - 128, 96, 14, v("#7a8cab", "#46566f"), 4))
    out += "".join(R(x - 31 + i * 23, y - 102 + k * 26, 16, 17, v("#a9dcff", "#5ba7e8"), 2, "#ffffff", 1.5) for i in range(3) for k in range(3))
    return out + R(x - 11, y - 26, 22, 26, v("#8a5a30", "#5e3b1c"), 2) + C(x + 5, y - 13, 2, "#ffd76a")


def globe(x, y, r):
    land = (P(f"M{x - r * .72} {y - r * .42}Q{x - r * .3} {y - r * .85} {x + r * .05} {y - r * .6}Q{x - r * .02} {y - r * .3} {x - r * .3} {y - r * .22}Q{x - r * .28} {y + r * .05} {x - r * .55} {y}Q{x - r * .8} {y - r * .1} {x - r * .72} {y - r * .42}Z", v("#8fd477", "#3f9446"))
            + P(f"M{x - r * .2} {y + r * .15}Q{x + r * .2} {y + r * .05} {x + r * .22} {y + r * .36}Q{x + r * .02} {y + r * .8} {x - r * .12} {y + r * .72}Q{x - r * .1} {y + r * .45} {x - r * .2} {y + r * .15}Z", v("#8fd477", "#3f9446"))
            + P(f"M{x + r * .3} {y - r * .5}Q{x + r * .75} {y - r * .55} {x + r * .86} {y - r * .1}Q{x + r * .55} {y + r * .05} {x + r * .42} {y - r * .2}Z", v("#8fd477", "#3f9446")))
    grid = E(x, y, r * .45, r, "none", "#ffffff", 1.6, ' opacity=".45"') + L(f"M{x - r} {y}H{x + r}M{x - r * .86} {y - r * .5}H{x + r * .86}M{x - r * .86} {y + r * .5}H{x + r * .86}", "#ffffff", 1.6, ' opacity=".45"')
    return E(x, y + r + 8, r * .8, 6, "#1e2f55", e=' opacity=".18"') + SH(C(x, y, r, rad("#cfeaff", "#4f9fe8", "#1f5f9f"))) + land + grid + C(x, y, r, "none", "#1c4f86", 2)


def envelope(x, y, w=80, rot=0):
    hh = w * .66
    return G(x, y, 1, SH(R(-w / 2, -hh / 2, w, hh, v("#ffffff", "#e8eef8"), 5, "#8c99ad", 2)) + L(f"M{-w / 2 + 3} {hh / 2 - 3}L{-w * .1} {-hh * .02}M{w / 2 - 3} {hh / 2 - 3}L{w * .1} {-hh * .02}", "#b6c2d4", 2)
             + L(f"M{-w / 2 + 2} {-hh / 2 + 3}L0 {hh * .1}L{w / 2 - 2} {-hh / 2 + 3}", "#64748b", 2.5), rot)


def path_to_the_internet():
    s = Sheet("A PC linked by Wi-Fi to a router, then to an internet provider and the internet", "blue", (640, 290))
    for a, b in ((314, 372), (464, 508)):
        s.add(L(f"M{a} 200H{b}", "#2a364b", 7))
    s.add(laptop_open(82, 212, 124), router(258, 214), building(420, 214), globe(560, 160, 52))
    s.add(waves(175, 170), tag(175, 100, "Wi-Fi", 24, 92, "blue"))
    for x, name in ((82, "Your PC"), (258, "Router"), (420, "Provider"), (562, "Internet")):
        s.add(T(x, 260, name, 25))
    return s


def browser_parts():
    s = Sheet("A browser window with Back, Refresh, the address bar, a favourite star and a link labelled", "grey")
    s.add(SH(R(20, 92, 600, 316, "#ffffff", 14)), P("M20 154V106Q20 92 34 92H606Q620 92 620 106V154Z", v("#e8eef8", "#cfd9ea")))
    # toolbar: back, refresh, address box, favourite star
    s.add(L("M72 123H48M58 112L47 123L58 134", INK, 4), L("M124 116A12 12 0 1 0 126 127", INK, 4), P("M128 108V121H115Z", INK))
    s.add(R(154, 104, 388, 38, "#ffffff", 19, "#8c99ad", 2), T(178, 131, "greenlane.example", 23, False, INK, "start"))
    s.add(P("M578 107L583 118L595 119.5L586 128L588.5 140L578 134L567.5 140L570 128L561 119.5L573 118Z", v("#ffe27a", "#f5a90b"), "#a86a06", 2))
    # the garden page
    s.add(R(36, 168, 568, 226, v("#dff1ff", "#f4fbff"), 8), C(548, 206, 22, "#ffdc5e"), E(130, 214, 36, 13, "#ffffff"), E(160, 206, 26, 15, "#ffffff"))
    s.add(P("M36 306Q170 262 320 298Q470 260 604 292V394H36Z", v("#9bdd84", "#4ea84f")))
    for x, col in ((372, "#e4572e"), (424, "#f5a90b"), (476, "#be2a72"), (528, "#6d35d9")):
        s.add(L(f"M{x} 332V276", "#2f7d3c", 4), E(x + 10, 308, 11, 5, "#2f9348"), "".join(C(x + dx, 272 + dy, 10, col) for dx, dy in ((0, -11), (11, -3), (7, 10), (-7, 10), (-11, -3))), C(x, 272, 7, "#ffe27a"))
    s.add(SH(R(350, 326, 204, 30, v("#b0763f", "#7a4a22"), 5)))
    s.add(R(58, 334, 180, 44, "#ffffff", 9), T(76, 364, "Open day", 27, True, LINK, "start"), L("M76 372H198", LINK, 3))
    # labels, each on a short straight line
    for text, tx, ty, w, x1, y1, x2, y2 in (("Back", 58, 46, 86, 60, 66, 60, 108), ("Refresh", 170, 46, 118, 150, 66, 126, 106), ("Address bar", 356, 46, 168, 356, 66, 356, 104),
                                             ("Favourite", 558, 46, 136, 578, 66, 578, 106), ("Link", 148, 444, 88, 148, 424, 148, 376)):
        s.add(L(f"M{x1} {y1}L{x2} {y2}", "#ffffff", 7), L(f"M{x1} {y1}L{x2} {y2}", INK, 2.8), C(x2, y2, 4.5, INK, "#ffffff", 1.5), tag(tx, ty, text, 24, w, "blue", True, 44))
    return s


def results_page():
    s = Sheet("A page of search results with the first one marked Sponsored and two others below", "grey")
    s.add(SH(R(14, 16, 424, 448, "#ffffff", 14)), P("M14 62V30Q14 16 28 16H424Q438 16 438 30V62Z", v("#e8eef8", "#cfd9ea")))
    s.add("".join(C(38 + i * 20, 39, 6, "#97a5bb") for i in range(3)))
    s.add(SH(R(34, 78, 384, 50, "#ffffff", 25, "#8c99ad", 2)), T(62, 112, "bus times", 27, False, INK, "start"), C(384, 100, 10, "none", LINK, 4), L("M391 108l9 10", LINK, 4.5))
    result = lambda x, y: R(x, y, 250, 18, v("#4f86e8", "#2360d8"), 6) + lines(x + 4, y + 38, (330, 270), 22, "#c3ccda", 9)
    s.add(R(28, 144, 396, 118, "#fffaf0", 12, "#b45309", 3), R(44, 155, 134, 30, "#fff1cc", 7, "#b45309", 1.5), T(111, 177, "Sponsored", 22, True, "#85390a"))
    s.add(R(44, 194, 250, 18, v("#4f86e8", "#2360d8"), 6), lines(48, 229, (330, 270), 19, "#c3ccda", 8))
    s.add(result(44, 284), result(44, 372))
    s.add(L("M450 203H430", "#b45309", 3), C(426, 203, 5, "#b45309"), tag(540, 203, "An advert", 24, 180, "amber", True, 46))
    s.add(L("M426 284H442V436H426M442 360H450", "#2360d8", 3.5), tag(540, 360, "Other results", 24, 180, "blue", True, 46))
    return s


def question_card(x, y, tone, art, words):
    t = TONES[tone]
    return SH(C(x, y, 98, v("#ffffff", t[1]), t[2], 4)) + art + T(x, y + 56, words, 23, True, t[3])


def four_questions():
    s = Sheet("Four questions around a web page: who wrote it, when, why and who agrees", "grey")
    # the sheet with a web page sketch
    s.add(SH(R(230, 112, 180, 256, "#ffffff", 10, "#b6c2d4", 2)), R(244, 128, 152, 22, "#cfd9ea", 6), C(256, 139, 4, "#64748b"), R(268, 133, 116, 12, "#ffffff", 6))
    s.add(R(244, 162, 152, 74, v("#cfeaff", "#eef8ff"), 6), C(372, 180, 10, "#ffdc5e"), P("M244 236V214Q284 188 326 214Q364 200 396 214V236Z", v("#8fd477", "#4ea84f")))
    s.add(lines(248, 254, (144, 130, 144, 100), 20, "#b6c2d4", 7), lines(248, 338, (90,), 1, LINK, 7))
    # magnifying glass over it
    s.add(L("M352 292L392 340", "#5b3a1e", 20), L("M352 292L392 340", "#a8713d", 12), SH(C(322, 256, 48, "#dff2ff", "#51607a", 10, ' fill-opacity=".55"')), L("M296 238Q308 220 330 220", "#ffffff", 6),
          lines(298, 254, (48, 40), 18, "#51607a", 8))
    person = lambda x, y: C(x, y - 36, 19, rad(*SKINS["d"])) + P(f"M{x - 20} {y - 40}Q{x - 18} {y - 62} {x} {y - 58}Q{x + 20} {y - 60} {x + 20} {y - 40}Q{x} {y - 52} {x - 20} {y - 40}Z", v(*HAIR["brown"])) + P(f"M{x - 34} {y + 24}Q{x - 34} {y - 14} {x} {y - 14}Q{x + 34} {y - 14} {x + 34} {y + 24}Z", v("#4f86e8", "#1c5cb0"))
    def calendar(x, y):
        out = SH(R(x - 36, y - 52, 72, 70, "#ffffff", 9, "#64748b", 2.5)) + P(f"M{x - 36} {y - 32}V{y - 43}Q{x - 36} {y - 52} {x - 27} {y - 52}H{x + 27}Q{x + 36} {y - 52} {x + 36} {y - 43}V{y - 32}Z", "#e4572e")
        out += R(x - 22, y - 60, 7, 17, "#475569", 3.5) + R(x + 15, y - 60, 7, 17, "#475569", 3.5)
        return out + "".join(R(x - 27 + i * 15, y - 23 + k * 13, 9, 8, "#2360d8" if (i, k) == (2, 1) else "#c3ccda", 2) for i in range(4) for k in range(3))
    def why(x, y):
        return (SH(C(x, y - 20, 39, rad("#e4d8ff", "#8b5cf6", "#5b21b6"))) + L(f"M{x - 13} {y - 32}C{x - 12} {y - 50} {x + 16} {y - 50} {x + 15} {y - 32}C{x + 14} {y - 20} {x} {y - 20} {x} {y - 9}", "#ffffff", 8)
                + C(x, y + 6, 5.5, "#ffffff"))
    def pages(x, y):
        page = lambda px, py, rot: G(px, py, 1, SH(R(-24, -32, 48, 64, "#ffffff", 5, "#64748b", 2)) + lines(-15, -18, (30, 24, 30, 18), 12, "#8c99ad", 4.5), rot)
        return page(x - 24, y - 20, -9) + page(x + 24, y - 18, 9)
    for x, y, tone, art, words in ((108, 116, "blue", person, "Who wrote it?"), (532, 116, "amber", calendar, "When?"), (108, 364, "purple", why, "Why?"), (532, 364, "green", pages, "Who agrees?")):
        s.add(question_card(x, y, tone, art(x, y), words))
    return s


def paper_clip(x, y, s=1, rot=0):
    d_ = "M-11 -20V30A14 14 0 0 0 17 30V-30A11 11 0 0 0 -5 -30V24A6 6 0 0 0 7 24V-18"
    return G(x, y, s, L(d_, "#475569", 6) + L(d_, "#dbe2ec", 2), rot)


def parts_of_an_email():
    s = Sheet("An email with To, Cc, Subject, a message, an attachment and a Send button", "blue")
    s.add(SH(R(30, 14, 580, 352, "#ffffff", 14)), P("M30 48V28Q30 14 44 14H596Q610 14 610 28V48Z", v("#e8eef8", "#cfd9ea")))
    s.add("".join(C(54 + i * 20, 31, 6, "#97a5bb") for i in range(3)))
    for y, name, val in ((62, "To", "ivan@greenlane.example"), (116, "Cc", ""), (170, "Subject", "Beans")):
        s.add(T(52, y + 29, name, 24, True, INK, "start"), R(160, y, 428, 42, "#f8fafd", 8, "#8c99ad", 2))
        if val:
            s.add(T(176, y + 29, val, 24, False, INK, "start"))
    s.add(R(52, 226, 536, 122, "#f8fafd", 8, "#8c99ad", 2), lines(74, 256, (440, 476, 300), 31, "#b6c2d4", 9))
    # attachment: a paper clip beside a small sheet
    s.add(paper_clip(66, 416, 1.08, 18))
    s.add(SH(P("M98 382H142L158 398V462H98Z", "#ffffff", "#64748b", 2)), P("M142 382V398H158Z", "#cfd9ea", "#64748b", 2), lines(110, 408, (36, 36, 28), 14, "#8c99ad", 5), R(110, 446, 36, 8, "#2f9348", 3))
    s.add(T(174, 431, "Attachment", 25, True, INK, "start"))
    s.add(SH(R(446, 396, 164, 56, v("#3a7be8", "#17409c"), 14)), P("M470 412L500 424L470 436L476 424Z", "#ffffff"), T(554, 433, "Send", 27, True, "#ffffff"))
    return s


def uk_socket(x, y):
    """A UK wall socket from the front, centred."""
    out = SH(R(x - 56, y - 52, 112, 104, v("#ffffff", "#e3e9f2"), 10, "#8c99ad", 2))
    out += R(x - 34, y - 42, 22, 16, v("#e3e9f2", "#aab6c9"), 3, "#64748b", 1.5) + R(x - 31, y - 41, 16, 5, "#ef4444", 1.5)
    return out + R(x - 5, y - 16, 10, 22, "#2a364b", 2) + R(x - 30, y + 18, 20, 10, "#2a364b", 2) + R(x + 10, y + 18, 20, 10, "#2a364b", 2)


def uk_plug(x, y):
    """A UK plug seen from the side that carries its three pins."""
    cable = f"M{x} {y + 40}C{x} {y + 62} {x + 30} {y + 50} {x + 52} {y + 66}"
    out = L(cable, "#2a364b", 13) + L(cable, "#8391a8", 3, ' opacity=".6"')
    out += SH(P(f"M{x - 25} {y - 48}H{x + 25}Q{x + 34} {y - 48} {x + 38} {y - 38}L{x + 50} {y + 20}Q{x + 54} {y + 44} {x + 30} {y + 44}H{x - 30}Q{x - 54} {y + 44} {x - 50} {y + 20}L{x - 38} {y - 38}Q{x - 34} {y - 48} {x - 25} {y - 48}Z", v("#ffffff", "#c3ccda"), "#64748b", 2.5))
    brass = v("#ffe9a0", "#e0a92c", "#a8700f")
    return out + SH(R(x - 6, y - 36, 12, 27, brass, 2, "#8a5a10", 1.5)) + SH(R(x - 33, y + 6, 24, 12, brass, 2, "#8a5a10", 1.5)) + SH(R(x + 9, y + 6, 24, 12, brass, 2, "#8a5a10", 1.5))


def router_restart():
    s = Sheet("Three steps: unplug the router, wait 30 seconds, then plug it in again", "grey", (640, 380))
    for i, (tone, words) in enumerate((("blue", ("1 Unplug",)), ("amber", ("2 Wait 30", "seconds")), ("green", ("3 Plug in",)))):
        x = 10 + i * 210
        s.add(panel(x, 12, 200, 310, tone, 22))
        for k, word in enumerate(words):
            s.add(T(x + 100, 276 + k * 29 + (14 if len(words) == 1 else 0), word, 25, True, TONES[tone][3]))
    s.add(uk_socket(110, 74), uk_plug(104, 184), L("M54 150V126M154 150V126", "#2360d8", 4, ' stroke-dasharray="2 9"'))
    # the clock: half a minute marked
    s.add(SH(C(320, 136, 80, v(*METAL), "#64748b", 3)), C(320, 136, 66, "#ffffff"), P("M320 136V70A66 66 0 0 1 320 202Z", "#ffd76a"))
    s.add("".join(L("M0 -62V-52", "#475569", 4, f' transform="translate(320 136) rotate({a})"') for a in range(0, 360, 30)))
    s.add(L("M320 136V166", INK, 7), L("M320 136V194", "#c92a2a", 4), C(320, 136, 8, INK))
    s.add(router(530, 186, 1.35), L("M586 176C612 176 606 214 588 224S548 232 540 250", "#2a364b", 7))
    s.add(T(320, 360, "Then wait a little", 26))
    return s


def sunflower(x, y, r):
    petals = "".join(E(0, -r * .68, r * .2, r * .38, v("#ffe05a", "#f5a90b"), e=f' transform="rotate({a})"') for a in range(0, 360, 30))
    return G(x, y, 1, petals + C(0, 0, r * .46, rad("#a8713d", "#6b4322", "#4a2c12")))


def section():
    s = Sheet("A laptop in a garden shed showing a sunflower page, linked by Wi-Fi to a router on a shelf, with an email envelope by the window", "blue", (480, 340))
    s.add(planks(0, 0, 480, 340), window(160, 24, 120, 98))
    s.add(SH(R(346, 120, 122, 11, v("#c08a55", "#8a5a30"), 3)), R(362, 131, 9, 22, "#8a5a30", 2), R(442, 131, 9, 22, "#8a5a30", 2))
    s.add(router(408, 119, .9))
    s.add(envelope(92, 62, 76, -10), L("M22 72h22M26 88h16", "#ffffff", 5))
    s.add(desk_front(20, 270, 440, 18, 52))
    page = R(84, 137, 148, 84, "#ffffff", 3) + R(84, 137, 148, 12, "#cfd9ea") + L("M134 221V188", "#2f7d3c", 5) + E(146, 204, 13, 6, "#2f9348") + sunflower(134, 182, 27) + lines(176, 166, (44, 36, 44, 30), 13, "#b6c2d4", 5)
    s.add(laptop_open(158, 270, 190, page))
    s.add(G(308, 144, 1, waves(0, 0, 1.15), -28))
    s.add(pot_plant(414, 270, 1.05))
    return s


LESSON = {"path-to-the-internet.svg": path_to_the_internet, "browser-parts.svg": browser_parts, "results-page.svg": results_page, "four-questions.svg": four_questions,
          "parts-of-an-email.svg": parts_of_an_email, "router-restart.svg": router_restart}
