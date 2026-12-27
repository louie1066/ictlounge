"""Small drawings shared by the IGCSE ICT Unit 4 (Computer networks) picture scripts (our own artwork, no brand names or logos).
Each drawing is centred on 0,0 and fits about 150 x 110. The lesson scripts import what they need; this file writes nothing itself.
The land shapes in world_land.json come from Natural Earth (public domain)."""
import json
from math import radians, degrees, atan2
from pathlib import Path
from random import Random
from unit_3_drawings import *
from computer_system_types_diagram import printer, webcam, scanner, headset
from analogue_digital_diagrams import person
from operating_systems_diagrams import win, lines, code, folder, file, pointer
from computer_components_diagrams import gamepad
from computer_hardware_diagram import microphone, ram

LAND = json.loads((Path(__file__).resolve().parent / "world_land.json").read_text())
SEA, EARTH, WIFI, WIRE, OK, BAD = "#7dd3fc", "#4ade80", "#1d4ed8", "#1f2937", "#16a34a", "#dc2626"

# ---------- Maps ----------
def world(w, sea="#e0f2fe", land="#86c99a", top=84, bottom=-58):   # flat world map, top left at 0,0; returns the picture and its height
    k = w/360; h = (top - bottom)*k
    def path(p):             # a shape that crosses the edge of the map is cut in two
        out, last = "", None
        for x, y in p:
            out += ("M" if last is None else "ZM" if abs(x - last) > 180 else "L") + f"{(x + 180)*k:.1f} {(top - max(y, bottom))*k:.1f}"; last = x
        return out + "Z"
    d = "".join(path(p) for p in LAND if max(y for x, y in p) > bottom)
    return B(0, 0, w, round(h), sea, 10) + P(d, land, "#4b8063", 1.5), h
def at(w, lon, lat, top=84): return round((lon + 180)*w/360), round((top - lat)*w/360)   # where a place sits on that map
def globe(r=54, lon=-20, lat=20, sea=SEA, land=EARTH):   # round globe that faces the given place
    a0, b0, d = radians(lon), radians(lat), ""
    for p in LAND:
        pts, seen = [], False
        for x, y in p:
            a, b = radians(x) - a0, radians(y); c = sin(b0)*sin(b) + cos(b0)*cos(b)*cos(a)
            u, v = cos(b)*sin(a), cos(b0)*sin(b) - sin(b0)*cos(b)*cos(a)
            if c < 0: n = (u*u + v*v)**.5 or 1; u, v = u/n, v/n
            else: seen = True
            pts.append((u*r, -v*r))
        if seen: d += "M" + "L".join(f"{u:.1f} {v:.1f}" for u, v in pts) + "Z"
    return C(0, 0, r, sea, "none", 0) + P(d, land, "#15803d", max(1, r/60)) + C(0, 0, r, "none", INK, max(3, r/26))

# ---------- Network hardware ----------
def lights(x, y, n, gap=14, cols=("#22c55e",)): return "".join(C(x + i*gap, y, 4, cols[i % len(cols)], "none", 0) for i in range(n))
def port(x, y, s=1, on=False): return G(x, y, s, R(-11, -9, 22, 18, "#0b1220", 2, "#94a3b8", 2) + P("M-6 -8 V-2 M-2 -8 V-2 M2 -8 V-2 M6 -8 V-2", s="#fbbf24", sw=1.6) + (R(-8, -2, 16, 14, WIFI, 2, INK, 1.5) if on else ""))
def router(waves=False):    # wireless router, front, with two aerials
    w = "".join(P(f"M{s*(66 + k*13)} {-62 - k*8} Q{s*(80 + k*15)} -42 {s*(66 + k*13)} {-22 + k*8}", s=WIFI, sw=5) for s in (-1, 1) for k in range(2)) if waves else ""
    return w + P("M-50 0 V-66 M50 0 V-66", s=INK, sw=13) + P("M-50 0 V-66 M50 0 V-66", s="#4b5563", sw=7) + P("M-62 -6 H62 L74 32 H-74 Z", "#374151", INK, 3) + R(-74, 30, 148, 16, "#1f2933", 4, INK, 3) + lights(-54, 38, 5) + P("M-34 10 H34", s="#94a3b8", sw=4)
def switch(n=6, col="#475569", on=()):
    return P("M-66 -24 H66 L78 -4 H-78 Z", "#94a3b8", INK, 3) + R(-78, -4, 156, 36, col, 4, INK, 3) + "".join(port(-62 + i*20 + 5, 14, .85, i in on) for i in range(n)) + "".join(C(-57 + i*20, -10, 2.6, "#16a34a", "none", 0) for i in range(n))
