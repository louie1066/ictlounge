#!/usr/bin/env python3
"""Section pictures for JavaScript Basic (images/js-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs."""
from section_pics_lib import *

c = Course("js-course")

# 1 Meet JavaScript
p = Pic("A console where the line console.log(Hello) prints Hello, and 2 + 3 gives 5, with chips for text, a number and a comment")
p.console(24, 28, 432, [('> console.log("Hello")', "in"), ("Hello", "out"), ("> 2 + 3", "in"), ("5", "out")], 21)
for k, (name, ex, col) in enumerate([("text", '"Hello"', BLUE), ("number", "42", GREEN), ("comment", "// note", AMBER)]):
    x = 24 + k * 148
    p.rect(x, 210, 136, 80, col); p.text(x + 68, 240, name, 18, True); p.text(x + 68, 272, ex, 20, True, mono=True)
c.add(1, "section-1-meet-js.svg", p)

# 2 Variables
p = Pic("A variable called score holds 10; after score equals score plus 1 it holds 11. Below, const PI equals 3.14 never changes")
p.text(80, 56, "score", 22, True, mono=True); p.rect(30, 68, 100, 74, BLUE); p.text(80, 116, "10", 32, True, mono=True)
p.line("M138 105H342"); p.text(240, 92, "score = score + 1", 16, True, mono=True)
p.text(400, 56, "score", 22, True, mono=True); p.rect(350, 68, 100, 74, GREEN); p.text(400, 116, "11", 32, True, mono=True)
p.rect(70, 206, 340, 64, AMBER); p.text(240, 247, "const PI = 3.14", 26, True, mono=True)
p.text(240, 306, "const never changes", 19, fill=LINE)
c.add(2, "section-2-variables.svg", p)

# 3 Making Decisions
p = Pic("A decision: if age is 18 or more, the program says Welcome; otherwise it says Sorry")
p.diamond(240, 90, 110, 52, AMBER); p.text(240, 98, "age >= 18 ?", 21, True, mono=True)
p.line("M130 90H90V180"); p.text(112, 78, "true", 18, True, anchor="end")
p.line("M350 90H390V180"); p.text(368, 78, "false", 18, True, anchor="start")
p.rect(20, 182, 140, 50, GREEN); p.text(90, 215, "Welcome", 21, True)
p.rect(320, 182, 140, 50, RED); p.text(390, 215, "Sorry", 21, True)
p.code(90, 264, 300, ["if (age >= 18) { ... }"], 18)
c.add(3, "section-3-decisions.svg", p)

# 4 Loops
p = Pic("A loop that repeats three times with i counting 0, 1, 2, and the console output Hello 0, Hello 1, Hello 2")
p.arc_arrow(130, 150, 80, 30, 335); p.text(130, 144, "repeat", 21, True); p.text(130, 172, "3 times", 21, True)
p.line("M222 150H280")
p.console(284, 80, 184, [("Hello 0", "out"), ("Hello 1", "out"), ("Hello 2", "out")], 20)
p.code(20, 268, 330, ["for (let i = 0; i < 3; i++)"], 17)
c.add(4, "section-4-loops.svg", p)

# 5 Functions
p = Pic("A function called greet takes the input Ada and gives back Hello, Ada!")
p.text(240, 44, "function greet(name)", 21, True, mono=True)
p.rect(14, 134, 88, 50, AMBER); p.text(58, 168, '"Ada"', 20, True, mono=True); p.text(58, 214, "input", 18, fill=LINE)
p.line("M104 159H158")
p.rect(160, 100, 130, 118, BLUE); p.text(225, 154, "greet()", 22, True, mono=True); p.text(225, 184, "function", 18)
p.line("M292 159H340")
p.rect(342, 134, 128, 50, GREEN); p.text(406, 166, "Hello, Ada!", 17, True, mono=True); p.text(406, 214, "output", 18, fill=LINE)
p.code(110, 262, 260, ['greet("Ada")'], 20)
c.add(5, "section-5-functions.svg", p)

