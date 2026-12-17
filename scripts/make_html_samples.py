"""Draws the six sample pictures used by the HTML Course (Section 5, Images).
They are original drawings made in code, so there is no photo licence to check.
Run:  python3 scripts/make_html_samples.py   (writes to images/html-course/samples/)"""
import math
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "images" / "html-course" / "samples"
OUT.mkdir(parents=True, exist_ok=True)
SS = 3   # draw three times bigger, then shrink, so the edges are smooth


def canvas(w, h, bg=None):
    im = Image.new("RGBA", (w * SS, h * SS), bg or (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def finish(im, w, h):
    return im.resize((w, h), Image.LANCZOS)


def s(*pts):   # scale numbers up for the big canvas
    return [v * SS for v in pts]


def robot():
    w = h = 400
    im, d = canvas(w, h)
    d.line(s(200, 30, 200, 80), fill="#475569", width=8 * SS)
    d.ellipse(s(184, 14, 216, 46), fill="#ef4444", outline="#7f1d1d", width=3 * SS)
    d.rounded_rectangle(s(90, 80, 310, 240), radius=30 * SS, fill="#93c5fd", outline="#1e3a8a", width=6 * SS)
    d.rounded_rectangle(s(60, 130, 90, 190), radius=8 * SS, fill="#64748b", outline="#1e293b", width=4 * SS)
    d.rounded_rectangle(s(310, 130, 340, 190), radius=8 * SS, fill="#64748b", outline="#1e293b", width=4 * SS)
    for cx in (155, 245):
        d.ellipse(s(cx - 30, 120, cx + 30, 180), fill="white", outline="#1e3a8a", width=4 * SS)
        d.ellipse(s(cx - 12, 136, cx + 12, 164), fill="#1e293b")
        d.ellipse(s(cx - 5, 140, cx + 1, 146), fill="white")
    d.arc(s(150, 175, 250, 225), 20, 160, fill="#1e3a8a", width=6 * SS)
    d.rounded_rectangle(s(120, 255, 280, 370), radius=22 * SS, fill="#fde68a", outline="#92400e", width=6 * SS)
    for k, c in enumerate(("#ef4444", "#22c55e", "#3b82f6")):
        d.ellipse(s(150 + k * 38, 285, 178 + k * 38, 313), fill=c, outline="#1e293b", width=3 * SS)
    d.rounded_rectangle(s(150, 330, 250, 348), radius=6 * SS, fill="#fef3c7", outline="#92400e", width=3 * SS)
    finish(im, w, h).save(OUT / "robot.png", optimize=True)


def sunset():
    w, h = 600, 400
    im, d = canvas(w, h, (255, 255, 255, 255))
    horizon = 250
    top, mid, low = (49, 46, 129), (219, 39, 119), (251, 146, 60)
    for y in range(horizon):
        t = y / horizon
        a, b, u = (top, mid, t * 2) if t < 0.5 else (mid, low, (t - 0.5) * 2)
        c = tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3))
        d.rectangle(s(0, y, w, y + 1), fill=c)
    d.ellipse(s(220, 160, 380, 320), fill="#fde047")
    for y in range(horizon, h):
        t = (y - horizon) / (h - horizon)
        c = (round(30 - 20 * t), round(64 - 30 * t), round(130 - 50 * t))
        d.rectangle(s(0, y, w, y + 1), fill=c)
    for k in range(7):   # light on the water
        y = horizon + 8 + k * 14
        half = 70 - k * 8
        d.rounded_rectangle(s(300 - half, y, 300 + half, y + 5), radius=3 * SS, fill="#fcd34d")
    d.polygon(s(430, 262, 520, 262, 500, 288, 450, 288), fill="#1e293b")   # a boat
    d.polygon(s(478, 200, 478, 258, 440, 258), fill="#f8fafc")
    d.line(s(478, 196, 478, 262), fill="#1e293b", width=3 * SS)
    finish(im, w, h).convert("RGB").save(OUT / "sunset.jpg", quality=82, optimize=True)


