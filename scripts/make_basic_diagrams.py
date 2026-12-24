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


if __name__ == "__main__":
    section_1()
    section_2()
