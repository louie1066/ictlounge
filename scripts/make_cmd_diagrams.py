"""Draws the lesson diagrams of the Command Prompt course (images/cmd-course/*.svg, 640 x 480) and its nine section pictures
(480 x 340), and puts the section pictures in content/cmd-course/course.json (or in $CMD_OUT/course.json). Run it after
make_cmd_course.py. Never edit the SVG files: change this script and run it again, then
python3 scripts/fix_arrows.py --fix images/cmd-course/*.svg"""
import json
import math
import os
import pathlib

import section_pics_lib as L
from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, MONO, PURPLE, RED, ROOT, WHITE, Course, Pic

OUT = ROOT / "images" / "cmd-course"
from cmd_course_lib import CONTENT, FOLDERS
DARK, DTEXT = "#0c0c0c", "#cccccc"
CHAR = 0.6025      # width of one MONO character, in font sizes


class Art(Pic):
    """640 x 480 on its own white sheet, so it reads the same in light and dark mode."""
    size = (640, 480)

    def __init__(self, title):
        super().__init__(title)
        if self.size == (640, 480):
            self.rect(0, 0, 640, 480, ("#ffffff", "#ffffff"), 8, 0)

    def save(self, name):
        w, h = self.size
        s = self.svg().replace(f'viewBox="0 0 {L.W} {L.H}" width="{L.W}" height="{L.H}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"')
        (OUT / name).write_text(s, encoding="utf-8")

    # ---- reusable pieces
    def arrow(self, d, col=LINE, label=None, x=0, y=0, size=22, anchor="middle", mono=False, both=False):
        """A line with an arrow head in any colour, and an optional label."""
        mid = "a" if col == LINE else "a" + col[1:]
        if col != LINE and not any(f'id="{mid}"' in m for m in self.defs):
            self.defs.append(f'<marker id="{mid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{col}"/></marker>')
        start = f' marker-start="url(#{mid})"' if both else ""
        self.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="3.5" stroke-linejoin="round" marker-end="url(#{mid})"{start}/>')
        if label:
            self.text(x, y, label, size, True, mono=mono, anchor=anchor, fill=col if col != LINE else INK)

    def folder(self, x, y, w, h, col=AMBER, name=None, size=20, dash=None):
        """A folder with its tab on top; x, y is the top left of the tab. The name sits in the middle."""
        self.path(f"M{x} {y + h}V{y + 4}Q{x} {y} {x + 4} {y}H{x + w * .36}L{x + w * .44} {y + 11}H{x + w - 4}Q{x + w} {y + 11} {x + w} {y + 15}V{y + h}Z", col[1], col[0], 3, dash)
        if name:
            self.text(x + w / 2, y + 11 + (h - 11) / 2 + size * .36, name, size, True)

    def file(self, x, y, w, h, col=WHITE, dash=None, lines=True, edge=None):
        """A paper file with a folded corner."""
        c = w * .28
        edge = edge or (col[1] if col != WHITE else LINE)
        self.path(f"M{x} {y}H{x + w - c}L{x + w} {y + c}V{y + h}H{x}Z", edge, col[0], 3, dash)
        self.path(f"M{x + w - c} {y}V{y + c}H{x + w}", edge, sw=3, dash=dash)
        if lines:
            for k in range(3):
                yy = y + c + 10 + k * (h - c - 16) / 3
                self.path(f"M{x + 9} {yy:.0f}H{x + w - 9}", "#94a3b8", sw=3)

    def term(self, x, y, w, h, lines=(), size=18, bar=26, title="Command Prompt", lh=None):
        """A dark Command Prompt window. Returns the y where the black part starts."""
        self.rect(x, y, w, h, (DARK, "#475569"), 8, 3)
        if bar:
            self.raw(f'<path d="M{x + 1.5} {y + bar}V{y + 8}a6.5 6.5 0 0 1 6.5 -6.5H{x + w - 8}a6.5 6.5 0 0 1 6.5 6.5V{y + bar}Z" fill="#2b2b2b"/>')
            if title:
                self.text(x + 12, y + bar - 8, title, 17, anchor="start", fill="#f2f2f2")
        lh = lh or round(size * 1.55)
        for i, ln in enumerate(lines):
            self.text(x + 14, y + bar + size + 10 + i * lh, ln, size, mono=True, anchor="start", fill=DTEXT)
        return y + bar

    def lwin(self, x, y, w, h, title=None, bar=30):
        """A light window with a title bar. Returns the y where the page starts."""
        yy = self.window(x, y, w, h, bar)
        if title:
            self.text(x + 66, y + bar - 9, title, 18, True, anchor="start")
        return yy

    def cross(self, x, y, r=16):
        self.circle(x, y, r, RED, 2.5)
        self.path(f"M{x - r * .4} {y - r * .4}L{x + r * .4} {y + r * .4}M{x + r * .4} {y - r * .4}L{x - r * .4} {y + r * .4}", RED[1], sw=4)

    def warning(self, x, y, r=22):
        self.poly([(x, y - r), (x + r * 1.1, y + r * .8), (x - r * 1.1, y + r * .8)], AMBER, 3)
        self.text(x, y + r * .6, "!", round(r * 1.2), True)

    def pointer(self, x, y, s=1.0):
        self.poly([(x, y), (x, y + 30 * s), (x + 7 * s, y + 23 * s), (x + 13 * s, y + 35 * s), (x + 19 * s, y + 32 * s), (x + 13 * s, y + 21 * s), (x + 23 * s, y + 21 * s)], ("#ffffff", INK), 2.5)

    def bin(self, x, y, w=64, h=76, col=GREY):
        self.poly([(x + 5, y + 14), (x + w - 5, y + 14), (x + w - 11, y + h), (x + 11, y + h)], col, 3)
        self.rect(x, y + 5, w, 9, col, 3)
        self.rect(x + w * .33, y - 3, w * .34, 8, col, 2)
        for k in (.34, .5, .66):
            self.path(f"M{x + w * k} {y + 25}V{y + h - 10}", col[1], sw=3)

    def pc(self, x, y, s=1.0, screen=BLUE):
        """A screen on a stand, x, y the top left, 120 x 100 at s = 1."""
        self.rect(x, y, 120 * s, 78 * s, GREY, 6)
        self.rect(x + 8 * s, y + 8 * s, 104 * s, 62 * s, screen, 2, 2)
        self.rect(x + 51 * s, y + 78 * s, 18 * s, 14 * s, GREY, 1, 2)
        self.rect(x + 30 * s, y + 92 * s, 60 * s, 9 * s, GREY, 3, 2)

    def router(self, x, y, s=1.0):
        self.path(f"M{x + 22 * s} {y}V{y - 34 * s}M{x + 98 * s} {y}V{y - 34 * s}", LINE, sw=5)
        self.rect(x, y, 120 * s, 42 * s, BLUE, 8)
        for k in range(4):
            self.circle(x + (24 + k * 20) * s, y + 21 * s, 4 * s, GREEN, 2)

    def cloud(self, x, y, s=1.0):
        self.path(f"M{x + 22 * s} {y + 62 * s}C{x - 8 * s} {y + 60 * s} {x - 4 * s} {y + 22 * s} {x + 30 * s} {y + 26 * s}C{x + 34 * s} {y - 6 * s} {x + 84 * s} {y - 8 * s} {x + 90 * s} {y + 22 * s}C{x + 126 * s} {y + 18 * s} {x + 128 * s} {y + 62 * s} {x + 96 * s} {y + 62 * s}Z", BLUE[1], BLUE[0], 3)


