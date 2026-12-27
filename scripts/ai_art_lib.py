"""The drawing library of the AI course pictures (images/ai-course/*.svg): shading, shadows, people, Nibble, props and layouts.
All our own artwork, no brand names or logos. make_ai_diagrams.py and make_ai_diagrams_s2.py to _s10.py use it.
Every drawing is a string of SVG centred on 0,0 unless its comment says otherwise; put it in place with G(x, y, scale, art).
v(), d() and rad() make gradients; a Sheet keeps only the gradients its picture uses."""
import hashlib
import math
import pathlib
import random
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "ai-course"
INK, SOFT, W, H = "#16213a", "#475569", 480, 340
# tone: pale top, pale bottom, strong, dark (white text is readable on strong and on dark)
TONES = {"blue": ("#eef5ff", "#cfe1ff", "#2360d8", "#17409c"), "green": ("#edfcf2", "#c5f0d3", "#15803d", "#0f5c2c"), "amber": ("#fff8e6", "#ffe3a6", "#b45309", "#85390a"),
         "red": ("#fff0f0", "#ffcfcf", "#c92a2a", "#8f1919"), "purple": ("#f5f0ff", "#ddd0ff", "#6d35d9", "#4a1fa3"), "teal": ("#eafbfa", "#bfeeea", "#0f766e", "#0b544f"),
         "grey": ("#f6f8fb", "#dbe2ec", "#51607a", "#334155"), "pink": ("#fff0f7", "#ffcfe5", "#be2a72", "#8a1a50")}
DEFS = {}


# ---------- Colour and basic shapes ----------
def _grad(kind, attrs, stops):
    key = "g" + hashlib.md5((kind + attrs + repr(stops)).encode()).hexdigest()[:6]
    n = max(1, len(stops) - 1)
    DEFS[key] = f'<{kind}Gradient id="{key}" {attrs}>' + "".join(
        f'<stop offset="{i / n:.2g}" stop-color="{s[0] if isinstance(s, tuple) else s}"' + (f' stop-opacity="{s[1]}"' if isinstance(s, tuple) else "") + "/>" for i, s in enumerate(stops)) + f"</{kind}Gradient>"
    return f"url(#{key})"
def v(*stops): return _grad("linear", 'x1="0" y1="0" x2="0" y2="1"', stops)       # top to bottom
def d(*stops): return _grad("linear", 'x1="0" y1="0" x2="1" y2="1"', stops)       # corner to corner
def h(*stops): return _grad("linear", 'x1="0" y1="0" x2="1" y2="0"', stops)       # left to right
def rad(*stops): return _grad("radial", 'cx=".38" cy=".3" r=".8"', stops)         # a ball lit from the top left
def halo(col, o=.8): return _grad("radial", 'cx=".5" cy=".5" r=".5"', ((col, o), (col, 0)))
def _n(x): return f"{x:.1f}".rstrip("0").rstrip(".") if isinstance(x, float) else str(x)
def _st(s, sw): return f' stroke="{s}" stroke-width="{_n(sw)}"' if s else ""
def R(x, y, w, hh, f, r=0, s=None, sw=2, e=""): return f'<rect x="{_n(x)}" y="{_n(y)}" width="{_n(w)}" height="{_n(hh)}" rx="{_n(r)}" fill="{f}"{_st(s, sw)}{e}/>'
def C(x, y, r, f, s=None, sw=2, e=""): return f'<circle cx="{_n(x)}" cy="{_n(y)}" r="{_n(r)}" fill="{f}"{_st(s, sw)}{e}/>'
def E(x, y, rx, ry, f, s=None, sw=2, e=""): return f'<ellipse cx="{_n(x)}" cy="{_n(y)}" rx="{_n(rx)}" ry="{_n(ry)}" fill="{f}"{_st(s, sw)}{e}/>'
def P(dd, f="none", s=None, sw=2, e=""): return f'<path d="{dd}" fill="{f}"{_st(s, sw)}' + (' stroke-linecap="round" stroke-linejoin="round"' if s else "") + f"{e}/>"
def L(dd, s=INK, sw=3, e=""): return P(dd, "none", s, sw, e)
def esc(s): return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def T(x, y, t, size=20, bold=True, fill=INK, a="middle", mono=False):
    return (f'<text x="{_n(x)}" y="{_n(y)}" font-size="{size}" text-anchor="{a}" fill="{fill}"' + (' font-weight="700"' if bold else "")
            + (" font-family=\"Consolas, 'DejaVu Sans Mono', monospace\" xml:space=\"preserve\"" if mono else "") + f">{esc(t)}</text>")
def G(x, y, s, art, rot=0): return f'<g transform="translate({_n(x)} {_n(y)})' + (f" rotate({rot})" if rot else "") + (f" scale({s})" if s != 1 else "") + f'">{art}</g>'
def SH(art): return f'<g filter="url(#sh)">{art}</g>'        # soft shadow
def O(o, art): return f'<g opacity="{o}">{art}</g>'
def clip(name, shape, art): name = "c" + hashlib.md5(shape.encode()).hexdigest()[:6]; DEFS[name] = f'<clipPath id="{name}">{shape}</clipPath>'; return f'<g clip-path="url(#{name})">{art}</g>'
def tw(t, size, bold=True): return sum(.3 if c in "il.,:;'!| jft1" else .85 if c in "mwMW" else .7 if c.isupper() else .56 for c in t) * size * (1.03 if bold else .97)


class Sheet:
    """One picture. bg: a tone name, or two colours."""

    def __init__(self, title, bg="grey", size=(640, 480)):
        self.title, self.size, self.parts = title, size, []
        w, hh = size
        c = TONES[bg][:2] if isinstance(bg, str) else bg
        self.add(R(0, 0, w, hh, v("#ffffff", c[0], c[1]), 18))

    def add(self, *art):
        self.parts += art
        return self

    def save(self, name):
        body = clip("", R(0, 0, *self.size, "#fff", 18), "\n".join(self.parts))   # nothing sticks out of the rounded corners
        used, todo = {}, body
        for _ in range(3):   # a clip path can use nothing else, but keep it safe
            for k in re.findall(r"url\(#(\w+)\)", todo):
                if k in DEFS:
                    used[k] = DEFS[k]
            todo = "".join(used.values())
        w, hh = self.size
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {hh}" width="{w}" height="{hh}" font-family="Arial, Helvetica, sans-serif">\n<title>{esc(self.title)}</title>\n'
            '<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#1e2f55" flood-opacity=".22"/></filter>'
            + "".join(used[k] for k in sorted(used)) + f"</defs>\n{body}\n</svg>\n", encoding="utf-8")


