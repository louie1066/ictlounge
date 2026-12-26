"""Draws the Types of Computers lesson's own pictures (no brand names, logos or third-party art).
Reuses the small drawings in the other scripts. Run: python3 scripts/types_of_computers_diagrams.py"""
from math import cos, sin, pi
from computer_hardware_diagram import R, C, P, monitor
from computer_components_diagrams import mid
from analogue_digital_diagrams import person, note
from emerging_technologies_diagrams import street, clip, thumb, room
from software_examples import T, B, G, OUT, FONT, INK

def save(name, w, h, body, bg="#ffffff"):
    (OUT / f"types-of-computers-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n{B(0, 0, w, h, bg)}\n{body}\n</svg>\n', encoding="utf-8")
def device(x, bottom, w, h, cols, rows, i):   # phone or tablet with app squares, standing on `bottom`, centred on x
    y = bottom - h; s = (w - 32)/(cols*1.5 + .5); gap = s*.5; cs = ("#fbbf24", "#22c55e", "#f472b6", "#ffffff", "#a78bfa", "#ef4444", "#1d4ed8", "#fb923c")
    apps = "".join(R(x - w/2 + 16 + gap + c*(s + gap), y + 34 + r*(s + gap), s, s, cs[(r*3 + c*2) % 8], s*.22, "none", 0) for r in range(rows) for c in range(cols))
    return R(x - w/2, y, w, h, "#1f2933", 18, INK, 3) + R(x - w/2 + 10, y + 16, w - 20, h - 32, "#38bdf8", 6, "none", 0) + apps

# ---------- 1. Screen sizes. The three screens are drawn to scale: 6.1, 6.8 and 10.9 inches ----------
def sizes(name, on):
    body = ""
    for k, (x, wd, d, name_, size, extra) in enumerate(((112, 212, (118, 246, 3, 6), "Smartphone", "Under 6.5 inches", 0), (346, 236, (132, 274, 3, 6), "Phablet", "6.5 to 7 inches", 0), (632, 316, (276, 396, 5, 7), "Tablet", "Over 7 inches", 0))):
        hot = on == k
        body += R(x - wd/2, 12, wd, 576, "#fde68a" if hot else "#eef4fb", 16, "#b45309" if hot else "#eef4fb", 6 if hot else 0) + device(x, 446, *d, k) + mid(x, 508, name_, 33, INK, True) + mid(x, 556, size, 25)
    save(name, 800, 600, body)

# ---------- 2. Computers all over the world ----------
def world():
    land = ("M296 150 C330 118 400 120 420 150 C432 176 404 190 396 216 C388 246 356 236 348 262 C340 280 318 262 306 236 C292 210 270 180 296 150 Z", "M352 292 C388 282 420 306 414 342 C408 384 380 398 370 436 C356 442 344 408 342 372 C326 340 324 304 352 292 Z",
            "M462 158 C500 130 560 148 580 190 C590 214 566 224 540 218 C520 226 486 224 470 204 C456 190 448 172 462 158 Z", "M470 246 C508 232 552 250 562 286 C558 322 534 344 528 384 C514 410 494 390 488 356 C482 326 452 318 450 284 C448 264 456 252 470 246 Z")
    globe = C(440, 300, 206, "#38bdf8", INK, 5) + '<clipPath id="g"><circle cx="440" cy="300" r="203"/></clipPath><g clip-path="url(#g)">' + "".join(P(d, "#22c55e", "#15803d", 4) for d in land) + '</g>'
    body, pts = "", []
    for k in range(8):
        a = (k*45 - 90)*pi/180; pts.append((440 + 322*cos(a)*1.12, 300 + 224*sin(a)))
    links = "".join(P(f"M440 300 L{x:.0f} {y:.0f}", s="#94a3b8", sw=5) for x, y in pts)
    for k, (x, y) in enumerate(pts):
        art = G(0, 0, .74, monitor()) if k % 2 == 0 else (R(-46, -34, 92, 56, "#1f2933", 5) + R(-39, -28, 78, 44, "#fde68a", 2) + P("M-60 34 L-46 22 H46 L60 34 Z", "#9ca3af") if k in (1, 5) else R(-22, -40, 44, 80, "#1f2933", 9) + R(-16, -31, 32, 60, "#f472b6", 3))
        body += C(round(x), round(y), 66, "#ffffff", "#1d4ed8", 5) + G(round(x), round(y), .92, art)
    save("around-the-world", 880, 600, links + globe + body, "#eef4fb")

# ---------- 3. Buttons on the edge of a tablet ----------
def buttons():
    body = R(24, 40, 470, 640, "#1f2933", 34, INK, 4) + R(52, 72, 414, 640, "#0b1220", 12, "#4b5563", 3) + C(259, 56, 6, "#6b7280", "none", 0)
    body += R(494, 118, 13, 76, "#6b7280", 5, INK, 3) + R(494, 244, 13, 74, "#6b7280", 5, INK, 3) + R(494, 336, 13, 74, "#6b7280", 5, INK, 3)
    for y, a, b in ((156, "Power", "on/off"), (281, "Volume", "up"), (373, "Volume", "down")):
        body += P(f"M606 {y} H548", s="#b91c1c", sw=10) + P(f"M518 {y} L552 {y - 19} V{y + 19} Z", "#b91c1c", "none", 0) + T(620, y - 2, a, 40, INK, True) + T(620, y + 36, b, 36)
    save("tablet-buttons", 800, 600, body, "#eef4fb")

# ---------- 4. A tablet used for satellite navigation ----------
def satnav():
    mapp = B(0, 0, 470, 290, "#d9f0d0") + P("M-10 220 H200 Q236 220 236 180 V-10 M236 120 H480 M90 -10 V300", s="#ffffff", sw=34) + P("M200 220 H60 M236 60", s="#ffffff", sw=1) + P("M20 220 H200 Q236 220 236 180 V120 H400", s="#1d4ed8", sw=15) + C(20, 220, 14, "#ffffff", "#1d4ed8", 8) + P("M400 124 C374 92 374 60 400 58 C426 60 426 92 400 124 Z", "#dc2626", INK, 3) + C(400, 82, 9, "#ffffff", "none", 0)
    mapp += R(250, 196, 208, 82, "#1e3a8a", 10, "#ffffff", 3) + P("M276 262 V240 Q276 226 290 226 H304", s="#ffffff", sw=9) + P("M326 226 L300 208 V244 Z", "#ffffff", "none", 0) + T(338, 250, "200 m", 38, "#ffffff", True)
    body = street(800, 330) + P("M0 300 Q400 262 800 300 V600 H0 Z", "#374151", INK, 4) + R(150, 180, 510, 334, "#111827", 22, INK, 4) + f'<g transform="translate(170 202)">{clip("m", 0, 0, 470, 290, mapp, 6)}</g>' + R(360, 512, 90, 60, "#1f2933", 6)
    save("tablet-satnav", 800, 600, body + P("M700 600 C690 470 740 420 820 400", s="#0b0f14", sw=40))

# ---------- 5. A phone call is easier on a smartphone than on a tablet ----------
def calls():
    arm = lambda c: P("M52 112 C104 104 100 66 72 38", s=INK, sw=29) + P("M52 112 C104 104 100 66 72 38", s=c, sw=25)
    phone_ = f'<g transform="rotate(12 56 6)">{R(46, -34, 20, 74, "#1f2933", 5, INK, 2)}</g>' + arm("#1d4ed8") + C(66, 26, 14, "#e0ac7e", INK, 2)
    tab = f'<g transform="rotate(8 70 0)">{R(44, -88, 26, 172, "#1f2933", 7, INK, 2)}</g>' + arm("#7c3aed") + C(66, 26, 14, "#e0ac7e", INK, 2)
    sad = R(-20, 12, 40, 22, "#e0ac7e", 0, "none", 0) + P("M-14 27 Q0 15 14 27", s=INK, sw=4)
    body = ""
    for x, fill, art, name, line in ((205, "#cde8c4", person("#1d4ed8") + phone_, "Smartphone", "Small and easy to hold"), (595, "#fecaca", person("#7c3aed") + sad + tab, "Tablet", "Large and hard to hold")):
        body += R(x - 185, 12, 370, 576, fill, 16, "none", 0) + G(x - 20, 210, 1.85, art) + mid(x, 508, name, 40, INK, True) + mid(x, 556, line, 30)
    save("phone-calls", 800, 600, body)

# ---------- 6. Watching a video and playing music on a tablet ----------
def video():
    hills = B(0, 0, 620, 380, "#7dd3fc") + C(500, 90, 44, "#facc15", "#f59e0b", 4) + P("M0 300 L150 120 L300 300 Z", "#64748b", INK, 3) + P("M118 158 L150 120 L182 158 L164 152 L150 166 L134 150 Z", "#ffffff", "none", 0) + P("M200 310 L350 170 L520 310 Z", "#475569", INK, 3) + P("M0 290 Q200 230 380 286 T620 270 V380 H0 Z", "#22c55e", INK, 3)
    bar = B(0, 316, 620, 64, "#0f172a") + P("M24 332 L52 348 L24 364 Z", "#ffffff", "none", 0) + P("M80 348 H470", s="#64748b", sw=9) + P("M80 348 H250", s="#ef4444", sw=9) + C(250, 348, 13, "#ffffff", "#ef4444", 5) + T(490, 359, "02:15", 32, "#ffffff", True)
    play = C(310, 158, 62, "#0f172a", "#ffffff", 6) + P("M290 124 L346 158 L290 192 Z", "#ffffff", "none", 0)
    save("tablet-video", 800, 600, R(56, 66, 688, 468, "#1f2933", 30, INK, 4) + f'<g transform="translate(90 110)">{clip("t", 0, 0, 620, 380, hills + play + bar, 6)}</g>' + note(690, 60) + note(748, 96, "#be123c", .8) + note(40, 60, "#be123c") , "#fef3c7")

if __name__ == "__main__":
    calls(); video(); sizes("screen-sizes", None); sizes("phablet-size", 1); world(); buttons(); satnav()