# 6 Arrays
p = Pic("An array called fruits holding apple, pear and plum in boxes numbered 0, 1 and 2, with fruits[1] pointing at pear")
for k, w in enumerate(['"apple"', '"pear"', '"plum"']):
    x = 50 + k * 140
    p.rect(x, 130, 120, 62, AMBER if k == 1 else BLUE); p.text(x + 60, 170, w, 22, True, mono=True); p.text(x + 60, 222, str(k), 21, True, fill=LINE)
p.text(240, 56, "fruits[1]", 24, True, mono=True); p.line("M240 66V126")
p.text(240, 292, "fruits.length is 3", 21, True, mono=True)
c.add(6, "section-6-arrays.svg", p)

# 7 Talking to the Page
p = Pic("The page seen as a tree: html at the top, body below it, and h1, p and button inside the body; querySelector picks the p element")
p.rect(190, 20, 100, 40, GREY); p.text(240, 47, "html", 19, True, mono=True)
p.path("M240 62V82", LINE, sw=3); p.rect(190, 84, 100, 40, GREY); p.text(240, 111, "body", 19, True, mono=True)
p.path("M240 126V146M110 146H370M110 146V170M240 146V170M370 146V170", LINE, sw=3)
for x, name, col in [(60, "h1", BLUE), (190, "p", AMBER), (320, "button", GREEN)]:
    p.rect(x, 172, 100, 44, col); p.text(x + 50, 201, name, 19, True, mono=True)
p.code(60, 262, 360, ['document.querySelector("p")'], 18)
p.line("M240 258V220")
c.add(7, "section-7-page-tree.svg", p)

# 8 Events and Input
p = Pic("A button that adds one to a counter each time it is clicked, and a text box whose typed value is read by the program")
p.rect(14, 44, 120, 56, ("#1d4ed8", "#1e3a8a")); p.text(74, 80, "Click me", 20, True, fill="#ffffff")
p.line("M136 72H176"); p.text(156, 58, "click", 17, True)
p.rect(178, 44, 124, 56, AMBER); p.text(240, 80, "count++", 20, True, mono=True)
p.line("M304 72H340")
p.rect(342, 34, 124, 76, WHITE, 8, 3); p.text(404, 62, "Clicks:", 19, True); p.text(404, 98, "3", 30, True, mono=True)
p.rect(14, 190, 180, 46, ("#f8fafc", "#64748b"), 5, 3); p.text(26, 221, "Ada", 21, mono=True, anchor="start"); p.rect(80, 200, 2, 26, ("#1e293b", "#1e293b"), 0, 0)
p.text(104, 266, "text box", 18, fill=LINE)
p.line("M196 213H246"); p.text(222, 200, "type", 17, True)
p.rect(248, 188, 220, 50, GREEN); p.text(358, 221, 'value = "Ada"', 20, True, mono=True)
c.add(8, "section-8-events.svg", p)

# 9 Final Project: Quiz Game
p = Pic("A quiz game screen: the question 2 + 3, three answer buttons with 5 marked correct in green, and a score of 1")
p.rect(40, 16, 400, 308, WHITE, 12, 3)
p.text(240, 68, "2 + 3 = ?", 30, True, mono=True)
for k, (t, col) in enumerate([("4", GREY), ("5", GREEN), ("6", GREY)]):
    y = 96 + k * 54
    p.rect(80, y, 320, 42, col); p.text(112, y + 29, t, 22, True, mono=True)
p.tick(366, 96 + 54 + 21, 13)
p.rect(80, 266, 150, 40, AMBER, 20); p.text(155, 293, "Score: 1", 20, True)
p.text(400, 293, "Question 1 of 5", 17, anchor="end", fill=LINE)
c.add(9, "section-9-quiz-game.svg", p)

c.patch()
