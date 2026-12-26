"""Building blocks for the diagrams of Data Analysis Intermediate, Sections 2 to 10 (640 x 480, the look of scripts/make_sql_diagrams.py).
A section script has PICS = {name: (alt text, parts)}; scripts/make_data_course2_pics.py writes them. fits() stops the build if a text is wider than its place."""
import re
import sys
from make_sql_diagrams import LINE, BLUE, PURPLE, GREEN, AMBER, RED, GREY, HEAD, text as _text, box, arrow, panel, code_lines, KW, NAME, STR, NUM   # noqa: F401
from make_sql_diagrams import grid as _grid

WHITE = ("#ffffff", LINE)


def text(x, y, s, **how):
    return _text(x, y, str(s), **how)   # numbers such as 0 and 1 are drawn too


WORDS = r"SELECT|FROM|WHERE|GROUP BY|HAVING|ORDER BY|LIMIT|OFFSET|CASE|WHEN|THEN|ELSE|END|AS|AND|OR|NOT|IS|NULL|LEFT|JOIN|ON|OVER|WITH|DESC|UNION ALL|CREATE|VIEW|INSERT|INTO|SUM|COUNT|AVG|ROUND|LAG|RANK|COALESCE|TRIM|LOWER|REPLACE|CAST|INTEGER|BETWEEN|ROWS|PRECEDING|CURRENT|ROW"


def fits(s, size, room, mono=False, bold=False):
    if len(s) * size * (0.6 if mono else 0.54 if bold else 0.51) > room:
        print("WIDE TEXT", repr(s), "size", size, "room", room, file=sys.stderr)


def title(s):
    fits(s, 26, 620, bold=True)
    return [text(320, 38, s, size=26, bold=True)]


def foot(s, y=416, col=AMBER, size=21):
    fits(s, size, 596, bold=True)
    return [box(16, y, 608, 50, col, rx=10), text(320, y + 32, s, size=size, bold=True)]


def tab(x, y, head, rows, widths, hl=None, name=None, size=17, rh=34):
    for r in [head] + rows:
        for v, w in zip(r, widths):
            fits(str(v), size, w - 8, mono=r is head)
    return ([text(x + sum(widths) / 2, y - 12, name, size=19, bold=True)] if name else []) + _grid(x, y, head, rows, widths, size=size, rh=rh, hl=hl or {})


def note(x, y, w, h, col, head, *lines, size=18):
    """A coloured box with a bold first line and plain lines under it, all in the middle"""
    n = len(lines)
    top = y + (h - (24 + n * (size + 7))) / 2 + 20
    fits(head, 20, w - 10, bold=True)
    out = [box(x, y, w, h, col, rx=10), text(x + w / 2, top, head, size=20, bold=True, fill=col[1])]
    for k, s in enumerate(lines):
        fits(s, size, w - 10)
        out.append(text(x + w / 2, top + (k + 1) * (size + 8), s, size=size))
    return out


def lines(items, y=66, h=None, gap=12, end=400, split=200):
    """Full-width rows: (colour, name, explanation) with the name on the left"""
    h = h or (end - y - gap * (len(items) - 1)) / len(items)
    out = []
    for k, (col, a, b) in enumerate(items):
        yy = y + k * (h + gap)
        fits(a, 20, split - 14, bold=True)
        out += [box(16, yy, 608, h, col, rx=10), text(32, yy + h / 2 + 7, a, size=20, bold=True, anchor="start", fill=col[1])]
        parts = b.split("\n")
        for j, s in enumerate(parts):
            fits(s, 18, 608 - split - 8)
            out.append(text(16 + split, yy + h / 2 + 7 + (j - (len(parts) - 1) / 2) * 24, s, size=18, anchor="start"))
    return out


def code(x, y, w, src, size=17):
    rows = src.strip("\n").split("\n")
    lh = size * 1.5
    out = [panel(x, y, w, lh * len(rows) + 16)]
    segs = []
    for r in rows:
        fits(r, size, w - 24, mono=True)
        seg = []
        for m in re.finditer(rf"('[^']*')|\b({WORDS})\b|(\b\d+(?:\.\d+)?\b)|(\s+|\w+|[^\w\s])", r):
            seg.append((m.group(0), STR if m.group(1) else KW if m.group(2) else NUM if m.group(3) else NAME))
        segs.append(seg)
    return out + code_lines(x + 12, y + lh * 0.72 + 8, segs, size=size)


