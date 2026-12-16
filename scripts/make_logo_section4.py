# Source of content/logo-course/section-4.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/section-4.json (Logo Course, Section 4: REPEAT). Also sets "file" on section 4 in course.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course"


def img(name, alt):
    return {"src": f"logo-course/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the same lines as the dotted outline", fail="Your drawing does not match the dotted outline yet. Check your numbers and turns."):
    return {"type": "shape", "label": label, "fail": fail}


def has(pattern, label, fail, n=None):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n:
        c["min"] = n
    return c


def uses_repeat(n=None, label="Uses REPEAT", fail="Use REPEAT, so you do not have to type the same commands again and again."):
    return has(r"\bREPEAT\b", label, fail, n)


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


SQUARE_LONG = ["FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90", "FD 100", "RT 90"]
SQUARE = ["REPEAT 4 [FD 100 RT 90]"]
TRIANGLE = ["REPEAT 3 [FD 100 RT 120]"]
RING = ["REPEAT 8 [", "  REPEAT 4 [FD 50 RT 90]", "  RT 45", "]"]

L1 = {
    "id": "why-repeat",
    "title": "Why Repeat?",
    "summary": "Use REPEAT to do the same commands again and again, so a square takes one line instead of eight.",
    "steps": [
        {"type": "learn", "title": "The long way",
         "html": "<p>To draw a square, the turtle walks and turns, four times.</p>"
                 "<p>That is <strong>8 lines</strong> of code, and the same two lines again and again.</p>"
                 "<p>Typing the same thing many times is slow, and it is easy to make a mistake.</p>",
         "image": img("logo-repeat-long-short.svg", "On the left, 8 lines of code: FD 100 and RT 90, four times. On the right, one line: REPEAT 4 [FD 100 RT 90]. Both draw the same blue square."),
         "code": SQUARE_LONG,
         "after": "<ul><li>Try it. The turtle draws a square.</li><li>Count the lines of code. There are 8.</li></ul>"},
        {"type": "learn", "title": "REPEAT does it for you",
         "html": "<p><code>REPEAT</code> tells the turtle to do some commands again and again.</p><!--term-->"
                 "<p>After <code>REPEAT</code>, type how many times. Then put the commands to repeat in square brackets <code>[ ]</code>.</p>"
                 "<p>Code that runs again and again is called a <strong>loop</strong>.</p><!--term-->",
         "image": img("logo-repeat-parts.svg", "REPEAT 4 [FD 100 RT 90] in three parts. REPEAT means do again. 4 is how many times. FD 100 RT 90 in square brackets is the part to do again. "
                      "Four small pictures show one more side of the square drawn each time round."),
         "code": SQUARE,
         "after": "<ul><li>Try it. One line draws the whole square.</li><li>Each time round, the turtle does <code>FD 100</code>, then <code>RT 90</code>.</li></ul>",
         "terms": [{"word": "REPEAT", "say": "Does the commands in [ ] again, as many times as the number says.", "eg": "REPEAT 4 [FD 100 RT 90]", "mark": "REPEAT 4"},
                   {"word": "Loop", "say": "Code that runs again and again.", "eg": "REPEAT 3 [FD 50 RT 120]", "mark": "[FD 50 RT 120]"}],
         "cheat": [{"code": "REPEAT 4 [FD 100 RT 90]", "say": "Does the commands in [ ] 4 times. This draws a square."}]},
        {"type": "learn", "title": "Change the number",
         "html": "<p>The number after <code>REPEAT</code> is how many times the turtle does the commands.</p>"
                 "<p><code>REPEAT 2</code> draws only half a square: two sides.</p>"
                 "<p>With turns of 120, <code>REPEAT 3</code> draws a triangle.</p>",
         "code": ["REPEAT 2 [FD 100 RT 90]"],
         "after": "<ul><li>Try it. The turtle draws two sides.</li><li>Now change the code to <code>REPEAT 3 [FD 100 RT 120]</code> and run it again.</li></ul>",
         "remember": ["<strong>REPEAT</strong> does the commands in <code>[ ]</code> again and again.", "The number after REPEAT says <strong>how many times</strong>.",
                      "<code>REPEAT 4 [FD 100 RT 90]</code> draws a square in one line."]},
        {"type": "quiz", "ask": "What does REPEAT do?", "options": ["Does some commands again and again", "Makes the turtle go faster", "Clears the screen", "Turns the turtle round"], "answer": 0,
         "explain": "REPEAT does the commands in the square brackets as many times as the number says."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["REPEAT 3 [FD 100 RT 120]"],
         "options": ["A triangle", "A square", "One straight line", "Half a square"], "answer": 0,
         "explain": "Three sides of 100, with a turn of 120 after each one, make a triangle."},
        {"type": "quiz", "ask": "REPEAT 4 [FD 100 RT 90] draws a different picture from the 8-line square.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Both draw the same square. REPEAT just saves typing."},
        {"type": "fill", "ask": "Draw a square with sides of 80.", "code": ["REPEAT [[4]] [FD 80 RT [[90]]]"], "extra": ["3", "45"],
         "explain": "A square has 4 sides, and the turtle turns 90 at each corner."},
        {"type": "code", "title": "Spot the bug: a side is missing",
         "html": "<p>This code should draw a square, but one side is missing. Press ▶ Run, then fix the code.</p>",
         "starter": ["REPEAT 3 [FD 100 RT 90]"], "trace": SQUARE,
         "hint": "A square has 4 sides. How many times should the turtle repeat?",
         "checks": [VALID, uses_repeat(), shape("Draws a whole square", "Your drawing is not a whole square yet. A square has 4 sides.")],
         "solution": SQUARE},
        {"type": "code", "title": "Your turn: a triangle with REPEAT",
         "html": "<p>Use <code>REPEAT</code> to draw a triangle. Each side is <strong>100</strong> steps, and each turn is <strong>RT 120</strong>. Draw over the dotted lines.</p>",
         "starter": [""], "trace": TRIANGLE,
         "hint": "REPEAT 3, then put FD 100 RT 120 inside the square brackets.",
         "checks": [VALID, uses_repeat(), shape("Draws a triangle", "Your drawing is not the same as the dotted triangle. Sides are 100, and each turn is RT 120.")],
         "solution": TRIANGLE},
    ],
}

