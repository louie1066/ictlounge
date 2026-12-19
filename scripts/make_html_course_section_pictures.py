#!/usr/bin/env python3
"""Section pictures for HTML Basic (images/html-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("html-course")

# 1 Meet HTML: code on the left, the browser page on the right
p = Pic("A few lines of HTML code with html, body and a p tag saying Hello, and the web page a browser shows from them")
p.code(14, 60, 214, ["<html>", "  <body>", "    <p>Hello!</p>", "  </body>", "</html>"], 16)
p.line("M232 130H268")
y0 = p.window(274, 56, 192, 150)
p.text(370, y0 + 62, "Hello!", 28, True)
p.text(120, 232, "code", 18, fill=LINE); p.text(370, 232, "web page", 18, fill=LINE)
c.add(1, "section-1-meet-html.svg", p)

# 2 Headings and Text
p = Pic("A web page showing six sizes of heading from big to small, then a paragraph of text; the tags h1, h2, h3 and p are named at the side")
y0 = p.window(24, 24, 432, 292)
for txt, size, y, tag in [("Heading 1", 36, 92, "h1"), ("Heading 2", 28, 134, "h2"), ("Heading 3", 22, 168, "h3")]:
    p.text(48, y, txt, size, True, anchor="start"); p.text(432, y, tag, 18, True, mono=True, anchor="end", fill=LINE)
for k, w in enumerate([330, 360, 280]):
    p.rect(48, 196 + k * 22, w, 11, GREY, 5, 0)
p.text(432, 226, "p", 18, True, mono=True, anchor="end", fill=LINE)
p.text(48, 296, "br starts a new line", 17, anchor="start", fill=LINE)
c.add(2, "section-2-headings-text.svg", p)

# 3 Font Colour, Size and Style
p = Pic("A web page with red text, big text, small text and bold italic text, with the code style equals color red, font-size 24 pixels")
y0 = p.window(24, 20, 432, 300)
p.text(48, 84, "Red text", 28, True, anchor="start", fill="#dc2626")
p.text(48, 138, "Big text", 40, anchor="start")
p.text(48, 170, "Small text", 17, anchor="start")
p.text(48, 214, "Bold and italic", 26, True, anchor="start", extra=' font-style="italic"')
p.code(48, 242, 384, ['style="color: red;"', 'style="font-size: 40px;"'], 16)
c.add(3, "section-3-font-style.svg", p)

# 4 Background Colour and Colour Codes
p = Pic("Four colour swatches, red, blue, gold and green, each named with its hexadecimal code such as FF0000")
for k, (name, hexc, fill) in enumerate([("red", "#FF0000", "#ff0000"), ("blue", "#0000FF", "#0000ff"), ("gold", "#FFD700", "#ffd700"), ("green", "#008000", "#008000")]):
    x = 19 + k * 114
    p.parts.append(f'<rect x="{x}" y="40" width="100" height="100" rx="10" fill="{fill}" stroke="{INK}" stroke-width="3"/>')
    p.text(x + 50, 172, name, 20, True, mono=True); p.text(x + 50, 198, hexc, 17, mono=True, fill=LINE)
p.code(80, 240, 320, ["background-color: gold;", "color: #0000FF;"], 17)
c.add(4, "section-4-colours.svg", p)

# 5 Images
p = Pic("A web page holding a picture of green hills under a blue sky with a sun, with the code img src and alt text below it")
y0 = p.window(70, 18, 340, 236)
p.rect(104, y0 + 16, 272, 150, ("#bae6fd", INK), 4, 2)
p.circle(334, y0 + 52, 20, ("#fbbf24", "#b45309"), 2)
p.parts.append(f'<polygon points="104,{y0 + 166} 190,{y0 + 70} 270,{y0 + 166}" fill="#4ade80" stroke="#15803d" stroke-width="2"/>')
p.parts.append(f'<polygon points="220,{y0 + 166} 300,{y0 + 94} 376,{y0 + 166}" fill="#22c55e" stroke="#15803d" stroke-width="2"/>')
p.code(40, 268, 400, ['<img src="hills.jpg" alt="Green hills">'], 16)
c.add(5, "section-5-images.svg", p)

# 6 Hyperlinks
p = Pic("Two web pages joined by a link: clicking the underlined link on the first page takes you to the second page; the code is an a tag with href")
y0 = p.window(14, 40, 200, 150)
p.text(114, y0 + 78, "Click here", 24, True, fill="#1d4ed8", extra=' text-decoration="underline"')
y1 = p.window(266, 40, 200, 150)
p.text(366, y1 + 78, "New page", 24, True)
p.line("M216 118H262"); p.text(240, 104, "link", 18, True)
p.code(50, 226, 380, ['<a href="page2.html">Click here</a>'], 16)
c.add(6, "section-6-links.svg", p)

# 7 Final Project
p = Pic("A finished web page with a heading, a picture, a paragraph and a link, beside a checklist: headings, image, link and colours")
y0 = p.window(14, 20, 300, 300)
p.rect(15.5, y0 + 1.5, 297, 40, ("#1d4ed8", "#1d4ed8"), 0, 0); p.text(164, y0 + 29, "My Web Page", 21, True, fill="#ffffff")
p.rect(34, y0 + 56, 130, 86, ("#bae6fd", INK), 4, 2)
p.parts.append(f'<polygon points="34,{y0 + 142} 86,{y0 + 90} 138,{y0 + 142}" fill="#4ade80" stroke="#15803d" stroke-width="2"/>')
for k, w in enumerate([100, 90]):
    p.rect(180, y0 + 62 + k * 22, w, 11, GREY, 5, 0)
for k, w in enumerate([250, 230, 200]):
    p.rect(34, y0 + 160 + k * 20, w, 11, GREY, 5, 0)
p.text(34, y0 + 252, "Read more", 20, True, anchor="start", fill="#1d4ed8", extra=' text-decoration="underline"')
for k, txt in enumerate(["Headings", "Image", "Link", "Colours"]):
    p.tick(352, 78 + k * 64); p.text(374, 85 + k * 64, txt, 20, True, anchor="start")
c.add(7, "section-7-final-project.svg", p)

c.patch()