def hub(n=6, on=()): return switch(n, "#1d4ed8", on)
def bridge(): return P("M-66 -24 H66 L78 -4 H-78 Z", "#a78bfa", INK, 3) + R(-78, -4, 156, 36, "#6d28d9", 4, INK, 3) + port(-20, 14) + port(20, 14) + lights(-62, 14, 2) + P("M50 20 Q58 0 66 20", s="#ffffff", sw=4)
def modem(): return R(-26, -62, 52, 112, "#374151", 8, INK, 3) + "".join(C(0, -44 + i*17, 5, c, "none", 0) for i, c in enumerate(("#22c55e",)*4 + ("#f59e0b",))) + P("M-14 40 H14", s="#94a3b8", sw=4) + R(-36, 48, 72, 12, "#1f2933", 4, INK, 3)
def server(): return R(-38, -66, 76, 132, "#334155", 5, INK, 3) + "".join(R(-30, -58 + i*25, 60, 19, "#cbd5e1", 2, INK, 2) + C(20, -48.5 + i*25, 4, "#16a34a", "none", 0) + P(f"M-23 {-48.5 + i*25} H4", s="#475569", sw=4) for i in range(4)) + P("M-24 50 H24", s="#94a3b8", sw=5)
def rack(): return R(-40, -80, 80, 160, "#111827", 4, INK, 3) + "".join(R(-32, -72 + i*19, 64, 14, "#334155", 2, "#64748b", 1.5) + lights(-24, -65 + i*19, 4, 9, ("#38bdf8", "#22c55e")) for i in range(8))
def client(face=""):        # screen with a keyboard in front, about 130 x 110
    return R(-54, -54, 108, 72, "#1f2933", 5, INK, 3) + R(-47, -47, 94, 58, "#bfdbfe", 2, "none", 0) + face + R(-9, 18, 18, 12, "#6b7280", 0, INK, 2) + P("M-52 32 H52 L62 52 H-62 Z", "#d1d5db", INK, 3) + P("M-46 39 H46 M-50 46 H50", s="#6b7280", sw=2.5)
def laptop(face="", col="#bfdbfe"):   # screen area is x -52 to 52, y -52 to 16
    return R(-60, -60, 120, 84, "#1f2933", 6, INK, 3) + R(-52, -52, 104, 68, col, 2, "none", 0) + face + P("M-60 24 H60 L82 50 H-82 Z", "#cbd5e1", INK, 3) + P("M-52 31 H52 M-58 38 H58", s="#64748b", sw=3) + R(-16, 42, 32, 5, "#94a3b8", 2, "none", 0)
def tablet(face=""): return R(-42, -56, 84, 112, "#111827", 8, INK, 3) + R(-35, -47, 70, 94, "#bfdbfe", 2, "none", 0) + face
def nic(aerial=False):      # network card, about 240 x 150
    a = P("M-96 -40 V-116", s=INK, sw=15) + P("M-96 -40 V-116", s="#6b7280", sw=9) if aerial else ""
    sock = R(-112, -16, 42, 34, "#d1d5db", 2, INK, 3) + R(-108, -9, 26, 21, "#0b1220", 2) if not aerial else R(-112, -44, 26, 20, "#fbbf24", 3, INK, 3)
    return a + R(-86, -56, 200, 100, "#15803d" if aerial else "#1e40af", 4, INK, 4) + R(-122, -78, 22, 150, "#d1d5db", 2, INK, 3) + sock + R(-40, -30, 54, 50, "#111827", 3, INK, 2) + R(40, -40, 40, 30, "#111827", 3, INK, 2) + "".join(C(38 + i*18, 14, 7, "#cbd5e1", INK, 2) for i in range(4)) + R(-56, 44, 130, 18, "#fbbf24", 1, INK, 3) + "".join(P(f"M{-46 + i*12} 46 V60", s="#92400e", sw=2.5) for i in range(10)) + R(-8, 42, 10, 22, "#ffffff", 0, "none", 0)
def plug(col="#2563eb"):    # network plug pointing right; the cable leaves on the left
    return P("M-140 0 H-46", s=INK, sw=20) + P("M-140 0 H-46", s=col, sw=14) + P("M-56 -15 H-12 V15 H-56 Z", col, INK, 3) + R(-14, -19, 52, 38, "#e0f2fe", 3, INK, 3) + "".join(P(f"M14 {-13 + i*5.2:.1f} H36", s="#ca8a04", sw=2.6) for i in range(6)) + P("M-8 -19 L18 -29 H26", s=INK, sw=3)
