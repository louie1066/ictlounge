"""The four technical drawings of guide 4, drawn from the same numbers as the steps. build.py calls make(SHOTS)."""
from drawings3 import DIM, INK, SOFT, across, down, label, line, svg

DASH = 'stroke-dasharray="4 3"'


def drawer():
    k, x0, y0 = 2.1, 150, 66                              # the left back corner of the inside
    X = lambda v: round(x0 + (v + 100) * k, 1)
    Y = lambda v: round(y0 + (80 - v) * k, 1)
    box = lambda a, b, c, d, fill: f'<rect x="{X(a)}" y="{Y(d)}" width="{round((b - a) * k, 1)}" height="{round((d - c) * k, 1)}" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>'
    out = f'<rect x="{X(-103)}" y="{Y(83)}" width="{206 * k}" height="{166 * k}" fill="#d5dbe1" stroke="{INK}" stroke-width="2"/>' + box(-100, 100, -80, 80, "#fff")
    out += "".join(box(*b, "#8dbce8") for b in ((-99.5, 99.5, 27, 30), (-99.5, -96.5, 15, 27), (96.5, 99.5, 15, 27), (-22.9, -19.9, 21, 27), (-16.1, -13.1, 21, 27), (40.1, 43.1, 21, 27), (46.9, 49.9, 21, 27)))
    for c in (-18, 45):
        out += box(c - 1.5, c + 1.5, -79.5, 26.5, "#f6b56b") + box(c + 1.5, c + 13.5, -79.5, -76.5, "#f6b56b")
    out += across(X(-100), X(100), y0 - 24, "A = 200") + down(Y(80), Y(-80), X(100) + 34, "B = 160") + down(Y(80), Y(30), X(-60), "D = 50")
    out += label(X(20), Y(46), "Back strip", 16, INK)
    out += label(X(-62), Y(-20), "Space 1", 16, INK) + label(X(13.5), Y(-20), "Space 2", 16, INK) + label(X(73), Y(-20), "Space 3", 16, INK)
    y = Y(-83) + 28
    out += across(X(-18), X(0), y, "18", False) + across(X(0), X(45), y, "45", False) + line(X(0), Y(-76), X(0), y + 6, DIM, 1, DASH) + label(X(0), y + 42, "Middle of the drawer = 0", 14)
    out += label(X(-103) - 10, Y(28) + 5, "Long wall", 15, INK, "end") + line(X(-103) - 7, Y(28), X(-98), Y(28), INK, 1)
    return svg(790, 500, out + label(X(0), Y(80) + 20, "Back of the drawer", 14, INK))


def remote():
    k, cx, cy = 8.5, 330, 185
    def rect(w, d, r, fill, extra=""):
        return f'<rect x="{cx - w * k / 2}" y="{cy - d * k / 2}" width="{w * k}" height="{d * k}" rx="{r * k}" fill="{fill}" stroke="{INK}" stroke-width="2" {extra}/>'
    out = rect(56, 30, 12, "#a9d6dc") + rect(46, 20, 7, "#fff") + rect(44, 18, 6, "#c9d0d8")
    out += label(cx, cy + 6, "Remote", 18, INK) + across(cx - 28 * k, cx + 28 * k, cy - 15 * k - 18, "56") + across(cx - 22 * k, cx + 22 * k, cy + 9 * k - 12, "44") + across(cx - 23 * k, cx + 23 * k, cy + 15 * k + 22, "46", False)
    for s in (-1, 1):
        out += line(cx + s * 23 * k, cy, cx + s * 23 * k, cy + 15 * k + 28, DIM, 1, DASH)
    out += down(cy - 15 * k, cy + 15 * k, cx - 28 * k - 24, "30", False) + down(cy - 10 * k, cy + 10 * k, cx + 28 * k + 24, "20") + down(cy - 9 * k, cy + 9 * k, cx - 17 * k, "18")
    for s in (-1, 1):
        out += line(cx + 16 * k, cy + s * 10 * k, cx + 28 * k + 30, cy + s * 10 * k, DIM, 1, DASH)
    a = .7071
    for w, d, r, t, y in ((56, 30, 12, "Body: R 12", 62), (46, 20, 7, "Pocket: R 7", 92), (44, 18, 6, "Remote: R 6", 122)):
        px, py = cx + (w / 2 - r + r * a) * k, cy - (d / 2 - r + r * a) * k
        out += line(px, py, 648, y - 5, DIM, 1.1) + f'<circle cx="{px}" cy="{py}" r="3" fill="{DIM}"/>' + label(654, y, t, 15, DIM, "start")
    return svg(790, 385, out)