# ---------- Layout pieces ----------
def panel(x, y, w, hh, tone="blue", r=20):   # top left at x, y
    t = TONES[tone]
    return SH(R(x, y, w, hh, v(t[0], t[1]), r)) + R(x + 1.5, y + 1.5, w - 3, hh - 3, "none", r - 1.5, "#ffffff", 3)
def card(x, y, w, hh, r=14, f="#ffffff"): return SH(R(x, y, w, hh, f, r))
def pill(x, y, t, tone="blue", size=20, w=None, hh=None):   # white words on a strong colour, centred on x, y
    c = TONES[tone]; w = w or tw(t, size) + size * 1.7; hh = hh or size * 1.75
    return SH(R(x - w / 2, y - hh / 2, w, hh, v(c[2], c[3]), hh / 2)) + T(x, y + size * .35, t, size, True, "#ffffff")
def tag(x, y, t, size=19, w=None, tone=None, bold=True, hh=None):   # dark words on white, centred on x, y
    w = w or tw(t, size, bold) + size * 1.4; hh = hh or size * 1.8
    return SH(R(x - w / 2, y - hh / 2, w, hh, "#ffffff", 10, TONES[tone][2] if tone else None, 2.5)) + T(x, y + size * .35, t, size, bold)
def num(x, y, n, tone="blue", r=20): c = TONES[tone]; return SH(C(x, y, r, v(c[2], c[3]), "#ffffff", 3)) + T(x, y + r * .4, n, round(r * 1.15), True, "#ffffff")
def disc(x, y, r, tone, art, s=1): c = TONES[tone]; return SH(C(x, y, r, v("#ffffff", c[1]), c[2], 4)) + G(x, y, s, art)
def head_at(x, y, a, tone, s=1): return G(x, y, s, P("M4 0L-20 -15Q-14 0 -20 15Z", TONES[tone][2]), _n(float(a)))
def arrow(x1, y1, x2, y2, tone="grey", sw=8, dash=False):   # a straight arrow with a solid head
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - 15 * math.cos(a), y2 - 15 * math.sin(a)
    return L(f"M{x1:.0f} {y1:.0f}L{bx:.1f} {by:.1f}", TONES[tone][2], sw, ' stroke-dasharray="2 14"' if dash else "") + head_at(x2, y2, math.degrees(a), tone, sw / 8 if sw > 8 else 1)
def arc(cx, cy, rx, ry, a0, a1, tone="grey", sw=8):   # an arrow round an oval, clockwise, degrees from the top
    pt = lambda a: (cx + rx * math.sin(math.radians(a)), cy - ry * math.cos(math.radians(a)))
    (x0, y0), (x1, y1), (x2, y2) = pt(a0), pt(a1), pt(a1 - 5)
    (bx, by) = pt(a1 - 4)
    return L(f"M{x0:.1f} {y0:.1f}A{rx} {ry} 0 0 1 {bx:.1f} {by:.1f}", TONES[tone][2], sw) + head_at(x1, y1, math.degrees(math.atan2(y1 - y2, x1 - x2)), tone)
def bubble(x, y, w, hh, lines, tail="left", tone=None, size=20, bold=False, f="#ffffff"):   # speech bubble, top left at x, y. tail: left, right, down, none
    c = TONES[tone][2] if tone else None
    t = {"left": f"M{x + 14} {y + hh - 26}L{x - 16} {y + hh - 4}L{x + 26} {y + hh - 6}Z", "right": f"M{x + w - 14} {y + hh - 26}L{x + w + 16} {y + hh - 4}L{x + w - 26} {y + hh - 6}Z",
         "down": f"M{x + w * .4} {y + hh - 4}L{x + w * .5} {y + hh + 20}L{x + w * .6} {y + hh - 4}Z", "none": ""}[tail]
    y0 = y + hh / 2 - (len(lines) - 1) * size * .62 + size * .35
    return SH(P(t, f) + R(x, y, w, hh, f, 16)) + (R(x, y, w, hh, "none", 16, c, 2.5) if c and tail == "none" else "") + "".join(T(x + w / 2, y0 + i * size * 1.24, s, size, bold) for i, s in enumerate(lines))
def lines(x, y, widths, gap=14, col="#b6c2d4", sw=6): return "".join(L(f"M{_n(x)} {_n(y + i * gap)}h{_n(w)}", col, sw) for i, w in enumerate(widths))
def floor(x, y, w): return E(x, y, w, w * .12, "#1e2f55", e=' opacity=".13"')
def spark(x, y, s=1, col="#ffc93c"): return G(x, y, s, P("M0 -14Q2 -2 14 0Q2 2 0 14Q-2 2 -14 0Q-2 -2 0 -14Z", col))
def ring(sheet, stops, rx=205, ry=158, cx=320, cy=240, r=50, centre="", size=19):
    """Steps in a loop. stops: (art, scale, label, tone). Each has its number, a picture disc and a name under it."""
    n = len(stops); step = 360 / n; gap = math.degrees((r + 16) / ((rx + ry) / 2))
    for i in range(n):
        at, to = i * step, (i + 1) * step   # the name under each disc needs more room where the arrow leaves or arrives from below
        sheet.add(arc(cx, cy, rx, ry, at + gap + (14 if 50 < at < 130 else 6), to - gap - (12 if 200 < to < 310 else 0) - (10 if 140 < to < 181 else 0), stops[(i + 1) % n][3]))
    sheet.add(centre)
    for i, (art, s, label, tone) in enumerate(stops):
        a = math.radians(i * step); x, y = cx + rx * math.sin(a), cy - ry * math.cos(a)
        sheet.add(disc(x, y, r, tone, art, s), num(x - r * .78, y - r * .7, i + 1, tone, 17), pill(x, y + r + 2, label, tone, size))
