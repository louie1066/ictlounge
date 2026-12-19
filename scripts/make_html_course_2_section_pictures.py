#!/usr/bin/env python3
"""Section pictures for HTML and CSS Advanced (images/html-course-2/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("html-course-2")

# 1 Lists
p = Pic("Two lists: a bulleted list with a smaller list inside it, and a numbered list with items 1, 2 and 3")
for x, title in [(20, "<ul>"), (254, "<ol>")]:
    p.rect(x, 24, 206, 292, WHITE, 8, 2); p.text(x + 103, 58, title, 21, True, mono=True)
for k, (ind, w, hollow) in enumerate([(0, 110, False), (0, 90, False), (0, 120, False), (28, 70, True), (28, 80, True)]):
    y = 100 + k * 40
    p.circle(48 + ind, y, 6, ("#ffffff", BLUE[1]) if hollow else BLUE, 2.5); p.rect(64 + ind, y - 6, w, 12, GREY, 6, 0)
for k, w in enumerate([100, 120, 80]):
    y = 100 + k * 54
    p.text(282, y + 7, f"{k + 1}.", 20, True, mono=True, anchor="start"); p.rect(318, y - 6, w, 12, GREY, 6, 0)
c.add(1, "section-1-lists.svg", p)

# 2 CSS Style Rules
p = Pic("One CSS rule, h2 with color teal, styles all three headings on the page at once")
p.code(14, 120, 170, ["h2 {", "  color: teal;", "}"], 18)
p.rect(256, 26, 210, 288, WHITE, 8, 2)
for k, t in enumerate(["Heading one", "Heading two", "Heading three"]):
    y = 82 + k * 86
    p.text(276, y, t, 24, True, anchor="start", fill="#0f766e"); p.rect(276, y + 14, 150, 9, GREY, 4, 0)
    p.line(f"M188 {170 if k == 1 else 150 + k * 20}L250 {y - 8}")
c.add(2, "section-2-style-rules.svg", p)

# 3 Classes, ids, div and span
p = Pic("A div box holding three lines of a page: one line picked out by a class called note, and one word picked out by a span")
p.rect(20, 20, 440, 300, ("#f8fafc", "#94a3b8"), 8, 2, dash="8 5"); p.text(36, 52, "div", 21, True, mono=True, anchor="start")
for k, w in enumerate([340, 280]):
    p.rect(44, 76 + k * 22, w, 11, GREY, 5, 0)
p.rect(44, 138, 392, 60, AMBER, 8, 2); p.rect(60, 156, 220, 11, ("#ffffff", "#ffffff"), 5, 0); p.rect(60, 176, 170, 11, ("#ffffff", "#ffffff"), 5, 0)
p.text(420, 175, '.note', 18, True, mono=True, anchor="end", fill=AMBER[1])
p.text(44, 262, "Use a", 21, anchor="start")
p.rect(104, 240, 62, 32, GREEN, 6, 2); p.text(135, 263, "span", 20, True, mono=True)
p.text(178, 262, "for a few words", 21, anchor="start")
c.add(3, "section-3-classes-div-span.svg", p)

# 4 The Box Model
p = Pic("Two boxes with a gap between them: a margin of 20 pixels, a thick border, padding inside the box and a width measured across the top")
p.rect(40, 100, 160, 110, BLUE, 4, 7)
p.rect(280, 100, 160, 110, GREEN, 4, 2); p.rect(298, 118, 124, 74, ("#ffffff", GREEN[1]), 2, 2, dash="6 4"); p.text(360, 162, "text", 20, True)
p.line("M204 150H276", both=True); p.text(240, 134, "margin", 19, True)
p.line("M40 66H200", both=True); p.text(120, 54, "width", 19, True)
p.text(120, 244, "border", 19, True); p.text(360, 244, "padding", 19, True)
p.code(60, 276, 360, ["margin: 20px;  padding: 18px;"], 16)
c.add(4, "section-4-box-model.svg", p)

# 5 Tables
p = Pic("A table with a heading cell spanning three columns, a row of column headings Name, Maths and Art, and two striped rows of scores")
cw, x0 = 130, 45
p.rect(x0, 30, cw * 3, 50, ("#1d4ed8", "#1e3a8a"), 0, 3); p.text(x0 + cw * 1.5, 63, "Scores", 24, True, fill="#ffffff")
for k, t in enumerate(["Name", "Maths", "Art"]):
    p.rect(x0 + k * cw, 80, cw, 50, GREY, 0, 3); p.text(x0 + k * cw + cw / 2, 113, t, 21, True)
for r, row in enumerate([("Sam", "8", "6"), ("Mia", "9", "7")]):
    for k, t in enumerate(row):
        p.rect(x0 + k * cw, 130 + r * 50, cw, 50, ("#ffffff", LINE) if r == 0 else ("#f1f5f9", LINE), 0, 3); p.text(x0 + k * cw + cw / 2, 163 + r * 50, t, 21)
p.text(240, 252, "colspan joins cells", 19, True, mono=True)
p.text(240, 290, "th = heading cell    td = data cell", 18, fill=LINE)
c.add(5, "section-5-tables.svg", p)

# 6 Sound, Video and Embeds
p = Pic("A video player with a play button and controls, an audio player with a speaker and a progress bar, and the tags video, audio and iframe")
p.rect(60, 20, 360, 182, ("#1e293b", "#0f172a"), 10, 3)
p.raw('<polygon points="226,64 226,124 276,94" fill="#ffffff"/>')
p.rect(61.5, 160, 357, 40, ("#334155", "#334155"), 0, 0)
p.raw('<polygon points="78,170 78,190 94,180" fill="#ffffff"/>'); p.rect(112, 177, 240, 6, ("#64748b", "#64748b"), 3, 0); p.rect(112, 177, 90, 6, ("#ffffff", "#ffffff"), 3, 0)
p.rect(60, 220, 360, 52, WHITE, 26, 3)
p.raw(f'<path d="M92 238H100L112 229V263L100 254H92Z" fill="{LINE}"/>'); p.path("M120 238Q128 246 120 254", LINE, sw=3); p.path("M127 232Q140 246 127 260", LINE, sw=3)
p.rect(160, 243, 230, 6, GREY, 3, 0); p.rect(160, 243, 80, 6, ("#1d4ed8", "#1d4ed8"), 3, 0); p.circle(240, 246, 8, BLUE, 2)
for k, t in enumerate(["<video>", "<audio>", "<iframe>"]):
    p.rect(40 + k * 140, 292, 120, 36, GREY, 8, 2); p.text(100 + k * 140, 317, t, 18, True, mono=True)
c.add(6, "section-6-media.svg", p)

# 7 Page Layout
p = Pic("A page layout wireframe: a header across the top, a nav bar, a main area next to an aside, and a footer at the bottom")
for (x, y, w, h, col, t) in [(30, 20, 420, 46, BLUE, "header"), (30, 74, 420, 38, AMBER, "nav"), (30, 120, 290, 148, GREEN, "main"), (328, 120, 122, 148, PURPLE, "aside"), (30, 276, 420, 46, GREY, "footer")]:
    p.rect(x, y, w, h, col); p.text(x + (w / 2 if t != "main" else 60), y + (h / 2 + 7 if t != "main" else 30), t, 20, True, mono=True)
p.rect(110, 160, 190, 44, WHITE, 6, 2); p.text(205, 188, "section", 18, mono=True)
p.rect(110, 212, 190, 44, WHITE, 6, 2); p.text(205, 240, "article", 18, mono=True)
c.add(7, "section-7-layout.svg", p)

# 8 Forms
p = Pic("A sign-up form with a text box labelled Name, two radio buttons, a drop-down list and a Submit button")
p.rect(60, 16, 360, 308, WHITE, 10, 3)
p.text(84, 52, "Name", 19, True, anchor="start"); p.rect(84, 62, 312, 36, ("#f8fafc", "#64748b"), 5, 2); p.text(96, 87, "Ada", 19, mono=True, anchor="start")
p.text(84, 130, "Join the club?", 19, True, anchor="start")
p.circle(98, 160, 10, ("#ffffff", LINE), 2.5); p.circle(98, 160, 5, ("#1d4ed8", "#1d4ed8"), 1); p.text(118, 167, "Yes", 19, anchor="start")
p.circle(208, 160, 10, ("#ffffff", LINE), 2.5); p.text(228, 167, "No", 19, anchor="start")
p.text(84, 206, "Year", 19, True, anchor="start"); p.rect(84, 216, 312, 36, ("#f8fafc", "#64748b"), 5, 2); p.text(96, 241, "Choose one", 19, anchor="start", fill=LINE)
p.raw(f'<path d="M366 230L376 240L386 230" fill="none" stroke="{LINE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
p.rect(84, 270, 130, 40, ("#1d4ed8", "#1e3a8a"), 8, 2); p.text(149, 297, "Submit", 20, True, fill="#ffffff")
c.add(8, "section-8-forms.svg", p)

# 9 A Website with Several Files
p = Pic("A website folder holding index.html, about.html, style.css and an images folder with a picture, and the pages linked by a menu")
p.rect(14, 18, 150, 38, GREY, 6, 2); p.text(89, 44, "my-site/", 19, True, mono=True)
p.path("M34 58V292", LINE, sw=2)
for y, name, col, x in [(84, "index.html", BLUE, 50), (132, "about.html", BLUE, 50), (180, "style.css", AMBER, 50), (228, "images/", GREEN, 50), (276, "cat.jpg", WHITE, 90)]:
    p.path(f"M34 {y + 19}H{x - 2}", LINE, sw=2); p.rect(x, y, 170, 38, col, 6, 2); p.text(x + 85, y + 26, name, 19, True, mono=True)
y1 = p.window(290, 70, 176, 170)
p.text(304, y1 + 30, "Home", 18, True, anchor="start", fill="#1d4ed8", extra=' text-decoration="underline"')
p.text(366, y1 + 30, "About", 18, True, anchor="start", fill="#1d4ed8", extra=' text-decoration="underline"')
p.rect(304, y1 + 48, 148, 56, ("#bae6fd", INK), 4, 2)
for k, w in enumerate([140, 110]):
    p.rect(304, y1 + 116 + k * 16, w, 8, GREY, 4, 0)
p.line("M224 103H284"); p.line("M224 199H284", dash="6 5")
c.add(9, "section-9-several-files.svg", p)

# 10 Responsive Design and the Head
p = Pic("The same three blocks of content in three columns on a wide screen and stacked in one column on a phone")
y0 = p.window(14, 40, 296, 200)
for k, col in enumerate([BLUE, GREEN, AMBER]):
    p.rect(28 + k * 94, y0 + 16, 84, 148, col, 6, 2)
p.text(162, 276, "wide screen", 19, True)
p.rect(350, 20, 114, 250, WHITE, 18, 4)
for k, col in enumerate([BLUE, GREEN, AMBER]):
    p.rect(362, 52 + k * 66, 90, 56, col, 6, 2)
p.path("M390 36H424", LINE, sw=4)
p.text(407, 306, "phone", 19, True)
c.add(10, "section-10-responsive.svg", p)

# 11 Final Project
p = Pic("A small website of three linked pages, Home, About and Contact, which is downloaded as a ZIP file and earns a certificate")
for k, name in enumerate(["Home", "About", "Contact"]):
    x = 15 + k * 165
    y0 = p.window(x, 24, 120, 120)
    p.text(x + 60, y0 + 40, name, 21, True)
    p.rect(x + 16, y0 + 56, 88, 8, GREY, 4, 0); p.rect(x + 16, y0 + 72, 70, 8, GREY, 4, 0)
    if k < 2:
        p.line(f"M{x + 124} 84H{x + 161}", both=True)
p.line("M75 150L150 212"); p.line("M405 150L330 212")
p.rect(70, 214, 160, 62, GREEN, 10); p.text(150, 252, "ZIP file", 22, True)
p.rect(250, 214, 160, 62, AMBER, 10); p.text(330, 252, "Certificate", 21, True)
c.add(11, "section-11-final-project.svg", p)

c.patch()
