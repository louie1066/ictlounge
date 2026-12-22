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

c.patch()