def bars(x, y, w, h, data, room=130, size=17, fmt="{:,}", top=None):
    """Horizontal bars: (label, value, colour)"""
    top = top or max(v for _, v, _ in data)
    rh = h / len(data)
    out = []
    for k, (label, v, col) in enumerate(data):
        yy = y + k * rh
        ww = (w - room - 80) * v / top
        fits(label, size, room - 4)
        out += [text(x + room - 8, yy + rh / 2 + 6, label, size=size, anchor="end"), f'<rect x="{x + room}" y="{yy + rh * 0.14:.1f}" width="{ww:.1f}" height="{rh * 0.72:.1f}" rx="3" fill="{col[0]}" stroke="{col[1]}" stroke-width="2"/>',
                text(x + room + ww + 8, yy + rh / 2 + 6, fmt.format(v), size=size, bold=True, anchor="start")]
    return out


def columns(x, y, w, h, values, col, labels=None, gap=0, size=15, marks=None, top=None):
    """Columns that stand on a base line (a histogram with gap 0). marks: {index: colour}"""
    top = top or max(values)
    cw = w / len(values)
    out = []
    for k, v in enumerate(values):
        c = (marks or {}).get(k, col)
        hh = h * v / top
        out.append(f'<rect x="{x + k * cw + gap / 2:.1f}" y="{y + h - hh:.1f}" width="{cw - gap:.1f}" height="{hh:.1f}" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.5"/>')
    out.append(f'<path d="M{x} {y + h}H{x + w}" stroke="{LINE}" stroke-width="2"/>')
    for k, s in enumerate(labels or []):
        if s != "":
            out.append(text(x + (k + 0.5) * cw, y + h + size + 5, s, size=size))
    return out


def follow(x, y, w, h, series, col, lo=None, hi=None, sw=3, dots=False, dash=""):
    """A line through the values"""
    vals = [v for v in series if v is not None]
    lo, hi = min(vals) if lo is None else lo, max(vals) if hi is None else hi
    pts = [(x + w * k / (len(series) - 1), y + h - h * (v - lo) / (hi - lo)) for k, v in enumerate(series) if v is not None]
    out = [f'<path d="M{" L".join(f"{a:.1f} {b:.1f}" for a, b in pts)}" fill="none" stroke="{col[1]}" stroke-width="{sw}" stroke-linejoin="round"{f" stroke-dasharray=\"{dash}\"" if dash else ""}/>']
    return out + ([f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.5" fill="{col[1]}"/>' for a, b in pts] if dots else [])


def dots(x, y, w, h, points, col, xr, yr, r=3.5):
    return [f'<circle cx="{x + w * (a - xr[0]) / (xr[1] - xr[0]):.1f}" cy="{y + h - h * (b - yr[0]) / (yr[1] - yr[0]):.1f}" r="{r}" fill="{col[0]}" stroke="{col[1]}" stroke-width="1.5"/>' for a, b in points]


def axes(x, y, w, h, across="", up=""):
    return ([f'<path d="M{x} {y}V{y + h}H{x + w}" fill="none" stroke="{LINE}" stroke-width="2"/>'] + ([text(x + w / 2, y + h + 24, across, size=17)] if across else [])
            + ([f'<text x="{x - 10}" y="{y + h / 2}" font-size="17" text-anchor="middle" fill="{LINE}" transform="rotate(-90 {x - 10} {y + h / 2})">{up}</text>'] if up else []))


def boxplot(x, y, w, h, five, col, top, out=()):
    """five: smallest, Q1, median, Q3, largest inside the fences. top: the value at the right end"""
    at = lambda v: x + w * v / top
    a, q1, m, q3, b = map(at, five)
    c = y + h / 2
    return ([f'<path d="M{a:.1f} {c}H{q1:.1f}M{q3:.1f} {c}H{b:.1f}M{a:.1f} {c - 12}V{c + 12}M{b:.1f} {c - 12}V{c + 12}" stroke="{col[1]}" stroke-width="3"/>', f'<rect x="{q1:.1f}" y="{y}" width="{q3 - q1:.1f}" height="{h}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>',
             f'<path d="M{m:.1f} {y}V{y + h}" stroke="{col[1]}" stroke-width="5"/>'] + [f'<circle cx="{at(v):.1f}" cy="{c}" r="5" fill="none" stroke="{col[1]}" stroke-width="2"/>' for v in out])


__all__ = ["LINE", "BLUE", "PURPLE", "GREEN", "AMBER", "RED", "GREY", "WHITE", "text", "box", "arrow", "title", "foot", "tab", "note", "lines", "code", "bars", "columns", "follow", "dots", "axes", "boxplot", "fits"]