L2 = {
    "id": "square-brackets",
    "title": "Square Brackets",
    "summary": "Learn what goes inside the square brackets of a REPEAT, and what happens when a command is outside them.",
    "steps": [
        {"type": "learn", "title": "Everything inside the [ ] repeats",
         "html": "<p>The square brackets <code>[ ]</code> hold the commands that <code>REPEAT</code> does again.</p><!--term-->"
                 "<p>The number before the brackets is the <strong>repeat count</strong>. It says how many times.</p><!--term-->"
                 "<p>You can put as many commands as you like inside the brackets.</p>",
         "code": ["REPEAT 2 [FD 120 RT 90 FD 60 RT 90]"],
         "after": "<ul><li>Try it. There are four commands inside the brackets.</li><li>Each time round, the turtle draws a long side and a short side. Twice round makes a rectangle.</li></ul>",
         "terms": [{"word": "Square brackets [ ]", "say": "Hold the commands that REPEAT does again.", "eg": "REPEAT 4 [FD 50 RT 90]", "mark": "[FD 50 RT 90]"},
                   {"word": "Repeat count", "say": "The number after REPEAT. It says how many times.", "eg": "REPEAT 6 [FD 50 RT 60]", "mark": "6"}],
         "cheat": [{"code": "REPEAT 2 [FD 120 RT 90 FD 60 RT 90]", "say": "Many commands can go inside the [ ]. This draws a rectangle."}]},
        {"type": "learn", "title": "Inside or outside?",
         "html": "<p>Only the commands <strong>inside</strong> the brackets are repeated.</p>"
                 "<p>Look at this code. <code>RT 90</code> is outside the brackets, so the turtle walks 4 times without turning. It turns only once, at the very end.</p>",
         "image": img("logo-repeat-inside-outside.svg", "On the left, REPEAT 4 [FD 50 RT 90] has the turn inside the brackets and draws a green square. "
                      "On the right, REPEAT 4 [FD 50] RT 90 has the turn outside, so the turtle draws one long red line and turns only at the end."),
         "code": ["REPEAT 4 [FD 50] RT 90"],
         "after": "<ul><li>Try it. The turtle draws one long line, then turns.</li><li>Move <code>RT 90</code> inside the brackets and run it again.</li></ul>"},
        {"type": "learn", "title": "Close every bracket",
         "html": "<p>Every <code>[</code> needs a <code>]</code> to close it.</p>"
                 "<p>A long REPEAT can go over several lines. Logo reads on until it finds the <code>]</code>.</p>"
                 "<p>The spaces at the start of the lines are only to make the code easy to read.</p>",
         "code": ["REPEAT 4 [", "  FD 80", "  RT 90", "]"],
         "after": "<ul><li>Try it. This is the same square, written over four lines.</li><li>Take away the <code>]</code> and run it. Read what the yellow box says.</li></ul>",
         "remember": ["Only the commands <strong>inside</strong> the <code>[ ]</code> are repeated.", "The <strong>repeat count</strong> is the number after REPEAT.",
                      "Every <code>[</code> needs a <code>]</code> to close it."]},
        {"type": "quiz", "ask": "In REPEAT 6 [FD 50 RT 60], which part is the repeat count?", "options": ["6", "50", "60", "FD 50"], "answer": 0,
         "explain": "The repeat count is the number straight after REPEAT. Here it is 6."},
        {"type": "quiz", "ask": "What is missing from REPEAT 4 [FD 100 RT 90 ?", "options": ["A ] to close the bracket", "A number after REPEAT", "An FD command", "A second REPEAT"], "answer": 0,
         "explain": "Every [ needs a ] to close it."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["REPEAT 3 [FD 50] RT 90"],
         "options": ["One straight line, 150 steps long", "A triangle", "A square", "Three short lines in a zigzag"], "answer": 0,
         "explain": "Only FD 50 is inside the brackets, so the turtle walks 50 three times in a straight line. It turns once at the end."},
        {"type": "quiz", "ask": "A command after the ] is repeated too.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Only the commands inside the square brackets are repeated."},
        {"type": "fill", "ask": "Draw a rectangle, 100 by 50.", "code": ["REPEAT [[2]] [FD 100 RT 90 FD 50 RT [[90]]]"], "extra": ["1", "45"],
         "explain": "Each time round draws a long side and a short side. Twice round makes the rectangle."},
        {"type": "code", "title": "Spot the bug: the turn is outside",
         "html": "<p>This code should draw a square with sides of 50, but it draws a long line. Press ▶ Run, then fix the code.</p>",
         "starter": ["REPEAT 4 [FD 50] RT 90"], "trace": ["REPEAT 4 [FD 50 RT 90]"],
         "hint": "The turn must happen at every corner. Move RT 90 inside the square brackets.",
         "checks": [VALID, uses_repeat(), shape("Draws a square", "Your drawing is not a square yet. Is RT 90 inside the brackets?")],
         "solution": ["REPEAT 4 [FD 50 RT 90]"]},
        {"type": "code", "title": "Your turn: a rectangle",
         "html": "<p>Use <code>REPEAT</code> to draw a rectangle. It is <strong>120</strong> steps tall and <strong>60</strong> steps wide. Turn right at each corner. Draw over the dotted lines.</p>",
         "starter": [""], "trace": ["REPEAT 2 [FD 120 RT 90 FD 60 RT 90]"],
         "hint": "REPEAT 2. Inside the brackets: FD 120, RT 90, FD 60, RT 90.",
         "checks": [VALID, uses_repeat(), shape("Draws a rectangle", "Your drawing is not the same as the dotted rectangle. Go up 120, then across 60.")],
         "solution": ["REPEAT 2 [FD 120 RT 90 FD 60 RT 90]"]},
    ],
}

