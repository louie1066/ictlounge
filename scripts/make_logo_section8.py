# Source of content/logo-course/section-8.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/section-8.json (Logo Course, Section 8: Fancy Shapes Studio). Also sets "file" on section 8 in course.json.
Every drawing here is exact (no RANDOM), so the "shape" check can compare it with the task's dotted target.
Outline: a "Spot the bug" task starts with the outline hidden; the "Your turn" and project tasks start with it showing (the showpiece previews, plan decision 5)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course"


def img(name, alt):
    return {"src": f"logo-course/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the picture you were asked for", fail="Your drawing is not the same as the picture yet. Check your numbers. You can press Show outline to see the target."):
    return {"type": "shape", "label": label, "fail": fail}


def has(pattern, label, fail, n=None, flags=None):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n:
        c["min"] = n
    if flags:
        c["flags"] = flags
    return c


def bg(label="Sets a background colour", fail="Use SETBG to set the colour of the background."):
    return {"type": "bg", "label": label, "fail": fail}


def colour(name, label, fail):
    return {"type": "colours", "colour": name, "label": label, "fail": fail}


def colours_min(n, label, fail):
    return {"type": "colours", "min": n, "label": label, "fail": fail}


def lines_min(n, label, fail):
    return {"type": "lines", "min": n, "label": label, "fail": fail}


def proc(name, label, fail, inputs=None, used=None):
    c = {"type": "proc", "name": name, "label": label, "fail": fail}
    if inputs is not None:
        c["inputs"] = inputs
    if used:
        c["used"] = used
    return c


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


def bug(step):
    """A Spot the bug task: the dotted outline starts hidden."""
    step["outline"] = "off"
    return step


def turn(step):
    """A Your turn or project task: the dotted outline starts showing (a showpiece preview)."""
    step["outline"] = "on"
    return step


PREDICT = "Predict what the turtle draws. Choose your answer, then run it to check."

# ---------------------------------------------------------------- Lesson 1: stars
STAR_PROC = ["TO STAR :points :rounds :size", "  REPEAT :points [FD :size RT 360 * :rounds / :points]", "END"]

