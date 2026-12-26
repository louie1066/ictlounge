"""Draws the SVG diagrams for PowerPoint Advanced into images/powerpoint-advanced/. Run: python3 scripts/make_powerpoint_advanced_diagrams.py
The same look as the other PowerPoint courses: 640 x 480, text 17px or larger, no screenshots. Each section is a function. New file names only."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html_diagrams import AMBER, BLUE, GREEN, INK, LINE, RED, arrow, box, svg, text  # noqa: E402, F401

OUT = Path(__file__).resolve().parent.parent / "images" / "powerpoint-advanced"
OUT.mkdir(parents=True, exist_ok=True)
PP = "#b7472a"
COLS = [BLUE, GREEN, AMBER, RED]
ALT = {}


def write(name, alt, parts, h=480, w=640):
    ALT[name] = alt
    (OUT / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")


def rect(x, y, w, h, fill="#ffffff", line=LINE, sw=2, rx=3, more=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{line}" stroke-width="{sw}" {more}/>'


def path(d, fill="none", line=LINE, sw=3, more=""):
    return f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {more}/>'


def circle(x, y, r, fill="#ffffff", line=LINE, sw=3, more=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{line}" stroke-width="{sw}" {more}/>'


def left(x, y, s, size=20, **kw):
    return text(x, y, s, size=size, anchor="start", **kw)


def head(s, size=26, w=640):
    return text(w / 2, 38, s, size=size, bold=True)


def slide(x, y, w, h, title="", on=False, size=18, fill="#ffffff"):   # a small slide with its title
    return [rect(x, y, w, h, fill, PP if on else LINE, 4 if on else 2)] + ([text(x + w / 2, y + size + 8, title, size=size, bold=True)] if title else [])


def lines(x, y, rows, size=19, step=27, anchor="start", **kw):
    return [text(x, y + k * step, r, size=size, anchor=anchor, **kw) for k, r in enumerate(rows)]


def cards(name, alt, title, items, foot=None):
    """Two to four boxes under each other: [(heading, [one or two lines])]."""
    n = len(items)
    h = (400 - (34 if foot else 0)) // n - 12
    p = [head(title)]
    for k, (a, rows) in enumerate(items):
        y = 62 + k * (h + 12)
        p += [box(24, y, 592, h, COLS[k % 4])]
        gap = 26
        top = y + (h - 28 - gap * len(rows)) / 2 + 24
        p += [left(46, top, a, 23, bold=True), *lines(46, top + 29, rows, 20, gap)]
    write(name, alt, p + ([text(320, 464, foot, size=20, bold=True)] if foot else []))


def pair(name, alt, title, a, b, foot=None):
    """Two boxes beside each other: (heading, [lines], drawing(x, y) or None). The drawing gets the top left corner of a 260 x 170 space."""
    p = [head(title)]
    for x, col, (t, rows, draw) in ((20, BLUE, a), (328, GREEN, b)):
        p += [box(x, 58, 292, 370 if foot else 404, col), text(x + 146, 92, t, size=22, bold=True)] + (draw(x + 16, 108) if draw else [])
        p += lines(x + 146, 310 if draw else 140, rows, 19, 27, "middle")
    write(name, alt, p + ([text(320, 462, foot, size=21, bold=True)] if foot else []))


def cover(name, alt, parts):   # the picture of a section on the course page
    write(name, alt, parts, h=340, w=480)


def fish(x, y, s=1, col="#f59e0b"):
    return f'<g transform="translate({x} {y}) scale({s})">' + path("M0 0C18 -26 56 -26 74 0C56 26 18 26 0 0Z", col, LINE, 3) + path("M70 0L98 -20V20Z", col, LINE, 3) + circle(20, -6, 4, INK, INK, 0) + "</g>"


def person(x, y, col="#94a3b8"):
    return circle(x, y, 13, col) + path(f"M{x - 20} {y + 46}C{x - 20} {y + 12} {x + 20} {y + 12} {x + 20} {y + 46}Z", col)


def section_1():
    cover("section-1-plan-for-a-real-audience", "One presentation about fish, and two audiences: three children and three adults in suits", [
        *slide(130, 22, 220, 132, "Life in the reef", True, 22), fish(190, 106, 1),
        arrow("M190 162L118 210", width=5), arrow("M290 162L362 210", width=5), *[person(x, 236, "#fcd34d") for x in (56, 104, 152)], *[person(x, 236, "#93c5fd") for x in (330, 378, 426)],
        text(104, 320, "School group", size=21, bold=True), text(378, 320, "Sponsors", size=21, bold=True)])
    p = [head("The five jobs in this course")]
    for k, (a, b) in enumerate([("Plan", "people, room and time"), ("Design", "templates, shapes, diagrams"), ("Data", "charts and linked files"), ("Show", "animation, sound, custom shows"), ("Share", "comments, checks, passwords")]):
        y = 60 + k * 84
        p += [box(40, y, 560, 52, COLS[k % 4]), left(64, y + 35, f"{k + 1}. {a}", 25, bold=True), left(220, y + 34, b, 21)] + ([arrow(f"M320 {y + 53}V{y + 80}", width=4)] if k < 4 else [])
    write("five-jobs", "The five jobs in this course, from top to bottom. 1 Plan: people, room and time. 2 Design: templates, shapes, diagrams. 3 Data: charts and linked files. 4 Show: animation, sound, custom shows. 5 Share: comments, checks, passwords", p)
    pair("one-topic-two-audiences", "The same topic for two audiences. Children aged 8 get easy words and pictures: An octopus has three hearts. Sponsors get facts and costs: The new tank costs 40,000", "One topic, two audiences",
         ("Children, 8 years old", ["Easy words, big pictures", "They know very little", "They want fun", "10 minutes"], lambda x, y: [*slide(x, y, 260, 150, "Three hearts!", size=23), fish(x + 80, y + 98, 1.2)]),
         ("Sponsors", ["Facts, costs and results", "They know the aquarium", "They want a reason to help", "20 minutes"], lambda x, y: [*slide(x, y, 260, 150, "A new tank", size=23), *lines(x + 20, y + 76, ["\u2022 Cost: 40,000", "\u2022 Opens in May"], 21, 32)]))
    p = [head("Check the room before the day"), rect(150, 70, 340, 180, "#e2e8f0"), *slide(210, 86, 220, 124, "Your slides", True, 23), rect(280, 212, 80, 12, "#64748b"), circle(190, 92, 14, "#fde68a"), circle(450, 92, 14, "#fde68a")]
    p += [q for k, (a, b) in enumerate([("Light", "Can you turn it off?"), ("Size", "Can the last row read it?"), ("Sound", "Are there speakers?"), ("Internet", "Is there Wi-Fi?"), ("Cable", "Does it fit your laptop?"), ("Backup", "Is a copy with you?")])
          for q in (box(16 + k % 3 * 206, 270 + k // 3 * 100, 196, 86, COLS[k % 4], rx=10), text(114 + k % 3 * 206, 304 + k // 3 * 100, a, size=22, bold=True), text(114 + k % 3 * 206, 334 + k // 3 * 100, b, size=17))]
    write("check-the-room", "A room with a big screen and lamps, and six questions. Light: can you turn it off? Size: can the last row read it? Sound: are there speakers? Internet: is there Wi-Fi? Cable: does it fit your laptop? Backup: is a copy with you?", p)
    p = [head("Ten minutes: how many slides?")]
    for k, (n, words, col) in enumerate([(5, "5 slides: 2 minutes each. Good for a talk with questions", GREEN), (10, "10 slides: 1 minute each. The most for a calm talk", AMBER), (20, "20 slides: 30 seconds each. You will rush", RED)]):
        y = 70 + k * 128
        w = 580 / n
        p += [rect(30 + i * w + 2, y, w - 4, 62, col[0], col[1]) for i in range(n)] + [left(30, y + 92, words, 21, bold=not k)]
    write("time-and-slides", "Ten minutes shown as three bars. 5 slides: 2 minutes each, good for a talk with questions. 10 slides: 1 minute each, the most for a calm talk. 20 slides: 30 seconds each, you will rush", p)
    p = [head("Sections keep a long presentation tidy")]
    y = 64
    for k, (n, slides_) in enumerate([("Welcome", ["Tidewater Aquarium"]), ("Our animals", ["The octopus", "The penguins", "The jellyfish"]), ("Your visit", ["Opening times"])]):
        p += [rect(150, y, 340, 32, COLS[k][0], COLS[k][1], 3), path(f"M164 {y + 12}l8 9l8 -9", "none", INK, 3), left(192, y + 23, n, 20, bold=True)]
        y += 38
        for s in slides_:
            p += [rect(190, y, 300, 44), text(340, y + 29, s, size=20)]
            y += 50
        y += 10
    write("sections-in-a-presentation", "The slide list of a presentation with three named sections. Welcome has one slide, Tidewater Aquarium. Our animals has three slides: the octopus, the penguins, the jellyfish. Your visit has one slide, Opening times", p)
    pair("not-by-colour-alone", "Two lists of tanks. On the left only a red or a green dot shows if a tank is open, so some people cannot tell. On the right each tank also has a word, Open or Closed, and a tick or a cross", "Never use colour alone",
         ("Colour only", ["Some people see", "two dots that look", "the same"], lambda x, y: [rect(x, y, 260, 160), *[q for k, (t, c) in enumerate([("Reef", "#16a34a"), ("Shark tank", "#dc2626"), ("Touch pool", "#16a34a")]) for q in (left(x + 20, y + 44 + k * 44, t, 22), circle(x + 222, y + 36 + k * 44, 12, c, c))]]),
         ("Colour and a word", ["The word and the sign", "say it too", "Everyone can tell"], lambda x, y: [rect(x, y, 260, 160), *[q for k, (t, w, c) in enumerate([("Reef", "\u2713 Open", "#166534"), ("Shark tank", "\u2717 Closed", "#b91c1c"), ("Touch pool", "\u2713 Open", "#166534")]) for q in (left(x + 14, y + 44 + k * 44, t, 21), left(x + 142, y + 44 + k * 44, w, 21, bold=True, fill=c))]]))


for _n in range(1, 12):
    if f"section_{_n}" in globals():
        globals()[f"section_{_n}"]()
for _k in list(ALT):
    ALT[_k] = re.sub(r"\s+", " ", ALT[_k])
if __name__ == "__main__":
    print(len(ALT), "diagrams")