def rows(sheet, items, y0=22, hh=None, gap=14, x=30, w=580):
    """Numbered steps down the page. items: (art, scale, heading, words, tone)."""
    n = len(items); hh = hh or (480 - y0 * 2 - gap * (n - 1)) / n
    for i, (art, s, head, words, tone) in enumerate(items):
        y = y0 + i * (hh + gap); m = y + hh / 2
        sheet.add(panel(x, y, w, hh, tone, 22), num(x + 34, m, i + 1, tone, 20), disc(x + 112, m, min(46, hh * .43), tone, art, s),
                  T(x + 178, m - 5, head, 25, True, TONES[tone][3], "start"), T(x + 178, m + 25, words, 20, False, INK, "start"))
    for i in range(n - 1):
        y = y0 + (i + 1) * (hh + gap) - gap
        sheet.add(P(f"M{x + 18} {_n(y - 7)}h32l-16 {_n(gap + 10)}Z", TONES[items[i][4]][2], "#ffffff", 2))


# ---------- Nibble and people ----------
def nibble(mood="happy", extra=""):   # about 100 x 104. moods: happy, think, oops, wow
    eyes = {"happy": R(-22, -24, 13, 24, "#fff", 6.5) + R(9, -24, 13, 24, "#fff", 6.5), "think": R(-19, -30, 13, 22, "#fff", 6.5) + R(12, -30, 13, 22, "#fff", 6.5),
            "oops": R(-22, -20, 13, 18, "#fff", 6.5) + R(9, -20, 13, 18, "#fff", 6.5) + L("M-25 -29L-10 -33M25 -29L10 -33", "#fff", 3.5), "wow": C(-16, -13, 10, "#fff") + C(16, -13, 10, "#fff") + C(-14, -12, 4, "#17325c") + C(18, -12, 4, "#17325c")}[mood]
    mouth = {"happy": L("M-10 10Q0 19 10 10", "#fff", 4), "think": L("M-6 13L8 10", "#fff", 4), "oops": L("M-9 15Q0 7 9 15", "#fff", 4), "wow": E(0, 13, 6, 7, "#fff")}[mood]
    body = "M-32 -46H32Q48 -46 48 -30V16Q48 32 32 32H-6L-28 52V32H-32Q-48 32 -48 16V-30Q-48 -46 -32 -46Z"
    return SH(L("M0 -46V-58", "#2a5791", 5) + C(0, -61, 6.5, rad("#ffe08a", "#f59e0b")) + P(body, v("#6ba3ea", "#3d73bd", "#244f8c"), "#1d4279", 2.5)) + P("M-32 -42H32Q44 -42 44 -30V-20Q0 -8 -44 -20V-30Q-44 -42 -32 -42Z", "#ffffff", e=' opacity=".2"') + eyes + mouth + C(-31, 6, 6, "#ff9db5", e=' opacity=".55"') + C(31, 6, 6, "#ff9db5", e=' opacity=".55"') + extra
SKINS = {"a": ("#f6cfa8", "#dfa376"), "b": ("#c98d5e", "#a56a3e"), "c": ("#8c5a3a", "#6b4028"), "d": ("#eab98a", "#cc9160")}
HAIR = {"black": ("#3a2f38", "#17121a"), "brown": ("#7a4a28", "#4d2b14"), "grey": ("#c3c9d3", "#8c95a5"), "red": ("#c65b28", "#8f3b14"), "fair": ("#eac26a", "#c08e32")}
def bust(skin="a", hair="brown", style="short", top="#2a7de1", mood="smile", glasses=False):
    """Head and shoulders from the front: head on 0,0, about 130 wide, -48 to 100. styles: short, bun, long, curls, bald"""
    s0, s1 = SKINS[skin]; hc = v(*HAIR[hair]); dark = HAIR[hair][1]
    back = {"short": "", "bald": "", "bun": C(0, -46, 19, hc) + E(0, -6, 35, 38, hc), "long": P("M-37 -8Q-40 -46 0 -46Q40 -46 37 -8L42 48Q24 58 0 56Q-24 58 -42 48Z", hc),
            "curls": "".join(C(x, y, r, hc) for x, y, r in ((-27, -22, 19), (27, -22, 19), (-13, -38, 19), (13, -38, 19), (-33, 0, 14), (33, 0, 14)))}[style]
    fringe = {"short": P("M-33 -4Q-38 -44 -2 -45Q36 -46 33 -4Q29 -19 20 -25Q4 -17 -14 -24Q-28 -20 -33 -4Z", hc) + P("M-6 -43Q2 -54 12 -45Z", hc), "bald": P("M-32 -2Q-37 -22 -28 -28Q-28 -12 -32 -2ZM32 -2Q37 -22 28 -28Q28 -12 32 -2Z", hc),
              "bun": P("M-32 -4Q-36 -42 0 -42Q36 -42 32 -4Q28 -24 0 -27Q-28 -24 -32 -4Z", hc), "long": P("M-32 0Q-38 -42 0 -42Q38 -42 32 0Q26 -22 6 -28Q-14 -14 -32 0Z", hc),
              "curls": "".join(C(x, y, 10, hc) for x, y in ((-24, -24), (-10, -30), (6, -31), (21, -26)))}[style]
    mouth = {"smile": P("M-11 15Q0 27 11 15Q0 19 -11 15Z", "#ffffff", "#8a3b34", 2), "calm": L("M-8 18Q0 22 8 18", "#8a3b34", 3), "worry": L("M-8 21Q0 14 8 21", "#8a3b34", 3), "talk": E(0, 18, 7, 6, "#8a3b34")}[mood]
    brow = "M-19 -14Q-13 -18 -7 -15M19 -14Q13 -18 7 -15" if mood != "worry" else "M-19 -13Q-13 -16 -7 -19M19 -13Q13 -16 7 -19"
    eye = "".join(E(x, -5, 3.6, 4.6, INK) + C(x + 1.2, -6.8, 1.3, "#fff") for x in (-12, 12))
    return (back + P("M-66 100Q-66 54 -26 46Q0 58 26 46Q66 54 66 100Z", v(top, top)) + P("M-66 100Q-66 54 -26 46Q0 58 26 46Q66 54 66 100Z", v(("#ffffff", .22), ("#000000", .16)))
            + P("M-13 26H13V46Q0 60 -13 46Z", s1) + P("M-26 46Q0 72 26 46L18 42Q0 60 -18 42Z", "#ffffff", e=' opacity=".85"') + C(-31, 0, 7, s1) + C(31, 0, 7, s1)
            + E(0, 0, 30.5, 35, rad(s0, s0, s1)) + E(-18, 10, 6, 4, "#f0705a", e=' opacity=".28"') + E(18, 10, 6, 4, "#f0705a", e=' opacity=".28"') + fringe
            + L(brow, dark, 2.6) + eye + L("M0 -2Q-4 6 1 7", s1, 2.4) + mouth
            + (C(-12, -5, 10, "none", "#334155", 2.6) + C(12, -5, 10, "none", "#334155", 2.6) + L("M-2 -6Q0 -8 2 -6", "#334155", 2.6) if glasses else ""))