PENTAGON = ["REPEAT 5 [FD 80 RT 72]"]
HEXAGON = ["REPEAT 6 [FD 60 RT 60]"]
OCTAGON = ["REPEAT 8 [FD 50 RT 45]"]

L3 = {
    "id": "any-polygon",
    "title": "Any Polygon",
    "summary": "Draw any shape with equal sides, like a pentagon, hexagon or octagon, with one simple turn rule.",
    "steps": [
        {"type": "learn", "title": "One trip round is one full turn",
         "html": "<p>A flat shape with straight sides is called a <strong>polygon</strong>.</p><!--term-->"
                 "<p>When the turtle walks all the way round a shape, it turns round one whole time. That is 360.</p>"
                 "<p>So to find the turn for a shape with equal sides, share 360 between the corners: <strong>turn = 360 ÷ sides</strong>.</p><!--term-->"
                 + grownup("<p>The turtle turns through the outside angle at each corner. The outside angles of any shape add up to 360, so each one is 360 ÷ n. "
                           "The inside angle is 180 minus that: 120 for a hexagon.</p>"),
         "image": img("logo-turn-rule.svg", "A hexagon with a red turn arrow at each of its 6 corners. Each turn is 60, and 6 times 60 is 360, one full turn. The rule: turn equals 360 divided by the number of sides."),
         "code": HEXAGON,
         "after": "<ul><li>Try it. 6 sides, and 360 ÷ 6 = 60. So the turn is <code>RT 60</code>.</li></ul>",
         "terms": [{"word": "Polygon", "say": "A flat shape with straight sides.", "eg": "REPEAT 5 [FD 80 RT 72]", "mark": "5"},
                   {"word": "Turn rule", "say": "For a shape with equal sides, turn 360 ÷ the number of sides.", "eg": "REPEAT 6 [FD 60 RT 60]", "mark": "RT 60"}],
         "cheat": [{"code": "REPEAT 6 [FD 60 RT 60]", "say": "A hexagon. Turn = 360 ÷ number of sides."}]},
        {"type": "learn", "title": "Pentagon, hexagon, octagon",
         "html": "<p>Use the rule for each shape. The repeat count is the number of sides.</p>"
                 "<ul><li>A <strong>pentagon</strong> has 5 sides: 360 ÷ 5 = 72.</li><li>A <strong>hexagon</strong> has 6 sides: 360 ÷ 6 = 60.</li><li>An <strong>octagon</strong> has 8 sides: 360 ÷ 8 = 45.</li></ul>"
                 "<p>Shapes with more sides need shorter sides to fit on the screen.</p>",
         "image": img("logo-polygon-table.svg", "A table of shapes with equal sides. Triangle: 3 sides, RT 120. Square: 4 sides, RT 90. Pentagon: 5 sides, RT 72. Hexagon: 6 sides, RT 60. Octagon: 8 sides, RT 45."),
         "code": PENTAGON,
         "after": "<ul><li>Try it. The turtle draws a pentagon.</li><li>Change it to an octagon: <code>REPEAT 8 [FD 50 RT 45]</code>.</li></ul>",
         "cheat": [{"code": "REPEAT 5 [FD 80 RT 72]", "say": "A pentagon: 5 sides, RT 72."}, {"code": "REPEAT 8 [FD 50 RT 45]", "say": "An octagon: 8 sides, RT 45."}]},
        {"type": "learn", "title": "Let Logo do the sum",
         "html": "<p>Some sums are hard. 360 ÷ 7 is not a whole number.</p>"
                 "<p>You can type the sum in the code, and Logo works it out. In Logo, <code>/</code> means divide.</p>",
         "code": ["REPEAT 7 [FD 60 RT 360 / 7]"],
         "after": "<ul><li>Try it. The turtle draws a shape with 7 sides.</li><li>Change both 7s to 9 and run it again.</li></ul>",
         "cheat": [{"code": "RT 360 / 7", "say": "Logo can do the sum for you. / means divide."}],
         "remember": ["A <strong>polygon</strong> is a flat shape with straight sides.", "For equal sides: <strong>turn = 360 ÷ sides</strong>.",
                      "The repeat count is the number of sides. <code>RT 360 / 7</code> lets Logo do the sum."]},
        {"type": "quiz", "ask": "What is the turn for a hexagon, with 6 sides?", "options": ["RT 60", "RT 6", "RT 120", "RT 90"], "answer": 0,
         "explain": "360 ÷ 6 = 60."},
        {"type": "quiz", "ask": "Which code draws an octagon, with 8 sides?", "options": ["REPEAT 8 [FD 50 RT 45]", "REPEAT 8 [FD 50 RT 90]", "REPEAT 45 [FD 50 RT 8]", "REPEAT 4 [FD 50 RT 45]"], "answer": 0,
         "explain": "8 sides, and 360 ÷ 8 = 45."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["REPEAT 5 [FD 80 RT 72]"],
         "options": ["A pentagon, with 5 sides", "A square", "A star", "A circle"], "answer": 0,
         "explain": "5 sides, and 360 ÷ 5 = 72, so this is a pentagon."},
        {"type": "quiz", "ask": "All the turns round a shape add up to 180.", "options": ["True", "False"], "answer": 1,
         "explain": "False. One trip round a shape is one full turn, so the turns add up to 360."},
        {"type": "fill", "ask": "Draw a hexagon with sides of 60.", "code": ["REPEAT [[6]] [FD 60 RT [[60]]]"], "extra": ["5", "90"],
         "explain": "A hexagon has 6 sides, and 360 ÷ 6 = 60."},
        {"type": "code", "title": "Spot the bug: the wrong turn",
         "html": "<p>This code should draw a hexagon, but it draws a triangle. Press ▶ Run, then fix the turn.</p>",
         "starter": ["REPEAT 6 [FD 60 RT 120]"], "trace": HEXAGON,
         "hint": "Use the turn rule: 360 ÷ 6 sides.",
         "checks": [VALID, uses_repeat(), shape("Draws a hexagon", "Your drawing is not a hexagon yet. The turn should be 360 ÷ 6.")],
         "solution": HEXAGON},
        {"type": "code", "title": "Your turn: an octagon",
         "html": "<p>Use <code>REPEAT</code> to draw an octagon. It has <strong>8</strong> sides of <strong>50</strong> steps. Use the turn rule, and turn right. Draw over the dotted lines.</p>",
         "starter": [""], "trace": OCTAGON,
         "hint": "REPEAT 8. The turn is 360 ÷ 8 = 45.",
         "checks": [VALID, uses_repeat(), shape("Draws an octagon", "Your drawing is not the same as the dotted octagon. 8 sides of 50, and the turn is 360 ÷ 8.")],
         "solution": OCTAGON},
    ],
}

