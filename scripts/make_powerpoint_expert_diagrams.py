"""Draws the SVG diagrams for PowerPoint Expert into images/powerpoint-expert/. Run: python3 scripts/make_powerpoint_expert_diagrams.py
The drawing functions and the look are those of scripts/make_powerpoint_advanced_diagrams.py. Each section is a function. New file names only."""
import re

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


for _n in range(1, 12):
    if f"section_{_n}" in globals():
        globals()[f"section_{_n}"]()
for _k in list(ALT):
    ALT[_k] = re.sub(r"\s+", " ", ALT[_k])
if __name__ == "__main__":
    print(len(ALT), "diagrams")