def boxed(person, w, hh, r=8, s=.8, dy=6, f=("#d8ecff", "#a9d2f7")): return R(-w / 2, -hh / 2, w, hh, v(*f), r) + clip("", R(-w / 2, -hh / 2, w, hh, "#fff", r), G(0, dy, s, person))   # head and shoulders cut to a box
def face(person, r=30, tone="blue"): c = TONES[tone]; return SH(C(0, 0, r, v("#ffffff", c[1]))) + clip("", C(0, 0, r, "#fff"), G(0, r * .16, r / 62, person)) + C(0, 0, r, "none", c[2], 3.5)   # the same in a circle
def imani(mood="smile"): return bust("c", "black", "bun", "#0f8a80", mood, True)
def theo(mood="smile"): return bust("d", "brown", "short", "#e8772e", mood)
def learner(mood="smile"): return bust("b", "black", "curls", "#7a4be0", mood)
def girl(mood="smile"): return bust("a", "red", "long", "#2a7de1", mood)
def peep(top="#2a7de1", skin="a", hair="brown"):   # a tiny person, 40 x 56
    return P("M-20 28Q-20 2 0 2Q20 2 20 28Z", v(top, top)) + P("M-20 28Q-20 2 0 2Q20 2 20 28Z", v(("#fff", .2), ("#000", .15))) + C(0, -11, 13, rad(*SKINS[skin])) + P("M-13.500 -11Q-14 -26 0 -26Q14 -26 13.500 -11Q6 -19 -13.500 -11Z", v(*HAIR[hair]))


# ---------- Devices ----------
def screen(w, hh, inside="", bg=("#ffffff", "#e8f0fc")):   # monitor face with a dark frame, no stand
    return SH(R(-w / 2, -hh / 2, w, hh, v("#3b4a63", "#1b2536"), 12)) + R(-w / 2 + 8, -hh / 2 + 8, w - 16, hh - 16, v(*bg), 5) + inside
def laptop(inside="", bg=("#ffffff", "#e3edfb")):   # screen area x -70 to 70, y -52 to 42
    return floor(0, 66, 104) + SH(R(-80, -62, 160, 114, v("#4a5b78", "#222e44"), 10) + P("M-98 52H98L108 64Q108 70 100 70H-100Q-108 70 -108 64Z", v("#dfe6f0", "#96a3b8"))) + R(-71, -53, 142, 96, v(*bg), 4) + inside + R(-18, 52, 36, 5, "#8391a8", 2.5)
def phone(inside="", w=96, hh=176, bg=("#ffffff", "#e3edfb")):
    return SH(R(-w / 2, -hh / 2, w, hh, v("#3b4a63", "#141c2b"), 16)) + R(-w / 2 + 6, -hh / 2 + 8, w - 12, hh - 16, v(*bg), 10) + inside + R(-14, -hh / 2 + 12, 28, 5, "#141c2b", 2.5)
def browser(x, y, w, hh, inside=""):   # top left at x, y; the page starts at y + 30
    return SH(R(x, y, w, hh, "#ffffff", 12)) + P(f"M{x} {y + 30}V{y + 12}Q{x} {y} {x + 12} {y}H{x + w - 12}Q{x + w} {y} {x + w} {y + 12}V{y + 30}Z", v("#5b6b86", "#3a475e")) + "".join(C(x + 18 + i * 17, y + 15, 5, c) for i, c in enumerate(("#ff6b61", "#ffc23c", "#3ecf63"))) + R(x + 76, y + 7, w - 96, 16, "#ffffff", 8, e=' opacity=".25"') + inside
def tv(inside="", w=190, hh=122): return floor(0, hh / 2 + 22, w * .36) + P(f"M-22 {hh / 2}H22L34 {hh / 2 + 20}H-34Z", v("#6d7b93", "#3a475e")) + screen(w, hh, inside)
def scene(w=84, hh=56, play=False, sky=("#8fd0ff", "#dff3ff")):   # a small landscape photo
    n = f"c{w}x{hh}"
    a = clip(n, R(-w / 2, -hh / 2, w, hh, "#fff", 6), R(-w / 2, -hh / 2, w, hh, v(*sky)) + C(w * .26, -hh * .2, hh * .14, "#ffd34d") + P(f"M{-w / 2} {hh / 2}L{-w * .18:.1f} {-hh * .12:.1f}L{w * .1:.1f} {hh / 2}Z", v("#7f93b8", "#5a6f96")) + P(f"M{-w * .1:.1f} {hh / 2}L{w * .2:.1f} {hh * .02:.1f}L{w * .5:.1f} {hh / 2}Z", v("#98a9ca", "#6d81a8")) + E(0, hh * .56, w * .7, hh * .26, v("#62c46f", "#2f9348")))
    return a + (C(0, 0, hh * .27, "#16213a", e=' opacity=".72"') + P(f"M{-hh * .08:.1f} {-hh * .13:.1f}L{hh * .15:.1f} 0L{-hh * .08:.1f} {hh * .13:.1f}Z", "#ffffff") if play else "")


