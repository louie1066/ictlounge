"""Shared drawing helpers for the course section pictures (the picture beside the lesson links on a course page).

Each course has its own script (scripts/make_<course>_section_pictures.py) that imports this file. Every picture is
480 x 340 with a transparent background (the page puts it on a white card in light mode and a soft grey-blue card in
dark mode), text of 16px or more, and one palette. A script draws the pictures into images/<course>/ and then calls
patch_course() to write the matching "picture" entries (file, size, alt text) into content/<course>/course.json.
Never hand-edit the SVG files: change the script and run it again.
"""
import math
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 480, 340
INK, LINE = "#1e293b", "#475569"
BLUE = ("#dbeafe", "#1d4ed8")
AMBER = ("#fef3c7", "#b45309")
GREEN = ("#dcfce7", "#15803d")
RED = ("#fee2e2", "#b91c1c")
GREY = ("#e2e8f0", "#475569")
WHITE = ("#ffffff", "#94a3b8")
PURPLE = ("#ede9fe", "#6d28d9")
MONO = "Consolas, 'DejaVu Sans Mono', monospace"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Pic:
    def __init__(self, title):
        self.title = title
        self.parts = []
        self.defs = []

    # ---- shapes
    def rect(self, x, y, w, h, col, rx=6, sw=3, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col[0]}" stroke="{col[1]}" stroke-width="{sw}"{d}/>')

    def para(self, x, y, w, h, col, slant=12):
        pts = f"{x + slant},{y} {x + w},{y} {x + w - slant},{y + h} {x},{y + h}"
        self.parts.append(f'<polygon points="{pts}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>')

    def diamond(self, cx, cy, hw, hh, col):
        self.parts.append(f'<polygon points="{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>')

    def circle(self, cx, cy, r, col, sw=3):
        self.parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col[0]}" stroke="{col[1]}" stroke-width="{sw}"/>')

    def poly(self, pts, col, sw=3, close=True):
        s = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        fill = col[0] if close else "none"
        self.parts.append(f'<{tag} points="{s}" fill="{fill}" stroke="{col[1]}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')

    def path(self, d, stroke=LINE, fill="none", sw=3, dash=None):
        dd = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{dd}/>')

    def raw(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=18, bold=False, mono=False, anchor="middle", fill=INK, extra=""):
        fam = f' font-family="{MONO}" xml:space="preserve"' if mono else ""
        wt = ' font-weight="700"' if bold else ""
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fam}{wt}{extra}>{esc(s)}</text>')

    def line(self, d, arrow=True, both=False, dash=None, stroke=LINE):
        end = ' marker-end="url(#a)"' if arrow else ""
        if both:
            end += ' marker-start="url(#a)"'
        dd = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="3" stroke-linejoin="round"{dd}{end}/>')

    # ---- bigger pieces
    def window(self, x, y, w, h, bar=22, fill="#ffffff"):
        """A browser window: white page, grey title bar with three dots. Returns the y where the page starts."""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{LINE}" stroke-width="3"/>')
        self.parts.append(f'<path d="M{x + 1.5} {y + bar}V{y + 9}a7.5 7.5 0 0 1 7.5 -7.5H{x + w - 9}a7.5 7.5 0 0 1 7.5 7.5V{y + bar}Z" fill="{GREY[0]}" stroke="none"/>')
        self.parts.append(f'<path d="M{x} {y + bar}H{x + w}" stroke="{LINE}" stroke-width="2"/>')
        for k, c in enumerate(("#ef4444", "#f59e0b", "#22c55e")):
            self.parts.append(f'<circle cx="{x + 14 + k * 16}" cy="{y + bar / 2}" r="4.5" fill="{c}"/>')
        return y + bar

    def code(self, x, y, w, lines, size=17, pad=10, col=GREY, lh=None):
        """A grey code box. Returns its height."""
        lh = lh or round(size * 1.4)
        h = pad * 2 + lh * len(lines) - (lh - size) + 2
        self.rect(x, y, w, h, col, 8, 2)
        for i, ln in enumerate(lines):
            self.text(x + pad + 2, y + pad + size - 2 + i * lh, ln, size, mono=True, anchor="start")
        return h

    def console(self, x, y, w, lines, size=17, pad=12):
        """A dark console panel. lines are (text, kind) with kind 'in' (white) or 'out' (green)."""
        lh = round(size * 1.5)
        h = pad * 2 + lh * len(lines) - 4
        self.rect(x, y, w, h, ("#1e293b", "#0f172a"), 8, 2)
        for i, (ln, kind) in enumerate(lines):
            self.text(x + pad, y + pad + size - 1 + i * lh, ln, size, mono=True, anchor="start", fill="#e2e8f0" if kind == "in" else "#86efac")
        return h

    def tick(self, x, y, r=11):
        self.circle(x, y, r, GREEN, 2)
        self.path(f"M{x - r * .45} {y + r * .05}L{x - r * .1} {y + r * .45}L{x + r * .5} {y - r * .4}", GREEN[1], sw=3)

    def turtle(self, cx, cy, angle=0, s=16):
        """A top-down turtle pointing up when angle is 0 (angle is clockwise degrees)."""
        g = ['<g transform="translate(%.1f %.1f) rotate(%.1f)" fill="#86efac" stroke="#15803d" stroke-width="2.5" stroke-linejoin="round">' % (cx, cy, angle)]
        for sx in (-1, 1):
            for sy in (-1, 1):
                g.append(f'<circle cx="{sx * .62 * s:.1f}" cy="{sy * .5 * s:.1f}" r="{.24 * s:.1f}"/>')
        g.append(f'<path d="M{-.18 * s:.1f} {.8 * s:.1f}L0 {1.15 * s:.1f}L{.18 * s:.1f} {.8 * s:.1f}Z"/>')
        g.append(f'<circle cx="0" cy="{-.85 * s:.1f}" r="{.3 * s:.1f}"/>')
        g.append(f'<ellipse cx="0" cy="0" rx="{.6 * s:.1f}" ry="{.8 * s:.1f}"/>')
        g.append(f'<path d="M0 {-.5 * s:.1f}V{.5 * s:.1f}M{-.38 * s:.1f} 0H{.38 * s:.1f}" fill="none" stroke-width="1.8"/>')
        g.append("</g>")
        self.parts.append("".join(g))

    def arc_arrow(self, cx, cy, r, a0, a1, arrow=True):
        """A circular arrow drawn clockwise from angle a0 to a1 (degrees, 0 = up, clockwise)."""
        def pt(a):
            return cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))
        (x0, y0), (x1, y1) = pt(a0), pt(a1)
        large = 1 if (a1 - a0) % 360 > 180 else 0
        self.line(f"M{x0:.1f} {y0:.1f}A{r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}", arrow=arrow)

    # ---- output
    def svg(self):
        defs = "".join(self.defs)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial, Helvetica, sans-serif">\n'
                f'  <title>{esc(self.title)}</title>\n'
                '  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
                f'<path d="M0 0L10 5L0 10z" fill="{LINE}"/></marker>{defs}</defs>\n  '
                + "\n  ".join(self.parts) + "\n</svg>\n")


