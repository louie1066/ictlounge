"""Draws the lesson diagrams of the Windows 11 course (images/windows-course/*.svg, 640 x 480) and its ten section pictures
(480 x 340), and puts the section pictures in content/windows-course/course.json (or in $WIN_OUT/course.json). Run it after
make_win_course.py. Never edit the SVG files: change this script and run it again, then
python3 scripts/fix_arrows.py --fix images/windows-course/*.svg
The icons are our own, read from js/win-icons.js (needs node), so the pictures match the practice PC."""
import json
import math
import os
import pathlib
import re
import subprocess

import section_pics_lib as L
from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, PURPLE, RED, ROOT, WHITE, Course, Pic

OUT = ROOT / "images" / "windows-course"
COURSE_DIR = pathlib.Path(os.environ.get("WIN_OUT", ROOT / "content" / "windows-course"))
ICONS = json.loads(subprocess.run(
    ["node", "-e", "global.window={};require(process.argv[1]);console.log(JSON.stringify(window.WinIcons))", str(ROOT / "js" / "win-icons.js")],
    check=True, capture_output=True, text=True).stdout)

NAVY = "#27406b"                       # our plain desktop background
ACCENT, EDGE, SOFT, MUTED = "#1d4ed8", "#94a3b8", "#f1f5f9", "#475569"
PANEL = ("#f8fafc", EDGE)
BAR = ("#e2e8f0", "#64748b")