# ================= Section 1 =================
def s1():
    a = Art("Two ways to do the same job: click or type")
    a.text(154, 40, "click", 30, True); a.text(486, 40, "type", 30, True)
    a.lwin(14, 62, 280, 260)
    for k, (fx, fy) in enumerate(((42, 120), (164, 120), (42, 218), (164, 218))):
        a.folder(fx, fy, 96, 70, AMBER)
    a.pointer(218, 160, 1.5)
    a.term(346, 62, 280, 260, ["C:\\>dir"], 24, 30, title=None)
    a.rect(466, 108, 12, 26, ("#cccccc", "#cccccc"), 0, 0)
    a.text(154, 366, "Point at a folder", 22); a.text(154, 396, "and click it", 22)
    a.text(486, 366, "Type the command", 22); a.text(486, 396, "dir and press Enter", 22)
    a.text(320, 448, "Same job, two ways", 24, True)
    a.save("clicks-or-words.svg")

    a = Art("A small radio studio")
    a.rect(20, 20, 600, 440, ("#eef2ff", "#94a3b8"), 14, 2)
    a.rect(150, 44, 340, 96, ("#7f1d1d", "#450a0a"), 12)
    a.text(320, 87, "Comet FM", 36, True, fill="#ffffff")
    a.circle(262, 116, 8, ("#f87171", "#fecaca"), 2); a.text(336, 124, "ON AIR", 24, True, fill="#fecaca")
    a.rect(40, 364, 560, 24, ("#d6a46c", "#7c4a1e"), 6)
    a.rect(66, 388, 20, 60, ("#d6a46c", "#7c4a1e"), 2); a.rect(554, 388, 20, 60, ("#d6a46c", "#7c4a1e"), 2)
    # microphone on a stand
    a.rect(100, 348, 100, 16, GREY, 6); a.path("M150 348V296", LINE, sw=8)
    a.path("M108 222v24a42 42 0 0 0 84 0v-24", LINE, sw=6); a.path("M150 288v10", LINE, sw=8)
    a.rect(122, 170, 56, 104, ("#cbd5e1", "#334155"), 28)
    for y in (196, 214, 232, 250):
        a.path(f"M132 {y}H168", "#334155", sw=3)
    a.pc(326, 164, 1.9, ("#dbeafe", "#1d4ed8"))
    for k, h in enumerate((28, 54, 40, 70, 36, 58, 24)):
        a.rect(372 + k * 20, 238 - h / 2, 11, h, ("#1d4ed8", "#1d4ed8"), 3, 0)
    a.save("comet-fm.svg")

    a = Art("The parts of dir /b Music")
    a.text(320, 66, "One command, three parts", 26, True)
    a.term(40, 100, 560, 110, bar=0)
    size, start = 44, 320 - 12 * CHAR * 44 / 2
    cw = CHAR * size
    for (i, word, col, lab, cx) in ((0, "dir", BLUE, "command", 120), (4, "/b", AMBER, "switch", 320), (7, "Music", GREEN, "argument", 520)):
        x = start + i * cw
        a.rect(x - 7, 126, len(word) * cw + 14, 60, col, 8)
        a.text(x, 171, word, size, True, mono=True, anchor="start")
        mx = x + len(word) * cw / 2
        a.arrow(f"M{mx:.0f} 192L{cx} 286")
        a.rect(cx - 86, 292, 172, 60, col, 10)
        a.text(cx, 331, lab, 26, True)
    for cx, t1, t2 in ((120, "what to do", ""), (320, "how to do it", ""), (520, "what to", "do it to")):
        a.text(cx, 386, t1, 21); a.text(cx, 414, t2, 21)
    a.save("command-parts.svg")

    a = Art("Three steps to open Command Prompt")
    for k, (lab1, lab2) in enumerate((("Press the", "Windows key"), ("Type", "cmd"), ("Click", "Command Prompt"))):
        x = 8 + k * 216
        a.rect(x, 60, 192, 360, ("#f8fafc", "#94a3b8"), 12, 2)
        a.circle(x + 96, 104, 26, ("#1d4ed8", "#1e3a8a")); a.text(x + 96, 114, str(k + 1), 28, True, fill="#ffffff")
        a.text(x + 96, 368, lab1, 22, True); a.text(x + 96, 398, lab2, 20 if len(lab2) > 12 else 22, True)
    for x in (200, 416):
        a.arrow(f"M{x + 1} 240h22")
    a.rect(44, 196, 120, 92, ("#e2e8f0", "#475569"), 12); a.rect(54, 204, 100, 68, ("#ffffff", "#94a3b8"), 8, 2); a.text(104, 245, "Windows", 20, True)
    a.rect(236, 214, 168, 48, ("#ffffff", "#475569"), 24); a.circle(262, 236, 9, ("#ffffff", "#475569")); a.path("M268 243l8 9", LINE, sw=4)
    a.text(290, 246, "cmd", 24, True, mono=True, anchor="start")
    a.rect(448, 208, 176, 60, BLUE, 8)
    a.rect(456, 222, 34, 30, (DARK, "#475569"), 4, 2); a.text(473, 243, ">_", 17, True, mono=True, fill=DTEXT)
    a.text(496, 236, "Command", 18, True, anchor="start"); a.text(496, 258, "Prompt", 18, True, anchor="start")
    a.pointer(560, 254, 1.3)
    a.save("open-cmd.svg")

    a = Art("A fake web page that asks you to paste a command")
    a.lwin(30, 30, 580, 300, "a fake web page")
    a.text(320, 112, "Prove you are human", 34, True)
    a.text(320, 156, "Copy this and paste it", 26)
    a.rect(140, 184, 360, 58, GREY, 8, 2); a.text(320, 220, "xxxx xxxx xxxx", 22, mono=True)
    a.rect(248, 260, 144, 48, BLUE, 10); a.text(320, 292, "Copy", 24, True)
    pts = [(96 + 56 * math.cos(math.radians(22.5 + 45 * i)), 400 + 56 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    a.poly(pts, ("#b91c1c", "#7f1d1d"), 4); a.text(96, 410, "STOP", 28, True, fill="#ffffff")
    a.rect(176, 356, 434, 90, RED, 12)
    a.text(393, 394, "A trick! Do not paste it.", 27, True)
    a.text(393, 428, "Close the page and tell an adult.", 21)
    a.save("paste-trick.svg")


# ================= Section 2 =================
def s2():
    a = Art("A folder tree from drive C: to news.wav")
    hi, lo = ("#fde68a", "#b45309"), GREY

    def link(d, on=False):
        a.path(d, "#b45309" if on else "#94a3b8", sw=7 if on else 3)
    link("M250 68V92", True); link("M250 134V154", True); link("M250 196V216", True)
    link("M250 258V278H560V300"); link("M250 278H400V300"); link("M250 278H240V300"); link("M250 278H80V300", True); link("M80 352V370", True)
    a.rect(190, 18, 120, 50, hi, 8); a.text(250, 52, "C:", 26, True, mono=True)
    a.text(326, 50, "drive, the root", 22, anchor="start")
    for y, n in ((92, "Users"), (154, "Sam"), (216, "Comet")):
        a.folder(190, y, 120, 42, hi, n, 21)
    for x, n, c in ((80, "Jingles", hi), (240, "Logs", lo), (400, "Music", lo), (560, "Shows", lo)):
        a.folder(x - 66, 300, 132, 52, c, n, 21)
    a.file(58, 370, 44, 46, hi, lines=False); a.text(112, 402, "news.wav", 20, True, anchor="start")
    a.rect(52, 428, 536, 40, hi, 8, 2); a.text(320, 455, "C:\\Users\\Sam\\Comet\\Jingles\\news.wav", 21, True, mono=True)
    a.save("folder-tree.svg")

    a = Art("Going down and up with cd")
    a.rect(20, 24, 130, 62, GREY, 8); a.text(85, 65, "C:\\", 28, True, mono=True)
    a.folder(170, 96, 170, 68, BLUE, "Sam", 26)
    a.folder(270, 222, 170, 68, BLUE, "Comet", 26)
    a.folder(370, 348, 170, 68, AMBER, "Music", 26)
    a.arrow("M346 140Q396 144 398 226", "#1d4ed8", "cd Comet", 394, 126, anchor="start", mono=True, size=22)
    a.arrow("M446 266Q500 270 504 350", "#1d4ed8", "cd Music", 494, 254, anchor="start", mono=True, size=22)
    a.arrow("M364 386Q312 382 310 298", "#15803d", "cd ..", 262, 378, mono=True, size=24)
    a.arrow("M455 420V448H64V92", "#6d28d9", "cd \\", 130, 434, mono=True, size=26)
    a.circle(554, 364, 9, RED); a.text(592, 394, "You are", 19, True); a.text(592, 418, "here", 19, True)
    a.save("up-and-down.svg")

    a = Art("A full path and a short path")
    for k, title in enumerate(("Full path", "Short path")):
        x = 6 + k * 320
        a.rect(x, 8, 308, 464, ("#f8fafc", "#94a3b8"), 10, 2)
        a.text(x + 154, 40, title, 26, True)
        a.path(f"M{x + 160} 92V104M{x + 160} 142V154M{x + 160} 192V204M{x + 160} 244V316M{x + 90} 340V316H{x + 232}V340", "#94a3b8", sw=3)
        a.rect(x + 108, 56, 104, 36, GREY, 6, 2); a.text(x + 160, 82, "C:", 22, True, mono=True)
        for y, n in ((104, "Users"), (154, "Sam")):
            a.folder(x + 108, y, 104, 38, GREY, n, 19)
        a.folder(x + 100, 204, 120, 46, BLUE if k else GREY, "Comet", 20)
        a.folder(x + 36, 340, 108, 48, GREEN, "Jingles", 20)
        a.folder(x + 178, 340, 108, 48, AMBER if k else GREY, "Music", 20)
    a.arrow("M108 74H36V316H96V336", "#6d28d9")
    a.text(160, 436, "C:\\Users\\Sam\\Comet\\Jingles", 17, True, mono=True, fill="#6d28d9")
    a.arrow("M558 340Q560 232 546 232", "#6d28d9", "..", 580, 268, size=30, mono=True)
    a.arrow("M420 232Q388 236 398 336", "#6d28d9")
    a.circle(550, 414, 7, RED, 2); a.text(550, 442, "You are here", 18, True)
    a.text(412, 436, "..\\Jingles", 21, True, mono=True, fill="#6d28d9")
    a.save("two-kinds-of-path.svg")


# ================= Section 3 =================
def s3():
    a = Art("mkdir makes the missing folders")
    a.term(60, 14, 520, 70, bar=0)
    a.text(320, 57, "mkdir Shows\\Drama\\Scripts", 27, mono=True, fill=DTEXT)
    a.folder(24, 108, 592, 358, BLUE)
    a.text(48, 156, "Shows", 28, True, anchor="start"); a.text(594, 156, "was already there", 22, anchor="end")
    a.folder(64, 180, 512, 262, GREEN)
    a.text(88, 228, "Drama", 28, True, anchor="start"); a.text(554, 228, "new", 26, True, anchor="end", fill=GREEN[1])
    a.folder(104, 252, 432, 166, ("#bbf7d0", GREEN[1]))
    a.text(320, 340, "Scripts", 30, True); a.text(320, 382, "new", 26, True, fill="#14532d")
    a.save("nested-folders.svg")

    a = Art("> writes new and >> adds")
    a.path("M320 20V460", "#94a3b8", sw=2, dash="8 8")
    for k in (0, 1):
        cx = 160 + k * 320
        a.file(cx - 60, 24, 120, 130, lines=False)
        for i, n in enumerate(("Mia", "Omar")):
            a.text(cx, 80 + i * 38, n, 24, mono=True)
        label = ">> adds" if k else "> writes new"
        a.arrow(f"M{cx - 40} 166V250", "#15803d" if k else "#b91c1c", label, cx - 22, 214, anchor="start", size=24)
    a.path("M126 72H194M126 110H194", "#b91c1c", sw=4)
    a.warning(52, 92, 28)
    a.file(100, 262, 120, 150, RED, lines=False); a.text(160, 344, "Chen", 24, True, mono=True)
    a.file(420, 262, 120, 150, GREEN, lines=False)
    for i, n in enumerate(("Mia", "Omar", "Chen")):
        a.text(480, 318 + i * 38, n, 24, i == 2, mono=True)
    a.text(160, 450, "Old lines are gone", 22, True); a.text(480, 450, "Old lines stay", 22, True)
    a.save("write-or-add.svg")

    a = Art("File extensions")
    a.text(320, 70, "extension", 30, True, fill="#6d28d9")
    a.path("M30 126V108Q30 98 40 98H304Q320 98 320 82Q320 98 336 98H600Q610 98 610 108V126", "#6d28d9", sw=4)
    items = (("notes", ".txt", "plain text", WHITE), ("monday", ".log", "plain text", WHITE), ("rocket-ride", ".mp3", "sound", BLUE), ("studio", ".jpg", "picture", GREEN), ("player", ".exe", "program", AMBER))
    size, x = 17, 9
    widths = [len(n + e) * CHAR * size for n, e, *_ in items]
    widths = [max(w, 96) for w in widths]
    gap = (622 - sum(widths)) / 4
    for (n, e, kind, col), w in zip(items, widths):
        cx = x + w / 2
        a.raw(f'<text x="{cx:.0f}" y="166" font-size="{size}" text-anchor="middle" font-family="{MONO}" fill="{INK}">{n}<tspan fill="#6d28d9" font-weight="700">{e}</tspan></text>')
        a.file(cx - 40, 190, 80, 106, col, lines=False)
        if e in (".txt", ".log"):
            for i in range(4):
                a.path(f"M{cx - 28:.0f} {228 + i * 16}H{cx + 28:.0f}", "#94a3b8", sw=4)
        elif e == ".mp3":
            a.circle(cx - 11, 268, 10, (BLUE[1], BLUE[1])); a.path(f"M{cx - 2:.0f} 268V224l22 9", BLUE[1], sw=5)
        elif e == ".jpg":
            a.circle(cx + 14, 236, 9, AMBER); a.poly([(cx - 32, 280), (cx - 10, 248), (cx + 6, 268), (cx + 14, 260), (cx + 32, 280)], (GREEN[1], GREEN[1]), 2)
        else:
            a.rect(cx - 28, 224, 56, 52, ("#ffffff", AMBER[1]), 4); a.path(f"M{cx - 28:.0f} 238H{cx + 28:.0f}", AMBER[1], sw=3); a.poly([(cx - 8, 247), (cx + 12, 257), (cx - 8, 267)], (AMBER[1], AMBER[1]), 2)
        a.text(cx, 332, kind, 20, True)
        x += w + gap
    a.text(320, 412, "The part after the dot shows", 24); a.text(320, 444, "what kind of file it is.", 24)
    a.save("file-extensions.svg")


# ================= Section 4 =================
def s4():
    a = Art("copy and move")
    for k, word in enumerate(("copy", "move")):
        x = 6 + k * 320
        a.rect(x, 30, 308, 420, ("#f8fafc", "#94a3b8"), 10, 2)
        a.text(x + 154, 84, word, 34, True, mono=True)
        for j, n in enumerate("AB"):
            fx = x + 14 + j * 160
            a.folder(fx, 140, 120, 176, AMBER)
            a.text(fx + 60, 350, f"folder {n}", 22, True)
            if k == 1 and j == 0:
                a.file(fx + 24, 176, 72, 92, ("#fef3c7", "#64748b"), "7 6", False)
                a.text(fx + 60, 296, "empty", 19)
            else:
                a.file(fx + 24, 176, 72, 92)
                a.text(fx + 60, 296, "news.txt", 19, True)
        a.arrow(f"M{x + 135} 220H{x + 173}", "#1d4ed8")
    a.text(160, 402, "Now there are two", 22); a.text(480, 402, "Still only one", 22)
    a.save("copy-or-move.svg")

    a = Art("Delete with the mouse, or with del")
    for y in (8, 244):
        a.rect(8, y, 624, 228, ("#f8fafc", "#94a3b8"), 10, 2)
    a.text(28, 42, "Delete with the mouse", 26, True, anchor="start")
    a.text(28, 278, "del", 28, True, mono=True, anchor="start")
    a.file(70, 90, 74, 94); a.arrow("M158 137H376", "#1d4ed8")
    a.pointer(122, 150, 1.2)
    a.bin(392, 98, 80, 94, GREEN)
    a.text(432, 218, "Recycle Bin", 20, True)
    a.arrow("M390 178Q272 236 152 178", "#15803d", "can come back", 272, 228, size=22)
    a.file(70, 318, 74, 94); a.arrow("M158 365H254", "#b91c1c")
    a.file(270, 318, 74, 94, ("#ffffff", "#64748b"), "7 6", False, "#64748b")
    a.text(307, 380, "?", 36, True, fill="#64748b")
    a.text(307, 450, "gone", 26, True, fill=RED[1])
    a.bin(472, 320, 80, 94, GREY)
    a.path("M456 308L568 424M568 308L456 424", "#b91c1c", sw=8)
    a.text(512, 456, "not in the bin", 20, True)
    a.save("no-recycle-bin.svg")


# ================= Section 5 =================
def s5():
    a = Art("The pattern *.wav")
    a.rect(220, 30, 200, 70, PURPLE, 12); a.text(320, 77, "*.wav", 34, True, mono=True)
    a.arrow("M236 106L124 226", "#15803d"); a.arrow("M320 106V226", "#15803d")
    for cx, n, col, ok in ((110, "news.wav", GREEN, True), (320, "weather.wav", GREEN, True), (530, "readme.txt", GREY, False)):
        a.file(cx - 50, 236, 100, 126, col)
        a.text(cx, 396, n, 22, True, mono=True)
        (a.tick if ok else a.cross)(cx, 436, 20)
    a.text(530, 200, "no match", 22, True, fill=RED[1])
    a.save("wildcard-star.svg")

    a = Art("The 3-2-1 backup")
    for k in range(3):
        a.rect(6 + k * 214, 24, 200, 300, ("#f8fafc", "#94a3b8"), 10, 2)
    a.pc(40, 100, 1.1)
    # USB drive
    a.rect(296, 90, 48, 40, GREY, 3); a.rect(305, 100, 9, 11, WHITE, 1, 2); a.rect(326, 100, 9, 11, WHITE, 1, 2)
    a.rect(282, 128, 76, 108, BLUE, 12)
    # another building, and a cloud
    a.rect(452, 132, 90, 108, AMBER, 4)
    a.poly([(444, 134), (497, 94), (550, 134)], RED, 3)
    for i in range(2):
        for j in range(2):
            a.rect(464 + i * 42, 146 + j * 36, 24, 22, WHITE, 2, 2)
    a.rect(486, 214, 22, 26, ("#b45309", "#78350f"), 2, 2)
    a.cloud(548, 62, .62)
    for k, (t1, t2) in enumerate((("copy 1:", "the PC"), ("copy 2:", "USB drive"), ("copy 3:", "another place"))):
        a.text(106 + k * 214, 276, t1, 22, True); a.text(106 + k * 214, 304, t2, 22, True)
    for k, (col, n, t) in enumerate(((GREEN, "3", "copies"), (BLUE, "2", "kinds of storage"), (AMBER, "1", "in another place"))):
        x = 6 + k * 214
        a.rect(x, 344, 200, 112, col, 12)
        a.text(x + 100, 400, n, 46, True); a.text(x + 100, 436, t, 22, True)
    a.save("backup-3-2-1.svg")

    a = Art("A mirror copy can delete files")
    a.text(134, 40, "Source: Comet", 23, True); a.text(492, 40, "Destination: backup", 23, True)
    a.folder(14, 60, 240, 320, BLUE); a.folder(360, 60, 266, 320, AMBER)

    def row(x, y, n, col=WHITE):
        a.file(x, y, 34, 42, col, lines=False); a.text(x + 46, y + 28, n, 19, True, mono=True, anchor="start")
    for x in (34, 384):
        row(x, 110, "readme.txt"); row(x, 180, "news.txt")
    a.rect(372, 250, 242, 108, RED, 8, 2)
    row(384, 262, "team-photo.jpg")
    a.path("M378 283H608", "#b91c1c", sw=5)
    a.text(493, 342, "deleted", 26, True, fill=RED[1])
    a.arrow("M262 180H350", "#6d28d9", "/mir", 307, 162, size=26, mono=True)
    a.text(320, 420, "/mir makes the backup the same as the source.", 22)
    a.text(320, 452, "Extra files in the backup are deleted.", 22, True)
    a.save("mirror-danger.svg")


# ================= Section 6 =================
def s6():
    a = Art("^ is the start of a line and $ is the end")
    size = 30
    w = 22 * CHAR * size
    x0 = 320 - w / 2
    a.rect(x0 - 12, 110, w + 24, 70, GREY, 8)
    a.text(x0, 156, "08:00 PLAY weather.wav", size, True, mono=True, anchor="start")
    for cx, s, col in ((x0 + 9, "^", "#1d4ed8"), (x0 + w - 9, "$", "#6d28d9")):
        a.circle(cx, 50, 28, (col, col)); a.text(cx, 61 if s == "$" else 66, s, 32, True, mono=True, fill="#ffffff")
        a.arrow(f"M{cx:.0f} 80V128", col)
    a.text(158, 228, "^ start of the line", 25, True, fill="#1d4ed8")
    a.text(482, 228, "$ end of the line", 25, True, fill="#6d28d9")
    for y, c, t in ((262, 'findstr "^08"', "finds lines that start with 08"), (362, 'findstr "wav$"', "finds lines that end with wav")):
        a.term(150, y, 340, 58, bar=0); a.text(320, y + 38, c, 26, mono=True, fill=DTEXT)
        a.text(320, y + 86, t, 22)
    a.save("findstr-anchors.svg")

    a = Art("A pipe from dir to find")
    a.term(6, 96, 172, 52, bar=0); a.text(92, 129, "dir /b Music", 18, mono=True, fill=DTEXT)
    a.rect(6, 168, 172, 160, BLUE, 8, 2)
    for i, n in enumerate(("neon-rain.mp3", "paper-moon.mp3", "rocket-ride.mp3", "slow-tide.mp3")):
        a.text(92, 200 + i * 36, n, 17, mono=True)
    a.rect(192, 104, 100, 36, ("#94d3a2", "#15803d"), 0)
    a.rect(180, 96, 18, 52, ("#4ade80", "#15803d"), 3); a.rect(286, 96, 18, 52, ("#4ade80", "#15803d"), 3)
    a.text(242, 70, "|", 46, True, mono=True)
    a.text(242, 176, "pipe", 22, True)
    a.term(306, 96, 144, 52, bar=0); a.text(378, 129, 'find "moon"', 18, mono=True, fill=DTEXT)
    a.arrow("M378 154Q378 222 468 236", "#1d4ed8")
    a.rect(476, 216, 160, 48, GREEN, 8); a.text(556, 246, "paper-moon.mp3", 17, True, mono=True)
    a.text(556, 298, "one line", 22, True); a.text(556, 326, "comes out", 22, True)
    a.text(320, 408, "The names flow through the pipe.", 24, True)
    a.text(320, 444, "find keeps only the lines with moon.", 24)
    a.save("pipe.svg")

    a = Art("Three channels of a command")
    a.rect(190, 180, 200, 120, PURPLE, 14); a.text(290, 250, "command", 30, True)
    a.arrow("M30 240H182", "#1d4ed8", "0 input", 104, 222, size=26)
    a.lwin(494, 150, 132, 180)
    a.text(560, 250, ">_", 34, True, mono=True)
    a.arrow("M396 206C440 206 420 182 488 182", "#15803d", "1 output", 396, 132, size=26)
    a.arrow("M396 274C440 274 420 298 488 298", "#b91c1c", "2 errors", 396, 356, size=26)
    a.text(396, 100, "> file", 24, mono=True)
    a.text(396, 392, "2> file", 24, mono=True)
    a.text(560, 362, "window", 22, True)
    a.text(320, 448, "> and 2> send the words to a file instead.", 22)
    a.save("three-channels.svg")


# ================= Section 7 =================
def s7():
    a = Art("A home network")
    a.path("M150 90L260 224M150 240H260M150 396L260 244", "#64748b", sw=4)
    a.path("M380 230H468", "#64748b", sw=4)
    a.router(260, 212)
    a.text(320, 290, "router", 24, True); a.text(320, 322, "default gateway", 20); a.text(320, 350, "192.168.1.1", 21, True, mono=True)
    a.pc(32, 30, 1.0)
    a.text(92, 156, "IP address", 20); a.text(92, 182, "192.168.1.24", 19, True, mono=True)
    # printer
    a.rect(58, 200, 68, 30, WHITE, 2); a.rect(34, 224, 116, 46, GREY, 8); a.rect(58, 254, 68, 34, WHITE, 2); a.circle(134, 238, 4, GREEN, 2)
    a.text(92, 320, "192.168.1.30", 19, True, mono=True)
    # phone
    a.rect(92 - 30, 348, 60, 104, ("#334155", "#0f172a"), 10); a.rect(92 - 23, 360, 46, 74, BLUE, 3, 2); a.circle(92, 443, 4, GREY, 1)
    a.cloud(472, 192, 1.3)
    a.text(550, 244, "internet", 22, True)
    a.save("home-network.svg")

    a = Art("Four steps of a network check-up")
    x = 5
    for k, (w, n1, n2, c1, c2) in enumerate(((116, "This PC", "", "ipconfig", ""), (128, "Router", "", "ping", "192.168.1.1"), (138, "Internet", "address", "ping", "203.0.113.10"), (164, "Website", "name", "ping", "www.example.com"))):
        cx = x + w / 2
        a.rect(x, 80, w, 270, (BLUE, GREEN, AMBER, PURPLE)[k], 10)
        a.circle(cx, 112, 21, ("#1d4ed8", "#1e3a8a")); a.text(cx, 121, str(k + 1), 25, True, fill="#ffffff")
        if k == 0: a.pc(cx - 36, 154, .6, WHITE)
        elif k == 1: a.router(cx - 36, 186, .6)
        elif k == 2: a.cloud(cx - 39, 162, .65)
        else:
            a.lwin(cx - 40, 154, 80, 62, bar=20); a.text(cx, 202, "www", 18, True)
        a.text(cx, 250, n1, 21, True); a.text(cx, 274, n2, 21, True)
        a.text(cx, 306, c1, 17, mono=True); a.text(cx, 330, c2, 17, mono=True)
        if k < 3: a.arrow(f"M{x + w + 2} 215h24")
        x += w + 28
    a.arrow("M60 396H580", "#1d4ed8")
    a.text(320, 436, "Start close, move outwards", 26, True)
    a.save("checkup-steps.svg")

    a = Art("Run as administrator")
    a.rect(46, 130, 108, 96, (DARK, "#475569"), 10); a.text(100, 190, ">_", 36, True, mono=True, fill=DTEXT)
    a.text(100, 260, "Command", 22, True); a.text(100, 288, "Prompt", 22, True)
    a.rect(220, 96, 390, 250, ("#ffffff", "#475569"), 10)
    a.text(276, 140, "Open", 24, anchor="start")
    a.rect(228, 176, 374, 68, ("#bfdbfe", "#1d4ed8"), 8)
    a.path("M250 188l18 -7 18 7v18q-2 18 -18 27q-16 -9 -18 -27z", "#1e3a8a", "#facc15", 3)
    a.text(300, 219, "Run as administrator", 24, True, anchor="start")
    a.text(276, 300, "Pin to Start", 24, anchor="start")
    a.pointer(548, 222, 1.5)
    a.rect(46, 66, 130, 42, AMBER, 20); a.text(111, 94, "right-click", 21, True)
    a.text(320, 400, "Use this only when a job needs it.", 24, True)
    a.text(320, 436, "Ask the person who looks after the PC.", 22)
    a.save("run-as-admin.svg")


# ================= Section 8 =================
def s8():
    a = Art("A batch file runs its commands in order")
    a.rect(10, 70, 134, 40, AMBER, 8); a.text(77, 97, "hello.bat", 19, True, mono=True)
    a.rect(10, 108, 252, 240, ("#ffffff", "#475569"), 6)
    a.term(380, 108, 250, 240, bar=30, title="Command Prompt")
    for i, (cmd, out) in enumerate((("echo Hello", "Hello"), ("echo Goodbye", "Goodbye"))):
        y = 180 + i * 70
        for x in (40, 410):
            a.circle(x, y, 17, ("#fde68a", "#b45309")); a.text(x, y + 7, str(i + 1), 20, True)
        a.text(68, y + 7, cmd, 22, mono=True, anchor="start")
        a.text(440, y + 7, out, 24, mono=True, anchor="start", fill=DTEXT)
    a.arrow("M274 232H370", "#1d4ed8", "run", 318, 212, size=28)
    a.text(136, 388, "the file in Notepad", 22, True); a.text(505, 388, "what you see", 22, True)
    a.text(320, 444, "Line 1 runs first, then line 2.", 24)
    a.save("batch-file.svg")

    a = Art("The words after a batch file name")
    size, n = 36, len("greet.bat  Mia  Chen")
    cw = CHAR * size
    x0 = 320 - n * cw / 2
    a.term(20, 60, 600, 108, bar=0)
    for i, word, col in ((0, "greet.bat", BLUE), (11, "Mia", AMBER), (16, "Chen", GREEN)):
        x = x0 + i * cw
        a.rect(x - 8, 82, len(word) * cw + 16, 62, col, 8)
        a.text(x, 126, word, size, True, mono=True, anchor="start")
    cx = x0 + 4.5 * cw
    a.path(f"M{cx:.0f} 176V262", LINE, sw=3); a.text(cx, 300, "the file", 28, True)
    for i, ln, col, v, tx in ((11, 3, AMBER, "%1", 372), (16, 4, GREEN, "%2", 516)):
        mx = x0 + (i + ln / 2) * cw
        a.arrow(f"M{mx:.0f} 176L{tx} 262")
        a.rect(tx - 55, 270, 110, 70, col, 10); a.text(tx, 318, v, 36, True, mono=True)
    a.text(320, 410, "%1 is the first word after the file name.", 23)
    a.text(320, 442, "%2 is the second word.", 23)
    a.save("bat-arguments.svg")

    a = Art("An IF and ELSE flow chart")
    a.diamond(320, 100, 170, 82, AMBER); a.text(320, 108, "Is the file there?", 23, True)
    a.arrow("M150 100H130V232", "#15803d", "yes", 108, 160, anchor="end", size=26)
    a.arrow("M490 100H510V232", "#b91c1c", "no (else)", 522, 160, anchor="start", size=24)
    a.rect(20, 240, 270, 76, GREEN, 10); a.text(155, 286, "News jingle ready", 23, True)
    a.rect(350, 240, 270, 76, RED, 10); a.text(485, 286, "News jingle missing", 23, True)
    a.arrow("M155 320V420H242"); a.arrow("M485 320V420H398")
    a.rect(250, 388, 140, 64, BLUE, 10); a.text(320, 429, "Go on", 26, True)
    a.save("if-else.svg")


# ================= Section 9 =================
def s9():
    a = Art("A loop with goto")

    def box(y, t, col, mono=True):
        a.rect(190, y, 340, 56, col, 10); a.text(360, y + 36, t, 22, True, mono=mono)
    box(18, "set count=1", GREY)
    box(114, ":top  show Round %count%", BLUE)
    box(210, "count = count + 1", GREY)
    a.diamond(360, 346, 130, 48, AMBER); a.text(360, 354, "count leq 3?", 22, True, mono=True)
    box(416, "Done", GREEN, False)
    a.arrow("M360 76V110"); a.arrow("M360 172V206"); a.arrow("M360 268V294")
    a.arrow("M228 346H90V142H184", "#15803d")
    a.text(166, 332, "yes", 26, True, fill="#15803d"); a.text(126, 112, "goto top", 22, True, mono=True, fill="#15803d")
    a.arrow("M360 394V412", "#b91c1c", "no", 386, 411, size=24, anchor="start")
    a.save("goto-loop.svg")

    a = Art("A menu that jumps to a label")
    a.term(170, 16, 300, 140, ["1 Hello", "2 Bye"], 28, 28, title=None, lh=44)
    for x, k, label, col in ((160, "1", ":hello  Hello!", GREEN), (480, "2", ":bye  Bye!", PURPLE)):
        a.rect(x - 38, 182, 76, 76, ("#e2e8f0", "#475569"), 12); a.rect(x - 28, 188, 56, 54, ("#ffffff", "#94a3b8"), 8, 2)
        a.text(x, 227, k, 34, True)
        a.arrow(f"M{x} 266V366")
        a.text(x + 12, 322, f"errorlevel {k}", 20, mono=True, anchor="start")
        a.rect(x - 130, 372, 260, 66, col, 10); a.text(x, 413, label, 24, True, mono=True)
    a.save("menu-choice.svg")

    a = Art("A for loop takes one file at a time")
    for i, n in enumerate(("neon-rain.mp3", "paper-moon.mp3", "rocket-ride.mp3")):
        y = 130 + i * 62
        a.file(14, y, 36, 46, BLUE, lines=False); a.text(58, y + 30, n, 17, True, mono=True, anchor="start")
    a.arrow("M224 215H292", "#1d4ed8")
    a.rect(300, 178, 92, 74, AMBER, 10); a.text(346, 226, "%f", 34, True, mono=True)
    a.arrow("M398 215H450", "#1d4ed8")
    a.term(456, 178, 170, 74, bar=0); a.text(541, 224, "echo %f", 24, mono=True, fill=DTEXT)
    a.arrow("M541 170C520 56 180 50 118 120", "#15803d", "next file", 330, 58, size=26)
    a.arrow("M118 312V400H418", "#6d28d9", "no files left", 260, 384, size=26)
    a.rect(428, 370, 130, 60, GREY, 30); a.text(493, 410, "end", 28, True)
    a.save("for-loop.svg")

    a = Art("The station menu")
    a.rect(190, 204, 260, 76, ("#ede9fe", "#6d28d9"), 12); a.text(320, 237, "Menu", 26, True); a.text(320, 266, "(station.bat)", 20, mono=True)
    for x, y, t, col in ((14, 56, "Morning check", BLUE), (426, 56, "Backup to D:", GREEN), (14, 366, "Count errors", AMBER), (426, 366, "Quit", GREY)):
        a.rect(x, y, 200, 70, col, 12); a.text(x + 100, y + 43, t, 23, True)
    for d, key, x, y in (("M214 202L124 134", "1", 142, 186), ("M426 202L516 134", "2", 498, 186), ("M214 282L124 358", "3", 142, 318), ("M426 282L516 358", "Q", 498, 318)):
        a.arrow(d, "#1d4ed8", key, x, y, size=28)
    for d, x, y in (("M220 80Q300 86 300 196", 262, 46), ("M420 80Q340 86 340 196", 390, 46), ("M220 412Q300 406 300 288", 290, 450)):
        a.arrow(d, "#15803d", "goto menu", x, y, size=19)
    a.save("station-menu.svg")


# ================= The section pictures (480 x 340) =================
class Small(Art):
    size = (480, 340)


def sections():
    course = Course("cmd-course")

    s = Small("A Command Prompt window with the command help typed, and a keyboard below it")
    s.term(60, 16, 360, 190, ["C:\\Users\\Sam>help"], 24, 32)
    s.rect(324, 68, 13, 24, (DTEXT, DTEXT), 0, 0)
    s.rect(60, 224, 360, 104, GREY, 12)
    for r, (n, off) in enumerate(((10, 0), (9, 16))):
        for i in range(n):
            s.rect(78 + off + i * 33, 238 + r * 28, 27, 22, ("#ffffff", "#475569"), 4, 2)
    s.rect(150, 294, 180, 22, ("#ffffff", "#475569"), 4, 2)
    course.add(1, "section-1-meet-the-command-prompt.svg", s)

    s = Small("A tree of folders with a magnifying glass over the folder that holds a lost file")
    s.path("M200 80V112M70 146V112H330V146M200 112V146M330 200V238", "#64748b", sw=5)
    s.folder(150, 20, 100, 64, AMBER)
    for x in (20, 150, 280):
        s.folder(x, 146, 100, 64, AMBER)
    s.file(302, 238, 56, 72, BLUE)
    s.circle(346, 268, 62, ("none", "#1e293b"), 9)
    s.path("M392 312L428 330", INK, sw=16)
    course.add(2, "section-2-find-your-way-around.svg", s)

    s = Small("A new folder, and a text file whose lines show in a Command Prompt window")
    s.folder(16, 40, 130, 100, AMBER)
    s.circle(140, 134, 24, GREEN); s.path("M140 122v24M128 134h24", GREEN[1], sw=6)
    s.file(46, 188, 100, 130)
    s.arrow("M158 252H208", "#1d4ed8")
    s.term(218, 70, 246, 230, ["Mia", "Omar", "Chen"], 28, 28, title=None, lh=52)
    course.add(3, "section-3-make-and-read-files.svg", s)

    s = Small("A file is copied from one folder to another, with a recycle bin and a warning sign below")
    for x in (20, 310):
        s.folder(x, 20, 150, 150, AMBER)
        s.file(x + 45, 56, 62, 82)
    s.arrow("M182 96H296", "#1d4ed8")
    s.bin(150, 210, 82, 104)
    s.warning(324, 266, 50)
    course.add(4, "section-4-copy-move-rename-delete.svg", s)

    s = Small("Many files picked at once by the pattern *.wav and copied to a USB drive")
    for i in range(3):
        for j in range(3):
            s.file(24 + i * 68 + j * 8, 90 + j * 62, 52, 66, GREEN if i < 2 else GREY, lines=False)
    s.rect(40, 16, 168, 54, PURPLE, 12); s.text(124, 53, "*.wav", 30, True, mono=True)
    s.arrow("M252 180H340", "#15803d")
    s.rect(380, 80, 52, 44, GREY, 3); s.rect(390, 92, 9, 11, WHITE, 1, 2); s.rect(413, 92, 9, 11, WHITE, 1, 2)
    s.rect(364, 122, 84, 150, BLUE, 14)
    course.add(5, "section-5-many-files-at-once.svg", s)

    s = Small("A magnifying glass on a page of lines, a pipe sign and a sorted list")
    s.file(20, 40, 170, 250, lines=False)
    for i, w in enumerate((120, 90, 135, 105, 130, 80)):
        s.path(f"M40 {100 + i * 30}h{w}", "#94a3b8", sw=7)
    s.circle(118, 160, 52, ("none", "#1e293b"), 9); s.path("M156 200L196 244", INK, sw=15)
    s.text(248, 190, "|", 96, True, mono=True)
    s.rect(310, 60, 150, 220, BLUE, 12)
    for i, t in enumerate(("A", "B", "C", "D")):
        s.text(336, 108 + i * 48, t, 30, True, mono=True)
        s.path(f"M364 {98 + i * 48}H{434 - (i % 2) * 24}", BLUE[1], sw=8)
    course.add(6, "section-6-search-sort-and-join.svg", s)

    s = Small("A PC with a heartbeat line on its screen, joined to a router and the internet")
    s.pc(20, 70, 2.0, ("#dcfce7", "#15803d"))
    s.path("M50 148H90L106 118L128 180L146 148H228", GREEN[1], sw=6)
    s.path("M390 236V160", "#64748b", sw=5)
    s.path("M140 272V304H360V282", "#64748b", sw=5)
    s.router(330, 236, 1.0)
    s.cloud(326, 70, 1.15)
    course.add(7, "section-7-pc-and-network-check-up.svg", s)

    s = Small("A batch file with a list of commands and a large play button")
    s.file(40, 24, 230, 290, lines=False)
    s.text(60, 66, "jobs.bat", 26, True, mono=True, anchor="start")
    for i, t in enumerate(("@echo off", "echo Hello", "dir /b", "pause")):
        s.text(60, 126 + i * 46, t, 24, mono=True, anchor="start")
    s.circle(372, 180, 78, GREEN, 5)
    s.poly([(346, 136), (346, 224), (422, 180)], (GREEN[1], GREEN[1]), 4)
    course.add(8, "section-8-batch-files.svg", s)

    s = Small("A menu with three numbered choices in a Command Prompt window, and arrows going round in a loop")
    s.term(20, 40, 290, 260, bar=30, title=None)
    for i, t in enumerate(("Play", "List", "Quit")):
        s.text(48, 130 + i * 60, f"{i + 1}. {t}", 30, mono=True, anchor="start", fill=DTEXT)
    s.arc_arrow(396, 170, 56, 20, 160)
    s.arc_arrow(396, 170, 56, 200, 340)
    course.add(9, "section-9-loops-menus-and-the-final-project.svg", s)

    for folder, numbers in FOLDERS.items():
        path = CONTENT / folder / "course.json"
        data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        found = [x for x in data.get("sections", []) if x.get("number") in course.entries]
        if len(found) != len(numbers):
            print(f"{path}: not the final course.json yet ({len(found)} of {len(numbers)} sections); run again after make_cmd_course.py")
            continue
        for x in found:
            x["picture"] = course.entries[x["number"]]
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{path}: {len(found)} section pictures added")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for draw in (s1, s2, s3, s4, s5, s6, s7, s8, s9):
        draw()
    sections()
