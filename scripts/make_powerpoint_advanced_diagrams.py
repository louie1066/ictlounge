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


def dash(x, y, w, h, s, size=18):   # a placeholder
    return [rect(x, y, w, h, "#f1f5f9", "#64748b", 2, 3, 'stroke-dasharray="7 5"'), text(x + w / 2, y + h / 2 + size / 3, s, size=size)]


def section_2():
    cover("section-2-layouts-masters-and-templates", "A template file makes three presentations with the same look", [
        *slide(24, 90, 170, 110, "", True), rect(24, 90, 14, 110, PP, PP, 0), *dash(48, 104, 134, 28, "Title", 17), *dash(48, 140, 62, 48, "Text", 17), *dash(118, 140, 64, 48, "Picture", 17), text(109, 232, "Template", size=22, bold=True), text(109, 260, ".potx", size=20),
        *[arrow(f"M206 {145}L286 {y}", width=5) for y in (72, 145, 222)], *[q for y, n in ((26, "Honey"), (120, "Salt"), (214, "Pepper")) for q in (*slide(300, y, 156, 84, n, False, 20), rect(300, y, 12, 84, PP, PP, 0), rect(326, y + 40, 50, 32, "#e2e8f0", "#94a3b8"), rect(388, y + 40, 54, 32, "#fde68a", "#94a3b8"))]])
    p = [head("Slide Master view"), rect(20, 60, 190, 396, "#e2e8f0"), rect(36, 76, 158, 92, "#ffffff", PP, 4), text(115, 116, "Slide master", size=19, bold=True), text(115, 144, "for every slide", size=17)]
    p += [q for k, n in enumerate(["Title Slide", "Two Content", "Photo Left"]) for q in (rect(62, 186 + k * 88, 132, 74, "#ffffff" if k < 2 else GREEN[0], LINE if k < 2 else GREEN[1], 2 if k < 2 else 4), text(128, 230 + k * 88, n, size=18, bold=k == 2))]
    p += [rect(240, 60, 380, 232), *dash(258, 76, 344, 48, "Title", 21), *dash(258, 136, 164, 138, "Picture", 21), *dash(438, 136, 164, 138, "Text", 21), text(430, 332, "Your own layout: Photo Left", size=23, bold=True), *lines(430, 370, ["You choose the name, the boxes", "and their places.", "Then every slide can use it."], 20, 28, "middle")]
    write("your-own-layout", "Slide Master view. On the left are the slide master and three layouts: Title Slide, Two Content and a new one called Photo Left. On the right is the new layout: a title, a picture placeholder on the left and a text placeholder on the right", p)
    p = [head("Which placeholder do you need?")]
    for k, (n, a) in enumerate([("Text", "only words"), ("Picture", "only a picture, cropped to fit"), ("Chart or Table", "opens the chart or table box"), ("Content", "words, picture, chart or table")]):
        y = 60 + k * 102
        p += [*dash(30, y, 210, 82, n, 22), left(266, y + 48, a, 22)]
    write("kinds-of-placeholders", "Four kinds of placeholders. Text: only words. Picture: only a picture, cropped to fit. Chart or Table: opens the chart or table box. Content: words, picture, chart or table", p)
    pair("hide-background-graphics", "The same slide twice. On the left the logo and the side line of the master cover a big photo. On the right Hide Background Graphics is on, so only the photo shows", "Hide Background Graphics",
         ("Off", ["The line and the logo", "from the master", "are on the slide"], lambda x, y: [rect(x, y, 260, 160, "#93c5fd"), fish(x + 90, y + 84, 1.2), rect(x, y, 16, 160, PP, PP, 0), circle(x + 232, y + 26, 18, "#fde68a")]),
         ("On", ["They are gone,", "on this slide or", "on this layout only"], lambda x, y: [rect(x, y, 260, 160, "#93c5fd"), fish(x + 90, y + 84, 1.2)]))
    p = [head("Theme colours: change one, change all")]
    for x, col, n in ((20, "#156082", "Before: Accent 1 is teal"), (328, "#9a3412", "After: Accent 1 is orange")):
        p += [rect(x, 64, 292, 250), rect(x + 24, 90, 244, 26, col, col), rect(x + 24, 140, 70, 60, col, INK), circle(x + 146, 170, 32, col, INK), *[rect(x + 196 + i * 26, 240 - h, 20, h, col, col) for i, h in enumerate((40, 66, 90))], text(x + 146, 290, "Title, shapes, chart", size=19), text(x + 146, 350, n, size=20, bold=True)]
    p += [box(80, 380, 480, 72, AMBER), *lines(320, 410, ["You change the colour in one place.", "Objects with a standard colour stay the same."], 19, 27, "middle")]
    write("theme-colours", "Two slides with a title, shapes and a chart. Before, Accent 1 is teal and all of them are teal. After, Accent 1 is orange and all of them are orange. Objects with a standard colour stay the same", p)
    p = [head("One file, two slide masters")]
    for y, col, n, sl in ((66, BLUE, "Master 1", ["1 Welcome", "2 Prices"]), (266, GREEN, "Master 2: Kids", ["3 Games", "4 Quiz"])):
        p += [box(20, y, 190, 172, col), text(115, y + 80, n, size=22, bold=True), text(115, y + 112, "colours, fonts, logo", size=17), arrow(f"M218 {y + 86}H268", width=5)]
        p += [q for k, s in enumerate(sl) for q in (rect(286 + k * 170, y + 22, 154, 104, col[0], col[1], 3), text(363 + k * 170, y + 82, s, size=20, bold=True))] + [text(448, y + 158, "These slides follow it", size=19)]
    write("two-masters", "One file with two slide masters. Slides 1 and 2, Welcome and Prices, follow Master 1. Slides 3 and 4, Games and Quiz, follow Master 2, called Kids, with other colours", p)
    pair("handout-and-notes-master", "Two printed pages. The handout page has a header, a date, three slides, a footer and a page number that come from the handout master. The notes page has one slide and big notes that come from the notes master", "Two more masters, for paper",
         ("Handout master", ["Header, footer, date and", "page number on every", "page for the audience"], lambda x, y: [rect(x + 60, y, 140, 172), left(x + 66, y + 20, "Header", 17), text(x + 194, y + 20, "Date", size=17, anchor="end"), *[rect(x + 88, y + 28 + k * 40, 84, 34, "#e2e8f0") for k in range(3)], left(x + 66, y + 166, "Footer", 17), text(x + 194, y + 166, "1", size=17, anchor="end")]),
         ("Notes master", ["Size and look of the", "notes that the speaker", "prints"], lambda x, y: [rect(x + 60, y, 140, 172), rect(x + 84, y + 14, 92, 56, "#e2e8f0"), *lines(x + 72, y + 100, ["Say hello.", "Show the", "map."], 21, 26)]))
    pair("template-or-theme", "A template, .potx, has the design and also slides with instructions. A theme, .thmx, has only colours, fonts and effects", "Template or theme?",
         ("Template (.potx)", ["The design, the layouts", "and slides with", "instructions to fill in", "File > New starts from it"], lambda x, y: [*slide(x + 20, y, 220, 130, "Your title here", True, 22), text(x + 130, y + 76, "Add three points.", size=19), text(x + 130, y + 106, "Use a real photo.", size=19)]),
         ("Theme (.thmx)", ["Only colours, fonts", "and effects", "", "Design > Themes uses it"], lambda x, y: [*[rect(x + 20 + k * 38, y + 14, 30, 44, c) for k, c in enumerate(("#156082", "#b7472a", "#fcd34d", "#166534", "#6b21a8", "#64748b"))], text(x + 130, y + 112, "Aa Bb Cc", size=34, bold=True)]))


def star(x, y, r, fill="#fcd34d", op=1):
    import math
    return path("M" + "L".join(f"{x + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5):.1f} {y - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5):.1f}" for i in range(10)) + "Z", fill, LINE, 3, f'fill-opacity="{op}"')


GRAD = '<defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bae6fd"/><stop offset="1" stop-color="#075985"/></linearGradient><pattern id="wood" width="60" height="16" patternUnits="userSpaceOnUse"><rect width="60" height="16" fill="#8a5a2b"/><path d="M0 4C20 0 40 8 60 4M0 12C20 8 40 16 60 12" fill="none" stroke="#5c3a17" stroke-width="2"/></pattern></defs>'


