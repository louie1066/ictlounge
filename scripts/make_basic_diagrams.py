"""Draws the SVG diagrams for Code Like It's 1982 into images/basic-course/. Run: python3 scripts/make_basic_diagrams.py
Same look and helpers as the other courses: white background, Arial, 640 x 480, text 18px or larger. The alt text and <title> come from ALT in
the section script. Add a function for each new section. New file names only (browser cache)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import INK, LINE, BLUE, PURPLE, GREEN, AMBER, RED, C_TEXT, svg, text, box, arrow, code_panel   # noqa: E402
from make_basic_section1 import ALT   # noqa: E402
import make_basic_section2   # noqa: E402,F401  (adds its alt text to ALT)
import make_basic_section3   # noqa: E402,F401
import make_basic_section4 as s4   # noqa: E402
import make_basic_section5   # noqa: E402,F401
import make_basic_section6   # noqa: E402,F401
import make_basic_section7   # noqa: E402,F401
import make_basic_section8   # noqa: E402,F401
import make_basic_section9 as s9   # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "basic-course"
OUT.mkdir(parents=True, exist_ok=True)
NUM, WORD, STR, NOTE = "#93c5fd", "#f0abfc", "#86efac", "#94a3b8"   # the colours of the code editor in dark mode
GREY = ("#f1f5f9", "#475569")
WHITE_BOX = ("#ffffff", "#475569")


def write(name, parts):
    (OUT / f"{name}.svg").write_text(svg(ALT[name], parts), encoding="utf-8")
    print("wrote", name)


def head(s):
    return text(320, 40, s, size=26, bold=True)


def basic(row):
    """One line of BASIC as coloured pieces for code_panel."""
    m = re.match(r"(\d*)(\s*)(REM.*|[A-Z]*)(.*)$", row)
    n, gap, word, rest = m.groups()
    if ";" in rest or "THEN" in rest or "$" in rest:   # mixed lines: each piece has its own colour
        return [(n + gap, NUM), (word, WORD)] + [(p, STR if p[0] == '"' else WORD if p in ("THEN", "PRINT") else C_TEXT) for p in re.findall(r'"[^"]*"|THEN|PRINT|[^"TP]+|.', rest)]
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


def var_box(x, y, w, h, name, value, col, size=52, old=None):
    """A variable: a box with a label on top and the value inside. old: a value that is crossed out."""
    out = [box(x, y, w, h, col, rx=10, sw=4), box(x + w / 2 - max(60, len(name) * 9 + 16), y - 22, 2 * max(60, len(name) * 9 + 16), 42, ("#ffffff", col[1]), rx=8),
           text(x + w / 2, y + 8, name, size=26, bold=True, mono=True, fill=col[1])]
    if old:
        out += [text(x + w * .3, y + h / 2 + 32, old, size=size - 14, mono=True, fill="#64748b"), f'<path d="M{x + w * .3 - 26} {y + h / 2 + 30}L{x + w * .3 + 26} {y + h / 2 + 4}" stroke="{RED[1]}" stroke-width="5"/>']
    return out + [text(x + w * (.68 if old else .5), y + h / 2 + 34, value, size=size, bold=True, mono=True)]


def section_2():
    # 1. A variable is a box with a label
    write("variable-box", [
        head("A variable is like a box with a label"), *prog(20, 190, 250, ["10 LET score=0"], size=23, pad=22), arrow("M280 226H340", width=6),
        *var_box(350, 140, 210, 170, "score", "0", BLUE, size=80),
        text(598, 144, "name", size=22, bold=True, fill=BLUE[1]), text(598, 236, "value", size=22, bold=True, fill=GREEN[1]),
        text(320, 384, "LET puts the value in the box.", size=25, bold=True), text(320, 424, "PRINT score shows what is inside.", size=23)])

    # 2. Change a value
    parts = [head("How LET changes a value"), *prog(150, 62, 340, ["20 LET score=score+10"], size=24, pad=14)]
    for x, t1, t2, col in ((10, "1. Look in the box", "score holds 5", BLUE), (225, "2. Work it out", "5+10 is 15", PURPLE), (440, "3. Put it back", "15 replaces 5", GREEN)):
        parts += [text(x + 95, 164, t1, size=21, bold=True, fill=col[1]), text(x + 95, 394, t2, size=22, bold=True)]
    parts += [*var_box(20, 216, 170, 130, "score", "5", BLUE), arrow("M196 284H228", width=5), box(238, 226, 164, 110, PURPLE, rx=55), text(320, 294, "5+10", size=40, bold=True, mono=True), arrow("M408 284H440", width=5),
              *var_box(450, 216, 170, 130, "score", "15", GREEN, old="5"), text(320, 446, "A variable holds only one value at a time.", size=24, bold=True)]
    write("let-changes-value", parts)

    # 3. Name or value
    parts = [head("The name or the value?"), text(320, 78, "The variable lives holds 3.", size=22)]
    for x, row, out, title, col, note in ((20, 'PRINT "lives"', "lives", "With quote marks", BLUE, "shows the word"), (335, "PRINT lives", "3", "Without quote marks", GREEN, "shows the value")):
        parts += [text(x + 142, 122, title, size=23, bold=True, fill=col[1]), *prog(x, 138, 285, [row], size=27, pad=20), arrow(f"M{x + 142} 222V262", width=5), *screen(x + 32, 274, 220, 116, [out], size=42), text(x + 142, 432, "BASIC " + note, size=22)]
    write("name-or-value", parts + ['<path d="M320 100V444" stroke="#cbd5e1" stroke-width="3"/>'])

    # 4. Semicolon
    def big(x, s, fill):
        return f'<text x="{x}" y="140" font-size="36" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{fill}" xml:space="preserve" textLength="{len(s) * 21.6:.0f}">{s.replace(chr(34), "&quot;")}</text>'
    write("semicolon-joins", [
        head("Use ; to show two things side by side"), '<rect x="60" y="86" width="520" height="84" rx="10" fill="#0b1220"/>',
        big(110, "PRINT", WORD), big(240, '"Lives: "', STR), big(434, ";", C_TEXT), big(456, "lives", C_TEXT),
        *[p for x, a, b, c in ((337, "the text", "in quote marks", GREEN), (510, "the variable", "no quote marks", BLUE)) for p in (f'<path d="M{x} 176V206" stroke="{c[1]}" stroke-width="4"/>', text(x, 232, a, size=22, bold=True, fill=c[1]), text(x, 260, b, size=20))],
        arrow("M160 184V290", width=5), *screen(60, 302, 260, 112, ["Lives: 3"], size=36), text(480, 350, "Both show", size=24, bold=True), text(480, 382, "on the same row.", size=24, bold=True)])

    # 5. Number and text
    write("number-and-text-boxes", [
        head("Two kinds of variable"), *var_box(60, 130, 210, 150, "n", "7", BLUE, size=64), *var_box(370, 130, 210, 150, "n$", '"Mia"', GREEN, size=50),
        text(165, 322, "a number", size=25, bold=True, fill=BLUE[1]), text(475, 322, "text", size=25, bold=True, fill=GREEN[1]),
        *prog(60, 342, 210, ["LET n=7"], size=24, pad=14), *prog(370, 342, 210, ['LET n$="Mia"'], size=24, pad=14), text(320, 446, "The $ sign means text.", size=25, bold=True)])

    # 6. Add or join
    parts = [head("Plus adds numbers, but joins text")]
    for x, a, out, title, col, note in ((20, "PRINT 5+5", "10", "Numbers", BLUE, "5 and 5 make 10"), (335, 'PRINT "5"+"5"', "55", "Text", GREEN, "5 next to 5 is 55")):
        parts += [text(x + 142, 96, title, size=25, bold=True, fill=col[1]), *prog(x, 112, 285, [a], size=27, pad=20), arrow(f"M{x + 142} 196V238", width=5), *screen(x + 42, 250, 200, 120, [out], size=48), text(x + 142, 416, note, size=23, bold=True)]
    write("add-or-join", parts + ['<path d="M320 78V428" stroke="#cbd5e1" stroke-width="3"/>'])

    # 7. INPUT
    parts = [head("INPUT waits for your answer"), *prog(150, 62, 340, ['10 INPUT "Name? ";n$'], size=24, pad=14)]
    for x, t, col in ((10, "1. It asks", BLUE), (225, "2. You type", PURPLE), (440, "3. It remembers", GREEN)):
        parts.append(text(x + 95, 168, t, size=23, bold=True, fill=col[1]))
    parts += [*screen(15, 190, 180, 130, ["", "Name? "], size=26), f'<rect x="126" y="252" width="16" height="26" fill="{INK}"/>', arrow("M200 256H226", width=5),
              box(234, 204, 172, 52, WHITE_BOX, rx=8), text(250, 240, "Mia", size=28, mono=True, anchor="start"), box(262, 272, 116, 46, ("#1b5e20", "#14532d"), rx=10), text(320, 302, "Enter", size=23, bold=True, fill="#ffffff"),
              arrow("M412 256H440", width=5), *var_box(450, 206, 170, 114, "n$", '"Mia"', GREEN, size=40),
              text(320, 382, "The next line runs only after you press Enter.", size=24, bold=True), text(320, 422, "Now PRINT n$ shows Mia.", size=23)]
    write("input-steps", parts)

    # 8. IF ... THEN
    write("if-then-flow", [
        head("IF checks, then THEN acts"), *prog(100, 58, 440, ['20 IF s>10 THEN PRINT "Win!"'], size=24, pad=14),
        f'<path d="M210 140L350 220L210 300L70 220Z" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="4"/>', text(210, 214, "Is s", size=24, bold=True), text(210, 244, "more than 10?", size=22, bold=True),
        arrow("M352 220H424", width=5), text(386, 206, "true", size=23, bold=True, fill=GREEN[1]), box(434, 184, 190, 72, GREEN, rx=10), text(529, 229, 'PRINT "Win!"', size=23, bold=True, mono=True),
        arrow("M210 302V376", width=5), text(176, 342, "false", size=23, bold=True, fill=RED[1]), arrow("M529 258V410H366", width=5), box(66, 384, 290, 56, BLUE, rx=10), text(211, 420, "Go to the next line", size=24, bold=True)])

    # 9. Six signs
    parts = [head("Six signs for conditions"), text(320, 76, "Every example here is true.", size=22)]
    for k, (s, name, eg, col) in enumerate((("=", "equal", "5=5", BLUE), ("<>", "not equal", "5<>8", RED), ("<", "less than", "5<8", GREEN), (">", "greater than", "8>5", PURPLE), ("<=", "less than or equal", "5<=5", GREEN), (">=", "greater than or equal", "8>=5", PURPLE))):
        y = 94 + k * 62
        parts += [box(30, y, 580, 54, col, rx=10, sw=2), text(84, y + 37, s, size=32, bold=True, mono=True, fill=col[1]), text(150, y + 35, name, size=24, anchor="start", bold=True), text(530, y + 36, eg, size=27, mono=True)]
    write("compare-signs", parts)

    # 10. STOP
    write("stop-line", [
        head("STOP ends the program"), *prog(30, 90, 290, ['10 PRINT "One"', '20 PRINT "Two"', "30 STOP", '40 PRINT "Three"'], size=26, pad=20), f'<rect x="38" y="222" width="274" height="42" rx="6" fill="#0b1220" opacity="0.6"/>',
        arrow("M400 240H326", width=5), text(410, 232, "Line 40", size=23, bold=True, anchor="start", fill=RED[1]), text(410, 262, "never runs", size=23, bold=True, anchor="start", fill=RED[1]),
        arrow("M175 292V320", width=5), *screen(65, 330, 220, 120, ["One", "Two"], size=30), text(460, 382, "The screen shows", size=24, bold=True), text(460, 414, "only One and Two.", size=24, bold=True)])

    # 11. RND
    parts = [head("RND is between 0 and 1"), f'<path d="M60 250H580" stroke="{INK}" stroke-width="6"/>']
    for x, s, c in ((60, "0", GREEN), (580, "1", RED)):
        parts += [f'<path d="M{x} 228V272" stroke="{INK}" stroke-width="6"/>', text(x, 312, s, size=34, bold=True, fill=c[1])]
    for v, up in ((.08, True), (.35, True), (.61, True), (.97, True)):
        x = 60 + 520 * v
        parts += [f'<path d="M{x:.0f} 172V238" stroke="{BLUE[1]}" stroke-width="4"/>', f'<circle cx="{x:.0f}" cy="250" r="11" fill="{BLUE[1]}"/>', box(x - 46, 126, 92, 46, BLUE, rx=8), text(x, 158, f"{v}", size=25, bold=True, mono=True)]
    parts += [text(60, 344, "can be 0", size=22, fill=GREEN[1], bold=True), text(566, 344, "never 1", size=22, fill=RED[1], bold=True), text(320, 410, "You get a different number each time.", size=25, bold=True)]
    write("rnd-number-line", parts)

    # 12. INT
    parts = [head("INT rounds down")]
    for k, (a, b) in enumerate((("3.1", "3"), ("3.9", "3"), ("7", "7"))):
        y = 90 + k * 96
        parts += [box(50, y, 200, 74, BLUE, rx=10), text(150, y + 48, "INT " + a, size=34, bold=True, mono=True), arrow(f"M262 {y + 37}H376", width=6), box(390, y, 200, 74, GREEN, rx=10), text(490, y + 50, b, size=40, bold=True, mono=True)]
    write("int-rounds-down", parts + [text(320, 412, "3.9 is close to 4, but INT still gives 3.", size=25, bold=True)])

    # 13. The dice in steps
    parts = [head("How the dice works"), *prog(140, 58, 360, ["10 LET d=INT (RND*6)+1"], size=24, pad=14)]
    for k, (a, v, note, col) in enumerate((("RND", "0.61", "from 0 up to 1", BLUE), ("RND*6", "3.66", "from 0 up to 6", PURPLE), ("INT (RND*6)", "3", "0, 1, 2, 3, 4 or 5", AMBER), ("INT (RND*6)+1", "4", "1, 2, 3, 4, 5 or 6", GREEN))):
        y = 134 + k * 78
        parts += [box(20, y, 250, 58, col, rx=10, sw=2), text(145, y + 38, a, size=26, bold=True, mono=True), arrow(f"M276 {y + 29}H306", width=5), box(316, y, 100, 58, ("#ffffff", col[1]), rx=10), text(366, y + 39, v, size=29, bold=True, mono=True), text(430, y + 37, note, size=22, anchor="start")]
    write("dice-in-steps", parts)

    # 14. The plan for the project
    write("guess-my-number-plan", [
        head("Plan: Guess my number"), box(170, 60, 300, 50, PURPLE, rx=25), text(320, 93, "Pick a number: 1 to 10", size=23, bold=True), arrow("M320 112V138", width=5),
        box(190, 148, 260, 50, BLUE, rx=10), text(320, 181, "Ask for a guess", size=23, bold=True), arrow("M320 200V226", width=5),
        f'<path d="M320 232L430 286L320 340L210 286Z" fill="{AMBER[0]}" stroke="{AMBER[1]}" stroke-width="4"/>', text(320, 294, "Is it right?", size=23, bold=True),
        arrow("M432 286H484", width=5), text(456, 272, "yes", size=22, bold=True, fill=GREEN[1]), box(494, 252, 132, 68, GREEN, rx=10), text(560, 280, "Yes!", size=24, bold=True), text(560, 307, "and stop", size=22),
        arrow("M208 286H166", width=5), text(190, 272, "no", size=22, bold=True, fill=RED[1]), box(14, 252, 142, 68, RED, rx=10), text(85, 280, "Too low or", size=22, bold=True), text(85, 307, "Too high", size=22, bold=True),
        arrow("M85 250V173H180", width=5), text(84, 160, "guess again", size=20, bold=True), arrow("M85 322V404H180", width=5), text(96, 440, "after guess 3", size=20, bold=True),
        box(190, 376, 300, 56, GREY, rx=10), text(340, 412, "Show the number", size=23, bold=True)])


WORD_RE = re.compile(r'"[^"]*"|\b(?:GO TO|PRINT|LET|FOR|TO|NEXT|STEP|IF|THEN|INK|PAPER|BORDER|CLS|AT|BEEP|PAUSE|INT|RND|STOP|INPUT)\b|^\d+|[^"A-Z]+|.')


def prog3(x, y, w, rows, size=21, pad=14, h=None):
    """Like prog, but every BASIC word in the line has its colour."""
    lines = [[(t, STR if t[0] == '"' else NUM if k == 0 and t.isdigit() else WORD if t[0].isupper() and len(t) > 1 else C_TEXT) for k, t in enumerate(WORD_RE.findall(r))] for r in rows]
    return code_panel(x, y, w, h or round(pad * 2 + size * 1.45 * len(rows)), lines, size=size, pad=pad)


COLOURS = (("black", "#000000"), ("blue", "#0000cd"), ("red", "#cd0000"), ("magenta", "#cd00cd"), ("green", "#00cd00"), ("cyan", "#00cdcd"), ("yellow", "#cdcd00"), ("white", "#cdcdcd"))   # as js/basic-run.js draws them


def tv(x, y, w, h, border, paper, edge=16):
    """A TV screen in the colours of BASIC: the border and the paper."""
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#1e293b"/>', f'<rect x="{x + 8}" y="{y + 8}" width="{w - 16}" height="{h - 16}" fill="{border}"/>',
            f'<rect x="{x + 8 + edge}" y="{y + 8 + edge}" width="{w - 16 - 2 * edge}" height="{h - 16 - 2 * edge}" fill="{paper}"/>']


def number_line(y, x0, gap, last, on, col, size=22):
    """A line of numbers 0 to last. The ones in on are in coloured circles, with a hop from one to the next."""
    out = [f'<path d="M{x0} {y}H{x0 + gap * last}" stroke="{LINE}" stroke-width="4"/>']
    for a, b in zip(on, on[1:]):
        xa, xb = x0 + gap * a, x0 + gap * b
        out.append(arrow(f"M{xa} {y - 22}Q{(xa + xb) / 2} {y - 34 - 9 * (b - a)} {xb - 3} {y - 25}", width=3, color=col[1]))
    for n in range(last + 1):
        x = x0 + gap * n
        out += [f'<circle cx="{x}" cy="{y}" r="18" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>', text(x, y + 8, str(n), size=size, bold=True, fill=col[1])] if n in on else [
            f'<path d="M{x} {y - 9}V{y + 9}" stroke="{LINE}" stroke-width="3"/>', text(x, y + 36, str(n), size=19, fill=LINE)]
    return out


def section_3():
    # 1. GO TO makes a loop
    write("go-to-loop", [
        head("GO TO jumps back"), *prog3(70, 110, 260, ['10 PRINT "Hi"', "20 GO TO 10"], size=28, pad=24), arrow("M70 194H34V146H60", width=6, color=PURPLE[1]),
        text(190, 280, "Line 20 sends BASIC", size=23, bold=True, fill=PURPLE[1]), text(190, 310, "back to line 10.", size=23, bold=True, fill=PURPLE[1]), arrow("M344 160H404", width=6), *screen(416, 84, 200, 262, ["Hi"] * 6, size=26),
        text(320, 400, "The two lines run again and again.", size=25, bold=True), text(320, 438, "Press Stop to end the program.", size=24)])

    # 2. The right line
    parts = [head("Where should the jump go?")]
    for x, to, out, col, a, b, top in ((44, 20, ["1", "2", "3"], GREEN, "Right: line 10 runs", "only once", 154), (364, 10, ["1", "1", "1"], RED, "Wrong: line 10 sets n", "to 1 each time", 122)):
        parts += [*prog3(x, 76, 246, ["10 LET n=1", "20 PRINT n", "30 LET n=n+1", f"40 GO TO {to}"], size=25, pad=20), arrow(f"M{x} 214H{x - 26}V{top - 8 if to == 20 else 112}H{x - 6}", width=5, color=col[1]),
                  arrow(f"M{x + 123} 268V296", width=5), *screen(x + 38, 306, 170, 96, out[:2], size=22), text(x + 160, 374, "...", size=30, bold=True), text(x + 116, 434, a, size=22, bold=True, fill=col[1]), text(x + 116, 462, b, size=22, bold=True, fill=col[1])]
    write("jump-to-the-right-line", parts + ['<path d="M320 70V466" stroke="#cbd5e1" stroke-width="3"/>'])

    # 3. BASIC and Python
    parts = [head("The same loop, then and now")]
    for x, t, col, note in ((20, "BASIC, 1982", BLUE, "jumps to a line number"), (335, "Python, today", GREEN, "repeats the lines under it")):
        parts += [box(x, 72, 285, 46, col, rx=23), text(x + 142, 103, t, size=24, bold=True, fill=col[1]), text(x + 142, 268, note, size=21, bold=True, fill=col[1])]
    parts += [*prog3(20, 136, 285, ['10 PRINT "Hi"', "20 GO TO 10"], size=25, pad=18), *code_panel(335, 136, 285, 108, [[("while ", WORD), ("True:", NUM)], [("    print(", C_TEXT), ('"Hi"', STR), (")", C_TEXT)]], size=25, pad=18),
              arrow("M162 284V320H214", width=5), arrow("M478 284V320H426", width=5), *screen(224, 290, 192, 116, ["Hi", "Hi"], size=28), text(376, 380, "...", size=30, bold=True), text(320, 446, "Both loops go on until you stop them.", size=24, bold=True)]
    write("go-to-and-while", parts)

    # 4. The counter, turn by turn
    parts = [head("Follow the counter t"), *[text(x, 84, s, size=20, bold=True, fill=LINE) for x, s in ((76, "t"), (212, "Screen shows"), (366, "Add 1"), (538, "Is t less than 4?"))]]
    for k, (t, col) in enumerate(((1, BLUE), (2, PURPLE), (3, AMBER))):
        y = 100 + k * 92
        parts += [box(36, y, 80, 70, col, rx=10), text(76, y + 48, str(t), size=38, bold=True, mono=True), box(134, y, 156, 70, ("#ffffff", LINE), rx=6), text(212, y + 45, f"Try {t}", size=28, mono=True), text(366, y + 45, f"t is now {t + 1}", size=23, bold=True),
                  arrow(f"M424 {y + 36}H448", width=4), box(458, y, 160, 70, GREEN if t < 3 else RED, rx=10), text(538, y + 31, f"{t + 1}<4 is " + ("true" if t < 3 else "false"), size=22, bold=True), text(538, y + 58, "jump back" if t < 3 else "go on", size=21)]
    write("counter-steps", parts + [arrow("M538 358V384H432", width=5), box(210, 370, 212, 50, GREY, rx=8), text(316, 403, "End", size=28, mono=True), text(320, 456, "Three turns, and then the loop ends.", size=24, bold=True)])

    # 5. The shorter game
    parts = [head("Write the guess lines once"), text(160, 86, "Section 2: 18 lines", size=23, bold=True, fill=RED[1]), text(480, 86, "Now: 13 lines", size=23, bold=True, fill=GREEN[1])]
    for k, (s, col, h) in enumerate((("Pick a number", GREY, 44), ("Lines for guess 1", BLUE, 66), ("Lines for guess 2", BLUE, 66), ("Lines for guess 3", BLUE, 66), ("Show the number", GREY, 44))):
        y = (102, 156, 232, 308, 384)[k]
        parts += [box(40, y, 240, h, col, rx=8), text(160, y + h / 2 + 8, s, size=23, bold=True)]
    for s, col, y, h in (("Pick a number", GREY, 102, 44), ("Set the counter to 1", PURPLE, 156, 50), ("Guess lines", BLUE, 218, 66), ("Add 1 to the counter", PURPLE, 296, 40), ("Under 4? Jump back", PURPLE, 344, 40), ("Show the number", GREY, 396, 44)):
        parts += [box(350, y, 240, h, col, rx=8), text(470, y + h / 2 + 8, s, size=22, bold=True)]
    write("guess-shorter", parts + [arrow("M592 364H622V250H602", width=5, color=PURPLE[1]), '<path d="M315 70V440" stroke="#cbd5e1" stroke-width="3"/>'])

    # 6. FOR ... NEXT
    write("for-next-flow", [
        head("How FOR and NEXT work"), *prog3(30, 80, 270, ["10 FOR n=1 TO 5", "20 PRINT n", "30 NEXT n", '40 PRINT "Done"'], size=25, pad=22, h=190),
        box(370, 76, 240, 60, BLUE, rx=30), text(490, 114, "Start: n is 1", size=24, bold=True), arrow("M490 138V162", width=5), box(370, 172, 240, 60, GREEN, rx=10), text(490, 210, "Show n", size=24, bold=True), arrow("M490 234V258", width=5),
        box(370, 268, 240, 84, AMBER, rx=10), text(490, 302, "Add 1 to n.", size=23, bold=True), text(490, 332, "Is it 5 or less?", size=23, bold=True), arrow("M370 310H336V202H360", width=5, color=GREEN[1]), text(300, 300, "yes", size=23, bold=True, fill=GREEN[1]),
        arrow("M490 354V390", width=5), text(520, 382, "no", size=23, bold=True, fill=RED[1]), box(370, 400, 240, 54, GREY, rx=10), text(490, 435, "Show Done", size=24, bold=True), *screen(40, 330, 250, 100, []), text(165, 372, "1, 2, 3, 4, 5", size=26, bold=True), text(165, 408, "then Done", size=26, bold=True)])

    # 7. GO TO or FOR
    parts = [head("Two ways to count to 3")]
    for x, t, rows, col, n1, n2 in ((20, "With GO TO", ["10 LET n=1", "20 PRINT n", "30 LET n=n+1", "40 IF n<4 THEN GO TO 20"], AMBER, "4 lines:", "you do the counting"), (350, "With FOR...NEXT", ["10 FOR n=1 TO 3", "20 PRINT n", "30 NEXT n"], GREEN, "3 lines:", "BASIC does the counting")):
        w = 320 if x == 20 else 270
        parts += [text(x + w / 2, 92, t, size=25, bold=True, fill=col[1]), *prog3(x, 110, w, rows, size=20, pad=16, h=150), text(x + w / 2, 312, n1, size=23, bold=True, fill=col[1]), text(x + w / 2, 340, n2, size=22)]
    write("counter-or-for", parts + [*screen(240, 360, 160, 96, [], size=20), text(320, 416, "1 2 3", size=30, bold=True, mono=True), arrow("M180 356V408H230", width=5), arrow("M485 356V408H410", width=5)])

    # 8. STEP
    write("step-hops", [head("STEP makes bigger hops"), text(320, 92, "FOR n=0 TO 10", size=26, bold=True, mono=True, fill=BLUE[1]), *number_line(174, 45, 55, 10, list(range(11)), BLUE), text(320, 232, "Every number", size=23, bold=True),
                        '<path d="M40 256H600" stroke="#cbd5e1" stroke-width="3"/>', text(320, 300, "FOR n=0 TO 10 STEP 2", size=26, bold=True, mono=True, fill=GREEN[1]), *number_line(384, 45, 55, 10, [0, 2, 4, 6, 8, 10], GREEN), text(320, 452, "Every second number", size=23, bold=True)])

    # 9. Count down
    write("count-down", [
        head("STEP -1 counts down"), *prog3(20, 80, 380, ["10 FOR n=3 TO 0 STEP -1", "20 PRINT n", "30 NEXT n", '40 PRINT "Lift off!"'], size=24, pad=22), arrow("M210 270V300", width=5), *screen(90, 310, 240, 150, [], size=20),
        *[text(116, 346 + k * 24, r, size=21, anchor="start", mono=True) for k, r in enumerate(("3", "2", "1", "0", "Lift off!"))],
        f'<path d="M520 110C560 160 566 210 566 260V340H474V260C474 210 480 160 520 110Z" fill="#e2e8f0" stroke="{INK}" stroke-width="4"/>', f'<circle cx="520" cy="220" r="22" fill="#bae6fd" stroke="{INK}" stroke-width="4"/>',
        f'<path d="M474 280L440 350H474ZM566 280L600 350H566Z" fill="#ef4444" stroke="{INK}" stroke-width="4"/>', '<path d="M490 344L520 440L550 344Z" fill="#f59e0b"/><path d="M504 344L520 400L536 344Z" fill="#fde68a"/>'])

    # 10. Where it stops
    write("step-stops", [head("The counter never goes past the end"), text(320, 94, "FOR n=0 TO 10 STEP 3", size=27, bold=True, mono=True, fill=GREEN[1]), *number_line(234, 50, 45, 12, [0, 3, 6, 9], GREEN),
                         arrow("M455 212Q522 154 584 208", width=3, color=RED[1]), f'<path d="M578 222L602 246M602 222L578 246" stroke="{RED[1]}" stroke-width="6"/>', f'<path d="M500 170V224" stroke="{AMBER[1]}" stroke-width="4" stroke-dasharray="7 5"/>',
                         text(500, 306, "the end: 10", size=22, bold=True, fill=AMBER[1]), text(320, 362, "The loop runs for 0, 3, 6 and 9.", size=25, bold=True), text(320, 402, "12 is more than 10, so the loop ends.", size=24)])

    # 11. The eight colours
    parts = [head("Eight colours, eight numbers")]
    for k, (name, c) in enumerate(COLOURS):
        x, y = 24 + (k % 4) * 150, 76 + (k // 4) * 184
        parts += [f'<rect x="{x}" y="{y}" width="142" height="118" rx="10" fill="{c}" stroke="{INK}" stroke-width="3"/>', text(x + 71, y + 80, str(k), size=60, bold=True, mono=True, fill="#ffffff" if k in (0, 1, 2) else "#000000"), text(x + 71, y + 148, name, size=24, bold=True)]
    write("colour-numbers", parts + [text(320, 454, "INK 2 makes red text. PAPER 2 makes red paper.", size=23, bold=True)])

    # 12. Border, paper, ink
    write("screen-colours", [
        head("Three parts, three colours"), *tv(190, 80, 420, 320, "#cd0000", "#0000cd", edge=42), text(400, 254, "HELLO", size=60, bold=True, mono=True, fill="#cdcd00"),
        *[p for y, w, n, col, tx in ((110, "BORDER 2", "the edge", RED, 206), (190, "PAPER 1", "behind the text", BLUE, 254), (300, "INK 6", "the text", AMBER, 320)) for p in
          (text(14, y, w, size=24, bold=True, mono=True, anchor="start", fill=col[1]), text(14, y + 26, n, size=20, anchor="start"))],
        arrow("M134 102H204", width=5), arrow("M116 182H262", width=5, color="#ffffff"), arrow("M116 182H190", width=5, head=False), arrow("M92 292H190", width=5, head=False), arrow("M190 292H322V262", width=5, color="#ffffff"),
        text(320, 446, "You can change each one by itself.", size=24, bold=True)])

    # 13. PAPER and CLS
    parts = [head("CLS fills the screen with the paper")]
    for x, rows, col, full in ((20, ["10 PAPER 1", "20 INK 7", '30 PRINT "Hello"'], RED, False), (335, ["10 PAPER 1", "20 INK 7", "25 CLS", '30 PRINT "Hello"'], GREEN, True)):
        parts += [text(x + 142, 88, "With CLS" if full else "Without CLS", size=25, bold=True, fill=col[1]), *prog3(x, 104, 285, rows, size=24, pad=16, h=172), arrow(f"M{x + 142} 282V304", width=5), *tv(x + 32, 314, 220, 124, "#cdcdcd", "#0000cd" if full else "#cdcdcd", edge=10),
                  *([] if full else [f'<rect x="{x + 50}" y="332" width="92" height="32" fill="#0000cd"/>']), text(x + 53, 358, "Hello", size=29, mono=True, anchor="start", fill="#ffffff")]
    write("paper-and-cls", parts + ['<path d="M320 70V444" stroke="#cbd5e1" stroke-width="3"/>'])

    # 14. Rows and columns
    gx, gy, sq = 118, 106, 15
    parts = [head("Every square has a row and a column"), f'<rect x="{gx}" y="{gy}" width="{32 * sq}" height="{22 * sq * .8:.0f}" fill="#ffffff" stroke="{INK}" stroke-width="3"/>']
    rh = sq * .8
    parts.append('<path d="' + "".join(f"M{gx + k * sq} {gy}V{gy + 22 * rh:.0f}" for k in range(1, 32)) + "".join(f"M{gx} {gy + k * rh:.0f}H{gx + 32 * sq}" for k in range(1, 22)) + '" stroke="#cbd5e1" stroke-width="1"/>')
    parts += [f'<rect x="{gx}" y="{gy + 10 * rh:.0f}" width="{32 * sq}" height="{rh:.0f}" fill="#bfdbfe" opacity="0.7"/>', f'<rect x="{gx + 5 * sq}" y="{gy}" width="{sq}" height="{22 * rh:.0f}" fill="#bbf7d0" opacity="0.7"/>',
              f'<rect x="{gx + 5 * sq}" y="{gy + 10 * rh:.0f}" width="{2 * sq}" height="{rh:.0f}" fill="#0b1220"/>', text(gx + 6 * sq, gy + 11 * rh - 2, "Hi", size=13, bold=True, mono=True, fill="#ffffff"),
              text(gx + 7, 98, "0", size=20, bold=True, fill=GREEN[1]), text(gx + 5.5 * sq, 98, "5", size=20, bold=True, fill=GREEN[1]), text(gx + 31.5 * sq, 98, "31", size=20, bold=True, fill=GREEN[1]), text(gx + 18 * sq, 98, "columns", size=22, bold=True, fill=GREEN[1]),
              text(106, gy + 13, "0", size=20, bold=True, anchor="end", fill=BLUE[1]), text(106, gy + 10.5 * rh + 7, "10", size=20, bold=True, anchor="end", fill=BLUE[1]), text(106, gy + 22 * rh, "21", size=20, bold=True, anchor="end", fill=BLUE[1]), text(44, gy + 5.5 * rh, "rows", size=22, bold=True, fill=BLUE[1]),
              *prog3(160, 392, 320, ['PRINT AT 10,5;"Hi"'], size=26, pad=14), text(520, 422, "row 10,", size=22, bold=True, anchor="start", fill=BLUE[1]), text(520, 448, "column 5", size=22, bold=True, anchor="start", fill=GREEN[1])]
    write("rows-and-columns", parts)

    # 15. Centre the text
    parts = [head("Put GAME OVER in the middle")]
    parts += [f'<rect x="{32 + k * 18}" y="86" width="18" height="34" fill="{"#fef3c7" if 11 <= k < 20 else "#ffffff"}" stroke="#94a3b8" stroke-width="1.5"/>' for k in range(32)]
    parts += [text(32 + (11.5 + k) * 18, 111, c, size=21, bold=True, mono=True) for k, c in enumerate("GAME OVER") if c != " "]
    parts += [text(41, 78, "0", size=18), text(41 + 11 * 18, 78, "11", size=20, bold=True, fill=AMBER[1]), text(41 + 31 * 18, 78, "31", size=18), text(131, 146, "11 squares", size=20, bold=True, fill=BLUE[1]), text(500, 146, "12 squares", size=20, bold=True, fill=BLUE[1])]
    for k, (a, b, col) in enumerate((("1. Count the letters and spaces", "9", BLUE), ("2. Take it away from 32", "32-9 = 23", PURPLE), ("3. Halve it, and round down", "11", GREEN))):
        y = 176 + k * 68
        parts += [box(30, y, 580, 56, col, rx=10, sw=2), text(50, y + 37, a, size=24, bold=True, anchor="start"), text(590, y + 37, b, size=26, bold=True, mono=True, anchor="end", fill=col[1])]
    write("centre-the-text", parts + prog3(120, 392, 400, ['PRINT AT 10,11;"GAME OVER"'], size=24, pad=14))

    # 16. Random places
    stars = ((3, 5), (8, 2), (14, 7), (20, 4), (27, 9), (5, 12), (11, 15), (17, 13), (24, 17), (29, 14), (2, 19), (15, 20), (22, 11), (9, 9), (28, 2), (19, 18))
    parts = [head("A random place on the screen"), *tv(330, 84, 290, 226, "#cdcdcd", "#000000", edge=10), *[f'<circle cx="{352 + c * 7.8:.0f}" cy="{106 + r * 8.2:.0f}" r="2.6" fill="#ffffff"/>' for c, r in stars]]
    for y, a, b, c, col in ((84, "INT (RND*22)", "a row", "0 to 21", BLUE), (204, "INT (RND*32)", "a column", "0 to 31", GREEN)):
        parts += [box(20, y, 290, 106, col, rx=10), text(165, y + 40, a, size=27, bold=True, mono=True, fill=col[1]), text(165, y + 82, f"{b}: {c}", size=25, bold=True)]
    write("random-place", parts + [text(320, 368, "Do not add 1 here.", size=26, bold=True, fill=RED[1]), text(320, 406, "Rows and columns start at 0.", size=25, bold=True)])

    # 17. BEEP
    write("beep-parts", [
        head("The two numbers of BEEP"), '<rect x="100" y="84" width="440" height="92" rx="10" fill="#0b1220"/>',
        *[f'<text x="{x}" y="145" font-size="46" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{c}" textLength="{len(s) * 27.6:.0f}">{s}</text>' for x, s, c in ((140, "BEEP", WORD), (278, "0.5", NUM), (361, ",", C_TEXT), (389, "12", NUM))],
        *[p for x, a, b, c, tx in ((319, "How long", "0.5 seconds", BLUE, 210), (416, "How high", "note 12", GREEN, 470)) for p in (f'<path d="M{x} 180V204H{tx}V232" stroke="{c[1]}" stroke-width="4" fill="none"/>', box(tx - 110, 234, 220, 88, c, rx=10), text(tx, 270, a, size=25, bold=True, fill=c[1]), text(tx, 304, b, size=24, bold=True))],
        text(320, 384, "A bigger second number gives a higher note.", size=25, bold=True), text(320, 424, "BASIC waits until the note ends.", size=24)])

    # 18. Note numbers
    kw = 74
    parts = [head("The number of each note")]
    for k, (n, name) in enumerate(((0, "C"), (2, "D"), (4, "E"), (5, "F"), (7, "G"), (9, "A"), (11, "B"), (12, "C"))):
        x = 24 + k * kw
        parts += [f'<rect x="{x}" y="76" width="{kw}" height="280" rx="6" fill="{"#dcfce7" if n in (0, 12) else "#ffffff"}" stroke="{INK}" stroke-width="3"/>', text(x + kw / 2, 300, str(n), size=32, bold=True, mono=True, fill=BLUE[1]), text(x + kw / 2, 338, name, size=24, bold=True)]
    for k, n in ((1, 1), (2, 3), (4, 6), (5, 8), (6, 10)):
        x = 24 + k * kw - 23
        parts += [f'<rect x="{x}" y="76" width="46" height="172" rx="5" fill="#0f172a"/>', text(x + 23, 232, str(n), size=25, bold=True, mono=True, fill="#ffffff")]
    write("note-numbers", parts + [arrow("M150 396H490", width=6), text(74, 404, "lower", size=24, bold=True), text(560, 404, "higher", size=24, bold=True), text(320, 446, "Middle C is 0. The next C is 12.", size=25, bold=True)])

    # 19. PAUSE
    parts = [head("How long does PAUSE wait?")]
    for k, (n, s, w, col) in enumerate(((25, "half a second", 100, BLUE), (50, "1 second", 200, GREEN), (100, "2 seconds", 400, PURPLE))):
        y = 84 + k * 98
        parts += [text(24, y + 42, f"PAUSE {n}", size=26, bold=True, mono=True, anchor="start"), box(200, y, w, 64, col, rx=8), text(200 + w / 2 if k else 316, y + 41, s, size=24, bold=True, anchor="middle" if k else "start")]
    parts += [f'<path d="M{200 + k * 200} 366V382" stroke="{INK}" stroke-width="4"/>' for k in range(3)] + [f'<path d="M200 374H600" stroke="{INK}" stroke-width="4"/>', *[text(200 + k * 200, 408, f"{k}", size=22, bold=True) for k in range(3)]]
    write("pause-times", parts + [text(100, 408, "seconds", size=22, bold=True), text(320, 452, "50 is one second, so 100 is two.", size=25, bold=True)])

    # 20. Moving text
    parts = [head("How text moves"), text(320, 84, "With a space at the start", size=25, bold=True, fill=GREEN[1])]

    def cells(y, first, chars, trail=()):
        out = [f'<rect x="{180 + k * 44}" y="{y}" width="44" height="46" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>' for k in range(9)]
        for k, ch in enumerate(chars):
            x = 180 + (first + k) * 44
            out += [f'<rect x="{x}" y="{y}" width="44" height="46" fill="{"#fee2e2" if ch == " " else "#dbeafe"}" stroke="#475569" stroke-width="2"/>', text(x + 22, y + 34, ch, size=32, bold=True, mono=True)]
        return out + [text(180 + k * 44 + 22, y + 34, "=", size=32, bold=True, mono=True, fill=RED[1]) for k in trail]
    for k in range(3):
        parts += [text(24, 134 + k * 58, f"column {k}", size=23, bold=True, anchor="start"), *cells(102 + k * 58, k, " =>")]
    parts += [text(320, 306, "The pink square is the space. It rubs out the old =.", size=22, bold=True), '<path d="M30 326H610" stroke="#cbd5e1" stroke-width="3"/>', text(320, 360, "With no space, a trail stays", size=25, bold=True, fill=RED[1]), text(24, 412, "column 2", size=23, bold=True, anchor="start"), *cells(380, 2, "=>", trail=(0, 1))]
    write("move-the-text", parts)

    # 21. The plan for the project
    parts = [head("Plan: the title screen")]
    for k, (a, b, col) in enumerate((("1. Set the colours", "lines 20 to 50", BLUE), ("2. Draw 40 stars", "lines 60 to 100", PURPLE), ("3. Slide in the name", "lines 110 to 150", GREEN), ("4. Change GET READY", "lines 160 to 200", AMBER))):
        y = 70 + k * 90
        parts += [box(44, y, 256, 74, col, rx=10), text(172, y + 32, a, size=21, bold=True), text(172, y + 60, b, size=20)]
    parts += [arrow("M44 396H18V362H34", width=5, color=AMBER[1]), text(172, 450, "Line 210 repeats part 4.", size=22, bold=True, fill=AMBER[1]), *tv(322, 100, 304, 244, "#0000cd", "#000000", edge=16),
              *[f'<circle cx="{350 + c * 8:.0f}" cy="{128 + r * 8.6:.0f}" r="2.6" fill="#cdcdcd"/>' for c, r in stars if r not in (7, 9, 13, 14, 15)], text(474, 206, "STAR RESCUE", size=30, bold=True, mono=True, fill="#cdcd00"), text(474, 264, "GET READY", size=24, bold=True, mono=True, fill="#00cdcd"),
              text(474, 386, "Your screen", size=24, bold=True, fill=GREEN[1])]
    write("title-screen-plan", parts)



def grid(x, y, cell, squares, wide=1, on=INK, off="#ffffff", line="#94a3b8"):
    """A picture on squared paper. squares: 8 numbers for each character square, as in DATA. wide: how many squares side by side.
    on: a colour, or a list with one colour for each square."""
    out, n = [], len(squares) // 8
    tall = n // wide
    out.append(f'<rect x="{x}" y="{y}" width="{cell * 8 * wide}" height="{cell * 8 * tall}" fill="{off}"/>')
    for q in range(n):
        d = "".join(f"M{x + (q % wide * 8 + c) * cell:g} {y + (q // wide * 8 + r) * cell:g}h{cell:g}v{cell:g}h-{cell:g}z" for r in range(8) for c in range(8) if squares[q * 8 + r] >> (7 - c) & 1)
        out.append(f'<path d="{d}" fill="{on if isinstance(on, str) else on[q]}"/>')
    if line:
        d = "".join(f"M{x + k * cell:g} {y}v{cell * 8 * tall:g}" for k in range(8 * wide + 1)) + "".join(f"M{x} {y + k * cell:g}h{cell * 8 * wide:g}" for k in range(8 * tall + 1))
        out.append(f'<path d="{d}" stroke="{line}" stroke-width="1.5" fill="none"/>')
    return out


def four_squares(name, title, rows, letters, first, col, foot):
    """A big picture cut into its four character squares, with the letter and the number of each."""
    parts = [head(title), *grid(176, 72, 18, rows, 2, on=col), f'<path d="M176 72h288v288h-288zM320 72v288M176 216h288" stroke="{PURPLE[1]}" stroke-width="5" fill="none"/>']
    for k, letter in enumerate(letters):
        x, y = (88, 552)[k % 2], (128, 272)[k // 2]
        parts += [text(x, y, letter, size=40, bold=True, mono=True, fill=PURPLE[1]), text(x, y + 38, f"CHR$ {first + k}", size=24, bold=True, mono=True)]
    write(name, parts + [text(320, 402, foot[0], size=24, bold=True), text(320, 438, foot[1], size=22)])


CREW_COLOURS = ("#cd0000", "#00cd00", "#cdcd00", "#cdcdcd")   # INK 2, 4, 6 and 7


def section_4():
    letter_a = [120, 204, 204, 252, 204, 204, 204, 0]   # the letter A of js/basic-run.js
    # 1. Pixels of a letter
    write("letter-on-the-grid", [
        head("A letter is made of pixels"), *screen(20, 110, 220, 170, [], size=20), *grid(42, 134, 4, letter_a, line=None), text(130, 322, "On the screen", size=23, bold=True, fill=BLUE[1]),
        arrow("M84 150H296", width=5), *grid(312, 74, 37, letter_a), text(460, 406, "8 rows and 8 columns", size=24, bold=True, fill=PURPLE[1]), text(320, 450, "A dark square is a pixel that is on.", size=24, bold=True)])

    # 2. The heart as a plan
    parts = [head("Plan a picture: on or off"), *grid(80, 76, 40, s4.HEART, on=RED[1])]
    for k, n in enumerate(s4.HEART):
        parts += [text(58, 104 + k * 40, str(k), size=22, bold=True, fill=LINE), text(420, 104 + k * 40, s4.dots(n), size=30, bold=True, mono=True, anchor="start")]
    write("heart-grid", parts + [text(240, 432, "The grid", size=23, bold=True, fill=RED[1]), text(492, 432, "The same in text", size=23, bold=True, fill=BLUE[1]), text(320, 466, "# is on, and . is off", size=22)])

    # 3. The size of the screen
    parts = [head("How big is the screen?"), f'<rect x="110" y="106" width="352" height="264" fill="#ffffff" stroke="{INK}" stroke-width="4"/>',
             '<path d="' + "".join(f"M{110 + k * 11} 106v264" for k in range(1, 32)) + "".join(f"M110 {106 + k * 11}h352" for k in range(1, 24)) + '" stroke="#cbd5e1" stroke-width="1" fill="none"/>',
             f'<rect x="231" y="205" width="11" height="11" fill="{PURPLE[1]}"/>', arrow("M244 210H484", width=4, color=PURPLE[1]), *grid(494, 160, 12, letter_a), text(542, 288, "1 square is", size=20, bold=True, fill=PURPLE[1]), text(542, 312, "8 x 8 pixels", size=20, bold=True, fill=PURPLE[1]),
             text(286, 92, "32 squares across", size=22, bold=True, fill=BLUE[1]), text(54, 226, "24", size=26, bold=True, fill=GREEN[1]), text(54, 252, "squares", size=20, bold=True, fill=GREEN[1]), text(54, 276, "down", size=20, bold=True, fill=GREEN[1]),
             text(320, 412, "Across: 32 x 8 = 256 pixels", size=24, bold=True, fill=BLUE[1]), text(320, 448, "Down: 24 x 8 = 192 pixels", size=24, bold=True, fill=GREEN[1])]
    write("screen-in-pixels", parts)

    # 4. The small ship
    write("small-ship-grid", [head("The small ship"), *grid(150, 66, 44, s4.SMALL, on=BLUE[1]), *[text(124, 96 + k * 44, str(k), size=24, bold=True, fill=LINE) for k in range(8)], text(62, 236, "row", size=24, bold=True, fill=LINE), text(320, 454, "Count the squares in each row.", size=24, bold=True)])

    # 5. One row in binary
    parts = [head("One row becomes a binary number"), text(320, 88, "Row 1 of the heart", size=23, fill=LINE)]
    for k, b in enumerate("01100110"):
        x = 80 + k * 60
        parts += [f'<rect x="{x}" y="106" width="60" height="60" fill="{RED[1] if b == "1" else "#ffffff"}" stroke="#94a3b8" stroke-width="2"/>', text(x + 30, 196, "on" if b == "1" else "off", size=21, bold=b == "1", fill=RED[1] if b == "1" else LINE),
                  arrow(f"M{x + 30} 206V234", width=4), text(x + 30, 278, b, size=42, bold=True, mono=True, fill=RED[1] if b == "1" else INK)]
    write("row-to-binary", parts + [*prog4(140, 312, 360, ["BIN 01100110"], size=36, pad=20), text(320, 440, "On is 1, and off is 0.", size=25, bold=True)])

    # 6. The value of each place
    parts = [head("What each place is worth")]
    for k, b in enumerate("00111000"):
        x, c = 28 + k * 73, (GREEN if b == "1" else GREY)
        parts += [box(x, 84, 68, 60, c, rx=8), text(x + 34, 123, str(128 >> k), size=26, bold=True, fill=c[1]), text(x + 34, 200, b, size=44, bold=True, mono=True, fill=c[1] if b == "1" else INK)]
        if b == "1":
            parts.append(arrow(f"M{x + 34} 214V252", width=5, color=GREEN[1]))
    parts += [text(x, 296, s, size=38, bold=True, fill=GREEN[1]) for x, s in ((208, "32"), (281, "16"), (354, "8"))] + [text(x, 294, "+", size=34, bold=True) for x in (246, 320)]
    write("column-values", parts + [text(394, 296, "= 56", size=38, bold=True, anchor="start"), text(320, 368, "Add the values that have a 1 under them.", size=25, bold=True), text(320, 410, "BIN 00111000 is 56.", size=24)])

    # 7. Letters and numbers of the pictures
    parts = [head("Your 21 pictures"), text(56, 116, "Letter", size=21, bold=True, fill=PURPLE[1]), text(56, 338, "Number", size=21, bold=True, fill=BLUE[1])]
    for k, (letter, n) in enumerate((("a", 144), ("b", 145), ("c", 146), ("d", 147), ("u", 164))):
        x = 112 + k * 84 + (92 if k == 4 else 0)
        parts += [text(x + 36, 118, letter, size=38, bold=True, mono=True, fill=PURPLE[1]), *grid(x, 146, 9, [0] * 8), box(x - 3, 304, 78, 50, BLUE, rx=8, sw=2), text(x + 36, 338, str(n), size=26, bold=True, mono=True), arrow(f"M{x + 36} 226V294", width=4)]
    write("picture-letters", parts + [text(488, 190, "...", size=40, bold=True), text(320, 402, "PRINT CHR$ 144 shows picture a.", size=25, bold=True), text(320, 440, "Count on by 1 for each letter.", size=23)])

    # 8. The parts of POKE USR
    code_x, cw = 22, 22.2
    pieces = (("POKE USR ", WORD), ('"a"', STR), ("+1", C_TEXT), (",", C_TEXT), ("BIN 01100110", WORD))
    parts, k = [head("Set one row of a picture"), '<rect x="6" y="76" width="628" height="84" rx="10" fill="#0b1220"/>'], 0
    for s, col in pieces:
        parts.append(f'<text x="{code_x + k * cw:.1f}" y="130" font-size="37" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{col}" xml:space="preserve" textLength="{len(s) * cw:.1f}">{s.replace(chr(34), "&quot;")}</text>')
        k += len(s)
    for x, a, b, c in ((255, "which", "picture", GREEN), (346, "which", "row", AMBER), (500, "which pixels", "are on", PURPLE)):
        parts += [f'<path d="M{x} 164V194" stroke="{c[1]}" stroke-width="4"/>', text(x, 222, a, size=22, bold=True, fill=c[1]), text(x, 248, b, size=22, bold=True, fill=c[1])]
    parts += [*grid(230, 276, 18, [0, 102, 0, 0, 0, 0, 0, 0], on=RED[1]), f'<rect x="228" y="294" width="148" height="18" fill="none" stroke="{AMBER[1]}" stroke-width="4"/>', arrow("M170 303H218", width=5, color=AMBER[1]), text(120, 310, '"a"+1', size=26, bold=True, mono=True, fill=AMBER[1]),
              text(400, 300, "Row 0 is at the top,", size=22, anchor="start"), text(400, 328, "so row 1 is the", size=22, anchor="start"), text(400, 356, "second row.", size=22, anchor="start"), text(320, 460, "One POKE USR line sets one row.", size=24, bold=True)]
    write("poke-usr-parts", parts)

    # 9. All eight rows
    parts = [head("Eight rows make one picture")]
    for k, n in enumerate(s4.HEART):
        y = 72 + k * 40
        parts += [text(24, y + 30, '"a"' + (f"+{k}" if k else ""), size=26, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(124, y + 30, s4.bits(n), size=28, bold=True, mono=True, anchor="start"), arrow(f"M266 {y + 20}H294", width=3)]
    write("heart-eight-rows", parts + [*grid(304, 72, 40, s4.HEART, on=RED[1]), text(320, 440, "The top row comes first.", size=25, bold=True)])

    # 10. READ and DATA
    parts = [head("READ takes the next value"), *prog4(190, 62, 260, ["DATA 5,7,9"], size=30, pad=16)]
    for k, (n, col) in enumerate(((5, BLUE), (7, GREEN), (9, AMBER))):
        x = 62 + k * 190
        parts += [text(x + 68, 178, ("1st READ b", "2nd READ b", "3rd READ b")[k], size=23, bold=True, fill=col[1]), arrow(f"M{x + 68} 190V222", width=5, color=col[1]), *var_box(x, 252, 136, 90, "b", str(n), col, size=44)]
    write("read-and-data", parts + [box(60, 368, 520, 88, RED, rx=12), text(320, 404, "A 4th READ has nothing to take.", size=23, bold=True), text(320, 436, "The program stops with an error.", size=22)])

    # 11. Ten lines or seven
    parts = [head("The same ship, with fewer lines"), text(166, 82, "10 lines", size=24, bold=True, fill=RED[1]), text(490, 82, "7 lines", size=24, bold=True, fill=GREEN[1]),
             *prog4(24, 96, 284, ["10 CLS", *[f'{20 + k * 10} POKE USR "a"{f"+{k}" if k else ""},{n}' for k, n in enumerate(s4.SMALL)], "100 PRINT CHR$ 144"], size=19, pad=10), *prog4(350, 96, 282, s4.SMALL_SHORT, size=20, pad=14)]
    write("poke-loop", parts + [*grid(292, 402, 8, s4.SMALL, on=BLUE[1]), arrow("M166 396V428H280", width=5), arrow("M490 334V428H368", width=5), text(126, 460, "8 POKE lines", size=21, bold=True), text(510, 460, "1 POKE line in a loop", size=21, bold=True)])

    # 12. The ship
    four_squares("big-ship-squares", "The big ship has four squares", s4.SHIP, "mnop", 156, BLUE[1], ("m and n are the top half. o and p are the bottom half.", "Together they have 16 x 16 pixels."))

    # 13. Join and print
    parts = [head("Join the squares, then print two rows")]
    for k, (name, a, row, col) in enumerate((("u$", 156, 20, BLUE), ("d$", 158, 21, GREEN))):
        y = 78 + k * 160
        parts += [text(40, y + 52, name, size=34, bold=True, mono=True, fill=col[1]), *grid(80, y, 10, s4.SHIP[k * 16:k * 16 + 8], on=INK), text(177, y + 52, "+", size=36, bold=True), *grid(194, y, 10, s4.SHIP[k * 16 + 8:k * 16 + 16], on=INK),
                  text(120, y + 110, str(a), size=22, bold=True, mono=True), text(234, y + 110, str(a + 1), size=22, bold=True, mono=True), arrow(f"M284 {y + 40}H384", width=5, color=col[1]), text(334, y + 24, f"row {row}", size=22, bold=True, fill=col[1])]
    parts += ['<rect x="396" y="70" width="236" height="270" rx="12" fill="#1e293b"/><rect x="406" y="80" width="216" height="250" rx="4" fill="#ffffff"/>', *grid(446, 126, 9, s4.SHIP[:16], 2, on=BLUE[1], line=None), *grid(446, 198, 9, s4.SHIP[16:], 2, on=GREEN[1], line=None),
              f'<path d="M412 198H616" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/>', *prog4(20, 376, 292, ["PRINT AT 20,15;u$"], size=24, pad=12), *prog4(328, 376, 292, ["PRINT AT 21,15;d$"], size=24, pad=12), text(320, 464, "One row lower, in the same column", size=23, bold=True)]
    write("join-top-and-bottom", parts)

    # 14. One loop, four pictures
    parts = [head("One loop fills four pictures"), *prog4(150, 58, 340, ['40 POKE USR "m"+n,b'], size=25, pad=14)]
    for k, (letter, col) in enumerate(zip("mnop", (BLUE, PURPLE, AMBER, GREEN))):
        x = 20 + k * 154
        parts += [box(x, 140, 138, 236, col, rx=12), text(x + 69, 172, "n is", size=20), text(x + 69, 202, f"{k * 8} to {k * 8 + 7}", size=25, bold=True), *grid(x + 21, 216, 12, s4.SHIP[k * 8:k * 8 + 8], on=col[1]), text(x + 69, 356, "picture " + letter, size=24, bold=True, fill=col[1])]
    write("one-loop-four-pictures", parts + [text(320, 420, "4 pictures x 8 rows = 32 numbers", size=25, bold=True), text(320, 454, "FOR n=0 TO 31", size=24, mono=True, bold=True)])

    # 15 to 17. Meteor, alien, astronaut
    four_squares("meteor-squares", "The meteor", s4.METEOR, "abcd", 144, RED[1], ("The meteor uses pictures a to d.", "The white squares inside are holes."))
    four_squares("alien-squares", "The alien", s4.ALIEN, "efgh", 148, GREEN[1], ("The alien uses pictures e to h.", "It has two eyes and two feet."))
    four_squares("astronaut-squares", "The astronaut", s4.ASTRONAUT, "ijkl", 152, AMBER[1], ("The astronaut uses pictures i to l.", "Catch the astronaut. Do not shoot!"))

    # 18. Colours in squares
    yellow, cyan = "#cdcd00", "#00cdcd"
    parts = [head("One INK for each square")]
    for x, cols, c in ((42, (yellow,) * 4, "All yellow"), (358, (cyan, cyan, yellow, yellow), "Cyan helmet, yellow suit")):
        parts += [*grid(x, 84, 15, s4.ASTRONAUT, 2, on=cols, off="#000000", line="#334155"), f'<path d="M{x} 84h240v240h-240zM{x + 120} 84v240M{x} 204h240" stroke="#ffffff" stroke-width="4" fill="none"/>', text(x + 120, 354, c, size=23, bold=True)]
    parts += [text(320, 140, "INK 5", size=21, bold=True), text(320, 264, "INK 6", size=21, bold=True), arrow("M292 152H350", width=4), arrow("M292 276H350", width=4)]
    write("two-colours-per-square", parts + [text(320, 402, "Each square has one INK and one PAPER.", size=24, bold=True), text(320, 438, "Different squares can have different colours.", size=23)])

    # 19. The plan for the project
    parts = [head("Plan: Meet the crew")]
    for k, (a, b, col) in enumerate((("1. Set the colours", "lines 20 to 40", BLUE), ("2. Load 128 numbers", "lines 50 to 80", PURPLE), ("3. Show each picture", "lines 90 to 210", GREEN))):
        y = 84 + k * 112
        parts += [box(16, y, 276, 78, col, rx=10), text(154, y + 33, a, size=23, bold=True), text(154, y + 62, b, size=20)] + ([arrow(f"M154 {y - 30}V{y - 8}", width=5)] if k else [])
    parts += ['<rect x="312" y="70" width="316" height="334" rx="12" fill="#1e293b"/><rect x="322" y="80" width="296" height="314" fill="#000000"/>']
    for k, (name, rows) in enumerate(zip(("METEOR", "ALIEN", "ASTRONAUT", "YOUR SHIP"), (s4.METEOR, s4.ALIEN, s4.ASTRONAUT, s4.SHIP))):
        y = 96 + k * 74
        parts += [*grid(346, y, 3.5, rows, 2, on=CREW_COLOURS[k], off="#000000", line=None), text(424, y + 30, name, size=30, bold=True, mono=True, anchor="start", fill=CREW_COLOURS[k])]
    write("meet-the-crew-plan", parts + [text(154, 416, "Part 3 runs four times.", size=22, bold=True, fill=GREEN[1]), text(470, 440, "Your screen", size=24, bold=True, fill=GREEN[1])])


WORD_RE4 = re.compile(r'"[^"]*"|\b(?:CLS|POKE USR|USR|BIN|PRINT AT|PRINT|CHR|FOR|TO|NEXT|READ|DATA|LET|INK)\b\$?|^\d+|[^"A-Z]+|.')


def prog4(x, y, w, rows, size=21, pad=14):
    """Like prog3, with the words of Section 4."""
    lines = [[(t, STR if t[0] == '"' else NUM if k == 0 and t.isdigit() else WORD if t[0].isupper() and len(t) > 1 else C_TEXT) for k, t in enumerate(WORD_RE4.findall(r))] for r in rows]
    return code_panel(x, y, w, round(pad * 2 + size * 1.45 * len(rows)), lines, size=size, pad=pad)


WORD_RE6 = re.compile(r'"[^"]*"|\b(?:GO SUB|RETURN|BEEP|GO TO|PRINT AT|PRINT|LET|FOR|TO|NEXT|IF|THEN|INK|PAUSE|INT|ABS|BORDER|STOP|RND|DIM|CHR|INPUT|INKEY|AND|OR)\b\$?|^\d+|[^"A-Z]+|.')


def prog6(x, y, w, rows, size=21, pad=14):
    """Like prog4, with the words of Section 6."""
    lines = [[(t, STR if t[0] == '"' else NUM if k == 0 and t.isdigit() else WORD if t[0].isupper() and len(t) > 1 else C_TEXT) for k, t in enumerate(WORD_RE6.findall(r))] for r in rows]
    return code_panel(x, y, w, round(pad * 2 + size * 1.45 * len(rows)), lines, size=size, pad=pad)


def thing(kind, x, y, cell=3):
    """One of the four pictures in its colour, with no lines. kind: 1 meteor, 2 alien, 3 astronaut, 4 ship."""
    return grid(x, y, cell, (s4.METEOR, s4.ALIEN, s4.ASTRONAUT, s4.SHIP)[kind - 1], 2, on=CREW_COLOURS[kind - 1], off="#000000", line=None)


def boxes(x, y, w, h, values, name, col, marked=(), size=34):
    """An array: a row of boxes with a value in each, and name(1), name(2) under them. marked: the numbers of the boxes to colour."""
    out = []
    for k, v in enumerate(values):
        c = col if k + 1 in marked else ("#ffffff", col[1])
        out += [box(x + k * w, y, w, h, c, rx=4), text(x + (k + .5) * w, y + h / 2 + size * .35, v, size=size, bold=True, mono=True)] + ([text(x + (k + .5) * w, y + h + 30, f"{name}({k + 1})", size=23, bold=True, mono=True, fill=col[1])] if name else [])
    return out


def small_ship(x, y, cell=6):
    """The small ship of Section 5 (picture u), one character square."""
    return grid(x, y, cell, s4.SMALL, 1, on="#ffffff", off="#000000", line=None)


def strip(x, y, cols, w=62, h=62, marked=(), col=GREEN):
    """One row of the screen: black character squares with the column numbers above them. marked: the columns with a coloured edge."""
    out = [f'<rect x="{x}" y="{y}" width="{w * len(cols)}" height="{h}" fill="#000000"/>']
    out += [f'<rect x="{x + k * w}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#64748b" stroke-width="1.5"/>' + text(x + (k + .5) * w, y - 9, str(c), size=20, bold=True, fill=col[1] if c in marked else LINE) for k, c in enumerate(cols)]
    return out + [f'<rect x="{x + k * w}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{col[1]}" stroke-width="5"/>' for k, c in enumerate(cols) if c in marked]


def key_cap(x, y, w, h, label, size=34):
    return [box(x, y, w, h, ("#e2e8f0", INK), rx=10, sw=4), text(x + w / 2, y + h / 2 + size * .33, label, size=size, bold=True, mono=True)]


def section_5():
    # 1. INPUT waits, INKEY$ does not
    parts = [head("INPUT waits. INKEY$ does not."), '<path d="M320 66V290" stroke="#cbd5e1" stroke-width="3"/>']
    for x, row, steps, col in ((20, "INPUT k$", ("Waits for Enter", "The game stands still"), RED), (340, "LET k$=INKEY$", ("Looks once, goes on", "The game keeps moving"), GREEN)):
        parts += [*prog6(x, 72, 280, [row], size=26, pad=16), arrow(f"M{x + 140} 146V170", width=5), box(x, 178, 280, 46, col, rx=8), text(x + 140, 209, steps[0], size=23, bold=True), text(x + 140, 264, steps[1], size=23, bold=True, fill=col[1])]
    for y, what, gives in ((316, "p is held down", '"p"'), (394, "no key is pressed", '""  (empty text)')):
        parts += [box(20, y, 600, 62, GREY, rx=8), text(40, y + 40, what, size=23, bold=True, anchor="start"), arrow(f"M262 {y + 31}H306", width=5), text(322, y + 40, "INKEY$ gives", size=23, anchor="start"), text(472, y + 40, gives.split("  ")[0], size=26, bold=True, mono=True, anchor="start", fill=PURPLE[1])]
        if "empty" in gives:
            parts.append(text(514, y + 40, "(empty)", size=22, anchor="start"))
    write("inkey-or-input", parts)

    # 2. Left and right
    parts = [head("o goes left, p goes right"), *strip(103, 120, range(12, 19), marked=(15,), col=BLUE), *small_ship(103 + 3 * 62 + 7, 127), text(320, 82, "x is 15", size=24, bold=True, fill=BLUE[1])]
    for x, key, row, note, d, col in ((40, "o", "LET x=x-1", "x is 14", "M312 206H256", PURPLE), (340, "p", "LET x=x+1", "x is 16", "M328 206H384", GREEN)):
        parts += [arrow(d, width=5), *key_cap(x + 90, 236, 80, 72, key, 40), *prog6(x + 10, 328, 240, [row], size=26, pad=15), text(x + 130, 430, note + (": left" if key == "o" else ": right"), size=26, bold=True, fill=col[1])]
    write("keys-o-and-p", parts)

    # 3. Rub out one star
    parts = [head("Save, rub out, draw")]
    for k, (a, row, at, mark, col) in enumerate((("1. Save the place", "LET old=x", 15, 15, BLUE), ("2. Rub it out", 'PRINT AT 20,old;" "', None, 15, RED), ("3. Draw it at x", 'PRINT AT 20,x;"*"', 16, 16, GREEN))):
        y = 92 + k * 126
        parts += [text(20, y + 8, a, size=24, bold=True, anchor="start", fill=col[1]), *prog6(20, y + 22, 292, [row], size=22, pad=11), *strip(342, y, range(14, 18), 68, 62, (mark,), col)]
        if at:
            parts.append(text(342 + (at - 14 + .5) * 68, y + 53, "*", size=54, bold=True, mono=True, fill="#ffffff"))
    write("rub-out-one-star", parts + [text(320, 456, "old is 15. After you press p, x is 16.", size=24, bold=True)])

    # 4. Both or either: x is 5 and x is -1, so that the quiz (20 and 31) is still a question
    parts = [head("AND needs both. OR needs one.")]
    for y, word, tests, col in ((70, "AND", ("x>0", "x<30"), PURPLE), (260, "OR", ("x<0", "x>30"), BLUE)):
        parts += [box(20, y, 600, 46, col, rx=6)] + [text(cx, y + 32, s, size=25, bold=True, mono=True) for cx, s in ((90, "x"), (230, tests[0]), (390, tests[1]), (540, word))]
        for k, x in enumerate((5, -1)):
            a, b = (x > 0, x < 30) if word == "AND" else (x < 0, x > 30)
            yes = (a and b) if word == "AND" else (a or b)
            r = y + 46 + k * 56
            parts += [box(20, r, 600, 56, ("#ffffff", "#94a3b8"), rx=4, sw=2), text(90, r + 38, str(x), size=28, bold=True, mono=True)]
            parts += [text(cx, r + 37, "true" if v else "false", size=25, bold=True, fill=(GREEN if v else RED)[1]) for cx, v in ((230, a), (390, b))]
            parts += [box(480, r + 7, 120, 42, GREEN if yes else RED, rx=8), text(540, r + 37, "true" if yes else "false", size=25, bold=True)]
    write("both-or-either", parts + [text(320, 454, "The last column is the answer of the whole test.", size=22, bold=True)])

    # 5. Back to old
    parts = [head("Stop at the edge")]
    for k, (a, b, at, col) in enumerate((("1. The ship is at 30", "old is 30", 30, BLUE), ("2. p makes x 31", "x>30 is true", 31, RED), ("3. LET x=old", "x is 30 again", 30, GREEN))):
        y = 96 + k * 116
        parts += [text(20, y + 22, a, size=25, bold=True, anchor="start", fill=col[1]), text(20, y + 54, b, size=24, anchor="start"), *strip(302, y, range(28, 32), 75, 62, (at,), col)]
        parts += small_ship(302 + (at - 28) * 75 + 13, y + 7) if at == 30 else [text(302 + 3.5 * 75, y + 42, "stop", size=26, bold=True, fill="#fca5a5")]
    write("back-to-old", parts + [text(320, 430, "The big ship of the game is two columns wide,", size=23, bold=True), text(320, 460, "so 30 is the last column for it.", size=23, bold=True)])

    # 6. The laser goes up: 11 rows of 2 rows each, so row 18 is the tenth
    parts = [head("Two rows higher in each turn"), '<rect x="96" y="66" width="190" height="396" rx="4" fill="#000000"/>', *small_ship(171, 418, 5)]
    for k, l in enumerate(range(2, 20, 2)):
        y = 86 + k * 37
        parts += [f'<path d="M191 {y}v26" stroke="{"#22d3ee" if l == 18 else "#0e7490"}" stroke-width="6"{"" if l == 18 else " stroke-dasharray=" + chr(34) + "5 5" + chr(34)}/>', text(84, y + 21, str(l), size=21, bold=True, mono=True, anchor="end", fill=BLUE[1])]
    parts += [text(300, 88 + 8 * 37 + 18, "starts here", size=20, bold=True, anchor="start", fill=GREEN[1]), text(300, 88 + 18, "last row", size=20, bold=True, anchor="start", fill=RED[1])]
    for k, (a, col) in enumerate((("Draw it at row l", BLUE), ("Wait", AMBER), ("Rub it out", RED), ("Take 2 from l", PURPLE))):
        y = 126 + k * 62
        parts += [box(420, y, 200, 44, col, rx=8), text(520, y + 30, a, size=22, bold=True)] + ([arrow(f"M520 {y - 17}V{y - 3}", width=2.5)] if k else [])
    write("laser-goes-up", parts + [arrow("M420 334H396V148H414", width=5), text(464, 440, "l is the row of the laser", size=22, bold=True, fill=BLUE[1])])

    # 7. The life of one laser
    parts = [head("One laser at a time")]
    for x, y, a, b, col in ((30, 76, "l is 0", "No laser", GREY), (390, 76, "l is 18", "The laser starts", GREEN), (390, 280, "l goes down by 2", "The laser goes up", BLUE)):
        parts += [box(x, y, 220, 92, col, rx=12), text(x + 110, y + 40, a, size=25, bold=True), text(x + 110, y + 72, b, size=23)]
    parts += [*key_cap(262, 72, 110, 42, "space", 25), arrow("M254 134H382", width=6), arrow("M500 172V272", width=6), text(488, 230, "next turn", size=22, bold=True, anchor="end"),
              arrow("M386 326H140V176", width=6), text(262, 314, "l gets to 0", size=22, bold=True)]
    write("one-laser-loop", parts + [box(30, 392, 580, 70, AMBER, rx=10), text(320, 420, "While the laser flies, l is not 0,", size=23, bold=True), text(320, 449, "so space does nothing.", size=23, bold=True)])

    # 8. The plan for the project
    parts = [head("Plan: Move and fire")]
    for k, (a, b, col) in enumerate((("1. Keys: move the ship", "lines 20 to 45", BLUE), ("2. Rub out the old ship", "line 50", RED), ("3. Space: fire", "lines 55 to 57", PURPLE), ("4. Move the laser", "lines 58 and 59", AMBER), ("5. Draw ship and laser", "lines 60 and 61", GREEN))):
        y = 62 + k * 74
        parts += [box(44, y, 270, 58, col, rx=10), text(179, y + 26, a, size=21, bold=True), text(179, y + 49, b, size=18)] + ([arrow(f"M179 {y - 15}V{y - 3}", width=2.3)] if k else [])
    parts += [arrow("M44 387H18V91H38", width=5), text(179, 444, "Line 65 waits. Line 70 goes", size=18, bold=True), text(179, 466, "back to line 20.", size=18, bold=True), '<rect x="340" y="62" width="280" height="354" rx="12" fill="#1e293b"/><rect x="350" y="72" width="260" height="334" fill="#000000"/>',
              *small_ship(456, 344), '<path d="M480 196v30" stroke="#ffffff" stroke-width="6"/>', arrow("M480 184V132", color="#94a3b8", width=4), arrow("M446 370H392", color="#94a3b8", width=4), arrow("M514 370H568", color="#94a3b8", width=4),
              *[text(x, 350, s, size=26, bold=True, mono=True, fill="#ffffff") for x, s in ((416, "o"), (544, "p"))], text(480, 446, "Your screen", size=24, bold=True, fill=GREEN[1])]
    write("move-and-fire-plan", parts)


def section_6():
    # 1. An array is a row of boxes
    write("six-boxes-one-name", [
        head("One name, six boxes"), *prog6(210, 66, 220, ["DIM y(6)"], size=30, pad=16), arrow("M320 146V184", width=5), *boxes(35, 200, 95, 90, ("5", "12", "0", "0", "0", "0"), "y", BLUE, (1, 2), size=40),
        text(320, 378, "Every box has the name y and its own number.", size=24, bold=True), text(320, 418, "A new array is full of zeros.", size=23)])

    # 2. The parts of LET y(3)=8
    cw = 33
    parts, k = [head("Which box, and which value?"), '<rect x="110" y="72" width="420" height="92" rx="10" fill="#0b1220"/>'], 0
    for s, col in (("LET ", WORD), ("y", C_TEXT), ("(", C_TEXT), ("3", NUM), (")", C_TEXT), ("=", C_TEXT), ("8", STR)):
        parts.append(f'<text x="{155 + k * cw}" y="137" font-size="55" font-family="Consolas, \'DejaVu Sans Mono\', monospace" fill="{col}" xml:space="preserve" textLength="{len(s) * cw}">{s}</text>')
        k += len(s)
    for cx, tx, a, c in ((303, 206, "name", PURPLE), (369, 369, "index", BLUE), (468, 500, "value", GREEN)):
        parts += [f'<path d="M{cx} 154L{tx} 196" stroke="{c[1]}" stroke-width="4"/>', text(tx, 222, a, size=26, bold=True, fill=c[1])]
    write("parts-of-an-array", parts + [*boxes(35, 262, 95, 80, ("0", "0", "8", "0", "0", "0"), "y", BLUE, (3,), size=38), text(320, 426, "The index says which box.", size=25, bold=True, fill=BLUE[1]), text(320, 460, "The value is what goes in the box.", size=25, bold=True, fill=GREEN[1])])

    # 3. y(i) in a loop
    parts = [head("When i changes, y(i) changes"), *prog6(180, 60, 280, ["60 PRINT y(i)"], size=27, pad=14)]
    for k, v in enumerate(("4", "9", "15")):
        y = 146 + k * 94
        parts += [text(24, y + 46, f"i is {k + 1}", size=26, bold=True, anchor="start", fill=PURPLE[1]), text(142, y + 46, f"y(i) means y({k + 1})", size=24, bold=True, anchor="start"), *boxes(400, y, 72, 66, ("4", "9", "15"), None, BLUE, (k + 1,), size=30)]
    write("index-in-a-loop", parts + [text(320, 456, "One line of code can look in every box.", size=24, bold=True)])

    # 4. Two columns wide
    parts = [head("Why the last column is 30")]
    for x0, cols, at, note, col in ((30, (0, 1, 2, 3), 0, "Column 0 is the first place.", GREEN), (354, (28, 29, 30, 31), 2, "Column 30 is the last place.", BLUE)):
        parts += [f'<rect x="{x0}" y="130" width="256" height="128" fill="#000000"/>', *thing(1, x0 + at * 64, 130, 8)]
        parts += [f'<rect x="{x0 + k * 64}" y="130" width="64" height="128" fill="none" stroke="#94a3b8" stroke-width="2"/>' + text(x0 + k * 64 + 32, 114, str(c), size=25, bold=True, fill=col[1] if k == at else LINE) for k, c in enumerate(cols)]
        parts += [f'<rect x="{x0 + at * 64}" y="130" width="128" height="128" fill="none" stroke="{col[1]}" stroke-width="6"/>', text(x0 + 128, 300, note, size=20, bold=True, fill=col[1])]
    write("two-columns-wide", parts + [text(320, 202, "...", size=34, bold=True), *prog6(150, 336, 340, ["INT (RND*31)"], size=32, pad=16), text(320, 446, "This gives a whole number from 0 to 30.", size=24, bold=True)])

    # 5. A quarter of a row
    parts = [head("Four turns to move down one row"), box(50, 66, 540, 50, GREY, rx=6), text(135, 100, "turn", size=25, bold=True), text(320, 100, "y", size=25, bold=True, mono=True), text(500, 100, "INT y", size=25, bold=True, mono=True)]
    for k, (y, n) in enumerate((("5", "5"), ("5.25", "5"), ("5.5", "5"), ("5.75", "5"), ("6", "6"))):
        c = GREEN if n == "6" else ("#ffffff", "#94a3b8")
        parts += [box(50, 116 + k * 54, 540, 54, c, rx=4, sw=2), text(135, 152 + k * 54, "start" if not k else str(k), size=25), text(320, 152 + k * 54, y, size=27, bold=True, mono=True), text(500, 152 + k * 54, n, size=27, bold=True, mono=True, fill=GREEN[1] if n == "6" else INK)]
    write("quarter-steps", parts + [text(320, 424, "INT y is the row for PRINT AT.", size=25, bold=True), text(320, 458, "It changes only when y gets to the next whole number.", size=22)])

    # 6. Rub out both rows
    parts = [head("Rub out, then draw one row lower")]
    for k, (a, b, col) in enumerate((("1. The old meteor", "at row r", BLUE), ("2. Print spaces", "on two rows", RED), ("3. Draw it again", "at row n", GREEN))):
        x = 34 + k * 208
        parts += [f'<rect x="{x}" y="76" width="156" height="208" fill="#000000"/>']
        if k != 1:
            parts += thing(1, x + 26, 76 + (52 if k == 0 else 104), 6.5)
        else:
            parts += [f'<rect x="{x + 26 + q % 2 * 52}" y="{128 + q // 2 * 52}" width="52" height="52" fill="#000000" stroke="#fca5a5" stroke-width="3" stroke-dasharray="7 5"/>' for q in range(4)]
        parts += [f'<path d="M{x} {76 + q * 52}h156" stroke="#64748b" stroke-width="1.5"/>' for q in range(5)] + [text(x + 78, 316, a, size=21, bold=True, fill=col[1]), text(x + 78, 344, b, size=21, bold=True, fill=col[1])]
    parts += [text(18, 162, "r", size=24, bold=True, mono=True), text(434, 214, "n", size=24, bold=True, mono=True)]
    write("rub-out-both-rows", parts + [*prog6(150, 356, 340, ['PRINT AT r,15;"  "', 'PRINT AT r+1,15;"  "'], size=22, pad=10), text(320, 466, "Two spaces, because the meteor is two columns wide", size=20)])

    # 7. The loop for one meteor
    parts = [head("The loop for one meteor")]
    for x, y, w, h, rows, col in ((40, 62, 300, 56, ("New column, row 0",), PURPLE), (40, 142, 300, 82, ("Old row in r. Add 0.25.", "New row in n."), BLUE), (40, 248, 300, 56, ("Is n the same as r?",), AMBER), (40, 328, 300, 56, ("Rub out the old one",), RED), (40, 408, 300, 56, ("Is n more than 20?",), AMBER), (420, 248, 180, 82, ("Draw at row n,", "then PAUSE 3"), GREEN)):
        parts += [box(x, y, w, h, col, rx=10)] + [text(x + w / 2, y + (h / 2 + 8 if len(rows) == 1 else 34 + k * 30), r, size=22, bold=True) for k, r in enumerate(rows)]
    parts += [arrow(f"M190 {a}V{b}", width=5) for a, b in ((118, 138), (224, 244), (304, 324), (384, 404))]
    parts += [arrow("M340 276H414", width=5), text(376, 264, "yes", size=21, bold=True, fill=GREEN[1]), text(216, 322, "no", size=19, bold=True, fill=RED[1]), arrow("M340 436H510V336", width=5), text(420, 426, "no", size=21, bold=True, fill=RED[1]),
              arrow("M510 248V183H346", width=5), text(560, 214, "next turn", size=21, bold=True), arrow("M40 436H16V90H34", width=5), text(44, 402, "yes", size=19, bold=True, fill=GREEN[1], anchor="start")]
    write("one-meteor-plan", parts)

    # 8. Three arrays
    parts = [head("The same index, the same thing")]
    for k in range(6):
        parts.append(text(207 + k * 74, 98, str(k + 1), size=27, bold=True, fill=BLUE[1] if k == 1 else LINE))
    for j, (name, what, vals) in enumerate((("c", "column", ("4", "12", "27", "0", "19", "8")), ("y", "row", ("9", "5", "14", "2", "17", "11")), ("f", "speed", ("0.2", "0.3", "0.1", "0.4", "0.2", "0.1")))):
        y = 116 + j * 76
        parts += [text(28, y + 44, name, size=34, bold=True, mono=True, anchor="start", fill=PURPLE[1]), text(62, y + 42, what, size=23, anchor="start"), *boxes(170, y, 74, 64, vals, None, BLUE, (2,), size=26)]
    write("three-arrays-one-thing", parts + [f'<rect x="240" y="70" width="82" height="280" rx="10" fill="none" stroke="{BLUE[1]}" stroke-width="5"/>', text(96, 98, "thing", size=24, bold=True, fill=LINE), text(320, 394, "Thing 2 is at column 12, row 5.", size=25, bold=True, fill=BLUE[1]), text(320, 432, "It falls 0.3 of a row in each turn.", size=24)])

    # 9. One loop moves six
    parts = [head("One loop moves all six"), *prog6(30, 66, 270, ["FOR i=1 TO 6"], size=25, pad=14), box(30, 146, 270, 120, GREEN, rx=10), text(165, 184, "Move meteor i:", size=23, bold=True), text(165, 214, "rub it out, add", size=22), text(165, 242, "its speed, draw it", size=22), *prog6(30, 286, 270, ["NEXT i"], size=25, pad=14),
             arrow("M300 318H330V98H308", width=5), box(30, 384, 270, 60, AMBER, rx=10), text(165, 422, "PAUSE 3, then again", size=23, bold=True), arrow("M165 352V378", width=5)]
    for k, r in enumerate((3, 40, 70, 22, 60, 12)):
        x = 364 + (k % 3) * 90
        top = 92 + (k // 3) * 176
        parts += [f'<rect x="{x}" y="{top}" width="76" height="138" fill="#000000"/>', *thing(1, x + 6, top + min(r, 70), 4), text(x + 38, top - 8, f"i is {k + 1}", size=22, bold=True, fill=BLUE[1])]
    write("one-loop-moves-six", parts + [text(490, 446, "Six turns, six meteors", size=23, bold=True)])

    # 10. A text array
    parts = [head("Every text has the same length"), *prog6(210, 60, 220, ["DIM n$(3,9)"], size=27, pad=14)]
    for j, word in enumerate(("METEOR", "ALIEN", "ASTRONAUT")):
        y = 158 + j * 72
        parts.append(text(26, y + 38, f"n$({j + 1})", size=27, bold=True, mono=True, anchor="start", fill=PURPLE[1]))
        for k, ch in enumerate(word.ljust(9)):
            parts += [box(132 + k * 54, y, 54, 54, GREY if ch == " " else BLUE, rx=2, sw=2), text(159 + k * 54, y + 38, ch, size=30, bold=True, mono=True)]
    write("text-array-rows", parts + [text(320, 408, "3 texts with 9 characters each", size=25, bold=True), text(320, 446, "BASIC fills the grey squares with spaces.", size=23)])

    # 11. Four kinds, two arrays
    parts = [head("Four pictures in two arrays"), text(24, 176, "u$", size=34, bold=True, mono=True, anchor="start", fill=BLUE[1]), text(24, 204, "top", size=21, anchor="start"), text(24, 286, "d$", size=34, bold=True, mono=True, anchor="start", fill=GREEN[1]), text(24, 314, "bottom", size=21, anchor="start")]
    for k, (name, col, rows) in enumerate((("meteor", RED[1], s4.METEOR), ("alien", GREEN[1], s4.ALIEN), ("astronaut", AMBER[1], s4.ASTRONAUT), ("ship", BLUE[1], s4.SHIP))):
        x = 112 + k * 132
        parts += [text(x + 56, 92, str(k + 1), size=32, bold=True, mono=True), text(x + 56, 120, name, size=21, bold=True), *grid(x, 138, 7, rows[:16], 2, on=col, line=None), *grid(x, 246, 7, rows[16:], 2, on=col, line=None),
                  f'<rect x="{x - 4}" y="134" width="120" height="64" fill="none" stroke="{BLUE[1]}" stroke-width="3"/>', text(x + 56, 224, f"u$({k + 1})", size=21, bold=True, mono=True, fill=BLUE[1]), f'<rect x="{x - 4}" y="242" width="120" height="64" fill="none" stroke="{GREEN[1]}" stroke-width="3"/>', text(x + 56, 332, f"d$({k + 1})", size=21, bold=True, mono=True, fill=GREEN[1])]
    write("four-kinds-in-two-arrays", parts + [text(320, 392, "The kind k chooses the picture.", size=25, bold=True), text(320, 430, "u$(k) goes on top, and d$(k) goes below it.", size=23)])

    # 12. What t(i) says
    parts = [head("What does t(i) say?"), f'<rect x="20" y="66" width="600" height="284" rx="12" fill="#1e293b"/><rect x="30" y="76" width="580" height="264" fill="#000000"/>']
    for k, (n, name, ink, col) in enumerate((("0", "empty", "", "#e2e8f0"), ("1", "meteor", "INK 2", "#ff6b6b"), ("2", "alien", "INK 4", "#4ade80"), ("3", "astronaut", "INK 6", "#fde047"))):
        x = 102 + k * 145
        parts += [text(x, 126, n, size=46, bold=True, mono=True, fill="#ffffff")] + (thing(k, x - 40, 150, 5) if k else [f'<rect x="{x - 40}" y="150" width="80" height="80" fill="none" stroke="#94a3b8" stroke-width="3" stroke-dasharray="8 6"/>']) + [text(x, 270, name, size=24, bold=True, fill=col), text(x, 308, ink, size=24, bold=True, mono=True, fill=col)]
    write("what-t-says", parts + [text(320, 396, "The colour is 2 times the kind: INK 2*k", size=26, bold=True), text(320, 436, "A new thing can start only in an empty place.", size=23)])

    # 13. The wait
    parts = [head("Wait 14 turns between things"), f'<path d="M40 232H606" stroke="{LINE}" stroke-width="5"/>']
    for k in range(3):
        x = 70 + k * 238
        parts += [f'<rect x="{x - 36}" y="92" width="72" height="72" fill="#000000"/>', *thing(k + 1, x - 32, 96, 4), arrow(f"M{x} 170V208", width=5), f'<circle cx="{x}" cy="232" r="14" fill="{GREEN[1]}"/>', text(x, 280, f"turn {1 + 14 * k}", size=23, bold=True, fill=GREEN[1])]
        if k < 2:
            parts += [f'<circle cx="{x + j * 17}" cy="232" r="5" fill="{LINE}"/>' for j in range(1, 14)] + [text(x + 119, 210, "14, 13 ... 2, 1", size=19, bold=True, fill=AMBER[1]), text(x + 119, 184, "gap", size=22, bold=True, mono=True, fill=AMBER[1])]
    write("wait-between-things", parts + [*prog6(120, 312, 400, ["LET gap=gap-1", "IF gap>0 THEN GO TO 60"], size=24, pad=14), text(320, 446, "A new thing starts only when gap gets to 0.", size=24, bold=True)])

    # 14. The plan for the project
    parts = [head("Plan: Falling sky")]
    for k, (a, b, col) in enumerate((("1. Move the ship", "lines 300 to 330", BLUE), ("2. Move the laser", "lines 340 to 395", PURPLE), ("3. Move the things", "lines 400 to 620", RED), ("4. Draw the ship", "lines 630 to 680", GREEN))):
        y = 66 + k * 92
        parts += [box(44, y, 252, 70, col, rx=10), text(170, y + 31, a, size=22, bold=True), text(170, y + 57, b, size=19)] + ([arrow(f"M170 {y - 22}V{y - 5}", width=5)] if k else [])
    parts += [arrow("M44 377H18V101H38", width=5), text(170, 446, "Line 700 waits. Line 710 goes", size=18, bold=True), text(170, 468, "back to part 1.", size=18, bold=True), '<rect x="322" y="66" width="300" height="350" rx="12" fill="#1e293b"/><rect x="332" y="76" width="280" height="330" fill="#000000"/>',
              *thing(1, 352, 100, 3.5), *thing(2, 526, 134, 3.5), *thing(3, 432, 204, 3.5), *thing(4, 482, 346, 3.5), '<path d="M505 282v28M515 282v28" stroke="#00cdcd" stroke-width="4"/>', text(472, 446, "Your screen", size=24, bold=True, fill=GREEN[1])]
    write("falling-sky-plan", parts)


def beam(x, y, h=28, gap=10):
    """The laser: two light blue lines, h high. x, y: the top of the first line."""
    return f'<path d="M{x} {y}v{h}M{x + gap} {y}v{h}" stroke="#00cdcd" stroke-width="4"/>'


def section_7():
    # 1. The same distance in both directions
    parts = [head("The distance is always 3")]
    for k in range(3, 11):
        x = 40 + (k - 3) * 71
        on = k in (5, 8)
        parts += [box(x, 86, 62, 62, BLUE if on else WHITE_BOX, rx=8), text(x + 31, 128, str(k), size=30, bold=True, fill=BLUE[1] if on else INK)]
    parts += [f'<path d="M{213 + k * 71} 168q35 34 71 0" fill="none" stroke="{GREEN[1]}" stroke-width="5"/>' for k in range(3)] + [text(320, 222, "3 steps from 5 to 8, and 3 steps back", size=23, bold=True, fill=GREEN[1])]
    for y, a, b, col in ((250, "8-5", "3", GREEN), (306, "5-8", "-3", RED)):
        parts += [*prog6(40, y, 200, [a], size=25, pad=8), text(262, y + 34, "gives", size=22, anchor="start"), text(372, y + 36, b, size=32, bold=True, mono=True, fill=col[1], anchor="end")]
    write("same-distance-both-ways", parts + [*prog6(40, 366, 200, ["ABS (8-5)"], size=25, pad=8), *prog6(40, 424, 200, ["ABS (5-8)"], size=25, pad=8), text(262, 432, "both give", size=22, anchor="start"), text(396, 434, "3", size=34, bold=True, mono=True, fill=GREEN[1])])

    # 2. Touch or miss: three places for the ship
    parts = [head("Less than 2 means touch")]
    for k, (d, word, col) in enumerate(((0, "Touch", GREEN), (1, "Touch", GREEN), (2, "Miss", RED))):
        x = 24 + k * 206
        parts += [f'<rect x="{x}" y="100" width="180" height="180" fill="#000000"/>']
        parts += [text(x + 22 + c * 45, 90, str(10 + c), size=22, bold=True, fill=LINE) for c in range(4)] + [f'<path d="M{x + c * 45} 100v180" stroke="#64748b" stroke-width="1.5"/>' for c in range(1, 4)]
        parts += thing(1, x, 102, 5.6) + thing(4, x + d * 45, 190, 5.6)
        parts += [text(x + 90, 316, f"ship at {10 + d}", size=23), text(x + 90, 350, f"h is {d}", size=26, bold=True, mono=True), box(x + 20, 366, 140, 46, col, rx=8), text(x + 90, 398, word, size=25, bold=True)]
    write("touch-or-miss", parts + [text(320, 454, "The meteor is at column 10. h is the distance.", size=23, bold=True)])

    # 3. Two distances
    parts = [head("Two distances: v and h"), '<rect x="30" y="66" width="360" height="330" fill="#000000"/>', *thing(1, 270, 96, 5), beam(98, 286, 44, 22),
             f'<path d="M210 136V310M200 136h20M200 310h20" stroke="#fbbf24" stroke-width="4" fill="none"/>', text(188, 232, "v", size=40, bold=True, mono=True, fill="#fbbf24"),
             f'<path d="M108 356H310M108 346v20M310 346v20" stroke="#4ade80" stroke-width="4" fill="none"/>', text(209, 386, "h", size=34, bold=True, mono=True, fill="#4ade80"),
             text(310, 204, "row n", size=21, bold=True, fill="#ffffff"), text(310, 230, "column c(i)", size=21, bold=True, fill="#ffffff"), text(100, 248, "row l", size=21, bold=True, fill="#ffffff"), text(100, 272, "column lx", size=21, bold=True, fill="#ffffff")]
    for y, a, b, col in ((74, "v = rows", "up and down", AMBER), (184, "h = columns", "side to side", GREEN)):
        parts += [box(408, y, 214, 92, col, rx=10), text(515, y + 40, a, size=25, bold=True), text(515, y + 72, b, size=22)]
    write("two-distances", parts + [text(515, 318, "It is a hit when", size=22), text(515, 350, "both are less", size=25, bold=True), text(515, 382, "than 2.", size=25, bold=True), *prog6(76, 414, 488, ["IF v<2 AND h<2 THEN GO TO 1000"], size=25, pad=10)])

    # 4. The laser jumps over a row
    parts = [head("The laser jumps over row 9")]
    for k, (title, at) in enumerate((("This turn: row 10", 2), ("Next turn: row 8", 0))):
        x = 76 + k * 296
        parts += [text(x + 104, 84, title, size=23, bold=True), f'<rect x="{x}" y="100" width="208" height="260" fill="#000000"/>', *thing(1, x + 24, 152, 6.5), beam(x + 156, 106 + at * 52, 40, 18)]
        parts += [text(x - 12, 134 + r * 52, str(8 + r), size=24, bold=True, anchor="end", fill=BLUE[1] if r == at else LINE) for r in range(5)] + [f'<path d="M{x} {100 + r * 52}h208" stroke="#64748b" stroke-width="1.5"/>' for r in range(6)]
        parts += [text(x + 104, 392, f"ABS ({10 - 2 * k}-9) is 1", size=25, bold=True, mono=True, fill=GREEN[1])]
    write("laser-jumps-over-a-row", parts + [text(320, 432, "l=n is never true, so it would miss.", size=23), text(320, 464, "v<2 is true both times, so it finds the hit.", size=23, bold=True)])

    # 5. After a hit
    parts = [head("Three jobs after a hit")]
    for k, (a, b, col) in enumerate((("1. A hit!", "They touch.", RED), ("2. Rub out", "both of them.", AMBER), ("3. t(i) is 0:", "an empty place.", GREEN))):
        x = 24 + k * 206
        parts += [f'<rect x="{x}" y="70" width="180" height="230" fill="#000000"/>', text(x + 90, 334, a, size=23, bold=True, fill=col[1]), text(x + 90, 364, b, size=22)]
        if k == 0:
            parts += [*thing(1, x + 45, 100, 5.6), beam(x + 80, 196, 42, 20)]
        elif k == 1:
            parts += [f'<rect x="{x + 45 + q % 2 * 45}" y="{100 + q // 2 * 45}" width="45" height="45" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 5"/>' for q, c in enumerate(["#fca5a5"] * 4 + ["#67e8f9"] * 2)]
    write("after-a-hit", parts + [*prog6(40, 388, 250, ["LET l=0"], size=25, pad=12), *prog6(350, 388, 250, ["LET t(i)=0"], size=25, pad=12), text(165, 470, "No laser: fire again", size=20), text(475, 470, "A new thing can start", size=20)])

    # 6. The path of a hit
    parts = [head("Jump away and come back"), box(30, 70, 250, 340, GREY, rx=12), text(155, 104, "The loop", size=24, bold=True), box(50, 120, 210, 70, BLUE, rx=8), text(155, 150, "FOR i=1 TO 6", size=22, bold=True, mono=True), text(155, 178, "move thing i", size=21),
             box(50, 216, 210, 78, AMBER, rx=8), text(155, 248, "line 614", size=22, bold=True, mono=True), text(155, 278, "Is it a hit?", size=22), box(50, 326, 210, 66, BLUE, rx=8), text(155, 354, "line 620", size=22, bold=True, mono=True), text(155, 381, "NEXT i", size=22, bold=True, mono=True), arrow("M155 190V212", width=5), arrow("M155 294V322", width=5), text(174, 316, "no", size=20, bold=True, anchor="start", fill=RED[1]),
             box(380, 96, 236, 96, RED, rx=10), text(498, 132, "from line 1000", size=23, bold=True), text(498, 166, "stop the laser", size=22), box(380, 238, 236, 96, GREEN, rx=10), text(498, 274, "from line 1200", size=23, bold=True), text(498, 308, "empty the place", size=22),
             arrow("M260 255H326V144H374", width=5), text(338, 206, "yes", size=22, bold=True, anchor="start", fill=GREEN[1]), arrow("M498 192V232", width=5), arrow("M498 334V360H266", width=5), text(384, 392, "GO TO 620", size=22, bold=True, mono=True)]
    write("path-of-a-hit", parts + [text(320, 450, "Then the loop looks at the next thing.", size=24, bold=True)])

    # 7. Shoot or catch
    parts = [head("What should you do?"), *[text(x, 86, s, size=22, bold=True) for x, s in ((94, "k"), (322, "The laser hits it"), (526, "The ship gets it"))]]
    for k, (name, shot, catch) in enumerate((("meteor", ("hits + 1", GREEN), ("a crash", RED)), ("alien", ("hits + 1", GREEN), ("a crash", RED)), ("astronaut", ("saved is 0", RED), ("saved + 1", GREEN)))):
        y = 102 + k * 112
        parts += [f'<rect x="20" y="{y}" width="190" height="100" rx="8" fill="#000000"/>', *thing(k + 1, 72, y + 8, 3.6), text(44, y + 46, str(k + 1), size=32, bold=True, mono=True, fill="#ffffff"), text(115, y + 90, name, size=21, bold=True, fill=("#ff6b6b", "#4ade80", "#fde047")[k])]
        for x, (word, col) in ((226, shot), (430, catch)):
            parts += [box(x, y, 192, 100, col, rx=8), text(x + 96, y + 48, word, size=26, bold=True), text(x + 96, y + 80, "good" if col is GREEN else "bad", size=22, fill=col[1], bold=True)]
    write("shoot-or-catch", parts + [text(320, 466, "Shoot meteors and aliens. Catch astronauts.", size=23, bold=True)])

    # 8. The space after the number
    parts = [head("From 10 to 0")]
    for y, title, cells, col in ((72, "Before", "SAVED 10", GREY), (186, "No space: the old 0 stays", "SAVED 00", RED), (300, "With a space: right!", "SAVED 0 ", GREEN)):
        parts.append(text(40, y + 14, title, size=23, bold=True, anchor="start", fill=col[1]))
        for k, ch in enumerate(cells):
            new = y > 100 and (k == 6 or (y == 300 and k == 7))
            parts += [box(40 + k * 70, y + 26, 70, 62, (AMBER if new else GREY if ch == " " else ("#ffffff", "#94a3b8")), rx=2, sw=2), text(75 + k * 70, y + 70, ch, size=36, bold=True, mono=True)]
    write("counter-needs-a-space", parts + [text(320, 414, "The orange squares are the ones you print.", size=22), *prog6(120, 428, 400, ['PRINT AT 0,17;saved;" "'], size=24, pad=6)])

    # 9. Only near the bottom
    parts = [head("Can it touch the ship?")]
    for k, (n, word, col) in enumerate(((18, "Too high", RED), (19, "It can touch", GREEN))):
        x = 72 + k * 300
        parts += [f'<rect x="{x}" y="66" width="220" height="280" fill="#000000"/>', *thing(1, x + 54, 66 + (n - 17) * 56, 7), *thing(4, x + 110, 66 + 3 * 56, 7)]
        parts += [text(x - 10, 102 + r * 56, str(17 + r), size=24, bold=True, anchor="end", fill=GREEN[1] if 17 + r in (n, n + 1) else LINE) for r in range(5)] + [f'<path d="M{x} {66 + r * 56}h220" stroke="#64748b" stroke-width="1.5"/>' for r in range(6)]
        parts += [text(x + 110, 380, f"n is {n}", size=26, bold=True, mono=True), box(x + 10, 394, 200, 42, col, rx=8), text(x + 110, 423, word, size=23, bold=True)]
    write("only-near-the-bottom", parts + [text(320, 466, "The meteor fills rows n and n+1. The ship is on rows 20 and 21.", size=20)])

    # 10. A crash or a catch
    parts = [head("Line 1110 chooses the path"), box(200, 64, 240, 62, AMBER, rx=10), text(320, 103, "Is k less than 3?", size=25, bold=True), arrow("M240 126V170H160V190", width=5), arrow("M400 126V170H480V190", width=5), text(170, 160, "no", size=23, bold=True, fill=RED[1]), text(472, 160, "yes", size=23, bold=True, fill=GREEN[1]),
             box(30, 196, 260, 138, GREEN, rx=10), *thing(3, 44, 210, 3), text(188, 230, "A catch", size=25, bold=True), text(188, 258, "line 1120", size=20), text(160, 292, "saved=saved+1", size=22, bold=True, mono=True), text(160, 322, "GO TO 1200", size=22, bold=True, mono=True),
             box(350, 196, 260, 138, RED, rx=10), *thing(1, 364, 210, 3), text(508, 230, "A crash", size=25, bold=True), text(508, 258, "lines 1140 to 1170", size=20), text(480, 292, "lives=lives-1", size=22, bold=True, mono=True), text(480, 322, "red border", size=22, bold=True),
             arrow("M160 334V372H250V388", width=5), arrow("M480 334V372H390V388", width=5), box(170, 394, 300, 62, BLUE, rx=10), text(320, 433, "Line 1200: empty the place", size=22, bold=True)]
    write("crash-or-catch", parts)

    # 11. Lose a life
    parts = [head("A short red flash")]
    for k, (col, lives, a, b) in enumerate((("#000000", 3, "Before", "BORDER 0"), ("#cd0000", 3, "Crash!", "BORDER 2"), ("#000000", 2, "After", "BORDER 0"))):
        x = 16 + k * 208
        parts += [*tv(x, 74, 192, 176, col, "#000000", 22), text(x + 96, 128, f"LIVES {lives}", size=24, bold=True, mono=True, fill="#ffffff"), *thing(4, x + 72, 164, 3), text(x + 96, 288, a, size=25, bold=True, fill=RED[1] if k == 1 else INK), text(x + 96, 318, b, size=22, bold=True, mono=True)]
        if k == 1:
            parts += thing(1, x + 60, 142, 3)
    write("lose-a-life", parts + [*prog6(190, 338, 260, ["BORDER 2", "PAUSE 10", "BORDER 0"], size=22, pad=8), text(320, 472, "PAUSE 10 is a fifth of a second.", size=22)])

    # 12. Lives or game over
    parts = [head("Any lives left?")]
    for y, s, col in ((66, "A crash: take 1 life", RED), (152, "Show the counters", BLUE), (238, "Is lives more than 0?", AMBER)):
        parts += [box(150, y, 340, 58, col, rx=10), text(320, y + 37, s, size=24, bold=True)]
    parts += [arrow("M320 124V148", width=5), arrow("M320 210V234", width=5), arrow("M220 296V330H160V352", width=5), arrow("M420 296V330H480V352", width=5), text(150, 326, "yes", size=23, bold=True, fill=GREEN[1]), text(490, 326, "no", size=23, bold=True, fill=RED[1]),
              box(30, 358, 260, 92, GREEN, rx=10), text(160, 394, "The game goes on", size=23, bold=True), text(160, 428, "GO TO 620", size=23, bold=True, mono=True), '<rect x="350" y="358" width="260" height="92" rx="10" fill="#000000"/>', text(480, 396, "GAME OVER", size=30, bold=True, mono=True, fill="#ffffff"), text(480, 432, "STOP", size=23, bold=True, mono=True, fill="#fca5a5")]
    write("lives-or-game-over", parts)

    # 13. GAME OVER in the middle
    parts = [head("Where does the text start?"), '<rect x="32" y="104" width="576" height="60" fill="#000000"/>'] + [f'<rect x="{32 + c * 18}" y="104" width="18" height="60" fill="none" stroke="#64748b" stroke-width="1"/>' for c in range(32)]
    parts += [text(32 + (11 + k + .5) * 18, 145, ch, size=27, bold=True, mono=True, fill="#ffffff") for k, ch in enumerate("GAME OVER")]
    parts += [text(41, 94, "0", size=20, bold=True, fill=LINE), text(239, 94, "11", size=24, bold=True, fill=BLUE[1]), text(599, 94, "31", size=20, bold=True, fill=LINE)]
    parts += [f'<path d="M{a} 178v12H{b}v-12" fill="none" stroke="{c[1]}" stroke-width="4"/>' + text((a + b) / 2, 222, s, size=22, bold=True, fill=c[1]) for a, b, s, c in ((34, 228, "11 empty", GREEN), (232, 390, "9 characters", BLUE), (394, 606, "12 empty", GREEN))]
    for y, a, b in ((262, "32-9", "23 columns are free"), (322, "23/2", "11.5 is half of them"), (382, "INT 11.5", "11 is the column")):
        parts += [*prog6(60, y, 190, [a], size=25, pad=8), text(276, y + 35, b, size=25, bold=True, anchor="start")]
    write("game-over-in-the-middle", parts + [text(320, 462, "The space between GAME and OVER counts too.", size=22)])

    # 14. The plan for the project
    parts = [head("Plan: Hit or catch")]
    for k, (a, b, col) in enumerate((("1. Set the counters", "lines 230 to 290", BLUE), ("2. Look for a touch", "lines 611 to 617", AMBER), ("3. A hit", "from line 1000", PURPLE), ("4. Catch or crash", "from line 1100", RED), ("5. Empty the place", "from line 1200", GREEN))):
        y = 62 + k * 80
        parts += [box(24, y, 272, 64, col, rx=10), text(160, y + 28, a, size=22, bold=True), text(160, y + 53, b, size=19)] + ([arrow(f"M160 {y - 16}V{y - 3}", width=4)] if k < 2 and k else [])
    parts += ['<rect x="316" y="62" width="306" height="350" rx="12" fill="#1e293b"/><rect x="326" y="72" width="286" height="330" fill="#000000"/>', *[text(x, 98, s, size=20, bold=True, mono=True, fill="#ffffff") for x, s in ((368, "HITS 7"), (466, "SAVED 2"), (566, "LIVES 3"))],
              *thing(1, 350, 130, 3.5), *thing(2, 530, 160, 3.5), *thing(3, 440, 220, 3.5), *thing(4, 530, 342, 3.5), beam(553, 280)]
    write("hit-or-catch-plan", parts + [text(469, 444, "Your screen", size=24, bold=True, fill=GREEN[1])])


def boom(x, y, cell=3, col="#facc15"):
    """The explosion (picture 5): squares 160, 161 on top and 161, 160 below."""
    a, b = s4.GAME[128:136], s4.GAME[136:144]
    return grid(x, y, cell, a + b + b + a, 2, on=col, off="#000000", line=None)


def section_8():
    # 1. GO SUB and back
    parts = [head("GO SUB goes there, RETURN comes back"), *prog6(24, 76, 300, ['10 PRINT "Meteor"', "20 GO SUB 100", '30 PRINT "Alien"', "40 GO SUB 100", "50 STOP"], size=24, pad=16),
             *prog6(352, 288, 270, ["100 REM Draw a line", '110 PRINT "-----"', "120 RETURN"], size=21, pad=14), text(487, 276, "The subroutine", size=23, bold=True, fill=PURPLE[1])]
    parts += [arrow("M330 136H420V246", width=5, color=BLUE[1]), text(436, 132, "1. go to 100, then", size=20, bold=True, anchor="start", fill=BLUE[1]), text(436, 158, "back to line 30", size=20, bold=True, anchor="start", fill=BLUE[1]),
              arrow("M330 206H380V246", width=5, color=GREEN[1]), text(436, 206, "2. go to 100, then", size=20, bold=True, anchor="start", fill=GREEN[1]), text(436, 232, "back to line 50", size=20, bold=True, anchor="start", fill=GREEN[1])]
    write("go-sub-and-back", parts + [*screen(60, 290, 220, 146, ["Meteor", "-----", "Alien", "-----"], size=19), text(320, 464, "BASIC remembers where each GO SUB was.", size=23, bold=True)])

    # 2. Three places, two jobs
    parts = [head("Three places, two jobs")]
    for k, (a, b, col) in enumerate((("A hit", "line 1050", GREEN), ("A catch", "line 1130", BLUE), ("A crash", "line 1180", RED))):
        y = 82 + k * 112
        parts += [box(24, y, 190, 84, col, rx=10), text(119, y + 38, a, size=25, bold=True), text(119, y + 68, b, size=21)]
        parts += [arrow(f"M218 {y + 34}L370 {130 + k * 14}", width=4, color=col[1]), arrow(f"M218 {y + 50}L370 {286 + k * 14}", width=4, color=col[1])]
    for y, a, b, c in ((94, "GO SUB 1200", "Empty the", "place"), (250, "GO SUB 1240", "Show the", "counters")):
        parts += [box(380, y, 236, 126, PURPLE, rx=10), text(498, y + 38, a, size=25, bold=True, mono=True), text(498, y + 74, b, size=24), text(498, y + 104, c, size=24)]
    write("three-places-two-jobs", parts + [text(320, 454, "Each job is written only once.", size=25, bold=True)])

    # 3. Stop before a subroutine
    parts = [head("Do not fall into the subroutine"), f'<path d="M320 66V430" stroke="#cbd5e1" stroke-width="3"/>']
    for x, title, rows, out, col, note in ((20, "No STOP", ["10 GO SUB 100", "100 REM The job", '110 PRINT "Job"', "120 RETURN"], ["Job", "Job"], RED, "The job runs twice. Then: error!"), (340, "With STOP", ["10 GO SUB 100", "20 STOP", "100 REM The job", '110 PRINT "Job"', "120 RETURN"], ["Job"], GREEN, "The job runs once. Right!")):
        parts += [text(x + 140, 88, title, size=25, bold=True, fill=col[1]), *prog6(x, 104, 280, rows, size=23, pad=14), *screen(x + 50, 312, 180, 100, out, size=22), text(x + 140, 444, note, size=19, bold=True, fill=col[1])]
    write("stop-before-a-subroutine", parts)

    # 4. Points
    parts = [head("How many points?")]
    for k, (kind, a, b, c, col) in enumerate(((1, "Hit a meteor", "10*1", "+10", GREEN), (2, "Hit an alien", "10*2", "+20", GREEN), (3, "Save an astronaut", "50", "+50", GREEN), (3, "Shoot an astronaut", "-50", "-50", RED))):
        y = 66 + k * 98
        parts += [f'<rect x="24" y="{y}" width="86" height="86" rx="8" fill="#000000"/>', *thing(kind, 35, y + 11, 4), text(128, y + 38, a, size=24, bold=True, anchor="start"), text(128, y + 70, b, size=23, mono=True, anchor="start", fill=LINE), box(440, y, 176, 86, col, rx=10), text(528, y + 57, c, size=40, bold=True, mono=True)]
    write("points-for-each-kind", parts + [text(320, 474, "10*k works for kind 1 and kind 2.", size=22, bold=True)])

    # 5. Two paths after a hit
    write("two-paths-after-a-hit", [head("Line 1030 chooses the path"), box(190, 64, 260, 62, AMBER, rx=10), text(320, 103, "Is k equal to 3?", size=25, bold=True), arrow("M240 126V170H160V190", width=5), arrow("M400 126V170H480V190", width=5), text(170, 160, "no", size=23, bold=True, fill=RED[1]), text(472, 160, "yes", size=23, bold=True, fill=GREEN[1]),
          box(24, 196, 272, 142, GREEN, rx=10), text(160, 230, "A good shot", size=25, bold=True), text(160, 260, "line 1040", size=20), text(160, 304, "score=score+10*k", size=22, bold=True, mono=True),
          box(344, 196, 272, 142, RED, rx=10), text(480, 230, "A bad shot", size=25, bold=True), text(480, 258, "lines 1080 to 1090", size=20), text(480, 292, "saved=0", size=22, bold=True, mono=True), text(480, 322, "score=score-50", size=22, bold=True, mono=True),
          arrow("M160 338V372H250V388", width=5), arrow("M480 338V372H390V388", width=5), box(150, 394, 340, 62, BLUE, rx=10), text(320, 433, "Line 1050: the same for both", size=22, bold=True)])

    # 6. Row 0
    parts = [head("Row 0 has 32 columns"), '<rect x="32" y="120" width="576" height="64" fill="#000000"/>']
    row = "SCORE 1250  SAVED 2   LIVES 3   "
    parts += [f'<rect x="{32 + c * 18}" y="120" width="18" height="64" fill="none" stroke="#64748b" stroke-width="1"/>' + (text(32 + (c + .5) * 18, 164, ch, size=26, bold=True, mono=True, fill="#fde047" if ch.isdigit() else "#ffffff") if ch != " " else "") for c, ch in enumerate(row)]
    for c, col in ((0, BLUE), (6, GREEN), (12, BLUE), (18, GREEN), (22, BLUE), (28, GREEN)):
        parts += [f'<path d="M{41 + c * 18} 190v26" stroke="{col[1]}" stroke-width="4"/>', text(41 + c * 18, 244, str(c), size=25, bold=True, fill=col[1])]
    write("score-on-row-0", parts + [text(320, 292, "Blue: where a word starts.  Green: where a number starts.", size=21, bold=True), *prog6(100, 322, 440, ['PRINT AT 0,6;score;" "'], size=26, pad=14), text(320, 424, "The score has room for five digits.", size=23), text(320, 456, "The space rubs out an old digit.", size=23)])

    # 7. Two squares make an explosion
    a, b = s4.GAME[128:136], s4.GAME[136:144]
    parts = [head("Two squares make the whole picture")]
    for y, rows, n in ((80, a, 160), (250, b, 161)):
        parts += [*grid(40, y, 15, rows, 1, on="#b45309"), text(180, y + 54, "square", size=21, anchor="start"), text(180, y + 84, str(n), size=27, bold=True, mono=True, anchor="start")]
    parts += [arrow("M264 226H312", width=6), *grid(334, 80, 18, a + b + b + a, 2, on="#facc15", off="#000000", line="#334155"), '<path d="M478 80v288M334 224h288" stroke="#38bdf8" stroke-width="4"/>']
    write("two-squares-make-an-explosion", parts + [text(478, 402, "top: 160, 161", size=24, bold=True, mono=True), text(478, 434, "bottom: 161, 160", size=24, bold=True, mono=True), text(320, 470, "Each square is used twice.", size=22)])

    # 8. The countdown
    parts = [head("The explosion counts its own turns")]
    for k in range(6):
        x, z = 16 + k * 102, 5 - k
        parts += [f'<rect x="{x}" y="110" width="96" height="120" fill="#000000"/>', *(boom(x + 16, 138, 4) if z else []), text(x + 48, 96, "hit" if k == 0 else f"turn {k}", size=20, bold=True, fill=LINE), box(x + 13, 246, 70, 60, AMBER if z else GREEN, rx=8), text(x + 48, 288, str(z), size=34, bold=True, mono=True)]
    write("explosion-countdown", parts + [text(320, 344, "z(i)", size=27, bold=True, mono=True, fill=AMBER[1]), text(320, 390, "When z(i) is 0, the place is empty.", size=24, bold=True), text(320, 430, "The ship and the other things move on all the time.", size=22)])

    # 9. Sounds
    parts = [head("High notes and low notes")]
    for k, (name, notes, ys, col, word) in enumerate((("Explosion", ("0", "-12"), (180, 290), RED, "down"), ("Catch", ("12",), (110,), GREEN, "one high note"), ("Power-up", ("12", "16"), (150, 90), PURPLE, "up"))):
        x = 24 + k * 206
        parts += [f'<rect x="{x}" y="72" width="180" height="290" rx="8" fill="{GREY[0]}"/>']
        parts += [box(x + (14 if len(notes) > 1 else 51) + j * 78, y, 74, 46, col, rx=6) + text(x + (51 if len(notes) > 1 else 88) + j * 78, y + 33, n, size=26, bold=True, mono=True) for j, (n, y) in enumerate(zip(notes, ys))]
        parts += [text(x + 90, 396, name, size=24, bold=True, fill=col[1]), text(x + 90, 426, word, size=21)]
    write("sounds-high-and-low", parts + [text(320, 466, "Keep each note short: 0.05 seconds or less.", size=22, bold=True)])

    # 10. Three in a row
    parts = [head("Three in a row: a power-up")]
    for k in range(3):
        x = 24 + k * 206
        parts += [f'<rect x="{x}" y="70" width="180" height="130" rx="8" fill="#000000"/>', *thing(3, x + 50, 80, 5), text(x + 90, 188, f"SAVED {k + 1}", size=23, bold=True, mono=True, fill="#ffffff")] + ([arrow(f"M{x + 182} 135H{x + 202}", width=4)] if k < 2 else [])
    parts += [arrow("M526 204V244", width=6), '<rect x="436" y="250" width="180" height="180" rx="8" fill="#000000"/>', *thing(4, 486, 340, 5), '<path d="M496 266v60M516 266v60M536 266v60M556 266v60" stroke="#00cdcd" stroke-width="5"/>',
              *prog6(24, 262, 390, ["LET saved=0", "LET lasers=2"], size=27, pad=18), text(219, 404, "Start the count again,", size=22), text(219, 432, "and give two lasers.", size=22)]
    write("three-in-a-row", parts + [text(320, 470, "A bad shot sets saved back to 0.", size=22, bold=True)])

    # 11. Two lasers side by side
    parts = [head("One laser or two")]
    for k, (w, cols, note) in enumerate(((1, (15, 16), "2 columns"), (2, (14, 15, 16, 17), "4 columns"))):
        x = 24 + k * 308
        parts += [f'<rect x="{x}" y="106" width="288" height="230" fill="#000000"/>'] + [f'<path d="M{x + c * 48} 106v230" stroke="#475569" stroke-width="1.5"/>' for c in range(1, 6)]
        parts += [text(x + 24 + c * 48, 96, str(13 + c), size=22, bold=True, fill=GREEN[1] if 13 + c in cols else LINE) for c in range(6)] + [f'<path d="M{x + 24 + (c - 13) * 48} 124v72" stroke="#22d3ee" stroke-width="9"/>' for c in cols]
        parts += [*thing(4, x + 96, 236, 6), text(x + 144, 374, f"w is {w}", size=27, bold=True, mono=True), text(x + 144, 406, note, size=23)]
    write("two-lasers-side-by-side", parts + [text(320, 452, "The ship is at column 15 both times.", size=23, bold=True)])

    # 12. How far a hit can be
    parts = [head("How far away can a hit be?"), text(120, 110, "distance h", size=23, bold=True)] + [text(270 + k * 100, 112, str(k), size=32, bold=True, mono=True) for k in range(4)]
    for y, w, s in ((136, 1, "one laser"), (250, 2, "two lasers")):
        parts += [text(120, y + 44, s, size=24, bold=True), text(120, y + 76, f"w is {w}", size=24, mono=True)]
        parts += [box(224 + k * 100, y, 92, 98, GREEN if k <= w else RED, rx=8) + text(270 + k * 100, y + 58, "Hit" if k <= w else "Miss", size=26, bold=True) for k in range(4)]
    write("how-far-a-hit-can-be", parts + [*prog6(110, 374, 420, ["IF h<=w THEN GO TO 1000"], size=27, pad=12), text(320, 460, "h<=w means: h is less than w, or the same.", size=22, bold=True)])

    # 13. Flag
    parts = [head("A flag says yes or no")]
    for k, (v, word, col, ship, c) in enumerate((("1", "Yes: shield on", GREEN, "#00ffff", "light blue ship"), ("0", "No: shield off", RED, "#ffffff", "white ship"))):
        x = 30 + k * 300
        top = 92 if k == 0 else 172
        parts += [*var_box(x + 10, 110, 130, 100, "shield", v, col), f'<path d="M{x + 190} 86v164" stroke="{INK}" stroke-width="6"/>', f'<path d="M{x + 193} {top}h66l-16 22l16 22h-66z" fill="{col[1]}"/>', text(x + 140, 288, word, size=25, bold=True, fill=col[1]),
                  f'<rect x="{x + 60}" y="306" width="160" height="104" rx="8" fill="#000000"/>', *grid(x + 100, 318, 5, s4.SHIP, 2, on=ship, off="#000000", line=None), text(x + 140, 444, c, size=23)]
    write("flag-on-or-off", parts)

    # 14. A crash with a shield
    write("crash-with-a-shield", [head("Look at the shield first"), box(180, 64, 280, 62, AMBER, rx=10), text(320, 103, "Is shield equal to 1?", size=25, bold=True), arrow("M240 126V170H160V190", width=5), arrow("M400 126V170H480V190", width=5), text(170, 160, "yes", size=23, bold=True, fill=GREEN[1]), text(472, 160, "no", size=23, bold=True, fill=RED[1]),
          box(24, 196, 272, 142, GREEN, rx=10), text(160, 230, "The shield is gone", size=24, bold=True), text(160, 262, "line 1710", size=20), text(160, 304, "shield=0", size=24, bold=True, mono=True),
          box(344, 196, 272, 142, RED, rx=10), text(480, 230, "You are hit", size=24, bold=True), text(480, 258, "lines 1142 and 1145", size=20), text(480, 292, "lives=lives-1", size=22, bold=True, mono=True), text(480, 322, "lasers=1", size=22, bold=True, mono=True),
          text(160, 374, "You keep your lives", size=22), text(160, 402, "and the double laser.", size=22), text(480, 374, "You lose a life", size=22), text(480, 402, "and the double laser.", size=22), text(320, 456, "The shield works only once.", size=24, bold=True)])

    # 15. Which power-up
    parts = [head("Which power-up do you get?"), box(180, 64, 280, 62, AMBER, rx=10), text(320, 103, "Is lasers equal to 2?", size=25, bold=True), arrow("M240 126V170H160V190", width=5), arrow("M400 126V170H480V190", width=5), text(170, 160, "no", size=23, bold=True, fill=RED[1]), text(472, 160, "yes", size=23, bold=True, fill=GREEN[1])]
    for x, name, row, two, ship in ((24, "DOUBLE LASER", "LET lasers=2", True, "#ffffff"), (344, "SHIELD", "LET shield=1", False, "#00ffff")):
        parts += [f'<rect x="{x}" y="196" width="272" height="180" rx="10" fill="#000000"/>', text(x + 136, 226, name, size=24, bold=True, mono=True, fill="#22d3ee"), *grid(x + 96, 288, 5, s4.SHIP, 2, on=ship, off="#000000", line=None), *([f'<path d="M{x + 106} 240v40M{x + 126} 240v40M{x + 146} 240v40M{x + 166} 240v40" stroke="#00cdcd" stroke-width="5"/>'] if two else []), *prog6(x + 20, 388, 232, [row], size=25, pad=8)]
    write("which-power-up", parts + [text(320, 466, "First the double laser, and then the shield.", size=22, bold=True)])

    # 16. The plan for the project
    parts = [head("Plan: Power up!")]
    for k, (t1, t2, col) in enumerate((("1. Get ready", "lines 230 to 257", BLUE), ("2. Points", "lines 1040 to 1125", GREEN), ("3. Explosions", "lines 1400 and 1900", RED), ("4. Double laser", "from line 1600", PURPLE), ("5. Shield", "lines 1700 and 1800", AMBER))):
        y = 62 + k * 80
        parts += [box(24, y, 272, 64, col, rx=10), text(160, y + 28, t1, size=22, bold=True), text(160, y + 53, t2, size=19)]
    parts += ['<rect x="316" y="62" width="306" height="350" rx="12" fill="#1e293b"/><rect x="326" y="72" width="286" height="330" fill="#000000"/>', *[text(x, 98, s, size=18, bold=True, mono=True, fill="#ffffff") for x, s in ((376, "SCORE 320"), (478, "SAVED 1"), (568, "LIVES 3"))],
              text(332, 122, "DOUBLE LASER", size=18, bold=True, mono=True, fill="#22d3ee", anchor="start"), text(606, 122, "SHIELD", size=18, bold=True, mono=True, fill="#22d3ee", anchor="end"),
              *thing(2, 540, 150, 3.5), *boom(350, 160, 3.5), *thing(3, 440, 230, 3.5), *grid(500, 342, 3.5, s4.SHIP, 2, on="#00ffff", off="#000000", line=None), '<path d="M507 286v28M521 286v28M535 286v28M549 286v28" stroke="#00cdcd" stroke-width="4"/>']
    write("power-up-plan", parts + [text(469, 444, "Your screen", size=24, bold=True, fill=GREEN[1])])


WORD_RE9 = re.compile(WORD_RE6.pattern.replace("GO SUB|", "GO SUB|RESTORE|SAVE|LOAD|DATA|READ|", 1))


def prog9(x, y, w, rows, size=21, pad=14):
    """Like prog6, with the words of Section 9. A line can start with a word: the pictures leave the line numbers out."""
    lines = [[(t, STR if t[0] == '"' else NUM if k == 0 and t.isdigit() else WORD if t[0].isupper() and len(t) > 1 else C_TEXT) for k, t in enumerate(WORD_RE9.findall(r))] for r in rows]
    return code_panel(x, y, w, round(pad * 2 + size * 1.45 * len(rows)), lines, size=size, pad=pad)


def boss(x, y, cell=4, col="#ff00ff"):
    """The boss ship: four squares on top and four below."""
    rows = [int(v) for v in s9.BOSS_ROWS]
    return grid(x, y, cell, rows[:32], 4, on=col, off="#000000", line=None) + grid(x, y + 8 * cell, cell, rows[32:], 4, on=col, off="#000000", line=None)


def ask(q, yes, no, wide=300):
    """A question at the top with a no path on the left and a yes path on the right."""
    return [box(320 - wide / 2, 64, wide, 62, AMBER, rx=10), text(320, 103, q, size=25, bold=True), arrow("M240 126V170H160V190", width=5), arrow("M400 126V170H480V190", width=5),
            text(170, 160, no, size=23, bold=True, fill=RED[1]), text(472, 160, yes, size=23, bold=True, fill=GREEN[1])]


def section_9():
    # 1. The numbers of a wave
    parts = [head("Each wave is bigger and faster")] + [text(x, 92, s, size=23, bold=True, fill=LINE) for x, s in ((110, "wave"), (320, "left (things)"), (530, "fall (speed)"))]
    for k in range(4):
        y = 108 + k * 78
        parts += [box(24, y, 172, 66, BLUE, rx=8), box(216, y, 208, 66, GREEN, rx=8), box(444, y, 172, 66, AMBER, rx=8)] + [text(x, y + 45, s, size=32, bold=True, mono=True) for x, s in ((110, str(k + 1)), (320, str(10 + 2 * k)), (530, ("0.15", "0.2", "0.25", "0.3")[k]))]
    write("wave-numbers", parts + [text(320, 452, "2 more things, and 0.05 faster, in each wave", size=23, bold=True)])

    # 2. When a wave ends
    parts = [head("Is the wave over?")]
    for k, (a, b, s1_, s2_, end) in enumerate(((3, 1, "Things are left,", "and some are in the sky.", False), (3, 0, "Things are left.", "The next one comes soon.", False), (0, 1, "The last things", "are still in the sky.", False), (0, 0, "Nothing is left, and", "the sky is empty.", True))):
        x, y, c = 24 + k % 2 * 302, 62 + k // 2 * 196, GREEN if end else GREY
        parts += [box(x, y, 290, 182, c, rx=10), text(x + 145, y + 42, f"left={a}   sky={b}", size=25, bold=True, mono=True), text(x + 145, y + 80, s1_, size=21), text(x + 145, y + 106, s2_, size=21), text(x + 145, y + 154, "Next wave!" if end else "Go on", size=28, bold=True, fill=c[1])]
    write("when-a-wave-ends", parts + [text(320, 470, "The next wave starts only when left+sky is 0.", size=22, bold=True)])

    # 3. The top speed
    parts = [head("A top speed of 0.8"), f'<path d="M60 74V380H620" fill="none" stroke="{LINE}" stroke-width="4"/>']
    for v in range(1, 19):
        h = 340 * min(.8, .1 + .05 * v)
        parts += [box(68 + (v - 1) * 30, 378 - h, 24, h, AMBER if v >= 14 else BLUE, rx=2, sw=2)] + ([text(80 + (v - 1) * 30, 408, str(v), size=20, bold=True)] if v in (1, 5, 10, 14, 18) else [])
    write("speed-limit", parts + [f'<path d="M60 106H620" stroke="{RED[1]}" stroke-width="3" stroke-dasharray="9 7"/>', text(34, 114, "0.8", size=22, bold=True, fill=RED[1]), text(340, 438, "wave", size=23, bold=True), text(200, 138, "From wave 14 on,", size=22, bold=True), text(200, 166, "the speed is the same.", size=22, bold=True)])

    # 4. RESTORE moves the marker
    parts = [head("RESTORE moves the marker")]
    for y, code_, n, vals, on in ((70, "RESTORE 100", 100, ("meteor", "alien"), True), (262, "RESTORE 110", 110, ("boss", "ship"), False)):
        parts += [*prog9(24, y + 40, 210, [code_], size=26, pad=14), arrow(f"M240 {y + 72}H282", width=5)]
        for j, (m, v) in enumerate(((100, ("meteor", "alien")), (110, ("boss", "ship")))):
            yy, here = y + 24 + j * 66, m == n
            parts += [text(322, yy + 33, str(m), size=24, bold=True, mono=True, fill=GREEN[1] if here else LINE)] + [box(356 + i * 132, yy, 124, 50, GREEN if here and i == 0 else ("#ffffff", LINE), rx=6) + text(418 + i * 132, yy + 33, w, size=22, bold=True, mono=True) for i, w in enumerate(v)]
    write("restore-moves-the-marker", parts + [text(320, 466, "Green: the value that READ takes next", size=23, bold=True, fill=GREEN[1])])

    # 5. The same letters, two pictures
    parts = [head("The same squares hold two pictures")]
    for y, code_, a, b in ((66, "RESTORE 840", "alien", "astronaut"), (264, "RESTORE 3000", "the boss", "")):
        parts += [*prog9(24, y + 52, 220, [code_], size=25, pad=14), arrow(f"M250 {y + 84}H290", width=5), f'<rect x="304" y="{y}" width="312" height="146" rx="8" fill="#000000"/>']
        parts += [*thing(2, 330, y + 26, 6), *thing(3, 490, y + 26, 6), text(378, y + 174, a, size=22, bold=True), text(538, y + 174, b, size=22, bold=True)] if b else [*boss(364, y + 25, 6), text(460, y + 174, a, size=22, bold=True)]
    write("same-letters-two-pictures", parts + [text(320, 472, "Squares 148 to 155, loaded before each wave", size=23, bold=True)])

    # 6. Every third wave
    parts = [head("Is wave/3 a whole number?")]
    for k in range(9):
        x, y, b = 24 + k % 3 * 202, 64 + k // 3 * 118, k % 3 == 2
        parts += [box(x, y, 188, 104, PURPLE if b else GREY, rx=10), text(x + 94, y + 38, f"wave {k + 1}", size=26, bold=True), text(x + 94, y + 82, f"{(k + 1) // 3}: boss!" if b else f"{(k + 1) / 3:.2f}", size=26 if b else 23, bold=b, mono=not b, fill=PURPLE[1] if b else LINE)]
    write("every-third-wave", parts + [text(320, 452, "3/3 is 1, 6/3 is 2 and 9/3 is 3.", size=24, bold=True)])

    # 7. The boss turns round
    parts = [head("The boss turns round at the edges"), '<rect x="24" y="76" width="592" height="118" fill="#000000"/>', *boss(24, 100, 4), *boss(488, 100, 4), arrow("M170 132H290", width=6, color="#fde047"), arrow("M470 132H350", width=6, color="#fde047"),
             text(88, 226, "column 0", size=23, bold=True, fill=BLUE[1]), text(552, 226, "column 28", size=23, bold=True, fill=GREEN[1])]
    for x, row, s, col in ((24, "LET bd=1", "It moves to the right.", BLUE), (344, "LET bd=-1", "It moves to the left.", GREEN)):
        parts += [*prog9(x, 254, 272, [row], size=28, pad=14), text(x + 136, 354, s, size=23, bold=True, fill=col[1])]
    write("boss-turns-round", parts + [text(320, 412, "The boss is 4 columns wide.", size=23), text(320, 442, "At column 28, it fills columns 28 to 31.", size=23)])

    # 8. Hit points
    parts = [head("Four hits to beat the boss"), '<rect x="190" y="64" width="260" height="150" rx="8" fill="#000000"/>', *boss(240, 84, 5), text(320, 200, "BOSS 4", size=24, bold=True, mono=True, fill="#ffffff")]
    for k in range(5):
        x = 28 + k * 124
        parts += [box(x, 268, 88, 88, GREEN if k == 4 else PURPLE, rx=10), text(x + 44, 328, str(4 - k), size=44, bold=True, mono=True)] + ([arrow(f"M{x + 92} 312H{x + 118}", width=5), text(x + 106, 256, "hit", size=20, bold=True, fill=RED[1])] if k < 4 else [])
    write("boss-hit-points", parts + [text(320, 402, "hp", size=28, bold=True, mono=True, fill=PURPLE[1]), text(320, 446, "When hp is 0, the boss is beaten.", size=24, bold=True)])

    # 9. The laser and the boss
    parts = [head("Does the laser touch the boss?"), '<rect x="68" y="92" width="504" height="126" fill="#000000"/>'] + [f'<path d="M{68 + c * 56} 92v126" stroke="#475569" stroke-width="1.5"/>' for c in range(1, 9)]
    parts += [text(96 + c * 56, 84, str(11 + c), size=21, bold=True, fill=PURPLE[1] if 3 <= c <= 6 else LINE) for c in range(9)] + boss(236, 100, 7)
    for y, c, hit in ((240, 12, False), (302, 13, True), (364, 17, True)):
        x = 68 + (c - 11) * 56
        parts += [box(x, y, 112, 46, GREEN if hit else RED, rx=6), text(x + 56, y + 32, "||", size=26, bold=True, mono=True)]
        parts += [text(x + 126 if c < 17 else x - 14, y + 32, f"laser at {c}: " + ("hit" if hit else "miss"), size=23, bold=True, anchor="start" if c < 17 else "end", fill=(GREEN if hit else RED)[1])]
    write("laser-and-boss", parts + [text(320, 452, "One square is enough for a hit.", size=24, bold=True)])

    # 10. What falls next
    parts = [head("What falls next?"), *ask("Is boss equal to 1?", "yes", "no"), box(24, 196, 272, 150, BLUE, rx=10), text(160, 232, "Is anything left?", size=25, bold=True), text(160, 262, "line 442", size=20), text(160, 298, "If yes, a new thing", size=22), text(160, 326, "starts at the top.", size=22),
             box(344, 196, 272, 150, PURPLE, rx=10), text(480, 232, "The boss drops", size=25, bold=True), text(480, 262, "a meteor", size=25, bold=True), text(480, 298, "from line 2500", size=22), text(480, 326, "in row 5", size=22)]
    write("what-falls-next", parts + ['<rect x="60" y="364" width="200" height="84" rx="8" fill="#000000"/>', *thing(1, 76, 382, 3), *thing(2, 136, 382, 3), *thing(3, 196, 382, 3), '<rect x="380" y="364" width="200" height="84" rx="8" fill="#000000"/>', *thing(1, 456, 382, 3), text(320, 474, "This runs only when the wait is over.", size=22, bold=True)])

    # 11. After game over
    parts = [head("After GAME OVER")]
    for k, (a, b, col) in enumerate((("Show GAME OVER and the score", "lines 1290 to 1340", RED), ("Is it a new best score? Save it", "lines 1350 and 1355", AMBER), ("Show the best score", "line 1370", BLUE), ("Wait for fire", "lines 1390 to 1398", PURPLE))):
        y = 62 + k * 92
        parts += [box(24, y, 440, 72, col, rx=10), text(244, y + 32, a, size=23, bold=True), text(244, y + 59, b, size=20)] + ([arrow(f"M244 {y + 74}V{y + 89}", width=4)] if k < 3 else [])
    write("after-game-over", parts + [box(492, 62, 128, 348, GREEN, rx=10), text(556, 206, "Line 160:", size=22, bold=True), text(556, 238, "a new", size=24), text(556, 268, "game", size=24), arrow("M466 374H488", width=5), text(320, 456, "The pictures stay loaded, so the game starts at once.", size=22, bold=True)])

    # 12. SAVE and LOAD
    parts = [head("SAVE today, LOAD tomorrow"), box(200, 168, 240, 150, AMBER, rx=12), text(320, 206, "Your browser", size=24, bold=True), box(232, 224, 176, 74, ("#ffffff", AMBER[1]), rx=6), text(320, 252, '"best"', size=22, bold=True, mono=True), text(320, 284, "850", size=27, bold=True, mono=True)]
    parts += [text(110, 76, "Game 1", size=25, bold=True, fill=BLUE[1]), *var_box(40, 116, 140, 110, "b(1)", "850", BLUE, size=40), arrow("M110 232V350H292V324", width=5, color=BLUE[1]), text(200, 384, "SAVE", size=27, bold=True, mono=True, fill=BLUE[1]),
              text(530, 76, "The next day", size=25, bold=True, fill=GREEN[1]), *var_box(460, 116, 140, 110, "b(1)", "850", GREEN, size=40), arrow("M348 320V350H530V236", width=5, color=GREEN[1]), text(440, 384, "LOAD", size=27, bold=True, mono=True, fill=GREEN[1])]
    write("save-and-load", parts + [text(320, 446, "A variable is lost when you press Run. A saved array is not.", size=21, bold=True)])

    # 13. Is it a new best score?
    parts = [head("Is the score higher than the best?")] + [text(x, 92, s, size=23, bold=True, fill=LINE) for x, s in ((104, "score"), (284, "best"), (500, "What to do"))]
    for k, (a, b, yes) in enumerate((("120", "0", True), ("80", "120", False), ("300", "120", True))):
        y = 108 + k * 104
        parts += [box(24, y, 160, 84, BLUE, rx=8), text(104, y + 56, a, size=38, bold=True, mono=True), text(200, y + 54, ">" if yes else "<", size=34, bold=True, mono=True, anchor="middle"), box(216, y, 136, 84, AMBER, rx=8), text(284, y + 56, b, size=38, bold=True, mono=True), box(384, y, 232, 84, GREEN if yes else GREY, rx=8), text(500, y + 53, "New best: SAVE" if yes else "Do nothing", size=24, bold=True)]
    write("is-it-a-new-best", parts + [text(320, 458, "Save only a score that is higher.", size=24, bold=True)])

    # 14. A test plan
    parts = [head("A test plan")] + [text(x, 88, s, size=23, bold=True, fill=LINE) for x, s in ((122, "Test"), (366, "What should happen"), (566, "OK?"))]
    for k, (a, b, ok, col) in enumerate((("Shoot a meteor", "10 points", "yes", GREEN), ("Shoot an alien", "20 points", "no", RED), ("Hold right", "stops at the edge", "?", GREY), ("Lose 3 lives", "GAME OVER", "?", GREY))):
        y = 102 + k * 82
        parts += [box(24, y, 196, 70, BLUE, rx=8), text(122, y + 43, a, size=22, bold=True), box(232, y, 268, 70, ("#ffffff", LINE), rx=8), text(366, y + 43, b, size=23), box(512, y, 108, 70, col, rx=8), text(566, y + 46, ok, size=28, bold=True)]
    write("test-plan", parts + [text(320, 462, "Write the middle column before you test.", size=23, bold=True)])

    # 15. Test the edges
    parts = [head("Test the edges, not only the middle"), text(320, 88, "The ship may use columns 0 to 30.", size=23)]
    for x, v, ok in ((24, "-1", False), (146, "0", True), (268, "15", True), (390, "30", True), (512, "31", False)):
        parts += [box(x, 130, 104, 104, GREEN if ok else RED, rx=10), text(x + 52, 196, v, size=42, bold=True, mono=True), text(x + 52, 266, "allowed" if ok else "too far", size=21, bold=True, fill=(GREEN if ok else RED)[1])]
    write("test-the-edges", parts + [f'<path d="M34 296H240M400 296H606" stroke="{AMBER[1]}" stroke-width="6"/>', text(137, 332, "edge", size=25, bold=True, fill=AMBER[1]), text(503, 332, "edge", size=25, bold=True, fill=AMBER[1]), *prog9(40, 360, 560, ["IF x<0 OR x>30 THEN LET x=old"], size=27, pad=14), text(320, 456, "Bugs hide at the edges.", size=24, bold=True)])

    # 16. Find, fix, test
    parts = [head("One bug at a time")]
    for x, y, a, b, col in ((40, 80, "1. Test", "Play one part.", BLUE), (360, 80, "2. Look", "What is wrong?", AMBER), (360, 292, "3. Find", "Which line does it?", PURPLE), (40, 292, "4. Fix", "Change one thing.", GREEN)):
        parts += [box(x, y, 240, 112, col, rx=12), text(x + 120, y + 46, a, size=29, bold=True), text(x + 120, y + 84, b, size=22)]
    write("find-fix-test", parts + [arrow("M284 136H352", width=6), arrow("M480 196V284", width=6), arrow("M356 348H288", width=6), arrow("M160 288V200", width=6), text(320, 456, "After each fix, test again.", size=24, bold=True)])

    # 17. Numbers to change
    parts = [head("Six numbers to play with")]
    for k, (n, a, b, col) in enumerate(((250, "lives", "3", GREEN), (630, "ship colour", "7", BLUE), (1125, "points for a catch", "50", AMBER), (2020, "things in a wave", "8", PURPLE), (2030, "speed step", "0.05", RED), (2262, "boss hit points", "3", PURPLE))):
        y = 60 + k * 64
        parts += [text(76, y + 37, str(n), size=26, bold=True, mono=True, fill=LINE), box(136, y, 300, 54, col, rx=8), text(286, y + 36, a, size=24, bold=True), box(456, y, 150, 54, ("#ffffff", col[1]), rx=8), text(531, y + 38, b, size=28, bold=True, mono=True)]
    write("numbers-to-change", parts + [text(320, 468, "Change one, play, and then decide.", size=23, bold=True)])

    # 18. The map of the game
    parts = [head("The map of your game")]
    for k, (a, b, col) in enumerate((("10 to 159", "Load the pictures", GREY), ("160 to 295", "Start a new game", BLUE), ("300 to 710", "The game loop", GREEN), ("800 to 975", "DATA: five pictures", GREY), ("1000 to 1940", "Hits, catches, power-ups, the end", RED), ("2000 to 2780", "Waves, boss, best score", PURPLE), ("3000 to 3075", "DATA: the boss", GREY), ("4000 to 4120", "The title screen", AMBER))):
        y = 60 + k * 50
        parts += [text(24, y + 29, a, size=22, bold=True, mono=True, anchor="start", fill=LINE), box(212, y, 404, 42, col, rx=8), text(414, y + 29, b, size=22, bold=True)]
    write("game-map", parts)


if __name__ == "__main__":
    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6()
    section_7()
    section_8()
    section_9()