class Art(Pic):
    """640 x 480 on its own white sheet, so it reads the same in light and dark mode."""
    size = (640, 480)
    sheet = True

    def __init__(self, title):
        super().__init__(title)
        if self.sheet:
            self.rect(0, 0, 640, 480, ("#ffffff", "#ffffff"), 8, 0)

    def markup(self):
        w, h = self.size
        return self.svg().replace(f'viewBox="0 0 {L.W} {L.H}" width="{L.W}" height="{L.H}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"')

    def save(self, name):
        (OUT / name).write_text(self.markup(), encoding="utf-8")

    # ---- reusable pieces
    def icon(self, name, x, y, size=24, col=INK):
        """One of the practice PC's icons; x, y is its top left corner."""
        m = re.match(r"<svg([^>]*)>(.*)</svg>$", ICONS[name], re.S)
        keep = " ".join(f"{k}='{v}'" for k, v in re.findall(r"([\w-]+)='([^']*)'", m[1])
                        if k in ("viewBox", "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin"))
        self.raw(f'<svg x="{x:g}" y="{y:g}" width="{size}" height="{size}" color="{col}" {keep}>{m[2]}</svg>')

    def arrow(self, d, col=LINE, both=False, dash=None, sw=3.5):
        mid = "a" + col[1:]
        if not any(f'id="{mid}"' in m for m in self.defs):
            self.defs.append(f'<marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{col}"/></marker>')
        start = f' marker-start="url(#{mid})"' if both else ""
        dd = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"{dd} marker-end="url(#{mid})"{start}/>')

    def leader(self, d, x, y, col=ACCENT):
        """A label line that ends in a dot on the thing it names."""
        self.path(d, col, sw=2.5)
        self.circle(x, y, 4.5, (col, col), 1)

    def lines(self, x, y, items, size=20, bold=False, gap=None, **kw):
        for i, t in enumerate(items):
            self.text(x, y + i * (gap or round(size * 1.3)), t, size, bold, **kw)

    def badge(self, cx, cy, n, r=17):
        self.circle(cx, cy, r, (ACCENT, ACCENT), 1)
        self.text(cx, cy + 7, str(n), 20, True, fill="#ffffff")

    def window(self, x, y, w, h, title="", icon=None, bar=32, dark=False, buttons=True, size=18, border=EDGE, bw=2.5):
        """An app window. Returns the y where the page starts."""
        page, top, ink = ("#1f2937", "#374151", "#f8fafc") if dark else ("#ffffff", "#e2e8f0", INK)
        self.rect(x, y, w, h, (page, border), 10, bw)
        i = bw / 2
        self.raw(f'<path d="M{x + i} {y + bar}V{y + 10}a{10 - i} {10 - i} 0 0 1 {10 - i} {i - 10}H{x + w - 10}a{10 - i} {10 - i} 0 0 1 {10 - i} {10 - i}V{y + bar}Z" fill="{top}"/>')
        tx = x + 10
        if icon:
            self.icon(icon, tx, y + (bar - 20) / 2, 20, ink)
            tx += 26
        if title:
            self.text(tx, y + bar / 2 + size * .36, title, size, True, anchor="start", fill=ink)
        if buttons:
            for k, n in enumerate(("minimise", "maximise", "close")):
                self.icon(n, x + w - 66 + k * 21, y + (bar - 14) / 2, 14, ink)
        return y + bar

    def button(self, x, y, w, h, text="", main=False, size=18, icon=None, col=None):
        col = col or ((ACCENT, ACCENT) if main else ("#ffffff", EDGE))
        self.rect(x, y, w, h, col, 7, 2)
        ink = "#ffffff" if main else INK
        if icon and text:
            self.icon(icon, x + 8, y + (h - 20) / 2, 20, ink)
            self.text(x + 34, y + h / 2 + size * .36, text, size, anchor="start", fill=ink)
        elif icon:
            self.icon(icon, x + (w - 22) / 2, y + (h - 22) / 2, 22, ink)
        else:
            self.text(x + w / 2, y + h / 2 + size * .36, text, size, main, fill=ink)

    def item(self, cx, y, icon, name, s=56, size=18, fill=INK):
        """An icon with its name under it."""
        self.icon(icon, cx - s / 2, y, s)
        if name:
            self.text(cx, y + s + size + 2, name, size, fill=fill)

    def monitor(self, x, y, w, h, bg=NAVY, stand=True):
        """A screen in a dark frame; returns the inside as (x, y, w, h)."""
        if stand:
            self.rect(x + w / 2 - 14, y + h - 2, 28, 16, GREY, 2, 2)
            self.rect(x + w / 2 - 40, y + h + 12, 80, 9, GREY, 4, 2)
        self.rect(x, y, w, h, ("#334155", "#1e293b"), 8, 2)
        self.rect(x + 6, y + 6, w - 12, h - 12, (bg, bg), 3, 0)
        return x + 6, y + 6, w - 12, h - 12

    def moon(self, cx, cy, r, bg=NAVY):
        self.circle(cx, cy, r, ("#fde68a", "#fde68a"), 0)
        self.circle(cx + r * .45, cy - r * .25, r * .85, (bg, bg), 0)

    def key(self, x, y, label, w=64, h=54):
        self.rect(x, y + 5, w, h, ("#94a3b8", "#475569"), 9, 2)
        self.rect(x, y, w, h, ("#f8fafc", "#475569"), 9, 2)
        self.text(x + w / 2, y + h / 2 + 8, label, 22, True)

    def pointer(self, x, y, s=1.0):
        self.poly([(x, y), (x, y + 30 * s), (x + 7 * s, y + 23 * s), (x + 13 * s, y + 35 * s), (x + 19 * s, y + 32 * s), (x + 13 * s, y + 21 * s), (x + 23 * s, y + 21 * s)], ("#ffffff", INK), 2.5)

    def hand(self, x, y, s=1.0):
        """A pointing hand; x, y is the tip of the first finger."""
        self.raw(f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 6a6 6 0 0 1 12 0V26q3-5 8-3q3 1 3 5q4-4 8-1q3 2 3 5q4-3 7-1t3 7V48q0 14-10 24H0Q-8 62-16 50l-7-11q-2-6 3-7t9 4l5 5Z" '
                 f'fill="#fde7c7" stroke="#8a4b12" stroke-width="2.5" stroke-linejoin="round"/></g>')

    def doc(self, x, y, w=70, h=90, lines=4, mark=None):
        c = w * .26
        self.path(f"M{x} {y}H{x + w - c}L{x + w} {y + c}V{y + h}H{x}Z", "#64748b", "#ffffff", 2.5)
        self.path(f"M{x + w - c} {y}V{y + c}H{x + w}", "#64748b", sw=2.5)
        for k in range(lines):
            yy = y + c + 10 + k * (h - c - 16) / lines
            if k == mark:
                self.rect(x + 6, round(yy - 7), w - 12, 14, ("#fde047", "#fde047"), 3, 0)
            self.path(f"M{x + 10} {yy:.0f}H{x + w - 10}", "#475569" if k == mark else "#94a3b8", sw=3.5)

    def cross(self, x, y, r=16):
        self.circle(x, y, r, RED, 2.5)
        self.path(f"M{x - r * .4} {y - r * .4}L{x + r * .4} {y + r * .4}M{x + r * .4} {y - r * .4}L{x - r * .4} {y + r * .4}", RED[1], sw=4)


# ================= Section 1 =================
def s1():
    a = Art("Lock screen, then sign-in, then the desktop")

    def screen(x, y, n, name, bg):
        a.text(x + 120, y - 12, f"{n}. {name}", 22, True)
        return a.monitor(x, y, 240, 156, bg, stand=False)
    x, y, w, h = screen(24, 48, 1, "Lock screen", "#172554")
    a.text(x + w / 2, y + 78, "15:40", 56, True, fill="#ffffff")
    a.text(x + w / 2, y + 116, "Monday 12 October", 18, fill="#ffffff")
    x, y, w, h = screen(376, 48, 2, "Sign in", "#e0e7ff")
    a.circle(x + w / 2, y + 33, 24, (ACCENT, ACCENT), 1); a.icon("person", x + w / 2 - 18, y + 15, 36, "#ffffff")
    a.text(x + w / 2, y + 82, "Riley", 20, True)
    a.rect(x + 44, y + 96, 140, 34, ("#ffffff", "#475569"), 6, 2)
    for k in range(4):
        a.circle(x + 84 + k * 20, y + 113, 6, (INK, INK), 0)
    x, y, w, h = screen(200, 278, 3, "Desktop", NAVY)
    for k, (n, t) in enumerate((("bin-empty", "Bin"), ("file-text", "Note"))):
        a.icon(n, x + 17, y + 4 + k * 54, 32); a.text(x + 33, y + 50 + k * 54, t, 17, fill="#ffffff")
    a.rect(x, y + h - 26, w, 26, BAR, 0, 0)
    for k, n in enumerate(("start", "explorer", "notepad")):
        a.icon(n, x + 80 + k * 28, y + h - 23, 20)
    a.arrow("M272 126H366", ACCENT)
    a.lines(320, 166, ("click or", "press a key"), 18)
    a.arrow("M496 216Q496 350 448 356", ACCENT)
    a.text(544, 318, "type your", 20, anchor="middle"); a.text(544, 344, "PIN", 20)
    a.save("three-screens.svg")

    a = Art("The parts of the desktop")
    a.rect(20, 56, 600, 316, ("#334155", "#1e293b"), 10, 2)
    a.rect(28, 64, 584, 300, (NAVY, NAVY), 4, 0)
    a.moon(500, 160, 52)
    for k, (n, t) in enumerate((("bin-empty", "Recycle Bin"), ("file-text", "Welcome"))):
        a.icon(n, 62, 78 + k * 82, 46); a.text(85, 144 + k * 82, t, 17, fill="#ffffff")
    a.rect(28, 310, 584, 54, BAR, 0, 0)
    a.icon("start", 130, 321, 32)
    a.rect(170, 320, 134, 34, ("#ffffff", "#64748b"), 17, 2); a.icon("search", 180, 327, 20, MUTED); a.text(206, 343, "Search", 17, anchor="start", fill=MUTED)
    for k, n in enumerate(("explorer", "notepad", "browser")):
        a.icon(n, 318 + k * 44, 321, 32)
    for k, n in enumerate(("wifi", "volume", "battery")):
        a.icon(n, 450 + k * 26, 327, 20)
    a.text(568, 334, "15:40", 17, True); a.text(568, 355, "12/10/2026", 17)
    a.text(260, 34, "Desktop", 24, True); a.leader("M260 44V180", 260, 180, "#fde047")
    a.text(196, 214, "Icon", 24, True, fill="#ffffff", anchor="start"); a.leader("M188 207L120 184", 120, 184, "#fde047")
    a.text(150, 432, "Taskbar", 24, True); a.leader("M150 408V360", 150, 360)
    a.text(516, 432, "System tray", 24, True)
    a.path("M446 372v8H612v-8", ACCENT, sw=3); a.path("M529 380V406", ACCENT, sw=3)
    a.save("desktop-parts.svg")

    a = Art("The parts of the Start menu")
    a.rect(170, 8, 446, 420, ("#f8fafc", "#64748b"), 14, 2.5)
    a.rect(190, 22, 406, 36, ("#ffffff", EDGE), 18, 2); a.icon("search", 204, 30, 20, MUTED); a.text(232, 46, "Search", 17, anchor="start", fill=MUTED)

    def head(y, t):
        a.text(190, y, t, 19, True, anchor="start")
    head(84, "Pinned")
    rows = ((("explorer", "Files"), ("notepad", "Notepad"), ("browser", "Web"), ("mail", "Mail"), ("photos", "Photos")),
            (("settings", "Settings"), ("store", "Store"), ("calc", "Calc"), ("player", "Player"), ("snip", "Snip")))
    for r, row in enumerate(rows):
        for k, (n, t) in enumerate(row):
            a.item(228 + k * 83, 94 + r * 64, n, t, 34, 17)
    head(240, "Recent")
    for k, t in enumerate(("Rota", "Snack list")):
        a.icon("file-text", 192 + k * 200, 250, 24); a.text(222 + k * 200, 268, t, 18, anchor="start")
    head(304, "All")
    for k, (n, t) in enumerate((("calc", "Calculator"), ("clock", "Clock"), ("mail", "Mail"))):
        a.icon(n, 192, 313 + k * 25, 20); a.text(220, 329 + k * 25, t, 17, anchor="start")
    a.path("M171 388H615", EDGE, sw=2)
    a.circle(204, 408, 14, (ACCENT, ACCENT), 1); a.icon("person", 194, 398, 20, "#ffffff"); a.text(228, 414, "Riley", 18, anchor="start")
    a.icon("power", 566, 396, 26)
    for n, t, y, tx in ((1, "Search", 40, 188), (2, "Pinned", 128, 186), (3, "Recent", 262, 186), (4, "All", 332, 186), (5, "Power", 452, None)):
        a.badge(30, y, n)
        a.text(56, y + 8, t, 22, True, anchor="start")
        if tx:
            a.leader(f"M138 {y}H{tx}", tx, y)
    a.leader("M138 452H579V426", 579, 424)
    a.save("start-menu-parts.svg")

    a = Art("The title bar and its three buttons")
    a.rect(60, 116, 520, 270, ("#ffffff", "#64748b"), 12, 3)
    a.raw('<path d="M61.5 180V128a10.5 10.5 0 0 1 10.5-10.5H568a10.5 10.5 0 0 1 10.5 10.5V180Z" fill="#dbeafe"/>')
    a.path("M60 180H580", "#64748b", sw=2)
    a.icon("notepad", 76, 131, 34); a.text(122, 157, "Notepad", 26, True, anchor="start")
    for k, n in enumerate(("minimise", "maximise", "close")):
        x = 380 + k * 66
        a.rect(x, 124, 56, 48, RED if n == "close" else ("#ffffff", "#475569"), 8, 2.5)
        a.icon(n, x + 12, 132, 32)
    a.lines(88, 228, ("Film times for Friday", "Night Train 19:00", "Popcorn: two for one"), 22, gap=38, anchor="start")
    a.text(190, 60, "Title bar", 24, True); a.leader("M190 72V118", 190, 120)
    a.text(330, 30, "Minimise (hide)", 22, True); a.leader("M408 42V116", 408, 118)
    a.text(474, 430, "Maximise (fill the screen)", 22, True); a.leader("M474 404V180", 474, 178)
    a.text(560, 76, "Close", 24, True); a.leader("M540 88V116", 540, 118)
    a.save("window-buttons.svg")

    a = Art("Lock, Sleep, Shut down and Restart")
    for k, (n, col, head, l1, l2) in enumerate((("lock", BLUE, "Lock", "Apps stay open", "Short break"), ("sleep", PURPLE, "Sleep", "Uses little power", "Back in seconds"),
                                                ("power", RED, "Shut down", "Closes everything", "End of the day"), ("restart", GREEN, "Restart", "Closes, then starts", "Fix a problem"))):
        x, y = 16 + (k % 2) * 312, 16 + (k // 2) * 228
        a.rect(x, y, 296, 220, col, 14, 2.5)
        a.circle(x + 148, y + 60, 44, ("#ffffff", col[1]), 2.5)
        a.icon(n, x + 120, y + 32, 56, col[1])
        a.text(x + 148, y + 138, head, 28, True, fill=col[1])
        a.text(x + 148, y + 172, l1, 20, True); a.text(x + 148, y + 200, l2, 20)
    a.save("power-choices.svg")


# ================= Section 2 =================
def s2():
    a = Art("Move a window and resize it")
    a.rect(8, 8, 624, 464, (NAVY, NAVY), 12, 0)
    a.rect(34, 46, 330, 210, ("none", "#cbd5e1"), 10, 3, "10 8")
    a.text(52, 82, "was here", 20, fill="#e2e8f0", anchor="start")
    a.window(150, 130, 340, 220, "Notepad", "notepad", bar=46, size=22)
    a.lines(172, 216, ("Foyer notice", "Doors open at six."), 20, gap=34, anchor="start")
    a.hand(334, 156, .9)
    # four-way arrow beside the hand
    a.rect(394, 34, 76, 76, ("#ffffff", "#64748b"), 38, 2)
    a.arrow("M432 72V44", ACCENT, sw=3); a.arrow("M432 72V100", ACCENT, sw=3); a.arrow("M432 72H404", ACCENT, sw=3); a.arrow("M432 72H460", ACCENT, sw=3)
    a.rect(478, 36, 146, 74, ("#ffffff", "#64748b"), 8, 2); a.lines(551, 60, ("Drag the", "title bar", "to move"), 17, True, gap=21)
    a.arrow("M466 326L526 386", "#fde047", both=True, sw=4)
    a.rect(120, 392, 400, 68, ("#ffffff", "#64748b"), 8, 2); a.lines(320, 420, ("Drag an edge or corner", "to resize"), 21, True, gap=27)
    a.save("window-move-resize.svg")

    a = Art("Switching between windows")
    a.text(320, 36, "Window in front", 24, True, fill=ACCENT)
    w = a.window(34, 74, 270, 220, "Calculator", "calc")
    a.rect(52, 122, 200, 36, GREY, 6, 2); a.text(64, 148, "12.50", 22, True, anchor="start")
    for i in range(3):
        a.rect(52 + i * 44, 170, 36, 30, GREY, 6, 2)
    a.window(336, 74, 270, 220, "Mail", "mail")
    for i in range(4):
        a.path(f"M520 {130 + i * 34}H584", EDGE, sw=8)
    a.window(170, 120, 310, 220, "Rota", "notepad", border=ACCENT, bw=6, bar=38, size=20)
    a.lines(194, 196, ("Monday: Riley", "Tuesday: Omar", "Wednesday: Noor"), 20, gap=34, anchor="start")
    a.arrow("M320 46V114", ACCENT)
    a.rect(120, 356, 400, 66, BAR, 10, 2)
    for k, (n, on) in enumerate((("calc", 0), ("notepad", 1), ("mail", 0))):
        cx = 220 + k * 100
        if on:
            a.rect(cx - 30, 360, 60, 58, ("#ffffff", EDGE), 8, 2)
        a.icon(n, cx - 21, 364, 42)
        a.path(f"M{cx - (16 if on else 7)} 413h{32 if on else 14}", ACCENT if on else "#64748b", sw=5)
    a.text(320, 456, "One click brings a window forward", 22, True)
    a.save("switch-windows.svg")

    a = Art("Saving a note")
    a.window(12, 100, 244, 210, "*Untitled", "notepad", buttons=False, size=20)
    a.lines(30, 170, ("Foyer notice", "Doors open", "at six."), 20, gap=32, anchor="start")
    a.text(134, 70, "1. Write", 24, True)
    a.text(134, 350, "Not saved yet", 22, True, fill=RED[1])
    a.arrow("M262 205H300", ACCENT)
    a.text(468, 30, "2. Save", 24, True)
    a.window(308, 48, 320, 356, "Save as", "save", buttons=False, size=20)
    for k, n in enumerate(("desktop", "documents", "downloads")):
        y = 94 + k * 44
        if k == 1:
            a.rect(324, y - 4, 288, 40, BLUE, 7, 2.5)
        a.icon(n, 336, y + 4, 26); a.text(374, y + 24, n.title(), 20, k == 1, anchor="start")
    a.text(326, 252, "File name", 18, True, anchor="start")
    a.rect(324, 262, 288, 40, ("#ffffff", "#475569"), 6, 2); a.text(336, 289, "Foyer notice", 20, anchor="start")
    a.button(500, 340, 112, 44, "Save", True, 20)
    a.lines(468, 436, ("Choose a folder", "and a name"), 22, True)
    a.save("notepad-save.svg")

    a = Art("Copy or cut, then paste")

    def page(x, hi, line=True):
        a.rect(x, 130, 150, 190, ("#ffffff", "#64748b"), 6, 2.5)
        for k in range(5):
            yy = 160 + k * 32
            if k == 2 and hi:
                a.rect(x + 12, yy - 13, 126, 26, ("#fde047", "#ca8a04"), 4, 2)
                a.text(x + 75, yy + 6, "Doors at six", 18, True)
            else:
                a.path(f"M{x + 18} {yy}H{x + 132 - (k % 2) * 24}", "#94a3b8", sw=6)
    page(12, True); page(478, True)
    a.rect(248, 144, 144, 184, ("#d9a066", "#8a4b12"), 12, 3)
    a.rect(258, 166, 124, 150, ("#ffffff", "#8a4b12"), 4, 2)
    a.rect(290, 132, 60, 30, GREY, 6, 2.5)
    a.rect(264, 214, 112, 30, ("#fde047", "#ca8a04"), 4, 2); a.text(320, 235, "Doors at six", 17, True)
    a.text(320, 358, "Clipboard", 22, True)
    a.arrow("M170 224H240", ACCENT); a.arrow("M398 224H470", ACCENT)
    a.lines(168, 48, ("Copy (Ctrl+C)", "or Cut (Ctrl+X)"), 21, True)
    a.path("M204 92V212", ACCENT, sw=2, dash="4 5")
    a.lines(490, 62, ("Paste (Ctrl+V)",), 21, True)
    a.path("M434 76V212", ACCENT, sw=2, dash="4 5")
    a.text(320, 416, "Copy keeps the line", 24); a.text(320, 452, "Cut takes it away", 24)
    a.save("clipboard-journey.svg")

    a = Art("Right-click or press and hold to open a menu")
    a.text(128, 34, "Right-click", 24, True)
    a.path("M70 130a58 72 0 0 1 116 0v36a58 62 0 0 1-116 0z", "#475569", "#ffffff", 3)
    a.path("M128 58V128H186", "#475569", sw=3)
    a.path("M131 60Q184 64 184.500 126H131Z", ACCENT, ACCENT, 1)
    a.path("M128 72V104", "#475569", sw=8)
    a.text(128, 290, "Press and hold", 24, True)
    a.circle(128, 336, 26, ("#dbeafe", ACCENT), 3); a.circle(128, 336, 40, ("none", ACCENT), 2)
    a.hand(128, 336, 1.3)
    a.item(336, 180, "file-text", "Rota", 72, 20)
    a.rect(428, 92, 196, 260, ("#ffffff", "#64748b"), 12, 2.5)
    for k, (n, t) in enumerate((("open", "Open"), ("cut", "Cut"), ("copy", "Copy"), ("rename", "Rename"), ("delete", "Delete"))):
        y = 106 + k * 48
        a.icon(n, 446, y + 8, 26); a.text(486, y + 28, t, 22, anchor="start")
    a.arrow("M194 140L282 196", ACCENT)
    a.arrow("M184 340L286 272", ACCENT)
    a.arrow("M376 214H420", ACCENT)
    a.save("right-click-menu.svg")


# ================= Section 3 =================
def s3():
    a = Art("The parts of File Explorer")
    a.window(100, 92, 440, 296, "Cabinet", "explorer")
    for k, n in enumerate(("back", "up")):
        a.button(110 + k * 42, 132, 36, 32, icon=n)
    a.rect(198, 132, 332, 32, ("#ffffff", "#64748b"), 6, 2); a.text(210, 154, "Documents > Cabinet", 18, anchor="start")
    a.rect(102, 172, 436, 46, (SOFT, SOFT), 0, 0)
    a.button(112, 179, 82, 32, "New", icon="plus"); a.button(202, 179, 118, 32, "Rename", icon="rename"); a.button(328, 179, 108, 32, "Delete", icon="delete")
    a.path("M250 218V386", EDGE, sw=2)
    for k, (n, t) in enumerate((("home", "Home"), ("desktop", "Desktop"), ("documents", "Documents"), ("pictures", "Pictures"))):
        y = 232 + k * 36
        a.icon(n, 114, y, 22); a.text(144, y + 17, t, 18, anchor="start")
    for k, (n, t) in enumerate((("folder", "Orders"), ("folder", "Photos"), ("file-text", "Prices"), ("file-image", "Foyer"))):
        y = 228 + k * 38
        a.icon(n, 268, y, 30); a.text(308, y + 22, t, 19, anchor="start")
    a.text(100, 30, "Back and Up", 22, True); a.leader("M70 42V148H108", 108, 148)
    a.text(420, 30, "Address bar", 22, True); a.leader("M420 42V132", 420, 134)
    a.lines(594, 176, ("Buttons:", "New,", "Rename,", "Delete"), 19, True)
    a.leader("M556 196H438", 436, 196)
    a.text(146, 440, "Navigation pane", 22, True); a.leader("M170 416V378", 170, 376)
    a.text(450, 440, "Folders and files", 22, True); a.leader("M430 416V360", 430, 358)
    a.save("explorer-parts.svg")

    a = Art("A tree of folders and files")
    a.path("M320 74V94M320 182V202M170 228V202H470V228", "#64748b", sw=3)
    a.path("M170 312V332M90 362V332H250V362M470 312V332M390 362V332H550V362", "#64748b", sw=3)
    a.item(320, 8, "folder", "", 68); a.text(362, 52, "Documents", 22, True, anchor="start")
    a.item(320, 96, "folder", "", 68); a.text(362, 140, "Cabinet", 22, True, anchor="start")
    a.path("M320 164V202", "#64748b", sw=3)
    for cx, n in ((170, "Orders"), (470, "Photos")):
        a.item(cx, 222, "folder", "", 68); a.text(cx + 42, 266, n, 22, True, anchor="start")
    a.path("M170 286V332M470 286V332", "#64748b", sw=3)
    for cx, i, n in ((90, "file-text", "Cups order"), (250, "file-text", "Popcorn order"), (390, "file-image", "Foyer"), (550, "file-image", "Snack bar")):
        a.item(cx, 364, i, n, 54, 18)
    a.rect(14, 24, 196, 108, AMBER, 12, 2.5)
    a.lines(112, 56, ("A folder inside", "a folder is a", "subfolder"), 20, True, gap=30)
    a.save("folder-tree.svg")

    a = Art("Moving a file and copying a file")
    for y, word, keys in ((8, "Move", "Ctrl+X then Ctrl+V"), (244, "Copy", "Ctrl+C then Ctrl+V")):
        a.rect(8, y, 624, 228, PANEL, 12, 2)
        a.text(28, y + 38, word, 28, True, anchor="start", fill=ACCENT)
        a.rect(392, y + 14, 224, 34, ("#ffffff", "#475569"), 7, 2); a.text(504, y + 37, keys, 18, True)
        for x, n in ((70, "A"), (430, "B")):
            a.icon("folder-open", x, y + 58, 140)
            a.text(x + 70, y + 214, f"Folder {n}" + ("" if n == "B" else ": empty" if word == "Move" else ": file stays"), 20, True)
        move = word == "Move"
        a.arrow(f"M230 {y + 136}H418", ACCENT)
        a.icon("file-text", 298, y + 62, 52); a.text(324, y + 166, "file leaves" if move else "a twin", 19)
        a.icon("file-text", 462, y + 100, 62)
        if move:
            a.rect(110, y + 108, 48, 60, ("none", "#64748b"), 4, 2.5, "7 6")
        else:
            a.icon("file-text", 102, y + 100, 62)
    a.save("move-and-copy.svg")

    a = Art("A file name has a name and an ending")
    size = 68
    a.raw(f'<text x="404" y="100" font-size="{size}" font-weight="700" text-anchor="end" fill="{INK}">Price list</text>')
    a.raw(f'<text x="412" y="100" font-size="{size}" font-weight="700" text-anchor="start" fill="{ACCENT}">.txt</text>')
    a.path("M70 118v14H398v-14M234 132v22", INK, sw=3)
    a.path("M416 118v14H530v-14M473 132v22", ACCENT, sw=3)
    a.text(234, 184, "Name", 26, True); a.text(234, 214, "(yours to choose)", 21)
    a.text(490, 184, "Ending", 26, True, fill=ACCENT); a.lines(490, 214, ("(tells Windows", "the type)"), 21)
    for k, (n, t) in enumerate((("file-text", ".txt text"), ("file-image", ".jpg picture"), ("file-music", ".mp3 sound"))):
        x = 34 + k * 198
        a.rect(x, 274, 176, 186, PANEL, 12, 2)
        a.item(x + 88, 296, n, "", 100)
        a.text(x + 88, 436, t, 22, True)
    a.save("file-name-parts.svg")

    a = Art("Delete, Restore, and Shift + Delete")
    a.item(96, 70, "folder-open", "Folder", 110, 20)
    a.icon("file-text", 74, 60, 44)
    a.item(520, 70, "bin-full", "Recycle Bin", 110, 20)
    a.arrow("M172 100H452", ACCENT); a.text(312, 84, "Delete", 24, True, fill=ACCENT)
    a.arrow("M452 160H172", GREEN[1]); a.text(312, 192, "Restore", 24, True, fill=GREEN[1])
    a.arrow("M96 222Q96 352 400 366", RED[1])
    a.text(236, 290, "Shift + Delete", 24, True, fill=RED[1], anchor="start")
    a.rect(416, 308, 96, 116, ("none", "#64748b"), 8, 3, "9 8")
    a.path("M434 336L494 396M494 336L434 396", RED[1], sw=8)
    a.text(464, 456, "Gone for good", 24, True)
    a.save("recycle-bin-journey.svg")


# ================= Section 4 =================
def s4():
    a = Art("The layout of the Settings window")
    a.window(14, 66, 612, 402, "Settings", "settings")
    a.rect(28, 110, 280, 36, ("#ffffff", "#475569"), 8, 2); a.icon("search", 38, 118, 20, MUTED); a.text(66, 134, "Find a setting", 17, anchor="start", fill=MUTED)
    for k, (n, t) in enumerate((("pc", "System"), ("bluetooth", "Bluetooth & devices"), ("wifi", "Network & internet"), ("palette", "Personalization"), ("apps", "Apps"), ("person", "Accounts"))):
        y = 162 + k * 48
        if k == 0:
            a.rect(28, y - 2, 280, 44, BLUE, 8, 2)
        a.icon(n, 40, y + 8, 24); a.text(76, y + 27, t, 19, k == 0, anchor="start")
    a.path("M324 100V466", EDGE, sw=2)
    a.text(344, 138, "System", 30, True, anchor="start")
    for k, (n, t) in enumerate((("screen", "Display"), ("volume", "Sound"), ("bell", "Notifications"), ("storage", "Storage"))):
        y = 162 + k * 70
        a.rect(342, y, 268, 58, PANEL, 10, 2)
        a.icon(n, 356, y + 16, 26); a.text(394, y + 36, t, 20, anchor="start"); a.icon("chevron-right", 576, y + 19, 20)
    a.text(200, 34, "Search", 22, True); a.leader("M200 46V108", 200, 110)
    a.text(318, 34, "Categories", 22, True); a.leader("M318 46V186H308", 308, 186)
    a.text(490, 34, "Pages", 22, True); a.leader("M490 46V160", 490, 162)
    a.save("settings-layout.svg")

    a = Art("The quick settings panel")
    a.rect(206, 10, 420, 370, ("#f8fafc", "#64748b"), 16, 2.5)
    for k, (n, t) in enumerate((("wifi", "Wi-Fi"), ("bluetooth", "Bluetooth"), ("airplane", "Airplane mode"), ("energy", "Energy saver"), ("moon", "Night light"), ("accessibility", "Accessibility"))):
        x, y = 220 + (k % 3) * 132, 26 + (k // 3) * 110
        on = k < 2
        a.rect(x, y, 122, 60, (ACCENT, ACCENT) if on else ("#ffffff", "#64748b"), 12, 2)
        a.icon(n, x + 46, y + 15, 30, "#ffffff" if on else INK)
        a.text(x + 61, y + 84, t, 17)
    for k, (n, v) in enumerate((("sun", .7), ("volume", .45))):
        y = 272 + k * 62
        a.icon(n, 228, y - 16, 32)
        a.path(f"M278 {y}H600", "#94a3b8", sw=8)
        a.path(f"M278 {y}H{278 + 322 * v:.0f}", ACCENT, sw=8)
        a.circle(278 + 322 * v, y, 14, ("#ffffff", ACCENT), 5)
    a.rect(14, 404, 612, 64, BAR, 10, 2)
    a.icon("start", 30, 420, 32); a.icon("explorer", 76, 420, 32); a.icon("notepad", 122, 420, 32)
    a.rect(392, 412, 108, 48, ("#ffffff", ACCENT), 10, 3)
    for k, n in enumerate(("wifi", "volume", "battery")):
        a.icon(n, 402 + k * 32, 424, 24)
    a.text(568, 432, "15:40", 17, True); a.text(568, 454, "12/10/2026", 17)
    a.text(98, 318, "Click here", 26, True, fill=ACCENT)
    a.arrow("M98 332Q120 392 384 432", ACCENT)
    a.save("quick-settings-panel.svg")

    a = Art("Light and dark, and the accent colour")
    for k, (word, dark) in enumerate((("Light", False), ("Dark", True))):
        x = 16 + k * 312
        a.text(x + 148, 36, word, 28, True)
        a.rect(x, 52, 296, 236, ("#dbeafe" if not dark else "#0b1220",) * 2, 10, 0)
        a.window(x + 28, 76, 240, 160, "Notepad", "notepad", dark=dark)
        ink = "#f8fafc" if dark else INK
        a.lines(x + 46, 142, ("Film night", "Doors at six"), 20, gap=34, anchor="start", fill=ink)
        a.button(x + 164, 188, 90, 34, "Save", True)
        a.rect(x, 252, 296, 36, BAR if not dark else ("#334155", "#334155"), 0, 0)
        for i, n in enumerate(("start", "explorer", "settings")):
            a.icon(n, x + 110 + i * 28, 259, 22)
    for k, c in enumerate(("#2563eb", "#0d9488", "#7c3aed", "#ea580c", "#16a34a", "#db2777")):
        cx = 120 + k * 80
        a.circle(cx, 366, 28, (c, c), 0)
    a.circle(120, 366, 36, ("none", INK), 3)
    a.text(320, 446, "Accent colour", 26, True)
    a.save("light-and-dark.svg")

    a = Art("Do not disturb keeps messages quiet")
    for k, head in enumerate(("Normal", "Do not disturb")):
        x = 14 + k * 318
        a.text(x + 147, 36, head, 26, True)
        a.monitor(x, 52, 294, 292, NAVY, stand=False)
        a.rect(x + 6, 290, 282, 48, BAR, 0, 0)
        a.icon("start", x + 18, 300, 28)
        a.text(x + 250, 320, "15:40", 18, True)
        a.icon("bell" if k == 0 else "bell-off", x + 184, 300, 30, INK if k == 0 else RED[1])

    a.rect(48, 208, 236, 70, ("#ffffff", "#475569"), 10, 2)
    a.icon("mail", 60, 228, 30)
    a.text(102, 238, "Omar", 18, True, anchor="start"); a.text(102, 262, "Need more cups!", 17, anchor="start")
    a.circle(544, 297, 12, (RED[1], RED[1]), 1); a.text(544, 303, "3", 17, True, fill="#ffffff")
    a.lines(161, 396, ("A banner pops up",), 22)
    a.lines(479, 396, ("Messages wait", "in the list"), 22, gap=30)
    a.save("do-not-disturb.svg")


# ================= Section 5 =================
def s5():
    a = Art("Start search and folder search")
    for k, head in enumerate(("Start search", "Folder search")):
        x = 8 + k * 318
        a.text(x + 153, 36, head, 26, True)
    a.rect(8, 52, 306, 344, ("#f8fafc", "#64748b"), 12, 2.5)
    a.rect(20, 64, 282, 40, ("#ffffff", ACCENT), 20, 2.5); a.icon("search", 34, 73, 22, MUTED); a.text(66, 91, "guest", 20, anchor="start")
    for y, head, rows in ((134, "Apps", (("notepad", "Guest book app"),)), (210, "Settings", (("settings", "Guest account"),)), (286, "Files", (("file-text", "Guest list"), ("file-image", "Guest night")))):
        a.text(24, y, head, 19, True, anchor="start", fill=ACCENT)
        for i, (n, t) in enumerate(rows):
            a.icon(n, 30, y + 12 + i * 42, 28); a.text(68, y + 33 + i * 42, t, 18, anchor="start")
    a.window(326, 52, 306, 344, "Documents", "explorer")
    a.rect(338, 94, 282, 40, ("#ffffff", ACCENT), 20, 2.5); a.icon("search", 352, 103, 22, MUTED); a.text(384, 121, "guest", 20, anchor="start")
    for k, (t, where) in enumerate((("Guest list", "in Documents"), ("Guest letter", "in Documents > Letters"), ("Guest poster", "in Documents > Posters"))):
        y = 156 + k * 72
        a.icon("file-text", 344, y + 4, 36); a.text(392, y + 20, t, 20, True, anchor="start"); a.text(392, y + 46, where, 17, anchor="start", fill=MUTED)
    a.lines(161, 434, ("Looks everywhere",), 21, True)
    a.lines(479, 428, ("Looks in this folder and", "the folders inside it"), 21, True)
    a.save("two-search-boxes.svg")

    a = Art("View, Sort and Group")
    files = (("file-image", "Foyer"), ("file-video", "Trailer"), ("file-text", "Times"), ("file-image", "Poster"))
    for k, head in enumerate(("1. View", "2. Sort", "3. Group")):
        x = 6 + k * 214
        a.text(x + 100, 36, head, 26, True)
        a.window(x, 54, 200, 368, "Files", "explorer", buttons=False)
    for i, (n, t) in enumerate(files):
        a.item(58 + (i % 2) * 96, 108 + (i // 2) * 130, n, t, 66, 18)
    for i, (n, t, z) in enumerate((("file-video", "Trailer", "40 MB"), ("file-image", "Poster", "5 MB"), ("file-image", "Foyer", "2 MB"), ("file-text", "Times", "1 KB"))):
        y = 108 + i * 70
        a.icon(n, 252, y, 30); a.text(290, y + 16, t, 18, anchor="start"); a.text(290, y + 40, z, 17, anchor="start", fill=MUTED)
    a.arrow("M236 104V370", ACCENT)
    a.text(320, 396, "big to small", 19, True, fill=ACCENT)
    y = 108
    for head, rows in (("JPG image", (("file-image", "Foyer"), ("file-image", "Poster"))), ("MP4 video", (("file-video", "Trailer"),)), ("Text Document", (("file-text", "Times"),))):
        a.text(446, y + 8, head, 18, True, anchor="start", fill=ACCENT)
        a.path(f"M446 {y + 16}H616", EDGE, sw=2)
        y += 24
        for n, t in rows:
            a.icon(n, 450, y, 28); a.text(486, y + 21, t, 18, anchor="start")
            y += 34
        y += 16
    a.lines(106, 456, ("how it looks",), 20); a.lines(320, 456, ("what order",), 20); a.lines(534, 456, ("same kinds",), 20)
    a.save("sort-group-view.svg")

    a = Art("Tabs in File Explorer")
    a.rect(14, 96, 612, 300, ("#ffffff", "#64748b"), 12, 2.5)
    a.raw('<path d="M15 148V106a9 9 0 0 1 9-9H616a9 9 0 0 1 9 9V148Z" fill="#cbd5e1"/>')
    for k, (icon, t, w) in enumerate((("folder", "Archive", 160), ("pictures", "Pictures", 168), ("usb", "USB Drive", 180))):
        x = 22 + (0, 164, 336)[k]
        col = "#ffffff" if k == 0 else "#e2e8f0"
        a.raw(f'<path d="M{x} 148V114a8 8 0 0 1 8-8H{x + w - 8}a8 8 0 0 1 8 8V148Z" fill="{col}" stroke="{ACCENT if k == 0 else "#64748b"}" stroke-width="{3 if k == 0 else 2}"/>')
        a.icon(icon, x + 10, 116, 22); a.text(x + 40, 134, t, 19, k == 0, anchor="start")
        a.icon("close", x + w - 28, 119, 16)
    a.button(546, 112, 40, 32, icon="plus")
    a.icon("back", 30, 160, 22); a.icon("up", 66, 160, 22)
    a.rect(102, 156, 508, 32, ("#ffffff", EDGE), 6, 2); a.text(116, 178, "Documents > Archive", 18, anchor="start")
    for k, (n, t) in enumerate((("folder", "Posters"), ("folder", "Rotas"), ("file-text", "Old list"), ("file-image", "Opening"))):
        a.item(100 + k * 146, 236, n, t, 80, 19)
    a.text(100, 40, "Tab", 24, True); a.leader("M100 52V104", 100, 106)
    a.text(566, 40, "New tab", 24, True); a.leader("M566 52V106", 566, 108)
    a.text(330, 40, "Close tab", 24, True); a.leader("M330 52V76H162V110", 162, 112)
    a.save("explorer-tabs.svg")

    a = Art("Compress to a ZIP file, then Extract all")
    for i, (x, y) in enumerate(((20, 118), (44, 196), (20, 274))):
        a.icon("file-text", x, y, 66)
    a.icon("folder", 250, 140, 140)
    a.rect(312, 176, 18, 100, ("#e2e8f0", "#475569"), 2, 2)
    for k in range(7):
        a.path(f"M313 {184 + k * 13}h16", "#475569", sw=3)
    a.rect(309, 232, 24, 30, ("#94a3b8", "#334155"), 6, 2.5)
    a.arrow("M124 210H244", ACCENT); a.text(184, 192, "Compress", 22, True, fill=ACCENT)
    a.arrow("M396 210H470", ACCENT); a.text(470, 100, "Extract all", 22, True, fill=ACCENT)
    a.path("M433 112V200", ACCENT, sw=2, dash="4 5")
    a.icon("folder-open", 478, 130, 156)
    for i in range(3):
        a.icon("file-text", 484 + i * 48, 286, 48)
    a.text(66, 390, "3 files", 22, True); a.text(320, 390, "1 ZIP file", 22, True); a.text(556, 390, "3 files again", 22, True)
    a.save("zip-and-extract.svg")

    a = Art("Three OneDrive status symbols")
    for k, (n, file, l1, l2, col, icol) in enumerate((("cloud", "Prices.txt", "Online only:", "needs internet", BLUE, ACCENT), ("cloud-local", "Shared rota.txt", "On this device:", "opened recently", GREEN, GREEN[1]),
                                                       ("cloud-always", "Door code.txt", "Always keep:", "stays on this PC", GREEN, GREEN[1]))):
        y = 16 + k * 154
        a.rect(12, y, 616, 140, PANEL, 14, 2)
        a.icon("file-text", 32, y + 40, 52)
        a.text(98, y + 78, file, 22, True, anchor="start")
        a.icon(n, 288, y + 34, 72, icol)
        a.text(394, y + 62, l1, 23, True, anchor="start"); a.text(394, y + 96, l2, 22, anchor="start")
    a.save("cloud-status.svg")


# ================= Section 6 =================
def s6():
    a = Art("Four snap layouts")

    def zone(x, y, w, h, n):
        a.rect(x, y, w, h, BLUE, 6, 2.5)
        a.text(x + w / 2, y + h / 2 + 11, str(n), 30, True, fill=ACCENT)
    for k, name in enumerate(("Halves", "Quarters", "One and two", "Two and one")):
        x, y = 26 + (k % 2) * 314, 10 + (k // 2) * 236
        ix, iy, iw, ih = a.monitor(x, y, 274, 182, "#ffffff", stand=False)
        ix += 5; iy += 5; iw -= 10; ih -= 10
        hw, hh = (iw - 6) / 2, (ih - 6) / 2
        r = ix + hw + 6
        b = iy + hh + 6
        if k == 0:
            zone(ix, iy, hw, ih, 1); zone(r, iy, hw, ih, 2)
        elif k == 1:
            for i, (px, py) in enumerate(((ix, iy), (r, iy), (ix, b), (r, b))):
                zone(px, py, hw, hh, i + 1)
        elif k == 2:
            zone(ix, iy, hw, ih, 1); zone(r, iy, hw, hh, 2); zone(r, b, hw, hh, 3)
        else:
            zone(ix, iy, hw, hh, 1); zone(ix, b, hw, hh, 2); zone(r, iy, hw, ih, 3)
        a.text(x + 137, y + 210, name, 24, True)
    a.save("snap-layouts.svg")

    a = Art("Two desktops on one PC")

    def screen(x, head):
        a.text(x + 143, 90, head, 26, True)
        a.monitor(x, 104, 286, 230, NAVY, stand=False)
        a.rect(x + 6, 292, 274, 36, BAR, 0, 0)
        for i, n in enumerate(("start", "explorer", "notepad", "calc")):
            a.icon(n, x + 84 + i * 32, 298, 24)
    screen(6, "Desktop 1")
    a.window(20, 126, 172, 100, "Programme", buttons=False, size=17)
    a.path("M34 178h112M34 198h80", EDGE, sw=6)
    a.window(100, 180, 176, 100, "Film notes", buttons=False, size=17)
    a.path("M114 232h112M114 252h80", EDGE, sw=6)
    screen(348, "Tickets")
    a.window(406, 134, 170, 140, "Calculator", buttons=False, size=17)
    a.rect(420, 178, 142, 28, GREY, 4, 2)
    for i in range(3):
        for j in range(2):
            a.rect(420 + i * 50, 214 + j * 28, 42, 22, GREY, 4, 2)
    a.arrow("M296 210H344", ACCENT, both=True)
    a.lines(320, 400, ("Same PC, same taskbar,", "different windows"), 24, True)
    a.save("two-desktops.svg")

    a = Art("Five keyboard shortcuts")
    for k, (keys, what) in enumerate(((("Win", "E"), "File Explorer"), (("Win", "D"), "Show desktop"), (("Alt", "Tab"), "Switch window"), (("Ctrl", "Z"), "Undo"), (("Ctrl", "S"), "Save"))):
        y = 14 + k * 93
        a.rect(12, y - 4, 616, 84, PANEL, 12, 2)
        a.key(30, y + 9, keys[0], 82)
        a.text(132, y + 44, "+", 28, True)
        a.key(152, y + 9, keys[1], 82)
        a.arrow(f"M254 {y + 38}H312", ACCENT)
        a.text(336, y + 47, what, 26, True, anchor="start")
    a.save("shortcut-keys.svg")

    a = Art("Clipboard history")
    a.rect(14, 14, 348, 452, ("#f8fafc", "#64748b"), 16, 2.5)
    a.icon("paste", 34, 30, 32); a.text(76, 54, "Clipboard", 26, True, anchor="start")
    for k, t in enumerate(("Night Train 19:00", "Popcorn two for one", "Enjoy the show!")):
        y = 80 + k * 126
        a.rect(30, y, 316, 108, ("#ffffff", "#64748b"), 10, 2)
        a.text(48, y + 62, t, 22, anchor="start")
    a.icon("pin", 298, 342, 36, ACCENT)
    a.lines(502, 120, ("Newest at", "the top"), 24, True)
    a.arrow("M430 134H354", ACCENT)
    a.lines(502, 364, ("Pinned: stays", "after restart"), 24, True)
    a.arrow("M420 420Q386 420 332 384", ACCENT)
    a.save("clipboard-list.svg")

    a = Art("The four snip modes")
    for k, name in enumerate(("Rectangle", "Window", "Full screen", "Freeform")):
        x, y = 26 + (k % 2) * 314, 10 + (k // 2) * 236
        a.monitor(x, y, 274, 182, "#dbeafe", stand=False)
        a.window(x + 28, y + 30, 150, 104, buttons=True, bar=22)
        for i in range(3):
            a.path(f"M{x + 42} {y + 72 + i * 20}h{110 - i * 18}", EDGE, sw=7)
        a.icon("file-image", x + 204, y + 40, 44)
        a.rect(x + 6, y + 150, 262, 26, BAR, 0, 0)
        for i, n in enumerate(("start", "explorer", "notepad")):
            a.icon(n, x + 98 + i * 28, y + 153, 20)
        cut = RED[1]
        if k == 0:
            a.rect(x + 100, y + 58, 156, 82, ("none", cut), 2, 4, "10 7")
        elif k == 1:
            a.rect(x + 22, y + 24, 162, 116, ("none", cut), 12, 4, "10 7")
        elif k == 2:
            a.rect(x + 9, y + 9, 256, 164, ("none", cut), 3, 4, "10 7")
        else:
            a.path(f"M{x + 92} {y + 62}C{x + 130} {y + 22} {x + 160} {y + 70} {x + 200} {y + 34}S{x + 268} {y + 50} {x + 250} {y + 96}S{x + 208} {y + 152} {x + 164} {y + 128}S{x + 110} {y + 156} {x + 90} {y + 122}S{x + 70} {y + 84} {x + 92} {y + 62}Z", cut, sw=4, dash="10 7")
        a.text(x + 137, y + 210, name, 24, True)
    a.save("snip-shapes.svg")


# ================= Section 7 =================
def s7():
    a = Art("A checked store and an unknown website")
    for x, col in ((10, GREEN), (326, RED)):
        a.rect(x, 10, 304, 460, ("#f8fafc", col[1]), 14, 2.5)
    # the shop front
    a.rect(62, 108, 200, 124, ("#ffffff", "#475569"), 4)
    for k in range(5):
        a.path(f"M{52 + k * 44} 76h44v30a22 18 0 0 1-44 0z", "#0f766e", "#35c2b5" if k % 2 == 0 else "#ffffff", 2.5)
    a.icon("store", 76, 140, 64)
    a.rect(176, 146, 64, 86, BLUE, 4, 2.5); a.circle(188, 192, 4, (INK, INK), 0)
    a.text(162, 46, "Microsoft Store", 22, True)
    a.tick(162, 278, 24); a.text(162, 336, "checked apps", 22, True)
    a.window(348, 66, 260, 170, "Free stuff", "browser")
    a.rect(366, 112, 224, 96, ("#fde047", "#b91c1c"), 12, 4)
    a.lines(478, 152, ("FREE", "DOWNLOAD"), 28, True, gap=36)
    for x1, y1, x2, y2 in ((372, 102, 362, 96), (584, 102, 594, 96), (372, 216, 362, 224), (584, 216, 594, 224)):
        a.path(f"M{x1} {y1}L{x2} {y2}", RED[1], sw=4)
    a.text(478, 46, "Unknown website", 22, True)
    a.poly([(478, 252), (508, 302), (448, 302)], AMBER, 3); a.text(478, 295, "!", 28, True)
    a.text(478, 336, "risky", 22, True, fill=RED[1])
    for x, col in ((162, GREEN[1]), (478, RED[1])):
        a.icon("pc", x - 46, 364, 92)
    a.arrow("M162 346V374", GREEN[1]); a.arrow("M478 346V374", RED[1])
    a.poly([(530, 400), (562, 454), (498, 454)], ("#b91c1c", "#ffffff"), 4); a.text(530, 446, "!", 30, True, fill="#ffffff")
    a.save("safe-app-sources.svg")

    a = Art("Apps that start with the PC")
    ix, iy, iw, ih = a.monitor(16, 70, 210, 160, NAVY)
    a.icon("start", ix + iw / 2 - 30, iy + 30, 60)
    a.text(ix + iw / 2, iy + 124, "Starting...", 20, True, fill="#ffffff")
    a.text(121, 40, "PC just on", 24, True)
    for k, (n, t, on) in enumerate((("mail", "Mail", True), ("backup", "Backup", True), ("player", "Player", False), ("film-quiz", "Film quiz", False))):
        y = 16 + k * 84
        a.rect(298, y, 328, 72, PANEL, 12, 2)
        a.icon(n, 312, y + 12, 48); a.text(372, y + 43, t, 21, True, anchor="start")
        a.rect(480, y + 20, 64, 32, (ACCENT, ACCENT) if on else ("#ffffff", "#64748b"), 16, 2.5)
        a.circle(528 if on else 496, y + 36, 11, ("#ffffff", "#ffffff") if on else ("#64748b", "#64748b"), 0)
        a.text(586, y + 43, "On" if on else "Off", 21, True)
    a.arrow("M290 136H236", ACCENT)
    # stopwatch
    a.rect(75, 298, 24, 18, GREY, 3, 2.5); a.circle(87, 370, 56, ("#ffffff", "#334155"), 6)
    a.path("M87 370V330M87 370L116 386", INK, sw=6)
    a.lines(382, 376, ("Fewer apps starting", "means a quicker start"), 24, True)
    a.save("startup-apps.svg")

    a = Art("A file, the print queue and the printer")
    a.doc(20, 156, 100, 132, 5)
    a.text(70, 340, "Your file", 22, True)
    a.window(188, 130, 250, 190, "Print queue", "list", buttons=False, size=19)
    for k, (t, col) in enumerate((("Sign: printing", GREEN), ("Rota: waiting", GREY))):
        a.rect(200, 176 + k * 64, 226, 52, col, 8, 2)
        a.icon("file-text", 208, 188 + k * 64, 28); a.text(244, 209 + k * 64, t, 19, k == 0, anchor="start")
    a.text(313, 360, "Print queue", 22, True)
    a.doc(520, 104, 70, 90, 3)
    a.rect(496, 180, 118, 90, GREY, 12, 3)
    a.rect(508, 196, 94, 10, ("#334155", "#334155"), 3, 0)
    a.circle(596, 226, 6, GREEN, 2)
    a.doc(520, 244, 70, 92, 4)
    a.text(555, 374, "Printer", 22, True)
    a.arrow("M128 222H180", ACCENT); a.arrow("M444 222H488", ACCENT)
    a.save("print-path.svg")

    a = Art("Pairing Bluetooth devices")
    a.rect(34, 80, 180, 118, ("#334155", "#1e293b"), 8, 2); a.rect(42, 88, 164, 102, BLUE, 3, 0)
    a.path("M16 200H232L220 220H28Z", "#475569", "#cbd5e1", 3)
    a.icon("bluetooth", 96, 110, 56, ACCENT)
    # headphones
    a.path("M470 110V86a52 52 0 0 1 104 0v24", "#334155", sw=10)
    a.rect(456, 96, 30, 56, PURPLE, 12, 3); a.rect(558, 96, 30, 56, PURPLE, 12, 3)
    # speaker
    a.rect(490, 180, 66, 104, ("#334155", "#1e293b"), 12, 2); a.circle(523, 206, 11, GREY, 3); a.circle(523, 250, 23, GREY, 4)
    for dx, dy in ((0, 0),):
        for k, r in enumerate((30, 66, 102)):
            a.path(f"M{240 + r} {126 - 10 * k}Q{262 + r} 152 {240 + r} {178 + 10 * k}", ACCENT, sw=4)
    a.text(280, 72, "no cables", 22, True)
    for k, t in enumerate(("Turn Bluetooth on", "Put device in pairing mode", "Add device")):
        y = 326 + k * 50
        a.rect(60, y - 4, 520, 42, PANEL, 21, 2)
        a.badge(82, y + 17, k + 1)
        a.text(112, y + 24, t, 21, anchor="start")
    a.save("bluetooth-pairing.svg")

    a = Art("Four ways to use two screens")

    def scr(x, y, state, view=0):
        ix, iy, iw, ih = a.monitor(x, y, 134, 100, "#111827" if state == "off" else "#dbeafe", stand=True)
        return ix, iy, iw, ih

    def scene(x, y, w, h):
        a.circle(x + w * .75, y + h * .28, h * .13, ("#fbbf24", "#fbbf24"), 0)
        a.poly([(x, y + h), (x + w * .34, y + h * .36), (x + w * .62, y + h)], GREEN, 2)
        a.poly([(x + w * .42, y + h), (x + w * .72, y + h * .52), (x + w, y + h)], GREEN, 2)
    for k, name in enumerate(("PC screen only", "Duplicate", "Extend", "Second screen only")):
        x, y = 12 + (k % 2) * 320, 20 + (k // 2) * 232
        a.text(x + 148, y + 178, name, 23, True)
        for i in range(2):
            on = k in (1, 2) or (k == 0 and i == 0) or (k == 3 and i == 1)
            ix, iy, iw, ih = scr(x + 6 + i * 150, y + 6, "on" if on else "off")
            if on and k != 2:
                scene(ix, iy, iw, ih)
            if k == 2:
                gx, gw = ix, iw
                a.raw(f'<svg x="{ix}" y="{iy}" width="{iw}" height="{ih}" viewBox="{i * 122} 0 122 {ih}" preserveAspectRatio="none">'
                      f'<circle cx="196" cy="26" r="13" fill="#fbbf24"/>'
                      f'<path d="M20 {ih}L112 26L190 {ih}Z M130 {ih}L180 46L232 {ih}Z" fill="#dcfce7" stroke="#15803d" stroke-width="3" stroke-linejoin="round"/></svg>')
            if not on:
                a.text(ix + iw / 2, iy + ih / 2 + 7, "off", 19, fill="#cbd5e1")
    a.save("screen-modes.svg")


# ================= Section 8 =================
def s8():
    a = Art("The taskbar on each edge of the screen")
    for k, name in enumerate(("Bottom", "Top", "Left", "Right")):
        x, y = 22 + (k % 2) * 318, 12 + (k // 2) * 216
        ix, iy, iw, ih = a.monitor(x, y, 278, 170, NAVY, stand=False)
        icons = ("start", "explorer", "notepad", "browser")
        if k < 2:
            by = iy + ih - 34 if k == 0 else iy
            a.rect(ix, by, iw, 34, BAR, 0, 0)
            for i, n in enumerate(icons):
                a.icon(n, ix + iw / 2 - 60 + i * 32, by + 5, 24)
        else:
            bx = ix if k == 2 else ix + iw - 38
            a.rect(bx, iy, 38, ih, BAR, 0, 0)
            for i, n in enumerate(icons):
                a.icon(n, bx + 7, iy + 10 + i * 32, 24)
        a.text(x + 139, y + 196, name, 24, True)
    a.rect(120, 438, 400, 36, AMBER, 18, 2)
    a.text(320, 462, "Alignment: Center or Left", 20, True)
    a.save("taskbar-places.svg")

    a = Art("Text size and Magnifier")
    a.path("M320 20V460", EDGE, sw=2, dash="8 8")
    a.text(160, 44, "Text size", 28, True); a.text(480, 44, "Magnifier", 28, True)
    a.text(160, 112, "Tickets", 22)
    a.arrow("M160 134V182", ACCENT)
    a.text(160, 244, "Tickets", 52, True)
    a.text(40, 330, "A", 20, True)
    a.text(280, 334, "A", 34, True)
    a.path("M62 322H252", "#94a3b8", sw=8); a.path("M62 322H180", ACCENT, sw=8); a.circle(180, 322, 14, ("#ffffff", ACCENT), 5)
    a.lines(160, 408, ("Bigger words", "everywhere"), 24, True)
    a.monitor(348, 90, 264, 200, "#dbeafe", stand=True)
    for i in range(4):
        a.path(f"M370 {122 + i * 30}h{100 - (i % 2) * 24}", "#64748b", sw=5)
    a.path("M530 232L594 326", INK, sw=18)
    a.circle(486, 186, 76, ("#ffffff", INK), 8)
    a.text(486, 180, "Night", 36, True); a.text(486, 222, "Train", 36, True)
    a.lines(480, 408, ("Zoom in on", "one part"), 24, True)
    a.save("text-size-magnifier.svg")

    a = Art("Narrator, live captions and mono audio")
    for k, (head, l1, l2) in enumerate((("Narrator", "Reads the", "screen aloud"), ("Live captions", "Shows speech", "as words"), ("Mono audio", "All sound in", "both ears"))):
        x = 8 + k * 212
        a.rect(x, 50, 200, 380, PANEL, 14, 2.5)
        a.text(x + 100, 94, head, 24, True)
        a.lines(x + 100, 370, (l1, l2), 21)
    a.icon("screen", 22, 160, 100)
    for i, r in enumerate((14, 32, 50)):
        a.path(f"M{130 + i * 22} {210 - r}Q{146 + i * 22 + r / 4} 210 {130 + i * 22} {210 + r}", ACCENT, sw=5)
    a.icon("volume", 278, 126, 84)
    a.rect(232, 226, 176, 96, ("#111827", "#111827"), 10, 0)
    for i, w in enumerate((140, 110, 126)):
        a.path(f"M250 {250 + i * 24}h{w}", "#ffffff", sw=8)
    # one earphone, two arrows joining into it
    a.path("M532 262Q540 320 510 340", "#334155", sw=7)
    a.circle(532, 236, 34, PURPLE, 4); a.circle(532, 236, 13, ("#6d28d9", "#6d28d9"), 0)
    a.arrow("M462 160Q470 196 504 212", ACCENT); a.arrow("M602 160Q594 196 560 212", ACCENT)
    a.text(462, 148, "L", 24, True); a.text(602, 148, "R", 24, True)
    a.save("read-and-hear.svg")

    a = Art("Four ways to control a PC")
    a.monitor(216, 150, 208, 150, NAVY)
    a.window(238, 170, 164, 106, "", bar=20)
    for i in range(3):
        a.path(f"M256 {210 + i * 20}h{124 - i * 24}", EDGE, sw=7)
    # mouse
    a.path("M70 62a34 42 0 0 1 68 0v22a34 36 0 0 1-68 0z", "#475569", "#ffffff", 3)
    a.path("M104 20V60M70 60H138", "#475569", sw=3); a.path("M104 30V48", "#475569", sw=7)
    a.text(104, 152, "Mouse", 22, True)
    a.icon("keyboard", 484, 22, 104)
    a.text(536, 152, "Keyboard", 22, True)
    a.icon("microphone", 62, 310, 92)
    a.text(108, 440, "Voice typing", 22, True)
    a.rect(468, 316, 146, 86, GREY, 10, 2.5)
    for r, (n, off) in enumerate(((5, 0), (4, 13))):
        for i in range(n):
            a.rect(478 + off + i * 26, 328 + r * 28, 21, 22, ("#ffffff", "#475569"), 4, 2)
    a.rect(500, 384, 80, 12, ("#ffffff", "#475569"), 4, 2)
    a.hand(544, 352, .9)
    a.text(528, 444, "On-screen keyboard", 22, True)
    a.arrow("M150 84L232 146", ACCENT); a.arrow("M478 84L408 146", ACCENT)
    a.arrow("M150 342L232 284", ACCENT); a.arrow("M460 342L408 284", ACCENT)
    a.save("ways-to-control.svg")


# ================= Section 9 =================
def s9():
    a = Art("Administrator and standard user accounts")
    for k, (head, col, l1, l2) in enumerate((("Administrator", PURPLE, ("Can change", "the whole PC"), ("Adds and", "removes people")),
                                             ("Standard user", BLUE, ("Uses apps", "and own files"), ("Cannot change", "things for others")))):
        x = 12 + k * 316
        a.rect(x, 16, 300, 448, col, 16, 2.5)
        a.circle(x + 150, 108, 66, ("#ffffff", col[1]), 3)
        a.icon("person", x + 104, 62, 92, col[1])
        if k == 0:
            a.circle(x + 212, 156, 32, AMBER, 3); a.icon("key", x + 190, 134, 44)
        a.text(x + 150, 232, head, 28, True, fill=col[1])
        a.lines(x + 150, 288, l1, 23, True)
        a.path(f"M{x + 50} 346H{x + 250}", col[1], sw=2)
        a.lines(x + 150, 390, l2, 23)
    a.save("account-types.svg")

    a = Art("Check, download and install, restart, up to date")
    for k, (n, t, col) in enumerate((("search", ("Check",), BLUE), ("download", ("Download", "and install"), BLUE), ("restart", ("Restart",), AMBER), ("tick-circle", ("Up to date",), GREEN))):
        x = 6 + k * 164
        a.rect(x, 80, 136, 188, col, 14, 2.5)
        a.icon(n, x + 40, 106, 56, col[1])
        a.lines(x + 68, 208 if len(t) > 1 else 220, t, 21, True)
        if k < 3:
            a.arrow(f"M{x + 139} 174h22", ACCENT)
    a.arrow("M402 276V316", AMBER[1])
    a.icon("clock-line", 372, 322, 60, AMBER[1])
    a.text(402, 420, "Choose a quiet time", 24, True)
    a.save("update-steps.svg")

    a = Art("Three parts of Windows Security")
    for k, (head, line, col) in enumerate(((("Virus and", "threat", "protection"), ("Scans files",), BLUE), (("Firewall",), ("Guards the", "network"), RED), (("SmartScreen",), ("Warns about", "sites and", "downloads"), AMBER))):
        x = 8 + k * 212
        a.rect(x, 20, 200, 440, PANEL, 16, 2.5)
        cx = x + 100
        a.path(f"M{cx} 40l72 28v54c0 44-30 76-72 92c-42-16-72-48-72-92V68z", col[1], col[0], 4)
        if k == 0:
            a.circle(cx - 8, 112, 27, ("#ffffff", INK), 6); a.path(f"M{cx + 12} 132L{cx + 34} 156", INK, sw=10)
        elif k == 1:
            a.rect(cx - 42, 90, 84, 66, ("#ffffff", RED[1]), 2, 3)
            a.path(f"M{cx - 42} 112h84M{cx - 42} 134h84M{cx} 90v22M{cx - 22} 112v22M{cx + 22} 112v22M{cx} 134v22", RED[1], sw=3)
        else:
            a.poly([(cx, 76), (cx + 44, 154), (cx - 44, 154)], ("#ffffff", AMBER[1]), 5); a.text(cx, 142, "!", 44, True)
        a.lines(cx, 262, head, 24, True)
        a.lines(cx, 376, line, 22)
    a.save("security-areas.svg")

    a = Art("Switches for camera, microphone and location")
    for k, (icon, name, on) in enumerate((("camera", "Camera", True), ("microphone", "Microphone", False), ("location", "Location", True))):
        y = 16 + k * 124
        a.rect(30, y, 580, 108, PANEL, 16, 2)
        a.icon(icon, 58, y + 26, 56)
        a.text(146, y + 64, name, 28, True, anchor="start")
        a.rect(420, y + 30, 96, 48, (ACCENT, ACCENT) if on else ("#ffffff", "#64748b"), 24, 3)
        a.circle(492 if on else 444, y + 54, 17, ("#ffffff", "#ffffff") if on else ("#64748b", "#64748b"), 0)
        a.text(558, y + 64, "On" if on else "Off", 28, True)
    a.lines(320, 420, ("You choose which apps", "may use them"), 24, True)
    a.save("permission-switches.svg")

    a = Art("A scam email with four warning signs")
    a.rect(14, 16, 392, 448, ("#ffffff", "#64748b"), 14, 2.5)
    a.icon("mail", 30, 36, 40); a.text(82, 62, "Moonlight Pay Office", 24, True, anchor="start")
    a.text(30, 176, "pay@m00nlight-pay.example.net", 19, anchor="start", fill=MUTED)
    a.path("M30 198H390", EDGE, sw=2)
    a.text(30, 118, "URGENT: pay on hold", 26, True, anchor="start", fill=RED[1])
    a.lines(30, 244, ("Send your password today", "or you will not be paid."), 21, anchor="start")
    a.button(100, 344, 220, 62, "Click here", True, 26)
    for n, t, y, tx in ((1, ("Hurry",), 110, 320), (2, ("Odd", "address"), 170, 344), (3, ("Asks for a", "password"), 270, 296), (4, ("Surprise", "link"), 375, 322)):
        a.leader(f"M438 {y}H{tx}", tx, y, RED[1])
        a.circle(456, y, 18, (RED[1], RED[1]), 1); a.text(456, y + 7, str(n), 20, True, fill="#ffffff")
        a.lines(482, y + 7 - (len(t) - 1) * 13, t, 22, True, gap=26, anchor="start")
    a.save("scam-clues.svg")


# ================= Section 10 =================
def s10():
    a = Art("Ending a stuck app in Task Manager")
    a.window(20, 76, 600, 328, "Task Manager", "taskmgr", bar=38, size=20)
    for x, w, t in ((34, 120, "Processes"), (160, 134, "Startup apps"), (300, 132, "Performance")):
        a.text(x + w / 2, 142, t, 19, t == "Processes")
    a.path("M54 152H134", ACCENT, sw=5)
    a.button(478, 122, 128, 38, "End task", True, 19)
    a.path("M34 170H606", EDGE, sw=2)
    for x, t in ((48, "Name"), (426, "CPU"), (516, "Memory")):
        a.text(x, 196, t, 18, True, anchor="start", fill=MUTED)
    for k, (icon, name, cpu, mem) in enumerate((("notepad", "Notepad", "1%", "20 MB"), ("browser", "Browser", "96%", "900 MB"), ("mail", "Mail", "0%", "60 MB"), ("explorer", "File Explorer", "2%", "80 MB"))):
        y = 208 + k * 46
        if k == 1:
            a.rect(32, y, 576, 44, ("#fee2e2", RED[1]), 8, 2.5)
            a.text(220, y + 29, "Not responding", 19, True, anchor="start", fill=RED[1])
        a.icon(icon, 46, y + 9, 26); a.text(82, y + 29, name, 19, anchor="start")
        a.text(426, y + 29, cpu, 19, anchor="start"); a.text(516, y + 29, mem, 19, anchor="start")
    a.text(190, 446, "1. Select the stuck app", 22, True); a.leader("M56 438H10V276H30", 32, 276)
    a.text(500, 36, "2. Then End task", 22, True); a.leader("M542 48V120", 542, 122)
    a.save("task-manager-parts.svg")

    a = Art("Used space, free space and what can be cleared")
    a.text(30, 50, "Drive", 28, True, anchor="start"); a.icon("storage", 112, 24, 34)
    a.rect(30, 76, 580, 80, ("#ffffff", "#475569"), 12, 3)
    a.rect(32, 78, 392, 76, (ACCENT, ACCENT), 10, 0)
    a.text(228, 126, "Used", 30, True, fill="#ffffff"); a.text(518, 126, "Free", 30, True)
    a.text(320, 204, "What you can clear", 24, True)
    for k, (icon, t) in enumerate((("file-other", ("Temporary", "files")), ("bin-full", ("Recycle", "Bin")), ("downloads", ("Downloads", "(check first!)")), ("file-image", ("Thumbnails",)))):
        x = 8 + k * 158
        a.rect(x, 228, 150, 228, AMBER if k == 2 else PANEL, 14, 2.5)
        a.icon(icon, x + 35, 254, 80)
        a.lines(x + 75, 386, t, 20, True)
    a.save("storage-space.svg")

    a = Art("The path from a PC to the internet")
    a.icon("pc", 14, 112, 100)
    a.icon("wifi", 188, 116, 92, ACCENT)
    a.path("M366 148V108M436 148V108", "#475569", sw=6)
    a.rect(346, 148, 110, 48, BLUE, 10, 3)
    for k in range(4):
        a.circle(368 + k * 22, 172, 5, GREEN, 2)
    a.path("M530 196C500 196 500 150 532 150C532 112 592 108 598 144C636 140 640 196 604 196Z", ACCENT, "#dbeafe", 3)
    for x, t in ((64, "PC"), (234, "Wi-Fi"), (401, "Router"), (566, "Internet")):
        a.text(x, 236, t, 22, True)
    for x1, x2 in ((124, 180), (288, 338), (462, 500)):
        a.arrow(f"M{x1} 168H{x2}", "#475569")
    for k, t in enumerate(("Airplane mode off", "Wi-Fi on", "Right network", "Router working")):
        y = 270 + k * 50
        a.rect(120, y, 400, 42, PANEL, 21, 2)
        a.badge(142, y + 21, k + 1)
        a.text(172, y + 28, t, 22, anchor="start")
    a.save("internet-path.svg")

    a = Art("Copies of files online and on a drive")
    a.text(320, 100, "Your PC", 24, True)
    ix, iy, iw, ih = a.monitor(232, 126, 176, 130, "#dbeafe")
    for i in range(3):
        a.icon("file-text", ix + 14 + i * 50, iy + 36, 38)
    a.icon("cloud", 24, 92, 140, ACCENT)
    a.icon("file-text", 76, 154, 36)
    a.text(94, 274, "Online copy", 24, True)
    a.icon("usb", 492, 100, 130, "#475569")
    a.lines(548, 274, ("Copy on", "a drive"), 24, True)
    a.arrow("M224 180H170", ACCENT); a.arrow("M416 180H496", ACCENT)
    a.rect(90, 384, 460, 60, GREEN, 30, 2.5)
    a.text(320, 423, "Two places are safer than one", 26, True)
    a.save("backup-copies.svg")

    a = Art("Fixes from the mildest to the strongest")
    for k, t in enumerate(("Restart", "Undo the last change", "Restore an earlier point", "Reset, keep my files", "Reset, remove everything")):
        y = 376 - k * 84
        x = 84 + k * 48
        col = (GREEN, GREEN, AMBER, AMBER, RED)[k]
        a.rect(x, y, 340, 84, col, 6, 3)
        a.text(x + 170, y + 50, t, 22, True)
    a.arrow("M44 440V60", ACCENT, sw=5)
    a.lines(152, 62, ("Try the", "lowest step", "first"), 23, True, fill=ACCENT)
    a.save("recovery-ladder.svg")


# ================= The section pictures (480 x 340) =================
class Small(Art):
    size = (480, 340)
    sheet = False


def sections():
    course = Course("windows-course")

    def add(n, name, s):
        (OUT / name).write_text(s.markup(), encoding="utf-8")
        course.entries[n] = {"src": f"windows-course/{name}", "width": 480, "height": 340, "alt": s.title}

    def desk(s, x=30, y=20, w=420, h=290):
        s.rect(x, y, w, h, ("#334155", "#1e293b"), 12, 2)
        s.rect(x + 8, y + 8, w - 16, h - 16, (NAVY, NAVY), 4, 0)

    def bar(s, x, y, w, icons):
        s.rect(x, y, w, 46, BAR, 0, 0)
        x0 = x + w / 2 - len(icons) * 20
        for i, n in enumerate(icons):
            s.icon(n, x0 + i * 40 + 4, y + 7, 32)

    s = Small("A desktop with icons, a moon and a taskbar with a Start button")
    desk(s)
    s.moon(360, 100, 44)
    s.icon("bin-empty", 58, 44, 56); s.icon("folder", 58, 118, 56); s.icon("file-text", 58, 192, 56)
    bar(s, 38, 256, 404, ("start", "explorer", "notepad", "browser", "settings"))
    add(1, "section-1-meet-the-desktop.svg", s)

    s = Small("Two windows with a pointer dragging one, and lines of text being typed")
    s.window(20, 20, 280, 210, "Notepad", "notepad", bar=38, size=20)
    for i, w in enumerate((200, 150, 180)):
        s.path(f"M44 {88 + i * 34}h{w}", EDGE, sw=8)
    s.window(180, 116, 280, 204, "Notepad", "notepad", bar=38, size=20, border=ACCENT, bw=5)
    s.text(204, 206, "Hello", 40, True, anchor="start"); s.path("M308 176v38", ACCENT, sw=4)
    for i, w in enumerate((220, 160)):
        s.path(f"M206 {244 + i * 32}h{w}", EDGE, sw=8)
    s.pointer(352, 130, 1.5)
    add(2, "section-2-windows-and-text.svg", s)

    s = Small("A folder with its subfolders and files")
    s.path("M240 130V160M90 190V160H390V190M240 160V190", "#64748b", sw=5)
    s.icon("folder", 176, 8, 128)
    s.icon("folder", 44, 186, 92); s.icon("file-text", 194, 190, 92); s.icon("file-image", 344, 190, 92)
    add(3, "section-3-files-and-folders.svg", s)

    s = Small("A settings cog with on and off switches and a volume slider")
    s.icon("settings", 20, 70, 190)
    for i, (n, on) in enumerate((("wifi", True), ("moon", False))):
        y = 44 + i * 92
        s.rect(236, y, 224, 70, ("#ffffff", "#64748b"), 14)
        s.icon(n, 254, y + 17, 36)
        s.rect(360, y + 18, 80, 36, (ACCENT, ACCENT) if on else ("#ffffff", "#64748b"), 18)
        s.circle(422 if on else 378, y + 36, 12, ("#ffffff", "#ffffff") if on else ("#64748b", "#64748b"), 0)
    s.rect(236, 228, 224, 70, ("#ffffff", "#64748b"), 14)
    s.icon("volume", 254, 245, 36)
    s.path("M310 263H436", "#94a3b8", sw=8); s.path("M310 263H390", ACCENT, sw=8); s.circle(390, 263, 14, ("#ffffff", ACCENT), 5)
    add(4, "section-4-everyday-settings.svg", s)

    s = Small("A magnifying glass over folders and files")
    s.icon("folder", 14, 30, 130); s.icon("file-image", 160, 40, 100); s.icon("file-zip", 26, 190, 108); s.icon("usb", 170, 190, 100, "#64748b")
    s.circle(336, 144, 98, ("#dbeafe", "#1e293b"), 12)
    s.path("M406 218L456 284", INK, sw=26)
    s.icon("file-text", 290, 98, 92)
    add(5, "section-5-find-and-organise.svg", s)

    s = Small("Three snapped windows and keyboard keys")
    s.rect(30, 10, 420, 220, ("#334155", "#1e293b"), 12, 2); s.rect(38, 18, 404, 204, (NAVY, NAVY), 4, 0)
    s.window(46, 26, 192, 188, bar=28)
    s.window(246, 26, 188, 90, bar=28); s.window(246, 124, 188, 90, bar=28)
    for i in range(4):
        s.path(f"M66 {80 + i * 32}h{150 - (i % 2) * 40}", EDGE, sw=8)
    for y in (78, 176):
        s.path(f"M266 {y}h140M266 {y + 20}h96", EDGE, sw=7)
    s.key(92, 258, "Win", 110, 62); s.text(240, 298, "+", 34, True); s.key(278, 258, "Z", 110, 62)
    add(6, "section-6-work-faster.svg", s)

    s = Small("App icons, a printer and headphones")
    for i, n in enumerate(("store", "paint", "film-quiz", "seat-planner")):
        x, y = 26 + (i % 2) * 108, 66 + (i // 2) * 108
        s.icon(n, x, y, 88)
    s.doc(312, 26, 76, 84, 3)
    s.rect(280, 90, 140, 80, GREY, 12); s.rect(294, 108, 112, 10, ("#334155", "#334155"), 3, 0); s.circle(402, 142, 7, GREEN, 2)
    s.doc(312, 140, 76, 52, 2)
    s.path("M286 292V268a64 64 0 0 1 128 0v24", "#334155", sw=12)
    s.rect(268, 268, 40, 64, PURPLE, 14); s.rect(392, 268, 40, 64, PURPLE, 14)
    add(7, "section-7-apps-and-devices.svg", s)

    s = Small("The accessibility symbol, a magnifier and colour choices")
    s.circle(140, 150, 112, (ACCENT, ACCENT), 0)
    s.icon("accessibility", 60, 70, 160, "#ffffff")
    s.circle(346, 100, 66, ("#ffffff", "#1e293b"), 10); s.path("M392 148L440 200", INK, sw=18)
    s.text(346, 122, "Aa", 62, True)
    for i, c in enumerate(("#2563eb", "#0d9488", "#7c3aed", "#ea580c", "#db2777")):
        s.circle(92 + i * 74, 302, 26, (c, c), 0)
    add(8, "section-8-make-windows-fit-you.svg", s)

    s = Small("A shield with a tick, a padlock and a suspicious message")
    s.icon("security", 26, 40, 250)
    s.rect(300, 36, 140, 140, ("#ffffff", "#475569"), 20); s.icon("lock", 322, 58, 96)
    s.rect(286, 208, 176, 108, ("#ffffff", "#475569"), 12)
    s.path("M290 214L374 270L458 214", LINE, sw=4)
    s.poly([(434, 250), (472, 316), (396, 316)], AMBER, 4); s.text(434, 308, "!", 36, True)
    add(9, "section-9-safe-and-private.svg", s)

    s = Small("A PC with a warning sign, a spanner and a backup symbol")
    s.monitor(30, 30, 270, 200, "#dbeafe")
    s.poly([(165, 68), (224, 174), (106, 174)], AMBER, 5); s.text(165, 162, "!", 64, True)
    # our own spanner
    s.raw('<g transform="translate(380 92) rotate(40)"><path d="M-16 20V118a16 16 0 0 0 32 0V20a46 46 0 0 0 10-78L18-52V-22L0-10L-18-22V-52L-26-58a46 46 0 0 0 10 78Z" fill="#cbd5e1" stroke="#475569" stroke-width="5" stroke-linejoin="round"/><circle cx="0" cy="114" r="6" fill="#475569"/></g>')
    s.icon("backup", 322, 228, 100)
    add(10, "section-10-fix-it-yourself.svg", s)

    path = COURSE_DIR / "course.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    found = [x for x in data.get("sections", []) if x.get("number") in course.entries]
    for x in found:
        x["picture"] = course.entries[x["number"]]
    if found:
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{path}: {len(found)} of {len(course.entries)} section pictures added" + ("" if len(found) == len(course.entries) else " (run again after make_win_course.py)"))


DRAW = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for draw in DRAW:
        draw()
    sections()