def satellite(): return turn(-22, R(-22, -20, 44, 40, "#fbbf24", 4, INK, 3) + "".join(R(s*24 if s > 0 else -86, -17, 62, 34, "#1d4ed8", 1, INK, 3) + "".join(P(f"M{(24 if s > 0 else -86) + i*15.5} -17 V17", s="#93c5fd", sw=2) for i in range(1, 4)) for s in (-1, 1)) + P("M-14 34 A15 15 0 0 0 14 34 Z", "#e5e7eb", INK, 3) + P("M0 20 V34", s=INK, sw=4))
def dish(): return P("M-6 14 L-26 58 H26 L6 14 Z", "#6b7280", INK, 3) + turn(-35, P("M-46 0 A46 46 0 0 0 46 0 Z", "#f1f5f9", INK, 4) + E(0, 0, 46, 11, "#cbd5e1", INK, 3) + P("M0 0 V-34", s=INK, sw=4) + C(0, -36, 6, BAD, INK, 2))
def telephone(col="#1f2933"): return P("M-52 40 C-52 4 -26 -8 0 -8 C26 -8 52 4 52 40 Z", col, INK, 3) + C(0, 18, 15, "#e5e7eb", INK, 3) + P("M-62 -14 C-62 -48 62 -48 62 -14 L36 -10 C34 -26 -34 -26 -36 -10 Z", col, INK, 3)

# ---------- Signals, safety and messages ----------
def cloud(w=200, text=(), fill="#ffffff", size=30, edge="#0369a1"):   # cloud about w wide and .62w high
    k = w/200
    return G(0, 0, k, P("M-62 46 C-108 46 -108 -8 -66 -10 C-68 -52 -14 -66 4 -36 C28 -62 72 -42 64 -10 C104 -8 104 46 62 46 Z", fill, edge, 5/k**.5)) + "".join(mid(0, 14*k + (i - (len(text) - 1)/2)*size*1.15, t, size, INK, True) for i, t in enumerate(text))
def wifi(s=1, col=WIFI): return G(0, 0, s, P("M-44 -14 Q0 -54 44 -14 M-29 4 Q0 -22 29 4 M-14 21 Q0 9 14 21", s=col, sw=9) + C(0, 35, 7, col, "none", 0))
def waves(x, y, a=0, n=3, s=1, col=WIFI):   # radio waves that spread to the right of x, y, turned by a
    return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">' + "".join(P(f"M{k*17} {-15 - k*7} Q{16 + k*20} 0 {k*17} {15 + k*7}", s=col, sw=6) for k in range(n)) + "</g>"
def mail(col="#ffffff"): return R(-42, -28, 84, 56, col, 4, INK, 3) + P("M-40 -26 L0 8 L40 -26", s=INK, sw=4)
def lock(col="#fbbf24", closed=True): return P("M-22 -8 V-26 A22 22 0 0 1 22 -26 V-8" if closed else "M-22 -8 V-30 A22 22 0 0 1 20 -40", s="#64748b", sw=10) + R(-34, -10, 68, 54, col, 7, INK, 4) + C(0, 12, 8, INK) + P("M0 14 V28", s=INK, sw=7)
def key(col="#fbbf24"): return C(-30, 0, 22, col, INK, 4) + C(-34, 0, 7, "#ffffff", INK, 3) + P("M-9 -6 H52 V20 H40 V8 H28 V16 H16 V8 H-9 Z", col, INK, 4)
def shield(col="#16a34a", art=None): return P("M0 -62 C20 -46 40 -42 54 -42 C56 10 34 46 0 64 C-34 46 -56 10 -54 -42 C-40 -42 -20 -46 0 -62 Z", col, INK, 5) + (G(0, 0, .62, P("M-42 2 L-12 34 L44 -36", s="#ffffff", sw=20)) if art is None else art)
def magnifier(r=46): return P(f"M{r*.72:.0f} {r*.72:.0f} L{r*1.7:.0f} {r*1.7:.0f}", s=INK, sw=20) + P(f"M{r*.8:.0f} {r*.8:.0f} L{r*1.66:.0f} {r*1.66:.0f}", s=BAD, sw=12) + C(0, 0, r, "none", INK, 12) + C(0, 0, r, "none", "#cbd5e1", 5)
def link(x1, y1, x2, y2, col=WIRE, sw=6): return P(f"M{x1} {y1} L{x2} {y2}", s=col, sw=sw)
def name(x, y, *t, size=34, col=INK): return "".join(mid(x, y + i*size*1.12, s, size, col, True) for i, s in enumerate(t))
def lab(x, y, *t, size=34, col=INK, halo="#ffffff"):   # a name with a pale edge, so a line behind it does not cut the letters
    return f'<g stroke="{halo}" stroke-width="9" stroke-linejoin="round">' + name(x, y, *t, size=size, col=halo) + "</g>" + name(x, y, *t, size=size, col=col)