L1 = {
    "id": "stars",
    "title": "Stars",
    "summary": "Draw a five-point star with one big turn, find the star rule, and teach the turtle to draw stars of any size.",
    "steps": [
        {"type": "learn", "title": "A star in one line",
         "html": "<p>A star looks hard to draw. But it is only five lines and five turns!</p>"
                 "<p>The secret is the turn. For a square, you turned 90. For a star, you turn <strong>144</strong>.</p>"
                 "<p>That is a big turn. The turtle turns almost right round, so it makes a sharp <strong>point</strong> at every corner.</p><!--term-->",
         "image": img("logo-star-turn.svg", "The code REPEAT 5 [FD 100 RT 144] draws a five-point star. At each of the five corners the turtle turns 144 degrees, which is a big turn, so every corner is a sharp point."),
         "code": ["REPEAT 5 [FD 100 RT 144]"],
         "after": "<ul><li>Try it. The turtle draws a star with five points.</li><li>Change <code>144</code> to <code>72</code>. What shape do you get now?</li></ul>",
         "terms": [{"word": "Point", "say": "The sharp tip of a star. A five-point star has five tips.", "eg": "REPEAT 5 [FD 100 RT 144]", "mark": "RT 144"}],
         "cheat": [{"code": "REPEAT 5 [FD 100 RT 144]", "say": "Draws a five-point star. The turn is 144."}]},
        {"type": "learn", "title": "The star rule",
         "html": "<p>Why 144? To draw a five-point star, the turtle goes round the middle <strong>two times</strong>.</p>"
                 "<p>Two full turns make 360 * 2 = 720 degrees. Five corners share them, so each turn is 720 / 5 = 144.</p>"
                 "<p>This works for every star. <strong>Turn = 360 * rounds / points.</strong></p><!--term-->"
                 "<p>A 7-point star can go round 2 times (a wide star) or 3 times (a sharp star). Try both.</p>"
                 + grownup("<p>A star only closes in one go when the points and the rounds share no factor. 7 points and 2 rounds work. 6 points and 2 rounds share the factor 2, so the turtle draws a triangle twice and not a six-point star.</p>"),
         "image": img("logo-star-rounds.svg", "Three stars. 5 points and 2 rounds: 360 * 2 / 5 is a turn of 144. 7 points and 2 rounds: 360 * 2 / 7 is a turn of about 103, which makes a wide star. 7 points and 3 rounds: 360 * 3 / 7 is a turn of about 154, which makes a sharp star."),
         "code": ["PU", "SETXY -110 -30", "PD", "SETPC red", "REPEAT 7 [FD 80 RT 360 * 2 / 7]", "PU", "SETXY 40 -30", "PD", "SETPC blue", "REPEAT 7 [FD 80 RT 360 * 3 / 7]"],
         "after": "<ul><li>Try it. The red star is wide. The blue star is sharp.</li><li>Change the 3 in the last line to a 2. Now both stars are the same.</li></ul>",
         "terms": [{"word": "Star rule", "say": "The turn for a star is 360 * rounds / points. The rounds are how many times the turtle goes round the middle.", "eg": "RT 360 * 2 / 5", "mark": "360 * 2 / 5"}],
         "cheat": [{"code": "RT 360 * 2 / 5", "say": "The turn for a five-point star that goes round 2 times."}, {"code": "RT 360 * 3 / 7", "say": "The turn for a 7-point star that goes round 3 times."}]},
        {"type": "learn", "title": "A STAR procedure",
         "html": "<p>Put the star rule in a procedure, and you can draw any star you like.</p>"
                 "<p><code>STAR</code> has three inputs: how many <strong>points</strong>, how many <strong>rounds</strong>, and how long each line is (the <strong>size</strong>).</p>"
                 "<p>Always give the inputs in the same order as the first line of the procedure: <code>STAR 5 2 80</code>.</p>",
         "image": img("logo-star-procedure.svg", "The STAR procedure has three input slots: points, rounds and size. STAR 5 2 80 draws a five-point star, STAR 7 3 70 draws a sharp seven-point star and STAR 8 3 60 draws an eight-point star."),
         "code": STAR_PROC + ["SETPENSIZE 3", "PU SETXY -120 -40 PD", "SETPC red", "STAR 5 2 80", "PU SETXY -20 -40 PD", "SETPC blue", "STAR 7 3 70", "PU SETXY 70 -40 PD", "SETPC green", "STAR 8 3 60"],
         "after": "<ul><li>Try it. Three stars: red, blue and green.</li><li>Change the numbers in one <code>STAR</code> line. Can you make a star with 9 points?</li></ul>",
         "cheat": [{"code": "TO STAR :points :rounds :size", "say": "Teaches the turtle STAR. It needs three numbers: points, rounds and size."}, {"code": "STAR 5 2 80", "say": "Draws a five-point star with lines of 80."}],
         "remember": ["A star has big turns. A five-point star turns <strong>144</strong>.", "The star rule: <code>RT 360 * rounds / points</code>.", "The turtle goes round the middle 2 or 3 times to draw a star.", "Put the star rule in a procedure to draw stars of any size."]},
        {"type": "quiz", "ask": "What is the turn for a five-point star?", "options": ["144 degrees", "72 degrees", "90 degrees", "36 degrees"], "answer": 0,
         "explain": "The turtle goes round twice: 360 * 2 / 5 = 144. A turn of 72 draws a pentagon."},
        {"type": "quiz", "ask": "Which turn draws a 7-point star that goes round the middle 3 times?", "options": ["RT 360 * 3 / 7", "RT 360 / 7", "RT 360 * 7 / 3", "RT 3 / 7"], "answer": 0,
         "explain": "The star rule is 360 * rounds / points. Here that is 360 * 3 / 7."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["REPEAT 7 [FD 70 RT 360 * 2 / 7]"],
         "options": ["A star with 7 points", "A star with 5 points", "A shape with 7 sides and no points", "A square"], "answer": 0,
         "explain": "REPEAT 7 draws 7 lines. The turn 360 * 2 / 7 is big, so every corner is a sharp point. That makes a 7-point star."},
        {"type": "quiz", "ask": "A star always needs a turn of 144.", "options": ["True", "False"], "answer": 1,
         "explain": "False. 144 is only for the five-point star. Other stars have other turns, because the turn depends on the points and the rounds."},
        {"type": "quiz", "ask": "In STAR 7 3 50, how many points does the star have?", "options": ["7", "3", "50", "10"], "answer": 0,
         "explain": "The inputs are in the order points, rounds, size. So 7 is the number of points."},
        {"type": "fill", "ask": "Draw a five-point star. Let Logo work out the turn.", "code": ["REPEAT 5 [FD 90 RT 360 [[*]] [[2]] / 5]"], "extra": ["/", "7"],
         "explain": "The turtle goes round the middle 2 times, so the turn is 360 * 2 / 5."},
        bug({"type": "code", "title": "Spot the bug: a pentagon, not a star",
             "html": "<p>This code should draw a five-point star, but it draws a pentagon. Press ▶ Run, then fix the code.</p>",
             "starter": ["REPEAT 5 [FD 100 RT 72]"], "trace": ["REPEAT 5 [FD 100 RT 144]"],
             "hint": "A star needs a bigger turn. For five points the turn is 144.",
             "checks": [VALID, has(r"\bRT\s+(144|360\s*\*\s*2\s*/\s*5)\b", "Turns 144 at each corner", "Use RT 144 for a five-point star, or RT 360 * 2 / 5."), shape("Draws a five-point star", "Your drawing is not a five-point star with lines of 100 yet.")],
             "solution": ["REPEAT 5 [FD 100 RT 144]"]}),
        turn({"type": "code", "title": "Your turn: a sharp nine-point star",
              "html": "<p>The <code>STAR</code> procedure is in the box. Under it, draw a <strong>red</strong> star with <strong>9</strong> points that goes round the middle <strong>4</strong> times. Make each line <strong>90</strong> long.</p>",
              "starter": STAR_PROC, "trace": STAR_PROC + ["SETPC red", "STAR 9 4 90"],
              "hint": "SETPC red, then STAR 9 4 90. The inputs are points, rounds, size.",
              "checks": [VALID, proc("STAR", "Uses the STAR procedure", "Call STAR under the procedure, like STAR 9 4 90.", inputs=3, used=1), colour("red", "Draws in red", "Use SETPC red before STAR."),
                         shape("Draws a nine-point star with lines of 90", "Your drawing is not the nine-point star yet. Use STAR 9 4 90.")],
              "solution": STAR_PROC + ["SETPC red", "STAR 9 4 90"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: flowers
PETAL = ["TO PETAL", "  REPEAT 2 [REPEAT 45 [FD 2 RT 2] RT 90]", "END"]

L2 = {
    "id": "flowers",
    "title": "Flowers",
    "summary": "Draw a petal from two curves, turn it round the middle to make a flower, and make a second flower from a ring of circles.",
    "steps": [
        {"type": "learn", "title": "One petal",
         "html": "<p>A <strong>petal</strong> is a leaf shape. You can draw one with two curves.</p><!--term-->"
                 "<p><code>REPEAT 45 [FD 2 RT 2]</code> turns 45 * 2 = 90 degrees. That is a <strong>quarter circle</strong>.</p><!--term-->"
                 "<p>Draw a quarter circle, turn 90, and draw another one. The two curves meet at the tip of the petal.</p>"
                 "<p>Put this in a procedure called <code>PETAL</code>, so you can use it again.</p>",
         "image": img("logo-petal.svg", "A petal is two quarter circles. The turtle draws a quarter circle with REPEAT 45 [FD 2 RT 2], turns right 90, draws a second quarter circle, and turns right 90 again. It finishes where it started, facing the same way."),
         "code": PETAL + ["SETPC red", "PETAL"],
         "after": "<ul><li>Try it. One red petal.</li><li>Change <code>FD 2</code> to <code>FD 1</code>. The petal gets smaller.</li></ul>",
         "terms": [{"word": "Petal", "say": "A leaf shape made from two curves. A flower is a ring of petals.", "eg": "REPEAT 2 [REPEAT 45 [FD 2 RT 2] RT 90]", "mark": "REPEAT 45 [FD 2 RT 2]"},
                   {"word": "Quarter circle", "say": "A curve that turns 90 degrees, which is a quarter of a whole circle.", "eg": "REPEAT 45 [FD 2 RT 2]", "mark": "REPEAT 45"}],
         "cheat": [{"code": "REPEAT 45 [FD 2 RT 2]", "say": "Draws a quarter circle (a curve that turns 90)."}, {"code": "TO PETAL", "say": "Teaches the turtle PETAL: two quarter circles that make a leaf shape."}]},
        {"type": "learn", "title": "A ring of petals",
         "html": "<p>To make a flower, turn the petal round the middle. This is the ring from Section 4, with a petal inside.</p>"
                 "<p>For 8 petals, the turn is 360 / 8 = 45.</p>"
                 "<p>The petal finishes where it started, and facing the same way. This is why the next petal starts in the right place.</p>"
                 + grownup("<p>Each quarter circle here is made of 45 short lines, so the petal is really a shape with 90 sides. It is the same idea as the circle you drew in Section 4.</p>"),
         "image": img("logo-petal-ring.svg", "REPEAT 8 [PETAL RT 360 / 8] draws a flower. Eight petals are turned round the middle, 45 degrees each, and 8 turns of 45 make a full turn of 360."),
         "code": PETAL + ["SETPENSIZE 2", "SETPC red", "REPEAT 8 [PETAL RT 360 / 8]"],
         "after": "<ul><li>Try it. A flower with 8 petals.</li><li>Change both 8s to 12. Now there are 12 petals.</li></ul>",
         "cheat": [{"code": "REPEAT 8 [PETAL RT 360 / 8]", "say": "Turns the petal round the middle 8 times to make a flower."}]},
        {"type": "learn", "title": "A flower of circles",
         "html": "<p>Here is a second flower. You met <code>ARC</code> in Section 4. <code>ARC 360 35</code> draws a whole circle round the turtle.</p>"
                 "<p>Each time round: lift the pen and move out. Put the pen down and draw a circle. Lift the pen and go back to the middle. Then turn.</p>"
                 "<p>The circles overlap, and that makes the petals.</p>",
         "image": img("logo-circle-flower.svg", "REPEAT 8 [PU FD 45 PD ARC 360 35 PU BK 45 RT 360 / 8] makes a flower of eight circles. Each time round the turtle moves out 45, draws a circle of radius 35, goes back to the middle and turns 45."),
         "code": ["SETPENSIZE 2", "SETPC magenta", "REPEAT 8 [PU FD 45 PD ARC 360 35 PU BK 45 RT 360 / 8]"],
         "after": "<ul><li>Try it. Eight circles make a flower.</li><li>Change <code>ARC 360 35</code> to <code>ARC 360 25</code>. The circles are smaller, so there is a hole in the middle.</li></ul>",
         "cheat": [{"code": "PU FD 45 PD ARC 360 35 PU BK 45", "say": "Moves out 45, draws a circle there, and comes back to the middle."}],
         "remember": ["A <strong>petal</strong> is two quarter circles. A quarter circle is <code>REPEAT 45 [FD 2 RT 2]</code>.", "Turn the petal round the middle to make a flower. The turn is 360 / petals.",
                      "A procedure should finish where it started, so the next copy starts in the right place.", "A ring of circles with <code>ARC 360</code> makes a flower too."]},
        {"type": "quiz", "ask": "How many degrees does REPEAT 45 [FD 2 RT 2] turn the turtle in all?", "options": ["90", "45", "2", "180"], "answer": 0,
         "explain": "45 turns of 2 is 90 degrees. That is a quarter circle."},
        {"type": "quiz", "ask": "A petal is made from how many quarter circles?", "options": ["2", "1", "4", "8"], "answer": 0,
         "explain": "One quarter circle goes out. Then the turtle turns 90 and a second quarter circle comes back."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["REPEAT 6 [PU FD 40 PD ARC 360 25 PU BK 40 RT 60]"],
         "options": ["A ring of 6 circles", "One big circle", "Six straight lines", "A hexagon"], "answer": 0,
         "explain": "Each time round, the turtle moves out 40 and draws a circle of radius 25. Then it comes back and turns 60. Six turns of 60 make a ring."},
        {"type": "quiz", "ask": "In the flower of circles, PU BK 45 takes the turtle back to the middle.", "options": ["True", "False"], "answer": 0,
         "explain": "True. The turtle went out 45, so it goes back 45. Then it turns and is ready for the next circle."},
        {"type": "quiz", "ask": "A flower has 12 petals. Which turn goes between the petals?", "options": ["RT 360 / 12", "RT 360 * 12", "RT 12", "RT 12 / 360"], "answer": 0,
         "explain": "The turn rule is 360 divided by the number of copies."},
        {"type": "fill", "ask": "Draw a flower with 8 petals.", "code": PETAL + ["REPEAT [[8]] [PETAL RT [[45]]]"], "extra": ["6", "90"],
         "explain": "8 petals, and 360 / 8 = 45 degrees between them."},
        bug({"type": "code", "title": "Spot the bug: the ring does not close",
             "html": "<p>This code should draw a flower with 8 petals that goes all the way round. But the petals do not meet up. Press ▶ Run, then fix the code.</p>",
             "starter": PETAL + ["SETPC red", "REPEAT 8 [PETAL RT 30]"], "trace": PETAL + ["SETPC red", "REPEAT 8 [PETAL RT 45]"],
             "hint": "8 petals need a turn of 360 / 8 between them.",
             "checks": [VALID, has(r"\bRT\s+(45|360\s*/\s*8)\b", "Turns 45 between the petals", "Use RT 45, or RT 360 / 8."), shape("Draws a flower with 8 petals", "Your drawing is not a flower with 8 petals yet.")],
             "solution": PETAL + ["SETPC red", "REPEAT 8 [PETAL RT 45]"]}),
        turn({"type": "code", "title": "Your turn: a twelve-petal flower",
              "html": "<p>The <code>PETAL</code> procedure is in the box. Under it, draw a <strong>magenta</strong> flower with <strong>12</strong> petals.</p>",
              "starter": PETAL, "trace": PETAL + ["SETPC magenta", "REPEAT 12 [PETAL RT 30]"],
              "hint": "SETPC magenta, then REPEAT 12 [PETAL RT 30]. 360 / 12 = 30.",
              "checks": [VALID, proc("PETAL", "Uses PETAL 12 times", "Call PETAL inside a REPEAT, once for each petal.", inputs=0, used=12), colour("magenta", "Draws in magenta", "Use SETPC magenta."),
                         shape("Draws a flower with 12 petals", "Your drawing is not a flower with 12 petals yet. 12 petals need a turn of 30.")],
              "solution": PETAL + ["SETPC magenta", "REPEAT 12 [PETAL RT 30]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: spirals
SQ_SPIRAL = ["MAKE \"len 5", "REPEAT 28 [FD :len RT 90 MAKE \"len :len + 6]"]

L3 = {
    "id": "spirals",
    "title": "Spirals",
    "summary": "Make every line a little longer than the one before, and watch the turtle spiral out. Change the turn to draw square, triangle and round spirals.",
    "steps": [
        {"type": "learn", "title": "A square spiral",
         "html": "<p>A <strong>spiral</strong> goes round and round. It gets further from the middle every time.</p><!--term-->"
                 "<p>To draw one, make each line a little longer than the one before. Keep the length in a variable, and add to it every time round.</p>"
                 "<p>The line grows by 6 each time. That is a <strong>growing step</strong>.</p><!--term-->",
         "image": img("logo-spiral-square.svg", "A square spiral. MAKE \"len 5 starts the lines at 5. Each time round, FD :len draws a line, RT 90 turns, and MAKE \"len :len + 6 makes the next line 6 longer: 5, 11, 17, 23 and so on."),
         "code": SQ_SPIRAL,
         "after": "<ul><li>Try it. A square spiral.</li><li>Change <code>+ 6</code> to <code>+ 3</code>. The lines are closer together.</li></ul>",
         "terms": [{"word": "Spiral", "say": "A line that goes round and round, and gets further from the middle each time.", "eg": "REPEAT 28 [FD :len RT 90 MAKE \"len :len + 6]", "mark": "FD :len RT 90"},
                   {"word": "Growing step", "say": "A step that gets bigger every time round, so the turtle moves further out.", "eg": "MAKE \"len :len + 6", "mark": ":len + 6"}],
         "cheat": [{"code": "MAKE \"len :len + 6", "say": "Adds 6 to len, so the next line is longer."}]},
        {"type": "learn", "title": "Change the turn",
         "html": "<p>The turn decides the shape of the spiral.</p>"
                 "<p>A turn of 90 makes a square spiral. A turn of 120 makes a triangle spiral. A turn of 72 makes a pentagon spiral.</p>"
                 "<p>You know these turns from Section 4. The spiral is the same shape, but it keeps growing.</p>",
         "image": img("logo-spiral-angle.svg", "The same code with different turns. RT 90 draws a square spiral. RT 120 draws a triangle spiral. RT 72 draws a pentagon spiral. The turn decides how many corners go round the spiral."),
         "code": ["MAKE \"len 4", "REPEAT 40 [FD :len RT 120 MAKE \"len :len + 4]"],
         "after": "<ul><li>Try it. A triangle spiral.</li><li>Change <code>120</code> to <code>72</code>. Now it is a pentagon spiral.</li><li>Try <code>RT 59</code> for a spiral that twists.</li></ul>",
         "cheat": [{"code": "RT 120", "say": "In a spiral, a turn of 120 makes a triangle spiral."}]},
        {"type": "learn", "title": "A round spiral",
         "html": "<p>For a round spiral, make the turn small, like 10, and make the lines short.</p>"
                 "<p>The line grows only a tiny bit each time. Here it grows by 0.12.</p>"
                 "<p>Add <code>SETPC 8 + REPCOUNT / 20</code> to change the colour as it goes. It uses the colours 8 to 15.</p>"
                 + grownup("<p>When the line grows by the same amount every time, the shape is called an Archimedes spiral. The gaps between the turns of the spiral are all the same width.</p>"),
         "image": img("logo-spiral-round.svg", "A round spiral. The turn is a small 10 degrees, and the lines start at 1 and grow by 0.12 each time: 1, 1.12, 1.24 and so on. Small turns and small steps make the spiral look round."),
         "code": ["SETPENSIZE 2", "MAKE \"size 1", "REPEAT 140 [SETPC 8 + REPCOUNT / 20 FD :size RT 10 MAKE \"size :size + 0.12]"],
         "after": "<ul><li>Try it. A round spiral that changes colour.</li><li>Change <code>RT 10</code> to <code>RT 8</code>. The spiral is wider.</li></ul>",
         "cheat": [{"code": "FD :size RT 10", "say": "A short line and a small turn make a round curve."}, {"code": "SETPC 8 + REPCOUNT / 20", "say": "The colour changes slowly as the loop goes round."}],
         "remember": ["A <strong>spiral</strong> gets bigger every time round.", "Make a <strong>growing step</strong>: <code>MAKE \"len :len + 6</code>.", "The turn decides the shape: 90 is square, 120 is triangle, 72 is pentagon.", "A small turn and a small step make a round spiral."]},
        {"type": "quiz", "ask": "What makes each line of a spiral longer than the one before?", "options": ["Adding to a variable every time round", "Using a bigger number after the word REPEAT", "Turning a little further every time round", "Writing a longer list inside the brackets"], "answer": 0,
         "explain": "MAKE \"len :len + 6 makes the number in the box bigger, so the next FD :len goes further."},
        {"type": "quiz", "ask": "Which turn draws a triangle spiral?", "options": ["RT 120", "RT 90", "RT 72", "RT 45"], "answer": 0,
         "explain": "A triangle turns 120. A spiral with a turn of 120 has three corners round it."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["MAKE \"len 5", "REPEAT 30 [FD :len RT 72 MAKE \"len :len + 5]"],
         "options": ["A spiral with five corners round it", "A square spiral", "A triangle spiral", "A circle"], "answer": 0,
         "explain": "The turn is 72, the turn for a pentagon. The lines keep growing, so it is a pentagon spiral."},
        {"type": "quiz", "ask": "A spiral ends where it started.", "options": ["True", "False"], "answer": 1,
         "explain": "False. The lines get longer, so the turtle finishes further out from where it started."},
        {"type": "quiz", "ask": "Which turn makes a spiral look round?", "options": ["A small turn, like 10", "A big turn, like 120", "No turn at all", "A turn of 360"], "answer": 0,
         "explain": "A small turn with a short line makes a tiny corner each time. Lots of tiny corners look like a curve."},
        {"type": "quiz", "ask": "The variable len holds 20. What does MAKE \"len :len + 6 put in the box?", "options": ["26", "6", "20", "120"], "answer": 0,
         "explain": "Logo takes out 20, adds 6, and puts 26 back in the box."},
        {"type": "fill", "ask": "Draw a triangle spiral that grows.", "code": ["MAKE \"len 5", "REPEAT 28 [FD :len RT [[120]] MAKE \"len :len [[+]] 6]"], "extra": ["90", "-"],
         "explain": "120 is the turn for a triangle. Adding 6 each time makes the lines grow."},
        bug({"type": "code", "title": "Spot the bug: the spiral does not grow",
             "html": "<p>This code should draw a square spiral that grows. But the turtle draws the same little square again and again. Press ▶ Run, then fix the code.</p>",
             "starter": ["MAKE \"len 5", "REPEAT 28 [FD :len RT 90]"], "trace": SQ_SPIRAL,
             "hint": "Something must make len bigger every time round. Add a MAKE line inside the REPEAT: MAKE \"len :len + 6.",
             "checks": [VALID, has(r"\bMAKE\s+\"len\s+:len\s*\+\s*\d", "Makes len bigger every time round", "Inside the REPEAT, add MAKE \"len :len + 6."), shape("Draws a growing square spiral", "Your drawing is not the square spiral yet. The lines should grow by 6 each time.")],
             "solution": SQ_SPIRAL}),
        turn({"type": "code", "title": "Your turn: a pentagon spiral",
              "html": "<p>Draw a <strong>pentagon spiral</strong>. Keep the length in a variable called <code>len</code>.</p>"
                      "<ul><li>Start <code>len</code> at <strong>4</strong>.</li><li>Use <code>REPEAT 30</code>.</li><li>Each time round, go forward <code>:len</code> and turn <strong>72</strong>.</li><li>Then add <strong>4</strong> to <code>len</code>.</li></ul>",
              "starter": [""], "trace": ["MAKE \"len 4", "REPEAT 30 [FD :len RT 72 MAKE \"len :len + 4]"],
              "hint": "MAKE \"len 4, then REPEAT 30 [FD :len RT 72 MAKE \"len :len + 4]",
              "checks": [VALID, has(r"\bMAKE\s+\"len\s+:len\s*\+\s*4", "Adds 4 to len", "Inside the REPEAT, write MAKE \"len :len + 4."), has(r"\bRT\s+72\b", "Turns 72", "Use RT 72 for a pentagon spiral."),
                         shape("Draws a pentagon spiral", "Your drawing is not the pentagon spiral yet. Start len at 4, and add 4 each time.")],
              "solution": ["MAKE \"len 4", "REPEAT 30 [FD :len RT 72 MAKE \"len :len + 4]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: spirograph patterns
RING = "REPEAT 15 [SETPC REPCOUNT REPEAT 4 [FD 80 RT 90] RT 24]"

L4 = {
    "id": "spirograph",
    "title": "Spirograph Patterns",
    "summary": "Turn a shape round and round to make a ring pattern, and give every copy its own colour with REPCOUNT.",
    "steps": [
        {"type": "learn", "title": "A ring of squares",
         "html": "<p>Draw a square. Turn a little. Draw it again. Keep going, and the squares make a ring.</p>"
                 "<p>This is called a <strong>spirograph</strong> pattern.</p><!--term-->"
                 "<p>It is a <code>REPEAT</code> inside a <code>REPEAT</code>. The inside one draws a square. The outside one draws it 15 times, turning 24 each time.</p>",
         "image": img("logo-ring-squares.svg", "REPEAT 15 [REPEAT 4 [FD 80 RT 90] RT 24] draws a ring of fifteen squares. The inside REPEAT draws one square. The outside REPEAT turns 24 degrees and draws the next square, and fifteen turns of 24 make a full turn."),
         "code": ["REPEAT 15 [REPEAT 4 [FD 80 RT 90] RT 24]"],
         "after": "<ul><li>Try it. A ring of 15 squares.</li><li>Change <code>RT 24</code> to <code>RT 20</code>. Does the ring still close?</li></ul>",
         "terms": [{"word": "Spirograph", "say": "A pattern made by drawing the same shape again and again, with a small turn between each one.", "eg": "REPEAT 15 [REPEAT 4 [FD 80 RT 90] RT 24]", "mark": "RT 24"}],
         "cheat": [{"code": "REPEAT 15 [REPEAT 4 [FD 80 RT 90] RT 24]", "say": "A ring of 15 squares, each turned 24."}]},
        {"type": "learn", "title": "The turn rule for rings",
         "html": "<p>You know the turn rule: <strong>turn = 360 / number of copies</strong>. Here the copies are squares, not sides.</p>"
                 "<p>15 copies turn 360 / 15 = 24. 20 copies turn 360 / 20 = 18.</p>"
                 "<p>Keep the number of copies in a variable. Then Logo works out the turn for you, and you change only one number.</p>",
         "image": img("logo-ring-rule.svg", "The turn between copies is 360 divided by the number of copies. 10 copies turn 36. 12 copies turn 30. 15 copies turn 24. 20 copies turn 18. In each case the copies times the turn make 360."),
         "code": ["MAKE \"copies 15", "REPEAT :copies [REPEAT 4 [FD 80 RT 90] RT 360 / :copies]"],
         "after": "<ul><li>Try it. The same ring of 15 squares.</li><li>Change <code>15</code> to <code>10</code>, <code>20</code> or <code>30</code>. The ring always closes!</li></ul>",
         "cheat": [{"code": "RT 360 / :copies", "say": "Works out the turn for any number of copies."}]},
        {"type": "learn", "title": "Rainbow colours",
         "html": "<p>Give every square its own colour with <code>SETPC REPCOUNT</code>.</p>"
                 "<p>But watch out! With a <code>REPEAT</code> inside a <code>REPEAT</code>, REPCOUNT counts the loop it is in.</p>"
                 "<p>The <strong>outer loop</strong> is the big REPEAT. Its REPCOUNT counts the squares: 1, 2, 3 ... 15.</p><!--term-->"
                 "<p>The <strong>inner loop</strong> is the small REPEAT. Its REPCOUNT only counts 1 to 4, the sides of one square.</p><!--term-->"
                 "<p>So put <code>SETPC REPCOUNT</code> in the outer loop, before the inner REPEAT. And use <code>SETBG black</code>, so all 15 colours can be seen.</p>"
                 + grownup("<p>REPCOUNT is a loop counter, like <code>i</code> in a for loop in Python. In nested loops Logo only gives you the counter of the loop you are in, so the inner loop hides the outer counter.</p>"),
         "image": img("logo-ring-nested-colours.svg", "SETPC REPCOUNT in the outer loop gives each of the 15 squares its own colour, because REPCOUNT counts 1 to 15. SETPC REPCOUNT inside the inner loop only counts 1 to 4, so only four colours are used, again and again."),
         "code": ["SETBG black", "SETPENSIZE 2", "MAKE \"copies 15", "REPEAT :copies [SETPC REPCOUNT REPEAT 4 [FD 80 RT 90] RT 360 / :copies]"],
         "after": "<ul><li>Try it. 15 squares in 15 colours.</li><li>Change the inside shape to a hexagon: <code>REPEAT 6 [FD 60 RT 60]</code>.</li></ul>",
         "terms": [{"word": "Outer loop", "say": "The big REPEAT with another REPEAT inside it. Its REPCOUNT counts the copies.", "eg": "REPEAT 15 [SETPC REPCOUNT REPEAT 4 [FD 80 RT 90] RT 24]", "mark": "SETPC REPCOUNT"},
                   {"word": "Inner loop", "say": "The small REPEAT inside the big one. Inside it, REPCOUNT counts the inner loop.", "eg": "REPEAT 4 [FD 80 RT 90]", "mark": "REPEAT 4"}],
         "cheat": [{"code": "REPEAT 15 [SETPC REPCOUNT REPEAT 4 [FD 80 RT 90] RT 24]", "say": "Every square gets its own colour. SETPC REPCOUNT is in the outer loop."}, {"code": "SETBG black", "say": "A black background makes bright colours easy to see."}],
         "remember": ["A <strong>spirograph</strong> turns a shape round and round.", "The turn for a ring is <code>360 / copies</code>.", "REPCOUNT counts the loop it is inside.", "Put <code>SETPC REPCOUNT</code> in the <strong>outer</strong> loop to give every copy a colour."]},
        {"type": "quiz", "ask": "Each copy turns 20 degrees. How many copies close the ring?", "options": ["18", "20", "360", "9"], "answer": 0,
         "explain": "360 / 20 = 18. So 18 copies make a full turn."},
        {"type": "quiz", "ask": "A ring has 12 copies. What is the turn between the copies?", "options": ["30 degrees", "12 degrees", "360 degrees", "90 degrees"], "answer": 0,
         "explain": "The turn rule: 360 / 12 = 30."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["REPEAT 5 [REPEAT 4 [FD 60 RT 90] RT 72]"],
         "options": ["A ring of 5 squares", "A pentagon", "5 squares in a row", "One square"], "answer": 0,
         "explain": "The inside REPEAT draws a square. The outside REPEAT draws it 5 times, and each time it turns 72. Five turns of 72 make a ring."},
        {"type": "quiz", "ask": "SETPC REPCOUNT inside the inner REPEAT gives each copy its own colour.", "options": ["True", "False"], "answer": 1,
         "explain": "False. Inside the inner loop, REPCOUNT only counts the sides of one shape, so the colours repeat. Put it in the outer loop."},
        {"type": "quiz", "ask": "In REPEAT 15 [SETPC REPCOUNT REPEAT 4 [FD 80 RT 90] RT 24], what is REPCOUNT on the third time round the outer loop?", "options": ["3", "15", "4", "1"], "answer": 0,
         "explain": "SETPC REPCOUNT is in the outer loop. On the third time round, REPCOUNT is 3."},
        {"type": "quiz", "ask": "Why does the colourful ring use SETBG black?", "options": ["So that every colour can be seen, even white", "So that the pen draws thicker, brighter lines", "Because the pen cannot draw on a white screen", "So that black lines can be seen more clearly"], "answer": 0,
         "explain": "Colour 7 is white. On a white screen it cannot be seen, but on black it shows up well."},
        {"type": "fill", "ask": "Draw a ring of 12 squares.", "code": ["MAKE \"copies [[12]]", "REPEAT :copies [REPEAT 4 [FD 70 RT 90] RT 360 [[/]] :copies]"], "extra": ["*", "20"],
         "explain": "The turn is 360 divided by the number of copies."},
        bug({"type": "code", "title": "Spot the bug: only four colours",
             "html": "<p>This code should draw a ring of 15 squares, each in a different colour. But the squares only use four colours, again and again. Press ▶ Run, then fix the code.</p>",
             "starter": ["SETBG black", "REPEAT 15 [REPEAT 4 [SETPC REPCOUNT FD 80 RT 90] RT 24]"], "trace": ["SETBG black", RING],
             "hint": "REPCOUNT counts the loop it is inside. Move SETPC REPCOUNT out of the inner REPEAT, to just after the first [ of the outer REPEAT.",
             "checks": [VALID, colours_min(12, "Uses lots of different colours", "Each square needs its own colour. Put SETPC REPCOUNT in the outer loop, before REPEAT 4."), shape("Draws a ring of 15 squares", "Your drawing is not a ring of 15 squares with sides of 80 yet.")],
             "solution": ["SETBG black", RING]}),
        turn({"type": "code", "title": "Your turn: a ring of hexagons",
              "html": "<p>Draw a ring of <strong>12 hexagons</strong> on a black background.</p>"
                      "<ul><li>Start with <code>SETBG black</code> and <code>SETPENSIZE 2</code>.</li><li>Use <code>REPEAT 12</code> for the ring, and turn <strong>30</strong> after each hexagon.</li>"
                      "<li>Inside it, <code>REPEAT 6 [FD 70 RT 60]</code> draws one hexagon.</li><li>Give each hexagon a colour with <code>SETPC 3 + REPCOUNT</code>, before the inside REPEAT.</li></ul>",
              "starter": [""], "trace": ["SETBG black", "SETPENSIZE 2", "REPEAT 12 [SETPC 3 + REPCOUNT REPEAT 6 [FD 70 RT 60] RT 30]"],
              "hint": "REPEAT 12 [SETPC 3 + REPCOUNT REPEAT 6 [FD 70 RT 60] RT 30]",
              "checks": [VALID, bg("Sets a black background", "Start with SETBG black."), has(r"\bREPEAT\b[^\n]*\bREPEAT\b", "Has a REPEAT inside a REPEAT", "Put REPEAT 6 [FD 70 RT 60] inside the brackets of REPEAT 12."),
                         colours_min(10, "Uses lots of different colours", "Put SETPC 3 + REPCOUNT in the outer loop, before the inside REPEAT."), shape("Draws a ring of 12 hexagons", "Your drawing is not a ring of 12 hexagons with sides of 70 yet.")],
              "solution": ["SETBG black", "SETPENSIZE 2", "REPEAT 12 [SETPC 3 + REPCOUNT REPEAT 6 [FD 70 RT 60] RT 30]"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: snowflake and rosette
TWIG = ["TO TWIG :size", "  LT 45", "  FD :size", "  BK :size", "  RT 90", "  FD :size", "  BK :size", "  LT 45", "END"]
ARM = ["TO ARM", "  FD 35", "  TWIG 25", "  FD 35", "  TWIG 20", "  FD 25", "  BK 95", "END"]
SPOKE = ["TO ARM", "  FD 50", "  BK 50", "END"]
HEX = ["TO HEX :size", "  REPEAT 6 [FD :size RT 60]", "END"]
ROSETTE = ["TO ROSETTE :colour :size", "  SETPC :colour", "  REPEAT 12 [HEX :size RT 30]", "END"]
TWO_RINGS = HEX + ROSETTE + ["SETPENSIZE 2", "ROSETTE blue 60", "ROSETTE red 35"]

L5 = {
    "id": "snowflake-and-rosette",
    "title": "Snowflakes and Rosettes",
    "summary": "Draw one arm and turn it round to make a snowflake. Draw one shape and turn it round to make a rosette. Learn how symmetry makes big patterns from a few lines.",
    "steps": [
        {"type": "learn", "title": "One arm, six times",
         "html": "<p>Look at a snowflake. It has six arms, and all six arms look the same. This is called <strong>symmetry</strong>.</p><!--term-->"
                 "<p>So you only need to draw <strong>one</strong> arm. Put it in a procedure called <code>ARM</code>. Then turn it round the middle six times. The turn is 360 / 6 = 60.</p>"
                 "<p>There is one rule. The arm must <strong>come back to the middle</strong> when it is finished. Then the next arm starts in the right place.</p><!--term-->",
         "image": img("logo-symmetry.svg", "A snowflake has six arms that look the same. Turning the arm 60 degrees six times fills the whole snowflake, because 6 times 60 is 360. Every arm goes out from the middle and comes back to the middle."),
         "code": SPOKE + ["SETPENSIZE 3", "SETPC blue", "REPEAT 6 [ARM RT 60]"],
         "after": "<ul><li>Try it. Six arms, like the spokes of a wheel.</li><li>Change both 6s to 8, and the 60 to 45. Now it has 8 arms.</li></ul>",
         "terms": [{"word": "Symmetry", "say": "A pattern is symmetrical when it looks the same after you turn it. A snowflake looks the same after every 60 degree turn.", "eg": "REPEAT 6 [ARM RT 60]", "mark": "RT 60"},
                   {"word": "Return to start", "say": "Make a procedure finish where it began, facing the same way. Then you can turn and use it again.", "eg": "FD 50 BK 50", "mark": "BK 50"}],
         "cheat": [{"code": "REPEAT 6 [ARM RT 60]", "say": "Turns the arm round the middle six times, to make a snowflake."}, {"code": "FD 50 BK 50", "say": "Goes out and comes back to the same place."}]},
        {"type": "learn", "title": "Add twigs",
         "html": "<p>Now make the arm fancy. Give it little twigs.</p>"
                 "<p>A procedure can use another procedure. <code>TWIG</code> draws two little twigs, one on the left and one on the right. <code>ARM</code> uses <code>TWIG</code> two times.</p>"
                 "<p>Both procedures come back to where they started. That is why the picture does not fall apart.</p>",
         "image": img("logo-snowflake-arm.svg", "The ARM procedure goes forward 35, draws a pair of twigs of 25, goes forward 35, draws a pair of twigs of 20, goes forward 25, and goes back 95 to the middle. TWIG turns left 45, goes out and back, turns right 90, goes out and back, and turns left 45 so that it faces the same way."),
         "code": TWIG + ARM + ["SETPENSIZE 3", "SETPC blue", "REPEAT 6 [ARM RT 60]"],
         "after": "<ul><li>Try it. A snowflake with twigs.</li><li>Change <code>TWIG 25</code> to <code>TWIG 15</code>. The twigs are shorter.</li></ul>",
         "cheat": [{"code": "TO TWIG :size", "say": "Teaches the turtle TWIG: two little lines, one left and one right."}, {"code": "TWIG 25", "say": "Draws a pair of twigs of 25, then comes back."}]},
        {"type": "learn", "title": "A rosette",
         "html": "<p>A <strong>rosette</strong> is a ring of the same shape, turned round the middle. Think of a flower.</p><!--term-->"
                 "<p><code>HEX</code> draws a hexagon. <code>ROSETTE</code> turns the hexagon 12 times, 30 each time.</p>"
                 "<p>Look at the first line of <code>ROSETTE</code>. It has an input called <code>:colour</code>. You can send a colour word to a procedure: <code>ROSETTE blue 60</code>.</p><!--term-->"
                 "<p>Draw a big rosette, and then a small one inside it. Two colours and two sizes make a lovely pattern.</p>",
         "image": img("logo-rosette.svg", "ROSETTE has two inputs, a colour and a size. ROSETTE blue 60 draws a ring of 12 big blue hexagons. ROSETTE red 35 draws a ring of 12 smaller red hexagons inside it. The two rings together make one pattern."),
         "code": TWO_RINGS,
         "after": "<ul><li>Try it. A blue rosette with a red rosette inside.</li><li>Add a third ring. Write <code>ROSETTE green 20</code> at the end.</li></ul>",
         "terms": [{"word": "Rosette", "say": "A ring made by turning one shape round a middle point, like a flower.", "eg": "REPEAT 12 [HEX :size RT 30]", "mark": "RT 30"},
                   {"word": "Colour input", "say": "A procedure can take a colour as an input. Write the colour word where the number would go.", "eg": "ROSETTE blue 60", "mark": "blue"}],
         "cheat": [{"code": "TO ROSETTE :colour :size", "say": "Teaches the turtle ROSETTE. It needs a colour and a size."}, {"code": "ROSETTE blue 60", "say": "Draws a ring of 12 blue hexagons with sides of 60."}],
         "remember": ["<strong>Symmetry</strong>: a pattern that looks the same after you turn it.", "Draw one part, and turn it round the middle. The turn is <code>360 / copies</code>.", "A procedure should <strong>return to the start</strong>, so the next copy is in the right place.", "A procedure can have a colour as an input, like <code>ROSETTE blue 60</code>."]},
        {"type": "quiz", "ask": "A snowflake has 6 arms. What is the turn between the arms?", "options": ["RT 60", "RT 6", "RT 90", "RT 30"], "answer": 0,
         "explain": "The turn rule: 360 / 6 = 60."},
        {"type": "quiz", "ask": "Why must ARM come back to the middle when it is finished?", "options": ["So the next arm starts in the middle", "To make the lines thicker", "To change the colour", "So the turtle is hidden"], "answer": 0,
         "explain": "Every arm must start from the middle. If ARM does not come back, the next arm starts somewhere else."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["TO ARM", "  FD 40", "  BK 40", "END", "REPEAT 4 [ARM RT 90]"],
         "options": ["A cross with 4 arms", "A square", "One long line", "A star with 5 points"], "answer": 0,
         "explain": "ARM goes out 40 and comes back. Turning 90 four times points the arm up, right, down and left. That makes a cross."},
        {"type": "quiz", "ask": "ROSETTE blue 60 is allowed, because a procedure can have a colour as an input.", "options": ["True", "False"], "answer": 0,
         "explain": "True. SETPC :colour uses the colour word that you send in."},
        {"type": "quiz", "ask": "A rosette has 10 copies. What is the turn between them?", "options": ["36 degrees", "10 degrees", "100 degrees", "3.6 degrees"], "answer": 0,
         "explain": "360 / 10 = 36."},
        {"type": "quiz", "ask": "What does symmetry mean?", "options": ["The pattern looks the same after you turn it", "The pattern is made using one shape and one colour", "The pattern gets bigger each time that you turn it", "The pattern fills the whole screen from edge to edge"], "answer": 0,
         "explain": "A symmetrical pattern, like a snowflake, looks the same after a part turn."},
        {"type": "fill", "ask": "Draw a snowflake with 8 arms.", "code": ["TO ARM", "  FD 40", "  [[BK]] 40", "END", "REPEAT 8 [ARM RT [[45]]]"], "extra": ["LT", "90"],
         "explain": "ARM goes out and comes back with BK. 360 / 8 = 45 is the turn between 8 arms."},
        bug({"type": "code", "title": "Spot the bug: the arm does not come back",
             "html": "<p>This code should draw a snowflake with six arms that start in the middle. But the turtle draws a hexagon. Press ▶ Run, then fix the code.</p>",
             "starter": ["TO ARM", "  FD 50", "END", "SETPENSIZE 3", "SETPC blue", "REPEAT 6 [ARM RT 60]"], "trace": SPOKE + ["REPEAT 6 [ARM RT 60]"],
             "hint": "ARM must come back to the middle. Add BK 50 at the end of ARM.",
             "checks": [VALID, has(r"\bBK\s+50\b", "ARM comes back with BK 50", "Add BK 50 under FD 50, so that ARM comes back to the middle."), shape("Draws six arms from the middle", "Your drawing is not six arms of 50 from the middle yet.")],
             "solution": SPOKE + ["SETPENSIZE 3", "SETPC blue", "REPEAT 6 [ARM RT 60]"]}),
        turn({"type": "code", "title": "Your turn: a rosette with three rings",
              "html": "<p>The two rings from the lesson are in the box. Add a <strong>third</strong> ring: a <strong>green</strong> rosette with a size of <strong>20</strong>.</p>",
              "starter": TWO_RINGS, "trace": TWO_RINGS + ["ROSETTE green 20"],
              "hint": "Write ROSETTE green 20 on a new line at the end.",
              "checks": [VALID, proc("ROSETTE", "Uses ROSETTE three times", "Call ROSETTE a third time, with a green colour and a size of 20.", inputs=2, used=3), colour("green", "Has a green ring", "Use ROSETTE green 20."),
                         shape("Draws three rings", "Your drawing does not have a third ring of size 20 yet.")],
              "solution": TWO_RINGS + ["ROSETTE green 20"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: rainbow and sun scene
BAND = ["TO BAND :colour :radius", "  SETPC :colour", "  ARC 180 :radius", "END"]
RAINBOW_SET = ["SETPENSIZE 12", "PU SETXY 0 -60 PD", "SETH 270"]
SUN_PROC = ["TO SUN", "  SETPENSIZE 3", "  SETPC gold", "  SETFC yellow", "  ARC 360 30", "  FILL", "  REPEAT 12 [PU FD 38 PD FD 18 PU BK 56 RT 30]", "END"]
SCENE = (BAND + SUN_PROC + ["SETBG skyblue", "; the grass", "PU SETXY -190 -190 PD", "SETPC green", "SETFC green", "SETH 90", "REPEAT 2 [FD 380 LT 90 FD 70 LT 90]", "PU SETXY 0 -160", "FILL",
                            "; the rainbow", "SETPENSIZE 12", "PU SETXY 0 -120 PD", "SETH 270", "BAND red 150", "BAND orange 138", "BAND yellow 126", "BAND green 114", "BAND blue 102", "BAND purple 90",
                            "; the sun", "PU SETXY -125 125 PD", "SETH 0", "SUN"])

L6 = {
    "id": "rainbow-and-sun",
    "title": "Rainbow and Sun Scene",
    "summary": "Draw a rainbow from thick half circles, a sun with rays, and put them together with grass and sky in a bright scene.",
    "steps": [
        {"type": "learn", "title": "A rainbow",
         "html": "<p>A rainbow is half circles, one inside another. <code>ARC 180</code> draws a half circle.</p>"
                 "<p>The arc starts in the direction the turtle is facing and goes round to the right. So point the turtle <strong>left</strong> first, with <code>SETH 270</code>. Then the arc goes up and over to the right.</p>"
                 "<p>Make the pen thick with <code>SETPENSIZE 12</code>. Each band is 12 smaller than the one before, so the bands touch.</p>"
                 "<p>The procedure <code>BAND</code> has two inputs: a colour and a radius.</p>",
         "image": img("logo-rainbow-bands.svg", "A rainbow. The turtle points left with SETH 270. ARC 180 150 draws a red half circle, then ARC 180 138 draws an orange one inside it, and so on down to purple at 90. The pen is 12 thick and the radius gets 12 smaller each time, so the bands touch."),
         "code": BAND + ["SETPENSIZE 12", "PU SETXY 0 -70 PD", "SETH 270", "BAND red 150", "BAND orange 138", "BAND yellow 126", "BAND green 114", "BAND blue 102", "BAND purple 90"],
         "after": "<ul><li>Try it. A rainbow with six bands.</li><li>Take out the <code>BAND purple 90</code> line. Now there are five bands.</li></ul>",
         "cheat": [{"code": "SETH 270", "say": "Points the turtle left. A half circle then goes up and over."}, {"code": "BAND red 150", "say": "Draws a red half circle of radius 150."}]},
        {"type": "learn", "title": "A sun",
         "html": "<p>A sun is a circle with rays.</p>"
                 "<p>Draw the circle with <code>ARC 360 30</code>. The turtle is in the middle, so <code>FILL</code> fills the circle with the fill colour. You learned this in Section 3.</p>"
                 "<p>For the rays, do this 12 times: lift the pen and move out, put the pen down and draw a short line, lift the pen and come back, then turn 30.</p>",
         "image": img("logo-sun.svg", "A sun. ARC 360 30 draws the circle round the turtle, and FILL colours it yellow. Then twelve rays are drawn with PU FD 38 PD FD 18 PU BK 56 RT 30, which moves out 38, draws a ray of 18, comes back to the middle and turns 30."),
         "code": ["SETBG skyblue", "SETPENSIZE 3", "PU SETXY -125 125 PD", "SETPC gold", "SETFC yellow", "ARC 360 30", "FILL", "REPEAT 12 [PU FD 38 PD FD 18 PU BK 56 RT 30]"],
         "after": "<ul><li>Try it. A sun in the top left of the sky.</li><li>Change <code>REPEAT 12</code> to <code>REPEAT 8</code> and <code>RT 30</code> to <code>RT 45</code>. The sun has fewer rays.</li></ul>",
         "cheat": [{"code": "ARC 360 30", "say": "Draws a whole circle round the turtle."}, {"code": "SETFC yellow", "say": "Chooses yellow for the fill. FILL then uses it."}]},
        {"type": "learn", "title": "Put the scene together",
         "html": "<p>A <strong>scene</strong> is a picture made of several parts. Here it is sky, grass, a rainbow and a sun.</p><!--term-->"
                 "<p>The order matters. A part you draw first is at the back. A part you draw later goes on top. These are the <strong>layers</strong> of your picture.</p><!--term-->"
                 "<p>So draw the back first: the sky, then the grass, then the rainbow, and the sun last. The ends of the rainbow sit on top of the grass.</p>"
                 "<p>A line that starts with <code>;</code> is a comment. Logo skips it, so you can use it to write notes.</p>",
         "image": img("logo-scene-layers.svg", "The scene is drawn in four layers, from the back to the front. First the sky colour with SETBG, then the grass, then the rainbow, and last the sun. Each layer is drawn on top of the one before."),
         "code": SCENE,
         "after": "<ul><li>Try it. Press Fast or Instant if the speed is slow.</li><li>Move the sun. Change <code>PU SETXY -125 125 PD</code> to <code>PU SETXY 125 125 PD</code>.</li></ul>",
         "terms": [{"word": "Scene", "say": "A picture made of several parts, such as sky, grass, a rainbow and a sun.", "eg": "SETBG skyblue", "mark": "SETBG"},
                   {"word": "Layer", "say": "Parts you draw first are at the back. Parts you draw later go on top.", "eg": "BAND red 150", "mark": "BAND"}],
         "cheat": [{"code": "; a comment", "say": "A line that starts with ; is a note. Logo skips it."}, {"code": "SETBG skyblue", "say": "Makes the sky. Do it first, because it is the back layer."}],
         "remember": ["<code>ARC 180</code> draws a half circle. Point the turtle left with <code>SETH 270</code> first.", "A thick pen of 12 and bands 12 apart make bands that touch.", "Draw the back of a scene first. Later parts go on top.", "A line that starts with <code>;</code> is a note for people. Logo skips it."]},
        {"type": "quiz", "ask": "What does ARC 180 50 draw?", "options": ["A half circle", "A whole circle", "A line of 180", "A quarter circle"], "answer": 0,
         "explain": "The first number is how far round the circle goes. 180 is half way round."},
        {"type": "quiz", "ask": "Which command points the turtle left, ready for a rainbow arc?", "options": ["SETH 270", "SETH 90", "SETH 180", "SETH 0"], "answer": 0,
         "explain": "Heading 0 is up and 90 is right. So 180 is down and 270 is left."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["SETBG blue", "SETPENSIZE 20", "PU SETXY 0 -60 PD", "SETPC yellow", "SETH 270", "ARC 180 80"],
         "options": ["A thick yellow half circle going up and over", "A yellow whole circle", "A yellow straight line", "A thin blue half circle"], "answer": 0,
         "explain": "SETH 270 points the turtle left, so the half circle goes up and over to the right. The pen is 20 thick and yellow, on a blue background."},
        {"type": "quiz", "ask": "A part that you draw later goes on top of a part that you drew earlier.", "options": ["True", "False"], "answer": 0,
         "explain": "True. That is why you draw the back of a scene first."},
        {"type": "quiz", "ask": "Why is each rainbow band 12 smaller than the one before?", "options": ["The pen is 12 thick, so the bands touch", "A rainbow has 12 colours", "ARC needs a number 12 less", "It makes the colours brighter"], "answer": 0,
         "explain": "A pen of size 12 draws a line 12 wide. Bands that are 12 apart fit side by side with no gap."},
        {"type": "quiz", "ask": "The turtle is inside a closed circle. What does FILL do?", "options": ["Colours the inside with the fill colour", "Draws the outline again", "Moves the turtle to the middle", "Makes the pen thick"], "answer": 0,
         "explain": "FILL colours the shape that the turtle is inside, using the colour from SETFC."},
        {"type": "fill", "ask": "Draw a red half circle that goes up and over.", "code": ["SETPENSIZE 12", "PU SETXY 0 -60 PD", "SETH [[270]]", "SETPC red", "ARC [[180]] 100"], "extra": ["90", "360"],
         "explain": "SETH 270 points the turtle left. ARC 180 draws a half circle."},
        bug({"type": "code", "title": "Spot the bug: the rainbow is upside down",
             "html": "<p>This code should draw a red rainbow that goes up and over. But the half circle goes <strong>down</strong>. Press ▶ Run, then fix the code.</p>",
             "starter": ["SETPENSIZE 12", "PU SETXY 0 -60 PD", "SETH 90", "SETPC red", "ARC 180 100"], "trace": RAINBOW_SET + ["SETPC red", "ARC 180 100"],
             "hint": "The turtle must point left first. Which heading is left?",
             "checks": [VALID, has(r"\bSETH\s+270\b", "Points the turtle left with SETH 270", "Point the turtle left with SETH 270 before the ARC."), shape("Draws a half circle that goes up and over", "Your half circle is not going up and over from the left yet.")],
             "solution": RAINBOW_SET + ["SETPC red", "ARC 180 100"]}),
        turn({"type": "code", "title": "Your turn: a four-band rainbow",
              "html": "<p>The <code>BAND</code> procedure and the pen are ready in the box. Under them, draw <strong>four</strong> bands, from the outside in:</p>"
                      "<ul><li>red, radius 120</li><li>yellow, radius 108</li><li>green, radius 96</li><li>blue, radius 84</li></ul>",
              "starter": BAND + RAINBOW_SET, "trace": BAND + RAINBOW_SET + ["BAND red 120", "BAND yellow 108", "BAND green 96", "BAND blue 84"],
              "hint": "BAND red 120, BAND yellow 108, BAND green 96, BAND blue 84. Each radius is 12 smaller.",
              "checks": [VALID, proc("BAND", "Uses BAND four times", "Call BAND four times, once for each colour.", inputs=2, used=4), colours_min(4, "Uses four colours", "Each band needs its own colour."),
                         shape("Draws a four-band rainbow", "Your rainbow is not the four bands yet. The radii are 120, 108, 96 and 84.")],
              "solution": BAND + RAINBOW_SET + ["BAND red 120", "BAND yellow 108", "BAND green 96", "BAND blue 84"]}),
    ],
}

# ---------------------------------------------------------------- Lesson 7: fractal tree (Challenge)
SPIRAL_REC = ["TO SPIRAL :size", "  IF :size > 100 [STOP]", "  FD :size", "  RT 90", "  SPIRAL :size + 5", "END", "SPIRAL 5"]
TREE = ["TO TREE :size", "  IF :size < 10 [STOP]", "  FD :size", "  LT 25", "  TREE :size * 0.7", "  RT 50", "  TREE :size * 0.7", "  LT 25", "  BK :size", "END", "PU SETXY 0 -150 PD", "TREE 60"]
TREE_WIDE = ["TO TREE :size", "  IF :size < 10 [STOP]", "  FD :size", "  LT 40", "  TREE :size * 0.75", "  RT 80", "  TREE :size * 0.75", "  LT 40", "  BK :size", "END", "PU SETXY 0 -150 PD", "TREE 60"]
TREE_COLOUR = ["TO TREE :size", "  IF :size < 8 [STOP]", "  IFELSE :size < 20 [SETPC green] [SETPC brown]", "  SETPENSIZE :size / 8 + 1", "  FD :size", "  LT 25", "  TREE :size * 0.75", "  RT 50",
               "  TREE :size * 0.75", "  LT 25", "  PU BK :size PD", "END", "PU SETXY 0 -170 PD", "TREE 50"]

L7 = {
    "id": "fractal-tree",
    "title": "Challenge: A Fractal Tree",
    "summary": "A procedure can use itself! Use this to grow a tree where every branch has smaller branches. This is a challenge for older learners.",
    "steps": [
        {"type": "learn", "title": "A procedure that uses itself",
         "html": "<p><strong>Challenge:</strong> this lesson is harder than the others. Take your time, and ask a grown-up or a friend if you get stuck.</p>"
                 "<p>So far, a procedure used <em>other</em> procedures. Now a procedure will use <strong>itself</strong>. This is called <strong>recursion</strong>.</p><!--term-->"
                 "<p>Start small, with a spiral. <code>SPIRAL</code> draws a line, turns, and then runs <code>SPIRAL</code> again with a bigger number.</p>"
                 "<p>It needs a way to finish, or it would go on for ever. <code>IF :size &gt; 100 [STOP]</code> ends the procedure when the size is bigger than 100.</p><!--term-->",
         "image": img("logo-recursion-spiral.svg", "SPIRAL 5 draws a line of 5, turns, and then runs SPIRAL 10. That draws a line of 10, turns, and runs SPIRAL 15, and so on. When the size is bigger than 100, the IF line runs STOP and the chain of procedures ends."),
         "code": SPIRAL_REC,
         "after": "<ul><li>Try it. A square spiral drawn by a procedure that uses itself.</li><li>Change <code>100</code> to <code>60</code>. The spiral stops sooner.</li></ul>",
         "terms": [{"word": "Recursion", "say": "A procedure that uses itself. It runs again with a new number, until something tells it to stop.", "eg": "SPIRAL :size + 5", "mark": "SPIRAL :size + 5"},
                   {"word": "STOP", "say": "Ends the procedure. Put it inside an IF, so that the procedure knows when to finish.", "eg": "IF :size > 100 [STOP]", "mark": "[STOP]"}],
         "cheat": [{"code": "IF :size > 100 [STOP]", "say": "Ends the procedure when the size is bigger than 100."}, {"code": "SPIRAL :size + 5", "say": "The procedure uses itself, with a bigger number."}]},
        {"type": "learn", "title": "Branch and branch",
         "html": "<p>A tree is a branch. At the top of the branch are <strong>two smaller branches</strong>. Each of those has two even smaller branches. And so on!</p>"
                 "<p>So <code>TREE</code> can use <code>TREE</code>: go forward, turn left and draw a smaller tree, turn right and draw another smaller tree, then go back down.</p>"
                 "<p>Each new tree is 0.7 times as long as the one before. When the size is smaller than 10, it stops.</p>"
                 "<p>A shape where every small part looks like the whole thing is called a <strong>fractal</strong>.</p><!--term-->",
         "image": img("logo-tree-branch.svg", "One branch of TREE. The turtle goes forward by the size, turns left 25 and draws a smaller tree, turns right 50 and draws another smaller tree, turns left 25 to face the way it started, and goes back by the size. Each smaller tree is 0.7 times as long, and is drawn the same way."),
         "code": TREE,
         "after": "<ul><li>Try it. A tree with lots of branches.</li><li>Change <code>TREE 60</code> to <code>TREE 40</code>. The tree is smaller.</li></ul>",
         "terms": [{"word": "Fractal", "say": "A shape where every small part looks like the whole thing, like a tree whose branches are little trees.", "eg": "TREE :size * 0.7", "mark": ":size * 0.7"}],
         "cheat": [{"code": "TREE :size * 0.7", "say": "Draws a smaller tree, 0.7 times as long."}]},
        {"type": "learn", "title": "Trunk and leaves",
         "html": "<p>Make the tree look real. Big branches are brown and thick. Small branches are green and thin.</p>"
                 "<p><code>IFELSE :size &lt; 20 [SETPC green] [SETPC brown]</code> picks the colour. <code>SETPENSIZE :size / 8 + 1</code> makes big branches thick.</p>"
                 "<p>When the turtle goes back down, lift the pen first: <code>PU BK :size PD</code>. If the pen is down, the turtle paints over the branch in the colour of the last twig.</p>"
                 + grownup("<p>The line <code>IF :size &lt; 8 [STOP]</code> is called the base case. Every recursive procedure needs one, and every call must move closer to it. Here each tree is smaller than the one before, so the size must get below 8 in the end.</p>"),
         "image": img("logo-tree-colours.svg", "The coloured tree. Branches of size 20 or more are brown and thick. Smaller branches are green and thin. IFELSE picks the colour, SETPENSIZE :size / 8 + 1 picks the thickness, and PU BK :size PD walks back down without painting over the branch."),
         "code": TREE_COLOUR,
         "after": "<ul><li>Try it. Use Fast or Instant, because a tree has many branches.</li><li>Change <code>green</code> to <code>red</code>. Now the tree has red leaves.</li></ul>",
         "cheat": [{"code": "SETPENSIZE :size / 8 + 1", "say": "Big branches are thick, and small branches are thin."}, {"code": "PU BK :size PD", "say": "Goes back down without drawing."}],
         "remember": ["A procedure that uses itself is called <strong>recursion</strong>.", "It needs <code>IF ... [STOP]</code> to know when to finish.", "A tree is a branch with smaller trees on it. That makes it a <strong>fractal</strong>.", "Use <code>:size * 0.7</code> to make each branch shorter."]},
        {"type": "quiz", "ask": "What does STOP do?", "options": ["Ends the procedure", "Waits for one second", "Lifts the pen", "Clears the screen"], "answer": 0,
         "explain": "STOP ends the procedure that is running. Put it inside an IF, so that the procedure stops at the right time."},
        {"type": "quiz", "ask": "What happens if a procedure that uses itself has no STOP?", "options": ["It keeps going until Logo stops it with a message", "It runs just once and then stops by itself without a message", "It draws nothing because Logo will not start the procedure", "It goes back to the start and then stops after ten repeats"], "answer": 0,
         "explain": "Without a STOP it never finishes. Logo stops the program for you and shows a message."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["TO LINES :n", "  IF :n < 1 [STOP]", "  FD 50", "  RT 90", "  LINES :n - 1", "END", "LINES 4"],
         "options": ["A square", "A line of 200", "A triangle", "Nothing at all"], "answer": 0,
         "explain": "LINES 4 draws one side and turns. Then it runs LINES 3, LINES 2 and LINES 1, so 4 sides in all. LINES 0 stops. Four sides of 50 with turns of 90 make a square."},
        {"type": "quiz", "ask": "In TREE :size * 0.7, the new branch is shorter than the one before.", "options": ["True", "False"], "answer": 0,
         "explain": "True. 0.7 times a number is smaller than the number, so each branch is shorter."},
        {"type": "quiz", "ask": "Why does TREE stop with IF :size < 10 [STOP]?", "options": ["The branches get smaller until they are shorter than 10", "The turtle stops after it has drawn ten branches on the tree", "The branches grow longer until one of them is longer than 10", "The turtle reaches the edge of the screen after 10 branches"], "answer": 0,
         "explain": "Each tree is 0.7 times the one before. The size gets smaller and smaller until it is below 10, and then STOP ends the procedure."},
        {"type": "fill", "ask": "Finish the tree.", "code": ["TO TREE :size", "  IF :size [[<]] 10 [STOP]", "  FD :size", "  LT 25", "  TREE :size * [[0.7]]", "  RT 50", "  TREE :size * 0.7", "  LT 25", "  BK :size", "END", "PU SETXY 0 -150 PD", "TREE 60"], "extra": [">", "7"],
         "explain": "The tree stops when the size is smaller than 10, and each new tree is 0.7 times as long."},
        bug({"type": "code", "title": "Spot the bug: no tree",
             "html": "<p>This code should draw a tree, but the screen stays empty. Press ▶ Run, then fix the code.</p>",
             "starter": ["TO TREE :size", "  IF :size > 10 [STOP]"] + TREE[2:], "trace": TREE,
             "hint": "Is 60 bigger than 10? Yes, so TREE stops straight away. The question should be: is the size smaller than 10?",
             "checks": [VALID, has(r"\bIF\s+:size\s*<\s*\d+\s*\[\s*STOP\s*\]", "Stops when the size is smaller than a number", "The IF line should be IF :size < 10 [STOP]."), lines_min(20, "Draws the tree", "The tree should have lots of branches."), shape("Draws the tree", "Your drawing is not the tree yet.")],
             "solution": TREE}),
        turn({"type": "code", "title": "Your turn: a wider tree",
              "html": "<p>The tree is in the box. Make the branches <strong>spread wider</strong> and <strong>shorter</strong>:</p>"
                      "<ul><li>Change the turns to <strong>40</strong>: <code>LT 40</code>, <code>RT 80</code>, <code>LT 40</code>.</li><li>Change each <code>0.7</code> to <strong>0.75</strong>.</li></ul>",
              "starter": TREE, "trace": TREE_WIDE,
              "hint": "Change LT 25 to LT 40 (two times), RT 50 to RT 80, and both 0.7 to 0.75.",
              "checks": [VALID, has(r"\bLT\s+40\b", "Turns left 40", "Use LT 40 in both places.", 2), has(r"\bRT\s+80\b", "Turns right 80", "Use RT 80 for the turn between the two branches."),
                         has(r"\*\s*0\.75", "Uses 0.75", "Use :size * 0.75 for both new branches.", 2), shape("Draws the wider tree", "Your tree is not the wider tree yet.")],
              "solution": TREE_WIDE}),
    ],
}

# ---------------------------------------------------------------- Lesson 8: quiz and final project
SPARKLE = ["TO SPARKLE :size", "  REPEAT 5 [FD :size RT 144]", "END"]
GALLERY1 = SPARKLE + ["SETBG black", "SETPENSIZE 2", "SETPC gold", "REPEAT 12 [SPARKLE 60 RT 30]", "SETPC cyan", "REPEAT 12 [SPARKLE 30 RT 30]"]
GALLERY2 = ["TO PETAL :size", "  REPEAT 2 [REPEAT 45 [FD :size RT 2] RT 90]", "END", "TO FLOWER :size :colour", "  SETPC :colour", "  REPEAT 8 [PETAL :size RT 45]", "END",
            "SETBG lightblue", "SETPENSIZE 2", "PU SETXY -100 40 PD", "FLOWER 2 red", "PU SETXY 80 -60 PD", "FLOWER 1.2 magenta"]

L8 = {
    "id": "section-8-quiz-and-project",
    "title": "Section 8 Quiz and Art Gallery Project",
    "certificate": True,
    "summary": "Check what you know about stars, flowers, spirals, rings, symmetry and recursion. Then make your own picture for the Art Gallery.",
    "steps": [
        {"type": "learn", "title": "Section 8 review",
         "html": "<p>Time to check what you have learned in Section 8.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the final project in two parts: the Art Gallery.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "In RT 360 * 2 / 5, what does the 2 mean?", "options": ["The turtle goes round the middle 2 times", "The star that is drawn has only 2 points", "Each line of the star is drawn over 2 times", "The turtle draws 2 separate stars"], "answer": 0,
         "explain": "The star rule is 360 * rounds / points. The 2 is the number of rounds."},
        {"type": "quiz", "ask": "What does ARC 360 30 draw?", "options": ["A whole circle with the turtle in the middle", "A circle with a radius of 360 around the turtle", "An arc of 30 degrees with the turtle in the middle", "A whole circle that starts and ends at the turtle"], "answer": 0,
         "explain": "360 is all the way round, and 30 is the radius. The turtle stays in the middle."},
        {"type": "quiz", "predict": True, "ask": PREDICT, "code": ["TO TILE", "  REPEAT 4 [FD 40 RT 90]", "END", "REPEAT 8 [TILE RT 45]"],
         "options": ["A ring of 8 squares", "A big octagon", "8 squares in a row", "One square"], "answer": 0,
         "explain": "TILE draws a square. It is used 8 times, and the turtle turns 45 after each one. 8 turns of 45 make a ring."},
        {"type": "quiz", "ask": "Which command points the turtle left, ready for a rainbow arc?", "options": ["SETH 270", "SETH 90", "SETH 180", "SETH 0"], "answer": 0,
         "explain": "Heading 270 points left."},
        {"type": "quiz", "ask": "A procedure that uses itself needs a STOP line.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Without STOP the procedure would never finish."},
        {"type": "quiz", "ask": "A ring has 20 copies. What is the turn between the copies?", "options": ["18 degrees", "20 degrees", "360 degrees", "72 degrees"], "answer": 0,
         "explain": "The turn rule: 360 / 20 = 18."},
        {"type": "fill", "ask": "Draw a seven-point star that goes round the middle 3 times.", "code": ["REPEAT [[7]] [FD 60 RT 360 * [[3]] / 7]"], "extra": ["2", "5"],
         "explain": "7 points means 7 lines. The star rule is 360 * rounds / points, and here the rounds are 3."},
        {"type": "fill", "ask": "Draw a ring of 12 squares.", "code": ["REPEAT [[12]] [REPEAT 4 [FD 50 RT 90] RT [[30]]]"], "extra": ["15", "20"],
         "explain": "12 copies, and 360 / 12 = 30 degrees between them."},
        {"type": "learn", "title": "The project plan",
         "html": "<p>You will make your own art for the <strong>Art Gallery</strong>.</p>"
                 "<ol><li><strong>Part 1:</strong> follow the plan to make a glittering star wheel with a procedure that has an input.</li>"
                 "<li><strong>Part 2:</strong> make a picture of your own. Use REPEAT, a procedure with an input, and at least two colours.</li></ol>"
                 "<p>When you are happy with your picture, press <strong>Save picture</strong> under the drawing to keep it as an image. Then show it to your family and friends!</p>",
         "image": img("logo-gallery.svg", "The Art Gallery project: three framed pictures on a wall, a star wheel, a flower and a spiral, and a space for your picture. Your picture goes in the gallery too. It needs REPEAT, a procedure with an input, and at least two colours.")},
        turn({"type": "code", "title": "Project part 1: a glittering star wheel", "project": True,
              "html": "<p>The helper <code>SPARKLE</code> is ready in the box. It draws one five-point star. Its input is the size.</p>"
                      "<p>Write your code <strong>under</strong> the helper:</p>"
                      "<ol><li>Set a black background with <code>SETBG black</code>, and a pen of size 2.</li><li>Make the pen gold with <code>SETPC gold</code>.</li>"
                      "<li>Draw a ring of <strong>12</strong> big stars: <code>REPEAT 12 [SPARKLE 60 RT 30]</code>.</li><li>Make the pen cyan, and draw a ring of <strong>12</strong> small stars of size <strong>30</strong>.</li></ol>",
              "starter": SPARKLE, "trace": GALLERY1,
              "hint": "SETBG black, SETPENSIZE 2, SETPC gold, REPEAT 12 [SPARKLE 60 RT 30], SETPC cyan, REPEAT 12 [SPARKLE 30 RT 30].",
              "checks": [VALID, bg("Sets a black background", "Use SETBG black to make the dark screen."), proc("SPARKLE", "Uses SPARKLE in two rings", "Call SPARKLE inside two REPEAT loops: 12 big stars and 12 small stars.", inputs=1, used=24),
                         colours_min(2, "Uses two colours", "Use SETPC gold for the big stars and SETPC cyan for the small stars."), shape("Draws the star wheel", "Your drawing is not the star wheel yet. The big stars are size 60 and the small stars are size 30. Both rings turn 30 each time.")],
              "solution": GALLERY1}),
        {"type": "code", "title": "Project part 2: your own gallery picture", "project": True,
         "html": "<p>Now it is your turn to be the artist. Make a picture of your own. It must have:</p>"
                 "<ul><li>a <code>REPEAT</code></li><li>a procedure with an <strong>input</strong>, like <code>TO FLOWER :size</code>, that you use in your drawing</li>"
                 "<li>at least <strong>two colours</strong></li><li>at least 30 lines</li></ul>"
                 "<p><strong>Ideas:</strong> a garden of flowers, a sky full of stars, a rainbow over a field, a snowy night, a tree, a spiral shell. Use anything you learned in this course.</p>"
                 "<p>When you are happy, press <strong>Save picture</strong> to keep it.</p>",
         "starter": [""], "outline": "off",
         "hint": "Start small. Write a procedure like TO PETAL :size with a REPEAT inside it. Use it with SETPC and a REPEAT in the main program. Look back at the lessons if you need an idea.",
         "checks": [VALID, has(r"\bREPEAT\b", "Uses REPEAT", "Use REPEAT somewhere in your picture."),
                    has(r"^\s*TO\s+\w+\s+:\w+", "Has a procedure with an input", "Write a procedure with an input on its first line, like TO FLOWER :size.", None, "im"),
                    colours_min(2, "Uses at least two colours", "Use SETPC at least two times with different colours."), lines_min(30, "Draws at least 30 lines", "Draw more! Use REPEAT to draw lots of lines.")],
         "solution": GALLERY2},
    ],
}

SECTION_LESSONS = [L1, L2, L3, L4, L5, L6, L7, L8]

(ROOT / "section-8.json").write_text(json.dumps({"lessons": SECTION_LESSONS}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

course = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
for sec in course["sections"]:
    if sec["number"] == 8:
        sec["file"] = "section-8.json"
(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