# ---------- Props ----------
def envelope(tone="blue", w=92, hh=62):
    c = TONES[tone]; a, b = w / 2, hh / 2
    return SH(R(-a, -b, w, hh, v("#ffffff", c[1]), 8, c[2], 2.5)) + L(f"M{-a + 3} {b - 4}L-10 2M{a - 3} {b - 4}L10 2", c[2], 2) + P(f"M{-a + 2} {-b + 4}Q0 {b * 1.1:.0f} {a - 2} {-b + 4}Q{a - 4} {-b} {a - 8} {-b}H{-a + 8}Q{-a + 4} {-b} {-a + 2} {-b + 4}Z", v("#ffffff", c[0]), c[2], 2.5)
def bin_(): return SH(P("M-26 -22H26L21 32Q20 38 14 38H-14Q-20 38 -21 32Z", v("#f08080", "#b72a2a"), "#8f1919", 2.5) + R(-31, -32, 62, 11, v("#f49a9a", "#c93a3a"), 5, "#8f1919", 2.5) + L("M-9 -36H9", "#8f1919", 6)) + L("M-11 -10L-9 26M0 -10V26M11 -10L9 26", "#ffffff", 4, ' opacity=".8"')
def tray(): return SH(P("M-44 -8L-34 -30H34L44 -8V22Q44 28 38 28H-38Q-44 28 -44 22Z", v("#8fe0a8", "#2f9a55"), "#0f5c2c", 2.5)) + P("M-44 -8H-18Q-14 8 0 8Q14 8 18 -8H44V22Q44 28 38 28H-38Q-44 28 -44 22Z", v("#c5f0d3", "#5cc27f"), "#0f5c2c", 2.5)
def lock(tone="amber"): return SH(L("M-15 -8V-22A15 15 0 0 1 15 -22V-8", "#7a879c", 8) + R(-25, -10, 50, 42, v("#ffd76a", "#e09112") if tone == "amber" else v(*TONES[tone][1:3]), 8, "#9a5a06", 2.5)) + C(0, 7, 6, "#5b3504") + R(-2.5, 8, 5, 13, "#5b3504", 2)
def shield(art=""): return SH(P("M0 -66Q26 -50 54 -48Q58 18 0 62Q-58 18 -54 -48Q-26 -50 0 -66Z", v("#5b9bf0", "#1f55b5"), "#ffffff", 5)) + P("M0 -56V52Q-50 14 -46 -40Q-22 -42 0 -56Z", "#ffffff", e=' opacity=".18"') + art
def key(): return SH(C(-20, 0, 17, v("#ffd76a", "#dd8d10"), "#9a5a06", 2.5) + C(-24, 0, 6, "#ffffff", "#9a5a06", 2.5) + P("M-4 -5H36V13H28V5H20V11H12V5H-4Z", v("#ffd76a", "#dd8d10"), "#9a5a06", 2.5))
def house(): return SH(R(-26, -6, 52, 36, v("#fff1d6", "#f3cf94"), 2) + P("M-36 -2L0 -34L36 -2L30 4L0 -22L-30 4Z", v("#ea6a4a", "#b23a1f")) + R(-8, 8, 16, 22, v("#8a5a34", "#5f3a1c"), 2) + R(12, 4, 11, 11, "#9bd4ff", 1, "#ffffff", 2) + R(-23, 4, 11, 11, "#9bd4ff", 1, "#ffffff", 2)) + C(4, 20, 1.6, "#ffd76a")
def handset(): return SH(R(-15, -27, 30, 54, v("#3b4a63", "#141c2b"), 6)) + R(-11, -20, 22, 36, v("#d9ebff", "#8fc0ff"), 2) + C(0, 21, 2.6, "#8391a8")
def photo(art, w=70, hh=62, rot=0): return G(0, 0, 1, SH(R(-w / 2, -hh / 2, w, hh, "#ffffff", 4)) + R(-w / 2 + 5, -hh / 2 + 5, w - 10, hh - 17, v("#d8ecff", "#a9d2f7"), 2) + art, rot)
def cat(col=("#f7b267", "#d9822b")):   # face, about 60 wide
    return (P("M-25 -8L-24 -34L-6 -22ZM25 -8L24 -34L6 -22Z", v(*col)) + P("M-21 -14L-20 -27L-11 -20ZM21 -14L20 -27L11 -20Z", "#ffc9cf") + E(0, 0, 28, 24, rad(col[0], col[0], col[1])) + L("M-7 -22V-14M0 -23V-13M7 -22V-14", col[1], 3)
            + E(-11, -2, 5, 6.5, "#d9f7a8") + E(11, -2, 5, 6.5, "#d9f7a8") + E(-11, -2, 2, 6, INK) + E(11, -2, 2, 6, INK) + E(0, 11, 11, 8, "#fff3e2") + P("M-4 6H4L0 10.500Z", "#e0566c") + L("M0 11Q-4 16 -8 13M0 11Q4 16 8 13", INK, 1.8) + L("M-15 9L-32 6M-15 12L-31 15M15 9L32 6M15 12L31 15", "#7c5b3a", 1.6))
def dog(col=("#c99763", "#94602f")):
    return (E(0, 0, 25, 25, rad(col[0], col[0], col[1])) + P("M-20 -18Q-40 -18 -36 8Q-32 22 -22 12Q-18 -4 -14 -16ZM20 -18Q40 -18 36 8Q32 22 22 12Q18 -4 14 -16Z", v("#8a5a30", "#5f3a1c")) + E(0, 11, 15, 12, "#fff0dc") + C(-10, -4, 4, INK) + C(10, -4, 4, INK) + C(-9, -5.500, 1.4, "#fff") + C(11, -5.500, 1.4, "#fff")
            + E(0, 5, 6, 4.5, INK) + L("M0 9V14M0 14Q-5 19 -9 15M0 14Q5 19 9 15", INK, 2) + P("M-4 17Q0 28 4 17Z", "#ef7d92"))
