#!/usr/bin/env python3
"""Draws the section pictures for the Python Intermediate course page (images/python-course-2/section-N-*.svg).

Edit this script and re-run it; never hand-edit the SVG files. Every picture is 480 x 340 with a transparent
background (the page puts it on a white card in light mode and a soft grey-blue card in dark mode), text of
16px or more, and the same palette as the lesson diagrams. It also prints the "picture" entries for
content/python-course-2/course.json so the alt text always matches the drawing.
"""
import json
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "images" / "python-course-2"
W, H = 480, 340
INK, LINE = "#1e293b", "#475569"
BLUE = ("#dbeafe", "#1d4ed8")
AMBER = ("#fef3c7", "#b45309")
GREEN = ("#dcfce7", "#15803d")
RED = ("#fee2e2", "#b91c1c")
GREY = ("#e2e8f0", "#475569")
MONO = "Consolas, 'DejaVu Sans Mono', monospace"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Pic:
    def __init__(self, title):
        self.title = title
        self.parts = []

    def rect(self, x, y, w, h, col, rx=6, sw=3):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{col[0]}" stroke="{col[1]}" stroke-width="{sw}"/>')

    def para(self, x, y, w, h, col, slant=12):
        pts = f"{x + slant},{y} {x + w},{y} {x + w - slant},{y + h} {x},{y + h}"
        self.parts.append(f'<polygon points="{pts}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>')

    def diamond(self, cx, cy, hw, hh, col):
        self.parts.append(f'<polygon points="{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}" fill="{col[0]}" stroke="{col[1]}" stroke-width="3"/>')

    def text(self, x, y, s, size=18, bold=False, mono=False, anchor="middle", fill=INK):
        fam = f' font-family="{MONO}"' if mono else ""
        wt = ' font-weight="700"' if bold else ""
        self.parts.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fam}{wt}>{esc(s)}</text>')

    def line(self, d, arrow=True, both=False):
        end = ' marker-end="url(#a)"' if arrow else ""
        if both:
            end += ' marker-start="url(#a)"'
        self.parts.append(f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"{end}/>')

    def save(self, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Arial, Helvetica, sans-serif">\n'
               f'  <title>{esc(self.title)}</title>\n'
               '  <defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
               f'<path d="M0 0L10 5L0 10z" fill="{LINE}"/></marker></defs>\n  '
               + "\n  ".join(self.parts) + "\n</svg>\n")
        (OUT / name).write_text(svg, encoding="utf-8")


pictures = []   # (section number, file name, width, height, alt text)


def done(n, name, p):
    p.save(name)
    pictures.append((n, name, W, H, p.title))


# 1 Plan Before You Code: a small flowchart
p = Pic("A small flowchart: start, input a mark, decide if the mark is 50 or more, output Pass or Retry, then stop")
p.rect(170, 4, 140, 30, GREY, 15); p.text(240, 25, "START", 18, True)
p.line("M240 35V55")
p.para(130, 57, 220, 32, BLUE); p.text(240, 79, "INPUT Mark", 19, mono=True)
p.line("M240 90V110")
p.diamond(240, 146, 100, 36, AMBER); p.text(240, 153, "Mark >= 50?", 18, mono=True)
p.line("M140 146H105V212"); p.text(128, 133, "Yes", 18, True, anchor="end")
p.line("M340 146H375V212"); p.text(352, 133, "No", 18, True, anchor="start")
p.para(15, 214, 180, 32, BLUE); p.text(105, 236, 'OUTPUT "Pass"', 16, mono=True)
p.para(285, 214, 180, 32, BLUE); p.text(375, 236, 'OUTPUT "Retry"', 16, mono=True)
p.line("M105 247V268H375V247", arrow=False)
p.line("M240 268V296")
p.rect(170, 298, 140, 30, GREY, 15); p.text(240, 319, "STOP", 18, True)
done(1, "section-1-plan.svg", p)

# 2 Working with Strings: a word in boxes with a slice
p = Pic("The word PYTHON in six boxes numbered 0 to 5, with the slice word[1:4] picking out the letters Y, T and H")
p.text(240, 34, 'word = "PYTHON"', 21, mono=True)
for i, ch in enumerate("PYTHON"):
    x = 57 + i * 62
    p.rect(x, 56, 56, 56, AMBER if 1 <= i <= 3 else BLUE)
    p.text(x + 28, 94, ch, 28, True, mono=True)
    p.text(x + 28, 140, str(i), 19, True, fill=LINE)
p.line("M122 154V166H302V154", arrow=False)
p.text(212, 196, "word[1:4]", 22, True, mono=True)
p.line("M212 206V232")
p.rect(152, 236, 120, 46, GREEN); p.text(212, 268, '"YTH"', 24, True, mono=True)
p.text(212, 316, "len(word) is 6", 19, mono=True)
done(2, "section-2-strings.svg", p)

# 3 Validation, Verification and Test Data: a check that accepts or rejects input
p = Pic("A validation check: the input is tested; valid input is accepted, invalid input is rejected and the user tries again")
p.para(10, 118, 110, 44, BLUE); p.text(65, 147, "Input", 20, True)
p.line("M122 140H183")
p.diamond(240, 140, 56, 50, AMBER); p.text(240, 147, "Valid?", 19, True)
p.line("M240 90V60H338"); p.text(252, 80, "Yes", 18, True, anchor="start")
p.line("M240 190V224H338"); p.text(252, 212, "No", 18, True, anchor="start")
p.rect(340, 38, 130, 44, GREEN); p.text(405, 68, "Accept", 21, True)
p.rect(340, 202, 130, 44, RED); p.text(405, 232, "Reject", 21, True)
p.line("M405 248V296H65V164"); p.text(235, 322, "Try again", 19, True)
done(3, "section-3-validation.svg", p)

# 4 Procedures, Functions and Menus: a function with inputs and a return value
p = Pic("A function called area takes the inputs 3 and 4, works them out inside and returns 12, which is stored in result")
p.text(240, 34, "result = area(3, 4)", 21, mono=True)
p.rect(170, 78, 150, 110, BLUE); p.text(245, 128, "area()", 26, True, mono=True); p.text(245, 160, "function", 19)
p.line("M30 108H166"); p.text(98, 98, "3", 22, True)
p.line("M30 160H166"); p.text(98, 150, "4", 22, True)
p.text(98, 214, "inputs", 19, fill=LINE)
p.line("M322 133H400V248"); p.text(362, 123, "return", 19, True, mono=True)
p.rect(330, 250, 140, 46, GREEN); p.text(400, 281, "result = 12", 19, True, mono=True)
done(4, "section-4-functions.svg", p)

# 5 1D Arrays and the Standard Methods: boxes with indexes, the largest, the total and the average
p = Pic("A list of five scores, 7, 3, 9, 4 and 6, in numbered boxes. The largest is 9, the total is 29 and the average is 5.8")
p.text(30, 40, "scores", 20, True, mono=True, anchor="start")
for i, v in enumerate([7, 3, 9, 4, 6]):
    x = 64 + i * 72
    p.rect(x, 82, 64, 58, AMBER if v == 9 else BLUE)
    p.text(x + 32, 122, str(v), 28, True, mono=True)
    p.text(x + 32, 168, str(i), 19, True, fill=LINE)
p.text(240, 56, "largest", 18, True, anchor="middle")
p.line("M240 64V80")
p.rect(64, 212, 168, 52, GREEN); p.text(148, 246, "total = 29", 22, True, mono=True)
p.rect(248, 212, 168, 52, GREEN); p.text(332, 246, "average = 5.8", 19, True, mono=True)
p.text(240, 312, "sum of the values, then divide by the count", 17, fill=LINE)
done(5, "section-5-arrays.svg", p)

# 6 Linear Search, Bubble Sort and Trace Tables: one bubble sort pass and a trace table
p = Pic("One pass of a bubble sort: the list 5, 2, 8, 1 has its first two numbers swapped and the 8 moves to the end; a trace table with columns i, a and b sits below")
p.text(240, 24, "swap", 18, True)
p.line("M118 62C118 34 170 34 170 62", both=True)
for i, v in enumerate([5, 2, 8, 1]):
    p.rect(80 + i * 82, 66, 72, 46, AMBER if i < 2 else BLUE); p.text(116 + i * 82, 99, str(v), 26, True, mono=True)
p.line("M240 120V146"); p.text(256, 140, "one pass", 18, anchor="start")
for i, v in enumerate([2, 5, 1, 8]):
    p.rect(80 + i * 82, 152, 72, 46, GREEN if v == 8 else BLUE); p.text(116 + i * 82, 185, str(v), 26, True, mono=True)
for j, (h, v) in enumerate([("i", "1"), ("a", "5"), ("b", "2")]):
    x = 120 + j * 80
    p.rect(x, 228, 80, 36, GREY, 0, 2); p.text(x + 40, 253, h, 20, True, mono=True)
    p.rect(x, 264, 80, 36, ("#ffffff", "#475569"), 0, 2); p.text(x + 40, 289, v, 20, mono=True)
p.text(240, 326, "trace table", 17, fill=LINE)
done(6, "section-6-search-sort.svg", p)

# 7 2D Arrays: a grid with row and column totals
p = Pic("A grid of numbers in three rows and three columns, numbered from 0, with a total for each row and each column. The cell in row 1, column 2 holds 6")
grid = [[2, 5, 1], [4, 3, 6], [7, 1, 2]]
for c in range(3):
    p.text(151 + c * 62, 42, str(c), 19, True, fill=LINE)
p.text(66, 42, "column", 17, anchor="start", fill=LINE)
for r in range(3):
    p.text(106, 87 + r * 50, str(r), 19, True, anchor="end", fill=LINE)
    for c in range(3):
        hot = (r, c) == (1, 2)
        p.rect(120 + c * 62, 54 + r * 50, 62, 50, AMBER if hot else BLUE, 0, 2)
        p.text(151 + c * 62, 88 + r * 50, str(grid[r][c]), 24, True, mono=True)
    p.rect(320, 54 + r * 50, 62, 50, GREEN, 0, 2); p.text(351, 88 + r * 50, str(sum(grid[r])), 24, True, mono=True)
for c in range(3):
    p.rect(120 + c * 62, 216, 62, 50, GREEN, 0, 2); p.text(151 + c * 62, 250, str(sum(g[c] for g in grid)), 24, True, mono=True)
p.text(351, 42, "row total", 17, fill=LINE)
p.text(62, 137, "row", 17, anchor="start", fill=LINE)
p.text(239, 298, "grid[1][2] = 6", 22, True, mono=True)
done(7, "section-7-grids.svg", p)

# 8 File Handling: a program writing to and reading from a file
p = Pic("A program writes data to a file called scores.txt and reads it back")
p.rect(24, 100, 140, 96, BLUE); p.text(94, 142, "Python", 23, True); p.text(94, 174, "program", 23, True)
p.line("M168 126H326"); p.text(247, 116, "write", 21, True)
p.line("M326 172H168"); p.text(247, 202, "read", 21, True)
p.parts.append(f'<path d="M340 56H416L452 92V232H340Z" fill="#ffffff" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>')
p.parts.append(f'<path d="M416 56V92H452" fill="{GREY[0]}" stroke="{LINE}" stroke-width="3" stroke-linejoin="round"/>')
for k in range(4):
    p.parts.append(f'<rect x="356" y="{112 + k * 28}" width="{80 if k % 2 == 0 else 60}" height="10" rx="3" fill="{BLUE[1]}" opacity="0.35"/>')
p.text(396, 262, "scores.txt", 19, True, mono=True)
p.rect(70, 290, 340, 36, GREY, 6, 2); p.text(240, 315, 'f = open("scores.txt")', 18, mono=True)
done(8, "section-8-files.svg", p)

# 9 Data Analysis: the pipeline and a text bar chart
p = Pic("The data analysis pipeline: read, clean, analyse and report, with a text bar chart of three days as the report")
for i, (name, col) in enumerate([("Read", BLUE), ("Clean", AMBER), ("Analyse", BLUE), ("Report", GREEN)]):
    x = 6 + i * 124
    p.rect(x, 22, 96, 46, col); p.text(x + 48, 52, name, 20, True)
    if i < 3:
        p.line(f"M{x + 98} 45H{x + 122}")
p.rect(60, 104, 360, 200, ("#ffffff", "#94a3b8"), 8, 2)
for k, (day, v) in enumerate([("Mon", 4), ("Tue", 7), ("Wed", 5)]):
    y = 128 + k * 56
    p.text(100, y + 28, day, 22, True, mono=True, anchor="middle")
    p.rect(138, y, v * 34, 40, GREEN if v == 7 else BLUE, 4, 2)
    p.text(138 + v * 34 + 12, y + 28, str(v), 22, True, mono=True, anchor="start")
done(9, "section-9-data.svg", p)

# 10 Testing, Debugging and Exam-style Problems: a test table with one failing test
p = Pic("A test table with the columns Input, Expected, Actual and Result. Three tests pass and the last one fails, so there is a bug to find and fix")
cols = [("Input", 40, 100), ("Expected", 140, 130), ("Actual", 270, 110), ("Result", 380, 70)]
for name, x, w in cols:
    p.rect(x, 30, w, 40, GREY, 0, 2); p.text(x + w / 2, 57, name, 18, True)
rows = [("5", "10", "10", "OK"), ("0", "0", "0", "OK"), ("100", "200", "200", "OK"), ("-3", "-6", "6", "Bug")]
for r, row in enumerate(rows):
    bad = row[3] == "Bug"
    for (name, x, w), val in zip(cols, row):
        p.rect(x, 70 + r * 46, w, 46, RED if bad else ("#ffffff", "#94a3b8"), 0, 2)
        p.text(x + w / 2, 100 + r * 46, val, 20, True if (bad or name == "Result") else False, mono=True)
p.text(240, 312, "Find it. Fix it. Test again.", 22, True)
done(10, "section-10-testing.svg", p)

# 11 Final Project: tiles that join into one working program
p = Pic("Six building blocks, Menu, Validate, Arrays, Sort, Files and Report, join together to make one working program")
p.text(240, 34, "Final project", 22, True)
tiles = [("Menu", BLUE), ("Validate", AMBER), ("Arrays", BLUE), ("Sort", AMBER), ("Files", BLUE), ("Report", AMBER)]
for k, (name, col) in enumerate(tiles):
    x, y = 24 + (k % 3) * 148, 58 + (k // 3) * 80
    p.rect(x, y, 136, 64, col, 10); p.text(x + 68, y + 40, name, 21, True)
p.line("M240 222V250")
p.rect(130, 252, 220, 56, GREEN, 12); p.text(240, 288, "Working program", 21, True)
done(11, "section-11-final-project.svg", p)

print(json.dumps([{"section": n, "picture": {"src": f"python-course-2/{name}", "width": w, "height": h, "alt": alt}} for n, name, w, h, alt in pictures], indent=1))
