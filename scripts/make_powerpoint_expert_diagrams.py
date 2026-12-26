"""Draws the SVG diagrams for PowerPoint Expert into images/powerpoint-expert/. Run: python3 scripts/make_powerpoint_expert_diagrams.py
The drawing functions and the look are those of scripts/make_powerpoint_advanced_diagrams.py. Each section is a function. New file names only."""
import json
import re
import subprocess
from pathlib import Path

import make_powerpoint_advanced_diagrams as D
from make_powerpoint_advanced_diagrams import AMBER, BLUE, COLS, GREEN, INK, LINE, PP, RED, arrow, box, cards, circle, cover, dash, head, left, lines, pair, path, person, rect, slide, text, write  # noqa: F401

D.OUT = D.OUT.parent / "powerpoint-expert"
D.OUT.mkdir(parents=True, exist_ok=True)
ALT = D.ALT = {}


def cup(x, y, s=1, col="#b45309"):   # the coffee cup of Thimble Hill
    return f'<g transform="translate({x} {y}) scale({s})">' + path("M0 0H60L52 46H8Z", col, LINE, 3) + path("M58 8C82 6 80 36 54 34", "none", LINE, 4) + path("M18 -8C10 -18 26 -24 18 -34M38 -8C30 -18 46 -24 38 -34", "none", "#64748b", 3) + "</g>"


def table(x, y, widths, rows, h=40, size=18, head_fill="#1e3a5f"):   # a small table; the first row is the header
    p = []
    for r, row in enumerate(rows):
        cx = x
        for w, t in zip(widths, row):
            p += [rect(cx, y + r * h, w, h, head_fill if not r else "#ffffff", LINE, 1.5, 0), left(cx + 10, y + r * h + h / 2 + 6, t, size, bold=not r, fill="#ffffff" if not r else INK)]
            cx += w
    return p


def section_1():
    cover("section-1-the-brief-and-the-story", "A note with four questions on the left becomes a slide on the right with a cup of coffee and the title Open at 6:30", [
        rect(24, 40, 170, 240, "#fef3c7"), text(109, 78, "The brief", size=24, bold=True), *lines(44, 122, ["\u2713 Who?", "\u2713 Why?", "\u2713 What?", "\u2713 When?"], 23, 40), arrow("M206 160H262", width=6),
        *slide(276, 74, 184, 134, "", True), text(368, 108, "Open at 6:30", size=22, bold=True), cup(338, 148, 0.95), text(368, 250, "The slides", size=22, bold=True)])
    p = [head("The five steps of a professional")]
    for k, (a, b) in enumerate([("Brief", "what is needed, and for whom"), ("Story", "the main point and its reasons"), ("Design", "the look of the company"), ("Check", "facts, words, access for everyone"), ("Deliver", "in the room, online or as a file")]):
        y = 60 + k * 84
        p += [box(40, y, 560, 52, COLS[k % 4]), left(64, y + 35, f"{k + 1}. {a}", 25, bold=True), left(220, y + 34, b, 21)] + ([arrow(f"M320 {y + 53}V{y + 80}", width=4)] if k < 4 else [])
    write("five-steps-of-a-professional", "The five steps of a professional, from top to bottom. 1 Brief: what is needed, and for whom. 2 Story: the main point and its reasons. 3 Design: the look of the company. 4 Check: facts, words, access for everyone. 5 Deliver: in the room, online or as a file", p)
    p = [head("Six questions for a clear brief")]
    for k, (a, b) in enumerate([("Who", "will watch or read it?"), ("What", "must they decide or do?"), ("Why", "does it matter now?"), ("How long", "is the talk?"), ("When", "must it be ready?"), ("Who says yes", "to the final version?")]):
        x, y = 20 + k % 2 * 306, 62 + k // 2 * 134
        p += [box(x, y, 294, 120, COLS[k % 4]), text(x + 147, y + 50, a, size=26, bold=True), text(x + 147, y + 86, b, size=20)]
    write("six-questions-for-a-brief", "Six questions for a clear brief. Who will watch or read it? What must they decide or do? Why does it matter now? How long is the talk? When must it be ready? Who says yes to the final version?", p)
    p = [head("Answer first: the pyramid"), box(150, 58, 340, 76, AMBER), *lines(320, 90, ["Main point", "Open Station Road at 6:30"], 20, 27, "middle", bold=True)]
    for k, (a, b, c, d) in enumerate([("People", "want it", "45 come before", "7:30 each day"), ("It earns", "money", "400 in sales,", "120 in costs"), ("It is", "easy", "Two people want", "the early shift")]):
        x = 16 + k * 206
        p += [arrow(f"M{250 + k * 70} 138L{x + 98} 182", width=4), box(x, 188, 196, 92, BLUE), *lines(x + 98, 224, [a, b], 22, 30, "middle", bold=True), arrow(f"M{x + 98} 284V316", width=4), box(x, 322, 196, 92, GREEN), *lines(x + 98, 362, [c, d], 20, 28, "middle")]
    write("answer-first-pyramid", "A pyramid with three levels. At the top is the main point: open Station Road at 6:30. Under it are three reasons: people want it, it earns money, it is easy. Under each reason is a fact: 45 people come before 7:30 each day; 400 in sales and 120 in costs; two people want the early shift", p + [text(320, 454, "Top: the answer. Middle: reasons. Bottom: facts.", size=20, bold=True)])
    rows = [("Background", "45 people wait each morning"), ("Money", "Opening early earns 280 a week"), ("Staff", "Two people want the early shift")]
    pair("titles-that-tell-the-story", "Two lists of slide titles. Topic titles: Background, Money, Staff. You learn nothing. Action titles: 45 people wait each morning, Opening early earns 280 a week, Two people want the early shift. You know the story", "Read only the titles",
         ("Topic titles", ["You know the topics,", "but not the points"], lambda x, y: [q for k, r in enumerate(rows) for q in (rect(x, y + k * 58, 260, 50), text(x + 130, y + 32 + k * 58, r[0], size=22, bold=True))]),
         ("Action titles", ["You know the whole", "story"], lambda x, y: [q for k, (a, b) in enumerate([("45 people wait", "each morning"), ("Opening early", "earns 280 a week"), ("Two people want", "the early shift")]) for q in (rect(x, y + k * 58, 260, 50), *lines(x + 130, y + 21 + k * 58, [a, b], 18, 20, "middle", bold=True))]))
    pair("talk-or-document", "The same slide in two versions. For a talk: the title and three words, 45 people wait. For reading: the title and full sentences: Every day 45 people come before 7:30. They find a closed door and go to another cafe", "One topic, two files",
         ("For a talk", ["You explain it", "Few words, big text"], lambda x, y: [*slide(x, y, 260, 160, "They wait outside", True, 22), text(x + 130, y + 112, "45 a day", size=40, bold=True)]),
         ("For reading", ["Nobody explains it", "Full sentences"], lambda x, y: [*slide(x, y, 260, 160, "They wait outside", True, 22), *lines(x + 14, y + 62, ["Every day 45 people come", "before 7:30. They find a", "closed door and go to", "another caf\u00e9."], 19, 25)]))
    p = [head("The one-page summary"), rect(20, 58, 600, 400, "#ffffff", PP, 4), text(320, 96, "We should open Station Road at 6:30", size=24, bold=True)]
    for k, (a, b) in enumerate([("What is happening", "45 people a day find a closed door"), ("Why it matters", "We lose about 280 a week"), ("What to do", "Open one hour earlier from 1 March")]):
        p += [box(40, 114 + k * 62, 560, 54, COLS[k]), left(56, 148 + k * 62, a, 20, bold=True), left(252, 148 + k * 62, b, 20)]
    p += table(40, 312, [280, 140, 140], [["Next step", "Who", "By when"], ["Change the rota", "Rosa", "15 February"], ["Tell customers", "Emil", "22 February"]], 44, 20)
    write("one-page-summary", "A summary slide with the title We should open Station Road at 6:30. What is happening: 45 people a day find a closed door. Why it matters: we lose about 280 a week. What to do: open one hour earlier from 1 March. Then a table of next steps, each with a name and a date: change the rota, Rosa, 15 February; tell customers, Emil, 22 February", p)

BEAN, LEAF, CREAM, FOAM = "#5b3216", "#1f6b4a", "#fff6e5", "#d9a066"


def logo(x, y, s=1, col=BEAN, col2=LEAF, back=CREAM, sx=1):   # the logo of Thimble Hill, as piece("thlogo") in js/powerpoint-expert.js
    return (f'<g transform="translate({x} {y}) scale({s * sx} {s})"><circle cx="50" cy="50" r="46" fill="{back}" stroke="{col}" stroke-width="5"/><path d="M24 42H66L61 74H29Z" fill="{col}"/><path d="M65 47C82 45 82 66 62 66" fill="none" stroke="{col}" stroke-width="5"/>'
            f'<path d="M14 84C32 70 62 70 86 84" fill="none" stroke="{col2}" stroke-width="6"/><path d="M38 34C32 26 44 24 38 15M53 34C47 26 59 24 53 15" fill="none" stroke="{col2}" stroke-width="4"/></g>')