CIRCLE = ["REPEAT 36 [FD 10 RT 10]"]
TARGET = ["ARC 360 80", "ARC 360 40"]

L4 = {
    "id": "circles-and-arcs",
    "title": "Circles and Arcs",
    "summary": "Make a circle from lots of tiny steps and turns, then draw circles and parts of circles with ARC.",
    "steps": [
        {"type": "learn", "title": "A circle is lots of tiny steps",
         "html": "<p>A shape with more sides looks rounder. With lots of tiny sides, it looks like a <strong>circle</strong>.</p><!--term-->"
                 "<p><code>REPEAT 36 [FD 10 RT 10]</code> takes 36 small steps, with a small turn after each one.</p>"
                 "<p>36 turns of 10 make 360, so the turtle ends where it started.</p>",
         "image": img("logo-circle-steps.svg", "Three shapes. REPEAT 6 makes a hexagon. REPEAT 12 makes a rounder shape with 12 sides. REPEAT 36 with turns of 10 looks like a circle."),
         "code": CIRCLE,
         "after": "<ul><li>Try it. The turtle draws a circle.</li><li>Change <code>FD 10</code> to <code>FD 15</code> for a bigger circle, or <code>FD 5</code> for a smaller one.</li></ul>",
         "terms": [{"word": "Circle", "say": "Lots of tiny steps and tiny turns make a circle.", "eg": "REPEAT 36 [FD 10 RT 10]", "mark": "FD 10 RT 10"}],
         "cheat": [{"code": "REPEAT 36 [FD 10 RT 10]", "say": "A circle: lots of small steps and small turns."}]},
        {"type": "learn", "title": "Even smaller steps",
         "html": "<p>The smallest step is 1. <code>REPEAT 360 [FD 1 RT 1]</code> makes a very smooth circle.</p>"
                 "<p>It takes the turtle a long time, because it does 360 steps and 360 turns.</p>",
         "code": ["REPEAT 360 [FD 1 RT 1]"],
         "after": "<ul><li>Try it. Set the speed to <strong>Fast</strong> if it is too slow.</li><li>The circle is the same size as the last one: 360 steps of 1 or 36 steps of 10.</li></ul>"},
        {"type": "learn", "title": "ARC: a quick circle",
         "html": "<p><code>ARC</code> draws part of a circle round the turtle. The turtle stays in the middle.</p><!--term-->"
                 "<p>Give it two numbers. The first is how far round: 90 is a quarter, 180 is a half and 360 is a whole circle.</p>"
                 "<p>The second number is the <strong>radius</strong>: how far it is from the middle of the circle to its edge.</p><!--term-->",
         "image": img("logo-arc.svg", "ARC 90 70 draws a quarter of a circle, ARC 180 70 draws half a circle, and ARC 360 70 draws a whole circle. The turtle stays in the middle of each one. A dashed line from the middle to the edge shows the radius, 70."),
         "code": ["ARC 360 70", "ARC 180 40"],
         "after": "<ul><li>Try it. You get a whole circle and half a circle inside it.</li><li>The turtle does not move. ARC draws round it.</li></ul>",
         "terms": [{"word": "ARC", "say": "Draws part of a circle round the turtle: how far round, then the radius.", "eg": "ARC 180 50", "mark": "180"},
                   {"word": "Radius", "say": "How far it is from the middle of a circle to its edge.", "eg": "ARC 360 50", "mark": "50"}],
         "cheat": [{"code": "ARC 360 50", "say": "A circle round the turtle with a radius of 50. ARC 180 50 is half a circle."}],
         "remember": ["Lots of tiny steps and turns make a <strong>circle</strong>. The turns add up to 360.", "<code>ARC 360 50</code> draws a circle round the turtle. The turtle stays still.",
                      "The <strong>radius</strong> is how far it is from the middle to the edge."]},
        {"type": "quiz", "ask": "Which code draws a circle?", "options": ["REPEAT 36 [FD 10 RT 10]", "REPEAT 4 [FD 10 RT 90]", "REPEAT 36 [FD 10]", "REPEAT 10 [FD 36]"], "answer": 0,
         "explain": "36 small steps, with a turn of 10 after each one, make a circle. The turns add up to 360."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["ARC 180 60"],
         "options": ["Half a circle", "A whole circle", "A quarter of a circle", "A straight line"], "answer": 0,
         "explain": "180 is half of 360, so ARC 180 draws half a circle."},
        {"type": "quiz", "ask": "In ARC 360 50, what does the 50 mean?", "options": ["The radius: middle to edge", "How far round", "The pen size", "How many times"], "answer": 0,
         "explain": "The first number is how far round. The second number is the radius."},
        {"type": "quiz", "ask": "ARC makes the turtle walk round the circle.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The turtle stays in the middle. ARC draws the circle round it."},
        {"type": "fill", "ask": "Draw a circle from 36 small steps.", "code": ["REPEAT [[36]] [FD 10 RT [[10]]]"], "extra": ["4", "90"],
         "explain": "36 steps, with a turn of 10 after each one. 36 × 10 = 360."},
        {"type": "code", "title": "Spot the bug: the circle does not close",
         "html": "<p>This code should draw a whole circle, but it stops half way. Press ▶ Run, then fix the code.</p>",
         "starter": ["REPEAT 18 [FD 10 RT 10]"], "trace": CIRCLE,
         "hint": "The turns must add up to 360. 18 × 10 is only 180. How many turns of 10 make 360?",
         "checks": [VALID, uses_repeat(), shape("Draws a whole circle", "Your drawing is not a whole circle yet. The turns must add up to 360.")],
         "solution": CIRCLE},
        {"type": "code", "title": "Your turn: a target",
         "html": "<p>Use <code>ARC</code> to draw a target: a circle with a radius of <strong>80</strong>, and a smaller circle with a radius of <strong>40</strong> inside it. Draw over the dotted lines.</p>",
         "starter": [""], "trace": TARGET,
         "hint": "ARC 360 80 on one line, then ARC 360 40 on the next line.",
         "checks": [VALID, has(r"\bARC\b", "Uses ARC twice", "Use ARC once for each circle.", 2),
                    shape("Draws two circles", "Your drawing is not the same as the dotted target. Use radius 80 and radius 40.")],
         "solution": TARGET},
    ],
}