def section_3():
    cover("section-3-shapes-and-pictures", "A moon, a moth and a lamp with soft colours, a shadow and a see-through light", [
        GRAD, rect(20, 20, 440, 300, "url(#g1)"), circle(390, 80, 36, "#fef9c3"), path("M110 60L30 300H250L150 60Z", "#fde68a", "none", 0, 'fill-opacity="0.55"'), rect(104, 36, 54, 28, "#334155"),
        *[path(d, "#c4b5fd", LINE, 3) for d in ("M282 190C240 130 200 150 214 196C222 222 258 220 282 204Z", "M282 190C324 130 364 150 350 196C342 222 306 220 282 204Z")], path("M282 170V226", "none", INK, 7)])
    p = [GRAD, head("Four kinds of fill")]
    for k, (n, f, s) in enumerate([("Solid", "#156082", "One colour"), ("Gradient", "url(#g1)", "Slowly from one colour to another"), ("Texture", "url(#wood)", "A small picture that repeats"), ("Transparent, 60%", "#156082", "You can see what is behind it")]):
        x, y = 20 + k % 2 * 308, 58 + k // 2 * 208
        p += ([text(x + 146, y + 80, "Behind", size=40, bold=True)] if k == 3 else []) + [rect(x + 40, y, 212, 120, f, INK, 2, 3, 'fill-opacity="0.4"' if k == 3 else ""), text(x + 146, y + 150, n, size=22, bold=True), text(x + 146, y + 178, s, size=17)]
    write("four-kinds-of-fill", "Four kinds of fill. Solid: one colour. Gradient: slowly from one colour to another. Texture: a small picture that repeats, here wood. Transparent, 60 percent: you can see what is behind the shape", p)
    p = [head("Effects make a shape look real")]
    for k, (n, s) in enumerate([("Shadow", "It seems to float"), ("Bevel", "It has raised edges"), ("Rotation", "You see it from the side")]):
        x = 20 + k * 206
        p += [box(x, 60, 188, 300, COLS[k]), text(x + 94, 280, n, size=23, bold=True), text(x + 94, 316, s, size=17)]
    p += [rect(56, 124, 128, 90, "#64748b", "none", 0, 3, 'fill-opacity="0.45"'), rect(46, 110, 128, 90, "#156082", INK), rect(256, 110, 128, 90, "#156082", INK), path("M256 110H384L372 122H268V188L256 200Z", "#7dd3fc", "none", 0, 'fill-opacity="0.7"'), path("M384 110V200H256L268 188H372V122Z", "#0a3041", "none", 0, 'fill-opacity="0.7"'), path("M470 96L580 122V194L470 216Z", "#156082", INK, 2)]
    write("shadow-bevel-rotation", "Three effects on a blue rectangle. Shadow: it seems to float. Bevel: it has raised edges. Rotation: you see it from the side", p + [box(80, 384, 480, 72, AMBER), *lines(320, 414, ["One effect is enough.", "Use the same one on every shape."], 19, 27, "middle")])
    p = [head("Format Painter copies the look")]
    p += [rect(40, 90, 170, 100, "#7e22ce", INK, 5, 14), text(125, 148, "Owl", size=26, bold=True, fill="#ffffff"), rect(430, 90, 170, 100, "#e2e8f0", LINE, 2), text(515, 148, "Moth", size=22), arrow("M226 140H414", width=5), text(320, 124, "copy the look", size=19)]
    p += [rect(40, 270, 170, 100, "#7e22ce", INK, 5, 14), text(125, 328, "Owl", size=26, bold=True, fill="#ffffff"), rect(430, 270, 170, 100, "#7e22ce", INK, 5, 14), text(515, 328, "Moth", size=26, bold=True, fill="#ffffff"), text(320, 326, "After", size=22, bold=True), *lines(320, 420, ["Colour, outline, font and effects are copied.", "The words, the size and the place stay."], 20, 28, "middle")]
    write("format-painter", "Before: a purple box with the word Owl and a grey box with the word Moth. Format Painter copies the look. After: the Moth box is purple too, with the same outline and font. The words, the size and the place stay", p)
    p = [head("The same picture, four looks")]
    for k, (n, sky, sea, sun, op) in enumerate([("Original", "#93c5fd", "#0369a1", "#fcd34d", 1), ("Brightness +40%", "#dbeafe", "#38bdf8", "#fef08a", 1), ("Grayscale", "#cbd5e1", "#64748b", "#e5e7eb", 1), ("Washout", "#e6f0fd", "#bfd9e8", "#fdf6dc", 1)]):
        x, y = 40 + k % 2 * 300, 56 + k // 2 * 206
        p += [rect(x, y, 260, 150, sky), circle(x + 200, y + 40, 22, sun, "none", 0), path(f"M{x} {y + 96}Q{x + 65} {y + 76} {x + 130} {y + 96}T{x + 260} {y + 96}V{y + 150}H{x}Z", sea, "none", 0), rect(x, y, 260, 150, "none"), text(x + 130, y + 180, n, size=21, bold=True)]
    write("picture-colours", "The same picture of the sea with four looks: the original, brightness plus 40 percent, grayscale, and washout, which is very pale and good behind text", p)
    p = [head("Lines that help, and equal spaces"), rect(40, 60, 560, 250)]
    p += [path(f"M{40 + i * 40} 60V310", "none", "#cbd5e1", 1) for i in range(1, 14)] + [path(f"M40 {60 + i * 40}H600", "none", "#cbd5e1", 1) for i in range(1, 7)] + [path("M320 60V256M40 185H600", "none", "#c2410c", 3, 'stroke-dasharray="10 6"')]
    p += [rect(97.5 + i * 169, 145, 107, 80, "#156082", INK) for i in range(3)] + [*[path(f"M{a} 262H{b}", "none", RED[1], 3) for a, b in ((42, 95), (207, 264), (376, 433), (545, 598))], text(320, 292, "The four spaces are the same", size=18, bold=True)]
    write("guides-and-equal-spaces", "A slide with a grey grid, two orange guides through the middle and three boxes. The spaces between the boxes and at the two edges are all the same. Gridlines and guides never show in the slide show", p + lines(320, 352, ["Grey: gridlines. Orange: guides. You can drag a guide.", "Align to Slide: the edges of the slide count too.", "Nobody sees these lines in the slide show."], 20, 30, "middle"))
    pair("svg-to-shapes", "On the left an .svg drawing of a fish: one object, with one colour setting. On the right the same drawing after Convert to Shape: the body, the tail and the fin are separate shapes, and the tail has another colour", "Convert to Shape",
         ("An .svg drawing", ["One object", "It stays sharp", "at every size"], lambda x, y: [rect(x, y, 260, 160), fish(x + 60, y + 86, 1.5)]),
         ("After Convert to Shape", ["Many shapes", "Click one part and", "change its colour"], lambda x, y: [rect(x, y, 260, 160), path(f"M{x + 40} {y + 84}C{x + 66} {y + 44} {x + 122} {y + 44} {x + 148} {y + 84}C{x + 122} {y + 124} {x + 66} {y + 124} {x + 40} {y + 84}Z", "#f59e0b"), circle(x + 70, y + 74, 6, INK, INK, 0), path(f"M{x + 166} {y + 84}L{x + 210} {y + 52}V{y + 116}Z", "#2563eb")]))
    cards("which-picture-file", "Which file type? .png: drawings and logos, the background can be see-through. .jpg: photos, small files, no see-through background. .gif: few colours, can move. .svg: drawings that stay sharp at every size", "Which file type?",
          [(".png", ["Drawings, logos. The background can be see-through"]), (".jpg", ["Photos. Small files, no see-through background"]), (".gif", ["Only 256 colours. It can move"]), (".svg", ["Drawings that stay sharp at every size"])])


def node(x, y, w, h, s, fill="#156082", size=19, rx=10):
    return [rect(x, y, w, h, fill, INK, 2, rx), text(x + w / 2, y + h / 2 + size * 0.36, s, size=size, bold=True, fill="#ffffff")]


def term(x, y, w, h, s, size=19):
    return node(x, y, w, h, s, "#166534", size, h / 2)


def diamond(x, y, w, h, s, size=19):
    return [path(f"M{x + w / 2} {y}L{x + w} {y + h / 2}L{x + w / 2} {y + h}L{x} {y + h / 2}Z", "#9a3412", INK, 2), text(x + w / 2, y + h / 2 + 7, s, size=size, bold=True, fill="#ffffff")]


