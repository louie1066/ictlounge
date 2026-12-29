"""Draws the Operating Systems lesson's own pictures (no brand names on screen designs, logos or third-party art).
Reuses the small device drawings in the other scripts. Run: python3 scripts/operating_systems_diagrams.py"""
from computer_hardware_diagram import R, C, P, rep, keyboard, mouse, monitor, cpu, ram, hdd
from computer_system_types_diagram import printer, tower
from computer_components_diagrams import mid
from analogue_digital_diagrams import person, block
from software_examples import T, B, G, OUT, FONT, INK

def save(name, w, h, body, bg="#ffffff"):
    (OUT / f"operating-systems-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n{B(0, 0, w, h, bg)}\n{body}\n</svg>\n', encoding="utf-8")
def code(x, y, text, size=30, col="#ffffff"):   # text on a command screen: every letter has the same width
    return f'<text x="{x}" y="{y}" font-family="Consolas, Menlo, \'Courier New\', monospace" font-size="{size}" fill="{col}" textLength="{len(text)*size*.56:.0f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{text}</text>'
def folder(x, y, s=1, name=""):
    return G(x, y, s, P("M-34 -26 h24 l10 10 h34 v42 h-68 Z", "#fbbf24", "#92400e", 2.5) + P("M-34 -8 H34", s="#92400e", sw=2)) + (mid(x, y + 26*s + 28, name, 24, INK, True) if name else "")
def file(x, y, s=1, name="", col="#1d5f8a"):
    return G(x, y, s, P("M-24 -30 h32 l16 16 v46 h-48 Z", "#ffffff", INK, 2.5) + P("M8 -30 v16 h16", s=INK, sw=2.5) + "".join(P(f"M-14 {-6 + i*11} H14", s=col, sw=4) for i in range(3))) + (mid(x, y + 32*s + 26, name, 24, INK, True) if name else "")
def bin_(x, y, s=1, name=""):
    return G(x, y, s, P("M-24 -16 L-18 32 H18 L24 -16 Z", "#e2e8f0", INK, 2.5) + R(-29, -26, 58, 10, "#94a3b8", 3) + R(-9, -34, 18, 8, "#94a3b8", 2) + P("M-9 -6 L-6 22 M9 -6 L6 22 M0 -6 V22", s="#64748b", sw=3)) + (mid(x, y + 32*s + 26, name, 24, INK, True) if name else "")
def pointer(x, y, s=1):
    return G(x, y, s, P("M0 0 L0 46 L11 36 L19 54 L29 50 L21 32 L36 32 Z", "#ffffff", INK, 3.5))
def win(x, y, w, h, title, col="#1e3a5f", inside=""):   # one window with a title bar and three buttons
    d = "".join(C(x + w - 20 - i*22, y + 21, 6, "#ffffff", "none", 0) for i in range(3))
    return R(x, y, w, h, "#ffffff", 8, col, 4) + P(f"M{x} {y + 42} V{y + 8} Q{x} {y} {x + 8} {y} H{x + w - 8} Q{x + w} {y} {x + w} {y + 8} V{y + 42} Z", col, col, 2) + T(x + 16, y + 30, title, 25, "#ffffff", True) + d + f'<g transform="translate({x} {y + 42})">{inside}</g>'
def menu(x, y, items, w=230, on=1):
    body = R(x, y, w, len(items)*44 + 12, "#ffffff", 6, INK, 3)
    return body + "".join((B(x + 4, y + 6 + i*44, w - 8, 44, "#bfdbfe", 4) if i == on else "") + T(x + 20, y + 37 + i*44, t, 27, INK, i == on) for i, t in enumerate(items))
def wall(w, h, bar=True):   # desktop background with a task bar
    b = B(0, 0, w, h, "#7dd3fc") + P(f"M0 {h*.72} Q{w*.25} {h*.5} {w*.52} {h*.7} T{w} {h*.6} V{h} H0 Z", "#38bdf8", "none", 0)
    return b + ((B(0, h - 58, w, 58, "#0f2740") + C(34, h - 29, 17, "#38bdf8", "#ffffff", 3) + "".join(R(74 + i*50, h - 45, 32, 32, c, 6, "#ffffff", 2) for i, c in enumerate(("#fbbf24", "#22c55e", "#f472b6"))) + T(w - 24, h - 19, "09:41", 27, "#ffffff", True, "end")) if bar else "")
def lines(x, y, n, w, gap=26, col="#94a3b8"):
    return "".join(P(f"M{x} {y + i*gap} H{x + w - (i % 3)*w*.18:.0f}", s=col, sw=6) for i in range(n))
def table(w, h):
    return "".join(P(f"M0 {i*34} H{w}", s="#94a3b8", sw=2) for i in range(1, h//34 + 1)) + "".join(P(f"M{i*w/4:.0f} 0 V{h}", s="#94a3b8", sw=2) for i in range(1, 4)) + B(2, 1, w - 4, 32, "#ccfbf1")

# ---------- 1. CLI and GUI side by side ----------
def types():
    def pc(x, inside): return R(x, 80, 520, 330, "#1f2933", 14) + f'<g transform="translate({x + 16} 96)">{inside}</g>' + R(x + 220, 410, 80, 40, "#6b7280") + R(x + 150, 446, 220, 18, "#6b7280", 6)
    cli = B(0, 0, 488, 298, "#05070d", 4) + "".join(code(20, 48 + i*46, t, 30, c) for i, (t, c) in enumerate((("C:\\&gt;dir".replace("&gt;", ">"), "#ffffff"), ("HOMEWORK   folder", "#e2e8f0"), ("PHOTOS     folder", "#e2e8f0"), ("NOTES.TXT  file", "#e2e8f0"), ("C:\\>_", "#ffffff"))))
    gui = f'<svg width="488" height="298" viewBox="0 0 780 476">{wall(780, 476)}{folder(74, 70, 1.3)}{folder(74, 190, 1.3)}{file(74, 310, 1.2)}{win(170, 40, 540, 330, "My files", "#1e3a5f", folder(110, 90, 1.7) + folder(270, 90, 1.7) + file(420, 90, 1.5) + lines(60, 190, 3, 400, 34))}{pointer(420, 260, 1.7)}</svg>'
    save("cli-and-gui", 1160, 480, pc(20, cli) + pc(620, gui) + mid(280, 52, "Command Line Interface (CLI)", 36, INK, True) + mid(880, 52, "Graphical User Interface (GUI)", 36, INK, True))

def dialogue():      # a voice conversation with the computer, in the same monitor frame as the CLI and GUI examples
    def bubble(x, y, w, t, fill, col, left):
        tail = f"M{x + 26} {y + 52} l-14 18 l34 -18 Z" if left else f"M{x + w - 26} {y + 52} l14 18 l-34 -18 Z"
        return R(x, y, w, 56, fill, 18, "none", 0) + P(tail, fill, "none", 0) + mid(x + w/2, y + 38, t, 30, col, True)
    mic = (C(244, 262, 28, "#dc2626", "#ffffff", 3) + R(235, 244, 18, 28, "#ffffff", 9, "none", 0)
           + P("M228 262 Q228 280 244 280 Q260 280 260 262 M244 280 V286", s="#ffffff", sw=4)
           + "".join(P(f"M{244 + d*x} {262 - h} V{262 + h}", s="#38bdf8", sw=7) for d in (-1, 1) for x, h in ((48, 9), (68, 20), (88, 12), (108, 6))))
    screen = (B(0, 0, 488, 298, "#0f2740", 4) + bubble(174, 16, 298, "Set alarm for 07:30", "#38bdf8", INK, False)
              + bubble(16, 112, 332, "Alarm set for 07:30.", "#ffffff", INK, True) + mic)
    frame = R(20, 80, 520, 330, "#1f2933", 14) + f'<g transform="translate(36 96)">{screen}</g>' + R(240, 410, 80, 40, "#6b7280") + R(170, 446, 220, 18, "#6b7280", 6)
    save("example-dialogue", 540, 404, f'<g transform="translate(-10 -70)">{frame}</g>')

# ---------- 2. Nine tasks of an operating system ----------
def tasks():
    run = win(-70, -50, 140, 100, "", "#1e3a5f", P("M56 8 L88 28 L56 48 Z", "#22c55e", INK, 2))
    lock = R(-34, -8, 68, 52, "#fbbf24", 8, INK, 3) + P("M-22 -8 V-26 C-22 -54 22 -54 22 -26 V-8", s=INK, sw=9) + C(0, 14, 7, INK, "none", 0) + P("M0 14 V30", s=INK, sw=6)
    warn = P("M0 -48 L54 44 H-54 Z", "#facc15", INK, 4) + P("M0 -16 V14", s=INK, sw=9) + C(0, 30, 5, INK, "none", 0)
    link = G(-52, 0, .62, file(0, 0, 1.4)) + P("M-20 -10 H14 M8 -18 L18 -10 L8 -2 M18 14 H-16 M-10 6 L-20 14 L-10 22", s=INK, sw=4) + G(52, 0, .62, cpu())
    items = [(G(-36, 0, .6, keyboard()) + G(46, 0, .62, monitor()), "Handles inputs", "and outputs"), (printer(), "Recognises", "new devices"), (folder(-24, -4, 1.1) + file(36, 6, 1), "Manages files", "and folders"),
             (run, "Loads and", "runs programs"), (ram(), "Shares out", "the memory"), (warn, "Warns the user", "about problems"),
             (hdd(), "Finds and saves", "data on disk"), (lock, "Keeps the", "system secure"), (link, "Links software", "and hardware")]
    body = B(0, 0, 900, 90, "#1e3a5f") + mid(450, 60, "Tasks of an operating system", 44, "#ffffff", True)
    for i, (art, a, b) in enumerate(items):
        x, y = 152 + (i % 3)*298, 102 + (i//3)*196
        body += B(x - 142, y, 284, 188, ("#dbe7f7", "#cde8c4", "#fde68a")[(i + i//3) % 3], 14) + G(x, y + 58, .82, art) + mid(x, y + 142, a, 32, INK, True) + mid(x, y + 176, b, 32, INK, True)
    save("tasks", 900, 690, body)

# ---------- 3. The interface sits between the human and the computer ----------
def interface():
    body = ""
    for y, fill, edge, name, art in ((10, "#dbe7f7", "#2b5797", "Human", G(110, 58, .72, person())), (225, "#fde68a", "#b45309", "Interface", win(46, 28, 128, 96, "", "#b45309") + pointer(104, 84, .8)), (440, "#cde8c4", "#2e7d32", "Computer", G(110, 72, .95, monitor()))):
        body += R(20, y, 660, 150, fill, 14, edge, 4) + f'<g transform="translate(20 {y})">{art}</g>' + mid(430, y + 94, name, 58, INK, True)
    save("interface", 700, 600, body + "".join(block(260, y, 56, 64, 90) + block(500, y, 56, 64, -90) for y in (193, 408)))

# ---------- 4. A command line screen ----------
def cli():
    rows = ["C:\\School>dir", "", "Folder of C:\\School", "", "12/01/2026  &lt;DIR>  Homework", "12/01/2026  &lt;DIR>  Photos", "15/01/2026   2,048  notes.txt", "", "C:\\School>_"]
    body = B(10, 10, 780, 580, "#05070d", 12) + R(10, 10, 780, 56, "#334155", 12, "none", 0) + B(10, 46, 780, 20, "#334155") + T(32, 49, "Command line", 30, "#ffffff", True) + "".join(C(764 - i*30, 38, 8, "#ffffff", "none", 0) for i in range(3))
    for i, t in enumerate(rows):
        n = len(t.replace("&lt;", "<"))
        if t: body += code(36, 116 + i*54, t, 40).replace(f'textLength="{len(t)*40*.56:.0f}"', f'textLength="{n*40*.56:.0f}"')
    save("cli-screen", 800, 600, body + P("M424 536 H312", s="#fca5a5", sw=6) + P("M306 536 L328 524 V548 Z", "#fca5a5", "none", 0) + R(424, 498, 340, 76, "#ffffff", 10, "#b91c1c", 4) + mid(594, 548, "Command prompt", 35, INK, True))

# ---------- 5. How a command line is used ----------
def cli_steps():
    scr = lambda *t: B(-126, -86, 252, 172, "#05070d", 8) + "".join(code(-110, -40 + i*44, s, 29, c) for i, (s, c) in enumerate(t))
    body = ""
    for x, art, l in ((166, G(0, 0, 1.75, keyboard()), ("A keyboard is", "used to type...")), (500, scr(("C:\\>md Music", "#ffffff")), ("in commands...",)), (834, scr(("C:\\>md Music", "#ffffff"), ("", "#fff"), ("C:\\>_", "#4ade80")), ("at the command", "prompt..."))):
        body += B(x - 152, 10, 304, 330, "#dbe7f7", 14) + f'<g transform="translate({x} 120)">{art}</g>' + "".join(mid(x, (268 if len(l) > 1 else 288) + i*40, t, 30, INK, True) for i, t in enumerate(l))
    save("cli-steps-2", 1000, 350, body + "".join(P(f"M{x} 94 L{x + 26} 120 L{x} 146 Z", INK, "#ffffff", 3) for x in (320, 654)))

# ---------- 6. A graphical desktop ----------
def gui_scene():
    return (wall(800, 600) + folder(76, 70, 1.25, "Homework") + folder(76, 200, 1.25, "Music") + bin_(76, 330, 1.1, "Bin")
            + win(330, 40, 440, 300, "My files", "#1e3a5f", folder(90, 70, 1.3) + folder(220, 70, 1.3) + file(350, 70, 1.2) + lines(50, 150, 4, 340, 28)) + menu(14, 402, ("Settings", "Programs", "Turn off"), 220))
def gui_screen():
    save("gui-screen", 800, 600, gui_scene() + win(300, 250, 400, 250, "Word processor", "#1d5f8a", T(26, 52, "My story", 34, INK, True) + lines(26, 90, 4, 340, 28)) + pointer(190, 470, 1.3))

# ---------- 7. WIMP, one picture each ----------
def wimp():
    head = lambda t: B(0, 0, 800, 100, "#1e3a5f") + f'<text x="400" y="74" font-size="64" font-weight="bold" text-anchor="middle" fill="#ffffff"><tspan fill="#fde047">{t[0]}</tspan>{t[1:]}</text>'
    desk = lambda: f'<g transform="translate(0 100)">{wall(800, 500, False)}</g>'
    save("wimp-windows", 800, 600, desk() + head("Windows") + win(30, 130, 460, 280, "My files", "#1e3a5f", folder(90, 80, 1.5) + folder(240, 80, 1.5) + lines(40, 170, 2, 330)) + win(300, 210, 460, 270, "Word processor", "#1d5f8a", T(30, 54, "My story", 36, INK, True) + lines(30, 96, 4, 390, 34)) + win(110, 340, 440, 240, "Spreadsheet", "#0f766e", table(440, 196)))
    icon = lambda x, y, art, name: G(x, y, 1, art) + mid(x, y + 106, name, 36, INK, True)
    app = lambda c, art: R(-52, -52, 104, 104, c, 20, "#ffffff", 5) + art
    note = P("M-12 26 V-26 L26 -34 V18", s="#ffffff", sw=8) + C(-22, 26, 12, "#ffffff", "none", 0) + C(16, 18, 12, "#ffffff", "none", 0)
    pen = P("M-30 32 L-24 8 L18 -34 L36 -16 L-6 26 Z", "#ffffff", "none", 0)
    grid = "".join(R(-32 + c*22, -32 + r*22, 18, 18, "#ffffff", 2, "none", 0) for r in range(3) for c in range(3))
    save("wimp-icons", 800, 600, desk() + head("Icons") + icon(140, 210, folder(0, 0, 1.7), "Folder") + icon(400, 210, file(0, 0, 1.7), "File") + icon(660, 210, bin_(0, 0, 1.7), "Bin") + icon(140, 440, app("#7c3aed", note), "Music") + icon(400, 440, app("#1d5f8a", pen), "Write") + icon(660, 440, app("#0f766e", grid), "Sheets"))
    big = lambda x, y, items, w, on: R(x, y, w, len(items)*72 + 16, "#ffffff", 8, INK, 4) + "".join((B(x + 5, y + 8 + i*72, w - 10, 72, "#bfdbfe", 4) if i == on else "") + T(x + 26, y + 58 + i*72, t, 40, INK, i == on) for i, t in enumerate(items))
    save("wimp-menus", 800, 600, desk() + head("Menus") + B(0, 100, 800, 70, "#e2e8f0") + B(16, 106, 120, 60, "#bfdbfe", 6) + T(36, 150, "File", 42, INK, True) + T(168, 150, "Edit", 42) + T(290, 150, "View", 42) + big(16, 170, ("New", "Open", "Save", "Print", "Close"), 330, 1) + big(346, 242, ("My story", "Science notes", "Shopping list"), 400, 0) + P("M304 264 L322 280 L304 296 Z", INK, "none", 0) + pointer(600, 290, 1.6))
    save("wimp-pointers", 800, 600, desk() + head("Pointers") + G(190, 340, 2.5, mouse()) + P("M344 340 H410", s=INK, sw=10) + P("M436 340 L404 320 V360 Z", INK, "none", 0) + pointer(510, 180, 4.2) + mid(190, 548, "Move the mouse", 38, INK, True) + mid(590, 548, "The pointer moves", 38, INK, True))

# ---------- 8. Labelled desktop ----------
def gui_labels():
    dot = lambda x, y, n: C(x, y, 30, "#b91c1c", "#ffffff", 5) + mid(x, y + 13, n, 36, "#ffffff", True)
    body = f'<g transform="translate(50 10)">{gui_scene()}{pointer(480, 420, 1.7)}</g>' + R(50, 10, 800, 600, "none", 0, "#1f2933", 10)
    body += dot(690, 262, 1) + dot(206, 70, 2) + dot(310, 474, 3) + dot(600, 474, 4)
    for n, (name, a, b) in enumerate((("Windows", "Do more than one", "job at the same time"), ("Icons", "Click to open a file,", "folder or program"), ("Menus", "Choose from a list", "of options"), ("Pointers", "Moved by the mouse", "to click on things"))):
        x, y = 10 + (n % 2)*445, 630 + (n//2)*160
        body += R(x, y, 435, 150, "#fef2f2", 12, "#b91c1c", 3) + dot(x + 46, y + 44, n + 1) + T(x + 92, y + 56, name, 38, INK, True) + T(x + 92, y + 97, a, 31) + T(x + 92, y + 134, b, 31)
    save("gui-labels", 900, 950, body)

# ---------- 9. Well-known operating systems ----------
def examples():
    laptop = lambda inside: R(-112, -84, 224, 140, "#1f2933", 8) + f'<svg x="-102" y="-74" width="204" height="120" viewBox="0 0 800 470" preserveAspectRatio="none">{inside}</svg>' + P("M-132 74 L-112 56 H112 L132 74 Z", "#9ca3af")
    small = wall(800, 470) + win(200, 60, 440, 280, "", "#1e3a5f", lines(40, 60, 5, 340, 36))
    top = B(0, 0, 800, 470, "#c4b5fd") + B(0, 0, 800, 44, "#f1f5f9") + win(120, 90, 420, 240, "", "#64748b", lines(40, 50, 4, 320, 36)) + R(200, 384, 400, 72, "#f1f5f9", 18) + "".join(R(222 + i*76, 396, 50, 50, c, 10) for i, c in enumerate(("#38bdf8", "#22c55e", "#f472b6", "#fbbf24", "#a78bfa")))
    both = B(0, 0, 800, 470, "#0f766e") + win(330, 40, 420, 230, "", "#1f2933", folder(110, 90, 1.7) + folder(270, 90, 1.7)) + B(50, 150, 440, 270, "#05070d") + code(76, 220, "$ ls", 56, "#4ade80") + code(76, 300, "music", 56) + code(76, 380, "$ _", 56, "#4ade80")
    dos = B(0, 0, 800, 470, "#05070d") + code(50, 120, "C:\\>dir", 84) + code(50, 250, "GAMES", 84, "#cbd5e1") + code(50, 380, "C:\\>_", 84)
    phone = R(-46, -88, 92, 168, "#1f2933", 12) + B(-38, -74, 76, 136, "#38bdf8", 3) + "".join(R(-30 + (i % 3)*22, -62 + (i//3)*28, 16, 16, c, 4, "none", 0) for i, c in enumerate(("#fbbf24", "#22c55e", "#f472b6", "#ffffff", "#a78bfa", "#ef4444", "#facc15", "#1d4ed8", "#ffffff"))) + C(0, 71, 5, "#9ca3af", "none", 0)
    cards = [(laptop(small), "Windows", "GUI", "#dbe7f7"), (laptop(top), "macOS", "GUI", "#dbe7f7"), (phone, "Android", "GUI", "#dbe7f7"), (laptop(dos), "MS-DOS", "CLI", "#e5e7eb"), (laptop(both), "Linux", "CLI and GUI", "#fde68a")]
    body = ""
    for i, (art, name, kind, fill) in enumerate(cards):
        x, y = (200 + i*400, 10) if i < 3 else (400 + (i - 3)*400, 330)
        body += B(x - 190, y, 380, 310, fill, 16) + G(x, y + 114, 1.1, art) + mid(x, y + 248, name, 40, INK, True) + mid(x, y + 290, kind, 34)
    save("os-examples-2", 1200, 650, body)

# ---------- 10. Touch screen gestures ----------
def hand():   # hand with one finger pointing up; the fingertip is at 0,0
    s = "#e0ac7e"
    return P("M-13 12 C-13 -4 13 -4 13 12 V62 C20 54 34 56 36 66 C44 60 56 64 57 74 C66 70 76 76 76 86 V116 C76 146 56 160 30 160 H8 C-10 160 -20 150 -30 134 L-54 96 C-60 84 -46 74 -36 84 L-13 104 Z", s, INK, 4) + P("M13 62 V90 M36 68 V92 M57 78 V96", s=INK, sw=4)
def gestures():
    b = "#1d4ed8"
    ln = lambda x1, y1, x2, y2: P(f"M{x1} {y1} L{x2} {y2}", s=b, sw=8)
    def ar(x, y, turn): return f'<g transform="translate({x} {y}) rotate({turn})">{P("M0 0 H40", s=b, sw=9)}{P("M62 0 L36 -17 V17 Z", b, "none", 0)}</g>'
    ring = lambda r: C(0, 6, r, "none", b, 7)
    one = [("Tap", ring(28)), ("Double tap", ring(26) + ring(42)), ("Long press", ring(28) + C(72, -4, 26, "#ffffff", b, 6) + P("M72 -20 V-4 L84 4", s=b, sw=6)), ("Swipe up", ring(26) + ar(-48, 40, -90)), ("Swipe down", ring(26) + ar(-48, -22, 90)),
           ("Swipe right", ring(26) + ar(38, 4, 0)), ("Swipe left", ring(26) + ar(-38, 4, 180))]
    dot = lambda x, y: C(x, y, 20, "#e0ac7e", INK, 3) + C(x, y, 30, "none", b, 6)
    two = [("Pinch: zoom out", dot(-62, 62) + dot(62, -26) + ar(-34, 42, -35).replace("H40", "H4").replace("M62 0 L36 -17 V17", "M28 0 L4 -17 V17") + ar(34, -6, 145).replace("H40", "H4").replace("M62 0 L36 -17 V17", "M28 0 L4 -17 V17")),
           ("Spread: zoom in", dot(-24, 36) + dot(24, 0) + ar(-52, 56, 145).replace("H40", "H16").replace("M62 0 L36 -17 V17", "M40 0 L16 -17 V17") + ar(52, -20, -35).replace("H40", "H16").replace("M62 0 L36 -17 V17", "M40 0 L16 -17 V17")),
           ("Rotate", dot(-44, 48) + dot(44, -8) + P("M-60 0 A62 62 0 0 1 4 -44", s=b, sw=8) + P("M28 -44 L2 -60 V-28 Z", b, "none", 0) + P("M60 40 A62 62 0 0 1 -4 84", s=b, sw=8) + P("M-28 84 L-2 68 V100 Z", b, "none", 0))]
    body = ""
    for i, (name, art) in enumerate(one + two):
        x, y = 133 + (i % 4)*265 + (265 if i > 7 else 0), 10 + (i//4)*330
        body += B(x - 127, y, 254, 318, "#eef4fb", 14) + f'<g transform="translate({x} {y + 74})">{(G(0, 8, 1.0, hand()) if i < 7 else "")}{art if i < 7 else G(0, 58, 1.15, art)}</g>' + mid(x, y + 298, name, 31, INK, True)
    save("gestures", 1061, 998, body)

# ---------- 11. Moving your body to control a computer ----------
def kinetic():   # after Mark's original photo: player seen from behind, big screen with the tracked skeleton and the game
    skin, hairc, shirt, blue = "#e8b48c", "#6b3f23", "#1d4ed8", "#38bdf8"
    def limb(d, col, w, line=INK): return P(d, s=line, sw=w + 8) + P(d, s=col, sw=w)
    pose = dict(la="M-42 6 L-100 -6 L-108 -88", ra="M42 6 L106 14 L166 -14")   # left arm up, right arm out: used by all three figures
    hands = ((-108, -88), (166, -14))
    def skeleton():
        bone = P(pose["la"].replace("M-42 6", "M0 0 L-42 6") + " M0 0 L42 6 L106 14 L166 -14 M0 -30 V92 M0 92 L-30 140 L-34 196 M0 92 L30 140 L34 196", s="#e9d5ff", sw=7)
        dots = "".join(C(x, y, 9, "#f472b6", "none", 0) for x, y in ((0,0),(-42,6),(42,6),(-100,-6),(106,14),(-108,-88),(166,-14),(0,92),(-30,140),(30,140),(-34,196),(34,196)))
        return bone + C(0, -52, 22, "none", "#e9d5ff", 7) + dots
    def avatar():
        legs = limb("M-18 88 L-32 140 L-34 192 M18 88 L32 140 L34 192", "#ffffff", 20)
        arms = limb(pose["la"], "#fbbf24", 16) + limb(pose["ra"], "#fbbf24", 16)
        racket = G(-108, -88, 1, P("M0 0 L-4 -26", s=INK, sw=9) + f'<ellipse cx="-8" cy="-54" rx="23" ry="30" fill="#fef9c3" stroke="#dc2626" stroke-width="7" transform="rotate(-9 -8 -54)"/>')
        body = R(-42, -14, 84, 106, "#f97316", 24, INK, 4) + C(0, -48, 30, "#fbbf24", INK, 4) + P("M-30 -50 C-32 -90 32 -90 30 -50 C14 -66 -14 -66 -30 -50 Z", hairc, INK, 3)
        return legs + arms + body + racket
    def player():   # from behind
        arms = limb(pose["la"], skin, 26) + limb(pose["ra"], skin, 26)
        sleeves = limb("M-40 8 L-86 -2", shirt, 40) + limb("M40 8 L90 12", shirt, 40)
        back = P("M-62 190 L-56 14 Q-52 -12 -16 -16 H16 Q52 -12 56 14 L62 190 Z", shirt, INK, 4) + P("M-30 8 V186 M0 -8 V188 M30 8 V186 M-54 50 H54 M-56 100 H56 M-58 150 H58", s="#60a5fa", sw=4)
        head = R(-15, -34, 30, 28, skin, 8, INK, 4) + C(-36, -58, 9, skin, INK, 4) + C(36, -58, 9, skin, INK, 4) + C(0, -62, 38, hairc, INK, 4) + P("M-16 -14 Q0 -30 16 -14", s=INK, sw=4)
        return arms + "".join(C(x, y, 19, skin, INK, 4) for x, y in hands) + back + sleeves + head
    dash = lambda d: P(d, s="#1d4ed8", sw=5).replace("/>", ' stroke-dasharray="14 12"/>')
    body = B(0, 0, 800, 600, "#e0e7ff") + B(0, 520, 800, 80, "#c4b5fd")
    body += R(28, 58, 744, 300, "#1f2933", 16, INK, 4) + B(44, 74, 270, 268, "#111827") + B(322, 74, 434, 268, "#bae6fd")
    body += B(322, 236, 434, 106, "#16a34a") + P("M372 342 L420 250 H658 L706 342 M396 296 H682", s="#ffffff", sw=5) + P("M322 236 H756", s=INK, sw=6) + C(668, 122, 17, "#facc15", INK, 4) + P("M694 112 H730 M696 128 H722", s="#64748b", sw=5)
    body += G(150, 176, .72, skeleton()) + G(522, 198, .66, avatar()) + mid(179, 110, "Skeleton", 30, "#ffffff", True)
    body += dash("M430 400 L322 388 M430 410 L322 560") + R(424, 374, 230, 46, "#111827", 12, INK, 4) + "".join(C(x, 397, 11, c, "#94a3b8", 4) for x, c in ((462, blue), (539, "#ef4444"), (616, blue)))
    body += G(190, 470, 1.0, player())
    body += mid(400, 40, "The game copies the player", 34, INK, True) + mid(582, 466, "Camera and sensors", 36, INK, True) + mid(582, 510, "read the movements", 34, INK) + mid(582, 572, "No controller needed", 36, INK, True)
    save("kinetic-2", 800, 600, body)

if __name__ == "__main__":
    for draw in (types, dialogue, tasks, interface, cli, cli_steps, gui_screen, wimp, gui_labels, examples, gestures, kinetic): draw()