RING10 = ["REPEAT 10 [", "  REPEAT 4 [FD 60 RT 90]", "  RT 36", "]"]

L5 = {
    "id": "repeat-inside-repeat",
    "title": "Repeat Inside Repeat",
    "summary": "Put one REPEAT inside another to draw a shape again and again, turning a little each time, to make a pattern.",
    "steps": [
        {"type": "learn", "title": "A REPEAT inside a REPEAT",
         "html": "<p>You can put a <code>REPEAT</code> inside the brackets of another <code>REPEAT</code>. This is called a <strong>nested REPEAT</strong>.</p><!--term-->"
                 "<p>The <strong>inside</strong> REPEAT draws one square. The <strong>outside</strong> REPEAT draws the square 8 times, with a turn of 45 after each one.</p>"
                 "<p>A shape drawn again and again, turning a little each time, makes a <strong>pattern</strong>.</p><!--term-->",
         "image": img("logo-nested-repeat.svg", "The code REPEAT 8 [ REPEAT 4 [FD 50 RT 90] RT 45 ] over four lines. The inside REPEAT 4 draws one green square. "
                      "The outside REPEAT 8 draws 8 squares, turning 45 after each one, to make a ring of squares."),
         "code": RING,
         "after": "<ul><li>Try it. The turtle draws a ring of 8 squares.</li><li>The inside REPEAT is moved in with spaces, so it is easy to see.</li></ul>",
         "terms": [{"word": "Nested REPEAT", "say": "A REPEAT inside another REPEAT.", "eg": "REPEAT 8 [REPEAT 4 [FD 50 RT 90] RT 45]", "mark": "REPEAT 4 [FD 50 RT 90]"},
                   {"word": "Pattern", "say": "A shape drawn again and again, turning a little each time.", "eg": "REPEAT 8 [REPEAT 4 [FD 50 RT 90] RT 45]", "mark": "RT 45"}],
         "cheat": [{"code": "REPEAT 8 [REPEAT 4 [FD 50 RT 90] RT 45]", "say": "A REPEAT inside a REPEAT: 8 squares in a ring."}]},
        {"type": "learn", "title": "Make the pattern go all the way round",
         "html": "<p>For the pattern to go all the way round, the outside turns must add up to 360.</p>"
                 "<p>So use the turn rule again: <strong>turn = 360 ÷ number of shapes</strong>. 8 squares need RT 45, because 360 ÷ 8 = 45.</p>"
                 "<p>Here are 12 squares: 360 ÷ 12 = 30.</p>"
                 + grownup("<p>This is two loops, one inside the other. The inside loop runs all the way through each time the outside loop goes round once, "
                           "so here the turtle draws 12 × 4 = 48 lines.</p>"),
         "code": ["REPEAT 12 [", "  REPEAT 4 [FD 60 RT 90]", "  RT 30", "]"],
         "after": "<ul><li>Try it. 12 squares make a busier pattern.</li><li>Change it to 6 squares. What turn do you need?</li></ul>"},
        {"type": "learn", "title": "Try other shapes",
         "html": "<p>The inside shape does not have to be a square. Any shape works.</p><p>Here is a ring of 6 triangles.</p>",
         "code": ["REPEAT 6 [", "  REPEAT 3 [FD 70 RT 120]", "  RT 60", "]"],
         "after": "<ul><li>Try it. Six triangles make a pattern like a flower.</li><li>Add <code>SETPC blue</code> on a first line to change the colour.</li></ul>",
         "remember": ["A <strong>nested REPEAT</strong> is a REPEAT inside another REPEAT.", "The inside REPEAT draws the shape. The outside REPEAT draws it again and turns.",
                      "For a full ring: outside turn = 360 ÷ number of shapes."]},
        {"type": "quiz", "ask": "In REPEAT 8 [REPEAT 4 [FD 50 RT 90] RT 45], what does the inside REPEAT draw?", "options": ["One square", "Eight squares", "A circle", "One line"], "answer": 0,
         "explain": "REPEAT 4 [FD 50 RT 90] draws one square. The outside REPEAT draws it 8 times."},
        {"type": "quiz", "ask": "A ring of 10 squares needs which turn between the squares?", "options": ["RT 36", "RT 10", "RT 90", "RT 45"], "answer": 0,
         "explain": "360 ÷ 10 = 36."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["REPEAT 4 [", "  REPEAT 3 [FD 70 RT 120]", "  RT 90", "]"],
         "options": ["4 triangles in a ring", "3 squares in a ring", "One big triangle", "A circle"], "answer": 0,
         "explain": "The inside REPEAT draws a triangle. The outside REPEAT draws it 4 times, turning 90 after each one."},
        {"type": "quiz", "ask": "You can only put one REPEAT in a program.", "options": ["True", "False"], "answer": 1,
         "explain": "False. You can use many, and you can even put one inside another."},
        {"type": "fill", "ask": "Draw a ring of 8 squares.", "code": ["REPEAT [[8]] [", "  REPEAT 4 [FD 50 RT 90]", "  RT [[45]]", "]"], "extra": ["3", "90"],
         "explain": "8 squares, and 360 ÷ 8 = 45."},
        {"type": "code", "title": "Spot the bug: the turn is in the wrong brackets",
         "html": "<p>This code should draw a ring of 8 squares, but it draws a star. Press ▶ Run, then fix the code.</p>",
         "starter": ["REPEAT 8 [", "  REPEAT 4 [FD 50 RT 90 RT 45]", "]"], "trace": RING,
         "hint": "RT 45 should happen once after each square, not at every corner. Move it out of the inside brackets, but keep it inside the outside ones.",
         "checks": [VALID, uses_repeat(2, "Uses two REPEATs", "Keep both REPEATs."), shape("Draws a ring of squares", "Your drawing is not a ring of squares yet. Is RT 45 in the right brackets?")],
         "solution": RING},
        {"type": "code", "title": "Your turn: a ring of 10 squares",
         "html": "<p>Draw a ring of <strong>10</strong> squares. Each square has sides of <strong>60</strong> and turns right. Use the turn rule for the turn between the squares. Draw over the dotted lines.</p>",
         "starter": [""], "trace": RING10,
         "hint": "Inside: REPEAT 4 [FD 60 RT 90]. Outside: REPEAT 10, with RT 36 after each square (360 ÷ 10).",
         "checks": [VALID, uses_repeat(2, "Uses a REPEAT inside a REPEAT", "Put a REPEAT for the square inside a REPEAT 10."),
                    shape("Draws a ring of 10 squares", "Your drawing is not the same as the dotted ring. Squares of 60, and the turn between them is 360 ÷ 10.")],
         "solution": RING10},
    ],
}

