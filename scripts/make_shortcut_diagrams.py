"""Keyboard-shortcut diagrams. Run: python3 -I scripts/make_shortcut_diagrams.py"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTS = {}
KEY = "#fef3c7"


def save(name, title, desc, w, h, body):
    (OUT / name).write_text(doc(name[:-4], title, desc, w, h, body), encoding="utf-8")
    ALTS[name] = desc


def key(x, y, w, label, fill=KEY, h=44, size=16):
    return [R(x, y, w, h, fill, INK, 3, 8), T(x + w / 2, y + h / 2 + size * 0.35, label, size, bold=True)]


def cmd_glyph(cx, cy, s=1.0, color=INK):
    """Mac Command symbol: four rings joined by a square. Drawn from shapes, so it never depends on a font."""
    a = 8 * s
    r = 4.2 * s
    w = f'stroke="{color}" stroke-width="{2.4*s:.1f}" stroke-linecap="round" fill="none"'
    g = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            g.append(f'<circle cx="{cx+sx*a:.1f}" cy="{cy+sy*a:.1f}" r="{r:.1f}" {w}/>')
    for sy in (-1, 1):
        g.append(f'<line x1="{cx-a+r:.1f}" y1="{cy+sy*a:.1f}" x2="{cx+a-r:.1f}" y2="{cy+sy*a:.1f}" {w}/>')
    for sx in (-1, 1):
        g.append(f'<line x1="{cx+sx*a:.1f}" y1="{cy-a+r:.1f}" x2="{cx+sx*a:.1f}" y2="{cy+a-r:.1f}" {w}/>')
    return g


def cmd_key(x, y, w=64, h=44, fill=KEY, word=False, s=0.9):
    p = [R(x, y, w, h, fill, INK, 3, 8)] + cmd_glyph(x + w / 2, y + h / 2 - (5 if word else 0), s)
    if word:
        p.append(T(x + w / 2, y + h - 8, "command", 10, bold=True))
    return p


def combo(x, y, letter, mac=False):
    """Returns (elements, right edge)."""
    p = (cmd_key(x, y, 56, 44) if mac else key(x, y, 56, "Ctrl"))
    p += [T(x + 70, y + 29, "+", 18, bold=True)] + key(x + 84, y, 44, letter)
    return p


def num(x, y, n):
    return [C(x, y, 14, fill=TEAL, stroke=TEAL), T(x, y + 5, str(n), 15, bold=True, fill="#ffffff")]


def page(x, y, w, h, words, hi=None, gap=None, cursor=None, hi_fill="#93c5fd"):
    p = [R(x, y, w, h, "#ffffff", "#64748b", 2, 6), L(x + 12, y + 16, x + w - 12, y + 16, "#e2e8f0", 4),
         L(x + 12, y + h - 16, x + w - 40, y + h - 16, "#e2e8f0", 4)]
    ty = y + h / 2 + 6
    for i, (t, dx) in enumerate(words):
        if hi is not None and i in (hi if isinstance(hi, (list, tuple)) else [hi]):
            p.append(R(x + 10 + dx - 3, ty - 18, len(t) * 9 + 8, 26, hi_fill, hi_fill, 0, 3))
        if gap == i:
            p.append(L(x + 10 + dx, ty + 4, x + 10 + dx + 26, ty + 4, "#94a3b8", 3, "4 3"))
            continue
        p.append(T(x + 10 + dx, ty, t, 17, "start"))
    if cursor is not None:
        p.append(L(x + 10 + cursor, ty - 18, x + 10 + cursor, ty + 6, INK, 2))
    return p


def clipboard(x, y, text=None):
    p = [R(x, y + 8, 88, 72, "#e2e8f0", "#64748b", 3, 8), R(x + 28, y, 32, 16, "#94a3b8", "#64748b", 2, 4)]
    if text:
        p += [R(x + 10, y + 32, 68, 34, "#ffffff", "#94a3b8", 1, 4), T(x + 44, y + 55, text, 17, bold=True)]
    return p


SENT = [("The", 0), ("cat", 34), ("sat", 68), ("on", 102), ("the", 128), ("mat", 160)]
GAPSENT = SENT


def keys_row(y, letter, label):
    """Row 2 of a demo: a Windows combo and a Mac combo."""
    p = [T(54, y + 28, "Windows", 13, "start", True), *combo(150, y, letter),
         T(54, y + 84, "Mac", 13, "start", True), *combo(150, y + 56, letter, mac=True)]
    return p


def demo(kind):
    title, letter = {"copy": ("Copy", "C"), "cut": ("Cut", "X"), "paste": ("Paste", "V")}[kind]
    p = [T(260, 26, f"{title}: Ctrl + {letter}  (Mac: Command + {letter})", 16, bold=True)]
    # row 1
    if kind in ("copy", "cut"):
        p += num(30, 70, 1) + [T(54, 75, "Select the text", 15, "start", True)] + page(250, 44, 250, 70, SENT, hi=1)
    else:
        p += num(30, 70, 1) + [T(54, 66, "Click where", 15, "start", True), T(54, 86, "it should go", 15, "start", True)]
        p += page(250, 44, 250, 70, [("Dog", 0), ("and", 40)], cursor=74)
    # row 2
    p += num(30, 144, 2) + [T(54, 150, "Press the keys together", 15, "start", True)]
    p += keys_row(170, letter, "")
    # shift the two combos so they sit right of the label: already x=110.. fine
    # row 3
    y3 = 300
    if kind == "copy":
        p += num(30, y3 + 40, 3) + [T(54, y3 + 30, "A copy is saved on the", 14, "start", True), T(54, y3 + 50, "clipboard. The text stays.", 14, "start", True)]
        p += clipboard(250, y3 - 4, "cat") + page(350, y3 - 4, 150, 70, [("cat", 0), ("sat", 40)][:0] or [("The", 0), ("cat", 34), ("sat", 68)])
    elif kind == "cut":
        p += num(30, y3 + 40, 3) + [T(54, y3 + 30, "It leaves the page and is", 14, "start", True), T(54, y3 + 50, "saved on the clipboard.", 14, "start", True)]
        p += clipboard(250, y3 - 4, "cat") + page(350, y3 - 4, 150, 70, [("The", 0), ("cat", 34), ("sat", 68)], gap=1)
    else:
        p += num(30, y3 + 40, 3) + [T(54, y3 + 30, "The copied text", 14, "start", True), T(54, y3 + 50, "appears at the cursor.", 14, "start", True)]
        p += page(250, y3 - 4, 250, 70, [("Dog", 0), ("and", 40), ("cat", 80)])
    return p


def find():
    p = [T(260, 26, "Find a word: Ctrl + F  (Mac: Command + F)", 16, bold=True)]
    p += num(30, 70, 1) + [T(54, 60, "Press the keys", 15, "start", True), T(54, 80, "together", 15, "start", True)]
    p += combo(250, 48, "F") + [T(250 + 140, 76, "Windows", 12, "start", True)]
    p += combo(250, 104, "F", mac=True)[0:0]
    p += [T(30, 128, "", 1)]
    p += [T(254 + 140, 132, "Mac", 12, "start", True)] + combo(250, 104, "F", mac=True)
    # row 2: search bar
    p += num(30, 210, 2) + [T(54, 200, "Type the word", 15, "start", True), T(54, 220, "in the search box", 15, "start", True)]
    p += [R(250, 184, 250, 44, "#ffffff", "#64748b", 3, 22), C(276, 206, 8, stroke="#64748b", sw=3), L(282, 212, 290, 220, "#64748b", 3),
          T(304, 212, "mat", 16, "start", True), L(338, 195, 338, 217, INK, 2), T(484, 212, "1 of 2", 12, "end")]
    # row 3: page
    p += num(30, 310, 3) + [T(54, 300, "Matches are", 15, "start", True), T(54, 320, "highlighted", 15, "start", True)]
    p += page(250, 276, 250, 70, [("The", 0), ("cat", 34), ("sat", 68), ("on", 102), ("the", 128), ("mat", 160)], hi=5, hi_fill="#fde047")
    return p


def select_save():
    p = [T(260, 26, "Select everything and save", 16, bold=True)]
    for i, (letter, lab) in enumerate([("A", "Select everything"), ("S", "Save the file")]):
        y = 50 + i * 190
        p += [T(260, y + 16, lab, 16, bold=True)]
        p += [T(30, y + 58, "Windows", 13, "start", True), *combo(120, y + 30, letter),
              T(30, y + 118, "Mac", 13, "start", True), *combo(120, y + 90, letter, mac=True)]
    return p


def mac_command():
    p = [T(260, 26, "The Mac Command key", 17, bold=True)]
    # bottom row of a Mac keyboard
    p += [R(10, 50, 500, 96, "#e2e8f0", "#64748b", 3, 12)]
    row_y = 70
    keys = [("control", 56, False), ("option", 56, False), ("command", 66, True), ("", 150, False), ("command", 66, True), ("option", 56, False)]
    x = 20
    for lab, w, hl in keys:
        if lab == "command":
            p += cmd_key(x, row_y, w, 56, fill="#fde047" if hl else KEY, word=True, s=1.0)
        else:
            p += [R(x, row_y, w, 56, "#ffffff", INK, 2, 8), T(x + w / 2, row_y + 33, lab or "space", 11, bold=bool(lab))]
        x += w + 6
    p += [T(260, 182, "Bottom row of a Mac keyboard", 13)]
    p += [arrow(112, 220, 110, 134, GREEN, 3), arrow(395, 220, 394, 134, GREEN, 3)]
    p += [T(260, 240, "Command key: one on each side of the space bar", 14, bold=True, fill=GREEN)]
    p += [R(30, 262, 460, 108, "#f0fdfa", TEAL, 2, 10)]
    p += [T(260, 286, "Wherever this guide says Ctrl, press Command", 14, bold=True)]
    p += [*key(60, 308, 56, "Ctrl"), T(126, 337, "+", 16, bold=True), *key(138, 308, 40, "C"),
          T(214, 338, "=", 22, bold=True),
          *cmd_key(250, 308, 56, 44), T(316, 337, "+", 16, bold=True), *key(328, 308, 40, "C"), T(392, 337, "Copy", 14, "start", True)]
    return p


def main_img():
    p = [T(260, 26, "The four shortcuts you will use most", 17, bold=True)]
    p += [T(235, 62, "Windows", 14, "middle", True), T(405, 62, "Mac", 14, "middle", True)]
    rows = [("Copy", "C"), ("Cut", "X"), ("Paste", "V"), ("Undo", "Z")]
    for i, (lab, letter) in enumerate(rows):
        y = 78 + i * 68
        p += [T(24, y + 29, lab, 16, "start", True)]
        p += [*key(120, y, 52, "Ctrl", h=44, size=14), T(182, y + 29, "+", 16, bold=True), *key(194, y, 40, letter, h=44),
              *cmd_key(332, y, 52, 44, s=0.8), T(394, y + 29, "+", 16, bold=True), *key(406, y, 40, letter, h=44)]
    p += [T(260, 360, "On a Mac, Command takes the place of Ctrl", 13)]
    return p


def main():
    specs = [
        ("essential-keyboard-shortcuts.svg", "The four shortcuts you will use most",
         "A table of four shortcuts. Copy is Ctrl and C on Windows or Command and C on a Mac. Cut is Ctrl and X or Command and X. Paste is Ctrl and V or Command and V. Undo is Ctrl and Z or Command and Z.", 520, 380, main_img()),
        ("essential-keyboard-shortcuts-mac-command.svg", "The Mac Command key",
         "The bottom row of a Mac keyboard with the two Command keys highlighted, one on each side of the space bar. Each is marked with the looped square Command symbol and the word command. Below, Ctrl equals Command, so wherever the guide says Ctrl a Mac user presses Command.", 520, 380, mac_command()),
        ("essential-keyboard-shortcuts-copy.svg", "Copy demo",
         "Three steps. 1: the word cat is highlighted in the sentence The cat sat on the mat. 2: press Ctrl and C on Windows, or Command and C on a Mac. 3: a copy of cat is saved on the clipboard and the sentence is unchanged.", 520, 380, demo("copy")),
        ("essential-keyboard-shortcuts-cut.svg", "Cut demo",
         "Three steps. 1: the word cat is highlighted in the sentence The cat sat on the mat. 2: press Ctrl and X on Windows, or Command and X on a Mac. 3: the word cat disappears from the sentence, leaving a gap, and is saved on the clipboard.", 520, 380, demo("cut")),
        ("essential-keyboard-shortcuts-paste.svg", "Paste demo",
         "Three steps. 1: click where the text should go, after the words Dog and. 2: press Ctrl and V on Windows, or Command and V on a Mac. 3: the copied word cat appears at the cursor, giving Dog and cat.", 520, 380, demo("paste")),
        ("essential-keyboard-shortcuts-find.svg", "Find a word demo",
         "Three steps. 1: press Ctrl and F on Windows, or Command and F on a Mac. 2: type the word mat in the search box that opens, which shows 1 of 2 matches. 3: the matching word mat is highlighted in yellow in the sentence The cat sat on the mat.", 520, 380, find()),
        ("essential-keyboard-shortcuts-select-save.svg", "Select everything and save",
         "Two shortcuts. Select everything is Ctrl and A on Windows or Command and A on a Mac. Save the file is Ctrl and S on Windows or Command and S on a Mac.", 520, 420, select_save()),
    ]
    for s in specs:
        save(*s)
    (Path(__file__).resolve().parent / "shortcut_alts.json").write_text(json.dumps(ALTS, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