def mouse(): return C(-19, -16, 14, v("#c4cddb", "#93a0b5")) + C(19, -16, 14, v("#c4cddb", "#93a0b5")) + C(-19, -16, 8, "#ffc9d6") + C(19, -16, 8, "#ffc9d6") + P("M-24 -4Q-22 -22 0 -22Q22 -22 24 -4Q20 16 0 24Q-20 16 -24 -4Z", rad("#d6dde8", "#c4cddb", "#93a0b5")) + C(-9, -4, 3.6, INK) + C(9, -4, 3.6, INK) + C(0, 20, 4.5, "#e0566c") + L("M-8 14L-26 10M-8 17L-25 20M8 14L26 10M8 17L25 20", "#64748b", 1.6)
def bee(): return SH(G(0, 0, 1, E(-6, -20, 11, 18, "#dff1ff", "#7fb2dc", 2) + E(12, -20, 11, 18, "#dff1ff", "#7fb2dc", 2), 0) + clip("bee", E(0, 4, 28, 18, "#fff"), E(0, 4, 28, 18, v("#ffd84d", "#f0a412")) + R(-10, -16, 9, 42, "#2a2320") + R(7, -16, 9, 42, "#2a2320")) + E(0, 4, 28, 18, "none", "#5b3b08", 2)) + C(-19, 1, 3, INK) + L("M-22 -12Q-28 -22 -34 -20M-17 -14Q-20 -26 -27 -27", INK, 2.4) + L("M-23 9Q-19 13 -15 10", INK, 2)
def moon(r=26): return C(0, 0, r * 1.5, halo("#fff2b8", .7)) + C(0, 0, r, rad("#fffbe6", "#f8e08e", "#d9b850")) + C(-r * .3, -r * .2, r * .2, "#e3c566") + C(r * .3, r * .25, r * .26, "#e3c566") + C(r * .15, -r * .5, r * .12, "#e3c566")
def owl():   # sitting, about 100 x 130
    return (P("M-36 -52L-30 -30M36 -52L30 -30", "none") + SH(P("M-42 -58Q-30 -48 0 -48Q30 -48 42 -58Q46 -30 42 6Q42 62 0 62Q-42 62 -42 6Q-46 -30 -42 -58Z", v("#b98250", "#7b4b22")) + P("M-42 -6Q-58 20 -36 52Q-26 30 -28 4ZM42 -6Q58 20 36 52Q26 30 28 4Z", v("#8d5a2c", "#5b3513"))) + E(0, 26, 25, 32, v("#ffe9c6", "#e9bd80")) + L("M-12 12q6 6 12 0q6 6 12 0M-16 26q8 7 16 0q8 7 16 0M-12 40q6 6 12 0q6 6 12 0", "#b98250", 2.6)
            + C(-18, -20, 19, v("#fff6e2", "#f4d6a4")) + C(18, -20, 19, v("#fff6e2", "#f4d6a4")) + C(-17, -20, 11.500, rad("#ffd34d", "#f0a412")) + C(17, -20, 11.500, rad("#ffd34d", "#f0a412")) + C(-16, -20, 6.500, INK) + C(16, -20, 6.500, INK) + C(-14, -22.500, 2.2, "#fff") + C(18, -22.500, 2.2, "#fff") + P("M-6 -11H6L0 3Z", v("#ffb02e", "#dd7a08")) + L("M-16 62v6M-9 62v6M9 62v6M16 62v6", "#dd7a08", 4.5))