def note(x, y, w, ls, size=34, fill="#ffe4d6"): return tag(x, y, w, ls, size, fill)
def field(x, y, w, h, text="", size=32, dots=False): return R(x, y, w, h, "#ffffff", 5, "#64748b", 3) + (T(x + 14, y + h/2 + size*.36, text, size) if not dots else "".join(C(x + 24 + i*24, y + h/2, 7, INK, "none", 0) for i in range(text)))
def button(x, y, w, h, text, col="#1d5f8a", size=30, ink="#ffffff"): return R(x, y, w, h, col, 8, INK, 2) + mid(x + w/2, y + h/2 + size*.35, text, size, ink, True)
def on_switch(x, y, on=True): return R(x, y, 76, 40, OK if on else "#94a3b8", 20, INK, 2) + C(x + (56 if on else 20), y + 20, 15, "#ffffff", INK, 2)
def bar(x, y, w, h, done, col=OK): return R(x, y, w, h, "#e5e7eb", h/2, INK, 3) + R(x, y, w*done, h, col, h/2, INK, 3)
def big_phone(x, y, w, h, inside): return R(x, y, w, h, "#111827", 30, INK, 4) + R(x + 14, y + 34, w - 28, h - 68, "#ffffff", 6, "none", 0) + inside + R(x + w/2 - 32, y + 14, 64, 8, "#4b5563", 4, "none", 0) + C(x + w/2, y + h - 17, 8, "#4b5563", "none", 0)
def big_laptop(x, y, w, h, inside, col="#ffffff"):   # laptop with its screen's top left corner at x, y
    return R(x - 16, y - 16, w + 32, h + 32, "#1f2933", 14, INK, 4) + R(x, y, w, h, col, 2, "none", 0) + inside + P(f"M{x - 16} {y + h + 16} H{x + w + 16} L{x + w + 74} {y + h + 62} H{x - 74} Z", "#cbd5e1", INK, 4) + P(f"M{x + 4} {y + h + 28} H{x + w - 4} M{x - 12} {y + h + 40} H{x + w + 12}", s="#64748b", sw=5)
def big_screen(x, y, w, h, inside, col="#ffffff"):
    return R(x - 16, y - 16, w + 32, h + 36, "#1f2933", 12, INK, 4) + R(x, y, w, h, col, 2, "none", 0) + inside + P(f"M{x + w/2 - 34} {y + h + 20} H{x + w/2 + 34} L{x + w/2 + 44} {y + h + 60} H{x + w/2 - 44} Z", "#6b7280", INK, 3) + R(x + w/2 - 100, y + h + 58, 200, 16, "#6b7280", 5, INK, 3)
