"""Draws the SVG diagrams for Code Like It's 1982 into images/basic-course/. Run: python3 scripts/make_basic_diagrams.py
Same look and helpers as the other courses: white background, Arial, 640 x 480, text 18px or larger. The alt text and <title> come from ALT in
the section script. Add a function for each new section. New file names only (browser cache)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, C_TEXT, svg, text, box, arrow, code_panel   # noqa: E402
from make_basic_section1 import ALT   # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "basic-course"
OUT.mkdir(parents=True, exist_ok=True)
NUM, WORD, STR, NOTE = "#93c5fd", "#f0abfc", "#86efac", "#94a3b8"   # the colours of the code editor in dark mode
GREY = ("#f1f5f9", "#475569")


def write(name, parts):
    (OUT / f"{name}.svg").write_text(svg(ALT[name], parts), encoding="utf-8")
    print("wrote", name)


def head(s):
    return text(320, 40, s, size=26, bold=True)


def basic(row):
    """One line of BASIC as coloured pieces for code_panel."""
    m = re.match(r"(\d*)(\s*)(REM.*|[A-Z]*)(.*)$", row)
    n, gap, word, rest = m.groups()
    return [(n + gap, NUM), (word, NOTE if word.startswith("REM") else WORD), (rest, STR if '"' in rest else C_TEXT)]


def prog(x, y, w, rows, size=21, pad=14, h=None):
    return code_panel(x, y, w, h or round(pad * 2 + size * 1.45 * len(rows)), [basic(r) for r in rows], size=size, pad=pad)


def screen(x, y, w, h, rows, size=22, label=None):
    """A TV screen: a dark case, white paper and black text."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#1e293b"/>', f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="{h - 20}" rx="4" fill="#ffffff"/>']
    out += [text(x + 22, y + 20 + size + k * size * 1.4, r, size=size, anchor="start", mono=True) for k, r in enumerate(rows)]
    return out + ([text(x + w / 2, y + h + 28, label, size=20, fill=LINE)] if label else [])


