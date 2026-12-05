#!/usr/bin/env python3
"""Draws the overview picture for each IGCSE ICT practical unit (images/units/<unit>-overview.svg).

Same look as the theory unit pictures: 480x360 (4:3), pale blue gradient with dots, navy outlines (#1f3b57),
orange accent (#EF5D15), white cards. Any text is 17px or larger. Run from the repository root:
    python3 scripts/make_practical_overviews.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "images" / "units"
INK, ORANGE, BLUE, YELLOW, GREEN, SKY = "#1f3b57", "#EF5D15", "#1d5f8a", "#F6B73C", "#2f9e6e", "#5aa9d6"
GREY, GREY2, PALE = "#cfd9e3", "#9db3c6", "#eaf4fb"
FONT = "Verdana, 'DejaVu Sans', Arial, sans-serif"

HEAD = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360" width="960" height="720" font-family="{FONT}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6fafd"/><stop offset="1" stop-color="#dcebf6"/></linearGradient>
<pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.3" fill="#b9cfe2" opacity=".55"/></pattern>
<filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#1f3b57" flood-opacity=".22"/></filter>
<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="18" markerHeight="18" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ORANGE}"/></marker>
</defs>
<rect x="1" y="1" width="478" height="358" rx="14" fill="url(#bg)"/>
<rect x="1" y="1" width="478" height="358" rx="14" fill="url(#dots)"/>
'''
TAIL = "</svg>\n"


def rect(x, y, w, h, fill="#fff", stroke=INK, sw=2.6, rx=6, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{s} {extra}/>'


def card(x, y, w, h, fill="#fff", rx=8):
    return rect(x, y, w, h, fill, INK, 2.6, rx, 'filter="url(#sh)"')


def line(x1, y1, x2, y2, stroke=GREY2, sw=3, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'


def text_lines(x, y, widths, gap=11, stroke=GREY, sw=4):
    return "".join(line(x, y + i * gap, x + w, y + i * gap, stroke, sw) for i, w in enumerate(widths))


def text(x, y, s, size=20, fill=INK, weight=700, anchor="middle"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def circle(cx, cy, r, fill="#fff", stroke=INK, sw=2.6):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{s}/>'


def path(d, fill="none", stroke=INK, sw=2.6, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def arrow(x1, y1, x2, y2):
    return line(x1, y1, x2, y2, ORANGE, 4.5, 'marker-end="url(#ar)"')


def folder(x, y, w=70, h=50, fill=YELLOW):
    return (path(f"M{x},{y+8} L{x},{y+h} L{x+w},{y+h} L{x+w},{y+12} L{x+w*0.45},{y+12} L{x+w*0.38},{y} L{x+4},{y} Z", fill)
            + path(f"M{x},{y+14} L{x+w},{y+14}", stroke=INK, sw=2))


def file_icon(x, y, w=64, h=80, label="", fill="#fff", tag=BLUE):
    fold = 16
    g = path(f"M{x},{y} L{x+w-fold},{y} L{x+w},{y+fold} L{x+w},{y+h} L{x},{y+h} Z", fill)
    g += path(f"M{x+w-fold},{y} L{x+w-fold},{y+fold} L{x+w},{y+fold}", "#e5edf4", sw=2.2)
    if label:
        g += rect(x + 6, y + h - 30, w - 12, 22, tag, None, 0, 4) + text(x + w / 2, y + h - 13, label, 17, "#fff", 700)
    return g


def magnifier(cx, cy, r=22):
    return (circle(cx, cy, r, "#ffffffcc", INK, 4) + line(cx + r * 0.72, cy + r * 0.72, cx + r * 1.7, cy + r * 1.7, INK, 7)
            + line(cx + r * 0.72, cy + r * 0.72, cx + r * 1.7, cy + r * 1.7, ORANGE, 3.4))


def window(x, y, w, h, bar=BLUE):
    return (card(x, y, w, h) + rect(x, y, w, 24, bar, INK, 2.6, 8) + rect(x, y + 14, w, 10, bar, None, 0, 0)
            + circle(x + 14, y + 12, 4.2, "#fff", None) + circle(x + 28, y + 12, 4.2, "#ffffffaa", None)
            + circle(x + 42, y + 12, 4.2, "#ffffff77", None))


# ---------------------------------------------------------------- the eleven pictures
def file_management():
    g = card(24, 40, 190, 280)
    g += folder(40, 56, 74, 52) + text_lines(124, 76, [60], stroke=GREY2)
    g += line(52, 112, 52, 232, GREY2, 3) + line(52, 160, 80, 160, GREY2, 3) + line(52, 232, 80, 232, GREY2, 3)
    g += folder(80, 136, 62, 44) + text_lines(150, 156, [44])
    g += folder(80, 208, 62, 44, "#fbd37f") + text_lines(150, 228, [44])
    g += file_icon(150, 262, 34, 44, "", PALE) + text_lines(54, 276, [74], stroke=GREY)
    g += arrow(222, 150, 262, 150)
    g += file_icon(272, 52, 64, 82, "PDF", "#fff", ORANGE) + file_icon(350, 52, 64, 82, "CSV", "#fff", GREEN)
    g += file_icon(272, 168, 64, 82, "TXT", "#fff", BLUE)
    # compressed file: a small box with a zip down the middle
    g += card(352, 176, 62, 74, "#fff", 6) + rect(376, 176, 14, 74, YELLOW, INK, 2.2, 0)
    g += "".join(rect(376, 184 + i * 14, 14, 7, INK if i % 2 else "#fff", None, 0, 0) for i in range(4))
    g += path("M300,268 L300,290 M284,282 L300,298 L316,282", stroke=ORANGE, sw=4.5)
    g += path("M364,270 L376,282 M414,270 L402,282", stroke=ORANGE, sw=4.5)
    g += text(383, 316, "ZIP", 19, INK)
    g += text(344, 340, "Save, export and compress", 17, INK, 700)
    return g, "Illustration of file management: a folder structure with subfolders and files, an arrow to files saved as PDF, CSV and TXT formats, and a zipped file that has been made smaller."


def images():
    g = card(70, 46, 340, 226, "#fff", 10)
    g += rect(86, 62, 308, 194, "#bfe0f5", None, 0, 4)
    g += circle(150, 112, 22, YELLOW, INK, 2.6)
    g += path("M86,256 L186,148 L246,206 L296,156 L394,256 Z", GREEN)
    g += path("M186,148 L206,170 L190,166 L176,176 Z", "#fff", sw=2)
    # crop corners
    for (x, y, dx, dy) in [(80, 56, 1, 1), (400, 56, -1, 1), (80, 262, 1, -1), (400, 262, -1, -1)]:
        g += path(f"M{x},{y+dy*34} L{x},{y} L{x+dx*34},{y}", stroke=ORANGE, sw=6)
    # tools along the bottom
    g += card(40, 296, 78, 46, "#fff", 8) + path("M58,330 L58,308 L100,308", stroke=ORANGE, sw=4) + path("M66,336 L66,314 M52,322 L96,322", stroke=INK, sw=3)
    g += card(130, 296, 78, 46, "#fff", 8) + path("M156,332 L156,306 L184,306 M156,332 L184,332 L184,306", stroke=INK, sw=3)
    g += arrow(166, 322, 184, 308)
    g += card(220, 296, 78, 46, "#fff", 8) + path("M244,310 A16,16 0 1 1 238,330", stroke=INK, sw=3.6) + path("M232,332 L240,330 L238,320", stroke=ORANGE, sw=3.6)
    g += card(310, 296, 78, 46, "#fff", 8) + circle(349, 319, 14, "#fff", INK, 3) + path("M349,319 L349,305 A14,14 0 0 1 349,333 Z", INK, sw=1)
    g += card(400, 296, 40, 46, "#fff", 8) + text(420, 327, "+", 28, ORANGE, 700)
    return g, "Illustration of editing an image: a landscape picture with orange crop corners, and tools below for cropping, resizing, rotating and changing brightness and contrast, and a plus button for layering images."


def layout():
    g = card(120, 26, 240, 308, "#fff", 8)
    g += rect(132, 34, 216, 24, "#e6f0f8", None, 0, 4) + text_lines(142, 46, [70], stroke=GREY2) + text(332, 52, "1", 17, INK, 700)
    g += text_lines(140, 80, [130, 190, 190], 12, GREY, 5)
    # picture with text wrapped round it
    g += rect(140, 126, 68, 56, "#bfe0f5", INK, 2.4, 4) + path("M140,182 L168,148 L186,168 L196,156 L208,182 Z", GREEN, sw=2) + circle(184, 140, 6, YELLOW, INK, 2)
    g += text_lines(218, 134, [118, 118, 118, 118], 14, GREY, 5)
    g += text_lines(140, 196, [196], 12, GREY, 5)
    # table
    g += rect(140, 212, 200, 74, "#fff", INK, 2.4, 3)
    g += rect(140, 212, 200, 18, "#cfe3f2", INK, 2.4, 3)
    for i in (1, 2): g += line(140 + 66.6 * i, 212, 140 + 66.6 * i, 286, INK, 2)
    for y in (230, 249, 268): g += line(140, y, 340, y, INK, 2)
    g += rect(132, 296, 216, 26, "#e6f0f8", None, 0, 4) + text_lines(142, 309, [76], stroke=GREY2) + text(332, 315, "Page 1", 17, INK, 700).replace('text-anchor="middle"', 'text-anchor="end"')
    g += text(52, 54, "Header", 17, BLUE, 700) + arrow(86, 54, 120, 46)
    g += text(52, 322, "Footer", 17, BLUE, 700) + arrow(86, 316, 120, 310)
    g += text(420, 160, "Wrap", 17, BLUE, 700) + path("M404,166 L372,150", stroke=ORANGE, sw=4.5, extra='marker-end="url(#ar)"')
    g += text(420, 256, "Table", 17, BLUE, 700) + path("M404,262 L346,252", stroke=ORANGE, sw=4.5, extra='marker-end="url(#ar)"')
    return g, "Illustration of a document layout: a page with a header at the top, a footer with a page number at the bottom, a picture with text wrapped around it and a table."


def styles():
    g = card(24, 36, 150, 288, "#fff", 8) + text(99, 64, "Styles", 19, BLUE, 700)
    items = [("Heading", ORANGE), ("Subtitle", BLUE), ("Body", GREY2), ("Bullets", GREEN)]
    y = 82
    for label, col in items:
        g += rect(36, y, 126, 46, "#f6fafd", INK, 2.2, 5) + rect(36, y, 8, 46, col, None, 0, 3)
        g += text(100, y + 31, label, 17, INK, 700)
        y += 56
    g += arrow(182, 180, 224, 180)
    g += card(232, 36, 224, 288, "#fff", 8)
    g += rect(248, 54, 140, 26, ORANGE, None, 0, 4) + text(318, 73, "Heading", 18, "#fff", 700)
    g += rect(248, 92, 100, 18, BLUE, None, 0, 4) + text(298, 106, "Subtitle", 17, "#fff", 700)
    g += text_lines(248, 130, [190, 196, 170], 13, GREY, 5)
    for i in range(3):
        g += circle(254, 190 + i * 22, 4.6, GREEN, None) + line(268, 190 + i * 22, 268 + [120, 150, 100][i], 190 + i * 22, GREY, 5)
    g += text_lines(248, 266, [196, 150], 13, GREY, 5)
    g += rect(248, 292, 196, 22, PALE, INK, 2, 4) + text(346, 309, "House style", 17, INK, 700)
    return g, "Illustration of styles: a panel of styles for heading, subtitle, body text and bullets, with an arrow to a document that uses them consistently, labelled house style."


def proofing():
    g = card(60, 30, 250, 300, "#fff", 8)
    g += text_lines(80, 62, [190, 210, 120], 14, GREY, 5)
    # misspelled word with red wavy underline
    g += line(80, 106, 120, 106, GREY, 5) + line(128, 106, 188, 106, GREY2, 5)
    g += path("M128,114 q5,-6 10,0 t10,0 t10,0 t10,0 t10,0 t10,0", stroke="#d33a2c", sw=2.6)
    g += text_lines(80, 134, [200, 170], 14, GREY, 5)
    g += line(80, 190, 150, 190, GREY, 5) + line(158, 190, 210, 190, GREY2, 5)
    g += path("M158,198 q5,-6 10,0 t10,0 t10,0 t10,0 t10,0", stroke=GREEN, sw=2.6)
    g += text_lines(80, 218, [210, 190, 150], 14, GREY, 5)
    g += card(80, 272, 210, 42, PALE, 8) + circle(104, 293, 13, GREEN, INK, 2.4) + path("M97,293 L102,298 L112,287", stroke="#fff", sw=3.4)
    g += text(206, 300, "Checked", 18, INK, 700)
    g += magnifier(326, 118, 34)
    g += card(344, 188, 110, 64, "#fff", 8) + text(399, 216, "abc", 19, INK, 700) + path("M370,232 L384,244 L412,222", stroke=GREEN, sw=5)
    g += text(399, 280, "Spelling", 17, BLUE, 700)
    g += card(344, 292, 110, 40, "#fff", 8) + text(399, 319, "Verify", 18, INK, 700)
    return g, "Illustration of proofing: a document with a red wavy underline under a misspelt word and a green underline for grammar, a magnifying glass, a spelling check with a tick, and a verified badge."


def graphs_and_charts():
    g = card(30, 34, 420, 292, "#fff", 10)
    g += line(78, 74, 78, 270, INK, 3.4) + line(78, 270, 424, 270, INK, 3.4)
    for i, y in enumerate((226, 182, 138, 94)):
        g += line(78, y, 424, y, "#dfe8f0", 2)
    bars = [(104, 78, SKY), (150, 112, SKY), (196, 70, SKY), (242, 150, SKY), (288, 128, SKY), (334, 176, SKY)]
    for x, h, c in bars:
        g += rect(x, 270 - h, 30, h, c, INK, 2.4, 3)
    g += path("M119,200 L165,150 L211,176 L257,110 L303,134 L349,92", stroke=ORANGE, sw=5)
    for x, y in [(119, 200), (165, 150), (211, 176), (257, 110), (303, 134), (349, 92)]:
        g += circle(x, y, 7, "#fff", ORANGE, 3.4)
    g += text(250, 302, "Title and axis labels", 17, BLUE, 700)
    # small pie
    g += circle(396, 100, 32, "#fff", INK, 2.8) + path("M396,100 L396,68 A32,32 0 0 1 428,100 Z", ORANGE, sw=2.4) + path("M396,100 L428,100 A32,32 0 0 1 380,128 Z", YELLOW, sw=2.4)
    return g, "Illustration of a chart: blue columns with an orange line showing a second set of data above them, on labelled axes, with a small pie chart at the top right."


def document_production():
    g = card(60, 54, 250, 280, "#fff", 8)
    # ruler with tab stops
    g += rect(60, 30, 250, 24, "#fff7e0", INK, 2.4, 4)
    for i in range(12): g += line(76 + i * 20, 54, 76 + i * 20, 48 if i % 2 else 42, INK, 2)
    g += path("M116,56 L116,66 M96,56 L96,66", stroke=ORANGE, sw=4)
    # margins and two columns
    g += rect(80, 74, 210, 244, "none", GREY2, 2, 0, 'stroke-dasharray="6 5"')
    g += rect(86, 80, 96, 22, PALE, None, 0, 3) + text_lines(92, 91, [60], stroke=BLUE, sw=5)
    g += text_lines(90, 120, [86, 80, 86, 70, 84, 80, 86, 60, 84, 76], 14, GREY, 5)
    g += text_lines(196, 92, [86, 80, 86, 70, 84, 80, 86, 60, 84, 76, 82, 70, 86, 50], 14, GREY, 5)
    g += line(190, 78, 190, 314, GREY2, 2, 'stroke-dasharray="4 5"')
    # page break
    g += line(60, 310, 310, 310, ORANGE, 3.4, 'stroke-dasharray="9 7"')
    g += text(386, 310, "Page break", 17, ORANGE, 700)
    # tool tiles
    tiles = [(334, 54, "B"), (394, 54, "I"), (334, 112, "U"), (394, 112, "&#8226;")]
    for x, y, s in tiles:
        g += card(x, y, 48, 46, "#fff", 8) + text(x + 24, y + 32, s, 24, BLUE if s != "&#8226;" else ORANGE, 700)
    g += card(334, 170, 108, 46, "#fff", 8) + text(388, 200, "Tab", 20, INK, 700) + arrow(352, 211, 372, 211)
    g += card(334, 228, 108, 46, "#fff", 8) + text(388, 258, "Margins", 18, INK, 700)
    g += path("M300,92 L300,134 L312,124 L324,134 L324,92 Z", ORANGE, sw=2.4)
    return g, "Illustration of document production: a page with a tab ruler along the top, dashed margins, two columns of text, an orange page break line, and formatting tiles for bold, italic, underline, bullets, tabs and margins."


def data_manipulation():
    g = card(24, 40, 214, 156, "#fff", 8)
    g += rect(24, 40, 214, 28, BLUE, INK, 2.6, 8) + rect(24, 56, 214, 12, BLUE, None, 0, 0)
    g += text(60, 60, "ID", 17, "#fff") + text(130, 60, "Name", 17, "#fff") + text(204, 60, "Class", 17, "#fff")
    for i in range(4):
        y = 68 + i * 32
        g += rect(24, y, 214, 32, "#fff" if i % 2 == 0 else "#f1f7fc", INK, 2.2, 0)
        g += line(40, y + 16, 80, y + 16, GREY2, 4) + line(100, y + 16, 156, y + 16, GREY, 4) + line(176, y + 16, 214, y + 16, GREY, 4)
    # key
    g += card(24, 220, 214, 104, "#fff", 8) + rect(24, 220, 214, 26, "#cfe3f2", INK, 2.6, 8) + rect(24, 236, 214, 10, "#cfe3f2", None, 0, 0)
    g += text(76, 239, "Class", 17, INK) + text(180, 239, "Room", 17, INK)
    for i in range(2):
        y = 246 + i * 36
        g += rect(24, y, 214, 36, "#fff", INK, 2.2, 0) + line(46, y + 18, 106, y + 18, GREY2, 4) + line(142, y + 18, 214, y + 18, GREY, 4)
    # relationship line
    g += path("M238,134 C268,134 268,266 238,266", stroke=ORANGE, sw=4.5)
    g += text(266, 205, "1", 17, ORANGE) + text(256, 252, "&#8734;", 20, ORANGE)
    # filter / query and sort
    g += card(312, 40, 150, 100, "#fff", 8) + text(387, 72, "Query", 19, BLUE) + path("M338,92 L436,92 L400,116 L400,134 L374,126 L374,116 Z", ORANGE, sw=2.6)
    g += card(312, 158, 150, 80, "#fff", 8) + text(387, 188, "Sort", 19, BLUE) + path("M350,206 L350,228 M342,220 L350,228 L358,220", stroke=INK, sw=3.4) + text(404, 226, "A-Z", 19, INK)
    g += card(312, 256, 150, 68, "#fff", 8) + text(387, 296, "Report", 19, BLUE) + text_lines(332, 270, [110], stroke=GREY2, sw=4)
    return g, "Illustration of a database: two linked tables with a relationship line between them, and tiles for a query with a filter, sorting from A to Z, and a report."


def presentations():
    g = card(150, 34, 316, 222, "#fff", 8)
    g += rect(166, 50, 284, 36, BLUE, None, 0, 4) + text(308, 76, "Title", 22, "#fff", 700)
    # chart on slide
    for i, (x, h) in enumerate([(186, 40), (220, 66), (254, 92)]):
        g += rect(x, 232 - h, 24, h, SKY, INK, 2.2, 2)
    g += line(176, 232, 306, 232, INK, 3)
    g += text_lines(332, 112, [100, 86, 100, 70], 18, GREY, 5)
    g += circle(396, 214, 22, ORANGE, INK, 2.6) + path("M390,203 L408,214 L390,225 Z", "#fff", None, 0)
    # slide sorter on the left
    for i in range(3):
        y = 40 + i * 74
        g += card(24, y, 100, 62, "#fff", 6) + rect(32, y + 8, 84, 12, BLUE if i == 0 else GREY2, None, 0, 2) + text_lines(34, y + 32, [60, 44], 12, GREY, 4)
        if i == 0: g += rect(24, y, 100, 62, "none", ORANGE, 4, 6)
    # presenter notes and transition
    g += card(150, 276, 316, 56, "#fff", 8) + text(190, 310, "Notes", 18, BLUE, 700) + text_lines(236, 296, [200, 150], 14, GREY, 5)
    g += path("M62,262 L62,300", stroke=ORANGE, sw=4.5, extra='marker-end="url(#ar)"')
    return g, "Illustration of a presentation: a slide with a title, a bar chart, text and a play button, a column of slide thumbnails on the left with the first one selected, and a notes panel below the slide."


def data_analysis():
    g = card(26, 36, 428, 288, "#fff", 8)
    g += rect(26, 36, 428, 36, "#eaf4fb", INK, 2.6, 8) + rect(26, 60, 428, 12, "#eaf4fb", None, 0, 0)
    g += rect(36, 42, 44, 24, "#fff", INK, 2.2, 4) + text(58, 60, "B2", 17, INK)
    g += text(100, 61, "fx", 20, ORANGE, 700, "start") + rect(128, 44, 310, 20, "#fff", INK, 2.2, 4) + text(136, 60, "=SUM(B2:B5)", 17, INK, 400, "start")
    cols = [66, 176, 286, 396]
    xs = [26, 66, 176, 286, 454]
    ys = [72, 112, 152, 192, 232, 272, 312]
    # grid
    for x in xs[1:-1]: g += line(x, 72, x, 324, "#c4d2df", 2)
    for y in ys[1:]: g += line(26, y, 454, y, "#c4d2df", 2)
    # header row
    g += rect(26, 72, 428, 40, "#dfe9f2", None, 0, 0)
    for x in xs[1:-1]: g += line(x, 72, x, 112, "#c4d2df", 2)
    for i, c in enumerate("ABC"): g += text([121, 231, 341][i], 99, c, 19, BLUE, 700)
    for i, n in enumerate("12345"): g += text(46, 139 + i * 40, n, 17, BLUE, 700) if i < 5 else ""
    # cell values
    vals = [(121, 139, 48), (121, 179, 62), (121, 219, 40), (121, 259, 70)]
    for x, y, w in vals: g += line(x - w / 2, y, x + w / 2, y, GREY2, 5)
    for y, w in [(139, 44), (179, 60), (219, 50), (259, 36)]: g += line(231 - w / 2, y, 231 + w / 2, y, GREY2, 5)
    # conditional formatting + total
    g += rect(286, 152, 168, 40, "#ffd9c4", None, 0, 0) + rect(286, 232, 168, 40, "#cdeedd", None, 0, 0)
    for y, w in [(139, 40), (179, 56), (219, 44), (259, 66)]: g += line(341 - w / 2, y, 341 + w / 2, y, GREY2, 5)
    g += rect(176, 272, 110, 40, "#fff3d6", INK, 3, 0) + text(231, 299, "&#931;", 24, ORANGE, 700)
    g += rect(26, 72, 428, 252, "none", INK, 2.6, 8)
    return g, "Illustration of a spreadsheet: a grid of cells with column letters and row numbers, a formula bar showing a sum formula, orange and green conditional formatting on some cells, and a total cell with a sigma sign."


def website_authoring():
    g = window(24, 40, 264, 280)
    g += rect(36, 74, 240, 22, "#f1f7fc", INK, 2.2, 11) + circle(48, 85, 4, GREEN, None, 0) + text(160, 90, "www.school.edu.mo", 17, INK, 400)
    g += rect(36, 106, 240, 40, BLUE, None, 0, 4) + text(156, 134, "My Website", 21, "#fff", 700)
    g += rect(36, 156, 70, 100, "#cfe3f2", None, 0, 4) + text_lines(46, 172, [50, 50, 50], 22, BLUE, 5)
    g += rect(116, 156, 160, 56, "#bfe0f5", None, 0, 4) + path("M116,212 L150,180 L176,202 L196,188 L220,212 Z", GREEN, sw=2) + circle(240, 174, 8, YELLOW, INK, 2)
    g += text_lines(116, 228, [150, 130, 150], 14, GREY, 5)
    g += rect(36, 266, 240, 40, "#eaf4fb", None, 0, 4)
    # layers
    layers = [(310, 52, BLUE, "HTML"), (310, 142, ORANGE, "CSS"), (310, 232, GREEN, "JS")]
    for (x, y, col, lab) in layers:
        g += (f'<path d="M{x},{y+26} L{x+70},{y} L{x+146},{y+26} L{x+146},{y+52} L{x+70},{y+78} L{x},{y+52} Z" fill="{col}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round" filter="url(#sh)"/>'
              + text(x + 73, y + 44, lab, 22, "#fff", 700))
    g += text(240, 346, "Content, style, behaviour", 17, BLUE, 700)
    return g, "Illustration of website authoring: a web browser window showing a page with a heading, menu, picture and text, next to three stacked layers labelled HTML, CSS and JS for content, style and behaviour."


UNITS = {
    "file-management": file_management, "images": images, "layout": layout, "styles": styles,
    "proofing": proofing, "graphs-and-charts": graphs_and_charts, "document-production": document_production,
    "data-manipulation": data_manipulation, "presentations": presentations, "data-analysis": data_analysis,
    "website-authoring": website_authoring,
}

if __name__ == "__main__":
    import json
    alts = {}
    for unit, fn in UNITS.items():
        body, alt = fn()
        (OUT / f"{unit}-overview.svg").write_text(HEAD + body + TAIL, encoding="utf-8")
        alts[unit] = {"file": f"{unit}-overview.svg", "alt": alt}
    print(json.dumps(alts, indent=2))  # the alt text lives in content/units/images.json
    print("wrote", len(alts), "pictures", file=__import__("sys").stderr)
