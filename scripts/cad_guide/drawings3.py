"""The three technical drawings of guide 3, drawn from the same numbers as the steps. build.py calls make(SHOTS)."""
INK, DIM, SOFT = "#22384c", "#a33a0a", "#dbe7f1"


def line(x1, y1, x2, y2, c=INK, w=1.6, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" {extra}/>'


def label(x, y, t, size=15, c=DIM, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" {extra}>{t}</text>'


def across(x1, x2, y, t, up=True):
    """A dimension from left to right."""
    a = 5 if x2 - x1 > 24 else 0
    out = line(x1, y, x2, y, DIM, 1.2) + line(x1, y - 6, x1, y + 6, DIM, 1.2) + line(x2, y - 6, x2, y + 6, DIM, 1.2)
    if a:
        out += f'<path d="M{x1} {y}l8 -3.5v7zM{x2} {y}l-8 -3.5v7z" fill="{DIM}"/>'
    return out + label((x1 + x2) / 2, y - 7 if up else y + 19, t)


def down(y1, y2, x, t, right=True, at=None):
    """A dimension from top to bottom."""
    out = line(x, y1, x, y2, DIM, 1.2) + line(x - 6, y1, x + 6, y1, DIM, 1.2) + line(x - 6, y2, x + 6, y2, DIM, 1.2)
    if y2 - y1 > 24:
        out += f'<path d="M{x} {y1}l-3.5 8h7zM{x} {y2}l-3.5 -8h7z" fill="{DIM}"/>'
    return out + label(x + (9 if right else -9), at or (y1 + y2) / 2 + 5, t, anchor="start" if right else "end")


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Liberation Sans, Arial, sans-serif"><rect width="{w}" height="{h}" fill="#fff"/>{body}</svg>'


def stand():
    k, out = 3.2, ""
    for n, (x0, top) in enumerate(((60, True), (440, False))):
        y0, w, h, m = 66, 90 * k, 50 * k, 45 * k
        s, d, a, r = 2.7 * k, 25.2 * k, 30 * k, 15 * k
        if top:
            p = f"M{x0} {y0}H{x0 + m - s}v{d}h{2 * s}v{-d}H{x0 + w}v{h}H{x0 + m + a}A{a} {r} 0 0 0 {x0 + m - a} {y0 + h}H{x0}z"
        else:
            # the slot starts inside the arch: height of the oval at 2.7 from the middle
            e = r * (1 - (2.7 / 30) ** 2) ** .5
            p = (f"M{x0} {y0}H{x0 + w}v{h}H{x0 + m + a}A{a} {r} 0 0 0 {x0 + m + s} {y0 + h - e}V{y0 + h - d}h{-2 * s}V{y0 + h - e}A{a} {r} 0 0 0 {x0 + m - a} {y0 + h}H{x0}z")
        out += f'<path d="{p}" fill="{SOFT}" stroke="{INK}" stroke-width="2"/>' + label(x0 + 38, y0 + 30, "Leg A" if top else "Leg B", 17, INK, extra='font-weight="700"')
        out += across(x0, x0 + w, y0 + h + 58, "90", False) + across(x0 + m - a, x0 + m + a, y0 + h + 22, "60", False)
        out += down(y0, y0 + h, x0 + w + 16, "50")
        if top:
            out += across(x0 + m - s, x0 + m + s, y0 - 14, "5.4") + down(y0, y0 + d, x0 + m + s + 18, "25.2")
            out += down(y0 + h - r, y0 + h, x0 + m + 30, "15") + line(x0 + m, y0 + h - r, x0 + m + 24, y0 + h - r, DIM, 1, 'stroke-dasharray="4 3"')
        else:
            out += down(y0 + h - d, y0 + h, x0 + m + s + 18, "25.2", at=y0 + h - 14) + across(x0 + m - s, x0 + m + s, y0 + h - d - 12, "5.4")
            out += line(x0 + m + s, y0 + h, x0 + m + s + 12, y0 + h, DIM, 1, 'stroke-dasharray="4 3"')
    return svg(790, 320, out + label(395, 312, "Both legs are 5 thick", 14, INK))


def hinge():
    k, out = 9, ""
    for x0, turn, name in ((170, 0, "Closed"), (560, 30, "Open by 30 degrees")):
        y = 150                                            # the middle of the rod; the panel is 5.5 below it
        out += f'<rect x="{x0 - 120}" y="{y + 5.5 * k}" width="330" height="{3 * k}" fill="#f6dd7a" stroke="{INK}" stroke-width="2"/>'
        out += label(x0 + 150, y + 5.5 * k + 19, "Panel", 14, INK)
        # the clip and the leg: the leg points right, the heel left, the opening faces the panel
        R, r, g, t = 5.1 * k, 2.9 * k, 2.2 * k, 2 * k
        edge, inner = (R * R - g * g) ** .5, (r * r - g * g) ** .5
        ring = f"M{-g} {edge}A{R} {R} 0 1 1 {g} {edge}V{inner}A{r} {r} 0 1 0 {-g} {inner}z"
        part = f'<path d="M{(r * r - t * t) ** .5} {-t}H{170 if not turn else 190}v{2 * t}H{g}V{inner}A{r} {r} 0 0 0 {(r * r - t * t) ** .5} {-t}z" fill="#f2a49d" stroke="{INK}" stroke-width="1.6"/>'
        part += f'<path d="M{-(r * r - t * t) ** .5} {-t}H{-7.5 * k}v{2 * t}H{-g}V{inner}A{r} {r} 0 0 1 {-(r * r - t * t) ** .5} {-t}z" fill="#f2a49d" stroke="{INK}" stroke-width="1.6"/>'
        part = f'<path d="{ring}" fill="#f2a49d" stroke="{INK}" stroke-width="2"/>' + part
        out += f'<g transform="translate({x0} {y}) rotate({-turn})">{part}</g>'
        out += f'<circle cx="{x0}" cy="{y}" r="{2.5 * k}" fill="#f6dd7a" stroke="{INK}" stroke-width="2"/>' + label(x0, y + 5, "5", 15)
        out += label(x0 + 40, 24, name, 17, INK, extra='font-weight="700"')
        if not turn:
            out += down(y, y + 5.5 * k, x0 - 92, "5.5", False) + line(x0 - 98, y, x0 - 69, y, DIM, 1, 'stroke-dasharray="4 3"')
            out += across(x0 - 7.5 * k, x0, y - 62, "7.5") + line(x0, y - 62, x0, y - 24, DIM, 1, 'stroke-dasharray="4 3"') + line(x0 - 7.5 * k, y - 62, x0 - 7.5 * k, y - 20, DIM, 1, 'stroke-dasharray="4 3"')
            out += label(x0 + 120, y + 6, "Leg", 14, INK) + label(x0 - 54, y + 5, "Heel", 12, INK)
            out += down(y - t, y + t, x0 + 182, "4")
        else:
            out += f'<path d="M{x0 + 150} {y}A150 150 0 0 0 {x0 + 129.9} {y - 75}" fill="none" stroke="{DIM}" stroke-width="1.4"/>' + line(x0 + 24, y, x0 + 160, y, DIM, 1, 'stroke-dasharray="4 3"') + label(x0 + 158, y - 32, "30°", 16, anchor="start")
            out += label(x0 - 66, y + 5.5 * k + 48, "The heel touches the panel", 14) + line(x0 - 64, y + 5.5 * k + 34, x0 - 50, y + 5.5 * k + 3, DIM, 1.2)
    return svg(790, 260, out)


def marble():
    k, x0, base = 4.4, 250, 400                            # front / back 0 is at x0 + 42 * k; the plate is at y = base
    X = lambda v: round(x0 + (v + 42) * k, 1)
    Y = lambda v: round(base - v * k, 1)
    box = lambda a, b, c, d, fill, sw=2: f'<rect x="{X(a)}" y="{Y(d)}" width="{round((b - a) * k, 1)}" height="{round((d - c) * k, 1)}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
    import math
    slope = math.tan(math.radians(10))
    low = lambda v: 3 + (v + 42) * slope                   # the floor of the ramp
    back = -11.8                                           # where the ramp ends
    out = box(-10 - 6, 20, 48.2, 72, "#bfe0e3") + box(-7, 11, 48.2, 72, "#fff", 1.2)        # tower and its hole (shortened)
    out += box(-10, -7, 47, 56, "#8ea0c8", 1.4) + box(11, 14, 47, 56, "#8ea0c8", 1.4)
    out += f'<path d="M{X(-42)} {Y(0)}H{X(42)}V{Y(48)}H{X(11)}V{Y(44.8)}H{X(38)}V{Y(28)}H{X(-13)}V{Y(low(back))}L{X(-42)} {Y(3)}z" fill="#a9b7d8" stroke="{INK}" stroke-width="2"/>'
    out += f'<path d="M{X(-42)} {Y(48)}H{X(-7)}V{Y(44.8)}H{X(-42)}z" fill="#a9b7d8" stroke="{INK}" stroke-width="2"/>'
    top = lambda v: low(v) + 17 / math.cos(math.radians(10))
    out += f'<path d="M{X(-42)} {Y(28)}H{X(-31)}V{Y(top(-31))}L{X(-42)} {Y(top(-42))}z" fill="#a9b7d8" stroke="{INK}" stroke-width="2"/>'
    out += box(-42, -7, 28.4, 44.4, "#f6dd7a") + box(11, 37, 28.4, 44.4, "#f6dd7a") + box(-51, -42, 29.4, 43.4, "#e58b84", 1.6)
    out += box(-92.4, -42.4, 0, 3, "#9fcfa8") + box(-92.4, -89.4, 0, 16, "#9fcfa8")
    for v, z in ((2, 36.1), (2, 52.1), (2, 68.1)):
        out += f'<circle cx="{X(v)}" cy="{Y(z)}" r="{8 * k}" fill="#cfd8e3" stroke="{INK}" stroke-width="1.8"/>'
    out += f'<circle cx="{X(-22)}" cy="{Y(low(-22) + 8.2)}" r="{8 * k}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="5 4"/>'
    out += across(X(-22), X(2), Y(-5), "24", False) + line(X(-22), Y(28), X(-22), Y(-7), DIM, 1, 'stroke-dasharray="4 3"') + line(X(2), Y(28), X(2), Y(-7), DIM, 1, 'stroke-dasharray="4 3"')
    out += down(Y(44.4), Y(28.4), X(37) + 46, "16") + line(X(37), Y(44.4), X(37) + 52, Y(44.4), DIM, 1, 'stroke-dasharray="4 3"') + line(X(37), Y(28.4), X(37) + 52, Y(28.4), DIM, 1, 'stroke-dasharray="4 3"')
    out += down(Y(48), Y(0), X(42) + 76, "48") + label(X(2), Y(36.1) + 5, "16", 15)
    for x, y, t, a in ((X(23), Y(60), "Tower", "start"), (X(24), Y(35), "Slider", "middle"), (X(20), Y(12), "Base", "middle"), (X(-67), Y(8), "Tray", "middle"), (X(-46.5), Y(47), "Knob", "middle"), (X(-25), Y(35), "Slider", "middle")):
        out += label(x, y, t, 15, INK, a)
    out += label(X(-44), Y(18), "Ramp, 10 degrees", 14, DIM, "end") + line(X(-44) + 3, Y(18) - 4, X(-37), Y(9), DIM, 1.2)
    return svg(790, 450, out)


def make(folder):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page(device_scale_factor=3)
        for name, draw in (("drawing-stand", stand), ("drawing-hinge", hinge), ("drawing-marble", marble)):
            page.set_content(f'<body style="margin:0">{draw()}</body>')
            page.locator("svg").screenshot(path=str(folder / f"{name}.png"))
        browser.close()


if __name__ == "__main__":
    import pathlib
    import sys
    make(pathlib.Path(sys.argv[1]))