class Course:
    """Collects the pictures of one course, writes the SVG files and patches content/<slug>/course.json."""

    def __init__(self, slug):
        self.slug = slug
        self.out = ROOT / "images" / slug
        self.out.mkdir(parents=True, exist_ok=True)
        self.entries = {}

    def add(self, number, name, pic):
        (self.out / name).write_text(pic.svg(), encoding="utf-8")
        self.entries[number] = {"src": f"{self.slug}/{name}", "width": W, "height": H, "alt": pic.title}

    def patch(self):
        if self.slug.startswith(("logic-course", "flowchart-course")):   # light, shade and arrow heads, as in the diagrams of these courses
            subprocess.run(["node", str(ROOT / "scripts" / "finish_diagrams.js"), *(str(ROOT / "images" / e["src"]) for e in self.entries.values())], check=True)
        path = ROOT / "content" / self.slug / "course.json"
        s = path.read_text(encoding="utf-8")
        s = re.sub(r'[ ]*"picture": \{[^{}]*\},\n', "", s)          # remove earlier entries, then insert fresh ones
        s = re.sub(r'\n[ ]*"picture": \{[^{}]*\},', "", s)
        for n, pc in sorted(self.entries.items()):
            pat = re.compile(r'("number":\s*%d,)' % n)
            assert len(pat.findall(s)) == 1, f"{self.slug}: section {n} marker found {len(pat.findall(s))} times"
            alt = pc["alt"].replace("\\", "\\\\").replace('"', '\\"')
            entry = (f'\\1\n     "picture": {{"src": "{pc["src"]}", "width": {pc["width"]}, "height": {pc["height"]},\n'
                     f'                 "alt": "{alt}"}},')
            s = pat.sub(entry, s)
        import json
        json.loads(s)                                                 # must still be valid JSON
        path.write_text(s, encoding="utf-8")
        print(f"{self.slug}: {len(self.entries)} pictures written, course.json patched")
