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

c.patch()