def knob():
    k, cy, out = 34, 165, ""
    for cx, r, f, name, a, b, fill in ((215, 3, 1.5, "Shaft", "6", "4.5", "#c9d0d8"), (560, 3.2, 1.7, "Hole in the knob", "6.4", "4.9", "#fff")):
        h = (r * r - f * f) ** .5
        d = lambda r, f: f"M{cx - (r * r - f * f) ** .5 * k} {cy - f * k}H{cx + (r * r - f * f) ** .5 * k}A{r * k} {r * k} 0 1 1 {cx - (r * r - f * f) ** .5 * k} {cy - f * k}z"
        if r > 3:
            out += f'<rect x="{cx - 4.1 * k}" y="{cy - 3.1 * k}" width="{8.2 * k}" height="{6.9 * k}" rx="14" fill="#aab6d3" stroke="{INK}" stroke-width="2"/>'
        out += f'<path d="{d(r, f)}" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
        if r > 3:
            out += f'<path d="{d(3, 1.5)}" fill="none" stroke="{INK}" stroke-width="1.3" {DASH}/>'
        out += label(cx, 30, name, 17, INK, extra='font-weight="700"') + across(cx - r * k, cx + r * k, cy + 4 * k + 10, a, False)
        for s in (-1, 1):
            out += line(cx + s * r * k, cy, cx + s * r * k, cy + 4 * k + 16, DIM, 1, DASH)
        x = cx - (4.1 * k if r > 3 else r * k) - 22
        out += down(cy - f * k, cy + r * k, x, b, False) + line(x - 6, cy - f * k, cx - h * k, cy - f * k, DIM, 1, DASH) + line(x - 6, cy + r * k, cx, cy + r * k, DIM, 1, DASH)
        out += down(cy - f * k, cy, cx + .9 * k, f"{f:g}") + line(cx - 12, cy, cx + 12, cy, INK, 1) + line(cx, cy - 12, cx, cy + 12, INK, 1)
    return svg(790, 365, out + label(215, 54, "flat side", 14) + line(215, 60, 215, cy - 1.5 * k - 3, DIM, 1) + label(560, 54, "gap of 0.2 on each side", 14))


def tab(X, Y, k, r, n, a, b, fill, turn=False):
    """A round end with a neck, as one outline. Centre at a; the neck starts at b."""
    e = (r * r - n * n) ** .5
    if turn:            # along y
        s = 1 if a > b else -1
        return f'<path d="M{X(-n)} {Y(b)}V{Y(a - s * e)}A{r * k} {r * k} 0 1 {1 if s > 0 else 0} {X(n)} {Y(a - s * e)}V{Y(b)}z" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
    s = 1 if a > b else -1
    return f'<path d="M{X(b)} {Y(n)}H{X(a - s * e)}A{r * k} {r * k} 0 1 {1 if s > 0 else 0} {X(a - s * e)} {Y(-n)}H{X(b)}z" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'


