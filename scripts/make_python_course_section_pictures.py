#!/usr/bin/env python3
"""Section pictures for Python Basic (images/python-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
import math
import section_pics_lib as L
from section_pics_lib import *

c = Course("python-course")

# 1 Meet Python and the Turtle
p = Pic("Four lines of Python: print Hi, then forward 100, left 90 and forward 100, which makes the turtle draw a line and a corner")
h = p.code(14, 40, 200, ['print("Hi!")', "forward(100)", "left(90)", "forward(100)"])
p.rect(14, 40 + h + 24, 200, 44, GREEN); p.text(114, 40 + h + 54, "Hi!", 22, True, mono=True)
p.text(114, 40 + h + 94, "output", 17, fill=LINE)
p.path("M410 270V160H300", BLUE[1], sw=5)
p.circle(410, 270, 5, GREY, 2)
p.turtle(298, 160, 270, 17)
p.text(430, 222, "100", 18, True, anchor="start", fill=LINE)
p.text(350, 146, "100", 18, True, fill=LINE)
c.add(1, "section-1-turtle.svg", p)

# 2 Variables and Data Types
p = Pic("Three labelled boxes: age holds the integer 12, name holds the string Sam, and PI holds the real number 3.14 as a constant")
for k, (name, val, typ, col) in enumerate([("age", "12", "integer", BLUE), ("name", '"Sam"', "string", GREEN), ("PI", "3.14", "real", AMBER)]):
    x = 28 + k * 146
    p.text(x + 55, 92, name, 22, True, mono=True)
    p.rect(x, 104, 110, 70, col); p.text(x + 55, 148, val, 27, True, mono=True)
    p.text(x + 55, 204, typ, 19)
p.rect(320, 222, 110, 34, GREY, 17, 2); p.text(375, 246, "constant", 18, True)
p.text(240, 306, "age = age + 1", 21, mono=True)
c.add(2, "section-2-variables.svg", p)

# 3 Input and Maths
p = Pic("The program asks What is your age, the user types 12, and the program works out age plus 1 to give 13; the maths symbols plus, minus, times, divide, DIV and MOD are shown")
p.rect(14, 36, 250, 46, BLUE); p.text(139, 66, "What is your age?", 20, True)
p.line("M139 84V108")
p.rect(14, 110, 250, 46, AMBER); p.text(139, 140, "user types 12", 21, True, mono=True)
p.line("M139 158V182")
p.rect(14, 184, 250, 46, GREEN); p.text(139, 214, "age + 1 = 13", 21, True, mono=True)
p.text(380, 54, "maths", 19, True)
for k, sym in enumerate(["+", "-", "*", "/", "//", "%"]):
    x, y = 316 + (k % 2) * 80, 70 + (k // 2) * 56
    p.rect(x, y, 70, 44, GREY, 8, 2); p.text(x + 35, y + 31, sym, 25, True, mono=True)
p.text(380, 262, "DIV is //", 18); p.text(380, 288, "MOD is %", 18)
c.add(3, "section-3-input-maths.svg", p)

# 4 Making Decisions
p = Pic("An if, elif, else ladder: if age is less than 13 the answer is child, elif age is less than 20 the answer is teen, else the answer is adult")
for k, (cond, res, col) in enumerate([("if age < 13:", '"child"', AMBER), ("elif age < 20:", '"teen"', AMBER), ("else:", '"adult"', GREY)]):
    y = 36 + k * 96
    p.rect(20, y, 236, 56, col); p.text(36, y + 36, cond, 21, True, mono=True, anchor="start")
    p.line(f"M258 {y + 28}H316"); p.rect(318, y, 144, 56, GREEN); p.text(390, y + 36, res, 22, True, mono=True)
    if k < 2:
        p.line(f"M138 {y + 58}V{y + 94}"); p.text(152, y + 82, "no", 18, True, anchor="start")
c.add(4, "section-4-decisions.svg", p)

# 5 Repeating with for loops
p = Pic("A for loop that repeats four times, forward 80 then left 90, draws a square whose four sides are numbered 1 to 4")
p.code(14, 40, 236, ["for i in range(4):", "    forward(80)", "    left(90)"])
p.text(30, 246, "i", 22, True, mono=True, anchor="start")
for k in range(4):
    p.rect(58 + k * 52, 218, 44, 44, AMBER, 6, 2); p.text(80 + k * 52, 248, str(k), 22, True, mono=True)
p.text(132, 296, "i counts 0 to 3", 17, fill=LINE)
p.path("M330 200H430V100H330V200", BLUE[1], sw=5)
for (x, y, n) in [(380, 224, 1), (456, 150, 2), (380, 76, 3), (304, 150, 4)]:
    p.circle(x, y, 14, AMBER, 2); p.text(x, y + 6, str(n), 18, True)
p.turtle(330, 200, 90, 14)
c.add(5, "section-5-for-loops.svg", p)

# 6 Repeating with while loops
p = Pic("A while loop as a flowchart: while x is less than 5 the program does x equals x plus 1 and goes back to the test; when the test is no, it stops")
p.diamond(190, 92, 100, 44, AMBER); p.text(190, 100, "x < 5 ?", 21, True, mono=True)
p.line("M190 137V196"); p.text(204, 172, "Yes", 18, True, anchor="start")
p.rect(90, 198, 200, 48, BLUE); p.text(190, 229, "x = x + 1", 21, True, mono=True)
p.line("M90 222H44V92H88")
p.line("M291 92H370"); p.text(330, 80, "No", 18, True)
p.rect(372, 66, 96, 52, GREY, 26); p.text(420, 98, "stop", 21, True)
p.text(240, 300, "while x < 5:", 22, True, mono=True)
c.add(6, "section-6-while-loops.svg", p)

# 7 Nested loops and patterns
p = Pic("A grid of dots in four rows of five. The outer loop goes down the rows and the inner loop goes along one row")
for r in range(4):
    for k in range(5):
        p.circle(160 + k * 50, 66 + r * 48, 12, AMBER if r == 0 else BLUE, 2.5)
p.path("M126 48H116V216H126", LINE); p.text(62, 128, "outer", 19, True); p.text(62, 152, "loop", 19, True)
p.path("M394 48H404V84H394", LINE); p.text(440, 64, "inner", 19, True); p.text(440, 88, "loop", 19, True)
p.code(100, 250, 280, ["for row in range(4):", "    for col in range(5):"])
c.add(7, "section-7-nested-loops.svg", p)

# 8 Procedures and Functions
p = Pic("A procedure called square draws a square of any size: calling square 60, square 120 and square 180 draws three squares from the same corner")
for s, col in [(180, GREEN), (120, AMBER), (60, BLUE)]:
    p.path(f"M44 292V{292 - s}H{44 + s}V292H44", col[1], sw=5)
p.turtle(44, 292, 0, 14)
p.code(290, 34, 180, ["def square(n):", "    # draw a", "    # square"], 17)
for k, (txt, col) in enumerate([("square(60)", BLUE), ("square(120)", AMBER), ("square(180)", GREEN)]):
    p.rect(290, 158 + k * 54, 180, 42, col); p.text(380, 186 + k * 54, txt, 20, True, mono=True)
c.add(8, "section-8-procedures.svg", p)

# 9 Library Routines and Randomness
p = Pic("A die showing four, next to coloured dots scattered at random, with the code import random and random.randint(1, 6)")
p.rect(40, 50, 120, 120, WHITE, 18, 4)
for (x, y) in [(72, 82), (128, 82), (72, 138), (128, 138)]:
    p.circle(x, y, 10, ("#1e293b", "#1e293b"), 1)
p.rect(220, 40, 244, 150, WHITE, 8, 2)
cols = ["#ef4444", "#3b82f6", "#22c55e", "#f59e0b", "#8b5cf6", "#ec4899"]
pts = [(244, 70), (300, 120), (268, 160), (340, 64), (372, 150), (420, 90), (330, 112), (440, 168), (392, 62), (252, 112), (300, 172), (410, 130)]
for k, (x, y) in enumerate(pts):
    p.circle(x, y, 9 + (k % 3) * 3, (cols[k % 6], cols[k % 6]), 1)
p.text(100, 206, "random", 19, True, fill=LINE); p.text(342, 214, "random places and colours", 17, fill=LINE)
p.code(60, 250, 360, ["import random", "n = random.randint(1, 6)"], 19)
c.add(9, "section-9-random.svg", p)

# 10 Lists and the Turtle
p = Pic("The list scores equals 5, 8, 3, 6 drawn as four coloured bars of matching heights, like a turtle bar chart")
p.text(240, 30, "scores = [5, 8, 3, 6]", 21, True, mono=True)
cols = [BLUE, GREEN, AMBER, RED]
for k, v in enumerate([5, 8, 3, 6]):
    cx = 132 + k * 76
    p.rect(cx - 32, 46, 64, 42, cols[k], 6, 2); p.text(cx, 76, str(v), 25, True, mono=True)
    p.rect(cx - 28, 300 - v * 24, 56, v * 24, cols[k], 3, 3)
    p.text(cx, 322, str(k), 18, True, fill=LINE)
p.path("M90 300H400", LINE, sw=3)
c.add(10, "section-10-lists.svg", p)

# 11 Final Project
p = Pic("The four stages of the final project, plan, write, test and improve, with an arrow looping back, leading to your own turtle program")
for k, name in enumerate(["Plan", "Write", "Test", "Improve"]):
    x = 12 + k * 120
    p.rect(x, 40, 96, 52, [BLUE, BLUE, AMBER, GREEN][k]); p.text(x + 48, 74, name, 20, True)
    if k < 3:
        p.line(f"M{x + 98} 66H{x + 118}")
p.line("M420 94V142H60V96"); p.text(190, 172, "keep improving", 19, True)
p.line("M330 144V204")
p.rect(96, 206, 288, 62, GREEN, 10); p.text(240, 244, "Your own turtle program", 22, True)
p.turtle(54, 238, 0, 15)
c.add(11, "section-11-final-project.svg", p)

c.patch()