def tree():
    w, h = 300, 400
    im, d = canvas(w, h)
    d.polygon(s(135, 395, 165, 395, 172, 240, 128, 240), fill="#92400e", outline="#451a03")
    for box, col in (((50, 120, 250, 280), "#15803d"), ((70, 60, 230, 210), "#16a34a"), ((100, 10, 200, 130), "#22c55e")):
        d.ellipse(s(*box), fill=col, outline="#14532d", width=4 * SS)
    for cx, cy in ((120, 150), (180, 110), (150, 200), (95, 210), (205, 180)):
        d.ellipse(s(cx - 9, cy - 9, cx + 9, cy + 9), fill="#ef4444", outline="#7f1d1d", width=2 * SS)
    finish(im, w, h).save(OUT / "tree.png", optimize=True)


def rocket():
    w, h = 300, 400
    im, d = canvas(w, h)
    d.polygon(s(150, 330, 110, 395, 150, 370, 190, 395), fill="#fb923c", outline="#c2410c")   # flame
    d.polygon(s(150, 350, 132, 385, 150, 372, 168, 385), fill="#fde047")
    d.polygon(s(95, 250, 40, 330, 100, 310), fill="#ef4444", outline="#7f1d1d")   # fins
    d.polygon(s(205, 250, 260, 330, 200, 310), fill="#ef4444", outline="#7f1d1d")
    d.ellipse(s(90, 20, 210, 340), fill="#f1f5f9", outline="#334155", width=5 * SS)
    d.pieslice(s(90, 20, 210, 200), 180, 360, fill="#ef4444", outline="#334155", width=5 * SS)
    d.rectangle(s(95, 100, 205, 110), fill="#ef4444")
    d.ellipse(s(118, 150, 182, 214), fill="#7dd3fc", outline="#334155", width=6 * SS)
    d.ellipse(s(132, 162, 150, 180), fill="white")
    d.rectangle(s(120, 300, 180, 312), fill="#ef4444")
    finish(im, w, h).save(OUT / "rocket.png", optimize=True)


def fish():
    w, h = 400, 300
    im, d = canvas(w, h, (186, 230, 253, 255))
    for k in range(6):   # sandy floor and bubbles
        d.ellipse(s(-40 + k * 90, 270, 60 + k * 90, 340), fill="#fde68a")
    for cx, cy, r in ((90, 60, 12), (110, 100, 8), (80, 130, 6), (320, 70, 10)):
        d.ellipse(s(cx - r, cy - r, cx + r, cy + r), outline="white", width=3 * SS)
    d.polygon(s(300, 150, 370, 100, 360, 150, 370, 200), fill="#f97316", outline="#9a3412")   # tail
    d.polygon(s(160, 100, 200, 60, 250, 100), fill="#fb923c", outline="#9a3412")   # fin
    d.ellipse(s(80, 90, 320, 210), fill="#fb923c", outline="#9a3412", width=5 * SS)
    d.arc(s(100, 100, 180, 200), 100, 260, fill="#9a3412", width=4 * SS)
    d.ellipse(s(110, 120, 140, 150), fill="white", outline="#1e293b", width=3 * SS)
    d.ellipse(s(120, 130, 134, 144), fill="#1e293b")
    for x in (200, 235, 270):
        d.arc(s(x - 20, 115, x + 20, 185), 280, 80, fill="#9a3412", width=4 * SS)
    frame = finish(im, w, h).convert("RGB").quantize(colors=64)
    frame.save(OUT / "fish.gif", optimize=True)


def star():
    pts = []
    for k in range(10):
        r = 90 if k % 2 == 0 else 38
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f"{100 + r * math.cos(a):.1f},{100 + r * math.sin(a):.1f}")
    (OUT / "star.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">\n'
        '  <title>A yellow star with an orange edge</title>\n'
        f'  <polygon points="{" ".join(pts)}" fill="#fde047" stroke="#f97316" stroke-width="6" stroke-linejoin="round"/>\n'
        '</svg>\n', encoding="utf-8")


if __name__ == "__main__":
    for f in (robot, sunset, tree, rocket, fish, star):
        f()
    for p in sorted(OUT.iterdir()):
        print(p.name, p.stat().st_size, "bytes")
