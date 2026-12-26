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


for _n in range(1, 12):
    if f"section_{_n}" in globals():
        globals()[f"section_{_n}"]()
for _k in list(ALT):
    ALT[_k] = re.sub(r"\s+", " ", ALT[_k])
if __name__ == "__main__":
    print(len(ALT), "diagrams")