def section_4():
    cover("section-4-smartart-and-flowcharts", "A flowchart: start, a question with the answers yes and no, and two next steps", [
        *term(150, 18, 180, 50, "Start", 22), arrow("M240 70V104", width=5), *diamond(130, 108, 220, 116, "Raining?", 22), path("M130 166H86V240", "none", LINE, 5), path("M350 166H394V240", "none", LINE, 5),
        path("M76 236L86 254L96 236Z", LINE, LINE, 2), path("M384 236L394 254L404 236Z", LINE, LINE, 2), text(108, 152, "Yes", size=22, bold=True), text(372, 152, "No", size=22, bold=True), *node(16, 256, 150, 60, "Big tent", size=22), *node(314, 256, 150, 60, "Field", size=22)])
    p = [head("Which diagram do you need?")]
    for k, (n, s) in enumerate([("Process", "Steps in an order"), ("Cycle", "The last step leads to the first"), ("Hierarchy", "Who is above whom"), ("Pyramid", "The base is the biggest part")]):
        x, y = 20 + k % 2 * 306, 56 + k // 2 * 212
        p += [box(x, y, 294, 200, COLS[k]), text(x + 147, y + 158, n, size=22, bold=True), text(x + 147, y + 184, s, size=18)]
        f = "#156082"
        if k == 0:
            p += [rect(x + 24 + i * 90, y + 44, 64, 56, f, INK) for i in range(3)] + [arrow(f"M{x + 90 + i * 90} {y + 72}H{x + 112 + i * 90}", width=4) for i in range(2)]
        elif k == 1:
            p += [path(f"M{x + 147} {y + 26}a48 48 0 1 1 -1 0", "none", LINE, 5)] + [circle(x + 147 + a, y + 74 + b, 19, f, INK, 2) for a, b in ((0, -48), (42, 24), (-42, 24))]
        elif k == 2:
            p += [path(f"M{x + 147} {y + 50}V{y + 72}M{x + 67} {y + 88}V{y + 72}H{x + 227}V{y + 88}M{x + 147} {y + 72}V{y + 88}", "none", LINE, 3), rect(x + 112, y + 20, 70, 32, f, INK)] + [rect(x + 34 + i * 80, y + 88, 66, 32, f, INK) for i in range(3)]
        else:
            p += [path(f"M{x + 147} {y + 14}L{x + 171} {y + 50}H{x + 123}Z", f, "#fff", 3), path(f"M{x + 123} {y + 50}H{x + 171}L{x + 195} {y + 86}H{x + 99}Z", f, "#fff", 3), path(f"M{x + 99} {y + 86}H{x + 195}L{x + 219} {y + 124}H{x + 75}Z", f, "#fff", 3)]
    write("which-smartart", "Which diagram do you need? Process: steps in an order. Cycle: the last step leads to the first. Hierarchy: who is above whom. Pyramid: the base is the biggest part", p)
    p = [head("Type on the left, see it on the right"), rect(20, 70, 230, 300, "#f8fafc"), left(38, 104, "Text Pane", 21, bold=True)] + [left(38, 150 + i * 44, "\u2022 " + s, 21) for i, s in enumerate(["Hear it", "Play it", "Share it"])]
    p += [arrow("M258 200H296", width=5)] + [n for i, s in enumerate(["Hear it", "Play it", "Share it"]) for n in node(306 + i * 112, 160, 96, 80, s, size=18)] + [arrow(f"M{403 + i * 112} 200H{416 + i * 112}", width=3) for i in range(2)]
    write("text-pane", "The Text Pane on the left has the lines Hear it, Play it and Share it. On the right the diagram has the same three words in three boxes with arrows. Enter makes a new shape, Tab goes one level down, Shift and Tab goes one level up", p + [*lines(320, 410, ["Enter: a new shape. Tab: one level down.", "Shift + Tab: one level up."], 21, 32, "middle")])
    pair("list-to-smartart", "Before: a slide with three bullets, Come, Listen, Dance. After Convert to SmartArt: the same three words in three boxes with arrows", "Convert to SmartArt",
         ("A list", ["Three bullets", "Nobody sees that", "the order matters"], lambda x, y: [rect(x, y, 260, 160)] + [left(x + 30, y + 46 + i * 42, "\u2022 " + s, 23) for i, s in enumerate(["Come", "Listen", "Dance"])]),
         ("A process", ["The arrows show", "the order", "at once"], lambda x, y: [rect(x, y, 260, 160)] + [n for i, s in enumerate(["Come", "Listen", "Dance"]) for n in node(x + 8 + i * 84, y + 50, 72, 60, s, size=18)] + [path(f"M{x + 82 + i * 84} {y + 72}L{x + 90 + i * 84} {y + 80}L{x + 82 + i * 84} {y + 88}", "none", INK, 3) for i in range(2)]))
    p = [head("Promote and Demote"), *node(240, 62, 160, 54, "Leader"), path("M320 116V140M130 160V140H510V160M320 140V160", "none", LINE, 3), *node(50, 160, 160, 54, "Music"), *node(240, 160, 160, 54, "Food"), *node(430, 160, 160, 54, "Tickets"), path("M130 214V256", "none", LINE, 3), *node(50, 256, 160, 54, "Whistle class", "#6b21a8", 18),
         arrow("M236 300H226V236", width=4), left(246, 292, "Demote: one level down.", 20), left(246, 320, "It goes under the shape before it.", 20)]
    write("promote-demote", "An organization chart. Leader is at the top. Under it are Music, Food and Tickets. Whistle class is one level lower, under Music. Demote moves a shape one level down, under the shape before it. Promote moves it one level up", p + [box(60, 366, 520, 84, AMBER), *lines(320, 400, ["Promote: one level up.", "Add Shape After: a new shape on the same level."], 20, 30, "middle")])
    p = [head("Three shapes are enough")]
    for k, (n, s) in enumerate([("Terminator", "Start and end"), ("Process", "One step: do something"), ("Decision", "A question: yes or no")]):
        y = 66 + k * 132
        p += [box(20, y, 600, 120, COLS[k]), left(280, y + 56, n, 24, bold=True), left(280, y + 88, s, 20)] + (term(50, y + 34, 190, 54, "Start") if k == 0 else node(50, y + 30, 190, 62, "Open the gate", size=20, rx=2) if k == 1 else diamond(45, y + 8, 200, 104, "Ticket?"))
    write("flowchart-shapes", "Three shapes are enough for a flowchart. Terminator: start and end. Process, a rectangle: one step, do something. Decision, a diamond: a question with yes or no", p)
    p = [head("Joined, or only near?")]
    for x, t, on in ((20, "A connector", True), (328, "A free line", False)):
        p += [box(x, 58, 292, 330, GREEN if on else RED), text(x + 146, 92, t, size=22, bold=True), *node(x + 20, 120, 110, 52, "Gate", size=20), *node(x + 160, 226, 110, 52, "Stage", size=20), path(f"M{x + 160} 252H{x + 150}", "none", "none", 0)]
        p += [arrow(f"M{x + 75} 172V252H{x + 157}" if on else f"M{x + 75} 200V282H{x + 130}", width=4)] + ([circle(x + 75, 172, 7, "#16a34a", "#fff", 2), circle(x + 160, 252, 7, "#16a34a", "#fff", 2)] if on else [])
        p += lines(x + 146, 328, ["Move a shape:", "the line follows"] if on else ["Move a shape:", "the line stays behind"], 20, 28, "middle")
    write("joined-or-near", "On the left a connector: green points show that the line is joined to the boxes Gate and Stage. Move a shape and the line follows. On the right a free line: it ends near the boxes. Move a shape and the line stays behind", p + [text(320, 436, "Green points: the line is joined.", size=21, bold=True)])
    p = [head("Three kinds of connector")]
    for k, (n, s) in enumerate([("Straight", "The shortest way"), ("Elbow", "Tidy corners"), ("Curved", "A soft bend")]):
        x = 20 + k * 206
        p += [box(x, 60, 188, 330, COLS[k]), rect(x + 16, 90, 70, 44, "#156082", INK), rect(x + 102, 226, 70, 44, "#156082", INK)]
        p += [arrow(f"M{x + 51} 136L{x + 126} 221", width=4) if k == 0 else arrow(f"M{x + 51} 136V180H{x + 137}V221", width=4) if k == 1 else arrow(f"M{x + 51} 136C{x + 51} 196 {x + 137} 160 {x + 137} 221", width=4), text(x + 94, 320, n, size=23, bold=True), text(x + 94, 352, s, size=18)]
    write("three-connectors", "Three kinds of connector between the same two boxes. Straight: the shortest way. Elbow: tidy corners. Curved: a soft bend. Use one kind in the whole flowchart", p + [text(320, 436, "Use one kind in the whole flowchart.", size=21, bold=True)])


def bars(x, y, w, h, vals, fill="#156082", gap=0.5, one=None):   # columns that stand on the line y + h
    band = w / len(vals)
    b = band / (1 + gap)
    return [rect(x + i * band + (band - b) / 2, y + h - v * h, b, v * h, (one[1] if one and one[0] == i else fill), INK, 2, 0) for i, v in enumerate(vals)] + [path(f"M{x} {y + h}H{x + w}", "none", INK, 3)]


def curve(x, y, w, h, vals, col="#c2570c", sw=5):
    pts = [(x + w / len(vals) * (i + 0.5), y + h - v * h) for i, v in enumerate(vals)]
    return [path("M" + "L".join(f"{a} {b}" for a, b in pts), "none", col, sw)] + [circle(a, b, 7, col, "#fff", 2) for a, b in pts]