def bug(col="#7e22ce"): return "".join(P(f"M{s*20} {y} L{s*46} {y2}", s=INK, sw=6) for s in (-1, 1) for y, y2 in ((-10, -26), (8, 8), (24, 42))) + P("M-10 -34 L-22 -54 M10 -34 L22 -54", s=INK, sw=5) + C(0, -26, 17, INK) + E(0, 12, 28, 36, col, INK, 4) + P("M0 -22 V46", s=INK, sw=4) + "".join(C(x, y, 5, "#fde047", "none", 0) for x, y in ((-13, 2), (13, 2), (-12, 24), (12, 24)))
def building(col="#cbd5e1"): return R(-44, -66, 88, 132, col, 3, INK, 4) + "".join(R(-32 + c*25, -54 + r*26, 15, 16, "#38bdf8", 1, INK, 2) for r in range(4) for c in range(3) if not (r == 3 and c == 1)) + R(-10, 28, 20, 38, "#7c2d12", 1, INK, 2)
def world_wide(r=54): return C(0, 0, r, "#e0f2fe", INK, 4) + P(f"M{-r} 0 H{r} M0 {-r} V{r} M{-r*.86:.0f} {-r*.5:.0f} H{r*.86:.0f} M{-r*.86:.0f} {r*.5:.0f} H{r*.86:.0f}", s="#0369a1", sw=3) + E(0, 0, r*.5, r, "none", "#0369a1", 3)
def firewall(w=132, h=154): return G(-w/2, -h/2, 1, bricks(w, h))
def people(col="#0f766e"): return G(0, 0, .5, person(col))
def play(col=BAD): return R(-46, -32, 92, 64, col, 12, INK, 3) + P("M-14 -18 L20 0 L-14 18 Z", "#ffffff", "none", 0)
def sheet(): return R(-38, -48, 76, 96, "#ffffff", 4, INK, 3) + B(-36, -46, 72, 22, "#0f766e") + "".join(P(f"M-36 {-24 + i*18} H36", s="#94a3b8", sw=2) for i in range(1, 4)) + P("M-12 -24 V46 M12 -24 V46", s="#94a3b8", sw=2)
def page(): return R(-38, -48, 76, 96, "#ffffff", 4, INK, 3) + B(-36, -46, 72, 22, "#1d5f8a") + "".join(P(f"M-24 {-10 + i*16} H{24 - (i % 2)*16}", s="#64748b", sw=5) for i in range(4))
def slide(): return R(-50, -40, 100, 76, "#ffffff", 4, INK, 3) + B(-48, -38, 96, 20, "#b45309") + "".join(B(-34 + i*24, 24 - h, 16, h, c) for i, (h, c) in enumerate(((18, "#1d4ed8"), (30, "#16a34a"), (24, "#dc2626"))))

# ---------- Whole pictures used by more than one lesson ----------
SPOTS = [("Server", server, 95, 140, 1), ("Printer", printer, 110, 430, 1.05), ("Client 1", client, 370, 80, 1.05), ("Client 2", client, 676, 130, 1.05), ("Client 3", client, 676, 400, 1.05)]
def toward(cx, cy, x, y, near, n=4, s=1.3, col=WIFI):   # radio waves from cx, cy towards x, y; they start `near` away from the middle
    a = atan2(y - cy, x - cx); return waves(round(cx + near*cos(a)), round(cy + near*sin(a)), round(degrees(a)), n, s, col)
def star(centre, label, wireless=False, card=False, labels=None, cx=400, cy=335, key="", extra=""):   # devices joined to one box in the middle, 800 x 600
    b = ""
    for i, (t, art, x, y, s) in enumerate(SPOTS):
        b += toward(cx, cy - 20, x, y + 10, 84 if i == 2 else 112, 3 if i == 2 else 4) if wireless and i > 1 else link(x, y, cx, cy)
    for i, (t, art, x, y, s) in enumerate(SPOTS):
        b += G(x, y, s, art()) + (G(x + 66, y + 34, .32, nic(wireless)) if card and i > 1 else "")
        b += lab(x + (134 if i == 2 else 0), y + {0: 104, 1: 92, 2: -10}.get(i, 90), (labels or {}).get(i, t))
    k = R(255, 520, 330, 66, "#ffe4d6", 8, "#b91c1c", 3) + key if key else ""
    return b + G(cx, cy, 1.25, centre()) + lab(cx, cy + 90, label) + k + extra
def home(w=.0, dead=True):   # house, 800 x 600: the wireless signal reaches most of it
    walls = P("M110 270 V560 H690 V270", "#ffffff", INK, 10) + P("M60 290 L400 50 L740 290", "#ffffff", INK, 12) + P("M160 196 V90 H215 V160", "#ffffff", INK, 10)
    clip = '<clipPath id="h"><path d="M110 560 V254 L400 56 L690 254 V560 Z"/></clipPath>'
    zone = '<g clip-path="url(#h)">' + B(100, 50, 600, 520, "#fee2e2") + C(300, 420, 232, "#bbf7d0", OK, 5) + "</g>"
    return walls + clip + zone + P("M110 270 V560 H690 V270", s=INK, sw=10) + P("M60 290 L400 50 L740 290", s=INK, sw=12) + G(300, 420, 1.25, router(True)) + name(300, 524, "Router", size=36) + name(608, 330, "Dead", "zone", size=42, col="#991b1b") + G(608, 450, 1, big_x())
def binary_wall(w, h, size=36, col="#166534", seed=4):   # rows of 1s and 0s
    r = Random(seed); return "".join(code(12, size + 12 + i*(size + 10), "".join(r.choice("01") for _ in range(int(w/(size*.56)))), size, col) for i in range(int(h/(size + 10)) + 1))
def big_x(): return wifi(.95, "#94a3b8") + P("M-42 42 L42 -42", s=BAD, sw=11)
