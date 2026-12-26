"""Drawing helpers for the Data Analysis Basic diagrams (images/data-course/). Same look as the Excel courses: white background, thick lines, text of 17px or more.
Text that is too wide for its box stops the script, so nothing can stick out."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, GREEN, AMBER, RED, svg, text as _text, box, arrow  # noqa: E402
from make_excel_diagrams import grid, t, XL, GREY_BOX, WHITE_BOX  # noqa: E402
from PIL import ImageFont  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "data-course"
PURPLE = ("#ede9fe", "#6d28d9")
COLS = (BLUE, GREEN, AMBER, PURPLE, RED, GREY_BOX)
DOT, HOT, PALE = "#1d4ed8", "#c2410c", "#cbd5e1"
_f = {}


def width(s, size, bold=False):
    key = (size, bold)
    if key not in _f:
        _f[key] = ImageFont.truetype(f"/usr/share/fonts/truetype/liberation/LiberationSans-{'Bold' if bold else 'Regular'}.ttf", size)
    return _f[key].getlength(str(s))


def fit(x, y, s, w, size=21, bold=False, **kw):
    """Text at x, y that gets smaller (never under 17px) until it is at most w wide."""
    while width(s, size, bold) > w and size > 17:
        size -= 1
    assert width(s, size, bold) <= w, f"too wide ({width(s, size, bold):.0f} > {w}): {s}"
    return _text(x, y, str(s), size=size, bold=bold, **kw)


def lines(cx, cy, rows, w, size=20, gap=26, bold0=True, **kw):
    """Lines of text in the middle of a box: the first one bold."""
    top = cy - (len(rows) - 1) * gap / 2 + size * 0.35
    return [fit(cx, round(top + k * gap, 1), s, w, size + (2 if k == 0 and bold0 and len(rows) > 1 else 0), **{"bold": bold0 and k == 0, **kw}) for k, s in enumerate(rows)]


def write(name, alt, title, parts, w=640, h=480):
    OUT.mkdir(parents=True, exist_ok=True)
    head = [fit(w / 2, 38, title, w - 32, 25, True)] if title else []
    (OUT / f"{name}.svg").write_text(svg(alt, head + parts, h=h, w=w), encoding="utf-8")


def foot(s, col=AMBER, y=412):
    return [box(24, y, 592, 46, col, rx=10, sw=2), fit(320, y + 30, s, 570, 20, True)]


def rows(items, top=62, high=None, note=None, left=200):
    """A list of boxes: (head, line, line 2) with the head on the left."""
    n, end = len(items), 400 if note else 456
    high = high or (end - top - (n - 1) * 12) / n
    out = []
    for k, (head, *rest) in enumerate(items):
        y, c = top + k * (high + 12), COLS[k % len(COLS)]
        out += [box(24, y, 592, high, c, rx=12, sw=3), box(24, y, left, high, (c[1], c[1]), rx=12, sw=3), *lines(24 + left / 2, y + high / 2, head.split("|"), left - 16, 21, 25, True, fill="#ffffff")]
        out += lines(24 + left + (592 - left) / 2, y + high / 2, list(rest), 592 - left - 24, 20, 27, len(rest) > 1)
    return out + (foot(note) if note else [])


def flow(items, y=110, high=240, note=None, extra=()):
    """Boxes from left to right with arrows. item: list of lines."""
    n = len(items)
    gap = 30
    w = (592 - (n - 1) * gap) / n
    out = []
    for k, it in enumerate(items):
        x = 24 + k * (w + gap)
        out += [box(x, y, w, high, COLS[k % len(COLS)], rx=12, sw=3), *lines(x + w / 2, y + high / 2, list(it), w - 12, 20, 27)]
        if k < n - 1:
            out.append(arrow(f"M{x + w + 3} {y + high / 2}H{x + w + gap - 3}", color=LINE))
    return out + list(extra) + (foot(note) if note else [])


def two(a, b, note=None, top=62, high=330):
    """Two panels side by side: (colour, heading, parts or list of lines)."""
    out = []
    for k, (col, head, body) in enumerate((a, b)):
        x = 24 + k * 304
        out += [box(x, top, 288, high, col, rx=12, sw=3), fit(x + 144, top + 36, head, 264, 23, True)]
        out += lines(x + 144, top + 40 + (high - 40) / 2, body, 264, 20, 34, False) if isinstance(body, list) and body and isinstance(body[0], str) and not body[0].startswith("<") else body
    return out + (foot(note) if note else [])


def bars(x, y, w, h, vals, names=None, hot=None, base=0, top=None, labels=True, colour=DOT, size=17):
    """A small column chart in a box. base: where the axis starts."""
    top = top or max(vals)
    bw = w / len(vals)
    out = [f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="2.5"/>']
    for k, v in enumerate(vals):
        bh = (v - base) / (top - base) * h * 0.86
        bx = x + k * bw + bw * 0.16
        out.append(f'<rect x="{bx:.1f}" y="{y + h - bh:.1f}" width="{bw * 0.68:.1f}" height="{bh:.1f}" fill="{HOT if k == hot else colour if hot is None else PALE}"/>')
        if labels:
            out.append(_text(round(bx + bw * 0.34, 1), round(y + h - bh - 6, 1), str(v), size=size, bold=True))
        if names:
            out.append(fit(bx + bw * 0.34, y + h + 21, names[k], bw + 6, size))
    return out


def dots(x, y, w, h, pts, mx, my, line=None, hot=()):
    out = [f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{INK}" stroke-width="2.5"/>']
    if line:
        a, b = line
        out.append(f'<path d="M{x} {y + h - a / my * h:.1f}L{x + w} {y + h - b / my * h:.1f}" stroke="{HOT}" stroke-width="3" stroke-dasharray="8 6"/>')
    for k, (px, py) in enumerate(pts):
        out.append(f'<circle cx="{x + px / mx * w:.1f}" cy="{y + h - py / my * h:.1f}" r="7" fill="{HOT if k in hot else DOT}" stroke="#ffffff" stroke-width="1.5"/>')
    return out


def tick(x, y, ok=True, s=1.0):
    d = f"M{x} {y}l{8 * s} {9 * s}l{16 * s} {-20 * s}" if ok else f"M{x} {y - 9 * s}l{18 * s} {18 * s}m0 {-18 * s}l{-18 * s} {18 * s}"
    return f'<path d="{d}" fill="none" stroke="{"#15803d" if ok else "#b91c1c"}" stroke-width="{5 * s}" stroke-linecap="round" stroke-linejoin="round"/>'


def cells(rows_, head=True):
    """{"A1": t(...)} from rows of text; numbers go to the right."""
    out = {}
    for r, line in enumerate(rows_, 1):
        for c, v in enumerate(line):
            if v != "":
                out[f"{chr(65 + c)}{r}"] = t(str(v), "right" if str(v).replace(".", "").replace("%", "").replace(",", "").lstrip("$-").isdigit() else "left", head and r == 1)
    return out


def table_pic(x, y, rows_, w, rh=38, size=18, **kw):
    n = len(rows_[0])
    cw = (w - 36) / n
    return grid(x, y, n, len(rows_), cw=cw, rh=rh, hw=36, hh=28, size=size, cells=cells(rows_), **kw)[0]