def lock(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(0, 16, 36, 28, "#fde68a", INK, 3, 4) + path("M8 16V10A10 10 0 0 1 28 10V16", "none", INK, 4) + "</g>"


def section_2():
    cover("section-2-a-brand-template", "A brand guide with a logo and three colours becomes a slide with the same logo and colours", [
        rect(20, 40, 180, 250, "#ffffff"), text(110, 72, "Brand guide", size=22, bold=True), logo(60, 84, 1), *[q for k, c in enumerate((BEAN, LEAF, FOAM)) for q in (rect(38 + k * 50, 206, 44, 44, c, INK, 2, 3),)], text(110, 278, "Aa  Georgia", size=19), arrow("M210 160H262", width=6),
        *slide(272, 74, 190, 134, "", True), text(346, 116, "Our coffee", size=23, bold=True, fill=BEAN), logo(412, 80, 0.44), rect(290, 140, 72, 46, LEAF, LEAF), rect(372, 140, 72, 46, LEAF, LEAF), text(367, 250, "On brand", size=22, bold=True)])
    p = [head("The brand guide of Thimble Hill")]
    p += [box(20, 58, 292, 190, BLUE), text(166, 88, "Logo", size=22, bold=True), logo(40, 104, 1.2), *lines(172, 136, ["4 x 4 cm", "top right", "never stretched"], 19, 27)]
    p += [box(328, 58, 292, 190, GREEN), text(474, 88, "Colours", size=22, bold=True), *[q for k, (n, c, u) in enumerate([("Bean", BEAN, "titles"), ("Leaf", LEAF, "shapes"), ("Foam", FOAM, "never text")]) for q in (rect(346, 104 + k * 46, 40, 36, c, INK, 2, 3), left(400, 129 + k * 46, n, 20, bold=True), left(464, 129 + k * 46, u, 19))]]
    p += [box(20, 262, 292, 190, AMBER), text(166, 292, "Fonts", size=22, bold=True), f'<text x="42" y="336" font-size="30" font-family="Georgia, serif" font-weight="bold" fill="{INK}">Georgia</text>', left(180, 334, "titles", 20), left(42, 378, "Arial", 28), left(180, 376, "text", 20), left(42, 420, "18 pt or bigger", 20)]
    p += [box(328, 262, 292, 190, RED), text(474, 292, "Voice", size=22, bold=True), *lines(346, 330, ["Friendly and short.", "We say \u201ccoffee\u201d, not", "\u201chot beverage\u201d.", "No CAPITALS."], 20, 30)]
    write("the-brand-guide", "The brand guide of Thimble Hill. Logo: 4 by 4 cm, top right, never stretch it. Colours: Bean for titles, Leaf for shapes, Foam never for text. Fonts: Georgia for titles, Arial for text, 18 pt or bigger. Voice: friendly and short. We say coffee, not hot beverage. No capitals", p)
    p = [head("Can everybody read it?")]
    for k, (n, c, r, ok) in enumerate([("Bean on white", BEAN, "10.9 : 1", True), ("Leaf on white", LEAF, "6.4 : 1", True), ("Foam on white", FOAM, "2.2 : 1", False)]):
        y = 62 + k * 112
        p += [rect(24, y, 330, 98), text(189, y + 60, "Fresh coffee", size=34, bold=True, fill=c), left(376, y + 42, n, 21, bold=True), left(376, y + 74, r, 21), text(560, y + 64, "\u2713" if ok else "\u2717", size=44, bold=True, fill="#166534" if ok else "#b91c1c")]
    write("contrast-ratio", "Three colours on white. Bean on white: 10.9 to 1, passes. Leaf on white: 6.4 to 1, passes. Foam on white: 2.2 to 1, does not pass. Normal text needs 4.5 to 1, big text needs 3 to 1", p + [box(24, 402, 592, 62, AMBER), text(320, 440, "Normal text: 4.5 : 1 or more. Big text: 3 : 1 or more.", size=21, bold=True)])
    pair("a-missing-font", "The same slide on two computers. On your computer the title has the special font and fits on one line. On the other computer the font is missing, another font takes its place, and the title is too long for the slide", "The font is not there",
         ("Your computer", ["The font is installed,", "so the title fits"], lambda x, y: [*slide(x, y, 260, 160, "", True), f'<text x="{x + 130}" y="{y + 84}" font-size="30" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" fill="{BEAN}">Fresh coffee</text>']),
         ("Another computer", ["PowerPoint takes a", "different font, and the", "words need more space"], lambda x, y: [*slide(x, y, 260, 160, "", True), *lines(x + 130, y + 76, ["Fresh cof-", "fee"], 40, 46, "middle", bold=True)]), "Use fonts that everybody has, or embed them")
    p = [head("Two ways to keep a logo safe"), box(20, 58, 292, 396, BLUE), box(328, 58, 292, 396, GREEN), text(166, 92, "On the slide master", size=22, bold=True), text(474, 92, "Lock on the slide", size=22, bold=True)]
    p += [*slide(40, 112, 252, 142), logo(236, 118, 0.5), *slide(60, 270, 100, 56), logo(136, 273, 0.2), *slide(176, 270, 100, 56), logo(252, 273, 0.2), *lines(166, 360, ["It is on every slide.", "Nobody can click it", "on a normal slide."], 20, 28, "middle")]
    p += [*slide(348, 112, 252, 142, "", True), logo(544, 118, 0.5), lock(500, 122, 0.9), *lines(474, 300, ["It is on this slide only.", "You can select it, but", "not move or delete it.", "Anybody can unlock it."], 20, 28, "middle")]
    write("two-ways-to-keep-a-logo-safe", "Two ways to keep a logo safe. On the slide master: it is on every slide, and nobody can click it on a normal slide. Lock on the slide: it is on this slide only; you can select it, but not move or delete it; anybody can unlock it", p)
    pair("prompt-text", "The same empty layout twice. On the left the boxes say Click to add title and Click to add text. On the right they say: What do we see? One short sentence, and: Say who, where and when", "Prompt text explains the layout",
         ("Usual words", ["You know where to type,", "but not what to write"], lambda x, y: [*slide(x, y, 260, 170), *dash(x + 12, y + 12, 236, 42, "Click to add title", 19), *dash(x + 12, y + 64, 112, 94, "Picture", 18), *dash(x + 136, y + 64, 112, 94, "Add text", 18)]),
         ("Your own words", ["The layout tells you", "what belongs in each box"], lambda x, y: [*slide(x, y, 260, 170, "", True), *dash(x + 12, y + 12, 236, 42, "What do we see?", 20), *dash(x + 12, y + 64, 112, 94, "Picture", 18), *dash(x + 136, y + 64, 112, 94, "", 18), *lines(x + 192, y + 100, ["Who, where", "and when?"], 18, 24, "middle")]))
    p = [head("The guide is inside the template")]
    y = 62
    for k, (n, col, sl, w) in enumerate([("How to use this file", BLUE, ["Do and do not", "Colours and fonts"], "Read it, then delete it"), ("Slides to copy", GREEN, ["Title", "Photo", "Numbers"], "Duplicate what you need"), ("Your slides", AMBER, ["Start here"], "Your own work")]):
        p += [box(20, y, 600, 118, col), left(40, y + 32, n, 22, bold=True), left(300, y + 32, w, 20)] + [q for i, t in enumerate(sl) for q in (rect(40 + i * 190, y + 46, 178, 58), text(129 + i * 190, y + 82, t, size=19))]
        y += 132
    write("the-guide-inside-the-template", "A template with three sections. How to use this file: the slides Do and do not, and Colours and fonts. Read it, then delete it. Slides to copy: Title, Photo and Numbers. Duplicate what you need. Your slides: Start here. Your own work", p)
    p = [head("Repair a file in five steps")]
    for k, (a, b) in enumerate([("Theme", "give the file the fonts and colours"), ("Reset", "Home > Reset takes away old formats"), ("Fonts", "Replace Fonts for the rest"), ("Logo", "one logo, right size, right place"), ("Look", "compare each slide with the guide")]):
        y = 60 + k * 84
        p += [box(40, y, 560, 52, COLS[k % 4]), left(64, y + 35, f"{k + 1}. {a}", 25, bold=True), left(200, y + 34, b, 21)] + ([arrow(f"M320 {y + 53}V{y + 80}", width=4)] if k < 4 else [])
    write("repair-in-five-steps", "Repair a file in five steps. 1 Theme: give the file the fonts and colours. 2 Reset: Home, Reset takes away old formats. 3 Fonts: Replace Fonts for the rest. 4 Logo: one logo, right size, right place. 5 Look: compare each slide with the guide", p)


def js_art():   # the photos and icons of js/powerpoint-expert.js, so that the diagrams show the same ones
    code = 'const M=require("./js/powerpoint-expert.js").exp,o={p:{},i:{},u:{}};for(const k in M.PHOTO){o.p[k]=M.photoArt(k);if(Array.isArray(M.PHOTO[k][1]))o.u[k]=M.PHOTO[k][1].map(q=>[q[0],q[2],q[3],q[4]])}for(const k in M.ICONS)o.i[k]=M.ICONS[k][1];console.log(JSON.stringify(o))'
    return json.loads(subprocess.run(["node", "-e", code], cwd=Path(__file__).parent.parent, capture_output=True, text=True, check=True).stdout)


ART = js_art()
TEAL = "#1f6b4a"


def photo(k, x, y, s, skip=()):   # skip: parts that are gone
    inner = ART["p"][k] if not skip else "".join(q[1] for q in ART["u"][k] if q[0] not in skip)
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def icon(k, x, y, s=2, col=TEAL, w=1.4, solid=False):
    import re as r
    body = r.sub(r' class="(f|d|w)"', lambda m: {"f": f' fill="{col}"', "d": ' stroke="#ffffff"', "w": f' fill="{col}" stroke="#ffffff"'}[m[1]] if solid else (' fill="#ffffff"' if m[1] == "w" else ""), ART["i"][k])
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round">{body}</g>'


def section_3():
    sq, ci = lambda x, y, f=TEAL: f'<path d="M{x} {y}h70v70h-70Z" fill="{f}"/>', lambda x, y, f=TEAL: f'<circle cx="{x + 70}" cy="{y + 70}" r="36" fill="{f}"/>'

    def op(k, x, y):   # a square and a circle after one of the five commands
        i = f"m3{k}{x}{y}".replace(".", "_")
        big = f'<path d="M{x - 9} {y - 9}h200v200h-200Z" fill="#fff"/>'
        if k == "union":
            return sq(x, y) + ci(x, y)
        if k == "subtract":
            return f'<mask id="{i}">{big}{ci(x, y, "#000")}</mask><g mask="url(#{i})">{sq(x, y)}</g>'
        if k == "intersect":
            return f'<mask id="{i}">{ci(x, y, "#fff")}</mask><g mask="url(#{i})">{sq(x, y)}</g>'
        if k == "other":
            return f'<mask id="{i}">{big}{sq(x, y, "#000")}</mask><g mask="url(#{i})">{ci(x, y)}</g>'
        return op("subtract", x, y) + op("other", x, y)

    def two(x, y):
        return sq(x, y, "#93c5fd") + ci(x, y, "#fcd34d") + f'<path d="M{x} {y}h70v70h-70Z" fill="none" stroke="{INK}" stroke-width="2"/><circle cx="{x + 70}" cy="{y + 70}" r="36" fill="none" stroke="{INK}" stroke-width="2"/>'
    cover("section-3-draw-your-own-graphics", "A square and a circle become a new shape, and there is a row of icons in the same style", [two(50, 40), text(100, 180, "Two shapes", size=20), arrow("M185 95H255", width=6), op("subtract", 300, 40), text(350, 180, "One new shape", size=20), *[icon(k, 60 + n * 100, 220, 3) for n, k in enumerate(("cup", "van", "shop", "clock"))]])
    p = [head("Merge Shapes: join and cut"), two(40, 70), *lines(180, 106, ["First shape: the square", "Second shape: the circle"], 21, 32)]
    for k, (a, t, rows) in enumerate([("union", "Union", ["one shape", "from both"]), ("combine", "Combine", ["a hole where", "they overlap"]), ("subtract", "Subtract", ["the second is cut", "out of the first"])]):
        x = 16 + k * 206
        p += [box(x, 206, 196, 256, COLS[k]), text(x + 98, 240, t, size=23, bold=True), op(a, x + 44, 260), *lines(x + 98, 408, rows, 20, 27, "middle")]
    write("union-combine-subtract", "A square and a circle overlap. Union: one shape from both. Combine: a hole where they overlap. Subtract: the second shape is cut out of the first", p)
    p = [head("Merge Shapes: keep and split"), two(40, 70), *lines(180, 106, ["First shape: the square", "Second shape: the circle"], 21, 32)]
    x, y = 60, 262
    p += [box(16, 206, 298, 256, BLUE), text(165, 240, "Intersect", size=23, bold=True), op("intersect", 112, y), *lines(165, 408, ["Only the part where they", "overlap stays"], 20, 27, "middle"), box(326, 206, 298, 256, GREEN), text(475, 240, "Fragment", size=23, bold=True), op("subtract", 392, y - 6), op("intersect", 404, y + 4), op("other", 418, y + 16), *lines(475, 408, ["Three pieces. You can move", "or delete each one"], 20, 27, "middle")]
    write("intersect-and-fragment", "A square and a circle overlap. Intersect: only the part where they overlap stays. Fragment: three pieces, and you can move or delete each one", p)
    big = lambda x, y, s, f, more="": f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-weight="900" font-size="{s}" fill="{f}" text-anchor="middle" {more}>CAFE</text>'
    p = [head("A picture inside letters"), box(20, 58, 190, 190, BLUE), text(115, 90, "1. Picture", size=21, bold=True), photo("beanphoto", 40, 116, 1.25), text(230, 170, "+", size=40, bold=True), box(250, 58, 190, 190, AMBER), text(345, 90, "2. Big letters", size=21, bold=True), big(345, 190, 64, INK), *lines(460, 130, ["Select the", "picture first,", "then the text."], 20, 28)]
    p += [arrow("M320 256V292", width=6), left(340, 284, "Intersect", 21, bold=True), box(20, 304, 600, 158, GREEN), f'<mask id="m3cafe">{big(320, 436, 150, "#fff", "textLength=&quot;480&quot;".replace("&quot;", chr(34)))}</mask><g mask="url(#m3cafe)">{photo("beanphoto", 60, 300, 4.4)}</g>']
    write("a-picture-inside-letters", "Select the picture of coffee beans first, then the big letters CAFE. Intersect gives the word CAFE filled with coffee beans", p)
    pt = lambda x, y, on=False: f'<rect x="{x - 8}" y="{y - 8}" width="16" height="16" fill="{"#fde047" if on else INK}" stroke="{INK}" stroke-width="2"/>'
    pair("edit-points", "A rectangle has four corner points. When you move the point at the top right down, you get a new shape. A smooth point makes a curve", "Edit Points: every corner can move",
         ("Move a point", ["Drag the point.", "The lines follow."], lambda x, y: [path(f"M{x + 40} {y + 30}H{x + 220}V{y + 150}H{x + 40}Z", "none", "#64748b", 2, 'stroke-dasharray="6 6"'), path(f"M{x + 40} {y + 30}L{x + 220} {y + 90}V{y + 150}H{x + 40}Z", "#93c5fd"), arrow(f"M{x + 220} {y + 34}V{y + 74}", width=4), pt(x + 40, y + 30), pt(x + 220, y + 90, True), pt(x + 220, y + 150), pt(x + 40, y + 150)]),
         ("Make it smooth", ["A smooth point", "makes a curve."], lambda x, y: [path(f"M{x + 40} {y + 150}C{x + 40} {y + 60} {x + 80} {y + 30} {x + 130} {y + 30}S{x + 220} {y + 60} {x + 220} {y + 150}Z", "#93c5fd"), path(f"M{x + 70} {y + 30}H{x + 190}", "none", "#b91c1c", 3), pt(x + 40, y + 150), pt(x + 130, y + 30, True), pt(x + 220, y + 150)]))
    pair("an-icon-set", "Two rows of icons. On the left every icon is different: thick, thin, solid, large, small and in other colours. On the right all have the same style, weight, colour and size", "Icons that belong together",
         ("Mixed", ["Other styles, weights,", "colours and sizes"], lambda x, y: [icon("cup", x + 10, y + 10, 4, "#b91c1c", 2.4), icon("van", x + 130, y + 26, 2.4, "#2563eb", 0.8), icon("shop", x + 24, y + 120, 2, "#7e22ce", solid=True), icon("clock", x + 134, y + 92, 3.4, "#c2410c", 1.2)]),
         ("A set", ["One style, one weight,", "one colour, one size"], lambda x, y: [icon(k, x + 30 + n % 2 * 120, y + 6 + n // 2 * 92, 3.2, TEAL, 1.5) for n, k in enumerate(("cup", "van", "shop", "clock"))]))
    gone = f'<g filter="url(#gone)">{photo("cupphoto", 0, 0, 1.5, ("cup", "lamp"))}</g>'
    p = [head("Remove Background, then correct it"), '<filter id="gone"><feColorMatrix values="0.3 0.3 0.3 0 0.25  0.1 0.1 0.1 0 0  0.3 0.3 0.3 0 0.35  0 0 0 0.75 0"/></filter>']
    for k, (t, rows) in enumerate([("The photo", ["wall, table, lamp,", "cup and spoon"]), ("First guess", ["Purple goes away.", "The spoon is wrong,", "and so is the lamp."]), ("Corrected", ["Keep: the spoon", "Remove: the lamp"])]):
        x = 16 + k * 206
        p += [box(x, 62, 196, 392, COLS[k]), text(x + 98, 98, t, size=22, bold=True), *lines(x + 98, 300, rows, 20, 29, "middle"), rect(x + 6, 126, 184, 124, "#ffffff", "#94a3b8", 1)]
        skip = [(), ("wall", "table", "spoon"), ("wall", "table", "lamp")][k]
        p += ([f'<g transform="translate({x + 8} 128)">{gone}</g>'] if k == 1 else []) + [photo("cupphoto", x + 8, 128, 1.5, skip)]
    write("remove-background", "Three steps. The photo: wall, table, lamp, cup and spoon. First guess: purple goes away, but the spoon and the lamp are wrong. Corrected: keep the spoon, remove the lamp", p)
    p = [head("A road map: who does what, and when"), rect(20, 60, 600, 330)]
    for m, t in enumerate(("Jan", "Feb", "Mar", "Apr")):
        p += [rect(140 + m * 120, 60, 120, 40, "#1e3a5f", INK, 1, 0), text(200 + m * 120, 88, t, size=21, bold=True, fill="#ffffff"), path(f"M{140 + m * 120} 100V390", "none", "#cbd5e1", 2)]
    for r, (n, a, w, t, c) in enumerate([("Shop", 140, 230, "Build", "#bfdbfe"), ("Team", 260, 240, "Hire and train", "#bbf7d0"), ("Menu", 380, 180, "Test", "#fde68a")]):
        p += [left(34, 162 + r * 92, n, 21, bold=True), rect(a, 128 + r * 92, w, 54, c), text(a + w / 2, 163 + r * 92, t, size=21)]
    p += [path("M590 100V390", "none", "#b91c1c", 3, 'stroke-dasharray="8 6"'), path("M590 366L608 384L590 402L572 384Z", "#b91c1c", INK, 2), left(20, 440, "Row = a team", 20), left(178, 440, "Bar = how long", 20), left(360, 440, "Diamond = one important day", 20)]
    write("a-road-map", "A road map from January to April. Shop: build, January to February. Team: hire and train, February and March. Menu: test, March to April. A red diamond at the end of April is the opening day. A row is a team, a bar shows how long, a diamond is one important day", p)


def js_draw(k, x, y, w, h, wide, ad):   # an object of js/powerpoint-expert.js at (x, y), w x h pixels. wide: its width in cm, smaller = bigger words
    tall = round(wide * h / w, 2)
    code = f"const M=require('./js/powerpoint-expert.js');console.log(M.adv.OWN[{json.dumps(k)}]({{pic:{json.dumps(k)},w:{wide},h:{tall},ad:{json.dumps(ad)}}}))"
    s = subprocess.run(["node", "-e", code], cwd=Path(__file__).parent.parent, capture_output=True, text=True, check=True).stdout.strip()
    return s.replace("<svg ", f'<svg x="{x}" y="{y}" width="{w}" height="{h}" ', 1)


def section_4():
    PROFIT = {"wd": [["Sales", 120], ["Beans", -45], ["Staff", -38], ["Rent", -12], ["Profit", 25]], "wq": ["Sales", "Profit"], "wtt": "Sales to profit"}
    cover("section-4-data-stories", "A waterfall chart from sales to profit, and a tile with the number 25", [js_draw("wfall", 16, 20, 300, 230, 13, PROFIT), js_draw("kpi1", 330, 60, 138, 100, 6.9, {"kl": "Profit", "kn": "25", "kt": "Target: 20", "ks": "good"}), text(240, 300, "One number, one message", size=22, bold=True)])
    p = [head("From a number to a decision")]
    for k, (a, b, c) in enumerate([("What?", "The number", "Cold brew: 900 cups, two times more than last year"), ("So what?", "Why it matters", "We run out of it every day at two o\u2019clock"), ("Now what?", "What to do", "Buy a second machine before June")]):
        y = 62 + k * 134
        p += [box(20, y, 600, 112, COLS[k]), left(40, y + 44, a, 28, bold=True), left(230, y + 44, b, 22), left(40, y + 86, c, 21)] + ([arrow(f"M320 {y + 112}V{y + 131}", width=2)] if k < 2 else [])
    write("from-a-number-to-a-decision", "Three questions. What? The number: cold brew, 900 cups, two times more than last year. So what? Why it matters: we run out of it every day at two o'clock. Now what? What to do: buy a second machine before June", p)
    write("a-waterfall-chart", "A waterfall chart. Sales start at 120. Beans take away 45, staff 38 and rent 12. The last column is the total: profit 25. A total starts at 0, and the other columns start where the last one ended", [head("A waterfall chart shows the way to a result"), js_draw("wfall", 20, 56, 600, 330, 17, PROFIT), box(20, 398, 600, 66, AMBER), *lines(320, 426, ["A total starts at 0. The other columns", "start where the last one ended."], 20, 26, "middle")])

    def tgt(x, y, goal):
        v = [380, 420, 510, 560]
        q = [path(f"M{x + 10} {y + 150}H{x + 250}", "none", INK, 2)]
        for i, n in enumerate(v):
            hh = n / 600 * 130
            q += [rect(x + 20 + i * 58, y + 150 - hh, 40, hh, "#156082" if not goal or n >= 500 else "#94a3b8", INK, 1, 0), text(x + 40 + i * 58, y + 172, ["Jan", "Feb", "Mar", "Apr"][i], size=18)]
        return q + ([path(f"M{x + 8} {y + 150 - 500 / 600 * 130}H{x + 252}", "none", "#c2410c", 5), text(x + 60, y + 28, "Target 500", size=19, bold=True, fill="#c2410c")] if goal else [])
    pair("a-target-line", "The same columns for January to April twice. Without a target nobody knows if they are good. With a line at 500 you see that March and April are over the target", "Show the target", ("Without a target", ["Is 420 good or bad?", "Nobody knows"], lambda x, y: tgt(x, y, False)), ("With a target", ["March and April are", "over the line"], lambda x, y: tgt(x, y, True)))
    write("a-slope-chart", "A slope chart with two years, 2025 and 2026. Cold brew goes up from 40 to 90 and has a strong colour. Tea, juice and cocoa are grey", [head("A slope chart: before and after"), js_draw("slope", 20, 56, 600, 340, 17, {"sd": [["Tea", 70, 62], ["Cold brew", 40, 90], ["Juice", 52, 50], ["Cocoa", 30, 33]], "sy": ["2025", "2026"], "hs": "Cold brew", "sn": True, "wtt": "Cups each day"}), box(20, 406, 600, 58, AMBER), text(320, 442, "One line has a colour. The others are grey.", size=21, bold=True)])

    def bars4(x, y, lo, marks):
        q = [path(f"M{x + 44} {y + 150}H{x + 250}", "none", INK, 2)]
        for m in marks:
            yy = y + 150 - (m - lo) / (marks[-1] - lo) * 130
            q += [path(f"M{x + 44} {yy}H{x + 250}", "none", "#cbd5e1", 1), text(x + 36, yy + 6, str(m), size=18, anchor="end")]
        for i, v in enumerate((96, 100)):
            hh = (v - lo) / (marks[-1] - lo) * 130
            q += [rect(x + 76 + i * 90, y + 150 - hh, 56, hh, "#156082", INK, 1, 0), text(x + 104 + i * 90, y + 173, ("May", "June")[i], size=18)]
        return q
    pair("honest-charts", "The numbers 96 and 100 in two charts. When the axis starts at 95, June looks five times bigger. When it starts at 0, both columns are nearly the same", "The same numbers: 96 and 100", ("Axis from 95", ["June looks five", "times bigger"], lambda x, y: bars4(x, y, 95, [95, 100])), ("Axis from 0", ["June is a little bigger.", "This is honest"], lambda x, y: bars4(x, y, 0, [0, 50, 100])))
    rows = [["Cafe", "Cups", "Per person"], ["Station", "1250", "2.4"], ["Harbour", "980", "2.1"], ["Mill Lane", "85", "1.9"]]

    def tb(x, y, good):
        q = []
        for r, row in enumerate(rows):
            q += [rect(x, y + r * 40, 260, 40, "#1e3a5f" if not r else "#fde68a" if good and r == 1 else "#ffffff", "#94a3b8", 1, 0)]
            for c, t in enumerate(row if good or not r else [row[0], row[1] + ".00", row[2] + "3718"]):
                q.append(text([x + 8, x + 156, x + 252][c] if good or c == 0 else [0, x + 124, x + 212][c], y + 26 + r * 40, t if r or c < 2 else ("Each" if good else "Each"), size=18, anchor="start" if not c else "end" if good else "middle", bold=not r or good and r == 1, fill="#ffffff" if not r else INK))
        return q
    pair("a-table-that-people-can-read", "The same table twice. On the left the numbers are in the centre and have many decimals. On the right they stand at the right, have few decimals, and the best row has a colour", "Help people to compare", ("Hard to read", ["Numbers in the centre,", "too many decimals"], lambda x, y: tb(x, y, False)), ("Easy to read", ["Numbers at the right,", "the best row in colour"], lambda x, y: tb(x, y, True)))
    p = [head("A dashboard on one slide"), rect(20, 56, 600, 346, "#ffffff", PP, 4), left(40, 90, "May was good, but we lost time", 22, bold=True)]
    for k, (a, n, c, s) in enumerate([("Cups", "31 k", "Target: 30 k", "good"), ("Wait", "7 min", "Target: 5 min", "bad"), ("Rating", "4.4", "Target: 4.5", "watch")]):
        p.append(js_draw(f"kpi{k + 1}", 36 + k * 192, 106, 184, 123, 6.9, {"kl": a, "kn": n, "kt": c, "ks": s}))
    p += [*[q for i, v in enumerate((5, 6, 6, 7, 7)) for q in (rect(70 + i * 100, 372 - v * 16, 60, v * 16, "#156082" if i < 4 else "#c2410c", INK, 1, 0),)], text(320, 394, "Waiting time, January to May", size=18), left(20, 434, "1. Tiles: the numbers that count", 20), left(20, 462, "2. One chart: the reason or the trend", 20)]
    write("a-dashboard-on-one-slide", "A dashboard with the title May was good, but we lost time. Three tiles: cups 31 thousand, on target; wait 7 minutes, off target; rating 4.4, watch it. Under them one chart with the waiting time from January to May", p)


def hand(x, y):   # a mouse arrow that clicks
    return path(f"M{x} {y}L{x} {y + 34}L{x + 9} {y + 26}L{x + 15} {y + 40}L{x + 22} {y + 37}L{x + 16} {y + 23}L{x + 28} {y + 23}Z", "#ffffff", INK, 2.5) + path(f"M{x - 14} {y - 4}L{x - 5} {y + 1}M{x - 3} {y - 15}L{x - 1} {y - 5}M{x + 10} {y - 12}L{x + 5} {y - 3}", "none", "#c2410c", 3)


def btn(x, y, w, h, t, fill="#156082", size=19):
    return rect(x, y, w, h, fill, INK, 2, 10) + text(x + w / 2, y + h / 2 + size / 3, t, size=size, bold=True, fill="#ffffff" if fill != "#ffffff" else INK)


def section_5():
    cover("section-5-interactive-slides", "A slide with three buttons. A click on one of them shows an answer", [*slide(20, 30, 440, 230, "Which coffee do you like?", True, 24), btn(44, 96, 120, 50, "Mild"), btn(180, 96, 120, 50, "Strong", "#c2410c"), btn(316, 96, 120, 50, "Iced"), hand(278, 142), rect(100, 184, 280, 52, "#fde68a", INK, 2, 8), text(240, 217, "Try our Evening Roast", size=21, bold=True), text(240, 304, "One click, one answer", size=22, bold=True)])
    pair("a-trigger-is-a-button", "The same slide before and after a click. Before: a button with the words How much? After the click on the button, the price 3.20 appears", "A trigger is a button on the slide", ("Before the click", ["The price is there,", "but nobody sees it"], lambda x, y: [*slide(x, y, 260, 160, "Cold brew", True), btn(x + 60, y + 50, 140, 40, "How much?"), hand(x + 190, y + 86)]),
         ("After the click", ["Only a click on the", "button shows it"], lambda x, y: [*slide(x, y, 260, 160, "Cold brew", True), btn(x + 60, y + 50, 140, 40, "How much?"), text(x + 130, y + 138, "3.20", size=36, bold=True, fill="#c2410c")]))
    p = [head("One button, two steps")]
    for k, (t, on, w) in enumerate([("At the start", False, "The text is hidden"), ("Click 1: Appear", True, "The text is there"), ("Click 2: Disappear", False, "It is hidden again")]):
        y = 58 + k * 136
        p += [box(20, y, 600, 120, COLS[k]), left(40, y + 44, t, 22, bold=True), left(40, y + 80, w, 20), *slide(330, y + 12, 270, 96), btn(344, y + 36, 100, 40, "More")] + ([rect(458, y + 26, 128, 60, "#fde68a", INK, 2), text(522, y + 63, "8 kinds", size=20, bold=True)] if on else []) + ([hand(436, y + 74)] if k else [])
    write("show-and-hide", "One button with two steps. At the start the text is hidden. Click 1 plays Appear: the text is there. Click 2 plays Disappear: it is hidden again", p)
    tabs = lambda x, y, on: [q for k, t in enumerate(("Mild", "Strong", "Iced")) for q in (rect(x + 10 + k * 80, y + 16, 78, 34, "#fde68a" if k == on else "#e2e8f0", INK, 2), text(x + 49 + k * 80, y + 39, t, size=18, bold=k == on))] + [rect(x + 10, y + 50, 238, 96, "#fde68a", INK, 2), text(x + 129, y + 104, ("Morning Roast", "Evening Roast", "Cold brew")[on], size=21, bold=True)]
    pair("tabs-and-a-clickable-map", "Left: three tabs, Mild, Strong and Iced. A click on Strong shows its page and hides the others. Right: a town map. A transparent shape lies over each cafe, and a click opens its slide", "Two ways to let people choose", ("Tabs", ["One click shows one page", "and hides the others"], lambda x, y: [*slide(x, y, 260, 160), *tabs(x, y, 1), hand(x + 162, y + 50)]),
         ("A clickable map", ["A see-through shape lies", "over each place. It has", "a link to a slide"], lambda x, y: [rect(x, y, 260, 160, "#dcfce7", LINE), path(f"M{x + 9} {y + 60}H{x + 251}M{x + 90} {y + 9}V{y + 151}", "none", "#ffffff", 14), *[q for dx, dy in ((16, 14), (120, 86), (180, 14)) for q in (rect(x + dx + 8, y + dy + 14, 44, 24, "#b45309", INK, 2), rect(x + dx, y + dy, 62, 50, "none", "#c2410c", 3, 3, 'stroke-dasharray="6 4"'))], hand(x + 150, y + 112)]))
    p = [head("Every answer has its own reply"), box(20, 58, 600, 70, BLUE), text(320, 102, "Where does our coffee grow?", size=25, bold=True)]
    for k, (a, r, ok) in enumerate([("Norway", "Too cold. Try again.", False), ("Peru", "Yes! High in the hills.", True), ("London", "Only in our cups.", False)]):
        y = 146 + k * 104
        p += [btn(40, y, 170, 60, a, "#156082", 23), arrow(f"M216 {y + 30}H284", width=5), box(294, y - 6, 326, 74, GREEN if ok else RED), text(326, y + 40, "\u2713" if ok else "\u2717", size=28, bold=True), left(352, y + 38, r, 22)]
    write("a-quiz-that-answers-back", "A question: where does our coffee grow? A click on Norway shows: too cold, try again. A click on Peru shows: yes, high in the hills. A click on London shows: only in our cups", p)
    p = [head("A bookmark acts at the right moment"), rect(60, 60, 520, 210, "#e2e8f0"), circle(320, 160, 84, "#94a3b8", INK, 3), circle(320, 160, 70, "#f8fafc", INK, 1), *[f'<ellipse cx="{320 + dx}" cy="{160 + dy}" rx="15" ry="10" fill="#6b3a1a" stroke="{INK}"/>' for dx, dy in ((-30, 20), (0, 34), (30, 18), (-14, 0), (18, -8))]]
    p += [rect(60, 270, 520, 38, "#1f2937", INK, 0, 0), rect(80, 286, 420, 8, "#64748b", "#64748b", 0), rect(80, 286, 270, 8, "#f59e0b", "#f59e0b", 0), circle(350, 290, 11, "#fde047", INK, 2), text(544, 297, "0:13", size=20, fill="#ffffff"), arrow("M350 304V346", width=5), left(372, 340, "Bookmark 1, at 0:13", 21, bold=True), box(120, 354, 400, 60, AMBER), text(320, 392, "Now you hear the first crack", size=23, bold=True), text(320, 450, "The words come when the video gets there.", size=21)]
    write("a-bookmark-in-a-video", "A video of a coffee roaster at 13 seconds. There is a yellow bookmark on the time line. When the video gets there, the words Now you hear the first crack appear", p)
    p = [head("A screen that works without you"), *slide(210, 62, 220, 110, "Start", True, 24), btn(236, 112, 78, 40, "Menu", "#156082", 18), btn(326, 112, 84, 40, "Map", "#156082", 18)]
    for x, t in ((40, "Menu"), (380, "Map")):
        p += [*slide(x, 250, 220, 110, t, False, 24), btn(x + 128, 306, 78, 38, "Home", "#c2410c", 18)]
    p += [arrow("M250 178L170 244", width=5), arrow("M390 178L470 244", width=5), arrow("M110 244L200 130", width=3), arrow("M530 244L440 130", width=3), *lines(320, 404, ["Kiosk: clicks beside a button do nothing.", "Every slide has a way back to the start."], 21, 32, "middle")]
    write("a-screen-that-works-alone", "A start slide with two buttons, Menu and Map. Each button goes to a slide, and each of these slides has a Home button back to the start. In a kiosk show, clicks beside a button do nothing", p)


def who(x, y, n, col, size=20):   # a person with the name under it
    return [person(x, y, col), text(x, y + 72, n, size=size, bold=True)]


def section_6():
    RO, EM, TO = "#c2410c", "#1d4ed8", "#166534"
    cover("section-6-work-as-a-team", "Three people work in one shared presentation", [*slide(130, 100, 220, 140, "One file", True, 24), rect(156, 152, 80, 60, "#bfdbfe", "#0891b2", 3), rect(250, 152, 74, 60, "#fde68a"), *who(60, 60, "Rosa", RO), *who(420, 60, "Emil", EM), *who(60, 210, "Tom", TO), arrow("M90 90L126 118", width=5), arrow("M390 90L354 118", width=5), arrow("M90 232L126 214", width=5), text(240, 304, "One file, many people", size=22, bold=True)])
    p = [head("One file for everybody"), *slide(220, 70, 200, 124, "Report", True, 24), text(320, 146, "OneDrive or", size=19), text(320, 172, "SharePoint", size=19)]
    for k, (n, col, r, w) in enumerate([("Rosa", RO, "Can edit", ["writes and changes", "slides"]), ("Emil", EM, "Can view", ["reads only"]), ("Tom", TO, "No access", ["cannot open it"])]):
        x = 16 + k * 206
        p += [arrow(f"M320 200L{x + 98} 236", width=4), box(x, 242, 196, 212, COLS[k]), *who(x + 98, 272, n, col), text(x + 98, 378, r, size=22, bold=True), *lines(x + 98, 408, w, 19, 26, "middle")]
    write("one-shared-file", "One report on OneDrive or SharePoint. Rosa can edit: she writes and changes slides. Emil can view: he only reads. Tom has no access: he cannot open it", p)
    p = [head("Who changed what?"), rect(20, 60, 140, 400, "#f1f5f9")]
    for k in range(3):
        p += [*slide(40, 78 + k * 124, 104, 64, "", k == 1), text(90, 164 + k * 124, f"Slide {k + 1}", size=18)] + ([circle(40, 78 + k * 124, 10, "#0ea5e9", "#ffffff", 2)] if k else [])
    p += [*slide(180, 60, 440, 248, "Prices", True, 26), rect(204, 118, 250, 60, "#ffffff", "#0891b2", 5), text(320, 156, "Coffee 2.60", size=24), rect(404, 100, 54, 28, "#0e7490", "#0e7490", 0), text(431, 120, "Emil", size=18, bold=True, fill="#ffffff"), text(320, 232, "Cake 3.10", size=24), *lines(190, 350, ["Blue dot: something is new here.", "Frame and name: this changed, and who did it.", "Not marked: notes, deleted shapes, comments", "and animations."], 20, 31)]
    write("who-changed-what", "A list of three slides. Slides 2 and 3 have a blue dot: something is new. On slide 2 there is a frame with the name Emil around Coffee 2.60. Not marked are notes, deleted shapes, comments and animations", p)
    p = [head("Two people, one sentence"), box(140, 56, 360, 62, BLUE), text(320, 95, "The price is 2.40", size=24, bold=True)]
    for x, n, col, t, b in ((20, "You", "#0f766e", "The price is 2.50", "My Changes"), (340, "Emil", EM, "The price is 2.60", "Changes by Others")):
        p += [arrow(f"M{250 if x < 100 else 390} 122L{x + 140} 156", width=4), box(x, 162, 280, 150, COLS[1 if x < 100 else 2]), *who(x + 44, 196, n, col), text(x + 172, 226, t, size=21, bold=True), rect(x + 78, 256, 190, 40, "#ffffff", INK, 2, 6), text(x + 173, 282, b, size=19)]
    p += [arrow("M160 318L260 354", width=4), arrow("M480 318L380 354", width=4), box(140, 360, 360, 94, GREEN), *lines(320, 398, ["Only one can stay.", "You choose, or you call Emil."], 22, 32, "middle", bold=True)]
    write("two-people-one-sentence", "The sentence The price is 2.40 is changed by two people. You write 2.50, Emil writes 2.60. PowerPoint asks: My Changes or Changes by Others. Only one can stay. You choose, or you call Emil", p)
    p = [head("Version History: go back safely"), path("M110 90V400", "none", INK, 5)]
    for k, (t, n, s, c) in enumerate([("Now", "You", "Slide 3 is gone. Oh no!", RED), ("Today 10:05", "Tom", "Slide 3 was deleted here", AMBER), ("Monday 16:40", "Rosa", "Slide 3 is still good", GREEN)]):
        y = 62 + k * 122
        p += [circle(110, y + 50, 14, "#fde047"), box(150, y, 470, 104, c), left(172, y + 42, f"{t}, {n}", 23, bold=True), left(172, y + 78, s, 21)]
    p += [arrow("M70 356C14 300 14 180 70 116", width=5), text(320, 462, "Copy one slide from Monday, or restore the whole file.", size=21, bold=True)]
    write("version-history", "A time line with three versions. Now: slide 3 is gone. Today 10:05, Tom: slide 3 was deleted here. Monday 16:40, Rosa: slide 3 is still good. Copy one slide from Monday, or restore the whole file", p)
    pair("two-copies-of-one-file", "Two copies of one report. Rosa changed slide 2, Emil changed slide 4. With Reuse Slides, the good slides come together in one file", "Two copies become one", ("Two copies", ["Each copy has something", "good. Neither has it all"], lambda x, y: [text(x + 60, y + 18, "Rosa", size=20, bold=True), text(x + 196, y + 18, "Emil", size=20, bold=True), *[q for c in (0, 1) for r in range(4) for q in (rect(x + 14 + c * 136, y + 28 + r * 34, 92, 28, "#fde68a" if (c, r) == (0, 1) else "#bbf7d0" if (c, r) == (1, 3) else "#ffffff"), text(x + 60 + c * 136, y + 48 + r * 34, str(r + 1), size=18))]]),
         ("One file", ["1. Arrange All: compare", "2. Reuse Slides: bring", "the good slides over"], lambda x, y: [text(x + 130, y + 18, "Final", size=20, bold=True), *[q for r in range(4) for q in (rect(x + 60, y + 28 + r * 34, 140, 28, "#fde68a" if r == 1 else "#bbf7d0" if r == 3 else "#ffffff"), text(x + 130, y + 48 + r * 34, str(r + 1), size=18))]]))
    p = [head("Names that everybody understands"), box(20, 60, 600, 96, RED), left(44, 96, "\u2717  report_new_FINAL2.pptx", 23), left(44, 132, "Which one is the newest? Nobody knows.", 20), box(20, 170, 600, 96, GREEN), left(44, 206, "\u2713  2026-05-12_cafe-report_v03.pptx", 23, bold=True), left(44, 242, "date  +  topic  +  version", 20)]
    for k, (a, b) in enumerate([("Draft", "v01, v02"), ("Check", "comments"), ("Sign-off", "Rosa says yes"), ("Library", "good slides")]):
        x = 14 + k * 156
        p += [box(x, 300, 126, 120, COLS[k]), text(x + 63, 350, a, size=22, bold=True), text(x + 63, 388, b, size=18)] + ([arrow(f"M{x + 128} 360H{x + 152}", width=4)] if k < 3 else [])
    write("names-library-and-sign-off", "A bad file name: report_new_FINAL2. Nobody knows which one is the newest. A good file name: 2026-05-12_cafe-report_v03, with date, topic and version. Then four steps: draft, check, sign-off when Rosa says yes, and a library with good slides", p)


def human(x, y, s, col="#1f6b4a"):   # the person of js/powerpoint-expert.js: head and shoulders
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-10" r="11" fill="#e0ac7e" stroke="{INK}"/><path d="M-11 -12C-12 -26 12 -26 11 -12C6 -18 -4 -18 -11 -12Z" fill="#3b1d0a"/><path d="M-20 26C-20 4 20 4 20 26Z" fill="{col}" stroke="{INK}"/></g>')


def section_7():
    cover("section-7-present-online-and-record", "A presenter with a camera beside a slide, and captions under it", [rect(20, 24, 440, 250, "#292524", INK, 3, 10), rect(40, 44, 290, 164, "#ffffff"), text(185, 84, "Our new menu", size=26, bold=True), text(185, 140, "Cold brew  2.90", size=24), rect(344, 44, 100, 164, "#bfdbfe"), human(394, 146, 2.2), rect(60, 220, 360, 40, "#000000", "#000000", 0), text(240, 247, "Welcome to our coffee talk.", size=22, fill="#ffffff"), text(240, 314, "Talk to people far away", size=22, bold=True)])
    p = [head("In the room and online"), text(330, 82, "In the room", size=21, bold=True), text(520, 82, "Online", size=21, bold=True)]
    for k, (a, b, c) in enumerate([("Screen", "big", "small, or a phone"), ("Attention", "longer", "shorter"), ("Faces", "you see them", "often no camera"), ("Slides", "few", "more, but shorter"), ("Questions", "at the end", "every 5 minutes")]):
        y = 98 + k * 72
        p += [rect(20, y, 600, 66, ["#dbeafe", "#ffffff"][k % 2], "#94a3b8", 1), left(36, y + 41, a, 22, bold=True), text(330, y + 41, b, size=21), text(520, y + 41, c, size=21)]
    write("an-online-talk-is-different", "A talk in the room and a talk online. Screen: big, or small like a phone. Attention: longer, or shorter. Faces: you see them, or often no camera. Slides: few, or more but shorter. Questions: at the end, or every 5 minutes", p)
    p = [head("Three ways to share your slides")]
    for k, (t, rows, good) in enumerate([("Your whole screen", ["Everybody sees your mail", "and your messages too."], False), ("One window", ["Only PowerPoint. You do not", "see your notes or the chat."], None), ("PowerPoint Live", ["You see the notes, the chat", "and the people."], True)]):
        x = 16 + k * 206
        p += [box(x, 58, 196, 400, [RED, AMBER, GREEN][k]), text(x + 98, 96, t, size=20, bold=True), rect(x + 14, 116, 168, 120, "#292524", INK, 2), rect(x + 22, 124, 152 if k < 2 else 100, 86, "#ffffff"), text(x + (98 if k < 2 else 72), 172, "Menu", size=22, bold=True)]
        p += ([rect(x + 84, 180, 86, 30, "#fef3c7", INK, 1), text(x + 127, 201, "Mail!", size=18)] if not k else [rect(x + 126, 124, 48, 50, "#cbd5e1"), human(x + 150, 156, 0.8), rect(x + 126, 178, 48, 32, "#dbeafe"), text(x + 150, 200, "Chat", size=18)] if k == 2 else [])
        words_ = [" ".join(rows).split(" ")]
        ln, out = "", []
        for w in words_[0]:
            if len(ln + " " + w) > 18:
                out.append(ln.strip())
                ln = ""
            ln += " " + w
        p += lines(x + 98, 276, [*out, ln.strip()], 19, 28, "middle")
        p += [text(x + 98, 440, "\u2717 risky" if good is False else "\u2713 best" if good else "it works", size=22, bold=True, fill="#b91c1c" if good is False else "#166534" if good else INK)]
    write("three-ways-to-share-slides", "Three ways to share slides in a meeting. Your whole screen: everybody sees your mail and your messages too, risky. One window: only PowerPoint, but you do not see your notes or the chat; it works. PowerPoint Live: you see the notes, the chat and the people; best", p)
    pair("a-place-for-your-camera", "A slide with a camera in two places. On the left the camera covers the words. On the right it is in a free corner, and the words are free", "Your camera on the slide", ("In the way", ["The camera covers", "the price"], lambda x, y: [*slide(x, y, 260, 160, "", True), left(x + 16, y + 40, "Our new menu", 22, bold=True), left(x + 16, y + 84, "Cold brew  2.90", 20), rect(x + 90, y + 56, 90, 90, "#bfdbfe", INK, 2), human(x + 135, y + 116, 1.6)]),
         ("In a free corner", ["You see the words", "and the person"], lambda x, y: [*slide(x, y, 260, 160, "", True), left(x + 16, y + 40, "Our new menu", 22, bold=True), left(x + 16, y + 84, "Cold brew  2.90", 20), circle(x + 212, y + 112, 40, "#bfdbfe", INK, 2), human(x + 212, y + 124, 1.3)]))
    p = [head("Live captions"), box(20, 60, 180, 130, BLUE), human(110, 108, 1.45), text(110, 182, "You speak", size=20, bold=True), arrow("M206 124H240", width=5), box(248, 60, 170, 130, AMBER), *lines(333, 112, ["The computer", "writes"], 21, 30, "middle", bold=True), arrow("M424 124H458", width=5), box(466, 60, 154, 130, GREEN), *lines(543, 112, ["People", "read"], 21, 30, "middle", bold=True)]
    p += [rect(20, 210, 600, 60, "#000000", "#000000", 0), text(320, 248, "Welcome to Timbal Hill.", size=25, fill="#ffffff"), text(320, 304, "The name is wrong. So:", size=22, bold=True), *[q for k, t in enumerate(["Speak slowly, one sentence at a time", "Use a good microphone in a quiet room", "Write names and numbers on the slide"]) for q in (box(60, 322 + k * 48, 520, 40, COLS[k]), text(320, 349 + k * 48, t, size=20))]]
    write("live-captions", "You speak, the computer writes, people read. The caption says Welcome to Timbal Hill, but the name is wrong. So: speak slowly, one sentence at a time. Use a good microphone in a quiet room. Write names and numbers on the slide", p)
    ring = lambda x, y, w, h, c="#dc2626": f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="none" stroke="{c}" stroke-width="5"/>'
    p = [head("Draw where people should look")]
    for k, (t, w) in enumerate([("1. The slide", "Where should I look?"), ("2. You draw", "A circle: here!"), ("3. Ink Replay", "It draws itself in the show")]):
        x = 16 + k * 206
        p += [box(x, 62, 196, 300, COLS[k]), text(x + 98, 98, t, size=22, bold=True), *slide(x + 10, 120, 176, 120), *[rect(x + 24 + i * 40, 226 - h, 26, h, "#156082", INK, 1, 0) for i, h in enumerate((40, 52, 84, 48))]]
        p += ([ring(x + 117, 184, 24, 54)] if k == 1 else [f'<path d="M{x + 126} 134A24 54 0 1 0 {x + 141} 196" fill="none" stroke="#dc2626" stroke-width="5"/>', path(f"M{x + 141} 196l24 26 6 -6 -24 -26Z", "#fde047")] if k == 2 else [])
        ln = w.split(" ")
        p += lines(x + 98, 278, [" ".join(ln[:3]), " ".join(ln[3:])] if len(w) > 18 else [w], 20, 28, "middle")
    write("ink-replay", "Three steps. The slide: a chart, and where should I look? You draw: a circle around one column, here! Ink Replay: the circle draws itself in the show", p + [box(20, 384, 600, 70, GREEN), text(320, 427, "One circle is better than ten.", size=23, bold=True)])
    p = [head("Record a talk, slide by slide")]
    for k, (a, b) in enumerate([("Notes", "write what you will say"), ("Record", "one slide after the other"), ("Listen", "voice, picture, mistakes"), ("Again", "record only the bad slide"), ("Export", "make one video")]):
        y = 60 + k * 84
        p += [box(40, y, 560, 52, COLS[k % 4]), left(64, y + 35, f"{k + 1}. {a}", 25, bold=True), left(240, y + 34, b, 21)] + ([arrow(f"M320 {y + 53}V{y + 80}", width=4)] if k < 4 else [])
    write("record-slide-by-slide", "Record a talk in five steps. 1 Notes: write what you will say. 2 Record: one slide after the other. 3 Listen: voice, picture, mistakes. 4 Again: record only the bad slide. 5 Export: make one video", p)
    p = [head("Which quality for the video?")]
    for k, (a, w, b) in enumerate([("Ultra HD (4K)", 380, "very big file"), ("Full HD (1080p)", 95, "good for most talks"), ("HD (720p)", 48, "for slow internet"), ("Standard (480p)", 22, "small text is hard to read")]):
        y = 66 + k * 92
        p += [left(24, y + 24, a, 22, bold=True), rect(24, y + 34, w * 0.9, 34, "#1f6b4a" if k == 1 else "#94a3b8", INK, 2), left(34 + w * 0.9, y + 58, f"{w} MB", 20), left(300, y + 24, b, 20)]
    write("video-quality", "Four qualities for a video of five minutes. Ultra HD, 4K: about 380 megabytes, very big file. Full HD, 1080p: about 95, good for most talks. HD, 720p: about 48, for slow internet. Standard, 480p: about 22, small text is hard to read", p + [text(320, 458, "Our guess for a video of 5 minutes", size=20)])


def section_8():
    cover("section-8-designer-and-copilot", "A computer offers three design ideas. A person looks at them and chooses one", [box(24, 40, 150, 200, AMBER), text(99, 76, "AI", size=30, bold=True), *lines(99, 120, ["is fast,", "but it can", "be wrong"], 21, 30, "middle"), *[q for k in range(3) for q in (rect(200, 36 + k * 72, 110, 60, "#ffffff", "#166534" if k == 1 else INK, 6 if k == 1 else 2), rect(210, 46 + k * 72, 34, 40, ["#bfdbfe", "#1f6b4a", "#fca5a5"][k], INK, 1), rect(252, 52 + k * 72, 48, 8, "#94a3b8", "#94a3b8", 0), rect(252, 68 + k * 72, 36, 8, "#94a3b8", "#94a3b8", 0))], human(400, 126, 2.2), text(400, 226, "You decide", size=23, bold=True), text(240, 304, "Use the idea. Check the facts.", size=22, bold=True)])
    p = [head("Designer: choose, or say no"), *slide(210, 58, 220, 116, "Our farms", True, 22), text(320, 126, "Peru   Rwanda", size=20), arrow("M320 178V206", width=5)]
    for k, (t, rows, ok) in enumerate([("Idea 1", ["Clear, in our", "colours"], True), ("Idea 2", ["The photo shows", "tea, not coffee"], False), ("Idea 3", ["Pretty, but the", "words are tiny"], False)]):
        x = 16 + k * 206
        p += [box(x, 212, 196, 246, GREEN if ok else RED), text(x + 98, 244, t, size=21, bold=True), rect(x + 18, 256, 160, 92, "#ffffff")]
        p += ([rect(x + 18, 256, 40, 92, "#1f6b4a", "#1f6b4a", 0), text(x + 118, 294, "Our farms", size=19, bold=True), text(x + 118, 326, "Peru, Rwanda", size=18)] if k == 0 else [rect(x + 24, 262, 74, 80, "#86efac", INK, 1), path(f"M{x + 60} 334C{x + 30} 310 {x + 40} 280 {x + 60} 272C{x + 82} 280 {x + 90} 310 {x + 60} 334Z", "#16a34a", INK, 2), text(x + 136, 306, "Farms", size=18, bold=True)] if k == 1 else [f'<path d="M{x + 18} 256h160v92h-160Z" fill="#e9d5ff"/>', *[circle(x + 40 + i * 34, 282 + i % 2 * 30, 16, "#a855f7", "#7e22ce", 1) for i in range(4)], text(x + 98, 342, "Peru Rwanda", size=9)])
        p += lines(x + 98, 378, rows, 19, 25, "middle") + [text(x + 98, 444, "\u2713 yes" if ok else "\u2717 no", size=22, bold=True, fill="#166534" if ok else "#b91c1c")]
    write("designer-choose-or-say-no", "Designer shows three ideas for the slide Our farms. Idea 1 is clear and in our colours: yes. Idea 2 has a photo of tea, not coffee: no. Idea 3 is pretty, but the words are tiny: no", p)
    p = [head("A clear request has five parts")]
    for k, (a, b) in enumerate([("What?", "a presentation about our new opening hours"), ("For whom?", "for the staff of six cafes"), ("What for?", "so that they know their new shifts"), ("How long?", "5 slides, short sentences"), ("From what?", "use only the file rota.docx")]):
        y = 60 + k * 80
        p += [box(20, y, 600, 68, COLS[k % 4]), left(36, y + 43, a, 24, bold=True), left(192, y + 43, b, 20)]
    write("a-clear-request", "A clear request has five parts. What: a presentation about our new opening hours. For whom: for the staff of six cafes. What for: so that they know their new shifts. How long: 5 slides, short sentences. From what: use only the file rota.docx", p)
    p = [head("Check everything that AI made")]
    for k, (a, b, c) in enumerate([("Facts", "Is it true? Look in your own files.", "AI can invent things"), ("Numbers", "Calculate them again.", "AI mixes up numbers"), ("Sources", "Open the link. Does it say this?", "AI invents links too"), ("Brand", "Colours, logo, our words?", "AI may not know your rules")]):
        y = 60 + k * 100
        p += [box(20, y, 600, 88, COLS[k]), left(40, y + 38, a, 24, bold=True), left(180, y + 38, b, 21), left(180, y + 70, c, 19)]
    write("check-what-ai-made", "Four checks for everything that AI made. Facts: is it true? Look in your own files, because AI can invent things. Numbers: calculate them again. Sources: open the link, does it say this? AI invents links too. Brand: colours, logo, our words? AI may not know your rules", p)
    p = [head("What may go into a request?")]
    for k, (a, rows, col) in enumerate([("\u2713 Yes", ["Opening hours", "Text from your website", "A made-up example"], GREEN), ("? Ask first", ["Numbers that are not public", "Plans of the company", "Files of a client"], AMBER), ("\u2717 Never", ["Names with health or money", "Passwords", "Photos of people without their yes"], RED)]):
        y = 58 + k * 136
        p += [box(20, y, 600, 124, col), left(40, y + 70, a, 27, bold=True), *lines(230, y + 38, rows, 21, 32)]
    write("what-may-go-into-a-request", "What may go into a request to an AI? Yes: opening hours, text from your website, a made-up example. Ask first: numbers that are not public, plans of the company, files of a client. Never: names with health or money, passwords, photos of people without their yes", p)


def codebox(x, y, w, rows, size=19, mark=None):   # lines of code
    return [rect(x, y, w, 20 + len(rows) * (size + 9), "#ffffff", INK, 2), *[q for k, r in enumerate(rows) for q in (([rect(x + 2, y + 9 + k * (size + 9), w - 4, size + 9, "#fde68a", "#fde68a", 0)] if mark == k else []) + [f'<text x="{x + 12}" y="{y + 30 + k * (size + 9)}" font-family="Consolas, monospace" font-size="{size}" fill="{INK}" xml:space="preserve">{r.replace("&", "&amp;").replace("<", "&lt;")}</text>'])]]


def section_9():
    cover("section-9-macros-and-vba", "A few lines of code change three slides at once", [*codebox(20, 40, 200, ["For Each s", "  bigger title", "Next s"], 22), arrow("M226 90H276", width=6), *[q for k in range(3) for q in slide(290 + k * 24, 40 + k * 54, 130, 84, "Title", k == 2, 26)], text(240, 300, "Write once, use on every slide", size=22, bold=True)])
    p = [head("A macro does the same steps for you"), box(20, 58, 292, 180, RED), text(166, 92, "By hand", size=23, bold=True), *lines(166, 128, ["40 slides", "3 clicks on each", "= 120 clicks"], 22, 34, "middle"), box(328, 58, 292, 180, GREEN), text(474, 92, "With a macro", size=23, bold=True), *lines(474, 128, ["You write the steps once", "Run", "= 1 click"], 22, 34, "middle")]
    p += [text(320, 276, "Stay safe", size=24, bold=True)]
    for k, (a, b, c) in enumerate([("\u2713", "Your own code, or code that you can read", GREEN), ("?", "A file from work: ask who made it", AMBER), ("\u2717", "A macro from an email or the internet: do not turn it on", RED)]):
        p += [box(20, 292 + k * 56, 600, 48, c), text(48, 325 + k * 56, a, size=24, bold=True), left(80, 324 + k * 56, b, 20)]
    write("what-a-macro-is", "By hand: 40 slides, 3 clicks on each, 120 clicks. With a macro: you write the steps once, run, 1 click. Stay safe. Yes: your own code, or code that you can read. Ask: a file from work. No: a macro from an email or the internet, do not turn it on", p)
    p = [head("The Visual Basic Editor"), rect(20, 56, 600, 300, "#f1f5f9", INK, 3), rect(20, 56, 600, 34, "#1e3a5f", INK, 0, 0), left(34, 80, "Microsoft Visual Basic for Applications", 19, fill="#ffffff"), rect(32, 100, 180, 244), left(44, 128, "Project", 20, bold=True), *lines(48, 164, ["My talk", "  Modules", "     Module1"], 20, 32), rect(224, 100, 384, 244), *codebox(236, 112, 360, ["Sub SayHello()", '    MsgBox "Hello!"', "End Sub"], 22)]
    p += [text(416, 260, "Your code is here", size=20), arrow("M416 238V208", width=4)]
    for k, (a, b) in enumerate([("Alt + F11", "opens the editor"), ("Insert > Module", "a new page for code"), ("F5", "runs the macro")]):
        x = 20 + k * 204
        p += [box(x, 372, 192, 86, COLS[k]), text(x + 96, 406, a, size=21, bold=True), text(x + 96, 438, b, size=19)]
    write("the-visual-basic-editor", "The Visual Basic Editor. On the left is the project with Module1. On the right is the code: Sub SayHello, MsgBox Hello, End Sub. Alt and F11 opens the editor. Insert, Module makes a new page for code. F5 runs the macro", p)
    p = [head("From the big thing to the small thing"), box(20, 54, 600, 250, BLUE), left(40, 86, "Presentation", 22, bold=True), box(50, 98, 540, 192, GREEN), left(70, 130, "Slides", 22, bold=True), box(80, 142, 220, 134, AMBER), left(98, 172, "Slides(1)", 21, bold=True), box(100, 182, 180, 82, RED), text(190, 212, "Shapes", size=20, bold=True), text(190, 244, "title, text, pictures", size=18), box(330, 142, 220, 134, AMBER), left(348, 172, "Slides(2)", 21, bold=True), box(350, 182, 180, 82, RED), text(440, 230, "Shapes", size=20, bold=True)]
    p += codebox(20, 318, 600, ["ActivePresentation.Slides(1).Shapes(2)"], 22) + [arrow("M140 392V376", width=3), arrow("M310 392V376", width=3), arrow("M440 392V376", width=3), text(140, 416, "this file", size=20), text(310, 416, "slide 1", size=20), text(440, 416, "object 2 on it", size=20), text(320, 456, "The dot means: inside this, take ...", size=21, bold=True)]
    write("presentation-slides-shapes", "The presentation has slides, and each slide has shapes: title, text, pictures. In code: ActivePresentation, dot, Slides 1, dot, Shapes 2. That means: this file, slide 1, object 2 on it. The dot means: inside this, take", p)
    p = [head("For Each: once for every slide"), *codebox(20, 60, 340, ["For Each s In a.Slides", "    ' do something", "    ' with slide s", "Next s"], 22)]
    p += [*[q for k in range(4) for q in (*slide(20 + k * 160, 250, 116, 82, f"Slide {k + 1}", k == 1, 20),)], *[arrow(f"M{140 + k * 160} 291H{176 + k * 160}", width=3) for k in range(3)], path("M88 340C120 396 210 396 238 344", "none", "#c2410c", 4), text(168, 412, "s is slide 1, then slide 2, ...", size=20), box(380, 60, 240, 134, GREEN), *lines(500, 98, ["You do not count.", "4 slides or 400:", "the same code"], 21, 34, "middle"), box(20, 428, 600, 40, AMBER), text(320, 455, "Next s: take the next slide and do it again", size=20, bold=True)]
    write("for-each-slide", "The code: For Each s In a.Slides, do something with slide s, Next s. The variable s is slide 1, then slide 2, and so on. You do not count: with 4 slides or 400, the code is the same. Next s means: take the next slide and do it again", p)
    p = [head("If: do it only when it is true"), path("M320 62L470 128L320 194L170 128Z", "#fef3c7"), *lines(320, 122, ["Is the title", "empty?"], 22, 28, "middle", bold=True), arrow("M170 128H100V228", width=5), arrow("M470 128H540V228", width=5), text(128, 116, "True", size=21, bold=True), text(510, 116, "False", size=21, bold=True), box(20, 234, 200, 80, RED), *lines(120, 268, ["Say the number", "of the slide"], 20, 28, "middle"), box(420, 234, 200, 80, GREEN), text(520, 281, "Do nothing", size=21)]
    p += codebox(110, 334, 420, ['If t.Text = "" Then', "    MsgBox s.SlideIndex", "End If"], 23)
    write("if-then", "A question: is the title empty? True: say the number of the slide. False: do nothing. The code: If t.Text equals nothing Then, MsgBox s.SlideIndex, End If", p)
    p = [head("Change everything, then check"), *[q for k, (t, z) in enumerate([("Price list", 18), ("Our farms", 26), ("Contact", 14)]) for q in (rect(20, 62 + k * 76, 190, 66), text(115, 62 + k * 76 + 42, t, size=z, bold=True))], arrow("M222 164H262", width=6), *codebox(272, 104, 160, ["For Each", " size = 40", "Next"], 20), arrow("M440 164H470", width=6), *[q for k, t in enumerate(["Price list", "Our farms", "Contact"]) for q in (rect(480, 62 + k * 76, 140, 66, "#ffffff", "#166534", 3), text(550, 62 + k * 76 + 42, t, size=24, bold=True))]]
    for k, (a, b) in enumerate([("1. Compile", "Debug > Compile finds mistakes in the code"), ("2. A copy", "run it on a copy of your file first"), ("3. Look", "check the slides yourself")]):
        p += [box(20, 304 + k * 54, 600, 46, COLS[k]), left(36, 334 + k * 54, a, 21, bold=True), left(160, 334 + k * 54, b, 19)]
    write("change-many-slides", "Three slides with titles in three sizes. A loop sets the size to 40, and all titles are the same. Then: 1 Compile: Debug, Compile finds mistakes in the code. 2 A copy: run it on a copy of your file first. 3 Look: check the slides yourself", p)
    p = [head("One line in the list, one slide"), rect(20, 70, 220, 190), left(38, 104, "The list", 22, bold=True), *lines(38, 146, ["Plain bread", "Rye bread", "Olive bread"], 23, 40), *[arrow(f"M246 {138 + k * 40}L390 {104 + k * 88}", width=4) for k in range(3)], *[q for k, t in enumerate(["Plain bread", "Rye bread", "Olive bread"]) for q in slide(400, 62 + k * 88, 210, 80, t, False, 23)]]
    p += [*codebox(20, 300, 350, ["n = a.Slides.Count + 1", "Set s = a.Slides _", "  .AddSlide(n, lay)"], 20), left(20, 432, "n: the place of the new slide", 20), left(20, 462, "lay: its layout", 20)]
    write("slides-from-a-list", "A list with Plain bread, Rye bread and Olive bread. A macro makes one slide for each line. The code: n equals Slides.Count plus 1, then AddSlide with n and lay. n is the place of the new slide, lay is its layout", p)
    p = [head("A button that runs a macro"), *slide(20, 60, 600, 180, "What makes bread rise?", True, 26), btn(50, 116, 160, 56, "Salt", "#156082", 22), btn(240, 116, 160, 56, "Yeast", "#156082", 22), btn(430, 116, 160, 56, "Score", "#c2410c", 22), hand(350, 168)]
    for x, t, r in ((20, "WrongAnswer", ['MsgBox "Try again"']), (222, "GoodAnswer", ["score = score + 1"]), (424, "ShowScore", ["MsgBox score"])):
        p += [arrow(f"M{x + 98} {176 if x != 222 else 210}V256", width=4), box(x, 262, 196, 92, AMBER), text(x + 98, 294, t, size=21, bold=True), f'<text x="{x + 98}" y="330" font-family="Consolas, monospace" font-size="17" text-anchor="middle" fill="{INK}">{r[0].replace("&", "&amp;")}</text>']
    p += [box(20, 376, 600, 84, GREEN), left(40, 410, "score", 24, bold=True), left(130, 410, "is a variable at the top of the code.", 21), left(40, 442, "It keeps its number until you end the show.", 21)]
    write("a-button-runs-a-macro", "A quiz slide with the question What makes bread rise? The button Salt runs the macro WrongAnswer: MsgBox Try again. The button Yeast runs GoodAnswer: score = score + 1. The button Score runs ShowScore: MsgBox score. The variable score is at the top of the code and keeps its number until you end the show", p)


def section_10():
    cover("section-10-the-final-check", "A checklist with green ticks beside a finished slide", [*slide(20, 40, 250, 180, "Ready?", False, 30), text(145, 160, "\u2713", size=80, bold=True, fill="#166534"), *[q for k, t in enumerate(["For everyone", "Small file", "Right size", "Permission"]) for q in (box(290, 40 + k * 56, 174, 46, GREEN), left(300, 69 + k * 56, "\u2713 " + t, 15.5, bold=True))], text(240, 306, "Five minutes that save your day", size=23, bold=True)])
    p = [head("Errors, warnings and tips")]
    for k, (a, b, c, col) in enumerate([("Errors", "Some people cannot use it at all", ["No alt text on a picture", "No title on a slide", "No header row in a table"], RED), ("Warnings", "Hard for many people", ["Weak colours", "A strange reading order", "A video with no captions"], AMBER), ("Tips", "It works, but it can be better", ["The same title on two slides"], BLUE)]):
        y = [56, 214, 372][k]
        p += [box(20, y, 600, [148, 148, 88][k], col), left(38, y + 34, a, 24, bold=True), left(170, y + 34, b, 21)] + [left(60, y + 68 + j * 32, "\u2022 " + t, 21) for j, t in enumerate(c)]
    write("errors-warnings-tips", "The three levels of the Accessibility Checker. Errors: some people cannot use it at all. No alt text on a picture, no title on a slide, no header row in a table. Warnings: hard for many people. Weak colours, a strange reading order, a video with no captions. Tips: it works, but it can be better. The same title on two slides", p)
    p = [head("A caption file is only text"), rect(20, 56, 300, 250), *[left(36, 88 + k * 27, t, 19) for k, t in enumerate(["WEBVTT", "", "00:00.000 --> 00:04.000", "We roast every morning.", "", "00:04.000 --> 00:09.000", "The beans get brown."])], arrow("M330 180H372", width=5), rect(384, 84, 236, 170, "#292524", INK, 3), cup(500, 140, 1.1), rect(400, 212, 204, 32, "#000000", "#000000", 0), text(502, 234, "We roast every morning.", size=17, fill="#ffffff"), text(502, 284, "Second 0 to 4", size=20)]
    p += [text(320, 338, "A table with a header row", size=22, bold=True), *table(20, 352, [120, 120], [["Bean", "Price"], ["Peru", "14.50"]], 44, 20), arrow("M270 396H306", width=4), box(316, 352, 304, 88, GREEN), left(332, 388, "The computer reads:", 20, bold=True), left(332, 420, "\u201cBean: Peru. Price: 14.50\u201d", 20)]
    write("captions-and-header-row", "Left: a caption file with the word WEBVTT, then a time, 0 to 4 seconds, and the words We roast every morning. An arrow goes to a video that shows these words. Below: a table with the header row Bean and Price. The computer reads: Bean: Peru. Price: 14.50", p)
    p = [head("Two PDFs of the same slide")]
    for k, (t, rows, col) in enumerate([("A picture of the slide", ["Nobody can search it.", "A screen reader is silent.", "The words are not sharp."], RED), ("A PDF with tags", ["Title: Our coffee", "List: Peru, Rwanda", "Picture: a red cup"], GREEN)]):
        x = 20 + k * 308
        p += [box(x, 58, 292, 400, col), text(x + 146, 94, t, size=23, bold=True), *slide(x + 26, 112, 240, 150, "Our coffee", False, 23), *([left(x + 50, 198, "\u2022 Peru", 20), left(x + 50, 230, "\u2022 Rwanda", 20)]), cup(x + 178, 206, 0.8), text(x + 146, 302, "What the computer sees:", size=20, bold=True)] + ([text(x + 146, 334, "one big picture", size=22)] if not k else []) + [left(x + 24, (374 if not k else 340) + j * 32, r, 20) for j, r in enumerate(rows)]
    write("a-pdf-with-tags", "Two PDFs of the same slide. The first is only a picture of the slide: nobody can search it, a screen reader is silent, and the words are not sharp. The second has tags. The computer sees a title, Our coffee, a list, Peru and Rwanda, and a picture, a red cup", p)
    p = [head("Why is my file so big?")]
    for k, (t, a, b, how) in enumerate([("Photos", 340, 100, "Compress Pictures"), ("Cropped parts", 150, 0, "Delete cropped areas"), ("Video", 420, 110, "Compress Media")]):
        y = 60 + k * 116
        p += [left(20, y + 24, t, 22, bold=True), left(200, y + 24, how, 20), rect(20, y + 34, a, 26, "#b7472a", "#7f1d1d", 1), left(28 + a, y + 54, "before", 19), rect(20, y + 66, max(b, 5), 26, "#15803d", "#14532d", 1), left(28 + max(b, 5), y + 86, "after", 19)]
    p += [box(20, 412, 600, 50, AMBER), text(320, 444, "Keep one copy in full quality before you do it", size=21, bold=True)]
    write("make-a-file-small", "Three things that make a file big, before and after. Photos: Compress Pictures makes them much smaller. Cropped parts: Delete cropped areas takes them out. Video: Compress Media makes it much smaller. Keep one copy in full quality before you do it", p)
    p = [head("Which size for which screen or paper?")]
    for k, (t, w, h, c) in enumerate([("16:9", 176, 99, "Screens"), ("4:3", 132, 99, "Old projectors"), ("A4", 140, 99, "Paper")]):
        x = [20, 236, 420][k]
        p += [rect(x, 58, w, h, "#ffffff", "#1d4ed8", 4), text(x + w / 2, 116, t, size=26, bold=True), text(x + w / 2, 184, c, size=20)]
    p += [text(320, 224, "From wide to 4:3: two choices", size=22, bold=True)]
    for k, (t, a) in enumerate([("Ensure Fit", "Everything is there, but smaller"), ("Maximize", "Big, but the sides are cut off")]):
        x = 20 + k * 308
        p += [box(x, 238, 292, 224, [GREEN, AMBER][k]), text(x + 146, 268, t, size=22, bold=True), rect(x + 60, 280, 172, 129, "#ffffff", INK, 3, 0)]
        p += [*[q for j, w in enumerate(["One", "Two", "Three"]) for q in (rect(x + 66 + j * 54, 326, 50, 36, "#1d4ed8"), text(x + 91 + j * 54, 350, w, size=17, fill="#ffffff", bold=True))]] if not k else [rect(x + 60, 318, 34, 52, "#1d4ed8", INK, 1, 0), rect(x + 108, 318, 76, 52, "#1d4ed8", INK, 1, 0), text(x + 146, 351, "Two", size=24, fill="#ffffff", bold=True), rect(x + 198, 318, 34, 52, "#1d4ed8", INK, 1, 0)]
        p += [text(x + 146, 440, a, size=18.5)]
    write("slide-size", "Three slide sizes: 16 to 9 for screens, 4 to 3 for old projectors, and A4 for paper. From wide to 4 to 3 there are two choices. Ensure Fit: everything is there, but smaller. Maximize: big, but the sides are cut off", p)
    p = [head("May I use this?")]
    for k, (a, b, c) in enumerate([("I made it", "Use it", GREEN), ("Free licence, such as CC BY", "Use it, and write the credit", GREEN), ("Bought for this use", "Use it, and keep the bill", GREEN), ("Found with a search, no licence", "Do not use it. Ask first", RED), ("A person is in the photo", "Ask the person too", AMBER)]):
        y = 58 + k * 68
        p += [box(20, y, 290, 58, BLUE), text(165, y + 36, a, size=18.5, bold=True), arrow(f"M318 {y + 29}H346", width=3), box(354, y, 266, 58, c), text(487, y + 36, b, size=18.5)]
    p += [rect(20, 408, 600, 54, "#ffffff"), text(320, 442, "Photo: Ines Falk, CC BY 4.0", size=22)]
    write("may-i-use-this", "May I use this? I made it: use it. A free licence such as CC BY: use it, and write the credit. Bought for this use: use it, and keep the bill. Found with a search, no licence: do not use it, ask first. A person is in the photo: ask the person too. An example of a credit: Photo, Ines Falk, CC BY 4.0", p)


def section_11():
    cover("section-11-work-assignments-and-certificate", "Two finished jobs and a certificate", [*slide(20, 40, 180, 116, "Honeybrook", False, 22), text(110, 124, "for managers", size=18), *slide(20, 172, 180, 116, "Clifftop", False, 22), text(110, 256, "for new staff", size=18), arrow("M212 164H258", width=6), rect(270, 60, 190, 210, "#fffbeb", "#b45309", 5), text(365, 106, "Certificate", size=26, bold=True), rect(292, 126, 146, 2, "#b45309", "#b45309", 1), text(365, 168, "Your name", size=22), f'<circle cx="365" cy="222" r="28" fill="#b45309"/>', text(365, 232, "\u2713", size=30, bold=True, fill="#ffffff"), text(240, 322, "Real jobs, real marks", size=23, bold=True)])
    p = [head("Five questions, 25 marks")]
    for k, (a, b) in enumerate([("1. The job", "Is it what the client asked for?"), ("2. The story", "Do the titles tell it? Is the answer first?"), ("3. The slides", "Clear, calm, and in the right colours?"), ("4. For all", "Titles, alt text, strong colours, permission?"), ("5. The file", "Tested, with a good name, in the right place?")]):
        y = 58 + k * 80
        p += [box(20, y, 600, 70, [BLUE, GREEN, AMBER, RED, BLUE][k]), left(38, y + 44, a, 23, bold=True), left(210, y + 44, b, 20)]
    write("how-your-work-is-marked", "Five questions, 5 marks for each. 1 The job: is it what the client asked for? 2 The story: do the titles tell it, and is the answer first? 3 The slides: clear, calm, and in the right colours? 4 For all: titles, alt text, strong colours, permission? 5 The file: tested, with a good name, in the right place?", p)
    p = [head("Good feedback has four parts")]
    for k, (a, b, c) in enumerate([("What is good", "\u201cYour titles tell the story.\u201d", GREEN), ("Where", "\u201cOn slide 3 ...\u201d", BLUE), ("What is not clear yet", "\u201c... I do not see the date.\u201d", AMBER), ("How to repair it", "\u201cWrite it in the last line.\u201d", GREEN)]):
        y = 58 + k * 78
        p += [box(20, y, 600, 66, c), left(38, y + 41, a, 22, bold=True), left(300, y + 41, b, 21)]
    p += [box(20, 382, 292, 80, RED), text(166, 414, "Not: \u201cIt is boring.\u201d", size=21, bold=True), text(166, 444, "Nobody can repair this", size=19), box(328, 382, 292, 80, GREEN), text(474, 414, "Talk about the slide,", size=21, bold=True), text(474, 444, "not about the person", size=21)]
    write("feedback-in-four-parts", "Good feedback has four parts. What is good: your titles tell the story. Where: on slide 3. What is not clear yet: I do not see the date. How to repair it: write it in the last line. Not: it is boring, nobody can repair this. Talk about the slide, not about the person", p)
    p = [head("Your way through a job")]
    for k, (t, m, c) in enumerate([("Read the brief two times", "5 min", BLUE), ("Titles first: the story", "10 min", GREEN), ("Numbers, pictures, buttons", "20 min", AMBER), ("Final check", "10 min", RED), ("Save, close, open again", "5 min", BLUE)]):
        y = 58 + k * 82
        p += [box(60, y, 520, 58, c), left(80, y + 37, t, 22, bold=True), left(470, y + 37, m, 21)] + ([arrow(f"M320 {y + 58}V{y + 81}", width=2)] if k < 4 else [])
    write("the-way-through-a-job", "Your way through a job in five steps. Read the brief two times, 5 minutes. Titles first: the story, 10 minutes. Numbers, pictures, buttons, 20 minutes. Final check, 10 minutes. Save, close, open again, 5 minutes", p)


for _n in range(1, 12):
    if f"section_{_n}" in globals():
        globals()[f"section_{_n}"]()
for _k in list(ALT):
    ALT[_k] = re.sub(r"\s+", " ", ALT[_k])
if __name__ == "__main__":
    print(len(ALT), "diagrams")