def keyboard(x, y, w, h):
    """A plain 1980s computer: four rows of keys in a dark case. Our own drawing, not a copy of a real one."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#334155" stroke="#0f172a" stroke-width="3"/>']
    kw, kh = (w - 24) / 10, (h - 24) / 4
    for r in range(4):
        out += [f'<rect x="{x + 12 + c * kw + 2:.1f}" y="{y + 12 + r * kh + 2:.1f}" width="{kw - 4:.1f}" height="{kh - 5:.1f}" rx="3" fill="#cbd5e1"/>' for c in range(10)]
    return out


def section_1():
    # 1. Timeline
    parts = [head("From 1964 to 1982"), arrow("M40 236H606", width=6)]
    for x, year, rows, col, up in ((100, "1964", ("First BASIC", "program runs in", "the USA"), BLUE, True), (260, "1980", ("ZX80", "home computer"), PURPLE, False),
                                   (400, "1981", ("ZX81", "home computer"), AMBER, True), (530, "1982", ("ZX Spectrum,", "with colour", "and sound"), GREEN, False)):
        top = 84 if up else 286
        parts += [f'<path d="M{x} {top + 112 if up else 236}V{236 if up else top}" stroke="{col[1]}" stroke-width="4"/>', f'<circle cx="{x}" cy="236" r="11" fill="{col[1]}" stroke="#ffffff" stroke-width="3"/>',
                  box(x - 82, top, 164, 112, col, rx=10), text(x, top + 30, year, size=25, bold=True, fill=col[1])]
        parts += [text(x, top + 54 + k * 22 + (6 if len(rows) == 2 else 0), r, size=18) for k, r in enumerate(rows)]
    parts.append(text(320, 452, "BASIC was 18 years old when the Spectrum arrived.", size=22, bold=True, fill=BLUE[1]))
    write("basic-timeline", parts)

    # 2. A home computer set
    write("home-computer-1982", [
        head("A home computer in the 1980s"),
        *screen(214, 70, 212, 160, ['10 PRINT "Hi"', "RUN", "Hi"], size=19), f'<path d="M276 230l-14 20M364 230l14 20" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>',
        text(198, 138, "A TV is", size=21, bold=True, anchor="end", fill=BLUE[1]), text(198, 164, "the screen", size=21, bold=True, anchor="end", fill=BLUE[1]),
        *keyboard(60, 292, 300, 116), text(210, 440, "The computer is inside", size=21, bold=True, fill=PURPLE[1]), text(210, 466, "the keyboard", size=21, bold=True, fill=PURPLE[1]),
        box(440, 312, 150, 90, GREY, rx=8), f'<rect x="458" y="328" width="114" height="44" rx="6" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>',
        f'<circle cx="490" cy="350" r="12" fill="none" stroke="{LINE}" stroke-width="4"/><circle cx="540" cy="350" r="12" fill="none" stroke="{LINE}" stroke-width="4"/>',
        "".join(f'<rect x="{462 + k * 22}" y="382" width="16" height="10" rx="2" fill="{LINE}"/>' for k in range(5)),
        text(515, 440, "A tape recorder", size=21, bold=True, fill=GREEN[1]), text(515, 466, "saves programs", size=21, bold=True, fill=GREEN[1]),
        f'<path d="M320 292V232" stroke="{INK}" stroke-width="4" fill="none"/><path d="M360 340C392 340 408 356 438 356" stroke="{INK}" stroke-width="4" fill="none"/>'])

    # 3. Type-in games
    ship = "M0 -18L7 0L18 12H-18L-7 0Z"
    write("type-in-game", [
        head("How a game got into your computer"),
        box(20, 100, 180, 230, ("#ffffff", LINE), rx=4), text(110, 134, "GAMES", size=24, bold=True, fill=RED[1]), f'<path d="M34 146H186" stroke="{LINE}" stroke-width="2"/>',
        *[text(36, 176 + k * 28, r, size=18, anchor="start", mono=True) for k, r in enumerate(("10 CLS", "20 LET s=0", "30 PRINT s", "40 BEEP 1,5", "50 ..."))],
        arrow("M208 214H240", width=5),
        *keyboard(250, 160, 160, 100),
        arrow("M418 214H444", width=5),
        '<rect x="452" y="116" width="170" height="190" rx="12" fill="#1e293b"/><rect x="462" y="126" width="150" height="170" rx="4" fill="#000000"/>',
        f'<g transform="translate(537 262)"><path d="{ship}" fill="#ffffff"/></g><circle cx="500" cy="164" r="13" fill="#ef4444"/><circle cx="572" cy="194" r="13" fill="#ef4444"/><path d="M537 232v-22" stroke="#22d3ee" stroke-width="5"/>',
        *[text(x, 372, s, size=22, bold=True, fill=c[1]) for x, s, c in ((110, "1. Read it", RED), (330, "2. Type it in", PURPLE), (537, "3. Play it", GREEN))],
        text(320, 440, "One typing mistake could stop the game working.", size=22, bold=True)])

    # 4. The parts of a PRINT line
    def mono(x, y, s, fill, size=40):
        return f'<text x="{x}" y="{y}" font-size="{size}" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{fill}" textLength="{len(s) * size * .6:.0f}">{s.replace(chr(34), "&quot;")}</text>'
    write("print-parts", [
        head("The parts of a line"), '<rect x="70" y="80" width="500" height="92" rx="10" fill="#0b1220"/>',
        mono(94, 140, "10", NUM), mono(166, 140, "PRINT", WORD), mono(310, 140, '"Hello"', STR),
        *[p for x, s1, s2, c in ((112, "Line", "number", BLUE), (228, "Command", "", PURPLE), (400, "Text, inside", "quote marks", GREEN)) for p in
          (f'<path d="M{x} 176V206" stroke="{c[1]}" stroke-width="4"/>', text(x, 234, s1, size=22, bold=True, fill=c[1]), text(x, 262, s2, size=22, bold=True, fill=c[1]))],
        *screen(210, 298, 220, 100, ["Hello"], size=28), text(320, 446, "The quote marks do not show on the screen.", size=22, bold=True)])

    # 5. Run
    write("run-the-program", [
        head("Run follows each line in turn"), text(150, 96, "Your program", size=22, bold=True, fill=PURPLE[1]), *prog(20, 112, 270, ['10 PRINT "Ready"', '20 PRINT "Go!"'], size=24, pad=22),
        box(92, 262, 116, 54, ("#1b5e20", "#14532d"), rx=27), '<path d="M118 277l18 12l-18 12z" fill="#ffffff"/>', text(166, 297, "Run", size=24, bold=True, fill="#ffffff"),
        arrow("M218 289H352", width=5), text(495, 96, "The screen", size=22, bold=True, fill=GREEN[1]), *screen(364, 112, 256, 230, ["Ready", "Go!"], size=30),
        text(320, 420, "Each PRINT starts on a new row.", size=24, bold=True)])

    # 6. Quote marks or a sum
    parts = [head("Quote marks make the difference")]
    for x, code_row, out, title, col, note in ((20, 'PRINT "2+2"', "2+2", "With quote marks", BLUE, "shows what you typed"), (335, "PRINT 2+2", "4", "Without quote marks", GREEN, "works out the answer")):
        parts += [text(x + 142, 92, title, size=23, bold=True, fill=col[1]), *prog(x, 110, 285, [code_row], size=27, pad=20), arrow(f"M{x + 142} 196V238", width=5),
                  *screen(x + 42, 250, 200, 120, [out], size=44), text(x + 142, 412, "BASIC " + note, size=21)]
    parts.append(f'<path d="M320 76V424" stroke="#cbd5e1" stroke-width="3"/>')
    write("quotes-or-sum", parts)

    # 7. Line order
    write("line-order", [
        head("BASIC puts the lines in order"), text(150, 92, "You type", size=22, bold=True, fill=RED[1]), *prog(15, 108, 270, ['30 PRINT "One"', '10 PRINT "Three"', '20 PRINT "Two"'], size=23, pad=16),
        arrow("M294 172H342", width=5), text(490, 92, "BASIC follows", size=22, bold=True, fill=GREEN[1]), *prog(355, 108, 270, ['10 PRINT "Three"', '20 PRINT "Two"', '30 PRINT "One"'], size=23, pad=16),
        arrow("M490 250V282", width=5), *screen(390, 292, 200, 146, ["Three", "Two", "One"], size=26),
        text(186, 340, "The smallest number", size=23, bold=True), text(186, 370, "runs first.", size=23, bold=True)])

    # 8. Count in tens
    write("count-in-tens", [
        head("Leave room for new lines"), *prog(40, 84, 330, ['10 PRINT "Get ready"'], size=23, pad=16), *prog(40, 264, 330, ['20 PRINT "Go!"'], size=23, pad=16),
        f'<rect x="40" y="166" width="330" height="70" rx="8" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="3" stroke-dasharray="9 7"/>', text(205, 209, "a gap: 11 to 19", size=23, bold=True, fill=AMBER[1]),
        arrow("M452 201H386", width=5, color=GREEN[1]), text(540, 180, "New line", size=22, bold=True, fill=GREEN[1]), *prog(462, 190, 160, ['15 PRINT ...'], size=19, pad=12),
        text(320, 380, "The program runs 10, then 15, then 20.", size=24, bold=True), text(320, 420, "With 1, 2, 3 there is no gap to use.", size=22, fill=LINE)])

    # 9. Change or delete
    parts = [head("Use the number to edit a line"), text(320, 80, "Your program", size=21, bold=True, fill=LINE), *prog(190, 92, 260, ['10 PRINT "Hi"', '20 PRINT "Oops"'], size=23, pad=14)]
    for x, title, typed_row, after, col, end in ((20, "Change line 20", '20 PRINT "Bye"', ['10 PRINT "Hi"', '20 PRINT "Bye"'], BLUE, "Line 20 is new"), (340, "Delete line 20", "20", ['10 PRINT "Hi"'], RED, "Line 20 is gone")):
        parts += [text(x + 140, 222, title, size=23, bold=True, fill=col[1]), text(x + 8, 262, "Type:", size=20, anchor="start"), box(x + 66, 236, 212, 40, ("#ffffff", col[1]), rx=6),
                  text(x + 78, 263, typed_row, size=21, mono=True, anchor="start"), arrow(f"M{x + 140} 286V318", width=5), *prog(x, 330, 280, after, size=23, pad=14, h=96), text(x + 140, 458, end, size=21, bold=True, fill=col[1])]
    write("change-or-delete", parts)

    # 10. REM
    write("rem-note", [
        head("BASIC skips a REM line"), *prog(20, 96, 360, ["10 REM My first game", '20 PRINT "Ready?"'], size=26, pad=24), arrow("M470 128H392", width=5, color=AMBER[1]), text(548, 122, "A note", size=22, bold=True, fill=AMBER[1]),
        text(548, 150, "for people", size=22, bold=True, fill=AMBER[1]), arrow("M200 236V282", width=5), *screen(80, 292, 240, 130, ["Ready?"], size=32),
        text(476, 344, "Only line 20 shows", size=23, bold=True), text(476, 374, "on the screen.", size=23, bold=True)])

    # 11. CLS
    parts = [head("CLS clears the screen")]
    for k, (x, rows, label) in enumerate(((15, ["Old text", "Old text", "Old text"], "1. Old text"), (225, [], "2. CLS"), (435, ["New text"], "3. PRINT"))):
        parts += [*screen(x, 110, 190, 160, rows, size=24), text(x + 95, 312, label, size=23, bold=True, fill=(RED, PURPLE, GREEN)[k][1])]
    parts += [box(70, 350, 500, 90, GREEN, rx=12), text(320, 388, "Your program is still in the computer.", size=23, bold=True), text(320, 420, "Only the screen is empty.", size=22)]
    write("cls-screen", parts)

    # 12. The plan for the project
    parts = [head("Plan: My title card"), text(170, 82, "Your lines", size=22, bold=True, fill=PURPLE[1])]
    for k, (n, s, col) in enumerate(((10, "a note: REM", AMBER), (20, "clear: CLS", RED), (30, "a row of stars", BLUE), (40, "the name of the game", GREEN), (50, "by, and your name", GREEN), (60, "the year: 1980+2", GREEN), (70, "a row of stars", BLUE))):
        y = 96 + k * 50
        parts += [box(20, y, 300, 42, col, rx=8, sw=2), text(34, y + 28, str(n), size=21, bold=True, mono=True, anchor="start", fill=col[1]), text(74, y + 28, s, size=20, anchor="start")]
    parts += [arrow("M332 268H366", width=5), text(500, 82, "Your screen", size=22, bold=True, fill=GREEN[1]), *screen(376, 130, 250, 230, ["************", " MOON RACE", " by Mia", "1982", "************"], size=26)]
    write("title-card-plan", parts)


if __name__ == "__main__":
    section_1()
