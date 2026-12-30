# Source of content/logo-course/section-6.json. Edit the JSON directly for small changes.
"""Writes content/logo-course/section-6.json (Logo Course, Section 6: Moving Around the Screen). Also sets "file" on section 6 in course.json.
The dotted outline is OFF by default ("outline": "off") on every task with a trace; the Show outline button turns it on.
Tasks with no lines to draw (a LABEL or background task) have no trace, so they have no outline button."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course"


def img(name, alt):
    return {"src": f"logo-course/{name}", "alt": alt, "width": 640, "height": 480}


VALID = {"type": "valid", "label": "Runs with no mistakes", "fail": "Logo found a mistake. Read the yellow Fix this box under the drawing."}


def shape(label="Draws the picture you were asked for", fail="Your drawing is not the same as the picture yet. Check your numbers. You can press Show outline to see the target."):
    return {"type": "shape", "label": label, "fail": fail}


def has(pattern, label, fail, n=None):
    c = {"type": "code_has", "pattern": pattern, "label": label, "fail": fail}
    if n:
        c["min"] = n
    return c


def lacks(pattern, label, fail):
    return {"type": "code_lacks", "pattern": pattern, "label": label, "fail": fail}


def proc(name, label, fail, inputs=None, used=None):
    c = {"type": "proc", "name": name, "label": label, "fail": fail}
    if inputs is not None:
        c["inputs"] = inputs
    if used:
        c["used"] = used
    return c


def ends(x, y, label, fail, heading=None):
    c = {"type": "ends_at", "x": x, "y": y, "label": label, "fail": fail}
    if heading is not None:
        c["heading"] = heading
    return c


def says(text, label, fail):
    return {"type": "label", "text": text, "label": label, "fail": fail}


def bg(label="Sets a background colour", fail="Use SETBG to set the colour of the background."):
    return {"type": "bg", "label": label, "fail": fail}


def colour(name, label, fail):
    return {"type": "colours", "colour": name, "label": label, "fail": fail}


def grownup(text):
    return f'<aside class="lc-grownup"><p class="lc-grownup-title">Grown-up corner</p>{text}</aside>'


def task(step):
    """A code task with a dotted target: the outline starts hidden (Section 5 on)."""
    step["outline"] = "off"
    return step


PEN = r"\b(SETPC|SETPENCOLOR|SETPENCOLOUR|SETCOLOR|SETCOLOUR)\b"
BLACK_PEN = r"\b(SETPC|SETPENCOLOR|SETPENCOLOUR|SETCOLOR|SETCOLOUR)\s+(black|0)\b"

# ---------------------------------------------------------------- Lesson 1: coordinates
AXES = ["FD 150", "BK 300", "FD 150", "RT 90", "FD 150", "BK 300", "FD 150"]
TO_100_50 = ["RT 90", "FD 100", "LT 90", "FD 50"]
TO_MINUS80_60 = ["LT 90", "FD 80", "RT 90", "FD 60"]

L1 = {
    "id": "coordinates",
    "title": "Coordinates: x and y",
    "summary": "Every place on the screen has two numbers, x and y. Find out how they work and where the middle is.",
    "steps": [
        {"type": "learn", "title": "The screen is a map",
         "html": "<p>The drawing screen is like a <strong>map</strong>. Every place on it has a name made of two numbers.</p>"
                 "<p>The two numbers are called <strong>coordinates</strong>.</p><!--term-->"
                 "<p>The first number is <strong>x</strong>. It tells you how far <em>across</em> the place is.</p><!--term-->"
                 "<p>The second number is <strong>y</strong>. It tells you how far <em>up or down</em> the place is.</p><!--term-->"
                 "<p>Press <strong>Show grid</strong> under the drawing to see the numbers on the screen.</p>",
         "image": img("logo-coordinate-grid.svg", "The drawing screen shown as a map with a grid. The middle is 0 0. The x number says how far across and the y number says how far up or down. The place 100 50 is 100 across and 50 up."),
         "code": AXES,
         "after": "<ul><li>Try it. Two lines cross in the middle of the screen.</li><li>Press <strong>Show grid</strong>. The two lines lie on the darker grid lines, where x is 0 and where y is 0.</li></ul>",
         "terms": [{"word": "Coordinates", "say": "Two numbers that name a place on the screen: x, then y.", "eg": "100 50", "mark": "100 50"},
                   {"word": "x", "say": "How far across a place is.", "eg": "100 50", "mark": "100"},
                   {"word": "y", "say": "How far up or down a place is.", "eg": "100 50", "mark": "50"}],
         "cheat": [{"code": "x y", "say": "A place has two numbers: x (across), then y (up or down)."}]},
        {"type": "learn", "title": "The middle, plus and minus",
         "html": "<p>The turtle starts in the middle of the screen. The middle is the place <code>0 0</code>.</p><!--term-->"
                 "<p>Going <strong>right</strong> makes x plus. Going <strong>left</strong> makes x <strong>minus</strong>, like <code>-50</code>.</p>"
                 "<p>Going <strong>up</strong> makes y plus. Going <strong>down</strong> makes y <strong>minus</strong>.</p>"
                 + grownup("<p>This is the same grid that you meet in maths when you draw graphs. Coordinates are always written x first, then y. "
                           "Logo's headings are different: they start at up and turn clockwise, like a compass.</p>"),
         "image": img("logo-plus-minus.svg", "The four quarters of the screen. Right of the middle x is plus and left is minus. Above the middle y is plus and below is minus. The places 75 75, -75 75, -75 -75 and 75 -75 are shown."),
         "code": TO_100_50,
         "after": "<ul><li>Try it. The turtle goes right 100, then up 50.</li><li>It stops at the place <code>100 50</code>. Press <strong>Show grid</strong> to check.</li></ul>",
         "terms": [{"word": "Origin", "say": "The middle of the screen. Its place is 0 0.", "eg": "0 0", "mark": "0 0"}],
         "cheat": [{"code": "0 0", "say": "The middle of the screen, where the turtle starts."}],
         "remember": ["A place has two numbers: <strong>x</strong> (across), then <strong>y</strong> (up or down).", "The middle of the screen is <code>0 0</code>.",
                      "Right and up are <strong>plus</strong>. Left and down are <strong>minus</strong>."]},
        {"type": "quiz", "ask": "In the place 80 -30, which number is x?", "options": ["80", "-30", "Both of the numbers", "Neither of the numbers"], "answer": 0,
         "explain": "x always comes first. It tells you how far across the place is."},
        {"type": "quiz", "ask": "Which place is the middle of the screen?", "options": ["0 0", "100 100", "0 100", "50 50"], "answer": 0,
         "explain": "In the middle, the turtle is 0 across and 0 up. The place is 0 0."},
        {"type": "quiz", "predict": True, "ask": "Predict where the turtle ends up. Choose your answer, then run it to check.", "code": ["LT 90", "FD 60", "RT 90", "FD 80"],
         "options": ["Left 60 and up 80", "Right 60 and up 80", "Left 80 and up 60", "Right 80 and down 60"], "answer": 0,
         "explain": "LT 90 turns the turtle to face left, so FD 60 goes left. RT 90 turns it to face up, so FD 80 goes up. It ends at -60 80."},
        {"type": "quiz", "ask": "A minus x number puts the turtle on the left side of the middle.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Minus x means left of the middle. Plus x means right of the middle."},
        {"type": "quiz", "ask": "Which place is below the middle and to the right?", "options": ["50 -50", "-50 50", "-50 -50", "50 50"], "answer": 0,
         "explain": "Right means x is plus. Down means y is minus. So the place is 50 -50."},
        {"type": "fill", "ask": "Walk to the place 60 40. Go right first, then up.", "code": ["RT 90", "FD [[60]]", "LT 90", "FD [[40]]"], "extra": ["90", "50"],
         "explain": "x is 60, so go across 60 first. y is 40, so go up 40."},
        task({"type": "code", "title": "Spot the bug: the wrong way round",
              "html": "<p>This code should walk the turtle to the place <code>100 50</code>: across 100, then up 50. But the turtle ends up in the wrong place. Press ▶ Run, then fix the code.</p>",
              "starter": ["RT 90", "FD 50", "LT 90", "FD 100"], "trace": TO_100_50,
              "hint": "x is the first number, and it is how far across. Swap the 50 and the 100.",
              "checks": [VALID, ends(100, 50, "Ends at the place 100 50", "The turtle should end at x 100, y 50. x is across and y is up."), shape("Draws the path to 100 50", "Your drawing is not the same as the target yet. Go across 100, then up 50.")],
              "solution": TO_100_50}),
        task({"type": "code", "title": "Your turn: walk to -80 60",
              "html": "<p>Walk the turtle to the place <code>-80 60</code>.</p><p>x is minus, so go <strong>left</strong> 80. y is plus, so go <strong>up</strong> 60. Use <code>LT</code>, <code>RT</code> and <code>FD</code>.</p>",
              "starter": [""], "trace": TO_MINUS80_60,
              "hint": "LT 90 makes the turtle face left, then FD 80. Then RT 90 makes it face up, then FD 60.",
              "checks": [VALID, ends(-80, 60, "Ends at the place -80 60", "The turtle should end at x -80, y 60. Left is minus x, and up is plus y.")],
              "solution": TO_MINUS80_60}),
    ],
}

# ---------------------------------------------------------------- Lesson 2: SETXY, SETX, SETY
TWO_LINES = ["PU", "SETXY -80 60", "PD", "SETXY -80 -60", "PU", "SETXY 80 60", "PD", "SETXY 80 -60"]
DIAMOND = ["PU", "SETXY 0 100", "PD", "SETXY 60 0", "SETXY 0 -100", "SETXY -60 0", "SETXY 0 100"]

L2 = {
    "id": "setxy",
    "title": "SETXY, SETX and SETY",
    "summary": "Send the turtle straight to any place with SETXY. Jump without drawing, and move across or up with SETX and SETY.",
    "steps": [
        {"type": "learn", "title": "Jump to a place",
         "html": "<p>You can send the turtle to any place with <strong>one</strong> command.</p>"
                 "<p><code>SETXY</code> needs two numbers: x first, then y.</p><!--term-->"
                 "<p>The turtle goes <strong>straight</strong> to the place. The pen is down, so it draws a line on the way.</p>",
         "image": img("logo-setxy-jump.svg", "Reaching the place 100 50 with FD and turns takes four commands: RT 90, FD 100, LT 90 and FD 50. SETXY 100 50 takes one command and goes straight to the place."),
         "code": ["SETXY 100 50"],
         "after": "<ul><li>Try it. The turtle draws a straight line to <code>100 50</code>.</li><li>Press <strong>Show grid</strong>. Change the numbers and run it again.</li></ul>",
         "terms": [{"word": "SETXY", "say": "Sends the turtle straight to a place. Give x, then y.", "eg": "SETXY 100 50", "mark": "SETXY"}],
         "cheat": [{"code": "SETXY 100 50", "say": "Goes straight to the place x 100, y 50. It draws a line if the pen is down."}]},
        {"type": "learn", "title": "Join the dots",
         "html": "<p>Each <code>SETXY</code> draws a line from where the turtle is to the new place.</p>"
                 "<p>Three <code>SETXY</code> commands join three dots. They make a triangle.</p>"
                 "<p>The last one goes back to <code>0 0</code>, where the turtle began.</p>",
         "image": img("logo-setxy-dots.svg", "Three SETXY commands join three dots: SETXY 100 0, SETXY 50 100 and SETXY 0 0. The turtle draws a line from each dot to the next and makes a triangle."),
         "code": ["SETXY 100 0", "SETXY 50 100", "SETXY 0 0"],
         "after": "<ul><li>Try it. The turtle draws a triangle.</li><li>Change <code>50 100</code> to <code>50 50</code>. The triangle gets flatter.</li></ul>"},
        {"type": "learn", "title": "Jump without drawing",
         "html": "<p>Sometimes you want to move <strong>without</strong> drawing.</p>"
                 "<p>Lift the pen with <code>PU</code>. Jump with <code>SETXY</code>. Then put the pen down with <code>PD</code>.</p>",
         "image": img("logo-setxy-pen-up.svg", "Code that uses PU before each SETXY jump and PD before each line. Two separate vertical lines are drawn, and the jump between them is a dashed line that shows no line is drawn."),
         "code": TWO_LINES,
         "after": "<ul><li>Try it. The turtle draws two lines. It does not draw between them.</li><li>Take out the second <code>PU</code>. What happens?</li></ul>",
         "cheat": [{"code": "PU SETXY -80 60 PD", "say": "Lift the pen, jump to a place, then put the pen down."}]},
        {"type": "learn", "title": "SETX and SETY",
         "html": "<p>Sometimes only one number needs to change.</p>"
                 "<p><code>SETX</code> changes only x. The turtle moves <strong>across</strong>, and y stays the same.</p><!--term-->"
                 "<p><code>SETY</code> changes only y. The turtle moves <strong>up or down</strong>, and x stays the same.</p><!--term-->",
         "image": img("logo-setx-sety.svg", "SETX 100 moves the turtle across to x 100 and y stays 0. Then SETY 60 moves it up to y 60 and x stays 100."),
         "code": ["SETX 100", "SETY 60", "SETX 0", "SETY 0"],
         "after": "<ul><li>Try it. The turtle draws a rectangle.</li><li>Each command moves in only one direction, so every line goes straight across or straight up.</li></ul>",
         "terms": [{"word": "SETX", "say": "Moves the turtle across to a new x. y stays the same.", "eg": "SETX 100", "mark": "SETX"},
                   {"word": "SETY", "say": "Moves the turtle up or down to a new y. x stays the same.", "eg": "SETY 60", "mark": "SETY"}],
         "cheat": [{"code": "SETX 100", "say": "Moves across to x 100. y stays the same."}, {"code": "SETY 60", "say": "Moves up to y 60. x stays the same."}]},
        {"type": "learn", "title": "SETXY does not turn the turtle",
         "html": "<p><code>SETXY</code> moves the turtle, but it does <strong>not</strong> turn it.</p>"
                 "<p>The turtle still faces the same way. So <code>FD</code> goes the way the turtle <em>faces</em>, not towards the last place.</p>",
         "image": img("logo-setxy-no-turn.svg", "After SETXY 100 0 the turtle is at x 100 but it still faces up, so FD 50 goes up to 100 50."),
         "code": ["SETXY 100 0", "FD 50"],
         "after": "<ul><li>Try it. The turtle goes to <code>100 0</code>. Then <code>FD 50</code> goes up.</li><li>The turtle was still facing up. In the next lesson you will learn to point the turtle with <code>SETH</code>.</li></ul>",
         "remember": ["<code>SETXY x y</code> sends the turtle straight to a place.", "Use <code>PU</code> and <code>PD</code> to jump without drawing.",
                      "<code>SETX</code> changes only x. <code>SETY</code> changes only y.", "SETXY moves the turtle, but it <strong>does not turn</strong> it."]},
        {"type": "quiz", "ask": "Which command sends the turtle to x 60 and y 90?", "options": ["SETXY 60 90", "SETXY 90 60", "FD 60 90", "SETX 60 90"], "answer": 0,
         "explain": "SETXY needs x first, then y: 60 across and 90 up."},
        {"type": "quiz", "ask": "Where does SETXY -50 80 send the turtle?", "options": ["Left 50 and up 80", "Right 50 and up 80", "Left 80 and up 50", "Right 80 and down 50"], "answer": 0,
         "explain": "x is -50, so the place is 50 to the left. y is 80, so the place is 80 up."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["PU", "SETXY -60 40", "PD", "SETXY 60 40", "SETXY 0 -60", "SETXY -60 40"],
         "options": ["A triangle", "Three dots", "A square", "One straight line"], "answer": 0,
         "explain": "The turtle jumps to the first corner without drawing. Then three lines join the corners, and the last one goes back to the start."},
        {"type": "quiz", "ask": "SETX 70 changes y as well as x.", "options": ["True", "False"], "answer": 1,
         "explain": "False. SETX changes only x. y stays the same."},
        {"type": "quiz", "ask": "What does SETXY do after PU?", "options": ["It jumps to the place and draws nothing", "It draws a line to the place", "It turns the turtle round", "It stays where it is"], "answer": 0,
         "explain": "With the pen up, the turtle moves but leaves no line."},
        {"type": "quiz", "ask": "After SETXY 100 0, which way is the turtle facing?", "options": ["The same way as before", "Right, towards the place", "Left, back to the middle", "Down"], "answer": 0,
         "explain": "SETXY moves the turtle but does not turn it."},
        {"type": "fill", "ask": "Draw a rectangle that is 100 across and 60 up.", "code": ["SETX 100", "SETY [[60]]", "[[SETX]] 0", "SETY 0"], "extra": ["SETXY", "40"],
         "explain": "SETY 60 goes up. SETX 0 goes back across. SETY 0 comes down to the start."},
        task({"type": "code", "title": "Spot the bug: lines in between",
              "html": "<p>This code should draw two upright lines, one on the left and one on the right. But Logo also draws lines between them. Press ▶ Run, then fix the code.</p>",
              "starter": ["SETXY -80 60", "SETXY -80 -60", "SETXY 80 60", "SETXY 80 -60"], "trace": TWO_LINES,
              "hint": "Lift the pen with PU before each jump, and put it down with PD before each line. You need PU two times.",
              "checks": [VALID, has(r"\b(PU|PENUP)\b", "Lifts the pen to jump", "Write PU before each jump, so no line is drawn.", 2), shape("Draws two separate lines", "Your drawing is not two separate upright lines yet.")],
              "solution": TWO_LINES}),
        task({"type": "code", "title": "Your turn: a diamond",
              "html": "<p>Draw a diamond with <code>SETXY</code>. Its corners are <code>0 100</code>, <code>60 0</code>, <code>0 -100</code> and <code>-60 0</code>.</p>"
                      "<p>Lift the pen and jump to the first corner. Put the pen down. Then join the corners, and finish back at the first corner.</p>",
              "starter": [""], "trace": DIAMOND,
              "hint": "PU, SETXY 0 100, PD. Then SETXY to each other corner, and back to 0 100.",
              "checks": [VALID, has(r"\bSETXY\b", "Uses SETXY to go from corner to corner", "Use SETXY to go from corner to corner.", 4), shape("Draws a diamond", "Your drawing is not the same as the diamond. The corners are 0 100, 60 0, 0 -100 and -60 0.")],
              "solution": DIAMOND}),
    ],
}

# ---------------------------------------------------------------- Lesson 3: SETHEADING
SQUARE_SETH = ["SETH 90", "FD 80", "SETH 180", "FD 80", "SETH 270", "FD 80", "SETH 0", "FD 80"]
EIGHT = [f"SETH {h} FD 80 BK 80" for h in range(0, 360, 45)]
PLUS = ["SETH 0", "FD 60", "BK 60", "SETH 90", "FD 60", "BK 60", "SETH 180", "FD 60", "BK 60", "SETH 270", "FD 60", "BK 60"]

L3 = {
    "id": "setheading",
    "title": "SETHEADING: Point the Turtle",
    "summary": "Point the turtle in any direction with SETH, and see how it is different from turning with RT and LT.",
    "steps": [
        {"type": "learn", "title": "Point the turtle",
         "html": "<p>You know that the turtle's <strong>heading</strong> is the way it faces.</p>"
                 "<p><code>SETH</code> points the turtle at a heading. Give it a number of degrees.</p><!--term-->"
                 "<p><code>SETH 0</code> points up. <code>SETH 90</code> points right. <code>SETH 180</code> points down. <code>SETH 270</code> points left.</p>"
                 "<p>This code draws a square without using <code>RT</code> or <code>LT</code>.</p>",
         "image": img("logo-setheading-compass.svg", "SETH points the turtle a new way. SETH 0 points up, SETH 90 points right, SETH 180 points down and SETH 270 points left."),
         "code": SQUARE_SETH,
         "after": "<ul><li>Try it. The turtle draws a square.</li><li>Watch the turtle. Each <code>SETH</code> makes it point a new way.</li></ul>",
         "terms": [{"word": "SETHEADING", "say": "Points the turtle at a heading, in degrees. You can write SETH for short.", "eg": "SETH 90", "mark": "SETH"}],
         "cheat": [{"code": "SETH 90", "say": "Points the turtle right. 0 is up, 90 is right, 180 is down and 270 is left."}]},
        {"type": "learn", "title": "RT adds, SETH sets",
         "html": "<p><code>RT 90</code> turns the turtle <strong>90 more</strong> than the way it faces now.</p>"
                 "<p><code>SETH 90</code> points the turtle at <strong>90</strong>, whatever way it faced before.</p>"
                 + grownup("<p>In maths, angles often start at the right and turn the other way. Logo's headings start at <strong>up</strong> and turn <strong>clockwise</strong>, like a compass or the hand of a clock. "
                           "A heading of 360 is the same as 0.</p>"),
         "image": img("logo-rt-vs-seth.svg", "RT 90 turns the turtle 90 degrees more, so a turtle facing 90 now faces 180. SETH 90 points the turtle to 90 whatever way it faced before, so a turtle facing 180 now faces 90."),
         "code": ["RT 90", "FD 50", "RT 90", "FD 50", "SETH 90", "FD 50"],
         "after": "<ul><li>Try it. The turtle goes right, then down.</li><li>Then <code>SETH 90</code> points it right again. It does not matter that it was facing down.</li></ul>"},
        {"type": "learn", "title": "Eight directions",
         "html": "<p>You can use any number from 0 to 360, not only 90, 180 and 270.</p>"
                 "<p>Here are the eight main directions. A new one comes every <strong>45</strong> degrees.</p>",
         "image": img("logo-eight-directions.svg", "Eight directions the turtle can face, one every 45 degrees: 0, 45, 90, 135, 180, 225, 270 and 315."),
         "code": EIGHT,
         "after": "<ul><li>Try it. The turtle draws eight spokes, like a sun.</li><li>Each spoke goes out and comes back, so the turtle ends in the middle.</li></ul>",
         "remember": ["<code>SETH</code> points the turtle at a heading: 0 is up, 90 is right, 180 is down and 270 is left.",
                      "<code>RT</code> and <code>LT</code> turn <strong>from</strong> where the turtle is. <code>SETH</code> points to a <strong>number</strong>.",
                      "Use any number. <code>SETH 45</code> points halfway between up and right."]},
        {"type": "quiz", "ask": "Which command points the turtle to the right?", "options": ["SETH 90", "SETH 0", "SETH 180", "SETH 270"], "answer": 0,
         "explain": "90 degrees is a quarter turn from up, so the turtle faces right."},
        {"type": "quiz", "ask": "The turtle faces down. What does SETH 0 do?", "options": ["Points it up", "Keeps it facing down", "Turns it right", "Turns it left"], "answer": 0,
         "explain": "SETH 0 always points the turtle up, whatever way it faced before."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["SETH 90", "FD 60", "SETH 180", "FD 60", "SETH 270", "FD 60"],
         "options": ["Three sides of a square", "A whole square", "A triangle", "One straight line"], "answer": 0,
         "explain": "The turtle goes right, down and left. That is three sides, so the square is not finished."},
        {"type": "quiz", "ask": "RT 90 and SETH 90 always do the same thing.", "options": ["True", "False"], "answer": 1,
         "explain": "False. RT 90 turns 90 more than now. SETH 90 points at 90. They match only when the turtle faces up."},
        {"type": "quiz", "ask": "Which number makes the turtle face left?", "options": ["270", "90", "180", "0"], "answer": 0,
         "explain": "270 degrees is three quarter turns from up. The turtle faces left."},
        {"type": "fill", "ask": "Draw a line to the right, then a line down.", "code": ["SETH [[90]]", "FD 80", "SETH [[180]]", "FD 80"], "extra": ["0", "270"],
         "explain": "90 points right and 180 points down."},
        task({"type": "code", "title": "Spot the bug: one side goes the wrong way",
              "html": "<p>This code should draw a square, but it does not. One of the <code>SETH</code> numbers is wrong. Press ▶ Run, then fix the code.</p>",
              "starter": ["SETH 90", "FD 80", "SETH 180", "FD 80", "SETH 180", "FD 80", "SETH 0", "FD 80"], "trace": SQUARE_SETH,
              "hint": "The third side should go left. Which number makes the turtle face left?",
              "checks": [VALID, shape("Draws a square", "Your drawing is not a square yet. Check each SETH number.")],
              "solution": SQUARE_SETH}),
        task({"type": "code", "title": "Your turn: a plus sign",
              "html": "<p>Draw a plus sign (+) with four arms. Each arm is <strong>60</strong> long and starts in the middle.</p>"
                      "<p>For each arm, point the turtle with <code>SETH</code>. Go out with <code>FD 60</code>, then come back with <code>BK 60</code>.</p>",
              "starter": [""], "trace": PLUS,
              "hint": "SETH 0, FD 60, BK 60. Then do the same with SETH 90, SETH 180 and SETH 270.",
              "checks": [VALID, has(r"\b(SETH|SETHEADING)\b", "Uses SETH for each arm", "Use SETH to point the turtle at each arm.", 4), shape("Draws a plus sign", "Your drawing is not a plus sign yet. There are four arms of 60, one in each direction.")],
              "solution": PLUS}),
    ],
}

# ---------------------------------------------------------------- Lesson 4: LABEL
TRI_ABC = ["PU", "SETXY -80 -60", "PD", "LABEL [A]", "SETXY 80 -60", "LABEL [B]", "SETXY 0 80", "LABEL [C]", "SETXY -80 -60"]
TRI_LINES = ["PU", "SETXY -80 -60", "PD", "SETXY 80 -60", "SETXY 0 80", "SETXY -80 -60"]

L4 = {
    "id": "label",
    "title": "LABEL: Write on the Screen",
    "summary": "Write words and numbers on your drawing with LABEL, and put them in the right place.",
    "steps": [
        {"type": "learn", "title": "Write words",
         "html": "<p>The turtle can write words on the drawing.</p>"
                 "<p><code>LABEL</code> writes the words that come after it.</p><!--term-->"
                 "<p>Put the words inside <strong>square brackets</strong>.</p>",
         "image": img("logo-label-parts.svg", "LABEL [Hello] has three parts. LABEL writes words, the square brackets hold the words, and Hello is the words. The word Hello appears on the screen where the turtle is."),
         "code": ["LABEL [Hello]"],
         "after": "<ul><li>Try it. The word Hello appears on the screen.</li><li>Change <code>Hello</code> to your name and run it again.</li></ul>",
         "terms": [{"word": "LABEL", "say": "Writes words on the drawing, at the turtle's place. The words go inside square brackets.", "eg": "LABEL [Hello]", "mark": "LABEL"}],
         "cheat": [{"code": "LABEL [Hello]", "say": "Writes the words inside the brackets."}]},
        {"type": "learn", "title": "Put the words in the right place",
         "html": "<p>A label starts <strong>where the turtle is</strong>. The words are written to the right of that place.</p>"
                 "<p>So move the turtle first. Use <code>PU</code> and <code>SETXY</code>.</p>"
                 "<p>The words use the <strong>pen colour</strong>.</p>",
         "image": img("logo-label-places.svg", "Labels start where the turtle is. After PU and SETXY -80 60, LABEL [Top left] is written at the upper left. After SETXY 20 -60, LABEL [Bottom right] is written lower down and to the right."),
         "code": ["PU", "SETXY -80 60", "LABEL [Top left]", "SETXY 20 -60", "SETPC red", "LABEL [Bottom right]"],
         "after": "<ul><li>Try it. Two labels appear in two places.</li><li>The second one is red, because the pen colour changed.</li></ul>",
         "cheat": [{"code": "SETXY -80 60 LABEL [Top left]", "say": "Move the turtle, then write. The words start at the turtle's place."}]},
        {"type": "learn", "title": "Where am I?",
         "html": "<p>The turtle can tell you where it is.</p>"
                 "<p><code>XCOR</code> is the turtle's <strong>x</strong>. <code>YCOR</code> is its <strong>y</strong>.</p>"
                 "<p>Write them with <code>LABEL</code>.</p>",
         "image": img("logo-xcor-ycor.svg", "After SETXY 70 40, LABEL XCOR writes 70, because XCOR is the turtle's x. After SETXY 70 10, LABEL YCOR writes 10, because YCOR is the turtle's y."),
         "code": ["PU", "SETXY 70 40", "LABEL XCOR", "SETXY 70 10", "LABEL YCOR"],
         "after": "<ul><li>Try it. The turtle writes 70, then 10.</li><li>Change the numbers in <code>SETXY</code> and run it again.</li></ul>",
         "cheat": [{"code": "LABEL XCOR", "say": "Writes the turtle's x on the screen."}, {"code": "LABEL YCOR", "say": "Writes the turtle's y on the screen."}],
         "remember": ["<code>LABEL [words]</code> writes words. The words go inside <strong>square brackets</strong>.", "A label starts at the <strong>turtle's place</strong>. Move the turtle first.",
                      "Words use the <strong>pen colour</strong>.", "<code>LABEL XCOR</code> and <code>LABEL YCOR</code> write where the turtle is."]},
        {"type": "quiz", "ask": "Which line writes the word Hi on the screen?", "options": ["LABEL [Hi]", "LABEL Hi", "LABEL (Hi)", "WRITE [Hi]"], "answer": 0,
         "explain": "LABEL needs the words inside square brackets."},
        {"type": "quiz", "ask": "Where does a label start?", "options": ["At the turtle's place", "In the middle of the screen", "At the top of the screen", "At the end of the last line"], "answer": 0,
         "explain": "The words start where the turtle is. Move the turtle first if you want them somewhere else."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle writes. Choose your answer, then run it to check.",
         "code": ["PU", "SETXY -60 0", "SETPC blue", "LABEL [Hi]", "SETXY 20 0", "SETPC red", "LABEL [there]"],
         "options": ["Hi in blue, then there in red, on one line", "Hi and there on top of each other", "Both words in black", "Nothing, because LABEL is a mistake"], "answer": 0,
         "explain": "The turtle moves to a new place before the second label, and the pen colour changed, so there is red."},
        {"type": "quiz", "ask": "A label is written in the pen colour.", "options": ["True", "False"], "answer": 0,
         "explain": "True. Change the pen colour with SETPC before you write."},
        {"type": "quiz", "ask": "What does LABEL YCOR write?", "options": ["The turtle's y", "The word YCOR", "The turtle's heading", "The turtle's x"], "answer": 0,
         "explain": "YCOR is the turtle's y, so LABEL YCOR writes that number."},
        {"type": "fill", "ask": "Write Hello at the place -60 20.", "code": ["PU", "[[SETXY]] -60 20", "[[LABEL]] [Hello]"], "extra": ["SETH", "WRITE"],
         "explain": "SETXY moves the turtle to the place. LABEL writes the words there."},
        {"type": "code", "title": "Spot the bug: no brackets",
         "html": "<p>This code should write the word Hello at the place <code>-60 40</code>, but Logo finds a mistake. Press ▶ Run, read the yellow box, then fix the code.</p>",
         "starter": ["PU", "SETXY -60 40", "LABEL Hello"],
         "hint": "The words after LABEL must be inside square brackets, like [Hello].",
         "checks": [VALID, says("Hello", "Writes the word Hello", "Write LABEL [Hello], with the word inside square brackets.")],
         "solution": ["PU", "SETXY -60 40", "LABEL [Hello]"]},
        task({"type": "code", "title": "Your turn: name the corners",
              "html": "<p>Draw a triangle with <code>SETXY</code>. Its corners are <code>-80 -60</code>, <code>80 -60</code> and <code>0 80</code>.</p>"
                      "<p>Write the letter <strong>A</strong> at the first corner, <strong>B</strong> at the second and <strong>C</strong> at the third. Finish back at A.</p>",
              "starter": [""], "trace": TRI_LINES,
              "hint": "PU, SETXY -80 -60, PD, LABEL [A]. Then SETXY 80 -60, LABEL [B]. Then SETXY 0 80, LABEL [C]. Then SETXY -80 -60.",
              "checks": [VALID, shape("Draws the triangle", "Your drawing is not the triangle yet. The corners are -80 -60, 80 -60 and 0 80."),
                         says("A", "Writes A at a corner", "Write LABEL [A] at the first corner."), says("B", "Writes B at a corner", "Write LABEL [B] at the second corner."),
                         says("C", "Writes C at a corner", "Write LABEL [C] at the third corner.")],
              "solution": TRI_ABC}),
    ],
}

# ---------------------------------------------------------------- Lesson 5: SETBG
BG_SQUARE = ["SETBG black", "SETPC white", "REPEAT 4 [FD 80 RT 90]"]
NIGHT_TRI = ["SETBG black", "SETPC yellow", "REPEAT 3 [FD 90 RT 120]"]
DARK = r"\bSETBG\s+(black|navy|darkblue|darkgreen|darkred|indigo|purple|maroon|teal|brown|olive|grey|gray|0|1|\[)"

L5 = {
    "id": "setbg",
    "title": "SETBG: Colour the Background",
    "summary": "Colour the whole background with SETBG, and choose a pen that shows up well on it.",
    "steps": [
        {"type": "learn", "title": "Colour the screen",
         "html": "<p>The drawing screen starts white. You can change its colour.</p>"
                 "<p><code>SETBG</code> sets the <strong>background</strong> colour.</p><!--term-->"
                 "<p>Use the same colours as <code>SETPC</code>: a name, a number from 0 to 15, or a list like <code>[255 200 0]</code>.</p>",
         "image": img("logo-background-colour.svg", "Before SETBG the screen is white with a blue square on it. After SETBG yellow the whole screen is yellow and the blue square is still there."),
         "code": ["SETBG yellow", "SETPC blue", "REPEAT 4 [FD 80 RT 90]"],
         "after": "<ul><li>Try it. The whole screen turns yellow, and a blue square is drawn on it.</li><li>Try <code>SETBG skyblue</code> and <code>SETBG lightgreen</code>.</li></ul>",
         "terms": [{"word": "SETBG", "say": "Sets the colour of the whole background.", "eg": "SETBG yellow", "mark": "SETBG"}],
         "cheat": [{"code": "SETBG yellow", "say": "Colours the whole screen yellow."}]},
        {"type": "learn", "title": "Choose a pen that shows",
         "html": "<p>The pen is black until you change it. A black pen on a black background cannot be seen!</p>"
                 "<p>Pick a pen colour that is very different from the background. This is called <strong>contrast</strong>.</p><!--term-->"
                 "<p>Light pens look good on dark backgrounds.</p>",
         "image": img("logo-contrast.svg", "Four pen and background pairs. White on black and yellow on navy are easy to see. Black on black cannot be seen at all, and yellow on white is hard to see."),
         "code": ["SETBG black", "SETPC yellow", "REPEAT 4 [FD 80 RT 90]"],
         "after": "<ul><li>Try it. A yellow square shows up well on black.</li><li>Change <code>SETPC yellow</code> to <code>SETPC black</code>. Where did the square go?</li></ul>",
         "terms": [{"word": "Contrast", "say": "How easy it is to tell the pen colour from the background.", "eg": "SETBG black SETPC yellow", "mark": "SETPC yellow"}],
         "cheat": [{"code": "SETBG black SETPC yellow", "say": "A light pen on a dark background shows up well."}]},
        {"type": "learn", "title": "Set it first",
         "html": "<p><code>SETBG</code> changes only the colour behind the drawing. Your lines stay.</p>"
                 "<p>A good order is: <code>SETBG</code> first, then your pen colour, then the drawing.</p>"
                 "<p>For a night sky, use a list of numbers. <code>[10 10 60]</code> is a very dark blue.</p>",
         "code": ["SETBG [10 10 60]", "SETPC [255 220 100]", "REPEAT 3 [FD 90 RT 120]"],
         "after": "<ul><li>Try it. A gold triangle on a dark blue screen.</li><li>Change the last number in the background list from 60 to 120. The blue gets brighter.</li></ul>",
         "remember": ["<code>SETBG</code> colours the whole background. Your lines stay.", "Write <code>SETBG</code> first, then choose a pen, then draw.",
                      "Choose a pen with good <strong>contrast</strong>: a light pen on a dark screen, or a dark pen on a light screen."]},
        {"type": "quiz", "ask": "Which command makes the background black?", "options": ["SETBG black", "SETPC black", "SETFC black", "CS black"], "answer": 0,
         "explain": "SETBG sets the background. SETPC sets the pen, and SETFC sets the fill colour."},
        {"type": "quiz", "ask": "Which pen colour is easiest to see on a navy background?", "options": ["yellow", "navy", "black", "blue"], "answer": 0,
         "explain": "Yellow is very different from navy, so it shows up well. Navy would not show at all."},
        {"type": "quiz", "predict": True, "ask": "Predict what the turtle draws. Choose your answer, then run it to check.", "code": ["SETBG navy", "SETPC white", "REPEAT 4 [FD 70 RT 90]"],
         "options": ["A white square on a navy screen", "A navy square on a white screen", "A black square on a navy screen", "Nothing at all"], "answer": 0,
         "explain": "SETBG colours the screen navy. SETPC makes the pen white. The square is drawn in the pen colour."},
        {"type": "quiz", "ask": "SETBG rubs out the lines that you have already drawn.", "options": ["True", "False"], "answer": 1,
         "explain": "False. SETBG changes the colour behind the drawing. The lines stay."},
        {"type": "quiz", "ask": "After SETBG black, why can you not see a drawing made with the normal pen?", "options": ["The pen is black too, so the lines match the background", "The pen is white at first, so it needs a white background", "SETBG black lifts the pen up, so no lines are drawn at all", "The background is drawn on top, so it covers up your lines"], "answer": 0,
         "explain": "The pen starts black. Black lines on a black background have no contrast, so choose a different pen."},
        {"type": "fill", "ask": "Draw a white square on a navy screen.", "code": ["[[SETBG]] navy", "SETPC [[white]]", "REPEAT 4 [FD 70 RT 90]"], "extra": ["SETPC", "black"],
         "explain": "SETBG sets the screen colour. White shows up well on navy."},
        task({"type": "code", "title": "Spot the bug: the square is missing",
              "html": "<p>This code draws a square on a black screen, but you cannot see it. Press ▶ Run, then fix the code so that the square shows up.</p>",
              "starter": ["SETBG black", "REPEAT 4 [FD 80 RT 90]"], "trace": BG_SQUARE,
              "hint": "The pen is black too. Add a line with SETPC and a light colour, like white, before the square.",
              "checks": [VALID, bg("Sets a background colour", "Keep the SETBG line to set the background."), has(PEN, "Chooses a pen colour", "Add SETPC with a colour that shows up on black, like white or yellow."),
                         lacks(BLACK_PEN, "The pen is not black", "A black pen cannot be seen on a black background. Choose a light colour."), shape("Draws a square", "Your drawing is not a square of 80 yet.")],
              "solution": BG_SQUARE}),
        task({"type": "code", "title": "Your turn: a night triangle",
              "html": "<p>Make a night scene. Set the background to a <strong>dark</strong> colour. Choose a <strong>bright</strong> pen. Then draw a triangle with sides of <strong>90</strong>.</p>",
              "starter": [""], "trace": NIGHT_TRI,
              "hint": "SETBG black, then SETPC yellow, then REPEAT 3 [FD 90 RT 120].",
              "checks": [VALID, has(DARK, "Uses a dark background", "Choose a dark background, like black or navy."), has(PEN, "Chooses a pen colour", "Use SETPC to choose a bright pen."),
                         lacks(BLACK_PEN, "The pen is not black", "A black pen cannot be seen on a dark background. Choose a bright colour."), shape("Draws a triangle", "Your drawing is not a triangle with sides of 90. Use REPEAT 3 and RT 120.")],
              "solution": NIGHT_TRI}),
    ],
}

# ---------------------------------------------------------------- Lesson 6: quiz and project
STAR = ["TO STAR :size", "  PD", "  REPEAT 8 [FD :size BK :size RT 45]", "  PU", "END"]
PART1 = STAR + ["SETBG navy", "SETPC yellow", "PU", "SETXY -120 120", "STAR 15", "SETXY 0 70", "STAR 25", "SETXY 110 130", "STAR 20"]
PART2_EXTRA = ["PU", "SETXY -180 -130", "SETPC lime", "PD", "SETXY 180 -130", "PU", "SETXY 120 70", "SETPC white", "SETH 225", "PD", "FD 70", "PU", "SETXY -50 -165", "LABEL [Night sky]", "SETH 0"]
PART2 = PART1 + PART2_EXTRA

L6 = {
    "id": "section-6-quiz-and-project",
    "title": "Section 6 Quiz and Project",
    "summary": "Check what you know about places, headings, labels and backgrounds, then paint a night sky with stars placed by SETXY.",
    "steps": [
        {"type": "learn", "title": "Section 6 review",
         "html": "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer six quiz questions.</li>"
                 "<li>Fill in the gaps in two pieces of code.</li><li>Build the section project in two parts: Night sky.</li></ol>"
                 "<p>If you get stuck, go back to the lesson and read it again.</p>"},
        {"type": "quiz", "ask": "In the place -40 90, which number says how far up?", "options": ["90", "-40", "Both of the numbers", "Neither of the numbers"], "answer": 0,
         "explain": "The second number is y. 90 means 90 up."},
        {"type": "quiz", "ask": "Which command sends the turtle to x 30 and y 70?", "options": ["SETXY 30 70", "SETXY 70 30", "SETX 30 70", "SETY 30 70"], "answer": 0,
         "explain": "SETXY needs x first, then y."},
        {"type": "quiz", "ask": "Which command points the turtle down?", "options": ["SETH 180", "SETH 0", "SETH 90", "SETH 270"], "answer": 0,
         "explain": "0 is up, 90 is right, 180 is down and 270 is left."},
        {"type": "quiz", "predict": True, "ask": "Predict the drawing. Choose your answer, then run it to check.", "code": ["SETXY 60 60", "SETXY 60 -60", "SETXY -60 -60", "SETXY -60 60", "SETXY 60 60"],
         "options": ["A square, with a line from the middle to one corner", "Only a square", "A diamond", "Four dots"], "answer": 0,
         "explain": "The turtle starts in the middle, so the first SETXY draws a line from 0 0 to the first corner. Then four lines make the square."},
        {"type": "quiz", "ask": "What does SETBG change?", "options": ["The colour of the whole background", "The pen colour", "The colour inside a shape", "The size of the pen"], "answer": 0,
         "explain": "SETBG colours the background. SETPC changes the pen and SETFC changes the fill colour."},
        {"type": "quiz", "ask": "SETXY turns the turtle towards the place it goes to.", "options": ["True", "False"], "answer": 1,
         "explain": "False. SETXY moves the turtle but does not turn it."},
        {"type": "fill", "ask": "Draw a white line on a black screen.", "code": ["[[SETBG]] black", "SETPC white", "SETXY [[80]] 80"], "extra": ["SETX", "40"],
         "explain": "SETBG sets the screen colour. SETXY 80 80 draws a line to the place 80 80."},
        {"type": "fill", "ask": "Write Hi at the place 50 20.", "code": ["PU", "SETXY [[50]] [[20]]", "[[LABEL]] [Hi]"], "extra": ["SETH", "60"],
         "explain": "SETXY goes to x 50, y 20. LABEL then writes the words there."},
        {"type": "learn", "title": "The project plan",
         "html": "<p>You will paint a <strong>Night sky</strong>: stars in the sky, a ground, a shooting star and a title.</p>"
                 "<ol><li><strong>Part 1:</strong> set a navy sky and place three stars with <code>SETXY</code>.</li>"
                 "<li><strong>Part 2:</strong> add the ground, a shooting star pointed with <code>SETH</code>, and the title with <code>LABEL</code>.</li></ol>",
         "image": img("logo-night-sky.svg", "The Night sky project: a navy sky with three yellow stars placed with SETXY at -120 120, 0 70 and 110 130, a green ground line, a white shooting star and the words Night sky.")},
        task({"type": "code", "title": "Project part 1: the sky and the stars", "project": True,
              "html": "<p>The helper <code>STAR :size</code> is ready in the box. It draws one star, a sparkle of 8 spokes, and then lifts the pen.</p>"
                      "<p>Write your code <strong>under</strong> the helper:</p>"
                      "<ol><li>Set the background to <code>navy</code>.</li><li>Choose the pen colour <code>yellow</code>.</li><li>Lift the pen with <code>PU</code>.</li>"
                      "<li>For each star, jump with <code>SETXY</code>, then call <code>STAR</code>.</li></ol>"
                      "<ul><li>A star of <strong>15</strong> at <code>-120 120</code></li><li>A star of <strong>25</strong> at <code>0 70</code></li><li>A star of <strong>20</strong> at <code>110 130</code></li></ul>",
              "starter": STAR, "trace": PART1,
              "hint": "SETBG navy, SETPC yellow, PU. Then SETXY -120 120 and STAR 15, SETXY 0 70 and STAR 25, SETXY 110 130 and STAR 20.",
              "checks": [VALID, has(r"\bSETBG\s+navy\b", "Sets the background to navy", "Use SETBG navy to make the sky."), colour("yellow", "Draws the stars in yellow", "Choose the pen colour yellow with SETPC yellow."),
                         has(r"\bSETXY\b", "Uses SETXY to place each star", "Use SETXY to jump to the place of each star.", 3),
                         proc("STAR", "Calls STAR three times", "Call STAR three times, once at each place.", inputs=1, used=3),
                         shape("Draws the three stars in the right places", "Your stars are not the same as the target yet. Check the sizes and the SETXY places: 15 at -120 120, 25 at 0 70 and 20 at 110 130.")],
              "solution": PART1}),
        task({"type": "code", "title": "Project part 2: the ground, a shooting star and a title", "project": True,
              "html": "<p>Your sky from part 1 is in the box. Add three more things <strong>under</strong> it:</p>"
                      "<ol><li><strong>The ground:</strong> <code>PU</code>, jump to <code>-180 -130</code>, choose <code>lime</code>, <code>PD</code>, then <code>SETXY 180 -130</code>.</li>"
                      "<li><strong>A shooting star:</strong> <code>PU</code>, jump to <code>120 70</code>, choose <code>white</code>, point with <code>SETH 225</code>, <code>PD</code>, then <code>FD 70</code>.</li>"
                      "<li><strong>The title:</strong> <code>PU</code>, jump to <code>-50 -165</code>, then <code>LABEL [Night sky]</code>.</li></ol>"
                      "<p>The label uses the pen colour, so keep the pen <code>white</code>.</p>"
                      "<p><strong>Extra challenge:</strong> finish with <code>SETH 0</code> so that the turtle faces up again.</p>",
              "starter": PART1, "trace": PART2,
              "hint": "Ground: PU, SETXY -180 -130, SETPC lime, PD, SETXY 180 -130. Shooting star: PU, SETXY 120 70, SETPC white, SETH 225, PD, FD 70. Title: PU, SETXY -50 -165, LABEL [Night sky].",
              "checks": [VALID, says("Night sky", "Writes the title Night sky", "Write LABEL [Night sky] at the place -50 -165."), has(r"\b(SETH|SETHEADING)\b", "Uses SETH for the shooting star", "Use SETH 225 to point the shooting star."),
                         colour("lime", "Draws the ground in lime", "Choose the pen colour lime with SETPC lime before the ground."),
                         shape("Draws the whole night sky", "Your picture is not the same as the target yet. Check the ground (-180 -130 to 180 -130) and the shooting star (from 120 70, SETH 225, FD 70).")],
              "solution": PART2}),
    ],
}

(ROOT / "section-6.json").write_text(json.dumps({"lessons": [L1, L2, L3, L4, L5, L6]}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

course = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
for sec in course["sections"]:
    if sec["number"] == 6:
        sec["file"] = "section-6.json"
(ROOT / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
