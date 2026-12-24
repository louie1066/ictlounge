#!/usr/bin/env python3
"""Section pictures for Markdown Basic (images/markdown-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
from section_pics_lib import *

c = Course("markdown-course")

# 1 Meet Markdown: marks on the left, the page on the right
p = Pic("Plain text with the marks # and ## on the left, and the finished page on the right, with a big heading, a smaller heading and two short paragraphs")
p.rect(14, 40, 196, 252, ("#0b1220", "#334155"), 8, 2)
for y, mark, words in ((84, "#", "My Page"), (134, "", "I like cats."), (190, "##", "Hobbies"), (240, "", "I paint.")):
    p.text(30, y, mark, 21, True, mono=True, anchor="start", fill="#fcd34d")
    p.text(30 + (len(mark) + (1 if mark else 0)) * 12.6, y, words, 21, mono=True, anchor="start", fill="#f8fafc")
p.line("M218 166H258")
y0 = p.window(268, 40, 198, 252)
p.text(286, y0 + 48, "My Page", 32, True, anchor="start")
p.text(286, y0 + 86, "I like cats.", 19, anchor="start")
p.text(286, y0 + 144, "Hobbies", 25, True, anchor="start")
p.text(286, y0 + 182, "I paint.", 19, anchor="start")
c.add(1, "section-1-meet-markdown.svg", p)

# 2 Text and Lists: bold and italic text, bullets, numbers and a quote on one page
p = Pic("A finished page with a line of bold and italic text, a bullet list, a numbered list and a quote with a bar beside it, next to the marks **, *, -, 1. and > that make them")
p.rect(14, 40, 92, 266, ("#0b1220", "#334155"), 8, 2)
for y, mark in ((90, "** *"), (142, "-"), (208, "1."), (274, ">")):
    p.text(60, y, mark, 23, True, mono=True, fill="#fcd34d")
    p.line(f"M112 {y - 8}H140")
y0 = p.window(150, 40, 316, 266)
p.text(170, 92, "Bold", 22, True, anchor="start")
p.text(232, 92, "and italic", 22, anchor="start", extra=' font-style="italic"')
for y, words in ((132, "Eggs"), (160, "Milk")):
    p.rect(176, y - 11, 9, 9, ("#1e293b", "#1e293b"), 4, 1)
    p.text(198, y, words, 20, anchor="start")
for y, words in ((200, "1. Mix"), (228, "2. Bake")):
    p.text(172, y, words, 20, anchor="start")
p.rect(172, 252, 6, 36, ("#94a3b8", "#94a3b8"), 0, 1)
p.text(192, 277, "Best cake ever!", 20, anchor="start")
c.add(2, "section-2-text-and-lists.svg", p)

# 3 Links and Pictures: the Markdown in a dark box, and the page with a link and a picture
p = Pic("A finished page with a blue link that says Bus times and a picture of the sun setting over the sea, above the Markdown marks that make them: square brackets, round brackets and an exclamation mark")
y0 = p.window(90, 14, 300, 216)
p.text(110, y0 + 34, "Bus times", 24, anchor="start", fill="#1d4ed8", extra=' text-decoration="underline"')
p.raw(f'<g transform="translate(110 {y0 + 50})"><rect width="186" height="124" fill="#f97316"/><rect width="186" height="44" fill="#be185d"/><rect y="40" width="186" height="16" fill="#ea580c"/>'
      '<circle cx="84" cy="78" r="27" fill="#fde047"/><rect y="78" width="186" height="46" fill="#1e3a8a"/><path d="M67 88H101M72 98H96M77 108H91" stroke="#fde047" stroke-width="3"/>'
      '<path d="M148 56V80L132 80Z" fill="#ffffff"/><path d="M131 84H162L156 94H137Z" fill="#0f172a"/></g>')
p.rect(14, 244, 452, 84, ("#0b1220", "#334155"), 8, 2)
for y, parts in ((278, (("[", 1), ("Bus times", 0), ("](", 1), ("address", 0), (")", 1))), (312, (("![", 1), ("Sun over the sea", 0), ("](", 1), ("sunset.jpg", 0), (")", 1)))):
    x = 30
    for s, mark in parts:
        p.text(x, y, s, 21, bool(mark), mono=True, anchor="start", fill="#fcd34d" if mark else "#f8fafc")
        x += len(s) * 12.6
c.add(3, "section-3-links-and-pictures.svg", p)

# 4 Code and Tables: a finished page with a code block and a table, next to the marks that make them
p = Pic("A finished page with a grey code box and a table of keys and actions, next to the marks that make them: three backticks for the code box, and pipes and dashes for the table")
p.rect(14, 40, 150, 266, ("#0b1220", "#334155"), 8, 2)
for y, mark, words in ((78, "```", ""), (106, "", "JUMP"), (134, "```", ""), (206, "|", "Key"), (240, "|---|", ""), (274, "|", "A")):
    p.text(30, y, mark, 21, True, mono=True, anchor="start", fill="#fcd34d")
    p.text(30 + (len(mark) + (1 if mark else 0)) * 12.6, y, words, 21, mono=True, anchor="start", fill="#f8fafc")
p.line("M170 100H200")
p.line("M170 234H200")
y0 = p.window(210, 40, 256, 266)
p.rect(228, 76, 220, 54, ("#e2e8f0", "#e2e8f0"), 6, 1)
p.text(244, 111, "JUMP", 24, mono=True, anchor="start")
for r, row in enumerate((("Key", "Action"), ("A", "Jump"), ("D", "Duck"))):
    for x, w, cell in ((228, 80, row[0]), (308, 140, row[1])):
        p.rect(x, 156 + r * 44, w, 44, ("#eef2f6" if r == 0 else "#ffffff", "#94a3b8"), 0, 2)
        p.text(x + 12, 186 + r * 44, cell, 22, r == 0, anchor="start")
c.add(4, "section-4-code-and-tables.svg", p)

# 5 Extras and Different Apps: a page with tick boxes and a tip box, next to the marks that make them
p = Pic("A finished page with a ticked box, an empty box and a green tip box, next to the marks that make them: square brackets for the boxes and an exclamation mark for the tip box")
p.rect(14, 40, 170, 266, ("#0b1220", "#334155"), 8, 2)
for y, mark in ((100, "- [x]"), (148, "- [ ]"), (232, "> [!TIP]"), (268, ">")):
    p.text(30, y, mark, 22, True, mono=True, anchor="start", fill="#fcd34d")
p.line("M190 118H220")
p.line("M190 242H220")
y0 = p.window(230, 40, 236, 266)
for y, words, on in ((84, "Maths", True), (132, "Science", False)):
    p.rect(250, y, 22, 22, ("#1d4ed8", "#1d4ed8") if on else ("#ffffff", "#64748b"), 4, 3)
    p.text(286, y + 19, words, 22, anchor="start")
p.raw('<path d="M254 95l5 6l9-11" fill="none" stroke="#ffffff" stroke-width="4"/>')
p.rect(246, 196, 204, 90, ("#f0fdf4", "#f0fdf4"), 0, 1)
p.rect(246, 196, 7, 90, ("#15803d", "#15803d"), 0, 1)
p.text(268, 230, "Tip", 23, True, anchor="start", fill="#15803d")
p.text(268, 264, "Start early.", 20, anchor="start")
c.add(5, "section-5-extras.svg", p)

# 6 Write a README: a finished README next to the marks that make it
p = Pic("A finished README page with a title, a description, numbered steps and a link, next to the marks #, ##, 1. and [ ]( ) that make them")
p.rect(14, 40, 150, 266, ("#0b1220", "#334155"), 8, 2)
for y, mark in ((90, "#"), (174, "##"), (214, "1."), (282, "[ ]( )")):
    p.text(30, y, mark, 22, True, mono=True, anchor="start", fill="#fcd34d")
for y in (82, 166, 206, 274):
    p.line(f"M134 {y}H202")
y0 = p.window(210, 40, 256, 266)
p.text(228, 94, "Dice Quest", 30, True, anchor="start")
p.text(228, 132, "A board game.", 19, anchor="start")
p.text(228, 176, "How to play", 23, True, anchor="start")
p.text(228, 214, "1. Roll the dice.", 19, anchor="start")
p.text(228, 242, "2. Move.", 19, anchor="start")
p.text(228, 282, "Read the rules", 19, anchor="start", fill="#1d4ed8", extra=' text-decoration="underline"')
c.add(6, "section-6-readme.svg", p)

c.patch()