FAMILY1 = ["SETPC red", "REPEAT 3 [FD 50 RT 120]", "SETPC orange", "REPEAT 4 [FD 50 RT 90]", "SETPC green", "REPEAT 5 [FD 50 RT 72]"]
FAMILY2 = FAMILY1 + ["SETPC blue", "REPEAT 6 [FD 50 RT 60]", "SETPC purple", "REPEAT 7 [FD 50 RT 360 / 7]", "SETPC brown", "REPEAT 8 [FD 50 RT 45]"]
NO_COLOUR = lambda code: [c for c in code if not c.startswith("SETPC")]

L6 = {
    "id": "section-4-quiz-and-project",
    "title": "Section 4 Quiz and Project",
    "summary": "Check what you know about REPEAT, then draw a polygon family: shapes with 3 to 8 sides, each in a different colour.",
    "steps": [
        {"type": "learn", "title": "Section 4 review",
         "html": "<p>Time to check what you have learned in Section 4.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the section project in two parts: the polygon family.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "How many times does REPEAT 5 [FD 80 RT 72] do FD 80?", "options": ["5 times", "72 times", "80 times", "Once"], "answer": 0,
         "explain": "The repeat count is 5, so the commands in the brackets run 5 times."},
        {"type": "quiz", "ask": "What is the turn for a shape with 10 equal sides?", "options": ["RT 36", "RT 10", "RT 100", "RT 60"], "answer": 0,
         "explain": "Turn = 360 ÷ sides, and 360 ÷ 10 = 36."},
        {"type": "quiz", "predict": True, "ask": "Predict the drawing. Choose your answer, then run it to check.", "code": ["REPEAT 2 [FD 100 RT 90 FD 40 RT 90]"],
         "options": ["A tall, thin rectangle", "A square", "A triangle", "Two lines in a zigzag"], "answer": 0,
         "explain": "Each time round draws a side of 100 and a side of 40. Twice round makes a rectangle."},
        {"type": "quiz", "ask": "What does ARC 90 50 draw?", "options": ["A quarter of a circle", "Half a circle", "A whole circle", "A square"], "answer": 0,
         "explain": "90 is a quarter of 360, so ARC 90 draws a quarter of a circle with a radius of 50."},
        {"type": "quiz", "ask": "What is wrong with REPEAT 4 [FD 50] RT 90 for drawing a square?", "options": ["RT 90 is outside the brackets", "The repeat count should be 90", "FD 50 is too short", "There is no PU"], "answer": 0,
         "explain": "Only the commands inside the [ ] are repeated, so the turtle turns only once."},
        {"type": "quiz", "ask": "In a nested REPEAT, the inside REPEAT runs only once.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The inside REPEAT runs all the way through every time the outside REPEAT goes round."},
        {"type": "fill", "ask": "Draw a pentagon with sides of 60.", "code": ["REPEAT [[5]] [FD 60 RT [[72]]]"], "extra": ["6", "90"],
         "explain": "A pentagon has 5 sides, and 360 ÷ 5 = 72."},
        {"type": "fill", "ask": "Draw a ring of 6 triangles.", "code": ["REPEAT 6 [", "  [[REPEAT]] 3 [FD 50 RT 120]", "  RT [[60]]", "]"], "extra": ["FD", "90"],
         "explain": "The inside REPEAT draws a triangle. 6 triangles need a turn of 360 ÷ 6 = 60."},
        {"type": "learn", "title": "The project plan",
         "html": "<p>You will draw a <strong>polygon family</strong>: shapes with 3, 4, 5, 6, 7 and 8 sides, all with sides of <strong>50</strong>.</p>"
                 "<p>Every shape starts at the same place and turns right. Each one gets a different colour.</p>"
                 "<ol><li><strong>Part 1:</strong> the triangle, square and pentagon.</li><li><strong>Part 2:</strong> add the hexagon, the 7-sided shape and the octagon.</li></ol>",
         "image": img("logo-polygon-family.svg", "Six shapes drawn from the same starting place, each a different colour: 3 sides red, 4 sides orange, 5 sides green, 6 sides blue, 7 sides purple and 8 sides brown. "
                      "Each shape is bigger and rounder than the one before.")},
        {"type": "code", "title": "Project part 1: three shapes", "project": True,
         "html": "<p>Draw three shapes, all with sides of <strong>50</strong>, turning right.</p>"
                 "<ol><li>A <strong>red</strong> triangle (3 sides).</li><li>An <strong>orange</strong> square (4 sides).</li><li>A <strong>green</strong> pentagon (5 sides).</li></ol>"
                 "<p>Use <code>SETPC</code> before each shape, and <code>REPEAT</code> for each shape. Draw over the dotted lines.</p>",
         "starter": [""], "trace": NO_COLOUR(FAMILY1),
         "hint": "SETPC red, then REPEAT 3 [FD 50 RT 120]. Then SETPC orange and REPEAT 4 [FD 50 RT 90]. Then SETPC green and REPEAT 5 [FD 50 RT 72].",
         "checks": [VALID, uses_repeat(3, "Uses REPEAT for each shape", "Use one REPEAT for each of the three shapes."),
                    {"type": "colours", "min": 3, "label": "Uses three colours", "fail": "Use SETPC to give each shape its own colour."},
                    shape("Draws the three shapes", "Your drawing is not the same as the dotted shapes. Sides are 50. Turns: 120, 90 and 72.")],
         "solution": FAMILY1},
        {"type": "code", "title": "Project part 2: the whole family", "project": True,
         "html": "<p>Your code from part 1 is already in the box. Add three more shapes, all with sides of <strong>50</strong>.</p>"
                 "<ol><li>A <strong>blue</strong> hexagon (6 sides).</li><li>A <strong>purple</strong> shape with 7 sides. Let Logo do the sum: <code>RT 360 / 7</code>.</li>"
                 "<li>A <strong>brown</strong> octagon (8 sides).</li></ol>"
                 "<p><strong>Extra challenge:</strong> change every 50 to 30, then add shapes with 9 and 10 sides.</p>",
         "starter": FAMILY1, "trace": NO_COLOUR(FAMILY2),
         "hint": "SETPC blue, REPEAT 6 [FD 50 RT 60]. SETPC purple, REPEAT 7 [FD 50 RT 360 / 7]. SETPC brown, REPEAT 8 [FD 50 RT 45].",
         "checks": [VALID, uses_repeat(6, "Uses REPEAT for each shape", "Use one REPEAT for each of the six shapes."),
                    {"type": "colours", "min": 6, "label": "Uses six colours", "fail": "Give each of the six shapes its own colour with SETPC."},
                    shape("Draws the whole family", "Your drawing is not the same as the dotted shapes yet. Add the 6, 7 and 8-sided shapes.")],
         "solution": FAMILY2},
    ],
}

(ROOT / "section-4.json").write_text(json.dumps({"lessons": [L1, L2, L3, L4, L5, L6]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

course = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
for sec in course["sections"]:
    if sec["number"] == 4:
        sec["file"] = "section-4.json"
(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