def trays():
    k, cx, cy, O = 3.3, 210, 225, "#f6b56b"
    X, Y = (lambda v: round(cx + v * k, 1)), (lambda v: round(cy - v * k, 1))
    rect = lambda a, b, c, d, fill, r=0: f'<rect x="{X(a)}" y="{Y(d)}" width="{round((b - a) * k, 1)}" height="{round((d - c) * k, 1)}" rx="{r * k}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>'
    out = tab(X, Y, k, 3, 1.5, 43.5, 38, O) + tab(X, Y, k, 3, 1.5, 43.5, 38, O, True)
    out += rect(-39.8, 39.8, -39.8, 39.8, O, 5) + rect(-36.8, 36.8, -36.8, 36.8, "#fff", 2) + rect(-38, -30.8, -6, 6, O) + rect(-6, 6, -38, -30.8, O)
    out += f'<rect x="{X(-39)}" y="{Y(5.5)}" width="{2.6 * k}" height="{11 * k}" fill="{O}"/><rect x="{X(-5.5)}" y="{Y(-36.4)}" width="{11 * k}" height="{2.6 * k}" fill="{O}"/>'
    out += tab(X, Y, k, 3.4, 1.9, -36.5, -40.2, "#fff") + tab(X, Y, k, 3.4, 1.9, -36.5, -40.2, "#fff", True)
    out += line(X(-8), Y(0), X(8), Y(0), INK, 1) + line(X(0), Y(-8), X(0), Y(8), INK, 1)
    out += across(X(-39.8), X(39.8), Y(39.8) - 42, "79.6") + across(X(0), X(43.5), Y(18), "43.5") + line(X(43.5), Y(0), X(43.5), Y(20), DIM, 1, DASH) + line(X(0), Y(8), X(0), Y(20), DIM, 1, DASH)
    out += across(X(-36.5), X(0), Y(-18), "36.5", False) + line(X(-36.5), Y(0), X(-36.5), Y(-20), DIM, 1, DASH) + line(X(0), Y(-8), X(0), Y(-20), DIM, 1, DASH)
    out += label(X(0), Y(30), "Back", 15, INK) + label(X(0), Y(-39.8) + 24, "Front", 15, INK) + label(X(16), Y(42.5), "tab", 14) + label(X(-39.8) - 8, Y(-12), "socket", 14, DIM, "end") + label(X(-22), Y(9), "block", 14)
    # the joint, four times bigger: left tray with its tab, right tray with its socket. 0 is the middle between the two trays
    q, mx, my = 13.2, 575, 225
    U, V = (lambda v: round(mx + v * q, 1)), (lambda v: round(my - v * q, 1))
    big = lambda a, b, c, d, fill: f'<rect x="{U(a)}" y="{V(d)}" width="{round((b - a) * q, 1)}" height="{round((d - c) * q, 1)}" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>'
    G = "#a5d4ae"
    out += big(-3.2, -.2, -9.5, 9.5, O) + big(.2, 3.2, -9.5, 9.5, G) + big(.2, 9.2, -6, 6, G) + f'<rect x="{U(.4)}" y="{V(5.9)}" width="{3.4 * q}" height="{11.8 * q}" fill="{G}"/>'
    out += tab(U, V, q, 3.4, 1.9, 3.5, .1, "#fff") + tab(U, V, q, 3, 1.5, 3.5, -.3, O) + f'<rect x="{U(-.9)}" y="{V(1.44)}" width="{.8 * q}" height="{2.88 * q}" fill="{O}"/>'
    out += label(U(-3.2), V(9.5) - 34, "Left tray", 15, INK) + label(U(4.6), V(9.5) - 34, "Right tray", 15, INK)
    out += down(V(3), V(-3), U(9.2) + 20, "6") + down(V(3.4), V(-3.4), U(9.2) + 52, "6.8") + down(V(6), V(-6), U(9.2) + 92, "12", at=V(-4.6))
    for v, x in ((3, 26), (3.4, 58), (6, 98)):
        for s in (-1, 1):
            out += line(U(9.2 if v == 6 else 3.5), V(s * v), U(9.2) + x, V(s * v), DIM, .9, DASH)
    out += down(V(1.5), V(-1.5), U(-3.2) - 20, "3", False) + line(U(-3.2) - 26, V(1.5), U(-.2), V(1.5), DIM, .9, DASH) + line(U(-3.2) - 26, V(-1.5), U(-.2), V(-1.5), DIM, .9, DASH)
    out += across(U(.2), U(9.2), V(-9.5) + 20, "9", False) + across(U(-.2), U(.2), V(9.5) - 10, "0.4")
    return svg(830, 430, out)


def make(folder):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page(viewport={"width": 1000, "height": 700}, device_scale_factor=3)
        for name, draw in (("drawing-drawer", drawer), ("drawing-remote", remote), ("drawing-knob", knob), ("drawing-tray", trays)):
            page.set_content(f'<body style="margin:0">{draw()}</body>')
            page.locator("svg").screenshot(path=str(folder / f"{name}.png"))
        browser.close()


if __name__ == "__main__":
    import pathlib
    import sys
    make(pathlib.Path(sys.argv[1]))