def book(col="#2360d8", art=""): return SH(P("M-26 -34H20Q28 -34 28 -26V34H-20Q-28 34 -28 26V-32Q-28 -34 -26 -34Z", col) + P("M-28 26Q-28 18 -20 18H28V34H-20Q-28 34 -28 26Z", "#fffdf5") + P("M-20 18V-34H-24Q-28 -34 -28 -28V26Q-28 18 -20 18Z", "#000000", e=' opacity=".2"')) + (art or lines(-10, -20, (28, 20), 9, "#ffffff", 4))
def openbook(left="", right="", s0="#fffef9"): return SH(P("M0 -30Q-34 -46 -78 -36V40Q-34 30 0 46Q34 30 78 40V-36Q34 -46 0 -30Z", "#2f5fb0") + P("M0 -34Q-32 -48 -72 -40V34Q-32 26 0 42Z", h("#ffffff", "#e9e4d6")) + P("M0 -34Q32 -48 72 -40V34Q32 26 0 42Z", h("#ddd7c6", "#ffffff"))) + (left or L("M-60 -26Q-34 -32 -12 -22M-60 -12Q-34 -18 -12 -8M-60 2Q-34 -4 -12 6M-60 16Q-34 10 -20 18", "#a9b4c6", 4)) + (right or L("M60 -26Q34 -32 12 -22M60 -12Q34 -18 12 -8M60 2Q34 -4 12 6M44 13Q28 12 12 20", "#a9b4c6", 4))
def paper(widths=(46, 38, 44, 28), art="", w=68, hh=86): return SH(P(f"M{-w / 2} {-hh / 2 + 5}Q{-w / 2} {-hh / 2} {-w / 2 + 5} {-hh / 2}H{w / 2 - 18}L{w / 2} {-hh / 2 + 18}V{hh / 2 - 5}Q{w / 2} {hh / 2} {w / 2 - 5} {hh / 2}H{-w / 2 + 5}Q{-w / 2} {hh / 2} {-w / 2} {hh / 2 - 5}Z", v("#ffffff", "#eef2f8")) + P(f"M{w / 2 - 18} {-hh / 2}V{-hh / 2 + 18}H{w / 2}Z", "#c3cede")) + (art or lines(-w / 2 + 11, -hh / 2 + 28, widths, 14))
def magnifier(r=24, tone="blue"): return SH(L(f"M{r * .72:.1f} {r * .72:.1f}L{r * 1.7:.1f} {r * 1.7:.1f}", "#5f3a1c", r * .42) + L(f"M{r * .8:.1f} {r * .8:.1f}L{r * 1.65:.1f} {r * 1.65:.1f}", "#c98a4a", r * .22) + C(0, 0, r, "#e6f3ff", "#334155", r * .2, ' fill-opacity=".55"')) + L(f"M{-r * .6:.1f} {-r * .1:.1f}A{r * .62:.1f} {r * .62:.1f} 0 0 1 {-r * .05:.1f} {-r * .6:.1f}", "#ffffff", r * .16)
def pencil(): return SH(G(0, 0, 1, R(-34, -7, 50, 14, v("#ffd76a", "#ffc23c", "#e09112")) + P("M16 -7L34 0L16 7Z", "#ffe3bd") + P("M27.500 -2.500L34 0L27.500 2.500Z", INK) + R(-42, -7, 9, 14, "#f08aa0", 3) + R(-35, -7, 5, 14, "#b6c2d4"), 45))
def wrench(): return SH(G(0, 0, 1, P("M-7 -8V26Q-7 34 0 34Q7 34 7 26V-8Q20 -14 18 -30Q17 -36 13 -38V-24L0 -18L-13 -24V-38Q-17 -36 -18 -30Q-20 -14 -7 -8Z", v("#dfe6f0", "#7c8aa2"), "#475569", 2.5), 40))
def gear(r=26, col=("#a9b7cd", "#5b6b86")): return SH("".join(G(0, 0, 1, R(-r * .2, -r * 1.25, r * .4, r * .5, v(*col), 3), i * 45) for i in range(8)) + C(0, 0, r, v(*col)) + C(0, 0, r * .42, "#ffffff"))
def tick(r=20): return SH(C(0, 0, r, v("#3fc06b", "#15803d"), "#ffffff", 3)) + L(f"M{-r * .42:.1f} {r * .04:.1f}L{-r * .1:.1f} {r * .36:.1f}L{r * .45:.1f} {-r * .32:.1f}", "#ffffff", r * .24)
def cross(r=20): return SH(C(0, 0, r, v("#ef5b5b", "#b91c1c"), "#ffffff", 3)) + L(f"M{-r * .34:.1f} {-r * .34:.1f}L{r * .34:.1f} {r * .34:.1f}M{r * .34:.1f} {-r * .34:.1f}L{-r * .34:.1f} {r * .34:.1f}", "#ffffff", r * .24)
def star(r=30): pts = " ".join(f"{(r if i % 2 == 0 else r * .46) * math.sin(i * math.pi / 5):.1f},{-(r if i % 2 == 0 else r * .46) * math.cos(i * math.pi / 5):.1f}" for i in range(10)); return SH(f'<polygon points="{pts}" fill="{v("#ffe27a", "#f5a90b")}" stroke="#b86a04" stroke-width="2.5" stroke-linejoin="round"/>')
def clock(r=30, hour=10, mins=10): return SH(C(0, 0, r, v("#ffffff", "#e3eaf4"), "#334155", r * .14)) + "".join(G(0, 0, 1, R(-1.500, -r * .78, 3, r * .14, "#64748b"), a) for a in range(0, 360, 30)) + G(0, 0, 1, L(f"M0 0V{-r * .42:.1f}", INK, r * .13), hour * 30 + mins // 2) + G(0, 0, 1, L(f"M0 0V{-r * .62:.1f}", INK, r * .09), mins * 6) + C(0, 0, r * .1, "#c92a2a")
def lamp(): return C(0, 6, 78, halo("#ffe07a", .9)) + SH(P("M-20 -38H20L40 12H-40Z", v("#ffe9a8", "#ffbf3a")) + L("M0 12V58", "#7a879c", 7) + R(-28, 56, 56, 10, v("#8391a8", "#475569"), 5)) + P("M-32 12H32L52 60H-52Z", "#fff1b8", e=' opacity=".35"')
def note(col="#6d35d9"): return SH(L("M-14 22V-24L22 -32V14", col, 6) + P("M-14 -26L22 -34V-22L-14 -14Z", col) + E(-22, 23, 11, 8, col) + E(14, 15, 11, 8, col))
def apple(col=("#ff7b6b", "#c41f1f")): return SH(P("M0 -16C16 -32 40 -20 32 8C27 28 13 36 4 31Q0 29 -4 31C-13 36 -27 28 -32 8C-40 -20 -16 -32 0 -16Z", rad(col[0], col[0], col[1])) + L("M0 -15Q0 -26 7 -33", "#6b4020", 4.5) + P("M5 -25Q14 -39 28 -33Q21 -20 5 -25Z", v("#7bd36f", "#2f9348"))) + E(-15, -4, 5, 9, "#ffffff", e=' opacity=".45" transform="rotate(24 -15 -4)"')
def car(col=("#5aa2f5", "#1f55b5")):   # facing right, wheels at y 24
    return floor(0, 36, 74) + SH(P("M-70 18V2Q-70 -8 -58 -10L-40 -13L-24 -34Q-20 -40 -10 -40H18Q28 -40 34 -33L50 -12Q70 -9 70 4V18Q70 24 64 24H-64Q-70 24 -70 18Z", v(*col))) + P("M-30 -13L-17 -31Q-15 -33 -11 -33H-1V-13ZM6 -33H17Q23 -33 27 -28L38 -13H6Z", v("#e8f6ff", "#9ccdf5")) + "".join(C(x, 24, 15, "#1f2937") + C(x, 24, 7, "#cbd5e1") for x in (-40, 40)) + E(66, 0, 4, 6, "#ffe27a") + R(-70, -2, 6, 9, "#ff6b61", 2)
def globe(r=60): return SH(C(0, 0, r, rad("#a8dcff", "#4aa3ea", "#1b5fae"))) + clip("globe", C(0, 0, r, "#fff"), P("M-52 -30Q-34 -52 -12 -44Q-2 -34 -16 -24Q-20 -10 -34 -10Q-48 -14 -52 -30ZM-22 2Q-4 -2 0 14Q-6 38 -16 46Q-26 30 -30 14ZM14 -40Q36 -50 58 -26Q62 0 46 6Q38 -8 26 -8Q12 -20 14 -40ZM18 2Q34 -2 38 12Q34 34 24 40Q12 22 18 2Z", v("#7fd687", "#2f9348"), e=f' transform="scale({r / 60:.2f})"')) + E(-r * .3, -r * .5, r * .34, r * .18, "#ffffff", e=' opacity=".35"')
def flag(): return SH(L("M-16 32V-32", "#7a879c", 6) + P("M-14 -32Q4 -42 18 -30Q28 -24 34 -28V2Q24 8 14 0Q2 -8 -14 2Z", v("#f47272", "#b91c1c")))
def folder(art=""): return SH(P("M-36 -20Q-36 -28 -28 -28H-10L-2 -19H30Q36 -19 36 -13V24Q36 30 30 30H-30Q-36 30 -36 24Z", v("#f5b942", "#cf8410"))) + art + SH(P("M-38 -6H38L34 26Q33 31 28 31H-28Q-33 31 -34 26Z", v("#ffdc82", "#f2ac2c")))
def clipboard(marks=True): return SH(R(-28, -34, 56, 72, v("#b98250", "#8a5a30"), 6) + R(-22, -26, 44, 58, "#ffffff", 3) + R(-12, -40, 24, 12, v("#cbd5e1", "#7c8aa2"), 4)) + "".join(L(f"M-15 {y}l4 4l7 -8", "#15803d", 3.4) + L(f"M2 {y}h14", "#b6c2d4", 4) for y in (-13, 2, 17) if marks)
def bulb(): return C(0, -8, 46, halo("#ffe07a", .9)) + SH(P("M0 -36C20 -36 28 -20 24 -6C21 4 12 8 11 18H-11C-12 8 -21 4 -24 -6C-28 -20 -20 -36 0 -36Z", rad("#fff8d0", "#ffd84d", "#f5a90b")) + R(-10, 19, 20, 14, v("#b6c2d4", "#64748b"), 4)) + L("M-7 4L-3 -10L3 -10L7 4", "#c9780a", 2.6)
def play(tone="green"): c = TONES[tone]; return SH(C(0, 0, 30, v(c[2], c[3]), "#ffffff", 4)) + P("M-9 -15L17 0L-9 15Z", "#ffffff")
def eyeoff(): return P("M-34 0Q0 -32 34 0Q0 32 -34 0Z", "#ffffff", INK, 4) + C(0, 0, 12, v("#5b9bf0", "#1f55b5")) + C(0, 0, 5, INK) + L("M-28 24L28 -24", "#c92a2a", 7)
def calendar(t="17"): return SH(R(-28, -26, 56, 54, "#ffffff", 7) + P("M-28 -10V-19Q-28 -26 -21 -26H21Q28 -26 28 -19V-10Z", v("#ef5b5b", "#b91c1c")) + L("M-14 -32V-20M14 -32V-20", "#475569", 5)) + T(0, 18, t, 24)
def cards(): return SH(G(-9, -5, 1, R(-26, -18, 52, 36, v("#ffe3a6", "#f2ac2c"), 6), -12)) + SH(G(7, 5, 1, R(-28, -19, 56, 38, "#ffffff", 6, "#b45309", 2.5) + T(0, 8, "owl", 21), 6))
def grid(): return SH(R(-34, -26, 68, 52, "#ffffff", 5)) + P("M-34 -10V-21Q-34 -26 -29 -26H29Q34 -26 34 -21V-10Z", v("#3a7be8", "#17409c")) + L("M-34 8H34M-12 -10V26M11 -10V26", "#9fb0c8", 2.5) + lines(-29, 0, (11,), 18, "#5b9bf0", 5) + lines(-29, 17, (11,), 18, "#5b9bf0", 5) + lines(-7, 0, (12,), 18, "#b6c2d4", 5) + lines(16, 0, (12,), 18, "#b6c2d4", 5) + lines(-7, 17, (12,), 18, "#b6c2d4", 5) + lines(16, 17, (12,), 18, "#b6c2d4", 5)
def up(): return SH(P("M0 -34L28 -2H12V30H-12V-2H-28Z", v("#3fc06b", "#15803d"), "#ffffff", 3))
def plant(): return L("M0 26V-4", "#2f7d3c", 5) + P("M0 2Q-26 2 -26 -22Q-2 -22 0 2ZM0 -6Q24 -8 24 -32Q0 -30 0 -6Z", v("#8be07f", "#2f9348"))
def drop(): return SH(P("M0 -30Q24 2 22 14A22 22 0 0 1 -22 14Q-24 2 0 -30Z", rad("#bfe6ff", "#3b9cf0", "#1b5fae")))
def bolt(): return SH(P("M8 -34L-22 6H-2L-8 34L22 -8H2Z", v("#ffe27a", "#f5a90b"), "#b86a04", 2.5))
def ask(tone="purple"): c = TONES[tone]; return SH(C(0, 0, 28, v(c[2], c[3]), "#ffffff", 4)) + T(0, 14, "?", 40, True, "#ffffff")
def stop_(): pts = " ".join(f"{32 * math.cos(math.radians(22.5 + 45 * i)):.1f},{32 * math.sin(math.radians(22.5 + 45 * i)):.1f}" for i in range(8)); return SH(f'<polygon points="{pts}" fill="{v("#ef5b5b", "#b91c1c")}" stroke="#ffffff" stroke-width="4"/>') + T(0, 7, "STOP", 19, True, "#ffffff")
def shelf(x, y, w, seed=1, hh=54):   # a row of books on a plank, plank top at y, left edge x
    r = random.Random(seed); out, at = "", x + 6
    while at < x + w - 22:
        bw, bh = r.choice((11, 14, 17)), hh - r.choice((0, 5, 10, 15)); c = r.choice((("#ef7b6b", "#c1392b"), ("#6ba3ea", "#2a5fb5"), ("#7fd39a", "#2f8f55"), ("#ffd06a", "#d98c14"), ("#b79af0", "#6d3fc9"), ("#5fc9c0", "#14867c")))
        out += R(at, y - bh, bw, bh, h(*c), 2) + R(at + 2, y - bh + 7, bw - 4, 3, "#ffffff", e=' opacity=".6"'); at += bw + 1.5
    return out + SH(R(x, y, w, 9, v("#c08a55", "#8a5a30"), 2))
def table_top(x, y, w): return SH(R(x, y, w, 14, v("#d6a06a", "#a06d3c"), 4))
def dots(w, hh, n, seed=3, size=5):   # coloured noise over a w x hh box centred on 0,0
    r = random.Random(seed); cols = ("#ff5a5f", "#2f80ed", "#f2b01e", "#27ae60", "#9b51e0", "#1f2937", "#ffffff"); out = ""
    for k, c in enumerate(cols):
        pts = "".join(f"M{r.randrange(int(-w / 2), int(w / 2 - size))} {r.randrange(int(-hh / 2 + size), int(hh / 2 - 1))}h{size}" for _ in range(n // len(cols)))
        out += f'<path d="{pts}" stroke="{c}" stroke-width="{size}" fill="none"/>' if pts else ""
    return out