def berry(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">' + circle(50, 58, 38, "#ea580c", INK, 3) + path("M50 22L30 8L46 10L50 0L56 10L72 8Z", "#166534", INK, 2) + circle(36, 48, 7, "#fdba74", "none", 0) + "</g>"


def section_5():
    cover("section-5-charts-that-make-a-point", "A chart with four grey columns and one orange column, and a line above them", [
        rect(20, 20, 440, 300, "#ffffff", LINE, 3), *bars(60, 60, 360, 220, [0.35, 0.45, 0.9, 0.5], "#94a3b8", 0.6, (2, "#c2410c")), *curve(60, 40, 360, 200, [0.55, 0.62, 0.95, 0.7], "#156082", 6)])
    p = [head("Two series, two questions"), rect(20, 56, 600, 300), *bars(80, 80, 470, 220, [0.35, 0.5, 0.85, 0.6]), *curve(80, 80, 470, 220, [0.55, 0.62, 0.95, 0.75])]
    p += [text(80 + 117.5 * (i + 0.5), 332, m, size=20) for i, m in enumerate(["May", "June", "July", "Aug"])] + [rect(60, 380, 26, 26, "#156082"), left(98, 401, "Columns: how many visitors?", 21), path("M56 434H90", "none", "#c2570c", 6), left(98, 441, "Line: how does the heat change?", 21)]
    write("combo-chart", "A combo chart for May to August. The columns show how many visitors came. The line shows how the heat changes. Both are highest in July", p)
    pair("one-axis-or-two", "On the left one axis from 0 to 900: the line for the temperature is flat at the bottom. On the right the temperature has its own axis from 0 to 30 on the right side, and the line goes up and down", "The line needs its own axis",
         ("One axis", ["Visitors: hundreds", "Heat: only 15 to 28", "The line looks flat"], lambda x, y: [rect(x, y, 260, 170), left(x + 4, y + 24, "900", 17), left(x + 18, y + 152, "0", 17), *bars(x + 40, y + 16, 210, 134, [0.4, 0.55, 0.9]), *curve(x + 40, y + 16, 210, 134, [0.05, 0.06, 0.08])]),
         ("Secondary axis", ["Its own numbers", "on the right", "Now you see it"], lambda x, y: [rect(x, y, 260, 170), left(x + 4, y + 24, "900", 17), left(x + 18, y + 152, "0", 17), text(x + 243, y + 24, "30", size=17), text(x + 243, y + 152, "0", size=17), *bars(x + 40, y + 16, 180, 134, [0.4, 0.55, 0.9]), *curve(x + 40, y + 16, 180, 134, [0.5, 0.65, 0.93])]))
    p = [head("Gap Width and Series Overlap")]
    for k, (n, g) in enumerate([("Gap Width 300%", 3), ("Gap Width 50%", 0.5)]):
        x = 20 + k * 308
        p += [box(x, 56, 292, 176, COLS[k]), *bars(x + 20, 76, 252, 110, [0.5, 0.9, 0.7], gap=g), text(x + 146, 220, n, size=20, bold=True)]
    for k, (n, lap) in enumerate([("Overlap 0%", 0), ("Overlap 40%", 0.4)]):
        x = 20 + k * 308
        p += [box(x, 246, 292, 176, COLS[k + 2])]
        for i, (a, b) in enumerate([(0.5, 0.8), (0.9, 0.6)]):
            q = x + 34 + i * 126
            p += [rect(q, 376 - 110 * a, 44, 110 * a, "#156082", INK, 2, 0), rect(q + 44 * (1 - lap), 376 - 110 * b, 44, 110 * b, "#c2570c", INK, 2, 0)]
        p += [path(f"M{x + 20} 376H{x + 272}", "none", INK, 3), text(x + 146, 410, n, size=20, bold=True)]
    write("gap-and-overlap", "Four small charts. Gap Width 300 percent: thin columns with wide gaps. Gap Width 50 percent: wide columns with small gaps. Overlap 0 percent: the two series touch. Overlap 40 percent: the second series is partly in front of the first", p + [text(320, 458, "A small gap makes wide columns.", size=21, bold=True)])
    pair("stretch-or-stack", "On the left Stretch: one long, pulled berry fills each column. On the right Stack and Scale: small round berries stand on each other, five in the first column and three in the second", "A picture in a column",
         ("Stretch", ["One picture", "is pulled long"], lambda x, y: [rect(x, y, 260, 170), f'<g transform="translate({x + 50} {y + 14}) scale(0.5 1.5)">' + berry(0, 0) + "</g>", f'<g transform="translate({x + 160} {y + 72}) scale(0.5 0.9)">' + berry(0, 0) + "</g>", path(f"M{x + 14} {y + 162}H{x + 246}", "none", INK, 3)]),
         ("Stack and Scale", ["One picture is 1", "People can count them"], lambda x, y: [rect(x, y, 260, 170), *[berry(x + 60, y + 128 - i * 29, 0.33) for i in range(5)], *[berry(x + 170, y + 128 - i * 29, 0.33) for i in range(3)], path(f"M{x + 14} {y + 162}H{x + 246}", "none", INK, 3)]))
    p = [head("Plot Area and Chart Area"), rect(60, 60, 520, 290, "#dbeafe", BLUE[1], 4), text(320, 96, "Berries each week", size=21, bold=True), rect(120, 116, 430, 180, "#fff6cc", AMBER[1], 4), *bars(130, 136, 410, 160, [0.5, 0.75, 0.95])] + [text(130 + 136.6 * (i + 0.5), 328, f"Week {i + 1}", size=19) for i in range(3)]
    write("chart-areas", "A chart with two coloured areas. The Chart Area, blue, is the whole box with the title and the words. The Plot Area, yellow, is only the part with the columns", p + [rect(70, 376, 26, 26, "#dbeafe", BLUE[1], 3), left(110, 397, "Chart Area: the whole box", 21), rect(70, 418, 26, 26, "#fff6cc", AMBER[1], 3), left(110, 439, "Plot Area: only the part with the columns", 21)])
    pair("one-chart-one-message", "On the left a chart with the title Visitors, four colours and many lines. On the right the same numbers with the title Friday is our quiet day. All columns are grey and Friday is orange", "One chart, one message",
         ("Before", ["What should I see?", "Four colours,", "no message"], lambda x, y: [rect(x, y, 260, 170), text(x + 130, y + 24, "Visitors", size=18)] + [path(f"M{x + 14} {y + 44 + i * 18}H{x + 246}", "none", "#94a3b8", 1) for i in range(7)] + [r for i, (v, c) in enumerate(zip([0.8, 0.9, 0.75, 0.3], ["#156082", "#c2570c", "#2e7d32", "#7b3fa0"])) for r in [rect(x + 26 + i * 56, y + 160 - v * 110, 38, v * 110, c, INK, 1, 0)]]),
         ("After", ["The title says it", "One colour", "shows it"], lambda x, y: [rect(x, y, 260, 170), text(x + 130, y + 24, "Friday is our quiet day", size=18, bold=True), *bars(x + 14, y + 50, 232, 110, [0.8, 0.9, 0.75, 0.3], "#94a3b8", 0.4, (3, "#c2410c"))]))


def paper(x, y, s, col="#15803d", letter="X", w=92, h=112, size=17):   # a file with its name under it
    return [path(f"M{x} {y}H{x + w - 24}L{x + w} {y + 24}V{y + h}H{x}Z", "#ffffff"), path(f"M{x + w - 24} {y}V{y + 24}H{x + w}", "none"), rect(x - 10, y + 40, 52, 40, col, col), text(x + 16, y + 69, letter, size=26, bold=True, fill="#ffffff"), text(x + w / 2, y + h + 24, s, size=size, bold=True)]


def cells(x, y, rows, w=60, h=28, size=17):
    return [n for r, row in enumerate(rows) for c, v in enumerate(row) for n in (rect(x + c * w, y + r * h, w, h, "#14532d" if r == 0 else "#ffffff", LINE, 1, 0), text(x + c * w + w / 2, y + r * h + h * 0.72, v, size=size, bold=r == 0, fill="#ffffff" if r == 0 else INK))]


def section_6():
    cover("section-6-data-from-other-files", "An Excel file and a Word file with arrows to a slide that has a small table", [
        *paper(40, 40, "prices.xlsx", size=20), *paper(40, 196, "plan.docx", "#1d4ed8", "W", h=96, size=20), arrow("M142 96H318V130", width=5), arrow("M142 246H172", width=5),
        *slide(176, 134, 284, 76 + 100, "Bike prices", True, 22), *cells(228, 190, [["Bike", "Day"], ["Blue", "12"], ["Red", "15"]], 90, 32, 20)])
    p = [head("Paste, embed or link?")]
    for k, (n, a, b) in enumerate([("Paste", "A normal table on the slide", "No Excel tools any more"), ("Embed", "A copy of the Excel file inside", "Double-click: Excel opens in the slide"), ("Link", "The slide shows the file", "The file changes, the slide follows")]):
        y = 58 + k * 134
        p += [box(20, y, 600, 122, COLS[k]), left(250, y + 42, n, 25, bold=True), left(250, y + 74, a, 20), left(250, y + 102, b, 20)]
        p += [*slide(48, y + 18, 150, 88)] + cells(68, y + 34, [["A", "B"], ["2", "5"]], 55, 28) if k == 0 else [*slide(48, y + 18, 150, 88), rect(66, y + 28, 114, 68, "#dcfce7", "#15803d", 3)] + cells(74, y + 36, [["A", "B"], ["2", "5"]], 49, 26) if k == 1 else [rect(34, y + 26, 54, 70, "#ffffff"), rect(26, y + 48, 32, 28, "#15803d", "#15803d"), text(42, y + 69, "X", size=19, bold=True, fill="#fff"), arrow(f"M92 {y + 62}H122", width=4), *slide(128, y + 22, 100, 78)] + cells(140, y + 34, [["A", "B"], ["2", "5"]], 38, 26)
    write("paste-embed-link", "Paste: a normal table on the slide, with no Excel tools any more. Embed: a copy of the Excel file is inside the slide, and a double-click opens Excel there. Link: the slide shows the file. When the file changes, the slide follows", p)
    pair("embedded-worksheet", "On the left an embedded worksheet on a slide. On the right the same slide after a double-click: there are column letters and row numbers, and cell B2 is selected", "Double-click to edit",
         ("One click", ["Move it", "or make it bigger"], lambda x, y: [rect(x, y, 260, 170), *cells(x + 40, y + 40, [["Tank", "Fish"], ["Reef", "80"], ["River", "35"]], 90, 32, 19)]),
         ("Double-click", ["Excel opens here", "Click outside to go back"], lambda x, y: [rect(x, y, 260, 170), rect(x + 30, y + 14, 204, 136, "#dcfce7", "#15803d", 3), *[text(x + 103 + i * 84, y + 36, c, size=18) for i, c in enumerate("AB")], *[text(x + 46, y + 66 + i * 32, str(i + 1), size=18) for i in range(3)], *cells(x + 60, y + 44, [["Tank", "Fish"], ["Reef", "80"], ["River", "35"]], 84, 32, 19), rect(x + 144, y + 76, 84, 32, "none", "#15803d", 4)]))
    p = [head("The file changes, the slide follows"), *paper(54, 84, "tickets.xlsx"), *cells(20, 252, [["Day", "Sold"], ["Fri", "95"]], 80, 32, 19), text(100, 344, "New number in Excel", size=18), arrow("M206 180H400", width=6), text(303, 160, "Update Now", size=21, bold=True)]
    p += [*slide(412, 84, 208, 170, "Tickets", True, 21), *cells(436, 134, [["Day", "Sold"], ["Fri", "95"]], 80, 36, 20), text(516, 290, "New number on the slide", size=18)]
    write("update-a-link", "The Excel file tickets.xlsx has a new number, 95. After Update Now, the slide shows 95 too. Automatic: PowerPoint asks when you open the presentation. Manual: you choose the moment", p + [box(20, 372, 600, 88, AMBER), left(44, 406, "Automatic: PowerPoint asks when you open the file.", 20), left(44, 438, "Manual: you click Update Now.", 20)])
    pair("table-or-icon", "On the left a worksheet as a big table that fills the slide. On the right the same file as a small icon with the name costs.xlsx", "Table or icon?",
         ("As a table", ["Everybody sees it", "Good for small tables"], lambda x, y: [rect(x, y, 260, 170), *cells(x + 20, y + 18, [["Item", "Cost"], ["Food", "900"], ["Glass", "340"], ["Pumps", "610"]], 110, 33, 19)]),
         ("As an icon", ["Double-click opens it", "Good for long lists"], lambda x, y: [rect(x, y, 260, 170), *paper(x + 90, y + 16, "costs.xlsx")]))
    p = [head("When a link is lost"), *paper(60, 80, "prices.xlsx"), path("M176 140H270M330 140H420", "none", RED[1], 6), path("M284 116L316 164M316 116L284 164", "none", RED[1], 7), *slide(430, 76, 180, 126, "Prices", False, 20), text(520, 170, "not found", size=20, bold=True, fill=RED[1]), text(320, 254, "The file has a new name or a new folder.", size=21)]
    for k, (n, s) in enumerate([("Change Source", "Show PowerPoint the right file"), ("Break Link", "Keep the numbers as a picture")]):
        p += [box(40, 280 + k * 86, 560, 74, COLS[k]), left(64, 326 + k * 86, n, 23, bold=True), left(252, 326 + k * 86, s, 21)]
    write("broken-link", "The link between prices.xlsx and the slide is lost, because the file has a new name or a new folder. Change Source: show PowerPoint the right file. Break Link: keep the numbers as a picture", p)
    p = [head("Take a slide from another file")]
    p += [text(130, 76, "old-show.pptx", size=20, bold=True)] + [n for i, s in enumerate(["Welcome", "Safety", "Map"]) for n in slide(50, 92 + i * 104, 160, 92, s, i == 1, 20, "#fde68a")] + [arrow("M218 242H392", width=6), text(305, 224, "Reuse", size=21, bold=True)]
    p += [text(510, 76, "new-show.pptx", size=20, bold=True)] + [n for i, (s, f) in enumerate([("Hello", "#ffffff"), ("Safety", "#ffffff"), ("Thank you", "#ffffff")]) for n in slide(430, 92 + i * 104, 160, 92, s, i == 1, 20, f)]
    write("reuse-a-slide", "The slide Safety from old-show.pptx goes into new-show.pptx. It gets the look of the new show. With Keep source formatting, it keeps its old yellow look", p + [text(320, 426, "It gets the new look.", size=20), text(320, 456, "Keep source formatting: it keeps the old look.", size=20)])
    p = [head("Headings become slides"), rect(24, 60, 270, 380, "#ffffff"), left(44, 98, "Feeding times", 23, bold=True), left(66, 134, "Penguins at 11", 19), left(66, 164, "Otters at 2", 19), left(44, 196, "Please be quiet.", 17), left(44, 250, "Our shop", 23, bold=True), left(66, 286, "Books", 19), left(66, 316, "Toys", 19),
         arrow("M302 220H346", width=6), *slide(356, 66, 260, 160, "Feeding times", True, 22), left(384, 142, "\u2022 Penguins at 11", 20), left(384, 176, "\u2022 Otters at 2", 20), *slide(356, 246, 260, 150, "Our shop", True, 22), left(384, 322, "\u2022 Books", 20), left(384, 356, "\u2022 Toys", 20)]
    write("headings-to-slides", "A Word file on the left and two slides on the right. The Heading 1 lines Feeding times and Our shop become slide titles. The Heading 2 lines become bullets. The normal text, Please be quiet, is left out", p + [text(486, 432, "Normal text is left out", size=19)])


def section_7():
    cover("section-7-animation-you-control", "A toy train that moves along a dotted path from a green point to a red point", [
        rect(20, 20, 440, 300, "#ffffff"), path("M96 220C150 60 320 60 384 196", "none", LINE, 5, 'stroke-dasharray="14 10"'), circle(96, 220, 11, "#16a34a", "#fff", 2), circle(384, 196, 11, "#dc2626", "#fff", 2),
        rect(70, 236, 96, 34, "#b91c1c", INK, 3, 5), rect(74, 200, 40, 38, "#1d4ed8", INK, 3, 4), rect(140, 214, 14, 24, INK, INK, 2, 2), circle(90, 276, 13, "#fcd34d", INK), circle(142, 276, 13, "#fcd34d", INK), path("M46 292H440", "none", INK, 4)])
    cards("four-kinds-of-animation", "Four kinds of animation. Entrance, green star: something comes onto the slide. Emphasis, yellow star: it is there, and you want people to look. Exit, red star: it leaves the slide. Motion path: it goes from one place to another", "Four kinds of animation",
          [("Entrance (green)", ["It comes onto the slide"]), ("Emphasis (yellow)", ["It is there: look at it now"]), ("Exit (red)", ["It leaves the slide"]), ("Motion path", ["It goes to another place"])])
    p = [head("When does it start?"), left(24, 88, "Click", 20, bold=True), path("M120 66V400", "none", "#94a3b8", 3)] + [text(120 + i * 110, 426, f"{i} s", size=18) for i in range(5)] + [path(f"M{120 + i * 110} 100V400", "none", "#cbd5e1", 1) for i in range(1, 5)]
    for k, (n, a, w, col) in enumerate([("On Click", 0, 1, "#156082"), ("With Previous", 0, 1, "#166534"), ("After Previous", 1, 1, "#9a3412"), ("Delay", 2, 1.5, "#6b21a8")]):
        y = 108 + k * 74
        p += [rect(120 + a * 110, y, w * 110, 40, col, INK, 2, 6), (text(330, y + 28, "With Previous, Delay 1 s", 20, anchor="end", bold=True) if k == 3 else left(132 + (a + w) * 110, y + 28, n, 20, bold=True))]
    write("start-of-animations", "A time line in seconds after one click. The On Click animation runs from 0 to 1. With Previous runs at the same time, from 0 to 1. After Previous runs from 1 to 2. With Previous and a delay of 1 second waits one more second, and runs from 2 to 3 and a half", p + [text(320, 462, "One click, four animations.", size=20, bold=True)])
    pair("emphasis-and-exit", "On the left an emphasis: the ticket price grows to one and a half times its size. On the right an exit: the old price fades out", "Look here! Goodbye!",
         ("Emphasis", ["It stays, but it moves", "or changes"], lambda x, y: [rect(x, y, 260, 170), text(x + 70, y + 98, "$9", size=34, bold=True), arrow(f"M{x + 104} {y + 86}H{x + 138}", width=4), text(x + 196, y + 106, "$9", size=60, bold=True, fill="#b45309")]),
         ("Exit", ["It goes away", "and makes space"], lambda x, y: [rect(x, y, 260, 170), text(x + 66, y + 100, "$12", size=44, bold=True), arrow(f"M{x + 116} {y + 86}H{x + 150}", width=4), f'<g opacity="0.25">{text(x + 200, y + 100, "$12", size=44, bold=True)}</g>']))
    p = [head("Green to red"), rect(30, 58, 580, 300)]
    for y, d, s in ((110, "M150 110H390", "Line"), (208, "M150 214C190 130 350 130 390 214", "Arc"), (300, "M150 304A60 34 0 1 1 149 305", "Loop")):
        p += [left(50, y + 8, s, 22, bold=True), path(d, "none", LINE, 4, 'stroke-dasharray="10 8"'), circle(150, 110 if s == "Line" else 214 if s == "Arc" else 304, 10, "#16a34a", "#fff", 2)] + ([circle(390, 110 if s == "Line" else 214, 10, "#dc2626", "#fff", 2)] if s != "Loop" else [])
    write("motion-paths", "Three motion paths: a line, an arc and a loop. The green point is the start and the red point is the end. A loop comes back to its start", p + [left(430, 116, "Drag the red point", 19), left(430, 142, "to change the end", 19), left(430, 306, "It comes back", 19), text(320, 404, "Green: the start. Red: the end.", size=21, bold=True), text(320, 440, "The path starts in the middle of the object.", size=20)])
    pair("dim-old-points", "On the left three points are all black, so people read ahead or read the old ones. On the right the first two points are grey and only the third one is black", "Old points turn grey",
         ("Without dim", ["Three points", "Where are we?"], lambda x, y: [rect(x, y, 260, 170)] + [left(x + 24, y + 48 + i * 46, "\u2022 " + s, 23, bold=True) for i, s in enumerate(["Wind it up", "Let it go", "Watch it walk"])]),
         ("Dim to grey", ["Only the new point", "is strong"], lambda x, y: [rect(x, y, 260, 170)] + [f'<g opacity="{1 if i == 2 else 0.4}">{left(x + 24, y + 48 + i * 46, chr(8226) + " " + s, 23, bold=True)}</g>' for i, s in enumerate(["Wind it up", "Let it go", "Watch it walk"])]))
    p = [head("One chart, two ways to build it")]
    for k, (n, s) in enumerate([("By Series", "First all of one colour"), ("By Category", "First all of one month")]):
        y = 60 + k * 200
        p += [box(20, y, 600, 188, COLS[k]), left(40, y + 34, n, 23, bold=True), left(230, y + 34, s, 20)]
        for j in range(2):
            x0 = 50 + j * 300
            p += [rect(x0, y + 50, 250, 124)] + [text(x0 + 26, y + 78, "12"[j], size=20, bold=True)] + [path(f"M{x0 + 30} {y + 164}H{x0 + 236}", "none", INK, 2)]
            for m, (a, b) in enumerate([(0.5, 0.8), (0.9, 0.6)]):
                q = x0 + 54 + m * 92
                on = (True, j == 1) if k == 0 else (m <= j, m <= j)
                p += ([rect(q, y + 164 - 90 * a, 32, 90 * a, "#156082", INK, 1, 0)] if on[0] else []) + ([rect(q + 34, y + 164 - 90 * b, 32, 90 * b, "#c2570c", INK, 1, 0)] if on[1] else [])
        p += [arrow(f"M304 {y + 112}H344", width=4)]
    write("chart-by-series-or-category", "Two ways to build a chart. By Series: first all the blue columns, then all the orange ones. By Category: first the two columns of the first month, then those of the second month", p)
    p = [head("Morph: PowerPoint fills the gap")]
    p += [*slide(30, 80, 250, 150, "Slide 1", False, 20), circle(78, 176, 22, "#f59e0b"), *slide(360, 80, 250, 150, "Slide 2", False, 20), circle(546, 168, 46, "#f59e0b"), arrow("M288 158H352", width=6)]
    p += [rect(110, 270, 420, 120, "#f8fafc"), *[f'<g opacity="{0.25 + i * 0.18}">{circle(150 + i * 86, 340 - i * 5, 18 + i * 6, "#f59e0b")}</g>' for i in range(5)], text(320, 424, "You see one smooth move.", size=21, bold=True), text(320, 456, "The same object is on both slides.", size=20)]
    write("how-morph-works", "Slide 1 has a small orange ball on the left. Slide 2 has the same ball, big and on the right. With Morph, people see one smooth move between the two", p)


def play(x, y, r=26, col="#b91c1c"):
    return [circle(x, y, r, "#ffffff", INK, 2), path(f"M{x - r * 0.35} {y - r * 0.5}L{x + r * 0.55} {y}L{x - r * 0.35} {y + r * 0.5}Z", col, col, 1)]


def bottle(x, y, s=1, turn=0):   # turn: 0 front with the label, 1 the back
    return f'<g transform="translate({x} {y}) scale({s})">' + rect(14, 0, 22, 12, "#b91c1c", INK, 2, 2) + path("M17 12H33V24L48 42V130H2V42L17 24Z", "#0e7490", INK, 2) + rect(2, 62, 46, 36, "#fde047" if not turn else "#ffffff", INK, 2, 0) + "</g>"


def section_8():
    cover("section-8-video-voice-and-3d", "A video with a play button, a microphone and a 3D bottle with a turning arrow", [
        rect(20, 40, 260, 170, "#0c4a6e", INK, 4, 8), path("M22 150Q60 130 100 150T180 150T278 150V206H22Z", "#0ea5e9", "none", 0), *play(150, 118, 34), rect(116, 232, 40, 56, "#64748b", INK, 3, 20), path("M100 262C100 312 172 312 172 262M136 300V322M112 322H160", "none", INK, 5),
        bottle(330, 60, 1.6), path("M306 296A66 18 0 0 0 440 290", "none", PP, 5), path("M446 276L442 298L424 286Z", PP, PP, 1)])
    p = [head("The video stays on the internet"), *slide(30, 80, 250, 170, "Our beach", True, 20), rect(76, 122, 158, 104, "#0c4a6e", INK), *play(155, 174, 22), path("M290 166H410", "none", LINE, 6, 'stroke-dasharray="12 9"'), text(350, 146, "internet", size=20, bold=True),
         path("M440 220C410 220 408 180 440 178C444 140 500 136 512 164C546 156 566 196 540 220Z", "#dbeafe", BLUE[1], 4), text(490, 204, "video", size=20, bold=True)]
    write("online-video", "A slide with an online video. A dotted line goes to the internet, where the video is. Good: the presentation stays small. Not so good: without internet, nobody sees the video", p + [box(30, 286, 580, 66, GREEN), text(320, 327, "Good: the presentation stays small.", size=21), box(30, 368, 580, 66, RED), text(320, 409, "Careful: without internet, there is no video.", size=21)])
    p = [head("Trim cuts the ends"), rect(40, 80, 560, 70, "#cbd5e1", INK, 2, 0), rect(180, 80, 280, 70, "#156082", INK, 2, 0), rect(172, 72, 14, 86, "#16a34a", INK, 2, 3), rect(454, 72, 14, 86, "#dc2626", INK, 2, 3), text(110, 122, "cut", size=20), text(320, 123, "This part plays", size=22, bold=True, fill="#ffffff"), text(530, 122, "cut", size=20),
         text(180, 186, "Start Time", size=20, bold=True), text(460, 186, "End Time", size=20, bold=True), path("M40 340L160 240H480L600 340Z", "#fef3c7", AMBER[1], 4), text(320, 300, "The picture is clear", size=21, bold=True), text(92, 372, "Fade In", size=20, bold=True), text(548, 372, "Fade Out", size=20, bold=True)]
    write("trim-and-fade", "A long bar is a video. The green mark is the Start Time and the red mark is the End Time. Only the part between them plays. Under it, Fade In makes the picture come slowly at the start, and Fade Out makes it go slowly at the end", p + [text(320, 424, "Trim does not delete anything from the file.", size=20), text(320, 454, "You can move the marks again later.", size=20)])
    p = [head("Music over some slides")] + [n for i in range(5) for n in slide(24 + i * 120, 130, 108, 74, str(i + 1), i in (1, 2, 3), 24)] + [rect(144, 230, 348, 48, "#7e22ce", INK, 3, 8), text(318, 262, "Music", size=23, bold=True, fill="#ffffff"), arrow("M144 330V284", width=4), text(150, 356, "Start: Automatically", size=20, anchor="start"), arrow("M492 330V284", width=4), text(616, 356, "Stop after 3 slides", size=20, anchor="end")]
    write("music-across-slides", "Five slides. The sound is on slide 2 and starts automatically. With stop after 3 slides, the music plays on slides 2, 3 and 4 and is quiet on slide 5", p + [text(320, 426, "Count the slide with the sound too: 2, 3, 4.", size=21, bold=True)])
    pair("one-slide-one-recording", "On the left slide 1 has a voice of 12 seconds, slide 2 has a voice with a mistake, slide 3 has a voice of 9 seconds. On the right only slide 2 is recorded again", "Each slide has its own recording",
         ("A mistake", ["Slide 2 is wrong.", "Slides 1 and 3", "are fine."], lambda x, y: [n for i, (s, c) in enumerate([("1", "#16a34a"), ("2", RED[1]), ("3", "#16a34a")]) for n in (*slide(x + i * 88, y + 20, 80, 56, s, False, 20), rect(x + 6 + i * 88, y + 92, 68, 26, c, INK, 2, 6))]),
         ("Record again", ["Only slide 2.", "The others stay."], lambda x, y: [n for i, s in enumerate("123") for n in (*slide(x + i * 88, y + 20, 80, 56, s, i == 1, 20), rect(x + 6 + i * 88, y + 92, 68, 26, "#16a34a", INK, 2, 6))]))
    pair("record-one-window", "On the left the whole screen is recorded, with a mail window and a password list. On the right only the window Shop is recorded", "Record only what people need",
         ("The whole screen", ["Mail and passwords", "are in the video"], lambda x, y: [rect(x, y, 260, 170, "#475569", RED[1], 5), rect(x + 14, y + 14, 130, 80), text(x + 79, y + 60, "Shop", size=20, bold=True), rect(x + 120, y + 60, 126, 46), text(x + 183, y + 90, "Mail", size=20, bold=True, fill=RED[1]), rect(x + 60, y + 112, 160, 46), text(x + 140, y + 142, "Passwords", size=20, bold=True, fill=RED[1])]),
         ("One window", ["Close everything else", "Select Area: Shop"], lambda x, y: [rect(x, y, 260, 170, "#475569"), rect(x + 40, y + 24, 180, 116, "#ffffff", "#16a34a", 6), text(x + 130, y + 90, "Shop", size=26, bold=True)]))
    p = [head("Turn it and tilt it"), bottle(110, 90, 1.6), bottle(290, 90, 1.6, 1), path("M96 330A56 16 0 0 0 206 326", "none", PP, 5), path("M212 312L208 336L190 322Z", PP, PP, 1), text(150, 384, "Front", size=21, bold=True), text(330, 384, "Back", size=21, bold=True), arrow("M212 196H272", width=5)]
    p += [f'<g transform="translate(486 206)"><ellipse cx="38" cy="0" rx="62" ry="58" fill="#0e7490" stroke="{INK}" stroke-width="3"/><ellipse cx="38" cy="0" rx="22" ry="20" fill="#dc2626" stroke="{INK}" stroke-width="3"/></g>', text(524, 384, "Top", size=21, bold=True)]
    write("three-d-views", "The same 3D bottle from three sides: from the front with a yellow label, from the back without the label, and from the top, where you see a round shape with a red cap", p + [text(320, 440, "One model, every side. You need no new picture.", size=21)])


def section_9():
    cover("section-9-custom-shows-and-zoom", "A menu slide with three small pictures and arrows to three groups of slides", [
        *slide(120, 24, 240, 120, "Menu", True, 24), *[rect(140 + i * 70, 72, 60, 44, c, INK, 2) for i, c in enumerate(["#fcd34d", "#93c5fd", "#86efac"])],
        *[n for i, c in enumerate(["#fcd34d", "#93c5fd", "#86efac"]) for n in (arrow(f"M{170 + i * 70} 122L{90 + i * 150} 206", width=4), rect(44 + i * 150, 226, 100, 62, c, INK, 2), rect(36 + i * 150, 218, 100, 62, c, INK, 2))]])
    p = [head("One presentation, two shows"), left(30, 82, "All slides", 20, bold=True)] + [n for i, (s, a, b) in enumerate([("Hello", 1, 1), ("Map", 1, 1), ("Costs", 0, 1), ("Otters", 1, 0), ("Plan", 0, 1)]) for n in (rect(30 + i * 118, 94, 106, 66), text(83 + i * 118, 134, s, size=20, bold=True))]
    for k, (n, l, c) in enumerate([("Kids", ["Hello", "Otters", "Map"], BLUE), ("Sponsors", ["Hello", "Map", "Costs", "Plan"], GREEN)]):
        y = 200 + k * 124
        p += [box(20, y, 600, 108, c), left(40, y + 62, n, 23, bold=True)] + [x for i, s in enumerate(l) for x in (rect(170 + i * 110, y + 22, 98, 62), text(219 + i * 110, y + 60, s, size=19))]
    write("one-file-two-shows", "One presentation has five slides: Hello, Map, Costs, Otters and Plan. The custom show Kids has Hello, Otters and Map. The custom show Sponsors has Hello, Map, Costs and Plan. The order can be different", p + [text(320, 464, "Another order is possible too.", size=20)])
    p = [head("Copy, then change"), box(20, 66, 280, 250, BLUE), text(160, 102, "Sponsors", size=23, bold=True), *lines(160, 140, ["Hello", "Map", "Costs", "Plan"], 21, 34, "middle"), arrow("M306 190H334", width=6), box(340, 66, 280, 250, GREEN), text(480, 102, "Copy of Sponsors", size=22, bold=True), *lines(480, 140, ["Hello", "Map", "Costs"], 21, 34, "middle"), text(480, 242, "Plan", size=21, fill="#64748b"), path("M450 235H510", "none", RED[1], 4)]
    write("copy-a-custom-show", "The custom show Sponsors has Hello, Map, Costs and Plan. The copy has a new name later, and the slide Plan is taken away. Remove deletes the custom show, not the slides", p + [box(40, 346, 560, 92, AMBER), *lines(320, 382, ["Remove deletes only the list.", "The slides stay in the presentation."], 21, 32, "middle")])
    p = [head("Show and return"), *slide(220, 60, 200, 120, "Menu", True, 22), rect(240, 112, 72, 44, "#fcd34d", INK), text(276, 141, "Kids", size=19, bold=True), rect(328, 112, 72, 44, "#93c5fd", INK), text(364, 141, "Staff", size=19, bold=True)]
    p += [n for i in range(3) for n in slide(70 + i * 180, 270, 140, 84, "Kids " + str(i + 1), False, 19, "#fef3c7")] + [arrow(f"M{212 + i * 180} 312H{246 + i * 180}", width=4) for i in range(2)] + [arrow("M250 160L160 264", width=5), path("M500 266C540 200 500 130 432 120", "none", PP, 5), path("M448 108L430 119L446 132Z", PP, PP, 1), text(556, 180, "return", size=20, bold=True)]
    write("show-and-return", "A menu slide with two buttons, Kids and Staff. A click on Kids opens three slides. After the last one, the show returns to the menu", p + [text(320, 412, "With return: back to the menu.", size=21, bold=True), text(320, 446, "Without return: the show ends there.", size=21)])
    cards("three-kinds-of-zoom", "Three kinds of zoom. Summary Zoom makes a new slide with a picture of each part. Section Zoom goes to one section, plays all of it and comes back. Slide Zoom goes to one slide", "Three kinds of zoom",
          [("Summary Zoom", ["A new slide with a picture of each part"]), ("Section Zoom", ["Plays one section, then comes back"]), ("Slide Zoom", ["Jumps to one slide"])], "You see the small pictures, so you never get lost.")
    p = [head("Keys for the show")]
    for k, (a, b) in enumerate([("Ctrl + P", "Pen: draw on the slide"), ("Ctrl + A", "Arrow: stop drawing"), ("E", "Erase all the drawings"), ("B or W", "Black or white screen"), ("S", "Stop or start slides that run alone"), ("5, Enter", "Go to slide 5")]):
        y = 60 + k * 66
        p += [box(24, y, 592, 56, COLS[k % 4]), rect(40, y + 9, 140, 38, "#ffffff", INK, 2, 8), text(110, y + 35, a, size=20, bold=True), left(204, y + 36, b, 21)]
    write("keys-in-the-show", "Keys for the show. Ctrl and P: the pen, draw on the slide. Ctrl and A: the arrow, stop drawing. E: erase all the drawings. B or W: a black or white screen. S: stop or start slides that run alone. 5 and Enter: go to slide 5", p)
    pair("less-text-more-notes", "On the left a slide full of text, and people read. On the right a slide with three words and a picture, and the rest is in the notes. People look and listen", "The slide is not your script",
         ("Everything on it", ["People read.", "Nobody listens."], lambda x, y: [rect(x, y, 260, 170)] + [path(f"M{x + 20} {y + 26 + i * 17}H{x + (240 if i % 3 else 200)}", "none", "#94a3b8", 6) for i in range(8)]),
         ("Three words", ["The rest is in the notes.", "People listen to you."], lambda x, y: [rect(x, y, 260, 116), text(x + 130, y + 40, "She has three hearts", size=20, bold=True), fish(x + 90, y + 78, 0.9), rect(x, y + 124, 260, 46, "#fef3c7", AMBER[1]), left(x + 12, y + 153, "Notes: two for the gills ...", 18)]))


def bubble(x, y, w, h, fill="#fde047", tail=1):   # a comment bubble. tail: 1 on the left, -1 on the right
    a = x + (24 if tail > 0 else w - 24)
    return path(f"M{x} {y}H{x + w}V{y + h}H{a + 26 * tail}L{a} {y + h + 22}V{y + h}H{x}Z" if tail > 0 else f"M{x} {y}H{x + w}V{y + h}H{a}V{y + h + 22}L{a - 26} {y + h}H{x}Z", fill, INK, 3)


def lock(x, y, s=1, col="#f59e0b"):
    return f'<g transform="translate({x} {y}) scale({s})">' + path("M12 34V20A18 18 0 0 1 48 20V34", "none", INK, 7) + rect(2, 32, 56, 44, col, INK, 3, 6) + circle(30, 50, 6, INK, INK, 0) + path("M30 50V62", "none", INK, 6) + "</g>"


def section_10():
    cover("section-10-share-check-and-protect", "A slide with a yellow comment bubble, a magnifying glass and a padlock", [
        *slide(30, 40, 280, 170, "Our plan", True, 24), path("M60 110H230M60 140H200M60 170H220", "none", "#94a3b8", 8), bubble(256, 22, 110, 62), text(311, 61, "Hi!", size=26, bold=True), circle(110, 252, 40, "#dbeafe", INK, 7), path("M140 282L176 318", "none", INK, 12), lock(330, 190, 1.7)])
    p = [head("Talk on the slide, not in emails"), *slide(30, 66, 300, 190, "Opening times", True, 22), text(180, 150, "From 9 to 6", size=26), bubble(350, 66, 270, 66), left(366, 94, "Mia", 18, bold=True), left(366, 120, "Is Sunday the same?", 20), bubble(380, 162, 240, 66, "#dbeafe"), left(396, 190, "You", 18, bold=True), left(396, 216, "No, from 10 to 4.", 20)]
    write("comment-and-reply", "A slide with the title Opening times and two comment bubbles. Mia asks: Is Sunday the same? You reply: No, from 10 to 4. A comment never shows in the slide show", p + [box(30, 300, 580, 70, GREEN), text(320, 343, "Comment: a question about this place.", size=21), box(30, 386, 580, 70, AMBER), text(320, 429, "Nobody sees it in the slide show.", size=21)])
    p = [head("What happens to a comment?")]
    for k, (n, a, b) in enumerate([("Reply", "You answer.", "The talk goes on."), ("Resolve", "The job is done.", "You can still read it."), ("Delete", "It is gone.", "It does not come back.")]):
        x = 20 + k * 206
        p += [box(x, 60, 188, 300, [BLUE, GREEN, RED][k]), text(x + 94, 98, n, size=24, bold=True)] + ([bubble(x + 34, 124, 90, 40), bubble(x + 66, 186, 90, 40, "#dbeafe")] if k == 0 else [bubble(x + 44, 140, 100, 60, "#e2e8f0"), path(f"M{x + 74} 168L{x + 90} 186L{x + 118} 152", "none", "#16a34a", 8)] if k == 1 else [bubble(x + 44, 140, 100, 60, "#e2e8f0"), path(f"M{x + 40} 134L{x + 148} 208M{x + 148} 134L{x + 40} 208", "none", RED[1], 6)]) + [text(x + 94, 290, a, size=19), text(x + 94, 320, b, size=17)]
    write("reply-resolve-delete", "Three things you can do with a comment. Reply: you answer and the talk goes on. Resolve: the job is done, and you can still read it. Delete: it is gone and nobody can read it again", p + [text(320, 412, "Resolve while you work.", size=21, bold=True), text(320, 446, "Delete before you share the file.", size=21, bold=True)])
    p = [head("What is hidden in your file?"), *slide(170, 70, 300, 180, "Our costs", True, 23), text(320, 176, "looks clean", size=21)]
    for x, y, s, d in ((24, 80, "Your name", "M150 104H166"), (24, 180, "Your notes", "M150 204H166"), (490, 80, "Comments", "M486 104H474"), (490, 180, "Company", "M486 204H474")):
        p += [rect(x, y, 126, 48, "#fee2e2", RED[1], 3, 8), text(x + 63, y + 31, s, size=20, bold=True), path(d, "none", RED[1], 4)]
    write("hidden-information", "A slide that looks clean. Around it are four things that are also in the file: your name, your notes, comments and the name of your company. The Document Inspector finds them", p + [arrow("M320 262V300", width=6), box(60, 306, 520, 60, GREEN), text(320, 344, "Document Inspector finds them", size=22, bold=True), text(320, 412, "Save a copy first.", size=21), text(320, 446, "What you remove may not come back.", size=21)])
    pair("two-passwords", "On the left Password to open: a closed padlock over the slide, nobody sees anything without it. On the right Password to modify: everybody can read the slide, but only people with the password can change it", "Two passwords, two jobs",
         ("To open", ["Without it, you see", "nothing at all"], lambda x, y: [rect(x + 20, y + 10, 220, 150, "#94a3b8"), lock(x + 90, y + 36, 1.4)]),
         ("To modify", ["Everybody can read it", "Only some can change it"], lambda x, y: [*slide(x + 20, y + 10, 220, 150, "Rescue plan", False, 20), path(f"M{x + 40} {y + 70}H{x + 150}M{x + 40} {y + 96}H{x + 130}", "none", "#94a3b8", 7), lock(x + 176, y + 78, 0.9)]))
    p = [head("Three levels of protection")]
    for k, (n, a, b) in enumerate([("Mark as Final", "A polite sign: it is finished", "One click on Edit Anyway, and it opens"), ("Always Open Read-Only", "A question at the start", "You can still choose to edit"), ("Password", "A real lock", "Without the password, nothing works")]):
        p += [box(20, 60 + k * 128, 600, 116, [BLUE, AMBER, GREEN][k]), left(120, 98 + k * 128, n, 24, bold=True), left(120, 130 + k * 128, a, 20), left(120, 158 + k * 128, b, 19), text(70, 134 + k * 128, str(k + 1), size=46, bold=True)]
    write("levels-of-protection", "Three levels. 1 Mark as Final: a polite sign that it is finished, one click on Edit Anyway opens it. 2 Always Open Read-Only: a question at the start, you can still choose to edit. 3 Password: a real lock, without the password nothing works", p)
    cards("file-types-to-share", "Which file type? .ppsx: opens as a show at once. .mp4: a video for people without PowerPoint. .pdf: for reading and printing. .rtf: only the words, for Word", "Which file type?",
          [(".ppsx", ["Opens as a show at once"]), (".mp4", ["A video. Animations and voice stay"]), (".pdf", ["For reading and printing. No movement"]), (".rtf", ["Only the words, for Word"])])


def section_11():
    cover("section-11-practice-tests", "A test paper with ticks, a clock and a gold star", [
        rect(60, 26, 210, 280, "#ffffff", LINE, 4), *[n for i in range(5) for n in (path(f"M86 {70 + i * 46}l12 12l22 -26", "none", "#16a34a", 7), path(f"M140 {68 + i * 46}H{240 - i % 2 * 30}", "none", "#94a3b8", 8))],
        circle(360, 110, 66, "#dbeafe", INK, 6), path("M360 110V68M360 110L388 128", "none", INK, 7), star(360, 246, 56)])
    p = [head("40 minutes for 20 tasks"), rect(30, 80, 60, 70, BLUE[0], BLUE[1], 3, 0), rect(90, 80, 440, 70, GREEN[0], GREEN[1], 3, 0), rect(530, 80, 80, 70, AMBER[0], AMBER[1], 3, 0), text(60, 122, "3", size=24, bold=True), text(310, 122, "32", size=24, bold=True), text(570, 122, "5", size=24, bold=True), text(60, 178, "read", size=20), text(310, 178, "work: about 1 minute 30 for each task", size=20), text(570, 178, "check", size=20)]
    for k, (a, b) in enumerate([("Read", "all the tasks once. Which ones are easy?"), ("Work", "easy tasks first. Stuck? Go on and come back."), ("Check", "play the show, look at each slide, save.")]):
        p += [box(30, 210 + k * 80, 580, 68, COLS[k]), left(52, 252 + k * 80, a, 23, bold=True), left(150, 252 + k * 80, b, 20)]
    write("plan-the-test", "A plan for 40 minutes and 20 tasks. 3 minutes to read, 32 minutes to work, about 1 minute 30 for each task, and 5 minutes to check. Read all the tasks once. Do the easy tasks first. At the end, play the show, look at each slide and save", p)
    cards("four-questions", "Four questions to judge a presentation. Message: can you say it in one sentence? People: is it right for this audience? Slides: can everybody read them from the back? Movement: does each animation have a reason?", "Four questions for every presentation",
          [("Message", ["Can you say it in one sentence?"]), ("People", ["Is it right for this audience?"]), ("Slides", ["Can everybody read them from the back?"]), ("Movement", ["Does each animation have a reason?"])])


for _n in range(1, 12):
    if f"section_{_n}" in globals():
        globals()[f"section_{_n}"]()
for _k in list(ALT):
    ALT[_k] = re.sub(r"\s+", " ", ALT[_k])
if __name__ == "__main__":
    print(len(ALT), "diagrams")
