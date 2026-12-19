#!/usr/bin/env python3
"""Section pictures for CSS Basic (images/css-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("css-course")

# 1 Meet CSS: the parts of a rule, colour coded
p = Pic("A CSS rule, h1 { color: blue; }, with the selector h1, the property color and the value blue each marked, and the blue heading it makes")
p.rect(18, 40, 250, 150, ("#f8fafc", "#94a3b8"), 8, 2)
p.rect(30, 56, 48, 36, AMBER, 5, 2); p.text(36, 84, "h1", 26, True, mono=True, anchor="start")
p.text(92, 84, "{", 26, True, mono=True, anchor="start")
p.rect(56, 100, 92, 36, BLUE, 5, 2); p.text(62, 128, "color", 26, True, mono=True, anchor="start")
p.text(150, 128, ":", 26, True, mono=True, anchor="start")
p.rect(176, 100, 68, 36, GREEN, 5, 2); p.text(182, 128, "blue", 26, True, mono=True, anchor="start")
p.text(246, 128, ";", 26, True, mono=True, anchor="start")
p.text(30, 172, "}", 26, True, mono=True, anchor="start")
y0 = p.window(296, 40, 170, 120)
p.text(381, y0 + 68, "Title", 34, True, fill="#1d4ed8")
p.line("M270 100H292")
for k, (name, col) in enumerate([("selector", AMBER), ("property", BLUE), ("value", GREEN)]):
    p.rect(30 + k * 144, 230, 128, 44, col); p.text(94 + k * 144, 260, name, 21, True)
p.text(240, 312, "what to style, what to change, how", 17, fill=LINE)
c.add(1, "section-1-meet-css.svg", p)

# 2 Selectors
p = Pic("Three selectors and what they pick out: p picks every paragraph, .note picks the element with that class, and #logo picks the one element with that id")
for k, sel in enumerate(["p", ".note", "#logo"]):
    y = 36 + k * 96
    p.rect(14, y, 120, 54, BLUE); p.text(74, y + 36, sel, 24, True, mono=True)
    p.line(f"M136 {y + 27}H206")
p.rect(210, 36, 256, 54, WHITE, 6, 2)
for k, w in enumerate([200, 220, 150]):
    p.rect(226, 48 + k * 13, w, 8, GREY, 4, 0)
p.rect(210, 132, 256, 54, AMBER); p.text(338, 166, "A note for you", 21, True)
p.rect(210, 228, 256, 54, WHITE, 6, 2); p.circle(250, 255, 21, PURPLE)
p.text(340, 262, "site logo", 21, True)
c.add(2, "section-2-selectors.svg", p)

# 3 Colours: the same teal written four ways, plus see-through
p = Pic("The same tomato-red colour written four ways: the name tomato, a hex code, rgb and hsl, and a see-through version using rgba over a checkered background")
rows = [("tomato", "#ff6347"), ("#ff6347", "#ff6347"), ("rgb(255, 99, 71)", "#ff6347"), ("hsl(9, 100%, 64%)", "#ff6347")]
for k, (txt, fill) in enumerate(rows):
    y = 24 + k * 58
    p.parts.append(f'<rect x="20" y="{y}" width="80" height="44" rx="6" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
    p.text(120, y + 30, txt, 21, True, mono=True, anchor="start")
y = 24 + 4 * 58
for i in range(4):
    for j in range(2):
        p.parts.append(f'<rect x="{20 + i * 20}" y="{y + j * 22}" width="20" height="22" fill="{"#cbd5e1" if (i + j) % 2 == 0 else "#ffffff"}"/>')
p.parts.append(f'<rect x="20" y="{y}" width="80" height="44" rx="6" fill="#ff6347" fill-opacity="0.4" stroke="{INK}" stroke-width="2"/>')
p.text(120, y + 30, "rgba(255, 99, 71, 0.4)", 19, True, mono=True, anchor="start")
c.add(3, "section-3-colours.svg", p)

# 4 Text and Fonts
p = Pic("Three kinds of font, serif, sans-serif and monospace, shown as the letters Aa, and the letter A at three font sizes: 16, 28 and 44 pixels")
for k, (fam, label) in enumerate([("Georgia, 'Times New Roman', serif", "serif"), ("Arial, Helvetica, sans-serif", "sans-serif"), ("Consolas, 'DejaVu Sans Mono', monospace", "monospace")]):
    x = 16 + k * 156
    p.rect(x, 28, 140, 112, WHITE, 8, 2)
    p.raw(f'<text x="{x + 70}" y="102" font-size="56" text-anchor="middle" fill="{INK}" font-family="{fam}">Aa</text>')
    p.text(x + 70, 168, label, 18, True, mono=True)
for k, (size, x) in enumerate([(16, 110), (28, 240), (44, 372)]):
    p.text(x, 282, "A", size, True)
    p.text(x, 316, f"{size}px", 18, mono=True, fill=LINE)
p.text(240, 210, "font-family", 18, True, mono=True, fill=LINE); p.text(240, 236, "font-size", 18, True, mono=True, fill=LINE)
c.add(4, "section-4-text-fonts.svg", p)

# 5 The Box Model
p = Pic("The CSS box model: a content box inside padding, then a border, then margin")
p.rect(70, 14, 340, 312, ("#fed7aa", "#c2410c"), 6, 2, dash="8 6")
p.rect(112, 54, 256, 232, ("#ffffff", "#1e293b"), 2, 7)
p.rect(136, 78, 208, 184, ("#bbf7d0", "#15803d"), 0, 2)
p.rect(178, 122, 124, 96, ("#bfdbfe", "#1d4ed8"), 0, 2)
p.text(240, 177, "content", 20, True)
p.text(240, 104, "padding", 19, True); p.text(240, 40, "margin", 19, True)
p.text(416, 173, "border", 19, True, anchor="start")
p.line("M412 166H370")
c.add(5, "section-5-box-model.svg", p)

# 6 Backgrounds
p = Pic("A box with a blue to green gradient background and the words Text on top in white on a dark band, with the code background linear-gradient")
p.defs.append('<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#1d4ed8"/><stop offset="1" stop-color="#22c55e"/></linearGradient>')
p.raw(f'<rect x="30" y="30" width="420" height="170" rx="10" fill="url(#g)" stroke="{INK}" stroke-width="3"/>')
p.raw('<rect x="31.5" y="92" width="417" height="48" fill="#0f172a" fill-opacity="0.72"/>')
p.text(240, 126, "Text on top", 28, True, fill="#ffffff")
p.code(40, 236, 400, ["background: linear-gradient(", "    blue, green);"], 16)
c.add(6, "section-6-backgrounds.svg", p)

# 7 Hover and Simple Effects
p = Pic("A button in its normal state and the same button when the mouse is over it, darker with a shadow and a pointer on top, with the code button:hover")
p.rect(30, 80, 160, 60, ("#1d4ed8", "#1e3a8a")); p.text(110, 118, "Hover me", 22, True, fill="#ffffff")
p.raw('<rect x="300" y="88" width="160" height="60" rx="6" fill="#1e3a8a" stroke="#172554" stroke-width="3"/>')
p.raw('<rect x="304" y="152" width="160" height="6" rx="3" fill="#0f172a" fill-opacity="0.25"/>')
p.text(380, 126, "Hover me", 22, True, fill="#ffffff")
p.raw(f'<polygon points="402,126 402,168 412,158 420,176 428,172 420,155 434,155" fill="#ffffff" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>')
p.line("M194 110H294"); p.text(110, 176, "normal", 19, True, fill=LINE); p.text(380, 206, "hover", 19, True, fill=LINE)
p.code(40, 252, 400, ["button:hover { background: navy; }"], 17)
c.add(7, "section-7-hover.svg", p)

# 8 Simple Layout
p = Pic("Three boxes in a row with display flex, and the same boxes wrapping onto a second row on a narrow screen with flex-wrap")
p.rect(14, 24, 452, 104, ("#f8fafc", "#94a3b8"), 8, 2, dash="8 5")
for k in range(3):
    p.rect(30 + k * 146, 40, 130, 72, [BLUE, GREEN, AMBER][k]); p.text(95 + k * 146, 86, str(k + 1), 28, True)
p.text(240, 158, "display: flex;", 21, True, mono=True)
p.rect(14, 184, 210, 144, ("#f8fafc", "#94a3b8"), 8, 2, dash="8 5")
for k, (x, y) in enumerate([(26, 196), (118, 196), (26, 258)]):
    p.rect(x, y, 84, 54, [BLUE, GREEN, AMBER][k]); p.text(x + 42, y + 36, str(k + 1), 24, True)
p.text(244, 240, "flex-wrap: wrap;", 19, True, mono=True, anchor="start"); p.text(244, 268, "on a narrow screen", 18, anchor="start", fill=LINE)
c.add(8, "section-8-layout.svg", p)

# 9 Final Project: Page Makeover
p = Pic("The same web page twice: on the left plain and unstyled, on the right with a blue header and coloured cards after the CSS makeover")
p.text(110, 36, "before", 20, True, fill=LINE); p.text(370, 36, "after", 20, True, fill=LINE)
y0 = p.window(14, 50, 192, 250)
p.rect(30, y0 + 16, 90, 10, ("#1e293b", "#1e293b"), 2, 0)
for k in range(7):
    p.rect(30, y0 + 44 + k * 18, 160 if k % 3 else 130, 8, GREY, 4, 0)
p.line("M210 175H266"); p.text(238, 160, "CSS", 20, True)
y1 = p.window(270, 50, 192, 250)
p.rect(271.5, y1 + 1.5, 189, 44, ("#1d4ed8", "#1d4ed8"), 0, 0); p.text(366, y1 + 31, "My Page", 21, True, fill="#ffffff")
p.rect(284, y1 + 60, 164, 62, AMBER, 8, 2); p.rect(284, y1 + 134, 164, 62, GREEN, 8, 2)
for k in range(2):
    p.rect(296, y1 + 76 + k * 74, 100, 8, ("#ffffff", "#ffffff"), 4, 0); p.rect(296, y1 + 94 + k * 74, 130, 8, ("#ffffff", "#ffffff"), 4, 0)
c.add(9, "section-9-makeover.svg", p)

c.patch()
